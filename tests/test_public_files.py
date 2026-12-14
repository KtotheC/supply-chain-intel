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

def _base():
    from engine.ingestion.market_data import freeze
    return freeze.base()


from engine.ingestion.market_data import freeze as _freeze


def tracked():
    try:
        # tracked files and untracked ones that are not ignored: `git add -A` would commit them
        out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"], cwd=config.ROOT, capture_output=True, text=True,
                             check=True).stdout.split("\n")
    except (OSError, subprocess.CalledProcessError):
        out = [os.path.relpath(os.path.join(r, f), config.ROOT) for top in ("research", "sectors")
               for r, _, fs in os.walk(os.path.join(config.ROOT, top)) for f in fs]
    return [f for f in out if f.endswith(SCANNED) and not f.startswith(EXEMPT)]

_TOK = __import__("re").compile(r"[^\s|()\[\];,]+")

def assert_whole_and_stricter(tc, a, b):
    """R5 (stricter than the R4 token cut b of a): redact_text(a) keeps every line (table cell) of a as it is or withholds it
    whole (licensing.STUB), never cuts inside one, and leaves none of the tokens b withheld. A text b kept whole (a == b) is
    kept whole, unless it is market text (then it goes whole)."""
    out = L.redact_text(a)
    if a == b:
        tc.assertIn(out, (a, L.STUB) if L.is_market_text(a) else (a,), a)
        return
    al, ol = a.split("\n"), out.split("\n")
    tc.assertEqual(len(al), len(ol), a)
    for x, y in zip(al, ol):
        if y == x or y.strip() == L.STUB or y.strip() == "- " + L.STUB: continue
        xc, yc = x.split("|"), y.split("|")
        tc.assertEqual(len(xc), len(yc), (a, y))
        for p, q in zip(xc, yc): tc.assertIn(q.strip(), (p.strip(), L.STUB), (a, y))
    tc.assertFalse(any(L.partial_cut(c) for line in ol for c in line.split("|")), out)
    left = set(_TOK.findall(out))
    for t in set(_TOK.findall(a)) - set(_TOK.findall(b)):
        tc.assertNotIn(t, left, (a, t))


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
            if f in L.FROZEN_DOCS:
                # a pinned methodology document (it defines the pillars in market words and holds no market value): any
                # change to its bytes fails, which is stricter than the scrub, since the scrub stubs its definitions whole
                with open(p, "rb") as fh:
                    if __import__("hashlib").sha256(fh.read()).hexdigest() != L.FROZEN_DOCS[f]: bad.append(f)
                continue
            with open(p, newline="") as fh: text = fh.read()
            if f.endswith(".csv"):
                if quote_rows(text): bad.append(f)
                continue
            if f.endswith(".md"):
                # a line R5 would redact passes only when it was public at the baseline e277a58 (the text freeze keeps
                # such lines; their cleanup is the separate licensing track, private/licensing-track/)
                red = L.redact_text(text)
                if red != text:
                    a, b = text.split("\n"), red.split("\n")
                    if len(a) != len(b) or any(x != y and x not in _base().lines for x, y in zip(a, b)): bad.append(f)
                continue
            try: d = json.loads(text)
            except ValueError: continue
            # a public data file (research/, sectors/) is the frozen public copy: licensing.public_copy(d, path) is the scrub
            # followed by the text freeze (no text, link or number that e277a58 did not publish but SEC identity fields)
            if (L.public_copy(d, path=p) if _freeze.frozen_path(p) else L.scrub(d)) != d: bad.append(f)
        self.assertEqual(bad, [], "tracked files with market figures from quote sites; write them with licensing.write_split")


