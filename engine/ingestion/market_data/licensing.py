"""What a public file may contain.

The repo is public and a price provider's individual plan does not allow redistribution, so every value
computed from a licensed provider's price or field (price, volume, market cap, enterprise value, a multiple
or its percentile, a provider market cap used as a cross-check) is tagged licensed:

    record["licensed"] = ["price", "market_cap", ...]     names of the keys of that record that are licensed
    record["market_cap_public"] = "..."                    optional: what a public file shows for that key

public_view(obj) is the one function that decides what a tracked file may hold: it drops every licensed
key (or swaps in its "<key>_public" text), removes the tag, and leaves "withheld": "price data private".
Every writer of tracked files (research/**, sectors/*/site/*.json, sectors/*/data/**) writes
public_view(x); with --private the full x is also written under private/ (engine.config.PRIVATE_DIR, ignored
by git). Quote-site figures a person typed are kept in private/research/market_data/quotes.csv (the CSV provider reads
that file first and marks its rows licensed); a public research/market_data/quotes.csv, if one is ever added, is not licensed,
and only its rows marked typed (label "csv:research/market_data/quotes.csv (typed)") count as a public market-cap source.
A label that mentions user-supplied quotes or a quote website is never public. A price date (pxDate, price_date) stays in
a public copy only next to a market number that stays.
Missing values stay missing: nothing here replaces a dropped number with an estimate.
"""
import copy, json, os, shutil
from engine import config

NOTE = "price data private"
# keys of a valuation point that are computed from a licensed price (or from a provider split factor)
PRICE_DERIVED = ("price", "market_cap", "fd_market_cap", "fd_shares", "ev", "ev_revenue", "ev_ebitda", "fcf_yield", "adv_usd_30d",
                 "conversion_shares", "converted_debt", "ev_revenue_pct", "ev_ebitda_pct", "fcf_yield_pct", "market_cap_pct",
                 "ev_revenue_pct_full", "ev_ebitda_pct_full", "fcf_yield_pct_full", "market_cap_pct_full", "crosscheck", "series",
                 "pe_5y_total", "p_fcf_5y_total", "fcf_yield_ttm", "ev_fcf", "margin_of_safety", "expected_return",
                 "float_usd_at_price", "backlog_to_consensus", "p_beat_vs_consensus")
# a key that starts with one of these is price-derived too: implied_* (implied growth, implied margin, ...), intrinsic_value_*
PRICE_DERIVED_PREFIXES = ("implied_", "intrinsic_value_")
SPLIT_DERIVED = ("shares", "diluted_shares")   # put on one share basis with the provider's split factors

def is_price_derived(key):
    return isinstance(key, str) and (key in PRICE_DERIVED or key.startswith(PRICE_DERIVED_PREFIXES))

def price_keys(rec):
    """The keys of rec that are computed from a price (PRICE_DERIVED names and the two prefixes), for tag(rec, price_keys(rec))."""
    return [k for k in rec if is_price_derived(k)]

def tag(rec, keys):
    """Mark the keys of rec that exist as licensed; returns rec."""
    have = [k for k in keys if k in rec]
    if have: rec["licensed"] = sorted(set(rec.get("licensed") or []) | set(have))
    return rec

def public_view(obj):
    """A copy of obj with every licensed value dropped (see the module docstring). A record whose market label names
    quote rows a person typed or a quote website (any csv label but the public typed one, or any label QUOTE_SRC
    matches: user-supplied, a quote-site URL or name such as stockanalysis.com, Yahoo Finance, LSEG) loses its market
    numbers, their date and the label even when no writer tagged them licensed, so a writer that uses public_view
    without scrub (score.write, contracts.write_md) never prints them."""
    if isinstance(obj, list): return [public_view(x) for x in obj]
    if not isinstance(obj, dict): return copy.deepcopy(obj)
    lic = obj.get("licensed")
    if not isinstance(lic, list): return _drop_quote(obj, {k: public_view(v) for k, v in obj.items()})
    out = {}
    for k, v in obj.items():
        if k == "licensed" or k.endswith("_public") and k[:-7] in lic: continue
        if k in lic:
            if k + "_public" in obj: out[k] = public_view(obj[k + "_public"])
            continue
        out[k] = public_view(v)
    out["withheld"] = NOTE
    return _drop_quote(obj, out)

# the market numbers of a record and their dates, nulled (keys kept) when its label names typed quote rows or a quote site
_QUOTE_NUMS = ("market_cap", "market_cap_usd", "market_cap_local", "fd_market_cap", "mcap", "enterprise_value", "enterprise_value_usd", "ev",
               "ev_usd", "price", "close", "adv", "adv_usd_30d")
_QUOTE_DATES = ("pxDate", "price_date", "market_cap_date", "mcap_date", "ev_date", "enterprise_value_date", "fd_market_cap_date")

def _quote_label(src):
    """A market label naming quote rows a person typed or a quote website: a csv label other than the public typed one
    (the private quotes.csv, the old public path with a user-supplied note, ...) or any label QUOTE_SRC matches (the same
    test _public_source applies: user-supplied, 'quote site', a quote-site URL or name such as stockanalysis.com,
    Yahoo Finance, LSEG). A dict label is read by its url."""
    if isinstance(src, dict): src = src.get("url")
    return isinstance(src, str) and not _public_source(src) and (src.startswith("csv:") or bool(QUOTE_SRC.search(src)))

def _quote_labels(obj):
    """The market labels of a record: its label keys, the source of a cap held as a dict, and its plain source when it
    holds a market number."""
    out = [obj.get(k) for k in _CAP_SRC]
    for k in ("market_cap", "market_cap_usd", "enterprise_value_usd"):
        if isinstance(obj.get(k), dict): out.append(obj[k].get("source"))
    if any(k in obj for k in _QUOTE_NUMS): out.append(obj.get("source"))
    return out

def _drop_quote(obj, out):
    if not any(_quote_label(s) for s in _quote_labels(obj)): return out
    for k in _QUOTE_NUMS + _QUOTE_DATES + _CAP_SRC:
        if k not in out: continue
        v = out[k]
        if k == "market_cap_source": out[k] = CAP_WITHHELD                     # as scrub labels a withheld market_cap_usd
        elif k in _CAP_SRC: out[k] = None                                      # a label, a url dict included
        elif isinstance(v, dict): out[k] = dict(v, **{x: None for x in ("value", "value_usd", "value_local") if x in v})
        elif not isinstance(v, list): out[k] = None
    return out

def has_licensed(obj):
    if isinstance(obj, list): return any(has_licensed(x) for x in obj)
    if isinstance(obj, dict): return bool(obj.get("licensed")) or any(has_licensed(v) for v in obj.values())
    return False

def private_twin(path, create=True):
    """The path under private/ that mirrors a path in the repo (its folder is created unless create=False)."""
    rel = os.path.relpath(path, config.ROOT)
    p = config.private_dir(os.path.dirname(rel), create=create)
    return os.path.join(p, os.path.basename(rel))

def read_full(path, date_of=lambda v: ((v or {}).get("now") or {}).get("date") or ""):
    """{key: record} from a tracked file and its twin under private/: per key the private (full) record unless the tracked one
    is dated later (a later run without --private updated only the tracked file), so a stale private copy is never used."""
    def rd(p):
        if not os.path.exists(p): return {}
        with open(p) as fh: return json.load(fh)
    pub, priv = rd(path), rd(private_twin(path, create=False))
    out = dict(pub)
    for k, v in priv.items():
        if k not in pub or date_of(v) >= date_of(pub[k]): out[k] = v
    return out

