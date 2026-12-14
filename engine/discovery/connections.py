"""How the chains connect. Pure functions over loaded chain dicts: compute(all_chains) returns the
cross-chain links, the chain pairs they join, the companies that make things in more than one chain,
and the links of each node. Nothing here reads or writes the network.

A link is undirected and comes from one of three places (its "source"):
  research   an explicit cross_link on a node, or an entry in a run's top-level connections.links
  same_id    the same node id exists in two chains (relation same_product)
  same_name  two nodes with the same name once case and punctuation are removed (relation same_product)
A link to a chain or node that does not exist is dropped and counted in the warnings. Links inside one
chain are ignored. Every list is sorted, so the exported file is stable.

Usage:
  python -m engine.discovery.connections report      writes research/chains/connections.md and prints its path
"""
import argparse, os, re
from engine import config
from engine.ingestion.market_data import licensing as LIC
from engine.ingestion.sec import identity as ID

ORDER = ["optical", "gas-turbines", "electrical-distribution", "cooling", "ai-chips", "aero-engines", "rare-earth-magnets"]
RELATIONS = ("same_product", "shared_input", "shared_equipment", "shared_maker", "derived_product", "competing_use")
RELATION_TEXT = {"same_product": "the same product", "shared_input": "a shared input", "shared_equipment": "shared equipment",
                 "shared_maker": "the same makers", "derived_product": "one is made from the other", "competing_use": "competing uses"}
GENERIC = {"other", "others", "misc", "miscellaneous", "components", "materials", "equipment", "software", "services", "demand", "end demand", "parts"}
SUFFIX = {"inc", "incorporated", "corp", "corporation", "co", "ltd", "limited", "plc", "ag", "se", "sa", "nv", "holdings", "holding",
          "group", "kk", "llc", "company", "the"}
SRC_RANK = {"research": 0, "same_id": 1, "same_name": 2}
CLS_RANK = {"verified": 0, "calculated": 1, "management_projection": 2, "hypothesis": 3}

def chain_rank(name):
    return (ORDER.index(name) if name in ORDER else len(ORDER), name)

def _s(v):
    return v if isinstance(v, str) else ("" if v is None else str(v))

def norm_name(s):
    """Lowercase, punctuation removed, spaces collapsed."""
    return " ".join(re.sub(r"[^a-z0-9]+", " ", _s(s).lower()).split())

def norm_company(s):
    """A company name for grouping: dots and commas dropped (n.v. -> nv), legal suffixes and 'the' removed."""
    t = re.sub(r"[.,']", "", _s(s).lower())
    return " ".join(w for w in re.sub(r"[^a-z0-9]+", " ", t).split() if w not in SUFFIX)

def _cls(v, warn, where):
    s = _s(v).strip().lower()
    if not s: return "hypothesis"
    if s in ("verified", "calculated", "management_projection", "hypothesis"): return s
    warn.append(f"{where}: class {v!r} is not an evidence class; treated as hypothesis")
    return "hypothesis"

def _pair_key(x, y):
    return tuple(sorted([x, y]))

