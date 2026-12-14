"""R4 identity display: coverage reasons beside a live home listing (F0), labels from each ticker's own class (F1, F3),
an ADS issuer's own home listings (F2), balanced reason texts (F5), the successor basis when names differ (F6), "equity
listing unresolved" (F10), split rows that duplicate a company (F11), connection groups joined on CIK and research symbols
without "(unverified)" notes (F18). Real SEC values from the cache where a test reads SEC (SEC_CACHE_ONLY=1); a test whose
SEC file is not cached is skipped, never fetched."""
import glob, json, os, unittest, urllib.request
from contextlib import contextmanager

from engine import config
from engine.ingestion.sec import identity as ID
from engine.discovery import parts as P, connections as CN, recursive as R
from engine.valuation import backlog as B

ROOT = config.ROOT


@contextmanager
def no_network():
    """SEC reads come from the cache only: an uncached URL raises instead of going to the network."""
    real = urllib.request.urlopen
    def blocked(*a, **k): raise OSError("network blocked in tests")
    urllib.request.urlopen = blocked
    try: yield
    finally: urllib.request.urlopen = real


def sec_record(cik):
    """identity.compact_record of a CIK from the SEC cache, or a skip when the cache cannot give it."""
    try:
        with no_network(): return ID.compact_record(ID.default().record(cik))
    except Exception as e:                                   # no cached ticker file or submissions on this machine
        raise unittest.SkipTest(f"SEC cache for CIK {cik} not at hand: {e}")


# Kyocera (CIK 57083), as SEC's files give it: the last 20-F (2018-06-27) and the Form 25 that delisted its NYSE ADR
KYO = dict(cik="57083", listings=["TSE:6971"], equity_reason="EQUITY_DELISTED",
           reporting_status=dict(status="reports_not_current", date="2018-06-27", form="20-F", accession="0001193125-18-204611"),
           listing_status=dict(status="delisted", scope="equity class", date="2018-06-15", form="25", accession="0001193125-18-193509",
                               security_type="ads"),
           tickers=["KYOCF", "KYOAY"],
           securities=[dict(ticker="KYOCF", exchange="OTC", listing="otc", security_type="unknown"),
                       dict(ticker="KYOAY", exchange="OTC", listing="otc", security_type="unknown")])


class TestCoverageReason(unittest.TestCase):
    """F0: a live home listing stays; the SEC facts read as a coverage reason that cites the filing."""
    def test_kyocera(self):
        note = ID.coverage_note(KYO["reporting_status"], KYO["listing_status"], KYO["equity_reason"])
        self.assertEqual(note, "no current SEC reports (latest periodic report 20-F 2018-06-27, 0001193125-18-204611); "
                               "US ADR delisted 2018-06-15, Form 25 0001193125-18-193509")
        self.assertEqual(ID.home_listing_text(KYO["listings"], KYO["reporting_status"], KYO["listing_status"], KYO["equity_reason"]),
                         f"TSE:6971 ({note})")
        self.assertTrue(ID.balanced(ID.home_listing_text(KYO["listings"], KYO["reporting_status"], KYO["listing_status"], KYO["equity_reason"])))
        # eligibility is unchanged: SEC-based screens still leave it out
        self.assertEqual([e["code"] for e in ID.eligibility(KYO["reporting_status"], KYO["listing_status"], KYO["equity_reason"])],
                         ["REPORTS_NOT_CURRENT", "EQUITY_DELISTED"])

    def test_registered_without_periodic_report_cites_the_date(self):
        # SK hynix (CIK 2120882): registered by an 8-A12B, no periodic report on file; the reason cites form, accession and date
        rs = dict(status="reports_not_current", date="2026-07-09", form="8-A12B", accession="0001193125-26-299071")
        ls = dict(status="unresolved", scope="equity class")
        self.assertEqual(ID.coverage_note(rs, ls, "EQUITY_UNRESOLVED"),
                         "no current SEC reports (no periodic report on file; registered: 8-A12B 0001193125-26-299071 2026-07-09); "
                         "no verified US equity line")

    def test_no_home_listing_keeps_not_investable(self):
        self.assertIsNone(ID.home_listing_text(["NYSE:XYZ", "OTC:XYZF"], KYO["reporting_status"], KYO["listing_status"], KYO["equity_reason"]))
        self.assertIsNone(ID.home_listing_text(["TSE:6971"], None, dict(status="exchange_listed", ticker="X"), None))   # covered: no reason

    def test_parts_report_cell(self):
        cell = P.tk(KYO)
        self.assertTrue(cell.startswith("KYOCF (type unknown), KYOAY (type unknown), TSE:6971; no current SEC reports (latest periodic report "
                                        "20-F 2018-06-27, 0001193125-18-204611); US ADR delisted 2018-06-15, Form 25 0001193125-18-193509"), cell)
        self.assertNotIn("equity delisted)", cell)

    def test_terminated_with_unresolved_line(self):
        rs = dict(status="terminated", date="2012-04-27", form="15F-12B", accession="0001193125-12-188106")
        ls = dict(status="unresolved", scope="equity class")
        self.assertEqual(ID.coverage_note(rs, ls, "EQUITY_UNRESOLVED"),
                         "no current SEC reports (SEC reporting terminated 2012-04-27, 15F-12B 0001193125-12-188106); no verified US equity line")


