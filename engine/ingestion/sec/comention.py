"""Build supply-chain edges from SEC EDGAR full-text search.

Edge A->B weight = number of A's filings (2024+) that name B.
Uses efts.sec.gov (search) and data.sec.gov only.
Usage: python3 fetch_sec.py OUT.json
"""
import json, sys, time, datetime, hashlib, os, threading, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from engine import config
from engine.ingestion.sec.http import _wait_turn

UA = {"User-Agent": "DCSupplyChainMap/0.1"}
FORMS = "10-K,10-Q,8-K,20-F,6-K,40-F"
START, END = "2024-01-01", datetime.date.today().isoformat()
_last = [0.0]
_lock = threading.Lock()

CACHE = os.path.join(config.CACHE, "efts")
os.makedirs(CACHE, exist_ok=True)

def get(url):
    fn = os.path.join(CACHE, hashlib.sha1(url.encode()).hexdigest() + ".json")
    try:
        with open(fn) as f: return json.load(f)
    except (OSError, ValueError):
        pass        # missing, or a partial file from an interrupted run: fetch again
    d = _fetch(url)
    tmp = f"{fn}.{os.getpid()}.{threading.get_ident()}.tmp"   # atomic, as in engine.ingestion.sec.http.fetch
    with open(tmp, "w") as f: json.dump(d, f)
    os.replace(tmp, fn)
    return d

def _fetch(url):
    for i in range(5):
        _wait_turn(0.15)  # shared pacing across threads and processes (engine.ingestion.sec.http)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return json.load(r)
        except Exception as e:
            print("  retry", e, file=sys.stderr); time.sleep(2 * (i + 1))
    raise RuntimeError(url)

def search(**p):
    return get("https://efts.sec.gov/LATEST/search-index?" + urllib.parse.urlencode(p))

def resolve_cik(ticker):
    for h in search(keysTyped=ticker)["hits"]["hits"]:
        tk = [t.strip() for t in (h["_source"].get("tickers") or "").split(",")]
        if ticker in tk:
            return h["_id"].zfill(10), h["_source"]["entity"]
    return None, None

def main(sector, out):
    U = config.load_sector(sector)
    COMPANIES, TIERS, EXCLUDE = U.COMPANIES, U.TIERS, U.EXCLUDE
    nodes = []
    for tk, name, tier, terms in COMPANIES:
        cik = ent = None
        if tk:
            cik, ent = resolve_cik(tk)
            print(f"{tk:6} -> {cik} {ent}", file=sys.stderr)
        nodes.append(dict(id=tk or name, ticker=tk, name=name, tier=tier, terms=terms, cik=cik, entity=ent))
    filers = [n for n in nodes if n["cik"]]
    by_cik = {n["cik"]: n for n in filers}
    chunks = [filers[i:i + 25] for i in range(0, len(filers), 25)]

    counts = {}  # (filer_id, target_id) -> max doc count across target's terms
    jobs = [(tgt, term, ch) for tgt in nodes for term in tgt["terms"] for ch in chunks]
    with ThreadPoolExecutor(4) as ex:
        results = list(ex.map(lambda j: search(q=f'"{j[1]}"', forms=FORMS, dateRange="custom", startdt=START,
                                               enddt=END, ciks=",".join(n["cik"] for n in j[2])), jobs))
    for (tgt, term, ch), r in zip(jobs, results):
        for b in r["aggregations"]["entity_filter"]["buckets"]:
            cik = b["key"].rsplit("CIK ", 1)[-1].rstrip(")")
            src = by_cik.get(cik)
            if not src or src["id"] == tgt["id"] or (src["id"], tgt["id"]) in EXCLUDE: continue
            k = (src["id"], tgt["id"])
            if b["doc_count"] > counts.get(k, (0,))[0]:
                counts[k] = (b["doc_count"], term)
    print(f"term phase done: {len(counts)} filer->target pairs", file=sys.stderr, flush=True)

    nid = {n["id"]: n for n in nodes}
    todo = [(s, t, term) for (s, t), (cnt, term) in counts.items()
            if TIERS[nid[s]["tier"]][1] != TIERS[nid[t]["tier"]][1]]
    print(f"evidence queries: {len(todo)}", file=sys.stderr, flush=True)
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(lambda j: search(q=f'"{j[2]}"', forms=FORMS, dateRange="custom", startdt=START, enddt=END,
                                     ciks=nid[j[0]]["cik"]), todo))
    edges = []
    for (s, t), (cnt, term) in sorted(counts.items(), key=lambda kv: -kv[1][0]):
        src = nid[s]
        if TIERS[src["tier"]][1] == TIERS[nid[t]["tier"]][1]:
            edges.append(dict(source=s, target=t, docs=cnt, term=term, evidence=[])); continue
        r = search(q=f'"{term}"', forms=FORMS, dateRange="custom", startdt=START, enddt=END, ciks=src["cik"])
        docs = []
        for h in sorted(r["hits"]["hits"], key=lambda h: h["_source"]["file_date"], reverse=True)[:6]:
            adsh, fn = h["_id"].split(":", 1)
            docs.append(dict(form=h["_source"]["form"], date=h["_source"]["file_date"], type=h["_source"].get("file_type"),
                             url=f"https://www.sec.gov/Archives/edgar/data/{int(src['cik'])}/{adsh.replace('-','')}/{fn}"))
        edges.append(dict(source=s, target=t, docs=cnt, term=term, evidence=docs))
        if len(edges) % 100 == 0: print(f"  evidence {len(edges)}/{len(counts)}", file=sys.stderr, flush=True)
    json.dump(dict(generated=END, window=[START, END], forms=FORMS, tiers=TIERS, excluded=[dict(source=a, target=b, reason=r) for (a, b), r in EXCLUDE.items()], nodes=nodes, edges=edges),
              open(out, "w"), indent=1)
    print(f"{len(nodes)} nodes, {len(edges)} edges", file=sys.stderr)

def cli():
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--sector", required=True)
    a = ap.parse_args()
    d = config.data_dir(a.sector)
    main(a.sector, f"{d}/sec_edges.json")

if __name__ == "__main__":
    cli()
