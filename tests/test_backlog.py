"""Tests for engine.valuation.backlog: headline choice, ratios, flags, screen, import merge, licensing. Offline.
Run: python -m unittest discover -s tests -t ."""
import datetime, json, os, tempfile, unittest
from unittest import mock
from engine import config
from engine.ingestion.sec import identity as ID
from engine.valuation import backlog as B

TODAY = datetime.date(2026, 12, 11)

def rd(p):
    with open(p) as f: return f.read()
def wr(p, o):
    with open(p, "w") as f: json.dump(o, f)

def meas(value=1e9, as_of="2026-09-30", measure="backlog", scope="total", currency="USD", **kw):
    return dict(dict(measure=measure, scope=scope, value=value, currency=currency, as_of=as_of, url="http://sec/x", quote="q", next12m_share=None), **kw)

def paired(value=1e9, growth=0.4, **kw):
    """A headline with its own figure a year earlier, so its growth is measured on itself."""
    return meas(value, prior_value=value / (1 + growth), prior_as_of="2025-09-30", **kw)

def rec(cik="100", measures=None, trend="growing", yoy=0.4, risks=(), check="ok", disclosed="yes", **kw):
    return dict(dict(cik=cik, name="Acme", disclosed=disclosed, trend=trend, yoy_growth=yoy, yoy_basis="9/2026 vs 9/2025",
                     measures=[meas()] if measures is None else measures, book_to_bill=[], capacity_signals=[],
                     risks=[dict(kind=k, quote="q", url="u") for k in risks], guidance=[], summary="s",
                     check=dict(status=check, reason="r", corrections=[], missed=None)), **kw)

SUP = dict(name="Acme", tickers=["ACM"], parts=[dict(chain="c", node_id="n", part="Part", level="filing")])
# SEC's ticker file and a cover page as the build tests see them (D1, A2: a quote is used only for the CIK's equity_ticker,
# the ticker a cover page types common, ordinary, ADS or LP units): synthetic
IDENT = ID.Identity(rows=[[100, "Acme Corp", "ACM", "NYSE"]], submissions={}, covers={"100": [("Common Stock", "ACM", "NYSE")]})
FU = dict(revenue_ttm=1.0e9, revenue_ttm_end="2026-09-30", revenue_growth_ttm=0.2, gross_margin_ttm=0.4, fcf_ttm=5e7,
          shares_yoy=0.02, shares=1e8, shares_date="2026-10-30", public_float=4e9, public_float_date="2026-06-30")

def run(r, fu=FU, quote=None, prov_lic=True):
    c = B.analyse(r, SUP, fu, quote, TODAY, prov_lic)
    c["screen"], c["screen_reasons"] = B.screen(c)
    return c

class TestHeadline(unittest.TestCase):
    def test_latest_total_wins_then_preference(self):
        m, seg = B.headline([meas(1, "2026-06-30"), meas(2, "2026-09-30", measure="rpo"), meas(3, "2026-09-30", measure="firm_backlog"),
                             meas(4, "2026-09-30", measure="backlog")])
        self.assertEqual((m["value"], seg), (3, False))
    def test_latest_beats_preference(self):
        m, _ = B.headline([meas(1, "2026-03-31", measure="firm_backlog"), meas(2, "2026-09-30", measure="rpo")])
        self.assertEqual(m["measure"], "rpo")
    def test_segments_only_largest_latest(self):
        m, seg = B.headline([meas(5, "2026-06-30", scope="A"), meas(7, "2026-09-30", scope="B"), meas(9, "2026-09-30", scope="C"), meas(99, "2025-09-30", scope="D")])
        self.assertEqual((m["scope"], seg), ("C", True))
    def test_bookings_ignored_and_none(self):
        self.assertEqual(B.headline([meas(measure="bookings")]), (None, False))
        self.assertEqual(B.headline([]), (None, False))

