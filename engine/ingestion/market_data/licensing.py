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
import copy, json, os, re, shutil
from engine import config
from engine.ingestion.market_data import freeze as _freeze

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
    if _num(obj.get("market_cap_usd")) is not None or _num(obj.get("market_cap")) is not None:
        # a flat cap that goes takes its method text with it, as scrub does for a cap it withholds itself: the text says how
        # the quote was read and when
        for k in ("market_cap_method", "market_cap_checked"):
            if k in out: out[k] = None
    for k in _QUOTE_NUMS + _QUOTE_DATES + _CAP_SRC:
        if k not in out: continue
        v = out[k]
        if k == "market_cap_source": out[k] = CAP_WITHHELD                     # as scrub labels a withheld market_cap_usd
        elif k in _CAP_SRC: out[k] = None                                      # a label, a url dict included
        elif isinstance(v, dict):
            # the value goes; a value that was there leaves the note of a withheld cap, so scrub withholds the rest as it
            # withholds such a cap itself (its date, and for market_cap_usd its basis and source), after it has cut the
            # figures of that text everywhere in the record
            held = {x: None for x in ("value", "value_usd", "value_local") if x in v}
            out[k] = dict(v, **held, **({"note": CAP_WITHHELD} if any(v[x] is not None for x in held) else {}))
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