def compute(all_chains):
    """-> dict(links, pairs, companies, node_links, warnings). node_links maps 'chain/node_id' to that node's links."""
    W = []
    by_chain = {c["chain"]: c for c in all_chains}
    names = {(c["chain"], n["id"]): _s(n.get("name")) or n["id"] for c in all_chains for n in c.get("nodes") or []}
    links = {}                                  # (endpoint pair, relation) -> link

    def add(ca, na, cb, nb, relation, explanation, cls, source, common=None, where=""):
        if ca == cb: return
        if (ca, na) not in names or (cb, nb) not in names:
            bad = (ca, na) if (ca, na) not in names else (cb, nb)
            W.append(f"{where}: link to {bad[0]}/{bad[1]} dropped; no such chain or node"); return
        x, y = sorted([(ca, na), (cb, nb)], key=lambda e: (chain_rank(e[0]), e[1]))
        k = (x, y, relation)
        link = dict(a=dict(chain=x[0], node_id=x[1], name=names[x]), b=dict(chain=y[0], node_id=y[1], name=names[y]),
                    relation=relation, explanation=explanation, **{"class": cls}, source=source)
        if common: link["makers_in_common"] = sorted(set(common))
        old = links.get(k)
        if old is None or SRC_RANK[source] < SRC_RANK[old["source"]]: links[k] = link
        elif source == old["source"]:
            if CLS_RANK.get(cls, 9) < CLS_RANK.get(old["class"], 9):                    # the stronger evidence class wins, with its explanation
                old["class"] = cls
                if explanation: old["explanation"] = explanation
            elif CLS_RANK.get(cls, 9) == CLS_RANK.get(old["class"], 9) and explanation: old["explanation"] = explanation   # tie: later wins
            elif explanation and not old["explanation"]: old["explanation"] = explanation
            if common: old["makers_in_common"] = sorted(set(old.get("makers_in_common", [])) | set(common))

    for c in all_chains:
        ch = c["chain"]
        for n in c.get("nodes") or []:
            for i, x in enumerate(n.get("cross_links") or []):
                if not isinstance(x, dict) or not x.get("chain") or not x.get("node_id"): W.append(f"{ch}/{n['id']}: a cross_link has no chain or node_id; dropped"); continue
                w = f"{ch}/{n['id']}"
                add(ch, n["id"], _s(x["chain"]), _s(x["node_id"]), _s(x.get("relation")) or "shared_input", _s(x.get("explanation")),
                    _cls(x.get("class"), W, w), "research", x.get("makers_in_common") or [], w)
        for i, x in enumerate((c.get("connections") or {}).get("links") or []):
            w = f"{ch} connections.links[{i}]"
            if not isinstance(x, dict) or not all(x.get(k) for k in ("node_id", "other_chain", "other_node_id")): W.append(f"{w}: incomplete; dropped"); continue
            add(ch, _s(x["node_id"]), _s(x["other_chain"]), _s(x["other_node_id"]), _s(x.get("relation")) or "shared_input",
                _s(x.get("explanation")), _cls(x.get("class"), W, w), "research", x.get("makers_in_common") or [], w)
    for k, l in list(links.items()):
        if l["relation"] not in RELATIONS: W.append(f"{l['a']['chain']}/{l['a']['node_id']} - {l['b']['chain']}/{l['b']['node_id']}: unknown relation {l['relation']!r}")

    # automatic links: same node id, then same normalised name; a pair already linked as the same product is not linked again
    joined = {_pair_key((l["a"]["chain"], l["a"]["node_id"]), (l["b"]["chain"], l["b"]["node_id"])) for (_, _, r), l in links.items() if r == "same_product"}
    for how, keyf in (("same_id", lambda ch, n: n["id"]), ("same_name", lambda ch, n: norm_name(n.get("name")))):
        groups = {}
        for c in all_chains:
            for n in c.get("nodes") or []:
                key = keyf(c["chain"], n)
                if not key or (how == "same_name" and len(key.split()) < 3 and key in GENERIC): continue
                groups.setdefault(key, []).append((c["chain"], n["id"]))
        for key in sorted(groups):
            g = sorted(set(groups[key]), key=lambda e: (chain_rank(e[0]), e[1]))
            for i, x in enumerate(g):
                for y in g[i + 1:]:
                    if x[0] == y[0] or _pair_key(x, y) in joined: continue
                    joined.add(_pair_key(x, y))
                    what = "the same node id" if how == "same_id" else "the same name"
                    add(x[0], x[1], y[0], y[1], "same_product", f"Both chains have a node with {what} ({key}).", "hypothesis", how)

    out = [links[k] for k in sorted(links, key=lambda k: (chain_rank(k[0][0]), k[0][1], chain_rank(k[1][0]), k[1][1], k[2]))]
    pc = {}
    for l in out: pc[(l["a"]["chain"], l["b"]["chain"])] = pc.get((l["a"]["chain"], l["b"]["chain"]), 0) + 1
    pairs = [dict(a=a, b=b, count=n) for (a, b), n in sorted(pc.items(), key=lambda kv: (chain_rank(kv[0][0]), chain_rank(kv[0][1])))]
    node_links = {}
    for l in out:
        for me, other in ((l["a"], l["b"]), (l["b"], l["a"])):
            node_links.setdefault(f"{me['chain']}/{me['node_id']}", []).append(
                dict(chain=other["chain"], node_id=other["node_id"], name=other["name"], relation=l["relation"],
                     explanation=l["explanation"], **{"class": l["class"]}, source=l["source"]))
    for v in node_links.values(): v.sort(key=lambda x: (chain_rank(x["chain"]), x["node_id"], x["relation"]))
    return dict(links=out, pairs=pairs, companies=companies(all_chains), node_links=node_links, warnings=sorted(set(W)))

def _listing(m, ident=None):
    """A maker's listing label (recursive.listing): EXCHANGE:SYMBOL pairs from its SEC-checked identity when SEC's ticker file
    can be read ("TSX:CG / NYSE:CGAU"), else from its research listings paired by position; never a venue list glued to a
    symbol list ("TSX / NYSE:CG / CGAU"). A maker that SEC-based screens do not cover keeps a live home listing, with the
    coverage reason that cites the filing (identity.home_listing_text: "TSE:6971 (no current SEC reports (...); US ADR delisted
    2018-06-15, Form 25 ...)"); one with no live listing known says why it is not an investable equity ("not an investable
    equity (equity delisted ...; reporting terminated ...)"). A row with no CIK and a live home listing takes the SEC ticker
    file's coverage reason (row_coverage: "TSE:7011 (not in SEC's ticker file (...))"; one whose venues cannot be paired with
    its symbols "AZAD (listings unpaired: NSE / BSE); not in SEC's ticker file (...)")."""
    from engine.discovery import recursive as R
    try: idf = R.maker_identity(m, ident)
    except Exception: idf = None              # no SEC ticker file at hand: the research listings alone
    if idf and idf.get("listing_status") and ID.eligibility_of(idf):
        # a live home listing stands; the SEC facts are a coverage reason ("TSE:6971 (no current SEC reports (...); US ADR
        # delisted 2018-06-15, Form 25 ...)"); an ADS issuer's home listings are its own, never a parent's (identity.own_listings)
        own, parent = ID.own_listings(dict(idf, parent_listing=idf.get("parent_listing") or m.get("parent_listing")))
        home = ID.home_listing_text(own, idf.get("reporting_status"), idf.get("listing_status"), idf.get("equity_reason"))
        if home: return home + (f"; parent {parent}" if parent else "")
    cov = row_coverage(m, idf, ident) if idf else None
    if cov:                                   # R5 F3: as an ex-filer's home listing reads
        home = ID.home_listings(idf.get("listings"))
        return " / ".join(home) + f" ({cov})" if home else f"{R.listing(m, idf)}; {cov}"     # "AZAD (listings unpaired: NSE / BSE); not in ..."
    lab = R.listing(m, idf)
    if not m.get("ticker") and lab in (_s(m.get("status")), "unknown") and not (idf or {}).get("listings"): return ""
    return lab

# ---------------------------------------------------------------- one issuer, rows with and without its CIK (R5 F2)
def _head(name):
    """The company a maker name gives before any bracket: 'Mkango Rare Earths (via Crown PropTech SPAC, pending)' gives
    'Mkango Rare Earths'."""
    return _s(name).split("(", 1)[0].strip()

