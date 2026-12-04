"""Three independent scores per company, 100 points each, with unknowns kept explicit.

Business opportunity        Is this a valuable position in the supply chain?
  bottleneck severity ............ 25   chain research (few qualified makers at a high-priority node) or judgment
  substitution difficulty ........ 20   judgment
  demand growth .................. 20   revenue growth, latest quarter and year to date, YoY
  commercial commitments ......... 20   normalized contracts (incremental annual revenue / TTM revenue), capacity
                                        reservations and prepayments, RPO / revenue, filed commitment levels
  pricing power .................. 15   judgment

Investment opportunity      Is it a good investment at today's price?
  valuation vs future earnings ... 30   market cap / (TTM net income + after-tax gross profit on contracted incremental revenue)
  incremental profitability ...... 25   gross margin (TTM, proxy for the margin on new revenue) unless a contract states one
  balance sheet and cash flow .... 20   free cash flow or runway, and cash against debt (customer notes included)
  capacity scalability ........... 15   judgment
  dilution risk .................. 10   share count change YoY, plus convertible notes outstanding

Evidence confidence         How much of this do we actually know?
  primary source verification .... 30   reviewed contract with a filed document, high-confidence filing passage
  independent customer confirmation 25  the customer's own filing, a customer investment, or a bilateral agreement filed as an exhibit
  financial data completeness .... 20   share of nine key fields present
  product and supply-chain specificity 15  confirmed maker of a named node in a chain file
  data freshness ................. 10   age of the latest filing and of the market cap

Rules: points are whole numbers from fixed steps. A criterion with no input is unknown, not zero
and not half marks: each score reports points earned, points assessed, and the range it could
still reach (earned .. earned + unassessed). Evidence criteria are never unknown: the absence of
evidence is itself the answer (0).

Situations (from the three, using % of assessed points, only when at least 60 points are assessed):
  candidate ............................ business >= 60%, investment >= 60%, evidence >= 60
  exceptional business, priced in ...... business >= 60%, investment < 40%
  cheap, no moat ....................... investment >= 60%, business < 40%
  promising, needs research ............ business >= 60%, investment >= 40% (or unassessed), evidence < 60
  pass ................................. business < 40%
  insufficient data .................... fewer than 60 business points assessed
A research priority, not a recommendation.

Run: python -m engine.scoring.score --sector datacenter [--tickers BWEN,TGEN]
In:  discovered.json, relationships.json, contracts.json (engine.valuation.contracts), chains/*.json,
     research/scores/judgments.json
Out: research/scores/<sector>.json, research/scores/<sector>.md, sectors/<sector>/site/scores.json
"""
import datetime, json, os, sys
from engine import config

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
        # a customer investment is a separate signal (evidence, debt, dilution), never a commercial commitment
        if r.get("commitment") and r["commitment"] != "strategic_investment" and r["confidence"] == "high" and r["type"] in ("supplies", "contract_with"):
            pts = LEVEL.get(r["commitment"], 0)
            if r["type"] == "contract_with": pts = pts * 3 // 4
            if r.get("stale"): pts //= 2
            cands.append((pts, f"{r['commitment']} with {r['object']} in filings" + (" (not repeated in latest annual report)" if r.get("stale") else "")))
    if not cands: return None, "no contracts, backlog or filed commitment found"
    return max(cands, key=lambda x: x[0])

# ------------------------------------------------------------------ investment
def future_earnings(ctx):
    f, k = ctx["f"], ctx["contracts"]
    ni = f.get("net_income_ttm")
    if ni is None: return None, "net income TTM unknown"
    gm = f.get("gross_margin_ttm")
    inc = (k or {}).get("totals", {}).get("incremental_annual_usd") if k else None
    add = inc * gm * (1 - TAX) if inc and gm is not None else 0
    note = f"TTM net income ${ni/1e6:.1f}M" + (f" + after-tax gross profit on ${inc/1e6:.0f}M contracted incremental revenue at {gm:.0%} TTM gross margin" if add else "")
    return ni + add, note

def valuation(ctx):
    mc = ctx["m"].get("market_cap")
    if not mc: return None, "no current market cap (market data not refreshed)"
    e, note = future_earnings(ctx)
    if e is None: return None, note
    if e <= 0: return 0, f"market cap ${mc/1e6:.0f}M ({ctx['m'].get('price_date')}); earnings not positive even with contracts ({note})"
    pe = mc / e
    return steps(-pe, [(-10, 30), (-15, 24), (-20, 18), (-30, 10), (-50, 4)]), f"{pe:.0f}x future earnings proxy; market cap ${mc/1e6:.0f}M ({ctx['m'].get('price_date')}); {note}"

def incremental_profitability(ctx):
    j = ctx["j"].get("incremental_profitability")
    if j: return j["points"], "judgment: " + j.get("why", "")
    gm = ctx["f"].get("gross_margin_ttm")
    if gm is None: return None, "gross margin unknown"
    return steps(gm, [(0.6, 25), (0.45, 20), (0.3, 14), (0.2, 9), (0.1, 4)]), f"TTM gross margin {gm:.0%} (proxy for the margin on new revenue)"

