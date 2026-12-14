"""Listing identity in the scores and the pillar universe (D1 step 9, revised A2): a company is scored and priced on its
equity_ticker (the exchange-listed, else OTC, line a cover page types common, ordinary, ADS or LP units); a company with an
eligibility reason (NOT_REPORTING, REPORTS_NOT_CURRENT, EQUITY_DELISTED, EQUITY_PENDING, EQUITY_UNRESOLVED,
EQUITY_NOT_LISTED) is "not scored", with the SEC filings that show it. Offline: SEC identity from the fixture slices in
tests/fixtures/identity; no repository data files written.
Run: python -m unittest discover -s tests -t ."""
import hashlib, json, os, shutil, tempfile, unittest
from unittest import mock
from engine import config
from engine.discovery import sec_search
from engine.ingestion.sec import identity as ID
from engine.scoring import score as S
from engine.scoring.pillars import universe as U
from tests.test_listing_identity import TODAY, sec_rows, fixture_identity, fixture_covers

PILLARS = os.path.join(config.ROOT, "engine", "scoring", "pillars_v1.json")

# SEC rows for CIKs the fixture ticker file does not hold (company_tickers_exchange.json, file order)
EXTRA_ROWS = [[1738699, "WISeQey Corp.", "WQEY", "Nasdaq"], [1738699, "WISeQey Corp.", "WSKEF", "OTC"],
              [71508, "ENTERGY NEW ORLEANS, LLC", "ENO", "NYSE"], [71508, "ENTERGY NEW ORLEANS, LLC", "ENJ", "NYSE"]]
# a synthetic cover page for CIK 1738699 (no submissions fixture): WQEY typed ordinary shares, so it stands for a listed
# equity in these tests (SEC's own cover page for it names another symbol; the scratch run reports it unresolved)
COVERS = dict(fixture_covers(), **{"1738699": [("Ordinary Shares, par value CHF 0.05", "WQEY", "NASDAQ")]})

# CIK -> (date, form, accession) of the Form 25 that delisted the equity class, and the not-scored label
DELISTED = {"0001396814": ("2026-11-17", "25-NSE", "0001354457-26-001084", "not reporting, equity delisted, not scored"),
            "0001744494": ("2026-01-21", "25-NSE", "0001354457-26-000064", "equity delisted, not scored"),
            "0001990950": ("2026-10-08", "25-NSE", "0001354457-26-000963", "equity delisted, not scored")}

def identity():
    return fixture_identity(rows=sec_rows() + EXTRA_ROWS, covers=COVERS)

def compact(cik): return ID.compact_record(identity().record(cik))


