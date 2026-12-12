"""Tests for the pillar core: exact comparisons (compare.py), the result record (model.py) and the config loader.
Offline. Run: python -m pytest -q tests/test_pillars_core.py"""
import unittest
from decimal import Decimal
from fractions import Fraction
from engine.scoring.pillars import compare as C, config as K, model as M


class Exact(unittest.TestCase):
    def test_floats_read_through_their_shortest_repr(self):
        self.assertEqual(C.exact(1.1), Fraction(11, 10))
        self.assertEqual(C.exact(0.1 + 0.2), Fraction(3, 10) + Fraction(1, 10**17) * 4)   # 0.30000000000000004
        self.assertEqual(C.exact("22.5"), Fraction(45, 2))
        self.assertEqual(C.exact(Decimal("0.75")), Fraction(3, 4))
        self.assertEqual(C.exact("1,250,000"), 1250000)
        self.assertIsNone(C.exact(None))

    def test_bad_numbers_raise(self):
        for bad in (True, float("nan"), float("inf"), "nan", [1]):
            with self.assertRaises((TypeError, ValueError)):
                C.exact(bad)

    def test_boundaries_never_flip(self):
        self.assertFalse(C.check(1.10, "gt", "1.10"))
        self.assertTrue(C.check(1.1000001, "gt", "1.10"))
        self.assertFalse(C.check(22.5, "lt", "22.5"))
        self.assertTrue(C.check(22.4, "lt", "22.5"))
        self.assertTrue(C.check(0.25, "ge", "0.25"))
        self.assertTrue(C.check(5, "le", "5"))
        with self.assertRaises(ValueError):
            C.check(1, "eq", 1)

    def test_within_bounds(self):
        self.assertTrue(C.within(20_000_000, ge="20000000", le="500000000"))
        self.assertTrue(C.within(500_000_000, ge="20000000", le="500000000"))
        self.assertFalse(C.within(500_000_001, ge="20000000", le="500000000"))
        self.assertFalse(C.within("0.2", gt="0.2"))

    def test_mean_median_ratio(self):
        self.assertEqual(C.mean([1, 2, "3.5"]), Fraction(13, 6))
        self.assertEqual(C.median([4, 1, 3, 2]), Fraction(5, 2))
        self.assertEqual(C.median([3, 1, 2]), 2)
        self.assertEqual(C.ratio(154, 157), Fraction(154, 157))
        with self.assertRaises(ZeroDivisionError):
            C.ratio(1, 0)
        with self.assertRaises(ValueError):
            C.mean([])

    def test_cagr_without_roots(self):
        # O8 worked examples from $10 over five years against 15%
        self.assertFalse(C.cagr_check(10, 15, 5, "gt", "0.15"))
        self.assertFalse(C.cagr_check(10, 20, 5, "gt", "0.15"))
        self.assertTrue(C.cagr_check(10, 25, 5, "gt", "0.15"))
        self.assertTrue(C.cagr_check(10, 30, 5, "gt", "0.15"))
        self.assertTrue(C.cagr_check(10, 50, 5, "gt", "0.15"))
        self.assertAlmostEqual(C.cagr_display(10, 30, 5), 0.2457, places=4)
        # exactly at the threshold: (1.05)^5 growth is a 5% CAGR, which fails "gt"
        self.assertFalse(C.cagr_check(100, Fraction(105, 100) ** 5 * 100, 5, "gt", "0.05"))
        self.assertTrue(C.cagr_check(100, Fraction(102, 100) ** 5 * 100 - Fraction(1, 10**9), 5, "lt", "0.02"))
        with self.assertRaises(ValueError):
            C.cagr_check(0, 10, 5, "gt", "0.05")

    def test_round_half_up(self):
        self.assertEqual(str(C.round_half_up("79.995")), "80.00")
        self.assertEqual(str(C.round_half_up("89.994999")), "89.99")
        self.assertEqual(str(C.round_half_up(Fraction(600, 7))), "85.71")
        self.assertEqual(str(C.round_half_up(Fraction(200, 3))), "66.67")
        self.assertEqual(str(C.round_half_up("-0.125")), "-0.13")
        self.assertIsNone(C.round_half_up(None))

    def test_text_is_exact(self):
        self.assertEqual(C.text(Fraction(7, 8)), "0.875")
        self.assertEqual(C.text(Fraction(1, 3)), "1/3")
        self.assertEqual(C.text(22), "22")
        self.assertIsNone(C.text(None))


