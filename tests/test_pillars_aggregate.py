"""Tests for pillars/aggregate.py: category scores, overall, bands, ranking gates, patterns, lens, public view.
Records are built with model.py directly. Offline. Run: python -m pytest -q tests/test_pillars_aggregate.py"""
import unittest
from fractions import Fraction
from engine.scoring.pillars import aggregate as A, config as K, model as M

ALL = K.ids()
GOOD = dict(evidence_score=80, relationship_verified=True)


def rec(pid, st, **extra):
    if st == "P":
        return M.result(pid, M.PASS, extra=extra)
    if st == "F":
        return M.result(pid, M.FAIL, extra=extra)
    if st == "N":
        return M.na(pid, "TAG_MISSING")
    raise ValueError(st)


def build(spec=None, default="P", s8band="core"):
    """spec: {pid: 'P'|'F'|'N'}; every other pillar gets `default`."""
    spec = spec or {}
    out = []
    for pid in ALL:
        st = spec.get(pid, default)
        out.append(rec(pid, st, **({"exposure_band": s8band} if pid == "S8" and st in "PF" else {})))
    return out


def card(spec=None, default="P", s8band="core", **kw):
    for k, v in GOOD.items():
        kw.setdefault(k, v)
    return A.summarize(build(spec, default, s8band), ticker="TST", **kw)


class Example(unittest.TestCase):
    def setUp(self):
        # Financial 7P 1F; Supply 6P 1F 1N; Opportunity 4P 2F 2N  -> 17 / 4 / 3
        spec = {"F1": "F", "S1": "F", "S2": "N", "O1": "F", "O2": "F", "O3": "N", "O4": "N"}
        spec.update({"O5": "P", "O6": "P", "O7": "P", "O8": "P"})
        self.c = card(spec)

    def test_counts(self):
        cats = self.c["categories"]
        self.assertEqual((cats["financial"]["passes"], cats["financial"]["fails"]), (7, 1))
        self.assertEqual((cats["supply_chain"]["passes"], cats["supply_chain"]["fails"], cats["supply_chain"]["na"]), (6, 1, 1))
        self.assertEqual((cats["opportunity"]["passes"], cats["opportunity"]["fails"], cats["opportunity"]["na"]), (4, 2, 2))

    def test_scores_overall_coverage(self):
        cats = self.c["categories"]
        self.assertEqual(cats["financial"]["score"], 87.5)
        self.assertEqual(cats["supply_chain"]["score"], 85.71)
        self.assertEqual(cats["opportunity"]["score"], 66.67)
        self.assertEqual(cats["supply_chain"]["score_exact"], "600/7")
        self.assertEqual(self.c["overall"], 79.96)
        self.assertEqual(self.c["coverage"], 87.5)
        self.assertEqual(self.c["possible_range"], dict(low=17, high=20, of=24))
        self.assertEqual(self.c["tally"], dict(passes=17, fails=4, na=3, withheld=0))
        self.assertEqual(self.c["tally_text"], "17 passing - 4 failing - 3 unavailable")
        self.assertEqual(self.c["view"], "private")
        self.assertEqual([p["id"] for p in self.c["pillars"]], ALL)

    def test_overall_from_unrounded(self):
        # mean of rounded scores would be (87.5+85.71+66.67)/3 = 79.96 too; use a case where it differs
        # F 2P/1F = 66.666..., S 2P/1F = 66.666..., O 1P/1F... -> use direct arithmetic check
        spec = {p: "N" for p in ALL}
        for p in ("F1", "F2"): spec[p] = "P"
        spec["F3"] = "F"
        for p in ("S1", "S2"): spec[p] = "P"
        spec["S3"] = "F"
        spec["O1"] = "P"; spec["O2"] = "F"
        c = A.summarize(build(spec), ticker="X")
        self.assertEqual(c["overall"], 61.11)   # (200/3 + 200/3 + 50) / 3 = 61.111


