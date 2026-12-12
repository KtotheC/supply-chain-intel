"""Tests for engine.discovery.confirm: how a confirmation pass changes maker records. Offline."""
import unittest
from engine.discovery import confirm as K, quality as Q

def chain():
    return dict(chain="c1", nodes=[dict(id="blades", parents=[], level=1), dict(id="prepreg", parents=["blades"], level=2)],
                makers=[dict(node_id="blades", name="Acme Corp", status="public", exchange="NYSE", ticker="ACM", verdict="keep_flagged"),
                        dict(node_id="blades", name="Fibre Co", status="public", verdict="not_checked"),
                        dict(node_id="blades", name="Nope Inc", status="public", verdict="not_checked")], dropped=[])
SRC = dict(url="https://acme.example/products/blades", says="Acme makes fan blades.", source_type="company_site", date="2026-12-11", **{"class": "verified"})
def cl(i, name, match, **kw): return dict(dict(idx=i, chain="c1", node_id="blades", name=name, match=match, reason="r", source=SRC), **kw)

class Outcome(unittest.TestCase):
    def test_exact_needs_a_holding_recheck(self):
        self.assertEqual(K.outcome(cl(0, "A", "exact"), dict(holds=True, match="exact")), "exact")
        self.assertEqual(K.outcome(cl(0, "A", "exact"), dict(holds=False, match="related")), "related")
        self.assertEqual(K.outcome(cl(0, "A", "exact"), None), "cannot_tell")
        self.assertEqual(K.outcome(cl(0, "A", "no"), dict(holds=False, match="no")), "cannot_tell")

class Apply(unittest.TestCase):
    def run_apply(self, claims, checks):
        c = chain(); log = K.apply({"c1": ("s", c)}, claims, checks, "2026-12-11"); return c, log

    def test_confirmed_becomes_company_level(self):
        c, log = self.run_apply([cl(0, "Acme Corp", "exact")], [dict(idx=0, holds=True, match="exact", why="ok")])
        m = c["makers"][0]
        self.assertEqual((m["product_check"], m["verdict"]), ("confirmed", "keep"))
        self.assertEqual(Q.confidence(m, {})["level"], "company"); self.assertEqual(log[0]["result"], "confirmed")

    def test_own_knowledge_exact_is_not_confirmed(self):
        c, _ = self.run_apply([cl(0, "Acme Corp", "exact", source=dict(SRC, **{"class": "hypothesis", "source_type": "own_knowledge"}))], [dict(idx=0, holds=True, match="exact", why="")])
        self.assertNotEqual(c["makers"][0].get("product_check"), "confirmed")

    def test_related_with_better_node_moves_the_company(self):
        c, log = self.run_apply([cl(1, "Fibre Co", "related", related_product="carbon prepreg", better_node="prepreg")], [])
        old = next(m for m in c["makers"] if m["name"] == "Fibre Co" and m["node_id"] == "blades")
        new = next(m for m in c["makers"] if m["name"] == "Fibre Co" and m["node_id"] == "prepreg")
        self.assertEqual(old["verdict"], "drop"); self.assertEqual(new["verdict"], "not_checked"); self.assertEqual(new["moved_from"], "blades")
        self.assertIn("moved to prepreg", log[0]["result"])
        self.assertIn("Source check", Q.confidence(dict(old, verdict="keep_flagged"), {})["spot_check"])

    def test_related_from_knowledge_keeps_the_claim(self):
        weak = dict(SRC, **{"class": "hypothesis", "source_type": "own_knowledge"})
        c, log = self.run_apply([cl(1, "Fibre Co", "related", related_product="prepreg", better_node="prepreg", source=weak)], [])
        old = next(m for m in c["makers"] if m["name"] == "Fibre Co" and m["node_id"] == "blades")
        self.assertEqual(old["verdict"], "keep_flagged"); self.assertTrue(any(m["node_id"] == "prepreg" for m in c["makers"]))
        self.assertIn("also listed under prepreg", log[0]["result"])

    def test_related_without_target_is_flagged(self):
        c, log = self.run_apply([cl(1, "Fibre Co", "related", better_node="nowhere")], [])
        self.assertEqual(c["makers"][1]["verdict"], "keep_flagged"); self.assertEqual(log[0]["result"], "flagged near miss")

    def test_no_drops_only_when_recheck_holds(self):
        c, _ = self.run_apply([cl(2, "Nope Inc", "no")], [dict(idx=2, holds=True, match="no", why="ok")])
        self.assertEqual(c["makers"][2]["verdict"], "drop"); self.assertEqual(len(c["dropped"]), 1)
        c, _ = self.run_apply([cl(2, "Nope Inc", "no")], [dict(idx=2, holds=False, match="no", why="page did not load")])
        self.assertEqual(c["makers"][2]["verdict"], "not_checked")

    def test_unknown_maker_is_logged(self):
        _, log = self.run_apply([cl(5, "Ghost Ltd", "exact")], [])
        self.assertEqual(log[0]["result"], "maker not found")


if __name__ == "__main__":
    unittest.main()
