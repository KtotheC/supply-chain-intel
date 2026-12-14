"""Round-5 identity and display fixes (R5-I): one issuer's rows with and without its CIK (same_issuer, the identity records
of research/chains/raw/*-splits.json), the coverage reason of a listed maker SEC's ticker file does not hold (Safran,
Mitsubishi Heavy Industries), a SPAC's ticker shown on a private maker's row with its type (REEcycle, HCAC), a suffixed
home symbol paired with its venue (TSMC 2330.TW), the negative cache of an XBRL companyfacts 404 (Soitec), the share
sentence that names its cover pages (POWL), typed SEC lines in the not-scored list, typed buyer and former tickers in the
parts reports, and the slimmed parts files. Real SEC values from the local cache (engine/ingestion/sec/http.py,
.cache/docs): the checks that need it are skipped when this machine has no cached copy of SEC's ticker file.
Run: SEC_CACHE_ONLY=1 python -m pytest -q tests/test_identity_r5i.py"""
import copy, datetime, glob, hashlib, json, os, re, tempfile, time, unittest
from unittest import mock
from engine import config
from engine.ingestion.sec import identity as ID, http as H
from engine.discovery import connections as CN, parts as P
from engine.valuation import backlog as B

TODAY = datetime.date(2026, 12, 12)
ROOT = config.ROOT

def cached(url): return os.path.exists(os.path.join(H.CACHE, hashlib.sha1(url.encode()).hexdigest() + ".gz"))
HAVE_SEC = cached(ID.TICKERS_URL)

def splits_records():
    """(chain, node_id, record) of every identity record (cik, cik_basis) in the tracked splits files."""
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, "research", "chains", "raw", "*-splits.json"))):
        ch = os.path.basename(f)[:-len("-splits.json")]
        with open(f, encoding="utf-8") as fh: d = json.load(fh)
        for nid, n in (d.get("nodes") or {}).items():
            for r in n.get("makers") or []: out.append((ch, nid, r))
    return out


class TestNames(unittest.TestCase):
    def test_composite_rows(self):
        for n in ("UMC / Wavetek", "Shin-Etsu Chemical (Shin-Etsu Quartz); Proterial (Hitachi Metals)", "Unverified leads: A, B",
                  "Safran / Rolls-Royce / IHI / Kawasaki / MTU captive foundries", "REEcycle / Hall Chadwick Acquisition Corp"):
            self.assertTrue(CN.composite(n), n)
        for n in ("SPTS Technologies (KLA)", "Shin-Etsu Chemical (Shin-Etsu MicroSi / boron nitride products)",
                  "Daikin Industries (Daikin Applied, McQuay, Airedale-rival; Smardt)", "Mkango Rare Earths (via Crown PropTech SPAC, pending)"):
            self.assertFalse(CN.composite(n), n)          # a slash or semicolon inside brackets names no second company

    def test_name_parts_ignore_order(self):
        self.assertEqual(CN.name_parts("SPTS Technologies (KLA)"), CN.name_parts("KLA (SPTS Technologies)"))
        self.assertNotEqual(CN.name_parts("KLA"), CN.name_parts("KLA (SPTS Technologies)"))

    def test_home_key(self):
        self.assertEqual(CN.home_key("TSE:4063"), CN.home_key("Tokyo Stock Exchange:4063"))
        self.assertEqual(CN.home_key("LSE:RR."), CN.home_key("LSE:RR"))
        self.assertNotEqual(CN.home_key("TSE:4063"), CN.home_key("TSE:4183"))
        for l in ("NYSE:TSM", "OTC:SHECF", "Nasdaq:KLAC"): self.assertIsNone(CN.home_key(l), l)


