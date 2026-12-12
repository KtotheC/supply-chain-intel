"""Market data layer v2: Tiingo client (mocked, no key, no network), licensing, point-in-time fundamentals,
market cap per price date, structural changes (Broadwind, live SEC data saved as fixtures), valuation over the
comparable window, the valuation score, and the refresh cadence. Offline.
Run: python -m unittest discover -s tests -t ."""
import datetime, io, json, os, re, shutil, tempfile, unittest, urllib.error
from unittest import mock
from engine import config
from engine.ingestion import market_data as MD
from engine.ingestion.market_data import licensing, tiingo
from engine.scoring import score as S
from engine.valuation import history as H, refresh as R, structural as ST
from engine.valuation.fundamentals import fundamentals, fundamentals_as_of, facts_as_of, cover_counts, _rows, REV_TAGS
from tests.test_fix_valuation import Company, daily, dump, load, row
from tests.test_fix_scores import ctx, OPCO, pretax

FX = os.path.join(os.path.dirname(__file__), "fixtures", "marketdata", "bwen")
SENT_PRICE, SENT_VOL, SENT_TIINGO_MCAP, SENT_TIINGO_EV = 7777.77, 123456789, 987654321.123, 555444333.0
D = datetime.date.fromisoformat

# ---------------------------------------------------------------------------------------------------- Tiingo
class Resp(io.BytesIO):
    def __enter__(self): return self
    def __exit__(self, *a): return False

def http_error(code, body=b"", headers=None):
    return urllib.error.HTTPError("https://api.tiingo.com/x", code, "msg", headers or {}, io.BytesIO(body))

class FakeNet:
    """An opener that answers from a list: a bytes/obj is a 200 reply, an Exception is raised."""
    def __init__(self, *answers): self.answers, self.requests = list(answers), []
    def __call__(self, req, timeout=None):
        self.requests.append(req)
        a = self.answers.pop(0) if len(self.answers) > 1 else self.answers[0]
        if isinstance(a, Exception): raise a
        return Resp(json.dumps(a).encode())

class Clock:
    def __init__(self, t=1_800_000_000.0): self.t = t
    def __call__(self): return self.t

PRICES = [dict(date="2026-12-01T00:00:00.000Z", open=1, high=2, low=1, close=10.5, volume=1000, adjClose=5.25, adjOpen=1, adjHigh=1, adjLow=1,
               adjVolume=2000, divCash=0.0, splitFactor=1.0),
          dict(date="2026-12-02T00:00:00.000Z", open=1, high=2, low=1, close=2.1, volume=5000, adjClose=2.1, adjOpen=1, adjHigh=1, adjLow=1,
               adjVolume=5000, divCash=0.25, splitFactor=5.0)]

class TestTiingoClient(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(); self.clock = Clock(); self.sleeps = []
    def tearDown(self): shutil.rmtree(self.d)
    def client(self, net, token="SECRETKEY123", **kw):
        return tiingo.Client(token=token, cache_dir=self.d, opener=net, clock=self.clock, sleep=self.sleeps.append, **kw)

    def test_prices_keep_unadjusted_close_volume_split_dividend(self):
        net = FakeNet(PRICES); c = self.client(net)
        r = c.prices("AXTI", "2026-12-01")
        self.assertEqual(r.status, "ok")
        self.assertEqual(r.data, [dict(date="2026-12-01", close=10.5, volume=1000), dict(date="2026-12-02", close=2.1, volume=5000, split=5.0, div=0.25)])
        req = net.requests[0]
        self.assertEqual(req.get_header("Authorization"), "Token SECRETKEY123")
        self.assertIn("/tiingo/daily/axti/prices?", req.full_url); self.assertNotIn("SECRETKEY123", req.full_url)

    def test_no_key_sends_placeholder_for_a_proxy(self):
        net = FakeNet([])
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("TIINGO_TOKEN", None)
            self.client(net, token=None).meta("axti")
        self.assertEqual(net.requests[0].get_header("Authorization"), "Token proxy-supplied")

    def test_statuses(self):
        cases = [(http_error(401), "no_key"), (http_error(403, b'{"detail":"not entitled"}'), "not_entitled"), (http_error(404), "unknown_ticker"),
                 (http_error(403, b"request blocked: no rule allows host api.tiingo.com"), "blocked"), (http_error(500), "error"),
                 (urllib.error.URLError(OSError("Tunnel connection failed: 403 Forbidden")), "blocked"), (OSError("boom"), "error")]
        for i, (exc, want) in enumerate(cases):
            r = self.client(FakeNet(exc)).get(f"/tiingo/daily/t{i}")
            self.assertEqual(r.status, want, str(exc)); self.assertIsNone(r.data)

    def test_fundamentals_not_entitled(self):
        r = self.client(FakeNet(http_error(403, b'{"detail":"You do not have permission to access the Fundamentals API"}'))).fundamentals_daily("axti", "2026-01-01")
        self.assertEqual(r.status, "not_entitled")

    def test_cache_daily_ttl_and_stale_copy_when_network_fails(self):
        net = FakeNet(PRICES); c = self.client(net)
        c.prices("axti", "2026-12-01"); n1 = len(net.requests)
        self.clock.t += 3600
        r = c.prices("axti", "2026-12-01")
        self.assertTrue(r.cached); self.assertEqual(len(net.requests), n1)          # fresh: no request
        self.clock.t += 2 * 86400
        net.answers = [urllib.error.URLError(OSError("down"))]
        r = c.prices("axti", "2026-12-01")                                           # expired and the network fails
        self.assertEqual((r.status, r.stale, r.cached), ("ok", True, True)); self.assertIn("using the cached copy", r.detail)
        self.assertEqual(len(r.data), 2)
        net.answers = [http_error(404)]
        self.assertEqual(c.prices("axti", "2026-12-01").status, "unknown_ticker")    # a real answer is not replaced by the cache

    def test_rate_limit_backs_off_then_sends_nothing(self):
        net = FakeNet(http_error(429, headers={"Retry-After": "7"})); c = self.client(net, retries=1)
        r = c.get("/tiingo/daily/a")
        self.assertEqual(r.status, "rate_limited"); self.assertEqual(len(net.requests), 2); self.assertEqual(self.sleeps, [7.0])
        r = c.get("/tiingo/daily/b")
        self.assertEqual(r.status, "rate_limited"); self.assertIn("backing off", r.detail); self.assertEqual(len(net.requests), 2)   # nothing sent
        self.clock.t += 8
        net.answers = [dict(ticker="b")]
        self.assertEqual(c.get("/tiingo/daily/b").status, "ok")                       # after the Retry-After

    def test_local_limits(self):
        net = FakeNet(dict(ok=1)); c = self.client(net, limits=dict(per_hour=2, per_day=3))
        self.assertEqual([c.get(f"/tiingo/daily/t{i}").status for i in range(3)], ["ok", "ok", "rate_limited"])
        self.assertEqual(len(net.requests), 2)
        self.clock.t += 3601
        self.assertEqual(c.get("/tiingo/daily/t3").status, "ok")                     # the third of the day
        self.assertEqual(c.get("/tiingo/daily/t4").status, "rate_limited")           # per_day reached
        self.assertEqual(tiingo.default_limits(), dict(per_hour=50, per_day=1000))

    def test_key_is_never_written_or_shown(self):
        c = self.client(FakeNet(PRICES)); c.prices("axti", "2026-12-01")
        self.assertNotIn("SECRETKEY123", repr(c))
        files = [os.path.join(self.d, f) for f in os.listdir(self.d)]
        self.assertTrue(files)
        for p in files:
            with open(p) as fh: self.assertNotIn("SECRETKEY123", fh.read())

    def test_statements_as_reported_keep_the_date_unused(self):
        rows = [dict(date="2026-09-30", year=2026, quarter=3, statementData=dict(balanceSheet=[dict(dataCode="debt", value=5.0)], overview=[],
                                                                                 incomeStatement=[dict(dataCode="revenue", value=9.0)], cashFlow=[]))]
        r = self.client(FakeNet(rows)).statements("axti", "2026-01-01")
        self.assertEqual(r.data[0]["date"], "2026-09-30"); self.assertEqual(r.data[0]["statements"]["balanceSheet"], {"debt": 5.0})
        self.assertIn("not used for point-in-time", r.data[0]["date_meaning"])

    def test_crosscheck_flags_more_than_ten_percent(self):
        self.assertTrue(tiingo.crosscheck(100.0, 111.0)["flag"]); self.assertFalse(tiingo.crosscheck(100.0, 109.0)["flag"])
        self.assertIsNone(tiingo.crosscheck(None, 5.0)["flag"]); self.assertIsNone(tiingo.crosscheck(100.0, None)["flag"])

class TestTiingoProvider(unittest.TestCase):
    def provider(self, answer):
        d = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, d)
        net = FakeNet(answer)
        return MD.TiingoProvider(client=tiingo.Client(token="k", cache_dir=d, opener=net, clock=Clock(), sleep=lambda s: None))

    def test_history_and_status(self):
        p = self.provider(PRICES)
        self.assertEqual(p.history("AXTI", "2026-12-01")[1]["split"], 5.0)
        self.assertEqual(p.status["AXTI"]["prices"], "ok")
        self.assertTrue(p.licensed and p.gives_splits)

    def test_unknown_ticker_is_empty_and_others_raise_with_status(self):
        self.assertEqual(self.provider(http_error(404)).history("zzz", "2026-01-01"), [])
        p = self.provider(http_error(401))
        with self.assertRaises(MD.ProviderError) as cm: p.history("axti", "2026-01-01")
        self.assertEqual(cm.exception.status, "no_key"); self.assertEqual(p.status["AXTI"]["prices"], "no_key")
        p = self.provider(http_error(403, b"request blocked: no rule allows host"))
        with self.assertRaises(MD.ProviderError) as cm: p.fundamentals_daily("axti", "2026-01-01")
        self.assertEqual(cm.exception.status, "blocked")

    def test_csv_typed_quote_is_not_licensed_but_history_is(self):
        d = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, d)
        with open(os.path.join(d, "quotes.csv"), "w") as fh: fh.write("ticker,price,date,adv_usd_30d,market_cap,source\nABC,12.5,2026-12-01,,,typed\n")
        p = MD.CSVProvider(path=os.path.join(d, "quotes.csv"))
        self.assertFalse(p.quotes(["ABC"])["ABC"]["licensed"]); self.assertTrue(p.licensed)

