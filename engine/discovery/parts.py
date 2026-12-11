"""EDGAR parts dataset: for each part (node) of a supply chain, which SEC filers say they make or supply it.

For every node, EDGAR full-text search finds filers whose annual and quarterly reports use the part's
name next to wording like "we manufacture" or "we supply". Filers are grouped by company, mapped to
tickers, and merged with the makers found by research (which also covers non-SEC companies abroad).
Filers that only say they BUY the part ("raw materials", "sole source") are kept as buyers, not makers.

Usage:
  python -m engine.discovery.parts build datacenter gas-turbines [--nodes id,id] [--phrases 3] [--top 15] [--years 3] [--no-profiles]
  python -m engine.discovery.parts build datacenter gas-turbines --nodes a,b --merge   # rebuild only those parts, keep the rest
  python -m engine.discovery.parts build datacenter gas-turbines --missing             # search only parts added to the chain since the last build
  python -m engine.discovery.parts triage datacenter gas-turbines verdicts.json        # merge verdicts, re-apply, no SEC search
  python -m engine.discovery.parts list
Writes sectors/<sector>/parts/<chain>.json and research/parts/<chain>.md. Everything in them is public SEC
data; market caps use only unlicensed quotes (see engine.discovery.sec_search.refresh).

Merge mode (--merge, --missing): the listed (or missing) parts are searched again, every other part stays as it is, and the
companies table is recomputed from ALL parts (SEC profiles come from the http cache). --merge needs an existing dataset.
Without them, build rebuilds everything.

Triage file, sectors/<sector>/parts/<chain>.triage.json (written by research agents, read here):
  {"chain": str, "generated": "YYYY-MM-DD", "verdicts": [{"node_id": str, "cik": str|null (10 digits; unpadded is padded), "name": str,
    "verdict": "maker"|"supplies_input"|"buyer"|"mention"|"unrelated"|"unclear", "what": str,
    "evidence": {"url": http(s) url, "says": str, "class": "verified"|"hypothesis"} | null, "note": str}]}
maker = makes the part; supplies_input = makes a material, component, tool or service used to make it; buyer = buys or uses it;
mention = talks about it with no commercial role; unrelated = the words mean something else; unclear = could not tell.
A verdict applies to the supplier row with the same node_id and cik (when both have one), else the same node_id and normalised name
(parts.norm). A bad record (unknown verdict, no node_id, non-http(s) evidence url, no cik and no name) is skipped and reported.
Every supplier row gets triage, triage_what and triage_evidence. Rows judged "unrelated" move from part["suppliers"] to
part["rejected"] (the row plus triage_note) and stop counting; a company with no rows left leaves "companies" and is listed in
d["rejected_companies"] with the reasons. Applying is idempotent and reversible: rejected rows are put back before every
application, so a changed verdict restores the row. write() applies the triage file automatically, so a rebuild keeps all verdicts.
Edgar rows carry quote_ok (false = empty quote, XBRL or cover-page text, or no word of the search phrase in it); the site shows
"Weak match" for those until a verdict exists.
"""
import argparse, datetime, json, os, re, sys
from engine import config
from engine.ingestion.sec.http import fetch
from engine.discovery import product_search as ps, sec_search, recursive as R

FORMS = "10-K,20-F,40-F,10-Q"
CUE_ORDER = {"make": 0, "supply": 1}
LEGAL = r"\b(incorporated|inc|corp|corporation|co|ltd|limited|plc|ag|sa|nv|se|kk|llc|holdings?|group|company|the|lp)\b"

def norm(s):
    """Name key: lower case, no brackets or legal words, only letters and digits of any script. Never empty for a non-empty name."""
    low = (s or "").lower()
    k = re.sub(r"[\W_]+", "", re.sub(LEGAL, " ", re.sub(r"\([^)]*\)", " ", low)))
    return k or re.sub(r"[\W_]+", "", low)

