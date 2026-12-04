"""Recursive supply-chain discovery.

A chain is a tree of products from end demand (level 0) down to manufacturing
enablers (level 4): L1 equipment, L2 components, L3 materials, L4 enablers
(machinery, tooling, coatings, chemicals, software, test). It is stored in
sectors/<sector>/chains/<chain>.json with the makers of each node and the evidence
for each maker. The universe of tracked companies is a starting point, not a
boundary: a chain grows three ways.

1. research  Import records from research agents or a person: nodes, makers with
             evidence (non-SEC companies worldwide included), adversarial verdicts,
             customer investments, hypotheses.
2. sec       EDGAR full-text search for each node's phrases. A filer becomes a
             candidate maker only when one of its own sentences pairs the product
             with a first-person maker verb ("we manufacture ... indium phosphide").
             Filers that say they buy the product are recorded as buyers instead.
3. expand    The recursion. Read the latest annual report of each SEC-filing maker
             and pull out the inputs it buys (raw materials, sole- and single-source
             items) and the suppliers it names. An input that matches an existing
             node links the two; a new one becomes a proposed child node one level
             down, which the next `sec` pass searches.

Stop rules: level 4 is the floor; commodity inputs are not expanded unless a
specialty word qualifies them (grain-oriented electrical steel, 7N gallium); each
node is searched once per run.

Usage:
  python -m engine.discovery.recursive import datacenter optical research/chains/optical.json
  python -m engine.discovery.recursive sec datacenter optical [--nodes id,id] [--limit 8]
  python -m engine.discovery.recursive expand datacenter optical
  python -m engine.discovery.recursive report datacenter optical
"""
import argparse, datetime, json, os, re, sys
from engine import config
from engine.ingestion.sec.http import fetch
from engine.discovery import product_search as ps

TODAY = datetime.date.today().isoformat()
FLOOR = 4

# ---------------------------------------------------------------- storage
def chain_dir(sector):
    d = os.path.join(config.sector_dir(sector), "chains"); os.makedirs(d, exist_ok=True)
    return d

def chain_path(sector, chain):
    return os.path.join(chain_dir(sector), f"{chain}.json")

def load(sector, chain):
    p = chain_path(sector, chain)
    if os.path.exists(p):
        return json.load(open(p))
    return dict(chain=chain, title=chain, updated=TODAY, end_demand=[], nodes=[], makers=[], buyers=[],
                proposals=[], dropped=[], customer_investments=[], hypotheses=None, reviews=[], runs=[])

def save(sector, c):
    c["updated"] = TODAY
    with open(chain_path(sector, c["chain"]), "w") as f:
        json.dump(c, f, indent=1, ensure_ascii=False)

def chains(sector):
    d = chain_dir(sector)
    return [json.load(open(os.path.join(d, f))) for f in sorted(os.listdir(d)) if f.endswith(".json")]

def norm(s):
    s = (s or "").lower()
    s = re.sub(r"\b(incorporated|inc|corp|corporation|co|ltd|limited|plc|ag|sa|nv|se|kk|llc|holdings?|group|company|the)\b", " ", s)
    return re.sub(r"[^a-z0-9]", "", s)

def maker_key(m):
    return (m.get("node_id"), m.get("cik") or norm(m.get("name")))

def node(c, nid):
    return next((n for n in c["nodes"] if n["id"] == nid), None)

def add_node(c, n):
    old = node(c, n["id"])
    if old:
        for k, v in n.items():
            if v not in (None, "", []) and not old.get(k): old[k] = v
        return old
    n.setdefault("parents", []); n.setdefault("phrases", []); n.setdefault("priority", "medium")
    c["nodes"].append(n)
    return n