# ---------------------------------------------------------------------------------------------------- licensing
class TestLicensing(unittest.TestCase):
    def test_public_view_drops_licensed_keeps_note_and_the_rest(self):
        rec = dict(date="2026-12-01", revenue_ttm=5, price=SENT_PRICE, market_cap=1e9, nested=dict(items=[dict(a=1, ev=2.0, licensed=["ev"])]))
        licensing.tag(rec, ["price", "market_cap", "absent"])
        pub = licensing.public_view(rec)
        self.assertEqual(pub, dict(date="2026-12-01", revenue_ttm=5, nested=dict(items=[dict(a=1, withheld="price data private")]), withheld="price data private"))
        self.assertEqual(rec["price"], SENT_PRICE)                                     # the original is untouched

    def test_public_text_replaces_a_licensed_reason(self):
        rec = dict(why="12x on $9M", why_public="price data private; earnings x", licensed=["why"])
        self.assertEqual(licensing.public_view(rec)["why"], "price data private; earnings x")
        self.assertNotIn("why_public", licensing.public_view(rec))

    def test_a_record_without_tags_is_unchanged(self):
        rec = dict(a=[1, dict(b=2)], c=None)
        self.assertEqual(licensing.public_view(rec), rec); self.assertFalse(licensing.has_licensed(rec))

# ---------------------------------------------------------------------------------------------------- point in time
def facts_with_restatement():
    f = {"us-gaap": {"Revenues": {"units": {"USD": [dict(start="2024-01-01", end="2024-12-31", val=100e6, filed="2025-03-01"),
                                                    dict(start="2024-01-01", end="2024-12-31", val=60e6, filed="2026-08-01")]}}},
         "dei": {"EntityCommonStockSharesOutstanding": {"units": {"shares": [dict(end="2025-02-20", val=10e6, filed="2025-03-01", accn="a1"),
                                                                              dict(end="2026-05-05", val=12e6, filed="2026-05-10", accn="a2"),
                                                                              dict(end="2026-05-05", val=3e6, filed="2026-05-10", accn="a2")]}}}}
    return f

class TestPointInTime(unittest.TestCase):
    def test_restatement_filed_later_is_not_seen(self):
        f = facts_with_restatement()
        self.assertEqual(fundamentals_as_of(f, "2026-01-01")["revenue_ttm"], 100e6)
        self.assertEqual(fundamentals_as_of(f, "2026-07-31")["revenue_ttm"], 100e6)
        late = fundamentals_as_of(f, "2026-08-01")
        self.assertEqual(late["revenue_ttm"], 60e6); self.assertTrue(late["revenue_restated"])
        self.assertEqual(fundamentals(f)["revenue_ttm"], 60e6)                          # today's view = the latest filing

    def test_shares_from_the_latest_cover_page_filed_by_the_date(self):
        f = facts_with_restatement()
        self.assertIsNone(fundamentals_as_of(f, "2025-02-28")["shares"])               # nothing filed yet
        a = fundamentals_as_of(f, "2026-05-09"); self.assertEqual((a["shares"], a["shares_date"], a["shares_filed"]), (10e6, "2025-02-20", "2025-03-01"))
        b = fundamentals_as_of(f, "2026-05-10")
        self.assertEqual((b["shares"], b["shares_filed"], b["share_classes"]), (15e6, "2026-05-10", 2))   # share classes of one filing summed
        self.assertEqual(b["as_of"], "2026-05-10"); self.assertEqual(b["latest_filing_seen"], "2026-05-10")

    def test_facts_as_of_does_not_modify_or_include_unfiled_rows(self):
        f = facts_with_restatement(); f["us-gaap"]["Revenues"]["units"]["USD"].append(dict(start="2025-01-01", end="2025-03-31", val=1))   # no filing date
        g = facts_as_of(f, "2027-01-01")
        self.assertEqual(len(g["us-gaap"]["Revenues"]["units"]["USD"]), 2); self.assertEqual(len(f["us-gaap"]["Revenues"]["units"]["USD"]), 3)

    def test_broadwind_recast_filed_in_august_2026_is_invisible_before(self):
        F = bwen_facts()
        key = lambda d: {(r["start"], r["end"]): r["val"] for r in _rows(facts_as_of(F, d), REV_TAGS)}[("2025-04-01", "2025-06-30")]
        self.assertEqual(key("2026-08-10"), 39235000)       # as originally reported (10-Q filed 2025-08-12)
        self.assertEqual(key("2026-08-11"), 14520000)       # the 10-Q filed 2026-08-11 re-presents the wind business as discontinued
        a, b = fundamentals_as_of(F, "2026-08-10"), fundamentals_as_of(F, "2026-08-11")
        self.assertEqual(a["revenue_q_end"], "2026-03-31"); self.assertEqual(b["revenue_q_end"], "2026-06-30")
        self.assertAlmostEqual(b["revenue_q_yoy"], 24303000 / 14520000 - 1)
        self.assertEqual(b["shares_filed"], "2026-08-11")

# ---------------------------------------------------------------------------------------------------- market cap series
def counts_facts(counts, extra=None):
    f = {"us-gaap": {}, "dei": {"EntityCommonStockSharesOutstanding": {"units": {"shares": [dict(end=e, val=v, filed=fl, accn=f"a{i}") for i, (e, v, fl) in enumerate(counts)]}}}}
    f["us-gaap"].update(extra or {})
    return f

def px_rows(start, end, close, splits=None):
    rows = daily(start, end, close)
    for r in rows:
        if r["date"] in (splits or {}): r["split"] = splits[r["date"]]
    return rows

