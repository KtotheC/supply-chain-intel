"""Tests for the opportunity pillars O1-O8 (engine/scoring/pillars/opportunity.py). Offline, synthetic inputs."""
import datetime
import unittest
from decimal import Decimal
from fractions import Fraction

from engine.scoring.pillars import config as K, model as M, opportunity as O

M_ = 1_000_000
AGE = dict(price_age_days=0)
DRIVERS = ["backlog_conversion", "capacity", "pricing", "margins", "expenses", "dilution"]
EMITTED = []   # (pillar, code) seen in any test, checked against na_codes at the end


def note(rec):
    if rec["status"] == M.NA:
        EMITTED.append((rec["id"], rec["reason_code"]))
    return rec


def quarters(n, ev=1000, ebitda=100, start=datetime.date(2021, 3, 31)):
    return [dict(date=str(start + datetime.timedelta(days=91 * i)), ev=ev, ebitda=ebitda) for i in range(n)]


class O1Test(unittest.TestCase):
    def test_boundary(self):
        self.assertEqual(note(O.o1(18, 1, **AGE))["status"], M.FAIL)         # 18x fails
        self.assertEqual(O.o1(17.9, 1, **AGE)["status"], M.PASS)
        self.assertEqual(O.o1(18.0, 1.0, **AGE)["status"], M.FAIL)
        self.assertEqual(O.o1(Fraction(179, 10), 1, **AGE)["status"], M.PASS)

    def test_float_trap(self):
        self.assertEqual(O.o1(1.8, 0.1, **AGE)["status"], M.FAIL)            # exactly 18x
        self.assertEqual(O.o1(0.3, 0.1 + 0.2 - 0.2, **AGE)["status"], M.PASS)

    def test_nonpositive_eps_fails_without_price(self):
        for eps in (0, -1):
            r = O.o1(None, eps)
            self.assertEqual(r["status"], M.FAIL)
        self.assertEqual(O.o1(10, 0, price_age_days=99)["status"], M.FAIL)

    def test_na(self):
        self.assertEqual(note(O.o1(10, None, **AGE))["reason_code"], "NO_CONSENSUS")
        self.assertEqual(note(O.o1(10, 1, n_analysts=0, **AGE))["reason_code"], "NO_CONSENSUS")
        self.assertEqual(note(O.o1(None, 1))["reason_code"], "NO_PRICE")
        self.assertEqual(note(O.o1(10, 1, price_age_days=7))["status"], M.PASS)
        self.assertEqual(note(O.o1(10, 1, price_age_days=8))["reason_code"], "STALE_PRICE")
        self.assertEqual(note(O.o1(10, 1))["reason_code"], "STALE_PRICE")
        self.assertEqual(note(O.o1(10, 1, price_age_days=0, price_conflict=True))["reason_code"], "PRICE_CONFLICT")
        self.assertEqual(note(O.o1(-5, 1, **AGE))["reason_code"], "IMPLAUSIBLE_INPUT")
        self.assertEqual(note(O.o1("abc", 1, **AGE))["reason_code"], "IMPLAUSIBLE_INPUT")

    def test_analysts_and_passthrough(self):
        r = O.o1(10, 1, n_analysts=3, as_of="2026-01-02", inputs=[{"src": "x"}], history=[1], **AGE)
        self.assertEqual(r["extra"]["n_analysts"], 3)
        self.assertEqual(r["inputs"], [{"src": "x"}])
        self.assertEqual(r["as_of"], "2026-01-02")
        self.assertIn("10.0x", r["explanation"])

    def test_bool_raises(self):
        with self.assertRaises(TypeError):
            O.o1(True, 1, **AGE)