def add_maker(c, m):
    """Merge a maker record; research verdicts outrank automatic ones."""
    rank = {"keep": 4, "keep_flagged": 3, "sec_candidate": 2, "not_checked": 1, "named_supplier": 1, None: 0}
    k = maker_key(m)
    for old in c["makers"]:
        if maker_key(old) == k or (old.get("node_id") == m.get("node_id") and norm(old.get("name")) == norm(m.get("name"))):
            if rank.get(m.get("verdict"), 0) > rank.get(old.get("verdict"), 0):
                keep_ev = old.get("evidence", [])
                old.update({k2: v for k2, v in m.items() if v not in (None, "", [])})
                old["evidence"] = _dedupe_ev(m.get("evidence", []) + keep_ev)
            else:
                for k2, v in m.items():
                    if v not in (None, "", []) and not old.get(k2): old[k2] = v
                old["evidence"] = _dedupe_ev(old.get("evidence", []) + m.get("evidence", []))
            old["found_by"] = sorted(set(_as_list(old.get("found_by")) + _as_list(m.get("found_by"))))
            return old
    m["found_by"] = _as_list(m.get("found_by"))
    c["makers"].append(m)
    return m

def _as_list(x):
    return [] if x is None else (list(x) if isinstance(x, (list, tuple, set)) else [x])

def _dedupe_ev(ev):
    seen, out = set(), []
    for e in ev:
        k = (e.get("url"), (e.get("says") or "")[:80])
        if k not in seen: seen.add(k); out.append(e)
    return out

# ---------------------------------------------------------------- SEC identity
_TICKERS = None
def sec_tickers():
    """ticker -> (cik, title) and normalized title -> (cik, ticker), from www.sec.gov/files/company_tickers.json."""
    global _TICKERS
    if _TICKERS is None:
        d = json.loads(fetch("https://www.sec.gov/files/company_tickers.json"))
        by_t, by_n = {}, {}
        for r in d.values():
            cik = str(r["cik_str"]).zfill(10)
            by_t[r["ticker"].upper()] = (cik, r["title"])
            by_n.setdefault(norm(r["title"]), (cik, r["ticker"]))
        _TICKERS = (by_t, by_n)
    return _TICKERS

def resolve(m):
    """Fill cik for a maker listed in the US, by ticker or exact normalized name."""
    if m.get("cik"): m["cik"] = str(m["cik"]).zfill(10); return m
    try:
        by_t, by_n = sec_tickers()
    except Exception:
        return m
    t = (m.get("ticker") or "").upper().split(".")[0]
    us = (m.get("exchange") or "").upper() in ("NASDAQ", "NYSE", "NYSE AMERICAN", "NYSEAMERICAN", "AMEX", "OTC", "OTCQX", "OTCQB", "OTC MARKETS", "")
    if t and us and t in by_t:
        m["cik"] = by_t[t][0]; m["sec_filer"] = True
    elif norm(m.get("name")) in by_n:
        m["cik"], tk = by_n[norm(m["name"])]; m["sec_filer"] = True
        m.setdefault("ticker", tk)
    return m

# ---------------------------------------------------------------- research import
def import_research(sector, chain, path):
    """Merge a research record (the chain-research workflow's output or a hand-made file
    with the same keys) into the chain file."""
    r = json.load(open(path))
    c = load(sector, chain)
    c["title"] = r.get("title") or c["title"]
    m = r.get("map") or {}
    if m.get("end_demand"): c["end_demand"] = m["end_demand"]
    for n in m.get("nodes", []) + r.get("new_nodes", []):
        add_node(c, dict(n, added_by=n.get("added_by") or "research"))
    nodes = r.get("nodes") or {}
    for nid, n in (nodes.items() if isinstance(nodes, dict) else ((x["node_id"], x) for x in nodes)):
        nd = node(c, nid)
        if nd is not None:
            for k in ("qualified_count", "concentration", "searched"):
                if n.get(k): nd[k] = n[k]
        for mk in n.get("makers", []):
            add_maker(c, resolve(dict(mk, node_id=nid, found_by="research")))
    for d in r.get("dropped", []):
        if not any(norm(x.get("name")) == norm(d.get("name")) and x.get("node_id") == d.get("node_id") for x in c["dropped"]):
            c["dropped"].append(d)
    for ci in r.get("customer_investments", []):
        if not any(norm(x.get("supplier")) == norm(ci.get("supplier")) and norm(x.get("customer")) == norm(ci.get("customer"))
                   and (x.get("date") or "") == (ci.get("date") or "") for x in c["customer_investments"]):
            c["customer_investments"].append(ci)
    if r.get("hypotheses"): c["hypotheses"] = r["hypotheses"]
    if r.get("reviews"): c["reviews"] = r["reviews"]
    if r.get("gaps"): c["gaps"] = r["gaps"]
    c["runs"].append(dict(kind="research", date=TODAY, source=os.path.relpath(path, config.ROOT)))
    save(sector, c)
    return c

