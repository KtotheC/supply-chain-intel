"""Quote-site rows live in private/research/market_data/quotes.csv: the reader checks private/ first, its rows are
licensed (withheld from tracked files), a public quotes.csv keeps today's behaviour, and only the public csv path
counts as a public source. Offline.
Run: python -m unittest tests.test_quotes_private"""
import json, math, os, re, shutil, subprocess, tempfile, unittest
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
        self.assertTrue(L._public_source("csv:research/market_data/quotes.csv (typed)"))
        for src in ("csv:private/research/market_data/quotes.csv (user-supplied)", "csv:private/anything.csv", "csv:q", "csv:/tmp/quotes.csv",
                    "https://stockanalysis.com/stocks/x/", "", None, 5,
                    "csv:research/market_data/quotes.csv (user-supplied (stockanalysis.com))"):   # the public path with a quote-site note
            self.assertFalse(L._public_source(src), src)

    def test_scrub_withholds_a_cap_whose_source_names_private(self):
        priv = dict(name="X", market_cap=2e9, enterprise_value=1.9e9, market_source="csv:private/research/market_data/quotes.csv (user-supplied)")
        p = L.scrub(priv)
        self.assertIsNone(p["market_cap"]); self.assertIsNone(p["enterprise_value"])
        typed = dict(name="X", market_cap=2e9, enterprise_value=1.9e9, market_source="csv:research/market_data/quotes.csv (typed)")
        self.assertEqual(L.scrub(typed), typed)                            # the public csv path, marked typed, still counts
        user = dict(typed, market_source="csv:research/market_data/quotes.csv (user-supplied)")
        p = L.scrub(user)
        self.assertIsNone(p["market_cap"]); self.assertIsNone(p["enterprise_value"])     # the public path with a user-supplied note does not


class TestQuoteSiteLabels(unittest.TestCase):
    """A label that mentions user-supplied quotes or a quote website is never public, and a csv label is public only as
    exactly the public quotes.csv with the typed marker: a label that names the public path but carries a quote-site note
    is not public."""
    QUOTE_LABEL = "csv:research/market_data/quotes.csv (user-supplied (stockanalysis.com))"

    def test_quote_site_and_user_supplied_labels_are_rejected(self):
        for src in ("csv:research/market_data/quotes.csv (user-supplied (approximate))", self.QUOTE_LABEL,
                    "csv:research/market_data/quotes.csv (user supplied)", "csv:research/market_data/quotes.csv (User-Supplied)",
                    "csv:research/market_data/quotes.csv (typed; stockanalysis.com)", "csv:research/market_data/quotes.csv (yahoo)",
                    "csv:research/market_data/quotes.csv (finviz)", "csv:research/market_data/quotes.csv (Google Finance)",
                    "csv:research/market_data/quotes.csv (marketwatch)", "csv:research/market_data/quotes.csv (quote site)",
                    "https://finance.yahoo.com/quote/X", "https://www.marketwatch.com/investing/stock/x", "https://www.google.com/finance/quote/X:NASDAQ",
                    "https://finviz.com/quote.ashx?t=X", "user-supplied", "stockanalysis.com"):
            self.assertFalse(L._public_source(src), src)

    def test_a_csv_label_is_public_only_as_the_public_typed_file(self):
        self.assertTrue(L._public_source("csv:research/market_data/quotes.csv (typed)"))
        for src in ("csv:research/market_data/quotes.csv", "csv:research/market_data/quotes.csv (approximate)",
                    "csv:research/market_data/quotes.csv (typed) ", "csv:research/market_data/quotes.csv (typed)x",
                    "csv:research/market_data/quotes.csv (Typed)", "csv:research/market_data/quotes.csv  (typed)",
                    "csv:research/market_data/quotes.csv (typed (approximate))", "csv:private/research/market_data/quotes.csv (typed)",
                    "csv:research/market_data/other.csv (typed)", "csv:research/market_data/../market_data/quotes.csv (typed)",
                    "csv:./research/market_data/quotes.csv (typed)", "csv:/research/market_data/quotes.csv (typed)"):
            self.assertFalse(L._public_source(src), src)

    def test_the_csv_provider_label_for_a_public_typed_row_is_the_public_one(self):
        with tempfile.TemporaryDirectory() as t, mock.patch.object(config, "ROOT", t):
            p = os.path.join(t, "research", "market_data", "quotes.csv"); os.makedirs(os.path.dirname(p))
            with open(p, "w") as fh: fh.write(HEAD + "AAA,,2026-12-02,,7000000,typed\nBBB,,2026-12-02,,7000000,user-supplied (stockanalysis.com)\n")
            q = MD.CSVProvider().quotes(["AAA", "BBB"])
            self.assertEqual(q["AAA"]["source"], L.PUBLIC_TYPED); self.assertTrue(L._public_source(q["AAA"]["source"]))
            self.assertFalse(L._public_source(q["BBB"]["source"]))       # even in the public file, a quote-site row is not public

    def metrics(self, label):
        return dict(name="Q Co", tickers=["QQQ"], revenue=dict(val=1.2e8, end="2026-09-30"),
                    metrics=dict(public_float=9.1e7, shares=6.5e7, cash=5.5e8, debt=2.1e7, price=None, price_date="2026-12-01",
                                 market_cap=1234567891.0, enterprise_value=705467891.0, adv_usd_30d=None, market_source=label))

    def test_public_view_withholds_the_cap_under_a_quote_site_label(self):
        rec = self.metrics(self.QUOTE_LABEL)
        pv = L.public_view(rec)["metrics"]
        for k in ("market_cap", "enterprise_value", "price_date", "market_source"): self.assertIsNone(pv[k], k)
        self.assertEqual(sorted(pv), sorted(rec["metrics"]))                                    # keys kept, values nulled
        for k in ("public_float", "shares", "cash", "debt"): self.assertEqual(pv[k], rec["metrics"][k])   # filing figures stay
        self.assertEqual(L.public_view(rec)["revenue"], rec["revenue"])
        self.assertEqual(rec["metrics"]["market_cap"], 1234567891.0)                           # the input is not changed
        out = L.scrub(L.public_view(rec))["metrics"]                                            # what a tracked file gets
        self.assertIsNone(out["market_cap"]); self.assertIsNone(out["enterprise_value"]); self.assertIsNone(out["price_date"])
        self.assertNotIn("1234567891", json.dumps(L.scrub(L.public_view(rec))))

    def test_public_view_withholds_the_cap_under_the_private_label_and_any_csv_label(self):
        for label in ("csv:private/research/market_data/quotes.csv (user-supplied (stockanalysis.com))",
                      "csv:private/research/market_data/quotes.csv (licensed)", "csv:research/market_data/quotes.csv",
                      "csv:research/market_data/prices/QQQ.csv", "user-supplied (approximate)"):
            pv = L.public_view(self.metrics(label))["metrics"]
            self.assertIsNone(pv["market_cap"], label); self.assertIsNone(pv["enterprise_value"], label); self.assertIsNone(pv["market_source"], label)
        for shape in (dict(market_cap_usd=dict(value=1234567891.0, basis="typed"), market_cap_source=self.QUOTE_LABEL, market_cap_date="2026-12-01"),
                      dict(mcap=1234567891.0, ev=705467891.0, pxDate="2026-12-01", pxSource=self.QUOTE_LABEL)):
            pv = L.public_view(dict(makers=[shape]))["makers"][0]
            self.assertNotIn("1234567891", json.dumps(pv)); self.assertNotIn("2026-12-01", json.dumps(pv))

    def test_public_view_keeps_a_public_typed_or_filing_cap(self):
        for label in (L.PUBLIC_TYPED, "https://www.sec.gov/Archives/edgar/data/1/0001.htm"):
            rec = self.metrics(label)
            self.assertEqual(L.public_view(rec), rec)
            self.assertEqual(L.scrub(L.public_view(rec)), rec)

    def test_write_split_keeps_the_cap_only_in_the_private_twin(self):
        with tempfile.TemporaryDirectory() as t, mock.patch.object(config, "ROOT", t):
            p = os.path.join(t, "sectors", "s", "data", "discovered.json"); os.makedirs(os.path.dirname(p))
            full = dict(generated="2026-12-03", companies=[self.metrics(self.QUOTE_LABEL)])
            L.write_split(p, full, indent=1)
            self.assertIsNone(json.load(open(p))["companies"][0]["metrics"]["market_cap"])
            self.assertNotIn("1234567891", open(p).read()); self.assertNotIn("user-supplied", open(p).read())
            self.assertEqual(json.load(open(L.private_twin(p, create=False))), full)


class TestPrivateTwinLabels(unittest.TestCase):
    """The private discovered.json labels its quote-site caps with the label the CSVProvider writes for private rows."""
    def test_private_discovered_twin_has_no_public_label_on_a_quote_cap(self):
        tw = os.path.join(REAL_ROOT, "private", "sectors", "datacenter", "data", "discovered.json")
        if not os.path.exists(tw): self.skipTest("no private discovered.json on this machine")
        with open(tw) as fh: d = json.load(fh)
        labels = [(c.get("metrics") or {}).get("market_source") for c in d["companies"]]
        withcap = [l for c, l in zip(d["companies"], labels) if (c.get("metrics") or {}).get("market_cap") is not None]
        for l in withcap:
            self.assertFalse(l.startswith(L.PUBLIC_CSV) and not l.startswith(L.PUBLIC_TYPED), l)
            self.assertTrue(l.startswith("csv:private/research/market_data/quotes.csv (") or L._public_source(l), l)
        self.assertTrue(withcap)                                            # the twin keeps the full values
        pub = L.scrub(L.public_view(d))                                     # what write_split puts in the tracked file
        for c, p in zip(d["companies"], pub["companies"]):
            if not L._public_source((c.get("metrics") or {}).get("market_source")):
                for k in ("market_cap", "enterprise_value", "price_date"): self.assertIsNone(p["metrics"][k], (c.get("tickers"), k))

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
        self.assertTrue(L._public_source("csv:research/market_data/quotes.csv (typed)"))
        # without the typed marker, or with a user-supplied note, the public path is not a public source either
        self.assertFalse(L._public_source("csv:research/market_data/quotes.csv"))
        self.assertFalse(L._public_source("csv:research/market_data/quotes.csv (user-supplied (approximate))"))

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
        # every test file, with no form or currency exempted and no company or valuation word needed (see leaks_in_a_test_file)
        import csv, glob
        pq = os.path.join(REAL_ROOT, "private", "research", "market_data", "quotes.csv")
        if not os.path.exists(pq): self.skipTest("no private quotes on this machine")
        with open(pq, newline="") as fh: caps = [float(r["market_cap"]) for r in csv.DictReader(fh) if r.get("market_cap")]
        forms = {str(int(c)) for c in caps} | {f"{c/1e6:g}e6" for c in caps} | {f"{c/1e9:g}e9" for c in caps}
        hits = []
        for f in glob.glob(os.path.join(REAL_ROOT, "tests", "test_*.py")):
            with open(f) as fh: text = fh.read()
            hits += [os.path.basename(f) for x in forms if x in text]
        self.assertEqual(sorted(set(hits)), [], "a test file holds a quote-site market cap")

    def test_no_test_file_gives_a_private_cap_or_ev_away_in_any_form(self):
        # every file under tests/ (fixtures and the page test too), checked harder than the repo scan: see leaks_in_a_test_file
        targets = private_targets()
        if targets is None: self.skipTest("no private quotes on this machine")
        files = [(rel, text) for rel, text, _ in text_files([f for f in repo_files() if f.startswith("tests/")])]
        self.assertGreater(len(files), 20)
        self.assertIn("tests/test_quotes_private.py", {rel for rel, _ in files})
        allow = load_allow(key="allow_tests")
        hits = [(rel, where, what, line) for rel, text in files for where, what, line in leaks_in_a_test_file(text, targets)]
        bad = sorted({(rel, where, what) for rel, where, what, line in hits if not allowed(rel, line, allow)})
        self.assertEqual(bad, [], "a test file holds a figure that gives a quote-site cap or an EV worked out from one away")
        unused = [(f, c) for f, c in allow if not any(rel == f and re.search(c, line) for rel, _, _, line in hits)]
        self.assertEqual(unused, [], "an allow_tests entry matches nothing: remove it from private/tests/value_guard_allow.json")

REAL_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# ---------------------------------------------------------------- guards on the quote-site caps
# This file holds no quote-site cap and nothing worked out from one: no literal, no hash, no ratio. A quote-site cap has two
# to four significant digits, so hashing every candidate (a few million numbers) reverses a hash of one in seconds: a digest
# in a tracked file would publish the very number it guards. Two kinds of guard instead:
# (a) structural guards, which need no values and run everywhere, CI included (TestStructuralGuards);
# (b) a value guard, which reads the caps from private/research/market_data/quotes.csv and the EVs worked out from them
#     from the private discovered.json twins; it runs where those files exist and is skipped elsewhere (TestValueGuard).
# keys that hold a market cap or enterprise value (compared lower case): the engine's, the site's (mcap, ev) and camelCase
CAP_KEYS = ("market_cap", "market_cap_usd", "market_cap_local", "fd_market_cap", "enterprise_value", "enterprise_value_usd", "mcap", "ev",
            "ev_usd", "marketcap", "enterprisevalue")
