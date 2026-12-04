"""Current and historical valuation from daily prices plus SEC filings.

For each quarter end over the last five years (and for today):
  as reported      a quarter-end point uses only what had been filed by the quarter's own 10-Q/10-K
                   ("fundamentals_filed"): later restatements and recasts (a business sold) do not
                   reach back into the history, which is compared with what the market saw then
  shares           quarter ends: shares outstanding at the balance sheet date (us-gaap
                   CommonStockSharesOutstanding, checked against the cover-page counts), else the
                   last cover-page count (dei:EntityCommonStockSharesOutstanding) dated on or before
                   the quarter end, so shares issued after the quarter end are not paired with cash
                   that is not yet on the balance sheet. Today: the latest cover-page count.
  diluted shares   us-gaap:WeightedAverageNumberOfDilutedSharesOutstanding for the quarter (for a fiscal
                   year end, where the 10-K gives none, the year's); dropped as implausible when more than
                   1.5x or less than 0.1x the shares (scaling errors, another share basis)
  splits           every share count is put on the share basis of the price date with the provider's
                   split factors (prices are unadjusted closes); without split factors none is assumed
  market cap       close x shares;  fully diluted market cap: close x max(shares, diluted shares)
                   (+ shares a customer convertible note would convert into, today only); unknown when
                   the diluted count is unknown
  enterprise value fully diluted market cap + debt + noncontrolling interests - cash and short-term
                   investments (same quarter end). Noncontrolling interests matter where outside investors
                   own part of a subsidiary (AXT's Tongmei). Debt is built without double counting (see
                   debt_at). Unknown debt, cash or diluted shares leave EV unknown (listed in "unknown"),
                   never zero; noncontrolling interests and short-term investments that are not reported
                   are taken as none. A customer note counted in today's conversion shares is taken out of
                   debt (converted, it is no longer owed).
  EV / revenue     revenue TTM at that quarter end
  EV / EBITDA      EBITDA TTM = operating income + depreciation and amortization
  FCF yield        (operating cash flow - capex) TTM / market cap; unknown when capex is unknown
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
# cash and equivalents; the tag that includes restricted cash (and customer funds) only when nothing else is reported
CASH = ["CashAndCashEquivalentsAtCarryingValue", "Cash", "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents"]
STI = ["ShortTermInvestments", "MarketableSecuritiesCurrent", "AvailableForSaleSecuritiesDebtSecuritiesCurrent"]
# Debt tags. Filers report totals next to their own parts (DebtCurrent = current maturities of long-term debt +
# short-term borrowings; LongTermDebt = noncurrent + current maturities; ConvertibleNotesPayable includes
# ConvertibleNotesPayableCurrent) and tag one amount under two names, in one slot or across slots, so debt_at
# takes one figure per slot, checks the slots against each other (see debt_at) and counts an amount once.
LTD_NONCURRENT = ["LongTermDebtNoncurrent", "LongTermDebtAndCapitalLeaseObligations"]
LTD_CURRENT = ["LongTermDebtCurrent", "LongTermDebtAndCapitalLeaseObligationsCurrent"]
LTD_TOTAL = ["LongTermDebt", "LongTermDebtAndCapitalLeaseObligationsIncludingCurrentMaturities"]
DEBT_CURRENT = ["DebtCurrent"]
SHORT = ["ShortTermBorrowings"]
# parts, read only when the slot's aggregate is not reported; an inner list is one item under alternative names
SHORT_PARTS = [["LinesOfCreditCurrent"], ["CommercialPaper"], ["NotesPayableCurrent"], ["LoansPayableCurrent"],
               ["ShortTermBankLoansAndNotesPayable"], ["ShortTermNonBankLoansAndNotesPayable"], ["OtherShortTermBorrowings"], ["BridgeLoan"],
               ["LoansPayableToBankCurrent"], ["NotesPayableToBankCurrent"], ["OtherLoansPayableCurrent"], ["OtherNotesPayableCurrent"]]
CURRENT_PARTS = [["ConvertibleNotesPayableCurrent", "ConvertibleDebtCurrent"], ["SeniorNotesCurrent"], ["SecuredDebtCurrent"],
                 ["UnsecuredDebtCurrent"], ["OtherLongTermDebtCurrent"]]
NONCURRENT_PARTS = [["ConvertibleDebtNoncurrent", "ConvertibleLongTermNotesPayable", "ConvertibleSubordinatedDebtNoncurrent"],
                    ["SeniorLongTermNotes"], ["LongTermNotesPayable"], ["OtherLongTermNotesPayable"], ["NotesPayableToBankNoncurrent"],
                    ["LongTermLoansPayable"], ["LongTermLoansFromBank"], ["OtherLoansPayableLongTerm"], ["LongTermLineOfCredit"],
                    ["SecuredLongTermDebt"], ["UnsecuredLongTermDebt"], ["OtherLongTermDebtNoncurrent"], ["ConstructionLoanNoncurrent"]]
# the filer's own whole-debt total (long + short term): a floor for the lines above, and the answer when no line is tagged
DEBT_ALL = ["DebtLongtermAndShorttermCombinedAmount", "DebtAndCapitalLeaseObligations"]
# last resort when no line and no whole-debt total is tagged: instrument totals (current + noncurrent)
INSTRUMENT_TOTALS = [["ConvertibleNotesPayable", "ConvertibleDebt"], ["SeniorNotes"], ["NotesPayable"], ["LoansPayable"],
                     ["LineOfCredit"], ["SecuredDebt"], ["UnsecuredDebt"], ["OtherLongTermDebt"], ["OtherLoansPayable"]]
DA = ["DepreciationDepletionAndAmortization", "DepreciationAndAmortization", "DepreciationAmortizationAndAccretionNet", "Depreciation"]
OCF = ["NetCashProvidedByUsedInOperatingActivities", "NetCashProvidedByUsedInOperatingActivitiesContinuingOperations"]
CAPEX = ["PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets"]
DILUTED_RANGE = (0.1, 1.5)   # plausible diluted / basic shares

def _days(r): return (D(r["end"]) - D(r["start"])).days

def ttm_at(rows, end):
    rs = [r for r in rows if r["end"] <= end]
    t = ttm(rs) if rs else None
    return t["val"] if t and abs((D(t["end"]) - D(end)).days) <= 12 else None

def instant_at(f, tags, end, unit="USD", tol=12, as_of=None):
    for t in tags:
        rows = [r for r in _instants(f, t, unit, as_of=as_of) if abs((D(r["end"]) - D(end)).days) <= tol]
        if rows: return rows[-1]["val"]
    return None

def _same(a, b, tol=0.001):
    """Two amounts that are one item tagged twice (equal, give or take rounding)."""
    return a is not None and b is not None and abs(a - b) <= tol * max(abs(a), abs(b))

def _distinct(vals, skip=()):
    """Sum of the amounts; one equal to an amount already counted (or in skip) is the same item under
    another name and is counted once. None when there are no amounts."""
    if not vals: return None
    seen, total = [x for x in skip if x], 0
    for v in vals:
        if v and any(_same(v, x) for x in seen): continue
        seen.append(v); total += v
    return total

def _liabilities(g):
    """(total liabilities, current liabilities). Total: Liabilities, else total liabilities and equity less
    equity (with noncontrolling interests). Not current + noncurrent liabilities: utilities report long-term
    debt outside their "noncurrent liabilities" subtotal (PEG)."""
    liab, lse = g(["Liabilities"]), g(["LiabilitiesAndStockholdersEquity"])
    eq = g(["StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest", "StockholdersEquity"])
    if liab is None and lse is not None and eq is not None: liab = lse - eq
    return liab, g(["LiabilitiesCurrent"])

PART_TOL = 0.02   # a figure more than 2% above another cannot be one of its parts

def debt_at(f, end, as_of=None):
    """Debt at a balance sheet date: noncurrent long-term debt + current debt, each item once.

    noncurrent  LongTermDebtNoncurrent; else LongTermDebt less the current maturities it includes; else the
                noncurrent parts (convertible notes, notes, loans, credit lines, ...). A LongTermDebt tagged with
                only a DebtCurrent or current-part line next to it is the noncurrent line (ADBE, BIIB), unless it is
                more than the noncurrent liabilities (then it includes that line: EMMA); one equal to a current
                line is that line (MOBX, SUPX).
    current     current maturities of long-term debt (the larger LongTermDebtCurrent alternative, else the current
                parts) + short-term borrowings (ShortTermBorrowings, else its parts: credit lines, commercial paper,
                short-term notes and loans); or DebtCurrent when it is the whole of them.
    LongTermDebt is long-term debt including its current maturities, so LongTermDebt - noncurrent are the
    maturities: the current figure equal to them is that one item wherever it is tagged (DOV, PH, SBC), and
    LongTermDebt is a floor when they are tagged narrower or not at all (TRGP; it may be the principal, before
    unamortized discount). Short-term items that fit in what LongTermDebt holds beyond the tagged maturities are
    taken as inside it (NDSN's commercial paper), and the rest is not counted as current debt (HLIO's credit line).
    One amount tagged under two names is counted once. A DebtCurrent or ShortTermBorrowings smaller than another
    figure of its kind is a single line and is added as one (AKOM), but not when it is the maturities under
    another name (MTRN: then larger "parts" are footnote figures). A LongTermDebtCurrent alternative covering
    the maturities and the short-term borrowings is the whole current line (PH). A current figure equal to the
    noncurrent debt and above all current liabilities is the noncurrent item tagged twice (ALUR, TECH).
    The filer's whole-debt total (DebtLongtermAndShorttermCombinedAmount) is a floor: lines summing to less
    missed some (custom tags, a separate credit line); when LongTermDebt equals it, LongTermDebt was the
    whole debt and nothing is added to it. Debt above total liabilities (else liabilities and equity less
    equity), or current debt above current liabilities, is a tagging or scaling error: None.
    None when no debt tag is reported at that date: unknown, not zero. An explicit 0 is a 0."""
    total, cur, lt_all = _debt_lines(f, end, as_of)
    g = lambda tags: instant_at(f, tags, end, as_of=as_of)
    whole = g(DEBT_ALL)
    if whole is not None and (total is None or total < whole or (lt_all is not None and abs(lt_all - whole) <= 0.005 * whole)):
        total, cur = whole, None
    if total is None: total = _distinct([v for v in map(g, INSTRUMENT_TOTALS) if v is not None])
    if total is None: total = g(["DebtInstrumentCarryingAmount"])
    if total is None: return None
    liab, lc = _liabilities(g)
    if liab is not None and total > liab * 1.001: return None
    if cur is not None and lc is not None and cur > lc * 1.001: return None
    return total

def _debt_lines(f, end, as_of):
    """(debt from the balance sheet lines, the current debt in it, LongTermDebt as tagged); see debt_at."""
    g = lambda tags: instant_at(f, tags, end, as_of=as_of)
    vals = lambda groups: [v for v in map(g, groups) if v is not None]
    nc, lt_all, dc, st = g(LTD_NONCURRENT), g(LTD_TOTAL), g(DEBT_CURRENT), g(SHORT)
    ltc = [v for v in (g([t]) for t in LTD_CURRENT) if v is not None]   # one slot under alternative names
    sp, cp, npv = vals(SHORT_PARTS), vals(CURRENT_PARTS), _distinct(vals(NONCURRENT_PARTS))
    same = lambda v, xs: v is not None and any(_same(v, x) for x in xs if x is not None)
    # a "current" figure equal to the noncurrent debt and larger than all current liabilities is the noncurrent
    # item tagged twice (ALUR's convertible notes, TECH's credit line), not current debt
    lc, nc0 = g(["LiabilitiesCurrent"]), nc if nc is not None else npv
    twice = lambda v: v is not None and lc is not None and nc0 is not None and v > lc * 1.001 and _same(v, nc0)
    ltc, sp, cp = [v for v in ltc if not twice(v)], [v for v in sp if not twice(v)], [v for v in cp if not twice(v)]
    dc, st = (None if twice(dc) else dc), (None if twice(st) else st)
    # current maturities as tagged: the larger LongTermDebtCurrent alternative, else the current parts
    cm = max(ltc) if ltc else _distinct(cp, skip=[st] + sp)
    # DebtCurrent is the whole current debt, unless another current figure is larger: then it is one line (AKOM, PH)
    dc_whole = dc is not None and not any(v > dc * (1 + PART_TOL) for v in [cm, st] + ltc + sp + cp if v is not None)
    ltd = lt_all
    if nc is None and ltd is not None:
        if same(ltd, [dc, st, cm] + ltc + sp): nc = npv or 0     # LongTermDebt is a current line (MOBX, SUPX)
        elif ltc and ltd < cm * (1 - PART_TOL): nc, ltd = ltd, None   # too small to include LongTermDebtCurrent: the noncurrent line
        elif ltc: nc = ltd - cm                                   # LongTermDebt includes LongTermDebtCurrent
        elif npv is not None: nc = npv                            # noncurrent parts; LongTermDebt holds the rest (SBC, RGTI)
        else:
            line = dc if dc is not None else cm
            liab, lc = _liabilities(g)
            if line is not None and liab is not None and lc is not None and ltd > (liab - lc) * 1.001:
                nc = max(ltd - line, 0)   # more than the noncurrent liabilities: it includes the current line (EMMA)
            else:   # the noncurrent line next to a current one (ADBE, BIIB), or all of it with none tagged
                nc, ltd = ltd, None
    if nc is None: nc = npv
    used = []   # current figures LongTermDebt already holds (counted once, in cm)
    if nc is not None and ltd is not None and ltd - nc > 0.001 * ltd:
        implied = ltd - nc   # LongTermDebt = noncurrent + current maturities
        tol = max(0.01 * implied, 0.001 * ltd)
        hit = next((v for v in ltc + [cm, dc, st] + sp if v is not None and abs(v - implied) <= tol), None)
        if hit is not None: used, cm = [hit], max(implied, hit)
        elif cm is not None and cm > implied or dc_whole and dc > implied:
            pass   # the maturities are inside a wider current figure (finance leases; ITW, BA: DebtCurrent)
        else:   # a floor: maturities under a custom tag (TRGP), short-term items it includes (NDSN's commercial paper)
            used = [v for v in ltc + [cm, dc] if v is not None and v <= implied * (1 + PART_TOL)]
            inside, gap = max(used, default=0), implied - max(used, default=0) + tol
            for v in [st] + sp:
                if v is not None and not same(v, used) and v <= gap: used.append(v); gap -= v; inside += v
            # the rest of LongTermDebt is counted, but not as current debt: it may be a long-term credit line (HLIO)
            nc, cm = nc + max(implied - inside, 0), inside if used else cm
    if dc_whole:
        cur = max(dc, cm or 0)
    else:
        counted = [cm] + ltc + used
        line = dc if dc is not None and not same(dc, counted) else None   # DebtCurrent as a single line
        counted.append(dc)
        if st is not None and same(st, counted): short = 0   # the maturities under another name (DOV, MTRN)
        elif st is not None and any(v > st * (1 + PART_TOL) for v in sp if not same(v, counted)):
            short = st + _distinct(sp, skip=counted + [st])   # a single line next to larger short-term lines
        else: short = st if st is not None else _distinct(sp, skip=counted)
        parts = [x for x in (cm, short, line) if x is not None]
        cur = sum(parts) if parts else None
        for u in ltc:   # an alternative covering maturities and short-term borrowings is the whole current line (PH)
            if cur is not None and u > (cm or 0) * (1 + PART_TOL) and u >= cur * (1 - PART_TOL): cur = max(cur, u)
    total = (nc or 0) + (cur or 0) if nc is not None or cur is not None else None
    return total, cur, lt_all

def split_adjust(prices, val, basis, to):
    """A share count on the share basis of date `basis`, put on the basis of date `to` with the
    provider's split factors ("split" on the first trading day after a split; none given: unchanged)."""
    if val is None or not basis or not to or basis == to: return val
    lo, hi = sorted((basis, to))
    k = 1.0
    for p in prices:
        s = p.get("split")
        if s and s != 1 and lo < p["date"] <= hi: k *= s
    return val * k if basis < to else val / k