# ---------------------------------------------------------------- sentence tests
FIRST = r"\b(?:we|our|the company|the company's|its)\b"
MAKE_VERB = (r"\b(?:manufactur\w*|produc(?:e|es|ed|ing|tion)|make|makes|fabricat\w*|grow|grows|cast|casts|forge|forges|"
             r"supply|supplies|sell|sells|offer|offers|design and manufacture|coat|coats|machine|machines|refine|refines)\b")
BUY = re.compile(r"\b(?:purchas\w*|buy|buys|bought|procur\w*|sourc\w*|raw materials?|suppliers?|vendors?|obtain\w*|depend\w* on)\b", re.I)
NOT_OURS = re.compile(r"\b(?:competitors?|customers? (?:such as|including|like)|formerly|previously|sold (?:our|its|the)|divest\w*|discontinu\w*|"
                      r"former|director|officer|served as|prior to joining|experience)\b", re.I)

def sentences(text):
    return re.split(r"(?<=[.!?])\s+(?=[A-Z(])", text)

def phrase_re(phrase):
    words = [w for w in re.findall(r"[A-Za-z0-9\-]+", phrase) if len(w) > 1]
    return re.compile(r"\b" + r"[\s\-]+".join(re.escape(w) for w in words) + r"s?\b", re.I) if words else None

def classify_sentence(s, phrase):
    """'maker', 'buyer' or None for a sentence that contains the phrase."""
    if NOT_OURS.search(s): return None
    first = re.search(FIRST, s, re.I)
    if not first: return None
    if BUY.search(s) and not re.search(FIRST + r"[^.]{0,60}" + MAKE_VERB + r"[^.]{0,120}" + phrase_re(phrase).pattern, s, re.I):
        return "buyer"
    if re.search(FIRST + r"[^.]{0,80}" + MAKE_VERB, s, re.I): return "maker"
    return None

def read_doc(url):
    return ps.text_of(fetch(url))

def evidence_for(text, phrase, url, form, date, n=2):
    pr = phrase_re(phrase)
    out = {"maker": [], "buyer": []}
    if not pr: return out
    for s in sentences(text):
        if len(s) > 900 or not pr.search(s): continue
        k = classify_sentence(s, phrase)
        if k and len(out[k]) < n:
            out[k].append(dict(url=url, source_type="sec_filing", date=date, form=form, says=s.strip()[:600]))
    return out

# ---------------------------------------------------------------- 2. SEC discovery
FINANCIAL = lambda sic: sic and str(sic).isdigit() and 6000 <= int(sic) <= 6799

def discover_sec(sector, chain, node_ids=None, limit=8, phrases_per_node=3):
    c = load(sector, chain)
    todo = [n for n in c["nodes"] if n.get("level", 0) >= 1 and (not node_ids or n["id"] in node_ids)]
    added = 0
    for n in todo:
        for ph in n.get("phrases", [])[:phrases_per_node]:
            try:
                r = ps.search(ph, cue="make", forms="10-K,20-F,40-F,10-Q", pages=1)
            except Exception as e:
                print(f"  {n['id']}: search failed for {ph!r}: {e}", file=sys.stderr); continue
            for f in r["filers"][:limit]:
                if FINANCIAL(f.get("sic")): continue
                try:
                    text = read_doc(f["latest"]["url"])
                    ctx = n.get("context") or c.get("context") or []
                    if ctx and not any(re.search(r"\b" + re.escape(w), text, re.I) for w in ctx):
                        continue   # e.g. investment castings for firearms, not turbines
                    ev = evidence_for(text, ph, f["latest"]["url"], f["latest"]["form"], f["latest"]["date"])
                except Exception as e:
                    print(f"  could not read {f['latest']['url']}: {e}", file=sys.stderr); continue
                base = dict(node_id=n["id"], name=f["name"], cik=f["cik"], ticker=(f["tickers"] or [None])[0],
                            exchange=None, status="public" if f["tickers"] else "unknown", sec_filer=True, country=None,
                            sic=f.get("sic"), location=f.get("location"))
                if ev["maker"]:
                    add_maker(c, dict(base, makes=f"says it makes or sells {ph}", evidence=ev["maker"], confidence="medium",
                                      verdict="sec_candidate", found_by="sec_search", phrase=ph)); added += 1
                elif ev["buyer"]:
                    if not any(b["node_id"] == n["id"] and b["cik"] == f["cik"] for b in c["buyers"]):
                        c["buyers"].append(dict(base, phrase=ph, evidence=ev["buyer"]))
        n["sec_searched"] = TODAY
        print(f"{n['id']}: searched", file=sys.stderr)
    c["runs"].append(dict(kind="sec", date=TODAY, nodes=[n["id"] for n in todo], added=added))
    save(sector, c)
    return c