class TestMarketCapSeries(unittest.TestCase):
    def series(self, f, prices, **kw): return {r["date"]: r for r in H.market_cap_series(f, prices, **kw)}

    def test_each_date_uses_the_count_known_then_and_split_factors(self):
        f = counts_facts([("2025-01-31", 10e6, "2025-02-10"), ("2025-05-05", 20e6, "2025-05-12")])
        prices = px_rows("2025-02-01", "2025-06-01", lambda d: 10.0 if d < D("2025-03-03") else 5.0, {"2025-03-03": 2.0})
        s = self.series(f, prices, splits_given=True)
        self.assertEqual(s["2025-02-05"]["flags"], ["no_count"]); self.assertIsNone(s["2025-02-05"]["market_cap"])       # count filed 02-10
        self.assertEqual(s["2025-02-20"]["market_cap"], 10e6 * 10.0)
        self.assertEqual(s["2025-03-05"]["shares"], 20e6); self.assertEqual(s["2025-03-05"]["market_cap"], 20e6 * 5.0)   # split after the count date
        self.assertIn("split_adjusted", s["2025-03-05"]["flags"])
        self.assertEqual(s["2025-05-11"]["shares"], 20e6)                           # the new 20M count (post-split basis) is not yet filed: 10M x 2
        self.assertEqual(s["2025-05-13"]["shares"], 20e6); self.assertNotIn("split_adjusted", s["2025-05-13"]["flags"])
        for r in s.values():                                                         # never a count that was not filed yet
            if r["count_filed"] if "count_filed" in r else None: self.assertLessEqual(r["count_filed"], r["date"]); self.assertLessEqual(r["count_date"], r["date"])

    def test_today_share_count_is_not_applied_to_old_prices(self):
        f = counts_facts([("2025-01-31", 10e6, "2025-02-10"), ("2026-01-31", 40e6, "2026-02-10")])      # a big issuance later
        s = self.series(f, px_rows("2025-03-01", "2026-03-01", 10.0), splits_given=True)
        self.assertEqual(s["2025-06-01"]["market_cap"], 100e6); self.assertEqual(s["2026-03-01"]["market_cap"], 400e6)

    def test_count_dated_before_a_split_but_filed_after_it_is_not_comparable(self):
        f = counts_facts([("2025-01-31", 10e6, "2025-02-20")])
        s = self.series(f, px_rows("2025-02-15", "2025-03-10", 10.0, {"2025-02-18": 2.0}), splits_given=True)
        r = s["2025-03-01"]
        self.assertIn("basis_uncertain", r["flags"]); self.assertFalse(r["comparable"]); self.assertEqual(r["shares"], 20e6)

    def test_clean_ratio_jump_without_provider_factors_is_a_flag_not_an_adjustment(self):
        f = counts_facts([("2024-10-31", 100e6, "2024-11-10"), ("2025-01-31", 100e6, "2025-02-10"), ("2025-04-30", 10e6, "2025-05-10"), ("2025-07-31", 10.1e6, "2025-08-10")])
        prices = px_rows("2025-01-01", "2025-08-20", 5.0)
        s = self.series(f, prices, splits_given=False)
        self.assertEqual(s["2025-01-15"]["market_cap"], 500e6)                      # before the jump: comparable
        self.assertEqual(s["2025-05-01"]["flags"], ["possible_split"]); self.assertIsNone(s["2025-05-01"]["market_cap"]); self.assertFalse(s["2025-05-01"]["comparable"])
        self.assertIsNotNone(s["2025-05-15"]["market_cap"])                          # the later count is on the new basis, filed
        self.assertIsNotNone(self.series(f, prices, splits_given=True)["2025-05-01"]["market_cap"])   # the provider reports factors: a real change

    def test_fully_diluted_adds_reported_instruments_by_issue_date(self):
        us = lambda tag, unit, end, val, filed: {tag: {"units": {unit: [dict(end=end, val=val, filed=filed)]}}}
        extra = {}
        extra.update(us("ClassOfWarrantOrRightOutstanding", "shares", "2025-03-31", 2e6, "2025-05-10"))
        extra.update(us("ClassOfWarrantOrRightExercisePriceOfWarrantsOrRights1", "USD/shares", "2025-03-31", 5.0, "2025-05-10"))
        extra.update(us("DebtInstrumentConvertibleNumberOfEquityInstruments1", "shares", "2025-03-31", 1e6, "2025-05-10"))
        extra.update(us("DebtInstrumentConvertibleConversionPrice1", "USD/shares", "2025-03-31", 20.0, "2025-05-10"))
        f = counts_facts([("2025-01-31", 10e6, "2025-02-10")], extra)
        cust = [dict(id="X", date="2025-06-01", dilutive=True, conversion_amount_usd=20e6)]
        s = self.series(f, px_rows("2025-04-01", "2025-07-01", 10.0), splits_given=True, customer=cust)
        self.assertEqual(s["2025-04-15"]["fd_shares"], 10e6)                          # warrants not filed yet, customer warrant not issued
        r = s["2025-05-15"]
        self.assertAlmostEqual(r["fd_parts"]["warrants"], 1e6)                       # treasury stock method: 2M x (1 - 5/10)
        self.assertEqual(r["fd_parts"]["convertible"], 0)                            # conversion price 20 is above the close of 10
        self.assertEqual(r["fd_parts"]["customer"], 0)                               # the customer note is issued 2025-06-01
        self.assertAlmostEqual(r["fd_shares"], 11e6)
        self.assertAlmostEqual(s["2025-06-15"]["fd_parts"]["customer"], 2e6)         # from its issue date: $20M at $10 x 10M shares market cap
        self.assertIn("options", s["2025-06-15"]["fd_not_reported"])                 # not reported: not counted, not guessed

    def test_customer_warrant_already_in_the_filers_warrant_count_is_not_added_twice(self):
        extra = {"ClassOfWarrantOrRightOutstanding": {"units": {"shares": [dict(end="2025-03-31", val=1.5e6, filed="2025-05-10")]}}}
        s = self.series(counts_facts([("2025-01-31", 10e6, "2025-02-10")], extra), px_rows("2025-06-01", "2025-06-10", 10.0), splits_given=True,
                        customer=[dict(date="2025-04-01", dilutive=True, warrant_shares=1e6)])
        r = s["2025-06-05"]
        self.assertIn("warrants_gross", r["flags"]); self.assertEqual(r["fd_parts"]["warrants"], 1.5e6); self.assertEqual(r["fd_parts"]["customer"], 0)

    def test_valuation_series_is_compact_columns(self):
        c = Company(years=(2024, 2025))
        v = H.valuation(c.f, daily("2024-01-01", "2026-03-10", 10.0), series=True)
        self.assertEqual(sorted(v["series"])[:3], ["close", "date", "fd_market_cap"]); self.assertEqual(len(v["series"]["date"]), len(v["series"]["market_cap"]))

# ---------------------------------------------------------------------------------------------------- structural
def bwen_facts(): return load(os.path.join(FX, "companyfacts_trimmed.json"))["facts"]
def bwen_sub(): return load(os.path.join(FX, "submissions_recent.json"))
def bwen_doc(url):
    m = re.search(r"/(\d{18})/", url)
    p = os.path.join(FX, "docs", f"{m.group(1)}.txt") if m else ""
    if not (p and os.path.exists(p)): return b""
    with open(p, "rb") as fh: return fh.read()