def norm_exchange(e):
    """One casing for exchanges ('Nasdaq' and 'NASDAQ' are the same)."""
    return e.strip().upper() if isinstance(e, str) and e.strip() else None

def today(on=None):
    """Today's date as YYYY-MM-DD; on lets a caller (or a test) fix the date. The SEC date window and 'generated' follow it,
    so two runs on different days give different files even when the SEC results are the same."""
    return (on or datetime.date.today()).isoformat() if not isinstance(on, str) else on

# ---------------------------------------------------------------- SEC identity
def ticker_tables():
    """(cik -> {tickers, exchange}, ticker -> cik) from SEC company_tickers_exchange.json (falls back to company_tickers.json)."""
    by_cik, by_t = {}, {}
    try:
        d = json.loads(fetch("https://www.sec.gov/files/company_tickers_exchange.json"))
        rows = [dict(zip(d["fields"], r)) for r in d["data"]]
    except Exception:
        try:
            rows = [dict(cik=r["cik_str"], ticker=r["ticker"], name=r["title"], exchange=None)
                    for r in json.loads(fetch("https://www.sec.gov/files/company_tickers.json")).values()]
        except Exception:
            rows = []
    for r in rows:
        cik, t = str(r["cik"]).zfill(10), (r.get("ticker") or "").upper()
        if not t: continue
        e = by_cik.setdefault(cik, dict(tickers=[], exchange=None))
        if t not in e["tickers"]: e["tickers"].append(t)
        if not e["exchange"] and r.get("exchange"): e["exchange"] = norm_exchange(r["exchange"])
        by_t.setdefault(t, cik)
    for e in by_cik.values(): e["tickers"].sort()
    return by_cik, by_t

def sic_int(s):
    return int(s) if str(s or "").isdigit() else None

def excluded_sic(s):
    """Financial filers (6000-6799: banks, funds, SPACs 6770) are not product makers."""
    v = sic_int(s)
    return v is not None and 6000 <= v <= 6799

# ---------------------------------------------------------------- chain input
def node_phrases(n, k=None, extra=False):
    """The node's search phrases (first k), else its name and a short form of it. extra=True: the rest of them (fallbacks), name last."""
    name = n.get("name") or n["id"]
    short = re.sub(r"\s*[\(\[].*?[\)\]]", "", name).split(",")[0].split(" and ")[0].strip()
    own = [p for p in (n.get("phrases") or []) if p and p.strip()]
    ph = own or [name] + ([short] if short and short.lower() != name.lower() else [])
    if extra:
        out = list(ph[k:])
        for p in ph + [name]:         # two-word cuts of long phrases ("investment castings for industrial gas turbines" -> "investment castings")
            w = p.split()
            if len(w) >= 3:
                for cut in (w[:2], w[-2:]):
                    c = " ".join(cut)
                    if not re.search(r"(?i)\b(for|and|of|the|in|to|with)$|^(for|and|of|the|in|to|with)\b", c) and c not in ph and c not in out: out.append(c)
        pool = [x.lower() for x in ph + [name]]      # a cut that recurs across the node's phrases is the part's real name
        cuts = [c for c in out[len(ph[k:]):]]
        out = out[:len(ph[k:])] + sorted(cuts, key=lambda c: -sum(c.lower() in x for x in pool))
        for c in ([name] if own else []) + ([short] if own else []):
            if len(c.split()) >= 2 and c not in ph and c not in out: out.append(c)
        return out
    return ph[:k]

def is_terminal(n):
    t = n.get("terminal")
    return bool(t.get("is_terminal")) if isinstance(t, dict) else bool(t)

def parse_listing(m):
    """(exchange, tickers) of a research maker, from exchange/ticker fields or an 'EXCHANGE:TICKER' listing."""
    ex, tk = m.get("exchange"), m.get("ticker")
    ls = m.get("listing")
    if isinstance(ls, str) and ":" in ls and not (ex and tk):
        a, b = ls.split(":", 1)
        ex, tk = ex or a.strip(), tk or b.strip()
    tickers = sorted({x.strip().upper() for x in re.split(r"[/,;]", tk or "") if x.strip()})
    return norm_exchange(ex), tickers

