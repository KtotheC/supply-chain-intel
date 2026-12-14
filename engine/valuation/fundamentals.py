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
  shares, shares_yoy                                   change in cover-page shares outstanding over about a year (dilution):
                                                       the latest cover count over the one closest to 365 days earlier,
                                                       within COVER_PAIR_DAYS (330 to 400 days), with any stock split in
                                                       between taken out; None when there is no such pair
  shares_from, shares_from_date, shares_from_accn,     the two cover counts of that pair (count, count date, accession);
  shares_to, shares_to_date, shares_to_accn            shares_to is the latest cover count even when there is no pair
  shares_yoy_raw, split                                the change before that, and the split: {ratio, date, how}
  split_unresolved                                     why the raw change is a jump no split explains (SPLIT_UNRESOLVED;
                                                       shares_yoy is then None), else None
                                                       (ratio 3 = 3-for-1; 0.1 = 1-for-10 reverse; how tagged or inferred)
  shares_yoy_weighted                                  weighted average basic shares, latest period over a year earlier, as the
                                                       latest filing restates them (a split does not move it); used to infer
                                                       splits, never as the dilution figure
  shares_yoy_weighted_diluted, _basis                  the same for weighted average diluted shares (a different, lagging
                                                       measure, shown under its own label; never the dilution figure)
  latest_periodic                                      the latest 10-K, 10-Q, 20-F or 40-F the facts come from: {form, filed, accn}
  rpo, rpo_date, rpo_to_revenue                        remaining performance obligations: revenue contracted, not yet
                                                       recognised. The clearest "committed but not yet in the
                                                       income statement" number a filer reports.
Each value is None when the filer does not tag what it needs. TTM = latest annual + current YTD - prior YTD.

