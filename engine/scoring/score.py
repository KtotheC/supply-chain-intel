"""Three independent scores per company, 100 points each, with unknowns kept explicit.

Business opportunity        Is this a valuable position in the supply chain?
  bottleneck severity ............ 25   chain research (few qualified makers at a high-priority node) or judgment
  substitution difficulty ........ 20   judgment
  demand growth .................. 20   revenue growth, latest quarter and year to date, YoY
  commercial commitments ......... 20   normalized contracts (incremental annual revenue / TTM revenue), capacity
                                        reservations and prepayments, RPO / revenue, filed commitment levels
                                        (a filed passage about a customer buying shares, notes or warrants, or taking an
                                        equity stake, is an investment, and a sale and leaseback is financing: never a
                                        commitment, whatever label the classifier gave it)
  pricing power .................. 15   judgment

Investment opportunity      Is it a good investment at today's price?
  valuation vs future earnings ... 30   market cap / (recurring earnings + after-tax gross profit on contracted incremental
                                        revenue). Recurring earnings = (pre-tax income from continuing operations less the
                                        one-off gains and losses tagged for the same twelve months: disposals of assets or
                                        businesses, investments, deconsolidation, debt extinguishment, litigation) x (1 - 21%),
                                        so discontinued operations and tax benefits (a valuation allowance release) are left
                                        out. Unknown when that breakdown is not on file for the latest period and net income
                                        is positive (a net loss then counts only if operating income is not positive),
                                        when positive earnings cannot be from operations (TTM revenue unknown or
                                        not positive, or above gross profit), when contracted revenue exists at an unknown
                                        margin, or when contracted incremental revenue is a lower bound (contracts not sized)
                                        and sizing them could change the points
  incremental profitability ...... 25   gross margin (TTM, proxy for the margin on new revenue) unless a contract states one;
                                        unknown when it cannot be a margin (TTM revenue not positive, or above 100%)
  balance sheet and cash flow .... 20   free cash flow or runway, and cash against debt (customer notes included); a missing
                                        debt figure is unknown, not zero, and a cash or debt figure more than 300 days
                                        (STALE_DAYS) older than the latest reported period, so any figure from a prior fiscal
                                        year-end, is not used
  capacity scalability ........... 15   judgment
  dilution risk .................. 10   share count change YoY (share_dilution: cover-page counts 330 to 400 days apart,
                                        the same figure as the backlog screen), plus convertible notes outstanding; unknown
                                        when a customer note or warrant cannot be sized and that could change the points,
                                        or when the share count is more than 300 days older than the latest reported period

Evidence confidence         How much of this do we actually know?
  primary source verification .... 30   reviewed contract with a filed document, high-confidence filing passage
  independent customer confirmation 25  the customer's own filing, a customer investment, or a bilateral agreement filed as an exhibit
  financial data completeness .... 20   share of nine key fields present (a stale cash, debt or share count counts as missing)
  product and supply-chain specificity 15  confirmed maker of a named node in a chain file
  data freshness ................. 10   age of the oldest reported figure the scores use, and of the market cap

Valuation and the history percentile: when the company has a price history (engine.valuation.history), the
valuation criterion is 80% the earnings multiple above and 20% where today's EV/revenue and EV/EBITDA sit in the
company's own history, scored over the comparable window only (since its latest structural break: a business
bought or sold, bankruptcy, an unconfirmed split; engine.valuation.structural), cheapest 20% = 30 points. The
reason names every structural break and any possible one whose size is unknown. With less than two years of
comparable history, or fewer than four quarters, the percentile part is unknown and not scored: the criterion is
the earnings multiple alone, and the reason says why. Without a price history there is no percentile part.

Licensing: a valuation computed from a licensed price or market cap (a multiple of positive earnings, or the history
percentile blended in) is unassessed in tracked files: its points, its reason with the prices and multiples, and the
tallies and verdict that hold them are withheld ("price data private"). A valuation decided without the price (earnings
unknown or not positive: 0 points, or unknown, whatever the price) keeps its points in tracked files, and its reason
without the market cap. --private writes the full files under private/ (research/scores/, private/sectors/<sector>/site/
with the page files for a private dashboard).

Rules: points are whole numbers from fixed steps. A criterion with no input is unknown, not zero
and not half marks: each score reports points earned, points assessed, and the range it could
still reach (earned .. earned + unassessed). Evidence criteria are never unknown: the absence of
evidence is itself the answer (0).

Situations (from the three, using % of assessed points, only when at least 60 points are assessed).
The price verdicts need the valuation criterion itself to be assessed: margin, balance sheet and
capacity points cannot stand in for a price.
  exceptional business, priced in ...... business >= 60%, valuation assessed at 10/30 or less (20x or more, or no earnings)
  candidate ............................ business >= 60%, valuation assessed above 10/30, investment >= 60%, evidence >= 60
  promising, needs research ............ business >= 60%, investment >= 40% (or unassessed), and evidence < 60 or valuation unknown
  cheap, no moat ....................... business < 40%, valuation assessed at 24/30 or more (15x or less), investment >= 60%
  pass ................................. business < 40%, otherwise
  mixed ................................ everything else
  insufficient data .................... fewer than 60 business points assessed
A research priority, not a recommendation.

Run: python -m engine.scoring.score --sector datacenter [--tickers BWEN,TGEN] [--private]
In:  discovered.json, relationships.json, contracts.json (engine.valuation.contracts), chains/*.json,
     research/scores/judgments.json; when the fundamentals do not carry the pre-tax breakdown
     (pretax_income_ttm, one_off_items), it is read from XBRL company facts in the local SEC cache
     (never fetched here). Listing identity (D1, A2): a company's ticker is its SEC equity_ticker (the exchange-listed,
     else OTC, line of its CIK that a cover page types common, ordinary, ADS or LP units; engine.ingestion.sec.identity),
     the only symbol priced. A company with an eligibility reason (NOT_REPORTING, REPORTS_NOT_CURRENT, EQUITY_DELISTED,
     EQUITY_PENDING, EQUITY_UNRESOLVED, EQUITY_NOT_LISTED) is not scored: it is listed under not_scored with the reason
     and the SEC filing ("equity delisted, not scored", ...), the rule of the pillar universe
     (engine.scoring.pillars.universe). Read from the local SEC cache (never fetched here); a discovered.json record's own
     identity fields are used only when the cache cannot give them. Fails closed: when SEC's ticker file cannot be read,
     no company is scored (each "listing not checked, not scored", with the reason)
Out: research/scores/<sector>.json, research/scores/<sector>.md, sectors/<sector>/site/scores.json
"""
import datetime, gzip, hashlib, json, os, re, sys
from engine import config
from engine.ingestion.market_data import licensing
from engine.extraction.classify_rules import COMMITMENT as COMMITMENT_RULES
from engine.valuation.fundamentals import _rows, ttm

SCORES = {
    "business": [("bottleneck", 25), ("substitution", 20), ("demand_growth", 20), ("commitments", 20), ("pricing_power", 15)],
    "investment": [("valuation", 30), ("incremental_profitability", 25), ("balance_sheet", 20), ("capacity", 15), ("dilution", 10)],
    "evidence": [("primary_source", 30), ("customer_confirmation", 25), ("financial_completeness", 20), ("specificity", 15), ("freshness", 10)],
}
MAX = {k: dict(v) for k, v in SCORES.items()}
TAX = 0.21

def steps(x, table):
    """Points for the first threshold x reaches; table is [(threshold, points)] in descending order."""
    for th, pts in table:
        if x >= th: return pts
    return 0

def days_since(d, today):
    try: return (today - datetime.date.fromisoformat(d[:10])).days
    except Exception: return None

def _date(d):
    try: return datetime.date.fromisoformat(d[:10])
    except Exception: return None

# A cash, debt or share-count figure this much older than the latest reported period is not current.
# Below a year on purpose: a figure from the prior fiscal year-end is 364 to 366 days old (52/53-week
# years, leap years) and must be stale whatever the calendar; one from the last annual report three
# quarters back (273 days) is still the latest balance sheet line.
STALE_DAYS = 300

def revenue_period_end(f):
    """End of the latest reported revenue period (quarter, year to date or TTM), or None."""
    ds = [d for d in (f.get("revenue_q_end"), f.get("revenue_ytd_end"), f.get("revenue_ttm_end")) if _date(d)]
    return max(ds, key=_date) if ds else None

def stale_shares(f):
    """(share count date, latest period end) when the share count is more than STALE_DAYS older than the
    latest reported period, else None: its year-on-year change is then not the current one."""
    sd, ref = f.get("shares_date"), revenue_period_end(f)
    if _date(sd) and ref and (_date(ref) - _date(sd)).days > STALE_DAYS:
        return sd, ref
    return None

