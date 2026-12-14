"""Round-2 identity and display fixes (R2-I), checked on SEC's own filings:
  F1  a subsidiary that is its own SEC registrant (Universal Stainless & Alloy Products, CIK 931584, Aperam's) is a member of
      its parent's group on /connections with its own name, CIK and reason; the group keeps its own listing
  F3  every not-investable reason of a company without current SEC reports cites the filing: form, accession and date
  F5  a Form 25 for the ADSs only is the US ADS line's delisting ("US ADS delisted <date>, <form> <accession>; home-exchange
      listing not checked"), never the issuer's "not an investable equity", unless a separate reason (a Form 15F) applies
  F2  no tracked text cuts an SEC accession number ("[withheld]-001106")
The filings are SEC's: tests/fixtures/identity (slices of SEC files read 2026-12-12) and, for Azul and the chain data, the
engine's SEC cache (.cache, read with SEC_CACHE_ONLY=1; those tests are skipped on a machine without it).
Run: SEC_CACHE_ONLY=1 python -m pytest -q tests/test_identity_r2i.py"""
import os, re, subprocess, unittest
from engine import config
from engine.ingestion.sec import identity as ID
from engine.discovery import connections as CN, recursive as R
from tests.test_listing_identity import fixture_identity

USAP_WHY = ("equity delisted 2025-01-23, 25-NSE 0001354457-25-000037; "
            "reporting terminated 2025-02-03, 15-12G 0001193125-25-018936")
ACCESSION = re.compile(r"\b\d{10}-\d{2}-\d{6}\b")


def _cached(cik):
    """The engine's cached SEC submissions for a CIK exist on this machine (cache-only reads)."""
    try:
        return bool(ID.default().submissions(cik))
    except Exception:
        return False


class TestCitedReasons(unittest.TestCase):
    """F3: the reason names each fact with its date, form and accession."""

    @classmethod
    def setUpClass(cls): cls.I = fixture_identity()

    def _texts(self, cik):
        r = self.I.record(cik)
        rs, ls, er = r["reporting_status"], r["listing_status"], r["equity_reason"]
        return r, ID.short_note(rs, ls, er), ID.not_investable_text(rs, ls, er)

    def test_universal_stainless_form_25_then_form_15(self):
        r, short, text = self._texts(931584)
        self.assertEqual(short, USAP_WHY)
        self.assertEqual(text, f"not an investable equity ({USAP_WHY})")
        m = dict(status="subsidiary", parent_listing="Euronext Amsterdam:APAM", **{k: r[k] for k in ("reporting_status", "listing_status", "equity_reason")})
        self.assertEqual(R.listing(m), f"not an investable equity ({USAP_WHY}); parent Euronext Amsterdam:APAM")

    def test_chart_industries(self):
        _, short, _ = self._texts(892553)
        self.assertEqual(short, "equity delisted 2026-07-16, 25-NSE 0000876661-26-000623; reporting terminated 2026-07-29, 15-12G 0001193125-26-322203")

    def test_crawford_united_cites_the_ticker_file_and_its_filings(self):
        # no ticker in SEC's ticker file and a Form 15: the reason names the file, the latest listing filing and the Form 15
        _, short, _ = self._texts(47307)
        self.assertEqual(short, "equity not listed (no ticker in SEC company_tickers_exchange.json; latest listing filing 8-K 0001437749-26-003270, "
                                "2026-02-06); reporting terminated 2026-02-26, 15-12G 0001437749-26-005837")

    def test_bip_unresolved_cites_the_form_25(self):
        _, short, _ = self._texts(1406234)
        self.assertEqual(short, "equity security unresolved (equity class delisted 2026-11-23, 25-NSE 0000876661-26-000949; successor not verified)")

    def test_every_fixture_company_without_current_reports_cites_a_filing(self):
        seen = 0
        for f in sorted(os.listdir(os.path.join(os.path.dirname(__file__), "fixtures", "identity", "submissions"))):
            cik = int(f[3:13])
            r = self.I.record(cik)
            if not r: continue
            codes = {e["code"] for e in ID.eligibility_of(r)}
            if not codes & {"NOT_REPORTING", "REPORTS_NOT_CURRENT", "EQUITY_DELISTED"}: continue
            seen += 1
            short = ID.short_note(r["reporting_status"], r["listing_status"], r["equity_reason"])
            self.assertTrue(ACCESSION.search(short) or ID.TICKERS_SOURCE in short, (cik, short))
        self.assertGreaterEqual(seen, 4)

    def test_d1_rows_without_a_filing_keep_their_words(self):
        # a row written before A2 that carries only a date: nothing to cite, the words stay as they were
        self.assertEqual(R.listing(dict(status="acquired", listing_status=dict(status="deregistered", date="2026-02-26"))),
                         "not an investable equity (reporting terminated 2026-02-26)")