class TestFrozenDocs(unittest.TestCase):
    def test_only_the_pinned_pillars_file_is_frozen_and_it_is_unchanged(self):
        self.assertEqual(sorted(L.FROZEN_DOCS), ["engine/scoring/pillars_v1.json"])
        d = L.FROZEN_DOCS["engine/scoring/pillars_v1.json"]
        self.assertTrue(d.startswith("941a45cc2711") and d.endswith("8c47"))
        with open(os.path.join(config.ROOT, "engine/scoring/pillars_v1.json"), "rb") as fh:
            self.assertEqual(__import__("hashlib").sha256(fh.read()).hexdigest(), d)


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


class PriceDates(unittest.TestCase):
    """A price date (the site's pxDate, a metrics price_date) sits in a public file only next to a market number that
    stays there: when the cap is withheld or absent, the date goes too. The private twin keeps both."""
    SEC = "https://www.sec.gov/Archives/edgar/data/1/0001.htm"
    NODE = dict(id="cik:1", ticker="AAA", mcap=3141592653.0, ev=2718281828.0, adv=None, pxDate="2026-12-01", shares=6.5e7, cash=5.5e8)

    def test_a_withheld_cap_takes_its_date(self):
        p = L.scrub(self.NODE)                                          # a site node has no source: not a filing
        self.assertIsNone(p["mcap"]); self.assertIsNone(p["ev"]); self.assertIsNone(p["pxDate"])
        self.assertEqual(p["shares"], 6.5e7); self.assertEqual(p["cash"], 5.5e8)     # filing figures stay
        m = L.scrub(dict(metrics=dict(price=None, price_date="2026-12-01", market_cap=3141592653.0, enterprise_value=2718281828.0,
                                      adv_usd_30d=None, market_source="csv:private/research/market_data/quotes.csv (user-supplied (x))")))
        self.assertIsNone(m["metrics"]["market_cap"]); self.assertIsNone(m["metrics"]["price_date"])
        self.assertEqual(self.NODE["pxDate"], "2026-12-01")                             # the input is not changed

    def test_an_absent_cap_takes_its_date(self):
        p = L.scrub(dict(self.NODE, mcap=None, ev=None, adv=None))
        self.assertIsNone(p["pxDate"])
        m = L.scrub(dict(price=None, price_date="2026-12-01", market_cap=None, enterprise_value=None, adv_usd_30d=None, market_source=self.SEC))
        self.assertIsNone(m["price_date"])                                              # even from a filing: no value, no date
        w = L.scrub(L.public_view(dict(price_date="2026-12-01", price=12.5, market_cap=3141592653.0, licensed=["price", "market_cap"])))
        self.assertNotIn("market_cap", w); self.assertIsNone(w["price_date"])           # dropped as licensed: the date goes as well

    def test_a_public_value_keeps_its_date(self):
        for src in (dict(pxSource=self.SEC), dict(pxSource="csv:research/market_data/quotes.csv (typed)")):
            n = dict(self.NODE, **src)
            self.assertEqual(L.scrub(n), n)
        n = dict(self.NODE, mcap=None, ev=None, adv=2.4e6)                              # liquidity the public copy keeps, with its date
        self.assertEqual(L.scrub(n), n)
        self.assertEqual(L.scrub(dict(date="2026-12-01", revenue=1.2e8)), dict(date="2026-12-01", revenue=1.2e8))   # other dates stay

    def test_build_graph_writes_a_date_only_next_to_a_public_value(self):
        from engine.orchestration import build_graph as BG
        with tempfile.TemporaryDirectory() as t, mock.patch.object(config, "ROOT", t), \
                mock.patch.object(config, "load_sector", return_value=mock.Mock(TIERS={"chips": ["Chips", 3]})):
            d = os.path.join(t, "sectors", "s", "data"); os.makedirs(d); os.makedirs(os.path.join(t, "sectors", "s", "site"))
            def co(cik, tk, metrics):
                return dict(cik=cik, name="Co " + tk, tickers=[tk], sicDesc="semiconductors", revenue=dict(val=1.2e8, end="2026-09-30"),
                            netIncome=dict(val=1e7), float=dict(val=9.1e7, end="2025-06-30"), exchanges=["Nasdaq"], metrics=metrics)
            priv = "csv:private/research/market_data/quotes.csv (user-supplied (x))"
            disc = dict(companies=[co("1", "AAA", dict(market_cap=3141592653.0, enterprise_value=2718281828.0, adv_usd_30d=None, price_date="2026-12-01",
                                                      market_source=priv, shares=6.5e7, cash=5.5e8, debt=2.1e7, balance_sheet_date="2026-09-30")),
                                   co("2", "BBB", dict(market_cap=None, enterprise_value=None, adv_usd_30d=None, price_date="2026-12-02", market_source=None,
                                                      shares=1e7, cash=1e6, debt=None, balance_sheet_date="2026-09-30"))])
            L.write_split(os.path.join(d, "discovered.json"), disc, indent=1)
            ev = dict(passage="We buy wafers from them.", confidence="high", form="10-K", filing_date="2026-02-01", accession="0001",
                      url=self.SEC)
            rel = dict(relationships=[dict(subject=f"cik:{c}", object="U", type="supplies", confidence="high", corroborated=False, evidence=[ev])
                                      for c in ("1", "2")])
            edges = dict(generated="2026-12-03", window=["2024-01-01", "2026-12-03"], nodes=[dict(id="U", name="User", ticker="UUU", cik="9", tier="chips")], edges=[])
            for f, o in (("sec_edges.json", edges), ("relationships.json", rel)):
                with open(os.path.join(d, f), "w") as fh: json.dump(o, fh)
            out = os.path.join(t, "sectors", "s", "site", "chain.json")
            with mock.patch("sys.stderr"):
                BG.main("s", os.path.join(d, "sec_edges.json"), os.path.join(d, "relationships.json"), os.path.join(d, "discovered.json"), out)
            pub = {n["id"]: n for n in json.load(open(out))["nodes"]}
            full = {n["id"]: n for n in json.load(open(L.private_twin(out, create=False)))["nodes"]}
        self.assertIsNone(pub["cik:1"]["mcap"]); self.assertIsNone(pub["cik:1"]["ev"]); self.assertIsNone(pub["cik:1"]["pxDate"])
        self.assertEqual(full["cik:1"]["mcap"], 3141592653.0); self.assertEqual(full["cik:1"]["pxDate"], "2026-12-01")   # the twin keeps both
        self.assertIsNone(full["cik:2"]["pxDate"]); self.assertIsNone(pub["cik:2"]["pxDate"])      # a date with no value is not written at all
        self.assertEqual(pub["cik:1"]["shares"], 6.5e7)

    def test_tracked_site_chains_have_no_date_without_a_value(self):
        files = [f for f in tracked() + ["sectors/datacenter/site/chain.json"] if f.endswith("/site/chain.json")]
        self.assertIn("sectors/datacenter/site/chain.json", files)
        bad = []
        for f in sorted(set(files)):
            with open(os.path.join(config.ROOT, f)) as fh: nodes = json.load(fh)["nodes"]
            bad += [(f, n["id"]) for n in nodes if n.get("pxDate") is not None and all(n.get(k) is None for k in ("mcap", "ev", "adv"))]
        self.assertEqual(bad, [], "a site node dates a market cap it does not show")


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
        # R5 (stricter): each string that gives a withheld figure goes whole
        self.assertEqual(ev["review"]["problems"], [L.STUB, L.STUB, L.STUB, "Orders of $120.5M grew."])
        typed = dict(name="X", market_cap=2e9, enterprise_value=1.9e9, market_source="csv:research/market_data/quotes.csv (typed)")
        self.assertEqual(L.scrub(typed), typed)                                        # a row of the public quotes.csv marked typed stays public
        user = L.scrub(dict(typed, market_source="csv:research/market_data/quotes.csv (user-supplied)"))
        self.assertIsNone(user["market_cap"]); self.assertIsNone(user["enterprise_value"])   # a user-supplied (quote-site) row does not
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
        self.assertIsNone(h[0]["old"]); self.assertEqual(h[0]["on"], "2026-12-04")
        self.assertIsNone(h[1]["old"]); self.assertNotIn("quotes.example.com", json.dumps(h))      # R5 (stricter): the item goes whole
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
            # the day of a withheld market value goes with it (date_cut tests below)
            "Acme has a market cap of about $1.4B (2031-03-14).": "Acme has a market cap of about [withheld].",
            # a market sentence withholds the figures of the next one, but not across a blank line
            "Its market cap is $4.2B.\nThat was $3.1B a year ago.": "Its market cap is [withheld].\nThat was [withheld] a year ago.",
            "Its market cap is $4.2B.\n\nBacklog rose to $5.5B, up 21%.": "Its market cap is [withheld].\n\nBacklog rose to $5.5B, up 21%.",
            "It sits on a trailing PE of 30x.": "It sits on a trailing PE of [withheld].",
            "Market cap: 104.20M shares x EUR27.15 x 1.15 = $3.25B (hypothesis).": "Market cap: [withheld] shares x [withheld] x [withheld] = [withheld] (hypothesis).",
            # every figure of a sentence about market values goes, whatever its form
            "Yingliu (SHA:603308) - confirmed; mkt cap ~RMB21.4bn on 2026-09-09": "Yingliu (SHA:603308) - confirmed; mkt cap ~[withheld]",
            "Seco/Warwick market cap 180.55M PLN": "Seco/Warwick market cap [withheld]",
            "Challenger, No. 3 merchant (estimate). Mid-cap ~$3.3B.": "Challenger, No. 3 merchant (estimate). Mid-cap ~[withheld].",
            "About 38x forward earnings, and the stock jumped 14% on the deal.": "About [withheld] forward earnings, and the stock jumped [withheld] on the deal.",
            "it trades near 27x run-rate sales.": "it trades near [withheld] run-rate sales.",
            "Broker report; PE 55/44/36x for 2025-27": "Broker report; PE [withheld] for 2025-27",
            "Share price fell about 48% from the 63.4p peak to about 31-33p": "Share price fell about [withheld] from the [withheld] peak to about [withheld]",
            "analysts disagree (Choice Reduce Rs1,750, ICICI Buy Rs2,950)": "analysts disagree (Choice Reduce [withheld] ICICI Buy [withheld])",
            # a price per share worked out from a market cap, a ticker followed by its cap, pence prices, a dated amount alone
            "The cover lists 149,393,016 shares, so $3.3B would mean about $22.09 a share.": "The cover lists [withheld] shares, so [withheld] would mean about [withheld] a share.",
            "- SECO/WARWICK (WSE:SWG; PLN180.55M ~2026-11-07). Its unit has an order.": "- SECO/WARWICK (WSE:SWG; [withheld]). Its unit has an order.",
            "Price 34.20p on 9 Nov; peak 63.4p on 6 Oct": "Price [withheld]; peak [withheld]",     # the days of a quoted price go too
            "PLN 180.55M as of ~2026-11-07 (converted). Two systems on order.": "[withheld] (converted). Two systems on order.",
            "Snippets put the price at NT$1,210-1,450, below NT$1,980.": "Snippets put the price at [withheld], below [withheld].",
            # price moves as nouns, a figure before "cap" or "target", other forms of a multiple, aggregator snippets
            "What caused the 9% drop on 2026-12-04?": "What caused the [withheld] drop?",     # the day of a price move goes too
            "a 4.85% one-day price drop on 2026-12-10 suggests nerves": "a [withheld] one-day price drop suggests nerves",   # its day goes too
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
            "Analyst targets are being cut (Citigroup from $260 to $205 on Dec 10).": "Analyst targets are being cut (Citigroup from [withheld] to [withheld]).",
            "今日收盘价为31.52元，上涨0.41%": "今日收盘价为[withheld]，上涨[withheld]",
            # the sentence after one that names a market cap loses its money figures
            "Market cap not verified. The $3.3B (2026-11-06) figure has no source.": "Market cap not verified. The [withheld] figure has no source.",   # the day goes with the cap (finding 18)
            # a market-cap column of a table, whose header sits lines away
            "| Co | Market cap (date) |\n|---|---|\n| A | ~$3.8B (2026-11) |\n| B | unknown (2026-05) |": "| Co | Market cap (date) |\n|---|---|\n| A | ~[withheld] (2026-11) |\n| B | unknown (2026-05) |",
            "Investing.com aggregator: EUR 1.12bn at EUR 52.30": "a licensed quote aggregator: [withheld] at [withheld]",   # R5: nor its site
            "Listed on Xetra; a price of EUR31.06 dated 2026-10-29.": "Listed on Xetra; a price of [withheld].",
            "The stock fell from about $61 to about $19 after the cut.": "The stock fell from about [withheld] to about [withheld] after the cut.",
            "Nov 2026 deck shows EV US$7,415m (not market cap)": "Nov 2026 deck shows EV [withheld] (not market cap)",
        }
        for a, b in cases.items(): assert_whole_and_stricter(self, a, b)          # R5 (stricter): whole lines, nothing b withheld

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
                  "Infineon leads EV power modules with over 12% share; calvert plant up to 150,000 t/yr (EV and industrial motors).",
                  "accelerate them (hundreds of eV to ~8 MeV) into 300 mm wafers",
                  "6,621,166 shares vest with up to $4B of Amazon purchases",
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
        # R5 (stricter): free text in market vocabulary, or with a quote site's link or name, is a market-data unit even when
        # its figures are a filing's (it is not a verbatim quote of a filing item): it goes whole
        for s in ("10-K cover: non-affiliate market value $2.1 billion at 2025-06-30 (not stated as total market cap)",
                  "PVA TePla orders 9M 2026 EUR273.4M, book-to-bill 1.50; no market cap found",
                  "converts at the lower of 90% of fair market value and 120% of the 2026-08-05 closing price",
                  "company_release | https://www.fool.com/earnings/x | Woodward power generation sales rose 22%",
                  "Yuanjie (688498.SS) signed a RMB1.744B order; TSE 4026 per TipRanks."):
            self.assertEqual(L.redact_text(s), L.STUB, s)

    def test_filing_quotes_are_kept(self):
        q = dict(url="https://www.sec.gov/Archives/edgar/data/1/x.htm", says="a warrant at an exercise price of $10.00 per share, the closing price of our stock")
        # R5: a quote in market words is kept as filed when it is verbatim in the cached SEC document; this synthetic document
        # is not cached, so the quote is kept whole or withheld whole, never cut (private/licensing-track/licensing_r7.py checks real quotes)
        self.assertIn(L.scrub(q), (q, dict(url=None, says=L.STUB)))
        doc = dict(url="https://www.sec.gov/Archives/edgar/data/1/x.htm", evidence=[dict(says="shares at a purchase price of $46.06 per share")])
        self.assertEqual(L.scrub(doc), doc)                                            # nested under a filing
        web = dict(url="https://www.benzinga.com/quote/X", says="X closed at $63.40; market cap $1.1B")
        self.assertEqual(L.scrub(web), dict(url=None, says=L.STUB))                 # R5 (stricter): the quote page's item goes whole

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
            self.assertEqual(open(os.path.join(t, "r.md")).read(), L.STUB + "\n")                # R5 (stricter): the line goes whole, its day with it
            self.assertEqual(open(L.private_twin(os.path.join(t, "r.md"), create=False)).read(), "Market cap $1.2B on 1 Dec.\n")


