"""Research-priority score, 100 points, per company.

  bottleneck / moat ............ 25   judgment (research/scores/judgments.json)
  valuation and upside ......... 20   EV / sales, from a dated market cap
  committed commercial demand .. 20   strongest of: commitment level of confirmed customer relationships,
                                      remaining performance obligations (RPO) / revenue,
                                      dollar contracts in the company's own 8-K releases / revenue
  revenue growth ............... 15   latest quarter and year to date, year over year
  financial health, dilution ... 10   cash runway (or positive free cash flow) and change in share count
  capacity and scalability ..... 10   judgment

A part with no input is None, not zero: `scored` is the points available from inputs that exist
(health counts cash 6 and dilution 4 separately). Ranking counts the missing points at half marks
(rank_score = score + (100 - scored) / 2), so missing data neither lifts nor sinks a company. A research priority, not a recommendation.

Run: python -m engine.scoring.score --sector datacenter [--tickers BWEN,TGEN]
In:  discovered.json, relationships.json, commitments.json (if present), research/scores/judgments.json
     (judgments may also list "commitments": filed figures the extractor misses, each with its source)
Out: research/scores/<sector>.json, research/scores/<sector>.md
"""
import json, os, sys
from engine import config

WEIGHTS = dict(moat=25, valuation=20, commitments=20, growth=15, health=10, capacity=10)
LEVEL_POINTS = dict(capacity_reservation=20, purchase_commitment=20, supply_agreement=15, material_contract=15, contracted=15,
                    material_customer=11, distribution=6, strategic_investment=6, customer=3, prospective=1)

def steps(x, table):
    """First points value whose threshold x reaches; table is [(threshold, points)] descending."""
    for th, pts in table:
        if x >= th: return pts
    return table[-1][1] if table else 0

def annual_revenue(f):
    if f.get("revenue_ttm"): return f["revenue_ttm"], "ttm"
    if f.get("revenue_ytd") and f.get("revenue_ytd_end"):
        return None, None   # YTD alone has no known length here; use the quarter run-rate instead
    return None, None

def run_rate(f):
    r, how = annual_revenue(f)
    if r: return r, how
    if f.get("revenue_q"): return f["revenue_q"] * 4, "latest quarter x 4"
    return None, None

def commitments_part(cik, rels, commits, f):
    best, why = None, None
    for r in rels:
        if r["subject"] != cik or r["confidence"] != "high" or not r.get("commitment"): continue
        if r["type"] not in ("supplies", "contract_with"): continue
        pts = LEVEL_POINTS.get(r["commitment"], 0)
        if r["type"] == "contract_with": pts = round(pts * 0.75)      # direction not stated in the text
        if r.get("stale"): pts = round(pts / 2)                        # not repeated in the latest annual report
        if best is None or pts > best:
            best, why = pts, f'{r["commitment"]} with {r["object"]}' + (" (stale)" if r.get("stale") else "") + (" (direction unstated)" if r["type"] == "contract_with" else "")
    rev, _ = run_rate(f)
    if f.get("rpo_to_revenue"):
        pts = steps(f["rpo_to_revenue"], [(1.5, 20), (0.75, 15), (0.3, 10), (0, 5)])
        if best is None or pts > best: best, why = pts, f'RPO {f["rpo"]/1e6:.0f}M = {f["rpo_to_revenue"]:.1f}x revenue'
    from engine.discovery.sec_search import END
    import datetime
    since = (datetime.date.fromisoformat(END) - datetime.timedelta(days=365)).isoformat()
    for c in commits.get(cik, []):
        if not rev or not c.get("value_usd") or c["date"] < since: continue   # announced in the last 12 months
        ratio = c["value_usd"] / rev
        pts = steps(ratio, [(1.0, 20), (0.5, 15), (0.2, 10), (0, 5)]) if c["kind"] != "ceiling" else 3
        if best is None or pts > best: best, why = pts, f'{c["value_usd"]/1e6:.0f}M {c["kind"]} ({c["counterparty"]}) = {ratio:.1f}x revenue, {c["date"]}'
    return best, why

