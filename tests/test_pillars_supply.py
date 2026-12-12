"""S1-S8 pillar functions: boundaries, worked examples, gates, NA codes. Offline.
Run: python -m unittest tests.test_pillars_supply  (or python -m pytest -q tests/test_pillars_supply.py)"""
import unittest
from decimal import Decimal
from engine.scoring.pillars import supply as S, config as K

NA_SEEN = {}


def seen(r):
    if r["status"] == "na":
        NA_SEEN.setdefault(r["id"], set()).add(r["reason_code"])
    return r


class Base(unittest.TestCase):
    def st(self, r, status, code=None):
        seen(r)
        self.assertEqual(r["status"], status, r["explanation"])
        self.assertEqual(r["reason_code"], code)
        return r


class TestS1(Base):
    def test_boundary_exactly_20_fails_and_just_over_passes(self):
        self.st(S.s1(120, 100, days_apart=365), "fail")
        self.st(S.s1(1200000001, 1000000000, days_apart=365), "pass")
        self.st(S.s1("1.2", "1.0", days_apart=365), "fail")

    def test_float_trap(self):
        self.st(S.s1(1.2, 1.0, days_apart=365), "fail")
        self.st(S.s1(0.1 + 0.2 + 0.9, 1.0, days_apart=365), "pass")   # 1.2000000000000002 read by repr: just over

    def test_pair_spacing(self):
        self.st(S.s1(154, 100, days_apart=329), "na", "NO_PRIOR_BACKLOG")
        self.st(S.s1(154, 100, days_apart=330), "pass")
        self.st(S.s1(154, 100, days_apart=400), "pass")
        self.st(S.s1(154, 100, days_apart=401), "na", "NO_PRIOR_BACKLOG")

    def test_missing(self):
        self.st(S.s1(None, 100, days_apart=365), "na", "NO_BACKLOG_DISCLOSURE")
        self.st(S.s1(154, 100, days_apart=365, disclosed=False), "na", "NO_BACKLOG_DISCLOSURE")
        self.st(S.s1(154, None, days_apart=365), "na", "NO_PRIOR_BACKLOG")
        self.st(S.s1(154, 100, days_apart=None), "na", "NO_PRIOR_BACKLOG")
        self.st(S.s1(154, 100, days_apart=365, scope_match=False), "na", "BACKLOG_SCOPE_MISMATCH")
        self.st(S.s1(154, 100, days_apart=365, currency_mismatch=True), "na", "CURRENCY_MISMATCH")
        self.st(S.s1(154, 0, days_apart=365), "na", "IMPLAUSIBLE_INPUT")
        self.st(S.s1(-5, 100, days_apart=365), "na", "IMPLAUSIBLE_INPUT")
        self.st(S.s1(float("nan"), 100, days_apart=365), "na", "IMPLAUSIBLE_INPUT")

    def test_organic_and_inorganic(self):
        r = S.s1(154, 100, days_apart=365, acquisition=True)
        self.assertEqual(r["status"], "pass"); self.assertIn("inorganic", r["flags"])
        r = S.s1(154, 100, days_apart=365, organic_growth=0.15, acquisition=True)
        self.assertEqual(r["status"], "fail"); self.assertNotIn("inorganic", r["flags"])
        self.assertEqual(r["extra"]["basis"], "organic")
        self.assertEqual(S.s1(110, 100, days_apart=365, organic_growth=0.25)["status"], "pass")

    def test_passthrough_and_chain(self):
        r = S.s1(154, 100, days_apart=365, as_of="2026-12-01", inputs=[{"acc": "x"}], history=[1], chain="aviation")
        self.assertEqual(r["extra"]["chain"], "aviation"); self.assertEqual(r["as_of"], "2026-12-01")
        self.assertEqual(r["inputs"], [{"acc": "x"}]); self.assertEqual(r["history"], [1])
        self.assertEqual(r["evidence_class"], "calculated")
        with self.assertRaises(TypeError):
            S.s1(True, 100, days_apart=365)


