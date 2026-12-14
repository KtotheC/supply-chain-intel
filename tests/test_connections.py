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

    def test_same_symbol_other_exchange_not_grouped(self):
        """D1 step 7: one symbol on two exchange families is two companies (XETRA MTX is MTU, NYSE MTX is Minerals
        Technologies; TPEx 4971 is IntelliEPI, TSE 4971 is MEC), and placeholder symbols never group makers."""
        mk = lambda n, nid, **k: dict(name=n, node_id=nid, **k)
        pairs = [([mk("MTU Aero Engines", "n1", exchange="XETRA", ticker="MTX")],
                  [mk("Minerals Technologies", "n2", exchange="NYSE", ticker="MTX", cik="0000891014")]),
                 ([mk("IntelliEPI", "n1", ticker="4971.TWO")], [mk("MEC Company", "n2", exchange="TSE", ticker="4971")]),
                 ([mk("Tateho Chemical", "n1", ticker="unverified")], [mk("Cobetter", "n2", ticker="unverified")]),
                 ([mk("Vacuumschmelze", "n1", ticker="private; UUUU (buyer)")], [mk("Energy Fuels", "n2", exchange="NYSE", ticker="UUUU")])]
        for x, y in pairs:
            co = CN.compute([ch("a", [("n1", "One")], x), ch("b", [("n2", "Two")], y)])["companies"]
            self.assertEqual(co, [], (x[0]["name"], y[0]["name"]))

    def test_one_side_without_exchange_groups_by_same_company(self):
        mk = lambda n, nid, **k: dict(name=n, node_id=nid, **k)
        a = ch("a", [("n1", "One")], [mk("MTU Aero Engines", "n1", exchange="XETRA", ticker="MTX")])
        b = ch("b", [("n2", "Two")], [mk("MTU Aero Engines AG", "n2", ticker="MTX")])
        c = ch("c", [("n3", "Three")], [mk("Minerals Technologies", "n3", exchange="NYSE", ticker="MTX")])
        d = ch("d", [("n4", "Four")], [mk("Minerals Technologies Inc", "n4", ticker="MTX (unverified)")])
        for order in ([a, b, c, d], [d, c, b, a]):
            co = CN.compute(order)["companies"]
            self.assertEqual(sorted((x["name"], [c["chain"] for c in x["chains"]]) for x in co),
                             [("MTU Aero Engines", ["a", "b"]), ("Minerals Technologies", ["c", "d"])])

    def test_no_current_listing_text(self):
        """D1, A2: a maker that is not an investable equity reads "not an investable equity (...)" with the equity listing and
        the reporting status, each citing its filing (form, accession and date; R2-I F3), and its parent's listing, in the connections table and in chain reports (recursive.listing); a
        composite row with no listing of its own names its companies."""
        ls = dict(status="delisted", date="2025-01-23", form="25-NSE", accession="0001354457-25-000037")
        mk = lambda n, nid, **k: dict(name=n, node_id=nid, status="subsidiary", listing_status=ls, parent_listing="Euronext Amsterdam:APAM", **k)
        a = ch("a", [("n1", "One")], [mk("Universal Stainless & Alloy Products", "n1")]); b = ch("b", [("n2", "Two")], [mk("Universal Stainless & Alloy Products Inc", "n2")])
        (co,) = CN.compute([a, b])["companies"]
        self.assertEqual(co["listing"], "not an investable equity (equity delisted 2025-01-23, 25-NSE 0001354457-25-000037); parent Euronext Amsterdam:APAM")
        self.assertEqual([x["chain"] for x in co["chains"]], ["a", "b"])
        rs = dict(status="terminated", date="2025-02-03", form="15-12G", accession="0001193125-25-018936")
        m = dict(status="subsidiary", listing_status=ls, reporting_status=rs, equity_reason="EQUITY_DELISTED", parent_listing="Euronext Amsterdam:APAM")
        self.assertEqual(R.listing(m), "not an investable equity (equity delisted 2025-01-23, 25-NSE 0001354457-25-000037; "
                                       "reporting terminated 2025-02-03, 15-12G 0001193125-25-018936); parent Euronext Amsterdam:APAM")
        # rows written before A2 (D1 statuses) read the same way until they are rebuilt
        self.assertEqual(R.listing(dict(status="acquired", listing_status=dict(status="deregistered", date="2026-02-26"))), "not an investable equity (reporting terminated 2026-02-26)")
        self.assertEqual(R.listing(dict(status="public", listing_status=dict(status="withdrawn", date="2026-05-06"))), "not an investable equity (registration withdrawn 2026-05-06)")
        self.assertEqual(R.listing(dict(status="public", listing_status=dict(status="unresolved"), equity_reason="EQUITY_UNRESOLVED")), "not an investable equity (equity security unresolved)")
        self.assertEqual(R.listing(dict(status="composite", other_listings=[dict(listing="Nasdaq:CEPL"), dict(listing="NYSE:TGEN")])), "named companies Nasdaq:CEPL, NYSE:TGEN")
        self.assertEqual(R.listing(dict(ticker="ICHR", exchange="Nasdaq", listing_status=dict(status="listed"))), "Nasdaq:ICHR")
        self.assertEqual((CN._listing(dict(ticker="ICHR")), CN._listing(dict(status="private"))), ("ICHR", ""))

    def test_cluster_label_is_the_sec_owner_of_its_us_ticker(self):
        """Verifier finding on D1: a cluster whose most frequent maker name is a subsidiary is labelled with the company that
        owns its US ticker in SEC's file (the BRK-B cluster is Berkshire Hathaway, not Special Metals); a non-US cluster keeps
        its most frequent name."""
        from engine.ingestion.sec import identity as ID
        I = ID.Identity(rows=[[1067983, "BERKSHIRE HATHAWAY INC", "BRK-B", "NYSE"]], submissions={})
        mk = lambda n, nid, **k: dict(name=n, node_id=nid, **k)
        a = ch("a", [("n1", "One"), ("n3", "Three")], [mk("Special Metals / Cannon-Muskegon (PCC)", "n1", exchange="NYSE", ticker="BRK.B"),
                                                      mk("Special Metals / Cannon-Muskegon (PCC)", "n3", exchange="NYSE", ticker="BRK.B")])
        b = ch("b", [("n2", "Two")], [mk("Precision Castparts", "n2", exchange="NYSE", ticker="BRK.B")])
        c = ch("c", [("n4", "Four")], [mk("Edwards Vacuum", "n4", exchange="Nasdaq Stockholm", ticker="ATCO A")])
        d = ch("d", [("n5", "Five")], [mk("Atlas Copco", "n5", exchange="Nasdaq Stockholm", ticker="ATCO A")])
        with mock.patch.object(ID, "default", return_value=I):
            co = {x["listing"]: x["name"] for x in CN.compute([a, b, c, d])["companies"]}
        # D1 finding 1: the research name stays as a label next to the SEC owner's name
        self.assertEqual(co["NYSE:BRK-B"], "Special Metals / Cannon-Muskegon (PCC) (Berkshire Hathaway Inc)")
        # R5 F3: a CIK-less row with a live listing outside the US reads with the SEC ticker file's coverage reason
        atco = "Nasdaq Stockholm:ATCO A (not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json))"
        self.assertIn(co[atco], ("Edwards Vacuum", "Atlas Copco"))

    def test_ge_aerospace_named_with_its_sec_owner(self):
        """D1 finding 1: a cluster of GE Aerospace rows (NYSE:GE) reads "GE Aerospace (General Electric Co)": the research name
        as the label, SEC's owner of the ticker next to it."""
        from engine.ingestion.sec import identity as ID
        I = ID.Identity(rows=[[40545, "GENERAL ELECTRIC CO", "GE", "NYSE"]], submissions={}, covers={"40545": [("Common Stock", "GE", "NYSE")]})
        mk = lambda n, nid: dict(name=n, node_id=nid, exchange="NYSE", ticker="GE", status="public")
        a = ch("a", [("n1", "One")], [mk("GE Aerospace", "n1")]); b = ch("b", [("n2", "Two")], [mk("GE Aerospace", "n2")])
        with mock.patch.object(ID, "default", return_value=I):
            (co,) = CN.compute([a, b])["companies"]
        self.assertEqual((co["name"], co["listing"]), ("GE Aerospace (General Electric Co)", "NYSE:GE"))

    def test_listing_never_glues_venues_to_symbols(self):
        """D1 findings 0 and 7: a two-venue two-ticker maker reads "TSX:CG / NYSE:CGAU" in the connections table, paired from
        its research listings, never "TSX / NYSE:CG / CGAU"; with SEC's ticker file it reads its SEC-checked listings."""
        from engine.ingestion.sec import identity as ID
        I = ID.Identity(rows=[[1854640, "Centerra Gold Inc.", "CGAU", "NYSE"]], submissions={}, covers={"1854640": [("Common Shares, no par value", "CGAU", "NYSE")]})
        mk = lambda nid: dict(name="Centerra Gold", node_id=nid, ticker="CG / CGAU", exchange="TSX / NYSE", cik="1854640", status="public")
        a = ch("a", [("n1", "One")], [mk("n1")]); b = ch("b", [("n2", "Two")], [mk("n2")])
        with mock.patch.object(ID, "default", return_value=I):
            (co,) = CN.compute([a, b])["companies"]
        self.assertEqual(co["listing"], "TSX:CG / NYSE:CGAU")
        with mock.patch.object(ID, "default", side_effect=ID.IdentityUnavailable("no file")):
            self.assertEqual(CN._listing(mk("n1")), "TSX:CG / NYSE:CGAU")

    def test_split_rows_join_their_own_company(self):
        """D1 finding 1: once "ABB / Mitsubishi Electric (vacuum interrupters)" is split, ABB's oltc row joins the ABB group."""
        a = ch("a", [("oltc", "OLTC")], [dict(name="ABB", node_id="oltc", ticker="ABBN", exchange="SIX", split_from="ABB / Mitsubishi Electric (vacuum interrupters)"),
                                         dict(name="Mitsubishi Electric", node_id="oltc", ticker="6503", exchange="TSE", split_from="ABB / Mitsubishi Electric (vacuum interrupters)")])
        b = ch("b", [("sw", "Switchgear")], [dict(name="ABB Ltd", node_id="sw", ticker="ABBN", exchange="SIX Swiss Exchange")])
        c = ch("c", [("vi", "Vacuum interrupters")], [dict(name="Mitsubishi Electric Corp", node_id="vi", ticker="6503.T", exchange="TSE")])
        co = {x["name"]: x for x in CN.compute([a, b, c])["companies"]}
        self.assertEqual(sorted(co), ["ABB", "Mitsubishi Electric"])
        self.assertEqual([(x["chain"], x["node_ids"]) for x in co["ABB"]["chains"]], [("a", ["oltc"]), ("b", ["sw"])])
        # R5 F3: no CIK, a live SIX listing: the SEC ticker file's coverage reason, which names SEC's ABB LTD as not verified
        self.assertRegex(co["ABB"]["listing"], r"^SIX Swiss Exchange:ABBN \(SEC registration not checked \(SEC company_tickers_exchange\.json, "
                                               r"read \d{4}-\d\d-\d\d, lists ABB LTD \(CIK 1091587\); not verified as this company\)\)$")

    def test_candidate_matched_on_its_exchange(self):
        """D1: a chain candidate is matched to a maker with its exchange, so a symbol is compared on one exchange family."""
        c = dict(makers=[dict(name="Affiliated Managers Group", ticker="AMG", exchange="NYSE"), dict(name="AMG Critical Materials", ticker="AMG", exchange="Euronext Amsterdam")])
        cand = dict(name="Advanced Metallurgical Group", ticker="AMG", exchange="Euronext Amsterdam")
        self.assertEqual(R._cand_maker(c, cand)["exchange"], "Euronext Amsterdam")
        self.assertIsNone(R._cand_maker(c, dict(cand, exchange="TSE")))
        self.assertIsNone(R._cand_maker(c, None))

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
