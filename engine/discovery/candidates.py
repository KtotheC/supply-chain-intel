"""Candidate evaluation records: one record per company the discovery shortlist sent for a full evaluation.

A record holds the market data (public free sources only), the share of revenue the chain product is,
dated commitments, the incremental 2030 revenue and profit, capacity expansion, financing and dilution risk,
bear / base / bull inputs, an exit P/E range, evidence by class, risks, falsifiers and the reviewer's verdict.
Every number carries an evidence class (verified, calculated, management_projection, hypothesis, unknown);
a missing value stays None. Outputs (net income and EPS 2030, equity value at the exit multiples, what 2x to 10x
needs) are computed by engine.valuation.scenarios from the inputs, never typed in.

Usage:
  python -m engine.discovery.candidates import research/discovery/raw/wave2.json
  python -m engine.discovery.candidates report
  python -m engine.discovery.candidates site [--sector datacenter]
"""
import argparse, datetime, json, math, os
from engine import config
from engine.discovery.recursive import norm, norm_class, CLASSES
from engine.valuation import scenarios as SC

TODAY = datetime.date.today().isoformat()
DILUTION = ("low", "medium", "high", "unknown")
CASES = ("bear", "base", "bull")
EVIDENCE = ("verified", "calculated", "management_projections", "hypotheses")

def store_path(): return os.path.join(config.ROOT, "research", "discovery", "candidates.json")
def report_path(): return os.path.join(config.ROOT, "research", "discovery", "candidates.md")

# ---------------------------------------------------------------- validate
def _empty(v): return v is None or v == "" or v == [] or v == {}
def _isnum(x): return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)

def _fix_num(d, key, W, where, lo=None):
    """A number or None; anything else (a string like '1.2B', NaN, a bool) becomes None with a warning."""
    v = d.get(key)
    if v is None: return
    if not _isnum(v) or (lo is not None and v < lo):
        W.append(f"{where}.{key}: {v!r} is not a usable number; set to unknown"); d[key] = None

def _claim(d, keys, W, where):
    """A claim with content needs an evidence class: a missing or unknown one becomes hypothesis, with a warning.
    An empty claim keeps a valid class and gets none otherwise (so it never overwrites a class on merge)."""
    if not isinstance(d, dict): return
    if any(not _empty(d.get(k)) for k in keys): d["class"] = norm_class(d.get("class"), W, where)
    elif d.get("class") not in CLASSES: d.pop("class", None)

