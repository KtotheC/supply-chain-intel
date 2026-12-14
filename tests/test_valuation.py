"""Run: python -m unittest discover -s tests -t ."""
import unittest
from engine.valuation.reverse import required
from engine.valuation.fundamentals import fundamentals

def fact(start, end, val, filed, form="10-Q", fp="Q3"):
    return dict(start=start, end=end, val=val, filed=filed, form=form, fp=fp)

class TestReverse(unittest.TestCase):
    def test_review_example(self):
        # a synthetic $50M company: 5x at 20x P/E and 10% margin, no dilution
        r = required(50e6, 5, 20, 0.10)
        self.assertAlmostEqual(r["future_market_cap"] / 1e6, 250.0, places=1)
        self.assertAlmostEqual(r["net_profit"] / 1e6, 12.5, places=1)
        self.assertAlmostEqual(r["revenue"] / 1e6, 125.0, places=0)

    def test_dilution(self):
        self.assertAlmostEqual(required(100e6, 2, 10, 0.1, dilution=0.5)["net_profit"], 30e6)

class TestFundamentals(unittest.TestCase):
    def facts(self, rows):
        return {"us-gaap": {"Revenues": {"units": {"USD": rows}}}}

    def test_ttm_and_growth(self):
        rows = [fact("2024-01-01", "2024-12-31", 100, "2025-03-01", "10-K", "FY"),
                fact("2024-01-01", "2024-09-30", 70, "2024-11-01"), fact("2025-01-01", "2025-09-30", 91, "2025-11-01"),
                fact("2023-01-01", "2023-12-31", 80, "2024-03-01", "10-K", "FY"), fact("2023-01-01", "2023-09-30", 55, "2023-11-01"),
                fact("2025-07-01", "2025-09-30", 35, "2025-11-01"), fact("2024-07-01", "2024-09-30", 25, "2024-11-01")]
        f = fundamentals(self.facts(rows))
        self.assertEqual(f["revenue_ttm"], 121)          # 100 + 91 - 70
        self.assertEqual(f["revenue_ttm_prior"], 95)     # 80 + 70 - 55
        self.assertAlmostEqual(f["revenue_q_yoy"], 0.4)
        self.assertAlmostEqual(f["revenue_ytd_yoy"], 0.3)

    def test_restated_after_divestiture(self):
        # annual figure includes a business later sold; prior-year YTD restated lower in the newer 10-Q
        rows = [fact("2024-01-01", "2024-12-31", 150, "2025-03-01", "10-K", "FY"),
                fact("2024-01-01", "2024-09-30", 110, "2024-11-01"), fact("2024-01-01", "2024-09-30", 40, "2025-11-01"),
                fact("2025-01-01", "2025-09-30", 58, "2025-11-01")]
        f = fundamentals(self.facts(rows))
        self.assertIsNone(f["revenue_ttm"])               # 150 + 58 - 40 would mix two bases
        self.assertTrue(f["revenue_restated"])
        self.assertAlmostEqual(f["revenue_ytd_yoy"], 0.45)


# ---------------------------------------------------------------- share dilution, one definition (D1)
import datetime
from engine.valuation import fundamentals as F
from engine.valuation import backlog as B
from engine.scoring import score as S

def cover(*rows):
    """dei cover-page counts: (count date, shares, filed, accession)."""
    return {"dei": {"EntityCommonStockSharesOutstanding": {"units": {"shares": [dict(end=e, val=v, filed=fl, accn=a, form="10-Q") for e, v, fl, a in rows]}}}}

def weighted(f, tag, rows):
    """us-gaap weighted average rows: (start, end, shares, filed, accession)."""
    f.setdefault("us-gaap", {})[tag] = {"units": {"shares": [dict(start=s0, end=e, val=v, filed=fl, accn=a, form="10-Q") for s0, e, v, fl, a in rows]}}
    return f