def name_parts(name):
    """The head and each bracketed name of a maker name, as identity.name_key keys: 'SPTS Technologies (KLA)' and 'KLA (SPTS
    Technologies)' give the same set."""
    return frozenset(k for k in (ID.name_key(p) for p in [_head(name)] + re.findall(r"\(([^()]*)\)", _s(name))) if k)

def home_key(listing):
    """(exchange families, symbol) of a non-US listing, for matching one issuer's rows: the families stand for the venue
    ("TSE:4063" and "Tokyo Stock Exchange:4063" are one), the symbol without a quote-site suffix or trailing dot ("RR." and
    "RR" on the LSE are one); None for a US, OTC or placeholder listing."""
    ex, _, sym = _s(listing).rpartition(":")
    if not ex or not ID.home_listings([listing]): return None
    fam = ID.exchange_families(ex)
    s = ID.home_symbol(sym.strip().upper()).rstrip(".")
    return ((tuple(sorted(fam)) if fam else " ".join(ex.upper().split())), s) if s else None

_COMPOSITE = re.compile(r"\s/\s|;|\bunverified\b|\bleads?\b", re.I)

def composite(name):
    """True for a maker name that names several companies outside its brackets ("UMC / Wavetek", "Shin-Etsu Chemical (...);
    Proterial (...)", "Unverified leads: ..."): no single issuer can be given to it."""
    return bool(_COMPOSITE.search(re.sub(r"\([^()]*\)", " ", _s(name))))

def same_issuer(all_chains, ident=None):
    """The maker rows without a CIK of their own whose issuer another row verifies (R5 F2): [{chain, node_id, name, cik,
    basis}], sorted. A row (not dropped, no CIK from resolve() or alias_cik, no related party's listing) takes a CIK only
    when every rule that finds one gives the same single CIK:
      listing  one of the row's own non-US research listings (exchange family and symbol) is a home listing of the CIK
               (recursive.cik_home_listings: named on a row that carries the CIK)
      name     its name equals a CIK row's name (recursive.norm), or names the same companies in another order (name_parts:
               'SPTS Technologies (KLA)' and 'KLA (SPTS Technologies)'), or its head before any bracket is a CIK row's head
               (identity.name_key: 'Mkango Rare Earths (HyProMag, Remloy)' and 'Mkango Rare Earths Ltd (HyProMag owner; ...)')
    A name rule counts only between rows that are both subsidiaries (or acquired) or both not, so a parent's CIK never comes to
    a row that names the company itself. A composite row (composite: several companies, "unverified leads") takes no CIK and
    gives none by its head. A blank-check company's CIK is never given. Two CIKs, or none, leave the row unmatched: no guess.
    The records research/chains/raw/<chain>-splits.json carries for these rows (cik, cik_basis) are this function's output."""
    from engine.discovery import recursive as R
    ident = ident or ID.default()
    rows = []
    for c in all_chains:
        for m in c.get("makers") or []:
            if m.get("verdict") == "drop" or not m.get("name") or not m.get("node_id"): continue
            rows.append((c["chain"], m, R.maker_identity(m, ident)))
    home = R.cik_home_listings(ident)
    by_list, by_name, by_parts, by_head = {}, {}, {}, {}
    for cik, ls in home.items():
        for l in ls:
            k = home_key(l)
            if k: by_list.setdefault(k, set()).add(cik)
    blank = lambda cik: bool(R.BLANK_CHECK.search(_s((ident.record(cik) or {}).get("name"))))
    for ch, m, i in rows:
        if not i.get("cik") or blank(i["cik"]): continue
        sub = _sub(m)
        where = (ch, m["node_id"], m["name"])
        by_name.setdefault((R.norm(m["name"]), sub), {}).setdefault(i["cik"], where)
        p = name_parts(m["name"])
        if len(p) > 1: by_parts.setdefault((p, sub), {}).setdefault(i["cik"], where)
        h = ID.name_key(_head(m["name"]))
        if len(h) >= 4 and not composite(m["name"]): by_head.setdefault((h, sub), {}).setdefault(i["cik"], where)
    out = []
    for ch, m, i in rows:
        if i.get("cik") or i.get("related_listings") or composite(m["name"]): continue
        sub, found = _sub(m), {}
        for l in i.get("listings") or []:
            k = home_key(l)
            for cik in sorted(by_list.get(k) or []) if k else []:
                found.setdefault(cik, f"its research listing {l} is a home listing of CIK {cik} named on another row of the issuer")
        h, p = ID.name_key(_head(m["name"])), name_parts(m["name"])
        for kind, hit in (("name", by_name.get((R.norm(m["name"]), sub))), ("parts", by_parts.get((p, sub)) if len(p) > 1 else None),
                          ("head", by_head.get((h, sub)) if len(h) >= 4 else None)):
            for cik, (c2, n2, nm2) in sorted((hit or {}).items()):
                found.setdefault(cik, {"name": f"its name is that of the row {nm2!r} ({c2}/{n2}), which carries CIK {cik}",
                                       "parts": f"it names the same companies as the row {nm2!r} ({c2}/{n2}), which carries CIK {cik}",
                                       "head": f"it names the company of the row {nm2!r} ({c2}/{n2}), which carries CIK {cik}"}[kind])
        if len(found) != 1: continue
        cik, why = next(iter(found.items()))
        out.append(dict(chain=ch, node_id=m["node_id"], name=m["name"], cik=cik, basis=f"same issuer as another row: {why}"))
    return sorted(out, key=lambda x: (chain_rank(x["chain"]), x["node_id"], x["name"]))

