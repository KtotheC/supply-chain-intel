"""Security classes from SEC filings (A2, docs/GLOSSARY.md "Ticker and listing identity"): what kind of security each
ticker of a CIK is, read only from SEC evidence.

  cover(cik, accession, get)   the securities a periodic report's cover page names, from the inline XBRL cover page as
                               EDGAR renders it (R1.htm of the filing; when R1 is not the cover, the reports FilingSummary.xml
                               files under MenuCategory "Cover", in order): one entry per class with title (dei:Security12bTitle, or
                               dei:Security12gTitle for a class registered under section 12(g)), symbols (dei:TradingSymbol,
                               in SEC's form: "CODI PR A" -> CODI-PA, "BIP; BIP UN" -> BIP, BIP-UN), exchange
                               (dei:SecurityExchangeName), section ("12b" or "12g") and security_type (classify). Returns
                               {accession, url, document_type, classes} or None (no XBRL cover page on file, or not read).
  form25_class(cik, accession, get)   the class of securities a Form 25 or 25-NSE removes (descriptionClassSecurity of its
                               primary_doc.xml) with its security_type; None when not read. Only that field is read (the form's
                               signature block is never kept).
  classify(title)              common, ordinary, ads, lp_units, preferred, debt, warrant, right, unit or unknown, from a class
                               title SEC filed. Never from the shape of a symbol.
  sec_symbol(s)                a cover-page or research symbol in the form of SEC's ticker file.

Every request goes through the caller's get (engine.ingestion.sec.http.fetch: cached for good, since filed documents never
change; paced; generic User-Agent). Evidence class: verified (read from SEC filings). Research output, not investment advice.
"""
import html, re

SECURITY_TYPES = ("common", "ordinary", "ads", "lp_units", "preferred", "debt", "warrant", "right", "unit", "unknown")
EQUITY_TYPES = ("common", "ordinary", "ads", "lp_units")

def filing_base(cik, accession): return f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{str(accession).replace('-', '')}/"
def r_url(cik, accession, n=1): return filing_base(cik, accession) + f"R{n}.htm"
def summary_url(cik, accession): return filing_base(cik, accession) + "FilingSummary.xml"
def form25_url(cik, accession): return filing_base(cik, accession) + "primary_doc.xml"

def _clean(title):
    t = re.sub(r"\([^)]*\)", " ", str(title or ""))           # "(including Rights under Shareholder Rights Plan)"
    return " ".join(t.lower().replace("\xa0", " ").split())

# rights attached to a share class ("Common Shares, $0.001 par value, including associated Share Purchase Rights"): the class is
# the shares, not the rights
_ATTACHED = re.compile(r"[,;]?\s*\b(including|together with|and the associated|and associated|with associated|with attached|and attached)\b.*\brights?\b.*$")

