"""Find SEC filers that make a product, by EDGAR full-text search.

Searches annual and quarterly reports for a product phrase plus a maker cue
("we manufacture", "our products include", ...), groups hits by filer, and can
quote the matching sentences from each filer's latest document. It finds
companies whatever they call their market, so a maker of turbine castings shows up
even if it has never written "data center" or "AI".

Usage:
  python -m engine.discovery.product_search "indium phosphide" --quotes 3
  python -m engine.discovery.product_search "investment castings" --cue none --forms 10-K,20-F --json
Results are SEC filers only; non-SEC makers come from the research records in
sectors/<sector>/chains/.
"""
import argparse, datetime, html, json, re, sys, urllib.parse
from engine.ingestion.sec.http import fetch

# EFTS has no grouping; each cue phrase is its own query and the results are merged.
MAKER_CUES = {
    "make": ["we manufacture", "we produce", "our products include", "we design and manufacture", "manufacturer of"],
    "supply": ["we supply", "supplier of", "our customers include"],
    "buy": ["raw materials", "we purchase", "sole source", "single source"],
    "none": [],
}
DISPLAY = re.compile(r"^(.*?)\s+(?:\(([^)]*)\)\s+)?\(CIK (\d+)\)$")

def efts(q, forms, start, end, page=0):
    p = dict(q=q, forms=forms, dateRange="custom", startdt=start, enddt=end)
    if page: p["from"] = page * 100
    return json.loads(fetch("https://efts.sec.gov/LATEST/search-index?" + urllib.parse.urlencode(p), min_interval=0.15))

def parse_display(s):
    m = DISPLAY.match(s.strip())
    if not m: return dict(name=s, tickers=[], cik=None)
    name, tk, cik = m.groups()
    return dict(name=name.strip(), tickers=[t.strip() for t in (tk or "").split(",") if t.strip()], cik=cik.zfill(10))

def doc_url(hit):
    adsh, fn = hit["_id"].split(":", 1)
    cik = int(hit["_source"]["ciks"][0])
    return f"https://www.sec.gov/Archives/edgar/data/{cik}/{adsh.replace('-', '')}/{fn}"

def text_of(b):
    t = b.decode("utf-8", "ignore")
    t = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", t)
    t = re.sub(r"(?s)<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t))

def quotes(url, phrase, n=3, width=320):
    """Sentences in the document that contain the phrase (case-insensitive)."""
    t = text_of(fetch(url))
    words = [w for w in re.findall(r"[A-Za-z0-9\-]+", phrase) if len(w) > 2]
    pat = re.compile(r"\s+".join(re.escape(w) for w in words), re.I) if words else None
    out = []
    for m in (pat.finditer(t) if pat else []):
        a = t.rfind(". ", 0, m.start()); a = 0 if a < 0 or m.start() - a > width else a + 2
        e = t.find(". ", m.end()); e = len(t) if e < 0 or e - m.end() > width else e + 1
        s = t[a:e].strip()
        if s not in out: out.append(s)
        if len(out) >= n: break
    return out

def search(phrase, cue="make", forms="10-K,20-F,40-F,10-Q", years=2.5, pages=3, extra=""):
    end = datetime.date.today()
    start = end - datetime.timedelta(days=int(365 * years))
    base = f'"{phrase}"' if not phrase.startswith('"') else phrase
    if extra: base += " " + extra
    queries = [f'{base} "{c}"' for c in MAKER_CUES[cue]] or [base]
    filers, total = {}, 0
    for q in queries:
        for p in range(pages):
            d = efts(q, forms, start.isoformat(), end.isoformat(), p)
            total += d["hits"]["total"]["value"]
            hits = d["hits"]["hits"]
            for h in hits:
                s = h["_source"]
                who = parse_display(s["display_names"][0])
                k = who["cik"] or who["name"]
                f = filers.setdefault(k, dict(who, sic=(s.get("sics") or [None])[0], location=(s.get("biz_locations") or [None])[0],
                                              hits=0, cues=[], docs=set(), latest=None))
                if h["_id"] not in f["docs"]:
                    f["docs"].add(h["_id"]); f["hits"] += 1
                c = q[len(base):].strip().strip('"')
                if c and c not in f["cues"]: f["cues"].append(c)
                if not f["latest"] or s["file_date"] > f["latest"]["date"]:
                    f["latest"] = dict(form=s["form"], date=s["file_date"], url=doc_url(h))
            if len(hits) < 100: break
    for f in filers.values(): del f["docs"]
    q = " | ".join(queries)
    return dict(query=q, forms=forms, start=start.isoformat(), total_hits=total, 
                filers=sorted(filers.values(), key=lambda f: (-f["hits"], f["name"])))

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("phrase")
    ap.add_argument("--cue", default="make", choices=sorted(MAKER_CUES))
    ap.add_argument("--forms", default="10-K,20-F,40-F,10-Q")
    ap.add_argument("--years", type=float, default=2.5)
    ap.add_argument("--extra", default="", help="more EFTS query terms, e.g. 'turbine'")
    ap.add_argument("--quotes", type=int, default=0, help="quote N sentences from each of the top filers' latest document")
    ap.add_argument("--top", type=int, default=15)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    r = search(a.phrase, a.cue, a.forms, a.years, extra=a.extra)
    r["filers"] = r["filers"][:a.top] if a.top else r["filers"]
    if a.quotes:
        for f in r["filers"]:
            try: f["quotes"] = quotes(f["latest"]["url"], a.phrase.strip('"'), a.quotes)
            except Exception as e: f["quotes"] = [f"(could not read: {e})"]
    if a.json:
        json.dump(r, sys.stdout, indent=1); print(); return
    print(f"{r['query']}\n[{r['forms']} since {r['start']}]  {r['total_hits']} document hits across queries")
    for f in r["filers"]:
        print(f"{f['hits']:3}  {f['name']}  {','.join(f['tickers']) or '-'}  CIK {f['cik']}  SIC {f['sic']}  {f['location'] or ''}  cues: {', '.join(f['cues'])}")
        print(f"     latest {f['latest']['form']} {f['latest']['date']}  {f['latest']['url']}")
        for q in f.get("quotes", []):
            print("     > " + q[:400])

if __name__ == "__main__":
    main()
