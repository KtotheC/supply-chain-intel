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
        # "supply agreement with B" does not say who supplies whom
        self.assertEqual(r["type"], "contract_with"); self.assertEqual(r.get("contract_value_usd"), 1.2e9)
        r = classify("Purchases from TSMC were 38% of our total purchases.", "TSMC")
        self.assertEqual(r["type"], "purchases_from"); self.assertEqual(r.get("purchase_share_pct"), 38.0)

class TestFromRealFilings(unittest.TestCase):
    """Cases found wrong in the first full run, 2026-12-04."""
    def test_respectively_lists(self):
        t = "In 2025, 2024 and 2023 , Microsoft accounted for 28.8%, 43.7% and 46.6% of our revenue, respectively, and in 2024, Oracle accounted for 12.4% of our revenue."
        self.assertEqual(classify(t, "Microsoft").get("exposure_pct"), 28.8)
        self.assertEqual(classify(t, "Oracle").get("exposure_pct"), 12.4)
        t = "Best Buy and Amazon, two of our key channel partners, accounted for 18% and 14% of our revenue, respectively, in fiscal 2026."
        self.assertEqual(classify(t, "Amazon").get("exposure_pct"), 14.0)
        self.assertEqual(classify(t, "Best Buy").get("exposure_pct"), 18.0)
        t = "In the fiscal year ended September 30, 2024, our three largest customers, Pilatus, Textron and Honeywell accounted for 23%, 7% and 7% of total revenue, respectively."
        self.assertEqual(classify(t, "Pilatus").get("exposure_pct"), 23.0)

    def test_combined_and_threshold(self):
        t = "For 2025, two customers with individual sales over 10%, Lam Research and Applied Materials, accounted for a combined 76% of total sales."
        r = classify(t, "Lam Research")
        self.assertIsNone(r.get("exposure_pct")); self.assertEqual(r.get("combined_exposure_pct"), 76.0)
        r = classify("Sales to GE Vernova represented greater than 10% of our consolidated revenues for the years ended December 31, 2025 and 2024.", "GE Vernova")
        self.assertEqual(r.get("exposure_pct"), 10.0); self.assertEqual(r.get("exposure_qualifier"), "more_than")
        r = classify("We recognized an aggregate of approximately 67% of our revenue from our top customer, Microsoft, for the year ended December 31, 2025.", "Microsoft")
        self.assertEqual(r["type"], "supplies"); self.assertEqual(r.get("exposure_pct"), 67.0)

    def test_wrong_contexts_go_to_review(self):
        for t, name in [
            ("On August 11, 2026, Netlist filed a similar complaint with the USITC against Micron and certain downstream customers, including the Company.", "Micron"),
            ("While at NRG Energy, he built multiple revenue streams and represented approximately 40% of new revenue of NRG Energy Home division.", "NRG Energy"),
            ("On August 14, 2025, the Company sold its automotive ethernet business to Infineon Technologies AG for $2.5 billion.", "Infineon Technologies"),
            ("He has over 20 years of business and strategic leadership experience in multinational companies, mainly at automotive suppliers such as Infineon Technologies and Robert Bosch.", "Infineon Technologies"),
            ("Broadcom, Dell, Google, HPE, Meta, Microsoft, Oracle, Red Hat have signed on as founding members.", "Oracle"),
        ]:
            self.assertNotEqual(classify(t, name)["confidence"], "high", t)
        r = classify("Our results remain highly dependent on CoreWeave's continued performance of its obligations under our license agreements and its ongoing demand for our data center capacity.", "CoreWeave")
        self.assertNotEqual(r["type"], "purchases_from")
        r = classify("We will begin site preparation for prospective customers such as Meta, Equinix and Switch.", "Equinix")
        self.assertNotEqual(r["confidence"], "high")