_NUM = r"(?:\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d[\d_]*(?:\.\d+)?(?:[eE][-+]?\d+)?|\.\d+(?:[eE][-+]?\d+)?)"
_SCALE_W = r"(?:thousand|million|billion|trillion|bn|mn|mm|tn|k|m|b|t)"
SCALE = {"k": 10**3, "thousand": 10**3, "m": 10**6, "mn": 10**6, "mm": 10**6, "million": 10**6,
         "b": 10**9, "bn": 10**9, "billion": 10**9, "t": 10**12, "tn": 10**12, "trillion": 10**12}
_KEY = r"(?<![A-Za-z0-9_])[\"']?(?P<key>market_cap(?:_usd|_local)?|fd_market_cap|enterprise_value(?:_usd)?|mcap|ev(?:_usd)?|marketCap|enterpriseValue)[\"']?"
_VAL = r"\{?\s*[\"']?\s*(?:US\$|\$)?\s*~?(?P<num>" + _NUM + r")(?:\s?(?P<scale>" + _SCALE_W + r")(?![A-Za-z0-9]))?(?:\s*\*\s*(?P<mul>1e\d+|10\s*\*\*\s*\d+))?"
# key: value, key=value, key == value, ["key"], value (an assertion), key=dict(value=...), "key": {"value": ...}
KEYED = re.compile(_KEY + r"\s*(?:\]\s*,|==|=>|:|=)\s*" + _VAL, re.I)
KEYED_DICT = re.compile(_KEY + r"\s*(?::|=)\s*(?:dict\(|\{)[^)}]{0,200}?(?<![A-Za-z0-9_])[\"']?(?:value|value_usd|value_local)[\"']?\s*(?::|=)\s*" + _VAL, re.I)
CAP_WORDS = re.compile(r"market[\s_-]*cap(?:itali[sz]ation)?s?|mkt\.?\s*caps?|(?<![A-Za-z])m-?caps?(?![A-Za-z])", re.I)
# "$730M", "$3.25B", "US$ 1.2 billion", "USD 3.25bn", or a figure with a scale word ("3.25bn")
MONEY = re.compile(r"(?:(?:US\$|\$|USD\s?)\s?~?(?P<n1>" + _NUM + r")(?:\s?(?P<s1>" + _SCALE_W + r")(?![A-Za-z0-9]))?"
                   r"|(?<![\w.])~?(?P<n2>" + _NUM + r")\s?(?P<s2>" + _SCALE_W + r")(?![A-Za-z0-9]))", re.I)
# any plain number literal ("3250000000", "3.25e9", "3_250_000_000", "3,250,000,000")
BARE = re.compile(r"(?<![\w.])(?P<num>" + _NUM + r")(?!\w|\.\d)")
DIGIT = re.compile(r"\d")

def _decimal(num):
    from decimal import Decimal, InvalidOperation
    try: d = Decimal(str(num).replace(",", "").replace("_", ""))
    except InvalidOperation: return None
    return d if d.is_finite() and d.adjusted() <= 18 else None     # no market cap is that large (and 1e999999999 would not fit)

def as_int(num, scale=None, mul=None):
    """The integer a figure stands for ("3.25e9", "3,250,000,000", "$3.25B" -> 3250000000), or None (not a whole number)."""
    d = _decimal(num)
    if d is None: return None
    if scale: d *= SCALE[scale.lower()]
    if mul:
        m = re.fullmatch(r"1e(\d+)|10\s*\*\*\s*(\d+)", mul.strip())
        e = int(m.group(1) or m.group(2))
        if e > 18: return None
        d *= 10 ** e
    if d.adjusted() > 18 or d != d.to_integral_value() or d <= 0: return None
    return int(d)

def as_amount(num, scale=None, mul=None):
    """The amount a figure stands for, whole or not ("2.47", "B" -> 2470000000.0), or None."""
    d = _decimal(num)
    if d is None or d <= 0: return None
    if scale: d *= SCALE[scale.lower()]
    if mul:
        m = re.fullmatch(r"1e(\d+)|10\s*\*\*\s*(\d+)", mul.strip())
        e = int(m.group(1) or m.group(2))
        if e > 18: return None
        d *= 10 ** e
    return float(d) if d.adjusted() <= 18 else None

def _number_leaves(v):
    if isinstance(v, bool): return
    if isinstance(v, (int, float)): yield v
    elif isinstance(v, str):
        m = re.fullmatch(r"\s*(?:US\$|\$)?\s*~?(" + _NUM + r")\s?(" + _SCALE_W + r")?\s*", v, re.I)
        if m: yield as_amount(m.group(1), m.group(2))
    elif isinstance(v, dict):
        for k in ("value", "value_usd", "value_local"): yield from _number_leaves(v.get(k))

def _has_number(v):
    return any(x for x in _number_leaves(v) if x)

def repo_files(root=REAL_ROOT):
    """Tracked files, and untracked files that are not ignored (they would be committed by `git add -A`); without git,
    every file outside private/, .git and node_modules."""
    try:
        out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"], cwd=root, capture_output=True, text=True, check=True).stdout
        return sorted(set(out.split("\n")) - {""})
    except (OSError, subprocess.CalledProcessError):
        skip = {"private", ".git", "node_modules"}
        return [os.path.relpath(os.path.join(r, f), root) for r, ds, fs in os.walk(root) if not ds.__setitem__(slice(None), [d for d in ds if d not in skip])
                for f in fs]

def text_files(paths=None, root=REAL_ROOT):
    """(path, text, kind) for every text file among paths (default: repo_files): a .json.gz is decompressed (kind .json),
    binary files are skipped; kind is the lower-case extension."""
    import gzip
    for rel in (repo_files(root) if paths is None else paths):
        p = os.path.join(root, rel)
        if not os.path.isfile(p): continue
        with open(p, "rb") as fh: raw = fh.read()
        if rel.endswith(".gz"):
            if not rel.endswith(".json.gz"): continue
            raw, kind = gzip.decompress(raw), ".json"
        else:
            kind = os.path.splitext(rel)[1].lower()
        if b"\0" in raw[:8192]: continue
        yield rel.replace(os.sep, "/"), raw.decode("utf-8", errors="replace"), kind

_REPO_TEXT = []
def repo_text():
    """text_files() of the repo, read once per test run."""
    if not _REPO_TEXT: _REPO_TEXT.extend(text_files())
    return _REPO_TEXT

def _json(text):
    try: return json.loads(text)
    except ValueError: return None

