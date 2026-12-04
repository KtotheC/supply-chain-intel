"""Regression tests for the recursive-discovery fixes after the review of commit 316de4c.
Offline: SEC search, filings and the ticker table are mocked. Run:
python -m unittest discover -s tests -t ."""
import json, os, tempfile, unittest
from unittest import mock
from engine.discovery import recursive as R

L, S = "indium phosphide lasers", "indium phosphide substrates"


class TempSector(unittest.TestCase):
    """Chain files and the site export go to a temporary sector directory."""
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        os.makedirs(os.path.join(self.tmp.name, "site"))
        p = mock.patch.object(R.config, "sector_dir", lambda sector: self.tmp.name)
        p.start(); self.addCleanup(p.stop); self.addCleanup(self.tmp.cleanup)

    def chain(self, **kw):
        c = R.load("t", "c")
        c.update(kw)
        R.save("t", c)
        return c

    def research_file(self, r):
        p = os.path.join(self.tmp.name, f"research{len(os.listdir(self.tmp.name))}.json")
        json.dump(r, open(p, "w"))
        return p

    def site(self):
        R.export_site("t")
        return json.load(open(os.path.join(self.tmp.name, "site", "chains.json")))["chains"][0]


class TestClassifySentence(unittest.TestCase):
    def test_buyers_are_not_makers(self):
        for s in ("We manufacture our transceivers using indium phosphide lasers that we purchase from Lumentum and Coherent.",
                  "We sell transceivers that contain indium phosphide lasers made by Lumentum.",
                  "We produce optical modules that incorporate indium phosphide lasers.",
                  "We sell indium phosphide lasers manufactured by Lumentum.",
                  "We are a leading supplier of transceivers that contain indium phosphide lasers."):
            self.assertEqual(R.classify_sentence(s, L), "buyer", s)
        for s in ("We depend on a single source for indium phosphide substrates.",
                  "We rely on a limited number of suppliers of indium phosphide substrates.",
                  "Our suppliers manufacture indium phosphide substrates to our specifications."):
            self.assertEqual(R.classify_sentence(s, S), "buyer", s)

    def test_customers_are_neither(self):
        self.assertIsNone(R.classify_sentence("Our customers manufacture indium phosphide lasers using our substrates.", L))
        self.assertIsNone(R.classify_sentence("We sell to customers who manufacture indium phosphide lasers.", L))

    def test_self_described_suppliers_are_makers(self):
        for s in ("We are a leading supplier of indium phosphide lasers for datacenter applications.",
                  "We are a leading supplier of high-speed indium phosphide lasers, which we manufacture in our fab.",
                  "We produce optical modules that incorporate our own indium phosphide lasers.",
                  "We manufacture indium phosphide lasers using substrates that we purchase from AXT.",
                  "Our indium phosphide lasers are manufactured in our Sherman, Texas fab."):
            self.assertEqual(R.classify_sentence(s, L), "maker", s)
        for s in ("We are the sole source of indium phosphide substrates for several of our customers.",
                  "We believe we are one of the few suppliers of indium phosphide substrates in the world.",
                  "As a leading supplier of indium phosphide substrates, we benefit from AI demand."):
            self.assertEqual(R.classify_sentence(s, S), "maker", s)

    def test_verb_must_govern_the_phrase(self):
        self.assertIsNone(R.classify_sentence("We manufacture equipment for the production of indium phosphide lasers.", L))
        self.assertNotEqual(R.classify_sentence("We do not manufacture indium phosphide lasers and rely on third parties for them.", L), "maker")


