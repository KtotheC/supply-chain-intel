"""Contract normalization: one record per unique contract, and what it adds.

Sources
  research/contracts/contracts.json   reviewed records (one per contract, with evidence)
  sectors/<s>/data/commitments.json   automatic 8-K/10-K mentions of contract values

Rules
  - A contract is counted once. Later mentions (press release, 10-Q, investor deck)
    attach to it as mentions; they are never added again.
  - Aggregates (backlog, remaining performance obligations, annual contract value)
    are reported on their own and never added to individual contracts or to each
    other. A contract known to sit inside an aggregate says so (included_in).
  - Divested, cancelled, terminated, expired and prospective (MOU, LOI, non-binding)
    contracts are kept for the record and excluded from committed totals. Only the
    statuses in ACTIVE count; a missing or unrecognized status is listed as excluded
    with the reason and the totals become a lower bound ("at least").
  - A contract whose value, term or incremental share is not disclosed is counted as
    unknown (committed_unknown, incremental_unknown), never as zero; the totals of the
    contracts that are known are then a lower bound ("at least").
  - Customer investments (notes, loans, equity, warrants, deposits, prepayments)
    are not revenue. A note is debt and potential dilution; a deposit or prepayment
    is a liability that ships out as product.
  - A dilution figure is kept out of tracked files only when it was computed from a licensed market cap (a
    convertible note at today's price); warrant or issued shares over the filed share count are filing figures
    and stay public.
  - What matters is future incremental cash flow: revenue not yet in the reported
    trailing twelve months, times its margin, less the capital needed to deliver
    it. Each of those that is not disclosed stays unknown. The latest reported
    period is unknown when its newest end date is more than about 15 months before
    the share count date or today: revenue may have started since.

Usage: python -m engine.valuation.contracts datacenter [--private]
"""
import json, os, re, sys, datetime
from engine import config
from engine.ingestion.market_data import licensing as LIC

ACTIVE = {"active", "ramping", "signed_not_billing", "amended"}
EXCLUDED = {"divested", "cancelled", "canceled", "terminated", "expired", "completed", "prospective"}
LOWER_BOUND = ("more_than", "estimated", "at_least")
LEGAL = {"inc", "incorporated", "corp", "corporation", "co", "company", "llc", "ltd", "limited", "plc",
         "lp", "llp", "sa", "ag", "nv", "bv", "gmbh", "the"}
AGG_WORDS = dict(backlog=("backlog",), rpo=("remaining performance obligation", "rpo"), acv=("annual contract value", "acv"))

def load_reviewed():
    p = os.path.join(config.ROOT, "research", "contracts", "contracts.json")
    return json.load(open(p)) if os.path.exists(p) else dict(contracts=[], customer_investments=[])

def words(s):
    """Lower-case words separated by single spaces."""
    return " ".join(re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).split())

def has_phrase(phrase, text):
    """Whole-word match of a normalized phrase (plural allowed) in text."""
    p = words(phrase)
    return bool(p) and re.search(r"\b" + re.escape(p) + r"s?\b", words(text)) is not None

def name_key(s):
    """Counterparty name without legal suffixes: 'Axe Compute, Inc.' -> 'axe compute'."""
    return " ".join(w for w in words(s).split() if w not in LEGAL)

def cell(s, n=None):
    """One Markdown table cell: whitespace collapsed, cut to n characters, pipes escaped."""
    s = re.sub(r"\s+", " ", "" if s is None else str(s)).strip()
    return (s[:n] if n else s).replace("|", "\\|")

def annualized(c):
    """(value, qualifier, basis) of one year of the contract, or (None, None, why)."""
    if c.get("aggregate"):
        return None, None, "aggregate"
    if c.get("monthly_revenue_usd"):
        return c["monthly_revenue_usd"] * 12, c.get("monthly_qualifier"), "monthly run-rate x 12"
    v, t = c.get("total_value_usd"), c.get("term_years")
    rng = c.get("term_years_range")
    if v and rng:
        return v / max(rng), "at_least", f"total / {max(rng):g} years (longest of the {'-'.join(str(x) for x in rng)} year terms; up to {v / min(rng) / 1e6:.0f}M a year)"
    if v and t:
        return v / t, c.get("value_qualifier"), f"total / {t:g} years"
    if v and c.get("term_note"):
        return None, None, f"total known, term not single ({c['term_note']})"
    return None, None, "value or term not disclosed"

PERIOD_STALE_DAYS = 456   # about 15 months: a revenue period ending longer ago than this is not the current one