Point in time: fundamentals_as_of(f, date) is the same set as known on `date`: only facts with filed <= date
(so a restatement or recast filed later, a business sold and re-presented as discontinued, is not seen), and the
share count from the latest cover page filed on or before it. A backtest calls it with the date it is standing on.
Share classes: cover_counts() sums the classes a cover page reports for one date and filing.
"""
import datetime, json, math

D = datetime.date.fromisoformat
# a cover-page share count this many days before the latest one makes a year-on-year pair (the window of backlog pairs)
COVER_PAIR_DAYS = (330, 400)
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

def _restated_pair(f, tag, as_of=None, window=(300, 430), ns="us-gaap"):
    """(latest-period row, year-earlier row or None) of a weighted average share tag, both from the latest filing that
    reports it; (None, None) when the tag is absent."""
    rows = [r for u, rs in f.get(ns, {}).get(tag, {}).get("units", {}).items()
            if u == "shares" for r in rs if _known(r, as_of) and r.get("start") and r.get("val")]
    if not rows: return None, None
    acc = max(rows, key=lambda r: (r.get("filed", ""), r["end"])).get("accn")
    same = [r for r in rows if r.get("accn") == acc]
    cur = max(same, key=lambda r: (r["end"], -_days(r)))
    lo, hi = window
    prior = [r for r in same if abs(_days(r) - _days(cur)) <= 20 and lo <= (D(cur["end"]) - D(r["end"])).days <= hi]
    return cur, (prior[0] if prior and prior[0]["val"] else None)

def restated_share_ratio(f, as_of=None):
    """Weighted average basic shares for the latest period over the same period a year earlier, both as the latest
    filing reports them. Filings restate earlier periods for a split, so this ratio moves only with real issuance.
    Used to infer splits (split_between), never as the dilution figure."""
    cur, prior = _restated_pair(f, "WeightedAverageNumberOfSharesOutstandingBasic", as_of)
    return cur["val"] / prior["val"] if cur and prior else None

# weighted average share tags, in the order they are read to check a cover-page share jump (split_unresolved)
WEIGHTED_TAGS = (("us-gaap", "WeightedAverageNumberOfSharesOutstandingBasic"), ("us-gaap", "WeightedAverageNumberOfShareOutstandingBasicAndDiluted"),
                 ("us-gaap", "WeightedAverageNumberOfDilutedSharesOutstanding"), ("ifrs-full", "WeightedAverageShares"))

def weighted_ratio(f, as_of=None):
    """Weighted average shares for the latest period over the same period a year earlier, both as the latest filing
    reports them, from the first of WEIGHTED_TAGS the filer reports (basic, basic and diluted, diluted, IFRS); None when
    none has a year-earlier period. Like restated_share_ratio, a split does not move it."""
    for ns, tag in WEIGHTED_TAGS:
        cur, prior = _restated_pair(f, tag, as_of, ns=ns)
        if cur and prior: return cur["val"] / prior["val"]
    return None

def restatement_ratio(f, as_of=None):
    """How the latest filing restates the year-earlier period's weighted average shares: that period's figure as the
    latest filing reports it over the same period as first reported in an earlier filing, from the first of WEIGHTED_TAGS
    that has both. A split between the two filings moves it by the split ratio (3 for a 3-for-1, 1/3 for a 1-for-3);
    issuance does not. None when the period was not reported earlier."""
    for ns, tag in WEIGHTED_TAGS:
        cur, prior = _restated_pair(f, tag, as_of, ns=ns)
        if not prior: continue
        first = [r for u, rs in f.get(ns, {}).get(tag, {}).get("units", {}).items() if u == "shares" for r in rs
                 if _known(r, as_of) and r.get("start") == prior["start"] and r.get("end") == prior["end"] and r.get("val")
                 and (r.get("filed") or "") < (prior.get("filed") or "")]
        if first: return prior["val"] / min(first, key=lambda r: r.get("filed") or "")["val"]
    return None

def _usual_ratio(x, tol=0.06):
    """The usual split ratio (SPLIT_RATIOS or its inverse) within tol of x, or None."""
    if not x or x <= 0: return None
    for k in SPLIT_RATIOS:
        for r in (k, 1 / k):
            if abs(x / r - 1) <= tol: return r
    return None

def weighted_diluted_change(f, as_of=None):
    """(change, basis) of weighted average diluted shares, the latest period over the same period a year earlier
    (330 to 400 days), both as the latest filing reports them; (None, None) when not reported. A lagging measure of a
    different thing from cover-page shares outstanding: shown under its own label, never the dilution figure."""
    cur, prior = _restated_pair(f, "WeightedAverageNumberOfDilutedSharesOutstanding", as_of, window=COVER_PAIR_DAYS)
    if not cur or not prior: return None, None
    return cur["val"] / prior["val"] - 1, (f"weighted average diluted shares, {cur['start']} to {cur['end']} against {prior['start']} "
                                            f"to {prior['end']}, as reported in {cur.get('accn')}")

PERIODIC_FORMS = ("10-K", "10-Q", "10-KT", "10-QT", "20-F", "40-F")

def latest_periodic(f):
    """The latest annual or quarterly report the facts come from: {form, filed, accn}, or None. Amendments do not count."""
    best = None
    for tags in f.values():
        for tv in tags.values():
            for rs in (tv.get("units") or {}).values():
                for r in rs:
                    if r.get("form") in PERIODIC_FORMS and r.get("filed") and (best is None or (r["filed"], r.get("accn") or "") > (best["filed"], best["accn"] or "")):
                        best = dict(form=r["form"], filed=r["filed"], accn=r.get("accn"))
    return best

def split_between(f, start, end, raw_ratio, as_of=None):
    """The stock split between two share-count dates that explains a raw count ratio: {ratio, date, how} or None.
    tagged: a split the filer tagged, dated after start and on or before end, that brings the change closer to flat and
    leaves one between -40% and +60% (a tagged ratio that does not explain the jump, such as a spin-off adjustment, is ignored).
    inferred: no tagged split, but the raw ratio is within 6% of a usual split ratio (or its inverse) while the
    weighted average shares the latest filing restates for both years moved less than 15%, and the latest filing restates
    the year-earlier weighted average shares by that ratio, within 6% (restatement_ratio): a filing must show the split.
    A count that grew by about half with no restatement (Borqs, 2024 to 2025) is issuance, not a 3-for-2 split."""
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
    r = _usual_ratio(raw_ratio)
    o = restatement_ratio(f, as_of) if r else None
    if r and o and abs(o / r - 1) <= 0.06: return dict(ratio=r, date=None, how="inferred")
    return None

# a cover-page count that fell below half, or more than tripled, in a year with no split to explain it is a jump unless the
# weighted average shares the latest filing reports moved the same way (fell below 0.75x, or rose above 1.5x)
JUMP_DOWN, JUMP_UP, CONFIRM_DOWN, CONFIRM_UP = 0.5, 3.0, 0.75, 1.5
# common split ratios: a count change within EXACT_SPLIT_TOL of one of these (or its inverse) with no restatement data to
# tell a split from issuance is not read as dilution (+100% for an untagged 2-for-1 split)
COMMON_SPLITS, EXACT_SPLIT_TOL = (2, 3, 4, 5, 10), 0.02

def exact_split_ratio(x, tol=EXACT_SPLIT_TOL):
    """The common split ratio (COMMON_SPLITS or its inverse: 2, 1/2, 3, 1/3, ...) within tol of the count ratio x, or None."""
    if not x or x <= 0: return None
    for k in COMMON_SPLITS:
        for r in (k, 1 / k):
            if abs(x / r - 1) <= tol: return r
    return None

def split_unresolved(f, raw_ratio, as_of=None):
    """Why a raw cover-page count ratio with no split found (split_between None) cannot be read as issuance or buybacks
    (SPLIT_UNRESOLVED), or None when it can. Unresolved:
      the count fell below JUMP_DOWN of the earlier count (a halving is a reverse split, not a buyback) and the weighted
      average shares (weighted_ratio) did not fall below CONFIRM_DOWN, or are not reported;
      the count rose above JUMP_UP times the earlier count and the weighted average shares did not rise above CONFIRM_UP,
      or are not reported;
      the count ratio is within 2% of a common split ratio (2, 3, 4, 5, 10 or the inverse: exact_split_ratio) and no
      filing restates the year-earlier weighted average shares (restatement_ratio None), so nothing tells an untagged split
      from issuance or buybacks;
      the latest filing restates the year-earlier weighted average shares by a usual split ratio (restatement_ratio): a
      split happened that the cover counts do not show cleanly."""
    if not raw_ratio or raw_ratio <= 0: return None
    w = weighted_ratio(f, as_of)
    # worded "share count change", not "shares rose/fell": the public-file scrub reads the latter as a share price move
    wtxt = (f"weighted average share count change {w - 1:+.1%}" if w else "no weighted average share figure to confirm it")
    if raw_ratio < JUMP_DOWN and (w is None or w >= CONFIRM_DOWN):
        return f"unexplained cover-page share count change {raw_ratio - 1:+.1%} in a year (no split on file explains it; needs a filing check); {wtxt}"
    if raw_ratio > JUMP_UP and (w is None or w <= CONFIRM_UP):
        return f"unexplained cover-page share count change {raw_ratio - 1:+.1%} in a year (no split on file explains it; needs a filing check); {wtxt}"
    o = restatement_ratio(f, as_of)
    x = exact_split_ratio(raw_ratio)
    if x and o is None:
        kind = f"{x:g}-for-1 split" if x >= 1 else f"1-for-{1 / x:g} reverse split"
        return (f"cover-page share count change {raw_ratio - 1:+.1%} in a year, the ratio of a {kind}, and no filing restates the "
                f"year-earlier weighted average shares to tell a split from issuance")
    k = _usual_ratio(o)
    if k:
        return (f"the latest filing restates the year-earlier weighted average shares by {o:.3g}x, a split ratio, but no split "
                f"explains the cover-page change of {raw_ratio - 1:+.1%}")
    return None

def _pair_fields(f, last, old):
    out = {}
    out["shares"], out["shares_date"] = last["val"], last["end"]
    out["shares_to"], out["shares_to_date"], out["shares_to_accn"] = last["val"], last["end"], last.get("accn")
    out["shares_from"], out["shares_from_date"], out["shares_from_accn"] = (old["val"], old["end"], old.get("accn")) if old else (None, None, None)
    raw = (last["val"] / old["val"]) if old and old["val"] else None
    sp = split_between(f, old["end"], last["end"], raw) if raw else None
    out["shares_yoy_raw"] = raw - 1 if raw else None
    out["split"] = sp
    out["split_unresolved"] = split_unresolved(f, raw) if raw and not sp else None
    out["shares_yoy"] = None if out["split_unresolved"] else (raw / sp["ratio"] - 1) if sp else out["shares_yoy_raw"]
    return out

def _closest(rows, last, key="end"):
    """The row whose date is closest to 365 days before last's, within COVER_PAIR_DAYS; None when there is none."""
    lo, hi = COVER_PAIR_DAYS
    target = D(_year_before(last[key]))
    return min((r for r in rows if lo <= (D(last[key]) - D(r[key])).days <= hi), key=lambda r: abs((D(r[key]) - target).days), default=None)