def balance_sheet(ctx):
    f, m, k = ctx["f"], ctx["m"], ctx["contracts"]
    pts, why, known = 0, [], 0
    if f.get("fcf_ttm") is not None:
        known += 1
        if f["fcf_ttm"] >= 0: pts += 10; why.append("free cash flow positive")
        else:
            ry = f.get("runway_years")
            pts += steps(ry or 0, [(3, 6), (1.5, 3)]); why.append(f"burning cash, runway {ry:.1f} years" if ry is not None else "burning cash")
    cash, debt = m.get("cash"), m.get("debt")
    cdebt = ((k or {}).get("totals") or {}).get("customer_investment_debt_usd") or 0
    if cash is not None:
        known += 1
        d = (debt or 0) + cdebt
        pts += 10 if cash >= d else (5 if d <= 2 * cash else 0)
        why.append(f"cash ${cash/1e6:.0f}M vs debt ${d/1e6:.0f}M" + (f" (incl. ${cdebt/1e6:.0f}M customer note)" if cdebt else ""))
    if not known: return None, "no cash flow or balance sheet data"
    if known == 1: return None, "; ".join(why) + " (only one of the two inputs; not scored)"
    return pts, "; ".join(why)

def dilution(ctx):
    y = ctx["f"].get("shares_yoy")
    if y is None: return None, "share count history unknown"
    pts = steps(-y, [(-0.02, 10), (-0.05, 7), (-0.10, 4), (-0.25, 2)])
    k = ctx["contracts"]
    d = ((k or {}).get("totals") or {}).get("customer_investment_dilution")
    why = f"shares {y:+.0%} YoY"
    if d and d > 0.02:
        pts = max(0, pts - 2); why += f"; customer notes or warrants could add about {d:.0%} more shares"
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
    have = [x for x in FIELDS if f.get(x) is not None] + [x for x in ("cash", "debt", "market_cap") if m.get(x) is not None]
    missing = [x for x in FIELDS if f.get(x) is None] + [x for x in ("cash", "debt", "market_cap") if m.get(x) is None]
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
    today = ctx["today"]
    lat = max([d for d in (ctx["f"].get("revenue_q_end"), ctx["f"].get("shares_date"), ctx["m"].get("balance_sheet_date")) if d] or [""])
    age = days_since(lat, today) if lat else None
    pts = 0 if age is None else steps(-age, [(-120, 10), (-240, 6), (-400, 3)])
    why = f"latest reported data {lat} ({age} days)" if age is not None else "no dated filing data"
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

def situation(s):
    b, i, e = s["business"], s["investment"], s["evidence"]
    if b["assessed"] < 60: return "insufficient data"
    bp, ip, ep = b["pct"], i["pct"] if i["assessed"] >= 60 else None, e["earned"]
    if bp < 40: return "pass"
    if bp >= 60 and ip is not None and ip >= 60 and ep >= 60: return "candidate"
    if bp >= 60 and ip is not None and ip < 40: return "exceptional business, priced in"
    if ip is not None and ip >= 60 and bp < 40: return "cheap, no moat"
    if bp >= 60 and ep < 60: return "promising, needs research"
    return "mixed"

def chain_makers(sector):
    """cik -> chain positions from sectors/<sector>/chains/*.json."""
    out = {}
    d = os.path.join(config.sector_dir(sector), "chains")
    if not os.path.isdir(d): return out
    import re
    for fn in sorted(os.listdir(d)):
        if not fn.endswith(".json"): continue
        c = json.load(open(os.path.join(d, fn)))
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

def main(sector, tickers=None):
    today = datetime.date.today()
    d = config.data_dir(sector)
    D = json.load(open(f"{d}/discovered.json"))["companies"]
    rels = json.load(open(f"{d}/relationships.json"))["relationships"]
    K = json.load(open(f"{d}/contracts.json"))["companies"] if os.path.exists(f"{d}/contracts.json") else {}
    jf = os.path.join(config.ROOT, "research", "scores", "judgments.json")
    J = json.load(open(jf)) if os.path.exists(jf) else {}
    CM = chain_makers(sector)
    by_subj = {}
    for r in rels: by_subj.setdefault(r["subject"], []).append(r)
    has_rel = {s for s, rs in by_subj.items() if any(r["confidence"] == "high" and r["type"] in ("supplies", "purchases_from", "contract_with", "licenses_to") for r in rs)}
    want = {t.upper() for t in tickers} if tickers else None
    rows = []
    for c in D:
        cik = c["cik"]; t = (c.get("tickers") or [""])[0]
        if want is not None and t.upper() not in want: continue
        if want is None and "cik:" + cik not in has_rel and cik not in CM and t not in K and t not in J: continue
        ctx = dict(f=c.get("fundamentals") or {}, m=c.get("metrics") or {}, j=J.get(t, {}), rels=by_subj.get("cik:" + cik, []),
                   contracts=K.get(t), makers=CM.get(cik, []), today=today)
        parts = {}
        for group, crit in SCORES.items():
            for k, mx in crit:
                p, why = FUNCS[k](ctx)
                if p is not None: p = int(max(0, min(mx, p)))
                parts[k] = dict(points=p, max=mx, why=why, group=group)
        s = {g: tally(parts, g) for g in SCORES}
        rows.append(dict(ticker=t, cik=cik, name=c.get("name"), scores=s, situation=situation(s), parts=parts,
                         market_cap=ctx["m"].get("market_cap"), market_cap_date=ctx["m"].get("price_date"), market_source=ctx["m"].get("market_source"),
                         public_float=ctx["m"].get("public_float"), public_float_date=ctx["m"].get("public_float_date"),
                         fundamentals=ctx["f"], judged_by=ctx["j"].get("by"), theme=ctx["j"].get("theme"), user_rank=ctx["j"].get("user_rank"),
                         chains=sorted({m["chain"] for m in ctx["makers"]})))
    rows.sort(key=lambda r: (-(r["scores"]["business"]["earned"] + r["scores"]["investment"]["earned"]), -r["scores"]["evidence"]["earned"]))
    write(sector, rows, K)
    return rows

