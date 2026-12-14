"""The text freeze (engine.ingestion.market_data.freeze) holds on every public data file.

D1 ships with zero new public exposure: a tracked (or untracked, not ignored) data file under research/ or sectors/ holds
no string, link or number that was not public at the baseline commit freeze.BASE_COMMIT, except the SEC identity and
share-count fields (freeze.IDENTITY_*) and the stub. These tests walk every such file and check:
  - every string is verbatim in BASE's tracked text, the stub, a sec.gov link, a run's digest of a public file, or a
    value of an identity field;
  - every identity value says only what SEC data shows: no securities-market vocabulary, no link off sec.gov, and no figure
    but an SEC share count, accession, CIK, filing date, form, exchange symbol or a percentage of SEC share counts (checked
    here with rules of its own, not the engine's);
  - every link is verbatim in BASE's tracked text or on sec.gov;
  - every number outside the identity fields held the same value under the same key for the same record at BASE, or is
    a structured SEC field (a fundamentals block built from SEC companyfacts);
  - every markdown file is a fixed point of freeze_text (its lines are BASE lines, identity/template lines or stubs);
  - every tracked JSON file with a private twin equals licensing.public_copy(twin, path=<file>) (= freeze(public_copy(twin))).
The baseline text set is read once per run (freeze.base()); the twin check caches its verdict per input digest under
.cache/freeze/ so an unchanged tree is not recomputed. No private value is printed: failures report paths and counts.
"""
import hashlib, json, os, re, subprocess, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.environ.setdefault("SEC_CACHE_ONLY", "1")

from engine.ingestion.market_data import freeze as F, licensing as L

STUB = F.STUB
# the test's own reading of what an identity value may say (independent of freeze.identity_text_ok)
MARKET_WORDS = re.compile(r"market[\s_-]*cap|market\s+value|enterprise\s+value|\bEV\b|share\s+price|stock\s+price|closing\s+price|"
                          r"price\s+target|target\s+price|\bconsensus\b|\banalysts?\b|\bvaluation\b|52[- ]week|\btrad(?:es|ed|ing)\s+at\b|"
                          r"\bupside\b|\bP/E\b|\bmultiple\s+of\b|\bbroker|\brating\b|\bquote\s+(?:site|page)\b|stockanalysis|yahoo|"
                          r"\bfinviz|marketwatch|morningstar|\bprice\s+data\b|\bprices?\b|\bpriced\b|\bvalued\s+at\b", re.I)
ALLOWED_FIGURES = re.compile("|".join((
    r"https?://\S+",
    r"\d{10}-\d{2}-\d{6}",                                                   # accession
    r"(?:19|20)\d\d-[01]\d-[0-3]\d(?:T[\d:.]+Z?)?",                          # filing date, acceptance time
    r"\bCIK[\s#:]*\d{1,10}\b|\bcik:\d{1,10}\b",                              # CIK
    r"(?<![\d.,])\d{1,3}(?:,\d{3})+(?![\d,])",                               # share count (read before a form: "25,1..")
    r"\b\d{1,4}-for-\d{1,4}\b",                                                # split ratio of SEC share counts
    r"(?<![\w-])(?:F-6EF|F-6POS|F-6|S-8|10-KT|10-QT|10-K|10-Q|20-F|40-F|6-K|8-K12B|8-K12G3|8-K|8-A12[BG]|10-12[BG]|15-12[BG]|15-15D|15F-12[BG]|15F-15D|"
    r"25-NSE|S-1|F-1|S-4|F-4|S-3|F-3|424B\d|DEF\s?14A|11-K|1-A|25)(?:/A)?(?![\w-]|[.,]\d)",       # SEC form
    r"\b[A-Za-z][\w .&'/-]{0,40}:\s?[A-Z0-9][A-Z0-9.\-]{0,11}\b",          # EXCH:SYMBOL
    r"\b\d{4,6}\.[A-Z]{1,2}\b",                                              # home symbol 6501.T
    r"(?<![\d.,])\d{1,3}(?:,\d{3})+(?![\d,])",                               # share count
    r"[+\-−]?\d+(?:\.\d+)?%",                                           # percentage of SEC share counts
    r"\b(?:items?|Item)\s+\d\.\d\d(?:\s*(?:,|and)\s*\d\.\d\d)*",             # 8-K items
    r"\bD1\b|\bR\d\b|\bA2\b|\b12\(?[bg]\)?|\b15\(d\)|\bSection\s+1[25]\(?[a-z]?\)?",
)))
NAME_KEYS = ("name", "label", "parent", "company")
# keys that name market data: never a share count, an SEC figure or a quote date (the test's own list, whole words of the key)
MARKET_KEY_WORDS = {"price", "market", "cap", "ev", "pe", "float", "close", "volume", "adv", "yield", "dividend", "quote", "valuation",
                    "target", "consensus", "multiple", "pb", "ebitda", "evebitda", "return", "beta", "short", "bid", "ask", "last"}


