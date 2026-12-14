"""Discover public companies OUTSIDE the universe that name a tracked company
as a customer or supplier, then pull their size from SEC XBRL.

For each anchor (tracked company in an industrial tier), EDGAR full-text search
for filings (10-K/10-Q/20-F/40-F, last ~2.5 years) containing the anchor's name
AND "customer" (or "supplier"); the entity aggregation lists who files them.
Financial filers (SIC 6000-6799: lenders, BDCs, SPACs) are dropped.
Tickers (D1): only the symbols SEC's company_tickers_exchange.json gives the CIK, the equity ticker first (identity: the
exchange-listed, else OTC, line a cover page types common, ordinary, ADS or LP units), then file order; the other symbols in
the submissions file are former_tickers (a pending CIK's proposed symbol is neither), and each profile carries the identity
fields of engine.ingestion.sec.identity (listing_status of the equity class, reporting_status, securities, equity_ticker,
equity_reason). Quotes only for the equity_ticker. A new discovery keeps only companies with an SEC ticker; a refresh keeps
every company, so a delisted one stays with its status.
Usage: python3 discover.py data/sec_edges.json data/discovered.json
"""
import json, sys, datetime, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from engine import config
from engine.ingestion.sec.http import fetch
from engine.ingestion.sec import identity as ID
from engine.ingestion.market_data import licensing as LIC

START = (datetime.date.today() - datetime.timedelta(days=900)).isoformat()
END = datetime.date.today().isoformat()
DEFAULT_ANCHOR_TIERS = {"fabin", "semis", "elec", "mech", "chips", "systems", "power", "cooling", "build", "utility", "operator"}
REV_TAGS = ["Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax", "SalesRevenueNet",
            "RevenueFromContractWithCustomerIncludingAssessedTax", "SalesRevenueGoodsNet"]

def search(q):
    url = "https://efts.sec.gov/LATEST/search-index?" + urllib.parse.urlencode(
        dict(q=q, forms="10-K,10-Q,20-F,40-F", dateRange="custom", startdt=START, enddt=END))
    return json.loads(fetch(url, min_interval=0.15))

def latest_fact(facts, ns, tags, unit="USD", annual=True):
    best = None
    for t in tags:
        for u, rows in facts.get(ns, {}).get(t, {}).get("units", {}).items():
            if u != unit: continue
            for r in rows:
                if annual and not (r.get("form", "").startswith(("10-K", "20-F", "40-F")) and r.get("fp") == "FY"): continue
                if annual and r.get("start") and r.get("end"):
                    days = (datetime.date.fromisoformat(r["end"]) - datetime.date.fromisoformat(r["start"])).days
                    if not 330 <= days <= 400: continue
                if best is None or r["end"] > best["end"]:
                    best = dict(val=r["val"], end=r["end"], tag=t)
    return best

def sec_listing(cik, sub, ident=None):
    """(tickers, exchanges, former_tickers, identity) of a CIK. Tickers and exchanges come only from SEC's
    company_tickers_exchange.json for the CIK, the equity ticker first (identity.Identity.record); the ticker list in
    submissions JSON can still show a ticker after delisting, so its other symbols are kept as former_tickers (not a pending
    CIK's proposed symbol: it is in the status). identity: identity.compact_record ({listing_status, reporting_status,
    securities, equity_ticker, equity_reason}, each status with the SEC form, accession, date and URL)."""
    ident = ident or ID.default()
    rec = ident.record(cik, sub=sub)
    former = [t for t in (sub or {}).get("tickers") or [] if ID.sec_symbol(t) not in rec["tickers"] + rec["proposed"]]
    return rec["tickers"], rec["exchanges"], former, ID.compact_record(rec)