class TestAdsOnlyForm25(unittest.TestCase):
    """F5: a Form 25 that names the ADSs delists the US ADS line, not the issuer."""

    def test_telefonica_form_15f_keeps_the_issuer_reason(self):
        # Telefonica (CIK 814052): Form 25 for its ADSs (0001193125-26-006936, 2026-01-08) and a 15F-12B
        # (0001193125-26-015973, 2026-01-20): the Form 15F is a separate reason, so the issuer-level words stay
        r = fixture_identity().record(814052)
        rs, ls, er = r["reporting_status"], r["listing_status"], r["equity_reason"]
        self.assertEqual(ls["security_type"], "ads")
        self.assertFalse(ID.ads_delisting_only(rs, ls, er))
        self.assertEqual(ID.not_investable_text(rs, ls, er),
                         "not an investable equity (US ADS delisted 2026-01-08, 25 0001193125-26-006936; "
                         "reporting terminated 2026-01-20, 15F-12B 0001193125-26-015973)")
        texts = [e["text"] for e in ID.eligibility_of(r)]
        self.assertTrue(texts[1].startswith("US ADS delisted 2026-01-08 (25 0001193125-26-006936); former ticker TEF; home-exchange listing not checked"), texts)

    @unittest.skipUnless(_cached(1432364), "no cached SEC submissions for Azul (CIK 1432364)")
    def test_azul_ads_only_form_25(self):
        # Azul (CIK 1432364): 25-NSE 0000876661-25-000410 (2025-05-30) for "American Depositary Shares, each representing three
        # preferred shares"; it still files 20-F (0001628280-26-023423, 2026-04-03)
        r = ID.default().record(1432364)
        rs, ls, er = r["reporting_status"], r["listing_status"], r["equity_reason"]
        self.assertEqual((ls["status"], ls["security_type"], ls["accession"], ls["date"]), ("delisted", "ads", "0000876661-25-000410", "2025-05-30"))
        self.assertEqual(rs["status"], "reporting")
        self.assertTrue(ID.ads_delisting_only(rs, ls, er))
        want = "US ADS delisted 2025-05-30, 25-NSE 0000876661-25-000410; home-exchange listing not checked"
        self.assertEqual(ID.short_note(rs, ls, er), want)
        self.assertEqual(ID.not_investable_text(rs, ls, er), want)
        self.assertNotIn("not an investable", " ".join(e["text"] for e in ID.eligibility_of(r)))
        self.assertEqual([e["text"] for e in ID.eligibility_of(r)],
                         ["US ADS delisted 2025-05-30 (25-NSE 0000876661-25-000410); home-exchange listing not checked; no verified US equity line in SEC's files."])
        self.assertEqual(ID.identity_note(rs, ls, er), "reporting: current (20-F 2026-04-03, 0001628280-26-023423); equity: US ADS delisted 2025-05-30 "
                                                       "(25-NSE 0000876661-25-000410); home-exchange listing not checked")
        # SEC's files type neither current line (the 20-F cover gives no trading symbol for its ADSs; the ticker file has no
        # type): they stay "unknown", never typed ADS from the symbol's shape
        self.assertEqual({x["ticker"]: x["security_type"] for x in r["securities"] if x.get("ticker")}, {"AZUL": "unknown", "AZUXY": "unknown"})