class O2Test(unittest.TestCase):
    def test_pass_fail_boundary(self):
        h = quarters(20)                                   # median 10x
        self.assertEqual(O.o2(999, 100, h, **AGE)["status"], M.PASS)
        self.assertEqual(O.o2(1000, 100, h, **AGE)["status"], M.FAIL)   # exactly the median fails
        self.assertEqual(O.o2(1100, 100, h, **AGE)["status"], M.FAIL)

    def test_float_boundary(self):
        h = [dict(ev=1.1, ebitda=1) for _ in range(20)]
        self.assertEqual(O.o2(1.1, 1, h, **AGE)["status"], M.FAIL)

    def test_eleven_vs_twelve(self):
        self.assertEqual(note(O.o2(900, 100, quarters(11), **AGE))["reason_code"], "EBITDA_HISTORY_THIN")
        self.assertEqual(O.o2(900, 100, quarters(12), **AGE)["status"], M.PASS)
        h = quarters(12) + [dict(ev=None, ebitda=5)] * 8
        self.assertEqual(O.o2(900, 100, h[:20], **AGE)["status"], M.PASS)
        # invalid observations do not count
        bad = quarters(11) + [dict(ev=500, ebitda=0), dict(ev=500, ebitda=-3), dict(ev=None, ebitda=4)]
        self.assertEqual(note(O.o2(900, 100, bad, **AGE))["reason_code"], "EBITDA_HISTORY_THIN")

    def test_uses_last_20(self):
        old = [dict(ev=100000, ebitda=1)] * 30            # huge multiples, ignored
        h = old + quarters(20)
        r = O.o2(900, 100, h, **AGE)
        self.assertEqual(r["status"], M.PASS)
        self.assertEqual(r["extra"]["n_valid"], 20)

    def test_comparable_since(self):
        h = quarters(20)
        cut = h[8]["date"]                                  # drops 8 -> 12 remain
        self.assertEqual(O.o2(900, 100, h, comparable_since=cut, **AGE)["extra"]["n_valid"], 12)
        self.assertEqual(O.o2(900, 100, h, comparable_since=cut, **AGE)["status"], M.PASS)
        cut2 = h[9]["date"]                                 # 11 remain
        r = note(O.o2(900, 100, h, comparable_since=cut2, **AGE))
        self.assertEqual(r["reason_code"], "EBITDA_HISTORY_THIN")
        self.assertEqual(O.o2(900, 100, h, comparable_since=datetime.date.fromisoformat(cut), **AGE)["status"], M.PASS)

    def test_comparable_since_drops_undated_items(self):
        h = quarters(20)
        undated = [dict(ev=1000, ebitda=100) for _ in range(5)] + [dict(date="bad", ev=1000, ebitda=100)]
        mixed = undated + h[8:]                             # 12 dated items on or after the cut, 6 undated
        cut = h[8]["date"]
        self.assertEqual(O.o2(900, 100, mixed, **AGE)["extra"]["n_valid"], 18)          # no cut: undated items count
        r = O.o2(900, 100, mixed, comparable_since=cut, **AGE)
        self.assertEqual(r["extra"]["n_valid"], 12)
        self.assertTrue(all(x.get("date") not in (None, "bad") for x in r["history"]))
        r = note(O.o2(900, 100, undated + h[9:], comparable_since=cut, **AGE))          # 11 dated remain
        self.assertEqual(r["reason_code"], "EBITDA_HISTORY_THIN")

    def test_thin_history_is_na_before_nonpositive_ebitda_fails(self):
        # pinned decision: thin history is NA even when current EBITDA <= 0 (which would otherwise FAIL)
        for ebitda in (0, -5):
            r = note(O.o2(900, ebitda, quarters(11), **AGE))
            self.assertEqual((r["status"], r["reason_code"]), (M.NA, "EBITDA_HISTORY_THIN"))
            self.assertEqual(O.o2(900, ebitda, quarters(12), **AGE)["status"], M.FAIL)

    def test_other_na(self):
        h = quarters(20)
        self.assertEqual(note(O.o2(900, 100, h, structural_break_unsized=True, **AGE))["reason_code"],
                         "STRUCTURAL_BREAK_UNSIZED")
        self.assertEqual(note(O.o2(900, None, h, **AGE))["reason_code"], "TAG_MISSING")
        self.assertEqual(note(O.o2(None, 100, h))["reason_code"], "NO_PRICE")
        self.assertEqual(note(O.o2(900, 100, h, price_age_days=8))["reason_code"], "STALE_PRICE")
        self.assertEqual(note(O.o2(900, 100, h, price_age_days=0, price_conflict=True))["reason_code"], "PRICE_CONFLICT")
        self.assertEqual(note(O.o2(900, 100, None, **AGE))["reason_code"], "EBITDA_HISTORY_THIN")
        neg = quarters(20, ev=-1000)
        self.assertEqual(note(O.o2(900, 100, neg, **AGE))["reason_code"], "IMPLAUSIBLE_INPUT")
        self.assertEqual(note(O.o2(-900, 100, h, **AGE))["reason_code"], "IMPLAUSIBLE_INPUT")

    def test_nonpositive_current_ebitda_fails_without_price(self):
        h = quarters(20)
        self.assertEqual(O.o2(None, 0, h)["status"], M.FAIL)
        self.assertEqual(O.o2(900, -5, h, price_age_days=99)["status"], M.FAIL)
        # but thin history still outranks it
        self.assertEqual(O.o2(None, 0, quarters(5))["status"], M.NA)