def classify(title):
    """The security type a class title names. Order matters: a preferred stock purchase right is a right, depositary shares
    of a preferred stock are preferred, depositary shares that name no underlying class are of unknown type (never an ADS),
    units of a SPAC are units, units of a partnership are lp_units, notes are debt.
    Text in parentheses is left out ("Common Shares (including Rights under Shareholder Rights Plan)" is common), and so are
    rights attached to a common or ordinary share class ("Common Shares ..., including associated Share Purchase Rights")."""
    t = _clean(title)
    if not t: return "unknown"
    base = _ATTACHED.sub("", t).strip(" ,;")
    if base != t and re.search(r"\b(common|ordinary)\b", base): t = base
    if re.search(r"\bwarrants?\b", t) and not re.match(r"units?\b", t): return "warrant"
    if not re.match(r"units?\b", t) and re.search(r"(purchase|contingent value|subscription)\s+rights?\b|^((share|stock) )?rights?\b|\brights?$|"
                                                r"\beach rights?\b|\brights?,? each\b|\brights? to purchase\b", t): return "right"
    if re.match(r"units?\b", t) and re.search(r"\b(each|consisting|one share|one ordinary|warrant|right)\b", t): return "unit"
    if re.search(r"\b(preferred|preference)", t): return "preferred"             # "PreferredStock" as some covers write it
    if re.search(r"\b(notes?|debentures?|bonds?|debt securities|exchange[- ]traded notes?|etns?|guarantees?)\b", t): return "debt"
    if re.search(r"\bamerican deposit[ao]ry\b|\bads\b|\badss\b|\badrs?\b", t): return "ads"     # "Depository" too (Ecopetrol's 20-F)
    # R5: "Depositary Shares" alone names no underlying class: a domestic filer's are depositary shares of a preferred series
    # (Duke Energy DUK-PA, Alta Equipment ALTG-PA, Cadiz CDZIP, whose 10-Q covers title them so). A depositary share is an
    # ADS only when the title names an equity class it represents ("Depositary Shares, each representing one ordinary share")
    if re.search(r"\bdeposit[ao]ry (shares|receipts)\b", t):
        return "ads" if re.search(r"\b(ordinary|common) (shares?|stock)\b|\bclass [a-z] shares?\b", t) else "unknown"
    if re.search(r"\blimited partner|\bpartnership units?\b|\bpartnership interests?\b|\bcommon units?\b|\blp units?\b|^units? representing\b", t):
        return "lp_units"
    if re.search(r"\bordinary shares?\b", t): return "ordinary"
    if re.search(r"\bcommon (stock|shares?)\b|\bsubordinate voting shares?\b|\bbeneficial interests?\b|\bcapital stock\b|"
                 r"\bclass [a-z] (shares|stock)\b|\bshares\b|\bstock\b|\bunits of beneficial\b|^(class [a-z] )?common(,| par\b|$)", t):
        return "common"
    if re.match(r"class [a-z]\b", t) and re.search(r"\b(non-?voting|voting|subordinate|multiple voting|restricted voting)\b", t):
        return "common"            # Rogers' "Class B Non-Voting" (shares): a voting or non-voting class of the issuer's own shares
    return "unknown"

def sec_symbol(s):
    """SEC ticker-file form of a symbol: upper case; a preferred series "PR A" / ".PRA" / "-PA" becomes -PA; other suffixes
    follow a dash (BRK.B -> BRK-B, "BIP UN" -> BIP-UN). "" for none."""
    toks = [x for x in re.split(r"[\s.\-/]+", str(s or "").strip().upper()) if x]
    if not toks: return ""
    root, rest = toks[0], "".join(toks[1:])
    if rest.startswith("PR"): rest = "P" + rest[2:]
    return root + ("-" + rest if rest else "")

def symbol_key(s):
    """sec_symbol without punctuation: CODI-PA and CODIPA give the same key."""
    return re.sub(r"[^A-Z0-9]", "", sec_symbol(s))

def symbols(v):
    """The symbols one dei:TradingSymbol value names ("BIP; BIP UN" -> ["BIP", "BIP-UN"]), in SEC's form. Text in parentheses
    (an exchange name: "BAX (NYSE)") is not a symbol."""
    out = []
    for x in re.split(r"\s*[;,]\s*|\s+and\s+", re.sub(r"\([^)]*\)", " ", str(v or ""))):
        s = sec_symbol(x)
        if s and s not in ("NONE", "N-A", "NA") and s not in out: out.append(s)
    return out

_ROW = re.compile(r"(?is)<tr\b([^>]*)>(.*?)</tr>")
_CELL = re.compile(r"(?is)<t[dh]\b[^>]*>(.*?)</t[dh]>")
_DEF = re.compile(r"defref_([A-Za-z0-9\-]+)_(\w+?)(?:=([\w\-]+))?'")
COVER_KEYS = ("Security12bTitle", "Security12gTitle", "TradingSymbol", "SecurityExchangeName", "NoTradingSymbolFlag")

def _txt(s):
    s = re.sub(r"(?is)<br\s*/?>", " ", s)
    s = re.sub(r"<[^>]+>", " ", s)
    return " ".join(html.unescape(s).replace("\xa0", " ").split())

