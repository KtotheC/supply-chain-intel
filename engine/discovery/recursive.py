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
             A company a verifier dropped from a node is never re-added to it.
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
  python -m engine.discovery.recursive discovery datacenter optical research/chains/raw/discovery-optical.json
  python -m engine.discovery.recursive sec datacenter optical [--nodes id,id] [--limit 8]
  python -m engine.discovery.recursive expand datacenter optical
  python -m engine.discovery.recursive report datacenter optical
"""
import argparse, datetime, json, os, re, sys
from engine import config
from engine.ingestion.market_data import licensing as LIC
from engine.ingestion.sec.http import fetch
from engine.ingestion.sec import identity as ID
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
    full = LIC.read_json(p)          # the private/ copy holds what the public file withholds (market caps from quote sites)
    if full is not None:
        return full
    return dict(chain=chain, title=chain, updated=TODAY, end_demand=[], nodes=[], makers=[], buyers=[],
                proposals=[], dropped=[], customer_investments=[], hypotheses=None, reviews=[], runs=[])

def save(sector, c):
    c["updated"] = TODAY
    LIC.write_split(chain_path(sector, c["chain"]), c, indent=1, ensure_ascii=False)

def repo_path(path):
    """path relative to the repo root (with forward slashes), or None for a file outside the repo, such as an agent's scratch
    file: a run records where its input came from only when that is a repo path (a public file never names a local path)."""
    rel = os.path.relpath(os.path.abspath(path), config.ROOT)
    if os.path.isabs(rel) or rel == os.pardir or rel.startswith(os.pardir + os.sep): return None
    return rel.replace(os.sep, "/")

def chains(sector):
    d = chain_dir(sector)
    return [load(sector, f[:-5]) for f in sorted(os.listdir(d)) if f.endswith(".json")]

LEGAL = r"\b(incorporated|inc|corp|corporation|co|ltd|limited|plc|ag|sa|nv|se|kk|llc|holdings?|group|company|the)\b"

def norm(s):
    s = (s or "").lower()
    s = re.sub(r"\s+/[a-z]{2,3}/?\s*$", "", s)      # SEC state-of-incorporation tag: "CORNING INC /NY"
    s = re.sub(LEGAL, " ", s)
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

# A verifier's drop outranks everything and is never overwritten by a later record.
RANK = {"drop": 9, "keep": 4, "keep_flagged": 3, "sec_candidate": 2, "not_checked": 1, "named_supplier": 1, None: 0}
RESEARCH_VERDICTS = ("keep", "keep_flagged", "not_checked", "drop")

def _is_research(m):
    return "research" in _as_list(m.get("found_by")) or m.get("verdict") in RESEARCH_VERDICTS

def add_maker(c, m):
    """Merge a maker record. A research record's fields (name, makes, status, listing) are never
    overwritten by an automatic one (SEC search, named supplier): the automatic record only fills
    missing fields and adds evidence. The verdict is the higher-ranked of the two, so a not_checked
    research maker whose own filing pairs the product with a maker verb becomes sec_candidate, and a
    drop stays a drop."""
    k = maker_key(m)
    comp = split_entry(c, m.get("node_id"), m.get("name")) is not None and not m.get("split_from")
    for old in c["makers"]:
        if m.get("split_from") and not old.get("split_from") and norm(old.get("name")) == norm(m["split_from"]): continue
        if comp and old.get("split_from"): continue     # a split composite never merges into one of its companies' rows
        if maker_key(old) == k or (old.get("node_id") == m.get("node_id") and norm(old.get("name")) == norm(m.get("name"))) \
                or (m.get("split_from") and old.get("node_id") == m.get("node_id") and same_company_name(old.get("name"), m.get("name"))):
            found = sorted(set(_as_list(old.get("found_by")) + _as_list(m.get("found_by"))))
            ro, rn = _is_research(old), _is_research(m)
            vo, vn = old.get("verdict"), m.get("verdict")
            if (rn and not ro) or (rn == ro and RANK.get(vn, 0) > RANK.get(vo, 0)):
                keep_ev = old.get("evidence", [])
                old.update({k2: v for k2, v in m.items() if v not in (None, "", [])})
                old["evidence"] = _dedupe_ev(m.get("evidence", []) + keep_ev)
            else:
                for k2, v in m.items():
                    if v not in (None, "", []) and not old.get(k2): old[k2] = v
                old["evidence"] = _dedupe_ev(old.get("evidence", []) + m.get("evidence", []))
            old["verdict"] = vn if RANK.get(vn, 0) > RANK.get(vo, 0) else vo
            old["found_by"] = found
            return _register_split(c, old, m)
    m["found_by"] = _as_list(m.get("found_by"))
    c["makers"].append(m)
    return _register_split(c, m, m)

def _name_words(s):
    s = re.sub(r"\([^)]*\)", " ", (s or "").lower())
    return [w for w in re.split(r"[^a-z0-9]+", re.sub(LEGAL, " ", s)) if w]

def _bracket_words(s):
    return {w for g in re.findall(r"\(([^)]*)\)", (s or "").lower()) for w in re.split(r"[\s/;,]+", g) if w}

def same_company_name(a, b):
    """Whether two maker names at one part name the same company, as a split record is matched to the rows a part already
    has: the same words in any case once legal forms and brackets are left out, or one name the first words of the other
    ("Senko" and "SENKO Advanced Components"), its first word at least four letters (a short first word, "GE", is not
    enough)."""
    x, y = _name_words(a), _name_words(b)
    if not x or not y: return False
    ba, bb = _bracket_words(a), _bracket_words(b)
    if ba and bb and not ba & bb: return False     # both give a local name and they differ: 均豪精密 is not 志聖工業
    if x == y: return True
    short, long_ = (x, y) if len(x) <= len(y) else (y, x)
    return len(short[0]) >= 4 and long_[:len(short)] == short

def merge_split_duplicates(c):
    """A split row (split_from) that duplicates a row the same part already has under a longer or differently cased name
    (same_company_name) merges into that row: the row takes the split's label and split_from and its evidence and checks
    (_inherit), the split row goes, and c["splits"] names the row. Returns the names merged."""
    out = []
    for r in [m for m in c["makers"] if m.get("split_from")]:
        o = next((m for m in c["makers"] if m is not r and m.get("node_id") == r.get("node_id") and same_company_name(m.get("name"), r.get("name"))
                  and m.get("split_from") in (None, r.get("split_from"))), None)
        if o is None: continue
        _inherit(o, r)
        for k in ("split_from", "label"): o[k] = r.get(k) or o.get(k)
        c["makers"] = [m for m in c["makers"] if m is not r]
        sp = split_entry(c, r.get("node_id"), r.get("split_from"))
        if sp is not None:
            sp["into"] = list(dict.fromkeys(o.get("name") if norm(x) == norm(r.get("name")) else x for x in sp.get("into") or []))
        out.append((r.get("name"), o.get("name")))
    return out

def _register_split(c, row, rec):
    """Record in c["splits"] that rec (a hand record with split_from) is one company of a composite maker. The record may have
    merged into a row the company already had on the node ("Siemens Energy service network"): that row is the split row."""
    if rec.get("split_from"):
        for k in ("split_from", "label"):
            if rec.get(k): row[k] = rec[k]
        sp = split_entry(c, row.get("node_id"), rec["split_from"])
        if sp is None:
            sp = dict(node_id=row.get("node_id"), name=rec["split_from"], into=[]); c.setdefault("splits", []).append(sp)
        if norm(row.get("name")) not in [norm(x) for x in sp["into"]]: sp["into"].append(row.get("name"))
    return row

# ---------------------------------------------------------------- composite makers split into one row per company
# A research row that names several companies ("Linde plc / Air Liquide / Air Products") is split by a hand record per
# company carrying split_from (the composite's name) and label (the research display name it was published under). The
# chain keeps c["splits"] = [{node_id, name, into}], so when a later import brings the composite back (a deepen file
# re-imported), apply_splits moves it onto the companies' rows again. Each company's row keeps its own identity fields
# (name, ticker, exchange, cik, country, status, parent, listing_check) and takes the composite's evidence and checks.
SPLIT_INHERIT = ("makes", "position", "product_check", "product_evidence", "corrections", "confirmation", "confidence", "agreements",
                 "agreement_checks", "verified_claims", "label")

def split_entry(c, nid, name):
    """The c["splits"] entry for a composite maker name at node nid, or None."""
    k = norm(name)
    return next((sp for sp in c.get("splits") or [] if sp.get("node_id") == nid and norm(sp.get("name")) == k), None) if k else None

def split_rows(c, nid, name):
    """The rows a composite maker at node nid was split into."""
    k = norm(name)
    return [m for m in c["makers"] if m.get("node_id") == nid and k and norm(m.get("split_from")) == k]

def _inherit(row, comp):
    """A split company's row takes the composite's evidence and checks it does not have itself. Idempotent."""
    for k in SPLIT_INHERIT:
        if comp.get(k) not in (None, "", []) and row.get(k) in (None, "", []): row[k] = json.loads(json.dumps(comp[k]))
    row.setdefault("label", comp.get("name"))
    row["evidence"] = _dedupe_ev(list(row.get("evidence") or []) + json.loads(json.dumps(comp.get("evidence") or [])))
    if comp.get("class_corrections"):
        row["class_corrections"] = sorted(set(_as_list(row.get("class_corrections")) + _as_list(comp["class_corrections"])))
    row["found_by"] = sorted(set(_as_list(row.get("found_by")) + _as_list(comp.get("found_by"))))
    if comp.get("verdict") == "drop" or not row.get("verdict"): row["verdict"] = comp.get("verdict") or "not_checked"

def apply_splits(c):
    """Replace every composite maker named in c["splits"] by the rows it was split into: each row inherits the composite's
    evidence and checks (_inherit), and the composite row is removed. A composite with no split rows yet stays."""
    for sp in c.get("splits") or []:
        rows = split_rows(c, sp.get("node_id"), sp.get("name"))
        if not rows: continue
        k = norm(sp.get("name"))
        comps = [m for m in c["makers"] if m.get("node_id") == sp.get("node_id") and not m.get("split_from") and norm(m.get("name")) == k]
        for comp in comps:
            for r in rows: _inherit(r, comp)
        if comps: c["makers"] = [m for m in c["makers"] if not any(m is x for x in comps)]
        sp["into"] = list(dict.fromkeys(r.get("name") for r in rows))
    merge_split_duplicates(c)

def is_dropped(c, m):
    """True when a verifier dropped this company for this node (match on CIK or normalized name)."""
    cik = str(m["cik"]).zfill(10) if m.get("cik") else None
    nm = norm(m.get("name"))
    for d in c.get("dropped") or []:
        if d.get("node_id") and d.get("node_id") != m.get("node_id"): continue
        if cik and d.get("cik") and str(d["cik"]).zfill(10) == cik: return True
        if nm and norm(d.get("name")) == nm: return True
    return False

def apply_drops(c):
    """Give every maker that matches an entry in c['dropped'] the verdict 'drop'."""
    for m in c["makers"]:
        if m.get("verdict") != "drop" and is_dropped(c, m):
            m["verdict"] = "drop"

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

US_EXCHANGES = {"NASDAQ", "NYSE", "NYSE AMERICAN", "NYSEAMERICAN", "NYSE ARCA", "NYSE MKT", "AMEX", "OTC", "OTCQX", "OTCQB", "OTC MARKETS"}

def _parts(s):
    s = re.sub(r"\([^)]*\)", " ", s or "")
    return [p.strip().upper() for p in re.split(r"[/,;&]|\band\b", s) if p.strip()]

def _us_listing(m):
    """Whether a US ticker lookup is allowed: an explicit US exchange, or no exchange and no
    non-US country. A foreign listing whose ticker root matches a US symbol must not borrow its CIK."""
    ex = _parts(m.get("exchange"))
    if ex:
        return any(p in US_EXCHANGES or re.fullmatch(r"(?:NASDAQ|NYSE)(?:\s+(?:GLOBAL\s+SELECT|GLOBAL|CAPITAL))?(?:\s+MARKET)?", p) for p in ex)
    co = _parts(m.get("country"))
    return not co or any(re.match(r"(?:US|USA|U\.S\.(?:A\.)?|UNITED STATES)\b", p) for p in co)

def _ticker_candidates(t):
    """US ticker candidates, in SEC's form, from a research ticker field. "X.Y" becomes "X-Y" only when Y is a one-letter
    share class (BRK.B -> BRK-B, MOG.A -> MOG-A). A non-US listing gives no US candidate: a quote-site exchange suffix
    (SOI.PA, 2330.TW, 3081.TWO, 4063.T, IQE.L, ASM.AS and the rest of identity.EXCHANGE_SUFFIXES), any other suffix, an
    all-digit symbol, or an "EXCH:SYM" token on a non-US exchange (whose name can be several words: "Euronext Amsterdam:APAM"
    gives none, "NYSE American:XYZ" gives XYZ). A placeholder ("n/a", "unverified") gives none. A
    one-letter suffix that is also an exchange suffix (T, L, F, V) is a share class only when SEC's ticker file lists
    "X-Y" (MKC.V -> MKC-V)."""
    out, t = [], re.sub(r"\([^)]*\)", " ", t or "")             # a bracketed note is not a symbol: "6508 (unverified)"
    if t.strip().upper() in ID.PLACEHOLDERS: return out
    toks = []
    for part in re.split(r"[/,;]+", t.upper()):
        if ":" in part:                     # "EXCH:SYM", the exchange possibly several words ("Euronext Amsterdam:APAM")
            ex, sym = part.rsplit(":", 1)
            if ex.strip() and not ID.us_exchange(ex): continue
            toks += sym.split()
        else: toks += part.split()
    for x in toks:
        x = x.strip("()")
        if not re.search(r"[A-Z]", x) or x in ID.PLACEHOLDERS: continue
        if "." in x:
            root, suf = x.rsplit(".", 1)
            if not root or not re.fullmatch(r"[A-Z]", suf): continue
            # T, L, F and V are exchange suffixes, but also share classes: MKC.V is McCormick's MKC-V in SEC's file
            if suf in ID.EXCHANGE_SUFFIXES and not _sec_lists(f"{root}-{suf}"): continue
            x = f"{root}-{suf}"           # SEC writes share classes as BRK-B
        out.append(x)
    return out

def _sec_lists(t):
    """Whether SEC's ticker file lists ticker t (False when the file cannot be read)."""
    try: return ID.default().owner(t) is not None
    except ID.IdentityUnavailable: return False

def _tokens(s):
    s = re.sub(r"\([^)]*\)", " ", (s or "").lower())
    return [w for w in re.split(r"[^a-z0-9]+", re.sub(LEGAL, " ", s)) if w]

def _same_company(name, title):
    """Loose check that a research name and an SEC title are the same company."""
    a, b = _tokens(name), _tokens(title)
    if not a or not b: return False
    if a[0] == b[0]: return True
    na, nb = "".join(a), "".join(b)
    if na.startswith(nb) or nb.startswith(na): return True
    initials = "".join(w[0] for w in re.split(r"[^a-z0-9]+", (title or "").lower()) if w)
    return len(na) >= 3 and len(a) == 1 and initials.startswith(na)