# ---------------------------------------------------------------- 3. expansion
INPUT_CUE = re.compile(r"\b(?:raw materials?|we (?:purchase|buy|source|procure|obtain)|purchased from|sourced from|"
                       r"sole[- ]source\w*|single[- ]source\w*|limited number of (?:suppliers|vendors|sources)|key suppliers?|"
                       r"principal suppliers?|critical (?:components|materials))\b", re.I)
# the list must follow the input cue in the same clause
CUE_LIST = re.compile(
    r"(?:raw materials?|critical (?:materials|components)|key (?:materials|components)|materials?|components)"
    r"[^.;:]{0,60}?\b(?:include|includes|including|such as|consist(?:s)? of|are|is|in the form of)\s+(.{3,260}?)(?:[.;:]|$)"
    r"|\bwe (?:purchase|buy|source|procure|obtain)\s+(.{3,160}?)\s+from\b"
    r"|\b(?:sole|single|limited)[- ]source\w*\s+(?:suppliers?\s+)?(?:for|of)\s+(.{3,160}?)(?:[.;:]|$)"
    r"|\bsuppliers? (?:for|of)\s+(.{3,160}?)(?:[.;:]|$)", re.I)
SKIP_SENT = re.compile(r"\b(?:inventor(?:y|ies)|employees|gross margin|foreign exchange|impairment|lower of cost|net realizable|"
                       r"revenue recognition|customers that purchase|tariffs?|accounted for|equity method|fair value|patents?)\b", re.I)
GENERIC = set("""products product materials material components component parts part supplies supply equipment raw items
goods services inputs commodities commodity others other various certain these those such the our its which that
finished work-in-process overhead labor development research facilities competitors subsidiaries companies""".split())
STOP_ITEM = re.compile(r"^(?:including|from|for|on|in|with|by|to|at|as|managed|located|currently|classified|accounted|engaged|selling|"
                       r"increase|decrease|purchase|cease|incurs|divert|may|not|be|being|our|their|third|several|many|most|"
                       r"asia|europe|china|united|japan|korea|taiwan|germany|used|of|respectively|critical|important|manufactured|parts for|generally|"
                       r"predictability|limited|single|sole|precious)\b|^\d+(?!n\b)", re.I)
SPECIALTY = re.compile(r"\b(?:grain[- ]oriented|electrical|specialty|high[- ]purity|\dN|single[- ]crystal|superalloy|"
                       r"vacuum|aerospace|semiconductor[- ]grade|forg\w+|cast\w+|bar stock|plate)\b", re.I)
COMMODITY = re.compile(r"^(?:steel|carbon steel|copper|aluminum|aluminium|electricity|power|energy|natural gas|fuel|oil|diesel|water|"
                       r"packaging|paper|cardboard|plastic|plastics|resin|resins|lumber|wood|walnut|birch|beech|maple|freight|labor|chemicals|gases|"
                       r"metals?|metal alloys|fasteners|electronic components|semiconductors?|processors|ics|asics|"
                       r"field-programmable gate arrays|direct labor|manufacturing overhead|wax)$", re.I)
NAMED = re.compile(r"\b(?:from|including|such as|by|with)\s+((?:[A-Z][A-Za-z0-9&\-]+\.?\s?){1,5}?)(?=[,;.)]|\s+(?:and|or|for|in|to|which)\b)")

