"""Tests for the financial pillars F1-F8 (engine/scoring/pillars/financial.py). Offline, synthetic inputs."""
import unittest
from decimal import Decimal
from fractions import Fraction

from engine.scoring.pillars import config as K, financial as F, model as M

M_ = 1_000_000


def fcf_rows(n=5, ocf=100 * M_, capex=20 * M_):
    return [dict(ocf=ocf, capex=capex) for _ in range(n)]


def ic_rows(oi=100, eq=500, debt=100, cash=100, pre=100, tax=21, n=5):
    return [dict(operating_income=oi, pretax_income=pre, income_tax=tax, equity=eq, debt=debt,
                 cash_and_investments=cash) for _ in range(n)]


def share_rows(now, then, n=6, **kw):
    rows = [dict(kw) for _ in range(n)]
    return rows


def f4_rows(fcf0=100, sh0=10, fcf5=50, sh5=10, capex=0):
    mid = dict(ocf=1, capex=0, diluted_shares=10)
    return ([dict(ocf=fcf5 + capex, capex=capex, diluted_shares=sh5)] + [mid] * 4
            + [dict(ocf=fcf0 + capex, capex=capex, diluted_shares=sh0)])


def f5_rows(eps0, eps5, ni0=None, ni5=None, sh0=10, sh5=10):
    ni0 = eps0 * sh0 if ni0 is None else ni0
    ni5 = eps5 * sh5 if ni5 is None else ni5
    mid = dict(eps_diluted=1, net_income=10, diluted_shares=10)
    return [dict(eps_diluted=eps5, net_income=ni5, diluted_shares=sh5)] + [mid] * 4 + \
           [dict(eps_diluted=eps0, net_income=ni0, diluted_shares=sh0)]


class F1Tests(unittest.TestCase):
    def test_worked_example(self):
        r = F.f1(250 * M_, [10 * M_, 11 * M_, 12 * M_, 13 * M_, 14 * M_], price_age_days=1)
        self.assertEqual(r["status"], M.PASS)
        self.assertIn("5-yr average net income $12.0M", r["explanation"])
        self.assertIn("$250.0M", r["explanation"])
        self.assertEqual(r["evidence_class"], "calculated")
        self.assertEqual(r["source_kind"], "market_data")

    def test_boundary_22_5_fails_and_22_4_passes(self):
        ni = [100] * 5
        self.assertEqual(F.f1(2250, ni, price_age_days=0)["status"], M.FAIL)
        self.assertEqual(F.f1(22.5 * 100, ni, price_age_days=0)["status"], M.FAIL)
        self.assertEqual(F.f1(2240, ni, price_age_days=0)["status"], M.PASS)
        self.assertEqual(F.f1(Decimal("2249.99"), ni, price_age_days=0)["status"], M.PASS)

    def test_float_inputs_do_not_flip(self):
        ni = [0.1, 0.2, 0.1, 0.2, 0.1]          # exact mean 0.14
        self.assertEqual(F.f1(3.15, ni, price_age_days=0)["status"], M.FAIL)      # exactly 22.5x
        self.assertEqual(F.f1("3.15", ni, price_age_days=0)["status"], M.FAIL)
        self.assertEqual(F.f1(3.149, ni, price_age_days=0)["status"], M.PASS)

    def test_negative_average_fails_even_without_price(self):
        for kw in ({}, {"price_age_days": 400}, {"price_conflict": True}):
            r = F.f1(None, [-5, -5, -5, 1, 1], **kw)
            self.assertEqual(r["status"], M.FAIL, kw)
        self.assertEqual(F.f1(100, [0] * 5, price_age_days=0)["status"], M.FAIL)

    def test_missing_and_short(self):
        self.assertEqual(F.f1(100, [1, 2, 3, 4], price_age_days=0)["reason_code"], "FY_HISTORY_SHORT")
        self.assertEqual(F.f1(100, None, price_age_days=0)["reason_code"], "FY_HISTORY_SHORT")
        self.assertEqual(F.f1(100, [1, 2, None, 4, 5], price_age_days=0)["reason_code"], "TAG_MISSING")

    def test_uses_most_recent_five(self):
        r = F.f1(1000, [-9999, 100, 100, 100, 100, 100], price_age_days=0)
        self.assertEqual(r["status"], M.PASS)

    def test_price_problems(self):
        ni = [100] * 5
        self.assertEqual(F.f1(None, ni)["reason_code"], "NO_PRICE")
        self.assertEqual(F.f1(1000, ni, price_age_days=8)["reason_code"], "STALE_PRICE")
        self.assertEqual(F.f1(1000, ni)["reason_code"], "STALE_PRICE")
        self.assertEqual(F.f1(1000, ni, price_age_days=7)["status"], M.PASS)
        self.assertEqual(F.f1(1000, ni, price_age_days=0, price_conflict=True)["reason_code"], "PRICE_CONFLICT")

    def test_implausible(self):
        self.assertEqual(F.f1(-5, [100] * 5, price_age_days=0)["reason_code"], "IMPLAUSIBLE_INPUT")
        self.assertEqual(F.f1(0, [100] * 5, price_age_days=0)["reason_code"], "IMPLAUSIBLE_INPUT")
        self.assertEqual(F.f1(5, ["abc"] + [1] * 4, price_age_days=0)["reason_code"], "IMPLAUSIBLE_INPUT")

    def test_bool_is_programmer_error(self):
        with self.assertRaises(TypeError):
            F.f1(True, [1] * 5, price_age_days=0)

    def test_passthrough(self):
        r = F.f1(100, [10] * 5, price_age_days=0, as_of="2026-12-12", inputs=[{"field": "x"}], history=[{"fy": 1, "value": 2}])
        self.assertEqual(r["as_of"], "2026-12-12")
        self.assertEqual(r["inputs"], [{"field": "x"}])
        self.assertEqual(r["history"], [{"fy": 1, "value": 2}])


