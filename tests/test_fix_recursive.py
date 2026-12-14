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

    def test_foreign_suffix_not_a_us_candidate(self):
        """D1 step 6: "X.Y" -> "X-Y" only for a one-letter share class; an exchange suffix or a numeric symbol is no US
        candidate, so SOI.PA can never become the SEC ticker SOI-PA and borrow a CIK."""
        for t in ("SOI.PA", "2330.TW", "3081.TWO", "4063.T", "IQE.L", "ASM.AS", "ENR.DE", "6503", "TSE:6503", "XETRA:MTX",
                  "n/a", "unverified", "6508 (unverified)", "", None):
            self.assertEqual(R._ticker_candidates(t), [], t)
        self.assertEqual(R._ticker_candidates("BRK.B"), ["BRK-B"])
        self.assertEqual(R._ticker_candidates("MOG.A / MOG.B"), ["MOG-A", "MOG-B"])
        self.assertEqual(R._ticker_candidates("NYSE:GLW"), ["GLW"])
        self.assertEqual(R._ticker_candidates("ASX / 3711.TW"), ["ASX"])
        # an exchange named in several words is still read as the token's exchange, not as a symbol
        self.assertEqual(R._ticker_candidates("NYSE American:XYZ"), ["XYZ"])
        self.assertEqual(R._ticker_candidates("Euronext Amsterdam:APAM"), [])
        self.assertEqual(R._ticker_candidates("Nasdaq Stockholm:SAND / NYSE:ABC"), ["ABC"])
        with mock.patch.object(R, "_TICKERS", ({"SOI-PA": ("0000000099", "SOITEC")}, {})):
            self.assertIsNone(R.resolve(dict(name="Soitec", ticker="SOI.PA", exchange="NYSE")).get("cik"))


class TestMakerIdentity(unittest.TestCase):
    """Verifier findings on D1: the site's makers carry structured SEC identity, so pages never parse the listing text."""
    def ident(self):
        from engine.ingestion.sec import identity as ID
        from tests.test_listing_identity import sec_rows, sec_submissions
        return ID.Identity(rows=sec_rows() + [[891014, "MINERALS TECHNOLOGIES INC", "MTX", "NYSE"]], submissions=sec_submissions)

    def test_subsidiary_has_parent_listing_and_no_ticker(self):
        m = dict(name="Universal Stainless & Alloy Products (now Aperam)", cik="0000931584", status="subsidiary", ticker=None, exchange=None,
                 parent="Aperam S.A.", parent_listing="Euronext Amsterdam:APAM")
        x = R.maker_identity(m, self.ident())
        self.assertEqual((x["cik"], x["tickers"], x["parent_listing"]), ("931584", [], "Euronext Amsterdam:APAM"))
        self.assertEqual(x["listing_status"]["status"], "delisted"); self.assertNotIn("APAM", x["tickers"])

    def test_foreign_listing_never_a_bare_ticker(self):
        with mock.patch.object(R, "_TICKERS", ({"MTX": ("0000891014", "MINERALS TECHNOLOGIES INC")}, {})):
            mtu = R.maker_identity(dict(name="MTU Aero Engines", ticker="MTX", exchange="XETRA", status="public"), self.ident())
            mtx = R.maker_identity(dict(name="Minerals Technologies", ticker="MTX", exchange="NYSE", status="public"), self.ident())
        self.assertEqual((mtu["cik"], mtu["tickers"], mtu["listings"]), (None, [], ["XETRA:MTX"]))
        self.assertEqual((mtx["cik"], mtx["tickers"]), ("891014", ["MTX"]))

    def test_composite_and_placeholder_rows_have_no_ticker(self):
        with mock.patch.object(R, "_TICKERS", ({}, {})):
            x = R.maker_identity(dict(name="Chlor-alkali producers (Dow, Olin, Westlake)", ticker="DOW / OLN / WLK", exchange="NYSE", status="composite"), self.ident())
        self.assertEqual(x["tickers"], [])

    def test_listing_text_with_placeholder_exchange(self):
        self.assertEqual(R.listing(dict(ticker="EROC", exchange="unknown (US)")), "EROC (exchange not confirmed)")
        self.assertEqual(R.listing(dict(ticker="ACCV", exchange="unknown")), "ACCV (exchange not confirmed)")
        self.assertEqual(R.listing(dict(ticker="n/a", exchange="n/a", status="state_owned")), "state_owned")
        self.assertEqual(R.listing(dict(ticker="MLM")), "MLM")
        self.assertEqual(R.listing(dict(ticker="PKE", exchange="NYSE")), "NYSE:PKE")

    def test_one_letter_exchange_suffix_is_a_class_only_when_sec_lists_it(self):
        with mock.patch.object(R, "_sec_lists", side_effect=lambda t: t == "MKC-V"):
            self.assertEqual(R._ticker_candidates("MKC.V"), ["MKC-V"])      # McCormick's voting class, not TSX Venture
            self.assertEqual(R._ticker_candidates("ABC.V"), [])
            self.assertEqual(R._ticker_candidates("4063.T"), [])