class TestDepositaryShares(unittest.TestCase):
    def test_a_title_naming_no_underlying_class_is_no_ads(self):
        from engine.ingestion.sec import cover as CV
        # Duke Energy's, Alta Equipment's and Cadiz's 10-Q covers title their preferred depositary shares "Depositary Shares"
        self.assertEqual(CV.classify("Depositary Shares"), "unknown")
        self.assertEqual(CV.classify("Depositary Receipts"), "unknown")
        self.assertEqual(CV.classify("Depositary Shares, Series A Preferred Stock"), "preferred")
        for t in ("American Depositary Shares", "Depositary Shares, each representing one ordinary share",
                  "American Depositary Shares, each representing one Class B Share", "ADSs"):
            self.assertEqual(CV.classify(t), "ads", t)

    @unittest.skipUnless(HAVE_SEC, "no cached copy of SEC's ticker file")
    def test_duke_energy(self):
        r = ID.compact_record(ID.Identity(today=TODAY).record("1326160"))
        types = {s["ticker"]: s["security_type"] for s in r["securities"] if s.get("ticker")}
        if "DUK-PA" not in types: self.skipTest("no DUK-PA line in the cached ticker file")
        self.assertEqual(types["DUK-PA"], "unknown")
        self.assertEqual(r["equity_ticker"], "DUK")
        self.assertEqual(ID.ticker_labels(r, ["DUK", "DUK-PA"]), ["DUK", "DUK-PA (type unknown)"])


class TestFetchDocMarker(unittest.TestCase):
    """R5 F9: a companyfacts 404 (Soitec, CIK 1445214) is recorded beside the cache and answered from the record while it is
    current (a day, or any age under SEC_CACHE_ONLY=1); a filed document's 404 is recorded for good; other URLs are not."""
    FACTS = "https://data.sec.gov/api/xbrl/companyfacts/CIK0001445214.json"
    FILED = "https://www.sec.gov/Archives/edgar/data/1445214/000000000025000001/R1.htm"
    SUBS = "https://data.sec.gov/submissions/CIK0001445214.json"

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.calls = []
        def fetch(url, *a, **k): self.calls.append(url); return b""
        self.p = [mock.patch.object(H, "CACHE", self.tmp), mock.patch.object(H, "fetch", fetch)]
        for p in self.p: p.start()

    def tearDown(self):
        for p in self.p: p.stop()

    def marker(self, url): return os.path.join(self.tmp, hashlib.sha1(url.encode()).hexdigest() + ".404")

    def test_companyfacts_404_is_recorded_and_current_for_a_day(self):
        with mock.patch.dict(os.environ, {"SEC_CACHE_ONLY": ""}):
            self.assertEqual(ID.fetch_doc(self.FACTS), b"")
            self.assertTrue(os.path.exists(self.marker(self.FACTS)))
            self.assertEqual(ID.fetch_doc(self.FACTS), b"")
            self.assertEqual(len(self.calls), 1)                         # answered from the record
            old = time.time() - 2 * 24 * 3600
            os.utime(self.marker(self.FACTS), (old, old))
            ID.fetch_doc(self.FACTS)
            self.assertEqual(len(self.calls), 2)                         # an old record is asked again (the filer may tag later)
        os.utime(self.marker(self.FACTS), (old, old))
        with mock.patch.dict(os.environ, {"SEC_CACHE_ONLY": "1"}):
            self.assertEqual(ID.fetch_doc(self.FACTS), b"")
            self.assertEqual(len(self.calls), 2)                         # cache-only: the record at any age

    def test_a_cached_copy_newer_than_the_record_wins(self):
        with mock.patch.dict(os.environ, {"SEC_CACHE_ONLY": "1"}):
            ID.fetch_doc(self.FACTS)
            gz = self.marker(self.FACTS)[:-4] + ".gz"
            with open(gz, "wb") as fh: fh.write(b"x")
            later = time.time() + 5
            os.utime(gz, (later, later))
            ID.fetch_doc(self.FACTS)
            self.assertEqual(len(self.calls), 2)

    def test_filed_documents_are_recorded_for_good_and_others_never(self):
        with mock.patch.dict(os.environ, {"SEC_CACHE_ONLY": ""}):
            ID.fetch_doc(self.FILED)
            old = time.time() - 30 * 24 * 3600
            os.utime(self.marker(self.FILED), (old, old))
            ID.fetch_doc(self.FILED)
            self.assertEqual(self.calls, [self.FILED])
            ID.fetch_doc(self.SUBS); ID.fetch_doc(self.SUBS)
            self.assertFalse(os.path.exists(self.marker(self.SUBS)))
            self.assertEqual(self.calls.count(self.SUBS), 2)


