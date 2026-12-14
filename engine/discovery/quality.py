"""Data quality for the supply-chain maps: how well is each "company X makes part Y" claim backed, and is each chain well formed.

Confidence levels for a maker claim, highest first:
  filing      the company's own SEC filing says it makes or supplies the part (parts dataset row judged maker / supplies_input
              on the same part, matched by CIK or ticker), or a verified product check that rests on an SEC filing.
  company     the product was confirmed from a primary source with a real link (company site or release, exchange filing, patent,
              government), a keep verdict with a verified-class source that has a real link, or an independent spot check
              (maker["audit"], see research/quality/audit-details.json) that found it right from such a source.
A spot check that found a near miss or an error adds a note (spot_check); one that found the claim wrong also makes it a conflict.
  unconfirmed everything else: a research lead (checked by a verifier or not), aggregator-only sources, refuted or unsourced.
"Unconfirmed" does not mean wrong. It means nobody has shown it yet. A separate "plausible" level (verifier kept it, nothing
confirms it) was dropped after the December 2026 audit: those claims were exactly right 58% of the time against 55% for
unchecked leads, so the label promised a difference that was not there. The verifier's view stays in the basis text.

Usage:
  python -m engine.discovery.quality report [--json]     writes research/quality.md, prints its path (or the JSON)
Audit results (a human or agent spot check) are read from research/quality/audit.json when it exists:
  {"date": str, "note": str, "rows": [{"kind": "maker|edge|triage", "stratum": str, "chain": str, "n": int,
                                       "correct": int, "partly": int, "wrong": int, "cannot_tell": int}]}
"""
import argparse, json, math, os, re, sys
from engine import config
from engine.ingestion.market_data import licensing as LIC
from engine.discovery import recursive as R

LEVELS = ("filing", "company", "unconfirmed")
AGGREGATORS = ("stockanalysis", "marketscreener", "simplywall.st", "yahoo", "macrotrends", "companiesmarketcap", "wikipedia",
               "zoominfo", "crunchbase", "dnb.com", "pitchbook", "linkedin", "mordorintelligence", "marketsandmarkets",
               "grandviewresearch", "researchandmarkets", "globaldata")
PRIMARY_TYPES = ("company_site", "company_release", "sec_filing", "exchange_filing", "patent", "government")
TRIAGE_TEXT = dict(maker="makes it", supplies_input="supplies an input to it")
YES = ("maker", "supplies_input")
NO = ("buyer", "unrelated")

# ---------------------------------------------------------------- matching helpers
def _cik(v):
    try: return int(str(v).strip())
    except (TypeError, ValueError): return None

def _tickers(v):
    """Upper-case US ticker candidates (recursive._ticker_candidates): BRK.B and BRK-B become the same BRK-B; a foreign
    listing (SOI.PA, 2330.TW, 4063.T) gives none."""
    if isinstance(v, (list, tuple)): v = " ".join(str(x) for x in v)
    return {t for t in R._ticker_candidates(v)}

def _is_aggregator(url):
    u = (url or "").lower()
    return any(a in u for a in AGGREGATORS)

def _good_url(url):
    return isinstance(url, str) and url.startswith(("http://", "https://")) and not _is_aggregator(url)

def _quote(s):
    return re.sub(r"\s+", " ", s).strip() if isinstance(s, str) else None

# ---------------------------------------------------------------- filing index
def parts_path(sector, chain):
    return os.path.join(config.sector_dir(sector), "parts", f"{chain}.json")

def filing_index(sector, chain):
    """node_id -> {"yes": rows judged maker/supplies_input, "no": rows judged buyer/unrelated}, each as
    {"ciks": {int: row}, "tickers": {str: row}}. A missing or unreadable parts file gives {}."""
    p = parts_path(sector, chain)
    if not os.path.exists(p): return {}
    try: d = LIC.read_json(p)
    except (OSError, ValueError): return {}
    idx = {}
    for part in d.get("parts") or []:
        nid = part.get("node_id")
        if not nid: continue
        # buyers rows carry no triage; they count as "buyer" so a buyer-only company is flagged as a conflict
        for row in list(part.get("suppliers") or []) + list(part.get("rejected") or []) + [dict(r, triage=r.get("triage") or "buyer") for r in part.get("buyers") or [] if isinstance(r, dict)]:
            t = row.get("triage")
            side = "yes" if t in YES else "no" if t in NO else None
            if not side: continue
            e = idx.setdefault(nid, dict(yes=dict(ciks={}, tickers={}), no=dict(ciks={}, tickers={})))[side]
            c = _cik(row.get("cik"))
            if c is not None: e["ciks"].setdefault(c, row)
            for tk in _tickers(row.get("tickers")): e["tickers"].setdefault(tk, row)
    return idx