# ---------------------------------------------------------------- search
def part_search(phrases, years, top, fallback=()):
    """Run make/supply/buy searches for the phrases; return (suppliers, buyers, phrases used) of one part, before ticker mapping.
    Full-text search needs the exact words, so a very specific phrase can match nothing: when the given
    phrases find no maker at all, the fallback phrases are tried one by one until one does."""
    agg, buyers, used = {}, {}, []
    queue = list(phrases) + [p for p in fallback if p not in phrases]
    for i, ph in enumerate(queue):
        if i >= len(phrases) and agg: break
        used.append(ph)
        for cue in ("make", "supply", "buy"):
            r = ps.search(ph, cue, FORMS, years)
            for f in r["filers"]:
                if not f.get("cik") or excluded_sic(f.get("sic")): continue
                dst = buyers if cue == "buy" else agg
                a = dst.setdefault(f["cik"], dict(cik=f["cik"], name=f["name"], tickers=list(f.get("tickers") or []), sic=f.get("sic"),
                                                  hits=0, cue=None, best=None))
                a["hits"] += f["hits"]
                if cue != "buy" and (a["cue"] is None or CUE_ORDER[cue] < CUE_ORDER[a["cue"]]): a["cue"] = cue
                lat = f.get("latest") or {}
                if lat.get("url") and (a["best"] is None or (f["hits"], lat.get("date") or "") > (a["best"]["hits"], a["best"]["date"] or "")):
                    a["best"] = dict(hits=f["hits"], phrase=ph, url=lat["url"], form=lat.get("form"), date=lat.get("date"))
    for c in list(buyers):
        if c in agg: del buyers[c]       # says it makes it too: a maker, not only a buyer
    key = lambda a: (-a["hits"], a["name"], a["cik"])
    return sorted(agg.values(), key=key)[:top], sorted(buyers.values(), key=key)[:top], used

def best_quote(a):
    b = a.get("best")
    if not b: return None
    try:
        qs = ps.quotes(b["url"], b["phrase"].strip('"'), 1)
    except Exception:
        return None
    return qs[0] if qs else None

# ---------------------------------------------------------------- build
def research_suppliers(chain, nid, by_t=None):
    """The research makers of one node. by_t (ticker -> cik) fills the cik of a US-listed maker; a subsidiary never gets one
    (its listed ticker is its parent's, so the parent's size, profile and EDGAR row must not become the subsidiary's).
    Rows that are the same company (same cik, or a ticker in common) collapse into the first one."""
    out = []
    for m in chain.get("makers") or []:
        if m.get("node_id") != nid or m.get("verdict") == "drop": continue
        ex, tk = parse_listing(m)
        ev = (m.get("evidence") or [{}])
        q = (m.get("makes") or "").strip() or None
        # a subsidiary's cik is its parent's: sizes and tickers would be the parent's, so the row stays unidentified
        out.append(dict(cik=str(m["cik"]).zfill(10) if m.get("cik") and m.get("status") != "subsidiary" else None, name=m["name"], tickers=tk, exchange=ex, source="research",
                        cue=None, hits=0, doc_url=(ev[0] or {}).get("url"), form=None, filed=None,
                        quote=q[:300] if q else None, also_research_maker=True, _sub=m.get("status") == "subsidiary"))
    for r in out:
        if not r["cik"] and not r["_sub"] and by_t and r["tickers"] and re.match(r"(?i)^(nyse|nasdaq|otc|amex)", r["exchange"] or ""):
            r["cik"] = by_t.get(r["tickers"][0]) or None
    kept = []
    for r in out:
        same = next((k for k in kept if not (r["_sub"] or k["_sub"]) and ((r["cik"] and r["cik"] == k["cik"]) or (set(r["tickers"]) & set(k["tickers"])))
                    or norm(r["name"]) == norm(k["name"])), None)
        if same is None: kept.append(r); continue
        if not same["doc_url"]: same["doc_url"] = r["doc_url"]
        if r["quote"] and r["quote"] not in (same["quote"] or ""): same["quote"] = ((same["quote"] + " " if same["quote"] else "") + r["quote"])[:300]
        same["tickers"] = sorted(set(same["tickers"]) | set(r["tickers"]))
    return kept