class TestOwnListings(unittest.TestCase):
    """F2: an ADS issuer's home listings are its own; "parent" only for a different issuer."""
    SPT = dict(cik="908732", tickers=["SPTJF"], listings=["OTC:SPTJF"], parent_listing="SSE:600688 / HKEX:0338", equity_ticker="SPTJF",
               securities=[dict(ticker="SPTJF", exchange="OTC", listing="otc", security_type="ads")])

    def test_sinopec_shanghai(self):
        self.assertTrue(ID.ads_issuer(self.SPT))
        self.assertEqual(ID.own_listings(self.SPT), (["OTC:SPTJF", "SSE:600688", "HKEX:0338"], None))
        cell = P.tk(self.SPT)
        self.assertNotIn("parent", cell)
        self.assertIn("SSE:600688", cell)

    def test_subsidiary_keeps_parent(self):
        sub = dict(cik=None, listings=[], parent_listing="NYSE:CAT")
        self.assertFalse(ID.ads_issuer(sub))
        self.assertEqual(ID.own_listings(sub), ([], "NYSE:CAT"))
        usap = dict(cik="931584", listings=[], parent_listing="Euronext Amsterdam:APAM",
                    listing_status=dict(status="delisted", security_type="common"))
        self.assertEqual(ID.own_listings(usap), ([], "Euronext Amsterdam:APAM"))


class TestReasonTexts(unittest.TestCase):
    """F5: every eligibility reason text has balanced brackets; F10: no ticker and an unverified successor reads unresolved."""
    def test_balanced_on_backlog(self):
        f = os.path.join(ROOT, "sectors", "datacenter", "site", "backlog.json")
        if not os.path.exists(f): self.skipTest("no backlog.json")
        texts = []
        for c in json.load(open(f)).get("companies") or []:
            for code in [e["code"] if isinstance(e, dict) else e for e in c.get("eligibility") or []]:
                texts.append((c["name"], ID.reason_text(code, c.get("reporting_status"), c.get("listing_status"))))
        self.assertGreater(len(texts), 4)
        bad = [(n, t) for n, t in texts if not ID.balanced(t)]
        self.assertEqual(bad, [])

    def test_crawford_and_xinxu(self):
        for cik in ("47307", "1875994"):           # CRAWFORD UNITED Corp, XINXU COPPER INDUSTRY TECHNOLOGY Ltd
            r = sec_record(cik)
            for e in ID.eligibility(r.get("reporting_status"), r.get("listing_status"), r.get("equity_reason")):
                t = ID.reason_text(e["code"], r.get("reporting_status"), r.get("listing_status"))
                self.assertTrue(ID.balanced(t), t)
                self.assertNotIn("((", t)

    def test_balanced(self):
        self.assertTrue(ID.balanced("a (b (c) d) e"))
        self.assertFalse(ID.balanced("a (b (c d) e"))
        self.assertFalse(ID.balanced("a) (b"))

    def test_unresolved_listing_words(self):
        for cik, other in (("1816937", "1906364"), ("1450123", "1791942")):   # BOXABL, JBS S.A.
            r = sec_record(cik)
            ls = r.get("listing_status") or {}
            if ls.get("status") != "none" or r.get("equity_reason") != "EQUITY_UNRESOLVED": self.skipTest(f"{cik}: not the R4 case any more")
            sn = ID.short_note(r.get("reporting_status"), ls, r.get("equity_reason"))
            self.assertTrue(sn.startswith("equity listing unresolved (candidate successor not verified)"), sn)
            self.assertNotIn("not listed", sn)
            self.assertIn("equity listing unresolved: not listed (no ticker in", ID.identity_note(r.get("reporting_status"), ls, r.get("equity_reason")))
            # F6: the names differ, so the basis says the normalised names match and quotes both SEC names
            b = (ls.get("successor") or {}).get("basis") or ""
            self.assertIn(f"the name of CIK {other} in {ID.TICKERS_SOURCE} match once legal forms and punctuation are left out", b)
            self.assertEqual(b.count("'"), 4, b)

    def test_boxabl_basis_names(self):
        b = ((sec_record("1816937").get("listing_status") or {}).get("successor") or {}).get("basis") or ""
        self.assertTrue(b.endswith("'BOXABL Corp.' vs 'BOXABL Inc.'"), b)
        self.assertNotIn("is the name of CIK", b)