def write_text(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = f"{path}.{os.getpid()}.tmp"
    with open(tmp, "w") as fh: fh.write(text)
    os.replace(tmp, path)

def public_copy(obj):
    """What a tracked file holds for obj: scrub(public_view(obj)), with the caps the full obj withholds (licensed ones
    public_view drops before scrub sees them) and the licensed quotes.csv caps cut from text that names their company."""
    return scrub(public_view(obj), caps=withheld_caps(obj) + quote_caps())

def write_json(path, obj, private=False, **kw):
    """Write public_copy(obj) to path (a tracked file), and the full obj to its twin under private/ when
    private is true. Returns the private path or None."""
    kw = kw or dict(indent=1)
    write_text(path, json.dumps(public_copy(obj), **kw))
    if not private and not os.path.exists(private_twin(path, create=False)): return None     # an existing twin is kept in step
    tw = private_twin(path)
    write_text(tw, json.dumps(obj, **kw))
    return tw

def copy_site(sector, replace=None):
    """private/sectors/<sector>/site/: copies of the page files, with the full version of the data files
    named in replace ({file name: object}), for a private dashboard."""
    src = os.path.join(config.sector_dir(sector), "site")
    dst = config.private_dir("sectors", sector, "site")
    for root, dirs, files in os.walk(src):
        dirs[:] = [d for d in dirs if d not in ("node_modules", "__pycache__")]
        for fn in files:
            rel = os.path.relpath(os.path.join(root, fn), src)
            os.makedirs(os.path.dirname(os.path.join(dst, rel)), exist_ok=True)
            shutil.copy2(os.path.join(root, fn), os.path.join(dst, rel))
    for fn, obj in (replace or {}).items():
        write_text(os.path.join(dst, fn), json.dumps(obj, separators=(",", ":")))
    return dst

# ---------------------------------------------------------------- market figures from sources that are not filings
# Research agents read prices and market caps off quote sites and search snippets. Those sites do not allow
# redistribution, so a tracked file keeps a market cap only when its source is an SEC filing, and free text loses
# any money figure that sits next to a phrase about share price, market cap or valuation. The full copy stays in private/.
import bisect, re
WITHHELD = "[withheld]"
CAP_WITHHELD = "withheld: not from a filing (full value in private/)"
SEC_URL = re.compile(r"^\s*https?://(?:www\.|efts\.|data\.)?sec\.gov/\S*\s*$", re.I)
_CUR = (r"(?:US\$|A\$|C\$|HK\$|NT\$|S\$|R\$|\$|€|£|¥|₩|"
        r"\b(?:USD|EUR|GBP|JPY|CNY|RMB|KRW|AUD|CAD|CHF|SEK|NOK|DKK|PLN|INR|TWD|HKD|SGD|ZAR|BRL)\s?)")
FIG = re.compile(_CUR + r"\s?~?\d(?:[\d,]*\d)?(?:\.\d+)?(?:\s?[-–]\s?\d(?:[\d,]*\d)?(?:\.\d+)?)?(?:\s?(?:bn|b|billion|m|mn|mm|million|k|tn|trillion)\b)?", re.I)
_C = r"(?=" + _CUR + r"\s?~?\d)"
# phrases that make a money figure within 90 characters a market value
MKT = re.compile(
    r"market\s*cap(?:itali[sz]ation)?s?\b|market\s+value\s+of\s+(?:the\s+|its\s+)?(?:common\s+)?(?:stock|shares|equity)|enterprise\s+value|"
    r"\bEV\s*(?:of|at|about|around|roughly|is|was|~|=|:)?\s*" + _C + r"|\bEV\s*/|\bP\s*/\s*E\b|"
    r"\d(?:\.\d+)?\s*x\s+(?:P/E|EV\b|sales|revenue|earnings)|"
    r"(?:share|stock|closing|last|quoted|current|trading)\s+price|price\s+target|target\s+price|"
    r"\bclos(?:e|ed)\s+(?:at|of)\s+(?:about\s+|around\s+|roughly\s+|~)?" + _C + r"|last\s+traded|pre-?market|after-hours|intraday|trad(?:es|ed|ing)\s+(?:at|near|around)\b|52-week|"
    r"quote\s+(?:page|site)|stock\s+quote|aggregator|\bvaluation\b(?!\s+allowance)|"
    r"\bshares?\b[^.;]{0,40}?\s[x×]\s*" + _C + r"|undervalued|overvalued|"
    r"(?<!of )(?<!in )\b(?:stock|shares)\b(?=[^.;]{0,30}\b(?:fell|rose|dropped|climbed|jumped|surged|slid|sank|gained|lost|doubled|halved|"
    r"rallied|declined|tumbled|soared|trades|traded|closed|ended)\b)|"
    r"(?<=\d)\s*[x×]\s*~?\d[\d,.]*\s*(?:m|mn|million|bn|billion|k)?\s+(?:shares|sh)\b", re.I)
# a record (a correction, a history entry) whose field names a market value: every money figure in its text is one
MKT_FIELD = re.compile(r"market_cap|enterprise_value|share_price|stock_price|price_target|valuation|exit_pe|market\s+multiple|(?:^|[._])ev(?:[._]|$)", re.I)
FIELD_KEYS = ("field", "path", "key")
# such a record loses its numbers too ({"field": "market.market_cap_usd.value", "old": 4100000000}); a target multiple
# (exit_pe) is a hypothesis, not a market value, so its numbers stay
MKT_FIELD_NUM = re.compile(r"market_cap|enterprise_value|share_price|stock_price|price_target|valuation|market\s+multiple|(?:^|[._])ev(?:[._]|$)", re.I)
# a check or claim whose item names a market value ("Market cap: ... as of 2026-11-11, source ...")
_CAP_ITEM = re.compile(r"\W*(?:market[\s_-]*cap|mkt\.?\s*cap|enterprise\s+value|share\s+price|stock\s+price|price\s+target)", re.I)
# in such a record, any amount: a money figure, a number with a scale word, a long or decimal number, or a number after
# a price word; years, dates and small counts stay
_AMOUNT = re.compile(r"(?<![A-Za-z0-9_./:-])~?\d(?:[\d,]*\d)?(?:\.\d+)?(?:\s?[-–]\s?\d(?:[\d,]*\d)?(?:\.\d+)?)?(?:\s?(?:bn|b|billion|m|mn|million|k|tn|trillion|cr|crore)\b)?(?![\d,]*\.[A-Za-z])(?![A-Za-z])", re.I)
_EXCH = re.compile(r"\b(?:TSE|TYO|SZSE|SSE|SHA|SHE|SZ|SH|HKEX|HK|TWSE|TPEx|TWO|KRX|KOSDAQ|KOSPI|NSE|BSE|ASX|SGX|WSE|SIX|KLSE)\s?:?\s?$")
_PRICE_WORD = re.compile(r"(?:peak|high|low|close|closing|price|at)\s+(?:of\s+)?(?:about\s+|~)?$", re.I)

def _redact_amounts(v):
    v = FIG.sub(WITHHELD, v)
    def keep(m):
        t = m.group(0); a = m.start(); u = t.lstrip("~")     # "~2026-11-07": an approximate date is still a date
        if re.fullmatch(r"(?:19|20)\d\d(?:\s?[-–/]\s?(?:\d{1,2}|(?:19|20)\d\d))?", u) or (re.fullmatch(r"\d{1,4}", u) and re.match(r"[-/]\d", v[m.end():m.end() + 2])):
            return t    # a year, a year range or a date
        if re.fullmatch(r"\d{1,2}", t) and not _PRICE_WORD.search(v[max(0, a - 25):a]): return t      # a small count or a day
        if re.fullmatch(r"\d{4,6}", t) and _EXCH.search(v[max(0, a - 12):a]): return t                  # a stock code
        return WITHHELD
    return _AMOUNT.sub(keep, v)
# a bare "price" counts (within 40 characters) only when a listed security is named within 120 characters of it,
# and never for a figure quoted per unit of a material (a commodity price, not a share price)
PRICE = re.compile(r"\bpriced?\b|\bprices\b", re.I)
SECURITY = re.compile(r"(?<!of )(?<!in )\bstock\b(?!\s*(?:levels?|piles?|outs?|keeping))|\bshares?\b|\blisted\b|\blisting\b|xetra|nasdaq|nyse|"
                      r"\btse\b|\bticker\b|market\s*cap", re.I)
PER_UNIT = re.compile(r"\s*(?:/|per\s+)(?:kg|t|tonne|ton|mt|lb|pound|oz|ounce|unit|wafer|g|gram|kw|kwh|mw|mwh|w)\b", re.I)
DERIVED = ("pe_needed_3x", "revenue_needed_3x_usd", "rev3_basis", "reverse", "market_cap_pct", "ev_revenue", "ev_ebitda",
           "ev_usd", "backlog_to_market_cap")
FILING_TEXT = ("says", "quote", "text", "excerpt", "snippet", "passage", "phrase", "t")
SENTENCE = re.compile(r"(?<=[.;!?])\s+(?=[A-Z(\['\"])|\n+")

def _near(spans, a, b, w, cut=None):
    """Whether one of spans (sorted by start, each under 200 characters) lies within w characters of [a, b), and inside
    the same sentence as a when cut (the sorted sentence starts) is given."""
    lo, hi = a - w, b + w
    slo, shi = -1, float("inf")
    if cut:
        k = bisect.bisect_right(cut, a)
        slo = cut[k - 1] if k else 0; shi = cut[k] if k < len(cut) else shi
    for s, e in spans[bisect.bisect_left(spans, (max(lo, slo) - 200,)):]:
        if s > hi or s >= shi: break
        if e >= lo and s >= slo and e <= shi: return True
    return False

# a markdown table column whose header names a market value: every amount in its cells is one (the header sits lines away)
# a table column of market values; "Revenue for 3x" is what a multiple of today's cap would need, and a header that
# already lost a figure to [withheld] was about one
MKT_COL = re.compile(r"market\s*cap|mkt\.?\s*cap|enterprise\s+value|^\s*EV\b|\bEV\s*/|(?:share|stock)\s+price|price\s+target|\bP\s*/\s*E\b|"
                     r"\bfor\s+~?\d+(?:\.\d+)?\s*[x×](?![\w])|\[withheld\]", re.I)
_RULE = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(?:\|\s*:?-{2,}:?\s*)*\|?\s*$")

def _cells(line):
    t = line.strip()
    if t.startswith("|"): t = t[1:]
    if t.endswith("|"): t = t[:-1]
    return t.split("|")

# a reverse-valuation table: rows "2x", "3x" ... of today's market cap under an "Outcome" or "Target" column
_REV_HEAD = re.compile(r"^\s*(?:outcome|target|multiple\s+of\s+today)\b", re.I)
_REV_ROW = re.compile(r"^\s*\d+(?:\.\d+)?\s*[x×]\s*$")

# a table cell "$1.03B (0.3x)": a value with its multiple of today's market cap in brackets
_CELL_MULT = re.compile(r"((?:US\$|\$|€|£|¥)\s?\d[\d,.]*\s?(?:[KMB]|bn|mn)?\s*)\(\s*~?\d+(?:\.\d+)?\s*[x×]\s*\)")

def _market_cell(c):
    """A cell of a market-value column without its figures, and without the day it dates a withheld one (cut_dates)."""
    c = _redact_all(c)
    return cut_dates(c) if WITHHELD in c else c

def _redact_tables(s):
    if "|" in s and _CELL_MULT.search(s):
        s = "\n".join(_CELL_MULT.sub(lambda m: m.group(1) + "(" + WITHHELD + ")", l) if l.lstrip().startswith("|") else l for l in s.split("\n"))
    if "|" not in s or not (MKT_COL.search(s) or re.search(r"\|\s*(?:outcome|target)\s*\|", s, re.I)): return s
    lines = s.split("\n")
    i, changed = 0, False
    while i < len(lines) - 1:
        if "|" in lines[i] and _RULE.match(lines[i + 1]):
            head = _cells(lines[i])
            cols = [k for k, c in enumerate(head) if MKT_COL.search(c)]
            if head and _REV_HEAD.match(head[0]):
                rows = []
                for l in lines[i + 2:i + 5]:
                    if not l.lstrip().startswith("|"): break
                    rows.append(_cells(l))
                if rows and all(_REV_ROW.match(r[0]) for r in rows): cols = list(range(1, len(head)))
            j = i + 2
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                if cols:
                    cells = _cells(lines[j])
                    new = [_market_cell(c) if k in cols else c for k, c in enumerate(cells)]
                    if new != cells:
                        lead = lines[j][:len(lines[j]) - len(lines[j].lstrip())]
                        lines[j] = lead + "|" + "|".join(new) + ("|" if lines[j].rstrip().endswith("|") else ""); changed = True
                j += 1
            i = j
        else:
            i += 1
    return "\n".join(lines) if changed else s

# A sentence that talks about the market value of a listed company (its market cap, EV, share price, a close, a price
# target, a P/E or another multiple of its price, a move in the stock, or a quote site) loses every figure it holds:
# money, plain amounts, percentages and multiples (years, dates and small counts stay). The sentence after one that
# names a market cap also loses its money figures ("Market cap not verified. The $3.3B figure ...").
_EVF = r"(?-i:\bEV\b)(?=\s*(?:of|at|about|around|roughly|is|was|~|=|:)?\s*~?(?:US\$|A\$|\$|€|£|¥|[A-Z]{3}\s?~?\d|\d[\d.,]*\s*(?:bn|b|m|mn|billion|million)\b))"
CAPWORDS = re.compile(r"market[\s_-]*cap(?:itali[sz]ation)?s?\b|\bmarket_cap_(?:usd|local)\s+(?:of|was|is|=|:)\s+~?(?:US\$|\$|[A-Z]{3}\s?)?\d|mkt\.?\s*caps?\b|(?:\b|_)m-?caps?\b|\bfloat\s+cap\b|\bput\s+(?:the|its)\s+cap\b|"
                      r"\d(?:[\d,]*\d)?(?:\.\d+)?\s?(?:[MBK]|bn|mn|m|million|billion)\+?\s+(?:market\s+)?cap\b|"
                      r"\d(?:[\d,]*\d)?(?:\.\d+)?\s?(?:[MBK]|bn|mn|m|million|billion)\s+(?-i:EV)\b|(?-i:\bEV\s*=)|\b(?:small|mid|large|micro|mega|nano|unknown)[- ]?caps?\b|\(cap\b|\bcap\s+(?:about|around|near|~)|\bcurrent\s+cap\b|"
                      r"\b(?:on|at)\s+an?\s+\S+\s+cap\b|market\s+value\s+of\s+(?:the\s+|its\s+)?(?:common\s+)?(?:stock|shares|equity|the\s+company)|"
                      r"(?:its|company's|equity|implied|put)\s+market\s+value|enterprise\s+values?|" + _EVF + r"|market\s+capitali[sz]ation|市值|"
                      r"\b(?:sourced|unsourced|stated|quoted|reported|aggregator|implied)\s+caps?\b", re.I)
# "no market cap found", "not a market cap": a sentence that only says a cap is missing keeps its figures
NOCAP = re.compile(r"\b(?:no|without)\s+(?:an?\s+|the\s+)?(?:total\s+)?market\s+caps?\b|market\s+caps?\s+(?:was\s+|were\s+|is\s+)?(?:not\s+(?:found|stated|read|available|given|computed)|unknown|n/a)\b", re.I)
NONAFF = re.compile(r"non-?affiliate|public\s+float|10-K\s+cover", re.I)
URL = re.compile(r"https?://\S+|\b[\w.-]+\.(?:com|net|org|co\.jp|co\.uk|in|cn|tw|jp|de|pl|fr)/\S*", re.I)
_MULT_OF = (r"(?:(?:trailing|forward|future|current|run-?rate|annuali[sz]ed|annual|quarterly|guided|adjusted|blended|normali[sz]ed|"
            r"FY\s?\d+|20\d\d[a-z]?|[12]H\s?\d*|Q[1-4]\s?\d*|9M|TTM|LTM|NTM|its|the|of|on)\s+)*"
            r"(?:earnings|EPS|sales|revenues?|book(?!-to)|EBIT\b|operating\s+(?:income|profit)|net\s+(?:income|profit)|profits?|P/?E\b|FCF|free\s+cash\s+flow)")
_CUR3 = r"(?:USD|EUR|GBP|JPY|CNY|RMB|KRW|AUD|CAD|CHF|SEK|NOK|DKK|PLN|INR|TWD|HKD|SGD|ZAR|BRL)"
_BROKERS = (r"Jefferies|Citi(?:group)?|Morgan\s+Stanley|Goldman|JPMorgan|J\.P\.\s*Morgan|UBS|Barclays|BofA|Deutsche\s+Bank|HSBC|Nomura|Mizuho|"
            r"Bernstein|Needham|Cowen|Piper|Raymond\s+James|Stifel|Wells\s+Fargo|Evercore|KeyBanc|Truist|Oppenheimer|Baird|Macquarie|"
            r"Berenberg|Kepler|Exane|Jefferies|CLSA|Daiwa|SMBC|Guosen|Huaxin|Dongwu|CITIC|Haitong|ICICI|Kotak|Motilal|Choice")
MKT_SENT = re.compile(
    r"\bP\s*/\s*E\b|(?-i:\bPEs?\b)\s*(?:ratio|multiple|of\s+(?:about\s+)?\d|~?\d+(?:\.\d+)?(?:/\d+(?:\.\d+)?)*\s*[x×])|price[- ]to[- ](?:earnings|book|sales)|"
    r"(?-i:\bP/[BS]\b)|(?-i:\bEV\s*/\s*(?:EBITDA|EBIT|[Ss]ales|[Rr]evenue|FCF|OCF)\b)|"
    r"\d(?:\.\d+)?\s*[x×]\s*" + _MULT_OF + r"|\d(?:\.\d+)?\s+times\s+" + _MULT_OF + r"|"
    r"(?:trailing|forward|current|run-rate)\s+(?:P/?E\b|multiple|earnings\s+multiple)|(?:valuation|trading|earnings|sales|exit)\s+multiples?|multiple\s+(?:expansion|compression)|"
    r"(?:previous|prior|last|record|latest|dated|day's|daily|session|recent)\s+['\"]?close\b|\bclos(?:e|ed|ing)\s+(?:at|of)\s+(?:about\s+|~)?(?:[A-Z]{2,3}\s?|Rs\.?\s?|NT\$|US\$|\$|€|£|¥|₹)?\d|"
    r"\bclose\s+(?:on\s+)?(?:\d|[A-Z]{3}\s?\d|Rs|NT\$|\$|€|£|¥|₹)|\d['\"]?\s*(?:p|yen|元)?\s*['\"]?close['\"]?\b|\bcloses\b|"
    r"52-week|(?:stock|shares?|price)[^.;]{0,30}(?:all-time|record)\s+highs?|intraday|pre-?market|after-hours|last\s+traded|"
    r"trad(?:es|ed|ing)\s+(?:at|near|around)\s+(?:about\s+|~)?(?:[A-Z]{3}\s?|Rs\.?\s?|NT\$|US\$|\$|€|£|¥|₹)?\d|"
    r"price\s+targets?|target\s+price|(?:analyst|analysts'|consensus|broker|average|street|mean)\s+targets?|(?:" + _BROKERS + r")\s+(?:\w+\s+)?targets?\b|"
    r"\b(?:Buy|Sell|Hold|Reduce|Accumulate|Add|Neutral|Overweight|Underweight|Outperform|Underperform)\s+(?:rating\s+)?(?:at\s+)?(?:Rs|INR|US\$|\$|€|£|¥|₹|NT\$|HK\$)|"
    r"re-?rat(?:ed|ing)\b|priced\s+(?:in|for)\b|\bovervalued|\bundervalued|\bvaluation\b(?!\s+allowance)|"
    r"\bimpl(?:y|ies|ied|ying)\s+(?:an?\s+)?(?:\S+\s+){0,4}(?:valuation|market\s+cap|equity\s+value|total\s+value|total\b)|"
    r"(?<!of )(?<!in )\b(?:stock|share\s+price|shares(?!\s+(?:outstanding|count|issued|in\s+issue|vest))\s+(?:of\s+\w+\s+)?(?:have\s+)?)\b[^.;]{0,40}?\b(?:fell|fall|falls|rose|rise|rises|dropped|drop|climbed|jumped|surged|slid|sank|gained|lost|doubled|"
    r"tripled|halved|rallied|declined|tumbled|soared|plunged|spiked|traded|trades|closed|ended|is\s+(?:up|down)|was\s+(?:up|down)|down|up(?!\s+(?:to|from)\b))\b(?!\s+\d+(?:\.\d+)?%\s+(?:y/y|yoy|year))|"
    r"\bshares?(?!\s+(?:outstanding|count|issued))\s+(?:rose|jumped|fell|dropped|surged|soared|slid|gained|lost|doubled)\s+(?:about\s+|nearly\s+|more\s+than\s+)?\d+(?:\.\d+)?%\s+(?:on|after|since|in\s+(?:a|one|the)\s+(?:day|session|week|month|year))|"
    r"stock\s+quote|quote\s+(?:page|site)|price\s+history|"
    r"investing\.com|yahoo|stockanalysis|macrotrends|zacks|morningstar|tickeron|finviz|trefis|google\s+finance|marketscreener|simply\s*wall|"
    r"companiesmarketcap|macroaxis|tradingview|stocknear|screener(?:\.in)?\b|tickertape|tijori|goodinfo|kabutan|kabuyoho|traders\.co\.jp|"
    r"\bmonex\b|uanalyze|marketbeat|aj\s*bell|stockopedia|tipranks|public\.com|\bsyfe\b|strefa\s+inwestor|gurufocus|cmc\s+markets|247wallst|"
    r"rupeezy|icicidirect|\bLSEG\b|refinitiv|factset|capital\s*iq|motley\s*fool\s+(?:quote\s+)?page|fool\.com(?:\.au)?/quote|heygotrade|"
    r"收盘|股价|涨幅|跌幅|目标价|市盈率|"
    # "so $3.3B would mean about $22 a share": a price per share worked out from a market cap
    r"\b(?:would|which|that|this)\s+(?:mean|means|imply|implies)\b(?:[^.;]|\.(?=\d)){0,80}?\b(?:a|per)\s+share\b|"
    # a price in pence ("34.20p on 9 Nov"), a quoted price ("put the price at NT$1,240")
    r"(?<![A-Za-z0-9_.:/-])\d+\.\d+p\b|\bput\s+(?:the|its)\s+(?:share\s+)?price\s+at\b|"
    # a sentence that is only a dated amount: "PLN 180.55M as of ~2026-11-07 (converted)."
    r"^\W*~?(?:" + _CUR3 + r"|US\$|NT\$|HK\$|[$€£¥])?\s?~?\d[\d,.]*\s?(?:bn|mn|[kmb])?\s+as\s+of\s+~?(?:19|20)\d\d-\d\d(?:-\d\d)?\s*(?:\(converted\))?\W*$", re.I)
# a money figure, with the currency before or after it
_SUFFIX_CUR = re.compile(r"(?<![A-Za-z0-9_.:/-])~?\d(?:[\d,]*\d)?(?:\.\d+)?(?:\s?[-–]\s?\d(?:[\d,]*\d)?(?:\.\d+)?)?\s?(?:bn|b|billion|m|mn|mm|million|k|tn|trillion|cr|crore|lakh)?\s?"
                         r"(?:USD|EUR|GBP|JPY|CNY|RMB|KRW|AUD|CAD|CHF|SEK|NOK|DKK|PLN|INR|TWD|HKD|SGD|ZAR|BRL|yen|yuan|won|pence|元|亿元|亿|万元|万)(?![A-Za-z])", re.I)
_PENCE = re.compile(r"(?<![A-Za-z0-9_.:/-])~?\d+(?:\.\d+)?(?:\s?[-–]\s?\d+(?:\.\d+)?)?p\b")
_LOCAL_CUR = re.compile(r"(?<![A-Za-z])(?:Rs\.?|₹|NT\$|RM|S/|zł|kr)\s?~?\d[\d,]*(?:\.\d+)?(?:\s?[-–]\s?\d[\d,]*(?:\.\d+)?)?(?:\s?(?:bn|b|billion|m|mn|million|k|cr|crore|lakh)\b)?", re.I)
_PCT = re.compile(r"[+-]?~?\d+(?:\.\d+)?(?:\s?[-–]\s?\d+(?:\.\d+)?)?\s?%")
_MULT = re.compile(r"~?\d+(?:\.\d+)?(?:\s?[-–/]\s?\d+(?:\.\d+)?)*\s?[x×](?![A-Za-z0-9])")

# a whole-number multiple of earnings: "current P/E about 11", "a P/E ratio of 22", "18 times earnings" (an exit P/E,
# a hypothesis, stays)
_PE_NUM = re.compile(r"(?<!exit )(?<!exit-)(?<!exit_)((?:\bP\s*/\s*E\b|(?-i:\bPEs?\b)|price[- /]to[- ]earnings|earnings\s+multiple)"
                     r"(?:\s+(?:ratio|multiple))?(?:\s+(?:of|is|was|at|about|around|near|roughly|nearly|only|just|on|now|still))*\s*[:=~]?\s*~?)"
                     r"(?!(?:19|20)\d\d\b)\d+(?:\.\d+)?(?:\s?[-–]\s?(?:\d+(?:\.\d+)?|\[withheld\]))?(?:\s?[x×](?![A-Za-z]))?"
                     r"(?![\d/%.]\d|\d|\s*(?:th|st|nd|rd)\b|\s?(?:[MBKmbk]|bn|mn|million|billion)\b)", re.I)
_TIMES_EARN = re.compile(r"(?<![\d.])\d+(?:\.\d+)?(?=\s*times\s+(?:(?:trailing|forward|current|TTM|LTM|its|FY\s?\d+|20\d\d)\s+)*"
                         r"(?:earnings|EBITDA|EBIT|net\s+income|profits?|EPS)\b)", re.I)
def _redact_all(v):
    """v with every figure cut: money, amounts with or without a currency, percentages and multiples; years, dates,
    small counts and stock codes stay."""
    if not re.search(r"\d", v): return v
    for rx in (FIG, _LOCAL_CUR, _SUFFIX_CUR, _PENCE, _PCT, _MULT): v = rx.sub(WITHHELD, v)
    v = _TIMES_EARN.sub(WITHHELD, _PE_NUM.sub(lambda m: m.group(1) + WITHHELD, v))
    return _redact_amounts(v)

# "backlog is 2.95x annual revenue" is a coverage ratio, not a multiple of the share price
# "backlog is 1.1x trailing nine-month sales", "funded backlog $84M, 2.4x annual revenue", "capacity 2x FY2024 level": a
# multiple of sales right after backlog, orders or capacity is a coverage ratio, not a valuation, unless a market word
# (stock, shares, valued, trades, cheap ...) sits between them or in the rest of its clause ("backlog grew, and at 2x
# sales the stock looks cheap")
BACKLOG_CTX = re.compile(r"backlog|order\s*book|orders|\bRPO\b|bookings|remaining\s+performance|book-to-bill|capacity", re.I)
SALES_MULT = re.compile(r"\d(?:\.\d+)?\s*(?:[x×]|times)\s*(?:(?:trailing|current|run-?rate|annuali[sz]ed|annual|FY\s?\d+|20\d\d|TTM|LTM|its|the|of|"
                        r"Q[1-4](?:\s?\d+)?|[12]H(?:\s?\d+)?|H[12]|9M|nine-month|twelve-month|quarterly|half-year|first-half|second-half)\s+)*"
                        r"(?:sales|revenues?|levels?|output)\b", re.I)
_COV_NOT = re.compile(r"\b(?:stocks?|shares?|market|valu\w*|trad\w*|pric\w*|cheap\w*|expensive|compan\w*|firm|sits?|EV|multiples?|"
                      r"investors?|analysts?|re-?rat\w*|P/S)\b", re.I)
_CLAUSE = re.compile(r"[^,;.)\n]{0,40}")
# and never in a sentence that talks about the market at all ("Analysts note orders, at 1.4x sales")
_COV_NEVER = re.compile(r"\b(?:stocks?|shares?|market|valu\w*|trad(?:es|ed|ing)|cheap\w*|expensive|multiples?|investors?|analysts?|re-?rat\w*|P/S|EV)\b", re.I)

def _coverage_free(seg, pre=""):
    """seg with its backlog-coverage multiples blanked out (see BACKLOG_CTX); pre is the text just before seg."""
    if _COV_NEVER.search(seg): return seg
    text, n = pre + seg, len(pre)
    def blank(m):
        a, b = m.start(), m.end()
        if a < n: return m.group(0)
        ctx = list(BACKLOG_CTX.finditer(text, max(0, a - 160), a))
        if not ctx or _COV_NOT.search(text, ctx[-1].end(), a) or _COV_NOT.search(_CLAUSE.match(text, b).group(0)): return m.group(0)
        return " " * (b - a)
    return SALES_MULT.sub(blank, text)[n:]

# "share price", "closing price": a market sentence only when it also holds a price-like figure (a contract that converts
# "at 90% of the closing price" keeps its terms)
PRICE_SENT = re.compile(r"(?:share|stock|closing|last|quoted|current|trading)\s+price\b|price\s+(?:per\s+share|of\s+the\s+(?:stock|shares))", re.I)
_HASFIG = re.compile(FIG.pattern + r"|" + _LOCAL_CUR.pattern + r"|\d[\d,]*\.\d+(?!\s?%)|\d{1,3}(?:,\d{3})+(?!\s?%)|\d+(?:\.\d+)?p\b", re.I)

def _market_sentence(seg, pre=""):
    seg = _coverage_free(URL.sub(" ", seg), URL.sub(" ", pre))
    if MKT_SENT.search(seg): return True
    if PRICE_SENT.search(seg) and _HASFIG.search(seg): return True
    return bool(CAPWORDS.search(NOCAP.sub(" ", seg))) and not NONAFF.search(seg)

# "(WSE:SWG; PLN180.55M ~2026-11-07)", "(603308; ~RMB21.4bn 2026-09-09)": a ticker followed by a market cap
_MONEY0 = r"~?(?:US\$|NT\$|HK\$|A\$|C\$|\$|€|£|¥|₹|(?:USD|EUR|GBP|JPY|CNY|RMB|INR|PLN)\s?)"
MKT_SENT = re.compile(MKT_SENT.pattern + "|" + "|".join([
    # moves in a stock's price, as nouns or verbs
    r"(?:price|share[- ]price|stock)\s+(?:drops?|declines?|falls?|rises?|jumps?|gains?|moves?|moved|slides?|rall(?:y|ies)|path|run|decline)\b",
    r"(?:one|single|first)[- ]day\s+(?:price\s+)?(?:drop|decline|fall|rise|jump|gain|move|pop|plunge|surge|loss)",
    r"\d+(?:\.\d+)?\s?%\s+drawdown|drawdown\s+(?:of\s+)?(?:about\s+|~)?\d+(?:\.\d+)?\s?%",
    r"[+\-−]?\d+(?:\.\d+)?\s?%\s+YTD|\bYTD\s+[+\-−]?\d", r"\bde-?rat(?:ed|ing)\b", r"\bbreakout\b",
    r"\d+(?:\.\d+)?\s?%\s+(?:one-day\s+)?(?:drop|fall|decline|jump|rise|gain|slide|plunge|surge|move)\s+on\s+(?:(?:19|20)\d\d-|\d{1,2}\s|(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\b)",
    r"(?<!of )(?<!in )\b(?:the\s+)?stock\s+(?:has\s+|had\s+|is\s+|was\s+)?(?:fallen|risen|moved|ran|run|slumped|rebounded|recovered|volatile|now\s+about)\b",
    r"\b(?:rose|fell|gained|dropped|climbed|jumped|lost|slid|surged|soared|rallied)\s+(?:about\s+|nearly\s+|roughly\s+|~)?\d+(?:\.\d+)?\s?%\s+(?:from|between|since)\s+"
    r"(?:early\s+|mid-?\s*|late\s+)?(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)",
    r"\bstock\s+[+\-−]\d", r"^\W*the\s+(?:share\s+)?price\s+(?:rose|fell|dropped|jumped|climbed|gained|moved|ran|was|is|has)\b",
    # analysts, brokers and their targets
    r"\bconsensus\s+(?:buy|hold|sell|rating|target)|\b(?:buy|hold|sell)\s+consensus\b", r"\b\d+(?:[-–]\d+)?\s+analysts?\b",
    r"\b(?:brokers?|analysts?)\b[^.;]{0,30}\btargets?\b",
    r"\btargets?\s+(?:sit|range|ranged|around|of\s+" + "~?(?:US\\$|\\$|€|£|¥|[A-Z]{3}\\s?)?\\d" + r"|~?(?:US\$|\$|€|£|¥|[A-Z]{3}\s?)\d)",
    _MONEY0 + r"\d[\d,.]*\s+(?:price\s+)?target\b|\d+(?:\.\d+)?p\s+(?:price\s+)?target\b",
    # a quoted price, a quote aggregator
    _MONEY0 + r"\d[\d,.]*\s+(?:share\s+)?price\b|\d+(?:\.\d+)?p\s+price\b", r"\baggregator",
    r"\balready\s+prices?\s+in\b", r"\bat\s+(?:today'?s|the\s+current|current)\s+(?:share\s+|stock\s+)?price\b", r"\bvalues?\s+the\s+(?:whole\s+)?company\b",
    r"\btoday'?s\s+" + _MONEY0 + r"\d", r"\bthe\s+current\s+" + _MONEY0 + r"\d[\d.,]*\s?(?:B|bn|billion|M|mn|million)\b",
    r"market\s+caps?\s+(?:is\s+|was\s+)?unknown\b[^.;]{0,40}?(?:above|below|under|over|about|around|near|~|\$)",
    r"(?:above|below|under|over)\s+(?:US\$|\$)\d[\d.]*\s?(?:B|bn|billion)\b[^.;]{0,40}\bscope\b",
    # multiples of earnings in other forms: "50x trailing", "72x FY2025", "55x multiple", "25x on $70M", "25x x 70M", "/ EPS"
    r"\d(?:\.\d+)?\s*[x×]\+?\s+(?:trailing|forward|TTM|LTM|NTM|guided|annuali[sz]ed)\b",
    r"\d(?:\.\d+)?\s*[x×]\s+(?:FY|CY)\s?'?\d{2,4}E?\b",
    r"\d(?:\.\d+)?\s*[x×]\+?\s+(?:(?:low|mid|high|target|exit|peer)\s+)?multiples?\b", r"\b(?:low|mid|high)\s+multiple\b",
    r"\d(?:\.\d+)?\s*[x×]\s+on\s+" + _MONEY0 + r"\d", r"\d(?:\.\d+)?\s*[x×]\s*[x×]\s*\$?\d",
    r"[/÷]\s*(?:FY\s?\d+\s+)?(?:EPS|PAT|net\s+income|earnings)\b",
]), re.I)

_TICK_CAP = re.compile(r"(\((?:[A-Z]{2,6}:\s?[A-Z0-9.]{1,10}|\d{4,6}(?:\.[A-Z]{2})?|[A-Z]{1,5}(?:\.[A-Z]{1,2})?)\s*;\s*)"
                       r"(~?(?:" + _CUR3 + r"|US\$|NT\$|HK\$|[$€£¥])\s?~?\d[\d,.]*\s?(?:bn|mn|[kKmMbB])?|~?\d[\d,.]*\s?(?:bn|mn|[kKmMbB])\b)"
                       r"(?=[^()]{0,30}\))")

# "{'field': 'enterprise_value_usd', 'was': '~$14.0B', ...}": a correction to a market-value field, printed in a report
_MKT_DICT = re.compile(r"\{'field':\s*'[^']*(?:market_cap|enterprise_value|share_price|stock_price|price_target|exit_pe|valuation|market\s+multiple)[^']*'.*?\}")

_PARA = re.compile(r"\n[ \t]*\n\s*$")
def redact_text(s):
    """s with the figures of every sentence about market values (or in a market-value table column) replaced by
    [withheld], and money figures next to a share price; s itself when nothing matches."""
    if not isinstance(s, str): return s
    s = _TICK_CAP.sub(lambda m: m.group(1) + WITHHELD, _redact_tables(s))
    if "{'field'" in s: s = _MKT_DICT.sub(lambda m: _redact_all(m.group(0)), s)
    if not re.search(r"\d", s): return s
    cuts = [0] + [m.end() for m in SENTENCE.finditer(s)] + [len(s)]
    out, carry, changed = [], False, False
    for a, b in zip(cuts, cuts[1:]):
        seg = s[a:b]
        if carry and _PARA.search(s[max(0, a - 20):a]): carry = False   # a new paragraph does not carry on a market sentence
        if _market_sentence(seg, s[max(0, a - 100):a]): new = _redact_all(seg); nxt = bool(CAPWORDS.search(NOCAP.sub(" ", URL.sub(" ", seg))))
        else:
            new = _weak_price(seg); nxt = False
            if carry: new = FIG.sub(WITHHELD, _SUFFIX_CUR.sub(WITHHELD, new))
        carry = nxt
        changed = changed or new != seg
        out.append(new)
    return cut_cap_dates("".join(out) if changed else s)

def _weak_price(seg):
    """Money figures within 40 characters of a bare "price" when a listed security is named nearby (not a price per
    unit of a material)."""
    if not FIG.search(seg) or not PRICE.search(seg): return seg
    sec = [m.span() for m in SECURITY.finditer(seg)]
    weak = [m.span() for m in PRICE.finditer(seg) if _near(sec, *m.span(), 120)]
    if not weak: return seg
    out, last = [], 0
    for m in FIG.finditer(seg):
        a, b = m.span()
        if _near(weak, a, b, 40) and not PER_UNIT.match(seg, b):
            out.append(seg[last:a]); out.append(WITHHELD); last = b
    return "".join(out) + seg[last:] if out else seg

# ---------------------------------------------------------------- the date of a withheld market value goes with it
# The day a quote was read, with the public share count, gives the market cap back from any price history. So a sentence
# that holds a withheld market value ([withheld] with market-cap words, a "(TICKER; [withheld] ...)" cap, or a dated amount
# alone) loses its day-precise dates as well, and so does a market-value table cell. A date tied to a filing (a 10-Q
# cover's share count, a 10-K's public float) stays, and so do months and years. A record whose market cap is withheld
# also loses the date its note gives the cap ("As of 2031-03-14.", "Cap as of ..."). The private copy keeps the full text.
_MON = (r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|"
        r"Nov(?:ember)?|Dec(?:ember)?)(?![A-Za-z])")
# 2031-03-14, ~2031-03-14, 14 Mar, 14-Mar-2031, 14 Mar 2031, Mar 14, Mar. 14, 2031 (the full stop after "14 Mar." ends a sentence)
DAY_DATE = re.compile(r"~?(?:(?<![\d-])(?:19|20)\d\d-[01]\d-[0-3]\d(?!\d)"
                      r"|(?<![\w.,])[0-3]?\d(?:st|nd|rd|th)?[ -]" + _MON + r"(?:\.?[ -](?:19|20)\d\d(?!\d))?"
                      r"|(?<!\w)" + _MON + r"\.? [0-3]?\d(?:st|nd|rd|th)?(?![\d,.]\d|\d)(?:,? (?:19|20)\d\d(?!\d))?)")
# a date tied to a filing: a filing form, its cover, a share count outstanding or a public float just before it (or just after)
FILING_REF = re.compile(r"\b(?:10-?K|10-?Q|20-?F|40-?F|6-?K|8-?K|S-1|F-1|424B\d?|DEF\s?14A)\b|\bcover(?:\s+page)?\b|\bfil(?:ing|ed)\b|"
                        r"\boutstanding\b|non-?affiliate|public\s+float|\bfloat\s+value\b|annual\s+report|prospectus|\bXBRL\b|"
                        r"\bcircular\b|\bRNS\b|\bIPO\b|(?:interim|half-year|quarterly)\s+report|\bSEC\b|\bEDGAR\b", re.I)
_SEC_LINK = re.compile(r"sec\.gov/\S+", re.I)
# the day a share count is given for ("[withheld] shares at 2031-03-14"): a filing's cover date, not a quote's; the day of an
# event ("acquired 2031-03-14 for an EV of [withheld]")
_SHARES_AT = re.compile(r"\bshares\s+(?:outstanding\s+)?(?:at|as\s+of|on)\s+~?$", re.I)
# the day of a balance-sheet figure ("net debt at 2031-03-14", "a 14 Mar net debt"): a period end, not a quote's day
_BALANCE_AT = re.compile(r"\b(?:net\s+debt|debt|net\s+cash|cash|leases|borrowings|balance\s+sheet)\s+(?:at|as\s+of|on)\s+~?$", re.I)
_BALANCE_AFTER = re.compile(r"\s+(?:net\s+debt|debt|net\s+cash|cash|leases|borrowings|balance\s+sheet)\b", re.I)
_EVENT_AT = re.compile(r"\b(?:acquired|bought|sold|signed|announced|completed|formed|founded|merged|awarded|granted|launched|"
                       r"commissioned)\s+(?:on\s+)?~?$", re.I)
# market-value words in a sentence whose figures are already withheld: CAPWORDS, a field name ("market_cap_usd"), "(cap",
# a leading "Cap", "EV ~[withheld]", "sourced caps", "enterprise value", "market value"
_HELD_WORDS = re.compile(r"market[\s_-]*cap|mkt\.?\s*caps?\b|(?<![A-Za-z])m-?caps?\b|\b(?:sourced|unsourced|quoted|implied|current|float|"
                         r"stated|reported|total)\s+caps?\b|^\W*caps?\b|\(caps?\b|\bcap\s+(?:as\s+of|about|around|~)|enterprise[\s_-]*values?|"
                         r"\bmarket\s+value|(?-i:(?<![A-Za-z])EV(?![A-Za-z]))(?=\s*(?:/\s*\w+|of|at|about|around|roughly|is|was|~|=|:)?\s*~?"
                         r"(?:\[withheld\]|US\$|\$|€|£|¥|\d))|\b(?:small|mid|large|micro|nano|mega)[- ]?caps?\b", re.I)
_TICK_W = re.compile(r"\((?:[A-Z]{2,6}:\s?[A-Z0-9.]{1,10}|\d{4,6}(?:\.[A-Z]{2})?|[A-Z]{1,5}(?:\.[A-Z]{1,2})?)\s*;\s*~?\[withheld\][^()]{0,40}\)")
_DATED_AMOUNT = re.compile(r"^\W*~?\[withheld\]\s+as\s+of\s+", re.I)
_CUT_SPLIT = re.compile(r"((?<=[.!?])\s+|\n)")     # sentences (a ";" does not end one here: "(dated 2031-03-14; year inferred)")
_W = r"(?:(?:as\s+of|dated|on|at|about|around|approximately|likely|c\.|ca\.)\s+)*~?"
_L_PAREN = re.compile(r"\(\s*" + _W + r"$", re.I)
_L_SEP = re.compile(r"\s*[,;]\s*" + _W + r"$", re.I)
_L_PREP = re.compile(r"[ \t]+(?:as\s+of|dated|on|at|from|around|since)\s+(?:(?:about|around|approximately)\s+)?~?$", re.I)
_L_START = re.compile(r"^\W*(?:as\s+of|dated|on)\s+(?:(?:about|around|approximately)\s+)?~?$", re.I)
_L_VALUE = re.compile(r"\[withheld\][ \t]+$")
_R_CLOSE, _R_SEP = re.compile(r"\s*\)"), re.compile(r"\s*[,;]\s*")
_EMPTY = re.compile(r"^\W*(?:(?:market\s+)?caps?|as\s+of)?\W*$", re.I)

def filing_date(s, a, b):
    """Whether the date s[a:b] is tied to a filing: a filing reference within 60 characters before it or 40 after it, an SEC
    link within 150 before it (a quote from the filing), a share count's date, an event's day or a balance-sheet date."""
    return bool(FILING_REF.search(s, max(0, a - 60), a) or FILING_REF.search(s, b, min(len(s), b + 40))
                or _SEC_LINK.search(s, max(0, a - 150), a)
                or _SHARES_AT.search(s, max(0, a - 40), a) or _EVENT_AT.search(s, max(0, a - 30), a)
                or _BALANCE_AT.search(s, max(0, a - 40), a) or _BALANCE_AFTER.match(s, b))

def _drop_date(s, a, b):
    """s without the date s[a:b] and the words that only frame it: "(2031-03-14)" goes with its brackets, "(2031-03-14,
    upstream record)" keeps "(upstream record)", "(user, 2031-03-14)" keeps "(user)", " on 2031-03-14" and " as of ~2031-03-14"
    go whole. A date that none of these frame becomes [withheld]."""
    L, R = s[:a], s[b:]
    m = _L_PAREN.search(L)
    if m:
        r = _R_CLOSE.match(R)
        if r: return L[:m.start()].rstrip(" \t") + R[r.end():]
        r = _R_SEP.match(R)
        if r: return L[:m.start()] + "(" + R[r.end():]
    m = _L_SEP.search(L)
    if m and (_R_CLOSE.match(R) or _R_SEP.match(R)): return L[:m.start()] + R
    m = _L_PREP.search(L)
    if m: return (L[:m.start()].rstrip(",;") if re.match(r"\s*[:;,.)]", R) else L[:m.start()]) + R
    m = _L_START.search(L)
    if m: return L[:m.start()] + R.lstrip(" ,")
    if _L_VALUE.search(L): return L.rstrip(" \t") + R       # "[withheld] 2031-03-14)": the date of the value just before it
    return L + WITHHELD + R

def cut_dates(s, keep_filing=True):
    """s with its day-precise dates dropped (_drop_date), except those tied to a filing when keep_filing, and those in a
    link (a source's address stays whole)."""
    links = [(u.start(), u.end()) for u in URL.finditer(s)] if "/" in s else []
    for m in reversed(list(DAY_DATE.finditer(s))):
        if any(a <= m.start() < b for a, b in links): continue
        if not (keep_filing and filing_date(s, m.start(), m.end())): s = _drop_date(s, m.start(), m.end())
    return s

def _withheld_value_text(seg):
    return WITHHELD in seg and bool(CAPWORDS.search(seg) or _HELD_WORDS.search(seg) or _DATED_AMOUNT.match(seg))

def _drop_segment(parts, i):
    """Drop sentence i of parts (sentences and their separators) with the separator after it (or before it, at the end)."""
    if i + 1 < len(parts): parts[i + 1] = ""
    elif i > 0 and "\n" not in parts[i - 1]: parts[i - 1] = ""
    return ""

def cut_cap_dates(s):
    """s with the day-precise dates of each sentence that holds a withheld market value dropped (see above): a sentence with
    [withheld] and market-cap words, a dated amount alone ("[withheld] as of <day>"), and a "(TICKER; [withheld] <day>)"
    cap. A sentence left with nothing but "Market cap." goes. s itself when nothing matches."""
    if not isinstance(s, str) or WITHHELD not in s or not DAY_DATE.search(s): return s
    if "(" in s: s = _TICK_W.sub(lambda m: cut_dates(m.group(0)), s)
    parts = _CUT_SPLIT.split(s)
    for i in range(0, len(parts), 2):
        seg = parts[i]
        if _withheld_value_text(seg) and DAY_DATE.search(seg):
            new = cut_dates(seg)
            if new != seg and _EMPTY.match(new): new = _drop_segment(parts, i)
            parts[i] = new
    return "".join(parts)

# in a record whose market cap is withheld, a note sentence that gives the cap's date: "As of 2031-03-14.", "Cap as of
# 2031-03-14 (upstream record).", "Market cap as of 2031-03-14."
_NOTE_DATE = re.compile(r"^\W*(?:as\s+of|dated)\s|\bcaps?\b", re.I)

_NOTE_KEEP = ("name", "ticker", "exchange", "url", "date", "class", "currency", "market_cap_source", "label")

def cut_note_dates(s, held=False):
    """The note of a record whose market cap is withheld, without the dates its sentences give that cap (_NOTE_DATE); with
    held (a string of the withheld cap's own record: its method, basis or quote), also the dates of every sentence with a
    withheld figure ("Price: close of [withheld] on <day>")."""
    if not isinstance(s, str) or not DAY_DATE.search(s): return s
    parts = _CUT_SPLIT.split(s)
    for i in range(0, len(parts), 2):
        seg = parts[i]
        if (_NOTE_DATE.search(seg) or held and WITHHELD in seg) and DAY_DATE.search(seg):
            new = cut_dates(seg)
            if new != seg and _EMPTY.match(new): new = _drop_segment(parts, i)
            parts[i] = new
    return "".join(parts)

# a weekday or a count of days from a dated filing gives the day of a quote as well as a date does ("close on Mon
# [withheld]", "price and shares dated 2 days apart", "the share count is dated 12 days earlier"); a bound ("within 10 days",
# "more than 10 days earlier") does not
REL_DAY = re.compile(r"(?-i:\b(?:Mon|Tue|Tues|Wed|Thu|Thur|Thurs|Fri)(?:day)?\b|\b(?:Satur|Sun)day\b)"
                     r"|(?<!than )(?<!within )(?<!over )(?<!under )(?<!least )(?<!most )\b\d+\s+(?:trading\s+|calendar\s+|business\s+)?days?\s+"
                     r"(?:apart|before|after|earlier|later|prior)\b", re.I)

def _cut_held(o, top=True):
    """A withheld cap's own record ({"value_usd": None, ..., "note": CAP_WITHHELD}) with cut_note_dates(held) on its strings,
    nested ones included ("source": {"quote": ...}), except names and links, and their weekdays and day counts (REL_DAY)
    withheld; its own "date" (the day of the cap) goes, and so does the "date" of a source nested in it."""
    if isinstance(o, dict):
        o = {k: (v if k in _NOTE_KEEP else _cut_held(v, False)) for k, v in o.items()}
        if isinstance(o.get("date"), str) and DAY_DATE.search(o["date"]): o["date"] = None
        return o
    if isinstance(o, list): return [_cut_held(v, False) for v in o]
    o = cut_note_dates(o, True)
    return REL_DAY.sub(WITHHELD, o) if isinstance(o, str) else o

PUBLIC_CSV = "csv:research/market_data/quotes.csv"
# the label CSVProvider writes for a row of the PUBLIC quotes.csv whose source column is "typed": a figure a person typed
# that may be redistributed. The only csv label that is a public source.
PUBLIC_TYPED = PUBLIC_CSV + " (typed)"
# a label that names quotes a person read off a quote website, or the website itself: never public, whatever path it names
QUOTE_SRC = re.compile(r"user[\s_-]*supplied|quote[\s_-]*(?:site|page|website)|stock\s*quote|stockanalysis|yahoo|finviz|google\s*finance|"
                       r"google\.com/finance|marketwatch|investing\.com|macrotrends|zacks|morningstar|seeking\s*alpha|tradingview|"
                       r"marketscreener|companiesmarketcap|macroaxis|stocknear|marketbeat|tipranks|gurufocus|barchart|benzinga|"
                       r"nasdaq\.com|stockopedia|simply\s*wall|koyfin|tickertape|screener\.in|\bft\.com|wsj\.com|cnbc|bloomberg|reuters|"
                       r"\bLSEG\b|refinitiv|factset|capital\s*iq|s&p\s*global\s*market|tickeron|trefis|tijori|goodinfo|kabutan|kabuyoho|"
                       r"traders\.co\.jp|\bmonex\b|uanalyze|aj\s*bell|public\.com|\bsyfe\b|strefa\s+inwestor|cmc\s+markets|247wallst|"
                       r"rupeezy|icicidirect|motley\s*fool\s+(?:quote\s+)?page|fool\.com(?:\.au)?/quote|heygotrade|aggregator", re.I)

def _public_source(src):
    """A source the public copy may show a market cap from: an SEC filing, or a row of the PUBLIC
    research/market_data/quotes.csv marked typed (exactly "csv:research/market_data/quotes.csv (typed)"). Not public:
    a label that mentions user-supplied quotes or a quote website (stockanalysis, yahoo, finviz, google finance,
    marketwatch, ...), a source naming private/ (the quote-site rows, which are not redistributable), a price-history
    file (licensed), the public csv without the typed marker or with any other note, any other csv path, or a path
    that climbs out with ".."."""
    if not isinstance(src, str) or QUOTE_SRC.search(src): return False
    return bool(SEC_URL.match(src)) or src == PUBLIC_TYPED

_primary = _public_source   # old name

def _quote_from_filing(d):
    if d.get("accession") or d.get("acc"): return True
    return any(_public_source(d.get(k)) for k in ("url", "source_url", "doc_url", "filing_url", "source") if isinstance(d.get(k), str))

def scrub(obj, caps=None):
    """A public copy of obj: market caps not sourced from an SEC filing are withheld (with what is computed from them),
    and money figures next to market phrases are cut from free text. Text quoted from an SEC filing is kept.
    A string that names a company whose market cap is withheld here also loses every figure within 1% of that cap,
    wherever it sits in the string (a sentence such as "my read is that <figure> prices roughly ..." has no market words
    near the figure).
    The withheld caps are those of obj itself (withheld_caps(obj)) plus caps, a list of (value, names) a writer knows
    from the full copy (licensed values public_view already dropped) or from the private quotes.csv."""
    out, _ = _scrub(obj)
    return cut_withheld_caps(out, withheld_caps(obj) + list(caps or ()))

# ------------------------------------------------ figures that equal a withheld cap, in text that names the company
# the keys of a record that hold its market cap (its label sits in the record's label keys, or in the dict's own source)
_CAP_NUM_KEYS = ("market_cap", "market_cap_usd", "market_cap_local", "fd_market_cap", "mcap")
_ID_KEYS = ("ticker", "tickers", "listing", "symbol", "name", "company")
# legal-form words dropped from a company name to get the stem a text uses ("AXT Inc. (Beijing Tongmei)" -> "AXT")
_LEGAL = re.compile(r"[\s,]+(?:inc|incorporated|corp|corporation|co|company|ltd|limited|plc|llc|lp|n\.?v|s\.?a|s\.?p\.?a|ag|se|asa|ab|oyj|"
                    r"gmbh|kgaa|k\.?k|co\.,?\s*ltd|holdings?|group)\.?\s*$", re.I)
_CAPFIG = re.compile(r"(?<![\w.])(?:(?:US\$|A\$|C\$|HK\$|NT\$|S\$|\$|€|£|¥)\s?|(?:USD|EUR|GBP|JPY|CNY|RMB)\s?)?~?"
                     r"(\d(?:[\d,]*\d)?(?:\.\d+)?)(?:\s?(bn|b|billion|mn|mm|m|million|k|thousand|tn|trillion)(?![A-Za-z]))?"
                     r"(?:\s?(?:USD|dollars))?(?![\d.]\d)", re.I)
_SCALE = {"k": 1e3, "thousand": 1e3, "m": 1e6, "mn": 1e6, "mm": 1e6, "million": 1e6, "b": 1e9, "bn": 1e9, "billion": 1e9,
          "t": 1e12, "tn": 1e12, "trillion": 1e12}

def _num(v):
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) and v > 0 else None

