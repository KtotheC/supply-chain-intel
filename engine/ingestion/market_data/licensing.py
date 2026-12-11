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
by git). Prices a person typed into research/market_data/quotes.csv are not licensed and are never tagged.
Missing values stay missing: nothing here replaces a dropped number with an estimate.
"""
import copy, json, os, shutil
from engine import config

NOTE = "price data private"
# keys of a valuation point that are computed from a licensed price (or from a provider split factor)
PRICE_DERIVED = ("price", "market_cap", "fd_market_cap", "fd_shares", "ev", "ev_revenue", "ev_ebitda", "fcf_yield", "adv_usd_30d",
                 "conversion_shares", "converted_debt", "ev_revenue_pct", "ev_ebitda_pct", "fcf_yield_pct", "market_cap_pct",
                 "ev_revenue_pct_full", "ev_ebitda_pct_full", "fcf_yield_pct_full", "market_cap_pct_full", "crosscheck", "series")
SPLIT_DERIVED = ("shares", "diluted_shares")   # put on one share basis with the provider's split factors

def tag(rec, keys):
    """Mark the keys of rec that exist as licensed; returns rec."""
    have = [k for k in keys if k in rec]
    if have: rec["licensed"] = sorted(set(rec.get("licensed") or []) | set(have))
    return rec

def public_view(obj):
    """A copy of obj with every licensed value dropped (see the module docstring)."""
    if isinstance(obj, list): return [public_view(x) for x in obj]
    if not isinstance(obj, dict): return copy.deepcopy(obj)
    lic = obj.get("licensed")
    if not isinstance(lic, list): return {k: public_view(v) for k, v in obj.items()}
    out = {}
    for k, v in obj.items():
        if k == "licensed" or k.endswith("_public") and k[:-7] in lic: continue
        if k in lic:
            if k + "_public" in obj: out[k] = public_view(obj[k + "_public"])
            continue
        out[k] = public_view(v)
    out["withheld"] = NOTE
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

def write_json(path, obj, private=False, **kw):
    """Write scrub(public_view(obj)) to path (a tracked file), and the full obj to its twin under private/ when
    private is true. Returns the private path or None."""
    kw = kw or dict(indent=1)
    write_text(path, json.dumps(scrub(public_view(obj)), **kw))
    if not private: return None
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
FIG = re.compile(_CUR + r"\s?~?\d[\d,]*(?:\.\d+)?(?:\s?[-–]\s?\d[\d,]*(?:\.\d+)?)?(?:\s?(?:bn|b|billion|m|mn|mm|million|k|tn|trillion)\b)?", re.I)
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
MKT_FIELD = re.compile(r"market_cap|enterprise_value|share_price|stock_price|price_target|valuation|(?:^|[._])ev(?:[._]|$)", re.I)
FIELD_KEYS = ("field", "path", "key")
# in such a record, any amount: a money figure, a number with a scale word, a long or decimal number, or a number after
# a price word; years, dates and small counts stay
_AMOUNT = re.compile(r"(?<![\w./-])~?\d[\d,]*(?:\.\d+)?(?:\s?[-–]\s?\d[\d,]*(?:\.\d+)?)?(?:\s?(?:bn|b|billion|m|mn|million|k|tn|trillion|cr|crore)\b)?", re.I)
_PRICE_WORD = re.compile(r"(?:peak|high|low|close|closing|price|at)\s+(?:of\s+)?(?:about\s+|~)?$", re.I)

def _redact_amounts(v):
    v = FIG.sub(WITHHELD, v)
    def keep(m):
        t = m.group(0); a = m.start()
        if re.fullmatch(r"(?:19|20)\d\d", t) or re.match(r"[-/]\d", v[m.end():m.end() + 2]): return t    # a year or a date
        if re.fullmatch(r"\d{1,2}", t) and not _PRICE_WORD.search(v[max(0, a - 25):a]): return t      # a small count or a day
        return WITHHELD
    return _AMOUNT.sub(keep, v)
# a bare "price" counts (within 40 characters) only when a listed security is named within 120 characters of it,
# and never for a figure quoted per unit of a material (a commodity price, not a share price)
PRICE = re.compile(r"\bpriced?\b|\bprices\b", re.I)
SECURITY = re.compile(r"(?<!of )(?<!in )\bstock\b(?!\s*(?:levels?|piles?|outs?|keeping))|\bshares?\b|\blisted\b|\blisting\b|xetra|nasdaq|nyse|"
                      r"\btse\b|\bticker\b|market\s*cap", re.I)
PER_UNIT = re.compile(r"\s*(?:/|per\s+)(?:kg|t|tonne|ton|mt|lb|pound|oz|ounce|unit|wafer|g|gram|kw|kwh|mw|mwh|w)\b", re.I)
DERIVED = ("pe_needed_3x", "revenue_needed_3x_usd", "rev3_basis", "reverse", "market_cap_pct", "ev_revenue", "ev_ebitda")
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

def redact_text(s):
    """s with every money figure next to a market phrase replaced by [withheld]; s itself when nothing matches."""
    if not isinstance(s, str) or not FIG.search(s): return s
    strong = [m.span() for m in MKT.finditer(s)]
    sec = [m.span() for m in SECURITY.finditer(s)]
    weak = [m.span() for m in PRICE.finditer(s) if _near(sec, *m.span(), 120)]
    if not strong and not weak: return s
    cut = [m.end() for m in SENTENCE.finditer(s)]
    out, last = [], 0
    for m in FIG.finditer(s):
        a, b = m.span()
        if _near(strong, a, b, 90, cut) or (_near(weak, a, b, 40, cut) and not PER_UNIT.match(s, b)):
            out.append(s[last:a]); out.append(WITHHELD); last = b
    return "".join(out) + s[last:] if out else s

def _primary(src):
    return isinstance(src, str) and bool(SEC_URL.match(src))

def _quote_from_filing(d):
    if d.get("accession") or d.get("acc"): return True
    return any(_primary(d.get(k)) for k in ("url", "source_url", "doc_url", "filing_url", "source") if isinstance(d.get(k), str))

def scrub(obj):
    """A public copy of obj: market caps not sourced from an SEC filing are withheld (with what is computed from them),
    and money figures next to market phrases are cut from free text. Text quoted from an SEC filing is kept."""
    out, _ = _scrub(obj)
    return out

def _scrub(o, filing=False):
    if isinstance(o, list):
        r = [_scrub(x, filing) for x in o]
        return [x for x, _ in r], any(w for _, w in r)
    if isinstance(o, str): return redact_text(o), False
    if not isinstance(o, dict): return copy.deepcopy(o), False
    filing = filing or _quote_from_filing(o)
    about_mkt = any(isinstance(o.get(k), str) and MKT_FIELD.search(o[k]) for k in FIELD_KEYS)
    out, hit = {}, False
    for k, v in o.items():
        if isinstance(v, str):
            if filing and k in FILING_TEXT: out[k] = v
            elif about_mkt and k not in FIELD_KEYS: out[k] = _redact_amounts(v)
            else: out[k] = redact_text(v)
            continue
        if k == "market_cap_usd" and isinstance(v, dict):
            if v.get("value") is not None and not _primary(v.get("source")):
                out[k] = dict(value=None, note=CAP_WITHHELD, **{x: v[x] for x in ("class",) if x in v}); hit = True
            else: out[k], _ = _scrub(v, filing)
            continue
        out[k], w = _scrub(v, filing); hit = hit or w
    if "market_cap_usd" in o and not isinstance(o["market_cap_usd"], dict) and o["market_cap_usd"] is not None \
            and not _primary(o.get("market_cap_source")):
        out["market_cap_usd"] = None; hit = True
        for k in ("market_cap_date", "market_cap_method", "market_cap_checked"):
            if k in out: out[k] = None
        out["market_cap_source"] = CAP_WITHHELD
    if hit:     # values worked out from a withheld market cap go with it
        ev = out.get("enterprise_value_usd")
        if isinstance(ev, dict) and ev.get("value") is not None: out["enterprise_value_usd"] = dict(value=None, note=CAP_WITHHELD)
        elif ev is not None and not isinstance(ev, dict): out["enterprise_value_usd"] = None
        for k in DERIVED:
            if k in out: out[k] = None
        comp = out.get("computed")
        if isinstance(comp, dict):
            out["computed"] = {k: (None if k in DERIVED else v) for k, v in comp.items()}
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
    """Write the full obj to the private/ twin and scrub(public_view(obj)) to the tracked path. Returns the twin path."""
    kw = kw or dict(indent=1, ensure_ascii=False)
    tw = private_twin(path)
    write_text(tw, json.dumps(obj, **kw))
    write_text(path, json.dumps(scrub(public_view(obj)), **kw))
    return tw

def write_text_split(path, full, public=None):
    """A report in two copies: the full text under private/, and the public text (default: redact_text(full)) at path."""
    write_text(private_twin(path), full)
    write_text(path, redact_text(full if public is None else public))