class Bands(unittest.TestCase):
    def test_edges(self):
        for v, label in [(89.99, "Strong"), (90, "Exceptional"), (79.99, "Promising"), (80, "Strong"),
                         (74.99, "Watchlist"), (75, "Promising"), (59.99, "Weak"), (60, "Watchlist"),
                         (39.99, "Low priority"), (40, "Weak"), (0, "Low priority"), (100, "Exceptional")]:
            self.assertEqual(A.band_for(v)[0], label, v)
        self.assertEqual(A.band_for(90)[1], "immediate deep dive")
        self.assertEqual(A.band_for(None), (None, None))

    def test_half_up_rounding_before_banding(self):
        # 3 passes 1 fail in two categories (75), opposite third such that overall hits x.xx5 exactly
        # F: 1P 7F? build a card whose exact overall is 89.995 is impractical; check rounding helper path instead
        self.assertEqual(float(A.C.round_half_up(Fraction(89995, 1000), 2)), 90.0)
        self.assertEqual(A.band_for(A.C.round_half_up(Fraction(89995, 1000), 2))[0], "Exceptional")
        self.assertEqual(A.band_for(A.C.round_half_up(Fraction(89994, 1000), 2))[0], "Strong")

    def test_card_overall_band(self):
        c = card()                       # all pass -> 100
        self.assertEqual((c["overall"], c["band"], c["label"], c["ranked"]), (100.0, "Exceptional", "Exceptional", True))
        self.assertEqual(c["action"], "immediate deep dive")
        c = card(default="F")
        self.assertEqual((c["overall"], c["band"]), (0.0, "Low priority"))

    def test_half_up_in_category_score(self):
        # 1 pass of 8 = 12.5; 5/8 = 62.5; 1/6 = 16.666 -> 16.67; 2/3 = 66.67
        spec = {p: "N" for p in ALL}
        spec["F1"] = "P"; spec["F2"] = "F"; spec["F3"] = "F"
        spec["F4"] = "F"; spec["F5"] = "F"; spec["F6"] = "F"
        c = A.summarize(build(spec), ticker="X")
        self.assertEqual(c["categories"]["financial"]["score"], 16.67)
        self.assertIsNone(c["overall"])
        spec = {p: "N" for p in ALL}
        for i in range(1, 9):
            spec[f"F{i}"] = "P" if i <= 5 else "F"
        self.assertEqual(A.summarize(build(spec))["categories"]["financial"]["score"], 62.5)
        spec = {p: "N" for p in ALL}
        spec.update(F1="P", F2="P", F3="P", F4="F", F5="F", F6="F", F7="F", F8="F")   # 3/8 = 37.5
        self.assertEqual(A.summarize(build(spec))["categories"]["financial"]["score"], 37.5)

    def test_overall_none_when_category_unassessed(self):
        spec = {f"S{i}": "N" for i in range(1, 9)}
        c = card(spec)
        self.assertIsNone(c["categories"]["supply_chain"]["score"])
        self.assertIsNone(c["overall"])
        self.assertIsNone(c["band"])
        self.assertFalse(c["ranked"])
        self.assertEqual(c["label"], "Incomplete")