def universe_ids(sector):
    p = os.path.join(config.sector_dir(sector), "data", "sec_edges.json")
    ciks, tickers = set(), set()
    if os.path.exists(p):
        for n in json.load(open(p)).get("nodes", []):
            if n.get("cik"): ciks.add(str(n["cik"]).zfill(10))
            if n.get("ticker"): tickers.add(n["ticker"].upper())
    return ciks, tickers

def unlicensed_quotes(tickers):
    """Quotes that are safe for tracked files: licensed provider quotes are dropped (as in sec_search.refresh)."""
    from engine.ingestion import market_data
    try:
        q = market_data.get("csv").quotes(sorted(tickers))
    except Exception:
        return {}
    return {t: x for t, x in q.items() if not x.get("licensed")}

BOILER = re.compile(r"(?i)xbrl|false\s*fy|identification\s+no|address\s+of\s+principal|us-gaap:|iso4217|\d{7,}")

def quote_ok(quote, phrase):
    """False when the quote is empty, looks like XBRL or cover-page boilerplate, or has no word (4+ letters) of the phrase that found it.
    A phrase with no such word (for example "ABF") must appear whole, as a word, instead."""
    q = (quote or "").strip()
    if not q or BOILER.search(q): return False
    low, ph = q.lower(), (phrase or "").strip().strip('"').lower()
    if not ph: return True
    words = [w for w in re.findall(r"\w+", ph) if len(w) >= 4]
    if words: return any(w in low for w in words)
    return re.search(r"(?<!\w)" + re.escape(ph) + r"(?!\w)", low) is not None

def row_key(s):
    return s["cik"] or "name:" + norm(s["name"])

def rows_from_parts(parts, sics=None):
    """Company rows (before profiles) from the suppliers of all parts. sics: key -> SIC for rows whose suppliers no longer carry one."""
    rows, sics = {}, sics or {}
    for p in parts:
        for s in p["suppliers"]:
            key = row_key(s)
            sic = s.get("_sic") or sics.get(key)
            r = rows.setdefault(key, dict(key=key, cik=s["cik"], name=s["name"], tickers=s["tickers"], exchange=s["exchange"], source=s["source"],
                                          parts=[], hits=0, sic=sic, sic_desc=None))
            if p["node_id"] not in r["parts"]: r["parts"].append(p["node_id"])
            r["hits"] += s["hits"]
            if s["source"] == "edgar" and r["source"] != "edgar": r.update(source="edgar", tickers=s["tickers"], exchange=s["exchange"], sic=sic)
    return rows

