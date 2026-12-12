"""Regression tests for the score fixes after the review of 316de4c (engine/scoring/score.py).
Offline: no network, no repository data files written. Run: python -m unittest discover -s tests -t ."""
import datetime, json, os, shutil, tempfile, unittest
from unittest import mock
from engine import config
from engine.scoring import score as S
from engine.valuation import contracts as K

TODAY = datetime.date(2026, 12, 4)

def ctx(**kw):
    c = dict(f={}, m={}, j={}, rels=[], contracts=None, makers=[], today=TODAY, v=None)
    c.update(kw)
    return c

def totals(_cis=(), **kw):
    """A contracts.summarize-shaped record with the given totals and customer investment rows."""
    return dict(totals=kw, contracts=[], aggregates=[], excluded=[], customer_investments=list(_cis))

def mk(e, a):
    return dict(earned=e, assessed=a, pct=round(100 * e / a) if a else None)

# DUOT's stored fundamentals at 316de4c: net income lifted by a $53.5M gain on sale of investments and a
# $4.7M gain on deconsolidating the divested GPUaaS unit; TTM revenue unknown (restated), cash burn.
DUOT_F = dict(revenue_ttm=None, revenue_ytd=18820506, revenue_ytd_end="2026-09-30", revenue_q_end="2026-09-30", revenue_restated=True,
              gross_margin_ttm=None, net_income_ttm=51864232, ocf_ttm=-3495446, fcf_ttm=-27158479, runway_years=1.65,
              shares_date="2026-11-13", shares_yoy=0.68)
GWHTQ_F = dict(revenue_ttm=-1173000, revenue_ttm_end="2026-06-30", revenue_q_end="2026-06-30", gross_margin_ttm=24.6231884057971,
               net_income_ttm=61047000, ocf_ttm=-42089000, fcf_ttm=-45417000, runway_years=0.28)

HON = ("Pursuant to the Honeywell Purchase Agreement, Honeywell invested $ 27.5 million in the Company and the Company issued "
       "1,099,450 shares of common stock and a warrant to issue up to 708,775 shares of common stock to Honeywell Ventures.")
SAMSUNG = ("…sung Investors and Samsung Electronics, providing for the issuance and sale by us to the Samsung Investors in a private "
           "placement of 1,570,308 shares of our common stock, at a purchase price of $70.05 per share, upon the terms and conditions set "
           "forth in the Samsung Stock Purchase Agreement, for aggregate gross proceeds of approximately $110.0 million (the “Samsung Investment”).…")

def rel(passage, commitment="material_contract", typ="contract_with", obj="HON"):
    return dict(subject="cik:1", object=obj, type=typ, confidence="high", commitment=commitment,
                commitment_evidence=dict(passage=passage, form="10-K"))


def pretax(pre, end="2026-09-30", gains=0, items=None, op=None):
    """The pre-tax breakdown score.earnings_inputs adds to the fundamentals."""
    return dict(pretax_income_ttm=pre, pretax_income_ttm_end=end, one_off_gains_ttm=gains,
                one_off_items=items if items is not None else ([dict(what="disposal of assets or a business", tag="GainLossOnDispositionOfAssets", val=gains)] if gains else []),
                operating_income_ttm=op, operating_income_ttm_end=end if op is not None else None)

# Operating company: TTM to 2026-09-30, revenue $100M at 40% gross margin
OPCO = dict(revenue_ttm=100e6, revenue_ttm_end="2026-09-30", revenue_q_end="2026-09-30", gross_margin_ttm=0.4)


