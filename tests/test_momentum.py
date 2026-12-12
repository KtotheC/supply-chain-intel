"""engine.valuation.momentum: the private "are we late on the move?" file. Synthetic data only."""
import json, os, tempfile, unittest
from unittest import mock
from engine import config
from engine.valuation import momentum as M

RUN = dict(
    results=[
        dict(ticker="AAA", price=10.0, price_date="2026-12-01", high_52w=20.0, pct_from_high=-0.5, change_1y=0.3, change_1y_basis="from 7.7",
             inflection=dict(date="2026-05-01 (Q1 release)", event="backlog doubled", price_before=12.0, change_since=-0.167),
             valuation_now="10x", valuation_history="avg 15x", consensus="2 analysts", backlog_vs_consensus="below", market_awareness="little",
             verdict="mid", reasoning="r", sources=[dict(url="https://example.com/a", date="2026-12-01", says="close 10")]),
        dict(ticker="BBB", price=50.0, price_date="2026-07-01", change_1y=1.0, inflection=dict(date="2026-01-01", event="e"),
             valuation_now="", valuation_history="", consensus="", backlog_vs_consensus="", market_awareness="", verdict="late", reasoning="", sources=[]),
    ],
    checks=[dict(ticker="AAA", status="corrected", verdict="mid", reason="holds", corrections=[dict(field="price", old="10", new="unconfirmed", why="one source")])],
    critic=dict(final=[dict(ticker="AAA", verdict="early", confidence="low", one_line="Fell while backlog rose."),
                       dict(ticker="BBB", verdict="nonsense", confidence="very", one_line="x")],
                resolved=[dict(ticker="AAA", field="price", value="9.8", sources="s", effect="none")],
                inconsistencies=[dict(tickers="AAA", issue="i", fix="f")], overall="Not late."))


class Build(unittest.TestCase):
    def test_final_review_sets_the_call_and_bad_values_fall_back(self):
        d = M.build(RUN, names={"AAA": "Alpha Inc"}, date="2026-12-12")
        a = next(c for c in d["companies"] if c["ticker"] == "AAA")
        b = next(c for c in d["companies"] if c["ticker"] == "BBB")
        self.assertEqual((a["call"], a["first_call"], a["check_call"], a["confidence"]), ("early", "mid", "mid", "low"))
        self.assertEqual(a["name"], "Alpha Inc")
        self.assertEqual((b["call"], b["confidence"]), ("unclear", "low"))       # an unknown verdict or confidence is not passed through
        self.assertEqual(d["counts"]["early"], 1)
        self.assertEqual(d["overall"], "Not late.")
        self.assertEqual(a["resolved"][0]["value"], "9.8")

    def test_numbers_carry_a_status(self):
        d = M.build(RUN, names={}, date="2026-12-12")
        a = next(c for c in d["companies"] if c["ticker"] == "AAA")
        b = next(c for c in d["companies"] if c["ticker"] == "BBB")
        self.assertEqual(a["price"], dict(value=10.0, status="unconfirmed", note="", date="2026-12-01"))
        self.assertEqual(b["price"]["status"], "not_rechecked")                # no check ran for BBB
        self.assertEqual(a["since"]["value"], -0.167)
        self.assertEqual(a["since"]["date"], "2026-05-01 (Q1 release)")

    def test_notes_override_numbers_call_and_history(self):
        notes = dict(as_of="2026-12-12", overall="Mostly not late.", companies=dict(BBB=dict(
            call="unclear", confidence="moderate", since_date="2026-02-02",
            numbers=dict(price=dict(value=30.0, date="2026-12-02", status="corrected", note="stale price replaced"), since=dict(value=None, status="unconfirmed")),
            vs_history=dict(label="No data", text="none found"))))
        d = M.build(RUN, notes, names={}, date="2026-12-12")
        b = next(c for c in d["companies"] if c["ticker"] == "BBB")
        self.assertEqual(b["price"], dict(value=30.0, status="corrected", note="stale price replaced", date="2026-12-02"))
        self.assertEqual((b["call"], b["confidence"], b["since"]["date"], b["since"]["value"]), ("unclear", "moderate", "2026-02-02", None))
        self.assertEqual(b["vs_history"]["label"], "No data")
        self.assertEqual(d["overall"], "Mostly not late.")

    def test_order_puts_early_first(self):
        d = M.build(RUN, names={}, date="2026-12-12")
        self.assertEqual([c["ticker"] for c in d["companies"]], ["AAA", "BBB"])


class PrivateOnly(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.p = [mock.patch.object(config, "ROOT", self.tmp)]
        for x in self.p: x.start()

    def tearDown(self):
        for x in self.p: x.stop()

    def test_written_only_under_private(self):
        d = M.build(RUN, names={}, date="2026-12-12")
        p = M.write(d)
        self.assertTrue(p.startswith(os.path.join(self.tmp, "private") + os.sep))
        self.assertTrue(os.path.exists(os.path.join(self.tmp, "private", "research", "backlog", "momentum.md")))
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "research", "backlog", "momentum.json")))
        self.assertEqual(M.load()["companies"][0]["ticker"], "AAA")

    def test_refuses_a_tracked_path(self):
        with self.assertRaises(ValueError):
            M.write(M.build(RUN, names={}), os.path.join(self.tmp, "research", "backlog", "momentum.json"))

    def test_report_lists_every_company(self):
        md = M.render(M.build(RUN, names={}, date="2026-12-12"))
        self.assertIn("| AAA (AAA) | Early | low | +30% | -50% | -17% (2026-05-01) |", md)
        self.assertIn("BBB", md)


if __name__ == "__main__":
    unittest.main()