def _composite(name):
    n = f" {name or ''} ".lower()
    return " / " in n or " and " in n or " & " in n

def _lookup(m, side):
    """Match by CIK. A ticker match is allowed only when the maker has no parseable CIK and its name names a single company."""
    c = _cik(m.get("cik"))
    if c is not None: return side["ciks"].get(c)
    if R._us_listing(m) and not _composite(m.get("name")):
        for tk in sorted(_tickers(m.get("ticker"))):
            if tk in side["tickers"]: return side["tickers"][tk]
    return None

def _spot_note(au, label="Spot check"):
    """A plain sentence for the site when an independent check found a problem; None when it found none."""
    v = au.get("verdict")
    if v not in ("partly", "wrong"): return None
    head = f"{label}: a closely related product, not the exact part" if v == "partly" else f"{label}: the company does not appear to make this part"
    r = _quote(au.get("reason"))
    return f"{head}. {r[:260]}" if r else head + "."

# ---------------------------------------------------------------- confidence
def confidence(m, filing_index=None):
    """Score one maker claim. Returns dict(level, basis, url, quote, conflict). Callers filter dropped makers first."""
    pe = m.get("product_evidence") if isinstance(m.get("product_evidence"), dict) else {}
    ev = [e for e in (m.get("evidence") or []) if isinstance(e, dict)]
    node = (filing_index or {}).get(m.get("node_id"))
    row = _lookup(m, node["yes"]) if node else None
    conflict = None
    au = m.get("audit") if isinstance(m.get("audit"), dict) else {}
    spot = _spot_note(au)
    if not au and isinstance(m.get("confirmation"), dict):    # a targeted source check (engine/discovery/confirm.py)
        au = m["confirmation"]; spot = _spot_note(au, "Source check")
    if m.get("product_check") == "refuted":
        return dict(level="unconfirmed", basis="the verifier found the product claim false", url=pe.get("url"),
                    quote=_quote(pe.get("says")) or None, conflict="Verifier found the product claim false", spot_check=spot)
    if au.get("verdict") == "wrong":
        src = au.get("source") if isinstance(au.get("source"), dict) else {}
        return dict(level="unconfirmed", basis="an independent spot check found the company does not make this part", url=src.get("url"),
                    quote=_quote(src.get("says")) or None, conflict="Spot check found the company does not make this part", spot_check=spot)
    if node and not row:
        bad = _lookup(m, node["no"])
        if bad:
            conflict = f"SEC filing suggests {bad.get('name') or 'this company'} {'buys or uses' if bad.get('triage') == 'buyer' else 'is unrelated to'} this part rather than making it"
            if bad.get("triage_what"): conflict += f" ({_quote(bad['triage_what'])[:120]})"
    def out(level, basis, url=None, quote=None):
        return dict(level=level, basis=basis, url=url, quote=(_quote(quote) or None) if quote else None, conflict=conflict, spot_check=spot)
    confirmed = m.get("product_check") == "confirmed"
    if row:
        te = row.get("triage_evidence") if isinstance(row.get("triage_evidence"), dict) else {}
        return out("filing", f"SEC filing says the company {TRIAGE_TEXT.get(row.get('triage'), 'is linked to')} this part ({row.get('form') or 'filing'}{', ' + row['filed'] if row.get('filed') else ''})",
                   te.get("url") or row.get("doc_url"), te.get("says") or row.get("quote"))
    if confirmed and pe.get("source_type") == "sec_filing" and pe.get("class") == "verified":
        return out("filing", "product check confirmed from an SEC filing", pe.get("url"), pe.get("says"))
    if confirmed and pe.get("source_type") in PRIMARY_TYPES and _good_url(pe.get("url")):
        return out("company", "product confirmed from a primary source", pe.get("url"), pe.get("says"))
    asrc = au.get("source") if isinstance(au.get("source"), dict) else {}
    if au.get("verdict") == "correct" and asrc.get("class") == "verified" and asrc.get("source_type") in PRIMARY_TYPES and _good_url(asrc.get("url")):
        return out("company", f"an independent spot check ({au.get('date') or 'undated'}) confirmed it from a primary source", asrc.get("url"), asrc.get("says"))
    if m.get("verdict") == "keep":
        for e in ([pe] if pe else []) + ev:
            if e.get("class") == "verified" and _good_url(e.get("url")):
                return out("company", "kept by the verifier with a verified-class source", e.get("url"), e.get("says"))
    e = next((e for e in ([pe] if pe else []) + ev if _good_url(e.get("url"))), {})
    if (confirmed and e) or m.get("verdict") in ("keep", "keep_flagged"):    # a confirmation with no usable source is not one
        why = "the verifier confirmed it from a secondary source only" if confirmed else f"the verifier marked it {m['verdict'].replace('_', ' ')}"
        return out("unconfirmed", f"{why}; no primary source confirms the product", e.get("url"), e.get("says"))
    e = next((e for e in ([pe] if pe else []) + ev if _good_url(e.get("url"))), None)
    if e: return out("unconfirmed", "a lead from research that no verifier has checked yet", e.get("url"), e.get("says"))
    has_url = any(isinstance(x, dict) and x.get("url") for x in ([pe] if pe else []) + ev)
    return out("unconfirmed", "only aggregator pages as sources" if has_url else "never checked; no usable source")

