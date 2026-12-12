"""Tests for the EDGAR parts builder. Offline: search, quotes, fetch and profile are mocked from fixtures.
Run: python -m unittest discover -s tests -t ."""
import json, os, tempfile, unittest
from unittest import mock
from engine import config
from engine.discovery import parts as P, product_search as ps, sec_search
from engine.ingestion.market_data import licensing as LIC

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


    # ------------------------------------------------------------ triage
    def V(self, nid="castings", cik=None, name="", verdict="maker", **k):
        return dict(node_id=nid, cik=cik, name=name, verdict=verdict, what=k.pop("what", "x"), evidence=k.pop("evidence", None), note=k.pop("note", ""), **k)

    def tri(self, *v): return dict(chain="toy", generated="2026-01-01", verdicts=list(v))
    def sup(self, d, name): return next(s for s in d["parts"][0]["suppliers"] if s["name"] == name)
    def comp(self, d, name): return next((c for c in d["companies"] if c["name"] == name), None)

    def test_triage_matches_by_cik_and_name(self):
        d = P.apply_triage(self.build(), self.tri(
            self.V(cik="2", name="whatever", verdict="supplies_input", what="forgings", evidence=dict(url="https://x.example/a", says="we forge", **{"class": "verified"})),
            self.V(name="Intl Foundry Ltd", verdict="maker"), self.V(cik="0000000005", name="Gamma Supply Ltd", verdict="mention")))
        b = self.sup(d, "Beta Forge Corp")
        self.assertEqual((b["triage"], b["triage_what"], b["triage_evidence"]["url"]), ("supplies_input", "forgings", "https://x.example/a"))
        self.assertEqual(self.sup(d, "Intl Foundry")["triage"], "maker")            # by normalised name (research row, no cik)
        self.assertEqual(self.sup(d, "Gamma Supply Ltd")["triage"], "mention")
        a = self.sup(d, "Alpha Castings Inc")
        self.assertEqual((a["triage"], a["triage_what"], a["triage_evidence"]), (None, None, None))
        self.assertEqual(self.comp(d, "Beta Forge Corp")["confirmed_parts"], ["castings"])
        self.assertEqual(self.comp(d, "Gamma Supply Ltd")["confirmed_parts"], [])
        self.assertEqual(d["stats"]["triaged"], 3); self.assertEqual(d["stats"]["makers_confirmed"], 2)
        # a name match never crosses two different ciks
        d2 = P.apply_triage(self.build(), self.tri(self.V(cik="0000000099", name="Beta Forge Corp", verdict="mention")))
        self.assertIsNone(self.sup(d2, "Beta Forge Corp")["triage"])

    def test_unrelated_rows_move_and_company_disappears(self):
        d0 = self.build()
        d = P.apply_triage(d0, self.tri(self.V(cik="0000000005", name="Gamma Supply Ltd", verdict="unrelated", note="hip implants")))
        self.assertNotIn("Gamma Supply Ltd", [s["name"] for s in d["parts"][0]["suppliers"]])
        r = d["parts"][0]["rejected"][0]
        self.assertEqual((r["name"], r["triage"], r["triage_note"], r["cik"]), ("Gamma Supply Ltd", "unrelated", "hip implants", "0000000005"))
        self.assertIsNone(self.comp(d, "Gamma Supply Ltd"))
        self.assertEqual(d["rejected_companies"][0]["name"], "Gamma Supply Ltd"); self.assertEqual(d["rejected_companies"][0]["reasons"][0]["note"], "hip implants")
        self.assertEqual((d["stats"]["rejected"], d["stats"]["companies"]), (1, len(d0["companies"]) - 1))
        self.assertIn("hip implants", P.report(d))

    def test_company_keeps_other_parts_when_one_row_rejected(self):
        self.search_data["Gold"] = {"make": [dict(cik="0000000002", name="Beta Forge Corp", tickers=["BETA"], sic="3462", hits=4, latest=dict(form="10-K", date="2026-02-01", url="https://sec.example/b3.htm"))]}
        d0 = self.build(nodes=["castings", "gold"])
        c0 = self.comp(d0, "Beta Forge Corp"); self.assertEqual(c0["parts"], ["castings", "gold"])
        d = P.apply_triage(d0, self.tri(self.V(nid=c0["parts"][0], cik=c0["cik"], name=c0["name"], verdict="unrelated")))
        c = self.comp(d, c0["name"]); self.assertEqual((c["parts"], c["hits"]), (["gold"], 4))

    def test_idempotent_and_reversible(self):
        d0 = self.build()
        t = self.tri(self.V(cik="0000000005", name="Gamma Supply Ltd", verdict="unrelated", note="n"), self.V(cik="2", name="Beta", verdict="maker"))
        d1 = P.apply_triage(d0, t)
        self.assertEqual(d1, P.apply_triage(d1, t))
        again = P.apply_triage(d1, self.tri())                       # no verdicts left: everything is back
        for k in ("triage", "triage_what", "triage_evidence"):
            for s in [s for p in again["parts"] for s in p["suppliers"]]: s.pop(k)
        for c in again["companies"]: c.pop("confirmed_parts"); c.pop("triage_counts")
        self.assertNotIn("rejected_companies", again); self.assertEqual(again["companies"], d0["companies"])
        self.assertEqual(again["parts"][0]["suppliers"], d0["parts"][0]["suppliers"])
        d3 = P.apply_triage(d1, self.tri(self.V(cik="0000000005", name="Gamma Supply Ltd", verdict="maker")))   # verdict changed: row restored
        self.assertEqual(self.sup(d3, "Gamma Supply Ltd")["triage"], "maker"); self.assertEqual(d3["stats"]["rejected"], 0)
        self.assertIsNotNone(self.comp(d3, "Gamma Supply Ltd"))

    def test_validation_skips_bad_records(self):
        good, bad = P.validate_triage(self.tri(
            self.V(cik="2", verdict="maker"), self.V(cik="3", verdict="great"), dict(verdict="maker", name="x"), self.V(cik="4", evidence=dict(url="javascript:alert(1)", says="s", **{"class": "verified"})),
            self.V(cik="5", evidence=dict(url="https://ok.example/", says="s", **{"class": "verified"})), "junk", self.V(verdict="maker")))
        self.assertEqual([g["cik"] for g in good], ["0000000002", "0000000005"]); self.assertEqual(len(bad), 5)
        self.assertTrue(any("unknown verdict" in m for m in bad)); self.assertTrue(any("node_id" in m for m in bad)); self.assertTrue(any("http" in m for m in bad))
        with self.assertRaises(ValueError): P.validate_triage([1])
        P.apply_triage(self.build(), self.tri("junk", self.V(cik="2", verdict="maker")))      # a bad record does not crash apply

    def run_triage(self, *v):
        f = os.path.join(self.tmp.name, "in.json"); json.dump(self.tri(*v), open(f, "w"))
        return P.triage_command("s", "toy", f)

    def test_triage_command_merges_and_later_verdict_wins(self):
        P.write(self.build())
        s = self.run_triage(self.V(cik="0000000005", name="Gamma Supply Ltd", verdict="unrelated", note="n"), self.V(cik="9", verdict="oops"))
        self.assertEqual((s["rows_rejected"], s["companies_removed"], len(s["bad_records"])), (1, 1, 1))
        calls = []
        with mock.patch.object(ps, "search", lambda *a, **k: calls.append(a) or dict(filers=[])):
            s = self.run_triage(self.V(cik="5", name="Gamma Supply Ltd", verdict="maker"), self.V(cik="2", verdict="mention"))
        self.assertEqual(calls, [])                                   # no SEC search
        self.assertEqual((s["rows_rejected"], s["companies_removed"], s["verdicts_total"]), (0, 0, 2))
        t = json.load(open(P.triage_path("s", "toy")))
        self.assertEqual({v["cik"]: v["verdict"] for v in t["verdicts"]}, {"0000000005": "maker", "0000000002": "mention"})
        d = json.load(open(P.parts_path("s", "toy")))
        self.assertEqual(self.sup(d, "Gamma Supply Ltd")["triage"], "maker")
        self.assertIn("[makes it]", open(P.report_path("toy")).read())

    def test_rebuild_keeps_verdicts(self):
        P.write(self.build())
        self.run_triage(self.V(cik="0000000005", name="Gamma Supply Ltd", verdict="unrelated", note="n"))
        d = P.with_triage(self.build()); P.write(d)
        self.assertEqual(json.load(open(P.parts_path("s", "toy")))["stats"]["rejected"], 1)
        self.assertNotIn("toy.triage", [x for x in P.list_parts()])
        self.assertEqual(len(P.list_parts()), 1)

    # ------------------------------------------------------------ merge mode
    def add_node(self, nid="extra", terminal=False):
        path = os.path.join(config.ROOT, "sectors", "s", "chains", "toy.json")
        c = json.load(open(path)); c["nodes"].append(dict(id=nid, name=nid.title(), level=2, phrases=[nid], **({"terminal": True} if terminal else {})))
        json.dump(c, open(path, "w"))
        self.search_data[nid] = {"make": [dict(cik="0000000007", name="Delta Extra Inc", tickers=[], sic="3490", hits=2, latest=dict(form="10-K", date="2026-02-01", url="https://sec.example/d.htm"))]}

    def test_merge_keeps_untouched_parts_and_recomputes_companies(self):
        self.add_node()
        P.write(self.build(nodes=["castings"]), apply=False)
        old = LIC.read_json(P.parts_path("s", "toy"))
        self.assertEqual([p["node_id"] for p in old["parts"]], ["castings"])
        calls = []
        real = ps.search
        with mock.patch.object(ps, "search", lambda ph, *a, **k: calls.append(ph) or real(ph, *a, **k)):
            d = P.build("s", "toy", phrases=1, top=10, nodes=["extra"], merge=True)
        self.assertEqual(set(calls), {"extra"})
        self.assertEqual([p["node_id"] for p in d["parts"]], ["castings", "extra"])
        self.assertEqual(d["parts"][0]["suppliers"], old["parts"][0]["suppliers"])
        names = [c["name"] for c in d["companies"]]
        self.assertIn("Delta Extra Inc", names); self.assertIn("Alpha Castings Inc", names)
        a = next(c for c in d["companies"] if c["name"] == "Alpha Castings Inc"); a0 = next(c for c in old["companies"] if c["name"] == "Alpha Castings Inc")
        self.assertEqual(a, a0)                                        # profile-derived numbers recomputed identically
        self.assertEqual(d["stats"]["parts"], 2)
        os.remove(P.parts_path("s", "toy"))
        with self.assertRaises(SystemExit): P.build("s", "toy", phrases=1, nodes=["extra"], merge=True)

    def test_merge_restores_rejected_rows_before_recomputing(self):
        P.write(self.build(), apply=False)
        self.run_triage(self.V(cik="0000000005", name="Gamma Supply Ltd", verdict="unrelated", note="n"))
        d = P.build("s", "toy", phrases=1, top=10, nodes=["castings"], merge=True)
        self.assertIn("Gamma Supply Ltd", [s["name"] for s in d["parts"][0]["suppliers"]])     # searched again; the filter comes back on write
        self.assertEqual(P.with_triage(d)["stats"]["rejected"], 1)

    def test_missing_picks_only_new_non_terminal_parts(self):
        P.write(self.build(), apply=False)
        self.add_node("extra"); self.add_node("goldlike", terminal=True)
        calls = []
        real = ps.search
        with mock.patch.object(ps, "search", lambda ph, *a, **k: calls.append(ph) or real(ph, *a, **k)):
            d = P.build("s", "toy", phrases=1, top=10, missing=True)
        self.assertEqual(set(calls), {"extra"})
        self.assertEqual([p["node_id"] for p in d["parts"]], ["castings", "extra"])
        calls.clear()
        with mock.patch.object(ps, "search", lambda ph, *a, **k: calls.append(ph) or real(ph, *a, **k)):
            P.write(d, apply=False); d2 = P.build("s", "toy", phrases=1, top=10, missing=True)
        self.assertEqual(calls, []); self.assertEqual(d2["stats"]["parts"], 2)

    # ------------------------------------------------------------ quote guard
    def test_quote_ok_flags(self):
        ok = P.quote_ok
        self.assertTrue(ok("We make investment castings for turbines.", "investment castings"))
        self.assertFalse(ok("", "investment castings")); self.assertFalse(ok(None, "x"))
        self.assertFalse(ok("0001234567 false FY 2025 investment castings", "investment castings"))
        self.assertFalse(ok("Address of principal executive offices; investment castings", "investment castings"))
        self.assertFalse(ok("I.R.S. Employer Identification No. castings", "castings"))
        self.assertFalse(ok("We sell hip implants and joints.", "investment castings"))
        self.assertTrue(ok("We supply ABF film to substrate makers.", "ABF"))        # short phrase: must appear whole
        self.assertFalse(ok("The abfraction rate rose.", "ABF"))
        self.assertTrue(ok("We sell ABFs to substrate makers.", "ABF")); self.assertTrue(ok("We make GPUs.", "GPU"))
        d = self.build()
        self.assertTrue(all(s["quote_ok"] for s in self.part(d)["suppliers"] if s["source"] == "edgar"))

    def test_name_only_verdict_replaces_cik_verdict(self):
        old = [dict(node_id="a", cik="0000000001", name="Acme Inc", verdict="maker", what="", evidence=None, note="")]
        new = [dict(node_id="a", cik=None, name="Acme Inc", verdict="unrelated", what="", evidence=None, note="x"),
               dict(node_id="b", cik="0000000009", name="Acme Inc", verdict="maker", what="", evidence=None, note="")]
        m = P.merge_verdicts(old, new)
        self.assertEqual([(v["node_id"], v["verdict"]) for v in m], [("a", "unrelated"), ("b", "maker")])

    def test_apply_keeps_identity_from_remaining_rows(self):
        def row(src, tk, ex): return dict(cik="0000000001" if src == "edgar" else None, name="Acme Inc", tickers=tk, exchange=ex, source=src, hits=1, quote="", form=None, filed=None, also_research_maker=False)
        d = dict(parts=[dict(node_id="a", name="A", suppliers=[row("edgar", ["ABC"], "NASDAQ")]), dict(node_id="b", name="B", suppliers=[row("research", [], None)])],
                 companies=[dict(key="0000000001", cik="0000000001", name="Acme Inc", tickers=["ABC"], exchange="NASDAQ", source="edgar", parts=["a", "b"], hits=2)], stats={})
        d["parts"][1]["suppliers"][0]["cik"] = "0000000001"
        t = dict(verdicts=[dict(node_id="a", cik="0000000001", name="Acme Inc", verdict="unrelated", what="", evidence=None, note="n")])
        o = P.apply_triage(d, t)
        self.assertEqual(o["companies"][0]["source"], "research"); self.assertEqual(o["companies"][0]["tickers"], [])
        self.assertEqual(P.apply_triage(o, dict(verdicts=[]))["companies"][0]["tickers"], ["ABC"])

    def test_list(self):
        P.write(self.build()); self.assertIn("s/toy", P.list_parts()[0])

