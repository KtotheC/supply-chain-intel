"""Apply a confirmation pass: agents settle "company X makes part Y" claims from primary sources, a second agent re-opens
every source behind an "exact" or "no" verdict, and this module writes the outcome into the chain files.

Input (a JSON file, the maker-confirm workflow's result after save): {"date": "YYYY-MM-DD", "batches": [{"claims": [...], "checks": [...]}]}
  claim: {idx, chain, node_id, name, match: exact|related|no|cannot_tell, related_product, better_node, listing_fix, reason,
          source: {url, says, source_type, class, date}}
  check: {idx, holds: bool, match, why}  (only for claims judged exact or no)

Outcome per claim, recorded on the maker as maker["confirmation"] (shape like maker["audit"], see quality.py):
  exact, re-check holds   product_check confirmed with the source as product_evidence; verdict keep. quality.confidence then
                          rates it "filing" (SEC filing source) or "company" (other primary source); anything else stays unconfirmed.
  exact, re-check fails   the re-checker's match is used instead (never upgraded).
  related                 verdict keep_flagged with a near-miss note. When the agent named another part in the same chain that
                          matches what the company really makes, the company is added there as a lead (verdict not_checked).
                          The claim on the wrong part is dropped only when the agent opened a source (class verified);
                          a judgement from knowledge or search snippets keeps it, flagged.
  no, re-check holds      dropped, with the reason.
  no, re-check fails / cannot_tell   unchanged apart from the note.
Usage: python -m engine.discovery.confirm import <file>   prints a summary; writes research/quality/confirm-<date>.json (the log)
"""
import json, os, sys
from collections import Counter
from engine import config
from engine.ingestion.market_data import licensing as LIC
from engine.discovery import recursive as R

PRIMARY = ("company_site", "company_release", "sec_filing", "exchange_filing", "patent", "government")
TO_VERDICT = dict(exact="correct", related="partly", no="wrong", cannot_tell="cannot_tell")

def _chains():
    out = {}
    for s in config.chain_sectors():
        for c in R.chains(s):
            out.setdefault(c["chain"], (s, c))
    return out

def outcome(claim, check):
    """The final match after the re-check: an exact or no verdict stands only when the re-check holds."""
    m = claim.get("match")
    if m in ("exact", "no"):
        if not check: return "cannot_tell"      # the re-check did not run: nothing is upgraded or dropped
        return m if check.get("holds") else (check.get("match") if check.get("match") != m else "cannot_tell")
    return m if m in ("related", "cannot_tell") else "cannot_tell"

def _src(s):
    s = s if isinstance(s, dict) else {}
    return {k: s[k] for k in ("url", "says", "source_type", "class", "date") if s.get(k)}

def apply(chains, claims, checks, date):
    """chains: {chain: (sector, chain dict)}. Returns the change log. Mutates the chain dicts."""
    chk = {c["idx"]: c for c in checks if isinstance(c, dict) and "idx" in c}
    log = []
    for cl in claims:
        ch = chains.get(cl.get("chain"))
        if not ch: log.append(dict(idx=cl.get("idx"), result="chain not found")); continue
        c = ch[1]; m = R._find_maker(c, cl.get("node_id"), cl.get("name"))
        if m is None or m.get("verdict") == "drop":
            log.append(dict(idx=cl.get("idx"), chain=c["chain"], node=cl.get("node_id"), company=cl.get("name"), result="maker not found")); continue
        final = outcome(cl, chk.get(cl.get("idx")))
        src = _src(cl.get("source"))
        rec = dict(date=date, verdict=TO_VERDICT[final], match=final, reason=(cl.get("reason") or "")[:500], source=src or None,
                   recheck=(chk.get(cl.get("idx")) or {}).get("why"))
        if final == "related":
            rec.update(related_product=(cl.get("related_product") or "")[:300] or None, better_node=cl.get("better_node") or None)
        m["confirmation"] = {k: v for k, v in rec.items() if v not in (None, "")}
        entry = dict(idx=cl.get("idx"), chain=c["chain"], node=m["node_id"], company=m["name"], match=cl.get("match"), final=final)
        if cl.get("listing_fix"): m["listing_check"] = cl["listing_fix"]; entry["listing_fix"] = cl["listing_fix"]
        if final == "exact" and src.get("class") == "verified" and src.get("source_type") in PRIMARY and src.get("url"):
            m.update(product_check="confirmed", product_evidence=src, verdict="keep"); entry["result"] = "confirmed"
        elif final == "no":
            m["verdict"] = "drop"; m["corrections"] = ((m.get("corrections") or "") + f" Confirmation {date}: {cl.get('reason')}").strip()
            c.setdefault("dropped", []).append(dict(m)); entry["result"] = "dropped"
        elif final == "related":
            target = cl.get("better_node")
            ids = {n["id"] for n in c["nodes"]}
            if target and target in ids and target != m["node_id"]:
                if not R._find_maker(c, target, m["name"]):
                    new = {k: m[k] for k in ("name", "status", "exchange", "ticker", "cik", "country", "parent_company") if m.get(k)}
                    new.update(node_id=target, makes=(cl.get("related_product") or "")[:300], verdict="not_checked", found_by=["confirmation"],
                               evidence=[dict(src, **{"class": src.get("class") or "hypothesis"})] if src else [], moved_from=m["node_id"])
                    c["makers"].append(new)
                if src.get("class") == "verified":      # a source was opened: the claim here is a near miss, drop it
                    m["verdict"] = "drop"
                    m["corrections"] = ((m.get("corrections") or "") + f" Confirmation {date}: makes {cl.get('related_product') or 'a related product'}, "
                                        f"not this part; listed under {target} instead.").strip()
                    c.setdefault("dropped", []).append(dict(m)); entry["result"] = f"moved to {target}"
                else:                                    # judged from knowledge or search snippets only: keep it, flagged, and add the lead
                    if m.get("verdict") != "drop": m["verdict"] = "keep_flagged"
                    entry["result"] = f"flagged, also listed under {target}"
            else:
                if m.get("verdict") != "drop": m["verdict"] = "keep_flagged"
                entry["result"] = "flagged near miss"
        else:
            entry["result"] = "noted"
        log.append(entry)
    return log

def import_file(path):
    d = LIC.read_json(path)
    date = d.get("date") or R.TODAY
    claims = [x for b in d.get("batches") or [] for x in b.get("claims") or []]
    checks = [x for b in d.get("batches") or [] for x in b.get("checks") or []]
    chains = _chains()
    log = apply(chains, claims, checks, date)
    touched = {e["chain"] for e in log if e.get("chain")}
    for name in touched:
        s, c = chains[name]; R.save(s, c)
    out = os.path.join(config.ROOT, "research", "quality", f"confirm-{date}.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    prev = LIC.read_json(out)["changes"] if os.path.exists(out) else []
    LIC.write_split(out, dict(date=date, changes=prev + log), indent=1, ensure_ascii=False)
    return log

def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    if len(a) != 2 or a[0] != "import":
        print(__doc__); return 2
    log = import_file(a[1])
    print(json.dumps(dict(Counter(e.get("result") for e in log)), indent=1))
    return 0

if __name__ == "__main__":
    sys.exit(main())
