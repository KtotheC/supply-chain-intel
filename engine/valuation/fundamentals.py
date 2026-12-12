"""Growth, cash burn, dilution and committed revenue from XBRL company facts.

Everything here comes from the filer's own tagged statements (data.sec.gov companyfacts):
  revenue_ttm, revenue_ttm_prior, revenue_growth_ttm   trailing twelve months and the year before
  revenue_q, revenue_q_yoy                             latest quarter and its change from a year earlier
  revenue_ytd, revenue_ytd_yoy                         year to date against the same months a year earlier
  revenue_restated                                     a recent figure was later changed (e.g. a business sold):
                                                       TTM is then None rather than a sum of two bases
  gross_margin_ttm, net_income_ttm
  ocf_ttm, capex_ttm, fcf_ttm                          operating cash flow, capital spending, free cash flow
                                                       (capex_ttm and fcf_ttm are None when capex is not reported for
                                                       the same twelve months as operating cash flow, or revenue when
                                                       there is no operating cash flow: unknown capex is not zero, and
                                                       an old figure is not a current one)
  runway_years                                         cash / annual free-cash-flow burn (None if FCF >= 0)
  shares, shares_yoy                                   change in shares outstanding over about a year (dilution),
                                                       with any stock split in between taken out
  shares_yoy_raw, split                                the change before that, and the split: {ratio, date, how}
  shares_yoy_weighted                                  weighted average shares, latest period over a year earlier, as the latest filing
                                                       restates them (a split does not move it)
                                                       (ratio 3 = 3-for-1; 0.1 = 1-for-10 reverse; how tagged or inferred)
  rpo, rpo_date, rpo_to_revenue                        remaining performance obligations: revenue contracted, not yet
                                                       recognised. The clearest "committed but not yet in the
                                                       income statement" number a filer reports.
Each value is None when the filer does not tag what it needs. TTM = latest annual + current YTD - prior YTD.

Point in time: fundamentals_as_of(f, date) is the same set as known on `date`: only facts with filed <= date
(so a restatement or recast filed later, a business sold and re-presented as discontinued, is not seen), and the
share count from the latest cover page filed on or before it. A backtest calls it with the date it is standing on.
Share classes: cover_counts() sums the classes a cover page reports for one date and filing.
"""
import datetime, math

D = datetime.date.fromisoformat
REV_TAGS = ["Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax", "SalesRevenueNet",
            "RevenueFromContractWithCustomerIncludingAssessedTax", "SalesRevenueGoodsNet"]

def _known(r, as_of):
    """The row had been filed by as_of (None: everything filed to date)."""
    return as_of is None or r.get("filed", "") <= as_of

def _rows(f, tags, unit="USD", ns="us-gaap", as_of=None):
    """Duration rows of the best tag (the one reported most recently), deduplicated by period.
    as_of: only what had been filed by that date, so a past point is not built from later restatements."""
    best = None
    for t in tags:
        rows = [r for u, rs in f.get(ns, {}).get(t, {}).get("units", {}).items() if u == unit for r in rs if r.get("start") and _known(r, as_of)]
        if rows and (best is None or max(r["end"] for r in rows) > max(r["end"] for r in best)): best = rows
    out, seen = {}, {}
    for r in best or []:
        k = (r["start"], r["end"])
        seen.setdefault(k, []).append(r["val"])
        if k not in out or r.get("filed", "") > out[k].get("filed", ""): out[k] = r
    for k, vals in seen.items():   # a later filing changed the figure: discontinued operations, restatement
        if min(vals) > 0 and max(vals) / min(vals) > 1.03: out[k] = dict(out[k], restated=True)
    return list(out.values())

def _days(r): return (D(r["end"]) - D(r["start"])).days
def _near(a, b, tol=12): return abs((D(a) - D(b)).days) <= tol
def _year_before(d): return (D(d) - datetime.timedelta(days=365)).isoformat()

def ttm(rows, shift=0):
    """Trailing twelve months ending at the latest period (shift=1: the twelve months a year earlier)."""
    if not rows: return None
    annual = sorted((r for r in rows if 330 <= _days(r) <= 400), key=lambda r: r["end"])
    end = max(r["end"] for r in rows)
    for _ in range(shift): end = _year_before(end)
    a = next((r for r in annual if _near(r["end"], end)), None)
    if a: return dict(val=a["val"], end=a["end"])
    a = next((r for r in reversed(annual) if r["end"] < end), None)
    if not a: return None
    ytd = next((r for r in rows if _near(r["end"], end) and _near(r["start"], (D(a["end"]) + datetime.timedelta(days=1)).isoformat(), 7)), None)
    prev = ytd and next((r for r in rows if _near(r["end"], _year_before(end)) and _days(r) and abs(_days(r) - _days(ytd)) <= 10), None)
    if not ytd or not prev: return None
    if any(r.get("restated") and r.get("filed", "") > a.get("filed", "") for r in (ytd, prev)):
        return None   # the annual figure predates the restatement: the sum would mix two bases
    return dict(val=a["val"] + ytd["val"] - prev["val"], end=end)