def _day(d):
    try: return datetime.date.fromisoformat(str(d)[:10])
    except (TypeError, ValueError): return None

def latest_period_end(f, as_of=None):
    """(end, stale_end) of the latest reported revenue period (TTM, year to date or quarter).
    end is None when no period is on file, or when the newest one ends more than PERIOD_STALE_DAYS
    before the reference date (the later of the share count date and as_of, today by default):
    revenue may have started since, so it is unknown what is already in current revenue.
    stale_end then holds that too-old date, for the record only."""
    ds = [d for d in (_day(f.get(k)) for k in ("revenue_ttm_end", "revenue_ytd_end", "revenue_q_end")) if d]
    if not ds: return None, None
    end = max(ds)
    ref = max(d for d in (_day(f.get("shares_date")), _day(as_of) or datetime.date.today()) if d)
    if (ref - end).days > PERIOD_STALE_DAYS:
        return None, end.isoformat()
    return end.isoformat(), None

def incremental(c, period_end):
    """Annual revenue not yet in reported revenue (the latest period ends period_end; None when that
    is unknown or out of date), or None when it cannot be told. Only active, binding, attributable
    contracts count."""
    a, q, _ = annualized(c)
    if a is None or c.get("status") not in ACTIVE or c.get("binding") == "no" or not c.get("attributable", True):
        return None, "n/a"
    start = c.get("revenue_start")
    if period_end and start and start[:7] > period_end[:7]:
        return a, "starts after the latest reported period"
    if c.get("revenue_recognized_usd") == 0:
        return a, "no revenue recognized yet"
    if not period_end:
        return None, "latest reported revenue period unknown or out of date; cannot tell what is already in revenue"
    return None, "partly in reported revenue; recognized amount not disclosed"

def same_value(c, m):
    """The mention's value is within 10% of the contract's total. An aggregate (backlog,
    RPO, ACV) only matches a mention of the same kind or one that names that aggregate,
    so a new contract of a similar size is never filed under the backlog."""
    v, mv = c.get("total_value_usd"), m.get("value_usd")
    if not (v and mv) or abs(mv - v) > 0.1 * v:
        return False
    if c.get("aggregate"):
        k = c.get("kind") or ""
        return m.get("kind") == k or any(has_phrase(w, m.get("passage")) for w in AGG_WORDS.get(k, (k,)))
    return True

def same_counterparty(c, m):
    """The contract's full counterparty name (legal suffixes dropped) appears as whole words
    in the mention's counterparty or passage. Unnamed counterparties never match by name."""
    return bool(c.get("counterparty_named")) and has_phrase(name_key(c.get("counterparty")),
                                                            f"{m.get('counterparty') or ''} {m.get('passage') or ''}")

def attach_mentions(reviewed, auto, cik_of):
    """Attach automatic mentions to the reviewed contract they repeat, for the same company.
    A mention with a value attaches to the one contract whose value it matches (within 10%);
    when several match, the counterparty name must single one out. A mention without a value
    attaches only when exactly one contract's counterparty is named in it. A mention whose
    value matches no contract is left for review even if it names a known counterparty: it
    may be a new contract. Unmatched mentions stay unreviewed and are never summed."""
    by_cik = {}
    for c in reviewed:
        by_cik.setdefault(c["cik"], []).append(c)
    unmatched = []
    for key, rows in auto.items():
        cik = key.split(":")[-1]
        for m in rows:
            cands = by_cik.get(cik, [])
            if m.get("value_usd"):
                hits = [c for c in cands if same_value(c, m)]
                if len(hits) > 1:
                    hits = [c for c in hits if same_counterparty(c, m)] or hits
            else:
                hits = [c for c in cands if same_counterparty(c, m)]
            if len(hits) == 1:
                hits[0].setdefault("mentions", []).append({k: m.get(k) for k in ("form", "date", "url", "value_usd", "passage")})
            else:
                u = dict(m, cik=cik, ticker=cik_of.get(cik))
                if hits: u["possible_matches"] = [c["id"] for c in hits]
                unmatched.append(u)
    return unmatched

def in_share_count(date, shares_date):
    """True when shares issued on `date` are already in a share count dated `shares_date`,
    False when issued after it, None when either date is unknown."""
    if not date or not shares_date: return None
    return date[:10] <= shares_date[:10]

