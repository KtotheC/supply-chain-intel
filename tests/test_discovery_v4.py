"""Tests for the discovery import (richer workflow output), evidence classes, scenarios, candidate records.
Offline: the SEC ticker table is mocked; chain files and research output go to a temporary directory.
Run: python -m unittest discover -s tests -t ."""
import copy, json, os, tempfile, unittest
from unittest import mock
from engine import config
from engine.discovery import recursive as R, candidates as CD
from engine.ingestion.market_data import licensing as LIC
from engine.ingestion.sec import identity as ID
from engine.valuation import scenarios as SC

FIX = os.path.join(config.ROOT, "tests", "fixtures", "discovery")
RESEARCH = os.path.join(FIX, "research_discovery.json")


def offline_identity():
    """An SEC identity with no ticker rows and no submissions, that refuses any fetch: the tests never reach SEC."""
    def no_fetch(url): raise AssertionError(f"test tried to fetch {url}")
    return ID.Identity(rows=[], submissions={}, fetch=no_fetch)

class Temp(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        os.makedirs(os.path.join(self.tmp.name, "sectors", "t", "site"))
        for p in (mock.patch.object(config, "ROOT", self.tmp.name),
                  mock.patch.object(config, "sector_dir", lambda s: os.path.join(self.tmp.name, "sectors", s)),
                  mock.patch.object(R, "sec_tickers", lambda: ({}, {})),
                  mock.patch.object(ID, "_DEFAULT", offline_identity())):
            p.start(); self.addCleanup(p.stop)

    def write(self, name, obj):
        p = os.path.join(self.tmp.name, name)
        with open(p, "w") as f: json.dump(obj, f)
        return p

    def research(self):
        return json.load(open(RESEARCH))


class TestScenarios(unittest.TestCase):
    def test_margin_dilution_eps_and_values(self):
        s = SC.scenario(dict(revenue_2030_usd=500e6, net_margin_2030=0.2, shares_now=100e6, dilution=0.1), pe=(10, 20))
        self.assertAlmostEqual(s["net_income_2030_usd"], 100e6)
        self.assertAlmostEqual(s["shares_2030"], 110e6)
        self.assertAlmostEqual(s["eps_2030"], 100e6 / 110e6)
        self.assertEqual([v["equity_value_usd"] for v in s["values"]], [1e9, 2e9])
        self.assertIn("500.0M", s["basis"])

    def test_net_income_given_wins(self):
        s = SC.scenario(dict(revenue_2030_usd=1e9, net_margin_2030=0.5, net_income_2030_usd=50e6, shares_2030=10e6))
        self.assertEqual(s["net_income_2030_usd"], 50e6)
        self.assertEqual(s["eps_2030"], 5.0)
        self.assertIn("differs", s["basis"])

    def test_missing_inputs_stay_missing(self):
        s = SC.scenario(dict(revenue_2030_usd=500e6))
        self.assertIsNone(s["net_income_2030_usd"]); self.assertIsNone(s["eps_2030"])
        self.assertIn("net_margin_2030", s["missing"]["net_income_2030_usd"])
        self.assertTrue(all(v["equity_value_usd"] is None and v["reason"] for v in s["values"]))
        s = SC.scenario(dict(net_income_2030_usd=10e6))          # no share count: equity value, but no EPS
        self.assertIsNone(s["eps_2030"]); self.assertIn("shares_2030", s["missing"])
        self.assertEqual(s["values"][0]["equity_value_usd"], 100e6); self.assertIsNone(s["values"][0]["per_share_usd"])
        self.assertIsNone(SC.scenario({})["net_income_2030_usd"])
        self.assertIsNone(SC.scenario(None)["net_income_2030_usd"])

    def test_bad_inputs(self):
        self.assertIn("fraction", SC.scenario(dict(revenue_2030_usd=1e8, net_margin_2030=12))["missing"]["net_income_2030_usd"])
        self.assertIsNone(SC.scenario(dict(revenue_2030_usd=float("nan"), net_margin_2030=0.1))["net_income_2030_usd"])
        s = SC.scenario(dict(net_income_2030_usd=-5e6, shares_2030=1e6))
        self.assertTrue(all(v["equity_value_usd"] is None and "not positive" in v["reason"] for v in s["values"]))
        self.assertIsNone(SC.scenario(dict(net_income_2030_usd=True))["net_income_2030_usd"])
        self.assertIsNone(SC.scenario(dict(net_income_2030_usd=1e6, shares_2030=0))["eps_2030"])

    def test_reverse_arithmetic_with_dilution(self):
        r = SC.reverse(1e9, shares_now=100e6, shares_2030=120e6, outcomes=(2, 3), pe=(10, 20), net_margin=0.1, net_debt_usd=2e8)
        self.assertTrue(r["dilution_applied"]); self.assertAlmostEqual(r["share_scale"], 1.2)
        n3 = r["needs"][1]
        self.assertAlmostEqual(n3["equity_value_needed_usd"], 3.6e9)
        self.assertAlmostEqual(n3["enterprise_value_needed_usd"], 3.8e9)
        self.assertAlmostEqual(n3["by_pe"][0]["net_income_needed_usd"], 360e6)
        self.assertAlmostEqual(n3["by_pe"][1]["revenue_needed_usd"], 1.8e9)
        self.assertIn("3 x $1.00B x 1.200 = $3.60B", n3["basis"])
        self.assertIn("dilution", r["basis"])

    def test_reverse_without_dilution_or_margin(self):
        r = SC.reverse(500e6, shares_now=10e6)                    # shares_2030 missing: no dilution assumed, and it says so
        self.assertFalse(r["dilution_applied"]); self.assertIn("dilution not applied", r["basis"])
        self.assertEqual(r["needs"][0]["equity_value_needed_usd"], 1e9)
        self.assertEqual(r["outcomes"], [2, 3, 5, 10]); self.assertEqual(r["pe"], [10, 15, 20, 25])
        b = r["needs"][0]["by_pe"][0]
        self.assertIsNone(b["revenue_needed_usd"]); self.assertEqual(b["revenue_reason"], "no net margin given")
        self.assertIn("error", SC.reverse(None)); self.assertIn("error", SC.reverse(0)); self.assertIn("error", SC.reverse(-5))

    def test_reverse_scenarios_reach(self):
        cases = dict(bear=dict(net_income_2030_usd=20e6, shares_2030=10e6), base=dict(revenue_2030_usd=400e6, net_margin_2030=0.1, shares_2030=10e6),
                     bull=dict(net_income_2030_usd=100e6, shares_2030=10e6), none=dict(revenue_2030_usd=1))
        r = SC.reverse(100e6, shares_now=10e6, shares_2030=10e6, pe=(10, 20), scenarios=cases)
        s = r["scenarios"]
        self.assertEqual([x["reaches"] for x in s["bear"]["by_pe"]], [[2], [2, 3]])        # 200M / 100M = 2x, 400M = 4x
        self.assertEqual([x["reaches"] for x in s["base"]["by_pe"]], [[2, 3], [2, 3, 5]])    # 40M x 10 = 4x, x 20 = 8x
        self.assertEqual(s["base"]["by_pe"][0]["multiple_of_market_cap"], 4.0)
        self.assertEqual(s["base"]["by_pe"][0]["reaches"], [2, 3])
        self.assertEqual(s["bull"]["by_pe"][1]["reaches"], [2, 3, 5, 10])
        self.assertAlmostEqual(s["bear"]["pe_needed"][3], 3 * 100e6 / 20e6)
        self.assertIsNone(s["none"]["by_pe"][0]["multiple_of_market_cap"]); self.assertTrue(s["none"]["by_pe"][0]["reason"])
        self.assertEqual(s["none"]["by_pe"][0]["reaches"], []); self.assertIsNone(s["none"]["pe_needed"][3])

    def test_scenario_own_dilution_lowers_multiple(self):
        r = SC.reverse(100e6, shares_now=10e6, pe=(10,), scenarios=dict(base=dict(net_income_2030_usd=40e6, shares_2030=20e6)))
        self.assertAlmostEqual(r["scenarios"]["base"]["by_pe"][0]["multiple_of_market_cap"], 2.0)   # 400M / (100M x 2)


class TestEvidenceClasses(unittest.TestCase):
    def test_norm_class(self):
        w = []
        self.assertEqual(R.norm_class("verified", w), "verified"); self.assertEqual(R.norm_class(" Unknown ", w), "unknown"); self.assertEqual(w, [])
        self.assertEqual(R.norm_class("rumour", w, "x"), "hypothesis"); self.assertEqual(R.norm_class(None, w, "y"), "hypothesis")
        self.assertIn("rumour", w[0]); self.assertIn("no class", w[1])


class TestImportDiscovery(Temp):
    def imp(self, r=None, chain="fx"):
        return R.import_discovery("t", chain, self.write("r.json", r) if r is not None else RESEARCH)

    def test_creates_chain_with_nodes_levels_and_attributes(self):
        c = self.imp()
        self.assertEqual(c["title"], "Fixture photonic laser chain")
        self.assertIn("photonic", c["context"]); self.assertIn("laser", c["context"]); self.assertNotIn("chain", c["context"])
        self.assertEqual(c["end_demand"][0]["metric"], "Example AI cluster GW")
        lv = {n["id"]: n["level"] for n in c["nodes"]}
        self.assertEqual((lv["xcvr"], lv["laser-chips"], lv["inp-substrates"], lv["inp-ingots"], lv["indium-ore"]), (1, 2, 3, 4, 5))   # past level 4: parent + 1
        n = R.node(c, "laser-chips")
        for k in ("kind", "product", "content_per_parent", "demand_growth_2030", "capacity", "expansions", "qualification", "substitutes",
                  "shortage_evidence", "pricing_power", "terminal", "phrases", "priority"):
            self.assertTrue(n.get(k) not in (None, "", [], {}), k)
        self.assertEqual(n["priority"], "high"); self.assertTrue(n["researched"]); self.assertEqual(n["target"], "laser-chips")
        self.assertIn("Silicon photonics", n["substitution"]); self.assertIn("partial", n["substitution"])   # old string kept alongside the list
        self.assertEqual([s["id"] for s in n["suppliers"]], ["inp-substrates", "process-gas"])
        self.assertEqual([s["id"] for s in n["expansion_equipment"]], ["ion-implanter"])
        self.assertEqual(R.node(c, "xcvr")["substitution"], "copper short reach")     # a map string is not replaced

    def test_old_substitution_string_is_kept(self):
        r = self.research(); r["map"]["nodes"][1]["substitution"] = "hand written"
        self.assertEqual(R.node(self.imp(r), "laser-chips")["substitution"], "hand written")

    def test_unresearched_children_and_terminal(self):
        c = self.imp()
        k = R.node(c, "ion-implanter")
        self.assertFalse(k["researched"]); self.assertEqual(k["parents"], ["laser-chips"]); self.assertEqual(k["level"], 3); self.assertEqual(k["kind"], "equipment")
        self.assertEqual(k["what"], "needed to add wafer lines")
        g = R.node(c, "process-gas")
        self.assertEqual(g["terminal"], {"is_terminal": True, "reason": "commodity gas"})
        self.assertEqual(R.node(c, "indium-ore")["terminal"]["reason"], "mined byproduct; cannot be decomposed")
        self.assertTrue(R.node(c, "inp-substrates")["researched"])              # a researched child is not turned back into a stub

    def test_parents_are_unioned_and_existing_chain_kept(self):
        c0 = R.load("t", "fx"); c0["nodes"].append(dict(id="laser-chips", level=2, parents=["other-parent"], name="Laser chips", priority="medium", extra="keep"))
        c0["makers"].append(dict(name="Old Co", node_id="laser-chips", verdict="keep", found_by=["sec"], status="public")); R.save("t", c0)
        c = self.imp()
        n = R.node(c, "laser-chips")
        self.assertEqual(sorted(n["parents"]), ["other-parent", "xcvr"]); self.assertEqual(n["extra"], "keep"); self.assertEqual(n["priority"], "high")
        self.assertIn("Old Co", [m["name"] for m in c["makers"]])

    def test_makers_and_verifier_checks(self):
        c = self.imp()
        by = {m["name"]: m for m in c["makers"]}
        a = by["Alpha Photonics Inc"]
        self.assertEqual(a["verdict"], "keep"); self.assertEqual(a["found_by"], ["research"]); self.assertEqual(a["node_id"], "laser-chips")
        self.assertEqual((a["market_cap_usd"], a["market_cap_date"], a["market_cap_source"]), (450000000, "2026-12-01", "https://example.com/mc1"))
        self.assertEqual(a["product_check"], "confirmed"); self.assertEqual(a["product_evidence"]["class"], "verified"); self.assertIn("still listed", a["listing_check"])
        self.assertEqual(a["agreement_checks"][0]["status"], "confirmed"); self.assertEqual(a["class_corrections"], ["Capacity claim is an industry report, not verified"])
        self.assertEqual(a["corrections"], "Capacity was overstated"); self.assertEqual(a["cik"], "0009876543")
        self.assertEqual(by["Beta Lasers KK"]["verdict"], "drop"); self.assertEqual(by["Gamma Optics GmbH"]["verdict"], "not_checked")
        self.assertEqual(by["Example Wafer Co"]["verdict"], "keep_flagged"); self.assertIsNone(by["Example Wafer Co"].get("market_cap_usd"))
        self.assertEqual([d["name"] for d in c["dropped"]], ["Beta Lasers KK"]); self.assertEqual(c["dropped"][0]["product_check"], "refuted")
        self.assertTrue(R.is_dropped(c, dict(name="Beta Lasers KK", node_id="laser-chips")))

    def test_research_makers_rank_as_research_over_sec(self):
        c0 = R.load("t", "fx"); c0["nodes"].append(dict(id="laser-chips", level=2, parents=["xcvr"], name="Laser chips"))
        c0["makers"].append(dict(name="Gamma Optics GmbH", node_id="laser-chips", verdict="sec_candidate", found_by=["sec"], makes="sec guess", status="public")); R.save("t", c0)
        m = next(x for x in self.imp()["makers"] if x["name"] == "Gamma Optics GmbH")
        self.assertEqual(m["makes"], "InP laser bars"); self.assertEqual(m["verdict"], "sec_candidate"); self.assertEqual(sorted(m["found_by"]), ["research", "sec"])

    def test_dropped_maker_is_never_revived_by_a_later_check(self):
        c = self.imp()
        r = self.research(); r["verify"][0]["checks"].append(dict(node_id="laser-chips", name="Beta Lasers KK", verdict="keep", product="confirmed"))
        c = self.imp(r)
        self.assertEqual(next(m for m in c["makers"] if m["name"] == "Beta Lasers KK")["verdict"], "drop")

    def test_market_cap_without_date_warns_and_older_date_does_not_overwrite(self):
        r = self.research(); r["verify"][0]["checks"][0].update(market_cap_date="", market_cap_usd=1)
        c = self.imp(r)
        self.assertTrue(any("has no date" in w for w in c["runs"][-1]["warnings"]))
        c = self.imp(self.research())      # a dated figure now replaces the undated one
        self.assertEqual(next(m for m in c["makers"] if m["name"] == "Alpha Photonics Inc")["market_cap_usd"], 450000000)
        r = self.research(); r["verify"][0]["checks"][0].update(market_cap_date="2026-01-01", market_cap_usd=1)
        c = self.imp(r)
        self.assertEqual(next(m for m in c["makers"] if m["name"] == "Alpha Photonics Inc")["market_cap_usd"], 450000000)

    def test_unmatched_check_is_reported(self):
        r = self.research(); r["verify"][0]["checks"].append(dict(node_id="laser-chips", name="Nobody Ltd", verdict="keep", product="confirmed"))
        c = self.imp(r)
        self.assertTrue(any("Nobody Ltd" in w for w in c["runs"][-1]["warnings"]))
        self.assertNotIn("Nobody Ltd", [m["name"] for m in c["makers"]])

    def test_classes_validated_and_counted(self):
        c = self.imp()
        n = R.node(c, "laser-chips")
        self.assertEqual(n["substitutes"][1]["class"], "hypothesis")                  # 'rumour' -> hypothesis
        self.assertTrue(any("rumour" in w for w in n["warnings"]))
        self.assertEqual(n["class_counts"], {"verified": 3, "calculated": 0, "management_projection": 2, "hypothesis": 3, "unknown": 0})
        self.assertEqual(n["shortage_evidence"][0]["class"], "verified")              # taken from the source when the row has none
        i = R.node(c, "inp-ingots")
        self.assertEqual(i["class_counts"]["unknown"], 2); self.assertEqual(i["qualification"]["class"], "hypothesis")
        self.assertTrue(any("no class" in w for w in i["warnings"]))
        self.assertEqual(R.node(c, "inp-substrates")["demand_growth_2030"]["class"], "unknown")

    def test_investments_shortlist_unexplored_targets_and_run(self):
        c = self.imp()
        self.assertEqual(len(c["customer_investments"]), 1)
        s = c["shortlist"]
        self.assertEqual([x["name"] for x in s["candidates"]], ["Alpha Photonics Inc", "Example Wafer Co"]); self.assertEqual(s["candidates"][0]["evidence_strength"], "strong")
        self.assertFalse(s["candidates"][0]["verifier_dropped"])
        self.assertEqual(s["private_watch"][0]["owner"], "Delta Holding SE"); self.assertEqual(s["rejected"][0]["name"], "Beta Lasers KK"); self.assertEqual(len(s["chain_findings"]), 1)
        self.assertEqual([u["id"] for u in c["unexplored"]], ["ion-implanter", "wet-bench-tools"])
        self.assertEqual(c["targets"], [{"id": "laser-chips", "name": "Indium phosphide laser chips"}])
        run = c["runs"][-1]
        self.assertEqual((run["kind"], run["new_chain"], run["start"], run["node_agents"], run["nodes"]), ("discovery", True, "Example Systems Inc", 3, 3))
        self.assertEqual(len(run["warnings"]), 2)

    def test_unexplored_branch_that_is_later_researched_is_removed(self):
        self.imp()
        r = self.research()
        r["node_research"].append(dict(node=dict(id="wet-bench-tools", name="Wet bench tools", parents=["inp-substrates"], product="tools", demand_growth_2030=dict(value="unknown", **{"class": "unknown"}),
                                                 capacity=dict(value="unknown", **{"class": "unknown"}), qualification=dict(requirements="x"), substitutes=[], terminal=dict(is_terminal=True, reason="generic"), priority="low"),
                                       makers=[], children=[], depth=2, target="laser-chips"))
        r["unexplored"] = [u for u in r["unexplored"] if u["id"] != "wet-bench-tools"]
        c = self.imp(r)
        self.assertEqual([u["id"] for u in c["unexplored"]], ["ion-implanter"])
        self.assertEqual(R.node(c, "wet-bench-tools")["level"], 4)

    def test_reimport_is_idempotent(self):
        a = json.loads(json.dumps(self.imp()))
        b = json.loads(json.dumps(self.imp()))
        self.assertEqual(a, b)
        self.assertEqual(len(b["runs"]), 1)
        self.assertEqual(LIC.read_json(R.chain_path("t", "fx")), b)              # the full copy (private/) is what the engine reads
        pub = json.loads(open(R.chain_path("t", "fx")).read())
        self.assertEqual(pub, LIC.scrub(b))                                     # the tracked copy withholds market caps from quote sites
        self.assertTrue(any(m.get("market_cap_usd") for m in b["makers"]))
        self.assertFalse(any(m.get("market_cap_usd") for m in pub["makers"]))

    def test_reimport_after_verifier_checks_and_changed_file(self):
        self.imp()
        r = self.research(); r["verify"] = []; r["shortlist"]["candidates"][0]["why"] = "newer why"
        c = self.imp(r)      # same research, no checks this time: earlier verdicts stay
        a = next(m for m in c["makers"] if m["name"] == "Alpha Photonics Inc")
        self.assertEqual(a["verdict"], "keep"); self.assertEqual(c["shortlist"]["candidates"][0]["why"], "newer why")
        self.assertEqual(len(c["shortlist"]["candidates"]), 2); self.assertEqual(len(c["runs"]), 2)

    def test_second_run_adds_deeper_nodes_without_losing_the_first(self):
        self.imp()
        r = self.research(); r["node_research"] = r["node_research"][:1]; r["verify"] = []; r["shortlist"] = None
        r["node_research"][0]["children"].append(dict(id="new-child", name="New child", kind="process", relation="input", constrained="yes", terminal=False, recurse=True))
        c = self.imp(r)
        self.assertIn("new-child", [n["id"] for n in c["nodes"]]); self.assertEqual(len(c["shortlist"]["candidates"]), 2)
        self.assertEqual({s["id"] for s in R.node(c, "laser-chips")["suppliers"]}, {"inp-substrates", "process-gas", "new-child"})

    def test_missing_level_and_bad_records_do_not_crash(self):
        r = self.research(); r["map"]["nodes"] = []
        r["node_research"][0]["node"]["parents"] = ["unknown-parent"]; r["node_research"].append({"node": {}, "makers": [], "children": []})
        c = self.imp(r)
        n = R.node(c, "laser-chips")
        self.assertEqual(n["level"], 1); self.assertTrue(any("parent level unknown" in w for w in c["runs"][-1]["warnings"]) and any("no node id" in w for w in c["runs"][-1]["warnings"]))

    def test_cli_and_report(self):
        R.main(["discovery", "t", "fx", RESEARCH])
        text = open(os.path.join(self.tmp.name, "research", "chains", "fx.md")).read()
        for part in ("## Tree", "## Makers by node", "## Researched nodes: ten attributes", "10. **Expansion equipment**", "[management_projection]", "[hypothesis]", "[verified]",
                     "## Upstream tree", "terminal: commodity gas", "terminal: mined byproduct", "unexplored: Wet bench tools `wet-bench-tools` (depth limit)", "not followed: breadth limit",
                     "## Shortlist", "| strong |", "(new to the engine)", "Private makers to watch", "## Dropped by verifiers (1)", "Import warning"):
            self.assertIn(part, text)

    def test_report_still_works_for_a_chain_without_discovery_data(self):
        c = R.load("t", "old"); c["nodes"].append(dict(id="a", level=1, parents=["L0"], name="A", priority="high")); R.save("t", c)
        text = open(R.report("t", "old")).read()
        self.assertIn("## Tree", text); self.assertNotIn("Researched nodes", text)

    def test_site_export_has_attributes_children_and_candidates(self):
        self.imp()
        CD.import_file(os.path.join(FIX, "candidates.json"))
        R.export_site("t")
        d = json.load(open(os.path.join(self.tmp.name, "sectors", "t", "site", "chains.json")))
        n = next(x for x in d["chains"][0]["nodes"] if x["id"] == "laser-chips")
        self.assertTrue(n["researched"]); self.assertEqual(len(n["attrs"]), 10); self.assertEqual([a["n"] for a in n["attrs"]], list(range(1, 11)))
        self.assertEqual({k["id"] for k in n["children"]}, {"inp-substrates", "ion-implanter", "process-gas"})
        self.assertTrue(next(k for k in n["children"] if k["id"] == "process-gas")["terminal"])
        self.assertEqual(next(x for x in d["chains"][0]["nodes"] if x["id"] == "inp-substrates")["unexplored"][0]["reason"], "depth limit")
        self.assertEqual(next(x for x in d["chains"][0]["nodes"] if x["id"] == "xcvr")["attrs"], [])
        self.assertEqual([c["name"] for c in d["candidates"]][0], "Alpha Photonics Inc")


class TestCandidates(Temp):
    def recs(self, name="candidates.json"): return json.load(open(os.path.join(FIX, name)))

    def test_validate_clean_record_has_no_warnings(self):
        r, W, E = CD.validate(self.recs()[0])
        self.assertEqual((W, E), ([], []))
        self.assertEqual(r["financing"]["dilution_risk"], "medium")

    def test_validate_problems(self):
        rec = copy.deepcopy(self.recs()[0])
        rec["market"]["market_cap_usd"].update(value="1.2B", **{"class": "certain"})
        rec["market"]["shares_outstanding"]["value"] = float("nan")
        rec["financing"]["dilution_risk"] = "huge"
        rec["scenarios"]["base"]["net_margin_2030"] = 12
        rec["scenarios"]["base"].pop("class")
        rec["scenarios"]["extra"] = dict(revenue_2030_usd=1)
        rec["commitments"][0]["binding"] = "maybe"; rec["relevant_revenue"]["share_pct"] = 140
        rec["exit_pe"]["mid"] = 0
        r, W, E = CD.validate(rec)
        self.assertEqual(E, [])
        self.assertIsNone(r["market"]["market_cap_usd"]["value"]); self.assertIsNone(r["market"]["shares_outstanding"]["value"])
        self.assertEqual(r["financing"]["dilution_risk"], "unknown"); self.assertIsNone(r["scenarios"]["base"]["net_margin_2030"])
        self.assertEqual(r["scenarios"]["base"]["class"], "hypothesis"); self.assertIsNone(r["commitments"][0]["binding"])
        self.assertIsNone(r["relevant_revenue"]["share_pct"]); self.assertIsNone(r["exit_pe"]["mid"])
        joined = " | ".join(W)
        for part in ("not a usable number", "dilution_risk 'huge'", "not a fraction", "no class", "scenario 'extra'", "binding 'maybe'", "outside 0-100"):
            self.assertIn(part, joined)
        self.assertIn("extra", r["scenarios"])     # unknown keys are kept

    def test_validate_errors_and_defaults(self):
        self.assertEqual(CD.validate({"ticker": "X"})[2], ["record has no name"])
        self.assertTrue(CD.validate("nope")[2])
        r, W, E = CD.validate({"name": "Plain Co", "market": {"market_cap_usd": {"value": 5e8}}})
        self.assertEqual(r["id"], "plain")      # normalized name: legal words dropped
        self.assertTrue(any("no date" in w for w in W)); self.assertEqual(r["market"]["market_cap_usd"]["class"], "hypothesis")
        for k in CD.EVIDENCE: self.assertEqual(r["evidence"][k], [])

    def test_import_and_merge_newer_wins_nothing_dropped(self):
        o = CD.import_file(os.path.join(FIX, "candidates.json"))
        self.assertEqual((len(o["added"]), len(o["merged"]), o["rejected"]), (2, 0, []))
        o = CD.import_file(os.path.join(FIX, "candidates_update.json"))
        self.assertEqual((o["added"], o["merged"]), ([], ["Alpha Photonics Inc"]))
        a = next(r for r in CD.load() if r["ticker"] == "APHO")
        self.assertEqual(a["market"]["market_cap_usd"]["value"], 500e6); self.assertEqual(a["market"]["market_cap_usd"]["date"], "2026-12-03")
        self.assertEqual(a["market"]["market_cap_usd"]["source"], "https://example.com/mc2")
        self.assertEqual(a["market"]["market_cap_usd"]["class"], "verified"); self.assertEqual(a["market"]["cash_usd"], 20e6)       # untouched fields stay
        self.assertEqual(a["scenarios"]["base"]["net_margin_2030"], 0.12); self.assertEqual(a["exit_pe"]["mid"], 15)
        self.assertEqual(len(a["commitments"]), 2)                                  # same counterparty, kind and date is replaced, a new one added
        self.assertEqual(a["commitments"][0]["value_usd"], 220e6); self.assertEqual(a["commitments"][0]["source"], "https://example.com/a2")
        self.assertEqual(a["risks"], ["Customer concentration", "Equity funding"])
        self.assertEqual(len(a["evidence"]["verified"]), 4); self.assertEqual(len(a["evidence"]["hypotheses"]), 1)
        old = [h for h in a["history"] if h["field"] == "market.market_cap_usd.value"]
        self.assertEqual(old[0]["old"], 450e6)                                       # the replaced value is kept
        self.assertTrue(any(h["field"].startswith("commitments[") and h["old"] == 200e6 for h in a["history"]))
        self.assertEqual(a["first_seen"], CD.TODAY)

    def test_merge_empty_never_erases_and_older_date_not_applied(self):
        CD.import_file(os.path.join(FIX, "candidates.json"))
        p = self.write("u.json", [dict(name="alpha photonics", exchange="NASDAQ", ticker="APHO", risks=[], review={},
                                       market=dict(market_cap_usd=dict(value=None, date=None, source="", **{"class": "unknown"}, ),
                                                   shares_outstanding=dict(value=1e6, date="2020-01-01", source="old")))])
        o = CD.import_file(p)
        self.assertEqual(o["merged"], ["alpha photonics"])
        a = next(r for r in CD.load() if r["ticker"] == "APHO")
        self.assertEqual(a["market"]["market_cap_usd"]["value"], 450e6); self.assertEqual(a["market"]["market_cap_usd"]["class"], "verified")
        self.assertEqual(a["market"]["shares_outstanding"]["value"], 30e6)
        self.assertTrue(any(h.get("why") == "older date" for h in a["history"]))
        self.assertEqual(a["review"]["verdict"], "pass"); self.assertEqual(a["name"], "Alpha Photonics Inc")

    def test_match_by_normalized_name_when_no_ticker(self):
        CD.import_file(os.path.join(FIX, "candidates.json"))
        o = CD.import_file(self.write("n.json", {"candidates": [{"name": "EXAMPLE WAFER CO., Inc."}]}))
        self.assertEqual(o["merged"], ["EXAMPLE WAFER CO., Inc."]); self.assertEqual(len(CD.load()), 2)
        o = CD.import_file(self.write("n2.json", {"name": "Brand New Corp"}))                   # a single record
        self.assertEqual(o["added"], ["Brand New Corp"]); self.assertEqual(len(CD.load()), 3)

    def test_rejected_records_are_reported_not_dropped_silently(self):
        o = CD.import_file(self.write("bad.json", [{"ticker": "NONAME"}, {"name": "Good Co"}]))
        self.assertEqual(o["added"], ["Good Co"]); self.assertEqual(o["rejected"], [{"name": None, "errors": ["record has no name"]}])

    def test_compute_scenarios_and_reverse(self):
        CD.import_file(os.path.join(FIX, "candidates.json"))
        a = next(r for r in CD.load() if r["ticker"] == "APHO")
        c = CD.compute(a)
        self.assertEqual(c["pe"], [10, 15, 20]); self.assertIn("exit_pe", c["pe_basis"])
        self.assertAlmostEqual(c["base_net_income_2030_usd"], 36e6)
        self.assertAlmostEqual(c["scenarios"]["bear"]["net_income_2030_usd"], 7.5e6); self.assertAlmostEqual(c["scenarios"]["bull"]["net_income_2030_usd"], 90e6)
        self.assertAlmostEqual(c["scenarios"]["base"]["eps_2030"], 36e6 / 33e6)
        rv = c["reverse"]
        self.assertAlmostEqual(rv["share_scale"], 1.1)                              # base shares_2030 33M over 30M now
        self.assertAlmostEqual(rv["net_debt_usd"], 20e6)                           # debt 40M - cash 20M
        self.assertAlmostEqual(c["pe_needed_3x"], 3 * 450e6 * 1.1 / 36e6)          # 41.25x
        self.assertAlmostEqual(c["revenue_needed_3x_usd"], 3 * 450e6 * 1.1 / 15 / 0.12)   # at the mid P/E and the base margin: $825M
        self.assertIn("3x at 15x P/E", c["rev3_basis"])
        self.assertEqual(rv["scenarios"]["bull"]["by_pe"][2]["reaches"], [2, 3])    # 90M x 20 = 1.8B vs 450M x 1.1 = 495M: 3.6x
        self.assertEqual(c["strength"]["label"], "strong"); self.assertEqual(c["strength"]["score"], 10)

    def test_compute_with_missing_inputs(self):
        CD.import_file(os.path.join(FIX, "candidates.json"))
        d = next(r for r in CD.load() if r["ticker"] == "EXWF")
        c = CD.compute(d)
        self.assertIsNone(c["base_net_income_2030_usd"]); self.assertIsNone(c["reverse"]); self.assertIsNone(c["pe_needed_3x"]); self.assertIsNone(c["revenue_needed_3x_usd"])
        self.assertIn("no market cap", c["rev3_basis"]); self.assertEqual(c["pe"], [10, 15, 20, 25]); self.assertIn("default grid", c["pe_basis"])
        self.assertEqual(c["scenarios"]["base"]["missing"]["net_income_2030_usd"][:5], "needs")
        self.assertEqual(c["strength"]["label"], "weak")
        r, _, _ = CD.validate(dict(name="X", market=dict(market_cap_usd=dict(value=1e9, date="2026-12-01", source="s")), scenarios=dict(base=dict(net_income_2030_usd=50e6))))
        c = CD.compute(r)
        self.assertIsNone(c["revenue_needed_3x_usd"]); self.assertIn("no exit_pe.mid", c["rev3_basis"]); self.assertEqual(c["pe_needed_3x"], 60.0)

    def test_strength_rules(self):
        r = self.recs()[0]
        self.assertEqual(CD.strength(r)["label"], "strong")
        r2 = copy.deepcopy(r); r2["review"]["verdict"] = "fail"
        s = CD.strength(r2)
        self.assertEqual(s["label"], "weak"); self.assertIn("capped", s["basis"])
        r3 = copy.deepcopy(r); r3["evidence"] = dict(verified=[], calculated=[], management_projections=[], hypotheses=["a", "b", "c"]); r3["commitments"] = []
        self.assertEqual(CD.strength(r3), dict(label="weak", score=1, basis=CD.strength(r3)["basis"]))     # only the market cap counts

    def test_reviewer_grade_caps_strength(self):
        r = self.recs()[0]                                                         # computed strong (10)
        r4 = copy.deepcopy(r); r4["review"]["evidence_strength"] = "weak"
        s = CD.strength(r4)
        self.assertEqual((s["label"], s["score"]), ("weak", 10)); self.assertIn("reviewer's evidence grade (computed strong)", s["basis"])
        r5 = copy.deepcopy(r); r5["review"]["evidence_strength"] = "Moderate"
        self.assertEqual(CD.strength(r5)["label"], "moderate")
        r6 = copy.deepcopy(r); r6["review"]["evidence_strength"] = "strong"
        self.assertEqual(CD.strength(r6)["label"], "strong")                       # a grade never raises the computed label
        r7 = copy.deepcopy(r); r7["evidence"]["verified"] = []; r7["review"]["evidence_strength"] = "strong"
        self.assertEqual(CD.strength(r7)["label"], CD.strength(dict(r7, review={}))["label"])
        r8 = copy.deepcopy(r); r8["review"]["evidence_strength"] = "excellent"     # not a grade: ignored
        self.assertEqual(CD.strength(r8)["label"], "strong")

    def test_ranking_and_report(self):
        extra = copy.deepcopy(self.recs()[0]); extra.update(name="Cheaper Co", ticker="CHEP", id="nasdaq:chep"); extra["scenarios"]["base"]["net_margin_2030"] = 0.30
        weak = dict(name="Aaa Weak Co", exchange="TSE", ticker="1")
        CD.import_file(self.write("a.json", [weak, extra, self.recs()[0], self.recs()[1]]))
        order = [r["name"] for r, _ in CD.ranked(CD.load())]
        self.assertEqual(order[:2], ["Cheaper Co", "Alpha Photonics Inc"])          # equal strength: the lower P/E for 3x first
        self.assertEqual(order[2:], ["Aaa Weak Co", "Example Wafer Co"])           # weak: unknown P/E last, then by name
        p = CD.report()
        self.assertEqual(p, os.path.join(self.tmp.name, "research", "discovery", "candidates.md"))
        pub = open(p).read()
        self.assertIn("| Alpha Photonics Inc | NASDAQ:APHO | unknown (-) | laser-chips |", pub)   # the market cap is not from a filing
        self.assertNotIn("$450.0M", pub)
        text = open(LIC.private_twin(p, create=False)).read()
        for part in ("# Candidate evaluations", "| 1 | Cheaper Co", "| 2 | Alpha Photonics Inc | NASDAQ:APHO | $450.0M (2026-12-01) | laser-chips | strong (10) | $36.0M | 41.3x | $825.0M | pass |",
                     "## Alpha Photonics Inc (NASDAQ:APHO)", "Evidence strength strong: verified 3x2", "Commitment: Example Systems Inc supply_agreement $200.0M, 5 y, binding True",
                     "What each outcome needs in 2030", "3x: equity = 3 x $450.0M x 1.100 = $1.49B", "Revenue needed for 3x: $825.0M", "| bear |", "| bull |", "Open questions: Margin on the new line",
                     "Review: needs_work: no market cap", "unknown"):
            self.assertIn(part, text)
        self.assertNotIn("nan", text.lower().replace("financing", ""))

    def test_empty_report(self):
        self.assertIn("No candidates imported yet", open(CD.report()).read())

    def test_site_rows_and_cli(self):
        self.assertEqual(CD.site_rows(), [])
        CD.main(["import", os.path.join(FIX, "candidates.json")])
        self.assertTrue(os.path.exists(os.path.join(self.tmp.name, "research", "discovery", "candidates.json")))
        rows = CD.site_rows()
        a = rows[0]
        self.assertEqual((a["name"], a["listing"], a["market_cap_usd"], a["strength"], a["node_ids"]), ("Alpha Photonics Inc", "NASDAQ:APHO", 450e6, "strong", ["laser-chips"]))
        self.assertAlmostEqual(a["base_net_income_2030_usd"], 36e6); self.assertAlmostEqual(a["revenue_needed_3x_usd"], 825e6, delta=1)
        b = rows[1]
        self.assertEqual((b["market_cap_usd"], b["base_net_income_2030_usd"], b["revenue_needed_3x_usd"]), (None, None, None))
        CD.main(["site", "--sector", "t"])
        d = json.load(open(os.path.join(self.tmp.name, "sectors", "t", "site", "chains.json")))
        self.assertEqual(d["chains"], []); self.assertEqual([c["name"] for c in d["candidates"]], ["Alpha Photonics Inc", "Example Wafer Co"])
        self.assertIsNone(d["candidates"][0]["market_cap_usd"]); self.assertIsNone(d["candidates"][0]["revenue_needed_3x_usd"])   # public copy
        sp = os.path.join(self.tmp.name, "sectors", "t", "site", "chains.json")
        self.assertEqual(LIC.read_json(sp)["candidates"][0]["market_cap_usd"], 450e6)                              # full copy
        d = LIC.read_json(sp); d["chains"] = [dict(chain="keep")]; LIC.write_split(sp, d)
        CD.site("t")                                                               # an existing chains.json keeps its chains
        self.assertEqual(LIC.read_json(sp)["chains"], [dict(chain="keep")])
        self.assertEqual(json.load(open(sp))["chains"], [dict(chain="keep")])

    def test_hostile_strings_are_stored_as_text(self):
        x = '<img src=x onerror="alert(1)">'
        CD.import_file(self.write("h.json", [dict(name=x, exchange="NASDAQ", ticker="HOST", risks=[x], market=dict(market_cap_usd=dict(value=1e8, date="2026-12-01", source="javascript:alert(1)")))]))
        self.assertEqual(CD.site_rows()[0]["name"], x)      # escaping is the page's job (see tests/page); the data is not altered


def _rec(**kw):
    d = dict(name="Zed Corp", exchange="NASDAQ", ticker="ZED")
    d.update(kw); return d

def _mc(v, date=None, src="https://example.com/mc"):
    d = dict(value=v, source=src, **{"class": "verified"})
    if date: d["date"] = date
    return dict(market_cap_usd=d)


class TestReviewFixes(Temp):
    def stored(self, t="ZED"): return next(r for r in CD.load() if r["ticker"] == t)

    def test_undated_newer_market_cap_does_not_inherit_old_date(self):
        CD.import_file(self.write("a.json", [_rec(market=dict(**_mc(1e9, "2026-01-05"), shares_outstanding=dict(value=1e6, date="2026-01-05", source="x"), fx=dict(rate=1.0, date="2026-01-05")))]))
        CD.import_file(self.write("b.json", [_rec(market=dict(**_mc(5e9, None, "news"), shares_outstanding=dict(value=2e6, source="y"), fx=dict(rate=1.1)))]))
        m = self.stored()["market"]
        self.assertEqual(m["market_cap_usd"]["value"], 5e9); self.assertIsNone(m["market_cap_usd"].get("date"))
        self.assertIsNone(m["shares_outstanding"].get("date")); self.assertIsNone(m["fx"].get("date")); self.assertEqual(m["fx"]["rate"], 1.1)

    def test_scenario_update_replaces_alternative_inputs_together(self):
        CD.import_file(self.write("a.json", [_rec(market=_mc(1e9, "2026-12-01"), scenarios=dict(base=dict(revenue_2030_usd=1e9, net_income_2030_usd=100e6, shares_2030=1e8)))]))
        CD.import_file(self.write("b.json", [_rec(scenarios=dict(base=dict(revenue_2030_usd=1e9, net_margin_2030=0.02)))]))
        b = self.stored()["scenarios"]["base"]
        self.assertNotIn("net_income_2030_usd", b); self.assertEqual(b["shares_2030"], 1e8)
        self.assertAlmostEqual(self.stored()["computed"]["base_net_income_2030_usd"], 20e6)

    def test_dates_are_iso_and_not_in_the_future(self):
        r, W, E = CD.validate(_rec(market=_mc(1e9, "Dec 1, 2026")))
        self.assertIsNone(r["market"]["market_cap_usd"]["date"]); self.assertTrue(any("not YYYY-MM-DD" in w for w in W))
        r, W, E = CD.validate(_rec(market=_mc(1e9, "2027-06-01")))
        self.assertIsNone(r["market"]["market_cap_usd"]["date"]); self.assertTrue(any("future" in w for w in W))
        CD.import_file(self.write("a.json", [_rec(market=_mc(1e9, "2027-06-01"))]))
        CD.import_file(self.write("b.json", [_rec(market=_mc(3e9, "2026-12-03"))]))
        mc = self.stored()["market"]["market_cap_usd"]
        self.assertEqual((mc["value"], mc["date"]), (3e9, "2026-12-03"))

    def test_licensed_values_never_reach_the_files(self):
        rec = _rec(market=dict(market_cap_usd=dict(value=3e9, date="2026-12-01", source="Tiingo", **{"class": "verified"}), enterprise_value_usd=dict(value=4e9, class_="x")),
                   licensed=["market"])
        r, W, E = CD.validate(rec)
        self.assertTrue(any("licensed" in w for w in W)); self.assertNotIn("value", r["market"]["market_cap_usd"])
        CD.import_file(self.write("a.json", [_rec(market=dict(market_cap_usd=dict(value=3e9, date="2026-12-01", source="Tiingo fundamentals", **{"class": "verified"}), cash_usd=5e6))]))
        txt = open(CD.store_path()).read() + open(CD.report()).read()
        self.assertNotIn("3000000000", txt); self.assertNotIn("Tiingo", txt)
        self.assertEqual(self.stored()["market"]["cash_usd"], 5e6)

    def test_licensed_source_in_a_list_item_is_dropped(self):
        corr = [dict(field="market.market_cap_usd", was="x", should_be="y", source="Morningstar snippet of 48.10p"),
                dict(field="shares", was="a", should_be="b", source="annual report p.3")]
        r, W, _ = CD.validate(_rec(review=dict(verdict="weak", corrections=corr), commitments=[dict(counterparty="C", kind="supply", source="Bloomberg terminal")]))
        self.assertEqual([c["field"] for c in r["review"]["corrections"]], ["shares"]); self.assertEqual(r["commitments"], [])
        self.assertTrue(any("licensed" in w for w in W))
        # a record already in the store from before the filter is cleaned on the next save
        CD.import_file(self.write("a.json", [_rec(name="Old", ticker="OLD")]))
        st = CD.load(); st[0]["review"] = dict(verdict="weak", corrections=corr); CD.save(st)
        txt = open(CD.store_path()).read()
        self.assertNotIn("Morningstar", txt); self.assertNotIn("48.10p", txt); self.assertIn("annual report p.3", txt)

    def test_null_and_non_dict_sections_do_not_crash(self):
        recs = [_rec(name="A", ticker="A", market=None), _rec(name="B", ticker="B", evidence=None), _rec(name="F", ticker="F", incremental="x", review=None, scenarios="y", commitments="z"),
                _rec(name="OK", ticker="OK", market=_mc(1e9, "2026-12-01")), "not an object"]
        o = CD.import_file(self.write("a.json", recs))
        self.assertEqual(sorted(o["added"]), ["A", "B", "F", "OK"]); self.assertEqual(len(o["rejected"]), 1)
        self.assertTrue(any("incremental" in w for w in o["warnings"]["F"]))
        CD.report(); CD.site_rows()
        # a bad block already in the store must not break report or later imports
        st = CD.load(); st[0]["incremental"] = "x"; st[0]["market"] = None; st[0]["review"] = 5
        CD.save(st); CD.report(); CD.import_file(self.write("b.json", [_rec(name="C", ticker="C")]))

    def test_reverse_rejects_percent_margin(self):
        r = SC.reverse(1e9, net_margin=12)
        self.assertIsNone(r["needs"][1]["by_pe"][0]["revenue_needed_usd"]); self.assertIn("fraction", r["needs"][1]["by_pe"][0]["revenue_reason"])
        self.assertIsNotNone(SC.reverse(1e9, net_margin=0.12)["needs"][1]["by_pe"][0]["revenue_needed_usd"])

    def test_case_without_share_count_gets_no_borrowed_dilution(self):
        r = SC.reverse(1e9, 100e6, 200e6, scenarios=dict(bear=dict(net_income_2030_usd=100e6), base=dict(net_income_2030_usd=100e6, shares_2030=200e6)), pe=(20,))
        self.assertEqual(r["scenarios"]["bear"]["shares_scale"], 1.0); self.assertIn("no dilution stated", r["scenarios"]["bear"]["basis"])
        self.assertEqual(r["scenarios"]["base"]["shares_scale"], 2.0)

    def test_different_listings_with_similar_names_stay_apart_and_commitments_dedupe(self):
        o = CD.import_file(self.write("a.json", [dict(name="Nova Ltd", exchange="NASDAQ", ticker="NVMI", country="IL"), dict(name="Nova Corp", exchange="TSX", ticker="NVA", country="CA")]))
        self.assertEqual(len(o["added"]), 2); self.assertEqual(self.stored("NVMI")["country"], "IL")
        cm = dict(counterparty="Big Co", kind="supply", value_usd=1e8)
        CD.import_file(self.write("b.json", [_rec(commitments=[dict(cm)])]))
        CD.import_file(self.write("c.json", [_rec(commitments=[dict(cm, date="2026-06-01")])]))
        c = self.stored()["commitments"]
        self.assertEqual(len(c), 1); self.assertEqual(c[0]["date"], "2026-06-01")


class TestStubRefreshAndClassCorrections(Temp):
    def test_stub_child_flags_follow_the_newest_run(self):
        d = self.research()
        kids = [k for n in d["node_research"] for k in n.get("children") or []]
        stubs = [k for k in kids if k.get("terminal") or k.get("constrained") == "unknown"]
        self.assertTrue(stubs, "fixture needs a terminal or unknown-constrained stub child")
        p1 = self.write("r1.json", d)
        R.import_discovery("t", "fixture-chain", p1)
        d2 = copy.deepcopy(d)
        for n in d2["node_research"]:
            for k in n.get("children") or []:
                if k.get("terminal"): k["terminal"] = False
                if k.get("constrained") == "unknown": k["constrained"] = "yes"
        R.import_discovery("t", "fixture-chain", self.write("r2.json", d2))
        c = json.load(open(os.path.join(config.sector_dir("t"), "chains", "fixture-chain.json")))
        ids = {k["id"]: k for k in stubs}
        for n in c["nodes"]:
            if n["id"] in ids and not n.get("researched"):
                if ids[n["id"]].get("terminal"): self.assertFalse((n.get("terminal") or {}).get("is_terminal"))
                if ids[n["id"]].get("constrained") == "unknown": self.assertEqual(n["constrained"], "yes")

    def test_class_correction_downgrades_the_named_claim(self):
        R.import_discovery("t", "fixture-chain", RESEARCH)
        c = json.load(open(os.path.join(config.sector_dir("t"), "chains", "fixture-chain.json")))
        n = next(x for x in c["nodes"] if x["id"] == "laser-chips")
        cap = n["capacity"]; rows = cap if isinstance(cap, list) else [cap]
        self.assertTrue(all(x["class"] == "hypothesis" for x in rows if isinstance(x, dict)))
        self.assertGreaterEqual(n["class_counts"]["hypothesis"], 1)


if __name__ == "__main__":
    unittest.main()


class TestDroppedIdempotent(Temp):
    def test_drop_check_with_a_different_spelling_is_not_duplicated(self):
        # A verifier often spells a company differently from the maker record it matched (prefix match);
        # re-importing the same file must not append the same drop again.
        d = self.research()
        nr = next(n for n in d["node_research"] if n.get("makers"))
        m = nr["makers"][0]
        m["name"] = "Longname Photonics Materials Co., Ltd. (in-house line)"
        d["verify"] = [dict(target=nr.get("target") or nr["node"]["id"],
                            checks=[dict(node_id=nr["node"]["id"], name="Longname Photonics Materials", verdict="drop", product="refuted")])]
        p = self.write("drop.json", d)
        R.import_discovery("t", "fx", p)
        n1 = len(R.load("t", "fx")["dropped"])
        R.import_discovery("t", "fx", p)
        c = R.load("t", "fx")
        self.assertEqual(len(c["dropped"]), n1)
        self.assertGreaterEqual(n1, 1)