def share_dilution(f):
    """(change, code, reason): one-year share dilution, the one definition (docs/GLOSSARY.md, "Share dilution, one year")
    that the backlog screen (engine.valuation.backlog.share_change) and the score's dilution criterion both read.
    The change is fundamentals' shares_yoy: latest cover-page shares outstanding over the cover count closest to 365 days
    earlier, within 330 to 400 days (COVER_PAIR_DAYS), split-adjusted; code and reason are None. Unavailable, with
    (None, code, reason):
      SHARES_STALE      the latest cover count is more than STALE_DAYS older than the latest reported period
      SPLIT_UNRESOLVED  the count jumped and no split explains it (fundamentals.split_unresolved gives the reason)
      TAG_MISSING       no cover count, or none 330 to 400 days before the latest one
    There is no fallback to weighted average shares."""
    from engine.valuation.fundamentals import COVER_PAIR_DAYS
    y, old = f.get("shares_yoy"), stale_shares(f)
    if old:
        return None, "SHARES_STALE", (f"cover-page share count dated {old[0]}, more than {STALE_DAYS} days before the latest "
                                      f"reported period ({old[1]})")
    if f.get("split_unresolved"):
        return None, "SPLIT_UNRESOLVED", f["split_unresolved"]
    if y is None:
        if f.get("shares_date") is None and f.get("shares_to_date") is None:
            return None, "TAG_MISSING", "no cover-page share count (dei:EntityCommonStockSharesOutstanding)"
        return None, "TAG_MISSING", (f"no cover-page share count {COVER_PAIR_DAYS[0]} to {COVER_PAIR_DAYS[1]} days before the latest "
                                     f"({f.get('shares_to_date') or f.get('shares_date')})")
    a, b = _date(f.get("shares_from_date") or ""), _date(f.get("shares_to_date") or "")
    if a and b and not COVER_PAIR_DAYS[0] <= (b - a).days <= COVER_PAIR_DAYS[1]:
        return None, "TAG_MISSING", (f"cover counts dated {a} and {b} are {(b - a).days} days apart, outside "
                                     f"{COVER_PAIR_DAYS[0]} to {COVER_PAIR_DAYS[1]}")
    return y, None, None

def current_share_fields(f, cik, facts=None):
    """f with its cover-page share fields (shares_yoy, shares_from/_to with dates and accessions) recomputed from cached
    company facts when f was built before the 330-to-400-day pair window (it has no shares_to_date), so the score reads the
    same dilution figure as the backlog screen (and the SPLIT_UNRESOLVED check, split_unresolved). f unchanged when the
    cache has no facts for the CIK."""
    if "shares_to_date" in f and "split_unresolved" in f: return f
    from engine.valuation.fundamentals import cover_change
    facts = facts or cached_companyfacts(cik)
    cc = cover_change(facts) if facts else None
    return dict(f, **cc) if cc else f

def balance_inputs(ctx):
    """Cash and debt that may be scored, each with its date. A figure dated more than STALE_DAYS before
    the latest reported period (revenue period, or the other balance-sheet figure) is moved to `stale`
    and is unknown here. metrics.balance_sheet_date is the debt date when debt is known, else the cash date."""
    f, m = ctx["f"], ctx["m"]
    cash, debt = m.get("cash"), m.get("debt")
    cd = m.get("cash_date") or (m.get("balance_sheet_date") if debt is None else None)
    dd = m.get("debt_date") or (m.get("balance_sheet_date") if debt is not None else None)
    dated = [_date(x) for x in (revenue_period_end(f), cd if cash is not None else None, dd if debt is not None else None) if _date(x)]
    ref = max(dated) if dated else None
    out = dict(cash=cash, debt=debt, cash_date=cd, debt_date=dd, stale=[])
    for name, val, d in (("cash", cash, cd), ("debt", debt, dd)):
        if val is not None and ref and _date(d) and (ref - _date(d)).days > STALE_DAYS:
            out["stale"].append(dict(name=name, value=val, date=d))
            out[name] = None
    return out

def gross_margin(f):
    """(TTM gross margin, why) with the margin None when it cannot be one: TTM revenue not positive,
    or gross profit above revenue. A real gross loss (a negative margin on positive revenue) is kept."""
    gm = f.get("gross_margin_ttm")
    if gm is None: return None, "gross margin unknown"
    rev = f.get("revenue_ttm")
    if rev is not None and rev <= 0:
        return None, f"TTM gross margin {gm:.0%} is not a margin: TTM revenue ${rev/1e6:.1f}M is not positive"
    if gm > 1:
        return None, f"TTM gross margin {gm:.0%} is not a margin (gross profit above revenue)"
    return gm, None

# A filed passage about a customer buying the company's shares, notes or warrants, or financing it. The
# classifier may label it material_contract ("$27.5 million ... Agreement") or customer ("Generac ...
# purchased 28,259,991 Class A Shares"); it is still an investment (debt, liability, potential dilution),
# and a sale and leaseback of the company's own equipment is financing: neither is a purchase commitment.
INVESTMENT_PASSAGE = re.compile(
    r"\binvest(?:ed|s|ment of)\s+(?:approximately\s+|an aggregate of\s+|a total of\s+)?\$"
    r"|\bprivate placement\b"
    r"|\b(?:stock|share|equity|securities|note|warrant|common stock and warrant|subscription)\s+purchase agreement\b"
    r"|\bconvertible\s+(?:senior\s+)?(?:unsecured\s+)?(?:promissory\s+)?notes?\b"
    r"|\bwarrants?\s+to\s+(?:purchase|issue|acquire|buy)\b"
    r"|\bissu(?:e|ed|es|ing|ance)\b[^.;]{0,80}\bshares\b"
    r"|\b(?:purchas|subscrib|acquir)\w*\b(?:[^.;]|(?<=\d)\.(?=\d)){0,60}\bshares\b"   # "purchased 1.5 million shares"
    r"|\bequity\s+(?:stake|interest)\b"
    r"|\bsale[- ](?:and[- ])?leaseback\b"
    r"|\b(?:equity|strategic)\s+investment\b", re.I)
# commercial terms that keep a passage a commitment even when it also mentions an investment
COMMERCIAL = [rx for k, _, rx in COMMITMENT_RULES if k in ("capacity_reservation", "purchase_commitment", "supply_agreement")]

def investment_passage(r):
    p = (r.get("commitment_evidence") or {}).get("passage") or ""
    return bool(INVESTMENT_PASSAGE.search(p)) and not any(rx.search(p) for rx in COMMERCIAL)

# ------------------------------------------------------------------ business
def bottleneck(ctx):
    j = ctx["j"].get("bottleneck")
    if j: return j["points"], "judgment: " + j.get("why", "")
    best = None
    for m in ctx["makers"]:
        if m.get("verdict") != "keep" or m["node_priority"] != "high" or m.get("qualified_n") is None: continue
        pts = steps(-m["qualified_n"], [(-3, 25), (-5, 18), (-10, 10), (-1e9, 5)])
        if best is None or pts > best[0]:
            best = (pts, f"confirmed maker of {m['node_name']} ({m['chain']}), a high-priority node with about {m['qualified_n']} qualified makers")
    return best or (None, "no chain node with a known maker count")

def judged(key, what):
    def f(ctx):
        j = ctx["j"].get(key)
        return (j["points"], "judgment: " + j.get("why", "")) if j else (None, f"no {what} judgment yet")
    return f

def demand_growth(ctx):
    f = ctx["f"]
    g = [x for x in (f.get("revenue_q_yoy"), f.get("revenue_ytd_yoy")) if x is not None] or \
        ([f["revenue_growth_ttm"]] if f.get("revenue_growth_ttm") is not None else [])
    if not g: return None, "no comparable revenue periods"
    x = sum(g) / len(g)
    return steps(x, [(0.5, 20), (0.25, 15), (0.10, 10), (0.0, 5)]), f"revenue {x:+.0%} YoY (quarter and year to date)"

LEVEL = dict(capacity_reservation=16, purchase_commitment=16, supply_agreement=12, material_contract=12, contracted=12,
             material_customer=8, distribution=4, customer=2, prospective=0)

