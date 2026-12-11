"""Tests for the EDGAR parts builder. Offline: search, quotes, fetch and profile are mocked from fixtures.
Run: python -m unittest discover -s tests -t ."""
import json, os, tempfile, unittest
from unittest import mock
from engine import config
from engine.discovery import parts as P, product_search as ps, sec_search

FIX = os.path.join(config.ROOT, "tests", "fixtures", "parts")
def fx(n): return json.load(open(os.path.join(FIX, n)))

class T(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        t = self.tmp.name
        os.makedirs(os.path.join(t, "sectors", "s", "chains")); os.makedirs(os.path.join(t, "sectors", "s", "data"))
        json.dump(fx("chain.json"), open(os.path.join(t, "sectors", "s", "chains", "toy.json"), "w"))
        json.dump({"nodes": [{"id": "BETA", "ticker": "BETA", "cik": "0000000002"}]}, open(os.path.join(t, "sectors", "s", "data", "sec_edges.json"), "w"))
        self.search_data, self.quote_calls, self.licensed = fx("search.json"), [], False
        def search(phrase, cue="make", forms="", years=2.5, **k):
            return dict(filers=self.search_data.get(phrase, {}).get(cue, []))
        def quotes(url, phrase, n=3, width=320):
            self.quote_calls.append(url); return [f"we make {phrase} ({url})"]
        def fetch(url, **k): return json.dumps(fx("tickers_exchange.json")).encode()
        prof = fx("profile.json")
        def quote_fn(tickers):
            return {"ALPH": dict(price=100.0, date="2026-01-01", source="csv", licensed=self.licensed)}
        for p in (mock.patch.object(config, "ROOT", t), mock.patch.object(config, "sector_dir", lambda s: os.path.join(t, "sectors", s)),
                  mock.patch.object(ps, "search", search), mock.patch.object(ps, "quotes", quotes), mock.patch.object(P, "fetch", fetch),
                  mock.patch.object(sec_search, "profile", lambda c: prof[c]), mock.patch.object(P, "unlicensed_quotes", lambda tk: {k: v for k, v in quote_fn(tk).items() if not v.get("licensed")})):
            p.start(); self.addCleanup(p.stop)

    def build(self, **k):
        return P.build("s", "toy", phrases=1, top=10, **k)

    def part(self, d): return d["parts"][0]

    def test_terminal_skipped_unless_named(self):
        self.assertEqual([p["node_id"] for p in self.build()["parts"]], ["castings"])
        self.assertEqual([p["node_id"] for p in self.build(nodes=["gold"])["parts"]], ["gold"])

    def test_groups_by_cik_and_cue(self):
        s = {x["cik"]: x for x in self.part(self.build())["suppliers"] if x["source"] == "edgar"}
        self.assertEqual(s["0000000002"]["hits"], 5)       # make 3 + supply 2
        self.assertEqual(s["0000000002"]["cue"], "make")
        self.assertEqual(s["0000000005"]["cue"], "supply")
        self.assertEqual(s["0000000002"]["form"], "10-Q"); self.assertEqual(s["0000000002"]["filed"], "2026-05-01")

    def test_buy_cue_goes_to_buyers(self):
        p = self.part(self.build())
        self.assertEqual([b["cik"] for b in p["buyers"]], ["0000000006"])
        self.assertNotIn("0000000006", [s["cik"] for s in p["suppliers"]])
        self.assertTrue(all(s["cue"] != "buy" for s in p["suppliers"]))

    def test_financial_and_spac_filtered(self):
        ciks = [s["cik"] for s in self.part(self.build())["suppliers"]]
        self.assertNotIn("0000000003", ciks); self.assertNotIn("0000000004", ciks)

    def test_ticker_mapping(self):
        s = {x["cik"]: x for x in self.part(self.build())["suppliers"] if x["cik"]}
        self.assertEqual(s["0000000001"]["tickers"], ["ALPH"]); self.assertEqual(s["0000000001"]["exchange"], "NYSE")
        self.assertEqual(s["0000000002"]["tickers"], ["BETA", "BETA-B"])
        self.assertEqual(s["0000000005"]["tickers"], [])

    def test_research_merged_and_flagged(self):
        sup = self.part(self.build())["suppliers"]
        alpha = [s for s in sup if s["cik"] == "0000000001"]
        self.assertEqual(len(alpha), 1); self.assertTrue(alpha[0]["also_research_maker"]); self.assertEqual(alpha[0]["source"], "edgar")
        intl = next(s for s in sup if s["name"] == "Intl Foundry")
        self.assertEqual((intl["source"], intl["exchange"], intl["tickers"], intl["cik"], intl["hits"]), ("research", "NSE", ["INTLF"], None, 0))
        self.assertFalse(next(s for s in sup if s["cik"] == "0000000002")["also_research_maker"])
        sub = next(s for s in sup if s["name"].startswith("Sub Unit"))
        self.assertIsNone(sub["cik"]); self.assertEqual(sub["source"], "research")      # parent's cik is not borrowed
        self.assertNotIn("Bad Co", [s["name"] for s in sup])

    def test_contract_fields(self):
        d = self.build()
        for k in ("chain", "sector", "title", "generated", "window", "parts", "companies", "stats"): self.assertIn(k, d)
        for k in ("node_id", "name", "level", "kind", "explain", "phrases", "suppliers"): self.assertIn(k, self.part(d))
        for s in self.part(d)["suppliers"]:
            for k in ("cik", "name", "tickers", "exchange", "source", "cue", "hits", "doc_url", "form", "filed", "quote", "also_research_maker"): self.assertIn(k, s)
        for c in d["companies"]:
            for k in ("key", "cik", "name", "tickers", "exchange", "source", "parts", "hits", "sic", "sic_desc", "revenue_usd", "net_income_usd",
                      "public_float_usd", "market_cap_usd", "ev_usd", "ev_revenue", "pe", "fiscal_end", "in_universe", "new_to_engine"): self.assertIn(k, c)
        self.assertEqual(d["stats"]["parts"], 1); self.assertEqual(d["stats"]["companies"], len(d["companies"]))

    def test_company_size_and_nulls(self):
        c = {x["cik"]: x for x in self.build()["companies"] if x["cik"]}
        a = c["0000000001"]
        self.assertEqual((a["revenue_usd"], a["net_income_usd"], a["public_float_usd"]), (400e6, 40e6, 900e6))
        self.assertEqual(a["market_cap_usd"], 1e9); self.assertEqual(a["ev_usd"], 1.08e9)
        self.assertEqual(a["ev_revenue"], 2.7); self.assertEqual(a["pe"], 25.0); self.assertEqual(a["fiscal_end"], "2025-12-31")
        b = c["0000000002"]
        for k in ("revenue_usd", "net_income_usd", "public_float_usd", "market_cap_usd", "ev_usd", "ev_revenue", "pe"): self.assertIsNone(b[k])
        g = c["0000000005"]                                  # profile missing -> all unknown
        self.assertIsNone(g["revenue_usd"]); self.assertIsNone(g["market_cap_usd"])

    def test_no_profiles(self):
        for c in self.build(profiles=False)["companies"]: self.assertIsNone(c["revenue_usd"]); self.assertIsNone(c["market_cap_usd"])

    def test_licensed_quotes_ignored(self):
        self.licensed = True
        a = next(c for c in self.build()["companies"] if c["cik"] == "0000000001")
        self.assertIsNone(a["market_cap_usd"]); self.assertIsNone(a["ev_usd"]); self.assertEqual(a["revenue_usd"], 400e6)

    def test_universe_flags(self):
        c = {x["name"]: x for x in self.build()["companies"]}
        self.assertTrue(c["Beta Forge Corp"]["in_universe"]); self.assertFalse(c["Beta Forge Corp"]["new_to_engine"])
        self.assertFalse(c["Alpha Castings Inc"]["in_universe"]); self.assertFalse(c["Alpha Castings Inc"]["new_to_engine"])   # a chain maker
        self.assertTrue(c["Gamma Supply Ltd"]["new_to_engine"])

    def test_deterministic_output(self):
        a = P.write(self.build()); x = [open(f).read() for f in a]
        b = P.write(self.build()); y = [open(f).read() for f in b]
        self.assertEqual(x, y)
        d = json.loads(x[0]); self.assertEqual(d["parts"][0]["suppliers"][0]["name"], "Alpha Castings Inc")
        self.assertIn("Gamma Supply Ltd", x[1])

    def set_makers(self, makers):
        path = os.path.join(config.ROOT, "sectors", "s", "chains", "toy.json")
        d = json.load(open(path)); d["makers"] = makers; json.dump(d, open(path, "w"))

    def test_subsidiary_with_listed_parent_ticker_gets_no_cik(self):
        self.set_makers([dict(name="Alpha Unit (Alpha parent)", node_id="castings", verdict="keep", status="subsidiary", exchange="NYSE", ticker="ALPH", makes="Parent-owned.")])
        d = self.build()
        sub = next(s for s in self.part(d)["suppliers"] if s["name"].startswith("Alpha Unit"))
        self.assertIsNone(sub["cik"]); self.assertEqual(sub["source"], "research")
        alpha = next(s for s in self.part(d)["suppliers"] if s["cik"] == "0000000001")
        self.assertFalse(alpha["also_research_maker"])        # the parent's EDGAR row is not merged with the subsidiary
        row = next(c for c in d["companies"] if c["name"].startswith("Alpha Unit"))
        self.assertIsNone(row["cik"]); self.assertIsNone(row["revenue_usd"]); self.assertTrue(row["key"].startswith("name:"))

    def test_research_duplicates_collapse(self):
        self.set_makers([dict(name="Oerlikon Metco (OC Oerlikon)", node_id="castings", verdict="keep", listing="SIX:OERL", makes="Powders."),
                         dict(name="Oerlikon Metco (Oerlikon Surface Solutions)", node_id="castings", verdict="keep", listing="SIX:OERL", makes="Coatings.")])
        d = self.build()
        rs = [s for s in self.part(d)["suppliers"] if s["source"] == "research"]
        self.assertEqual(len(rs), 1); self.assertIn("Powders.", rs[0]["quote"]); self.assertIn("Coatings.", rs[0]["quote"])
        self.assertEqual(len([c for c in d["companies"] if "OERL" in c["tickers"]]), 1)

    def test_norm_keeps_non_latin_names_apart(self):
        self.assertNotEqual(P.norm("\u682a\u5f0f\u4f1a\u793e"), P.norm("\u4e1c\u65b9\u7535\u6c14"))
        self.assertNotEqual(P.norm("\u682a\u5f0f\u4f1a\u793e"), "")
        self.assertEqual(P.norm("Acme Holdings Inc"), "acme")
        self.set_makers([dict(name="\u4e1c\u65b9\u7535\u6c14", node_id="castings", verdict="keep", makes="a"), dict(name="\u54c8\u5c14\u6ee8\u7535\u6c14", node_id="castings", verdict="keep", makes="b")])
        self.assertEqual(len([c for c in self.build()["companies"] if c["source"] == "research"]), 2)

    def test_exchange_casing_and_fixed_date(self):
        self.set_makers([dict(name="Nas Co", node_id="castings", verdict="keep", exchange="Nasdaq", ticker="NAS", makes="x")])
        d = P.build("s", "toy", phrases=1, top=10, on="2026-03-01")
        self.assertEqual(d["generated"], "2026-03-01"); self.assertEqual(d["window"][1], "2026-03-01")
        self.assertEqual(next(s for s in self.part(d)["suppliers"] if s["name"] == "Nas Co")["exchange"], "NASDAQ")
        self.assertEqual(d, P.build("s", "toy", phrases=1, top=10, on="2026-03-01"))

    def test_list(self):
        P.write(self.build()); self.assertIn("s/toy", P.list_parts()[0])

if __name__ == "__main__":
    unittest.main()
