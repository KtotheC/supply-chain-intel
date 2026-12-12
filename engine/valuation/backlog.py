"""Backlog screen: listed suppliers of the parts in our supply-chain maps whose order backlog is growing.

A starting point for finding possibly undervalued companies, not a recommendation. Research output, not investment advice.

Two steps:
  import  merge backlog extraction results (the backlog-extract workflow's JSON) into research/backlog/records.json.
          A company's record is replaced when it is imported again; the checker's trend and yoy_growth replace the
          extractor's when a check exists.
  build   join the records to the confirmed suppliers in the chains (engine.discovery.quality levels filing and company),
          add SEC fundamentals (revenue, margins, cash flow, dilution, public float) and market cap where a quote exists,
          screen each company, and write sectors/datacenter/site/backlog.json and research/backlog.md.

Evidence classes stay separate: backlog figures are "verified" (read from a filing), ratios and growth are "calculated",
guidance is "management_projection". Every unknown is None; nothing is estimated in its place.
Licensing: market cap and anything computed from it follow engine.ingestion.market_data.licensing (tagged "licensed",
dropped from the tracked file, kept in private/ with --private). Quote-site or typed market caps belong in
private/research/market_data/quotes.csv (read first, marked licensed); a public research/market_data/quotes.csv is not licensed.

Usage:
  python -m engine.valuation.backlog import <workflow-output.json> [more.json ...]
  python -m engine.valuation.backlog build [--private] [--provider csv|tiingo]
"""
import argparse, datetime, json, os, sys
from engine import config
from engine.ingestion.market_data import get as get_provider, licensing
from engine.valuation import fundamentals as F, metrics as M
from engine.scoring.score import stale_shares

SITE_SECTOR = "datacenter"
CRITERIA = dict(min_growth=0.15,          # backlog growth over about a year, from the checked extraction
                min_cover=0.5,            # backlog / TTM revenue, or the next-12-month share of it / TTM revenue
                max_shares_yoy=0.10,      # more new shares than this over a year is dilution
                jump_growth=2.0,          # growth above this (tripled or more) is suspected to be a data error or a deal
                stale_days=274,           # about 9 months: an older backlog date is stale
                float_stale_days=456,     # about 15 months: an older public float is not compared with a current backlog
                pair_days=(330, 400),     # a prior figure this many days before the headline counts as a year-on-year pair
                growth_tol=0.05)          # stated growth this far from the headline's own growth is a mismatch
NOTE_LEAD = "Research output, not investment advice."
NOTE = ("A starting point for further work: backlog is a company's own disclosure, extracted from SEC filings; a second pass "
        "checks some of the records (see the counts). A growing backlog does not make a company undervalued.")
# headline preference when dates tie: lower is better
MEASURE_RANK = dict(firm_backlog=0, funded_backlog=0, total_backlog=0, backlog=1, rpo=2, orders_on_hand=3, unfilled_orders=3)
FLAG_RISKS = ("acquisition_driven", "services_heavy", "cancellable", "customer_concentration", "going_concern")
CONFIRMED = ("filing", "company")

def records_path(): return os.path.join(config.ROOT, "research", "backlog", "records.json")
def site_path(): return os.path.join(config.sector_dir(SITE_SECTOR), "site", "backlog.json")
def report_path(): return os.path.join(config.ROOT, "research", "backlog.md")

def _cik(v):
    """A CIK as a plain digit string without leading zeros, or None."""
    try: return str(int(str(v).strip()))
    except (TypeError, ValueError): return None

def _date(s):
    try: return datetime.date.fromisoformat(str(s)[:10])
    except (TypeError, ValueError): return None