class TestBroadwind(unittest.TestCase):
    """BWEN (CIK 0001120370), live SEC data of 2026-12-04 saved as fixtures. The wind tower business: the Manitowoc, Wisconsin
    facility was sold on 2025-09-08 (8-K filed 2025-09-10), the Abilene, Texas facility on 2026-04-30 (8-K filed 2026-05-06), leaving
    the wind market; the 10-Q filed 2026-08-11 re-presents earlier quarters without it (second quarter 2025 revenue $39.2M to $14.5M)."""
    @classmethod
    def setUpClass(cls):
        cls.built = ST.build(bwen_facts(), bwen_sub(), "0001120370", since="2024-01-01", fetch_doc=bwen_doc, today="2026-12-04")
        cls.ev = cls.built["events"]
    def of(self, kind, date): return next(e for e in self.ev if e["kind"] == kind and e["date"] == date)

    def test_the_wind_tower_sales_are_divestitures_with_evidence(self):
        m = self.of("divestiture", "2025-09-08"); a = self.of("divestiture", "2026-04-30")
        self.assertEqual((m["filed"], a["filed"]), ("2025-09-10", "2026-05-06"))
        self.assertIn("000143774925028776", m["evidence_url"]); self.assertIn("000143774926014971", a["evidence_url"])
        self.assertIn("13.5", m["detail"])                                          # consideration of about $13.5M
        self.assertEqual((m["breaks"], a["breaks"]), ("all", "all"))
        self.assertGreaterEqual(m["materiality"], ST.MATERIAL)

    def test_the_recast_quantifies_what_was_sold(self):
        e = self.of("discontinued_operation", "2026-08-11")
        self.assertEqual(e["breaks"], "all"); self.assertEqual(e["materiality_basis"], "revenue")
        self.assertAlmostEqual(e["materiality"], 1 - (14520000 + 15048000) / (39235000 + 44239000), places=4)      # about 65% of revenue

    def test_the_2026_acquisition_is_read_as_an_acquisition(self):
        e = self.of("acquisition", "2026-10-30"); self.assertEqual(e["filed"], "2026-11-02"); self.assertEqual(e["breaks"], "all")

    def test_comparable_window_starts_after_the_latest_break_and_respects_as_of(self):
        self.assertEqual(ST.comparable_since(self.ev), "2026-10-30")
        self.assertEqual(ST.comparable_since(self.ev, as_of="2026-10-31"), "2026-08-11")      # the acquisition was not yet filed
        self.assertEqual(ST.comparable_since(self.ev, as_of="2026-05-10"), "2026-04-30")
        self.assertEqual(ST.comparable_since(self.ev, as_of="2025-09-09"), None)              # the first sale not yet filed
        self.assertEqual(self.built["checked"]["submissions"], True)

    def test_form_15_of_2014_is_a_class_of_securities_not_a_delisting(self):
        b = ST.build(bwen_facts(), bwen_sub(), "0001120370", since="2011-01-01", fetch_doc=bwen_doc, today="2026-12-04")["events"]
        d = next(e for e in b if e["kind"] == "delisting"); self.assertEqual((d["date"], d["breaks"]), ("2014-05-01", "none"))
        r = [e for e in b if e["kind"] == "reverse_split"]
        self.assertEqual(len(r), 1); self.assertEqual(r[0]["date"], "2012-08-22"); self.assertFalse(r[0]["confirmed"]); self.assertEqual(r[0]["ratio"], 0.1)

    def test_direction_of_item_2_01(self):
        t = lambda n: ST.item_text(ST.doc_text(bwen_doc, f"https://x/{n}/d.htm"), "2.01")
        self.assertEqual(ST.direction(t("000143774925028776")), "divestiture")
        self.assertEqual(ST.direction(t("000143774926014971")), "divestiture")
        self.assertEqual(ST.direction(t("000143774926034471")), "acquisition")

class TestStructuralRules(unittest.TestCase):
    def test_unknown_size_is_a_possible_break_not_a_choice(self):
        sub = dict(cik="0000000009", filings=dict(recent=dict(form=["8-K"], filingDate=["2026-06-01"], reportDate=["2026-05-29"], items=["5.01,9.01"],
                                                             primaryDocument=["x.htm"], accessionNumber=["0000000009-26-000001"])))
        ev = ST.build({}, sub, "0000000009", since="2025-01-01", fetch_doc=lambda u: b"", today="2026-12-04")["events"]
        self.assertEqual([e["kind"] for e in ev], ["change_in_control"])
        self.assertEqual((ev[0]["breaks"], ev[0]["materiality"]), ("unknown", None)); self.assertTrue(ev[0]["materiality_reason"])
        self.assertIsNone(ST.comparable_since(ev)); self.assertEqual(ST.possible_breaks(ev), ev)

    def test_a_2_01_filing_that_does_not_say_which_way_is_unknown(self):
        sub = dict(cik="9", filings=dict(recent=dict(form=["8-K"], filingDate=["2026-06-01"], items=["2.01"], primaryDocument=["x.htm"], accessionNumber=["0000000009-26-000002"])))
        e = ST.build({}, sub, "9", since="2025-01-01", fetch_doc=lambda u: b"<p>Item 2.01 Completion of Acquisition or Disposition of Assets. See Item 1.01.</p>", today="2026-12-04")["events"][0]
        self.assertEqual((e["kind"], e["breaks"]), ("acquisition_or_divestiture", "unknown"))

    def test_bankruptcy_and_delisting(self):
        sub = dict(cik="9", filings=dict(recent=dict(form=["8-K", "25"], filingDate=["2026-03-01", "2026-04-01"], items=["1.03", ""],
                                                     primaryDocument=["a.htm", "b.htm"], accessionNumber=["0000000009-26-000003", "0000000009-26-000004"])))
        ev = {e["kind"]: e for e in ST.build({}, sub, "9", since="2025-01-01", fetch_doc=lambda u: b"", today="2026-12-04")["events"]}
        self.assertEqual((ev["bankruptcy"]["breaks"], ev["delisting"]["breaks"]), ("all", "all")); self.assertEqual(ST.comparable_since(list(ev.values())), "2026-04-01")

    def test_share_count_changes_of_25_percent_in_12_months(self):
        f = counts_facts([("2025-01-31", 10e6, "2025-02-10"), ("2025-04-30", 11e6, "2025-05-10"), ("2025-07-31", 13e6, "2025-08-10"), ("2025-10-31", 16e6, "2025-11-10"),
                          ("2026-10-31", 7e6, "2026-11-10")])
        ev = ST.build(f, None, "9", splits_given=True, since="2025-01-01", today="2026-12-04")["events"]
        kinds = [(e["kind"], e["date"], e["breaks"]) for e in ev]
        self.assertEqual(kinds, [("major_dilution", "2025-07-31", "per_share"), ("major_dilution", "2026-10-31", "per_share")])
        self.assertAlmostEqual(ev[0]["share_change"], 0.3); self.assertLess(ev[1]["share_change"], 0)    # the second is a buyback
        self.assertIsNone(ST.comparable_since(ev))                                    # not a break for multiples: shares are tracked per date
        self.assertEqual(ST.comparable_since(ev, scope="per_share"), "2026-10-31")

    def test_provider_split_is_confirmed_and_clean_jump_without_factor_is_a_flag(self):
        f = counts_facts([("2025-01-31", 10e6, "2025-02-10"), ("2025-04-30", 20e6, "2025-05-10")])
        prices = px_rows("2025-03-01", "2025-04-10", 10.0, {"2025-03-20": 2.0})
        ev = ST.build(f, None, "9", prices, splits_given=True, since="2025-01-01", today="2026-12-04")["events"]
        self.assertEqual([(e["kind"], e["date"], e["confirmed"], e["breaks"]) for e in ev], [("split", "2025-03-20", True, "per_share")])
        self.assertIsNone(ST.comparable_since(ev))                                    # confirmed: shares are put on one basis
        flag = ST.build(f, None, "9", [], splits_given=False, since="2025-01-01", today="2026-12-04")["events"]
        self.assertEqual([(e["kind"], e["confirmed"]) for e in flag], [("split", False)])
        self.assertEqual(ST.comparable_since(flag), "2025-04-30")                     # unconfirmed: history before it is not comparable
        none = ST.build(f, None, "9", [], splits_given=True, since="2025-01-01", today="2026-12-04")["events"]
        self.assertEqual([e["kind"] for e in none], ["major_dilution"])               # the provider reports factors and gave none: real issuance

    def test_xbrl_business_combination_size_over_assets(self):
        us = {"PaymentsToAcquireBusinessesNetOfCashAcquired": {"units": {"USD": [dict(start="2025-01-01", end="2025-06-30", val=30e6, filed="2025-08-01", accn="0000000009-25-000007"),
                                                                                  dict(start="2025-01-01", end="2025-12-31", val=30e6, filed="2026-03-01", accn="0000000009-26-000001")]}},
              "Assets": {"units": {"USD": [dict(end="2025-03-31", val=200e6, filed="2025-05-01"), dict(end="2025-06-30", val=250e6, filed="2025-08-01")]}}}
        b = ST.build(dict(counts_facts([("2025-01-31", 10e6, "2025-02-10")]), **{"us-gaap": us}), None, "9", splits_given=True, since="2025-01-01", today="2026-12-04")
        self.assertTrue(any("submissions not available" in n for n in b["notes"]))      # 8-K items and delisting forms were not checked, and it says so
        ev = b["events"]
        self.assertEqual([(e["kind"], e["date"], e["breaks"]) for e in ev], [("acquisition", "2025-06-30", "all")])   # 30 / 200 (assets at the previous quarter end) = 15%
        self.assertAlmostEqual(ev[0]["materiality"], 0.15)

# ---------------------------------------------------------------------------------------------------- history over the window
def company_prices():
    f = Company(years=(2021, 2022, 2023, 2024, 2025), debt=0).f
    return f, daily("2021-01-01", "2026-03-10", lambda d: 20.0 if d < D("2023-01-01") else 5.0)

def ev_(date, kind="divestiture", breaks="all", mat=0.5, filed=None):
    return dict(date=date, filed=filed or date, kind=kind, materiality=mat, materiality_basis="revenue" if mat else None, breaks=breaks,
                evidence_url="https://www.sec.gov/x", source="8-K item 2.01", confirmed=None)