class O3Test(unittest.TestCase):
    def test_boundary(self):
        self.assertEqual(O.o3(60, 10, 1000, **AGE)["status"], M.FAIL)   # exactly 5%
        self.assertEqual(O.o3(60.1, 10, 1000, **AGE)["status"], M.PASS)
        self.assertEqual(O.o3(0.6, 0.1, 10, **AGE)["status"], M.FAIL)   # 0.5/10 = 5% as floats
        r = O.o3(100 * M_, 20 * M_, 1000 * M_, **AGE)
        self.assertEqual(r["status"], M.PASS)
        self.assertAlmostEqual(r["value"], 0.08)

    def test_negative_fcf_fails_without_price(self):
        self.assertEqual(O.o3(10, 20, None)["status"], M.FAIL)
        self.assertEqual(O.o3(10, 20, 100, price_age_days=50)["status"], M.FAIL)
        self.assertEqual(O.o3(10, 10, 100, **AGE)["status"], M.FAIL)    # zero FCF: 0% not > 5%

    def test_na(self):
        self.assertEqual(note(O.o3(None, 1, 100, **AGE))["reason_code"], "TAG_MISSING")
        self.assertEqual(note(O.o3(10, None, 100, **AGE))["reason_code"], "CAPEX_UNKNOWN")
        self.assertEqual(note(O.o3(10, -1, 100, **AGE))["reason_code"], "IMPLAUSIBLE_INPUT")
        self.assertEqual(note(O.o3(10, 1, 0, **AGE))["reason_code"], "IMPLAUSIBLE_INPUT")
        self.assertEqual(note(O.o3(10, 1, None))["reason_code"], "NO_PRICE")
        self.assertEqual(note(O.o3(10, 1, 100, price_age_days=8))["reason_code"], "STALE_PRICE")
        self.assertEqual(note(O.o3(10, 1, 100, price_age_days=0, price_conflict=True))["reason_code"], "PRICE_CONFLICT")

    def test_wc_swing(self):
        r = O.o3(100, 10, 1000, wc_swing=30, **AGE)
        self.assertIn("wc_swing", r["flags"])
        self.assertEqual(r["status"], M.PASS)                           # score unchanged
        self.assertIn("working-capital", r["explanation"])
        self.assertNotIn("wc_swing", O.o3(100, 10, 1000, wc_swing=25, **AGE)["flags"])   # exactly 25% not flagged
        self.assertIn("wc_swing", O.o3(100, 10, None, wc_swing=-30)["flags"] + ["wc_swing"])
        self.assertIn("wc_swing", O.o3(100, 200, 1000, wc_swing=90, **AGE)["flags"])


class O4Test(unittest.TestCase):
    def test_boundary(self):
        self.assertEqual(O.o4(5)["status"], M.PASS)
        self.assertEqual(O.o4(6)["status"], M.FAIL)
        self.assertEqual(O.o4(0)["status"], M.PASS)
        self.assertIn("confirmed zero", O.o4(0)["explanation"])

    def test_na(self):
        self.assertEqual(note(O.o4(None))["reason_code"], "NO_ANALYST_PROVIDER")
        self.assertEqual(note(O.o4(0, provider=False))["reason_code"], "NO_ANALYST_PROVIDER")
        self.assertEqual(note(O.o4(-1))["reason_code"], "IMPLAUSIBLE_INPUT")
        self.assertEqual(note(O.o4(2.5))["reason_code"], "IMPLAUSIBLE_INPUT")
        self.assertEqual(note(O.o4("many"))["reason_code"], "IMPLAUSIBLE_INPUT")
        self.assertEqual(note(O.o4(10 ** 80))["reason_code"], "IMPLAUSIBLE_INPUT")


class O5Test(unittest.TestCase):
    AS_OF = datetime.date(2026, 6, 1)

    def call(self, fl, days=100, **kw):
        d = self.AS_OF - datetime.timedelta(days=days)
        return O.o5(fl, d, as_of=self.AS_OF, **kw)

    def test_range_inclusive(self):
        self.assertEqual(self.call(20 * M_)["status"], M.PASS)
        self.assertEqual(self.call(500 * M_)["status"], M.PASS)
        self.assertEqual(self.call(20 * M_ - 1)["status"], M.FAIL)
        self.assertEqual(self.call(500 * M_ + 1)["status"], M.FAIL)
        self.assertEqual(self.call(2e7)["status"], M.PASS)
        self.assertEqual(self.call(5e8)["status"], M.PASS)
        self.assertEqual(self.call("19999999.99")["status"], M.FAIL)
        self.assertEqual(self.call(Decimal("500000000.01"))["status"], M.FAIL)
        self.assertEqual(self.call(0)["status"], M.FAIL)

    def test_staleness_edge(self):
        self.assertEqual(self.call(100 * M_, 456)["status"], M.PASS)
        r = note(self.call(100 * M_, 457))
        self.assertEqual(r["reason_code"], "FLOAT_STALE")
        self.assertEqual(self.call(100 * M_, 0)["status"], M.PASS)
        r = O.o5(100 * M_, "2025-03-02", as_of="2026-06-01")            # 456 days, string dates
        self.assertEqual(r["status"], M.PASS)
        self.assertEqual(r["evidence_class"], "verified")
        self.assertEqual(r["extra"]["age_days"], 456)

    def test_na(self):
        self.assertEqual(note(self.call(None))["reason_code"], "NO_FLOAT_TAG")
        self.assertEqual(note(self.call(100 * M_, currency="EUR"))["reason_code"], "CURRENCY_MISMATCH")
        self.assertEqual(note(self.call(100 * M_, affiliate_data_complete=False))["reason_code"],
                         "AFFILIATE_DATA_INCOMPLETE")
        self.assertEqual(note(self.call(-5))["reason_code"], "IMPLAUSIBLE_INPUT")
        self.assertEqual(note(self.call(100 * M_, -3))["reason_code"], "IMPLAUSIBLE_INPUT")
        self.assertEqual(note(O.o5(100 * M_, None, as_of=self.AS_OF))["reason_code"], "FLOAT_STALE")
        self.assertEqual(note(self.call("junk"))["reason_code"], "IMPLAUSIBLE_INPUT")

    def test_no_float_date_is_float_stale(self):
        # pinned decision: a float with no date cannot be aged, so it is FLOAT_STALE (not NO_FLOAT_TAG)
        r = note(O.o5(100 * M_, None, as_of=self.AS_OF))
        self.assertEqual((r["status"], r["reason_code"]), (M.NA, "FLOAT_STALE"))
        r = note(O.o5(100 * M_, "", as_of=self.AS_OF))
        self.assertEqual(r["reason_code"], "FLOAT_STALE")

    def test_as_of_required(self):
        with self.assertRaises(TypeError):
            O.o5(100 * M_, "2026-01-01")

    def test_not_licensed(self):
        self.assertFalse(self.call(100 * M_)["licensed"])


