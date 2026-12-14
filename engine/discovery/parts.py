"""EDGAR parts dataset: for each part (node) of a supply chain, which SEC filers say they make or supply it.

For every node, EDGAR full-text search finds filers whose annual and quarterly reports use the part's
name next to wording like "we manufacture" or "we supply". Filers are grouped by company, mapped to
tickers, and merged with the makers found by research (which also covers non-SEC companies abroad).
Filers that only say they BUY the part ("raw materials", "sole source") are kept as buyers, not makers.

Usage:
  python -m engine.discovery.parts build datacenter gas-turbines [--nodes id,id] [--phrases 3] [--top 15] [--years 3] [--no-profiles]
  python -m engine.discovery.parts build datacenter gas-turbines --nodes a,b --merge   # rebuild only those parts, keep the rest
  python -m engine.discovery.parts build datacenter gas-turbines --missing             # search only parts added to the chain since the last build
  python -m engine.discovery.parts triage datacenter gas-turbines verdicts.json        # merge verdicts, re-apply, no SEC search
  python -m engine.discovery.parts identity datacenter gas-turbines                    # re-read tickers and listing status only, no search
  python -m engine.discovery.parts list
Writes sectors/<sector>/parts/<chain>.json and research/parts/<chain>.md. Everything in them is public SEC
data; market caps use only unlicensed quotes (see engine.discovery.sec_search.refresh).

Merge mode (--merge, --missing): the listed (or missing) parts are searched again, every other part stays as it is, and the
companies table is recomputed from ALL parts (SEC profiles come from the http cache). --merge needs an existing dataset.
Without them, build rebuilds everything.

Triage file, sectors/<sector>/parts/<chain>.triage.json (written by research agents, read here):
  {"chain": str, "generated": "YYYY-MM-DD", "verdicts": [{"node_id": str, "cik": str|null (10 digits; unpadded is padded), "name": str,
    "verdict": "maker"|"supplies_input"|"buyer"|"mention"|"unrelated"|"unclear", "what": str,
    "evidence": {"url": http(s) url, "says": str, "class": "verified"|"hypothesis"} | null, "note": str}]}
maker = makes the part; supplies_input = makes a material, component, tool or service used to make it; buyer = buys or uses it;
mention = talks about it with no commercial role; unrelated = the words mean something else; unclear = could not tell.
A verdict applies to the supplier row with the same node_id and cik (when both have one), else the same node_id and normalised name
(parts.norm). A bad record (unknown verdict, no node_id, non-http(s) evidence url, no cik and no name) is skipped and reported.
Every supplier row gets triage, triage_what and triage_evidence. Rows judged "unrelated" move from part["suppliers"] to
part["rejected"] (the row plus triage_note) and stop counting; a company with no rows left leaves "companies" and is listed in
d["rejected_companies"] with the reasons. Applying is idempotent and reversible: rejected rows are put back before every
application, so a changed verdict restores the row. write() applies the triage file automatically, so a rebuild keeps all verdicts.
Edgar rows carry quote_ok (false = empty quote, XBRL or cover-page text, or no word of the search phrase in it); the site shows
"Weak match" for those until a verdict exists.

On disk a CIK's listing_status and reporting_status are written once (compact_identity): a supplier, rejected or buyer row
of that CIK omits them when they equal the dataset company's, or the entry for the CIK in d["identities"]; load_dataset and
the site (web/lib/companies.ts expandPartsIdentity) put them back on every row (expand_identity).

Identity (D1, docs/GLOSSARY.md "Ticker and listing identity"; verified, from SEC files). An EDGAR filer's or buyer's tickers come
only from SEC's company_tickers_exchange.json for its CIK, the equity ticker first (identity: the exchange-listed, else OTC,
line a cover page types common, ordinary, ADS or LP units), then the others in file order; when that file cannot be read, from
SEC's company_tickers.json (CIK to ticker, no exchanges), and only when neither can be read is nothing written. A pending CIK
(identity: a proposed symbol with no exchange and no periodic report) has no ticker; its symbol is in its listing_status. The
symbols full-text search shows in a filer's display name ("BARNES GROUP INC (B) (CIK 0000009984)") are historical: when SEC does
not give them to the CIK now they are kept as former_tickers, never as tickers. Every row and company with a CIK carries the
identity fields of engine.ingestion.sec.identity (ROW_FIELDS; company rows also securities): listing_status (the equity
class: exchange_listed / otc / delisted / pending / none / unresolved), reporting_status (reporting / reports_not_current /
terminated / not_registered), equity_ticker and equity_reason, each with the SEC filing that shows it. Form 15 sets only the
reporting status, Form 25 only a class's listing. No status carries the run date.
A research maker's row (research_identity, the rule the backlog screen uses) with a CIK carries only SEC's tickers for that
CIK; its research symbols become listings (EXCHANGE:SYMBOL, paired by position: "CG / CGAU" with "TSX / NYSE" gives TSX:CG and
NYSE:CGAU) or, for a subsidiary or acquired company, parent_listing. A row without a CIK keeps its research symbols in tickers,
but they are shown only through its listings, never as a bare ticker. Market caps use a quote for the CIK's equity_ticker
only (none when the equity is delisted, pending, unresolved or not listed). The identity command re-reads all of this for a stored dataset from the SEC cache, with no search, from the chain's
current maker records; research rows whose chain maker was corrected for identity (former tickers, listing status, parent
listing, other listings) also take the maker's current CIK.
"""
import argparse, copy, datetime, json, os, re, sys
from engine import config
from engine.ingestion.market_data import licensing as LIC
from engine.ingestion.sec.http import fetch
_HTTP_FETCH = fetch
from engine.ingestion.sec import identity as ID
from engine.discovery import product_search as ps, sec_search, recursive as R

FORMS = "10-K,20-F,40-F,10-Q"
CUE_ORDER = {"make": 0, "supply": 1}
LEGAL = r"\b(incorporated|inc|corp|corporation|co|ltd|limited|plc|ag|sa|nv|se|kk|llc|holdings?|group|company|the|lp)\b"

def norm(s):
    """Name key: lower case, no brackets or legal words, only letters and digits of any script. Never empty for a non-empty name."""
    low = (s or "").lower()
    k = re.sub(r"[\W_]+", "", re.sub(LEGAL, " ", re.sub(r"\([^)]*\)", " ", low)))
    return k or re.sub(r"[\W_]+", "", low)

def norm_exchange(e):
    """One casing for exchanges ('Nasdaq' and 'NASDAQ' are the same)."""
    return e.strip().upper() if isinstance(e, str) and e.strip() else None

def today(on=None):
    """Today's date as YYYY-MM-DD; on lets a caller (or a test) fix the date. The SEC date window and 'generated' follow it,
    so two runs on different days give different files even when the SEC results are the same."""
    return (on or datetime.date.today()).isoformat() if not isinstance(on, str) else on

# ---------------------------------------------------------------- SEC identity
def ticker_tables(ident=None):
    """(cik -> {tickers, exchange}, ticker -> cik) from SEC company_tickers_exchange.json, read through ident (default
    make_identity(), which falls back to company_tickers.json, CIK to ticker with no exchanges, when the exchange file cannot
    be read). Tickers keep SEC's rows in file order; exchange is the first one SEC gives the CIK in that order. ({}, {}) when neither file can be read. These are SEC's rows as they are: a pending CIK's proposed
    symbol is in them (filer_identity and research_identity leave it out of tickers)."""
    ident = ident or make_identity()
    try: tab = ident.table()
    except ID.IdentityUnavailable: return {}, {}
    by_cik, by_t = {}, {}
    for cik, e in tab.items():
        k = str(cik).zfill(10)
        by_cik[k] = dict(tickers=list(e["tickers"]), exchange=next((norm_exchange(x) for x in e["exchanges"] if x), None))
        for t in e["tickers"]: by_t.setdefault(t, k)
    return by_cik, by_t

def sec_exchange(cik, by_cik, ident=None):
    """The exchange a row with a CIK shows: SEC's ticker file's first one for it (by_cik), except that the ticker file names
    every NYSE-group market "NYSE": the market the cover page names for the class (identity.cover_exchange; NYSE AMERICAN for
    Energy Fuels, CIK 1385849) takes its place. None for no CIK or no exchange."""
    ex = (by_cik.get(str(cik).zfill(10)) or {}).get("exchange") if cik else None
    if ex == "NYSE" and ident is not None:
        try: named = [x for x in ident.identity(cik)["exchanges"] if str(x or "").upper().startswith("NYSE")]
        except ID.IdentityUnavailable: named = []
        if named: return norm_exchange(named[0])
    return ex

NO_TABLE = ("SEC's ticker file (company_tickers_exchange.json, or company_tickers.json in its place) could not be read: no filer's "
            "ticker can be checked, so nothing is written")

def make_identity(on=None):
    """An engine.ingestion.sec.identity.Identity that reads through this module's fetch (cached, generic User-Agent), with
    the company_tickers.json fallback (fallback=True)."""
    # through identity.fetch_doc (http.fetch with its record of filed documents SEC answered 404 for) unless this module's
    # fetch has been replaced (a test's stub)
    return ID.Identity(fetch=lambda u: ID.fetch_doc(u) if fetch is _HTTP_FETCH else fetch(u), today=today(on), fallback=True)

def _own_tickers(cik, by_cik, ident):
    """SEC's tickers for cik, the equity ticker first, from ident (a pending CIK has none); from by_cik when there is no ident."""
    if ident is not None:
        try: return list(ident.identity(cik)["tickers"])
        except ID.IdentityUnavailable: pass
    return list((by_cik.get(str(cik).zfill(10)) or {}).get("tickers") or [])

def _proposed(cik, ident):
    """A pending CIK's proposed symbols (identity), never a former ticker; [] otherwise."""
    if ident is None or not cik: return []
    try: return list(ident.identity(cik).get("proposed") or [])
    except ID.IdentityUnavailable: return []

ROW_FIELDS = ("listing_status", "reporting_status", "equity_ticker", "equity_reason")

def identity_of(cik, ident, on=None, securities=False):
    """The identity fields of a CIK (identity.compact_record): listing_status, reporting_status, equity_ticker,
    equity_reason (and securities when asked); every field None without a CIK, without an identity, or when SEC's data
    could not be read."""
    blank = {k: None for k in ROW_FIELDS + (("securities",) if securities else ())}
    if not cik or ident is None: return blank
    try: x = ID.compact_record(ident.record(cik, today(on)))
    except ID.IdentityUnavailable: return blank
    return {k: x[k] for k in blank}

def status_of(cik, ident, on=None):
    """identity.compact_status of a CIK's equity listing status; None without a CIK, without an identity, or when SEC's data
    could not be read."""
    return identity_of(cik, ident, on)["listing_status"]

def filer_identity(cik, named, by_cik, ident, on=None):
    """{tickers, former_tickers, listing_status, reporting_status, equity_ticker, equity_reason} of an EDGAR filer. tickers:
    only what SEC's ticker file gives the CIK now, the equity ticker first (none for a pending CIK). named: the symbols EDGAR full-text search shows in the filer's display name
    ("BARNES GROUP INC (B)"), which are historical: those SEC does not give the CIK now are kept as former_tickers, never as
    tickers (a pending CIK's proposed symbol is neither: its listing_status names it)."""
    own = _own_tickers(cik, by_cik, ident) if cik else []
    former = sorted({str(t).strip().upper() for t in named or [] if str(t).strip()} - set(own) - set(_proposed(cik, ident)))
    return dict(tickers=own, former_tickers=former, **identity_of(cik, ident, on))