if __name__ == "__main__":
    unittest.main()


class RedactEmails(unittest.TestCase):
    def test_redacts_nested_strings(self):
        from engine.discovery.parts import redact_emails
        d = {"parts": [{"suppliers": [{"quote": "Contact j.doe@example.com for the report", "hits": 3}]}], "n": 1}
        out = redact_emails(d)
        self.assertEqual(out["parts"][0]["suppliers"][0]["quote"], "Contact [email removed] for the report")
        self.assertEqual(out["parts"][0]["suppliers"][0]["hits"], 3)
        self.assertEqual(out["n"], 1)


class TrimQuotes(unittest.TestCase):
    def test_short_quote_unchanged(self):
        from engine.discovery.parts import trim_quote
        self.assertEqual(trim_quote("We make SCR catalysts.", "SCR"), "We make SCR catalysts.")

    def test_long_quote_capped_around_phrase(self):
        from engine.discovery.parts import trim_quote, QUOTE_MAX
        q = "x " * 5000 + "we manufacture SCR catalyst modules " + "y " * 5000
        out = trim_quote(q, "SCR")
        self.assertLessEqual(len(out), QUOTE_MAX + 6)
        self.assertIn("SCR catalyst", out)
        self.assertEqual(trim_quote(out, "SCR"), out)     # trimming again leaves it where it is (no drift on each rewrite)

    def test_trim_quotes_walks_rows(self):
        from engine.discovery.parts import trim_quotes, QUOTE_MAX
        d = {"parts": [{"suppliers": [{"quote": "z" * 100000, "phrase": "abc"}], "rejected": [{"quote": "w" * 5000}]}]}
        trim_quotes(d)
        self.assertLessEqual(len(d["parts"][0]["suppliers"][0]["quote"]), QUOTE_MAX + 6)
        self.assertLessEqual(len(d["parts"][0]["rejected"][0]["quote"]), QUOTE_MAX + 6)
