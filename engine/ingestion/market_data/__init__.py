"""Market data: price and trading volume, which SEC filings do not carry.

Market cap, enterprise value and liquidity all need a share price, so they are
computed only when a provider has supplied one. Providers return quotes:

  {"ticker": "AXTI", "price": 4.12, "date": "2026-11-28",
   "adv_usd_30d": 2.4e6,   # average daily dollar volume, last 30 sessions
   "source": "csv:research/market_data/quotes.csv"}

Providers also return daily history for valuation percentiles:
  history(ticker, start) -> [{"date": "2026-11-28", "close": 4.12, "volume": 581000}, ...]
Closes are as traded (not split-adjusted). A row may carry "split": the split factor that took
effect that day (5.0 for a 5-for-1 split, 0.1 for a 1-for-10 reverse split; absent when none), so
share counts reported before or after a split can be put on the same basis as the close.

Built in:
  csv     private/research/market_data/quotes.csv (read first; quote-site rows, licensed) then
          research/market_data/quotes.csv (latest, if there is a public one) and research/market_data/prices/<TICKER>.csv
          (date,close,volume[,split] history), exported from any price source.
  tiingo  read-only daily prices from api.tiingo.com, plus its fundamentals add-on as a cross-check
          (engine.ingestion.market_data.tiingo: statuses ok, no_key, not_entitled, unknown_ticker,
          rate_limited, blocked; cached under private/). Authentication is a header,
          "Authorization: Token <key>". In a cloud session the network proxy adds the key
          (saved as a network secret for api.tiingo.com); elsewhere set TIINGO_TOKEN. The key is
          never written to a file or printed.
Licensing: provider data is licensed and the repo is public (engine.ingestion.market_data.licensing).
A provider has `licensed` (its history and quotes); a quote carries "licensed" too. Quote-site figures typed into
private/research/market_data/quotes.csv are licensed (not redistributable); a public research/market_data/quotes.csv is not; a price history exported to prices/<TICKER>.csv is
treated as licensed (it came from a price source). A provider with `gives_splits` reports a split factor
for every split, so a share-count jump with no factor is not taken for a split.
Only prices come from the provider. Shares, cash, debt, revenue, EBITDA and cash flow come from
SEC filings (engine.valuation.history), so market cap, enterprise value and multiples are computed
the same way for every company.
"""
import csv, datetime, os
from engine import config
from engine.ingestion.market_data import tiingo

class ProviderError(Exception):
    """A provider call that did not return data; status is one of tiingo.STATUSES."""
    def __init__(self, status, detail=""):
        super().__init__(f"{status}" + (f": {detail}" if detail else ""))
        self.status, self.detail = status, detail

class Provider:
    name = "base"
    licensed = False       # values computed from its prices are licensed (not for tracked files)
    gives_splits = False   # reports every split's factor (a missing factor then means no split)
    def quotes(self, tickers):
        """Return {ticker: quote} for the tickers it knows."""
        raise NotImplementedError
    def history(self, ticker, start):
        """Daily closes and volumes from start (ISO date) to today, oldest first; [] if unknown."""
        return []

def adv(rows, n=30):
    """Average daily dollar volume over the last n sessions."""
    r = [x for x in rows[-n:] if x.get("close") is not None and x.get("volume") is not None]
    return sum(x["close"] * x["volume"] for x in r) / len(r) if r else None

def quotes_paths():
    """(private, public) paths of quotes.csv. Quote-site rows live in the private one, which is read first."""
    return (os.path.join(config.private_dir("research", "market_data", create=False), "quotes.csv"),
            os.path.join(config.ROOT, "research", "market_data", "quotes.csv"))

def _is_private(path):
    base = os.path.realpath(config.private_dir(create=False))
    return os.path.realpath(path).startswith(base + os.sep)

