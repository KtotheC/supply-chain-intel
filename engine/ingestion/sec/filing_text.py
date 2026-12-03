"""Download filing text for every SEC filer in the universe.

Per filer: latest annual report (10-K / 20-F / 40-F) and latest 10-Q primary
documents, plus up to 3 press-release exhibits (EX-99) per company pair found
by fetch_sec.py. Writes data/docs.json: [{cik, filer, form, date, url, text}].
Usage: python3 fetch_text.py data/sec_edges.json data/docs.json.gz [data/discovered.json]
Discovered companies (outside the universe) get their latest 10-K/10-Q too, as filer "cik:<CIK>".
"""
import html, json, re, sys, gzip
from concurrent.futures import ThreadPoolExecutor
from engine import config
from engine.ingestion.sec.http import fetch

TAG = re.compile(r"(?is)<(script|style|head)\b.*?</\1>|<ix:header.*?</ix:header>")
BLOCK = re.compile(r"(?i)</?(p|div|br|tr|li|h\d|table|td|th)\b[^>]*>")
ANY = re.compile(r"<[^>]+>")

def to_text(b):
    s = b.decode("utf-8", "ignore")
    s = TAG.sub(" ", s); s = BLOCK.sub("\n", s); s = ANY.sub(" ", s)
    s = html.unescape(s).replace("\xa0", " ")
    s = re.sub(r"[ \t]+", " ", s)
    return re.sub(r"\n\s*\n+", "\n", s)

def latest_docs(node):
    cik = node["cik"]
    sub = json.loads(fetch(f"https://data.sec.gov/submissions/CIK{cik}.json"))
    r = sub["filings"]["recent"]; out, seen = [], set()
    for form, date, acc, doc in zip(r["form"], r["filingDate"], r["accessionNumber"], r["primaryDocument"]):
        kind = "annual" if form in ("10-K", "20-F", "40-F") else "quarter" if form == "10-Q" else None
        if not kind or kind in seen or not doc or kind not in node.get("kinds", ("annual", "quarter")): continue
        seen.add(kind)
        out.append(dict(cik=cik, filer=node["id"], form=form, date=date, accession=acc,
                        url=f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc.replace('-', '')}/{doc}"))
        if len(seen) == len(node.get("kinds", (1, 2))): break
    return out

def main(edges_f, out_f, disc_f=None, max_float=2e9):
    E = json.load(open(edges_f))
    nodes = {n["id"]: n for n in E["nodes"]}
    filers = [n for n in E["nodes"] if n.get("cik")]
    if disc_f:
        for c in json.load(open(disc_f))["companies"]:
            flt = (c.get("float") or {}).get("val")
            if flt is not None and flt > max_float: continue
            filers.append(dict(id="cik:" + c["cik"], cik=c["cik"], kinds=("annual",)))
    with ThreadPoolExecutor(4) as ex:
        docs = [d for ds in ex.map(latest_docs, filers) for d in ds]
    seen = {d["url"] for d in docs}
    for e in E["edges"]:
        n = 0
        for ev in e["evidence"]:
            if n >= 3: break
            if (ev.get("type") or "").upper().startswith("EX-99") and ev["url"] not in seen:
                seen.add(ev["url"]); n += 1
                docs.append(dict(cik=nodes[e["source"]]["cik"], filer=e["source"], form=ev["form"] + " " + ev["type"],
                                 date=ev["date"], url=ev["url"]))
    print(f"{len(docs)} documents to fetch", file=sys.stderr, flush=True)
    done = [0]
    def get(d):
        d = dict(d, text=to_text(fetch(d["url"])))
        done[0] += 1
        if done[0] % 50 == 0: print(f"  {done[0]}/{len(docs)}", file=sys.stderr, flush=True)
        return d
    with ThreadPoolExecutor(4) as ex:
        docs = list(ex.map(get, docs))
    with gzip.open(out_f, "wt") as f: json.dump(docs, f)
    print(f"wrote {len(docs)} docs, {sum(len(d['text']) for d in docs)/1e6:.0f}M chars", file=sys.stderr)

def cli():
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--sector", required=True)
    ap.add_argument("--no-discovered", action="store_true", help="skip companies found by discovery")
    ap.add_argument("--max-float", type=float, default=2e9, help="discovered companies above this public float are skipped")
    a = ap.parse_args()
    d = config.data_dir(a.sector)
    main(f"{d}/sec_edges.json", f"{d}/docs.json.gz", None if a.no_discovered else f"{d}/discovered.json", a.max_float)

if __name__ == "__main__":
    cli()