class TestRatios(unittest.TestCase):
    def test_ratios(self):
        c = run(rec(measures=[meas(6e8, next12m_share=0.5)]))
        self.assertAlmostEqual(c["backlog_to_revenue"], 0.6); self.assertAlmostEqual(c["next12m_coverage"], 0.3)
        self.assertAlmostEqual(c["backlog_to_float"], 0.15); self.assertEqual(c["public_float_date"], "2026-06-30")
    def test_non_usd(self):
        c = run(rec(measures=[meas(6e8, currency="EUR")]))
        self.assertIsNone(c["backlog_to_revenue"]); self.assertIn("non_usd", c["flags"]); self.assertEqual(c["screen"], "watch")
    def test_no_revenue_is_unknown(self):
        c = run(rec(), fu=dict(FU, revenue_ttm=None))
        self.assertIsNone(c["backlog_to_revenue"]); self.assertEqual(c["screen"], "watch")
    def test_no_fundamentals(self):
        c = run(rec(), fu=None)
        self.assertIsNone(c["revenue_ttm"]); self.assertIsNone(c["backlog_to_float"])

class TestFlags(unittest.TestCase):
    def test_flags(self):
        c = run(rec(yoy=2.5, check="unchecked", risks=("going_concern", "cancellable", "customer_concentration")),
                fu=dict(FU, shares_yoy=0.2), quote=None)
        for f in ("jump_suspect", "going_concern", "cancellable", "customer_concentration", "dilution", "unchecked"): self.assertIn(f, c["flags"])
    def test_stale(self):
        self.assertIn("stale", run(rec(measures=[meas(as_of="2026-02-28")]))["flags"])
        self.assertNotIn("stale", run(rec(measures=[meas(as_of="2026-03-31")]))["flags"])
    def test_dilution_boundary(self):
        self.assertNotIn("dilution", run(rec(), fu=dict(FU, shares_yoy=0.10))["flags"])

class TestGrowthBasis(unittest.TestCase):
    def test_growth_from_headline_pair(self):
        c = run(rec(yoy=2.14, measures=[meas(1.11e9, prior_value=1e9, prior_as_of="2025-09-30")]))
        self.assertAlmostEqual(c["yoy_growth"], 0.11); self.assertEqual(c["yoy_stated"], 2.14)
        self.assertIn("growth_basis_mismatch", c["flags"]); self.assertNotIn("jump_suspect", c["flags"]); self.assertEqual(c["screen"], "watch")
    def test_shrinking_headline_with_growing_trend(self):
        c = run(rec(yoy=0.61, measures=[meas(6.5e8, prior_value=1e9, prior_as_of="2025-09-30")]))
        self.assertIn("growth_basis_mismatch", c["flags"]); self.assertEqual(c["screen"], "watch")
    def test_matching_pair_passes(self):
        c = run(rec(yoy=0.40, measures=[meas(1.4e9, prior_value=1e9, prior_as_of="2025-09-30")]))
        self.assertNotIn("growth_basis_mismatch", c["flags"]); self.assertEqual(c["screen"], "pass")
    def test_pair_not_a_year_apart_keeps_stated(self):
        c = run(rec(yoy=0.4, measures=[meas(1.4e9, prior_value=1e9, prior_as_of="2026-06-30")]))
        self.assertEqual(c["yoy_growth"], 0.4); self.assertNotIn("growth_basis_mismatch", c["flags"])

class TestScopeAndFloat(unittest.TestCase):
    def test_segment_has_no_company_ratios(self):
        c = run(rec(measures=[meas(6e8, scope="Segment A", next12m_share=0.5)]))
        for k in ("backlog_to_revenue", "next12m_coverage", "backlog_to_float"): self.assertIsNone(c[k])
        self.assertEqual(c["screen"], "watch")
    def test_old_float_gives_no_ratio(self):
        c = run(rec(measures=[paired()]), fu=dict(FU, public_float_date="2025-06-30"))
        self.assertIsNone(c["backlog_to_float"]); self.assertIn("stale_float", c["flags"]); self.assertEqual(c["screen"], "pass")

