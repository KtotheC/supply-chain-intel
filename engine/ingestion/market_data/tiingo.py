"""Tiingo client (read-only): daily prices, fundamentals add-on, meta.

  GET /tiingo/daily/<ticker>                              {ticker, name, exchangeCode, startDate, endDate}
  GET /tiingo/daily/<ticker>/prices?startDate=[&endDate=] daily rows; close is as traded (unadjusted)
  GET /tiingo/fundamentals/<ticker>/daily?startDate=      marketCap, enterpriseVal, peRatio, pbRatio, trailingPEG1Y
  GET /tiingo/fundamentals/<ticker>/statements?startDate=&asReported=true
  GET /tiingo/fundamentals/meta?tickers=a,b

Every call returns Result(status, data, detail, cached, stale). Status:
  ok             data is the (normalized) reply
  no_key         401: no key, or the key was refused
  not_entitled   403 from Tiingo: fundamentals are a paid add-on on individual plans
  unknown_ticker 404
  rate_limited   429, or the local limit (default 50 requests/hour, 1000/day; TIINGO_MAX_PER_HOUR and
                 TIINGO_MAX_PER_DAY, or the limits argument). A 429 is backed off (Retry-After, else 15 minutes):
                 nothing is sent until then.
  blocked        the network proxy refused the host (its 403 says no rule allows the host, or the tunnel failed)
  error          anything else (network down, unreadable reply)
Raw replies are cached under private/market_data/tiingo/ with a daily TTL (one file per request, never
committed). When the network fails (blocked, rate_limited, error) a cached copy of any age is returned as
status ok with stale=True and the reason in detail.

Authentication is the header "Authorization: Token <key>". With no key here a placeholder is sent, so a
network proxy that holds the key can replace the header (cloud sessions); elsewhere set TIINGO_TOKEN. The key
is only ever put in that header: not in a URL, a cache file, a message or a repr.
Licensing: the data is licensed (see licensing.py); engine code that derives from it tags it.
"""
import collections, hashlib, json, os, time, urllib.error, urllib.parse, urllib.request
from engine import config

BASE = "https://api.tiingo.com"
DAY = 86400
Result = collections.namedtuple("Result", "status data detail cached stale", defaults=(None, "", False, False))
STATUSES = ("ok", "no_key", "not_entitled", "unknown_ticker", "rate_limited", "blocked", "error")
_PROXY_WORDS = (b"no rule allows", b"agent proxy", b"request blocked", b"not allowed by", b"blocked by")

def default_limits():
    def n(name, d):
        try: return int(os.environ.get(name, d))
        except ValueError: return d
    return dict(per_hour=n("TIINGO_MAX_PER_HOUR", 50), per_day=n("TIINGO_MAX_PER_DAY", 1000))

def _symbol(t):
    return urllib.parse.quote(str(t).strip().lower().replace(".", "-"), safe="")

def classify(code, body=b""):
    """Status for an HTTP error reply."""
    if code == 401: return "no_key"
    if code == 404: return "unknown_ticker"
    if code == 429: return "rate_limited"
    if code in (403, 407):
        low = (body or b"").lower()
        return "blocked" if code == 407 or any(w in low for w in _PROXY_WORDS) else "not_entitled"
    return "error"

def normalize_prices(rows):
    """Unadjusted close, volume, split factor and cash dividend; adjusted fields are not kept."""
    out = []
    for r in rows or []:
        if r.get("close") is None or not r.get("date"): continue
        row = dict(date=r["date"][:10], close=r["close"], volume=r.get("volume"))
        if r.get("splitFactor") not in (None, 0, 1, 1.0): row["split"] = r["splitFactor"]
        if r.get("divCash"): row["div"] = r["divCash"]
        out.append(row)
    return sorted(out, key=lambda x: x["date"])

def normalize_statements(rows):
    """[{date, year, quarter, statements: {section: {dataCode: value}}}]. date is Tiingo's as-reported statement
    date, kept as given: its meaning is not documented well enough to use for point-in-time (the filing
    dates in SEC submissions are)."""
    out = []
    for r in rows or []:
        sd = r.get("statementData") or {}
        out.append(dict(date=(r.get("date") or "")[:10], year=r.get("year"), quarter=r.get("quarter"),
                        date_meaning="tiingo as-reported date, undocumented; not used for point-in-time",
                        statements={sec: {x.get("dataCode"): x.get("value") for x in items or [] if x.get("dataCode")}
                                    for sec, items in sd.items()}))
    return sorted(out, key=lambda x: (x["date"], x["quarter"] or 0))