class Ranking(unittest.TestCase):
    def label(self, spec=None, **kw):
        return card(spec, **kw)

    def test_fully_clean_is_ranked(self):
        c = card()
        self.assertTrue(c["ranked"])
        self.assertEqual(c["queue"], "ranked")
        self.assertTrue(all(g["ok"] for g in c["gates"]))

    def test_each_count_rule_routes_to_incomplete(self):
        cases = {
            "category<6": {f"F{i}": "N" for i in range(1, 4)},
            "overall<18": {p: "N" for p in ("F1", "F2", "S1", "S2", "O1", "O2", "O4")},
            "S8 missing": {"S8": "N"},
            "no O1-O3": {"O1": "N", "O2": "N", "O3": "N"},
            "no O7-O8": {"O7": "N", "O8": "N"},
        }
        for name, spec in cases.items():
            c = card(spec)
            self.assertEqual(c["label"], "Incomplete", name)
            self.assertEqual(c["queue"], "pillars_todo", name)
            self.assertFalse(c["ranked"], name)
            self.assertTrue(any(g["kind"] == "count" and not g["ok"] for g in c["gates"]), name)

    def test_category_rule_exactly_six_ok(self):
        spec = {"F7": "N", "F8": "N"}
        self.assertTrue(card(spec)["ranked"])
        spec = {"F6": "N", "F7": "N", "F8": "N"}
        self.assertEqual(card(spec)["label"], "Incomplete")

    def test_overall_18_edge(self):
        # 18 assessed exactly: 6 NA spread so each category keeps >= 6, S8 and valuation kept
        spec = {p: "N" for p in ("F7", "F8", "S6", "S7", "O4", "O5")}
        c = card(spec)
        self.assertEqual(c["tally"]["na"], 6)
        self.assertTrue(c["ranked"])
        spec["F6"] = "N"
        self.assertEqual(card(spec)["label"], "Incomplete")

    def test_each_evidence_rule_routes_to_evidence_review(self):
        c = card(relationship_verified=False)
        self.assertEqual((c["label"], c["queue"], c["ranked"]), ("Evidence Review", "evidence_review", False))
        c = card(relationship_verified=None)
        self.assertEqual(c["label"], "Evidence Review")
        c = card(evidence_score=59.9)
        self.assertEqual(c["label"], "Evidence Review")
        c = card(evidence_score=None)
        self.assertEqual(c["label"], "Evidence Review")
        c = card(evidence_score=60)
        self.assertTrue(c["ranked"])
        c = card(open_conflicts=["revenue differs"])
        self.assertEqual(c["label"], "Evidence Review")
        self.assertIn("no_open_conflicts", [g["rule"] for g in c["gates"] if not g["ok"]])

    def test_evidence_review_precedence_over_incomplete(self):
        c = card({"S8": "N"}, relationship_verified=False)
        self.assertEqual(c["label"], "Evidence Review")
        self.assertEqual(c["queue"], "evidence_review")
        kinds = {g["kind"] for g in c["gates"] if not g["ok"]}
        self.assertEqual(kinds, {"count", "evidence"})       # every failed rule is listed

    def test_band_still_shown_for_unranked(self):
        c = card(relationship_verified=False)
        self.assertEqual(c["band"], "Exceptional")
        self.assertEqual(c["overall"], 100.0)


class Priority(unittest.TestCase):
    def test_all_conditions(self):
        c = card()
        self.assertTrue(c["priority_research"])
        self.assertEqual(c["s8_band"], "core")
        self.assertTrue(card(s8band="significant")["priority_research"])

    def test_not_ranked(self):
        self.assertFalse(card(relationship_verified=False)["priority_research"])

    def test_category_below_60(self):
        spec = {"F1": "F", "F2": "F", "F3": "F"}        # financial 5/8 = 62.5 still ok
        self.assertTrue(card(spec)["priority_research"])
        spec = {"F1": "F", "F2": "F", "F3": "F", "F4": "F"}   # 4/8 = 50
        c = card(spec)
        self.assertFalse(c["priority_research"])

    def test_s8_minor(self):
        c = card(s8band="minor")
        self.assertTrue(c["ranked"])
        self.assertFalse(c["priority_research"])

    def test_s8_fails(self):
        c = card({"S8": "F"}, s8band="core")
        self.assertEqual(c["s8_band"], "core")
        self.assertFalse(c["priority_research"])

    def test_no_o7_o8_pass(self):
        c = card({"O7": "F", "O8": "N"})
        self.assertTrue(c["ranked"])
        self.assertFalse(c["priority_research"])
        self.assertTrue(card({"O7": "F"})["priority_research"])     # O8 passes