class TestScreen(unittest.TestCase):
    def test_pass(self):
        c = run(rec(measures=[paired()]))
        self.assertEqual(c["screen"], "pass"); self.assertTrue(any("grew 40%" in r for r in c["screen_reasons"]))
    def test_pass_on_next12m_cover(self):
        c = run(rec(measures=[meas(4e8, next12m_share=1.0)]), fu=dict(FU, revenue_ttm=1e9))
        self.assertEqual(c["screen"], "watch")      # 0.4 < 0.5
        self.assertEqual(run(rec(measures=[paired(6e8, next12m_share=1.0)]))["screen"], "pass")
    def test_watch_cases(self):
        for r in (rec(yoy=0.05), rec(yoy=None), rec(yoy=2.5), rec(risks=("going_concern",)), rec(risks=("acquisition_driven",)),
                  rec(risks=("services_heavy",)), rec(check="unchecked"), rec(measures=[meas(as_of="2025-12-31")]),
                  rec(measures=[meas(scope="Segment A")]), rec(disclosed="unclear")):
            c = run(r); self.assertEqual(c["screen"], "watch", r); self.assertTrue(c["screen_reasons"])
    def test_fail_cases(self):
        for r in (rec(check="rejected"), rec(disclosed="no", trend="not_disclosed", measures=[]), rec(trend="flat"), rec(trend="shrinking"), rec(trend="mixed")):
            self.assertEqual(run(r)["screen"], "fail", r)
    def test_corrected_still_passes(self):
        self.assertEqual(run(rec(check="corrected", measures=[paired()]))["screen"], "pass")
    def test_stated_growth_without_headline_pair_is_watch(self):
        c = run(rec())
        self.assertIn("growth_other_measure", c["flags"]); self.assertEqual(c["screen"], "watch")

