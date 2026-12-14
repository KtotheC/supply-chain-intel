"""Cover-page share counts per class (finding 13 of the D1 round-4 review): a filer that gives its cover count only per
share class has no current undimensioned dei:EntityCommonStockSharesOutstanding in company facts, so the counts are read
from the cover pages (engine.ingestion.sec.cover.share_counts) and the equity classes summed. The fixtures are slices of
the real SEC files (tests/fixtures/shares: the share tags of company facts and the cover pages' share rows)."""
import json, os, unittest

from engine.ingestion.sec import cover as CV
from engine.valuation import backlog as B, fundamentals as F
from engine.scoring.score import share_dilution

FIX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures", "shares")

def load(cik):
    with open(os.path.join(FIX, f"CIK{int(cik):010d}.json")) as fh: d = json.load(fh)
    pages = d["pages"]
    return d["facts"], (lambda url: pages.get(url, "").encode())

VSH, USAR, PKE, VPG, ALOY, BRK = "103730", "1970622", "76267", "1487952", "1567900", "1067983"


class TestCoverPageCounts(unittest.TestCase):
    def test_vishay_sums_common_and_class_b(self):
        # Vishay tags its cover count per class (common and Class B): the undimensioned count in company facts is from 2012
        f, get = load(VSH)
        stale = F.cover_change(f)
        self.assertEqual(stale["shares_date"], "2012-07-27")
        self.assertTrue(F.stale_cover_fact(f))
        o = F.cover_change(f, VSH, get)
        self.assertEqual((o["shares_from"], o["shares_from_date"], o["shares_from_accn"]), (135588395, "2025-11-03", "0000103730-25-000067"))
        self.assertEqual((o["shares_to"], o["shares_to_date"], o["shares_to_accn"]), (153384475, "2026-11-02", "0000103730-26-000080"))
        self.assertAlmostEqual(o["shares_yoy"], 153384475 / 135588395 - 1)
        self.assertAlmostEqual(round(o["shares_yoy"], 3), 0.131)                # the July 2026 offering of 17.25M shares
        self.assertIn("Class B Common Stock", o["shares_count_basis"])
        self.assertIn("0000103730-26-000080", o["shares_count_basis"])
        self.assertIn("stale (latest 2012-07-27", o["shares_count_basis"])
        y, code, _ = share_dilution(o)
        self.assertEqual((round(y, 3), code), (0.131, None))
        self.assertEqual(share_dilution(dict(stale, revenue_ttm_end="2026-10-03"))[1], "SHARES_STALE")
        fu = F.fundamentals(f, cik=VSH, get=get)
        c, basis, _ = B.share_change(fu)
        self.assertAlmostEqual(c, o["shares_yoy"])
        self.assertIn("135,588,395 (2025-11-03) to 153,384,475 (2026-11-02)", basis)

    def test_usa_rare_earth_counts_common_and_leaves_out_the_preferred(self):
        f, get = load(USAR)
        o = F.cover_change(f, USAR, get)
        self.assertEqual((o["shares_from"], o["shares_from_date"], o["shares_from_accn"]), (132638561, "2025-10-31", "0001970622-25-000074"))
        self.assertEqual((o["shares_to"], o["shares_to_date"], o["shares_to_accn"]), (375319930, "2026-11-06", "0001970622-26-000072"))
        self.assertAlmostEqual(round(o["shares_yoy"], 3), 1.830)
        self.assertIn("left out: Series A Cumulative Convertible Preferred Stock", o["shares_count_basis"])
        self.assertIsNone(share_dilution(o)[1])
        rec = dict(shares_yoy=o["shares_yoy"], **{k: o[k] for k in B.SHARE_KEYS}, shares_count_basis=o["shares_count_basis"])
        self.assertIn("flagged as dilution", B.share_text(rec))

    def test_park_keeps_its_undimensioned_pair(self):
        # PKE tags the undimensioned count on every cover page: nothing is read from the pages, the figure stays +10.7%
        f, get = load(PKE)
        seen = []
        o = F.cover_change(f, PKE, lambda u: seen.append(u) or get(u))
        self.assertEqual(seen, [])
        self.assertEqual(o, F.cover_change(f))
        self.assertIsNone(o["shares_count_basis"])
        self.assertEqual((o["shares_from"], o["shares_from_date"], o["shares_from_accn"]), (19905823, "2025-10-07", "0001437749-25-030897"))
        self.assertEqual((o["shares_to"], o["shares_to_date"], o["shares_to_accn"]), (22031235, "2026-10-05", "0001437749-26-032567"))
        self.assertAlmostEqual(round(o["shares_yoy"], 3), 0.107)
        rec = dict(shares_yoy=o["shares_yoy"], shares_basis="x", **{k: o[k] for k in B.SHARE_KEYS})
        t = B.share_pair_text(rec)
        self.assertIn("19,905,823 (2025-10-07, 0001437749-25-030897) to 22,031,235 (2026-10-05, 0001437749-26-032567)", t)

    def test_a_sum_of_two_classes_is_not_set_against_one_count(self):
        # Vishay Precision's 2025 cover gives one count; its 2026 covers give Class A and Class B: not like with like
        f, get = load(VPG)
        o = F.cover_change(f, VPG, get)
        self.assertIsNone(o["shares_yoy"])
        self.assertEqual(o["shares_to_date"], "2026-11-04")
        self.assertIn("no comparable count a year earlier", o["shares_count_basis"])
        y, code, _ = share_dilution(o)
        self.assertEqual((y, code), (None, "TAG_MISSING"))
        self.assertIn("no comparable count", B.share_change(dict(o))[1])

    def test_a_registration_statement_count_gives_way_to_the_latest_periodic_report(self):
        # ALOY's newest undimensioned count is from a filing that is not a periodic report, with no count a year before it
        f, get = load(ALOY)
        self.assertIsNone(F.cover_change(f)["shares_from"])
        o = F.cover_change(f, ALOY, get)
        self.assertEqual((o["shares_to_date"], o["shares_to_accn"]), ("2026-11-08", "0001628280-26-073547"))
        self.assertEqual((o["shares_from_date"], o["shares_from_accn"]), ("2025-10-15", "0001437749-25-031175"))
        self.assertIn("has no count a year before it", o["shares_count_basis"])

    def test_us_gaap_count_only_when_no_cover_count(self):
        f, get = load(VSH)
        f = json.loads(json.dumps(f))
        f["us-gaap"]["CommonStockSharesOutstanding"] = {"units": {"shares": [
            dict(end="2025-09-27", val=135.5e6, accn="0000103730-25-000067", form="10-Q", filed="2025-11-05"),
            dict(end="2026-10-03", val=153.3e6, accn="0000103730-26-000080", form="10-Q", filed="2026-11-04")]}}
        o = F.cover_change(f, VSH, lambda url: b"")
        self.assertEqual((o["shares_to"], o["shares_to_date"]), (153.3e6, "2026-10-03"))
        self.assertIn("us-gaap CommonStockSharesOutstanding", o["shares_count_basis"])
        # the basis names the counts it used: balance-sheet counts, never "cover-page shares outstanding" (round-5 low, NVMI)
        basis = B.share_change(dict(o))[1]
        self.assertTrue(basis.startswith("balance-sheet shares outstanding (us-gaap) 135,500,000 (2025-09-27) to 153,300,000 (2026-10-03)"), basis)
        self.assertNotIn("cover-page shares outstanding", basis)
        self.assertTrue(B.share_pair_text(dict(o)).startswith("balance-sheet shares outstanding (us-gaap)"))
        self.assertIn("calculated from SEC balance-sheet counts (us-gaap)", B.share_text(dict(o)))
        self.assertEqual(F.cover_change(f, VSH, get)["shares_to"], 153384475)         # a cover count, when there is one


