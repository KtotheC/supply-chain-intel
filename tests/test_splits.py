"""Stock splits in the share count change: tagged and inferred splits, reverse splits, stale counts. Offline.
Run: python -m unittest discover -s tests -t ."""
import datetime, unittest
from engine.valuation import fundamentals as F
from engine.valuation import backlog as B

def facts(counts, splits=(), waso=None):
    """counts: (end, shares, filed); splits: (date, ratio, filed); waso: (prior, current) weighted shares in one filing."""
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
        o = F.fundamentals(facts(COUNTS(391e6), waso=(130e6, 131e6)))
        self.assertEqual(o["split"], dict(ratio=3, date=None, how="inferred"))
        self.assertAlmostEqual(o["shares_yoy"], 391 / 390 - 1)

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

    def test_stale_cover_count_falls_back_to_weighted(self):
        fu = dict(self.FU, shares_date="2012-07-27", shares_yoy=-0.087, shares_yoy_weighted=0.13)
        y, basis, sp = B.share_change(fu)
        self.assertAlmostEqual(y, 0.13); self.assertIn("weighted average", basis); self.assertIsNone(sp)

    def test_nothing_known(self):
        self.assertEqual(B.share_change(dict(self.FU, shares_date="2012-07-27", shares_yoy=0.0)), (None, None, None))

    def test_screen_reason(self):
        c = dict(flags=[], check_status="ok", _disclosed="yes", trend="growing", yoy_growth=0.6, backlog=dict(scope="total"),
                 backlog_to_revenue=0.9, next12m_coverage=None, shares_yoy=-0.008, split=dict(ratio=10.0, date="2026-06-11", how="tagged"))
        st, why = B.screen(c)
        self.assertEqual(st, "pass")
        self.assertIn("A 10-for-1 stock split on 2026-06-11 is not dilution: adjusted for it, shares changed -1% in a year.", why)

if __name__ == "__main__":
    unittest.main()
