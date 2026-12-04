"""Current and historical valuation from daily prices plus SEC filings.

For each quarter end over the last five years (and for today):
  shares           dei:EntityCommonStockSharesOutstanding nearest after the date (cover page)
  diluted shares   us-gaap:WeightedAverageNumberOfDilutedSharesOutstanding for the quarter
  market cap       close x shares;  fully diluted market cap: close x max(shares, diluted shares)
                   (+ shares a customer convertible note would convert into, today only)
  enterprise value fully diluted market cap + debt + noncontrolling interests - cash and short-term
                   investments (same quarter end). Noncontrolling interests matter where outside investors
                   own part of a subsidiary (AXT's Tongmei).
  EV / revenue     revenue TTM at that quarter end
  EV / EBITDA      EBITDA TTM = operating income + depreciation and amortization
  FCF yield        (operating cash flow - capex) TTM / market cap
Percentile: where today's multiple sits in its own five-year quarterly history (0 = cheapest).
Public float is not used here; it stays in metrics for liquidity only (with average daily
dollar volume).

Usage: python -m engine.valuation.history --sector datacenter --provider tiingo [--tickers AXTI,BWEN]
Out:   sectors/<sector>/data/valuation.json
"""
import argparse, bisect, datetime, json, os, sys
from engine import config
from engine.ingestion.sec.http import fetch
from engine.ingestion import market_data
from engine.valuation.fundamentals import _rows, ttm, _instants, REV_TAGS

D = datetime.date.fromisoformat
CASH = ["CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents", "CashAndCashEquivalentsAtCarryingValue"]
STI = ["ShortTermInvestments", "MarketableSecuritiesCurrent", "AvailableForSaleSecuritiesDebtSecuritiesCurrent"]
DEBT_TOTAL = ["LongTermDebt", "DebtInstrumentCarryingAmount"]
DEBT_PARTS = ["LongTermDebtNoncurrent", "LongTermDebtCurrent", "DebtCurrent", "ShortTermBorrowings", "LinesOfCreditCurrent",
              "ConvertibleNotesPayable", "ConvertibleNotesPayableCurrent"]
DA = ["DepreciationDepletionAndAmortization", "DepreciationAndAmortization", "DepreciationAmortizationAndAccretionNet", "Depreciation"]
OCF = ["NetCashProvidedByUsedInOperatingActivities", "NetCashProvidedByUsedInOperatingActivitiesContinuingOperations"]
CAPEX = ["PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets"]

def ttm_at(rows, end):
    rs = [r for r in rows if r["end"] <= end]
    t = ttm(rs) if rs else None
    return t["val"] if t and abs((D(t["end"]) - D(end)).days) <= 12 else None

def instant_at(f, tags, end, unit="USD", tol=12):
    for t in tags:
        rows = [r for r in _instants(f, t, unit) if abs((D(r["end"]) - D(end)).days) <= tol]
        if rows: return rows[-1]["val"]
    return None

def debt_at(f, end):
    v = instant_at(f, DEBT_TOTAL, end)
    if v is not None: return v
    parts = [instant_at(f, [t], end) for t in DEBT_PARTS]
    parts = [p for p in parts if p is not None]
    return sum(parts) if parts else None

def shares_at(f, end):
    """Cover-page shares reported on or after the date (within ~100 days), else the last before it."""
    sh = _instants(f, "EntityCommonStockSharesOutstanding", "shares", ns="dei")
    after = [r for r in sh if 0 <= (D(r["end"]) - D(end)).days <= 100]
    if after: return after[0]["val"]
    before = [r for r in sh if 0 < (D(end) - D(r["end"])).days <= 120]
    return before[-1]["val"] if before else None

def diluted_at(f, end):
    rows = [r for u, rs in f.get("us-gaap", {}).get("WeightedAverageNumberOfDilutedSharesOutstanding", {}).get("units", {}).items()
            if u == "shares" for r in rs if r.get("start") and 80 <= (D(r["end"]) - D(r["start"])).days <= 100 and abs((D(r["end"]) - D(end)).days) <= 12]
    return max(rows, key=lambda r: r.get("filed", ""))["val"] if rows else None

def close_on(prices, date):
    """Last close on or before date, within 7 days."""
    ds = [p["date"] for p in prices]
    i = bisect.bisect_right(ds, date) - 1
    if i < 0 or (D(date) - D(ds[i])).days > 7: return None
    return prices[i]["close"]

def quarter_ends(f, start):
    rev = _rows(f, REV_TAGS)
    ends = sorted({r["end"] for r in rev if r["end"] >= start and 80 <= (D(r["end"]) - D(r["start"])).days <= 400})
    return ends