class TestFutureEarningsOneOffGains(unittest.TestCase):
    def test_duot_gain_driven_net_income_is_not_capitalised(self):
        c = ctx(f=DUOT_F, m=dict(market_cap=350e6, price_date="2026-12-01"))
        p, why = S.valuation(c)
        self.assertIsNone(p)                                   # was (30, '7x future earnings proxy ...')
        self.assertIn("one-off items", why)
        self.assertIn("recurring earnings are unknown", why)

    def test_pretax_above_gross_profit_is_unknown(self):
        # a gain not tagged as one-off still cannot make pre-tax earnings exceed gross profit
        f = dict(DUOT_F, revenue_ttm=25e6, revenue_ttm_end="2026-09-30", gross_margin_ttm=0.3, **pretax(40e6))
        p, why = S.valuation(ctx(f=f, m=dict(market_cap=250e6)))
        self.assertIsNone(p)
        self.assertIn("exceed TTM gross profit $7.5M", why)
        f = dict(f, gross_margin_ttm=None)                     # no gross profit tag: revenue is the ceiling
        self.assertIsNone(S.future_earnings(ctx(f=f))[0])
        f = dict(f, revenue_ttm=None)                          # revenue unknown: cannot tell
        self.assertIsNone(S.future_earnings(ctx(f=f))[0])

    def test_gwhtq_negative_revenue(self):
        self.assertIsNone(S.valuation(ctx(f=GWHTQ_F, m=dict(market_cap=100e6)))[0])
        self.assertIsNone(S.valuation(ctx(f=dict(GWHTQ_F, **pretax(50e6, end="2026-06-30")), m=dict(market_cap=100e6)))[0])

    def test_operating_earnings_still_scored(self):
        f = dict(OPCO, net_income_ttm=10e6, **pretax(12.66e6))
        e, note = S.future_earnings(ctx(f=f))
        self.assertAlmostEqual(e, 12.66e6 * (1 - S.TAX))
        self.assertEqual(S.valuation(ctx(f=f, m=dict(market_cap=100e6)))[0], 30)
        p, why = S.valuation(ctx(f=dict(f, net_income_ttm=-10e6, **pretax(-10e6)), m=dict(market_cap=100e6)))
        self.assertEqual(p, 0)                                 # a loss from continuing operations is a known answer
        self.assertNotIn("even with contracts", why)           # there are no contracts to have added

    def test_net_income_without_pretax_breakdown_is_unknown(self):
        # second review: any one-off item below the gross-profit cap used to pass as recurring
        f = dict(OPCO, net_income_ttm=10e6)
        p, why = S.valuation(ctx(f=f, m=dict(market_cap=100e6)))
        self.assertIsNone(p)                                   # was 30 on net income alone
        self.assertIn("pre-tax income from continuing operations is not on file", why)

    def test_nlst_valuation_allowance_release(self):
        # NLST: TTM net income $93.2M includes a Q3-2026 tax benefit of $44.0M from releasing a valuation
        # allowance; pre-tax income from continuing operations is $49.3M (one $0.1M debt extinguishment gain)
        f = dict(revenue_ttm=395556000, revenue_ttm_end="2026-09-26", revenue_q_end="2026-09-26", gross_margin_ttm=0.306,
                 net_income_ttm=93247000, **pretax(49265000, end="2026-09-26", gains=100000,
                                                   items=[dict(what="debt extinguishment", tag="GainsLossesOnExtinguishmentOfDebt", val=100000)]))
        e, note = S.future_earnings(ctx(f=f))
        self.assertAlmostEqual(e, (49265000 - 100000) * (1 - S.TAX))
        self.assertIn("debt extinguishment $+0.1M taken out", note)
        p, why = S.valuation(ctx(f=f, m=dict(market_cap=900e6)))
        self.assertEqual(p, 10)                                # 23x; net income would give 10x and 30 points
        self.assertIn("23x", why)

    def test_ba_gain_on_disposition(self):
        # BA: TTM net income $7.66B includes a $9.69B gain on disposition of assets (the Jeppesen sale)
        f = dict(revenue_ttm=86e9, revenue_ttm_end="2026-09-30", revenue_q_end="2026-09-30", gross_margin_ttm=0.104,
                 net_income_ttm=7656e6, **pretax(7857e6, gains=9688e6))
        p, why = S.valuation(ctx(f=f, m=dict(market_cap=175e9)))
        self.assertEqual(p, 0)                                 # was 10 (23x net income)
        self.assertIn("disposal of assets or a business $+9688.0M taken out", why)
        self.assertIn("earnings not positive", why)

    def test_one_off_losses_are_added_back(self):
        f = dict(OPCO, net_income_ttm=1e6, **pretax(2e6, gains=-8e6))
        self.assertAlmostEqual(S.future_earnings(ctx(f=f))[0], 10e6 * (1 - S.TAX))

    def test_pretax_for_an_older_period_is_not_used(self):
        # ATEN: pre-tax income tagged only to 2025-12-31 while the latest period ends 2026-09-30
        f = dict(OPCO, net_income_ttm=10e6, **pretax(12e6, end="2025-12-31"))
        p, why = S.future_earnings(ctx(f=f))
        self.assertIsNone(p)
        self.assertIn("only for the twelve months to 2025-12-31", why)

    def test_loss_without_breakdown(self):
        f = dict(OPCO, net_income_ttm=-5e6)
        self.assertEqual(S.valuation(ctx(f=f, m=dict(market_cap=100e6)))[0], 0)       # a reported loss, nothing says otherwise
        f = dict(f, operating_income_ttm=8e6, operating_income_ttm_end="2026-09-30")
        p, why = S.valuation(ctx(f=f, m=dict(market_cap=100e6)))
        self.assertIsNone(p)                                   # an operating profit: the net loss may be one-off
        self.assertIn("operating income $8.0M positive", why)