def resolve(m):
    """Fill cik for a maker listed in the US, by ticker or exact normalized name."""
    if m.get("cik"): m["cik"] = str(m["cik"]).zfill(10); return m
    try:
        by_t, by_n = sec_tickers()
    except Exception:
        return m
    if _us_listing(m):
        for t in _ticker_candidates(m.get("ticker")):
            hit = by_t.get(t)
            if hit and _same_company(m.get("name"), hit[1]):
                m["cik"] = hit[0]; m["sec_filer"] = True
                return m
    n = norm(m.get("name"))
    if len(n) >= 4 and n in by_n:
        m["cik"], tk = by_n[n]; m["sec_filer"] = True
        m.setdefault("ticker", tk)
    return m

# ---------------------------------------------------------------- research import
def import_research(sector, chain, path):
    """Merge a research record (the chain-research workflow's output or a hand-made file
    with the same keys) into the chain file."""
    r = LIC.read_json(path)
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
    apply_splits(c)       # a composite maker split by records in this file (split_from) becomes one row per company
    for d in r.get("dropped", []):
        if not any(norm(x.get("name")) == norm(d.get("name")) and x.get("node_id") == d.get("node_id") for x in c["dropped"]):
            c["dropped"].append(d)
    apply_drops(c)        # a maker kept by an earlier run and dropped now is no longer published or expanded
    for ci in r.get("customer_investments", []):
        if not any(norm(x.get("supplier")) == norm(ci.get("supplier")) and norm(x.get("customer")) == norm(ci.get("customer"))
                   and (x.get("date") or "") == (ci.get("date") or "") for x in c["customer_investments"]):
            c["customer_investments"].append(ci)
    if r.get("hypotheses"):
        c["hypotheses"] = r["hypotheses"]
        c["reviews"] = r.get("reviews") or []     # old reviews belong to the old hypotheses
    elif r.get("reviews"):
        c["reviews"] = r["reviews"]
    if r.get("gaps"): c["gaps"] = r["gaps"]
    run = dict(kind="research", date=TODAY, source=repo_path(path))
    if run not in c["runs"]: c["runs"].append(run)     # the same file imported again on the same day is one run (rebuilds)
    save(sector, c)
    return c

# ---------------------------------------------------------------- discovery import (richer workflow output)
CLASSES = ("verified", "calculated", "management_projection", "hypothesis", "unknown")
STOP = {"the", "and", "for", "with", "from", "chain", "supply", "that", "into", "under", "data", "center", "centers", "centre"}

def norm_class(v, warn=None, where=""):
    """An evidence class from CLASSES. An unknown or missing class becomes 'hypothesis' (the least trusted
    class that still counts as a claim) and says so in warn."""
    s = str(v).strip().lower() if v is not None else ""
    if s in CLASSES: return s
    if warn is not None: warn.append(f"{where}: class {v!r} is not one of {', '.join(CLASSES)}; treated as hypothesis" if s else f"{where}: no class; treated as hypothesis")
    return "hypothesis"

def _cls_in(o, warn, where, need=True):
    """Normalize 'class' keys in a claim dict or list of dicts (and the evidence rows inside them), in place."""
    if isinstance(o, list):
        for i, x in enumerate(o): _cls_in(x, warn, f"{where}[{i}]", need)
    elif isinstance(o, dict):
        s = o.get("source")
        if "class" not in o and isinstance(s, dict) and s.get("class") in CLASSES: o["class"] = s["class"]   # shortage and pricing rows carry it on the source
        if "class" in o or need: o["class"] = norm_class(o.get("class"), warn, where)
        for k in ("sources", "source"):
            v = o.get(k)
            if isinstance(v, (dict, list)): _cls_in(v, warn, f"{where}.{k}", need=False)
    return o

CLAIM_KEYS = ("demand_growth_2030", "capacity", "expansions", "qualification", "substitutes", "shortage_evidence", "pricing_power")

def count_classes(n):
    """Evidence classes of the claims on a node: {class: count}."""
    cnt = {k: 0 for k in CLASSES}
    def one(o):
        if isinstance(o, dict):
            if o.get("class") in cnt: cnt[o["class"]] += 1
    for k in CLAIM_KEYS:
        v = n.get(k)
        for o in (v if isinstance(v, list) else [v] if v else []): one(o)
    return cnt

def _words(title):
    out = []
    for w in re.split(r"[^a-z0-9]+", (title or "").lower()):
        if len(w) >= 4 and w not in STOP and w not in out: out.append(w)
    return out

def _level_from(c, parents):
    for p in parents:
        if p == "L0": return 1
        pn = node(c, p)
        if pn is not None and pn.get("level") is not None: return pn["level"] + 1
    return None

def _kid_card(k):
    return {x: k.get(x) for x in ("id", "name", "kind", "why", "constrained", "constraint_basis", "terminal", "terminal_reason", "known_makers", "recurse") if k.get(x) not in (None, "")}

def _union(old, new, key="id"):
    out = {x.get(key): x for x in old or []}
    for x in new: out[x.get(key)] = x
    return list(out.values())

def _merge_links(n, new):
    """Merge cross_links into a node: deduplicated by chain + node_id + relation, a newer record replaces the older one."""
    if not isinstance(new, list): return
    cur = {(x.get("chain"), x.get("node_id"), x.get("relation")): x for x in n.get("cross_links") or []}
    for x in new:
        if isinstance(x, dict) and x.get("chain") and x.get("node_id"):
            cur[(x["chain"], x["node_id"], x.get("relation"))] = {k: v for k, v in x.items() if v not in (None, "")}
    if cur: n["cross_links"] = list(cur.values())

def _merge_researched(c, rec, W):
    nd = json.loads(json.dumps(rec.get("node") or {}))
    nid = nd.get("id")
    if not nid: W.append("a node_research record has no node id; skipped"); return None
    warn = []
    for k in CLAIM_KEYS: 
        if nd.get(k): _cls_in(nd[k], warn, f"{nid}.{k}")
    for mk in rec.get("makers") or []:
        _cls_in(mk.get("evidence") or [], warn, f"{nid}.maker {mk.get('name')}.evidence", need=False)
        _cls_in(mk.get("agreements") or [], warn, f"{nid}.maker {mk.get('name')}.agreements", need=False)
    parents = [p for p in _as_list(nd.get("parents") or []) if p]
    old = node(c, nid)
    lvl = (old or {}).get("level")
    if lvl is None: lvl = _level_from(c, parents)
    if lvl is None:
        lvl = (rec.get("depth") or 0) + 1
        warn.append(f"{nid}: parent level unknown; level set to depth + 1")
    n = old if old is not None else add_node(c, dict(id=nid, level=lvl, parents=[], name=nd.get("name") or nid, added_by="discovery"))
    if n.get("level") is None: n["level"] = lvl
    for p in parents:
        if p not in n["parents"]: n["parents"].append(p)
    for k in ("kind", "product", "content_per_parent", "demand_growth_2030", "capacity", "expansions", "qualification",
              "substitutes", "shortage_evidence", "pricing_power", "terminal", "phrases", "priority"):
        v = nd.get(k)
        if v not in (None, "", [], {}): n[k] = v
    if nd.get("product") and not n.get("what"): n["what"] = nd["product"]
    if nd.get("explain"): n["explain"] = nd["explain"]; n.pop("explain_from", None)
    _merge_links(n, nd.get("cross_links"))
    subs = [s for s in nd.get("substitutes") or [] if isinstance(s, dict)]
    if subs and not n.get("substitution"):
        n["substitution"] = "; ".join(f"{s.get('what')} ({s.get('feasibility')})" for s in subs)
    kids = rec.get("children") or []
    n["suppliers"] = _union(n.get("suppliers"), [_kid_card(k) for k in kids if k.get("relation") != "expansion_equipment"])
    n["expansion_equipment"] = _union(n.get("expansion_equipment"), [_kid_card(k) for k in kids if k.get("relation") == "expansion_equipment"])
    for k in ("qualified_count", "concentration"):
        if rec.get(k): n[k] = rec[k]
    n["researched"] = True
    n["depth"] = rec.get("depth")
    if rec.get("target"): n["target"] = rec["target"]
    n["class_counts"] = count_classes(n)
    n["warnings"] = warn
    W.extend(warn)
    for mk in rec.get("makers") or []:
        mk = dict(mk, node_id=nid, found_by="research")
        mk.setdefault("verdict", "not_checked")
        add_maker(c, resolve(mk))
    return n

def _merge_children(c, rec, W):
    pid = (rec.get("node") or {}).get("id")
    p = node(c, pid)
    if p is None: return
    for k in rec.get("children") or []:
        kid = k.get("id")
        if not kid: continue
        if kid == pid: W.append(f"{pid}: lists itself as a child; ignored"); continue
        ch = node(c, kid)
        if ch is None:
            ch = add_node(c, dict(id=kid, level=(p.get("level") or 0) + 1, parents=[pid], name=k.get("name") or kid, kind=k.get("kind"),
                                  what=k.get("why") or "", constraint=k.get("constraint_basis") or "", known_makers=list(k.get("known_makers") or []),
                                  constrained=k.get("constrained"), researched=False, added_by="discovery",
                                  **({"priority": "high"} if k.get("recurse") and k.get("constrained") == "yes" else {})))
        else:
            if ch.get("level") is not None and p.get("level") is not None and ch["level"] <= p["level"]:
                W.append(f"{kid} is at level {ch['level']}, not below {pid} (level {p['level']}); parent link not added"); continue
            if pid not in ch["parents"]: ch["parents"].append(pid)
            stub = not ch.get("researched")      # an unresearched stub follows the newest child card; a researched node keeps its own values
            for f, v in (("kind", k.get("kind")), ("what", k.get("why")), ("constraint", k.get("constraint_basis")), ("constrained", k.get("constrained"))):
                if v and (stub or not ch.get(f)): ch[f] = v
            if k.get("known_makers") and (stub or not ch.get("known_makers")): ch["known_makers"] = list(k["known_makers"])
        if not ch.get("researched"):
            if k.get("terminal"): ch["terminal"] = {"is_terminal": True, "reason": k.get("terminal_reason") or ""}
            elif k.get("terminal") is False: ch.pop("terminal", None)
        if k.get("recurse") is not None and not ch.get("researched"): ch["recurse"] = bool(k["recurse"])

CLASS_WORDS = (("capacity", "capacity"), ("expansion", "expansions"), ("qualif", "qualification"), ("substitut", "substitutes"),
               ("shortage", "shortage_evidence"), ("pric", "pricing_power"), ("demand", "demand_growth_2030"), ("growth", "demand_growth_2030"))

def _apply_class_corrections(c, m, nid, texts, W, where):
    """A verifier class correction (free text) says a class claimed was too high. It names a claim by a keyword: capacity,
    expansion, qualification, substitute, shortage, pricing, demand or product. That claim on the node (or the maker's
    product evidence) goes from verified / calculated / management_projection to hypothesis, the old class kept as
    class_before. A correction that names no claim is warned about and stays text only. Idempotent."""
    n = node(c, nid)
    for t in texts:
        low = str(t).lower()
        hit = [k for w, k in CLASS_WORDS if w in low and n is not None and n.get(k)]
        rows = []
        for k in dict.fromkeys(hit):
            v = n[k]; rows += [x for x in (v if isinstance(v, list) else [v]) if isinstance(x, dict)]
        if "product" in low: rows += [x for x in ([m.get("product_evidence")] + list(m.get("evidence") or [])) if isinstance(x, dict)]
        if not rows and not hit and "product" not in low: W.append(f"{where}: class correction {str(t)[:60]!r} names no claim; kept as text only"); continue
        for x in rows:
            if x.get("class") in ("verified", "calculated", "management_projection"):
                x.setdefault("class_before", x["class"]); x["class"] = "hypothesis"
    if n is not None: n["class_counts"] = count_classes(n)

def _find_maker(c, nid, name):
    n = norm(name)
    ms = [m for m in c["makers"] if m.get("node_id") == nid]
    for m in ms:
        if norm(m.get("name")) == n: return m
    for m in ms:
        a = norm(m.get("name"))
        if a and n and min(len(a), len(n)) >= 6 and (a.startswith(n) or n.startswith(a)): return m
    return None

def _apply_split_check(c, m, ck, W):
    """A verifier check on a composite that has been split, applied to one company's row: product, product evidence,
    corrections, class corrections, agreements and verdict. Its listing and market cap were the composite's, not this
    company's, and are not copied."""
    nid = m.get("node_id")
    warn = []
    if ck.get("product"): m["product_check"] = ck["product"]
    if isinstance(ck.get("product_evidence"), dict):
        m["product_evidence"] = _cls_in(dict(ck["product_evidence"]), warn, f"{nid}.{m.get('name')}.product_evidence", need=False)
    if ck.get("corrections"): m["corrections"] = ck["corrections"]
    if ck.get("class_corrections"):
        m["class_corrections"] = sorted(set(_as_list(m.get("class_corrections")) + list(ck["class_corrections"])))
        _apply_class_corrections(c, m, nid, ck["class_corrections"], W, f"{nid}.{m.get('name')}")
    if ck.get("agreements"):
        have = {norm(a.get("counterparty")): a for a in m.get("agreement_checks") or []}
        for a in ck["agreements"]: have[norm(a.get("counterparty"))] = a
        m["agreement_checks"] = list(have.values())
    W.extend(warn)
    v = ck.get("verdict")
    if v == "drop": m["verdict"] = "drop"
    elif v in ("keep", "keep_flagged") and m.get("verdict") != "drop": m["verdict"] = v

def apply_checks(c, checks, W):
    """Apply adversarial verifier checks (by node and company name): drop list, verdict, product check,
    listing, dated market cap, agreement checks, class corrections."""
    for ck in checks:
        nid, name = ck.get("node_id"), ck.get("name")
        rows = split_rows(c, nid, name)
        if rows and not any(m.get("node_id") == nid and not m.get("split_from") and norm(m.get("name")) == norm(name) for m in c["makers"]):
            for m in rows: _apply_split_check(c, m, ck, W)       # the composite was split: its check holds for each company's row
            continue
        m = _find_maker(c, nid, name)
        if m is not None and m.get("split_from") and split_entry(c, nid, name) is not None: m = None
        if m is None:
            W.append(f"verifier check for {name} at {nid} matched no maker")
            m = {"node_id": nid, "name": name, "status": "public", "found_by": ["verifier"]}
            if ck.get("verdict") != "drop": continue
        warn = []
        if ck.get("product"): m["product_check"] = ck["product"]
        if isinstance(ck.get("product_evidence"), dict):
            m["product_evidence"] = _cls_in(dict(ck["product_evidence"]), warn, f"{nid}.{name}.product_evidence", need=False)
        if ck.get("listing"): m["listing_check"] = ck["listing"]
        if ck.get("corrections"): m["corrections"] = ck["corrections"]
        if ck.get("class_corrections"):
            m["class_corrections"] = sorted(set(_as_list(m.get("class_corrections")) + list(ck["class_corrections"])))
            _apply_class_corrections(c, m, nid, ck["class_corrections"], W, f"{nid}.{name}")
        if ck.get("agreements"):
            have = {norm(a.get("counterparty")): a for a in m.get("agreement_checks") or []}
            for a in ck["agreements"]: have[norm(a.get("counterparty"))] = a
            m["agreement_checks"] = list(have.values())
        if ck.get("market_cap_usd") is not None:
            d = (ck.get("market_cap_date") or "")[:10]
            if not d: warn.append(f"{nid}.{name}: market cap {ck['market_cap_usd']} has no date")
            if not m.get("market_cap_usd") or d >= (m.get("market_cap_date") or ""):
                m.update(market_cap_usd=ck["market_cap_usd"], market_cap_date=d or None, market_cap_source=ck.get("market_cap_source"))
        W.extend(warn)
        v = ck.get("verdict")
        if v == "drop":
            d = dict(m, verdict="drop")
            for i, x in enumerate(c["dropped"]):
                if x.get("node_id") == nid and norm(x.get("name")) in (norm(name), norm(m.get("name"))): c["dropped"][i] = d; break
            else: c["dropped"].append(d)
            m["verdict"] = "drop"
        elif v in ("keep", "keep_flagged") and m.get("verdict") != "drop":
            m["verdict"] = v