def listing_aliases(listings, ident=None):
    """[(cik, listing)] for each live listing outside the US in listings that a maker row carrying a CIK names as that CIK's
    home listing (recursive.cik_home_listings, compared by home_key: "TWSE:2330" is CIK 1046179's, named on the TSMC rows),
    so a row with no CIK of its own is never said to be absent from SEC's ticker file when another row of the same listing
    carries the issuer's CIK (R6)."""
    keys = {k: l for l in listings or [] for k in [home_key(l)] if k}
    if not keys: return []
    idx = _alias_index(ident)
    hits = sorted((int(cik), pos, cik, keys[k]) for k in keys for cik, pos in idx.get(k) or ())
    out = []
    for _, _, cik, l in hits:
        if (cik, l) not in out: out.append((cik, l))
    return out

_ALIAS_IDX = {}

def _alias_index(ident=None):
    """{home_key: [(cik, position of the listing among the CIK's home listings)]} of recursive.cik_home_listings, built once
    for each table it returns (listing_aliases is asked for every row with no CIK)."""
    from engine.discovery import recursive as R
    home = R.cik_home_listings(ident)
    hit = _ALIAS_IDX.get(id(home))
    if hit is not None and hit[0] is home: return hit[1]
    idx = {}
    for cik, ls in home.items():
        for pos, l in enumerate(ls):
            k = home_key(l)
            if k: idx.setdefault(k, []).append((cik, pos))
    _ALIAS_IDX[id(home)] = (home, idx)
    return idx

def row_coverage(m, idf, ident=None):
    """The coverage reason of a maker row with no CIK that names a live listing outside the US (R5 F3), as an ex-filer's
    stands beside its home listing (identity.home_listing_text): "not in SEC's ticker file (no company of this name in SEC
    company_tickers_exchange.json, read <day>)" only when SEC's ticker file has nothing for it by name, by the US symbols
    its research names or by a listing another row carries a CIK for (identity.ticker_file_check, listing_aliases); else
    "SEC registration not checked (...; not verified as this company)" (R6). The listing is a paired one ("TSE:7011"), one
    whose research symbols and venues cannot be paired, on a venue outside the US (unpaired_label: "AZAD (listings unpaired:
    NSE / BSE)"), or a public company whose symbol the research does not give (recursive.unverified_listing: "listing not
    verified (research names TSE)"). None for a row with a CIK, a subsidiary (its listing is its parent's), a composite row,
    a row carrying a related company's listing, or one with no listing of these kinds."""
    from engine.discovery import recursive as R
    idf = idf or {}
    if idf.get("cik") or idf.get("related_listings") or _sub(m) or composite(m.get("name")): return None
    ls = idf.get("listings") or []
    if not (ID.home_listings(ls) or (not ls and unpaired_label(m)) or R.unverified_listing(m, idf)): return None
    syms = ID.us_research_symbols(m.get("ticker"), m.get("exchange"), m.get("listing"))
    try: st, cands = ID.ticker_file_check(m.get("name"), ident, syms, listing_aliases(ls, ident))
    except ID.IdentityUnavailable: return None
    return ID.ticker_file_note(st, cands, ident)

def unpaired_label(m):
    """The listing label of a research record whose symbols and venues cannot be paired (recursive.listing_label: "AZAD
    (listings unpaired: NSE / BSE)", "KMR (listings unpaired: LSE / EURONEXT DUBLIN)") when one of its venues is a known
    exchange outside the US (not OTC, not a placeholder): a live listing outside the US whose symbol on each venue is not
    recorded. A symbol marked as another company's ("MKAR (proposed)") is left out (OTHERS). None otherwise."""
    from engine.discovery import recursive as R
    lab = R.listing_label(dict(ticker=OTHERS.sub(" ", _s(m.get("ticker"))), exchange=m.get("exchange"), listing=m.get("listing")))
    if not lab or "(listings unpaired: " not in lab: return None
    venues = [v for v in ID._split(re.sub(r"\([^)]*\)", " ", _s(m.get("exchange")))) if not ID.placeholder_exchange(v)]
    return lab if any(ID.exchange_families(v) and not ID.us_exchange(v) and not ID.otc_venue(v) for v in venues) else None

def coverage_map(all_chains, ident=None):
    """The coverage reasons of the maker rows that row_coverage gives one, by maker name (the reason depends on the name
    alone), for the site (web/lib/data.ts reads sectors/<sector>/site/coverage.json, written by
    engine.discovery.identity_conflicts): {absent_note, absent: [names], unmatched: {name: note}}. A page shows the note
    beside the home listing of a row with no CIK, no related company's listing and a live listing outside the US, as an
    ex-filer's coverage reason reads."""
    from engine.discovery import recursive as R
    ident = ident or ID.default()
    absent, unmatched = set(), {}
    for c in all_chains:
        for m in c.get("makers") or []:
            if m.get("verdict") == "drop" or not m.get("name") or not m.get("node_id"): continue
            note = row_coverage(m, R.maker_identity(m, ident), ident)
            if not note: continue
            if note == ID.ticker_file_note("absent", (), ident): absent.add(m["name"])
            else: unmatched.setdefault(m["name"], note)
    # by name: a name one of whose rows SEC's ticker file has something for is never listed as absent (R6)
    absent -= set(unmatched)
    return dict(absent_note=ID.ticker_file_note("absent", (), ident), absent=sorted(absent),
                unmatched={k: unmatched[k] for k in sorted(unmatched)})

def _key_symbol(sym):
    """A symbol as a grouping key: exchange suffix and one-letter share class removed, lower case (6503.T -> 6503,
    4971.TWO -> 4971, BRK.B and BRK-B -> brk, BA. -> ba)."""
    s = ID.home_symbol(re.sub(r"\s+", "", _s(sym)).upper()).strip(".-")
    return re.sub(r"[.\-][A-Z]$", "", s).lower()