def facts(**tags):
    """XBRL companyfacts: tag -> [(start, end, val, filed)]."""
    return {"us-gaap": {t: {"units": {"USD": [dict(start=s, end=e, val=v, filed=fd) for s, e, v, fd in rows]}} for t, rows in tags.items()}}

PRE = "IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest"
def ytd(val25, val26, ann25, prior_ann=None):
    """FY2025 annual, 9M 2025 and 9M 2026 rows (calendar year)."""
    rows = [("2025-01-01", "2025-12-31", ann25, "2026-02-20"), ("2025-01-01", "2025-09-30", val25, "2025-11-05"),
            ("2026-01-01", "2026-09-30", val26, "2026-11-05")]
    if prior_ann is not None: rows.append(("2024-01-01", "2024-12-31", prior_ann, "2025-02-20"))
    return rows


class TestEarningsInputs(unittest.TestCase):
    def test_breakdown_from_company_facts(self):
        F = facts(**{PRE: ytd(10e6, 30e6, 20e6),                                   # TTM 20 + 30 - 10 = 40
                     "OperatingIncomeLoss": ytd(9e6, 20e6, 18e6),
                     # nested tags: the sale of equipment is part of the disposition of assets; the larger is taken, not both
                     "GainLossOnDispositionOfAssets": ytd(0, 25e6, 0),
                     "GainLossOnSaleOfPropertyPlantEquipment": ytd(0, 1e6, 0),
                     "GainsLossesOnExtinguishmentOfDebt": ytd(-1e6, 0, -1e6)})   # all in 9M 2025, outside the TTM: 0
        out = S.earnings_inputs(F)
        self.assertEqual((out["pretax_income_ttm"], out["pretax_income_ttm_end"]), (40e6, "2026-09-30"))
        self.assertEqual(out["operating_income_ttm"], 29e6)
        self.assertEqual(out["one_off_gains_ttm"], 25e6)
        self.assertEqual([i["tag"] for i in out["one_off_items"]], ["GainLossOnDispositionOfAssets"])

    def test_gain_only_tagged_this_year(self):
        # the prior-year comparative is not tagged (no such line last year): the year-to-date figure is the TTM part
        F = facts(**{PRE: ytd(10e6, 30e6, 20e6), "GainLossOnInvestments": [("2026-01-01", "2026-09-30", 12e6, "2026-11-05")]})
        out = S.earnings_inputs(F)
        self.assertEqual(out["one_off_gains_ttm"], 12e6)
        self.assertEqual(out["one_off_items"][0]["what"], "sale or revaluation of investments")

    def test_no_pretax_tag(self):
        out = S.earnings_inputs(facts(NetIncomeLoss=ytd(1e6, 2e6, 3e6)))
        self.assertIsNone(out["pretax_income_ttm"])
        self.assertIsNone(out["one_off_gains_ttm"])

    def test_cached_companyfacts_never_fetches(self):
        tmp = tempfile.mkdtemp()
        try:
            import gzip, hashlib
            url = "https://data.sec.gov/api/xbrl/companyfacts/CIK0000000042.json"
            with gzip.open(os.path.join(tmp, hashlib.sha1(url.encode()).hexdigest() + ".gz"), "wb") as fh:
                fh.write(json.dumps(dict(facts=facts(NetIncomeLoss=[]))).encode())
            with mock.patch("engine.ingestion.sec.http.CACHE", tmp), \
                 mock.patch("urllib.request.urlopen", side_effect=AssertionError("network")):
                self.assertIn("us-gaap", S.cached_companyfacts("42"))
                self.assertIsNone(S.cached_companyfacts("43"))           # not cached: None, no request
        finally:
            shutil.rmtree(tmp)


