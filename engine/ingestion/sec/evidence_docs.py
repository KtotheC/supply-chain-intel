"""Fetch the filings that put a discovered company on the list.

Discovery (engine.discovery.sec_search) finds a company because some filing in the
last ~900 days names a tracked company near "customer" or "supplier". filing_text
only downloads each discovered company's latest annual report, which may not be
that filing. This step asks EDGAR full-text search, per company and per tracked
company it named, which filings contain the name, and adds those documents.

Run: python -m engine.ingestion.sec.evidence_docs --sector datacenter [--max-float 5e8] [--tickers AXTI,MEI]
In/out: sectors/<s>/data/docs.json.gz (documents appended, deduplicated by URL)
"""
import gzip, json, sys, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from engine import config
from engine.ingestion.sec.http import fetch
from engine.ingestion.sec.filing_text import to_text
from engine.discovery.sec_search import START, END

FORMS = "10-K,10-Q,20-F,40-F,8-K,6-K"
PER_TERM, PER_COMPANY = 3, 8

def hits(cik, term):
    url = "https://efts.sec.gov/LATEST/search-index?" + urllib.parse.urlencode(
        dict(q=f'"{term}"', forms=FORMS, dateRange="custom", startdt=START, enddt=END, ciks=cik))
    r = json.loads(fetch(url, min_interval=0.15))
    out = []
    for h in sorted(r.get("hits", {}).get("hits", []), key=lambda h: h["_source"]["file_date"], reverse=True)[:PER_TERM]:
        adsh, fn = h["_id"].split(":", 1)
        out.append(dict(cik=cik, filer="cik:" + cik, form=" ".join(x for x in (h["_source"].get("form"), h["_source"].get("file_type")) if x),
                        date=h["_source"]["file_date"], accession=adsh,
                        url=f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{adsh.replace('-', '')}/{fn}"))
    return out

def main(sector, max_float=5e8, tickers=None):
    d = config.data_dir(sector)
    E = json.load(open(f"{d}/sec_edges.json"))
    terms = {n["id"]: n["terms"] for n in E["nodes"]}
    D = json.load(open(f"{d}/discovered.json"))["companies"]
    want = {t.upper() for t in tickers} if tickers else None
    picked = [c for c in D if (want and want & {t.upper() for t in c.get("tickers", [])}) or
              (not want and (c.get("float") or {}).get("val") is not None and c["float"]["val"] <= max_float)]
    jobs = [(c["cik"], t) for c in picked for a in c["anchors"] for t in terms.get(a, [])]
    print(f"{len(picked)} companies, {len(jobs)} searches", file=sys.stderr, flush=True)
    with ThreadPoolExecutor(4) as ex:
        found = list(ex.map(lambda j: hits(*j), jobs))
    docs = json.load(gzip.open(f"{d}/docs.json.gz", "rt"))
    seen = {x["url"] for x in docs}
    per, new = {}, []
    for ds in found:
        for x in ds:
            if x["url"] in seen or per.get(x["cik"], 0) >= PER_COMPANY: continue
            seen.add(x["url"]); per[x["cik"]] = per.get(x["cik"], 0) + 1; new.append(x)
    print(f"{len(new)} new documents for {len(per)} companies", file=sys.stderr, flush=True)
    def get(x):
        return dict(x, text=to_text(fetch(x["url"])))
    with ThreadPoolExecutor(4) as ex:
        new = list(ex.map(get, new))
    docs += new
    with gzip.open(f"{d}/docs.json.gz", "wt") as f: json.dump(docs, f)
    print(f"docs.json.gz now holds {len(docs)} documents", file=sys.stderr)

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--sector", required=True)
    ap.add_argument("--max-float", type=float, default=5e8)
    ap.add_argument("--tickers", help="comma-separated; overrides --max-float")
    a = ap.parse_args()
    main(a.sector, a.max_float, a.tickers.split(",") if a.tickers else None)