class TestShareText(unittest.TestCase):
    REC = dict(shares_yoy=0.0123, shares_basis="cover", split=None, shares_from=11_000_000, shares_from_date="2025-11-03",
               shares_from_accn="0000000000-25-000001", shares_to=11_135_300, shares_to_date="2026-11-02", shares_to_accn="0000000000-26-000002")

    def test_cover_counts_name_their_cover_pages(self):
        t = B.share_text(self.REC)
        self.assertIn("calculated from SEC cover pages: 11,000,000 (2025-11-03, 0000000000-25-000001) to 11,135,300 (2026-11-02, 0000000000-26-000002)", t)
        self.assertIn("each count and day is the cover page of the SEC filing cited", t)

    def test_balance_sheet_counts_do_not(self):
        with mock.patch.object(B, "count_kind", return_value="balance-sheet counts"):
            self.assertNotIn("cover page", B.share_text(self.REC))

    def test_no_figure(self):
        self.assertTrue(B.share_text(dict(shares_yoy=None, shares_basis="TAG_MISSING: x")).startswith("No share-change figure"))


class TestNotScoredTypes(unittest.TestCase):
    def test_score_types_each_other_sec_line(self):
        # score.main's not-scored rows: every other SEC line carries its type (R5 F23); the text is built from TYPE_WORDS
        src = open(os.path.join(ROOT, "engine", "scoring", "score.py"), encoding="utf-8").read()
        self.assertIn('other = [f\'{x["ticker"]} ({ID.TYPE_WORDS.get(x.get("security_type") or "unknown") or "type unknown"})\' for x in olines]', src)
        for t in ("debt", "preferred", "warrant", "unknown"): self.assertTrue(ID.TYPE_WORDS.get(t), t)

    def test_tracked_not_scored_list(self):
        p = os.path.join(ROOT, "sectors", "datacenter", "site", "scores.json")
        if not os.path.exists(p): self.skipTest("no scores.json")
        with open(p, encoding="utf-8") as fh: d = json.load(fh)
        rows = [r for r in d.get("not_scored") or [] if r.get("other_sec_lines")]
        if not rows or not all("(" in x for r in rows for x in r["other_sec_lines"]): self.skipTest("scores.json not rebuilt with typed lines yet")
        for r in rows:
            for x in r["other_sec_lines"]: self.assertRegex(x, r"^\S+ \([^)]+\)$")