def _ids(o):
    """(tickers, name stems) a record names itself by."""
    tk, nm = set(), set()
    for k in ("ticker", "tickers", "symbol", "listing"):
        v = o.get(k)
        for x in (v if isinstance(v, list) else [v]):
            if isinstance(x, str):
                x = x.split(":")[-1].strip()                     # "NASDAQ:AXTI" -> "AXTI"
                if re.fullmatch(r"[A-Z][A-Z0-9.]{1,9}", x): tk.add(x)
    for k in ("name", "company"):
        v = o.get(k)
        if isinstance(v, str):
            s = re.split(r"\s+(?:/|via|-)\s+|\s*\(", v)[0].strip(" ,.;")
            prev = None
            while prev != s: prev, s = s, _LEGAL.sub("", s).strip(" ,.;")
            if len(s) >= 3: nm.add(s)
    return tk, nm

def withheld_caps(obj, ids=None):
    """[(value, tickers, name stems)] for each market cap in obj that a public copy withholds: one tagged licensed,
    or one whose label is not an SEC filing or the public typed quotes.csv row. The names are the record's own, else
    those of the nearest record above it that has some."""
    out = []
    if isinstance(obj, list):
        for x in obj: out += withheld_caps(x, ids)
        return out
    if not isinstance(obj, dict): return out
    own = _ids(obj)
    ids = own if (own[0] or own[1]) else ids
    lic = obj.get("licensed") if isinstance(obj.get("licensed"), list) else []
    for k in _CAP_NUM_KEYS:
        v = obj.get(k)
        if isinstance(v, dict):
            src = v.get("source")
            vals = [_num(v.get(x)) for x in ("value", "value_usd", "value_local")]
            src = src.get("url") if isinstance(src, dict) else src
        else:
            vals, src = [_num(v)], (obj.get("market_cap_source") if k == "market_cap_usd" and obj.get("market_cap_source") else _src_of(obj))
        for n in vals:
            if n and ids and (k in lic or not _public_source(src)): out.append((float(n), ids[0], ids[1]))
    for k, v in obj.items():
        if isinstance(v, (dict, list)): out += withheld_caps(v, ids)
    return out