class F2Tests(unittest.TestCase):
    def test_pass_and_roic_value(self):
        # NOPAT = 100 * 0.79 = 79; IC = 500 + 100 - 100 = 500; ROIC 15.8%
        r = F.f2(ic_rows())
        self.assertEqual(r["status"], M.PASS)
        self.assertAlmostEqual(r["value"], 0.158)
        self.assertAlmostEqual(r["extra"]["tax_rate"], 0.21)
        self.assertNotIn("tax_default", r["flags"])
        self.assertAlmostEqual(r["extra"]["roic_cash_in"], 79 / 600, places=5)

    def test_exactly_12_percent_fails(self):
        # NOPAT 60 on IC 500 = 12% exactly (tax 40% clamps to 30% -> use default path instead)
        rows = ic_rows(oi=Fraction(60, 1) / Fraction(79, 100), pre=100, tax=21)   # NOPAT exactly 60
        r = F.f2(rows)
        self.assertEqual(r["value_exact"], "0.12")
        self.assertEqual(r["status"], M.FAIL)
        rows = ic_rows(oi=Fraction(6001, 100) / Fraction(79, 100), pre=100, tax=21)
        self.assertEqual(F.f2(rows)["status"], M.PASS)

    def test_tax_clamp_low_and_high(self):
        lo = F.f2(ic_rows(pre=100, tax=1))            # 1% -> 15%
        self.assertAlmostEqual(lo["extra"]["tax_rate"], 0.15)
        hi = F.f2(ic_rows(pre=100, tax=60))           # 60% -> 30%
        self.assertAlmostEqual(hi["extra"]["tax_rate"], 0.30)
        mid = F.f2(ic_rows(pre=100, tax=25))
        self.assertAlmostEqual(mid["extra"]["tax_rate"], 0.25)
        self.assertNotIn("tax_default", mid["flags"])
        self.assertEqual(lo["status"], M.PASS)

    def test_tax_exact_clamp_edges(self):
        self.assertAlmostEqual(F.f2(ic_rows(pre=100, tax=15))["extra"]["tax_rate"], 0.15)
        self.assertAlmostEqual(F.f2(ic_rows(pre=100, tax=30))["extra"]["tax_rate"], 0.30)

    def test_tax_default_flag(self):
        cases = [ic_rows(pre=-10, tax=5), ic_rows(pre=100, tax=-5), ic_rows(pre=None, tax=21),
                 ic_rows(pre=100, tax=None), ic_rows(pre=0, tax=0)]
        for rows in cases:
            r = F.f2(rows)
            self.assertIn("tax_default", r["flags"])
            self.assertAlmostEqual(r["extra"]["tax_rate"], 0.21)
        mixed = ic_rows()
        mixed[2]["income_tax"] = None
        self.assertIn("tax_default", F.f2(mixed)["flags"])

    def test_missing_codes(self):
        self.assertEqual(F.f2(ic_rows(n=4))["reason_code"], "FY_HISTORY_SHORT")
        self.assertEqual(F.f2(ic_rows(debt=None))["reason_code"], "DEBT_UNKNOWN")
        self.assertEqual(F.f2(ic_rows(eq=None))["reason_code"], "TAG_MISSING")
        self.assertEqual(F.f2(ic_rows(oi=None))["reason_code"], "TAG_MISSING")
        self.assertEqual(F.f2(ic_rows(cash=None))["reason_code"], "TAG_MISSING")
        self.assertEqual(F.f2(ic_rows(debt=-1))["reason_code"], "IMPLAUSIBLE_INPUT")

    def test_zero_debt_is_not_unknown(self):
        self.assertEqual(F.f2(ic_rows(debt=0))["status"], M.PASS)

    def test_ic_nonpositive_na(self):
        r = F.f2(ic_rows(eq=100, debt=0, cash=300))
        self.assertEqual(r["reason_code"], "IC_NONPOSITIVE")
        r0 = F.f2(ic_rows(eq=100, debt=0, cash=100))
        self.assertEqual(r0["reason_code"], "IC_NONPOSITIVE")

    def test_powell_like_fy0_negative_ic_uses_five_year_mean(self):
        rows = ic_rows(oi=60 * M_, eq=700 * M_, debt=0, cash=100 * M_, pre=60 * M_, tax=14 * M_)
        rows[-1].update(equity=836.9 * M_, debt=0, cash_and_investments=860.8 * M_)
        ic0 = rows[-1]["equity"] + rows[-1]["debt"] - rows[-1]["cash_and_investments"]
        self.assertAlmostEqual(ic0 / M_, -23.9, places=3)       # FY0 IC negative on its own
        r = F.f2(rows)
        self.assertNotEqual(r["reason_code"], "IC_NONPOSITIVE")  # the five-year mean is positive
        self.assertIn(r["status"], (M.PASS, M.FAIL))
        self.assertAlmostEqual(r["extra"]["invested_capital"][-1] / M_, -23.9, places=3)
        self.assertGreater(r["extra"]["mean_invested_capital"], 0)

    def test_roic_cash_in_none_when_gross_nonpositive(self):
        r = F.f2(ic_rows(eq=-100, debt=0, cash=-0 + 0))
        self.assertEqual(r["reason_code"], "IC_NONPOSITIVE")
        self.assertIsNone(r["extra"]["roic_cash_in"])

    def test_uses_most_recent_five(self):
        rows = [dict(operating_income=None, equity=None, debt=None, cash_and_investments=None)] + ic_rows()
        self.assertEqual(F.f2(rows)["status"], M.PASS)