class TestValuationOverTheComparableWindow(unittest.TestCase):
    def test_percentile_over_the_window_and_the_full_figure_marked_not_comparable(self):
        f, prices = company_prices()
        n = H.valuation(f, prices, events=[ev_("2023-06-15")])["now"]
        full = H.valuation(f, prices, events=[])["now"]
        self.assertEqual(full["ev_revenue_pct"], n["ev_revenue_pct_full"])            # the unfiltered figure is the full-window one
        self.assertNotEqual(n["ev_revenue_pct"], n["ev_revenue_pct_full"])
        self.assertEqual(n["ev_revenue_pct"], 100)                                    # at 5.0 since 2023: as high as any comparable quarter
        self.assertLess(n["ev_revenue_pct_full"], 100)
        w = n["pct_window"]
        self.assertTrue(w["ok"]); self.assertFalse(w["full_window_comparable"]); self.assertIn("divestiture 2023-06-15", w["full_window_reason"])
        self.assertEqual(n["structural"]["comparable_since"], "2023-06-15"); self.assertEqual(n["structural"]["breaks"], ["divestiture 2023-06-15 (about 50% of revenue)"])

    def test_less_than_two_years_of_comparable_history_is_unknown(self):
        f, prices = company_prices()
        v = H.valuation(f, prices, events=[ev_("2024-06-15")])
        n = v["now"]
        self.assertIsNone(n["ev_revenue_pct"]); self.assertIsNotNone(n["ev_revenue_pct_full"])
        self.assertIn("less than two years of comparable history", n["pct_window"]["reason"])
        self.assertFalse(next(h for h in v["history"] if h["date"] == "2024-03-31")["comparable"])
        self.assertTrue(next(h for h in v["history"] if h["date"] == "2024-09-30")["comparable"])

    def test_possible_break_is_flagged_not_decided(self):
        f, prices = company_prices()
        n = H.valuation(f, prices, events=[ev_("2025-01-10", "acquisition_or_divestiture", "unknown", None)])["now"]
        self.assertEqual(n["structural"]["possible_breaks"], ["acquisition or divestiture 2025-01-10 (size unknown)"])
        self.assertIsNone(n["structural"]["comparable_since"]); self.assertIsNotNone(n["ev_revenue_pct"])

    def test_not_checked_keeps_the_old_rule_and_says_so(self):
        f, prices = company_prices()
        n = H.valuation(f, prices)["now"]
        self.assertFalse(n["pct_window"]["structural_checked"]); self.assertIsNotNone(n["ev_revenue_pct"])

    def test_a_break_filed_after_a_backtest_date_is_not_known_then(self):
        evs = [ev_("2023-06-15", filed="2023-06-20")]
        self.assertIsNone(ST.comparable_since(evs, as_of="2023-06-19")); self.assertEqual(ST.comparable_since(evs, as_of="2023-06-20"), "2023-06-15")

# ---------------------------------------------------------------------------------------------------- score
HISTORY = dict(ev_revenue=2.0, ev_ebitda=9.0, ev_revenue_pct=10, ev_ebitda_pct=30, ev_revenue_pct_full=90,
               pct_window=dict(structural_checked=True, start="2024-01-10", ok=True, full_window_comparable=False,
                               full_window_reason="history before 2024-01-10 is not comparable: divestiture 2024-01-10 (about 40% of revenue)"),
               structural=dict(checked=True, comparable_since="2024-01-10", breaks=["divestiture 2024-01-10 (about 40% of revenue)"],
                               possible_breaks=["acquisition 2026-10-30 (size unknown)"]))

class TestValuationScore(unittest.TestCase):
    f = dict(OPCO, net_income_ttm=10e6, **pretax(12.66e6))
    m = dict(market_cap=100e6, price_date="2026-12-01")

    def test_without_history_the_criterion_is_unchanged(self):
        p, why = S.valuation(ctx(f=self.f, m=self.m)); self.assertEqual(p, 30); self.assertNotIn("percentile", why)

    def test_comparable_percentile_enters_and_the_reason_names_the_breaks(self):
        p, why = S.valuation(ctx(f=self.f, m=self.m, v=HISTORY))
        self.assertEqual(p, 30)                                                       # 0.8 x 30 + 0.2 x 30 (20th percentile or cheaper)
        self.assertIn("structural break: divestiture 2024-01-10 (about 40% of revenue)", why)
        self.assertIn("history before 2024-01-10 is not comparable", why)
        self.assertIn("possible structural break, size unknown: acquisition 2026-10-30", why)
        self.assertIn("10/30th percentile", why); self.assertIn("full-window percentile 90th shown for reference, not comparable", why)
        pricey = dict(HISTORY, ev_revenue_pct=90, ev_ebitda_pct=90)
        self.assertEqual(S.valuation(ctx(f=self.f, m=self.m, v=pricey))[0], round(0.8 * 30 + 0.2 * 4))

    def test_less_than_two_years_leaves_the_percentile_part_unknown_not_scored(self):
        v = dict(HISTORY, ev_revenue_pct=None, ev_ebitda_pct=None, ev_revenue_pct_full=50,
                 pct_window=dict(structural_checked=True, start="2026-10-30", ok=False, full_window_comparable=False, reason="less than two years of comparable history (0.1 years since acquisition 2026-10-30 (size unknown))",
                                 full_window_reason="x"))
        p, why = S.valuation(ctx(f=self.f, m=self.m, v=v))
        self.assertEqual(p, 30)                                                       # the earnings multiple alone, as before
        self.assertIn("percentile part not scored: less than two years of comparable history", why)

    def test_not_checked_is_said(self):
        v = dict(ev_revenue=2.0, ev_revenue_pct=40, pct_window=dict(structural_checked=False, reason="x"), structural=dict(checked=False))
        self.assertIn("structural changes not checked", S.valuation(ctx(f=self.f, m=self.m, v=v))[1])

# ---------------------------------------------------------------------------------------------------- licensed values never reach tracked files
class LicensedProvider:
    """A licensed provider answering with sentinel numbers (and Tiingo-like fundamentals for the cross-check)."""
    name, licensed, gives_splits = "lic", True, True
    def __init__(self): self.status, self.fundamentals_blocked = {}, None
    def history(self, t, start): return [dict(date=r["date"], close=SENT_PRICE, volume=SENT_VOL) for r in daily("2024-06-01", "2026-03-10", 1)]
    def fundamentals_daily(self, t, start): return [dict(date="2026-03-10", marketCap=SENT_TIINGO_MCAP, enterpriseVal=SENT_TIINGO_EV)]

def make_sector(tmp, typed_market_cap=None, label="csv:research/market_data/quotes.csv (typed)"):
    """A throwaway sector; typed_market_cap is a cap from the public quotes.csv, labelled as CSVProvider labels a typed row
    (label=None: a cap with no label at all)."""
    data = os.path.join(tmp, "sectors", "t", "data"); site = os.path.join(tmp, "sectors", "t", "site")
    os.makedirs(data); os.makedirs(site); os.makedirs(os.path.join(tmp, "research", "scores"))
    fund = dict(OPCO, net_income_ttm=10e6, **pretax(12.66e6), shares_date="2026-03-01")
    m = dict(market_cap=typed_market_cap, price_date="2026-03-01", **({"market_source": label} if label else {}))
    co = dict(cik="0000000001", name="Sentinel Co", tickers=["TTT"], fundamentals=fund, metrics=m if typed_market_cap else {})
    dump(dict(companies=[co]), os.path.join(data, "discovered.json")); dump(dict(relationships=[]), os.path.join(data, "relationships.json"))
    with open(os.path.join(site, "index.html"), "w") as fh: fh.write("<html></html>")
    dump(dict(old=True), os.path.join(site, "scores.json"))

def tree_text(root, skip=("private",)):
    out = {}
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if not (os.path.relpath(os.path.join(d, x), root) in skip)]
        for fn in files:
            with open(os.path.join(d, fn), errors="ignore") as fh: out[os.path.relpath(os.path.join(d, fn), root)] = fh.read()
    return out