class TestShareClassesCompare(unittest.TestCase):
    """Two classes of common stock on one cover page are added only as a filing says they compare (round-5 finding F-B:
    Berkshire's Class A converts into 1,500 Class B shares, so adding the two cover counts made BRK-B's change +2.25%)."""

    def test_berkshire_counts_class_a_at_its_conversion_ratio(self):
        # real cover counts: 10-Q 0001193125-26-452412 (Class A 480,476; Class B 1,403,805,594) and 10-Q 0001193125-25-261548
        f, get = load(BRK)
        o = F.cover_change(f, BRK, get)
        self.assertEqual((o["shares_to"], o["shares_to_date"], o["shares_to_accn"]), (480476 * 1500 + 1403805594, "2026-10-28", "0001193125-26-452412"))
        self.assertEqual((o["shares_from_date"], o["shares_from_accn"]), ("2025-10-20", "0001193125-25-261548"))
        self.assertAlmostEqual(round(o["shares_yoy"], 4), -0.0152)          # not the +2.25% of the plain sum
        self.assertIn("each Class A share counted as 1,500 Class B shares", o["shares_count_basis"])
        self.assertIn("as 10-Q 0001193125-26-452412 states: \"Each share of Class A common stock is convertible", o["shares_count_basis"])
        self.assertNotIn("sum of the classes", o["shares_count_basis"])
        c, basis, _ = B.share_change(dict(o))
        self.assertAlmostEqual(c, o["shares_yoy"])
        self.assertTrue(basis.startswith("cover-page shares outstanding in Class B equivalents 2,157,335,139 (2025-10-20) to 2,124,519,594 (2026-10-28)"))

    def test_a_two_class_fixture_at_one_to_1500(self):
        counts = [("Common Class A", 1000.0), ("Common Class B", 3000000.0)]
        terms = CV.conversion_terms("Each share of Class A common stock is convertible, at the option of the holder, into 1,500 shares of "
                                    "Class B common stock. Class B common stock is not convertible into Class A common stock.")
        self.assertEqual([(t["from"], t["to"], t["ratio"]) for t in terms], [("A", "B", 1500.0)])
        e = CV.class_equivalents(counts, terms)
        self.assertEqual((e["val"], e["target"]), (1000 * 1500 + 3000000, "B"))
        self.assertIsNone(CV.class_equivalents(counts, []))                    # no stated terms: never a plain sum

    def test_vishay_adds_its_classes_one_for_one(self):
        f, get = load(VSH)
        o = F.cover_change(f, VSH, get)
        self.assertIn("Class B converts one-for-one into common stock", o["shares_count_basis"])
        self.assertIn("10-K 0000103730-26-000019", o["shares_count_basis"])   # the 10-Q does not repeat the terms

    def test_no_stated_terms_gives_no_change(self):
        f, get = load(BRK)
        o = F.cover_change(f, BRK, lambda u: b"" if u.endswith("brka-20260930.htm") else get(u))
        self.assertIsNone(o["shares_yoy"])
        self.assertIn("the classes are not added", o["shares_count_basis"])
        self.assertEqual(share_dilution(o)[1], "TAG_MISSING")
        self.assertIn("the classes are not added", B.share_change(dict(o))[1])

    def test_terms_read_from_real_filing_sentences(self):
        cases = [
            ("The Class B common stock is convertible, at the option of the holder, into common stock on a share for share basis.", ("B", "COMMON", 1.0)),
            ("Class B shares are convertible on a one - for- one basis at any time into shares of common stock.", ("B", "COMMON", 1.0)),
            ("Each share of Class A common stock is entitled to one vote, and each share of Class B common stock is entitled to twenty votes and "
             "is convertible at any time into one share of Class A common stock.", ("B", "A", 1.0)),
            ("1,002,848 unissued shares of Class A common stock at each of December 31, 2024 and 2023 are reserved for the share-for-share "
             "conversion rights of the Class B common stock.", ("B", "A", 1.0)),
            ("Each Class B Ordinary Share is convertible into one Class A Ordinary Share at the option of the holder of Class B Ordinary "
             "Shares at any time.", ("B", "A", 1.0))]
        for text, want in cases:
            t = [x for x in CV.conversion_terms(text) if not x.get("equal")]
            self.assertEqual([(x["from"], x["to"], x["ratio"]) for x in t], [want], text)
        eq = CV.conversion_terms("The Company has two classes of common stock that are virtually identical in all economic respects except voting rights.")
        self.assertTrue(eq and eq[0].get("equal"))
        self.assertEqual(CV.class_equivalents([("Heico Common Stock", 10.0), ("Common Class A", 5.0)], eq)["val"], 15.0)
        # an operating company's units exchanged one-for-one for Class A stock say nothing about the Class B stock
        self.assertEqual(CV.conversion_terms("Holders may require redemption of Opco LLC Interests in exchange for shares of Class A common "
                                             "stock on a one-for-one basis, and their Class B common stock is convertible into Class A."), [])


