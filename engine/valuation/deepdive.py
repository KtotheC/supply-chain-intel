"""Deep dives on shortlisted backlog suppliers.

A deep dive re-checks a company's backlog in its filings, says how much of the business is the mapped part, collects
capacity evidence, builds fundamentals from XBRL, and takes a dated valuation snapshot; an independent reviewer then
tries to refute it. This module imports those results (workflow output) and writes:

  research/backlog/deep-dives.json   public view: everything except the valuation snapshot and verdict
  research/backlog/deep-dives.md     the same as a readable report
  private/research/backlog/...       full copies with the valuation (prices and market caps come from third-party sites,
                                     so they are licensed and never go into a tracked file)

Text a researcher wrote in a public field that mentions market values (share price, market cap, EV, a price multiple)
is withheld from the public copy rather than trusted to be clean.

  python -m engine.valuation.deepdive import <result.json> [...] [--date YYYY-MM-DD]
  python -m engine.valuation.deepdive report
  python -m engine.valuation.deepdive listing     # SEC listing status of each company; a delisted one is marked and fails
  python -m engine.valuation.deepdive refresh     # screen, flags and share change from backlog.json, then listing

Research output, not investment advice."""
import argparse, copy, datetime, json, os, re
from engine import config
from engine.ingestion.market_data import licensing as L

VIEWS = ("looks_undervalued", "fair", "looks_expensive", "cannot_tell")
VIEW_TEXT = dict(looks_undervalued="looks undervalued", fair="fairly valued", looks_expensive="looks expensive", cannot_tell="cannot tell")
WITHHELD = "Withheld from the public copy: this text mentions market values (price data is private)."
MARKET = re.compile(
    r"market\s*cap|market\s+value\s+of|capitali[sz]ation|enterprise\s+value|\bEV\b|\bEV/|P/E|price[- /]to[- ]|"
    r"share\s+price|stock\s+price|per\s+share|trades?\s+(?:at|near|around)|trading\s+at|\d\s*x\s+(?:sales|earnings)|"
    r"\bmultiples\b|(?:trading|valuation|earnings|sales)\s+multiple|valuation(?!\s+allowance)|undervalued|overvalued|cheap|expensive|"
    r"\$\s?\d[\d,.]*\s*(?:/|a|per)\s*share|"
    # a dollar figure near words that only describe the share price (a high, a close, a quote, the stock moving)
    r"\b(?:stock|quote[sd]?|closing|closed|close\s+(?:of|price|at)|52-week|all-time\s+high|traded|intraday)\b[^.\"]{0,80}\$\s?\d|"
    r"\$\s?\d[\d.,]*\s*(?:[bmk]n?|billion|million)?\s*(?:cap\b|market\s+value|close\b)|"
    # how the shares moved or are rated, even without a dollar figure
    r"52-week|\b(?:premium|discount|rich|full)\s+(?:multiple|valuation|rating)|multiple\s+(?:expansion|compression)|re-?rat(?:ed|ing)|"
    r"\bstock\s+(?:has\s+|is\s+)?(?:about\s+|roughly\s+|nearly\s+|more\s+than\s+|extremely\s+|very\s+)?(?:fell|fall|rose|rise|dropped|jumped|slid|declined|rallied|gained|lost|doubled|tripled|halved|volatile|near|down|up)\b|"
    r"(?:off|near|below|from)\s+its\s+(?:52-week\s+|all-time\s+|recent\s+)?highs?\b|(?:discount|premium)\s+to\s+(?:its\s+)?peers|"
    # quote and data sites: what they report is market data
    r"benzinga|investing\.com|yahoo|marketwatch|stockanalysis|macrotrends|zacks|morningstar|motley\s*fool|fool\.com|tickeron|finviz|"
    r"seeking\s*alpha|trefis|\bmsn\b|cnbc|google\s+finance|6ix|marketscreener|simply\s*wall|companiesmarketcap|nasdaq\.com|quiver|macroaxis|aaii",
    re.I)
VAL_FIELD = re.compile(r"valuation|price|market|(?:^|[._ ])ev(?:[._ ]|$)|ev_to|pe_(?:ttm|forward)|p/e|multiple|peer|verdict|_view\b", re.I)