class TestLabelsFromCompany(unittest.TestCase):
    """F1: a part's supplier and buyer rows carry no securities; the report types them from the company of the same CIK."""
    def test_codi_in_rare_earth_report(self):
        f = os.path.join(ROOT, "sectors", "materials", "parts", "rare-earth-magnets.json")
        if not os.path.exists(f): self.skipTest("no rare-earth-magnets parts dataset")
        d = P.expand_identity(json.load(open(f)))          # rows give each CIK's SEC status once (parts.compact_identity)
        md = P.report(d)
        lines = [l for l in md.splitlines() if l.startswith("- Compass Diversified Holdings (")]
        self.assertTrue(lines)
        for l in lines: self.assertIn("(CODI, CODI-PB (preferred), CODI-PA (preferred), CODI-PC (preferred))", l)
        # no SEC line of any company that is not its equity is shown bare in the supplier and buyer lines
        by = {str(c.get("cik") or "").lstrip("0"): c for c in d.get("companies") or [] if c.get("cik")}
        bare = []
        for p in d["parts"]:
            for x in (p.get("suppliers") or []) + (p.get("buyers") or []):
                row = P.with_company_identity(x, by)
                types, eq = ID.ticker_types(row), str(row.get("equity_ticker") or "").upper()
                labels = ID.ticker_labels(row, [t for t in row.get("tickers") or []] if row.get("cik") else [])
                for t, lab in zip([t.upper() for t in row.get("tickers") or []] if row.get("cik") else [], labels):
                    if lab == t and (row.get("equity_reason") or (types.get(t) and types[t] not in ID.EQUITY_TYPES and t != eq)): bare.append((x["name"], t))
        self.assertEqual(bare, [])


class TestSplitRows(unittest.TestCase):
    """F11: a split record names the chain's own row for the company, and a row left under an old split name merges into it."""
    def test_split_records_use_chain_names(self):
        n = 0
        for f in sorted(glob.glob(os.path.join(ROOT, "research", "chains", "raw", "*-splits.json"))):
            chain = os.path.basename(f)[:-len("-splits.json")]
            paths = glob.glob(os.path.join(ROOT, "sectors", "*", "chains", f"{chain}.json"))
            if not paths: continue
            c = json.load(open(paths[0]))
            for nid, node in json.load(open(f))["nodes"].items():
                for rec in node.get("makers") or []:
                    sp = R.split_entry(c, nid, rec.get("split_from"))
                    if sp is None: continue
                    n += 1
                    into = [x for x in sp.get("into") or [] if R.norm(x) == R.norm(rec["name"])]
                    self.assertEqual(len(into), 1, f"{chain}/{nid}: split record {rec['name']!r} is not one of the chain's split rows {sp.get('into')}")
        self.assertGreater(n, 10)

    def test_every_split_name_is_one_row_per_part(self):
        n = 0
        for f in sorted(glob.glob(os.path.join(ROOT, "sectors", "*", "parts", "*.json"))):
            if f.endswith(".triage.json"): continue
            d = json.load(open(f))
            paths = glob.glob(os.path.join(ROOT, "sectors", "*", "chains", f"{d['chain']}.json"))
            if not paths: continue
            c = json.load(open(paths[0]))
            P.merge_stale_split_rows(d, c)
            for sp in c.get("splits") or []:
                p = next((x for x in d["parts"] if x["node_id"] == sp.get("node_id")), None)
                if p is None: continue
                rows = [r for k in ("suppliers", "rejected") for r in p.get(k) or []]
                for name in sp.get("into") or []:
                    same = [r for r in rows if R.norm(r["name"]) == R.norm(name) or
                            (r.get("source") == "research" and not r.get("cik") and R.same_company_name(r["name"], name))]
                    n += 1
                    self.assertLessEqual(len(same), 1, f"{d['chain']}/{sp['node_id']}: {name!r} has rows {[r['name'] for r in same]}")
        self.assertGreater(n, 10)

    def test_senko(self):
        chain = dict(makers=[dict(node_id="n", name="SENKO Advanced Components", split_from="Aerotech, Santec and Senko (PICAlign)", status="private"),
                             dict(node_id="n", name="Aerotech")],
                     splits=[dict(node_id="n", name="Aerotech, Santec and Senko (PICAlign)", into=["Aerotech", "SENKO Advanced Components"])])
        d = dict(parts=[dict(node_id="n", suppliers=[dict(name="SENKO Advanced Components", source="research", cik=None, doc_url=None),
                                                        dict(name="Senko", source="research", cik=None, doc_url="https://example.org/x", quote="q"),
                                                        dict(name="Aerotech", source="research", cik=None)])],
                 companies=[dict(key="name:senkoadvancedcomponents", name="SENKO Advanced Components"), dict(key="name:senko", name="Senko"),
                            dict(key="name:aerotech", name="Aerotech")])
        self.assertEqual(P.merge_stale_split_rows(d, chain), [("Senko", "SENKO Advanced Components")])
        self.assertEqual([r["name"] for r in d["parts"][0]["suppliers"]], ["SENKO Advanced Components", "Aerotech"])
        self.assertEqual(d["parts"][0]["suppliers"][0]["doc_url"], "https://example.org/x")
        self.assertEqual([c["name"] for c in d["companies"]], ["SENKO Advanced Components", "Aerotech"])
        # a short first word ("GE") is no match: nothing else merges
        self.assertEqual(P.merge_stale_split_rows(d, chain), [])


