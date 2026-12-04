"""Structural changes that make a company's valuation history not comparable with today.

A multiple today (EV / revenue) compared with the same multiple five years ago means nothing when the company
since sold half its revenue, bought a business, went through bankruptcy or changed its share basis. This module
lists those events from SEC filings, says what each one breaks, and says where the comparable window starts.

Sources (everything through engine.ingestion.sec.http.fetch, cached):
  submissions JSON (filings.recent: form, filingDate, reportDate, items, primaryDocument)
    8-K item 2.01  completed acquisition or disposition: the primary document is read to tell an acquisition from a
                   divestiture (cues in the filer's own words: "the Company sold", "the Company acquired"); when the
                   text does not say, kind is acquisition_or_divestiture and the break is unknown
    8-K item 1.03  bankruptcy;  5.01 change in control;  3.03 / 5.03 rights and charter changes: only a reverse or
                   forward stock split named in the document is an event (a bylaw amendment is not)
    forms 15* and 25*  delisting or deregistration
  XBRL company facts
    discontinued operations (IncomeLossFromDiscontinuedOperations..., DisposalGroupIncludingDiscontinuedOperation...),
      one event per episode (filings more than 400 days apart start a new one); materiality is the share of revenue
      the filer removed when it re-presented earlier periods (the same quarter's revenue in the first and in the
      latest filing), else disposal-group revenue over revenue
    business combinations (BusinessCombinationConsiderationTransferred1, PaymentsToAcquireBusinesses...): the
      consideration paid in the period over total assets at the previous quarter end
    reorganization and fresh-start items: bankruptcy / emergence
    split ratios (StockholdersEquityNoteStockSplitConversionRatio...)
  cover-page share counts: a count that is 25% or more above or below the count a year earlier is major_dilution
    (or a buyback). A count that jumps by a clean ratio (2x, 1/10, ...) with no provider split factor is a split flag
    when the provider does not report factors (provider factors are the evidence otherwise)
  provider split factors: split and reverse_split, confirmed

Each event: date (the event; period end when only the period is known), filed (when the market could know it: the
as-of date a backtest must use), kind, materiality (a fraction, with materiality_basis; None with
materiality_reason when it cannot be computed), breaks, evidence_url, source, confirmed, detail.
  breaks   all        history before the event is not comparable (a material business bought or sold, bankruptcy,
                      fresh start, delisting; material = 10% or more of revenue or assets)
           per_share  the share basis changed (split, major dilution or buyback): enterprise value multiples are
                      still comparable when the shares were put on one basis with the provider's factors
                      (confirmed); an unconfirmed split makes the history not comparable
           none       known to be small
           unknown    the size cannot be computed (a change in control; a transaction with no size in the filings):
                      a possible break, reported, never silently decided
comparable_since(events) is the date of the latest break that is definite; history.py computes percentiles over the
window from there, reports the full-window figure as not comparable, and lists the possible breaks.
Only filings.recent is read (the latest 1,000 or so filings); older submission pages are not.
"""
import datetime, html, json, re
from engine.valuation.fundamentals import _instants, cover_counts

D = datetime.date.fromisoformat
MATERIAL = 0.10   # 10% of revenue or assets
KINDS = ("acquisition", "divestiture", "acquisition_or_divestiture", "discontinued_operation", "bankruptcy", "emergence",
         "change_in_control", "recapitalization", "split", "reverse_split", "major_dilution", "delisting")
CLEAN = sorted({1.0 * n for n in (2, 3, 4, 5, 6, 8, 10, 15, 20, 25, 30, 40, 50, 100)} | {1.5, 2.5})
DISC_TAGS = ["IncomeLossFromDiscontinuedOperationsNetOfTax", "IncomeLossFromDiscontinuedOperationsNetOfTaxAttributableToReportingEntity",
             "DiscontinuedOperationIncomeLossFromDiscontinuedOperationBeforeIncomeTax", "DisposalGroupIncludingDiscontinuedOperationRevenue",
             "DisposalGroupIncludingDiscontinuedOperationOperatingExpense", "AssetsOfDisposalGroupIncludingDiscontinuedOperationCurrent",
             "DisposalGroupIncludingDiscontinuedOperationAssetsNoncurrent", "LiabilitiesOfDisposalGroupIncludingDiscontinuedOperationCurrent"]
