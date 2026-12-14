"""The text freeze (D1 ship): the last step of every public copy of a data file under research/ or sectors/.

The repo is public. From D1 on, a tracked data file publishes no text and no number that was not already public at the
baseline commit BASE_COMMIT (e277a58), except the SEC identity and share-count fields the D1 work adds. The freeze is applied
after licensing.public_copy (JSON) and after the report renderers (markdown), so whatever the earlier licensing rules let
through, nothing new reaches a tracked file. Private twins (private/...) are never frozen.

  1. Identity fields come from the new build (the full object, not its public copy): the keys of IDENTITY_TREES (a dict
     or list there is identity as a whole), IDENTITY_LEAVES and IDENTITY_PAIRS, the "name" of a composite-split row (one
     with split_from), the name, label, parent or company of a company record (_COMPANY_KEYS) and a run's digest of a public file (recomputed from the run's tracked source file, run_digest). A
     value is used only when identity_ok accepts it: no
     securities-market vocabulary, no link off sec.gov, and no figure that is not an SEC share count, accession, CIK,
     filing date, form, exchange symbol or a percentage computed from SEC share counts. A value identity_ok refuses is
     treated as any other value (2, 3).
  2. Every other string is kept only if it occurs verbatim as a string in BASE's tracked JSON or markdown (a JSON string, a
     line or a table cell) and the licensing pass left it unchanged, or (restore) its unit cites an SEC filing (a sec.gov
     link or an accession in the same dict that the copy keeps too) - the licensing pass then keeps a string or evidence
     item it would withhold, unless it links a market host or holds a money figure within 1% of a withheld cap; or it is
     the stub. Anything else is replaced whole by STUB. A string is never edited inside. The public copy is a fixed point:
     licensing.public_copy(copy, path) == copy.
  3. A number outside the identity fields is kept only if the same key held the same value for the same record in the
     same file at BASE (a list element is the same record when it shares an id, name, ticker, CIK, ... with BASE's, or
     sits at the same index when one of them has none; see _rid and _Base.has_number), or if it is a structured SEC field
     (a number, or the ISO day of its period, in a fundamentals block built from SEC companyfacts: SEC_TREES); else it is
     null. Licensed numbers (caps, prices, EV, multiples) are already null in the public copy and stay null unless BASE
     published the same value there.
  4. Markdown: a line verbatim in BASE's tracked markdown stays. A table row is checked cell by cell: a cell verbatim in
     BASE's tracked text stays, an identity cell (one made only of identity values and fixed template text of the
     generator source, engine/**/*.py) stays, any other cell becomes STUB. Another line stays only if it is made of fixed
     template text and identity values (and names BASE published); else it becomes its list or heading marker + STUB.
  5. A link stays only if it is verbatim in BASE's tracked text or on sec.gov.
  6. The baseline is read from git (BASE_COMMIT) when the freeze first runs, so the result is deterministic.

Dict keys are left as they are (they are field names, CIKs or names; tests/test_public_freeze.py checks them).
"""
import ast, functools, hashlib, json, os, re, subprocess, sys

BASE_COMMIT = "e277a58"
STUB = "[note kept private]"
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
# the data folders whose tracked files are public copies (documentation, code and test fixtures are not)
FROZEN_DIRS = ("research", "sectors")
FROZEN_EXT = (".json", ".md")

# ---------------------------------------------------------------- identity whitelist (rule 1)
# a dict or list under one of these keys is an identity record as a whole (SEC identity and share-count code: listing,
# reporting and security-type separation, eligibility, coverage reasons, successor and proposed listings, composite splits)
IDENTITY_TREES = frozenset((
    "securities", "listing_status", "reporting_status", "eligibility", "successor", "proposed", "share_dilution",
    "sec_coverage", "identity_source", "unmatched", "absent", "other_listings", "related_listings", "former_tickers",
    "other_venues", "other_sec_lines", "not_scored", "splits", "split", "split_unresolved", "evidence_identity",
))
# scalar (or list of scalar) identity fields
IDENTITY_LEAVES = frozenset((
    "cik", "ciks", "ticker", "tickers", "tickers_unverified", "primary_ticker", "equity_ticker", "equity_reason",
    "former_ticker", "former_tickers", "listing", "listings", "parent_listing", "listing_url", "listing_check", "cik_basis",
    "exchange", "exchanges", "security_type", "security_types", "coverage_reason", "short_note", "identity_note",
    "absent_note", "split_from", "other_venues", "other_sec_lines", "screen_reasons",
    "shares_yoy", "shares_yoy_raw", "shares_yoy_weighted_diluted", "shares_basis", "shares_note", "shares_from", "shares_to",
    "shares_from_accn", "shares_to_accn", "shares_from_date", "shares_to_date", "shares_count_basis",
    "shares_weighted_diluted_basis", "split_or_dilution_note", "split_unresolved", "withheld_count",
))
# a dict with one of these keys is a company record; its name fields are identity (rule 1)
_COMPANY_KEYS = frozenset(("cik", "ciks", "ticker", "tickers", "listing", "listings", "exchange", "exchanges", "listing_status",
                           "reporting_status", "securities", "equity_ticker", "parent_listing"))
_COMPANY_NAME_KEYS = frozenset(("name", "label", "parent", "company"))
# (parent key, key): the share-dilution pillar's reason in the scores ("shares +4.1% YoY")
IDENTITY_PAIRS = frozenset((("dilution", "why"),))
# identity strings that must also read as identity (a list that mixes identity reasons with others: only those)
_SCREEN_IDENTITY = re.compile(r"^\s*(?:Not reporting|Reports? not current|No current SEC|Not an investable|Equity\b|Shares outstanding|"
                              r"Weighted average diluted shares|Listing|Delisted|Pending|Proposed)", re.I)
# the status words that are identity (a listing, reporting, company or research-workflow status). An explicit allowlist: a
# free phrase under "status" ("overweight", "outperform", "oversold", "cheap") is a market view, not identity. Built from the
# values under "status" keys of today's public files (research/**, sectors/**) that the freeze keeps, reviewed by eye; the
# Title Case ICIS permit statuses of sectors/datacenter/data/permits.json ("Operating") are BASE text and need no entry.
#   listing / reporting: exchange_listed, otc, delisted, reporting, reports_not_current, not_registered, unresolved, unknown,
#       none, listed, unlisted, suspended
#   company: public, private, subsidiary, state_owned, group, acquired, divested, merged, terminated, active
#   research workflow / check: ok, confirmed, unverified, verified, corrected, rejected, refuted, pending, lead
#   deal and contract workflow (the supply-chain records): announced, signed, signed_not_billing, nonbinding, completed,
#       under_construction, ramping, prospective, cancelled
_STATUS_WORDS = frozenset((
    "exchange_listed", "otc", "delisted", "reporting", "reports_not_current", "not_registered", "unresolved", "unknown", "none",
    "listed", "unlisted", "suspended",
    "public", "private", "subsidiary", "state_owned", "group", "acquired", "divested", "merged", "terminated", "active",
    "ok", "confirmed", "unverified", "verified", "corrected", "rejected", "refuted", "pending", "lead",
    "announced", "signed", "signed_not_billing", "nonbinding", "completed", "under_construction", "ramping", "prospective",
    "cancelled",
))
# key words of market data: a key with one of them (an underscore- or non-letter-delimited word, or its plural) is never an SEC
# figure, whatever else its name says (pe_ratio, ev_ratio, price_per_share, market_cap_share, float_shares, last_close, adv_usd)
_MARKET_KEY_WORDS = frozenset((
    "price", "market", "mkt", "cap", "mcap", "marketcap", "mktcap", "ev", "pe", "float", "close", "volume", "adv", "yield",
    "dividend", "quote", "valuation", "target", "consensus", "multiple", "pb", "ps", "ebitda", "evebitda", "return", "beta",
    "short", "bid", "ask", "last", "enterprise", "rating", "upside",
))
_MARKET_KEY_SUBSTR = re.compile(r"quote|price|ebitda|marketcap|mktcap|valuation|consensus|dividend|(?<![a-z])close|lastclose|prevclose", re.I)