def ytd_yoy(rows):
    """Year-to-date versus the same period a year earlier, both as last reported (one comparable basis)."""
    cur = max((r for r in rows if _days(r) < 330), key=lambda r: (r["end"], _days(r)), default=None)
    if not cur: return None, None
    prev = next((r for r in rows if _near(r["end"], _year_before(cur["end"])) and abs(_days(r) - _days(cur)) <= 10), None)
    return cur, prev

def quarter(rows):
    qs = sorted((r for r in rows if 80 <= _days(r) <= 100), key=lambda r: r["end"])
    if not qs: return None, None
    q = qs[-1]
    p = next((r for r in qs if _near(r["end"], _year_before(q["end"]))), None)
    return q, p

def _instants(f, tag, unit, ns="us-gaap", as_of=None):
    rows = [r for u, rs in f.get(ns, {}).get(tag, {}).get("units", {}).items() if u == unit for r in rs if _known(r, as_of)]
    return sorted(rows, key=lambda r: (r["end"], r.get("filed", "")))

def cover_counts(f, as_of=None):
    """Cover-page share counts (dei:EntityCommonStockSharesOutstanding), one per (count date, filing) with the share
    classes of that filing summed: [{end, filed, accn, val, classes}], oldest first. as_of: only filed by then."""
    g = {}
    for r in _instants(f, "EntityCommonStockSharesOutstanding", "shares", ns="dei", as_of=as_of):
        if not r.get("val") or as_of is not None and not r.get("filed"): continue
        c = g.setdefault((r["end"], r.get("accn") or r.get("filed", "")), dict(end=r["end"], filed=r.get("filed", ""), accn=r.get("accn"), val=0, classes=0))
        c["val"] += r["val"]; c["classes"] += 1
    return sorted(g.values(), key=lambda c: (c["end"], c["filed"]))

SPLIT_RATIOS = (1.5, 2, 3, 4, 5, 6, 8, 10, 15, 20, 25, 30, 40, 50)

def split_tags(f, as_of=None):
    """Stock splits the filer tagged (us-gaap StockholdersEquityNoteStockSplitConversionRatio1): {date: [ratios]}.
    Values outside 1/50..50 are left out: some filers scale the ratio wrongly (10,000 for a 10-for-1)."""
    out = {}
    for u, rs in f.get("us-gaap", {}).get("StockholdersEquityNoteStockSplitConversionRatio1", {}).get("units", {}).items():
        for r in rs:
            v = r.get("val")
            if not _known(r, as_of) or not r.get("end") or not isinstance(v, (int, float)) or not (0.02 <= v <= 50) or v == 1: continue
            out.setdefault(r["end"], set()).add(float(v))
    return {d: sorted(v) for d, v in out.items()}

def restated_share_ratio(f, as_of=None):
    """Weighted average basic shares for the latest period over the same period a year earlier, both as the latest
    filing reports them. Filings restate earlier periods for a split, so this ratio moves only with real issuance."""
    rows = [r for u, rs in f.get("us-gaap", {}).get("WeightedAverageNumberOfSharesOutstandingBasic", {}).get("units", {}).items()
            if u == "shares" for r in rs if _known(r, as_of) and r.get("start") and r.get("val")]
    if not rows: return None
    acc = max(rows, key=lambda r: (r.get("filed", ""), r["end"])).get("accn")
    same = [r for r in rows if r.get("accn") == acc]
    cur = max(same, key=lambda r: (r["end"], -_days(r)))
    prior = [r for r in same if abs(_days(r) - _days(cur)) <= 20 and 300 <= (D(cur["end"]) - D(r["end"])).days <= 430]
    return cur["val"] / prior[0]["val"] if prior and prior[0]["val"] else None

def split_between(f, start, end, raw_ratio, as_of=None):
    """The stock split between two share-count dates that explains a raw count ratio: {ratio, date, how} or None.
    tagged: a split the filer tagged, dated after start and on or before end, that brings the change closer to flat and
    leaves one between -40% and +60% (a tagged ratio that does not explain the jump, such as a spin-off adjustment, is ignored).
    inferred: no tagged split, but the raw ratio is within 6% of a usual split ratio (or its inverse) while the
    weighted average shares the latest filing restates for both years moved less than 15%."""
    if not raw_ratio or raw_ratio <= 0: return None
    best = None
    for d, ks in split_tags(f, as_of).items():
        if not (start < d <= end): continue
        for k in ks:
            left = raw_ratio / k
            if not abs(math.log(left)) < abs(math.log(raw_ratio)): continue
            if 0.6 <= left <= 1.6 and (best is None or abs(math.log(left)) < abs(math.log(raw_ratio / best["ratio"]))):
                best = dict(ratio=k, date=d, how="tagged")
    if best: return best
    w = restated_share_ratio(f, as_of)
    if w is None or abs(w - 1) > 0.15: return None
    for k in SPLIT_RATIOS:
        for r in (k, 1 / k):
            if abs(raw_ratio / r - 1) <= 0.06: return dict(ratio=r, date=None, how="inferred")
    return None

