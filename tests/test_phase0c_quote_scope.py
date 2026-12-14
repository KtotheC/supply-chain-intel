"""Phase 0 follow-ups (third pass): a quote-site figure reaches no tracked file through a label, a writer or free text.

- licensing.public_view drops the market numbers and their dates of any record whose label names a quote site (a
  quote-site URL or name, 'quote site', user-supplied), not only csv labels.
- scrub cuts, in a string whose company has a withheld cap, every figure within 1% of that cap, wherever it sits
  ("My read is that $X prices roughly ..." has no market words next to the figure).
- score.main withholds the valuation reason built from a cap whose label is not public, licensed tag or not.
- contracts.read_quotes and CSVProvider license a quote-site row by its label, even in the public quotes.csv.
- scrub nulls a market_cap_date (and the other market dates) next to a null or withheld cap.
Offline. Run: python -m unittest tests.test_phase0c_quote_scope"""
import json, os, shutil, tempfile, unittest
from unittest import mock
from engine import config
from engine.ingestion import market_data as MD
from engine.ingestion.market_data import licensing as L
from engine.scoring import score as S
from engine.valuation import contracts as K
from tests.test_phase0b_licensed_scope import CAP, QHEAD, NOTE, FUND, LOSS, PROFIT, TempRoot, write, read
import tests.test_quotes_private as G

SEC = "https://www.sec.gov/Archives/edgar/data/1/0001.htm"
QUOTE_URL = "https://stockanalysis.com/stocks/qqq/"

def guard_target(ticker="QQQ", name="Q Co", earnings=()):
    """The value guard of tests.test_quotes_private, aimed at the synthetic cap."""
    return [G.Target("cap", CAP, ticker, names=[name], earnings=earnings)]


class TestQuoteSiteLabelsDropMarketNumbers(unittest.TestCase):
    def rec(self, label, key="market_source"):
        return dict(name="Q Co", tickers=["QQQ"], metrics={"market_cap": CAP, "enterprise_value": CAP - 1e7, "price": 12.5, "adv_usd_30d": 2e6,
                                                         "price_date": "2026-12-01", "market_cap_date": "2026-12-01", "shares": 5e7, key: label})

    def test_any_quote_site_label_nulls_the_market_numbers_and_dates(self):
        for label in (QUOTE_URL, "https://finance.yahoo.com/quote/QQQ", "Yahoo Finance", "LSEG", "quote site", "user-supplied",
                      "per stockanalysis.com", dict(url=QUOTE_URL), "csv:private/research/market_data/quotes.csv (x)"):
            pv = L.public_view(self.rec(label))["metrics"]
            for k in ("market_cap", "enterprise_value", "price", "adv_usd_30d", "price_date", "market_cap_date", "market_source"):
                self.assertIsNone(pv[k], (label, k))
            self.assertEqual(pv["shares"], 5e7)                                 # a filing figure stays
        for key in ("market_cap_source", "pxSource", "price_source"):
            pv = L.public_view(self.rec(QUOTE_URL, key))["metrics"]
            self.assertIsNone(pv["market_cap"], key); self.assertIsNone(pv["price_date"], key)

    def test_a_dict_cap_or_a_plain_source_with_a_quote_site_is_dropped(self):
        pv = L.public_view(dict(market_cap_usd=dict(value=CAP, source=QUOTE_URL), market_cap_date="2026-12-01"))
        self.assertIsNone(pv["market_cap_usd"]["value"]); self.assertIsNone(pv["market_cap_date"])
        pv = L.public_view(dict(mcap=CAP, pxDate="2026-12-01", source="Yahoo Finance"))
        self.assertIsNone(pv["mcap"]); self.assertIsNone(pv["pxDate"])

    def test_a_filing_or_public_typed_label_keeps_them(self):
        for label in (SEC, L.PUBLIC_TYPED):
            rec = self.rec(label)
            self.assertEqual(L.public_view(rec), rec)
        rec = dict(name="R", revenue=1e8, source="Yahoo Finance")                # no market number: the record is not a quote
        self.assertEqual(L.public_view(rec), rec)