class F3Tests(unittest.TestCase):
    def test_exactly_two_percent_fails(self):
        begin = 100_000
        end = Fraction(begin) * Fraction(102, 100) ** 5      # exactly 2% a year
        r = F.f3([begin] * 5 + [end])
        self.assertEqual(r["status"], M.FAIL)
        r2 = F.f3([begin] * 5 + [end - Fraction(1, 1000)])
        self.assertEqual(r2["status"], M.PASS)

    def test_negative_growth_and_flat_pass(self):
        self.assertEqual(F.f3([120, 1, 1, 1, 1, 100])["status"], M.PASS)
        self.assertEqual(F.f3([100] * 6)["status"], M.PASS)
        self.assertLess(F.f3([120, 1, 1, 1, 1, 100])["value"], 0)

    def test_dilution_fails(self):
        r = F.f3([100, 1, 1, 1, 1, 150])
        self.assertEqual(r["status"], M.FAIL)
        self.assertEqual(r["extra"]["growth_factor"], "1.5")
        self.assertAlmostEqual(r["value"], 1.5 ** 0.2 - 1, places=5)

    def test_float_boundary_no_flip(self):
        # 1.02**5 as a float is inexact; the exact decision uses Fractions
        r = F.f3([1000] * 5 + [1000 * 1.02 ** 5])
        self.assertIn(r["status"], (M.PASS, M.FAIL))
        self.assertEqual(F.f3([1000] * 5 + ["1104.08080320"])["status"], M.FAIL)
        self.assertEqual(F.f3([1000] * 5 + ["1104.0807"])["status"], M.PASS)

    def test_na_codes(self):
        self.assertEqual(F.f3([1] * 5)["reason_code"], "FY_HISTORY_SHORT")
        self.assertEqual(F.f3([100] * 6, split_resolved=False)["reason_code"], "SPLIT_UNRESOLVED")
        self.assertEqual(F.f3([100] * 6, shares_stale=True)["reason_code"], "SHARES_STALE")
        self.assertEqual(F.f3([None] + [1] * 5)["reason_code"], "TAG_MISSING")
        self.assertEqual(F.f3([100] * 5 + [None])["reason_code"], "TAG_MISSING")
        self.assertEqual(F.f3([0] + [1] * 5)["reason_code"], "IMPLAUSIBLE_INPUT")
        self.assertEqual(F.f3([-5] + [1] * 4 + [10])["reason_code"], "IMPLAUSIBLE_INPUT")


class F4Tests(unittest.TestCase):
    def test_pass(self):
        r = F.f4(f4_rows(fcf0=100, sh0=10, fcf5=50, sh5=10))
        self.assertEqual(r["status"], M.PASS)
        self.assertAlmostEqual(r["value"], 5.0)
        self.assertAlmostEqual(r["extra"]["fcf_per_share_now"], 10.0)
        self.assertAlmostEqual(r["extra"]["fcf_per_share_then"], 5.0)

    def test_zero_difference_fails(self):
        self.assertEqual(F.f4(f4_rows(fcf0=50, sh0=10, fcf5=50, sh5=10))["status"], M.FAIL)

    def test_dilution_can_flip(self):
        self.assertEqual(F.f4(f4_rows(fcf0=100, sh0=40, fcf5=50, sh5=10))["status"], M.FAIL)

    def test_positive_difference_but_negative_now_fails(self):
        r = F.f4(f4_rows(fcf0=-10, sh0=10, fcf5=-50, sh5=10))
        self.assertEqual(r["status"], M.FAIL)
        self.assertGreater(r["value"], 0)
        self.assertIn("not positive", r["explanation"])

    def test_capex_subtracted_and_unknown(self):
        r = F.f4(f4_rows(fcf0=100, sh0=10, fcf5=50, sh5=10, capex=30))
        self.assertAlmostEqual(r["extra"]["fcf_per_share_now"], 10.0)
        rows = f4_rows()
        rows[-1]["capex"] = None
        self.assertEqual(F.f4(rows)["reason_code"], "CAPEX_UNKNOWN")
        rows = f4_rows()
        rows[0]["capex"] = None
        self.assertEqual(F.f4(rows)["reason_code"], "CAPEX_UNKNOWN")
        rows = f4_rows()
        rows[-1]["capex"] = -3
        self.assertEqual(F.f4(rows)["reason_code"], "IMPLAUSIBLE_INPUT")

    def test_na_codes(self):
        self.assertEqual(F.f4(f4_rows()[:5])["reason_code"], "FY_HISTORY_SHORT")
        self.assertEqual(F.f4(f4_rows(), split_resolved=False)["reason_code"], "SPLIT_UNRESOLVED")
        rows = f4_rows()
        rows[-1]["diluted_shares"] = None
        self.assertEqual(F.f4(rows)["reason_code"], "TAG_MISSING")
        rows = f4_rows()
        rows[0]["ocf"] = None
        self.assertEqual(F.f4(rows)["reason_code"], "TAG_MISSING")
        rows = f4_rows()
        rows[0]["diluted_shares"] = 0
        self.assertEqual(F.f4(rows)["reason_code"], "IMPLAUSIBLE_INPUT")

    def test_middle_years_not_required(self):
        rows = f4_rows()
        for r in rows[1:5]:
            r.update(ocf=None, capex=None, diluted_shares=None)
        self.assertEqual(F.f4(rows)["status"], M.PASS)

    def test_wc_swing_flag(self):
        r = F.f4(f4_rows(fcf0=100, fcf5=50, capex=0), wc_swing=30)       # 30 of OCF 100 = 30%
        self.assertIn("wc_swing", r["flags"])
        self.assertIn("wc_swing", r["explanation"])
        self.assertNotIn("wc_swing", F.f4(f4_rows(), wc_swing=25)["flags"])     # exactly 25% is not over
        self.assertNotIn("wc_swing", F.f4(f4_rows())["flags"])
        self.assertEqual(r["status"], M.PASS)          # score stays on plain values


