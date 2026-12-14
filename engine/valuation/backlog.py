"""Backlog screen: listed suppliers of the parts in our supply-chain maps whose order backlog is growing.

A starting point for finding possibly undervalued companies, not a recommendation. Research output, not investment advice.

Two steps:
  import  merge backlog extraction results (the backlog-extract workflow's JSON) into research/backlog/records.json.
          A company's record is replaced when it is imported again; the checker's trend and yoy_growth replace the
          extractor's when a check exists.
  build   join the records to the confirmed suppliers in the chains (engine.discovery.quality levels filing and company),
          add SEC fundamentals (revenue, margins, cash flow, dilution, public float) and market cap where a quote exists,
          screen each company, and write sectors/datacenter/site/backlog.json and research/backlog.md.

Listing identity (engine.ingestion.sec.identity): a company is its SEC CIK. Its tickers are only the ones SEC's
company_tickers_exchange.json gives that CIK; any other listing is written EXCHANGE:SYMBOL and is never a quote key; a
subsidiary shows its parent's listing as parent_listing; research symbols SEC does not give the CIK go to
ticker_conflicts. Three identity facts are kept apart: reporting_status (SEC periodic reporting), listing_status (the
equity class's listing; securities has every class with its listing and security type) and equity_ticker. A quote is asked
only for equity_ticker (the exchange-listed, else OTC, line a cover page types common, ordinary, ADS or LP units); a debt,
preferred, warrant, right, unit or unknown-type line is never priced. The screen fails a company first with its explicit
eligibility reasons (identity.eligibility): NOT_REPORTING, REPORTS_NOT_CURRENT, EQUITY_DELISTED, EQUITY_PENDING,
EQUITY_UNRESOLVED, EQUITY_NOT_LISTED, each naming the SEC filing; then for a latest 10-K or 10-Q (20-F or 40-F) in the
company facts that is more than 15 months old (REPORTS_NOT_CURRENT).
Share dilution: engine.scoring.score.share_dilution (cover-page shares outstanding, pairs 330 to 400 days apart, no
weighted-average fallback), shown to one decimal with both counts, dates and accessions.

Evidence classes stay separate: backlog figures are "verified" (read from a filing), ratios and growth are "calculated",
guidance is "management_projection". Every unknown is None; nothing is estimated in its place.
Licensing: market cap and anything computed from it follow engine.ingestion.market_data.licensing (tagged "licensed",
dropped from the tracked file, kept in private/ with --private). Quote-site or typed market caps belong in
private/research/market_data/quotes.csv (read first, marked licensed); a public research/market_data/quotes.csv is not licensed.

Usage:
  python -m engine.valuation.backlog import <workflow-output.json> [more.json ...]
  python -m engine.valuation.backlog build [--private] [--provider csv|tiingo]
"""
import argparse, datetime, json, os, re, sys
from engine import config
from engine.ingestion.market_data import get as get_provider, licensing
from engine.ingestion.sec import identity as ID
from engine.valuation import fundamentals as F, metrics as M
from engine.scoring.score import share_dilution

SITE_SECTOR = "datacenter"
CRITERIA = dict(min_growth=0.15,          # backlog growth over about a year, from the checked extraction
                min_cover=0.5,            # backlog / TTM revenue, or the next-12-month share of it / TTM revenue
                max_shares_yoy=0.10,      # more new shares than this over a year is dilution
                jump_growth=2.0,          # growth above this (tripled or more) is suspected to be a data error or a deal
                stale_days=274,           # about 9 months: an older backlog date is stale
                float_stale_days=456,     # about 15 months: an older public float is not compared with a current backlog
                filings_stale_days=456,   # about 15 months: no 10-K or 10-Q (20-F, 40-F) filed since then fails the screen
                pair_days=(330, 400),     # a prior figure this many days before the headline counts as a year-on-year pair
                growth_tol=0.05)          # stated growth this far from the headline's own growth is a mismatch
NOTE_LEAD = "Research output, not investment advice."
NOTE = ("A starting point for further work: backlog is a company's own disclosure, extracted from SEC filings; a second pass "
        "checks some of the records (see the counts). A growing backlog does not make a company undervalued.")
# headline preference when dates tie: lower is better
MEASURE_RANK = dict(firm_backlog=0, funded_backlog=0, total_backlog=0, backlog=1, rpo=2, orders_on_hand=3, unfilled_orders=3)
FLAG_RISKS = ("acquisition_driven", "services_heavy", "cancellable", "customer_concentration", "going_concern")
CONFIRMED = ("filing", "company")
SHARE_KEYS = ("shares_from", "shares_from_date", "shares_from_accn", "shares_to", "shares_to_date", "shares_to_accn")

def records_path(): return os.path.join(config.ROOT, "research", "backlog", "records.json")
def site_path(): return os.path.join(config.sector_dir(SITE_SECTOR), "site", "backlog.json")
def report_path(): return os.path.join(config.ROOT, "research", "backlog.md")

def _cik(v):
    """A CIK as a plain digit string without leading zeros, or None."""
    try: return str(int(str(v).strip()))
    except (TypeError, ValueError): return None

def _date(s):
    try: return datetime.date.fromisoformat(str(s)[:10])
    except (TypeError, ValueError): return None

# ---------------------------------------------------------------- import
def company_record(c, check=None):
    """One record for records.json from an extractor company and its check (or None). The checker's trend and
    yoy_growth replace the extractor's; with no check the status is "unchecked"."""
    r = dict(cik=_cik(c.get("cik")) or str(c.get("cik")), name=c.get("name"), disclosed=c.get("disclosed"), trend=c.get("trend"),
             yoy_growth=c.get("yoy_growth"), yoy_basis=c.get("yoy_basis"), measures=c.get("measures") or [],
             book_to_bill=c.get("book_to_bill") or [], part_segment=c.get("part_segment"),
             part_segment_backlog=c.get("part_segment_backlog"), capacity_signals=c.get("capacity_signals") or [],
             risks=c.get("risks") or [], guidance=c.get("guidance") or [], summary=c.get("summary"), problems=c.get("problems"))
    if check:
        r["trend"], r["yoy_growth"] = check.get("trend"), check.get("yoy_growth")
        r["check"] = dict(status=check.get("status"), reason=check.get("reason"), corrections=check.get("corrections") or [],
                          missed=check.get("missed") or None)
    else:
        r["check"] = dict(status="unchecked", reason="no check ran", corrections=[], missed=None)
    return r

def import_run(run):
    """Records from one workflow output: {"batches": [{"extract": {"companies": [...]}, "check": {"checks": [...]}|null}]}."""
    out = []
    for b in run.get("batches") or []:
        checks = {_cik(k.get("cik")): k for k in ((b.get("check") or {}).get("checks") or [])}
        for c in (b.get("extract") or {}).get("companies") or []:
            out.append(company_record(c, checks.get(_cik(c.get("cik")))))
    return out

def load_records(path=None):
    p = path or records_path()
    if not os.path.exists(p): return dict(date=None, runs=[], companies=[])
    return licensing.read_json(p)          # the private/ copy when there is one (free text with market figures is withheld in the tracked file)

def import_files(files, path=None, today=None):
    """Merge run files into the records file: a company imported again replaces its old record, others are kept."""
    path = path or records_path()
    d = load_records(path)
    by = {_cik(c["cik"]): c for c in d["companies"]}
    runs = list(d.get("runs") or [])
    for f in files:
        with open(f) as fh: run = json.load(fh)
        for r in import_run(run): by[_cik(r["cik"])] = r
        if os.path.basename(f) not in runs: runs.append(os.path.basename(f))
    d = dict(date=(today or datetime.date.today()).isoformat(), runs=runs, companies=sorted(by.values(), key=lambda c: int(c["cik"]) if c["cik"].isdigit() else 0))
    licensing.write_split(path, d, indent=1)
    return d

