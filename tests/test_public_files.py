"""Tracked files hold no market caps or share prices read off quote sites (engine.ingestion.market_data.licensing.scrub).

The repo is public. A market cap stays in a tracked file only when its source is an SEC filing; a money figure next to
words about share price, market cap or valuation is cut from free text, unless the text is quoted from an SEC filing.
The full copies live under private/ (ignored by git), which the engine and the site read first."""
import json, os, subprocess, tempfile, unittest
from unittest import mock
from engine import config
from engine.ingestion.market_data import licensing as L

# fixtures are synthetic; docs/ holds design documents (pillar thresholds such as 22.5x and hypothetical worked examples),
# checked by hand. research/scores/ and the site scores.json stay exempt for now: with the five quote-site caps withheld
# they still trip the scrub on SEC-derived text (three valuation or commitment 'why' fields and one contract purpose).
# research/market_data/ is no longer exempt: the quote-site rows moved to private/research/market_data/quotes.csv.
EXEMPT = ("tests/", "web/", "docs/", "research/scores/", "sectors/datacenter/site/scores.json")
SCANNED = (".json", ".md", ".csv")

def tracked():
    try:
        out = subprocess.run(["git", "ls-files"], cwd=config.ROOT, capture_output=True, text=True, check=True).stdout.split()
    except (OSError, subprocess.CalledProcessError):
        out = [os.path.relpath(os.path.join(r, f), config.ROOT) for top in ("research", "sectors")
               for r, _, fs in os.walk(os.path.join(config.ROOT, top)) for f in fs]
    return [f for f in out if f.endswith(SCANNED) and not f.startswith(EXEMPT)]

def quote_rows(text):
    """The rows of a CSV with a market_cap, price or close column (a price history is licensed too) that hold a value there and a source that is not an SEC filing.
    A row with no source at all counts as non-SEC."""
    import csv, io
    rows = list(csv.DictReader(io.StringIO(text)))
    out = []
    for r in rows:
        r = {(k or "").strip().lower(): (v or "").strip() for k, v in r.items() if isinstance(v, (str, type(None)))}
        if not any(r.get(c) for c in ("market_cap", "price", "close")): continue
        if not L.SEC_URL.match(r.get("source", "")): out.append(r)
    return out


class TrackedFiles(unittest.TestCase):
    def test_no_quote_site_market_figures_in_tracked_files(self):
        bad = []
        for f in tracked():
            p = os.path.join(config.ROOT, f)
            if not os.path.exists(p): continue
            with open(p, newline="") as fh: text = fh.read()
            if f.endswith(".csv"):
                if quote_rows(text): bad.append(f)
                continue
            if f.endswith(".md"):
                if L.redact_text(text) != text: bad.append(f)
                continue
            try: d = json.loads(text)
            except ValueError: continue
            if L.scrub(d) != d: bad.append(f)
        self.assertEqual(bad, [], "tracked files with market figures from quote sites; write them with licensing.write_split")


class TestCsvScan(unittest.TestCase):
    def test_a_quote_csv_with_a_value_and_a_non_sec_source_fails(self):
        self.assertEqual(len(quote_rows("ticker,price,date,market_cap,source\nAAA,,2026-12-01,5000000,user-supplied (stockanalysis.com)\n")), 1)
        self.assertEqual(len(quote_rows("ticker,price,date,source\nAAA,12.5,2026-12-01,typed\n")), 1)
        self.assertEqual(len(quote_rows("ticker,market_cap\nAAA,5000000\n")), 1)                      # no source column: not an SEC source

    def test_an_sec_sourced_or_empty_or_other_csv_passes(self):
        sec = "https://www.sec.gov/Archives/edgar/data/1/0001.htm"
        self.assertEqual(quote_rows(f"ticker,market_cap,source\nAAA,5000000,{sec}\n"), [])
        self.assertEqual(quote_rows("ticker,price,market_cap,source\nAAA,,,typed\n"), [])             # a row with no value
        self.assertEqual(quote_rows("ticker,revenue\nAAA,5\n"), [])                                  # no market_cap or price column
        self.assertEqual(quote_rows(""), [])

    def test_csv_files_are_scanned_and_market_data_is_not_exempt(self):
        self.assertIn(".csv", SCANNED); self.assertNotIn("research/market_data/", EXEMPT)
        self.assertNotIn("research/market_data/quotes.csv", tracked())                               # the quote-site file is not tracked (and would fail)

    def test_the_old_public_quotes_file_would_have_been_caught(self):
        old = "ticker,price,date,adv_usd_30d,market_cap,source\nAAA,,2026-12-02,,1234500,user-supplied (stockanalysis.com)\n"
        self.assertTrue(quote_rows(old))