class F5Tests(unittest.TestCase):
    def test_pass_and_values(self):
        r = F.f5(f5_rows(3.0, 2.0))
        self.assertEqual(r["status"], M.PASS)
        self.assertAlmostEqual(r["value"], 1.0)

    def test_zero_difference_fails(self):
        self.assertEqual(F.f5(f5_rows(2.0, 2.0))["status"], M.FAIL)

    def test_positive_diff_negative_now_fails(self):
        self.assertEqual(F.f5(f5_rows(-1.0, -3.0))["status"], M.FAIL)

    def test_consistency_boundary_exactly_five_percent_ok(self):
        # implied 2.00, reported 2.10 = exactly +5% -> consistent; 2.11 -> inconsistent
        rows = f5_rows(3.0, 2.0)
        rows[-1].update(eps_diluted=2.10, net_income=20, diluted_shares=10)
        self.assertEqual(F.f5(rows)["status"], M.PASS)
        rows[-1]["eps_diluted"] = 2.11
        self.assertEqual(F.f5(rows)["reason_code"], "EPS_INCONSISTENT")
        rows[-1]["eps_diluted"] = 1.90          # -5% ok
        self.assertEqual(F.f5(rows)["status"], M.FAIL if 1.90 <= 2.0 else M.PASS)
        rows[-1]["eps_diluted"] = 1.89
        self.assertEqual(F.f5(rows)["reason_code"], "EPS_INCONSISTENT")

    def test_inconsistent_at_fy_minus_5(self):
        rows = f5_rows(3.0, 2.0)
        rows[0]["eps_diluted"] = 1.0
        self.assertEqual(F.f5(rows)["reason_code"], "EPS_INCONSISTENT")

    def test_implied_zero_requires_zero_eps(self):
        rows = f5_rows(3.0, 0.0, ni5=0)
        self.assertEqual(F.f5(rows)["status"], M.PASS)
        rows[0]["eps_diluted"] = 0.01
        self.assertEqual(F.f5(rows)["reason_code"], "EPS_INCONSISTENT")

    def test_na_codes(self):
        self.assertEqual(F.f5(f5_rows(3, 2)[:5])["reason_code"], "FY_HISTORY_SHORT")
        self.assertEqual(F.f5(f5_rows(3, 2), split_resolved=False)["reason_code"], "SPLIT_UNRESOLVED")
        for key in ("net_income", "diluted_shares", "eps_diluted"):
            rows = f5_rows(3, 2)
            rows[-1][key] = None
            self.assertEqual(F.f5(rows)["reason_code"], "TAG_MISSING", key)
        rows = f5_rows(3, 2)
        rows[0]["diluted_shares"] = -4
        self.assertEqual(F.f5(rows)["reason_code"], "IMPLAUSIBLE_INPUT")


class F6Tests(unittest.TestCase):
    def rev(self, begin, end):
        return [begin, 0, 0, 0, 0, end]

    def test_worked_example_endpoints(self):
        r = F.f6(self.rev(100, 200))
        self.assertEqual(r["status"], M.PASS)
        self.assertAlmostEqual(r["value"], 2 ** 0.2 - 1, places=5)        # 14.87%
        self.assertEqual(r["extra"]["growth_factor"], "2")
        r = F.f6(self.rev(100, 150))
        self.assertAlmostEqual(r["value"], 0.0845, places=4)
        self.assertEqual(r["status"], M.PASS)
        r = F.f6(self.rev(100, 130))
        self.assertAlmostEqual(r["value"], 0.0539, places=4)
        self.assertEqual(r["status"], M.PASS)
        r = F.f6(self.rev(100, 127))
        self.assertAlmostEqual(r["value"], 0.0490, places=3)
        self.assertEqual(r["status"], M.FAIL)

    def test_exactly_five_percent_fails(self):
        end = Fraction(1_000_000) * Fraction(105, 100) ** 5
        r = F.f6(self.rev(1_000_000, end))
        self.assertEqual(r["status"], M.FAIL)
        self.assertEqual(F.f6(self.rev(1_000_000, end + Fraction(1, 100)))["status"], M.PASS)
        self.assertEqual(F.f6(self.rev(1_000_000, end - Fraction(1, 100)))["status"], M.FAIL)
        # decimal text of the same factor, exactly
        self.assertEqual(F.f6(self.rev(100000, "127628.15625"))["status"], M.FAIL)
        self.assertEqual(F.f6(self.rev(100000, "127628.15626"))["status"], M.PASS)

    def test_decline_and_zero_end(self):
        r = F.f6(self.rev(100, 50))
        self.assertEqual(r["status"], M.FAIL)
        self.assertLess(r["value"], 0)
        r = F.f6(self.rev(100, 0))
        self.assertEqual(r["status"], M.FAIL)
        self.assertAlmostEqual(r["value"], -1.0)

    def test_flags_and_na(self):
        r = F.f6(self.rev(100, 200), acquisition_driven=True)
        self.assertEqual(r["status"], M.PASS)
        self.assertIn("acquisition_driven", r["flags"])
        self.assertNotIn("acquisition_driven", F.f6(self.rev(100, 200))["flags"])
        self.assertEqual(F.f6(self.rev(100, 200), recast=True)["reason_code"], "REVENUE_RECAST")
        self.assertEqual(F.f6(self.rev(100, 200), currency_mismatch=True)["reason_code"], "CURRENCY_MISMATCH")
        self.assertEqual(F.f6([1] * 5)["reason_code"], "FY_HISTORY_SHORT")
        self.assertEqual(F.f6(self.rev(None, 5))["reason_code"], "TAG_MISSING")
        self.assertEqual(F.f6(self.rev(5, None))["reason_code"], "TAG_MISSING")
        self.assertEqual(F.f6(self.rev(0, 5))["reason_code"], "IMPLAUSIBLE_INPUT")
        self.assertEqual(F.f6(self.rev(-5, 5))["reason_code"], "IMPLAUSIBLE_INPUT")
        self.assertEqual(F.f6(self.rev(5, -5))["reason_code"], "IMPLAUSIBLE_INPUT")