class TestInvestmentIsNotACommitment(unittest.TestCase):
    def test_honeywell_investment_labelled_material_contract(self):
        self.assertEqual(S.commitments(ctx(rels=[rel(HON)]))[0], None)        # was 9 'material_contract with HON'

    def test_samsung_private_placement(self):
        self.assertEqual(S.commitments(ctx(rels=[rel(SAMSUNG, obj="Samsung")]))[0], None)

    def test_investment_dropped_but_real_relationship_kept(self):
        rels = [rel(HON), rel("Honeywell purchased products from us during the year.", commitment="customer", typ="supplies")]
        self.assertEqual(S.commitments(ctx(rels=rels)), (2, "customer with HON in filings"))

    def test_wbx_customer_share_purchase(self):
        # second review: WBX scored 2/20 'customer with GNRC' on this passage alone
        p = ("purchased 2,139,686 Class A Shares and Generac Power Systems, Inc purchased 28,259,991 Class A Shares , in each case, "
             "at price of $ 1.24 per share.")
        self.assertIsNone(S.commitments(ctx(rels=[rel(p, commitment="customer", typ="supplies", obj="GNRC")]))[0])
        for p in ("The customer subscribed for 1.5 million shares of our common stock.",
                  "Acme acquired a 19.9% equity stake in the Company.",
                  "On October 1, 2025, we sold our equity interest in ACT Genomics to Delta Electronics, Inc."):
            self.assertIsNone(S.commitments(ctx(rels=[rel(p, commitment="customer", typ="supplies")]))[0], p)

    def test_gwhtq_sale_and_leaseback_is_financing(self):
        p = ("On July 10, 2025, the Company entered into a Sale and Leaseback Agreement with UOP, an affiliate of Honeywell, a related "
             "party, pursuant to which UOP agreed to purchase the stack assembly line used to build power module stacks for the "
             "Company's products, including the Energy Base, for a purchase price of $ 10.5 million")
        self.assertIsNone(S.commitments(ctx(rels=[rel(HON), rel(p, commitment="customer", typ="supplies")]))[0])   # was 2

    def test_purchases_of_products_still_count(self):
        r = rel("Generac purchased 12,000 units of our battery systems in fiscal 2026.", commitment="customer", typ="supplies", obj="GNRC")
        self.assertEqual(S.commitments(ctx(rels=[r]))[0], 2)
        r = rel("The Company repurchased 1,000,000 shares; Generac remains our largest customer.", commitment="customer", typ="supplies", obj="GNRC")
        self.assertEqual(S.commitments(ctx(rels=[r]))[0], 2)  # a buyback is not a customer investment

    def test_commercial_contracts_unchanged(self):
        r = rel("On May 1, 2026 we received a $120 million order under the agreement for delivery of units in 2027.")
        self.assertEqual(S.commitments(ctx(rels=[r]))[0], 9)
        # a supply agreement that also grants the customer a warrant is still a supply agreement
        r = rel("Under the five-year supply agreement, the customer also received a warrant to purchase 3,000,000 shares of our common stock.",
                commitment="supply_agreement", typ="supplies")
        self.assertEqual(S.commitments(ctx(rels=[r]))[0], 12)


class TestSituations(unittest.TestCase):
    def sit(self, b, i, e, v):
        return S.situation(dict(business=b, investment=i, evidence=mk(e, 100)), dict(valuation=dict(points=v)))

    def test_cheap_no_moat_is_reachable(self):
        self.assertEqual(self.sit(mk(30, 100), mk(90, 100), 70, 30), "cheap, no moat")
        self.assertEqual(self.sit(mk(30, 100), mk(90, 100), 70, None), "pass")      # no price: no 'cheap'
        self.assertEqual(self.sit(mk(30, 100), mk(90, 100), 70, 18), "pass")        # 15-20x is not cheap
        self.assertEqual(self.sit(mk(30, 100), mk(55, 100), 70, 30), "pass")        # cheap but weak investment case

    def test_priced_in_reads_valuation_not_the_investment_total(self):
        # synthetic: business 86% and valuation 0/30, while balance sheet and margin lift investment to 41%
        self.assertEqual(self.sit(mk(86, 100), mk(41, 100), 89, 0), "exceptional business, priced in")
        # an overpriced company with a strong balance sheet and margin is not a candidate
        self.assertEqual(self.sit(mk(86, 100), mk(60, 100), 89, 0), "exceptional business, priced in")
        self.assertEqual(self.sit(mk(86, 100), mk(60, 100), 89, 4), "exceptional business, priced in")
        self.assertEqual(self.sit(mk(86, 100), mk(65, 100), 89, 24), "candidate")

    def test_no_price_no_candidate(self):
        # AIP: investment 60/70 with valuation unknown (no market cap)
        self.assertEqual(self.sit(mk(70, 100), mk(60, 70), 70, None), "promising, needs research")
        self.assertEqual(self.sit(mk(70, 100), mk(60, 70), 59, None), "promising, needs research")
        self.assertEqual(self.sit(mk(70, 100), mk(20, 70), 70, None), "mixed")
        # without the parts the price verdicts are never given
        self.assertEqual(S.situation(dict(business=mk(70, 100), investment=mk(70, 100), evidence=mk(70, 100))), "promising, needs research")


