"""Stock splits in the share count change: tagged and inferred splits, reverse splits, stale counts. Offline.
Run: python -m unittest discover -s tests -t ."""
import datetime, unittest
from engine.valuation import fundamentals as F
from engine.valuation import backlog as B

def facts(counts, splits=(), waso=None, first=None):
    """counts: (end, shares, filed); splits: (date, ratio, filed); waso: (prior, current) weighted shares in one filing;
    first: the prior period's weighted shares as first reported, in the filing a year earlier."""
    f = {"dei": {"EntityCommonStockSharesOutstanding": {"units": {"shares": [
             dict(end=e, val=v, filed=fl, accn=f"c{i}") for i, (e, v, fl) in enumerate(counts)]}}},
         "us-gaap": {}}
    if splits:
        f["us-gaap"]["StockholdersEquityNoteStockSplitConversionRatio1"] = {"units": {"pure": [
            dict(end=d, val=r, filed=fl, accn=f"s{i}") for i, (d, r, fl) in enumerate(splits)]}}
    if waso:
        f["us-gaap"]["WeightedAverageNumberOfSharesOutstandingBasic"] = {"units": {"shares": [
            dict(start="2025-07-01", end="2025-09-30", val=waso[0], filed="2026-10-29", accn="q3"),
            dict(start="2026-07-01", end="2026-09-30", val=waso[1], filed="2026-10-29", accn="q3"),
            dict(start="2026-01-01", end="2026-09-30", val=waso[1], filed="2026-10-29", accn="q3")]}}
        if first:
            f["us-gaap"]["WeightedAverageNumberOfSharesOutstandingBasic"]["units"]["shares"].append(
                dict(start="2025-07-01", end="2025-09-30", val=first, filed="2025-10-30", accn="q3-2025"))
    return f

COUNTS = lambda new: [("2025-10-27", 130e6, "2025-10-30"), ("2026-10-26", new, "2026-10-29")]

