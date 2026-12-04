"""Find customers that invest in their suppliers: convertible notes, loans, equity,
warrants, prepayments and capacity deposits from a large buyer to a (usually
smaller) supplier, like Micron's $10M senior convertible note into Silvaco (Aug 2026).

These are not revenue. They are a separate signal: the customer is paying to secure
or accelerate the supplier's product. They also change the supplier's balance sheet
(a note is debt, a prepayment is a liability) and can dilute it (conversion,
warrants).

Method: EDGAR full-text search over 8-K, 10-Q and 10-K for each (large buyer,
instrument phrase) pair; then a sentence in the hit document must name the buyer
next to the instrument with the filer as the recipient ("we entered into a
Convertible Note Purchase Agreement with Micron"). Filings by the buyer itself,
blank-check companies and financial filers are skipped.

Usage: python -m engine.discovery.customer_investments [--since 2024-06-01] [--out research/customer_investments.json]
"""
import argparse, datetime, json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
from engine import config
from engine.discovery import product_search as ps
from engine.ingestion.sec.http import fetch

# buyer -> name pattern as it appears in a supplier's filing
BUYERS = {
    "Micron": r"Micron(?: Technology)?", "NVIDIA": r"NVIDIA", "AMD": r"Advanced Micro Devices|AMD", "Intel": r"Intel Corporation|Intel",
    "TSMC": r"Taiwan Semiconductor Manufacturing|TSMC", "Samsung": r"Samsung", "SK hynix": r"SK [Hh]ynix",
    "Microsoft": r"Microsoft", "Amazon": r"Amazon(?:\.com)?|Amazon Web Services|AWS", "Google": r"Google|Alphabet", "Meta": r"Meta Platforms",
    "Oracle": r"Oracle", "Apple": r"Apple Inc\.?|Apple", "Broadcom": r"Broadcom", "Marvell": r"Marvell", "Cisco": r"Cisco",
    "Applied Materials": r"Applied Materials", "Lam Research": r"Lam Research", "KLA": r"KLA Corporation|KLA", "ASML": r"ASML",
    "GE Vernova": r"GE Vernova", "Siemens Energy": r"Siemens Energy", "Mitsubishi": r"Mitsubishi (?:Heavy|Power|Corporation)",
    "Caterpillar": r"Caterpillar", "Cummins": r"Cummins", "Vertiv": r"Vertiv", "Schneider Electric": r"Schneider Electric",
    "Eaton": r"Eaton", "ABB": r"ABB", "Hitachi": r"Hitachi", "CoreWeave": r"CoreWeave", "OpenAI": r"OpenAI", "xAI": r"xAI",
    "Lumentum": r"Lumentum", "Coherent": r"Coherent Corp\.?|Coherent", "Corning": r"Corning", "Dell": r"Dell", "Supermicro": r"Super Micro|Supermicro",
    "Hon Hai": r"Hon Hai|Foxconn", "Constellation": r"Constellation Energy", "NextEra": r"NextEra", "Honeywell": r"Honeywell",
    "Boeing": r"Boeing", "Lockheed Martin": r"Lockheed", "RTX": r"RTX|Raytheon|Pratt & Whitney", "GE Aerospace": r"GE Aerospace|General Electric",
    "Tesla": r"Tesla", "Equinix": r"Equinix", "Digital Realty": r"Digital Realty",
}
PHRASES = ["convertible note", "promissory note", "strategic investment", "equity investment", "securities purchase agreement",
           "subscription agreement", "warrant", "prepayment", "capacity reservation", "customer deposit", "advance payment"]
INSTRUMENT = [
    ("convertible_note", r"convertible (?:senior )?(?:promissory )?notes?|convertible note purchase agreement"),
    ("loan", r"promissory notes?|loan agreement|term loan from|credit facility (?:provided|extended) by"),
    ("warrant", r"warrants? to (?:purchase|acquire)|issued (?:to [A-Z][\w.]+ )?(?:a )?warrants?|warrant agreement"),
    ("equity", r"securities purchase agreement|subscription agreement|strategic investment|equity investment|purchased? [\d,.]+ (?:million )?shares"),
    ("prepayment", r"prepayments?|prepaid|advance payments?|customer deposits?|capacity reservation (?:fee|deposit|payment)"),
]
RECIPIENT = re.compile(r"\b(?:we|us|our|the Company|the Company's|the Registrant)\b", re.I)
OUTBOUND = re.compile(r"\b(?:we|the Company) (?:invested|made an? (?:strategic |equity )?investment|purchased (?:a )?(?:convertible )?note|"
                      r"acquired (?:a )?(?:minority )?(?:stake|interest))\b|\bour investment in\b", re.I)
NOISE = re.compile(r"\b(?:trust account|business combination|SPAC|merger sub|underwriters?|placement agent|credit agreement|"
                   r"administrative agent|lenders party)\b", re.I)
MONEY = re.compile(r"\$\s?([\d,]+(?:\.\d+)?)\s*(million|billion|thousand)?", re.I)