BC_TAGS = ["BusinessCombinationConsiderationTransferred1", "BusinessCombinationConsiderationTransferred",
           "BusinessCombinationConsiderationTransferredEquityInterestsIssuedAndIssuable", "PaymentsToAcquireBusinessesNetOfCashAcquired",
           "PaymentsToAcquireBusinessesGross", "BusinessAcquisitionCostOfAcquiredEntityPurchasePrice"]
REORG_TAGS = ["ReorganizationItems", "LiabilitiesSubjectToCompromise", "ReorganizationItemsNet"]
HEADING = re.compile(r"Completion of Acquisition or Disposition of Assets", re.I)

def _event(date, kind, breaks, source, filed=None, url=None, materiality=None, basis=None, reason=None, confirmed=None, **kw):
    ev = dict(date=date, filed=filed or date, kind=kind, materiality=materiality, materiality_basis=basis, breaks=breaks,
              evidence_url=url, source=source, confirmed=confirmed)
    if materiality is None: ev["materiality_reason"] = reason or "size not computable from the filings read"
    ev.update(kw)
    return ev

def decide(materiality):
    """What an acquisition, divestiture or discontinued operation breaks, from its size."""
    return "unknown" if materiality is None else "all" if materiality >= MATERIAL else "none"

# URLs ---------------------------------------------------------------------------------------------------------
def doc_url(cik, accn, doc):
    return f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{accn.replace('-', '')}/{doc}"
def index_url(cik, accn):
    return f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{accn.replace('-', '')}/{accn}-index.htm"

# submissions --------------------------------------------------------------------------------------------------
def filings(sub):
    """filings.recent as a list of {form, date, report, items, doc, accn}."""
    r = ((sub or {}).get("filings") or {}).get("recent") or {}
    n = len(r.get("form") or [])
    g = lambda k, i: (r.get(k) or [None] * n)[i] if len(r.get(k) or []) > i else None
    return [dict(form=g("form", i), date=g("filingDate", i), report=g("reportDate", i) or None,
                 items=[x.strip() for x in (g("items", i) or "").split(",") if x.strip()], doc=g("primaryDocument", i), accn=g("accessionNumber", i))
            for i in range(n)]

def doc_text(fetch_doc, url, limit=80000):
    """Plain text of a filed document ("" when it cannot be read)."""
    try: b = fetch_doc(url)
    except Exception: return ""
    if not b: return ""
    t = b.decode("utf-8", "ignore") if isinstance(b, bytes) else b
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    return re.sub(r"\s+", " ", t)[:limit]

NOT_A_HEADING = ("this", "under", "in", "to", "of", "see", "with", "and", "the", "by", "pursuant", "into", "from", "for")

def item_text(text, item, n=2500):
    """The text of an 8-K item up to the next item heading ("Item 2.03 Creation of ..."); a reference such as
    "Item 1.01(a)" or "into this Item 2.01." is not a heading."""
    m = re.search(r"Item\s*" + re.escape(item).replace(r"\.", r"\.") + r"\b\.?", text, re.I)
    if not m: return ""
    s = text[m.end():m.end() + n]
    for h in re.finditer(r"([\w.;:)]+)\s+Item\s*\d\.\d\d\b\.?\s+[A-Z]", s[40:]):
        if h.group(1).lower() not in NOT_A_HEADING: return s[:40 + h.start()]
    return s