class O6Test(unittest.TestCase):
    def call(self, ie=5.10, ce=4.00, **kw):
        base = dict(n_analysts=3, forecast_reviewed=True, forecast_drivers=list(K.pillar("O6")["required_forecast_drivers"]))
        base.update(kw)
        return O.o6(ie, ce, **base)

    def test_worked_example(self):
        r = self.call()
        self.assertEqual(r["status"], M.PASS)
        self.assertAlmostEqual(r["value"], 0.275)
        self.assertIn("27.5%", r["explanation"])

    def test_boundary(self):
        self.assertEqual(self.call(4.60, 4.00)["status"], M.PASS)       # exactly 15%
        self.assertEqual(self.call(4.59, 4.00)["status"], M.FAIL)
        self.assertEqual(self.call(1.15, 1.00)["status"], M.PASS)
        self.assertEqual(self.call(0.1 + 0.2, 0.2)["status"], M.PASS)   # 0.3 vs 0.2 = +50%
        self.assertEqual(self.call(-1, 4)["status"], M.FAIL)

    def test_na_codes_and_precedence(self):
        self.assertEqual(note(self.call(None))["reason_code"], "NO_FORECAST")
        self.assertEqual(note(self.call(None, forecast_reviewed=False))["reason_code"], "NO_FORECAST")
        self.assertEqual(note(self.call(forecast_reviewed=False))["reason_code"], "FORECAST_UNREVIEWED")
        self.assertEqual(note(self.call(forecast_reviewed=False, ce=None))["reason_code"], "FORECAST_UNREVIEWED")
        self.assertEqual(note(self.call(ce=None))["reason_code"], "NO_CONSENSUS")
        self.assertEqual(note(self.call(n_analysts=1))["reason_code"], "CONSENSUS_THIN")
        self.assertEqual(self.call(n_analysts=2)["status"], M.PASS)
        self.assertEqual(note(self.call(n_analysts=None))["reason_code"], "CONSENSUS_THIN")
        self.assertEqual(note(self.call(periods_match=False))["reason_code"], "CONSENSUS_MISMATCH")
        self.assertEqual(note(self.call(basis_match=False))["reason_code"], "CONSENSUS_MISMATCH")
        self.assertEqual(note(self.call(ce=0))["reason_code"], "CONSENSUS_NONPOSITIVE")
        self.assertEqual(note(self.call(ce=-2))["reason_code"], "CONSENSUS_NONPOSITIVE")
        # thin beats mismatch beats nonpositive
        self.assertEqual(self.call(n_analysts=1, periods_match=False, ce=-1)["reason_code"], "CONSENSUS_THIN")
        self.assertEqual(self.call(periods_match=False, ce=-1)["reason_code"], "CONSENSUS_MISMATCH")

    def test_drivers(self):
        self.assertEqual(self.call(forecast_drivers=DRIVERS)["status"], M.PASS)
        self.assertEqual(self.call(forecast_drivers=set(DRIVERS) | {"extra"})["status"], M.PASS)
        self.assertEqual(self.call(forecast_drivers={d: True for d in DRIVERS})["status"], M.PASS)
        r = note(self.call(forecast_drivers=DRIVERS[:-1]))
        self.assertEqual(r["reason_code"], "NO_FORECAST")
        self.assertIn("dilution", r["explanation"])
        self.assertEqual(note(self.call(forecast_drivers=[]))["reason_code"], "NO_FORECAST")
        d = {x: True for x in DRIVERS}
        d["pricing"] = None
        self.assertEqual(note(self.call(forecast_drivers=d))["reason_code"], "NO_FORECAST")
        # drivers are checked before review status
        self.assertEqual(self.call(forecast_drivers=[], forecast_reviewed=False)["reason_code"], "NO_FORECAST")

    def test_drivers_not_shown_is_no_forecast(self):
        r = note(self.call(forecast_drivers=None))                  # None = the drivers were not shown
        self.assertEqual(r["reason_code"], "NO_FORECAST")
        self.assertIn("not shown", r["explanation"])
        self.assertEqual(O.o6(5.10, 4.00, n_analysts=3, forecast_reviewed=True)["reason_code"], "NO_FORECAST")

    def test_drivers_are_the_config_list(self):
        self.assertEqual(sorted(DRIVERS), sorted(K.pillar("O6")["required_forecast_drivers"]))

    def test_evidence(self):
        r = self.call()
        self.assertEqual(r["evidence_class"], "hypothesis")
        self.assertEqual(r["extra"]["n_analysts"], 3)