class TestVerifiedMatch(unittest.TestCase):
    """D1 step 7: a verified record matches a maker by symbol only within one exchange family."""
    def test_matches_requires_same_exchange_family(self):
        v = dict(name="IntelliEPI", ticker="TPEx:4971 (4971.TWO)")
        self.assertFalse(R._matches(dict(name="MEC Company", exchange="TSE", ticker="4971"), v))
        self.assertTrue(R._matches(dict(name="Intelligent Epitaxy Technology", exchange="TPEx", ticker="4971"), v))
        self.assertTrue(R._matches(dict(name="Intelligent Epitaxy Technology", ticker="4971.TWO"), v))
        mtx = dict(name="MTU Aero Engines", ticker="XETRA:MTX")
        self.assertFalse(R._matches(dict(name="Minerals Technologies", exchange="NYSE", ticker="MTX"), mtx))
        self.assertTrue(R._matches(dict(name="MTU Aero Engines AG", exchange="XETRA", ticker="MTX"), mtx))

    def test_no_exchange_falls_back_to_names(self):
        v = dict(name="Corning Incorporated", ticker="GLW")
        self.assertTrue(R._matches(dict(name="Corning", ticker="GLW"), v))
        self.assertFalse(R._matches(dict(name="Globe Life Works", ticker="GLW"), v))
        self.assertTrue(R._matches(dict(name="Corning Incorporated", exchange="NYSE", ticker="n/a"), v))

    def test_composite_maker_matched_by_name_only(self):
        v = dict(name="SECO/WARWICK", ticker="WSE:SWG")
        m = dict(name="Furnace builders (ALD, SECO/WARWICK, Ipsen)", exchange="WSE", ticker="SWG / ALD / IPS")
        self.assertFalse(R._matches(m, v))