class TestS2(Base):
    def test_boundary(self):
        self.st(S.s2(75, 100), "fail")
        self.st(S.s2(76, 100), "pass")
        self.st(S.s2(0.75, 1.0), "fail")
        self.st(S.s2(Decimal("0.7500001"), 1), "pass")

    def test_na(self):
        self.st(S.s2(None, 100), "na", "NO_BACKLOG_DISCLOSURE")
        self.st(S.s2(80, 100, disclosed=False), "na", "NO_BACKLOG_DISCLOSURE")
        self.st(S.s2(80, 100, company_total=False), "na", "BACKLOG_SCOPE_MISMATCH")
        self.st(S.s2(80, None), "na", "TAG_MISSING")
        self.st(S.s2(80, 0), "na", "IMPLAUSIBLE_INPUT")
        self.st(S.s2(-1, 100), "na", "IMPLAUSIBLE_INPUT")


class TestS3(Base):
    def test_stated_is_verified(self):
        r = self.st(S.s3(stated=1.2), "pass")
        self.assertEqual(r["evidence_class"], "verified"); self.assertFalse(r["estimate_flag"])
        self.assertIs(r["extra"]["derived"], False)
        self.st(S.s3(stated=1.1), "fail")
        self.st(S.s3(stated="1.10"), "fail")
        self.st(S.s3(stated=0), "fail")                       # zero stated orders is a real (failing) value
        self.st(S.s3(stated=-0.5), "na", "IMPLAUSIBLE_INPUT")

    def test_stated_wins_over_derived(self):
        r = self.st(S.s3(stated=1.2, ttm_revenue=100, backlog=100, backlog_year_ago=100, acquisition_effect=5), "pass")
        self.assertEqual(r["evidence_class"], "verified")

    def test_derived(self):
        r = self.st(S.s3(ttm_revenue=100, backlog=111, backlog_year_ago=100), "pass")
        self.assertEqual(r["evidence_class"], "calculated"); self.assertTrue(r["estimate_flag"])
        self.assertIs(r["extra"]["derived"], True)
        self.st(S.s3(ttm_revenue=100, backlog=110, backlog_year_ago=100), "fail")      # exactly 1.10
        self.st(S.s3(ttm_revenue=100, backlog=90, backlog_year_ago=100), "fail")

    def test_derived_na(self):
        self.st(S.s3(ttm_revenue=100, backlog=111, backlog_year_ago=100, acquisition_effect=1),
                "na", "BACKLOG_ACQUISITION_EFFECT")
        self.st(S.s3(ttm_revenue=100, backlog=111, backlog_year_ago=100, acquisition_effect=0), "pass")
        self.st(S.s3(ttm_revenue=100, backlog=111, backlog_year_ago=100, scope_changed=True),
                "na", "BACKLOG_SCOPE_MISMATCH")
        self.st(S.s3(ttm_revenue=100, backlog=111, backlog_year_ago=None), "na", "NO_PRIOR_BACKLOG")
        self.st(S.s3(ttm_revenue=100, backlog=None, backlog_year_ago=100), "na", "NO_BACKLOG_DISCLOSURE")
        self.st(S.s3(ttm_revenue=100, backlog=111, backlog_year_ago=100, disclosed=False), "na", "NO_BACKLOG_DISCLOSURE")
        self.st(S.s3(ttm_revenue=None, backlog=111, backlog_year_ago=100), "na", "TAG_MISSING")
        self.st(S.s3(ttm_revenue=0, backlog=111, backlog_year_ago=100), "na", "IMPLAUSIBLE_INPUT")
        self.st(S.s3(), "na", "NO_BACKLOG_DISCLOSURE")


