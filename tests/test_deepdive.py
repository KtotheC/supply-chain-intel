"""Tests for engine.valuation.deepdive: market values never reach the public copy; review status and verdicts. Offline."""
import json, os, tempfile, unittest
from unittest import mock
from engine import config
from engine.ingestion.market_data import licensing as L
from engine.valuation import deepdive as D

def dive(**kw):
    d = dict(ticker="ACM", name="Acme", cik="100",
             backlog_check=dict(measure="backlog", scope="total", value=1.4e9, as_of="2026-09-30", prior_value=1e9, prior_as_of="2025-09-30",
                                growth=0.4, growth_basis="same measure a year apart", url="https://www.sec.gov/x", quote="Backlog was $1.4 billion.",
                                matches_record=True, corrections=""),
             part_relevance=dict(relevance="core", summary="The segment makes the part.", evidence=[dict(quote="We make switchgear.", url="https://www.sec.gov/x", class_="verified")]),
             capacity=dict(bottleneck_view="Lead times are long.", signals=[]),
             fundamentals=dict(revenue_ttm=1e9, cash=1e8, total_debt=0, shares=1e7, notes=""),
             valuation=dict(price=50.0, price_date="2026-12-10", price_source="some site", market_cap=5e8, ev=4e8, peers="peers at 20x", sources=[]),
             risks=[dict(kind="cancellable", text="Orders can be cancelled.")],
             thesis="Backlog grew 40% on the same measure and the segment makes the mapped part.",
             valuation_view="looks_undervalued", valuation_reasoning="Market cap of $500M is a third of backlog.", open_questions=["Is the lead time durable?"])
    d.update(kw); return d

def review(**kw):
    r = dict(ticker="ACM", backlog_ok=True, backlog_issue="", relevance_ok=True, relevance_issue="", fundamentals_ok=True, fundamentals_issue="",
             valuation_ok=True, valuation_issue="P/E is 30x, not 20x.", reviewer_price=51.0, reviewer_price_date="2026-12-11", reviewer_price_source="another site",
             verdict_holds="partly", corrected_view="fair", corrections=[dict(field="valuation.pe_ttm", was="20", should_be="30"),
                                                                       dict(field="backlog_check.prior_value", was="1.0B", should_be="1.05B", url="https://www.sec.gov/y")],
             missed_risks=["Customer concentration.", "Trades at a premium to peers."], notes="")
    r.update(kw); return r