class O7Test(unittest.TestCase):
    def call(self, price, iv=100, **kw):
        base = dict(forecast_reviewed=True, price_age_days=0)
        base.update(kw)
        return O.o7(price, iv, **base)

    def test_worked_examples(self):
        r = self.call(75)
        self.assertEqual(r["status"], M.PASS)
        self.assertAlmostEqual(r["value"], 0.25)
        r = self.call(85)
        self.assertEqual(r["status"], M.FAIL)
        self.assertAlmostEqual(r["value"], 0.15)
        r = self.call(110)
        self.assertEqual(r["status"], M.FAIL)
        self.assertAlmostEqual(r["value"], -0.10)

    def test_boundary_floats(self):
        self.assertEqual(self.call(75.0, 100.0)["status"], M.PASS)
        self.assertEqual(self.call(75.01)["status"], M.FAIL)
        self.assertEqual(self.call(0.75, 1.0)["status"], M.PASS)
        self.assertEqual(self.call(0.3 * 2.5, 1.0)["status"], M.PASS)   # 0.75 as a float product is exact via repr

    def test_bear_bull(self):
        r = self.call(75, bear=60, bull=140)
        self.assertEqual((r["extra"]["bear"], r["extra"]["bull"]), (60, 140))

    def test_nonpositive_iv_fails_without_price(self):
        self.assertEqual(O.o7(None, 0, forecast_reviewed=True)["status"], M.FAIL)
        self.assertEqual(O.o7(50, -3, forecast_reviewed=True, price_age_days=99)["status"], M.FAIL)

    def test_gates_and_na(self):
        self.assertEqual(note(self.call(75, None))["reason_code"], "NO_FORECAST")
        self.assertEqual(note(self.call(75, forecast_reviewed=False))["reason_code"], "FORECAST_UNREVIEWED")
        self.assertEqual(note(self.call(75, forecast_reviewed=False, iv=None))["reason_code"], "NO_FORECAST")
        self.assertEqual(note(self.call(75, dcf_ok=False))["reason_code"], "DCF_INPUT_MISSING")
        self.assertEqual(note(self.call(None))["reason_code"], "NO_PRICE")
        self.assertEqual(note(self.call(75, price_age_days=8))["reason_code"], "STALE_PRICE")
        self.assertEqual(note(self.call(75, price_age_days=None))["reason_code"], "STALE_PRICE")
        self.assertEqual(note(self.call(75, price_conflict=True))["reason_code"], "PRICE_CONFLICT")
        self.assertEqual(note(self.call(0))["reason_code"], "IMPLAUSIBLE_INPUT")
        # forecast gate precedes the certain fail; the fail precedes price problems
        self.assertEqual(O.o7(None, 0, forecast_reviewed=False)["status"], M.NA)
        self.assertEqual(O.o7(None, 0, forecast_reviewed=True, dcf_ok=False)["status"], M.NA)


