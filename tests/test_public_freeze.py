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
        and not re.search(r"market|price|quote|cap$|^ev|enterprise|valuation|float|target|consensus", keys[-1], re.I)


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
                if sec_figure(np) and re.fullmatch(r"(?:19|20)\d\d-[01]\d-[0-3]\d", v): return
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
                if not re.search(r"(?:^|_)(?:shares?|yoy|pct|percent|count|cik|ratio|factor)(?:_|$)|^n$", str(keys[-1] if keys else "")):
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


if __name__ == "__main__":
    unittest.main()
