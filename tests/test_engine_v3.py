"""Offline tests for recursive discovery, contract normalization, the three scores and
valuation history (Dec 2026). Run: python -m unittest discover -s tests -t ."""
import datetime, unittest
from engine.discovery import recursive as R
from engine.discovery.customer_investments import classify as ci_classify, BUYERS
from engine.valuation import contracts as K
from engine.valuation.history import valuation, percentile
from engine.scoring import score as S

class TestRecursive(unittest.TestCase):
    def test_maker_vs_buyer_sentence(self):
        self.assertEqual(R.classify_sentence("We manufacture and sell indium phosphide substrates for lasers.", "indium phosphide substrates"), "maker")
        self.assertEqual(R.classify_sentence("We purchase indium phosphide substrates from a limited number of suppliers.", "indium phosphide substrates"), "buyer")
        self.assertIsNone(R.classify_sentence("Ms. Brown directed pilot production of indium phosphide circuits at Hughes, where she served as manager.", "indium phosphide"))
        self.assertIsNone(R.classify_sentence("Our competitors manufacture indium phosphide substrates.", "indium phosphide substrates"))

    def test_inputs_from_annual_report(self):
        text = ("We depend on a single or limited number of suppliers for certain critical materials used in the production of our substrates, "
                "such as quartz tubing, arsenic, phosphorus and polishing solutions. Inventories consist of raw materials, work-in-process and finished goods. "
                "The primary raw material used in our gearing products is steel in the form of plate, bar stock, forgings and castings.")
        hits, _ = R.inputs_in(text, {"pbn crucibles": "pbn"})
        new = {v for k, v in hits if k == "new"}
        for want in ("quartz tubing", "arsenic", "phosphorus", "polishing solutions", "forgings", "castings", "bar stock"):
            self.assertIn(want, new)
        for junk in ("finished goods", "work-in-process", "steel"):
            self.assertNotIn(junk, new)

    def test_existing_node_link(self):
        hits, _ = R.inputs_in("Our raw materials include purified gallium, InP based material and pBN crucibles.", {"pbn crucibles": "pbn"})
        self.assertIn(("node", "pbn"), hits)

class TestCustomerInvestment(unittest.TestCase):
    def test_note_from_customer(self):
        s = ("On August 5, 2026, the Company entered into a Convertible Note Purchase Agreement with Micron Technology, Inc. and a customer "
             "of the Company, pursuant to which the Company issued a Senior Convertible Promissory Note in a principal amount of $10.0 million.")
        self.assertEqual(ci_classify(s, BUYERS["Micron"]), ("convertible_note", 10e6))

    def test_outbound_and_spac_ignored(self):
        self.assertIsNone(ci_classify("We invested $5 million in a convertible note issued by a startup whose customers include Micron.", BUYERS["Micron"]))
        self.assertIsNone(ci_classify("Funds in the trust account may be used for a business combination; Amazon warrants are not involved.", BUYERS["Amazon"]))