def fmt(s):
    return f"{s['earned']}/{s['assessed']}" + (f" ({s['low']}-{s['high']})" if s["assessed"] < 100 else "")

def write(sector, rows, K):
    out = os.path.join(config.ROOT, "research", "scores")
    json.dump(dict(sector=sector, scores=SCORES, companies=rows), open(f"{out}/{sector}.json", "w"), indent=1)
    with open(f"{out}/{sector}.md", "w") as fh:
        fh.write(f"# Three scores: {sector}\n\nGenerated by `engine.scoring.score`. Each score is points earned / points assessed, "
                 "with the range it could still reach in brackets when some criteria are unknown. Unknown is never counted as zero or half. "
                 "A research priority, not a recommendation.\n\n"
                 "| Ticker | Business | Investment | Evidence | Situation | Unknown | Market cap |\n|---|---|---|---|---|---|---|\n")
        for r in rows:
            s = r["scores"]
            unk = ", ".join(s["business"]["unknown"] + s["investment"]["unknown"])
            mc = f'${r["market_cap"]/1e6:,.0f}M ({r["market_cap_date"]})' if r["market_cap"] else "not refreshed"
            fh.write(f'| {r["ticker"]} | {fmt(s["business"])} | {fmt(s["investment"])} | {s["evidence"]["earned"]} | {r["situation"]} | {unk} | {mc} |\n')
        fh.write("\n## Why\n\n")
        for r in rows[:120]:
            fh.write(f'### {r["ticker"]} {r["name"]}\n\n')
            for g in SCORES:
                fh.write(f"- **{g}** {fmt(r['scores'][g])}: " + "; ".join(
                    f'{k} {"?" if p["points"] is None else p["points"]}/{p["max"]} ({p["why"]})' for k, p in r["parts"].items() if p["group"] == g) + "\n")
            fh.write("\n")
    keepf = ("revenue_ttm", "revenue_q", "revenue_q_end", "revenue_q_yoy", "revenue_ytd_yoy", "revenue_restated", "gross_margin_ttm",
             "net_income_ttm", "fcf_ttm", "runway_years", "shares_yoy", "rpo", "rpo_date", "rpo_to_revenue")
    site = [dict({k: r[k] for k in ("ticker", "name", "scores", "situation", "market_cap", "market_cap_date", "market_source", "public_float",
                                    "public_float_date", "theme", "judged_by", "user_rank", "chains")},
                 cik="cik:" + r["cik"], parts={k: {kk: v[kk] for kk in ("points", "max", "why", "group")} for k, v in r["parts"].items()},
                 f={k: r["fundamentals"].get(k) for k in keepf},
                 contracts=(lambda k: k and dict(totals=k["totals"], contracts=[{x: c[x] for x in ("id", "counterparty", "kind", "status", "total_value_usd", "value_qualifier", "term_years", "annual_usd", "incremental_annual_usd", "conditions")} for c in k["contracts"]],
                                                 aggregates=[{x: c[x] for x in ("id", "kind", "total_value_usd", "as_of")} for c in k["aggregates"]],
                                                 excluded=[{x: c.get(x) for x in ("id", "counterparty", "total_value_usd", "excluded_reason")} for c in k["excluded"]],
                                                 investments=k["customer_investments"]))(K.get(r["ticker"])))
            for r in rows]
    json.dump(dict(scores=SCORES, generated=datetime.date.today().isoformat(), companies=site),
              open(os.path.join(config.sector_dir(sector), "site", "scores.json"), "w"), separators=(",", ":"))
    print(f"{len(rows)} companies scored -> research/scores/{sector}.md, site/scores.json", file=sys.stderr)

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--sector", required=True)
    ap.add_argument("--tickers")
    a = ap.parse_args()
    main(a.sector, a.tickers.split(",") if a.tickers else None)
