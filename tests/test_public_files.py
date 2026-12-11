"""Tracked files hold no market caps or share prices read off quote sites (engine.ingestion.market_data.licensing.scrub).

The repo is public. A market cap stays in a tracked file only when its source is an SEC filing; a money figure next to
words about share price, market cap or valuation is cut from free text, unless the text is quoted from an SEC filing.
The full copies live under private/ (ignored by git), which the engine and the site read first."""
import json, os, subprocess, tempfile, unittest
from unittest import mock
from engine import config
from engine.ingestion.market_data import licensing as L

# fixtures are synthetic; the score files use market caps the user typed into research/market_data/quotes.csv
EXEMPT = ("tests/", "web/", "research/scores/", "sectors/datacenter/site/scores.json", "research/market_data/")

def tracked():
    try:
        out = subprocess.run(["git", "ls-files"], cwd=config.ROOT, capture_output=True, text=True, check=True).stdout.split()
    except (OSError, subprocess.CalledProcessError):
        out = [os.path.relpath(os.path.join(r, f), config.ROOT) for top in ("research", "sectors")
               for r, _, fs in os.walk(os.path.join(config.ROOT, top)) for f in fs]
    return [f for f in out if f.endswith((".json", ".md")) and not f.startswith(EXEMPT)]


class TrackedFiles(unittest.TestCase):
    def test_no_quote_site_market_figures_in_tracked_files(self):
        bad = []
        for f in tracked():
            p = os.path.join(config.ROOT, f)
            if not os.path.exists(p): continue
            with open(p) as fh: text = fh.read()
            if f.endswith(".md"):
                if L.redact_text(text) != text: bad.append(f)
                continue
            try: d = json.loads(text)
            except ValueError: continue
            if L.scrub(d) != d: bad.append(f)
        self.assertEqual(bad, [], "tracked files with market figures from quote sites; write them with licensing.write_split")