def write_text(path, text, freeze=True):
    """Write text to path (atomically). A public markdown report of this repository (research/**, sectors/**) is frozen
    first (engine.ingestion.market_data.freeze.freeze_text): no line or cell that was not public at the baseline commit,
    except SEC identity values and fixed template text. A private twin is written as it is."""
    if freeze and isinstance(text, str) and str(path).endswith(".md"):
        rel = _freeze.frozen_path(path)
        if rel: text = _freeze.freeze_text(text, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = f"{path}.{os.getpid()}.tmp"
    with open(tmp, "w") as fh: fh.write(text)
    os.replace(tmp, path)


def write_json(path, obj, private=False, **kw):
    """Write public_copy(obj) to path (a tracked file), and the full obj to its twin under private/ when
    private is true. Returns the private path or None."""
    kw = kw or dict(indent=1)
    write_text(path, json.dumps(public_copy(obj, path=path), **kw))
    if not private and not os.path.exists(private_twin(path, create=False)): return None     # an existing twin is kept in step
    tw = private_twin(path)
    write_text(tw, json.dumps(obj, **kw))
    return tw

_SITE_DATA = (".json", ".jsonl", ".csv", ".tsv", ".md", ".txt")
# the page files of a site folder (no data): a private copy of one of these is refreshed from a newer public one
_SITE_PAGES = (".html", ".htm", ".mjs", ".js", ".cjs", ".css", ".svg", ".ico", ".png", ".woff", ".woff2")

def copy_site(sector, replace=None):
    """private/sectors/<sector>/site/: the page files for a private dashboard, with the full version of the data files named
    in replace ({file name: object}). A file that already exists under private/ is never overwritten by the public copy unless
    it is a page file (_SITE_PAGES: HTML, script, style, image) and the public one is newer: any other file there (JSON,
    CSV, text, or a type not on the page list) is the full twin another writer wrote (chains.json, backlog.json, chain.json,
    ...) or something only the private copy has, and the public copy holds less; only a missing one is copied. The objects
    in replace are full objects and are always written."""
    src = os.path.join(config.sector_dir(sector), "site")
    dst = config.private_dir("sectors", sector, "site")
    for root, dirs, files in os.walk(src):
        dirs[:] = [d for d in dirs if d not in ("node_modules", "__pycache__")]
        for fn in files:
            rel = os.path.relpath(os.path.join(root, fn), src)
            a, b = os.path.join(root, fn), os.path.join(dst, rel)
            if fn in (replace or {}): continue
            if os.path.exists(b) and (not fn.lower().endswith(_SITE_PAGES) or os.path.getmtime(b) >= os.path.getmtime(a)): continue
            os.makedirs(os.path.dirname(b), exist_ok=True)
            shutil.copy2(a, b)
    for fn, obj in (replace or {}).items():
        write_text(os.path.join(dst, fn), json.dumps(obj, separators=(",", ":")))
    return dst

# methodology documents whose bytes are pinned (engine/scoring/pillars_v1.json may not change): they define the pillars and
# their reason codes, name no company and hold no market value; the tracked-file scans check them by their pinned digest
FROZEN_DOCS = {"engine/scoring/pillars_v1.json": "941a45cc2711ca5bb89682e56817e528fabb2201ecb66f1998999ee87cdb8c47"}

# ---------------------------------------------------------------- whole-unit withholding (R5)
# A tracked file holds no quote-site, aggregator, broker, news-site or licensed-provider value: no price, market cap, rank,
# rating, consensus or broker estimate, screener value or portfolio return, no day such a value is dated, and nothing a reader
# can recover one from. Rounds 1-4 cut figures and days out of strings token by token; each cut left something to match (the
# day in a link, the figure written another way, the template around the cut) and a cut inside a verbatim filing quote altered
# the filing. From R5 the public copy withholds whole units and never edits inside a string:
#   - a unit is an evidence item (the smallest dict that holds a url, source or accession with its text) or any other
#     free-text string (a note, reason, finding, problem, hypothesis, valuation or evaluation text; in a report, a line or a
#     table cell);
#   - a unit is MARKET DATA when its source is a quote site, aggregator, broker, news/finance page or licensed provider
#     (market_host, SITE_NAMES), when it holds a value or day its record withholds (held values: the market numbers and dates
#     the structured copy nulls, the value figures and days of the record's other market units, the private quotes.csv cap
#     of its ticker, a withheld cap of a company it names), or when its text uses securities-market vocabulary (VOCAB: market
#     cap, share or closing price, close of a stock, price target, consensus, analyst or broker estimates and ratings,
#     provider ranks, EV, valuation multiples, 52-week, trading at, upside to a target, total return). A product, contract or
#     commodity price is not market data;
#   - a unit whose source is an SEC filing (sec.gov link or accession) and whose text is a verbatim quote of the cached filing,
#     or a quote from the company's own home-exchange disclosure document cited as such, is a filing fact: it stays byte for
#     byte, market words or not. Structured SEC-sourced fields stay;
#   - the public copy drops a market-data evidence item from its list (an item that is not in a list becomes None) and
#     replaces a market-data string whole by STUB. A link on a market host goes with its item. The private twin keeps all.
# Structured fields keep the earlier rules (scrub_fields): a market cap or EV whose source is not an SEC filing or the public
# typed quotes.csv row is nulled with the note CAP_WITHHELD, with what is computed from it, its date and its quote's dates.
import bisect, functools, gzip, hashlib, html as _html
from urllib.parse import urlsplit

WITHHELD = "[withheld]"
CAP_WITHHELD = "withheld: not from a filing (full value in private/)"
# the single stub of a withheld string (the text freeze's, engine.ingestion.market_data.freeze.STUB)
STUB = "[note kept private]"
SEC_URL = re.compile(r"^\s*https?://(?:www\.|efts\.|data\.)?sec\.gov/\S*\s*$", re.I)
ACCESSION = re.compile(r"(?<![\w-])\d{10}-\d{2}-\d{6}(?![\w-])")
PUBLIC_CSV = "csv:research/market_data/quotes.csv"
# the label CSVProvider writes for a row of the PUBLIC quotes.csv whose source column is "typed": a figure a person typed
# that may be redistributed. The only csv label that is a public source.
PUBLIC_TYPED = PUBLIC_CSV + " (typed)"

# ------------------------------------------------ market hosts: one list
# quote sites, aggregators, brokers, finance and market-news pages and licensed providers (a host or any of its subdomains)
MARKET_HOSTS = frozenset("""
10jqka.com.cn 247wallst.com aastocks.com abcbourse.com ainvest.com ajbell.co.uk alphasquare.co.kr alphaspread.com avitrader.com
bankier.pl barchart.com benzinga.com biznesradar.pl bnnbloomberg.ca boerse-express.com boerse-frankfurt.de boerse-stuttgart.de
boerse.de boursorama.com capital.com cfi.cn chittorgarh.com cls.cn cmcmarkets.com cmoney.tw cnyes.com companiesmarketcap.com
cruxinvestor.com cs.com.cn dfcfw.com digrin.com disfold.com easybourse.com eastmoney.com edisongroup.com etnet.com.hk etoro.com
financialcontent.com financialmodelingprep.com finanzen.net fintel.io finviz.com fool.co.uk fool.com fool.com.au foxbusiness.com ft.com
globalbankingandfinance.com goodinfo.tw gurufocus.com hankyung.com heygotrade.com hl.co.uk home.saxo icicidirect.com
ideal-investisseur.fr investing.com investinglive.com investornews.com investorsstack.substack.com investywise.com
jpstock-reports.pages.dev kabutan.jp kabuyoho.jp koyfin.com kotakneo.com lixinger.com lynxbroker.com lynxbroker.de macroaxis.com
macrotrends.net marketbeat.com marketchameleon.com marketscreener.com marketwatch.com massive.com matsui.co.jp minkabu.jp
money-link.com.tw moneydj.com moneypost.jp moneyweekly.com.tw monex.co.jp monex.com moomoo.com morningstar.co.uk morningstar.com
onvista.de optionfinance.fr pocket.tw proactiveinvestors.co.uk proactiveinvestors.com quiverquant.com renaissancecapital.com
rupeezy.in scanx.trade screener.in seekingalpha.com sharedresearch.jp simplywall.st sina.cn sina.com sina.com.cn sinotrade.com.tw
stcn.com stock3.com stockanalysis.com stocknear.com stockopedia.com stockscan.io stockstar.com stockstory.org stocktitan.net
stocktwits.com storage-yahoo.jp strefainwestorow.pl teleborsa.it thelincolnianonline.com tickertape.in tickeron.com tijori.in
tipranks.com tradingeconomics.com tradingview.com trefis.com uanalyze.com.tw wallst.com wallstreetcn.com wallstreetzen.com
wantgoo.com webull.ca webull.com weeklyonstock.com wsj.com xueqiu.com yahoo.co.jp yahoo.com ycharts.com zacks.com zonebourse.com
angelone.in upstox.com groww.in zerodha.com 5paisa.com moneycontrol.com trendlyne.com marketsmojo.com smallcaps.com.au marketindex.com.au
stockhead.com.au finanztrends.de finanznachrichten.de live.deutsche-boerse.com
""".split())
# a host with any of these labels is a finance page (finance.sina.cn, money.udn.com, q.stock.sohu.com, tw.stock.yahoo.com)
MARKET_HOST_LABELS = frozenset(("finance", "money", "stock", "stocks", "quote", "quotes", "markets"))
# hosts whose market pages sit under some paths only (a company release on nasdaq.com is not a quote page)
MARKET_HOST_PATHS = (("nasdaq.com", r"^/(?:articles|market-activity)\b"), ("cnbc.com", r"^/quotes?\b"), ("google.com", r"^/finance\b"),
                     ("spglobal.com", r"^/market-?intelligence\b"), ("euronext.com", r"^/(?:[a-z]{2}/)?(?:products|quotes?)\b"),
                     ("business-standard.com", r"^/markets?\b"), ("bloomberg.com", r"^/(?:news|quote|markets)\b"),
                     ("bseindia.com", r"^/stock-share-price\b"), ("jpx.co.jp", r"/(?:quote|markets/statistics)"))
# a quote page on any host (an IR site's stock-quote page, a /market-cap/ page)
_QUOTE_PATH = re.compile(r"/(?:stock[-_]?(?:quotes?|info(?:rmation)?|prices?|charts?|data)|share[-_]?price\w*|quotes?|symbols?|"
                         r"historical[-_]?(?:prices?|quotes?|data)|market[-_]?cap(?:s|itali[sz]ations?)?)(?=[/.?#]|$)|"
                         r"/[^/?#]*(?:(?:share|stock)[-_]?prices?|market[-_]?cap(?:s|itali[sz]ation)?)(?![a-z])[^/?#]*(?=[/.?#]|$)", re.I)
# the company's own disclosure documents on its home exchange (not their quote pages)
FILING_HOSTS = (("sec.gov", r""), ("tdnet.info", r""), ("cninfo.com.cn", r""), ("sse.com.cn", r"^/disclosure|\.pdf$"), ("szse.cn", r"^/disclosure|\.pdf$"),
                ("hkexnews.hk", r""), ("announcements.asx.com.au", r""), ("mops.twse.com.tw", r""), ("dart.fss.or.kr", r""),
                ("kind.krx.co.kr", r""), ("londonstockexchange.com", r"/news-article/"), ("bseindia.com", r"/corpfiling/"))
URL_RX = re.compile(r"https?://[^\s'\"<>\[\]|`]+", re.I)
_DOMAIN_RX = re.compile(r"(?<![\w.@/-])(?:[a-z0-9-]+\.)+(?:com|net|org|io|cn|tw|jp|kr|hk|de|fr|pl|it|uk|au|ca|in|st|trade|dev|saxo|info)"
                        r"(?:\.[a-z]{2})?(?=[/\s,;:)\]'\"]|$)(?:/[^\s'\"<>\[\]|`]*)?", re.I)

def _split_url(u):
    u = u.strip().rstrip(".,;:)'\"")
    if not re.match(r"^[a-z][a-z0-9+.-]*://", u, re.I): u = "http://" + u
    try: p = urlsplit(u)
    except ValueError: return "", ""
    host = (p.hostname or "").lower().rstrip(".")
    return (host[4:] if host.startswith("www.") else host), p.path or "/"

def _on(host, dom):
    return host == dom or host.endswith("." + dom)

def market_host(url):
    """True for a link (or a bare domain) on a quote site, aggregator, broker, finance or market-news page or licensed
    provider: MARKET_HOSTS and their subdomains, a host with a finance label, the market paths of MARKET_HOST_PATHS, or a
    quote path on any host."""
    if not isinstance(url, str) or not url.strip(): return False
    host, path = _split_url(url)
    if not host or "." not in host: return False
    if _on(host, "sec.gov"): return False
    if any(_on(host, d) for d in MARKET_HOSTS): return True
    if any(lab in MARKET_HOST_LABELS for lab in host.split(".")[:-1]): return True
    if any(_on(host, d) and re.search(rx, path, re.I) for d, rx in MARKET_HOST_PATHS): return True
    return bool(_QUOTE_PATH.search(path))

def filing_host(url):
    """True for a link to an SEC filing or to a company disclosure document on its home exchange (FILING_HOSTS)."""
    if not isinstance(url, str) or not url.strip(): return False
    host, path = _split_url(url)
    return any(_on(host, d) and (not rx or re.search(rx, path, re.I)) for d, rx in FILING_HOSTS)

def _links(s):
    """The links and bare domains a string holds."""
    if not isinstance(s, str) or ("." not in s): return []
    out = URL_RX.findall(s)
    rest = URL_RX.sub(" ", s)
    return out + [m.group(0) for m in _DOMAIN_RX.finditer(rest)]

def names_market_host(s):
    return any(market_host(u) for u in _links(s))

# ------------------------------------------------ securities-market vocabulary
_CUR = (r"(?:US\$|A\$|C\$|HK\$|NT\$|S\$|R\$|\$|€|£|¥|₩|₹|Rs\.?\s?|"
        r"\b(?:USD|EUR|GBP|GBX|JPY|CNY|RMB|KRW|AUD|CAD|CHF|SEK|NOK|DKK|PLN|INR|TWD|HKD|SGD|ZAR|BRL)\s?)")
# quote sites, aggregators, licensed providers and brokers named in text
SITE_NAMES = (r"stock\s*analysis|stocknear|yahoo|finviz|google\s*finance|marketwatch|investing\.com|macrotrends|zacks|morningstar|"
              r"abc\s?bourse|boursorama|zonebourse|easybourse|\betoro\b|finanzen\.net|onvista|\bariva\b|seeking\s*alpha|tradingview|"
              r"marketscreener|companiesmarketcap|macroaxis|marketbeat|tipranks|gurufocus|barchart|stockopedia|simply\s*wall\s*st|koyfin|"
              r"tickertape|screener\.in|tijori|goodinfo|kabutan|kabuyoho|minkabu|uanalyze|stocktitan|wallstreetzen|fintel|ycharts|lixinger|"
              r"xueqiu|10jqka|同花顺|东方财富|eastmoney|dfcfw|disfold|icicidirect|fox\s*business|\bcnyes\b|\banue\b|"
              r"edison\s+(?:investment\s+)?research|edisongroup|win\s*invest|pocket\.tw|motley\s*fool\s+(?:quote\s+|stock\s+)?page|fool\.com(?:\.au)?/quote|stocktwits|alphaspread|"
              r"financialmodelingprep|quiver\s*quant|tradingeconomics|\bLSEG\b|refinitiv|factset|capital\s*iq|portfolio\s*123|tiingo|"
              r"polygon\.io|massive\.com|(?-i:(?:\(|\bvia\s+|\bfrom\s+|,\s*)Massive\b)|\bmonex\b|heygotrade|benzinga|247\s*wall\s*st|"
              r"stockstory|stockscan|marketchameleon|wantgoo|moneydj|\bcmoney\b|tickeron|trefis|\bsina\s+finance|finance\.sina|"
              r"licensed\s+quote|quote\s+(?:page|site|website)|stock\s+quote|"
              r"(?-i:\b(?:Jefferies|Morgan\s+Stanley|Goldman\s+Sachs|JPMorgan|UBS|Barclays|BofA|HSBC|Nomura|Mizuho|Bernstein|Needham|"
              r"Cowen|Piper\s+Sandler|Raymond\s+James|Stifel|Evercore|KeyBanc|Truist|Oppenheimer|Baird|Macquarie|Berenberg|Kepler|CLSA|"
              r"Daiwa|SMBC\s+Nikko|Guosen|Huaxin|Dongwu|Hualong|CITIC\s+Securities|Haitong|Motilal)\b)")
VOCAB_ITEMS = [
    # market cap / capitalisation / value
    r"market[\s_-]*cap(?:itali[sz]ation)?s?\b", r"\bmkt\.?\s*caps?\b", r"(?<![A-Za-z])m-?caps?\b",
    r"\b(?:small|mid|large|micro|nano|mega)[- ]?caps?\b", r"\(cap\b", r"\bfloat\s+cap\b",
    r"\d(?:[\d,.]*\d)?\s?(?:[MBK]|bn|mn|m|million|billion|tn|trillion)\+?\s+(?:market\s+)?cap\b",
    r"(?<!liability )(?<!damages )(?<!indemnity )(?<!fee )(?<!spending )(?<!rate )(?<!aggregate )(?<!price )(?<!liability\s)\bcap\s+(?:of|at|about|around|near|~)\s*~?" + _CUR + r"?\s?\d",
    r"(?<!fair )\bmarket\s+values?\b(?!\s+of\s+(?:the\s+)?(?:inventor|assets?|plan|investments?|securities\s+held|real\s+estate|propert))",
    r"市值|股价|股價|收盘价|收盤價|目标价|目標價|市盈率|评级|評級",
    # enterprise value
    r"enterprise[\s_-]*values?", r"(?-i:\bEV\s*/\s*(?:EBITDA|EBIT|[Ss]ales|[Rr]evenues?|FCF|OCF|S)\b)",
    r"(?-i:\bEV\b)\s*(?:of|at|about|around|roughly|is|was|~|=|:)?\s*~?" + _CUR + r"\s?\d",
    r"(?-i:\bEV\b)\s*(?:of|at|about|around|roughly|is|was|~|=|:)?\s*~?\d[\d,.]*\s?(?:bn|mn|[MB]|billion|million)\b",
    r"\d(?:[\d,.]*\d)?\s?(?:[MBK]|bn|mn|m|million|billion)\s+(?-i:EV)\b",
    # share / stock / closing / last price, the close of a stock
    r"\b(?:share|stock|closing|last|quoted|trading|equity)[\s-]+prices?\b", r"\bprice\s+per\s+(?:ordinary\s+)?share\b",
    r"\bprices?\s+of\s+(?:the\s+|its\s+|their\s+)?(?:stock|shares|ADSs?|ADRs?|common\s+stock|equity)\b",
    r"\bclos(?:e|ed|ing)\s+(?:at|of)\s+(?:about\s+|around\s+|roughly\s+|~)?" + _CUR + r"?\s?\d",
    r"\b(?:previous|prior|last|latest|day'?s|daily|session|recent|record|official)\s+['\"]?close\b", r"\bclosing\s+(?:quote|bid)\b",
    r"\bclose\s+(?:on\s+)?" + _CUR + r"\s?\d", r"\b(?:intraday|pre-?market|after-?hours)\b", r"\blast\s+traded\s+(?:at|near|around|for|price)\b",
    r"\b(?:stock|share\s+price|stock\s+price)\b[^.;]{0,40}?\b(?:fell|rose|dropped|jumped|surged|slid|sank|gained|lost|doubled|halved|"
    r"rallied|declined|tumbled|soared|plunged|spiked|rebounded)\b",
    r"(?<!market )\bshares\s+(?:have\s+|had\s+)?(?:fell|rose|dropped|jumped|surged|slid|sank|rallied|declined|tumbled|soared|plunged|"
    r"spiked|rebounded|closed)\b(?!(?:[^.;\n]|\.(?=\d)){0,25}?(?:\by/y\b|\byoy\b|\by-o-y\b|year[- ](?:on|over)[- ]year|\bto\s+~?\d[\d.,]*\s?(?:[MBK]|bn|mn|m|million|billion)\b))",
    r"\ball-time\s+highs?\b", r"\brecord\s+highs?\s+(?:of|at)\s+~?" + _CUR + r"?\s?\d",
    # price target, consensus, analyst and broker estimates, ratings, ranks
    r"\bprice\s+targets?\b|\btarget\s+prices?\b", r"\b(?:analyst|analysts'|consensus|broker|average|street|mean|median)\s+(?:price\s+)?targets?\b",
    r"\bconsensus\b", r"\bsell-?side\b",
    r"\b(?:analysts?|brokers?|brokerage|street)(?:'s|s'|')?\s+(?:\S+\s+){0,3}?(?:estimates?|forecasts?|expectations?|projections?|ratings?|"
    r"coverage|notes?|reports?|models?)\b",
    r"\b(?:analysts?|brokers?)\s+(?:estimate|expect|forecast|project|rate|see|model)s?\b",
    r"\b(?:Zacks|Morningstar|TipRanks|Value\s*Line|IBD|Quant|Seeking\s+Alpha|MarketBeat|GuruFocus|Simply\s+Wall\s+St)\s+"
    r"(?:Rank|Rating|Score|Grade|ratings?|stars?)\b",
    r"\bRank\s*#\s*\d", r"\bstrong\s+(?:buy|sell)\b",
    r"\b(?:rated|rating\s+of|upgraded\s+to|downgraded\s+to|reiterated|initiated\s+(?:at|with))\s+(?:an?\s+)?['\"]?(?:buy|sell|hold|"
    r"outperform|underperform|overweight|underweight|neutral|accumulate|reduce)\b",
    r"\b(?:buy|sell|hold|outperform|underperform|overweight|underweight|accumulate)\s+ratings?\b",
    r"\b(?:analyst|consensus|broker)\s+ratings?\b",
    # valuation and multiples
    r"\bvaluations?\b(?!\s+allowances?)", r"\bundervalued\b|\bovervalued\b",
    r"\b(?:stock|shares?|multiple|valuation|it|cap)\s+(?:has\s+|have\s+|had\s+|could\s+|would\s+|may\s+|already\s+)*re-?rat(?:ed|es|ing)\b",
    r"(?-i:\bP\s*/\s*(?:E|S|B|FCF|CF|BV)\b)", r"(?-i:\bPE\b)\s*(?:ratios?|multiples?)", r"(?-i:\bPEG\b)",
    r"\bprice[- /]to[- /](?:earnings|book|sales|cash\s+flow|free\s+cash)",
    r"\b(?:earnings|valuation|trading|sales|EBITDA|revenue|exit|peer)\s+multiples?\b",
    r"\bmultiple\s+(?:expansion|compression|of\s+(?:earnings|sales|EBITDA))\b",
    r"\d(?:\.\d+)?\s*[x×]\s*(?:(?:trailing|forward|current|FY\s?'?\d{2,4}E?|20\d\dE?|TTM|LTM|NTM|run-rate|next\s+year'?s?)\s+)+"
    r"(?:earnings|EPS|P/?E|EBITDA|EBIT|book|FCF|free\s+cash\s+flow|net\s+income|profits?|sales|revenues?)\b",
    r"\d(?:\.\d+)?\s*[x×]\s*(?:earnings|EPS|P/?E|book\s+value|FCF|free\s+cash\s+flow|net\s+income|profits?)\b",
    r"\d(?:\.\d+)?\s+times\s+(?:(?:trailing|forward|current|TTM|LTM|NTM)\s+)*(?:earnings|EPS|EBITDA|EBIT|book|FCF|net\s+income|profits?)\b",
    r"\b(?:FCF|free\s+cash\s+flow|earnings|dividend)\s+yields?\b",
    r"\bintrinsic\s+value\b|\bmargin\s+of\s+safety\b|\bfair\s+value\s+(?:estimate|per\s+share)\b",
    r"\b(?:already|fully|largely|mostly|partly|probably|is|are|be|been|being|not)\s+priced[\s-]+in\b|\bpriced[\s-]+in\s*(?=[.,;:)'\"]|$)|"
    r"['\"]priced[\s-]in['\"]|\bpriced\s+for\s+perfection\b|\balready\s+prices?\s+in\b",
    # 52-week, trading at, upside to a target, total return
    r"\b(?:52|fifty-two)[- ]?(?:week|wk)s?\s+(?:high|low|range|trading\s+range)\b",
    r"\b(?:shares?|stock|ADSs?|ADRs?|equity|it|company)\s+(?:currently\s+|now\s+|still\s+)?trad(?:e|es|ed|ing)\s+(?:at|near|around|below|above)\b",
    r"\btrad(?:es|ed|ing)\s+(?:at|near|around)\s+(?:about\s+|roughly\s+|~)?\d+(?:\.\d+)?\s*[x×]",
    r"\btrad(?:es|ed|ing)\s+(?:at\s+)?(?:an?\s+)?(?:\d+%\s+)?(?:discount|premium)\s+to\s+(?:its\s+)?(?:peers|the\s+(?:market|sector|index|peer\s+group)|"
    r"NAV|book|fair\s+value|intrinsic\s+value|net\s+asset)",
    r"\b(?:upside|downside)\s+(?:to|from|vs\.?|versus)\s+(?:the\s+|our\s+|its\s+|a\s+|my\s+)?(?:(?:analyst|consensus|street|base|bull|bear)\s+)?"
    r"(?:price\s+)?(?:targets?|PT|fair\s+value|intrinsic\s+value|(?:current\s+)?(?:share\s+|stock\s+)?price)\b",
    r"\d+(?:\.\d+)?\s?%\s+(?:upside|downside)\b(?!\s+shar)", r"\b(?:upside|downside)\s+of\s+~?\d+(?:\.\d+)?\s?%",
    r"\btotal\s+(?:shareholder\s+|stockholder\s+)?returns?\b", r"(?-i:\bTSR\b)", r"\bexpected\s+returns?\b",
    # trading data
    r"\baverage\s+daily\s+(?:trading\s+)?(?:volume|value|turnover)\b|\btrading\s+volume\b|(?-i:\bADV\b)|\bshort\s+interest\b|"
    r"\bfree[- ]float\s+(?:value|market)\b",
    # a daily price limit hit, quotes of a trade ("the stock went limit-up", "trade quotes through <day>")
    r"\blimit-(?:up|down)\b|\b(?:hit|hits|went|closed|rose|fell|at)\s+(?:the\s+)?limit\s+(?:up|down)\b(?!\s+to\b)|ストップ高|ストップ安|"
    r"涨停|跌停|漲停|\btrade\s+quotes?\b",
    # forms the R1-R4 cutter withheld that the items above miss (a trailing PE, a broker's rating with its price, a price per
    # share a cap implies, a ticker followed by its cap, pence prices, a dated amount read off a page, price moves and YTD
    # returns, a target, a price over EPS, an aggregator's figure, multiples of sales, "the stock looks cheap", the current cap)
    r"(?-i:\bPEs?\b)\s*(?:of|at|=|:|~)?\s*~?\d+(?:\.\d+)?(?:\s*/\s*\d+(?:\.\d+)?)*\s*[x×]?(?!\s*(?:%|mm|nm|µm|um|bar|psi|°|kg|t\b|tons?|tonnes?|grade|resin|pipe|film))",
    r"\b(?:trailing|forward|TTM|NTM|current|historic(?:al)?)\s+(?-i:PEs?|P/Es?)\b",
    r"\banalysts?\s+(?:disagree|differ|are\s+split|split|diverge)\b",
    r"(?-i:\b(?:Buy|Sell|Hold|Reduce|Accumulate|Add|Neutral|Outperform|Underperform|Overweight|Underweight|BUY|SELL|HOLD|REDUCE)\b)\s*"
    r"(?:\(|,|:)?\s*" + _CUR + r"\s?\d",
    r"(?-i:\b(?:BUY|SELL|HOLD)\b)(?=\s+(?:and|rating|call|with|on)\b|[,.;)])",
    r"\b(?:would\s+mean|implies|implying|implied|works\s+out\s+(?:to|at))\s+(?:about\s+|roughly\s+|around\s+|~)?" + _CUR +
    r"\s?\d[\d.,]*\s+(?:a|per)\s+(?:share|ADS|ADR)\b",
    r"\b[A-Z]{2,8}:[A-Z0-9][A-Z0-9.]{0,9}\s*[;,]\s*~?" + _CUR + r"\s?\d",
    r"(?:\b(?:price|prices|peak|trough|high|low|at|from|to|about|around|of|between|near)\s+(?:the\s+|a\s+)?~?)\d+(?:\.\d+)?"
    r"(?:\s?[-–]\s?\d+(?:\.\d+)?)?p\b",
    _CUR + r"\s?\d[\d.,]*\s?(?:[MBK]|bn|mn|m|million|billion)?\s+(?:as\s+of|on|at)\s+~\s?\d{4}-\d\d(?:-\d\d)?",
    r"\bprices?\b[^.;\n]{0,30}?" + _CUR + r"\s?\d[\d.,]*(?![\d.,]*\s*(?:/|per\b))[^.;\n]{0,25}?\b(?:dated|on|as\s+of)\s+~?\d{4}-\d\d-\d\d",
    r"\b(?:the|its)\s+price\s+(?:rose|fell|dropped|jumped|climbed|slid|went|moved|recovered|rallied)\s+(?:from|to)\s+(?:about\s+|around\s+|roughly\s+|~)?"
    + _CUR + r"\s?\d[\d.,]*(?![\d.,]*\s*(?:/|per\b))",
    r"\bsnippets?\s+(?:put|puts|show|shows|showed|gave|give|gives)\b[^.;\n]{0,30}?\bprice\b",
    r"\d+(?:\.\d+)?\s?%\s+(?:(?:one|single|two|three|five)-day\s+|intraday\s+|share\s+|stock\s+|price\s+)?(?:drop|fall|decline|jump|gain|rally|"
    r"plunge|surge|slump|sell-?off|selloff|pop|spike)\b(?!\s+(?:in|of)\s+(?:the\s+)?(?:revenue|sales|orders|backlog|bookings|earnings|income|"
    r"profit|demand|volume|production|output|shipments|margin|deliveries|units|capacity|utili[sz]ation|cost|costs|prices?\s+of\b))",
    r"\b(?:one|single|two|three|five)-day\s+(?:price\s+|share\s+|stock\s+)?(?:drop|fall|decline|jump|gain|rise|move|rally|plunge|surge)\b",
    r"\b(?:share|stock)\s+price\s+(?:drop|jump|spike|surge|plunge|move|rally|crash|collapse|decline|gain)s?\b",
    r"[+-]?\d+(?:\.\d+)?\s?%\s+(?:YTD|year[- ]to[- ]date)\b|\b(?:YTD|year[- ]to[- ]date)\s+(?:return|gain|loss|performance|rise|fall|move|rally)s?\b",
    _CUR + r"\s?\d[\d.,]*\s?(?:[MBK]|bn|mn|m)?\s+(?:price\s+)?target\b",
    r"/\s*(?:EPS|earnings\s+per\s+share)\b", r"\d+(?:\.\d+)?\s*[x×]\s+(?:trailing|forward|TTM|NTM|LTM)\b",
    r"\baggregators?\s+(?:showed|shows|show|gave|gives|give|lists|listed|page|pages|data|figures?|snippets?|quotes?)\b|"
    r"\b(?:quote|market|finance|financial|price)\s+(?:data\s+)?aggregators?\b",
    r"\bequity\s+values?\b(?!\s+(?:of|in)\s+(?:the\s+)?(?:joint\s+venture|JV|investee|subsidiar))",
    r"\b(?:earnings|income|EPS|EBITDA|profits?|sales|revenues?)\s+(?:at|of)\s+~?\d+(?:\.\d+)?\s?[x×](?!\s*(?:book|backlog|coverage))",
    r"\b(?:for|to\s+reach|to\s+make)\s+(?:a\s+)?\d+(?:\.\d+)?\s?[x×](?:\s+(?:return|upside|gain|outcome|the\s+(?:cap|stock|money)))?(?=\s*(?:$|\||[.,;:)]))",
    r"\b(?:sits|trades?|trading|valued|priced|stock|shares)\s+at\s+(?:about\s+|roughly\s+|~)?\d+(?:\.\d+)?\s?[x×]\s+(?:(?:trailing|forward|TTM|LTM|NTM|"
    r"run-rate|annual|FY\S*)\s+)*(?:sales|revenues?|earnings|EBITDA|EBIT|book|FCF)\b",
    r"\b(?:stock|shares|it|valuation|the\s+company)\s+(?:looks|is|seems|appears|remains)\s+(?:cheap|expensive|rich|pricey|undervalued|overvalued|"
    r"fully\s+valued|fairly\s+valued)\b",
    r"\b(?:current|today'?s|its|company'?s|implied|sourced|quoted|latest|combined)\s+(?:market\s+)?caps?\b",
    r"\bat\s+(?:today'?s|the\s+current|current)\s+(?:share\s+|stock\s+)?price\b(?!s)",
    r"(?-i:\b(?!(?:Revenue|Revenues|Sales|Orders|Order|Backlog|Bookings|Shares|Earnings|EPS|Income|Profit|Profits|RPO|Margin|Margins|Production|Output|"
    r"Volume|Volumes|Demand|Capacity|Shipments|Price|Prices|Cost|Costs|Spending|Capex|Headcount|Employment|Exports|Imports|Export|Import|"
    r"Deliveries|Units|Cash|Debt|Inventory|Inventories|Utili[sz]ation|Yield|Yields|It|This|That|They|Which|Growth|Use|Usage|Consumption|Supply|"
    r"Installations|Output|Wages|Rates|Rate|Premiums|Payments|Investment|Investments|EBITDA|EBIT|Opex|Mix|Content|Value|Volumes|Total|"
    r"Q[1-4]|H[12]|FY\d*|CY\d*)\b)[A-Z][A-Za-z&.'-]+(?:\s+[A-Z][A-Za-z&.'-]+)?\s+(?:shares\s+|stock\s+)?(?:rose|fell|gained|lost|jumped|surged|"
    r"dropped|climbed|slid|rallied|declined|soared|plunged|tumbled|sank|slumped)\s+(?:about\s+|roughly\s+|nearly\s+|almost\s+|some\s+|~)?\d+(?:\.\d+)?\s?%"
    r"(?!\s*(?:y/y|yoy|y-o-y|year[- ]on[- ]year|year[- ]over[- ]year|q/q|qoq|sequentially|in\s+(?:revenue|sales|orders))))",
    # a bare "cap" just before a currency amount at a cap's scale, as the record guard reads it
    r"\bcap\s+~?(?:RMB|CNY|JPY|HKD|KRW|TWD|EUR|GBP|INR|USD|PLN|CHF|SEK|NOK|DKK|AUD|CAD|US\$|HK\$|NT\$|A\$|C\$|\$|€|£|¥)\s?\d[\d,.]*\s?"
    r"(?:bn|b|mn|m|million|billion|tn|trillion)\b",
    # a trading venue's quote: "<venue>: <currency><price>", "<currency><price> on <venue>"
    # a unit-less price dated by a month: "price about <currency> 12 (June 2026) to <currency> 13 (Oct 2026)"
    r"\bprices?\b(?:\s+(?:about|around|roughly|of|was|is|from|near|at))*\s*~?" + _CUR + r"\s?\d[\d.,]*(?![\d.,]*\s*(?:/|per\b))\s*"
    r"\((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+(?:19|20)\d\d\)",
    r"\b(?:B(?:ö|oe|o)rse(?:\s+(?:Stuttgart|Frankfurt|M(?:ü|ue|u)nchen|Munich|D(?:ü|ue|u)sseldorf|Berlin|Hamburg|Wien|Vienna))?|Xetra|Tradegate|"
    r"gettex|Lang\s*&\s*Schwarz)\b[^.;\n]{0,30}?" + _CUR + r"\s?\d",
    _CUR + r"\s?\d[\d.,]*\s+(?:on|at|via|per)\s+(?:the\s+)?(?:B(?:ö|oe|o)rse|Xetra|Tradegate|gettex)\b",
    # quote sites, licensed providers, aggregators, brokers
    SITE_NAMES,
]
VOCAB = re.compile("|".join("(?:%s)" % x for x in VOCAB_ITEMS), re.I)
# fixed placeholder texts the writers put in place of a market value (not market data themselves)
_PLACEHOLDER_TEXT = re.compile(r"\[note kept private\]|\[market-data note kept private\]|withheld:\s*not\s+from\s+a\s+filing\s*\(full\s+value\s+in\s+private/\)|"
                               r"\bprice\s+data\s+(?:is\s+)?private\b|\bWithheld\s+from\s+the\s+public\s+copy:[^\n|]{0,120}?\(price\s+data\s+is\s+private\)\.?|"
                               r"valuation\s+from\s+price\s+data\s+\(private\)", re.I)

def is_placeholder(s):
    """A string that only says a value is withheld (STUB, CAP_WITHHELD, NOTE, "[withheld]", a writer's "Withheld from the public
    copy: ..." text): kept as it is."""
    if not isinstance(s, str): return False
    t = s.strip()
    if t in (STUB, CAP_WITHHELD, NOTE, WITHHELD, "~" + WITHHELD, ""): return True
    return not _PLACEHOLDER_TEXT.sub("", t).strip(" .;,:-()") or bool(re.match(r"^withheld\b", t, re.I)) and not re.search(r"\d", t)

# a ratio to sales or earnings that follows backlog, orders, debt or cash in its clause is a coverage or leverage ratio
_COVERAGE = re.compile(r"\b(?:backlog|book-to-bill|bookings|orders?|order\s+book|RPO|remaining\s+performance|coverage|debt|net\s+debt|"
                       r"leverage|capex|inventor(?:y|ies)|cash)\b[^.;:\n]{0,60}$", re.I)
_RATIO = re.compile(r"^\d[\d.]*\s*[x×]", re.I)

# a repository file path ("engine/valuation/contracts.py"): a name, not a market word
_FILE_PATH = re.compile(r"(?<![\w:/.])(?:[\w.-]+/)+[\w.-]+\.(?:py|json|jsonl|md|csv|tsv|txt|ts|tsx|js|mjs|cjs|html)(?![\w/])")

def market_words(s):
    """True when s uses securities-market vocabulary (VOCAB) outside a placeholder text (a ratio such as "0.5x TTM
    revenue" that follows backlog, orders, debt or cash in its clause is no valuation multiple)."""
    if not isinstance(s, str): return False
    t = _FILE_PATH.sub(lambda m: " " * len(m.group(0)), _PLACEHOLDER_TEXT.sub(" ", s))
    for m in VOCAB.finditer(t):
        if _RATIO.match(m.group(0)) and _COVERAGE.search(t[:m.start()]): continue
        return True
    return False

def is_market_text(s):
    """A string that is market data on its own: market vocabulary, a market host link or domain, a cut ("[withheld]")
    left inside free text, or the day of a quote (quote_day_text)."""
    if not isinstance(s, str) or is_placeholder(s): return False
    return market_words(s) or names_market_host(s) or partial_cut(s) or quote_day_text(s)

# the words that make a day next to them the day of a quote (as the quote-day guard in tests/test_quotes_private.py reads
# them): cap and value words, a share or closing price, a price range, date or snapshot, a quote, a broker, a quote site
_NEWS_NAMES = (r"motley\s*fool|fool\.com|fox\s*business|\bft\.com|wsj\.com|cnbc|bloomberg|reuters|benzinga|seeking\s*alpha|247wallst|"
               r"aggregator|(?:web|search)[- ](?:search\s+)?(?:snippet|summary|result)|search[- ]engine")
_QD_NAMES = (r"stock\s*analysis|stocknear|yahoo|finviz|google\s*finance|marketwatch|investing\.com|macrotrends|zacks|morningstar|"
             r"tradingview|marketscreener|companiesmarketcap|macroaxis|marketbeat|tipranks|gurufocus|barchart|"
             r"stockopedia|simply\s*wall|koyfin|tickertape|screener|tijori|goodinfo|kabutan|kabuyoho|\bmonex\b|uanalyze|aj\s*bell|"
             r"\bsyfe\b|cmc\s+markets|heygotrade|\bsaxo\b|\bedison\b|\bsina\b|quiver|\bpocket\b|pocket\.tw|"
             r"win\s*invest|\banue\b|cnyes|lixinger|xueqiu|10jqka|同花顺|moneydj|wantgoo|cmoney|refinitiv|factset|"
             r"capital\s*iq|data\s+vendor|quote\s+(?:page|site)|stock\s+page|IR\s+stock")
_QD_WORDS = re.compile(r"market[\s_-]*cap(?:itali[sz]ation)?s?|mkt\.?\s*caps?|(?<![A-Za-z])m-?caps?(?![A-Za-z])|enterprise\s+values?|"
                       r"\bmarket\s+value|\bcap_date\b|market_cap_date|\bpx_?date\b|price_date|\b(?:share|stock|closing|last)\s+price|"
                       r"\bprice\s+(?:range|date|snapshot|quote)|\btrading\s+range|52[- ]week|\b(?:stock|share|price)\s+quotes?\b|"
                       r"\bquoted\s+(?:at|price)\b|snapshot|last\s+updated|intraday|\btrad(?:es|ed|ing)\s+(?:at|near|around)\b|\bbroker|"
                       r"\b(?:weeks?|days?)\s+old\b|\bclose\s+(?:of|at|on)\b|\bclosing\s+(?:price|quote|bid)\b|\bclosed\s+at\b|"
                       r"\bvaluation\b|\bre-?price\b|" + _QD_NAMES, re.I)
_QD_NEWS = re.compile(_NEWS_NAMES, re.I)
_QD_NEWS_PRICE = re.compile(r"\bprices?\b|\bclos(?:e|es|ed|ing)\b|\bquot(?:e|es|ed)\b|market[\s_-]*cap|\bvaluation\b", re.I)
_QD_CODE = re.compile(r"`[^`\n]*`|(?<!\S)[\w.-]+/[\w./-]+")
_QD_NOT_SITES = re.compile(r"(?:southern\s+california|consolidated)\s+edison|edison\s+(?:international|electric|co\b|company)", re.I)
_QD_EVENT_AFTER = re.compile(r"\s*\)?\s*(?:(?:TDnet|company|press|earnings|results|trading|quarterly|annual|interim)\s+)?"
                             r"(?:release|announcement|earnings|results|filing|report|tanshin|call|presentation|update|notice)\b", re.I)

def quote_day_text(s):
    """A sentence or table cell of s holds a day (outside links and code) within 60 characters before or 40 after a word
    about a quote (_QD_WORDS; a news site when the sentence names a price, a close, a quote, a cap or a valuation), unless
    the day is next to an accession number or is the day of a release, results or a call."""
    if not isinstance(s, str) or not DAY_DATE.search(s): return False
    for seg in _G_SENT.split(s):
        for cell in seg.split("|"):
            if not DAY_DATE.search(cell): continue
            links = [m.span() for m in URL_RX.finditer(cell)]
            clean = _QD_NOT_SITES.sub(lambda m: " " * len(m.group(0)), _QD_CODE.sub(lambda m: " " * len(m.group(0)), _blank_links(cell)))
            ctx = [m.span() for m in _QD_WORDS.finditer(clean)]
            if _QD_NEWS_PRICE.search(clean): ctx += [m.span() for m in _QD_NEWS.finditer(clean)]
            ctx += [m.span() for m in URL_RX.finditer(cell) if names_market_host(m.group(0)) and _QUOTE_PATH.search(m.group(0))]
            if not ctx: continue
            for m in DAY_DATE.finditer(cell):
                a, b = m.start(), m.end()
                if any(x <= a < y for x, y in links) or not _day(m): continue
                if ACCESSION.search(cell, max(0, a - 60), min(len(cell), b + 40)) or _QD_EVENT_AFTER.match(cell, b): continue
                if any(c < b + 40 and d > a - 60 for c, d in ctx): return True
    return False

def partial_cut(s):
    """A "[withheld]" cut inside free text (not a cell or field that is only the marker)."""
    return isinstance(s, str) and WITHHELD in s and s.strip().lstrip("~").strip() != WITHHELD

# ------------------------------------------------ SEC filings: verbatim quotes
def _doc_file(url):
    return os.path.join(config.CACHE, "docs", hashlib.sha1(url.encode()).hexdigest() + ".gz")

@functools.lru_cache(maxsize=128)
def _sec_doc(url):
    """The text of a cached SEC document (tags dropped, entities decoded), squeezed for comparison; "" when the cache does not
    hold it. Only the SEC cache is read: nothing is fetched."""
    for u in dict.fromkeys((url, url.split("#")[0])):
        try:
            with gzip.open(_doc_file(u)) as fh: raw = fh.read().decode("utf-8", "replace")
        except (OSError, EOFError, ValueError):
            continue
        t = re.sub(r"(?is)<(script|style)\b.*?</\1\s*>", " ", raw)
        return _squeeze(_html.unescape(re.sub(r"<[^>]*>", " ", t)))
    return ""

_QUOTE_CHARS = str.maketrans({"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"', "\u2010": "-", "\u2011": "-", "\u2012": "-",
                              "\u2013": "-", "\u2014": "-", "\u2015": "-", "\u2212": "-", "\xa0": " ", "\u2009": " ", "\u202f": " "})

def _squeeze(t):
    return re.sub(r"\s+", "", t.translate(_QUOTE_CHARS)).lower()

_ELLIPSIS = re.compile(r"\s*(?:\[\s*(?:\.\.\.|…)\s*\]|\.\.\.+|…)\s*")

def verbatim_in_filing(text, url):
    """True when every fragment of text (split at ellipses) of 12 or more characters is in the cached SEC document at url
    (white space, case, curly quotes and dashes ignored)."""
    if not (isinstance(text, str) and isinstance(url, str) and SEC_URL.match(url)): return False
    doc = _sec_doc(url.strip())
    if not doc: return False
    frags = [_squeeze(f).strip("\"'") for f in _ELLIPSIS.split(text)]
    frags = [f for f in frags if len(f) >= 12]
    return bool(frags) and all(f in doc for f in frags)

# ------------------------------------------------ public sources of a market cap (structured fields)
# a label that names quotes a person read off a quote website, or the website itself: never public, whatever path it names
QUOTE_SRC = re.compile(r"user[\s_-]*supplied|quote[\s_-]*(?:site|page|website)|stock\s*quote|aggregator|data\s+vendor|" + SITE_NAMES +
                       r"|google\.com/finance|nasdaq\.com|\bft\.com|wsj\.com|cnbc|bloomberg|reuters|s&p\s*global\s*market|traders\.co\.jp|"
                       r"aj\s*bell|public\.com|\bsyfe\b|strefa\s+inwestor|cmc\s+markets|rupeezy|\bsaxo\b", re.I)

def _public_source(src):
    """A source the public copy may show a market cap from: an SEC filing, or a row of the PUBLIC
    research/market_data/quotes.csv marked typed (exactly "csv:research/market_data/quotes.csv (typed)"). Not public:
    a label that mentions user-supplied quotes or a quote website, a source naming private/, a price-history file
    (licensed), the public csv without the typed marker, any other csv path, or a path that climbs out with ".."."""
    if not isinstance(src, str) or QUOTE_SRC.search(src): return False
    return bool(SEC_URL.match(src)) or src == PUBLIC_TYPED

_primary = _public_source   # old name

# ------------------------------------------------ structured fields
# the keys of a record that hold its market cap (its label sits in the record's label keys, or in the dict's own source)
_CAP_NUM_KEYS = ("market_cap", "market_cap_usd", "market_cap_local", "fd_market_cap", "mcap")
_CAP_DICTS = set(_CAP_NUM_KEYS) | {"enterprise_value_usd", "enterprise_value"}
_CAP_SRC = ("market_cap_source", "market_source", "pxSource", "price_source")
# numbers of a company's market record that come from a price; kept only when the market cap's source is an SEC filing
MKT_NUM = ("market_cap", "mcap", "enterprise_value", "enterprise_value_usd", "ev", "ev_usd", "price", "close", "pe", "pe_ttm", "pe_forward",
           "backlog_to_market_cap", "dilution_at_current_price")
DERIVED = ("pe_needed_3x", "revenue_needed_3x_usd", "rev3_basis", "reverse", "market_cap_pct", "ev_revenue", "ev_ebitda",
           "ev_usd", "backlog_to_market_cap")
# the date of a market figure and the market numbers it dates
PX_DATES = ("pxDate", "price_date") + tuple(k for k in _QUOTE_DATES if k not in ("pxDate", "price_date"))
PX_VALUES = ("mcap", "ev", "adv", "market_cap", "market_cap_usd", "market_cap_local", "fd_market_cap", "enterprise_value", "enterprise_value_usd",
             "ev_usd", "adv_usd_30d", "price", "close")
# a record (a correction, a history entry) whose field names a market value
MKT_FIELD = re.compile(r"market_cap|enterprise_value|share_price|stock_price|price_target|valuation|exit_pe|market\s+multiple|"
                       r"(?:^|[._])(?:ev|pe|pe_ttm|pe_forward|close|mcap)(?:[._]|$)", re.I)
FIELD_KEYS = ("field", "path", "key")
FILING_TEXT = ("says", "say", "quote", "quotes", "prior_quote", "text", "excerpt", "snippet", "passage", "phrase", "t")
_HIST_VALUES = ("old", "new", "value", "was", "kept_date", "should_be")
_DATE_ONLY = re.compile(r"^\s*~?(?:(?:19|20)\d\d-[01]\d-[0-3]\d(?:T[\d:.]+Z?)?)?\s*$")

def _num(v):
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) and v > 0 else None