def profile(cik, ident=None):
    sub = json.loads(fetch(f"https://data.sec.gov/submissions/CIK{cik}.json"))
    tickers, exchanges, former, x = sec_listing(cik, sub, ident)
    out = dict(cik=cik, name=sub.get("name"), tickers=tickers, exchanges=exchanges, former_tickers=former, **x,
               sic=sub.get("sic"), sicDesc=sub.get("sicDescription"), state=sub.get("stateOfIncorporation"),
               category=sub.get("category"))
    try:
        f = json.loads(fetch(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json")).get("facts", {})
    except Exception:
        f = {}
    out["revenue"] = latest_fact(f, "us-gaap", REV_TAGS) or latest_fact(f, "ifrs-full", ["Revenue"])
    out["netIncome"] = latest_fact(f, "us-gaap", ["NetIncomeLoss"]) or latest_fact(f, "ifrs-full", ["ProfitLoss"])
    out["float"] = latest_fact(f, "dei", ["EntityPublicFloat"], annual=False)
    out["shares"] = latest_fact(f, "dei", ["EntityCommonStockSharesOutstanding"], unit="shares", annual=False)
    out.update(balance_sheet(f))
    from engine.valuation.fundamentals import fundamentals
    out["fundamentals"] = fundamentals(f, out.get("cash"))
    return out

# Balance-sheet inputs for enterprise value. Instants, latest filing (10-K or 10-Q).
CASH_TAGS = ["CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents", "CashAndCashEquivalentsAtCarryingValue"]
INVEST_TAGS = ["ShortTermInvestments", "MarketableSecuritiesCurrent", "AvailableForSaleSecuritiesDebtSecuritiesCurrent"]
DEBT_TAGS = {  # summed when reported for the same date; LongTermDebt already includes its current portion
    "total": ["LongTermDebt", "DebtInstrumentCarryingAmount"],
    "noncurrent": ["LongTermDebtNoncurrent", "LongTermDebtAndCapitalLeaseObligations", "ConvertibleNotesPayable"],
    "current": ["LongTermDebtCurrent", "DebtCurrent", "ShortTermBorrowings", "LinesOfCreditCurrent", "ConvertibleNotesPayableCurrent"],
}

def balance_sheet(f):
    cash = latest_fact(f, "us-gaap", CASH_TAGS, annual=False) or latest_fact(f, "ifrs-full", ["CashAndCashEquivalents"], annual=False)
    inv = latest_fact(f, "us-gaap", INVEST_TAGS, annual=False)
    total = latest_fact(f, "us-gaap", DEBT_TAGS["total"], annual=False)
    nonc = latest_fact(f, "us-gaap", DEBT_TAGS["noncurrent"], annual=False)
    cur = latest_fact(f, "us-gaap", DEBT_TAGS["current"], annual=False)
    if total and not (nonc and nonc["end"] > total["end"]):
        debt = dict(total, basis="LongTermDebt" if total["tag"] == "LongTermDebt" else total["tag"])
    elif nonc or cur:
        parts = [x for x in (nonc, cur) if x]
        end = max(x["end"] for x in parts)
        debt = dict(val=sum(x["val"] for x in parts if x["end"] == end), end=end, tag="+".join(x["tag"] for x in parts if x["end"] == end))
    else:
        debt = latest_fact(f, "ifrs-full", ["Borrowings"], annual=False)
    if inv and cash and inv["end"] == cash["end"]:
        cash = dict(cash, val=cash["val"] + inv["val"], tag=cash["tag"] + "+" + inv["tag"])
    return {"cash": cash, "debt": debt}

def main(sector, edges_f, out_f):
    from engine.valuation.metrics import metrics
    ANCHOR_TIERS = getattr(config.load_sector(sector), "ANCHOR_TIERS", None) or DEFAULT_ANCHOR_TIERS
    E = json.load(open(edges_f))
    known = {n["cik"] for n in E["nodes"] if n.get("cik")}
    anchors = [n for n in E["nodes"] if n["tier"] in ANCHOR_TIERS]
    jobs = [(n, t, kw) for n in anchors for t in n["terms"] for kw in ("customer", "supplier")]
    with ThreadPoolExecutor(4) as ex:
        res = list(ex.map(lambda j: search(f'"{j[1]}" {j[2]}'), jobs))
    hits = {}  # cik -> {anchor_id: {"customer": n, "supplier": n}}
    for (n, t, kw), r in zip(jobs, res):
        for b in r.get("aggregations", {}).get("entity_filter", {}).get("buckets", []):
            cik = b["key"].rsplit("CIK ", 1)[-1].rstrip(")")
            if cik in known: continue
            a = hits.setdefault(cik, {}).setdefault(n["id"], {})
            a[kw] = max(a.get(kw, 0), b["doc_count"])
    print(f"{len(jobs)} searches -> {len(hits)} outside filers", file=sys.stderr, flush=True)
    with ThreadPoolExecutor(4) as ex:
        profs = dict(zip(hits, ex.map(profile, hits)))
    out = []
    for cik, anchors_named in hits.items():
        p = profs[cik]
        sic = int(p["sic"]) if (p.get("sic") or "").isdigit() else 0
        if 6000 <= sic <= 6799 or not p.get("tickers"): continue
        p["anchors"] = anchors_named
        p["metrics"] = metrics(p)
        out.append(p)
    LIC.write_split(out_f, dict(generated=END, window=[START, END], companies=out), indent=1)
    print(f"kept {len(out)} operating companies with tickers", file=sys.stderr)

def refresh(out_f, quotes_provider="csv"):
    """Re-read each discovered company's SEC profile (cached) and attach market metrics."""
    from engine.ingestion import market_data
    from engine.valuation.metrics import metrics
    D = LIC.read_json(out_f)
    with ThreadPoolExecutor(4) as ex:
        profs = list(ex.map(lambda c: profile(c["cik"]), D["companies"]))
    # a quote only for the equity ticker: a debt, preferred, warrant or unknown-type line is never priced
    q = market_data.get(quotes_provider).quotes([p["equity_ticker"] for p in profs if p.get("equity_ticker")])
    # discovered.json is tracked in a public repo: prices from a licensed provider never go into it
    lic = [t for t, x in q.items() if x.get("licensed")]
    if lic:
        print(f"{len(lic)} quotes from a licensed provider not used here (tracked file); use the valuation commands with --private", file=sys.stderr)
        q = {t: x for t, x in q.items() if not x.get("licensed")}
    for c, p in zip(D["companies"], profs):
        c.update(p)
        c["metrics"] = metrics(c, q.get(c["equity_ticker"].upper()) if c.get("equity_ticker") else None)
    LIC.write_split(out_f, D, indent=1)
    m = [c["metrics"] for c in D["companies"]]
    print(f"{len(m)} profiles: float {sum(x['public_float'] is not None for x in m)}, shares {sum(x['shares'] is not None for x in m)}, "
          f"cash {sum(x['cash'] is not None for x in m)}, debt {sum(x['debt'] is not None for x in m)}, price {sum(x['price'] is not None for x in m)}", file=sys.stderr)

def cli():
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--sector", required=True)
    ap.add_argument("--refresh", action="store_true", help="keep the discovered list; re-read profiles and market metrics")
    a = ap.parse_args()
    d = config.data_dir(a.sector)
    if a.refresh: refresh(f"{d}/discovered.json")
    else: main(a.sector, f"{d}/sec_edges.json", f"{d}/discovered.json")

if __name__ == "__main__":
    cli()