class TestUniverse(unittest.TestCase):
    def test_delisted_ciks_are_excluded_with_their_filing(self):
        for cik, (date, form, acc, label) in DELISTED.items():
            x = compact(cik)
            self.assertTrue(U.excluded(x), cik)
            self.assertEqual(U.not_scored_label(x), label, cik)
            self.assertIn("EQUITY_DELISTED", [e["code"] for e in U.reasons(x)])
            self.assertIn(f"delisted {date} ({form} {acc})", ID.status_note(x["listing_status"]))
        # Pacira: the Form 15 (reporting) and the Form 25 (equity listing) are two reasons, each with its filing
        self.assertEqual([(e["code"], e["accession"]) for e in U.reasons(compact("0001396814"))],
                         [("NOT_REPORTING", "0001140361-26-045895"), ("EQUITY_DELISTED", "0001354457-26-001084")])
        # a bare listing status (a row written before the reporting status) still works
        self.assertEqual(U.not_scored_label(identity().status("0001990950")), "equity delisted, not scored")

    def test_debt_only_and_unresolved_are_excluded(self):
        x = compact("0000071508")                       # ENO, ENJ: no cover page types either as the equity
        self.assertTrue(U.excluded(x)); self.assertEqual(U.not_scored_label(x), "equity security unresolved, not scored")
        x = compact("0001348952")                       # Entergy Louisiana: ELC is a mortgage bond
        self.assertEqual((x["equity_reason"], U.not_scored_label(x)), ("EQUITY_UNRESOLVED", "equity security unresolved, not scored"))

    def test_listed_and_unknown_stay_in(self):
        self.assertFalse(U.excluded(compact("0001738699")))
        self.assertFalse(U.excluded(compact("0000076267")))
        self.assertFalse(U.excluded(None))
        unread = ID.Identity(rows=sec_rows(), submissions=lambda c: None, today=TODAY).record("0001396814")
        self.assertFalse(unread["known"]); self.assertFalse(U.excluded(ID.compact_record(unread)))      # nothing is assumed
        self.assertIsNone(U.not_scored_label(None))

    def test_split(self):
        cos = [dict(cik="0001396814", name="Pacira", tickers=["PCRX"]), dict(cik="0001738699", name="WISeKey", tickers=["WQEY"]),
               dict(cik="0000000001", name="Unknown Co", tickers=["UNK"])]
        st = {"0001396814": compact("0001396814"), "0001738699": compact("0001738699"), "0000000001": None}
        kept, out = U.split(cos, lambda c: st[c["cik"]])
        self.assertEqual([c["cik"] for c in kept], ["0001738699", "0000000001"])
        (o,) = out
        self.assertEqual((o["cik"], o["former_tickers"], o["situation"]), ("0001396814", ["PCRX"], "not reporting, equity delisted, not scored"))
        self.assertEqual((o["listing_status"]["form"], o["listing_status"]["accession"], o["listing_status"]["date"]),
                         ("25-NSE", "0001354457-26-001084", "2026-11-17"))
        self.assertEqual((o["reporting_status"]["status"], o["reporting_status"]["accession"]), ("terminated", "0001140361-26-045895"))
        self.assertTrue(o["listing_status"]["url"].startswith("https://www.sec.gov/Archives/edgar/data/1396814/"))
        self.assertEqual([e["code"] for e in o["eligibility"]], ["NOT_REPORTING", "EQUITY_DELISTED"])

    def test_pillar_definitions_untouched(self):
        """Ineligible CIKs are excluded in code: pillars_v1.json stays frozen and has no DELISTED code."""
        h = hashlib.sha256(open(PILLARS, "rb").read()).hexdigest()
        self.assertTrue(h.startswith("941a45cc") and h.endswith("8c47"), h)
        self.assertNotIn("DELISTED", open(PILLARS).read())


class TestProfileTickers(unittest.TestCase):
    """sec_search.profile: SEC's tickers for the CIK, the equity ticker first; other submissions symbols are former tickers."""
    def test_sec_listing(self):
        t, ex, former, x = sec_search.sec_listing("0001738699", dict(tickers=["WSKEF", "WQEY"]), identity())
        self.assertEqual((t, ex, former, x["equity_ticker"], x["listing_status"]["status"]), (["WQEY", "WSKEF"], ["Nasdaq", "OTC"], [], "WQEY", "exchange_listed"))
        t, ex, former, x = sec_search.sec_listing("0001396814", None, identity())
        self.assertEqual((t, ex, x["equity_ticker"]), ([], [], None))
        self.assertEqual((x["listing_status"]["status"], x["listing_status"]["form"], x["listing_status"]["accession"]), ("delisted", "25-NSE", "0001354457-26-001084"))
        self.assertEqual(x["reporting_status"]["status"], "terminated")
        t, ex, former, x = sec_search.sec_listing("0000071508", dict(tickers=["ENJ", "ENO", "ENOX"]), identity())
        self.assertEqual((t, ex, former, x["equity_ticker"], x["equity_reason"]), (["ENO", "ENJ"], ["NYSE", "NYSE"], ["ENOX"], None, "EQUITY_UNRESOLVED"))

    def test_profile_fields(self):
        sub = json.dumps(dict(name="WISeQey Corp.", tickers=["WSKEF"], exchanges=["OTC"], sic="3674")).encode()
        def fetch(url):
            if "/submissions/" in url: return sub
            raise OSError("no facts")
        with mock.patch.object(sec_search, "fetch", fetch):
            p = sec_search.profile("0001738699", identity())
        self.assertEqual((p["tickers"], p["exchanges"], p["former_tickers"], p["equity_ticker"]), (["WQEY", "WSKEF"], ["Nasdaq", "OTC"], [], "WQEY"))
        for k in ID.IDENTITY_FIELDS: self.assertIn(k, p)
        self.assertTrue(set(p["listing_status"]) <= set(ID.COMPACT_KEYS) | set(ID.COMPACT_EXTRA))
        self.assertEqual([(x["ticker"], x["security_type"]) for x in p["securities"]], [("WQEY", "ordinary"), ("WSKEF", "unknown")])