def parse_cover(b):
    """{document_type, classes} from an R file EDGAR rendered for an inline XBRL cover page, or None when it is not one (no
    dei:DocumentType row). The cover lists each class of securities in its own block of rows (a class-of-stock member) or,
    for one class, in the document's own rows; a value may sit in any column."""
    s = b.decode("utf-8", "replace") if isinstance(b, (bytes, bytearray)) else str(b or "")
    groups, cur, doc = [], dict(member=None, vals={}), None
    groups.append(cur)
    for attrs, body in _ROW.findall(s):
        cells = _CELL.findall(body)
        if not cells: continue
        m = _DEF.search(cells[0])
        if not m: continue
        pref, el, mem = m.groups()
        cls = re.search(r'class="([^"]*)"', attrs)
        if cls and "rh" in cls.group(1).split():          # a row header: a class-of-stock member starts its block
            if el.endswith("Axis"):
                cur = dict(member=mem or _txt(cells[0]), vals={}); groups.append(cur)
            continue
        if pref != "dei": continue
        vals = [v for v in (_txt(c) for c in cells[1:]) if v]
        if el == "DocumentType" and vals and not doc: doc = vals[0]
        if el in COVER_KEYS and vals and el not in cur["vals"]: cur["vals"][el] = vals[0]
    if not doc: return None
    classes, flagged = [], []
    for g in groups:
        v = g["vals"]
        title = v.get("Security12bTitle") or v.get("Security12gTitle")
        if not (title or v.get("TradingSymbol")): continue
        no_sym = str(v.get("NoTradingSymbolFlag") or "").lower() == "true"
        classes.append(dict(title=title, symbols=[] if no_sym else symbols(v.get("TradingSymbol")),
                            exchange=v.get("SecurityExchangeName"), section="12b" if v.get("Security12bTitle") else ("12g" if title else None),
                            security_type=classify(title), member=g["member"], **({"no_trading_symbol": True} if no_sym else {})))
        flagged.append(no_sym)
    # one titled class with no symbol, and its symbol in blocks of its own (a trading-symbol axis rather than a class axis:
    # Revvity's "Common stock" with RVTY under revv_TradingSymbolAxis): one class, when every such block names the same symbols
    bare = [c for c, f in zip(classes, flagged) if c["title"] and not c["symbols"] and not f]
    loose = [c for c in classes if not c["title"] and c["symbols"]]
    if len(bare) == 1 and loose and len({tuple(c["symbols"]) for c in loose}) == 1:
        bare[0].update(symbols=list(loose[0]["symbols"]), exchange=bare[0]["exchange"] or loose[0]["exchange"])
        classes = [c for c in classes if not (not c["title"] and c["symbols"])]
    return dict(document_type=doc, classes=classes)

def _summary_cover(b):
    """The HtmlFileNames of the reports FilingSummary.xml files under MenuCategory "Cover", in order ([] for none): a filing
    can put an audit-information report first (Harmony Gold's 20-F: R1 "Audit Information", R2 "Cover Details")."""
    s = b.decode("utf-8", "replace") if isinstance(b, (bytes, bytearray)) else str(b or "")
    out = []
    for rep in re.findall(r"(?is)<Report\b.*?</Report>", s):
        if re.search(r"(?is)<MenuCategory>\s*Cover\s*</MenuCategory>", rep):
            f = re.search(r"(?is)<HtmlFileName>\s*([^<\s]+)\s*</HtmlFileName>", rep)
            if f and f.group(1) not in out: out.append(f.group(1))
    return out

def cover(cik, accession, get):
    """The cover page securities of a filing (see the module docstring), or None. get(url) -> bytes ("" for a 404)."""
    url = r_url(cik, accession)
    try:
        p = parse_cover(get(url) or b"")
        if p is None:
            for name in _summary_cover(get(summary_url(cik, accession)) or b""):
                if name == "R1.htm": continue
                url = filing_base(cik, accession) + name
                p = parse_cover(get(url) or b"")
                if p is not None: break
    except Exception:
        return None
    return p and dict(accession=accession, url=url, **p)

