"""research/identity/conflicts.md: listing identity conflicts in the chain makers, the backlog screen, the scores and the
discovered companies (docs/ROADMAP-SPEC.md D1; docs/GLOSSARY.md "Ticker and listing identity"). SEC facts only:
  - symbols a record holds that SEC's company_tickers_exchange.json gives another CIK, or does not list
    (engine.valuation.backlog.merge_identity, the rule the screen and the site use);
  - records that are not an investable equity (an eligibility reason: not reporting, reports not current, equity delisted,
    pending, unresolved or not listed), with the reporting status and the equity listing kept apart, each with the SEC
    filing that shows it (identity.compact_record, identity.eligibility);
  - former tickers: symbols a discovered company's record or submissions show that SEC no longer gives its CIK.
Read from the tracked files and the SEC files in the local cache (the same reads the rebuilds make). Screener-row
conflicts are private (item 12) and are not read here. Research output, not investment advice.
It also writes sectors/<site sector>/site/coverage.json: the coverage reason of each listed maker with no SEC company (R5
F3: "not in SEC's ticker file (...)"), which the site shows beside the maker's home listing.
Run: SEC_CACHE_ONLY=1 python -m engine.discovery.identity_conflicts"""
import datetime, glob, json, os
from engine import config
from engine.ingestion.market_data import licensing as LIC
from engine.ingestion.sec import identity as ID

def _rel(p): return os.path.relpath(p, config.ROOT)

def _cell(x): return str(x if x is not None else "").replace("|", "/").replace("\n", " ").strip()

def chain_conflicts(ident):
    """[(file, node_id, maker name, cik, conflict)] for every chain maker whose research symbols SEC gives another CIK or
    does not list. A maker with a placeholder or composite listing and no symbol has none."""
    from engine.discovery import recursive as R
    out = []
    for p in sorted(glob.glob(os.path.join(config.ROOT, "sectors", "*", "chains", "*.json"))):
        if p.endswith((".triage.json",)): continue
        c = json.load(open(p))
        for m in c.get("makers") or []:
            if m.get("verdict") == "drop" or not (m.get("ticker") or m.get("exchange")): continue
            x = R.maker_identity(m, ident, conflicts=True)
            for k in x["ticker_conflicts"]:
                out.append((_rel(p), m.get("node_id"), m.get("name"), x["cik"], k))
    return out

def _row(src, name, cik, x):
    """(source, name, cik, reporting_status, listing_status, codes) when x (a record or row with identity fields) has an
    eligibility reason, else None."""
    el = ID.eligibility_of(x)
    if not el: return None
    return (src, name, cik, x.get("reporting_status") or {}, x.get("listing_status") or {}, [e["code"] for e in el])

def not_listed(ident):
    """[(source, name, cik, reporting_status, listing_status, reason codes)] for records that are not an investable equity."""
    out = []
    for p in sorted(glob.glob(os.path.join(config.ROOT, "sectors", "*", "site", "backlog.json"))):
        for c in json.load(open(p)).get("companies") or []:
            r = _row(_rel(p), c.get("name"), c.get("cik"), c)
            if r: out.append(r)
    for p in sorted(glob.glob(os.path.join(config.ROOT, "research", "scores", "*.json"))):
        d = json.load(open(p))
        if not isinstance(d, dict) or "not_scored" not in d: continue
        for c in d["not_scored"]:
            r = _row(_rel(p), c.get("name"), c.get("cik"), c)
            if r: out.append(r)
    seen = set()
    for p in sorted(glob.glob(os.path.join(config.ROOT, "sectors", "*", "chains", "*.json"))):
        for m in json.load(open(p)).get("makers") or []:
            if not isinstance(m.get("listing_status"), dict): continue
            cik = str(m.get("cik") or "").lstrip("0")
            r = _row(_rel(p), m.get("name"), cik, m)
            if r and (p, cik) not in seen:
                seen.add((p, cik)); out.append(r)
    for p in sorted(glob.glob(os.path.join(config.ROOT, "sectors", "*", "data", "discovered.json"))):
        for c in json.load(open(p)).get("companies") or []:
            r = _row(_rel(p), c.get("name"), c.get("cik"), c)
            if r: out.append(r)
    return out

def former_tickers():
    """[(source, name, cik, former, current)] for discovered companies with former tickers."""
    out = []
    for p in sorted(glob.glob(os.path.join(config.ROOT, "sectors", "*", "data", "discovered.json"))):
        for c in json.load(open(p)).get("companies") or []:
            if c.get("former_tickers"): out.append((_rel(p), c.get("name"), c.get("cik"), c["former_tickers"], c.get("tickers") or []))
    return out