# a symbol the record marks as another company's ("UUUU (buyer)", "ACX (parent)", "MKAR (proposed)") is not the maker's listing
OTHERS = re.compile(r"[A-Za-z0-9.\-]+\s*\((?:parent|buyer|acquirer|owner|proposed)\b[^)]*\)", re.I)

def _lkey(m):
    """(exchange families, symbol key) of a maker's listing, for grouping. The families come from the exchange field, any
    "EXCH:" prefix and any quote-site suffix (identity.exchange_families, symbol_families); the symbol key joins the
    record's symbols in sorted order. Placeholder symbols (unverified, n/a, none, private, tbd, "-") and symbols marked as
    another company's (OTHERS) are no listing: ("", families)."""
    pairs = ID.research_listings(OTHERS.sub(" ", _s(m.get("ticker"))), _s(m.get("exchange")))
    fams = set(ID.exchange_families(m.get("exchange")))
    syms = set()
    for ex, sym in pairs:
        fams |= ID.exchange_families(ex) | ID.symbol_families(sym)
        k = _key_symbol(sym)
        if k: syms.add(k)
    return frozenset(fams), "/".join(sorted(syms))

SUBSIDIARY = ("subsidiary", "acquired")
_EXSYM = r"([^():,;]+?)\s*:\s*([A-Za-z0-9][A-Za-z0-9.\-]*)"

def _sub(m): return _s(m.get("status")).strip().lower() in SUBSIDIARY

def _parent_pairs(m):
    """The (exchange, symbol) listings of the parent a subsidiary or acquired maker names, in the order _parent_key reads
    them: its parent_listing (each " / " piece), an "EXCH:SYM" its parent field gives ("Atlas Copco AB (Nasdaq
    Stockholm:ATCO-A)", "Nasdaq Stockholm:ATCO-A"), a symbol its ticker marks "(parent)" on its exchange. [] for any other
    maker."""
    if not _sub(m): return []
    out = []
    for x in _s(m.get("parent_listing")).split(" / "):
        h = re.fullmatch(r"\s*" + _EXSYM + r"\s*", x)
        if h: out.append((h.group(1).strip(), h.group(2)))
    for h in (re.search(r"\(\s*" + _EXSYM + r"\s*\)", _s(m.get("parent"))), re.fullmatch(r"\s*" + _EXSYM + r"\s*", _s(m.get("parent")))):
        if h: out.append((h.group(1).strip(), h.group(2)))
    mk = re.search(r"([A-Za-z0-9.\-]+)\s*\(parent\b", _s(m.get("ticker")), re.I)
    if mk and m.get("exchange"): out.append((_s(m.get("exchange")).strip(), mk.group(1)))
    return out

def _parent_key(m):
    """(exchange families, symbol key) of the listed parent a subsidiary or acquired maker names: its parent_listing, an
    "EXCH:SYM" its parent field gives ("Atlas Copco AB (Nasdaq Stockholm:ATCO-A)", "Nasdaq Stockholm:ATCO-A"), or a symbol
    its ticker marks "(parent)" on its exchange. None for any other maker or when no parent listing is named."""
    if not _sub(m): return None
    hits = [re.fullmatch(r"\s*" + _EXSYM + r"\s*", _s(m.get("parent_listing")).split(" / ")[0]),
            re.search(r"\(\s*" + _EXSYM + r"\s*\)", _s(m.get("parent"))), re.fullmatch(r"\s*" + _EXSYM + r"\s*", _s(m.get("parent")))]
    for h in hits:
        if h and ID.exchange_families(h.group(1)) and _key_symbol(h.group(2)):
            return ID.exchange_families(h.group(1)), _key_symbol(h.group(2))
    mk = re.search(r"([A-Za-z0-9.\-]+)\s*\(parent\b", _s(m.get("ticker")), re.I)
    if mk and ID.exchange_families(m.get("exchange")) and _key_symbol(mk.group(1)):
        return ID.exchange_families(m.get("exchange")), _key_symbol(mk.group(1))
    return None

def _sec_name(cik, ident=None):
    """SEC's name for a CIK: its ticker-file name, else its submissions' name (cache); None when neither can be read."""
    try:
        ident = ident or ID.default()
        n = ident._ident(cik).get("name")
        return n or (ident.submissions(cik) or {}).get("name")
    except Exception: return None

# a US venue and symbol anywhere in a parent field ("Corning Inc NYSE:GLW (majority owner)", "NYSE:CODI Compass Diversified
# Holdings", "Euronext Amsterdam / NASDAQ: ASML")
_US_PARENT_SYM = re.compile(r"\b(NYSE(?:\s+(?:American|Arca|MKT))?|NASDAQ|AMEX|OTC[A-Z]*)\s*:\s*([A-Za-z0-9][A-Za-z0-9.\-]*)", re.I)

def _own_registrant(m, ident=None):
    """True for a subsidiary or acquired maker that names its parent (a parent name or listing) and whose CIK is its own SEC
    registrant, not its parent's: Universal Stainless & Alloy Products (CIK 931584, parent Aperam, Euronext Amsterdam:APAM),
    Chart Industries (CIK 892553, parent Baker Hughes, whose BKR SEC gives CIK 1701605). False when SEC's ticker file gives a
    US symbol its parent fields name to the row's CIK (Collins Aerospace's row carries RTX's CIK 101829; "Corning Inc
    NYSE:GLW") or SEC's name for the CIK is the parent's (Precision Castparts' row carries Berkshire Hathaway's CIK), and for
    any maker that is not a subsidiary or acquired, has no CIK or names no parent. Such a company keeps its own identity in
    its parent's group (companies: a member with its own listing text), never the group's."""
    from engine.discovery import recursive as R
    k = _cik(m)
    if not _sub(m) or not k: return False
    pn = _parent_name(m)
    if not pn and not _s(m.get("parent")).strip() and not _s(m.get("parent_listing")).strip(): return False
    try: ident = ident or ID.default()
    except Exception: return False             # SEC's ticker file not at hand: nothing is assumed
    syms = [sym for ex, sym in _parent_pairs(m) if ID.us_exchange(ex) or ID.otc_venue(ex)]
    for t in (_s(m.get("parent")), _s(m.get("parent_listing"))): syms += [h.group(2) for h in _US_PARENT_SYM.finditer(t)]
    for sym in dict.fromkeys(syms):
        try: o = ident.owner(sym)
        except Exception: o = None
        if o and _cik(o) == k: return False
    sn = _sec_name(k, ident)
    if pn and sn and (R._same_company(pn, sn) or R._same_company(sn, pn)): return False
    return True