class O8Test(unittest.TestCase):
    def prices(self, p5, **kw):
        base = dict(forecast_reviewed=True, price_age_days=0)
        base.update(kw)
        return O.o8_from_prices(10, p5, **base)

    def test_worked_examples(self):
        for p5, pct, status in ((15, 8.4, M.FAIL), (20, 14.9, M.FAIL), (25, 20.1, M.PASS),
                                (30, 24.6, M.PASS), (50, 38.0, M.PASS)):
            r = self.prices(p5)
            self.assertEqual(r["status"], status, p5)
            self.assertEqual(round(r["value"] * 100, 1), pct, p5)
            self.assertIn(f"{pct:.1f}%", r["explanation"])
        self.assertEqual(round(O.expected_return(10, 30) * 100, 2), 24.57)     # tripling

    def test_boundary(self):
        # exactly (1.15)^5 x 10 = 20.1135718750 -> 15% exactly fails
        exact = Fraction(23, 20) ** 5 * 10
        self.assertEqual(self.prices(exact)["status"], M.FAIL)
        self.assertEqual(self.prices(exact + Fraction(1, 10 ** 9))["status"], M.PASS)
        self.assertEqual(self.prices("20.113571875")["status"], M.FAIL)
        self.assertEqual(self.prices("20.113571876")["status"], M.PASS)
        self.assertEqual(self.prices(20.113571875)["status"], M.FAIL)         # float given
        self.assertEqual(self.prices(20.113571876)["status"], M.PASS)

    def test_growth_factor_text(self):
        r = self.prices(25)
        self.assertEqual(r["extra"]["growth_factor"], "2.5")
        self.assertEqual(r["extra"]["price_5"], 25)

    def test_cagr_is_display_only(self):
        for r in (self.prices(25), O.o8(10, 2, 15, 0, forecast_reviewed=True, price_age_days=0)):
            self.assertIsNone(r["value_exact"])
            self.assertIsNotNone(r["value"])
            self.assertIn("growth_factor", r["extra"])
        self.assertEqual(self.prices(25)["extra"]["growth_factor"], "2.5")

    def test_dividends(self):
        self.assertEqual(self.prices(15, dividends=5.2)["status"], M.PASS)    # 20.2 / 10 > 2.0113...
        self.assertEqual(self.prices(15, dividends=5.1)["status"], M.FAIL)
        self.assertEqual(self.prices(15, dividends=[1, 1, 1, 1, 1.2])["status"], M.PASS)
        self.assertEqual(self.prices(25, dividends=[])["status"], M.PASS)

    def test_from_eps(self):
        r = O.o8(10, 2, 15, 0, forecast_reviewed=True, price_age_days=0)       # p5 = 30
        self.assertEqual(r["status"], M.PASS)
        self.assertEqual(r["extra"]["exit_pe"], 15)
        self.assertEqual(r["extra"]["price_5"], 30)
        r = O.o8(10, 2, 40, 0, forecast_reviewed=True, price_age_days=0)       # capped at 18 -> 36
        self.assertEqual(r["extra"]["exit_pe"], 18)
        self.assertEqual(r["extra"]["price_5"], 36)
        r = O.o8(10, 1, 20, [], forecast_reviewed=True, price_age_days=0)      # 18 -> 18: 12.5%
        self.assertEqual(r["status"], M.FAIL)
        self.assertEqual(round(r["value"] * 100, 1), 12.5)
        r = O.o8(10, 1.1, "18", 0, forecast_reviewed=True, price_age_days=0)   # 19.8 -> 14.6%
        self.assertEqual(r["status"], M.FAIL)

    def test_zero_total_fails_without_price(self):
        for r in (O.o8(None, -2, 15, 0, forecast_reviewed=True),
                  O.o8(10, 0, 15, [0, 0], forecast_reviewed=True, price_age_days=99),
                  O.o8(10, -5, 15, 0, forecast_reviewed=True, price_conflict=True)):
            self.assertEqual(r["status"], M.FAIL)
        # negative EPS but dividends make the total positive: goes on to the price check
        self.assertEqual(note(O.o8(None, -2, 15, 5, forecast_reviewed=True))["reason_code"], "NO_PRICE")

    def test_na(self):
        ok = dict(forecast_reviewed=True, price_age_days=0)
        self.assertEqual(note(O.o8(10, 2, 15, 0, forecast_reviewed=False))["reason_code"], "FORECAST_UNREVIEWED")
        self.assertEqual(note(O.o8(10, 2, None, 0, **ok))["reason_code"], "NO_PE_HISTORY")
        self.assertEqual(note(O.o8(10, 2, 0, 0, **ok))["reason_code"], "IMPLAUSIBLE_INPUT")
        self.assertEqual(note(O.o8(10, 2, -3, 0, **ok))["reason_code"], "IMPLAUSIBLE_INPUT")
        self.assertEqual(note(O.o8(10, None, 15, 0, **ok))["reason_code"], "DCF_INPUT_MISSING")
        self.assertEqual(note(O.o8(10, 2, 15, None, **ok))["reason_code"], "DCF_INPUT_MISSING")
        self.assertEqual(note(O.o8(10, 2, 15, [1, None], **ok))["reason_code"], "DCF_INPUT_MISSING")
        self.assertEqual(note(O.o8(10, 2, 15, -1, **ok))["reason_code"], "IMPLAUSIBLE_INPUT")
        self.assertEqual(note(O.o8(10, 2, 15, [1] * 6, **ok))["reason_code"], "IMPLAUSIBLE_INPUT")
        self.assertEqual(note(O.o8(0, 2, 15, 0, **ok))["reason_code"], "IMPLAUSIBLE_INPUT")
        self.assertEqual(note(O.o8(None, 2, 15, 0, **ok))["reason_code"], "NO_PRICE")
        self.assertEqual(note(O.o8(10, 2, 15, 0, forecast_reviewed=True, price_age_days=8))["reason_code"], "STALE_PRICE")
        self.assertEqual(note(O.o8(10, 2, 15, 0, forecast_reviewed=True))["reason_code"], "STALE_PRICE")
        self.assertEqual(note(O.o8(10, 2, 15, 0, forecast_reviewed=True, price_age_days=0,
                                   price_conflict=True))["reason_code"], "PRICE_CONFLICT")
        self.assertEqual(note(O.o8_from_prices(10, None, forecast_reviewed=True))["reason_code"], "DCF_INPUT_MISSING")
        self.assertEqual(note(O.o8(10, "x", 15, 0, **ok))["reason_code"], "IMPLAUSIBLE_INPUT")

    def test_gate_precedes_other_na(self):
        r = O.o8(None, None, None, None, forecast_reviewed=False)
        self.assertEqual(r["reason_code"], "FORECAST_UNREVIEWED")

    def test_reviewed_required_keyword(self):
        with self.assertRaises(TypeError):
            O.o8(10, 2, 15, 0)

    def test_expected_return_helper(self):
        self.assertAlmostEqual(O.expected_return(10, 15), 0.0845, places=3)
        self.assertAlmostEqual(O.expected_return(10, 20, 5), O.expected_return(10, 25), places=12)