def commitments(ctx):
    cands = []
    k = ctx["contracts"]
    if k:
        t = k["totals"]
        inc, rev = t.get("incremental_annual_usd"), t.get("revenue_ttm_usd")
        if inc and rev:
            r = inc / rev
            cands.append((steps(r, [(1.0, 20), (0.5, 16), (0.25, 12), (0.10, 8), (0.0001, 4)]),
                          f"contracted incremental revenue {('at least ' if t.get('committed_qualifier') else '')}${inc/1e6:.0f}M a year = {r:.1f}x TTM revenue (normalized, deduplicated)"))
        if any(c["kind"] == "capacity_reservation" for c in k["contracts"]) or t.get("customer_deposit_liability_usd"):
            cands.append((16, "customer capacity reservation with deposits or prepayment"))
        for a in k["aggregates"]:
            if a["kind"] in ("rpo", "backlog") and a.get("total_value_usd") and rev:
                r = a["total_value_usd"] / rev
                cands.append((steps(r, [(1.5, 16), (0.75, 12), (0.3, 8), (0.0001, 4)]), f"{a['kind'].upper()} ${a['total_value_usd']/1e6:.0f}M = {r:.1f}x TTM revenue"))
    for r in ctx["rels"]:
        # a customer investment is a separate signal (evidence, debt, dilution), never a commercial commitment,
        # whether the classifier labelled it strategic_investment or (outranked) material_contract
        if r.get("commitment") and r["commitment"] != "strategic_investment" and r["confidence"] == "high" and r["type"] in ("supplies", "contract_with") \
                and not investment_passage(r):
            pts = LEVEL.get(r["commitment"], 0)
            if r["type"] == "contract_with": pts = pts * 3 // 4
            if r.get("stale"): pts //= 2
            cands.append((pts, f"{r['commitment']} with {r['object']} in filings" + (" (not repeated in latest annual report)" if r.get("stale") else "")))
    if not cands: return None, "no contracts, backlog or filed commitment found"
    return max(cands, key=lambda x: x[0])

# ------------------------------------------------------------------ investment
PRETAX_TAGS = ["IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest",
               "IncomeLossFromContinuingOperationsBeforeIncomeTaxesMinorityInterestAndIncomeLossFromEquityMethodInvestments"]
# One-off gains (+) and losses (-) inside pre-tax income from continuing operations. Tags in one group
# nest (a sale of equipment is also a disposition of assets), so the largest of a group is taken, not the sum.
ONE_OFF = [
    ("disposal of assets or a business", ["GainLossOnDispositionOfAssets", "GainLossOnDispositionOfAssets1", "GainsLossesOnSalesOfAssets",
                                          "GainLossOnSaleOfPropertyPlantEquipment", "GainLossOnSaleOfOtherAssets",
                                          "DisposalGroupNotDiscontinuedOperationGainLossOnDisposal", "SaleAndLeasebackTransactionGainLossNet",
                                          "GainLossOnDispositionOfIntangibleAssets"]),
    ("sale or revaluation of investments", ["GainLossOnInvestments", "GainLossOnSaleOfInvestments", "GainLossOnSaleOfEquityInvestments",
                                            "MarketableSecuritiesRealizedGainLoss", "EquitySecuritiesFvNiGainLoss", "EquitySecuritiesFvNiRealizedGainLoss",
                                            "DebtAndEquitySecuritiesGainLoss", "AvailableForSaleSecuritiesGrossRealizedGainLossNet",
                                            "EquityMethodInvestmentRealizedGainLossOnDisposal", "GainLossOnSaleOfStockInSubsidiary"]),
    ("deconsolidation", ["DeconsolidationGainOrLossAmount", "DeconsolidationRevaluationOfRetainedInvestmentGainOrLossAmount"]),
    ("debt extinguishment", ["GainsLossesOnExtinguishmentOfDebt"]),
    ("litigation settlement", ["GainLossRelatedToLitigationSettlement"]),
]

def _ttm_item(facts, tag, end):
    """A one-off line over the twelve months ending at end, or None when the tag has no figure in that window.
    Parts of the window the tag is not filed for count as none: a filer tags the line only for periods that have it."""
    rows = _rows(facts, [tag])
    if not rows: return None
    t = ttm(rows)
    if t and _date(t["end"]) == _date(end): return t["val"]
    E = _date(end)
    dur = lambda r: (_date(r["end"]) - _date(r["start"])).days
    near = lambda d, x: abs((_date(d) - x).days) <= 12
    ann = [r for r in rows if 330 <= dur(r) <= 400]
    a = next((r for r in ann if near(r["end"], E)), None)
    if a: return a["val"]
    fy = max((r for r in ann if E - datetime.timedelta(days=365) < _date(r["end"]) < E), key=lambda r: r["end"], default=None)
    ytd = max((r for r in rows if near(r["end"], E) and dur(r) < 330), key=dur, default=None)
    prev = ytd and next((r for r in rows if near(r["end"], E - datetime.timedelta(days=365)) and abs(dur(r) - dur(ytd)) <= 10), None)
    if not (fy or ytd): return None
    return (fy["val"] if fy else 0) + (ytd["val"] if ytd else 0) - (prev["val"] if prev and fy else 0)

def earnings_inputs(facts):
    """The pre-tax breakdown future_earnings needs, from XBRL company facts: TTM pre-tax income from continuing
    operations and its end, TTM operating income, and the one-off gains and losses tagged for the same twelve
    months (one_off_gains_ttm is their net sum, gains positive; one_off_items lists them). Values are None
    when not tagged. Meant to sit beside net_income_ttm in engine.valuation.fundamentals."""
    pre = ttm(_rows(facts, PRETAX_TAGS) or _rows(facts, ["ProfitLossBeforeTax"], ns="ifrs-full"))
    op = ttm(_rows(facts, ["OperatingIncomeLoss"]) or _rows(facts, ["ProfitLossFromOperatingActivities"], ns="ifrs-full"))
    out = dict(pretax_income_ttm=pre and pre["val"], pretax_income_ttm_end=pre and pre["end"],
               operating_income_ttm=op and op["val"], operating_income_ttm_end=op and op["end"],
               one_off_gains_ttm=None, one_off_items=[])
    if pre:
        for what, tags in ONE_OFF:
            vals = [(t, v) for t, v in ((t, _ttm_item(facts, t, pre["end"])) for t in tags) if v]
            if vals:
                t, v = max(vals, key=lambda x: abs(x[1]))
                out["one_off_items"].append(dict(what=what, tag=t, val=v))
        out["one_off_gains_ttm"] = sum(i["val"] for i in out["one_off_items"])
    return out

def cached_companyfacts(cik):
    """XBRL company facts for cik from the local SEC cache (engine.ingestion.sec.http), or None.
    Never makes a request: scoring reads what discovery already fetched."""
    from engine.ingestion.sec.http import CACHE
    url = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{str(cik).zfill(10)}.json"
    fn = os.path.join(CACHE, hashlib.sha1(url.encode()).hexdigest() + ".gz")
    try:
        return json.loads(gzip.open(fn).read()).get("facts") or None
    except (OSError, EOFError, ValueError, AttributeError):
        return None

def cached_fetch(url):
    """Bytes of an SEC URL from the local cache (engine.ingestion.sec.http); never makes a request (raises when not cached)."""
    from engine.ingestion.sec.http import CACHE
    with gzip.open(os.path.join(CACHE, hashlib.sha1(url.encode()).hexdigest() + ".gz")) as fh: return fh.read()

def cached_identity(today=None):
    """SEC listing identity (engine.ingestion.sec.identity) read from the local SEC cache only: SEC's ticker file and the
    submissions discovery already fetched."""
    from engine.ingestion.sec import identity as ID
    return ID.Identity(fetch=cached_fetch, today=today)

UNREADABLE = "SEC's company_tickers_exchange.json could not be read, so the listing was not checked"

def ticker_file_readable(ident):
    """True when SEC's ticker file can be read through ident (the local cache for cached_identity)."""
    from engine.ingestion.sec import identity as ID
    try:
        ident.owner("A")
        return True
    except ID.IdentityUnavailable:
        return False

def sec_listing(c, ident):
    """(tickers, identity) of a discovered company, from SEC's files in the local cache. identity: the fields of
    identity.compact_record (listing_status, reporting_status, securities, equity_ticker, equity_reason); tickers: the
    equity ticker alone (the only symbol priced), or [] when the company has an eligibility reason (no quote is asked for a
    symbol that is not its verified equity). When the cache gives nothing for the CIK (no SEC ticker, submissions not
    cached), the record's own identity fields (written by sec_search.profile) are used if they are in the current form;
    when neither is, the identity is unknown (None) and the record's own tickers are kept: nothing is assumed, but main()
    never prices one of them that SEC's ticker file gives another CIK (_other_owns). When SEC's ticker file cannot be read:
    ([], None), and main() scores nothing (fails closed)."""
    from engine.ingestion.sec import identity as ID
    from engine.scoring.pillars import universe as U
    try:
        rec = ident.record(c["cik"])
    except ID.IdentityUnavailable:
        return [], None
    x = ID.compact_record(rec) if rec.get("known") and ID.status_known(rec.get("listing_status")) else None
    if x is None and "equity_reason" in c and ID.status_known(c.get("listing_status")):
        x = {k: c.get(k) for k in ID.IDENTITY_FIELDS}
    if x is None: return list(c.get("tickers") or []), None
    return ([] if U.excluded(x) or not x.get("equity_ticker") else [x["equity_ticker"]]), x