class F7Tests(unittest.TestCase):
    def test_boundary_4x_fails(self):
        rows = fcf_rows(ocf=120, capex=20)           # FCF 100
        self.assertEqual(F.f7(400, rows)["status"], M.FAIL)
        self.assertEqual(F.f7(399.99, rows)["status"], M.PASS)
        self.assertEqual(F.f7(Decimal("399.9"), rows)["status"], M.PASS)

    def test_float_trap(self):
        rows = fcf_rows(ocf=0.3, capex=0.1)          # FCF 0.2 exactly
        self.assertEqual(F.f7(0.8, rows)["status"], M.FAIL)       # 0.8 / 0.2 = 4 exactly
        self.assertEqual(F.f7(0.79, rows)["status"], M.PASS)

    def test_zero_debt_passes(self):
        r = F.f7(0, fcf_rows())
        self.assertEqual(r["status"], M.PASS)
        self.assertEqual(r["value"], 0)

    def test_nonpositive_average_fcf_fails_even_with_unknown_debt(self):
        for ocf, capex in ((10, 10), (10, 20)):
            r = F.f7(None, fcf_rows(ocf=ocf, capex=capex))
            self.assertEqual(r["status"], M.FAIL)
        r = F.f7(0, fcf_rows(ocf=10, capex=20))
        self.assertEqual(r["status"], M.FAIL)

    def test_average_not_last_year(self):
        rows = [dict(ocf=100, capex=0)] * 4 + [dict(ocf=-100, capex=0)]
        self.assertEqual(F.f7(100, rows)["status"], M.PASS)        # average 60, 100/60 < 4

    def test_debt_unknown(self):
        self.assertEqual(F.f7(None, fcf_rows())["reason_code"], "DEBT_UNKNOWN")

    def test_total_debt_sensitivity(self):
        r = F.f7(100, fcf_rows(ocf=120, capex=20), total_debt=300)
        self.assertAlmostEqual(r["extra"]["total_debt_coverage"], 3.0)
        self.assertNotIn("total_debt_coverage", F.f7(100, fcf_rows())["extra"])

    def test_na_codes(self):
        self.assertEqual(F.f7(0, fcf_rows(4))["reason_code"], "FY_HISTORY_SHORT")
        rows = fcf_rows()
        rows[1]["capex"] = None
        self.assertEqual(F.f7(0, rows)["reason_code"], "CAPEX_UNKNOWN")
        rows = fcf_rows()
        rows[1]["ocf"] = None
        self.assertEqual(F.f7(0, rows)["reason_code"], "TAG_MISSING")
        rows = fcf_rows()
        rows[1]["capex"] = -1
        self.assertEqual(F.f7(0, rows)["reason_code"], "IMPLAUSIBLE_INPUT")
        self.assertEqual(F.f7(-5, fcf_rows())["reason_code"], "IMPLAUSIBLE_INPUT")

    def test_wc_swing(self):
        rows = fcf_rows()
        r = F.f7(0, rows, wc_swing=30 * M_)
        self.assertIn("wc_swing", r["flags"])
        self.assertIn("wc_swing", F.f7(None, fcf_rows(ocf=1, capex=2), wc_swing=5)["flags"])
        self.assertNotIn("wc_swing", F.f7(0, rows)["flags"])


class F8Tests(unittest.TestCase):
    def test_boundary_20x_fails(self):
        rows = fcf_rows(ocf=120, capex=20)
        self.assertEqual(F.f8(2000, rows, price_age_days=0)["status"], M.FAIL)
        self.assertEqual(F.f8(1999.99, rows, price_age_days=0)["status"], M.PASS)

    def test_nonpositive_average_fails_without_price(self):
        rows = fcf_rows(ocf=10, capex=10)
        for kw in ({}, {"price_age_days": 99}, {"price_conflict": True}):
            self.assertEqual(F.f8(None, rows, **kw)["status"], M.FAIL)

    def test_price_problems(self):
        rows = fcf_rows()
        self.assertEqual(F.f8(None, rows)["reason_code"], "NO_PRICE")
        self.assertEqual(F.f8(1000, rows)["reason_code"], "STALE_PRICE")
        self.assertEqual(F.f8(1000, rows, price_age_days=8)["reason_code"], "STALE_PRICE")
        self.assertEqual(F.f8(1000, rows, price_age_days=1, price_conflict=True)["reason_code"], "PRICE_CONFLICT")

    def test_other_na(self):
        self.assertEqual(F.f8(1000, fcf_rows(3), price_age_days=0)["reason_code"], "FY_HISTORY_SHORT")
        rows = fcf_rows()
        rows[0]["capex"] = None
        self.assertEqual(F.f8(1000, rows, price_age_days=0)["reason_code"], "CAPEX_UNKNOWN")
        self.assertEqual(F.f8(-1, fcf_rows(), price_age_days=0)["reason_code"], "IMPLAUSIBLE_INPUT")

    def test_wc_swing_kept_on_na(self):
        r = F.f8(None, fcf_rows(), wc_swing=90 * M_ * 0 + 500 * M_)
        self.assertEqual(r["reason_code"], "NO_PRICE")
        self.assertIn("wc_swing", r["flags"])