def market_key(key):
    """The key names market data (a market word as a whole word of the key, or a market stem anywhere in it)."""
    if not isinstance(key, str): return False
    if _MARKET_KEY_SUBSTR.search(key): return True
    for w in re.split(r"[^a-z0-9]+|(?<=[a-z])(?=[A-Z])", key):
        w = w.lower()
        if w in _MARKET_KEY_WORDS or (w.endswith("s") and w[:-1] in _MARKET_KEY_WORDS): return True
    return False


# numbers an identity field may hold: share counts, their change, counts of private items, CIKs (never under a market key)
_ID_NUM_KEY = re.compile(r"(?:^|_)(?:shares?|yoy|pct|percent|count|cik|ratio|factor)(?:_|$)|^n$", re.I)


def id_number_key(key):
    return isinstance(key, str) and not market_key(key) and bool(_ID_NUM_KEY.search(key))

# ---------------------------------------------------------------- what an identity value may say
_SEC_HOST = re.compile(r"^https?://(?:[\w-]+\.)*sec\.gov(?:[/:?#]|$)", re.I)
_ACCN = r"\d{10}-\d{2}-\d{6}"
_ACCN_FULL = re.compile(_ACCN)
_DATE = r"(?:19|20)\d\d-[01]\d-[0-3]\d(?:T\d\d:\d\d(?::\d\d(?:\.\d+)?)?Z?)?"
_LISTING_KEYS = ("listing", "listings", "listing_check", "parent_listing", "other_venues", "exchange", "exchanges")
_HOME_SYMBOL = re.compile(r"(?<![\d.,$])\b\d{4,6}\b(?![\d.,%])")
_FORM = (r"(?:F-6EF|F-6POS|F-6|S-8|10-KT|10-QT|10-K405|10-K|10-Q|20-F|40-F|6-K|8-K12B|8-K12G3|8-K|8-A12B|8-A12G|10-12B|10-12G|15-12B|15-12G|15-15D|"
         r"15F-12B|15F-12G|15F-15D|25-NSE|S-1|F-1|S-4|F-4|S-3|F-3|424B\d|DEF\s?14A|11-K|SC\s?13[DG]|13F-HR|1-A|RW|25)(?:/A)?")
# figures an identity value may hold, removed before the "no other figure" check (order matters: longest shapes first)
_ID_FIGURES = re.compile("|".join((
    r"https?://\S+",
    _ACCN, r"\b\d{18}\b", _DATE,
    r"\bCIK[\s#:]*0*\d{1,10}\b", r"\bcik:\d{1,10}\b",
    r"(?<![\d.,])\d{1,3}(?:,\d{3})+(?![\d,])",                             # a share count 81,634,058 (before forms: "25,1..")
    r"\b\d{1,4}-for-\d{1,4}\b",                                              # a split ratio of SEC share counts (10-for-1)
    r"(?<![\w-])" + _FORM + r"(?![\w-]|[.,]\d)",
    r"\b[A-Za-z][\w .&'/-]{0,40}:\s?[A-Z0-9][A-Z0-9.\-]{0,11}\b",          # EXCH:SYMBOL (a home symbol may be digits)
    r"\b\d{4,6}\.[A-Z]{1,2}\b",                                            # a home symbol written 6501.T, 3008.TW
    r"(?<![\d.,])\d{1,3}(?:,\d{3})+(?![\d,])",                             # a share count 81,634,058
    r"[+\-\u2212]?\d+(?:\.\d+)?%",                                         # a percentage of SEC share counts
    r"\b(?:items?|Item)\s+\d\.\d\d(?:\s*(?:,|and)\s*\d\.\d\d)*",           # 8-K items 3.01, 5.01
    r"\b[1-9]\.(?:0[1-9]|10)\b(?=[^%]*\b(?:8-K|[Ii]tem))",                    # an 8-K item number (1.01 to 9.01) named before "8-K"
    r"\bD1\b|\bR\d\b|\bA2\b|\b12\(?[bg]\)?\b|\bSection\s+1[25]\(?[a-z]?\)?|\b15\(d\)|\b12\(b\)|\b12\(g\)",
)))
_DIGIT = re.compile(r"\d")
# the par or nominal value a security's class title may state ("Common Stock, par value $0.01 per share", "$.10 par value",
# "nominal value NIS 0.01 per share", "par value NT$10"): one amount in a currency, nothing else
_PAR_AMOUNT = r"(?:(?:US|NT|HK|A|C)?\$|\u20ac|\u00a3|\u00a5|NIS|New\s+Israeli\s+Shekels?|Won|Yen|Yuan|RMB|CHF|EUR|USD|GBP|JPY|KRW|TWD|CNY|HKD|SGD|AUD|CAD|SEK|NOK|DKK|PLN|BRL|INR)\s?(?:\d{1,3}(?:,\d{3})*)?(?:\d+)?(?:\.\d+)?"
_PAR_VALUE = re.compile(
    r"(?:(?:par|nominal|stated)\s+value\s+(?:of\s+)?" + _PAR_AMOUNT + r"(?:\s+per(?:\s+(?:ordinary\s+|common\s+)?shares?)?)?"
    r"|" + _PAR_AMOUNT + r"\s+(?:par|nominal|stated)\s+value(?:\s+per(?:\s+(?:ordinary\s+|common\s+)?shares?)?)?)", re.I)
