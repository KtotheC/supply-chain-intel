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
import argparse, copy, datetime, json, os, re, sys
from engine import config
from engine.ingestion.market_data import licensing as LIC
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

QUOTE_MAX = 600

def trim_quote(q, phrase=None, n=QUOTE_MAX):
    """Cap a filing quote at n characters, centred on the search phrase when it is there.
    Inline-XBRL documents with no sentence breaks otherwise yield quotes of a megabyte or more."""
    if not isinstance(q, str) or len(q) <= n: return q
    if len(q) <= n + 6 and q.endswith("..."): return q     # already trimmed: trimming again would shift it 3 characters each time
    i = q.lower().find((phrase or "").strip('"').lower()) if phrase else -1
    start = 0 if i < 0 else max(0, min(i - n // 2, len(q) - n))
    return ("..." if start else "") + q[start:start + n].strip() + "..."

def best_quote(a):
    b = a.get("best")
    if not b: return None
    try:
        qs = ps.quotes(b["url"], b["phrase"].strip('"'), 1)
    except Exception:
        return None
    return trim_quote(qs[0], b.get("phrase")) if qs else None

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
    A phrase with no such word (for example "ABF") must appear instead, as a word, a plural "s" allowed."""
    q = (quote or "").strip()
    if not q or BOILER.search(q): return False
    low, ph = q.lower(), (phrase or "").strip().strip('"').lower()
    if not ph: return True
    words = [w for w in re.findall(r"\w+", ph) if len(w) >= 4]
    if words: return any(w in low for w in words)
    return re.search(r"(?<!\w)" + re.escape(ph) + r"s?(?!\w)", low) is not None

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
            if not want:
                if not missing: raise SystemExit("--merge needs --nodes (or --missing)")
                print("  no missing parts", file=sys.stderr)
                return old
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

# ---------------------------------------------------------------- triage
VERDICTS = ("maker", "supplies_input", "buyer", "mention", "unrelated", "unclear")
CONFIRMED = ("maker", "supplies_input")
VERDICT_TEXT = {"maker": "makes it", "supplies_input": "supplies inputs or tools", "buyer": "buys it", "mention": "only mentions it",
                "unrelated": "unrelated", "unclear": "unclear"}

def triage_path(sector, chain):
    return parts_path(sector, chain)[:-len(".json")] + ".triage.json"

def pad_cik(c):
    c = str(c).strip()
    return c.zfill(10) if c.isdigit() and len(c) <= 10 else None

def clean_verdict(r):
    """(record, None) or (None, message) for one verdict record."""
    if not isinstance(r, dict): return None, "not an object"
    nid = r.get("node_id")
    if not isinstance(nid, str) or not nid.strip(): return None, "missing node_id"
    who = f"{nid}/{r.get('name') or r.get('cik')}"
    v = r.get("verdict")
    if v not in VERDICTS: return None, f"{who}: unknown verdict {v!r} (use one of {', '.join(VERDICTS)})"
    cik = None
    if r.get("cik") not in (None, ""):
        cik = pad_cik(r["cik"])
        if not cik: return None, f"{who}: cik {r['cik']!r} is not a number of up to 10 digits"
    name = r.get("name") if isinstance(r.get("name"), str) else ""
    if not cik and not norm(name): return None, f"{who}: needs a cik or a name"
    ev = r.get("evidence")
    if ev is not None:
        if not isinstance(ev, dict): return None, f"{who}: evidence must be an object or null"
        if not isinstance(ev.get("url"), str) or not re.match(r"(?i)^https?://\S+$", ev["url"].strip()):
            return None, f"{who}: evidence url must start with http:// or https://"
        if ev.get("class") not in ("verified", "hypothesis"): return None, f"{who}: evidence class must be verified or hypothesis"
        ev = dict(url=ev["url"].strip(), says=str(ev.get("says") or ""), **{"class": ev["class"]})
    return dict(node_id=nid.strip(), cik=cik, name=name, verdict=v, what=str(r.get("what") or ""), evidence=ev, note=str(r.get("note") or "")), None

def validate_triage(t):
    """(good verdict records, messages about skipped ones). A file that is not a triage file at all raises ValueError."""
    if not isinstance(t, dict) or not isinstance(t.get("verdicts"), list): raise ValueError('a triage file is an object with a "verdicts" list')
    good, bad = [], []
    for i, r in enumerate(t["verdicts"]):
        c, err = clean_verdict(r)
        if err: bad.append(f"record {i}: {err}")
        else: good.append(c)
    return good, bad

def verdict_key(v):
    return (v["node_id"], v["cik"]) if v["cik"] else (v["node_id"], "name:" + norm(v["name"]))

def merge_verdicts(old, new):
    """Old and new valid records; a later record for the same (node_id, cik or name) replaces the earlier one. A new cik record also
    replaces a name-only record of the same company in the same part."""
    out = {verdict_key(v): v for v in old}
    for v in new:
        nm = norm(v["name"])
        if v["cik"]: out.pop((v["node_id"], "name:" + nm), None)
        elif nm:      # a name-only record also replaces an earlier record of the same company that has a cik
            for k in [k for k, o in out.items() if k[0] == v["node_id"] and norm(o["name"]) == nm]: out.pop(k)
        out.pop(verdict_key(v), None)           # re-insert so the order follows the latest write
        out[verdict_key(v)] = v
    return list(out.values())

def load_triage(sector, chain):
    p = triage_path(sector, chain)
    if not os.path.exists(p): return None
    try: return LIC.read_json(p)
    except ValueError as e: raise SystemExit(f"{p} is not valid JSON: {e}")

def save_triage(sector, chain, verdicts, on=None):
    p = triage_path(sector, chain)
    LIC.write_split(p, dict(chain=chain, generated=today(on), verdicts=verdicts), indent=1, ensure_ascii=False)
    return p

TRIAGE_FIELDS = ("triage", "triage_what", "triage_evidence", "triage_note")

def restore_rejected(d):
    """d with every rejected row back among its part's suppliers and every removed company back in companies (nothing else changed)."""
    d = copy.deepcopy(d)
    for p in d["parts"]:
        back = [{k: v for k, v in r.items() if k != "triage_note"} for r in p.pop("rejected", None) or []]
        p["suppliers"] = sorted(p["suppliers"] + back, key=lambda s: (s["source"] != "edgar", -s["hits"], s["name"], s["cik"] or ""))
    d["companies"] += [{k: v for k, v in c.items() if k != "reasons"} for c in d.pop("rejected_companies", None) or []]
    return d

def apply_triage(d, triage):
    """d with the verdicts applied (see the module docstring). triage: the parsed triage file; bad records in it are skipped.
    Safe to call again on its own output, and a changed verdict restores rows an earlier one had rejected."""
    return _apply(d, triage)[0]

def _apply(d, triage):
    d = restore_rejected(d)
    verdicts = {}
    for v in (validate_triage(triage)[0] if triage else []): verdicts[verdict_key(v)] = v
    by_name = {(v["node_id"], "name:" + norm(v["name"])): v for v in verdicts.values() if norm(v["name"])}
    used = set()
    def find(nid, s):
        v = verdicts.get((nid, s["cik"])) if s["cik"] else None
        if v is None:
            v = by_name.get((nid, "name:" + norm(s["name"])))
            if v is not None and v["cik"] and s["cik"]: v = None      # both have a cik and they differ
        if v is not None: used.add(verdict_key(v))
        return v
    rejected_keys = {}
    for p in d["parts"]:
        keep, rej = [], []
        for s in p["suppliers"]:
            v = find(p["node_id"], s)
            s["triage"], s["triage_what"], s["triage_evidence"] = (v["verdict"], v["what"], v["evidence"]) if v else (None, None, None)
            s.pop("triage_note", None)
            if v and v["verdict"] == "unrelated":
                s["triage_note"] = v["note"]; rej.append(s)
                rejected_keys.setdefault(row_key(s), []).append(dict(node_id=p["node_id"], part=p["name"], note=v["note"]))
            else: keep.append(s)
        p["suppliers"] = keep
        if rej: p["rejected"] = rej
        else: p.pop("rejected", None)
    active, seen = {}, set()
    for p in d["parts"]:
        for s in p["suppliers"]: active.setdefault(row_key(s), []).append((p["node_id"], s)); seen.add(row_key(s))
        for s in p.get("rejected", []): seen.add(row_key(s))
    companies, gone = [], []
    for c in d["companies"]:
        rows = active.get(c["key"])
        if c["key"] not in seen:      # no supplier row at all (an odd file): leave the company alone
            c.setdefault("confirmed_parts", []); c.setdefault("triage_counts", {}); companies.append(c); continue
        if not rows:
            gone.append(dict(c, reasons=rejected_keys.get(c["key"], []))); continue
        counts = {}
        for _, s in rows:
            k = s["triage"] or "unchecked"; counts[k] = counts.get(k, 0) + 1
        c["parts"] = sorted({nid for nid, _ in rows})
        c["hits"] = sum(s["hits"] for _, s in rows)
        c["source"] = "edgar" if any(s["source"] == "edgar" for _, s in rows) else "research"
        ident = next((s for _, s in rows if s["source"] == "edgar"), rows[0][1])     # as rows_from_parts does
        c["tickers"], c["exchange"] = ident["tickers"], ident["exchange"]
        c["confirmed_parts"] = sorted({nid for nid, s in rows if s["triage"] in CONFIRMED})
        c["triage_counts"] = dict(sorted(counts.items()))
        companies.append(c)
    companies.sort(key=lambda c: (-len(c["parts"]), -c["hits"], c["name"], c["key"]))
    d["companies"] = companies
    if gone: d["rejected_companies"] = sorted(gone, key=lambda c: (c["name"], c["key"]))
    rows_all = [s for p in d["parts"] for s in p["suppliers"]]
    d["stats"].update(parts_with_edgar_suppliers=sum(any(s["source"] == "edgar" for s in p["suppliers"]) for p in d["parts"]),
                      companies=len(companies), with_tickers=sum(bool(c["tickers"]) for c in companies),
                      triaged=sum(s["triage"] is not None for s in rows_all) + sum(len(p.get("rejected", [])) for p in d["parts"]),
                      makers_confirmed=sum(s["triage"] in CONFIRMED for s in rows_all),
                      rejected=sum(len(p.get("rejected", [])) for p in d["parts"]))
    return d, used

def load_dataset(sector, chain, restore=True):
    p = parts_path(sector, chain)
    if not os.path.exists(p): return None
    d = LIC.read_json(p)
    return restore_rejected(d) if restore else d

def triage_command(sector, chain, path, on=None):
    """Validate the file, merge it into the chain's triage file, re-apply to the existing dataset (no SEC search), write. Returns a summary."""
    try: new = LIC.read_json(path)
    except (OSError, ValueError) as e: raise SystemExit(f"cannot read {path}: {e}")
    try: good, bad = validate_triage(new)
    except ValueError as e: raise SystemExit(f"{path}: {e}")
    old = load_triage(sector, chain)
    try: old_good = validate_triage(old)[0] if old else []
    except ValueError as e: raise SystemExit(f"{triage_path(sector, chain)}: {e}")
    merged = merge_verdicts(old_good, good)
    tp = save_triage(sector, chain, merged, on)
    d0 = load_dataset(sector, chain, restore=False)
    s = dict(file=tp, verdicts_in_file=len(good), bad_records=bad, verdict_counts={v: sum(g["verdict"] == v for g in good) for v in VERDICTS if any(g["verdict"] == v for g in good)},
             verdicts_total=len(merged), dataset=d0 is not None)
    if d0 is None: return s
    d, used = _apply(d0, dict(verdicts=merged))
    before = len(d0.get("rejected_companies", []))
    write(d, apply=False)
    s.update(rows_rejected=d["stats"]["rejected"], companies_removed=len(d.get("rejected_companies", [])), companies_removed_now=len(d.get("rejected_companies", [])) - before,
             verdicts_without_row=len(merged) - len(used), stats=d["stats"])
    return s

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
            vt = VERDICT_TEXT.get(x.get("triage")) if x.get("triage") else ("not checked yet" if x["source"] == "edgar" else None)
            L.append(f"- {x['name']} ({tk(x)}) {tag}" + (", also in our research" if x["source"] == "edgar" and x["also_research_maker"] else "")
                     + (f", {x['form']} filed {x['filed']}" if x.get("form") else "") + (f" [{vt}]" if vt else "")
                     + (" [weak match]" if x["source"] == "edgar" and x.get("quote_ok") is False and not x.get("triage") else ""))
            if x.get("triage_what"): L.append(f"  Checked: {x['triage_what']}")
            if x.get("quote"): L.append(f"  > {x['quote']}")
            if x.get("doc_url") and x["source"] == "edgar": L.append(f"  {x['doc_url']}")
        if p["buyers"]:
            L += ["", "Buyers (they say they purchase it): " + "; ".join(f"{b['name']} ({tk(b)})" for b in p["buyers"][:8])]
        L.append("")
    L += ["## Companies ranked by number of parts supplied, then size", ""]
    L += ["| Company | Ticker | Parts | Confirmed parts | Hits | Revenue | Market cap | New to engine |", "|---|---|---|---|---|---|---|---|"]
    for c in sorted(d["companies"], key=lambda c: (-len(c["parts"]), -(c["revenue_usd"] or 0), c["name"])):
        L.append(f"| {c['name']} | {', '.join(c['tickers']) or '-'} | {len(c['parts'])} | {len(c.get('confirmed_parts') or [])} | {c['hits']} | {money(c['revenue_usd'])} | "
                 f"{money(c['market_cap_usd'])} | {'yes' if c['new_to_engine'] else 'no'} |")
    rej = [(p["name"], r) for p in d["parts"] for r in p.get("rejected", [])]
    if rej:
        L += ["", "## Judged unrelated", "", f"{len(rej)} filings used the part's words with another meaning and are left out above:", ""]
        L += [f"- {r['name']}, {pn}: {r.get('triage_note') or 'no note'}" for pn, r in rej]
    return "\n".join(L) + "\n"

def with_triage(d):
    """d with the chain's triage file applied, when there is one."""
    t = load_triage(d["sector"], d["chain"])
    return apply_triage(d, t) if t else d

_EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")

def redact_emails(x):
    """Replace email addresses in every string (SEC quotes sometimes carry a person's contact address)."""
    if isinstance(x, str): return _EMAIL.sub("[email removed]", x)
    if isinstance(x, list): return [redact_emails(v) for v in x]
    if isinstance(x, dict): return {k: redact_emails(v) for k, v in x.items()}
    return x

def trim_quotes(d):
    """Apply trim_quote to every supplier, rejected and buyer row of a dataset (in place)."""
    for p in d.get("parts") or []:
        for key in ("suppliers", "rejected", "buyers"):
            for r in p.get(key) or []:
                if isinstance(r, dict) and isinstance(r.get("quote"), str): r["quote"] = trim_quote(r["quote"], r.get("phrase"))
    for c in d.get("companies") or []:
        if isinstance(c, dict) and isinstance(c.get("quote"), str): c["quote"] = trim_quote(c["quote"])
    return d

def write(d, apply=True):
    if apply: d = with_triage(d)
    d = redact_emails(trim_quotes(d))
    p = parts_path(d["sector"], d["chain"])
    LIC.write_split(p, d, indent=1, ensure_ascii=False)
    r = report_path(d["chain"])
    LIC.write_text_split(r, report(d), report(LIC.scrub(d)))
    return p, r

def list_parts():
    out = []
    base = os.path.join(config.ROOT, "sectors")
    for s in sorted(os.listdir(base)) if os.path.isdir(base) else []:
        pd = os.path.join(base, s, "parts")
        if not os.path.isdir(pd): continue
        for fn in sorted(os.listdir(pd)):
            if fn.endswith(".json") and not fn.endswith(".triage.json"):
                d = LIC.read_json(os.path.join(pd, fn))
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
    b.add_argument("--merge", action="store_true", help="rebuild only --nodes, keep every other part, recompute companies from all parts")
    b.add_argument("--missing", action="store_true", help="rebuild only non-terminal parts on the chain that are not in the dataset yet (merged)")
    t = sp.add_parser("triage", help="merge a verdict file into the chain's triage file and re-apply it (no SEC search)")
    t.add_argument("sector"); t.add_argument("chain"); t.add_argument("file")
    sp.add_parser("list")
    a = ap.parse_args(argv)
    if a.cmd == "list":
        print("\n".join(list_parts()) or "no parts datasets yet"); return
    if a.cmd == "triage":
        s = triage_command(a.sector, a.chain, a.file)
        print(f"merged {s['verdicts_in_file']} verdicts from {a.file} into {s['file']} ({s['verdicts_total']} in all)")
        print("verdicts in this file: " + (", ".join(f"{k} {v}" for k, v in s["verdict_counts"].items()) or "none"))
        for m in s["bad_records"]: print(f"  skipped bad record, {m}")
        print(f"{len(s['bad_records'])} bad records skipped")
        if not s["dataset"]: print(f"no dataset for {a.sector}/{a.chain} yet: build it and the verdicts will be applied"); return
        print(f"rows judged unrelated: {s['rows_rejected']}; companies removed: {s['companies_removed']} ({s['companies_removed_now']} newly); "
              f"verdicts matching no row: {s['verdicts_without_row']}")
        print(f"stats: {s['stats']}"); return
    d = build(a.sector, a.chain, [x for x in a.nodes.split(",") if x], a.phrases, a.top, a.years, not a.no_profiles, merge=a.merge, missing=a.missing)
    d = with_triage(d)
    p, r = write(d, apply=False)
    print(f"wrote {p} and {r}: {d['stats']}")

if __name__ == "__main__":
    main()
