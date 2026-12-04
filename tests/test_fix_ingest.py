"""Regression tests for the ingest review findings on 316de4c: SEC cache freshness,
the EFTS co-mention cache, and the customer-investment candidate finder.
No network: urlopen, EFTS and document fetches are replaced with fakes.
Run: python -m unittest discover -s tests -t ."""
import contextlib, io, json, os, tempfile, time, unittest
from unittest import mock

from engine.ingestion.sec import http as H
from engine.ingestion.sec import comention as CM
from engine.discovery import customer_investments as CI


class _Resp(io.BytesIO):
    def __init__(self, b):
        super().__init__(b); self.headers = {}
    def __enter__(self): return self
    def __exit__(self, *a): self.close()


class TestFetchFreshness(unittest.TestCase):
    FACTS = "https://data.sec.gov/api/xbrl/companyfacts/CIK0000021510.json"
    DOC = "https://www.sec.gov/Archives/edgar/data/21510/000002151026000010/cohr-20260930.htm"

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.server = {"body": b"v1", "fail": False, "calls": 0}
        def urlopen(req, timeout=None):
            self.server["calls"] += 1
            if self.server["fail"]: raise OSError("network down")
            return _Resp(self.server["body"])
        for p in (mock.patch.object(H, "CACHE", self.tmp.name),
                  mock.patch.object(H, "_STAMP", os.path.join(self.tmp.name, "rate.lock")),
                  mock.patch.object(H.urllib.request, "urlopen", urlopen),
                  mock.patch.object(H.time, "sleep", lambda s: None),
                  mock.patch.dict(os.environ, {"SEC_CACHE_ONLY": ""})):
            p.start(); self.addCleanup(p.stop)
        self.addCleanup(self.tmp.cleanup)

    def _age(self, url, days):
        import hashlib
        fn = os.path.join(self.tmp.name, hashlib.sha1(url.encode()).hexdigest() + ".gz")
        t = time.time() - days * 86400
        os.utime(fn, (t, t))

    def test_default_max_age(self):
        for u in (self.FACTS, "https://data.sec.gov/submissions/CIK0000021510.json",
                  "https://www.sec.gov/files/company_tickers.json",
                  "https://efts.sec.gov/LATEST/search-index?q=%22x%22",
                  "https://www.sec.gov/Archives/edgar/data/21510/"):          # folder listing grows
            self.assertEqual(H.default_max_age(u), H.DAY, u)
        self.assertIsNone(H.default_max_age(self.DOC))
        self.assertIsNone(H.default_max_age("https://www.sec.gov/Archives/edgar/data/21510/000002151026000010/0000021510-26-000010-index.htm"))
        self.assertIsNone(H.default_max_age("https://www.sec.gov/Archives/edgar/data/21510/0000021510-26-000010.txt"))

    def test_companyfacts_refetched_after_a_day(self):
        self.assertEqual(H.fetch(self.FACTS, min_interval=0), b"v1")
        self.server["body"] = b"v2"                     # a new 10-Q changes shares, debt, cash
        self.assertEqual(H.fetch(self.FACTS, min_interval=0), b"v1")     # same day: cached
        self._age(self.FACTS, 2)
        self.assertEqual(H.fetch(self.FACTS, min_interval=0), b"v2")
        self.assertEqual(H.fetch(self.FACTS, min_interval=0), b"v2")
        self.assertEqual(self.server["calls"], 2)

    def test_filed_document_kept_forever(self):
        self.assertEqual(H.fetch(self.DOC, min_interval=0), b"v1")
        self._age(self.DOC, 400)
        self.server["body"] = b"v2"
        self.assertEqual(H.fetch(self.DOC, min_interval=0), b"v1")
        self.assertEqual(self.server["calls"], 1)

    def test_stale_copy_never_returned_silently(self):
        H.fetch(self.FACTS, min_interval=0)
        self._age(self.FACTS, 30)
        self.server["fail"] = True
        with self.assertRaises(RuntimeError) as cm:
            H.fetch(self.FACTS, min_interval=0)
        self.assertIn("SEC_CACHE_ONLY", str(cm.exception))
        with mock.patch.dict(os.environ, {"SEC_CACHE_ONLY": "1"}):      # explicit opt-in for offline runs
            self.assertEqual(H.fetch(self.FACTS, min_interval=0), b"v1")

    def test_explicit_max_age(self):
        H.fetch(self.FACTS, min_interval=0)
        self.server["body"] = b"v2"
        self.assertEqual(H.fetch(self.FACTS, min_interval=0, max_age=None), b"v1")
        self.assertEqual(H.fetch(self.FACTS, min_interval=0, max_age=0), b"v2")