class TestVerbGovernsPhrase(unittest.TestCase):
    """Second pass: the maker verb or noun must govern the phrase, with the filer as its subject."""
    B = "turbine blades"

    def test_maker_verb_with_a_different_object(self):
        for s in ("We manufacture coatings for turbine blades.",
                  "We supply nickel superalloys for turbine blades.",
                  "We produce investment castings for turbine blades used in industrial gas turbines.",
                  "We manufacture tools to repair turbine blades.",
                  "We manufacture coatings for companies producing turbine blades."):
            self.assertIsNone(R.classify_sentence(s, self.B), s)
        self.assertEqual(R.classify_sentence("We produce investment castings for turbine blades used in industrial gas turbines.",
                                             "investment castings"), "maker")

    def test_relative_clause_names_another_party(self):
        for s, ph in (("We sell our substrates to companies that manufacture indium phosphide lasers.", L),
                      ("We sell our alloys to manufacturers that produce turbine blades.", self.B),
                      ("We supply alloys to PCC, which manufactures turbine blades.", self.B),
                      ("We compete with Lumentum, which manufactures indium phosphide lasers.", L),
                      ("We sell alloys to companies that cast and forge turbine blades.", self.B),
                      ("We sell to companies that are suppliers of indium phosphide lasers.", L),
                      ("We are a leading supplier to manufacturers of indium phosphide lasers.", L),
                      ("We expect that Lumentum will manufacture indium phosphide lasers.", L),
                      ("We believe Lumentum is the only company that manufactures indium phosphide lasers.", L)):
            self.assertIsNone(R.classify_sentence(s, ph), s)

    def test_make_word_inside_someone_elses_use_of_our_product(self):
        for s, ph in (("We manufacture machine tools used in the production of turbine blades.", self.B),
                      ("We manufacture equipment used to manufacture turbine blades.", self.B),
                      ("We manufacture deposition equipment that our customers use to produce indium phosphide lasers.", L),
                      ("We manufacture equipment used by laser makers to produce indium phosphide lasers.", L),
                      ("We believe our customers use our equipment to produce indium phosphide lasers.", L)):
            self.assertIsNone(R.classify_sentence(s, ph), s)

    def test_provide_for_is_not_a_maker(self):
        for s, ph in (("We provide repair services for turbine blades.", self.B),
                      ("We provide test equipment for indium phosphide lasers.", L),
                      ("We provide substrates for indium phosphide lasers.", L)):
            self.assertIsNone(R.classify_sentence(s, ph), s)
        self.assertEqual(R.classify_sentence("We provide indium phosphide substrates to customers worldwide.", S), "maker")

    def test_in_house_needs_the_filer_as_subject(self):
        for s in ("Some of our customers have developed in-house indium phosphide lasers, which could reduce demand for our products.",
                  "Our customers may develop their own in-house indium phosphide lasers."):
            self.assertIsNone(R.classify_sentence(s, L), s)
        for s in ("We developed in-house indium phosphide lasers.", "We manufacture our own indium phosphide lasers."):
            self.assertEqual(R.classify_sentence(s, L), "maker", s)

    def test_outsourced_production_is_a_buyer(self):
        for s in ("We rely on Lumentum to supply indium phosphide lasers.",
                  "We rely on third-party foundries to manufacture indium phosphide lasers.",
                  "We use outside foundries to fabricate indium phosphide lasers.",
                  "We depend on Lumentum for indium phosphide lasers."):
            self.assertEqual(R.classify_sentence(s, L), "buyer", s)
        self.assertEqual(R.classify_sentence("We currently rely on a single foundry for 100% of our supply of indium phosphide substrates.", S), "buyer")

    def test_real_makers_still_found(self):
        for s, ph in (("We not only design but also manufacture indium phosphide lasers.", L),
                      ("We design, develop, manufacture and sell indium phosphide lasers.", L),
                      ("We purchase substrates from AXT and manufacture indium phosphide lasers.", L),
                      ("We sell to customers and manufacture indium phosphide lasers.", L),
                      ("We are a vertically integrated company that designs and manufactures indium phosphide lasers.", L),
                      ("We are one of the few companies in the world that manufacture indium phosphide lasers.", L),
                      ('AXT, Inc. ("AXT", "the Company", "we") is a materials science company that develops and produces indium phosphide substrates.', S),
                      ("Our subsidiary, which manufactures indium phosphide lasers, is located in Texas.", L),
                      ("We use our proprietary MOCVD process to grow indium phosphide lasers.", L),
                      ("We use high-purity indium to grow indium phosphide substrates.", S),
                      ("Our proprietary process enables us to grow indium phosphide substrates with low defect density.", S),
                      ("We are engaged in the production of indium phosphide lasers.", L),
                      ("We continue to manufacture indium phosphide lasers in our fab.", L),
                      ("We also manufacture indium phosphide lasers for use in our own transceivers.", L)):
            self.assertEqual(R.classify_sentence(s, ph), "maker", s)

    def test_make_word_used_as_a_noun_or_adjective(self):
        self.assertEqual(R.classify_sentence("We depend on suppliers for materials and some critical components of our manufacturing "
                                             "processes, including indium phosphide substrates.", S), "buyer")
        self.assertIsNone(R.classify_sentence("We have added manufacturing capacity, including alternator production, engine assembly "
                                              "and indium phosphide lasers.", L))