SELL = [r"\b(sold|sale of|sell|divest\w*|dispos(?:ed|al) of)\b"]
BUY = [r"\b(acquired|acquisition|acquire|merger|merged)\b", r"\bpurchased\b"]
STRONG_SELL = r"\b(the company|we|registrant)\b[^.]{0,80}\b(sold|divested|disposed|to sell|would sell)\b"
STRONG_BUY = r"\b(the company|we|registrant)\b[^.]{0,80}\b(acquired|completed the acquisition|completed its acquisition)\b"

OWN_BUSINESS = r"\bsubsidiary of (the company|the registrant)\b|\b(the company|the registrant|we)(?:'s|\u2019s| own)\s+(?:wholly[- ]owned\s+)?(subsidiary|business|segment|division)\b"

def direction(text):
    """'divestiture', 'acquisition' or None (cues in the text; the standard item heading is ignored)."""
    t = HEADING.sub(" ", text)
    s = sum(len(re.findall(p, t, re.I)) for p in SELL) + 3 * len(re.findall(STRONG_SELL, t, re.I))
    b = sum(len(re.findall(p, t, re.I)) for p in BUY) + 3 * len(re.findall(STRONG_BUY, t, re.I))
    if not re.search(STRONG_BUY, t, re.I) and re.search(OWN_BUSINESS, t, re.I): s += 3   # a buyer's verb on the Company's own subsidiary or business: the Company sold it
    if s > b and s - b >= 1 and b == 0 or s >= b + 2: return "divestiture"
    if b > s and s == 0 or b >= s + 2: return "acquisition"
    return None

AMT = re.compile(r"(?:consideration|purchase price|aggregate (?:price|amount))[^$]{0,120}\$\s?([\d,]+(?:\.\d+)?)\s*(million|billion)?", re.I)
def amount(text):
    m = AMT.search(text)
    if not m: return None
    v = float(m.group(1).replace(",", ""))
    return v * {"million": 1e6, "billion": 1e9}.get((m.group(2) or "").lower(), 1)

def total_assets(f, before):
    """Latest total assets with a balance sheet date on or before `before`."""
    rows = [r for r in _instants(f, "Assets", "USD") if r["end"] <= before and r["val"] and r["val"] > 0]
    return rows[-1]["val"] if rows else None

def split_ratio(text):
    m = re.search(r"\b(\d+|one|two|three|four|five|ten)[- ]for[- ](\d+|one|two|three|four|five|ten)\b", text, re.I)
    if not m: return None
    w = dict(one=1, two=2, three=3, four=4, five=5, ten=10)
    a, b = (int(x) if x.isdigit() else w[x.lower()] for x in m.groups())
    return (a, b) if a and b else None

