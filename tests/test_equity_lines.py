"""Only an equity line names a company (round-1 review findings 1, 3, 4 and 9): a debt, preferred, warrant or unknown-type
SEC line is never a company's ticker in a tracked data file, no share count rides on one, a "listed:" summary names only a
maker's own equity listing, and a chain maker row keeps SEC's two facts apart (a Form 15 ends reporting, a Form 25 removes a
listing; neither stands for the other). Also the new cover-page typing rules, on synthetic SEC rows (Acme, 2031).
Run: python -m unittest tests.test_equity_lines"""
import glob, json, os, re, unittest
from engine.ingestion.sec import identity as ID, cover as CV
from engine.discovery import recursive as R

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def _load(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh: return json.load(fh)

def _cik(v):
    try: return str(int(str(v).replace("cik:", "")))
    except (TypeError, ValueError): return None

def equity_of():
    """{cik: equity_ticker} for every company of the tracked discovered.json that carries the identity fields."""
    D = _load("sectors/datacenter/data/discovered.json")["companies"]
    return {_cik(c["cik"]): c.get("equity_ticker") for c in D if "equity_reason" in c}

def ticker_rows(o, path="$"):
    """(path, cik, ticker) for each dict with a string ticker and a CIK."""
    if isinstance(o, dict):
        if isinstance(o.get("ticker"), str) and o.get("cik"): yield path, _cik(o["cik"]), o["ticker"]
        for k, v in o.items(): yield from ticker_rows(v, f"{path}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from ticker_rows(v, f"{path}[{i}]")


class TestTrackedFiles(unittest.TestCase):
    def test_a_company_ticker_is_its_equity_line(self):
        eq = equity_of()
        files = sorted(glob.glob(os.path.join(ROOT, "sectors", "*", "site", "*.json"))) + [os.path.join(ROOT, "sectors/datacenter/data/contracts.json")]
        bad = []
        for f in files:
            rel = os.path.relpath(f, ROOT)
            for p, cik, t in ticker_rows(_load(rel)):
                if cik in eq and t != eq[cik]: bad.append((rel, p, t, eq[cik]))
        self.assertEqual(bad, [], "a ticker that is not the company's equity line (debt, preferred, unknown type, delisted or pending)")

    def test_no_share_count_without_an_equity_line(self):
        eq = equity_of()
        nodes = _load("sectors/datacenter/site/chain.json")["nodes"]
        bad = [(n["id"], n.get("ticker")) for n in nodes if n.get("disc") and _cik(n.get("cik")) in eq and not eq[_cik(n.get("cik"))]
               and (n.get("ticker") or n.get("shares") is not None or n.get("exch"))]
        self.assertEqual(bad, [], "a discovered company with no equity line carries a ticker, an exchange or a share count")

    def test_chain_makers_equity_ticker_is_an_equity_class(self):
        bad = []
        for f in sorted(glob.glob(os.path.join(ROOT, "sectors", "*", "chains", "*.json"))):
            for i, m in enumerate(_load(os.path.relpath(f, ROOT)).get("makers") or []):
                t = m.get("equity_ticker")
                if not t: continue
                sec = next((x for x in m.get("securities") or [] if x.get("ticker") == t), None)
                if not sec or sec.get("security_type") not in CV.EQUITY_TYPES: bad.append((os.path.basename(f), i, m.get("name"), t))
        site = _load("sectors/datacenter/site/chains.json")
        for c in site["chains"]:
            for m in c["makers"]:
                if m.get("equity_ticker") and (m.get("tickers") or [None])[0] != m["equity_ticker"]: bad.append((c["chain"], m.get("name"), m.get("tickers")))
                if m.get("equity_ticker") and (m.get("listing_status") or {}).get("security_type") not in CV.EQUITY_TYPES:
                    bad.append((c["chain"], m.get("name"), (m.get("listing_status") or {}).get("security_type")))
        self.assertEqual(bad, [])

    def test_chain_maker_rows_keep_reporting_and_listing_apart(self):
        bad = []
        for f in sorted(glob.glob(os.path.join(ROOT, "sectors", "*", "chains", "*.json"))):
            for i, m in enumerate(_load(os.path.relpath(f, ROOT)).get("makers") or []):
                ls, rs = m.get("listing_status"), m.get("reporting_status")
                if isinstance(ls, dict):
                    if ls.get("status") in R.ID.LEGACY_WORDS or ls.get("status") == "listed" or str(ls.get("form") or "").startswith("15"):
                        bad.append((os.path.basename(f), i, m.get("name"), "listing", ls.get("status"), ls.get("form")))
                if isinstance(rs, dict) and str(rs.get("form") or "").startswith("25"):
                    bad.append((os.path.basename(f), i, m.get("name"), "reporting", rs.get("status"), rs.get("form")))
                if m.get("cik") and isinstance(ls, dict) and "reporting_status" not in m:
                    bad.append((os.path.basename(f), i, m.get("name"), "no reporting_status"))
        self.assertEqual(bad, [], "a listing status from a Form 15, a reporting status from a Form 25, or a row written before A2")

    def test_a_current_sec_line_is_never_a_former_ticker(self):
        D = _load("sectors/datacenter/data/discovered.json")["companies"]
        live = {_cik(c["cik"]): {x["ticker"] for x in c.get("securities") or [] if x.get("listing") in ("exchange_listed", "otc")} for c in D}
        bad = [(r["name"], t) for r in _load("research/scores/datacenter.json").get("not_scored") or []
               for t in r.get("former_tickers") or [] if t in live.get(_cik(r["cik"]), set())]
        self.assertEqual(bad, [], "a symbol SEC's ticker file still gives the CIK, labelled a former ticker")

    def test_listed_summaries_name_only_equity_listings(self):
        site = _load("sectors/datacenter/site/chains.json")
        bad = []
        for c in site["chains"]:
            for n in c["nodes"]:
                for a in n.get("attrs") or []:
                    for it in a.get("items") or []:
                        m = re.search(r"; listed: (.*)$", it.get("text") or "")
                        if not m: continue
                        if re.search(r"proposed|not an investable|\bparent\b|security unresolved|delisted|not listed", m.group(1)):
                            bad.append((c["chain"], n["id"], m.group(1)[:200]))
                        for mk in c["makers"]:
                            if mk.get("node_id") == n["id"] and mk.get("cik") and f"{mk.get('name')} (" in m.group(1) \
                                    and not mk.get("equity_ticker") and mk.get("equity_reason") != "EQUITY_UNRESOLVED":
                                bad.append((c["chain"], n["id"], mk.get("name"), mk.get("equity_reason")))
        self.assertEqual(bad, [], "a 'listed:' summary that names a maker with no equity listing of its own")


class TestTypingRules(unittest.TestCase):
    def test_voting_and_non_voting_share_classes_are_common(self):
        for t in ("Class B Non-Voting", "Class A Voting Shares", "Class A Subordinate Voting Shares"):
            self.assertEqual(CV.classify(t), "common", t)
        self.assertEqual(CV.classify("Class B Non-Voting Notes due 2031"), "debt")

    def test_a_placeholder_class_is_no_class(self):
        cv = ID._norm_cover([("None", None, None)])
        self.assertEqual(cv["classes"], [])

    def test_a_single_otc_symbol_of_a_12g_filer_is_its_common_stock(self):
        I = ID.Identity(rows=[[7, "ACME CORP", "ACMQ", "OTC"]], submissions={}, covers={"7": [("None", None, None)]})
        r = I.record(7)
        self.assertEqual(r["equity_ticker"], "ACMQ")
        self.assertTrue(r["securities"][0]["type_source"]["basis"].startswith("inferred:"))
        for rows in ([[7, "ACME CORP", "ACMQW", "OTC"]], [[7, "ACME CORP", "ACMQ", "Nasdaq"]],
                     [[7, "ACME CORP", "ACMQ", "OTC"], [7, "ACME CORP", "ACMQF", "OTC"]]):
            self.assertIsNone(ID.Identity(rows=rows, submissions={}, covers={"7": [("None", None, None)]}).record(7)["equity_ticker"], rows)
        self.assertIsNone(ID.Identity(rows=[[7, "ACME CORP", "ACMQ", "OTC"]], submissions={}).record(7)["equity_ticker"])   # no cover read

    def test_the_one_equity_class_under_a_former_symbol_on_the_same_exchange(self):
        I = ID.Identity(rows=[[8, "ACME AG", "ACMW", "Nasdaq"], [8, "ACME AG", "ACMKF", "OTC"]], submissions={},
                        covers={"8": [("American Depositary Shares, each representing one Class B Share", "ACMK", "NASDAQ")]})
        r = I.record(8)
        self.assertEqual(r["equity_ticker"], "ACMW")
        self.assertEqual({x["ticker"]: x["security_type"] for x in r["securities"]}, {"ACMW": "ads", "ACMKF": "unknown"})

    def test_unresolved_reason_is_us_scoped(self):
        ls = dict(status="unresolved", lines=[dict(ticker="ACMYY", security_type="unknown", listing="otc")])
        t = ID.reason_text("EQUITY_UNRESOLVED", None, ls)
        self.assertTrue(t.endswith("no verified US equity line in SEC's files."), t)
        self.assertNotIn("not an investable", t)

    def test_a_home_listed_issuer_keeps_its_home_listing(self):
        idf = dict(cik="9", listings=["TSE:9999", "OTC:ACMYY"], listing_status=dict(status="unresolved"),
                   reporting_status=dict(status="not_registered"), equity_reason="EQUITY_UNRESOLVED", equity_ticker=None)
        lab = R.listing(dict(name="Acme KK", status="public"), idf)
        # the home listing leads; the reason may also carry the reporting status ("not registered for SEC periodic reports; ...")
        self.assertTrue(lab.startswith("TSE:9999 ("), lab)
        self.assertIn("no verified US equity line", lab)
        self.assertNotIn("ACMYY", lab)
        self.assertEqual(R.listed_line(dict(name="Acme KK", status="public"), idf), "TSE:9999")
        pend = dict(cik="10", listings=[], listing_status=dict(status="pending", proposed=["ACMR"]), reporting_status=dict(status="not_registered"),
                    equity_reason="EQUITY_PENDING", equity_ticker=None)
        self.assertIsNone(R.listed_line(dict(name="Acme Rare Earths", status="public", ticker="ACMR"), pend))
        self.assertIsNone(R.listed_line(dict(name="Acme Forge", status="subsidiary"), dict(listings=["NYSE:PRNT"])))
        self.assertIsNone(R.listed_line(dict(name="Acme Inc", status="public", ticker="ACME"), dict(listings=[])))   # a US symbol SEC does not confirm

    def test_a_subsidiary_on_its_owners_cik_shows_the_parent_listing(self):
        idf = dict(cik="2031", listings=["NYSE:ACME", "NYSE:ACME-A"], listing_status=dict(status="exchange_listed", ticker="ACME"),
                   reporting_status=dict(status="reporting"), equity_ticker="ACME", equity_reason=None)
        self.assertEqual(R.listing(dict(name="Acme Forge (Acme Corp)", status="subsidiary"), idf), "parent NYSE:ACME / NYSE:ACME-A")
        self.assertEqual(R.listing(dict(name="Acme Corp", status="public"), idf), "NYSE:ACME / NYSE:ACME-A")

    def test_a_cut_time_without_milliseconds_covers_its_whole_second(self):
        f = dict(form="8-K", date="2031-03-02", knowable_at="2031-03-02T13:48:35.000Z")
        for as_of in ("2031-03-02", "2031-03-02T13:48:35", "2031-03-02T13:48", "2031-03-02 13:48:35Z"):
            self.assertLessEqual(ID._when(f), ID._cut(as_of), as_of)
        self.assertGreater(ID._when(f), ID._cut("2031-03-02T13:48:34"))

    def test_a_split_record_merges_into_the_row_the_part_has(self):
        c = dict(chain="x", makers=[dict(name="ACME Advanced Components", node_id="n1", status="private", verdict="not_checked", evidence=[])], splits=[])
        R.add_maker(c, dict(name="Acme", node_id="n1", split_from="Beta, Gamma and Acme (X)", label="Beta, Gamma and Acme (X)", status="private",
                            found_by=["research"], verdict="not_checked", evidence=[]))
        self.assertEqual([m["name"] for m in c["makers"]], ["ACME Advanced Components"])
        self.assertEqual(c["makers"][0]["split_from"], "Beta, Gamma and Acme (X)")
        self.assertFalse(R.same_company_name("GE", "GE Vernova Advanced Grid"))
        # two local names that differ are two companies, whatever the English words say
        self.assertFalse(R.same_company_name("Acme Precision (甲公司)", "Acme Precision / AP (乙公司)"))
        self.assertTrue(R.same_company_name("Acme Precision (甲公司)", "ACME Precision"))
        # a duplicate already in a chain merges too
        c = dict(chain="x", makers=[dict(name="ACME Advanced Components", node_id="n1", evidence=[]),
                                    dict(name="Acme", node_id="n1", split_from="B and Acme", label="B and Acme", evidence=[dict(url="u", says="s")])],
                 splits=[dict(node_id="n1", name="B and Acme", into=["Acme"])])
        self.assertEqual(R.merge_split_duplicates(c), [("Acme", "ACME Advanced Components")])
        self.assertEqual((len(c["makers"]), c["splits"][0]["into"]), (1, ["ACME Advanced Components"]))