def path(): return os.path.join(config.ROOT, "research", "backlog", "deep-dives.json")
def report_path(): return os.path.join(config.ROOT, "research", "backlog", "deep-dives.md")


SEC = re.compile(r"^https?://(?:www\.|efts\.|data\.)?sec\.gov/", re.I)


def _scrub(d, keys):
    """Withhold each string field of d named in keys that mentions market values (tagged licensed, public text swapped in).
    A quote copied from an SEC filing is public record and stays (an offering price in a prospectus is not market data)."""
    if not isinstance(d, dict): return d
    for k in keys:
        if k == "quote" and SEC.match(str(d.get("url") or "")): continue
        if isinstance(d.get(k), str) and MARKET.search(d[k]):
            L.tag(d, [k]); d[k + "_public"] = WITHHELD
    return d


def _scrub_list(items, keys):
    for x in items or []: _scrub(x, keys)
    return items or []


# fields that hold identifiers, dates, URLs or enum values, never free text
_IDS = {"url", "prior_url", "ticker", "name", "cik", "date", "as_of", "prior_as_of", "measure", "scope", "kind", "class", "relevance",
        "status", "chain", "node_id", "part", "level", "screen", "valuation_view", "corrected_view", "verdict_holds", "field"}


def _sweep(x):
    """Every free-text field of the public part of an entry: withhold text that mentions market values (an SEC quote stays),
    and drop such strings from plain lists. Returns how many were withheld or dropped."""
    n = 0
    if isinstance(x, dict):
        for k in list(x):
            if k in ("valuation", "licensed") or k.endswith("_public") or k in _IDS: continue
            v = x[k]
            if isinstance(v, str):
                if k == "quote" and SEC.match(str(x.get("url") or "")): continue
                if MARKET.search(v) and v != WITHHELD:
                    L.tag(x, [k]); x[k + "_public"] = WITHHELD; n += 1
            elif isinstance(v, list) and v and all(isinstance(s, str) for s in v):
                keep = [s for s in v if not MARKET.search(s)]
                if len(keep) != len(v): n += len(v) - len(keep); L.tag(x, [k]); x[k + "_public"] = keep   # full list stays private
            else:
                n += _sweep(v)
    elif isinstance(x, list):
        for v in x: n += _sweep(v)
    return n


def _status(rv):
    if not rv: return "not_reviewed"
    return "confirmed" if rv.get("backlog_ok") and rv.get("relevance_ok") and rv.get("fundamentals_ok", True) else "corrected"


def entry(res, job=None, date=None):
    """One company's deep-dive record from a workflow result {ticker, dive, review}; job is its jobs.json entry (mapped parts)."""
    d, rv = copy.deepcopy(res.get("dive") or {}), copy.deepcopy(res.get("review") or {})
    t = res.get("ticker") or d.get("ticker")
    se = (job or {}).get("screen_entry") or {}
    corr = rv.get("corrections") or []
    val_corr = [c for c in corr if VAL_FIELD.search(str(c.get("field") or ""))]
    other_corr = [c for c in corr if c not in val_corr]
    review = dict(status=_status(rv), backlog_ok=rv.get("backlog_ok"), backlog_issue=rv.get("backlog_issue") or "",
                  relevance_ok=rv.get("relevance_ok"), relevance_issue=rv.get("relevance_issue") or "",
                  fundamentals_ok=rv.get("fundamentals_ok"), fundamentals_issue=rv.get("fundamentals_issue") or "",
                  corrections=_scrub_list(other_corr, ("was", "should_be", "quote")),
                  missed_risks=list(rv.get("missed_risks") or []),
                  notes=rv.get("notes") or "")
    _scrub(review, ("backlog_issue", "relevance_issue", "fundamentals_issue", "notes"))
    view = d.get("valuation_view") if d.get("valuation_view") in VIEWS else "cannot_tell"
    final = rv.get("corrected_view") if rv.get("corrected_view") in VIEWS else view
    valuation = dict(d.get("valuation") or {}, view=view, reasoning=d.get("valuation_reasoning") or "",
                     review=dict(valuation_ok=rv.get("valuation_ok"), valuation_issue=rv.get("valuation_issue") or "",
                                 price=rv.get("reviewer_price"), price_date=rv.get("reviewer_price_date"), price_source=rv.get("reviewer_price_source") or "",
                                 verdict_holds=rv.get("verdict_holds"), corrected_view=rv.get("corrected_view"), corrections=val_corr),
                     final_view=final)
    e = dict(ticker=t, name=d.get("name") or se.get("name") or t, cik=str(d.get("cik") or se.get("cik") or ""), date=date,
             parts=se.get("parts") or [], screen=se.get("screen"), screen_flags=se.get("flags") or [],
             backlog_check=_scrub(d.get("backlog_check") or {}, ("corrections", "growth_basis", "acquisition_effect")),
             part_relevance=_scrub(d.get("part_relevance") or {}, ("summary", "segment")),
             capacity=_scrub(d.get("capacity") or {}, ("bottleneck_view",)),
             fundamentals=_scrub(d.get("fundamentals") or {}, ("notes", "split_or_dilution_note")),
             risks=_scrub_list(d.get("risks"), ("text", "quote")),
             thesis=d.get("thesis") or "", open_questions=list(d.get("open_questions") or []),
             review=review, valuation=valuation)
    e["withheld_count"] = _sweep(e)
    return L.tag(e, ["valuation"])