def _has_number(v):
    if isinstance(v, dict): return any(_has_number(v.get(x)) for x in ("value", "value_usd", "value_local"))
    return isinstance(v, (int, float)) and not isinstance(v, bool)

def _url_of(src):
    return src.get("url") if isinstance(src, dict) else src

def _src_of(o):
    for k in _CAP_SRC:
        if o.get(k): return o[k]
    return _url_of(o.get("source"))

def _market_field(o):
    return any(isinstance(o.get(k), str) and MKT_FIELD.search(o[k]) for k in FIELD_KEYS)

def _undate(d):
    """A cap dict that is not from a filing: its date and its source's date are the day of a quote."""
    if not isinstance(d, dict): return d
    d = dict(d)
    if isinstance(d.get("date"), str) and day_keys(d["date"]): d["date"] = None
    if isinstance(d.get("source"), dict) and isinstance(d["source"].get("date"), str) and day_keys(d["source"]["date"]):
        d["source"] = dict(d["source"], date=None)
    return d

def _no_fx_date(o):
    """o with the date of each FX rate nulled: in a record whose cap is withheld it is the day that cap was converted."""
    if isinstance(o, list): return [_no_fx_date(x) for x in o]
    if not isinstance(o, dict): return o
    return {k: ({**v, "date": None} if k in ("fx", "fx_rate") and isinstance(v, dict) and isinstance(v.get("date"), str) and day_keys(v["date"])
                else _no_fx_date(v)) for k, v in o.items()}

def _market_date_field(f):
    seg = [x for x in f.split(".") if x]
    if not seg: return False
    last, prev = seg[-1], (seg[-2] if len(seg) > 1 else "")
    return last in PX_DATES or last in ("market_cap_date", "cap_date", "price_date", "px_date", "ev_date") \
        or last in ("date", "as_of") and (prev in _CAP_DICTS or bool(MKT_FIELD.search(prev)))

