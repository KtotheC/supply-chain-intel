"""Quote-site rows live in private/research/market_data/quotes.csv: the reader checks private/ first, its rows are
licensed (withheld from tracked files), a public quotes.csv keeps today's behaviour, and only the public csv path
counts as a public source. Offline.
Run: python -m unittest tests.test_quotes_private"""
import json, os, shutil, tempfile, unittest
from unittest import mock
from engine import config
from engine.ingestion import market_data as MD
from engine.ingestion.market_data import licensing as L
from engine.valuation import contracts as CT

HEAD = "ticker,price,date,adv_usd_30d,market_cap,source\n"

class Repo(unittest.TestCase):
    """A temporary repo root; private and public quotes.csv are written on demand."""
    def setUp(self):
        self.tmp = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, self.tmp)
        p = [mock.patch.object(config, "ROOT", self.tmp)]
        for x in p: x.start(); self.addCleanup(x.stop)
    def put(self, rel, rows):
        path = os.path.join(self.tmp, *rel.split("/"))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", newline="") as fh: fh.write(HEAD + "".join(r + "\n" for r in rows))
        return path
    PRIV, PUB = "private/research/market_data/quotes.csv", "research/market_data/quotes.csv"

class TestPrivateFirst(Repo):
    def test_paths_are_private_then_public(self):
        a, b = MD.quotes_paths()
        self.assertEqual(os.path.relpath(a, self.tmp), os.path.join("private", "research", "market_data", "quotes.csv"))
        self.assertEqual(os.path.relpath(b, self.tmp), os.path.join("research", "market_data", "quotes.csv"))

    def test_private_row_wins_over_the_public_row_for_the_same_ticker(self):
        self.put(self.PRIV, ["AAA,,2026-12-01,,5000000,user-supplied (quote site)"])
        self.put(self.PUB, ["AAA,,2026-12-09,,9000000,typed", "BBB,,2026-12-02,,7000000,typed"])
        q = MD.CSVProvider().quotes(["AAA", "BBB", "CCC"])
        self.assertEqual(q["AAA"]["market_cap"], 5e6)                      # private first, even though the public row is newer
        self.assertEqual(q["BBB"]["market_cap"], 7e6)                      # the public file fills the tickers private lacks
        self.assertNotIn("CCC", q)

    def test_private_rows_are_licensed_and_name_the_private_path(self):
        self.put(self.PRIV, ["AAA,,2026-12-01,,5000000,user-supplied (stockanalysis.com)"])
        q = MD.CSVProvider().quotes(["AAA"])["AAA"]
        self.assertIs(q["licensed"], True)
        self.assertEqual(q["source"], "csv:private/research/market_data/quotes.csv (user-supplied (stockanalysis.com))")

    def test_a_public_quotes_csv_keeps_todays_behaviour(self):
        self.put(self.PUB, ["BBB,,2026-12-02,,7000000,typed"])
        q = MD.CSVProvider().quotes(["BBB"])["BBB"]
        self.assertIs(q["licensed"], False)
        self.assertEqual(q["source"], "csv:research/market_data/quotes.csv (typed)")
        self.assertTrue(L._public_source(q["source"]))

    def test_an_explicit_path_is_licensed_only_under_private(self):
        pub = self.put("elsewhere/quotes.csv", ["BBB,12.5,2026-12-01,,,typed"])
        self.assertIs(MD.CSVProvider(path=pub).quotes(["BBB"])["BBB"]["licensed"], False)
        priv = self.put("private/other/quotes.csv", ["BBB,12.5,2026-12-01,,,typed"])
        self.assertIs(MD.CSVProvider(path=priv).quotes(["BBB"])["BBB"]["licensed"], True)
        self.assertEqual(MD.CSVProvider(path=pub).paths, [pub])            # an explicit path reads that file only

    def test_missing_files_give_no_quotes(self):
        self.assertEqual(MD.CSVProvider().quotes(["AAA"]), {})

    def test_latest_row_of_one_file_wins(self):
        self.put(self.PRIV, ["AAA,,2026-12-01,,5000000,old", "AAA,,2026-12-03,,6000000,new"])
        self.assertEqual(MD.CSVProvider().quotes(["AAA"])["AAA"]["market_cap"], 6e6)

    def test_contracts_reader_is_private_first_and_flags_licensed(self):
        self.put(self.PRIV, ["AAA,,2026-12-01,,5000000,q"])
        self.put(self.PUB, ["AAA,,2026-12-09,,9000000,typed", "BBB,,2026-12-02,,7000000,typed"])
        self.assertEqual(CT.read_quotes(), {"AAA": (5e6, True), "BBB": (7e6, False)})