class TestWithheldCapInText(unittest.TestCase):
    """A synthetic company ZZQ (Zed Quartz Inc) with a quote-site cap of 123450123."""
    def rec(self, **kw):
        return dict(dict(ticker="ZZQ", name="Zed Quartz Inc", market_cap=CAP, market_source=QUOTE_URL), **kw)

    def test_a_figure_within_one_percent_is_cut_wherever_it_sits_in_the_companys_string(self):
        out = L.scrub(self.rec(answer="My read is that $123M prices roughly the new contracts in."))
        self.assertIsNone(out["market_cap"])
        self.assertEqual(out["answer"], L.STUB)                                 # R5 (stricter): the string goes whole
        for s in ("We think $0.123B is a fair read.", "About 123.5 million today.", "ZZQ at $124M"):
            self.assertNotIn("12", L.scrub(self.rec(note=s))["note"].replace("[withheld]", ""), s)

    def test_a_string_elsewhere_that_names_the_company_is_cut_and_one_that_does_not_is_kept(self):
        d = dict(companies=[self.rec()], notes=["Zed Quartz: about $123M on the day.", "ZZQ trades near $123.4M.", "Backlog of $123M at Other Co."])
        out = L.scrub(d)
        self.assertEqual(out["notes"][:2], [L.STUB, L.STUB])                     # R5 (stricter): whole
        # R5 (stricter): the two notes above withhold this figure in the same document, so a third string that gives it at
        # its written precision would give it back: it goes whole too. Alone (neither the company nor its record) it stays.
        self.assertEqual(out["notes"][2], L.STUB)
        alone = L.scrub(dict(companies=[self.rec()], notes=["Backlog of $123M at Other Co."]))
        self.assertEqual(alone["notes"], ["Backlog of $123M at Other Co."])

    def test_kept_a_figure_off_by_more_than_one_percent_a_url_and_a_labelled_filing_figure(self):
        out = L.scrub(self.rec(a="My read is that $126M prices roughly.", b="See https://www.sec.gov/Archives/edgar/data/123450/x.htm",
                               c="Backlog of about $123M at year end, up from $90M."))
        self.assertEqual(out["a"], "My read is that $126M prices roughly.")
        self.assertIn("123450", out["b"])
        # R5 (stricter): a string that gives the withheld cap's figure at its written precision is market data, whatever it
        # labels: it goes whole
        self.assertEqual(out["c"], L.STUB)
        out = L.scrub(self.rec(c="Backlog of about $123M; the stock prices it in."))
        self.assertNotIn("$123M", out["c"])                                     # valuation words: cut after all

    def test_a_bare_decimal_mantissa_is_cut(self):
        out = L.scrub(self.rec(note="ZZQ: 123.45 / 7.1 = 17.4"))
        self.assertEqual(out["note"], L.STUB)                                   # R5 (stricter): whole

    def test_text_quoted_from_a_filing_is_kept(self):
        q = dict(passage="We sold the unit for $123M.", accession="0001-26-000001", url=SEC)
        out = L.scrub(self.rec(evidence=[q]))
        self.assertEqual(out["evidence"][0]["passage"], "We sold the unit for $123M.")

    def test_the_private_twin_keeps_the_text_and_the_tracked_file_does_not(self):
        with tempfile.TemporaryDirectory() as t, mock.patch.object(config, "ROOT", t):
            p = os.path.join(t, "research", "chains", "raw", "x.json"); os.makedirs(os.path.dirname(p))
            full = dict(hypotheses=dict(start_company=self.rec(answer="My read is that $123M prices roughly the contracts in.")))
            L.write_split(p, full, indent=1)
            pub = read(p)
            self.assertIn(L.STUB, pub); self.assertNotIn("123", pub); self.assertNotIn("prices roughly", pub)    # R5 (stricter)
            self.assertEqual(G.value_leaks([("research/chains/raw/x.json", pub, ".json")], guard_target("ZZQ", "Zed Quartz Inc")), [])
            self.assertEqual(json.loads(read(L.private_twin(p, create=False))), full)

    def test_the_guard_would_have_caught_the_uncut_sentence(self):
        s = json.dumps(dict(start_company=dict(answer="My read is that $123M prices roughly the contracts in.")))
        self.assertTrue(G.value_leaks([("x.json", s, ".json")], guard_target("ZZQ", "Zed Quartz Inc")))