def validate(rec):
    """Return (clean record, warnings, errors). A record without a name is an error and is not stored."""
    W, E = [], []
    if not isinstance(rec, dict): return {}, W, ["record is not an object"]
    r = json.loads(json.dumps(rec))
    r["name"] = (r.get("name") or "").strip()
    if not r["name"]: E.append("record has no name")
    nm = r["name"] or "?"
    for k in ("exchange", "ticker"):
        if isinstance(r.get(k), str): r[k] = r[k].strip() or None
    r.setdefault("id", (f"{r['exchange']}:{r['ticker']}" if r.get("exchange") and r.get("ticker") else norm(r["name"])).lower())
    r["node_ids"] = [x for x in (r.get("node_ids") or []) if x]
    mk = r.setdefault("market", {})
    for k in ("market_cap_usd", "enterprise_value_usd"):
        d = mk.setdefault(k, {}) if isinstance(mk.get(k), dict) or mk.get(k) is None else None
        if d is None: W.append(f"{nm}: market.{k} is not an object; set to unknown"); d = mk[k] = {}
        _fix_num(d, "value", W, f"{nm}.market.{k}", lo=0); _claim(d, ("value",), W, f"{nm}.market.{k}")
        if d.get("value") is not None and k == "market_cap_usd" and (not d.get("date") or not d.get("source")):
            W.append(f"{nm}: market cap has no {'date' if not d.get('date') else 'source'}")
    for k in ("cash_usd", "debt_usd"):
        v = mk.get(k)
        if isinstance(v, dict): _fix_num(v, "value", W, f"{nm}.market.{k}")
        elif v is not None and not _isnum(v): W.append(f"{nm}: market.{k} {v!r} is not a number; set to unknown"); mk[k] = None
    so = mk.get("shares_outstanding")
    if isinstance(so, dict): _fix_num(so, "value", W, f"{nm}.market.shares_outstanding", lo=0)
    rr = r.get("relevant_revenue")
    if isinstance(rr, dict):
        _fix_num(rr, "share_pct", W, f"{nm}.relevant_revenue"); _fix_num(rr, "amount_usd", W, f"{nm}.relevant_revenue", lo=0)
        if _isnum(rr.get("share_pct")) and not 0 <= rr["share_pct"] <= 100: W.append(f"{nm}: relevant_revenue.share_pct {rr['share_pct']} is outside 0-100; set to unknown"); rr["share_pct"] = None
        _claim(rr, ("share_pct", "amount_usd"), W, f"{nm}.relevant_revenue")
    for i, cm in enumerate(r.get("commitments") or []):
        if not isinstance(cm, dict): continue
        _fix_num(cm, "value_usd", W, f"{nm}.commitments[{i}]", lo=0); _fix_num(cm, "term_years", W, f"{nm}.commitments[{i}]", lo=0)
        if cm.get("binding") not in (None, True, False): W.append(f"{nm}.commitments[{i}]: binding {cm['binding']!r} is not true or false; set to unknown"); cm["binding"] = None
        _claim(cm, ("counterparty", "value_usd", "kind"), W, f"{nm}.commitments[{i}]")
    for k, keys in (("incremental", ("revenue_usd_2030", "operating_profit_usd_2030")), ("capacity_expansion", ("capex_usd", "capacity_added")), ("financing", ("needs", "instruments"))):
        d = r.get(k)
        if isinstance(d, dict):
            for f in ("revenue_usd_2030", "operating_profit_usd_2030", "capex_usd"):
                if f in d: _fix_num(d, f, W, f"{nm}.{k}")
            _claim(d, keys, W, f"{nm}.{k}")
    fin = r.get("financing")
    if isinstance(fin, dict):
        if fin.get("dilution_risk") not in DILUTION:
            if fin.get("dilution_risk") is not None: W.append(f"{nm}: dilution_risk {fin['dilution_risk']!r} is not one of {', '.join(DILUTION)}; set to unknown")
            fin["dilution_risk"] = "unknown"
    sc = r.get("scenarios")
    if isinstance(sc, dict):
        for case in CASES:
            d = sc.get(case)
            if not isinstance(d, dict): continue
            for f in ("revenue_2030_usd", "net_income_2030_usd", "shares_2030"): _fix_num(d, f, W, f"{nm}.scenarios.{case}", lo=0 if f != "net_income_2030_usd" else None)
            _fix_num(d, "net_margin_2030", W, f"{nm}.scenarios.{case}")
            if _isnum(d.get("net_margin_2030")) and abs(d["net_margin_2030"]) > 1:
                W.append(f"{nm}.scenarios.{case}: net_margin_2030 {d['net_margin_2030']} is not a fraction (0.12 for 12%); set to unknown"); d["net_margin_2030"] = None
            _claim(d, ("revenue_2030_usd", "net_margin_2030", "net_income_2030_usd", "shares_2030"), W, f"{nm}.scenarios.{case}")
        for case in sc:
            if case not in CASES: W.append(f"{nm}: scenario {case!r} is kept but not computed (use bear, base, bull)")
    pe = r.get("exit_pe")
    if isinstance(pe, dict):
        for f in ("low", "mid", "high"):
            _fix_num(pe, f, W, f"{nm}.exit_pe", lo=0)
            if pe.get(f) == 0: pe[f] = None
    ev = r.setdefault("evidence", {})
    for k in EVIDENCE: ev.setdefault(k, [])
    r.setdefault("review", {})
    for k in ("risks", "falsifiers", "open_questions"): r.setdefault(k, [])
    return r, W, E

# ---------------------------------------------------------------- merge
def match_keys(r):
    ks = {"n:" + norm(r.get("name"))} if norm(r.get("name")) else set()
    if r.get("exchange") and r.get("ticker"): ks.add(f"t:{r['exchange'].upper()}:{r['ticker'].upper()}")
    return ks

def _ikey(lst, x):
    if lst == "commitments" and isinstance(x, dict): return json.dumps([norm(x.get("counterparty")), x.get("kind"), x.get("date")])
    return json.dumps(x, sort_keys=True)

