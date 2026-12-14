"""Tests for the EDGAR parts builder. Offline: search, quotes, fetch and profile are mocked from fixtures.
Run: python -m unittest discover -s tests -t ."""
import copy, io, json, os, tempfile, unittest
from unittest import mock
from engine import config
from engine.discovery import parts as P, product_search as ps, sec_search
from engine.ingestion.market_data import licensing as LIC
from engine.ingestion.sec import identity as ID

FIX = os.path.join(config.ROOT, "tests", "fixtures", "parts")
def fx(n): return json.load(open(os.path.join(FIX, n)))

from tests.test_listing_identity import sec_doc, subs
# synthetic SEC filings for the toy filers (A2: the security type of a ticker comes from a cover page): a 10-Q whose cover
# page types ALPH (CIK 1) and BETA (CIK 2) common stock; BETA-B is on no cover page, so it is never the equity line
PARTS_SUBS = {"1": subs(("10-Q", "2026-05-01", "0000000001-26-000001", "")), "2": subs(("10-Q", "2026-05-01", "0000000002-26-000001", ""))}
PARTS_COVERS = {"0000000001-26-000001": [("Common Stock", "ALPH", "NYSE")], "0000000002-26-000001": [("Common Stock", "BETA", "NASDAQ")]}
def doc(url): return sec_doc(url, PARTS_SUBS, PARTS_COVERS)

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
        def fetch(url, **k): return doc(url) or json.dumps(fx("tickers_exchange.json")).encode()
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

    def test_report_writes_research_symbols_with_their_exchange(self):
        # D1: a research row without a CIK shows EXCHANGE:SYMBOL; an SEC filer shows SEC's tickers. A research symbol with no
        # usable exchange (a placeholder such as "unknown") is not printed at all: it cannot be checked, and a bare symbol reads
        # as a US ticker (D1 round 3; it used to print bare)
        self.assertEqual(P.tk(dict(tickers=["MTX"], exchange="XETRA", source="research")), "XETRA:MTX")
        self.assertEqual(P.tk(dict(tickers=["MTX"], exchange="NYSE", cik="0000891014", source="edgar")), "MTX")
        self.assertEqual(P.tk(dict(tickers=["ACCV"], exchange="unknown", source="research")), "no ticker")
        self.assertEqual(P.tk(dict(tickers=[], source="research")), "no ticker")
        # rows written by research_identity: SEC tickers bare, research listings as EXCHANGE:SYMBOL, a parent listing named as one
        self.assertEqual(P.tk(dict(cik="0001854640", tickers=["CGAU"], listings=["TSX:CG", "NYSE:CGAU"], source="research")), "CGAU, TSX:CG")
        self.assertEqual(P.tk(dict(tickers=["CAT"], exchange="NYSE", listings=[], parent_listing="NYSE:CAT", source="research")), "parent NYSE:CAT")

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
        old = P.expand_identity(LIC.read_json(P.parts_path("s", "toy")))     # written with each CIK's status once (compact_identity)
        self.assertEqual([p["node_id"] for p in old["parts"]], ["castings"])
        calls = []
        real = ps.search
        with mock.patch.object(ps, "search", lambda ph, *a, **k: calls.append(ph) or real(ph, *a, **k)):
            d = P.build("s", "toy", phrases=1, top=10, nodes=["extra"], merge=True)
        self.assertEqual(set(calls), {"extra"})
        self.assertEqual([p["node_id"] for p in d["parts"]], ["castings", "extra"])
        d = P.slim_identity(d)                       # as it is written (R5 F25: the fields no page reads are left out)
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

