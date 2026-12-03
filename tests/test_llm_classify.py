"""Offline checks for the LLM stage: request shape and response handling (no API calls)."""
import json, unittest
from types import SimpleNamespace as NS
from engine.extraction import llm_classify as L

P = [dict(subject="VRT", object="NVDA", type="mentions", confidence="low", signals=["partner:cue"],
          passage="We collaborate with NVIDIA on reference designs.", form="10-K", filing_date="2026-02-20",
          accession="0001-26-000001", offset=100),
     dict(subject="VRT", object="MSFT", type="supplies", confidence="medium", signals=["supplies:cue"],
          passage="Microsoft is among our hyperscale customers.", form="10-K", filing_date="2026-02-20",
          accession="0001-26-000001", offset=900)]

class TestLLM(unittest.TestCase):
    def test_request_shape(self):
        gs = list(L.groups(P, {"VRT": "Vertiv", "NVDA": "NVIDIA", "MSFT": "Microsoft"}))
        self.assertEqual(len(gs), 1)
        gid, chunk, user = gs[0]
        items = json.loads(user)
        self.assertEqual(items[0]["filer"], "Vertiv"); self.assertEqual(items[1]["named"], "Microsoft")
        p = L.params(L.MODEL, user)
        self.assertEqual(p["output_config"]["format"]["schema"], L.SCHEMA)
        self.assertNotIn("thinking", p)

    def test_absorb(self):
        body = {"labels": [
            {"id": "1", "type": "supplies", "confidence": "high", "products": ["thermal systems"], "exposure_pct": None,
             "contract_value_usd": None, "rationale": "'our hyperscale customers'"},
            {"id": "0", "type": "partner", "confidence": "medium", "products": [], "exposure_pct": None,
             "contract_value_usd": None, "rationale": "'collaborate with'"},
            {"id": "7", "type": "supplies", "confidence": "high", "products": [], "exposure_pct": None,
             "contract_value_usd": None, "rationale": "out of range id is ignored"}]}
        msg = NS(stop_reason="end_turn", model=L.MODEL, content=[NS(type="thinking"), NS(type="text", text=json.dumps(body))])
        labels = {}
        self.assertEqual(L.absorb(msg, P, L.MODEL, labels), 2)
        self.assertEqual(labels["0001-26-000001:900:MSFT"]["type"], "supplies")
        self.assertEqual(labels["0001-26-000001:100:NVDA"]["rule_type"], "mentions")
        self.assertEqual(L.absorb(NS(stop_reason="refusal", content=[]), P, L.MODEL, {}), 0)

if __name__ == "__main__":
    unittest.main()