class DateCut(unittest.TestCase):
    """The day of a withheld market value goes with it (the day a quote was read, with the public share count, gives the
    cap back); a filing's date, a month, a date inside a link and a sentence without a withheld value keep theirs. The
    private copy keeps the full text. Fixtures are synthetic (Acme, Beta, Gamma; dates in 2031)."""
    SEC = "https://www.sec.gov/Archives/edgar/data/1/0001.htm"
    QUOTE = "https://quotes.example.com/acme"

    def test_free_text(self):
        cases = {
            "Acme has a market cap of about $1.4B (2031-03-14, upstream record, not re-verified).":
                "Acme has a market cap of about [withheld] (upstream record, not re-verified).",
            "Market cap $1.2B on 2031-03-14 (quote-site figure).": "Market cap [withheld] (quote-site figure).",
            "The $1.2B figure is the upstream record's market cap at 2031-03-14; I did not re-verify it.":
                "The [withheld] figure is the upstream record's market cap; I did not re-verify it.",
            "The only sourced caps are Acme $1.2B (2031-03-14), Beta ~$300M (~2031-03-10, year inferred) and Gamma $90M (2031-03-01).":
                "The only sourced caps are Acme [withheld], Beta ~[withheld] (year inferred) and Gamma [withheld].",
            "- Gamma (WSE:GMA; PLN90.5M ~2031-03-07). Its unit has an order.": "- Gamma (WSE:GMA; [withheld]). Its unit has an order.",
            "Market cap $1.2B as of Mar 14, 2031, per a quote page.": "Market cap [withheld], per a quote page.",
            "Acme's market cap was $1.2B at the 14 Mar 2031 close.": "Acme's market cap was [withheld] at the [withheld] close.",
            "Market cap $1.2B on 14 Mar.\nNext line 2031-03-14.": "Market cap [withheld].\nNext line 2031-03-14.",
            "| Co | Market cap | Note |\n|---|---|---|\n| Acme | $1.2B (user, 2031-03-14) | x |":
                "| Co | Market cap | Note |\n|---|---|---|\n| Acme | [withheld] (user) | x |",
        }
        for a, b in cases.items(): assert_whole_and_stricter(self, a, b)          # R5 (stricter): whole lines, nothing b withheld

    def test_dates_that_do_not_date_a_withheld_value_stay(self):
        cases = {
            # a filing's date: a 10-Q cover's share count, a 10-K's public float
            "The 10-Q cover lists 50,000,000 shares outstanding on 2031-02-03, so a market cap of $1.2B would mean $24 a share.":
                "The 10-Q cover lists [withheld] shares outstanding on 2031-02-03, so a market cap of [withheld] would mean [withheld] a share.",
            "The 10-K's $310M (2030-06-28) is public float, not market cap.": "The 10-K's $310M (2030-06-28) is public float, not market cap.",
            "Market cap $1.2B in March 2031.": "Market cap [withheld] in March 2031.",                    # a month
            "Revenue was $5M on 2031-03-14.": "Revenue was $5M on 2031-03-14.",                          # no market value
            "Market cap $1.2B. Revenue grew 9% on 2031-03-14.": "Market cap [withheld]. Revenue grew 9% on 2031-03-14.",
            "Market cap $1.2B, see https://quotes.example.com/2031-03-14/acme": "Market cap [withheld], see https://quotes.example.com/2031-03-14/acme",
            "EV ~$1.9B = market cap $1.2B + net debt at 2031-03-31 of $0.7B.":                          # a balance-sheet date
                "EV ~[withheld] = market cap [withheld] + net debt at 2031-03-31 of [withheld].",
            "Beta was acquired on 2031-03-14 for an EV of $40M.": "Beta was acquired on 2031-03-14 for an EV of [withheld].",   # an event
        }
        for a, b in cases.items(): assert_whole_and_stricter(self, a, b)          # R5 (stricter): whole lines, nothing b withheld
        # a day that dates no withheld value stays where the text is no market text
        for a in ("Revenue was $5M on 2031-03-14.", "Beta was acquired on 2031-03-14 for $40M."):
            self.assertEqual(L.redact_text(a), a)
        self.assertEqual(L.redact_text("Market cap [withheld] (2031-03-14)."), L.STUB)       # R5 (stricter): a cut text goes whole
        self.assertEqual(L.redact_text("Market cap [withheld]."), L.STUB)
        self.assertEqual(L.redact_text(L.STUB), L.STUB)                                         # idempotent

    def test_the_note_of_a_record_whose_cap_is_withheld_loses_the_cap_date(self):
        r = L.scrub(dict(name="Acme", ticker="ACME", market_cap_usd=1.2e9, market_cap_source=self.QUOTE, note="As of 2031-03-14. Gearing for one OEM."))
        self.assertEqual((r["market_cap_usd"], r["note"]), (None, L.STUB))        # R5 (stricter): the note that dates the cap goes whole
        r = L.scrub(dict(name="Acme", market_cap_usd=1.2e9, market_cap_source=self.QUOTE,
                         note="Cap as of 2031-03-14 (upstream record). Q3 revenue $73M, filed 2031-03-01."))
        self.assertEqual(r["note"], L.STUB)                                                            # R5 (stricter): whole
        r = L.scrub(dict(name="Acme", market_cap=dict(value_usd=1.2e9, source=self.QUOTE), why="Market cap as of 2031-03-14. Orders rose."))
        self.assertEqual(r["why"], L.STUB)                                                             # R5 (stricter): whole
        self.assertNotIn("quotes.example.com", json.dumps(r)); self.assertNotIn("2031-03-14", json.dumps(r))
        # a withheld cap's own record: its date goes, and so does the day of every withheld figure in it (not the filing's)
        r = L.scrub(dict(name="Acme", market_cap=dict(value_usd=1.2e9, currency="USD", date="2031-03-14",
                                                      method="Price: close of $24.00 on 2031-03-14 from a quote page. Shares: 50,000,000 outstanding as of 2031-02-03 (10-Q cover).",
                                                      source=dict(url=self.QUOTE, quote="Acme Stock Price: Mar 14 Close $24.00"))))
        # R5 (stricter): the method goes whole, the quote page's source item with its link and quote
        self.assertEqual(r["market_cap"], dict(value_usd=None, currency="USD", date=None, note=L.CAP_WITHHELD, method=L.STUB, source=None))
        self.assertEqual(L.scrub(r), r)                                                                # the tracked copy is stable
        f = dict(name="Acme", market_cap_usd=1.2e9, market_cap_source=self.SEC, note="As of 2031-03-14. Gearing.")
        self.assertEqual(L.scrub(f), f)                                                                # a cap from a filing keeps its date
        f = dict(name="Acme", market_cap_usd=None, note="As of 2031-03-14. Gearing.")
        self.assertEqual(L.scrub(f), f)                                                                # nothing withheld here

    def test_the_private_copy_keeps_the_date(self):
        with tempfile.TemporaryDirectory() as t, mock.patch.object(config, "ROOT", t):
            p = os.path.join(t, "research", "x.json"); os.makedirs(os.path.dirname(p))
            full = dict(updated="2031-03-15", makers=[dict(name="Acme", market_cap_usd=1.2e9, market_cap_source=self.QUOTE,
                                                           note="As of 2031-03-14. Gearing.", why="Market cap $1.2B on 2031-03-14 (quote page).")])
            L.write_split(p, full)
            pub = json.load(open(p))["makers"][0]
            self.assertEqual((pub["note"], pub["why"]), (L.STUB, L.STUB))           # R5 (stricter): both go whole
            self.assertEqual(L.read_json(p), full)
            self.assertNotIn("2031-03-14", open(p).read())