# a 20-F cover-page footnote on a share class registered "not for trading, but only in connection with the listing of
# American Depositary Shares" (or "traded in the form of American Depositary Receipts"): the symbol the cover gives that class
# trades as the ADS (TSMC's "Common Shares*", TSM on NYSE; ASE Technology's ASX)
ADS_FOOTNOTE = re.compile(r"not\s+for\s+trading,?\s+but\s+only\s+in\s+connection\s+with\s+the\s+(?:registration|listing)\b"
                          r".{0,200}?\bAmerican\s+Deposit[ao]ry\s+(?:Shares|Receipts)"
                          r"|\btraded\s+in\s+the\s+form\s+of\s+American\s+Deposit[ao]ry\s+(?:Shares|Receipts)", re.I | re.S)   # ASE's "Traded in the form of ADRs"

def ads_footnote(b):
    """The cover-page footnote text that says the registered share class trades only as American Depositary Shares, or None.
    b: the start of the annual report's main document (http.fetch_head)."""
    t = _txt(b.decode("utf-8", "replace") if isinstance(b, (bytes, bytearray)) else str(b or ""))
    m = ADS_FOOTNOTE.search(t)
    return m.group(0) if m else None

# ---------------------------------------------------------------- cover-page share counts, per class
SHARES_EL = "EntityCommonStockSharesOutstanding"
_TH = re.compile(r"(?is)<th\b([^>]*)>(.*?)</th>")
_TD = re.compile(r"(?is)<td\b([^>]*)>(.*?)</td>")
_MONTHS = {m: i for i, m in enumerate(("jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"), 1)}
_DATE = re.compile(r"\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+(\d{1,2}),\s+(\d{4})\b")

def _span(attrs, k):
    m = re.search(k + r'\s*=\s*"?(\d+)', attrs or "")
    return max(1, int(m.group(1))) if m else 1

def _date_text(t):
    m = _DATE.search(t or "")
    return f"{int(m.group(3)):04d}-{_MONTHS[m.group(1).lower()]:02d}-{int(m.group(2)):02d}" if m else None

def column_dates(s):
    """The date heading each value column of an R file EDGAR rendered ([date or None], first value column first): the header
    rows' cells laid out on a grid (colspan and rowspan), the last date in each column ("9 Months Ended" over "Oct. 03,
    2026"; a blank heading over "Nov. 02, 2026")."""
    rows = []
    for attrs, body in _ROW.findall(s):
        ths = _TH.findall(body)
        if not ths:
            if rows: break
            continue
        rows.append(ths)
    grid = {}
    for r, ths in enumerate(rows):
        c = 0
        for attrs, body in ths:
            while (r, c) in grid: c += 1
            cs, rs = _span(attrs, "colspan"), _span(attrs, "rowspan")
            for dr in range(rs):
                for dc in range(cs): grid[(r + dr, c + dc)] = _txt(body)
            c += cs
    n = max((c for _, c in grid), default=0) + 1
    out = []
    for c in range(1, n):
        d = None
        for r in range(len(rows)): d = _date_text(grid.get((r, c), "")) or d
        out.append(d)
    return out

def _member_text(t):
    return re.sub(r"\s*[\[{(]\s*member\s*[\])}]\s*$", "", str(t or ""), flags=re.I).strip()

def member_type(name, element=None):
    """The security type of a class member a cover page counts shares for ("Common Stock [Member]", "Class B Common Stock",
    "Common Class A", "Series A Cumulative Convertible Preferred Stock"): classify(), then a name or element naming common or
    ordinary shares, or a bare "Class A" (a class of the issuer's own stock), is that equity type."""
    t = _member_text(name)
    ty = classify(t)
    if ty != "unknown": return ty
    words = f"{t} {re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', str(element or '').split('_')[-1])}"
    if re.search(r"(?i)\bordinary\b", words): return "ordinary"
    if re.search(r"(?i)\bcommon\b", words) and not re.search(r"(?i)\bprefer", words): return "common"
    if re.fullmatch(r"(?i)class [a-z](\s+(shares?|stock))?", t): return "common"
    return "unknown"