class Patterns(unittest.TestCase):
    def pats(self, spec=None, default="N", **kw):
        return card(spec, default=default, **kw)["patterns"]

    def test_compounder(self):
        spec = {p: "P" for p in ("F2", "F3", "F4", "F5", "F6", "F1")}
        spec.update(F7="F", F8="F")                     # 6/8 = 75
        self.assertIn("compounder", self.pats(spec))
        spec["F2"] = "F"                                # F2 must pass
        self.assertNotIn("compounder", self.pats(spec))
        spec = {p: "P" for p in ("F2", "F3", "F4", "F5", "F6")}
        spec.update(F1="F", F7="F", F8="F")             # 5/8 = 62.5 < 75
        self.assertNotIn("compounder", self.pats(spec))

    def test_bottleneck(self):
        spec = {"S8": "P", "S6": "P", "S1": "F"}        # 2/3 = 66.7
        self.assertIn("bottleneck_beneficiary", self.pats(spec))
        self.assertIn("bottleneck_beneficiary", self.pats({"S8": "P", "S7": "P"}))
        self.assertNotIn("bottleneck_beneficiary", self.pats({"S8": "P", "S1": "P"}))
        self.assertNotIn("bottleneck_beneficiary", self.pats({"S8": "F", "S7": "P"}))
        self.assertNotIn("bottleneck_beneficiary", self.pats({"S8": "P", "S6": "P", "S1": "F", "S2": "F"}))  # 50

    def test_deep_value(self):
        self.assertIn("deep_value", self.pats({"O7": "P"}))
        self.assertIn("deep_value", self.pats({"O2": "P", "O3": "P"}))
        self.assertNotIn("deep_value", self.pats({"O2": "P", "O3": "F"}))
        self.assertNotIn("deep_value", self.pats({"O7": "F"}))
        self.assertNotIn("deep_value", self.pats({"O7": "P", "F7": "F"}))
        self.assertIn("deep_value", self.pats({"O7": "P", "F7": "N"}))

    def test_turnaround_queue_and_not_ranked(self):
        spec = {"F1": "F", "F2": "F", "F3": "F", "F4": "F", "S1": "P"}
        c = card(spec)
        self.assertIn("turnaround", c["patterns"])
        self.assertEqual(c["queue"], "turnaround")
        self.assertFalse(c["ranked"])
        self.assertEqual(c["label"], "Turnaround queue")
        self.assertIsNotNone(c["overall"])
        self.assertFalse(c["priority_research"])
        c = card({"F1": "F", "F2": "F", "F3": "F", "F4": "F", "S1": "F", "S3": "P"})
        self.assertIn("turnaround", c["patterns"])
        c = card({"F1": "F", "F2": "F", "F3": "F", "S1": "P"})            # only 3 fails
        self.assertNotIn("turnaround", c["patterns"])
        c = card({"F1": "F", "F2": "F", "F3": "F", "F4": "F", "S1": "F", "S3": "F"})
        self.assertNotIn("turnaround", c["patterns"])
        self.assertEqual(c["queue"], "ranked")

    def test_turnaround_label_below_evidence_review(self):
        c = card({"F1": "F", "F2": "F", "F3": "F", "F4": "F"}, relationship_verified=False)
        self.assertEqual((c["label"], c["queue"]), ("Evidence Review", "turnaround"))

    def test_speculative_growth(self):
        self.assertIn("speculative_growth", self.pats({"S1": "P", "F6": "P", "F4": "F"}))
        self.assertIn("speculative_growth", self.pats({"S1": "P", "F6": "P", "F5": "F"}))
        self.assertNotIn("speculative_growth", self.pats({"S1": "P", "F6": "P", "F4": "P", "F5": "N"}))
        self.assertNotIn("speculative_growth", self.pats({"S1": "P", "F6": "F", "F4": "F"}))
        self.assertNotIn("speculative_growth", self.pats({"S1": "F", "F6": "P", "F4": "F"}))

    def test_value_trap(self):
        spec = {"O1": "P", "O2": "P", "S1": "F", "S2": "F", "S3": "P", "F1": "P", "F2": "F"}   # S 33, F 50 -> need <50
        self.assertNotIn("value_trap", self.pats(spec))
        spec["F3"] = "F"                                                                        # F 33
        self.assertIn("value_trap", self.pats(spec))
        spec["O2"] = "F"                                                                        # one O pass only
        self.assertNotIn("value_trap", self.pats(spec))
        spec["O2"] = "P"; spec["S3"] = "P"; spec["S4"] = "P"                                    # S 50 not < 40
        self.assertNotIn("value_trap", self.pats(spec))

    def test_null_score_makes_value_trap_false(self):
        spec = {"O1": "P", "O2": "P", "F1": "F"}                                                # supply unscored
        self.assertNotIn("value_trap", self.pats(spec))


class Lens(unittest.TestCase):
    def test_all_pass_and_fail(self):
        self.assertEqual(card()["lens_v2"], 100.0)
        self.assertEqual(card(default="F")["lens_v2"], 0.0)

    def test_renormalised_over_assessed_factors(self):
        # only factor 'market_neglect' (0.10) assessed with 1 of 2 -> 50
        spec = {p: "N" for p in ALL}
        spec["O4"] = "P"; spec["O5"] = "F"
        self.assertEqual(A.summarize(build(spec))["lens_v2"], 50.0)
        # add backlog factor (0.10) all pass: (0.10*0.5 + 0.10*1) / 0.20 = 75
        spec["S1"] = "P"
        self.assertEqual(A.summarize(build(spec))["lens_v2"], 75.0)
        # add valuation (0.25) all fail: (0.05+0.10+0)/0.45 = 33.33
        spec["O7"] = "F"
        self.assertEqual(A.summarize(build(spec))["lens_v2"], 33.33)

    def test_none_when_nothing_assessed(self):
        self.assertIsNone(A.summarize(build(default="N"))["lens_v2"])