def _merge(old, new, hist, path):
    """Newer evidence wins field by field. An empty new value never erases. A changed value is kept in hist.
    Lists are unioned. A dated block (market cap, shares, fx) that is older than the one held is not applied."""
    for k, v in new.items():
        p = f"{path}.{k}" if path else k
        if k == "history" or _empty(v): continue
        o = old.get(k)
        if k == "class" and v == "unknown" and not _empty(o): continue     # "unknown" never downgrades a class already held
        if _empty(o): old[k] = v
        elif isinstance(o, dict) and isinstance(v, dict):
            od, nd = o.get("date"), v.get("date")
            if isinstance(od, str) and isinstance(nd, str) and nd < od:
                hist.append(dict(field=p, kept_date=od, not_applied=v, on=TODAY, why="older date")); continue
            _merge(o, v, hist, p)
        elif isinstance(o, list) and isinstance(v, list):
            idx = {_ikey(k, x): i for i, x in enumerate(o)}
            for x in v:
                key = _ikey(k, x)
                if key not in idx: idx[key] = len(o); o.append(x)
                elif isinstance(x, dict) and isinstance(o[idx[key]], dict): _merge(o[idx[key]], x, hist, f"{p}[{key[:40]}]")
        elif o != v:
            hist.append(dict(field=p, old=o, on=TODAY)); old[k] = v

def merge(store, rec):
    """Merge one validated record into the list of stored records. Returns ('added' | 'merged', stored record)."""
    ks = match_keys(rec)
    for old in store:
        if ks & match_keys(old):
            if norm(rec.get("name")) == norm(old.get("name")): rec = {k: v for k, v in rec.items() if k != "name"}     # same company, spelled differently
            hist = old.setdefault("history", [])
            _merge(old, rec, hist, "")
            old["updated"] = TODAY
            return "merged", old
    rec = dict(rec, first_seen=TODAY, updated=TODAY)
    store.append(rec)
    return "added", rec

def load():
    p = store_path()
    return json.load(open(p))["candidates"] if os.path.exists(p) else []

def save(store):
    for r in store: r["computed"] = compute(r)
    os.makedirs(os.path.dirname(store_path()), exist_ok=True)
    with open(store_path(), "w") as f:
        json.dump(dict(updated=TODAY, candidates=store), f, indent=1, ensure_ascii=False)

def records_in(path):
    d = json.load(open(path))
    if isinstance(d, dict): d = d["candidates"] if isinstance(d.get("candidates"), list) else [d]
    return d

def import_file(path):
    """Validate and merge a file of records (a list, {"candidates": [...]}, or one record). Nothing is dropped
    without being reported: records that fail validation are listed with their errors."""
    store = load()
    out = dict(added=[], merged=[], rejected=[], warnings={})
    for rec in records_in(path):
        r, W, E = validate(rec)
        if E: out["rejected"].append(dict(name=(rec or {}).get("name") if isinstance(rec, dict) else None, errors=E)); continue
        how, stored = merge(store, r)
        stored["warnings"] = W
        out[how].append(r["name"])
        if W: out["warnings"][r["name"]] = W
    save(store)
    return out

# ---------------------------------------------------------------- compute
def _val(x): return x.get("value") if isinstance(x, dict) else x

def pe_grid(r):
    p = r.get("exit_pe") or {}
    g = sorted({p[k] for k in ("low", "mid", "high") if _isnum(p.get(k))})
    return (g, "exit_pe low/mid/high given") if g else (list(SC.PE), "no exit_pe given: default grid " + ", ".join(map(str, SC.PE)))

def strength(r):
    """Evidence strength from what the record holds: verified evidence 2 points each (max 6), calculated 1 each (max 2),
    a management projection 1, a dated and sourced market cap 1, a binding verified commitment 1. strong >= 8,
    moderate >= 4, else weak; a reviewer who failed the record caps it at weak."""
    ev = r.get("evidence") or {}
    v, c, m = len(ev.get("verified") or []), len(ev.get("calculated") or []), len(ev.get("management_projections") or [])
    mc = ((r.get("market") or {}).get("market_cap_usd") or {})
    cap = 1 if mc.get("value") is not None and mc.get("date") and mc.get("source") else 0
    bind = 1 if any(isinstance(x, dict) and x.get("binding") is True and x.get("class") == "verified" for x in r.get("commitments") or []) else 0
    pts = min(v, 3) * 2 + min(c, 2) + min(m, 1) + cap + bind
    label = "strong" if pts >= 8 else "moderate" if pts >= 4 else "weak"
    verdict = str((r.get("review") or {}).get("verdict") or "").lower()
    if verdict in ("fail", "failed", "reject", "rejected", "refuted") and label != "weak": label = "weak"
    return dict(label=label, score=pts, basis=f"verified {min(v, 3)}x2 + calculated {min(c, 2)} + projection {min(m, 1)} + market cap {cap} + binding commitment {bind} = {pts}"
                + (f"; capped at weak by review verdict {verdict}" if label == "weak" and pts >= 4 else ""))