def periodic_filings(f):
    """The periodic reports (10-K, 10-Q, 20-F, 40-F, 10-KT, 10-QT; no amendment) the facts come from: [{form, filed, accn}],
    newest first."""
    seen = {}
    for tags in f.values():
        for tv in tags.values():
            for rs in (tv.get("units") or {}).values():
                for r in rs:
                    if r.get("form") in PERIODIC_FORMS and r.get("filed") and r.get("accn"):
                        seen.setdefault(r["accn"], dict(form=r["form"], filed=r["filed"], accn=r["accn"]))
    return sorted(seen.values(), key=lambda x: (x["filed"], x["accn"]), reverse=True)

def stale_cover_fact(f, sh=None):
    """True when the latest periodic report does not carry the undimensioned dei:EntityCommonStockSharesOutstanding count
    (the filer gives its cover count only per share class, which company facts leave out): the latest undimensioned count
    is then older than the latest report."""
    sh = cover_counts(f) if sh is None else sh
    lp = latest_periodic(f)
    if not lp: return False
    if any(c.get("accn") == lp["accn"] for c in sh): return False
    return not sh or (sh[-1].get("filed") or "") < lp["filed"]

def _page_count(cik, fl, get):
    """A cover page's count as a share-count row ({end, filed, accn, val, classes, form, how, url, left_out}), or None."""
    from engine.ingestion.sec import cover as CV
    sc = CV.share_counts(cik, fl["accn"], get)
    sm = CV.summed_count(sc)
    if not sm: return None
    return dict(end=sm["date"], filed=fl["filed"], accn=fl["accn"], val=sm["val"], classes=max(1, len(sm["classes"])), form=fl["form"],
                how=sm["how"], url=sc["url"], left_out=sm["left_out"], source="cover page", counts=sm.get("counts") or [])