def _strings(o, path="$"):
    """(path, string) for every string value in a JSON document."""
    if isinstance(o, dict):
        for k, v in o.items(): yield from _strings(v, f"{path}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from _strings(v, f"{path}[{i}]")
    elif isinstance(o, str): yield path, o


# ---------------------------------------------------------------- (a) structural guards: no values needed
SEC_LABEL = re.compile(r"https?://(?:www\.|efts\.|data\.)?sec\.gov/\S*")
PUBLIC_TYPED = "csv:research/market_data/quotes.csv (typed)"
# where a record names the source of its cap, after the cap's own source (a dict cap's "source"); compared lower case
LABEL_KEYS = ("market_source", "market_cap_source", "mcap_source", "cap_source", "pxsource", "price_source", "source")
DATE_KEYS = ("pxdate", "price_date", "market_cap_date", "mcap_date", "ev_date", "enterprise_value_date", "fd_market_cap_date")
VALUE_KEYS = CAP_KEYS + ("adv", "adv_usd_30d", "price", "close")
WITHHELD = "price data private"
QUOTE_SITE = L.QUOTE_SRC

def public_label(src):
    """A label is public only as an SEC filing URL or exactly the public typed quotes.csv label; none is not public."""
    if isinstance(src, dict): src = src.get("url")
    return isinstance(src, str) and (bool(SEC_LABEL.fullmatch(src)) or src == PUBLIC_TYPED)

def caps_without_public_label(data, path="$"):
    """Paths of every non-null number under a cap-like key whose label is not public. The label is the cap's own source
    (a dict cap), else the record's first label key that is set."""
    out = []
    def walk(o, p):
        if isinstance(o, dict):
            low = {k.lower(): k for k in o if isinstance(k, str)}
            for lk, k in low.items():
                if lk in CAP_KEYS and _has_number(o[k]):
                    v = o[k]
                    src = v.get("source") if isinstance(v, dict) and v.get("source") is not None else \
                        next((o[low[x]] for x in LABEL_KEYS if x in low and o[low[x]] is not None), None)
                    if not public_label(src): out.append(f"{p}.{k}")
            for k, v in o.items(): walk(v, f"{p}.{k}")
        elif isinstance(o, list):
            for i, v in enumerate(o): walk(v, f"{p}[{i}]")
    walk(data, path)
    return out

def csv_caps_without_public_label(rel, text):
    """Rows of a CSV with a number in a cap-like column whose label is not public: an SEC URL in the source column, or the
    row of research/market_data/quotes.csv marked exactly typed (the label CSVProvider gives it is PUBLIC_TYPED)."""
    import csv, io
    try: rows = list(csv.DictReader(io.StringIO(text)))
    except csv.Error: return []
    out = []
    for i, r in enumerate(rows):
        r = {(k or "").strip().lower(): (v or "").strip() for k, v in r.items() if isinstance(v, (str, type(None)))}
        if any(_has_number(r[k]) for k in CAP_KEYS if r.get(k)):
            src = r.get("source", "")
            if not (public_label(src) or f"csv:{rel} ({src})" == PUBLIC_TYPED): out.append(f"row {i + 2}")
    return out

def dates_without_a_market_number(data, path="$"):
    """Paths of every market date (pxDate, price_date, market_cap_date, ...) in a record that has a cap-like key or the
    withheld marker but no market number left (cap, EV, price or liquidity): the date of a cap that is not there."""
    out = []
    def walk(o, p):
        if isinstance(o, dict):
            low = {k.lower(): k for k in o if isinstance(k, str)}
            dated = [low[k] for k in DATE_KEYS if k in low and isinstance(o[low[k]], str) and o[low[k]].strip()]
            if dated and (any(k in low for k in CAP_KEYS) or o.get("withheld") == WITHHELD) \
                    and not any(_has_number(o[low[k]]) for k in VALUE_KEYS if k in low):
                out.extend(f"{p}.{k}" for k in dated)
            for k, v in o.items(): walk(v, f"{p}.{k}")
        elif isinstance(o, list):
            for i, v in enumerate(o): walk(v, f"{p}[{i}]")
    walk(data, path)
    return out

NEAR_CHARS = 120
SENTENCE_END = re.compile(r"[.;!?](?:\s|$)")

# a line under a market-cap label ("- Market cap: use null. A quote page shows $3.14B at $12.34."): cap text throughout
CAP_LABEL = re.compile(r"^[\s>*#|-]*(?:\*\*)?(?:market[\s_-]*cap(?:itali[sz]ation)?s?|mkt\.?\s*caps?)(?:\*\*)?\s*:", re.I)

def _cap_text_by_a_quote_site(s):
    """Cap text (a money figure within NEAR_CHARS of market-cap words, in the same sentence, or anywhere in a line under a
    market-cap label) with a quote-site name within NEAR_CHARS of it, in one JSON string value or one line."""
    if not (DIGIT.search(s) and CAP_WORDS.search(s) and QUOTE_SITE.search(s)): return False
    for line in s.split("\n"):
        if CAP_LABEL.match(line):
            for m in MONEY.finditer(line):
                if QUOTE_SITE.search(line, max(0, m.start() - NEAR_CHARS), min(len(line), m.end() + NEAR_CHARS)): return True
    for c in CAP_WORDS.finditer(s):
        for m in MONEY.finditer(s, max(0, c.start() - NEAR_CHARS), min(len(s), c.end() + NEAR_CHARS)):
            a, b = min(c.start(), m.start()), max(c.end(), m.end())
            if SENTENCE_END.search(s[min(c.end(), m.end()):max(c.start(), m.start())]): continue
            if QUOTE_SITE.search(s, max(0, a - NEAR_CHARS), min(len(s), b + NEAR_CHARS)): return True
    return False

def quote_site_cap_text(text, kind):
    """Where cap text sits next to a quote-site name (_cap_text_by_a_quote_site) in a JSON string value or a line of text."""
    bad = _cap_text_by_a_quote_site
    data = _json(text) if kind == ".json" else None
    if data is not None:
        return [p for p, s in _strings(data) if bad(s)]
    return [f"line {i + 1}" for i, line in enumerate(text.split("\n")) if bad(line)]

# A withheld market value keeps no day: the day a quote was read, with the public share count, gives the cap back from any
# price history. So no sentence that holds [withheld] and market-cap words holds a day-precise date, nor does a dated amount
# ("[withheld] as of <day>"), a "(TICKER; [withheld] <day>)" cap, a cell of a market-cap table column with [withheld], or a
# note sentence of a record whose cap is withheld ("As of <day>.", "Cap as of <day> ..."). A date tied to a filing (a 10-Q
# cover's share count, a 10-K's public float, an SEC price) is fine, and so are months, years and a date inside a link.
G_MON = (r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|"
         r"Nov(?:ember)?|Dec(?:ember)?)(?![A-Za-z])")
DAY = re.compile(r"(?<![\d-])(?:19|20)\d\d-[01]\d-[0-3]\d(?!\d)"
                 r"|(?<![\w.,])[0-3]?\d(?:st|nd|rd|th)?[ -]" + G_MON + r"(?:\.?[ -](?:19|20)\d\d(?!\d))?"
                 r"|(?<!\w)" + G_MON + r"\.? [0-3]?\d(?:st|nd|rd|th)?(?![\d,.]\d|\d)(?:,? (?:19|20)\d\d(?!\d))?")
HELD = "[withheld]"
MKT_VALUE_WORDS = re.compile(CAP_WORDS.pattern + r"|\b(?:sourced|unsourced|quoted|implied|current|float|stated|reported|total)\s+caps?\b"
                             r"|^\W*caps?\b|\(caps?\b|\bcap\s+(?:as\s+of|about|around|~)|enterprise[\s_-]*values?|\bmarket\s+value"
                             r"|(?-i:(?<![A-Za-z])EV(?![A-Za-z]))(?=\s*(?:/\s*\w+|of|at|about|around|roughly|is|was|~|=|:)?\s*~?(?:\[withheld\]|US\$|\$|€|£|¥|\d))"
                             r"|\b(?:small|mid|large|micro|nano|mega)[- ]?caps?\b", re.I)
FILING_ANCHOR = re.compile(r"\b(?:10-?K|10-?Q|20-?F|40-?F|6-?K|8-?K|S-1|F-1|424B\d?|DEF\s?14A)\b|\bcover\b|\bfil(?:ing|ed)\b|\boutstanding\b"
                           r"|non-?affiliate|public\s+float|\bfloat\s+value\b|annual\s+report|prospectus|\bXBRL\b|\bcircular\b|\bRNS\b"
                           r"|\bIPO\b|(?:interim|half-year|quarterly)\s+report|\bSEC\b|\bEDGAR\b", re.I)
SEC_LINK = re.compile(r"sec\.gov/\S+", re.I)                                                           # a quote from a filing
SHARES_AT = re.compile(r"\bshares\s+(?:outstanding\s+)?(?:at|as\s+of|on)\s+~?$", re.I)                       # a share count's cover date
EVENT_AT = re.compile(r"\b(?:acquired|bought|sold|signed|announced|completed|formed|founded|merged|awarded|granted|launched|commissioned)"
                      r"\s+(?:on\s+)?~?$", re.I)                                                              # the day of an event
BALANCE_AT = re.compile(r"\b(?:net\s+debt|debt|net\s+cash|cash|leases|borrowings|balance\s+sheet)\s+(?:at|as\s+of|on)\s+~?$", re.I)
BALANCE_AFTER = re.compile(r"\s+(?:net\s+debt|debt|net\s+cash|cash|leases|borrowings|balance\s+sheet)\b", re.I)   # a period end
LINK = re.compile(r"https?://\S+|\b[\w.-]+\.(?:com|net|org|co\.jp|co\.uk|in|cn|tw|jp|de|pl|fr|it|kr|hk)/\S*", re.I)
G_SENTENCE = re.compile(r"(?<=[.!?])\s+|\n")
DATED_AMOUNT = re.compile(r"^\W*~?\[withheld\]\s+as\s+of\s", re.I)
TICKER_CAP = re.compile(r"\((?:[A-Z]{2,6}:\s?[A-Z0-9.]{1,10}|\d{4,6}(?:\.[A-Z]{2})?|[A-Z]{1,5}(?:\.[A-Z]{1,2})?)\s*;\s*~?\[withheld\][^()]{0,40}\)")
NOTE_DATE = re.compile(r"^\W*(?:as\s+of|dated)\s|\bcaps?\b", re.I)
NOTE_KEEP = ("name", "ticker", "exchange", "url", "date", "class", "currency", "market_cap_source", "label")
CAP_HELD = re.compile(r"^withheld\b")       # the note a writer leaves where it withheld a cap

def free_days(s):
    """The day-precise dates in s that are not tied to a filing and not inside a link."""
    links = [(m.start(), m.end()) for m in LINK.finditer(s)]
    out = []
    for m in DAY.finditer(s):
        a, b = m.start(), m.end()
        if any(x <= a < y for x, y in links): continue
        if FILING_ANCHOR.search(s, max(0, a - 60), a) or FILING_ANCHOR.search(s, b, min(len(s), b + 40)) or SEC_LINK.search(s, max(0, a - 150), a) \
                or SHARES_AT.search(s, max(0, a - 40), a) or EVENT_AT.search(s, max(0, a - 30), a) \
                or BALANCE_AT.search(s, max(0, a - 40), a) or BALANCE_AFTER.match(s, b): continue
        out.append(m.group(0))
    return out

def dated_withheld_sentences(s):
    """The sentences of s that date a withheld market value (see above) with a free day, and "(TICKER; [withheld] <day>)" caps."""
    if HELD not in s or not DAY.search(s): return []
    out = [m.group(0) for m in TICKER_CAP.finditer(s) if free_days(m.group(0))]
    for seg in G_SENTENCE.split(s):
        if HELD in seg and (MKT_VALUE_WORDS.search(seg) or DATED_AMOUNT.match(seg)) and free_days(seg): out.append(seg)
    return out

def _held_cap(o):
    """Whether o is a withheld cap's own record: {"value_usd": None, ..., "note": "withheld: ..."}."""
    return isinstance(o.get("note"), str) and bool(CAP_HELD.match(o["note"])) and any(k in o for k in ("value_usd", "value_local", "value"))

# In a withheld cap's own record, and in a claim about the market cap of a record whose cap is withheld (a dict whose item,
# claim or field starts with market-cap words: a recheck of the cap), the day of the quote can also be given by a weekday
# ("close on Mon [withheld]"), by a count of days from a dated filing ("price and shares dated 2 days apart", "the share count
# is dated 12 days earlier"), or by the date of a nested source ({"source": {"url": ..., "date": <day>}}). A bound ("within
# 10 days", "more than 10 days earlier") pins no day.
REL_DAY = re.compile(r"(?-i:\b(?:Mon|Tue|Tues|Wed|Thu|Thur|Thurs|Fri)(?:day)?\b|\b(?:Satur|Sun)day\b)"
                     r"|(?<!than )(?<!within )(?<!over )(?<!under )(?<!least )(?<!most )\b\d+\s+(?:trading\s+|calendar\s+|business\s+)?days?\s+"
                     r"(?:apart|before|after|earlier|later|prior)\b", re.I)
CAP_CLAIM = re.compile(r"^\W*(?:market[\s_-]*cap|mkt\.?\s*cap)", re.I)
CLAIM_KEYS = ("item", "claim", "field", "check")

def _cap_claim(o):
    return any(isinstance(o.get(k), str) and CAP_CLAIM.match(o[k]) for k in CLAIM_KEYS)

def dated_notes(data, path="$"):
    """(path, sentence) for each note sentence that dates the cap of a record whose cap is withheld (NOTE_DATE), each
    sentence with [withheld] and a free day anywhere in a withheld cap's own record (its method, fx or source quote) or in a
    claim about the cap of a record whose cap is withheld, each sentence there that gives the day another way (REL_DAY),
    the own "date" of a withheld cap's record and the date of a source nested in it."""
    out = []
    def held_strings(o, p):
        if isinstance(o, dict):
            for k, v in o.items():
                if k not in NOTE_KEEP: held_strings(v, f"{p}.{k}")
        elif isinstance(o, list):
            for i, v in enumerate(o): held_strings(v, f"{p}[{i}]")
        elif isinstance(o, str):
            out.extend((p, seg) for seg in G_SENTENCE.split(o) if (HELD in seg or NOTE_DATE.search(seg)) and free_days(seg) or REL_DAY.search(seg))
    def nested_dates(o, p):
        for k, v in o.items():
            if isinstance(v, dict):
                if isinstance(v.get("date"), str) and DAY.search(v["date"]): out.append((f"{p}.{k}.date", v["date"]))
                nested_dates(v, f"{p}.{k}")
    def walk(o, p, anc=False):
        if isinstance(o, dict):
            held = isinstance(o.get("market_cap_source"), str) and CAP_HELD.match(o["market_cap_source"]) \
                or any(isinstance(o.get(k), dict) and isinstance(o[k].get("note"), str) and CAP_HELD.match(o[k]["note"]) for k in ("market_cap", "market_cap_usd"))
            if _held_cap(o):
                if isinstance(o.get("date"), str) and DAY.search(o["date"]): out.append((f"{p}.date", o["date"]))
                nested_dates(o, p)
                held_strings(o, p)
            elif anc and _cap_claim(o):
                held_strings(o, p)
            for k, v in o.items():
                if held and isinstance(v, str) and k not in NOTE_KEEP:
                    out.extend((f"{p}.{k}", seg) for seg in G_SENTENCE.split(v) if NOTE_DATE.search(seg) and free_days(seg))
                walk(v, f"{p}.{k}", anc or bool(held))
        elif isinstance(o, list):
            for i, v in enumerate(o): walk(v, f"{p}[{i}]", anc)
    walk(data, path)
    return out

TABLE_RULE = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(?:\|\s*:?-{2,}:?\s*)*\|?\s*$")

def dated_table_cells(text):
    """(line, cell) for each cell of a markdown table column headed by market-cap words that holds [withheld] and a free day."""
    lines, out = text.split("\n"), []
    cells = lambda l: l.strip().strip("|").split("|")
    for i in range(len(lines) - 1):
        if "|" in lines[i] and TABLE_RULE.match(lines[i + 1]):
            cols = [k for k, c in enumerate(cells(lines[i])) if MKT_VALUE_WORDS.search(c)]
            j = i + 2
            while cols and j < len(lines) and lines[j].lstrip().startswith("|"):
                row = cells(lines[j])
                out += [(f"line {j + 1}", row[k]) for k in cols if k < len(row) and HELD in row[k] and free_days(row[k])]
                j += 1
    return out

def dated_withheld_values(text, kind):
    """Where a day-precise date sits with a withheld market value (see above), in a JSON document's strings and records or
    in the sentences, lines and tables of any other text."""
    data = _json(text) if kind == ".json" else None
    if data is not None:
        return [(p, x) for p, s in _strings(data) for x in dated_withheld_sentences(s)] + dated_notes(data)
    if HELD not in text: return []
    out = [(f"line {i + 1}", x) for i, line in enumerate(text.split("\n")) for x in dated_withheld_sentences(line)]
    return out + dated_table_cells(text)

STRUCTURAL_EXEMPT = ("tests/",)     # synthetic fixtures that exercise the scrub with quote-site labels (the value guard still reads them)

def structural_problems(files):
    """[(path, where, problem)] over (path, text, kind) triples outside STRUCTURAL_EXEMPT."""
    out = []
    for rel, text, kind in files:
        if rel.startswith(STRUCTURAL_EXEMPT): continue
        if kind == ".json":
            data = _json(text)
            if data is not None:
                out += [(rel, w, "cap without a public label") for w in caps_without_public_label(data)]
                out += [(rel, w, "market date without a market number") for w in dates_without_a_market_number(data)]
        elif kind == ".csv":
            out += [(rel, w, "cap without a public label") for w in csv_caps_without_public_label(rel, text)]
        out += [(rel, w, "cap text next to a quote site") for w in quote_site_cap_text(text, kind)]
        out += [(rel, w, "date next to a withheld market value") for w, _ in dated_withheld_values(text, kind)]
    return out


# ---------------------------------------------------------------- (b) the value guard: the private caps and EVs
# a figure within 1% of a cap or EV gives it away when its string value or line names the company (ticker, name or CIK;
# in JSON also through the record it sits in, in markdown through the heading above it) or uses a valuation word
VALUE_WORDS = re.compile(r"\bmarket[\s_-]*cap|\bmkt\.?\s*cap|\bvalued\b|\bvaluations?\b|\bprices\b|\bpriced\b|\bworth\b|\benterprise[\s_-]*value", re.I)
EV_WORD = re.compile(r"(?<![A-Za-z])EV(?![A-Za-z])")
# a multiple ("46x", "46.0 times", "P/E of 46"): a cap divided by a public earnings or revenue figure, or the multiple of
# revenue the site's reverse-valuation calculator shows (see calculator_factors)
MULTIPLE = re.compile(r"(?<![\w.$])~?(?P<num>\d+(?:\.\d+)?)\s?(?:x|×|times)(?![A-Za-z0-9])"
                      r"|\bP\s?/\s?E(?:\s+(?:ratio|multiple))?(?:\s+of)?\s*~?(?P<pe>\d+(?:\.\d+)?)", re.I)
# a sales multiple, labelled ("EV/revenue 22.7", "P/S 12x"): a cap or EV divided by public revenue
SALES_MULTIPLE = re.compile(r"\b(?:EV|P|price|market\s*cap)\s*/\s*(?:revenue|sales|S)\b[^0-9\n]{0,15}?(?P<num>\d+(?:\.\d+)?)", re.I)
ID_KEYS = ("ticker", "tickers", "symbol", "name", "company", "issuer", "cik", "id", "subject", "object", "counterparty")
# a figure in another currency ("JPY 3,142M", "¥3.14B", "HK$3.14B", "3,142M yen") is not a USD cap or EV
FOREIGN_BEFORE = re.compile(r"(?:(?<![A-Za-z])(?:JPY|RMB|CNY|CNH|EUR|GBP|KRW|TWD|INR|CHF|SEK|NOK|DKK|HKD|SGD|AUD|CAD|ILS|PLN|BRL|MXN|ZAR)|[¥€£₩₹])\s?~?$")
FOREIGN_DOLLAR = re.compile(r"(?<![A-Za-z])(?:NT|HK|A|C|S|R)$")
FOREIGN_AFTER = re.compile(r"\s?(?:yen|euros?|pounds?|yuan|renminbi|won|rupees?|(?:JPY|RMB|CNY|EUR|GBP|KRW|TWD|INR)\b)", re.I)
LEGAL = re.compile(r"[\s,]+(?:inc|incorporated|corp|corporation|co|company|ltd|limited|plc|llc|lp|sa|ag|nv|se|holdings?|group)\.?$", re.I)
GENERIC = re.compile(r"\s+(?:semiconductors?|technolog(?:y|ies)|systems|energy|industries|international)$", re.I)
NEAR = 0.01            # within 1%
PIN = 0.02             # a multiple tested against the extra bases must be written finely enough to pin a figure within 2%
WINDOW = 100           # characters either side of a figure that an allowlist context must fall in

def name_stems(name):
    """'ALPHA & OMEGA SEMICONDUCTOR Ltd' -> {'ALPHA & OMEGA SEMICONDUCTOR', 'ALPHA & OMEGA'}: legal suffixes off, and a
    trailing generic word off; stems shorter than three characters are dropped."""
    s = (name or "").strip()
    while True:
        t = LEGAL.sub("", s).strip()
        if t == s: break
        s = t
    out = {s}
    g = GENERIC.sub("", s).strip()
    if g != s and len(g) >= 4: out.add(g)
    return {x for x in out if len(x) >= 3}

def company_rx(ticker, names=(), cik=None):
    """The ticker (case kept), each name stem (any case from four characters, '&' or 'and'), and the CIK digits."""
    b, e = r"(?<![A-Za-z0-9])", r"(?![A-Za-z0-9])"
    parts = [b + re.escape(ticker) + e] if ticker else []
    for n in names:
        for s in sorted(name_stems(n)):
            body = r"\s+".join(r"(?:&|and)" if w.lower() in ("&", "and") else re.escape(w) for w in s.split())
            parts.append(b + ("(?i:" + body + ")" if len(s) >= 4 else body) + e)
    if cik and str(cik).strip().isdigit(): parts.append(r"(?<!\d)0*" + str(int(cik)) + r"(?!\d)")
    return re.compile("|".join(parts) or r"(?!)")

class Target:
    """A private figure to guard: a cap or an EV, with its company and the public earnings and revenue a multiple of it
    would be taken against. revenue is the trailing revenue (for a labelled sales multiple); revenues are more public
    revenue bases (the latest quarter x 4, ...). A multiple written next to the company is tested against every base
    (earnings and revenue) times every factor (1, and the calculator's, see calculator_factors)."""
    def __init__(self, kind, value, ticker, names=(), cik=None, earnings=(), revenue=None, revenues=(), factors=(1.0,)):
        self.kind, self.value, self.ticker = kind, int(round(value)), ticker
        self.earnings = [e for e in earnings if e and e > 0]
        self.revenue = revenue if revenue and revenue > 0 else None
        self.revenues = sorted({r for r in [self.revenue] + list(revenues) if r and r > 0})
        self.factors = sorted(set(factors) | {1.0})
        self.multiple_bases = sorted({b * f for b in set(self.earnings) | set(self.revenues) for f in self.factors})
        self.rx = company_rx(ticker, names, cik)
    def near(self, x):
        return x is not None and abs(x - self.value) <= NEAR * self.value
    def multiple_of(self, m, bases):
        """Whether the multiple m, as written (a string), recovers this figure from one of the bases, allowing for the
        rounding of the multiple itself."""
        v = float(m); half = 0.5 * 10 ** -(len(m.split(".")[1]) if "." in m else 0)
        return any(abs(v * x - self.value) <= NEAR * self.value + half * x for x in bases)

# ---- the site's reverse-valuation calculator (sectors/datacenter/site/index.html)
# It shows "Versus trailing 12-month revenue" and "Versus latest quarter x 4" as (cap * m / (pe * mg) / base).toFixed(1)
# for a return m and a future P/E pe picked from its menus, at its net margin mg: a multiple shown there gives the cap
# back as multiple * base * (pe * mg / m). The menus and the default margin are read from the page itself.
SITE_PAGE = os.path.join(REAL_ROOT, "sectors", "datacenter", "site", "index.html")
CALC_FORMULA = ("fut=cap*m*(1+dlp/100),ni=fut/pe,rev=ni/mg", "(rev/ttm).toFixed(1)", "(rev/q4).toFixed(1)")

def calculator_options(html):
    """(returns, P/Es, default net margin as a fraction, default return, default P/E) of the calculator, read from the
    page's markup; None when the markup is not found."""
    def menu(i):
        m = re.search(r'id="' + i + r'">\$\{\[([\d.,\s]+)\]\.map\(x=>`<option \$\{x===([\d.]+)\?', html or "")
        return ([float(x) for x in m.group(1).split(",")], float(m.group(2))) if m else (None, None)
    (ms, m0), (pes, pe0) = menu("rv-m"), menu("rv-pe")
    mg = re.search(r'id="rv-mg"[^>]*?\bvalue="([\d.]+)"', html or "")
    if not (ms and pes and mg): return None
    return ms, pes, float(mg.group(1)) / 100, m0, pe0

def calculator_factors(opts):
    """pe * mg / m for every return m and P/E pe on the calculator's menus, at its default margin: a multiple the
    calculator shows times its revenue base times one of these is the cap."""
    if not opts: return ()
    ms, pes, mg = opts[:3]
    return tuple(sorted({pe * mg / m for m in ms for pe in pes}))

def _read(path):
    try:
        with open(path, encoding="utf-8") as fh: return fh.read()
    except OSError: return None

CALC = calculator_options(_read(SITE_PAGE))
CALC_FACTORS = calculator_factors(CALC)

def pins(m):
    """Whether a multiple as written (a string) is fine enough to pin a figure within PIN: its rounding (half a unit of
    its last digit) is at most PIN of it. "41.0", "4.6" and "46" are; "2.4", "6" and "13" are not. A multiple that
    coarse gives no figure away, and against dozens of bases times factors it would match one by chance."""
    v = float(m); half = 0.5 * 10 ** -(len(m.split(".")[1]) if "." in m else 0)
    return v > 0 and half <= PIN * v

def _load(path):
    try:
        with open(path, encoding="utf-8") as fh: return json.load(fh)
    except (OSError, ValueError): return None

def private_targets(root=REAL_ROOT):
    """The caps in private/research/market_data/quotes.csv and the EVs worked out from them (the private discovered.json
    twins), each with its company's names and CIK and its public TTM net income and revenue (the tracked discovered.json:
    revenue_ttm, revenue, and the latest quarter x 4). None when the private quotes file is missing."""
    import csv, glob
    pq = os.path.join(root, "private", "research", "market_data", "quotes.csv")
    if not os.path.exists(pq): return None
    caps = {}
    with open(pq, newline="") as fh:
        for r in csv.DictReader(fh):
            if (r.get("market_cap") or "").strip():
                caps.setdefault(r["ticker"].strip().upper(), set()).add(int(float(r["market_cap"])))
    info = {t: dict(names=set(), cik=None, evs=set(), earnings=set(), revenue=None, revenues=set()) for t in caps}
    num = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool) and x > 0
    for tw in sorted(glob.glob(os.path.join(root, "private", "sectors", "*", "data", "discovered.json"))):
        full = _load(tw) or {}
        pub = _load(os.path.join(root, os.path.relpath(tw, os.path.join(root, "private")))) or {}
        pub_by_cik = {c.get("cik"): c for c in pub.get("companies", [])}
        for c in full.get("companies", []):
            for t in {x.upper() for x in c.get("tickers") or []} & set(caps):
                i, m, pc = info[t], c.get("metrics") or {}, pub_by_cik.get(c.get("cik")) or {}
                i["names"] |= {x for x in (c.get("name"), pc.get("name")) if x}
                i["cik"] = i["cik"] or c.get("cik")
                ev = m.get("enterprise_value")
                if isinstance(ev, (int, float)) and not isinstance(ev, bool) and ev > 0 and not public_label(m.get("market_source")):
                    i["evs"].add(int(round(ev)))
                f = pc.get("fundamentals") or {}
                for e in (f.get("net_income_ttm"), (pc.get("netIncome") or {}).get("val")):
                    if num(e): i["earnings"].add(float(e))
                rev = f.get("revenue_ttm") if isinstance(f.get("revenue_ttm"), (int, float)) else (pc.get("revenue") or {}).get("val")
                if num(rev): i["revenue"] = float(rev)
                for r in (f.get("revenue_ttm"), (pc.get("revenue") or {}).get("val"), f.get("revenue_q") * 4 if num(f.get("revenue_q")) else None):
                    if num(r): i["revenues"].add(float(r))
    out = []
    for t in sorted(caps):
        i = info[t]
        out += [Target("cap", v, t, i["names"], i["cik"], i["earnings"], i["revenue"], i["revenues"], CALC_FACTORS) for v in sorted(caps[t])]
        out += [Target("ev", v, t, i["names"], i["cik"], (), i["revenue"], i["revenues"]) for v in sorted(i["evs"])]
    return out

