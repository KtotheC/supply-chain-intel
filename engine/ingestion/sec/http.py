"""Polite, cached HTTP for SEC: sec.gov requires a contact address in the User-Agent.

The address is read from $SEC_CONTACT or ~/.config/dc-supply-chain/sec_contact
(set it yourself; it is never written into code or output).

Filed documents are cached for good; endpoints that change when a company files
(submissions, XBRL companyfacts, company_tickers.json, full-text search) are fetched
again once the cached copy is a day old. SEC_CACHE_ONLY=1 uses cached copies of any age.
"""
import fcntl, gzip, hashlib, os, re, threading, time, urllib.request
from engine import config

def _contact():
    v = os.environ.get("SEC_CONTACT")
    if not v:
        f = os.path.expanduser("~/.config/dc-supply-chain/sec_contact")
        if os.path.exists(f):
            v = open(f).read().strip()
    return v

CONTACT = _contact()
GENERIC = {"User-Agent": "DCSupplyChainMap/0.1", "Accept-Encoding": "gzip"}

SETUP = ("www.sec.gov refused the request: it needs a declared contact in the User-Agent. Either add a network "
         "secret for *.sec.gov with header User-Agent = '<tool name> <your email>' (cloud sessions: the proxy adds it), "
         "set SEC_CONTACT, or write your email to ~/.config/dc-supply-chain/sec_contact")

def headers(url):
    """www.sec.gov needs a declared contact. With none configured here we send the generic
    name, and a network proxy that holds the contact replaces it (cloud sessions)."""
    if CONTACT and "://www.sec.gov/" in url:
        return {"User-Agent": "DCSupplyChainMap " + CONTACT, "Accept-Encoding": "gzip"}
    return GENERIC
CACHE = os.path.join(config.CACHE, "docs")
os.makedirs(CACHE, exist_ok=True)
_lock = threading.Lock()
# One timestamp file shared by every process on this machine, so parallel research
# agents together stay under SEC's 10 requests/second.
_STAMP = os.path.join(config.CACHE, "sec_rate.lock")

def _wait_turn(min_interval):
    with _lock, open(_STAMP, "a+") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        try:
            f.seek(0)
            try: last = float(f.read().strip() or 0)
            except ValueError: last = 0.0
            wait = min_interval - (time.time() - last)
            if wait > 0: time.sleep(wait)
            f.seek(0); f.truncate(); f.write(repr(time.time())); f.flush()
        finally:
            fcntl.flock(f, fcntl.LOCK_UN)

def _cache_read(fn):
    try:
        return gzip.open(fn).read()
    except (OSError, EOFError):
        return None          # missing, or a partial file from an interrupted run

DAY = 86400
# A filed document (an accession folder's files, or the full submission .txt) never changes.
_IMMUTABLE = re.compile(r"^https?://www\.sec\.gov/Archives/edgar/data/\d+/(?:\d{18}/[^/?#]+|\d{10}-\d{2}-\d{6}\.txt)$")

def default_max_age(url):
    """Seconds a cached copy of url stays current; None means forever.
    Filed documents never change. Everything else (data.sec.gov submissions and XBRL
    companyfacts, www.sec.gov/files/company_tickers.json, full-text search, folder
    listings) changes when a company files, so it is fetched again after a day."""
    return None if _IMMUTABLE.match(url) else DAY

def _cache_only():
    """SEC_CACHE_ONLY=1 uses cached copies whatever their age (offline runs, reproducing
    a past run). It is an explicit choice: stale data is never used silently."""
    return os.environ.get("SEC_CACHE_ONLY", "").strip().lower() in ("1", "true", "yes")

_DEFAULT = object()

