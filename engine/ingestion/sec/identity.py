"""Listing identity from SEC (D1, A2; docs/GLOSSARY.md "Ticker and listing identity"). A company is its SEC CIK. Three
facts about it are kept apart and never merged into one status:

  reporting_status   the issuer's SEC registration and periodic reporting (Exchange Act):
                       reporting            a 10-K, 10-Q, 20-F, 40-F, 10-KT or 10-QT (not an amendment) filed within
                                            REPORTING_DAYS (about 15 months) of the date asked about
                       reports_not_current  registered, but the latest periodic report is older than that, or there is none
                                            on file (registration shown by an SEC ticker on a national exchange, a Form 25, a
                                            Form 8-A, 10-12B/G, 8-K12B or 8-K12G3)
                       terminated           a Form 15-12B, 15-12G, 15-15D or 15F filed after the latest periodic report: the
                                            registration or the reporting obligation was terminated or suspended
                       not_registered       no periodic reporting obligation evident: only offering filings (S-1, F-1, S-4,
                                            F-4, 425, Regulation A) or a withdrawn registration (RW)
                     Evidence: form, accession, date, knowable_at (SEC's acceptanceDateTime), url of the deciding filing.
                     A Form 25 never sets a reporting status.
  securities         one entry per security class (per ticker): listing and security_type.
                       listing        exchange_listed  SEC's ticker file places the ticker on a national exchange (NYSE and
                                                       its markets, Nasdaq's US tiers, Cboe, TXSE)
                                      otc              SEC's ticker file places it on OTC: quoted, not an exchange listing
                                      delisted         a Form 25 or 25-NSE removed that class (its descriptionClassSecurity
                                                       names it), or an 8-K item 3.01 was followed by removal from the
                                                       ticker file. While the ticker file still lists the symbol, a Form 25
                                                       for an equity class stands only when the filings show the file is
                                                       behind (ticker_file_lags: an 8-K with items 2.01 and 3.01 within 3
                                                       days, a later Form 15, or the submissions JSON already on OTC, which
                                                       makes the symbol otc); a successor issuer notice or a later 8-A12B
                                                       keeps the class listed (class_continues)
                                      pending          a proposed symbol: no exchange and no periodic report on file
                                      none             none of these (the ticker file gives no exchange)
                                    A Form 15 never sets a listing status.
                       security_type  common, ordinary, ads, lp_units, preferred, debt, warrant, right, unit or unknown,
                                      from the cover page of the latest periodic report (inline XBRL dei:Security12bTitle
                                      with dei:TradingSymbol and dei:SecurityExchangeName per class; engine.ingestion.sec.cover),
                                      with that report's accession; a 10-Q cover with no securities falls back to the latest
                                      annual report's. Without a cover-page mapping a ticker is "unknown": never typed from
                                      the shape of its symbol. Two exceptions, each named in its basis: a cover page that
                                      lists a single class with no trading symbol (a 12(g) common stock quoted over the
                                      counter) and a CIK with a single SEC ticker map to each other; and the only equity class
                                      on a cover page, given with no trading symbol while every other class with a symbol is
                                      not equity, maps to the only SEC ticker of the CIK no cover class names, when both are
                                      on the same exchange (AstraZeneca's ordinary shares and AZN on NYSE). A 20-F's
                                      US-listed common or ordinary class whose cover-page footnote says it is registered only
                                      for the listing of American Depositary Shares, or is traded in the form of ADRs, is
                                      typed ads (_ads_typed: TSMC's TSM, ASE's ASX); a symbol a cover gives both a share class
                                      and the ADS representing it is the ADS (type_tickers: Ecopetrol's EC).
  listing_status     issuer level, for the site: the listing status of the EQUITY class only (scope "equity class"):
                     exchange_listed or otc (with the equity ticker), delisted (the equity class's Form 25 or 8-K 3.01),
                     pending, none, or unresolved (SEC lists securities for the CIK, but none is verified as its equity).

  equity_ticker      the exchange-listed (else OTC) ticker whose security_type is common, ordinary, ads or lp_units: the only
                     symbol used for quotes, market caps and share counts. A debt, preferred, warrant, right, unit or
                     unknown-type line never is. With no verified equity class it is None and equity_reason says why:
                       EQUITY_PENDING     a proposed listing (pending)
                       EQUITY_DELISTED    the equity class was delisted (Form 25 or 8-K 3.01, cited)
                       EQUITY_UNRESOLVED  no SEC line is verified as the equity (only debt, preferred or unknown-type lines),
                                          or the equity moved to a successor issuer that is a candidate, not verified
                       EQUITY_NOT_LISTED  no SEC ticker and no delisting on file (a debt-only or private filer)
  eligibility(...)   the explicit reasons a company is not an investable equity today: NOT_REPORTING (terminated or
                     not_registered), REPORTS_NOT_CURRENT, and the equity reason. A company with no current SEC reports
                     always gets one.
  successor          a CIK whose equity left the exchange in a reorganization or re-domicile may carry a successor {cik, name,
                     ticker, url, basis, verified, verification}: the one other CIK in SEC's ticker file that holds its SEC
                     name, its latest former name (given up within SUCCESSOR_NAME_DAYS) or its former equity symbol. It is
                     "candidate, not verified" until SEC filings establish both the successor issuer (an 8-K12B or 8-K12G3
                     filed by the successor) and that the successor's ticker is its equity (a cover page types it common,
                     ordinary, ads or lp_units). Until then the equity stays EQUITY_UNRESOLVED.

  status_at(cik, as_of)   the same three facts at a past date, from filings whose acceptanceDateTime is on or before as_of
                     only: reporting_status, the equity class's listing and the equity ticker from the cover page of the latest
                     periodic report knowable then, with evidence. SEC's current ticker file is not used for a date before it
                     was read ("ticker not known at date"). A CIK with no filing on or before as_of is absent (None).
                     Historical tests use status_at, so a company that later delisted keeps its identity and eligibility at
                     each past date; today's selections use the current record.

  exchange names     SEC's ticker file calls every market of the NYSE group "NYSE". An exchange-listed class whose cover page
                     (the one that types it) names a NYSE market in dei:SecurityExchangeName is shown on that market
                     (cover_exchange: NYSEAMER is NYSE American, NYSEARCA NYSE Arca); the ticker file's name is kept when the
                     cover names none, or names another exchange group (a later move the cover predates).
  ticker_owner(t)    {cik, name, exchange} of the CIK SEC's ticker file gives a US ticker to (pending=True for a proposed one).
  research_listings(ticker, exchange)   the (exchange, symbol) pairs a research record names: "CG / CGAU" with "TSX / NYSE"
                     gives [("TSX", "CG"), ("NYSE", "CGAU")] (paired by position; one exchange applies to every symbol;
                     otherwise unpaired, exchange None). A placeholder exchange ("unknown", "n/a", ...) is no exchange: None.
  us_exchange(e), national_exchange(e), otc_venue(e), home_symbol(s), exchange_families(e), symbol_families(s): venue and
                     symbol helpers (see each).

Every request goes through engine.ingestion.sec.http.fetch (cached, paced, generic User-Agent). Tests pass rows,
submissions, covers and Form 25 classes directly. Identity(fallback=True) reads SEC's company_tickers.json (CIK to ticker,
no exchange) when company_tickers_exchange.json cannot be read; a ticker's listing then comes from the CIK's submissions
JSON when it names an exchange for that symbol, else "none". No status carries the run date or the day SEC's ticker
file was read (rows_read_on): a fact read from the ticker file alone ("none", "unresolved") cites the filing that explains it
when there is one (the cover page consulted; an 8-A, RW, Form 25 or 8-K item 2.01 for a CIK with no ticker), else no date,
so a rebuild on the same SEC data writes the same file. The run date only decides whether the latest periodic report is
within REPORTING_DAYS and whether an annual report is past due (annual_overdue, a note on a reporting status). Shown
tickers carry their security type (ticker_labels: "GOOGM (preferred)", "METCI (debt)"); only equity lines read bare.
Evidence class: verified (read from SEC's files).
Research output, not investment advice.
"""
import datetime, hashlib, json, os, re, threading, time
from engine.ingestion.sec import cover as CV

TICKERS_URL = "https://www.sec.gov/files/company_tickers_exchange.json"
TICKERS_SOURCE = "SEC company_tickers_exchange.json"
# CIK to ticker without exchanges: read only by Identity(fallback=True) when the exchange file cannot be read
COMPANY_TICKERS_URL = "https://www.sec.gov/files/company_tickers.json"
COMPANY_TICKERS_SOURCE = "SEC company_tickers.json"
DELIST_FORMS = ("25", "25-NSE")
DEREG_FORMS = ("15-12G", "15-12B", "15-15D", "15F-12G", "15F-12B", "15F-15D")
WITHDRAW_FORMS = ("RW",)
PLACEHOLDERS = {"", "-", "--", "N/A", "NA", "NONE", "NULL", "PRIVATE", "TBD", "UNVERIFIED", "UNKNOWN", "?"}
_US_SET = {"AMEX", "OTC", "OTCQX", "OTCQB", "OTC PINK", "PINK", "PINK SHEETS", "OTC MARKETS", "OTCMKTS", "OTC BB", "OTCBB",
           "CBOE", "CBOE BZX", "BATS", "TXSE", "US"}

class IdentityUnavailable(RuntimeError):
    """SEC's ticker file could not be read: no identity can be checked, so nothing is assumed."""

def submissions_url(cik): return f"https://data.sec.gov/submissions/CIK{int(cik):010d}.json"

def filing_url(cik, accession, doc=None):
    base = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{accession.replace('-', '')}/"
    return base + doc if doc else base

def _cik(v):
    """A CIK as a digit string without leading zeros, or None."""
    try: return str(int(str(v).strip()))
    except (TypeError, ValueError): return None

_US_COMPACT = re.compile(r"NASDAQ(GS|GM|CM|GSM)?|OTC[A-Z]*|NYSE[A-Z]*")

def us_exchange(e):
    """True for a US venue. 'Nasdaq Stockholm' and the other Nordic Nasdaq markets are not US. Compact codes count
    (NasdaqGS, OTCPK, NYSEArca), and so does exchange text whose only family is US ("US exchange"); "Cboe Canada" does not.
    Text naming several venues ("NYSE/TSX", "TSX / NYSE") is US only when every venue is, whatever the order."""
    parts = _split(re.sub(r"\([^)]*\)", " ", e or ""))
    if len(parts) > 1: return all(_us_venue(p) for p in parts)
    return _us_venue(e)

def _us_venue(e):
    s = " ".join(re.sub(r"[^A-Z ]", " ", (e or "").upper()).split())
    if not s: return False
    if s.startswith("NYSE"): return True                       # NYSE, NYSE American, NYSE Arca, NYSE MKT
    if s == "NASDAQ" or re.match(r"NASDAQ (GS|GM|CM|GLOBAL|CAPITAL|US)\b", s): return True
    if s in _US_SET or _US_COMPACT.fullmatch(s.replace(" ", "")): return True
    return exchange_families(e) == {"US"}

def national_exchange(e):
    """True for a national securities exchange as SEC's ticker file or a cover page names it: NYSE (American, Arca, MKT,
    Chicago), Nasdaq's US tiers, Cboe and TXSE. OTC, the Nordic Nasdaq markets and anything else: False. A ticker on one of
    these is "exchange_listed"; a ticker SEC places on OTC is "otc" (quoted over the counter, not an exchange listing)."""
    s = " ".join(re.sub(r"[^A-Z ]", " ", str(e or "").upper()).split())
    if not s or s.startswith("OTC") or s in ("PINK", "PINK SHEETS", "NONE"): return False
    if s.startswith("NYSE") or s in ("AMEX", "ARCA", "CBOE", "CBOE BZX", "CBOE BYX", "CBOE EDGX", "CBOE EDGA", "BATS", "TXSE", "IEX", "MIAX", "MEMX"):
        return True
    if s == "NASDAQ" or re.match(r"NASDAQ (GS|GM|CM|GSM|GLOBAL|CAPITAL|US|STOCK MARKET)\b", s): return True
    return bool(re.fullmatch(r"NASDAQ(GS|GM|CM|GSM)", s.replace(" ", "")))

def otc_venue(e):
    """True for an over-the-counter quotation venue (OTC, OTCQX, OTCQB, OTC Pink, Pink Sheets)."""
    s = " ".join(re.sub(r"[^A-Z ]", " ", str(e or "").upper()).split())
    return bool(s) and (s.startswith("OTC") or s.startswith("PINK"))

def placeholder_exchange(e):
    """True for an exchange field that names no venue: empty, a placeholder, or text starting "unknown", "n/a",
    "various", "mixed" or "none" ("unknown (US)", "unknown (SEC filer; listing not confirmed)")."""
    s = " ".join(re.sub(r"\([^)]*\)", " ", str(e or "")).upper().split())
    return s in PLACEHOLDERS or bool(re.match(r"(UNKNOWN|N/A|VARIOUS|MIXED|NONE|NOT (LISTED|KNOWN))\b", s))

# quote-site exchange suffixes (Yahoo style); single letters A, B and C are share classes, not exchanges
EXCHANGE_SUFFIXES = {"TW", "TWO", "T", "L", "AS", "DE", "F", "HK", "SS", "SZ", "TO", "V", "PA", "AX", "KS", "KQ", "SW", "MI", "MC",
                     "BR", "ST", "HE", "CO", "OL", "SI", "NS", "BO", "TA", "SA", "MX", "IR", "VI", "WA", "NZ", "JK", "KL", "BK",
                     "IS", "LS", "AT", "PR", "BD", "IL", "SR", "QA", "AE", "CN", "NE", "JO", "SN", "BA", "IC", "VS"}

def home_symbol(sym):
    """A non-US listing's symbol without a quote-site exchange suffix (2330.TW -> 2330, SOI.PA -> SOI, 4063.T -> 4063);
    a share class letter stays (TECK.B)."""
    root, dot, suf = (sym or "").rpartition(".")
    return root if dot and root and suf.upper() in EXCHANGE_SUFFIXES else sym

def sec_symbol(t):
    """A research symbol in SEC's form: upper case, share class with a dash (BRK.B -> BRK-B)."""
    return (t or "").strip().upper().replace(".", "-")