class TestDroppedMakers(TempSector):
    def test_sec_search_does_not_readd_a_dropped_maker(self):
        self.chain(nodes=[dict(id="castings", level=2, name="turbine castings", phrases=["investment castings"], parents=[])],
                   dropped=[dict(node_id="castings", name="Sturm Ruger", corrections="firearm castings, not turbine")])
        filer = dict(name="STURM RUGER & CO INC", cik="0000095029", tickers=["RGR"], sic="3484", location="CT",
                     latest=dict(form="10-K", date="2026-02-20", url="https://www.sec.gov/Archives/x"))
        with mock.patch.object(R.ps, "search", return_value=dict(filers=[filer])), \
             mock.patch.object(R, "read_doc", return_value="We manufacture investment castings for our firearms."):
            c = R.discover_sec("t", "c")
        self.assertFalse([m for m in c["makers"] if m.get("verdict") != "drop"])
        self.assertEqual(self.site()["nodes"][0]["makers"], 0)

    def test_later_drop_demotes_an_earlier_keep(self):
        self.chain(nodes=[dict(id="castings", level=2, name="castings", phrases=[], parents=[])])
        mk = dict(name="X Corp", status="private", makes="castings", verdict="keep_flagged")
        R.import_research("t", "c", self.research_file(dict(nodes={"castings": dict(makers=[mk])})))
        c = R.import_research("t", "c", self.research_file(dict(dropped=[dict(node_id="castings", name="X Corp")])))
        self.assertEqual([m["verdict"] for m in c["makers"]], ["drop"])
        self.assertEqual(self.site()["makers"], [])

    def test_drop_is_never_overwritten_by_an_automatic_record(self):
        c = dict(makers=[dict(node_id="n", name="X Corp", cik="0000000001", verdict="drop", found_by=["research"])])
        R.add_maker(c, dict(node_id="n", name="X CORP", cik="0000000001", verdict="sec_candidate", found_by="sec_search"))
        self.assertEqual(c["makers"][0]["verdict"], "drop")


class TestResearchRecordKept(unittest.TestCase):
    research = dict(node_id="fiber", name="Corning Incorporated", cik="0000024741", ticker="GLW", exchange="NYSE", status="public",
                    makes="bend-insensitive single-mode fiber and preform", verdict="not_checked", found_by="research", market_cap_usd=None)
    sec = dict(node_id="fiber", name="CORNING INC /NY", cik="0000024741", ticker=None, exchange=None, status="unknown",
               makes="says it makes or sells optical fiber", verdict="sec_candidate", found_by="sec_search",
               evidence=[dict(url="https://www.sec.gov/Archives/glw", says="We manufacture optical fiber.")])

    def check(self, m):
        self.assertEqual(m["name"], "Corning Incorporated")
        self.assertEqual(m["makes"], "bend-insensitive single-mode fiber and preform")
        self.assertEqual(m["status"], "public")
        self.assertEqual(m["exchange"], "NYSE")
        self.assertEqual(m["found_by"], ["research", "sec_search"])
        self.assertEqual(len(m["evidence"]), 1)                 # the SEC sentence is added as evidence
        self.assertEqual(m["verdict"], "sec_candidate")         # its own filing confirms the product

    def test_sec_hit_after_research(self):
        c = dict(makers=[])
        R.add_maker(c, dict(self.research)); R.add_maker(c, dict(self.sec))
        self.assertEqual(len(c["makers"]), 1); self.check(c["makers"][0])
        self.assertEqual(len(R.small_caps(c)), 1)

    def test_research_after_sec_hit(self):
        c = dict(makers=[])
        R.add_maker(c, dict(self.sec)); R.add_maker(c, dict(self.research))
        self.assertEqual(len(c["makers"]), 1); self.check(c["makers"][0])


class TestSiteExport(TempSector):
    def test_reviews_attach_by_id(self):
        hs = [dict(id=f"h{i}", rank=i, statement=f"s{i}") for i in (1, 2, 3)]
        self.chain(hypotheses=dict(hypotheses=hs), reviews=[dict(id="h2", refuted=True), dict(id="h3", refuted=False)])
        got = {h["id"]: h.get("review") for h in self.site()["hypotheses"]}
        self.assertIsNone(got["h1"])                            # its skeptic failed: not reviewed
        self.assertEqual(got["h2"]["refuted"], True)
        self.assertEqual(got["h3"]["refuted"], False)

    def test_new_hypotheses_drop_old_reviews(self):
        self.chain(hypotheses=dict(hypotheses=[dict(id="h1", rank=1)]), reviews=[dict(id="h1", refuted=True)])
        R.import_research("t", "c", self.research_file(dict(hypotheses=dict(hypotheses=[dict(id="n1", rank=1)]))))
        self.assertIsNone(self.site()["hypotheses"][0].get("review"))

    def test_unknown_market_cap_is_not_small(self):
        mk = [dict(node_id="n", name=n, status="public", verdict="keep", market_cap_usd=cap)
              for n, cap in (("A", None), ("B", None), ("C", 5e8), ("D", 5e10))]
        self.chain(nodes=[dict(id="n", level=2, name="n", phrases=[], parents=[])], makers=mk)
        nd = self.site()["nodes"][0]
        self.assertEqual((nd["makers"], nd["small"], nd["unknown_cap"]), (4, 1, 2))