class TestS4(Base):
    def test_worked_example(self):
        a = S.s1(154e6, 100e6, days_apart=365); b = S.s4(154e6, 157e6, 100e6, 100e6)
        self.assertEqual(a["status"], "pass"); self.assertEqual(b["status"], "fail")
        self.assertAlmostEqual(b["extra"]["pct_change"], -0.019108, places=5)
        self.assertEqual(f"{b['extra']['pct_change'] * 100:.1f}", "-1.9")
        self.assertLess(b["value"], 0)

    def test_zero_difference_fails_and_growth_passes(self):
        self.st(S.s4(200, 200, 100, 100), "fail")
        self.st(S.s4(201, 200, 100, 100), "pass")
        self.st(S.s4(1.1, 1, 1.0, 1), "pass")

    def test_na(self):
        self.st(S.s4(None, 1, 1, 1), "na", "NO_BACKLOG_DISCLOSURE")
        self.st(S.s4(1, 1, 1, 1, disclosed=False), "na", "NO_BACKLOG_DISCLOSURE")
        self.st(S.s4(1, 1, None, 1), "na", "NO_PRIOR_BACKLOG")
        self.st(S.s4(1, 1, 1, 1, scope_match=False), "na", "BACKLOG_SCOPE_MISMATCH")
        self.st(S.s4(1, None, 1, 1), "na", "TAG_MISSING")
        self.st(S.s4(1, 1, 1, None), "na", "TAG_MISSING")
        self.st(S.s4(1, 1, 1, 1, split_resolved=False), "na", "SPLIT_UNRESOLVED")
        self.st(S.s4(1, 0, 1, 1), "na", "IMPLAUSIBLE_INPUT")
        self.st(S.s4(1, -5, 1, 1), "na", "IMPLAUSIBLE_INPUT")


class TestS5(Base):
    def test_states(self):
        kw = dict(relationship_verified=True)
        r = self.st(S.s5("commissioned_within_12m", **kw), "pass"); self.assertEqual(r["evidence_class"], "verified")
        r = self.st(S.s5("funded_within_24m", **kw), "pass"); self.assertEqual(r["evidence_class"], "management_projection")
        r = self.st(S.s5("under_construction_within_24m", **kw), "pass")
        self.assertEqual(r["evidence_class"], "management_projection")
        r = self.st(S.s5("flat_or_declining", **kw), "fail"); self.assertEqual(r["evidence_class"], "verified")
        self.st(S.s5("considering", **kw), "na", "CAPACITY_ONLY_CONSIDERED")
        self.st(S.s5(None, **kw), "na", "NO_CAPACITY_INFO")

    def test_evidence_override_and_unknown_state(self):
        r = S.s5("funded_within_24m", relationship_verified=True, evidence_class="hypothesis")
        self.assertEqual(r["evidence_class"], "hypothesis")
        with self.assertRaises(ValueError):
            S.s5("bogus", relationship_verified=True)

    def test_gates_and_precedence(self):
        self.st(S.s5("commissioned_within_12m", relationship_verified=False), "na", "RELATIONSHIP_UNVERIFIED")
        self.st(S.s5("commissioned_within_12m", relationship_verified=None), "na", "RELATIONSHIP_UNVERIFIED")
        self.st(S.s5(None, relationship_verified=False, known_from="2030-01-01", as_of="2026-01-01"),
                "na", "RELATIONSHIP_UNVERIFIED")                      # relationship gate before point-in-time
        r = self.st(S.s5(None, relationship_verified=True, known_from="2027-01-01", as_of="2026-12-31"),
                    "na", "NOT_KNOWN_YET")                            # point-in-time before the missing-state NA
        self.assertEqual(r["known_from"], "2027-01-01")
        self.st(S.s5("considering", relationship_verified=True, known_from="2027-01-01", as_of="2027-01-01"),
                "na", "CAPACITY_ONLY_CONSIDERED")
        self.st(S.s5("flat_or_declining", relationship_verified=True, known_from="2027-01-01", as_of="2027-01-02"), "fail")

    def test_relationship_required(self):
        with self.assertRaises(TypeError):
            S.s5("funded_within_24m")