def _parent_name(m):
    """The parent company a subsidiary maker's parent field names, without a bracketed listing or a trailing remark
    ("Atlas Copco AB (Nasdaq Stockholm:ATCO-A) after ..." -> "Atlas Copco AB"); "" when it names none or only a listing."""
    t = re.split(r"\s*[(,;]", _s(m.get("parent")))[0].strip()
    return "" if not t or re.fullmatch(_EXSYM, t) else t

def _member_name(name, parent):
    """A subsidiary's name as a member of its parent's group, without the parent named again: "CPC (Colder Products), part of
    Dover" -> "CPC (Colder Products)", "UP Chemical (Yoke Technology)" -> "UP Chemical" (parent Yoke Technology)."""
    from engine.discovery import recursive as R
    t = re.sub(r",?\s*(?:now\s+)?(?:a\s+)?(?:part|unit|subsidiary|division)\s+of\s+[^,;()]+$", "", name, flags=re.I).strip()
    t = re.sub(r"\s*\(([^()]*)\)", lambda h: "" if R._same_company(h.group(1), parent) or R._same_company(parent, h.group(1)) else h.group(0), t)
    return t.strip(" ,;")

def _joins(r, k):
    """Whether row r joins listing cluster k (same symbol key): their exchange families intersect, or one side has none
    and the names are the same company (recursive._same_company)."""
    from engine.discovery import recursive as R
    if r["fams"] and k["fams"]: return bool(r["fams"] & k["fams"])
    return any(R._same_company(_s(r["m"]["name"]), _s(x["m"]["name"])) for x in k["rows"])

def _sec_owner(rs):
    """The SEC name of the company that owns the US ticker a cluster's rows share (SEC's ticker file), when there is exactly
    one; else None. A cluster whose most frequent maker name is a subsidiary is labelled with the listed company."""
    names = set()
    try: ident = ID.default()
    except Exception: return None
    for r in rs:
        m = r["m"]
        for ex, sym in ID.research_listings(OTHERS.sub(" ", _s(m.get("ticker"))), _s(m.get("exchange"))):
            if ex is None and "US" not in r["fams"] or ex is not None and not ID.us_exchange(ex): continue
            try: o = ident.owner(sym)
            except ID.IdentityUnavailable: return None
            if o and o.get("name"): names.add(o["name"])
    if len(names) != 1: return None
    # SEC writes many names in capitals ("BERKSHIRE HATHAWAY INC"): capitalised words read better; mixed-case names stay
    return " ".join(w.capitalize() if w.isupper() and len(w) > 3 or w in ("INC", "CO", "CORP", "LTD", "PLC") else w for w in names.pop().split())

def _cik(m):
    """A maker's CIK as digits without leading zeros ("" when it has none)."""
    return re.sub(r"^0+", "", re.sub(r"\D", "", _s(m.get("cik"))))

def _cik_merge(groups):
    """Groups (lists of rows) that share a CIK joined into one, in the order the first of them came: the CIK is SEC's own key
    for a company, so "Universal Stainless & Alloy Products" and "Universal Stainless & Alloy Products (now Aperam)" (both CIK
    931584) are one company whatever their names or listing text. A group without CIK rows stays as it is (listing key and
    name grouping remain the fallback). Deterministic: the merged group keeps its rows in the order the groups gave them."""
    parent = list(range(len(groups)))
    def find(i):
        while parent[i] != i: parent[i] = parent[parent[i]]; i = parent[i]
        return i
    first = {}
    for i, g in enumerate(groups):
        for r in g:
            k = _cik(r["m"])
            if not k: continue
            if k in first:
                a, b = find(first[k]), find(i)
                if a != b: parent[max(a, b)] = min(a, b)
            else: first[k] = i
    out = {}
    for i, g in enumerate(groups): out.setdefault(find(i), []).extend(g)
    return [out[i] for i in sorted(out)]