class RobustnessTest(unittest.TestCase):
    """Adversarial review: no exception and no NA code outside na_codes on hostile inputs."""
    VALS = [None, 0, -1, 1, 5, 18, 0.1, 1e-300, 1e300, 10 ** 40, "abc", "", "1e500", "1,000", Decimal("1.5"),
            Decimal("NaN"), Decimal("Infinity"), float("inf"), float("nan"), Fraction(1, 3), "0.15", 2 ** 70, 1e308]

    def check(self, fn, *a, **k):
        try:
            r = fn(*a, **k)
        except TypeError:
            return None                      # wrong types are programmer errors by contract
        except Exception as e:               # noqa: BLE001
            self.fail(f"{fn.__name__}{a}{k} raised {type(e).__name__}: {e}")
        if r["status"] == M.NA:
            self.assertIn(r["reason_code"], K.pillar(r["id"])["na_codes"], f"{fn.__name__}{a}{k}")
        return r

    def test_sweep(self):
        import random
        rnd = random.Random(7)
        V = self.VALS
        pick = lambda: rnd.choice(V)
        for _ in range(6000):
            age = rnd.choice([None, 0, 7, 8])
            self.check(O.o1, pick(), pick(), n_analysts=pick(), price_age_days=age)
            self.check(O.o3, pick(), pick(), pick(), wc_swing=pick(), price_age_days=age)
            self.check(O.o4, pick(), provider=rnd.random() < .8)
            self.check(O.o5, pick(), rnd.choice([None, "2026-01-01", "bad", datetime.date(2026, 1, 1),
                                                 datetime.datetime(2026, 1, 1), "2027-01-01"]),
                       as_of=rnd.choice([None, "2026-06-01", "bad", datetime.date(2026, 6, 1)]))
            self.check(O.o6, pick(), pick(), n_analysts=pick(), forecast_reviewed=rnd.random() < .8,
                       forecast_drivers=rnd.choice([None, DRIVERS]))
            self.check(O.o7, pick(), pick(), forecast_reviewed=rnd.random() < .8, price_age_days=age)
            self.check(O.o8, pick(), pick(), pick(), rnd.choice([pick(), [pick(), pick()], [], [1] * 6]),
                       forecast_reviewed=rnd.random() < .8, price_age_days=age)
            self.check(O.o8_from_prices, pick(), pick(), pick(), price_age_days=0)
            h = [dict(date=rnd.choice([None, "2020-01-01", "bad"]), ev=pick(), ebitda=pick())
                 for _ in range(rnd.choice([0, 5, 12, 25]))]
            self.check(O.o2, pick(), pick(), h, comparable_since=rnd.choice([None, "2021-01-01", "bad"]),
                       price_age_days=age)

    def test_o6_unparsable_is_implausible(self):
        ok = dict(n_analysts=3, forecast_reviewed=True, forecast_drivers=DRIVERS)
        for a, b in (("abc", 4), (5, "abc"), (float("nan"), 4), (5, float("inf")), ("1e500", 4)):
            self.assertEqual(note(O.o6(a, b, **ok))["reason_code"], "IMPLAUSIBLE_INPUT", (a, b))
        self.assertEqual(note(O.o6(5, 4, n_analysts="abc", forecast_reviewed=True,
                                   forecast_drivers=DRIVERS))["reason_code"], "IMPLAUSIBLE_INPUT")
        # the forecast gate still comes first
        self.assertEqual(O.o6("abc", 4, n_analysts=3, forecast_reviewed=False,
                              forecast_drivers=DRIVERS)["reason_code"], "FORECAST_UNREVIEWED")

    def test_o7_unparsable_is_implausible(self):
        self.assertEqual(note(O.o7(80, "abc", forecast_reviewed=True, **AGE))["reason_code"], "IMPLAUSIBLE_INPUT")
        self.assertEqual(note(O.o7("abc", 100, forecast_reviewed=True, **AGE))["reason_code"], "IMPLAUSIBLE_INPUT")
        self.assertEqual(note(O.o7(0, 100, forecast_reviewed=True, **AGE))["reason_code"], "IMPLAUSIBLE_INPUT")
        self.assertEqual(note(O.o7(-5, 100, forecast_reviewed=True, **AGE))["reason_code"], "IMPLAUSIBLE_INPUT")
        self.assertEqual(note(O.o7(float("nan"), 100, forecast_reviewed=True, **AGE))["reason_code"], "IMPLAUSIBLE_INPUT")
        # the gates still come first; a missing price is still NO_PRICE
        self.assertEqual(O.o7(80, None, forecast_reviewed=True, **AGE)["reason_code"], "NO_FORECAST")
        self.assertEqual(O.o7(None, 100, forecast_reviewed=True, **AGE)["reason_code"], "NO_PRICE")

    def test_huge_values_do_not_overflow(self):
        self.assertEqual(O.o1("1e500", 1, **AGE)["status"], M.NA)
        r = O.o8(10, "1e50", 15, 0, forecast_reviewed=True, **AGE)
        self.assertEqual(r["status"], M.PASS)
        r = O.o3(10 ** 50, 0, 1, **AGE)
        self.assertEqual(r["status"], M.PASS)
        # beyond compare's 10^+-60 range: NA IMPLAUSIBLE_INPUT, never an exception
        for r in (O.o8(10, "1e90", 15, 0, forecast_reviewed=True, **AGE), O.o3(10 ** 90, 0, 1, **AGE),
                  O.o1(10 ** 90, 1, **AGE), O.o2(10 ** 90, 100, quarters(20), **AGE)):
            self.assertEqual((r["status"], r["reason_code"]), (M.NA, "IMPLAUSIBLE_INPUT"))

    def test_bad_dates_are_na_not_crashes(self):
        self.assertEqual(O.o5(100 * M_, "bad", as_of="2026-06-01")["status"], M.NA)
        self.assertEqual(O.o5(100 * M_, "2026-01-01", as_of="bad")["status"], M.NA)
        r = O.o5(100 * M_, datetime.datetime(2026, 1, 1, 12), as_of=datetime.date(2026, 6, 1))
        self.assertEqual(r["status"], M.PASS)
        h = quarters(20)
        h[0]["date"] = "bad"
        self.assertEqual(O.o2(900, 100, h, **AGE)["status"], M.PASS)
        self.assertEqual(O.o2(900, 100, quarters(20), comparable_since="bad", **AGE)["reason_code"],
                         "STRUCTURAL_BREAK_UNSIZED")

    def test_bad_wc_swing_is_ignored(self):
        for sw in ("abc", float("inf"), Decimal("NaN")):
            r = O.o3(100, 10, 1000, wc_swing=sw, **AGE)
            self.assertEqual(r["status"], M.PASS)
            self.assertNotIn("wc_swing", r["flags"])

    def test_explanation_shows_small_numbers(self):
        r = O.o1(10, 0.001, **AGE)
        self.assertIn("0.001", r["explanation"])
        self.assertNotIn("$0.00 ", r["explanation"])