def growth_part(f):
    g = [x for x in (f.get("revenue_q_yoy"), f.get("revenue_ytd_yoy")) if x is not None] or \
        ([f["revenue_growth_ttm"]] if f.get("revenue_growth_ttm") is not None else [])
    if not g: return None, None
    x = sum(g) / len(g)
    return steps(x, [(0.5, 15), (0.3, 12), (0.15, 9), (0.05, 6), (0, 3), (-9, 0)]), f"{x:+.0%} revenue (quarter and YTD, YoY)"

def valuation_part(m, f):
    ev = m.get("enterprise_value") or m.get("market_cap")
    rev, how = run_rate(f)
    if not ev or not rev: return None, None
    x = ev / rev
    return steps(-x, [(-1, 20), (-2, 16), (-3, 12), (-5, 8), (-10, 4), (-20, 1), (-1e9, 0)]), \
        f'EV/sales {x:.1f}x ({"EV" if m.get("enterprise_value") else "market cap"} {ev/1e6:.0f}M, {m.get("price_date")}; revenue {how})'

def health_part(f):
    parts, why = [], []
    if f.get("fcf_ttm") is not None:
        if f["fcf_ttm"] >= 0: parts.append(6); why.append("FCF positive")
        else:
            ry = f.get("runway_years")
            parts.append(steps(ry or 0, [(3, 5), (1.5, 3), (0.75, 1), (0, 0)])); why.append(f"runway {ry:.1f}y" if ry is not None else "burning cash")
    if f.get("shares_yoy") is not None:
        parts.append(steps(-f["shares_yoy"], [(-0.03, 4), (-0.10, 2), (-0.25, 1), (-1e9, 0)])); why.append(f'shares {f["shares_yoy"]:+.0%} YoY')
    if not parts: return None, None, 0
    # only the inputs that exist count: cash 6 points, dilution 4
    return sum(parts), ", ".join(why) + ("" if f.get("fcf_ttm") is not None else "; cash flow not computable"), \
        6 * (f.get("fcf_ttm") is not None) + 4 * (f.get("shares_yoy") is not None)