def parse_share_counts(b):
    """{document_type, counts} from an R file EDGAR rendered for an inline XBRL cover page, or None when it is not one.
    counts: [{name, element, axis, security_type, val, date}], one per dei:EntityCommonStockSharesOutstanding value: name and
    element of the class member it is given for (None for the undimensioned count), axis (StatementClassOfStockAxis,
    LegalEntityAxis, ...), security_type (member_type), the count and the date heading its column."""
    s = b.decode("utf-8", "replace") if isinstance(b, (bytes, bytearray)) else str(b or "")
    dates = column_dates(s)
    doc, out = None, []
    cur = dict(name=None, element=None, axis=None)
    for attrs, body in _ROW.findall(s):
        cells = _TD.findall(body)
        if not cells: continue
        m = _DEF.search(cells[0][1])
        if not m: continue
        pref, el, mem = m.groups()
        cls = re.search(r'class="([^"]*)"', attrs)
        if cls and "rh" in cls.group(1).split():
            if el.endswith("Axis"): cur = dict(name=_member_text(_txt(cells[0][1])) or mem, element=mem, axis=el)
            continue
        if pref != "dei": continue
        if el == "DocumentType" and not doc:
            doc = next((v for v in (_txt(c[1]) for c in cells[1:]) if v), None)
        if el != SHARES_EL: continue
        for i, (_, c) in enumerate(cells[1:]):
            v = _txt(c).replace(",", "")
            if re.fullmatch(r"\d+(\.\d+)?", v):
                out.append(dict(name=cur["name"], element=cur["element"], axis=cur["axis"],
                                security_type=member_type(cur["name"], cur["element"]) if cur["name"] else None,
                                val=float(v), date=dates[i] if i < len(dates) else None))
                break
    if not doc: return None
    return dict(document_type=doc, counts=out)

def share_counts(cik, accession, get):
    """The share counts a filing's cover page gives per class (parse_share_counts), with {accession, url}; None when the
    filing has no XBRL cover page on file or it cannot be read. The page is found as cover() finds it."""
    url = r_url(cik, accession)
    try:
        p = parse_share_counts(get(url) or b"")
        if p is None or not p["counts"]:
            # R1 is not the cover (an audit-information report first), or the cover continues in another report: the
            # reports FilingSummary.xml files under "Cover", in order
            for name in _summary_cover(get(summary_url(cik, accession)) or b""):
                if name == "R1.htm": continue
                q = parse_share_counts(get(filing_base(cik, accession) + name) or b"")
                if q is None: continue
                if p is None: p, url = q, filing_base(cik, accession) + name
                elif q["counts"] and not p["counts"]: p, url = dict(p, counts=q["counts"]), filing_base(cik, accession) + name
                if p["counts"]: break
    except Exception:
        return None
    return p and dict(accession=accession, url=url, **p)

def summed_count(sc):
    """The cover page's shares outstanding as one count: {val, date, classes, left_out, how}. The undimensioned count when
    the page gives one and no class count; otherwise the sum of the counts given per class of the issuer's own equity
    (common, ordinary, ADS or LP units, StatementClassOfStockAxis or no axis); a preferred, debt or unknown-type class, or a
    count given for another legal entity (LegalEntityAxis: a co-registrant), is left out and named in left_out. None when
    no count is left or no count has a date."""
    counts = (sc or {}).get("counts") or []
    whole = [c for c in counts if c["name"] is None]
    per = [c for c in counts if c["name"] is not None]
    if whole and not per:
        c = whole[0]
        return dict(val=c["val"], date=c["date"], classes=[], left_out=[], how="one count (no class given)") if c["date"] else None
    keep, left = [], []
    for c in per:
        own = c["axis"] in (None, "StatementClassOfStockAxis") or "ClassOfStock" in str(c["axis"])
        (keep if own and c["security_type"] in EQUITY_TYPES else left).append(c)
    if not keep and whole:
        c = whole[0]
        return dict(val=c["val"], date=c["date"], classes=[], left_out=[x["name"] for x in left], how="one count (no class given)") if c["date"] else None
    if not keep: return None
    ds = sorted({c["date"] for c in keep if c["date"]})
    if not ds: return None
    return dict(val=sum(c["val"] for c in keep), date=ds[-1], classes=[c["name"] for c in keep],
                counts=[(c["name"], c["val"]) for c in keep],
                left_out=[f"{c['name']} ({c['security_type'] or 'another entity'})" for c in left],
                how=("sum of the classes " if len(keep) > 1 else "the class ") + ", ".join(c["name"] for c in keep))