def scrub_fields(o, nums=False):
    """(copy of o with its structured market fields withheld, whether a market value was withheld). Strings are not edited
    here. A market cap or EV not sourced from an SEC filing or the public typed quotes.csv row is nulled with the note
    CAP_WITHHELD, and so are the numbers computed from it, its date and its quote's dates; a correction or history record
    about a market field loses its numbers and its market dates."""
    if isinstance(o, list):
        r = [scrub_fields(x, nums) for x in o]
        return [x for x, _ in r], any(w for _, w in r)
    if nums and isinstance(o, (int, float)) and not isinstance(o, bool): return None, True
    if not isinstance(o, dict): return copy.deepcopy(o), False
    nums = nums or any(isinstance(o.get(k), str) and MKT_FIELD.search(o[k]) and not re.search(r"(?:^|[._])(?:exit_pe)(?:[._]|$)", o[k]) for k in FIELD_KEYS)
    out, hit = {}, False
    for k, v in o.items():
        if k in ("market_cap_usd", "enterprise_value_usd") and isinstance(v, dict) and not nums:
            src = _url_of(v.get("source"))
            if (v.get("value") is not None or v.get("note") == CAP_WITHHELD and "value" in v) and not _public_source(src):
                out[k] = dict(value=None, note=CAP_WITHHELD, **{x: v[x] for x in ("class",) if x in v and k == "market_cap_usd"}); hit = True
            else:
                out[k], _ = scrub_fields(v, nums)
                if not _public_source(src): out[k] = _undate(out[k])
            continue
        if k == "market_cap" and isinstance(v, dict) and not nums:
            vals = [x for x in ("value_usd", "value_local", "value") if v.get(x) is not None]
            src = _url_of(v.get("source"))
            if (vals or v.get("note") == CAP_WITHHELD) and not _public_source(src):
                m, _ = scrub_fields(v, nums)
                out[k] = _undate(dict(m, **{x: None for x in vals}, note=CAP_WITHHELD)); hit = True
            else:
                out[k], _ = scrub_fields(v, nums)
                if not _public_source(src): out[k] = _undate(out[k])
            continue
        out[k], w = scrub_fields(v, nums); hit = hit or (w and not nums)
    if "market_cap_usd" in o and not isinstance(o["market_cap_usd"], dict) and (o["market_cap_usd"] is not None or o.get("market_cap_source") == CAP_WITHHELD) \
            and not _public_source(o.get("market_cap_source")):
        out["market_cap_usd"] = None; hit = True
        for k in ("market_cap_date", "market_cap_method", "market_cap_checked"):
            if k in out: out[k] = None
        out["market_cap_source"] = CAP_WITHHELD
    # a company's market record (cap, EV, P/E, price) whose market cap is not from an SEC filing
    if any(k in o for k in ("market_cap_usd", "market_cap", "mcap") + _CAP_SRC) and not _public_source(_src_of(o)) \
            or isinstance(o.get("enterprise_value_usd"), (int, float)) and not isinstance(o.get("enterprise_value_usd"), bool) and not _public_source(_src_of(o)):
        for k in MKT_NUM:
            if isinstance(out.get(k), (int, float)) and not isinstance(out.get(k), bool): out[k] = None; hit = True
    if hit:     # values worked out from a withheld market cap go with it
        ev = out.get("enterprise_value_usd")
        if isinstance(ev, dict) and (ev.get("value") is not None or ev.get("note") == CAP_WITHHELD and "value" in ev):
            out["enterprise_value_usd"] = dict(value=None, note=CAP_WITHHELD)
        elif ev is not None and not isinstance(ev, dict): out["enterprise_value_usd"] = None
        for k in DERIVED:
            if k in out: out[k] = None
        comp = out.get("computed")
        if isinstance(comp, dict):
            out["computed"] = {k: (None if k in DERIVED else v) for k, v in comp.items()}
    # the date of a price or market cap goes with it: it stays only next to a market number the public copy keeps
    if any(isinstance(out.get(k), str) and out[k].strip() for k in PX_DATES) and (any(k in o for k in PX_VALUES) or o.get("withheld") == NOTE) \
            and not any(_has_number(out.get(k)) for k in PX_VALUES):
        for k in PX_DATES:
            if isinstance(out.get(k), str) and out[k].strip(): out[k] = None
    # a history entry about a market date: its old and new days go
    if isinstance(o.get("field"), str) and _market_date_field(o["field"]):
        out = {k: (None if k in _HIST_VALUES and isinstance(v, str) and day_keys(v) else v) for k, v in out.items()}
    if cap_withheld_here(out): out = _no_fx_date(out)
    return out, hit

def cap_withheld_here(d):
    """d (a structured copy) holds a cap the copy withholds."""
    return isinstance(d, dict) and (d.get("market_cap_source") == CAP_WITHHELD or any(
        isinstance(d.get(k), dict) and d[k].get("note") == CAP_WITHHELD for k in _CAP_DICTS))

# ------------------------------------------------ days
_MON = (r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|"
        r"Nov(?:ember)?|Dec(?:ember)?)\.?")
_DD, _MM = r"(?:3[01]|[12]\d|0?[1-9])", r"(?:1[0-2]|0?[1-9])"
_MONTHS = {m: i + 1 for i, m in enumerate(("jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"))}
DAY_DATE = re.compile(
    r"(?<![\d.])(?P<y1>(?:19|20)\d\d)[-/._](?P<m1>[01]?\d)[-/._](?P<d1>[0-3]?\d)(?![\d])"
    r"|(?<![\d.])(?P<y7>(?:19|20)\d\d)/(?P<m7>[01]\d)(?P<d7>[0-3]\d)(?!\d)"
    r"|(?<![\d.,])(?P<y2>(?:19|20)\d\d)(?P<m2>[01]\d)(?P<d2>[0-3]\d)(?![\d,])"
    r"|\b(?P<mn3>" + _MON + r")\s+(?P<d3>[0-3]?\d)(?:st|nd|rd|th)?\b(?:,?\s+(?P<y3>(?:19|20)\d\d)\b)?(?!\s*(?:%|[-–]\s*\d))"
    r"|(?<![\d.,$])(?P<d4>[0-3]?\d)(?:st|nd|rd|th)?\s+(?P<mn4>" + _MON + r")\b(?:,?\s+(?P<y4>(?:19|20)\d\d)\b)?"
    r"|(?<![\d/.])(?P<m5>1[0-2]|0?[1-9])/(?P<d5>3[01]|[12]\d|0?[1-9])/(?P<y5>(?:19|20)\d\d|\d\d)(?![\d/])"
    r"|(?P<y6>(?:19|20)\d\d)\s?年\s?(?P<m6>[01]?\d)\s?月\s?(?P<d6>[0-3]?\d)\s?日"
    # the forms the record guard (tests/test_quotes_private.py DAY) reads too: 14/03/2031 and 14/3/31 (day first when the
    # first number is above 12), 14.03.2031 and 14-03-2031 and 14.03.31 (day first), 14th of March 2031, 14-Mar-2031,
    # Mar 14-15, v.2031-03-14, and a month/day after "on" or "dated" ("a close on 3/14")
    r"|(?<![\w/.-])(?P<d8>" + _DD + r")/(?P<m8>" + _MM + r")/(?P<y8>(?:19|20)\d\d|\d\d)(?![\d/])"
    r"|(?<![\w/.-])(?P<d9>" + _DD + r")(?P<s9>[.-])(?P<m9>" + _MM + r")(?P=s9)(?P<y9>(?:19|20)\d\d)(?![\d.-]\d|\d)"
    r"|(?<![\w/.-])(?P<d10>" + _DD + r")\.(?P<m10>" + _MM + r")\.(?P<y10>\d\d)(?![\d.]\d|\d)"
    r"|(?<![\w.,])(?P<d11>[0-3]?\d)(?:st|nd|rd|th)?(?: of)?[ -](?P<mn11>" + _MON + r")(?![A-Za-z])(?:\.?,?[ -](?P<y11>(?:19|20)\d\d)(?!\d))?"
    r"|(?<!\w)(?P<mn14>" + _MON + r") (?P<d14>[0-3]?\d)(?:st|nd|rd|th)?(?![\d,.]\d|\d)(?:,? (?P<y14>(?:19|20)\d\d)(?!\d))?"
    r"|(?<![\d-])(?P<y15>(?:19|20)\d\d)-(?P<m15>[01]\d)-(?P<d15>[0-3]\d)(?!\d)"
    r"|(?<=\bon )(?P<m12>" + _MM + r")/(?P<d12>" + _DD + r")(?![\d/])|(?<=\bdated )(?P<m13>" + _MM + r")/(?P<d13>" + _DD + r")(?![\d/])", re.I)

def _day(m):
    g = m.groupdict()
    for i in ("1", "7", "2", "6", "5", "4", "3", "8", "9", "10", "11", "14", "15", "12", "13"):
        if g.get("d" + i) is None: continue
        y = g.get("y" + i)
        mo = g.get("m" + i) or g.get("mn" + i)
        try:
            mo = int(mo) if mo.isdigit() else _MONTHS[mo[:3].lower()]
            d = int(g["d" + i])
            y = (int(y) + (2000 if len(y) == 2 else 0)) if y else None
        except (KeyError, ValueError, AttributeError):
            return None
        return (y, mo, d) if 1 <= mo <= 12 and 1 <= d <= 31 else None
    return None

def day_keys(s):
    """The days (year or None, month, day) a string gives, links included."""
    if not isinstance(s, str): return []
    return [k for k in (_day(m) for m in DAY_DATE.finditer(s)) if k]

def _same_day(k, held):
    y, m, d = k
    return any(m == m2 and d == d2 and (y is None or y2 is None or y == y2) for y2, m2, d2 in held)

# ------------------------------------------------ figures
_SCALE = {"k": 1e3, "thousand": 1e3, "m": 1e6, "mn": 1e6, "mm": 1e6, "million": 1e6, "b": 1e9, "bn": 1e9, "billion": 1e9,
          "t": 1e12, "tn": 1e12, "trillion": 1e12, "cr": 1e7, "crore": 1e7, "lakh": 1e5, "亿": 1e8, "亿元": 1e8, "万": 1e4, "万元": 1e4}
_CODES = r"USD|EUR|GBP|GBX|JPY|CNY|RMB|KRW|AUD|CAD|CHF|SEK|NOK|DKK|PLN|INR|TWD|HKD|SGD|ZAR|BRL|MXN|NTD|CZK|HUF|ILS|THB|MYR|IDR|PHP|VND|TRY"
_FIG = re.compile(r"(?P<cur>(?:US\$|A\$|C\$|HK\$|NT\$|S\$|R\$|\$|€|£|¥|₩|₹|Rs\.?|\b(?:" + _CODES + r"))\s?~?)?"
                  r"(?:(?<=[$€£¥₩₹.~\s(])|(?<=" + r")|(?<=".join(_CODES.split("|")) + r")|^|(?<=[(\[:=/x×@*,;])|(?<![\w.,:\-]))"
                  r"(?<![\w.,/-]\d)(?<!\d[.,])"
                  r"(?P<n>\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)"
                  r"(?:(?P<pence>p)(?![A-Za-z])|\s?(?P<sc>bn|billion|mn|million|mm|m|b|k|thousand|tn|trillion|cr|crore|lakh|亿元|亿|万元|万)(?![A-Za-z]))?"
                  r"(?P<pct>\s?%)?(?(sc)|(?(pence)|(?(pct)|(?![A-Za-z]))))", re.I)
_NOT_VALUE_AFTER = re.compile(r"\s*(?:shares?|sh\b|ADSs?|units?|employees|people|staff|MW|GW|kW|MWh|GWh|tons?|tonnes?|t\b|kt\b|kg|lbs?|"
                              r"wafers?|sites?|plants?|customers?|orders?|days?|weeks?|months?|years?|hours?|%|x\b|×|times)", re.I)

def _sig(n):
    ip, _, fp = n.partition(".")
    return len((ip + fp).lstrip("0")) if fp else len(ip.lstrip("0").rstrip("0"))

def _ulp(n):
    ip, _, fp = n.partition(".")
    if fp: return 10.0 ** -len(fp)
    z = len(ip) - len(ip.rstrip("0"))
    return 10.0 ** z if ip.strip("0") else 1.0

def _blank_links(s):
    return URL_RX.sub(lambda m: " " * len(m.group(0)), s)

_PRICE_WORD_BEFORE = re.compile(r"(?:[x×*@=/≈]|\bat|\bprice[sd]?|\bclos(?:e|ed|ing)|\bcap|\bvalued?|\bEV|\btarget|\bquot(?:e|ed))\s*(?:of\s+)?~?\s*$", re.I)

def _fig_iter(s):
    """(values [(value, tolerance, half unit)], start, end, currency, scale, pence, text, start of the number) for each figure
    of s with three or more digits after its leading zeros and a precision of 0.5% or better, as the record guard in
    tests/test_quotes_private.py reads figures ("100k", "1,000", "12.5"; links, dates, accessions, years and percentages
    left out). tolerance: one unit of the last significant digit ("100" counts in hundreds); half unit: half of the last
    written digit ("100": 0.5)."""
    if not isinstance(s, str) or not re.search(r"\d", s): return
    t = _blank_links(s)
    # an accession number's filer part (its first ten digits) is read as a figure, as the record guard reads it; the rest
    # of it is not
    t = ACCESSION.sub(lambda m: m.group(0)[:10] + " " * (len(m.group(0)) - 10), t)
    t = DAY_DATE.sub(lambda m: " " * len(m.group(0)), t)
    for m in _FIG.finditer(t):
        if m.group("pct"): continue
        n = m.group("n").replace(",", "")
        if len(n.replace(".", "").lstrip("0")) < 3 or float(n) <= 0: continue
        if 0.5 * 10.0 ** -(len(n.split(".")[1]) if "." in n else 0) > 0.005 * float(n): continue
        cur, sc, pence = m.group("cur"), (m.group("sc") or "").lower(), m.group("pence")
        if not cur and not sc and not pence and "." not in n and len(n) == 4 and 1900 <= int(n) <= 2100: continue     # a year
        v, u = float(n), _ulp(n)
        h = 0.5 * 10.0 ** -(len(n.split(".")[1]) if "." in n else 0)       # half of the last written digit
        if pence: vals = [(v, u, h), (v / 100, u / 100, h / 100)]
        elif sc: vals = [(v * _SCALE[sc], u * _SCALE[sc], h * _SCALE[sc])]
        else: vals = [(v, u, h)] + [(v * f, u * f, h * f, True) for f in (1e3, 1e6, 1e9)]     # True: a reading in another scale
        yield vals, m.start(), m.end(), cur, sc, pence, t, m.start("n")

def figures(s, value_like=False, price_like=False, significant=False):
    """[(value, tolerance)] for each figure in s with three or more significant digits (links, dates, accessions, years and
    percentages left out). A bare figure is read at its own scale and, with four or more significant digits, also in
    thousands, millions and billions; 亿/万/Cr/lakh and pence are read as such. value_like: only figures with a currency, a
    scale, or a price word, operator or "at" right before them, and not a count (shares, units, days). price_like: only
    figures with a currency and no scale, or in pence."""
    out = []
    for vals, a, b, cur, sc, pence, t, na in _fig_iter(s):
        if significant and _sig(re.match(r"[\d,.]*\d", t[na:]).group(0).replace(",", "")) < 3: continue
        if price_like and not (cur and not sc or pence): continue
        if value_like:
            if not (cur or sc or pence) and not _PRICE_WORD_BEFORE.search(t[max(0, a - 30):a]): continue
            if not cur and _NOT_VALUE_AFTER.match(t, b): continue
        out += vals
    return out

_LABEL_GAP = re.compile(r"^\s*(?:\([^()]{0,30}\)\s*)?(?:[:=≈~]\s*)?(?:(?:of|is|was|at|to|from|about|around|approx\.?|approximately|roughly|near|nearly|"
                        r"stood\s+at|reached|implied|implies|of\s+about|was\s+about|is\s+about|currently|now|only|just|some|over|under|below|above|"
                        r"US|USD|EUR|JPY|CNY|RMB|GBP)\s+)*[~≈]?\s*$", re.I)

# the words of a sentence about a market value or a quote: every figure of such a sentence in a withheld unit is a withheld
# value of its record (as the record guard in tests/test_quotes_private.py reads them)
_TARGET_WORDS = re.compile(r"\bclos(?:e|es|ed|ing)\b|\bprices?\b|\bpriced\b|\bquot(?:e|es|ed)\b|snapshot|last\s+updated|trailing\s+returns?|"
                           r"52[- ]week|intraday|\bper\s+share\b|\btrad(?:ed|es|ing)\s+(?:at|near|around)\b|\bvaluations?\b|收盘|收盤|股价|股價|市值|"
                           r"\bcaps?\b|enterprise[\s_-]*values?|\bmarket\s+value|(?-i:(?<![A-Za-z])EV(?![A-Za-z]))|aggregator|data\s+vendor|"
                           r"snippet|search[- ]engine|quote\s+(?:page|site)|stock\s+page|"
                           # cap words and the quote, news and data sites a sentence about a quote names
                           r"market[\s_-]*cap(?:itali[sz]ation)?s?|mkt\.?\s*caps?|(?<![A-Za-z])m-?caps?(?![A-Za-z])|mcap|"
                           r"\b(?:sourced|unsourced|quoted|implied|current|float|stated|reported|total)\s+caps?\b|^\W*caps?\b|\(caps?\b|"
                           r"\b(?:small|mid|large|micro|nano|mega)[- ]?caps?\b|"
                           r"stock\s*analysis|stocknear|yahoo|finviz|google\s*finance|marketwatch|investing\.com|macrotrends|zacks|morningstar|"
                           r"seeking\s*alpha|tradingview|marketscreener|companiesmarketcap|macroaxis|marketbeat|tipranks|gurufocus|barchart|benzinga|"
                           r"stockopedia|simply\s*wall|koyfin|tickertape|screener|tijori|goodinfo|kabutan|kabuyoho|\bmonex\b|uanalyze|aj\s*bell|"
                           r"\bsyfe\b|cmc\s+markets|motley\s*fool|fool\.com|heygotrade|\bsaxo\b|\bedison\b|\bsina\b|quiver|\bpocket\b|pocket\.tw|"
                           r"win\s*invest|\banue\b|cnyes|lixinger|xueqiu|10jqka|同花顺|fox\s*business|moneydj|wantgoo|cmoney|bloomberg|reuters|refinitiv|"
                           r"factset|capital\s*iq|(?:web|search)[- ](?:search\s+)?(?:snippet|summary|result)|IR\s+stock", re.I)
_G_SENT = re.compile(r"(?<=[.!?])\s+|\n")

def market_sentence(s):
    """A sentence about a market value or a quote (market or quote words, a cap word, a quote, news or data site): every
    figure of such a sentence in a withheld string is a withheld value of its record."""
    return isinstance(s, str) and bool(_TARGET_WORDS.search(s) or market_words(s) or names_market_host(s))

def target_figures(s, all_figures=False, keep=""):
    """The figures a withheld string withholds in its record: every figure of each of its sentences about a market value or a
    quote (all of them with all_figures: a cap's own text). keep: the public text that replaces s; a figure written in it
    the same way is not withheld."""
    if not isinstance(s, str): return []
    out = []
    for c in _G_SENT.split(s):
        if c and (all_figures or market_sentence(c)):
            for vals, a, b, cur, sc, pence, t, na in _fig_iter(c):
                if keep and c[na:b] in keep: continue
                out += vals
    return out