def main(sector, tickers=None):
    d = config.data_dir(sector)
    D = json.load(open(f"{d}/discovered.json"))["companies"]
    rels = json.load(open(f"{d}/relationships.json"))["relationships"]
    commits = json.load(open(f"{d}/commitments.json")) if os.path.exists(f"{d}/commitments.json") else {}
    jf = os.path.join(config.ROOT, "research", "scores", "judgments.json")
    J = json.load(open(jf)) if os.path.exists(jf) else {}
    has_rel = {r["subject"] for r in rels if r["confidence"] == "high" and r["type"] in ("supplies", "purchases_from", "contract_with", "licenses_to")}
    want = {t.upper() for t in tickers} if tickers else None
    rows = []
    for c in D:
        cik = "cik:" + c["cik"]; t = (c.get("tickers") or [""])[0]
        if want is not None and t.upper() not in want: continue
        if want is None and cik not in has_rel: continue
        f, m, j = c.get("fundamentals") or {}, c.get("metrics") or {}, J.get(t, {})
        if j.get("commitments"):   # filed figures a research record adds (e.g. backlog reported only in a table)
            commits = dict(commits, **{cik: commits.get(cik, []) + j["commitments"]})
        parts = {}
        parts["commitments"] = commitments_part(cik, rels, commits, f)
        parts["growth"] = growth_part(f)
        parts["valuation"] = valuation_part(m, f)
        parts["health"] = health_part(f)
        for k in ("moat", "capacity"):
            v = j.get(k)
            parts[k] = (v["points"], v.get("why")) if v else (None, None)
        parts = {k: (v if len(v) == 3 else (v[0], v[1], WEIGHTS[k] if v[0] is not None else 0)) for k, v in parts.items()}
        score = sum(p for p, _, _ in parts.values() if p is not None)
        scored = sum(mx for p, _, mx in parts.values() if p is not None)
        rank = score + 0.5 * (100 - scored)   # missing inputs at half marks: neither rewarded nor penalised
        rows.append(dict(ticker=t, cik=c["cik"], name=c.get("name"), score=score, scored=scored, rank_score=rank, pct=score / scored if scored else 0,
                         parts={k: dict(points=p, max=mx if p is not None else WEIGHTS[k], why=w) for k, (p, w, mx) in parts.items()},
                         market_cap=m.get("market_cap"), market_cap_date=m.get("price_date"), market_source=m.get("market_source"),
                         public_float=m.get("public_float"), public_float_date=m.get("public_float_date"),
                         fundamentals=f, judged_by=j.get("by"), theme=j.get("theme")))
    rows.sort(key=lambda r: (-r["rank_score"], -r["scored"]))
    out = os.path.join(config.ROOT, "research", "scores")
    json.dump(dict(sector=sector, weights=WEIGHTS, companies=rows), open(f"{out}/{sector}.json", "w"), indent=1)
    with open(f"{out}/{sector}.md", "w") as fh:
        fh.write(f"# Research priority scores: {sector}\n\nGenerated by engine.scoring.score. A research priority, not a recommendation. "
                 "`-` = no input yet. Rank score counts missing points at half marks.\n\n"
                 "| # | Ticker | Rank score | Score | of | Moat 25 | Valuation 20 | Commitments 20 | Growth 15 | Health 10 | Capacity 10 | Market cap |\n|---|---|---|---|---|---|---|---|---|---|---|---|\n")
        for i, r in enumerate(rows, 1):
            p = lambda k: "-" if r["parts"][k]["points"] is None else str(r["parts"][k]["points"])
            mc = f'${r["market_cap"]/1e6:,.0f}M ({r["market_cap_date"]})' if r["market_cap"] else "not refreshed"
            fh.write(f'| {i} | {r["ticker"]} | {r["rank_score"]:.0f} | {r["score"]} | {r["scored"]} | {p("moat")} | {p("valuation")} | {p("commitments")} | {p("growth")} | {p("health")} | {p("capacity")} | {mc} |\n')
        fh.write("\n## Why\n\n")
        for r in rows:
            fh.write(f'**{r["ticker"]}** {r["name"]}: ' + "; ".join(f'{k} {v["points"]}/{v["max"]} ({v["why"]})' for k, v in r["parts"].items() if v["points"] is not None) + "\n\n")
    # compact copy for the page, with each company's commitments from the last 12 months
    import datetime
    from engine.discovery.sec_search import END
    since = (datetime.date.fromisoformat(END) - datetime.timedelta(days=365)).isoformat()
    keepf = ("revenue_ttm", "revenue_q", "revenue_q_end", "revenue_q_yoy", "revenue_ytd_yoy", "revenue_restated", "gross_margin_ttm",
             "net_income_ttm", "fcf_ttm", "runway_years", "shares_yoy", "rpo", "rpo_date", "rpo_to_revenue")
    site = [dict({k: r[k] for k in ("ticker", "name", "score", "scored", "rank_score", "market_cap", "market_cap_date", "market_source", "public_float",
                                    "public_float_date", "theme", "judged_by")},
                 cik="cik:" + r["cik"], user_rank=J.get(r["ticker"], {}).get("user_rank"),
                 parts=r["parts"], f={k: r["fundamentals"].get(k) for k in keepf}, run_rate=run_rate(r["fundamentals"])[0],
                 commits=[{k: c.get(k) for k in ("kind", "value_usd", "counterparty", "term_years", "mw", "date", "form", "url", "passage")}
                          for c in commits.get("cik:" + r["cik"], []) if c["date"] >= since][:5]) for r in rows]
    json.dump(dict(weights=WEIGHTS, generated=END, companies=site), open(os.path.join(config.sector_dir(sector), "site", "scores.json"), "w"), separators=(",", ":"))
    print(f"{len(rows)} companies scored -> research/scores/{sector}.md, site/scores.json", file=sys.stderr)
    return rows

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--sector", required=True)
    ap.add_argument("--tickers")
    a = ap.parse_args()
    main(a.sector, a.tickers.split(",") if a.tickers else None)