# symbols: a ticker field holds a symbol or a few joined by "/", ",", " " (a home symbol may be digits)
_SYMBOLS = re.compile(r"[A-Za-z0-9][A-Za-z0-9.\-]{0,14}(?:\s*(?:/|,|\s)\s*[A-Za-z0-9][A-Za-z0-9.\-]{0,14}){0,5}")
_HEX12 = re.compile(r"[0-9a-f]{12}")
_PRICE_WORD = re.compile(r"\bprices?\b|\bpriced\b|\bvaluations?\b|\bvalued\s+at\b", re.I)
_TICKER_KEYS = ("ticker", "tickers", "equity_ticker", "former_ticker", "former_tickers", "primary_ticker", "tickers_unverified")
# upper-case codes (EXCH:SYMBOL or a home symbol), a few joined by "/" or ",", with an optional "(unverified)" or "(parent)"
_CODE = r"(?:[A-Z][A-Za-z]{0,9}:)?[A-Z0-9][A-Z0-9.\-]{0,14}(?:\s*\((?:unverified|parent)\))?"
_CODES = re.compile(_CODE + r"(?:\s*[/,]\s*" + _CODE + r"){0,5}")


def _lic():
    from engine.ingestion.market_data import licensing
    return licensing


def _template_digits():
    """Digit-bearing fixed texts of the generator source ("more than 15 months old"): they are template text, not figures."""
    return T().digit_rx


_CURRENCY = re.compile(r"[$\u20ac\u00a3\u00a5\u20a9\u20b9]|\b(?:US|NT|HK|A|C|S)\$|\b(?:USD|EUR|GBP|JPY|CNY|RMB|CAD|AUD|CHF|TWD|KRW|HKD|INR|NIS)\b", re.I)
_NAME_AMOUNT = re.compile(r"\d\s?(?:thousand|million|billion|trillion|bn|mn)\b", re.I)


def plain_company_name(s):
    """A company name that reads as a name: no securities-market vocabulary or link, no comma-grouped number, decimal,
    percentage, currency symbol or amount, and no run of more than four digits ("3M Company", "II-VI", "Toho Titanium Co.,
    Ltd.", "Sintokogio, Ltd.", "Sintokogio (3DCeram Sinto)" pass; "Acme Corp has 81,634,058 shares" does not)."""
    if not isinstance(s, str): return False
    if s == STUB: return True
    if not s.strip() or len(s) > 160 or "\n" in s: return False
    L = _lic()
    if L.market_words(s) or L.names_market_host(s) or L.partial_cut(s) or L.quote_day_text(s) or _PRICE_WORD.search(s): return False
    if L.URL_RX.search(s) or re.search(r"https?:|www\.", s, re.I): return False
    if re.search(r"\d,\d|\d\.\d|\.\d|%", s): return False
    if _CURRENCY.search(s) or _NAME_AMOUNT.search(s): return False
    if re.search(r"\d{5,}", s): return False
    return True


def identity_text_ok(s, key=None):
    """A string an identity field may hold: no securities-market vocabulary or market link, links only on sec.gov, and no
    figure other than an accession, a CIK, a filing date, a form, an exchange symbol, an SEC share count or a percentage.
    The name of a company (key name, label, parent or company) is held to plain_company_name: no figure at all but a short
    digit run, whatever an SEC share count or percentage would allow elsewhere. A class title of a security (key title) may
    state its par value."""
    if not isinstance(s, str): return False
    if s == STUB: return True
    if key in _COMPANY_NAME_KEYS: return plain_company_name(s)
    if key in ("cik", "ciks") and re.fullmatch(r"\d{1,10}", s.strip()): return True             # a CIK, zero-padded or not
    if key in _TICKER_KEYS and _CODES.fullmatch(s.strip()) and len(s) <= 60: return True   # a symbol is no market word ("CAP")
    L = _lic()
    if L.market_words(s) or L.names_market_host(s) or L.partial_cut(s) or L.quote_day_text(s) or _PRICE_WORD.search(s): return False
    for u in L.URL_RX.findall(s):
        if not _SEC_HOST.match(u.strip().rstrip(".,;:)'\"")): return False
    if key in _TICKER_KEYS:
        if _SYMBOLS.fullmatch(s.strip()) and len(s) <= 60 and not re.search(r"(?<![\w.])[a-z]{3,}(?![\w.])", s): return True
    if key == "title" and _PAR_VALUE.search(s):
        # an SEC class title that states its par value: the amount of it is the only figure the title may hold
        # (a title with no par clause, such as "5.00% Series A Preferred Stock", reads as any identity string)
        return not _DIGIT.search(_PAR_VALUE.sub(" ", s))
    if key == "title" and _CURRENCY.search(s): return False         # an amount that is no par value ("Liquidation Value $25 Per Share")
    t = _ID_FIGURES.sub(" ", s)
    if key in _LISTING_KEYS: t = _HOME_SYMBOL.sub(" ", t)                                  # a bare home symbol (KRX 000660)
    rx = _template_digits()
    if rx is not None: t = rx.sub(" ", t)
    return not _DIGIT.search(t)


def identity_ok(v, key=None):
    """identity_text_ok over a value and everything below it; numbers only under a share, count or CIK key."""
    if v is None or isinstance(v, bool): return True
    if isinstance(v, str): return identity_text_ok(v, key)
    if isinstance(v, (int, float)): return id_number_key(key)
    if isinstance(v, list): return all(identity_ok(x, key) for x in v)
    if isinstance(v, dict): return all(identity_ok(x, k) for k, x in v.items())
    return False


# ---------------------------------------------------------------- the baseline (BASE_COMMIT)
class _Base:
    """BASE's tracked JSON and markdown: their strings, lines and table cells (text), links, names and, per file, the
    numbers by record path."""
    def __init__(self, commit=BASE_COMMIT, repo=REPO):
        self.commit, self.repo = commit, repo
        try:
            names = subprocess.run(["git", "ls-tree", "-r", "--name-only", commit], cwd=repo, capture_output=True, text=True,
                                   check=True).stdout.split("\n")
        except (OSError, subprocess.CalledProcessError) as e:
            raise RuntimeError(f"freeze: cannot read the baseline {commit} from git in {repo}: {e}")
        self.paths = [n for n in names if n.endswith(FROZEN_EXT)]
        blobs = _cat(repo, commit, self.paths)
        self.blobs = blobs
        text, urls, names_, lines, keys = set(), set(), set(), set(), set()
        L = _lic()
        def walk(o, k):
            if isinstance(o, dict):
                for kk, v in o.items(): keys.add(kk); walk(v, kk)
            elif isinstance(o, list):
                for v in o: walk(v, k)
            elif isinstance(o, str):
                text.add(o)
                if k in _NAME_KEYS and len(o) <= 120: names_.add(o)
        for n, b in blobs.items():
            s = b.decode("utf-8", "replace")
            for u in L.URL_RX.findall(s): urls.add(_norm_url(u))
            if n.endswith(".json"):
                try: walk(json.loads(s), None)
                except ValueError: pass
            else:
                for line in s.split("\n"):
                    lines.add(line); text.add(line); text.add(line.strip())
                    if _TABLE_ROW.match(line):
                        for c in _cells(line): text.add(c.strip())
        self.text, self.urls, self.names, self.lines = frozenset(text), frozenset(urls), frozenset(names_), frozenset(lines)
        self.keys = frozenset(keys)   # the dict keys of BASE's tracked JSON
        self._nums = {}

    def numbers(self, rel):
        """{(key path, value): [record paths]} of the numbers of BASE's copy of the file rel (empty when BASE had no such
        file). A key path names dict keys and "[]" for list levels; a record path gives each list level's _Rid."""
        if rel not in self._nums:
            out = {}
            b = self.blobs.get(rel)
            if b is not None and rel.endswith(".json"):
                try: o = json.loads(b.decode("utf-8", "replace"))
                except ValueError: o = None
                def walk(o, np):
                    if isinstance(o, dict):
                        for k, v in o.items(): walk(v, np + (k,))
                    elif isinstance(o, list):
                        for i, v in enumerate(o): walk(v, np + (_rid(v, i),))
                    elif isinstance(o, (int, float)) and not isinstance(o, bool):
                        out.setdefault((_keypath(np), float(o)), []).append(np)
                walk(o, ())
            self._nums[rel] = out
        return self._nums[rel]

    def has_number(self, rel, np, value):
        """The number value sat at BASE under the same keys of the same record (rule 3): np is its record path (dict keys
        and _Rid per list level). A list element is the same record when it shares an id (_RID_KEYS) with BASE's element,
        or, when either of them has no id, when it sits at the same index."""
        cands = self.numbers(rel).get((_keypath(np), float(value)))
        if not cands: return False
        return any(all(a == b if isinstance(a, str) else a.same(b) for a, b in zip(np, c)) for c in cands)

    def has_text(self, s):
        return s in self.text

    def has_url(self, u):
        return _norm_url(u) in self.urls