class TestSecondPass(unittest.TestCase):
    def test_cases(self):
        cases = [
            ("Product purchases from TD Synnex Corporation, Ingram Micro, Inc., and Microsoft Corporation accounted for approximately 25%, 21%, and 13%, respectively, of our total product purchases in 2025.", "Microsoft Corporation", "purchases_from"),
            ("In return, we undertook to purchase from Ajinomoto substantially all our commercial needs for PGLG.", "Ajinomoto", "purchases_from"),
            ("On June 28, 2021, the Company amended the terms of its hosting agreement with Google.", "Google", "contract_with"),
        ]
        for t, name, typ in cases:
            self.assertEqual(classify(t, name)["type"], typ, t)
        r = classify(cases[0][0], "Microsoft Corporation"); self.assertEqual(r.get("purchase_share_pct"), 13.0)
        for t, name in [
            ("Most of our competitors rely on third-party foundries, such as TSMC or Samsung, for the manufacture of their products.", "Samsung"),
            ("The competitive landscape falls into two categories, (1) other third party UCaaS platform vendors, such as Cisco, Mitel, Microsoft, Ooma.", "Microsoft"),
            ("Actuals will depend on hyperscaler adoption (NVIDIA, AMD, Amazon, etc.) and supply-chain maturation.", "Amazon"),
        ]:
            r = classify(t, name)
            self.assertFalse(r["type"] == "purchases_from" and r["confidence"] == "high", (t, r))
        r = classify("RECENT CUSTOMER WINS ~10% of revenue backlog driven by financial services customers. Caterpillar deploys with us.", "Caterpillar")
        self.assertIsNone(r.get("exposure_pct"))

if __name__ == "__main__":
    unittest.main()


class TestCommitment(unittest.TestCase):
    """Corrections from the research review of the small-company list (Dec 2026)."""
    def test_prospective_customer_is_not_confirmed(self):
        c = classify("Although we view industrial robotics manufacturers and system integrators such as Fanuc, Honeywell and "
                     "Rockwell Automation as potential target customers and/or channel partners, we also recognize that these "
                     "companies may emerge as competitors.", "Honeywell")
        self.assertNotEqual(c["confidence"], "high")
        self.assertIn(c["confidence"], ("low",))

    def test_third_party_deal(self):
        c = classify("Microsoft most prominently signed an agreement with Constellation Energy to restart a reactor.", "Microsoft")
        self.assertEqual(c["confidence"], "low")
        self.assertIn("context:third_party", c["signals"])

    def test_segment_share_is_not_revenue_share(self):
        c = classify("For the year ended December 31, 2024, Samsung Display represented 14.7% of net sales from our "
                     "standard products business.", "Samsung Display")
        self.assertEqual(c["type"], "supplies")
        self.assertEqual(c.get("exposure_basis"), "segment")
        self.assertNotEqual(c.get("commitment"), "material_customer")

    def test_levels(self):
        cases = [
            ("Supplier agrees to reserve the Product capacity listed in Table A for Lumentum.", "Lumentum", "capacity_reservation"),
            ("We entered into a Master Development and Supply Agreement with Coherent for an initial term of three (3) years.", "Coherent", "supply_agreement"),
            ("Sales to GE Vernova represented 23% of our consolidated revenues for the year.", "GE Vernova", "material_customer"),
            ("We signed a global partnership agreement with Vertiv for the sale and distribution of our products.", "Vertiv", "distribution"),
            ("We expect to make investments to support contracted demand from CoreWeave and other customers.", "CoreWeave", "prospective"),
        ]
        cases += [("We expect to make investments to support contracted demand from CoreWeave and other neocloud customers.", "CoreWeave", "contracted")]
        cases = [c for c in cases if c[2] != "prospective"] + [
            ("We signed a non-binding memorandum of understanding with Oklo to supply fuel.", "Oklo", "prospective"),
            ("The Vertiv Agreement also provides the basis for the negotiation of a definitive supply agreement between us and Vertiv.", "Vertiv", "prospective"),
            ("We agreed to provide Vertiv with reasonable discounts for purchases of significant volumes of our chillers, and Vertiv agreed to use commercially reasonable efforts to assist us.", "Vertiv", "distribution")]
        for text, name, level in cases:
            with self.subTest(name=name):
                c = classify(text, name)
                self.assertNotEqual(c["confidence"], "low", (c, text))
                self.assertEqual(c.get("commitment"), level, (c, text))

    def test_buyer_named_in_contract(self):
        c = classify("WHEREAS, Supplier supplies indium phosphide substrates which Lumentum would like to purchase.", "Lumentum")
        self.assertEqual(c["type"], "supplies")
        c = classify("Supplier agrees to reserve the Product capacity listed in Table A for Lumentum.", "Lumentum")
        self.assertEqual((c["type"], c.get("commitment")), ("supplies", "capacity_reservation"))