class Scrub(unittest.TestCase):
    def test_market_cap_kept_only_from_a_filing(self):
        sec = "https://www.sec.gov/Archives/edgar/data/1/0001.htm"
        m = dict(name="A", market_cap_usd=5e8, market_cap_source=sec, market_cap_date="2026-12-01")
        self.assertEqual(L.scrub(m), m)
        q = dict(name="B", market_cap_usd=5e8, market_cap_source="https://stockanalysis.com/stocks/b/", market_cap_date="2026-12-01",
                 pe_needed_3x=20.0, revenue_needed_3x_usd=8e8, rev3_basis="3x at 15x P/E: 3 x $500.0M")
        p = L.scrub(q)
        self.assertIsNone(p["market_cap_usd"]); self.assertIsNone(p["market_cap_date"]); self.assertEqual(p["market_cap_source"], L.CAP_WITHHELD)
        self.assertIsNone(p["pe_needed_3x"]); self.assertIsNone(p["revenue_needed_3x_usd"]); self.assertIsNone(p["rev3_basis"])
        self.assertEqual(q["market_cap_usd"], 5e8)                                     # the input is not changed

    def test_candidate_record_market_block(self):
        r = dict(market=dict(market_cap_usd=dict(value=3.25e9, source="https://www.kapitalmarktexperten.de/aktie/x/", basis="104.20M shares x EUR27.15", **{"class": "hypothesis"}),
                             enterprise_value_usd=dict(value=3.3e9, basis="market cap less net cash"), cash_usd=1e9),
                 computed=dict(reverse={"market_cap_usd": 3.25e9}, pe_needed_3x=25.0, scenarios={"base": 1}))
        p = L.scrub(r)
        self.assertIsNone(p["market"]["market_cap_usd"]["value"]); self.assertNotIn("basis", p["market"]["market_cap_usd"])
        self.assertIsNone(p["market"]["enterprise_value_usd"]["value"]); self.assertEqual(p["market"]["cash_usd"], 1e9)
        self.assertIsNone(p["computed"]["reverse"]); self.assertIsNone(p["computed"]["pe_needed_3x"]); self.assertEqual(p["computed"]["scenarios"], {"base": 1})

    def test_free_text(self):
        cases = {
            "AXT has a market cap of about $1.4B (2026-12-01).": "AXT has a market cap of about [withheld] (2026-12-01).",
            "Market cap: 104.20M shares x EUR27.15 x 1.15 = $3.25B (hypothesis).": "Market cap: 112.85M shares x [withheld] x 1.15 = [withheld] (hypothesis).",
            "Investing.com aggregator: EUR 1.12bn at EUR 52.30": "Investing.com aggregator: [withheld] at [withheld]",
            "Listed on Xetra; a price of EUR31.06 dated 2026-10-29.": "Listed on Xetra; a price of [withheld] dated 2026-10-29.",
            "The stock fell from about $61 to about $19 after the cut.": "The stock fell from about [withheld] to about [withheld] after the cut.",
            "Nov 2026 deck shows EV US$7,415m (not market cap)": "Nov 2026 deck shows EV [withheld] (not market cap)",
        }
        for a, b in cases.items(): self.assertEqual(L.redact_text(a), b)

    def test_text_that_stays(self):
        for s in ("Forgent reports a record $3.0B backlog, Q4 bookings of $1.5B and a 3.3x book-to-bill.",
                  "Debt is $710M, about 1.0x EBITDA.",
                  "Dy oxide about $900/kg in Europe; listed producer Lynas.",
                  "Madison Air agreed to acquire ebm-papst for about $5bn.",
                  "Q3 revenue was $73.4M and net income $20.1M. The company has a market cap of about 1.2 times sales.",
                  "Shares rose 7.2% y/y to 53.2M.",
                  "Ultra-thin NGOES market valued at $1.1B in 2025.",
                  "A $26M valuation allowance on deferred tax assets."):
            self.assertEqual(L.redact_text(s), s)

    def test_filing_quotes_are_kept(self):
        q = dict(url="https://www.sec.gov/Archives/edgar/data/1/x.htm", says="a warrant at an exercise price of $10.00 per share, the closing price of our stock")
        self.assertEqual(L.scrub(q), q)
        doc = dict(url="https://www.sec.gov/Archives/edgar/data/1/x.htm", evidence=[dict(says="shares at a purchase price of $46.06 per share")])
        self.assertEqual(L.scrub(doc), doc)                                            # nested under a filing
        web = dict(url="https://www.benzinga.com/quote/X", says="X closed at $63.40; market cap $1.1B")
        self.assertEqual(L.scrub(web)["says"], "X closed at [withheld]; market cap [withheld]")

    def test_split_files_round_trip(self):
        with tempfile.TemporaryDirectory() as t, mock.patch.object(config, "ROOT", t):
            p = os.path.join(t, "research", "x.json"); os.makedirs(os.path.dirname(p))
            full = dict(updated="2026-12-11", makers=[dict(name="A", market_cap_usd=5e8, market_cap_source="https://finance.yahoo.com/quote/A")])
            L.write_split(p, full)
            self.assertEqual(L.read_json(p), full)
            self.assertIsNone(json.load(open(p))["makers"][0]["market_cap_usd"])
            pub = json.load(open(p)); pub["updated"] = "2026-12-12"; json.dump(pub, open(p, "w"))
            self.assertEqual(L.read_json(p), pub)                                      # a later tracked file wins over a stale private copy
            self.assertEqual(json.loads(L.read_bytes(p)), pub)
            L.write_text_split(os.path.join(t, "r.md"), "Market cap $1.2B on 1 Dec.\n")
            self.assertEqual(open(os.path.join(t, "r.md")).read(), "Market cap [withheld] on 1 Dec.\n")
            self.assertEqual(open(L.private_twin(os.path.join(t, "r.md"), create=False)).read(), "Market cap $1.2B on 1 Dec.\n")


if __name__ == "__main__":
    unittest.main()