class Public(unittest.TestCase):
    def setUp(self):
        spec = {"F2": "F", "S7": "N", "O5": "P"}
        self.recs = build(spec)
        self.c = A.public_card(self.recs, ticker="TST", **GOOD)

    def test_licensed_withheld(self):
        lic = [p for p in ALL if K.licensed(p)]
        self.assertEqual(len(lic), 9)
        by = {r["id"]: r for r in self.c["pillars"]}
        for p in lic:
            self.assertEqual(by[p]["status"], "withheld", p)
            self.assertIsNone(by[p]["value"])
        for p in K.public_ids():
            self.assertNotEqual(by[p]["status"], "withheld", p)

    def test_no_private_outputs(self):
        c = self.c
        self.assertIsNone(c["overall"]); self.assertIsNone(c["band"]); self.assertIsNone(c["lens_v2"])
        self.assertFalse(c["ranked"]); self.assertFalse(c["priority_research"])
        self.assertEqual(c["label"], "public view"); self.assertEqual(c["view"], "public")

    def test_counts_over_15(self):
        c = self.c
        self.assertEqual(c["tally"], dict(passes=13, fails=1, na=1, withheld=9))
        self.assertEqual(c["tally_text"], "public view: 13 passing - 1 failing - 1 unavailable (9 withheld)")
        self.assertEqual(c["coverage"], 93.33)
        self.assertEqual(c["possible_range"], dict(low=13, high=14, of=15))
        self.assertEqual(c["categories"]["opportunity"]["assessed"], 1)
        self.assertEqual(c["categories"]["financial"]["assessed"], 6)

    def test_input_not_mutated(self):
        self.assertTrue(all(r["status"] != "withheld" for r in self.recs))
        self.assertEqual(next(r for r in self.recs if r["id"] == "F1")["status"], "pass")


class EyeTest(unittest.TestCase):
    def test_order(self):
        a = A.summarize(build(), ticker="AAA", **GOOD)
        b = A.summarize(build({"F1": "F"}), ticker="BBB", **GOOD)
        c = A.summarize(build({"F1": "N"}), ticker="CCC", **GOOD)
        d = A.summarize(build({"F1": "N"}), ticker="AAB", **GOOD)
        self.assertEqual(A.eye_test_key(b), (-23, 1, "BBB"))
        self.assertEqual([x["ticker"] for x in A.eye_test_order([b, c, d, a])], ["AAA", "AAB", "CCC", "BBB"])

    def test_unranked_listed_like_any_other(self):
        ranked = A.summarize(build({"F1": "F", "F2": "F"}), ticker="R", **GOOD)
        unranked = A.summarize(build({"F1": "F"}), ticker="U", relationship_verified=False)
        self.assertFalse(unranked["ranked"])
        self.assertEqual([x["ticker"] for x in A.eye_test_order([ranked, unranked])], ["U", "R"])

    def test_missing_ticker(self):
        self.assertEqual(A.eye_test_key(A.summarize(build()))[2], "")


class Validation(unittest.TestCase):
    def test_missing_raises(self):
        with self.assertRaises(ValueError):
            A.summarize(build()[:-1])
        with self.assertRaises(ValueError):
            A.public_card(build()[:-1])

    def test_duplicate_raises(self):
        recs = build()
        with self.assertRaises(ValueError):
            A.summarize(recs + [recs[0]])
        recs[1] = recs[0]
        with self.assertRaises(ValueError):
            A.summarize(recs)

    def test_unknown_id_raises(self):
        with self.assertRaises(ValueError):
            A.summarize(build()[:-1] + [{"id": "X9", "status": "pass"}])

    def test_config_stamp(self):
        c = card()
        self.assertEqual(c["config_version"], K.version())
        self.assertEqual(c["config_sha256"], K.sha256())

    def test_order_independent(self):
        recs = build({"F1": "F"})
        self.assertEqual(A.summarize(list(reversed(recs)))["tally"], A.summarize(recs)["tally"])


