"""Phase 0 follow-ups: only a figure computed from a licensed price or market cap is withheld from tracked files.

- contracts: a warrant's dilution (warrant shares / filed share count) stays public when the company's market cap is
  licensed; a convertible note sized at today's price is licensed, and so is a total that holds it.
- scores: a valuation decided without the price (earnings unknown or not positive: 0 points, or unknown, whatever the
  price) keeps its points in tracked files, with its reason minus the market cap; one computed from the price (a multiple
  of positive earnings, or the history percentile blended in) stays withheld.
- backlog: the private report is rendered from the full data (market cap shown); the tracked report stays withheld.
Offline. Run: python -m unittest tests.test_phase0b_licensed_scope"""
import json, os, shutil, tempfile, unittest
from unittest import mock
from engine import config
from engine.ingestion.market_data import licensing as L
from engine.scoring import score as S
from engine.valuation import contracts as K
from tests.test_fix_scores import ctx, OPCO, pretax

CAP = 123450123.0                     # a synthetic quote-site market cap: must never reach a tracked file
QHEAD = "ticker,price,date,adv_usd_30d,market_cap,source\n"

def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as fh: fh.write(text)

def read(path):
    with open(path) as fh: return fh.read()

def tracked_texts(root):
    """{relative path: text} of every file outside private/."""
    out = {}
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if os.path.relpath(os.path.join(d, x), root) != "private"]
        for fn in files: out[os.path.relpath(os.path.join(d, fn), root)] = read(os.path.join(d, fn))
    return out

class TempRoot(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, self.tmp)
        for p in (mock.patch.object(config, "ROOT", self.tmp), mock.patch("sys.stderr")):
            p.start(); self.addCleanup(p.stop)
    def private_quote(self, *rows):
        write(os.path.join(self.tmp, "private", "research", "market_data", "quotes.csv"), QHEAD + "".join(r + "\n" for r in rows))

# ---------------------------------------------------------------------------------------------------- contracts
WARRANT = dict(id="QQQ-WARRANT", ticker="QQQ", cik="1", investor="Big Customer", instrument="warrant (vests on purchases)", date="2026-06-16",
               investor_is_customer=True, treatment=dict(dilutive=True, warrant_shares=4_000_000, strike_usd=7.6, vesting="tranches on purchases"))
NOTE = dict(id="QQQ-NOTE", ticker="QQQ", cik="1", investor="Big Customer", instrument="convertible note", principal_usd=10e6, date="2026-06-01",
            treatment=dict(dilutive=True, conversion_amount_usd=10e6, debt_usd=10e6))
FUND = dict(shares=50_000_000, shares_date="2026-11-01")

class TestDilutionBasis(unittest.TestCase):
    def test_only_a_note_sized_at_todays_price_uses_the_market_cap(self):
        self.assertEqual(K.dilution_basis(WARRANT["treatment"], market_cap=1e8, shares=5e7), (0.08, False))
        issued = dict(dilutive=True, issued_shares=1_000_000)
        self.assertEqual(K.dilution_basis(issued, 1e8, 5e7, date="2026-12-01", shares_date="2026-11-01"), (0.02, False))   # after the count
        self.assertEqual(K.dilution_basis(issued, 1e8, 5e7, date="2026-10-01", shares_date="2026-11-01"), (0.0, False))    # already counted
        self.assertEqual(K.dilution_basis(NOTE["treatment"], market_cap=1e8, shares=5e7), (0.1, True))
        self.assertEqual(K.dilution_basis(dict(NOTE["treatment"], conversion_cap_vs_shares=0.05), market_cap=1e8), (0.05, True))   # the price put it at the cap
        self.assertEqual(K.dilution_basis(NOTE["treatment"], market_cap=None, shares=5e7), (None, False))
        for t in (WARRANT["treatment"], NOTE["treatment"], issued):                                                       # dilution() is unchanged
            self.assertEqual(K.dilution(t, 1e8, 5e7, "2026-12-01", "2026-11-01"), K.dilution_basis(t, 1e8, 5e7, "2026-12-01", "2026-11-01")[0])