def facts_as_of(f, date):
    """Company facts reduced to the rows filed on or before date (a row with no filing date is not known)."""
    return {ns: {t: {**tv, "units": {u: [r for r in rs if r.get("filed") and r["filed"] <= date] for u, rs in tv.get("units", {}).items()}}
                 for t, tv in tags.items()} for ns, tags in f.items()}

def fundamentals_as_of(f, date, cash=None):
    """fundamentals() as known on `date`: nothing filed later is used (restatements, recasts, later cover pages)."""
    g = facts_as_of(f, date)
    out = fundamentals(g, cash)
    cc = cover_counts(g, as_of=date)
    last = cc[-1] if cc else None
    out["shares"], out["shares_date"] = (last["val"], last["end"]) if last else (None, None)
    out["shares_filed"], out["share_classes"] = (last["filed"], last["classes"]) if last else (None, None)
    out["as_of"] = date
    out["latest_filing_seen"] = max((r["filed"] for tags in g.values() for tv in tags.values() for rs in tv["units"].values() for r in rs), default=None)
    return out

def fundamentals(f, cash=None):
    out = {}
    rev = _rows(f, REV_TAGS) or _rows(f, ["Revenue"], ns="ifrs-full")
    t0, t1 = ttm(rev), ttm(rev, 1)
    out["revenue_ttm"] = t0 and t0["val"]; out["revenue_ttm_end"] = t0 and t0["end"]
    out["revenue_ttm_prior"] = t1 and t1["val"]
    out["revenue_growth_ttm"] = (t0["val"] / t1["val"] - 1) if t0 and t1 and t1["val"] > 0 else None
    y, yp = ytd_yoy(rev)
    out["revenue_ytd"], out["revenue_ytd_end"] = (y["val"], y["end"]) if y else (None, None)
    out["revenue_ytd_yoy"] = (y["val"] / yp["val"] - 1) if y and yp and yp["val"] > 0 else None
    out["revenue_restated"] = any(r.get("restated") for r in rev if r["end"] >= _year_before(_year_before(max(r["end"] for r in rev))))
    q, p = quarter(rev)
    out["revenue_q"], out["revenue_q_end"] = (q["val"], q["end"]) if q else (None, None)
    out["revenue_q_yoy"] = (q["val"] / p["val"] - 1) if q and p and p["val"] > 0 else None
    gp = ttm(_rows(f, ["GrossProfit"]))
    out["gross_margin_ttm"] = gp["val"] / t0["val"] if gp and t0 and t0["val"] and gp["end"] == t0["end"] else None
    ni = ttm(_rows(f, ["NetIncomeLoss"]) or _rows(f, ["ProfitLoss"], ns="ifrs-full"))
    out["net_income_ttm"] = ni and ni["val"]
    ocf = ttm(_rows(f, ["NetCashProvidedByUsedInOperatingActivities", "NetCashProvidedByUsedInOperatingActivitiesContinuingOperations"]))
    capex = ttm(_rows(f, ["PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets"]))
    # capex that is not reported, or only for other months (a tag the filer stopped using: STM's ends in 2010),
    # is unknown, not zero and not current: the reference is the operating cash flow's twelve months (else revenue's)
    ref = ocf["end"] if ocf else t0 and t0["end"]
    if capex and ref and not _near(capex["end"], ref): capex = None
    out["ocf_ttm"] = ocf and ocf["val"]; out["capex_ttm"] = capex["val"] if capex else None
    out["fcf_ttm"] = (ocf["val"] - capex["val"]) if ocf and capex else None
    c = cash.get("val") if isinstance(cash, dict) else cash
    out["runway_years"] = (c / -out["fcf_ttm"]) if c is not None and out["fcf_ttm"] is not None and out["fcf_ttm"] < 0 else None
    w = restated_share_ratio(f)
    out["shares_yoy_weighted"] = w - 1 if w else None
    sh = cover_counts(f)
    if sh:
        last = sh[-1]; target = D(_year_before(last["end"]))
        old = min((r for r in sh if 300 <= (D(last["end"]) - D(r["end"])).days <= 430), key=lambda r: abs((D(r["end"]) - target).days), default=None)
        out["shares"], out["shares_date"] = last["val"], last["end"]
        raw = (last["val"] / old["val"]) if old and old["val"] else None
        sp = split_between(f, old["end"], last["end"], raw) if raw else None
        out["shares_yoy_raw"] = raw - 1 if raw else None
        out["split"] = sp
        out["shares_yoy"] = (raw / sp["ratio"] - 1) if sp else out["shares_yoy_raw"]
    rpo = _instants(f, "RevenueRemainingPerformanceObligation", "USD")
    if rpo and t0 and rpo[-1]["end"] >= _year_before(t0["end"]) or rpo and not t0 and out.get("revenue_q_end") and rpo[-1]["end"] >= _year_before(out["revenue_q_end"]):
        out["rpo"], out["rpo_date"] = rpo[-1]["val"], rpo[-1]["end"]
        out["rpo_to_revenue"] = rpo[-1]["val"] / t0["val"] if t0 and t0["val"] else None
    return out