def companies(all_chains):
    """Makers (verdict not 'drop') present in two or more chains. Rows with the same CIK are one company (_cik_merge). Else grouped by listing: the same symbol key on the same
    exchange family (XETRA MTX and NYSE MTX are two companies; TPEx 4971 and TSE 4971 too), or the same symbol where one
    side names no exchange and the names are the same company. Else by name without legal suffixes. A maker with no
    listing joins the listing group of a same-named maker that has one. Deterministic whatever the chain order."""
    rows = []
    for c in all_chains:
        nm = {n["id"]: _s(n.get("name")) or n["id"] for n in c.get("nodes") or []}
        for m in c.get("makers") or []:
            if m.get("verdict") == "drop" or not m.get("name") or not m.get("node_id"): continue
            fams, sym = _lkey(m)
            rows.append(dict(chain=c["chain"], nid=m["node_id"], nname=nm.get(m["node_id"], m["node_id"]), m=m,
                             name=norm_company(m["name"]), fams=fams, sym=sym))
    order = lambda r: (not r["fams"], chain_rank(r["chain"]), r["nid"], _s(r["m"]["name"]), sorted(r["fams"]))
    clusters, by_sym = [], {}
    for r in sorted((r for r in rows if r["sym"]), key=order):          # rows naming an exchange first
        cand = by_sym.setdefault(r["sym"], [])
        k = next((k for k in cand if _joins(r, k)), None)
        if k is None:
            k = dict(sym=r["sym"], fams=set(), rows=[]); cand.append(k); clusters.append(k)
        k["rows"].append(r); k["fams"] |= r["fams"]
    by_name = {}
    for k in sorted(clusters, key=lambda k: (k["sym"], sorted(k["fams"]))):
        for r in k["rows"]:
            if r["name"] and k not in by_name.setdefault(r["name"], []): by_name[r["name"]].append(k)
    named = {}
    for r in sorted((r for r in rows if not r["sym"]), key=order):
        if by_name.get(r["name"]): by_name[r["name"]][0]["rows"].append(r)
        elif r["name"]: named.setdefault(r["name"], []).append(r)
    # subsidiaries with no listing of their own join their listed parent by its listing ("Leybold", parent Atlas Copco AB
    # (Nasdaq Stockholm:ATCO-A), joins the Atlas Copco group), or one another when the parent has no group
    by_parent = {}
    for nm in list(named):
        pk = next((k for k in (_parent_key(r["m"]) for r in named[nm]) if k), None)
        if pk is None: continue
        k = next((k for k in by_sym.get(pk[1], []) if k["fams"] & pk[0]), None)
        if k is not None: k["rows"].extend(named.pop(nm)); continue
        g = next((g for (f, sk), g in by_parent.items() if sk == pk[1] and f & pk[0]), None)
        if g is not None: g.extend(named.pop(nm))
        else: by_parent[pk] = named[nm]
    out = []
    for rs0 in _cik_merge([k["rows"] for k in clusters] + list(named.values())):
        chains = {}
        for r in rs0: chains.setdefault(r["chain"], {})[r["nid"]] = r["nname"]
        if len(chains) < 2: continue
        # a subsidiary or acquired company that is its own SEC registrant (_own_registrant: Universal Stainless, CIK 931584, in
        # Aperam's group; Chart Industries in Baker Hughes') is a member of the group with its own name and listing text,
        # never the group's name or listing; a group of one such company alone is that company
        own = {_cik(r["m"]) for r in rs0 if _own_registrant(r["m"])} - {_cik(r["m"]) for r in rs0 if not _sub(r["m"])}
        rest = [r for r in rs0 if _cik(r["m"]) not in own]
        alone = not rest and len(own) == 1
        if alone: rest, own = rs0, set()
        rs = rest or rs0
        members = []
        for k in sorted(own):
            mr = [r for r in rs0 if _cik(r["m"]) == k]
            mc = {}
            for r in mr: mc[_s(r["m"]["name"])] = mc.get(_s(r["m"]["name"]), 0) + 1
            mt = next((t for t in (_listing(r["m"]) for r in mr) if t), "")
            mch = {}
            for r in mr: mch.setdefault(r["chain"], {})[r["nid"]] = r["nname"]
            members.append(dict(name=sorted(mc, key=lambda x: (-mc[x], x))[0], cik=k, listing=mt,
                                chains=[dict(chain=ch, node_ids=sorted(mch[ch]), nodes=[mch[ch][i] for i in sorted(mch[ch])])
                                        for ch in sorted(mch, key=chain_rank)]))
        # the group is named after the listed company: its own rows' names when it has any (Atlas Copco, not its subsidiary
        # Edwards Vacuum); a group of subsidiaries only reads "<parent> (<subsidiaries>)" when they name one parent, and its
        # listing is then the parent's own
        basis, parent_named = [r for r in rs if not _sub(r["m"])] or rs, False
        cnt = {}
        for r in basis: cnt[_s(r["m"]["name"])] = cnt.get(_s(r["m"]["name"]), 0) + 1
        name = sorted(cnt, key=lambda k: (-cnt[k], k))[0]
        from engine.discovery import recursive as R
        if len(basis) < len(rs):
            # the listed company with its subsidiaries' rows: without the segment its own row names in brackets when the
            # subsidiaries name it as their parent ("Berkshire Hathaway (Cerro Flow Products, ...)" is the group of PCC's
            # rows too: "Berkshire Hathaway"); a bracket that is not a segment stays ("Vale Base Metals (Vale S.A.)")
            bare, inner = re.sub(r"\s*\([^()]*\)", "", name).strip(), re.findall(r"\(([^()]*)\)", name)
            same = lambda a, b: R._same_company(a, b) or R._same_company(b, a)
            pns = {_parent_name(r["m"]) for r in rs if _sub(r["m"])} - {""}
            if bare and bare != name and any(same(bare, x) for x in pns) and not any(same(i, x) for i in inner for x in pns): name = bare
        if basis is rs and all(_sub(r["m"]) for r in rs) and not alone:
            pn = [x for x in dict.fromkeys(_parent_name(r["m"]) for r in rs) if x]
            if pn and all(R._same_company(pn[0], x) or R._same_company(x, pn[0]) for x in pn):
                subs = [_member_name(_s(r["m"]["name"]), pn[0]) for r in sorted(rs, key=lambda r: (-cnt[_s(r["m"]["name"])], _s(r["m"]["name"])))]
                bare = lambda x: norm_company(re.sub(r"\s*\([^()]*\)", "", x))      # "X (Gelsenkirchen, Isbergues)" is X
                subs = [x for i, x in enumerate(subs) if x and bare(x) != bare(pn[0]) and not any(bare(x) == bare(y) for y in subs[:i])]
                if not rest: subs = []                    # the members are listed with their own names and listings
                name = f"{pn[0]} ({', '.join(subs[:3])}{', ...' if len(subs) > 3 else ''})" if subs else pn[0]
                parent_named = True
        own_name = _sec_owner(rs)
        if own_name and not (R._same_company(name, own_name) or R._same_company(own_name, name)):
            # the research name stays as the label, next to the SEC name of the listed company the rows share:
            # "GE Aerospace (General Electric Co)", "Precision Castparts (Berkshire Hathaway Inc)"
            name = f"{name} ({own_name})"
        # the group's listing comes only from rows whose own basis is the group: its own rows' when it has any, never a
        # subsidiary's (a subsidiary's "not an investable equity (...)" is its own, and a member's is shown with the member);
        # a group named after the parent its subsidiaries name takes that parent's listing. Among them, one read with the SEC
        # identity of a CIK row first (it carries the coverage reason of a company SEC-based screens do not cover:
        # "TSE:6501 (no current SEC reports (...))", not a bare "TSE:6501"); then the fullest paired listing text ("NYSE:UMC /
        # TWSE:2303" over "NYSE:UMC"; "HOSE:MSR" over an unpaired "MSR (listings unpaired: ...)"), then the first in order
        texts = {}
        for r in basis:
            t = _listing(r["m"])
            if parent_named and t:
                # a subsidiary's text names the group's (its parent's) listing after "parent "; its own words are not the group's
                h = re.search(r"(?:^|; )parent (.+)$", t)
                if not h: continue
                t = h.group(1)
            if t: texts[t] = texts.get(t, False) or bool(_cik(r["m"]))
        if not parent_named and not texts and basis is not rs:
            # no listing text of the group's own rows: its subsidiaries' "parent X" (the listed owner they name), never their
            # own words ("Aubert & Duval": parent EPA:ERA)
            for r in rs:
                h = re.search(r"(?:^|; )(parent .+)$", _listing(r["m"]))
                if h: texts[h.group(1)] = texts.get(h.group(1), False) or bool(_cik(r["m"]))
        if parent_named and not texts:
            for r in rs:
                pl = _s(r["m"].get("parent_listing")).strip()
                if pl: texts[pl] = False
        lst = sorted(texts, key=lambda x: (x.startswith("parent "), not texts[x], "unpaired" in x, -x.count(" / "), x))
        if parent_named and lst: lst[0] = lst[0].removeprefix("parent ")      # the group is the parent: its listing is its own
        co = dict(name=name, listing=lst[0] if lst else "",
                  chains=[dict(chain=ch, node_ids=sorted(chains[ch]), nodes=[chains[ch][i] for i in sorted(chains[ch])])
                          for ch in sorted(chains, key=chain_rank)])
        if members: co["members"] = members
        out.append(co)
    return sorted(out, key=lambda x: (x["name"].lower(), x["listing"]))