class TestImport(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(); self.out = os.path.join(self.d, "records.json")
    def wf(self, name, companies, checks=None):
        p = os.path.join(self.d, name)
        wr(p, dict(batches=[dict(batch=0, extract=dict(companies=companies), check=None if checks is None else dict(checks=checks))], missing=[]))
        return p
    def co(self, cik="100", **kw):
        return dict(dict(cik=cik, name="Acme", disclosed="yes", measures=[meas()], trend="growing", yoy_growth=0.3, yoy_basis="b", part_segment="p", summary="s"), **kw)
    def test_without_check(self):
        d = B.import_files([self.wf("a.json", [self.co()])], self.out, TODAY)
        r = d["companies"][0]
        self.assertEqual(r["check"]["status"], "unchecked"); self.assertEqual(r["trend"], "growing"); self.assertEqual(d["date"], "2026-12-11")
    def test_check_replaces_trend_and_growth(self):
        chk = [dict(cik="0000000100", status="corrected", corrections=[dict(field="f", old="1", new="2", why="w")], trend="flat", yoy_growth=0.01, reason="r")]
        r = B.import_files([self.wf("a.json", [self.co()], chk)], self.out, TODAY)["companies"][0]
        self.assertEqual((r["trend"], r["yoy_growth"], r["check"]["status"]), ("flat", 0.01, "corrected")); self.assertEqual(len(r["check"]["corrections"]), 1)
    def test_reimport_replaces_and_keeps_others(self):
        B.import_files([self.wf("a.json", [self.co("100"), self.co("200", name="Other")])], self.out, TODAY)
        d = B.import_files([self.wf("b.json", [self.co("100", name="New", trend="shrinking")])], self.out, TODAY)
        by = {c["cik"]: c for c in d["companies"]}
        self.assertEqual(by["100"]["name"], "New"); self.assertEqual(by["200"]["name"], "Other"); self.assertEqual(d["runs"], ["a.json", "b.json"])
        self.assertEqual(len(d["companies"]), 2)

class TestBookToBillGuard(unittest.TestCase):
    BK = dict(measure="bookings", scope="total, fiscal year", value=1664692e3, prior_value=750781e3, as_of="2026-10-03", prior_as_of="2025-10-04", currency="USD")
    def test_growth_ratio_is_dropped_and_reported(self):
        r = rec(measures=[meas(), self.BK], book_to_bill=[dict(value=2.217, period="FY2026", url="u")])
        c = run(r)
        self.assertIsNone(c["book_to_bill"])
        self.assertEqual(len(c["check_problems"]), 1); self.assertIn("2.217", c["check_problems"][0])
    def test_real_book_to_bill_is_kept(self):
        r = rec(measures=[meas(), self.BK], book_to_bill=[dict(value=1.407, period="FY2026", url="u")])
        c = run(r)
        self.assertEqual(c["book_to_bill"]["value"], 1.407); self.assertNotIn("check_problems", c)
    def test_tolerance_and_other_measures(self):
        keep, bad = B.book_to_bill_check(rec(measures=[self.BK], book_to_bill=[dict(value=2.225, period="x"), dict(value=2.2, period="y")]))
        self.assertEqual([b["value"] for b in keep], [2.2]); self.assertEqual(len(bad), 1)
        # a backlog's own growth ratio is not a bookings ratio
        keep, bad = B.book_to_bill_check(rec(measures=[meas(prior_value=5e8, prior_as_of="2025-09-30")], book_to_bill=[dict(value=2.0, period="x")]))
        self.assertEqual(len(keep), 1); self.assertEqual(bad, [])

class TestBuildAndLicensing(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.d, "sectors", "datacenter", "site"))
        self.patches = [mock.patch.object(config, "ROOT", self.d), mock.patch.object(config, "PRIVATE_DIR", os.path.join(self.d, "private")),
                        mock.patch.object(ID, "default", return_value=IDENT)]
        for p in self.patches: p.start()
        self.addCleanup(lambda: [p.stop() for p in self.patches])
    def facts(self):
        row = dict(end="2026-06-30", val=4e9, filed="2026-08-01")
        return json.dumps(dict(facts={"dei": {"EntityPublicFloat": {"units": {"USD": [row]}}}})).encode()
    def provider(self, licensed, qlic):
        prov = mock.Mock(licensed=licensed)
        prov.quotes.return_value = {"ACM": dict(ticker="ACM", price=None, market_cap=2e9, date="2026-12-02", source="csv:research/market_data/quotes.csv (typed)", licensed=qlic)}
        return prov
    def build(self, licensed, qlic, private=False):
        with mock.patch.object(B, "get_provider", return_value=self.provider(licensed, qlic)):
            return B.run_build(private=private, today=TODAY, records=dict(date="2026-12-11", companies=[rec(), rec("999")]),
                               suppliers={"100": SUP}, fetch=lambda url: self.facts())
    def test_licensed_market_cap_not_public(self):
        d, missing, skipped, tw = self.build(True, True, private=True)
        pub = rd(B.site_path()); priv = rd(tw)
        self.assertNotIn("market_cap", json.dumps(json.loads(pub)["companies"][0].get("market_cap_date")))
        c = json.loads(pub)["companies"][0]
        for k in ("market_cap", "backlog_to_market_cap", "market_cap_source", "licensed"): self.assertNotIn(k, c)
        self.assertEqual(c["withheld"], "price data private")
        self.assertNotIn("2000000000", pub); self.assertNotIn("2e9", pub)
        pc = json.loads(priv)["companies"][0]
        self.assertEqual(pc["market_cap"], 2e9); self.assertAlmostEqual(pc["backlog_to_market_cap"], 0.5)
        self.assertNotIn("2000000000", rd(B.report_path())); self.assertNotIn("2.0B", rd(B.report_path()))
        self.assertEqual(len(skipped), 1)
    def test_typed_quote_is_public(self):
        self.build(True, False)
        c = json.loads(rd(B.site_path()))["companies"][0]
        self.assertEqual(c["market_cap"], 2e9); self.assertNotIn("withheld", c)
    def test_no_quote_stays_none(self):
        prov = mock.Mock(licensed=True); prov.quotes.return_value = {}
        with mock.patch.object(B, "get_provider", return_value=prov):
            B.run_build(today=TODAY, records=dict(date="d", companies=[rec()]), suppliers={"100": SUP}, fetch=lambda u: self.facts())
        c = json.loads(rd(B.site_path()))["companies"][0]
        self.assertIsNone(c["market_cap"]); self.assertIsNone(c["backlog_to_market_cap"])
        self.assertEqual(c["public_float"], 4e9)
        self.assertIn("not investment advice", rd(B.report_path()).lower())
    def test_fetch_failure_leaves_unknowns(self):
        def bad(u): raise IOError("x")
        prov = mock.Mock(licensed=True); prov.quotes.return_value = {}
        with mock.patch.object(B, "get_provider", return_value=prov):
            d, *_ = B.run_build(today=TODAY, records=dict(date="d", companies=[rec()]), suppliers={"100": SUP}, fetch=bad)
        self.assertIsNone(d["companies"][0]["revenue_ttm"]); self.assertEqual(d["companies"][0]["screen"], "watch")