ANNUAL = ("10-K", "20-F", "40-F", "10-KT")

def class_terms(cik, accn, get):
    """{terms, cite} of how a filer's classes of common stock compare (engine.ingestion.sec.cover.conversion_terms), read from
    the primary document of filing accn, else from that of the latest annual report filed on or before it (a 10-Q need not
    repeat the terms). Each document is read through get (engine.ingestion.sec.http.fetch: the local SEC cache first). None
    when neither document states them or cannot be read."""
    from engine.ingestion.sec import cover as CV
    try:
        sub = json.loads(get(f"https://data.sec.gov/submissions/CIK{int(cik):010d}.json") or b"{}")
    except Exception:
        return None
    r = (sub.get("filings") or {}).get("recent") or {}
    rows = list(zip(r.get("accessionNumber") or [], r.get("form") or [], r.get("filingDate") or [], r.get("primaryDocument") or []))
    me = next((x for x in rows if x[0] == accn), None)
    if not me: return None
    ann = next((x for x in rows if x[1] in ANNUAL and x[2] <= me[2] and x[0] != accn), None)
    for a, form, day, doc in [me] + ([ann] if ann else []):
        if not doc: continue
        try: terms = CV.conversion_terms(CV.doc_text(get(CV.filing_base(cik, a) + str(doc).split("/")[-1]) or b""))
        except Exception: continue
        if terms: return dict(terms=terms, cite=f"{form} {a}")
    return None