def _current(f, key):
    """f[key + '_ttm'] when its twelve months end at the latest reported period (within 12 days), else None."""
    v, end, latest = f.get(key + "_ttm"), f.get(key + "_ttm_end"), revenue_period_end(f)
    if v is None or not _date(end) or not latest or abs((_date(end) - _date(latest)).days) > 12: return None
    return v

ONE_OFF_KINDS = "sale of assets or investments, deconsolidation, discontinued operations, a tax valuation allowance release"

def future_earnings(ctx):
    """(earnings proxy, note), or (None, why) when it cannot be told. GAAP net income carries one-off items
    (a gain on selling investments or a business, deconsolidating a divested unit, discontinued operations,
    a tax benefit from releasing a valuation allowance), so the base is recurring earnings: pre-tax income
    from continuing operations for the latest twelve months, less the one-off gains and losses tagged for the
    same months, taxed at TAX. Without that breakdown positive net income is unknown; a reported loss stays
    a loss unless operating income is positive. Positive recurring earnings must also be possible from
    operations: TTM revenue known and positive, and no more than gross profit (or revenue when gross profit
    is not tagged). Contracted incremental revenue with an unknown margin leaves the total unknown; it is
    never added at zero."""
    f, k = ctx["f"], ctx["contracts"]
    ni = f.get("net_income_ttm")
    gm, _ = gross_margin(f)
    rev = f.get("revenue_ttm")
    nis = f"TTM net income ${ni/1e6:.1f}M" if ni is not None else "TTM net income unknown"
    pre = _current(f, "pretax_income")
    if pre is not None:
        items = f.get("one_off_items") or []
        core = pre - (f.get("one_off_gains_ttm") or 0)
        e = core * (1 - TAX) if core > 0 else core
        shown = [i for i in items if abs(i["val"]) >= 5e4]
        small = sum(i["val"] for i in items if abs(i["val"]) < 5e4)
        base = (f"recurring earnings ${e/1e6:.1f}M (pre-tax income from continuing operations ${pre/1e6:.1f}M"
                + "".join(f", {i['what']} ${i['val']/1e6:+.1f}M taken out" for i in shown)
                + (f", smaller one-off items ${small/1e3:+.0f}K taken out" if small else "")
                + (f", taxed at {TAX:.0%}" if core > 0 else "") + f"; {nis})")
        if core > 0:
            if rev is None or rev <= 0:
                return None, base + (": TTM revenue unknown" if rev is None else f": TTM revenue ${rev/1e6:.1f}M is not positive") + \
                       ", so it cannot be told whether these earnings are recurring"
            cap, what = (gm * rev, "gross profit") if gm is not None else (rev, "revenue")
            if core > cap:
                return None, base + f": pre-tax earnings ${core/1e6:.1f}M exceed TTM {what} ${cap/1e6:.1f}M, so they include gains not tagged as one-off; recurring earnings are unknown"
    else:
        p, pend = f.get("pretax_income_ttm"), f.get("pretax_income_ttm_end")
        missing = (f"pre-tax income from continuing operations is on file only for the twelve months to {pend}, not the latest "
                   f"reported period ({revenue_period_end(f) or 'unknown'})" if p is not None and pend else
                   "pre-tax income from continuing operations is not on file for the latest twelve months")
        if ni is None: return None, "net income TTM unknown, and " + missing
        if ni > 0:
            return None, nis + f"; {missing}, so one-off items ({ONE_OFF_KINDS}) cannot be taken out: recurring earnings are unknown"
        op = _current(f, "operating_income")
        if op is not None and op > 0:
            return None, nis + f" with TTM operating income ${op/1e6:.1f}M positive and no pre-tax breakdown: the loss may be one-off, so recurring earnings are unknown"
        e, base = ni, nis + " (a reported loss; no pre-tax breakdown on file)"
    inc = ((k or {}).get("totals") or {}).get("incremental_annual_usd")
    if inc and gm is None:
        return None, base + f"; contracted incremental revenue ${inc/1e6:.0f}M a year at an unknown margin, so earnings with contracts are unknown"
    add = inc * gm * (1 - TAX) if inc else 0
    note = base + (f" + after-tax gross profit on ${inc/1e6:.0f}M contracted incremental revenue at {gm:.0%} TTM gross margin" if inc else "")
    return e + add, note

LOWER_BOUND = ("more_than", "estimated", "at_least")   # engine.valuation.contracts: an annual value that is a floor

def unsized_contracts(k):
    """(names, lower): counted contracts whose incremental revenue is unknown or only a floor, and contracts
    not counted because their status is not recognized. lower is True when the contracted incremental
    revenue total is therefore a lower bound (engine.valuation.contracts totals say so too)."""
    if not k: return [], False
    t = k.get("totals") or {}
    names = [c.get("counterparty") or c.get("id") for c in k.get("contracts") or []
             if c.get("incremental_annual_usd") is None or c.get("annual_qualifier") in LOWER_BOUND]
    names += [c.get("counterparty") or c.get("id") for c in k.get("excluded") or [] if "until reviewed" in (c.get("excluded_reason") or "")]
    n = (t.get("incremental_unknown") or 0) + (t.get("status_unknown") or 0)
    lower = bool(names or n or t.get("incremental_qualifier"))
    names = list(dict.fromkeys(str(x) for x in names)) or ([f"{n} contract(s)"] if n else ["a contract value given as a minimum"] if lower else [])
    return names, lower

# the rule a valuation decided without the price states in its reason (and the scores page in its method note)
NO_EARNINGS_RULE = "valuation 0 when recurring earnings are not positive, whatever the price"

def _valuation_core(ctx):
    """(points, why). Also sets ctx["_valuation_uses_price"]: True only when the result depends on the market cap or
    price (a multiple of positive earnings), and ctx["_valuation_public_why"]: the reason without the price and the
    multiples, when the result does not depend on them (earnings unknown or not positive decide it whatever the price)."""
    m = ctx["m"]
    ctx["_valuation_uses_price"], ctx["_valuation_public_why"] = False, None
    mc = m.get("fd_market_cap") or m.get("market_cap")
    if not mc: return None, "no current market cap (market data not refreshed)"
    basis = "fully diluted market cap" if m.get("fd_market_cap") else "market cap"
    e, note = future_earnings(ctx)
    ctx["_earnings_note"] = note
    if e is None:
        ctx["_valuation_public_why"] = note
        return None, note
    hist = ""
    v = ctx.get("v") or {}
    if v.get("ev_ebitda") is not None or v.get("ev_revenue") is not None:
        bits = [f"EV/revenue {v['ev_revenue']:.1f}" if v.get("ev_revenue") is not None else "",
                f"EV/EBITDA {v['ev_ebitda']:.1f}" if v.get("ev_ebitda") is not None else ""]
        hist = "; " + ", ".join(b for b in bits if b)
    if e <= 0:
        # no positive earnings: 0 points whatever the price, so the result is not price data (the reason without the cap is public)
        with_k = " even with contracts" if ((ctx["contracts"] or {}).get("totals") or {}).get("incremental_annual_usd") else ""
        pub = f"earnings not positive{with_k} ({note}); {NO_EARNINGS_RULE}"
        pts, why = 0, f"{basis} ${mc/1e6:.0f}M ({m.get('price_date')}); {pub}{hist}"
    else:
        pe = mc / e
        pts, why = steps(-pe, [(-10, 30), (-15, 24), (-20, 18), (-30, 10), (-50, 4)]), f"{pe:.0f}x future earnings proxy on {basis} ${mc/1e6:.0f}M ({m.get('price_date')}); {note}{hist}"
        pub = None; ctx["_valuation_uses_price"] = True
    names, lower = unsized_contracts(ctx["contracts"])
    if lower:
        # contracts not sized add gross profit at the TTM margin: with a positive margin earnings can only be
        # higher (the multiple is an upper bound), with a gross loss only lower. Keep points that cannot change.
        gm, _ = gross_margin(ctx["f"])
        who = ", ".join(names)
        if gm is None or (gm > 0 and pts < 30) or (gm < 0 and pts > 0):
            effect = ("its margin is unknown" if gm is None else "with a gross loss earnings could be lower" if gm < 0 else
                      "the multiple is an upper bound" if e > 0 else "earnings with all contracts could be positive")
            tail = f"; but contracted incremental revenue is only a lower bound (not sized: {who}), so {effect} and sizing them could change the points"
            if pub is not None: ctx["_valuation_public_why"] = pub + tail
            return None, why + tail
        tail = f"; contracts not sized ({who}) cannot change the points"
        why += tail
        if pub is not None: pub += tail
    ctx["_valuation_public_why"] = pub
    return pts, why

PCT_STEPS = [(-20, 30), (-40, 24), (-60, 18), (-80, 10), (-95, 4)]   # cheapest fifth of its own history = 30
PCT_WEIGHT = 0.2