def _merge_shortlist(c, s, path):
    old = c.get("shortlist") or {}
    out = dict(old)
    def by_name(a, b):
        d = {norm(x.get("name")): dict(x) for x in a or []}
        for x in b or []:
            k = norm(x.get("name")); cur = d.get(k)
            if cur is None: d[k] = dict(x); continue
            ids = list(cur.get("node_ids") or [])
            cur.update({f: v for f, v in x.items() if v not in (None, "", [])})
            if ids or x.get("node_ids"): cur["node_ids"] = ids + [i for i in x.get("node_ids") or [] if i not in ids]
        return list(d.values())
    out["candidates"] = by_name(old.get("candidates"), s.get("candidates"))
    out["private_watch"] = by_name(old.get("private_watch"), s.get("private_watch"))
    out["rejected"] = by_name(old.get("rejected"), s.get("rejected"))
    fnd = list(old.get("chain_findings") or [])
    out["chain_findings"] = fnd + [x for x in s.get("chain_findings") or [] if x not in fnd]
    out["source"] = path
    for cd in out["candidates"]:
        cd["verifier_dropped"] = any(is_dropped(c, dict(name=cd.get("name"), node_id=i)) for i in cd.get("node_ids") or [])
    c["shortlist"] = out

def _add_investments(c, items):
    for ci in items:
        if not any(norm(x.get("supplier")) == norm(ci.get("supplier")) and norm(x.get("customer")) == norm(ci.get("customer"))
                   and (x.get("date") or "") == (ci.get("date") or "") for x in c["customer_investments"]):
            c["customer_investments"].append(ci)