class PowellLikeTests(unittest.TestCase):
    """Synthetic Powell-like fixture: FY0 OCF 433.69M with a +284.199M contract-balance swing."""
    OCF0, CAPEX0, SWING = 433_690_000, 18_500_000, 284_199_000

    def rows5(self):
        base = [dict(ocf=60 * M_, capex=10 * M_) for _ in range(4)]
        return base + [dict(ocf=self.OCF0, capex=self.CAPEX0)]

    def test_wc_swing_flag_fixture(self):
        self.assertTrue(M.wc_swing_flag(self.SWING, self.OCF0))
        f7 = F.f7(0, self.rows5(), wc_swing=self.SWING)
        f8 = F.f8(2_000 * M_, self.rows5(), price_age_days=0, wc_swing=self.SWING)
        rows6 = [dict(ocf=40 * M_, capex=10 * M_, diluted_shares=12 * M_)] + \
                [dict(ocf=60 * M_, capex=10 * M_, diluted_shares=12 * M_)] * 4 + \
                [dict(ocf=self.OCF0, capex=self.CAPEX0, diluted_shares=12 * M_)]
        f4 = F.f4(rows6, wc_swing=self.SWING)
        for r in (f4, f7, f8):
            self.assertIn("wc_swing", r["flags"], r["id"])
            self.assertIn("wc_swing", r["explanation"], r["id"])
        self.assertEqual(f4["status"], M.PASS)
        self.assertEqual(f7["status"], M.PASS)

    def test_plain_values_unchanged_by_flag(self):
        a = F.f8(2_000 * M_, self.rows5(), price_age_days=0, wc_swing=self.SWING)
        b = F.f8(2_000 * M_, self.rows5(), price_age_days=0)
        self.assertEqual((a["status"], a["value_exact"]), (b["status"], b["value_exact"]))
        self.assertNotIn("wc_swing", b["flags"])

    def test_threshold_edge_of_flag(self):
        self.assertFalse(M.wc_swing_flag(self.OCF0 * 0.25, self.OCF0))
        self.assertTrue(M.wc_swing_flag(self.OCF0 * 0.25 + 1, self.OCF0))

    def test_ic_nonpositive_in_fy0_but_mean_positive(self):
        # equity 836.9M, cash 860.8M, no debt -> FY0 IC = -23.9M; earlier years with less cash
        rows = []
        for eq, cash in ((500, 150), (560, 200), (640, 300), (730, 450)):
            rows.append(dict(operating_income=50 * M_, pretax_income=52 * M_, income_tax=12 * M_,
                             equity=eq * M_, debt=0, cash_and_investments=cash * M_))
        rows.append(dict(operating_income=260 * M_, pretax_income=270 * M_, income_tax=50 * M_,
                         equity=836.9 * M_, debt=0, cash_and_investments=860.8 * M_))
        r = F.f2(rows)
        self.assertIn(r["status"], (M.PASS, M.FAIL))
        self.assertAlmostEqual(r["extra"]["invested_capital"][-1] / M_, -23.9, places=3)
        # all five years like FY0: mean IC negative -> NA
        same = [dict(rows[-1]) for _ in range(5)]
        self.assertEqual(F.f2(same)["reason_code"], "IC_NONPOSITIVE")

    def test_f7_zero_debt_with_positive_average(self):
        r = F.f7(0, self.rows5())
        self.assertEqual(r["status"], M.PASS)
        self.assertEqual(r["reason_code"], None)


class PrecedenceTests(unittest.TestCase):
    def test_missing_input_before_certain_fail(self):
        # a missing year is NA even though the visible average is negative
        self.assertEqual(F.f1(None, [-1, -1, -1, -1, None])["reason_code"], "TAG_MISSING")
        rows = fcf_rows(ocf=1, capex=5)
        rows[0]["capex"] = None
        self.assertEqual(F.f7(0, rows)["reason_code"], "CAPEX_UNKNOWN")
        self.assertEqual(F.f8(None, rows)["reason_code"], "CAPEX_UNKNOWN")

    def test_certain_fail_before_price_problem(self):
        self.assertEqual(F.f1(100, [-1] * 5, price_age_days=999, price_conflict=True)["status"], M.FAIL)
        self.assertEqual(F.f8(100, fcf_rows(ocf=1, capex=5), price_age_days=999, price_conflict=True)["status"], M.FAIL)

    def test_price_problem_before_threshold(self):
        # would pass on the numbers, but the price is stale
        self.assertEqual(F.f1(1, [100] * 5, price_age_days=30)["reason_code"], "STALE_PRICE")
        self.assertEqual(F.f8(1, fcf_rows(), price_age_days=30)["reason_code"], "STALE_PRICE")

    def test_price_conflict_over_stale(self):
        self.assertEqual(F.f1(100, [100] * 5, price_age_days=30, price_conflict=True)["reason_code"], "PRICE_CONFLICT")


class RecordTests(unittest.TestCase):
    def test_evaluators(self):
        self.assertEqual(sorted(F.EVALUATORS), [f"F{i}" for i in range(1, 9)])
        for pid, fn in F.EVALUATORS.items():
            self.assertTrue(callable(fn))

    def test_records_carry_ids_and_config(self):
        for r in (F.f3([100] * 6), F.f1(None, [1] * 5), F.f6([1, 2, 3, 4, 5, 6])):
            self.assertEqual(r["config_version"], K.version())
            self.assertEqual(r["config_sha256"], K.sha256())
            self.assertEqual(r["category"], "financial")
        self.assertTrue(F.f1(None, [1] * 5)["licensed"])
        self.assertFalse(F.f3([100] * 6)["licensed"])

    def test_every_function_never_returns_none_on_empty(self):
        outs = [F.f1(None, None), F.f2(None), F.f3(None), F.f4(None), F.f5(None), F.f6(None), F.f7(None, None),
                F.f8(None, None)]
        for r in outs:
            self.assertEqual(r["status"], M.NA)
            self.assertEqual(r["reason_code"], "FY_HISTORY_SHORT")

    def test_explanations_nonempty(self):
        ok = F.f2(ic_rows())
        self.assertIn("ROIC", ok["explanation"])
        self.assertTrue(F.f7(0, fcf_rows())["explanation"])

    def test_na_codes_subset_of_config(self):
        cases = {
            "F1": [F.f1(None, [1] * 5), F.f1(1, [1] * 5, price_age_days=9), F.f1(1, [1] * 5, price_age_days=0, price_conflict=True),
                   F.f1(1, [1] * 4), F.f1(1, [None] * 5), F.f1(-1, [1] * 5, price_age_days=0), F.f1(1, ["x"] * 5, price_age_days=0)],
            "F2": [F.f2(ic_rows(n=3)), F.f2(ic_rows(eq=None)), F.f2(ic_rows(debt=None)), F.f2(ic_rows(eq=0, debt=0, cash=5)),
                   F.f2(ic_rows(debt=-1))],
            "F3": [F.f3([1] * 5), F.f3([1] * 6, split_resolved=False), F.f3([1] * 6, shares_stale=True),
                   F.f3([None] * 6), F.f3([0] * 6)],
            "F4": [F.f4(f4_rows()[:2]), F.f4(f4_rows(), split_resolved=False), F.f4([dict(ocf=1, capex=None, diluted_shares=1)] * 6),
                   F.f4([dict(ocf=None, capex=1, diluted_shares=1)] * 6), F.f4([dict(ocf=1, capex=-1, diluted_shares=1)] * 6)],
            "F5": [F.f5([]), F.f5(f5_rows(1, 1), split_resolved=False), F.f5(f5_rows(9, 1, ni0=1)),
                   F.f5([dict(eps_diluted=1, net_income=None, diluted_shares=1)] * 6),
                   F.f5([dict(eps_diluted=1, net_income=1, diluted_shares=0)] * 6)],
            "F6": [F.f6([1] * 3), F.f6([1] * 6, recast=True), F.f6([1] * 6, currency_mismatch=True), F.f6([None] * 6),
                   F.f6([0] * 6)],
            "F7": [F.f7(0, []), F.f7(None, fcf_rows()), F.f7(0, [dict(ocf=1, capex=None)] * 5),
                   F.f7(0, [dict(ocf=None, capex=1)] * 5), F.f7(-1, fcf_rows())],
            "F8": [F.f8(None, fcf_rows()), F.f8(1, fcf_rows(), price_age_days=20), F.f8(1, fcf_rows(), price_age_days=0, price_conflict=True),
                   F.f8(1, []), F.f8(-1, fcf_rows(), price_age_days=0), F.f8(1, [dict(ocf=1, capex=None)] * 5, price_age_days=0),
                   F.f8(1, [dict(ocf=None, capex=1)] * 5, price_age_days=0)],
        }
        seen = {}
        for pid, recs in cases.items():
            allowed = set(K.pillar(pid)["na_codes"])
            for r in recs:
                self.assertEqual(r["id"], pid)
                if r["status"] == M.NA:
                    seen.setdefault(pid, set()).add(r["reason_code"])
                    self.assertIn(r["reason_code"], allowed, f"{pid} emitted {r['reason_code']}")
        for pid, codes in seen.items():          # every config code for the pillar is exercised, bar FY_GAP
            self.assertEqual(codes, set(K.pillar(pid)["na_codes"]) - {"FY_GAP"}, pid)



