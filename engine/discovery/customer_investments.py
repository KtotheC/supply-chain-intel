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
A rerun merges into --out: reviewed records keep their status, relevance and review
(new documents are listed under new_since_review), nothing found before is dropped,
and the file is left unchanged if no search succeeded.
"""
import argparse, datetime, functools, json, os, re, sys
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
# EDGAR full-text search terms per buyer (default: the key). Filings often name only
# the legal entity or an alias, so every name the buyer pattern accepts is searched.
SEARCH_TERMS = {
    "AMD": ["AMD", "Advanced Micro Devices"], "TSMC": ["TSMC", "Taiwan Semiconductor Manufacturing"],
    "Amazon": ["Amazon", "AWS"], "Google": ["Google", "Alphabet"], "Meta": ["Meta Platforms"],
    "Supermicro": ["Supermicro", "Super Micro"], "Hon Hai": ["Hon Hai", "Foxconn"], "Constellation": ["Constellation Energy"],
    "RTX": ["RTX", "Raytheon", "Pratt & Whitney"], "GE Aerospace": ["GE Aerospace", "General Electric"],
}
PHRASES = ["convertible note", "promissory note", "strategic investment", "equity investment", "securities purchase agreement",
           "subscription agreement", "warrant", "prepayment", "capacity reservation", "customer deposit", "advance payment"]
# Fixed order: when one label is needed for several instruments, the earlier one wins.
INSTRUMENT = [
    ("convertible_note", r"convertible (?:senior )?(?:promissory )?notes?|convertible note purchase agreement"),
    ("loan", r"promissory notes?|loan agreement|term loan from|credit facility (?:provided|extended) by"),
    # 'purchase warrant': a warrant certificate ('THIS COMMON STOCK PURCHASE WARRANT ... certifies that, for value
    # received, CoreWeave, Inc. ... is entitled ... to purchase from Backblaze, Inc.'), in any case
    ("warrant", r"warrants?\s*(?:\([^)]{0,80}\)\s*)?to (?:purchase|acquire)|issued (?:to [A-Z][\w.]+ )?(?:a )?warrants?|warrant agreement"
                r"|purchase warrants?\b|(?-i:\b[A-Z][\w-]* Warrants?\b)"),
    # not the shares under 'a warrant to purchase 1,000,000 shares'
    ("equity", r"securities purchase agreement|subscription agreement|strategic investment|equity investment"
               r"|(?<!warrant to )(?<!warrants to )purchased? [\d,.]+ (?:million )?shares"),
    # not 'postage prepaid' (notice clauses) or 'Prepaid expenses' (balance sheets)
    ("prepayment", r"prepayments?|(?<!postage )prepaid(?! expenses?| assets?| and other)|advance payments?|customer deposits?"
                   r"|capacity reservation (?:fee|deposit|payment)"),
]
KINDS = [k for k, _ in INSTRUMENT]
# 'us' only in lower case: 'US$' and 'US' are not the filer
RECIPIENT = re.compile(r"\b(?:we|(?-i:us)|our|the company|the company['’]s|the registrant)\b", re.I)
OUTBOUND = re.compile(r"\b(?:we|the Company) (?:invested|made an? (?:strategic |equity )?investment|purchased (?:a )?(?:convertible )?note|"
                      r"acquired (?:a )?(?:minority )?(?:stake|interest))\b|\bour investments? in\b", re.I)
NOISE = re.compile(r"\b(?:trust account|business combination|SPAC|merger sub|underwriters?|placement agent|credit agreement|"
                   r"administrative agent|lenders party)\b", re.I)
# the instrument's counterparty is someone else: 'a securities purchase agreement with certain institutional investors'
THIRD_PARTY = re.compile(r"[^;]{0,40}?\bwith\s+(?:certain\s+|several\s+|various\s+)?(?:accredited\s+|institutional\s+|qualified\s+)*"
                         r"(?:investors|purchasers|lenders)\b", re.I)
MONEY = re.compile(r"(?:\bUS|\bU\.S\.)?\$\s?(\d[\d,]*(?:\.\d+)?)(?:\s*(million|billion|thousand)\b|\s?(mm|bn|[mbk])\b)?", re.I)
SCALE = {"million": 1e6, "billion": 1e9, "thousand": 1e3, "mm": 1e6, "bn": 1e9, "m": 1e6, "b": 1e9, "k": 1e3}
# words just before a figure that say it is the instrument's own size
SIZE_CUE = re.compile(r"\b(?:amount|purchase price(?: in cash)?|prepayments?|deposits?|investments?|consideration)\s+of\s+"
                      r"(?:approximately\s+|about\s+)?$", re.I)
# a ceiling, target or valuation, not the instrument: never used
NOT_SIZE = re.compile(r"\b(?:up to|not to exceed|not exceeding|maximum|target(?:ed)?|a total of|valuation|valued at|"
                      r"market capitali[sz]ation)\b(?:\s+[^\s$]+){0,5}?\s+$", re.I)
# a fee, commission or compensation anywhere earlier in the figure's clause: what an adviser
# or agent was paid ('Jefferies received fees in the aggregate amount of approximately $2.0
# million ... in connection with ... the Convertible Notes'), never used. A capacity
# reservation fee is the instrument itself, so it is not a fee here.
FEE = re.compile(r"\b(?:(?<!reservation )fees?|commissions?|compensation|remuneration)\b", re.I)
CLAUSE_BREAK = re.compile(r"[;:()]|,(?!\d{3})")      # not the comma inside '$1,000'

def _clause_before(s, i, lo=0, words=12):
    """The clause that ends at offset i: back to the previous comma, semicolon, colon,
    parenthesis or dollar figure (which ends at lo), at most `words` words."""
    return " ".join(CLAUSE_BREAK.split(s[max(lo, i - 300):i])[-1].split()[-words:])

# a cash balance, used only when nothing better is in the sentence ('$2 billion in cash' as a price is kept)
CASH_BALANCE = re.compile(r"\bcash(?: and cash equivalents| equivalents)?(?: balances?)?(?: of| totaling| totalling| was| were)?\s+"
                          r"(?:approximately\s+|about\s+|over\s+|more than\s+)?$", re.I)
CASH_AFTER = re.compile(r"\s*(?:in|of)\s+(?:cash and cash equivalents|cash and (?:no|marketable|short-term|investments)\b|liquidity)", re.I)

def _gap(a, b):
    return max(0, b[0] - a[1], a[0] - b[1])

def amount(s, near=None):
    """The instrument's size in USD from the sentence, or None if the sentence does not
    give it. Prefers a figure introduced as its amount ('principal amount of', 'purchase
    price of', 'prepayment of'), then the figure closest to the instrument (spans in
    near). Ceilings ('up to', 'not to exceed', 'a total of'), targets, valuations and fees
    (a fee word anywhere earlier in the figure's clause, checked before any size cue) are
    never used; a cash balance only if nothing else is there. Below $100k is ignored."""
    sized, plain, cash, prev_end = [], [], [], 0
    for m in MONEY.finditer(s):
        lo, prev_end = prev_end, m.end()
        v = float(m.group(1).replace(",", ""))
        v *= SCALE.get((m.group(2) or m.group(3) or "").lower(), 1)
        if v < 1e5: continue
        before = s[max(0, m.start() - 100):m.start()]
        if NOT_SIZE.search(before) or FEE.search(_clause_before(s, m.start(), lo)): continue
        d = min((_gap(m.span(), n) for n in near), default=0) if near else 0
        if SIZE_CUE.search(before): sized.append((d, m.start(), v))
        elif CASH_BALANCE.search(before) or CASH_AFTER.match(s, m.end()): cash.append((d, m.start(), v))
        else: plain.append((d, m.start(), v))
    for group in (sized, plain, cash):
        if group: return min(group)[2]
    return None

def _alternatives(p):
    """Top-level alternatives of a name pattern: 'A|B(?:x|y)' -> ['A', 'B(?:x|y)']."""
    out, cur, depth, i = [], "", 0, 0
    while i < len(p):
        c = p[i]
        if c == "\\":
            cur += p[i:i + 2]; i += 2; continue
        if c == "[":
            j = p.index("]", i + 1); cur += p[i:j + 1]; i = j + 1; continue
        if c == "(": depth += 1
        elif c == ")": depth -= 1
        if c == "|" and depth == 0: out.append(cur); cur = ""
        else: cur += c
        i += 1
    return out + [cur]

def _case_rule(alt):
    """How case is matched for one alternative of a name pattern. 'exact': it starts in
    lower case ('xAI'; 'XAI' is explainable AI). 'upper': it has a capital inside a word
    ('CoreWeave', 'OpenAI'), so it is written so or in capitals ('COREWEAVE, INC.').
    'any': otherwise ('Nvidia', 'MICRON TECHNOLOGY', 'SK HYNIX'), provided the first
    letter is a capital."""
    lit = re.sub(r"\[[^\]]*\]|\(\?[-a-z]*:|\\.", "", alt)
    letters = re.sub(r"[^A-Za-z ]", "", lit).strip()
    if letters[:1].islower(): return "exact"
    return "upper" if re.search(r"[a-z][A-Z]", letters) else "any"

@functools.lru_cache(maxsize=None)
def _name_rules(buyer_re):
    return tuple((re.compile(r"(?:" + a + r")\Z", re.I), re.compile(r"(?:" + a + r")\Z"), _case_rule(a))
                 for a in _alternatives(buyer_re))

def _mention_spans(sentence, name_re):
    """(start, end) of each place the sentence names name_re, under _case_rule: a word in
    lower case is not a name ('micron' the unit, 'coherent' the adjective, 'tesla')."""
    out = []
    for m in re.finditer(r"\b(?:" + name_re + r")\b", sentence, re.I):
        t = m.group(0)
        for loose, exact, rule in _name_rules(name_re):
            if loose.match(t) and (exact.match(t) or (rule == "any" and t[0].isupper()) or (rule == "upper" and t.isupper())):
                out.append(m.span()); break
    return out

def _mentions(sentence, buyer_re):
    """Start offsets where the buyer is named (see _mention_spans)."""
    return [s for s, _ in _mention_spans(sentence, buyer_re)]

DEBT_SERVICE = re.compile(r"\b(?:interest|principal)\b", re.I)

@functools.lru_cache(maxsize=None)
def _outbound_res(buyer_re):
    b = r"(?:" + buyer_re + r")"
    filer = r"\b(?:we|the company|the registrant)\s+(?:(?:have|has|had|will|also|agreed to)\s+)*"
    pay = re.compile(filer + r"(?:paid|pay|prepaid|prepay|advanced|deposited|made\s+(?:[^\s]+\s+){0,3}?"
                     r"(?:prepayments?|deposits?|payments?|advances?))\b[^;]{0,120}?\bto\s+" + b + r"\b(?=([^;,.]{0,30}))", re.I)
    # the filer is the purchaser ('we purchased', a bulleted '• Purchased ... from Microsoft', any
    # repurchase); 'Securities Purchase Agreement' or 'a warrant to purchase' alone is not
    buy = re.compile(r"(?:" + filer + r"(?:re)?purchas(?:e|ed|es|ing)|(?:^|[•●▪]\s*)(?:re)?purchased|\brepurchas(?:e|ed|es|ing))"
                     r"\b[^;]{0,120}?\bfrom\s+" + b + r"\b", re.I)
    held = re.compile(r"\b(?:our|its)\s+" + b + r"[\w-]*(?:\s+[\w-]+){0,2}?\s+investments?\b", re.I)
    return pay, buy, held

def _outbound(sentence, buyer_re):
    """Money or shares flowing from the filer to the buyer: the filer paid or prepaid the
    buyer, the filer bought (back) from the buyer, or it holds an investment in the buyer.
    Paying interest or principal to the buyer is not outbound: it is service on the
    buyer's note, which is still an investment in the filer."""
    pay, buy, held = _outbound_res(buyer_re)
    if buy.search(sentence) or held.search(sentence): return True
    return any(not DEBT_SERVICE.search(m.group(0) + m.group(1)) for m in pay.finditer(sentence))

GENERIC_FIRST = {"the", "first", "new", "american", "united", "general", "global", "international", "national", "advanced", "applied"}
# a one-word filer name that is also an ordinary word or part of many names is not used
GENERIC_NAME = GENERIC_FIRST | {"energy", "power", "digital", "data", "solutions", "systems", "technologies", "technology", "industries",
                                "capital", "resources", "networks", "materials", "semiconductor", "electric", "partners", "group"}
SUFFIX = re.compile(r"(?:[\s,./]+|/\s*[a-z]{2}|\b(?:inc|incorporated|corp|corporation|co|company|ltd|limited|llc|l\.l\.c|plc|lp|l\.p"
                    r"|holdings?|group|n\.?v|s\.?a|ag|se))$", re.I)

def _filer_name(filer):
    """The filer's distinctive name: its EDGAR name without corporate suffixes or a state
    tag ('Energy Vault Holdings, Inc.' -> 'Energy Vault', 'QUALCOMM INC/DE' -> 'QUALCOMM')."""
    n, prev = (filer or "").strip(), None
    while n != prev:
        prev, n = n, SUFFIX.sub("", n)
    return re.sub(r"^the\s+", "", n, flags=re.I)

def _names_filer(sentence, filer, avoid=()):
    """The sentence names the filer itself, as press releases do ('a prepayment ... from
    Coherent to AXT'): its whole distinctive name (_filer_name), not one word of it, and
    not inside a buyer's name (avoid: spans of buyer mentions), so 'Constellation Energy'
    does not name 'Energy Vault' and 'Digital Realty' does not name 'Digital Ally'."""
    words = _filer_name(filer).split()
    if not words or len(" ".join(words)) < 3 or (len(words) == 1 and words[0].lower() in GENERIC_NAME): return False
    pat = r"\s+".join(re.escape(w) for w in words)
    return any(not any(s < e2 and s2 < e for s2, e2 in avoid) for s, e in _mention_spans(sentence, pat))

def instruments(sentence, buyer_re, filer=None):
    """([instrument kinds in INSTRUMENT order], amount) if the sentence says the buyer
    invests in or prepays the filer, else None. filer: the filer's EDGAR name, which
    counts as naming the recipient like 'we' or 'the Company'."""
    if len(sentence) > 900 or NOISE.search(sentence) or OUTBOUND.search(sentence): return None
    spans_b = _mention_spans(sentence, buyer_re)
    if not spans_b: return None
    if not (RECIPIENT.search(sentence) or _names_filer(sentence, filer, spans_b)) or _outbound(sentence, buyer_re): return None
    bm = [s for s, _ in spans_b]
    kinds, spans = [], []
    for kind, pat in INSTRUMENT:
        for im in re.finditer(pat, sentence, re.I):
            if THIRD_PARTY.match(sentence, im.end()) and not any(im.end() <= b <= im.end() + 120 for b in bm): continue
            if any(im.start() < e and b < im.end() for b, e in spans): continue    # 'Convertible Promissory Note' is not also a loan
            if min(abs(im.start() - b) for b in bm) <= 200:   # the buyer is the counterparty, not a bystander
                if kind not in kinds: kinds.append(kind)
                spans.append(im.span())
    return (kinds, amount(sentence, spans)) if kinds else None

def classify(sentence, buyer_re, filer=None):
    """(instrument, amount) if the sentence says the buyer invests in or prepays the filer.
    With several instruments in one sentence the first in INSTRUMENT order is returned;
    instruments() gives them all."""
    r = instruments(sentence, buyer_re, filer)
    return (r[0][0], r[1]) if r else None

MAX_PAGES = 10      # EFTS serves 100 hits a page, ranked by relevance

def sweep(since, buyers=None, phrases=None, forms="8-K", stats=None):
    """{(buyer, document id): hit} over every (buyer search term, phrase) pair, reading
    all result pages up to MAX_PAGES. stats, if given, is filled with the number of
    searches, how many succeeded, and the queries that failed or were cut off, so an
    incomplete sweep is never silent."""
    end = datetime.date.today().isoformat()
    jobs = [(b, t, ph) for b in (buyers or BUYERS) for t in SEARCH_TERMS.get(b, [b]) for ph in (phrases or PHRASES)]
    def run(job):
        b, t, ph = job
        q, got = f'"{t}" "{ph}"', []
        for page in range(MAX_PAGES):
            try:
                d = ps.efts(q, forms, since, end, page)
            except Exception as e:
                print(f"search failed {q} (page {page}): {e}", file=sys.stderr); return b, q, got, "failed"
            hs = d["hits"]["hits"]
            got += hs
            total = ((d["hits"].get("total") or {}).get("value")) or 0
            if len(hs) < 100 or (total and (page + 1) * 100 >= total): return b, q, got, "ok"
        return b, q, got, "truncated"
    hits, st = {}, dict(searches=len(jobs), ok=0, failed=[], truncated=[])
    with ThreadPoolExecutor(4) as ex:
        for b, q, got, status in ex.map(run, jobs):
            for h in got:
                hits.setdefault((b, h["_id"]), h)
            if status == "failed": st["failed"].append(q)
            else: st["ok"] += 1
            if status == "truncated": st["truncated"].append(q)
    print(f"{len(jobs)} searches ({st['ok']} ok, {len(st['failed'])} failed), {len(hits)} (buyer, document) hits", file=sys.stderr)
    if st["truncated"]:
        print(f"warning: {len(st['truncated'])} searches have more than {MAX_PAGES * 100} hits; only the first "
              f"{MAX_PAGES * 100} by relevance were read: {st['truncated'][:5]}", file=sys.stderr)
    if stats is not None: stats.update(st)
    return hits

def summarize(v):
    """Per-record fields derived from its documents. instruments lists every kind seen;
    instrument is the most frequent, ties broken by INSTRUMENT order (deterministic)."""
    v["documents"].sort(key=lambda d: d["date"], reverse=True)
    kinds = [k for d in v["documents"] for e in d["evidence"] for k in (e.get("instruments") or [e["instrument"]])]
    amts = [e["amount_usd"] for d in v["documents"] for e in d["evidence"] if e.get("amount_usd")]
    seen = sorted(set(kinds), key=lambda k: (KINDS.index(k) if k in KINDS else len(KINDS), k))
    v.update(instrument=max(seen, key=kinds.count), instruments=seen, first_seen=v["documents"][-1]["date"],
             last_seen=v["documents"][0]["date"], amounts_seen=sorted(set(amts))[:6])
    return v

def confirm(hits):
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
            r = instruments(sent, BUYERS[b], who["name"])
            if r: found.append(dict(instrument=r[0][0], instruments=r[0], amount_usd=r[1], says=sent.strip()[:700]))
            if len(found) >= 3: break
        if not found: return None
        return dict(cik=who["cik"], name=who["name"], tickers=who["tickers"], sic=sic, buyer=b, form=s.get("file_type") or s["form"],
                    date=s["file_date"], url=ps.doc_url(h), evidence=found)
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(one, hits.items()):
            if r:
                k = (r["cik"], r["buyer"])
                cur = out.setdefault(k, dict(r, documents=[]))
                if all(d["url"] != r["url"] for d in cur["documents"]):
                    cur["documents"].append(dict(form=r["form"], date=r["date"], url=r["url"], evidence=r["evidence"]))
    res = []
    for v in out.values():
        for k in ("form", "date", "url", "evidence"): v.pop(k, None)
        res.append(dict(summarize(v), status="candidate"))
    return sorted(res, key=lambda r: (r["buyer"], r["name"]))

def merge(old, new):
    """Fold a fresh sweep into the existing records, one per (cik, buyer). Nothing found
    before is dropped. A record's hand review (status, relevance, review, and any field
    it was given) is kept: a reviewed record only gains the new documents, which are
    listed under new_since_review for the reviewer. Unreviewed candidates are rebuilt."""
    recs = {(r.get("cik"), r.get("buyer")): r for r in old}
    for n in new:
        k = (n["cik"], n["buyer"])
        o = recs.get(k)
        if o is None:
            recs[k] = n; continue
        have = {d.get("url") for d in o.get("documents", [])}
        added = [d for d in n["documents"] if d["url"] not in have]
        if not added: continue
        o["documents"] = o.get("documents", []) + added
        if o.get("status", "candidate") == "candidate":
            summarize(o)
        else:
            o["documents"].sort(key=lambda d: d["date"], reverse=True)
            o.update(first_seen=o["documents"][-1]["date"], last_seen=o["documents"][0]["date"],
                     new_since_review=sorted(set(o.get("new_since_review", [])) | {d["url"] for d in added}))
    return sorted(recs.values(), key=lambda r: (r.get("buyer") or "", r.get("name") or ""))

def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", default=(datetime.date.today() - datetime.timedelta(days=900)).isoformat())
    ap.add_argument("--buyers", default="")
    ap.add_argument("--forms", default="8-K", help="8-K covers the announcement and its exhibits; add 10-Q for footnotes (slow)")
    ap.add_argument("--out", default=os.path.join(config.ROOT, "research", "customer_investments.json"))
    a = ap.parse_args(argv)
    buyers = [b for b in a.buyers.split(",") if b] or None
    stats = {}
    res = confirm(sweep(a.since, buyers, forms=a.forms, stats=stats))
    if not stats.get("ok"):
        raise SystemExit(f"no EDGAR search succeeded ({len(stats.get('failed', []))} failed); {a.out} left unchanged")
    old = {}
    if os.path.exists(a.out):
        with open(a.out) as f: old = json.load(f)
    merged = merge(old.get("candidates", []), res)
    doc = dict(old)       # keeps the hand-written top-level fields, e.g. 'reviewed'
    doc.update(generated=datetime.date.today().isoformat(), since=min(x for x in (old.get("since"), a.since) if x),
               method=__doc__.split("\n\n")[2], candidates=merged,
               last_sweep=dict(since=a.since, forms=a.forms, buyers=buyers or "all", searches=stats["searches"],
                               failed=stats["failed"], truncated=stats["truncated"]))
    tmp = f"{a.out}.{os.getpid()}.tmp"
    with open(tmp, "w") as f: json.dump(doc, f, indent=1, ensure_ascii=False)
    os.replace(tmp, a.out)
    new_keys = {(r["cik"], r["buyer"]) for r in res} - {(r.get("cik"), r.get("buyer")) for r in old.get("candidates", [])}
    print(f"{len(res)} candidate customer investments found, {len(new_keys)} new; {len(merged)} records -> {a.out}")
    for r in merged:
        if (r.get("cik"), r.get("buyer")) in new_keys or r.get("new_since_review"):
            print(f"  {r['buyer']:14} -> {r['name'][:40]:40} {','.join(r.get('tickers') or [])[:12]:12} {r.get('instrument', ''):16} "
                  f"{(r.get('amounts_seen') or [])[:3]} {r.get('last_seen')} {r.get('status')}")

if __name__ == "__main__":
    main()