class TestDeepDive(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.p = mock.patch.object(config, "ROOT", self.d); self.p.start()
        self.q = mock.patch.object(config, "PRIVATE_DIR", os.path.join(self.d, "private"), create=True); self.q.start()
    def tearDown(self):
        self.p.stop(); self.q.stop()

    def test_public_copy_has_no_market_values(self):
        D.import_results([dict(ticker="ACM", dive=dive(), review=review())], date="2026-12-11")
        pub = open(D.path()).read() + open(D.report_path()).read()
        for s in ("50.0", "5e8", "500000000", "some site", "another site", "looks_undervalued", "Trades at a premium", "pe_ttm", "a third of backlog"):
            self.assertNotIn(s, pub, s)
        self.assertIn("Backlog grew 40%", pub)
        full = json.load(open(L.private_twin(D.path(), create=False)))["companies"][0]
        self.assertEqual(full["valuation"]["price"], 50.0); self.assertEqual(full["valuation"]["final_view"], "fair")
        self.assertIn("looks undervalued", open(L.private_twin(D.report_path(), create=False)).read())

    def test_public_text_mentioning_market_values_is_withheld(self):
        D.import_results([dict(ticker="ACM", dive=dive(thesis="At a market cap of $500M the stock looks cheap."), review=review())], date="2026-12-11")
        c = json.load(open(D.path()))["companies"][0]
        self.assertEqual(c["thesis"], D.WITHHELD)
        self.assertNotIn("$500M", open(D.path()).read())

    def test_filing_quotes_and_accounting_terms_stay_public(self):
        risks = [dict(kind="dilution", text="An offering added shares.", quote="at a price to the public of $50.00 per share", url="https://www.sec.gov/x"),
                 dict(kind="news", text="Press says it trades at 30x.", quote="trades at 30x earnings", url="https://news.example/x")]
        e = D.entry(dict(ticker="ACM", dive=dive(risks=risks, fundamentals=dict(notes="A tax valuation allowance was released; net debt is 1.0x EBITDA.")), review=None))
        pub = L.public_view(e)
        self.assertIn("$50.00 per share", pub["risks"][0]["quote"])
        self.assertEqual(pub["risks"][1]["text"], D.WITHHELD); self.assertEqual(pub["risks"][1]["quote"], D.WITHHELD)
        self.assertIn("valuation allowance", pub["fundamentals"]["notes"])

    def test_price_talk_anywhere_is_kept_out(self):
        d = dive(open_questions=["Why did the stock fall from about $61 (July offering) to about $19?", "What share of backlog is data center?"],
                 risks=[dict(kind="sentiment", text="The stock fell from a 2026 high of $88.12 to a 52-week low of $29.60.")],
                 capacity=dict(bottleneck_view="Lead times are long.", signals=[dict(kind="note", quote="Reliable close price (Benzinga $63.40 on Dec 4)", url="https://www.benzinga.com/x", class_="hypothesis")]))
        D.import_results([dict(ticker="ACM", dive=d, review=review(notes="A close of $131.75 on Dec 4 was found."))], date="2026-12-11")
        pub = open(D.path()).read() + open(D.report_path()).read()
        for s in ("$19", "$88.12", "$63.40", "$131.75", "Benzinga"): self.assertNotIn(s, pub, s)
        c = json.load(open(D.path()))["companies"][0]
        self.assertEqual(c["open_questions"], ["What share of backlog is data center?"]); self.assertGreaterEqual(c["withheld_count"], 4)
        full = json.load(open(L.private_twin(D.path(), create=False)))["companies"][0]
        self.assertIn("$88.12", full["risks"][0]["text"]); self.assertEqual(len(full["open_questions"]), 2)

    def test_review_status_and_correction_split(self):
        e = D.entry(dict(ticker="ACM", dive=dive(), review=review(backlog_ok=False, backlog_issue="Prior figure is 1.05B.")))
        self.assertEqual(e["review"]["status"], "corrected")
        self.assertEqual([c["field"] for c in e["review"]["corrections"]], ["backlog_check.prior_value"])
        self.assertEqual([c["field"] for c in e["valuation"]["review"]["corrections"]], ["valuation.pe_ttm"])
        self.assertEqual(L.public_view(e)["review"]["missed_risks"], ["Customer concentration."])
        self.assertEqual(D.entry(dict(ticker="ACM", dive=dive(), review=None))["review"]["status"], "not_reviewed")

    def test_import_merges_by_ticker(self):
        D.import_results([dict(ticker="ACM", dive=dive(), review=review())], date="2026-12-10")
        D.import_results([dict(ticker="BBB", dive=dive(ticker="BBB", name="Bee"), review=review(ticker="BBB"))], date="2026-12-11")
        full = D.load()
        self.assertEqual([c["ticker"] for c in full["companies"]], ["ACM", "BBB"])
        self.assertTrue(all("valuation" in c for c in full["companies"]))

    def test_screen_flags_and_share_change_come_from_backlog(self):
        """The deep dive's screen, flags and share sentence are backlog.json's (backlog.share_change, one definition): a stale
        dilution flag from the import is dropped, both cover-page counts are named with their dates and accessions."""
        D.import_results([dict(ticker="ACM", dive=dive(), review=review()),
                          dict(ticker="BBB", dive=dive(ticker="BBB", name="Bee", cik="200"), review=review(ticker="BBB"))],
                         jobs=dict(ACM=dict(screen_entry=dict(screen="pass", flags=["cancellable", "dilution"])),
                                   BBB=dict(screen_entry=dict(screen="pass", flags=["dilution"]))), date="2026-12-11")
        bl = dict(companies=[
            dict(cik="100", tickers=["ACM"], screen="pass", flags=["cancellable"], shares_yoy=0.02, split=dict(ratio=4.0, date="2031-02-03"),
                 shares_basis="cover-page shares outstanding 1,000,000 (2030-05-01) to 4,080,000 (2031-05-01), adjusted for a 4-for-1 stock split on 2031-02-03",
                 shares_from=1000000, shares_from_date="2030-05-01", shares_from_accn="0000000100-30-000001",
                 shares_to=4080000, shares_to_date="2031-05-01", shares_to_accn="0000000100-31-000002"),
            dict(cik="0000000200", tickers=["BBB"], screen="watch", flags=["dilution"], shares_yoy=0.25, split=None,
                 shares_basis="cover-page shares outstanding 2,000,000 (2030-06-01) to 2,500,000 (2031-06-01)",
                 shares_from=2000000, shares_from_date="2030-06-01", shares_from_accn="0000000200-30-000003",
                 shares_to=2500000, shares_to_date="2031-06-01", shares_to_accn="0000000200-31-000004")])
        d, missing = D.sync_backlog(D.load(), bl)
        self.assertEqual(missing, [])
        a, b = d["companies"]
        self.assertEqual((a["screen"], a["screen_flags"]), ("pass", ["cancellable"]))      # the stale dilution flag is gone
        self.assertEqual((b["screen"], b["screen_flags"]), ("watch", ["dilution"]))
        self.assertEqual((a["shares_from_accn"], a["shares_to"], a["split"]["ratio"]), ("0000000100-30-000001", 4080000, 4.0))
        self.assertIn("+2.0% in a year (calculated from SEC cover pages: 1,000,000 (2030-05-01, 0000000100-30-000001) to "
                      "4,080,000 (2031-05-01, 0000000100-31-000002), adjusted for a 4-for-1 stock split on 2031-02-03)", a["shares_note"])
        self.assertIn("the split is not dilution", a["shares_note"]); self.assertNotIn("flagged as dilution", a["shares_note"])
        self.assertIn("+25.0% in a year", b["shares_note"]); self.assertIn("flagged as dilution", b["shares_note"])
        D.write(d)
        md = open(D.report_path()).read()
        self.assertIn("**Shares** (calculated, the backlog screen's share change): Shares outstanding +25.0% in a year", md)
        pub = json.load(open(D.path()))["companies"][1]
        self.assertEqual((pub["shares_from"], pub["shares_to_accn"], pub["screen_flags"]), (2000000, "0000000200-31-000004", ["dilution"]))
        unknown = D.sync_backlog(D.load(), dict(companies=[dict(cik="100", flags=[], screen="watch", shares_yoy=None,
                                                                shares_basis="SHARES_STALE: the count is old")]))[0]["companies"][0]
        self.assertEqual(unknown["shares_note"], "No share-change figure (SHARES_STALE: the count is old).")

if __name__ == "__main__":
    unittest.main()