def dilution(t, market_cap=None, shares=None, date=None, shares_date=None):
    """Share of the company a customer instrument could still add, as a fraction of shares today.
    Convertible note: conversion amount / (market cap x conversion_price_max_vs_market), i.e. at today's
      price and the most the conversion price can be as a fraction of the market price (e.g. 0.9 for
      "the lower of 90% of fair market value and ..."; 1 when not stated, which understates a discounted
      conversion), capped at conversion_cap_vs_shares when the note states one (e.g. a Nasdaq 20% cap).
    Warrant: warrant shares / shares outstanding (all of the warrant, vested or not).
    Issued shares: issued on or before the share count date they are already outstanding, and in the
      share count and its YoY change, so they add nothing more; issued after it they add issued / shares;
      when either date is unknown the dilution is unknown (None)."""
    return dilution_basis(t, market_cap, shares, date, shares_date)[0]

def dilution_basis(t, market_cap=None, shares=None, date=None, shares_date=None):
    """(dilution(...), used_market_cap). used_market_cap is True only when the figure was computed from the market cap
    (a convertible note sized at today's price, including one held at its conversion cap because the price put it
    there); a warrant or issued shares over the filed share count is a filing figure (False)."""
    if not t.get("dilutive"): return None, False
    n = t.get("warrant_shares") or 0
    if t.get("issued_shares"):
        counted = in_share_count(date, shares_date)
        if counted is None: return None, False
        if not counted: n += t["issued_shares"]
        elif not n and not t.get("conversion_amount_usd"): return 0.0, False
    if n and shares: return n / shares, False
    if t.get("conversion_amount_usd") and market_cap:
        d = t["conversion_amount_usd"] / (market_cap * (t.get("conversion_price_max_vs_market") or 1))
        cap = t.get("conversion_cap_vs_shares")
        return (min(d, cap) if cap else d), True
    return None, False

