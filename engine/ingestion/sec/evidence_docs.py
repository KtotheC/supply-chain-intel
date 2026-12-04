"""Fetch the filings that put a discovered company on the list.

Discovery (engine.discovery.sec_search) finds a company because some filing in the
last ~900 days names a tracked company near "customer" or "supplier". filing_text
only downloads each discovered company's latest annual report, which may not be
that filing. This step asks EDGAR full-text search, per company and per tracked
company it named, which filings contain the name, and adds those documents.

Run: python -m engine.ingestion.sec.evidence_docs --sector datacenter [--max-float 5e8] [--tickers AXTI,MEI]
     python -m engine.ingestion.sec.evidence_docs --sector datacenter --recent-8k 365 --tickers BWEN,TGEN
       (every 8-K press release exhibit from the last N days: contracts, orders and backlog are
        announced there first, often without naming the customer)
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

def recent_8k(cik, days):
    """EX-99 exhibits of the filer's 8-Ks in the last `days` days."""
    import datetime, re
    since = (datetime.date.fromisoformat(END) - datetime.timedelta(days=days)).isoformat()
    r = json.loads(fetch(f"https://data.sec.gov/submissions/CIK{cik}.json"))["filings"]["recent"]
    out = []
    for form, acc, date in zip(r["form"], r["accessionNumber"], r["filingDate"]):
        if form != "8-K" or date < since: continue
        folder = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc.replace('-', '')}"
        try: page = fetch(f"{folder}/{acc}-index.htm")
        except Exception: continue
        page = page.decode("utf-8", "replace") if isinstance(page, bytes) else page
        # the index page gives each document's type; file names vary by filing agent (ex99-1.htm, exh_991.htm, ...)
        for row in re.findall(r"<tr[^>]*>(.*?)</tr>", page, re.S):
            m = re.search(r'href="(/Archives/[^"]+\.(?:htm|html|txt))".*?<td[^>]*>\s*(EX-99[.\d]*)\s*</td>', row, re.S)
            if m:
                out.append(dict(cik=cik, filer="cik:" + cik, form=f"8-K {m.group(2)}", date=date, accession=acc, url="https://www.sec.gov" + m.group(1)))
    return out

def main(sector, max_float=5e8, tickers=None, recent_days=None):
    d = config.data_dir(sector)
    E = json.load(open(f"{d}/sec_edges.json"))
    terms = {n["id"]: n["terms"] for n in E["nodes"]}
    D = json.load(open(f"{d}/discovered.json"))["companies"]
    want = {t.upper() for t in tickers} if tickers else None
    picked = [c for c in D if (want and want & {t.upper() for t in c.get("tickers", [])}) or
              (not want and (c.get("float") or {}).get("val") is not None and c["float"]["val"] <= max_float)]
    docs = json.load(gzip.open(f"{d}/docs.json.gz", "rt"))
    seen = {x["url"] for x in docs}
    per, new = {}, []
    if recent_days:
        print(f"{len(picked)} companies: 8-K exhibits from the last {recent_days} days", file=sys.stderr, flush=True)
        with ThreadPoolExecutor(4) as ex:
            found = list(ex.map(lambda c: recent_8k(c["cik"], recent_days), picked))
        cap = 10**6
    else:
        jobs = [(c["cik"], t) for c in picked for a in c["anchors"] for t in terms.get(a, [])]
        print(f"{len(picked)} companies, {len(jobs)} searches", file=sys.stderr, flush=True)
        with ThreadPoolExecutor(4) as ex:
            found = list(ex.map(lambda j: hits(*j), jobs))
        cap = PER_COMPANY
    for ds in found:
        for x in ds:
            if x["url"] in seen or per.get(x["cik"], 0) >= cap: continue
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
    ap.add_argument("--recent-8k", type=int, metavar="DAYS", help="fetch all 8-K EX-99 exhibits from the last DAYS days instead of searching")
    a = ap.parse_args()
    main(a.sector, a.max_float, a.tickers.split(",") if a.tickers else None, a.recent_8k)