# ---------------------------------------------------------------- how two share classes compare
# A cover page that counts two classes of common stock (Berkshire's Class A and Class B, Vishay's common and Class B) does
# not say how they compare. Their counts are added only when a filing says how: one class converts into the other at a
# stated ratio ("Each share of Class A common stock is convertible ... into 1,500 shares of Class B common stock": Class A
# counts as 1,500 Class B shares), one-for-one ("on a share for share basis"), or the classes are equal in economic rights
# except voting ("virtually identical in all economic respects except voting rights"). Read from the filing's own text.
_CLASS_REF = re.compile(r"(?i)\bclass\s+([a-z])\b")
_NUM_WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}
_ONE_FOR_ONE = re.compile(r"(?i)\b(?:one\s*-?\s*for\s*-?\s*one|share\s*-?\s*for\s*-?\s*share|one\s*-?\s*to\s*-?\s*one)\b")
_EQUAL_RIGHTS = re.compile(r"(?i)\bidentical in all economic respects\b|\b(?:same|identical|equal)\s+(?:economic\s+)?rights\b[^.]{0,60}\bexcept\b[^.]{0,40}\bvot"
                           r"|\bpari passu in all (?:aspects|respects)\b")
_INTO = re.compile(r"(?i)\binto\s+(?:(one|two|three|four|five|six|seven|eight|nine|ten|\d[\d,]*(?:\.\d+)?)\s+)?(?:shares?\s+of\s+)?"
                   r"(?:(?:our|the|its)\s+)?(?:(class\s+[a-z])\b|(common|ordinary)\b)")
_RESERVED = re.compile(r"(?i)\bshares of (class [a-z]|common)\b[^.]{0,120}?\breserved for the (?:share\s*-?\s*for\s*-?\s*share|one\s*-?\s*for\s*-?\s*one) "
                       r"conversion(?: rights?)? of (?:the |our )?(class [a-z])\b")
# a sentence about another instrument (notes, preferred, warrants, an operating company's units or interests) says nothing
# about how two classes of common stock compare
_OTHER_INSTRUMENT = re.compile(r"(?i)\b(?:notes?|debentures?|preferred|warrants?|units?|interests?|(?:stock|share) options?|debt)\b")

def class_key(name):
    """The class letter a class name or a filing's words give ("Common Class A", "Class B Common Stock" -> "A", "B"), or
    "COMMON" for a class with no letter ("Common Stock", "Heico Common Stock")."""
    m = _CLASS_REF.search(str(name or ""))
    return m.group(1).upper() if m else "COMMON"

def _key_of(words):
    return class_key(words) if _CLASS_REF.search(words or "") else "COMMON"

def conversion_terms(text):
    """[{from, to, ratio, quote}] and [{equal: True, quote}]: what a filing's text says about how its classes of common stock
    compare (see above). from and to are class_key()s; ratio is the number of to-shares one from-share converts into."""
    t = " ".join(str(text or "").split())
    out = []
    for s in re.split(r"(?<=[.;])\s+(?=[A-Z0-9(])", t):
        if len(s) > 700: continue
        q = s if len(s) <= 300 else s[:297].rsplit(" ", 1)[0] + " ..."
        if _EQUAL_RIGHTS.search(s) and re.search(r"(?i)\bclass\s+[a-z]\b|\bclasses of (?:common|ordinary)\b", s) \
                and not any(x.get("equal") for x in out):
            out.append(dict(equal=True, quote=q))
        if not re.search(r"(?i)\bclass\s+[a-z]\b", s): continue
        r = _RESERVED.search(s)
        if r:
            out.append({"from": _key_of(r.group(2)), "to": _key_of(r.group(1)), "ratio": 1.0, "quote": q}); continue
        cv = re.search(r"(?i)\bconvertib\w*", s)
        if not cv or re.search(r"(?i)\bnot\s+convertib|\bnon-?convertib", s) or _OTHER_INSTRUMENT.search(s): continue
        before = list(_CLASS_REF.finditer(s[:cv.start()]))
        into = _INTO.search(s, cv.end())
        if not before or not into: continue
        frm, to = before[-1].group(1).upper(), _key_of(into.group(2) or "")
        n = into.group(1)
        ratio = (_NUM_WORDS.get(n.lower()) or float(n.replace(",", ""))) if n else (1.0 if _ONE_FOR_ONE.search(s) else None)
        if ratio and frm != to: out.append({"from": frm, "to": to, "ratio": float(ratio), "quote": q})
    return out

