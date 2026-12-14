"""Round-6 identity fixes (R6-I): the coverage reason of a row with no CIK says "not in SEC's ticker file" only when SEC's
ticker file has nothing for it by name (ADR and state marks and spacing left out), by the US symbols its research names, or
by a listing another row carries a CIK for; else "SEC registration not checked (...)". A private maker being bought by a
listed company (Vacuumschmelze, Energy Fuels) or merging with a SPAC (REEcycle, Hall Chadwick Acquisition Corp) never
carries the buyer's or the SPAC's CIK, tickers or listing, in the chains or the parts datasets. Parts research rows take the
CIK the chain rows of the same issuer carry. A public maker whose research gives no usable symbol reads "listing not verified
(research names TSE)" with the coverage reason, never a bare "public". The chain reports' maker tables show a home listing
with its coverage reason, as the site does. Real SEC values from the local cache (engine/ingestion/sec/http.py,
.cache/docs): the checks that need it are skipped when this machine has no cached copy of SEC's ticker file.
Run: SEC_CACHE_ONLY=1 python -m pytest -q tests/test_identity_r6i.py"""
import datetime, hashlib, os, re, unittest
from engine import config
from engine.ingestion.sec import identity as ID, http as H
from engine.discovery import connections as CN, parts as P, recursive as R

TODAY = datetime.date(2026, 12, 12)

def cached(url): return os.path.exists(os.path.join(H.CACHE, hashlib.sha1(url.encode()).hexdigest() + ".gz"))
HAVE_SEC = cached(ID.TICKERS_URL)

ABSENT = r"not in SEC's ticker file \(no company of this name in SEC company_tickers_exchange\.json, read \d{4}-\d\d-\d\d\)"
VAC_BUYER, HCAC_SPAC = 1385849, 2079013

def chain_rows(pattern, keep_dropped=False):
    """(chain, maker) of every chain row whose name matches pattern."""
    out = []
    for s in config.chain_sectors():
        for c in R.chains(s):
            for m in c.get("makers") or []:
                if (keep_dropped or m.get("verdict") != "drop") and re.search(pattern, m.get("name") or ""): out.append((c["chain"], m))
    return out

def cik_int(x):
    try: return int(str(x or "").strip() or 0) or None
    except ValueError: return None


class TestRules(unittest.TestCase):
    """The name, symbol and label rules alone (no SEC file needed)."""

    def test_ticker_file_key_drops_depositary_marks_and_spacing(self):
        for sec, research in (("JEOL LTD/ADR", "JEOL Ltd."), ("MINEBEA MITSUMI Inc.", "MinebeaMitsumi"), ("IHI Corporation/ADR", "IHI Corporation"),
                              ("IQE PLC/ADR", "IQE plc"), ("SONY GROUP CORP /ADR/", "Sony Group")):
            self.assertEqual(ID.ticker_file_key(sec), ID.ticker_file_key(research), (sec, research))
        self.assertNotEqual(ID.ticker_file_key("Mitsubishi Heavy Industries"), ID.ticker_file_key("Mitsubishi Electric"))
        self.assertEqual(ID.ticker_file_key(""), "")

    def test_us_research_symbols(self):
        # US and OTC symbols only: a home-market symbol is never looked up in SEC's US ticker table (LSE:RR is not RR on Nasdaq)
        for (t, ex), want in ((("2330 / TSM", "TWSE / NYSE"), ["TSM"]), (("UCU", "TSXV (also OTCQX: UURAF)"), ["UURAF"]),
                              (("RR", "LSE"), []), (("RR.", "LSE"), []), (("6501", "TSE"), []), (("SAF", "Euronext Paris"), []),
                              (("2330.TW", None), []), (("7011", None), []), (("HCAC", "Nasdaq"), ["HCAC"]), (("TSM", None), ["TSM"])):
            self.assertEqual(ID.us_research_symbols(t, ex), want, (t, ex))

    def test_parent_text_pairs_one_symbol_with_several_venues_as_the_label_does(self):
        self.assertEqual(R.parent_text("Euronext Brussels/Athens:CENER"), "CENER (listings unpaired: Euronext Brussels / Athens)")
        for pl in ("TSE:6501", "NSE:POWERINDIA", "NYSE:BRK-B / NYSE:BRK-A"): self.assertEqual(R.parent_text(pl), pl)

    def test_group_names(self):
        for n in ("Samsung Electronics, Intel, Micron (captive)", "In-house builders: Less Common Metals (USA Rare Earth)",
                  "Toyo Tanso, Tokai Carbon, SGL, Mersen, Ibiden, Fangda (graphite makers)", "Air Liquide / Linde / Matheson",
                  "Japanese niche metal makers (for example Santoku, Shin-Etsu Chemical, Daido Steel group)"):
            self.assertTrue(R.group_name(n), n)
        for n in ("Tateho Chemical Industries Co., Ltd.", "Cenergy Holdings", "Chang Chun Group (Chang Chun Petrochemical)",
                  "Hitachi (Johnson Controls-Hitachi Air Conditioning; Hitachi Global Air Solutions)", "Saginomiya Seisakusho",
                  "REEcycle Holdings, Inc. (via Hall Chadwick Acquisition Corp, Nasdaq:HCAC)"):
            self.assertFalse(R.group_name(n), n)

    def test_unverified_listing(self):
        f = R.unverified_listing
        self.assertEqual(f(dict(name="Tateho Chemical Industries Co., Ltd.", status="public", ticker="unverified", exchange="TSE")),
                         "listing not verified (research names TSE)")
        self.assertEqual(f(dict(name="Cobetter Filtration Group", status="public", ticker="unverified",
                                exchange="Shenzhen (ChiNext) / Chinese listing unverified")), "listing not verified (research names Shenzhen)")
        self.assertEqual(f(dict(name="Konoshima Chemical Co., Ltd.", status="public", ticker="unverified", exchange=None)), "listing not verified")
        for m in (dict(name="Tateho", status="private", exchange="TSE"),                 # not called public
                  dict(name="Foo Widgets", status="public", ticker="FOO", exchange="TSE"),  # a listing the label pairs
                  dict(name="A Co, B Co, C Co", status="public", exchange="TSE"),         # a group of companies
                  dict(name="Foo Widgets", status="public", exchange="TSE", parent_listing="TSE:1234")):
            self.assertIsNone(f(m), m)
        self.assertIsNone(f(dict(name="Foo Widgets", status="public", exchange="TSE"), dict(cik="0000000001")))