def reported_by(f, end):
    """Filing date of the quarter's own report: the first filing with revenue for a period ending then."""
    ds = [r.get("filed", "") for t in REV_TAGS for u, rs in f.get("us-gaap", {}).get(t, {}).get("units", {}).items() if u == "USD"
          for r in rs if r.get("start") and r.get("filed") and abs((D(r["end"]) - D(end)).days) <= 12]
    return min(ds) if ds else None

def shares_at(f, end, as_of=None, prices=()):
    """Shares outstanding at a balance sheet date, on that date's share basis.

    us-gaap CommonStockSharesOutstanding at the date (on its filing's share basis), when it is within 2x of a
    cover-page count dated near it (filers sometimes tag shares issued, or a scaled value); else the last
    cover-page count dated on or before the date (within 120 days). Cover counts dated after the date carry
    shares issued after it and are only used as a check."""
    cov = [r for r in _instants(f, "EntityCommonStockSharesOutstanding", "shares", ns="dei", as_of=as_of) if r["val"]]
    before = [r for r in cov if 0 <= (D(end) - D(r["end"])).days <= 120][-1:]
    after = [r for r in cov if 0 < (D(r["end"]) - D(end)).days <= 100][:1]
    refs = [split_adjust(prices, r["val"], r["end"], end) for r in before + after]
    bs = [r for r in _instants(f, "CommonStockSharesOutstanding", "shares", as_of=as_of) if abs((D(r["end"]) - D(end)).days) <= 12 and r["val"] > 0]
    if bs:
        v = split_adjust(prices, bs[-1]["val"], bs[-1].get("filed") or bs[-1]["end"], end)
        if not refs or any(0.5 <= v / x <= 2 for x in refs): return v
    return refs[0] if before else None

