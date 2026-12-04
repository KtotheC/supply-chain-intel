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
  - Divested, cancelled, expired and prospective (MOU, LOI, non-binding) contracts
    are kept for the record and excluded from committed totals.
  - Customer investments (notes, loans, equity, warrants, deposits, prepayments)
    are not revenue. A note is debt and potential dilution; a deposit or prepayment
    is a liability that ships out as product.
  - What matters is future incremental cash flow: revenue not yet in the reported
    trailing twelve months, times its margin, less the capital needed to deliver
    it. Each of those that is not disclosed stays unknown.

Usage: python -m engine.valuation.contracts datacenter
"""
import json, os, re, sys, datetime
from engine import config

ACTIVE = {"active", "ramping", "signed_not_billing", "amended"}
EXCLUDED = {"divested", "cancelled", "expired", "completed", "prospective"}

def load_reviewed():
    p = os.path.join(config.ROOT, "research", "contracts", "contracts.json")
    return json.load(open(p)) if os.path.exists(p) else dict(contracts=[], customer_investments=[])

def norm(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())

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

def incremental(c, ttm_end):
    """Annual revenue not yet in the reported TTM, or None when it cannot be told."""
    a, q, _ = annualized(c)
    if a is None or c.get("status") in EXCLUDED or not c.get("attributable", True):
        return None, "n/a"
    start = c.get("revenue_start")
    if ttm_end and start and start[:7] > ttm_end[:7]:
        return a, "starts after the latest reported period"
    if c.get("revenue_recognized_usd") == 0:
        return a, "no revenue recognized yet"
    return None, "partly in reported revenue; recognized amount not disclosed"

def attach_mentions(reviewed, auto, cik_of):
    """Attach automatic mentions to the reviewed contract they repeat. A mention matches
    when the company is the same and the value is within 10% (or the counterparty name
    matches). Unmatched mentions stay unreviewed and are never summed."""
    by_cik = {}
    for c in reviewed:
        by_cik.setdefault(c["cik"], []).append(c)
    unmatched = []
    for key, rows in auto.items():
        cik = key.split(":")[-1]
        for m in rows:
            hit = None
            for c in by_cik.get(cik, []):
                v = c.get("total_value_usd")
                same_val = v and m.get("value_usd") and abs(m["value_usd"] - v) <= 0.1 * v
                same_cp = c.get("counterparty_named") and norm(c["counterparty"])[:6] and norm(c["counterparty"])[:6] in norm(m.get("passage"))
                if same_val or same_cp:
                    hit = c; break
            if hit:
                hit.setdefault("mentions", []).append({k: m.get(k) for k in ("form", "date", "url", "value_usd", "passage")})
            else:
                unmatched.append(dict(m, cik=cik, ticker=cik_of.get(cik)))
    return unmatched

def dilution(t, market_cap=None, shares=None):
    """Share of the company a customer instrument could add, as a fraction of shares today.
    Convertible note: conversion amount / market cap (at today's price; the conversion price can be lower).
    Warrant or issued shares: shares / shares outstanding (all of the warrant, vested or not)."""
    if not t.get("dilutive"): return None
    n = (t.get("warrant_shares") or 0) + (t.get("issued_shares") or 0)
    if n and shares: return n / shares
    if t.get("conversion_amount_usd") and market_cap: return t["conversion_amount_usd"] / market_cap
    return None

def summarize(contracts, investments, fundamentals=None, market_cap=None, shares=None):
    """Per-company view. Nothing here adds aggregates to contracts."""
    f = fundamentals or {}
    ttm_end = f.get("revenue_ttm_end") or f.get("revenue_ytd_end") or f.get("revenue_q_end")
    out = dict(contracts=[], aggregates=[], excluded=[], prospective=[], customer_investments=[])
    committed, qual, inc, inc_unknown = 0.0, False, 0.0, 0
    for c in contracts:
        a, q, basis = annualized(c)
        i, why = incremental(c, ttm_end)
        row = dict(id=c["id"], counterparty=c.get("counterparty"), kind=c.get("kind"), status=c.get("status"),
                   total_value_usd=c.get("total_value_usd"), value_qualifier=c.get("value_qualifier"), term_years=c.get("term_years"),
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
        out["contracts"].append(row)
        if a is not None:
            committed += a; qual = qual or q in ("more_than", "estimated", "at_least")
        if i is not None: inc += i
        elif a is not None: inc_unknown += 1
    debt = liab = 0.0
    dil = []
    for ci in investments:
        t = ci.get("treatment", {})
        debt += t.get("debt_usd") or 0; liab += t.get("liability_usd") or 0
        d = dilution(t, market_cap, shares)
        dil.append(d)
        out["customer_investments"].append(dict(id=ci["id"], investor=ci["investor"], instrument=ci["instrument"], principal_usd=ci.get("principal_usd"),
                                                date=ci.get("date"), purpose=ci.get("stated_purpose"), debt_usd=t.get("debt_usd"), liability_usd=t.get("liability_usd"),
                                                warrant_shares=t.get("warrant_shares"), strike_usd=t.get("strike_usd"), vesting=t.get("vesting"),
                                                purchase_cap_usd=t.get("purchase_cap_usd"), investor_is_customer=ci.get("investor_is_customer"),
                                                linked_contract=ci.get("linked_contract"),
                                                dilution_at_current_price=d, repeat=bool(ci.get("prior")), evidence=ci.get("evidence", [])[:1]))
    gp = None
    margins = [c.get("est_gross_margin") for c in contracts if c.get("est_gross_margin") is not None]
    out["totals"] = dict(
        committed_annual_usd=committed or None, committed_qualifier="at least" if qual else None,
        incremental_annual_usd=inc or None, incremental_unknown=inc_unknown,
        incremental_gross_profit_usd=gp, gross_margin_known=bool(margins),
        revenue_ttm_usd=f.get("revenue_ttm") or f.get("revenue_ytd"), ttm_end=ttm_end,
        incremental_vs_ttm=(inc / f["revenue_ttm"]) if inc and f.get("revenue_ttm") else None,
        customer_investment_debt_usd=debt or None, customer_deposit_liability_usd=liab or None,
        customer_investment_dilution=sum(d for d in dil if d is not None) if any(d is not None for d in dil) else None,
        aggregates_note="backlog, RPO and ACV are listed under aggregates and are not added to the contracts")
    return out

def build(sector):
    rv = load_reviewed()
    disc = json.load(open(os.path.join(config.data_dir(sector), "discovered.json")))["companies"]
    prof = {c["cik"]: c for c in disc}
    cik_of = {c["cik"]: (c.get("tickers") or [None])[0] for c in disc}
    auto_p = os.path.join(config.data_dir(sector), "commitments.json")
    auto = json.load(open(auto_p)) if os.path.exists(auto_p) else {}
    contracts = [dict(c) for c in rv["contracts"]]
    unmatched = attach_mentions(contracts, auto, cik_of)
    quotes = {}
    qp = os.path.join(config.ROOT, "research", "market_data", "quotes.csv")
    if os.path.exists(qp):
        import csv
        for r in csv.DictReader(open(qp)):
            quotes[r["ticker"]] = float(r["market_cap"]) if r.get("market_cap") else None
    companies = {}
    tickers = sorted({c["ticker"] for c in contracts} | {i["ticker"] for i in rv["customer_investments"]})
    for t in tickers:
        cs = [c for c in contracts if c["ticker"] == t]
        fu = (prof.get((cs or [{}])[0].get("cik") or "", {}) or {}).get("fundamentals") or {}
        if fu.get("rpo") and not any(c["id"] == f"{t}-RPO" for c in cs):
            cs.append(dict(id=f"{t}-RPO", ticker=t, cik=cs[0]["cik"], counterparty="all customers", kind="rpo", aggregate=True,
                           as_of=fu.get("rpo_date"), total_value_usd=fu["rpo"], status="active", attributable=True,
                           value_basis="remaining performance obligations (XBRL)"))
        iv = [i for i in rv["customer_investments"] if i["ticker"] == t]
        cik = (cs or iv)[0]["cik"]
        p = prof.get(cik, {})
        companies[t] = dict(ticker=t, cik=cik, name=p.get("name"),
                            **summarize(cs, iv, p.get("fundamentals"), quotes.get(t), (p.get("fundamentals") or {}).get("shares")))
    out = dict(generated=datetime.date.today().isoformat(), rules=rv.get("rules"), companies=companies,
               unreviewed_mentions=sorted(unmatched, key=lambda m: -(m.get("value_usd") or 0)))
    json.dump(out, open(os.path.join(config.data_dir(sector), "contracts.json"), "w"), indent=1)
    write_md(sector, out)
    return out

def money(v):
    if v is None: return "unknown"
    return f"${v/1e9:.2f}B" if abs(v) >= 1e9 else f"${v/1e6:.1f}M"

def write_md(sector, out):
    L = ["# Normalized contracts", "", f"Generated {out['generated']} by `engine/valuation/contracts.py` from `research/contracts/contracts.json` "
         "and the automatic 8-K/10-K mentions. Research output, not investment advice.", ""]
    L += [f"- {r}" for r in out.get("rules") or []] + [""]
    for t, c in out["companies"].items():
        tt = c["totals"]
        L += [f"## {t} {c.get('name') or ''}", ""]
        L.append(f"Committed annual value of active individual contracts: **{(tt['committed_qualifier'] + ' ') if tt['committed_qualifier'] else ''}{money(tt['committed_annual_usd'])}**; "
                 f"incremental to reported TTM revenue ({money(tt['revenue_ttm_usd'])} to {tt['ttm_end']}): **{money(tt['incremental_annual_usd'])}**"
                 + (f" ({tt['incremental_unknown']} contract(s) where it cannot be told)" if tt["incremental_unknown"] else "") + ". "
                 "Gross margin on that revenue: " + ("partly known." if tt["gross_margin_known"] else "not disclosed, so incremental profit is unknown."))
        L.append("")
        if c["contracts"]:
            L += ["| Contract | Counterparty | Status | Total | Term | Per year | Incremental per year | Guaranteed minimum | Capex | Conditions |", "|---|---|---|---|---|---|---|---|---|---|"]
            for r in c["contracts"]:
                L.append(f"| {r['id']} | {r['counterparty']} | {r['status']} | {('>' if r['value_qualifier']=='more_than' else '')}{money(r['total_value_usd'])} | {r['term_years'] or '?'} y | "
                         f"{money(r['annual_usd'])} | {money(r['incremental_annual_usd'])} | {money(r['guaranteed_minimum_usd'])} | {money(r['capex_usd'])} | {(r['conditions'] or '')[:110]} |")
            L.append("")
        for k, lab in (("aggregates", "Aggregates (not added)"), ("excluded", "Excluded"), ("prospective", "Prospective or non-binding")):
            for r in c[k]:
                L.append(f"- {lab}: {r['id']} {r['counterparty']}: {money(r['total_value_usd'])} ({r.get('excluded_reason') or r['status']}"
                         + (f", as of {r['as_of']}" if r.get("as_of") else "") + ")"
                         + ("; includes " + ", ".join(x["id"] for x in c["contracts"] if x.get("included_in") == r["id"])
                            if k == "aggregates" and any(x.get("included_in") == r["id"] for x in c["contracts"]) else ""))
        for r in c["customer_investments"]:
            if r.get("warrant_shares"):
                L.append(f"- Customer warrant: {r['investor']} {r['instrument']}, {r['warrant_shares']:,} shares at ${r['strike_usd']} on {r['date']}; vesting: {r['vesting']}"
                         + (f"; purchase cap {money(r['purchase_cap_usd'])} (the most the customer may buy, not a commitment)" if r.get("purchase_cap_usd") else "")
                         + (f"; up to {r['dilution_at_current_price']*100:.1f}% more shares" if r["dilution_at_current_price"] else "") + ". Not revenue.")
                continue
            L.append(f"- Customer investment: {r['investor']} {r['instrument']} {money(r['principal_usd'])} on {r['date']}"
                     + (f" (repeat investor)" if r["repeat"] else "") + f"; purpose: {r['purpose']}. Not revenue; adds debt {money(r['debt_usd'])}, liability {money(r['liability_usd'])}"
                     + (f", potential dilution about {r['dilution_at_current_price']*100:.1f}% at today's price" if r["dilution_at_current_price"] else "") + ".")
        L.append("")
    L += ["## Unreviewed automatic mentions", "", "Contract values found in filings that match no reviewed record. Not summed anywhere.", "",
          "| Company | Kind | Value | Counterparty | Date | Passage |", "|---|---|---|---|---|---|"]
    for m in out["unreviewed_mentions"][:80]:
        L.append(f"| {m.get('ticker') or m['cik']} | {m['kind']} | {money(m.get('value_usd'))} | {m.get('counterparty')} | {m.get('date')} | {re.sub(r'\\s+', ' ', m.get('passage') or '')[:140]} |")
    p = os.path.join(config.ROOT, "research", "contracts", "contracts.md")
    open(p, "w").write("\n".join(L) + "\n")

if __name__ == "__main__":
    o = build(sys.argv[1] if len(sys.argv) > 1 else "datacenter")
    for t, c in o["companies"].items():
        print(t, {k: (round(v / 1e6, 1) if isinstance(v, float) and abs(v) > 1e4 else v) for k, v in c["totals"].items() if k != "aggregates_note"})