class TestSplits(unittest.TestCase):
    def test_tagged_split_is_taken_out(self):
        o = F.fundamentals(facts(COUNTS(1303e6), splits=[("2026-06-11", 10, "2026-10-29")]))
        self.assertAlmostEqual(o["shares_yoy_raw"], 1303 / 130 - 1)
        self.assertAlmostEqual(o["shares_yoy"], 130.3 / 130 - 1)
        self.assertEqual(o["split"], dict(ratio=10.0, date="2026-06-11", how="tagged"))

    def test_badly_scaled_tag_ignored_and_good_one_used(self):
        o = F.fundamentals(facts(COUNTS(1303e6), splits=[("2026-06-11", 10000, "2026-08-06"), ("2026-06-11", 10, "2026-10-29")]))
        self.assertEqual(o["split"]["ratio"], 10.0)

    def test_split_outside_the_window_is_not_used(self):
        o = F.fundamentals(facts(COUNTS(195e6), splits=[("2023-08-16", 1.5, "2025-02-27")], waso=(130e6, 194e6)))
        self.assertIsNone(o["split"]); self.assertAlmostEqual(o["shares_yoy"], 0.5)

    def test_tag_that_does_not_explain_the_jump_is_ignored(self):
        o = F.fundamentals(facts(COUNTS(122e6), splits=[("2026-03-31", 1.13, "2026-05-01")]))
        self.assertIsNone(o["split"]); self.assertAlmostEqual(o["shares_yoy"], 122 / 130 - 1)

    def test_ratio_text_rounds(self):
        self.assertEqual(B.split_text(dict(ratio=1 / 3.003, date=None)), "1-for-3 reverse stock split")
        self.assertEqual(B.split_text(dict(ratio=1.5, date="2023-08-16")), "1.5-for-1 stock split on 2023-08-16")

    def test_reverse_split(self):
        o = F.fundamentals(facts(COUNTS(13.2e6), splits=[("2026-03-01", 0.1, "2026-05-01")]))
        self.assertAlmostEqual(o["shares_yoy"], 132 / 130 - 1)
        self.assertEqual(B.split_text(o["split"]), "1-for-10 reverse stock split on 2026-03-01")

    def test_inferred_split_needs_flat_restated_shares(self):
        # D1 (changed): the latest filing must also restate the year-earlier weighted shares by about the split ratio
        # (390M now against 130M as first reported); flat restated shares alone no longer infer a split (Borqs, below)
        o = F.fundamentals(facts(COUNTS(391e6), waso=(390e6, 393e6), first=130e6))
        self.assertEqual(o["split"], dict(ratio=3, date=None, how="inferred"))
        self.assertAlmostEqual(o["shares_yoy"], 391 / 390 - 1)
        self.assertIsNone(o["split_unresolved"])

    def test_inferred_split_rejected_without_restatement(self):
        # Borqs (BRQSF, CIK 1650575): cover count up 1.5x, weighted shares flat, but the latest filing does not restate the
        # year-earlier weighted shares, so no 3-for-2 split is inferred: the +50% is issuance
        o = F.fundamentals(facts(COUNTS(195e6), waso=(130e6, 135e6), first=130e6))
        self.assertIsNone(o["split"]); self.assertAlmostEqual(o["shares_yoy"], 0.5); self.assertIsNone(o["split_unresolved"])
        self.assertIsNone(F.fundamentals(facts(COUNTS(195e6), waso=(130e6, 135e6)))["split"])     # no earlier report at all

    def test_reverse_split_jump_without_tag_is_unresolved(self):
        # cover count down to a tenth with no split tag and weighted shares flat: a reverse split no tag explains, not a buyback
        o = F.fundamentals(facts(COUNTS(13e6), waso=(130e6, 131e6)))
        self.assertIsNone(o["split"]); self.assertIsNone(o["shares_yoy"]); self.assertAlmostEqual(o["shares_yoy_raw"], -0.9)
        self.assertIn("in a year (no split on file explains it; needs a filing check)", o["split_unresolved"])
        o = F.fundamentals(facts(COUNTS(13e6)))                                    # no weighted figure to confirm a buyback
        self.assertIsNone(o["shares_yoy"]); self.assertIn("no weighted average share figure", o["split_unresolved"])

    def test_large_issuance_confirmed_by_weighted_shares_is_kept(self):
        # cover count up 9.6x and weighted average shares up 4.6x: real issuance (ATER-like), scored on the raw change.
        # (D1: an exact 10x, below, is no longer read as issuance without restatement data)
        o = F.fundamentals(facts(COUNTS(1250e6), waso=(130e6, 600e6)))
        self.assertIsNone(o["split"]); self.assertIsNone(o["split_unresolved"]); self.assertAlmostEqual(o["shares_yoy"], 1250 / 130 - 1)

    def test_exact_split_ratio_without_restatement_data_is_unresolved(self):
        # D1 (finding 16): a count ratio within 2% of 2, 3, 4, 5 or 10 (or the inverse) with no earlier report of the
        # year-earlier weighted shares may be an untagged split: SPLIT_UNRESOLVED, never +100% dilution
        for new, waso, kind in ((260e6, None, "2-for-1 split"), (262e6, (130e6, 250e6), "2-for-1 split"),
                                (390e6, None, "3-for-1 split"), (1300e6, (130e6, 600e6), "10-for-1 split"),
                                (65e6, (130e6, 128e6), "1-for-2 reverse split"), (26e6, (130e6, 30e6), "1-for-5 reverse split")):
            with self.subTest(new=new):
                o = F.fundamentals(facts(COUNTS(new), waso=waso))
                self.assertIsNone(o["split"]); self.assertIsNone(o["shares_yoy"])
                self.assertIn(f"the ratio of a {kind}", o["split_unresolved"])
                self.assertIn("no filing restates the year-earlier weighted average shares", o["split_unresolved"])

    def test_near_split_ratio_outside_tolerance_or_with_restatement_data_is_dilution(self):
        o = F.fundamentals(facts(COUNTS(267e6), waso=(130e6, 250e6)))           # 2.05x: more than 2% off 2-for-1
        self.assertIsNone(o["split_unresolved"]); self.assertAlmostEqual(o["shares_yoy"], 267 / 130 - 1)
        # the latest filing reports the year-earlier weighted shares as first reported (no restatement): issuance
        o = F.fundamentals(facts(COUNTS(260e6), waso=(130e6, 250e6), first=130e6))
        self.assertIsNone(o["split"]); self.assertIsNone(o["split_unresolved"]); self.assertAlmostEqual(o["shares_yoy"], 1.0)

    def test_cover_jump_up_without_weighted_confirmation_is_unresolved(self):
        o = F.fundamentals(facts(COUNTS(1300e6), waso=(130e6, 140e6)))
        self.assertIsNone(o["shares_yoy"]); self.assertIn("+900.0%", o["split_unresolved"])

    def test_restatement_at_a_split_ratio_the_counts_do_not_show_is_unresolved(self):
        # the latest filing restates the year-earlier weighted shares 3x, but the cover counts moved only 7.7%
        o = F.fundamentals(facts(COUNTS(140e6), waso=(390e6, 420e6), first=130e6))
        self.assertIsNone(o["split"]); self.assertIsNone(o["shares_yoy"]); self.assertIn("restates", o["split_unresolved"])

    def test_real_issuance_at_a_split_like_ratio_is_dilution(self):
        o = F.fundamentals(facts(COUNTS(195e6), waso=(130e6, 190e6)))
        self.assertIsNone(o["split"]); self.assertAlmostEqual(o["shares_yoy"], 0.5)
        self.assertAlmostEqual(o["shares_yoy_weighted"], 190 / 130 - 1)

    def test_no_restated_data_no_inference(self):
        self.assertIsNone(F.fundamentals(facts(COUNTS(260e6)))["split"])

