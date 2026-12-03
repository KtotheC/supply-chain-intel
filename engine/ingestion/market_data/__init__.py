"""Market data: price and trading volume, which SEC filings do not carry.

Market cap, enterprise value and liquidity all need a share price, so they are
computed only when a provider has supplied one. Providers return quotes:

  {"ticker": "AXTI", "price": 4.12, "date": "2026-11-28",
   "adv_usd_30d": 2.4e6,   # average daily dollar volume, last 30 sessions
   "source": "csv:research/market_data/quotes.csv"}

Built in: the CSV provider (a file you export from any price source).
A network provider plugs in by subclassing Provider; none is chosen yet.
"""
import csv, os
from engine import config

class Provider:
    name = "base"
    def quotes(self, tickers):
        """Return {ticker: quote} for the tickers it knows."""
        raise NotImplementedError

class CSVProvider(Provider):
    """Columns: ticker,price,date[,adv_usd_30d]. Extra columns are ignored."""
    name = "csv"
    def __init__(self, path=None):
        self.path = path or os.path.join(config.ROOT, "research", "market_data", "quotes.csv")
    def quotes(self, tickers):
        if not os.path.exists(self.path): return {}
        want, out = {t.upper() for t in tickers}, {}
        with open(self.path, newline="") as f:
            for r in csv.DictReader(f):
                t = (r.get("ticker") or "").strip().upper()
                if t not in want or not r.get("price"): continue
                q = dict(ticker=t, price=float(r["price"]), date=r.get("date") or None,
                         adv_usd_30d=float(r["adv_usd_30d"]) if r.get("adv_usd_30d") else None,
                         source=f"csv:{os.path.relpath(self.path, config.ROOT)}")
                if t not in out or (q["date"] or "") > (out[t]["date"] or ""): out[t] = q
        return out

PROVIDERS = {"csv": CSVProvider}

def get(name="csv", **kw):
    return PROVIDERS[name](**kw)