def _names_rx(tk, nm):
    parts = [r"(?<![A-Za-z0-9])" + re.escape(t) + r"(?![A-Za-z0-9])" for t in tk]
    word = lambda w: "(?:&|and)" if w.lower() in ("&", "and") else re.escape(w)
    parts += [r"(?i:(?<![A-Za-z0-9])" + r"\s+".join(word(w) for w in n.split()) + r"(?![A-Za-z0-9]))" for n in nm]
    return re.compile("|".join(parts)) if parts else None

# a filing figure that happens to sit within 1% of the cap ("backlog about $<figure>", "the $<figure> backlog") stays when its string
# has no valuation language: the same figure is public in the filing, so a [withheld] in its place would tell a reader of
# this (public) code that the cap is within 1% of it
_VALUE_WORDS = re.compile(r"market[\s_-]*cap|mkt\.?\s*cap|\bvalued\b|\bvaluations?\b|\bprices?\b|\bpriced\b|\bworth\b|(?-i:\bEV\b)|"
                          r"enterprise\s+value|\bP\s*/\s*E\b|\bmultiples?\b", re.I)
_METRIC = (r"backlog|order\s*book|orders|bookings|RPO|remaining\s+performance\s+obligations?|revenues?|sales|contracts?|contracted|"
           r"agreements?|deal|award(?:ed)?|purchases?|acquisitions?|acquired|sale|sold|divest\w*|proceeds|offering|raised|debt|loans?|"
           r"notes|cash|capex|capital\s+expenditures?|investments?|grants?|float|non-?affiliate|prepayments?|deposits?|guidance|forecast|TAM")