@unittest.skipUnless(_cached(931584), "no SEC cache on this machine")
class TestConnectionsMembers(unittest.TestCase):
    """F1 on the chain data: Universal Stainless is findable on /connections under its own name."""

    @classmethod
    def setUpClass(cls): cls.co = CN.companies(CN._load_all())

    def test_aperam_group_and_universal_stainless_member(self):
        ape = [c for c in self.co if c["name"].startswith("Aperam")]
        self.assertEqual(len(ape), 1)
        # R5 F3: Aperam has no SEC company: its live listing reads with the SEC ticker file's coverage reason
        self.assertRegex(ape[0]["listing"], r"^Euronext Amsterdam:APAM \(not in SEC's ticker file \(no company of this name in SEC "
                                            r"company_tickers_exchange\.json, read \d{4}-\d\d-\d\d\)\)$")
        (m,) = [m for m in ape[0].get("members", []) if m["cik"] == "931584"]
        self.assertTrue(m["name"].startswith("Universal Stainless"))
        self.assertEqual(m["listing"], f"not an investable equity ({USAP_WHY}); parent Euronext Amsterdam:APAM")
        self.assertGreaterEqual(len(m["chains"]), 2)
        self.assertTrue(all(x["nodes"] for x in m["chains"]))

    def test_no_group_listing_is_a_members_reason(self):
        for c in self.co:
            for m in c.get("members", []):
                self.assertNotEqual(c["listing"], m["listing"], c["name"])
                self.assertNotIn(m["listing"].split("; parent ")[0], c["listing"], c["name"])

    def test_only_own_registrants_are_members(self):
        # Chart Industries (Baker Hughes') and Servotronics (TransDigm's) are their own SEC registrants; Collins Aerospace's
        # row (RTX's CIK), Precision Castparts (Berkshire Hathaway's CIK) and Hemlock (Corning's CIK) are not members
        got = {m["cik"]: c["name"] for c in self.co for m in c.get("members", [])}
        self.assertEqual(got.get("892553"), "Baker Hughes")
        self.assertEqual(got.get("89140"), "TransDigm Group")
        for k in ("101829", "1067983", "24741", "1707925", "1345126"):
            self.assertNotIn(k, got)


class TestNoCutAccessions(unittest.TestCase):
    """F2: a tracked file never holds an accession number cut by the market-value redaction ("[withheld]-001106")."""

    CUT = re.compile(r"\[withheld\]-\d{6}\b")

    def test_redaction_keeps_filing_facts_in_a_market_sentence(self):
        # a chain-report row whose size column says "Large cap": its SEC filing (form, accession, date) is a filing fact
        from engine.ingestion.market_data import licensing as L
        row = "| Shin-Etsu Chemical | TSE:4063 (F-6EF 0001193805-26-000568 2026-05-05) | unknown | keep_flagged | Large cap |"
        out = L.redact_text(row)
        self.assertIn("0001193805-26-000568", out)
        self.assertIn("F-6EF 0001193805-26-000568 2026-05-05", out)
        self.assertIsNone(self.CUT.search(out))

    def test_tracked_files(self):
        try:
            files = subprocess.run(["git", "ls-files", "-z"], cwd=config.ROOT, capture_output=True, check=True).stdout.decode().split("\0")
        except Exception as e:
            self.skipTest(f"git not available: {e}")
        bad = []
        for f in files:
            if not f.endswith((".md", ".json", ".csv", ".txt", ".html")): continue
            p = os.path.join(config.ROOT, f)
            if not os.path.isfile(p): continue
            with open(p, encoding="utf-8", errors="replace") as fh:
                n = len(self.CUT.findall(fh.read()))
            if n: bad.append(f"{f}: {n}")
        self.assertEqual(bad, [], "accession numbers cut in tracked files (counts only)")


if __name__ == "__main__":
    unittest.main()