def amount(s):
    best = None
    for m in MONEY.finditer(s):
        v = float(m.group(1).replace(",", ""))
        v *= {"million": 1e6, "billion": 1e9, "thousand": 1e3}.get((m.group(2) or "").lower(), 1)
        if v >= 1e5 and (best is None or v > best): best = v
    return best

def classify(sentence, buyer_re):
    """(instrument, amount) if the sentence says the buyer invests in or prepays the filer."""
    if len(sentence) > 900 or NOISE.search(sentence) or OUTBOUND.search(sentence): return None
    bm = [m.start() for m in re.finditer(r"\b(?:" + buyer_re + r")\b", sentence)]
    if not bm or not RECIPIENT.search(sentence): return None
    for kind, pat in INSTRUMENT:
        for im in re.finditer(pat, sentence, re.I):
            if min(abs(im.start() - b) for b in bm) <= 200:   # the buyer is the counterparty, not a bystander
                return kind, amount(sentence)
    return None

def sweep(since, buyers=None, phrases=None, forms="8-K"):
    end = datetime.date.today().isoformat()
    jobs = [(b, ph) for b in (buyers or BUYERS) for ph in (phrases or PHRASES)]
    hits = {}
    def run(job):
        b, ph = job
        q = f'"{b if b != "Google" else "Google"}" "{ph}"'
        try:
            d = ps.efts(q, forms, since, end)
        except Exception as e:
            print(f"search failed {q}: {e}", file=sys.stderr); return []
        return [(b, h) for h in d["hits"]["hits"]]
    with ThreadPoolExecutor(4) as ex:
        for res in ex.map(run, jobs):
            for b, h in res:
                hits.setdefault((b, h["_id"]), h)
    print(f"{len(jobs)} searches, {len(hits)} (buyer, document) hits", file=sys.stderr)
    return hits

def confirm(hits):
    buyers_cik = set()
    out = {}
    def one(item):
        (b, _id), h = item
        s = h["_source"]
        who = ps.parse_display(s["display_names"][0])
        sic = (s.get("sics") or [""])[0]
        if sic == "6770" or (sic.isdigit() and 6000 <= int(sic) <= 6799): return None
        if re.search(r"\b(?:" + BUYERS[b] + r")\b", who["name"], re.I): return None      # the buyer's own filing
        try:
            text = ps.text_of(fetch(ps.doc_url(h)))
        except Exception:
            return None
        found = []
        for sent in re.split(r"(?<=[.!?])\s+(?=[A-Z(])", text):
            r = classify(sent, BUYERS[b])
            if r: found.append(dict(instrument=r[0], amount_usd=r[1], says=sent.strip()[:700]))
            if len(found) >= 3: break
        if not found: return None
        return dict(cik=who["cik"], name=who["name"], tickers=who["tickers"], sic=sic, buyer=b, form=s.get("file_type") or s["form"],
                    date=s["file_date"], url=ps.doc_url(h), evidence=found)
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(one, hits.items()):
            if r:
                k = (r["cik"], r["buyer"])
                cur = out.setdefault(k, dict(r, documents=[]))
                cur["documents"].append(dict(form=r["form"], date=r["date"], url=r["url"], evidence=r["evidence"]))
    res = []
    for v in out.values():
        v["documents"].sort(key=lambda d: d["date"], reverse=True)
        kinds = [e["instrument"] for d in v["documents"] for e in d["evidence"]]
        amts = [e["amount_usd"] for d in v["documents"] for e in d["evidence"] if e["amount_usd"]]
        v.update(instrument=max(set(kinds), key=kinds.count), first_seen=v["documents"][-1]["date"], last_seen=v["documents"][0]["date"],
                 amounts_seen=sorted(set(amts))[:6], status="candidate")
        for k in ("form", "date", "url", "evidence"): v.pop(k, None)
        res.append(v)
    return sorted(res, key=lambda r: (r["buyer"], r["name"]))

def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", default=(datetime.date.today() - datetime.timedelta(days=900)).isoformat())
    ap.add_argument("--buyers", default="")
    ap.add_argument("--forms", default="8-K", help="8-K covers the announcement and its exhibits; add 10-Q for footnotes (slow)")
    ap.add_argument("--out", default=os.path.join(config.ROOT, "research", "customer_investments.json"))
    a = ap.parse_args(argv)
    buyers = [b for b in a.buyers.split(",") if b] or None
    res = confirm(sweep(a.since, buyers, forms=a.forms))
    json.dump(dict(generated=datetime.date.today().isoformat(), since=a.since, method=__doc__.split("\n\n")[2], candidates=res),
              open(a.out, "w"), indent=1, ensure_ascii=False)
    print(f"{len(res)} candidate customer investments -> {a.out}")
    for r in res:
        print(f"  {r['buyer']:14} -> {r['name'][:40]:40} {','.join(r['tickers'])[:12]:12} {r['instrument']:16} {r['amounts_seen'][:3]} {r['last_seen']}")

if __name__ == "__main__":
    main()