class TestScreenShares(unittest.TestCase):
    FU = dict(revenue_ttm=1e9, revenue_ttm_end="2026-09-30", revenue_q_end="2026-09-30", shares=1303e6, shares_date="2026-10-26")

    def test_split_explained_not_dilution(self):
        fu = dict(self.FU, shares_yoy=0.002, shares_yoy_raw=9.02, split=dict(ratio=10.0, date="2026-06-11", how="tagged"))
        y, basis, sp = B.share_change(fu)
        self.assertAlmostEqual(y, 0.002); self.assertIn("10-for-1 stock split on 2026-06-11", basis); self.assertEqual(sp["ratio"], 10.0)

    def test_stale_cover_count_has_no_weighted_fallback(self):
        # D1: a stale cover count gives no figure (it used to fall back to weighted average shares)
        fu = dict(self.FU, shares_date="2012-07-27", shares_yoy=-0.087, shares_yoy_weighted=0.13)
        y, basis, sp = B.share_change(fu)
        self.assertIsNone(y); self.assertTrue(basis.startswith("SHARES_STALE: ")); self.assertNotIn("weighted", basis); self.assertIsNone(sp)

    def test_split_unresolved_in_screen_and_score(self):
        from engine.scoring import score as SC
        why = "unexplained cover-page share count change -97.7% in a year (no split on file explains it; needs a filing check); no weighted average share figure to confirm it"
        fu = dict(self.FU, shares_date="2026-10-26", shares_to_date="2026-10-26", shares_yoy=None, shares_yoy_raw=-0.977, split_unresolved=why)
        y, basis, sp = B.share_change(fu)
        self.assertIsNone(y); self.assertEqual(basis, "SPLIT_UNRESOLVED: " + why); self.assertIsNone(sp)
        self.assertEqual(SC.share_dilution(fu), (None, "SPLIT_UNRESOLVED", why))
        pts, text = SC.dilution(dict(f=fu, contracts=None))
        self.assertIsNone(pts); self.assertIn("SPLIT_UNRESOLVED", text)

    def test_nothing_known(self):
        y, basis, sp = B.share_change(dict(self.FU, shares_date="2012-07-27", shares_yoy=0.0))
        self.assertEqual((y, sp), (None, None)); self.assertTrue(basis.startswith("SHARES_STALE: "))
        y, basis, sp = B.share_change(dict(self.FU, shares=None, shares_date=None))
        self.assertEqual((y, sp), (None, None)); self.assertTrue(basis.startswith("TAG_MISSING: "))

    def test_screen_reason(self):
        c = dict(flags=[], check_status="ok", _disclosed="yes", trend="growing", yoy_growth=0.6, backlog=dict(scope="total"),
                 backlog_to_revenue=0.9, next12m_coverage=None, shares_yoy=-0.008, split=dict(ratio=10.0, date="2026-06-11", how="tagged"))
        st, why = B.screen(c)
        self.assertEqual(st, "pass")
        self.assertIn("A 10-for-1 stock split on 2026-06-11 is not dilution: adjusted for it, shares changed -0.8% in a year.", why)   # one decimal (D1)

if __name__ == "__main__":
    unittest.main()