# ---------------------------------------------------------------- report
def _load_all():
    from engine.discovery import recursive as R
    out = []
    for s in config.chain_sectors():
        for c in R.chains(s): out.append(dict(c, sector=s))
    return out

def _chain_text(all_chains, ch):
    c = next((x for x in all_chains if x["chain"] == ch), None)
    return (c or {}).get("title") or ch

def report():
    all_chains = _load_all()
    r = compute(all_chains)
    L = ["# How the chains connect", "", "Every link below joins a node in one chain to a node in another. 'research' links were written by "
         "a research run; 'same_id' and 'same_name' links are automatic (the two chains use the same node id or the same name) and are "
         "unreviewed hypotheses. Research output, not investment advice.", "",
         f"{len(r['links'])} links across {len(r['pairs'])} chain pairs; {len(r['companies'])} companies make things in more than one chain.", ""]
    by = {}
    for l in r["links"]: by.setdefault((l["a"]["chain"], l["b"]["chain"]), []).append(l)
    for p in r["pairs"]:
        L += [f"## {_chain_text(all_chains, p['a'])} and {_chain_text(all_chains, p['b'])} ({p['count']})", ""]
        for l in by[(p["a"], p["b"])]:
            L.append(f"- **{l['a']['name']}** (`{l['a']['node_id']}`) and **{l['b']['name']}** (`{l['b']['node_id']}`): "
                     f"{RELATION_TEXT.get(l['relation'], l['relation'])} [{l['class']}, {l['source']}]"
                     + (f". {l['explanation']}" if l["explanation"] else "")
                     + (f" Makers in common: {', '.join(l['makers_in_common'])}." if l.get("makers_in_common") else ""))
        L.append("")
    L += ["## Companies in several chains", ""]
    if r["companies"]: L += ["| Company | Listing | Where |", "|---|---|---|"]
    where = lambda co: "; ".join(f"{x['chain']}: {', '.join(x['nodes'])}" for x in co["chains"])
    for co in r["companies"]:
        ms = co.get("members") or []
        inc = f" (includes {', '.join(x['name'] for x in ms)})" if ms else ""
        L.append(f"| {co['name']}{inc} | {co['listing']} | {where(co)} |")
        # a subsidiary or acquired company that is its own SEC registrant keeps its own row: its name, CIK and listing text
        for x in ms:
            L.append(f"| {x['name']} (in the {co['name']} group; its own SEC registrant, CIK {x['cik']}) | {x['listing']} | {where(x)} |")
    if not r["companies"]: L.append("None yet.")
    if r["warnings"]: L += ["", "## Warnings", ""] + [f"- {w}" for w in r["warnings"]]
    out = os.path.join(config.ROOT, "research", "chains"); os.makedirs(out, exist_ok=True)
    p = os.path.join(out, "connections.md")
    LIC.write_text_split(p, "\n".join(L) + "\n")
    return p

def main(argv=None):
    ap = argparse.ArgumentParser(description="Cross-chain connections")
    ap.add_argument("cmd", choices=["report"])
    a = ap.parse_args(argv)
    print(report())

if __name__ == "__main__":
    main()