def load(p=None):
    """The full (private when present) deep-dive file: {generated, note, companies}."""
    p = p or path()
    for q in (L.private_twin(p, create=False), p):
        if os.path.exists(q):
            with open(q) as fh: return json.load(fh)
    return dict(generated=None, note="", companies=[])


NOTE = ("Deep dives on shortlisted suppliers with growing backlogs: backlog re-checked in filings, the part's share of the business, "
        "capacity evidence, fundamentals from XBRL, and an independent reviewer's corrections. Valuation snapshots use third-party "
        "prices and stay in the private copy. Research output, not investment advice.")


def import_results(results, jobs=None, date=None, p=None, private=True):
    """Merge workflow results ({ticker, dive, review} lists) into the deep-dive file, newest per ticker. Returns the data."""
    date = date or datetime.date.today().isoformat()
    data = load(p)
    have = {c["ticker"]: c for c in data.get("companies") or []}
    for r in results:
        if not r or not r.get("dive"): continue
        e = entry(r, (jobs or {}).get(r.get("ticker")), date)
        have[e["ticker"]] = e
    data = dict(generated=date, note=NOTE, companies=sorted(have.values(), key=lambda c: c["ticker"]))
    write(data, p, private)
    return data


def write(data, p=None, private=True):
    p = p or path()
    L.write_json(p, data, private=private)
    L.write_text(report_path() if p == path() else os.path.splitext(p)[0] + ".md", L.redact_text(render(L.public_copy(data))))     # the same public copy as the json
    if private:
        L.write_text(L.private_twin(report_path() if p == path() else os.path.splitext(p)[0] + ".md"), render(data))


def mark_listing(data, ident=None, on=None):
    """Each deep dive with its SEC identity (identity.compact_record: the equity class's listing_status, the issuer's
    reporting_status, the securities and the equity_ticker; verified: SEC's ticker file, cover pages and the filings that
    change them; D1). A company with an eligibility reason (not reporting, reports not current, equity delisted, pending,
    unresolved or not listed) gets screen "fail", with those reasons (backlog.eligibility texts) first in screen_reasons,
    as the backlog screen gives them. Other companies keep the screen they were imported with."""
    from engine.ingestion.sec import identity as ID
    from engine.valuation import backlog as B
    ident = ident or ID.default()
    data = copy.deepcopy(data)
    for c in data.get("companies") or []:
        if not c.get("cik"): continue
        try: rec = ident.record(c["cik"], on)
        except ID.IdentityUnavailable: continue
        x = ID.compact_record(rec)
        if x["listing_status"] is None: continue
        c.update(x)
        el = [e["text"] for e in B.eligibility(c)]
        c["eligibility"] = [e["code"] for e in B.eligibility(c)]
        if el:
            c["screen"] = "fail"
            c["screen_reasons"] = el + [r for r in c.get("screen_reasons") or [] if r not in el]
    return data


