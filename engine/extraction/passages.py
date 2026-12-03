"""Deterministic passage extraction.

Scans every downloaded filing once for the names of tracked companies, cuts the
sentence around each match, classifies it (engine.extraction.classify_rules) and
keeps the original evidence: passage, form, filing date, accession, URL.
Also collects company names that appear in supplier sentences but are not tracked.

Run: python -m engine.extraction.passages --sector datacenter
In:  sectors/<s>/data/docs.json.gz, sec_edges.json   Out: sectors/<s>/data/passages.json.gz
"""
import gzip, json, re, sys
from collections import Counter, defaultdict
from engine import config
from engine.extraction.classify_rules import classify, PATTERNS

MAX_PER_PAIR = 30
SUPPLIER_CUE = re.compile(r"\b(suppliers?|vendors?|supplied by|sole[- ]source|single[- ]source|contract manufactur\w*|foundr(y|ies)|we (purchase|procure|source|rely))\b", re.I)
ORG = re.compile(r"\b((?:[A-Z][A-Za-z0-9&\-]+\.? ){0,3}[A-Z][A-Za-z0-9&\-]+),? (?:Inc\.?|Incorporated|Corp\.?|Corporation|Co\., Ltd\.?|Ltd\.?|Limited|LLC|plc|S\.A\.|AG|N\.V\.|SE|GmbH)(?=[\s,.;)])")
GENERIC = re.compile(r"^(The|Our|We|In|For|As|Such|This|These|Each|Other|Certain|Any|All|Company|Holdings?|Group|International|Technologies|Systems|Services|Inc|See|Under|From|With)$")

def sentence_around(text, start, end):
    lo = max(0, start - 700)
    a = max(text.rfind("\n", 0, start), text.rfind(". ", lo, start), text.rfind("; ", lo, start)) + 1
    ends = [i for i in (text.find("\n", end), text.find(". ", end)) if i != -1]
    b = min(ends) + 1 if ends else len(text)
    s = text[a:b].strip()
    if len(s) > 520:  # long table rows and run-ons: keep a window around the match
        mid = start - a
        s = ("…" if mid > 260 else "") + s[max(0, mid - 260):mid + 260].strip() + "…"
    return s, a

def main(sector):
    d = config.data_dir(sector)
    E = json.load(open(f"{d}/sec_edges.json"))
    U = config.load_sector(sector)
    alias = {t: n["id"] for n in E["nodes"] for t in n["terms"]}
    known_first = {t.split()[0].lower() for t in alias}
    rx = re.compile(r"(?<![A-Za-z0-9])(" + "|".join(sorted(map(re.escape, alias), key=len, reverse=True)) + r")(?![A-Za-z0-9])")
    docs = json.load(gzip.open(f"{d}/docs.json.gz", "rt"))
    out, per_pair, seen = [], Counter(), set()
    cand = defaultdict(lambda: dict(n=0, filers=set(), example=None))
    for doc in docs:
        a, text = doc["filer"], doc["text"]
        for m in rx.finditer(text):
            b = alias[m.group(1)]
            if b == a or (a, b) in U.EXCLUDE or per_pair[(a, b)] >= MAX_PER_PAIR: continue
            s, off = sentence_around(text, m.start(), m.end())
            key = (a, b, s[:160])
            if len(s) < 40 or key in seen: continue
            seen.add(key); per_pair[(a, b)] += 1
            c = classify(s, m.group(1))
            out.append(dict(subject=a, object=b, alias=m.group(1), passage=s, offset=off, form=doc["form"],
                            filing_date=doc["date"], accession=doc.get("accession") or doc["url"].split("/")[-2],
                            url=doc["url"], **c))
        for line in text.split("\n"):
            if len(line) > 4000 or not SUPPLIER_CUE.search(line): continue
            for om in ORG.finditer(line):
                name = om.group(1).strip()
                if GENERIC.match(name.split()[0]) or len(name) < 3 or name.split()[0].lower() in known_first: continue
                c = cand[name]; c["n"] += 1; c["filers"].add(a)
                if not c["example"]:
                    c["example"] = dict(passage=line[max(0, om.start() - 220):om.end() + 220].strip(), url=doc["url"], filer=a)
    cands = sorted(([k, v] for k, v in cand.items() if len(v["filers"]) >= 2 or v["n"] >= 4), key=lambda kv: (-len(kv[1]["filers"]), -kv[1]["n"]))[:150]
    with gzip.open(f"{d}/passages.json.gz", "wt") as f:
        json.dump(dict(passages=out, candidates=[dict(name=k, n=v["n"], filers=sorted(v["filers"]), example=v["example"]) for k, v in cands]), f)
    print(f"{len(out)} passages from {len(docs)} docs:", Counter(p["type"] for p in out).most_common(),
          "| confidence:", Counter(p["confidence"] for p in out).most_common(), file=sys.stderr)

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0]); ap.add_argument("--sector", required=True)
    main(ap.parse_args().sector)