class TestLicensedValuesStayOutOfTrackedFiles(unittest.TestCase):
    SENTINELS = [str(SENT_PRICE), str(SENT_VOL), "987654321", "555444333", "77777700000"]   # price, volume, Tiingo cap and EV, our cap (10M shares x price)

    def run_pipeline(self, private):
        tmp = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, tmp)
        make_sector(tmp)
        facts = Company(years=(2024, 2025), debt=0).f
        with mock.patch.object(config, "ROOT", tmp), mock.patch.object(H.market_data, "get", return_value=LicensedProvider()), \
             mock.patch.object(H, "fetch", side_effect=lambda url: json.dumps({"facts": facts}).encode() if "companyfacts" in url else b""), mock.patch("sys.stderr"):
            H.main(["--sector", "t", "--provider", "lic"] + (["--private"] if private else []))
            S.main("t", ["TTT"], private=private)
        return tmp

    def test_public_writers_hold_no_sentinel_and_private_output_holds_them(self):
        tmp = self.run_pipeline(private=True)
        tracked = tree_text(tmp)
        self.assertTrue({"sectors/t/data/valuation.json", "research/scores/t.json", "research/scores/t.md", "sectors/t/site/scores.json"} <= set(tracked))
        for name, text in tracked.items():
            for s in self.SENTINELS: self.assertNotIn(s, text, f"{s} leaked into {name}")
        self.assertIn("price data private", tracked["research/scores/t.md"]); self.assertIn("price data private", tracked["sectors/t/site/scores.json"])
        val = json.loads(tracked["sectors/t/data/valuation.json"])["TTT"]
        self.assertEqual(val["now"]["withheld"], "price data private"); self.assertNotIn("market_cap", val["now"]); self.assertNotIn("series", val)
        self.assertIn("revenue_ttm", val["now"]); self.assertTrue(val["history"][-1]["revenue_ttm"])      # what comes from SEC filings stays
        self.assertNotIn("crosscheck_flag", val["now"])                                                  # derived from a licensed provider field: private too
        # the private copies hold the full numbers
        private = tree_text(os.path.join(tmp, "private"), skip=())
        self.assertIn(str(SENT_PRICE), private["sectors/t/data/valuation.json"]); self.assertIn("987654321", private["sectors/t/data/valuation.json"])
        self.assertIn("77777700000", private["sectors/t/data/valuation.json"]); self.assertIn("77777700000", private["sectors/t/site/scores.json"])
        self.assertIn("77,778M", private["research/scores/t.md"]); self.assertIn("<html>", private["sectors/t/site/index.html"])     # page files copied
        self.assertTrue(json.loads(private["sectors/t/data/valuation.json"])["TTT"]["now"]["crosscheck_flag"])   # 987M vs our 77.8B: flagged
        pub_scores = json.loads(tracked["sectors/t/site/scores.json"])["companies"][0]
        self.assertIsNone(pub_scores.get("market_cap"))
        self.assertIsNone(pub_scores["parts"]["valuation"]["points"]); self.assertIn("valuation", pub_scores["scores"]["investment"]["unknown"])   # computed from a price: unassessed in public
        self.assertNotIn(pub_scores["situation"], ("candidate", "exceptional business, priced in", "cheap, no moat"))   # no price verdict without a public price
        pri = json.loads(private["sectors/t/site/scores.json"])["companies"][0]; self.assertIsNotNone(pri["parts"]["valuation"]["points"])

    def test_without_private_nothing_licensed_is_written_anywhere(self):
        tmp = self.run_pipeline(private=False)
        for name, text in tree_text(tmp, skip=()).items():
            for s in self.SENTINELS: self.assertNotIn(s, text, f"{s} written to {name}")
        self.assertFalse(os.path.exists(os.path.join(tmp, "private")))

    def test_a_typed_quote_is_not_licensed_and_stays_public(self):
        tmp = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, tmp)
        make_sector(tmp, typed_market_cap=123450000.0)
        with mock.patch.object(config, "ROOT", tmp), mock.patch("sys.stderr"): S.main("t", ["TTT"])
        row_ = json.loads(tree_text(tmp)["sectors/t/site/scores.json"])["companies"][0]
        self.assertEqual(row_["market_cap"], 123450000.0); self.assertNotIn("withheld", row_)

    def test_a_cap_with_no_public_label_is_withheld_with_its_valuation(self):
        # no label at all is not a public source (scrub withholds such a cap), so the scores withhold it and its multiple too
        for label in (None, "user-supplied (stockanalysis.com)"):
            tmp = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, tmp)
            make_sector(tmp, typed_market_cap=123450000.0, label=label)
            with mock.patch.object(config, "ROOT", tmp), mock.patch("sys.stderr"): S.main("t", ["TTT"])
            tree = tree_text(tmp)
            row_ = json.loads(tree["sectors/t/site/scores.json"])["companies"][0]
            self.assertIsNone(row_.get("market_cap"), label); self.assertEqual(row_["withheld"], "price data private", label)
            self.assertIsNone(row_["parts"]["valuation"]["points"], label)
            for name in ("sectors/t/site/scores.json", "research/scores/t.json", "research/scores/t.md"):
                self.assertNotIn("123450000", tree[name], (label, name)); self.assertNotIn("$123M", tree[name], (label, name))

    def test_provider_statuses_are_recorded_and_the_run_continues(self):
        class P(LicensedProvider):
            def fundamentals_daily(self, t, start): raise MD.ProviderError("not_entitled", "HTTP 403")
        p = P(); p.status = {"TTT": {"prices": "ok"}}
        tmp = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, tmp); make_sector(tmp)
        facts = Company(years=(2024, 2025), debt=0).f
        with mock.patch.object(config, "ROOT", tmp), mock.patch.object(H.market_data, "get", return_value=p), \
             mock.patch.object(H, "fetch", side_effect=lambda url: json.dumps({"facts": facts}).encode() if "companyfacts" in url else b""), mock.patch("sys.stderr"):
            H.main(["--sector", "t", "--provider", "lic"])
        v = json.loads(tree_text(tmp)["sectors/t/data/valuation.json"])["TTT"]
        self.assertEqual(v["provider_status"], {"prices": "ok", "fundamentals": "not_entitled"}); self.assertNotIn("crosscheck_flag", v["now"])

# ---------------------------------------------------------------------------------------------------- refresh
def subs_fetch(filings):
    """A fetch for submissions: {cik: [(form, date)]}."""
    def fetch(url):
        cik = re.search(r"CIK(\d+)", url).group(1)
        fl = filings[cik]
        return json.dumps(dict(cik=cik, filings=dict(recent=dict(form=[f for f, d in fl], filingDate=[d for f, d in fl], items=[""] * len(fl),
                                                                   primaryDocument=["x"] * len(fl), accessionNumber=[f"{cik}-{i}" for i in range(len(fl))])))).encode()
    return fetch