# Park Aerospace (CIK 76267) cover-page counts from its 10-Qs (SEC companyfacts, verified)
PKE_COVER = [("2025-07-09", 19855838, "2025-07-16", "0001437749-25-022825"), ("2025-10-07", 19905823, "2025-10-14", "0001437749-25-030897"),
             ("2026-07-07", 21751211, "2026-07-20", "0001437749-26-023883"), ("2026-10-05", 22031235, "2026-10-13", "0001437749-26-032567")]
TODAY = datetime.date(2026, 12, 12)

def pair(days, new=110.0, old=100.0):
    end = datetime.date(2026, 10, 31); start = end - datetime.timedelta(days=days)
    return cover((start.isoformat(), old * 1e6, start.isoformat(), "0000000001-25-000001"), (end.isoformat(), new * 1e6, "2026-11-05", "0000000001-26-000001"))

class TestShareDilution(unittest.TestCase):
    def test_share_change_pke(self):
        from tests.test_backlog import rec, paired
        f = weighted(cover(*PKE_COVER), "WeightedAverageNumberOfDilutedSharesOutstanding",
                     [("2025-06-02", "2025-08-31", 19986000, "2026-10-13", "0001437749-26-032567"),
                      ("2026-06-01", "2026-08-30", 21920000, "2026-10-13", "0001437749-26-032567")])
        fu = dict(F.fundamentals(f), revenue_ttm=1e8, revenue_ttm_end="2026-08-30", revenue_q_end="2026-08-30")
        self.assertAlmostEqual(fu["shares_yoy"], 0.106773, delta=1e-6)
        self.assertEqual((fu["shares_from"], fu["shares_from_date"], fu["shares_from_accn"]), (19905823, "2025-10-07", "0001437749-25-030897"))
        self.assertEqual((fu["shares_to"], fu["shares_to_date"], fu["shares_to_accn"]), (22031235, "2026-10-05", "0001437749-26-032567"))
        y, basis, sp = B.share_change(fu)
        self.assertAlmostEqual(y, 0.106773, delta=1e-6); self.assertIsNone(sp)
        self.assertEqual(basis, "cover-page shares outstanding 19,905,823 (2025-10-07) to 22,031,235 (2026-10-05)")
        sup = dict(name="PARK AEROSPACE CORP", tickers=["PKE"], parts=[], listing_status=dict(status="listed"))
        c = B.analyse(rec("76267", name="PARK AEROSPACE CORP", yoy=0.99, measures=[paired(6.4e7, growth=0.99)]), sup, fu, None, TODAY)
        c["screen"], c["screen_reasons"] = B.screen(c)
        self.assertIn("dilution", c["flags"]); self.assertEqual(c["screen"], "pass")      # the flag is informational
        self.assertIn("Shares outstanding rose 10.7% in a year (dilution).", c["screen_reasons"])
        for k in B.SHARE_KEYS: self.assertEqual(c[k], fu[k])
        self.assertAlmostEqual(c["shares_yoy_weighted_diluted"], 21920000 / 19986000 - 1)   # its own key and label
        md = B.render(dict(generated="2026-12-12", note=B.NOTE_LEAD + " x", criteria=B.CRITERIA, counts={"pass": 1, "watch": 0, "fail": 0},
                           records_date="d", companies=[c]), [], [])
        # R4 F9: the md line gives both cover dates and both accessions, as /backlog and backlog.json do
        self.assertIn("shares +10.7% y/y (cover-page shares outstanding 19,905,823 (2025-10-07, 0001437749-25-030897) to "
                      "22,031,235 (2026-10-05, 0001437749-26-032567))", md)
        self.assertIn("- Weighted average diluted shares +9.7% y/y (weighted average diluted shares, 2026-06-01 to 2026-08-30", md)
        self.assertEqual(S.share_dilution(fu)[0], y)                                        # the score reads the same figure

    def test_no_weighted_fallback(self):
        from tests.test_backlog import rec, paired
        f = cover(("2011-07-29", 1.0e8, "2011-08-03", "0000000002-11-000001"), ("2012-07-27", 1.0e8, "2012-08-01", "0000000002-12-000001"))
        rows = lambda tag_val: [("2025-06-29", "2025-09-27", 1.0e8, "2026-11-04", "0000000002-26-000009"),
                                ("2026-06-28", "2026-10-03", tag_val, "2026-11-04", "0000000002-26-000009")]
        weighted(f, "WeightedAverageNumberOfSharesOutstandingBasic", rows(1.13e8))
        weighted(f, "WeightedAverageNumberOfDilutedSharesOutstanding", rows(1.13e8))
        fu = dict(F.fundamentals(f), revenue_ttm=1e9, revenue_ttm_end="2026-10-03", revenue_q_end="2026-10-03")
        y, basis, sp = B.share_change(fu)
        self.assertIsNone(y); self.assertTrue(basis.startswith("SHARES_STALE: cover-page share count dated 2012-07-27"))
        c = B.analyse(rec("103", yoy=0.4, measures=[paired()]), dict(name="V", tickers=[], parts=[]), fu, None, TODAY)
        c["screen"], c["screen_reasons"] = B.screen(c)
        self.assertIsNone(c["shares_yoy"]); self.assertNotIn("dilution", c["flags"])
        self.assertAlmostEqual(c["shares_yoy_weighted_diluted"], 0.13)
        self.assertFalse(any("Shares outstanding rose" in r for r in c["screen_reasons"]))
        self.assertEqual(S.dilution(dict(f=fu, contracts=None))[0], None)

    def test_cover_pair_window_330_400(self):
        self.assertIsNone(F.fundamentals(pair(411))["shares_yoy"])                          # was kept by the old 300-430 window
        self.assertIsNone(F.fundamentals(pair(329))["shares_yoy"])
        for days in (330, 363, 371, 400):
            fu = F.fundamentals(pair(days))
            self.assertAlmostEqual(fu["shares_yoy"], 0.1, msg=days)
            self.assertEqual(S.share_dilution(fu)[0], B.share_change(fu)[0])
            p, why = S.dilution(dict(f=fu, contracts=None))
            self.assertEqual(p, 2); self.assertIn("shares +10.0% YoY", why)
        fu = F.fundamentals(pair(411))
        y, code, why = S.share_dilution(fu)
        self.assertEqual((y, code), (None, "TAG_MISSING")); self.assertIsNone(S.dilution(dict(f=fu, contracts=None))[0])
        self.assertEqual((fu["shares_to_date"], fu["shares_from_date"]), ("2026-10-31", None))
        # a figure built on the old window (dates 411 days apart) is not read as current either
        old = dict(shares_yoy=0.1, shares_from_date="2025-09-15", shares_to_date="2026-10-31", shares_date="2026-10-31")
        self.assertEqual(S.share_dilution(old)[:2], (None, "TAG_MISSING")); self.assertIsNone(B.share_change(old)[0])

    def test_score_recomputes_fundamentals_built_on_the_old_window(self):
        # discovered.json fundamentals from before D1 carry no shares_to_date: the score takes the cover pair from cached facts
        stored = dict(shares_yoy=0.1, shares=110e6, shares_date="2026-10-31", revenue_q_end="2026-09-30")
        from unittest import mock
        with mock.patch.object(S, "cached_companyfacts", return_value=pair(411)):
            f = S.current_share_fields(stored, "1")
        self.assertIsNone(f["shares_yoy"]); self.assertEqual(f["shares_to_date"], "2026-10-31"); self.assertEqual(f["revenue_q_end"], "2026-09-30")
        self.assertIsNone(S.dilution(dict(f=f, contracts=None))[0])
        with mock.patch.object(S, "cached_companyfacts", return_value=None):
            self.assertIs(S.current_share_fields(stored, "1"), stored)                          # nothing cached: as stored
        fresh = dict(F.fundamentals(pair(371)))
        self.assertIs(S.current_share_fields(fresh, "1"), fresh)                                # built with the new window: kept


if __name__ == "__main__":
    unittest.main()