# ---------------------------------------------------------------- confirmed suppliers
def _family(ex):
    """The key two listings share when they are the same venue: "US" for any US exchange, else the exchange in upper case."""
    return "US" if ID.us_exchange(ex) else " ".join((ex or "").upper().split())

def _add_listing(e, ex, sym):
    """Add EXCHANGE:SYMBOL to e["listings"] unless the same venue family already lists the same symbol."""
    key = lambda x, s: (_family(x), (s if ID.us_exchange(x) else ID.home_symbol(s)).upper())
    if not any(key(*x.split(":", 1)) == key(ex, sym) for x in e["listings"]):
        e["listings"].append(f"{ex}:{sym if ID.us_exchange(ex) else ID.home_symbol(sym)}")

def _add_conflict(e, sym, ex, owner, note):
    if any(x["symbol"] == sym for x in e["ticker_conflicts"]): return
    e["ticker_conflicts"].append(dict(symbol=sym, exchange=ex, sec_owner_cik=owner and owner["cik"], sec_owner_name=owner and owner["name"], note=note))

_PARENT_LISTING = re.compile(r"\(\s*([^():]+?)\s*:\s*([A-Za-z0-9.\-]+)\s*\)")
# a research symbol marked as another company's ("UUUU (buyer)", "ACX (parent)", "MKAR (proposed)")
_OTHERS_MARK = re.compile(r"\((?:parent|buyer|acquirer|owner|proposed)\b[^)]*\)", re.I)
def own_issuer(m, cik, ident):
    """True when a maker the research calls a subsidiary (or acquired) carries its own CIK, not a parent's: SEC's name for the
    CIK is the research name, or starts with it, once legal forms are left out (identity.name_key): "Sinopec Shanghai
    Petrochemical" is SINOPEC SHANGHAI PETROCHEMICAL CO LTD, CIK 908732, so its SSE and HKEX listings are its own;
    "Hitachi Energy" is not HITACHI LTD and "ASML HMI (ASML Holding)" is not ASML HOLDING NV."""
    if not cik: return False
    try: sec = ID.name_key(ident.identity(cik).get("name") or "")
    except Exception: return False
    mine = ID.name_key(re.sub(r"\([^)]*\)", " ", str(m.get("name") or "")))
    return bool(mine and sec) and (sec == mine or sec.startswith(mine + " "))

def _blank_check(name):
    """True for SEC's name of a blank-check company (recursive.BLANK_CHECK: "... Acquisition Corp")."""
    from engine.discovery.recursive import BLANK_CHECK
    return bool(BLANK_CHECK.search(str(name or "")))

def _line_type(ident, cik, sym):
    """The type of one SEC line of a CIK as its label says it ("type unknown" when no cover page or Form 25 types it)."""
    try: rec = ident.record(cik) or {}
    except Exception: rec = {}
    t = next((x.get("security_type") for x in rec.get("securities") or [] if str(x.get("ticker") or "").upper() == ID.sec_symbol(sym)), None)
    return ID.TYPE_WORDS.get(t or "unknown") or "type unknown"

def merge_identity(e, m, cik, ident):
    """Add a maker's research listings to a supplier entry e, checked against SEC (see confirmed_suppliers). A US symbol SEC
    gives the CIK is listed on the exchange SEC shows for it (identity.cover_exchange: NYSE American, not the ticker file's
    NYSE). One symbol the research names on several venues ("UUUU" on "NYSE American / TSX") cannot be paired by position
    and is not repeated on the other venues (Energy Fuels trades as EFR on the TSX, Magna as MG, POET as PTK, Sibanye as
    SSW on the JSE): those venues go to e["other_venues"] ("TSX"), listed with no symbol, unless the row names them with
    one ("TSX:EFR"). Venues of one non-US exchange family share a namespace, so one symbol on them is that symbol
    ("IFX" on "XETRA/Frankfurt" is XETRA:IFX). A symbol the research marks another company's ("UUUU (buyer)") is never the maker's listing: it goes
    to e["related_listings"]; so does a blank-check company's line (a SPAC the maker is merging with), with its type."""
    pairs = ID.research_listings(m.get("ticker"), m.get("exchange"), m.get("listing"))
    # a subsidiary, or a company another one acquired: any listing it names is its parent's, unless the CIK is its own
    sub = str(m.get("status") or "").strip().lower() in ("subsidiary", "acquired") and not own_issuer(m, cik, ident)
    if sub and not pairs:
        pl = str(m.get("parent_listing") or "")
        hit = re.fullmatch(r"\s*([^():]+?)\s*:\s*([A-Za-z0-9.\-]+)\s*", pl) or _PARENT_LISTING.search(str(m.get("parent") or ""))
        if hit: pairs = [(hit.group(1), hit.group(2).upper())]
    idn = ident.identity(cik)
    own, ex_of = idn["tickers"], dict(zip(idn["tickers"], idn["exchanges"]))
    venues = [v for v in ID._split(re.sub(r"\([^)]*\)", " ", str(m.get("exchange") or ""))) if not ID.placeholder_exchange(v)]
    marked = bool(_OTHERS_MARK.search(str(m.get("ticker") or "")))
    def sec_exchange(o, sym):
        """The exchange SEC shows for a US symbol of CIK o (the cover page's market: identity.cover_exchange)."""
        if o.get("cik") == cik: return ex_of.get(ID.sec_symbol(sym)) or o.get("exchange")
        try:
            x = ident.identity(o["cik"])
            return dict(zip(x["tickers"], x["exchanges"])).get(ID.sec_symbol(sym)) or o.get("exchange")
        except Exception: return o.get("exchange")
    # venues of one non-US exchange family share one namespace: "IFX" on "XETRA/Frankfurt" is XETRA:IFX
    fams = {ID.exchange_families(v) for v in venues}
    one_home = venues[0] if venues and len(fams) == 1 and all(fams) and not any(ID.us_exchange(v) or ID.otc_venue(v) for v in venues) else None
    for ex, sym in pairs:
        if ex is None and one_home: ex = one_home
        if ex is None and ID.symbol_families(sym):
            # a quote-site suffix names the venue (R5 F2: "2330.TW" on "TWSE / NYSE" is TWSE:2330; the NYSE line is SEC's TSM)
            hit = [v for v in venues if ID.exchange_families(v) & ID.symbol_families(sym)]
            if len(hit) == 1: ex = hit[0]
        us = ex is None or ID.us_exchange(ex)
        owner = ident.owner(sym) if us else None          # a foreign symbol is not compared with SEC's US ticker table
        if owner and owner["cik"] == cik:                   # SEC gives this ticker to the company itself
            if owner.get("pending"): continue               # a pending CIK's proposed symbol is no listing (its status says it)
            if marked and not sub:                          # "UUUU (buyer)": the buyer's line, not the maker's
                rl = f"{sec_exchange(owner, sym) or ex or 'US'}:{ID.sec_symbol(sym)}"
                if rl not in e.setdefault("related_listings", []): e["related_listings"].append(rl)
                continue
            _add_listing(e, sec_exchange(owner, sym) or ex or "US", ID.sec_symbol(sym))
            if ex is None and len(venues) > 1 and not sub:
                # the research's other venues for the same issuer, no symbol recorded for them
                named = {_family(x.split(":", 1)[0]) for x in e["listings"]}
                for v in venues:
                    if ID.us_exchange(v) or ID.otc_venue(v) or not ID.exchange_families(v) or _family(v) in named: continue
                    if v not in e.setdefault("other_venues", []): e["other_venues"].append(v)
            continue
        if owner and us and _blank_check(owner.get("name")):
            # a blank-check company's (SPAC's) line before its merger closes is a related party's, never the maker's listing:
            # kept apart with its type ("Nasdaq:HCAC (SPAC; type unknown)" for REEcycle, R5 F5)
            rl = f"{sec_exchange(owner, sym) or ex or 'US'}:{ID.sec_symbol(sym)} (SPAC; {_line_type(ident, owner['cik'], sym)})"
            if rl not in e.setdefault("related_listings", []): e["related_listings"].append(rl)
            # the symbol is still left out of the maker's own lines: noted for research/identity/conflicts.md as before
            lst = (f"SEC lists {', '.join(own)} for this CIK" if own else "SEC lists no ticker for this CIK") if cik else "no CIK is resolved for this maker"
            _add_conflict(e, sym, ex, owner, f"SEC's ticker file gives {ID.sec_symbol(sym)} to CIK {owner['cik']} ({owner['name']}), not to this company; {lst}")
            continue
        if sub:                                             # the parent's listing: never the subsidiary's ticker
            # a US parent listing names the exchange SEC shows for the symbol ("NYSE:LIN" in the research reads Nasdaq:LIN:
            # SEC lists LIN, Linde plc, on Nasdaq); a non-US one is the research's
            if ex and us and owner and owner.get("exchange"): ex = sec_exchange(owner, sym)
            pl = (f"{ex}:{ID.sec_symbol(sym) if ID.us_exchange(ex) else ID.home_symbol(sym)}" if ex
                  else (f"{owner['exchange'] or 'US'}:{ID.sec_symbol(sym)}" if owner else None))
            if pl is None and len(pairs) == 1 and len(venues) > 1 and all(ID.exchange_families(v) and not ID.us_exchange(v)
                                                                         and not ID.otc_venue(v) for v in venues):
                # R6: one symbol on several venues outside the US that cannot be paired (CENER on "Euronext Brussels,
                # Athens"): the parent listing names them all, as a parent field does ("Euronext Brussels/Athens:CENER";
                # recursive.parent_text reads it "CENER (listings unpaired: Euronext Brussels / Athens)")
                pl = f"{'/'.join(venues)}:{ID.home_symbol(sym)}"
            if pl:
                cur = [x for x in (e["parent_listing"] or "").split(" / ") if x]
                if pl not in cur: e["parent_listing"] = " / ".join(cur + [pl])
            else:
                _add_conflict(e, sym, ex, None, f"a subsidiary's research symbol {sym} with no exchange stated, not in SEC's ticker file")
            continue
        if not us:
            _add_listing(e, ex, sym); continue
        lst = (f"SEC lists {', '.join(own)} for this CIK" if own else "SEC lists no ticker for this CIK") if cik else "no CIK is resolved for this maker"
        if owner:
            _add_conflict(e, sym, ex, owner, f"SEC's ticker file gives {ID.sec_symbol(sym)} to CIK {owner['cik']} ({owner['name']}), not to this company; {lst}")
        else:
            _add_conflict(e, sym, ex, None, f"{ID.sec_symbol(sym)} is not in SEC's ticker file" + ("" if ex else " and no exchange is stated") + f"; {lst}")
    if e.get("other_venues"):                               # a venue a listing names with its symbol needs no bare entry
        named = {_family(x.split(":", 1)[0]) for x in e["listings"]}
        e["other_venues"] = [v for v in e["other_venues"] if _family(v) not in named]
        if not e["other_venues"]: del e["other_venues"]