# Exchange families: venues whose symbols share one namespace. Checked in order on each part of an exchange field (upper
# case, punctuation as spaces); the first rule that matches gives the part's families. The Nordic Nasdaq markets come
# before plain Nasdaq. "Euronext" with no market named is every Euronext market.
EURONEXT = ("FR", "NL", "BE", "PT", "IE", "IT", "NO")
_FAMILY_RULES = [(re.compile(rx), fams) for rx, fams in (
    (r"\bCBOE CANADA\b", ("CA",)), (r"\bCBOE AUSTRALIA\b", ("AU",)), (r"\bCBOE JAPAN\b", ("JP",)),
    (r"\bNASDAQ (OMX )?STOCKHOLM\b", ("SE",)), (r"\bNASDAQ (OMX )?HELSINKI\b", ("FI",)), (r"\bNASDAQ (OMX )?COPENHAGEN\b", ("DK",)),
    (r"\bNASDAQ (OMX )?(ICELAND|REYKJAVIK)\b", ("IS",)), (r"\bNASDAQ (OMX )?(TALLINN|RIGA|VILNIUS|BALTIC)\b", ("BALTIC",)),
    (r"\bNASDAQ NORDIC\b", ("SE", "FI", "DK")),
    (r"\b(NYSE\w*|NASDAQ(GS|GM|CM|GSM)?|AMEX|OTC\w*|PINK|CBOE|BATS|TXSE|ARCA)\b|^(US|USA|U S|UNITED STATES)\b", ("US",)),
    (r"\bPARIS\b|^EPA$", ("FR",)), (r"\bAMSTERDAM\b|^AMS$", ("NL",)), (r"\bBRUSSELS\b|^EBR$", ("BE",)), (r"\bLISBON\b", ("PT",)),
    (r"\bDUBLIN\b", ("IE",)), (r"\bMILAN\b|\bBORSA ITALIANA\b|^(BIT|MIL)$", ("IT",)), (r"\bOSLO\b", ("NO",)), (r"\bEURONEXT\b", EURONEXT),
    (r"\b(TSE|TYO|TOKYO|JPX|OSAKA|NAGOYA)\b", ("JP",)),
    (r"\b(TWSE|TPEX|TAIWAN|TAIPEI|TAIEX|GTSM)\b", ("TW",)),
    (r"\b(SSE|SZSE|SHA|SHE|SHANGHAI|SHENZHEN|STAR|CHINEXT|BEIJING|BJSE)\b", ("CN",)),
    (r"\b(HKEX|HKG|SEHK|HONG KONG)\b", ("HK",)),
    (r"\b(KRX|KOSPI|KOSDAQ|KONEX|KOREA)\b", ("KR",)),
    (r"\b(XETRA|FRANKFURT|FWB|DEUTSCHE BOERSE|DEUTSCHE BORSE|STUTTGART|MUNICH|GETTEX)\b", ("DE",)),
    (r"\b(LSE|LON|AIM|LONDON)\b", ("UK",)),
    (r"\b(SIX|SWX|SWISS|ZURICH)\b", ("CH",)),
    (r"\b(STO|STOCKHOLM)\b", ("SE",)), (r"\b(HEL|HELSINKI)\b", ("FI",)), (r"\b(CPH|COPENHAGEN)\b", ("DK",)),
    (r"\b(VIENNA|WIENER BOERSE)\b", ("AT",)), (r"\b(WSE|GPW|WARSAW)\b", ("PL",)),
    (r"\b(TSX|TSXV|TSX V|TORONTO|CSE|NEO)\b", ("CA",)),
    (r"^BSE$", ("IN", "CN")),             # "BSE" alone is Bombay or Beijing: both, so either can match
    (r"\b(ASX|AUSTRALIA)\b", ("AU",)), (r"\b(NSE|BSE|BOMBAY|MUMBAI|INDIA)\b", ("IN",)), (r"\b(TASE|TEL AVIV)\b", ("IL",)),
    (r"\b(JSE|JOHANNESBURG)\b", ("ZA",)), (r"\b(B3|BOVESPA)\b", ("BR",)), (r"\b(BMV|MEXICO)\b", ("MX",)), (r"\bSANTIAGO\b", ("CL",)),
    (r"\b(BME|MADRID)\b", ("ES",)), (r"\b(ATHENS|ATHEX)\b", ("GR",)), (r"\b(ISTANBUL|BIST)\b", ("TR",)),
    (r"\b(BURSA MALAYSIA|KLSE|MALAYSIA)\b", ("MY",)), (r"\b(HOSE|HNX|UPCOM|VIETNAM)\b", ("VN",)), (r"\bEGX\b", ("EG",)),
    (r"\b(MOEX|MOSCOW)\b", ("RU",)), (r"\b(SGX|SINGAPORE)\b", ("SG",)), (r"\bNZX\b", ("NZ",)), (r"\bTADAWUL\b", ("SA",)))]

SUFFIX_FAMILY = {"T": "JP", "TW": "TW", "TWO": "TW", "SS": "CN", "SZ": "CN", "HK": "HK", "KS": "KR", "KQ": "KR", "DE": "DE", "F": "DE",
                 "L": "UK", "IL": "UK", "PA": "FR", "AS": "NL", "BR": "BE", "LS": "PT", "IR": "IE", "MI": "IT", "OL": "NO", "SW": "CH",
                 "ST": "SE", "HE": "FI", "CO": "DK", "IC": "IS", "VI": "AT", "WA": "PL", "TO": "CA", "V": "CA", "CN": "CA", "NE": "CA",
                 "AX": "AU", "NS": "IN", "BO": "IN", "TA": "IL", "JO": "ZA", "SA": "BR", "MX": "MX", "SN": "CL", "MC": "ES", "AT": "GR",
                 "IS": "TR", "KL": "MY", "SI": "SG", "BK": "TH", "JK": "ID", "NZ": "NZ", "SR": "SA", "QA": "QA", "AE": "AE", "PR": "CZ",
                 "BD": "HU", "BA": "AR", "VS": "LT"}

def _family_part(part):
    s = " ".join(re.sub(r"[^A-Z0-9]+", " ", part.upper()).split())
    for rx, fams in _FAMILY_RULES:
        if rx.search(s): return set(fams)
    return set()

def exchange_families(e):
    """frozenset of the exchange families an exchange field names; empty for none, a placeholder or an unknown venue."""
    out = set()
    for part in _split(re.sub(r"\([^)]*\)", " ", str(e or ""))):
        out |= _family_part(part)
    return frozenset(out)

def symbol_families(sym):
    """frozenset with the family of a quote-site exchange suffix (4971.TWO -> {TW}); empty without one."""
    root, dot, suf = (sym or "").strip().rpartition(".")
    f = SUFFIX_FAMILY.get(suf.upper()) if dot and root else None
    return frozenset([f]) if f else frozenset()

def _split(s):
    return [x.strip() for x in re.split(r"\s*(?:/|,|;|&|\band\b)\s*", s or "") if x.strip()]

# a symbol as research records write one: letters, digits, dots and dashes, and at most a share-class letter after a space
# ("HEXA B"); a phrase ("H-share listed HKEX 2026-09-29", "1301/1304 family") is no symbol
SYMBOL_SHAPE = re.compile(r"[A-Z0-9][A-Z0-9.\-]*(?: [A-Z])?")
# another listing a research exchange field names in brackets: "SSE (and HKEX:2600)", "TSE (also NYSE ADR: CAJ)"
ALSO_LISTED = re.compile(r"\b(?:also|and|plus)\s+([A-Za-z][A-Za-z .&]*?)\s*:\s*([A-Za-z0-9][A-Za-z0-9.\-]*)", re.I)

def also_listed(exchange):
    """[(exchange, SYMBOL)] of the other listings a research exchange field names in brackets ("SSE (and HKEX:2600)" ->
    [("HKEX", "2600")]; "TWSE (also NYSE:UMC ADR)" -> [("NYSE", "UMC")]; "TSE (also NYSE ADR: CAJ)" -> [("NYSE", "CAJ")])."""
    out = []
    for par in re.findall(r"\(([^)]*)\)", str(exchange or "")):
        for ex, sym in ALSO_LISTED.findall(par):
            ex = re.sub(r"\s+(?:ADRs?|ADSs?|GDRs?)$", "", ex.strip(), flags=re.I).strip()
            p = (ex, sym.strip().upper())
            if ex and not placeholder_exchange(ex) and p[1] not in PLACEHOLDERS and p not in out: out.append(p)
    return out

def research_listings(ticker, exchange=None, listing=None):
    """[(exchange or None, SYMBOL)] named by a research record, placeholders left out ("n/a" is one placeholder, not N and A).
    A token "EXCH:SYM" carries its own exchange. Symbols and exchanges pair by position when the counts match; one exchange
    applies to every symbol; otherwise the symbols are unpaired (exchange None). A phrase in the ticker field is no symbol
    (SYMBOL_SHAPE), nor are the symbols glued to it ("1301/1304 family"); a listing field is read only for a symbol. Listings the exchange field names in brackets ("SSE (and HKEX:2600)") follow (also_listed)."""
    syms = []
    t = re.sub(r"\([^)]*\)", " ", ticker or "")
    if t.strip().upper() in PLACEHOLDERS: t = ""
    # a phrase covers the symbols glued to it: "1301/1304 family" names a group, not TWSE:1301; one set off by ";" or ","
    # ("300757.SZ; H-share listed HKEX 2026-09-29") leaves the others standing
    for group in re.split(r"\s*[;,]\s*", t):
        got, phrase = [], False
        for x in _split(group):
            ex, sym = (x.split(":", 1) if ":" in x else (None, x))
            sym = " ".join(sym.strip().strip("()").upper().split())
            if sym in PLACEHOLDERS or not re.search(r"[A-Z0-9]", sym): continue
            if not SYMBOL_SHAPE.fullmatch(sym): phrase = True; continue
            got.append(((ex or "").strip() or None, sym))
        if not phrase: syms += got
    if isinstance(listing, str) and ":" in listing and not syms:
        ex, sym = listing.split(":", 1)
        sym = " ".join(re.sub(r"\([^)]*\)", " ", sym).upper().split())
        if sym not in PLACEHOLDERS and SYMBOL_SHAPE.fullmatch(sym): syms.append((ex.strip() or None, sym))
    exs = [None if placeholder_exchange(e) else e for e in _split(re.sub(r"\([^)]*\)", " ", exchange or ""))]
    syms = [(None if placeholder_exchange(own) else own, sym) for own, sym in syms]
    if len(exs) == len(syms): pairs = [(own or e, s) for (own, s), e in zip(syms, exs)]
    elif len(exs) == 1: pairs = [(own or exs[0], s) for own, s in syms]
    else: pairs = [(own, s) for own, s in syms]
    out = []
    for p in pairs + also_listed(exchange):
        if p not in out: out.append(p)
    return out


def _items(s): return {x.strip() for x in str(s or "").split(",") if x.strip()}

PERIODIC_FORMS = ("10-K", "10-Q", "20-F", "40-F", "10-KT", "10-QT")
ANNUAL_FORMS = ("10-K", "20-F", "40-F", "10-KT")
# Exchange Act registration of a class: an 8-A, a Form 10, a successor issuer's 8-K12B / 8-K12G3, a 20-F or 40-F
# registration statement
REGISTRATION_FORMS = ("8-A12B", "8-A12G", "10-12B", "10-12G", "8-K12B", "8-K12G3", "20FR12B", "20FR12G", "40FR12B", "40FR12G")
SUCCESSOR_FORMS = ("8-K12B", "8-K12G3")
# offering filings that by themselves show no periodic reporting obligation (the evidence of not_registered)
OFFERING_FORMS = ("S-1", "F-1", "S-4", "F-4", "S-11", "425", "1-A", "1-K", "1-SA", "DRS", "F-6", "F-6EF", "F-6 POS")
# filings that explain why a CIK with no SEC ticker is not listed (cited newest first): the words say what each one did
LISTING_EVENT_FORMS = ("8-A12B", "8-A12G", "RW", "25", "25-NSE")
LISTING_EVENT_WORDS = {"8-A12B": "a class registered for an exchange listing", "8-A12G": "a class registered under section 12(g)",
                       "RW": "a registration statement withdrawn", "25": "a class removed from an exchange",
                       "25-NSE": "a class removed from an exchange"}
REPORTING_DAYS = 456          # about 15 months: a later periodic report makes the issuer "reporting"
REPORTING_STATUSES = ("reporting", "reports_not_current", "terminated", "not_registered")
LISTING_STATUSES = ("exchange_listed", "otc", "delisted", "pending", "none")
EQUITY_LISTING = LISTING_STATUSES + ("unresolved",)        # the issuer-level listing_status (equity class only)
SECURITY_TYPES, EQUITY_TYPES = CV.SECURITY_TYPES, CV.EQUITY_TYPES
REASONS = ("NOT_REPORTING", "REPORTS_NOT_CURRENT", "EQUITY_DELISTED", "EQUITY_PENDING", "EQUITY_UNRESOLVED", "EQUITY_NOT_LISTED")
EQUITY_REASONS = REASONS[2:]
EQUITY_SCOPE = "equity class"
TICKER_NOT_KNOWN = "ticker not known at date"
MAX_FORM25 = 10               # the newest Form 25 filings read per CIK for the classes they remove
FORM25_YEARS = 3              # ... filed no earlier than this many years before the cover page used

def _recent(sub): return ((sub or {}).get("filings") or {}).get("recent") or {}

def _key(f): return (f["date"] or "", f.get("knowable_at") or "", f["accession"] or "")

def _when(f):
    """When a filing could be known: SEC's acceptanceDateTime, else the end of its filing date."""
    return (f.get("knowable_at") or f"{f['date']}T23:59:59.000Z")[:23]

def _cut(as_of):
    """The latest acceptanceDateTime a filing may have to be known at as_of (a date means the end of that day)."""
    s = (as_of.isoformat() if isinstance(as_of, (datetime.date, datetime.datetime)) else str(as_of)).replace(" ", "T")
    s = re.sub(r"(?:Z|[+-]00:?00)$", "", s)[:23]
    return s + "0000-00-00T23:59:59.999"[len(s):]      # a time given to the minute or second means the end of that minute or second

def _day(v):
    if v is None: return None
    if isinstance(v, datetime.datetime): return v.date()
    if isinstance(v, datetime.date): return v
    return datetime.date.fromisoformat(str(v)[:10])

def filings_of(cik, sub):
    """Every filing in a submissions JSON's recent block (and any older files merged into it), newest first:
    [{form, date, accession, items, url, knowable_at, doc, period}] (period: SEC's reportDate, the period a report covers)."""
    r = _recent(sub)
    def col(k, i):
        v = r.get(k) or []
        return v[i] if i < len(v) else None
    out = []
    for i, form in enumerate(r.get("form") or []):
        d, acc = col("filingDate", i), col("accessionNumber", i)
        if not d or not acc: continue
        out.append(dict(form=form, date=d, accession=acc, items=col("items", i) or None,
                        url=filing_url(cik, acc, col("primaryDocument", i)) if cik is not None else None,
                        knowable_at=col("acceptanceDateTime", i) or None, doc=col("primaryDocument", i),
                        period=col("reportDate", i) or None))
    return sorted(out, key=_key, reverse=True)

def latest_periodic(sub):
    """Filing date of the latest 10-K, 10-Q, 20-F, 40-F, 10-KT or 10-QT (amendments included) in a submissions JSON, or None."""
    r = _recent(sub)
    ds = [d for f, d in zip(r.get("form") or [], r.get("filingDate") or []) if d and str(f).split("/")[0] in PERIODIC_FORMS]
    return max(ds) if ds else None

def latest_periodic_filing(cik, sub):
    """The latest 10-K, 10-Q, 20-F, 40-F, 10-KT or 10-QT (not an amendment) in a submissions JSON: {form, date, accession,
    items, url, knowable_at}, or None."""
    return next((f for f in filings_of(cik, sub) if f["form"] in PERIODIC_FORMS), None)

EVIDENCE_KEYS = ("form", "date", "accession", "knowable_at", "url")
_BLANK = dict(form=None, date=None, accession=None, knowable_at=None, url=None)

def _ev(f): return {k: f.get(k) for k in EVIDENCE_KEYS} if f else dict(_BLANK)

TRANSFER_DAYS = 30            # an 8-A12B or exchange certification this close to a Form 25 or 8-K 3.01: a transfer of listing

def transfer_of(f, fl):
    """The 8-A12B (a class registered on an exchange) or exchange certification (CERT...) filed within TRANSFER_DAYS of f (a
    Form 25 or an 8-K item 3.01) in fl, or None. With one, f moves the class to another exchange (Chart's January 2021 move
    from Nasdaq to NYSE: 8-K 3.01, 8-A12B, CERT, Form 25): it is not a delisting."""
    d = _day(f["date"])
    lo, hi = (d - datetime.timedelta(days=TRANSFER_DAYS)).isoformat(), (d + datetime.timedelta(days=TRANSFER_DAYS)).isoformat()
    return next((g for g in fl if (g["form"] == "8-A12B" or str(g["form"]).startswith("CERT")) and lo <= g["date"] <= hi), None)

CLOSING_8K_DAYS = 3           # an 8-K with items 2.01 and 3.01 this close to a Form 25: the deal that delisted the class closed

def class_continues(f, fl):
    """The filing that shows the class a Form 25 f removed still trades, or None: an 8-A12B or exchange certification filed
    after f (listed again), or a successor issuer notice (8-K12B, 8-K12G3) within TRANSFER_DAYS of f (a holding-company
    reorganization: Infinity Natural Resources' December 2026 8-K12B, where the Class A shares kept trading on NYSE as INR
    under the new holding company and NYSE filed a 25-NSE for the old company's shares)."""
    d = _day(f["date"])
    lo, hi = (d - datetime.timedelta(days=TRANSFER_DAYS)).isoformat(), (d + datetime.timedelta(days=TRANSFER_DAYS)).isoformat()
    return next((g for g in fl if (g["form"] in ("8-A12B", "8-A12G") or str(g["form"]).startswith("CERT")) and g["date"] > f["date"]), None) \
        or next((g for g in fl if _base_form(g) in SUCCESSOR_FORMS and lo <= g["date"] <= hi), None)