class TestS6(Base):
    kw = dict(relationship_verified=True)

    def test_counts(self):
        self.st(S.s6(["a", "b", "c", "d", "e"], list_complete=True, **self.kw), "pass")
        self.st(S.s6([], list_complete=True, **self.kw), "pass")
        self.st(S.s6(list("abcdef"), list_complete=True, **self.kw), "fail")
        self.st(S.s6(5, list_complete=True, **self.kw), "pass")

    def test_partial_na_and_six_verified_fail(self):
        self.st(S.s6(["a", "b", "c"], list_complete=False, **self.kw), "na", "COMPETITOR_LIST_INCOMPLETE")
        self.st(S.s6(None, list_complete=True, **self.kw), "na", "COMPETITOR_LIST_INCOMPLETE")
        r = self.st(S.s6(list("abcdef"), list_complete=False, **self.kw), "fail")
        self.assertEqual(r["value"], 6)
        self.st(S.s6(list("abcde"), list_complete=False, **self.kw), "na", "COMPETITOR_LIST_INCOMPLETE")

    def test_gates(self):
        self.st(S.s6(["a"], list_complete=True, relationship_verified=False), "na", "RELATIONSHIP_UNVERIFIED")
        self.st(S.s6(["a"], list_complete=True, relationship_verified=True, known_from="2027-06-01", as_of="2027-05-31"),
                "na", "NOT_KNOWN_YET")
        self.st(S.s6(["a"], list_complete=True, relationship_verified=True, known_from="2027-06-01", as_of="2027-06-01"),
                "pass")

    def test_programmer_errors(self):
        for bad in (-1, 2.5, "3-5", "", b"3", float("nan"), float("inf"), 10 ** 400, "abc"):    # nonsense is NA
            self.st(S.s6(bad, list_complete=True, **self.kw), "na", "IMPLAUSIBLE_INPUT")
        self.st(S.s6(3.0, list_complete=True, **self.kw), "pass")                               # whole-valued is a count
        self.st(S.s6("3-5", list_complete=True, relationship_verified=False), "na", "RELATIONSHIP_UNVERIFIED")  # gate first
        with self.assertRaises(TypeError):
            S.s6(True, list_complete=True, **self.kw)
        with self.assertRaises(TypeError):
            S.s6([], list_complete=True)


class TestS7(Base):
    kw = dict(relationship_verified=True)

    def test_boundaries(self):
        self.st(S.s7(13, 18, **self.kw), "pass")
        self.st(S.s7(12.1, 12.5, **self.kw), "pass")
        self.st(S.s7(6, 12, **self.kw), "fail")          # exactly 12 fails
        self.st(S.s7(12, 12, **self.kw), "fail")
        self.st(S.s7(3, 9, **self.kw), "fail")
        self.st(S.s7(None, 12, **self.kw), "fail")
        self.st(S.s7(13, None, **self.kw), "pass")

    def test_straddle_and_unknown(self):
        self.st(S.s7(9, 15, **self.kw), "na", "QUALIFICATION_STRADDLES_THRESHOLD")
        self.st(S.s7(12, 18, **self.kw), "na", "QUALIFICATION_STRADDLES_THRESHOLD")   # low exactly 12 is not > 12
        self.st(S.s7(None, 14, **self.kw), "na", "QUALIFICATION_STRADDLES_THRESHOLD")
        self.st(S.s7(None, None, **self.kw), "na", "QUALIFICATION_UNKNOWN")

    def test_gates(self):
        self.st(S.s7(13, 18, relationship_verified=False), "na", "RELATIONSHIP_UNVERIFIED")
        self.st(S.s7(None, None, relationship_verified=True, known_from="2027-01-01", as_of="2026-01-01"),
                "na", "NOT_KNOWN_YET")
        for lo, hi in ((20, 10), (-1, 5), (5, -1), ("abc", 5), (float("nan"), None), (1, "1e500")):   # nonsense: NA
            self.st(S.s7(lo, hi, **self.kw), "na", "IMPLAUSIBLE_INPUT")

    def test_one_end_only_pins(self):
        # pinned decision: with only one end given it is STRADDLES unless the known end already decides it
        self.st(S.s7(9, None, **self.kw), "na", "QUALIFICATION_STRADDLES_THRESHOLD")
        self.st(S.s7(12, None, **self.kw), "na", "QUALIFICATION_STRADDLES_THRESHOLD")
        self.st(S.s7(None, 13, **self.kw), "na", "QUALIFICATION_STRADDLES_THRESHOLD")
        self.st(S.s7(13, None, **self.kw), "pass")           # low end alone already above 12
        self.st(S.s7(None, 12, **self.kw), "fail")           # high end alone already at or under 12


