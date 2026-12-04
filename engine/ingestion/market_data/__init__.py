"""Market data: price and trading volume, which SEC filings do not carry.

Market cap, enterprise value and liquidity all need a share price, so they are
computed only when a provider has supplied one. Providers return quotes:

  {"ticker": "AXTI", "price": 4.12, "date": "2026-11-28",
   "adv_usd_30d": 2.4e6,   # average daily dollar volume, last 30 sessions
   "source": "csv:research/market_data/quotes.csv"}

Providers also return daily history for valuation percentiles:
  history(ticker, start) -> [{"date": "2026-11-28", "close": 4.12, "volume": 581000}, ...]

Built in:
  csv     research/market_data/quotes.csv (latest) and research/market_data/prices/<TICKER>.csv
          (date,close,volume history), exported from any price source.
  tiingo  read-only daily prices from api.tiingo.com. Authentication is a header,
          "Authorization: Token <key>". In a cloud session the network proxy adds the key
          (saved as a network secret for api.tiingo.com); elsewhere set TIINGO_TOKEN. The key is
          never written to a file or printed.
Only prices come from the provider. Shares, cash, debt, revenue, EBITDA and cash flow come from
SEC filings (engine.valuation.history), so market cap, enterprise value and multiples are computed
the same way for every company.
"""
import csv, datetime, json, os, urllib.parse, urllib.request
from engine import config

class Provider:
    name = "base"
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

class CSVProvider(Provider):
    """Columns: ticker,price,date[,adv_usd_30d,market_cap,source].

    A row may give market_cap instead of price, for a figure read from a quote page or
    supplied by a person; `source` says where it came from. Extra columns are ignored."""
    name = "csv"
    def __init__(self, path=None):
        self.path = path or os.path.join(config.ROOT, "research", "market_data", "quotes.csv")
    def quotes(self, tickers):
        if not os.path.exists(self.path): return {}
        want, out = {t.upper() for t in tickers}, {}
        with open(self.path, newline="") as f:
            for r in csv.DictReader(f):
                t = (r.get("ticker") or "").strip().upper()
                if t not in want or not (r.get("price") or r.get("market_cap")): continue
                src = f"csv:{os.path.relpath(self.path, config.ROOT)}" + (f" ({r['source']})" if r.get("source") else "")
                q = dict(ticker=t, price=float(r["price"]) if r.get("price") else None, date=r.get("date") or None,
                         adv_usd_30d=float(r["adv_usd_30d"]) if r.get("adv_usd_30d") else None,
                         market_cap=float(r["market_cap"]) if r.get("market_cap") else None, source=src)
                if t not in out or (q["date"] or "") > (out[t]["date"] or ""): out[t] = q
        return out

    def history(self, ticker, start):
        p = os.path.join(os.path.dirname(self.path), "prices", f"{ticker.upper()}.csv")
        if not os.path.exists(p): return []
        out = []
        with open(p, newline="") as f:
            for r in csv.DictReader(f):
                if (r.get("date") or "") >= start and r.get("close"):
                    out.append(dict(date=r["date"][:10], close=float(r["close"]), volume=float(r["volume"]) if r.get("volume") else None))
        return sorted(out, key=lambda x: x["date"])

class TiingoProvider(Provider):
    """Daily end-of-day prices (read-only). Header auth, so a network proxy can supply the key."""
    name = "tiingo"
    BASE = "https://api.tiingo.com/tiingo/daily"
    def __init__(self, token=None):
        # with no key here, send a placeholder; a proxy that holds the key replaces the header
        self.token = token or os.environ.get("TIINGO_TOKEN") or "proxy-supplied"
    def _get(self, path, **q):
        url = f"{self.BASE}/{path}" + ("?" + urllib.parse.urlencode(q) if q else "")
        req = urllib.request.Request(url, headers={"Authorization": f"Token {self.token}", "Content-Type": "application/json",
                                                   "User-Agent": "DCSupplyChainMap/0.1"})
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    def history(self, ticker, start):
        rows = self._get(f"{ticker.lower()}/prices", startDate=start, resampleFreq="daily")
        return [dict(date=r["date"][:10], close=r["close"], volume=r.get("volume")) for r in rows]
    def quotes(self, tickers):
        out = {}
        start = (datetime.date.today() - datetime.timedelta(days=60)).isoformat()
        for t in tickers:
            try: h = self.history(t, start)
            except Exception: continue
            if h:
                out[t.upper()] = dict(ticker=t.upper(), price=h[-1]["close"], date=h[-1]["date"], adv_usd_30d=adv(h),
                                      market_cap=None, source="tiingo daily close")
        return out

PROVIDERS = {"csv": CSVProvider, "tiingo": TiingoProvider}

def get(name="csv", **kw):
    return PROVIDERS[name](**kw)