def shares_now(f, last_q, prices, today):
    """Latest cover-page count (dated within 120 days before the latest quarter end or after it), on today's share basis."""
    cov = [r for r in _instants(f, "EntityCommonStockSharesOutstanding", "shares", ns="dei") if r["val"] and (D(last_q) - D(r["end"])).days <= 120]
    if cov: return split_adjust(prices, cov[-1]["val"], cov[-1]["end"], today)
    bs = [r for r in _instants(f, "CommonStockSharesOutstanding", "shares") if abs((D(r["end"]) - D(last_q)).days) <= 12 and r["val"] > 0]
    return split_adjust(prices, bs[-1]["val"], bs[-1].get("filed") or bs[-1]["end"], today) if bs else None

DILUTED = ["WeightedAverageNumberOfDilutedSharesOutstanding", "WeightedAverageNumberOfShareOutstandingBasicAndDiluted"]

def diluted_at(f, end, as_of=None):
    """(weighted average diluted shares, filing date) for the quarter ending at end, as reported by as_of;
    the fiscal year's figure when there is no quarter figure (10-K). (None, None) if not reported.
    A filer reporting one basic-and-diluted figure (a loss: nothing is dilutive) is read the same way."""
    rows = {t: [r for u, rs in f.get("us-gaap", {}).get(t, {}).get("units", {}).items() if u == "shares"
                for r in rs if r.get("start") and abs((D(r["end"]) - D(end)).days) <= 12 and (as_of is None or r.get("filed", "") <= as_of)]
            for t in DILUTED}
    for lo, hi in ((80, 100), (330, 400)):
        for t in DILUTED:
            rs = [r for r in rows[t] if lo <= _days(r) <= hi]
            if rs:
                r = max(rs, key=lambda r: r.get("filed", ""))
                return r["val"], r.get("filed") or r["end"]
    return None, None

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

