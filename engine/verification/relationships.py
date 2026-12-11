"""Roll classified passages up into relationships, with confidence and corroboration.

A relationship is (subject A, object B, type), read "A <type> B". It keeps every
supporting passage as evidence (best first) and records:
  confidence       high / medium / low
  corroborated     B's own filing states the mirror relationship (B purchases_from A, etc.)
  exposure_pct     latest disclosed share of A's revenue from B (supplies only)
  purchase_share_pct, contract_value_usd when disclosed
  commitment       strongest commitment level stated (capacity_reservation ... customer), with its passage
  exposure_basis   "segment" when the share is of one business line's sales, not total revenue
  stale            A filed a later annual report that no longer names B
  needs_review     true when confidence is not high or the pair has conflicting types:
                   these go to the LLM stage (engine.extraction.llm_classify)

Run: python -m engine.verification.relationships --sector datacenter
In:  sectors/<s>/data/passages.json.gz [+ llm_labels.json if present]
Out: sectors/<s>/data/relationships.json
"""
import gzip, json, os, sys
from collections import Counter, defaultdict
from engine import config
from engine.extraction.classify_rules import OPPOSITE, DIRECTIONAL, COMMIT_RANK

RANK = {"high": 3, "medium": 2, "low": 1}
EVIDENCE_PER_REL = 6

def main(sector):
    d = config.data_dir(sector)
    P = json.load(gzip.open(f"{d}/passages.json.gz", "rt"))
    passages = P["passages"]
    llm_f = f"{d}/llm_labels.json"
    if os.path.exists(llm_f):  # LLM labels override rule labels passage by passage
        labels = json.load(open(llm_f))
        for p in passages:
            lab = labels.get(f'{p["accession"]}:{p["offset"]}:{p["object"]}')
            if lab:
                p.update(type=lab["type"], confidence=lab["confidence"], llm=lab)
                for k in ("exposure_pct", "contract_value_usd", "products"):
                    if lab.get(k) is not None: p[k] = lab[k]
                if p["type"] not in ("supplies", "purchases_from", "contract_with"): p.pop("commitment", None)
                elif p["type"] == "supplies" and not p.get("commitment"): p["commitment"] = "customer"

    groups = defaultdict(list)
    for p in passages:
        groups[(p["subject"], p["object"], p["type"])].append(p)
    rels = {}
    for (a, b, t), ps in groups.items():
        ps.sort(key=lambda p: p["filing_date"], reverse=True)  # newest first, then by strength (stable sort)
        ps.sort(key=lambda p: (-RANK[p["confidence"]], "exposure_pct" not in p, not p["form"].startswith(("10-K", "20-F", "40-F"))))
        best = max(RANK[p["confidence"]] for p in ps)
        conf = {3: "high", 2: "medium", 1: "low"}[best]
        clean = [p for p in ps if p["confidence"] == "medium" and not any(x.startswith("context:") for x in p.get("signals", []))]
        if conf == "medium" and len(clean) >= 3 and len({p["accession"] for p in clean}) >= 2:
            conf = "high"  # repeated medium evidence across separate filings
        # latest disclosed share; an exact figure beats a "more than" floor from the same filing date
        exp = sorted(((p["filing_date"], "exposure_qualifier" not in p, p["exposure_pct"], p.get("exposure_qualifier")) for p in ps if p.get("exposure_pct") is not None), reverse=True)
        comb = max((p["combined_exposure_pct"] for p in ps if p.get("combined_exposure_pct")), default=None)
        pur = sorted(((p["filing_date"], p["purchase_share_pct"]) for p in ps if p.get("purchase_share_pct") is not None), reverse=True)
        val = max((p["contract_value_usd"] for p in ps if p.get("contract_value_usd")), default=None)
        com = max((p for p in ps if p.get("commitment") and p["confidence"] != "low"), key=lambda p: (COMMIT_RANK[p["commitment"]], p["filing_date"]), default=None)
        rels[(a, b, t)] = dict(subject=a, object=b, type=t, confidence=conf, corroborated=False,
            exposure_pct=exp[0][2] if exp else None, exposure_date=exp[0][0] if exp else None,
            exposure_qualifier=exp[0][3] if exp else None, combined_exposure_pct=comb,
            exposure_basis=next((p.get("exposure_basis") for p in ps if p.get("exposure_pct") == (exp[0][2] if exp else None)), None),
            commitment=com["commitment"] if com else None,
            commitment_evidence={k: com.get(k) for k in ("passage", "form", "filing_date", "url")} if com else None,
            purchase_share_pct=pur[0][1] if pur else None, contract_value_usd=val,
            passages=len(ps), filings=len({p["accession"] for p in ps}),
            first_seen=min(p["filing_date"] for p in ps), last_seen=max(p["filing_date"] for p in ps),
            evidence=[{k: p.get(k) for k in ("passage", "form", "filing_date", "accession", "url", "confidence", "signals", "exposure_pct", "exposure_qualifier", "exposure_basis", "combined_exposure_pct", "contract_value_usd", "commitment", "llm")} for p in ps[:EVIDENCE_PER_REL]])
    # stale: A's latest annual report is newer than the last filing naming B
    latest_annual = {}
    if os.path.exists(f"{d}/docs.json.gz"):
        for x in json.load(gzip.open(f"{d}/docs.json.gz", "rt")):
            if x.get("form", "").startswith(("10-K", "20-F", "40-F")) and "EX-" not in x.get("form", ""):
                latest_annual[x["filer"]] = max(latest_annual.get(x["filer"], ""), x["date"])
    for r in rels.values():
        la = latest_annual.get(r["subject"])
        r["stale"] = bool(la and la > r["last_seen"] and r["type"] in DIRECTIONAL)
        r["latest_annual"] = la
    # corroboration: B's filing states the mirror relationship
    for (a, b, t), r in rels.items():
        if t in OPPOSITE:
            m = rels.get((b, a, OPPOSITE[t]))
            if m and RANK[m["confidence"]] >= 2 and RANK[r["confidence"]] >= 2:
                r["corroborated"] = True; r["confidence"] = "high"
    # conflicts within a pair
    pair_types = defaultdict(set)
    for (a, b, t), r in rels.items():
        if r["confidence"] != "low": pair_types[(a, b)].add(t)
    for (a, b, t), r in rels.items():
        types = pair_types[(a, b)]
        conflict = t in OPPOSITE and OPPOSITE[t] in types
        r["conflict"] = conflict
        r["needs_review"] = r["confidence"] != "high" or conflict
    out = sorted(rels.values(), key=lambda r: (-RANK[r["confidence"]], -(r["exposure_pct"] or 0), -r["passages"]))
    from engine.discovery.parts import redact_emails  # SEC exhibit quotes can carry personal contact addresses
    json.dump(redact_emails(dict(relationships=out, candidates=P.get("candidates", []))), open(f"{d}/relationships.json", "w"))
    c = Counter((r["type"], r["confidence"]) for r in out)
    print(f"{len(out)} relationships;", sum(r['corroborated'] for r in out), "corroborated;",
          sum(1 for r in out if r["exposure_pct"]), "with exposure %;", sum(r["needs_review"] for r in out), "need review", file=sys.stderr)
    for t in ["supplies", "purchases_from", "licenses_to", "licenses_from", "competes_with", "contract_with", "partner", "mentions"]:
        print(f"  {t:15} high {c[(t,'high')]:5}  medium {c[(t,'medium')]:5}  low {c[(t,'low')]:5}", file=sys.stderr)

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0]); ap.add_argument("--sector", required=True)
    main(ap.parse_args().sector)