class TestListingLabels(unittest.TestCase):
    """D1 findings 0 and 7: a listing label never glues a venue list to a symbol list; it pairs them by position."""
    GLUED = r"[A-Za-z]\s*/\s*[A-Za-z][A-Za-z ]*:[^\s/]+\s*/\s*[^\s:/()]+(?=$|[\s/(;,])"

    def ident(self):
        from engine.ingestion.sec import identity as ID
        return ID.Identity(rows=[[1854640, "Centerra Gold Inc.", "CGAU", "NYSE"], [1046179, "TAIWAN SEMICONDUCTOR MANUFACTURING CO LTD", "TSM", "NYSE"],
                                 [1046179, "TAIWAN SEMICONDUCTOR MANUFACTURING CO LTD", "TSMWF", "OTC"], [1122411, "ASE Technology Holding Co., Ltd.", "ASX", "NYSE"],
                                 [1033767, "UNITED MICROELECTRONICS CORP", "UMC", "NYSE"]], submissions={},
                           # synthetic cover pages (A2: an equity line is the one a cover page types common, ordinary, ADS or LP units)
                           covers={"1854640": [("Common Shares", "CGAU", "NYSE")], "1046179": [("American Depositary Shares", "TSM", "NYSE")],
                                   "1122411": [("American Depositary Shares", "ASX", "NYSE")], "1033767": [("American Depositary Shares", "UMC", "NYSE")]})

    def test_two_venue_two_ticker_maker(self):
        import re
        I = self.ident()
        cases = [(dict(name="Centerra Gold", ticker="CG / CGAU", exchange="TSX / NYSE", cik="1854640"), "TSX:CG / NYSE:CGAU"),
                 (dict(name="TSMC", ticker="2330.TW / TSM", exchange="TWSE / NYSE", cik="1046179"), "TWSE:2330 / NYSE:TSM"),
                 (dict(name="ASE Technology Holding", ticker="ASX / 3711", exchange="NYSE/TWSE", cik="1122411"), "NYSE:ASX / TWSE:3711"),
                 (dict(name="UMC", ticker="UMC / 2303", exchange="NYSE / TWSE", cik="1033767"), "NYSE:UMC / TWSE:2303")]
        with mock.patch.object(R, "_TICKERS", ({}, {})):
            for m, want in cases:
                idf = R.maker_identity(dict(m, status="public"), I)
                self.assertEqual(R.listing(m, idf), want)                  # the site's label, from the SEC-checked listings
                self.assertEqual(R.listing_label(m), want)                 # the research listings alone, paired by position
                self.assertIsNone(re.search(self.GLUED, R.listing(m, idf)))

    def test_unpaired_and_unconfirmed(self):
        self.assertEqual(R.listing(dict(ticker="1133 / 600875 / 601727", exchange="HKEX/SSE")), "1133 / 600875 / 601727 (listings unpaired: HKEX / SSE)")
        self.assertEqual(R.listing(dict(ticker="AZAD", exchange="NSE/BSE")), "AZAD (listings unpaired: NSE / BSE)")
        self.assertEqual(R.listing_label(dict(ticker="X / Y / Z", exchange="NYSE / TSX"), ["X"]), "X (listings unpaired: NYSE / TSX)")   # SEC tickers when known
        self.assertEqual(R.listing(dict(ticker="7769 (unverified)", exchange="TPEx")), "TPEx:7769 (unverified)")
        self.assertEqual(R.listing(dict(ticker="TGEN", exchange="unknown (US)")), "TGEN (exchange not confirmed)")

    def test_status_text_kept(self):
        ls = dict(status="pending", proposed=["MKAR"])
        self.assertEqual(R.listing(dict(ticker="MKAR", exchange="Nasdaq"), dict(cik="1", listing_status=ls, listings=[])),
                         "MKAR (proposed; no exchange or periodic report on file)")
        self.assertEqual(R.listing(dict(name="Pratt & Whitney", status="subsidiary", ticker="RTX", exchange="NYSE"),
                                   dict(cik=None, listings=[], parent_listing="NYSE:RTX")), "parent NYSE:RTX")