def summarize(contracts, investments, fundamentals=None, market_cap=None, shares=None, as_of=None, market_cap_licensed=False):
    """Per-company view. Nothing here adds aggregates to contracts. as_of is the date the
    view is for (today by default); it decides whether the latest reported period is current.
    market_cap_licensed: the market cap is a licensed (quote-site or provider) figure, so a dilution computed from it
    is tagged licensed (licensing.public_view drops it), and so is the total it enters; a dilution that did not use
    the market cap (warrant or issued shares over the filed share count) stays public."""
    f = fundamentals or {}
    ttm = f.get("revenue_ttm")              # TTM only; year-to-date revenue is never used in its place
    ttm_end = f.get("revenue_ttm_end") if ttm is not None else None
    # end of the latest reported period: revenue starting after it is in no reported revenue.
    # Unknown (None) when no period is on file or the newest one is out of date.
    period_end, stale_end = latest_period_end(f, as_of)
    out = dict(contracts=[], aggregates=[], excluded=[], prospective=[], customer_investments=[])
    committed, qual, inc, inc_qual = 0.0, False, 0.0, False
    committed_unknown = inc_unknown = status_unknown = 0
    for c in contracts:
        a, q, basis = annualized(c)
        i, why = incremental(c, period_end)
        row = dict(id=c["id"], counterparty=c.get("counterparty"), kind=c.get("kind"), status=c.get("status"),
                   total_value_usd=c.get("total_value_usd"), value_qualifier=c.get("value_qualifier"), term_years=c.get("term_years"),
                   term_years_range=c.get("term_years_range"),
                   annual_usd=a, annual_qualifier=q, annual_basis=basis, incremental_annual_usd=i, incremental_note=why,
                   guaranteed_minimum_usd=c.get("guaranteed_minimum_usd"), capex_usd=c.get("incremental_capex_usd"),
                   gross_margin=c.get("est_gross_margin"), included_in=c.get("included_in"), conditions=c.get("deployment_conditions"),
                   credit=c.get("counterparty_credit"), as_of=c.get("as_of"), mentions=len(c.get("mentions", [])), evidence=c.get("evidence", [])[:2])
        if c.get("aggregate"):
            out["aggregates"].append(row); continue
        if c.get("status") == "prospective" or c.get("binding") == "no":
            out["prospective"].append(row); continue
        if c.get("status") in EXCLUDED or not c.get("attributable", True):
            row["excluded_reason"] = c.get("excluded_reason") or c.get("status")
            out["excluded"].append(row); continue
        if c.get("status") not in ACTIVE:
            # missing, misspelled or unfamiliar status: not counted, and the totals become a lower bound
            row["excluded_reason"] = (f"status {c['status']!r} not recognized" if c.get("status") else "status missing") + "; not counted until reviewed"
            out["excluded"].append(row); status_unknown += 1; continue
        out["contracts"].append(row)
        if a is None: committed_unknown += 1
        else: committed += a; qual = qual or q in LOWER_BOUND
        if i is None: inc_unknown += 1
        else: inc += i; inc_qual = inc_qual or q in LOWER_BOUND
    debt = liab = 0.0
    dil, dil_unknown, dil_licensed = [], 0, False
    for ci in investments:
        t = ci.get("treatment", {})
        debt += t.get("debt_usd") or 0; liab += t.get("liability_usd") or 0
        d, used_cap = dilution_basis(t, market_cap, shares, ci.get("date"), f.get("shares_date"))
        lic = bool(market_cap_licensed and used_cap and d is not None)
        dil.append(d); dil_licensed = dil_licensed or lic
        dil_unknown += bool(t.get("dilutive") and d is None)
        out["customer_investments"].append(dict(id=ci["id"], investor=ci["investor"], instrument=ci["instrument"], principal_usd=ci.get("principal_usd"),
                                                date=ci.get("date"), purpose=ci.get("stated_purpose"), debt_usd=t.get("debt_usd"), liability_usd=t.get("liability_usd"),
                                                issued_shares=t.get("issued_shares"),
                                                issued_shares_in_share_count=in_share_count(ci.get("date"), f.get("shares_date")) if t.get("issued_shares") else None,
                                                warrant_shares=t.get("warrant_shares"), strike_usd=t.get("strike_usd"), vesting=t.get("vesting"),
                                                purchase_cap_usd=t.get("purchase_cap_usd"), investor_is_customer=ci.get("investor_is_customer"),
                                                linked_contract=ci.get("linked_contract"),
                                                dilution_at_current_price=d, repeat=bool(ci.get("prior")), evidence=ci.get("evidence", [])[:1]))
        if lic: LIC.tag(out["customer_investments"][-1], ["dilution_at_current_price"])
    gp = None
    margins = [c.get("est_gross_margin") for c in contracts if c.get("est_gross_margin") is not None]
    out["totals"] = dict(
        # partial sums are lower bounds: "at least" whenever a counted contract is open-ended or not known
        committed_annual_usd=committed or None,
        committed_qualifier="at least" if committed and (qual or committed_unknown or status_unknown) else None,
        committed_unknown=committed_unknown, status_unknown=status_unknown,
        incremental_annual_usd=inc or None,
        incremental_qualifier="at least" if inc and (inc_qual or inc_unknown or status_unknown) else None,
        incremental_unknown=inc_unknown,
        incremental_gross_profit_usd=gp, gross_margin_known=bool(margins),
        revenue_ttm_usd=ttm, ttm_end=ttm_end,
        revenue_ytd_usd=f.get("revenue_ytd"), revenue_ytd_end=f.get("revenue_ytd_end"),
        latest_period_end=period_end, stale_period_end=stale_end,
        incremental_vs_ttm=(inc / ttm) if inc and ttm else None,
        customer_investment_debt_usd=debt or None, customer_deposit_liability_usd=liab or None,
        customer_investment_dilution=sum(d for d in dil if d is not None) if any(d is not None for d in dil) else None,
        customer_investment_dilution_unknown=dil_unknown,
        aggregates_note="backlog, RPO and ACV are listed under aggregates and are not added to the contracts")
    if dil_licensed and out["totals"]["customer_investment_dilution"] is not None:
        LIC.tag(out["totals"], ["customer_investment_dilution"])     # a sum that holds a licensed figure is licensed
    return out

def read_quotes():
    """{ticker: (market_cap, licensed)} from quotes.csv. private/research/market_data/quotes.csv is read first
    (quote-site figures: licensed, never written to a tracked file); research/market_data/quotes.csv, if there is
    one, fills the tickers the private file lacks. A row is licensed by its label as well as by where it lives (the
    provider's rule): one whose source says user-supplied or names a quote site is licensed even in the public file,
    so what is computed from it (a note's dilution at today's price) goes only to the private twin."""
    from engine.ingestion.market_data import quotes_paths, CSVProvider
    out = {}
    for qp in quotes_paths():
        if not os.path.exists(qp): continue
        got = CSVProvider(path=qp).quotes(_tickers(qp))      # one rule for both readers: upper-cased tickers, the latest-dated row wins
        for t, q in got.items():
            if t not in out and q.get("market_cap"): out[t] = (float(q["market_cap"]), bool(q.get("licensed")))
    return out