def filing_events(f, fl, cik, fetch_doc, since):
    """Events from the submissions list: 8-K items, delisting forms."""
    out = []
    for x in fl:
        if not x["date"] or x["date"] < since or not x["accn"]: continue
        form, items, date = x["form"] or "", x["items"], x["report"] or x["date"]
        url = doc_url(cik, x["accn"], x["doc"]) if x["doc"] else index_url(cik, x["accn"])
        if form.startswith(("15", "25")):
            later = [y for y in fl if y["form"] in ("10-K", "10-Q") and y["date"] and y["date"] > (D(x["date"]) + datetime.timedelta(days=90)).isoformat()]
            if later:   # it kept filing annual and quarterly reports: a class of securities, not the company
                out.append(_event(date, "delisting", "none", f"form {form}", x["date"], url, reason="not a size: the company kept filing 10-K and 10-Q reports afterwards",
                                  detail="a class of securities was delisted or deregistered; periodic reports continued"))
            else:
                out.append(_event(date, "delisting", "all", f"form {form}", x["date"], url, reason="the company stops being listed or registered"))
            continue
        if not form.startswith("8-K"): continue
        text = None
        def read():
            nonlocal text
            if text is None: text = doc_text(fetch_doc, url)
            return text
        if "2.01" in items:
            sec = item_text(read(), "2.01") or read()
            d = direction(sec) or direction(read())
            amt = amount(sec) or amount(read())
            assets = total_assets(f, x["date"]) if amt else None
            mat = amt / assets if amt and assets and d != "divestiture" else None   # a sale price is not the size of the business sold
            kind = d or "acquisition_or_divestiture"
            out.append(_event(date, kind, decide(mat) if d else "unknown", "8-K item 2.01", x["date"], url, mat, "consideration / total assets" if mat is not None else None,
                              None if mat is not None else "the price paid is not the size of the business sold: revenue or assets sold are not in the 8-K (the discontinued-operations recast sizes it)" if d == "divestiture" else "no consideration stated in the filing" if not amt else "total assets not on file",
                              detail=("consideration $%.1fM" % (amt / 1e6) if amt else None) if d else "the filing does not say whether the company bought or sold"))
        if "1.03" in items:
            out.append(_event(date, "bankruptcy", "all", "8-K item 1.03", x["date"], url, reason="the whole company enters bankruptcy"))
        if "5.01" in items:
            out.append(_event(date, "change_in_control", "unknown", "8-K item 5.01", x["date"], url, reason="effect on the business depends on the new owner; not computable"))
        if "3.03" in items or "5.03" in items:
            t = item_text(read(), "3.03") + " " + item_text(read(), "5.03") if (item_text(read(), "3.03") or item_text(read(), "5.03")) else read()
            m = re.search(r"\b(reverse|forward)\s+(?:stock\s+)?split\b|\b(?:stock|share)\s+split\b", t, re.I)
            # a split is an event when the document gives a ratio or says it is effected; "adjustment in the event of a stock split" is boilerplate
            if m and (split_ratio(t) or re.search(r"\b(effect(?:ed|ive)?|implement\w*|will (?:be|become))\b[^.]{0,100}\bsplit\b|\bsplit\b[^.]{0,80}\b(effective|effected|became effective)\b", t, re.I)):
                rev = (m.group(1) or "").lower() == "reverse"
                r = split_ratio(t)
                out.append(_event(date, "reverse_split" if rev else "split", "per_share", "8-K item " + ("3.03" if "3.03" in items else "5.03"), x["date"], url,
                                  reason="a share-basis change, not a business change", confirmed=False,
                                  ratio=f"{r[0]}-for-{r[1]}" if r else None))
    return out

# XBRL ---------------------------------------------------------------------------------------------------------
def _tag_rows(f, tags, ns="us-gaap"):
    out = []
    for t in tags:
        for u, rs in f.get(ns, {}).get(t, {}).get("units", {}).items():
            out += [dict(r, tag=t, unit=u) for r in rs if r.get("filed")]
    return out

def _days(r): return (D(r["end"]) - D(r["start"])).days

def revenue_recasts(f):
    """[(filed, period start, period end, first-reported revenue, latest revenue)] for periods whose revenue was
    later reported lower by more than 3% (a business re-presented as discontinued), latest filing's figure."""
    from engine.valuation.fundamentals import REV_TAGS
    best = None
    for t in REV_TAGS:
        rows = [r for u, rs in f.get("us-gaap", {}).get(t, {}).get("units", {}).items() if u == "USD" for r in rs if r.get("start") and r.get("filed")]
        if rows and (best is None or max(r["end"] for r in rows) > max(r["end"] for r in best)): best = rows
    by = {}
    for r in best or []: by.setdefault((r["start"], r["end"]), []).append(r)
    out = []
    for (s, e), rs in by.items():
        rs.sort(key=lambda r: r["filed"])
        o, l = rs[0], rs[-1]
        if o["val"] and o["val"] > 0 and l["val"] < o["val"] * 0.97 and l["filed"] > o["filed"]:
            out.append((l["filed"], s, e, o["val"], l["val"]))
    return out