def build_node(n, chain, by_cik, by_t, phrases, top, years):
    """One part: search EDGAR, add the research makers and the buyers. Suppliers keep a private _sic until the rows are made."""
    found, buyers, used = part_search(node_phrases(n, phrases), years, top, node_phrases(n, phrases, extra=True)[:10])
    sup = []
    for a in found:
        ident = by_cik.get(a["cik"], {})
        b = a["best"] or {}
        q = best_quote(a)
        sup.append(dict(cik=a["cik"], name=a["name"], tickers=ident.get("tickers") or sorted(t.upper() for t in a["tickers"]),
                        exchange=norm_exchange(ident.get("exchange")), source="edgar", cue=a["cue"], hits=a["hits"], doc_url=b.get("url"),
                        form=b.get("form"), filed=b.get("date"), quote=q, phrase=b.get("phrase"), quote_ok=quote_ok(q, b.get("phrase")),
                        also_research_maker=False, _sic=a["sic"]))
    rs = research_suppliers(chain, n["id"], by_t)
    edgar_ciks = {s["cik"]: s for s in sup}
    edgar_names = {norm(s["name"]): s for s in sup}
    for r in rs:
        hit = (edgar_ciks.get(r["cik"]) if r["cik"] else None) or edgar_names.get(norm(r["name"])) \
            or next((s for s in sup if not r["_sub"] and r["tickers"] and set(r["tickers"]) & set(s["tickers"])), None)
        r.pop("_sub", None)
        if hit: hit["also_research_maker"] = True
        else: sup.append(r)
    sup.sort(key=lambda s: (s["source"] != "edgar", -s["hits"], s["name"], s["cik"] or ""))
    bl = []
    for b in buyers:
        ident = by_cik.get(b["cik"], {})
        bl.append(dict(cik=b["cik"], name=b["name"], tickers=ident.get("tickers") or sorted(t.upper() for t in b["tickers"]),
                       hits=b["hits"], doc_url=(b["best"] or {}).get("url"), quote=None))
    print(f"  {n['id']}: {len([s for s in sup if s['source']=='edgar'])} EDGAR suppliers, {len(bl)} buyers", file=sys.stderr, flush=True)
    return dict(node_id=n["id"], name=n.get("name") or n["id"], level=n.get("level"), kind=n.get("kind"),
                explain=n.get("explain") or n.get("what"), phrases=used, suppliers=sup, buyers=bl)

def build(sector, chain_name, nodes=None, phrases=3, top=15, years=3.0, profiles=True, with_quotes=True, on=None, merge=False, missing=False):
    """Search the chain's parts. merge / missing: keep the parts already in the dataset that are not searched again (see the module docstring)."""
    chain = R.load(sector, chain_name)
    if not chain.get("nodes"): raise SystemExit(f"no chain {chain_name!r} in sector {sector!r}")
    want = set(nodes or [])
    old = None
    if merge or missing:
        old = load_dataset(sector, chain_name)      # rejected rows are back among the suppliers
        if old is None:
            if merge: raise SystemExit(f"--merge needs an existing dataset; none for {sector}/{chain_name}. Run a plain build first.")
        else:
            have = {p["node_id"] for p in old["parts"]}
            if missing: want |= {n["id"] for n in chain["nodes"] if not is_terminal(n) and n["id"] not in have}
            if missing and not want and not merge: return old
            if merge and not want: raise SystemExit("--merge needs --nodes (or --missing)")
    elif missing: pass
    by_cik, by_t = ticker_tables()
    c_ciks, c_tickers = universe_ids(sector)
    maker_ciks, maker_tickers, maker_names = set(), set(), set()
    for m in chain.get("makers") or []:
        if m.get("verdict") == "drop": continue
        if m.get("cik"): maker_ciks.add(str(m["cik"]).zfill(10))
        maker_tickers.update(parse_listing(m)[1]); maker_names.add(norm(m.get("name")))
    day = datetime.date.fromisoformat(today(on))
    start = (day - datetime.timedelta(days=int(365 * years))).isoformat()
    built = []
    for n in chain["nodes"]:
        if want and n["id"] not in want: continue
        if not want and is_terminal(n): continue
        built.append(build_node(n, chain, by_cik, by_t, phrases, top, years))
    sics = {}
    if old:
        sics = {c["key"]: c.get("sic") for c in old["companies"] if c.get("key")}
        order = {n["id"]: i for i, n in enumerate(chain["nodes"])}
        new_ids = {p["node_id"] for p in built}
        parts = sorted([p for p in old["parts"] if p["node_id"] not in new_ids] + built, key=lambda p: order.get(p["node_id"], len(order)))
    else:
        parts = built
    rows = rows_from_parts(parts, sics)
    for p in parts:
        for s in p["suppliers"]: s.pop("_sic", None)
    companies = finish_companies(rows, sector, profiles, with_quotes, c_ciks, c_tickers, maker_ciks, maker_tickers, maker_names)
    stats = dict(parts=len(parts), parts_with_edgar_suppliers=sum(any(s["source"] == "edgar" for s in p["suppliers"]) for p in parts),
                 companies=len(companies), with_tickers=sum(bool(c["tickers"]) for c in companies))
    return dict(chain=chain_name, sector=sector, title=chain.get("title") or chain_name, generated=day.isoformat(), window=[start, day.isoformat()],
                parts=parts, companies=companies, stats=stats)