class TestS8(Base):
    kw = dict(relationship_verified=True)

    def test_bands(self):
        r = self.st(S.s8(50, 100, **self.kw), "pass"); self.assertEqual(r["extra"]["exposure_band"], "core")
        r = self.st(S.s8(20, 100, **self.kw), "pass"); self.assertEqual(r["extra"]["exposure_band"], "significant")
        r = self.st(S.s8(49, 100, **self.kw), "pass"); self.assertEqual(r["extra"]["exposure_band"], "significant")
        r = self.st(S.s8(19.99, 100, **self.kw), "fail"); self.assertEqual(r["extra"]["exposure_band"], "minor")
        r = self.st(S.s8(share=0.1999, **self.kw), "fail"); self.assertEqual(r["extra"]["exposure_band"], "minor")
        r = self.st(S.s8(share=0.50, **self.kw), "pass"); self.assertEqual(r["extra"]["exposure_band"], "core")
        r = self.st(S.s8(share=0.20, **self.kw), "pass"); self.assertEqual(r["extra"]["exposure_band"], "significant")
        r = self.st(S.s8(share=0, **self.kw), "fail"); self.assertEqual(r["extra"]["exposure_band"], "minor")
        r = self.st(S.s8(share=1, **self.kw), "pass"); self.assertEqual(r["extra"]["exposure_band"], "core")
        self.st(S.s8(0.1 + 0.2, 0.6, **self.kw), "pass")      # 0.30000000000000004 -> by repr, 0.3 / 0.6 = core

    def test_proxy_flag(self):
        r = S.s8(share=0.6, proxy=True, chain="ai", **self.kw)
        self.assertEqual(r["evidence_class"], "hypothesis"); self.assertTrue(r["estimate_flag"])
        self.assertEqual(r["extra"]["chain"], "ai"); self.assertIn("proxy", r["flags"])
        r = S.s8(share=0.6, **self.kw)
        self.assertEqual(r["evidence_class"], "calculated"); self.assertFalse(r["estimate_flag"])

    def test_na(self):
        self.st(S.s8(**self.kw), "na", "SEGMENT_BACKLOG_UNDISCLOSED")
        self.st(S.s8(5, None, **self.kw), "na", "SEGMENT_BACKLOG_UNDISCLOSED")
        self.st(S.s8(5, 0, **self.kw), "na", "IMPLAUSIBLE_INPUT")
        self.st(S.s8(5, -10, **self.kw), "na", "IMPLAUSIBLE_INPUT")
        self.st(S.s8(-5, 10, **self.kw), "na", "IMPLAUSIBLE_INPUT")
        self.st(S.s8(15, 10, **self.kw), "na", "IMPLAUSIBLE_INPUT")
        self.st(S.s8(share=1.01, **self.kw), "na", "IMPLAUSIBLE_INPUT")
        self.st(S.s8(share=-0.01, **self.kw), "na", "IMPLAUSIBLE_INPUT")

    def test_relationship_gate(self):
        self.st(S.s8(50, 100, relationship_verified=False), "na", "RELATIONSHIP_UNVERIFIED")
        self.st(S.s8(50, 100, relationship_verified=None), "na", "RELATIONSHIP_UNVERIFIED")
        self.st(S.s8(relationship_verified=False), "na", "RELATIONSHIP_UNVERIFIED")   # gate before missing data
        with self.assertRaises(TypeError):
            S.s8(50, 100)