class TestAliasCik(unittest.TestCase):
    """D1 findings 9 and 6(e): a maker with no resolved CIK whose US symbol SEC gives the same company or a known parent takes
    that CIK; otherwise its conflict note says the CIK is not resolved, naming another company only when the names differ."""
    def ident(self):
        from engine.ingestion.sec import identity as ID
        rows = [[40545, "GENERAL ELECTRIC CO", "GE", "NYSE"], [1652044, "Alphabet Inc.", "GOOGL", "Nasdaq"], [2107018, "DPC Holdings PLC", "DPC", "NYSE"],
                [67347, "MODEXUS SOLUTIONS, INC.", "MOD", "NYSE"], [2079013, "Hall Chadwick Acquisition Corp", "HCAC", "Nasdaq"],
                [1, "RAIN ENHANCEMENT TECHNOLOGIES HOLDCO, INC.", "RAIN", "Nasdaq"]]
        subs = {67347: dict(formerNames=[dict(name="MODINE MANUFACTURING CO", **{"from": "1994-01-01", "to": "2026-06-01"})])}
        return ID.Identity(rows=rows, submissions=lambda c: subs.get(int(c), {}))

    def test_alias_sets_the_cik(self):
        I = self.ident()
        with mock.patch.object(R, "_TICKERS", ({}, {})):
            for name, tk, ex, cik in (("GE Aerospace", "GE", "NYSE", "40545"), ("Google (Alphabet)", "GOOGL", "NASDAQ", "1652044"),
                                      ("Doncasters / DPC Holdings", "DPC", "NYSE", "2107018"), ("Doncasters (DPC Holdings)", "DPC", "NYSE", "2107018"),
                                      ("Modine Manufacturing (Airedale by Modine)", "MOD", "NYSE", "67347")):
                x = R.maker_identity(dict(name=name, ticker=tk, exchange=ex, status="public"), I, conflicts=True)
                self.assertEqual((x["cik"], x["tickers"], x["ticker_conflicts"]), (cik, [tk], []), name)
                self.assertIn("company_tickers_exchange.json", x["cik_basis"])

    def test_no_alias_for_other_companies(self):
        from engine.ingestion.sec import identity as ID
        I = self.ident()
        with mock.patch.object(R, "_TICKERS", ({}, {})):
            rain = R.maker_identity(dict(name="Rain Carbon", ticker="RAIN", exchange="Nasdaq", status="public"), I, conflicts=True)
            spac = R.maker_identity(dict(name="REEcycle / Hall Chadwick Acquisition Corp", ticker="HCAC", exchange="Nasdaq", status="public"), I, conflicts=True)
            sub = R.maker_identity(dict(name="Pratt & Whitney (RTX)", ticker="GE", exchange="NYSE", status="subsidiary"), I, conflicts=True)
            none = R.maker_identity(dict(name="Azad Engineering", ticker="AZAD", status="public"), I, conflicts=True)
        self.assertIsNone(rain["cik"]); self.assertIsNone(spac["cik"]); self.assertIsNone(sub["cik"])
        # a shared first word is not proof either way: the note does not call the owner another company
        self.assertEqual(rain["ticker_conflicts"][0]["note"],
                         "SEC's ticker file lists RAIN for CIK 1 (RAIN ENHANCEMENT TECHNOLOGIES HOLDCO, INC.); CIK not resolved for this maker")
        with mock.patch.object(R, "_TICKERS", ({}, {})):
            rr = R.maker_identity(dict(name="Rolls-Royce", ticker="RR", exchange="NYSE", status="public"),
                                  ID.Identity(rows=[[2, "Richtech Robotics Inc.", "RR", "Nasdaq"]], submissions={}), conflicts=True)
        self.assertEqual(rr["ticker_conflicts"][0]["note"],
                         "SEC's ticker file gives RR to CIK 2 (Richtech Robotics Inc.), another company; CIK not resolved for this maker")
        self.assertTrue(spac["ticker_conflicts"][0]["note"].endswith("; CIK not resolved for this maker"))
        self.assertEqual(none["ticker_conflicts"][0]["note"], "AZAD is not in SEC's ticker file and no exchange is stated; CIK not resolved for this maker")

    def test_related_owner_not_called_another_company(self):
        from engine.ingestion.sec import identity as ID
        I = ID.Identity(rows=[[5, "ACME HOLDINGS GROUP INC", "ACMG", "NYSE"], [5, "ACME HOLDINGS GROUP INC", "ACMH", "NYSE"]], submissions={})
        with mock.patch.object(R, "_TICKERS", ({}, {})), mock.patch.object(R, "alias_cik", return_value=None):
            x = R.maker_identity(dict(name="Acme Widgets", ticker="ACMG", exchange="NYSE", status="public"), I, conflicts=True)
        self.assertEqual(x["ticker_conflicts"][0]["note"], "SEC's ticker file lists ACMG for CIK 5 (ACME HOLDINGS GROUP INC); CIK not resolved for this maker")