class TestPrivateQuoteValuesAreNotTracked(unittest.TestCase):
    """When this machine has private/research/market_data/quotes.csv, none of its figures may sit in a tracked file as a
    market cap. Skipped where the private file does not exist."""
    def test_no_private_market_cap_in_tracked_json(self):
        import csv, re
        pq = L.private_twin(os.path.join(config.ROOT, "research", "market_data", "quotes.csv"), create=False)
        if not os.path.exists(pq): self.skipTest("no private quotes on this machine")
        with open(pq, newline="") as fh:
            caps = sorted({int(float(r["market_cap"])) for r in csv.DictReader(fh) if r.get("market_cap")})
        pat = re.compile(r'"(?:market_cap|enterprise_value|mcap|market_cap_usd)"\s*:\s*(?:%s)(?:\.0)?\b' % "|".join(str(c) for c in caps))
        leaks = []
        for f in tracked() + [x for x in ("research/scores/datacenter.json", "sectors/datacenter/site/scores.json")]:
            p = os.path.join(config.ROOT, f)
            if f.endswith(".json") and os.path.exists(p):
                with open(p) as fh:
                    if pat.search(fh.read()): leaks.append(f)
        self.assertEqual(sorted(set(leaks)), [], "a private quote-site market cap sits in a tracked file")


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

    def test_market_numbers_from_a_price(self):
        web = dict(name="X", mcap=3.0e9, ev=2.1e9, pe=11.0, market_source="https://stockanalysis.com/x", ev_list=[1])
        p = L.scrub(web)
        self.assertIsNone(p["mcap"]); self.assertIsNone(p["ev"]); self.assertIsNone(p["pe"])
        # a check of a market-cap claim: its whole note is about market values
        chk = L.scrub({"checks": [{"item": "Market cap: X as of 2026-11-11", "note": "The arithmetic is right. 118.30bn / 31.50 = 3.756bn."},
                                  {"item": "Claim 1: a supply agreement", "note": "Orders of $120M in 2026."}]})
        self.assertNotIn("118.30", json.dumps(chk)); self.assertIn("$120M", json.dumps(chk))
        # in a company evaluation, a figure withheld in one place is withheld everywhere in the record
        ev = L.scrub(dict(market=dict(market_cap_usd=dict(value=5.8e8, basis="RMB 4.123bn / 7.1; between $2.7bn and $4.2bn")),
                          assessment=dict(summary="Arithmetic: RMB 4.123bn / 57.9m = 72x FY2025"),
                          review=dict(problems=["Checks: 4.123bn/7.1 is right.", "Do not use 72x yet.", "Datapoints disagree ($4.2bn vs $2.7bn).", "Orders of $120.5M grew."])))
        self.assertEqual(ev["review"]["problems"], ["Checks: [withheld]/7.1 is right.", "Do not use [withheld] yet.", "Datapoints disagree ([withheld] vs [withheld]).", "Orders of $120.5M grew."])
        typed = dict(name="X", market_cap=2e9, enterprise_value=1.9e9, market_source="csv:research/market_data/quotes.csv (user-supplied)")
        self.assertEqual(L.scrub(typed), typed)                                        # a quote the user typed stays public
        scenario = dict(pe=15, equity_value_usd=1.0e9, per_share_usd=9.2)               # an exit multiple, not a market record
        self.assertEqual(L.scrub(scenario), scenario)
        vc = dict(market_cap=dict(value_usd=4.06e9, value_local=4.06e9, currency="USD", source=dict(url="https://finance.yahoo.com/q"),
                                  method="close of 41.17 x 98.5M shares"))
        m = L.scrub(vc)["market_cap"]
        self.assertIsNone(m["value_usd"]); self.assertIsNone(m["value_local"]); self.assertEqual(m["currency"], "USD")
        self.assertNotIn("41.17", m["method"])
        src = dict(market_cap_source="Edison Investment Research gave EUR 615M in May 2026")
        self.assertNotIn("615", L.scrub(src)["market_cap_source"])
        fp = dict(fully_priced=[dict(name="Aehr", why="$1.35B (2026-11-18) against $33.0M of quarterly revenue")])
        self.assertNotIn("1.35", json.dumps(L.scrub(fp)))

    def test_candidate_record_market_block(self):
        r = dict(market=dict(market_cap_usd=dict(value=3.25e9, source="https://www.kapitalmarktexperten.de/aktie/x/", basis="104.20M shares x EUR27.15", **{"class": "hypothesis"}),
                             enterprise_value_usd=dict(value=3.3e9, basis="market cap less net cash"), cash_usd=1e9),
                 computed=dict(reverse={"market_cap_usd": 3.25e9}, pe_needed_3x=25.0, scenarios={"base": 1}))
        p = L.scrub(r)
        self.assertIsNone(p["market"]["market_cap_usd"]["value"]); self.assertNotIn("basis", p["market"]["market_cap_usd"])
        self.assertIsNone(p["market"]["enterprise_value_usd"]["value"]); self.assertEqual(p["market"]["cash_usd"], 1e9)
        self.assertIsNone(p["computed"]["reverse"]); self.assertIsNone(p["computed"]["pe_needed_3x"]); self.assertEqual(p["computed"]["scenarios"], {"base": 1})

    def test_field_records_and_enterprise_value(self):
        # a change log or a correction of a market field loses its numbers; other fields and a target multiple keep theirs
        h = L.scrub(dict(history=[dict(field="market.market_cap_usd.value", old=4.1e9, on="2026-12-04"),
                                  dict(field="market.enterprise_value_usd", old=dict(value=3.7e9, source="https://quotes.example.com/x")),
                                  dict(field="total_revenue_usd", old=129000000, on="2026-12-04"), dict(field="exit_pe.mid", old=20)]))["history"]
        self.assertIsNone(h[0]["old"]); self.assertEqual(h[0]["on"], "2026-12-04"); self.assertIsNone(h[1]["old"]["value"])
        self.assertEqual(h[2]["old"], 129000000); self.assertEqual(h[3]["old"], 20)
        # an EV worked out from a cap read off a quote site goes even when the record has no cap field
        r = L.scrub(dict(market=dict(enterprise_value_usd=dict(value=3.2e8, basis="Market cap GBP 260M - cash", source="https://www.example.com/results.pdf"),
                                     cash_usd=4.1e7)))
        self.assertIsNone(r["market"]["enterprise_value_usd"]["value"]); self.assertEqual(r["market"]["cash_usd"], 4.1e7)
        sec = "https://www.sec.gov/Archives/edgar/data/1/0001.htm"
        f = dict(market=dict(market_cap_usd=dict(value=5e8, source=sec), enterprise_value_usd=dict(value=4.6e8, source=sec)))
        self.assertEqual(L.scrub(f), f)
        self.assertIsNone(L.scrub(dict(name="X", enterprise_value_usd=7.7e8, source="https://quotes.example.com/x"))["enterprise_value_usd"])

    def test_free_text(self):
        cases = {
            "AXT has a market cap of about $1.4B (2026-12-01).": "AXT has a market cap of about [withheld] (2026-12-01).",
            # a market sentence withholds the figures of the next one, but not across a blank line
            "Its market cap is $4.2B.\nThat was $3.1B a year ago.": "Its market cap is [withheld].\nThat was [withheld] a year ago.",
            "Its market cap is $4.2B.\n\nBacklog rose to $5.5B, up 21%.": "Its market cap is [withheld].\n\nBacklog rose to $5.5B, up 21%.",
            "It sits on a trailing PE of 30x.": "It sits on a trailing PE of [withheld].",
            "Market cap: 104.20M shares x EUR27.15 x 1.15 = $3.25B (hypothesis).": "Market cap: [withheld] shares x [withheld] x [withheld] = [withheld] (hypothesis).",
            # every figure of a sentence about market values goes, whatever its form
            "Yingliu (SHA:603308) - confirmed; mkt cap ~RMB21.4bn on 2026-09-09": "Yingliu (SHA:603308) - confirmed; mkt cap ~[withheld] on 2026-09-09",
            "Seco/Warwick market cap 180.55M PLN": "Seco/Warwick market cap [withheld]",
            "Challenger, No. 3 merchant (estimate). Mid-cap ~$3.3B.": "Challenger, No. 3 merchant (estimate). Mid-cap ~[withheld].",
            "About 38x forward earnings, and the stock jumped 14% on the deal.": "About [withheld] forward earnings, and the stock jumped [withheld] on the deal.",
            "it trades near 27x run-rate sales.": "it trades near [withheld] run-rate sales.",
            "Broker report; PE 55/44/36x for 2025-27": "Broker report; PE [withheld] for 2025-27",
            "Share price fell about 48% from the 63.4p peak to about 31-33p": "Share price fell about [withheld] from the [withheld] peak to about [withheld]",
            "analysts disagree (Choice Reduce Rs1,750, ICICI Buy Rs2,950)": "analysts disagree (Choice Reduce [withheld] ICICI Buy [withheld])",
            # a price per share worked out from a market cap, a ticker followed by its cap, pence prices, a dated amount alone
            "The cover lists 149,393,016 shares, so $3.3B would mean about $22.09 a share.": "The cover lists [withheld] shares, so [withheld] would mean about [withheld] a share.",
            "- SECO/WARWICK (WSE:SWG; PLN180.55M ~2026-11-07). Its unit has an order.": "- SECO/WARWICK (WSE:SWG; [withheld] ~2026-11-07). Its unit has an order.",
            "Price 34.20p on 9 Nov; peak 63.4p on 6 Oct": "Price [withheld] on 9 Nov; peak [withheld] on 6 Oct",
            "PLN 180.55M as of ~2026-11-07 (converted). Two systems on order.": "[withheld] as of ~2026-11-07 (converted). Two systems on order.",
            "Snippets put the price at NT$1,210-1,450, below NT$1,980.": "Snippets put the price at [withheld], below [withheld].",
            # price moves as nouns, a figure before "cap" or "target", other forms of a multiple, aggregator snippets
            "What caused the 9% drop on 2026-12-04?": "What caused the [withheld] drop on 2026-12-04?",
            "a 4.85% one-day price drop on 2026-12-10 suggests nerves": "a [withheld] one-day price drop on 2026-12-10 suggests nerves",
            "Euronews gave +430% YTD.": "Euronews gave [withheld] YTD.",
            "Treat the USD 415M cap and USD 388M EV as indicative.": "Treat the [withheld] cap and [withheld] EV as indicative.",
            "It rests on a snippet showing HOLD and a $12.75 target.": "It rests on a snippet showing HOLD and a [withheld] target.",
            "EUR41 / EPS EUR0.82 = about 50x trailing on FY25.": "[withheld] / EPS [withheld] = about [withheld] trailing on FY25.",
            "Market cap unknown, possibly above $3B.": "Market cap unknown, possibly above [withheld].",
            "an aggregator showed EUR 16.40bn undated, not used": "an aggregator showed [withheld] undated, not used",
            "The price rose from about $27 to $30 in November.": "The price rose from about [withheld] to [withheld] in November.",
            # a reverse-valuation table: multiples of today's market cap
            "| Outcome | Equity value | Net income at 20x |\n|---|---|---|\n| 2x | $5.10B | $255.0M |\n| 3x | $7.65B | $382.5M |":
                "| Outcome | Equity value | Net income at 20x |\n|---|---|---|\n| 2x | [withheld] | [withheld] |\n| 3x | [withheld] | [withheld] |",
            "| Case | 15x | 20x |\n|---|---|---|\n| base | $2.10B (0.7x) | $2.80B (0.9x) |": "| Case | 15x | 20x |\n|---|---|---|\n| base | $2.10B ([withheld]) | $2.80B ([withheld]) |",
            # what a multiple of today's cap would need: derived from the cap, so the whole column goes
            "| # | Company | Base net income 2030 | Revenue for 3x | Review |\n|---|---|---|---|---|\n| 1 | Acme | $42.0M | $2.15B | weak |":
                "| # | Company | Base net income 2030 | Revenue for 3x | Review |\n|---|---|---|---|---|\n| 1 | Acme | $42.0M | [withheld] | weak |",
            "- Reviewer corrections: {'field': 'enterprise_value_usd', 'was': '~$11.0B', 'should_be': 'Lower bound only'}": "- Reviewer corrections: {'field': 'enterprise_value_usd', 'was': '~[withheld]', 'should_be': 'Lower bound only'}",
            "Adds potential dilution about 3.1% at today's price.": "Adds potential dilution about [withheld] at today's price.",
            # a multiple of sales next to backlog is still a valuation when the sentence talks about the market
            "With backlog up 30%, shares trade at 1.5x revenue.": "With backlog up [withheld], shares trade at [withheld] revenue.",
            "Backlog is 1.1x revenue; the market values it at 3x sales.": "Backlog is [withheld] revenue; the market values it at [withheld] sales.",
            "Orders rose 40% while the company sits at 0.9x sales.": "Orders rose [withheld] while the company sits at [withheld] sales.",
            "Backlog grew 25% and at 2x sales the stock looks cheap.": "Backlog grew [withheld] and at [withheld] sales the stock looks cheap.",
            "Analysts note orders, at 1.4x sales.": "Analysts note orders, at [withheld] sales.",
            "Acme rose about 38% from July to October 2026.": "Acme rose about [withheld] from July to October 2026.",
            "A tiny builder (cap about PLN 210-240M) with real orders.": "A tiny builder (cap about [withheld]) with real orders.",
            "Net income of about $95M at 28x gives roughly $2.7bn, below the current cap.": "Net income of about [withheld] at [withheld] gives roughly [withheld], below the current cap.",
            "Analyst targets are being cut (Citigroup from $260 to $205 on Dec 10).": "Analyst targets are being cut (Citigroup from [withheld] to [withheld] on Dec 10).",
            "今日收盘价为31.52元，上涨0.41%": "今日收盘价为[withheld]，上涨[withheld]",
            # the sentence after one that names a market cap loses its money figures
            "Market cap not verified. The $3.3B (2026-11-06) figure has no source.": "Market cap not verified. The [withheld] (2026-11-06) figure has no source.",
            # a market-cap column of a table, whose header sits lines away
            "| Co | Market cap (date) |\n|---|---|\n| A | ~$3.8B (2026-11) |\n| B | unknown (2026-05) |": "| Co | Market cap (date) |\n|---|---|\n| A | ~[withheld] (2026-11) |\n| B | unknown (2026-05) |",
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
                  "Q3 revenue was $73.4M and net income $20.1M.",
                  "Backlog of $141.4M (+16%), 2.95x annual revenue.",
                  "RPO rose to $5.5B, about 21% above a year earlier, versus revenue growth of about 9% over the same trailing period.",
                  "Facts (XBRL; 10-K FY24, 10-Q Q3'26) hold.", "RPO $250M as of 2026-09-30 grew.",
                  "The dividend of $0.10 a share was paid.", "Diluted EPS was $0.42 per share in Q3.",
                  "10-K cover: non-affiliate market value $2.1 billion at 2025-06-30 (not stated as total market cap)",
                  "PVA TePla orders 9M 2026 EUR273.4M, book-to-bill 1.50; no market cap found",
                  "Infineon leads EV power modules with over 12% share; calvert plant up to 150,000 t/yr (EV and industrial motors).",
                  "accelerate them (hundreds of eV to ~8 MeV) into 300 mm wafers",
                  "converts at the lower of 90% of fair market value and 120% of the 2026-08-05 closing price",
                  "company_release | https://www.fool.com/earnings/x | Woodward power generation sales rose 22%",
                  "6,621,166 shares vest with up to $4B of Amazon purchases",
                  "Yuanjie (688498.SS) signed a RMB1.744B order; TSE 4026 per TipRanks.",
                  "Shares rose 7.2% y/y to 53.2M.",
                  "Ultra-thin NGOES market valued at $1.1B in 2025.",
                  "A $26M valuation allowance on deferred tax assets.",
                  "Drawdown of $50M on the revolver in Q3.", "NdPr oxide price in China was about $80/kg.",
                  "Revenue fell 10% from its 2022 peak.", "Orders rose 22% y/y to $310M.", "Revenue rose 12% from Q1 to Q2.",
                  "A liability cap of $5M applies.",
                  # backlog coverage ratios, including a backlog named on the line before
                  "Reported: revenue $31.2M; funded backlog\n$84.2M (+12%), 2.40x annual revenue; program 22% of revenue;",
                  "Backlog is 0.52x TTM revenue and about 1.9x Q3 revenue ($18.1m), so it covers roughly 6 months.",
                  "so backlog is about 1.3x trailing nine-month sales annualised math: 690.2/ (410/0.75=547) = 1.3x annual sales",
                  "backlog > JPY3tn, Japan+US capacity 2x FY2023 level by FY2029+",
                  "Against that, backlog is only 0.41x revenue, 55% sits with one customer."):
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