def market_key(key):
    if re.search(r"quote|price|close|ebitda|valuation|consensus|dividend|marketcap", key or "", re.I): return True
    return any(w in MARKET_KEY_WORDS or w.rstrip("s") in MARKET_KEY_WORDS for w in re.split(r"[^a-z0-9]+", (key or "").lower()))


LISTING_KEYS = ("listing", "listings", "listing_check", "parent_listing", "other_venues", "exchange", "exchanges")
TICKER_KEYS = ("ticker", "tickers", "equity_ticker", "former_ticker", "former_tickers", "primary_ticker", "tickers_unverified")
SEC = re.compile(r"^https?://(?:[\w-]+\.)*sec\.gov(?:[/:?#]|$)", re.I)


def _git_files():
    return F.data_files(ROOT)


_LOADED = {}

def _load_all():
    if "files" not in _LOADED:
        js, md = {}, {}
        for rel in _git_files():
            p = os.path.join(ROOT, rel)
            text = open(p, encoding="utf-8").read()
            if rel.endswith(".json"):
                try: js[rel] = json.loads(text)
                except ValueError: js[rel] = None
            else: md[rel] = text
        _LOADED["files"] = (js, md)
    return _LOADED["files"]


def _template_digit_free(s):
    rx = F.T().digit_rx
    return rx.sub(" ", s) if rx is not None else s


def identity_value_problem(s, key):
    """Why the identity string s is not a plain SEC fact (None when it is)."""
    if MARKET_WORDS.search(s) or L.names_market_host(s): return "market words or host"
    for u in L.URL_RX.findall(s):
        if not SEC.match(u.strip().rstrip(".,;:)'\"")): return "a link off sec.gov"
    if key in NAME_KEYS:
        # a company name: plain words, a digit run of at most four, no grouped number, decimal, percentage or currency
        if re.search(r"\d,\d|\d\.\d|%|[$\u20ac\u00a3\u00a5]|\d{5,}", s): return "a figure in a company name"
        return None
    if key == "title" and re.search(r"(?:par|nominal|stated)\s+value|\bpar\b", s, re.I) and re.search(r"[$\u20ac\u00a3\u00a5]|[A-Za-z]{2,4}\s?[\d.]", s):
        # an SEC class title: the amount of its par value is the one figure it may state (this test's own reading of the amount)
        amt = r"(?:New\s+Israeli\s+Shekels?|[A-Za-z]{1,4}\$|[A-Za-z]{2,4}|[$\u20ac\u00a3\u00a5])?\s?[\d.,]*\d"
        per = r"(?:\s+\(?per(?:\s+\w+)?(?:\s+shares?)?\)?)?"
        par = re.sub(r"(?:(?:par|nominal|stated)\s+value\s+(?:of\s+)?" + amt + per + r"|" + amt + r"\s+(?:par|nominal|stated)\s+value" + per + r")", " ", s, flags=re.I)
        return None if not re.search(r"\d", par) else "a figure in a class title beyond its par value"
    code = r"(?:[A-Z][A-Za-z]{0,9}:)?[A-Za-z0-9][A-Za-z0-9.\-]{0,14}(?:\s*\((?:unverified|parent)\))?"
    if key in TICKER_KEYS and re.fullmatch(code + r"(?:\s*(?:/|,|\s)\s*" + code + r"){0,5}", s.strip()) \
            and not re.search(r"(?<![\w.])[a-z]{3,}(?![\w.])", re.sub(r"\((?:unverified|parent)\)", "", s)):
        return None
    if key in ("cik", "ciks") and re.fullmatch(r"\d{1,10}", s.strip()): return None          # a CIK, zero-padded or not
    t = _template_digit_free(ALLOWED_FIGURES.sub(" ", s))
    if key in LISTING_KEYS: t = re.sub(r"(?<![\d.,$])\b\d{4,6}\b(?![\d.,%])", " ", t)     # a bare home symbol (KRX 000660)
    if re.search(r"\d", t): return "a figure that is not an SEC count, accession, CIK, date, form or symbol"
    return None


def sec_figure(np):
    """A structured SEC field: a value in a fundamentals block (built from SEC companyfacts) under a key that is no market word."""
    keys = [e for e in np if isinstance(e, str)]
    return bool(keys) and any(k in ("f", "fundamentals") for k in keys[:-1]) and not MARKET_WORDS.search(keys[-1].replace("_", " ")) \
        and not re.search(r"market|price|quote|cap$|^ev|enterprise|valuation|float|target|consensus", keys[-1], re.I) \
        and not market_key(keys[-1])


def walk_values(o, visit, keys=(), mode=None, parent=None, np=()):
    """visit(value, keys, mode, record path) for every scalar of o; mode: the identity class (freeze._identity_kind)."""
    if isinstance(o, dict):
        for k, v in o.items():
            m = mode or F._identity_kind(k, v, o, keys)
            walk_values(v, visit, keys + (k,), m, o, np + (k,))
    elif isinstance(o, list):
        for i, v in enumerate(o): walk_values(v, visit, keys, mode, parent, np + (F._rid(v, i),))
    else:
        visit(o, keys, mode, np)