class CSVProvider(Provider):
    """Columns: ticker,price,date[,adv_usd_30d,market_cap,source].

    A row may give market_cap instead of price, for a figure read from a quote page or
    supplied by a person; `source` says where it came from. Extra columns are ignored.
    Without a path, private/research/market_data/quotes.csv is read first and research/market_data/quotes.csv
    (public, if there is one) fills the tickers it does not have. A row read from under private/ is not
    redistributable and is returned licensed=True, so writers withhold it from tracked files. A row whose source
    says user-supplied or names a quote site (licensing.QUOTE_SRC: stockanalysis, Yahoo Finance, "quote site", ...) is
    licensed wherever the file lives, a public quotes.csv included; any other row of a public file is not licensed."""
    name = "csv"
    licensed = True        # history files come from a price source; public quotes.csv rows are typed by a person (below)
    def __init__(self, path=None):
        self.path = path or quotes_paths()[1]
        self.paths = [path] if path else list(quotes_paths())
    def quotes(self, tickers):
        want, out = {t.upper() for t in tickers}, {}
        for path in self.paths:
            if not os.path.exists(path): continue
            from engine.ingestion.market_data.licensing import QUOTE_SRC
            priv, got = _is_private(path), {}
            with open(path, newline="") as f:
                for r in csv.DictReader(f):
                    t = (r.get("ticker") or "").strip().upper()
                    if t not in want or t in out or not (r.get("price") or r.get("market_cap")): continue   # an earlier file wins
                    src = f"csv:{os.path.relpath(path, config.ROOT)}" + (f" ({r['source']})" if r.get("source") else "")
                    lic = priv or bool(QUOTE_SRC.search(r.get("source") or ""))      # licensed by its label, not only by where it lives
                    q = dict(ticker=t, price=float(r["price"]) if r.get("price") else None, date=r.get("date") or None,
                             adv_usd_30d=float(r["adv_usd_30d"]) if r.get("adv_usd_30d") else None,
                             market_cap=float(r["market_cap"]) if r.get("market_cap") else None, source=src, licensed=lic)
                    if t not in got or (q["date"] or "") > (got[t]["date"] or ""): got[t] = q
            out.update(got)
        return out

    def history(self, ticker, start):
        # prices/<TICKER>.csv under private/research/market_data/ first (price files are licensed), then next to the public quotes.csv;
        # with an explicit path, only the folder of that path
        dirs = [os.path.dirname(x) for x in self.paths]
        p = next((q for q in (os.path.join(d, "prices", f"{ticker.upper()}.csv") for d in dirs) if os.path.exists(q)), None)
        if p is None: return []
        out = []
        with open(p, newline="") as f:
            for r in csv.DictReader(f):
                if (r.get("date") or "") >= start and r.get("close"):
                    row = dict(date=r["date"][:10], close=float(r["close"]), volume=float(r["volume"]) if r.get("volume") else None)
                    s = r.get("split") or r.get("splitFactor")
                    if s and float(s) not in (0.0, 1.0): row["split"] = float(s)
                    out.append(row)
        return sorted(out, key=lambda x: x["date"])

class TiingoProvider(Provider):
    """Daily end-of-day prices (read-only). Header auth, so a network proxy can supply the key."""
    name = "tiingo"
    licensed = True
    gives_splits = True
    def __init__(self, token=None, client=None):
        self.client = client or tiingo.Client(token=token)
        self.status = {}   # {TICKER: {endpoint: status}} of the latest calls, for the valuation record
    def _get(self, path, **q):
        """Raw reply for a path under /tiingo/ (e.g. "daily/abc/prices"); ProviderError unless status ok."""
        r = self.client.get("/tiingo/" + path, q)
        self._note = r
        if r.status != "ok": raise ProviderError(r.status, r.detail)
        return r.data
    def _call(self, ticker, endpoint, path, **q):
        t = ticker.upper()
        self._note = None
        try:
            data = self._get(path, **q)
        except ProviderError as e:
            self.status.setdefault(t, {})[endpoint] = e.status
            raise
        r = getattr(self, "_note", None)
        self.status.setdefault(t, {})[endpoint] = "ok" + (" (stale cache)" if r is not None and r.stale else "")
        return data
    def history(self, ticker, start):
        """Rows {date, close (unadjusted), volume[, split][, div]}; [] for an unknown ticker; ProviderError otherwise."""
        try:
            rows = self._call(ticker, "prices", f"daily/{tiingo._symbol(ticker)}/prices", startDate=start, resampleFreq="daily")
        except ProviderError as e:
            if e.status == "unknown_ticker": return []
            raise
        return tiingo.normalize_prices(rows)
    def fundamentals_daily(self, ticker, start):
        """Tiingo's own marketCap / enterpriseVal rows, a cross-check only (a paid add-on: not_entitled without it)."""
        return self._call(ticker, "fundamentals_daily", f"fundamentals/{tiingo._symbol(ticker)}/daily", startDate=start)
    def statements(self, ticker, start):
        return tiingo.normalize_statements(self._call(ticker, "statements", f"fundamentals/{tiingo._symbol(ticker)}/statements",
                                                      startDate=start, asReported="true"))
    def quotes(self, tickers):
        out = {}
        start = (datetime.date.today() - datetime.timedelta(days=60)).isoformat()
        for t in tickers:
            try: h = self.history(t, start)
            except Exception: continue
            if h:
                out[t.upper()] = dict(ticker=t.upper(), price=h[-1]["close"], date=h[-1]["date"], adv_usd_30d=adv(h),
                                      market_cap=None, source="tiingo daily close", licensed=True)
        return out

PROVIDERS = {"csv": CSVProvider, "tiingo": TiingoProvider}

def get(name="csv", **kw):
    return PROVIDERS[name](**kw)