def finish_companies(rows, sector, profiles, with_quotes, c_ciks, c_tickers, maker_ciks, maker_tickers, maker_names):
    from engine.valuation.metrics import metrics
    profs = {}
    if profiles:
        for r in rows.values():
            if r["cik"]:
                try: profs[r["cik"]] = sec_search.profile(r["cik"])
                except Exception as e: print(f"  no SEC profile for {r['name']}: {e}", file=sys.stderr)
    q = unlicensed_quotes({t for r in rows.values() for t in r["tickers"]}) if (profiles and with_quotes) else {}
    out = []
    for key in sorted(rows, key=lambda k: (-len(rows[k]["parts"]), -rows[k]["hits"], rows[k]["name"], k)):
        r = rows[key]; p = profs.get(r["cik"])
        row = dict(key=r["key"], cik=r["cik"], name=r["name"], tickers=r["tickers"], exchange=r["exchange"], source=r["source"],
                   parts=sorted(r["parts"]), hits=r["hits"], sic=r["sic"], sic_desc=None, revenue_usd=None, net_income_usd=None,
                   public_float_usd=None, market_cap_usd=None, ev_usd=None, ev_revenue=None, pe=None, fiscal_end=None)
        if p:
            m = metrics(p, next((q[t.upper()] for t in r["tickers"] if t.upper() in q), None))
            v = lambda x: x["val"] if isinstance(x, dict) else x
            rev, ni = v(p.get("revenue")), v(p.get("netIncome"))
            row.update(sic=p.get("sic") or r["sic"], sic_desc=p.get("sicDesc"), revenue_usd=rev, net_income_usd=ni,
                       public_float_usd=m["public_float"], market_cap_usd=m["market_cap"], ev_usd=m["enterprise_value"],
                       fiscal_end=(p.get("revenue") or {}).get("end") if isinstance(p.get("revenue"), dict) else None)
            if m["enterprise_value"] is not None and rev: row["ev_revenue"] = round(m["enterprise_value"] / rev, 2)
            if m["market_cap"] is not None and ni and ni > 0: row["pe"] = round(m["market_cap"] / ni, 1)
        known = (r["cik"] in c_ciks) or any(t.upper() in c_tickers for t in r["tickers"])
        ismaker = (r["cik"] in maker_ciks) or any(t.upper() in maker_tickers for t in r["tickers"]) or norm(r["name"]) in maker_names
        row["in_universe"] = bool(known)
        row["new_to_engine"] = not known and not ismaker
        out.append(row)
    return out

# ---------------------------------------------------------------- output
def parts_path(sector, chain):
    d = os.path.join(config.sector_dir(sector), "parts"); os.makedirs(d, exist_ok=True)
    return os.path.join(d, f"{chain}.json")

def report_path(chain):
    d = os.path.join(config.ROOT, "research", "parts"); os.makedirs(d, exist_ok=True)
    return os.path.join(d, f"{chain}.md")

def money(x):
    if x is None: return "n/a"
    for u, d in (("B", 1e9), ("M", 1e6)):
        if abs(x) >= d: return f"${x/d:,.1f}{u}"
    return f"${x:,.0f}"

def tk(x): return ", ".join(x["tickers"]) or "no ticker"