def point(f, prices, end, as_of=None, today=None, extra_shares=0, converted_debt=0):
    """Valuation at a quarter end from what had been filed by as_of, with the quarter-end close and the shares
    at the balance sheet date. today=(date, close): today's price and latest shares instead, with the
    quarter's balance sheet and TTM figures (and conversion shares / converted customer notes)."""
    if today:
        pdate, px = today
        sh = shares_now(f, end, prices, pdate)
    else:
        pdate, px = end, close_on(prices, end)
        sh = shares_at(f, end, as_of, prices)
    dval, dbasis = diluted_at(f, end, as_of)
    dil = split_adjust(prices, dval, dbasis, pdate)
    if dil is not None and sh and not (DILUTED_RANGE[0] <= dil / sh <= DILUTED_RANGE[1]): dil = None
    R = lambda tags: _rows(f, tags, as_of=as_of)
    rev = ttm_at(R(REV_TAGS), end)
    oi = ttm_at(R(["OperatingIncomeLoss"]), end)
    da = ttm_at(R(DA), end)
    ocf = ttm_at(R(OCF), end); capex = ttm_at(R(CAPEX), end)
    I = lambda tags: instant_at(f, tags, end, as_of=as_of)
    cash = I(CASH); sti = I(STI); debt = debt_at(f, end, as_of); nci = I(["MinorityInterest"])
    out = dict(date=end, price=px, shares=sh, diluted_shares=dil, revenue_ttm=rev, ebitda_ttm=(oi + da) if oi is not None and da is not None else None,
               fcf_ttm=(ocf - capex) if ocf is not None and capex is not None else None, cash=cash, debt=debt, nci=nci)
    if as_of: out["fundamentals_filed"] = as_of
    if px is None or not sh: return out
    fd = (max(sh, dil) + extra_shares) if dil is not None else None
    out.update(market_cap=px * sh, fd_shares=fd, fd_market_cap=px * fd if fd is not None else None)
    unknown = [k for k, v in (("diluted_shares", dil), ("cash", cash), ("debt", debt)) if v is None]
    out["unknown"] = unknown
    out["ev"] = None
    if not unknown:
        cd = min(debt, converted_debt) if extra_shares and converted_debt and debt > 0 else 0
        if cd: out["converted_debt"] = cd
        out["ev"] = out["fd_market_cap"] + debt - cd + (nci or 0) - cash - (sti or 0)
        if rev and rev > 0: out["ev_revenue"] = out["ev"] / rev
        if out["ebitda_ttm"] and out["ebitda_ttm"] > 0: out["ev_ebitda"] = out["ev"] / out["ebitda_ttm"]
    if out["fcf_ttm"] is not None: out["fcf_yield"] = out["fcf_ttm"] / out["market_cap"]
    return out