class TestRefresh(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, self.tmp)
        os.makedirs(os.path.join(self.tmp, "sectors", "t", "data")); os.makedirs(os.path.join(self.tmp, "sectors", "t", "site"))
        dump(dict(companies=[dict(cik="0000000001", tickers=["AAA"]), dict(cik="0000000002", tickers=["BBB"])]), os.path.join(self.tmp, "sectors", "t", "data", "discovered.json"))
        self.filings = {"0000000001": [("10-Q", "2026-11-10")], "0000000002": [("10-K", "2026-03-01")]}
        self.ran = []

    def run_(self, today, *flags):
        with mock.patch.object(config, "ROOT", self.tmp), mock.patch("builtins.print"):
            return {p["dataset"]: p for p in R.main(["--sector", "t"] + list(flags), fetch=subs_fetch(self.filings), today=today, run_valuation=self.ran.append)}

    def state_files(self):
        pub = load(os.path.join(self.tmp, "sectors", "t", "data", "refresh_state.json"))
        priv = load(os.path.join(self.tmp, "private", "sectors", "t", "data", "refresh_state.json"))
        return pub, priv

    def test_table_has_every_dataset_and_cadence(self):
        got = {d["name"]: d["cadence"] for d in R.DATASETS}
        self.assertEqual(got, dict(share_price="daily", market_cap_ev="daily", valuation_percentiles="daily", shares_warrants_convertibles="on_new_filing",
                                   revenue_earnings="quarterly", supply_chain_relationships="on_new_filing", commercial_commitments="on_new_filing"))

    def test_dry_run_writes_nothing(self):
        pl = self.run_("2026-12-04", "--dry-run")
        self.assertTrue(all(p["due"] for p in pl.values())); self.assertEqual(self.ran, [])
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "sectors", "t", "data", "refresh_state.json")))
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "private")))

    def test_run_records_state_licensed_under_private_and_detects_new_filings(self):
        self.run_("2026-12-04", "--private")
        self.assertEqual(len(self.ran), 1); self.assertIn("--private", self.ran[0])
        pub, priv = self.state_files()
        self.assertEqual(sorted(priv["datasets"]), ["market_cap_ev", "share_price", "valuation_percentiles"])
        self.assertNotIn("share_price", pub["datasets"]); self.assertEqual(pub["datasets"]["shares_warrants_convertibles"]["last_refresh"], "2026-12-04")
        self.assertEqual(pub["companies"]["0000000001"]["latest_filing"]["date"], "2026-11-10")
        self.assertIn("pending_since", pub["datasets"]["revenue_earnings"]); self.assertNotIn("last_refresh", pub["datasets"]["revenue_earnings"])   # not run here: stays visible
        # Saturday: the daily datasets are current (Friday's was the latest business day), nothing new was filed
        pl = self.run_("2026-12-05", "--dry-run")
        self.assertFalse(pl["share_price"]["due"]); self.assertFalse(pl["shares_warrants_convertibles"]["due"]); self.assertTrue(pl["revenue_earnings"]["due"])
        # Monday: the daily ones are due again; a new 10-Q for BBB makes the filing-driven one due, for BBB only
        self.filings["0000000002"].append(("10-Q", "2026-12-05"))
        pl = self.run_("2026-12-07", "--dry-run")
        self.assertTrue(pl["share_price"]["due"])
        self.assertTrue(pl["shares_warrants_convertibles"]["due"]); self.assertEqual(pl["shares_warrants_convertibles"]["companies"], ["BBB"])

    def test_last_business_day_and_quarterly_age(self):
        self.assertEqual(R.last_business_day("2026-12-05"), "2026-12-04"); self.assertEqual(R.last_business_day("2026-12-06"), "2026-12-04"); self.assertEqual(R.last_business_day("2026-12-07"), "2026-12-07")
        ds = next(d for d in R.DATASETS if d["name"] == "revenue_earnings")
        self.assertEqual(R.due(ds, "2026-01-01", {"1": "2026-01-01"}, {"1": [dict(form="10-Q", date="2026-01-01")]}, "2026-05-01")[:2], (True, "no new filing, but last refreshed 2026-01-01 (more than 100 days)"))

    def test_a_failed_valuation_run_is_recorded_not_marked_refreshed(self):
        def boom(argv): raise RuntimeError("provider down")
        with mock.patch.object(config, "ROOT", self.tmp), mock.patch("builtins.print"), mock.patch("sys.stderr"):
            R.main(["--sector", "t"], fetch=subs_fetch(self.filings), today="2026-12-04", run_valuation=boom)
        pub, priv = self.state_files()
        self.assertNotIn("last_refresh", priv["datasets"]["share_price"]); self.assertEqual(priv["datasets"]["share_price"]["last_error"], "2026-12-04: RuntimeError")

class TestReviewFixes(unittest.TestCase):
    """Regressions from the review of the market data layer."""
    def test_customer_warrant_shares_follow_a_split_after_the_issue_date(self):
        f = counts_facts([("2025-01-31", 10e6, "2025-02-10")])
        prices = px_rows("2025-02-15", "2025-04-10", 10.0, {"2025-04-01": 2.0})
        s = {r["date"]: r for r in H.market_cap_series(f, prices, splits_given=True, customer=[dict(date="2025-02-20", dilutive=True, warrant_shares=1e6)])}
        self.assertEqual(s["2025-03-10"]["fd_parts"]["customer"], 1e6)
        self.assertEqual(s["2025-04-05"]["shares"], 20e6); self.assertEqual(s["2025-04-05"]["fd_parts"]["customer"], 2e6)

    def test_break_older_than_the_history_does_not_lengthen_it(self):
        n = {"ev_revenue": 2.0, "date": "2026-10-01"}
        hist = [dict(date=d, ev_revenue=1.0 + i / 10, comparable=True) for i, d in enumerate(["2025-03-31", "2025-06-30", "2025-09-30", "2025-12-31", "2026-03-31", "2026-06-30", "2026-09-30"])]
        H.apply_window(n, hist, [ev_("2019-05-01")], "2026-10-01")
        w = n["pct_window"]
        self.assertFalse(w["ok"]); self.assertLess(w["years"], 2); self.assertIsNone(n["ev_revenue_pct"])
        self.assertTrue(w["full_window_comparable"]); self.assertNotIn("ev_revenue_pct_full", n)   # the whole retained history is after the break

    def test_crosscheck_flag_is_licensed(self):
        rec = dict(crosscheck=dict(flag=True), crosscheck_flag=True); licensing.tag(rec, ["crosscheck", "crosscheck_flag"])
        self.assertNotIn("crosscheck_flag", licensing.public_view(rec))

    def test_stale_private_valuation_is_not_used_after_a_later_public_run(self):
        tmp = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, tmp)
        make_sector(tmp)
        vf = os.path.join(tmp, "sectors", "t", "data", "valuation.json")
        with mock.patch.object(config, "ROOT", tmp):
            dump(dict(TTT=dict(now=dict(date="2026-03-01", market_cap=1e9), source="x")), licensing.private_twin(vf))
            dump(dict(TTT=dict(now=dict(date="2026-03-10", withheld="price data private"), source="x")), vf)
            self.assertNotIn("market_cap", licensing.read_full(vf)["TTT"]["now"])
            dump(dict(TTT=dict(now=dict(date="2026-03-10", market_cap=1e8), source="x")), licensing.private_twin(vf))
            self.assertEqual(licensing.read_full(vf)["TTT"]["now"]["market_cap"], 1e8)

    def _sub(self, text, splits_given):
        sub = dict(cik="9", filings=dict(recent=dict(form=["8-K"], filingDate=["2026-05-01"], items=["5.03"], primaryDocument=["x.htm"], accessionNumber=["0000000009-26-000003"])))
        return ST.build({}, sub, "9", since="2025-01-01", fetch_doc=lambda u: text.encode(), today="2026-12-04", splits_given=splits_given)
    def test_split_boilerplate_in_a_certificate_of_designation_is_not_a_split(self):
        t = "<p>Item 5.03 Amendments. The certificate of designation is subject to customary adjustment in the event of a stock split, stock dividend or recombination.</p>"
        self.assertEqual(self._sub(t, False)["events"], [])
        e = self._sub("<p>Item 5.03 The Company effected a 1-for-10 reverse stock split.</p>", False)["events"]
        self.assertEqual([x["kind"] for x in e], ["reverse_split"])
        b = self._sub("<p>Item 5.03 The Company effected a 1-for-10 reverse stock split.</p>", True)   # provider lists every split and none matches
        self.assertEqual(b["events"], []); self.assertTrue(any("dropped" in n for n in b["notes"]))

    def test_divestiture_price_is_not_its_size(self):
        sub = dict(cik="9", filings=dict(recent=dict(form=["8-K"], filingDate=["2026-05-01"], items=["2.01"], primaryDocument=["x.htm"], accessionNumber=["0000000009-26-000004"])))
        f = {"us-gaap": {"Assets": {"units": {"USD": [dict(end="2026-03-31", val=100e6, filed="2026-05-01")]}}}}
        e = ST.build(f, sub, "9", since="2025-01-01", fetch_doc=lambda u: b"<p>Item 2.01 The Company sold its tower business for consideration of $5.0 million.</p>", today="2026-12-04")["events"][0]
        self.assertEqual((e["kind"], e["breaks"], e["materiality"]), ("divestiture", "unknown", None))
        self.assertIsNone(ST.comparable_since([e])); self.assertEqual(ST.possible_breaks([e]), [e])

    def test_buyer_as_subject_on_the_companys_subsidiary_is_a_divestiture(self):
        self.assertEqual(ST.direction("Buyer Inc. acquired all of the outstanding membership interests of ACME Widgets LLC, a wholly owned subsidiary of the Company, for $40 million in cash."), "divestiture")
        self.assertEqual(ST.direction("The Company acquired all of the outstanding interests of ACME Widgets LLC for $40 million."), "acquisition")

    def test_same_day_second_filing_is_new(self):
        ds = next(d for d in R.DATASETS if d["name"] == "shares_warrants_convertibles")
        fl = {"1": [dict(form="10-Q", date="2026-12-04", accn="a"), dict(form="8-K", date="2026-12-04", accn="b")]}
        self.assertEqual(R.due(ds, "2026-12-04", {"1": "2026-12-04"}, fl, "2026-12-04", {"1": ["a"]})[2], ["1"])
        self.assertFalse(R.due(ds, "2026-12-04", {"1": "2026-12-04"}, fl, "2026-12-04", {"1": ["a", "b"]})[0])

