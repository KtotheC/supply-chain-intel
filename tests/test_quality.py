"""Tests for engine.discovery.quality: confidence levels, chain metrics, report, Wilson intervals, site export. Offline.
Run: python -m unittest discover -s tests -t ."""
import json, os, tempfile, unittest
from unittest import mock
from engine import config
from engine.discovery import quality as Q, recursive as R
from engine.ingestion.sec import identity as ID

def row(**kw): return dict(dict(cik="0000000123", name="Acme", tickers=["ACM"], triage="maker", doc_url="http://sec/doc", form="10-K", filed="2026-01-01", quote="we make x"), **kw)
def idx(*rows, node="n1"): return {node: dict(yes=_side([r for r in rows if r["triage"] in Q.YES]), no=_side([r for r in rows if r["triage"] in Q.NO]))}
def _side(rs):
    e = dict(ciks={}, tickers={})
    for r in rs:
        e["ciks"][int(r["cik"])] = r
        for t in Q._tickers(r["tickers"]): e["tickers"][t] = r
    return e
def mk(**kw): return dict(dict(node_id="n1", name="Acme", status="public", verdict="not_checked", evidence=[]), **kw)

class TestConfidence(unittest.TestCase):
    def test_filing_by_cik_integer(self):
        r = Q.confidence(mk(cik="123"), idx(row()))
        self.assertEqual(r["level"], "filing"); self.assertEqual(r["url"], "http://sec/doc"); self.assertEqual(r["quote"], "we make x")
    def test_filing_by_ticker_case_insensitive(self):
        self.assertEqual(Q.confidence(mk(ticker="acm"), idx(row(cik="999")))["level"], "filing")
    def test_brk_dot_and_dash(self):
        i = idx(row(cik="1067983", tickers=["BRK-B"]))
        self.assertEqual(Q.confidence(mk(ticker="BRK.B", cik=None), i)["level"], "filing")
        i = idx(row(cik="1067983", tickers=["BRK.B"]))
        self.assertEqual(Q.confidence(mk(ticker="BRK-B"), i)["level"], "filing")
    def test_supplies_input_counts_and_other_node_does_not(self):
        self.assertEqual(Q.confidence(mk(cik="123"), idx(row(triage="supplies_input")))["level"], "filing")
        self.assertNotEqual(Q.confidence(mk(cik="123"), idx(row(), node="other"))["level"], "filing")
    def test_sec_confirmed_product_check(self):
        m = mk(product_check="confirmed", product_evidence=dict(url="http://sec/x", source_type="sec_filing", **{"class": "verified"}, says="s"))
        r = Q.confidence(m, {}); self.assertEqual(r["level"], "filing"); self.assertEqual(r["url"], "http://sec/x")
    def test_company_levels(self):
        m = mk(product_check="confirmed", product_evidence=dict(url="http://acme.com", source_type="company_site", **{"class": "verified"}))
        self.assertEqual(Q.confidence(m, {})["level"], "company")
        m = mk(verdict="keep", evidence=[dict(url="http://a.com", **{"class": "verified"})])
        self.assertEqual(Q.confidence(m, {})["level"], "company")
    def test_verifier_kept_without_confirmation_is_unconfirmed(self):
        # the audit found verifier-kept claims no more accurate than unchecked leads, so they share a level
        for v in ("keep", "keep_flagged"):
            r = Q.confidence(mk(verdict=v), {})
            self.assertEqual(r["level"], "unconfirmed"); self.assertIn("verifier marked it", r["basis"])
        # a research source alone is a lead, not a reviewed claim
        self.assertEqual(Q.confidence(mk(evidence=[dict(url="http://acme.com/p")]), {})["level"], "unconfirmed")
    def test_unconfirmed_and_aggregator(self):
        self.assertEqual(Q.confidence(mk(), {})["level"], "unconfirmed")
        m = mk(evidence=[dict(url="https://stockanalysis.com/x"), dict(url="https://en.wikipedia.org/wiki/A")])
        self.assertEqual(Q.confidence(m, {})["level"], "unconfirmed")
    def test_conflict(self):
        r = Q.confidence(mk(cik="123"), idx(row(triage="buyer")))
        self.assertIn("buys", r["conflict"]); self.assertEqual(r["level"], "unconfirmed")
        self.assertIsNone(Q.confidence(mk(cik="123"), idx(row(triage="buyer"), row()))["conflict"])
        self.assertIn("unrelated", Q.confidence(mk(cik="123"), idx(row(triage="unrelated")))["conflict"])
    def test_refuted_never_confirmed(self):
        m = mk(cik="123", product_check="refuted", verdict="keep", product_evidence=dict(url="http://acme.com/x", says="does not make it"))
        r = Q.confidence(m, idx(row()))
        self.assertEqual(r["level"], "unconfirmed"); self.assertIn("false", r["conflict"]); self.assertEqual(r["quote"], "does not make it")
    def test_company_needs_primary_source_and_url(self):
        pe = lambda **k: dict(dict(url="http://x.com/p", source_type="company_site", **{"class": "verified"}), **k)
        self.assertEqual(Q.confidence(mk(product_check="confirmed", product_evidence=pe(source_type="news")), {})["level"], "unconfirmed")
        self.assertEqual(Q.confidence(mk(product_check="confirmed", product_evidence=pe(url="")), {})["level"], "unconfirmed")
        self.assertEqual(Q.confidence(mk(verdict="keep", evidence=[dict(url="https://stockanalysis.com/x", **{"class": "verified"})]), {})["level"], "unconfirmed")
    def test_cik_mismatch_blocks_ticker_and_composite_names(self):
        self.assertEqual(Q.confidence(mk(cik="555", ticker="ACM"), idx(row()))["level"], "unconfirmed")
        self.assertEqual(Q.confidence(mk(name="Acme / Other", ticker="ACM"), idx(row()))["level"], "unconfirmed")
    def test_buyers_rows_flag_conflict(self):
        d = dict(parts=[dict(node_id="n1", suppliers=[], buyers=[dict(cik="0000000123", name="Acme", tickers=["ACM"], triage=None)])])
        with tempfile.TemporaryDirectory() as t:
            os.makedirs(os.path.join(t, "parts")); json.dump(d, open(os.path.join(t, "parts", "c.json"), "w"))
            with mock.patch.object(config, "sector_dir", lambda s: t): i = Q.filing_index("s", "c")
        self.assertIn("buys", Q.confidence(mk(cik="123"), i)["conflict"])
    def test_foreign_listing_does_not_borrow_ticker(self):
        self.assertEqual(Q.confidence(mk(ticker="ACM", exchange="TSE", cik=None), idx(row(cik="999")))["level"], "unconfirmed")