SHARE_FIELDS = ("shares_yoy", "shares_basis", "split", "shares_from", "shares_from_date", "shares_from_accn",
                "shares_to", "shares_to_date", "shares_to_accn")


def backlog_record(c, rows):
    """The backlog.json company a deep dive is about: same CIK, else (no CIK) the same ticker in its tickers."""
    from engine.valuation import backlog as B
    k = B._cik(c.get("cik"))
    if k:
        return next((r for r in rows if B._cik(r.get("cik")) == k), None)
    t = c.get("ticker")
    return next((r for r in rows if t and t in (r.get("tickers") or [])), None) if t else None


def sync_backlog(data, backlog=None):
    """Each deep dive's screen, screen_flags and share change from its backlog.json record (default: the full copy of the
    site file), so the dilution flag and sentence have one definition (backlog.share_change, from
    engine.scoring.score.share_dilution: cover-page shares outstanding over about a year, split-adjusted; calculated):
    shares_yoy, shares_basis, split, shares_from/_date/_accn, shares_to/_date/_accn and shares_note (backlog.share_text).
    A deep dive with no backlog record keeps what it has. Returns (data, tickers not found)."""
    from engine.valuation import backlog as B
    if backlog is None: backlog = L.read_json(B.site_path()) or {}
    rows = backlog.get("companies") or []
    data, missing = copy.deepcopy(data), []
    for c in data.get("companies") or []:
        r = backlog_record(c, rows)
        if r is None: missing.append(c.get("ticker")); continue
        c["screen"], c["screen_flags"] = r.get("screen"), sorted(r.get("flags") or [])
        for k in SHARE_FIELDS: c[k] = r.get(k)
        c["shares_note"] = B.share_text(r)
    return data, missing


def listing_line(c):
    """'Not an investable equity: reporting: terminated 2026-07-29 (15-12G ...); equity: delisted 2026-07-16 (25-NSE ...);
    screen fail.' for a company with an eligibility reason, else None."""
    from engine.ingestion.sec import identity as ID
    if not ID.eligibility(c.get("reporting_status"), c.get("listing_status"), c.get("equity_reason")): return None
    note = ID.identity_note(c.get("reporting_status"), c.get("listing_status"), c.get("equity_reason"))
    return f"Not an investable equity: {note}; screen {c.get('screen') or 'n/a'}." if note else None


def label(c):
    """'Park (PKE)' for an investable equity; 'Chart (not an investable equity; formerly GTLS)' for one with an eligibility
    reason, so a symbol that is not the company's verified equity is never shown as its ticker."""
    if listing_line(c):
        return f"{c['name']} (not an investable equity; formerly {c['ticker']})" if c.get("ticker") else f"{c['name']} (not an investable equity)"
    return f"{c['name']} ({c['ticker']})"


def _m(v):
    if not isinstance(v, (int, float)): return "n/a"
    a, s = abs(v), "-" if v < 0 else ""
    for d, u in ((1e12, "T"), (1e9, "B"), (1e6, "M"), (1e3, "K")):
        if a >= d: return f"{s}${a / d:.1f}{u}"
    return f"{s}${a:.0f}"


def _p(v): return "n/a" if not isinstance(v, (int, float)) else f"{100 * v:+.0f}%"
def _x(v): return "n/a" if not isinstance(v, (int, float)) else f"{v:.1f}x"
def _t(d, k): return d.get(k + "_public") if k in (d.get("licensed") or []) and k + "_public" in d else (d.get(k) or "")


