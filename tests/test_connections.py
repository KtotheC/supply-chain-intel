"""Tests for cross-chain connections: import of explain / cross_links, link computation, company grouping, the site export.
Offline; chain files go to a temporary ROOT. Run: python -m unittest discover -s tests -t ."""
import io, json, os, sys, tempfile, unittest
from unittest import mock
from engine import config
from engine.discovery import recursive as R, connections as CN

FIX = os.path.join(config.ROOT, "tests", "fixtures", "connections")

def ch(name, nodes, makers=(), **kw):
    return dict(chain=name, title=name, nodes=[dict(id=i, name=n) for i, n in nodes], makers=list(makers), **kw)

class Temp(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        for s in ("a", "b"): os.makedirs(os.path.join(self.tmp.name, "sectors", s, "site"))
        for p in (mock.patch.object(config, "ROOT", self.tmp.name),
                  mock.patch.object(config, "sector_dir", lambda s: os.path.join(self.tmp.name, "sectors", s)),
                  mock.patch.object(R, "sec_tickers", lambda: ({}, {}))):
            p.start(); self.addCleanup(p.stop)

    def imp(self, sector, chain, fx):
        return R.import_discovery(sector, chain, os.path.join(FIX, fx))

    def both(self):
        self.imp("a", "ai-chips", "chips.json"); self.imp("b", "cooling", "cooling.json")

class TestImport(Temp):
    def test_explain_cross_links_connections_kept(self):
        c = self.imp("a", "ai-chips", "chips.json")
        n = R.node(c, "chip")
        self.assertIn("Plain explanation", n["explain"])
        self.assertEqual(len(n["cross_links"]), 2)
        cp = [x for x in n["cross_links"] if x["node_id"] == "cold-plate"][0]
        self.assertEqual(cp["explanation"], "Newer <script>alert(1)</script> explanation.")     # research record replaces the map's
        self.assertEqual(R.node(c, "hbm")["explain"], "Stacked memory.")   # falls back to the map description
        self.assertEqual(c["connections"]["walkthrough"], "Chips need cooling.")

    def test_reimport_byte_identical(self):
        self.imp("a", "ai-chips", "chips.json")
        p = R.chain_path("a", "ai-chips"); first = open(p, "rb").read()
        self.imp("a", "ai-chips", "chips.json")
        self.assertEqual(first, open(p, "rb").read())

    def test_merge_links_dedupes_newer_wins(self):
        n = {}
        R._merge_links(n, [dict(chain="x", node_id="y", relation="same_product", explanation="old")])
        R._merge_links(n, [dict(chain="x", node_id="y", relation="same_product", explanation="new"), dict(chain="x", node_id="y", relation="shared_input"), "junk", {}])
        self.assertEqual(len(n["cross_links"]), 2)
        self.assertEqual([x["explanation"] for x in n["cross_links"] if x["relation"] == "same_product"], ["new"])

class TestCompute(unittest.TestCase):
    def test_missing_targets_dropped_with_warning(self):
        a = ch("a", [("n1", "One")]); a["nodes"][0]["cross_links"] = [dict(chain="b", node_id="gone", relation="shared_input"), dict(chain="zz", node_id="n1", relation="shared_input")]
        r = CN.compute([a, ch("b", [("n2", "Two")])])
        self.assertEqual(r["links"], []); self.assertEqual(len(r["warnings"]), 2)

    def test_symmetric_deduplicated_same_chain_ignored(self):
        a = ch("a", [("n1", "One"), ("n3", "Three")]); b = ch("b", [("n2", "Two")])
        a["nodes"][0]["cross_links"] = [dict(chain="b", node_id="n2", relation="shared_input", explanation="from a", **{"class": "verified"}),
                                        dict(chain="a", node_id="n3", relation="shared_input")]
        b["nodes"][0]["cross_links"] = [dict(chain="a", node_id="n1", relation="shared_input", explanation="from b", **{"class": "calculated"})]
        b["connections"] = dict(links=[dict(node_id="n2", other_chain="a", other_node_id="n1", relation="shared_input", explanation="c")])
        r = CN.compute([a, b])
        self.assertEqual(len(r["links"]), 1)
        self.assertEqual(r["pairs"], [dict(a="a", b="b", count=1)])
        self.assertEqual(r["node_links"]["a/n1"][0]["node_id"], "n2"); self.assertEqual(r["node_links"]["b/n2"][0]["node_id"], "n1")
        self.assertEqual(r["warnings"], [])

    def test_same_id_and_same_name(self):
        a = ch("a", [("nickel", "Nickel"), ("x", "Cold-Plate, liquid")]); b = ch("b", [("nickel", "Nickel metal"), ("y", "cold plate liquid")])
        r = CN.compute([a, b])
        src = sorted((l["source"], l["a"]["node_id"], l["b"]["node_id"]) for l in r["links"])
        self.assertEqual(src, [("same_id", "nickel", "nickel"), ("same_name", "x", "y")])
        self.assertTrue(all(l["relation"] == "same_product" for l in r["links"]))
        # same id and same name together make one link, not two
        self.assertEqual(len(CN.compute([ch("a", [("n", "Nickel")]), ch("b", [("n", "Nickel")])])["links"]), 1)

    def test_generic_names_not_linked(self):
        self.assertEqual(CN.compute([ch("a", [("p", "Other")]), ch("b", [("q", "other")])])["links"], [])

    def test_company_grouping(self):
        mk = lambda n, nid, **k: dict(name=n, node_id=nid, **k)
        a = ch("a", [("n1", "One")], [mk("Acme Corp.", "n1", exchange="NYSE", ticker="ACM"), mk("Zeta Holdings NV", "n1"), mk("Only A Inc", "n1"), mk("Gone Ltd", "n1", verdict="drop")])
        b = ch("b", [("n2", "Two")], [mk("ACME Corporation", "n2", exchange="NYSE", ticker="ACM"), mk("Zeta Holdings N.V.", "n2"), mk("Gone Limited", "n2")])
        co = {x["name"]: x for x in CN.compute([a, b])["companies"]}
        self.assertEqual(len(co), 2)                       # Gone is dropped in one chain, Only A is in one chain
        acme = [x for x in co.values() if x["listing"] == "NYSE:ACM"][0]
        self.assertEqual([x["chain"] for x in acme["chains"]], ["a", "b"])
        zeta = [x for x in co.values() if x["listing"] == ""][0]
        self.assertEqual(zeta["chains"][1]["nodes"], ["Two"])

    def test_listing_group_absorbs_unlisted_same_name(self):
        mk = lambda n, nid, **k: dict(name=n, node_id=nid, **k)
        a = ch("a", [("n1", "One")], [mk("Acme Inc", "n1", exchange="NYSE", ticker="ACM")]); b = ch("b", [("n2", "Two")], [mk("Acme", "n2")])
        self.assertEqual(len(CN.compute([a, b])["companies"]), 1)

    def test_listing_variants_group_one_company(self):
        mk = lambda n, nid, **k: dict(name=n, node_id=nid, **k)
        a = ch("a", [("n1", "One")], [mk("Mitsubishi Electric", "n1", exchange="TSE", ticker="6503")])
        b = ch("b", [("n2", "Two")], [mk("Mitsubishi Electric Corp", "n2", exchange="TSE", ticker="6503.T")])
        c = ch("c", [("n3", "Three")], [mk("STMicro", "n3", exchange="NYSE / Euronext Paris", ticker="STM")])
        d = ch("d", [("n4", "Four")], [mk("STMicroelectronics", "n4", exchange="NYSE/Euronext Paris/Borsa Italiana", ticker="STM")])
        co = CN.compute([a, b, c, d])["companies"]
        self.assertEqual(sorted(len(x["chains"]) for x in co), [2, 2])

    def test_same_pair_keeps_stronger_class(self):
        a = ch("a", [("y", "Y")]); b = ch("b", [("z", "Z")])
        a["nodes"][0]["cross_links"] = [dict(chain="b", node_id="z", relation="shared_input", explanation="good", **{"class": "verified"})]
        b["nodes"][0]["cross_links"] = [dict(chain="a", node_id="y", relation="shared_input", explanation="weak", **{"class": "bogus"})]
        for order in ([a, b], [b, a]):
            (l,) = CN.compute(order)["links"]
            self.assertEqual((l["class"], l["explanation"]), ("verified", "good"))

    def test_deterministic(self):
        a = ch("a", [("n", "Nickel")]); b = ch("b", [("n", "Nickel")]); c = ch("aero-engines", [("n", "Nickel")])
        self.assertEqual(CN.compute([a, b, c]), CN.compute([c, b, a]))

class TestExport(Temp):
    def test_two_sectors_one_map(self):
        self.both()
        p = R.export_site("a")
        d = json.load(open(p))
        self.assertEqual([c["chain"] for c in d["chains"]], ["cooling", "ai-chips"])
        self.assertEqual({c["chain"]: c["sector"] for c in d["chains"]}, {"cooling": "b", "ai-chips": "a"})
        chips = d["chains"][1]
        self.assertEqual(chips["short"], "AI chips"); self.assertEqual(chips["walkthrough"], "Chips need cooling.")
        self.assertEqual(chips["bottlenecks"][0]["node_id"], "hbm"); self.assertEqual(chips["surprises"], ["Memory is the limit."])
        chip = [n for n in chips["nodes"] if n["id"] == "chip"][0]
        self.assertIn("<script>", json.dumps(chip["links"]))     # hostile text is data, unchanged
        self.assertEqual(chip["links"][0]["chain"], "cooling")
        plate = [n for n in d["chains"][0]["nodes"] if n["id"] == "cold-plate"][0]
        self.assertEqual(plate["links"][0]["name"], "AI accelerator")
        self.assertEqual(plate["explain"], "Metal plate carrying coolant.")
        k = d["connections"]
        self.assertEqual(k["pairs"], [dict(a="cooling", b="ai-chips", count=len(k["links"]))])
        self.assertEqual(sorted(x["listing"] for x in k["companies"]), ["", "NYSE:ACM"])
        self.assertTrue(any(l["source"] == "same_id" for l in k["links"]))
        self.assertIn("candidates", d)

    def test_missing_site_dir_created_and_duplicate_chain_skipped(self):
        self.both()
        import shutil; shutil.rmtree(os.path.join(self.tmp.name, "sectors", "a", "site"))
        p = R.export_site("a"); self.assertTrue(os.path.exists(p))
        shutil.copy(os.path.join(self.tmp.name, "sectors", "b", "chains", "cooling.json"), os.path.join(self.tmp.name, "sectors", "a", "chains", "cooling.json"))
        with mock.patch.object(sys, "stderr", io.StringIO()) as e: p = R.export_site("a")
        names = [c["chain"] for c in json.load(open(p))["chains"]]
        self.assertEqual(sorted(names), sorted(set(names))); self.assertIn("skipped", e.getvalue())

    def test_reports(self):
        self.both()
        t = open(R.report("a", "ai-chips")).read()
        self.assertIn("## How it fits together", t); self.assertIn("Chips need cooling.", t); self.assertIn("## Connections to other chains", t)
        t = open(CN.report()).read()
        self.assertIn("Companies in several chains", t); self.assertIn("Cold plate", t)

if __name__ == "__main__":
    unittest.main()