class TestConfirmed(unittest.TestCase):
    def test_levels_and_cik(self):
        chain = dict(chain="c", sector="s", nodes=[dict(id="n", name="Part (x)")], makers=[
            dict(name="A", ticker="AAA", node_id="n", verdict="keep", product_check="confirmed",
                 product_evidence=dict(source_type="sec_filing", **{"class": "verified"}, url="http://sec/x", says="makes it")),
            dict(name="B", ticker="BBB", node_id="n", verdict="not_checked", evidence=[]),
            dict(name="C", ticker="CCC", node_id="n", verdict="drop")])
        res = lambda m: dict(m, cik={"A": "0000000100", "B": "0000000200", "C": "0000000300"}[m["name"]])
        out = B.confirmed_suppliers([chain], filing_index=lambda c: {}, resolve=res, ident=ID.Identity(rows=[[100, "A Corp", "AAA", "NYSE"]], submissions={}))
        self.assertEqual(list(out), ["100"]); self.assertEqual(out["100"]["parts"][0]["part"], "Part (x)"); self.assertEqual(out["100"]["tickers"], ["AAA"])

class TestHeadlineEdgeCases(unittest.TestCase):
    def test_zero_rpo_is_never_the_headline(self):
        ms = [dict(measure="backlog", scope="total", value=684.2e6, currency="USD", as_of="2026-07-31"),
              dict(measure="rpo", scope="total", value=0, currency="USD", as_of="2026-10-31")]
        hm, seg = B.headline(ms)
        self.assertEqual(hm["value"], 684.2e6); self.assertFalse(seg)

    def test_growth_from_another_measure_is_flagged(self):
        hm = dict(measure="firm_backlog", scope="total", value=78.1e9, currency="USD", as_of="2026-09-30", prior_value=51.2e9, prior_as_of="2025-12-31")
        rec = dict(cik="18230", measures=[hm], trend="growing", yoy_growth=1.2, yoy_basis="RPO", disclosed="yes", check=dict(status="ok"))
        c = B.analyse(rec, dict(name="X", tickers=["X"], parts=[]), dict(revenue_ttm=70e9), None, datetime.date(2026, 12, 11))
        self.assertIn("growth_other_measure", c["flags"])