_SHORT_FIG = re.compile(r"(?P<cur>US\$|A\$|C\$|HK\$|NT\$|S\$|R\$|\$|€|£|¥|₩|₹|\b(?:" + _CODES + r"))\s?~?(?<![\d.,])(?P<n>\d+(?:\.\d+)?)\s?"
                        r"(?P<sc>bn|billion|mn|million|mm|m|b|tn|trillion)(?![A-Za-z])"
                        r"|(?<![\w.,$€£¥/-])(?P<xn>\d+(?:\.\d+)?)\s?[x×](?![A-Za-z\d])", re.I)

def short_figures(s):
    """[(kind, value, half unit)] of the figures with fewer than three digits that _fig_iter leaves out but a market sentence
    still gives: a currency amount at a scale ("$4.2bn", kind "$") and a multiple ("72x", kind "x")."""
    if not isinstance(s, str) or not re.search(r"\d", s): return []
    t = DAY_DATE.sub(lambda m: " " * len(m.group(0)), _blank_links(s))
    out = []
    for m in _SHORT_FIG.finditer(t):
        n = m.group("n") or m.group("xn")
        if len(n.replace(".", "").lstrip("0")) >= 3 or float(n) <= 0: continue
        h = 0.5 * 10.0 ** -(len(n.split(".")[1]) if "." in n else 0)
        if m.group("n"):
            f = _SCALE[m.group("sc").lower()]
            out.append(("$", float(n) * f, h * f))
        else: out.append(("x", float(n), h))
    return out

def short_result_figures(s):
    """short_figures right after "=" or "≈" (the result of a sum: "= 72x")."""
    if not isinstance(s, str) or not re.search(r"[=≈]", s): return []
    out = []
    for m in re.finditer(r"[=≈]\s*(?:about\s+|~)?(\S+(?:\s?(?:bn|billion|mn|million|m|b|tn|trillion|x|×)\b)?)", s):
        out += short_figures(m.group(1))
    return out

def short_target_figures(s, all_figures=False):
    """short_figures of each sentence of s about a market value or a quote (all of them with all_figures)."""
    if not isinstance(s, str): return []
    return [x for c in _G_SENT.split(s) if c and (all_figures or market_sentence(c)) for x in short_figures(c)]

_ARITH = re.compile(r"\s[=≈×x*/]\s|\d\s?[×*]\s?\d|=\s?~?\$?\d")

def market_figures(s):
    """The values a market text labels: a figure right after a market word (VOCAB), past only connecting words ("market cap
    about $X", "close JPY X", "P/E at EUR X", "analyst estimate EUR X"), or right before one ("$X market cap")."""
    t = _PLACEHOLDER_TEXT.sub(lambda m: " " * len(m.group(0)), s) if isinstance(s, str) else ""
    spans = [(m.start(), m.end()) for m in VOCAB.finditer(t)]
    if not spans: return []
    if _ARITH.search(_blank_links(t)):
        return figures(t)               # a market sentence that does arithmetic ("cap = shares x price"): every figure in it
    out = []
    for vals, a, b, cur, sc, pence, tt, na in _fig_iter(t):
        if any(st <= na < e or e <= a and a - e <= 40 and _LABEL_GAP.match(t[e:a]) for st, e in spans) \
                or any(b <= st and st - b <= 4 and re.fullmatch(r"\s*(?:\+|\))?\s*", t[b:st]) for st, e in spans) \
                or cur and not sc or pence:          # a share price in a market sentence
            out += vals
    return out

_PERIOD_WORD = re.compile(r"net\s+debt|net\s+cash|\bcash\b|\bdebt\b|borrowings|leases|backlog|order\s*book|receivables|inventor\w*|revenue|"
                          r"\bsales\b|period|quarter|\bFY\b|fiscal|year[- ]end|balance\s+sheet|\bH[12]\b|\bQ[1-4]\b|results|reported|filed|filing", re.I)

def market_days(s):
    """The days a market text gives for its market values: within 60 characters of a market word (VOCAB), links included,
    unless a balance or period word stands between them ("EV ... net debt at <period end>")."""
    t = _PLACEHOLDER_TEXT.sub(lambda m: " " * len(m.group(0)), s) if isinstance(s, str) else ""
    spans = [(m.start(), m.end()) for m in VOCAB.finditer(t)]
    out = []
    for m in DAY_DATE.finditer(t):
        k = _day(m)
        if not k: continue
        a, b = m.start(), m.end()
        if any(e <= a and a - e <= 60 and not _PERIOD_WORD.search(t[e:a]) or st >= b and st - b <= 60 and not _PERIOD_WORD.search(t[b:st])
               or st < b and a < e for st, e in spans):
            out.append(k)
    return out

def _result_figures(s):
    """Price-like figures and the figures right after "=" or "≈" (the result of a sum)."""
    out = []
    for vals, a, b, cur, sc, pence, t, na in _fig_iter(s):
        if cur and not sc or pence or re.search(r"[=≈]\s*(?:about\s+|~)?\S{0,4}$", t[max(0, a - 12):a]): out += vals
    return out

class _Values:
    """Numbers, each with the precision it was written at (half of its last written digit; 0 for a structured number),
    matched at the wider precision of the two figures (as the record guard in tests/test_quotes_private.py matches them)."""
    def __init__(self, vals=()):
        self.v, self.maxt, self.half, self.hard, self.exact = [], 0.0, {}, set(), []
        self.short = set()          # (kind, value, half unit) of short figures (short_figures) of withheld market sentences
        self.add(vals)
    def add_short(self, vals):
        self.short.update(vals or ())
    def hit_short(self, s):
        """s gives a short figure (a two-digit amount at a scale, a multiple) of a withheld market sentence, at the precision
        of either."""
        if not self.short: return False
        for k, v, h in short_figures(s):
            for k2, x, t in self.short:
                if k == k2 and abs(x - v) <= max(h, t) * 1.001 + 1e-9 * abs(v) and not (self.exact and self._stated((x, t))): return True
        return False
    def add(self, vals, hard=False):
        """hard: values a filing does not excuse (every figure of a market sentence, a market number); the others (filing
        and model inputs of a withheld valuation, price-like figures of a quote page) a filing that states them does."""
        new = []
        for x in vals or ():
            if isinstance(x, bool) or not (x[0] if isinstance(x, tuple) else x): continue
            if isinstance(x, tuple) and len(x) > 3 and x[3]: continue      # a bare figure read in another scale: checked, not held
            if isinstance(x, tuple):
                h = float(x[2]) if len(x) > 2 else float(x[1])
                e = (float(x[0]), h); new.append(e)
                self.half[e] = h
            else: new.append((float(x), 0.0)); self.half[(float(x), 0.0)] = 0.0
        if new:
            self.v = sorted(set(self.v) | set(new))
            self.maxt = max(t for _, t in self.v)
            if hard: self.hard.update(new)
    def _stated(self, e):
        x, t = e
        h = self.half.get(e, 0.0)
        for f in ((1.0, 1e3, 1e6) if h and x / h >= 2e4 else (1.0,)):
            c, tol = x * f, h * f * 1.001
            i = bisect.bisect_left(self.exact, c - tol - 1e-9 * abs(c) - 1e-12)
            if i < len(self.exact) and self.exact[i] <= c + tol + 1e-9 * abs(c) + 1e-12: return True
        return False
    def remove(self, exact):
        """Set the public structured numbers (exact): a value one of them states is no withheld value while they stand, at
        the value's own written precision, in its own scale or (for a figure precise to 1/20000) in thousands or millions
        (as the record guard in tests/test_quotes_private.py reads a figure the public record already gives)."""
        self.exact = sorted({float(n) for n in exact or ()})
    def has(self, v, tol, hard=False):
        """A value within the precision of either figure (the wider one) of v (hard: a hard value)."""
        if not self.v or hard and not self.hard: return False
        eps = abs(v) * 1e-9 + 1e-9
        i = bisect.bisect_left(self.v, (v - max(tol, self.maxt) - eps, -1.0))
        while i < len(self.v) and self.v[i][0] <= v + max(tol, self.maxt) + eps:
            x, t = self.v[i]
            if abs(x - v) <= max(tol, t) * 1.001 + eps and (not hard or (x, t) in self.hard) \
                    and not (self.exact and self._stated((x, t))): return True
            i += 1
        return False
    def hit(self, s):
        return any(self.has(v, h) for v, u, h, *_ in figures(s))
    def __bool__(self): return bool(self.v or self.short)

def _numbers(o):
    """Every number in o (bools left out)."""
    if isinstance(o, bool): return []
    if isinstance(o, (int, float)): return [o] if o else []
    if isinstance(o, dict): return [x for v in o.values() for x in _numbers(v)]
    if isinstance(o, list): return [x for v in o for x in _numbers(v)]
    return []

def _strings(o):
    if isinstance(o, str): return [o]
    if isinstance(o, dict): return [x for v in o.values() for x in _strings(v)]
    if isinstance(o, list): return [x for v in o for x in _strings(v)]
    return []

# ------------------------------------------------ withheld caps of named companies
_ID_KEYS = ("ticker", "tickers", "listing", "symbol", "name", "company")
_LEGAL = re.compile(r"[\s,]+(?:inc|incorporated|corp|corporation|co|company|ltd|limited|plc|llc|lp|n\.?v|s\.?a|s\.?p\.?a|ag|se|asa|ab|oyj|"
                    r"gmbh|kgaa|k\.?k|co\.,?\s*ltd|holdings?|group)\.?\s*$", re.I)
_RECORD_ID = ("name", "ticker", "company", "cik", "id", "file", "symbol")
_WRAP_KEYS = ("input", "evaluation", "review")

def _own_id(o):
    return isinstance(o, dict) and any(isinstance(o.get(k), (str, int)) and not isinstance(o.get(k), bool) and str(o.get(k)).strip()
                                       for k in _RECORD_ID)

def _wrapper(o):
    """A company evaluation held as {"input": {...}, "evaluation": {...}, "review": {...}}: one record."""
    return isinstance(o, dict) and not _own_id(o) and "evaluation" in o and ("review" in o or "input" in o) \
        and any(_own_id(o.get(k)) for k in _WRAP_KEYS)

def _is_record(o):
    return _own_id(o) or _wrapper(o)

def _ids(o):
    """(tickers, name stems) a record names itself by (an evaluation wrapper: those of its input and evaluation)."""
    tk, nm = set(), set()
    if _wrapper(o):
        for k in ("input", "evaluation"):
            if isinstance(o.get(k), dict):
                a, b = _ids(o[k]); tk |= a; nm |= b
        return tk, nm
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
    """[(value, tickers, name stems)] for each market cap in obj that a public copy withholds: one tagged licensed, or one
    whose label is not an SEC filing or the public typed quotes.csv row. The names are the record's own, else those of the
    nearest record above it that has some."""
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
            vals, src = [_num(v.get(x)) for x in ("value", "value_usd", "value_local")], _url_of(v.get("source"))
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

def quote_caps():
    """[(market cap, {ticker}, set())] for each licensed row of the quotes.csv files (the private one: quote-site caps).
    [] when there is none."""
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

def _market_dates_withheld(full, pub):
    """The days of a record's structured market dates (its cap, EV or price date) that the public copy withholds."""
    out = set()
    if not (isinstance(full, dict) and isinstance(pub, dict)): return out
    for k in PX_DATES + ("market_cap_date",):
        if isinstance(full.get(k), str) and pub.get(k) is None: out.update(d for d in day_keys(full[k]) if d[2] is not None)
    fm, pm = full.get("market"), pub.get("market")
    for k in ("market_cap_usd", "enterprise_value_usd", "market_cap"):
        for src, tgt in ((full.get(k), pub.get(k)), (fm.get(k) if isinstance(fm, dict) else None, pm.get(k) if isinstance(pm, dict) else None)):
            if isinstance(src, dict) and isinstance(src.get("date"), str) and src.get("value") is not None \
                    and (not isinstance(tgt, dict) or tgt.get("date") is None):
                out.update(d for d in day_keys(src["date"]) if d[2] is not None)
    return out

# ------------------------------------------------ the private market days of each company, across files
# A company's market data has days: the day of its cap, EV or price, and the day a quote of it gives. Its private twins keep
# them; no tracked text that names the company may give one back as a market day (in a market field, or next to a price or
# quote word), in that file or any other (as the market-day guard in tests/test_quotes_private.py reads them). The days are
# read from the private twins only (the full copies, which no public copy changes), so the public copy stays a fixed point.
_MD_DATE_KEYS = ("pxdate", "price_date", "market_cap_date", "mcap_date", "ev_date", "enterprise_value_date", "fd_market_cap_date")
_MD_CAP_KEYS = ("market_cap", "market_cap_usd", "market_cap_local", "fd_market_cap", "mcap", "enterprise_value", "enterprise_value_usd")
_MD_SKIP = ("url", "ticker", "cik", "accession", "source_url", "doc_url")
_MD_QUOTE_KEYS = ("says", "quote", "text", "excerpt", "snippet", "passage", "phrase", "t")
# a key of a company's market data (not "evaluation", "disclosed" or a filing's "quote")
MARKET_KEY = re.compile(r"^market$|^market_|_market$|market_?cap|mcap|^mkt|(?:^|_)valuation|(?:^|_)(?:share_|stock_)?prices?(?:_|$)|^px|"
                        r"(?:^|_)close(?:_|$)|enterprise_value|^ev(?:_|$)|cap_(?:date|note|basis|method)|screen_rank|(?:^|_)returns?$", re.I)
_MD_CAP_TEXT = ("market_cap_method", "market_cap_note", "market_cap_basis", "cap_note", "mcap_note", "market_note", "method", "basis")
_PRICE_NAMES = (r"stock\s*analysis|stocknear|yahoo|finviz|google\s*finance|marketwatch|investing\.com|macrotrends|zacks|morningstar|"
                r"seeking\s*alpha|tradingview|marketscreener|companiesmarketcap|macroaxis|marketbeat|tipranks|gurufocus|barchart|benzinga|"
                r"stockopedia|simply\s*wall|koyfin|tickertape|screener|tijori|goodinfo|kabutan|kabuyoho|\bmonex\b|uanalyze|aj\s*bell|"
                r"\bsyfe\b|cmc\s+markets|motley\s*fool|fool\.com|heygotrade|\bsaxo\b|\bedison\b|\bsina\b|quiver|\bpocket\b|pocket\.tw|"
                r"win\s*invest|\banue\b|cnyes|lixinger|xueqiu|10jqka|同花顺|fox\s*business|moneydj|wantgoo|cmoney|bloomberg|reuters|refinitiv|factset|"
                r"capital\s*iq|aggregator|data\s+vendor|(?:web|search)[- ](?:search\s+)?(?:snippet|summary|result)|search[- ]engine|"
                r"quote\s+(?:page|site)|stock\s+page|IR\s+stock")
# a word about a price or a quote: a close, a price, a quote or snapshot, a valuation, a quote site (the guard's QUOTE_WORDS)
_PRICE_WORDS = re.compile(r"\bclos(?:e|es|ed|ing)\b|\bprices?\b|\bpriced\b|\bquot(?:e|es|ed)\b|snapshot|last\s+updated|trailing\s+returns?|"
                          r"52[- ]week|intraday|\bper\s+share\b|\btrad(?:ed|es|ing)\s+(?:at|near|around)\b|\bvaluation\b|"
                          r"收盘|收盤|股价|股價|市值|" + _PRICE_NAMES, re.I)

def _md_key(k):
    """k is a key of market data: a market date, a cap, a cap's text, or a market field."""
    return isinstance(k, str) and (k.lower() in _MD_DATE_KEYS or k.lower() in _MD_CAP_KEYS or k in _MD_CAP_TEXT or bool(MARKET_KEY.search(k)))

def _day_ids(rec):
    """(tickers, lower-case name stems) a record names its company by, as the market-day guard reads them."""
    tk, nm = set(), set()
    if _wrapper(rec):
        for k in ("input", "evaluation"):
            if isinstance(rec.get(k), dict):
                a, b = _day_ids(rec[k]); tk |= a; nm |= b
        return tk, nm
    for k in ("ticker", "symbol", "equity_ticker"):
        v = rec.get(k)
        if isinstance(v, str) and re.fullmatch(r"[A-Z][A-Z0-9.\-]{1,9}", v.split(":")[-1].strip()): tk.add(v.split(":")[-1].strip())
    for k in ("name", "company"):
        v = rec.get(k)
        if isinstance(v, str):
            s = re.split(r"\s*[(/,]|\s+(?:Inc|Corp|Corporation|Ltd|Limited|plc|Co|Holdings?|Group|AG|SE|SA|NV|N\.V\.)\b", v)[0].strip(" .")
            if len(s) >= 4: nm.add(s.lower())
    return tk, nm

def _from_filing_dict(o):
    return bool(o.get("accession")) or any(isinstance(o.get(k), str) and _GUARD_SEC_FULL.fullmatch(o[k].strip())
                                           for k in ("url", "source_url", "doc_url", "source"))

_GUARD_SEC_FULL = re.compile(r"https?://(?:www\.|efts\.|data\.)?sec\.gov/\S*")

def _md_public_label(src):
    if isinstance(src, dict): src = src.get("url")
    return isinstance(src, str) and (bool(_GUARD_SEC_FULL.fullmatch(src)) or src == PUBLIC_TYPED)