def compute(r):
    """Scenario outputs and reverse valuation from the record's inputs (engine.valuation.scenarios)."""
    mk = r.get("market") or {}
    cap, sh = _val(mk.get("market_cap_usd")), _val(mk.get("shares_outstanding"))
    cash, debt = _val(mk.get("cash_usd")), _val(mk.get("debt_usd"))
    net_debt = debt - cash if _isnum(cash) and _isnum(debt) else None
    sc = {k: v for k, v in (r.get("scenarios") or {}).items() if k in CASES and isinstance(v, dict)}
    cases = {k: {f: v.get(f) for f in ("revenue_2030_usd", "net_margin_2030", "net_income_2030_usd", "shares_2030")} for k, v in sc.items()}
    pes, pe_basis = pe_grid(r)
    base = sc.get("base") or {}
    ni_base = SC.scenario(cases["base"], pes)["net_income_2030_usd"] if "base" in cases else None
    mg = base.get("net_margin_2030") if _isnum(base.get("net_margin_2030")) else (ni_base / base["revenue_2030_usd"] if ni_base is not None and _isnum(base.get("revenue_2030_usd")) and base["revenue_2030_usd"] > 0 else None)
    out = dict(pe=pes, pe_basis=pe_basis, scenarios={k: SC.scenario(c, pes) for k, c in cases.items()}, reverse=None,
               base_net_income_2030_usd=ni_base, pe_needed_3x=None, revenue_needed_3x_usd=None, rev3_basis=None, strength=strength(r))
    if _isnum(cap) and cap > 0:
        rv = SC.reverse(cap, sh if _isnum(sh) else None, base.get("shares_2030"), net_debt, pe=pes, net_margin=mg, scenarios=cases or None)
        out["reverse"] = rv
        b = (rv.get("scenarios") or {}).get("base")
        if b: out["pe_needed_3x"] = b["pe_needed"].get(3)
        mid = (r.get("exit_pe") or {}).get("mid")
        row = next((x for x in rv["needs"] if x["outcome"] == 3), None)
        if row and _isnum(mid):
            hit = next((p for p in row["by_pe"] if p["pe"] == mid), None)
            if hit and hit["revenue_needed_usd"] is not None:
                out["revenue_needed_3x_usd"] = hit["revenue_needed_usd"]
                parts = row["basis"].split("; ")
                out["rev3_basis"] = f"3x at {mid:g}x P/E: " + parts[0] + "; " + next((x for x in parts if x.startswith(f"at {mid:g}x")), "")
            else: out["rev3_basis"] = "no net margin: revenue needed for 3x unknown"
        elif row: out["rev3_basis"] = "no exit_pe.mid given: revenue needed for 3x unknown"
    else:
        out["rev3_basis"] = "no market cap: nothing to work back from"
    return out

def ranked(store):
    """Evidence strength first, then the lowest P/E at which the base case reaches 3x (unknown last), then name."""
    order = {"strong": 0, "moderate": 1, "weak": 2}
    rows = [(r, compute(r)) for r in store]
    rows.sort(key=lambda x: (order[x[1]["strength"]["label"]], x[1]["pe_needed_3x"] is None, x[1]["pe_needed_3x"] or 0, norm(x[0].get("name"))))
    return rows

# ---------------------------------------------------------------- report and site
def listing(r): return f"{r['exchange']}:{r['ticker']}" if r.get("exchange") and r.get("ticker") else (r.get("ticker") or "unlisted or unknown")

def _cap(r):
    d = (r.get("market") or {}).get("market_cap_usd") or {}
    return d.get("value"), d.get("date"), d.get("class")

def _pe(x): return "unknown" if x is None else f"{x:.1f}x"