_METRIC_BEFORE = re.compile(r"\b(?:" + _METRIC + r")\b(?:\s+(?:is|was|of|at|about|around|approximately|roughly|near|nearly|totals?|totaled|"
                            r"rose\s+to|grew\s+to|reached|stood\s+at|on|by|from|to|for|worth\s+of))*[\s:,(~]*$", re.I)
_METRIC_AFTER = re.compile(r"^\s*(?:of\s+|in\s+)?(?:" + _METRIC + r")\b", re.I)

def _filing_figure(s, a, b):
    """Whether the figure s[a:b] is labelled as a filing metric right next to it (the caller has checked that the string
    holds no valuation language)."""
    return bool(_METRIC_BEFORE.search(s[max(0, a - 40):a]) or _METRIC_AFTER.match(s[b:b + 30]))

def cut_withheld_caps(o, caps):
    """o with every figure within 1% of a withheld cap replaced by [withheld], in each string whose company has that cap:
    the string names the company (its ticker, or its name without the legal form), or sits inside the company's own
    record (the nearest record above it with a ticker or name is that company's). Kept: text quoted from an SEC filing
    (as in scrub), and a figure labelled as a filing metric (backlog, RPO, a contract, a sale ...) in a string with no
    valuation language (see _VALUE_WORDS)."""
    if not caps: return o
    groups = {}
    for v, tk, nm in caps:
        if tk or nm: groups.setdefault((frozenset(tk), frozenset(n.lower() for n in nm)), set()).add(v)
    if not groups: return o
    rows = sorted(((v, tk, nm, _names_rx(tk, nm)) for (tk, nm), vs in groups.items() for v in vs), key=lambda x: x[0])
    vals = [r[0] for r in rows]
    def cut(s, own):
        if not re.search(r"\d", s): return s
        spans, urls = [], [u.span() for u in URL.finditer(s)]
        for m in _CAPFIG.finditer(s):
            if any(a <= m.start() < b for a, b in urls): continue          # a number in a link (a CIK, an accession) is not a figure
            g = m.group(1).replace(",", "")
            n = float(g)
            if m.group(2): xs = [n * _SCALE[m.group(2).lower()]]
            else:   # a bare decimal with four or more significant digits may also be the cap in millions or billions ("49.343 / 6.7")
                xs = [n] + ([n * 1e6, n * 1e9] if "." in g and len(g.replace(".", "").strip("0")) >= 4 else [])
            hit = False
            for x in xs:
                if x <= 0: continue
                lo, hi = bisect.bisect_left(vals, x / 1.0101), bisect.bisect_right(vals, x / 0.99)
                for v, tk, nm, rx in rows[lo:hi]:
                    if abs(x - v) <= 0.01 * v and ((own and (tk & own[0] or nm & own[1])) or (rx and rx.search(s))):
                        hit = True; break
                if hit: break
            if hit: spans.append(m.span())
        if spans and not (_VALUE_WORDS.search(s) or _market_sentence(s)):
            spans = [(a, b) for a, b in spans if not _filing_figure(s, a, b)]
        if not spans: return s
        out, last = [], 0
        for a, b in spans: out += [s[last:a], WITHHELD]; last = b
        return "".join(out) + s[last:]
    def walk(x, own=None, filing=False):
        if isinstance(x, str): return cut(x, own)
        if isinstance(x, list): return [walk(y, own, filing) for y in x]
        if not isinstance(x, dict): return x
        tk, nm = _ids(x)
        if tk or nm: own = (tk, {n.lower() for n in nm})
        filing = filing or _quote_from_filing(x)
        return {k: (v if filing and k in FILING_TEXT and isinstance(v, str) else walk(v, own, filing)) for k, v in x.items()}
    return walk(o)