class TestPartsTypes(unittest.TestCase):
    def test_former_tickers_carry_their_type(self):
        x = dict(cik="1", tickers=["ABC"], equity_ticker="ABC", former_tickers=["ABCW", "OLD"],
                 securities=[dict(ticker="ABC", security_type="common", listing="exchange_listed"),
                             dict(ticker="ABCW", security_type="warrant", listing="delisted")])
        t = P.tk(x)
        self.assertIn("formerly ABCW (warrant; delisted), OLD (type unknown)", t)
        self.assertNotRegex(t, r"formerly ABCW(,|;|$)")

    def test_slim_keeps_what_pages_read(self):
        st = dict(status="exchange_listed", exchange="NYSE", form="10-Q", accession="a", date="2026-11-02", knowable_at="2026-11-02",
                  url="https://www.sec.gov/Archives/a", listing_url="https://www.sec.gov/x", latest_periodic=dict(form="10-Q", knowable_at="2026-11-02"))
        self.assertEqual(P._slim(st, "listing_status")["url"], st["url"])            # the filing a status cites stays linkable
        sec = [dict(ticker="ABC", security_type="common", title="Common Stock", listing="exchange_listed")]
        d = dict(parts=[dict(node_id="n", suppliers=[dict(cik="1", name="A", listing_status=st, securities=sec)],
                             buyers=[dict(cik="2", name="B", listing_status=st, securities=sec)])],
                 companies=[dict(cik="1", name="A", listing_status=st, securities=sec)])
        c = P.compact_identity(d)
        e = P.expand_identity(c)
        s0 = e["parts"][0]["suppliers"][0]
        self.assertNotIn("knowable_at", s0["listing_status"]); self.assertNotIn("listing_url", s0["listing_status"])
        self.assertNotIn("knowable_at", s0["listing_status"]["latest_periodic"])
        self.assertEqual(s0["securities"], [dict(ticker="ABC", security_type="common", listing="exchange_listed")])
        self.assertEqual(e["parts"][0]["buyers"][0]["securities"], s0["securities"])     # a buyer's lines round-trip
        self.assertEqual({k: v for k, v in st.items() if k not in P.SLIM_STATUS + ("latest_periodic",)},
                         {k: v for k, v in s0["listing_status"].items() if k != "latest_periodic"})
        self.assertEqual(d["parts"][0]["suppliers"][0]["listing_status"], st)            # the input is not changed