def _cat(repo, commit, paths):
    if not paths: return {}
    p = subprocess.run(["git", "cat-file", "--batch"], input="".join(f"{commit}:{n}\n" for n in paths).encode(), cwd=repo,
                       capture_output=True, check=True)
    out, pos, blobs = p.stdout, 0, {}
    for n in paths:
        nl = out.index(b"\n", pos)
        hdr = out[pos:nl].split()
        if len(hdr) < 3 or hdr[1] == b"missing":
            pos = nl + 1; continue
        size = int(hdr[2])
        blobs[n] = out[nl + 1:nl + 1 + size]
        pos = nl + 1 + size + 1
    return blobs


_BASE = {}

def base(commit=BASE_COMMIT):
    if commit not in _BASE: _BASE[commit] = _Base(commit)
    return _BASE[commit]


def _norm_url(u):
    return u.strip().rstrip(".,;:)'\"]>")


# ---------------------------------------------------------------- record paths (rule 3)
_RID_KEYS = ("id", "node_id", "name", "ticker", "cik", "key", "slug", "code", "field", "symbol", "company", "chain", "file", "path",
             "accession", "url", "form", "kind", "title")
_NAME_KEYS = frozenset(("name", "names", "company", "parent", "label", "customer", "supplier", "counterparty", "buyer", "seller",
                        "owner", "members", "id", "node_id", "node", "chain", "split_from", "into", "absent"))

class _Rid:
    """The id of a list element along a record path: every k=v of _RID_KEYS it holds, and its index."""
    __slots__ = ("ids", "i")

    def __init__(self, ids, i): self.ids, self.i = ids, i

    def same(self, o):
        if not isinstance(o, _Rid): return False
        if self.ids and o.ids: return bool(self.ids & o.ids)
        return self.i == o.i

    def __repr__(self): return f"_Rid({sorted(self.ids)!r}, {self.i})"


def _rid(o, i):
    ids = frozenset(f"{k}={v}" for k in _RID_KEYS for v in ((o.get(k) if isinstance(o, dict) else None),)
                    if isinstance(v, (str, int)) and not isinstance(v, bool) and v != "")
    return _Rid(ids, i)


def _keypath(np):
    return tuple(e if isinstance(e, str) else "[]" for e in np)


# ---------------------------------------------------------------- template text of the generators (rule 4)
class _Templates:
    """The fixed texts of the engine's source (string constants that are not docstrings, the fixed parts of f-strings and
    format strings), as cores (outer punctuation and white space stripped), indexed by their first word."""
    def __init__(self, root=REPO):
        cores = set()
        for d, _, fs in os.walk(os.path.join(root, "engine")):
            if "__pycache__" in d: continue
            for f in fs:
                if not f.endswith(".py"): continue
                try: tree = ast.parse(open(os.path.join(d, f), encoding="utf-8").read())
                except (SyntaxError, OSError, UnicodeDecodeError): continue
                docs = set()
                for node in ast.walk(tree):
                    if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and node.body:
                        b0 = node.body[0]
                        if isinstance(b0, ast.Expr) and isinstance(b0.value, ast.Constant) and isinstance(b0.value.value, str):
                            docs.add(id(b0.value))
                    elif isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant): docs.add(id(node.value))
                for node in ast.walk(tree):
                    if isinstance(node, ast.JoinedStr):
                        for v in node.values:
                            if isinstance(v, ast.Constant) and isinstance(v.value, str):
                                cores.update(_cores(v.value)); docs.add(id(v))
                for node in ast.walk(tree):
                    if isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in docs:
                        s = node.value
                        if re.fullmatch(r"[A-Za-z_][\w]*", s): continue       # a key or identifier, not a template
                        cores.update(_cores(s))
        cores.update(_cores(STUB))
        self.cores = cores
        dig = sorted((c for c in cores if _DIGIT.search(c) and len(c) >= 6), key=len, reverse=True)
        self.digit_rx = re.compile("|".join(re.escape(c) for c in dig)) if dig else None


_PLACEHOLDER_SPLIT = re.compile(r"\{[^{}]*\}|%[-+ #0]*\d*(?:\.\d+)?[sdfrxi]|\n")
_EDGE = re.compile(r"^[^\w]+|[^\w]+$")

def _cores(s):
    out = []
    for part in _PLACEHOLDER_SPLIT.split(s):
        c = _EDGE.sub("", part)
        if c and re.search(r"\w", c): out.append(c)
    return out


_T = {}

def T():
    if "t" not in _T: _T["t"] = _Templates()
    return _T["t"]


# ---------------------------------------------------------------- identity values of the current tree (rule 4 pieces)
_ID_CACHE = {}

def data_files(root=REPO, tracked_only=False):
    """The public data files (research/**, sectors/** .json and .md) git tracks or would track (untracked, not ignored)."""
    args = ["git", "ls-files"] + ([] if tracked_only else ["-co", "--exclude-standard"])
    out = subprocess.run(args, cwd=root, capture_output=True, text=True, check=True).stdout.split("\n")
    return sorted({f for f in out if f.endswith(FROZEN_EXT) and f.split("/", 1)[0] in FROZEN_DIRS and os.path.isfile(os.path.join(root, f))})