class TestScoreMain(unittest.TestCase):
    """score.main on a throwaway sector with three delisted CIKs, one whose SEC ticker changed, one whose record already
    carries its status, one debt-only CIK, and one whose status cannot be read."""
    def setUp(self):
        self.tmp = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, self.tmp)
        data = os.path.join(self.tmp, "sectors", "t", "data")
        os.makedirs(data); os.makedirs(os.path.join(self.tmp, "sectors", "t", "site")); os.makedirs(os.path.join(self.tmp, "research", "scores"))
        f = dict(revenue_ttm=100e6, revenue_q_end="2026-09-30", pretax_income_ttm=None, shares_to_date=None)
        gone = dict(status="delisted", date="2025-01-27", form="25-NSE", accession="0000876661-25-000052",
                    url="https://www.sec.gov/Archives/edgar/data/9984/000087666125000052/0000876661-25-000052-index.htm")
        cos = [dict(cik="0001396814", name="Pacira BioSciences", tickers=["PCRX"], fundamentals=f),
               # a record rewritten with SEC identity (D1): no SEC ticker left, the old symbol in former_tickers
               dict(cik="0001744494", name="ADN Holdings", tickers=[], former_tickers=["ADNH"], fundamentals=f,
                    listing_status=dict(status="delisted", date="2026-01-21", form="25-NSE", accession="0001354457-26-000064",
                                        url="https://www.sec.gov/Archives/edgar/data/1744494/000135445726000064/xslF25X02/primary_doc.xml")),
               dict(cik="0001990950", name="Selex", tickers=["SELXF"], fundamentals=f),
               dict(cik="0001738699", name="WISeKey", tickers=["WSKEF"], fundamentals=f),
               dict(cik="0000009984", name="Barnes Group", tickers=["B"], former_tickers=["B"], listing_status=gone, fundamentals=f),
               dict(cik="0000071508", name="Entergy New Orleans", tickers=["ENO", "ENJ"], fundamentals=f),
               dict(cik="0000000001", name="Unread Co", tickers=["UNR"], fundamentals=f)]
        for fn, obj in (("discovered.json", dict(companies=cos)), ("relationships.json", dict(relationships=[]))):
            with open(os.path.join(data, fn), "w") as fh: json.dump(obj, fh)
        with open(os.path.join(self.tmp, "research", "scores", "judgments.json"), "w") as fh:
            json.dump({"WSKEF": dict(by="test", theme="old symbol key")}, fh)
        self.asked = []
        quotes = lambda _self, tk: self.asked.append(list(tk)) or {}
        for p in (mock.patch.object(config, "ROOT", self.tmp), mock.patch("sys.stderr"),
                  mock.patch.object(S, "cached_companyfacts", return_value=None),
                  mock.patch("engine.ingestion.market_data.CSVProvider.quotes", quotes)):
            p.start(); self.addCleanup(p.stop)
        self.rows = S.main("t", ["PCRX", "ADNH", "SELXF", "WSKEF", "B", "ENO", "UNR"], ident=identity())

    def out(self, *p): return os.path.join(self.tmp, *p)

    def test_ineligible_ciks_not_scored(self):
        self.assertEqual(sorted(r["cik"] for r in self.rows), ["0000000001", "0001738699"])
        js = json.load(open(self.out("research", "scores", "t.json")))
        ns = {r["cik"]: r for r in js["not_scored"]}
        self.assertEqual(sorted(ns), ["0000009984", "0000071508", "0001396814", "0001744494", "0001990950"])
        for cik, (date, form, acc, label) in DELISTED.items():
            r = ns[cik]
            self.assertEqual((r["ticker"], r["situation"], r["equity_reason"]), (None, label, "EQUITY_DELISTED"))
            self.assertEqual({k: r["listing_status"][k] for k in ("status", "date", "form", "accession")},
                             dict(status="delisted", date=date, form=form, accession=acc))
            self.assertIn(acc, r["reason"])
        p = ns["0001396814"]
        self.assertEqual((p["reporting_status"]["status"], p["reporting_status"]["accession"]), ("terminated", "0001140361-26-045895"))
        self.assertEqual([e["code"] for e in p["eligibility"]], ["NOT_REPORTING", "EQUITY_DELISTED"])
        self.assertEqual(ns["0001396814"]["former_tickers"], ["PCRX"])
        self.assertEqual(ns["0001744494"]["former_tickers"], ["ADNH"])                  # read from former_tickers
        self.assertEqual(ns["0000009984"]["listing_status"]["accession"], "0000876661-25-000052")
        e = ns["0000071508"]                                                             # ENO and ENJ: no verified equity line
        self.assertEqual((e["situation"], e["equity_ticker"], e["equity_reason"]), ("equity security unresolved, not scored", None, "EQUITY_UNRESOLVED"))
        self.assertNotIn(None, [c["ticker"] for c in js["companies"]])
        site = json.load(open(self.out("sectors", "t", "site", "scores.json")))
        self.assertEqual(sorted(r["cik"] for r in site["not_scored"]), sorted(ns))
        md = open(self.out("research", "scores", "t.md")).read()
        self.assertIn("## Not scored: not an investable equity", md)
        self.assertIn("Pacira BioSciences (CIK 1396814, former ticker PCRX): not reporting, equity delisted, not scored; Not reporting: "
                      "reporting terminated 2026-11-27 (15-12G 0001140361-26-045895); Equity delisted 2026-11-17 (25-NSE 0001354457-26-001084); "
                      "former ticker PCRX; not an investable listing.", md)

    def test_equity_ticker(self):
        w = next(r for r in self.rows if r["cik"] == "0001738699")
        self.assertEqual((w["ticker"], w["equity_ticker"]), ("WQEY", "WQEY"))     # SEC's equity line, not the record's WSKEF
        self.assertEqual(w["theme"], "old symbol key")              # a research file keyed by the older symbol still applies
        self.assertEqual(next(r for r in self.rows if r["cik"] == "0000000001")["ticker"], "UNR")     # unknown: own ticker kept
        (asked,) = self.asked
        self.assertEqual(sorted(asked), ["UNR", "WQEY"])            # quotes only for equity tickers; none for ENO, ENJ or delisted CIKs