@unittest.skipUnless(HAVE_SEC, "no cached copy of SEC's ticker file")
class TestRealIdentity(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.ident = ID.Identity(today=TODAY)

    def test_ticker_file_check(self):
        for n in ("Safran", "Safran (Safran Aircraft Engines)", "Mitsubishi Heavy Industries", "Mitsubishi Heavy Industries (Mitsubishi Power)"):
            self.assertEqual(ID.ticker_file_check(n, self.ident), ("absent", []), n)
        st, c = ID.ticker_file_check("Hitachi", self.ident)
        self.assertEqual(st, "candidates"); self.assertIn("47710", [x["cik"].lstrip("0") for x in c])
        note = ID.ticker_file_note("absent", (), self.ident)
        self.assertRegex(note, r"^not in SEC's ticker file \(no company of this name in SEC company_tickers_exchange\.json, read \d{4}-\d\d-\d\d\)$")
        self.assertRegex(ID.ticker_file_note(st, c, self.ident), r"^SEC registration not checked \(SEC company_tickers_exchange\.json, read [\d-]+, lists HITACHI LTD \(CIK 47710\); not verified as this company\)$")

    def test_listed_makers_without_an_sec_company_read_with_the_coverage_reason(self):
        for m in (dict(name="Safran", status="public", ticker="SAF", exchange="Euronext Paris", cik=None, node_id="mod-hpt"),
                  dict(name="Mitsubishi Heavy Industries", status="public", ticker="7011", exchange="TSE", cik=None, node_id="mod-hpt")):
            t = CN._listing(m, self.ident)
            self.assertRegex(t, r"^(Euronext Paris:SAF|TSE:7011) \(not in SEC's ticker file \(no company of this name in SEC company_tickers_exchange\.json, read [\d-]+\)\)$")
        # a subsidiary, a composite row and a row with a CIK take no such reason
        from engine.discovery import recursive as R
        for m in (dict(name="Safran Electronics & Defense", status="subsidiary", cik=None, node_id="x"),
                  dict(name="Safran / Rolls-Royce / IHI / Kawasaki / MTU captive foundries", status="unknown", cik=None, node_id="x"),
                  dict(name="TSMC", status="public", ticker="2330 / TSM", exchange="TWSE / NYSE", cik="0001046179", node_id="x")):
            self.assertIsNone(CN.row_coverage(m, R.maker_identity(m, self.ident), self.ident), m["name"])

    def test_an_unpaired_listing_outside_the_us_reads_with_the_coverage_reason(self):
        # the research's symbol cannot be paired with each of its venues (Azad on NSE and BSE, Kenmare on the LSE and Euronext
        # Dublin, Cenergy on Euronext Brussels and Athens): the label stays, the SEC ticker file's reason follows it
        reason = r"; not in SEC's ticker file \(no company of this name in SEC company_tickers_exchange\.json, read [\d-]+\)$"
        for m, lab in ((dict(name="Azad Engineering", status="public", ticker="AZAD", exchange="NSE/BSE", cik=None, node_id="x"), "AZAD (listings unpaired: NSE / BSE)"),
                       (dict(name="Kenmare Resources plc", status="public", ticker="KMR", exchange="LSE / EURONEXT DUBLIN", cik=None, node_id="x"),
                        "KMR (listings unpaired: LSE / EURONEXT DUBLIN)"),
                       (dict(name="Cenergy Holdings", status="public", ticker="CENER", exchange="Euronext Brussels / Athens", cik=None, node_id="x"),
                        "CENER (listings unpaired: Euronext Brussels / Athens)")):
            self.assertEqual(CN.unpaired_label(m), lab)
            self.assertRegex(CN._listing(m, self.ident), "^" + re.escape(lab) + reason)
        # US venues only, a subsidiary, a placeholder venue, or a symbol marked as another company's: no reason
        from engine.discovery import recursive as R
        for m in (dict(name="Foo Widgets", status="public", ticker="FOO", exchange="NYSE / Nasdaq", cik=None, node_id="x"),
                  dict(name="Foo Widgets", status="subsidiary", ticker="FOO", exchange="LSE / AIM", cik=None, node_id="x"),
                  dict(name="Foo Widgets", status="public", ticker="FOO", exchange="unknown / n/a", cik=None, node_id="x"),
                  dict(name="Foo Widgets", status="public", ticker="MKAR (proposed)", exchange="AIM / TSX-V", cik=None, node_id="x")):
            self.assertIsNone(CN.row_coverage(m, R.maker_identity(m, self.ident), self.ident), m)
        # a parts research row shows the unpaired label in place of "no ticker", and the reason only beside a listing
        d = dict(parts=[dict(node_id="n", name="Part", suppliers=[
            dict(cik=None, name="Kenmare Resources plc", source="research", tickers=["KMR"], exchange="LSE / EURONEXT DUBLIN", listings=[], hits=0),
            dict(cik=None, name="Azad Engineering", source="research", tickers=["AZAD"], exchange="NSE", listings=["NSE:AZAD"], hits=0),
            dict(cik=None, name="Azad Engineering", source="research", tickers=[], exchange=None, listings=[], hits=0)], buyers=[])], companies=[])
        P.add_row_identity(d, self.ident)
        kmr, azad, bare = d["parts"][0]["suppliers"]
        self.assertEqual(d["sec_coverage"]["absent"], ["Azad Engineering", "Kenmare Resources plc"])
        self.assertEqual(P.tk(kmr), "KMR (listings unpaired: LSE / EURONEXT DUBLIN)")
        self.assertEqual(P.coverage_of(d, kmr), d["sec_coverage"]["absent_note"])
        self.assertEqual(P.coverage_of(d, azad), d["sec_coverage"]["absent_note"])
        self.assertIsNone(P.coverage_of(d, bare))              # the same name with no listing shown takes no reason
        self.assertEqual(P.tk(bare), "no ticker")
        md = P.report(dict(d, title="T", generated="2026-12-12", window=["2025-01-01", "2026-12-12"],
                           stats=dict(parts=1, parts_with_edgar_suppliers=0, companies=0, with_tickers=0)))
        self.assertIn("- Kenmare Resources plc (KMR (listings unpaired: LSE / EURONEXT DUBLIN); not in SEC's ticker file (", md)
        self.assertIn("- Azad Engineering (no ticker) [research]", md)

    def test_a_suffixed_home_symbol_pairs_with_its_venue(self):
        from engine.discovery import recursive as R
        for cik in (None, "0001046179"):
            i = R.maker_identity(dict(name="TSMC", status="public", ticker="2330.TW", exchange="TWSE / NYSE", cik=cik, node_id="siph-pics"), self.ident)
            self.assertEqual(i["listings"][0], "TWSE:2330", cik)
            self.assertFalse(any(x.startswith("NYSE:2330") for x in i["listings"]), i["listings"])

    def test_a_spacs_ticker_on_a_private_makers_row_carries_its_type(self):
        # R5 F5: REEcycle rows without a CIK show Hall Chadwick Acquisition Corp's HCAC as a related listing, typed
        from engine.discovery import recursive as R
        for name, want in (("REEcycle (merging with Hall Chadwick Acquisition Corp)", "private (merging with Hall Chadwick Acquisition Corp, Nasdaq:HCAC (SPAC; type unknown))"),
                           ("REEcycle / Hall Chadwick Acquisition Corp", "private (listing of a related company: Nasdaq:HCAC (SPAC; type unknown))")):
            m = dict(name=name, status="private", ticker="HCAC", exchange="Nasdaq", cik=None, node_id="x")
            i = R.maker_identity(m, self.ident)
            self.assertEqual(i.get("related_listings"), ["Nasdaq:HCAC (SPAC; type unknown)"])
            self.assertFalse(i.get("cik")); self.assertEqual(i.get("listings") or [], [])
            self.assertEqual(CN._listing(m, self.ident), want)

    def test_same_issuer_gives_the_splits_records(self):
        # every identity record of the splits files is same_issuer's output for the chains as they stand without it, and
        # same_issuer gives no other row: rows whose CIK came from a record are read back without it
        from engine.discovery import recursive as R
        recs = {(ch, nid, r["name"]): r for ch, nid, r in splits_records() if r.get("cik_basis")}
        self.assertGreater(len(recs), 40)
        chains = CN._load_all()
        for c in chains:
            for m in c.get("makers") or []:
                r = recs.get((c["chain"], m.get("node_id"), m.get("name")))
                if r and str(m.get("cik") or "").lstrip("0") == r["cik"].lstrip("0") and m.get("cik_basis"):
                    m.pop("cik"); m.pop("cik_basis")
        got = {(x["chain"], x["node_id"], x["name"]): x for x in CN.same_issuer(chains, self.ident)}
        # a row of the same node as its issuer's row is merged into it by a merge record (split_from) instead
        merged = {(ch, nid, r["split_from"]) for ch, nid, r in splits_records() if r.get("split_from") and not r.get("cik_basis")}
        self.assertEqual(sorted(k for k in got if k not in merged), sorted(recs))
        for k, r in recs.items():
            self.assertEqual(got[k]["cik"].lstrip("0"), r["cik"].lstrip("0"), k)
            self.assertEqual(got[k]["basis"], r["cik_basis"], k)

    def test_same_issuer_rules(self):
        recs = [(ch, nid, r) for ch, nid, r in splits_records() if r.get("cik_basis")]
        mk = [r for ch, nid, r in recs if r["name"].startswith("Mkango")]
        self.assertEqual(len(mk), 3); self.assertTrue(all(r["cik"].lstrip("0") == "2052373" for r in mk))
        self.assertFalse([r for ch, nid, r in recs if CN.composite(r["name"])])
        from engine.discovery import recursive as R
        self.assertFalse([r for ch, nid, r in recs if R.BLANK_CHECK.search((self.ident.record(r["cik"]) or {}).get("name") or "")])
        se = {r["cik"].lstrip("0") for ch, nid, r in recs if r["name"].startswith("Shin-Etsu Chemical")}
        self.assertEqual(se, {"1442651"})

    def test_buyer_only_ciks_carry_their_sec_lines(self):
        # R5 F4: a buyer row whose CIK is no dataset company takes the CIK's SEC lines, so the report types its tickers
        sec = P.identity_of("0001345126", self.ident, securities=True)["securities"]
        if not any(x.get("security_type") == "preferred" for x in sec or []): self.skipTest("no preferred line cached for CIK 1345126")
        tick = [x["ticker"] for x in sec if x.get("listing") in ("exchange_listed", "otc")]
        b = dict(cik="0001345126", name="Buyer", tickers=tick, **P.identity_of("0001345126", self.ident))
        d = dict(parts=[dict(node_id="n", name="Part", suppliers=[], buyers=[b])], companies=[])
        P.add_row_identity(d, self.ident)
        row = d["parts"][0]["buyers"][0]
        self.assertEqual(row["securities"], sec)
        t = P.tk(row)
        for x in sec:
            if x["ticker"] in tick and x.get("security_type") == "preferred": self.assertIn(f"{x['ticker']} (preferred", t)
        self.assertIsNone(d["sec_coverage"])

    def test_research_rows_take_the_coverage_reason(self):
        d = dict(parts=[dict(node_id="n", name="Part", suppliers=[
            dict(cik=None, name="Safran", source="research", listings=["Euronext Paris:SAF"], tickers=[], hits=0),
            dict(cik=None, name="UMC / Wavetek", source="research", listings=["TWSE:2303"], tickers=[], hits=0),
            dict(cik=None, name="Safran Ceramics", source="research", listings=[], parent_listing="Euronext Paris:SAF", tickers=[], hits=0)])],
            companies=[])
        P.add_row_identity(d, self.ident)
        cov = d["sec_coverage"]
        self.assertEqual(cov["absent"], ["Safran"]); self.assertEqual(cov["unmatched"], {})
        self.assertEqual(P.coverage_of(d, d["parts"][0]["suppliers"][0]), cov["absent_note"])
        self.assertIsNone(P.coverage_of(d, d["parts"][0]["suppliers"][1]))


class TestTrackedFiles(unittest.TestCase):
    def test_splits_twins_are_equal(self):
        # the tracked split file is the public copy of its twin (licensing.public_copy with the text freeze): the same
        # records, whose new free text (a note) is withheld whole
        from engine.ingestion.market_data import licensing as L
        for f in sorted(glob.glob(os.path.join(ROOT, "research", "chains", "raw", "*-splits.json"))):
            tw = os.path.join(ROOT, "private", os.path.relpath(f, ROOT))
            if not os.path.exists(tw): continue
            with open(f, encoding="utf-8") as a, open(tw, encoding="utf-8") as b:
                self.assertEqual(json.load(a), L.public_copy(json.load(b), path=f), os.path.basename(f))

    def test_split_rows_name_their_listing(self):
        # R5 F22: a split row of a listed company carries its listing (Syensqo, Rolls-Royce, ElvalHalcor)
        want = {"Syensqo": ("SYENS", "Euronext Brussels"), "Rolls-Royce": ("RR.", "LSE"), "ElvalHalcor (Halcor copper tube)": ("ELHA", "Athens")}
        seen = set()
        for ch, nid, r in splits_records():
            if r.get("name") in want and r.get("split_from"):
                self.assertEqual((r.get("ticker"), r.get("exchange")), want[r["name"]], (ch, nid)); seen.add(r["name"])
        self.assertEqual(seen, set(want))

    def test_merge_records(self):
        # R5 F24: 'SPTS Technologies (KLA)' merges into the KLA row of its node; 'Soitec S.A.' into 'Soitec'
        recs = {(nid, r.get("split_from")): r for ch, nid, r in splits_records() if r.get("split_from")}
        self.assertEqual(recs[("inp-etch-tools", "SPTS Technologies (KLA)")]["name"], "KLA (SPTS Technologies)")
        self.assertEqual(recs[("photonics-soi-wafers", "Soitec S.A.")]["name"], "Soitec")


if __name__ == "__main__":
    unittest.main()