def quote_word_days(s, words=None):
    """The days (year or None, month, day) of s, sentence by sentence and cell by cell, that sit within 60 characters before or
    40 after a word about a quote (_QD_WORDS; with words, those too; a news site when the sentence names a price), outside
    links and code, not next to an accession number and not the day of a release, results or a call."""
    out = []
    if not isinstance(s, str) or not DAY_DATE.search(s): return out
    for seg in _G_SENT.split(s):
        for cell in re.split(r"\s*\|\s*", seg):
            if not DAY_DATE.search(cell): continue
            links = [m.span() for m in URL_RX.finditer(cell)]
            clean = _QD_NOT_SITES.sub(lambda m: " " * len(m.group(0)), _QD_CODE.sub(lambda m: " " * len(m.group(0)), _blank_links(cell)))
            ctx = [m.span() for m in _QD_WORDS.finditer(clean)]
            if words is not None: ctx += [m.span() for m in words.finditer(clean)]
            if _QD_NEWS_PRICE.search(clean): ctx += [m.span() for m in _QD_NEWS.finditer(clean)]
            ctx += [m.span() for m in URL_RX.finditer(cell) if names_market_host(m.group(0)) and _QUOTE_PATH.search(m.group(0))]
            if not ctx: continue
            for m in DAY_DATE.finditer(cell):
                a, b = m.start(), m.end()
                k = _day(m)
                if not k or any(x <= a < y for x, y in links): continue
                if ACCESSION.search(cell, max(0, a - 60), min(len(cell), b + 40)) or _QD_EVENT_AFTER.match(cell, b): continue
                if any(c < b + 40 and d > a - 60 for c, d in ctx): out.append(k)
    return out

_DIGIT = re.compile(r"\d")

def record_market_days(rec, memo=None):
    """The days of a company record's own market data in its full copy: its market dates (a cap, EV or price date; a cap's own
    date when the cap is not from a filing), the days next to a price or quote word in the text of its market fields, and the
    days next to a word about a quote in its other text. memo: a dict that keeps the days of each text across calls."""
    out = set()
    memo = {} if memo is None else memo
    def walk(o, cap):
        if isinstance(o, dict):
            for k, v in o.items():
                lk = k.lower() if isinstance(k, str) else ""
                if lk in _MD_DATE_KEYS:
                    if isinstance(v, str): out.update(day_keys(v))
                    continue
                if lk in _MD_CAP_KEYS and isinstance(v, dict) and isinstance(v.get("date"), str) and not _md_public_label(v.get("source")):
                    out.update(day_keys(v["date"]))
                if k in _MD_SKIP: continue
                walk(v, cap or bool(lk) and (lk in _MD_CAP_KEYS or k in _MD_CAP_TEXT or bool(MARKET_KEY.search(k))))
        elif isinstance(o, list):
            for v in o: walk(v, cap)
        elif isinstance(o, str) and _DIGIT.search(o):
            key = (o, cap)
            if key not in memo: memo[key] = tuple(quote_word_days(o, _PRICE_WORDS if cap else None)) if DAY_DATE.search(o) else ()
            out.update(memo[key])
    walk(rec, False)
    return {d for d in out if d[2] is not None}

class _MarketDays:
    """[(day, tickers, name stems)] of the company records of the private twins, looked up by the names a text gives."""
    def __init__(self, rows):
        self.by_tk, self.by_nm = {}, {}
        for d, tk, nm in rows:
            for t in tk: self.by_tk.setdefault(t, set()).add(d)
            for n in nm: self.by_nm.setdefault(n, set()).add(d)
        self.tk_rx = re.compile(r"(?<![A-Za-z0-9])(?:" + "|".join(sorted(map(re.escape, self.by_tk), key=len, reverse=True)) + r")(?![A-Za-z0-9])") \
            if self.by_tk else None
        self.nm_rx = re.compile("|".join(sorted(map(re.escape, self.by_nm), key=len, reverse=True))) if self.by_nm else None
    def __bool__(self): return bool(self.by_tk or self.by_nm)
    def names(self, s):
        return ({m.group(0) for m in self.tk_rx.finditer(s)} if self.tk_rx else set(),
                {m.group(0) for m in self.nm_rx.finditer(s.lower())} if self.nm_rx else set())
    def days(self, tk, nm):
        out = set()
        for t in tk: out |= self.by_tk.get(t, set())
        for n in nm: out |= self.by_nm.get(n, set())
        return out
    def hit(self, s, tk=(), nm=(), market=False):
        """s (with the company names tk, nm of its record) gives a private market day of a company it names: any day outside
        its links when it is market text (market), else a day next to a price or quote word."""
        if not self or not isinstance(s, str) or not DAY_DATE.search(s): return False
        a, b = self.names(s)
        held = self.days(set(tk) | a, set(nm) | b)
        if not held: return False
        days = day_keys(_blank_links(s)) if market else quote_word_days(s, _PRICE_WORDS)
        return any(d[2] is not None and _same_day(d, held) for d in days)

def _twin_files(base):
    """(path, size, time) of each JSON private twin under base/research, base/sectors and base/data."""
    out = []
    for sub in ("research", "sectors", "data"):
        for dp, _, fs in os.walk(os.path.join(base, sub)):
            for f in fs:
                if f.endswith((".json", ".json.gz")):
                    p = os.path.join(dp, f)
                    try:
                        st = os.stat(p); out.append((p, st.st_size, st.st_mtime_ns))
                    except OSError:
                        pass
    return sorted(out)

def file_market_days(path):
    """[(day, tickers, name stems)] of the company records of one private twin."""
    try:
        raw = gzip.decompress(open(path, "rb").read()) if path.endswith(".gz") else open(path, "rb").read()
        data = json.loads(raw.decode("utf-8", errors="replace"))
    except (OSError, ValueError):
        return []
    rows, memo = [], {}
    def walk(o):
        if isinstance(o, dict):
            if _is_record(o):
                tk, nm = _day_ids(o)
                if tk or nm:
                    for d in record_market_days(o, memo): rows.append((d, frozenset(tk), frozenset(nm)))
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(data)
    return rows

def company_market_days(root=None):
    """The _MarketDays of every company record in the private twins under private/research, private/sectors and private/data."""
    base = config.private_dir(create=False) if root is None else root
    return _MarketDays([r for p, _, _ in _twin_files(base) for r in file_market_days(p)])

_MD_CACHE = {"files": {}}

def _market_days_cached():
    """company_market_days(), each twin read again only when it changes (its path, size or time)."""
    files = _twin_files(config.private_dir(create=False))
    key = tuple(files)
    if _MD_CACHE.get("key") != key:
        old, new = _MD_CACHE["files"], {}
        for p, size, mt in files:
            k = (p, size, mt)
            new[k] = old[k] if k in old else file_market_days(p)
        _MD_CACHE.update(key=key, files=new, days=_MarketDays([r for rows in new.values() for r in rows]))
    return _MD_CACHE["days"]

class _Caps:
    """Withheld caps by value, with the names of their companies: a string that names a company and holds a figure equal
    to its withheld cap is market data."""
    def __init__(self, caps):
        self.caps = sorted(((float(v), frozenset(tk), frozenset(nm)) for v, tk, nm in caps if v), key=lambda x: x[0])
        self.vals = [c[0] for c in self.caps]
        self._rx = {}
    def hit(self, s):
        if not self.caps or not isinstance(s, str): return False
        for v, u, h, *_ in figures(s, significant=True):
            i = bisect.bisect_left(self.vals, v - u - 1e-9)
            while i < len(self.caps) and self.vals[i] <= v + u + 1e-9:
                _, tk, nm = self.caps[i]
                key = (tk, nm)
                if key not in self._rx: self._rx[key] = _names_rx(tk, nm)
                if self._rx[key] is not None and self._rx[key].search(s): return True
                i += 1
        return False

# ------------------------------------------------ the unit pass
_SRC_KEYS = ("url", "source", "source_url", "link", "doc_url", "filing_url", "href", "accession", "acc")
_URL_KEYS = ("url", "source_url", "link", "doc_url", "filing_url", "href", "urls", "links", "sources")
# keys whose strings are names, codes or classes, never free text
_ID_TEXT = frozenset(("name", "names", "ticker", "tickers", "symbol", "cik", "ciks", "accession", "acc", "id", "ids", "node", "node_id", "node_ids",
                      "parent", "parents", "chain", "chains", "sector", "exchange", "listing", "listings", "isin", "lei", "figi", "currency",
                      "class", "kind", "type", "security_type", "status", "source_type", "binding", "verdict", "relevance", "confidence", "level",
                      "priority", "category", "country", "region", "form", "forms", "file", "files", "field", "path", "key", "slug", "company",
                      "counterparty", "customer", "supplier", "buyer", "seller", "owner", "role", "relationship", "instrument", "pair",
                      "unit", "units", "listing_status", "reporting_status", "withheld", "fiscal_year", "quarter", "start", "target", "targets"))
# a string under one of these keys (or below one) is market data whatever it says
_ALWAYS_MKT = re.compile(r"share_price|stock_price|price_target|exit_pe|^pe_basis$|^valuation$|^valuation_|^close$|^price$|fully_priced|"
                         r"cheap_no_moat|priced_in|consensus|^analyst", re.I)
_CAP_KEY = re.compile(r"market_cap|mcap|enterprise_value|^ev(?:_|$)", re.I)
# keys of market numbers (a cap, EV, price, close, valuation, multiple, upside, return): their numbers publish no figure
_MKT_NUM_KEY = re.compile(r"market_cap|mcap|enterprise_value|\bev\b|^ev_|price|close|valuation|^pe(?:_|$)|_pe$|multiple|upside|return", re.I)
_SITE_RX = re.compile(SITE_NAMES, re.I)
# the keys whose strings name a company (a broker can be a company's parent, customer or name)
_NAME_KEYS = frozenset(("name", "names", "parent", "parents", "company", "counterparty", "customer", "supplier", "buyer", "seller", "owner"))
_VOCAB_NOSITE = re.compile("|".join("(?:%s)" % x for x in VOCAB_ITEMS if x is not SITE_NAMES), re.I)

def _is_link(fk, s):
    """A string that is a link: a URL, or a token (no white space) under a link key."""
    t = s.strip() if isinstance(s, str) else ""
    return bool(t) and (bool(URL_RX.fullmatch(t)) or fk in _URL_KEYS and not re.search(r"\s", t))

_TOKEN = re.compile(r"[A-Za-z][A-Za-z0-9_./-]*")

def token_safe(s):
    """A bare identifier (a field, pillar or file name such as "valuation", "enterprise_value", "engine/scoring/valuation.py"):
    one word with no value in it (no decimal, no run of five or more digits), no link to a market host and no site name."""
    t = s.strip() if isinstance(s, str) else ""
    return bool(_TOKEN.fullmatch(t)) and not re.search(r"\d[.,]\d|\d{5}", t) and not names_market_host(t) and not _SITE_RX.search(t)

def _id_safe(fk, s):
    """A string under a name or code key that is no market data: a token (a code, a field name, a file path) or a company
    name whose only market word is a broker's name; never a link to a market host or a free text."""
    if fk not in _ID_TEXT or not isinstance(s, str) or names_market_host(s) or partial_cut(s): return False
    t = s.strip()
    if not re.search(r"\s", t) and (token_safe(t) or not market_words(t)): return True
    if not market_words(t): return len(t) <= 80 and not re.search(r"\d", t)
    return fk in _NAME_KEYS and len(t) <= 80 and not _VOCAB_NOSITE.search(t)

def _is_item(d):
    """An evidence item: a dict that is not a record and holds a url, source or accession (a string, or a dict with a url)."""
    if not isinstance(d, dict) or any(k in d for k in ("name", "ticker", "tickers", "cik", "id", "symbol", "file")) or _wrapper(d): return False
    marks = []
    for k in _SRC_KEYS:
        v = d.get(k)
        if isinstance(v, str) and v.strip(): marks.append((k, v))
        elif isinstance(v, dict) and any(isinstance(v.get(x), str) and v[x].strip() for x in ("url", "doc_url", "accession")): marks.append((k, None))
    if not marks: return False
    # a data record that only names where its data came from ({"source": "<feed> prices; SEC XBRL fundamentals", "now":
    # {...}, "series": {...}}) is no evidence item: it holds records of its own, which are units of their own. One whose
    # label names a quote site, provider or market host stays an item (and goes whole)
    if all(k == "source" and isinstance(v, str) and not URL_RX.search(v) and not ACCESSION.search(v) and not _source_is_market(v)
           for k, v in marks) \
            and any(isinstance(x, dict) or isinstance(x, list) and any(isinstance(y, dict) for y in x) for x in d.values()):
        return False
    return True

def _item_links(d):
    """The source strings of an item: its link keys, its source text, and a nested source dict's link."""
    out = []
    for k in _SRC_KEYS:
        v = d.get(k)
        if isinstance(v, str): out.append(v)
        elif isinstance(v, dict): out += [v.get(x) for x in ("url", "doc_url", "accession", "source") if isinstance(v.get(x), str)]
        elif isinstance(v, list): out += [x for x in v if isinstance(x, str)]
    return out

def _filing_source(d):
    """(the SEC link or "", True when the item's source is an SEC filing (link or accession) or a company disclosure document on
    its home exchange)."""
    sec, filing = "", False
    for s in _item_links(d):
        for u in (URL_RX.findall(s) or [s]):
            u = u.strip().rstrip(".,;)")
            if SEC_URL.match(u): sec, filing = sec or u, True
            elif u.lower().startswith("http") and filing_host(u): filing = True
        if ACCESSION.search(s): filing = True
    return sec, filing

def _source_is_market(s):
    """A source string that names or links a market host, a quote site or a licensed provider."""
    return names_market_host(s) or bool(_SITE_RX.search(URL_RX.sub(" ", s)))

# a reference to the company's own filing or report: a day such a text gives is a filing fact
FILING_REF = re.compile(r"\b(?:10-?K|10-?Q|20-?F|40-?F|6-?K|8-?K|S-1|F-1|424B\d?|DEF\s?14A|EX-?\d+(?:\.\d+)?)\b|"
                        r"\b(?:annual|quarterly|interim|half-?year(?:ly)?|semi-?annual|integrated)\s+(?:report|statement|results|filing)s?\b|"
                        r"\btanshin\b|\bbalance\s+sheet\b|\bcover\s+page\b|\bfil(?:ing|ed)\b|\bprospectus\b|\bcircular\b|"
                        r"決算|有価証券報告書|四半期報告書|年度报告|年报|半年度报告|季度报告|公告", re.I)
# a history or correction field that holds a market value itself (not its basis, source or date)
_VALUE_FIELD = re.compile(r"(?:market_cap\w*|enterprise_value\w*|mcap|share_price|stock_price|price|close)(?:\.value(?:_usd|_local)?)?\s*$", re.I)
_SENTENCE = re.compile(r"[;\n]|(?<=[.!?])\s+(?=[A-Z(\[\'\"])")

# the quote keys of a filing's item that the record guard (tests/test_quotes_private.py) reads as the filing's own text
_GUARD_QUOTE_KEYS = ("says", "quote", "text", "excerpt", "snippet", "passage", "phrase", "t")
_GUARD_SEC = re.compile(r"https?://(?:www\.|efts\.|data\.)?sec\.gov/\S*")

def _guard_filing(d):
    return isinstance(d, dict) and (bool(d.get("accession")) or any(isinstance(d.get(k), str) and _GUARD_SEC.fullmatch(d[k].strip())
                                                                     for k in ("url", "source_url", "doc_url", "source")))

class _Unit:
    __slots__ = ("kind", "parent", "key", "texts", "sec", "filing", "market", "why", "path", "forced", "exempt", "urls", "partial", "node")
    def __init__(self, kind, parent, key, path):
        self.kind, self.parent, self.key, self.path = kind, parent, key, path
        self.texts, self.urls, self.sec, self.filing, self.market, self.why, self.forced, self.exempt = [], [], "", False, False, "", False, set()
        self.partial = set()        # ids of the strings of a filing item withheld one by one (the item and its quotes stay)
        self.node = None

@functools.lru_cache(maxsize=128)
def _sec_words(url):
    """The text of a cached SEC document, lower case, white space collapsed ("" when not cached)."""
    for u in dict.fromkeys((url, url.split("#")[0])):
        try:
            with gzip.open(_doc_file(u)) as fh: raw = fh.read().decode("utf-8", "replace")
        except (OSError, EOFError, ValueError):
            continue
        t = re.sub(r"(?is)<(script|style)\b.*?</\1\s*>", " ", raw)
        return re.sub(r"\s+", " ", _html.unescape(re.sub(r"<[^>]*>", " ", t)).translate(_QUOTE_CHARS)).lower()
    return ""

def _in_filing(num, cur, sc, doc):
    """The figure num (as written) stands in the filing text doc as a figure of its own: with four or more significant digits
    anywhere; with three, next to a currency sign or a scale word as in the quote."""
    digits = num.rstrip(".,")
    if not digits: return False
    body = r"\.".join(re.escape(x).replace(",", ",?") for x in digits.replace(",", ",").split("."))
    core = r"(?<![\d.,])" + body + r"(?!\d|[.,]\d)"
    if _sig(digits.replace(",", "")) >= 4: return bool(re.search(core, doc))
    if not (cur or sc): return False
    return bool(re.search(r"[$€£¥]\s?" + core, doc) or re.search(core + r"\s?(?:thousand|million|billion|trillion|[mb]\b)", doc))

def _held_outside(held, s, doc):
    """A figure of s that is a hard withheld value, or a withheld value not written in the cited filing (doc: its text,
    _sec_words)."""
    for vals, a, b, cur, sc, pence, t, na in _fig_iter(s):
        if any(held.has(v, h, hard=True) for v, u, h, *_ in vals): return True
        if any(held.has(v, h) for v, u, h, *_ in vals):
            m = re.match(r"\d[\d,.]*", t[na:])
            if not (m and _in_filing(m.group(0), cur, sc, doc)): return True
    return False

# the dated-notes rules (see _Pass.cap_dated)
_NOTE_KEEP = ("name", "ticker", "exchange", "url", "date", "class", "currency", "market_cap_source", "label")
_NOTE_DATE = re.compile(r"^\W*(?:as\s+of|dated)\s|\bcaps?\b", re.I)
_REL_DAY = re.compile(r"(?-i:\b(?:Mon|Tue|Tues|Wed|Thu|Thur|Thurs|Fri)(?:day)?\b|\b(?:Satur|Sun)day\b)"
                      r"|(?<!than )(?<!within )(?<!over )(?<!under )(?<!least )(?<!most )\b\d+\s+(?:trading\s+|calendar\s+|business\s+)?days?\s+"
                      r"(?:apart|before|after|earlier|later|prior|older|newer|younger|old|stale)\b", re.I)