class TestUnknownStatusQuote(unittest.TestCase):
    """A company whose SEC listing status cannot be read keeps its own ticker, but is never priced with a symbol SEC's
    ticker file gives another CIK: that quote is the other company's."""
    def test_owner_check(self):
        self.assertTrue(S._other_owns(identity(), "WQEY", "0000000002"))            # WISeKey's symbol (CIK 1738699)
        self.assertFalse(S._other_owns(identity(), "WQEY", "0001738699"))
        self.assertFalse(S._other_owns(identity(), "UNR", "0000000001"))            # nobody's: the record's own symbol stands
        def bad(url): raise OSError("offline")
        self.assertFalse(S._other_owns(ID.Identity(fetch=bad), "WQEY", "0000000002"))   # unreadable: nothing assumed

    def test_no_quote_for_another_ciks_symbol(self):
        tmp = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, tmp)
        data = os.path.join(tmp, "sectors", "t", "data")
        os.makedirs(data); os.makedirs(os.path.join(tmp, "sectors", "t", "site")); os.makedirs(os.path.join(tmp, "research", "scores"))
        f = dict(revenue_ttm=100e6, revenue_q_end="2026-09-30", pretax_income_ttm=None, shares_to_date=None)
        cos = [dict(cik="0000000002", name="Stale Co", tickers=["WQEY"], fundamentals=f),     # status unknown, symbol is WISeKey's
               dict(cik="0000000001", name="Unread Co", tickers=["UNR"], fundamentals=f)]      # status unknown, symbol nobody's
        for fn, obj in (("discovered.json", dict(companies=cos)), ("relationships.json", dict(relationships=[]))):
            with open(os.path.join(data, fn), "w") as fh: json.dump(obj, fh)
        asked = []
        quotes = lambda _self, tk: asked.append(sorted(tk)) or {}
        with mock.patch.object(config, "ROOT", tmp), mock.patch("sys.stderr"), mock.patch.object(S, "cached_companyfacts", return_value=None), \
             mock.patch("engine.ingestion.market_data.CSVProvider.quotes", quotes):
            rows = S.main("t", ["WQEY", "UNR"], ident=identity())
        self.assertEqual(sorted(r["ticker"] for r in rows), ["UNR", "WQEY"])           # both scored on their own symbols
        self.assertEqual(asked, [["UNR"]])                                             # only the symbol no other CIK holds is priced