class TestPublicSourceNarrowing(unittest.TestCase):
    def test_only_filings_and_the_public_csv_path_are_public(self):
        sec = "https://www.sec.gov/Archives/edgar/data/1/0001.htm"
        self.assertTrue(L._public_source(sec))
        self.assertTrue(L._public_source("csv:research/market_data/quotes.csv (user-supplied (stockanalysis.com))"))
        for src in ("csv:private/research/market_data/quotes.csv (user-supplied)", "csv:private/anything.csv", "csv:q", "csv:/tmp/quotes.csv",
                    "https://stockanalysis.com/stocks/x/", "", None, 5):
            self.assertFalse(L._public_source(src), src)

    def test_scrub_withholds_a_cap_whose_source_names_private(self):
        priv = dict(name="X", market_cap=2e9, enterprise_value=1.9e9, market_source="csv:private/research/market_data/quotes.csv (user-supplied)")
        p = L.scrub(priv)
        self.assertIsNone(p["market_cap"]); self.assertIsNone(p["enterprise_value"])
        typed = dict(name="X", market_cap=2e9, enterprise_value=1.9e9, market_source="csv:research/market_data/quotes.csv (user-supplied)")
        self.assertEqual(L.scrub(typed), typed)                            # the public csv path still counts

class TestLicensedRowsAreWithheldByWriters(Repo):
    def build(self, private_quote):
        def dump(rel, obj):
            path = os.path.join(self.tmp, *rel.split("/")); os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w") as fh: json.dump(obj, fh)
        dump("sectors/t/data/discovered.json", dict(companies=[dict(cik="1", name="Q Co", tickers=["QQQ"], fundamentals={})]))
        note = dict(id="QQQ-NOTE", ticker="QQQ", cik="1", investor="Y", instrument="convertible note", principal_usd=1.0, date="2026-06-01",
                    treatment=dict(dilutive=True, conversion_amount_usd=1e7))
        dump("research/contracts/contracts.json", dict(contracts=[], customer_investments=[note]))
        if private_quote: self.put(self.PRIV, ["QQQ,,2026-12-01,,100000000,user-supplied (quote site)"])
        else: self.put(self.PUB, ["QQQ,,2026-12-01,,100000000,typed"])
        with mock.patch("engine.valuation.contracts.write_md") as md:
            CT.build("t", private=True)
        path = os.path.join(self.tmp, "sectors", "t", "data", "contracts.json")
        with open(path) as fh: pub = fh.read()
        with open(L.private_twin(path, create=False)) as fh: full = fh.read()
        return json.loads(pub)["companies"]["QQQ"], json.loads(full)["companies"]["QQQ"], md

    def test_dilution_computed_from_a_private_cap_is_withheld_from_the_tracked_file(self):
        pub, full, _ = self.build(private_quote=True)
        self.assertAlmostEqual(full["customer_investments"][0]["dilution_at_current_price"], 0.1)    # 10M / 100M cap
        self.assertAlmostEqual(full["totals"]["customer_investment_dilution"], 0.1)
        self.assertNotIn("dilution_at_current_price", pub["customer_investments"][0])
        self.assertNotIn("customer_investment_dilution", pub["totals"])
        self.assertNotIn("licensed", json.dumps(pub)); self.assertEqual(pub["totals"]["withheld"], "price data private")

    def test_a_public_quotes_csv_keeps_the_dilution_public(self):
        pub, full, _ = self.build(private_quote=False)
        self.assertAlmostEqual(pub["customer_investments"][0]["dilution_at_current_price"], 0.1)
        self.assertEqual(pub, full)