class TestBalanceSheetDebtUnknown(unittest.TestCase):
    def test_missing_debt_is_not_zero(self):
        p, why = S.balance_sheet(ctx(f=dict(fcf_ttm=1e6), m=dict(cash=1e6, debt=None)))
        self.assertIsNone(p)                                   # was (20, '... vs debt $0M')
        self.assertNotIn("debt $0M", why)
        self.assertIn("debt unknown", why)

    def test_filed_zero_debt_counts(self):
        self.assertEqual(S.balance_sheet(ctx(f=dict(fcf_ttm=1e6), m=dict(cash=1e6, debt=0)))[0], 20)

    def test_nwtg(self):
        f = dict(fcf_ttm=-6052000, runway_years=0.085, revenue_q_end="2026-09-30")
        m = dict(cash=513000, debt=None, balance_sheet_date="2026-09-30")
        self.assertIsNone(S.balance_sheet(ctx(f=f, m=m))[0])  # was 10 'cash $1M vs debt $0M'
        self.assertEqual(S.balance_sheet(ctx(f=f, m=dict(m, debt=1165000, debt_date="2026-09-30")))[0], 0)

    def test_customer_note_alone_does_not_stand_in_for_debt(self):
        k = totals(customer_investment_debt_usd=10e6)
        p, why = S.balance_sheet(ctx(f=dict(fcf_ttm=1e6), m=dict(cash=50e6, debt=None), contracts=k))
        self.assertIsNone(p)
        self.assertIn("customer note $10M known", why)
        self.assertEqual(S.balance_sheet(ctx(f=dict(fcf_ttm=1e6), m=dict(cash=50e6, debt=0), contracts=k))[0], 20)


class TestStaleBalanceSheet(unittest.TestCase):
    def duot(self, **m):
        return ctx(f=DUOT_F, m=dict(dict(cash=44805403, cash_date="2026-09-30", debt=19108, debt_date="2017-09-30",
                                         balance_sheet_date="2017-09-30"), **m))

    def test_duot_debt_from_2017_is_not_used(self):
        p, why = S.balance_sheet(self.duot())
        self.assertIsNone(p)                                   # was 13 with 'cash $45M vs debt $0M'
        self.assertIn("debt $0.0M is dated 2017-09-30", why)
        p, why = S.financial_completeness(self.duot())
        self.assertIn("debt (stale)", why)
        p, why = S.freshness(self.duot())
        self.assertIn("not used: debt dated 2017-09-30", why)

    def test_duot_without_separate_dates(self):
        # metrics alone: balance_sheet_date is the debt date when debt is known
        self.assertIsNone(S.balance_sheet(ctx(f=DUOT_F, m=dict(cash=44805403, debt=19108, balance_sheet_date="2017-09-30")))[0])

    def test_sypr_cash_from_2020(self):
        f = dict(fcf_ttm=-2865000, runway_years=1.8, revenue_q_end="2026-10-04", shares_date="2026-11-05")
        m = dict(cash=5206000, cash_date="2020-04-05", debt=500000, debt_date="2026-10-04", balance_sheet_date="2026-10-04")
        p, why = S.balance_sheet(ctx(f=f, m=m))
        self.assertIsNone(p)                                   # was 13: runway 1.8y and cash vs debt from 2020 cash
        self.assertIn("runway unknown", why)
        self.assertIn("cash $5.2M is dated 2020-04-05", why)
        self.assertEqual(S.balance_sheet(ctx(f=f, m=dict(m, cash_date="2026-10-04")))[0], 13)

    def test_freshness_uses_the_oldest_figure_used(self):
        f = dict(revenue_q_end="2025-03-31", shares_date="2026-11-01")
        p, why = S.freshness(ctx(f=f))
        self.assertEqual(p, 0)                                 # a recent share count no longer hides old revenue
        self.assertIn("2025-03-31", why)
        f = dict(revenue_q_end="2026-09-30", shares_date="2026-11-01")
        self.assertEqual(S.freshness(ctx(f=f, m=dict(cash=1, cash_date="2026-09-30", debt=0, debt_date="2026-09-30")))[0], 10)
        # an annual-only debt figure within a year is used, and its age counts
        self.assertEqual(S.freshness(ctx(f=f, m=dict(cash=1, cash_date="2026-09-30", debt=0, debt_date="2025-12-31")))[0], 3)

    def test_undated_figures_are_accepted_as_before(self):
        self.assertEqual(S.balance_sheet(ctx(f=dict(fcf_ttm=1e6), m=dict(cash=2e6, debt=1e6)))[0], 20)

    def test_prior_fiscal_year_end_is_stale_in_any_year(self):
        # second review: '> 365 days' passed a prior year-end figure in a non-leap year (NTES: debt 2024-12-31
        # against cash and revenue 2025-12-31 scored 20/20) but not across a leap year
        for old, new in (("2024-12-31", "2025-12-31"),       # 365 days
                         ("2023-12-31", "2024-12-31"),       # 366 days (leap year)
                         ("2025-12-27", "2026-12-26")):      # 364 days (52-week fiscal year)
            f = dict(fcf_ttm=1e6, revenue_ttm_end=new)
            m = dict(cash=10e9, cash_date=new, debt=58.6e6, debt_date=old)
            p, why = S.balance_sheet(ctx(f=f, m=m))
            self.assertIsNone(p, (old, new))
            self.assertIn(f"is dated {old}", why)
        # the last annual report's figure three quarters back is still the latest balance sheet line
        f = dict(fcf_ttm=1e6, revenue_q_end="2026-09-30")
        self.assertEqual(S.balance_sheet(ctx(f=f, m=dict(cash=2e6, cash_date="2026-09-30", debt=1e6, debt_date="2025-12-31")))[0], 20)