class TestScoreWithholdsANonPublicLabelledCap(TempRoot):
    """A cap in discovered.json whose label is a quote-site URL, with no licensed quote at all: nothing built from it may
    reach research/scores or the site's scores.json in any form."""
    def run_main(self):
        data = os.path.join(self.tmp, "sectors", "t", "data"); site = os.path.join(self.tmp, "sectors", "t", "site")
        m = dict(market_cap=CAP, price_date="2026-12-02", market_source=QUOTE_URL)
        cos = [dict(cik="0000000001", name="Loss Co", tickers=["LLL"], fundamentals=LOSS, metrics=m),
               dict(cik="0000000002", name="Profit Co", tickers=["PPP"], fundamentals=PROFIT, metrics=m)]
        write(os.path.join(data, "discovered.json"), json.dumps(dict(companies=cos)))
        write(os.path.join(data, "relationships.json"), json.dumps(dict(relationships=[])))
        write(os.path.join(site, "index.html"), "<html></html>")
        os.makedirs(os.path.join(self.tmp, "research", "scores"))
        S.main("t", ["LLL", "PPP"], private=True)
        outs = {rel: read(os.path.join(self.tmp, rel)) for rel in ("research/scores/t.json", "research/scores/t.md", "sectors/t/site/scores.json")}
        full = {r["ticker"]: r for r in json.loads(read(L.private_twin(os.path.join(self.tmp, "research", "scores", "t.json"), create=False)))["companies"]}
        return outs, full

    def test_no_form_of_the_cap_reaches_the_public_scores(self):
        outs, full = self.run_main()
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "private", "research", "market_data", "quotes.csv")))   # no licensed quote
        targets = guard_target("LLL", "Loss Co") + guard_target("PPP", "Profit Co", earnings=[10e6, 12.66e6 * (1 - S.TAX)])
        for rel, text in outs.items():
            for form in ("123450123", "$123M", "123.45", "1.2345e8", "0.12B", "stockanalysis"):
                self.assertNotIn(form, text, (rel, form))
            kind = os.path.splitext(rel)[1]
            self.assertEqual(G.value_leaks([(rel, text, kind)], targets), [], rel)
            self.assertNotIn("future earnings proxy", text, rel)                # the multiple of the cap
        pub = {r["ticker"]: r for r in json.loads(outs["research/scores/t.json"])["companies"]}
        self.assertEqual(pub["LLL"]["parts"]["valuation"]["points"], 0)       # decided without the price: points public
        self.assertEqual(pub["LLL"]["parts"]["valuation"]["why"], L.STUB)       # R5 (stricter): its private reason names the cap
        self.assertIsNone(pub["PPP"]["parts"]["valuation"]["points"])           # from the price: unassessed in public
        self.assertIsNone(pub["LLL"].get("market_cap")); self.assertIsNone(pub["PPP"].get("market_cap"))
        # the private twin keeps them
        self.assertIn("$123M", full["LLL"]["parts"]["valuation"]["why"]); self.assertIsNotNone(full["PPP"]["parts"]["valuation"]["points"])
        self.assertEqual(full["PPP"]["market_cap"], CAP)

    def test_the_scores_page_states_the_rule(self):
        outs, _ = self.run_main()
        self.assertIn("Rule: " + S.NO_EARNINGS_RULE + ".", outs["research/scores/t.md"])
        self.assertIn("valuation 0/30 (" + L.STUB, outs["research/scores/t.md"])          # R5 (stricter): the reason goes whole