def _foreign(s, m):
    """Whether the money figure m in s is in another currency."""
    a, b = m.start(), m.end()
    if m.group(0).startswith("$"): return bool(FOREIGN_DOLLAR.search(s[max(0, a - 3):a]))
    return bool(FOREIGN_BEFORE.search(s[max(0, a - 6):a]) or FOREIGN_AFTER.match(s, b))

def _window(s, a, b):
    return s[max(0, a - WINDOW): b + WINDOW]

def unit_leaks(s, ctx, targets):
    """[(what, window)] for the targets one JSON string value or one line of text gives away. ctx is text that can name
    its company: the ids of the JSON record it sits in, or the markdown heading above the line."""
    if not DIGIT.search(s): return []
    if "\\" in s: s = re.sub(r"\\([.$])", r"\1", s)                    # a figure escaped in a regex literal ("12\\.5×", "\\$4M") reads as written
    out, valued, named = [], None, {}
    def names(t):
        if t.ticker not in named: named[t.ticker] = bool(t.rx.search(s) or (ctx and t.rx.search(ctx)))
        return named[t.ticker]
    for m in BARE.finditer(s):                                        # the exact integer, in any form, anywhere
        n = as_int(m.group("num"))
        if n and n >= 10**6:
            out += [(f"exact {t.kind} ({t.ticker})", _window(s, m.start(), m.end())) for t in targets if n == t.value]
    for m in MONEY.finditer(s):                                       # a rounded figure, with the company or a valuation word
        x = as_amount(m.group("n1") or m.group("n2"), m.group("s1") or m.group("s2"))
        for t in targets:
            if t.near(x) and not _foreign(s, m):
                if valued is None: valued = bool(VALUE_WORDS.search(s) or EV_WORD.search(s))
                if valued or names(t): out.append((f"rounded {t.kind} ({t.ticker})", _window(s, m.start(), m.end())))
    for rx in (KEYED, KEYED_DICT):                                    # a rounded figure under a cap-like key
        for m in rx.finditer(s):
            x = as_amount(m.group("num"), m.group("scale"), m.group("mul"))
            out += [(f"rounded {t.kind} ({t.ticker}) under a cap key", _window(s, m.start(), m.end())) for t in targets if t.near(x)]
    for m in MULTIPLE.finditer(s):                                    # a multiple next to the company
        k = m.group("num") or m.group("pe")
        for t in targets:
            if t.kind == "cap" and t.earnings and t.multiple_of(k, t.earnings):
                if names(t): out.append((f"earnings multiple ({t.ticker})", _window(s, m.start(), m.end())))
            elif t.multiple_bases and pins(k) and t.multiple_of(k, t.multiple_bases) and names(t):
                out.append((f"revenue or calculator multiple ({t.ticker})", _window(s, m.start(), m.end())))
    for m in SALES_MULTIPLE.finditer(s):                              # a sales multiple next to the company
        out += [(f"sales multiple ({t.ticker})", _window(s, m.start(), m.end())) for t in targets
                if t.revenues and t.multiple_of(m.group("num"), t.revenues) and names(t)]
    return out