# ---------------------------------------------------------------- statistics
def wilson(k, n, z=1.96):
    """95% Wilson score interval for k successes of n, as (low, high) shares; (None, None) when n is 0."""
    if not n: return (None, None)
    p = k / n; z2 = z * z
    den = 1 + z2 / n
    mid = (p + z2 / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z2 / (4 * n * n)) / den
    return (max(0.0, mid - half), min(1.0, mid + half))

# ---------------------------------------------------------------- chains
def all_chains():
    """Every chain of every sector with its sector, first sector wins on a duplicate name (as export_site does)."""
    out, seen = [], set()
    for s in config.chain_sectors():
        for c in R.chains(s):
            if c["chain"] in seen: continue
            seen.add(c["chain"]); out.append(dict(c, sector=s))
    return out

def known_nodes(chains):
    return {c["chain"]: {n["id"] for n in c.get("nodes") or []} for c in chains}

def _nn(s): return re.sub(r"[\W_]+", "", (s or "").lower())

def metrics(chain, sector, filing_index=None, known=None):
    """Counts and problem lists for one chain. known = {chain: set(node ids)} for cross-link checks (default: all loaded chains)."""
    idx = filing_index if filing_index is not None else filing_index_for(sector, chain)
    if known is None: known = known_nodes(all_chains())
    nodes = chain.get("nodes") or []
    ids = {n["id"] for n in nodes}
    missing = sorted({f"{n['id']} -> {p}" for n in nodes for p in n.get("parents") or [] if p != "L0" and p not in ids})
    kids = {}
    for n in nodes:
        for p in n.get("parents") or []: kids.setdefault(p, []).append(n["id"])
    stack = [n["id"] for n in nodes if n.get("level") == 0 or "L0" in (n.get("parents") or [])]
    seen = set(stack)
    while stack:
        for k in kids.get(stack.pop(), []):
            if k not in seen: seen.add(k); stack.append(k)
    unreachable = sorted(ids - seen)
    orphans = sorted(n["id"] for n in nodes if n.get("level") == 1 and not n.get("parents"))
    names = {}
    for n in nodes: names.setdefault(_nn(n.get("name")), []).append(n["id"])
    dups = sorted(f"{', '.join(v)}" for k, v in names.items() if k and len(v) > 1)
    dangling, unloaded = [], []
    for n in nodes:
        for l in n.get("cross_links") or []:
            if not isinstance(l, dict): continue
            if l.get("chain") not in known: unloaded.append(f"{n['id']} -> {l.get('chain')}/{l.get('node_id')}")
            elif l.get("node_id") not in known[l.get("chain")]: dangling.append(f"{n['id']} -> {l.get('chain')}/{l.get('node_id')}")
    dangling = sorted(set(dangling)); unloaded = sorted(set(unloaded))
    mk = [m for m in chain.get("makers") or [] if m.get("verdict") != "drop"]
    by = dict.fromkeys(LEVELS, 0); pub = dict.fromkeys(LEVELS, 0); conflicts = []; lv = {}
    for m in mk:
        r = confidence(m, idx); lv.setdefault(m.get("node_id"), []).append(r["level"])
        by[r["level"]] += 1
        if m.get("status") in ("public", "subsidiary"): pub[r["level"]] += 1
        if r["conflict"]: conflicts.append(f"{m.get('node_id')}: {m.get('name')}: {r['conflict']}")
    unconf = sorted(n["id"] for n in nodes if n.get("researched") and lv.get(n["id"]) and not any(x in ("filing", "company") for x in lv[n["id"]]))
    return dict(nodes=len(nodes), researched=sum(1 for n in nodes if n.get("researched")),
                missing_parent_refs=missing, unreachable=unreachable, level1_without_parents=orphans, unloaded_cross_links=unloaded, duplicate_node_names=dups, dangling_cross_links=dangling,
                makers=len(mk), makers_by_level=by, public_by_level=pub, conflicts=sorted(conflicts),
                researched_nodes_without_confirmed_maker=unconf)