class TestContracts(unittest.TestCase):
    def setUp(self):
        self.cs = [
            dict(id="A", ticker="X", cik="1", counterparty="Axe", kind="hosting", total_value_usd=500e6, value_qualifier="more_than", term_years=5,
                 status="signed_not_billing", revenue_recognized_usd=0, attributable=True),
            dict(id="B", ticker="X", cik="1", counterparty="CSP", kind="colocation", total_value_usd=400e6, term_years=10, revenue_start="2027-04",
                 status="signed_not_billing", attributable=True),
            dict(id="C", ticker="X", cik="1", counterparty="GPU", kind="gpuaas", total_value_usd=176e6, term_years=3, status="divested", attributable=False),
            dict(id="X-BACKLOG", ticker="X", cik="1", kind="backlog", aggregate=True, total_value_usd=900e6, status="active"),
            dict(id="M", ticker="X", cik="1", counterparty="Vertiv", kind="distribution", binding="no", status="prospective"),
        ]
        self.inv = [dict(id="N", investor="Micron", instrument="convertible note", principal_usd=10e6,
                         treatment=dict(debt_usd=10e6, liability_usd=0, dilutive=True, conversion_amount_usd=11.6e6))]

    def test_no_double_counting(self):
        out = K.summarize(self.cs, self.inv, dict(revenue_ttm=20e6, revenue_ttm_end="2026-09-30"), market_cap=100e6)
        t = out["totals"]
        self.assertAlmostEqual(t["committed_annual_usd"], 100e6 + 40e6)   # backlog, divested and MOU not added
        self.assertEqual(t["committed_qualifier"], "at least")
        self.assertAlmostEqual(t["incremental_annual_usd"], 140e6)
        self.assertEqual([r["id"] for r in out["excluded"]], ["C"])
        self.assertEqual([r["id"] for r in out["prospective"]], ["M"])
        self.assertEqual([r["id"] for r in out["aggregates"]], ["X-BACKLOG"])
        self.assertEqual(t["customer_investment_debt_usd"], 10e6)
        self.assertAlmostEqual(t["customer_investment_dilution"], 0.116)

    def test_warrant_dilution_uses_share_count(self):
        inv = [dict(id="W", investor="CoreWeave", instrument="warrants", investor_is_customer=True,
                    treatment=dict(debt_usd=0, liability_usd=0, dilutive=True, warrant_shares=4194876, strike_usd=7.6, purchase_cap_usd=None)),
               dict(id="S", investor="Micron", instrument="shares (settlement)", investor_is_customer=False, date="2026-10-05",
                    treatment=dict(dilutive=True, issued_shares=1e6))]
        # issued after the share count date, so not yet in it (see tests/test_fix_contracts.py for the other cases)
        out = K.summarize([], inv, dict(shares_date="2026-09-30"), market_cap=541e6, shares=63.2e6)
        self.assertAlmostEqual(out["totals"]["customer_investment_dilution"], (4194876 + 1e6) / 63.2e6)
        self.assertIsNone(out["totals"]["committed_annual_usd"])          # a warrant is never revenue
        self.assertIsNone(out["totals"]["customer_investment_debt_usd"])
        # a settlement share purchase is not customer confirmation of supply
        ctx = dict(f={}, m={}, j={}, rels=[], contracts=dict(out, contracts=[], aggregates=[], investments=out["customer_investments"]), makers=[], today=datetime.date(2026, 12, 4))
        ctx["contracts"]["customer_investments"] = [c for c in out["customer_investments"] if c["id"] == "S"]
        self.assertEqual(S.customer_confirmation(ctx)[0], 0)

    def test_mentions_attach_not_add(self):
        auto = {"cik:1": [dict(kind="contract", value_usd=500e6, passage="Axe agreements >$500M", date="2026-10-20"),
                          dict(kind="contract", value_usd=7e6, passage="unrelated", date="2026-10-20")]}
        cs = [dict(c) for c in self.cs]
        left = K.attach_mentions(cs, auto, {"1": "X"})
        self.assertEqual(len(cs[0]["mentions"]), 1)
        self.assertEqual([m["value_usd"] for m in left], [7e6])