def history_part(ctx):
    """(percentile or None, text, public text): the history percentile part of the valuation criterion and what to say
    about structural breaks. Percentiles are over the comparable window (engine.valuation.history.apply_window)."""
    v = ctx.get("v") or {}
    pw, st = v.get("pct_window"), v.get("structural") or {}
    notes, pub = [], []
    if st.get("breaks"):
        t = "structural break: " + "; ".join(st["breaks"]) + (f"; history before {st['comparable_since']} is not comparable" if st.get("comparable_since") else "")
        notes.append(t); pub.append(t)
    if st.get("possible_breaks"):
        t = "possible structural break, size unknown: " + "; ".join(st["possible_breaks"])
        notes.append(t); pub.append(t)
    pcts = [v[k] for k in ("ev_revenue_pct", "ev_ebitda_pct") if v.get(k) is not None]
    mean = sum(pcts) / len(pcts) if pcts else None
    if pw is None:
        return None, "", ""
    if mean is not None:
        since = pw.get("start") or "the start of its history"
        notes.append(f"{'/'.join(str(x) for x in pcts)}th percentile (EV/revenue, EV/EBITDA) of its comparable history since {since}")
    else:
        t = "percentile part not scored: " + (pw.get("reason") or "no percentile available")
        notes.append(t); pub.append(t)
    full = [v[k] for k in ("ev_revenue_pct_full", "ev_ebitda_pct_full") if v.get(k) is not None]
    if full and pw.get("full_window_comparable") is False:
        notes.append(f"full-window percentile {'/'.join(str(x) for x in full)}th shown for reference, not comparable ({pw.get('full_window_reason')})")
    if pw.get("structural_checked") is False:
        t = "structural changes not checked"
        notes.append(t); pub.append(t)
    return mean, "; ".join(notes), "; ".join(pub)

def valuation(ctx):
    """(points, why). ctx["_valuation_uses_price"] says whether the points depend on the price (a multiple of positive
    earnings, or the history percentile blended in); ctx["_public_why"]["valuation"] is the reason for tracked files
    when the price is licensed: without the prices and multiples, and with the price-free reason when the result
    does not depend on the price."""
    pts, why = _valuation_core(ctx)
    if not (ctx["m"].get("fd_market_cap") or ctx["m"].get("market_cap")): return pts, why
    mean, text, pub = history_part(ctx)
    if pts is not None and mean is not None:
        pts = int(round((1 - PCT_WEIGHT) * pts + PCT_WEIGHT * steps(-mean, PCT_STEPS)))
        ctx["_valuation_uses_price"] = True         # the percentile of EV/revenue and EV/EBITDA comes from the price
    if text: why += "; " + text
    # the same reason without the prices and multiples, for tracked files when the price is licensed
    free = None if ctx.get("_valuation_uses_price") else ctx.get("_valuation_public_why")
    ctx["_public_why"] = dict(valuation=(free if free is not None else "valuation from price data (private)"
                                         + (f"; {ctx['_earnings_note']}" if ctx.get("_earnings_note") else ""))
                              + (f"; {pub}" if pub else ""))
    return pts, why

def incremental_profitability(ctx):
    j = ctx["j"].get("incremental_profitability")
    if j: return j["points"], "judgment: " + j.get("why", "")
    gm, why = gross_margin(ctx["f"])
    if gm is None: return None, why
    return steps(gm, [(0.6, 25), (0.45, 20), (0.3, 14), (0.2, 9), (0.1, 4)]), f"TTM gross margin {gm:.0%} (proxy for the margin on new revenue)"

def balance_sheet(ctx):
    """Two halves of 10: free cash flow (or runway when burning cash), and cash against debt plus customer
    notes. Debt that is not reported is unknown, not zero (None means no debt tag was found, not "no debt"),
    and a cash or debt figure more than a year older than the latest period is not current: either leaves
    that half unknown. With only one half known the criterion is not scored."""
    f, k = ctx["f"], ctx["contracts"]
    b = balance_inputs(ctx)
    cash, debt = b["cash"], b["debt"]
    pts, why, known = 0, [], 0
    if f.get("fcf_ttm") is not None:
        if f["fcf_ttm"] >= 0: known += 1; pts += 10; why.append("free cash flow positive")
        else:
            ry = f.get("runway_years") if cash is not None else None   # runway is cash / burn: stale with the cash
            if ry is not None: known += 1; pts += steps(ry, [(3, 6), (1.5, 3)]); why.append(f"burning cash, runway {ry:.1f} years")
            else: why.append("burning cash, runway unknown")
    cdebt = ((k or {}).get("totals") or {}).get("customer_investment_debt_usd") or 0
    note = f" (incl. ${cdebt/1e6:.0f}M customer note)" if cdebt else ""
    if cash is not None and debt is not None:
        known += 1
        d = debt + cdebt
        pts += 10 if cash >= d else (5 if d <= 2 * cash else 0)
        why.append(f"cash ${cash/1e6:.0f}M vs debt ${d/1e6:.0f}M" + note)
    elif cash is not None:
        why.append(f"cash ${cash/1e6:.1f}M vs debt unknown" + (f" (customer note ${cdebt/1e6:.0f}M known)" if cdebt else ""))
    elif debt is not None:
        why.append(f"debt ${(debt + cdebt)/1e6:.1f}M{note} vs cash unknown")
    for s in b["stale"]:
        why.append(f"{s['name']} ${s['value']/1e6:.1f}M is dated {s['date']}, more than {STALE_DAYS} days before the latest reported period, so not used")
    if not known: return None, "; ".join(why) or "no cash flow or balance sheet data"
    if known == 1: return None, "; ".join(why) + " (only one of the two inputs; not scored)"
    return pts, "; ".join(why)

def unsized_customer_instruments(k):
    """How many dilutive customer instruments (notes, warrants, shares) have no dilution figure.
    Uses the contracts module's count when present; older contracts files lack it, so the rows are read."""
    if not k: return 0
    t = k.get("totals") or {}
    if t.get("customer_investment_dilution_unknown") is not None:
        return t["customer_investment_dilution_unknown"]
    rx = re.compile(r"convertible|warrant|stock|shares|equity", re.I)
    return sum(1 for ci in k.get("customer_investments") or [] if ci.get("dilution_at_current_price") is None
               and (ci.get("warrant_shares") or ci.get("issued_shares") or rx.search(ci.get("instrument") or "")))

def dilution(ctx):
    """Share count change YoY, less 2 when customer notes, warrants or shares not yet in the count could add
    more than 2%. A customer instrument that cannot be sized (e.g. a convertible note with no market cap)
    makes the criterion unknown, unless the points cannot change: the 2% is already passed, or the points
    are already 0. Shares already in the share count are not counted again (engine.valuation.contracts).
    A share count more than STALE_DAYS older than the latest reported period is not current: unknown."""
    y, code, reason = share_dilution(ctx["f"])
    if code == "SHARES_STALE":
        old, raw = stale_shares(ctx["f"]), ctx["f"].get("shares_yoy")
        return None, f"share count dated {old[0]}, more than {STALE_DAYS} days before the latest reported period ({old[1]})" + (
            f": its {raw:+.1%} change is not current" if raw is not None else "")
    if code == "SPLIT_UNRESOLVED": return None, f"share count change unresolved (SPLIT_UNRESOLVED: {reason})"
    if y is None: return None, f"share count history unknown ({reason})" if reason else "share count history unknown"
    pts = steps(-y, [(-0.02, 10), (-0.05, 7), (-0.10, 4), (-0.25, 2)])
    k = ctx["contracts"]
    d = ((k or {}).get("totals") or {}).get("customer_investment_dilution")
    n = unsized_customer_instruments(k)
    why = f"shares {y:+.1%} YoY"
    if d and d > 0.02:
        pts = max(0, pts - 2); why += f"; customer notes or warrants could add about {d:.0%} more shares"
        if n: why += f" (and {n} more customer instrument(s) of unknown size)"
    elif n:
        unsized = f"{n} customer note(s) or warrant(s) whose dilution cannot be sized" + (f" (the others add about {d:.0%})" if d else "")
        if pts > 0: return None, why + f"; {unsized}, so not scored"
        why += f"; {unsized}"
    return pts, why

# ------------------------------------------------------------------ evidence
def primary_source(ctx):
    k = ctx["contracts"]
    if k and any(e.get("url", "").startswith("https://www.sec.gov/Archives") for c in k["contracts"] + k["aggregates"] for e in c.get("evidence", [])):
        return 30, "reviewed contract or backlog record citing a filed document"
    if any(r["confidence"] == "high" and r["type"] in ("supplies", "purchases_from", "contract_with", "licenses_to") for r in ctx["rels"]):
        return 24, "high-confidence relationship passage in the company's own filing"
    if any(m.get("verdict") in ("keep", "sec_candidate") for m in ctx["makers"]):
        return 12, "product confirmed in a filing or primary source by chain research"
    if any(r["confidence"] == "medium" for r in ctx["rels"]):
        return 12, "medium-confidence filing passage only"
    return 0, "no primary-source evidence on file"