def public_digest(r, path=None):
    """A short sha1 of the public copy of a research file's object (licensing.public_copy), never of its private twin. With
    the file's path the copy is the one its tracked file holds (frozen to the baseline text, engine.ingestion.market_data.
    freeze), so the digest equals sha1 of json.dumps(<tracked file>, sort_keys=True, ensure_ascii=False)[:12]: a hash of
    public text only."""
    import hashlib
    return hashlib.sha1(json.dumps(LIC.public_copy(r, path=path), sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:12]

def import_discovery(sector, chain, path):
    """Merge the output of the recursive-discovery workflow into the chain file, creating it when missing.
    Idempotent: importing the same file again changes nothing. Returns the chain; warnings are in the run record."""
    import hashlib
    raw = LIC.read_bytes(path)       # the full copy when the tracked research file has a private/ twin
    r = json.loads(raw)
    # the run's digest is taken over the PUBLIC copy of the file, so the tracked chain file holds no hash of private
    # content; a run recorded with the older digest of the full bytes counts as the same import and takes the new digest
    digest = public_digest(r, path)
    old = hashlib.sha1(raw).hexdigest()[:12]
    c = load(sector, chain)
    new = not os.path.exists(chain_path(sector, chain))
    W = []
    c["title"] = r.get("title") or c["title"]
    if not c.get("context"): c["context"] = _words(c["title"])
    for k, v in (("shortlist", {}), ("unexplored", []), ("targets", [])): c.setdefault(k, v)
    m = r.get("map") or {}
    if m.get("end_demand"): c["end_demand"] = m["end_demand"]
    if m.get("notes"): c["map_notes"] = m["notes"]
    for n in m.get("nodes", []):
        nn = add_node(c, dict(n, added_by=n.get("added_by") or "research"))
        _merge_links(nn, n.get("cross_links"))
        if n.get("explain") and nn.get("explain_from"): nn["explain"] = n["explain"]; nn.pop("explain_from")
    for t in r.get("targets") or []:
        if t.get("id") and not any(x.get("id") == t["id"] for x in c["targets"]): c["targets"].append({k: t.get(k) for k in ("id", "name") if t.get(k)})
    recs = sorted(r.get("node_research") or [], key=lambda x: x.get("depth") or 0)
    done = [x for x in recs if _merge_researched(c, x, W) is not None]
    for x in done:
        _merge_children(c, x, W)
        _add_investments(c, x.get("customer_investments") or [])
    for v in r.get("verify") or []:
        apply_checks(c, v.get("checks") or [], W)
    apply_splits(c)       # a composite this file brings back is split again onto its companies' rows
    apply_drops(c)
    for n in c["nodes"]:          # a node with no research of its own explains itself with its map description
        if not n.get("explain") or n.get("explain_from") == "what":
            if n.get("what"): n["explain"] = n["what"]; n["explain_from"] = "what"
            elif n.get("explain_from") == "what": n.pop("explain"); n.pop("explain_from")
    if isinstance(r.get("connections"), dict): c["connections"] = r["connections"]
    for u in r.get("unexplored") or []:
        k = u.get("id")
        if k and not (node(c, k) or {}).get("researched"):
            c["unexplored"] = [x for x in c["unexplored"] if x.get("id") != k] + [u]
    c["unexplored"] = [u for u in c["unexplored"] if not (node(c, u.get("id")) or {}).get("researched")]
    if r.get("shortlist"): _merge_shortlist(c, r["shortlist"], repo_path(path))
    src = repo_path(path)
    for x in c["runs"]:
        if x.get("kind") == "discovery" and x.get("digest") == old and old != digest: x["digest"] = digest
    # R5: every other discovery run of the chain still recorded with the digest of its file's full (private) bytes takes the
    # digest of that file's public copy too, so no tracked run keeps a hash of private content.
    # LF3: so does a run whose digest is that of an earlier public copy (the licensing rules changed since) and matches
    # nothing now: every run's digest is the digest of its file's current public copy (the run of this file takes this
    # import's digest, so a re-import after a licensing change adds no second run); a run whose file is gone keeps none.
    for x in c["runs"]:
        s0 = x.get("source")
        if x.get("kind") != "discovery" or not x.get("digest") or not isinstance(s0, str): continue
        if s0 == src:
            x["digest"] = digest
            continue
        p0 = s0 if os.path.isabs(s0) else os.path.join(config.ROOT, s0)
        try: b0 = LIC.read_bytes(p0)
        except OSError:
            x.pop("digest"); continue
        try: x["digest"] = public_digest(json.loads(b0), p0)
        except ValueError: pass
    if not any(x.get("kind") == "discovery" and x.get("digest") == digest for x in c["runs"]):
        c["runs"].append(dict(kind="discovery", date=TODAY, source=src, digest=digest, new_chain=new, start=r.get("start"),
                              node_agents=r.get("node_agents"), nodes=len(done), warnings=W))
    save(sector, c)
    return c

def listed_line(m, idf):
    """The listing a maker shows in a node's "listed:" summary, or None: only a listing of the maker's own equity. With a
    CIK: its SEC equity line (equity_ticker: an exchange-listed or OTC common, ordinary, ADS or LP-unit class), or its home
    listings outside the US when SEC's lines are no verified equity (EQUITY_UNRESOLVED) and it is not pending, delisted,
    unlisted or deregistered. Without a CIK: only its research listings outside the US. Never a subsidiary's or acquired
    maker's parent listing, a pending (proposed) symbol, or a US symbol SEC's files do not confirm."""
    if str(m.get("status") or "").strip().lower() in ("subsidiary", "acquired", "private"): return None
    idf = idf or {}
    home = [x for x in idf.get("listings") or [] if ":" in x and not ID.us_exchange(x.split(":")[0]) and not ID.otc_venue(x.split(":")[0])]
    if idf.get("cik"):
        if idf.get("equity_ticker"): return listing(m, idf)
        ls, rs = idf.get("listing_status") or {}, idf.get("reporting_status") or {}
        if home and idf.get("equity_reason") == "EQUITY_UNRESOLVED" and ls.get("status") == "unresolved" and rs.get("status") != "terminated":
            return " / ".join(home)
        return None
    return " / ".join(home) or None

def node_attrs(c, n, ident=None):
    """The ten attributes of a researched node as [{n, label, items: [{text, cls, url}]}]; cls is an evidence class or ''.
    ident: the SEC identity the makers' "listed:" summary is checked against (default ID.default())."""
    def claim(o):
        if not isinstance(o, dict) or not o.get("value"): return []
        src = (o.get("sources") or [{}])[0] or {}
        return [dict(text=str(o["value"]) + (f" ({o['basis']})" if o.get("basis") else ""), cls=o.get("class") or "unknown", url=src.get("url"))]
    def src_of(o):
        s = o.get("source") if isinstance(o.get("source"), dict) else {}
        return s.get("url")
    ex = [dict(text="; ".join(str(x) for x in (e.get("company"), e.get("what"), e.get("capacity_added") and "adds " + e["capacity_added"], e.get("capex") and "capex " + e["capex"],
                                                e.get("timing"), e.get("status")) if x), cls=e.get("class") or (e.get("source") or {}).get("class") or "unknown", url=src_of(e))
          for e in n.get("expansions") or []]
    q = n.get("qualification") or {}
    qual = [dict(text="; ".join(x for x in (q.get("requirements"), q.get("lead_time") and "lead time " + q["lead_time"]) if x), cls=q.get("class") or "unknown",
                 url=((q.get("sources") or [{}])[0] or {}).get("url"))] if q.get("requirements") or q.get("lead_time") else []
    subs = [dict(text=f"{s.get('what')}: {s.get('feasibility')}", cls=s.get("class") or "unknown", url=None) for s in n.get("substitutes") or []]
    ev = [dict(text=("Shortage: " if k == "shortage_evidence" else "Pricing: ") + str(s.get("claim")) + (f" ({s['date']})" if s.get("date") else ""),
               cls=s.get("class") or (s.get("source") or {}).get("class") or "unknown", url=src_of(s)) for k in ("shortage_evidence", "pricing_power") for s in n.get(k) or []]
    mk = [m for m in c["makers"] if m.get("node_id") == n["id"] and m.get("verdict") != "drop"]
    tally = {}
    for m in mk: tally[m.get("verdict") or "unverified"] = tally.get(m.get("verdict") or "unverified", 0) + 1
    ident = ident or ID.default()
    pub = [f"{m['name']} ({x})" for m in mk for x in [listed_line(m, maker_identity(m, ident))] if x][:6]
    makers = [dict(text=f"{len(mk)} makers" + (": " + ", ".join(f"{v} {k}" for k, v in sorted(tally.items())) if tally else "") + ("; listed: " + ", ".join(pub) if pub else ""), cls="", url=None)] if mk else []
    def kids(lst):
        return [dict(text=f"{k.get('name')} ({k.get('kind') or 'kind unknown'}; constrained: {k.get('constrained') or 'unknown'}"
                          + (f"; terminal: {k.get('terminal_reason') or 'yes'}" if k.get("terminal") else "") + ")", cls="", url=None) for k in lst or []]
    rows = [("Product", [dict(text=n["product"], cls="", url=None)] if n.get("product") else []), ("Demand growth to 2030", claim(n.get("demand_growth_2030"))),
            ("Makers", makers), ("Capacity", claim(n.get("capacity"))), ("Capacity expansions", ex), ("Qualification and lead times", qual), ("Substitutes", subs),
            ("Shortage and pricing evidence", ev), ("Inputs (suppliers to the makers)", kids(n.get("suppliers"))), ("Expansion equipment", kids(n.get("expansion_equipment")))]
    return [dict(n=i + 1, label=lab, items=items or [dict(text="unknown", cls="unknown", url=None)]) for i, (lab, items) in enumerate(rows)]

# ---------------------------------------------------------------- sentence tests
FIRST = r"\b(?:we|our|the company|the company's|its)\b"
# "we provide repair services for X" is not a maker: 'for' is a block cue (below)
MAKE_VERB = (r"\b(?:manufactur(?:e|es|ed|ing)|produc(?:e|es|ed|ing|tion)|make|makes|fabricat(?:e|es|ed|ing|ion)|grow|grows|cast|casts|"
             r"forge|forges|supply|supplies|sell|sells|offer|offers|provide|provides|design and manufacture|coat|coats|machine|machines|"
             r"refine|refines)\b")
BUY = re.compile(r"\b(?:purchas\w*|buy|buys|bought|procur\w*|sourc\w*|raw materials?|suppliers?|vendors?|obtain\w*|depend\w* on|rel(?:y|ies|ied|ying) on)\b", re.I)
NOT_OURS = re.compile(r"\b(?:competitors?|compet(?:e|es|ing)\s+(?:with|against)|customers? (?:such as|including|like)|formerly|previously|sold (?:our|its|the)|divest\w*|discontinu\w*|"
                      r"former|director|officer|served as|prior to joining|experience)\b", re.I)
# Cues before the phrase; the one nearest the phrase governs it. Order matters where two start at
# the same word ("source of" is a noun cue, "source" a purchase verb).
CUE = re.compile(
    r"(?P<own>\bour own\b|\bin[- ]house\b|\binternally[- ](?:developed|designed|produced|manufactured|made|grown)\b|\bour proprietary\b)"
    r"|(?P<noun>\b(?:supplier|manufacturer|producer|provider|maker|source|vendor|developer|fabricator)s?\s+(?:of|for)\b)"
    # A preposition between a verb and the phrase means the verb governs something else ("we manufacture
    # coatings for turbine blades", "tools to repair X"). "used in the production of X" is one block, so the
    # make word inside it cannot win as the nearest cue.
    r"|(?P<block>\b(?:(?:for|(?:used|employed|utilized)\s+(?:in|for|to))\s+(?:the\s+)?(?:manufactur|produc|fabricat|process|growth|packaging|testing|mak)\w*"
    r"|(?:used|employed|utilized)\s+(?:in|for|to|by|as|at)|for\s+use|for(?!\s+(?:us|ourselves|our\s+own)\b)|"
    r"to|on|by(?!\s+(?:us|ourselves|the company)\b)|at(?!\s+(?:our|its)\b)|within|across|through|via|against|onto|"
    r"with|from|into|(?:that|which)(?!\s+(?:include|includes|included|consists?|comprises?|are|is|we|the company)\b))\b)"
    r"|(?P<buy>\b(?:secur(?:e|es|ed|ing)\s+(?:\w+\s+)?supply|purchas(?:e|es|ed|ing)|buy|buys|buying|bought|procur(?:e|es|ed|ing|ement)|"
    r"sourc(?:e|es|ed|ing)|obtain(?:s|ed|ing)?|rel(?:y|ies|ied|ying)\s+(?:up)?on|depend(?:s|ed|ing|ent)?\s+(?:up)?on|use|uses|using|"
    r"utiliz\w*|incorporat\w*|contain(?:s|ed|ing)?|integrat(?:e|es|ed|ing)|built\s+(?:with|on|around|using)|based\s+on|"
    r"consum(?:e|es|ed|ing)|licens(?:e|es|ed)\s+from)\b)"
    r"|(?P<make>" + MAKE_VERB + r")", re.I)
# "our manufacturing processes, including X", "alternator production, ... lasers": a make word used as an adjective
# or a bare noun is not a cue; "the production of X" and "our supply of X" (a purchase) are handled in classify_sentence
MAKE_ADJ = re.compile(r"\s+(?:process\w*|facilit\w*|capacit\w*|lines?|operations?|sites?|plants?|equipment|costs?|yields?|capabilit\w*|"
                      r"footprint|network|partners?|services?|technolog\w*|methods?|steps?|tools?|systems?|volumes?|schedules?|issues?|problems?)\b", re.I)
SUBJ_US = re.compile(r"\b(?:we|the company|(?:our|its|the company's)\s+(?:(?!customers?\b|competitors?\b|suppliers?\b|vendors?\b|partners?\b)[\w\-]+\s+){0,3}?"
                     r"(?:company|subsidiar(?:y|ies)|business(?:es)?|segments?|divisions?|operations|fabs?|facilit(?:y|ies)|plants?|foundr(?:y|ies)|team))\b", re.I)
SUBJ_OTHER = re.compile(r"\b(?P<role>customers?|competitors?|suppliers?|vendors?|partners?|licensees?|distributors?|contract manufacturers?|"
                        r"third[- ]part(?:y|ies)|oems?)\b", re.I)
# an other party governs the cue only when the cue follows it directly ("our customers manufacture", "suppliers who make")
ADJ = re.compile(r"\s*,?\s*(?:(?:who|that|which)\s+)?(?:(?:also|currently|generally|typically|may|can|will|could|would|must|often|in turn|then|to)\s+)*", re.I)
NEG = re.compile(r"\b(?:not(?!\s+only\b)|no longer|never|cannot|can't|don't|doesn't|ceased|stopped|exited)\b", re.I)
# Who governs a make verb (see _governor).
# "we purchase substrates from AXT and manufacture X": coordinated verbs share the earlier verb's subject
COORD = re.compile(r"(?:,\s*|\s)(?:and|but(?:\s+also)?|as well as|or)\s+(?:(?:also|then|currently|further|subsequently|now)\s+)*$", re.I)
# "... to manufacture X": the infinitive's subject is whoever the governing verb names
INF = re.compile(r"\bto\s+(?:(?:also|then|further|jointly|help)\s+)*$", re.I)
ENGAGE = re.compile(r"^.*\b(?P<v>rel(?:y|ies|ied|ying)\s+(?:up)?on|depend\w*\s+(?:up)?on|contract\w*\s+with|engag\w*|outsourc\w*(?:\s+to)?|"
                    r"retain\w*|hir(?:e|es|ed|ing)|licens\w*|partner\w*\s+with|work\w*\s+with|collaborat\w*\s+with|enabl\w*|allow\w*|"
                    r"permit\w*|help\w*|assist\w*|ask\w*|authoriz\w*|"
                    r"us(?:e|es|ed|ing)|utiliz\w*|employ\w*|leverag\w*)\s+(?P<np>(?:[\w\-&.']+,?\s+){0,12}?)$", re.I)
OUTSOURCE = re.compile(r"^(?:rel|depend|contract|engag|outsourc|retain|hir|licens)", re.I)
USE_VERB = re.compile(r"^(?:us|utiliz|employ|leverag)", re.I)
PARTY = re.compile(r"\b(?:foundr(?:y|ies)|manufacturers?|subcontractors?|companies|firms|fabs|assemblers?|providers?)\b", re.I)
REL = re.compile(r"(?:^|(?<=[\s,]))(?:that|which|who|whom)\b(?!\s+(?:we|the company|our|its)\b)", re.I)
USED = re.compile(r"\b(?:used|employed|utilized)\s+(?:in|to|for|by|as|at)\b", re.I)
# an other party after a preposition is an object, not a subject ("we sell to customers and manufacture X")
PREP_BEFORE = re.compile(r"\b(?:to|with|for|by|from|among|serving|between|into|through|via|on|at|in)\s+"
                         r"(?:(?:our|the|its|their|these|those|such|other|many|some|certain|all|major|leading|large|key|third[- ]party)\s+){0,3}$", re.I)
SELF_COPULA = re.compile(r"\b(?:we|the company)\s+(?:(?:also|currently|now|still|today|have|has|will|would|continue to)\s+){0,2}?(?:is|are|be|become|became|remain|remains)\s+(?:a|an|the|one)\b(?:\s+[\w\-]+){0,4}?\s+$", re.I)
GERUND_OBJ = re.compile(r"\b(?:for|to|by|with|from|among|serving)\s+(?:[\w\-&.']+\s+){1,4}$", re.I)
# a relative clause whose antecedent is the filer: "we are a company that manufactures", "we have a subsidiary which produces"
REL_SELF = re.compile(
    r"(?:\b(?:we|the company)\s+(?:(?:also|currently|now|still|today|have|has|will|would|continue to)\s+){0,2}?(?:is|are|be|become|became|remain|remains)\s+(?:a|an|the|one)\b"
    r"(?:\s+(?!(?:to|for|with|from|by|serving|selling|supplying|customers?|competitors?|suppliers?|buyers?|purchasers?|distributors?|resellers?)\b)[\w\-]+){0,7}"
    r"|\((?=[^()]*\b(?:we|the company)\b)[^()]*\)\s*(?:is|are)\s+(?:a|an|the|one)\b"
    r"(?:\s+(?!(?:to|for|with|from|by|serving|selling|supplying|customers?|competitors?|suppliers?|buyers?|purchasers?|distributors?|resellers?)\b)[\w\-,]+){0,7}"
    r"|\b(?:we|the company)\s+(?:also\s+)?(?:have|has|own|owns|operate|operates)\s+(?:a|an|two|three|several|multiple)\s+(?:[\w\-]+\s+){0,3}?"
    r"(?:subsidiar(?:y|ies)|fabs?|facilit(?:y|ies)|plants?|foundr(?:y|ies)|business(?:es)?|divisions?|segments?))\s*$", re.I)
_FILL = r"(?:(?!\b(?:using|with|from|into|uses?|contain\w*|incorporat\w*|based|includ\w*)\b)[^;]){0,50}?"
POST_BUY = re.compile(r"^" + _FILL + r"\b(?:(?:that|which|who)\s+(?:we|the company)\s+(?:\w+\s+){0,2}?(?:purchas\w*|buy|bought|sourc\w*|procur\w*|obtain\w*|licens\w*|acquir\w*)"
                      r"|(?:purchased|sourced|bought|procured|obtained|licensed|acquired)\s+from|(?:supplied|provided|made|manufactured|produced|fabricated|developed|grown)\s+(?:for us\s+)?by"
                      r"(?!\s+(?:us|ourselves|the company|our|its)\b))\b", re.I)
POST_MAKE = re.compile(r"^" + _FILL + r"\b(?:(?:that|which)\s+(?:we|the company)\s+(?:\w+\s+){0,2}?" + MAKE_VERB +
                       r"|(?:are|is|were|was)\s+(?:\w+\s+){0,2}?(?:manufactured|produced|fabricated|made|grown|cast|forged)\s+(?:in|at)\s+(?:our|its|the company's)\b"
                       r"|(?:manufactured|produced|fabricated|made|grown)\s+(?:by us|by the company|in[- ]house|internally|in our|at our)\b)", re.I)
SELF_NOUN = re.compile(r"\b(?:we|the company)\s+(?:[\w\-]+\s+){0,3}?(?:is|are|be|become|became|remain|remains)\s+(?:[\w\-]+\s+){0,4}?"
                       r"(?:supplier|source|vendor|provider|manufacturer|producer)s?\s+(?:of|for|to)\b", re.I)

def sentences(text):
    return re.split(r"(?<=[.!?])\s+(?=[A-Z(])", text)

def phrase_re(phrase):
    words = [w for w in re.findall(r"[A-Za-z0-9\-]+", phrase) if len(w) > 1]
    return re.compile(r"\b" + r"[\s\-]+".join(re.escape(w) for w in words) + r"s?\b", re.I) if words else None

def _subject(text):
    """Who governs a cue that starts at the end of text: ('us'|'supplier'|'other'|None, match)."""
    others = [m for m in SUBJ_OTHER.finditer(text) if ADJ.fullmatch(text[m.end():])]
    if others:
        m = others[-1]
        return ("supplier" if re.match(r"suppliers?|vendors?|contract", m.group("role"), re.I) else "other"), m
    us = list(SUBJ_US.finditer(text))
    return ("us", us[-1]) if us else (None, None)

def _role(m):
    return "supplier" if re.match(r"suppliers?|vendors?|contract", m.group("role"), re.I) else "other"

def _antecedent(text):
    """Role of the noun a relative pronoun refers to: the end of text."""
    text = text.rstrip(" ,")
    if re.search(r"(?:" + SUBJ_US.pattern + r")\s*$", text, re.I) or REL_SELF.search(text): return "us"
    m = re.search(r"(?:" + SUBJ_OTHER.pattern + r")\s*$", text, re.I)
    return _role(m) if m else "other"

def _governor(head, gerund=False):
    """Who governs a make verb that starts at the end of head: ('us'|'supplier'|'other'|None, anchor match).
    Unlike _subject this follows the verb to its real subject: a relative clause ("companies that
    manufacture X", "PCC, which manufactures X"), an infinitive ("we rely on Lumentum to supply X",
    "that our customers use to produce X"), a participle ("equipment used by laser makers to produce X")
    or a gerund after an object ("we sell to companies producing X") names someone else."""
    co = COORD.search(head)
    if co:      # drop the coordinator and the prior conjunct's last word, then look again
        return _governor(re.sub(r"[\w\-']+$", "", head[:co.start()].rstrip(" ,")))
    inf = INF.search(head)
    if inf:
        e = ENGAGE.search(head[:inf.start()])
        if e and not re.search(r"\b(?:we|the company)\b", e.group("np"), re.I):     # a 'we' starts a new clause
            v, np, vs = e.group("v"), e.group("np").strip(" ,"), e.start("v")
            if re.fullmatch(r"used|utilized|employed|leveraged", v, re.I) and not re.search(r"\b(?:have|has|had)\s+(?:\w+\s+)?$", head[:vs], re.I):
                return "other", e                # passive: "equipment used by laser makers to produce X"
            if re.match(r"(?:us|ourselves)\b", np, re.I): return "us", e     # "allows us to produce", "enables us to remain competitive and to provide"
            ours = re.match(r"(?:our|its|the company's)\b", np, re.I)
            if USE_VERB.match(v) and np and not ours and (SUBJ_OTHER.search(np) or PARTY.search(np)):
                return "supplier", e             # "we use outside foundries to fabricate X"
            if USE_VERB.match(v) or not np:      # the user of a thing is the one who produces with it
                return _governor(head[:vs])
            r = SUBJ_OTHER.search(np)
            if r:       # "we rely on third-party foundries to manufacture X" names a supplier
                if OUTSOURCE.match(v) and (_role(r) == "supplier" or re.match(r"third|oems?", r.group("role"), re.I)): return "supplier", e
                return _role(r), e
            if ours: return "us", e              # "rely on our own fab to produce"
            return ("supplier" if OUTSOURCE.match(v) else "other"), e
    if gerund:
        g = GERUND_OBJ.search(head)
        if g: return "other", g
    anchors = [(m.end(), "us", m) for m in SUBJ_US.finditer(head)]
    for m in SUBJ_OTHER.finditer(head):
        if SELF_COPULA.search(head[:m.start()]): anchors.append((m.end(), "us", m))    # "we are a leading supplier to ..."
        elif not PREP_BEFORE.search(head[:m.start()]): anchors.append((m.end(), _role(m), m))
    anchors += [(m.end(), _antecedent(head[:m.start()]), m) for m in REL.finditer(head)]
    anchors += [(m.end(), "other", m) for m in USED.finditer(head)]
    if not anchors: return None, None
    _, role, m = max(anchors, key=lambda a: a[0])
    return role, m

def _noun_role(gap):
    """'We are a leading supplier of X' is a maker; 'we rely on a few suppliers of X' a buyer."""
    g = re.sub(r"\b(?:have|has)\s+(?:become|been|grown into|emerged as)\b", " is ", gap, flags=re.I)
    if re.search(r"\b(?:to|for|serving)\s+(?:[\w\-]+\s+){0,3}$", g, re.I): return None    # "a supplier to manufacturers of X"
    strong = re.search(r"\b(?:rel(?:y|ies|ied|ying)|depend\w*|purchas\w*|buy|bought|procur\w*|obtain\w*|have|has|had|use|uses|using|"
                       r"engag\w*|with|from|identify|identified|find|replace)\b", g, re.I)
    if strong: return "buyer"
    if re.search(r"\b(?:is|are|was|were|be|been|become|became|remain|remains|serves? as|acts? as|operates? as|positioned as|as)\b", g, re.I):
        return "maker"
    if re.search(r"\b(?:number of|few|alternative|additional|other|second|multiple|several)\b", g, re.I): return "buyer"
    return None

def _make_word_as_noun(m, pre):
    """A make cue used as an adjective ("our manufacturing processes") or a bare noun ("alternator production,")."""
    if m.lastgroup != "make": return False
    w, after = m.group(0).lower(), pre[m.end():]
    if w.endswith("ing") and MAKE_ADJ.match(after): return True
    return w.endswith("ion") and not re.match(r"(?:\s*,?\s*(?:and\s+)?[\w\-]+){0,3}?\s+of\b|\s+and\b|\s*$", after, re.I)

def classify_sentence(s, phrase):
    """'maker', 'buyer' or None for a sentence that contains the phrase. The verb or noun nearest
    before the phrase decides: 'we manufacture X' and 'we are a leading supplier of X' are makers;
    'we manufacture transceivers using X', 'modules that incorporate X', 'X that we purchase from'
    and 'X made by Lumentum' are buyers; 'our customers manufacture X' is neither. A make verb counts
    only when it governs the phrase with the filer as subject: a preposition in between ('coatings for
    X', 'tools used in the production of X'), a relative clause or infinitive naming someone else
    ('companies that manufacture X', 'that our customers use to produce X') or an outsourcing verb
    ('we rely on Lumentum to supply X', a buyer) take it away."""
    if NOT_OURS.search(s): return None
    if not re.search(FIRST, s, re.I): return None
    pr = phrase_re(phrase)
    pm = pr.search(s) if pr else None
    if not pm: return None
    pre, post = s[:pm.start()], s[pm.end():]
    pre = pre[pre.rfind(";") + 1:]
    post_buy, post_make = POST_BUY.search(post), POST_MAKE.search(post)
    cues = [m for m in CUE.finditer(pre) if len(pre) - m.end() <= 150 and not _make_word_as_noun(m, pre)]
    cue = cues[-1] if cues else None
    if cue is None:
        if post_buy: return "buyer"
        if post_make: return "maker"
    else:
        kind = cue.lastgroup
        head = pre[:cue.start()]
        if kind == "make" and re.fullmatch(r"suppl(?:y|ies)", cue.group(0), re.I) and \
                (re.match(r"\s+of\b", pre[cue.end():], re.I) or re.search(r"\b(?:our|its|the|a|an|reliable|adequate|sufficient|stable)\s+$", head, re.I)):
            kind = "buy"          # "a single foundry for 100% of our supply of X": supply as a noun is a purchase
        if kind in ("make", "noun", "own"):
            subj, sm = _governor(head, gerund=kind == "make" and cue.group(0).lower().endswith("ing"))
        else:
            subj, sm = _subject(head)
        if kind == "own":
            # "our own X" is ours; "in-house X" only when the filer governs it, not "our customers may develop in-house X"
            if not re.match(r"our\b", cue.group(0), re.I) and subj != "us" and not re.search(r"\b(?:our|its)\s+$", head, re.I):
                return None
            return "buyer" if post_buy else "maker"
        if kind == "buy":
            return None if subj in ("other", "supplier") else "buyer"
        if kind == "block":
            if post_buy: return "buyer"
            if post_make and subj == "us": return "maker"
            # "we depend on Lumentum for X": a purchase verb, its object, then 'for'
            prev = cues[-2] if len(cues) > 1 else None
            if (re.fullmatch(r"for", cue.group(0), re.I) and prev is not None and prev.lastgroup == "buy"
                    and not re.search(r"[,;]|\b(?:and|but)\b", pre[prev.end():cue.start()])
                    and _subject(pre[:prev.start()])[0] not in ("other", "supplier")):
                return "buyer"
            return None
        if subj == "other": return None
        if subj == "supplier": return "buyer"
        if subj == "us" and not NEG.search(pre[sm.end():cue.start()]):
            role = _noun_role(pre[sm.end():cue.start()]) if kind == "noun" else "maker"
            if role == "maker" and post_buy: return "buyer"
            if role: return role
        elif subj is None and kind == "noun" and re.match(r"\W*(?:as|being)\s+(?:a|an|the|one)\b", pre, re.I):
            return "buyer" if post_buy else "maker"
    return "buyer" if BUY.search(SELF_NOUN.sub(" ", s)) else None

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
                if ev["maker"] and is_dropped(c, base):
                    print(f"  {n['id']}: {f['name']} was dropped by a verifier; not re-added", file=sys.stderr)
                elif ev["maker"]:
                    add_maker(c, dict(base, makes=f"says it makes or sells {ph}", evidence=ev["maker"], confidence="medium",
                                      verdict="sec_candidate", found_by="sec_search", phrase=ph)); added += 1
                elif ev["buyer"]:
                    if not any(b["node_id"] == n["id"] and b["cik"] == f["cik"] for b in c["buyers"]):
                        c["buyers"].append(dict(base, phrase=ph, evidence=ev["buyer"]))
        n["sec_searched"] = TODAY
        print(f"{n['id']}: searched", file=sys.stderr)
    apply_drops(c)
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
STOP_ITEM = re.compile(r"^(?:which|that|each|neither|none|any|including|from|for|on|in|with|by|to|at|as|managed|located|currently|classified|accounted|engaged|selling|"
                       r"increase|decrease|purchase|cease|incurs|divert|may|not|be|being|our|their|third|several|many|most|"
                       r"asia|europe|china|united|japan|korea|taiwan|germany|used|of|respectively|critical|important|manufactured|parts for|generally|"
                       r"predictability|limited|single|sole|precious)\b|^\d+(?!n\b)", re.I)
SPECIALTY = re.compile(r"\b(?:grain[- ]oriented|electrical|specialty|high[- ]purity|\dN|single[- ]crystal|superalloy|"
                       r"vacuum|aerospace|semiconductor[- ]grade|forg\w+|cast\w+|bar stock|plate)\b", re.I)
COMMODITY = re.compile(r"^(?:steel|carbon steel|copper|aluminum|aluminium|electricity|power|energy|natural gas|fuel|oil|diesel|water|"
                       r"packaging|paper|cardboard|plastic|plastics|resin|resins|lumber|wood|walnut|birch|beech|maple|freight|labor|chemicals|gases|"
                       r"metals?|metal alloys|fasteners|electronic components|semiconductors?|processors|ics|asics|"
                       r"field-programmable gate arrays|direct labor|manufacturing overhead|wax)$", re.I)
# boilerplate predicates that a bare "are|is" list used to propose as inputs ("raw materials are readily available")
PREDICATE = re.compile(r"\b(?:available|availability|adequate|adequately|sufficient|sufficiently|plentiful|abundant|obtainable|readily|"
                       r"subject|volatile|volatility|shortages?|purchased|sourced|obtained|procured|bought|supplied)\b", re.I)
# "X from AXT and Sumitomo": the input ends at from/by, the capitalised rest are supplier names
SUPPLIED_BY = re.compile(r"\s+(?:(?:purchased|sourced|bought|obtained|supplied|provided|made|manufactured|produced)\s+)?(?:from|by)\s+(.*)$", re.I)
# "from suppliers such as Coherent", "from a limited number of suppliers, including AXT": what follows are supplier names
SUPPLIER_LEAD = re.compile(r"^(?:(?:a|an|the|our|various|several|multiple|numerous|certain|other|few|limited number of|number of|small number of|"
                           r"third[- ]party|outside|independent|key|major|leading|qualified|approved|domestic|foreign|international|global)\s+)*"
                           r"(?:suppliers?|vendors?|companies|manufacturers?|sources?|providers?|producers?)\b(?:\s*,?\s*(?:such as|including|like|e\.g\.,?)\s+)?", re.I)
NOT_NAME = re.compile(r"^(?:the\s+)?(?:US|U\.S\.|USA|United States|China|Japan|Korea|South Korea|Taiwan|Germany|Asia|Europe|India|Mexico|"
                      r"Canada|Russia|Ukraine|EU|UK|PRC|GAAP|IFRS|SEC|FASB|ASC|EPA|DOE|DOD|IRS|NYSE|NASDAQ)$|^(?:We|Our|The|These|This|Item|Note|Section|Part)\b")
NAMED = re.compile(r"\b(?:from|including|such as|by|with)\s+((?:[A-Z][A-Za-z0-9&\-]+\.?\s?){1,5}?)(?=[,;.)]|\s+(?:and|or|for|in|to|which)\b)")

def latest_annual(cik):
    sub = json.loads(fetch(f"https://data.sec.gov/submissions/CIK{str(cik).zfill(10)}.json"))
    r = sub["filings"]["recent"]
    for i, f in enumerate(r["form"]):
        if f in ("10-K", "20-F", "40-F"):
            return dict(form=f, date=r["filingDate"][i],
                        url=f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{r['accessionNumber'][i].replace('-', '')}/{r['primaryDocument'][i]}")
    return None

def _is_name(s):
    w = s.split()
    return 1 <= len(w) <= 5 and all(x[:1].isupper() or x[:1].isdigit() or x in ("&", "of", "de") for x in w) and not NOT_NAME.match(s)

def _items(chunk, names=None):
    """List items of an input-cue clause, lowercased. Supplier names cut off the items
    ("substrates from AXT and Sumitomo") are appended to names when a list is given."""
    chunk = re.sub(r"\([^)]*\)", " ", chunk)
    after_from = False
    for it in re.split(r",|;|\band\b|\bor\b|\bas well as\b|\betc\b", chunk):
        it = re.sub(r"^\s*(?:such as|including|includes|include|e\.g\.|for example|namely)\s+", "", it.strip(), flags=re.I)
        # 'specialty' is kept: it is what makes 'specialty steel' a non-commodity input
        it = re.sub(r"^\s*(?:the|certain|various|other|some|all|our|its|such|key|primary|principal|both|either)\s+", "", it.strip(), flags=re.I)
        it = re.sub(r"^\s*(?:primarily|mainly|principally|largely|mostly|typically|predominantly)\s+", "", it, flags=re.I)
        cut = SUPPLIED_BY.search(it)
        if cut:
            rest = cut.group(1).strip(" .:-")
            it = it[:cut.start()]
            lead = SUPPLIER_LEAD.match(rest)
            if lead: rest = rest[lead.end():].strip(" .:-")
            after_from = _is_name(rest) or bool(lead and not rest)
            if rest and _is_name(rest) and names is not None: names.append(rest)
        elif after_from and _is_name(it.strip(" .:-")):
            if names is not None: names.append(it.strip(" .:-"))
            continue
        else:
            after_from = False
        it = re.sub(r"\s+(?:used|which|that|for use|in our|to produce|for the).*$", "", it, flags=re.I)
        it = re.sub(r"\s+", " ", it).strip(" .:-\u201c\u201d\"'\u25cf")
        words = it.split()
        if not 1 <= len(words) <= 5 or not re.search(r"[a-z]", it) or STOP_ITEM.match(it): continue
        if all(w.lower() in GENERIC for w in words) or words[-1].lower() in ("costs", "cost", "value", "period", "quantities"): continue
        if re.search(r"\b(?:we|us|they|is|are|was|were|be|been|has|have|will|may|could)\b", it, re.I): continue
        if PREDICATE.search(it) or words[-1].lower() == "of": continue      # "steel and aluminum, both of which are ..."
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
            names = []
            for it in _items(chunk, names):
                if COMMODITY.match(it) and not SPECIALTY.search(it): continue
                if any(it == ph or re.search(r"\b" + re.escape(it) + r"\b", ph) for ph in vocab): continue
                hits.setdefault(("new", it), []).append(s.strip()[:500])
            for nm in names:
                named.add((nm, s.strip()[:500]))
        for m in NAMED.finditer(s):
            nm = m.group(1).strip()
            if (len(nm) > 3 or nm.isupper()) and nm.split()[0] not in ("We", "Our", "The", "In", "As", "Such", "These", "This", "Section", "Item", "Note") \
                    and not NOT_NAME.match(nm):      # short all-caps names count: "from AXT and"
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
    # (a person's rejection is not counted, so it is not undone on the next run); an input that is
    # already a node lower in the tree gets this parent as a second parent
    by = {}
    for p in c["proposals"]:
        if p.get("status") == "rejected": continue
        by.setdefault((p["parent"], p["input"]), set()).add(p["from_cik"])
    for (parent, inp), who in by.items():
        if len(who) < 2 or PREDICATE.search(inp): continue
        nid = re.sub(r"[^a-z0-9]+", "-", inp).strip("-")
        plvl = (node(c, parent) or {}).get("level", 1)
        child = node(c, nid)
        if not child:
            add_node(c, dict(id=nid, level=min(FLOOR, plvl + 1), parents=[parent], name=inp, phrases=[inp], priority="medium",
                             added_by="expand", what=f"input named by {len(who)} makers of {parent}"))
        elif parent not in child["parents"]:
            if nid == parent or child.get("level", 0) <= plvl: continue
            child["parents"].append(parent)
        for p in c["proposals"]:
            if p["parent"] == parent and p["input"] == inp and p.get("status") == "proposed": p["status"] = "promoted"
    c["runs"].append(dict(kind="expand", date=TODAY))
    save(sector, c)
    return c

# ---------------------------------------------------------------- report
def money(v):
    if v is None: return "unknown"
    return f"${v/1e9:.2f}B" if v >= 1e9 else f"${v/1e6:.0f}M"

def _sym_text(ex, sym):
    """A listing's symbol as labels show it: a US one in SEC's form (BRK.B -> BRK-B), a non-US one without a quote-site suffix
    (2330.TW on TWSE -> 2330)."""
    return ID.sec_symbol(sym) if ID.us_exchange(ex) else ID.home_symbol(sym)

def listing_label(m, tickers=()):
    """EXCHANGE:SYMBOL listings a research record names, paired (identity.research_listings): "CG / CGAU" on "TSX / NYSE"
    reads "TSX:CG / NYSE:CGAU", never the glued "TSX / NYSE:CG / CGAU". A record naming no venue gives its symbols ("AZAD");
    one whose only venue is a placeholder ("unknown (US)") gives "AZAD (exchange not confirmed)"; one whose symbols and
    venues cannot be paired (three symbols on two venues) gives the SEC tickers (tickers), else its symbols, and
    "listings unpaired". None when the record names no symbol."""
    pairs = ID.research_listings(m.get("ticker"), m.get("exchange"), m.get("listing"))
    if not pairs: return None
    venues = [e for e in ID._split(re.sub(r"\([^)]*\)", " ", str(m.get("exchange") or ""))) if not ID.placeholder_exchange(e)]
    notes = " ".join(re.findall(r"\(([^)]*)\)", f"{m.get('ticker') or ''} {m.get('exchange') or ''}"))
    flag = " (unverified)" if UNSURE.search(notes) else ""
    if len(venues) > 1 and not all(ex for ex, _ in pairs):
        # a quote-site suffix names the venue family: 2330.TW on "TWSE / NYSE" is TWSE:2330 (the NYSE line then has no symbol)
        fam = lambda sym: [v for v in venues if ID.symbol_families(sym) & ID.exchange_families(v)]
        if all(ex or len(fam(sym)) == 1 for ex, sym in pairs): pairs = [(ex or fam(sym)[0], sym) for ex, sym in pairs]
    if all(ex for ex, _ in pairs): return " / ".join(f"{ex}:{_sym_text(ex, sym)}" for ex, sym in pairs) + flag
    syms = " / ".join(dict.fromkeys(ID.home_symbol(sym) if ex is None else _sym_text(ex, sym) for ex, sym in pairs))
    if len(venues) > 1: return f"{' / '.join(tickers) if tickers else syms} (listings unpaired: {' / '.join(venues)})" + flag
    if m.get("exchange") and not venues: return f"{syms} (exchange not confirmed)"       # "unknown (US)" is not a venue
    labeled = [f"{ex}:{_sym_text(ex, sym)}" if ex else sym for ex, sym in pairs]
    return " / ".join(labeled) + flag

# a bracketed note in a research ticker or exchange that says the listing was not checked
UNSURE = re.compile(r"unverif|unconfirm|not confirmed|not checked|assum|tentative|uncertain|from (?:my )?knowledge", re.I)

def parent_text(pl):
    """A parent listing as a label shows it: each "VENUES:SYMBOL" piece whose several venues cannot be paired with its one
    symbol reads as listing_label reads it ("Euronext Brussels/Athens:CENER" -> "CENER (listings unpaired: Euronext Brussels
    / Athens)", R6: one form for the same company on every row); other pieces are kept."""
    out = []
    for x in re.split(r"\s+/\s+", str(pl or "").strip()):
        ex, _, sym = x.rpartition(":")
        venues = [v for v in ID._split(ex) if not ID.placeholder_exchange(v)] if ex else []
        out.append(f"{sym.strip()} (listings unpaired: {' / '.join(venues)})" if len(venues) > 1 and sym.strip() else x)
    return " / ".join(out)

_GROUP_WORDS = re.compile(r"\b(?:makers|suppliers|builders|entrants|smelters|producers|vendors|majors|players|for example|e\.g\.|etc\.?|others?|various)\b", re.I)

def group_name(name):
    """True for a maker name that names a group of companies rather than one ("Toyo Tanso, Tokai Carbon, SGL, ...", "Glencore
    / CMOC / ...", "In-house builders: ...", "Chinese rare-earth metal makers (for example ...)"): no listing or SEC coverage
    reason is given to it."""
    n = str(name or "")
    out = re.sub(r"\([^()]*\)", " ", n)
    if ":" in out or ";" in out or re.search(r"\s/\s", out) or _GROUP_WORDS.search(n): return True
    pieces = [x for x in re.split(r",", out) if x.strip() and not re.fullmatch(r"\s*(?:inc|ltd|co|corp|plc|llc|s\.?a|n\.?v|ag|se)\.?\s*", x.strip(), re.I)]
    return len(pieces) >= 3 or bool(re.search(r",\s*(?:and\s+)?[A-Z][\w&.-]+(?:\s+[A-Z][\w&.-]+)*\s*,", out))

def unverified_listing(m, idf=None):
    """"listing not verified (research names TSE)": the listing text of a maker the research calls public that has no CIK, no
    listing, no related company's listing and no symbol it can be paired with (its symbol is a placeholder or a phrase:
    "unverified", "(listed; code not verified, ...)"), naming only the venues the research gives that are known exchanges;
    "listing not verified" when it gives none (R6: such a row never reads a bare "public"). None for any other maker."""
    idf = idf or {}
    if str(m.get("status") or "").strip().lower() not in ("public", "listed") or group_name(m.get("name")): return None
    if idf.get("cik") or idf.get("listings") or idf.get("related_listings") or idf.get("parent_listing") or m.get("parent_listing"): return None
    if listing_label(m, idf.get("tickers") or ()) or any(isinstance(o, dict) and o.get("listing") for o in m.get("other_listings") or []): return None
    venues = []
    for v in ID._split(re.sub(r"\([^)]*\)", " ", str(m.get("exchange") or ""))):
        if not ID.placeholder_exchange(v) and ID.exchange_families(v) and v not in venues: venues.append(v)
    return "listing not verified" + (f" (research names {' / '.join(venues)})" if venues else "")

def listing(m, idf=None):
    """How a maker's listing reads on the site and in reports. idf: the maker's identity (maker_identity) when at hand.
      not investable          "not an investable equity (equity delisted 2025-01-23; reporting terminated 2025-02-03); parent
                              Euronext Amsterdam:APAM" for a CIK with an eligibility reason (identity.short_note: the equity
                              listing and the SEC reporting status, each with its date); a pending CIK reads "MKAR (proposed;
                              no exchange or periodic report on file)"
      a CIK with listings     its SEC-checked listings joined ("TSX:CG / NYSE:CGAU": the research listings paired by position,
                              a US one only when SEC gives it to the CIK, then SEC's own; never a debt or preferred line);
                              "parent NYSE:BRK-B / NYSE:BRK-A" for a subsidiary or acquired maker resolved to its owner's CIK
      else                    listing_label: the research listings paired by position, "TICKER (exchange not confirmed)" for a
                              placeholder venue, "... (listings unpaired: ...)" when they cannot be paired
      no symbol               a subsidiary's "parent EXCH:SYM", "named companies Nasdaq:CEPL, NYSE:TGEN" for a group row with
                              no listing of its own, else the status."""
    idf = idf or {}
    st = str(m.get("status") or "").strip().lower()
    if idf.get("related_listings"):
        # a private maker whose row carries another company's symbol (its buyer's): never its own listing
        rel = re.findall(r"\b((?:being |to be )?acquired by|merging with|owned by|subsidiary of|part of|via)\s+([^,;()]+?)\s*(?=[,;()]|$)", str(m.get("name") or ""), re.I)
        how = next((f"{a} {b}" for a, b in rel if re.search(r"acquired|merging|via", a, re.I)), f"{rel[-1][0]} {rel[-1][1]}" if rel else "")
        rl = " / ".join(idf["related_listings"])
        return f"{st or 'unknown'} ({how + ', ' + rl if how else 'listing of a related company: ' + rl})"
    src = idf if idf.get("listing_status") else (m if isinstance(m.get("listing_status"), dict) else {})
    ls, rs = src.get("listing_status") or {}, src.get("reporting_status") if isinstance(src.get("reporting_status"), dict) else None
    if ls.get("status") == "pending":
        return ID.status_note(ls)
    codes = [e["code"] for e in ID.eligibility(rs, ls, src.get("equity_reason"))]
    venues = f"; also listed on {', '.join(idf['other_venues'])} (symbol there not recorded)" if idf.get("other_venues") else ""
    if codes and idf.get("cik"):
        # the issuer's own live listings (its home exchanges; merge_identity puts another issuer's in parent_listing) stand,
        # with the SEC facts as their coverage reason (identity.home_listing_text); "parent" only of a different issuer
        own, parent = ID.own_listings(dict(idf, listings=list(idf.get("listings") or []) + list(idf.get("cik_home") or [])))
        txt = ID.home_listing_text(own, rs, ls, src.get("equity_reason"))
        if txt: return txt + (f"; parent {parent}" if parent else "")
    home = [x for x in idf.get("listings") or [] if not ID.us_exchange(x.split(":")[0]) and not ID.otc_venue(x.split(":")[0])]
    if codes and home and set(codes) <= {"NOT_REPORTING", "EQUITY_UNRESOLVED"} and (rs or {}).get("status") != "terminated" \
            and ls.get("status") == "unresolved":
        # a home-listed issuer whose SEC lines are no verified equity (an unsponsored ADR, a preferred ADS): its home listing
        # stands; the SEC finding is US-scoped
        sn = ID.short_note(rs, ls, src.get("equity_reason"))
        return " / ".join(home) + " (no verified US equity line" + (f"; {sn.replace('equity security unresolved', '').strip('; ')}" if sn and sn != "equity security unresolved" else "") + ")"
    if codes:
        s = f"not an investable equity ({ID.short_note(rs, ls, src.get('equity_reason')) or ls.get('status')})"
        pl = idf.get("parent_listing") or m.get("parent_listing")
        return s + (f"; parent {pl}" if pl else "")
    if idf.get("cik") and idf.get("listings"):
        main = [x for x in idf["listings"] if not re.match(r"(?i)OTC", x)]      # an OTC line is shown only when it is the only one
        # a subsidiary or acquired maker resolved to its owner's CIK (PCC to Berkshire Hathaway): the listing is the parent's
        sub = str(m.get("status") or "").strip().lower() in ("subsidiary", "acquired")
        return ("parent " if sub else "") + " / ".join(main or idf["listings"]) + venues
    sub = str(m.get("status") or "").strip().lower() in ("subsidiary", "acquired")
    if sub and (idf.get("parent_listing") or m.get("parent_listing")):
        return f"parent {parent_text(idf.get('parent_listing') or m.get('parent_listing'))}"
    lab = listing_label(m, idf.get("tickers") or ())
    # a subsidiary's research symbol is its parent's ("parent CENER (listings unpaired: Euronext Brussels / Athens)")
    if lab: return ("parent " if sub and "(listings unpaired: " in lab else "") + lab
    if idf.get("listings"): return " / ".join(idf["listings"])
    other = [o["listing"] for o in m.get("other_listings") or [] if isinstance(o, dict) and o.get("listing")]
    if other: return "named companies " + ", ".join(other)      # a composite row with no listing of its own
    return unverified_listing(m, idf) or m.get("status") or "unknown"

# a blank-check company (SPAC) is not a maker's parent before its merger closes
BLANK_CHECK = re.compile(r"\bACQUISITION\s+(?:CORP|CORPORATION|CO|COMPANY|INC|LTD|LIMITED|HOLDINGS?)\b|\bBLANK CHECK\b", re.I)

def _name_variants(name):
    """A research name and the company names inside it: the whole, a bracketed name ("Google (Alphabet)" -> Alphabet) and
    each "/" or ";" part ("Doncasters / DPC Holdings" -> DPC Holdings)."""
    s = str(name or "")
    out = [s] + re.findall(r"\(([^)]*)\)", s) + re.split(r"\s*[/;]\s*", re.sub(r"\([^)]*\)", " ", s))
    return list(dict.fromkeys(v.strip() for v in out if v and v.strip()))

def _alias_match(variant, sec_name):
    """Whether a research name is SEC's name for the company: the same words once legal forms are left out
    (identity.name_key), one name the other's first words ("Modexus" and "MODEXUS SOLUTIONS, INC."), or a short first word
    that is the initials of SEC's name ("GE Aerospace" and "GENERAL ELECTRIC CO"). A shared first word alone is not enough
    ("Rain Carbon" is not "Rain Enhancement Technologies")."""
    a, b = ID.name_key(variant).split(), ID.name_key(sec_name).split()
    if not a or not b: return False
    n = min(len(a), len(b))
    if a[:n] == b[:n]: return True
    return len(b) >= 2 and 2 <= len(a[0]) <= 4 and a[0] == "".join(w[0] for w in b)

def _sec_names(ident, cik):
    """SEC's current name for a CIK and its former names (submissions formerNames, when cached or readable)."""
    out = [ident.identity(cik).get("name") or ""]
    try: sub = ident.submissions(cik) or {}
    except Exception: sub = {}
    out += [x.get("name") or "" for x in sub.get("formerNames") or [] if isinstance(x, dict)]
    return [x for x in out if x]

def alias_cik(m, ident):
    """(cik, basis) for a maker with no resolved CIK whose research names a US symbol that SEC's ticker file gives a company
    with the maker's name, a name inside it, or a former SEC name of that company: "GE Aerospace" with NYSE:GE is CIK 40545
    (GENERAL ELECTRIC CO), "Google (Alphabet)" with GOOGL is 1652044, "Doncasters (DPC Holdings)" with DPC is 2107018,
    "Modine Manufacturing" with MOD is 67347 (MODEXUS SOLUTIONS, formerly MODINE MANUFACTURING CO). None when no symbol
    matches, when the symbols point to more than one CIK, for a pending CIK, or for a blank-check company (BLANK_CHECK). A
    subsidiary's symbol is its parent's and gives no CIK."""
    if str(m.get("status") or "").strip().lower() in ("subsidiary", "acquired"): return None
    hits = {}
    for ex, sym in ID.research_listings(m.get("ticker"), m.get("exchange"), m.get("listing")):
        if ex is not None and not ID.us_exchange(ex): continue
        if ex is None and not _us_listing(m): continue
        try: o = ident.owner(sym)
        except ID.IdentityUnavailable: return None
        if not o or o.get("pending") or BLANK_CHECK.search(o.get("name") or ""): continue
        names = _sec_names(ident, o["cik"])
        hit = next(((v, n) for v in _name_variants(m.get("name")) for n in names if _alias_match(v, n)), None)
        if hit:
            hits[str(int(o["cik"]))] = (f"{ID.TICKERS_SOURCE} gives {ID.sec_symbol(sym)} to CIK {int(o['cik'])} ({o['name']}); "
                                        f"research name {hit[0]!r} matches SEC name {hit[1]!r}")
    return next(iter(hits.items())) if len(hits) == 1 else None

def _conflict_note(x, m, ident):
    """The note of a research symbol that gives no CIK (D1): it names SEC's owner of the symbol as another company only when
    the names are clearly unrelated; otherwise it says the symbol is listed for that CIK and the maker's CIK is not resolved."""
    sym, ex = ID.sec_symbol(x.get("symbol")), x.get("exchange")
    if not x.get("sec_owner_cik"):
        venues = [v for v in ID._split(re.sub(r"\([^)]*\)", " ", str(m.get("exchange") or ""))) if not ID.placeholder_exchange(v)]
        where = "" if ex else (f" and its exchanges ({' / '.join(venues)}) are not paired with it" if venues else " and no exchange is stated")
        return f"{sym} is not in SEC's ticker file{where}; CIK not resolved for this maker"
    own = f"CIK {int(x['sec_owner_cik'])} ({x.get('sec_owner_name')})"
    related = any(_same_company(v, x.get("sec_owner_name")) or _same_company(x.get("sec_owner_name"), v) for v in _name_variants(m.get("name")))
    if related or not x.get("sec_owner_name"):
        return f"SEC's ticker file lists {sym} for {own}; CIK not resolved for this maker"
    return f"SEC's ticker file gives {sym} to {own}, another company; CIK not resolved for this maker"

_SEC_NAME = {}

def spac_of_another(m, cik, ident):
    """True when the CIK a maker carries is a blank-check company's (SEC's name: BLANK_CHECK, "Hall Chadwick Acquisition
    Corp") and the maker's own name is not that company's (identity.name_key of the name before any bracket): the maker is a
    company merging with the SPAC (REEcycle Holdings, Inc. via Hall Chadwick Acquisition Corp), whose CIK, tickers and
    securities are never the maker's own before the merger closes (R6)."""
    k = (id(ident), str(cik))
    if k not in _SEC_NAME or _SEC_NAME[k][0] is not ident:  # SEC's name of the CIK, read once for each identity
        try: _SEC_NAME[k] = (ident, ident.identity(cik).get("name") or "")
        except Exception: return False
    name = _SEC_NAME[k][1]
    if not BLANK_CHECK.search(name): return False
    head = re.split(r"[(/;,]", str(m.get("name") or ""), maxsplit=1)[0]
    return not (ID.name_key(head) and ID.name_key(head) == ID.name_key(name))

_CIK_HOME = {}
def cik_home_listings(ident=None):
    """{cik: [home listing]}: every listing outside the US (identity.home_listings) that any maker row of any chain names for
    a CIK, so each row of the CIK shows the issuer's live listing (Infineon, CIK 1107457: XETRA:IFX, named on one row only).
    Built once per process."""
    ident = ident or ID.default()
    if id(ident) in _CIK_HOME: return _CIK_HOME[id(ident)]
    out = {}
    for s_ in config.chain_sectors():
        for c in chains(s_):
            for m in c.get("makers") or []:
                if m.get("verdict") == "drop": continue
                idf = maker_identity(m, ident)
                if not idf.get("cik"): continue
                own, _ = ID.own_listings(idf)
                for x in ID.home_listings(own):
                    if x not in out.setdefault(idf["cik"], []): out[idf["cik"]].append(x)
    _CIK_HOME[id(ident)] = out
    return out

def maker_identity(m, ident=None, conflicts=False):
    """The SEC identity a maker carries on the site (D1), so pages never read a ticker out of the listing text:
      cik             the maker's CIK (resolve()), digits without leading zeros, or None
      tickers         only the US tickers SEC's company_tickers_exchange.json gives that CIK, the equity ticker first (none
                      for a CIK SEC lists no ticker for, for a delisted, pending or unlisted equity, and for a maker without
                      a CIK)
      listings        EXCHANGE:SYMBOL of each known listing: the research record's non-US listings and SEC's own equity
                      lines (a line typed preferred, debt, warrant, right or unit, or of unknown type, is not a listing)
      parent_listing  a subsidiary's or acquired maker's parent listing ("Euronext Amsterdam:APAM"); never a ticker
      securities      each SEC line of the CIK: ticker, exchange, listing, security_type and the filing that types it
                      (identity.ticker_labels shows "GOOGM (preferred)", "GOOGN (type unknown)")
      listing_status, reporting_status, equity_ticker, equity_reason
                      identity.compact_record for a maker with a CIK (the equity class's listing, the issuer's SEC reporting,
                      the quote key and why there is none), else None
    Research symbols SEC gives another CIK, or does not list, are left out (engine.valuation.backlog.merge_identity, the
    rule the backlog screen uses). Verified from SEC's files; no network request beyond the cached ticker file and
    submissions. A maker resolve() gives no CIK takes the CIK SEC's ticker file gives its US symbol when SEC's name for that
    company is the maker's own or a name inside it (alias_cik: GE Aerospace with NYSE:GE is CIK 40545); cik_basis then says
    so. A symbol left out without a CIK is noted "CIK not resolved for this maker", naming SEC's owner as another company
    only when the names are unrelated (_conflict_note).
    conflicts: also return ticker_conflicts (those left-out symbols, for research/identity/conflicts.md)."""
    from engine.valuation import backlog as BL
    ident = ident or ID.default()
    try: cik = str(int(resolve(dict(m)).get("cik")))
    except (TypeError, ValueError): cik = None
    basis = None
    if not cik:
        hit = alias_cik(m, ident)
        if hit: cik, basis = hit
    spac = cik if cik and spac_of_another(m, cik, ident) else None
    if spac: cik = None                 # R6: a SPAC's CIK is never the maker's own (REEcycle and Hall Chadwick, CIK 2079013)
    e = dict(tickers=list(ident.identity(cik)["tickers"]) if cik else [], listings=[], parent_listing=None, ticker_conflicts=[])
    BL.merge_identity(e, m, cik, ident)
    if spac and not e.get("related_listings"):
        # the research names none of the SPAC's symbols: its SEC lines, each typed, as a related party's
        idn = ident.identity(spac)
        for t, x in zip(idn["tickers"], idn["exchanges"]):
            e.setdefault("related_listings", []).append(f"{x or 'US'}:{t} (SPAC; {BL._line_type(ident, spac, t)})")
    if e.get("related_listings") and not e["listings"] and (spac or str(m.get("status") or "").strip().lower() not in ("public", "subsidiary", "acquired")):
        # the row's CIK is the company its symbol is marked as ("UUUU (buyer)": Energy Fuels for Vacuumschmelze): the maker
        # has no CIK, ticker or listing of its own; the buyer's listing is kept as a related party's
        out = dict(cik=None, tickers=[], listings=[], parent_listing=None, securities=[], listing_status=None, reporting_status=None,
                   equity_ticker=None, equity_reason=None, related_listings=e["related_listings"])
        return dict(out, ticker_conflicts=e["ticker_conflicts"]) if conflicts else out
    if cik:
        idn = ident.identity(cik)
        for t, x in zip(idn["tickers"], idn["exchanges"]): BL._add_listing(e, x or "US", t)
    else:
        for x in e["ticker_conflicts"]:
            if not str(x.get("note") or "").startswith("a subsidiary's"): x["note"] = _conflict_note(x, m, ident)
    x = ID.compact_record(ident.record(cik)) if cik else {}
    if x.get("equity_reason") in ("EQUITY_DELISTED", "EQUITY_PENDING", "EQUITY_NOT_LISTED"): e["tickers"] = []
    # only the equity classes SEC's cover pages type common, ordinary, ADS or LP units are the company's listings (NYSE:BRK-B
    # and NYSE:BRK-A); a line typed debt, preferred, warrant, right or unit (NYSE:CODI-PB), or one no cover page types
    # (Nasdaq:GOOGN, Nasdaq:SMCIP), is not; a non-US listing from the research record stays
    sec = [s for s in x.get("securities") or [] if s.get("ticker")]
    other = {str(s["ticker"]).upper() for s in sec if s.get("security_type") not in ID.EQUITY_TYPES}
    if other: e["listings"] = [l for l in e["listings"] if l.rpartition(":")[2].upper() not in other]
    out = dict(cik=cik, tickers=e["tickers"], listings=e["listings"], parent_listing=e["parent_listing"],
               # each SEC line with its type and the cover page or Form 25 that shows it, so a page labels every ticker
               securities=[{k: s.get(k) for k in ("ticker", "exchange", "listing", "security_type", "source")} for s in sec] if cik else [],
               **{k: x.get(k) for k in ("listing_status", "reporting_status", "equity_ticker", "equity_reason")})
    if basis: out["cik_basis"] = basis
    if e.get("other_venues"): out["other_venues"] = e["other_venues"]
    return dict(out, ticker_conflicts=e["ticker_conflicts"]) if conflicts else out

IDENTITY_ROW_KEYS = ("listing_status", "reporting_status", "securities", "equity_ticker", "equity_reason")
_LEGACY_CHECK = re.compile(r"company_tickers(?:_exchange)?\.json|\b(?:deregistered|registration withdrawn|exchange not stated|"
                           r"not listed|delisted|listed on|no ticker)\b|^\s*Filings:|"
                           r"^\s*(?:[\w/-]+ \d{10}-\d{2}-\d{6} \(\d{4}-\d{2}-\d{2}\)[.;]?\s*)+$", re.I)

ENGINE_CHECK = ("SEC: CIK", "SEC (read", "SEC SEC")

def _sec_written(m):
    """True for a maker row that carries SEC identity written by the engine: any A2 field, a legacy single listing_status,
    or a listing_check the engine wrote ("SEC: CIK ...", or the older "SEC (read ...)" and "SEC SEC
    company_tickers_exchange.json ..."). Research rows with no such field keep their own words."""
    lc = str(m.get("listing_check") or "")
    return any(m.get(k) is not None for k in IDENTITY_ROW_KEYS) or lc.startswith(ENGINE_CHECK)

def sync_identity(c, ident=None, all_rows=False):
    """Every maker row of chain c with a CIK and SEC identity written by the engine (_sec_written; every CIK row with
    all_rows) carries SEC's identity in the A2 fields (identity.compact_record: the equity class's listing_status, the
    issuer's reporting_status, its securities, equity_ticker and equity_reason), replacing a row written before them (one
    listing_status for both facts: "deregistered" from a Form 15, "withdrawn" from an RW), and a listing_check that states
    both facts with their filings. The research sentences of the old listing_check that are not about SEC's listing are kept
    after it. Returns the number of rows changed."""
    ident = ident or ID.default()
    n = 0
    for m in c["makers"]:
        try: cik = str(int(m.get("cik")))
        except (TypeError, ValueError): continue
        if not (all_rows or _sec_written(m)): continue
        rec = ident.record(cik)
        x = ID.compact_record(rec)
        new = {k: x.get(k) for k in IDENTITY_ROW_KEYS}
        note = ID.identity_note(rec.get("reporting_status"), rec.get("listing_status"), rec.get("equity_reason")) or "no SEC identity found"
        # no read date: the facts carry their filings, and the SEC files' vintage is recorded once per file (identity_source)
        keep = [t for t in ID_SENTENCE.split(str(m.get("listing_check") or "")) if t.strip() and not _LEGACY_CHECK.search(t)
                and not t.startswith(ENGINE_CHECK)]
        check = f"SEC: CIK {cik} ({rec.get('name') or 'name unknown'}); {note}." + (" " + " ".join(keep) if keep else "")
        if any(m.get(k) != v for k, v in new.items()) or m.get("listing_check") != check:
            m.update(new); m["listing_check"] = check; n += 1
    return n

ID_SENTENCE = re.compile(r"(?<=[.;])\s+(?=[A-Z])")

def small_caps(c, cap=2e9):
    out = []
    for m in c["makers"]:
        if m.get("status") != "public" or m.get("verdict") == "drop": continue
        if m.get("market_cap_usd") is None or m["market_cap_usd"] < cap:
            out.append(m)
    return sorted(out, key=lambda m: (m.get("verdict") != "keep", m.get("market_cap_usd") or 9e18))

def _tag(cls): return f" [{cls}]" if cls else ""

def _discovery_sections(c):
    """Report sections for researched nodes: ten attributes with class tags, the upstream tree, the shortlist."""
    L = []
    rn = [n for n in c["nodes"] if n.get("researched")]
    if not rn: return L
    L += ["## Researched nodes: ten attributes", "",
          "Tags give the evidence class of each claim: verified (a fact from a primary source read), calculated (arithmetic on verified inputs), "
          "management_projection (the company's own target), hypothesis (anything else), unknown (not found).", ""]
    for n in sorted(rn, key=lambda n: (n.get("level", 9), n["id"])):
        cc = n.get("class_counts") or {}
        L += [f"### L{n.get('level')} {n['name']} (`{n['id']}`)", "",
              "Claims by class: " + (", ".join(f"{k} {v}" for k, v in cc.items() if v) or "none") + (" | terminal: " + (n["terminal"].get("reason") or "yes") if (n.get("terminal") or {}).get("is_terminal") else "") +
              (f" | priority {n['priority']}" if n.get("priority") else ""), ""]
        for a in node_attrs(c, n):
            L.append(f"{a['n']}. **{a['label']}**: " + " ".join(f"{i['text']}{_tag(i['cls'])}" + (f" <{i['url']}>" if i.get("url") else "") + ";" for i in a["items"]).rstrip(";"))
        for w in n.get("warnings") or []: L.append(f"- Import warning: {w}")
        L.append("")
    L += ["## Upstream tree", "", "Every node from end demand down; researched nodes are marked, terminal ones give the reason, and branches the run did not follow say why.", ""]
    kids, seen = {}, set()
    for n in c["nodes"]:
        for p in n.get("parents") or ["L0"]: kids.setdefault(p, []).append(n)
    unx = {}
    ux = {u.get("id"): u for u in c.get("unexplored") or []}
    for u in c.get("unexplored") or []: unx.setdefault(u.get("parent"), []).append(u)
    def walk(pid, depth):
        for n in sorted(kids.get(pid, []), key=lambda n: (n.get("level", 9), n["name"])):
            t = n.get("terminal") or {}
            tag = "researched" if n.get("researched") else "not researched"
            if t.get("is_terminal"): tag += f"; terminal: {t.get('reason') or 'no reason given'}"
            if n.get("constrained"): tag += f"; constrained: {n['constrained']}"
            if n["id"] in ux: tag += f"; not followed: {ux[n['id']].get('reason')}"
            L.append(f"{'  ' * depth}- L{n.get('level', '?')} {n['name']} `{n['id']}` ({tag})" + (" (seen above)" if n["id"] in seen else ""))
            if n["id"] in seen: continue
            seen.add(n["id"])
            walk(n["id"], depth + 1)
            for u in unx.get(n["id"], []):
                if not node(c, u.get("id")): L.append(f"{'  ' * (depth + 1)}- unexplored: {u.get('name')} `{u.get('id')}` ({u.get('reason')})")
    walk("L0", 0)
    L.append("")
    s = c.get("shortlist") or {}
    if s.get("candidates"):
        L += ["## Shortlist: public suppliers worth a full evaluation", "", "| Company | Listing | Market cap (date) | Evidence strength | Nodes | Why | Open questions |", "|---|---|---|---|---|---|---|"]
        rank = {"strong": 0, "moderate": 1, "weak": 2}
        for cd in sorted(s["candidates"], key=lambda x: (rank.get(x.get("evidence_strength"), 3), x.get("name") or "")):
            lst = ":".join(x for x in (cd.get("exchange"), cd.get("ticker")) if x) or "unknown"
            L.append(f"| {cd.get('name')}{' (dropped by a verifier)' if cd.get('verifier_dropped') else ''}{' (new to the engine)' if cd.get('new_to_engine') else ''} | {lst} | "
                     f"{money(cd.get('market_cap_usd'))} ({cd.get('market_cap_date') or '-'}) | {cd.get('evidence_strength')} | {', '.join(cd.get('node_ids') or [])} | "
                     f"{(cd.get('why') or '')[:300]} | {'; '.join(cd.get('open_questions') or [])[:200]} |")
        L.append("")
    for k, lab in (("private_watch", "Private makers to watch"), ("rejected", "Rejected")):
        if s.get(k): L += [f"### {lab}", ""] + [f"- {x.get('name')}" + (f" ({x['owner']})" if x.get("owner") else "") + f": {x.get('why')}" for x in s[k]] + [""]
    if s.get("chain_findings"): L += ["### Chain findings", ""] + [f"- {x}" for x in s["chain_findings"]] + [""]
    return L

def _connection_sections(c):
    cn = c.get("connections") or {}
    L = []
    if cn.get("walkthrough") or cn.get("bottlenecks") or cn.get("surprises"):
        L += ["", "## How it fits together", ""]
        if cn.get("walkthrough"): L += [cn["walkthrough"], ""]
        if cn.get("bottlenecks"):
            L += ["### Bottlenecks", ""] + [f"- `{b.get('node_id')}`: {b.get('why')}{_tag(b.get('class'))}" for b in cn["bottlenecks"] if isinstance(b, dict)] + [""]
        if cn.get("surprises"):
            L += ["### Surprises", ""] + [f"- {x}" for x in cn["surprises"]] + [""]
    from engine.discovery import connections as CN
    try:
        other = [dict(x, sector=s) for s in config.chain_sectors() for x in chains(s) if x["chain"] != c["chain"]]
    except OSError: other = []
    X = CN.compute([c] + other)
    mine = [(n, X["node_links"].get(f"{c['chain']}/{n['id']}")) for n in c["nodes"]]
    mine = [(n, ls) for n, ls in mine if ls]
    if mine:
        L += ["## Connections to other chains", ""]
        for n, ls in mine:
            L.append(f"- **{n['name']}** (`{n['id']}`)")
            for l in ls:
                L.append(f"  - {CN.RELATION_TEXT.get(l['relation'], l['relation'])}: {l['name']} in {l['chain']} (`{l['node_id']}`) [{l['class']}, {l['source']}]"
                         + (f". {l['explanation']}" if l["explanation"] else ""))
        L.append("")
    return L

def listing_with_coverage(m, idf, ident=None):
    """A maker's listing as the site's maker table shows it (web/lib/companies.ts makerListingText), for the chain reports:
    listing() with the issuer's home listings for a CIK (cik_home_listings), and, for a row with no CIK that names a live
    listing outside the US (or a public company whose listing is not verified), the SEC ticker file's coverage reason
    (connections.row_coverage, R5 F3): "TSE:7011 (not in SEC's ticker file (...))", "EPA:SAF (not in ...)", "AZAD (listings
    unpaired: NSE / BSE); not in ...", "listing not verified (research names TSE); not in ..." (R6)."""
    from engine.discovery import connections as CN
    idf = idf or {}
    lab = listing(m, dict(idf, cik_home=cik_home_listings(ident).get(idf.get("cik"), [])) if idf.get("cik") else idf)
    if idf.get("cik"): return lab
    cov = CN.row_coverage(m, idf, ident)
    if not cov: return lab
    home = ID.home_listings(idf.get("listings") or [])
    return " / ".join(home) + f" ({cov})" if home else f"{lab}; {cov}"

def report(sector, chain):
    """research/chains/<chain>.md from the public copy of the chain, and the full report under private/."""
    c = load(sector, chain)
    out = os.path.join(config.ROOT, "research", "chains"); os.makedirs(out, exist_ok=True)
    p = os.path.join(out, f"{chain}.md")
    LIC.write_text_split(p, _report_text(sector, chain, c), _report_text(sector, chain, LIC.public_copy(c)))
    return p

def _report_text(sector, chain, c):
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
    L += _connection_sections(c)
    ident = ID.default()
    idfs = {}
    def lst(m):                    # the maker's listing checked against SEC's files (maker_identity), as the site shows it
        k = id(m)
        if k not in idfs: idfs[k] = maker_identity(m, ident)
        return listing_with_coverage(m, idfs[k], ident)
    L += ["", "## Public small and unknown-cap makers (under $2B)", "", "| Company | Listing | Market cap (date) | Node | Verdict | Makes | Evidence |", "|---|---|---|---|---|---|---|"]
    for m in small_caps(c):
        ev = (m.get("product_evidence") or (m.get("evidence") or [{}])[0]) or {}
        L.append(f"| {m['name']} | {lst(m)} | {money(m.get('market_cap_usd'))} ({m.get('market_cap_date') or '-'}) | {m['node_id']} | "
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
                L.append(f"| {m['name']} | {m.get('country') or ''} | {lst(m)} | {money(m.get('market_cap_usd'))} | {m.get('verdict')} | "
                         f"{(m.get('position') or '')[:80]} | {ag[:160]} |")
        L.append("")
    L += _discovery_sections(c)
    hs, H = _hypotheses(c)
    if hs:
        L += ["## Bottleneck hypotheses", "", "Written in the form: demand in units, content per unit, number of qualified makers, then one candidate "
              "with its market cap, capacity and agreements. The top three by rank were each given to a skeptic told to refute them. "
              "A refuted hypothesis is kept as a record of what does not hold.", ""]
        for h in hs:
            rv = h.get("review")
            tag = "not reviewed" if rv is None else (f"refuted by skeptic (confidence {rv.get('revised_confidence')})" if rv.get("refuted")
                                                      else f"survived skeptic (confidence {rv.get('revised_confidence')})")
            L += [f"### {h.get('rank')}. {h.get('id')}: {tag}; evidence {h.get('evidence_quality')}", "", h.get("statement", ""), ""]
            L.append(f"- Path: {' > '.join(h.get('chain_path') or [])}")
            for k, lab in (("demand", "Demand"), ("content", "Content per unit")):
                d = h.get(k) or {}
                if d: L.append(f"- {lab}: {d.get('text', '')} ({d.get('source', '')[:300]})")
            q = h.get("qualified") or {}
            if q: L.append(f"- Qualified makers: {q.get('count')}: {', '.join(q.get('names') or [])}")
            cd = h.get("candidate") or {}
            if cd:
                mk = _cand_maker(c, cd)
                cap = (mk or {}).get("market_cap_usd") or cd.get("market_cap_usd")
                when = (mk or {}).get("market_cap_date") if (mk or {}).get("market_cap_usd") else cd.get("market_cap_date")
                chk = (mk or {}).get("market_cap_checked")
                L.append(f"- Candidate: {cd.get('name')} ({cd.get('exchange') or ''}:{cd.get('ticker') or ''}), market cap {money(cap)}"
                         + (f" ({when})" if when else "") + ("" if cap is None else (" [source re-opened]" if chk else " [source not re-opened]")))
                if cd.get("capacity"): L.append(f"  - Capacity: {cd['capacity']}")
                if cd.get("agreements"): L.append(f"  - Agreements: {cd['agreements']}")
                for vc in (mk or {}).get("verified_claims") or []:
                    L.append(f"  - Check ({vc['verdict']}): {vc['claim']}: {vc['finding'][:400]}")
            if h.get("profit_impact"): L.append(f"- Profit impact: {h['profit_impact']}")
            if h.get("unknowns"): L.append(f"- Unknown: {'; '.join(h['unknowns'])}")
            if h.get("falsifiers"): L.append(f"- Would be disproved by: {'; '.join(h['falsifiers'])}")
            if rv:
                for pr in (rv.get("problems") or [])[:4]: L.append(f"- Skeptic: {pr[:600]}")
            L.append("")
        for k, lab in (("fully_priced", "Real bottleneck, but priced in"), ("cheap_no_moat", "Cheap, but no moat")):
            if H.get(k):
                L += [f"### {lab}", ""] + [f"- {x.get('name')}: {x.get('why')}" for x in H[k]] + [""]
        if H.get("evidence_gaps"):
            L += ["### Evidence gaps", ""] + [f"- {g}" for g in H["evidence_gaps"]] + [""]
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
    return "\n".join(L) + "\n"

# ---------------------------------------------------------------- verified facts
def _symbol(t):
    """'NYSE:DPC' -> 'DPC'; 'TPEx:3081' -> '3081'; 'TXSE:CECO (was NASDAQ:CECO ...)' -> 'CECO'."""
    t = (t or "").split("(")[0].strip()
    t = t.split(":")[-1].strip()
    return re.sub(r"\..*$", "", t).upper()

def _families(t, exchange=None):
    """Exchange families of a verified record's ticker text ('TPEx:4971 (4971.TWO)' -> {TW}, 'SOI (Euronext Paris)' -> {FR},
    'TSEM (NASDAQ; also listed on TASE)' -> {US, IL}) and of an exchange field; empty when none is named."""
    t = t or ""
    head = t.split("(")[0].strip()
    fams = set(ID.exchange_families(exchange))
    if ":" in head: fams |= ID.exchange_families(head.split(":")[0])
    else:
        p = re.match(r"[^(]*\(([^)]*)\)", t)
        if p: fams |= ID.exchange_families(p.group(1))
    for x in re.findall(r"[A-Za-z0-9]+\.[A-Za-z]{1,3}\b", t): fams |= ID.symbol_families(x)
    return fams

def _maker_listings(m):
    """[(symbol without suffix, exchange families)] of a maker's ticker and exchange fields."""
    out = []
    for ex, sym in ID.research_listings(m.get("ticker"), m.get("exchange")):
        out.append((re.sub(r"\..*$", "", sym).upper(), set(ID.exchange_families(ex)) | ID.symbol_families(sym)))
    return out

def _matches(m, v):
    """Whether verified record v is about maker m. A symbol counts only on the same exchange family (a verified TPEx:4971
    is not the TSE maker 4971; XETRA MTX is not NYSE MTX); when either side names no exchange the symbol is not compared
    and the names decide: the same normalized name (or one a prefix of the other, six letters or more), or the same symbol
    with names that are the same company (_same_company)."""
    sym, fv = _symbol(v.get("ticker")), _families(v.get("ticker"), v.get("exchange"))
    same_sym, ml = False, _maker_listings(m)
    for mt, fm in ml if sym and len(ml) == 1 else ():          # a maker naming several symbols (a composite row) is matched by name
        if mt != sym: continue
        if fv and fm:
            if fv & fm: return True
        else: same_sym = True
    a, b = norm(m.get("name")), norm(v.get("name"))
    if a and b and (a == b or (min(len(a), len(b)) >= 6 and (a.startswith(b) or b.startswith(a)))): return True
    return same_sym and _same_company(m.get("name"), v.get("name"))

def apply_verified(sector, path):
    """Merge a verification record (research/chains/verified_claims.json) into every chain's makers:
    dated market cap with its method and whether a second agent could re-open the source, and claim checks."""
    V = LIC.read_json(path)
    comps = V.get("companies") or []
    for c in chains(sector):
        n = 0
        for m in c["makers"]:
            for v in comps:
                if not _matches(m, v): continue
                mc = v.get("market_cap") or {}
                rc = (v.get("recheck") or {}).get("checks") or []
                held = [x["holds"] for x in rc if "market" in (x.get("item") or "").lower()]
                if mc.get("value_usd") and (not m.get("market_cap_date") or (mc.get("date") or "") >= m["market_cap_date"]):
                    m.update(market_cap_usd=mc["value_usd"], market_cap_date=(mc.get("date") or "")[:10],
                             market_cap_source=((mc.get("source") or {}).get("url")), market_cap_method=mc.get("method"),
                             market_cap_checked=bool(held) and all(held))
                if v.get("listed") is False: m["status"] = m.get("status") if m.get("status") in ("private", "subsidiary") else "private"
                m["verified_claims"] = [dict(claim=x["claim"], verdict=x["verdict"], finding=x["finding"],
                                             url=(x.get("source") or {}).get("url")) for x in v.get("claims") or []]
                m["verified_on"] = V.get("generated")
                n += 1
                break
        c["runs"].append(dict(kind="verified", date=TODAY, source=repo_path(path), makers=n))
        save(sector, c)

def _hypotheses(c):
    H = c.get("hypotheses") or {}
    hs = sorted((H.get("hypotheses") if isinstance(H, dict) else H) or [], key=lambda h: h.get("rank", 99))
    revs = [r for r in c.get("reviews") or [] if isinstance(r, dict)]
    by_id = {str(r["id"]): r for r in revs if r.get("id") is not None}
    out = []
    for i, h in enumerate(hs):
        h = dict(h)
        rv = by_id.get(str(h.get("id"))) if by_id else (revs[i] if i < len(revs) else None)
        if rv is not None: h["review"] = rv
        out.append(h)
    return out, (H if isinstance(H, dict) else {})

def _cand_maker(c, cand):
    if not cand: return None
    # the candidate's exchange goes along, so its symbol is compared on that exchange family (AMG on Euronext Amsterdam)
    return next((m for m in c["makers"] if _matches(m, dict(name=cand.get("name"), ticker=cand.get("ticker"), exchange=cand.get("exchange")))), None)

SHORT = {"optical": "Optical interconnect", "gas-turbines": "Gas turbines", "electrical-distribution": "Electrical distribution",
         "cooling": "Cooling", "ai-chips": "AI chips", "aero-engines": "Jet engines",
         "rare-earth-magnets": "Rare-earth magnets"}

def _agreements(m):
    ag = m.get("agreements") or []
    if isinstance(ag, str): return ag
    return "; ".join(" ".join(str(a.get(k) or "") for k in ("kind", "counterparty", "date", "value")).strip() for a in ag)

def export_site(sector, ident=None):
    """Write sectors/<sector>/site/chains.json for the page: nodes, makers and reviewed hypotheses per chain. ident: the SEC
    identity for the makers' tickers and listing status (default ID.default())."""
    from engine.discovery import connections as CN
    ident = ident or ID.default()
    allc = []
    for s in sorted(set(config.chain_sectors()) | {sector}):
        for c in chains(s):
            if any(x["chain"] == c["chain"] for x in allc):
                print(f"warning: chain {c['chain']!r} exists in sectors {[x['sector'] for x in allc if x['chain'] == c['chain']][0]!r} and {s!r}; the {s!r} one is skipped", file=sys.stderr); continue
            allc.append(dict(c, sector=s))
    allc.sort(key=lambda c: CN.chain_rank(c["chain"]))
    X = CN.compute(allc)
    from engine.discovery import quality as Q
    known, audit = Q.known_nodes(allc), Q.load_audit()
    out = []
    for c in allc:
        mk = [m for m in c["makers"] if m.get("verdict") != "drop"]
        fidx = Q.filing_index(c["sector"], c["chain"])
        conf = [Q.confidence(m, fidx) for m in mk]
        met = Q.metrics(c, c["sector"], fidx, known)
        confirmed = {}
        for m, r in zip(mk, conf):
            if r["level"] in ("filing", "company"): confirmed[m.get("node_id")] = confirmed.get(m.get("node_id"), 0) + 1
        nodes = []
        for n in c["nodes"]:
            ms = [m for m in mk if m.get("node_id") == n["id"]]
            nodes.append(dict(id=n["id"], name=n["name"], explain=n.get("explain") or n.get("what") or None,
                              links=X["node_links"].get(f"{c['chain']}/{n['id']}", []),
 level=n.get("level"), priority=n.get("priority"), parents=n.get("parents"),
                              content_per_parent=n.get("content_per_parent"), constraint=n.get("constraint"), substitution=n.get("substitution"),
                              known_makers=[re.sub(r"\s*\[src\]", "", k) for k in n.get("known_makers") or []],
                              qualified_count=n.get("qualified_count"), makers=len(ms), makers_confirmed=confirmed.get(n["id"], 0),
                              researched=bool(n.get("researched")), kind=n.get("kind"), terminal=n.get("terminal"), class_counts=n.get("class_counts"),
                              attrs=node_attrs(c, n, ident) if n.get("researched") else [],
                              children=[dict(id=k["id"], name=k["name"], kind=k.get("kind"), terminal=bool((k.get("terminal") or {}).get("is_terminal")),
                                             terminal_reason=(k.get("terminal") or {}).get("reason"), researched=bool(k.get("researched")))
                                        for k in c["nodes"] if n["id"] in (k.get("parents") or [])],
                              unexplored=[dict(name=u.get("name"), reason=u.get("reason")) for u in c.get("unexplored") or [] if u.get("parent") == n["id"] and not node(c, u.get("id"))],
                              # an unknown market cap is not small: it is counted apart
                              small=sum(1 for m in ms if m.get("status") == "public" and m.get("market_cap_usd") is not None and m["market_cap_usd"] < 2e9),
                              unknown_cap=sum(1 for m in ms if m.get("status") == "public" and m.get("market_cap_usd") is None)))
        makers = []
        for m, cf in zip(mk, conf):
            ev = m.get("product_evidence") or (m.get("evidence") or [{}])[0] or {}
            idf = maker_identity(m, ident)
            idf_l = dict(idf, cik_home=cik_home_listings(ident).get(idf.get("cik"), [])) if idf.get("cik") else idf
            makers.append(dict(confidence=cf["level"], confidence_basis=cf["basis"], confidence_url=cf["url"],
                               confidence_quote=(cf["quote"] or "")[:300] or None, conflict=cf["conflict"], spot_check=cf.get("spot_check"), node_id=m.get("node_id"), name=m.get("name"),
                               label=m.get("label") if m.get("split_from") else None, country=m.get("country"), listing=listing(m, idf_l),
                               **idf,
                               status=m.get("status"), market_cap_usd=m.get("market_cap_usd"), market_cap_date=m.get("market_cap_date"),
                               market_cap_checked=m.get("market_cap_checked"), verified=len(m.get("verified_claims") or []),
                               verdict=m.get("verdict"), makes=m.get("makes") or m.get("position"), url=ev.get("url"), agreements=_agreements(m)))
        hs, H = _hypotheses(c)
        for h in hs:
            mk = _cand_maker(c, h.get("candidate"))
            if mk and mk.get("market_cap_usd"):
                h["candidate"] = dict(h["candidate"], market_cap_usd=mk["market_cap_usd"], market_cap_date=mk.get("market_cap_date"),
                                      market_cap_checked=mk.get("market_cap_checked"))
            if mk and mk.get("verified_claims"): h["verified_claims"] = mk["verified_claims"]
        cn = c.get("connections") or {}
        out.append(dict(chain=c["chain"], sector=c["sector"], walkthrough=cn.get("walkthrough") or None,
                        bottlenecks=[b for b in cn.get("bottlenecks") or [] if isinstance(b, dict)],
                        surprises=[x for x in cn.get("surprises") or [] if isinstance(x, str)], short=SHORT.get(c["chain"], c["title"]), title=c["title"], updated=c["updated"],
                        end_demand=c.get("end_demand") or [], nodes=nodes, makers=makers, hypotheses=hs,
                        start_company=(H.get("start_company") if isinstance(H, dict) else None),
                        fully_priced=(H.get("fully_priced") if isinstance(H, dict) else None),
                        cheap_no_moat=(H.get("cheap_no_moat") if isinstance(H, dict) else None),
                        gaps=c.get("gaps"), customer_investments=c.get("customer_investments"),
                        quality=Q.summary(met, Q.audit_rows_for(audit, c["chain"]))))
    p = os.path.join(config.sector_dir(sector), "site", "chains.json")
    from engine.discovery import candidates as CD      # imported here: candidates imports this module
    os.makedirs(os.path.dirname(p), exist_ok=True)
    # the SEC files the makers' identity comes from, with the day the ticker file was read: once here, never on a status
    LIC.write_split(p, dict(generated=TODAY, identity_source=ID.identity_source(ident), chains=out, candidates=CD.site_rows(),
                            connections=dict(links=X["links"], pairs=X["pairs"], companies=X["companies"])), indent=1, ensure_ascii=False)
    return p

def main(argv=None):
    ap = argparse.ArgumentParser(description="Recursive supply-chain discovery")
    ap.add_argument("cmd", choices=["import", "discovery", "sec", "expand", "report", "grow", "site", "verified"])
    ap.add_argument("sector"); ap.add_argument("chain", nargs="?"); ap.add_argument("path", nargs="?")
    ap.add_argument("--nodes", default="")
    ap.add_argument("--limit", type=int, default=8)
    a = ap.parse_args(argv)
    ids = [x for x in a.nodes.split(",") if x] or None
    if a.cmd == "site":
        print(export_site(a.sector)); return
    if a.cmd == "verified":      # here the second positional argument is the verification file
        apply_verified(a.sector, a.chain); print(export_site(a.sector)); return
    if a.cmd == "import": import_research(a.sector, a.chain, a.path)
    elif a.cmd == "discovery": import_discovery(a.sector, a.chain, a.path)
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
