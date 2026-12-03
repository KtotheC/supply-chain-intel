"""Run: python -m unittest discover -s tests -t ."""
import unittest
from engine.extraction.classify_rules import classify

CASES = [
    # (passage from A's filing, name of B, expected type, expected confidence or None)
    ("We rely on TSMC to manufacture substantially all of our wafers.", "TSMC", "purchases_from", "high"),
    ("Our foundry partners include Taiwan Semiconductor and Samsung.", "Samsung", "purchases_from", "high"),
    ("We depend on a limited number of suppliers, including SK hynix, for HBM.", "SK hynix", "purchases_from", "high"),
    ("Our products are assembled and tested by Amkor in Korea.", "Amkor", "purchases_from", "high"),
    ("Hon Hai manufactures substantially all of our server boards.", "Hon Hai", "purchases_from", "high"),
    ("Vertiv accounted for 21% of our net sales in fiscal 2025.", "Vertiv", "supplies", "high"),
    ("Sales to Microsoft represented 26% of total revenues.", "Microsoft", "supplies", "high"),
    ("Approximately 18% of our revenue was derived from Amazon Web Services.", "Amazon Web Services", "supplies", "high"),
    ("Our customers include Microsoft, Google and Oracle.", "Google", "supplies", "high"),
    ("We entered into a power purchase agreement with Amazon for 1,920 MW.", "Amazon", "supplies", "high"),
    ("CoreWeave is our largest customer and accounts for most of our backlog.", "CoreWeave", "supplies", "high"),
    ("We received purchase orders from Eaton for medium-voltage switchgear.", "Eaton", "supplies", "high"),
    ("We compete with Vertiv, Schneider Electric and Eaton in thermal management.", "Vertiv", "competes_with", "high"),
    ("Our principal competitors include Micron and Samsung.", "Micron", "competes_with", "high"),
    ("We license our patented memory technology to Samsung under a cross-license.", "Samsung", "licenses_to", "high"),
    ("We received royalty revenue from Samsung of $12.3 million.", "Samsung", "licenses_to", "high"),
    ("We license certain software from Oracle.", "Oracle", "licenses_from", "high"),
    ("On March 3 we signed a memorandum of understanding with GE Vernova.", "GE Vernova", "contract_with", None),
    ("We formed a joint venture with Caterpillar to develop hydrogen gensets.", "Caterpillar", "partner", "high"),
    ("Microsoft announced new AI products during the quarter.", "Microsoft", "mentions", "low"),
]

class TestClassify(unittest.TestCase):
    def test_cases(self):
        fails = []
        for text, name, typ, conf in CASES:
            r = classify(text, name)
            if r["type"] != typ or (conf and r["confidence"] != conf):
                fails.append(f"{text!r}: got {r['type']}/{r['confidence']} {r['signals']}, want {typ}/{conf}")
        self.assertFalse(fails, "\n" + "\n".join(fails))

    def test_exposure_and_value(self):
        self.assertEqual(classify("Vertiv accounted for 21% of our net sales.", "Vertiv").get("exposure_pct"), 21.0)
        self.assertEqual(classify("Sales to Amazon represented 14.5% and 12% of total revenues.", "Amazon").get("exposure_pct"), 14.5)
        r = classify("We signed a supply agreement with Oracle valued at $1.2 billion.", "Oracle")
        self.assertEqual(r["type"], "supplies"); self.assertEqual(r.get("contract_value_usd"), 1.2e9)
        r = classify("Purchases from TSMC were 38% of our total purchases.", "TSMC")
        self.assertEqual(r["type"], "purchases_from"); self.assertEqual(r.get("purchase_share_pct"), 38.0)

if __name__ == "__main__":
    unittest.main()