def _ids(d):
    vals = []
    for k in ID_KEYS:
        v = d.get(k)
        if isinstance(v, str) and len(v) <= 200: vals.append(v)
        elif isinstance(v, list): vals += [x for x in v if isinstance(x, str) and len(x) <= 200]
    return " | ".join(vals)

def _siblings(d):
    return " | ".join(v for v in d.values() if isinstance(v, str) and len(v) <= 80)

def json_leaks(data, targets):
    """[(path, what, window)] for a parsed JSON document: a number equal to a target under any key, a number within 1% of
    one under a cap-like key (a dict cap's value too), and every string value as a unit (with its record's ids). The
    window of a number is its path, key, record ids and the short strings beside it."""
    out = []
    def walk(o, p, ids, key, cap, sib=""):
        if isinstance(o, dict):
            ids, sib = _ids(o) or ids, _siblings(o)
            for k, v in o.items():
                kl = k.lower() if isinstance(k, str) else ""
                walk(v, f"{p}.{k}", ids, kl, kl in CAP_KEYS or (cap and kl in ("value", "value_usd", "value_local")), sib)
        elif isinstance(o, list):
            for i, v in enumerate(o): walk(v, f"{p}[{i}]", ids, key, cap, sib)
        elif isinstance(o, bool) or o is None:
            return
        elif isinstance(o, (int, float)):
            if not math.isfinite(o): return
            for t in targets:
                if round(o) == t.value: out.append((p, f"exact {t.kind} ({t.ticker})", f"{p} | {key} | {ids} | {sib}"))
                elif cap and t.near(o): out.append((p, f"rounded {t.kind} ({t.ticker}) under a cap key", f"{p} | {key} | {ids} | {sib}"))
        elif isinstance(o, str):
            if cap:
                out.extend((p, f"rounded {t.kind} ({t.ticker}) under a cap key", f"{p} | {key} | {ids} | {sib}") for x in _number_leaves(o) for t in targets if t.near(x))
            out.extend((p, what, w) for what, w in unit_leaks(o, ids, targets))
    walk(data, "$", "", "", False)
    return out

def text_leaks(text, kind, targets):
    """[(where, what, window)] for a text file, line by line (a markdown line also with the heading above it); a CSV
    also by its cap-like columns."""
    out, heading = [], ""
    for i, line in enumerate(text.split("\n")):
        if kind == ".md" and line.startswith("#"): heading = line
        out += [(f"line {i + 1}", what, w) for what, w in unit_leaks(line, heading, targets)]
    if kind == ".csv":
        import csv, io
        try: rows = list(csv.DictReader(io.StringIO(text)))
        except csv.Error: rows = []
        for i, r in enumerate(rows):
            for k, v in r.items():
                if isinstance(k, str) and k.strip().lower() in CAP_KEYS and isinstance(v, str):
                    out += [(f"row {i + 2} {k}", f"rounded {t.kind} ({t.ticker}) under a cap key", f"{k} | {v}") for x in _number_leaves(v) for t in targets if t.near(x)]
    return out

def value_leaks(files, targets):
    """[(path, where, what, window)] over (path, text, kind) triples."""
    out = []
    for rel, text, kind in files:
        data = _json(text) if kind == ".json" else None
        found = json_leaks(data, targets) if data is not None else text_leaks(text, kind, targets)
        out += [(rel, where, what, w) for where, what, w in found]
    return out

# ---- test files, checked harder: a test file is code and comments, so a figure in it needs no company or valuation word
# beside it to count. Flagged, when written finely enough to pin a figure (pins_digits): a money figure in another currency
# ("¥3.14B", "HK$3.14B", "JPY 3,142M", "3,142M yen") within 1% of a target, and a money figure in any currency or a literal
# of a million or more that is a target at the digits it shows ("$3.1B", "3,142M", "3140000000"); and a labelled sales or
# earnings multiple ("EV/revenue N", "P/S N", "P/E of N") that gives a target back from its company's public revenue or
# earnings. A public figure that is a target at its digits by chance is allowlisted in the private allowlist file.
def pins_digits(num):
    """Whether a figure as written ("3.14", "3,142", "3140000000", "3.1e9") is fine enough to pin a value within PIN: half a
    unit of its last significant digit is at most PIN of its significant digits ("3.1" is, "3e9" and "1.3e9" are not)."""
    d = _decimal(num)
    if d is None or d <= 0: return False
    digits = int("".join(map(str, d.normalize().as_tuple().digits)))
    return digits > 0 and 0.5 <= PIN * digits

def at_its_digits(t, x, num, scale=None):
    """Whether the amount x, written as num (with a scale word), is target t rounded to the digits num shows."""
    from decimal import Decimal
    d = _decimal(num)
    if x is None or d is None: return False
    half = 0.5 * float(Decimal(1).scaleb(d.normalize().as_tuple().exponent)) * (SCALE[scale.lower()] if scale else 1)
    return abs(x - t.value) <= half * (1 + 1e-9)

def leaks_in_a_test_file(text, targets):
    """[(where, what, line)] for the text of a test file (see above)."""
    out = []
    for i, line in enumerate(text.split("\n")):
        if not DIGIT.search(line): continue
        if "\\" in line: line = re.sub(r"\\([.$])", r"\1", line)
        where = f"line {i + 1}"
        for m in MONEY.finditer(line):
            num, scale = m.group("n1") or m.group("n2"), m.group("s1") or m.group("s2")
            x = as_amount(num, scale)
            if not (x and x >= 10**6 and pins_digits(num)): continue
            foreign = _foreign(line, m)
            out += [(where, f"{t.kind} ({t.ticker}) as a {'foreign ' if foreign else ''}money figure", line) for t in targets
                    if (foreign and t.near(x)) or at_its_digits(t, x, num, scale)]
        for m in BARE.finditer(line):
            num = m.group("num"); x = as_amount(num)
            if x and x >= 10**6 and pins_digits(num):
                out += [(where, f"{t.kind} ({t.ticker}) as a literal", line) for t in targets if at_its_digits(t, x, num)]
        for m in SALES_MULTIPLE.finditer(line):
            k = m.group("num")
            if pins(k): out += [(where, f"sales multiple of a {t.kind} ({t.ticker})", line) for t in targets if t.revenues and t.multiple_of(k, t.revenues)]
        for m in MULTIPLE.finditer(line):
            k = m.group("pe")
            if k and pins(k): out += [(where, f"P/E of a cap ({t.ticker})", line) for t in targets if t.kind == "cap" and t.earnings and t.multiple_of(k, t.earnings)]
    return out

# The value guard's allowlist (public figures the guard flags, each keyed by a file and a context regex that must sit within
# WINDOW characters of the figure) is kept in a private file: a public list would point at figures near the private values.
ALLOW_FILE = os.path.join(REAL_ROOT, "private", "tests", "value_guard_allow.json")

def load_allow(path=ALLOW_FILE, key="allow"):
    """[(file, context regex)] from the private allowlist file ({"allow": [{"file", "context", ...}]}, and "allow_tests" for
    the harder check of test files, whose context is searched in the figure's line); () when it is missing."""
    data = _load(path)
    entries = data.get(key) if isinstance(data, dict) else None
    return tuple((e["file"], e["context"]) for e in entries or () if isinstance(e, dict) and e.get("file") and e.get("context"))

def allowed(rel, window, allow=()):
    return any(rel == f and re.search(c, window) for f, c in allow)


# A test file says nothing about what its own history holds (the deleted lines of a pushed commit are public too): it runs
# no "git show" of a file at a commit, and no comment says that a file held or labelled a figure at some time in the past.
HISTORY_POINTER = re.compile(r"git\s+show\s+[0-9a-f]{7,40}:|[\"']show[\"']\s*,\s*[\"'][0-9a-f]{7,40}:|\bonce\s+(?:held|labell?ed|carried|listed|kept|stored)\b", re.I)

class TestStructuralGuards(unittest.TestCase):
    """(a) No values needed: run everywhere, never skipped."""
    @classmethod
    def setUpClass(cls):
        cls.files = repo_text()
        cls.problems = structural_problems(cls.files)

    def test_the_scan_sees_the_repo(self):
        names = {f for f, _, _ in self.files}
        self.assertGreater(len(names), 100)
        for f in ("sectors/datacenter/site/chain.json", "sectors/datacenter/data/passages.json.gz", "tests/test_quotes_private.py",
                  "sectors/datacenter/data/discovered.json"):
            self.assertIn(f, names)

    def test_no_tracked_cap_without_a_public_label(self):
        bad = [x for x in self.problems if x[2] == "cap without a public label"]
        self.assertEqual(bad, [], "a number under a cap-like key whose label is not an SEC filing or the public typed quotes.csv row")

    def test_no_tracked_market_date_without_a_market_number(self):
        bad = [x for x in self.problems if x[2] == "market date without a market number"]
        self.assertEqual(bad, [], "a market date next to a null or withheld cap")

    def test_no_tracked_cap_text_next_to_a_quote_site(self):
        bad = [x for x in self.problems if x[2] == "cap text next to a quote site"]
        self.assertEqual(bad, [], "market-cap text with a figure next to a quote-site name")

    def test_no_tracked_date_next_to_a_withheld_market_value(self):
        bad = [x for x in self.problems if x[2] == "date next to a withheld market value"]
        self.assertEqual(bad, [], "a day-precise date in a sentence with a withheld market value: it dates the quote")

    def test_the_value_guard_allowlist_is_private(self):
        rel = os.path.relpath(ALLOW_FILE, REAL_ROOT)
        self.assertTrue(rel.startswith("private" + os.sep), rel)
        self.assertNotIn(rel.replace(os.sep, "/"), {f for f, _, _ in self.files})          # not tracked, not about to be
        try: r = subprocess.run(["git", "check-ignore", "-q", rel], cwd=REAL_ROOT)
        except OSError: return
        if r.returncode in (0, 1): self.assertEqual(r.returncode, 0, "private/tests/value_guard_allow.json is not ignored by git")
        with open(os.path.abspath(__file__), encoding="utf-8") as fh: own = fh.read()
        self.assertIsNone(re.search(r"^ALLOW\s*=", own, re.M))                       # no allowlist in this (public) file

    def test_the_calculator_the_guard_models_is_on_the_page(self):
        page = _read(SITE_PAGE)
        self.assertIsNotNone(page)
        self.assertIsNotNone(CALC, "the calculator's return and P/E menus or its margin box were not found in index.html")
        ms, pes, mg, m0, pe0 = CALC
        self.assertTrue(ms and pes and 0 < mg < 1 and m0 in ms and pe0 in pes)
        for f in CALC_FORMULA:
            self.assertIn(f, page, "the calculator's formula changed: update calculator_factors and CALC_FORMULA")

    def test_no_test_file_points_into_its_own_history(self):
        bad = [(rel, m.group(0)) for rel, text, _ in self.files if rel.startswith("tests/") for m in HISTORY_POINTER.finditer(text)]
        self.assertEqual(bad, [], "a test file shows a file at a commit, or says what a file held in the past")
        once, sha = "once", "0123abc"
        for s in (f"# the forms a test file {once} held a cap in", f"The private file {once} labelled the caps",
                  f'subprocess.run(["git", "show", "{sha}:tests/test_x.py"])', f"git show {sha}def:tests/test_x.py"):
            self.assertTrue(HISTORY_POINTER.search(s), s)
        for s in ("Regression checks (findings on commit 0123abc)", "read once per test run", "git show HEAD --stat", "held once a year"):
            self.assertIsNone(HISTORY_POINTER.search(s), s)

    def test_this_file_holds_no_digest(self):
        with open(os.path.abspath(__file__), encoding="utf-8") as fh: own = fh.read()
        self.assertIsNone(re.search(r"(?<![0-9A-Za-z])[0-9a-fA-F]{32,}(?![0-9A-Za-z])", own))
        self.assertIsNone(re.search(r"^\s*(?:import|from)\s+hashlib\b", own, re.M))