class TestCompositeSplit(TempSector):
    """D1 findings 1, 10 and 11: a composite maker row is split into one maker per company through the research import path;
    each row keeps the composite's evidence and checks and the research display name as its label, and a later import that
    brings the composite back splits it again."""
    COMP = "Linde plc / Air Liquide / Air Products"

    def composite(self):
        return dict(name=self.COMP, ticker="LIN", exchange="Nasdaq", cik="1707925", status="public", verdict="keep_flagged",
                    makes="Industrial hydrogen and nitrogen", evidence=[dict(url="https://example.com/gases", says="gas supply", **{"class": "hypothesis"})],
                    corrections="Three separate companies lumped in one entry; split them.",
                    other_listings=[dict(name="Air Liquide", listing="Euronext Paris:AI")], listing_check="composite listing note")

    def split_file(self):
        rows = [dict(name="Linde plc", label=self.COMP, split_from=self.COMP, ticker="LIN", exchange="Nasdaq", cik="1707925", status="public",
                     listing_check="SEC company_tickers_exchange.json: CIK 1707925 Nasdaq:LIN"),
                dict(name="Air Liquide", label=self.COMP, split_from=self.COMP, ticker="AI", exchange="Euronext Paris", status="public", country="France"),
                dict(name="Air Products and Chemicals", label=self.COMP, split_from=self.COMP, ticker="APD", exchange="NYSE", cik="2969", status="public")]
        return self.research_file(dict(nodes={"h2": dict(makers=rows)}))

    def test_split_and_reimport(self):
        with mock.patch.object(R, "_TICKERS", ({}, {})):
            R.import_research("t", "c", self.research_file(dict(nodes={"h2": dict(makers=[self.composite()])})))
            c = R.import_research("t", "c", self.split_file())
            rows = {m["name"]: m for m in c["makers"] if m["node_id"] == "h2"}
            self.assertEqual(sorted(rows), ["Air Liquide", "Air Products and Chemicals", "Linde plc"])
            for m in rows.values():
                self.assertEqual((m["label"], m["split_from"], m["verdict"], m["makes"]), (self.COMP, self.COMP, "keep_flagged", "Industrial hydrogen and nitrogen"))
                self.assertEqual([e["url"] for e in m["evidence"]], ["https://example.com/gases"])
                self.assertNotIn("other_listings", m)
            self.assertEqual((rows["Linde plc"]["cik"], rows["Air Products and Chemicals"]["cik"], rows["Air Liquide"].get("cik")), ("0001707925", "0000002969", None))
            self.assertEqual(rows["Linde plc"]["listing_check"], "SEC company_tickers_exchange.json: CIK 1707925 Nasdaq:LIN")
            self.assertEqual(c["splits"], [dict(node_id="h2", name=self.COMP, into=["Linde plc", "Air Liquide", "Air Products and Chemicals"])])
            # a re-import of the research file that still holds the composite, and a verifier check on it, split again
            c = R.import_research("t", "c", self.research_file(dict(nodes={"h2": dict(makers=[self.composite()])})))
            self.assertEqual(sorted(m["name"] for m in c["makers"] if m["node_id"] == "h2"), ["Air Liquide", "Air Products and Chemicals", "Linde plc"])
            W = []
            R.apply_checks(c, [dict(node_id="h2", name=self.COMP, verdict="keep", corrections="checked again", listing="composite listing")], W)
            rows = {m["name"]: m for m in c["makers"] if m["node_id"] == "h2"}
            self.assertEqual({(m["verdict"], m["corrections"]) for m in rows.values()}, {("keep", "checked again")})
            self.assertNotEqual(rows["Air Liquide"].get("listing_check"), "composite listing")
            self.assertEqual(W, [])
            site = self.site()
        lab = {m["name"]: (m["label"], m["listing"]) for m in site["makers"]}
        self.assertEqual(lab["Air Liquide"], (self.COMP, "Euronext Paris:AI"))

    def test_same_file_imported_twice_on_one_day_is_one_run(self):
        # a rebuild imports the split files again: the chain file must come out byte-identical, with no second run entry
        with mock.patch.object(R, "_TICKERS", ({}, {})):
            R.import_research("t", "c", self.research_file(dict(nodes={"h2": dict(makers=[self.composite()])})))
            p = self.split_file()
            R.import_research("t", "c", p)
            before = open(R.chain_path("t", "c"), "rb").read()
            c = R.import_research("t", "c", p)
            self.assertEqual(sum(1 for x in c["runs"] if x.get("kind") == "research" and x.get("source") == R.repo_path(p)), 1)
            self.assertEqual(open(R.chain_path("t", "c"), "rb").read(), before)


if __name__ == "__main__":
    unittest.main()