class TestInputs(unittest.TestCase):
    def new(self, text, vocab=None):
        hits, named = R.inputs_in(text, vocab or {})
        return {v for k, v in hits if k == "new"}, {n for n, _ in named}

    def test_specialty_and_word_boundaries(self):
        new, _ = self.new("Our principal raw materials include specialty steel, nickel, cobalt and tin.",
                          {"thermal barrier coatings": "tbc", "castings": "c"})
        self.assertEqual(new, {"specialty steel", "nickel", "cobalt", "tin"})
        new, _ = self.new("The principal raw materials we use include specialty gases, specialty chemicals and high-purity quartz.")
        self.assertEqual(new, {"specialty gases", "specialty chemicals", "high-purity quartz"})

    def test_boilerplate_predicates(self):
        for s in ("Our raw materials are readily available.", "We believe that our raw materials are adequate.",
                  "Raw materials are readily available, and we have not experienced shortages.",
                  "Our raw materials are available from numerous sources."):
            self.assertEqual(self.new(s)[0], set(), s)
        self.assertEqual(self.new("Our principal raw materials are nickel, cobalt and rhenium.")[0], {"nickel", "cobalt", "rhenium"})

    def test_supplier_names_leave_the_items(self):
        new, named = self.new("We rely on sole source suppliers for indium phosphide substrates from AXT and Sumitomo.")
        self.assertEqual(new, {"indium phosphide substrates"})
        self.assertTrue({"AXT", "Sumitomo"} <= named)
        self.assertIn("AXT", self.new("We purchase substrates from AXT and Sumitomo.")[1])     # short all-caps name
        self.assertNotIn("China", self.new("Our raw materials include gallium from China and germanium.")[1])


    def test_single_input_statements(self):
        for s, want in (("The principal raw material used in our products is high-purity alumina.", "high-purity alumina"),
                        ("Our principal raw material is titanium sponge.", "titanium sponge"),
                        ("The primary raw material used in our manufacturing process is high-purity polysilicon.", "high-purity polysilicon"),
                        ("The critical components in our products are rare earth magnets.", "rare earth magnets")):
            self.assertEqual(self.new(s)[0], {want}, s)

    def test_quantifier_stubs_are_not_inputs(self):
        for s in ("Our principal raw materials are steel and aluminum, both of which are readily available.",
                  "Our principal raw materials are steel and aluminum, each of which is available from many suppliers.",
                  "Our key raw material is steel, the price of which fluctuates."):
            self.assertEqual(self.new(s)[0], set(), s)
        self.assertEqual(self.new("Our principal raw materials include high-purity quartz which is purchased from a single supplier.")[0],
                         {"high-purity quartz"})
        self.assertEqual(self.new("Our principal raw materials include both specialty steel and titanium.")[0], {"specialty steel", "titanium"})

    def test_suppliers_such_as_are_names(self):
        new, named = self.new("The components we purchase include lasers, photodiodes and optical isolators from suppliers such as Coherent and Lumentum.")
        self.assertEqual(new, {"lasers", "photodiodes", "optical isolators"})
        self.assertTrue({"Coherent", "Lumentum"} <= named)
        new, named = self.new("Our raw materials include indium phosphide substrates from a limited number of suppliers, including AXT and Sumitomo.")
        self.assertEqual(new, {"indium phosphide substrates"})
        self.assertTrue({"AXT", "Sumitomo"} <= named)


