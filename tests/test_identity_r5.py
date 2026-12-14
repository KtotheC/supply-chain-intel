"""Round-5 identity fixes (D1 round-5 review): the exchange SEC shows for a NYSE-group class, research listings kept next
to SEC's class without inventing symbols, a subsidiary row that is its own issuer, a private maker that carries its
buyer's symbol, the single-class type rule and a cover class flagged with no trading symbol, the backlog name of an
issuer only subsidiary rows name. Real SEC values from the local cache (engine/ingestion/sec/http.py, .cache/docs): the
checks that need it are skipped when this machine has no cached copy of SEC's ticker file.
Run: SEC_CACHE_ONLY=1 python -m pytest -q tests/test_identity_r5.py"""
import datetime, hashlib, os, unittest
from engine.ingestion.sec import identity as ID, http as H
from engine.valuation import backlog as B

TODAY = datetime.date(2026, 12, 12)

def cached(url): return os.path.exists(os.path.join(H.CACHE, hashlib.sha1(url.encode()).hexdigest() + ".gz"))
HAVE_SEC = cached(ID.TICKERS_URL) if hasattr(ID, "TICKERS_URL") else False

CONFIRMED = dict(verdict="keep", product_check="confirmed",
                 product_evidence=dict(source_type="sec_filing", **{"class": "verified"}, url="https://www.sec.gov/x", says="makes it"))

def entry(): return dict(listings=[], parent_listing=None, ticker_conflicts=[])

def merged(m, cik, ident):
    e = entry(); B.merge_identity(e, m, ID._cik(cik), ident); return e


class TestCoverExchange(unittest.TestCase):
    def test_codes(self):
        self.assertEqual(ID.cover_exchange("NYSE", "NYSEAMER"), "NYSE American")
        self.assertEqual(ID.cover_exchange("NYSE", "NYSEARCA"), "NYSE Arca")
        self.assertEqual(ID.cover_exchange("NYSE", "NYSE"), "NYSE")
        self.assertEqual(ID.cover_exchange("NYSE", None), "NYSE")                 # a cover naming no exchange: the ticker file's
        self.assertEqual(ID.cover_exchange("Nasdaq", "NYSEAMER"), "Nasdaq")       # another exchange group: the ticker file's


class TestHomeListings(unittest.TestCase):
    def test_one_venue_written_two_ways_is_one_listing(self):
        # Mitsui Chemicals rows write its Tokyo listing as "TSE:4183" and as "Tokyo Stock Exchange:4183"
        self.assertEqual(ID.home_listings(["TSE:4183", "Tokyo Stock Exchange:4183", "NYSE:X", "OTC:MITUY"]), ["TSE:4183"])
        self.assertEqual(ID.home_listings(["SSE:600688", "HKEX:0338"]), ["SSE:600688", "HKEX:0338"])
        # two Euronext markets are two venues: both kept
        self.assertEqual(ID.home_listings(["Euronext Paris:SOI", "Euronext Amsterdam:SOI"]), ["Euronext Paris:SOI", "Euronext Amsterdam:SOI"])