def confirmed_suppliers(chains=None, filing_index=None, resolve=None, ident=None, today=None):
    """{cik: {"name", "tickers", "listings", "parent_listing", "ticker_conflicts", "listing_status", "parts": [{chain, node_id,
    part, level}]}} for every non-dropped maker whose claim is confirmed (level filing or company), by the engine's rules
    (engine.discovery.quality). A maker with no SEC CIK is left out. name is the first such row that is the issuer itself;
    when only subsidiary rows resolve to the CIK, SEC's name for the issuer with the subsidiary in brackets (issuer_name);
    subsidiary_names lists the subsidiary rows' names, so a backlog record named after one reads with the issuer first. Identity
    (engine.ingestion.sec.identity, verified):
      tickers           only the US tickers SEC's company_tickers_exchange.json gives the CIK, the equity ticker first, then file order
      listings          EXCHANGE:SYMBOL: the research record's listings paired by position ("CG / CGAU" with "TSX / NYSE" gives
                        TSX:CG and NYSE:CGAU; a US one only when SEC gives that ticker to the CIK), then SEC's own
      parent_listing    a "subsidiary" (or "acquired") maker's parent listing: its own parent_listing field, else its research
                        listing or a "(EXCH:SYM)" in its parent field ("Euronext Amsterdam:APAM"); never a ticker
      ticker_conflicts  research symbols SEC does not give the CIK: [{symbol, exchange, sec_owner_cik, sec_owner_name, note}]
      listing_status, reporting_status, securities, equity_ticker, equity_reason
                        identity.compact_record(ident.record(cik)): the equity class's listing, the issuer's SEC reporting,
                        every security class with its listing and type, the quote key and why there is none"""
    from engine.discovery import quality as Q, recursive as R
    ident = ident or ID.default()
    resolve = resolve or (lambda m: R.resolve(dict(m)))
    chains = chains if chains is not None else Q.all_chains()
    out, named_own = {}, {}
    for c in chains:
        idx = filing_index(c) if filing_index else Q.filing_index_for(c.get("sector"), c)
        nodes = {n["id"]: n.get("name") or n["id"] for n in c.get("nodes") or []}
        for m in c.get("makers") or []:
            if m.get("verdict") == "drop": continue
            lvl = Q.confidence(m, idx)["level"]
            if lvl not in CONFIRMED: continue
            cik = _cik(resolve(m).get("cik"))
            if not cik: continue
            e = out.get(cik)
            # the entry is named after a row that is the issuer itself; a subsidiary row resolved to its parent's CIK is not
            own = str(m.get("status") or "").strip().lower() not in ("subsidiary", "acquired") or own_issuer(m, cik, ident)
            if e is None:
                e = out[cik] = dict(name=m.get("name"), tickers=list(ident.identity(cik)["tickers"]), listings=[], parent_listing=None,
                                    ticker_conflicts=[], **{k: None for k in ID.IDENTITY_FIELDS}, parts=[])
                named_own[cik] = own
            elif own and not named_own.get(cik):
                e["name"], named_own[cik] = m.get("name"), True
            if not own and m.get("name") and m["name"] not in e.setdefault("subsidiary_names", []): e["subsidiary_names"].append(m["name"])
            merge_identity(e, m, cik, ident)
            p = dict(chain=c["chain"], node_id=m.get("node_id"), part=nodes.get(m.get("node_id"), m.get("node_id")), level=lvl)
            if not any(x["chain"] == p["chain"] and x["node_id"] == p["node_id"] for x in e["parts"]): e["parts"].append(p)
    for cik, e in out.items():
        idn = ident.identity(cik)
        for t, x in zip(idn["tickers"], idn["exchanges"]): _add_listing(e, x or "US", t)
        e.update(ID.compact_record(ident.record(cik, today)))
        if not named_own.get(cik):
            # only subsidiary rows name the CIK's issuer: SEC's name for it, the subsidiary in brackets ("USA Rare Earth, Inc.
            # (Less Common Metals Ltd (UK))", CIK 1970622)
            sec = idn.get("name") or (ident.record(cik, today) or {}).get("name")
            if sec and not ID.name_key(e["name"]).startswith(ID.name_key(sec)): e.update(name=f"{sec} ({e['name']})", issuer_name=sec)
    return out