def recast_share(recasts, lo, hi):
    """Share of revenue removed by recasts filed in [lo, hi]: quarters if there are any (else years, else other periods)."""
    rs = [r for r in recasts if lo <= r[0] <= hi]
    for a, b in ((80, 100), (330, 400), (0, 1000)):
        sel = [r for r in rs if a <= (D(r[2]) - D(r[1])).days <= b]
        if sel:
            o = sum(r[3] for r in sel)
            return 1 - sum(r[4] for r in sel) / o, f"revenue of {len(sel)} earlier period(s) re-presented lower"
    return None, None

def discontinued_events(f, cik, since):
    rows = [r for r in _tag_rows(f, DISC_TAGS) if r.get("val") not in (None, 0)]
    if not rows: return []
    filed = sorted({r["filed"] for r in rows})
    eps, cur = [], [filed[0]]
    for d in filed[1:]:
        if (D(d) - D(cur[-1])).days > 400: eps.append(cur); cur = [d]
        else: cur.append(d)
    eps.append(cur)
    recasts, out = revenue_recasts(f), []
    for ep in eps:
        if ep[0] < since: continue
        first = min((r for r in rows if r["filed"] == ep[0]), key=lambda r: r["tag"])
        share, why = recast_share(recasts, ep[0], ep[-1])
        basis = "revenue"
        if share is None:
            dr = [r for r in rows if r["tag"] == "DisposalGroupIncludingDiscontinuedOperationRevenue" and ep[0] <= r["filed"] <= ep[-1] and r.get("start")]
            if dr:
                from engine.valuation.fundamentals import _rows, REV_TAGS
                tot = {(x["start"], x["end"]): x["val"] for x in _rows(f, REV_TAGS)}
                p = max(dr, key=lambda r: r["end"])
                share = p["val"] / tot[(p["start"], p["end"])] if tot.get((p["start"], p["end"])) else None
                why = "disposal-group revenue over revenue for the same period"
        out.append(_event(ep[0], "discontinued_operation", decide(share), f"xbrl:{first['tag']}", ep[0], index_url(cik, first["accn"]) if first.get("accn") else None,
                          share, basis if share is not None else None, None if share is not None else "no re-presented revenue or disposal-group revenue found",
                          detail=why, last_filed=ep[-1]))
    return out

def combination_events(f, cik, since):
    """Business combinations: the consideration paid in each period (cumulative year-to-date figures differenced),
    over total assets at the previous quarter end."""
    out, seen = [], set()
    for tag in BC_TAGS:
        rows = [r for r in _tag_rows(f, [tag]) if r.get("start") and r["val"]]
        fy = {r["start"] for r in rows if 330 <= _days(r) <= 400}
        for s in sorted(fy):
            rs = sorted({r["end"]: r for r in sorted([r for r in rows if r["start"] == s], key=lambda r: r["filed"])}.values(), key=lambda r: r["end"])
            prev = 0
            for r in rs:
                dv = r["val"] - prev; prev = r["val"]
                if dv <= 0 or r["filed"] < since or (tag, r["end"]) in seen: continue
                seen.add((tag, r["end"]))
                a = total_assets(f, (D(r["end"]) - datetime.timedelta(days=60)).isoformat())
                m = dv / a if a else None
                out.append(_event(r["end"], "acquisition", decide(m), f"xbrl:{tag}", r["filed"], index_url(cik, r["accn"]) if r.get("accn") else None, m,
                                  "consideration / total assets" if m is not None else None, None if m is not None else "total assets not on file",
                                  detail=f"consideration ${dv/1e6:.1f}M in the period ending {r['end']}", period_start=r["start"], date_precision="period end"))
    # one event per period end: the largest figure among the tags
    best = {}
    for e in out:
        if e["date"] not in best or (e["materiality"] or 0) > (best[e["date"]]["materiality"] or 0): best[e["date"]] = e
    return list(best.values())