def _tickers(path):
    import csv
    with open(path, newline="") as fh:
        return [(r.get("ticker") or "").strip() for r in csv.DictReader(fh) if (r.get("ticker") or "").strip()]

def build(sector, private=False):
    rv = load_reviewed()
    disc = LIC.read_json(os.path.join(config.data_dir(sector), "discovered.json"))["companies"]
    prof = {c["cik"]: c for c in disc}
    from engine.ingestion.sec import identity as ID
    cik_of = {c["cik"]: ID.quote_ticker(c) for c in disc}   # the equity line only: a debt or preferred line names no company here
    auto_p = os.path.join(config.data_dir(sector), "commitments.json")
    auto = json.load(open(auto_p)) if os.path.exists(auto_p) else {}
    contracts = [dict(c) for c in rv["contracts"]]
    unmatched = attach_mentions(contracts, auto, cik_of)
    quotes = read_quotes()
    companies = {}
    tickers = sorted({c["ticker"] for c in contracts} | {i["ticker"] for i in rv["customer_investments"]})
    for t in tickers:
        cs = [c for c in contracts if c["ticker"] == t]
        iv = [i for i in rv["customer_investments"] if i["ticker"] == t]
        cik = (cs or iv)[0]["cik"]             # a ticker may appear only through a customer investment
        p = prof.get(cik) or {}
        fu = p.get("fundamentals") or {}
        if fu.get("rpo") and not any(c["id"] == f"{t}-RPO" for c in cs):
            cs.append(dict(id=f"{t}-RPO", ticker=t, cik=cik, counterparty="all customers", kind="rpo", aggregate=True,
                           as_of=fu.get("rpo_date"), total_value_usd=fu["rpo"], status="active", attributable=True,
                           value_basis="remaining performance obligations (XBRL)"))
        cap, cap_lic = quotes.get(t, (None, False))
        # a dilution computed from a quote-site market cap is not for tracked files (summarize tags it; licensing.public_view
        # drops it); one that did not use the cap (warrant shares / filed share count) stays public
        companies[t] = dict(ticker=t, cik=cik, name=p.get("name"), **summarize(cs, iv, fu, cap, fu.get("shares"), market_cap_licensed=cap_lic))
    out = dict(generated=datetime.date.today().isoformat(), rules=rv.get("rules"), companies=companies,
               unreviewed_mentions=sorted(unmatched, key=lambda m: -(m.get("value_usd") or 0)))
    LIC.write_json(os.path.join(config.data_dir(sector), "contracts.json"), out, private=private)
    write_md(sector, LIC.public_view(out))
    if private: write_md(sector, out, private=True)
    return out

def money(v):
    if v is None: return "unknown"
    return f"${v/1e9:.2f}B" if abs(v) >= 1e9 else f"${v/1e6:.1f}M"