class TestParseShareCounts(unittest.TestCase):
    ROW = ("<tr class=\"{c}\"><td class=\"pl\"><a onclick=\"Show.showAR( this, '{ref}', window );\">{label}</a></td>"
           "<td class=\"text\">&#160;</td><td class=\"nump\">{val}</td></tr>")
    HEAD = ('<table class="report"><tr><th class="tl" colspan="1" rowspan="2"><div><strong>Cover - shares</strong></div></th>'
            '<th class="th" colspan="1">9 Months Ended</th><th class="th" colspan="1"></th></tr>'
            '<tr><th class="th"><div>Sep. 30, 2026</div></th><th class="th"><div>Nov. 06, 2026</div></th></tr>'
            '<tr class="ro"><td class="pl"><a onclick="Show.showAR( this, \'defref_dei_DocumentType\', window );">Document Type</a></td>'
            '<td class="text">10-Q</td><td class="text">&#160;</td></tr>')

    def page(self, *blocks):
        rows = []
        for member, axis, val in blocks:
            if member:
                el = "x_" + "".join(ch for ch in member if ch.isalnum())
                rows.append(self.ROW.format(c="rh", ref=f"defref_{axis}={el}", label=member, val=""))
            rows.append(self.ROW.format(c="ro", ref="defref_dei_EntityCommonStockSharesOutstanding", label="Entity Common Stock, Shares Outstanding", val=val))
        return (self.HEAD + "".join(rows) + "</table>").encode()

    def test_classes_dates_and_left_out(self):
        p = CV.parse_share_counts(self.page(("Common Class A {Member]", "us-gaap_StatementClassOfStockAxis", "1,000"),
                                            ("Class B", "us-gaap_StatementClassOfStockAxis", "200"),
                                            ("Series A Preferred Stock [Member]", "us-gaap_StatementClassOfStockAxis", "50"),
                                            ("Other Registrant LLC [Member]", "dei_LegalEntityAxis", "7")))
        self.assertEqual(p["document_type"], "10-Q")
        self.assertEqual([c["date"] for c in p["counts"]], ["2026-11-06"] * 4)
        self.assertEqual([c["security_type"] for c in p["counts"]], ["common", "common", "preferred", "unknown"])
        s = CV.summed_count(p)
        self.assertEqual((s["val"], s["date"], s["classes"]), (1200, "2026-11-06", ["Common Class A", "Class B"]))
        self.assertEqual(len(s["left_out"]), 2)

    def test_one_undimensioned_count(self):
        s = CV.summed_count(CV.parse_share_counts(self.page((None, None, "22,031,235"))))
        self.assertEqual((s["val"], s["date"], s["classes"]), (22031235, "2026-11-06", []))

    def test_not_a_cover_page(self):
        self.assertIsNone(CV.parse_share_counts(b"<html>no cover</html>"))
        self.assertIsNone(CV.summed_count(None))


if __name__ == "__main__":
    unittest.main()