def percentile(value, hist):
    h = [x for x in hist if x is not None]
    if value is None or len(h) < 4: return None
    return round(100 * sum(1 for x in h if x <= value) / len(h))

def valuation(f, prices, conversion_usd=0, converted_debt_usd=0):
    """History (quarter ends, as reported then) and today's values with percentiles against that history.
    conversion_usd: amount a customer convertible note converts at (today's conversion shares);
    converted_debt_usd: that note's principal, taken out of debt when its shares are counted."""
    if not prices: return None
    start = (D(prices[-1]["date"]) - datetime.timedelta(days=5 * 365)).isoformat()
    hist = [point(f, prices, e, as_of=reported_by(f, e)) for e in quarter_ends(f, max(start, prices[0]["date"]))]
    last_q = max([h["date"] for h in hist] or [prices[-1]["date"]])
    px = prices[-1]["close"]
    conv_sh = (conversion_usd / px) if conversion_usd and px else 0
    # today's balance sheet and TTM figures are the latest quarter's (everything filed to date); price,
    # shares and conversion shares are today's
    now = point(f, prices, last_q, today=(prices[-1]["date"], px), extra_shares=conv_sh, converted_debt=converted_debt_usd if conv_sh else 0)
    now.update(date=prices[-1]["date"], fundamentals_as_of=last_q, adv_usd_30d=market_data.adv(prices), conversion_shares=conv_sh)
    for k in ("ev_revenue", "ev_ebitda", "fcf_yield", "market_cap"):
        now[k + "_pct"] = percentile(now.get(k), [h.get(k) for h in hist])
    return dict(now=now, history=hist)