def quote_caps():
    """[(market cap, {ticker}, set())] for each licensed row of the quotes.csv files (the private one: quote-site caps),
    for writers that withhold them in text whose record does not carry the cap. [] when there is none."""
    try:
        from engine.ingestion.market_data import CSVProvider, quotes_paths
        import csv as _csv
        tickers = []
        for p in quotes_paths():
            if os.path.exists(p):
                with open(p, newline="") as fh: tickers += [(r.get("ticker") or "").strip() for r in _csv.DictReader(fh)]
        q = CSVProvider().quotes([t for t in tickers if t]) if tickers else {}
    except (OSError, ValueError, ImportError):
        return []
    return [(float(x["market_cap"]), {t}, set()) for t, x in q.items() if x.get("licensed") and _num(x.get("market_cap"))]

# In a company evaluation (a record with a market block and a review or assessment, or an evaluation and its review), a figure withheld in one place is
# withheld wherever else it appears in the record ("4.123bn/7.1 = 581m" after "RMB 4.123bn / 57.9m = 72x FY2025").
_TOKEN = re.compile(r"(?<![\w.])(?:US\$|NT\$|HK\$|\$|€|£|¥|₹|(?:USD|EUR|GBP|JPY|CNY|RMB|INR|PLN|TWD|KRW)\s?)?~?"
                    r"(\d[\d,]*(?:\.\d+)?(?:\s?(?:bn|mn|billion|million|[mMbBkK])(?![A-Za-z])|[x×](?![A-Za-z0-9])))")