def class_equivalents(counts, terms):
    """{val, target, ratios, how, quote} counting a cover page's classes [(name, count)] as one figure by the filing's terms
    (conversion_terms): each class that converts into one target class counts as ratio target shares; with no such terms,
    classes equal in economic rights are added as they are. None when the terms do not say how every class compares."""
    keys = [class_key(n) for n, _ in counts or []]
    if len(keys) < 2 or len(set(keys)) != len(keys): return None
    conv = [x for x in terms or [] if not x.get("equal")]
    named = {k for x in conv for k in (x["from"], x["to"])}
    if "COMMON" in named and "COMMON" not in keys:
        # the text's plain "common stock" is the cover's one class it names by no letter of its own (Vishay Precision's
        # cover tags its common stock with the standard Class A member)
        free = [k for k in keys if k not in named]
        if len(free) == 1: conv = [dict(x, **{f: free[0] for f in ("from", "to") if x[f] == "COMMON"}) for x in conv]
    val = dict(zip(keys, (v for _, v in counts)))
    for y in keys:
        rs = {}
        for x in keys:
            if x == y: continue
            hit = next((c for c in conv if c["from"] == x and c["to"] == y), None)
            if not hit: break
            rs[x] = hit["ratio"]
        else:
            name = lambda k: "common stock" if k == "COMMON" else f"Class {k}"
            if all(r == 1 for r in rs.values()):
                how = "; ".join(f"{name(x)} converts one-for-one into {name(y)}" for x in rs) + ": the classes are added"
            else:
                how = "; ".join(f"each {name(x)} share counted as {r:,.0f} {name(y)} shares (its stated conversion ratio)" for x, r in rs.items()) \
                      + f": shares outstanding in {name(y)} equivalents"
            quote = next(c["quote"] for c in conv if c["to"] == y and c["from"] in rs)
            return dict(val=val[y] + sum(r * val[x] for x, r in rs.items()), target=y, ratios=rs, how=how, quote=quote)
    eq = next((x for x in terms or [] if x.get("equal")), None)
    if eq: return dict(val=sum(val.values()), target=None, ratios={}, how="the classes are equal in economic rights: added", quote=eq["quote"])
    return None

def doc_text(b):
    """The plain text of a filed HTML document (tags, scripts and styles dropped, entities read, spaces collapsed)."""
    s = b.decode("utf-8", "replace") if isinstance(b, (bytes, bytearray)) else str(b or "")
    s = re.sub(r"(?is)<(script|style).*?</\1>", " ", s)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", s)).replace("\xa0", " ").split())

def _form25_html_title(s):
    """The class description of a Form 25 filed as HTML (by the issuer): the text between the issuer's address block and
    "(Description of class of securities)"."""
    t = _txt(re.sub(r"(?is)<(script|style).*?</\1>", " ", s))
    m = re.search(r"(?is)principal executive offices\)\s*(.*?)\s*\(Description of class of securities\)", t)
    return " ".join(m.group(1).split()) if m and m.group(1).strip() else None

_PART_START = re.compile(r"^(class [a-z] )?(common|ordinary|american depositary|depositary|preferred|preference|warrants?|rights?|"
                         r"units?|notes?|debentures?|bonds?|limited partner|partnership|shares|stock|subordinate)\b")

def form25_types(title):
    """The security types a Form 25 class description names. One description may name more than one class ("Class A
    Common Stock, Warrants"): each part that starts with a class word (split at commas, semicolons and "and") is typed
    too, so the equity class is never hidden behind another class named first. With fewer than two such typed parts:
    [classify(title)]."""
    whole = classify(title)
    parts = [p for p in re.split(r"\s*[,;]\s*|\s+and\s+", _clean(title)) if p]
    typed = {classify(p) for p in parts if _PART_START.match(p)} - {"unknown"}
    if len(typed) < 2: return [whole]          # one class, however it is worded ("Depositary Shares, each representing ... Preferred")
    return list(dict.fromkeys([whole] + sorted(typed)))