def filing_index_for(sector, chain):
    return filing_index(sector, chain["chain"] if isinstance(chain, dict) else chain)

def summary(met, audit_rows=()):
    """Counts only (no lists) for the site export."""
    out = {k: (len(v) if isinstance(v, list) else v) for k, v in met.items()}
    out["audit"] = [r for r in audit_rows]
    return out

# ---------------------------------------------------------------- audit
def audit_path(): return os.path.join(config.ROOT, "research", "quality", "audit.json")

def load_audit():
    p = audit_path()
    if not os.path.exists(p): return None
    try: d = LIC.read_json(p)
    except (OSError, ValueError): return None
    return d if isinstance(d, dict) else None

def triage_check_path(): return os.path.join(config.ROOT, "research", "quality", "triage-check.json")

def load_triage_check():
    """Second check of the positive SEC filing verdicts (maker / supplies_input), per chain; None when not recorded."""
    p = triage_check_path()
    if not os.path.exists(p): return None
    try: d = LIC.read_json(p)
    except (OSError, ValueError): return None
    return d if isinstance(d, dict) and isinstance(d.get("rows"), list) else None

def audit_rows_for(audit, chain):
    """Rows measured across all chains (chain "all") first, then this chain's own rows."""
    rows = [r for r in (audit or {}).get("rows") or [] if isinstance(r, dict)]
    return [r for r in rows if r.get("chain") == "all"] + [r for r in rows if r.get("chain") == chain]

# ---------------------------------------------------------------- report
def compute():
    cs = all_chains(); known = known_nodes(cs)
    rows = []
    for c in cs:
        rows.append(dict(chain=c["chain"], sector=c["sector"], title=c.get("title"), **metrics(c, c["sector"], filing_index(c["sector"], c["chain"]), known)))
    return dict(chains=rows, audit=load_audit(), triage_check=load_triage_check())

def _pct(x): return "n/a" if x is None else f"{100 * x:.0f}%"

def _plain(r):
    n = r.get("n") or 0
    if not n: return "No items were checked."
    k = r.get("correct") or 0; lo, hi = wilson(k, n)
    kind = r.get("kind"); st = r.get("stratum") or "all"
    what = dict(maker="company-makes-part claims", edge="links between parts", triage="SEC filing judgements").get(kind, "items")
    if st != "all": what += f" ({st})"
    partly = dict(maker="named a closely related product rather than the exact part", edge="were loose or indirect").get(kind, "were partly right")
    wrong = dict(triage="did not show what the label claimed").get(kind, "were wrong")
    return (f"Of {n} {what}, {k} were right ({_pct(k / n)}; the true rate is probably between {_pct(lo)} and {_pct(hi)})"
            + (f", {r.get('partly')} {partly}" if r.get("partly") else "")
            + (f", {r.get('wrong')} {wrong}" if r.get("wrong") else "")
            + (f", {r.get('cannot_tell')} could not be told" if r.get("cannot_tell") else "") + ".")