_CLAIM_KEYS = ("item", "claim", "check", "metric", "question")
_CAP_CLAIM = re.compile(r"^\W*(?:market[\s_-]*cap|mkt\.?\s*cap)", re.I)

# the text keys of a cap's own record (its method, basis, note): every figure in them is the cap's
_CAP_TEXT = ("market_cap_method", "market_cap_note", "market_cap_basis", "cap_note", "mcap_note", "market_note", "method", "basis")

# the keys of the filing and model inputs a withheld valuation was computed from: not market values themselves
_INPUT_KEY = re.compile(r"(?:net_debt|cash|debt|total_debt|net_income|base_net_income|eps|shares|share_scale|shares_scale|"
                        r"score|rate|revenue|backlog|rpo|capex|employees)(?:_|$)", re.I)
_DERIVED_KEY = re.compile(r"needed|multiple|per_share|equity_value|market|cap\b|price|ev_|enterprise", re.I)

class _Pass:
    """The whole-unit pass over one structured copy (see the section comment)."""
    def __init__(self, caps, qcaps, stats, restore=None):
        self.caps, self.qcaps, self.stats, self.drops = _Caps(caps), qcaps, stats, {}
        self.restore = restore          # freeze.Restore when the copy is for a tracked file: BASE text an SEC filing cites stays

    def run(self, full, pub):
        if isinstance(pub, list) and isinstance(full, list) and len(full) == len(pub):
            for i, (f, p) in enumerate(zip(full, pub)):
                if isinstance(p, (dict, list)): self.tree(f, p, f"$[{i}]")
                elif isinstance(p, str): pub[i] = self.lone(p, f"$[{i}]")
        elif isinstance(pub, (dict, list)): self.tree(full, pub, "$")
        elif isinstance(pub, str): pub = self.lone(pub, "$")
        for lst, idx in self.drops.values():
            for i in sorted(idx, reverse=True): del lst[i]
        return pub

    def lone(self, s, path):
        if is_market_text(s) or self.caps.hit(s):
            self.count("stubbed", path); return STUB
        return s

    def count(self, what, path, why=""):
        if self.stats is None: return
        self.stats[what] = self.stats.get(what, 0) + 1
        if why:
            w = self.stats.setdefault("why", {})
            w[f"{what}:{why}"] = w.get(f"{what}:{why}", 0) + 1
        if what == "stubbed": self.stats.setdefault("stub_paths", []).append(path)
        if what == "dropped": self.stats.setdefault("drop_paths", []).append(path)
        self.stats.setdefault("reasons", {})[path] = f"{what}:{why}"

    def tree(self, full, pub, path):
        """Scopes: a record is one scope with all it holds; a part that is no record is one scope without the outermost records
        below it, which are scopes of their own."""
        if _is_record(pub):
            self.scope(full, pub, path, set()); return
        roots = []
        def find(f, p, pth, mkt):
            # mkt: below a market key ("fully_priced", "valuation"): a record there is market data as a whole
            if isinstance(p, dict):
                if _is_record(p): roots.append((f, p, pth, mkt)); return
                for k, v in p.items():
                    if isinstance(v, (dict, list)):
                        find(f.get(k) if isinstance(f, dict) else None, v, f"{pth}.{k}", mkt or bool(_ALWAYS_MKT.search(str(k))))
            elif isinstance(p, list):
                al = isinstance(f, list) and len(f) == len(p)
                for i, v in enumerate(p):
                    if isinstance(v, (dict, list)): find(f[i] if al else None, v, f"{pth}[{i}]", mkt)
        if isinstance(pub, dict):
            for k, v in pub.items():
                if isinstance(v, (dict, list)):
                    find(full.get(k) if isinstance(full, dict) else None, v, f"{path}.{k}", bool(_ALWAYS_MKT.search(str(k))))
        else: find(full, pub, path, False)
        self.scope(full, pub, path, {id(p) for _, p, _, _ in roots})
        for f, p, pth, mkt in roots: self.scope(f, p, pth, set(), mkt)

    def scope(self, full, pub, path, skip, mkt=False):
        units = []
        self.collect(pub, None, None, None, path, units, skip, None, mkt)
        held, days = _Values(), set()
        self.structural(full, pub, held, days, skip)
        tk = _ids(pub)[0] if isinstance(pub, dict) else set()
        held.add([v for v, t, _ in self.qcaps if t & tk])
        dated = self.cap_dated(pub, skip)
        mdays = _market_dates_withheld(full, pub)
        for u in units:
            self.classify(u)
            if not u.market and dated and any(id(x) in dated for _, _, _, x in u.texts if isinstance(x, str)):
                u.market, u.why = True, "capdate"
            if not u.market and mdays and not (u.kind == "item" and u.filing) and any(
                    isinstance(x, str) and not _DATE_ONLY.match(x) and x != STUB and not SEC_URL.search(x) and not FILING_REF.search(x)
                    and any(_same_day(d, mdays) for d in day_keys(x) if d[2] is not None) for _, _, _, x in u.texts):
                u.market, u.why = True, "capdate"      # the day of the record's withheld cap, EV or price, given in its text
        # a text that gives back a private market day of a company it names (its record's, or one it names itself), from this
        # file or any other: in a market field any day, elsewhere a day next to a price or quote word. A filing's verbatim
        # quote stays; another string of a filing item goes alone; any other unit goes whole
        md = _market_days_cached()
        if md:
            ctx = self.day_ctx(pub, skip, mkt)
            for u in units:
                if u.market: continue
                for parent, k, fk, s in u.texts:
                    if not isinstance(s, str) or id(s) in u.exempt or id(s) in u.partial or is_placeholder(s) or not DAY_DATE.search(s): continue
                    c = ctx.get(id(parent))
                    if c is None: continue
                    tk, nm, market, filing, seccap = c
                    if isinstance(k, str) and (k in _MD_SKIP or filing and (k in _MD_QUOTE_KEYS or k == "title" and "security_type" in parent)
                                               or seccap and (k.lower() in _MD_DATE_KEYS or k == "date")): continue
                    if not md.hit(s, tk, nm, market or _md_key(fk)): continue
                    if u.kind == "item" and u.filing:
                        # a structured date of an SEC filing (a cover page's day) stays: it is the filing's
                        if not (u.sec and _DATE_ONLY.match(s)):
                            u.partial.add(id(s)); self.hold(u, held, days, strings={id(s)})
                        continue
                    u.market, u.why = True, "mday"; break
        # a check of a market claim ("item": "Market cap: ..."): its other free text (note, verdict) is about that market
        # value too, and goes with it
        claims = {id(u.texts[0][0]) for u in units if u.kind == "str" and u.market and isinstance(u.texts[0][0], dict)
                  and u.texts[0][1] in _CLAIM_KEYS}
        if claims:
            for u in units:
                if u.kind != "str" or u.market: continue
                parent, k, fk, s = u.texts[0]
                if id(parent) in claims and not (_is_link(fk, s) or _DATE_ONLY.match(s) or is_placeholder(s) or _id_safe(fk, s) or token_safe(s)):
                    u.market, u.why = True, "claim"
        published, pdays = self.published(pub, units, skip)
        for u in units:
            if u.market: self.hold(u, held, days)
        days |= self.site_days(units)
        held.remove(published)
        days = {d for d in days if not _same_day(d, pdays)}
        done = set()
        for _ in range(50):         # a unit that holds a withheld value or day is market data too, until nothing changes
            more = self.cascade(units, held, done)
            for u in units:
                if u.market: continue
                hit = self.holds(u, held, days)
                if not hit: continue
                if u.kind == "item" and u.filing and u.exempt:
                    # a filing item keeps its verbatim quotes: only its other strings that hold a withheld value go
                    new = [x for x in hit if id(x) not in u.partial]
                    if not new: continue
                    u.partial.update(id(x) for x in new); more = True
                    self.hold(u, held, days, only=(held, days), strings={id(x) for x in new})
                    continue
                u.market, u.why, more = True, "held", True
                self.hold(u, held, days, only=(held, days))
            published, _ = self.published(pub, units, skip)
            held.remove(published)
            days = {d for d in days if not _same_day(d, pdays)}
            if not more and not self.cascade(units, held, done, dry=True): break
        if self.restore is not None:
            # the freeze's restore reads a citation only where the copy keeps it
            self.restore.gone = {id(s) for u in units for _, _, _, s in u.texts if isinstance(s, str) and (u.market or id(s) in u.partial)}
        for u in units: self.decide(u)

    def day_ctx(self, pub, skip, market=False):
        """{id(dict or list): (tickers, name stems, market, from an SEC filing, a cap from an SEC filing)} for the containers of
        the scope: the names of the records it sits in, whether it sits under a market key or in a change entry about a market
        field, and the guard's filing exemptions."""
        ctx = {}
        def walk(o, tk, nm, market, pkey):
            if isinstance(o, dict):
                if id(o) in skip: return
                if _is_record(o):
                    a, b = _day_ids(o); tk, nm = tk | a, nm | b
                if isinstance(o.get("field"), str) and any(MARKET_KEY.search(x) for x in o["field"].split(".") if x): market = True
                seccap = _md_public_label(o.get("market_cap_source")) or \
                    isinstance(pkey, str) and pkey.lower() in _MD_CAP_KEYS and _md_public_label(o.get("source"))
                ctx[id(o)] = (tk, nm, market, _from_filing_dict(o), seccap)
                for k, v in o.items():
                    if isinstance(v, (dict, list)): walk(v, tk, nm, market or _md_key(k), k)
            elif isinstance(o, list):
                ctx[id(o)] = (tk, nm, market, False, False)
                for v in o:
                    if isinstance(v, (dict, list)): walk(v, tk, nm, market, pkey)
        walk(pub, frozenset(), frozenset(), market, None)
        return ctx

    def cascade(self, units, held, done, dry=False):
        """A list that loses an item or a link changes as a whole: every figure of each sentence about a market value or a
        quote in any of its members (the members that stay included) is withheld in the record, as the record guard reads
        a list whose length changed. Returns whether a list was new (dry: without withholding anything)."""
        gone = {}
        for u in units:
            if not u.market: continue
            parent, k, fk, s = u.texts[0] if u.kind == "str" else (u.parent, u.key, None, None)
            if u.kind == "item" and isinstance(u.parent, list) or u.kind == "str" and isinstance(parent, list) and _is_link(fk, s):
                lp = u.path[:u.path.rfind("[")]
                if lp not in done: gone[lp] = True
        if dry or not gone: return bool(gone)
        for lp in gone:
            done.add(lp)
            for u in units:
                if u.path.startswith(lp + "["):
                    for parent, k, fk, s in u.texts:
                        if isinstance(s, str): held.add(target_figures(s, all_figures=fk in _CAP_DICTS or fk in _CAP_TEXT), hard=True)
        return True

    def cap_dated(self, pub, skip):
        """The strings that date or time a withheld cap (as the dated-notes guard in tests/test_quotes_private.py reads
        them): in a record whose cap is withheld, a text sentence that starts "As of <day>" or "dated", or names the cap,
        with a day, and a sentence of its cap text (method, basis, note) with a day or a day count ("2 days apart", "Fri");
        below that record, every sentence with a day or a day count in a claim about the cap ({"item": "Market cap ..."})."""
        out = set()
        def sents(x): return [c for c in _G_SENT.split(x) if c]
        def day(c): return bool(day_keys(URL_RX.sub(" ", c)))
        def claim(o, anc):
            for k, v in (o.items() if isinstance(o, dict) else enumerate(o)):
                if isinstance(v, str):
                    if k not in _NOTE_KEEP and any(day(c) or _REL_DAY.search(c) for c in sents(v)): out.add(id(v))
                elif isinstance(v, (dict, list)): claim(v, anc)
        def walk(o, anc):
            if isinstance(o, dict):
                if id(o) in skip: return
                held = cap_withheld_here(o) or isinstance(o.get("market_cap_source"), str) and o["market_cap_source"].startswith("withheld")
                if anc and any(isinstance(o.get(k), str) and _CAP_CLAIM.match(o[k]) for k in ("item", "claim", "field", "check")):
                    claim(o, anc)
                for k, v in o.items():
                    if held and isinstance(v, str) and k not in _NOTE_KEEP:
                        if any((_NOTE_DATE.search(c) or k in _CAP_TEXT) and day(c) or k in _CAP_TEXT and _REL_DAY.search(c) for c in sents(v)):
                            out.add(id(v))
                    walk(v, anc or bool(held))
            elif isinstance(o, list):
                for v in o: walk(v, anc)
        walk(pub, False)
        return out

    def site_days(self, units):
        """The days in the links of a site that a market unit of the scope cites or names ("EV A$X per Mining Weekly" with a
        dated miningweekly.com link beside it): a dated page of that site in the scope dates the withheld value."""
        mk = [u for u in units if u.market]
        if not mk: return set()
        def stem(h):
            parts = [p for p in h.split(".") if p not in ("www", "m", "en", "news", "com", "co", "net", "org", "cn", "jp", "uk", "au", "za", "in")]
            return max(parts, key=len) if parts else ""
        cited = set()
        text = " ".join(re.sub(r"[^a-z0-9]", "", s.lower()) for u in mk for _, _, _, s in u.texts if isinstance(s, str))
        links = [(x, _split_url(x)[0]) for u in units for _, _, _, s in u.texts if isinstance(s, str) for x in URL_RX.findall(s)
                 if not filing_host(x)]
        for u in mk:
            for _, _, _, s in u.texts:
                if isinstance(s, str): cited |= {_split_url(x)[0] for x in URL_RX.findall(s) if not filing_host(x)}
        out = set()
        for x, h in links:
            st = stem(h or "")
            if h in cited or len(st) >= 5 and st in text:
                out.update(d for d in day_keys(x) if d[0])
        return out

    def collect(self, node, parent, key, fkey, path, units, skip, item, mkt):
        """The units under node: evidence items (with their strings) and lone strings. fkey: the dict key a list sits under."""
        if isinstance(node, dict):
            if id(node) in skip: return
            if item is None and _is_item(node) and key not in _CAP_DICTS:
                u = _Unit("item", parent, key, path); units.append(u)
                u.sec, u.filing = _filing_source(node)
                u.node = node
                u.urls, u.forced = _item_links(node), mkt or _market_field(node)
                for k, v in node.items(): self.collect(v, node, k, k, f"{path}.{k}", units, skip, u, mkt)
                return
            held_cap = key in _CAP_DICTS and node.get("note") == CAP_WITHHELD
            for k, v in node.items():
                km = mkt or held_cap or bool(_ALWAYS_MKT.search(str(k))) or bool(_CAP_KEY.search(str(k))) and cap_withheld_here(node)
                self.collect(v, node, k, k, f"{path}.{k}", units, skip, item, km)
        elif isinstance(node, list):
            for i, v in enumerate(node): self.collect(v, node, i, fkey, f"{path}[{i}]", units, skip, item, mkt)
        elif isinstance(node, str):
            if item is not None:
                item.texts.append((parent, key, fkey, node)); return
            u = _Unit("str", parent, key, path); u.forced = mkt
            u.texts.append((parent, key, fkey, node)); units.append(u)

    def classify(self, u):
        if u.kind == "item":
            if any(_source_is_market(s) for s in u.urls):
                u.market, u.why = True, "host"; return
            if u.forced and not u.filing:
                u.market, u.why = True, "field"; return
            for parent, k, fk, s in u.texts:
                if _id_safe(fk, s) or _is_link(fk, s) or is_placeholder(s) or token_safe(s): continue
                quote = u.filing and fk in FILING_TEXT
                if is_market_text(s) or self.caps.hit(s) or isinstance(fk, str) and _ALWAYS_MKT.search(fk):
                    if quote and (verbatim_in_filing(s, u.sec) if u.sec else not names_market_host(s)):
                        u.exempt.add(id(s)); continue       # a verbatim filing quote stays, market words or not
                    u.market, u.why = True, "words"; return
                if quote: u.exempt.add(id(s))
            return
        parent, k, fk, s = u.texts[0]
        if is_placeholder(s): return
        if _is_link(fk, s):
            if _source_is_market(s): u.market, u.why = True, "host"
            return
        if _id_safe(fk, s) or token_safe(s): return
        if _DATE_ONLY.match(s) or len(s) <= 40 and day_keys(s) and not re.search(r"[A-Za-z]{4,}", DAY_DATE.sub(" ", s)):
            if u.forced and day_keys(s): u.market, u.why = True, "date"
            return
        if u.forced and not _PLACEHOLDER_TEXT.search(s): u.market, u.why = True, "field"; return
        # the text of a cap's source or a cap that states an amount or a day ("index lists <currency> 123.4M around <day>")
        if isinstance(fk, str) and (fk in _CAP_SRC or fk.lower() in _MD_CAP_KEYS) and not _PLACEHOLDER_TEXT.search(s) \
                and (_MONEY.search(s) or day_keys(s)):
            u.market, u.why = True, "field"; return
        if is_market_text(s): u.market, u.why = True, "words"; return
        if self.caps.hit(s): u.market, u.why = True, "cap"

    def free(self, u):
        """(key, string) of a unit that can hold a withheld value: not a name or code, not an exempt filing quote."""
        return [(fk, s) for parent, k, fk, s in u.texts
                if id(s) not in u.exempt and not is_placeholder(s) and not _id_safe(fk, s)]

    def holds(self, u, held, days):
        """The strings of a unit that hold a withheld value or day. An evidence item from a filing: its days are the filing's,
        and a figure it shares with the cached SEC document it cites is the filing's too, unless it is a hard value (a
        figure of a withheld market sentence, a market number)."""
        doc = _sec_words(u.sec) if u.kind == "item" and u.sec else ""
        out = []
        if held.hard and u.exempt:
            # a quote kept as filed that the record guard does not read as one (a key other than its quote keys, or an item
            # it does not see as a filing's) must not repeat a figure of a withheld market sentence either
            gf = _guard_filing(u.node)
            for parent, k, fk, s in u.texts:
                if id(s) in u.exempt and id(s) not in u.partial and not (gf and fk in _GUARD_QUOTE_KEYS) \
                        and any(held.has(v, h, hard=True) for v, x, h, *_ in figures(s)):
                    out.append(s)
        for fk, s in self.free(u):
            if id(s) in u.partial: continue
            if _is_link(fk, s):
                if days and not u.filing and not filing_host(s) and any(_same_day(d, days) for d in day_keys(s)): out.append(s)
                continue
            if _DATE_ONLY.match(s): continue
            if held and (_held_outside(held, s, doc) if doc else held.hit(s)) or held.hit_short(s):
                out.append(s); continue
            if u.filing: continue
            if days:
                links = [x for x in URL_RX.findall(s) if not filing_host(x)]
                if any(_same_day(d, days) for x in links for d in day_keys(x)):
                    out.append(s); continue
                if not FILING_REF.search(s) and not any(filing_host(x) for x in URL_RX.findall(s)) \
                        and any(_same_day(d, days) for d in day_keys(URL_RX.sub(" ", s))): out.append(s)
        return out

    def hold(self, u, held, days, only=None, strings=None):
        """Withhold in the scope the values and days a market unit gives: in each of its sentences that is market text, the
        figures next to market words, the price-like figures and the days; for an item from a market host also every
        price-like figure, the days in its links and its dates; for a unit under a market key every value figure of a history
        value (was, should_be, old, new) too. For a unit that holds a withheld value (only): in each sentence that holds one,
        the price-like figures and the results of sums, and the days."""
        free = self.free(u)
        if strings is not None: free = [(fk, s) for fk, s in free if id(s) in strings]
        # every figure of each sentence about a market value or a quote in a string that goes, its filing quotes included
        # (the record guard reads them all as withheld)
        for parent, k, fk, s in u.texts:
            if isinstance(s, str) and (id(s) in strings if strings is not None else u.market):
                af = u.why in ("field", "host") or fk in _CAP_DICTS or fk in _CAP_TEXT
                held.add(target_figures(s, all_figures=af), hard=True)
                held.add_short(short_target_figures(s, all_figures=af))
        # the days of an item from a market host date a market value only when the item states one (market words, a withheld
        # cap, a share price); a news page on a quote site about an order dates no price
        dated = u.why != "host" or any(is_market_text(s) or self.caps.hit(s) or figures(s, price_like=True) for fk, s in free
                                       if not _is_link(fk, s))
        for fk, s in free:
            if _is_link(fk, s):
                if dated and not SEC_URL.match(s) and u.why != "held": days.update(d for d in day_keys(s) if d[0])
                continue
            if _DATE_ONLY.match(s):
                if dated and u.kind == "item" and u.why in ("words", "host", "field", "cap"): days.update(day_keys(s))
                continue
            sents = [c for c in _SENTENCE.split(s) if c and c.strip()]
            if only is not None:
                h, dd = only
                for c in sents:
                    if h.hit(c) or dd and any(_same_day(d, dd) for d in day_keys(c)):
                        held.add(_result_figures(c)); held.add_short(short_result_figures(c)); days.update(day_keys(c))
                continue
            if u.why == "field" and fk in _HIST_VALUES and any(isinstance(par, dict) and isinstance(par.get("field"), str)
                                                                and _VALUE_FIELD.search(par["field"]) for par, k, f2, s2 in u.texts if s2 is s):
                held.add(figures(s, value_like=True))
            if u.why == "host": held.add(figures(s, price_like=True))
            if u.why == "field" or u.why == "host" and dated: days.update(d for x in URL_RX.findall(s) for d in day_keys(x) if d[0])
            mk = [c for c in sents if is_market_text(c) or self.caps.hit(c)]
            if not mk and u.why in ("words", "cap"): mk = [s]
            for c in mk:
                held.add(market_figures(c), hard=True); days.update(market_days(c) if u.why in ("words", "cap") else day_keys(c))

    def structural(self, full, pub, held, days, skip):
        """The numbers and days the structured copy withholds in this scope: a number of the full copy that the public copy
        nulls, drops or replaces, a date it nulls, and the value figures and days of a string it drops or replaces."""
        def nums(f, key=None):
            # the numbers of a withheld part, but not the filing or model inputs it was computed from (net debt, cash, net
            # income, EPS, share counts, scores, FX rates), which are no market value
            if isinstance(f, dict): return [x for k, v in f.items() for x in nums(v, k)]
            if isinstance(f, list): return [x for v in f for x in nums(v, key)]
            if isinstance(f, bool) or not isinstance(f, (int, float)) or not f: return []
            return [] if isinstance(key, str) and _INPUT_KEY.match(key) and not _DERIVED_KEY.search(key) else [f]
        def gone(f, key=None, cap=False, keep=""):
            cap = cap or isinstance(key, str) and (key.lower() in _CAP_DICTS or key in _CAP_TEXT or bool(_CAP_KEY.search(key)))
            held.add(nums(f, key), hard=cap or isinstance(key, str) and bool(_MKT_NUM_KEY.search(key)))
            if isinstance(f, dict):
                for k, v in f.items():
                    if isinstance(v, (dict, list, str)): gone_str(v, k, cap)
                return
            gone_str(f, key, cap, keep)
        def gone_str(f, key, cap, keep=""):
            cap = cap or isinstance(key, str) and (key in _CAP_TEXT or key.lower() in _CAP_DICTS or bool(_CAP_KEY.search(key)))
            if isinstance(f, dict):
                for k, v in f.items(): gone_str(v, k, cap)
                return
            if isinstance(f, list):
                for v in f: gone_str(v, key, cap)
                return
            for s in _strings(f):
                if _DATE_ONLY.match(s):
                    days.update(day_keys(s)); continue
                held.add(target_figures(s, all_figures=cap, keep=keep), hard=True)
                if s not in (keep or ""): held.add_short(short_target_figures(s, all_figures=cap))
                for c in _SENTENCE.split(s):
                    if c and is_market_text(c):
                        days.update(market_days(c)); held.add(market_figures(c), hard=True)
        def walk(f, p, key=None, cap=False):
            if isinstance(p, dict) and id(p) in skip: return
            cap = cap or isinstance(key, str) and (key.lower() in _CAP_DICTS or bool(_CAP_KEY.search(key)))
            if isinstance(f, dict):
                if not isinstance(p, dict): gone(f, key, cap); return
                for k, v in f.items():
                    if k not in p: gone(v, k, cap)
                    else: walk(v, p[k], k, cap)
            elif isinstance(f, list):
                if not isinstance(p, list) or len(p) != len(f): gone(f, key, cap); return
                for x, y in zip(f, p): walk(x, y, key, cap)
            elif isinstance(f, bool): return
            elif isinstance(f, (int, float)):
                if f and not (isinstance(p, (int, float)) and not isinstance(p, bool) and p == f):
                    held.add(nums(f, key), hard=cap or isinstance(key, str) and bool(_MKT_NUM_KEY.search(key)))
            elif isinstance(f, str) and p != f:
                if _DATE_ONLY.match(f): days.update(day_keys(f))
                else: gone(f, key, cap, p if isinstance(p, str) else "")
        walk(full, pub)

    def published(self, pub, units, skip):
        """The numbers and days the public scope shows anyway: its structured numbers outside evidence items and market keys
        (a withheld figure equal to one of them at the figure's own precision is no secret), the dates of its structured fields
        outside evidence items and market keys, and the days of its filing quotes and the dates of its filing items. The
        figures of a filing quote are not: the quote stays, but no other text of the record repeats a figure a withheld
        unit gives (the record guard reads only filing quotes as the filing's)."""
        nums, pdays = [], set()
        gone = {id(u.node) for u in units if u.kind == "item" and u.market and u.node is not None}
        def walk(p, mkt, key, mnum):
            # mkt: below an evidence item or a market key (its dates publish no day); mnum: below a market number's key (its
            # numbers publish no figure)
            if isinstance(p, dict):
                if id(p) in skip: return
                item = _is_item(p)
                mnum = mnum or id(p) in gone          # an item that goes publishes nothing
                for k, v in p.items():
                    mk = bool(_ALWAYS_MKT.search(str(k)) or _CAP_KEY.search(str(k)) or _MKT_NUM_KEY.search(str(k)) or k in _CAP_TEXT)
                    walk(v, mkt or item or mk, k, mnum or mk)
            elif isinstance(p, list):
                for v in p: walk(v, mkt, key, mnum)
            elif isinstance(p, (int, float)) and not isinstance(p, bool) and p > 0 and not mnum: nums.append(float(p))
            elif isinstance(p, str) and not mkt and key not in PX_DATES and _DATE_ONLY.match(p): pdays.update(day_keys(p))
        walk(pub, False, None, False)
        for u in units:
            if u.kind != "item" or not u.filing or u.market: continue
            for parent, k, fk, s in u.texts:
                if id(s) in u.exempt: pdays.update(day_keys(s))
                elif fk == "date" and _DATE_ONLY.match(s): pdays.update(day_keys(s))
        return nums, pdays

    def decide(self, u):
        R = self.restore
        if not u.market:
            for parent, k, fk, s in u.texts:
                if id(s) in u.partial:
                    if R is not None and isinstance(u.node, dict) and R.string(s, u.node): continue
                    where = f"{u.path}.{k}" if isinstance(k, str) else f"{u.path}[{k}]"
                    if _DATE_ONLY.match(s): parent[k] = None; self.count("dates", where)
                    else: parent[k] = STUB; self.count("stubbed", where, "held")
            return
        if R is not None:
            # the freeze's restore: a string verbatim in BASE whose unit cites an SEC filing stays (an item: all its strings)
            if u.kind == "item" and isinstance(u.node, dict) and R.item(u.node, [s for _, _, _, s in u.texts]): return
            if u.kind == "str" and isinstance(u.texts[0][0], dict) and R.string(u.texts[0][3], u.texts[0][0]): return
        if u.kind == "item":
            self.count("dropped", u.path, u.why)
            if isinstance(u.parent, list): self.drops.setdefault(id(u.parent), (u.parent, set()))[1].add(u.key)
            elif isinstance(u.parent, dict): u.parent[u.key] = None
            else:
                # the document itself is the item: its links and dates go, every other string of it becomes the stub
                for parent, k, fk, s in u.texts:
                    if _id_safe(fk, s) or is_placeholder(s): continue
                    parent[k] = None if _is_link(fk, s) or _DATE_ONLY.match(s) else STUB
            return
        parent, k, fk, s = u.texts[0]
        if _is_link(fk, s) and (fk in _URL_KEYS or isinstance(parent, list) or URL_RX.fullmatch(s.strip())):
            self.count("links", u.path)
            if isinstance(parent, list): self.drops.setdefault(id(parent), (parent, set()))[1].add(k)
            else: parent[k] = None
            return
        if u.why == "date" or _DATE_ONLY.match(s):
            parent[k] = None; self.count("dates", u.path); return
        parent[k] = STUB; self.count("stubbed", u.path, u.why)