class TestStaleShareCount(unittest.TestCase):
    """Second review: dilution scored share-count changes years older than the latest period."""
    def test_metc_old_share_count(self):
        f = dict(revenue_ttm_end="2026-09-30", revenue_q_end="2026-09-30", shares=44414085, shares_date="2023-04-30", shares_yoy=0.003)
        p, why = S.dilution(ctx(f=f))
        self.assertIsNone(p)                                   # was 10 'shares +0% YoY'
        self.assertIn("share count dated 2023-04-30", why)
        self.assertIn("shares (stale)", S.financial_completeness(ctx(f=f))[1])

    def test_gpus_and_current_counts(self):
        f = dict(revenue_q_end="2026-09-30", shares_date="2025-04-14", shares_yoy=-0.95)
        self.assertIsNone(S.dilution(ctx(f=f))[0])
        # a cover-page count after the period end, or a 20-F count at the year end, is current
        self.assertEqual(S.dilution(ctx(f=dict(f, shares_date="2026-11-05", shares_yoy=0.01)))[0], 10)
        self.assertEqual(S.dilution(ctx(f=dict(revenue_ttm_end="2025-12-31", shares_date="2025-12-31", shares_yoy=0.01)))[0], 10)
        self.assertEqual(S.dilution(ctx(f=dict(shares_yoy=0.01)))[0], 10)          # undated: as before


class TestDilutionUnknownInstruments(unittest.TestCase):
    SVCO_NOTE = dict(id="SVCO-MICRON-NOTE-2026", investor="Micron Technology, Inc.", instrument="senior unsecured convertible promissory note",
                     debt_usd=10e6, issued_shares=None, warrant_shares=None, dilution_at_current_price=None, investor_is_customer=True)

    def test_svco_unsized_note_makes_dilution_unknown(self):
        k = totals(customer_investment_dilution=None, _cis=[self.SVCO_NOTE])
        p, why = S.dilution(ctx(f=dict(shares_yoy=0.116), contracts=k))
        self.assertIsNone(p)                                   # was 2 'shares +12% YoY', note not mentioned
        self.assertIn("cannot be sized", why)

    def test_contracts_module_count_is_used(self):
        k = totals(customer_investment_dilution=None, customer_investment_dilution_unknown=1)
        self.assertIsNone(S.dilution(ctx(f=dict(shares_yoy=0.0), contracts=k))[0])
        k = totals(customer_investment_dilution=None, customer_investment_dilution_unknown=0, _cis=[self.SVCO_NOTE])
        self.assertEqual(S.dilution(ctx(f=dict(shares_yoy=0.0), contracts=k))[0], 10)

    def test_points_that_cannot_change_are_kept(self):
        k = totals(customer_investment_dilution=None, _cis=[self.SVCO_NOTE])
        p, why = S.dilution(ctx(f=dict(shares_yoy=0.30), contracts=k))
        self.assertEqual(p, 0)                                 # already 0: an extra instrument cannot lower it
        self.assertIn("cannot be sized", why)
        k = totals(customer_investment_dilution=0.05, _cis=[self.SVCO_NOTE])
        self.assertEqual(S.dilution(ctx(f=dict(shares_yoy=0.0), contracts=k))[0], 8)   # 2% already passed

    def test_deposits_are_not_dilutive(self):
        dep = dict(id="AXTI-LUMENTUM-DEPOSITS", investor="Lumentum", instrument="capacity reservation deposits", debt_usd=0,
                   dilution_at_current_price=None)
        self.assertEqual(S.dilution(ctx(f=dict(shares_yoy=0.01), contracts=totals(_cis=[dep])))[0], 10)

    def test_nlst_issued_shares_already_in_count(self):
        # 10M shares issued to Micron on 2026-10-05 are in the 2026-11-05 share count and its YoY change
        inv = [dict(id="NLST-MICRON-SHARES-2026", investor="Micron", instrument="common stock (part of a litigation settlement)",
                    investor_is_customer=False, date="2026-10-05", treatment=dict(dilutive=True, issued_shares=10e6))]
        k = K.summarize([], inv, dict(shares=388041589, shares_date="2026-11-05"), shares=388041589)
        self.assertEqual(S.dilution(ctx(f=dict(shares_yoy=0.04), contracts=k))[0], 7)   # was 5