def _leaves(a, b):
    """(full, public) pairs of strings at the same place; a string dropped from the public copy pairs with ""."""
    if isinstance(a, str): yield a, (b if isinstance(b, str) else "")
    elif isinstance(a, dict):
        for k in a: yield from _leaves(a[k], b.get(k) if isinstance(b, dict) else None)
    elif isinstance(a, list):
        bl = b if isinstance(b, list) and len(b) == len(a) else [None] * len(a)
        for x, y in zip(a, bl): yield from _leaves(x, y)
def _cut_tokens(full, pub):
    cut = set()
    for a, b in _leaves(full, pub):
        if a == b: continue
        for m in _TOKEN.finditer(a):
            core = m.group(1).replace(" ", "")
            if (len(core) >= 4 or re.fullmatch(r"\d{2,}(?:\.\d+)?[x×]", core)) and m.group(0) not in b: cut.add(core)
    return cut
def _cut_everywhere(o, cut):
    if isinstance(o, str):
        for c in cut:
            base = re.sub(r"[A-Za-z×]+$", "", c); num, suf = re.escape(base), c[len(base):]     # "4.123bn" -> "4.123", "bn"
            o = re.sub(r"(?<![\d.,])(?:\d+(?:\.\d+)?\s?[-–]\s?)?(?:US\$|NT\$|HK\$|\$|€|£|¥|₹|(?:USD|EUR|GBP|JPY|CNY|RMB|INR|PLN|TWD|KRW)\s?)?~?" + num + r"\s?" + re.escape(suf) + r"(?![A-Za-z0-9])", WITHHELD, o)
        return o
    if isinstance(o, dict): return {k: _cut_everywhere(v, cut) for k, v in o.items()}
    if isinstance(o, list): return [_cut_everywhere(v, cut) for v in o]
    return o