def sic_int(s):
    return int(s) if str(s or "").isdigit() else None

def excluded_sic(s):
    """Financial filers (6000-6799: banks, funds, SPACs 6770) are not product makers."""
    v = sic_int(s)
    return v is not None and 6000 <= v <= 6799

# ---------------------------------------------------------------- chain input
def node_phrases(n, k=None, extra=False):
    """The node's search phrases (first k), else its name and a short form of it. extra=True: the rest of them (fallbacks), name last."""
    name = n.get("name") or n["id"]
    short = re.sub(r"\s*[\(\[].*?[\)\]]", "", name).split(",")[0].split(" and ")[0].strip()
    own = [p for p in (n.get("phrases") or []) if p and p.strip()]
    ph = own or [name] + ([short] if short and short.lower() != name.lower() else [])
    if extra:
        out = list(ph[k:])
        for p in ph + [name]:         # two-word cuts of long phrases ("investment castings for industrial gas turbines" -> "investment castings")
            w = p.split()
            if len(w) >= 3:
                for cut in (w[:2], w[-2:]):
                    c = " ".join(cut)
                    if not re.search(r"(?i)\b(for|and|of|the|in|to|with)$|^(for|and|of|the|in|to|with)\b", c) and c not in ph and c not in out: out.append(c)
        pool = [x.lower() for x in ph + [name]]      # a cut that recurs across the node's phrases is the part's real name
        cuts = [c for c in out[len(ph[k:]):]]
        out = out[:len(ph[k:])] + sorted(cuts, key=lambda c: -sum(c.lower() in x for x in pool))
        for c in ([name] if own else []) + ([short] if own else []):
            if len(c.split()) >= 2 and c not in ph and c not in out: out.append(c)
        return out
    return ph[:k]

def is_terminal(n):
    t = n.get("terminal")
    return bool(t.get("is_terminal")) if isinstance(t, dict) else bool(t)

# a research note that the symbol or venue was not checked ("6508 (unverified)", "TOKYO (UNVERIFIED)"): kept as a flag
# (tickers_unverified), never inside a symbol
UNSURE_NOTE = re.compile(r"\s*\(\s*(?:unverified|unconfirmed|not verified|not confirmed|to be confirmed|tbc)\s*\)", re.I)

def unsure(m):
    """True when a research maker marks its symbol or venue as not checked (UNSURE_NOTE)."""
    return any(UNSURE_NOTE.search(str(m.get(k) or "")) for k in ("ticker", "exchange", "listing"))

# any other note in brackets after a research symbol ("000657 (parent)", "002378 (Zhangyuan)"): no part of the symbol
SYMBOL_NOTE = re.compile(r"\s*\([^)]*\)")
PARENT_NOTE = re.compile(r"\(\s*parent\s*\)", re.I)

def symbol_text(x):
    """A research symbol without its bracketed notes, upper case ("ACX (parent)" -> "ACX")."""
    return SYMBOL_NOTE.sub("", UNSURE_NOTE.sub("", str(x))).strip().upper()

def parent_noted(makers):
    """The symbols the maker records mark as their parent's ("ACX (parent)"): the parent's listing, not the row's own."""
    return {symbol_text(x) for m in makers or [] for x in re.split(r"[/,;]", str(m.get("ticker") or "")) if PARENT_NOTE.search(x)}

def parse_listing(m):
    """(exchange, tickers) of a research maker, from exchange/ticker fields or an 'EXCHANGE:TICKER' listing. A "(unverified)"
    note is no part of a symbol or venue (unsure() gives it as a flag), nor is any other bracketed note ("ACX (parent)"); a
    placeholder symbol ("UNVERIFIED", "n/a") is no ticker."""
    ex, tk = m.get("exchange"), m.get("ticker")
    ls = m.get("listing")
    if isinstance(ls, str) and ":" in ls and not (ex and tk):
        a, b = ls.split(":", 1)
        ex, tk = ex or a.strip(), tk or b.strip()
    syms = {symbol_text(x) for x in re.split(r"[/,;]", tk or "")}
    tickers = sorted(x for x in syms if x and x not in ID.PLACEHOLDERS)
    ex = UNSURE_NOTE.sub("", ex).strip() if isinstance(ex, str) else ex
    return norm_exchange(ex), tickers

# ---------------------------------------------------------------- search
def part_search(phrases, years, top, fallback=()):
    """Run make/supply/buy searches for the phrases; return (suppliers, buyers, phrases used) of one part, before ticker mapping.
    Full-text search needs the exact words, so a very specific phrase can match nothing: when the given
    phrases find no maker at all, the fallback phrases are tried one by one until one does."""
    agg, buyers, used = {}, {}, []
    queue = list(phrases) + [p for p in fallback if p not in phrases]
    for i, ph in enumerate(queue):
        if i >= len(phrases) and agg: break
        used.append(ph)
        for cue in ("make", "supply", "buy"):
            r = ps.search(ph, cue, FORMS, years)
            for f in r["filers"]:
                if not f.get("cik") or excluded_sic(f.get("sic")): continue
                dst = buyers if cue == "buy" else agg
                a = dst.setdefault(f["cik"], dict(cik=f["cik"], name=f["name"], tickers=list(f.get("tickers") or []), sic=f.get("sic"),
                                                  hits=0, cue=None, best=None))
                a["hits"] += f["hits"]
                if cue != "buy" and (a["cue"] is None or CUE_ORDER[cue] < CUE_ORDER[a["cue"]]): a["cue"] = cue
                lat = f.get("latest") or {}
                if lat.get("url") and (a["best"] is None or (f["hits"], lat.get("date") or "") > (a["best"]["hits"], a["best"]["date"] or "")):
                    a["best"] = dict(hits=f["hits"], phrase=ph, url=lat["url"], form=lat.get("form"), date=lat.get("date"))
    for c in list(buyers):
        if c in agg: del buyers[c]       # says it makes it too: a maker, not only a buyer
    key = lambda a: (-a["hits"], a["name"], a["cik"])
    return sorted(agg.values(), key=key)[:top], sorted(buyers.values(), key=key)[:top], used

QUOTE_MAX = 600