def _read(path, default=None):
    if not os.path.exists(path): return default
    with open(path) as fh: return json.load(fh)

def _write(out, path):
    tmp = f"{path}.{os.getpid()}.tmp"
    with open(tmp, "w") as fh: json.dump(out, fh, indent=1)
    os.replace(tmp, path)

def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--sector", required=True)
    ap.add_argument("--provider", default="csv")
    ap.add_argument("--tickers", default="")
    a = ap.parse_args(argv)
    d = config.data_dir(a.sector)
    D_ = _read(f"{d}/discovered.json")["companies"]
    K = (_read(f"{d}/contracts.json") or {}).get("companies", {})
    want = {t.upper() for t in a.tickers.split(",") if t}
    prov = market_data.get(a.provider)
    start = (datetime.date.today() - datetime.timedelta(days=5 * 365 + 30)).isoformat()
    out_p = f"{d}/valuation.json"
    out = _read(out_p, {})
    try:
        for c in D_:
            t = (c.get("tickers") or [""])[0]
            if not t or (want and t.upper() not in want): continue
            try:
                prices = prov.history(t, start)
            except Exception as e:
                print(f"{t}: price history failed ({e})", file=sys.stderr); continue
            if not prices: continue
            try:   # a failed fetch or unreadable reply skips this company, not the run
                b = fetch(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{c['cik']}.json")
                f = json.loads(b).get("facts", {}) if b else {}   # empty on HTTP 404: no XBRL company facts
            except Exception as e:
                print(f"{t}: SEC company facts failed ({e})", file=sys.stderr); continue
            if not f: print(f"{t}: no SEC company facts (price and liquidity only)", file=sys.stderr)
            notes = [ci for ci in (K.get(t, {}) or {}).get("customer_investments", []) if "convertible" in (ci.get("instrument") or "")]
            conv = sum((ci.get("debt_usd") or 0) * 1.16 for ci in notes)
            v = valuation(f, prices, conv, sum(ci.get("debt_usd") or 0 for ci in notes))
            if v:
                v["source"] = f"{prov.name} prices; SEC XBRL fundamentals"
                out[t] = v
                n = v["now"]
                print(f"{t}: {n['date']} mcap {(n.get('market_cap') or 0)/1e6:,.0f}M  EV/rev {n.get('ev_revenue') or 0:.1f} (pct {n.get('ev_revenue_pct')})", file=sys.stderr)
    finally:   # companies already done are kept even if the run stops part way
        _write(out, out_p)
    print(f"{len(out)} companies -> {out_p}")

if __name__ == "__main__":
    main()