def latest_annual(cik):
    sub = json.loads(fetch(f"https://data.sec.gov/submissions/CIK{str(cik).zfill(10)}.json"))
    r = sub["filings"]["recent"]
    for i, f in enumerate(r["form"]):
        if f in ("10-K", "20-F", "40-F"):
            return dict(form=f, date=r["filingDate"][i],
                        url=f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{r['accessionNumber'][i].replace('-', '')}/{r['primaryDocument'][i]}")
    return None

def _items(chunk):
    chunk = re.sub(r"\([^)]*\)", " ", chunk)
    for it in re.split(r",|;|\band\b|\bor\b|\bas well as\b|\betc\b", chunk):
        it = re.sub(r"^\s*(?:such as|including|includes|include|e\.g\.|for example|namely)\s+", "", it.strip(), flags=re.I)
        it = re.sub(r"^\s*(?:the|certain|various|other|some|all|our|its|such|key|primary|principal|specialty)\s+", "", it.strip(), flags=re.I)
        it = re.sub(r"\s+(?:used|which|that|for use|in our|to produce|for the).*$", "", it, flags=re.I)
        it = re.sub(r"\s+", " ", it).strip(" .:-\u201c\u201d\"'\u25cf")
        words = it.split()
        if not 1 <= len(words) <= 5 or not re.search(r"[a-z]", it) or STOP_ITEM.match(it): continue
        if all(w.lower() in GENERIC for w in words) or words[-1].lower() in ("costs", "cost", "value", "period", "quantities"): continue
        if re.search(r"\b(?:we|us|they|is|are|was|were|be|been|has|have|will|may|could)\b", it, re.I): continue
        yield it.lower()

def inputs_in(text, vocab):
    """Inputs a filer says it buys: vocabulary hits and list items in input-cue sentences.
    vocab: {phrase_lower: node_id} of existing nodes' phrases and names."""
    hits, named = {}, set()
    for s in sentences(text):
        if len(s) > 700 or not INPUT_CUE.search(s) or SKIP_SENT.search(s): continue
        low = s.lower()
        for ph, nid in vocab.items():
            if re.search(r"\b" + re.escape(ph) + r"s?\b", low):
                hits.setdefault(("node", nid), []).append(s.strip()[:500])
        for m in CUE_LIST.finditer(s):
            chunk = next(g for g in m.groups() if g)
            for it in _items(chunk):
                if COMMODITY.match(it) and not SPECIALTY.search(it): continue
                if any(it == ph or it in ph for ph in vocab): continue
                hits.setdefault(("new", it), []).append(s.strip()[:500])
        for m in NAMED.finditer(s):
            nm = m.group(1).strip()
            if len(nm) > 3 and nm.split()[0] not in ("We", "Our", "The", "In", "As", "Such", "These", "This", "Section", "Item", "Note"):
                named.add((nm, s.strip()[:500]))
    return hits, named

def expand(sector, chain, min_level=1):
    """For each SEC-filing maker (research-verified or SEC candidate) above the floor,
    read its latest annual report and link or propose the inputs it buys."""
    c = load(sector, chain)
    vocab = {}
    for n in c["nodes"]:
        for ph in [n["name"]] + n.get("phrases", []):
            ph = ph.lower().strip()
            if 4 <= len(ph) <= 60: vocab[ph] = n["id"]
    done = {(p["from_cik"], p["input"]) for p in c["proposals"]}
    edges = c.setdefault("input_links", [])
    for m in list(c["makers"]):
        nd = node(c, m.get("node_id"))
        if not nd or not m.get("cik") or nd.get("level", 0) >= FLOOR or nd.get("level", 0) < min_level: continue
        if m.get("verdict") not in ("keep", "keep_flagged", "sec_candidate"): continue
        try:
            doc = latest_annual(m["cik"])
            if not doc: continue
            hits, named = inputs_in(read_doc(doc["url"]), vocab)
        except Exception as e:
            print(f"  {m['name']}: {e}", file=sys.stderr); continue
        for (kind, val), sents in hits.items():
            ev = dict(url=doc["url"], source_type="sec_filing", date=doc["date"], form=doc["form"], says=sents[0])
            if kind == "node":
                if val == nd["id"]: continue
                if not any(e["maker_cik"] == m["cik"] and e["input_node"] == val for e in edges):
                    edges.append(dict(maker=m["name"], maker_cik=m["cik"], maker_node=nd["id"], input_node=val, evidence=ev))
                child = node(c, val)
                if child and nd["id"] not in child["parents"] and child.get("level", 0) > nd.get("level", 0):
                    child["parents"].append(nd["id"])
            elif (m["cik"], val) not in done:
                c["proposals"].append(dict(input=val, level=min(FLOOR, nd.get("level", 1) + 1), parent=nd["id"],
                                           from_maker=m["name"], from_cik=m["cik"], evidence=ev, status="proposed"))
                done.add((m["cik"], val))
        for nm, s in list(named)[:15]:
            c.setdefault("named_suppliers", [])
            if not any(x["name"] == nm and x["buyer_cik"] == m["cik"] for x in c["named_suppliers"]):
                c["named_suppliers"].append(dict(name=nm, buyer=m["name"], buyer_cik=m["cik"], buyer_node=nd["id"],
                                                 evidence=dict(url=doc["url"], form=doc["form"], date=doc["date"], says=s)))
        print(f"{m['name']}: {len(hits)} inputs, {len(named)} named", file=sys.stderr)
    # an input proposed by two or more makers of a node is promoted to a node
    by = {}
    for p in c["proposals"]:
        by.setdefault((p["parent"], p["input"]), set()).add(p["from_cik"])
    for (parent, inp), who in by.items():
        if len(who) >= 2:
            nid = re.sub(r"[^a-z0-9]+", "-", inp).strip("-")
            if not node(c, nid):
                lvl = min(FLOOR, node(c, parent).get("level", 1) + 1)
                add_node(c, dict(id=nid, level=lvl, parents=[parent], name=inp, phrases=[inp], priority="medium",
                                 added_by="expand", what=f"input named by {len(who)} makers of {parent}"))
                for p in c["proposals"]:
                    if p["parent"] == parent and p["input"] == inp: p["status"] = "promoted"
    c["runs"].append(dict(kind="expand", date=TODAY))
    save(sector, c)
    return c

# ---------------------------------------------------------------- report
def money(v):
    if v is None: return "unknown"
    return f"${v/1e9:.2f}B" if v >= 1e9 else f"${v/1e6:.0f}M"

def listing(m):
    if m.get("exchange") and m.get("ticker"): return f"{m['exchange']}:{m['ticker']}"
    if m.get("ticker"): return m["ticker"]
    return m.get("status") or "unknown"

def small_caps(c, cap=2e9):
    out = []
    for m in c["makers"]:
        if m.get("status") != "public" or m.get("verdict") == "drop": continue
        if m.get("market_cap_usd") is None or m["market_cap_usd"] < cap:
            out.append(m)
    return sorted(out, key=lambda m: (m.get("verdict") != "keep", m.get("market_cap_usd") or 9e18))

def report(sector, chain):
    c = load(sector, chain)
    L = [f"# {c['title']}", "", f"Chain file `sectors/{sector}/chains/{chain}.json`, updated {c['updated']}. "
         "Research output, not investment advice. Verdicts: keep = product confirmed by an adversarial check; keep_flagged = plausible, "
         "needs more evidence; sec_candidate = the company's own filing pairs the product with a maker verb, not yet reviewed; "
         "not_checked = found by research, large or private, not re-verified.", ""]
    if c["end_demand"]:
        L += ["## Level 0: end demand", "", "| Metric | Value | Period | Source |", "|---|---|---|---|"]
        for d in c["end_demand"]:
            L.append(f"| {d.get('metric','')} | {d.get('value','')} | {d.get('period','')} | {d.get('source','')} |")
        L.append("")
    kids = {}
    for n in c["nodes"]:
        for p in n.get("parents") or ["L0"]:
            kids.setdefault(p, []).append(n)
    seen = set()
    def walk(pid, depth):
        for n in sorted(kids.get(pid, []), key=lambda n: (n.get("level", 9), n["name"])):
            mk = [m for m in c["makers"] if m.get("node_id") == n["id"] and m.get("verdict") != "drop"]
            L.append(f"{'  ' * depth}- **L{n.get('level','?')} {n['name']}** `{n['id']}` ({n.get('priority')}, {len(mk)} makers)"
                     + (" (seen above)" if n["id"] in seen else ""))
            if n["id"] in seen: continue
            seen.add(n["id"]); walk(n["id"], depth + 1)
    L += ["## Tree", ""]; walk("L0", 0)
    orphans = [n for n in c["nodes"] if n["id"] not in seen]
    for n in orphans: L.append(f"- L{n.get('level','?')} {n['name']} `{n['id']}` (parent not in tree: {n.get('parents')})")
    L += ["", "## Public small and unknown-cap makers (under $2B)", "", "| Company | Listing | Market cap (date) | Node | Verdict | Makes | Evidence |", "|---|---|---|---|---|---|---|"]
    for m in small_caps(c):
        ev = (m.get("product_evidence") or (m.get("evidence") or [{}])[0]) or {}
        L.append(f"| {m['name']} | {listing(m)} | {money(m.get('market_cap_usd'))} ({m.get('market_cap_date') or '-'}) | {m['node_id']} | "
                 f"{m.get('verdict')} | {(m.get('makes') or '')[:120]} | {ev.get('url','')} |")
    L += ["", "## Makers by node", ""]
    for n in sorted(c["nodes"], key=lambda n: (n.get("level", 9), n["id"])):
        mk = [m for m in c["makers"] if m.get("node_id") == n["id"]]
        if not mk and not n.get("content_per_parent"): continue
        L += [f"### L{n.get('level')} {n['name']} (`{n['id']}`)", ""]
        for k, lab in (("content_per_parent", "Content per parent"), ("constraint", "Constraint"), ("substitution", "Substitution"),
                       ("qualified_count", "Qualified makers"), ("concentration", "Concentration")):
            if n.get(k): L.append(f"- {lab}: {n[k]}")
        if mk:
            L += ["", "| Company | Country | Listing | Market cap | Verdict | Position | Agreements |", "|---|---|---|---|---|---|---|"]
            for m in sorted(mk, key=lambda m: (m.get("verdict") == "drop", -(m.get("market_cap_usd") or 0))):
                ag = "; ".join(f"{a.get('kind')} {a.get('counterparty')} {a.get('date') or ''} {a.get('value') or ''}".strip() for a in m.get("agreements") or [])
                L.append(f"| {m['name']} | {m.get('country') or ''} | {listing(m)} | {money(m.get('market_cap_usd'))} | {m.get('verdict')} | "
                         f"{(m.get('position') or '')[:80]} | {ag[:160]} |")
        L.append("")
    if c["customer_investments"]:
        L += ["## Customer investments in suppliers", "", "| Supplier | Customer | Date | Instrument | Value | Terms | Source |", "|---|---|---|---|---|---|---|"]
        for ci in c["customer_investments"]:
            L.append(f"| {ci.get('supplier')} | {ci.get('customer')} | {ci.get('date','')} | {ci.get('instrument')} | {ci.get('value','')} | {(ci.get('terms') or '')[:140]} | {ci.get('url')} |")
        L.append("")
    if c.get("proposals"):
        pr = [p for p in c["proposals"] if p["status"] != "rejected"]
        L += [f"## Inputs proposed by expansion ({len(pr)})", "", "Inputs that makers' annual reports say they buy, not yet nodes. Promoted when two makers of a node name the same input.", ""]
        for p in pr[:60]:
            L.append(f"- {p['input']} (for `{p['parent']}`, named by {p['from_maker']}, {p['status']})")
        L.append("")
    if c.get("dropped"):
        L += [f"## Dropped by verifiers ({len(c['dropped'])})", ""]
        for d in c["dropped"]:
            L.append(f"- {d.get('name')} ({d.get('node_id')}): {(d.get('corrections') or d.get('product_check') or '')[:200]}")
        L.append("")
    out = os.path.join(config.ROOT, "research", "chains"); os.makedirs(out, exist_ok=True)
    p = os.path.join(out, f"{chain}.md")
    open(p, "w").write("\n".join(L) + "\n")
    return p

SHORT = {"optical": "Optical interconnect", "gas-turbines": "Gas turbines"}

def _agreements(m):
    ag = m.get("agreements") or []
    if isinstance(ag, str): return ag
    return "; ".join(" ".join(str(a.get(k) or "") for k in ("kind", "counterparty", "date", "value")).strip() for a in ag)

def export_site(sector):
    """Write sectors/<sector>/site/chains.json for the page: nodes, makers and reviewed hypotheses per chain."""
    out = []
    order = list(SHORT)
    for c in sorted(chains(sector), key=lambda c: order.index(c["chain"]) if c["chain"] in order else 99):
        mk = [m for m in c["makers"] if m.get("verdict") != "drop"]
        nodes = []
        for n in c["nodes"]:
            ms = [m for m in mk if m.get("node_id") == n["id"]]
            nodes.append(dict(id=n["id"], name=n["name"], level=n.get("level"), priority=n.get("priority"), parents=n.get("parents"),
                              content_per_parent=n.get("content_per_parent"), constraint=n.get("constraint"), substitution=n.get("substitution"),
                              known_makers=[re.sub(r"\s*\[src\]", "", k) for k in n.get("known_makers") or []],
                              qualified_count=n.get("qualified_count"), makers=len(ms),
                              small=sum(1 for m in ms if m.get("status") == "public" and (m.get("market_cap_usd") or 0) < 2e9)))
        makers = []
        for m in mk:
            ev = m.get("product_evidence") or (m.get("evidence") or [{}])[0] or {}
            makers.append(dict(node_id=m.get("node_id"), name=m.get("name"), country=m.get("country"), listing=listing(m),
                               status=m.get("status"), market_cap_usd=m.get("market_cap_usd"), market_cap_date=m.get("market_cap_date"),
                               verdict=m.get("verdict"), makes=m.get("makes") or m.get("position"), url=ev.get("url"), agreements=_agreements(m)))
        H = c.get("hypotheses") or {}
        hs = sorted((H.get("hypotheses") if isinstance(H, dict) else H) or [], key=lambda h: h.get("rank", 99))
        revs = c.get("reviews") or []
        for i, h in enumerate(hs):
            h = dict(h)
            if i < len(revs): h["review"] = revs[i]          # skeptics reviewed the top hypotheses, in rank order
            hs[i] = h
        out.append(dict(chain=c["chain"], short=SHORT.get(c["chain"], c["title"]), title=c["title"], updated=c["updated"],
                        end_demand=c.get("end_demand") or [], nodes=nodes, makers=makers, hypotheses=hs,
                        start_company=(H.get("start_company") if isinstance(H, dict) else None),
                        fully_priced=(H.get("fully_priced") if isinstance(H, dict) else None),
                        cheap_no_moat=(H.get("cheap_no_moat") if isinstance(H, dict) else None),
                        gaps=c.get("gaps"), customer_investments=c.get("customer_investments")))
    p = os.path.join(config.sector_dir(sector), "site", "chains.json")
    json.dump(dict(generated=TODAY, chains=out), open(p, "w"), indent=1, ensure_ascii=False)
    return p

def main(argv=None):
    ap = argparse.ArgumentParser(description="Recursive supply-chain discovery")
    ap.add_argument("cmd", choices=["import", "sec", "expand", "report", "grow", "site"])
    ap.add_argument("sector"); ap.add_argument("chain", nargs="?"); ap.add_argument("path", nargs="?")
    ap.add_argument("--nodes", default="")
    ap.add_argument("--limit", type=int, default=8)
    a = ap.parse_args(argv)
    ids = [x for x in a.nodes.split(",") if x] or None
    if a.cmd == "site":
        print(export_site(a.sector)); return
    if a.cmd == "import": import_research(a.sector, a.chain, a.path)
    elif a.cmd == "sec": discover_sec(a.sector, a.chain, ids, a.limit)
    elif a.cmd == "expand": expand(a.sector, a.chain)
    elif a.cmd == "grow":
        # one full recursion step: search nodes not yet searched, expand makers, search promoted nodes
        c = load(a.sector, a.chain)
        discover_sec(a.sector, a.chain, ids or [n["id"] for n in c["nodes"] if not n.get("sec_searched")], a.limit)
        c = expand(a.sector, a.chain)
        new = [n["id"] for n in c["nodes"] if not n.get("sec_searched")]
        if new: discover_sec(a.sector, a.chain, new, a.limit)
    print(report(a.sector, a.chain))

if __name__ == "__main__":
    main()
