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

def _listing(m):
    if m.get("exchange") and m.get("ticker"): return f"{m['exchange']}:{m['ticker']}"
    return _s(m.get("ticker"))

def _lkey(m):
    """Listing key for grouping: the bare ticker, lower case, without exchange or '.T'/'.DE' style suffix."""
    t = _s(m.get("ticker")).strip().lower().split(":")[-1].strip()
    return re.sub(r"\.[a-z]{1,3}$", "", re.sub(r"\s+", "", t))

def companies(all_chains):
    """Makers (verdict not 'drop') present in two or more chains, grouped by listing, else by name without legal suffixes.
    A maker with no listing joins the listing group of a same-named maker that has one."""
    rows = []
    for c in all_chains:
        nm = {n["id"]: _s(n.get("name")) or n["id"] for n in c.get("nodes") or []}
        for m in c.get("makers") or []:
            if m.get("verdict") == "drop" or not m.get("name") or not m.get("node_id"): continue
            rows.append((c["chain"], m["node_id"], nm.get(m["node_id"], m["node_id"]), m, norm_company(m["name"]), _lkey(m)))
    by_name = {}
    for r in rows:
        if r[5] and r[4]: by_name.setdefault(r[4], set()).add(r[5])
    groups = {}
    for r in rows:
        lk = r[5] or (sorted(by_name[r[4]])[0] if len(by_name.get(r[4], ())) >= 1 else "")
        key = ("L", lk) if lk else ("N", r[4])
        if key[1]: groups.setdefault(key, []).append(r)
    out = []
    for key, rs in groups.items():
        chains = {}
        for ch, nid, nname, m, _, _ in rs:
            d = chains.setdefault(ch, {})
            d[nid] = nname
        if len(chains) < 2: continue
        cnt = {}
        for r in rs: cnt[_s(r[3]["name"])] = cnt.get(_s(r[3]["name"]), 0) + 1
        name = sorted(cnt, key=lambda k: (-cnt[k], k))[0]
        lst = sorted({_listing(r[3]) for r in rs if _listing(r[3])})
        out.append(dict(name=name, listing=lst[0] if lst else "",
                        chains=[dict(chain=ch, node_ids=sorted(chains[ch]), nodes=[chains[ch][i] for i in sorted(chains[ch])])
                                for ch in sorted(chains, key=chain_rank)]))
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
    for co in r["companies"]:
        L.append(f"| {co['name']} | {co['listing']} | " + "; ".join(f"{x['chain']}: {', '.join(x['nodes'])}" for x in co["chains"]) + " |")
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