def point(f, prices, end, extra_shares=0, price=None):
    px = price if price is not None else close_on(prices, end)
    sh = shares_at(f, end); dil = diluted_at(f, end)
    rev = ttm_at(_rows(f, REV_TAGS), end)
    oi = ttm_at(_rows(f, ["OperatingIncomeLoss"]), end)
    da = ttm_at(_rows(f, DA), end)
    ocf = ttm_at(_rows(f, OCF), end); capex = ttm_at(_rows(f, CAPEX), end)
    cash = instant_at(f, CASH, end); sti = instant_at(f, STI, end); debt = debt_at(f, end)
    nci = instant_at(f, ["MinorityInterest"], end)
    out = dict(date=end, price=px, shares=sh, diluted_shares=dil, revenue_ttm=rev, ebitda_ttm=(oi + da) if oi is not None and da is not None else None,
               fcf_ttm=(ocf - (capex or 0)) if ocf is not None else None, cash=cash, debt=debt, nci=nci)
    if px is None or not sh: return out
    fd = max(sh, dil or 0) + extra_shares
    out.update(market_cap=px * sh, fd_shares=fd, fd_market_cap=px * fd)
    if cash is not None or debt is not None:
        out["ev"] = out["fd_market_cap"] + (debt or 0) + (nci or 0) - (cash or 0) - (sti or 0)
        if rev and rev > 0: out["ev_revenue"] = out["ev"] / rev
        if out["ebitda_ttm"] and out["ebitda_ttm"] > 0: out["ev_ebitda"] = out["ev"] / out["ebitda_ttm"]
    if out["fcf_ttm"] is not None: out["fcf_yield"] = out["fcf_ttm"] / out["market_cap"]
    return out

def percentile(value, hist):
    h = [x for x in hist if x is not None]
    if value is None or len(h) < 4: return None
    return round(100 * sum(1 for x in h if x <= value) / len(h))

def valuation(f, prices, conversion_usd=0):
    """History (quarter ends) and today's values with percentiles against that history."""
    if not prices: return None
    start = (D(prices[-1]["date"]) - datetime.timedelta(days=5 * 365)).isoformat()
    hist = [point(f, prices, e) for e in quarter_ends(f, max(start, prices[0]["date"]))]
    last_q = max([h["date"] for h in hist] or [prices[-1]["date"]])
    px = prices[-1]["close"]
    # today's balance sheet and TTM figures are the latest quarter's; price and conversion shares are today's
    now = point(f, prices, last_q, extra_shares=(conversion_usd / px) if conversion_usd and px else 0, price=px)
    now.update(date=prices[-1]["date"], fundamentals_as_of=last_q, adv_usd_30d=market_data.adv(prices),
               conversion_shares=(conversion_usd / px) if conversion_usd and px else 0)
    for k in ("ev_revenue", "ev_ebitda", "fcf_yield", "market_cap"):
        now[k + "_pct"] = percentile(now.get(k), [h.get(k) for h in hist])
    return dict(now=now, history=hist)

def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--sector", required=True)
    ap.add_argument("--provider", default="csv")
    ap.add_argument("--tickers", default="")
    a = ap.parse_args(argv)
    d = config.data_dir(a.sector)
    D_ = json.load(open(f"{d}/discovered.json"))["companies"]
    K = json.load(open(f"{d}/contracts.json"))["companies"] if os.path.exists(f"{d}/contracts.json") else {}
    want = {t.upper() for t in a.tickers.split(",") if t}
    prov = market_data.get(a.provider)
    start = (datetime.date.today() - datetime.timedelta(days=5 * 365 + 30)).isoformat()
    out_p = f"{d}/valuation.json"
    out = json.load(open(out_p)) if os.path.exists(out_p) else {}
    for c in D_:
        t = (c.get("tickers") or [""])[0]
        if not t or (want and t.upper() not in want): continue
        try:
            prices = prov.history(t, start)
        except Exception as e:
            print(f"{t}: price history failed ({e})", file=sys.stderr); continue
        if not prices: continue
        f = json.loads(fetch(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{c['cik']}.json")).get("facts", {})
        conv = sum((ci.get("debt_usd") or 0) * 1.16 for ci in (K.get(t, {}) or {}).get("customer_investments", []) if "convertible" in (ci.get("instrument") or ""))
        v = valuation(f, prices, conv)
        if v:
            v["source"] = f"{prov.name} prices; SEC XBRL fundamentals"
            out[t] = v
            n = v["now"]
            print(f"{t}: {n['date']} mcap {n.get('market_cap', 0)/1e6:,.0f}M  EV/rev {n.get('ev_revenue') or 0:.1f} (pct {n.get('ev_revenue_pct')})", file=sys.stderr)
    json.dump(out, open(out_p, "w"), indent=1)
    print(f"{len(out)} companies -> {out_p}")

if __name__ == "__main__":
    main()