class TestGrossMarginValidation(unittest.TestCase):
    def test_gwhtq_margin_on_negative_revenue(self):
        p, why = S.incremental_profitability(ctx(f=GWHTQ_F))
        self.assertIsNone(p)                                   # was 25 'TTM gross margin 2462%'
        self.assertIn("not a margin", why)

    def test_margin_above_100_percent(self):
        self.assertIsNone(S.incremental_profitability(ctx(f=dict(revenue_ttm=10e6, gross_margin_ttm=1.5)))[0])
        self.assertEqual(S.incremental_profitability(ctx(f=dict(revenue_ttm=10e6, gross_margin_ttm=1.0)))[0], 25)

    def test_real_gross_loss_still_zero(self):
        self.assertEqual(S.incremental_profitability(ctx(f=dict(revenue_ttm=2e6, gross_margin_ttm=-3.22)))[0], 0)

    def test_contracts_with_unknown_margin_leave_valuation_unknown(self):
        k = totals(incremental_annual_usd=240e6)
        f = dict(revenue_ttm=100e6, gross_margin_ttm=None, net_income_ttm=-10e6)
        p, why = S.valuation(ctx(f=f, m=dict(market_cap=350e6), contracts=k))
        self.assertIsNone(p)                                   # was (0, '... not positive even with contracts ...')
        self.assertIn("unknown margin", why)
        self.assertIsNone(S.valuation(ctx(f=dict(f, net_income_ttm=5e6), m=dict(market_cap=50e6), contracts=k))[0])

    def test_contracts_with_known_margin_are_added(self):
        k = totals(incremental_annual_usd=20e6)
        f = dict(OPCO, gross_margin_ttm=0.5, net_income_ttm=5e6, **pretax(5e6 / (1 - S.TAX)))
        e, note = S.future_earnings(ctx(f=f, contracts=k))
        self.assertAlmostEqual(e, 5e6 + 20e6 * 0.5 * (1 - S.TAX))
        p, why = S.valuation(ctx(f=dict(f, net_income_ttm=-20e6, **pretax(-20e6)), m=dict(market_cap=100e6), contracts=k))
        self.assertEqual(p, 0)
        self.assertIn("even with contracts", why)


class TestUnsizedContractsLeaveValuationOpen(unittest.TestCase):
    """Second review: contracts whose incremental revenue is unknown were added at zero."""
    AXTI_F = dict(revenue_ttm=170964000, revenue_ttm_end="2026-09-30", revenue_q_end="2026-09-30", gross_margin_ttm=0.44,
                  net_income_ttm=31683000, **pretax(45060000))
    @staticmethod
    def k(**t):
        rows = [dict(id="AXTI-LUMENTUM", counterparty="Lumentum Operations LLC", incremental_annual_usd=None, annual_qualifier=None),
                dict(id="AXTI-COHERENT", counterparty="Coherent Corp.", incremental_annual_usd=None, annual_qualifier=None)]
        return dict(totals=dict(dict(incremental_annual_usd=None, incremental_unknown=2), **t), contracts=rows, aggregates=[], excluded=[],
                    customer_investments=[])

    def test_axti_multiple_is_an_upper_bound(self):
        p, why = S.valuation(ctx(f=self.AXTI_F, m=dict(market_cap=2000e6), contracts=self.k()))
        self.assertIsNone(p)                                   # unsized contracts leave the points open (the multiple is an upper bound)
        self.assertIn("lower bound (not sized: Lumentum Operations LLC, Coherent Corp.)", why)
        self.assertIn("56x", why)

    def test_points_that_cannot_change_are_kept(self):
        p, why = S.valuation(ctx(f=self.AXTI_F, m=dict(market_cap=200e6), contracts=self.k()))
        self.assertEqual(p, 30)                                # 6x: more contracted revenue cannot raise it
        self.assertIn("cannot change the points", why)
        f = dict(self.AXTI_F, gross_margin_ttm=-0.2, net_income_ttm=-5e6, **pretax(-5e6))
        self.assertEqual(S.valuation(ctx(f=f, m=dict(market_cap=200e6), contracts=self.k()))[0], 0)   # gross loss: can only fall

    def test_blze_loss_with_unsized_contract(self):
        k = dict(totals=dict(incremental_annual_usd=None, incremental_unknown=1), aggregates=[], excluded=[], customer_investments=[],
                 contracts=[dict(id="BLZE-COREWEAVE", counterparty="CoreWeave, Inc.", incremental_annual_usd=None)])
        f = dict(OPCO, gross_margin_ttm=0.6, net_income_ttm=-19e6, **pretax(-18.9e6))
        p, why = S.valuation(ctx(f=f, m=dict(market_cap=500e6), contracts=k))
        self.assertIsNone(p)                                   # was 0 'earnings not positive'
        self.assertIn("CoreWeave", why)

    def test_lower_bound_total_and_unknown_status(self):
        # recurring earnings $1M + after-tax gross profit on $10M at 40% ($3.16M) = $4.16M; $100M is 24x
        f = dict(OPCO, net_income_ttm=1e6, **pretax(1e6 / (1 - S.TAX)))
        k = totals(incremental_annual_usd=10e6, incremental_qualifier="at least")
        self.assertIsNone(S.valuation(ctx(f=f, m=dict(market_cap=100e6), contracts=k))[0])
        k = totals(incremental_annual_usd=10e6, status_unknown=1)
        self.assertIsNone(S.valuation(ctx(f=f, m=dict(market_cap=100e6), contracts=k))[0])
        k = totals(incremental_annual_usd=10e6, incremental_unknown=0)          # fully sized: scored
        self.assertEqual(S.valuation(ctx(f=f, m=dict(market_cap=100e6), contracts=k))[0], 10)

    def test_unknown_margin_with_unsized_contracts(self):
        f = dict(self.AXTI_F, gross_margin_ttm=None)
        self.assertIsNone(S.valuation(ctx(f=f, m=dict(market_cap=200e6), contracts=self.k()))[0])