class TestReviewFindings(Repo):
    """Found by the adversarial review of the quote-site move."""
    def test_only_the_public_quotes_csv_is_a_public_source(self):
        for src in ("csv:research/market_data/../../private/research/market_data/quotes.csv (x)",
                    "csv:research/market_data/quotes.csv/../../../private/x",
                    "csv:research/market_data/prices/AAA.csv", "csv:research/market_data/", "csv:research/market_data/other.csv"):
            self.assertFalse(L._public_source(src), src)
        self.assertTrue(L._public_source("csv:research/market_data/quotes.csv"))
        self.assertTrue(L._public_source("csv:research/market_data/quotes.csv (user-supplied (approximate))"))

    def test_scrub_withholds_a_cap_whose_source_climbs_out_of_the_public_folder(self):
        o = L.scrub({"ticker": "A", "market_cap": 123456789.0, "enterprise_value": 5e8,
                     "market_source": "csv:research/market_data/../../private/research/market_data/quotes.csv (x)"})
        self.assertIsNone(o["market_cap"]); self.assertIsNone(o["enterprise_value"])

    def test_contracts_reader_takes_the_latest_dated_row_and_any_ticker_case(self):
        self.put(self.PRIV, ["AAA,,2026-12-01,,1000,old", "AAA,,2026-12-05,,2000,new", "bbb,,2026-12-05,,3000,lower case"])
        q = CT.read_quotes()
        self.assertEqual(q["AAA"], (2000.0, True))        # same answer as CSVProvider().quotes(): the latest row of the file
        self.assertEqual(q["AAA"][0], MD.CSVProvider().quotes(["AAA"])["AAA"]["market_cap"])
        self.assertEqual(q.get("BBB"), (3000.0, True))    # the provider upper-cases tickers; so must the reader

    def test_a_tracked_price_history_csv_would_be_caught(self):
        import tests.test_public_files as TP
        self.assertTrue(TP.quote_rows("date,close,volume\n2026-01-02,10.5,1000\n"))          # prices/<TICKER>.csv is licensed history
        self.assertTrue(TP.quote_rows("ticker,market_cap,source\nAAA,5000000,https://example.com/q\n"))
        self.assertTrue(TP.quote_rows("Ticker,Market_Cap,Source\nAAA,5000000,typed\n"))    # header case does not matter
        self.assertEqual(TP.quote_rows("ticker,close,source\nAAA,,typed\n"), [])            # no value, nothing to protect

    def test_no_test_file_holds_a_quote_site_cap(self):
        import csv, glob
        pq = os.path.join(REAL_ROOT, "private", "research", "market_data", "quotes.csv")
        if not os.path.exists(pq): self.skipTest("no private quotes on this machine")
        with open(pq, newline="") as fh: caps = [float(r["market_cap"]) for r in csv.DictReader(fh) if r.get("market_cap")]
        forms = {str(int(c)) for c in caps} | {f"{c/1e6:g}e6" for c in caps} | {f"{c/1e9:g}e9" for c in caps}
        hits = []
        for f in glob.glob(os.path.join(REAL_ROOT, "tests", "test_*.py")):
            if os.path.basename(f) == os.path.basename(__file__): continue
            with open(f) as fh: text = fh.read()
            hits += [os.path.basename(f) for x in forms if x in text and x not in ("2500000000", "840000000", "2.5e9", "0.84e9")] \
                    + [os.path.basename(f) for x in forms if x in ("2500000000", "840000000") and f'market_cap="{x}"' in text]
        self.assertEqual(sorted(set(hits)), [], "a test file holds a quote-site market cap")

REAL_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    unittest.main()