# ---------------------------------------------------------------------------------------------- adversarial review
import itertools
import time

_NASTY = [None, 0, -1, 1, 0.0, 1e-300, 5e-324, 1e300, 1e308, -1e308, 10 ** 400, -10 ** 400, "0", "-3.5", "1e5", "abc",
          "", "nan", "1e999999999", "1e-999999999", Decimal("1e500"), Decimal("-0.0000001"), Fraction(1, 3),
          Fraction(1, 10 ** 500), float("nan"), float("inf"), float("-inf"), Decimal("NaN"), Decimal("sNaN"), 2.5, 100,
          1000000]
_SMALL = [None, 0, -1, 1, 1e300, 10 ** 400, "abc", "1e999999999", float("nan"), Fraction(1, 10 ** 500), 2.5, Decimal("NaN")]


class FuzzNeverRaises(unittest.TestCase):
    """Every function, nasty inputs (None, 0, negative, tiny, huge, NaN, inf, text, Decimal, Fraction): always a valid
    record, every NA code inside the pillar's na_codes, never an exception or a hang."""

    def check(self, pid, calls):
        t0 = time.time()
        for fn, a, k in calls:
            try:
                r = fn(*a, **k)
            except Exception as e:                      # pragma: no cover - the failure message is the point
                self.fail(f"{pid} raised {type(e).__name__}: {str(e)[:80]} for {str(a)[:100]} {str(k)[:100]}")
            self.assertEqual(r["id"], pid)
            self.assertIn(r["status"], (M.PASS, M.FAIL, M.NA))
            if r["status"] == M.NA:
                self.assertIn(r["reason_code"], K.pillar(pid)["na_codes"], (r["explanation"], str(a)[:80]))
            else:
                self.assertIsNone(r["reason_code"])
        self.assertLess(time.time() - t0, 60)

    def test_f1(self):
        self.check("F1", ((F.f1, (mc, [v] * 5 if j else [v, 1, 2, 3, 4]), dict(price_age_days=age, price_conflict=cf))
                          for mc, v, age, cf, j in itertools.product(_NASTY, _NASTY, (None, 0, 8), (False, True), (0, 1))))

    def test_f2(self):
        keys = ["operating_income", "pretax_income", "income_tax", "equity", "debt", "cash_and_investments"]

        def calls():
            for k, v in itertools.product(keys, _NASTY):
                row = dict(operating_income=10, pretax_income=10, income_tax=2, equity=50, debt=5, cash_and_investments=3)
                row[k] = v
                yield F.f2, ([dict(row) for _ in range(5)],), {}
                yield F.f2, ([dict(row, **{k: 1}) for _ in range(4)] + [row],), {}
        self.check("F2", calls())

    def test_f3_f6(self):
        for pid, fn in (("F3", F.f3), ("F6", F.f6)):
            self.check(pid, ((fn, ([b, 1, 1, 1, 1, e],), {}) for b, e in itertools.product(_NASTY, _NASTY)))

    def test_f4(self):
        self.check("F4", ((F.f4, ([dict(ocf=a, capex=b, diluted_shares=c), {}, {}, {}, {}, dict(ocf=d, capex=0, diluted_shares=c)],),
                           dict(wc_swing=a)) for a, b, c, d in itertools.product(_SMALL, repeat=4)))

    def test_f5(self):
        self.check("F5", ((F.f5, ([dict(eps_diluted=a, net_income=b, diluted_shares=c)] + [{}] * 4
                                  + [dict(eps_diluted=d, net_income=b, diluted_shares=c)],), {})
                          for a, b, c, d in itertools.product(_SMALL, repeat=4)))

    def test_f7(self):
        self.check("F7", ((F.f7, (debt, [dict(ocf=o, capex=c)] * 5), dict(total_debt=debt, wc_swing=sw))
                          for debt, o, c, sw in itertools.product(_SMALL, _SMALL, _SMALL, (None, 5, "x", 1e308))))

    def test_f8(self):
        self.check("F8", ((F.f8, (mc, [dict(ocf=o, capex=c)] * 5), dict(price_age_days=0, wc_swing=sw))
                          for mc, o, c, sw in itertools.product(_SMALL, _SMALL, _SMALL, (None, 5, "x"))))