def fetch(url, min_interval=0.13, max_age=_DEFAULT):
    """Return bytes for url, cached gzip on disk. About 7 requests/second across all
    threads and processes on this machine.

    max_age: seconds a cached copy stays current (None = forever, 0 = always refetch);
    by default default_max_age(url). An expired copy is fetched again; if that fails the
    error is raised rather than the old copy returned (unless SEC_CACHE_ONLY=1)."""
    fn = os.path.join(CACHE, hashlib.sha1(url.encode()).hexdigest() + ".gz")
    if max_age is _DEFAULT: max_age = default_max_age(url)
    if os.path.exists(fn):
        fresh = max_age is None or _cache_only()
        if not fresh:
            try: fresh = time.time() - os.path.getmtime(fn) < max_age
            except OSError: fresh = False
        if fresh:
            b = _cache_read(fn)
            if b is not None: return b
    for i in range(5):
        _wait_turn(min_interval)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers(url)), timeout=90) as r:
                b = r.read()
                if r.headers.get("Content-Encoding") == "gzip":
                    b = gzip.decompress(b)
            if b"Request Rate Threshold Exceeded" in b[:3000] or b"Undeclared Automated Tool" in b[:3000]:
                raise IOError("SEC rate limit page")
            tmp = f"{fn}.{os.getpid()}.{threading.get_ident()}.tmp"
            with gzip.open(tmp, "wb") as f: f.write(b)
            os.replace(tmp, fn)
            return b
        except urllib.error.HTTPError as e:
            if e.code == 404: return b""
            time.sleep(3 * (i + 1))
        except Exception:
            time.sleep(3 * (i + 1))
    stale = ("\nA cached copy exists but is past max_age (or unreadable), so it is not used. Set SEC_CACHE_ONLY=1 "
             "to use cached SEC data whatever its age." if os.path.exists(fn) else "")
    raise RuntimeError(("failed " + url) + ("\n" + SETUP if "://www.sec.gov/" in url else "") + stale)

HEAD_BYTES = 1_500_000

def fetch_head(url, n=HEAD_BYTES, min_interval=0.13):
    """The first n bytes of url (a filed document), cached on disk apart from the whole document (a 20-F can run to 10 MB;
    its cover-page footnotes sit in the first megabyte or so). A cached whole copy is used when there is one. The request
    stops reading after n bytes (SEC answers byte ranges with the whole file). Under SEC_CACHE_ONLY=1 an uncached head
    raises LookupError rather than going to the network."""
    whole = os.path.join(CACHE, hashlib.sha1(url.encode()).hexdigest() + ".gz")
    if os.path.exists(whole):
        b = _cache_read(whole)
        if b is not None: return b[:n]
    fn = os.path.join(CACHE, hashlib.sha1(f"{url}#head={n}".encode()).hexdigest() + ".gz")
    if os.path.exists(fn):
        b = _cache_read(fn)
        if b is not None: return b
    if _cache_only(): raise LookupError("not cached: head of " + url)
    for i in range(5):
        _wait_turn(min_interval)
        try:
            h = {k: v for k, v in headers(url).items() if k != "Accept-Encoding"}
            with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=90) as r:
                b = r.read(n)
            if b"Request Rate Threshold Exceeded" in b[:3000] or b"Undeclared Automated Tool" in b[:3000]:
                raise IOError("SEC rate limit page")
            tmp = f"{fn}.{os.getpid()}.{threading.get_ident()}.tmp"
            with gzip.open(tmp, "wb") as f: f.write(b)
            os.replace(tmp, fn)
            return b
        except urllib.error.HTTPError as e:
            if e.code == 404: return b""
            time.sleep(3 * (i + 1))
        except Exception:
            time.sleep(3 * (i + 1))
    raise RuntimeError("failed (head) " + url + ("\n" + SETUP if "://www.sec.gov/" in url else ""))

def check():
    """One uncached request to www.sec.gov; True if it serves content, not the block page."""
    req = urllib.request.Request("https://www.sec.gov/cgi-bin/browse-edgar?action=getcurrent&count=10&output=atom", headers=headers("https://www.sec.gov/"))
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            b = r.read()
            if r.headers.get("Content-Encoding") == "gzip": b = gzip.decompress(b)
    except urllib.error.HTTPError as e:
        b = e.read()
    ok = b"<feed" in b[:2000]
    print("www.sec.gov:", "ok" if ok else "blocked\n" + SETUP)
    return ok

if __name__ == "__main__":
    check()