def _no_fetch(url): raise AssertionError(f"test tried to fetch {url}")

class Temp(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup); t = self.tmp.name
        os.makedirs(os.path.join(t, "sectors", "s", "chains")); os.makedirs(os.path.join(t, "sectors", "s", "parts")); os.makedirs(os.path.join(t, "sectors", "s", "site"))
        for p in (mock.patch.object(config, "ROOT", t), mock.patch.object(config, "sector_dir", lambda s: os.path.join(t, "sectors", s)),
                  mock.patch.object(R, "sec_tickers", lambda: ({}, {})),
                  mock.patch.object(ID, "_DEFAULT", ID.Identity(rows=[], submissions={}, fetch=_no_fetch))):   # never reach SEC
            p.start(); self.addCleanup(p.stop)
    def chain(self):
        return dict(chain="toy", title="Toy", updated="2026-01-01", end_demand=[], buyers=[], hypotheses=None, nodes=[
            dict(id="a", name="Alpha", level=1, parents=["L0"], researched=True, cross_links=[dict(chain="toy", node_id="b"), dict(chain="zz", node_id="q")]),
            dict(id="b", name="Beta", level=2, parents=["a"], researched=True),
            dict(id="c", name="Gamma", level=2, parents=["ghost"]),
            dict(id="d", name="beta!", level=3, parents=["c"])],
            makers=[mk(node_id="b", name="Acme", cik="123", verdict="keep_flagged", status="public"),
                    mk(node_id="b", name="Dropped", verdict="drop"),
                    mk(node_id="a", name="Priv", status="private")])
    def write(self, c, parts=None):
        R.save("s", c)
        if parts: json.dump(parts, open(Q.parts_path("s", "toy"), "w"))