class TestScoreFailsClosed(unittest.TestCase):
    """D1 finding 15: when SEC's ticker file cannot be read, score.main scores nothing and asks no quote; each company is
    "listing not checked, not scored" with the reason. D1 finding 8: a pending CIK (Mkango, MKAR with no exchange and no
    periodic report on file) is "not reporting, equity pending listing, not scored"."""
    def run_main(self, cos, ident, want):
        tmp = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, tmp)
        data = os.path.join(tmp, "sectors", "t", "data")
        os.makedirs(data); os.makedirs(os.path.join(tmp, "sectors", "t", "site")); os.makedirs(os.path.join(tmp, "research", "scores"))
        for fn, obj in (("discovered.json", dict(companies=cos)), ("relationships.json", dict(relationships=[]))):
            with open(os.path.join(data, fn), "w") as fh: json.dump(obj, fh)
        asked = []
        quotes = lambda _self, tk: asked.append(sorted(tk)) or {}
        with mock.patch.object(config, "ROOT", tmp), mock.patch("sys.stderr"), mock.patch.object(S, "cached_companyfacts", return_value=None), \
             mock.patch("engine.ingestion.market_data.CSVProvider.quotes", quotes):
            rows = S.main("t", want, ident=ident)
        js = json.load(open(os.path.join(tmp, "research", "scores", "t.json")))
        md = open(os.path.join(tmp, "research", "scores", "t.md")).read()
        return rows, js, md, asked

    F = dict(revenue_ttm=100e6, revenue_q_end="2026-09-30", pretax_income_ttm=None, shares_to_date=None)

    def test_unreadable_ticker_file_scores_nothing(self):
        def bad(url): raise OSError("offline")
        cos = [dict(cik="0001738699", name="WISeKey", tickers=["WQEY"], fundamentals=self.F),
               dict(cik="0000000001", name="Unread Co", tickers=["UNR"], fundamentals=self.F)]
        self.assertFalse(S.ticker_file_readable(ID.Identity(fetch=bad)))
        self.assertTrue(S.ticker_file_readable(identity()))
        rows, js, md, asked = self.run_main(cos, ID.Identity(fetch=bad), ["WQEY", "UNR"])
        self.assertEqual(rows, []); self.assertFalse(any(asked))                       # no symbol is priced
        ns = {r["cik"]: r for r in js["not_scored"]}
        self.assertEqual(sorted(ns), ["0000000001", "0001738699"])
        for r in ns.values():
            self.assertEqual((r["ticker"], r["situation"], r["reason"], r["listing_status"]), (None, U.UNCHECKED, S.UNREADABLE, None))
        self.assertIn("## Not scored: listing not checked", md); self.assertNotIn("## Not scored: not an investable equity", md)
        self.assertIn("WISeKey (CIK 1738699, former ticker WQEY): listing not checked, not scored; " + S.UNREADABLE + ".", md)

    def test_pending_cik_not_scored(self):
        from tests.test_listing_identity import TestPendingListing as P
        I = ID.Identity(rows=P.ROWS + EXTRA_ROWS, submissions={"2052373": P.SUB}, today=TODAY, covers=COVERS)
        cos = [dict(cik="0002052373", name="Mkango Rare Earths", tickers=["MKAR"], fundamentals=self.F),
               dict(cik="0001738699", name="WISeKey", tickers=["WQEY"], fundamentals=self.F)]
        rows, js, md, asked = self.run_main(cos, I, ["MKAR", "WQEY"])
        self.assertEqual([r["cik"] for r in rows], ["0001738699"])
        self.assertEqual(asked, [["WQEY"]])                                            # MKAR is never priced
        (r,) = js["not_scored"]
        self.assertEqual((r["cik"], r["situation"], r["former_tickers"]), ("0002052373", "not reporting, equity pending listing, not scored", ["MKAR"]))
        self.assertIn("Equity not yet listed: MKAR (proposed; no exchange or periodic report on file); not an investable listing", r["reason"])
        self.assertEqual((r["listing_status"]["status"], r["listing_status"]["proposed"], r["equity_reason"]), ("pending", ["MKAR"], "EQUITY_PENDING"))
        self.assertEqual(r["reporting_status"]["status"], "not_registered")
        self.assertIn("## Not scored: not an investable equity", md); self.assertNotIn("listing not checked", md)


if __name__ == "__main__":
    unittest.main()