class TestContractsLicensing(unittest.TestCase):
    def view(self, investments, licensed):
        return K.summarize([], investments, FUND, market_cap=1e8, shares=FUND["shares"], market_cap_licensed=licensed)

    def test_warrant_dilution_is_public_with_a_licensed_market_cap(self):
        full = self.view([WARRANT], licensed=True)
        self.assertEqual(full, self.view([WARRANT], licensed=False))          # nothing is tagged: the cap was not used
        pub = L.public_view(full)
        self.assertAlmostEqual(pub["customer_investments"][0]["dilution_at_current_price"], 0.08)
        self.assertAlmostEqual(pub["totals"]["customer_investment_dilution"], 0.08)
        self.assertNotIn("withheld", json.dumps(pub)); self.assertNotIn("licensed", json.dumps(full))

    def test_convertible_note_dilution_at_current_price_is_licensed(self):
        full = self.view([NOTE], licensed=True)
        row, tot = full["customer_investments"][0], full["totals"]
        self.assertAlmostEqual(row["dilution_at_current_price"], 0.1); self.assertEqual(row["licensed"], ["dilution_at_current_price"])
        self.assertAlmostEqual(tot["customer_investment_dilution"], 0.1); self.assertEqual(tot["licensed"], ["customer_investment_dilution"])
        pub = L.public_view(full)
        self.assertNotIn("dilution_at_current_price", pub["customer_investments"][0]); self.assertEqual(pub["customer_investments"][0]["withheld"], L.NOTE)
        self.assertNotIn("customer_investment_dilution", pub["totals"]); self.assertEqual(pub["totals"]["withheld"], L.NOTE)
        self.assertEqual(pub["totals"]["customer_investment_dilution_unknown"], 0)
        # a public (typed) cap: the same figure is public
        self.assertAlmostEqual(L.public_view(self.view([NOTE], licensed=False))["customer_investments"][0]["dilution_at_current_price"], 0.1)

    def test_a_total_holding_a_licensed_part_is_licensed_and_the_warrant_row_stays_public(self):
        full = self.view([WARRANT, NOTE], licensed=True)
        self.assertAlmostEqual(full["totals"]["customer_investment_dilution"], 0.18)
        pub = L.public_view(full)
        w, n = pub["customer_investments"]
        self.assertAlmostEqual(w["dilution_at_current_price"], 0.08); self.assertNotIn("withheld", w)
        self.assertNotIn("dilution_at_current_price", n)
        self.assertNotIn("customer_investment_dilution", pub["totals"])      # 0.18 - 0.08 would give the licensed part away

class TestContractsBuild(TempRoot):
    def build(self, investments):
        write(os.path.join(self.tmp, "sectors", "t", "data", "discovered.json"),
              json.dumps(dict(companies=[dict(cik="1", name="Q Co", tickers=["QQQ"], fundamentals=FUND)])))
        write(os.path.join(self.tmp, "research", "contracts", "contracts.json"), json.dumps(dict(contracts=[], customer_investments=investments)))
        self.private_quote(f"QQQ,,2026-12-01,,{CAP:.0f},user-supplied (quote site)")
        K.build("t", private=True)
        path = os.path.join(self.tmp, "sectors", "t", "data", "contracts.json")
        md = os.path.join(self.tmp, "research", "contracts", "contracts.md")
        return (json.loads(read(path))["companies"]["QQQ"], json.loads(read(L.private_twin(path, create=False)))["companies"]["QQQ"],
                read(md), read(L.private_twin(md, create=False)))

    def test_warrant_dilution_reaches_the_tracked_json_and_report(self):
        pub, full, md, pmd = self.build([WARRANT])
        self.assertAlmostEqual(pub["customer_investments"][0]["dilution_at_current_price"], 0.08)
        self.assertAlmostEqual(pub["totals"]["customer_investment_dilution"], 0.08)
        self.assertEqual(pub, full)                                           # the private twin holds nothing more for this company
        line = [l for l in md.splitlines() if l.startswith("- Customer warrant")]
        self.assertEqual(len(line), 1); self.assertIn("up to 8.0% more shares", line[0])
        self.assertEqual(line, [l for l in pmd.splitlines() if l.startswith("- Customer warrant")])   # same line in the private report
        for name, text in tracked_texts(self.tmp).items(): self.assertNotIn("123450123", text, name)

    def test_note_dilution_from_the_private_cap_stays_out_of_the_tracked_files(self):
        pub, full, md, pmd = self.build([NOTE])
        self.assertAlmostEqual(full["customer_investments"][0]["dilution_at_current_price"], 10e6 / CAP)
        self.assertNotIn("dilution_at_current_price", pub["customer_investments"][0])
        self.assertNotIn("customer_investment_dilution", pub["totals"])
        self.assertNotIn("potential dilution", md); self.assertIn("potential dilution about 8.1% at today's price", pmd)