@unittest.skipUnless(HAVE_SEC, "no cached copy of SEC's ticker file")
class TestTickerFileCheck(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.ident = ID.Identity(today=TODAY)

    def test_absent_only_when_nothing_matches(self):
        for n in ("Safran", "Mitsubishi Heavy Industries", "Tateho Chemical Industries Co., Ltd.", "Konoshima Chemical Co., Ltd."):
            self.assertEqual(ID.ticker_file_check(n, self.ident), ("absent", []), n)
        self.assertRegex(ID.ticker_file_note("absent", (), self.ident), "^" + ABSENT + "$")

    def test_adr_registrants_and_spacing_are_found_by_name(self):
        for n, cik, sec in (("JEOL Ltd.", 2089509, "JEOL LTD/ADR"), ("IHI Corporation", 1567526, "IHI Corporation/ADR"),
                            ("IQE plc", 1550405, "IQE PLC/ADR"), ("MinebeaMitsumi", 1034983, "MINEBEA MITSUMI Inc.")):
            st, c = ID.ticker_file_check(n, self.ident)
            self.assertEqual(st, "candidates", n); self.assertIn(cik, [int(x["cik"]) for x in c], n)
            self.assertRegex(ID.ticker_file_note(st, c, self.ident),
                             r"^SEC registration not checked \(SEC company_tickers_exchange\.json, read [\d-]+, lists "
                             + re.escape(f"{sec} (CIK {cik})") + r"(; [^)]*\))*; not verified as this company\)$")

    def test_symbols_the_research_names_on_a_us_market(self):
        # TSMC: SEC's ticker file has no company named "TSMC", but gives TSM (the research's NYSE symbol) to CIK 1046179
        st, c = ID.ticker_file_check("TSMC", self.ident, ID.us_research_symbols("2330 / TSM", "TWSE / NYSE"))
        self.assertEqual((st, [(int(x["cik"]), x["symbol"]) for x in c][:1]), ("candidates", [(1046179, "TSM")]))
        self.assertIn("gives TSM to TAIWAN SEMICONDUCTOR MANUFACTURING CO LTD (CIK 1046179); not verified as this company)",
                      ID.ticker_file_note(st, c, self.ident))
        self.assertEqual(ID.ticker_file_check("TSMC", self.ident), ("absent", []))      # by name alone it would be absent
        # Rolls-Royce's LSE symbol RR is another company's ticker in SEC's file: it is never looked up
        self.assertIn("RR", self.ident._by_t)
        self.assertEqual(ID.us_research_symbols("RR", "LSE"), [])

    def test_a_listing_another_row_carries_a_cik_for(self):
        al = CN.listing_aliases(["TWSE:2330"], self.ident)
        self.assertIn((1046179, "TWSE:2330"), [(int(c), l) for c, l in al])
        self.assertEqual(CN.listing_aliases(["NYSE:TSM", "OTC:FOO"], self.ident), [])     # only home listings are compared
        st, c = ID.ticker_file_check("Taiwan Semiconductor (a row naming no SEC name)", self.ident, (), al)
        self.assertEqual(st, "candidates")
        self.assertIn("another row names TWSE:2330 with TAIWAN SEMICONDUCTOR MANUFACTURING CO LTD (CIK 1046179)", ID.ticker_file_note(st, c, self.ident))

    def test_coverage_file_says_absent_only_of_names_the_ticker_file_lacks(self):
        cov = CN.coverage_map(CN._load_all(), self.ident)
        self.assertGreater(len(cov["absent"]), 100)
        self.assertFalse(set(cov["absent"]) & set(cov["unmatched"]))
        bad = [n for n in cov["absent"] for x in [n.split("(")[0]] + re.findall(r"\(([^()]*)\)", n)
               if ID.ticker_file_key(x) and ID.ticker_file_key(x) in self.ident._by_tf]
        self.assertEqual(bad, [])
        for n in ("Mitsubishi Heavy Industries", "Safran", "Tateho Chemical Industries Co., Ltd.", "Cenergy Holdings"): self.assertIn(n, cov["absent"])
        for n in ("JEOL Ltd.", "IQE plc"):
            self.assertNotIn(n, cov["absent"]); self.assertTrue(cov["unmatched"][n].startswith("SEC registration not checked ("), n)
        # a note that a CIK is "not verified as this company" never names a CIK the issuer's own chain rows carry
        carried = {cik_int(R.maker_identity(m, self.ident).get("cik")) for _, m in chain_rows(".")} - {None}
        named = {n: {int(x) for x in re.findall(r"CIK (\d+)", v)} for n, v in cov["unmatched"].items()}
        self.assertEqual({n: c & carried for n, c in named.items() if c & carried}, {})


@unittest.skipUnless(HAVE_SEC, "no cached copy of SEC's ticker file")
class TestBuyerAndSpacRows(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.ident = ID.Identity(today=TODAY)

    def test_vacuumschmelze_never_carries_the_buyers_identity(self):
        rows = chain_rows(r"^Vacuumschmelze\b")
        self.assertGreaterEqual(len(rows), 4)
        for ch, m in rows:
            i = R.maker_identity(m, self.ident)
            self.assertIsNone(cik_int(i.get("cik")), m["name"])
            self.assertEqual(i.get("listings") or [], [], m["name"])
            t = R.listing_with_coverage(m, i, self.ident)
            self.assertNotRegex(re.sub(r"\(being acquired by Energy Fuels, NYSE American:UUUU\)", "", t), r"UUUU|Energy Fuels", t)
        buy = [m for _, m in rows if "being acquired by Energy Fuels" in m["name"]]
        self.assertTrue(buy)
        for m in buy:
            self.assertEqual(R.listing(m, R.maker_identity(m, self.ident)), "private (being acquired by Energy Fuels, NYSE American:UUUU)")

    def test_reecycle_never_carries_the_spacs_identity(self):
        rows = chain_rows(r"^REEcycle\b")
        self.assertGreaterEqual(len(rows), 3)
        for ch, m in rows:
            i = R.maker_identity(m, self.ident)
            self.assertIsNone(cik_int(i.get("cik")), m["name"])
            self.assertEqual(i.get("listings") or [], [], m["name"])
            self.assertEqual(i.get("related_listings"), ["Nasdaq:HCAC (SPAC; type unknown)"], m["name"])
            self.assertTrue(R.listing(m, i).startswith("private ("), R.listing(m, i))
        self.assertTrue(R.spac_of_another(dict(name="REEcycle Holdings, Inc. (via Hall Chadwick Acquisition Corp)"), str(HCAC_SPAC), self.ident))
        self.assertFalse(R.spac_of_another(dict(name="Hall Chadwick Acquisition Corp"), str(HCAC_SPAC), self.ident))
        self.assertFalse(R.spac_of_another(dict(name="Energy Fuels Inc."), str(VAC_BUYER), self.ident))   # not a blank-check company

    def test_parts_rows(self):
        d = P.refresh_identity(P.load_dataset("materials", "rare-earth-magnets", restore=False), ident=self.ident,
                               chain=R.load("materials", "rare-earth-magnets"), triage=P.load_triage("materials", "rare-earth-magnets"))
        rows = [(p["node_id"], r) for p in d["parts"] for k in ("suppliers", "rejected") for r in p.get(k) or []]
        vac = [r for _, r in rows if re.match(r"Vacuumschmelze\b", r.get("name") or "")]
        ree = [r for _, r in rows if re.match(r"REEcycle\b", r.get("name") or "")]
        self.assertTrue(vac and ree)
        for r in vac + ree:
            self.assertNotIn(cik_int(r.get("cik")), (VAC_BUYER, HCAC_SPAC), r["name"])
            self.assertEqual((r.get("tickers") or [], r.get("listings") or []), ([], []), r["name"])
            t = P.tk(r)
            self.assertTrue(t == "no ticker" or t.startswith("private ("), t)
            self.assertNotRegex(t, r"\bHCAC\b(?! \(SPAC; type unknown\))", t)     # the SPAC's ticker only with its type
        self.assertIn("private (being acquired by Energy Fuels, NYSE American:UUUU)", [P.tk(r) for r in vac])
        self.assertTrue(all(r.get("related_listings") for r in ree))
        for c in d.get("companies") or []:
            if re.match(r"(Vacuumschmelze|REEcycle)\b", c.get("name") or ""):
                self.assertNotIn(cik_int(c.get("cik")), (VAC_BUYER, HCAC_SPAC), c["name"]); self.assertEqual(c.get("tickers") or [], [], c["name"])
        # research rows take the CIK the issuer's chain rows carry (Ucore by its OTCQX symbol; MinebeaMitsumi, Fanuc)
        for pat, cik in ((r"Ucore Rare Metals \(RapidSX\)$", 1495651), (r"MinebeaMitsumi$", 1034983), (r"Fanuc$", 1446596)):
            hit = [r for _, r in rows if r.get("source") == "research" and re.match(pat, r.get("name") or "")]
            self.assertTrue(hit, pat)
            for r in hit: self.assertEqual(cik_int(r.get("cik")), cik, r["name"])
        self.assertNoChainCikNotVerified(d)

    def test_parts_rows_take_the_chain_cik(self):
        for s, ch, pat, cik in (("datacenter", "optical", r"TSMC\b", 1046179), ("datacenter", "cooling", r"Hitachi$|Hitachi \(Johnson", 47710)):
            d = P.refresh_identity(P.load_dataset(s, ch, restore=False), ident=self.ident, chain=R.load(s, ch), triage=P.load_triage(s, ch))
            hit = [r for p in d["parts"] for k in ("suppliers", "rejected") for r in p.get(k) or []
                   if r.get("source") == "research" and re.match(pat, r.get("name") or "")]
            self.assertTrue(hit, (ch, pat))
            for r in hit:
                self.assertEqual(cik_int(r.get("cik")), cik, (ch, r["name"]))
                self.assertIsNone(P.coverage_of(d, r), (ch, r["name"]))
            self.assertNoChainCikNotVerified(d)

    def test_parts_rows_read_as_their_chain_rows(self):
        # a public company whose research gives no usable symbol (Saginomiya's "(listed; code not verified, ...)" was split
        # into three "tickers"), and a subsidiary whose parent's one symbol cannot be paired with its venues (Elval Halcor)
        d = P.refresh_identity(P.load_dataset("datacenter", "cooling", restore=False), ident=self.ident,
                               chain=R.load("datacenter", "cooling"), triage=P.load_triage("datacenter", "cooling"))
        rows = [r for p in d["parts"] for k in ("suppliers", "rejected") for r in p.get(k) or []]
        sag = [r for r in rows if r.get("name") == "Saginomiya Seisakusho"]
        self.assertTrue(sag)
        for r in sag:
            self.assertEqual(r.get("tickers"), [])
            self.assertEqual(P.tk(r), "listing not verified (research names TSE)")
            self.assertRegex(P.coverage_of(d, r) or "", "^" + ABSENT + "$")
        md = P.report(d)
        self.assertIn("- Saginomiya Seisakusho (listing not verified (research names TSE); not in SEC's ticker file (", md)
        elv = [r for r in rows if r.get("name") == "Elval Halcor (Cenergy Holdings)"]
        self.assertGreaterEqual(len(elv), 2)
        for r in elv:
            self.assertEqual((r.get("tickers"), P.tk(r)), ([], "parent CENER (listings unpaired: Euronext Brussels / Athens)"))
            self.assertIsNone(P.coverage_of(d, r))
        for c in d.get("companies") or []:
            if c.get("name") == "Saginomiya Seisakusho": self.assertEqual((c.get("tickers"), P.tk(c)), ([], "listing not verified (research names TSE)"))

    def assertNoChainCikNotVerified(self, d):
        """No parts registry note says a CIK the chain rows carry is "not verified as this company"."""
        carried = {cik_int(R.maker_identity(m, self.ident).get("cik")) for _, m in chain_rows(".")} - {None}
        un = (d.get("sec_coverage") or {}).get("unmatched") or {}
        self.assertEqual({n: v for n, v in un.items() if {int(x) for x in re.findall(r"CIK (\d+)", v)} & carried}, {})


@unittest.skipUnless(HAVE_SEC, "no cached copy of SEC's ticker file")
class TestListingText(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.ident = ID.Identity(today=TODAY)

    def text(self, m): return R.listing_with_coverage(m, R.maker_identity(m, self.ident), self.ident)

    def test_chain_report_rows_show_the_home_listing_with_the_coverage_reason(self):
        for pat, want in ((r"^Mitsubishi Heavy Industries( \(|$)", r"TSE:7011"), (r"^Safran( \(|$)", r"(Euronext Paris|EPA):SAF")):
            rows = [m for _, m in chain_rows(pat) if not cik_int(m.get("cik")) and m.get("status") != "subsidiary" and not CN.composite(m["name"])]
            self.assertTrue(rows, pat)
            for m in rows: self.assertRegex(self.text(m), f"^{want} \\({ABSENT}\\)$", m["name"])
        md = R._report_text("datacenter", "gas-turbines", R.load("datacenter", "gas-turbines"))
        mhi = [l for l in md.splitlines() if l.startswith("|") and "| Mitsubishi Heavy Industries |" in l]
        self.assertTrue(mhi)
        for l in mhi: self.assertRegex(l, r"\| TSE:7011 \(" + ABSENT + r"\) \|")

    def test_former_placeholder_rows_name_the_research_venue_with_the_reason(self):
        rows = chain_rows(r"^(Tateho Chemical Industries Co\.|Konoshima Chemical|Saginomiya Seisakusho|Chang Chun Group|Cobetter Filtration)")
        self.assertGreaterEqual(len(rows), 6)
        for ch, m in rows:
            self.assertRegex(self.text(m), r"^listing not verified( \(research names [^)]+\))?; " + ABSENT + "$", m["name"])
        self.assertRegex(self.text(next(m for _, m in rows if m["name"].startswith("Saginomiya"))), r"^listing not verified \(research names TSE\); ")

    def test_no_single_company_reads_a_bare_public(self):
        bare = [(ch, m["name"]) for ch, m in chain_rows(".") if self.text(m).strip().lower() in ("public", "listed") and not R.group_name(m["name"])]
        self.assertEqual(bare, [])

    def test_cenergy_stays_unpaired_with_its_reason(self):
        cen = [m for _, m in chain_rows(r"^Cenergy Holdings$")]
        self.assertTrue(cen)
        for m in cen: self.assertRegex(self.text(m), r"^CENER \(listings unpaired: Euronext Brussels / Athens\); " + ABSENT + "$")
        sub = [m for _, m in chain_rows(r"^Elval Halcor \(Cenergy Holdings\)$")]
        self.assertTrue(sub)
        for m in sub: self.assertEqual(self.text(m), "parent CENER (listings unpaired: Euronext Brussels / Athens)")

    def test_ex_filers_keep_their_home_listing_and_sec_reason(self):
        for pat, want in ((r"^Hitachi \(Johnson Controls", r"^TSE:6501 \(no current SEC reports \(SEC reporting terminated 2012-04-27, 15F-12B "),
                          (r"^Ucore Rare Metals \(RapidSX\)$", r"^TSXV:UCU \(not registered for SEC periodic reports \(")):
            rows = chain_rows(pat)
            self.assertTrue(rows, pat)
            for _, m in rows: self.assertRegex(self.text(m), want)


if __name__ == "__main__":
    unittest.main()