def _row_text(r):
    if r.get("source") == "cover page":
        return (f"{r['form']} {r['accn']} cover page ({r['how']}" + (f"; left out: {', '.join(r['left_out'])}" if r.get("left_out") else "") + ")")
    if r.get("source") == "us-gaap":
        return f"{r.get('form') or 'filing'} {r['accn']} (us-gaap CommonStockSharesOutstanding, balance-sheet count)"
    return f"{r.get('form') or 'filing'} {r.get('accn')} (dei:EntityCommonStockSharesOutstanding, no class given)"

def cover_change(f, cik=None, get=None):
    """The cover-page share fields of fundamentals(): shares, shares_date, shares_to/_date/_accn (the latest cover count),
    shares_from/_date/_accn (the count closest to 365 days earlier within COVER_PAIR_DAYS, or None), shares_yoy_raw, split
    and shares_yoy. {} when the filer tags no cover count.

    Company facts carry only the undimensioned dei:EntityCommonStockSharesOutstanding. A filer that gives its cover count per
    share class (Vishay's common and Class B; USA Rare Earth's common beside a preferred class) has no current undimensioned
    count, so with cik and get (engine.ingestion.sec.http.fetch) the counts are read from the cover pages themselves
    (engine.ingestion.sec.cover.share_counts) when the undimensioned count is stale (stale_cover_fact) or has no partner 330
    to 400 days earlier: the latest periodic report's cover page, and the cover page of a periodic report filed about a year
    before it; the classes of the issuer's own equity are summed (a preferred class, or another entity's count, is left out
    and named). The two sides must count the same number of classes (an earlier cover with one undimensioned count is not set
    against a later sum of two classes). Only when no cover page can be read for the latest report is us-gaap
    CommonStockSharesOutstanding used, at the balance-sheet date. shares_count_basis says which counts were used: the form,
    accession and classes of each side (None when the undimensioned counts were used as they are)."""
    sh = cover_counts(f)
    base = _pair_fields(f, sh[-1], _closest(sh, sh[-1])) if sh else {}
    if base: base["shares_count_basis"] = None
    if not (cik and get): return base
    stale = stale_cover_fact(f, sh)
    if not stale and (not base or base.get("shares_from") is not None): return base
    pf = periodic_filings(f)
    if not pf: return base
    cache = {}
    def page(fl):
        if fl["accn"] not in cache: cache[fl["accn"]] = _page_count(cik, fl, get)
        return cache[fl["accn"]]
    if stale:
        last = page(pf[0])
        if last is None:          # no cover count to read for the latest report: the balance-sheet count, with its basis
            us = [dict(r, source="us-gaap") for r in _instants(f, "CommonStockSharesOutstanding", "shares") if r.get("val") and r.get("accn")]
            if not us: return base
            last, old = us[-1], _closest(us, us[-1])
            out = _pair_fields(f, last, old)
            out["shares_count_basis"] = (f"no cover-page share count could be read for the latest report ({pf[0]['form']} {pf[0]['accn']}) and the "
                                         f"undimensioned cover count is stale ({sh[-1]['end'] if sh else 'none'}): us-gaap "
                                         f"CommonStockSharesOutstanding at the balance-sheet date, {_row_text(last)}"
                                         + (f" against {_row_text(old)}" if old else ""))
            return out
    else:
        last = dict(sh[-1], source="dei", form=next((x["form"] for x in pf if x["accn"] == sh[-1].get("accn")), None))
    lo, hi = COVER_PAIR_DAYS
    form_of = lambda a: next((x["form"] for x in pf if x["accn"] == a), None)
    def earlier(last):
        """(the comparable count about a year before last, the counts in the window): cover pages of periodic reports filed
        about a year before, and undimensioned counts dated in the window; the same number of classes as last."""
        lfiled = D(last["filed"]) if last.get("filed") else D(last["end"])
        near = [x for x in pf if 300 <= (lfiled - D(x["filed"])).days <= 430]
        cands = [r for r in (page(x) for x in sorted(near, key=lambda x: abs((lfiled - D(x["filed"])).days - 365))) if r]
        have = {r["accn"] for r in cands}
        cands += [dict(r, source="dei", form=form_of(r.get("accn"))) for r in sh if r.get("accn") not in have]
        inwin = [r for r in cands if r.get("end") and lo <= (D(last["end"]) - D(r["end"])).days <= hi]
        return _closest([r for r in inwin if r.get("classes", 1) == last.get("classes", 1)], last), inwin
    old, inwin = earlier(last)
    note = ""
    if not old and not stale and last.get("accn") != pf[0]["accn"]:
        # the latest count comes from a filing that is not a periodic report (a registration statement) and has no partner
        # a year earlier: the latest periodic report's count is used instead
        alt = next((dict(r, source="dei", form=pf[0]["form"]) for r in sh if r.get("accn") == pf[0]["accn"]), None) or page(pf[0])
        if alt:
            o2, w2 = earlier(alt)
            if o2:
                note = f"the latest count ({_row_text(last)}, {last['end']}) has no count a year before it; "
                last, old, inwin = alt, o2, w2
    classes = ""
    if last.get("source") == "cover page" and last.get("classes", 1) > 1:
        # two or more classes of common stock: added only as a filing says they compare (cover.class_equivalents)
        from engine.ingestion.sec import cover as CV
        tr = class_terms(cik, last["accn"], get)
        eq = CV.class_equivalents(last.get("counts"), tr["terms"]) if tr else None
        eo = CV.class_equivalents(old.get("counts"), tr["terms"]) if tr and old and old.get("source") == "cover page" else None
        if eq and (old is None or (eo and eo["target"] == eq["target"])):
            how = lambda r: r["how"].replace("sum of the classes", "classes") if any(v != 1 for v in eq["ratios"].values()) else r["how"]
            last, old = dict(last, val=eq["val"], how=how(last)), (dict(old, val=eo["val"], how=how(old)) if old else None)
            classes = f"; {eq['how']}, as {tr['cite']} states: \"{eq['quote']}\""
        else:
            classes = ("; the classes are not added: no filing read (" + (tr["cite"] if tr else f"{last['form']} {last['accn']} and the annual report before it")
                       + ") states a conversion ratio or equal economic rights between them, so no share change is given")
            last, old = dict(last), None
    out = _pair_fields(f, last, old)
    if classes.startswith("; the classes are not added"): out.update(shares_yoy=None, shares_yoy_raw=None, split=None, split_unresolved=None)
    out["shares_count_basis"] = (f"undimensioned cover count stale (latest {sh[-1]['end']}, {sh[-1].get('accn')}); " if stale and sh else
                                 "no undimensioned cover count; " if stale else "") + note + f"latest: {_row_text(last)}" + (
        f"; a year earlier: {_row_text(old)}" if old else
        f"; no comparable count a year earlier (cover counts 330 to 400 days earlier give {', '.join(str(r.get('classes', 1)) for r in inwin)} "
        f"class(es), the latest {last.get('classes', 1)})" if inwin else "") + classes
    return out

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

def fundamentals(f, cash=None, cik=None, get=None):
    """The figures listed in the module docstring. cik and get (engine.ingestion.sec.http.fetch): read the cover pages for
    the share counts when the undimensioned cover count is stale (cover_change)."""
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
    out["shares_yoy_weighted_diluted"], out["shares_weighted_diluted_basis"] = weighted_diluted_change(f)
    out.update(cover_change(f, cik, get))
    out["latest_periodic"] = latest_periodic(f)
    rpo = _instants(f, "RevenueRemainingPerformanceObligation", "USD")
    if rpo and t0 and rpo[-1]["end"] >= _year_before(t0["end"]) or rpo and not t0 and out.get("revenue_q_end") and rpo[-1]["end"] >= _year_before(out["revenue_q_end"]):
        out["rpo"], out["rpo_date"] = rpo[-1]["val"], rpo[-1]["end"]
        out["rpo_to_revenue"] = rpo[-1]["val"] / t0["val"] if t0 and t0["val"] else None
    return out