class TestComentionCache(unittest.TestCase):
    def test_partial_file_is_a_miss_and_write_is_atomic(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(CM, "CACHE", d), \
             mock.patch.object(CM, "_fetch", lambda url: {"hits": {"hits": [1, 2, 3]}}) as f:
            import hashlib
            url = "https://efts.sec.gov/LATEST/search-index?q=x"
            fn = os.path.join(d, hashlib.sha1(url.encode()).hexdigest() + ".json")
            with open(fn, "w") as fh: fh.write('{"hits": {"hits": [1, 2')       # killed mid-dump
            self.assertEqual(CM.get(url), {"hits": {"hits": [1, 2, 3]}})
            with open(fn) as fh: self.assertEqual(json.load(fh), {"hits": {"hits": [1, 2, 3]}})   # repaired
            self.assertEqual([x for x in os.listdir(d) if x.endswith(".tmp")], [])
            self.assertEqual(CM.get(url), {"hits": {"hits": [1, 2, 3]}})


M = CI.BUYERS["Micron"]

def _hit(i, cik="0001943289", name="Silvaco Group, Inc.  (SVCO)", date="2026-08-06"):
    """An EFTS hit as ps.efts returns it."""
    return {"_id": f"0001943289-26-{i:06d}:ex99_{i}.htm",
            "_source": dict(display_names=[f"{name}  (CIK {cik})"], sics=["7372"], ciks=[cik], file_date=date,
                            form="8-K", file_type="EX-99.1")}

class TestCustomerInvestmentAmount(unittest.TestCase):
    def test_instrument_size_not_largest_figure(self):
        s = ("On August 5, 2026, we issued to Micron a $10.0 million convertible note, which may be increased at our "
             "option to a total of $75.0 million.")
        self.assertEqual(CI.classify(s, M), ("convertible_note", 10e6))

    def test_suffixes(self):
        self.assertEqual(CI.classify("Micron purchased a $10M convertible note from us.", M), ("convertible_note", 10e6))
        self.assertEqual(CI.classify("Micron purchased a $1.5B convertible note from us.", M), ("convertible_note", 1.5e9))

    def test_lone_comma_does_not_crash(self):
        self.assertEqual(CI.classify("We issued a convertible note to Micron (amounts in US$, thousands).", M), ("convertible_note", None))
        self.assertIsNone(CI.amount("$, and $. and US$,"))

    def test_ceiling_is_not_the_amount(self):
        # committed output had 300,000,000 for this sentence; the prepayment is $15M
        s = ("(“Honeywell”), pursuant to which UOP may purchase equipment supplied by us, and we agreed to issue additional warrants "
             "to purchase common stock to UOP, consisting of (i) an initial Performance Warrant to issue up to 51,717 shares of common "
             "stock, issued on September 21, 2023 in exchange for a prepayment of equipment by UOP in the amount of $15 million, and "
             "(ii) additional Performance Warrants (not to exceed an aggregate value of $15 million based on target purchase amounts "
             "of up to $300 million by 2030) to be issued on an annual basis.")
        self.assertEqual(CI.classify(s, CI.BUYERS["Honeywell"])[1], 15e6)
        self.assertIsNone(CI.amount("Micron may purchase up to $50 million of notes."))

    def test_cash_balance_is_not_the_amount(self):
        self.assertEqual(CI.amount("We sold $20 million of stock to Micron and have over $105 million in cash and no borrowings."), 20e6)
        self.assertEqual(CI.amount("for an aggregate purchase price of $2 billion in cash."), 2e9)
        self.assertEqual(CI.amount("at an aggregate cash purchase price of $1 million"), 1e6)


class TestCustomerInvestmentDirection(unittest.TestCase):
    def test_outbound_rejected(self):
        self.assertIsNone(CI.classify("We made prepayments of $150 million to TSMC to secure wafer capacity.", CI.BUYERS["TSMC"]))
        self.assertIsNone(CI.classify("We prepaid $12.0 million to Microsoft for Azure capacity.", CI.BUYERS["Microsoft"]))
        self.assertIsNone(CI.classify("We purchased 11.7 million shares of our common stock from Microsoft.", CI.BUYERS["Microsoft"]))
        self.assertIsNone(CI.classify("During the quarter, we received approximately $0.7 million in distributions from our "
                                      "CoreWeave-related equity investment.", CI.BUYERS["CoreWeave"]))
        self.assertIsNone(CI.classify("On April 14, 2025, the Company paid $18 million of dividends to AMD in cash.", CI.BUYERS["AMD"]))

    def test_us_dollar_is_not_the_filer(self):
        self.assertIsNone(CI.classify("Micron invested US$10 million in Acme Corp. through a convertible note.", M))

    def test_other_counterparty(self):
        s = ("Our customers include Microsoft, and in March we entered into a securities purchase agreement with certain "
             "institutional investors.")
        self.assertIsNone(CI.classify(s, CI.BUYERS["Microsoft"]))
        s = ("On May 1, 2026, the Company entered into a securities purchase agreement with certain investors, including Micron, "
             "for $20 million of common stock.")
        self.assertEqual(CI.classify(s, M), ("equity", 20e6))        # the buyer is one of the investors

    def test_filer_named_in_press_release(self):
        s = ("Under the Agreement, AXT has agreed to increase its manufacturing capacity and has committed to the delivery of "
             "Product capacity to Coherent for a prepayment of US$22,288,500 (the “Prepayment”) from Coherent to AXT.")
        self.assertEqual(CI.classify(s, CI.BUYERS["Coherent"], "AXT INC"), ("prepayment", 22288500.0))

    def test_inbound_still_found(self):
        s = ("Pursuant to the Purchase Agreement, the Company agreed to issue and sell to Micron, and Micron agreed to purchase from "
             "the Company, a Senior Convertible Promissory Note in a principal amount of $10.0 million (the “Note”).")
        self.assertEqual(CI.instruments(s, M), (["convertible_note"], 10e6))     # not also a 'loan'


class TestCustomerInvestmentLabels(unittest.TestCase):
    def test_boilerplate_prepaid_ignored(self):
        notice = ("All notices hereunder shall be deemed to have been given if sent by registered or certified mail with postage "
                  "prepaid, (i) if to the Company, to its office, (ii) if to CoreWeave, Inc. at any such time CoreWeave, Inc. is the Holder.")
        self.assertIsNone(CI.classify(notice, CI.BUYERS["CoreWeave"]))
        self.assertIsNone(CI.classify("Prepaid expenses and other assets of the Company were transferred to AMD.", CI.BUYERS["AMD"]))

    def test_all_instruments_kept(self):
        s = ("Corning Incorporated (the “Company”) entered into a securities purchase agreement with NVIDIA pursuant to which the "
             "Company issued and sold to NVIDIA (i) a warrant (the “Traditional Warrant”) to purchase up to 15 million shares.")
        self.assertEqual(CI.instruments(s, CI.BUYERS["NVIDIA"])[0], ["warrant", "equity"])
        s = ("(f) The Company shall timely provide, in accordance with the provisions of the Convertible Notes Warrants and Amazon "
             "Warrants, any notices required.")
        self.assertEqual(CI.instruments(s, CI.BUYERS["Amazon"])[0], ["convertible_note", "warrant"])

    def test_record_label_deterministic(self):
        ev = [dict(instrument=k, amount_usd=None, says="") for k in ["equity", "warrant", "prepayment", "warrant", "equity"]]
        v = CI.summarize(dict(documents=[dict(date="2026-01-01", url="u", evidence=ev)]))
        self.assertEqual(v["instrument"], "warrant")         # tie broken by INSTRUMENT order, not set order
        self.assertEqual(v["instruments"], ["warrant", "equity", "prepayment"])


class TestCustomerInvestmentRecall(unittest.TestCase):
    def test_buyer_case(self):
        s = ('On May 1, 2026, the Company entered into a warrant agreement with Nvidia ("Nvidia"), pursuant to which the Company '
             'issued and sold to Nvidia a warrant to purchase 5,000,000 shares.')
        self.assertEqual(CI.classify(s, CI.BUYERS["NVIDIA"])[0], "warrant")
        self.assertEqual(CI.classify("We entered into a Convertible Note Purchase Agreement with MICRON TECHNOLOGY, INC. for $10 million.", M),
                         ("convertible_note", 10e6))
        self.assertEqual(CI.classify("The Company issued a convertible note to SK HYNIX INC.", CI.BUYERS["SK hynix"])[0], "convertible_note")
        # a lower-case word is not the buyer: 'micron' the unit, 'coherent' the adjective
        self.assertIsNone(CI.classify("We issued a convertible note to fund our 1 micron process.", M))
        self.assertIsNone(CI.classify("We issued a convertible note to fund coherent optics.", CI.BUYERS["Coherent"]))

    def test_aliases_searched_and_all_pages_read(self):
        calls = []
        def efts(q, forms, start, end, page=0):
            calls.append((q, page))
            if q == '"Advanced Micro Devices" "warrant"':
                n = 100 if page < 2 else 30
                return {"hits": {"total": {"value": 230}, "hits": [_hit(page * 100 + i) for i in range(n)]}}
            return {"hits": {"total": {"value": 0}, "hits": []}}
        st = {}
        with mock.patch.object(CI.ps, "efts", efts), contextlib.redirect_stderr(io.StringIO()):
            hits = CI.sweep("2024-06-01", ["AMD"], ["warrant"], stats=st)
        self.assertEqual(sorted(q for q, p in calls if p == 0), ['"AMD" "warrant"', '"Advanced Micro Devices" "warrant"'])
        self.assertEqual(len(hits), 230)
        self.assertEqual((st["searches"], st["ok"], st["failed"], st["truncated"]), (2, 2, [], []))
        for b, terms in (("Supermicro", "Super Micro"), ("GE Aerospace", "General Electric"), ("Google", "Alphabet"),
                         ("TSMC", "Taiwan Semiconductor Manufacturing"), ("Hon Hai", "Foxconn"), ("RTX", "Raytheon")):
            self.assertIn(terms, CI.SEARCH_TERMS[b])

    def test_truncation_reported(self):
        def efts(q, forms, start, end, page=0):
            return {"hits": {"total": {"value": 5000}, "hits": [_hit(page * 100 + i) for i in range(100)]}}
        st = {}
        with mock.patch.object(CI.ps, "efts", efts), contextlib.redirect_stderr(io.StringIO()) as err:
            hits = CI.sweep("2024-06-01", ["Micron"], ["warrant"], stats=st)
        self.assertIn("only the first", err.getvalue())
        self.assertEqual(len(hits), CI.MAX_PAGES * 100)
        self.assertEqual(st["truncated"], ['"Micron" "warrant"'])


class TestCustomerInvestmentSecondPass(unittest.TestCase):
    """Gaps and regressions a checker found in the first fix pass."""
    LM, NV, AMZ, CW = CI.BUYERS["Lockheed Martin"], CI.BUYERS["NVIDIA"], CI.BUYERS["Amazon"], CI.BUYERS["CoreWeave"]

    def test_banker_fee_is_not_the_note_amount(self):
        # committed Terran Orbital evidence: the $2.0M is Jefferies' fee, not the note's size
        s = ("During the approximate two years prior to October 4, 2024, Jefferies received fees in the aggregate amount of "
             "approximately $2.0 million from the Company in connection with Jefferies’ role in connection with the issuance of "
             "the Convertible Notes and warrants to Lockheed Martin in October 2022.")
        self.assertIsNone(CI.amount(s))
        self.assertEqual(CI.classify(s, self.LM, "Terran Orbital Corp"), ("convertible_note", None))
        self.assertIsNone(CI.amount("In connection with the notes, the Company paid commissions totaling approximately $1.2 million."))
        # the fee's clause ends at the fee's own figure; a capacity reservation fee is the instrument itself
        self.assertEqual(CI.amount("We paid fees of $1 million to our advisers and Micron purchased a $10 million convertible note from us."), 10e6)
        self.assertEqual(CI.amount("Amazon paid us a capacity reservation fee of $50 million."), 50e6)

    def test_inbound_purchase_agreement_and_interest_still_found(self):
        # each of these was accepted at 316de4c and wrongly rejected by the first pass
        self.assertEqual(CI.classify("Pursuant to the Securities Purchase Agreement, we received gross proceeds of $50 million from "
                                     "NVIDIA for 5,000,000 shares.", self.NV), ("equity", 50e6))
        self.assertEqual(CI.classify("Under the Convertible Note Purchase Agreement, the Company received $10.0 million from Micron "
                                     "in exchange for a convertible note.", M), ("convertible_note", 10e6))
        r = CI.instruments("We issued a warrant to purchase 1,000,000 shares, and received a $5 million prepayment from Amazon.", self.AMZ)
        self.assertEqual(r, (["warrant", "prepayment"], 5e6))     # the warrant's shares are not also 'equity'
        self.assertEqual(CI.classify("The Company issued to Micron a convertible note in a principal amount of $10 million, on which "
                                     "the Company will pay interest to Micron quarterly.", M), ("convertible_note", 10e6))
        self.assertEqual(CI.classify("The Company issued a convertible note to Micron, and the Company made interest payments to Micron "
                                     "of $0.4 million.", M)[0], "convertible_note")

    def test_filer_as_purchaser_still_outbound(self):
        MS = CI.BUYERS["Microsoft"]
        self.assertIsNone(CI.classify("We purchased 11.7 million shares of our common stock from Microsoft.", MS))
        self.assertIsNone(CI.classify("The Company agreed to repurchase 11.7 million shares from Microsoft.", MS))
        # committed PLAYSTUDIOS evidence (a buyback, reviewed as rejected): bulleted, no subject
        s = ("Despite the share purchase and the acquisition of Pixode, our balance sheet remains very strong with over $105 million "
             "in cash and no borrowings.” Recent Business Highlights • Purchased 11.7 million shares of Class A common stock from "
             "Microsoft, or roughly 9% of our outstanding stock.")
        self.assertIsNone(CI.classify(s, MS, "PLAYSTUDIOS, Inc."))
        self.assertIsNone(CI.classify("We paid $5 million to TSMC for wafers.", CI.BUYERS["TSMC"]))

    def test_warrant_certificate(self):
        # BLZE-COREWEAVE-WARRANTS-2026: the opening of both cached exhibits (a41initialwarrant.htm, a42additionalwarrant.htm)
        s = ("Issue Date: June 16, 2026 (the “ Issue Date ”) THIS COMMON STOCK PURCHASE WARRANT (this “ Warrant ”) certifies that, "
             "for value received, CoreWeave, Inc. or its permitted assigns (the “ Holder ”), is entitled, upon the terms and subject "
             "to the limitations on exercise and the conditions hereinafter set forth, at any time on or after the Issue Date and on "
             "or prior to the Termination Date (as defined below), but not thereafter, to purchase from Backblaze, Inc., a Delaware "
             "corporation (the “ Company ”), up to 3,053,314 duly authorized, validly issued, fully paid and non-assessable shares "
             "(subject to the limitations contained herein, including Section 1(b) , Section 2(d) and Section 2(e) , and subject to "
             "adjustments hereunder, the “ Warrant Shares ”) of the Company’s Class A Common Stock, $0.0001 par value per share "
             "(the “ Common Stock ”).")
        self.assertEqual(CI.classify(s, self.CW, "Backblaze, Inc."), ("warrant", None))
        self.assertEqual(CI.classify(s, self.CW), ("warrant", None))

    def test_filer_word_inside_buyer_name_is_not_the_filer(self):
        self.assertIsNone(CI.instruments("Constellation Energy purchased a $10 million convertible note from Acme Corp.",
                                         CI.BUYERS["Constellation"], "Energy Vault Holdings, Inc."))
        self.assertIsNone(CI.instruments("Mitsubishi Power made a strategic investment of $25 million in Acme Turbines.",
                                         CI.BUYERS["Mitsubishi"], "Power Solutions International, Inc."))
        self.assertIsNone(CI.instruments("Digital Realty entered into a subscription agreement with Acme for $5 million.",
                                         CI.BUYERS["Digital Realty"], "Digital Ally, Inc."))
        # the filer's whole distinctive name still counts
        self.assertEqual(CI.classify("Energy Vault entered into a subscription agreement with Constellation Energy for $5 million.",
                                     CI.BUYERS["Constellation"], "Energy Vault Holdings, Inc."), ("equity", 5e6))
        for edgar, name in (("Energy Vault Holdings, Inc.", "Energy Vault"), ("QUALCOMM INC/DE", "QUALCOMM"), ("AXT INC", "AXT"),
                            ("MP Materials Corp. / DE", "MP Materials"), ("CORNING INC /NY", "CORNING"), ("Silvaco Group, Inc.", "Silvaco")):
            self.assertEqual(CI._filer_name(edgar), name)

    def test_name_case_rules(self):
        X = CI.BUYERS["xAI"]
        self.assertIsNone(CI.classify("We issued a convertible note to fund XAI research at the Company.", X))   # explainable AI
        self.assertEqual(CI.classify("xAI purchased a convertible note from us.", X), ("convertible_note", None))
        self.assertEqual(CI.classify("The Company issued a warrant to purchase shares to COREWEAVE, INC. today.", self.CW)[0], "warrant")
        self.assertIsNone(CI.classify("The Company issued a warrant to purchase shares to Coreweave today.", self.CW))
        self.assertEqual(CI.classify("Nvidia purchased 5,000,000 shares from us.", self.NV)[0], "equity")
        self.assertIsNone(CI.classify("nvidia purchased 5,000,000 shares from us.", self.NV))


class TestCustomerInvestmentMain(unittest.TestCase):
    OLD_URL = "https://www.sec.gov/Archives/edgar/data/1943289/000194328926000001/ex99_old.htm"

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.out = os.path.join(self.tmp.name, "customer_investments.json")
        self.old = dict(generated="2026-11-01", since="2024-06-01", method="m", reviewed="2026-11-02 by hand", candidates=[
            dict(cik="0001943289", name="Silvaco Group, Inc.", tickers=["SVCO"], sic="7372", buyer="Micron", instrument="convertible_note",
                 first_seen="2026-08-05", last_seen="2026-08-05", amounts_seen=[10e6], status="confirmed", relevance="high",
                 review="Recorded: SVCO-MICRON-NOTE-2026.",
                 documents=[dict(form="8-K", date="2026-08-05", url=self.OLD_URL, evidence=[dict(instrument="convertible_note", amount_usd=10e6, says="x")])]),
            dict(cik="0001469367", name="Sunrun Inc.", tickers=["RUN"], sic="3674", buyer="Tesla", instrument="convertible_note",
                 first_seen="2026-02-01", last_seen="2026-02-01", amounts_seen=[], status="rejected", relevance="-", review="Own notes.",
                 documents=[dict(form="8-K", date="2026-02-01", url="https://www.sec.gov/Archives/edgar/data/1469367/000146936726000001/a.htm", evidence=[])]),
        ])
        with open(self.out, "w") as f: json.dump(self.old, f)

    def test_failed_sweep_leaves_file(self):
        def efts(*a, **k): raise RuntimeError("www.sec.gov refused the request")
        with mock.patch.object(CI.ps, "efts", efts), contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            CI.main(["--buyers", "Micron", "--out", self.out])
        with open(self.out) as f: self.assertEqual(json.load(f), self.old)

    def test_rerun_keeps_review(self):
        silvaco, acme = _hit(2), _hit(3, cik="0000000777", name="Acme Photonics Inc.  (ACME)")
        def efts(q, forms, start, end, page=0):
            return {"hits": {"total": {"value": 2}, "hits": [silvaco, acme] if q == '"Micron" "convertible note"' else []}}
        texts = {"ex99_2.htm": b"<p>On November 20, 2026, the Company issued to Micron a second convertible note in a principal amount of $5.0 million.</p>",
                 "ex99_3.htm": b"<p>We entered into a Convertible Note Purchase Agreement with Micron Technology, Inc. for $3.0 million.</p>"}
        with mock.patch.object(CI.ps, "efts", efts), mock.patch.object(CI, "fetch", lambda url: texts[url.rsplit("/", 1)[1]]), \
             contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
            CI.main(["--buyers", "Micron", "--out", self.out])
        with open(self.out) as f: d = json.load(f)
        self.assertEqual(d["reviewed"], "2026-11-02 by hand")
        self.assertEqual(d["since"], "2024-06-01")
        recs = {(r["cik"], r["buyer"]): r for r in d["candidates"]}
        self.assertEqual(len(recs), 3)                                   # nothing dropped
        s = recs[("0001943289", "Micron")]
        self.assertEqual((s["status"], s["relevance"], s["review"]), ("confirmed", "high", "Recorded: SVCO-MICRON-NOTE-2026."))
        self.assertEqual([x["url"] for x in s["documents"]][1], self.OLD_URL)
        self.assertEqual(s["new_since_review"], [CI.ps.doc_url(silvaco)])
        self.assertEqual(s["amounts_seen"], [10e6])                       # reviewed fields untouched
        self.assertEqual(recs[("0001469367", "Tesla")]["status"], "rejected")
        a = recs[("0000000777", "Micron")]
        self.assertEqual((a["status"], a["instrument"], a["amounts_seen"]), ("candidate", "convertible_note", [3e6]))
        self.assertEqual(d["last_sweep"]["failed"], [])


if __name__ == "__main__":
    unittest.main()