class TestListingGate(unittest.TestCase):
    """D1: a company with no current US listing, or no current filings, fails first; the report never prints a bare
    foreign symbol; a quote whose ticker SEC gives another CIK is dropped."""
    def setUp(self):
        from tests.test_listing_identity import fixture_identity, suppliers, maker
        self.I = fixture_identity()
        self.sup, self.maker = suppliers, maker

    def build(self, recs, sups):
        prov = mock.Mock(licensed=True); prov.quotes.return_value = {}
        d, missing, skipped = B.build(records=dict(date="2026-12-11", companies=recs), suppliers=sups, provider=prov,
                                      fetch=lambda u: b"{}", today=TODAY, ident=self.I)
        return d, missing, skipped

    def test_delisted_cik_fails_with_filing_reason(self):
        sups = self.sup(self.maker("Chart Industries", "GTLS", "NYSE", "0000892553"), self.maker("Acme", "ICHR", "Nasdaq", "0001652535"))
        self.assertEqual(sups["892553"]["tickers"], [])
        self.assertEqual([x["symbol"] for x in sups["892553"]["ticker_conflicts"]], ["GTLS"])
        recs = [rec("892553", measures=[paired()]), rec("1652535", measures=[paired()])]
        d, _, _ = self.build(recs, sups)
        by = {c["cik"]: c for c in d["companies"]}
        self.assertEqual(by["892553"]["screen"], "fail")
        self.assertEqual(by["892553"]["screen_reasons"][:2], ["Not reporting: reporting terminated 2026-07-29 (15-12G 0001193125-26-322203).",
                                                              "Equity delisted 2026-07-16 (25-NSE 0000876661-26-000623); former ticker GTLS; not an investable listing."])
        self.assertEqual([e["code"] for e in by["892553"]["eligibility"]], ["NOT_REPORTING", "EQUITY_DELISTED"])
        self.assertEqual(by["892553"]["listing_status"]["accession"], "0000876661-26-000623")
        self.assertEqual(d["counts"]["fail"], 1)
        self.assertEqual(d["counts"]["pass"] + d["counts"]["watch"], 1)          # the listed company only

    def test_render_never_prints_foreign_bare_symbol(self):
        sups = self.sup(self.maker("Universal Stainless & Alloy Products", "APAM", "Euronext Amsterdam", "0000931584", status="subsidiary"),
                        self.maker("Centerra Gold", "CG / CGAU", "TSX / NYSE", "0001854640"))
        recs = [rec("931584", name="UNIVERSAL STAINLESS & ALLOY PRODUCTS INC", trend="shrinking", measures=[paired()]),
                rec("1854640", name="Centerra Gold Inc.", measures=[paired()])]
        d, missing, skipped = self.build(recs, sups)
        md = B.render(d, missing, skipped)
        self.assertIn("- UNIVERSAL STAINLESS & ALLOY PRODUCTS INC (no US ticker; parent listing Euronext Amsterdam:APAM): "
                      "Not reporting: reporting terminated 2025-02-03 (15-12G 0001193125-25-018936). "
                      "Equity delisted 2025-01-23 (25-NSE 0001354457-25-000037); former ticker USAP; not an investable listing.", md)
        self.assertNotIn("(APAM", md); self.assertNotIn("CG,", md)
        self.assertIn("(CGAU; listings TSX:CG / NYSE:CGAU; CIK 1854640)", md)

    def test_quote_owner_mismatch_ignored(self):
        q = dict(ticker="APAM", price=None, market_cap=123.0, date="2026-12-02", source="csv:research/market_data/quotes.csv (typed)", licensed=False)
        sup = dict(name="Universal Stainless", tickers=["APAM"], parts=[])            # a ticker that is not this CIK's
        c = B.analyse(rec("931584", measures=[paired()]), sup, FU, q, TODAY, ident=self.I)
        self.assertIsNone(c["market_cap"]); self.assertIsNone(c["backlog_to_market_cap"])
        # the same synthetic quote under the CIK SEC gives APAM is used
        c = B.analyse(rec("1517302", measures=[paired()]), dict(sup, equity_ticker="APAM", equity_reason=None), FU, q, TODAY, ident=self.I)
        self.assertEqual(c["market_cap"], 123.0)
        # ... and only when it is that CIK's equity_ticker
        c = B.analyse(rec("1517302", measures=[paired()]), dict(sup, equity_ticker=None, equity_reason="EQUITY_UNRESOLVED"), FU, q, TODAY, ident=self.I)
        self.assertIsNone(c["market_cap"])
        # build drops a ticker the CIK does not own before asking for quotes
        prov = mock.Mock(licensed=True); prov.quotes.return_value = {"APAM": q}
        d, _, _ = B.build(records=dict(date="d", companies=[rec("931584", measures=[paired()])]), suppliers={"931584": sup}, provider=prov,
                          fetch=lambda u: b"{}", today=TODAY, ident=self.I)
        prov.quotes.assert_not_called()
        self.assertIsNone(d["companies"][0]["market_cap"]); self.assertEqual(d["companies"][0]["tickers"], [])

    def test_no_current_filings_fails(self):
        sup = dict(SUP, listing_status=dict(status="listed"))
        old = dict(FU, latest_periodic=dict(form="10-Q", filed="2025-08-01", accn="0000000100-25-000001"))
        c = run(rec(measures=[paired()]), fu=old)
        self.assertIn("no_current_filings", c["flags"]); self.assertEqual(c["screen"], "fail")
        self.assertTrue(c["screen_reasons"][0].startswith("SEC reports not current: the latest 10-K or 10-Q"))
        self.assertEqual([e["code"] for e in B.eligibility(c)], ["REPORTS_NOT_CURRENT"])
        self.assertIn("0000000100-25-000001", c["screen_reasons"][0])
        recent = dict(FU, latest_periodic=dict(form="10-Q", filed="2026-11-01", accn="0000000100-26-000001"))
        c = B.analyse(rec(measures=[paired()]), sup, recent, None, TODAY)
        c["screen"], _ = B.screen(c)
        self.assertEqual((c["screen"], c["latest_filing"]["accession"]), ("pass", "0000000100-26-000001"))


if __name__ == "__main__":
    unittest.main()