class TestSplitResearchRows(unittest.TestCase):
    """D1 finding 1: a composite research row the chain split into one maker per company ("Chlor-alkali majors: Olin, OxyChem,
    Westlake, Dow") becomes one parts row per company with its own CIK; an EDGAR filer already on the part is not added twice,
    and the composite's company row goes."""
    COMP = "Chlor-alkali majors: Olin, OxyChem, Westlake, Dow (HCl and caustic)"

    def test_split(self):
        split = lambda name, **k: dict(name=name, node_id="acids", verdict="keep_flagged", split_from=self.COMP, label=self.COMP, makes="HCl and caustic", **k)
        chain = dict(makers=[split("Olin", cik="0000074303", ticker="OLN", exchange="NYSE"), split("OxyChem", status="subsidiary"),
                             split("Westlake", cik="0001262823", ticker="WLK", exchange="NYSE"), split("Dow", cik="0001751788", ticker="DOW", exchange="NYSE")],
                     splits=[dict(node_id="acids", name=self.COMP, into=["Olin", "OxyChem", "Westlake", "Dow"])])
        comp = dict(cik=None, name=self.COMP, tickers=[], exchange=None, source="research", hits=0, also_research_maker=True, triage=None)
        dow = dict(cik="0001751788", name="Dow Inc.", tickers=["DOW"], exchange="NYSE", source="edgar", hits=3, also_research_maker=False, triage="maker")
        d = dict(parts=[dict(node_id="acids", name="Acids", suppliers=[dow, comp])], stats={},
                 companies=[dict(key="name:" + P.norm(self.COMP), name=self.COMP, parts=["acids"]), dict(key="0001751788", name="Dow Inc.", parts=["acids"])])
        self.assertEqual(P.split_research_rows(d, chain), 1)
        rows = {r["name"]: r for r in d["parts"][0]["suppliers"]}
        self.assertEqual(sorted(rows), ["Dow Inc.", "Olin", "OxyChem", "Westlake"])
        self.assertTrue(rows["Dow Inc."]["also_research_maker"])
        self.assertEqual((rows["Olin"]["cik"], rows["OxyChem"]["cik"], rows["Westlake"]["cik"]), ("0000074303", None, "0001262823"))
        self.assertEqual(sorted(c["key"] for c in d["companies"]), ["0000074303", "0001262823", "0001751788", "name:oxychem"])
        self.assertEqual(P.split_research_rows(d, chain), 0)          # nothing left to split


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