# keys whose text is about market values: every figure in it goes (the whole subtree for a dict or list)
MKT_KEY = re.compile(r"market_cap|mcap|enterprise_value|share_price|stock_price|price_target|exit_pe|^pe_basis$|^market$|^valuation$|"
                     r"^close$|^price$|fully_priced|cheap_no_moat|priced_in", re.I)
# numbers of a company's market record that come from a price; kept only when the market cap's source is an SEC filing
MKT_NUM = ("market_cap", "mcap", "enterprise_value", "enterprise_value_usd", "ev", "ev_usd", "price", "close", "pe", "pe_ttm", "pe_forward",
           "backlog_to_market_cap", "dilution_at_current_price")
_CAP_SRC = ("market_cap_source", "market_source", "pxSource", "price_source")
# the date of a market figure (the site's pxDate, a metrics price_date, a research record's market_cap_date, ...) and the
# market numbers it dates
PX_DATES = ("pxDate", "price_date") + tuple(k for k in _QUOTE_DATES if k not in ("pxDate", "price_date"))
PX_VALUES = ("mcap", "ev", "adv", "market_cap", "market_cap_usd", "market_cap_local", "fd_market_cap", "enterprise_value", "enterprise_value_usd",
             "ev_usd", "adv_usd_30d", "price", "close")

def _has_number(v):
    if isinstance(v, dict): return any(_has_number(v.get(x)) for x in ("value", "value_usd", "value_local"))
    return isinstance(v, (int, float)) and not isinstance(v, bool)

def _src_of(o):
    for k in _CAP_SRC:
        if o.get(k): return o[k]
    src = o.get("source")
    return src.get("url") if isinstance(src, dict) else src

def _scrub(o, filing=False, mkt=False, nums=False):
    if isinstance(o, list):
        r = [_scrub(x, filing, mkt, nums) for x in o]
        return [x for x, _ in r], any(w for _, w in r)
    if isinstance(o, str): return (cut_cap_dates(_redact_all(o)) if mkt and not (NONAFF.search(o) and not MKT_SENT.search(URL.sub(" ", o))) else redact_text(o)), False
    if nums and isinstance(o, (int, float)) and not isinstance(o, bool): return None, True
    if not isinstance(o, dict): return copy.deepcopy(o), False
    filing = filing or _quote_from_filing(o)
    nums = nums or any(isinstance(o.get(k), str) and MKT_FIELD_NUM.search(o[k]) for k in FIELD_KEYS)
    about_mkt = mkt or any(isinstance(o.get(k), str) and MKT_FIELD.search(o[k]) for k in FIELD_KEYS) \
        or any(isinstance(o.get(k), str) and _CAP_ITEM.match(o[k]) for k in ("item", "claim"))
    out, hit = {}, False
    for k, v in o.items():
        km = about_mkt or bool(MKT_KEY.search(str(k)))
        if isinstance(v, str):
            if filing and k in FILING_TEXT: out[k] = v
            elif km and k not in FIELD_KEYS and k not in ("class", "currency", "date", "url", "ticker", "name"):
                out[k] = redact_text(v) if NONAFF.search(v) and not MKT_SENT.search(URL.sub(" ", v)) else cut_cap_dates(_redact_all(v))
            else: out[k] = redact_text(v)
            continue
        if k in ("market_cap_usd", "enterprise_value_usd") and isinstance(v, dict) and not nums:
            if v.get("value") is not None and not _public_source(v.get("source")):
                out[k] = dict(value=None, note=CAP_WITHHELD, **{x: v[x] for x in ("class",) if x in v and k == "market_cap_usd"}); hit = True
            else: out[k], _ = _scrub(v, filing, km, nums)
            continue
        if k == "market_cap" and isinstance(v, dict) and not nums:
            vals = [x for x in ("value_usd", "value_local", "value") if v.get(x) is not None]
            src = v.get("source")
            if vals and not _public_source(src.get("url") if isinstance(src, dict) else src):
                m, _ = _scrub(v, filing, True)
                out[k] = _cut_held(dict(m, **{x: None for x in vals}, note=CAP_WITHHELD)); hit = True
            else: out[k], _ = _scrub(v, filing, km, nums)
            continue
        out[k], w = _scrub(v, filing, km, nums); hit = hit or (w and not nums)
    if "market_cap_usd" in o and not isinstance(o["market_cap_usd"], dict) and o["market_cap_usd"] is not None \
            and not _public_source(o.get("market_cap_source")):
        out["market_cap_usd"] = None; hit = True
        for k in ("market_cap_date", "market_cap_method", "market_cap_checked"):
            if k in out: out[k] = None
        out["market_cap_source"] = CAP_WITHHELD
    # a record whose market cap is withheld: its notes lose the date they give that cap ("As of 2031-03-14.")
    if out.get("market_cap_source") == CAP_WITHHELD or any(isinstance(out.get(k), dict) and out[k].get("note") == CAP_WITHHELD
                                                             for k in ("market_cap", "market_cap_usd")):
        for k, v in out.items():
            if isinstance(v, str) and k not in _NOTE_KEEP: out[k] = cut_note_dates(v)
    if out.get("note") == CAP_WITHHELD and any(k in out for k in ("value_usd", "value_local", "value")): out = _cut_held(out)
    # a company's market record (cap, EV, P/E, price) whose market cap is not from an SEC filing
    if any(k in o for k in ("market_cap_usd", "market_cap", "mcap") + _CAP_SRC) and not _public_source(_src_of(o)) \
            or isinstance(o.get("enterprise_value_usd"), (int, float)) and not isinstance(o.get("enterprise_value_usd"), bool) and not _public_source(_src_of(o)):
        for k in MKT_NUM:
            if isinstance(out.get(k), (int, float)) and not isinstance(out.get(k), bool): out[k] = None; hit = True
    if hit:     # values worked out from a withheld market cap go with it
        ev = out.get("enterprise_value_usd")
        if isinstance(ev, dict) and ev.get("value") is not None: out["enterprise_value_usd"] = dict(value=None, note=CAP_WITHHELD)
        elif ev is not None and not isinstance(ev, dict): out["enterprise_value_usd"] = None
        for k in DERIVED:
            if k in out: out[k] = None
        comp = out.get("computed")
        if isinstance(comp, dict):
            out["computed"] = {k: (None if k in DERIVED else v) for k, v in comp.items()}
    # the date of a price or market cap goes with it: a pxDate, price_date or market_cap_date stays only next to a market
    # number the public copy keeps (a date next to a cap from an SEC filing or a typed public row stays with it)
    if any(isinstance(out.get(k), str) and out[k].strip() for k in PX_DATES) and (any(k in o for k in PX_VALUES) or o.get("withheld") == NOTE) \
            and not any(_has_number(out.get(k)) for k in PX_VALUES):
        for k in PX_DATES:
            if isinstance(out.get(k), str) and out[k].strip(): out[k] = None      # an empty string dates nothing
    if ("market" in o and ("review" in o or "assessment" in o)) or ("evaluation" in o and "review" in o):
        cut = _cut_tokens(o, out)
        if cut: out = _cut_everywhere(out, cut)
    return out, hit


# ---------------------------------------------------------------- files kept in two copies
def _stamp(d):
    return str(d.get("updated") or d.get("generated") or d.get("date") or "") if isinstance(d, dict) else ""

def read_json(path):
    """The full copy of a tracked JSON file: its private/ twin when there is one that is not older (by updated, generated
    or date) than the tracked file, else the tracked file. None when neither exists."""
    tw = private_twin(path, create=False)
    pub = json.load(open(path)) if os.path.exists(path) else None
    if not os.path.exists(tw): return pub
    priv = json.load(open(tw))
    return pub if pub is not None and _stamp(pub) > _stamp(priv) else priv

def read_bytes(path):
    """The raw bytes read_json would parse (for digests of imported research files)."""
    tw = private_twin(path, create=False)
    if os.path.exists(tw):
        if not os.path.exists(path): return open(tw, "rb").read()
        try:
            if _stamp(json.load(open(path))) > _stamp(json.load(open(tw))): return open(path, "rb").read()
        except ValueError: pass
        return open(tw, "rb").read()
    return open(path, "rb").read()

def write_split(path, obj, **kw):
    """Write the full obj to the private/ twin and public_copy(obj) to the tracked path. Returns the twin path."""
    kw = kw or dict(indent=1, ensure_ascii=False)
    tw = private_twin(path)
    write_text(tw, json.dumps(obj, **kw))
    write_text(path, json.dumps(public_copy(obj), **kw))
    return tw

def write_text_split(path, full, public=None):
    """A report in two copies: the full text under private/, and the public text (default: redact_text(full)) at path."""
    write_text(private_twin(path), full)
    write_text(path, redact_text(full if public is None else public))