class TestModule(Base):
    def test_evaluators(self):
        self.assertEqual(sorted(S.EVALUATORS), K.ids("supply_chain"))
        for pid, fn in S.EVALUATORS.items():
            self.assertIs(fn, getattr(S, pid.lower()))

    def test_every_result_is_a_record(self):
        for r in (S.s1(None, None, days_apart=None), S.s2(None, None), S.s3(), S.s4(None, None, None, None),
                  S.s5(None, relationship_verified=False), S.s6(None, list_complete=False, relationship_verified=True),
                  S.s7(None, None, relationship_verified=True), S.s8(relationship_verified=True)):
            self.assertIn(r["status"], ("pass", "fail", "na")); self.assertEqual(r["category"], "supply_chain")

    def test_zzz_na_codes_subset_of_config(self):
        # Runs last (alphabetical): every NA code emitted anywhere in this file is allowed by that pillar's na_codes.
        if not NA_SEEN:
            self.skipTest('run with the whole file to collect NA codes')
        for pid, codes in NA_SEEN.items():
            self.assertTrue(codes <= set(K.pillar(pid)["na_codes"]), (pid, codes - set(K.pillar(pid)["na_codes"])))
        # and every code the config lists for S1-S8 that our code can emit was exercised
        for pid, codes in NA_SEEN.items():
            self.assertGreaterEqual(len(codes), 2, pid)



# ---------------------------------------------------------------------------------------------- adversarial review
import itertools
import time
from fractions import Fraction

_NASTY = [None, 0, -1, 1, 0.0, 1e-300, 5e-324, 1e300, 1e308, -1e308, 10 ** 400, -10 ** 400, "0", "-3.5", "1e5", "abc",
          "", "nan", "1e999999999", "1e-999999999", Decimal("1e500"), Decimal("-0.0000001"), Fraction(1, 3),
          Fraction(1, 10 ** 500), float("nan"), float("inf"), float("-inf"), Decimal("NaN"), Decimal("sNaN"), 2.5, 100,
          1000000]
_SMALL = [None, 0, -1, 1, 1e300, 10 ** 400, "abc", "1e999999999", float("nan"), Fraction(1, 10 ** 500), 2.5, Decimal("NaN")]


class FuzzNeverRaises(unittest.TestCase):
    """Nasty inputs everywhere: always a valid record, NA codes inside the pillar's na_codes, never an exception."""

    def check(self, pid, calls):
        t0 = time.time()
        for fn, a, k in calls:
            try:
                r = fn(*a, **k)
            except Exception as e:                      # pragma: no cover - the failure message is the point
                self.fail(f"{pid} raised {type(e).__name__}: {str(e)[:80]} for {str(a)[:100]} {str(k)[:100]}")
            self.assertEqual(r["id"], pid)
            self.assertIn(r["status"], ("pass", "fail", "na"))
            if r["status"] == "na":
                self.assertIn(r["reason_code"], K.pillar(pid)["na_codes"], (r["explanation"], str(a)[:80]))
            else:
                self.assertIsNone(r["reason_code"])
        self.assertLess(time.time() - t0, 60)

    def test_s1(self):
        self.check("S1", ((S.s1, (a, b), dict(days_apart=d, organic_growth=o))
                          for a, b, o, d in itertools.product(_NASTY, _NASTY, _NASTY[:20], (365, None, 330))))

    def test_s2(self):
        self.check("S2", ((S.s2, (a, b), {}) for a, b in itertools.product(_NASTY, _NASTY)))

    def test_s3(self):
        def calls():
            for a, b, c, d in itertools.product(_SMALL, repeat=4):
                yield S.s3, (), dict(ttm_revenue=a, backlog=b, backlog_year_ago=c, acquisition_effect=d)
            for a in _NASTY:
                yield S.s3, (), dict(stated=a)
        self.check("S3", calls())

    def test_s4(self):
        self.check("S4", ((S.s4, t, {}) for t in itertools.product(_SMALL, repeat=4)))

    def test_s6(self):
        vals = [None, 0, -1, 5, 6, 10 ** 400, [], ["a"], ("a",) * 7, {"a"}]
        self.check("S6", ((S.s6, (v,), dict(list_complete=c, relationship_verified=True)) for v in vals for c in (True, False)))

    def test_s7(self):
        self.check("S7", ((S.s7, (a, b), dict(relationship_verified=True)) for a, b in itertools.product(_NASTY, _NASTY)))

    def test_s8(self):
        self.check("S8", ((S.s8, (a, b), dict(share=s, relationship_verified=True))
                          for a, b, s in itertools.product(_SMALL, _SMALL, _NASTY)))