class CompactIdentity(unittest.TestCase):
    """The SEC listing and reporting status of a CIK is written once per dataset, not on every supplier, rejected and buyer row
    (the site JSON had doubled in size): compact_identity on write, expand_identity on load, exactly inverse."""
    LS = dict(status="exchange_listed", exchange="NYSE", source="x")
    RS = dict(status="reporting", date="2026-11-01")
    def data(self):
        return dict(chain="c", sector="s", parts=[
            dict(node_id="n1", suppliers=[dict(cik="0000000001", name="A", listing_status=self.LS, reporting_status=self.RS),
                                          dict(cik=None, name="Research row", listing_status=None),
                                          dict(cik="0000000003", name="B (no status key)")],
                 rejected=[dict(cik="0000000001", name="A", listing_status=dict(self.LS, status="otc"), reporting_status=self.RS)],
                 buyers=[dict(cik="0000000002", name="Buyer", listing_status=self.LS, reporting_status=None)]),
            dict(node_id="n2", suppliers=[dict(cik="1", name="A", listing_status=self.LS, reporting_status=self.RS),
                                          dict(cik="0000000003", name="B", listing_status=self.LS, reporting_status=self.RS)])],
            companies=[dict(cik="0000000001", name="A", listing_status=self.LS, reporting_status=self.RS)])

    def test_round_trip_and_what_is_written(self):
        d = self.data()
        c = P.compact_identity(copy.deepcopy(d))
        want = copy.deepcopy(d); want["parts"][0]["suppliers"][2].update(listing_status=None, reporting_status=None)
        self.assertEqual(P.expand_identity(json.loads(json.dumps(c))), want)     # a row of a CIK that had no status reads null
        a1, r0, b = c["parts"][0]["suppliers"][0], c["parts"][0]["rejected"][0], c["parts"][0]["buyers"][0]
        self.assertNotIn("listing_status", a1); self.assertNotIn("reporting_status", a1)       # the company of the CIK gives them
        self.assertEqual(r0["listing_status"]["status"], "otc")                                 # a row that differs keeps its own
        self.assertIsNone(c["parts"][0]["suppliers"][2]["listing_status"])                     # a row that had none says null
        self.assertEqual(c["identities"], {"2": dict(listing_status=self.LS), "3": dict(listing_status=self.LS, reporting_status=self.RS)})
        self.assertIsNone(b["reporting_status"])                                                # null stays null
        self.assertEqual(c["parts"][0]["suppliers"][1], dict(cik=None, name="Research row", listing_status=None))

    def test_a_file_without_the_map_is_read_as_it_is(self):
        d = self.data()
        self.assertIs(P.expand_identity(d), d)
        self.assertEqual(P.compact_identity(dict(parts=[dict(node_id="n", suppliers=[dict(cik=None, name="x")])])),
                         dict(parts=[dict(node_id="n", suppliers=[dict(cik=None, name="x")])]))

    def test_real_datasets(self):
        import glob
        n = 0
        for f in sorted(glob.glob(os.path.join(config.ROOT, "sectors", "*", "parts", "*.json"))):
            if f.endswith(".triage.json"): continue
            d = P.expand_identity(json.load(open(f)))
            c = P.compact_identity(d)
            # what is written is the slimmed dataset (R5 F25: fields no page reads are left out), read back exactly
            self.assertEqual(P.expand_identity(json.loads(json.dumps(c))), P.slim_identity(d), f)
            self.assertLess(len(json.dumps(c)), len(json.dumps(d)) * 0.9, f)
            n += 1
        if not n: self.skipTest("no parts datasets here")


ID_FIX = os.path.join(config.ROOT, "tests", "fixtures", "identity", "submissions")

