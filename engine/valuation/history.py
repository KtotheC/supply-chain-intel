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
Percentile: where today's multiple sits in its own quarterly history (0 = cheapest), over the comparable window
only: the history since the latest structural break (engine.valuation.structural: a material business bought or
sold, bankruptcy, an unconfirmed split, ...). The full five-year figure is kept beside it as "<k>_pct_full" and
marked not comparable with the reason ("pct_window"). With less than two years of comparable history, or fewer
than four quarters, the percentile is None with the reason. An event whose size cannot be computed is a possible
break: listed in "structural", not decided. Quarter points carry "comparable". Without a structural check
(events=None) the old five-year, four-quarter rule applies and "pct_window" says it was not checked.
Public float is not used here; it stays in metrics for liquidity only (with average daily
dollar volume).

Market cap per price date (market_cap_series), never today's share count times an old price: for each price date d
  shares   the latest cover-page count (share classes summed) with count date <= d AND filed <= d, times the
           unadjusted close on d; if a split took effect after the count date and on or before d, the count is
           multiplied by the split factors in between (the provider's factors). A count dated before a split but
           filed after it may already be on the new basis: flagged basis_uncertain, not comparable. A count older
           than 400 days is not used (None).
  fully diluted  shares + the instruments the filings report as outstanding at the latest balance sheet filed by d
           (not older than 460 days): options and warrants (ClassOfWarrantOrRightOutstanding, options outstanding)
           by the treasury stock method at the close on d when an exercise price is reported, otherwise the whole
           count (flag gross); convertible debt or preferred (shares issuable on conversion, else principal /
           conversion price) as if converted when in the money at d; customer warrants and notes from
           research/contracts/contracts.json from their issue date (engine.valuation.contracts.dilution; a customer
           warrant already inside the filer's own warrant count is not counted twice). An instrument not reported is
           not counted (listed in fd_not_reported), never guessed.
  split flag  where the provider gives no split factors, a count that jumps by a clean ratio (2x, 1/10, ...) between two
           filings is a likely split: the dates between the earlier count and the filing of the later one are not
           comparable (market cap None, flag possible_split); nothing is adjusted by guesswork.

Licensing: with a licensed provider (Tiingo, price history files) every value computed from its prices is tagged
"licensed" (engine.ingestion.market_data.licensing) and valuation.json holds the public view; --private also writes
the full file to private/sectors/<sector>/data/valuation.json. Tiingo's own market cap and EV, where its fundamentals
add-on is available, are a cross-check only ("crosscheck", flagged over 10%); the engine's numbers come from SEC share
counts and unadjusted closes for every company alike.

Usage: python -m engine.valuation.history --sector datacenter --provider tiingo [--tickers AXTI,BWEN] [--private]
Out:   sectors/<sector>/data/valuation.json (public view); private/sectors/<sector>/data/valuation.json with --private
"""
import argparse, bisect, datetime, json, os, sys
from engine import config
from engine.ingestion.sec.http import fetch
from engine.ingestion.sec import identity as ID
from engine.ingestion import market_data
from engine.ingestion.market_data import licensing
from engine.valuation import structural
from engine.valuation.fundamentals import _rows, ttm, _instants, REV_TAGS, cover_counts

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

# ---- market cap per price date -----------------------------------------------------------------------------------
OPTIONS, OPTION_PX = ["ShareBasedCompensationArrangementByShareBasedPaymentAwardOptionsOutstandingNumber"], ["ShareBasedCompensationArrangementByShareBasedPaymentAwardOptionsOutstandingWeightedAverageExercisePrice"]
WARRANTS, WARRANT_PX = ["ClassOfWarrantOrRightOutstanding"], ["ClassOfWarrantOrRightExercisePriceOfWarrantsOrRights1"]
CONV_SHARES = ["DebtInstrumentConvertibleNumberOfEquityInstruments1", "ConvertiblePreferredStockSharesIssuableUponConversion", "PreferredStockConvertibleSharesIssuable"]
CONV_PX, CONV_PRINCIPAL = ["DebtInstrumentConvertibleConversionPrice1"], ["ConvertibleNotesPayable", "ConvertibleDebt"]
COUNT_MAX_AGE, INSTRUMENT_MAX_AGE = 400, 460   # days a cover-page count / a reported instrument count stays usable
NOT_COMPARABLE = ("basis_uncertain", "possible_split")

class _Known:
    """The latest row (by period end) already filed on each date, for one tag; cached per filing."""
    def __init__(self, rows):
        self.rows = sorted((r for r in rows if r.get("filed") and r.get("val") is not None), key=lambda r: r["filed"])
        self.filed, self.cache = [r["filed"] for r in self.rows], {}
    def at(self, d):
        i = bisect.bisect_right(self.filed, d)
        if i not in self.cache:
            vis = self.rows[:i]
            self.cache[i] = max(vis, key=lambda r: (r["end"], r["filed"])) if vis else None
        r = self.cache[i]
        return r if r and r["end"] <= d else None

def _known(f, tags, unit):
    return [_Known([r for r in _instants(f, t, unit) if r.get("val")]) for t in tags]

def _first(knowns, d, max_age=INSTRUMENT_MAX_AGE):
    for k in knowns:
        r = k.at(d)
        if r and (D(d) - D(r["end"])).days <= max_age: return r
    return None

class _Splits:
    """Provider split factors as a running product: k(a, b) is the product of the factors taking effect in (a, b]."""
    def __init__(self, prices):
        self.dates, self.cum, c = [], [], 1.0
        for p in prices:
            if p.get("split") and p["split"] != 1: c *= p["split"]; self.dates.append(p["date"]); self.cum.append(c)
    def C(self, d):
        i = bisect.bisect_right(self.dates, d)
        return self.cum[i - 1] if i else 1.0
    def k(self, a, b): return self.C(b) / self.C(a)

def market_cap_series(f, prices, customer=None, splits_given=None, start=None):
    """One row per price date: shares (latest cover count filed by then, on that date's share basis), market_cap,
    fd_shares, fd_market_cap, fd_parts, fd_not_reported, flags, comparable. See the module docstring for the method."""
    import engine.valuation.contracts as contracts
    if splits_given is None: splits_given = any(p.get("split") for p in prices)
    sp, cl = _Splits(prices), cover_counts(f)
    counts = _Known(cl)
    opt, optp, war, warp = _known(f, OPTIONS, "shares"), _known(f, OPTION_PX, "USD/shares"), _known(f, WARRANTS, "shares"), _known(f, WARRANT_PX, "USD/shares")
    cvs, cvp, cvd = _known(f, CONV_SHARES, "shares"), _known(f, CONV_PX, "USD/shares"), _known(f, CONV_PRINCIPAL, "USD")
    split_days = [p["date"] for p in prices if p.get("split") and p["split"] != 1]
    windows = []   # likely splits with no provider factor: (earlier count date, filing date of the later count)
    if not splits_given:
        for a, b in zip(cl, cl[1:]):
            c = structural._clean(b["val"] / a["val"])
            if c and c != 1 and not any(a["end"] < d <= b["end"] for d in split_days): windows.append((a["end"], b["filed"]))
    ci_list = [ci for ci in (customer or []) if ci.get("date")]
    out = []
    for p in prices:
        d, px = p["date"], p["close"]
        if start and d < start: continue
        row = dict(date=d, close=px, shares=None, market_cap=None, fd_shares=None, fd_market_cap=None, flags=[], comparable=True)
        out.append(row)
        c = counts.at(d)
        if c is None: row["flags"].append("no_count"); continue
        if (D(d) - D(c["end"])).days > COUNT_MAX_AGE: row["flags"].append("count_older_than_400_days"); continue
        if any(a < d < b for a, b in windows):
            row["flags"].append("possible_split"); row["comparable"] = False; continue
        k = sp.k(c["end"], d)
        sh = c["val"] * k
        if k != 1: row["flags"].append("split_adjusted")
        if any(c["end"] < x <= c["filed"] for x in split_days):
            row["flags"].append("basis_uncertain"); row["comparable"] = False   # dated before a split, filed after it
        row.update(shares=sh, count_date=c["end"], count_filed=c["filed"], market_cap=px * sh)
        parts, missing = {}, []
        def net(n, kp, label):
            """Instrument shares on d's basis: treasury stock method when an exercise price is reported, else gross."""
            if n is None: missing.append(label); return None
            cnt = n["val"] * sp.k(n["end"], d)
            ex = kp and kp["val"] / sp.k(kp["end"], d)
            if ex is None: row["flags"].append(label + "_gross"); return cnt
            return cnt * (1 - ex / px) if px > ex else 0.0
        parts["options"] = net(_first(opt, d), _first(optp, d), "options")
        parts["warrants"] = net(_first(war, d), _first(warp, d), "warrants")
        cs, cp = _first(cvs, d), _first(cvp, d)
        if cs:
            cnt, ex = cs["val"] * sp.k(cs["end"], d), cp and cp["val"] / sp.k(cp["end"], d)
            parts["convertible"] = cnt if ex is None or ex < px else 0.0
            if ex is None: row["flags"].append("convertible_gross")
        elif cp and (pr := _first(cvd, d)):
            ex = cp["val"] / sp.k(cp["end"], d)
            parts["convertible"] = pr["val"] / ex if ex < px else 0.0
        else: missing.append("convertible")
        cw = cust = 0.0
        for ci in ci_list:
            if ci["date"][:10] > d: continue
            ki = sp.k(ci["date"][:10], d)   # split factors since the issue: the filing's raw warrant / issued share counts are on the issue date's basis
            frac = contracts.dilution(ci, market_cap=px * sh, shares=sh / ki, date=ci["date"], shares_date=c["end"])
            if frac: cust += frac * sh
            cw += (ci.get("warrant_shares") or 0) * ki
        xw = _first(war, d)
        if cw and xw and xw["val"] * sp.k(xw["end"], d) >= cw:   # the customer's warrants are inside the filer's own count
            cust -= min(cw, cust); row["flags"].append("customer_warrants_in_filing_count")
        if ci_list: parts["customer"] = cust
        parts = {k2: v for k2, v in parts.items() if v is not None}
        fd = sh + sum(parts.values())
        row.update(fd_parts={k2: round(v) for k2, v in parts.items()}, fd_not_reported=missing, fd_shares=fd, fd_market_cap=px * fd)
    return out

def compact_series(rows, splits_given):
    """Column form of market_cap_series for the file: one list per field."""
    cols = ("date", "close", "shares", "market_cap", "fd_shares", "fd_market_cap")
    out = {c: [r[c] for r in rows] for c in cols}
    out["flags"] = [",".join(r["flags"]) for r in rows]
    out["method"] = "engine.valuation.history.market_cap_series: cover count filed by the date x unadjusted close; split factors from the provider" if splits_given else \
                    "engine.valuation.history.market_cap_series: cover count filed by the date x unadjusted close; no provider split factors (clean-ratio jumps flagged)"
    return out

PCT_KEYS = ("ev_revenue", "ev_ebitda", "fcf_yield", "market_cap")
MIN_COMPARABLE_DAYS = 730   # two years

def brief(e):
    keep = ("date", "filed", "kind", "materiality", "materiality_basis", "materiality_reason", "breaks", "evidence_url", "source", "confirmed", "ratio", "detail", "licensed")
    return {k: e[k] for k in keep if k in e}

def apply_window(now, hist, events, today, notes=()):
    """Percentiles of today's multiples over the comparable window; "pct_window" and "structural" say how."""
    if events is None:
        for k in PCT_KEYS: now[k + "_pct"] = percentile(now.get(k), [h.get(k) for h in hist])
        now["pct_window"] = dict(structural_checked=False, points=len(hist), full_window_comparable=None,
                                 reason="structural changes were not checked: the full history is used")
        now["structural"] = dict(checked=False, notes=list(notes) or ["structural changes were not checked"])
        return
    start = structural.comparable_since(events, as_of=today)
    for h in hist: h["comparable"] = start is None or h["date"] >= start
    comp = [h for h in hist if h["comparable"]]
    since = hist[0]["date"] if hist else None
    base = max(start, since) if start and since else (start or since)   # a break older than the history does not lengthen it
    years = (D(today) - D(base)).days / 365.25 if base else 0.0
    ok = len(comp) >= 4 and (D(today) - D(base)).days >= MIN_COMPARABLE_DAYS if base else False
    full_ok = start is None or (since is not None and start <= since)
    brk = [e for e in events if structural.is_break(e) and since and e["date"] >= since]
    why = None
    if not ok:
        why = (f"less than two years of comparable history ({years:.1f} years" + (f" since {structural.summary(next(e for e in events if e['date'] == start and structural.is_break(e)))}" if start else "") + ")"
               if years * 365.25 < MIN_COMPARABLE_DAYS else f"fewer than four comparable quarters ({len(comp)})")
    for k in PCT_KEYS:
        now[k + "_pct"] = percentile(now.get(k), [h.get(k) for h in comp]) if ok else None
        if not full_ok: now[k + "_pct_full"] = percentile(now.get(k), [h.get(k) for h in hist])
    now["pct_window"] = dict(structural_checked=True, start=start, points=len(comp), years=round(years, 2), ok=ok, full_window_comparable=full_ok,
                             reason=why, full_window_reason=None if full_ok else f"history before {start} is not comparable: " + "; ".join(structural.summary(e) for e in brk))
    now["structural"] = dict(checked=True, comparable_since=start, breaks=[structural.summary(e) for e in brk],
                             possible_breaks=[structural.summary(e) for e in structural.possible_breaks(events, since=since, as_of=today)],
                             events=[brief(e) for e in events if since and e["date"] >= since], notes=list(notes))

def percentile(value, hist):
    h = [x for x in hist if x is not None]
    if value is None or len(h) < 4: return None
    return round(100 * sum(1 for x in h if x <= value) / len(h))

def valuation(f, prices, conversion_usd=0, converted_debt_usd=0, events=None, structural_notes=(), splits_given=None, customer=None,
              series=False, licensed=False):
    """History (quarter ends, as reported then) and today's values with percentiles against that history.
    conversion_usd: amount a customer convertible note converts at (today's conversion shares);
    converted_debt_usd: that note's principal, taken out of debt when its shares are counted.
    events: structural events (engine.valuation.structural.build()["events"]); None = not checked. Percentiles are then over
    the comparable window (see apply_window). series: also the market cap per price date (market_cap_series; customer is
    the company's customer investments). licensed: the prices come from a licensed provider, so everything computed from
    them is tagged licensed (engine.ingestion.market_data.licensing)."""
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
    apply_window(now, hist, events, prices[-1]["date"], structural_notes)
    out = dict(now=now, history=hist)
    if splits_given is None: splits_given = any(p.get("split") for p in prices)
    if series:
        out["series"] = compact_series(market_cap_series(f, prices, customer, splits_given, start=max(start, prices[0]["date"])), splits_given)
    if licensed:
        derived = licensing.PRICE_DERIVED + (licensing.SPLIT_DERIVED if any(p.get("split") for p in prices) else ())
        for h in hist + [now]: licensing.tag(h, derived + tuple(licensing.price_keys(h)))
        licensing.tag(out, ["series"])
    return out

def _read(path, default=None):
    if not os.path.exists(path): return default
    with open(path) as fh: return json.load(fh)

def _write(out, path):
    tmp = f"{path}.{os.getpid()}.tmp"
    with open(tmp, "w") as fh: json.dump(out, fh, indent=1)
    os.replace(tmp, path)

def crosscheck(prov, t, now, start, status):
    """Tiingo's own market cap and enterprise value beside ours, flagged over 10%. A paid add-on: its absence is a
    status, not an error. Returns the comparison (licensed values) or None."""
    from engine.ingestion.market_data import tiingo, ProviderError
    if not hasattr(prov, "fundamentals_daily") or getattr(prov, "fundamentals_blocked", None): return None
    try:
        rows = [r for r in prov.fundamentals_daily(t, start) if r.get("date") and r["date"][:10] <= now["date"]]
    except ProviderError as e:
        status["fundamentals"] = e.status
        if e.status in ("not_entitled", "no_key", "blocked", "rate_limited"): prov.fundamentals_blocked = e.status   # no use asking again this run
        return None
    except Exception:
        status["fundamentals"] = "error"; return None
    if not rows: status["fundamentals"] = "ok, no rows"; return None
    status["fundamentals"] = "ok"
    r = max(rows, key=lambda r: r["date"])
    if (D(now["date"]) - D(r["date"][:10])).days > 7: return None
    mc, ev = tiingo.crosscheck(now.get("market_cap"), r.get("marketCap")), tiingo.crosscheck(now.get("ev"), r.get("enterpriseVal"))
    flag = bool(mc["flag"] or ev["flag"]) if mc["flag"] is not None or ev["flag"] is not None else None
    return dict(date=r["date"][:10], market_cap=mc, ev=ev, flag=flag,
                note="provider figures are a cross-check only; ours use SEC share counts and unadjusted closes (EV is fully diluted)")

def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--sector", required=True)
    ap.add_argument("--provider", default="csv")
    ap.add_argument("--tickers", default="")
    ap.add_argument("--private", action="store_true", help="also write the full file (licensed values included) under private/")
    ap.add_argument("--no-crosscheck", action="store_true", help="do not ask the provider for its own market cap and EV")
    a = ap.parse_args(argv)
    d = config.data_dir(a.sector)
    from engine.ingestion.market_data import licensing as LIC
    D_ = LIC.read_json(f"{d}/discovered.json")["companies"]
    K = (_read(f"{d}/contracts.json") or {}).get("companies", {})
    want = {t.upper() for t in a.tickers.split(",") if t}
    prov = market_data.get(a.provider)
    licensed = bool(getattr(prov, "licensed", False))   # a provider that does not say is not licensed; the built-in ones say
    splits_given = bool(getattr(prov, "gives_splits", False))
    start = (datetime.date.today() - datetime.timedelta(days=5 * 365 + 30)).isoformat()
    out_p = f"{d}/valuation.json"
    priv_p = licensing.private_twin(out_p, create=False)
    out = licensing.read_full(out_p)   # the full records where they are current: a partial run keeps the other companies
    valued = []   # tickers valued in this run (refresh.py records state from them)
    try:
        for c in D_:
            t = ID.quote_ticker(c) or ""      # the equity ticker only: never a debt, preferred, warrant or unknown-type line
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
            built = None
            try:   # structural changes: SEC submissions (8-K items, forms 15 and 25), XBRL, share counts, provider splits
                sub = json.loads(fetch(f"https://data.sec.gov/submissions/CIK{c['cik']}.json") or b"null")
                built = structural.build(f, sub if isinstance(sub, dict) else None, c["cik"], prices, splits_given, fetch_doc=fetch)
            except Exception as e:
                print(f"{t}: structural check failed ({e})", file=sys.stderr)
            v = valuation(f, prices, conv, sum(ci.get("debt_usd") or 0 for ci in notes), events=built and built["events"],
                          structural_notes=built["notes"] if built else ["structural check failed"], splits_given=splits_given,
                          customer=(K.get(t, {}) or {}).get("customer_investments"), series=bool(f), licensed=licensed)
            if v:
                v["source"] = f"{prov.name} prices; SEC XBRL fundamentals"
                st = dict(getattr(prov, "status", {}).get(t.upper(), {}))
                if not a.no_crosscheck and licensed:
                    cc = crosscheck(prov, t, v["now"], start, st)
                    if cc:
                        v["now"]["crosscheck"], v["now"]["crosscheck_flag"] = cc, cc["flag"]
                        licensing.tag(v["now"], ["crosscheck", "crosscheck_flag"])
                if st: v["provider_status"] = st
                out[t] = v; valued.append(t)
                n = v["now"]
                print(f"{t}: {n['date']} mcap {(n.get('market_cap') or 0)/1e6:,.0f}M  EV/rev {n.get('ev_revenue') or 0:.1f} (pct {n.get('ev_revenue_pct')})"
                      + ("  crosscheck FLAG" if n.get("crosscheck_flag") else ""), file=sys.stderr)
    finally:   # companies already done are kept even if the run stops part way
        licensing.write_json(out_p, out, private=a.private)
    print(f"{len(out)} companies -> {out_p}" + (f" and {priv_p}" if a.private else ""))
    return valued

if __name__ == "__main__":
    main()