def ticker_file_lags(f, fl, venue, sub_venue):
    """Why SEC's ticker file, which still lists on venue (a national exchange) the symbol of the equity class a Form 25 f
    removed, is behind the filings, or None (the ticker file stands: the row is not exchange-listed, or class_continues).
    The Form 25 stands when the CIK's submissions JSON already gives the symbol an OTC venue (Smart Powerr's CREG after
    its 2026 Nasdaq 25-NSE); when an 8-K with items 2.01 and 3.01 was filed within CLOSING_8K_DAYS of it (an acquisition
    closed and the shares were delisted: AES, Bio-Techne and Personalis in December 2026); or when a Form 15 followed it."""
    if not national_exchange(venue) or class_continues(f, fl): return None
    if otc_venue(sub_venue):
        return f"SEC submissions list the symbol on {sub_venue}; the ticker file still lists it on {venue}"
    d = _day(f["date"])
    lo, hi = (d - datetime.timedelta(days=CLOSING_8K_DAYS)).isoformat(), (d + datetime.timedelta(days=CLOSING_8K_DAYS)).isoformat()
    k8 = next((g for g in fl if _base_form(g) == "8-K" and lo <= g["date"] <= hi
               and {"2.01", "3.01"} <= set(str(g.get("items") or "").split(","))), None)
    if k8: return f"8-K {k8['accession']} ({k8['date']}, items 2.01 and 3.01) closed the deal; the ticker file still lists the symbol"
    f15 = next((g for g in fl if _base_form(g).startswith("15") and g["date"] > f["date"]), None)
    if f15: return f"Form {f15['form']} {f15['accession']} ({f15['date']}) followed it; the ticker file still lists the symbol"
    return None

SUCCESSOR_15_DAYS = 45        # a successor issuer notice this close before a Form 15 (or after it) makes it the predecessor's

def _base_form(f): return str(f["form"]).split("/")[0]

def _form15_skip(term, fl, info, equity_listed):
    """Why a Form 15 filed after the latest periodic report does not end the issuer's reporting, or None (it does).
    info: the Form 15's registrant and class (cover.form15_class), None when not read: then it ends it (the form's rule).
      - an employee benefit plan's Form 15 (a 401(k) plan registers its own plan interests): not the issuer's;
      - the same CIK filed a successor issuer notice (8-K12B, 8-K12G3) within SUCCESSOR_15_DAYS before it, or after it:
        the Form 15 deregisters the predecessor's class, and the CIK reports as the successor issuer;
      - it covers only a class that is not equity (debt, preferred, warrants, rights, units; its description names no
        equity class anywhere) while the issuer has an exchange-listed or OTC equity line: that class's registration
        ends, not the issuer's reporting."""
    if info and info.get("plan"):
        return f"{term['form']} {term['accession']} is an employee benefit plan's ({info.get('registrant') or info.get('title')})"
    floor = (_day(term["date"]) - datetime.timedelta(days=SUCCESSOR_15_DAYS)).isoformat()
    succ = next((f for f in fl if _base_form(f) in SUCCESSOR_FORMS and f["date"] >= floor), None)
    if succ:
        return (f"{term['form']} {term['accession']} deregisters the predecessor's class"
                + (f" ({info['title']})" if info and info.get("title") else "") + f"; successor issuer notice {succ['form']} {succ['accession']} ({succ['date']})")
    if info and info.get("title") and equity_listed and not CV.mentions_equity(info["title"]) \
            and not any(t in EQUITY_TYPES or t == "unknown" for t in info.get("types") or [info.get("security_type")]):
        return f"{term['form']} {term['accession']} covers {info['title']} only"
    return None

# an annual report is due this long after the fiscal year end (the longest of each form's deadlines: a non-accelerated 10-K
# filer's 90 days; a 20-F's four months); a Form NT 10-K or NT 20-F for that year adds 15 days (Rule 12b-25)
ANNUAL_DUE = {"10-K": ("days", 90), "20-F": ("months", 4)}
NT_DAYS = 15