def _quote_caps_cached():
    """quote_caps(), read again when a quotes.csv file changes."""
    try:
        from engine.ingestion.market_data import quotes_paths
        key = tuple((p, os.path.getmtime(p)) for p in quotes_paths() if os.path.exists(p))
    except (OSError, ImportError):
        key = None
    if _QC_CACHE.get("key") != key or "caps" not in _QC_CACHE:
        _QC_CACHE.update(key=key, caps=quote_caps())
    return _QC_CACHE["caps"]

_QC_CACHE = {}

def public_copy(obj, caps=None, stats=None, path=None):
    """What a tracked file holds for obj: public_view(obj), with the structured market fields withheld (scrub_fields) and
    every market-data unit withheld whole (see the section comment). Strings are never edited: a market string is replaced by
    STUB, a market evidence item is dropped (None where it is not in a list), a market link goes. caps: [(value, tickers,
    names)] of withheld caps a writer knows from elsewhere. stats: a dict that receives counts (dropped, stubbed, links, dates)
    and the paths of the stubbed strings. The copy is a fixed point: public_copy(public_copy(obj)) == public_copy(obj).
    path: the tracked file the copy is for. When it is a public data file of this repository (research/**, sectors/**), the
    text freeze (engine.ingestion.market_data.freeze) is the last step: no string or number that BASE did not publish, but
    SEC identity fields (rules in that module)."""
    pv = public_view(obj)
    st, _ = scrub_fields(pv)
    qc = _quote_caps_cached()
    rel = _freeze.frozen_path(path) if path is not None else None
    allcaps = withheld_caps(obj) + list(caps or ()) + qc
    R = _freeze.Restore(stats, allcaps) if rel else None
    out = _Pass(allcaps, qc, stats, R).run(obj, st)
    if rel: out = _freeze.freeze_json(obj, out, rel, stats, restored=R.n)
    return out

def scrub(obj, caps=None):
    """The public copy of obj (public_copy), under its old name."""
    return public_copy(obj, caps)

# ------------------------------------------------ reports (markdown and plain text)
_TABLE_ROW = re.compile(r"^\s*\|.*\|\s*$")
_RULE = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(?:\|\s*:?-{2,}:?\s*)*\|?\s*$")
_LINE_PREFIX = re.compile(r"^(\s*(?:>\s*)*(?:#{1,6}\s+|[-*+]\s+(?:\[[ xX]\]\s+)?|\d+[.)]\s+)?(?:\*\*[^*\n]{1,40}\*\*:?\s*)?)")
_STRUCT_CELL = re.compile(r"^\s*(?:~?\[withheld\]|n/?a|unknown|none|-+|—|–|\?|)\s*$", re.I)

def _market_line(s, caps, md=None, names=((), ())):
    if is_placeholder(s) or _STRUCT_CELL.match(s): return False
    return is_market_text(s) or (caps is not None and caps.hit(s)) or bool(md) and md.hit(s, *names)

_BARE_MULTIPLE = re.compile(r"^\s*~?\d+(?:\.\d+)?\s?[x×]\s*$")
_MONEY = re.compile(_CUR + r"\s?~?\d|\d(?:[\d.,]*\d)?\s?(?:bn|mn|[MBK]\b|million|billion|trillion|p\b)", re.I)
_LIST_LINE = re.compile(r"^\s*(?:>\s*)*(?:#{1,6}\s|[-*+]\s|\d+[.)]\s|\|)")

def redact_text(s, caps=None):
    """A report's public text: each line (a table row: each cell) that is market data (VOCAB words, a market host, a cut left
    in free text, a figure equal to a private quotes.csv cap of a ticker it names) is replaced whole by STUB, keeping its
    list, heading or quote marker and the table's pipes. A table column whose header is market data (or a bare multiple
    such as "15x", a column of what a multiple of today's cap would be worth) has every cell with a figure or a date
    replaced too; a prose line right after a market line, in the same paragraph, is replaced when it holds a money figure
    or a day. Nothing inside a kept line or cell is changed."""
    if not isinstance(s, str) or not s: return s
    cx = _Caps(list(caps or ()) + _quote_caps_cached())
    md = _market_days_cached() if DAY_DATE.search(s) else None
    lines = s.split("\n")
    out, cols, carry = [], set(), False
    for n, line in enumerate(lines):
        if _TABLE_ROW.match(line) and not _RULE.match(line):
            parts = re.split(r"(?<!\\)(\|)", line)
            header = n + 1 < len(lines) and bool(_RULE.match(lines[n + 1]))
            if header: cols = set()
            names = md.names(line) if md and DAY_DATE.search(line) else ((), ())
            col = -1
            for i, c in enumerate(parts):
                if c == "|": col += 1; continue
                if i == 0 and not c.strip(): continue
                if not c.strip(): continue
                market = _market_line(c, cx, md, names)
                if header and (market or _BARE_MULTIPLE.match(c)): cols.add(col); market = market or False
                elif not header and col in cols and re.search(r"\d", c) and not is_placeholder(c): market = True
                if market:
                    lead, trail = re.match(r"^\s*", c).group(0), re.search(r"\s*$", c).group(0)
                    parts[i] = lead + STUB + trail
            out.append("".join(parts)); carry = False
            continue
        if not _TABLE_ROW.match(line): cols = set() if not _RULE.match(line) else cols
        if not line.strip():
            out.append(line); carry = False; continue
        if _RULE.match(line):
            out.append(line); continue
        pre = _LINE_PREFIX.match(line).group(1)
        market = _market_line(line, cx, md)
        if not market and carry and not _LIST_LINE.match(line) and (_MONEY.search(line) or day_keys(line)): market = True
        if market: out.append((pre if not market_words(pre) else re.match(r"^\s*(?:>\s*)*(?:#{1,6}\s+|[-*+]\s+|\d+[.)]\s+)?", line).group(0)) + STUB)
        else: out.append(line)
        # a market line that states a value or a day carries to the next prose line ("Market cap $X at the close.\nThat is
        # $Y a share."); one that states none ("the cap was not found") does not
        carry = _market_line(line, cx, md) and bool(re.search(r"\d|" + re.escape(WITHHELD), DAY_DATE.sub(" 0 ", line)))
    return "\n".join(out)


# ---------------------------------------------------------------- files kept in two copies
_STAMP = re.compile(r"(?:19|20)\d\d-[01]\d-[0-3]\d")

def _stamp(d):
    """A copy's build stamp (updated, generated or date). Only an ISO date counts: a public copy whose stamp the text freeze
    replaced with its stub must never look newer than the private twin (the stub sorts after any date)."""
    v = str(d.get("updated") or d.get("generated") or d.get("date") or "") if isinstance(d, dict) else ""
    return v if _STAMP.match(v) else ""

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
    """Write the full obj to the private/ twin and public_copy(obj) to the tracked path. Returns the twin path. The tracked
    file is written first, so the twin is at least as new as it and copy_site (score --private) keeps the twin."""
    kw = kw or dict(indent=1, ensure_ascii=False)
    tw = private_twin(path)
    write_text(path, json.dumps(public_copy(obj, path=path), **kw))
    write_text(tw, json.dumps(obj, **kw))
    return tw

def write_text_split(path, full, public=None):
    """A report in two copies: the full text under private/, and the public text (default: redact_text(full)) at path, frozen
    by write_text (freeze.freeze_text) when it is a public data file of this repository."""
    write_text(private_twin(path), full)
    write_text(path, redact_text(full if public is None else public))