def reorganization_events(f, cik, since):
    out = []
    fresh = [r for t, tv in f.get("us-gaap", {}).items() if t.startswith("FreshStart") for u, rs in tv.get("units", {}).items() for r in rs if r.get("filed")]
    if fresh:
        r = min(fresh, key=lambda r: r["end"])
        if r["filed"] >= since: out.append(_event(r["end"], "emergence", "all", "xbrl:FreshStart*", r["filed"], index_url(cik, r["accn"]) if r.get("accn") else None,
                                                  reason="fresh-start accounting: a new reporting entity", date_precision="period end"))
    reo = [r for r in _tag_rows(f, REORG_TAGS) if r["val"]]
    if reo:
        r = min(reo, key=lambda r: r["end"])
        if r["filed"] >= since: out.append(_event(r["end"], "bankruptcy", "all", f"xbrl:{r['tag']}", r["filed"], index_url(cik, r["accn"]) if r.get("accn") else None,
                                                  reason="reorganization items: the whole company", date_precision="period end"))
    return out

def xbrl_split_events(f, cik, since):
    out = []
    for t, tv in f.get("us-gaap", {}).items():
        if not t.startswith("StockholdersEquityNoteStockSplitConversionRatio"): continue
        for u, rs in tv.get("units", {}).items():
            for r in rs:
                if not r.get("filed") or r["filed"] < since or not r["val"] or r["val"] == 1: continue
                out.append(_event(r["end"], "reverse_split" if r["val"] < 1 else "split", "per_share", f"xbrl:{t}", r["filed"],
                                  index_url(cik, r["accn"]) if r.get("accn") else None, reason="a share-basis change, not a business change",
                                  confirmed=False, ratio=r["val"], date_precision="period end"))
    return out

# share counts and splits --------------------------------------------------------------------------------------
def _clean(r):
    """The clean ratio r is (2 for 2-for-1, 0.1 for 1-for-10), within 2%, else None."""
    for c in CLEAN:
        if abs(r / c - 1) <= 0.02: return c
        if abs(r * c - 1) <= 0.02: return 1 / c
    return None

def provider_factors(prices):
    return [(p["date"], p["split"]) for p in prices if p.get("split") and p["split"] != 1]

def share_events(f, cik, prices, splits_given, since, today=None):
    """Split flags, provider split events and major dilution or buyback from the cover-page counts."""
    cc, pf, out = cover_counts(f), provider_factors(prices), []
    for d, k in pf:
        if d >= since: out.append(_event(d, "split" if k > 1 else "reverse_split", "per_share", "provider split factor", d, None, confirmed=True,
                                         reason="a share-basis change, not a business change", ratio=k, licensed=["ratio"]))
    flagged = set()
    for a, b in zip(cc, cc[1:]):
        r = b["val"] / a["val"]
        window = [k for d, k in pf if a["end"] < d <= b["end"]]
        c = _clean(r)
        if c and c != 1 and not window and not splits_given and b["filed"] >= since:
            flagged.add((a["end"], b["end"]))
            out.append(_event(b["end"], "split" if c > 1 else "reverse_split", "per_share", "share count jump by a clean ratio", b["filed"],
                              index_url(cik, b["accn"]) if b.get("accn") else None, confirmed=False, reason="a share-basis change, not a business change",
                              ratio=round(c, 6), window=[a["end"], b["end"]],
                              detail=f"cover-page count {a['val']:,.0f} ({a['end']}) to {b['val']:,.0f} ({b['end']}); the provider reports no split factor"))
    last = None
    for b in cc:
        if b["filed"] < since: continue
        olds = [a for a in cc if 0 < (D(b["end"]) - D(a["end"])).days <= 365]
        if not olds: continue
        a = olds[0]
        k = 1.0
        for d, s in pf:
            if a["end"] < d <= b["end"]: k *= s
        if any(a["end"] <= x[0] and x[1] <= b["end"] for x in flagged): continue   # a flagged split inside: not dilution
        adj = b["val"] / a["val"] / k
        if abs(adj - 1) >= 0.25 and (last is None or (D(b["end"]) - D(last)).days > 365):
            last = b["end"]
            out.append(_event(b["end"], "major_dilution", "per_share", "cover-page share counts", b["filed"], index_url(cik, b["accn"]) if b.get("accn") else None,
                              reason="share count change, not a business size", confirmed=True, share_change=round(adj - 1, 4),
                              detail=("buyback or cancellation: " if adj < 1 else "issuance: ") + f"{a['val']:,.0f} ({a['end']}) to {b['val']:,.0f} ({b['end']})"
                                     + (f", on one basis with the provider's split factors" if k != 1 else "")))
    return out