class ReviewDefects(unittest.TestCase):
    def test_garbage_wc_swing_is_na_not_exception(self):
        r = F.f4([dict(ocf=100, capex=10, diluted_shares=10)] * 6, wc_swing="abc")
        self.assertEqual((r["status"], r["reason_code"]), (M.NA, "IMPLAUSIBLE_INPUT"))

    def test_overflow_is_na_not_exception(self):
        for fn in (F.f3, F.f6):
            r = fn([1, 1, 1, 1, 1, 10 ** 400])
            self.assertEqual((r["status"], r["reason_code"]), (M.NA, "IMPLAUSIBLE_INPUT"))
        # in range inputs whose ratio cannot be displayed
        r = F.f1(Fraction(10 ** 50), [Fraction(1, 10 ** 500)] * 5, price_age_days=0)
        self.assertEqual((r["status"], r["reason_code"]), (M.NA, "IMPLAUSIBLE_INPUT"))

    def test_exponent_bomb_returns_quickly(self):
        t = time.time()
        r = F.f1("1e999999999", [1] * 5, price_age_days=0)
        self.assertLess(time.time() - t, 2)
        self.assertEqual(r["reason_code"], "IMPLAUSIBLE_INPUT")

    def test_f5_missing_value_reported_before_inconsistency(self):
        rows = [dict(eps_diluted=9, net_income=10, diluted_shares=10)] + [{}] * 4 + \
               [dict(eps_diluted=1, net_income=None, diluted_shares=10)]
        self.assertEqual(F.f5(rows)["reason_code"], "TAG_MISSING")

    def test_explanations_never_round_onto_the_threshold(self):
        self.assertNotIn("22.5x < 22.5x", F.f1(2249, [100] * 5, price_age_days=0)["explanation"])
        self.assertIn("22.49x < 22.5x", F.f1(2249, [100] * 5, price_age_days=0)["explanation"])
        self.assertIn("19.996x < 20x", F.f8(1999.6, fcf_rows(ocf=100, capex=0), price_age_days=0)["explanation"])
        self.assertIn("CAGR 1.999% < 2.0%", F.f3([100] * 5 + [110.4])["explanation"])
        self.assertIn("CAGR 2.0% >= 2.0%", F.f3([100] * 5 + [110.40808032])["explanation"])      # exactly 2%
        self.assertIn("CAGR 5.0% <= 5.0%", F.f6([100] * 5 + [127.62815625])["explanation"])      # exactly 5%
        self.assertIn("coverage 3.999x < 4x", F.f7(3999, fcf_rows(ocf=1000, capex=0))["explanation"])

if __name__ == "__main__":
    unittest.main()


class Round2Decisions(unittest.TestCase):
    """CAGR display-only records, IMPLAUSIBLE_INPUT for out-of-range numbers, FY_GAP, and pinned decisions."""

    def test_cagr_records_are_display_only(self):
        for r, factor in ((F.f3([100, 1, 1, 1, 1, 150]), "1.5"), (F.f6([100, 0, 0, 0, 0, 200]), "2")):
            self.assertIsNone(r["value_exact"])
            self.assertIsNotNone(r["value"])
            self.assertEqual(r["extra"]["growth_factor"], factor)       # the exact end/begin factor stays exact

    def test_out_of_range_numbers_are_implausible(self):
        big = 10 ** 70
        cases = [F.f1(big, [1] * 5, price_age_days=0), F.f1("1e90", [1] * 5, price_age_days=0),
                 F.f3([1, 1, 1, 1, 1, big]), F.f3(["x"] + [1] * 5), F.f6([big, 0, 0, 0, 0, 1]),
                 F.f6([Fraction(1, 10 ** 90), 0, 0, 0, 0, 1]), F.f7(big, fcf_rows()), F.f8("1e999", fcf_rows(), price_age_days=0),
                 F.f2(ic_rows(oi="1e90"))]
        for r in cases:
            self.assertEqual((r["status"], r["reason_code"]), (M.NA, "IMPLAUSIBLE_INPUT"), r["id"])

    def test_fy_gap_is_configured_but_never_emitted(self):
        for pid in ("F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8"):
            self.assertIn("FY_GAP", K.pillar(pid)["na_codes"], pid)
        recs = [F.f1(1, [1] * 4), F.f2([]), F.f3([1] * 5), F.f4([]), F.f5([]), F.f6([1] * 3), F.f7(1, []), F.f8(1, [])]
        for r in recs:
            self.assertEqual(r["reason_code"], "FY_HISTORY_SHORT")

    def test_f2_tag_missing_reported_before_debt_unknown(self):
        rows = ic_rows(debt=None)
        rows[2] = dict(rows[2], equity=None)                 # one year lacks equity, every year lacks debt
        r = F.f2(rows)
        self.assertEqual((r["status"], r["reason_code"]), (M.NA, "TAG_MISSING"))
        self.assertEqual(F.f2(ic_rows(debt=None))["reason_code"], "DEBT_UNKNOWN")

    def test_nonpositive_average_fail_carries_no_value(self):
        for r in (F.f1(None, [-1] * 5), F.f1(100, [0] * 5, price_age_days=99),
                  F.f7(10, fcf_rows(ocf=1, capex=5)), F.f7(None, fcf_rows(ocf=0, capex=0)),
                  F.f8(None, fcf_rows(ocf=1, capex=5)), F.f8(100, fcf_rows(ocf=0, capex=0), price_conflict=True)):
            self.assertEqual(r["status"], M.FAIL, r["id"])
            self.assertIsNone(r["value"], r["id"])
            self.assertIsNone(r["value_exact"], r["id"])
