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
import argparse, datetime, json, math, os, re
from engine import config
from engine.discovery.recursive import norm, norm_class, CLASSES
from engine.valuation import scenarios as SC
from engine.ingestion.market_data import licensing

TODAY = datetime.date.today().isoformat()
DILUTION = ("low", "medium", "high", "unknown")
CASES = ("bear", "base", "bull")
EVIDENCE = ("verified", "calculated", "management_projections", "hypotheses")
STRENGTH = ("weak", "moderate", "strong")
SECTIONS = ("market", "relevant_revenue", "incremental", "capacity_expansion", "financing", "scenarios", "exit_pe", "evidence", "review")
LICENSED_SOURCES = re.compile(r"\b(tiingo|bloomberg|factset|refinitiv|capital\s*iq|s&p global|morningstar)\b", re.I)
SCEN_INPUTS = ("revenue_2030_usd", "net_margin_2030", "net_income_2030_usd")   # replaced together when a case is updated
DATED_BLOCKS = ("market.market_cap_usd", "market.shares_outstanding", "market.fx")

def _d(x): return x if isinstance(x, dict) else {}

def _iso(s):
    """A datetime.date for a string that is exactly YYYY-MM-DD, else None."""
    if isinstance(s, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        try: return datetime.date.fromisoformat(s)
        except ValueError: return None
    return None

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

def _strip_licensed(r):
    """Remove what licensing.public_view would and also the keys named by a licensed tag (market_cap tags market_cap_usd),
    and any dated block whose source names a licensed provider."""
    def lic_src(v): return isinstance(v, dict) and isinstance(v.get("source"), str) and bool(LICENSED_SOURCES.search(v["source"]))
    def go(o):
        if isinstance(o, list): return [go(x) for x in o if not lic_src(x)]      # a list item (e.g. a reviewer correction) too
        if not isinstance(o, dict): return o
        lic = [t for t in _d(o).get("licensed") or [] if isinstance(t, str)] if isinstance(o.get("licensed"), list) else []
        out = {}
        for k, v in o.items():
            if k == "licensed" or any(k == t or k.startswith(t + "_") for t in lic): continue
            if lic_src(v): continue
            out[k] = go(v)
        return out
    return licensing.public_view(go(r))

def _check_date(d, W, where):
    """Dates must be ISO YYYY-MM-DD and not after today; anything else is dropped (the value then counts as undated)."""
    if not isinstance(d, dict) or d.get("date") in (None, ""): return
    dt = _iso(d["date"])
    if dt is None: W.append(f"{where}: date {d['date']!r} is not YYYY-MM-DD; treated as undated"); d["date"] = None
    elif dt > datetime.date.fromisoformat(TODAY): W.append(f"{where}: date {d['date']} is in the future; treated as undated"); d["date"] = None

def validate(rec):
    """Return (clean record, warnings, errors). A record without a name is an error and is not stored."""
    W, E = [], []
    if not isinstance(rec, dict): return {}, W, ["record is not an object"]
    r = json.loads(json.dumps(rec))
    r["name"] = (r.get("name") or "").strip()
    if not r["name"]: E.append("record has no name")
    nm = r["name"] or "?"
    clean = _strip_licensed(r)
    if clean != r: r = clean; W.append(f"{nm}: licensed-provider values or sources were removed; only free public sources are kept")
    for k in SECTIONS:
        if not isinstance(r.get(k), dict):
            if r.get(k) is not None: W.append(f"{nm}: {k} is not an object; set to unknown")
            r[k] = {}
    for k in ("commitments", "risks", "falsifiers", "open_questions"):
        if not isinstance(r.get(k), list):
            if r.get(k) not in (None, ""): W.append(f"{nm}: {k} is not a list; set to empty")
            r[k] = []
    for k in ("exchange", "ticker"):
        if isinstance(r.get(k), str): r[k] = r[k].strip() or None
    r.setdefault("id", (f"{r['exchange']}:{r['ticker']}" if r.get("exchange") and r.get("ticker") else norm(r["name"])).lower())
    r["node_ids"] = [x for x in (r.get("node_ids") or []) if x]
    mk = r["market"]
    for nme in ("market_cap_usd", "shares_outstanding", "fx"): _check_date(mk.get(nme), W, f"{nm}.market.{nme}")
    for i, cm in enumerate(r["commitments"]): _check_date(cm, W, f"{nm}.commitments[{i}]")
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
    for k in ("shares_outstanding", "fx"):
        if mk.get(k) is not None and not isinstance(mk[k], dict): W.append(f"{nm}: market.{k} is not an object; set to unknown"); mk[k] = {}
    so = mk.get("shares_outstanding")
    if isinstance(so, dict): _fix_num(so, "value", W, f"{nm}.market.shares_outstanding", lo=0)
    rr = r["relevant_revenue"]
    if rr:
        _fix_num(rr, "share_pct", W, f"{nm}.relevant_revenue"); _fix_num(rr, "amount_usd", W, f"{nm}.relevant_revenue", lo=0)
        if _isnum(rr.get("share_pct")) and not 0 <= rr["share_pct"] <= 100: W.append(f"{nm}: relevant_revenue.share_pct {rr['share_pct']} is outside 0-100; set to unknown"); rr["share_pct"] = None
        _claim(rr, ("share_pct", "amount_usd"), W, f"{nm}.relevant_revenue")
    for i, cm in enumerate(r.get("commitments") or []):
        if not isinstance(cm, dict): continue
        _fix_num(cm, "value_usd", W, f"{nm}.commitments[{i}]", lo=0); _fix_num(cm, "term_years", W, f"{nm}.commitments[{i}]", lo=0)
        if cm.get("binding") not in (None, True, False): W.append(f"{nm}.commitments[{i}]: binding {cm['binding']!r} is not true or false; set to unknown"); cm["binding"] = None
        _claim(cm, ("counterparty", "value_usd", "kind"), W, f"{nm}.commitments[{i}]")
    for k, keys in (("incremental", ("revenue_usd_2030", "operating_profit_usd_2030")), ("capacity_expansion", ("capex_usd", "capacity_added")), ("financing", ("needs", "instruments"))):
        d = r[k]
        if d:
            for f in ("revenue_usd_2030", "operating_profit_usd_2030", "capex_usd"):
                if f in d: _fix_num(d, f, W, f"{nm}.{k}")
            _claim(d, keys, W, f"{nm}.{k}")
    fin = r["financing"]
    if fin:
        if fin.get("dilution_risk") not in DILUTION:
            if fin.get("dilution_risk") is not None: W.append(f"{nm}: dilution_risk {fin['dilution_risk']!r} is not one of {', '.join(DILUTION)}; set to unknown")
            fin["dilution_risk"] = "unknown"
    sc = r["scenarios"]
    if sc:
        for case in CASES:
            d = sc.get(case)
            if d is not None and not isinstance(d, dict): W.append(f"{nm}.scenarios.{case} is not an object; set to unknown"); sc[case] = d = {}
            if not isinstance(d, dict): continue
            for f in ("revenue_2030_usd", "net_income_2030_usd", "shares_2030"): _fix_num(d, f, W, f"{nm}.scenarios.{case}", lo=0 if f != "net_income_2030_usd" else None)
            _fix_num(d, "net_margin_2030", W, f"{nm}.scenarios.{case}")
            if _isnum(d.get("net_margin_2030")) and abs(d["net_margin_2030"]) > 1:
                W.append(f"{nm}.scenarios.{case}: net_margin_2030 {d['net_margin_2030']} is not a fraction (0.12 for 12%); set to unknown"); d["net_margin_2030"] = None
            _claim(d, ("revenue_2030_usd", "net_margin_2030", "net_income_2030_usd", "shares_2030"), W, f"{nm}.scenarios.{case}")
        for case in sc:
            if case not in CASES: W.append(f"{nm}: scenario {case!r} is kept but not computed (use bear, base, bull)")
    pe = r["exit_pe"]
    if pe:
        for f in ("low", "mid", "high"):
            _fix_num(pe, f, W, f"{nm}.exit_pe", lo=0)
            if pe.get(f) == 0: pe[f] = None
    ev = r["evidence"]
    for k in EVIDENCE:
        if not isinstance(ev.get(k), list): ev[k] = []
    return r, W, E

# ---------------------------------------------------------------- merge
def match_keys(r):
    ks = {"n:" + norm(r.get("name"))} if norm(r.get("name")) else set()
    if r.get("exchange") and r.get("ticker"): ks.add(f"t:{r['exchange'].upper()}:{r['ticker'].upper()}")
    return ks

def _same_company(a, b):
    """Same exchange:ticker, or the same normalized name unless both carry a listing and the listings differ."""
    ka, kb = match_keys(a), match_keys(b)
    ta, tb = {k for k in ka if k.startswith("t:")}, {k for k in kb if k.startswith("t:")}
    if ta and tb: return bool(ta & tb)
    return bool(ka & kb)

def _ckey(x): return (norm(x.get("counterparty")), x.get("kind"))

def _ikey(lst, x):
    if lst == "commitments" and isinstance(x, dict): return json.dumps([*_ckey(x), x.get("date")])
    return json.dumps(x, sort_keys=True)

def _find_item(k, o, x):
    """Index of the item of list o that x updates, else None. A commitment matches on counterparty and kind, and on date
    unless one of the two has none (an undated figure later sent with its date is the same commitment)."""
    if k == "commitments" and isinstance(x, dict):
        for i, y in enumerate(o):
            if isinstance(y, dict) and _ckey(y) == _ckey(x) and (y.get("date") == x.get("date") or not y.get("date") or not x.get("date")): return i
        return None
    key = _ikey(k, x)
    return next((i for i, y in enumerate(o) if _ikey(k, y) == key), None)

def _blank(d): return not any(not _empty(v) for k, v in d.items() if k not in ("date", "class", "source", "basis"))

def _merge(old, new, hist, path):
    """Newer evidence wins field by field. An empty new value never erases. A changed value is kept in hist.
    Lists are unioned. A dated block (market cap, shares, fx) is a unit: an older one is not applied, a new one without a
    date replaces the held block whole (it must not inherit the old date), and a scenario case replaces its alternative
    inputs (revenue, margin, net income) together."""
    for k, v in new.items():
        p = f"{path}.{k}" if path else k
        if k == "history" or _empty(v): continue
        o = old.get(k)
        if k == "class" and v == "unknown" and not _empty(o): continue     # "unknown" never downgrades a class already held
        if _empty(o): old[k] = v
        elif isinstance(o, dict) and isinstance(v, dict):
            if p in DATED_BLOCKS and not _blank(v):
                od, nd = _iso(o.get("date")), _iso(v.get("date"))
                if nd is None and o != v:
                    hist.append(dict(field=p, old=o, on=TODAY, why="new block has no date; replaced whole")); old[k] = v; continue
                if od and nd and nd < od:
                    hist.append(dict(field=p, kept_date=o.get("date"), not_applied=v, on=TODAY, why="older date")); continue
            if path == "scenarios" and k in CASES and any(not _empty(v.get(f)) for f in SCEN_INPUTS):
                for f in SCEN_INPUTS:
                    if o.get(f) != v.get(f) and not _empty(o.get(f)): hist.append(dict(field=f"{p}.{f}", old=o[f], on=TODAY))
                    if _empty(v.get(f)): o.pop(f, None)
                    else: o[f] = v[f]
                v = {f: x for f, x in v.items() if f not in SCEN_INPUTS}
            _merge(o, v, hist, p)
        elif isinstance(o, list) and isinstance(v, list):
            for x in v:
                i = _find_item(k, o, x)
                if i is None: o.append(x)
                elif isinstance(x, dict) and isinstance(o[i], dict):
                    if k == "commitments" and not o[i].get("date") and x.get("date"): o[i]["date"] = x["date"]
                    _merge(o[i], x, hist, f"{p}[{_ikey(k, x)[:40]}]")
        elif o != v:
            hist.append(dict(field=p, old=o, on=TODAY)); old[k] = v

def merge(store, rec):
    """Merge one validated record into the list of stored records. Returns ('added' | 'merged', stored record)."""
    for old in store:
        if _same_company(rec, old):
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
    return licensing.public_view(licensing.read_json(p)["candidates"]) if os.path.exists(p) else []

def save(store):
    store[:] = [_strip_licensed(r) for r in store]
    for r in store: r["computed"] = compute(r)
    os.makedirs(os.path.dirname(store_path()), exist_ok=True)
    licensing.write_split(store_path(), dict(updated=TODAY, candidates=store), indent=1, ensure_ascii=False)

def records_in(path):
    d = licensing.read_json(path)
    if isinstance(d, dict): d = d["candidates"] if isinstance(d.get("candidates"), list) else [d]
    return d

def import_file(path):
    """Validate and merge a file of records (a list, {"candidates": [...]}, or one record). Nothing is dropped
    without being reported: records that fail validation are listed with their errors."""
    store = load()
    out = dict(added=[], merged=[], rejected=[], warnings={})
    for rec in records_in(path):
        try: r, W, E = validate(rec)
        except Exception as e: r, W, E = {}, [], [f"record could not be validated ({type(e).__name__}: {e})"]
        if E: out["rejected"].append(dict(name=rec.get("name") if isinstance(rec, dict) else None, errors=E)); continue
        how, stored = merge(store, r)
        stored["warnings"] = W
        out[how].append(r["name"])
        if W: out["warnings"][r["name"]] = W
    save(store)
    return out

# ---------------------------------------------------------------- compute
def _val(x): return x.get("value") if isinstance(x, dict) else x

def pe_grid(r):
    p = _d(r.get("exit_pe"))
    g = sorted({p[k] for k in ("low", "mid", "high") if _isnum(p.get(k))})
    return (g, "exit_pe low/mid/high given") if g else (list(SC.PE), "no exit_pe given: default grid " + ", ".join(map(str, SC.PE)))

def strength(r):
    """Evidence strength from what the record holds: verified evidence 2 points each (max 6), calculated 1 each (max 2),
    a management projection 1, a dated and sourced market cap 1, a binding verified commitment 1. strong >= 8,
    moderate >= 4, else weak; a reviewer who failed the record caps it at weak."""
    ev = _d(r.get("evidence"))
    v, c, m = len(ev.get("verified") or []), len(ev.get("calculated") or []), len(ev.get("management_projections") or [])
    mc = _d(_d(r.get("market")).get("market_cap_usd"))
    cap = 1 if mc.get("value") is not None and mc.get("date") and mc.get("source") else 0
    bind = 1 if any(isinstance(x, dict) and x.get("binding") is True and x.get("class") == "verified" for x in r.get("commitments") or []) else 0
    pts = min(v, 3) * 2 + min(c, 2) + min(m, 1) + cap + bind
    label = "strong" if pts >= 8 else "moderate" if pts >= 4 else "weak"
    basis = f"verified {min(v, 3)}x2 + calculated {min(c, 2)} + projection {min(m, 1)} + market cap {cap} + binding commitment {bind} = {pts}"
    rv = _d(r.get("review"))
    verdict = str(rv.get("verdict") or "").lower()
    if verdict in ("fail", "failed", "reject", "rejected", "refuted") and label != "weak":
        label = "weak"; basis += f"; capped at weak by review verdict {verdict}"
    # the reviewer re-checks what the record calls verified (often a search snippet), so its grade is a ceiling
    graded = str(rv.get("evidence_strength") or "").lower()
    if graded in STRENGTH and STRENGTH.index(graded) < STRENGTH.index(label):
        basis += f"; capped at {graded} by the reviewer's evidence grade (computed {label})"; label = graded
    return dict(label=label, score=pts, basis=basis)

def compute(r):
    """Scenario outputs and reverse valuation from the record's inputs (engine.valuation.scenarios)."""
    mk = _d(r.get("market"))
    cap, sh = _val(mk.get("market_cap_usd")), _val(mk.get("shares_outstanding"))
    cash, debt = _val(mk.get("cash_usd")), _val(mk.get("debt_usd"))
    net_debt = debt - cash if _isnum(cash) and _isnum(debt) else None
    sc = {k: v for k, v in _d(r.get("scenarios")).items() if k in CASES and isinstance(v, dict)}
    cases = {k: {f: v.get(f) for f in ("revenue_2030_usd", "net_margin_2030", "net_income_2030_usd", "shares_2030")} for k, v in sc.items()}
    pes, pe_basis = pe_grid(r)
    base = _d(sc.get("base"))
    ni_base = SC.scenario(cases["base"], pes)["net_income_2030_usd"] if "base" in cases else None
    mg = base.get("net_margin_2030") if _isnum(base.get("net_margin_2030")) else (ni_base / base["revenue_2030_usd"] if ni_base is not None and _isnum(base.get("revenue_2030_usd")) and base["revenue_2030_usd"] > 0 else None)
    out = dict(pe=pes, pe_basis=pe_basis, scenarios={k: SC.scenario(c, pes) for k, c in cases.items()}, reverse=None,
               base_net_income_2030_usd=ni_base, pe_needed_3x=None, revenue_needed_3x_usd=None, rev3_basis=None, strength=strength(r))
    if _isnum(cap) and cap > 0:
        rv = SC.reverse(cap, sh if _isnum(sh) else None, base.get("shares_2030"), net_debt, pe=pes, net_margin=mg, scenarios=cases or None)
        out["reverse"] = rv
        b = _d(rv.get("scenarios")).get("base")
        if b: out["pe_needed_3x"] = b["pe_needed"].get(3)
        mid = _d(r.get("exit_pe")).get("mid")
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
    d = _d(_d(r.get("market")).get("market_cap_usd"))
    return d.get("value"), d.get("date"), d.get("class")

def _pe(x): return "unknown" if x is None else f"{x:.1f}x"

def report():
    """research/discovery/candidates.md from the public copy of each record; the full report goes under private/."""
    recs = load()
    p = report_path(); os.makedirs(os.path.dirname(p), exist_ok=True)
    licensing.write_text_split(p, _report_text(recs), _report_text(licensing.public_copy(recs)))    # the tracked copy's records
    return p

def _report_text(recs):
    rows = ranked(recs)
    L = ["# Candidate evaluations", "",
         f"Generated {TODAY} from `research/discovery/candidates.json`. Research output, not investment advice. Ranked by evidence strength, then by the lowest "
         "P/E at which the base case reaches 3x today's market cap (unknown last). Net income, EPS and what each outcome needs are computed from the record's "
         "inputs by `engine.valuation.scenarios`; an input that is missing leaves its output unknown. Market caps come from free public sources with their date.", ""]
    if not rows: return _write(L + ["No candidates imported yet."])
    L += ["| # | Company | Listing | Market cap (date) | Nodes | Evidence | Base net income 2030 | P/E for 3x | Revenue for 3x | Review |", "|---|---|---|---|---|---|---|---|---|---|"]
    for i, (r, c) in enumerate(rows, 1):
        v, d, _ = _cap(r)
        L.append(f"| {i} | {r['name']} | {listing(r)} | {SC.usd(v)} ({d or '-'}) | {', '.join(r.get('node_ids') or [])} | {c['strength']['label']} ({c['strength']['score']}) | "
                 f"{SC.usd(c['base_net_income_2030_usd'])} | {_pe(c['pe_needed_3x'])} | {SC.usd(c['revenue_needed_3x_usd'])} | {_d(r.get('review')).get('verdict') or 'not reviewed'} |")
    L.append("")
    for r, c in rows:
        v, d, cl = _cap(r)
        L += [f"## {r['name']} ({listing(r)})", "",
              f"- Country {r.get('country') or 'unknown'}; currency {r.get('currency') or 'unknown'}; parent {r.get('parent') or 'none'}; chain {r.get('chain') or 'unknown'}; nodes {', '.join(r.get('node_ids') or []) or 'unknown'}"
              + ("; new to the engine" if r.get("new_to_engine") else ""),
              f"- Market cap {SC.usd(v)} on {d or 'unknown date'} [{cl or 'unknown'}] {_d(_d(r.get('market')).get('market_cap_usd')).get('source') or ''}".rstrip(),
              f"- Evidence strength {c['strength']['label']}: {c['strength']['basis']}"]
        rr = _d(r.get("relevant_revenue"))
        if rr: L.append(f"- Relevant revenue: {rr.get('share_pct') if rr.get('share_pct') is not None else 'unknown'}% of revenue, {SC.usd(rr.get('amount_usd'))} ({rr.get('period') or 'period unknown'}) [{rr.get('class') or 'unknown'}] {rr.get('basis') or ''}".rstrip())
        for cm in [x for x in r.get("commitments") or [] if isinstance(x, dict)]:
            L.append(f"- Commitment: {cm.get('counterparty')} {cm.get('kind') or ''} {SC.usd(cm.get('value_usd'))}, {cm.get('term_years') if cm.get('term_years') is not None else 'term unknown'} y, binding {cm.get('binding') if cm.get('binding') is not None else 'unknown'} ({cm.get('date') or 'date unknown'}) [{cm.get('class') or 'unknown'}] {cm.get('source') or ''}".rstrip())
        inc = _d(r.get("incremental"))
        if inc: L.append(f"- Incremental 2030: revenue {SC.usd(inc.get('revenue_usd_2030'))}, operating profit {SC.usd(inc.get('operating_profit_usd_2030'))} [{inc.get('class') or 'unknown'}] {inc.get('basis') or ''}".rstrip())
        ce = _d(r.get("capacity_expansion"))
        if ce: L.append(f"- Capacity expansion: capex {SC.usd(ce.get('capex_usd'))}, {ce.get('capacity_added') or 'capacity unknown'}, {ce.get('timing') or 'timing unknown'}, funded by {ce.get('funded_by') or 'unknown'} [{ce.get('class') or 'unknown'}]")
        fi = _d(r.get("financing"))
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
        ev = _d(r.get("evidence"))
        L += ["", "Evidence: " + ", ".join(f"{k.replace('_', ' ')} {len(ev.get(k) or [])}" for k in EVIDENCE)]
        for k, lab in (("risks", "Risks"), ("falsifiers", "Would be disproved by"), ("open_questions", "Open questions")):
            if r.get(k): L += [f"- {lab}: " + "; ".join(map(str, r[k]))]
        rv = _d(r.get("review"))
        if rv:
            L.append(f"- Review: {rv.get('verdict') or 'no verdict'}" + (f"; evidence {rv['evidence_strength']}" if rv.get("evidence_strength") else "")
                     + (f"; situation {rv['situation']}" if rv.get("situation") else "") + (": " + "; ".join(map(str, rv.get("problems") or [])) if rv.get("problems") else ""))
            if rv.get("overlooked"): L.append(f"- Reviewer on whether it is overlooked: {rv['overlooked']}")
            if rv.get("corrections"): L.append("- Reviewer corrections: " + "; ".join(map(str, rv["corrections"])))
        if r.get("warnings"): L += [f"- Import warning: {w}" for w in r["warnings"]]
        if r.get("history"): L.append(f"- {len(r['history'])} earlier values kept in `history` in the JSON")
        L.append("")
    return _write(L)

def _write(L):
    return "\n".join(L) + "\n"

def site_rows():
    """Compact rows for the page, ranked. Empty when no candidates file exists."""
    out = []
    for r, c in ranked(load()):
        v, d, cl = _cap(r)
        mc = _d(_d(r.get("market")).get("market_cap_usd"))
        out.append(dict(id=r.get("id"), name=r["name"], listing=listing(r), country=r.get("country"), chain=r.get("chain"), node_ids=r.get("node_ids") or [],
                        market_cap_usd=v, market_cap_date=d, market_cap_class=cl, market_cap_source=mc.get("source"),
                        strength=c["strength"]["label"], strength_basis=c["strength"]["basis"], base_net_income_2030_usd=c["base_net_income_2030_usd"],
                        pe_needed_3x=c["pe_needed_3x"], revenue_needed_3x_usd=c["revenue_needed_3x_usd"], rev3_basis=c["rev3_basis"],
                        review=_d(r.get("review")).get("verdict"), situation=_d(r.get("review")).get("situation") or _d(r.get("assessment")).get("situation"),
                        what_it_makes=r.get("what_it_makes"), new_to_engine=bool(r.get("new_to_engine"))))
    return out

def site(sector="datacenter"):
    """Add the candidates list to sectors/<sector>/site/chains.json (created when missing)."""
    p = os.path.join(config.sector_dir(sector), "site", "chains.json")
    d = licensing.read_json(p) if os.path.exists(p) else dict(generated=TODAY, chains=[])
    d["candidates"] = site_rows()
    licensing.write_split(p, d, indent=1, ensure_ascii=False)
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