def _add_months(d, n):
    """d plus n months; a month-end day stays a month-end day (a 20-F for the year ended June 30 is due by October 31)."""
    eom = lambda y, m: (datetime.date(y + m // 12, m % 12 + 1, 1) - datetime.timedelta(days=1)).day
    y, m = divmod(d.month - 1 + n, 12)
    y, m = d.year + y, m + 1
    last = eom(y, m)
    return datetime.date(y, m, last if d.day == eom(d.year, d.month) else min(d.day, last))

def annual_overdue(fl, as_of, fiscal_year_end):
    """{form, fiscal_year_end, due, latest_annual} when the annual report (10-K or 20-F, the form of the issuer's latest annual
    report) for the latest fiscal year that ended before as_of is not on file although its deadline (ANNUAL_DUE, plus NT_DAYS
    with a Form NT for that year) has passed; else None. fiscal_year_end: SEC's submissions fiscalYearEnd ("0630"). None too
    when the latest annual report's period does not fall on that fiscal year end (a changed fiscal year is not judged)."""
    if not fiscal_year_end or not re.fullmatch(r"\d{4}", str(fiscal_year_end)): return None
    as_of = _day(as_of)
    la = next((f for f in fl if f["form"] in ("10-K", "20-F", "10-KT") and f.get("period")), None)
    if not la: return None
    form = "20-F" if la["form"] == "20-F" else "10-K"
    mm, dd = int(str(fiscal_year_end)[:2]), int(str(fiscal_year_end)[2:])
    def fye(y):
        try: return datetime.date(y, mm, dd)
        except ValueError: return datetime.date(y, mm, 28) if mm == 2 else None
    end = fye(as_of.year)
    if end is None: return None
    if end >= as_of: end = fye(as_of.year - 1)
    lp = _day(la["period"])
    near = min(abs((x - lp).days) for x in (fye(lp.year - 1), fye(lp.year), fye(lp.year + 1)) if x)     # a 52/53-week year ends near it
    if lp >= end - datetime.timedelta(days=7) or near > 7: return None
    kind, n = ANNUAL_DUE[form]
    due = end + datetime.timedelta(days=n) if kind == "days" else _add_months(end, n)
    if any(str(f["form"]).startswith("NT " + form[:4]) and f.get("period") and abs((_day(f["period"]) - end).days) <= 7 for f in fl):
        due += datetime.timedelta(days=NT_DAYS)
    if as_of <= due: return None
    return dict(form=form, fiscal_year_end=end.isoformat(), due=due.isoformat(),
                latest_annual={k: la.get(k) for k in ("form", "date", "accession", "period")})

def reporting_from(fl, as_of, registered=False, form15=None, equity_listed=False, read_on=None, fiscal_year_end=None):
    """The reporting_status of an issuer from its filings fl (newest first; for a past date only those knowable then), at
    as_of: terminated (a Form 15 after the latest periodic report, unless _form15_skip shows it is not the issuer's
    reporting that ends: a benefit plan's, a predecessor's class, or only a non-equity class; form15(f) reads the
    form's registrant and class), reporting (a periodic report within REPORTING_DAYS), reports_not_current (an older
    one, or none with registration evidence: a Form 8-A, 10-12B/G, 8-K12B/G3, 20-F or 40-F registration, or
    registered=True: SEC's ticker file places a ticker on a national exchange), else not_registered (an RW or offering
    filings only, or nothing). Form 25 never sets this status and is never its cited filing. A reporting issuer whose
    annual report for its latest fiscal year is past due (annual_overdue, from SEC's fiscalYearEnd) carries overdue
    {form, fiscal_year_end, due, latest_annual}: a note, the status stays. read_on is not used (no status carries the day
    SEC's ticker file was read)."""
    as_of = _day(as_of)
    lp = next((f for f in fl if f["form"] in PERIODIC_FORMS), None)
    lpe = {k: lp[k] for k in ("form", "date", "accession")} if lp else None
    skipped = []
    for term in (f for f in fl if f["form"] in DEREG_FORMS and (lp is None or _key(f) > _key(lp))):
        why = _form15_skip(term, fl, form15(term) if form15 else None, equity_listed)
        if why:
            skipped.append(why); continue
        return dict(status="terminated", **_ev(term), latest_periodic=lpe,
                    note=f"{term['form']} filed after the latest periodic report" + (f" ({lp['form']} {lp['date']})" if lp else " (none on file)"))
    extra = "; ".join(skipped) or None
    if lp:
        if (as_of - _day(lp["date"])).days <= REPORTING_DAYS:
            od = annual_overdue(fl, as_of, fiscal_year_end)
            return dict(status="reporting", **_ev(lp), latest_periodic=lpe, note=extra, **({"overdue": od} if od else {}))
        return dict(status="reports_not_current", **_ev(lp), latest_periodic=lpe,
                    note=f"the latest periodic report ({lp['form']} {lp['date']}) is more than 15 months old" + (f"; {extra}" if extra else ""))
    reg = next((f for f in fl if f["form"] in REGISTRATION_FORMS), None)
    if reg or registered:
        how = f"{reg['form']} {reg['accession']}" if reg else f"a national-exchange ticker in {TICKERS_SOURCE}"
        return dict(status="reports_not_current", **(_ev(reg) if reg else dict(_BLANK, url=TICKERS_URL)), latest_periodic=None,
                    note=f"no 10-K, 10-Q, 20-F, 40-F, 10-KT or 10-QT on file; registered ({how})")
    w = next((f for f in fl if f["form"] in WITHDRAW_FORMS), None) or next((f for f in fl if f["form"].split("/")[0] in OFFERING_FORMS), None)
    rest = [f for f in fl if f["form"] not in DELIST_FORMS]
    if not w and rest:     # nothing to cite but the submissions: cite the latest filing on file, which is not a periodic report
        return dict(status="not_registered", **_ev(rest[0]), latest_periodic=None,
                    note=f"no periodic report or registration on file (SEC submissions; latest filing {rest[0]['form']} {rest[0]['date']})")
    if not w and fl:       # only Form 25 notices: they delist a class and do not decide the reporting status
        return dict(status="not_registered", **_ev(None), latest_periodic=None,
                    note="no periodic report or registration on file (SEC submissions hold only Form 25 delisting notices)")
    return dict(status="not_registered", **_ev(w), latest_periodic=None,
                note=("registration withdrawn" if w and w["form"] in WITHDRAW_FORMS else
                      f"only offering filings on file ({w['form']})" if w else "no periodic report or registration on file"))

def _iso(d): return d.isoformat() if isinstance(d, (datetime.date, datetime.datetime)) else (str(d)[:10] if d else None)

_PLACEHOLDER_CLASS = re.compile(r"^\s*(?:none|n/?a|not\s+applicable|-+)\s*\.?\s*$", re.I)

def _norm_cover(v, accession=None):
    """A cover as engine.ingestion.sec.cover.cover gives it; tests may pass a list of (title, symbols, exchange) tuples."""
    if not v: return None
    if isinstance(v, (list, tuple)): v = dict(classes=list(v))
    classes = []
    for x in v.get("classes") or []:
        if isinstance(x, (list, tuple)):
            title, sym, ex = (list(x) + [None, None, None])[:3]
            x = dict(title=title, symbols=CV.symbols(sym) if isinstance(sym, str) else [CV.sec_symbol(s) for s in sym or []],
                     exchange=ex, section="12b" if ex else "12g")
        x = dict(x)
        x.setdefault("symbols", []); x.setdefault("exchange", None); x.setdefault("section", "12b" if x.get("exchange") else "12g")
        x.setdefault("security_type", CV.classify(x.get("title")))
        if not x["symbols"] and _PLACEHOLDER_CLASS.match(str(x.get("title") or "")): continue    # "None", "N/A": no class registered
        classes.append(x)
    return dict(v, classes=classes, accession=v.get("accession") or accession, url=v.get("url"),
                document_type=v.get("document_type"))

def type_tickers(tickers, cv, exchanges=None):
    """{ticker: (cover class, basis)} for the tickers a cover page types: a class whose trading symbol is the ticker (in
    SEC's form: CODI PR A, CODIPRA and CODI-PA are the same preferred series), or the single-class case (the cover lists
    one class, with no trading symbol, and the CIK has one SEC ticker), or the one-left case (exchanges given: the only
    equity class on the cover has no trading symbol, no other equity class has one, and exactly one SEC ticker of the CIK is
    named by no class, on the class's exchange: AstraZeneca's "Ordinary Shares of 25c each" on NYSE beside its notes, and
    AZN). Other tickers are not typed (unknown): a cover symbol that differs from the ticker (a symbol changed after the
    cover page) does not type it."""
    classes = (cv or {}).get("classes") or []
    by = {}
    for cl in classes:
        for s in cl.get("symbols") or []:
            for k in (s, CV.symbol_key(s)):
                # a symbol a cover gives both a share class and the ADS that represents it (Ecopetrol's 20-F: "common shares"
                # and "American Depository Shares ..., each representing 20 common shares", both EC on NYSE) trades as the ADS
                if k not in by or (cl.get("security_type") == "ads" and by[k].get("security_type") in ("common", "ordinary")):
                    by[k] = cl
    out = {}
    for t in tickers:
        st = CV.sec_symbol(t)
        keys = [st, CV.symbol_key(t)]
        root, _, suf = st.partition("-")
        if suf.startswith("P"): keys.append(root + "PR" + suf[1:])     # CTA-PA is CTAPRA on a cover page
        cl = next((by[k] for k in keys if k in by), None)
        if cl: out[t] = (cl, "trading symbol on the cover page")
    # a class the cover flags as having no trading symbol (dei:NoTradingSymbolFlag) is not traded under any symbol in the
    # US: an OTC ticker of the CIK is not that class (Sinopec Shanghai Petrochemical's 20-F, 0001193125-23-116597: ADSs
    # flagged with no trading symbol; SPTJF, quoted OTC, stays of unknown type)
    if not out and len(tickers) == 1 and len(classes) == 1 and not classes[0].get("symbols") \
            and not (classes[0].get("no_trading_symbol") and exchanges is not None and otc_venue(exchanges[0])):
        out[tickers[0]] = (classes[0], "the only class on the cover page and the only SEC ticker of the CIK")
    eq = [cl for cl in classes if cl.get("security_type") in CV.EQUITY_TYPES]
    named = {k for cl in classes for s_ in cl.get("symbols") or [] for k in (s_, CV.symbol_key(s_))}
    if not out and len(tickers) == 1 and len(eq) == 1 and eq[0].get("symbols") \
            and not ({CV.sec_symbol(tickers[0]), CV.symbol_key(tickers[0])} & named):
        # one SEC ticker, and one equity class on the cover under another symbol (the symbol before a change of ticker,
        # or before a move to OTC): Innovative Solutions & Support's 10-Q cover still reads ISSC, SEC's ticker file IA
        out[tickers[0]] = (eq[0], f"the only equity class on the cover page (cover symbol {', '.join(eq[0]['symbols'])}, "
                                  "not SEC's ticker now) and the only SEC ticker of the CIK")
    if not out and len(tickers) == 1 and not classes and cv is not None and exchanges is not None \
            and otc_venue(exchanges[0]) and re.fullmatch(r"[A-Z]{4}|[A-Z]{4}[FQ]", CV.sec_symbol(tickers[0]) or ""):
        # a 12(g) or 15(d) filer: its periodic report's cover registers no class under 12(b) and names no 12(g) title, and
        # SEC's ticker file gives the CIK one plain OTC symbol (no warrant, unit, right or preferred suffix): its common stock
        out[tickers[0]] = (dict(title=None, symbols=[], exchange=None, section="12g", security_type="common"),
                           "inferred: the only SEC ticker of the CIK, quoted OTC with a plain symbol, and the cover page of its periodic "
                           "report registers no class under section 12(b)")
    if exchanges is not None:
        ex = dict(zip(tickers, exchanges))
        left = [t for t in tickers if t not in out]
        if len(left) == 1 and len(eq) == 1 and not eq[0].get("symbols") and eq[0].get("section") == "12b" \
                and _venue_key(eq[0].get("exchange")) and _venue_key(eq[0].get("exchange")) == _venue_key(ex.get(left[0])):
            out[left[0]] = (eq[0], "the only equity class on the cover page (no trading symbol given) and the only SEC ticker of "
                                   "the CIK no cover class names, on the same exchange")
        # the only equity class on the cover under a symbol that is none of the CIK's SEC tickers (a former symbol), and
        # exactly one SEC ticker of the CIK on that class's exchange that no cover class names: WISeKey's ADSs (cover WKEY,
        # SEC's ticker file WQEY on Nasdaq beside an OTC line)
        if not any(out.get(t, (None,))[0] in eq for t in out) and len(eq) == 1 and eq[0].get("symbols") and eq[0].get("section") == "12b" \
                and not ({k for t in tickers for k in (CV.sec_symbol(t), CV.symbol_key(t))} & set(eq[0]["symbols"] + [CV.symbol_key(x) for x in eq[0]["symbols"]])):
            same = [t for t in tickers if t not in out and _venue_key(eq[0].get("exchange")) and _venue_key(ex.get(t)) == _venue_key(eq[0].get("exchange"))]
            if len(same) == 1:
                out[same[0]] = (eq[0], f"the only equity class on the cover page (cover symbol {', '.join(eq[0]['symbols'])}, not an SEC "
                                       "ticker of the CIK now) and the only SEC ticker of the CIK on that exchange")
    return out

def _venue_key(e):
    """'NYSE' for NYSE (not its American or Arca markets), 'NASDAQ' for any Nasdaq US tier, else the name upper-cased; '' for none."""
    e = str(e or "").strip().upper()
    if not e: return ""
    if e.startswith("NASDAQ"): return "NASDAQ"
    return re.sub(r"[^A-Z]", "", e)

def _src(cv, basis=None):
    return dict(form=cv.get("form"), date=cv.get("date"), accession=cv.get("accession"), url=cv.get("url"),
                **({"basis": basis} if basis else {})) if cv else None

# dei:SecurityExchangeName codes of the NYSE group's markets (as cover pages give them) and the names pages show
COVER_NYSE_MARKETS = {"NYSE": "NYSE", "NYSEAMER": "NYSE American", "NYSEAMERICAN": "NYSE American", "NYSEMKT": "NYSE American",
                      "AMEX": "NYSE American", "NYSEARCA": "NYSE Arca", "ARCA": "NYSE Arca", "NYSECHX": "NYSE Chicago",
                      "NYSENAT": "NYSE National"}

def cover_exchange(ticker_file_exchange, cover_code):
    """The exchange an exchange-listed class is shown on. SEC's ticker file names every market of the NYSE group "NYSE"; the
    cover page that types the class names the market (dei:SecurityExchangeName): NYSEAMER is "NYSE American", NYSEARCA
    "NYSE Arca", NYSE "NYSE". The cover's market when the ticker file says NYSE and the cover names a NYSE market; otherwise
    the ticker file's exchange (a cover naming no exchange, or another exchange group, which a later move would explain)."""
    tf = str(ticker_file_exchange or "").strip()
    code = re.sub(r"[^A-Z]", "", str(cover_code or "").upper())
    if tf.upper() == "NYSE" and code in COVER_NYSE_MARKETS: return COVER_NYSE_MARKETS[code]
    return ticker_file_exchange

def _row_listing(ex, subex):
    """(listing, exchange, source) of one SEC ticker row: the ticker file's exchange; when it gives none, the exchange the
    CIK's submissions JSON gives the same symbol; else none."""
    if national_exchange(ex): return "exchange_listed", ex, TICKERS_SOURCE
    if otc_venue(ex): return "otc", ex, TICKERS_SOURCE
    if national_exchange(subex): return "exchange_listed", subex, "SEC submissions (the ticker file gives no exchange)"
    if otc_venue(subex): return "otc", subex, "SEC submissions (the ticker file gives no exchange)"
    return "none", ex, TICKERS_SOURCE + " (no exchange)"

def _words(t): return {w for w in re.sub(r"[^a-z0-9 ]", " ", str(t or "").lower()).split() if len(w) > 2}

def _match_class(k, classes):
    """The cover class a Form 25's class description names: same security type, then the most shared title words."""
    if not k: return None
    same = [cl for cl in classes if cl.get("security_type") == k.get("security_type")]
    if not same: return None
    return max(same, key=lambda cl: len(_words(cl.get("title")) & _words(k.get("title"))))

# legal-form words left out of a company name when names are compared for a successor (re-domicile, merger into a new
# registrant); dotted abbreviations are joined first (S.A. -> SA)
LEGAL_WORDS = {"INC", "INCORPORATED", "CORP", "CORPORATION", "CO", "COMPANY", "LTD", "LIMITED", "PLC", "SA", "NV", "AG", "SE",
               "LLC", "LP", "BV", "THE", "DE", "CV", "SAB", "SPA", "AB", "ASA", "OYJ", "KK", "GMBH"}

def name_key(name):
    """A company name for comparison: upper case, dotted abbreviations joined, punctuation dropped, legal-form words
    (LEGAL_WORDS) left out. "CBAK Energy Technology, Inc." and "CBAK Energy Technology Ltd" give the same key; "" for none."""
    s = re.sub(r"\b([A-Za-z])\.\s?(?=[A-Za-z]\b\.?)", r"\1", str(name or ""))      # S.A. -> SA., N.V. -> NV.
    s = s.upper().replace("&", " AND ")
    words = [w for w in re.sub(r"[^A-Z0-9 ]", " ", s).split() if w not in LEGAL_WORDS]
    return " ".join(words)

SUCCESSOR_NAME_DAYS = 365     # a former SEC name counts for a successor only if given up this close to the status filing

def _cache_day(url):
    """The day the local SEC cache last stored url (engine.ingestion.sec.http), or None."""
    try:
        import hashlib
        from engine.ingestion.sec import http
        return datetime.date.fromtimestamp(os.path.getmtime(os.path.join(http.CACHE, hashlib.sha1(url.encode()).hexdigest() + ".gz")))
    except Exception:
        return None

class Identity:
    """SEC identity for many CIKs from one read of the ticker file.
    rows         [[cik, name, ticker, exchange], ...] or dicts with those keys, in file order (None: read TICKERS_URL)
    submissions  {cik: json} or a function cik -> json or None (None: read data.sec.gov)
    covers       cover pages: {accession: cover} or {cik: cover} (a cover: engine.ingestion.sec.cover's dict, or a list of
                 (title, symbols, exchange) tuples), or a function (cik, accession) -> cover. None: read through fetch, or,
                 when rows are given without fetch (tests), no cover is known (every ticker "unknown").
    form25       {accession: {title}} or a function (cik, accession) -> {title, security_type}; None: as covers.
    form15       {accession: {registrant, title, plan}} or a function (cik, accession) -> the same (the registrant and the
                 class a Form 15 covers, engine.ingestion.sec.cover.form15_class); None: as covers.
    rows_read_on the day SEC's ticker file was read (default: the day the local cache stored it); status_at does not use the
                 file for an earlier date.
    fallback     when TICKERS_URL cannot be read, read COMPANY_TICKERS_URL (CIK to ticker, exchanges unknown); without it an
                 unreadable ticker file raises IdentityUnavailable.
    today        the date "reporting" is measured from (default: the run date); no status carries it."""
    def __init__(self, rows=None, submissions=None, fetch=None, today=None, fallback=False, covers=None, form25=None,
                 rows_read_on=None, form15=None):
        self._rows, self._subs, self._fetch, self.today, self._fallback = rows, submissions, fetch, today, fallback
        self._covers, self._f25, self._f15 = covers, form25, form15
        self._read_docs = not (rows is not None and fetch is None)
        self.rows_read_on = _day(rows_read_on)
        self._by_cik = self._by_t = self._by_name = self._by_tf = None
        self.exchanges_known, self.source = True, TICKERS_SOURCE
        self._sub_cache, self._pending, self._cover_cache, self._f25_cache, self._f15_cache, self._rec = {}, {}, {}, {}, {}, {}
        self._lock = threading.Lock()

    def _get(self, url):
        f = self._fetch
        return f(url) if f is not None else fetch_doc(url)

    def _as_of(self, today=None):
        return _day(today or self.today) or datetime.date.today()

    def _load(self):
        if self._by_cik is not None: return
        with self._lock:                         # discovery reads profiles in threads; one read of the ticker file
            if self._by_cik is None: self._read()

    def _read_rows(self):
        try:
            d = json.loads(self._get(TICKERS_URL))
            rows = d["data"] if d.get("fields", ["cik", "name", "ticker", "exchange"])[:4] == ["cik", "name", "ticker", "exchange"] \
                else [[x[d["fields"].index(k)] for k in ("cik", "name", "ticker", "exchange")] for x in d["data"]]
            if self.rows_read_on is None: self.rows_read_on = _cache_day(TICKERS_URL)
            return rows
        except Exception as e:
            if not self._fallback: raise IdentityUnavailable(f"could not read {TICKERS_URL}: {e}")
            first = e
        try:
            d = json.loads(self._get(COMPANY_TICKERS_URL))
            rows = [[r["cik_str"], r.get("title"), r.get("ticker"), None] for r in (d.values() if isinstance(d, dict) else d)]
        except Exception as e:
            raise IdentityUnavailable(f"could not read {TICKERS_URL} ({first}) or {COMPANY_TICKERS_URL} ({e})")
        self.exchanges_known, self.source = False, COMPANY_TICKERS_SOURCE
        if self.rows_read_on is None: self.rows_read_on = _cache_day(COMPANY_TICKERS_URL)
        return rows

    def _read(self):
        rows = self._rows if self._rows is not None else self._read_rows()
        by_cik, by_t, by_name, by_tf = {}, {}, {}, {}
        for r in rows:
            cik, name, t, ex = (r.get("cik"), r.get("name"), r.get("ticker"), r.get("exchange")) if isinstance(r, dict) else tuple(r[:4])
            cik, t = _cik(cik), (t or "").strip().upper()
            if not cik or not t: continue
            e = by_cik.setdefault(cik, dict(cik=cik, name=name, tickers=[], exchanges=[]))
            if t not in e["tickers"]: e["tickers"].append(t); e["exchanges"].append(ex)
            by_t.setdefault(t, dict(cik=cik, name=name, exchange=ex))
            k = name_key(name)
            if k: by_name.setdefault(k, [])
            if k and cik not in by_name[k]: by_name[k].append(cik)
            k = ticker_file_key(name)
            if k: by_tf.setdefault(k, [])
            if k and cik not in by_tf[k]: by_tf[k].append(cik)
        self._by_cik, self._by_t, self._by_name, self._by_tf = by_cik, by_t, by_name, by_tf

    def table(self):
        """{cik: {cik, name, tickers, exchanges}} for every CIK in the ticker file (file order), copied; no pending check."""
        self._load()
        return {c: dict(e, tickers=list(e["tickers"]), exchanges=list(e["exchanges"])) for c, e in self._by_cik.items()}

    def pending(self, cik):
        """True when every SEC row of cik has no exchange and its submissions show no 10-K, 10-Q, 20-F, 40-F, 10-KT or 10-QT
        (amendments included): a proposed listing. False when an exchange is named, the exchanges are unknown (fallback), or
        the submissions cannot be read (nothing is assumed)."""
        self._load()
        c = _cik(cik)
        if c in self._pending: return self._pending[c]
        e = self._by_cik.get(c)
        out = False
        if e and self.exchanges_known and not any(x for x in e["exchanges"]):
            sub = self.submissions(c)
            out = bool(sub) and latest_periodic(sub) is None
        self._pending[c] = out
        return out

    def _ident(self, cik):
        """The SEC rows of cik in file order: {cik, name, tickers, exchanges, proposed, pending}."""
        self._load()
        c = _cik(cik)
        e = self._by_cik.get(c) or dict(cik=c, name=None, tickers=[], exchanges=[])
        if e["tickers"] and self.pending(c):
            return dict(cik=c, name=e["name"], tickers=[], exchanges=[], proposed=list(e["tickers"]), pending=True)
        return dict(e, tickers=list(e["tickers"]), exchanges=list(e["exchanges"]), proposed=[], pending=False)

    def identity(self, cik):
        """{cik, name, tickers, exchanges, proposed, pending, equity_ticker}: the US tickers SEC's ticker file gives cik, the
        equity ticker first (when there is one), then the other rows in file order. A pending CIK has no tickers (its symbols
        are in proposed). An exchange is the market the cover page that types the class names when the ticker file says
        only "NYSE" (cover_exchange: NYSE American, NYSE Arca)."""
        idn = self._ident(cik)
        rec = self.record(idn["cik"]) if idn["tickers"] else None
        eq = rec["equity_ticker"] if rec else None
        if rec:
            named = dict(zip(rec["tickers"], rec["exchanges"]))
            idn["exchanges"] = [named.get(t, x) for t, x in zip(idn["tickers"], idn["exchanges"])]
        if eq in idn["tickers"]:
            i = idn["tickers"].index(eq)
            idn["tickers"].insert(0, idn["tickers"].pop(i)); idn["exchanges"].insert(0, idn["exchanges"].pop(i))
        return dict(idn, equity_ticker=eq)

    def owner(self, ticker):
        """{cik, name, exchange} of the CIK SEC's ticker file gives ticker to (pending=True when that CIK is pending), or None."""
        self._load()
        o = self._by_t.get(sec_symbol(ticker))
        if not o: return None
        return dict(o, pending=True) if self.pending(o["cik"]) else dict(o)

    def owns(self, cik, ticker):
        """True when SEC's ticker file gives ticker to cik as a listing (a pending CIK's proposed symbol is not one)."""
        o = self.owner(ticker)
        return bool(o) and o["cik"] == _cik(cik) and not o.get("pending")

    def submissions(self, cik):
        c = _cik(cik)
        if c in self._sub_cache: return self._sub_cache[c]
        s = self._subs
        if isinstance(s, dict): out = s.get(c) or s.get(str(c).zfill(10))
        elif callable(s): out = s(c)
        else:
            try:
                b = self._get(submissions_url(c))
                out = json.loads(b) if b else None
            except Exception:
                out = None
        self._sub_cache[c] = out
        return out

    # ------------------------------------------------------------ cover pages and Form 25 classes
    def cover_of(self, cik, accession, latest=False):
        """The cover page securities of one filing (engine.ingestion.sec.cover.cover), or None. latest: the filing is the
        CIK's latest periodic report (a test cover passed by CIK applies to it)."""
        c = _cik(cik)
        k = (c, accession, latest)
        if k in self._cover_cache: return self._cover_cache[k]
        src, v = self._covers, None
        if isinstance(src, dict):
            v = _norm_cover(src.get(accession), accession) or (_norm_cover(src.get(c), accession) if latest else None)
        elif callable(src):
            v = _norm_cover(src(c, accession), accession)
        if v is None and src is None and self._read_docs and accession:
            v = _norm_cover(CV.cover(c, accession, self._get), accession)
        self._cover_cache[k] = v
        return v

    def _cover_for(self, c, fl, latest=False):
        """The cover page that types the CIK's securities: that of the latest periodic report in fl (not an amendment); when
        it names no class (a 10-Q without the 12(b) table), that of the latest annual report."""
        lp = next((f for f in fl if f["form"] in PERIODIC_FORMS), None)
        cv = self.cover_of(c, lp["accession"], latest) if lp else None
        if cv: cv = dict(cv, form=lp["form"], date=lp["date"], knowable_at=lp["knowable_at"])
        if not (cv and cv["classes"]):
            an = next((f for f in fl if f["form"] in ANNUAL_FORMS and (not lp or f["accession"] != lp["accession"])), None)
            ca = self.cover_of(c, an["accession"]) if an else None
            if ca and ca["classes"]: cv = dict(ca, form=an["form"], date=an["date"], knowable_at=an["knowable_at"])
        if cv is None and latest and not fl and isinstance(self._covers, dict) and self._covers.get(c):
            cv = dict(_norm_cover(self._covers[c]), form=None, date=None, knowable_at=None)
        return self._ads_typed(c, fl, cv)

    def _ads_typed(self, c, fl, cv):
        """cv with a 20-F's US-listed common or ordinary class typed "ads" when the main document's cover page says that class
        is registered "not for trading, but only in connection with the listing of American Depositary Shares" (cover.
        ads_footnote): the symbol the cover gives it trades as the ADS (TSMC's 20-F lists only "Common Shares*" with TSM on
        NYSE). Read only for a 20-F whose cover types no ADS line, from the first megabyte and a half of the document
        (http.fetch_head); a document that cannot be read leaves cv as it is."""
        if not cv or not self._read_docs or str(cv.get("form") or "").split("/")[0] != "20-F": return cv
        cls = cv.get("classes") or []
        if any(cl.get("security_type") == "ads" for cl in cls): return cv
        hit = [i for i, cl in enumerate(cls) if cl.get("security_type") in ("common", "ordinary") and cl.get("symbols")
               and us_exchange(str(cl.get("exchange") or ""))]
        f = next((f for f in fl if f.get("accession") == cv.get("accession")), None)
        if not hit or not f or not f.get("doc"): return cv
        url = CV.filing_base(c, f["accession"]) + f["doc"]
        k = ("ads", c, f["accession"])
        if k not in self._cover_cache:
            try:
                from engine.ingestion.sec import http as H
                head = self._fetch(url)[:H.HEAD_BYTES] if self._fetch is not None else H.fetch_head(url)
                self._cover_cache[k] = CV.ads_footnote(head)
            except Exception:
                self._cover_cache[k] = None
        note = self._cover_cache[k]
        if not note: return cv
        cls = [dict(cl, security_type="ads", ads_basis=f"cover-page footnote of {f['form']} {f['accession']}: {note}") if i in hit else cl
               for i, cl in enumerate(cls)]
        return dict(cv, classes=cls)

    def form25_of(self, cik, accession, doc=None):
        """{title, security_type, url} of the class a Form 25 removes (engine.ingestion.sec.cover.form25_class), or None."""
        c = _cik(cik)
        k = (c, accession)
        if k in self._f25_cache: return self._f25_cache[k]
        src, v = self._f25, None
        if isinstance(src, dict): v = src.get(accession)
        elif callable(src): v = src(c, accession)
        if v is None and src is None and self._read_docs:
            v = CV.form25_class(c, accession, self._get, doc)
        if v is not None:
            v = dict(v); v.setdefault("types", CV.form25_types(v.get("title")))
            v.setdefault("security_type", next((t for t in v["types"] if t in EQUITY_TYPES), v["types"][0]))
            v.setdefault("url", CV.form25_url(c, accession))
        self._f25_cache[k] = v
        return v

    def form15_of(self, cik, accession, doc=None):
        """{registrant, title, types, security_type, plan, url} of a Form 15 (engine.ingestion.sec.cover.form15_class), or None."""
        c = _cik(cik)
        k = (c, accession)
        if k in self._f15_cache: return self._f15_cache[k]
        src, v = self._f15, None
        if isinstance(src, dict): v = src.get(accession)
        elif callable(src): v = src(c, accession)
        if v is None and src is None and self._read_docs:
            v = CV.form15_class(c, accession, self._get, doc)
        if v is not None:
            v = dict(v); v.setdefault("types", CV.form25_types(v.get("title")) if v.get("title") else ["unknown"])
            v.setdefault("security_type", next((t for t in v["types"] if t in EQUITY_TYPES), v["types"][0]))
            v.setdefault("plan", bool(CV.PLAN.search(v.get("registrant") or "") or CV.PLAN.search(v.get("title") or "")))
        self._f15_cache[k] = v
        return v

    def _delisted_classes(self, c, fl, cv, current, no_rows):
        """Classes a Form 25 or 25-NSE removed: ([{ticker (the symbol the cover page gives the class, if any), exchange,
        listing "delisted", security_type, title, listing_source (the Form 25), type_source}], unread). Read: the newest
        MAX_FORM25 filed since FORM25_YEARS before the cover page used (one year for a CIK with no SEC ticker left, which then
        also counts the newest Form 25s when there is no cover page). current: {symbol: (ticker-file venue, submissions venue)}
        of the CIK's SEC ticker rows. A class whose symbol SEC still lists for the CIK is not delisted (it moved venue, was
        listed again, or passed to a successor issuer) unless ticker_file_lags says the ticker file is behind the filings: then
        the entry carries ticker_file_lags (the reason), and record() drops or corrects the stale row. unread: the Form 25
        filings whose class could not be read."""
        out, unread = [], []
        cd = _day((cv or {}).get("date"))
        floor = (cd - datetime.timedelta(days=365 if no_rows else 365 * FORM25_YEARS)).isoformat() if cd else None
        f25 = [f for f in fl if f["form"] in DELIST_FORMS and (floor is None or f["date"] >= floor) and not transfer_of(f, fl)]
        if floor is None and not no_rows: f25 = []
        for f in f25[:MAX_FORM25 if cd else 3]:
            k = self.form25_of(c, f["accession"], f.get("doc"))
            if not k:
                unread.append(f); continue
            cl = _match_class(k, (cv or {}).get("classes") or [])
            sym = (cl.get("symbols") or [None])[0] if cl else None
            lag = None
            if sym and sym in current:
                lag = ticker_file_lags(f, fl, *current[sym]) if k["security_type"] in EQUITY_TYPES else None
                if not lag: continue
            e = dict(ticker=sym, exchange=cl.get("exchange") if cl else None, listing="delisted", security_type=k["security_type"],
                     title=k.get("title"), listing_source=_ev(f), class_source=k.get("url"),
                     type_source=_src(cv, "class named by the Form 25 and the cover page") if cl else None)
            if lag: e["ticker_file_lags"] = lag
            if not any((x["ticker"], x["security_type"], x["title"]) == (e["ticker"], e["security_type"], e["title"]) for x in out):
                out.append(e)
        return out, unread

    # ------------------------------------------------------------ the record
    def record(self, cik, today=None, sub=None, successor=True):
        """The full identity of cik now: {cik, name, tickers, exchanges, proposed, pending, reporting_status, securities,
        listing_status, equity_ticker, equity_reason, successor, known}. reporting_status is None when the submissions were
        not read (nothing is assumed); known is False when SEC's files give nothing at all for the CIK (no ticker, no
        submissions)."""
        as_of = self._as_of(today)
        c = _cik(cik)
        k = (c, as_of, successor, sub is not None)
        if k in self._rec: return self._rec[k]
        idn = self._ident(c)
        s = sub if sub is not None else self.submissions(c)
        fl = filings_of(c, s) if s else []
        cv = self._cover_for(c, fl, latest=True)
        subex = {str(t).upper(): x for t, x in zip((s or {}).get("tickers") or [], (s or {}).get("exchanges") or [])}
        typed = type_tickers(idn["tickers"], cv, idn["exchanges"])
        secs = []
        named = {}                # the market a cover page names for a class the ticker file puts on "NYSE" (cover_exchange)
        for t, ex in zip(idn["tickers"], idn["exchanges"]):
            lst, vx, lsrc = _row_listing(ex, subex.get(t))
            cl, basis = typed.get(t, (None, None))
            if cl and lst == "exchange_listed" and cover_exchange(vx, cl.get("exchange")) != vx:
                vx = named[t] = cover_exchange(vx, cl.get("exchange"))
                lsrc += f"; market named on the cover page of {cv.get('form')} {cv.get('accession')}" if cv and cv.get("accession") else ""
            secs.append(dict(ticker=t, exchange=vx, listing=lst, security_type=cl["security_type"] if cl else "unknown",
                             title=cl["title"] if cl else None, listing_source=lsrc, type_source=_src(cv, basis) if cl else None))
        for t in idn["proposed"]:
            cl, basis = type_tickers(idn["proposed"], cv).get(t, (None, None))
            secs.append(dict(ticker=t, exchange=None, listing="pending", security_type=cl["security_type"] if cl else "unknown",
                             title=cl["title"] if cl else None, listing_source=TICKERS_SOURCE + " (no exchange; no periodic report on file)",
                             type_source=_src(cv, basis) if cl else None))
        venues = {x["ticker"]: (x["exchange"] if x["listing"] == "exchange_listed" else None, subex.get(x["ticker"])) for x in secs}
        gone_secs, unread = self._delisted_classes(c, fl, cv, {t: venues.get(t, (None, None)) for t in idn["tickers"]},
                                                   not idn["tickers"] and not idn["proposed"])
        for g in gone_secs:       # the ticker file still lists a symbol whose class the filings show delisted (ticker_file_lags)
            if not g.get("ticker_file_lags"): continue
            for x in [x for x in secs if x["ticker"] == g["ticker"] and x["listing"] == "exchange_listed"]:
                sv = subex.get(x["ticker"])
                if otc_venue(sv):
                    x.update(listing="otc", exchange=sv, listing_source=f"SEC submissions ({g['ticker_file_lags']})")
                    named[x["ticker"]] = sv
                else:
                    secs.remove(x); named[x["ticker"]] = None
        secs += gone_secs
        listed_now = any(x["listing"] == "exchange_listed" for x in secs)
        eq_now = any(x["listing"] in ("exchange_listed", "otc") and x["security_type"] in EQUITY_TYPES for x in secs)
        rep = reporting_from(fl, as_of, registered=listed_now, form15=lambda f: self.form15_of(c, f["accession"], f.get("doc")),
                             equity_listed=eq_now, fiscal_year_end=(s or {}).get("fiscalYearEnd")) if s else None
        ls = self._equity(c, idn, s, fl, cv, secs, successor, unread)
        out = dict(cik=c, name=idn["name"] or (s or {}).get("name"), tickers=list(idn["tickers"]),
                   exchanges=[named.get(t, x) for t, x in zip(idn["tickers"], idn["exchanges"])],
                   proposed=list(idn["proposed"]), pending=idn["pending"], reporting_status=rep, securities=secs,
                   listing_status=ls, equity_ticker=ls.get("ticker") if ls["status"] in ("exchange_listed", "otc") else None,
                   equity_reason=ls.get("reason"), successor=ls.get("successor"), known=bool(idn["tickers"] or idn["proposed"] or s))
        eq = out["equity_ticker"]
        if eq in out["tickers"]:
            i = out["tickers"].index(eq)
            out["tickers"].insert(0, out["tickers"].pop(i)); out["exchanges"].insert(0, out["exchanges"].pop(i))
        self._rec[k] = out
        return out

    def _equity(self, c, idn, s, fl, cv, secs, with_successor, unread=()):
        """The issuer-level listing_status: the equity class's listing (see the module docstring), with reason."""
        tf = TICKERS_URL if self.exchanges_known else COMPANY_TICKERS_URL
        base = dict(scope=EQUITY_SCOPE, ticker=None, former_ticker=None, security_type=None, title=None, **_BLANK, evidence=[],
                    reason=None, source=self.source + ("; SEC submissions" if s else "; submissions not read"))
        lines = [dict(ticker=x["ticker"], security_type=x["security_type"], listing=x["listing"]) for x in secs
                 if x["listing"] in ("exchange_listed", "otc", "none")]
        if idn["pending"]:
            return dict(base, status="pending", url=TICKERS_URL, proposed=list(idn["proposed"]), reason="EQUITY_PENDING",
                        source=TICKERS_SOURCE + " (no exchange) and SEC submissions (no periodic report)")
        eq = [x for x in secs if x["listing"] in ("exchange_listed", "otc", "none") and x["security_type"] in EQUITY_TYPES]
        pick = next((x for x in eq if x["listing"] == "exchange_listed"), None) or next((x for x in eq if x["listing"] == "otc"), None)
        if pick:
            ts = pick["type_source"] or {}
            # each fact cites its own source: the form, accession, date and url are the cover page that types the class;
            # the exchange listing itself is SEC's ticker file (listing_url), which carries no date
            return dict(base, status=pick["listing"], ticker=pick["ticker"], exchange=pick["exchange"], security_type=pick["security_type"],
                        title=pick["title"], form=ts.get("form"), date=ts.get("date"), accession=ts.get("accession"),
                        knowable_at=(cv or {}).get("knowable_at"), url=(ts.get("url") if ts.get("accession") and ts.get("url") else tf),
                        listing_url=tf, type_url=ts.get("url"), type_basis=ts.get("basis"),
                        evidence=[dict(ts, what="security type (cover page)")] if ts else [])
        # a fact read from SEC's ticker file carries no date (the day the file was read is not the date of any filing; a rebuild
        # on the same SEC data writes the same status): the vintage of the file is the run's, not the company's
        if eq:     # an equity class SEC lists with no exchange
            x = eq[0]
            return dict(base, status="none", ticker=x["ticker"], security_type=x["security_type"], title=x["title"], url=tf,
                        reason="EQUITY_NOT_LISTED", note=f"{TICKERS_SOURCE} gives {x['ticker']} no exchange", lines=lines)
        gone = next((x for x in secs if x["listing"] == "delisted" and x["security_type"] in EQUITY_TYPES), None)
        no_rows = not idn["tickers"]
        if not gone and no_rows:
            if unread and not any(x["listing"] == "delisted" for x in secs):
                q = next((cl for cl in (cv or {}).get("classes") or [] if cl["security_type"] in EQUITY_TYPES), None)
                gone = dict(ticker=(q["symbols"] or [None])[0] if q else None, security_type="unknown", title=None,
                            listing_source=_ev(unread[0]), how=f"{unread[0]['form']} (class not read), and SEC's ticker file no longer lists the CIK")
            if not gone:
                e8 = next((f for f in fl if f["form"] == "8-K" and "3.01" in _items(f["items"]) and not transfer_of(f, fl)), None)
                if e8:
                    q = next((cl for cl in (cv or {}).get("classes") or [] if cl["security_type"] in EQUITY_TYPES), None)
                    gone = dict(ticker=(q["symbols"] or [None])[0] if q else None, security_type=q["security_type"] if q else "unknown",
                                title=q["title"] if q else None, listing_source=_ev(e8), how="8-K item 3.01, and SEC's ticker file no longer lists the CIK")
        succ = None
        if with_successor and (gone or no_rows) and s:
            last = next((f for f in fl if f["form"] in DELIST_FORMS + DEREG_FORMS + WITHDRAW_FORMS
                         or (f["form"] == "8-K" and _items(f["items"]) & {"3.01", "2.01"})), None)
            since = (gone or {}).get("listing_source", {}).get("date") or (last or {}).get("date")
            syms = [gone["ticker"]] if gone and gone.get("ticker") else []
            syms += [sym for cl in (cv or {}).get("classes") or [] if cl["security_type"] in EQUITY_TYPES for sym in cl["symbols"]]
            succ = self.successor(c, s, since, extra_tickers=syms)
        unverified = bool(succ) and not succ.get("verified")
        if gone:
            ls = gone["listing_source"]
            return dict(base, status="delisted", former_ticker=gone.get("ticker"), security_type=gone["security_type"], title=gone.get("title"),
                        **ls, evidence=[dict(ls, what=gone.get("how") or "Form 25: " + (gone.get("title") or "class not read"))],
                        reason="EQUITY_UNRESOLVED" if unverified else "EQUITY_DELISTED", lines=lines,
                        **({"successor": succ, "note": succ_note(succ)} if succ else {}))
        if not no_rows:
            # the filing consulted: the cover page of the latest periodic report, which types none of the CIK's SEC lines as its
            # equity (with no cover page, nothing is cited: the status rests on SEC's ticker file alone)
            cev = dict(form=cv.get("form"), date=cv.get("date"), accession=cv.get("accession"), knowable_at=cv.get("knowable_at"),
                       url=cv.get("url")) if cv and cv.get("accession") else dict(_BLANK, url=tf)
            return dict(base, status="unresolved", **cev, reason="EQUITY_UNRESOLVED", lines=lines,
                        evidence=[dict(cev, what="cover page of the latest periodic report (no SEC line typed as the equity)")] if cv and cv.get("accession") else [],
                        note="no SEC ticker of the CIK is typed common, ordinary, ADS or LP units on a cover page"
                             + ("" if s else " (its submissions, and so its cover pages, were not read)"))
        if not s:
            return dict(base, status="none", url=None, source="no SEC ticker; submissions not read")
        # no SEC ticker: the filings that explain it, newest first (an 8-A registering a class for an exchange listing, an RW
        # withdrawing a registration statement, a Form 25, an 8-K item 2.01); the newest is the cited evidence, SEC's ticker file
        # (no ticker for the CIK) the secondary one
        evs = [f for f in fl if f["form"] in LISTING_EVENT_FORMS or (f["form"] == "8-K" and "2.01" in _items(f["items"]))][:3]
        tf_ev = dict(_BLANK, url=tf, what=f"no ticker for the CIK in {self.source}")
        note = ("listing filings on file: " + ", ".join(f"{f['form']} {f['accession']} ({f['date']}; {LISTING_EVENT_WORDS.get(f['form'], 'item 2.01')})"
                                                       for f in evs)) if evs else None
        return dict(base, status="none", **(_ev(evs[0]) if evs else dict(_BLANK, url=tf)),
                    evidence=[dict(_ev(f), what=LISTING_EVENT_WORDS.get(f["form"], "8-K item 2.01")) for f in evs] + [tf_ev],
                    reason="EQUITY_UNRESOLVED" if unverified else "EQUITY_NOT_LISTED",
                    **({"successor": succ, "note": succ_note(succ)} if succ else ({"note": note} if note else {})))

    def successor(self, cik, sub, since=None, extra_tickers=()):
        """{cik, name, ticker, url, basis, verified, verification} of the one other CIK in SEC's ticker file that now holds
        this CIK's SEC name or its latest former SEC name (submissions formerNames, the newest "to" date), tried in that
        order, or else, when the first word of the names agrees, a former ticker (submissions tickers, and extra_tickers:
        the equity symbols its cover page gave). basis says which SEC field matched. None when there is none, or when a name
        or the tickers point to more than one CIK. The former name counts only when the CIK gave it up within
        SUCCESSOR_NAME_DAYS before since (the date of the filing that decides its status) or later; with no such date it is
        not used (Liberty Media Corp, a former name of CIK 1355096 until 2011, is CIK 1560385). verified: SEC filings
        establish both the successor issuer (the successor filed an 8-K12B or 8-K12G3) and that its ticker is its equity (a
        cover page types it common, ordinary, ads or lp_units); otherwise it is a candidate, not verified."""
        self._load()
        c, s = _cik(cik), sub or {}
        former = sorted((x for x in s.get("formerNames") or [] if isinstance(x, dict) and x.get("name")),
                        key=lambda x: str(x.get("to") or ""), reverse=True)[:1]
        floor = (datetime.date.fromisoformat(str(since)[:10]) - datetime.timedelta(days=SUCCESSOR_NAME_DAYS)).isoformat() if since else None
        former = [x for x in former if floor and str(x.get("to") or "")[:10] >= floor]
        names = [(s.get("name"), "SEC name")] + [(x["name"], f"former SEC name (to {str(x.get('to') or '')[:10]})") for x in former]
        listed = lambda xs: sorted({x for x in xs if x != c and self._ident(x)["tickers"]})
        for n, how in names:
            hit = listed(self._by_name.get(name_key(n), [])) if name_key(n) else []
            if len(hit) > 1: return None
            if hit:
                other = (self._by_cik.get(hit[0]) or {}).get("name") or ""
                basis = (f"{how} {n} is the name of CIK {hit[0]} in {TICKERS_SOURCE}" if other == n else
                         f"{how} and the name of CIK {hit[0]} in {TICKERS_SOURCE} match once legal forms and punctuation are left "
                         f"out (name_key): '{n}' vs '{other}'")
                break
        else:
            first = {name_key(n).split()[0] for n, _ in names if name_key(n)}
            own = {t: self._by_t.get(sec_symbol(t)) for t in list(s.get("tickers") or []) + list(extra_tickers or [])}
            own = {t: o for t, o in own.items() if o and name_key(o["name"]) and name_key(o["name"]).split()[0] in first}
            hit = listed(o["cik"] for o in own.values())
            basis = (f"former ticker {', '.join(t for t, o in own.items() if hit and o['cik'] == hit[0])} is listed for CIK "
                     f"{hit[0]} in {TICKERS_SOURCE}") if hit else None
        if len(hit) != 1: return None
        r = self.record(hit[0], successor=False)
        tk = r["equity_ticker"] or (r["tickers"] or [None])[0]
        fl2 = filings_of(hit[0], self.submissions(hit[0]))
        s12 = next((f for f in fl2 if f["form"] in SUCCESSOR_FORMS), None)
        typed = r["equity_ticker"] is not None and bool(r["listing_status"].get("type_basis"))      # a cover page typed it
        parts = [f"successor issuer: {s12['form']} {s12['accession']} ({s12['date']})" if s12 else
                 "no 8-K12B or 8-K12G3 (successor issuer notice) filed by it",
                 f"equity: {tk} typed {r['listing_status']['security_type']} on the cover page of {r['listing_status']['form']} "
                 f"{r['listing_status']['accession']}" if typed else f"no cover page types {tk or 'its ticker'} as its equity"]
        ok = bool(s12) and typed
        return dict(cik=hit[0], name=r["name"], ticker=tk, url=TICKERS_URL, basis=basis, verified=ok,
                    verification=("verified: " if ok else "candidate, not verified: ") + "; ".join(parts),
                    **({"evidence": _ev(s12)} if s12 else {}))

    def status(self, cik, today=None, sub=None):
        """The issuer-level listing_status of cik: the equity class's listing (scope "equity class"; see the module
        docstring). The reporting status and the securities are separate fields of record()."""
        return self.record(cik, today, sub)["listing_status"]

    def reporting_status(self, cik, today=None, sub=None):
        """The reporting_status of cik now (None when its submissions were not read)."""
        return self.record(cik, today, sub)["reporting_status"]

    def securities(self, cik, today=None):
        return self.record(cik, today)["securities"]

    # ------------------------------------------------------------ point in time
    def _filings_until(self, c, s, as_of):
        """fl for status_at: the recent block, plus the older submissions files (filings.files) that reach the 15 months
        before as_of when the recent block does not (read through fetch when allowed)."""
        fl = filings_of(c, s)
        oldest = fl[-1]["date"] if fl else None
        need = (as_of - datetime.timedelta(days=REPORTING_DAYS + 31)).isoformat()
        files = ((s or {}).get("filings") or {}).get("files") or []
        if oldest and oldest > need and files and (self._read_docs or callable(self._subs)):
            for fdesc in files:
                if str(fdesc.get("filingTo") or "") < need or str(fdesc.get("filingFrom") or "9999") > as_of.isoformat(): continue
                try:
                    more = json.loads(self._get("https://data.sec.gov/submissions/" + fdesc["name"]) or b"null")
                except Exception:
                    more = None
                if more: fl += filings_of(c, dict(filings=dict(recent=more)))
            fl = sorted({f["accession"]: f for f in fl}.values(), key=_key, reverse=True)
        return fl

    def status_at(self, cik, as_of):
        """The identity of cik as it could be known at as_of (a date, or an ISO date-time): {cik, as_of, reporting_status,
        listing_status (equity class), equity_ticker, equity_reason, evidence, cover}, from filings whose acceptanceDateTime
        is on or before as_of only. The equity class and ticker come from the cover page of the latest periodic report
        knowable then; a Form 25 for that class knowable then makes it delisted (not when class_continues). SEC's ticker file is used only when it was
        read on or before as_of; otherwise a ticker the filings do not give is "ticker not known at date". None when the CIK
        has no filing on or before as_of (absent at that date)."""
        c, d, cut = _cik(cik), _day(as_of), _cut(as_of)
        s = self.submissions(c)
        if not s: return None
        fl = [f for f in self._filings_until(c, s, d) if _when(f) <= cut]
        if not fl: return None
        rep = reporting_from(fl, d, form15=lambda f: self.form15_of(c, f["accession"], f.get("doc")), fiscal_year_end=s.get("fiscalYearEnd"))
        cv = self._cover_for(c, fl)
        tf_ok = self.rows_read_on is not None and d >= self.rows_read_on
        q = next((cl for cl in (cv or {}).get("classes") or [] if cl["security_type"] in EQUITY_TYPES and cl.get("symbols")), None) or \
            next((cl for cl in (cv or {}).get("classes") or [] if cl["security_type"] in EQUITY_TYPES), None)
        base = dict(scope=EQUITY_SCOPE, ticker=None, former_ticker=None, security_type=q and q["security_type"], title=q and q["title"],
                    **_BLANK, note=None)
        after = (cv or {}).get("date") or ""
        gone = None
        for f in [f for f in fl if f["form"] in DELIST_FORMS and not transfer_of(f, fl) and not class_continues(f, fl)][:MAX_FORM25]:
            if f["date"] < after: break
            k = self.form25_of(c, f["accession"], f.get("doc"))
            if (k and k["security_type"] in EQUITY_TYPES) or (not k and not cv):
                gone = (f, k); break
        sym = (q["symbols"] or [None])[0] if q else None
        if gone:
            f, k = gone
            ls = dict(base, status="delisted", former_ticker=sym, **_ev(f), security_type=(k or {}).get("security_type") or base["security_type"],
                      title=(k or {}).get("title") or base["title"])
            reason = "EQUITY_DELISTED"
        elif q and sym:
            cur = self.record(c, today=d) if tf_ok else None
            row = next((x for x in (cur or {}).get("securities") or [] if x["ticker"] == sym), None)
            if row:
                st, ex, url, note = row["listing"], row["exchange"], TICKERS_URL, None
            elif national_exchange(q.get("exchange")):
                st, ex, url, note = "exchange_listed", q.get("exchange"), cv.get("url"), "listing from the cover page (dei:SecurityExchangeName)"
            else:      # no exchange on the cover page, and SEC's ticker file (the OTC source) was not read by then
                st, ex, url, note = None, None, cv.get("url"), f"{TICKER_NOT_KNOWN}: the cover page names no exchange for {sym}"
            ls = dict(base, status=st, ticker=sym, exchange=ex, form=cv["form"], date=cv["date"], accession=cv["accession"],
                      knowable_at=cv.get("knowable_at"), url=url, type_url=cv.get("url"), note=note)
            reason = None if st in ("exchange_listed", "otc", None) else "EQUITY_NOT_LISTED"
        elif tf_ok:
            cur = self.record(c, today=d)
            ls, reason = dict(cur["listing_status"]), cur["equity_reason"]
        else:
            ls = dict(base, status=None, note=TICKER_NOT_KNOWN + (" (no cover page typing an equity class)" if not q else ""))
            reason = "EQUITY_UNRESOLVED"
        # the equity ticker: the symbol the cover page types as the equity class, when no filing knowable then removed it
        eq = ls.get("ticker") if ls.get("status") in ("exchange_listed", "otc") or (ls.get("status") is None and ls.get("ticker")) else None
        return dict(cik=c, as_of=d.isoformat(), reporting_status=rep, listing_status=ls,
                    equity_ticker=eq, equity_reason=reason,
                    cover=_src(cv), evidence=[x for x in (rep and _ev(rep), _ev(ls) if ls.get("accession") else None) if x])

_DEFAULT = None
_DEFAULT_LOCK = threading.Lock()

_FACTS_URL = re.compile(r"^https?://data\.sec\.gov/api/xbrl/companyfacts/CIK\d{10}\.json$")

def fetch_doc(url):
    """http.fetch(url), with a negative cache for filed documents: a document SEC answered 404 for (an R1.htm or
    FilingSummary.xml of a filing made without XBRL) is recorded once beside the cache (<sha1 of the URL>.404) and not
    requested again. http.fetch caches no 404, so a cache-only run would otherwise depend on whether the page had been
    asked for before (an uncached URL still goes to the network). www.sec.gov/Archives URLs are recorded for good (a filed
    document never changes). R5 F9: a data.sec.gov XBRL companyfacts 404 (a filer with no tagged statements, Soitec CIK
    1445214) is recorded too, but it is current only as long as a cached companyfacts copy would be (http.default_max_age,
    a day; any age under SEC_CACHE_ONLY=1), since the filer may file tagged statements later. Other errors raise and record
    nothing."""
    from engine.ingestion.sec import http as H
    filed, facts = "/Archives/edgar/data/" in url, bool(_FACTS_URL.match(url))
    miss = os.path.join(H.CACHE, hashlib.sha1(url.encode()).hexdigest() + ".404") if filed or facts else None
    if miss and os.path.exists(miss):
        gz = miss[:-4] + ".gz"          # a companyfacts copy cached after the 404 (the filer began tagging) wins
        try: fresh = filed or (H._cache_only() or time.time() - os.path.getmtime(miss) < H.default_max_age(url)) \
                and not (os.path.exists(gz) and os.path.getmtime(gz) > os.path.getmtime(miss))
        except OSError: fresh = False
        if fresh: return b""
    b = H.fetch(url)
    if miss and b == b"":
        try:
            os.makedirs(H.CACHE, exist_ok=True)
            with open(miss, "w") as fh: fh.write(url + "\n")
        except OSError: pass
    return b

def default():
    """The process-wide Identity read from SEC through http.fetch (built on first use)."""
    global _DEFAULT
    with _DEFAULT_LOCK:
        if _DEFAULT is None: _DEFAULT = Identity()
    return _DEFAULT

def identity_source(ident=None):
    """The SEC files a data file's identity fields come from, recorded once per file (never on a status): the ticker file and
    the day it was read (rows_read_on, the vintage of the cached copy), and the submissions, cover pages and Form 25s that
    each status cites."""
    ident = ident or default()
    return dict(file=TICKERS_SOURCE, url=TICKERS_URL, read_on=ident.rows_read_on.isoformat() if ident.rows_read_on else None,
                statuses="each status cites the SEC filing that shows it (submissions, cover pages, Form 25)")

def sec_identity(cik): return default().identity(cik)
def ticker_owner(ticker): return default().owner(ticker)
def listing_status(cik, today=None): return default().status(cik, today)
def identity_record(cik, today=None): return default().record(cik, today)
def status_at(cik, as_of): return default().status_at(cik, as_of)

# ---------------------------------------------------------------- compact forms (as data files carry them)
COMPACT_KEYS = ("status", "scope", "date", "form", "accession", "knowable_at", "url")
COMPACT_EXTRA = ("ticker", "exchange", "former_ticker", "security_type", "proposed", "successor", "note", "listing_url")
REPORTING_KEYS = ("status", "date", "form", "accession", "knowable_at", "url")

def status_known(ls):
    """False when SEC's data could not be read for the status: no status at all, or a CIK with no SEC ticker whose
    submissions were not read. An unknown status is not taken as "not listed": callers decide (nothing is assumed)."""
    if not ls or not ls.get("status"): return False
    return not (ls["status"] == "none" and not ls.get("form") and (ls.get("source") or "").startswith("no SEC ticker; submissions not read"))

def compact_status(ls):
    """The issuer-level listing_status (equity class) as data files carry it: {status, scope, date, form, accession,
    knowable_at, url} plus ticker / exchange / former_ticker / security_type / proposed / successor / note when present; None when the
    status is unknown (status_known)."""
    if not status_known(ls): return None
    out = {k: ls.get(k) for k in COMPACT_KEYS}
    out["scope"] = EQUITY_SCOPE
    out.update({k: ls[k] for k in COMPACT_EXTRA if ls.get(k)})
    return out

def compact_reporting(rs):
    """{status, date, form, accession, knowable_at, url} (plus latest_periodic for a terminated status, note when there is
    one) of a reporting_status; None when unknown."""
    if not rs or not rs.get("status"): return None
    out = {k: rs.get(k) for k in REPORTING_KEYS}
    if rs.get("status") != "reporting" and rs.get("latest_periodic") and rs["latest_periodic"].get("accession") != rs.get("accession"):
        out["latest_periodic"] = rs["latest_periodic"]
    if rs.get("note"): out["note"] = rs["note"]
    if rs.get("overdue"): out["overdue"] = rs["overdue"]
    return out

def compact_securities(secs):
    """[{ticker, exchange, listing, security_type, title, source}] (source: the cover page or Form 25 that shows it:
    {form, accession, date})."""
    out = []
    for x in secs or []:
        src = x.get("listing_source") if x.get("listing") == "delisted" else x.get("type_source")
        out.append(dict(ticker=x.get("ticker"), exchange=x.get("exchange"), listing=x.get("listing"), security_type=x.get("security_type"),
                        title=x.get("title"), source={k: src.get(k) for k in ("form", "accession", "date")} if isinstance(src, dict) else None))
    return out

IDENTITY_FIELDS = ("listing_status", "reporting_status", "securities", "equity_ticker", "equity_reason")

def compact_record(rec):
    """The identity fields data files carry, from record(): {listing_status, reporting_status, securities, equity_ticker,
    equity_reason}; every field None (securities []) when SEC's files give nothing for the CIK."""
    if not rec or not rec.get("known") or not status_known(rec.get("listing_status")):
        return dict(listing_status=None, reporting_status=compact_reporting((rec or {}).get("reporting_status")), securities=[],
                    equity_ticker=None, equity_reason=None)
    return dict(listing_status=compact_status(rec["listing_status"]), reporting_status=compact_reporting(rec["reporting_status"]),
                securities=compact_securities(rec["securities"]), equity_ticker=rec["equity_ticker"], equity_reason=rec["equity_reason"])

# ---------------------------------------------------------------- reasons and notes
WORDS = dict(exchange_listed="exchange-listed", otc="quoted over the counter", delisted="delisted", pending="pending",
             none="not listed", unresolved="security unresolved")

def _cite(x): return f"{x['form']} {x['accession']}" if x and x.get("form") and x.get("accession") else None

def succ_note(succ):
    """'now CIK 2086841, CBAT' (verified) or 'candidate successor CIK 2155396, BIP (candidate, not verified: ...)'."""
    if not succ: return None
    if succ.get("verified"): return f"now CIK {succ['cik']}, {succ.get('ticker') or 'no ticker'} ({succ.get('verification')})"
    return f"candidate successor CIK {succ['cik']}, {succ.get('ticker') or 'no ticker'} ({succ.get('verification') or 'candidate, not verified'})"

def reporting_text(rs):
    """'terminated 2025-02-03 (15-12G 0001193125-25-018936)', 'current (10-Q 2026-10-13, 0001437749-26-032567)', 'reports
    not current (...)', 'not registered for periodic reporting (...)'; None when unknown."""
    if not rs or not rs.get("status"): return None
    st, c = rs["status"], _cite(rs)
    if st == "terminated": return f"terminated {rs.get('date')} ({c})"
    if st == "reporting":
        od = rs.get("overdue")
        return f"current ({rs.get('form')} {rs.get('date')}, {rs.get('accession')})" + (
            f"; annual report overdue (no {od['form']} for the fiscal year ended {od['fiscal_year_end']} on file; due by {od['due']})" if od else "")
    if st == "reports_not_current":
        lp = rs.get("latest_periodic") or (rs if rs.get("form") in PERIODIC_FORMS else None)
        return (f"reports not current (latest periodic report {lp['form']} {lp['date']}, {lp['accession']}; more than 15 months old)" if lp
                else "reports not current (no 10-K, 10-Q, 20-F or 40-F on file" + (f"; registered: {c} {rs.get('date')}" if c else "") + ")")
    if c:
        return f"not registered for periodic reporting ({c} {rs.get('date')}" + ("; registration withdrawn)" if rs.get("form") in WITHDRAW_FORMS else ")")
    return "not registered for periodic reporting (no periodic report or registration on file)"

def status_note(ls):
    """The equity listing in words when it is not an investable listing: 'delisted 2025-01-23 (25-NSE 0001354457-25-000037)',
    'MKAR (proposed; no exchange or periodic report on file)', 'security unresolved (BIPH debt, ...)', 'not listed (...)';
    None for an exchange-listed or OTC equity, or an unknown status."""
    if not ls or ls.get("status") in (None, "exchange_listed", "otc"): return None
    st = ls["status"]
    if st == "pending":
        return f"{', '.join(ls.get('proposed') or []) or 'ticker'} (proposed; no exchange or periodic report on file)"
    if st == "delisted":
        out = f"delisted {ls.get('date')} ({_cite(ls)})" + (f"; former ticker {ls['former_ticker']}" if ls.get("former_ticker") else "")
    elif st == "unresolved":
        ln = ", ".join(f"{x['ticker']} {x['security_type']}" for x in ls.get("lines") or [])
        out = "security unresolved" + (f" (SEC lines: {ln}; none is a verified common, ordinary, ADS or LP-unit line" if ln else "")
        out += (" (" if not ln else "; ") + "cover pages not read)" if "not read" in str(ls.get("note") or "") else (")" if ln else "")
    elif ls.get("ticker"):
        out = f"not listed ({ls['ticker']}: {ls.get('note') or 'no exchange'})"
    elif str(ls.get("note") or "").startswith("listing filings on file"):
        return f"not listed (no ticker in {TICKERS_SOURCE}); {ls['note']}"
    elif ls.get("form") and ls.get("date"):
        out = f"not listed (no ticker in {TICKERS_SOURCE}; latest event {ls['form']} {ls['accession']} on {ls['date']})"
    else:
        out = f"not listed (no ticker in {TICKERS_SOURCE})"
    if isinstance(ls.get("successor"), dict): extra = succ_note(ls["successor"])
    elif st in ("delisted",) or (st == "none" and not ls.get("ticker")): extra = ls.get("note")
    else: extra = None
    return out + (f"; {extra}" if extra else "")

def equity_text(ls, equity_reason=None):
    """'equity: NYSE:PKE (common; cover page 10-Q 0001437749-26-032567)', 'equity: delisted 2025-01-23 (...)', 'equity security
    unresolved (SEC lines: ELC debt; ...)', or, for an equity class delisted with a successor not verified, 'equity security
    unresolved: equity class delisted 2026-11-23 (...); candidate successor ...'."""
    if not ls or not ls.get("status"): return None
    if ls["status"] in ("exchange_listed", "otc"):
        where = f"{ls.get('exchange') or 'US'}:{ls.get('ticker')}" if ls["status"] == "exchange_listed" else f"OTC:{ls.get('ticker')}"
        return f"equity: {where} ({ls.get('security_type')}" + (f"; cover page {ls['form']} {ls['accession']})" if ls.get("form") else ")")
    if ls["status"] == "unresolved": return "equity " + status_note(ls)
    if ls["status"] == "delisted" and equity_reason == "EQUITY_UNRESOLVED": return "equity security unresolved: equity class " + status_note(ls)
    # a Form 25 for a US ADS class removed that class only; the home-exchange shares are not checked here
    if ls["status"] == "delisted" and ls.get("security_type") == "ads": return f"equity: US ADS {status_note(ls)}; {ADS_HOME_NOTE}"
    # no SEC ticker under this CIK and a candidate successor the filings do not verify: the listing is unresolved, not "not listed"
    if ls["status"] == "none" and equity_reason == "EQUITY_UNRESOLVED": return "equity listing unresolved: " + status_note(ls)
    return "equity: " + status_note(ls)

def identity_note(reporting_status, listing_status, equity_reason=None):
    """'reporting: terminated 2025-02-03 (15-12G ...); equity: delisted 2025-01-23 (25-NSE ...)': the two facts side by side
    (equity_text with the equity reason)."""
    r = reporting_text(reporting_status)
    e = equity_text(listing_status, equity_reason)
    return "; ".join(x for x in ((f"reporting: {r}" if r else None), e) if x) or None

LEGACY_WORDS = dict(deregistered="reporting terminated", withdrawn="registration withdrawn", not_listed="equity not listed")

def _dated(x):
    """' 2025-01-23, 25-NSE 0001354457-25-000037': a status's date and the filing that shows it (form and accession), as
    short_note writes them after the words of the status; '' when the status carries neither."""
    d, c = (x or {}).get("date"), _cite(x)
    return (f" {d}" if d else "") + (f"{',' if d else ''} {c}" if c else "")

def ads_delisting_only(reporting_status=None, listing_status=None, equity_reason=None):
    """True when the only eligibility reason is a Form 25 for a US ADS class (listing_status delisted, security_type ads)
    while the issuer still reports: the Form 25 removed that one class, not the issuer's home-exchange shares, which this
    engine does not check. Such an issuer is not called "not an investable equity": its reason says which class left
    which exchange (short_note, reason_text: "US ADS delisted 2025-05-30, 25-NSE 0000876661-25-000410; home-exchange
    listing not checked"). A Form 15 or reports not current is a separate reason, and then the issuer-level words stay."""
    ls = listing_status or {}
    codes = [e["code"] for e in eligibility(reporting_status, listing_status, equity_reason)]
    return ls.get("status") == "delisted" and ls.get("security_type") == "ads" and codes == ["EQUITY_DELISTED"]

ADS_HOME_NOTE = "home-exchange listing not checked"

def short_note(reporting_status, listing_status, equity_reason=None):
    """A short label for a company that is not an investable equity, each fact with its date and the SEC filing that shows
    it (form and accession): 'equity delisted 2025-01-23, 25-NSE 0001354457-25-000037; reporting terminated 2025-02-03,
    15-12G 0001193125-25-018936', 'SEC reports not current (latest periodic report 20-F 2018-06-27, 0001193125-18-204611)',
    'equity not listed (no ticker in SEC company_tickers_exchange.json; latest listing filing 8-K ..., 2026-02-06)',
    'equity security unresolved', 'MKAR (proposed; no exchange or periodic report on file)'. A Form 25 for a US ADS class
    alone reads as that class's delisting ('US ADS delisted 2025-05-30, 25-NSE ...; home-exchange listing not checked';
    ads_delisting_only). None when it reports and its equity is exchange-listed or OTC (or nothing is known)."""
    rs, ls = reporting_status or {}, listing_status or {}
    out = []
    st = ls.get("status")
    if st == "pending": out.append(status_note(ls))
    elif equity_reason == "EQUITY_UNRESOLVED" and st == "delisted":
        out.append(f"equity security unresolved (equity class delisted{_dated(ls)}; successor not verified)")
    elif st == "delisted" and ls.get("security_type") == "ads":
        out.append(f"US ADS delisted{_dated(ls)}" + (f"; {ADS_HOME_NOTE}" if ads_delisting_only(rs, ls, equity_reason) else ""))
    elif st == "delisted": out.append(f"equity delisted{_dated(ls)}")
    elif st == "unresolved": out.append("equity security unresolved")
    elif st == "none" and equity_reason == "EQUITY_UNRESOLVED":
        # no SEC ticker, and a candidate successor that SEC filings do not verify: the equity's listing is unresolved
        out.append("equity listing unresolved (candidate successor not verified)")
    elif st == "none" and status_known(ls):
        if ls.get("ticker"): why = f"{ls['ticker']}: {ls.get('note') or 'no exchange'}"
        else: why = f"no ticker in {TICKERS_SOURCE}" + (f"; latest listing filing {_cite(ls)}" + (f", {ls['date']}" if ls.get("date") else "") if _cite(ls) else "")
        out.append(f"equity not listed ({why})")
    elif st in LEGACY_WORDS:              # a row written before A2 (D1 statuses), until it is rebuilt
        out.append(LEGACY_WORDS[st] + _dated(ls))
    r = rs.get("status")
    if r == "terminated": out.append(f"reporting terminated{_dated(rs)}")
    elif r == "reports_not_current":
        lp = rs.get("latest_periodic") or (rs if rs.get("form") in PERIODIC_FORMS else None)
        out.append("SEC reports not current" + (f" (latest periodic report {lp['form']} {lp.get('date')}, {lp.get('accession')})" if lp and lp.get("accession")
                                                 else " (no periodic report on file" + (f"; registered:{_dated(rs)}" if _cite(rs) else "") + ")"))
    elif r == "not_registered":
        out.append("not registered for periodic reports" + (f" ({'registration withdrawn' if rs.get('form') in WITHDRAW_FORMS else 'latest filing'}{_dated(rs)})"
                                                            if _cite(rs) else ""))
    return "; ".join(out) or None

def not_investable_text(reporting_status=None, listing_status=None, equity_reason=None):
    """The listing words for a company with an eligibility reason and no live listing known: "not an investable equity
    (<short_note>)"; for a Form 25 of a US ADS class alone (ads_delisting_only) the class's delisting itself ("US ADS
    delisted 2025-05-30, 25-NSE 0000876661-25-000410; home-exchange listing not checked"), never the issuer-level words.
    None when there is no eligibility reason."""
    if not eligibility(reporting_status, listing_status, equity_reason): return None
    sn = short_note(reporting_status, listing_status, equity_reason)
    if ads_delisting_only(reporting_status, listing_status, equity_reason): return sn
    return "not an investable equity" + (f" ({sn})" if sn else "")

# ---------------------------------------------------------------- a ticker as pages and reports show it
TYPE_WORDS = dict(common="common", ordinary="ordinary", ads="ADS", lp_units="LP units", preferred="preferred", debt="debt",
                  warrant="warrant", right="right", unit="unit", unknown="type unknown")
REASON_WORDS = dict(EQUITY_UNRESOLVED="equity unresolved", EQUITY_DELISTED="equity delisted", EQUITY_PENDING="equity pending",
                    EQUITY_NOT_LISTED="equity not listed")

def ticker_types(row):
    """{ticker: security_type} of a data row's SEC lines (its securities); {} when the row carries none."""
    out = {}
    for x in (row or {}).get("securities") or []:
        if isinstance(x, dict) and x.get("ticker"): out.setdefault(str(x["ticker"]).upper(), x.get("security_type") or "unknown")
    return out

# the listing of one class as its ticker label says it, when it is not an exchange listing or an OTC quote
CLASS_LISTING_WORDS = dict(delisted="delisted", pending="proposed", none="no exchange")

def ticker_label(t, security_type=None, equity_reason=None, equity=False, listing=None):
    """A ticker as shown, from its own class (per-class security_type and listing): bare for the equity line (equity, or a
    common, ordinary, ADS or LP-unit type that is exchange-listed or quoted OTC); every other line with its type ("GOOGM
    (preferred)", "METCI (debt)", "GOOGN (type unknown)") and its class's listing when that is not an exchange listing or an
    OTC quote ("XYZ (common; no exchange)", "ABC (ADS; delisted)"). The issuer-level equity_reason is not repeated on each
    ticker: the issuer line says it (identity_note, short_note). A row that carries no security types shows it bare."""
    w = TYPE_WORDS.get(security_type) if security_type else None
    lw = CLASS_LISTING_WORDS.get(listing) if listing else None
    if equity and not lw: return t
    if security_type is None and not lw: return t
    if security_type in EQUITY_TYPES and not lw: return t
    return f"{t} ({'; '.join(x for x in (w, lw) if x)})"

def ticker_listings(row):
    """{ticker: listing} of a data row's SEC lines (its securities: exchange_listed, otc, delisted, pending, none)."""
    out = {}
    for x in (row or {}).get("securities") or []:
        if isinstance(x, dict) and x.get("ticker") and x.get("listing"): out.setdefault(str(x["ticker"]).upper(), x["listing"])
    return out

def ticker_labels(row, tickers=None):
    """The labels (ticker_label) of a data row's tickers (default: row["tickers"]), from its securities (each class's type and
    listing) and equity_ticker. A row with securities shows a ticker they do not list as "type unknown"; so does a row without
    them that carries an equity_reason (no SEC line of it is a verified equity: "JETMF (type unknown)", never bare)."""
    row = row or {}
    types, lst = ticker_types(row), ticker_listings(row)
    eq = str(row.get("equity_ticker") or "").upper()
    typed = bool(types) or bool(row.get("equity_reason"))
    out = []
    for t in tickers if tickers is not None else row.get("tickers") or []:
        if not t: continue
        u = str(t).upper()
        st = types.get(u) or ("unknown" if typed and u != eq else None)
        out.append(ticker_label(t, st, equity=bool(eq) and u == eq, listing=lst.get(u)))
    return out

# ---------------------------------------------------------------- a live listing beside the SEC coverage facts
HOME_KIND = dict(ads="ADR", ordinary="ordinary shares", common="common stock", lp_units="LP units", unknown="equity line")

def _listing_key(x):
    """A listing's venue and symbol for duplicates: the exchange family stands for the venue, so "TSE:4183" and "Tokyo Stock
    Exchange:4183" are one listing."""
    ex, _, sym = str(x).rpartition(":")
    fam = exchange_families(ex)
    return (tuple(sorted(fam)) if fam else " ".join(ex.upper().split()), sym.strip().upper())

def home_listings(listings):
    """The listings of a row that are not US (not an SEC exchange line and not an OTC quote): "TSE:6971", "XETRA:IFX". A venue
    and symbol written twice ("TSE:4183", "Tokyo Stock Exchange:4183") is kept once, as first written."""
    out = []
    for x in listings or []:
        x = str(x or "").strip()
        if ":" not in x: continue
        ex = x.rsplit(":", 1)[0]
        if placeholder_exchange(ex) or us_exchange(ex) or otc_venue(ex): continue
        if _listing_key(x) not in {_listing_key(y) for y in out}: out.append(x)
    return out

def coverage_note(reporting_status=None, listing_status=None, equity_reason=None):
    """Why SEC-based screens and scores do not cover a company, as a coverage reason beside a live listing (the SEC facts are
    about its SEC reporting and its US lines, not about its home equity): "no current SEC reports (latest periodic report
    20-F 2018-06-27, 0001193125-18-204611); US ADR delisted 2018-06-15, Form 25 0001193125-18-193509", "no current SEC
    reports (SEC reporting terminated 2012-04-27, 15F-12B ...); no verified US equity line". None when it has no
    eligibility reason."""
    if not eligibility(reporting_status, listing_status, equity_reason): return None
    rs, ls, out = reporting_status or {}, listing_status or {}, []
    r = rs.get("status")
    if r == "terminated":
        out.append(f"no current SEC reports (SEC reporting terminated {rs.get('date')}" + (f", {_cite(rs)}" if _cite(rs) else "") + ")")
    elif r == "reports_not_current":
        lp = rs.get("latest_periodic") or (rs if rs.get("form") in PERIODIC_FORMS else None)
        out.append("no current SEC reports" + (f" (latest periodic report {lp['form']} {lp['date']}, {lp['accession']})" if lp else
                                                f" (no periodic report on file{'; registered: ' + _cite(rs) + (' ' + rs['date'] if rs.get('date') else '') if _cite(rs) else ''})"))
    elif r == "not_registered":
        out.append("not registered for SEC periodic reports" + (f" ({_cite(rs)} {rs.get('date')})" if _cite(rs) else ""))
    st = ls.get("status")
    kind = HOME_KIND.get(ls.get("security_type")) or "equity line"
    if st == "delisted":
        f = str(ls.get("form") or "")
        how = (f"Form {f} {ls.get('accession')}" if f.startswith("25") else f"{f} {ls.get('accession')}") if f and ls.get("accession") else None
        out.append(f"US {kind} delisted {ls.get('date')}" + (f", {how}" if how else "")
                   + ("; candidate successor not verified" if equity_reason == "EQUITY_UNRESOLVED" else ""))
    elif st == "unresolved": out.append("no verified US equity line")
    elif st == "none": out.append("no US line in SEC's ticker file" + ("; candidate successor not verified" if equity_reason == "EQUITY_UNRESOLVED" else ""))
    elif st == "pending": out.append(f"US symbol {', '.join(ls.get('proposed') or []) or 'proposed'} proposed")
    return "; ".join(out) or None

def ads_issuer(row):
    """True when a data row with a CIK has an ADS as its SEC equity line (its listing_status or one of its securities is typed
    ads): the shares the ADS represents trade on its home exchanges, which are then its own listings, not a parent's
    (Sinopec Shanghai Petrochemical, CIK 908732: SSE:600688 / HKEX:0338)."""
    row = row or {}
    if not str(row.get("cik") or "").strip("0 "): return False
    if ((row.get("listing_status") or {}).get("security_type")) == "ads": return True
    return "ads" in ticker_types(row).values()

def own_listings(row):
    """(own, parent) listings of a data row: its listings, plus the pieces of its parent_listing when it is an ADS issuer
    (ads_issuer: they are the home listings of its own shares; "parent" is said only of a different issuer)."""
    row = row or {}
    own = [str(x) for x in row.get("listings") or [] if ":" in str(x)]
    pl = str(row.get("parent_listing") or "").strip()
    if pl and ads_issuer(row):
        for x in re.split(r"\s*/\s*", pl):
            if ":" in x and x not in own: own.append(x)
        return own, None
    return own, pl or None

def home_listing_text(listings, reporting_status=None, listing_status=None, equity_reason=None):
    """'TSE:6971 (no current SEC reports (...); US ADR delisted 2018-06-15, Form 25 ...)': the live home listings of a
    company that SEC-based screens do not cover, with the coverage reason (coverage_note). None when it has no home listing
    or no eligibility reason: then "not an investable equity" is said only by callers that know no live listing."""
    home, note = home_listings(listings), coverage_note(reporting_status, listing_status, equity_reason)
    if not home or not note: return None
    return " / ".join(home) + f" ({note})"

# ---------------------------------------------------------------- a listed company with no SEC company (R5 F3)
def _name_head(name):
    return str(name or "").split("(", 1)[0].strip()

# SEC's names of depositary registrants ("JEOL LTD/ADR", "IHI Corporation/ADR", "SONY GROUP CORP SPONSORED ADR") and state or
# series marks ("/DE/", "/NEW/"): no part of the company's name when a research name is compared with the ticker file
_TF_MARKS = re.compile(r"\s*/\s*AD[RS]\b\s*/?|\b(?:SPONSORED\s+)?AD[RS]\s*$|/[A-Z]{2,4}/", re.I)

def ticker_file_key(name):
    """A company name as it is compared with SEC's ticker file (R6): name_key without an ADR or ADS mark or a state mark, and
    without spaces, so "JEOL" is JEOL LTD/ADR, "IHI Corporation" is IHI Corporation/ADR, "IQE plc" is IQE PLC/ADR and
    "MinebeaMitsumi" is MINEBEA MITSUMI Inc.; "" for none."""
    return name_key(_TF_MARKS.sub(" ", str(name or ""))).replace(" ", "")

def us_research_symbols(ticker, exchange=None, listing=None):
    """The symbols a research record names on a US market (an SEC exchange or OTC), in SEC's form: those paired with a US
    venue, and those with no venue when the record names no venue outside the US and the symbol carries no quote-site
    suffix and is not all digits ("TSM" on "TWSE / NYSE"; "UURAF" in "TSXV (also OTCQX: UURAF)"). A home-market symbol is
    never compared with SEC's US ticker table (Rolls-Royce's LSE:RR is not RICHTECH ROBOTICS's RR)."""
    venues = [v for v in _split(re.sub(r"\([^)]*\)", " ", exchange or "")) if not placeholder_exchange(v)]
    bare_us = not venues or any(us_exchange(v) or otc_venue(v) for v in venues)
    out = []
    for ex, sym in research_listings(ticker, exchange, listing):
        if ex is not None and not (us_exchange(ex) or otc_venue(ex)): continue
        if ex is None and (not bare_us or symbol_families(sym) or sym.replace(".", "").isdigit()): continue
        t = sec_symbol(sym)
        if t and t not in out: out.append(t)
    return out

def ticker_file_check(name, ident=None, symbols=(), aliases=()):
    """What SEC's ticker file says of a company a row with no CIK names (R5 F3, R6). Checked against every row of the file:
      its names     the head of the name (before any bracket) and each bracketed name, as ticker_file_key keys (legal forms,
                    ADR marks and spaces left out: "JEOL" is JEOL LTD/ADR, "MinebeaMitsumi" is MINEBEA MITSUMI Inc.), and the
                    head as the first words of a name in the file (name_key: "Mitsubishi Heavy" and MITSUBISHI HEAVY
                    INDUSTRIES LTD), for a head of two words or more, or one word of five letters or more
      its symbols   symbols: the US symbols the research names for it (us_research_symbols: "TSM"), looked up as tickers
      its listings  aliases: [(cik, listing)] for each home listing of the row that a row carrying that CIK names
                    (connections.listing_aliases: "TSMC" with TWSE:2330 and CIK 1046179)
      ("absent", [])          nothing in the file matches either way (Safran, Mitsubishi Heavy Industries): only then may a
                              page say it is not in SEC's ticker file
      ("candidates", [{cik, name, symbol, listing}])  some row matches (symbol: the research symbol the file gives that
                              CIK; listing: the home listing another row of that CIK names; both None for a name match);
                              none is verified as this company here, so the row takes no CIK from them
    Raises IdentityUnavailable when the file cannot be read (then nothing is said)."""
    ident = ident or default()
    ident._load()
    by_tf = ident._by_tf if getattr(ident, "_by_tf", None) is not None else {}
    hits = {}
    for x in [_name_head(name)] + re.findall(r"\(([^()]*)\)", str(name or "")):
        for c in by_tf.get(ticker_file_key(x)) or [] if ticker_file_key(x) else []: hits.setdefault(c, None)
    head = name_key(_name_head(name))
    if head and (" " in head or len(head) >= 5):
        bf = getattr(ident, "_by_first", None)
        if bf is None or bf[0] is not ident._by_name:      # the file's names by first word, built once for each table read
            idx = {}
            for k in ident._by_name: idx.setdefault(k.split(" ", 1)[0], []).append(k)
            ident._by_first = bf = (ident._by_name, idx)
        for k in bf[1].get(head.split(" ", 1)[0]) or ():
            if k.startswith(head + " "):
                for c in ident._by_name[k]: hits.setdefault(c, None)
    for t in symbols or ():
        o = ident._by_t.get(sec_symbol(t))
        if o and hits.get(o["cik"]) is None: hits[o["cik"]] = ("symbol", sec_symbol(t))
    for c, l in aliases or ():
        c = _cik(c)
        if c and hits.get(c) is None: hits[c] = ("listing", l)
    if not hits: return "absent", []
    rank = {"listing": 0, "symbol": 1}
    order = sorted(hits, key=lambda c: (rank.get((hits[c] or ("",))[0], 2), int(c)))[:3]
    return "candidates", [dict(cik=c, name=(ident._by_cik.get(c) or {}).get("name"),
                               symbol=hits[c][1] if hits[c] and hits[c][0] == "symbol" else None,
                               listing=hits[c][1] if hits[c] and hits[c][0] == "listing" else None)
                          for c in order if c in ident._by_cik or (hits[c] and hits[c][0] == "listing")]

NOT_CHECKED = "SEC registration not checked"

def ticker_file_note(status, candidates=(), ident=None):
    """The coverage reason of a listed company with no CIK (R5 F3, R6), beside its live listing as an ex-filer's is (home_
    listing_text): "not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)"
    only when ticker_file_check found nothing by name or symbol; else "SEC registration not checked (SEC
    company_tickers_exchange.json, read 2026-12-12, lists JEOL LTD/ADR (CIK 2089509); not verified as this company)", or
    "..., gives TSM to TAIWAN SEMICONDUCTOR MANUFACTURING CO LTD (CIK 1046179); ..." for a symbol the file gives a CIK."""
    ident = ident or default()
    src = f"{getattr(ident, 'source', None) or TICKERS_SOURCE}" + (f", read {ident.rows_read_on.isoformat()}" if ident.rows_read_on else "")
    if status == "absent": return f"not in SEC's ticker file (no company of this name in {src})"
    def one(c):
        who = f"{c['name']} (CIK {int(c['cik'])})" if c.get("name") else f"CIK {int(c['cik'])}"
        if c.get("listing"): return f"another row names {c['listing']} with {who}"
        return (f"gives {c['symbol']} to " if c.get("symbol") else "lists ") + who
    return f"{NOT_CHECKED} ({src}, " + "; ".join(one(c) for c in candidates) + "; not verified as this company)"

def quote_ticker(row):
    """The one symbol a data row (discovered.json company, score row) may be priced on, for quotes, market caps and share
    counts: its equity_ticker when the row carries the identity fields (None when it has no verified equity line); a row
    written before them (no equity_reason key) keeps its first ticker, as a company whose identity SEC's files could not
    give does (score.main), until it is rebuilt."""
    if "equity_reason" in (row or {}): return row.get("equity_ticker") or None
    return ((row or {}).get("tickers") or [None])[0] or None

def no_periodic_on_file(rs):
    """True when a reporting_status shows, from submissions that were read, no 10-K, 10-Q, 20-F, 40-F, 10-KT or 10-QT on file."""
    return bool(rs) and rs.get("status") in ("reports_not_current", "not_registered", "terminated") and not rs.get("latest_periodic") \
        and rs.get("form") not in PERIODIC_FORMS

STATUS_REASON = dict(pending="EQUITY_PENDING", delisted="EQUITY_DELISTED", unresolved="EQUITY_UNRESOLVED", none="EQUITY_NOT_LISTED")
TEXT = dict(NOT_REPORTING="Not reporting", REPORTS_NOT_CURRENT="SEC reports not current", EQUITY_DELISTED="Equity delisted",
            EQUITY_PENDING="Equity not yet listed", EQUITY_UNRESOLVED="Equity security unresolved", EQUITY_NOT_LISTED="Equity not listed")

def _unwrap(s, prefix=""):
    """s without prefix and without the brackets around its first part: "not listed (no ticker in X); listing filings on file:
    8-K ... (2020-01-07; item 2.01)" -> "no ticker in X; listing filings on file: 8-K ... (2020-01-07; item 2.01)". Only a
    bracket pair that opens the text is removed, with its own closing bracket, so the text stays balanced."""
    t = str(s or "").removeprefix(prefix).strip()
    if not t.startswith("("): return t
    depth = 0
    for i, ch in enumerate(t):
        depth += ch == "("
        depth -= ch == ")"
        if depth == 0: return (t[1:i] + t[i + 1:]).strip()
    return t[1:].strip()                      # an unclosed bracket: drop the opening one only

def balanced(s):
    """True when every bracket in s closes, in order."""
    depth = 0
    for ch in str(s or ""):
        depth += ch == "("
        depth -= ch == ")"
        if depth < 0: return False
    return depth == 0

def reason_text(code, reporting_status=None, listing_status=None):
    """The sentence for one eligibility code, naming the SEC filing."""
    rs, ls = reporting_status or {}, listing_status or {}
    if code == "NOT_REPORTING":
        r = reporting_text(rs) or "not reporting"
        return f"Not reporting: {'reporting ' + r if rs.get('status') == 'terminated' else r}."
    if code == "REPORTS_NOT_CURRENT":
        return f"SEC reports not current: {_unwrap(reporting_text(rs) or '', 'reports not current')}."
    note = status_note(ls) or ""
    if code == "EQUITY_DELISTED" and ls.get("status") == "delisted" and ls.get("security_type") == "ads":
        # a Form 25 removes the one class it names: a US ADS class, not the issuer's home-exchange shares (not checked here)
        return f"US ADS delisted {note.removeprefix('delisted ')}; {ADS_HOME_NOTE}; no verified US equity line in SEC's files."
    if code == "EQUITY_DELISTED" and ls.get("status") == "delisted":
        return f"Equity delisted {note.removeprefix('delisted ')}; not an investable listing."
    if code == "EQUITY_UNRESOLVED" and ls.get("status") == "delisted":
        note = f"the equity class was {note}"
    elif code == "EQUITY_UNRESOLVED":
        note = _unwrap(note, "security unresolved")
        # US SEC scope: no SEC line is a verified equity; a home-market listing the SEC's files do not cover is not judged
        return f"{TEXT[code]}{': ' + note if note else ''}; no verified US equity line in SEC's files."
    elif code == "EQUITY_NOT_LISTED":
        note = _unwrap(note, "not listed")
    return f"{TEXT.get(code, code)}{': ' + note if note else ''}; not an investable listing."

def eligibility(reporting_status=None, listing_status=None, equity_reason=None):
    """The explicit reasons a company is not an investable equity today, from its identity fields (full or compact):
    [{code, text, form, accession, date, url}], in the order NOT_REPORTING or REPORTS_NOT_CURRENT, then the equity reason.
    [] when it reports and its equity is exchange-listed or OTC; an unknown reporting status (submissions not read) adds
    nothing (nothing is assumed)."""
    out = []
    rs, ls = reporting_status or {}, listing_status or {}
    def cite(x): return {k: x.get(k) for k in ("form", "accession", "date", "url")}
    if rs.get("status") in ("terminated", "not_registered"): out.append(dict(code="NOT_REPORTING", **cite(rs)))
    elif rs.get("status") == "reports_not_current": out.append(dict(code="REPORTS_NOT_CURRENT", **cite(rs)))
    if not equity_reason and status_known(ls) and ls["status"] not in ("exchange_listed", "otc", "listed"):
        equity_reason = STATUS_REASON.get(ls["status"], "EQUITY_NOT_LISTED")     # a row written without equity_reason
    if equity_reason: out.append(dict(code=equity_reason, **cite(ls)))
    return [dict(e, text=reason_text(e["code"], rs, ls)) for e in out]

def eligibility_of(x):
    """eligibility() of a record or data row that carries the identity fields."""
    return eligibility(x.get("reporting_status"), x.get("listing_status"), x.get("equity_reason"))