# ---------------------------------------------------------------- import
def company_record(c, check=None):
    """One record for records.json from an extractor company and its check (or None). The checker's trend and
    yoy_growth replace the extractor's; with no check the status is "unchecked"."""
    r = dict(cik=_cik(c.get("cik")) or str(c.get("cik")), name=c.get("name"), disclosed=c.get("disclosed"), trend=c.get("trend"),
             yoy_growth=c.get("yoy_growth"), yoy_basis=c.get("yoy_basis"), measures=c.get("measures") or [],
             book_to_bill=c.get("book_to_bill") or [], part_segment=c.get("part_segment"),
             part_segment_backlog=c.get("part_segment_backlog"), capacity_signals=c.get("capacity_signals") or [],
             risks=c.get("risks") or [], guidance=c.get("guidance") or [], summary=c.get("summary"), problems=c.get("problems"))
    if check:
        r["trend"], r["yoy_growth"] = check.get("trend"), check.get("yoy_growth")
        r["check"] = dict(status=check.get("status"), reason=check.get("reason"), corrections=check.get("corrections") or [],
                          missed=check.get("missed") or None)
    else:
        r["check"] = dict(status="unchecked", reason="no check ran", corrections=[], missed=None)
    return r

def import_run(run):
    """Records from one workflow output: {"batches": [{"extract": {"companies": [...]}, "check": {"checks": [...]}|null}]}."""
    out = []
    for b in run.get("batches") or []:
        checks = {_cik(k.get("cik")): k for k in ((b.get("check") or {}).get("checks") or [])}
        for c in (b.get("extract") or {}).get("companies") or []:
            out.append(company_record(c, checks.get(_cik(c.get("cik")))))
    return out

def load_records(path=None):
    p = path or records_path()
    if not os.path.exists(p): return dict(date=None, runs=[], companies=[])
    return licensing.read_json(p)          # the private/ copy when there is one (free text with market figures is withheld in the tracked file)

def import_files(files, path=None, today=None):
    """Merge run files into the records file: a company imported again replaces its old record, others are kept."""
    path = path or records_path()
    d = load_records(path)
    by = {_cik(c["cik"]): c for c in d["companies"]}
    runs = list(d.get("runs") or [])
    for f in files:
        with open(f) as fh: run = json.load(fh)
        for r in import_run(run): by[_cik(r["cik"])] = r
        if os.path.basename(f) not in runs: runs.append(os.path.basename(f))
    d = dict(date=(today or datetime.date.today()).isoformat(), runs=runs, companies=sorted(by.values(), key=lambda c: int(c["cik"]) if c["cik"].isdigit() else 0))
    licensing.write_split(path, d, indent=1)
    return d

# ---------------------------------------------------------------- confirmed suppliers
def confirmed_suppliers(chains=None, filing_index=None, resolve=None):
    """{cik: {"name", "tickers", "parts": [{chain, node_id, part, level}]}} for every non-dropped maker whose claim is confirmed
    (level filing or company), by the engine's rules (engine.discovery.quality). A maker with no SEC CIK is left out."""
    from engine.discovery import quality as Q, recursive as R
    resolve = resolve or (lambda m: R.resolve(dict(m)))
    chains = chains if chains is not None else Q.all_chains()
    out = {}
    for c in chains:
        idx = filing_index(c) if filing_index else Q.filing_index_for(c.get("sector"), c)
        nodes = {n["id"]: n.get("name") or n["id"] for n in c.get("nodes") or []}
        for m in c.get("makers") or []:
            if m.get("verdict") == "drop": continue
            lvl = Q.confidence(m, idx)["level"]
            if lvl not in CONFIRMED: continue
            cik = _cik(resolve(m).get("cik"))
            if not cik: continue
            e = out.setdefault(cik, dict(name=m.get("name"), tickers=[], parts=[]))
            for t in R._ticker_candidates(m.get("ticker")):
                if t not in e["tickers"]: e["tickers"].append(t)
            p = dict(chain=c["chain"], node_id=m.get("node_id"), part=nodes.get(m.get("node_id"), m.get("node_id")), level=lvl)
            if not any(x["chain"] == p["chain"] and x["node_id"] == p["node_id"] for x in e["parts"]): e["parts"].append(p)
    return out