def render(d):
    L = ["# Data quality", "",
         "How well is each claim backed? Every \"company X makes part Y\" entry is scored by the strongest evidence behind it. Rejected (dropped) claims are not counted.", "",
         "## The three confidence levels", "",
         "| Level | Meaning |", "|---|---|",
         "| filing | The company's own SEC filing says it makes or supplies the part (or a verified product check rests on an SEC filing). Strongest. |",
         "| company | The product was confirmed from a primary source with a real link (company site or release, exchange filing, patent, government), or a verifier kept it with a verified source that has a real link. |",
         "| unconfirmed | Not yet confirmed: a research lead (whether or not a verifier looked at it), only data-aggregator pages (stockanalysis, Wikipedia, LinkedIn and similar), or no source. |", "",
         "## Makers by confidence, per chain", "",
         "| Chain | Makers | filing | company | unconfirmed | Public: filing | company | unconfirmed | Conflicts |", "|---|---|---|---|---|---|---|---|---|"]
    tot = dict.fromkeys(LEVELS, 0); totp = dict.fromkeys(LEVELS, 0); tm = tc = 0
    for c in d["chains"]:
        b, p = c["makers_by_level"], c["public_by_level"]
        L.append(f"| {c['chain']} | {c['makers']} | " + " | ".join(str(b[k]) for k in LEVELS) + " | " + " | ".join(str(p[k]) for k in LEVELS) + f" | {len(c['conflicts'])} |")
        for k in LEVELS: tot[k] += b[k]; totp[k] += p[k]
        tm += c["makers"]; tc += len(c["conflicts"])
    L.append(f"| **All** | {tm} | " + " | ".join(str(tot[k]) for k in LEVELS) + " | " + " | ".join(str(totp[k]) for k in LEVELS) + f" | {tc} |")
    L += ["", "Public means a listed company or a subsidiary of one. A conflict means the SEC filing suggests the company buys the part rather than making it, or the verifier found the product claim false. Companies listed in the parts dataset only as buyers (no triage) count as buyers.", "",
          "## Structural checks", "",
          "| Chain | Parts | Researched | Missing parents | Unreachable | Level-1 without parents | Duplicate names | Dangling cross-links | Links to unloaded chains |", "|---|---|---|---|---|---|---|---|---|"]
    for c in d["chains"]:
        L.append(f"| {c['chain']} | {c['nodes']} | {c['researched']} | {len(c['missing_parent_refs'])} | {len(c['unreachable'])} | {len(c['level1_without_parents'])} | {len(c['duplicate_node_names'])} | {len(c['dangling_cross_links'])} | {len(c['unloaded_cross_links'])} |")
    for title, key, expl in (("Parts that point to a parent that does not exist", "missing_parent_refs", "part -> missing parent"),
                             ("Parts that cannot be reached from the top of the chain", "unreachable", "part ids"),
                             ("Level-1 parts with no parents", "level1_without_parents", "part ids"),
                             ("Parts with the same name", "duplicate_node_names", "ids sharing a name"),
                             ("Cross-links to a part that does not exist in a loaded chain", "dangling_cross_links", "part -> chain/part"),
                             ("Cross-links to chains that are not loaded (not necessarily errors)", "unloaded_cross_links", "part -> chain/part"),
                             ("Conflicts: filing suggests the company buys the part, or verifier refuted the product", "conflicts", "part: company: reason")):
        bad = [c for c in d["chains"] if c[key]]
        L += ["", f"### {title}", ""]
        if not bad: L.append("None."); continue
        L.append(f"({expl})"); L.append("")
        for c in bad: L.append(f"- **{c['chain']}**: " + "; ".join(c[key]))
    L += ["", "## Researched parts with makers but none confirmed", "",
          "These parts were researched and have listed makers, but no maker reaches the filing or company level."]
    bad = [c for c in d["chains"] if c["researched_nodes_without_confirmed_maker"]]
    L.append("")
    if not bad: L.append("None.")
    for c in bad: L.append(f"- **{c['chain']}** ({len(c['researched_nodes_without_confirmed_maker'])}): " + ", ".join(c["researched_nodes_without_confirmed_maker"]))
    a = d.get("audit")
    L += ["", "## Audit results", ""]
    if not a or not a.get("rows"):
        L.append("No audit has been recorded yet (research/quality/audit.json is missing), so no accuracy numbers are given.")
    else:
        L.append(f"Spot check dated {a.get('date') or 'unknown'}. {a.get('note') or ''}".strip()); L.append("")
        L += ["| Kind | Group | Chain | Checked | Correct | Partly | Wrong | Cannot tell | Correct share (95% interval) |", "|---|---|---|---|---|---|---|---|---|"]
        for r in a["rows"]:
            n = r.get("n") or 0; lo, hi = wilson(r.get("correct") or 0, n)
            L.append(f"| {r.get('kind')} | {r.get('stratum') or ''} | {r.get('chain') or ''} | {n} | {r.get('correct') or 0} | {r.get('partly') or 0} | {r.get('wrong') or 0} | {r.get('cannot_tell') or 0} | "
                     + (f"{_pct((r.get('correct') or 0) / n)} ({_pct(lo)} to {_pct(hi)})" if n else "n/a") + " |")
        L += ["", "In plain words:", ""]
        for r in a["rows"]: L.append(f"- {'All chains' if r.get('chain') in (None, '', 'all') else r['chain']}: {_plain(r)}")
    L += _render_triage_check(d.get("triage_check"))
    L += ["", "## How to read this", "",
          "Unconfirmed is not the same as wrong. It means nobody has yet shown, from a source we trust, that the company makes the part. "
          "Many unconfirmed makers are real; they just have not been checked. A conflict is a warning to look again, not a verdict. "
          "The audit table, when present, is the only place that measures how often the entries are actually right.", ""]
    return "\n".join(L)