def customer_confirmation(ctx):
    k = ctx["contracts"]
    cis = [ci for ci in (k or {}).get("customer_investments", []) if ci.get("investor_is_customer") is not False]
    if cis:
        ci = cis[0]
        return 25, f"customer invested: {ci['investor']} {ci['instrument']}"
    if any(r.get("corroborated") for r in ctx["rels"]):
        return 25, "the counterparty's own filing names the relationship"
    if any(m.get("agreements") and any(a.get("binding") == "yes" for a in m["agreements"]) for m in ctx["makers"]):
        return 15, "binding agreement confirmed by chain research"
    if k and any("EX-10" in (e.get("form") or "") for c in k["contracts"] for e in c.get("evidence", [])):
        return 15, "bilateral agreement filed as an exhibit"
    if k and any(c.get("counterparty_named") for c in k["contracts"]):
        return 5, "customer named only in the company's own releases"
    return 0, "no confirmation from a customer"

FIELDS = ("revenue_ttm", "gross_margin_ttm", "net_income_ttm", "ocf_ttm", "capex_ttm", "shares")
def financial_completeness(ctx):
    f, m = ctx["f"], ctx["m"]
    b = balance_inputs(ctx)
    cur = dict(cash=b["cash"], debt=b["debt"], market_cap=m.get("market_cap"))
    stale = {s["name"] for s in b["stale"]} | ({"shares"} if f.get("shares") is not None and stale_shares(f) else set())
    ok = lambda x: f.get(x) is not None and x not in stale
    have = [x for x in FIELDS if ok(x)] + [x for x in ("cash", "debt", "market_cap") if cur[x] is not None]
    missing = [x + (" (stale)" if x in stale else "") for x in FIELDS if not ok(x)] + \
              [x + (" (stale)" if x in stale else "") for x in ("cash", "debt", "market_cap") if cur[x] is None]
    return 20 * len(have) // 9, f"{len(have)} of 9 key fields" + (f"; missing {', '.join(missing)}" if missing else "")

def specificity(ctx):
    mk = ctx["makers"]
    if any(m.get("verdict") == "keep" for m in mk):
        m = next(m for m in mk if m.get("verdict") == "keep")
        return 15, f"confirmed maker of {m['node_name']} ({m['chain']} chain)"
    if any(m.get("verdict") in ("keep_flagged", "sec_candidate") for m in mk):
        m = next(m for m in mk if m.get("verdict") in ("keep_flagged", "sec_candidate"))
        return 8, f"probable maker of {m['node_name']} ({m['chain']} chain), not yet confirmed"
    if ctx["j"].get("theme"):
        return 4, f"theme only: {ctx['j']['theme']}"
    return 0, "no product or chain position recorded"

def freshness(ctx):
    """Age of the oldest dated figure the scores use (revenue period, share count, cash, debt), so one
    recent share count cannot make a years-old balance sheet look current; stale cash or debt is not
    used by the other criteria and is named here."""
    today, f = ctx["today"], ctx["f"]
    b = balance_inputs(ctx)
    used = [d for d in (revenue_period_end(f), f.get("shares_date"),
                        b["cash_date"] if b["cash"] is not None else None, b["debt_date"] if b["debt"] is not None else None) if _date(d)]
    old = min(used, key=_date) if used else None
    age = days_since(old, today) if old else None
    pts = 0 if age is None else steps(-age, [(-120, 10), (-240, 6), (-400, 3)])
    why = f"oldest reported figure used {old} ({age} days)" if age is not None else "no dated filing data"
    if b["stale"]:
        why += "; not used: " + ", ".join(f"{s['name']} dated {s['date']}" for s in b["stale"])
    mage = days_since(ctx["m"].get("price_date") or "", today) if ctx["m"].get("market_cap") else None
    if mage is not None and mage > 30:
        pts = max(0, pts - 3); why += f"; market cap {mage} days old"
    return pts, why

FUNCS = dict(bottleneck=bottleneck, substitution=judged("substitution", "substitution"), demand_growth=demand_growth,
             commitments=commitments, pricing_power=judged("pricing_power", "pricing power"),
             valuation=valuation, incremental_profitability=incremental_profitability, balance_sheet=balance_sheet,
             capacity=judged("capacity", "capacity"), dilution=dilution,
             primary_source=primary_source, customer_confirmation=customer_confirmation,
             financial_completeness=financial_completeness, specificity=specificity, freshness=freshness)

def tally(parts, group):
    earned = sum(p["points"] for k, p in parts.items() if k in MAX[group] and p["points"] is not None)
    assessed = sum(MAX[group][k] for k, p in parts.items() if k in MAX[group] and p["points"] is not None)
    unknown = [k for k in MAX[group] if parts[k]["points"] is None]
    return dict(earned=earned, assessed=assessed, unknown=unknown, low=earned, high=earned + (100 - assessed),
                pct=round(100 * earned / assessed) if assessed else None)

PRICED_IN, CHEAP = 10, 24   # valuation points: 10 is 20-30x future earnings, 24 is 10-15x

def situation(s, parts=None):
    """s: the three tallies; parts: the criteria (only parts['valuation'] is read). The price verdicts
    (priced in, candidate, cheap) need the valuation criterion itself to be assessed: margin, balance
    sheet and capacity points cannot hide a 0/30 valuation, and no price means no price verdict."""
    b, i, e = s["business"], s["investment"], s["evidence"]
    if b["assessed"] < 60: return "insufficient data"
    bp, ip, ep = b["pct"], i["pct"] if i["assessed"] >= 60 else None, e["earned"]
    v = ((parts or {}).get("valuation") or {}).get("points")
    if bp < 40:
        return "cheap, no moat" if v is not None and v >= CHEAP and ip is not None and ip >= 60 else "pass"
    if bp >= 60:
        if v is not None and v <= PRICED_IN: return "exceptional business, priced in"
        if v is not None and ip is not None and ip >= 60 and ep >= 60: return "candidate"
        if (ip is None or ip >= 40) and (ep < 60 or v is None): return "promising, needs research"
    return "mixed"

def chain_makers(sector):
    """cik -> chain positions from sectors/<sector>/chains/*.json."""
    out = {}
    d = os.path.join(config.sector_dir(sector), "chains")
    if not os.path.isdir(d): return out
    import re
    for fn in sorted(os.listdir(d)):
        if not fn.endswith(".json"): continue
        c = licensing.read_json(os.path.join(d, fn))
        nodes = {n["id"]: n for n in c["nodes"]}
        for m in c["makers"]:
            if not m.get("cik"): continue
            n = nodes.get(m["node_id"], {})
            qn = None
            q = n.get("qualified_count") or ""
            mm = re.search(r"\d+", q) if isinstance(q, str) else None
            if isinstance(q, int): qn = q
            elif mm: qn = int(mm.group(0))
            out.setdefault(str(m["cik"]).zfill(10), []).append(dict(chain=c["chain"], node_id=m["node_id"], node_name=n.get("name", m["node_id"]),
                                                                  node_priority=n.get("priority"), qualified_n=qn, verdict=m.get("verdict"),
                                                                  agreements=m.get("agreements")))
    return out

def _other_owns(ident, sym, cik):
    """True when SEC's ticker file gives sym to a CIK other than cik. False when it gives it to none, or the file cannot be
    read (main() then scores nothing: every company is "listing not checked, not scored", as ticker_file_readable tells)."""
    from engine.ingestion.sec import identity as ID
    try:
        o = ident.owner(sym)
    except ID.IdentityUnavailable:
        return False
    return bool(o) and str(o.get("cik") or "").lstrip("0") != str(cik).lstrip("0")

def _not_other(ident, sym, cik):
    """True when SEC's ticker file gives sym to no CIK, or to this one (an old symbol a research file still keys)."""
    from engine.ingestion.sec import identity as ID
    try:
        o = ident.owner(sym)
    except ID.IdentityUnavailable:
        return False
    return not o or str(o.get("cik") or "").lstrip("0") == str(cik).lstrip("0")