def identity_values(root=REPO):
    """The identity strings of the current public JSON files (what an md line may show besides template text)."""
    files = [f for f in data_files(root) if f.endswith(".json")]
    key = tuple((f, os.path.getmtime(os.path.join(root, f))) for f in files)
    if _ID_CACHE.get("key") != key:
        vals = set()
        for f in files:
            try: o = json.load(open(os.path.join(root, f), encoding="utf-8"))
            except (ValueError, OSError): continue
            for s in iter_identity_strings(o): vals.add(s)
        _ID_CACHE.update(key=key, vals=frozenset(vals), pieces=None)
    return _ID_CACHE["vals"]


def iter_identity_strings(o):
    """The strings of o that sit in identity fields and that identity_ok accepts."""
    out = []
    def walk(o, keys, parent, tree):
        if isinstance(o, dict):
            for k, v in o.items():
                kind = tree or _identity_kind(k, v, o, keys)
                walk(v, keys + (k,), o, kind)
        elif isinstance(o, list):
            for v in o: walk(v, keys, parent, tree)
        elif isinstance(o, str) and tree:
            k = keys[-1] if keys else None
            if tree != "digest" and identity_text_ok(o, k) and o != STUB: out.append(o)
    walk(o, (), None, None)
    return out


def _identity_kind(k, v, parent, keys):
    """The identity class of the value v under key k of dict parent (keys: the dict keys above parent), or None."""
    if k in IDENTITY_TREES and isinstance(v, (dict, list)): return "tree"
    if k in IDENTITY_LEAVES: return "screen" if k == "screen_reasons" else "leaf"
    if keys and (keys[-1], k) in IDENTITY_PAIRS: return "leaf"
    if k == "name" and isinstance(parent, dict) and parent.get("split_from"): return "leaf"
    # the name of a company record (one with a CIK, ticker, listing or SEC status field): a composite row's split rows
    # and merged makers carry new names; identity_text_ok still refuses one with market words or a figure
    if k in _COMPANY_NAME_KEYS and isinstance(v, str) and isinstance(parent, dict) and _COMPANY_KEYS & parent.keys(): return "leaf"
    if k == "digest" and "runs" in keys: return "digest"
    if k == "status" and isinstance(v, str) and v in _STATUS_WORDS: return "leaf"
    # an SEC accession number is identity wherever it sits (a filing reference, no market figure)
    if isinstance(v, str) and _ACCN_FULL.fullmatch(v): return "leaf"
    if isinstance(v, list) and v and all(isinstance(x, str) and _ACCN_FULL.fullmatch(x) for x in v): return "leaf"
    return None


# ---------------------------------------------------------------- where the freeze applies
def frozen_path(path):
    """The repo-relative path when path is a public data file of this repository (research/ or sectors/, .json or .md,
    outside private/), else None. Files under a temporary root (tests) are not frozen."""
    if not isinstance(path, str): return None
    try:
        from engine import config
        if os.path.realpath(config.ROOT) != os.path.realpath(REPO): return None
    except ImportError:
        pass
    p = os.path.realpath(path)
    if not p.startswith(os.path.realpath(REPO) + os.sep): return None
    rel = os.path.relpath(p, os.path.realpath(REPO)).replace(os.sep, "/")
    if rel.split("/", 1)[0] not in FROZEN_DIRS or not rel.endswith(FROZEN_EXT): return None
    return rel


# ---------------------------------------------------------------- restore (rule 2, the licensing pass's side)
def cites_sec(d, keeps=None):
    """A dict that cites an SEC filing: a sec.gov link or an accession number among its own values (or in a source dict).
    keeps(key, s): whether the citing string s stays in the public copy (a citation the copy drops cites nothing there)."""
    if not isinstance(d, dict): return False
    L = _lic()
    for k, v in d.items():
        vals = [(k, v)] if isinstance(v, str) else [(j, x) for j, x in v.items() if isinstance(x, str)] if isinstance(v, dict) and k in (
            "source", "src", "filing", "doc") else []
        for j, s in vals:
            if not (L.ACCESSION.search(s) or any(_SEC_HOST.match(_norm_url(u)) for u in L.URL_RX.findall(s))): continue
            if keeps is None or keeps(j, s): return True
    return False


# a money amount at any precision (the value guard's reading in tests/test_quotes_private.py): a currency before it, or a scale
# word after it
_NUM = r"(?:\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d[\d_]*(?:\.\d+)?|\.\d+)"
_SCALE_W = r"(?:thousand|million|billion|trillion|bn|mn|mm|tn|k|m|b|t)"
_MONEY = re.compile(r"(?:(?:US\$|\$|USD\s?)\s?~?(?P<n1>" + _NUM + r")(?:\s?(?P<s1>" + _SCALE_W + r")(?![A-Za-z0-9]))?"
                    r"|(?<![\w.])~?(?P<n2>" + _NUM + r")\s?(?P<s2>" + _SCALE_W + r")(?![A-Za-z0-9]))", re.I)
_MONEY_SCALE = {"k": 1e3, "thousand": 1e3, "m": 1e6, "mn": 1e6, "mm": 1e6, "million": 1e6, "b": 1e9, "bn": 1e9, "billion": 1e9,
                "t": 1e12, "tn": 1e12, "trillion": 1e12}


class Restore:
    """What the licensing pass may keep although it would withhold it: a string verbatim in BASE whose unit cites an SEC
    filing. Never a string that links a market host, and never one with a figure that rounds to a withheld cap (caps: the
    [(value, tickers, names)] the licensing pass withholds, the private quote-site caps among them)."""
    def __init__(self, stats=None, caps=()):
        self.B, self.stats = base(), stats
        self.caps = [float(c[0]) for c in caps if isinstance(c[0], (int, float)) and c[0]]
        self.n = 0
        self.gone = set()       # ids of the strings the licensing pass withholds in the scope it is deciding (set by the pass)

    def _keeps(self, own):
        """keeps(key, s) for cites_sec: the citation is one of the unit's own strings (kept with it), or a string the pass
        keeps and the freeze keeps too (BASE text, a sec.gov link or an identity value). So a copy of the copy restores the
        same strings: the public copy is a fixed point."""
        L = _lic()
        def keeps(k, s):
            if id(s) in own: return True
            if id(s) in self.gone: return False
            if self.B.has_text(s): return True
            t = s.strip()
            if L.URL_RX.fullmatch(t) and _SEC_HOST.match(t): return True
            return k in IDENTITY_LEAVES and identity_text_ok(s, k)
        return keeps

    def _gives_cap(self, s):
        """s holds a figure that reads as a withheld cap: one the licensing pass reads (three or more digits) within its
        last digit or 0.5%, or any money amount ("$1.2B", "1.2bn", "US$ 730M") within 1% (as the value guard reads them)."""
        if not self.caps: return False
        for f in _lic().figures(s):
            v, tol = f[0], f[1]
            if any(abs(v - c) <= max(tol, 0.005 * c) for c in self.caps): return True
        for m in _MONEY.finditer(s):
            n, sc = m.group("n1") or m.group("n2"), (m.group("s1") or m.group("s2") or "").lower()
            try: v = float(n.replace(",", "").replace("_", "")) * _MONEY_SCALE.get(sc, 1)
            except ValueError: continue
            if v > 0 and any(abs(v - c) <= 0.01 * c for c in self.caps): return True
        return False

    def string(self, s, parent):
        L = _lic()
        if not (isinstance(s, str) and self.B.has_text(s) and cites_sec(parent, self._keeps({id(s)}))): return False
        if L.names_market_host(s) or self._gives_cap(s): return False
        self.n += 1
        return True

    def item(self, node, strings):
        L = _lic()
        strs = [s for s in strings if isinstance(s, str)]
        if not cites_sec(node, self._keeps({id(s) for s in strs})): return False
        if not all(self.B.has_text(s) for s in strs): return False
        if any(L.names_market_host(s) or self._gives_cap(s) for s in strs): return False
        self.n += len(strs)
        return True