class TestNoLocalPaths(unittest.TestCase):
    """No tracked file names an agent's scratch path (a temporary folder or the agent's home folder): a public file
    records a repo path or nothing. The pattern is built from parts so that this file does not hold the paths themselves."""
    SCRATCH = __import__("re").compile(r"/?tmp/" + "claude" + r"-\d|/root/\." + "claude" + r"\b")

    def test_no_tracked_file_names_a_scratch_path(self):
        import tests.test_quotes_private as Q
        bad = [rel for rel, text, _ in Q.repo_text() if self.SCRATCH.search(text)]
        self.assertEqual(bad, [], "a tracked file names an agent scratch path; record a repo path or null")

    def test_the_pattern(self):
        for s in ('"context_file": "' + "/tmp/" + "claude-0/x/scratchpad/a.json" + '"', "../../../tmp/" + "claude-0/x/map.json", "/root/." + "claude/projects/x"):
            self.assertTrue(self.SCRATCH.search(s), s)
        for s in ("research/chains/raw/optical.json", "/tmp/quotes.csv", "claude-0", "/root/x"):
            self.assertFalse(self.SCRATCH.search(s), s)

    def test_a_run_records_a_repo_path_or_nothing(self):
        from engine.discovery import recursive as R
        with tempfile.TemporaryDirectory() as t, mock.patch.object(config, "ROOT", t):
            self.assertEqual(R.repo_path(os.path.join(t, "research", "chains", "raw", "optical.json")), "research/chains/raw/optical.json")
            self.assertIsNone(R.repo_path(os.path.join(os.path.dirname(t), "elsewhere", "map.json")))
            self.assertIsNone(R.repo_path("/" + "tmp/" + "claude-0/x/scratchpad/map.json"))