def main(sector, tickers=None, private=False, ident=None):
    """Score the sector's discovered companies. ident: the SEC listing identity (default: cached_identity, the local SEC
    cache only). A company's ticker is its SEC equity_ticker. A company with an eligibility reason (not reporting, SEC
    reports not current, equity delisted, pending, unresolved or not listed) is not scored: it is listed under not_scored
    with the reason (engine.scoring.pillars.universe, the same rule as the pillar universe). Fails closed: when
    SEC's ticker file cannot be read, no company is scored ("listing not checked, not scored", with the reason) and no
    quote is asked for. A company whose own status SEC's data cannot give (no SEC ticker, submissions not cached) keeps
    its own ticker, but gets no quote and no price history for a symbol SEC gives another CIK."""
    from engine.ingestion.sec import identity as ID
    from engine.scoring.pillars import universe as U
    today = datetime.date.today()
    d = config.data_dir(sector)
    D = json.load(open(f"{d}/discovered.json"))["companies"]
    rels = json.load(open(f"{d}/relationships.json"))["relationships"]
    K = json.load(open(f"{d}/contracts.json"))["companies"] if os.path.exists(f"{d}/contracts.json") else {}
    jf = os.path.join(config.ROOT, "research", "scores", "judgments.json")
    J = json.load(open(jf)) if os.path.exists(jf) else {}
    CM = chain_makers(sector)
    vf = f"{d}/valuation.json"
    V = licensing.read_full(vf)   # full records (prices and what comes from them) when this machine has them and they are not older than the tracked file
    by_subj = {}
    for r in rels: by_subj.setdefault(r["subject"], []).append(r)
    has_rel = {s for s, rs in by_subj.items() if any(r["confidence"] == "high" and r["type"] in ("supplies", "purchases_from", "contract_with", "licenses_to") for r in rs)}
    want = {t.upper() for t in tickers} if tickers else None
    # quote-site market caps are typed into private/research/market_data/quotes.csv: licensed, so tracked files never hold them
    from engine.ingestion import market_data
    from engine.valuation.metrics import metrics as market_metrics
    ident = ident or cached_identity(today)
    readable = ticker_file_readable(ident)
    SEC = {c["cik"]: sec_listing(c, ident) if readable else ([], None) for c in D}
    unknown = sum(ls is None for _, ls in SEC.values())
    if not readable: print("SEC's ticker file could not be read from the cache: no company is scored (listing not checked)", file=sys.stderr)
    elif unknown: print(f"{unknown} companies with no readable SEC listing status: scored on their own tickers", file=sys.stderr)
    # a company whose status is unknown is never priced with a symbol SEC gives another CIK (its quote is that company's)
    priced = lambda t, cik, ls: bool(t) and (ls is not None or not _other_owns(ident, t, cik))
    # quotes only for the equity ticker: a debt, preferred, warrant, right, unit or unknown-type line is never priced
    QUOTES = {t: x for t, x in market_data.CSVProvider().quotes(
        [SEC[c["cik"]][0][0] for c in D if SEC[c["cik"]][0] and priced(SEC[c["cik"]][0][0], c["cik"], SEC[c["cik"]][1])]).items() if x.get("licensed")}
    rows, not_scored, K = [], [], dict(K)
    for c in D:
        cik = c["cik"]; sec_t, ls = SEC[cik]; t = (sec_t or [""])[0]
        # research files may key an older symbol: the record's own tickers, then its former_tickers (discovered.json since D1)
        names = sec_t + [x for x in dict.fromkeys((c.get("tickers") or []) + (c.get("former_tickers") or [])) if x not in sec_t]
        if want is not None and not want & {x.upper() for x in names}: continue
        if want is None and "cik:" + cik not in has_rel and cik not in CM and not any(x in K or x in J for x in names): continue
        if U.excluded(ls) or not readable:
            el = U.reasons(ls) if readable else []
            # a symbol SEC's ticker file still gives the CIK (a debt, preferred or unknown-type line) is not a former ticker
            olines = [x for x in (ls or {}).get("securities") or [] if x.get("ticker") and x["ticker"] not in sec_t
                      and x.get("listing") in ("exchange_listed", "otc")]
            other = [x["ticker"] for x in olines]
            former = [x for x in names if x not in sec_t and x not in other] or ([] if other else names)
            # R5 F23: each such line carries its class's type (the cover page's or Form 25's class title, else "type
            # unknown"): none of them is the company's verified equity, so none is shown bare
            other = [f'{x["ticker"]} ({ID.TYPE_WORDS.get(x.get("security_type") or "unknown") or "type unknown"})' for x in olines]
            not_scored.append(dict(ticker=None, former_tickers=former, **({"other_sec_lines": other} if other else {}), cik=cik, name=c.get("name"),
                                   **{k: (ls or {}).get(k) for k in ID.IDENTITY_FIELDS if k != "securities"},
                                   eligibility=[{k: e.get(k) for k in ("code", "form", "accession", "date")} for e in el],
                                   situation=U.not_scored_label(ls) if readable else U.UNCHECKED,
                                   reason="; ".join(e["text"].rstrip(".") for e in el) if el else UNREADABLE))
            continue
        kt = next((x for x in names if x in K), t)
        if t and kt != t and t not in K: K[t] = K[kt]
        jt = next((x for x in names if x in J), t)
        m = dict(c.get("metrics") or {})
        for x in ("cash", "debt"):   # metrics keeps one balance_sheet_date; the profile has each figure's own date
            p = c.get(x)
            if isinstance(p, dict) and p.get("end") and p.get("val") == m.get(x): m.setdefault(f"{x}_date", p["end"])
        # the valuation file may key an older symbol, as K and J do; never one SEC now gives another CIK
        vt = next((x for x in names if x in V and (x in sec_t or _not_other(ident, x, cik))), t)
        v = (V.get(vt) or {}).get("now") if priced(vt, cik, ls) else None     # unknown status: see priced
        if v and v.get("market_cap") and (v.get("date") or "") >= (m.get("price_date") or ""):
            # price history beats a one-off quote: market cap, EV and fully diluted values computed from SEC filings
            m.update(market_cap=v["market_cap"], fd_market_cap=v.get("fd_market_cap"), enterprise_value=v.get("ev"), price_date=v["date"],
                     market_source=V[vt].get("source"), market_cap_licensed="market_cap" in (v.get("licensed") or []))
        q = QUOTES.get(t.upper()) if priced(t, cik, ls) else None
        if q and (q.get("date") or "") >= (m.get("price_date") or ""):
            mm = market_metrics(c, q)   # the discovered file's own market figures (if any) are older or the same quote
            if mm["market_cap"] is not None:
                m.update(market_cap=mm["market_cap"], fd_market_cap=None, enterprise_value=mm["enterprise_value"], price=mm["price"],
                         price_date=mm["price_date"], market_source=mm["market_source"], market_cap_licensed=True)
        f = dict(c.get("fundamentals") or {})
        facts = None
        if "pretax_income_ttm" not in f:   # fundamentals built without the pre-tax breakdown: take it from cached company facts
            facts = cached_companyfacts(cik)
            if facts: f.update(earnings_inputs(facts))
        f = current_share_fields(f, cik, facts)
        ctx = dict(f=f, m=m, v=v, j=J.get(jt, {}), rels=by_subj.get("cik:" + cik, []),
                   contracts=K.get(t), makers=CM.get(cik, []), today=today)
        # the market cap is withheld from tracked files for any reason: licensed (a quote-site row, a provider price) or a
        # label that is not an SEC filing or the public typed quotes.csv row (a quote-site URL, a user-supplied note, none).
        # Then so is everything built from it: the valuation reason (and its points when they depend on the price).
        cap_private = bool(m.get("fd_market_cap") or m.get("market_cap")) and (
            bool(m.get("market_cap_licensed")) or not licensing._public_source(m.get("market_source")))
        parts = {}
        for group, crit in SCORES.items():
            for k, mx in crit:
                p, why = FUNCS[k](ctx)
                if p is not None: p = int(max(0, min(mx, p)))
                parts[k] = dict(points=p, max=mx, why=why, group=group)
                if k == "valuation" and cap_private:
                    pub_why = (ctx.get("_public_why") or {}).get("valuation") or "valuation from price data (private)"
                    if ctx.get("_valuation_uses_price"):
                        # computed from a licensed price: tracked files get an unassessed valuation (no points, no price verdict)
                        licensing.tag(parts[k], ["points", "why"]); parts[k]["points_public"] = None
                        parts[k]["why_public"] = pub_why
                    elif pub_why != why:
                        # decided without the price (earnings unknown or not positive): the points are public, the reason
                        # loses only the market cap and any multiple
                        licensing.tag(parts[k], ["why"]); parts[k]["why_public"] = pub_why
        s = {g: tally(parts, g) for g in SCORES}
        row = dict(ticker=t, cik=cik, name=c.get("name"), scores=s, situation=situation(s, parts), parts=parts,
                   equity_ticker=(ls or {}).get("equity_ticker"), reporting_status=(ls or {}).get("reporting_status"),
                         market_cap=ctx["m"].get("market_cap"), market_cap_date=ctx["m"].get("price_date"), market_source=ctx["m"].get("market_source"),
                         public_float=ctx["m"].get("public_float"), public_float_date=ctx["m"].get("public_float_date"),
                         fundamentals=ctx["f"], judged_by=ctx["j"].get("by"), theme=ctx["j"].get("theme"), user_rank=ctx["j"].get("user_rank"),
                         chains=sorted({m["chain"] for m in ctx["makers"]}))
        if cap_private:   # a quote-site cap (private quotes.csv), a provider price, or a cap whose label is not a filing
            keys = ["market_cap", "market_cap_date", "market_source"]
            if "points" in (parts["valuation"].get("licensed") or []):   # the tallies and verdict hold price-derived points
                pp = {k: dict(p, points=None) if k == "valuation" else p for k, p in parts.items()}
                s_pub = {g: tally(pp, g) for g in SCORES}
                row.update(scores_public=s_pub, situation_public=situation(s_pub, pp))
                keys += ["scores", "situation"]
            licensing.tag(row, keys)
        rows.append(row)
    rows.sort(key=lambda r: (-(r["scores"]["business"]["earned"] + r["scores"]["investment"]["earned"]), -r["scores"]["evidence"]["earned"]))
    not_scored.sort(key=lambda r: (r["name"] or "", r["cik"]))
    write(sector, rows, K, private, not_scored=not_scored)
    return rows

