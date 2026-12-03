"""EPA ECHO air-program facility search (Clean Air Act permits). Industry-agnostic:
callers pass ECHO query parameters such as p_ncs (NAICS) or p_fn (facility name)."""
import json, sys, time, urllib.request, urllib.parse

UA = {"User-Agent": "SupplyChainIntel/0.1"}
BASE = "https://echodata.epa.gov/echo/air_rest_services."

def _get(fn, **p):
    p["output"] = "JSON"
    url = BASE + fn + "?" + urllib.parse.urlencode(p)
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                return json.load(r)["Results"]
        except Exception as e:
            print("retry", fn, e, file=sys.stderr); time.sleep(3 * (i + 1))
    raise RuntimeError("failed " + url)

def facilities(label, **query):
    """All facility rows for one ECHO query, each tagged with _query=label."""
    r = _get("get_facilities", responseset=1000, **query)
    n, qid = int(r.get("QueryRows", 0)), r.get("QueryID")
    rows, page = [], 1
    while qid and len(rows) < n:
        f = _get("get_qid", qid=qid, pageno=page).get("Facilities", [])
        if not f: break
        rows += f; page += 1
    print(f"{label}: {n} rows, got {len(rows)}", file=sys.stderr)
    for x in rows: x["_query"] = label
    return rows

def collect(queries):
    """Run [(label, query_dict)] and merge rows by SourceID, keeping every matching label."""
    seen, out = {}, []
    for label, q in queries:
        for x in facilities(label, **q):
            sid = x["SourceID"]
            if sid in seen: seen[sid]["_query"] += "|" + label; continue
            seen[sid] = x; out.append(x)
    return out