class TestScores(unittest.TestCase):
    def ctx(self, **kw):
        c = dict(f={}, m={}, j={}, rels=[], contracts=None, makers=[], today=datetime.date(2026, 12, 4))
        c.update(kw); return c

    def test_unknown_is_not_zero_or_half(self):
        parts = {}
        ctx = self.ctx(f=dict(revenue_q_yoy=0.6, revenue_ytd_yoy=0.4))
        for g, crit in S.SCORES.items():
            for k, mx in crit:
                p, why = S.FUNCS[k](ctx)
                parts[k] = dict(points=p, max=mx, why=why, group=g)
        b = S.tally(parts, "business")
        self.assertEqual(b["earned"], 20); self.assertEqual(b["assessed"], 20)
        self.assertEqual((b["low"], b["high"]), (20, 100))
        self.assertIn("bottleneck", b["unknown"])
        e = S.tally(parts, "evidence")
        self.assertEqual(e["assessed"], 100)            # evidence criteria are never unknown

    def test_points_are_whole_numbers(self):
        p, _ = S.financial_completeness(self.ctx(f=dict(revenue_ttm=1, gross_margin_ttm=.4), m=dict(cash=1)))
        self.assertIsInstance(p, int); self.assertEqual(p, 6)

    def test_customer_investment_not_a_commitment(self):
        rels = [dict(commitment="strategic_investment", confidence="high", type="supplies", object="MU")]
        self.assertEqual(S.commitments(self.ctx(rels=rels))[0], None)

    def test_situations(self):
        # price verdicts read the valuation criterion itself (updated after the review of 316de4c:
        # 'priced in' and 'candidate' used to come from the investment total alone, and 'cheap, no moat'
        # was unreachable; see tests/test_fix_scores.py)
        mk = lambda e, a: dict(earned=e, assessed=a, pct=round(100 * e / a))
        val = lambda p: dict(valuation=dict(points=p))
        self.assertEqual(S.situation(dict(business=mk(80, 100), investment=mk(30, 100), evidence=mk(90, 100)), val(0)), "exceptional business, priced in")
        self.assertEqual(S.situation(dict(business=mk(30, 100), investment=mk(80, 100), evidence=mk(90, 100))), "pass")
        self.assertEqual(S.situation(dict(business=mk(30, 100), investment=mk(80, 100), evidence=mk(90, 100)), val(30)), "cheap, no moat")
        self.assertEqual(S.situation(dict(business=mk(70, 100), investment=mk(70, 100), evidence=mk(40, 100))), "promising, needs research")
        self.assertEqual(S.situation(dict(business=mk(70, 100), investment=mk(70, 100), evidence=mk(70, 100)), val(24)), "candidate")
        self.assertEqual(S.situation(dict(business=mk(30, 50), investment=mk(70, 100), evidence=mk(70, 100))), "insufficient data")

class TestValuationHistory(unittest.TestCase):
    def facts(self):
        rows, inst, sh, dil = [], [], [], []
        for y in (2024, 2025, 2026):
            for q, (s, e) in enumerate([("01-01", "03-31"), ("04-01", "06-30"), ("07-01", "09-30"), ("10-01", "12-31")]):
                if f"{y}-{e}" > "2026-09-30": continue
                rows.append(dict(start=f"{y}-01-01", end=f"{y}-{e}", val=25e6 * (q + 1), filed=f"{y}-{e}"))
                inst.append(dict(end=f"{y}-{e}", val=50e6, filed=f"{y}-{e}"))
                sh.append(dict(end=f"{y}-{e}", val=10e6, filed=f"{y}-{e}"))
                # quarterly diluted count: without one, fully diluted values and EV are unknown (review of 316de4c)
                dil.append(dict(start=f"{y}-{s}", end=f"{y}-{e}", val=10e6, filed=f"{y}-{e}"))
        dur = lambda rs: {"units": {"USD": rs}}
        return {"us-gaap": {"Revenues": dur(rows), "WeightedAverageNumberOfDilutedSharesOutstanding": {"units": {"shares": dil}},
                            "OperatingIncomeLoss": dur([dict(r, val=r["val"] / 5) for r in rows]),
                            "DepreciationAndAmortization": dur([dict(r, val=r["val"] / 25) for r in rows]),
                            "NetCashProvidedByUsedInOperatingActivities": dur([dict(r, val=r["val"] / 10) for r in rows]),
                            "CashAndCashEquivalentsAtCarryingValue": {"units": {"USD": inst}}, "LongTermDebt": {"units": {"USD": [dict(i, val=20e6) for i in inst]}}},
                "dei": {"EntityCommonStockSharesOutstanding": {"units": {"shares": sh}}}}

    def test_multiples(self):
        d, prices = datetime.date(2024, 1, 2), []
        while d <= datetime.date(2026, 12, 3):
            prices.append(dict(date=d.isoformat(), close=10.0 if d.year < 2026 else 20.0, volume=1000)); d += datetime.timedelta(days=1)
        v = valuation(self.facts(), prices)
        n = v["now"]
        self.assertEqual(n["market_cap"], 200e6)
        self.assertEqual(n["revenue_ttm"], 100e6)
        self.assertAlmostEqual(n["ev"], 200e6 + 20e6 - 50e6)
        self.assertAlmostEqual(n["ev_revenue"], 1.7)
        self.assertAlmostEqual(n["ev_ebitda"], 170e6 / 24e6)
        self.assertEqual(n["ev_revenue_pct"], 100)    # most expensive point of its own history
        self.assertIsNone(percentile(1, [1, 2]))

if __name__ == "__main__":
    unittest.main()