class TestMainEndToEnd(unittest.TestCase):
    """main() on a throwaway sector: profile dates reach the balance sheet, and situation sees valuation."""
    def test_main(self):
        tmp = tempfile.mkdtemp()
        try:
            data = os.path.join(tmp, "sectors", "t", "data")
            os.makedirs(data); os.makedirs(os.path.join(tmp, "sectors", "t", "site")); os.makedirs(os.path.join(tmp, "research", "scores"))
            co = dict(cik="0000000001", name="Stale Co", tickers=["STL"],
                      cash=dict(val=5e6, end="2020-04-05"), debt=dict(val=5e5, end="2026-09-30"),
                      metrics=dict(cash=5e6, debt=5e5, balance_sheet_date="2026-09-30", market_cap=None),
                      fundamentals=dict(revenue_ttm=100e6, revenue_q_end="2026-09-30", fcf_ttm=1e6, shares_date="2026-11-01"))
            for fn, obj in (("discovered.json", dict(companies=[co])), ("relationships.json", dict(relationships=[]))):
                with open(os.path.join(data, fn), "w") as fh: json.dump(obj, fh)
            with mock.patch.object(config, "ROOT", tmp), mock.patch("sys.stderr"):
                rows = S.main("t", ["STL"])
        finally:
            shutil.rmtree(tmp)
        bs = rows[0]["parts"]["balance_sheet"]
        self.assertIsNone(bs["points"])                        # the 2020 cash is not scored against 2026 debt
        self.assertIn("cash $5.0M is dated 2020-04-05", bs["why"])
        self.assertEqual(rows[0]["situation"], "insufficient data")

    def test_main_takes_pretax_breakdown_from_cached_facts(self):
        """Fundamentals without the pre-tax breakdown: main() reads it from cached company facts (mocked here)."""
        tmp = tempfile.mkdtemp()
        F = facts(**{PRE: ytd(10e6, 30e6, 20e6), "GainLossOnDispositionOfAssets": ytd(0, 35e6, 0)})
        try:
            data = os.path.join(tmp, "sectors", "t", "data")
            os.makedirs(data); os.makedirs(os.path.join(tmp, "sectors", "t", "site")); os.makedirs(os.path.join(tmp, "research", "scores"))
            co = dict(cik="0000000001", name="Gain Co", tickers=["GAN"], metrics=dict(market_cap=300e6, price_date="2026-12-01"),
                      fundamentals=dict(revenue_ttm=100e6, revenue_ttm_end="2026-09-30", revenue_q_end="2026-09-30", gross_margin_ttm=0.5,
                                        net_income_ttm=32e6))
            for fn, obj in (("discovered.json", dict(companies=[co])), ("relationships.json", dict(relationships=[]))):
                with open(os.path.join(data, fn), "w") as fh: json.dump(obj, fh)
            with mock.patch.object(config, "ROOT", tmp), mock.patch("sys.stderr"), \
                 mock.patch.object(S, "cached_companyfacts", return_value=F) as cf:
                rows = S.main("t", ["GAN"])
        finally:
            shutil.rmtree(tmp)
        cf.assert_called_once_with("0000000001")
        v = rows[0]["parts"]["valuation"]
        self.assertEqual(v["points"], 0)                       # net income $32M at $300M would be 9x and 30 points
        self.assertIn("disposal of assets or a business $+35.0M taken out", v["why"])
        self.assertEqual(rows[0]["fundamentals"]["pretax_income_ttm"], 40e6)


if __name__ == "__main__":
    unittest.main()