class TestResearchSymbols(unittest.TestCase):
    """F18: "(unverified)" is a flag, never part of a symbol; a placeholder symbol is no ticker."""
    def test_parse_listing(self):
        self.assertEqual(P.parse_listing(dict(ticker="033100 (unverified)", exchange="KRX")), ("KRX", ["033100"]))
        self.assertEqual(P.parse_listing(dict(ticker="UNVERIFIED", exchange="TOKYO (UNVERIFIED)")), ("TOKYO", []))
        self.assertTrue(P.unsure(dict(ticker="033100 (unverified)")))
        self.assertFalse(P.unsure(dict(ticker="MKAR (proposed)")))
        self.assertEqual(P.parse_listing(dict(ticker="CG / CGAU", exchange="TSX / NYSE")), ("TSX / NYSE", ["CG", "CGAU"]))

    def test_research_rows(self):
        chain = dict(makers=[dict(node_id="n", name="Jeryong Electric", ticker="033100 (unverified)", exchange="KRX", status="public")])
        rows = P.research_suppliers(chain, "n")
        self.assertEqual(rows[0]["tickers"], ["033100"])
        self.assertTrue(rows[0]["tickers_unverified"])

    def test_research_identity_cleans_written_rows(self):
        class NoIdent:                     # a row without a CIK: no SEC tickers of its own, and its KRX symbol is not a US one
            def identity(self, cik):
                assert cik is None, "no SEC record read for a row without a CIK"
                return dict(tickers=[], exchanges=[])
            def owner(self, sym): raise AssertionError("a KRX symbol is not looked up in SEC's US ticker table")
        r = dict(cik=None, name="Jeryong Electric", tickers=["033100 (UNVERIFIED)"], exchange="KRX")
        out = P.research_identity(r, [dict(name="Jeryong Electric", ticker="033100 (unverified)", exchange="KRX")], {}, NoIdent())
        self.assertEqual(out["tickers"], ["033100"])
        self.assertTrue(out["tickers_unverified"])
        self.assertEqual(out["listings"], ["KRX:033100"])
        out = P.research_identity(dict(cik=None, name="Tateho", tickers=["UNVERIFIED"], exchange="TOKYO (UNVERIFIED)"),
                                  [dict(name="Tateho", ticker="UNVERIFIED", exchange="TOKYO (UNVERIFIED)")], {}, NoIdent())
        self.assertEqual((out["tickers"], out["exchange"], out["tickers_unverified"]), ([], "TOKYO", True))

    def test_bracketed_notes_and_parent_symbols(self):
        # the gas-turbines and rare-earth chain records as written: "ACX (parent)" for two Acerinox subsidiaries, and a row
        # naming two companies whose symbols carry who they belong to
        self.assertEqual(P.parse_listing(dict(ticker="000657 (parent) / 002378 (Zhangyuan)", exchange="SZSE")), ("SZSE", ["000657", "002378"]))
        self.assertEqual(P.parse_listing(dict(ticker="ACX (parent)", exchange="BME")), ("BME", ["ACX"]))
        class NoIdent:
            def identity(self, cik): return dict(tickers=[], exchanges=[])
            def owner(self, sym): return None
        mk = dict(name="Haynes International, Inc.", ticker="ACX (parent)", exchange="BME", status="subsidiary",
                  parent="Acerinox S.A. (BME:ACX); ownership not re-verified this run", node_id="combustor-sheet-alloys")
        for tick in (["ACX (PARENT)"], ["ACX"]):                     # a row written before this fix, and one built now
            out = P.research_identity(dict(cik=None, name=mk["name"], tickers=tick, exchange="BME"), [mk], {}, NoIdent())
            self.assertEqual((out["tickers"], out["parent_listing"]), ([], "BME:ACX"))
        out = P.research_identity(dict(cik=None, name="China Tungsten", tickers=["000657 (PARENT)", "002378 (ZHANGYUAN)"], exchange="SZSE"),
                                  [dict(name="China Tungsten", ticker="000657 (parent) / 002378 (Zhangyuan)", exchange="SZSE", status="public")],
                                  {}, NoIdent())
        self.assertEqual(out["tickers"], ["000657", "002378"])          # no parent listing: both are the row's own