class TestPublicStrings(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.B = F.base()
        cls.js, cls.md = _load_all()

    def test_baseline_is_read_from_git(self):
        self.assertTrue(len(self.B.text) > 100000 and len(self.B.urls) > 1000, "the BASE text set looks empty")
        self.assertEqual(F.BASE_COMMIT, "e277a58")

    def test_every_string_is_base_text_identity_or_the_stub(self):
        bad = {}
        for rel, o in self.js.items():
            if o is None: continue
            def visit(v, keys, mode, np):
                if not isinstance(v, str) or v == STUB or self.B.has_text(v): return
                if mode == "digest" and re.fullmatch(r"[0-9a-f]{12}", v): return
                if sec_figure(np) and not re.search(r"quote|price|close", keys[-1] if keys else "", re.I) \
                        and re.fullmatch(r"(?:19|20)\d\d-[01]\d-[0-3]\d", v): return
                if re.fullmatch(r"\d{10}-\d{2}-\d{6}", v) and mode == "leaf": return                      # an SEC accession
                if L.URL_RX.fullmatch(v.strip()) and SEC.match(v.strip()): return
                k = keys[-1] if keys else None
                if mode in ("leaf", "tree") and identity_value_problem(v, k) is None: return
                if mode == "screen" and identity_value_problem(v, k) is None and F._SCREEN_IDENTITY.search(v): return
                bad[rel] = bad.get(rel, 0) + 1
            walk_values(o, visit)
        self.assertEqual(bad, {}, "strings that are neither BASE text, the stub nor an identity value (counts per file)")

    def test_identity_fields_hold_only_sec_facts(self):
        bad = {}
        for rel, o in self.js.items():
            if o is None: continue
            def visit(v, keys, mode, np):
                if mode not in ("leaf", "tree", "screen") or not isinstance(v, str) or v == STUB or self.B.has_text(v): return
                why = identity_value_problem(v, keys[-1] if keys else None)
                if why: bad.setdefault(rel, {}).setdefault(why, 0); bad[rel][why] += 1
            walk_values(o, visit)
        self.assertEqual(bad, {}, "identity values that say more than SEC data shows (counts per file and reason)")

    def test_identity_numbers_are_share_counts_or_counts(self):
        bad = {}
        for rel, o in self.js.items():
            if o is None: continue
            def visit(v, keys, mode, np):
                if isinstance(v, bool) or not isinstance(v, (int, float)) or mode is None: return
                if self.B.has_number(rel, np, v): return
                if market_key(str(keys[-1] if keys else "")) or \
                        not re.search(r"(?:^|_)(?:shares?|yoy|pct|percent|count|cik|ratio|factor)(?:_|$)|^n$", str(keys[-1] if keys else "")):
                    bad[rel] = bad.get(rel, 0) + 1
            walk_values(o, visit)
        self.assertEqual(bad, {}, "numbers in identity fields that are no share count, change of one, or count")

    def test_every_link_is_base_or_on_sec_gov(self):
        bad = {}
        for rel, o in list(self.js.items()) + list(self.md.items()):
            text = json.dumps(o, ensure_ascii=False) if not isinstance(o, str) else o
            for u in L.URL_RX.findall(text):
                u = u.rstrip("\\")
                if SEC.match(F._norm_url(u)) or self.B.has_url(u): continue
                bad[rel] = bad.get(rel, 0) + 1
        self.assertEqual(bad, {}, "links that were not public at BASE and are not on sec.gov (counts per file)")

    def test_every_number_held_the_same_value_at_base(self):
        bad = {}
        for rel, o in self.js.items():
            if o is None: continue
            def visit(v, keys, mode, np):
                if isinstance(v, bool) or not isinstance(v, (int, float)) or mode is not None: return
                if self.B.has_number(rel, np, v) or sec_figure(np): return
                bad[rel] = bad.get(rel, 0) + 1
            walk_values(o, visit)
        self.assertEqual(bad, {}, "numbers outside the identity fields that BASE did not hold for the same record and key")

    def test_dict_keys_are_field_names_or_base_text(self):
        bad = {}
        ident = re.compile(r"[A-Za-z_][\w-]*|cik:\d{10}|\d{1,10}")
        for rel, o in self.js.items():
            def walk(o, mode, keys=()):
                if isinstance(o, dict):
                    for k, v in o.items():
                        if not (ident.fullmatch(k) or k in self.B.keys or self.B.has_text(k) or mode and identity_value_problem(k, None) is None):
                            bad[rel] = bad.get(rel, 0) + 1
                        walk(v, mode or F._identity_kind(k, v, o, keys), keys + (k,))
                elif isinstance(o, list):
                    for v in o: walk(v, mode, keys)
            walk(o, None)
        self.assertEqual(bad, {}, "dict keys that are no field name, BASE key or text, or identity value")

    def test_run_digests_hash_the_tracked_research_file(self):
        bad = []
        for rel, o in self.js.items():
            if not isinstance(o, dict) or not isinstance(o.get("runs"), list): continue
            for r in o["runs"]:
                if not isinstance(r, dict): continue
                d, src = r.get("digest"), r.get("source")
                if not isinstance(d, str) or d == STUB or self.B.has_text(d): continue
                p = os.path.join(ROOT, src) if isinstance(src, str) else None
                if not p or not os.path.isfile(p):
                    bad.append((rel, "no source")); continue
                pub = json.load(open(p, encoding="utf-8"))
                if hashlib.sha1(json.dumps(pub, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:12] != d:
                    bad.append((rel, src))
        self.assertEqual(bad, [], "a run digest that is not the digest of its tracked (public) research file")


class TestMarkdown(unittest.TestCase):
    def test_every_report_is_a_fixed_point_of_the_freeze(self):
        _, md = _load_all()
        bad = {}
        for rel, text in md.items():
            out = F.freeze_text(text, rel)
            if out != text:
                a, b = text.split("\n"), out.split("\n")
                bad[rel] = sum(1 for x, y in zip(a, b) if x != y) + abs(len(a) - len(b))
        self.assertEqual(bad, {}, "report lines that are neither BASE lines, identity/template lines nor stubs (counts per file)")


def _twin_cache_key(rel, o=None):
    """A digest of every input of public_copy(twin, path) for rel: the twin and tracked bytes, the tracked research files its
    runs cite (their digests are recomputed), the engine source, the private quotes files and the private twins (the
    market-day registry reads them all)."""
    h = hashlib.sha1()
    for p in (os.path.join(ROOT, "private", rel), os.path.join(ROOT, rel)):
        h.update(open(p, "rb").read())
    for r in (o.get("runs") if isinstance(o, dict) and isinstance(o.get("runs"), list) else []):
        src = r.get("source") if isinstance(r, dict) else None
        if isinstance(src, str) and os.path.isfile(os.path.join(ROOT, src)): h.update(open(os.path.join(ROOT, src), "rb").read())
    h.update(_env_digest().encode())
    return h.hexdigest()


_ENV = {}

def _env_digest():
    if "d" not in _ENV:
        h = hashlib.sha1(F.BASE_COMMIT.encode())
        for d, _, fs in sorted(os.walk(os.path.join(ROOT, "engine"))):
            for f in sorted(fs):
                if f.endswith(".py"): h.update(open(os.path.join(d, f), "rb").read())
        for d, _, fs in sorted(os.walk(os.path.join(ROOT, "private"))):
            if os.path.relpath(d, ROOT).split(os.sep)[:2] == ["private", "licensing-track"]: continue
            for f in sorted(fs):
                if not f.endswith((".json", ".csv", ".md")): continue
                p = os.path.join(d, f)
                st = os.stat(p)
                h.update(f"{os.path.relpath(p, ROOT)}:{st.st_size}:{st.st_mtime_ns}".encode())
        _ENV["d"] = h.hexdigest()
    return _ENV["d"]


class TestTwins(unittest.TestCase):
    def test_every_twinned_json_file_is_the_frozen_public_copy_of_its_twin(self):
        js, _ = _load_all()
        pairs = [rel for rel in js if os.path.isfile(os.path.join(ROOT, "private", rel))]
        if not pairs: self.skipTest("no private twins here")
        cache_p = os.path.join(ROOT, ".cache", "freeze", "twins.json")
        try: cache = json.load(open(cache_p))
        except (OSError, ValueError): cache = {}
        bad, new = [], {}
        for rel in pairs:
            key = _twin_cache_key(rel, js[rel])
            if cache.get(rel) == key:
                new[rel] = key; continue
            full = json.load(open(os.path.join(ROOT, "private", rel), encoding="utf-8"))
            if js[rel] == L.public_copy(full, path=os.path.join(ROOT, rel)): new[rel] = key
            else: bad.append(rel)
        os.makedirs(os.path.dirname(cache_p), exist_ok=True)
        json.dump(new, open(cache_p, "w"))
        self.assertEqual(bad, [], "tracked files that are not licensing.public_copy(twin, path) (rewrite them with licensing.write_split "
                                  "or python -m engine.ingestion.market_data.freeze refresh <file>)")


class TestFreezeRules(unittest.TestCase):
    """The freeze on synthetic values (a made-up company in 2031) against the real baseline."""
    REL = "research/discovery/candidates.json"

    def freeze(self, full, pub=None):
        return F.freeze_json(full, json.loads(json.dumps(pub if pub is not None else full)), self.REL)

    def test_a_new_string_is_stubbed_and_a_base_string_kept(self):
        base_s = next(s for s in sorted(F.base().text) if len(s) > 40 and not L.URL_RX.search(s))
        out = self.freeze(dict(note="Zyqxo's stock rallied 31% into the 2031 close.", kept=base_s))
        self.assertEqual(out["note"], STUB)
        self.assertEqual(out["kept"], base_s)

    def test_links_are_base_or_sec(self):
        out = self.freeze(dict(url="https://www.sec.gov/Archives/edgar/data/1/000000000131000001/x.htm", link="https://example.org/zyqxo-2031"))
        self.assertTrue(out["url"].startswith("https://www.sec.gov/"))
        self.assertEqual(out["link"], STUB)

    def test_a_number_not_at_base_is_nulled_and_licensed_numbers_stay_null(self):
        out = self.freeze(dict(name="Zyqxo 2031 Corp", revenue_usd=123456789, market_cap_usd=None))
        self.assertIsNone(out["revenue_usd"]); self.assertIsNone(out["market_cap_usd"])

    def test_identity_fields_come_from_the_full_object(self):
        full = dict(name="Zyqxo 2031 Corp", cik="0009999999", shares_basis="cover-page shares outstanding 37,010,000 (2031-02-03) to "
                    "38,000,000 (2032-02-03)", listing="Nasdaq:ACME", equity_reason="EQUITY_UNRESOLVED",
                    reporting_status=dict(status="reporting", form="10-K", accession="0009999999-31-000001", date="2031-02-03",
                                          url="https://www.sec.gov/Archives/edgar/data/9999999/000999999931000001/a.htm"))
        pub = dict(full, shares_basis=STUB)
        out = self.freeze(full, pub)
        self.assertEqual(out["shares_basis"], full["shares_basis"])
        self.assertEqual(out["reporting_status"], full["reporting_status"])
        self.assertEqual(out["listing"], "Nasdaq:ACME")

    def test_an_identity_field_with_market_words_or_a_price_is_not_identity(self):
        full = dict(listing_check="Nasdaq:ACME; market cap $456.7M at the 2031-03-14 close", shares_note="Shares 37,010,000 at $12.34")
        out = self.freeze(full)
        self.assertEqual(out["listing_check"], STUB)
        self.assertEqual(out["shares_note"], STUB)

    def test_markdown_lines(self):
        base_line = next(l for l in sorted(F.base().lines) if len(l) > 60 and not l.lstrip().startswith("|"))
        text = "\n".join([base_line, "- Zyqxo rallied 31% into the 2031 close", "", "| Zyqxo 2031 Corp | 0009999999-31-000001 |"])
        out = F.freeze_text(text).split("\n")
        self.assertEqual(out[0], base_line)
        self.assertEqual(out[1], "- " + STUB)
        self.assertEqual(out[3], f"| {STUB} | 0009999999-31-000001 |")
        self.assertEqual(F.freeze_text("\n".join(out)), "\n".join(out))

    def test_the_restore_keeps_no_figure_of_a_withheld_cap_at_any_precision(self):
        # the synthetic cap of tests/test_quotes_private.py (3141592653), no real one
        R = F.Restore(caps=[(3141592653.0, set(), set())])
        for s in ("Zyqxo was worth about $3.14B in 2031.", "a 3.14bn company", "US$ 3,142 million", "$3141.6M"):
            self.assertTrue(R._gives_cap(s), s)
        for s in ("Zyqxo's 2031 revenue was $2.9B.", "37,010,000 shares", "Form 10-K for 2031"):
            self.assertFalse(R._gives_cap(s), s)

    def test_the_restore_reads_only_a_citation_the_copy_keeps(self):
        # a BASE string is restored for its SEC citation only while that citation stays in the copy: so the public copy of the
        # public copy restores the same strings (a fixed point)
        base_s = next(s for s in sorted(F.base().text) if len(s) > 40 and not L.URL_RX.search(s) and not L.names_market_host(s))
        sec = "https://www.sec.gov/Archives/edgar/data/9999999/000999999931000001/a.htm"
        rec = dict(note=base_s, source=dict(url=sec))
        R = F.Restore()
        self.assertTrue(R.string(base_s, rec))
        R.gone = {id(rec["source"]["url"])}
        self.assertFalse(R.string(base_s, rec))
        self.assertFalse(R.string(base_s, dict(note=base_s, source=dict(url="https://example.org/zyqxo-2031"))))
        self.assertTrue(R.item(rec, [base_s, sec]) or not F.base().has_text(sec))     # the item's own citation goes with it

    def test_only_public_data_files_of_this_repo_are_frozen(self):
        self.assertEqual(F.frozen_path(os.path.join(F.REPO, "research", "x.md")), "research/x.md")
        self.assertIsNone(F.frozen_path(os.path.join(F.REPO, "private", "research", "x.md")))
        self.assertIsNone(F.frozen_path(os.path.join(F.REPO, "docs", "GLOSSARY.md")))
        self.assertIsNone(F.frozen_path("/tmp/elsewhere/research/x.md"))


class TestHardening(unittest.TestCase):
    """Closed review findings F1-F6 and restorations S1-S3, on synthetic inputs (a made-up company in 2031)."""
    REL = "research/zz_probe.json"

    def freeze(self, full, pub=None, rel=None):
        return F.freeze_json(full, json.loads(json.dumps(pub if pub is not None else full)), rel or self.REL)

    # ---- F1: a company name is a plain name
    def test_f1_company_names_hold_no_figure_of_a_market_or_share_count(self):
        for bad in ("Acme Corp has 81,634,058 shares", "Acme Corp 1,234,567,890", "Acme Corp 12.5% owned", "Acme $5 Corp", "Acme Corp 81634058",
                    "Acme Corp 3.5", "Acme Corp EUR 5 million", "Acme Corp 5 billion", "Acme Corp market cap", "Acme Corp stock price"):
            for key in ("name", "label", "parent", "company"):
                self.assertFalse(F.identity_text_ok(bad, key), (key, bad))
        for good in ("3M Company", "II-VI", "Toho Titanium Co., Ltd.", "Sintokogio, Ltd.", "Sintokogio (3DCeram Sinto)", "7-Eleven"):
            self.assertTrue(F.identity_text_ok(good, "name"), good)
        out = self.freeze(dict(name="Acme Corp has 81,634,058 shares", ticker="ACME"))
        self.assertEqual(out["name"], STUB)
        out = self.freeze(dict(name="3M Company", ticker="MMM"))
        self.assertEqual(out["name"], "3M Company")

    # ---- F2: the private value is never restored over a value the licensing pass withheld or changed
    def test_f2_a_withheld_name_is_not_restored(self):
        full = dict(chains=[dict(name="Acme Corp 1,234,567,890", ticker="ACME", market_cap=1234567890)])
        pub = L.public_copy(json.loads(json.dumps(full)), path=os.path.join(ROOT, self.REL), stats={})
        self.assertEqual(pub["chains"][0]["name"], STUB)
        self.assertIsNone(pub["chains"][0]["market_cap"])
        self.assertEqual(L.public_copy(json.loads(json.dumps(full)), path=os.path.join(ROOT, self.REL), stats={}), pub)
        # a plain name the pass withheld stays withheld (the freeze never prefers the private value for a name)
        out = self.freeze(dict(name="Zyqxo Holdings", ticker="ZYQX"), dict(name=STUB, ticker="ZYQX"))
        self.assertEqual(out["name"], STUB)
        # a value the pass replaced by another public value is the pass's value
        out = self.freeze(dict(name="Acme Corp", ticker="ACME", listing="Nasdaq:ACME"), dict(name="Acme Inc", ticker="ACME", listing="Nasdaq:ACMX"))
        self.assertEqual((out["name"], out["listing"]), ("Acme Inc", "Nasdaq:ACMX"))
        # the real repro of the review: the market cap is null, the name carrying its figure is withheld
        full = dict(companies=[dict(name="Acme Corp 1,234,567,890", ticker="ACME", market_cap=1234567890, securities=[])])
        pub = L.public_copy(json.loads(json.dumps(full)), path=os.path.join(ROOT, self.REL), stats={})
        self.assertEqual(pub["companies"][0]["name"], STUB)
        self.assertIsNone(pub["companies"][0]["market_cap"])

    def test_f2_share_count_text_the_pass_withheld_is_still_restored_from_the_full_file(self):
        full = dict(cik="0009999999", shares_basis="cover-page shares outstanding 37,010,000 (2031-02-03)")
        out = self.freeze(full, dict(full, shares_basis=STUB))
        self.assertEqual(out["shares_basis"], full["shares_basis"])
        full["shares_basis"] = "cover-page shares outstanding 37,010,000, market cap $456.7M"
        self.assertEqual(self.freeze(full, dict(full, shares_basis=STUB))["shares_basis"], STUB)

    # ---- F3: numbers under an identity tree
    def test_f3_market_keys_are_no_identity_numbers(self):
        for key in ("pe_ratio", "ev_ratio", "price_per_share", "market_cap_share", "float_shares", "last_close", "short_interest_shares",
                    "dividend_yield_pct", "beta_factor", "bid_count", "target_price_ratio", "pb_ratio"):
            self.assertFalse(F.identity_ok(12.5, key), key)
        for key in ("shares_outstanding", "shares_yoy_pct", "class_shares", "cik", "shares_yoy", "n", "count", "withheld_count", "shares_from"):
            self.assertTrue(F.identity_ok(5, key), key)
        out = self.freeze(dict(share_dilution=dict(shares_yoy=4.1, pe_ratio=31.4, price_per_share=12.3, float_shares=1000, shares_to=38000000)),
                          rel="research/zz_probe.json")
        self.assertEqual(out["share_dilution"], dict(shares_yoy=4.1, pe_ratio=None, price_per_share=None, float_shares=None, shares_to=38000000))
        out = self.freeze(dict(securities=[dict(ticker="ACME", market_cap_share=7, class_shares=100)]))
        self.assertEqual(out["securities"], [dict(ticker="ACME", market_cap_share=None, class_shares=100)])

    # ---- F4: fundamentals blocks
    def test_f4_market_figures_in_a_fundamentals_block_are_nulled(self):
        f = dict(revenue=1.5e9, shares_outstanding=3.7e7, last_close=12.3, close=12.0, volume=1000, adv_usd=5e6, evebitda=8.1, ev_ebitda=8.0,
                 pb=2.3, dividend_yield=0.02, quote_date="2031-03-14", price_date="2031-03-14", close_date="2031-03-14", period_end="2031-01-31")
        out = self.freeze(dict(f=f, fundamentals=dict(f)))
        for blk in (out["f"], out["fundamentals"]):
            self.assertEqual((blk["revenue"], blk["shares_outstanding"], blk["period_end"]), (1.5e9, 3.7e7, "2031-01-31"))
            for k in ("last_close", "close", "volume", "adv_usd", "evebitda", "ev_ebitda", "pb", "dividend_yield"):
                self.assertIsNone(blk[k], k)
            for k in ("quote_date", "price_date", "close_date"):
                self.assertEqual(blk[k], STUB, k)
        self.assertFalse(F.sec_field(("f", "last_close")))
        self.assertTrue(F.sec_field(("f", "revenue")))
        self.assertFalse(F.sec_day(("f", "quote_date")))
        self.assertTrue(F.sec_day(("f", "period_end")))

    # ---- F5: refresh and main only touch public data paths
    def test_f5_refresh_refuses_paths_that_are_not_public_data(self):
        for rel in ("private/research/a.json", "../x.json", "research/../x.json", "/etc/passwd.json", os.path.join(ROOT, "research", "a.json"),
                    "docs/GLOSSARY.md", "research/a.txt", "private/sectors/x/y.md", "web/x.json", "", "research//a.json", "research\\..\\x.json"):
            with self.assertRaises(ValueError, msg=rel):
                F.refresh(rel, write=False)
            with self.assertRaises(ValueError, msg=rel):
                F.main(["report", rel])
        self.assertEqual(F.check_rel("research/discovery/candidates.json"), "research/discovery/candidates.json")
        self.assertEqual(F.check_rel("sectors/datacenter/site/chains.json"), "sectors/datacenter/site/chains.json")

    def test_f5_a_refused_path_writes_nothing(self):
        import tempfile
        with tempfile.TemporaryDirectory() as root:
            os.makedirs(os.path.join(root, "private", "research")); os.makedirs(os.path.join(root, "research"))
            priv = os.path.join(root, "private", "research", "a.json")
            open(priv, "w").write('{"market_cap": 123456789}')
            with self.assertRaises(ValueError): F.refresh("private/research/a.json", root=root)
            self.assertEqual(open(priv).read(), '{"market_cap": 123456789}')
            os.symlink(os.path.join(root, "private"), os.path.join(root, "research", "link"))
            with self.assertRaises(ValueError): F.refresh("research/../private/research/a.json", root=root)

    # ---- F6: status words
    def test_f6_only_listing_reporting_and_workflow_statuses_are_identity(self):
        for w in ("overweight", "outperform", "oversold", "cheap", "undervalued", "buy", "strong buy", "upgrade", "bullish", "fully priced"):
            self.assertEqual(self.freeze(dict(ticker="ACME", status=w))["status"], STUB, w)
        for w in ("exchange_listed", "otc", "delisted", "pending", "unresolved", "none", "active", "terminated", "suspended", "public",
                  "private", "subsidiary", "acquired", "state_owned", "ok", "confirmed"):
            self.assertIn(w, F._STATUS_WORDS)
            self.assertEqual(self.freeze(dict(ticker="ACME", status=w))["status"], w, w)
        for w in ("overweight", "outperform", "oversold", "cheap"):
            self.assertNotIn(w, F._STATUS_WORDS)

    # ---- S1: SEC class titles and accessions
    def test_s1_class_titles_and_accessions_are_identity(self):
        for t in ("Common Stock, par value $0.01 per share", "Common Stock, $.10 par value", "Class A Common Stock, par value $0.00001 per share",
                  "Ordinary Shares, nominal value NIS 0.01 per share", "Ordinary Shares, par value NT$10 per share",
                  "Common shares, nominal value \u20ac0.04 per share", "Common Stock ($1.00 par value)", "Common Stock, Without Par Value"):
            out = self.freeze(dict(ticker="ACME", securities=[dict(ticker="ACME", title=t, security_type="common")]))
            self.assertEqual(out["securities"][0]["title"], t, t)
        for t in ("Common Stock, par value $0.01 per share, 810,000 shares", "Common Stock priced at $5 per share",
                  "Common Stock, par value $0.01 per share, market cap $456.7M", "Redeemable Warrants at an exercise price of $11.50 per share"):
            out = self.freeze(dict(ticker="ACME", securities=[dict(ticker="ACME", title=t, security_type="common")]))
            self.assertEqual(out["securities"][0]["title"], STUB, t)
        out = self.freeze(dict(ticker="ACME", latest_filing=dict(form="10-K", filed="2031-02-03", accession="0009999999-31-000001")))
        self.assertEqual(out["latest_filing"]["accession"], "0009999999-31-000001")
        out = self.freeze(dict(note=dict(accession="0009999999-31-000001", other="0009999999-31-0000012")))
        self.assertEqual(out["note"]["accession"], "0009999999-31-000001")
        self.assertEqual(out["note"]["other"], STUB)

    # ---- S2: a company name with a short digit run
    def test_s2_a_name_with_digits_is_a_plain_name(self):
        full = dict(connections=dict(companies=[dict(name="Sintokogio (3DCeram Sinto)", listing="TSE:6339")]))
        self.assertEqual(self.freeze(full)["connections"]["companies"][0]["name"], "Sintokogio (3DCeram Sinto)")

    # ---- S3: part names the licensing pass withheld for a size
    def test_s3_part_names_and_the_names_that_point_to_them(self):
        def node(i, name, **kw): return dict(id=i, name=name, level=1, **kw)
        # BASE strings (verbatim in the baseline commit)
        soi, wafer, sic, fab = ("Photonics-SOI wafers (200/300mm)", "300 mm prime silicon wafers (and polysilicon, quartz crucibles)",
                                "4H-SiC substrates (150/200 mm)", "200 mm silicon wafer fab capacity for IGBT dies")
        for s in (soi, wafer, sic, fab): self.assertTrue(F.base().has_text(s), s)
        full = dict(chains=[
            dict(chain="optical", nodes=[node("photonics-soi-wafers", soi, links=[dict(chain="ai-chips", node_id="silicon-wafers-300mm", name=wafer)],
                                              children=[dict(id="silicon-wafers-300mm", name="300 mm prime silicon wafers (donor and handle wafers)")]),
                                         node("silicon-wafers-300mm", "300 mm prime silicon wafers (donor and handle wafers)")]),
            dict(chain="ai-chips", nodes=[node("silicon-wafers-300mm", wafer)]),
            dict(chain="gas-turbines", nodes=[node("sic-igbt-power-modules", "High-current IGBT and SiC MOSFET power modules (1200V and above)",
                                                   children=[dict(id="sic-substrates", name=sic), dict(id="8-inch-silicon-wafer-foundry", name=fab),
                                                             dict(id="unrelated", name="a name of no node: 4H-SiC (150/200 mm)")]),
                                              node("sic-substrates", sic), node("8-inch-silicon-wafer-foundry", fab)])])
        pub = json.loads(json.dumps(full))
        pub["chains"][0]["nodes"][0]["name"] = STUB                       # withheld by the licensing pass ("held" figures)
        pub["chains"][0]["nodes"][0]["links"][0]["name"] = STUB
        pub["chains"][0]["nodes"][0]["children"][0]["name"] = STUB
        pub["chains"][2]["nodes"][0]["children"][0]["name"] = STUB
        pub["chains"][2]["nodes"][0]["children"][1]["name"] = STUB
        pub["chains"][2]["nodes"][0]["children"][2]["name"] = STUB
        out = F.freeze_json(full, pub, "sectors/datacenter/site/chains.json")
        o = out["chains"][0]["nodes"][0]
        self.assertEqual(o["name"], soi)
        self.assertEqual(o["links"][0]["name"], wafer)
        self.assertEqual(o["children"][0]["name"], "300 mm prime silicon wafers (donor and handle wafers)")
        c = out["chains"][2]["nodes"][0]["children"]
        self.assertEqual((c[0]["name"], c[1]["name"]), (sic, fab))
        self.assertEqual(c[2]["name"], STUB)                               # no node of that name: stays withheld
        # prose and market text are not opened up: a node name that is not BASE text or has a figure stays withheld
        full2 = dict(chains=[dict(chain="x", nodes=[node("a", "Zyqxo wafers (200/300mm) 2031 rally of 31%"), node("b", "Zyqxo 2031 wafers (200/300mm)"),
                                                    node("c", "Zyqxo market cap $5.1B wafers")])])
        pub2 = json.loads(json.dumps(full2))
        for n in pub2["chains"][0]["nodes"]: n["name"] = STUB
        out2 = F.freeze_json(full2, pub2, "sectors/datacenter/site/chains.json")
        self.assertEqual([n["name"] for n in out2["chains"][0]["nodes"]], [STUB] * 3)
        self.assertFalse(F.part_name_ok("Photonics-SOI wafers (200/300mm) priced at $5"))


if __name__ == "__main__":
    unittest.main()