# assembling ---------------------------------------------------------------------------------------------------
def _link_sizes(evs):
    """An XBRL business combination whose period holds an 8-K item 2.01 acquisition is that acquisition: the audited
    figure replaces the 8-K's own estimate and the XBRL event is dropped. Then an 8-K acquisition or divestiture whose
    size is unknown takes the size of the XBRL event that quantifies it."""
    for x in [e for e in evs if e["source"].startswith("xbrl:") and e["kind"] == "acquisition" and e.get("period_start")]:
        k = next((e for e in evs if e["source"].startswith("8-K item 2.01") and e["kind"] == "acquisition"
                  and (D(x["period_start"]) - datetime.timedelta(days=5)).isoformat() <= e["date"] <= x["date"]), None)
        if k and x["materiality"] is not None:
            k.update(materiality=x["materiality"], materiality_basis=x["materiality_basis"], breaks=decide(x["materiality"]), size_from=x["evidence_url"],
                     detail=(k.get("detail") or "") + f"; size from the {x['source']} figure filed {x['filed']}")
            k.pop("materiality_reason", None)
            evs.remove(x)
    xs = [e for e in evs if e["source"].startswith("xbrl:") and e["materiality"] is not None]
    for e in evs:
        if e["source"].startswith("8-K item 2.01") and e["materiality"] is None and e["kind"] in ("acquisition", "divestiture"):
            want = "discontinued_operation" if e["kind"] == "divestiture" else "acquisition"
            lo, hi = D(e["date"]), D(e["date"]) + datetime.timedelta(days=730 if want == "discontinued_operation" else 120)
            cand = [x for x in xs if x["kind"] == want and lo - datetime.timedelta(days=100 if want == "acquisition" else 0) <= D(x["date"]) <= hi]
            if cand:
                x = min(cand, key=lambda x: x["date"])
                e.update(materiality=x["materiality"], materiality_basis=x["materiality_basis"], breaks=decide(x["materiality"]),
                         materiality_scope="combined with the other sales in that restatement" if want == "discontinued_operation" else None,
                         size_from=x["evidence_url"], detail=(e.get("detail") or "") + f"; size from the {x['source']} figures filed {x['filed']}")
                e.pop("materiality_reason", None)
    return evs

def _merge_splits(evs):
    """One event per split: provider (exact date) > 8-K > share-count window > XBRL period end; the others become evidence."""
    rank = {"provider split factor": 0, "8-K": 1, "share count jump by a clean ratio": 2, "xbrl:": 3}
    key = lambda e: next((v for k, v in rank.items() if e["source"].startswith(k)), 9)
    sp = sorted((e for e in evs if e["kind"] in ("split", "reverse_split")), key=lambda e: (key(e), e["date"]))
    rest, kept = [e for e in evs if e["kind"] not in ("split", "reverse_split")], []
    for e in sp:
        m = next((k for k in kept if k["kind"] == e["kind"] and abs((D(k["date"]) - D(e["date"])).days) <= 200), None)
        if m is None: kept.append(e); continue
        m.setdefault("also", []).append(dict(source=e["source"], date=e["date"], evidence_url=e["evidence_url"]))
        if m.get("ratio") is None and e.get("ratio") is not None: m["ratio"] = e["ratio"]
        m["confirmed"] = bool(m.get("confirmed") or e.get("confirmed"))
    return rest + kept