class TestConnectionsCik(unittest.TestCase):
    """F18: connection groups that share a CIK are one company, whatever their names or listing text."""
    def test_cik_merge(self):
        row = lambda name, cik=None: dict(m=dict(name=name, cik=cik))
        a = [row("Universal Stainless & Alloy Products", "931584")]
        b = [row("Aperam")]
        c = [row("Universal Stainless & Alloy Products (now Aperam)", "0000931584")]
        out = CN._cik_merge([a, b, c])
        self.assertEqual([[r["m"]["name"] for r in g] for g in out],
                         [["Universal Stainless & Alloy Products", "Universal Stainless & Alloy Products (now Aperam)"], ["Aperam"]])
        self.assertEqual(len(CN._cik_merge([[row("X")], [row("Y")]])), 2)

    def test_chains_usap(self):
        chains = []
        for f in sorted(glob.glob(os.path.join(ROOT, "sectors", "*", "chains", "*.json"))):
            c = json.load(open(f))
            if isinstance(c, dict) and c.get("makers"):
                c["makers"] = [m for m in c["makers"] if str(m.get("cik") or "").lstrip("0") == "931584"]
                chains.append(c)
        if not any(c["makers"] for c in chains): self.skipTest("no Universal Stainless rows")
        CN_listing = CN._listing
        try:
            CN._listing = lambda m, ident=None: ""          # the grouping alone; listing text is checked elsewhere
            groups = [g for g in CN.companies(chains)]
        finally:
            CN._listing = CN_listing
        self.assertEqual(len(groups), 1, [g["name"] for g in groups])
        nodes = {(c["chain"], n) for c in groups[0]["chains"] for n in c["node_ids"]}
        self.assertIn(("gas-turbines", "superalloy-master-alloy"), nodes)
        self.assertIn(("gas-turbines", "combustor-sheet-alloys"), nodes)


class TestShareText(unittest.TestCase):
    """F9: the backlog report's share line gives both cover dates and both accessions."""
    def test_pke_pair(self):
        c = dict(shares_yoy=0.107, shares_from=19905823, shares_from_date="2025-10-07", shares_from_accn="0001437749-25-030897",
                 shares_to=22031235, shares_to_date="2026-10-05", shares_to_accn="0001437749-26-032567", shares_basis="x")
        t = B.share_pair_text(c)
        self.assertIn("0001437749-25-030897", t)
        self.assertIn("0001437749-26-032567", t)
        self.assertIn("2025-10-07", t)
        self.assertIn("2026-10-05", t)


if __name__ == "__main__":
    unittest.main()