# ---------------------------------------------------------------- the JSON freeze (rules 1, 2, 3, 5)
class _Stats:
    def __init__(self):
        self.stubbed = self.nulled = self.identity = self.urls = self.sec = 0
        self.stub_paths = []


_NO = object()
# structured SEC fields (rule 3): the fundamentals blocks are built from the filer's own tagged statements (data.sec.gov
# companyfacts, engine/valuation/fundamentals.py, sec_search.fundamentals); a number there, or the ISO day of its period,
# is an SEC figure. A key in market vocabulary is never one.
SEC_TREES = frozenset(("f", "fundamentals"))
_ISO_DAY = re.compile(r"(?:19|20)\d\d-[01]\d-[0-3]\d")
_MARKET_KEY = re.compile(r"market|price|quote|cap(?:_|$)|(?:^|_)ev(?:_|$)|enterprise|valuation|float|target|consensus|multiple|(?:^|_)pe(?:_|$)", re.I)


_QUOTE_DATE_KEY = re.compile(r"quote|price|close", re.I)


def sec_field(np):
    """The value at record path np sits in a structured SEC field (a fundamentals block, under a key that is no market word:
    neither _MARKET_KEY nor market_key, so last_close, close, volume, adv_usd, evebitda, pb, dividend_yield and quote_date
    are not SEC figures)."""
    keys = [e for e in np if isinstance(e, str)]
    return any(k in SEC_TREES for k in keys[:-1]) and bool(keys) and not _MARKET_KEY.search(keys[-1]) and not market_key(keys[-1])


def sec_day(np):
    """An ISO day at record path np is an SEC period date: a structured SEC field whose key does not name a quote, price or close."""
    keys = [e for e in np if isinstance(e, str)]
    return sec_field(np) and not any(_QUOTE_DATE_KEY.search(k) for k in keys[-1:])