class TestMetrics(Temp):
    def test_metrics(self):
        c = self.chain(); c["updated"] = "x"
        parts = dict(parts=[dict(node_id="b", suppliers=[row(triage="supplies_input")])])
        self.write(c, parts)
        c = R.load("s", "toy")
        m = Q.metrics(c, "s", Q.filing_index("s", "toy"))
        self.assertEqual((m["nodes"], m["researched"], m["makers"]), (4, 2, 2))
        self.assertEqual(m["missing_parent_refs"], ["c -> ghost"])
        self.assertEqual(m["unreachable"], ["c", "d"])
        self.assertEqual(len(m["duplicate_node_names"]), 1)
        self.assertEqual(m["unloaded_cross_links"], ["a -> zz/q"]); self.assertEqual(m["dangling_cross_links"], [])
        self.assertEqual(m["makers_by_level"], dict(filing=1, company=0, unconfirmed=1))
        self.assertEqual(m["public_by_level"]["filing"], 1)
        self.assertEqual(m["researched_nodes_without_confirmed_maker"], ["a"])
    def test_unconfirmed_researched_node(self):
        c = self.chain(); self.write(c); c = R.load("s", "toy")
        m = Q.metrics(c, "s", {})
        self.assertEqual(m["researched_nodes_without_confirmed_maker"], ["a", "b"])
    def test_missing_parts_file_empty_index(self):
        self.assertEqual(Q.filing_index("s", "nope"), {})

class TestReport(Temp):
    def test_report_without_and_with_audit(self):
        self.write(self.chain())
        p = Q.report(); t = open(p).read()
        self.assertTrue(p.endswith(os.path.join("research", "quality.md")))
        self.assertIn("No audit has been recorded", t); self.assertIn("toy", t); self.assertIn("not the same as wrong", t)
        os.makedirs(os.path.join(config.ROOT, "research", "quality"))
        json.dump(dict(date="2026-12-01", note="n", rows=[dict(kind="maker", stratum="keep", chain="toy", n=10, correct=9, partly=1, wrong=0, cannot_tell=0)]),
                  open(Q.audit_path(), "w"))
        t = open(Q.report()).read()
        self.assertIn("| maker | keep | toy | 10 | 9 |", t); self.assertIn("2026-12-01", t)
        self.assertEqual(json.loads(Q.report(True))["audit"]["rows"][0]["n"], 10)

class TestTriageCheck(Temp):
    def test_section_only_when_recorded(self):
        self.write(self.chain())
        self.assertNotIn("Second check of SEC filing verdicts", open(Q.report()).read())
        os.makedirs(os.path.join(config.ROOT, "research", "quality"))
        json.dump(dict(date="2026-12-12", note="Re-read every positive verdict.", rows=[
            dict(chain="toy", checked=10, upheld=7, relabelled=1, removed=2, removed_as=dict(mention=2)),
            dict(chain="other", checked=5, upheld=5, relabelled=0, removed=0, removed_as={})]), open(Q.triage_check_path(), "w"))
        t = open(Q.report()).read()
        self.assertIn("## Second check of SEC filing verdicts", t); self.assertIn("Checked 2026-12-12. Re-read every positive verdict.", t)
        self.assertIn("| toy | 10 | 7 | 1 | 2 | 70% (", t); self.assertIn("| **All** | 15 | 12 | 1 | 2 | 80% (", t)
        self.assertIn("now read: 2 only mentions it.", t)
        self.assertEqual(json.loads(Q.report(True))["triage_check"]["rows"][0]["checked"], 10)
    def test_bad_file_ignored(self):
        os.makedirs(os.path.join(config.ROOT, "research", "quality"))
        open(Q.triage_check_path(), "w").write("{not json")
        self.assertIsNone(Q.load_triage_check())
        json.dump(dict(rows="x"), open(Q.triage_check_path(), "w")); self.assertIsNone(Q.load_triage_check())