class TestFilerIdentity(T):
    """D1 step 8: an EDGAR filer's tickers come only from SEC's ticker file for its CIK. The symbol full-text search shows in
    a filer's display name is historical ("BARNES GROUP INC (B)": B is Barrick Mining's now), so it becomes a former ticker,
    and the row carries the listing status SEC's submissions give (delisted, with the 25-NSE that shows it)."""
    BARNES = "0000009984"

    def setUp(self):
        super().setUp()
        self.search_data = copy.deepcopy(self.search_data)
        self.search_data["investment castings"]["make"].append(dict(cik=self.BARNES, name="BARNES GROUP INC", tickers=["B"], sic="3490", hits=2,
                                                                    latest=dict(form="10-K", date="2024-02-20", url="https://sec.example/barnes.htm")))
        tickers = json.dumps(fx("tickers_exchange.json")).encode()
        def fetch(url, **k):
            if doc(url): return doc(url)
            return b"" if "/submissions/" in url else tickers
        p = mock.patch.object(P, "fetch", fetch); p.start(); self.addCleanup(p.stop)

    def barnes(self, d): return next(s for s in self.part(d)["suppliers"] if s["cik"] == self.BARNES)

    def check_barnes(self, row):
        self.assertEqual(row["tickers"], []); self.assertEqual(row["former_tickers"], ["B"])
        ls = row["listing_status"]
        self.assertEqual((ls["status"], ls["date"], ls["form"], ls["accession"]), ("delisted", "2025-01-27", "25-NSE", "0000876661-25-000052"))
        self.assertTrue(ls["url"].startswith("https://www.sec.gov/Archives/edgar/data/9984/"))

    def test_no_historical_ticker_fallback(self):
        d = self.build()
        self.check_barnes(self.barnes(d))
        self.check_barnes(next(c for c in d["companies"] if c["cik"] == self.BARNES))
        s = {x["cik"]: x for x in self.part(d)["suppliers"] if x["cik"]}
        self.assertEqual((s["0000000002"]["tickers"], s["0000000002"]["former_tickers"]), (["BETA", "BETA-B"], []))
        self.assertEqual((s["0000000001"]["listing_status"]["status"], s["0000000001"]["equity_ticker"]), ("exchange_listed", "ALPH"))
        self.assertEqual((s["0000000002"]["equity_ticker"], s["0000000002"]["equity_reason"]), ("BETA", None))
        self.assertEqual(self.part(d)["buyers"][0]["former_tickers"], [])
        self.assertIn("BARNES GROUP INC (reporting: terminated 2025-02-06 (15-12G 0001140361-25-003281); equity: delisted 2025-01-27 "
                      "(25-NSE 0000876661-25-000052); former ticker B) 2 hits", P.report(d))

    def test_no_quote_key_from_a_research_or_historical_symbol(self):
        seen = []
        with mock.patch.object(P, "unlicensed_quotes", lambda tk: seen.append(set(tk)) or {}):
            self.build()
        self.assertTrue(seen); self.assertNotIn("B", set().union(*seen)); self.assertNotIn("BETA-B", set().union(*seen))

    def test_refresh_identity_brings_an_old_dataset_up_to_the_rules(self):
        d = self.build()
        old = copy.deepcopy(d)
        for r in [self.barnes(old)] + [c for c in old["companies"] if c["cik"] == self.BARNES]:
            r.update(tickers=["B"], former_tickers=[], listing_status=None)
        bc = next(c for c in old["companies"] if c["cik"] == self.BARNES); bc["market_cap_usd"] = 1.0
        old["stats"]["with_tickers"] += 1
        new = P.refresh_identity(old, on=d["generated"])
        self.check_barnes(self.barnes(new)); self.check_barnes(next(c for c in new["companies"] if c["cik"] == self.BARNES))
        self.assertIsNone(next(c for c in new["companies"] if c["cik"] == self.BARNES)["market_cap_usd"])
        self.assertEqual(new["stats"]["with_tickers"], d["stats"]["with_tickers"])
        self.assertEqual(self.barnes(old)["tickers"], ["B"])                # the input is not changed
        self.assertEqual(new["generated"], old["generated"])

    def test_refresh_identity_follows_a_corrected_chain_maker(self):
        """D1 step 12: a research row whose chain maker was corrected for identity takes the maker's current CIK and symbols;
        its company row is re-keyed with the old SIC and sizes cleared, or dropped when that CIK already has a company row."""
        d = self.build()
        chain = fx("chain.json"); m = next(x for x in chain["makers"] if x["name"] == "Intl Foundry")
        m.pop("listing"); m.update(cik="0000000007", former_tickers=["INTLF"])
        new = P.refresh_identity(d, on=d["generated"], chain=chain)
        r = next(x for x in self.part(new)["suppliers"] if x["name"] == "Intl Foundry")
        self.assertEqual((r["cik"], r["tickers"], r["exchange"]), ("0000000007", [], None))
        keys = [c["key"] for c in new["companies"]]
        self.assertIn("0000000007", keys); self.assertNotIn("name:intlfoundry", keys)
        c = next(c for c in new["companies"] if c["key"] == "0000000007")
        self.assertEqual((c["cik"], c["tickers"], c["sic"], c["market_cap_usd"]), ("0000000007", [], None, None))
        m["cik"] = "0000000002"                                              # now names a CIK that has an EDGAR company row
        keys = [c["key"] for c in P.refresh_identity(d, on=d["generated"], chain=chain)["companies"]]
        self.assertNotIn("name:intlfoundry", keys); self.assertEqual(keys.count("0000000002"), 1)
        # an uncorrected chain changes nothing beyond the plain identity refresh
        self.assertEqual(P.refresh_identity(d, on=d["generated"], chain=fx("chain.json")), P.refresh_identity(d, on=d["generated"]))

    def test_identity_command_rewrites_the_stored_dataset(self):
        d = self.build(); self.barnes(d).update(tickers=["B"], former_tickers=[])
        P.write(d, apply=False)
        with mock.patch("sys.stdout", new=io.StringIO()): P.main(["identity", "s", "toy"])
        self.check_barnes(self.barnes(P.load_dataset("s", "toy")))

    def test_unreadable_ticker_file_writes_nothing(self):
        with mock.patch.object(P, "fetch", lambda url, **k: (_ for _ in ()).throw(OSError("offline"))):
            with self.assertRaises(SystemExit) as e: self.build()
        self.assertIn("company_tickers_exchange.json", str(e.exception))

    def test_falls_back_to_company_tickers_json(self):
        """D1 finding 15: when company_tickers_exchange.json cannot be read but company_tickers.json can, the build goes on
        with SEC's CIK-to-ticker rows (exchanges unknown, file order kept) and the listing statuses from the submissions."""
        tick = fx("tickers_exchange.json")
        plain = json.dumps({str(i): dict(cik_str=r[0], ticker=r[2], title=r[1]) for i, r in enumerate(tick["data"])}).encode()
        def fetch(url, **k):
            if url == ID.TICKERS_URL: raise OSError("offline")
            if url == ID.COMPANY_TICKERS_URL: return plain
            p = os.path.join(ID_FIX, url.rsplit("/", 1)[-1])
            return open(p, "rb").read() if os.path.exists(p) else b""
        with mock.patch.object(P, "fetch", fetch):
            d = self.build()
            by_cik, _ = P.ticker_tables()
        self.check_barnes(self.barnes(d))
        s = {x["cik"]: x for x in self.part(d)["suppliers"] if x["cik"]}
        self.assertEqual(s["0000000002"]["tickers"], ["BETA", "BETA-B"])
        self.assertEqual(s["0000000001"]["listing_status"]["url"], ID.COMPANY_TICKERS_URL)
        self.assertIsNone(by_cik["0000000002"]["exchange"])

    def test_identity_refresh_does_not_depend_on_the_run_date(self):
        """D1 findings 4 and 13: no listing status carries the run date, so a refresh on another day writes the same file."""
        d = self.build()
        self.assertEqual(json.dumps(P.refresh_identity(d, on="2027-03-01"), sort_keys=True),
                         json.dumps(P.refresh_identity(d, on=d["generated"]), sort_keys=True))
        self.assertNotIn("2027-03-01", json.dumps(P.refresh_identity(d, on="2027-03-01")))