def render(data):
    """Markdown report. Given the public view it has no valuation; given the full data it adds the snapshot and verdict."""
    cs = data.get("companies") or []
    full = any(isinstance(c.get("valuation"), dict) for c in cs)
    out = ["# Deep dives: suppliers with growing backlogs", "", f"Generated {data.get('generated') or 'n/a'}. {data.get('note') or ''}", ""]
    if not full: out += ["This is the public copy: valuation snapshots and verdicts are in the private copy only.", ""]
    hdr = "| Company | Backlog (as of) | Growth | Part relevance | Review |" + (" Verdict (after review) |" if full else "")
    out += [hdr, "|" + "---|" * (hdr.count("|") - 1)]
    for c in cs:
        b = c.get("backlog_check") or {}
        row = f"| {label(c)} | {_m(b.get('value'))} ({b.get('as_of') or 'n/a'}) | {_p(b.get('growth'))} | {(c.get('part_relevance') or {}).get('relevance', 'n/a')} | {(c.get('review') or {}).get('status', 'n/a').replace('_', ' ')} |"
        if full: row += f" {VIEW_TEXT.get((c.get('valuation') or {}).get('final_view'), 'n/a')} |"
        out.append(row)
    for c in cs:
        b, pr, cap, f, rv = (c.get(k) or {} for k in ("backlog_check", "part_relevance", "capacity", "fundamentals", "review"))
        out += ["", f"## {label(c)}", ""]
        if listing_line(c): out += [f"**Listing** (verified, SEC). {listing_line(c)}", ""]
        if c.get("parts"): out.append("Mapped parts: " + "; ".join(f"{p.get('part')} ({p.get('chain')})" for p in c["parts"]) + ".")
        out += ["", f"**Summary.** {_t(c, 'thesis')}", "",
                f"**Backlog** (verified): {b.get('measure', '')}, {b.get('scope') or 'scope n/a'}, {_m(b.get('value'))} as of {b.get('as_of') or 'n/a'}; "
                f"a year earlier {_m(b.get('prior_value'))} ({b.get('prior_as_of') or 'n/a'}); growth {_p(b.get('growth'))} (calculated: {_t(b, 'growth_basis')}). "
                f"Source: {b.get('url') or 'n/a'}", ""]
        if b.get("quote"): out += [f"> {b['quote']}", ""]
        if _t(b, "corrections"): out += [f"Corrections to the earlier record: {_t(b, 'corrections')}", ""]
        out += [f"**Part relevance: {pr.get('relevance', 'n/a')}.** {_t(pr, 'summary')}", ""]
        for e in pr.get("evidence") or []: out.append(f"- ({e.get('class')}) \"{_t(e, 'quote')}\" {e.get('url') or ''}")
        out += ["", f"**Capacity.** {_t(cap, 'bottleneck_view')}", ""]
        for s in cap.get("signals") or []: out.append(f"- {s.get('kind')} ({s.get('class')}, {s.get('date') or 'undated'}): \"{_t(s, 'quote')}\" {s.get('url') or ''}")
        out += ["", f"**Fundamentals** (SEC XBRL): revenue TTM {_m(f.get('revenue_ttm'))} to {f.get('revenue_ttm_end') or 'n/a'} ({_p(f.get('revenue_growth_ttm'))}), "
                f"gross margin {_p(f.get('gross_margin_ttm')).lstrip('+')}, operating income TTM {_m(f.get('operating_income_ttm'))}, FCF TTM {_m(f.get('fcf_ttm'))}, "
                f"cash {_m(f.get('cash'))}, debt {_m(f.get('total_debt'))} ({f.get('balance_date') or 'date n/a'}). {_t(f, 'notes')}".rstrip(), ""]
        if c.get("shares_note"): out += [f"**Shares** (calculated, the backlog screen's share change): {c['shares_note']}", ""]
        if _t(f, "split_or_dilution_note"):
            out += [f"Researcher's note on shares ({'not the screen figure' if c.get('shares_note') else 'unchecked'}): {_t(f, 'split_or_dilution_note')}", ""]
        if c.get("risks"):
            out.append("**Risks.**")
            for r in c["risks"]: out.append(f"- {r.get('kind')}: {_t(r, 'text')}" + (f" \"{_t(r, 'quote')}\" {r.get('url') or ''}" if r.get("quote") else ""))
            out.append("")
        out += [f"**Independent review: {rv.get('status', 'n/a').replace('_', ' ')}.**"]
        for k, lab in (("backlog_issue", "Backlog"), ("relevance_issue", "Relevance"), ("fundamentals_issue", "Fundamentals")):
            if _t(rv, k): out.append(f"- {lab}: {_t(rv, k)}")
        for x in rv.get("corrections") or []: out.append(f"- Correction, {x.get('field')}: was {_t(x, 'was')}; should be {_t(x, 'should_be')} {x.get('url') or ''}")
        for m in rv.get("missed_risks") or []: out.append(f"- Missed risk: {m}")
        if c.get("open_questions"): out += ["", "Open questions: " + " ".join(f"({i + 1}) {q}" for i, q in enumerate(c["open_questions"]))]
        v = c.get("valuation")
        if isinstance(v, dict):
            vr = v.get("review") or {}
            out += ["", f"**Valuation snapshot (private).** Price {v.get('price')} on {v.get('price_date')} ({v.get('price_source')}); market cap {_m(v.get('market_cap'))} "
                    f"({v.get('market_cap_basis') or ''}); EV {_m(v.get('ev'))}; EV/sales {_x(v.get('ev_to_sales'))}; EV/EBITDA {_x(v.get('ev_to_ebitda'))}; "
                    f"P/E TTM {_x(v.get('pe_ttm'))}; forward P/E {_x(v.get('pe_forward'))} {v.get('pe_forward_source') or ''}; backlog / market cap {_x(v.get('backlog_to_market_cap'))}.",
                    f"Peers: {v.get('peers') or 'n/a'}", "",
                    f"Researcher's view: {VIEW_TEXT.get(v.get('view'))}. {v.get('reasoning') or ''}", "",
                    f"Reviewer: price {vr.get('price')} on {vr.get('price_date')} ({vr.get('price_source') or 'n/a'}); valuation math {'ok' if vr.get('valuation_ok') else 'questioned'}; "
                    f"verdict holds: {vr.get('verdict_holds')}; corrected view: {VIEW_TEXT.get(vr.get('corrected_view'), 'n/a')}. {vr.get('valuation_issue') or ''}"]
            for x in vr.get("corrections") or []: out.append(f"- Correction, {x.get('field')}: was {x.get('was')}; should be {x.get('should_be')}")
            out += ["", f"**Verdict after review: {VIEW_TEXT.get(v.get('final_view'))}.**"]
    out += ["", "Research output, not investment advice. Backlog can be cancelled, delayed or bought; prices move."]
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description="Backlog deep dives")
    ap.add_argument("cmd", choices=["import", "report", "listing", "refresh"])
    ap.add_argument("files", nargs="*")
    ap.add_argument("--jobs", help="jobs.json with each ticker's screen entry (mapped parts)")
    ap.add_argument("--date")
    a = ap.parse_args(argv)
    if a.cmd == "report":
        write(load()); print(report_path()); return
    if a.cmd == "refresh":       # screen, flags and share change from backlog.json, then the SEC identity
        from engine.valuation import backlog as B
        d, missing = sync_backlog(load()); d = mark_listing(d); write(d)
        print(f"{len(d['companies'])} deep dives synced with {os.path.relpath(B.site_path(), config.ROOT)}"
              + (f"; no backlog record: {', '.join(map(str, missing))}" if missing else "") + f" -> {path()}"); return
    if a.cmd == "listing":       # SEC listing status of every deep dive; a delisted company's screen becomes fail
        d = mark_listing(load()); write(d)
        print("; ".join(f"{c['ticker']} {c['listing_status']['status']} / {(c.get('reporting_status') or {}).get('status')}" for c in d["companies"] if c.get("listing_status")) + f" -> {path()}"); return
    res = []
    for fp in a.files:
        with open(fp) as fh: x = json.load(fh)
        x = x.get("result", x) if isinstance(x, dict) else x
        res += x if isinstance(x, list) else [x]
    jobs = None
    if a.jobs:
        with open(a.jobs) as fh: jobs = json.load(fh)
    d = import_results(res, jobs, a.date)
    print(f"{len(d['companies'])} deep dives -> {path()} (+ private copy)")


if __name__ == "__main__":
    main()