class TestStructuralGuardsOnSynthetic(unittest.TestCase):
    """The structural guards themselves, on synthetic records."""
    SEC = "https://www.sec.gov/Archives/edgar/data/1/0001.htm"

    # the date guard: synthetic sentences (Acme, Beta, Gamma; dates in 2031)
    DATED = ["Acme (NASDAQ:ACME) has a market cap of [withheld] (2031-03-14).", "Market cap [withheld] on 14 Mar 2031.",
             "[withheld] as of ~2031-03-14 (converted).", "- Gamma (WSE:GMA; [withheld] 2031-03-07)", "mkt cap ~[withheld] on Mar 14",
             "The [withheld] figure is the upstream record's market cap at Mar 14, 2031; not re-verified.",
             "EV ~[withheld] at 2031-03-14.", "The only sourced caps are Acme [withheld] (2031-03-14) and Beta [withheld].",
             "Acme: market_cap_usd [withheld], dated 14-Mar-2031", "A small-cap at [withheld] on 2031-03-14 (aggregator)."]
    UNDATED = ["Shares outstanding on 2031-02-03 (10-Q cover) times a price gives a market cap of [withheld].",
               "The 10-K's [withheld] (2030-06-28) is public float, not market cap.", "Market cap [withheld] in Mar 2031.",
               "Market cap [withheld] in 2031.", "Market cap [withheld], https://quotes.example.com/2031-03-14/acme",
               "Revenue was $5M on 2031-03-14.", "Market cap [withheld]. Revenue grew on 2031-03-14.",
               "Beta was acquired on 2031-03-14 for an EV of [withheld].", "SEC data gives a [withheld] closing price on 2031-03-14.",
               "EV ~[withheld] = market cap [withheld] + net debt at 2031-03-31.", "Market cap [withheld] (2031-03).",
               "EV and industrial motors, formed 2031-03-14; [withheld] each.", "Market cap [withheld]."]

    def test_a_date_next_to_a_withheld_market_value_is_caught(self):
        for s in self.DATED:
            self.assertTrue(dated_withheld_sentences(s), s)
            self.assertTrue(dated_withheld_values(json.dumps(dict(note=s)), ".json"), s)
            self.assertTrue(dated_withheld_values("# Acme\n\n" + s + "\n", ".md"), s)
        for s in self.UNDATED:
            self.assertEqual(dated_withheld_sentences(s), [], s)
            self.assertEqual(dated_withheld_values(json.dumps([s]), ".json"), [], s)
            self.assertEqual(dated_withheld_values(s, ".md"), [], s)

    def test_a_dated_note_of_a_record_whose_cap_is_withheld_is_caught(self):
        held = dict(market_cap_usd=None, market_cap_source=L.CAP_WITHHELD)
        for note in ("As of 2031-03-14. Gearing for one OEM.", "Cap as of 2031-03-14 (upstream record).", "Market cap as of 14 Mar 2031."):
            self.assertEqual(dated_notes(dict(rows=[dict(held, name="Acme", note=note)])), [("$.rows[0].note", note.split(". ")[0] + ("." if ". " in note else ""))])
            self.assertTrue(dated_notes(dict(name="Acme", market_cap=dict(value_usd=None, note=L.CAP_WITHHELD), why=note)), note)
        cap = dict(value_usd=None, currency="USD", note=L.CAP_WITHHELD, date=None, method="Price: close of [withheld] from a quote page.",
                   source=dict(url="https://quotes.example.com/2031-03-14", quote="Acme Stock Price: [withheld] Close [withheld]"))
        self.assertEqual(dated_notes(dict(name="Acme", market_cap=cap)), [])
        self.assertEqual(dated_notes(dict(name="Acme", market_cap=dict(cap, date="2031-03-14"))), [("$.market_cap.date", "2031-03-14")])
        self.assertEqual(dated_notes(dict(name="Acme", market_cap=dict(cap, method="Price: close of [withheld] on 2031-03-14."))),
                         [("$.market_cap.method", "Price: close of [withheld] on 2031-03-14.")])
        self.assertEqual(dated_notes(dict(name="Acme", market_cap=dict(cap, source=dict(quote="Acme Stock Price: Mar 14 Close [withheld]")))),
                         [("$.market_cap.source.quote", "Acme Stock Price: Mar 14 Close [withheld]")])
        self.assertEqual(dated_notes(dict(name="Acme", market_cap=dict(cap, method="Shares: [withheld] outstanding as of 2031-02-03 (10-Q cover)."))), [])
        self.assertEqual(dated_notes(dict(name="Acme", market_cap=dict(cap, note=None, date="2031-03-14"))), [])     # not withheld
        for rec in (dict(held, name="Acme", note="Gearing for one OEM. Q3 revenue $73M, filed 2031-03-01."),   # no cap date
                    dict(held, name="Acme", note="Cap (upstream record)."),
                    dict(held, name="Acme", date="2031-03-14", url="https://quotes.example.com/2031-03-14"),      # a date or link field
                    dict(name="Acme", market_cap_usd=None, note="As of 2031-03-14."),                              # nothing withheld
                    dict(name="Acme", market_cap_usd=1.2e9, market_cap_source=self.SEC, note="As of 2031-03-14.")):
            self.assertEqual(dated_notes(rec), [], rec)

    def test_a_weekday_a_day_count_or_a_source_date_of_a_withheld_cap_is_caught(self):
        cap = dict(value_usd=None, currency="USD", note=L.CAP_WITHHELD, date=None, method="Price: close of [withheld] from a quote page.",
                   source=dict(url="https://quotes.example.com/acme", quote="Acme Stock Price: [withheld] Close [withheld]", date=None))
        self.assertEqual(dated_notes(dict(name="Acme", market_cap=cap)), [])
        self.assertEqual(dated_notes(dict(name="Acme", market_cap=dict(cap, source=dict(cap["source"], date="2031-03-14")))),
                         [("$.market_cap.source.date", "2031-03-14")])
        for method in ("Price x shares, dated 2 days apart (within the 10-day rule).", "Price: close of [withheld] on Mon [withheld].",
                       "The share count is dated 12 days earlier.", "Price: the Friday close.", "The two dates are 9 trading days apart."):
            self.assertEqual(dated_notes(dict(name="Acme", market_cap=dict(cap, method=method))), [("$.market_cap.method", method)], method)
        for method in ("Both inputs are dated within 10 days of each other.", "The share count is dated more than 10 days earlier.",
                       "Price: [withheld] close; a peer is Sun Hydraulics.", "Shares: [withheld] as of 2031-02-03 (10-Q cover), 30 days of trading."):
            self.assertEqual(dated_notes(dict(name="Acme", market_cap=dict(cap, method=method))), [], method)
        # a recheck of the cap in the record whose cap is withheld: its dated withheld quote and its day count
        note = "So the 'Mar 14 Close [withheld]' quote is unconfirmed. The price and share dates are 2 days apart. Revenue is right."
        rec = dict(name="Acme", market_cap=cap, recheck=dict(checks=[dict(item="Market cap: [withheld] USD", note=note)]))
        self.assertEqual(dated_notes(rec), [("$.recheck.checks[0].note", "So the 'Mar 14 Close [withheld]' quote is unconfirmed."),
                                            ("$.recheck.checks[0].note", "The price and share dates are 2 days apart.")])
        self.assertEqual(dated_notes(dict(rec, recheck=dict(checks=[dict(item="Revenue: $73M", note=note)]))), [])      # not about the cap
        self.assertEqual(dated_notes(dict(rec, market_cap=dict(cap, note=None, value_usd=1.2e9))), [])                 # the cap is not withheld
        # what the engine writes for such a record is clean, and keeps a bound
        out = L._cut_held(dict(cap, date="2031-03-14", source=dict(cap["source"], date="2031-03-14"),
                               method="Price x shares, dated 2 days apart (within the 10-day rule). Price: close of [withheld] on Mon [withheld]."))
        self.assertEqual(dated_notes(dict(name="Acme", market_cap=out)), [])
        self.assertIsNone(out["date"]); self.assertIsNone(out["source"]["date"]); self.assertIn("within the 10-day rule", out["method"])
        self.assertEqual(out["source"]["url"], cap["source"]["url"])

    def test_a_dated_cell_of_a_market_cap_column_is_caught(self):
        t = "| Co | Market cap | Since |\n|---|---|---|\n| Acme | [withheld] (user, 2031-03-14) | 2031-03-01 |\n| Beta | [withheld] (Mar 2031) | 2030-01-02 |\n"
        self.assertEqual(dated_table_cells(t), [("line 3", " [withheld] (user, 2031-03-14) ")])
        self.assertEqual(dated_table_cells(t.replace("Market cap", "Revenue")), [])
        self.assertTrue(dated_withheld_values(t, ".md"))

    def test_the_date_guard_agrees_with_the_engine(self):
        # what the scrub writes for a sentence with a figure the guard finds clean, and the guard finds the dates the scrub cuts
        for s in self.DATED + self.UNDATED:
            raw = s.replace("[withheld]", "$1.2B")
            self.assertEqual(dated_withheld_sentences(L.redact_text(raw)), [], raw)
            self.assertEqual(dated_withheld_values(json.dumps(L.scrub(dict(x=raw))), ".json"), [], raw)
        rec = dict(name="Acme", market_cap_usd=1.2e9, market_cap_source="https://quotes.example.com/acme", note="As of 2031-03-14. Gearing.")
        self.assertTrue(dated_notes(dict(rec, market_cap_usd=None, market_cap_source=L.CAP_WITHHELD)))
        self.assertEqual(dated_notes(L.scrub(rec)), [])
        for s in self.UNDATED[:2] + self.UNDATED[4:6]:
            self.assertEqual(L.redact_text(s), s)                                                   # the dates the guard allows, the scrub keeps

    def test_public_label_is_a_filing_or_the_public_typed_row(self):
        for src in (self.SEC, PUBLIC_TYPED, dict(url=self.SEC)):
            self.assertTrue(public_label(src), src)
        for src in (None, "", "typed", "https://stockanalysis.com/stocks/x/", "csv:research/market_data/quotes.csv (user-supplied)",
                    "csv:private/research/market_data/quotes.csv (typed)", PUBLIC_TYPED + " ", self.SEC + " (yahoo)", dict(url="https://finance.yahoo.com/q")):
            self.assertFalse(public_label(src), src)
        for src in (self.SEC, PUBLIC_TYPED, None, "https://stockanalysis.com/stocks/x/", "csv:research/market_data/quotes.csv (user-supplied)"):
            self.assertEqual(public_label(src), L._public_source(src), src)          # the guard agrees with the engine

    def test_a_cap_needs_a_public_label(self):
        bad = [dict(market_cap=5e6, market_source="https://stockanalysis.com/stocks/x/"), dict(mcap=5e6), dict(market_cap="$5M"),
               dict(market_cap=5e6, market_source="csv:research/market_data/quotes.csv (user-supplied (x))"),
               dict(market_cap_usd=dict(value=5e6, source="https://finance.yahoo.com/q"), market_source=self.SEC),
               dict(marketCap=5e6, source="Yahoo Finance"), dict(enterprise_value=5e6, market_source="LSEG")]
        for rec in bad:
            self.assertEqual(len(caps_without_public_label(dict(rows=[rec]))), 1, rec)
        good = [dict(market_cap=5e6, market_source=self.SEC), dict(market_cap=5e6, market_source=PUBLIC_TYPED), dict(mcap=None, ev=None),
                dict(market_cap_usd=dict(value=5e6, source=self.SEC)), dict(market_cap_usd=dict(value=None, source="yahoo")),
                dict(public_float=5e6, revenue=5e6), dict(market_cap=0)]
        for rec in good:
            self.assertEqual(caps_without_public_label(dict(rows=[rec])), [], rec)

    def test_a_csv_cap_needs_a_public_label(self):
        typed = HEAD + "AAA,,2026-12-01,,5000000,typed\n"
        self.assertEqual(csv_caps_without_public_label("research/market_data/quotes.csv", typed), [])
        self.assertEqual(csv_caps_without_public_label("research/other.csv", typed), ["row 2"])          # typed only in the public file
        self.assertEqual(csv_caps_without_public_label("research/market_data/quotes.csv", HEAD + "AAA,,2026-12-01,,5000000,user-supplied (stockanalysis.com)\n"), ["row 2"])
        self.assertEqual(csv_caps_without_public_label("x.csv", HEAD + f"AAA,,2026-12-01,,5000000,{self.SEC}\n"), [])
        self.assertEqual(csv_caps_without_public_label("x.csv", HEAD + "AAA,12.5,2026-12-01,,,typed\n"), [])   # no cap

    def test_a_market_date_needs_a_market_number(self):
        bad = [dict(mcap=None, ev=None, pxDate="2026-12-01"), dict(market_cap=None, market_cap_date="2026-12-01"),
               dict(market_cap_usd=None, market_cap_date="2026-12-01", market_cap_source="withheld"),
               dict(withheld=WITHHELD, price_date="2026-12-01"), dict(enterprise_value=None, ev_date="2026-12-01")]
        for rec in bad:
            self.assertEqual(len(dates_without_a_market_number(dict(rows=[rec]))), 1, rec)
        good = [dict(mcap=3e9, pxDate="2026-12-01", pxSource=self.SEC), dict(mcap=None, ev=None, adv=2.4e6, pxDate="2026-12-01"),
                dict(mcap=None, pxDate=""), dict(mcap=None, pxDate=None), dict(date="2026-12-01", revenue=1.2e8),
                dict(price_date="2026-12-01", price=12.5)]
        for rec in good:
            self.assertEqual(dates_without_a_market_number(dict(rows=[rec])), [], rec)

    def test_cap_text_next_to_a_quote_site(self):
        self.assertTrue(quote_site_cap_text("Its market cap was $2.1B per stockanalysis.com.\n", ".md"))
        self.assertTrue(quote_site_cap_text(json.dumps(dict(why="Yahoo shows a market cap of 2.1bn")), ".json"))
        self.assertEqual(quote_site_cap_text("Its market cap was [withheld] per stockanalysis.com.\n", ".md"), [])
        self.assertEqual(quote_site_cap_text("Its market cap was $2.1B per the 10-K.\n", ".md"), [])
        self.assertEqual(quote_site_cap_text("Its market cap was $2.1B.\nSee stockanalysis.com for quotes.\n", ".md"), [])   # other line
        self.assertEqual(quote_site_cap_text(json.dumps(dict(a="market cap $2.1B", b="yahoo")), ".json"), [])          # other string
        self.assertEqual(quote_site_cap_text("The $632M raise was not rechecked. The market cap is user-supplied.\n", ".md"), [])   # no cap figure
        self.assertEqual(quote_site_cap_text("Market cap $2.1B (10-K cover). " + "x" * 150 + " Quotes: stockanalysis.com\n", ".md"), [])   # far apart
        self.assertTrue(quote_site_cap_text("Per finviz, the company is worth a market cap of ~US$ 2.1 billion.\n", ".md"))
        self.assertTrue(quote_site_cap_text("$2.1B market cap (user-supplied)\n", ".md"))
        # a line under a market-cap label is cap text throughout, across sentences; the newer quote-site names count
        note = "- Market cap: use null as current. The user's [withheld] figure is unsourced. An undated Motley Fool page shows $3.14B at $12.34 and 56.78M shares."
        self.assertTrue(quote_site_cap_text(json.dumps(dict(notes="Acme (start company)\n- Q3: revenue $31.4M.\n" + note + "\n- Share count: ...")), ".json"))
        self.assertTrue(quote_site_cap_text(note + "\n", ".md"))
        self.assertTrue(quote_site_cap_text("**Market cap:** see below. Close per heygotrade.com: $3.14B.\n", ".md"))
        self.assertTrue(quote_site_cap_text("Market caps: a fool.com/quote page gives $3.14B.\n", ".md"))
        self.assertEqual(quote_site_cap_text("- Revenue: $3.14B. An undated Motley Fool page shows the market cap.\n", ".md"), [])   # no label
        self.assertEqual(quote_site_cap_text("- Market cap: use null. An undated Motley Fool page shows [withheld] at [withheld].\n", ".md"), [])
        self.assertEqual(quote_site_cap_text("- Market cap: $3.14B (10-K cover).\n- Quotes: Motley Fool page.\n", ".md"), [])   # other line
        self.assertEqual(quote_site_cap_text("- Market cap: unknown. Revenue $3.14B per the Motley Fool transcript.\n", ".md"), [])   # a transcript
        for src in ("https://www.fool.com/quote/nyse/x/", "https://www.heygotrade.com/en/us-stock/x/", "An undated Motley Fool page",
                    "https://www.fool.com.au/quote/x/"):
            self.assertFalse(L._public_source(src), src); self.assertTrue(L.QUOTE_SRC.search(src), src)
        self.assertFalse(L.QUOTE_SRC.search("https://www.fool.com/earnings/call-transcripts/2031/01/01/x/"))   # a transcript is not a quote
        out = L.redact_text(note)
        self.assertNotIn("3.14", out); self.assertNotIn("12.34", out); self.assertIn("Motley Fool page shows [withheld]", out)