# ---------------------------------------------------------------------------------------------------- scores
LOSS = dict(OPCO, net_income_ttm=-5e6, **pretax(-5e6), shares=5e7, shares_date="2026-11-01", shares_yoy=0.01)
PROFIT = dict(OPCO, net_income_ttm=10e6, **pretax(12.66e6), shares=5e7, shares_date="2026-11-01", shares_yoy=0.01)
M = dict(market_cap=CAP, price_date="2026-12-02")

class TestValuationPriceUse(unittest.TestCase):
    def test_earnings_not_positive_decide_the_points_without_the_price(self):
        c = ctx(f=LOSS, m=M)
        p, why = S.valuation(c)
        self.assertEqual(p, 0); self.assertIn("$123M", why)
        self.assertFalse(c["_valuation_uses_price"])
        pub = c["_public_why"]["valuation"]
        self.assertTrue(pub.startswith("earnings not positive")); self.assertNotIn("123", pub); self.assertNotIn("price data", pub)
        self.assertIn("recurring earnings $-5.0M", pub)

    def test_unsized_contracts_with_no_earnings_are_unknown_whatever_the_price(self):
        k = dict(totals=dict(incremental_unknown=1), contracts=[dict(id="C", counterparty="Big Customer", incremental_annual_usd=None)],
                 aggregates=[], excluded=[], customer_investments=[])
        c = ctx(f=LOSS, m=M, contracts=k)
        p, why = S.valuation(c)
        self.assertIsNone(p); self.assertFalse(c["_valuation_uses_price"])
        pub = c["_public_why"]["valuation"]
        self.assertNotIn("123", pub); self.assertIn("earnings with all contracts could be positive", pub)

    def test_a_multiple_of_positive_earnings_uses_the_price(self):
        c = ctx(f=PROFIT, m=M)
        p, why = S.valuation(c)
        self.assertIsNotNone(p); self.assertTrue(c["_valuation_uses_price"])
        self.assertTrue(c["_public_why"]["valuation"].startswith("valuation from price data (private)"))

    def test_a_zero_blended_with_the_price_percentile_uses_the_price(self):
        v = dict(ev_revenue=2.0, ev_revenue_pct=10, pct_window=dict(start="2024-01-01"), structural={})
        c = ctx(f=LOSS, m=M, v=v)
        p, why = S.valuation(c)
        self.assertEqual(p, 6)                                                # 0.8 x 0 + 0.2 x 30: the percentile comes from the price
        self.assertTrue(c["_valuation_uses_price"])
        self.assertTrue(c["_public_why"]["valuation"].startswith("valuation from price data (private)"))

    def test_unknown_earnings_are_not_price_data(self):
        c = ctx(f=dict(OPCO, net_income_ttm=8e6), m=M)        # positive net income, no pre-tax breakdown
        p, why = S.valuation(c)
        self.assertIsNone(p); self.assertFalse(c["_valuation_uses_price"])
        self.assertEqual(c["_public_why"]["valuation"], why); self.assertNotIn("123", why)