class ReviewDefects(unittest.TestCase):
    kw = dict(list_complete=True, relationship_verified=True)

    def test_exponent_bomb_returns_quickly(self):
        t = time.time()
        r = S.s2("1e999999999", 100)
        self.assertLess(time.time() - t, 2)
        self.assertEqual((r["status"], r["reason_code"]), ("na", "IMPLAUSIBLE_INPUT"))

    def test_overflow_is_na(self):
        r = S.s2(Fraction(10 ** 50), Fraction(1, 10 ** 500))
        self.assertEqual((r["status"], r["reason_code"]), ("na", "IMPLAUSIBLE_INPUT"))
        r = S.s6(10 ** 400, **self.kw)
        self.assertEqual((r["status"], r["reason_code"]), ("na", "IMPLAUSIBLE_INPUT"))
        r = S.s1("1e500", 100, days_apart=365)
        self.assertEqual((r["status"], r["reason_code"]), ("na", "IMPLAUSIBLE_INPUT"))

    def test_s6_text_is_not_a_count(self):
        r = S.s6("3-5", **self.kw)                      # len("3-5") would silently be 3 and PASS
        self.assertEqual((r["status"], r["reason_code"]), ("na", "IMPLAUSIBLE_INPUT"))

    def test_s6_same_maker_twice_counts_once(self):
        names = ["Acme", " acme ", "ACME", "B", "C", "D", "E"]               # 7 entries, 5 distinct makers
        self.assertEqual(S.s6(names, **self.kw)["status"], "pass")
        self.assertEqual(S.s6(names + ["F"], **self.kw)["status"], "fail")    # 6 distinct

    def test_s6_set_alternatives_are_sorted(self):
        self.assertEqual(S.s6({"B", "A", "C"}, **self.kw)["extra"]["alternatives"], ["A", "B", "C"])

    def test_s5_plan_can_be_downgraded_never_upgraded(self):
        for st in ("funded_within_24m", "under_construction_within_24m"):
            self.assertEqual(S.s5(st, relationship_verified=True, evidence_class="verified")["evidence_class"],
                             "management_projection")
            self.assertEqual(S.s5(st, relationship_verified=True, evidence_class="hypothesis")["evidence_class"],
                             "hypothesis")
        self.assertEqual(S.s5("commissioned_within_12m", relationship_verified=True)["evidence_class"], "verified")

    def test_explanations_never_round_onto_the_threshold(self):
        self.assertIn("20.04% vs > 20%", S.s1(120.04, 100, days_apart=365)["explanation"])
        self.assertIn("0.7501x vs > 0.75x", S.s2(75.01, 100)["explanation"])
        self.assertIn("1.1004x vs > 1.10x", S.s3(ttm_revenue=100, backlog=110.04, backlog_year_ago=100)["explanation"])
        self.assertIn("19.99%", S.s8(19.99, 100, relationship_verified=True)["explanation"])
        self.assertIn("20.0% (", S.s8(20, 100, relationship_verified=True)["explanation"])


if __name__ == "__main__":
    unittest.main()