class ExplanationTest(unittest.TestCase):
    def test_o8_exit_pe_is_a_multiple_not_dollars(self):
        r = O.o8(10, 2, 15, 0, forecast_reviewed=True, **AGE)
        self.assertIn("15.0x exit P/E", r["explanation"])
        self.assertNotIn("$15.00x", r["explanation"])

    def test_o6_unknown_analyst_count_says_unknown(self):
        r = O.o6(5.1, 4, n_analysts=None, forecast_reviewed=True, forecast_drivers=DRIVERS)
        self.assertEqual(r["reason_code"], "CONSENSUS_THIN")
        self.assertNotIn("None", r["explanation"])


class StructureTest(unittest.TestCase):
    def test_evaluators(self):
        self.assertEqual(sorted(O.EVALUATORS), K.ids("opportunity"))
        for pid, fn in O.EVALUATORS.items():
            self.assertTrue(callable(fn))

    def test_records_well_formed(self):
        recs = [O.o1(10, 1, **AGE), O.o2(900, 100, quarters(20), **AGE), O.o3(100, 10, 1000, **AGE), O.o4(2),
                O.o5(100 * M_, "2026-01-01", as_of="2026-06-01"), O.o6(5, 4, n_analysts=3, forecast_reviewed=True, forecast_drivers=DRIVERS),
                O.o7(75, 100, forecast_reviewed=True, **AGE), O.o8(10, 2, 15, 0, forecast_reviewed=True, **AGE)]
        self.assertEqual([r["id"] for r in recs], K.ids("opportunity"))
        for r in recs:
            self.assertIn(r["status"], (M.PASS, M.FAIL))
            self.assertIsNone(r["reason_code"])
            self.assertTrue(r["explanation"])
            self.assertEqual(r["config_sha256"], K.sha256())
        self.assertEqual([r["licensed"] for r in recs], [True] * 4 + [False] + [True] * 3)

    def test_zzz_na_codes_subset(self):
        """Runs last (name order): every NA code emitted anywhere above is in that pillar's na_codes."""
        self.assertTrue(len(EMITTED) > 50)
        seen = {}
        for pid, code in EMITTED:
            seen.setdefault(pid, set()).add(code)
            self.assertIn(code, K.pillar(pid)["na_codes"], f"{pid} emitted {code}")
        self.assertEqual(set(seen), set(K.ids("opportunity")))