class Adversarial(unittest.TestCase):
    """Review additions: unusable evidence inputs, and randomized invariants against an independent oracle."""

    def test_unusable_evidence_score_fails_the_gate_without_raising(self):
        for bad in (float("nan"), "abc", float("inf")):
            c = A.summarize(build(), relationship_verified=True, evidence_score=bad)
            self.assertFalse(c["ranked"], bad)
            self.assertEqual(c["label"], "Evidence Review", bad)

    def test_evidence_score_threshold_exact(self):
        self.assertTrue(A.summarize(build(), relationship_verified=True, evidence_score="60")["ranked"])
        self.assertFalse(A.summarize(build(), relationship_verified=True, evidence_score=59.99999999999999)["ranked"])

    def test_open_conflicts_string_counts_as_one(self):
        c = A.summarize(build(), relationship_verified=True, evidence_score=80, open_conflicts="rejected backlog")
        gate = [g for g in c["gates"] if g["rule"] == "no_open_conflicts"][0]
        self.assertFalse(gate["ok"])
        self.assertIn("1 open conflict", gate["detail"])
        c = A.summarize(build(), relationship_verified=True, evidence_score=80, open_conflicts="")
        self.assertTrue(c["ranked"])

    def test_randomized_invariants(self):
        import random
        rnd = random.Random(11)
        bands = K.cfg()["bands"]
        for _ in range(1500):
            spec = {pid: rnd.choice("PPFFN") for pid in ALL}
            c = A.summarize(build(spec, s8band=rnd.choice(["core", "significant", "minor"])),
                            evidence_score=rnd.choice([None, 59, 60, 95]),
                            relationship_verified=rnd.choice([True, True, False, None]),
                            open_conflicts=rnd.choice([(), (), ["x"]]))
            P = sum(v == "P" for v in spec.values())
            F = sum(v == "F" for v in spec.values())
            N = sum(v == "N" for v in spec.values())
            self.assertEqual(c["tally"], dict(passes=P, fails=F, na=N, withheld=0))
            self.assertEqual(c["possible_range"], dict(low=P, high=P + N, of=24))
            from decimal import Decimal, ROUND_HALF_UP
            self.assertEqual(c["coverage"], float((Decimal(100 * (P + F)) / 24).quantize(Decimal("0.01"), ROUND_HALF_UP)))
            scores = []
            for cat in ("financial", "supply_chain", "opportunity"):
                ids = K.ids(cat)
                p = sum(spec[i] == "P" for i in ids)
                f = sum(spec[i] == "F" for i in ids)
                self.assertEqual((c["categories"][cat]["passes"], c["categories"][cat]["fails"]), (p, f))
                scores.append(None if p + f == 0 else Fraction(100 * p, p + f))
            if None in scores:
                self.assertIsNone(c["overall"])
                self.assertIsNone(c["band"])
                self.assertFalse(c["ranked"])
                self.assertIn(c["label"], ("Evidence Review", "Incomplete", "Turnaround queue"))
            else:
                ov = sum(scores) / 3
                want = float((Decimal(ov.numerator) / Decimal(ov.denominator)).quantize(Decimal("0.01"), ROUND_HALF_UP))
                self.assertEqual(c["overall"], want)
                label = [b["label"] for b in bands if Fraction(str(want)) >= Fraction(b["ge"])][0]
                self.assertEqual(c["band"], label)
            if c["ranked"]:
                self.assertEqual(c["label"], c["band"])
                self.assertTrue(all(g["ok"] for g in c["gates"]))
                self.assertEqual(c["queue"], "ranked")
            if c["priority_research"]:
                self.assertTrue(c["ranked"])
            self.assertEqual(c["queue"] == "turnaround", "turnaround" in c["patterns"])
            if c["lens_v2"] is not None:
                self.assertTrue(0 <= c["lens_v2"] <= 100)
            pub = A.public_card(build(spec))
            self.assertIsNone(pub["overall"])
            self.assertEqual(pub["tally"]["withheld"], 9)
            self.assertEqual(sum(pub["tally"].values()), 24)


if __name__ == "__main__":
    unittest.main()