class TestValueGuard(unittest.TestCase):
    """(b) The private caps and the EVs worked out from them: in no tracked text file (a .json.gz decompressed) as the
    exact integer, as a rounded figure next to the company or a valuation word, or as an earnings, sales or calculator
    multiple next to the company. Skipped where private/research/market_data/quotes.csv is missing. The allowlist is read
    from private/tests/value_guard_allow.json (an empty one when that file is missing)."""
    @classmethod
    def setUpClass(cls):
        cls.targets = private_targets()
        cls.hits, cls.allow = None, ()
        if cls.targets:
            cls.hits = value_leaks(repo_text(), cls.targets)
            cls.allow = load_allow()

    def setUp(self):
        if self.targets is None: self.skipTest("no private quotes on this machine (the structural guards still run)")

    def test_the_targets_cover_the_private_caps_and_evs(self):
        caps = [t for t in self.targets if t.kind == "cap"]; evs = [t for t in self.targets if t.kind == "ev"]
        self.assertGreaterEqual(len(caps), 5); self.assertGreaterEqual(len(evs), 1)
        self.assertTrue(all(t.rx.pattern != r"(?!)" for t in self.targets))
        self.assertTrue(any(t.earnings for t in caps))                     # a company with positive public earnings: multiples are checked
        self.assertTrue(all(t.revenues for t in self.targets))             # every company has a public revenue base
        self.assertTrue(any(len(t.revenues) >= 2 for t in caps))           # trailing revenue and the latest quarter x 4
        self.assertTrue(CALC_FACTORS and all(set(CALC_FACTORS) <= set(t.factors) for t in caps))   # the calculator's factors

    def test_no_tracked_file_gives_a_private_cap_or_ev_away(self):
        bad = sorted({(rel, where, what) for rel, where, what, w in self.hits if not allowed(rel, w, self.allow)})
        self.assertEqual(bad, [], "a tracked file gives away a quote-site cap or an EV worked out from one")

    def test_every_allowlist_entry_is_still_needed(self):
        unused = [(f, c) for f, c in self.allow if not any(rel == f and re.search(c, w) for rel, _, _, w in self.hits)]
        self.assertEqual(unused, [], "an allowlist entry matches nothing: remove it from private/tests/value_guard_allow.json")

    def test_the_literal_forms_of_each_target_would_be_caught(self):
        # the forms a figure takes in code and prose (a plain integer, the comma form, e-notation, a rounded $B figure next to
        # the company), built here in memory from the private targets and never written to a file
        from decimal import Decimal
        for t in self.targets:
            v = t.value
            r = float(f"{v:.3g}")                                           # three significant digits: within 0.5%
            forms = {"plain integer": f"self.assertEqual(q['{t.ticker}']['market_cap'], {v})\n",
                     "comma form": f"# the cap was {v:,}.\n",
                     "e-notation": f"rec = dict(name='X', market_cap={Decimal(v).scaleb(-9).normalize():f}e9, ev=None)\n",
                     "rounded $B": f"{t.ticker} has a market cap of about ${r / 1e9:g}B.\n"}
            for what, text in forms.items():
                with self.subTest(target=f"{t.kind} {t.ticker}", form=what):
                    self.assertTrue(value_leaks([("tests/test_old.py", text, ".py")], [t]))

    def test_a_test_file_figure_in_any_currency_or_a_labelled_multiple_would_be_caught(self):
        # what a comment in a test file could hold (built here in memory from the private targets, never written to a file):
        # a figure behind or before another currency's marker at three significant digits, a USD figure at the digits it
        # shows, and a labelled sales or earnings multiple, none of them next to the company or a valuation word
        sig3 = lambda x: f"{x:.{max(0, 2 - int(math.floor(math.log10(x))))}f}"
        for t in self.targets:
            b, m = sig3(t.value / 1e9), sig3(t.value / 1e6)
            forms = {"yen before": f'# ("JPY {m}M")\n', "yen sign": f'# ("\u00a5{b}B")\n', "HK$": f'# ("HK${b}B")\n',
                     "yen after": f'# ("{m}M yen")\n', "euro sign": f"# \u20ac{b}B\n", "USD at its digits": f"# about ${b}B\n"}
            forms.update({f"sales multiple {i}": f'# ("EV/revenue {sig3(t.value / r)}")\n' for i, r in enumerate(t.revenues)})
            forms.update({f"P/E {i}": f'# ("P/E of {sig3(t.value / e)}")\n' for i, e in enumerate(t.earnings) if t.kind == "cap"})
            for what, text in forms.items():
                with self.subTest(target=f"{t.kind} {t.ticker}", form=what):
                    self.assertTrue(leaks_in_a_test_file(text, [t]))

    def test_the_calculator_multiples_of_each_cap_would_be_caught(self):
        # what the site's calculator would show next to each company (built here in memory, never written to a file)
        ms, pes, mg = CALC[:3]
        for t in (t for t in self.targets if t.kind == "cap"):
            for base in t.revenues:
                for m in ms:
                    for pe in pes:
                        x = f"{t.value * m / (pe * mg) / base:.1f}"
                        if not pins(x): continue                            # too coarse to give the cap away
                        with self.subTest(target=t.ticker, m=m, pe=pe):
                            self.assertTrue(value_leaks([("a.md", f"{t.ticker}: versus revenue {x}\u00d7\n", ".md")], [t]))