class TestResearchRowIdentity(T):
    """D1 (round 3): a research maker's row with a CIK carries only the tickers SEC's ticker file gives that CIK; its research
    symbols become EXCHANGE:SYMBOL listings paired by position, or a subsidiary's parent listing. Centerra Gold (CIK 1854640)
    is "CG / CGAU" on "TSX / NYSE" in the research, and SEC gives CG to Carlyle (1527166): the row shows CGAU and TSX:CG.
    A foreign research symbol never matches a US filer with the same ticker (Euronext Paris AI is Air Liquide, US AI is C3.ai)."""
    CENTERRA, CARLYLE, C3 = "0001854640", "0001527166", "0001577526"

    def setUp(self):
        super().setUp()
        tick = fx("tickers_exchange.json")
        tick["data"] = tick["data"] + [[1527166, "Carlyle Group Inc.", "CG", "Nasdaq"], [1854640, "Centerra Gold Inc.", "CGAU", "NYSE"],
                                       [1577526, "C3.ai, Inc.", "AI", "NYSE"]]
        body = json.dumps(tick).encode()
        p = mock.patch.object(P, "fetch", lambda url, **k: doc(url) or (b"" if "/submissions/" in url else body)); p.start(); self.addCleanup(p.stop)
        self.chain = fx("chain.json")
        self.chain["makers"] += [
            dict(name="Centerra Gold (Langeloth Metallurgical Facility)", node_id="castings", verdict="keep", ticker="CG / CGAU", exchange="TSX / NYSE", cik="0001854640"),
            dict(name="Air Liquide", node_id="castings", verdict="keep", ticker="AI", exchange="Euronext Paris"),
            dict(name="Solar Turbines Incorporated", node_id="castings", verdict="keep", ticker="CAT", exchange="NYSE", status="subsidiary", parent="Caterpillar Inc, NYSE:CAT")]
        json.dump(self.chain, open(os.path.join(self.tmp.name, "sectors", "s", "chains", "toy.json"), "w"))
        self.search_data = copy.deepcopy(self.search_data)
        self.search_data["investment castings"]["make"].append(dict(cik=self.C3, name="C3.ai, Inc.", tickers=["AI"], sic="7372", hits=1,
                                                                    latest=dict(form="10-K", date="2026-06-20", url="https://sec.example/c3.htm")))

    def row(self, d, name): return next(s for s in self.part(d)["suppliers"] if s["name"] == name)

    def check_centerra(self, r):
        self.assertEqual((r["cik"], r["tickers"], r["listings"]), (self.CENTERRA, ["CGAU"], ["TSX:CG", "NYSE:CGAU"]))
        self.assertNotIn("CG", r["tickers"]); self.assertEqual((r["listing_status"]["status"], r["equity_ticker"]), ("exchange_listed", "CGAU"))
        self.assertEqual(P.tk(r), "CGAU, TSX:CG")

    def test_research_row_with_a_cik_gets_only_sec_tickers(self):
        d = self.build()
        self.check_centerra(self.row(d, "Centerra Gold (Langeloth Metallurgical Facility)"))
        self.check_centerra(next(c for c in d["companies"] if c["key"] == self.CENTERRA))
        rep = P.report(d)
        self.assertIn("Centerra Gold (Langeloth Metallurgical Facility) (CGAU, TSX:CG)", rep); self.assertNotIn("(CG, CGAU)", rep)

    def test_foreign_research_symbol_does_not_match_a_us_filer(self):
        d = self.build()
        al, c3 = self.row(d, "Air Liquide"), next(s for s in self.part(d)["suppliers"] if s["cik"] == self.C3)
        self.assertEqual((al["source"], al["cik"], al["listings"]), ("research", None, ["Euronext Paris:AI"]))
        self.assertFalse(c3["also_research_maker"])
        self.assertEqual(P.tk(al), "Euronext Paris:AI")
        self.assertTrue(next(c for c in d["companies"] if c["key"] == self.C3)["new_to_engine"])   # Air Liquide's AI is not its ticker

    def test_subsidiary_shows_its_parent_listing_not_a_ticker(self):
        r = self.row(self.build(), "Solar Turbines Incorporated")
        self.assertEqual((r["cik"], r["listings"], r["parent_listing"]), (None, [], "NYSE:CAT"))
        self.assertEqual(P.tk(r), "parent NYSE:CAT")

    def test_refresh_identity_converts_rows_written_before_the_rule(self):
        d = self.build()
        old = copy.deepcopy(d)
        for x in [self.row(old, "Centerra Gold (Langeloth Metallurgical Facility)")] + [c for c in old["companies"] if c["key"] == self.CENTERRA]:
            x.update(tickers=["CG", "CGAU"], exchange="TSX / NYSE"); x.pop("listings"); x.pop("parent_listing")
        for chain in (self.chain, None):              # from the chain's maker record, or from the row's own symbols
            new = P.refresh_identity(old, on=d["generated"], chain=chain)
            self.check_centerra(self.row(new, "Centerra Gold (Langeloth Metallurgical Facility)"))
            self.check_centerra(next(c for c in new["companies"] if c["key"] == self.CENTERRA))
            self.assertEqual(P.refresh_identity(new, on=d["generated"], chain=chain), new)        # idempotent