def write_md(sector, out, private=False):
    L = ["# Normalized contracts", "", f"Generated {out['generated']} by `engine/valuation/contracts.py` from `research/contracts/contracts.json` "
         "and the automatic 8-K/10-K mentions. Research output, not investment advice.", ""]
    L += [f"- {r}" for r in out.get("rules") or []] + [""]
    for t, c in out["companies"].items():
        tt = c["totals"]
        L += [f"## {t} {c.get('name') or ''}", ""]
        rev = (f"TTM revenue {money(tt['revenue_ttm_usd'])} to {tt['ttm_end']}" if tt.get("revenue_ttm_usd") is not None
               else "TTM revenue unknown; latest reported period " + (f"ends {tt['latest_period_end']}" if tt.get("latest_period_end")
                     else f"unknown (the newest on file ends {tt['stale_period_end']}, too old to be current)" if tt.get("stale_period_end") else "unknown"))
        L.append(f"Committed annual value of active individual contracts: **{(tt['committed_qualifier'] + ' ') if tt['committed_qualifier'] else ''}{money(tt['committed_annual_usd'])}**"
                 + (f" ({tt['committed_unknown']} contract(s) with value or term not disclosed)" if tt.get("committed_unknown") else "")
                 + (f" ({tt['status_unknown']} contract(s) with an unrecognized status not counted)" if tt.get("status_unknown") else "") + "; "
                 f"incremental to reported revenue ({rev}): **{(tt['incremental_qualifier'] + ' ') if tt.get('incremental_qualifier') else ''}{money(tt['incremental_annual_usd'])}**"
                 + (f" ({tt['incremental_unknown']} contract(s) where it cannot be told)" if tt["incremental_unknown"] else "") + ". "
                 "Gross margin on that revenue: " + ("partly known." if tt["gross_margin_known"] else "not disclosed, so incremental profit is unknown."))
        L.append("")
        if c["contracts"]:
            L += ["| Contract | Counterparty | Status | Total | Term | Per year | Incremental per year | Guaranteed minimum | Capex | Conditions |", "|---|---|---|---|---|---|---|---|---|---|"]
            for r in c["contracts"]:
                L.append(f"| {cell(r['id'])} | {cell(r['counterparty'])} | {cell(r['status'])} | {('>' if r['value_qualifier']=='more_than' else '')}{money(r['total_value_usd'])} | {r['term_years'] or '?'} y | "
                         f"{money(r['annual_usd'])} | {money(r['incremental_annual_usd'])} | {money(r['guaranteed_minimum_usd'])} | {money(r['capex_usd'])} | {cell(r['conditions'], 110)} |")
            L.append("")
        for k, lab in (("aggregates", "Aggregates (not added)"), ("excluded", "Excluded"), ("prospective", "Prospective or non-binding")):
            for r in c[k]:
                L.append(f"- {lab}: {r['id']} {r['counterparty']}: {money(r['total_value_usd'])} ({r.get('excluded_reason') or r['status']}"
                         + (f", as of {r['as_of']}" if r.get("as_of") else "") + ")"
                         + ("; includes " + ", ".join(x["id"] for x in c["contracts"] if x.get("included_in") == r["id"])
                            if k == "aggregates" and any(x.get("included_in") == r["id"] for x in c["contracts"]) else ""))
        for r in c["customer_investments"]:
            if r.get("warrant_shares"):
                L.append(f"- Customer warrant: {r['investor']} {r['instrument']}, {r['warrant_shares']:,} shares at ${r['strike_usd']} on {r['date']}; vesting: {str(r['vesting']).rstrip('. ')}"
                         + (f"; purchase cap {money(r['purchase_cap_usd'])} (the most the customer may buy, not a commitment)" if r.get("purchase_cap_usd") else "")
                         + (f"; up to {r['dilution_at_current_price']*100:.1f}% more shares" if r.get("dilution_at_current_price") else "") + ". Not revenue.")
                continue
            L.append(f"- Customer investment: {r['investor']} {r['instrument']} {money(r['principal_usd'])} on {r['date']}"
                     + (f" (repeat investor)" if r["repeat"] else "") + f"; purpose: {r['purpose']}. Not revenue; adds debt {money(r['debt_usd'])}, liability {money(r['liability_usd'])}"
                     + (f", potential dilution about {r['dilution_at_current_price']*100:.1f}% at today's price" if r.get("dilution_at_current_price") else "")
                     + (f"; the {r['issued_shares']:,.0f} shares issued are already in the reported share count" if r.get("issued_shares_in_share_count") else "") + ".")
        L.append("")
    L += ["## Unreviewed automatic mentions", "", "Contract values found in filings that match no reviewed record. Not summed anywhere.", "",
          "| Company | Kind | Value | Counterparty | Date | Passage |", "|---|---|---|---|---|---|"]
    dp = os.path.join(config.ROOT, "sectors", sector, "data", "discovered.json")     # read only: no sector folder is made here
    try: names = {c["cik"]: c.get("name") for c in (LIC.read_json(dp) or {}).get("companies") or []}
    except (OSError, TypeError, KeyError, ValueError, AttributeError): names = {}
    for m in out["unreviewed_mentions"][:80]:
        who = m.get("ticker") or names.get(m["cik"]) or f"CIK {str(m['cik']).lstrip('0')}"     # never a zero-padded CIK alone
        L.append(f"| {cell(who)} | {cell(m['kind'])} | {money(m.get('value_usd'))} | {cell(m.get('counterparty'))} | {cell(m.get('date'))} | {cell(m.get('passage'), 140)} |")
    p = os.path.join(config.ROOT, "research", "contracts", "contracts.md")
    text = "\n".join(L) + "\n"
    if private: LIC.write_text(LIC.private_twin(p), text)
    else: LIC.write_text(p, LIC.redact_text(text))   # the tracked copy is redacted as before

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--private"]
    o = build(args[0] if args else "datacenter", private="--private" in sys.argv)
    for t, c in o["companies"].items():
        print(t, {k: (round(v / 1e6, 1) if isinstance(v, float) and abs(v) > 1e4 else v) for k, v in c["totals"].items() if k != "aggregates_note"})