class TestParentListingExchange(unittest.TestCase):
    """F10: a subsidiary's US parent listing takes the exchange SEC's ticker file gives the symbol (Linde plc: Nasdaq:LIN)."""
    def test_linde_amt(self):
        try:
            with no_network():
                ident = ID.default()
                own = ident.owner("LIN")
        except Exception as e:
            self.skipTest(f"SEC ticker file not cached: {e}")
        if not own or own.get("exchange") != "Nasdaq": self.skipTest("SEC's ticker file no longer lists LIN on Nasdaq")
        e = dict(tickers=[], listings=[], parent_listing=None, ticker_conflicts=[])
        with no_network():
            B.merge_identity(e, dict(name="Linde Advanced Material Technologies", status="subsidiary", parent_listing="NYSE:LIN"), None, ident)
        self.assertEqual(e["parent_listing"], "Nasdaq:LIN")
        e = dict(tickers=[], listings=[], parent_listing=None, ticker_conflicts=[])
        with no_network():
            B.merge_identity(e, dict(name="Aperam unit", status="subsidiary", parent_listing="Euronext Amsterdam:APAM"), None, ident)
        self.assertEqual(e["parent_listing"], "Euronext Amsterdam:APAM")      # a non-US parent listing is the research's


class TestNegativeCache(unittest.TestCase):
    """F17: a filed document SEC answered 404 for is recorded once (<sha1>.404 beside the cache) and never requested again, so a
    cache-only run does not depend on whether the page was asked for before. Only filed documents (Archives) are recorded."""
    def setUp(self):
        import tempfile
        from engine.ingestion.sec import http as H
        self.H, self.real, self.tmp = H, H.CACHE, tempfile.mkdtemp()
        H.CACHE = self.tmp
    def tearDown(self):
        import shutil
        self.H.CACHE = self.real
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_404_recorded_once(self):
        import hashlib, urllib.error
        url = "https://www.sec.gov/Archives/edgar/data/47710/000119312510149406/R1.htm"
        calls = []
        def not_found(req, *a, **k):
            calls.append(getattr(req, "full_url", req))
            raise urllib.error.HTTPError(getattr(req, "full_url", ""), 404, "Not Found", {}, None)
        real = urllib.request.urlopen
        urllib.request.urlopen = not_found
        try:
            ident = ID.Identity(rows=[])
            self.assertEqual(ident._get(url), b"")
            self.assertTrue(os.path.exists(os.path.join(self.tmp, hashlib.sha1(url.encode()).hexdigest() + ".404")))
            self.assertEqual(ID.Identity(rows=[])._get(url), b"")       # a new reader: the marker answers, no request
            self.assertEqual(len(calls), 1)
            other = "https://data.sec.gov/submissions/CIK0001445214.json"   # not a filed document nor company facts: no marker
            self.assertEqual(ident._get(other), b"")
            self.assertFalse(os.path.exists(os.path.join(self.tmp, hashlib.sha1(other.encode()).hexdigest() + ".404")))
            # R5 F9: a company-facts 404 (Soitec) is recorded too, so a cache-only run does not ask again; the marker expires
            # after a day outside cache-only runs (tests/test_identity_r5i.py TestFetchDocMarker)
            facts = "https://data.sec.gov/api/xbrl/companyfacts/CIK0001445214.json"
            self.assertEqual(ident._get(facts), b"")
            self.assertTrue(os.path.exists(os.path.join(self.tmp, hashlib.sha1(facts.encode()).hexdigest() + ".404")))
        finally:
            urllib.request.urlopen = real

    def test_parts_reader_honours_the_record(self):
        # the parts builder's identity reader goes through the same record (a cache-only parts rebuild asked SEC again for
        # R1.htm of Aura Minerals' 20-F, a filing without XBRL, on every run)
        import hashlib
        url = "https://www.sec.gov/Archives/edgar/data/1468642/000117184326002127/R1.htm"
        with open(os.path.join(self.tmp, hashlib.sha1(url.encode()).hexdigest() + ".404"), "w") as fh: fh.write(url + "\n")
        with no_network():
            self.assertEqual(P.make_identity()._get(url), b"")
            self.assertEqual(ID.fetch_doc(url), b"")

    def test_other_errors_not_recorded(self):
        import hashlib
        url = "https://www.sec.gov/Archives/edgar/data/1107457/000095012309069073/R1.htm"
        real, sleep = urllib.request.urlopen, self.H.time.sleep
        def down(*a, **k): raise OSError("network down")
        urllib.request.urlopen, self.H.time.sleep = down, (lambda s: None)
        try:
            with self.assertRaises(RuntimeError): ID.Identity(rows=[])._get(url)
            self.assertFalse(os.path.exists(os.path.join(self.tmp, hashlib.sha1(url.encode()).hexdigest() + ".404")))
        finally:
            urllib.request.urlopen, self.H.time.sleep = real, sleep