class Record(unittest.TestCase):
    def test_na_needs_a_known_code(self):
        r = M.na("F2", "IC_NONPOSITIVE", "cash exceeds equity plus debt")
        self.assertEqual((r["status"], r["reason_code"]), ("na", "IC_NONPOSITIVE"))
        self.assertTrue(r["fetch_hint"])
        for bad in (None, "", "NOT_A_CODE", "LICENCE_WITHHELD"):
            with self.assertRaises(ValueError):
                M.result("F2", M.NA, reason_code=bad)

    def test_pass_and_fail_carry_no_code(self):
        with self.assertRaises(ValueError):
            M.result("F2", M.PASS, reason_code="TAG_MISSING")
        r = M.decide("S3", 1.1)
        self.assertEqual((r["status"], r["reason_code"], r["value_exact"]), ("fail", None, "1.1"))
        self.assertEqual(M.decide("S3", "1.1000001")["status"], "pass")

    def test_record_fields_and_config_stamp(self):
        r = M.decide("F1", Fraction(208, 10), "P/E 20.8x", inputs=[{"field": "market_cap"}], as_of="2026-12-12")
        for k in ("id", "category", "status", "value", "value_exact", "threshold", "op", "unit", "reason_code",
                  "explanation", "inputs", "history", "evidence_class", "source_kind", "review_status",
                  "estimate_flag", "flags", "known_from", "as_of", "licensed", "config_version", "config_sha256", "extra"):
            self.assertIn(k, r)
        self.assertEqual((r["category"], r["licensed"], r["config_version"]), ("financial", True, "1.0"))
        self.assertEqual(r["config_sha256"], K.sha256())
        self.assertEqual(r["as_of"], "2026-12-12")

    def test_evidence_class_and_source_kind_are_checked(self):
        with self.assertRaises(ValueError):
            M.result("S5", M.PASS, evidence_class="estimate")
        with self.assertRaises(ValueError):
            M.result("S5", M.PASS, source_kind="blog")
        self.assertEqual(M.result("S5", M.PASS, evidence_class="management_projection")["evidence_class"], "management_projection")

    def test_withhold_licensed_only(self):
        r = M.decide("F1", 20, "P/E 20.0x", inputs=[{"field": "market_cap", "value": 1}], extra={"pe": 20})
        w = M.withhold(r)
        self.assertEqual((w["status"], w["reason_code"], w["value"], w["inputs"], w["extra"]), ("withheld", "LICENCE_WITHHELD", None, [], {}))
        self.assertNotIn("20", w["explanation"])
        pub = M.decide("F2", "0.2")
        self.assertEqual(M.withhold(pub), pub)

    def test_price_problem(self):
        self.assertEqual(M.price_problem(False, 0), "NO_PRICE")
        self.assertEqual(M.price_problem(True, 3, price_conflict=True), "PRICE_CONFLICT")
        self.assertEqual(M.price_problem(True, 8), "STALE_PRICE")
        self.assertEqual(M.price_problem(True, None), "STALE_PRICE")
        self.assertIsNone(M.price_problem(True, 7))

    def test_not_known_yet(self):
        self.assertTrue(M.not_known_yet("2025-01-01", "2025-06-30"))
        self.assertFalse(M.not_known_yet("2025-06-30", "2025-06-30"))
        self.assertFalse(M.not_known_yet(None, "2025-06-30"))

    def test_wc_swing_flag(self):
        self.assertTrue(M.wc_swing_flag(284_199, 433_690))      # Powell FY2026, thousands
        self.assertFalse(M.wc_swing_flag(100, 400))              # exactly 25% is not larger
        self.assertTrue(M.wc_swing_flag(-101, 400))
        self.assertFalse(M.wc_swing_flag(None, 400))


class ConfigShape(unittest.TestCase):
    def test_24_pillars_in_three_categories(self):
        self.assertEqual(len(K.ids()), 24)
        for cat, prefix in (("financial", "F"), ("supply_chain", "S"), ("opportunity", "O")):
            self.assertEqual(K.ids(cat), [f"{prefix}{i}" for i in range(1, 9)])

    def test_public_private_split(self):
        pub, priv = set(K.public_ids()), set(K.private_ids())
        self.assertEqual(pub | priv, set(K.ids()))
        self.assertFalse(pub & priv)
        self.assertEqual(len(pub), 15)
        for pid in K.ids():
            self.assertEqual(K.licensed(pid), pid in priv, pid)

    def test_every_na_code_is_defined(self):
        codes = K.reason_codes()
        for p in K.cfg()["pillars"]:
            for c in p["na_codes"]:
                self.assertIn(c, codes, (p["id"], c))
        for c, v in codes.items():
            self.assertTrue(v.get("fetch_hint"), c)

    def test_thresholds_and_operators(self):
        want = {"F1": ("lt", "22.5"), "F2": ("gt", "0.12"), "F3": ("lt", "0.02"), "F4": ("gt", "0"), "F5": ("gt", "0"),
                "F6": ("gt", "0.05"), "F7": ("lt", "4"), "F8": ("lt", "20"), "S1": ("gt", "0.20"), "S2": ("gt", "0.75"),
                "S3": ("gt", "1.10"), "S4": ("gt", "0"), "S6": ("le", "5"), "S7": ("gt", "12"), "O1": ("lt", "18"),
                "O2": ("lt", "1.0"), "O3": ("gt", "0.05"), "O4": ("le", "5"), "O6": ("ge", "0.15"), "O7": ("ge", "0.25"),
                "O8": ("gt", "0.15")}
        for pid, (op, t) in want.items():
            self.assertEqual((K.op(pid), K.pillar(pid)["threshold"]), (op, t), pid)
        self.assertEqual(K.pillar("O5")["range"], {"ge": "20000000", "le": "500000000"})
        self.assertEqual([b["ge"] for b in K.pillar("S8")["bands"] if "ge" in b], ["0.50", "0.20"])
        self.assertEqual(K.limit("price_max_age_days"), 7)
        self.assertEqual(K.limit("float_stale_days"), 456)
        self.assertEqual(K.valuation("exit_pe_cap"), 18)

    def test_bands_and_lens_weights(self):
        self.assertEqual([(b["label"], b["ge"]) for b in K.cfg()["bands"]],
                         [("Exceptional", "90"), ("Strong", "80"), ("Promising", "75"), ("Watchlist", "60"),
                          ("Weak", "40"), ("Low priority", "0")])
        lens = K.cfg()["weighted_lens_v2"]["factors"]
        self.assertEqual(sum(C.exact(f["weight"]) for f in lens), 1)
        mapped = [p for f in lens for p in f["pillars"]]
        self.assertEqual(sorted(mapped), sorted(K.ids()))           # each pillar in exactly one factor


if __name__ == "__main__":
    unittest.main()