def build(f, submissions=None, cik=None, prices=(), splits_given=False, since=None, fetch_doc=None, today=None):
    """{"events": [...], "checked": {...}, "notes": [...]} for one company.
    f: XBRL company facts (facts); submissions: the submissions JSON or None; prices: provider daily rows (split factors);
    splits_given: the provider reports every split's factor; since: ISO date, earlier events are not read (default
    six years back); fetch_doc: callable(url) -> bytes for filed documents (default the cached SEC fetch)."""
    today = today or datetime.date.today().isoformat()
    since = since or (D(today) - datetime.timedelta(days=6 * 366)).isoformat()
    if fetch_doc is None:
        from engine.ingestion.sec.http import fetch as fetch_doc
    cik = cik or ((submissions or {}).get("cik"))
    notes, evs = [], []
    if submissions and cik:
        evs += filing_events(f, filings(submissions), cik, fetch_doc, since)
    else:
        notes.append("SEC submissions not available: 8-K items and delisting forms not checked")
    if cik:
        evs += discontinued_events(f, cik, since) + combination_events(f, cik, since) + reorganization_events(f, cik, since) + xbrl_split_events(f, cik, since)
    evs += share_events(f, cik or 0, prices, splits_given, since, today)
    if not f: notes.append("no XBRL company facts: only the 8-K and form checks ran")
    evs = _merge_splits(_link_sizes(evs))
    if splits_given:   # the provider lists every split: one that no provider factor confirms is not a split
        dropped = [e for e in evs if e["kind"] in ("split", "reverse_split") and not e.get("confirmed")]
        if dropped:
            evs = [e for e in evs if e not in dropped]
            notes.append(f"{len(dropped)} split mention(s) in filings dropped: the provider lists every split and none matches ({', '.join(e['date'] for e in dropped)})")
    evs.sort(key=lambda e: (e["date"], e["kind"]))
    return dict(events=evs, checked=dict(submissions=bool(submissions and cik), xbrl=bool(f), provider_splits=bool(splits_given), since=since), notes=notes)

def is_break(ev, scope="multiples"):
    """Whether an event definitely makes earlier history not comparable. scope "multiples" (EV / revenue, EV / EBITDA, FCF
    yield): breaks all, and a split that is not confirmed by the provider's factors. scope "per_share": every
    share-basis change too."""
    if ev["breaks"] == "all": return True
    if ev["breaks"] == "per_share": return scope == "per_share" or not ev.get("confirmed")
    return False

def comparable_since(events, as_of=None, scope="multiples"):
    """ISO date of the latest definite break (history before it is not comparable), None when there is none.
    as_of: only events the market could know by then (filed on or before)."""
    ds = [e["date"] for e in events if is_break(e, scope) and (as_of is None or e["filed"] <= as_of)]
    return max(ds) if ds else None

def possible_breaks(events, since=None, as_of=None):
    """Events whose size is unknown: possible breaks, reported and not decided. since: only those on or after it."""
    return [e for e in events if e["breaks"] == "unknown" and (since is None or e["date"] >= since) and (as_of is None or e["filed"] <= as_of)]

def summary(e):
    """One line for a reason string: 'divestiture 2026-04-30 (about 65% of revenue)'."""
    size = f" (about {e['materiality']:.0%} of {e['materiality_basis'].split(' / ')[-1] if '/' in (e['materiality_basis'] or '') else e['materiality_basis']})" if e.get("materiality") is not None else " (size unknown)"
    if e["kind"] in ("split", "reverse_split", "major_dilution", "delisting", "bankruptcy", "emergence"): size = ""
    return f"{e['kind'].replace('_', ' ')} {e['date']}{size}"