class TestWilson(unittest.TestCase):
    def test_values(self):
        lo, hi = Q.wilson(9, 10); self.assertAlmostEqual(lo, 0.5958, places=3); self.assertAlmostEqual(hi, 0.9821, places=3)
        lo, hi = Q.wilson(0, 10); self.assertEqual(lo, 0.0); self.assertAlmostEqual(hi, 0.2775, places=3)
        self.assertEqual(Q.wilson(0, 0), (None, None))

class TestExport(Temp):
    def test_export_adds_fields(self):
        self.write(self.chain(), dict(parts=[dict(node_id="b", suppliers=[row()])]))
        os.makedirs(os.path.join(config.ROOT, "research", "quality"))
        json.dump(dict(rows=[dict(kind="maker", stratum="keep", chain="toy", n=1, correct=1)]), open(Q.audit_path(), "w"))
        with mock.patch("engine.discovery.candidates.site_rows", lambda: []):
            d = json.load(open(R.export_site("s")))
        c = d["chains"][0]
        self.assertEqual(len(c["makers"]), 2)
        by = {m["name"]: m for m in c["makers"]}
        self.assertEqual(by["Acme"]["confidence"], "filing"); self.assertIn("confidence_basis", by["Acme"])
        self.assertEqual(by["Acme"]["confidence_quote"], "we make x"); self.assertIn("conflict", by["Acme"])
        self.assertEqual(by["Priv"]["confidence"], "unconfirmed")
        self.assertEqual({n["id"]: n["makers_confirmed"] for n in c["nodes"]}["b"], 1)
        self.assertEqual(c["quality"]["makers"], 2); self.assertEqual(c["quality"]["unreachable"], 2)
        self.assertEqual(c["quality"]["audit"][0]["n"], 1)



class AuditRowsTest(unittest.TestCase):
    def test_all_chain_rows_first_then_own(self):
        a = dict(rows=[dict(kind="maker", chain="optical", n=3), dict(kind="maker", chain="all", n=9), dict(kind="maker", chain="cooling", n=2)])
        self.assertEqual([r["chain"] for r in Q.audit_rows_for(a, "optical")], ["all", "optical"])
        self.assertEqual(Q.audit_rows_for(None, "optical"), [])

    def test_plain_words(self):
        t = Q._plain(dict(kind="maker", stratum="confirmed", n=10, correct=8, partly=2, wrong=0, cannot_tell=0))
        self.assertIn("8 were right", t); self.assertIn("closely related product", t); self.assertNotIn("wrong", t)


class SpotCheckTest(unittest.TestCase):
    SRC = dict(url="https://www.example-maker.com/products/x", says="We make x.", source_type="company_site", **{"class": "verified"})

    def test_correct_from_primary_source_is_company(self):
        r = Q.confidence(mk(audit=dict(verdict="correct", date="2026-12-11", source=self.SRC)), {})
        self.assertEqual(r["level"], "company"); self.assertIn("spot check", r["basis"]); self.assertIsNone(r["spot_check"])

    def test_correct_from_own_knowledge_does_not_upgrade(self):
        r = Q.confidence(mk(audit=dict(verdict="correct", source=dict(self.SRC, **{"class": "hypothesis"}))), {})
        self.assertEqual(r["level"], "unconfirmed")

    def test_partly_adds_note_only(self):
        r = Q.confidence(mk(verdict="keep_flagged", audit=dict(verdict="partly", reason="Makes the powder, not the coating.")), {})
        self.assertEqual(r["level"], "unconfirmed"); self.assertIn("closely related product", r["spot_check"]); self.assertIsNone(r["conflict"])

    def test_wrong_is_a_conflict(self):
        r = Q.confidence(mk(audit=dict(verdict="wrong", reason="Buys it.")), {})
        self.assertEqual(r["level"], "unconfirmed"); self.assertTrue(r["conflict"]); self.assertIn("does not appear", r["spot_check"])


if __name__ == "__main__":
    unittest.main()