@unittest.skipUnless(HAVE_SEC, "no cached copy of SEC's ticker file")
class TestRealIdentity(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.ident = ID.Identity(today=TODAY)

    def test_nyse_american_from_the_cover_page(self):
        # SEC's ticker file says NYSE for both; their cover pages say NYSEAMER (round-5 finding F-E)
        for sym in ("UUUU", "SIF"):
            o = self.ident.owner(sym)
            self.assertIsNotNone(o, sym)
            self.assertEqual(o["exchange"], "NYSE", sym)                          # the ticker file as it is
            idn = self.ident.identity(o["cik"])
            self.assertEqual(dict(zip(idn["tickers"], idn["exchanges"]))[sym], "NYSE American", sym)
            rec = self.ident.record(o["cik"])
            sec = next(s for s in rec["securities"] if s["ticker"] == sym)
            self.assertEqual(sec["exchange"], "NYSE American")
            self.assertIn("market named on the cover page of", sec["listing_source"])
            self.assertEqual(rec["listing_status"]["exchange"], "NYSE American")

    def test_one_symbol_on_several_venues_invents_no_home_symbol(self):
        # Energy Fuels is EFR on the TSX: "UUUU" on "NYSE American / TSX" is NYSE American:UUUU and the TSX with no symbol
        e = merged(dict(name="Energy Fuels Inc.", ticker="UUUU", exchange="NYSE American / TSX", status="public"), 1385849, self.ident)
        self.assertEqual(e["listings"], ["NYSE American:UUUU"])
        self.assertEqual(e["other_venues"], ["TSX"])
        e = merged(dict(name="ASML Holding NV", ticker="ASML", exchange="Euronext Amsterdam / Nasdaq", status="public"), 937966, self.ident)
        self.assertEqual(e["listings"], ["Nasdaq:ASML"])
        self.assertEqual(e["other_venues"], ["Euronext Amsterdam"])
        # a pair the research gives by position stays: POSCO's KRX code
        e = merged(dict(name="POSCO Holdings", ticker="PKX / 005490", exchange="NYSE ADR / KRX", status="public"), 889132, self.ident)
        self.assertEqual(e["listings"], ["NYSE:PKX", "KRX:005490"])
        self.assertNotIn("other_venues", e)

    def test_one_family_of_venues_shares_one_symbol(self):
        e = merged(dict(name="Infineon Technologies", ticker="IFX", exchange="XETRA/Frankfurt", status="public"), 1107457, self.ident)
        self.assertEqual(e["listings"], ["XETRA:IFX"])
        self.assertEqual(e["ticker_conflicts"], [])

    def test_bracketed_other_listings_are_kept(self):
        self.assertEqual(ID.research_listings("601600", "SSE (and HKEX:2600)"), [("SSE", "601600"), ("HKEX", "2600")])
        self.assertEqual(ID.research_listings("600875", "SHA (also HKG:1072)"), [("SHA", "600875"), ("HKG", "1072")])
        self.assertEqual(ID.research_listings("2303", "TWSE (also NYSE:UMC ADR)"), [("TWSE", "2303"), ("NYSE", "UMC")])
        self.assertEqual(ID.research_listings("7751", "TSE (also NYSE ADR: CAJ)"), [("TSE", "7751"), ("NYSE", "CAJ")])
        e = merged(dict(name="Guardian Metal Resources plc", ticker="GMTL", exchange="NYSE American (also LSE: GMET)", status="public"),
                   2039972, self.ident)
        self.assertEqual(e["listings"], ["NYSE American:GMTL", "LSE:GMET"])

    def test_a_phrase_is_no_symbol(self):
        self.assertEqual(ID.research_listings("H-share listed HKEX 2026-09-29", "HKEX"), [])
        # Chang Chun Group (ai-chips): the verifier found the 1301/1304 tickers wrong (1301 is Formosa Plastics); the phrase
        # covers the symbols glued to it, so neither is the maker's listing
        self.assertEqual(ID.research_listings("1301/1304 family (Chang Chun Petrochemical 1301 is Formosa-linked)", "TWSE"), [])
        # a phrase set off by ";" leaves the symbol before it standing
        self.assertEqual(ID.research_listings("300757.SZ (A); H-share listed HKEX 2026-09-29", "SZSE"), [("SZSE", "300757.SZ")])
        self.assertEqual(ID.research_listings("HEXA B", "Nasdaq Stockholm"), [("Nasdaq Stockholm", "HEXA B")])
        # a listing field is read only for a symbol
        self.assertEqual(ID.research_listings(None, "TWSE", "Unresolved: the 1301/1304 tickers are wrong"), [])
        self.assertEqual(ID.research_listings(None, None, "TSE:6971 (unverified)"), [("TSE", "6971")])

    def test_a_subsidiary_row_that_is_its_own_issuer(self):
        # "Sinopec Shanghai Petrochemical" is SEC's SINOPEC SHANGHAI PETROCHEMICAL CO LTD (CIK 908732): its SSE and HKEX
        # listings are its own, not a parent's (round-5 finding F-A)
        m = dict(name="Sinopec Shanghai Petrochemical", ticker="600688 / 0338", exchange="SSE / HKEX", status="subsidiary")
        e = merged(m, 908732, self.ident)
        self.assertEqual(e["listings"], ["SSE:600688", "HKEX:0338"])
        self.assertIsNone(e["parent_listing"])
        # Hitachi Energy is not HITACHI LTD: its TSE listing is the parent's
        self.assertFalse(B.own_issuer(dict(name="Hitachi Energy"), "47710", self.ident))

    def test_no_trading_symbol_class_does_not_type_an_otc_ticker(self):
        # Sinopec Shanghai's 20-F 0001193125-23-116597 flags its ADS class with no trading symbol: SPTJF (OTC) is not that class
        rec = self.ident.record(908732)
        spt = next(s for s in rec["securities"] if s["ticker"] == "SPTJF")
        self.assertEqual((spt["listing"], spt["security_type"]), ("otc", "unknown"))

    def test_the_buyers_symbol_is_never_the_makers_listing(self):
        # Vacuumschmelze's research row: "UUUU (buyer)" on "NYSE American / TSX", status private, CIK 1385849 (Energy Fuels)
        m = dict(name="Vacuumschmelze (VAC), owned by Ara Partners, being acquired by Energy Fuels", ticker="UUUU (buyer)",
                 exchange="NYSE American / TSX", status="private")
        e = merged(m, 1385849, self.ident)
        self.assertEqual(e["listings"], [])
        self.assertEqual(e["related_listings"], ["NYSE American:UUUU"])

    def test_backlog_name_of_an_issuer_only_subsidiary_rows_name(self):
        # USA Rare Earth (CIK 1970622) is confirmed only through its Less Common Metals row
        chain = dict(chain="c", sector="s", nodes=[dict(id="n", name="Part")],
                     makers=[dict(CONFIRMED, name="Less Common Metals Ltd (UK)", ticker="USAR", exchange="Nasdaq", status="subsidiary",
                                  cik="1970622", node_id="n")])
        out = B.confirmed_suppliers([chain], filing_index=lambda c: {}, resolve=lambda m: dict(m), ident=self.ident, today=TODAY)
        e = out["1970622"]
        self.assertEqual(e["name"], "USA Rare Earth, Inc. (Less Common Metals Ltd (UK))")
        self.assertEqual(e["issuer_name"], "USA Rare Earth, Inc.")
        # a backlog record named after the subsidiary reads with the issuer first
        c = B.analyse(dict(cik="1970622", name="Less Common Metals Ltd (UK)", measures=[]), e, {}, None, TODAY, ident=self.ident)
        self.assertEqual(c["name"], "USA Rare Earth, Inc. (Less Common Metals Ltd (UK))")
        # a public row names the entry after itself, wherever it comes
        chain["makers"].append(dict(CONFIRMED, name="USA Rare Earth", ticker="USAR", exchange="Nasdaq", status="public", cik="1970622", node_id="n"))
        out = B.confirmed_suppliers([chain], filing_index=lambda c: {}, resolve=lambda m: dict(m), ident=self.ident, today=TODAY)
        self.assertEqual(out["1970622"]["name"], "USA Rare Earth")
        self.assertNotIn("issuer_name", out["1970622"])
        # the real backlog record is named after the subsidiary while the issuer's own rows name the entry: issuer first
        c = B.analyse(dict(cik="1970622", name="Less Common Metals Ltd (UK)", measures=[]), out["1970622"], {}, None, TODAY, ident=self.ident)
        self.assertEqual(c["name"], "USA Rare Earth (Less Common Metals Ltd (UK))")
        # a record named after the issuer itself is unchanged
        c = B.analyse(dict(cik="1970622", name="USA Rare Earth, Inc.", measures=[]), out["1970622"], {}, None, TODAY, ident=self.ident)
        self.assertEqual(c["name"], "USA Rare Earth, Inc.")


class TestConnectionsParentGroups(unittest.TestCase):
    """Low finding (connections): a subsidiary with no listing of its own joins its listed parent's group by the parent's
    listing, and a group is named after the listed company, not after a subsidiary."""
    @staticmethod
    def ch(name, makers):
        nodes = sorted({m["node_id"] for m in makers})
        return dict(chain=name, title=name, nodes=[dict(id=n, name=n) for n in nodes], makers=makers)

    def groups(self, chains):
        from engine.discovery import connections as CN
        keep = CN._listing
        try:
            CN._listing = lambda m, ident=None: (f"parent {m['parent'].split('(')[-1].rstrip(')')}" if m.get("status") == "subsidiary"
                                                 else f"{m['exchange']}:{m['ticker']}" if m.get("ticker") else "")
            return CN.companies(chains)
        finally:
            CN._listing = keep

    def test_atlas_copco(self):
        P = "Atlas Copco AB (Nasdaq Stockholm:ATCO-A)"
        chains = [self.ch("a", [dict(node_id="n1", name="Atlas Copco AB (Edwards Vacuum, Leybold)", status="public", ticker="ATCO-A", exchange="Nasdaq Stockholm"),
                                dict(node_id="n2", name="Edwards Vacuum", status="subsidiary", ticker="ATCO-A", exchange="Nasdaq Stockholm", parent=P)]),
                  self.ch("b", [dict(node_id="n3", name="Leybold", status="subsidiary", parent=P),
                                dict(node_id="n4", name="Edwards Vacuum", status="subsidiary", parent=P)]),
                  self.ch("c", [dict(node_id="n5", name="Leybold GmbH", status="subsidiary", parent="Atlas Copco (Nasdaq Stockholm:ATCO-A), to be checked"),
                                dict(node_id="n6", name="Edwards Vacuum", status="subsidiary", parent=P)])]
        g = self.groups(chains)
        self.assertEqual([x["name"] for x in g], ["Atlas Copco AB"])
        self.assertEqual(g[0]["listing"], "Nasdaq Stockholm:ATCO-A")
        self.assertEqual(sorted(x["chain"] for x in g[0]["chains"]), ["a", "b", "c"])

    def test_subsidiaries_only_read_parent_first(self):
        chains = [self.ch("a", [dict(node_id="n1", name="CPC (Colder Products), part of Dover", status="subsidiary", parent="Dover (NYSE:DOV)")]),
                  self.ch("b", [dict(node_id="n2", name="SWEP International (Dover)", status="subsidiary", parent="Dover Corporation (NYSE:DOV)")])]
        g = self.groups(chains)
        self.assertEqual([(x["name"], x["listing"]) for x in g], [("Dover (CPC (Colder Products), SWEP International)", "NYSE:DOV")])

    def test_a_private_buyer_target_does_not_join(self):
        chains = [self.ch("a", [dict(node_id="n1", name="Energy Fuels", status="public", ticker="UUUU", exchange="NYSE American")]),
                  self.ch("b", [dict(node_id="n2", name="Vacuumschmelze (VAC)", status="private", ticker="UUUU (buyer)", exchange="NYSE American")])]
        self.assertEqual(self.groups(chains), [])

    def test_real_atlas_copco_group(self):
        import glob, json
        from engine import config
        from engine.discovery import connections as CN
        chains = []
        for f in sorted(glob.glob(os.path.join(config.ROOT, "sectors", "*", "chains", "*.json"))):
            c = json.load(open(f))
            if isinstance(c, dict) and c.get("makers"):
                c["makers"] = [m for m in c["makers"] if any(w in (m.get("name") or "") for w in ("Atlas Copco", "Edwards Vacuum", "Leybold"))]
                chains.append(c)
        if sum(len(c["makers"]) for c in chains) < 5: self.skipTest("no Atlas Copco rows here")
        g = self.groups(chains)
        lab = [x["name"] for x in g if any(n in x["name"] for n in ("Atlas", "Edwards", "Leybold"))]
        self.assertEqual(lab, ["Atlas Copco AB"], lab)


if __name__ == "__main__":
    unittest.main()