def report():
    rows = ranked(load())
    L = ["# Candidate evaluations", "",
         f"Generated {TODAY} from `research/discovery/candidates.json`. Research output, not investment advice. Ranked by evidence strength, then by the lowest "
         "P/E at which the base case reaches 3x today's market cap (unknown last). Net income, EPS and what each outcome needs are computed from the record's "
         "inputs by `engine.valuation.scenarios`; an input that is missing leaves its output unknown. Market caps come from free public sources with their date.", ""]
    if not rows: return _write(L + ["No candidates imported yet."])
    L += ["| # | Company | Listing | Market cap (date) | Nodes | Evidence | Base net income 2030 | P/E for 3x | Revenue for 3x | Review |", "|---|---|---|---|---|---|---|---|---|---|"]
    for i, (r, c) in enumerate(rows, 1):
        v, d, _ = _cap(r)
        L.append(f"| {i} | {r['name']} | {listing(r)} | {SC.usd(v)} ({d or '-'}) | {', '.join(r.get('node_ids') or [])} | {c['strength']['label']} ({c['strength']['score']}) | "
                 f"{SC.usd(c['base_net_income_2030_usd'])} | {_pe(c['pe_needed_3x'])} | {SC.usd(c['revenue_needed_3x_usd'])} | {(r.get('review') or {}).get('verdict') or 'not reviewed'} |")
    L.append("")
    for r, c in rows:
        v, d, cl = _cap(r)
        L += [f"## {r['name']} ({listing(r)})", "",
              f"- Country {r.get('country') or 'unknown'}; currency {r.get('currency') or 'unknown'}; parent {r.get('parent') or 'none'}; chain {r.get('chain') or 'unknown'}; nodes {', '.join(r.get('node_ids') or []) or 'unknown'}"
              + ("; new to the engine" if r.get("new_to_engine") else ""),
              f"- Market cap {SC.usd(v)} on {d or 'unknown date'} [{cl or 'unknown'}] {((r.get('market') or {}).get('market_cap_usd') or {}).get('source') or ''}".rstrip(),
              f"- Evidence strength {c['strength']['label']}: {c['strength']['basis']}"]
        rr = r.get("relevant_revenue") or {}
        if rr: L.append(f"- Relevant revenue: {rr.get('share_pct') if rr.get('share_pct') is not None else 'unknown'}% of revenue, {SC.usd(rr.get('amount_usd'))} ({rr.get('period') or 'period unknown'}) [{rr.get('class') or 'unknown'}] {rr.get('basis') or ''}".rstrip())
        for cm in r.get("commitments") or []:
            L.append(f"- Commitment: {cm.get('counterparty')} {cm.get('kind') or ''} {SC.usd(cm.get('value_usd'))}, {cm.get('term_years') if cm.get('term_years') is not None else 'term unknown'} y, binding {cm.get('binding') if cm.get('binding') is not None else 'unknown'} ({cm.get('date') or 'date unknown'}) [{cm.get('class') or 'unknown'}] {cm.get('source') or ''}".rstrip())
        inc = r.get("incremental") or {}
        if inc: L.append(f"- Incremental 2030: revenue {SC.usd(inc.get('revenue_usd_2030'))}, operating profit {SC.usd(inc.get('operating_profit_usd_2030'))} [{inc.get('class') or 'unknown'}] {inc.get('basis') or ''}".rstrip())
        ce = r.get("capacity_expansion") or {}
        if ce: L.append(f"- Capacity expansion: capex {SC.usd(ce.get('capex_usd'))}, {ce.get('capacity_added') or 'capacity unknown'}, {ce.get('timing') or 'timing unknown'}, funded by {ce.get('funded_by') or 'unknown'} [{ce.get('class') or 'unknown'}]")
        fi = r.get("financing") or {}
        if fi: L.append(f"- Financing: needs {fi.get('needs') or 'unknown'}; dilution risk {fi.get('dilution_risk')}; instruments {', '.join(map(str, fi.get('instruments') or [])) or 'none stated'} [{fi.get('class') or 'unknown'}] {fi.get('basis') or ''}".rstrip())
        if c["scenarios"]:
            pes = c["pe"]
            L += ["", f"Scenarios (exit P/E: {c['pe_basis']}). Equity value at each multiple; the outcome is value per share over today's.", "",
                  "| Case | Net income 2030 | EPS 2030 | " + " | ".join(f"{p:g}x" for p in pes) + " | Basis |", "|---|---|---|" + "---|" * len(pes) + "---|"]
            rvs = ((c["reverse"] or {}).get("scenarios")) or {}
            for k in CASES:
                s = c["scenarios"].get(k)
                if not s: continue
                cells = []
                for x, p in zip(s["values"], pes):
                    rv = next((y for y in (rvs.get(k) or {}).get("by_pe", []) if y["pe"] == p), None)
                    cells.append(SC.usd(x["equity_value_usd"]) + (f" ({rv['multiple_of_market_cap']:.1f}x)" if rv and rv["multiple_of_market_cap"] is not None else "") if x["equity_value_usd"] is not None else "unknown")
                missing = "; ".join(f"{a}: {b}" for a, b in s["missing"].items() if b)
                L.append(f"| {k} | {SC.usd(s['net_income_2030_usd'])} | {'$%.2f' % s['eps_2030'] if s['eps_2030'] is not None else 'unknown'} | " + " | ".join(cells) + f" | {s['basis']}{' (missing: ' + missing + ')' if missing else ''} |")
        if c["reverse"] and c["reverse"].get("needs"):
            rv = c["reverse"]
            L += ["", f"What each outcome needs in 2030: {rv['basis']}", "", "| Outcome | Equity value | " + " | ".join(f"Net income at {p:g}x" for p in rv["pe"]) + " |", "|---|---|" + "---|" * len(rv["pe"])]
            for n in rv["needs"]:
                L.append(f"| {n['outcome']}x | {SC.usd(n['equity_value_needed_usd'])} | " + " | ".join(SC.usd(b["net_income_needed_usd"]) + (f" (revenue {SC.usd(b['revenue_needed_usd'])})" if b["revenue_needed_usd"] is not None else "") for b in n["by_pe"]) + " |")
            if c["rev3_basis"]: L += ["", f"Revenue needed for 3x: {SC.usd(c['revenue_needed_3x_usd'])}. {c['rev3_basis']}"]
        ev = r.get("evidence") or {}
        L += ["", "Evidence: " + ", ".join(f"{k.replace('_', ' ')} {len(ev.get(k) or [])}" for k in EVIDENCE)]
        for k, lab in (("risks", "Risks"), ("falsifiers", "Would be disproved by"), ("open_questions", "Open questions")):
            if r.get(k): L += [f"- {lab}: " + "; ".join(map(str, r[k]))]
        rv = r.get("review") or {}
        if rv: L.append(f"- Review: {rv.get('verdict') or 'no verdict'}" + (": " + "; ".join(map(str, rv.get("problems") or [])) if rv.get("problems") else ""))
        if r.get("warnings"): L += [f"- Import warning: {w}" for w in r["warnings"]]
        if r.get("history"): L.append(f"- {len(r['history'])} earlier values kept in `history` in the JSON")
        L.append("")
    return _write(L)