class TestRefreshWithRealHistory(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, self.tmp)
        os.makedirs(os.path.join(self.tmp, "sectors", "t", "data")); os.makedirs(os.path.join(self.tmp, "sectors", "t", "site")); os.makedirs(os.path.join(self.tmp, "research", "scores"))
        dump(dict(companies=[dict(cik="0000000001", tickers=["AAA"]), dict(cik="0000000002", tickers=["BBB"])]), os.path.join(self.tmp, "sectors", "t", "data", "discovered.json"))
        self.filings = {"0000000001": [("10-Q", "2026-11-10")], "0000000002": [("10-K", "2026-03-01")]}

    def go(self, today, provider, *flags):
        facts = Company(years=(2024, 2025), debt=0).f
        with mock.patch.object(config, "ROOT", self.tmp), mock.patch.object(H.market_data, "get", return_value=provider), mock.patch("builtins.print"), mock.patch("sys.stderr"), \
             mock.patch.object(H, "fetch", side_effect=lambda url: json.dumps({"facts": facts}).encode() if "companyfacts" in url else b""):
            return {p["dataset"]: p for p in R.main(["--sector", "t", "--provider", "lic"] + list(flags), fetch=subs_fetch(self.filings), today=today)}

    def state(self):
        return load(os.path.join(self.tmp, "private", "sectors", "t", "data", "refresh_state.json"))["datasets"], load(os.path.join(self.tmp, "sectors", "t", "data", "refresh_state.json"))["datasets"]

    def test_a_run_that_valued_nothing_is_not_marked_refreshed(self):
        class Down(LicensedProvider):
            def history(self, t, start): raise MD.ProviderError("blocked", "no rule allows the host")
        self.go("2026-12-04", Down())
        priv, pub = self.state()
        self.assertNotIn("last_refresh", priv["share_price"]); self.assertIn("no company valued", priv["share_price"]["last_error"])
        self.assertEqual(pub["shares_warrants_convertibles"].get("seen", {}), {})                      # the new filings stay due
        self.assertTrue(self.go("2026-12-05", Down(), "--dry-run")["share_price"]["due"])

    def test_a_subset_run_is_not_a_full_refresh_and_keeps_the_other_company_due(self):
        self.go("2026-12-04", LicensedProvider(), "--tickers", "AAA")
        priv, pub = self.state()
        self.assertNotIn("last_refresh", priv["share_price"]); self.assertIn("subset", priv["share_price"]["partial"])
        self.assertEqual(sorted(pub["shares_warrants_convertibles"]["seen"]), ["0000000001"])
        pl = self.go("2026-12-05", LicensedProvider(), "--dry-run")
        self.assertTrue(pl["share_price"]["due"]); self.assertEqual(pl["shares_warrants_convertibles"]["companies"], ["BBB"])
        self.go("2026-12-04", LicensedProvider())                                                       # everything valued: refreshed
        self.assertEqual(self.state()[0]["share_price"]["last_refresh"], "2026-12-04")

# ---------------------------------------------------------------------------------------------------- price-derived key names
NEW_PRICE_KEYS = ("pe_5y_total", "p_fcf_5y_total", "fcf_yield_ttm", "ev_fcf", "margin_of_safety", "expected_return",
                  "float_usd_at_price", "backlog_to_consensus", "p_beat_vs_consensus")
PREFIXED_KEYS = ("implied_growth", "implied_margin", "implied_pe", "intrinsic_value_base", "intrinsic_value_bear", "intrinsic_value_bull")

class TestPriceDerivedKeys(unittest.TestCase):
    SENTINEL = 31415926.5

    def test_every_new_key_is_listed_and_the_prefixes_are_supported(self):
        for k in NEW_PRICE_KEYS: self.assertIn(k, licensing.PRICE_DERIVED); self.assertTrue(licensing.is_price_derived(k), k)
        self.assertEqual(set(licensing.PRICE_DERIVED_PREFIXES), {"implied_", "intrinsic_value_"})
        for k in PREFIXED_KEYS: self.assertTrue(licensing.is_price_derived(k), k)
        for k in ("revenue_ttm", "txn_price_per_share", "dollars_calc", "implied", "intrinsic_value", "shares"): self.assertFalse(licensing.is_price_derived(k), k)
        self.assertFalse(licensing.is_price_derived(None))

    def test_a_record_holding_each_key_with_a_sentinel_has_none_in_the_public_view(self):
        rec = {k: self.SENTINEL for k in NEW_PRICE_KEYS + PREFIXED_KEYS}
        rec.update(revenue_ttm=1234.0, ticker="TTT")
        licensing.tag(rec, licensing.price_keys(rec))
        self.assertEqual(set(rec["licensed"]), set(NEW_PRICE_KEYS + PREFIXED_KEYS))
        pub = licensing.public_view(rec)
        for k in NEW_PRICE_KEYS + PREFIXED_KEYS: self.assertNotIn(k, pub)
        self.assertNotIn(str(self.SENTINEL), json.dumps(pub))
        self.assertEqual((pub["revenue_ttm"], pub["ticker"], pub["withheld"]), (1234.0, "TTT", "price data private"))
        # nested in a list of records, as the writers hold them
        nested = licensing.public_view(dict(rows=[rec]))
        self.assertNotIn(str(self.SENTINEL), json.dumps(nested))

    def test_filing_figures_that_look_like_prices_stay_public(self):
        form4 = dict(txn_price_per_share=12.34, dollars_calc=1234000.0, filer="X")
        self.assertEqual(licensing.price_keys(form4), []); self.assertEqual(licensing.scrub(form4), form4)

# ---------------------------------------------------------------------------------------------------- a private quote reaches the scores only as a withheld value
class TestPrivateQuoteInScores(unittest.TestCase):
    CAP = 123450123.0

    def run_scores(self, private):
        tmp = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, tmp)
        make_sector(tmp)
        os.makedirs(os.path.join(tmp, "private", "research", "market_data"))
        with open(os.path.join(tmp, "private", "research", "market_data", "quotes.csv"), "w") as fh:
            fh.write(f"ticker,price,date,adv_usd_30d,market_cap,source\nTTT,,2026-03-02,,{self.CAP},user-supplied (quote site)\n")
        with mock.patch.object(config, "ROOT", tmp), mock.patch("sys.stderr"): S.main("t", ["TTT"], private=private)
        return tmp

    def test_public_files_hold_no_cap_and_the_private_twins_do(self):
        tmp = self.run_scores(private=True)
        tracked = tree_text(tmp)
        for name, text in tracked.items(): self.assertNotIn("123450123", text, name); self.assertNotIn("123,450", text, name)
        pub = json.loads(tracked["sectors/t/site/scores.json"])["companies"][0]
        self.assertIsNone(pub["market_cap"]); self.assertEqual(pub["withheld"], "price data private"); self.assertIsNone(pub["parts"]["valuation"]["points"])
        self.assertNotIn("private/research/market_data", json.dumps(tracked))             # the private path is not named either
        full = tree_text(os.path.join(tmp, "private"), skip=())
        pri = json.loads(full["sectors/t/site/scores.json"])["companies"][0]
        self.assertEqual(pri["market_cap"], self.CAP); self.assertTrue(pri["market_source"].startswith("csv:private/research/market_data/quotes.csv"))
        self.assertIn("123", full["research/scores/t.md"])

    def test_without_the_private_flag_tracked_files_are_still_clean_and_no_twin_is_written(self):
        tmp = self.run_scores(private=False)
        for name, text in tree_text(tmp).items(): self.assertNotIn("123450123", text, name)
        self.assertFalse(os.path.exists(os.path.join(tmp, "private", "research", "scores")))


class TestGitignore(unittest.TestCase):
    def test_private_is_ignored_and_configured(self):
        with open(os.path.join(config.ROOT, ".gitignore")) as fh: self.assertIn("private/", fh.read().split())
        self.assertTrue(config.PRIVATE_DIR.endswith(os.sep + "private"))

if __name__ == "__main__":
    unittest.main()