# ---------------------------------------------------------------- SEC fundamentals
def sec_fundamentals(cik, fetch=None):
    """XBRL fundamentals plus the dated cover-page public float for a CIK; None when the SEC data cannot be read. By default
    through identity.fetch_doc, which records a companyfacts 404 (a filer with no tagged statements) so that a cache-only run
    does not ask the network for it again (R5 F9)."""
    if fetch is None: fetch = ID.fetch_doc
    try:
        f = json.loads(fetch(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{int(cik):010d}.json")).get("facts") or {}
        fu = F.fundamentals(f, cik=cik, get=fetch)
    except Exception:
        return None
    pf = F._instants(f, "EntityPublicFloat", "USD", ns="dei")
    fu["public_float"], fu["public_float_date"] = (pf[-1]["val"], pf[-1]["end"]) if pf else (None, None)
    return fu

# ---------------------------------------------------------------- numbers
def headline(measures):
    """(measure or None, only_segments). The latest-dated measure with scope "total"; on equal dates firm/funded/total backlog
    before plain backlog before RPO before orders. With no total, the largest of the latest segment measures. Bookings and
    other measures are flows or unclear, so they are not used."""
    # a zero or negative figure ("not significant" RPO and the like) is not a backlog
    ok = [m for m in measures or [] if m.get("measure") in MEASURE_RANK and isinstance(m.get("value"), (int, float)) and m["value"] > 0 and _date(m.get("as_of"))]
    tot = [m for m in ok if str(m.get("scope") or "").strip().lower() == "total"]
    if tot:
        return min(tot, key=lambda m: (-_date(m["as_of"]).toordinal(), MEASURE_RANK[m["measure"]], -m["value"])), False
    if ok:
        last = max(_date(m["as_of"]) for m in ok)
        return max((m for m in ok if _date(m["as_of"]) == last), key=lambda m: m["value"]), True
    return None, False

def _div(a, b): return a / b if a is not None and b else None

_FLOW_MEASURES = ("bookings", "orders", "new_orders", "net_orders", "order_intake")

def book_to_bill_check(rec, tol=0.01):
    """(entries, problems): the book_to_bill entries of rec that may be a headline, and a sentence for each one dropped.
    Book-to-bill is bookings over revenue. An entry whose value equals (within tol) value / prior_value of a bookings or
    orders measure in the same record is bookings over the prior year's bookings (a growth ratio), not a book-to-bill."""
    ratios = [(m, m["value"] / m["prior_value"]) for m in rec.get("measures") or []
              if m.get("measure") in _FLOW_MEASURES and isinstance(m.get("value"), (int, float)) and isinstance(m.get("prior_value"), (int, float))
              and not isinstance(m.get("value"), bool) and m["prior_value"] > 0]
    keep, problems = [], []
    for b in rec.get("book_to_bill") or []:
        v = b.get("value")
        hit = next((m for m, r in ratios if isinstance(v, (int, float)) and abs(v - r) <= tol), None)
        if hit:
            problems.append(f"book-to-bill {v} (period {b.get('period')}) equals {hit['measure']} / prior-year {hit['measure']} "
                            f"({hit['value']:,.0f} / {hit['prior_value']:,.0f}), a growth ratio and not bookings over revenue; dropped")
        else: keep.append(b)
    return keep, problems

def headline_growth(hm, crit=CRITERIA):
    """Growth of the headline measure over about a year from its own prior figure: value / prior_value - 1. None when the
    headline has no prior figure about 330 to 400 days earlier, or a prior of zero or less."""
    if not hm: return None
    a, b, pv = _date(hm.get("as_of")), _date(hm.get("prior_as_of")), hm.get("prior_value")
    if not (a and b and pv and pv > 0 and hm.get("value") is not None): return None
    lo, hi = crit["pair_days"]
    return hm["value"] / pv - 1 if lo <= (a - b).days <= hi else None

def analyse(rec, supplier, fu, quote, today, provider_licensed=True, ident=None):
    """One company's entry for backlog.json (before the screen). A quote is used only when SEC's ticker file gives its
    ticker to this record's CIK (ident, default engine.ingestion.sec.identity.default()); any other quote is dropped."""
    hm, seg_only = headline(rec.get("measures"))
    fu = fu or {}
    flags = []
    kinds = {r.get("kind") for r in rec.get("risks") or []}
    flags += [k for k in FLAG_RISKS if k in kinds]
    name, iss = rec.get("name") or supplier.get("name"), supplier.get("issuer_name")
    if not iss and name and ID.name_key(name) in {ID.name_key(x) for x in supplier.get("subsidiary_names") or []}:
        iss = supplier.get("name")                # the issuer's own maker row names it ("USA Rare Earth, Inc.")
    # a record named after a subsidiary of the CIK's issuer reads with the issuer first ("USA Rare Earth, Inc. (Less Common
    # Metals Ltd (UK))"): the tickers and SEC facts are the issuer's
    if iss and name and not ID.name_key(name).startswith(ID.name_key(iss)): name = f"{iss} ({name})"
    c = dict(cik=_cik(rec["cik"]), name=name, tickers=list(supplier.get("tickers") or []),
             listings=list(supplier.get("listings") or []), parent_listing=supplier.get("parent_listing"),
             ticker_conflicts=list(supplier.get("ticker_conflicts") or []), **{k: supplier.get(k) for k in ID.IDENTITY_FIELDS},
             parts=supplier.get("parts") or [], **{k: list(supplier[k]) for k in ("other_venues", "related_listings") if supplier.get(k)})
    c["securities"] = list(c.get("securities") or [])
    c["backlog"] = hm and dict(measure=hm["measure"], scope=hm.get("scope"), value=hm["value"], currency=hm.get("currency"), as_of=hm["as_of"],
                               url=hm.get("url"), quote=hm.get("quote"))
    # growth is tied to the headline's own prior figure when it has one; the extractor's figure is kept as yoy_stated
    stated, hg, trend = rec.get("yoy_growth"), headline_growth(hm), rec.get("trend")
    growth, basis = stated, rec.get("yoy_basis")
    if hg is not None:
        growth, basis = hg, f"headline {hm['measure'].replace('_', ' ')}, {hm.get('scope')}: {hm['prior_as_of']} to {hm['as_of']} (value / prior value - 1)"
        if (stated is not None and abs(stated - hg) > CRITERIA["growth_tol"]) or (hg <= 0 and trend == "growing"): flags.append("growth_basis_mismatch")
    elif hm and stated is not None:
        # the headline has no year-apart figure of its own, so the stated growth rests on another measure or date pair
        flags.append("growth_other_measure")
    c.update(trend=trend, yoy_growth=growth, yoy_basis=basis, yoy_stated=stated)
    usd = bool(hm) and str(hm.get("currency") or "").upper() == "USD"
    if hm and not usd: flags.append("non_usd")
    # ratios to whole-company revenue only make sense for a company-total backlog
    total = bool(hm) and not seg_only
    rev = fu.get("revenue_ttm")
    c["backlog_to_revenue"] = _div(hm["value"], rev) if usd and total else None
    share = hm.get("next12m_share") if hm else None
    c["next12m_coverage"] = _div(hm["value"] * share, rev) if usd and total and share is not None else None
    btbs, btb_problems = book_to_bill_check(rec)
    btb = next((b for b in btbs if b.get("value") is not None), None)
    c["book_to_bill"] = btb and dict(value=btb["value"], period=btb.get("period"), url=btb.get("url"))
    if btb_problems: c["check_problems"] = btb_problems
    for k in ("revenue_ttm", "revenue_ttm_end", "revenue_growth_ttm", "gross_margin_ttm", "fcf_ttm"): c[k] = fu.get(k)
    c["latest_filing"] = latest_filing(fu, c.get("reporting_status"))
    lf = _date((c["latest_filing"] or {}).get("filed"))
    # no current SEC reports: the identity's reporting_status says so (reports_not_current, terminated, not_registered), or
    # the company facts' latest periodic report is more than 15 months old; an unknown reporting status assumes nothing
    rs = (c.get("reporting_status") or {}).get("status")
    if (lf and (today - lf).days > CRITERIA["filings_stale_days"]) or rs in ("reports_not_current", "terminated", "not_registered"):
        flags.append("no_current_filings")
    c["shares_yoy"], c["shares_basis"], c["split"] = share_change(fu)
    for k in SHARE_KEYS: c[k] = fu.get(k)
    c["shares_count_basis"] = fu.get("shares_count_basis")       # which cover counts were used (classes summed, accessions)
    # a different, lagging measure under its own key: it never sets the dilution flag or the "Shares outstanding rose" sentence
    c["shares_yoy_weighted_diluted"], c["shares_weighted_diluted_basis"] = fu.get("shares_yoy_weighted_diluted"), fu.get("shares_weighted_diluted_basis")
    c["public_float"], c["public_float_date"] = fu.get("public_float"), fu.get("public_float_date")
    fd = _date(c["public_float_date"])
    float_old = bool(fd) and (today - fd).days > CRITERIA["float_stale_days"]
    if float_old and c["public_float"] is not None: flags.append("stale_float")
    c["backlog_to_float"] = _div(hm["value"], c["public_float"]) if usd and total and not float_old else None
    if (c["shares_yoy"] or 0) > CRITERIA["max_shares_yoy"]: flags.append("dilution")
    if (growth or 0) > CRITERIA["jump_growth"]: flags.append("jump_suspect")
    asof, tdy = _date(hm and hm["as_of"]), today
    if asof and (tdy - asof).days > CRITERIA["stale_days"]: flags.append("stale")
    status = (rec.get("check") or {}).get("status") or "unchecked"
    if status == "unchecked": flags.append("unchecked")
    # market cap: from the quote and the filed share count, or the figure a quote row gives; never from the public float
    c.update(market_cap=None, market_cap_date=None, market_cap_source=None, backlog_to_market_cap=None)
    if quote and (not (ident or ID.default()).owns(c["cik"], quote.get("ticker") or "") or quote.get("ticker") != c.get("equity_ticker")):
        quote = None          # not this CIK's equity line in SEC's file: another company's price, or a debt or preferred line
    if quote:
        mm = M.metrics(dict(shares=dict(val=fu.get("shares"), end=fu.get("shares_date")) if fu.get("shares") else None), quote)
        if mm["market_cap"] is not None:
            c["market_cap"], c["market_cap_date"] = mm["market_cap"], quote.get("date")
            c["market_cap_source"] = (mm["market_source"] or "quote") + (f"; price x {int(fu['shares']):,} shares at {fu['shares_date']}" if quote.get("price") is not None and fu.get("shares") else "")
            c["backlog_to_market_cap"] = _div(hm["value"], mm["market_cap"]) if usd and total else None
            if quote.get("licensed", provider_licensed):
                licensing.tag(c, ("market_cap", "market_cap_date", "market_cap_source", "backlog_to_market_cap"))
    c.update(capacity_signals=rec.get("capacity_signals") or [], risks=rec.get("risks") or [], flags=sorted(set(flags)),
             check_status=status, check_note=(rec.get("check") or {}).get("reason"), summary=rec.get("summary"),
             measures=rec.get("measures") or [], guidance=rec.get("guidance") or [], _disclosed=rec.get("disclosed"))
    return c

def latest_filing(fu, rs=None):
    """{form, filed, accession} of the latest 10-K, 10-Q, 20-F or 40-F (10-KT, 10-QT): the one the company facts come from
    (fundamentals' latest_periodic), else the latest periodic report the reporting_status names (from the submissions);
    None when neither shows one."""
    lp = (fu or {}).get("latest_periodic")
    if lp: return dict(form=lp.get("form"), filed=lp.get("filed"), accession=lp.get("accn"))
    rs = rs or {}
    p = rs if rs.get("form") in ID.PERIODIC_FORMS else rs.get("latest_periodic")
    if p and p.get("form") and p.get("date"):
        return dict(form=p["form"], filed=p["date"], accession=p.get("accession"))
    return None

def split_text(sp):
    """'3-for-1 stock split on 2026-04-02', '1-for-10 reverse stock split'."""
    r = sp["ratio"]; x = r if r >= 1 else 1 / r
    x = round(x) if abs(x - round(x)) < 0.02 else round(x, 2)
    t = f"{x:g}-for-1 stock split" if r >= 1 else f"1-for-{x:g} reverse stock split"
    return t + (f" on {sp['date']}" if sp.get("date") else "")

def count_kind(c, counts=False):
    """What the two share counts are, from the basis cover_change wrote: "balance-sheet shares outstanding (us-gaap)" when no
    cover-page count could be read (us-gaap CommonStockSharesOutstanding), "cover-page shares outstanding in Class B
    equivalents" when classes were counted at a stated conversion ratio, else "cover-page shares outstanding"."""
    cb = str(c.get("shares_count_basis") or "")
    if "us-gaap CommonStockSharesOutstanding at the balance-sheet date" in cb:
        return "balance-sheet share counts (us-gaap)" if counts else "balance-sheet shares outstanding (us-gaap)"
    m = re.search(r"shares outstanding in (Class [A-Z]|common stock) equivalents", cb)
    if m: return f"cover-page shares outstanding in {m.group(1)} equivalents"
    return "cover-page share counts" if counts else "cover-page shares outstanding"

def share_change(fu):
    """(change, basis, split) for the dilution flag, from engine.scoring.score.share_dilution (the one definition: the
    cover-page shares outstanding change over 330 to 400 days, split-adjusted). The basis names both counts and dates:
    "cover-page shares outstanding 19,905,823 (2025-10-07) to 22,031,235 (2026-10-05)", plus the split taken out if any.
    Unavailable: (None, "<CODE>: <reason>", None) with CODE SHARES_STALE (the latest count is more than 300 days older than
    the latest reported period), SPLIT_UNRESOLVED (a jump no split explains: fundamentals.split_unresolved) or TAG_MISSING
    (no count, or no count a year earlier). There is no fallback to weighted average shares."""
    if not fu: return None, "TAG_MISSING: SEC company facts not read", None
    y, code, why = share_dilution(fu)
    cb = fu.get("shares_count_basis")         # counts read from the cover pages (classes summed), or the us-gaap fallback
    if y is None: return None, f"{code}: {why}" + (f" ({cb})" if cb else ""), None
    sp = fu.get("split")
    if fu.get("shares_from") and fu.get("shares_to"):
        basis = (f"{count_kind(fu)} {int(fu['shares_from']):,} ({fu['shares_from_date']}) to "
                 f"{int(fu['shares_to']):,} ({fu['shares_to_date']})")
    else: basis = count_kind(fu, counts=True)
    return y, basis + (f", adjusted for a {split_text(sp)}" if sp else "") + (f" ({cb})" if cb else ""), sp

def share_pair_text(c):
    """The share change's basis with both cover counts, their dates and accessions, as the site shows it: 'cover-page shares
    outstanding 19,905,823 (2025-10-07, 0001437749-25-030897) to 22,031,235 (2026-10-05, 0001437749-26-032567)', plus the
    split taken out and which cover counts were used; shares_basis (the reason code) when there is no figure."""
    if c.get("shares_yoy") is None or not (c.get("shares_from") and c.get("shares_to")): return c.get("shares_basis") or ""
    side = lambda k: f"{int(c[k]):,} ({', '.join(x for x in (c.get(k + '_date'), c.get(k + '_accn')) if x)})"
    sp = c.get("split")
    return (f"{count_kind(c)} {side('shares_from')} to {side('shares_to')}" + (f", adjusted for a {split_text(sp)}" if sp else "")
            + (f"; {c['shares_count_basis']}" if c.get("shares_count_basis") else ""))

def share_text(c, crit=CRITERIA):
    """The calculated share-change sentence of a record with share_change's fields (shares_yoy, shares_basis, split and
    SHARE_KEYS: the one definition the dilution flag uses), naming both cover-page counts with their dates and accessions:
    'Shares outstanding +10.7% in a year (calculated from SEC cover pages: <count> (<day>, <accession>) to <count> (<day>,
    <accession>)); above the 10.0% bar, so flagged as dilution.' With no change figure it gives the reason code."""
    y = c.get("shares_yoy")
    if y is None:
        return f"No share-change figure ({c.get('shares_basis') or 'TAG_MISSING: no cover-page counts'})."
    cover = False
    if c.get("shares_from") and c.get("shares_to"):
        side = lambda k: f"{int(c[k]):,} ({', '.join(x for x in (c.get(k + '_date'), c.get(k + '_accn')) if x)})"
        cover = not count_kind(c).startswith("balance-sheet")
        src = "SEC cover pages" if cover else "SEC balance-sheet counts (us-gaap)"
        basis = f"calculated from {src}: {side('shares_from')} to {side('shares_to')}"
        if c.get("shares_count_basis"): basis += f"; {c['shares_count_basis']}"
    else: basis = f"calculated: {c.get('shares_basis') or 'cover-page share counts'}"
    sp = c.get("split")
    if sp: basis += f", adjusted for a {split_text(sp)}"
    bar = crit["max_shares_yoy"]
    tail = (f"above the {_pct1(bar)} bar, so flagged as dilution" if y > bar else
            f"within the {_pct1(bar)} bar" + ("; the split is not dilution" if sp else ", so not dilution"))
    # R5 F21: both days are the filings' own cover dates (filing facts, each with its accession): the sentence says so, so a
    # public copy keeps both days (a day that equals a withheld quote's day elsewhere in the record stays when it is a cover date)
    if cover: tail += "; each count and day is the cover page of the SEC filing cited"
    return f"Shares outstanding {_spct1(y)} in a year ({basis}); {tail}."

def _pct(x): return "n/a" if x is None else f"{100 * x:.0f}%"
def _pct1(x): return "n/a" if x is None else f"{100 * x:.1f}%"
def _spct1(x): return "n/a" if x is None else f"{100 * x:+.1f}%"
def _x(x): return "n/a" if x is None else f"{x:.2f}x"
def _money(v):
    if v is None: return "n/a"
    for u, s in ((1e9, "B"), (1e6, "M"), (1e3, "K")):
        if abs(v) >= u: return f"{v / u:.1f}{s}"
    return f"{v:.0f}"

def listing_reason(ls, reason=None):
    """The fail sentence for an equity listing_status that is not an investable listing, naming the SEC filing (or, for
    pending, the ticker file): identity.reason_text of its equity reason."""
    code = reason or dict(pending="EQUITY_PENDING", delisted="EQUITY_DELISTED", unresolved="EQUITY_UNRESOLVED",
                          none="EQUITY_NOT_LISTED").get((ls or {}).get("status"), "EQUITY_UNRESOLVED")
    return ID.reason_text(code, None, ls)

def eligibility(c):
    """identity.eligibility of an analysed company: [{code, text, ...}] (NOT_REPORTING, REPORTS_NOT_CURRENT and the equity
    reason, each citing its SEC filing); a company whose company facts show no periodic report in about 15 months gets
    REPORTS_NOT_CURRENT even when its submissions were not read."""
    out = ID.eligibility(c.get("reporting_status"), c.get("listing_status"), c.get("equity_reason"))
    if "no_current_filings" in (c.get("flags") or []) and not any(e["code"] in ("NOT_REPORTING", "REPORTS_NOT_CURRENT") for e in out):
        lf = c.get("latest_filing") or {}
        text = ("SEC reports not current: SEC shows no 10-K or 10-Q (or 20-F or 40-F) on file for this CIK." if not lf.get("filed") else
                f"SEC reports not current: the latest 10-K or 10-Q (or 20-F or 40-F) was filed on {lf.get('filed')} "
                f"({lf.get('form')} {lf.get('accession')}), more than 15 months ago.")
        out.insert(0, dict(code="REPORTS_NOT_CURRENT", text=text, form=lf.get("form"), accession=lf.get("accession"), date=lf.get("filed"), url=None))
    return out

def screen(c, crit=CRITERIA):
    """(pass|watch|fail, reasons) for an analysed company, in plain sentences. First gate: the explicit eligibility reasons
    (eligibility: not reporting, SEC reports not current, equity delisted, pending, unresolved or not listed), every one
    given, each citing its SEC filing; any of them fails the company."""
    fl, why = set(c["flags"]), []
    el = eligibility(c)
    if el:
        return "fail", [e["text"] for e in el]
    if c["check_status"] == "rejected":
        return "fail", [f"The checker rejected the extracted figures{': ' + c['check_note'] if c.get('check_note') else ''}."]
    if c.get("_disclosed") == "no" or c["trend"] == "not_disclosed":
        return "fail", ["The company does not disclose a usable backlog figure."]
    if c["trend"] != "growing":
        return "fail", [f"Backlog trend is {c['trend'] or 'unknown'}, not growing."]
    g, miss = c["yoy_growth"], []
    if c.get("_disclosed") != "yes": miss.append("It is unclear whether the company discloses backlog.")
    if c["backlog"] is None: miss.append("No dated backlog measure was extracted.")
    if g is None: miss.append("No like-for-like growth figure exists.")
    elif g < crit["min_growth"]: miss.append(f"Backlog grew {_pct(g)} over the year, below the {_pct(crit['min_growth'])} bar.")
    else: why.append(f"Backlog grew {_pct(g)} over the year.")
    cover = [x for x in (c["backlog_to_revenue"], c["next12m_coverage"]) if x is not None]
    if "non_usd" in fl: miss.append("Backlog is not in US dollars, so no ratio to revenue was computed.")
    elif c["backlog"] is not None and str(c["backlog"].get("scope") or "").strip().lower() != "total": miss.append("Only a segment backlog is disclosed, so no ratio to company revenue was computed.")
    elif not cover: miss.append("Backlog cover of revenue is unknown (no revenue from SEC data).")
    elif max(cover) < crit["min_cover"]: miss.append(f"Backlog covers only {_x(max(cover))} of trailing revenue, below {crit['min_cover']}x.")
    else: why.append(f"Backlog is {_x(max(cover))} of trailing twelve-month revenue.")
    texts = dict(going_concern="The company has a going-concern warning.", jump_suspect="Growth above 200% is more likely a data error or a deal than organic demand.",
                 acquisition_driven="Part of the growth may come from an acquisition.", services_heavy="Much of the backlog is long-dated services, not parts.",
                 growth_basis_mismatch="The growth the extractor stated does not match the headline backlog's own year-on-year change, or the headline backlog fell while the trend says growing.",
                 growth_other_measure="The headline backlog has no figure from a year earlier, so the growth shown is measured on another figure or period; check it before relying on it.",
                 unchecked="No second-pass check ran on these figures.", stale="The backlog date is more than nine months old.")
    for k in ("going_concern", "jump_suspect", "growth_basis_mismatch", "growth_other_measure", "acquisition_driven", "services_heavy", "unchecked", "stale"):
        if k in fl: miss.append(texts[k])
    b = c["backlog"]
    if b and str(b.get("scope") or "").strip().lower() != "total": miss.append(f"Only a segment backlog ({b['scope']}) is disclosed, not a company total.")
    if "stale_float" in fl: why.append("The public float is more than 15 months old, so no backlog-to-float ratio is shown.")
    if "dilution" in fl: why.append(f"Shares outstanding rose {_pct1(c['shares_yoy'])} in a year (dilution).")
    if c.get("split"): why.append(f"A {split_text(c['split'])} is not dilution: adjusted for it, shares changed {_pct1(c['shares_yoy'])} in a year.")
    if "cancellable" in fl: why.append("Orders may be rescheduled or cancelled.")
    if "customer_concentration" in fl: why.append("A few customers make up much of the business.")
    return ("watch", miss + why) if miss else ("pass", why)

# ---------------------------------------------------------------- build
def build(records=None, suppliers=None, provider=None, fetch=None, today=None, quotes=None, ident=None):
    """The backlog.json object (full, with licensed values tagged) and the list of confirmed suppliers with no record.
    A company's tickers are only those SEC's file gives its CIK (ident, default identity.default()), and a quote is requested
    only for its equity_ticker (identity: the exchange-listed, else OTC, line a cover page types common, ordinary, ADS or LP
    units): a debt, preferred, warrant, right, unit or unknown-type line of the same CIK is never priced; with no verified
    equity line (EQUITY_UNRESOLVED and the other equity reasons) nothing is."""
    today = today or datetime.date.today()
    ident = ident or ID.default()
    rd = records if records is not None else load_records()
    suppliers = suppliers if suppliers is not None else confirmed_suppliers(ident=ident, today=today)
    prov = provider or get_provider("csv")
    comps, skipped = [], []
    by = {_cik(c["cik"]): c for c in rd["companies"]}
    owned = {c: [t for t in suppliers[c].get("tickers") or [] if ident.owns(c, t)] for c in by if c in suppliers}
    eqt = {}
    for c in owned:
        sup = suppliers[c]
        t = sup.get("equity_ticker") if "equity_reason" in sup else ident.record(c, today)["equity_ticker"]
        eqt[c] = t if t in owned[c] else None
    tk = sorted({t for t in eqt.values() if t})
    quotes = quotes if quotes is not None else (prov.quotes(tk) if tk else {})
    for cik, rec in by.items():
        sup = suppliers.get(cik)
        if not sup: skipped.append(rec); continue
        sup = dict(sup, tickers=owned[cik])
        if "equity_reason" not in sup or not sup.get("listing_status"): sup.update(ID.compact_record(ident.record(cik, today)))
        sup["equity_ticker"] = eqt[cik]
        fu = sec_fundamentals(cik, fetch)
        q = dict(quotes[eqt[cik]], ticker=eqt[cik]) if eqt[cik] in quotes else None
        c = analyse(rec, sup, fu, q, today, prov.licensed, ident=ident)
        c["screen"], c["screen_reasons"] = screen(c)
        c["eligibility"] = [{k: e.get(k) for k in ("code", "form", "accession", "date")} for e in eligibility(c)]
        c.pop("_disclosed", None)
        comps.append(c)
    order = dict(zip(("pass", "watch", "fail"), range(3)))
    comps.sort(key=lambda c: (order[c["screen"]], -(c["yoy_growth"] or -9), c["name"] or ""))
    counts = {k: sum(1 for c in comps if c["screen"] == k) for k in order}
    nchk = sum(1 for c in comps if c["check_status"] != "unchecked")
    note = f"{NOTE_LEAD} {nchk} of {len(comps)} records had a second-pass check. {NOTE}"
    out = dict(generated=today.isoformat(), note=note, criteria=dict(CRITERIA), counts=counts, records_date=rd.get("date"),
               identity_source=ID.identity_source(ident), companies=comps)
    missing = sorted((dict(cik=k, name=v["name"]) for k, v in suppliers.items() if k not in by), key=lambda x: x["name"] or "")
    return out, missing, skipped

def id_text(c, status=True):
    """"CGAU; listings TSX:CG / NYSE:CGAU", "GGB (preferred); equity security unresolved", "no US ticker; parent listing Euronext Amsterdam:APAM; reporting: terminated
    2025-02-03 (15-12G ...); equity: delisted 2025-01-23 (25-NSE ...)": SEC's tickers for the CIK, the listings when one is
    not a US listing, the parent listing, and (status=True) the reporting and equity facts when the company is not an
    investable equity. Never a bare foreign symbol."""
    s = [", ".join(ID.ticker_labels(c)) or "no US ticker"]        # "GOOGM (preferred)": only the equity line reads bare
    ls = c.get("listings") or []
    if any(not ID.us_exchange(x.split(":", 1)[0]) for x in ls): s.append("listings " + " / ".join(ls))
    if c.get("parent_listing"): s.append(f"parent listing {c['parent_listing']}")
    if status and ID.eligibility(c.get("reporting_status"), c.get("listing_status"), c.get("equity_reason")):
        note = ID.identity_note(c.get("reporting_status"), c.get("listing_status"), c.get("equity_reason"))
        if note: s.append(note)
    return "; ".join(s)

def render(d, missing, skipped):
    """The readable report research/backlog.md. d may be the public view: market fields are then simply absent."""
    cr, n = d["criteria"], d["counts"]
    L = ["# Backlog screen", "", f"Generated {d['generated']} from backlog records dated {d.get('records_date') or 'n/a'}.", "",
         f"**{NOTE_LEAD}** " + d["note"].removeprefix(NOTE_LEAD).lstrip(), "",
         "## What this is", "",
         "A list of listed companies that our supply-chain maps confirm as makers or suppliers of a part (confidence level filing or company), "
         "whose order backlog (or remaining performance obligations) is growing. Backlog is revenue a company has contracted but not yet "
         "recognised. A backlog that grows faster than the share price may point to a company the market has not yet noticed, which is why this is a "
         "starting point for further work and nothing more. Backlog figures are extracted from SEC filings (verified, with the filing sentence quoted); "
         f"a second pass checks some of them ({sum(1 for c in d['companies'] if c['check_status'] != 'unchecked')} of {len(d['companies'])} records here). "
         "Growth and ratios are calculated from them; management guidance is a projection.", "",
         "## Criteria", "",
         f"- **pass**: confirmed supplier, check not rejected, backlog disclosed and growing, growth of at least {_pct(cr['min_growth'])}, "
         f"backlog (or the part due within 12 months) at least {cr['min_cover']}x trailing twelve-month revenue, and none of: going concern, "
         f"growth above {_pct(cr['jump_growth'])} (suspect), stated growth that disagrees with the headline backlog, acquisition-driven or services-heavy backlog, no check, a backlog date older than nine months, "
         "or only a segment backlog.",
         "- **watch**: backlog growing, but misses one of the above.",
         "- **fail**: not an investable equity, with the reason and the SEC filing (NOT_REPORTING: SEC reporting terminated by a Form 15 "
         "or never registered; REPORTS_NOT_CURRENT: no 10-K or 10-Q (or 20-F or 40-F) in about 15 months, or none on file; "
         "EQUITY_DELISTED: the equity class removed by a Form 25 or after an 8-K item 3.01; EQUITY_PENDING: a proposed symbol; "
         "EQUITY_UNRESOLVED: no SEC line verified as the common equity; EQUITY_NOT_LISTED: no SEC ticker), backlog not disclosed "
         "or not growing, or rejected by the checker.", "",
         "Tickers are the ones SEC's company_tickers_exchange.json gives the company's CIK, each with the type a cover page gives it "
         "when it is not the equity line (\"GOOGM (preferred)\", \"METCI (debt)\", \"GOOGN (type unknown)\"; \"equity unresolved\" "
         "when no line is verified as the equity); other listings are written EXCHANGE:SYMBOL "
         "and a subsidiary shows its parent's listing. A quote is asked only for the equity ticker (the line a cover page types "
         "common, ordinary, ADS or LP units). Share change is cover-page shares outstanding over about a year (counts 330 to "
         "400 days apart), with both counts and dates; there is no weighted-average fallback.", "",
         f"Counts: {n['pass']} pass, {n['watch']} watch, {n['fail']} fail.", ""]
    def line(c):
        b = c["backlog"]
        s = [f"### {c['name']} ({id_text(c)}; CIK {c['cik']})", ""]
        s.append("Parts: " + "; ".join(f"{p['part'].split(' (')[0]} [{p['chain']}, {p['level']}]" for p in c["parts"]))
        if b:
            s.append(f"- Backlog: {b['measure'].replace('_', ' ')}, {b['scope']}: {b['currency']} {_money(b['value'])} as of {b['as_of']} ([filing]({b['url']})). \"{(b.get('quote') or '')[:200]}\"")
        s.append(f"- Growth: {_pct(c['yoy_growth'])} (calculated; {c['yoy_basis'] or 'basis not stated'}); trend {c['trend']}; check {c['check_status']}")
        s.append(f"- Backlog / trailing revenue: {_x(c['backlog_to_revenue'])}; next-12-month cover: {_x(c['next12m_coverage'])}; revenue TTM {_money(c['revenue_ttm'])} to {c['revenue_ttm_end'] or 'n/a'}, "
                 f"growth {_pct(c['revenue_growth_ttm'])}, gross margin {_pct(c['gross_margin_ttm'])}, free cash flow {_money(c['fcf_ttm'])}, shares {_spct1(c['shares_yoy'])} y/y"
                 + (f" ({share_pair_text(c)})" if share_pair_text(c) else ""))
        if c.get("shares_yoy_weighted_diluted") is not None:
            s.append(f"- Weighted average diluted shares {_spct1(c['shares_yoy_weighted_diluted'])} y/y ({c.get('shares_weighted_diluted_basis') or 'basis not stated'}); "
                     "a different, lagging measure, not used for the dilution flag")
        if c.get("ticker_conflicts"):
            nc = len(c["ticker_conflicts"])
            s.append(f"- Identity: {nc} research symbol{'s' if nc > 1 else ''} not given to this CIK in SEC's ticker file (ticker_conflicts in backlog.json)")
        s.append(f"- Public float {_money(c['public_float'])} as of {c['public_float_date'] or 'n/a'} (SEC cover page, not market cap); backlog / float {_x(c['backlog_to_float'])}")
        if c.get("market_cap") is not None:
            s.append(f"- Market cap {_money(c['market_cap'])} on {c['market_cap_date']} ({c['market_cap_source']}); backlog / market cap {_x(c['backlog_to_market_cap'])}")
        elif c.get("withheld"): s.append("- Market cap: withheld (price data private)")
        else: s.append("- Market cap: not available (no quote)")
        s.append(f"- Flags: {', '.join(c['flags']) or 'none'}")
        s += [f"- Check problem: {x}" for x in c.get("check_problems") or []]
        s += [f"- {r}" for r in c["screen_reasons"]]
        s += ["", c["summary"] or "", ""]
        return s
    for k, title in (("pass", "Pass"), ("watch", "Watch")):
        cs = [c for c in d["companies"] if c["screen"] == k]
        L += [f"## {title} ({len(cs)})", ""] + ([x for c in cs for x in line(c)] if cs else ["None.", ""])
    fails = [c for c in d["companies"] if c["screen"] == "fail"]
    L += [f"## Fail ({len(fails)})", ""] + [f"- {c['name']} ({id_text(c, status=False)}): {' '.join(c['screen_reasons'][:max(1, len(c.get('eligibility') or []))])}"
                                                    for c in fails] + [""]     # every eligibility reason (reporting, then equity)
    L += ["## What is missing", "",
          f"- {len(missing)} confirmed suppliers have no backlog record yet" + (": " + ", ".join(m["name"] or m["cik"] for m in missing[:60]) + (" and more" if len(missing) > 60 else "") if missing else "") + ".",
          f"- {len(skipped)} records are for companies that are not confirmed suppliers in our maps, so they are left out" + (": " + ", ".join(s["name"] or s["cik"] for s in skipped[:30]) if skipped else "") + ".",
          "- Market cap is shown only where a quote exists (a licensed provider, or a typed quote in private/research/market_data/quotes.csv); licensed and quote-site prices are never written to tracked files.",
          "- Companies filing in IFRS or in another currency have no ratios; backlog dates older than nine months are flagged stale.", "",
          "## Not investment advice", "",
          "This page is research output. It does not recommend buying or selling anything. Backlog can be cancelled, rescheduled or inflated by "
          "acquisitions, and a company can be cheap for good reasons.", ""]
    return "\n".join(L)

def run_build(private=False, provider="csv", today=None, **kw):
    """Write the site file and the report: the tracked copies get the public view (licensed values withheld), the
    private/ twins the full data (the report's twin shows the market cap and backlog / market cap where a quote exists)."""
    d, missing, skipped = build(provider=get_provider(provider), today=today, **kw)
    tw = licensing.write_json(site_path(), d, private=private)
    pub = licensing.public_copy(d)            # the same public copy write_json wrote
    licensing.write_text_split(report_path(), render(d, missing, skipped), render(pub, missing, skipped))
    return d, missing, skipped, tw

def main(argv=None):
    ap = argparse.ArgumentParser(prog="engine.valuation.backlog", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("import"); a.add_argument("files", nargs="+")
    b = sub.add_parser("build"); b.add_argument("--private", action="store_true"); b.add_argument("--provider", default="csv", choices=["csv", "tiingo"])
    o = ap.parse_args(argv)
    if o.cmd == "import":
        d = import_files(o.files)
        print(f"{len(d['companies'])} companies in {records_path()} (runs: {', '.join(d['runs'])})")
    else:
        d, missing, skipped, tw = run_build(private=o.private, provider=o.provider)
        print(f"{d['counts']} -> {site_path()}, {report_path()}" + (f", {tw}" if tw else ""))
        print(f"{len(missing)} confirmed suppliers without a record; {len(skipped)} records not confirmed suppliers")

if __name__ == "__main__":
    main()