def _write(L):
    p = report_path(); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write("\n".join(L) + "\n")
    return p

def site_rows():
    """Compact rows for the page, ranked. Empty when no candidates file exists."""
    out = []
    for r, c in ranked(load()):
        v, d, cl = _cap(r)
        mc = (r.get("market") or {}).get("market_cap_usd") or {}
        out.append(dict(id=r.get("id"), name=r["name"], listing=listing(r), country=r.get("country"), chain=r.get("chain"), node_ids=r.get("node_ids") or [],
                        market_cap_usd=v, market_cap_date=d, market_cap_class=cl, market_cap_source=mc.get("source"),
                        strength=c["strength"]["label"], strength_basis=c["strength"]["basis"], base_net_income_2030_usd=c["base_net_income_2030_usd"],
                        pe_needed_3x=c["pe_needed_3x"], revenue_needed_3x_usd=c["revenue_needed_3x_usd"], rev3_basis=c["rev3_basis"],
                        review=(r.get("review") or {}).get("verdict"), new_to_engine=bool(r.get("new_to_engine"))))
    return out

def site(sector="datacenter"):
    """Add the candidates list to sectors/<sector>/site/chains.json (created when missing)."""
    p = os.path.join(config.sector_dir(sector), "site", "chains.json")
    d = json.load(open(p)) if os.path.exists(p) else dict(generated=TODAY, chains=[])
    d["candidates"] = site_rows()
    json.dump(d, open(p, "w"), indent=1, ensure_ascii=False)
    return p

def main(argv=None):
    ap = argparse.ArgumentParser(description="Candidate evaluation records")
    ap.add_argument("cmd", choices=["import", "report", "site"]); ap.add_argument("path", nargs="?")
    ap.add_argument("--sector", default="datacenter")
    a = ap.parse_args(argv)
    if a.cmd == "import":
        if not a.path: ap.error("import needs a path")
        o = import_file(a.path)
        print(f"added {len(o['added'])}, merged {len(o['merged'])}, rejected {len(o['rejected'])}")
        for x in o["rejected"]: print("  rejected:", x)
        for n, w in o["warnings"].items():
            for x in w: print(f"  warning {n}: {x}")
        print(report())
    elif a.cmd == "report": print(report())
    else: print(site(a.sector))

if __name__ == "__main__":
    main()