def trim_quote(q, phrase=None, n=QUOTE_MAX):
    """Cap a filing quote at n characters, centred on the search phrase when it is there.
    Inline-XBRL documents with no sentence breaks otherwise yield quotes of a megabyte or more."""
    if not isinstance(q, str) or len(q) <= n: return q
    if len(q) <= n + 6 and q.endswith("..."): return q     # already trimmed: trimming again would shift it 3 characters each time
    i = q.lower().find((phrase or "").strip('"').lower()) if phrase else -1
    start = 0 if i < 0 else max(0, min(i - n // 2, len(q) - n))
    return ("..." if start else "") + q[start:start + n].strip() + "..."

def best_quote(a):
    b = a.get("best")
    if not b: return None
    try:
        qs = ps.quotes(b["url"], b["phrase"].strip('"'), 1)
    except Exception:
        return None
    return trim_quote(qs[0], b.get("phrase")) if qs else None

# ---------------------------------------------------------------- build
def related_of(makers, ident=None):
    """(related_listings, text) of a research row whose maker records carry only a related company's CIK or symbol (R6):
    every record is one the research calls private, state-owned or unknown, and recursive.maker_identity gives it no CIK,
    no listing of its own and a related company's listing: Vacuumschmelze with its buyer Energy Fuels' CIK and "UUUU
    (buyer)" reads "private (being acquired by Energy Fuels, NYSE American:UUUU)"; REEcycle with the SPAC's CIK 2079013
    reads "private (via Hall Chadwick Acquisition Corp, Nasdaq:HCAC (SPAC; type unknown))". None otherwise, or when SEC's
    files cannot be read."""
    out, text = [], None
    for m in makers or []:
        if str(m.get("status") or "").strip().lower() in ("public", "subsidiary", "acquired") or not (m.get("cik") or m.get("ticker")): return None
        try: idf = R.maker_identity(m, ident or ID.default())
        except Exception: return None
        if idf.get("cik") or idf.get("listings") or not idf.get("related_listings"): return None
        for x in idf["related_listings"]:
            if x not in out: out.append(x)
        text = text or R.listing(m, idf)
    return (out, text) if out else None

def unverified_of(makers, ident=None):
    """"listing not verified (research names TSE)" for a research row whose maker records are each a public company with no
    CIK, no listing and no symbol the research gives that can be paired (recursive.unverified_listing: Tateho Chemical,
    "unverified" on TSE; Saginomiya, "(listed; code not verified, was 6862 historically)"), so the row reads as its chain row
    does, never "no ticker" and never with the note's words as tickers (R6). None otherwise."""
    out = None
    for m in makers or []:
        try: t = R.unverified_listing(m, R.maker_identity(m, ident or ID.default()))
        except Exception: return None
        if not t: return None
        out = out or t
    return out

def research_suppliers(chain, nid, by_t=None, ident=None):
    """The research makers of one node. by_t (ticker -> cik) fills the cik of a US-listed maker; a subsidiary never gets one
    (its listed ticker is its parent's, so the parent's size, profile and EDGAR row must not become the subsidiary's), nor
    does a maker whose CIK or symbol is a related company's (related_of: a buyer, a SPAC; R6). Rows that are the same
    company (same cik, or a ticker in common) collapse into the first one. Each row keeps the maker records it came from in
    "_makers" (research_identity reads them; they are never written)."""
    out = []
    for m in chain.get("makers") or []:
        if m.get("node_id") != nid or m.get("verdict") == "drop": continue
        ex, tk = parse_listing(m)
        ev = (m.get("evidence") or [{}])
        q = (m.get("makes") or "").strip() or None
        rel = related_of([m], ident)
        cik = m.get("cik")
        if not cik and not rel and str(m.get("status") or "").strip().lower() not in ("subsidiary", "acquired"):
            # R6: the CIK the chain's maker table gives the record (recursive.maker_identity's alias_cik: a US symbol SEC
            # gives a company of the maker's name, "Ucore Rare Metals (RapidSX)" with OTCQX:UURAF is CIK 1495651)
            try: cik = (R.alias_cik(m, ident or ID.default()) or (None,))[0]
            except Exception: cik = None
        # a subsidiary's cik is its parent's: sizes and tickers would be the parent's, so the row stays unidentified
        out.append(dict(cik=str(cik).zfill(10) if cik and m.get("status") != "subsidiary" and not rel else None, name=m["name"],
                        tickers=[] if rel else tk, exchange=None if rel else ex, source="research",
                        cue=None, hits=0, doc_url=(ev[0] or {}).get("url"), form=None, filed=None,
                        quote=q[:300] if q else None, also_research_maker=True, _sub=m.get("status") == "subsidiary", _makers=[m],
                        **({"_related": True} if rel else {}), **({"tickers_unverified": True} if unsure(m) and not rel else {})))
    for r in out:
        if r.get("_related"): continue
        if not r["cik"] and not r["_sub"] and by_t and r["tickers"] and re.match(r"(?i)^(nyse|nasdaq|otc|amex)", r["exchange"] or ""):
            us = _us_symbols(r["_makers"])
            r["cik"] = by_t.get(us[0] if us else r["tickers"][0]) or None
    for r in out: r.pop("_related", None)
    kept = []
    for r in out:
        same = next((k for k in kept if not (r["_sub"] or k["_sub"]) and ((r["cik"] and r["cik"] == k["cik"]) or (set(r["tickers"]) & set(k["tickers"])))
                    or norm(r["name"]) == norm(k["name"])), None)
        if same is None: kept.append(r); continue
        if not same["doc_url"]: same["doc_url"] = r["doc_url"]
        if r["quote"] and r["quote"] not in (same["quote"] or ""): same["quote"] = ((same["quote"] + " " if same["quote"] else "") + r["quote"])[:300]
        same["tickers"] = sorted(set(same["tickers"]) | set(r["tickers"]))
        if r.get("tickers_unverified"): same["tickers_unverified"] = True
        same["_makers"] = same["_makers"] + r["_makers"]
    return kept

def _us_symbols(makers):
    """The symbols the maker records name on a US exchange (or with no exchange), in SEC's form (BRK.B -> BRK-B), in order."""
    out = []
    for m in makers:
        for ex, sym in ID.research_listings(m.get("ticker"), m.get("exchange"), m.get("listing")):
            t = ID.sec_symbol(sym)
            if (ex is None or ID.us_exchange(ex)) and t not in out: out.append(t)
    return out

def _row_as_maker(r):
    """A maker record standing in for a research row whose chain maker is not at hand: its listings and parent listing
    when it has them (a row written by research_identity), else its own symbols and exchange."""
    if "listings" in r:
        return dict(name=r.get("name"), ticker=" / ".join(r.get("listings") or []) or None, exchange=None,
                    status="subsidiary" if r.get("parent_listing") and not r.get("listings") else None,
                    parent_listing=r.get("parent_listing"), former_tickers=r.get("former_tickers") or [])
    return dict(name=r.get("name"), ticker=" / ".join(r.get("tickers") or []) or None, exchange=r.get("exchange"),
                former_tickers=r.get("former_tickers") or [])

def research_identity(r, makers, by_cik, ident, on=None):
    """The identity fields of a research row (D1; docs/GLOSSARY.md "Ticker and listing identity"), from the chain maker records
    it was built from (research_suppliers' "_makers"; _row_as_maker when they are not at hand). The rule is the one the backlog
    screen and chain makers on the site use (engine.valuation.backlog.merge_identity):
      tickers         a row with a CIK: only the US tickers SEC's company_tickers_exchange.json gives that CIK now, the
                      equity ticker first ([] when SEC lists none). A row without a CIK keeps its research symbols; they are never shown or
                      used as a bare ticker (shown through listings)
      exchange        a row with a CIK: SEC's first exchange for it (as for an EDGAR filer); else the research exchange
      listings        EXCHANGE:SYMBOL of each listing the research names, paired by position ("CG / CGAU" with "TSX / NYSE" gives
                      TSX:CG and NYSE:CGAU), the quote-site suffix dropped (SOI.PA on Euronext Paris is EURONEXT PARIS:SOI);
                      a US symbol only when SEC gives it to the row's CIK; then SEC's own listings for the CIK
      parent_listing  a subsidiary's or acquired company's parent listing ("Euronext Amsterdam:APAM"); never its own
      former_tickers  the maker records' former tickers, and for a row with a CIK the research symbols on a US exchange (or with
                      none) that SEC's ticker file gives no company now; a symbol SEC gives another CIK is left out
                      (it is another company's; research/identity/conflicts.md lists it from the chain maker)
      listing_status, reporting_status, equity_ticker, equity_reason   identity_of(cik)
    Verified from SEC's files."""
    from engine.valuation import backlog as BL
    ck = ID._cik(r.get("cik"))
    rel = None if ck else related_of(makers, ident)
    if rel:
        # R6: a related company's CIK, tickers and listings are never the row's own; its listing is shown only as the relation
        return dict(tickers=[], exchange=None, listings=[], parent_listing=None, former_tickers=[], related_listings=rel[0], listing=rel[1],
                    **{k: None for k in ROW_FIELDS})
    e = dict(tickers=[], listings=[], parent_listing=None, ticker_conflicts=[])
    former, us_named = [], set()
    for m in makers:
        BL.merge_identity(e, m, ck, ident)
        for t in m.get("former_tickers") or []:
            t = ID.sec_symbol(t)
            if t and t not in former: former.append(t)
        # symbols the record names for a US market: its exchange is US, or it names none ("XETRA/FRANKFURT" with one symbol
        # cannot be paired, but the symbol is still a German one, not a former US ticker)
        exs = [x for x in re.split(r"\s*[/,;]\s*", re.sub(r"\([^)]*\)", " ", m.get("exchange") or "")) if x.strip() and not ID.placeholder_exchange(x)]
        if all(ID.us_exchange(x) for x in exs):
            us_named |= {ID.sec_symbol(sym) for ex, sym in ID.research_listings(m.get("ticker"), m.get("exchange"), m.get("listing")) if ex is None or ID.us_exchange(ex)}
    if ck:
        own = _own_tickers(ck, by_cik, ident)
        former = [t for t in former if t not in _proposed(ck, ident)]
        for t, x in zip(own, ident.identity(ck)["exchanges"] if own else []): BL._add_listing(e, x or "US", t)
        for x in e["ticker_conflicts"]:
            t = ID.sec_symbol(x["symbol"])
            if not x.get("sec_owner_cik") and t in us_named and t not in own and t not in former: former.append(t)
        return dict(tickers=own, exchange=sec_exchange(ck, by_cik, ident), listings=e["listings"], parent_listing=e["parent_listing"],
                    former_tickers=former, **identity_of(r.get("cik"), ident, on))
    # a research row's own symbols, a "(unverified)" note moved into the tickers_unverified flag ("033100", never "033100 (UNVERIFIED)")
    raw = [str(t) for t in r.get("tickers") or []]
    tk = list(dict.fromkeys(x for x in (symbol_text(t) for t in raw) if x and x not in ID.PLACEHOLDERS))
    # a symbol the records mark "(parent)" that is the parent listing's is the parent's, never the row's own (Haynes
    # International: "ACX (parent)", parent BME:ACX)
    par = {p.split(":")[-1].strip().upper() for p in re.split(r"\s*/\s*", e["parent_listing"] or "") if p}
    noted = parent_noted(makers) | {symbol_text(t) for t in raw if PARENT_NOTE.search(t)}
    # a row whose records are all subsidiaries (or acquired): a symbol of the parent listing is the parent's (R6: Elval
    # Halcor's CENER is Cenergy Holdings', "parent CENER (listings unpaired: ...)" as on its chain row)
    sub_only = bool(makers) and all(str(m.get("status") or "").strip().lower() in ("subsidiary", "acquired") for m in makers)
    tk = [x for x in tk if not (x in par and (x in noted or sub_only))]
    ex = r.get("exchange")
    flag = r.get("tickers_unverified") or any(UNSURE_NOTE.search(t) or t.strip().upper() == "UNVERIFIED" for t in raw) \
        or (isinstance(ex, str) and bool(UNSURE_NOTE.search(ex))) or any(unsure(m) for m in makers)
    ex = norm_exchange(UNSURE_NOTE.sub("", ex)) if isinstance(ex, str) else ex
    unv = None if e["listings"] or e["parent_listing"] else unverified_of(makers, ident)
    if unv:
        # R6: a public company whose research gives no usable symbol reads as its chain row does
        return dict(tickers=[], exchange=ex, listings=[], parent_listing=None, former_tickers=former, listing=unv,
                    **{k: None for k in ROW_FIELDS})
    return dict(tickers=tk, exchange=ex, listings=e["listings"], parent_listing=e["parent_listing"],
                former_tickers=former, **({"tickers_unverified": True} if flag else {}), **{k: None for k in ROW_FIELDS})

def universe_ids(sector):
    p = os.path.join(config.sector_dir(sector), "data", "sec_edges.json")
    ciks, tickers = set(), set()
    if os.path.exists(p):
        for n in json.load(open(p)).get("nodes", []):
            if n.get("cik"): ciks.add(str(n["cik"]).zfill(10))
            if n.get("ticker"): tickers.add(n["ticker"].upper())
    return ciks, tickers

def unlicensed_quotes(tickers):
    """Quotes that are safe for tracked files: licensed provider quotes are dropped (as in sec_search.refresh)."""
    from engine.ingestion import market_data
    try:
        q = market_data.get("csv").quotes(sorted(tickers))
    except Exception:
        return {}
    return {t: x for t, x in q.items() if not x.get("licensed")}

BOILER = re.compile(r"(?i)xbrl|false\s*fy|identification\s+no|address\s+of\s+principal|us-gaap:|iso4217|\d{7,}")

def quote_ok(quote, phrase):
    """False when the quote is empty, looks like XBRL or cover-page boilerplate, or has no word (4+ letters) of the phrase that found it.
    A phrase with no such word (for example "ABF") must appear instead, as a word, a plural "s" allowed."""
    q = (quote or "").strip()
    if not q or BOILER.search(q): return False
    low, ph = q.lower(), (phrase or "").strip().strip('"').lower()
    if not ph: return True
    words = [w for w in re.findall(r"\w+", ph) if len(w) >= 4]
    if words: return any(w in low for w in words)
    return re.search(r"(?<!\w)" + re.escape(ph) + r"s?(?!\w)", low) is not None

def row_key(s):
    return s["cik"] or "name:" + norm(s["name"])

IDENT_FIELDS = ("tickers", "exchange", "listings", "parent_listing", "former_tickers") + ROW_FIELDS

def _ident_fields(s):
    """A row's identity fields (IDENT_FIELDS: tickers, exchange, listings, parent_listing, former_tickers and the SEC identity
    fields) for its company row."""
    return dict(tickers=s.get("tickers") or [], exchange=s.get("exchange"), listings=s.get("listings") or [], parent_listing=s.get("parent_listing"),
                former_tickers=s.get("former_tickers") or [], **({"tickers_unverified": True} if s.get("tickers_unverified") else {}),
                **({k: s[k] for k in ("listing", "related_listings") if s.get(k)}),
                **{k: s.get(k) for k in ROW_FIELDS})

def _company_ident(rows):
    """A company row's identity from its supplier rows: an EDGAR filer's row first (as rows_from_parts does), else the first;
    listings are every row's, in order, so a research row's home listing stays with a company SEC also names."""
    lead = next((s for s in rows if s.get("source") == "edgar"), rows[0])
    out = _ident_fields(lead)
    out["listings"] = list(dict.fromkeys(l for s in [lead] + [x for x in rows if x is not lead] for l in s.get("listings") or []))
    if not out["parent_listing"]: out["parent_listing"] = next((s.get("parent_listing") for s in rows if s.get("parent_listing")), None)
    return out

def refresh_rows(parts, by_cik, ident, on=None, chain=None, by_t=None):
    """Re-read the SEC identity of every row of parts in place, with no search: an EDGAR filer or buyer gets filer_identity
    (its earlier tickers and former tickers are the symbols it was named with); a research row gets research_identity from
    its chain maker records (chain given; else, or when its maker is gone, from the row's own symbols)."""
    for p in parts:
        cur = None
        for key in ("suppliers", "rejected", "buyers"):
            for r in p.get(key) or []:
                if key == "buyers" or r.get("source") == "edgar":
                    r.update(filer_identity(r.get("cik"), list(r.get("tickers") or []) + list(r.get("former_tickers") or []), by_cik, ident, on))
                    if key != "buyers": r["exchange"] = sec_exchange(r.get("cik"), by_cik, ident)
                    continue
                makers = r.pop("_makers", None)
                if makers is None and chain is not None:
                    if cur is None: cur = {norm(x["name"]): x for x in research_suppliers(chain, p["node_id"], by_t, ident)}
                    c = cur.get(norm(r["name"]))
                    if c is not None and (c["cik"] or None) == (r.get("cik") or None): makers = c["_makers"]
                new = research_identity(r, makers or [_row_as_maker(r)], by_cik, ident, on)
                for k in ("listing", "related", "related_listings"):
                    if k not in new: r.pop(k, None)
                r.update(new)
    return parts

CORRECTED = ("former_tickers", "listing_status", "equity_reason", "parent_listing", "other_listings", "listing_unconfirmed")
PROFILE_FIELDS = ("sic", "sic_desc", "revenue_usd", "net_income_usd", "public_float_usd", "market_cap_usd", "ev_usd", "ev_revenue", "pe", "fiscal_end")

def refresh_research_rows(d, chain, by_t=None, ident=None):
    """Research rows take their chain maker's current cik, tickers and exchange (as research_suppliers gives them) when the
    maker record was corrected for identity (it carries one of CORRECTED) or now gives a different CIK, or a CIK where the
    row has none, or none where the row has one (R6: a row of the same issuer that the chain resolves, connections.
    same_issuer's cik_basis, takes its CIK; a buyer's or SPAC's CIK goes: related_of). Other research rows are left as they
    are. Changes d in place; returns {old row key: new row key} for the rows whose key changed."""
    rekey = {}
    for p in d["parts"]:
        nid, cur = p["node_id"], None
        makers = {norm(m["name"]): m for m in chain.get("makers") or [] if m.get("node_id") == nid}
        for key in ("suppliers", "rejected"):
            for r in p.get(key) or []:
                m = makers.get(norm(r["name"])) if r.get("source") == "research" else None
                if m is None: continue
                if cur is None: cur = {norm(x["name"]): x for x in research_suppliers(chain, nid, by_t, ident)}
                c = cur.get(norm(r["name"]))
                if c is None: continue
                if not (any(m.get(k) for k in CORRECTED) or (r.get("cik") or None) != (c["cik"] or None)): continue
                old = row_key(r)
                r.update(cik=c["cik"], tickers=c["tickers"], exchange=c["exchange"], _makers=c["_makers"])
                r.pop("listings", None); r.pop("parent_listing", None)        # rebuilt from the corrected maker
                if row_key(r) != old: rekey[old] = row_key(r)
    return rekey

def split_research_rows(d, chain, by_t=None, ident=None):
    """Research rows of composite makers the chain has split into one maker per company (chain["splits"],
    engine.discovery.recursive.apply_splits) are replaced by one row per company, built as research_suppliers builds them, so
    "Chlor-alkali majors: Olin, OxyChem, Westlake, Dow" becomes Olin, OxyChem, Westlake and Dow rows with their own CIKs. A
    company that already has a row on the part (an EDGAR filer with the same CIK, or a research row) is not added twice: an
    EDGAR row is marked also_research_maker. A company row is added for each new key and the composite's company row is
    removed when no row has its key any more (apply_triage, with the triage file, then recomputes every company's parts and
    counts). Changes d in place; returns the number of composite rows replaced."""
    comps = {}
    for sp in chain.get("splits") or []: comps.setdefault(sp.get("node_id"), set()).add(norm(sp.get("name")))
    if not comps: return 0
    have = {c.get("key") for k in ("companies", "rejected_companies") for c in d.get(k) or []}
    gone, n = set(), 0
    for p in d["parts"]:
        ks = comps.get(p["node_id"])
        if not ks: continue
        rs = None
        for key in ("suppliers", "rejected"):
            out = []
            for r in p.get(key) or []:
                if r.get("source") != "research" or norm(r.get("name")) not in ks: out.append(r); continue
                if rs is None: rs = research_suppliers(chain, p["node_id"], by_t, ident)
                new = [x for x in rs if any(norm(m.get("split_from")) == norm(r["name"]) for m in x["_makers"])]
                if not new: out.append(r); continue
                n += 1; gone.add(row_key(r))
                for x in new:
                    rows = [y for k2 in ("suppliers", "rejected") for y in (p.get(k2) or []) + out
                            if not (y.get("source") == "research" and norm(y.get("name")) in ks)]       # never the composite itself
                    # the same company: same CIK, or the same name as a split record is matched to the chain's rows
                    # (recursive.same_company_name: "Senko" and "SENKO Advanced Components")
                    same = next((y for y in rows if (x["cik"] and y.get("cik") == x["cik"]) or norm(y.get("name")) == norm(x["name"])
                                 or (not x["cik"] and not y.get("cik") and R.same_company_name(y.get("name"), x["name"]))), None)
                    if same is not None:
                        if same.get("source") == "edgar": same["also_research_maker"] = True
                        continue
                    x.pop("_sub", None)
                    row = dict(x, triage=None, triage_what=None, triage_evidence=None, former_tickers=[], **{f: None for f in ROW_FIELDS})
                    out.append(row)
                    k = row_key(row)
                    if k not in have:
                        have.add(k)
                        d.setdefault("companies", []).append(dict(key=k, cik=row["cik"], name=row["name"], tickers=row["tickers"], exchange=row["exchange"],
                                                                  source="research", parts=[p["node_id"]], hits=0, **{f: None for f in PROFILE_FIELDS},
                                                                  in_universe=False, new_to_engine=False, confirmed_parts=[], triage_counts={"unchecked": 1},
                                                                  former_tickers=[], **{f: None for f in ROW_FIELDS}, listings=[], parent_listing=None))
            if key in p or out: p[key] = out
            if key == "rejected" and not out: p.pop("rejected", None)
    if gone:
        live = {row_key(s) for p in d["parts"] for k in ("suppliers", "rejected") for s in p.get(k) or []}
        for lst in ("companies", "rejected_companies"):
            if lst in d: d[lst] = [c for c in d[lst] if c.get("key") not in gone or c["key"] in live]
        # a composite whose key was a CIK (Linde plc / Air Liquide / Air Products under Linde's CIK) keeps the row, under the
        # name of the company that now holds that key
        names = {row_key(s): s["name"] for p in d["parts"] for k in ("suppliers", "rejected") for s in p.get(k) or [] if s.get("source") == "research"}
        for lst in ("companies", "rejected_companies"):
            for c in d.get(lst) or []:
                if c.get("key") in gone and c["key"] in names: c["name"] = names[c["key"]]
    return n

def merge_stale_split_rows(d, chain):
    """A research row left from an earlier split of a composite maker under a name the chain no longer has ("Senko", where the
    chain merged that split into its "SENKO Advanced Components" row: recursive.merge_split_duplicates) merges into the row of
    the same company on the part (recursive.same_company_name, neither row with a CIK or both with the same one): that row
    keeps its own identity and takes the stale row's filing link and quote when it has none, and the stale row goes. Its
    company row goes when no row has its key any more. Changes d in place; returns the names merged [(stale, kept)]."""
    if not chain.get("splits"): return []
    out, gone = [], set()
    for p in d["parts"]:
        names = {norm(m.get("name")) for m in chain.get("makers") or [] if m.get("node_id") == p["node_id"]}
        split = {norm(m.get("name")) for m in chain.get("makers") or [] if m.get("node_id") == p["node_id"] and m.get("split_from")}
        if not split: continue
        for key in ("suppliers", "rejected"):
            rows = p.get(key) or []
            keep = []
            for r in rows:
                if r.get("source") != "research" or norm(r.get("name")) in names: keep.append(r); continue
                o = next((y for k2 in ("suppliers", "rejected") for y in p.get(k2) or [] if y is not r and y.get("source") == "research"
                          and norm(y.get("name")) in split and (y.get("cik") or None) == (r.get("cik") or None)
                          and R.same_company_name(y.get("name"), r.get("name"))), None)
                if o is None: keep.append(r); continue
                if not o.get("doc_url"): o["doc_url"] = r.get("doc_url")
                if r.get("quote") and not o.get("quote"): o["quote"] = r["quote"]
                gone.add(row_key(r)); out.append((r.get("name"), o.get("name")))
            if key in p: p[key] = keep
    if gone:
        live = {row_key(x) for p in d["parts"] for k in ("suppliers", "rejected") for x in p.get(k) or []}
        for lst in ("companies", "rejected_companies"):
            if lst in d: d[lst] = [c for c in d[lst] if c.get("key") not in gone or c["key"] in live]
    return out

def rekey_companies(d, rekey):
    """Company rows after refresh_research_rows changed row keys. A company whose old key no row has any more takes the new
    key; its SIC, sizes and multiples were the old CIK's, so they are cleared. When a company with the new key exists already
    (an EDGAR filer row), the old one is dropped: apply_triage then adds the part to that company."""
    live = {row_key(s) for p in d["parts"] for k in ("suppliers", "rejected") for s in p.get(k) or []}
    have = {c.get("key") for k in ("companies", "rejected_companies") for c in d.get(k) or []}
    for lst in ("companies", "rejected_companies"):
        if lst not in d: continue
        out = []
        for c in d[lst]:
            new = rekey.get(c.get("key"))
            if new is None or c["key"] in live: out.append(c); continue
            if new in have: continue
            c.update(key=new, cik=None if new.startswith("name:") else new, **{k: None for k in PROFILE_FIELDS})
            have.add(new); out.append(c)
        d[lst] = out
    return d

def refresh_identity(d, by_cik=None, ident=None, on=None, chain=None, triage=None):
    """A stored dataset with every row's and company's SEC identity re-read (tickers only from SEC's ticker file, former
    tickers, listing status), with no full-text search, so a dataset built before these rules can be brought up to them
    from the SEC cache. The search date ("generated") is unchanged, and no listing status carries the run date (a listed one
    carries its latest periodic report), so a second run on the same SEC cache writes the same file.
    chain: the chain the dataset was built from; research rows of a composite maker the chain split become one row per company
    (split_research_rows), research rows whose maker was corrected take its current identity (refresh_research_rows), and
    when a row is split or its key changes the company rows are re-keyed and triage (the parsed triage file) is applied again
    so each company's parts and counts follow its rows."""
    ident = ident or make_identity(on)
    if by_cik is None: by_cik = ticker_tables(ident)[0]
    if not by_cik: raise SystemExit(NO_TABLE)
    d = copy.deepcopy(d)
    by_t = {}
    for cik, e in by_cik.items():
        for t in e.get("tickers") or []: by_t.setdefault(t, cik)
    if chain is not None:
        split = split_research_rows(d, chain, by_t, ident)      # composite makers the chain split: one row per company
        split += len(merge_stale_split_rows(d, chain))  # a row left under a split name the chain merged away ("Senko")
        rekey = refresh_research_rows(d, chain, by_t, ident)
        if rekey: rekey_companies(d, rekey)
        if (rekey or split) and triage: d = apply_triage(d, triage)
    refresh_rows(d["parts"], by_cik, ident, today(on), chain=chain, by_t=by_t)
    src = {}
    for p in d["parts"]:
        for key in ("suppliers", "rejected"):
            for s in p.get(key) or []: src.setdefault(row_key(s), []).append(s)
    for c in list(d.get("companies") or []) + list(d.get("rejected_companies") or []):
        if c.get("key") in src:
            for k in ("listing", "related", "related_listings"): c.pop(k, None)
            c.update(_company_ident(src[c["key"]]))
        c["securities"] = identity_of(c.get("cik"), ident, on, securities=True)["securities"] if c.get("cik") else None
        if ID.eligibility_of(c) and c.get("listing_status"):   # not an investable equity: no market cap, EV or multiples
            c.update(market_cap_usd=None, ev_usd=None, ev_revenue=None, pe=None)
    d["stats"]["with_tickers"] = sum(bool(c["tickers"]) for c in d.get("companies") or [])
    add_row_identity(d, ident, on)
    return d

def add_row_identity(d, ident, on=None):
    """In place (R5 F4, F3): every row (supplier, rejected, buyer) whose CIK is no dataset company takes its CIK's SEC lines
    (securities, each class typed), so a buyer's debt, preferred, warrant or unknown-type ticker carries its type wherever it
    is shown; and d["sec_coverage"] holds the coverage reason of each research row with no CIK that names a live listing
    outside the US (connections.row_coverage's rule: identity.ticker_file_check; covered_listing), by name: {absent_note,
    absent: [names], unmatched: {name: note}}, or None when there is none."""
    from engine.discovery import connections as CN
    comp = {_row_cik(c) for c in list(d.get("companies") or []) + list(d.get("rejected_companies") or []) if _row_cik(c)}
    secs, absent, unmatched = {}, set(), {}
    for p in d.get("parts") or []:
        for key in ROW_KEYS:
            for r in p.get(key) or []:
                k = _row_cik(r)
                if k and k not in comp:
                    if k not in secs: secs[k] = identity_of(r.get("cik"), ident, on, securities=True)["securities"] or []
                    r["securities"] = copy.deepcopy(secs[k])
                elif not k and r.get("source") == "research" and not CN.composite(r.get("name")) and covered_listing(r) \
                        and not r.get("parent_listing") and not r.get("related_listings"):
                    # R6: by name, by the US symbols the research names and by a listing a row with a CIK names; "not in
                    # SEC's ticker file" only when none of them finds anything
                    syms = ID.us_research_symbols(" / ".join(str(t) for t in r.get("tickers") or []), r.get("exchange"))
                    try: st, cands = ID.ticker_file_check(r.get("name"), ident, syms, CN.listing_aliases(r.get("listings"), ident))
                    except ID.IdentityUnavailable: continue
                    if st == "absent": absent.add(r["name"])
                    else: unmatched.setdefault(r["name"], ID.ticker_file_note(st, cands, ident))
    absent -= set(unmatched)          # a name one of whose rows the ticker file has something for is never "absent"
    d["sec_coverage"] = dict(absent_note=ID.ticker_file_note("absent", (), ident), absent=sorted(absent),
                             unmatched={k: unmatched[k] for k in sorted(unmatched)}) if absent or unmatched else None
    return d

def unpaired_listing(r):
    """The listing label of a row with no CIK and no paired listing whose research symbols and venues cannot be paired, on a
    venue outside the US (connections.unpaired_label): "KMR (listings unpaired: LSE / EURONEXT DUBLIN)"; None otherwise."""
    if r.get("cik") or r.get("listings") or not r.get("tickers") or not r.get("exchange"): return None
    from engine.discovery import connections as CN
    return CN.unpaired_label(dict(ticker=" / ".join(str(t) for t in r["tickers"]), exchange=r["exchange"]))

def covered_listing(r):
    """True when a row with no CIK shows a live listing outside the US: a paired one ("LSE:KMR") or an unpaired one
    (unpaired_listing). Only such a row reads with the SEC ticker file's coverage reason (R5 F3)."""
    return bool(ID.home_listings(r.get("listings") or []) or unpaired_listing(r) or unverified_text(r))

def unverified_text(r):
    """A row's "listing not verified (research names TSE)" (research_identity, unverified_of) when it has no CIK; else None."""
    t = r.get("listing")
    return t if not r.get("cik") and isinstance(t, str) and t.startswith("listing not verified") else None

def coverage_of(d, x):
    """The coverage reason d["sec_coverage"] gives a research row with no CIK that shows a live listing outside the US
    (add_row_identity, covered_listing), or None: a row of the same name with no listing shown takes none."""
    cov, k = d.get("sec_coverage") or {}, str(x.get("name") or "")
    if x.get("cik") or x.get("source") != "research" or not k or not covered_listing(x): return None
    if k in (cov.get("unmatched") or {}): return cov["unmatched"][k]
    return cov.get("absent_note") if k in set(cov.get("absent") or []) else None

def rows_from_parts(parts, sics=None):
    """Company rows (before profiles) from the suppliers of all parts. sics: key -> SIC for rows whose suppliers no longer carry one."""
    rows, sics, by_key = {}, sics or {}, {}
    for p in parts:
        for s in p["suppliers"]:
            key = row_key(s)
            sic = s.get("_sic") or sics.get(key)
            r = rows.setdefault(key, dict(key=key, cik=s["cik"], name=s["name"], source=s["source"], parts=[], hits=0, sic=sic, sic_desc=None,
                                          **_ident_fields(s)))
            by_key.setdefault(key, []).append(s)
            if p["node_id"] not in r["parts"]: r["parts"].append(p["node_id"])
            r["hits"] += s["hits"]
            if s["source"] == "edgar" and r["source"] != "edgar": r.update(source="edgar", sic=sic)
    for key, r in rows.items(): r.update(_company_ident(by_key[key]))
    return rows

def build_node(n, chain, by_cik, by_t, phrases, top, years, ident=None, on=None):
    """One part: search EDGAR, add the research makers and the buyers. Suppliers keep a private _sic until the rows are made.
    A filer's tickers come only from SEC's ticker file (filer_identity); a research maker keeps its own symbols, and every row
    with a CIK carries its identity fields (ROW_FIELDS)."""
    found, buyers, used = part_search(node_phrases(n, phrases), years, top, node_phrases(n, phrases, extra=True)[:10])
    sup = []
    for a in found:
        b = a["best"] or {}
        q = best_quote(a)
        fi = filer_identity(a["cik"], a["tickers"], by_cik, ident, on)
        sup.append(dict(cik=a["cik"], name=a["name"], tickers=fi["tickers"], former_tickers=fi["former_tickers"], **{k: fi[k] for k in ROW_FIELDS},
                        exchange=sec_exchange(a["cik"], by_cik, ident), source="edgar", cue=a["cue"], hits=a["hits"], doc_url=b.get("url"),
                        form=b.get("form"), filed=b.get("date"), quote=q, phrase=b.get("phrase"), quote_ok=quote_ok(q, b.get("phrase")),
                        also_research_maker=False, _sic=a["sic"]))
    rs = research_suppliers(chain, n["id"], by_t, ident)
    edgar_ciks = {s["cik"]: s for s in sup}
    edgar_names = {norm(s["name"]): s for s in sup}
    for r in rs:
        us = _us_symbols(r["_makers"])               # a foreign symbol (Euronext Paris AI) never matches a US filer (C3.ai)
        hit = (edgar_ciks.get(r["cik"]) if r["cik"] else None) or edgar_names.get(norm(r["name"])) \
            or next((s for s in sup if not r["_sub"] and us and set(us) & set(s["tickers"])), None)
        r.pop("_sub", None)
        makers = r.pop("_makers")
        if hit: hit["also_research_maker"] = True
        else: sup.append(dict(r, **research_identity(r, makers, by_cik, ident, on)))
    sup.sort(key=lambda s: (s["source"] != "edgar", -s["hits"], s["name"], s["cik"] or ""))
    bl = []
    for b in buyers:
        fi = filer_identity(b["cik"], b["tickers"], by_cik, ident, on)
        bl.append(dict(cik=b["cik"], name=b["name"], tickers=fi["tickers"], former_tickers=fi["former_tickers"], **{k: fi[k] for k in ROW_FIELDS},
                       hits=b["hits"], doc_url=(b["best"] or {}).get("url"), quote=None))
    print(f"  {n['id']}: {len([s for s in sup if s['source']=='edgar'])} EDGAR suppliers, {len(bl)} buyers", file=sys.stderr, flush=True)
    return dict(node_id=n["id"], name=n.get("name") or n["id"], level=n.get("level"), kind=n.get("kind"),
                explain=n.get("explain") or n.get("what"), phrases=used, suppliers=sup, buyers=bl)

def build(sector, chain_name, nodes=None, phrases=3, top=15, years=3.0, profiles=True, with_quotes=True, on=None, merge=False, missing=False):
    """Search the chain's parts. merge / missing: keep the parts already in the dataset that are not searched again (see the module docstring)."""
    chain = R.load(sector, chain_name)
    if not chain.get("nodes"): raise SystemExit(f"no chain {chain_name!r} in sector {sector!r}")
    want = set(nodes or [])
    old = None
    if merge or missing:
        old = load_dataset(sector, chain_name)      # rejected rows are back among the suppliers
        if old is None:
            if merge: raise SystemExit(f"--merge needs an existing dataset; none for {sector}/{chain_name}. Run a plain build first.")
        else:
            have = {p["node_id"] for p in old["parts"]}
            if missing: want |= {n["id"] for n in chain["nodes"] if not is_terminal(n) and n["id"] not in have}
            if not want:
                if not missing: raise SystemExit("--merge needs --nodes (or --missing)")
                print("  no missing parts", file=sys.stderr)
                return old
    ident = make_identity(on)
    by_cik, by_t = ticker_tables(ident)
    if not by_cik: raise SystemExit(NO_TABLE)
    c_ciks, c_tickers = universe_ids(sector)
    maker_ciks, maker_tickers, maker_names = set(), set(), set()
    for m in chain.get("makers") or []:
        if m.get("verdict") == "drop": continue
        if m.get("cik"): maker_ciks.add(str(m["cik"]).zfill(10))
        maker_tickers.update(_us_symbols([m])); maker_names.add(norm(m.get("name")))     # a foreign symbol is no US ticker
    day = datetime.date.fromisoformat(today(on))
    start = (day - datetime.timedelta(days=int(365 * years))).isoformat()
    built = []
    for n in chain["nodes"]:
        if want and n["id"] not in want: continue
        if not want and is_terminal(n): continue
        built.append(build_node(n, chain, by_cik, by_t, phrases, top, years, ident, day.isoformat()))
    sics = {}
    if old:
        sics = {c["key"]: c.get("sic") for c in old["companies"] if c.get("key")}
        order = {n["id"]: i for i, n in enumerate(chain["nodes"])}
        new_ids = {p["node_id"] for p in built}
        parts = sorted([p for p in old["parts"] if p["node_id"] not in new_ids] + built, key=lambda p: order.get(p["node_id"], len(order)))
    else:
        parts = built
    refresh_rows(parts, by_cik, ident, day.isoformat(), chain=chain, by_t=by_t)   # parts kept from an older build get the same rules
    rows = rows_from_parts(parts, sics)
    for p in parts:
        for s in p["suppliers"]: s.pop("_sic", None)
    companies = finish_companies(rows, sector, profiles, with_quotes, c_ciks, c_tickers, maker_ciks, maker_tickers, maker_names)
    stats = dict(parts=len(parts), parts_with_edgar_suppliers=sum(any(s["source"] == "edgar" for s in p["suppliers"]) for p in parts),
                 companies=len(companies), with_tickers=sum(bool(c["tickers"]) for c in companies))
    return add_row_identity(dict(chain=chain_name, sector=sector, title=chain.get("title") or chain_name, generated=day.isoformat(), window=[start, day.isoformat()],
                                 parts=parts, companies=companies, stats=stats), ident, day.isoformat())

def finish_companies(rows, sector, profiles, with_quotes, c_ciks, c_tickers, maker_ciks, maker_tickers, maker_names):
    from engine.valuation.metrics import metrics
    profs = {}
    if profiles:
        for r in rows.values():
            if r["cik"]:
                try: profs[r["cik"]] = sec_search.profile(r["cik"])
                except Exception as e: print(f"  no SEC profile for {r['name']}: {e}", file=sys.stderr)
    def quote_key(r):
        """The equity ticker of the row's CIK (identity.equity_ticker: the row's, else the SEC profile's); None when it has
        none. A research symbol is never a quote key, and a debt, preferred, warrant or unknown-type line is never priced."""
        p = profs.get(r["cik"]) or {}
        t = r.get("equity_ticker") if r.get("cik") else None
        t = t or (p.get("equity_ticker") if r.get("cik") else None)
        return t.upper() if t else None
    q = unlicensed_quotes({quote_key(r) for r in rows.values() if quote_key(r)}) if (profiles and with_quotes) else {}
    out = []
    for key in sorted(rows, key=lambda k: (-len(rows[k]["parts"]), -rows[k]["hits"], rows[k]["name"], k)):
        r = rows[key]; p = profs.get(r["cik"])
        row = dict(key=r["key"], cik=r["cik"], name=r["name"], tickers=r["tickers"], exchange=r["exchange"], listings=r["listings"],
                   parent_listing=r["parent_listing"], former_tickers=r["former_tickers"], **{k: r.get(k) for k in ROW_FIELDS},
                   securities=(p or {}).get("securities"), source=r["source"],
                   parts=sorted(r["parts"]), hits=r["hits"], sic=r["sic"], sic_desc=None, revenue_usd=None, net_income_usd=None,
                   public_float_usd=None, market_cap_usd=None, ev_usd=None, ev_revenue=None, pe=None, fiscal_end=None)
        if p:
            m = metrics(p, q.get(quote_key(r)))
            v = lambda x: x["val"] if isinstance(x, dict) else x
            rev, ni = v(p.get("revenue")), v(p.get("netIncome"))
            row.update(sic=p.get("sic") or r["sic"], sic_desc=p.get("sicDesc"), revenue_usd=rev, net_income_usd=ni,
                       public_float_usd=m["public_float"], market_cap_usd=m["market_cap"], ev_usd=m["enterprise_value"],
                       fiscal_end=(p.get("revenue") or {}).get("end") if isinstance(p.get("revenue"), dict) else None)
            if m["enterprise_value"] is not None and rev: row["ev_revenue"] = round(m["enterprise_value"] / rev, 2)
            if m["market_cap"] is not None and ni and ni > 0: row["pe"] = round(m["market_cap"] / ni, 1)
        sec_t = r["tickers"] if r["cik"] else []      # a row without a CIK holds research symbols, never matched as US tickers
        known = (r["cik"] in c_ciks) or any(t.upper() in c_tickers for t in sec_t)
        ismaker = (r["cik"] in maker_ciks) or any(t.upper() in maker_tickers for t in sec_t) or norm(r["name"]) in maker_names
        row["in_universe"] = bool(known)
        row["new_to_engine"] = not known and not ismaker
        out.append(row)
    return out

# ---------------------------------------------------------------- triage
VERDICTS = ("maker", "supplies_input", "buyer", "mention", "unrelated", "unclear")
CONFIRMED = ("maker", "supplies_input")
VERDICT_TEXT = {"maker": "makes it", "supplies_input": "supplies inputs or tools", "buyer": "buys it", "mention": "only mentions it",
                "unrelated": "unrelated", "unclear": "unclear"}

def triage_path(sector, chain):
    return parts_path(sector, chain)[:-len(".json")] + ".triage.json"

def pad_cik(c):
    c = str(c).strip()
    return c.zfill(10) if c.isdigit() and len(c) <= 10 else None

def clean_verdict(r):
    """(record, None) or (None, message) for one verdict record."""
    if not isinstance(r, dict): return None, "not an object"
    nid = r.get("node_id")
    if not isinstance(nid, str) or not nid.strip(): return None, "missing node_id"
    who = f"{nid}/{r.get('name') or r.get('cik')}"
    v = r.get("verdict")
    if v not in VERDICTS: return None, f"{who}: unknown verdict {v!r} (use one of {', '.join(VERDICTS)})"
    cik = None
    if r.get("cik") not in (None, ""):
        cik = pad_cik(r["cik"])
        if not cik: return None, f"{who}: cik {r['cik']!r} is not a number of up to 10 digits"
    name = r.get("name") if isinstance(r.get("name"), str) else ""
    if not cik and not norm(name): return None, f"{who}: needs a cik or a name"
    ev = r.get("evidence")
    if ev is not None:
        if not isinstance(ev, dict): return None, f"{who}: evidence must be an object or null"
        if not isinstance(ev.get("url"), str) or not re.match(r"(?i)^https?://\S+$", ev["url"].strip()):
            return None, f"{who}: evidence url must start with http:// or https://"
        if ev.get("class") not in ("verified", "hypothesis"): return None, f"{who}: evidence class must be verified or hypothesis"
        ev = dict(url=ev["url"].strip(), says=str(ev.get("says") or ""), **{"class": ev["class"]})
    return dict(node_id=nid.strip(), cik=cik, name=name, verdict=v, what=str(r.get("what") or ""), evidence=ev, note=str(r.get("note") or "")), None

def validate_triage(t):
    """(good verdict records, messages about skipped ones). A file that is not a triage file at all raises ValueError."""
    if not isinstance(t, dict) or not isinstance(t.get("verdicts"), list): raise ValueError('a triage file is an object with a "verdicts" list')
    good, bad = [], []
    for i, r in enumerate(t["verdicts"]):
        c, err = clean_verdict(r)
        if err: bad.append(f"record {i}: {err}")
        else: good.append(c)
    return good, bad

def verdict_key(v):
    return (v["node_id"], v["cik"]) if v["cik"] else (v["node_id"], "name:" + norm(v["name"]))

def merge_verdicts(old, new):
    """Old and new valid records; a later record for the same (node_id, cik or name) replaces the earlier one. A new cik record also
    replaces a name-only record of the same company in the same part."""
    out = {verdict_key(v): v for v in old}
    for v in new:
        nm = norm(v["name"])
        if v["cik"]: out.pop((v["node_id"], "name:" + nm), None)
        elif nm:      # a name-only record also replaces an earlier record of the same company that has a cik
            for k in [k for k, o in out.items() if k[0] == v["node_id"] and norm(o["name"]) == nm]: out.pop(k)
        out.pop(verdict_key(v), None)           # re-insert so the order follows the latest write
        out[verdict_key(v)] = v
    return list(out.values())

def load_triage(sector, chain):
    p = triage_path(sector, chain)
    if not os.path.exists(p): return None
    try: return LIC.read_json(p)
    except ValueError as e: raise SystemExit(f"{p} is not valid JSON: {e}")

def save_triage(sector, chain, verdicts, on=None):
    p = triage_path(sector, chain)
    LIC.write_split(p, dict(chain=chain, generated=today(on), verdicts=verdicts), indent=1, ensure_ascii=False)
    return p

TRIAGE_FIELDS = ("triage", "triage_what", "triage_evidence", "triage_note")

def restore_rejected(d):
    """d with every rejected row back among its part's suppliers and every removed company back in companies (nothing else changed)."""
    d = copy.deepcopy(d)
    for p in d["parts"]:
        back = [{k: v for k, v in r.items() if k != "triage_note"} for r in p.pop("rejected", None) or []]
        p["suppliers"] = sorted(p["suppliers"] + back, key=lambda s: (s["source"] != "edgar", -s["hits"], s["name"], s["cik"] or ""))
    d["companies"] += [{k: v for k, v in c.items() if k != "reasons"} for c in d.pop("rejected_companies", None) or []]
    return d

def apply_triage(d, triage):
    """d with the verdicts applied (see the module docstring). triage: the parsed triage file; bad records in it are skipped.
    Safe to call again on its own output, and a changed verdict restores rows an earlier one had rejected."""
    return _apply(d, triage)[0]

def _apply(d, triage):
    d = restore_rejected(d)
    verdicts = {}
    for v in (validate_triage(triage)[0] if triage else []): verdicts[verdict_key(v)] = v
    by_name = {(v["node_id"], "name:" + norm(v["name"])): v for v in verdicts.values() if norm(v["name"])}
    used = set()
    def find(nid, s):
        v = verdicts.get((nid, s["cik"])) if s["cik"] else None
        if v is None:
            v = by_name.get((nid, "name:" + norm(s["name"])))
            if v is not None and v["cik"] and s["cik"]: v = None      # both have a cik and they differ
        if v is not None: used.add(verdict_key(v))
        return v
    rejected_keys = {}
    for p in d["parts"]:
        keep, rej = [], []
        for s in p["suppliers"]:
            v = find(p["node_id"], s)
            s["triage"], s["triage_what"], s["triage_evidence"] = (v["verdict"], v["what"], v["evidence"]) if v else (None, None, None)
            s.pop("triage_note", None)
            if v and v["verdict"] == "unrelated":
                s["triage_note"] = v["note"]; rej.append(s)
                rejected_keys.setdefault(row_key(s), []).append(dict(node_id=p["node_id"], part=p["name"], note=v["note"]))
            else: keep.append(s)
        p["suppliers"] = keep
        if rej: p["rejected"] = rej
        else: p.pop("rejected", None)
    active, seen = {}, set()
    for p in d["parts"]:
        for s in p["suppliers"]: active.setdefault(row_key(s), []).append((p["node_id"], s)); seen.add(row_key(s))
        for s in p.get("rejected", []): seen.add(row_key(s))
    companies, gone = [], []
    for c in d["companies"]:
        rows = active.get(c["key"])
        if c["key"] not in seen:      # no supplier row at all (an odd file): leave the company alone
            c.setdefault("confirmed_parts", []); c.setdefault("triage_counts", {}); companies.append(c); continue
        if not rows:
            gone.append(dict(c, reasons=rejected_keys.get(c["key"], []))); continue
        counts = {}
        for _, s in rows:
            k = s["triage"] or "unchecked"; counts[k] = counts.get(k, 0) + 1
        c["parts"] = sorted({nid for nid, _ in rows})
        c["hits"] = sum(s["hits"] for _, s in rows)
        c["source"] = "edgar" if any(s["source"] == "edgar" for _, s in rows) else "research"
        c.update(_company_ident([s for _, s in rows]))                               # as rows_from_parts does
        c["confirmed_parts"] = sorted({nid for nid, s in rows if s["triage"] in CONFIRMED})
        c["triage_counts"] = dict(sorted(counts.items()))
        companies.append(c)
    companies.sort(key=lambda c: (-len(c["parts"]), -c["hits"], c["name"], c["key"]))
    d["companies"] = companies
    if gone: d["rejected_companies"] = sorted(gone, key=lambda c: (c["name"], c["key"]))
    rows_all = [s for p in d["parts"] for s in p["suppliers"]]
    d["stats"].update(parts_with_edgar_suppliers=sum(any(s["source"] == "edgar" for s in p["suppliers"]) for p in d["parts"]),
                      companies=len(companies), with_tickers=sum(bool(c["tickers"]) for c in companies),
                      triaged=sum(s["triage"] is not None for s in rows_all) + sum(len(p.get("rejected", [])) for p in d["parts"]),
                      makers_confirmed=sum(s["triage"] in CONFIRMED for s in rows_all),
                      rejected=sum(len(p.get("rejected", [])) for p in d["parts"]))
    return d, used

def load_dataset(sector, chain, restore=True):
    p = parts_path(sector, chain)
    if not os.path.exists(p): return None
    d = expand_identity(LIC.read_json(p))
    return restore_rejected(d) if restore else d

# ---------------------------------------------------------------- one SEC status per CIK on disk
ROW_KEYS = ("suppliers", "rejected", "buyers")
SHARED_STATUS = ("listing_status", "reporting_status", "securities")
# R5 F25: fields of the SEC facts no page or report reads, left out of the written dataset (the acceptance time and the
# ticker file's URL of a status, a class's registered title): the status, its filing (form, accession, date, url) and each
# class's ticker, exchange, listing, type and source stay
SLIM_STATUS = ("knowable_at", "listing_url")
SLIM_SECURITY = ("title",)

def _row_cik(r): return str(r.get("cik") or "").lstrip("0") if isinstance(r, dict) else ""

def _company_status(d):
    """{cik digits: {listing_status, reporting_status}} of the dataset's companies and removed companies (first of a CIK)."""
    out = {}
    for c in list(d.get("companies") or []) + list(d.get("rejected_companies") or []):
        k = _row_cik(c)
        if k and k not in out: out[k] = {f: c[f] for f in SHARED_STATUS if c.get(f) not in (None, {})}
    return out

def _slim(v, f):
    """A status or securities value without the fields no page reads (SLIM_STATUS, SLIM_SECURITY)."""
    if f == "securities" and isinstance(v, list):
        return [{k: x for k, x in s.items() if k not in SLIM_SECURITY} if isinstance(s, dict) else s for s in v]
    if isinstance(v, dict):
        out = {k: x for k, x in v.items() if k not in SLIM_STATUS}
        if isinstance(out.get("latest_periodic"), dict): out["latest_periodic"] = {k: x for k, x in out["latest_periodic"].items() if k not in SLIM_STATUS}
        return out
    return v

def slim_identity(d):
    """A copy of dataset d with every listing_status, reporting_status and securities value of its rows, companies and
    identities slimmed (_slim)."""
    sl = lambda r: {k: (_slim(v, k) if k in SHARED_STATUS else v) for k, v in r.items()} if isinstance(r, dict) else r
    out = dict(d)
    for key in ("companies", "rejected_companies"):
        if key in d: out[key] = [sl(c) for c in d.get(key) or []]
    out["parts"] = [dict(p, **{key: [sl(r) for r in p.get(key) or []] for key in ROW_KEYS if key in p}) for p in d.get("parts") or []]
    if isinstance(d.get("identities"), dict): out["identities"] = {k: sl(v) for k, v in d["identities"].items()}
    return out

def compact_identity(d):
    """A copy of dataset d as it is written. A part row's listing_status, reporting_status and securities are the SEC facts
    of its CIK, the same on every supplier, rejected and buyer row of a company and on the company itself, so they are
    written once: taken from the dataset company of the CIK, or, when that has none or another, from d["identities"] ({cik
    digits: {listing_status, reporting_status, securities}}: a buyer's that is no dataset company is kept there, R5 F4). A
    row gives the field only when it differs, and null when it had none. The fields no page reads are left out
    (slim_identity, R5 F25). expand_identity puts the shared fields back (load_dataset; web/lib/data.ts getPartsDatasets)."""
    d = slim_identity(d)
    ids = {}
    for p in d.get("parts") or []:
        for key in ROW_KEYS:
            for r in p.get(key) or []:
                k = _row_cik(r)
                if not k: continue
                ent = ids.setdefault(k, {})
                for f in SHARED_STATUS:
                    if f not in ent and r.get(f) not in (None, {}): ent[f] = r[f]
    ids = {k: v for k, v in ids.items() if v}
    if not ids: return d
    comp = _company_status(d)
    out = dict(d, parts=[])
    for p in d.get("parts") or []:
        q = dict(p)
        for key in ROW_KEYS:
            if key not in p: continue
            rows = []
            for r in p.get(key) or []:
                ent = ids.get(_row_cik(r))
                if ent:
                    r = dict(r)
                    for f, v in ent.items():
                        if f not in r: r[f] = None
                        elif r[f] == v: del r[f]
                rows.append(r)
            q[key] = rows
        out["parts"].append(q)
    store = {k: {f: v for f, v in ent.items() if comp.get(k, {}).get(f) != v} for k, ent in ids.items()}
    out["identities"] = {k: store[k] for k in sorted(store, key=lambda x: (len(x), x)) if store[k]}
    return out

def expand_identity(d):
    """d with each part row's listing_status and reporting_status back where the row omits them (from d["identities"], else
    the dataset company of its CIK), and without the identities map: compact_identity's inverse. A dataset written
    without the map is returned as it is."""
    if not isinstance((d or {}).get("identities"), dict): return d
    ids, comp = d["identities"], _company_status(d)
    out = {k: v for k, v in d.items() if k != "identities"}
    out["parts"] = []
    for p in d.get("parts") or []:
        q = dict(p)
        for key in ROW_KEYS:
            if key not in p: continue
            rows = []
            for r in p.get(key) or []:
                k = _row_cik(r)
                ent = dict(comp.get(k) or {}, **(ids.get(k) or {})) if k else None
                if ent and isinstance(r, dict) and any(f not in r for f in ent):
                    r = dict(r, **{f: copy.deepcopy(v) for f, v in ent.items() if f not in r})
                rows.append(r)
            q[key] = rows
        out["parts"].append(q)
    return out

def triage_command(sector, chain, path, on=None):
    """Validate the file, merge it into the chain's triage file, re-apply to the existing dataset (no SEC search), write. Returns a summary."""
    try: new = LIC.read_json(path)
    except (OSError, ValueError) as e: raise SystemExit(f"cannot read {path}: {e}")
    try: good, bad = validate_triage(new)
    except ValueError as e: raise SystemExit(f"{path}: {e}")
    old = load_triage(sector, chain)
    try: old_good = validate_triage(old)[0] if old else []
    except ValueError as e: raise SystemExit(f"{triage_path(sector, chain)}: {e}")
    merged = merge_verdicts(old_good, good)
    tp = save_triage(sector, chain, merged, on)
    d0 = load_dataset(sector, chain, restore=False)
    s = dict(file=tp, verdicts_in_file=len(good), bad_records=bad, verdict_counts={v: sum(g["verdict"] == v for g in good) for v in VERDICTS if any(g["verdict"] == v for g in good)},
             verdicts_total=len(merged), dataset=d0 is not None)
    if d0 is None: return s
    d, used = _apply(d0, dict(verdicts=merged))
    before = len(d0.get("rejected_companies", []))
    write(d, apply=False)
    s.update(rows_rejected=d["stats"]["rejected"], companies_removed=len(d.get("rejected_companies", [])), companies_removed_now=len(d.get("rejected_companies", [])) - before,
             verdicts_without_row=len(merged) - len(used), stats=d["stats"])
    return s

# ---------------------------------------------------------------- output
def parts_path(sector, chain):
    d = os.path.join(config.sector_dir(sector), "parts"); os.makedirs(d, exist_ok=True)
    return os.path.join(d, f"{chain}.json")

def report_path(chain):
    d = os.path.join(config.ROOT, "research", "parts"); os.makedirs(d, exist_ok=True)
    return os.path.join(d, f"{chain}.md")

def money(x):
    if x is None: return "n/a"
    for u, d in (("B", 1e9), ("M", 1e6)):
        if abs(x) >= d: return f"${x/d:,.1f}{u}"
    return f"${x:,.0f}"

def shown_listings(x):
    """The symbols a row or company shows (D1): SEC's tickers for its CIK as bare tickers, then its other listings as
    EXCHANGE:SYMBOL (a US listing that repeats one of those tickers is left out). A row without a CIK shows no bare symbol:
    its research symbols appear only as listings. A row written before listings existed shows its symbols with its exchange
    (none without a usable exchange). A ticker that is not the row's equity line carries its type (identity.ticker_labels:
    "GOOGM (preferred)", "METCI (debt)", "KYOCF (ADS; delisted)"); a row with no security types shows it bare."""
    t = [str(v).upper() for v in x.get("tickers") or []] if x.get("cik") else []
    lst = x.get("listings")
    if lst is None:
        ex = x.get("exchange")
        lst = [] if x.get("cik") or not ex or ID.placeholder_exchange(ex) else [v if ":" in v else f"{ex}:{v}" for v in x.get("tickers") or []]
    out = ID.ticker_labels(x, t)          # each SEC ticker with its type when it is not the equity line ("CODI-PB (preferred)")
    for l in lst:
        ex, _, sym = str(l).rpartition(":")
        if ex and ID.us_exchange(ex) and ID.sec_symbol(sym) in t: continue
        if l not in out: out.append(l)
    return out

IDENTITY_FIELDS = ("securities", "equity_ticker", "equity_reason", "listing_status", "reporting_status")

def with_company_identity(x, by_cik):
    """x with the SEC identity fields (securities, equity_ticker, equity_reason, listing_status, reporting_status) it lacks
    taken from the dataset company of the same CIK (by_cik: {cik digits: company}), as the site's node pages do
    (web/lib/companies.ts withCompanyIdentity): a part's supplier and buyer rows carry no securities, so without this their
    preferred, debt and unknown-type lines would read bare ("CODI, CODI-PB, ..." instead of "CODI, CODI-PB (preferred), ...")."""
    k = str(x.get("cik") or "").lstrip("0")
    c = by_cik.get(k) if k else None
    if not c: return x
    out = dict(x)
    for f in IDENTITY_FIELDS:
        if out.get(f) in (None, [], {}) and c.get(f) not in (None, [], {}): out[f] = c[f]
    return out

def tk(x, none="no ticker"):
    """A row's tickers for the report (shown_listings), then "parent <listing>" for a subsidiary or acquired company, then,
    for a row that is not an investable equity, its reporting and equity facts side by side ("reporting: terminated
    2025-02-03 (15-12G ...); equity: delisted 2025-01-23 (25-NSE ...)", "equity: MKAR (proposed; ...)", with a successor
    note), then "formerly <symbols>". A row with a live home listing (TSE:6971) keeps it, and the SEC facts read as a
    coverage reason instead ("no current SEC reports (...); US ADR delisted 2018-06-15, Form 25 ..."; ID.coverage_note). A row
    with no CIK whose research symbols and venues cannot be paired shows "KMR (listings unpaired: LSE / EURONEXT DUBLIN)"
    (unpaired_listing), never "no ticker"."""
    if x.get("listing") and not x.get("cik"): return x["listing"]     # R6: a buyer's or SPAC's listing, shown only as the relation,
    #                                                                     or "listing not verified (research names TSE)"
    ls = x.get("listing_status") or {}
    shown = shown_listings(x)
    own, parent = ID.own_listings(x)               # an ADS issuer's home listings are its own (Sinopec Shanghai), never "parent"
    shown += [l for l in own if l not in shown and ":" in l and not ID.us_exchange(l.rsplit(":", 1)[0])]
    if not shown and unpaired_listing(x): shown = [unpaired_listing(x)]   # "KMR (listings unpaired: LSE / EURONEXT DUBLIN)"
    out = [", ".join(shown)]
    if parent: out.append(f"parent {R.parent_text(parent)}")       # "parent CENER (listings unpaired: Euronext Brussels / Athens)"
    if ID.eligibility_of(x) and ID.home_listings(shown):
        out.append(ID.coverage_note(x.get("reporting_status"), ls, x.get("equity_reason")))
    elif ID.eligibility_of(x): out.append(ID.identity_note(x.get("reporting_status"), ls, x.get("equity_reason")))
    elif ls.get("note"): out.append(ls["note"])
    named = {ls.get("former_ticker")} if ID.eligibility_of(x) else set()       # already in the note as "former ticker X"
    former = [t for t in x.get("former_tickers") or [] if t not in named]
    # a former ticker its SEC lines type reads with its type ("formerly CPTNW (warrant; delisted)"); one they do not list,
    # on a row that carries types, reads "type unknown" (R5 F4: never a bare warrant)
    if former: out.append("formerly " + ", ".join(ID.ticker_labels(dict(x, equity_ticker=None), former)))
    return "; ".join(v for v in out if v) or none

def report(d):
    L = [f"# {d['title']}: who supplies each part (from SEC filings)", "",
         f"Built {d['generated']} from SEC EDGAR filings made {d['window'][0]} to {d['window'][1]}. A filer is listed when its reports "
         "use the part's name near wording such as \"we manufacture\" or \"we supply\". \"Hits\" counts matching filings: more hits "
         "means the company talks about the part more often, not that it is bigger. Companies marked [research] come from our own "
         "research, which also covers firms that do not file with the SEC. Companies that only say they buy the part are listed "
         "separately as buyers.", ""]
    s = d["stats"]
    by = {str(c.get("cik") or "").lstrip("0"): c for c in d.get("companies") or [] if c.get("cik")}
    tkc = lambda x, none="no ticker": tk(with_company_identity(x, by), none)   # each row typed from its company's SEC lines
    L += [f"{s['parts']} parts searched, {s['parts_with_edgar_suppliers']} with at least one SEC filer, {s['companies']} companies, "
          f"{s['with_tickers']} with a ticker.", ""]
    for p in d["parts"]:
        L += [f"## {p['name']}", ""]
        if p.get("explain"): L += [p["explain"], ""]
        if not p["suppliers"]: L += ["No suppliers found.", ""]
        for x in p["suppliers"]:
            tag = "[research]" if x["source"] == "research" else f"{x['hits']} hits"
            vt = VERDICT_TEXT.get(x.get("triage")) if x.get("triage") else ("not checked yet" if x["source"] == "edgar" else None)
            cov = coverage_of(d, x)
            L.append(f"- {x['name']} ({tkc(x)}{'; ' + cov if cov else ''}) {tag}" + (", also in our research" if x["source"] == "edgar" and x["also_research_maker"] else "")
                     + (f", {x['form']} filed {x['filed']}" if x.get("form") else "") + (f" [{vt}]" if vt else "")
                     + (" [weak match]" if x["source"] == "edgar" and x.get("quote_ok") is False and not x.get("triage") else ""))
            if x.get("triage_what"): L.append(f"  Checked: {x['triage_what']}")
            if x.get("quote"): L.append(f"  > {x['quote']}")
            if x.get("doc_url") and x["source"] == "edgar": L.append(f"  {x['doc_url']}")
        if p["buyers"]:
            L += ["", "Buyers (they say they purchase it): " + "; ".join(f"{b['name']} ({tkc(b)})" for b in p["buyers"][:8])]
        L.append("")
    L += ["## Companies ranked by number of parts supplied, then size", ""]
    L += ["| Company | Ticker | Parts | Confirmed parts | Hits | Revenue | Market cap | New to engine |", "|---|---|---|---|---|---|---|---|"]
    for c in sorted(d["companies"], key=lambda c: (-len(c["parts"]), -(c["revenue_usd"] or 0), c["name"])):
        cov = coverage_of(d, c)            # R6: the coverage reason in the table row too, not only in the list lines
        L.append(f"| {c['name']} | {tk(c, '-')}{'; ' + cov if cov else ''} | {len(c['parts'])} | {len(c.get('confirmed_parts') or [])} | {c['hits']} | {money(c['revenue_usd'])} | "
                 f"{money(c['market_cap_usd'])} | {'yes' if c['new_to_engine'] else 'no'} |")
    rej = [(p["name"], r) for p in d["parts"] for r in p.get("rejected", [])]
    if rej:
        L += ["", "## Judged unrelated", "", f"{len(rej)} filings used the part's words with another meaning and are left out above:", ""]
        L += [f"- {r['name']}, {pn}: {r.get('triage_note') or 'no note'}" for pn, r in rej]
    return "\n".join(L) + "\n"

def with_triage(d):
    """d with the chain's triage file applied, when there is one."""
    t = load_triage(d["sector"], d["chain"])
    return apply_triage(d, t) if t else d

_EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")

def redact_emails(x):
    """Replace email addresses in every string (SEC quotes sometimes carry a person's contact address)."""
    if isinstance(x, str): return _EMAIL.sub("[email removed]", x)
    if isinstance(x, list): return [redact_emails(v) for v in x]
    if isinstance(x, dict): return {k: redact_emails(v) for k, v in x.items()}
    return x

def trim_quotes(d):
    """Apply trim_quote to every supplier, rejected and buyer row of a dataset (in place)."""
    for p in d.get("parts") or []:
        for key in ("suppliers", "rejected", "buyers"):
            for r in p.get(key) or []:
                if isinstance(r, dict) and isinstance(r.get("quote"), str): r["quote"] = trim_quote(r["quote"], r.get("phrase"))
    for c in d.get("companies") or []:
        if isinstance(c, dict) and isinstance(c.get("quote"), str): c["quote"] = trim_quote(c["quote"])
    return d

def write(d, apply=True):
    if apply: d = with_triage(d)
    d = redact_emails(trim_quotes(d))
    p = parts_path(d["sector"], d["chain"])
    LIC.write_split(p, compact_identity(d), indent=1, ensure_ascii=False)
    r = report_path(d["chain"])
    LIC.write_text_split(r, report(d), report(LIC.public_copy(d)))     # the tracked report: from the tracked copy
    return p, r

def list_parts():
    out = []
    base = os.path.join(config.ROOT, "sectors")
    for s in sorted(os.listdir(base)) if os.path.isdir(base) else []:
        pd = os.path.join(base, s, "parts")
        if not os.path.isdir(pd): continue
        for fn in sorted(os.listdir(pd)):
            if fn.endswith(".json") and not fn.endswith(".triage.json"):
                d = LIC.read_json(os.path.join(pd, fn))
                st = d.get("stats", {})
                out.append(f"{s}/{d.get('chain', fn[:-5])}  generated {d.get('generated')}  {st.get('parts')} parts "
                           f"({st.get('parts_with_edgar_suppliers')} with SEC filers), {st.get('companies')} companies, {st.get('with_tickers')} with tickers")
    return out

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sp = ap.add_subparsers(dest="cmd", required=True)
    b = sp.add_parser("build"); b.add_argument("sector"); b.add_argument("chain")
    b.add_argument("--nodes", default=""); b.add_argument("--phrases", type=int, default=3); b.add_argument("--top", type=int, default=15)
    b.add_argument("--years", type=float, default=3.0); b.add_argument("--no-profiles", action="store_true")
    b.add_argument("--merge", action="store_true", help="rebuild only --nodes, keep every other part, recompute companies from all parts")
    b.add_argument("--missing", action="store_true", help="rebuild only non-terminal parts on the chain that are not in the dataset yet (merged)")
    t = sp.add_parser("triage", help="merge a verdict file into the chain's triage file and re-apply it (no SEC search)")
    t.add_argument("sector"); t.add_argument("chain"); t.add_argument("file")
    i = sp.add_parser("identity", help="re-read every row's SEC identity (tickers, former tickers, listing status); no full-text search")
    i.add_argument("sector"); i.add_argument("chain")
    sp.add_parser("list")
    a = ap.parse_args(argv)
    if a.cmd == "list":
        print("\n".join(list_parts()) or "no parts datasets yet"); return
    if a.cmd == "identity":
        d0 = load_dataset(a.sector, a.chain, restore=False)
        if d0 is None: raise SystemExit(f"no dataset for {a.sector}/{a.chain}")
        d = refresh_identity(d0, chain=R.load(a.sector, a.chain), triage=load_triage(a.sector, a.chain))
        p, r = write(d, apply=False)
        print(f"wrote {p} and {r}: {d['stats']['with_tickers']} of {d['stats']['companies']} companies with an SEC ticker"); return
    if a.cmd == "triage":
        s = triage_command(a.sector, a.chain, a.file)
        print(f"merged {s['verdicts_in_file']} verdicts from {a.file} into {s['file']} ({s['verdicts_total']} in all)")
        print("verdicts in this file: " + (", ".join(f"{k} {v}" for k, v in s["verdict_counts"].items()) or "none"))
        for m in s["bad_records"]: print(f"  skipped bad record, {m}")
        print(f"{len(s['bad_records'])} bad records skipped")
        if not s["dataset"]: print(f"no dataset for {a.sector}/{a.chain} yet: build it and the verdicts will be applied"); return
        print(f"rows judged unrelated: {s['rows_rejected']}; companies removed: {s['companies_removed']} ({s['companies_removed_now']} newly); "
              f"verdicts matching no row: {s['verdicts_without_row']}")
        print(f"stats: {s['stats']}"); return
    d = build(a.sector, a.chain, [x for x in a.nodes.split(",") if x], a.phrases, a.top, a.years, not a.no_profiles, merge=a.merge, missing=a.missing)
    d = with_triage(d)
    p, r = write(d, apply=False)
    print(f"wrote {p} and {r}: {d['stats']}")

if __name__ == "__main__":
    main()