def run_digest(src, root=None):
    """sha1(json.dumps(<tracked file src>, sort_keys=True, ensure_ascii=False))[:12] for a run's source research file under
    research/ or sectors/ (recursive.public_digest of its public copy), or None when it is no such file."""
    if not isinstance(src, str) or not src.endswith(".json"): return None
    root = root or REPO
    p = src if os.path.isabs(src) else os.path.join(root, src)
    if frozen_path(p) is None or not os.path.isfile(p): return None
    st = os.stat(p)
    key = (p, st.st_mtime_ns, st.st_size)
    if key not in _DIGESTS:
        try: o = json.load(open(p, encoding="utf-8"))
        except ValueError: return None
        _DIGESTS[key] = hashlib.sha1(json.dumps(o, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:12]
    return _DIGESTS[key]


_DIGESTS = {}


def freeze_json(full, pub, rel, stats=None, restored=0):
    """The frozen public copy of the file rel: pub is licensing's public copy of full (its private twin)."""
    B = base()
    st = _Stats()

    def leaf(f, p, k, np, mode, path):
        # p: the public value, f: the full value (_NO when it has no counterpart)
        if mode == "digest":
            if isinstance(p, str) and _HEX12.fullmatch(p): st.identity += 1; return p
            return plain(p, np, path)
        # The private value f is tried before p only where the licensing pass withheld an SEC fact (p is the stub or null, f is
        # not): the pass reads a share-count text or number as a held figure ("shares_basis": "... 37,010,000 ..."), and the
        # identity gate below then decides on f itself. Never for the name of a company (name, label, parent, company), and never
        # when the pass changed the value to another one (p != f, p neither stub nor null): p is then the public value.
        withheld = f is not _NO and f is not None and f != STUB and (p is None or p == STUB) and f != p
        if withheld and k in _COMPANY_NAME_KEYS and isinstance(f, str) and base().has_text(f) and plain_company_name(f):
            # a name verbatim in BASE (already public there) that the pass withheld for a coincidental figure ("(TSE:5401)")
            st.identity += 1; return f
        for cand in ((f, p) if withheld and k not in _COMPANY_NAME_KEYS else (p,)):
            if isinstance(cand, (dict, list)): continue
            if mode == "screen":
                ok = cand is None or isinstance(cand, str) and identity_text_ok(cand, k) and bool(_SCREEN_IDENTITY.search(cand))
            else:
                ok = identity_ok(cand, k)
            if ok:
                st.identity += 1; return cand
        return plain(p, np, path)

    def plain(p, np, path):
        if p is None or isinstance(p, bool): return p
        if isinstance(p, (int, float)):
            if B.has_number(rel, np, p) or sec_field(np): st.sec += not B.has_number(rel, np, p); return p
            st.nulled += 1
            return None
        if isinstance(p, str):
            if p == STUB: return p
            if B.has_text(p): return p
            if sec_day(np) and _ISO_DAY.fullmatch(p): st.sec += 1; return p
            t = p.strip()
            L = _lic()
            if L.URL_RX.fullmatch(t) and _SEC_HOST.match(t): st.urls += 1; return p
            st.stubbed += 1; st.stub_paths.append(path)
            return STUB
        return p

    def walk(f, p, keys, np, mode, path):
        if isinstance(p, dict):
            fd = f if isinstance(f, dict) else {}
            out = {}
            for k, v in p.items():
                fv = fd[k] if k in fd else _NO
                m = mode or _identity_kind(k, fv if fv is not _NO else v, fd or p, keys)
                if m == "digest":
                    # a run's digest is that of its research file as tracked now (the file is itself a frozen public copy)
                    d = run_digest(p.get("source"))
                    if d: st.identity += 1; out[k] = d; continue
                if m and not isinstance(v, (dict, list)):
                    out[k] = leaf(fv, v, k, np + (k,), m, f"{path}.{k}"); continue
                if m in ("tree", "leaf") and not mode:
                    # an identity record: the full one when all of it reads as identity, else leaf by leaf
                    src = fv if fv is not _NO and isinstance(fv, (dict, list)) and _same_shape(fv, v) else v
                    if identity_ok(src, k):
                        st.identity += _count_leaves(src); out[k] = json.loads(json.dumps(src)); continue
                out[k] = walk(fv, v, keys + (k,), np + (k,), m, f"{path}.{k}")
            return out
        if isinstance(p, list):
            fl = f if isinstance(f, list) and len(f) == len(p) else None
            out = []
            for i, v in enumerate(p):
                fv = fl[i] if fl is not None else _NO
                if mode and not isinstance(v, (dict, list)):
                    out.append(leaf(fv, v, keys[-1] if keys else None, np + (_rid(v, i),), mode, f"{path}[{i}]"))
                else:
                    out.append(walk(fv, v, keys, np + (_rid(v, i),), mode, f"{path}[{i}]"))
            return out
        if mode: return leaf(f, p, keys[-1] if keys else None, np, mode, path)
        return plain(p, np, path)

    out = walk(full, pub, (), (), None, "$")
    _restore_node_names(full, out, st)
    if stats is not None:
        stats["freeze_stubbed"] = stats.get("freeze_stubbed", 0) + st.stubbed
        stats["freeze_nulled"] = stats.get("freeze_nulled", 0) + st.nulled
        stats["freeze_identity"] = stats.get("freeze_identity", 0) + st.identity
        stats["freeze_sec_fields"] = stats.get("freeze_sec_fields", 0) + st.sec
        stats["freeze_restored"] = stats.get("freeze_restored", 0) + restored
        stats.setdefault("freeze_stub_paths", []).extend(st.stub_paths)
    return out


# a size or rating a part name may state ("200/300mm", "150/200 mm", "1200V", "8-inch"): digits with a length, voltage or power unit
_PART_SIZE = re.compile(r"\d+(?:\.\d+)?(?:\s?/\s?\d+(?:\.\d+)?)*\s?(?:mm|nm|um|\u00b5m|kv|v|ka|a|kw|mw|gw|ghz|mhz|inch|in)(?![A-Za-z])", re.I)


def part_name_ok(s):
    """A node (part) name that is plain part vocabulary: text verbatim in BASE, no market vocabulary, link, currency, percentage
    or comma-grouped number, and no figure but a size or rating with its unit ("Photonics-SOI wafers (200/300mm)")."""
    if not isinstance(s, str) or s == STUB or not s.strip() or len(s) > 160 or "\n" in s: return False
    if not base().has_text(s): return False
    L = _lic()
    if L.market_words(s) or L.names_market_host(s) or L.partial_cut(s) or L.quote_day_text(s) or _PRICE_WORD.search(s): return False
    if L.URL_RX.search(s) or re.search(r"[$%\u20ac\u00a3\u00a5]|\d,\d|https?:|www\.", s): return False
    t = _PART_SIZE.sub(" ", s)
    return not re.search(r"(?<![\w-])\d+(?:\.\d+)?(?![\w-])|\d{5,}", t)


def _restore_node_names(full, out, st):
    """The licensing pass withholds a string that holds a figure equal to a withheld number ("held"), and a part name such as
    "Photonics-SOI wafers (200/300mm)" holds sizes. Restore, in a chain record (a dict with "chain" and a "nodes" list):
      - a node name that part_name_ok (plain part vocabulary verbatim in BASE);
      - a child (its "id") or link (its "node_id", "chain") name that equals the public name of the node it points to in the
        same file (so that name is already published there).
    Only a name the pass replaced by STUB is touched, and only by the full file's own value."""
    def chains(f, o):
        if isinstance(o, dict) and isinstance(f, dict):
            if isinstance(o.get("chain"), str) and isinstance(o.get("nodes"), list) and isinstance(f.get("nodes"), list) \
                    and len(f["nodes"]) == len(o["nodes"]):
                yield f, o
            for k, v in o.items():
                if k in f: yield from chains(f[k], v)
        elif isinstance(o, list) and isinstance(f, list) and len(o) == len(f):
            for a, b in zip(f, o): yield from chains(a, b)
    found = list(chains(full, out))
    for f, o in found:
        for fn, on in zip(f["nodes"], o["nodes"]):
            if isinstance(fn, dict) and isinstance(on, dict) and on.get("name") == STUB and part_name_ok(fn.get("name")):
                on["name"] = fn["name"]; st.identity += 1
    names = {}
    for f, o in found:
        for on in o["nodes"]:
            if isinstance(on, dict) and isinstance(on.get("id"), str) and isinstance(on.get("name"), str) and on["name"] != STUB:
                names.setdefault((o["chain"], on["id"]), on["name"])
    for f, o in found:
        for fn, on in zip(f["nodes"], o["nodes"]):
            if not (isinstance(fn, dict) and isinstance(on, dict)): continue
            for lst, idk in (("children", "id"), ("links", "node_id")):
                fl, ol = fn.get(lst), on.get(lst)
                if not (isinstance(fl, list) and isinstance(ol, list) and len(fl) == len(ol)): continue
                for fc, oc in zip(fl, ol):
                    if not (isinstance(fc, dict) and isinstance(oc, dict)) or oc.get("name") != STUB: continue
                    target = (oc.get("chain") if isinstance(oc.get("chain"), str) else o["chain"], oc.get(idk))
                    if isinstance(fc.get("name"), str) and names.get(target) == fc["name"]:
                        oc["name"] = fc["name"]; st.identity += 1


def _same_shape(a, b):
    """The full identity record a has the public one's shape (no item the licensing pass dropped is added back)."""
    if isinstance(a, dict) and isinstance(b, dict): return set(a) == set(b) and all(_same_shape(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list): return len(a) == len(b) and all(_same_shape(x, y) for x, y in zip(a, b))
    return not isinstance(a, (dict, list)) and not isinstance(b, (dict, list))


def _count_leaves(o):
    if isinstance(o, dict): return sum(_count_leaves(v) for v in o.values())
    if isinstance(o, list): return sum(_count_leaves(v) for v in o)
    return 1


# ---------------------------------------------------------------- the markdown freeze (rules 4, 5)
_TABLE_ROW = re.compile(r"^\s*\|.*\|\s*$")
_RULE = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(?:\|\s*:?-{2,}:?\s*)*\|?\s*$")
_MARKER = re.compile(r"^\s*(?:>\s*)*(?:#{1,6}\s+|[-*+]\s+(?:\[[ xX]\]\s+)?|\d+[.)]\s+)?")
_TOKEN = re.compile(r"\w+|\s+|[^\w\s]")
# identity-shaped tokens a line may hold anywhere: accessions, filing dates, CIKs, forms, changes of SEC share counts
_ID_TOKEN = re.compile("|".join((
    _ACCN, _DATE, r"CIK\s0*\d{1,10}", r"cik:\d{1,10}", r"(?<![\w-])" + _FORM + r"(?![\w-])",
    r"[Ss]hares(?:\s+outstanding)?(?:\s+(?:rose|fell|grew|declined|changed))?\s+[+\-\u2212]?\d+(?:\.\d+)?%(?:\s+(?:y/y|YoY|in\s+a\s+year))?",
    r"[Ww]eighted\s+average\s+diluted\s+shares\s+[+\-\u2212]?\d+(?:\.\d+)?%(?:\s+y/y)?",
)))


def _cells(line):
    parts = re.split(r"(?<!\\)\|", line)
    return parts[1:-1] if len(parts) >= 3 else parts


class _Pieces:
    """Allowed pieces of a new md line: template cores, identity values, BASE names and the stub, by first word."""
    def __init__(self, idvals):
        B = base()
        idx = {}
        for c in set(T().cores) | {x for v in idvals for x in [_EDGE.sub("", v)] if x} | {x for v in B.names for x in [_EDGE.sub("", v)] if x}:
            m = re.match(r"\w+", c)
            if m: idx.setdefault(m.group(0), []).append(c)
        for k in idx: idx[k].sort(key=len, reverse=True)
        self.idx = idx

    def covers(self, s):
        """True when s is made only of pieces, identity-shaped tokens, white space and punctuation (token boundaries)."""
        toks = [(m.start(), m.end(), m.group(0)) for m in _TOKEN.finditer(s)]
        n = len(toks)
        if not n: return True
        at = {a: i for i, (a, _, _) in enumerate(toks)}
        at[len(s)] = n
        reach = [False] * (n + 1); reach[0] = True
        for i in range(n):
            if not reach[i]: continue
            a, b, t = toks[i]
            if not re.match(r"\w", t):
                reach[i + 1] = True; continue
            m = _ID_TOKEN.match(s, a)
            if m and m.end() in at: reach[at[m.end()]] = True
            for c in self.idx.get(t, ()):
                e = a + len(c)
                if e in at and not reach[at[e]] and s.startswith(c, a): reach[at[e]] = True
        return reach[n]


def _pieces():
    vals = identity_values()
    if _ID_CACHE.get("pieces") is None: _ID_CACHE["pieces"] = _Pieces(vals)
    return _ID_CACHE["pieces"]


def _urls_ok(s):
    L, B = _lic(), base()
    return all(_SEC_HOST.match(_norm_url(u)) or B.has_url(u) for u in L.URL_RX.findall(s))


def freeze_text(text, rel=None, stats=None):
    """The frozen public text of a markdown report (rule 4)."""
    if not isinstance(text, str) or not text: return text
    B = base()
    P = None
    out, nst = [], 0
    for line in text.split("\n"):
        if line in B.lines or not line.strip() or _RULE.match(line):
            out.append(line); continue
        if P is None: P = _pieces()
        if _TABLE_ROW.match(line):
            parts = re.split(r"(?<!\\)(\|)", line)
            for i, c in enumerate(parts):
                if c == "|" or not c.strip(): continue
                if i == 0 or i == len(parts) - 1: continue
                t = c.strip()
                if t == STUB or (B.has_text(t) and _urls_ok(t)) or (_urls_ok(t) and P.covers(t)): continue
                lead, trail = re.match(r"^\s*", c).group(0), re.search(r"\s*$", c).group(0)
                parts[i] = lead + STUB + trail; nst += 1
            out.append("".join(parts)); continue
        if _urls_ok(line) and P.covers(line):
            out.append(line); continue
        out.append(_MARKER.match(line).group(0) + STUB); nst += 1
    if stats is not None:
        stats["freeze_stubbed"] = stats.get("freeze_stubbed", 0) + nst
    return "\n".join(out)


# ---------------------------------------------------------------- refresh and check (command line)
def check_rel(rel, root=REPO):
    """rel when it is a public data path to refresh: a relative path under research/ or sectors/ ending .json or .md, with no
    "..", not absolute, not under private/, and (symbolic links followed) inside root. Else ValueError: refresh writes the
    file, so a private licensed file or a file outside the repository must never be named."""
    if not isinstance(rel, str) or not rel or "\x00" in rel: raise ValueError(f"freeze: not a public data path: {rel!r}")
    norm = rel.replace("\\", "/")
    parts = norm.split("/")
    if os.path.isabs(rel) or norm.startswith("/") or re.match(r"^[A-Za-z]:", norm): raise ValueError(f"freeze: absolute path refused: {rel!r}")
    if ".." in parts or "." in parts or "" in parts: raise ValueError(f"freeze: path with '..' or empty parts refused: {rel!r}")
    if parts[0] == "private": raise ValueError(f"freeze: private path refused: {rel!r}")
    if parts[0] not in FROZEN_DIRS or not norm.endswith(FROZEN_EXT):
        raise ValueError(f"freeze: not a frozen data path (research/ or sectors/, .json or .md): {rel!r}")
    top = os.path.realpath(root)
    if not os.path.realpath(os.path.join(root, rel)).startswith(top + os.sep):
        raise ValueError(f"freeze: path leaves the repository: {rel!r}")
    return norm


def refresh(rel, root=REPO, write=True, stats=None):
    """Rewrite the public file rel as the public copy of its private twin (JSON; with no twin, of the file itself), or
    freeze it in place (md). Returns the new text. rel must pass check_rel (ValueError)."""
    rel = check_rel(rel, root)
    L = _lic()
    p = os.path.join(root, rel)
    tw = os.path.join(root, "private", rel)
    st = stats if stats is not None else {}
    if rel.endswith(".json"):
        if os.path.exists(tw):
            full = json.load(open(tw, encoding="utf-8"))
            pub = L.public_copy(full, stats=st, path=p)
        else:
            # no twin: the tracked file is its own full copy (the scrub, then the freeze, as the public-files test reads it)
            pub = L.public_copy(json.load(open(p, encoding="utf-8")), stats=st, path=p)
        old = open(p, encoding="utf-8").read() if os.path.exists(p) else ""
        text = json.dumps(pub, **_json_style(old))
    else:
        old = open(p, encoding="utf-8").read()
        text = freeze_text(old, rel, st)
    if write and text != old: L.write_text(p, text, freeze=False)
    return text


def _json_style(text):
    """The json.dumps options a tracked file was written with (indent 1 or compact; ASCII or not)."""
    kw = dict(indent=1, ensure_ascii=False)
    if text and not text.startswith("{\n") and not text.startswith("[\n"): kw = dict(separators=(",", ":"), ensure_ascii=False)
    if text and re.search(r"\\u[0-9a-f]{4}", text) and not re.search(r"[^\x00-\x7f]", text): kw["ensure_ascii"] = True
    return kw


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(description="Freeze public data files to the baseline text (see the module docstring).")
    ap.add_argument("cmd", choices=("refresh", "report"))
    ap.add_argument("paths", nargs="*", help="repo-relative files (default: every public data file)")
    a = ap.parse_args(argv)
    files = a.paths or data_files()
    for rel in files: check_rel(rel)          # a path that is no public data file is refused (ValueError) before any is written
    for rel in files:
        st = {}
        try: refresh(rel, write=a.cmd == "refresh", stats=st)
        except (ValueError, OSError) as e:
            print(f"{rel}: {e}", file=sys.stderr); continue
        print(f"{rel}\tstubbed={st.get('freeze_stubbed', 0)}\tnulled={st.get('freeze_nulled', 0)}\trestored={st.get('freeze_restored', 0)}")


if __name__ == "__main__":
    main()