def report(d):
    L = [f"# {d['title']}: who supplies each part (from SEC filings)", "",
         f"Built {d['generated']} from SEC EDGAR filings made {d['window'][0]} to {d['window'][1]}. A filer is listed when its reports "
         "use the part's name near wording such as \"we manufacture\" or \"we supply\". \"Hits\" counts matching filings: more hits "
         "means the company talks about the part more often, not that it is bigger. Companies marked [research] come from our own "
         "research, which also covers firms that do not file with the SEC. Companies that only say they buy the part are listed "
         "separately as buyers.", ""]
    s = d["stats"]
    L += [f"{s['parts']} parts searched, {s['parts_with_edgar_suppliers']} with at least one SEC filer, {s['companies']} companies, "
          f"{s['with_tickers']} with a ticker.", ""]
    for p in d["parts"]:
        L += [f"## {p['name']}", ""]
        if p.get("explain"): L += [p["explain"], ""]
        if not p["suppliers"]: L += ["No suppliers found.", ""]
        for x in p["suppliers"]:
            tag = "[research]" if x["source"] == "research" else f"{x['hits']} hits"
            L.append(f"- {x['name']} ({tk(x)}) {tag}" + (", also in our research" if x["source"] == "edgar" and x["also_research_maker"] else "")
                     + (f", {x['form']} filed {x['filed']}" if x.get("form") else ""))
            if x.get("quote"): L.append(f"  > {x['quote']}")
            if x.get("doc_url") and x["source"] == "edgar": L.append(f"  {x['doc_url']}")
        if p["buyers"]:
            L += ["", "Buyers (they say they purchase it): " + "; ".join(f"{b['name']} ({tk(b)})" for b in p["buyers"][:8])]
        L.append("")
    L += ["## Companies ranked by number of parts supplied, then size", ""]
    L += ["| Company | Ticker | Parts | Hits | Revenue | Market cap | New to engine |", "|---|---|---|---|---|---|---|"]
    for c in sorted(d["companies"], key=lambda c: (-len(c["parts"]), -(c["revenue_usd"] or 0), c["name"])):
        L.append(f"| {c['name']} | {', '.join(c['tickers']) or '-'} | {len(c['parts'])} | {c['hits']} | {money(c['revenue_usd'])} | "
                 f"{money(c['market_cap_usd'])} | {'yes' if c['new_to_engine'] else 'no'} |")
    return "\n".join(L) + "\n"

def write(d):
    p = parts_path(d["sector"], d["chain"])
    with open(p, "w") as f: json.dump(d, f, indent=1, ensure_ascii=False, sort_keys=False); f.write("\n")
    r = report_path(d["chain"])
    with open(r, "w") as f: f.write(report(d))
    return p, r

def list_parts():
    out = []
    base = os.path.join(config.ROOT, "sectors")
    for s in sorted(os.listdir(base)) if os.path.isdir(base) else []:
        pd = os.path.join(base, s, "parts")
        if not os.path.isdir(pd): continue
        for fn in sorted(os.listdir(pd)):
            if fn.endswith(".json"):
                d = json.load(open(os.path.join(pd, fn)))
                st = d.get("stats", {})
                out.append(f"{s}/{d.get('chain', fn[:-5])}  generated {d.get('generated')}  {st.get('parts')} parts "
                           f"({st.get('parts_with_edgar_suppliers')} with SEC filers), {st.get('companies')} companies, {st.get('with_tickers')} with tickers")
    return out

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sp = ap.add_subparsers(dest="cmd", required=True)
    b = sp.add_parser("build"); b.add_argument("sector"); b.add_argument("chain")
    b.add_argument("--nodes", default=""); b.add_argument("--phrases", type=int, default=3); b.add_argument("--top", type=int, default=15)
    b.add_argument("--years", type=float, default=3.0); b.add_argument("--no-profiles", action="store_true")
    sp.add_parser("list")
    a = ap.parse_args(argv)
    if a.cmd == "list":
        print("\n".join(list_parts()) or "no parts datasets yet"); return
    d = build(a.sector, a.chain, [x for x in a.nodes.split(",") if x], a.phrases, a.top, a.years, not a.no_profiles)
    p, r = write(d)
    print(f"wrote {p} and {r}: {d['stats']}")

if __name__ == "__main__":
    main()