class TestExpandPromotion(TempSector):
    def run_expand(self, docs, proposals=()):
        nodes = [dict(id="blades", level=2, name="turbine blades", phrases=[], parents=[]),
                 dict(id="vanes", level=2, name="turbine vanes", phrases=[], parents=[])]
        makers = [dict(node_id=nid, name=f"M{cik}", cik=str(cik), verdict="keep") for nid, cik in (("blades", 1), ("blades", 2), ("vanes", 3), ("vanes", 4))]
        self.chain(nodes=nodes, makers=makers, proposals=list(proposals))
        with mock.patch.object(R, "latest_annual", lambda cik: dict(form="10-K", date="2026-02-01", url=f"u{int(cik)}")), \
             mock.patch.object(R, "read_doc", lambda url: docs[url]):
            return R.expand("t", "c")

    def test_boilerplate_not_promoted_specialty_is(self):
        t = "Our raw materials are readily available. Our principal raw materials include specialty steel and nickel."
        c = self.run_expand({f"u{i}": t for i in (1, 2, 3, 4)})
        ids = {n["id"] for n in c["nodes"]}
        self.assertNotIn("readily-available", ids)
        self.assertIn("specialty-steel", ids)

    def test_single_input_is_promoted_stub_is_not(self):
        t = ("The principal raw material used in our products is high-purity alumina. "
             "Our principal raw materials are steel and aluminum, both of which are readily available.")
        c = self.run_expand({f"u{i}": t for i in (1, 2, 3, 4)})
        ids = {n["id"] for n in c["nodes"]}
        self.assertIn("high-purity-alumina", ids)
        self.assertNotIn("both-of", ids)
        self.assertFalse([p for p in c["proposals"] if p["input"] in ("both of", "both")])

    def test_shared_input_gets_both_parents(self):
        c = self.run_expand({f"u{i}": "Our principal raw materials include rhenium powder." for i in (1, 2, 3, 4)})
        self.assertEqual(sorted(R.node(c, "rhenium-powder")["parents"]), ["blades", "vanes"])
        self.assertEqual({p["status"] for p in c["proposals"]}, {"promoted"})

    def test_rejected_proposal_is_not_counted(self):
        rej = dict(input="rhenium powder", level=3, parent="blades", from_maker="M1", from_cik="1", evidence={}, status="rejected")
        docs = {"u1": "Nothing here.", "u2": "Our principal raw materials include rhenium powder.", "u3": "None.", "u4": "None."}
        c = self.run_expand(docs, [rej])
        self.assertIsNone(R.node(c, "rhenium-powder"))
        self.assertEqual(c["proposals"][0]["status"], "rejected")


class TestResolve(unittest.TestCase):
    def setUp(self):
        by_t = {"ASM": ("0001045929", "AVINO SILVER & GOLD MINES LTD"), "ENR": ("0001632790", "Energizer Holdings, Inc."),
                "GLW": ("0000024741", "CORNING INC /NY"), "UMC": ("0001033767", "UNITED MICROELECTRONICS CORP"),
                "BRK-B": ("0001067983", "BERKSHIRE HATHAWAY INC"), "AI": ("0001577526", "C3.ai, Inc.")}
        by_n = {R.norm(t): (cik, tk) for tk, (cik, t) in by_t.items()}
        p = mock.patch.object(R, "_TICKERS", (by_t, by_n)); p.start(); self.addCleanup(p.stop)

    def test_foreign_tickers_do_not_borrow_us_ciks(self):
        for m in (dict(name="ASM International", ticker="ASM.AS", country="Netherlands", status="public"),
                  dict(name="Siemens Energy", ticker="ENR.DE", status="public"),
                  dict(name="Siemens Energy", ticker="ENR", country="Germany", status="public"),
                  dict(name="Air Liquide", ticker="AI", exchange="Euronext Paris", country="France", status="public", sec_filer=False)):
            r = R.resolve(dict(m))
            self.assertIsNone(r.get("cik"), m)
            self.assertNotEqual(r.get("sec_filer"), True, m)

    def test_ticker_of_a_different_company_is_rejected(self):
        self.assertIsNone(R.resolve(dict(name="Siemens Energy", ticker="ENR", exchange="NYSE")).get("cik"))

    def test_us_listings_still_resolve(self):
        self.assertEqual(R.resolve(dict(name="Corning", ticker="GLW", status="public"))["cik"], "0000024741")
        self.assertEqual(R.resolve(dict(name="United Microelectronics (UMC)", ticker="UMC", exchange="TWSE / NYSE", country="Taiwan"))["cik"], "0001033767")
        self.assertEqual(R.resolve(dict(name="Berkshire Hathaway", ticker="BRK.B", exchange="NYSE"))["cik"], "0001067983")


if __name__ == "__main__":
    unittest.main()