class TestQuoteSiteRowInThePublicCsvIsLicensed(TempRoot):
    def public_quote(self, source):
        write(os.path.join(self.tmp, "research", "market_data", "quotes.csv"), QHEAD + f"QQQ,,2026-12-01,,{CAP:.0f},{source}\n")

    def test_readers_license_a_quote_site_row_by_its_label(self):
        self.public_quote("user-supplied (stockanalysis.com)")
        self.assertEqual(K.read_quotes(), {"QQQ": (CAP, True)})
        self.assertIs(MD.CSVProvider().quotes(["QQQ"])["QQQ"]["licensed"], True)
        self.public_quote("typed")
        self.assertEqual(K.read_quotes(), {"QQQ": (CAP, False)})                 # the public typed row stays public
        self.assertIs(MD.CSVProvider().quotes(["QQQ"])["QQQ"]["licensed"], False)

    def test_note_dilution_from_a_public_quote_site_row_stays_in_the_private_twin(self):
        write(os.path.join(self.tmp, "sectors", "t", "data", "discovered.json"),
              json.dumps(dict(companies=[dict(cik="1", name="Q Co", tickers=["QQQ"], fundamentals=FUND)])))
        write(os.path.join(self.tmp, "research", "contracts", "contracts.json"), json.dumps(dict(contracts=[], customer_investments=[NOTE])))
        self.public_quote("user-supplied (stockanalysis.com)")
        K.build("t", private=True)
        path = os.path.join(self.tmp, "sectors", "t", "data", "contracts.json")
        md = os.path.join(self.tmp, "research", "contracts", "contracts.md")
        pub, full = json.loads(read(path))["companies"]["QQQ"], json.loads(read(L.private_twin(path, create=False)))["companies"]["QQQ"]
        self.assertAlmostEqual(full["customer_investments"][0]["dilution_at_current_price"], 10e6 / CAP)
        self.assertNotIn("dilution_at_current_price", pub["customer_investments"][0])
        self.assertNotIn("customer_investment_dilution", pub["totals"])
        self.assertNotIn("potential dilution", read(md)); self.assertIn("potential dilution", read(L.private_twin(md, create=False)))
        for text in (read(path), read(md)):
            self.assertNotIn("123450123", text); self.assertNotIn("8.1%", text)


class TestMarketDatesGoWithTheirCap(unittest.TestCase):
    def test_market_cap_date_next_to_a_null_or_withheld_cap_is_nulled(self):
        for rec in (dict(market_cap=None, market_cap_date="2026-12-01"), dict(market_cap_usd=None, market_cap_date="2026-12-01"),
                    dict(market_cap=CAP, market_cap_date="2026-12-01", market_source=QUOTE_URL),
                    dict(mcap=None, ev=None, mcap_date="2026-12-01"), dict(enterprise_value=None, ev_date="2026-12-01"),
                    dict(withheld=L.NOTE, market_cap_date="2026-12-01")):
            out = L.scrub(rec)
            self.assertTrue(all(out[k] is None for k in out if k.endswith("_date")), (rec, out))
            self.assertNotIn("2026-12-01", json.dumps(out), rec)

    def test_a_public_cap_keeps_its_date_and_an_empty_date_is_left(self):
        for rec in (dict(market_cap=CAP, market_cap_date="2026-12-01", market_source=SEC),
                    dict(market_cap=CAP, market_cap_date="2026-12-01", market_source=L.PUBLIC_TYPED),
                    dict(market_cap=None, market_cap_date=""), dict(market_cap=None, market_cap_date=None),
                    dict(revenue=1e8, revenue_date="2026-09-30")):
            self.assertEqual(L.scrub(rec), rec)

    def test_the_structural_guard_agrees(self):
        self.assertEqual(G.dates_without_a_market_number(L.scrub(dict(rows=[dict(market_cap=None, market_cap_date="2026-12-01")]))), [])
        self.assertTrue(G.dates_without_a_market_number(dict(rows=[dict(market_cap=None, market_cap_date="2026-12-01")])))


if __name__ == "__main__":
    unittest.main()