def form25_class(cik, accession, get, doc=None):
    """{title, security_type, url} of the class a Form 25 or 25-NSE removes from listing, or None when not read. doc: the
    filing's primary document (submissions primaryDocument); an exchange's 25-NSE is XML (descriptionClassSecurity of
    primary_doc.xml), an issuer's Form 25 is usually HTML (the text before "(Description of class of securities)")."""
    html_doc = bool(doc) and not str(doc).lower().endswith(".xml")
    url = filing_base(cik, accession) + str(doc).split("/")[-1] if html_doc else form25_url(cik, accession)
    try:
        b = get(url) or b""
    except Exception:
        return None
    s = b.decode("utf-8", "replace") if isinstance(b, (bytes, bytearray)) else str(b)
    if html_doc:
        title = _form25_html_title(s)
    else:
        m = re.search(r"(?is)<descriptionClassSecurity>(.*?)</descriptionClassSecurity>", s)
        title = " ".join(html.unescape(m.group(1)).split()) if m else None
    if not title: return None
    types = form25_types(title)
    return dict(title=title, security_type=next((t for t in types if t in EQUITY_TYPES), types[0]), types=types, url=url)

# ---------------------------------------------------------------- Form 15: whose registration, which class
EQUITY_WORDS = re.compile(r"(?i)\bcommon (stock|shares?|units?)\b|\bordinary shares?\b|\bdepositary (shares|receipts)\b|"
                          r"\blimited partnership units?\b|\bunits representing\b|\bclass [a-z] (shares|stock)\b|\bsubordinate voting\b|"
                          r"\bbeneficial interests?\b|\bcapital stock\b")

def mentions_equity(title):
    """True when a class description names an equity class anywhere in it (a form covering several classes may name the
    shares after the notes, with no separator)."""
    return bool(EQUITY_WORDS.search(str(title or "")))

PLAN = re.compile(r"(?i)\b401\s*\(?k\)?|\bprofit[- ]sharing plan\b|\bsavings plan\b|\bretirement (savings )?plan\b|"
                  r"\bemployee stock (purchase|ownership) plan\b|\bthrift plan\b|\bplan interests?\b|\binterests in the .{0,80}\bplan\b")

def form15_class(cik, accession, get, doc):
    """{registrant, title, types, security_type, plan, url} of a Form 15 (15-12B, 15-12G, 15-15D or 15F): the registrant it
    names ("(Exact name of registrant as specified in its charter)") and the class it covers ("(Title of each class of
    securities covered by this Form)"); plan is True when the registrant or the class is an employee benefit plan (a 401(k)
    plan's own Form 15 says nothing about the issuer's reporting). None when the document cannot be read. Only these two
    fields are read: never a name of a person."""
    if not doc: return None
    url = filing_base(cik, accession) + str(doc).split("/")[-1]
    try:
        b = get(url) or b""
    except Exception:
        return None
    s = b.decode("utf-8", "replace") if isinstance(b, (bytes, bytearray)) else str(b)
    t = _txt(re.sub(r"(?is)<(script|style).*?</\1>", " ", s))
    m = re.search(r"(?is)principal executive offices\)\s*(.*?)\s*\(Title of each class of securities covered by this Form\)", t)
    title = " ".join(m.group(1).split()) if m and m.group(1).strip() else None
    r = re.search(r"(?is)(?:File Number|File No\.?)[:\s]*[0-9][0-9\-]*\s*(.*?)\s*\(Exact name of registrant", t)
    registrant = " ".join(r.group(1).split())[:200] if r and r.group(1).strip() else None
    if not (title or registrant): return None
    types = form25_types(title) if title else ["unknown"]
    return dict(registrant=registrant, title=title, types=types, security_type=next((x for x in types if x in EQUITY_TYPES), types[0]),
                plan=bool(PLAN.search(registrant or "") or PLAN.search(title or "")), url=url)