def report_text(ident, today=None):
    today = today or datetime.date.today().isoformat()
    ch, nl, ft = chain_conflicts(ident), not_listed(ident), former_tickers()
    L = ["# Listing identity conflicts (SEC facts only)", "",
         f"Built {today} from SEC's company_tickers_exchange.json and data.sec.gov submissions (local cache). A US ticker belongs "
         "to a company only when SEC's ticker file lists it for that company's CIK; any other listing is EXCHANGE:SYMBOL. "
         "Screener rows are not listed here (their conflicts are private). Research output, not investment advice.", "",
         f"## Chain makers: symbols SEC gives another company or does not list ({len(ch)})", "",
         "| File | Node | Maker | CIK | Symbol | Exchange | SEC owner of the symbol | Note |", "|---|---|---|---|---|---|---|---|"]
    for f, node, name, cik, k in ch:
        own = f"{k['sec_owner_name']} (CIK {k['sec_owner_cik']})" if k.get("sec_owner_cik") else "none"
        L.append(f"| {f} | {_cell(node)} | {_cell(name)} | {_cell(cik)} | {_cell(k['symbol'])} | {_cell(k.get('exchange'))} | {_cell(own)} | {_cell(k['note'])} |")
    bl = []
    for p in sorted(glob.glob(os.path.join(config.ROOT, "sectors", "*", "site", "backlog.json"))):
        for c in json.load(open(p)).get("companies") or []:
            for k in c.get("ticker_conflicts") or []: bl.append((_rel(p), c.get("name"), c.get("cik"), k))
    L += ["", f"## Backlog screen: symbols SEC gives another company or does not list ({len(bl)})", "",
          "| File | Company | CIK | Symbol | Exchange | SEC owner of the symbol | Note |", "|---|---|---|---|---|---|---|"]
    for f, name, cik, k in bl:
        own = f"{k['sec_owner_name']} (CIK {k['sec_owner_cik']})" if k.get("sec_owner_cik") else "none"
        L.append(f"| {f} | {_cell(name)} | {_cell(cik)} | {_cell(k['symbol'])} | {_cell(k.get('exchange'))} | {_cell(own)} | {_cell(k['note'])} |")
    L += ["", f"## Records that are not an investable equity ({len(nl)})", "",
          "Reporting status (periodic reports, Form 15) and the equity class's listing (Form 25, ticker file, cover page) are "
          "separate facts, each with its own SEC filing.", "",
          "| File | Company | CIK | Reasons | Reporting | Reporting filing | Equity | Equity filing |", "|---|---|---|---|---|---|---|---|"]
    def cite(x): return " ".join(str(v) for v in (x.get("form"), x.get("accession"), x.get("date")) if v)
    for f, name, cik, rs, ls, codes in nl:
        L.append(f"| {f} | {_cell(name)} | {_cell(str(cik or '').lstrip('0'))} | {_cell(', '.join(codes))} | {_cell(rs.get('status') or 'unknown')} | "
                 f"{_cell(cite(rs))} | {_cell(ls.get('status'))} | {_cell(cite(ls))} |")
    L += ["", f"## Former tickers of discovered companies ({len(ft)})", "",
          "| File | Company | CIK | Former tickers | SEC tickers now |", "|---|---|---|---|---|"]
    for f, name, cik, old, now in ft:
        L.append(f"| {f} | {_cell(name)} | {_cell(str(cik or '').lstrip('0'))} | {', '.join(old)} | {', '.join(now) or 'none'} |")
    return "\n".join(L) + "\n"

def coverage(ident, today=None):
    """The site's coverage reasons for listed makers with no SEC company (R5 F3; connections.coverage_map), dated."""
    from engine.discovery import connections as CN
    today = today or datetime.date.today().isoformat()
    return dict(generated=today, identity_source=ID.identity_source(ident), **CN.coverage_map(CN._load_all(), ident))

def coverage_text(cov):
    """The conflicts.md section on listed makers with no SEC company: the count of names not in SEC's ticker file, and each
    name the file holds a company for that is not verified as the maker (no CIK is taken from it)."""
    L = ["", f"## Listed makers with no SEC company ({len(cov['absent']) + len(cov['unmatched'])} names)", "",
         f"A maker row with no CIK that names a live listing outside the US shows a coverage reason beside it, as an ex-filer's "
         f"home listing does. {len(cov['absent'])} names read \"{cov['absent_note']}\". The names below are in SEC's ticker file "
         "under a company that is not verified as the maker, so the row takes no CIK from it.", "",
         "| Maker | Coverage reason |", "|---|---|"]
    L += [f"| {_cell(k)} | {_cell(v)} |" for k, v in cov["unmatched"].items()]
    return "\n".join(L) + "\n"

def main():
    from engine.scoring import score as SC
    from engine.valuation.backlog import SITE_SECTOR
    ident = SC.cached_identity()
    cov = coverage(ident)
    # coverage.json first: the report's public text is frozen against the identity values of the current public JSON,
    # and its coverage notes are this file's values (written after the report, they were checked against the old copy)
    q = os.path.join(config.sector_dir(SITE_SECTOR), "site", "coverage.json")
    LIC.write_split(q, cov, indent=1, ensure_ascii=False)
    print(q)
    p = os.path.join(config.ROOT, "research", "identity", "conflicts.md")
    LIC.write_text_split(p, report_text(ident) + coverage_text(cov))
    print(p)

if __name__ == "__main__":
    main()