def fmt(s):
    return f"{s['earned']}/{s['assessed']}" + (f" ({s['low']}-{s['high']})" if s["assessed"] < 100 else "")

def not_scored_md(not_scored):
    """Markdown lines for the companies left out because SEC shows no current listing, then (only when there are any) those
    whose listing could not be checked."""
    if not not_scored: return ""
    def line(r):
        ft, ot = ", ".join(r.get("former_tickers") or []), ", ".join(r.get("other_sec_lines") or [])
        return (f'- {r["name"]} (CIK {int(r["cik"])}' + (f", former ticker {ft}" if ft else "") +
                (f", SEC lines not verified as its equity: {ot}" if ot else "") + f'): {r["situation"]}'
                + (f'; {r["reason"]}' if r.get("reason") else "") + ".\n")
    gone = [r for r in not_scored if r.get("eligibility")]
    unk = [r for r in not_scored if not r.get("eligibility")]
    out = []
    if gone:
        out.append("\n## Not scored: not an investable equity\n\nSEC's filings and ticker file show why, with the reporting status "
                   "(periodic reports, Form 15) and the equity's listing (Form 25, ticker file, cover page) kept apart. "
                   "They are left out of the scores (and of the pillar universe).\n\n")
        out += [line(r) for r in gone]
    if unk:
        out.append("\n## Not scored: listing not checked\n\nSEC's ticker file could not be read, so these listings were not "
                   "checked and they are left out (nothing is assumed).\n\n")
        out += [line(r) for r in unk]
    return "".join(out)

def md_text(sector, rows, not_scored=()):
    """The scores page for rows as given: pass public_view(rows) for the tracked file."""
    out = [f"# Three scores: {sector}\n\nGenerated by `engine.scoring.score`. Each score is points earned / points assessed, "
           "with the range it could still reach in brackets when some criteria are unknown. Unknown is never counted as zero or half. "
           "A research priority, not a recommendation. Rule: " + NO_EARNINGS_RULE + ".\n\n"
           "| Ticker | Business | Investment | Evidence | Situation | Unknown | Market cap |\n|---|---|---|---|---|---|---|\n"]
    for r in rows:
        s = r["scores"]
        unk = ", ".join(s["business"]["unknown"] + s["investment"]["unknown"])
        mc = f'${r["market_cap"]/1e6:,.0f}M ({r["market_cap_date"]})' if r.get("market_cap") else (licensing.NOTE if r.get("withheld") else "not refreshed")
        out.append(f'| {r["ticker"]} | {fmt(s["business"])} | {fmt(s["investment"])} | {s["evidence"]["earned"]} | {r["situation"]} | {unk} | {mc} |\n')
    out.append(not_scored_md(not_scored))
    out.append("\n## Why\n\n")
    for r in rows[:120]:
        out.append(f'### {r["ticker"]} {r["name"]}\n\n')
        for g in SCORES:
            out.append(f"- **{g}** {fmt(r['scores'][g])}: " + "; ".join(
                f'{k} {"?" if p["points"] is None else p["points"]}/{p["max"]} ({p["why"]})' for k, p in r["parts"].items() if p["group"] == g) + "\n")
        out.append("\n")
    return "".join(out)

def site_rows(rows, K):
    keepf = ("revenue_ttm", "revenue_q", "revenue_q_end", "revenue_q_yoy", "revenue_ytd_yoy", "revenue_restated", "gross_margin_ttm",
             "net_income_ttm", "fcf_ttm", "runway_years", "shares_yoy", "rpo", "rpo_date", "rpo_to_revenue")
    return [dict({k: r.get(k) for k in ("ticker", "name", "scores", "situation", "market_cap", "market_cap_date", "market_source", "public_float",
                                       "public_float_date", "theme", "judged_by", "user_rank", "chains") + (("withheld",) if r.get("withheld") else ())},
                 cik="cik:" + r["cik"], parts={k: {kk: v[kk] for kk in ("points", "max", "why", "group")} for k, v in r["parts"].items()},
                 f={k: r["fundamentals"].get(k) for k in keepf},
                 contracts=(lambda k: k and dict(totals=k["totals"], contracts=[{x: c[x] for x in ("id", "counterparty", "kind", "status", "total_value_usd", "value_qualifier", "term_years", "term_years_range", "annual_usd", "annual_qualifier", "annual_basis", "incremental_annual_usd", "conditions")} for c in k["contracts"]],
                                                 aggregates=[{x: c[x] for x in ("id", "kind", "total_value_usd", "as_of") } for c in k["aggregates"]],
                                                 excluded=[{x: c.get(x) for x in ("id", "counterparty", "total_value_usd", "excluded_reason")} for c in k["excluded"]],
                                                 investments=k["customer_investments"]))(K.get(r["ticker"])))
            for r in rows]

def site_obj(rows, K, gen, not_scored=()):
    """The full site scores.json object. A row with licensed values keeps them tagged licensed, with the public alternate
    (<key>_public: that field of site_rows of the row's public_view) of every top-level field that differs, so
    licensing.public_copy of this object is the tracked site file and the private twin is the full one."""
    out = []
    for r, row in zip(rows, site_rows(rows, K)):
        if isinstance(r.get("licensed"), list):
            pub = site_rows([licensing.public_view(r)], K)[0]
            keys = [k for k in row if row[k] != pub.get(k)]
            for k in keys: row[k + "_public"] = pub.get(k)
            row["licensed"] = keys
        out.append(row)
    return dict(scores=SCORES, generated=gen, companies=out, not_scored=list(not_scored))

def write(sector, rows, K, private=False, not_scored=()):
    """Tracked files get licensing.public_copy of the full objects (licensing.public_view: licensed values dropped, "price
    data private" kept; then scrub), so each equals public_copy of its private twin. private: the full files too, under
    private/ (research/scores/<sector>.json and .md, sectors/<sector>/site/ with the page files). not_scored: companies left
    out with an eligibility reason (SEC facts only), in every file as not_scored."""
    out = os.path.join(config.ROOT, "research", "scores")
    full = dict(sector=sector, scores=SCORES, companies=rows, not_scored=list(not_scored))
    jp = f"{out}/{sector}.json"
    # the public copies are for these tracked paths, so the text freeze (licensing.public_copy path=, write_text for the
    # report) is their last step
    pubj = licensing.public_copy(full, path=jp)
    ns = pubj["not_scored"]
    licensing.write_text(jp, json.dumps(pubj, indent=1))
    # the report is rendered from the licensing public copy without the text freeze (licensed values dropped and market
    # strings withheld whole, numbers kept), not from the frozen JSON copy, whose numbers the freeze may null; write_text then
    # freezes the report text itself
    licensing.write_text(f"{out}/{sector}.md", md_text(sector, licensing.public_copy(full)["companies"], list(not_scored)))
    gen = datetime.date.today().isoformat()
    sp = os.path.join(config.sector_dir(sector), "site", "scores.json")
    so = site_obj(rows, K, gen, not_scored)
    licensing.write_text(sp, json.dumps(licensing.public_copy(so, path=sp), separators=(",", ":")))
    if private:
        nf = list(not_scored)
        licensing.write_text(licensing.private_twin(jp), json.dumps(full, indent=1))
        licensing.write_text(licensing.private_twin(f"{out}/{sector}.md"), md_text(sector, rows, nf))
        dst = licensing.copy_site(sector, {"scores.json": so})
        print(f"private copies -> {os.path.relpath(dst, config.ROOT)}, private/research/scores/", file=sys.stderr)
    print(f"{len(rows)} companies scored, {len(ns)} not scored (no current listing) -> research/scores/{sector}.md, site/scores.json", file=sys.stderr)

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--sector", required=True)
    ap.add_argument("--tickers")
    ap.add_argument("--private", action="store_true", help="also write the full files (licensed values included) under private/")
    a = ap.parse_args()
    main(a.sector, a.tickers.split(",") if a.tickers else None, a.private)