class TestValueGuardOnSynthetic(unittest.TestCase):
    """The value guard itself, on synthetic figures planted in temporary files: a cap of 3141592653 (an earnings multiple of
    46 on 68295492 of TTM net income; 120M of TTM revenue and 35M in the latest quarter) and an EV of 2718281828, for a
    company Acme Inc (ACME, CIK 123456)."""
    SYN, SYN_EV = 3141592653, 2718281828                          # synthetic: not real caps
    REV, REV_Q4 = 1.2e8, 3.5e7 * 4
    def setUp(self):
        self.tmp = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, self.tmp)
        co = dict(names={"Acme Inc"}, cik="0000123456")
        self.t = [Target("cap", self.SYN, "ACME", earnings=[68295492], revenue=self.REV, revenues=[self.REV_Q4], factors=CALC_FACTORS, **co),
                  Target("ev", self.SYN_EV, "ACME", revenue=self.REV, revenues=[self.REV_Q4], **co)]
    def put(self, rel, text):
        p = os.path.join(self.tmp, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
        if rel.endswith(".gz"):
            import gzip
            with gzip.open(p, "wt") as fh: fh.write(text)
        else:
            with open(p, "w") as fh: fh.write(text)
        return rel
    def caught(self, rel, text, allow=()):
        hits = value_leaks(text_files([self.put(rel, text)], self.tmp), self.t)
        return [h for h in hits if not allowed(h[0], h[3], allow)]

    def test_a_planted_cap_is_caught_in_every_form(self):
        n = self.SYN
        cases = {
            "a.json": json.dumps(dict(companies=[dict(metrics=dict(market_cap=float(n), market_source="x"))])),
            "b.json": json.dumps(dict(nodes=[dict(id="cik:1", mcap=n, ev=None)])),
            "c.json": json.dumps(dict(market=dict(market_cap_usd=dict(value=n, source="x")))),
            "d.json": json.dumps(dict(marketCap=f"${n:,}")),
            "e.json": '{"enterprise_value": %d, "broken json' % n,
            "f.csv": f"ticker,price,date,market_cap,source\nAAA,,2026-12-01,{n},x\n",
            "g.csv": f"Ticker,Market_Cap\nAAA,{n / 1e9}e9\n",
            "h.py": f"rec = dict(name='X', market_cap={n / 1e9}e9, ev=1)\n",
            "i.py": f"self.assertEqual(q['AAA']['market_cap'], {n})\n",
            "j.py": f"x = dict(market_cap_usd=dict(value={n:_}, source='q'))\n",
            "k.ts": f"const row = {{ mcap: {n}, ev: null }};\n",
            "l.tsx": f"<Cap marketCap={{{n / 1e9} * 1e9}} />\n",
            "m.md": f"Acme has a market cap of about ${n / 1e9}B (2026-12-01).\n",
            "n.md": f"| Co | Market cap |\n|---|---|\n| Acme | market cap ${n / 1e9:.9f}B |\n",
            "o.py": f"note = 'mkt cap US$ {n / 1e9} billion on the day'\n",
            "p.json": json.dumps(dict(why=f"Market cap {n / 1e9}bn against $120M of revenue")),
            "q.mjs": f"const mcap = {n};\n",
            "r.html": f"<td>market cap ${n / 1e9}B</td>\n",
            "s.txt": f"market_cap={n}\n",                                   # any text file, not only some extensions
            "t.json.gz": json.dumps(dict(passages=[dict(text=f"worth {n:,} dollars")])),
        }
        for rel, text in cases.items():
            self.assertTrue(self.caught(rel, text), rel)

    def test_the_exact_integer_is_caught_under_any_key_and_anywhere(self):
        n = self.SYN
        for rel, text in {"a.json": json.dumps(dict(rpo=n, public_float=float(n))), "b.json": json.dumps(dict(x=[dict(value_usd=n)])),
                          "c.py": f"x = {n:_}\n", "tests/test_v.py": f"# the cap was {n}.\n", "d.md": f"Backlog of {n:,} at year end.\n",
                          "e.json": json.dumps(dict(foo=self.SYN_EV)), "f.csv": f"a,b\n{self.SYN_EV},1\n"}.items():
            self.assertTrue(self.caught(rel, text), rel)

    def test_a_rounded_figure_is_caught_next_to_the_company_or_a_valuation_word(self):
        for rel, text in {
            "a.md": "Acme closed the year at $3.14B.\n",                          # names the company
            "b.md": "ACME: $3,150M\n",                                            # the ticker, within 1%
            "c.md": "The buyer valued the business at $3.12 billion.\n",          # a valuation word
            "d.md": "It is worth about 3.14bn.\n", "e.md": "The stock prices in $3.13B of growth.\n",
            "f.md": "### ACME Acme Widgets\n\n- note: $3.14B\n",          # the heading names the company
            "g.json": json.dumps(dict(ticker="ACME", note="about $3.14B")),     # the record names the company
            "h.json": json.dumps(dict(id="cik:0000123456", note="about $3.14B")),   # by CIK
            "i.json": json.dumps(dict(mcap=3.14e9)),                              # under a cap key: no context needed
            "j.py": "x = dict(market_cap=3.14e9)\n",
            "k.md": "Its EV is $2.72B.\n", "l.md": "Enterprise value of $2,700M at the close.\n",
            "m.md": "Market cap: My read is that $3.14B prices roughly in the contracts.\n",
            "n.json": json.dumps(dict(market_cap_usd=dict(value="$3.14B"))),
            "o.json": json.dumps(dict(a=dict(name="Acme Widgets, Inc.", b=[dict(why="$3.14B")]))),   # an enclosing record
        }.items():
            self.assertTrue(self.caught(rel, text), rel)

    def test_an_earnings_multiple_that_recovers_the_cap_is_caught(self):
        # 46 times the public TTM net income lands within 1% of the cap: '46x' next to the company gives it away
        for rel, text in {"a.md": "Acme trades at 46x trailing earnings.\n", "b.md": "ACME is on 46.0 times earnings.\n",
                          "c.md": "ACME P/E of 46 on the day.\n", "d.json": json.dumps(dict(ticker="ACME", why="46x future earnings")),
                          "e.md": "### ACME Acme Widgets\n\n- valuation 0/30 (46x earnings)\n", "f.md": "Acme: EV/revenue 22.7 at the close\n",
                          "g.md": "Acme P/S 26.2x\n"}.items():
            self.assertTrue(self.caught(rel, text), rel)
        for rel, text in {"h.md": "Other Co trades at 46x trailing earnings.\n",          # not next to the company
                          "i.md": "Acme trades at 50x trailing earnings.\n",              # another multiple
                          "j.md": "Acme grew orders 4.6x since 2019.\n",
                          "k.md": "Acme: EV/revenue 9.1 at the close\n"}.items():
            self.assertEqual(self.caught(rel, text), [], rel)

    def test_a_calculator_multiple_next_to_the_company_is_caught(self):
        # what the site's calculator would show for Acme at every return and P/E on its menus, at its default margin, against
        # trailing revenue and the latest quarter x 4 (cap * m / (pe * mg) / base, to one decimal): each gives the cap back
        self.assertTrue(CALC, "the calculator's menus were not found in the page")
        ms, pes, mg = CALC[:3]
        n = 0
        for base, label in ((self.REV, "trailing 12-month revenue"), (self.REV_Q4, "latest quarter x 4")):
            for m in ms:
                for pe in pes:
                    x = f"{self.SYN * m / (pe * mg) / base:.1f}"
                    self.assertTrue(pins(x), x)
                    for rel, text in {"a.md": f"Acme: versus {label} {x}\u00d7\n",
                                      "b.json": json.dumps(dict(ticker="ACME", why=f"the calculator shows '{x}\u00d7 current run rate'")),
                                      "c.md": f"### ACME Acme Widgets\n\n- {x} times revenue at the calculator's defaults\n"}.items():
                        with self.subTest(base=label, m=m, pe=pe, rel=rel):
                            self.assertTrue(self.caught(rel, text)); n += 1
        self.assertGreaterEqual(n, 3 * 2 * len(ms) * len(pes))
        m0, pe0 = CALC[3:5]
        x0 = f"{self.SYN * m0 / (pe0 * mg) / self.REV:.1f}"                             # at the calculator's default inputs
        self.assertTrue(self.caught("d.md", f"ACME (Acme Inc): {x0}x trailing revenue at the defaults\n"))
        for rel, text in {"e.md": f"Other Co: versus trailing 12-month revenue {x0}\u00d7\n",    # another company
                          "f.json": json.dumps(dict(ticker="OTHER", why=f"the calculator shows '{x0}\u00d7'")),
                          "g.md": "Acme: versus trailing 12-month revenue 41.0\u00d7\n",          # a multiple no base and factor gives
                          "h.md": f"Acme: versus trailing 12-month revenue {float(x0):.0f}0\u00d7\n",   # ten times too big
                          "i.md": "Acme: capacity up 3x by 2028, 2.4x revenue in backlog\n"}.items():   # too coarse to pin a figure
            self.assertEqual(self.caught(rel, text), [], rel)
        # in a regex literal of a test, escaped: "/ACME: versus trailing 12-month revenue\\s*<x>\\.<y>×/"
        esc = x0.replace(".", "\\.")
        self.assertTrue(self.caught("t.cjs", f"check('ACME', /Versus trailing 12-month revenue\\s*{esc}\u00d7\\s*trailing/.test(out));\n"))

    def test_a_test_file_is_checked_without_a_company_and_in_any_currency(self):
        # leaks_in_a_test_file: no company or valuation word needed, and no currency exempted
        for text in ('# a figure in another currency ("JPY 3,142M") is not a USD cap\n', '# ("\u00a53.14B")\n', '# ("HK$3.14B")\n',
                     '# ("3,142M yen")\n', 'x = "EUR 3.14bn"\n', '# about $3.1B\n', 'n = 3140000000\n', '# 3,142M\n',
                     '# a sales multiple, labelled ("EV/revenue 26.2")\n', '# "P/E of 46"\n', 'check(/HK\\$3\\.14B/)\n'):
            with self.subTest(text=text): self.assertTrue(leaks_in_a_test_file(text, self.t))
        for text in ('# ("\u00a53.30B")\n', '# ("HK$3B")\n', '# about $3.2B\n', 'n = 3150000000\n', '# ("EV/revenue 9.1", "P/S 12x")\n',
                     '# 46x revenue growth\n', 'x = 3141592\n', '# ("JPY 3,300M")\n'):
            with self.subTest(text=text): self.assertEqual(leaks_in_a_test_file(text, self.t), [])
        # the repo-wide guard leaves a figure in another currency alone, even next to the company; the test-file check does not
        self.assertEqual(self.caught("a.md", 'Acme: ("\u00a53.14B")\n'), [])
        self.assertTrue(leaks_in_a_test_file('Acme: ("\u00a53.14B")\n', self.t))
        self.assertTrue(pins_digits("3.14")); self.assertTrue(pins_digits("3,142")); self.assertTrue(pins_digits("3140000000"))
        self.assertTrue(pins_digits("3.1e9")); self.assertFalse(pins_digits("3e9")); self.assertFalse(pins_digits("1.3e9"))
        cap = self.t[0]
        self.assertTrue(at_its_digits(cap, 3.1e9, "3.1", "B")); self.assertFalse(at_its_digits(cap, 3.2e9, "3.2", "B"))
        self.assertTrue(at_its_digits(cap, 3140000000, "3140000000")); self.assertFalse(at_its_digits(cap, 3150000000, "3150000000"))
        lines = {"tests/test_a.py": "x = 1\n# ok: HK$3.14B by chance\n", "tests/test_b.py": "# HK$3.14B\n"}
        allow = (("tests/test_a.py", r"ok: "),)
        hits = [(rel, line) for rel, text in lines.items() for _, _, line in leaks_in_a_test_file(text, self.t)]
        self.assertEqual([rel for rel, line in hits if not allowed(rel, line, allow)], ["tests/test_b.py"])

    def test_calculator_options_and_factors(self):
        page = ('<select id="rv-m">${[2,3,5,10].map(x=>`<option ${x===5?\'selected\':\'\'}>${x}</option>`).join(\'\')}</select>'
                '<select id="rv-pe">${[10,20].map(x=>`<option ${x===20?\'selected\':\'\'}>${x}</option>`).join(\'\')}</select>'
                '<input id="rv-mg" type="number" min="1" max="60" value="10">')
        o = calculator_options(page)
        self.assertEqual(o, ([2.0, 3.0, 5.0, 10.0], [10.0, 20.0], 0.1, 5.0, 20.0))
        self.assertEqual(calculator_factors(o), tuple(sorted({pe * 0.1 / m for m in (2, 3, 5, 10) for pe in (10, 20)})))
        self.assertIsNone(calculator_options("<html></html>")); self.assertEqual(calculator_factors(None), ())
        t = Target("cap", 2e9, "ACME", revenue=1e8, factors=(0.4,))
        self.assertTrue(t.multiple_of("50.0", t.multiple_bases))                    # 50.0 x 1e8 x 0.4 = 2e9
        self.assertFalse(t.multiple_of("41.0", t.multiple_bases))
        self.assertTrue(pins("25.0")); self.assertTrue(pins("37")); self.assertFalse(pins("2.4")); self.assertFalse(pins("13"))

    def test_what_is_not_caught(self):
        n = self.SYN
        cases = {
            "a.md": "Backlog rose to $3.14B in Q3.\n",                              # rounded, no company, no valuation word
            "b.md": f"Revenue of ${n / 1e9:.2f}B.\n\nThe market cap is not given in the filing.\n",   # the cap words on another line
            "c.md": "Acme sold a unit for $3.30B.\n",                               # 5% off
            "d.json": json.dumps(dict(rpo=3.14e9, public_float=3.14e9, kind="backlog")),   # rounded, not under a cap key
            "e.json": json.dumps(dict(market_cap=n * 1.02, mcap=n * 0.98)),         # more than 1% off
            "f.py": f"market_cap={n * 1.05 / 1e9:.2f}e9\n",
            "tests/test_z.py": f"x = {n + 1}\n",                                    # a plain literal that is not the exact figure
            "g.json": json.dumps(dict(ticker="OTHER", note="about $3.14B")),       # another company's record
            "h.md": "### OTHER Other Co\n\n- backlog $3.14B\n",
            "i.json": json.dumps(dict(note="See https://example.com/x/3141592/y")), # not the figure
        }
        for rel, text in cases.items():
            self.assertEqual(self.caught(rel, text), [], rel)

    def test_the_allowlist_takes_a_file_and_a_context_near_the_figure(self):
        text = "Acme sold a unit to Infineon for $3.14B.\n"
        self.assertTrue(self.caught("a.md", text))
        self.assertEqual(self.caught("a.md", text, allow=(("a.md", r"Infineon"),)), [])
        self.assertTrue(self.caught("b.md", text, allow=(("a.md", r"Infineon"),)))                  # another file
        far = "Infineon. " + "x" * (WINDOW + 20) + " Acme was valued at $3.14B.\n"
        self.assertTrue(self.caught("a.md", far, allow=(("a.md", r"Infineon"),)))                   # the context is too far from the figure

    def test_name_stems_and_company_patterns(self):
        self.assertEqual(name_stems("ALPHA & OMEGA SEMICONDUCTOR Ltd"), {"ALPHA & OMEGA SEMICONDUCTOR", "ALPHA & OMEGA"})
        self.assertEqual(name_stems("BROADWIND, INC."), {"BROADWIND"})
        rx = company_rx("AOSL", ["ALPHA & OMEGA SEMICONDUCTOR Ltd"], "0001387467")
        for s in ("AOSL", "Alpha and Omega", "alpha & omega semiconductor", "cik:0001387467"):
            self.assertTrue(rx.search(s), s)
        for s in ("aosl", "AOSLX", "Alpha", "13874670"):
            self.assertFalse(rx.search(s), s)
        self.assertFalse(company_rx("AXTI", ["AXT INC"]).search("axt"))       # a short stem keeps its case

    def test_normalising_figures(self):
        for s, n in (("3.25e9", 3250000000), ("3,250,000,000", 3250000000), ("3_250_000_000", 3250000000), ("3250000000.0", 3250000000),
                     (".73e9", 730000000), ("0.73e9", 730000000)):
            self.assertEqual(as_int(s), n, s)
        self.assertEqual(as_int("3.25", "B"), 3250000000); self.assertEqual(as_int("730", "M"), 730000000)
        self.assertEqual(as_int("0.73", "bn"), 730000000); self.assertEqual(as_int("3.25", None, "1e9"), 3250000000)
        self.assertIsNone(as_int("2.25")); self.assertIsNone(as_int("abc")); self.assertIsNone(as_int("0"))
        for s in ("1e999999999", "1e500", "inf", "nan", "1e-999999999"): self.assertIsNone(as_int(s), s)     # returns at once
        self.assertIsNone(as_int("1", None, "1e999999999"))
        self.assertEqual(as_amount("2.47", "B"), 2.47e9); self.assertIsNone(as_amount("0")); self.assertIsNone(as_amount("1e500"))

if __name__ == "__main__":
    unittest.main()