# ---------------------------------------------------------------- SEC fundamentals
def sec_fundamentals(cik, fetch=None):
    """XBRL fundamentals plus the dated cover-page public float for a CIK; None when the SEC data cannot be read."""
    if fetch is None:
        from engine.ingestion.sec.http import fetch
    try:
        f = json.loads(fetch(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{int(cik):010d}.json")).get("facts") or {}
        fu = F.fundamentals(f)
    except Exception:
        return None
    pf = F._instants(f, "EntityPublicFloat", "USD", ns="dei")
    fu["public_float"], fu["public_float_date"] = (pf[-1]["val"], pf[-1]["end"]) if pf else (None, None)
    return fu

# ---------------------------------------------------------------- numbers
def headline(measures):
    """(measure or None, only_segments). The latest-dated measure with scope "total"; on equal dates firm/funded/total backlog
    before plain backlog before RPO before orders. With no total, the largest of the latest segment measures. Bookings and
    other measures are flows or unclear, so they are not used."""
    # a zero or negative figure ("not significant" RPO and the like) is not a backlog
    ok = [m for m in measures or [] if m.get("measure") in MEASURE_RANK and isinstance(m.get("value"), (int, float)) and m["value"] > 0 and _date(m.get("as_of"))]
    tot = [m for m in ok if str(m.get("scope") or "").strip().lower() == "total"]
    if tot:
        return min(tot, key=lambda m: (-_date(m["as_of"]).toordinal(), MEASURE_RANK[m["measure"]], -m["value"])), False
    if ok:
        last = max(_date(m["as_of"]) for m in ok)
        return max((m for m in ok if _date(m["as_of"]) == last), key=lambda m: m["value"]), True
    return None, False

def _div(a, b): return a / b if a is not None and b else None

_FLOW_MEASURES = ("bookings", "orders", "new_orders", "net_orders", "order_intake")

def book_to_bill_check(rec, tol=0.01):
    """(entries, problems): the book_to_bill entries of rec that may be a headline, and a sentence for each one dropped.
    Book-to-bill is bookings over revenue. An entry whose value equals (within tol) value / prior_value of a bookings or
    orders measure in the same record is bookings over the prior year's bookings (a growth ratio), not a book-to-bill."""
    ratios = [(m, m["value"] / m["prior_value"]) for m in rec.get("measures") or []
              if m.get("measure") in _FLOW_MEASURES and isinstance(m.get("value"), (int, float)) and isinstance(m.get("prior_value"), (int, float))
              and not isinstance(m.get("value"), bool) and m["prior_value"] > 0]
    keep, problems = [], []
    for b in rec.get("book_to_bill") or []:
        v = b.get("value")
        hit = next((m for m, r in ratios if isinstance(v, (int, float)) and abs(v - r) <= tol), None)
        if hit:
            problems.append(f"book-to-bill {v} (period {b.get('period')}) equals {hit['measure']} / prior-year {hit['measure']} "
                            f"({hit['value']:,.0f} / {hit['prior_value']:,.0f}), a growth ratio and not bookings over revenue; dropped")
        else: keep.append(b)
    return keep, problems

def headline_growth(hm, crit=CRITERIA):
    """Growth of the headline measure over about a year from its own prior figure: value / prior_value - 1. None when the
    headline has no prior figure about 330 to 400 days earlier, or a prior of zero or less."""
    if not hm: return None
    a, b, pv = _date(hm.get("as_of")), _date(hm.get("prior_as_of")), hm.get("prior_value")
    if not (a and b and pv and pv > 0 and hm.get("value") is not None): return None
    lo, hi = crit["pair_days"]
    return hm["value"] / pv - 1 if lo <= (a - b).days <= hi else None

def analyse(rec, supplier, fu, quote, today, provider_licensed=True):
    """One company's entry for backlog.json (before the screen)."""
    hm, seg_only = headline(rec.get("measures"))
    fu = fu or {}
    flags = []
    kinds = {r.get("kind") for r in rec.get("risks") or []}
    flags += [k for k in FLAG_RISKS if k in kinds]
    c = dict(cik=_cik(rec["cik"]), name=rec.get("name") or supplier.get("name"), tickers=list(supplier.get("tickers") or []), parts=supplier.get("parts") or [])
    c["backlog"] = hm and dict(measure=hm["measure"], scope=hm.get("scope"), value=hm["value"], currency=hm.get("currency"), as_of=hm["as_of"],
                               url=hm.get("url"), quote=hm.get("quote"))
    # growth is tied to the headline's own prior figure when it has one; the extractor's figure is kept as yoy_stated
    stated, hg, trend = rec.get("yoy_growth"), headline_growth(hm), rec.get("trend")
    growth, basis = stated, rec.get("yoy_basis")
    if hg is not None:
        growth, basis = hg, f"headline {hm['measure'].replace('_', ' ')}, {hm.get('scope')}: {hm['prior_as_of']} to {hm['as_of']} (value / prior value - 1)"
        if (stated is not None and abs(stated - hg) > CRITERIA["growth_tol"]) or (hg <= 0 and trend == "growing"): flags.append("growth_basis_mismatch")
    elif hm and stated is not None:
        # the headline has no year-apart figure of its own, so the stated growth rests on another measure or date pair
        flags.append("growth_other_measure")
    c.update(trend=trend, yoy_growth=growth, yoy_basis=basis, yoy_stated=stated)
    usd = bool(hm) and str(hm.get("currency") or "").upper() == "USD"
    if hm and not usd: flags.append("non_usd")
    # ratios to whole-company revenue only make sense for a company-total backlog
    total = bool(hm) and not seg_only
    rev = fu.get("revenue_ttm")
    c["backlog_to_revenue"] = _div(hm["value"], rev) if usd and total else None
    share = hm.get("next12m_share") if hm else None
    c["next12m_coverage"] = _div(hm["value"] * share, rev) if usd and total and share is not None else None
    btbs, btb_problems = book_to_bill_check(rec)
    btb = next((b for b in btbs if b.get("value") is not None), None)
    c["book_to_bill"] = btb and dict(value=btb["value"], period=btb.get("period"), url=btb.get("url"))
    if btb_problems: c["check_problems"] = btb_problems
    for k in ("revenue_ttm", "revenue_ttm_end", "revenue_growth_ttm", "gross_margin_ttm", "fcf_ttm"): c[k] = fu.get(k)
    c["shares_yoy"], c["shares_basis"], c["split"] = share_change(fu)
    c["public_float"], c["public_float_date"] = fu.get("public_float"), fu.get("public_float_date")
    fd = _date(c["public_float_date"])
    float_old = bool(fd) and (today - fd).days > CRITERIA["float_stale_days"]
    if float_old and c["public_float"] is not None: flags.append("stale_float")
    c["backlog_to_float"] = _div(hm["value"], c["public_float"]) if usd and total and not float_old else None
    if (c["shares_yoy"] or 0) > CRITERIA["max_shares_yoy"]: flags.append("dilution")
    if (growth or 0) > CRITERIA["jump_growth"]: flags.append("jump_suspect")
    asof, tdy = _date(hm and hm["as_of"]), today
    if asof and (tdy - asof).days > CRITERIA["stale_days"]: flags.append("stale")
    status = (rec.get("check") or {}).get("status") or "unchecked"
    if status == "unchecked": flags.append("unchecked")
    # market cap: from the quote and the filed share count, or the figure a quote row gives; never from the public float
    c.update(market_cap=None, market_cap_date=None, market_cap_source=None, backlog_to_market_cap=None)
    if quote:
        mm = M.metrics(dict(shares=dict(val=fu.get("shares"), end=fu.get("shares_date")) if fu.get("shares") else None), quote)
        if mm["market_cap"] is not None:
            c["market_cap"], c["market_cap_date"] = mm["market_cap"], quote.get("date")
            c["market_cap_source"] = (mm["market_source"] or "quote") + (f"; price x {int(fu['shares']):,} shares at {fu['shares_date']}" if quote.get("price") is not None and fu.get("shares") else "")
            c["backlog_to_market_cap"] = _div(hm["value"], mm["market_cap"]) if usd and total else None
            if quote.get("licensed", provider_licensed):
                licensing.tag(c, ("market_cap", "market_cap_date", "market_cap_source", "backlog_to_market_cap"))
    c.update(capacity_signals=rec.get("capacity_signals") or [], risks=rec.get("risks") or [], flags=sorted(set(flags)),
             check_status=status, check_note=(rec.get("check") or {}).get("reason"), summary=rec.get("summary"),
             measures=rec.get("measures") or [], guidance=rec.get("guidance") or [], _disclosed=rec.get("disclosed"))
    return c

def split_text(sp):
    """'3-for-1 stock split on 2026-04-02', '1-for-10 reverse stock split'."""
    r = sp["ratio"]; x = r if r >= 1 else 1 / r
    x = round(x) if abs(x - round(x)) < 0.02 else round(x, 2)
    t = f"{x:g}-for-1 stock split" if r >= 1 else f"1-for-{x:g} reverse stock split"
    return t + (f" on {sp['date']}" if sp.get("date") else "")

def share_change(fu):
    """(change, basis, split) for the dilution test. The cover-page share count change over a year, with a stock split
    in between taken out; when that count is missing or more than 300 days older than the latest reported period
    (some filers stopped tagging it years ago), the change in weighted average shares, latest period over a year
    earlier, as the latest filing restates them. (None, None, None) when neither is known."""
    if fu.get("shares_yoy") is not None and not stale_shares(fu):
        sp = fu.get("split")
        return fu["shares_yoy"], "cover-page share counts" + (f", adjusted for a {split_text(sp)}" if sp else ""), sp
    if fu.get("shares_yoy_weighted") is not None:
        return fu["shares_yoy_weighted"], "weighted average shares, latest period against a year earlier, as restated in the latest filing", None
    return None, None, None

def _pct(x): return "n/a" if x is None else f"{100 * x:.0f}%"
def _x(x): return "n/a" if x is None else f"{x:.2f}x"
def _money(v):
    if v is None: return "n/a"
    for u, s in ((1e9, "B"), (1e6, "M"), (1e3, "K")):
        if abs(v) >= u: return f"{v / u:.1f}{s}"
    return f"{v:.0f}"

def screen(c, crit=CRITERIA):
    """(pass|watch|fail, reasons) for an analysed company, in plain sentences."""
    fl, why = set(c["flags"]), []
    if c["check_status"] == "rejected":
        return "fail", [f"The checker rejected the extracted figures{': ' + c['check_note'] if c.get('check_note') else ''}."]
    if c.get("_disclosed") == "no" or c["trend"] == "not_disclosed":
        return "fail", ["The company does not disclose a usable backlog figure."]
    if c["trend"] != "growing":
        return "fail", [f"Backlog trend is {c['trend'] or 'unknown'}, not growing."]
    g, miss = c["yoy_growth"], []
    if c.get("_disclosed") != "yes": miss.append("It is unclear whether the company discloses backlog.")
    if c["backlog"] is None: miss.append("No dated backlog measure was extracted.")
    if g is None: miss.append("No like-for-like growth figure exists.")
    elif g < crit["min_growth"]: miss.append(f"Backlog grew {_pct(g)} over the year, below the {_pct(crit['min_growth'])} bar.")
    else: why.append(f"Backlog grew {_pct(g)} over the year.")
    cover = [x for x in (c["backlog_to_revenue"], c["next12m_coverage"]) if x is not None]
    if "non_usd" in fl: miss.append("Backlog is not in US dollars, so no ratio to revenue was computed.")
    elif c["backlog"] is not None and str(c["backlog"].get("scope") or "").strip().lower() != "total": miss.append("Only a segment backlog is disclosed, so no ratio to company revenue was computed.")
    elif not cover: miss.append("Backlog cover of revenue is unknown (no revenue from SEC data).")
    elif max(cover) < crit["min_cover"]: miss.append(f"Backlog covers only {_x(max(cover))} of trailing revenue, below {crit['min_cover']}x.")
    else: why.append(f"Backlog is {_x(max(cover))} of trailing twelve-month revenue.")
    texts = dict(going_concern="The company has a going-concern warning.", jump_suspect="Growth above 200% is more likely a data error or a deal than organic demand.",
                 acquisition_driven="Part of the growth may come from an acquisition.", services_heavy="Much of the backlog is long-dated services, not parts.",
                 growth_basis_mismatch="The growth the extractor stated does not match the headline backlog's own year-on-year change, or the headline backlog fell while the trend says growing.",
                 growth_other_measure="The headline backlog has no figure from a year earlier, so the growth shown is measured on another figure or period; check it before relying on it.",
                 unchecked="No second-pass check ran on these figures.", stale="The backlog date is more than nine months old.")
    for k in ("going_concern", "jump_suspect", "growth_basis_mismatch", "growth_other_measure", "acquisition_driven", "services_heavy", "unchecked", "stale"):
        if k in fl: miss.append(texts[k])
    b = c["backlog"]
    if b and str(b.get("scope") or "").strip().lower() != "total": miss.append(f"Only a segment backlog ({b['scope']}) is disclosed, not a company total.")
    if "stale_float" in fl: why.append("The public float is more than 15 months old, so no backlog-to-float ratio is shown.")
    if "dilution" in fl: why.append(f"Shares outstanding rose {_pct(c['shares_yoy'])} in a year (dilution).")
    if c.get("split"): why.append(f"A {split_text(c['split'])} is not dilution: adjusted for it, shares changed {_pct(c['shares_yoy'])} in a year.")
    if "cancellable" in fl: why.append("Orders may be rescheduled or cancelled.")
    if "customer_concentration" in fl: why.append("A few customers make up much of the business.")
    return ("watch", miss + why) if miss else ("pass", why)

# ---------------------------------------------------------------- build
def build(records=None, suppliers=None, provider=None, fetch=None, today=None, quotes=None):
    """The backlog.json object (full, with licensed values tagged) and the list of confirmed suppliers with no record."""
    today = today or datetime.date.today()
    rd = records if records is not None else load_records()
    suppliers = suppliers if suppliers is not None else confirmed_suppliers()
    prov = provider or get_provider("csv")
    comps, skipped = [], []
    by = {_cik(c["cik"]): c for c in rd["companies"]}
    tk = sorted({t for c in by if c in suppliers for t in suppliers[c]["tickers"]})
    quotes = quotes if quotes is not None else (prov.quotes(tk) if tk else {})
    for cik, rec in by.items():
        sup = suppliers.get(cik)
        if not sup: skipped.append(rec); continue
        fu = sec_fundamentals(cik, fetch)
        q = next((quotes[t] for t in sup["tickers"] if t in quotes), None)
        c = analyse(rec, sup, fu, q, today, prov.licensed)
        c["screen"], c["screen_reasons"] = screen(c)
        c.pop("_disclosed", None)
        comps.append(c)
    order = dict(zip(("pass", "watch", "fail"), range(3)))
    comps.sort(key=lambda c: (order[c["screen"]], -(c["yoy_growth"] or -9), c["name"] or ""))
    counts = {k: sum(1 for c in comps if c["screen"] == k) for k in order}
    nchk = sum(1 for c in comps if c["check_status"] != "unchecked")
    note = f"{NOTE_LEAD} {nchk} of {len(comps)} records had a second-pass check. {NOTE}"
    out = dict(generated=today.isoformat(), note=note, criteria=dict(CRITERIA), counts=counts, records_date=rd.get("date"), companies=comps)
    missing = sorted((dict(cik=k, name=v["name"]) for k, v in suppliers.items() if k not in by), key=lambda x: x["name"] or "")
    return out, missing, skipped

def render(d, missing, skipped):
    """The readable report research/backlog.md. d may be the public view: market fields are then simply absent."""
    cr, n = d["criteria"], d["counts"]
    L = ["# Backlog screen", "", f"Generated {d['generated']} from backlog records dated {d.get('records_date') or 'n/a'}.", "",
         f"**{NOTE_LEAD}** " + d["note"].removeprefix(NOTE_LEAD).lstrip(), "",
         "## What this is", "",
         "A list of listed companies that our supply-chain maps confirm as makers or suppliers of a part (confidence level filing or company), "
         "whose order backlog (or remaining performance obligations) is growing. Backlog is revenue a company has contracted but not yet "
         "recognised. A backlog that grows faster than the share price may point to a company the market has not yet noticed, which is why this is a "
         "starting point for further work and nothing more. Backlog figures are extracted from SEC filings (verified, with the filing sentence quoted); "
         f"a second pass checks some of them ({sum(1 for c in d['companies'] if c['check_status'] != 'unchecked')} of {len(d['companies'])} records here). "
         "Growth and ratios are calculated from them; management guidance is a projection.", "",
         "## Criteria", "",
         f"- **pass**: confirmed supplier, check not rejected, backlog disclosed and growing, growth of at least {_pct(cr['min_growth'])}, "
         f"backlog (or the part due within 12 months) at least {cr['min_cover']}x trailing twelve-month revenue, and none of: going concern, "
         f"growth above {_pct(cr['jump_growth'])} (suspect), stated growth that disagrees with the headline backlog, acquisition-driven or services-heavy backlog, no check, a backlog date older than nine months, "
         "or only a segment backlog.",
         "- **watch**: backlog growing, but misses one of the above.",
         "- **fail**: not disclosed, not growing, or rejected by the checker.", "",
         f"Counts: {n['pass']} pass, {n['watch']} watch, {n['fail']} fail.", ""]
    def line(c):
        b = c["backlog"]
        s = [f"### {c['name']} ({', '.join(c['tickers']) or 'no ticker'}, CIK {c['cik']})", ""]
        s.append("Parts: " + "; ".join(f"{p['part'].split(' (')[0]} [{p['chain']}, {p['level']}]" for p in c["parts"]))
        if b:
            s.append(f"- Backlog: {b['measure'].replace('_', ' ')}, {b['scope']}: {b['currency']} {_money(b['value'])} as of {b['as_of']} ([filing]({b['url']})). \"{(b.get('quote') or '')[:200]}\"")
        s.append(f"- Growth: {_pct(c['yoy_growth'])} (calculated; {c['yoy_basis'] or 'basis not stated'}); trend {c['trend']}; check {c['check_status']}")
        s.append(f"- Backlog / trailing revenue: {_x(c['backlog_to_revenue'])}; next-12-month cover: {_x(c['next12m_coverage'])}; revenue TTM {_money(c['revenue_ttm'])} to {c['revenue_ttm_end'] or 'n/a'}, "
                 f"growth {_pct(c['revenue_growth_ttm'])}, gross margin {_pct(c['gross_margin_ttm'])}, free cash flow {_money(c['fcf_ttm'])}, shares {_pct(c['shares_yoy'])} y/y"
                 + (f" ({c['shares_basis']})" if c.get("shares_basis") else ""))
        s.append(f"- Public float {_money(c['public_float'])} as of {c['public_float_date'] or 'n/a'} (SEC cover page, not market cap); backlog / float {_x(c['backlog_to_float'])}")
        if c.get("market_cap") is not None:
            s.append(f"- Market cap {_money(c['market_cap'])} on {c['market_cap_date']} ({c['market_cap_source']}); backlog / market cap {_x(c['backlog_to_market_cap'])}")
        elif c.get("withheld"): s.append("- Market cap: withheld (price data private)")
        else: s.append("- Market cap: not available (no quote)")
        s.append(f"- Flags: {', '.join(c['flags']) or 'none'}")
        s += [f"- Check problem: {x}" for x in c.get("check_problems") or []]
        s += [f"- {r}" for r in c["screen_reasons"]]
        s += ["", c["summary"] or "", ""]
        return s
    for k, title in (("pass", "Pass"), ("watch", "Watch")):
        cs = [c for c in d["companies"] if c["screen"] == k]
        L += [f"## {title} ({len(cs)})", ""] + ([x for c in cs for x in line(c)] if cs else ["None.", ""])
    fails = [c for c in d["companies"] if c["screen"] == "fail"]
    L += [f"## Fail ({len(fails)})", ""] + [f"- {c['name']} ({', '.join(c['tickers']) or 'no ticker'}): {c['screen_reasons'][0]}" for c in fails] + [""]
    L += ["## What is missing", "",
          f"- {len(missing)} confirmed suppliers have no backlog record yet" + (": " + ", ".join(m["name"] or m["cik"] for m in missing[:60]) + (" and more" if len(missing) > 60 else "") if missing else "") + ".",
          f"- {len(skipped)} records are for companies that are not confirmed suppliers in our maps, so they are left out" + (": " + ", ".join(s["name"] or s["cik"] for s in skipped[:30]) if skipped else "") + ".",
          "- Market cap is shown only where a quote exists (a licensed provider, or a typed quote in private/research/market_data/quotes.csv); licensed and quote-site prices are never written to tracked files.",
          "- Companies filing in IFRS or in another currency have no ratios; backlog dates older than nine months are flagged stale.", "",
          "## Not investment advice", "",
          "This page is research output. It does not recommend buying or selling anything. Backlog can be cancelled, rescheduled or inflated by "
          "acquisitions, and a company can be cheap for good reasons.", ""]
    return "\n".join(L)

def run_build(private=False, provider="csv", today=None, **kw):
    """Write the site file and the report: the tracked copies get the public view (licensed values withheld), the
    private/ twins the full data (the report's twin shows the market cap and backlog / market cap where a quote exists)."""
    d, missing, skipped = build(provider=get_provider(provider), today=today, **kw)
    tw = licensing.write_json(site_path(), d, private=private)
    pub = licensing.public_copy(d)            # the same public copy write_json wrote
    licensing.write_text_split(report_path(), render(d, missing, skipped), render(pub, missing, skipped))
    return d, missing, skipped, tw

def main(argv=None):
    ap = argparse.ArgumentParser(prog="engine.valuation.backlog", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("import"); a.add_argument("files", nargs="+")
    b = sub.add_parser("build"); b.add_argument("--private", action="store_true"); b.add_argument("--provider", default="csv", choices=["csv", "tiingo"])
    o = ap.parse_args(argv)
    if o.cmd == "import":
        d = import_files(o.files)
        print(f"{len(d['companies'])} companies in {records_path()} (runs: {', '.join(d['runs'])})")
    else:
        d, missing, skipped, tw = run_build(private=o.private, provider=o.provider)
        print(f"{d['counts']} -> {site_path()}, {report_path()}" + (f", {tw}" if tw else ""))
        print(f"{len(missing)} confirmed suppliers without a record; {len(skipped)} records not confirmed suppliers")

if __name__ == "__main__":
    main()