class Client:
    def __init__(self, token=None, cache_dir=None, limits=None, opener=None, clock=time.time, sleep=time.sleep, retries=2):
        # with no key a placeholder is sent; a proxy that holds the key replaces the header
        self._token = token or os.environ.get("TIINGO_TOKEN") or "proxy-supplied"
        self.cache_dir = cache_dir
        self.limits = limits or default_limits()
        self.opener, self.clock, self.sleep, self.retries = opener or urllib.request.urlopen, clock, sleep, retries
        self.requests_made = 0
    def __repr__(self): return "TiingoClient()"

    # state and cache ----------------------------------------------------------------------------------------
    def _dir(self):
        d = self.cache_dir or config.private_dir("market_data", "tiingo")
        os.makedirs(d, exist_ok=True)
        return d
    def _file(self, key): return os.path.join(self._dir(), key + ".json")
    def _key(self, path, params):
        return hashlib.sha1((path + "?" + urllib.parse.urlencode(sorted((params or {}).items()))).encode()).hexdigest()
    def _read(self, fn):
        try:
            with open(fn) as fh: return json.load(fh)
        except (OSError, ValueError): return None
    def _write(self, fn, obj):
        tmp = f"{fn}.{os.getpid()}.tmp"
        with open(tmp, "w") as fh: json.dump(obj, fh)
        os.replace(tmp, fn)
    def _state(self): return self._read(os.path.join(self._dir(), "_requests.json")) or {}
    def _save_state(self, st): self._write(os.path.join(self._dir(), "_requests.json"), st)

    def _local_wait(self):
        """Why a request must not be sent now (a local limit or a 429 back-off), else None."""
        st, now = self._state(), self.clock()
        if st.get("backoff_until", 0) > now: return f"backing off after a 429 until {time.strftime('%H:%M', time.gmtime(st['backoff_until']))} UTC"
        ts = [t for t in st.get("times", []) if now - t < DAY]
        if len(ts) >= self.limits["per_day"]: return f"local limit of {self.limits['per_day']} requests/day reached"
        if sum(1 for t in ts if now - t < 3600) >= self.limits["per_hour"]: return f"local limit of {self.limits['per_hour']} requests/hour reached"
        return None
    def _count(self):
        st, now = self._state(), self.clock()
        st["times"] = [t for t in st.get("times", []) if now - t < DAY] + [now]
        self._save_state(st); self.requests_made += 1
    def _backoff(self, seconds):
        st = self._state(); st["backoff_until"] = self.clock() + seconds; self._save_state(st)

    # one request --------------------------------------------------------------------------------------------
    def _request(self, url):
        """(status, parsed json or None, detail, retry_after seconds or None)."""
        req = urllib.request.Request(url, headers={"Authorization": f"Token {self._token}", "Content-Type": "application/json",
                                                   "User-Agent": "DCSupplyChainMap/0.1"})
        self._count()
        try:
            with self.opener(req, timeout=60) as r:
                body = r.read()
            try: return "ok", json.loads(body), "", None
            except ValueError: return "error", None, "reply is not JSON", None
        except urllib.error.HTTPError as e:
            try: body = e.read()
            except Exception: body = b""
            st = classify(e.code, body)
            ra = None
            try: ra = float(e.headers.get("Retry-After")) if e.headers and e.headers.get("Retry-After") else None
            except (TypeError, ValueError): pass
            return st, None, f"HTTP {e.code}" + (" from the network proxy" if st == "blocked" else ""), ra
        except Exception as e:   # tunnel refused by the proxy, DNS, timeout
            msg = str(getattr(e, "reason", e))
            if "tunnel" in msg.lower() or "proxy" in msg.lower(): return "blocked", None, "the network proxy refused the connection", None
            return "error", None, f"{type(e).__name__}", None

    def get(self, path, params=None, ttl=DAY):
        params = {k: v for k, v in (params or {}).items() if v is not None}
        fn = self._file(self._key(path, params))
        hit = self._read(fn)
        age = self.clock() - hit["fetched"] if hit else None
        if hit and age < ttl: return Result("ok", hit["data"], "cached", True, False)
        url = BASE + path + ("?" + urllib.parse.urlencode(params) if params else "")
        status, data, detail, wait = "rate_limited", None, self._local_wait() or "", None
        if not detail:
            for n in range(self.retries + 1):
                status, data, detail, wait = self._request(url)
                if status != "rate_limited": break
                if n < self.retries: self.sleep(min(wait or 5 * 2 ** n, 60))
            if status == "rate_limited": self._backoff(wait or 900)
        if status == "ok":
            self._write(fn, dict(fetched=self.clock(), path=path, params=params, data=data))
            return Result("ok", data, "", False, False)
        if hit and status in ("blocked", "rate_limited", "error"):
            return Result("ok", hit["data"], f"{status} ({detail}); using the cached copy from {time.strftime('%Y-%m-%d', time.gmtime(hit['fetched']))}", True, True)
        return Result(status, None, detail)

    # endpoints ----------------------------------------------------------------------------------------------
    def meta(self, ticker): return self.get(f"/tiingo/daily/{_symbol(ticker)}")
    def prices(self, ticker, start, end=None):
        r = self.get(f"/tiingo/daily/{_symbol(ticker)}/prices", dict(startDate=start, endDate=end, resampleFreq="daily"))
        return r._replace(data=normalize_prices(r.data)) if r.status == "ok" else r
    def fundamentals_daily(self, ticker, start):
        return self.get(f"/tiingo/fundamentals/{_symbol(ticker)}/daily", dict(startDate=start))
    def statements(self, ticker, start, as_reported=True):
        r = self.get(f"/tiingo/fundamentals/{_symbol(ticker)}/statements", dict(startDate=start, asReported="true" if as_reported else "false"))
        return r._replace(data=normalize_statements(r.data)) if r.status == "ok" else r
    def fundamentals_meta(self, tickers):
        return self.get("/tiingo/fundamentals/meta", dict(tickers=",".join(_symbol(t) for t in tickers)))

def crosscheck(own, theirs, tol=0.10):
    """Own figure beside the provider's, flagged when they differ by more than tol of the own figure.
    Both None-safe: nothing to compare is not a match and not a mismatch (flag None)."""
    if own is None or theirs is None or not own: return dict(own=own, provider=theirs, diff=None, flag=None)
    d = theirs / own - 1
    return dict(own=own, provider=theirs, diff=d, flag=abs(d) > tol)