_AS = ("buyer", "mention", "unrelated", "unclear")

def _render_triage_check(t):
    """Section for research/quality.md: how many positive SEC filing verdicts held up when re-read."""
    if not t or not t.get("rows"): return []
    L = ["", "## Second check of SEC filing verdicts", "",
         f"Checked {t.get('date') or 'on an unknown date'}. {t.get('note') or ''}".strip(), "",
         "| Chain | Checked | Upheld as labelled | Maker and input supplier swapped | No longer a confirmation | Upheld share (95% interval) |",
         "|---|---|---|---|---|---|"]
    tot = dict(checked=0, upheld=0, relabelled=0, removed=0); gone = dict.fromkeys(_AS, 0)
    for r in t["rows"]:
        n, k = r.get("checked") or 0, r.get("upheld") or 0; lo, hi = wilson(k, n)
        L.append(f"| {r.get('chain')} | {n} | {k} | {r.get('relabelled') or 0} | {r.get('removed') or 0} | "
                 + (f"{_pct(k / n)} ({_pct(lo)} to {_pct(hi)})" if n else "n/a") + " |")
        for key in tot: tot[key] += r.get(key) or 0
        for key in _AS: gone[key] += (r.get("removed_as") or {}).get(key) or 0
    if len(t["rows"]) > 1:
        n, k = tot["checked"], tot["upheld"]; lo, hi = wilson(k, n)
        L.append(f"| **All** | {n} | {k} | {tot['relabelled']} | {tot['removed']} | " + (f"{_pct(k / n)} ({_pct(lo)} to {_pct(hi)})" if n else "n/a") + " |")
    if tot["removed"]:
        L += ["", "The verdicts that no longer count as a confirmation now read: "
              + ", ".join(f"{gone[k]} {dict(buyer='buys it', mention='only mentions it', unrelated='unrelated', unclear='unclear')[k]}" for k in _AS if gone[k]) + "."]
    return L

def report(as_json=False):
    d = compute()
    if as_json: return json.dumps(d, indent=1, ensure_ascii=False, sort_keys=True)
    p = os.path.join(config.ROOT, "research", "quality.md")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    LIC.write_text_split(p, render(d))
    return p

def main(argv=None):
    ap = argparse.ArgumentParser(description="Supply-chain data quality")
    ap.add_argument("cmd", choices=["report"]); ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    print(report(a.json))

if __name__ == "__main__":
    main()