class TestScoresMain(TempRoot):
    def run_main(self):
        data = os.path.join(self.tmp, "sectors", "t", "data"); site = os.path.join(self.tmp, "sectors", "t", "site")
        cos = [dict(cik="0000000001", name="Loss Co", tickers=["LLL"], fundamentals=LOSS, metrics={}),
               dict(cik="0000000002", name="Profit Co", tickers=["PPP"], fundamentals=PROFIT, metrics={})]
        write(os.path.join(data, "discovered.json"), json.dumps(dict(companies=cos)))
        write(os.path.join(data, "relationships.json"), json.dumps(dict(relationships=[])))
        write(os.path.join(site, "index.html"), "<html></html>")
        os.makedirs(os.path.join(self.tmp, "research", "scores"))
        self.private_quote(f"LLL,,2026-12-02,,{CAP:.0f},user-supplied (quote site)", f"PPP,,2026-12-02,,{CAP:.0f},user-supplied (quote site)")
        S.main("t", ["LLL", "PPP"], private=True)
        pub = {r["ticker"]: r for r in json.loads(read(os.path.join(site, "scores.json")))["companies"]}
        jp = os.path.join(self.tmp, "research", "scores", "t.json")
        full = {r["ticker"]: r for r in json.loads(read(L.private_twin(jp, create=False)))["companies"]}
        pj = {r["ticker"]: r for r in json.loads(read(jp))["companies"]}
        return pub, pj, full, read(os.path.join(self.tmp, "research", "scores", "t.md"))

    def test_a_valuation_decided_without_the_price_is_public_and_one_from_the_price_is_not(self):
        pub, pj, full, md = self.run_main()
        for name, text in tracked_texts(self.tmp).items():
            self.assertNotIn("123450123", text, name); self.assertNotIn("$123M", text, name)
        # no positive earnings: the points and the tallies are public and agree with the private copy
        for rows in (pub, pj):
            v = rows["LLL"]["parts"]["valuation"]
            # R5 (stricter): the private reason names the price-based cap, so its public copy is withheld whole
            self.assertEqual(v["points"], 0); self.assertEqual(v["why"], L.STUB)
            self.assertNotIn("valuation", rows["LLL"]["scores"]["investment"]["unknown"])
            self.assertEqual(rows["LLL"]["scores"], full["LLL"]["scores"]); self.assertEqual(rows["LLL"]["situation"], full["LLL"]["situation"])
            self.assertIsNone(rows["LLL"].get("market_cap"))
        self.assertEqual(pj["LLL"]["withheld"], L.NOTE)                       # the market cap itself is still withheld
        self.assertEqual(full["LLL"]["parts"]["valuation"]["licensed"], ["why"])
        self.assertIn("$123M", full["LLL"]["parts"]["valuation"]["why"]); self.assertEqual(full["LLL"]["market_cap"], CAP)
        self.assertNotIn("scores_public", full["LLL"]); self.assertNotIn("scores", full["LLL"]["licensed"])
        self.assertIn("valuation 0/30 (" + L.STUB, md); self.assertNotIn("$123M", md)
        # a multiple of positive earnings: unassessed in the tracked files, scored in the private copy
        for rows in (pub, pj):
            self.assertIsNone(rows["PPP"]["parts"]["valuation"]["points"])
            self.assertIn("valuation", rows["PPP"]["scores"]["investment"]["unknown"])
        self.assertIsNotNone(full["PPP"]["parts"]["valuation"]["points"])
        self.assertEqual(sorted(full["PPP"]["licensed"]), ["market_cap", "market_cap_date", "market_source", "scores", "situation"])

# ---------------------------------------------------------------------------------------------------- backlog report
class TestBacklogPrivateReport(unittest.TestCase):
    def test_private_report_shows_the_market_cap_and_the_tracked_one_withholds_it(self):
        from tests.test_backlog import TestBuildAndLicensing as T, rec, SUP, TODAY, IDENT
        from engine.valuation import backlog as B
        d = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, d)
        os.makedirs(os.path.join(d, "sectors", "datacenter", "site"))
        with mock.patch.object(config, "ROOT", d), mock.patch.object(config, "PRIVATE_DIR", os.path.join(d, "private")), \
             mock.patch.object(B, "get_provider", return_value=T.provider(None, True, True)), mock.patch.object(B.ID, "default", return_value=IDENT):
            B.run_build(private=True, today=TODAY, records=dict(date="2026-12-11", companies=[rec()]), suppliers={"100": SUP},
                        fetch=lambda url: T.facts(None))
            tracked, priv = read(B.report_path()), read(L.private_twin(B.report_path(), create=False))
        # R5 (stricter): every line in market vocabulary goes whole, its value with it
        self.assertIn("- " + L.STUB, tracked); self.assertNotIn("2.0B", tracked); self.assertNotIn("Market cap", tracked)
        self.assertIn("- Market cap 2.0B on 2026-12-02", priv); self.assertIn("backlog / market cap 0.50x", priv)
        self.assertNotIn("withheld (price data private)", priv)

if __name__ == "__main__":
    unittest.main()
