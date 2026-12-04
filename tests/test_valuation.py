"""Run: python -m unittest discover -s tests -t ."""
import unittest
from engine.valuation.reverse import required
from engine.valuation.fundamentals import fundamentals

def fact(start, end, val, filed, form="10-Q", fp="Q3"):
    return dict(start=start, end=end, val=val, filed=filed, form=form, fp=fp)

class TestReverse(unittest.TestCase):
    def test_review_example(self):
        # Broadwind example from the Dec 2026 review: 5x at 20x P/E and 10% margin, no dilution
        r = required(57.57e6, 5, 20, 0.10)
        self.assertAlmostEqual(r["future_market_cap"] / 1e6, 287.85, places=1)
        self.assertAlmostEqual(r["net_profit"] / 1e6, 14.39, places=1)
        self.assertAlmostEqual(r["revenue"] / 1e6, 143.9, places=0)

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

if __name__ == "__main__":
    unittest.main()