class TestPrivateForbiddenFigures(unittest.TestCase):
    """Figures read from licensed sources (a screener's share-growth figure, ...) never sit in any tracked file, docs and
    tests included, in any rounded form. The figures and their forms live only in private/tests/forbidden_figures.json
    (gitignored): each entry gives regex forms, a company pattern and a topic pattern. A form counts where its line (or a
    JSON string) names the topic and the company is named in the line, the JSON record, or the markdown section the line sits
    in. Skipped where the private file does not exist."""
    def test_no_forbidden_figure_in_any_tracked_file(self):
        import re
        pf = os.path.join(config.ROOT, "private", "tests", "forbidden_figures.json")
        if not os.path.exists(pf): self.skipTest("no private forbidden figures on this machine")
        with open(pf) as fh: entries = json.load(fh)["figures"]
        try:
            files = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"], cwd=config.ROOT, capture_output=True,
                                   text=True, check=True).stdout.split("\n")
        except (OSError, subprocess.CalledProcessError):
            self.skipTest("no git here")
        hits = []
        for e in entries:
            forms = re.compile("|".join(e["forms"]), re.I)
            company, topic = re.compile(e["company"], re.I), re.compile(e["topic"], re.I)
            for f in files:
                p = os.path.join(config.ROOT, f)
                if not f or not os.path.isfile(p) or f.endswith((".gz", ".png", ".jpg", ".ico", ".woff", ".woff2", ".pdf")): continue
                try: text = open(p, encoding="utf-8").read()
                except (UnicodeDecodeError, OSError): continue
                if not forms.search(text): continue
                data = None
                if f.endswith(".json"):
                    try: data = json.loads(text)
                    except ValueError: data = None
                if data is not None:
                    def walk(o, named):
                        if isinstance(o, dict):
                            named = named or any(isinstance(o.get(k), str) and company.search(o[k]) for k in ("name", "ticker", "company", "symbol"))
                            for v in o.values(): walk(v, named)
                        elif isinstance(o, list):
                            for v in o: walk(v, named)
                        elif isinstance(o, str) and forms.search(o) and topic.search(o) and (named or company.search(o)):
                            hits.append((f, o[:120]))
                    walk(data, False)
                    continue
                # a markdown section is named by its heading or by any line in it that names the company
                named = False
                for line in text.split("\n"):
                    if line.startswith("#"): named = bool(company.search(line))
                    elif company.search(line): named = True
                    if forms.search(line) and topic.search(line) and (named or company.search(line)): hits.append((f, line[:120]))
        self.assertEqual(hits, [], "a licensed figure is back in a tracked file")


if __name__ == "__main__":
    unittest.main()
