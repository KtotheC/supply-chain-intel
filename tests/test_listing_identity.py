"""Listing identity (D1, revised A2; docs/GLOSSARY.md "Ticker and listing identity"). Three separate SEC facts:
  reporting_status  reporting / reports_not_current / terminated / not_registered: periodic reports and Form 15 only
  listing           per SEC ticker: exchange_listed / otc / delisted / pending / none: SEC's ticker file and Form 25 only
  security_type     per ticker, from the cover page of the latest periodic report (dei:Security12bTitle, TradingSymbol,
                    SecurityExchangeName); never from a symbol's shape (unknown when no SEC filing types it)
equity_ticker is the exchange-listed (else OTC) ticker typed common, ordinary, ADS or LP units; nothing else is priced.
A company that is not an investable equity has explicit eligibility reasons (NOT_REPORTING, REPORTS_NOT_CURRENT,
EQUITY_DELISTED, EQUITY_PENDING, EQUITY_UNRESOLVED, EQUITY_NOT_LISTED). status_at gives the identity knowable at a date.
Offline: the fixtures in tests/fixtures/identity are slices of SEC files read 2026-12-12 (ticker file rows, submissions,
parsed cover pages, Form 25 class descriptions, Form 15 registrant and class).
Run: python -m unittest discover -s tests -t ."""
import datetime, json, os, unittest
from unittest import mock
from engine.ingestion.sec import identity as ID, cover as CV
from engine.valuation import backlog as B

TODAY = datetime.date(2026, 12, 12)
FIX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures", "identity")

def _j(name):
    with open(os.path.join(FIX, name)) as fh: return json.load(fh)

def sec_rows(): return _j("company_tickers_exchange.json")["data"]
def fixture_covers(): return _j("covers.json")["covers"]
def fixture_form25(): return _j("form25.json")["form25"]
def fixture_form15(): return _j("form15.json")["form15"]

def sec_submissions(cik):
    p = os.path.join(FIX, "submissions", f"CIK{int(cik):010d}.json")
    if not os.path.exists(p): return None
    with open(p) as fh: return json.load(fh)

def fixture_identity(today=TODAY, rows=None, submissions=None, covers=None):
    """SEC identity as the fixture slices give it (no network)."""
    return ID.Identity(rows=rows if rows is not None else sec_rows(), submissions=submissions or sec_submissions, today=today,
                       covers=covers if covers is not None else fixture_covers(), form25=fixture_form25(), form15=fixture_form15(),
                       rows_read_on="2026-12-12")

CONFIRMED = dict(verdict="keep", product_check="confirmed",
                 product_evidence=dict(source_type="sec_filing", **{"class": "verified"}, url="https://www.sec.gov/x", says="makes it"))

def maker(name, ticker, exchange, cik, status="public", node="n", **kw):
    return dict(CONFIRMED, name=name, ticker=ticker, exchange=exchange, status=status, cik=cik, node_id=node, **kw)

def suppliers(*makers, ident=None):
    chain = dict(chain="c", sector="s", nodes=[dict(id="n", name="Part")], makers=list(makers))
    return B.confirmed_suppliers([chain], filing_index=lambda c: {}, resolve=lambda m: dict(m), ident=ident or fixture_identity(), today=TODAY)

def build(out, ident, cik, name, prov=None):
    """backlog.build for one company record; (company row, provider mock)."""
    if prov is None:
        prov = mock.Mock(licensed=True); prov.quotes.return_value = {}
    rec = dict(cik=cik, name=name, disclosed="yes", trend="growing", measures=[], check=dict(status="ok"))
    d, _, _ = B.build(records=dict(date="d", companies=[rec]), suppliers=out, provider=prov, fetch=lambda u: b"{}", today=TODAY, ident=ident)
    return d["companies"][0], prov

def subs(*filings, **extra):
    """A submissions JSON whose recent block holds filings: (form, date, accession, items[, primary document])."""
    cols = dict(form=[], filingDate=[], accessionNumber=[], items=[], primaryDocument=[], acceptanceDateTime=[])
    for f in filings:
        form, date, acc, items = f[:4]
        for k, v in (("form", form), ("filingDate", date), ("accessionNumber", acc), ("items", items),
                     ("primaryDocument", f[4] if len(f) > 4 else "d.htm"), ("acceptanceDateTime", date + "T16:00:00.000Z")):
            cols[k].append(v)
    return dict(filings=dict(recent=cols), **extra)

def with_filing(sub, form, date, acc):
    """sub with one more filing in its recent block."""
    r = {k: list(v) for k, v in sub["filings"]["recent"].items()}
    n = len(r["form"])
    for k, v in (("form", form), ("filingDate", date), ("accessionNumber", acc), ("primaryDocument", "d.htm"),
                 ("acceptanceDateTime", date + "T16:00:00.000Z")):
        r.setdefault(k, [None] * n).append(v)
    for k in r:
        if len(r[k]) == n: r[k].append(None)
    return dict(sub, filings=dict(sub["filings"], recent=r))

def with_names(sub, name, former=(), tickers=(), exchanges=()):
    """sub with SEC's name, formerNames [(name, to)], tickers and exchanges fields."""
    return dict(sub, name=name, formerNames=[dict(name=n, to=t + "T00:00:00.000Z") for n, t in former], tickers=list(tickers),
                exchanges=list(exchanges))


# ---------------------------------------------------------------- cover pages, Form 25 and Form 15 documents
def _r(el, val, cls="re"):
    return (f'<tr class="{cls}"><td class="pl"><a onclick="Show.showAR( this, \'defref_{el}\', window );">x</a></td>'
            f'<td class="text">{val}</td></tr>')

def _cls(member):
    return (f'<tr class="rh"><td class="pl"><a onclick="Show.showAR( this, \'defref_us-gaap_StatementClassOfStockAxis={member}\', '
            f'window );">m</a></td><td></td></tr>')

def cover_html(classes, document_type="10-Q"):
    """An R1.htm cover page as EDGAR renders inline XBRL, for classes [(title, symbol, exchange)] (synthetic markup)."""
    rows = [_r("dei_DocumentType", document_type)]
    for i, (title, sym, ex) in enumerate(classes):
        if len(classes) > 1: rows.append(_cls(f"x_Class{i}Member"))
        rows.append(_r("dei_Security12bTitle" if ex else "dei_Security12gTitle", title))
        if sym: rows.append(_r("dei_TradingSymbol", sym, "ro"))
        if ex: rows.append(_r("dei_SecurityExchangeName", ex))
    return ("<table>" + "".join(rows) + "</table>").encode()

def sec_doc(url, subs_by_cik=None, covers=None):
    """The SEC document at url as the identity fixtures give it, or None: a submissions JSON (subs_by_cik, then the fixture
    slices), a cover page R1.htm (covers {accession: [(title, symbol, exchange)]}, then covers.json), a Form 25 class
    description (form25.json) or a Form 15 registrant and class (form15.json). For tests that read SEC through a fetch."""
    import re
    m = re.search(r"/submissions/CIK(\d{10})\.json$", url)
    if m:
        c = str(int(m.group(1)))
        if subs_by_cik and c in subs_by_cik: return json.dumps(subs_by_cik[c]).encode()
        sub = sec_submissions(c)
        return json.dumps(sub).encode() if sub else None
    m = re.search(r"/Archives/edgar/data/(\d+)/(\d{18})/(.+)$", url)
    if not m: return None
    acc = f"{m.group(2)[:10]}-{m.group(2)[10:12]}-{m.group(2)[12:]}"
    if m.group(3) == "R1.htm":
        if covers and acc in covers: return cover_html(covers[acc])
        cv = fixture_covers().get(acc)
        return cover_html([(k.get("title"), "; ".join(k.get("symbols") or []) or None, k.get("exchange")) for k in cv["classes"]],
                          cv.get("document_type") or "10-Q") if cv else None
    k = fixture_form25().get(acc)
    if k:
        if m.group(3).endswith(".xml"): return f"<descriptionClassSecurity>{k['title']}</descriptionClassSecurity>".encode()
        return f"<p>(Address of principal executive offices)</p><p>{k['title']}</p><p>(Description of class of securities)</p>".encode()
    k = fixture_form15().get(acc)
    if k:
        return (f"<p>Commission File Number: 001-00000</p><p>{k['registrant']}</p><p>(Exact name of registrant as specified in its "
                f"charter)</p><p>(Address of principal executive offices)</p><p>{k['title']}</p><p>(Title of each class of "
                f"securities covered by this Form)</p>").encode()
    return None

R1 = ("<table><tr class=\"th\"><th>Cover - shares</th></tr>" + _r("dei_DocumentType", "10-Q")
      + _cls("us-gaap_CommonStockMember") + _r("dei_Security12bTitle", "Common Stock, par value $0.01 per share")
      + _r("dei_TradingSymbol", "XYZ", "ro") + _r("dei_SecurityExchangeName", "NYSE")
      + _cls("xyz_SeriesAPreferredMember")
      + _r("dei_Security12bTitle", "Depositary Shares, each representing a 1/1,000th interest in a share of 6.5% Series A Preferred Stock")
      + _r("dei_TradingSymbol", "XYZ PR A", "ro") + _r("dei_SecurityExchangeName", "NYSE")
      + _cls("xyz_Notes2081Member") + _r("dei_Security12bTitle", "5.000% Subordinated Notes due 2081")
      + _r("dei_TradingSymbol", "XYZH", "ro") + _r("dei_SecurityExchangeName", "NYSE") + "</table>")

class TestCoverPage(unittest.TestCase):
    """engine.ingestion.sec.cover: the security type comes from the class title a filing gives, never from a symbol's shape."""
    def test_classify(self):
        for title, want in (("Common Stock, par value $0.001 per share", "common"), ("Class A Ordinary Shares, no par value", "ordinary"),
                            ("American Depositary Shares, each representing one ordinary share", "ads"),
                            ("Limited Partnership Units", "lp_units"), ("Common units representing limited partner interests", "lp_units"),
                            ("Shares representing beneficial interests in Compass Diversified Holdings", "common"),
                            ("Series A Preferred Shares representing Series A Trust Preferred Interest", "preferred"),
                            ("Depositary Shares, each representing a 1/20th Interest in a Share of 6.75% Series B Mandatory Convertible Preferred Stock", "preferred"),
                            ("5.000% Subordinated Notes due 2081", "debt"), ("Fixed Rate Senior Notes Due 2027 (TEF/27)", "debt"),
                            ("Warrants, each exercisable for one share of Common Stock", "warrant"), ("Preferred Stock Purchase Rights", "right"),
                            ("Units, each consisting of one share of Class A common stock and one-half of one warrant", "unit"),
                            ("Common Shares (including Rights under Shareholder Rights Plan)", "common"), ("", "unknown"), (None, "unknown"),
                            # rights attached to the share class do not make it a right; a bare "Common" is common
                            ("Common shares, $0.01 par value, including the Preferred stock purchase rights", "common"),
                            ("Common Shares, $0.001 par value, including associated Share Purchase Rights under the Shareholder Protection Rights Agreement", "common"),
                            ("Common", "common"), ("None", "unknown"),
                            # a SPAC's units and share rights (Hall Chadwick Acquisition Corp's cover page)
                            ("Units, each consisting of one Class A ordinary share and one share right", "unit"),
                            ("Share Rights, each right entitling the holder to receive one tenth (1/10) of a Class A ordinary share", "right"),
                            ("Rights, each entitling the holder to one-tenth of one ordinary share", "right"),
                            ("Series B Right to purchase one share of common stock", "right"), ("Common, $0.001 Par Value", "common"),
                            ("Series B Cumulative Convertible PreferredStock, par value $0.25 per share", "preferred"),
                            ("American Depositary Shares, each ADS representing the right to receive twenty (20) Ordinary Shares", "ads")):
            self.assertEqual(CV.classify(title), want, title)
        self.assertEqual(CV.SECURITY_TYPES, ("common", "ordinary", "ads", "lp_units", "preferred", "debt", "warrant", "right", "unit", "unknown"))

    def test_symbols_in_sec_form(self):
        self.assertEqual([CV.sec_symbol(s) for s in ("CODI PR A", "BRK.B", "BIP UN", "abc", "")], ["CODI-PA", "BRK-B", "BIP-UN", "ABC", ""])
        self.assertEqual(CV.symbols("BIP; BIP UN"), ["BIP", "BIP-UN"])
        self.assertEqual(CV.symbols("BAX (NYSE)"), ["BAX"])             # an exchange name in parentheses is not a symbol
        self.assertEqual(CV.symbol_key("CODI-PA"), CV.symbol_key("CODIPA"))

    def test_parse_cover_classes(self):
        p = CV.parse_cover(R1.encode())
        self.assertEqual(p["document_type"], "10-Q")
        self.assertEqual([(c["symbols"], c["exchange"], c["security_type"]) for c in p["classes"]],
                         [(["XYZ"], "NYSE", "common"), (["XYZ-PA"], "NYSE", "preferred"), (["XYZH"], "NYSE", "debt")])
        self.assertIsNone(CV.parse_cover(b"<table><tr><td>not a cover page</td></tr></table>"))
        got = []
        cv = CV.cover("123", "0000000123-26-000001", lambda u: got.append(u) or R1.encode())
        self.assertEqual(got, ["https://www.sec.gov/Archives/edgar/data/123/000000012326000001/R1.htm"])
        self.assertEqual((cv["accession"], len(cv["classes"])), ("0000000123-26-000001", 3))

    def test_title_and_symbol_in_separate_blocks(self):
        # Revvity's 10-Q cover (0000031791-26-000034, as EDGAR renders it): the 12(b) title in the document's own rows, the
        # symbol and exchange under a trading-symbol axis member: one class (synthetic markup)
        axis = ('<tr class="rh"><td class="pl"><a onclick="Show.showAR( this, \'defref_revv_TradingSymbolAxis=revv_RVTYMember\', '
                'window );">m</a></td><td></td></tr>')
        b = ("<table>" + _r("dei_DocumentType", "10-Q") + _r("dei_Security12bTitle", "Common stock, $1 par value per share") + axis
             + _r("dei_TradingSymbol", "RVTY") + _r("dei_SecurityExchangeName", "NYSE") + "</table>").encode()
        p = CV.parse_cover(b)
        self.assertEqual([(c["title"], c["symbols"], c["exchange"], c["security_type"]) for c in p["classes"]],
                         [("Common stock, $1 par value per share", ["RVTY"], "NYSE", "common")])
        # two titled classes without symbols are not paired with a loose symbol
        b2 = ("<table>" + _r("dei_DocumentType", "10-Q") + _cls("x_AMember") + _r("dei_Security12bTitle", "Common Stock")
              + _cls("x_BMember") + _r("dei_Security12bTitle", "Notes due 2030") + axis + _r("dei_TradingSymbol", "RVTY") + "</table>").encode()
        self.assertEqual(len(CV.parse_cover(b2)["classes"]), 3)

    def test_cover_report_after_an_audit_report(self):
        # Harmony Gold's 20-F (0001628280-26-068459): FilingSummary.xml lists R1 "Audit Information" and R2 "Cover Details"
        # under MenuCategory Cover; the cover is R2 (synthetic markup)
        summary = (b"<FilingSummary><Report><HtmlFileName>R1.htm</HtmlFileName><MenuCategory>Cover</MenuCategory></Report>"
                   b"<Report><HtmlFileName>R2.htm</HtmlFileName><MenuCategory>Cover</MenuCategory></Report>"
                   b"<Report><HtmlFileName>R3.htm</HtmlFileName><MenuCategory>Statements</MenuCategory></Report></FilingSummary>")
        audit = ("<table>" + _r("dei_AuditorName", "Auditor") + "</table>").encode()
        r2 = cover_html([("Ordinary shares, with no par value per share", None, "NYSE"),
                         ("American Depositary Shares, each representing one ordinary share", "HMY", "NYSE")], "20-F")
        docs = {"R1.htm": audit, "FilingSummary.xml": summary, "R2.htm": r2}
        cv = CV.cover("1023514", "0001628280-26-068459", lambda u: docs.get(u.rsplit("/", 1)[-1], b""))
        self.assertTrue(cv["url"].endswith("/000162828026068459/R2.htm"))
        self.assertEqual([(c["symbols"], c["security_type"]) for c in cv["classes"]], [([], "ordinary"), (["HMY"], "ads")])

    def test_one_left_equity_class(self):
        # AstraZeneca's 20-F cover (0001104659-26-019130): "Ordinary Shares of 25c each" on NYSE with no trading symbol, every
        # other class a note with its symbol; SEC's ticker file gives the CIK AZN on NYSE and some note lines
        cv = dict(classes=[dict(title="Ordinary Shares of 25c each", symbols=[], exchange="NYSE", section="12b", security_type="ordinary"),
                           dict(title="0.700% Notes due 2026", symbols=["AZN-26"], exchange="NYSE", section="12b", security_type="debt")])
        typed = ID.type_tickers(["AZN", "AZN-26"], cv, ["NYSE", "NYSE"])
        self.assertEqual((typed["AZN"][0]["security_type"], typed["AZN-26"][0]["security_type"]), ("ordinary", "debt"))
        self.assertIn("only SEC ticker of the CIK no cover class names", typed["AZN"][1])
        self.assertNotIn("AZN", ID.type_tickers(["AZN", "AZN-26"], cv, ["Nasdaq", "NYSE"]))         # another exchange: not typed
        self.assertNotIn("AZN", ID.type_tickers(["AZN", "AZN-26"], cv))                              # no exchanges given: not typed
        # Genenta's 20-F: ADSs with a symbol that is no longer SEC's ticker, and symbol-less ordinary shares: SAEN stays unknown
        cv2 = dict(classes=[dict(title="American depositary shares", symbols=["GNTA"], exchange="NASDAQ", section="12b", security_type="ads"),
                            dict(title="Ordinary shares", symbols=[], exchange="NASDAQ", section="12b", security_type="ordinary")])
        self.assertEqual(ID.type_tickers(["SAEN"], cv2, ["Nasdaq"]), {})

    def test_form25_class_description(self):
        xml = b"<edgarSubmission><descriptionClassSecurity>Class A Common Stock, Warrants</descriptionClassSecurity></edgarSubmission>"
        k = CV.form25_class("1744494", "0001354457-26-000062", lambda u: xml)
        self.assertEqual((k["title"], k["types"], k["security_type"]), ("Class A Common Stock, Warrants", ["warrant", "common"], "common"))
        self.assertEqual(k["url"], "https://www.sec.gov/Archives/edgar/data/1744494/000135445726000062/primary_doc.xml")
        html = b"<p>(Address of principal executive offices)</p><p>Common Stock, par value $0.01 per share</p><p>(Description of class of securities)</p>"
        k = CV.form25_class("944075", "0000944075-26-000084", lambda u: html, doc="form_25.htm")
        self.assertEqual((k["title"], k["security_type"]), ("Common Stock, par value $0.01 per share", "common"))
        self.assertTrue(k["url"].endswith("/000094407526000084/form_25.htm"))
        self.assertEqual(CV.form25_types("Depositary Shares, each representing a 1/1000th interest in a share of Series A Preferred Stock"), ["preferred"])
        self.assertIsNone(CV.form25_class("1", "0000000001-26-000001", lambda u: b""))

    def test_form15_registrant_and_class(self):
        doc = (b"<p>Commission File Number: 000-51372</p><p>OMEGA FLEX, INC. 401(k) PROFIT SHARING PLAN</p><p>(Exact name of registrant "
               b"as specified in its charter)</p><p>451 Creamery Way (Address, including zip code, and telephone number, including area "
               b"code, of registrant's principal executive offices)</p><p>Plan Interests in the Omega Flex, Inc. 401(k) Profit Sharing Plan"
               b"</p><p>(Title of each class of securities covered by this Form)</p><p>Signature line</p>")
        k = CV.form15_class("1317945", "0001493152-26-053263", lambda u: doc, "form15-15d.htm")
        self.assertEqual(k["registrant"], "OMEGA FLEX, INC. 401(k) PROFIT SHARING PLAN")
        self.assertEqual(k["title"], "Plan Interests in the Omega Flex, Inc. 401(k) Profit Sharing Plan")
        self.assertTrue(k["plan"])
        self.assertEqual(set(k), {"registrant", "title", "types", "security_type", "plan", "url"})      # nothing else is kept
        self.assertNotIn("Signature", json.dumps(k))
        self.assertIsNone(CV.form15_class("1", "0000000001-26-000001", lambda u: b"<p>nothing</p>", "f.htm"))


# ---------------------------------------------------------------- the three fields, from the fixtures
class TestThreeFields(unittest.TestCase):
    """Reporting status, listing and security type are separate facts; each cites its SEC filing."""
    def setUp(self): self.I = fixture_identity()

    def test_universal_stainless(self):
        r = self.I.record("0000931584")
        rs, ls = r["reporting_status"], r["listing_status"]
        self.assertEqual((rs["status"], rs["form"], rs["accession"], rs["date"], rs["knowable_at"]),
                         ("terminated", "15-12G", "0001193125-25-018936", "2025-02-03", "2025-02-03T14:18:13.000Z"))
        self.assertEqual(rs["url"], "https://www.sec.gov/Archives/edgar/data/931584/000119312525018936/d899690d1512g.htm")
        self.assertEqual((ls["status"], ls["form"], ls["accession"], ls["date"], ls["former_ticker"], ls["security_type"], ls["scope"]),
                         ("delisted", "25-NSE", "0001354457-25-000037", "2025-01-23", "USAP", "common", ID.EQUITY_SCOPE))
        self.assertEqual((ls["knowable_at"], ls["url"]), ("2025-01-23T14:34:41.000Z",
                                                          "https://www.sec.gov/Archives/edgar/data/931584/000135445725000037/xslF25X02/primary_doc.xml"))
        self.assertEqual([(x["ticker"], x["listing"], x["security_type"]) for x in r["securities"]], [("USAP", "delisted", "common")])
        self.assertEqual((r["equity_ticker"], r["equity_reason"]), (None, "EQUITY_DELISTED"))
        self.assertEqual(ID.identity_note(rs, ls), "reporting: terminated 2025-02-03 (15-12G 0001193125-25-018936); "
                                                   "equity: delisted 2025-01-23 (25-NSE 0001354457-25-000037); former ticker USAP")
        el = ID.eligibility_of(r)
        self.assertEqual([(e["code"], e["form"], e["accession"], e["date"]) for e in el],
                         [("NOT_REPORTING", "15-12G", "0001193125-25-018936", "2025-02-03"),
                          ("EQUITY_DELISTED", "25-NSE", "0001354457-25-000037", "2025-01-23")])
        self.assertEqual([e["text"] for e in el],
                         ["Not reporting: reporting terminated 2025-02-03 (15-12G 0001193125-25-018936).",
                          "Equity delisted 2025-01-23 (25-NSE 0001354457-25-000037); former ticker USAP; not an investable listing."])
        self.assertEqual(ID.short_note(rs, ls, r["equity_reason"]), "equity delisted 2025-01-23, 25-NSE 0001354457-25-000037; "
                                                                 "reporting terminated 2025-02-03, 15-12G 0001193125-25-018936")

    def test_form_15_sets_reporting_only(self):
        # Crawford United: a 15-12G and no Form 25: reporting terminated; the Form 15 does not make the equity "delisted"
        r = self.I.record(47307)
        self.assertEqual((r["reporting_status"]["status"], r["reporting_status"]["form"], r["reporting_status"]["accession"]),
                         ("terminated", "15-12G", "0001437749-26-005837"))
        ls = r["listing_status"]
        self.assertEqual((ls["status"], ls["form"], ls["accession"]), ("none", "8-K", "0001437749-26-003270"))   # never the Form 15
        self.assertEqual([e["code"] for e in ID.eligibility_of(r)], ["NOT_REPORTING", "EQUITY_NOT_LISTED"])

    def test_form_25_sets_listing_only(self):
        # Brookfield Infrastructure Partners L.P.: its LP units were delisted (25-NSE) but it still reports (20-F)
        r = self.I.record(1406234)
        self.assertEqual((r["reporting_status"]["status"], r["reporting_status"]["form"]), ("reporting", "20-F"))
        self.assertEqual((r["listing_status"]["status"], r["listing_status"]["accession"]), ("delisted", "0000876661-26-000949"))
        # Chart: the Form 25 (2026-07-16) does not date the reporting status; its 15-12G (2026-07-29) does
        c = self.I.record(892553)
        self.assertEqual((c["reporting_status"]["status"], c["reporting_status"]["date"], c["reporting_status"]["accession"]),
                         ("terminated", "2026-07-29", "0001193125-26-322203"))
        self.assertEqual((c["listing_status"]["status"], c["listing_status"]["date"]), ("delisted", "2026-07-16"))
        # the preferred depositary shares' Form 25 removed another class, not the common
        self.assertIn(("preferred", "delisted"), [(x["security_type"], x["listing"]) for x in c["securities"]])
        self.assertEqual(c["listing_status"]["security_type"], "common")

    def test_listed_company_with_an_old_form_25(self):
        r = self.I.record(76267)          # PKE: a 2015 Form 25-NSE removed its preferred stock purchase rights, not the common
        self.assertEqual((r["equity_ticker"], r["equity_reason"], r["reporting_status"]["status"]), ("PKE", None, "reporting"))
        ls = r["listing_status"]
        # R4: each fact cites its own source: the cover page (form, accession, url) types the class; the ticker file lists it
        self.assertEqual((ls["status"], ls["exchange"], ls["security_type"], ls["form"], ls["accession"], ls["url"], ls["listing_url"]),
                         ("exchange_listed", "NYSE", "common", "10-Q", "0001437749-26-032567",
                          "https://www.sec.gov/Archives/edgar/data/76267/000143774926032567/R1.htm", ID.TICKERS_URL))
        self.assertEqual(ID.compact_status(ls)["listing_url"], ID.TICKERS_URL)
        self.assertEqual(ID.eligibility_of(r), [])
        self.assertIsNone(ID.status_note(ls)); self.assertIsNone(ID.short_note(r["reporting_status"], ls))
        self.assertEqual(ID.identity_note(r["reporting_status"], ls), "reporting: current (10-Q 2026-10-13, 0001437749-26-032567); "
                                                                      "equity: NYSE:PKE (common; cover page 10-Q 0001437749-26-032567)")

    def test_every_field_has_an_allowed_value(self):
        for cik in sorted({str(r[0]) for r in sec_rows()} | {"931584", "47307", "892553", "1875994", "9984"}):
            r = self.I.record(cik)
            self.assertIn((r["reporting_status"] or {}).get("status"), ID.REPORTING_STATUSES + (None,), cik)
            self.assertIn(r["listing_status"]["status"], ID.EQUITY_LISTING, cik)
            for x in r["securities"]:
                self.assertIn(x["listing"], ID.LISTING_STATUSES, cik); self.assertIn(x["security_type"], CV.SECURITY_TYPES, cik)
            self.assertIn(r["equity_reason"], ID.EQUITY_REASONS + (None,), cik)
            if r["equity_ticker"]:
                x = next(x for x in r["securities"] if x["ticker"] == r["equity_ticker"])
                self.assertIn(x["security_type"], CV.EQUITY_TYPES, cik); self.assertIn(x["listing"], ("exchange_listed", "otc"), cik)

    def test_otc_equity_and_venue_from_the_submissions(self):
        s = self.I.record(944075)           # Socket Mobile trades OTC as SCKT: an OTC equity, an investable listing
        self.assertEqual((s["equity_ticker"], s["listing_status"]["status"], s["listing_status"]["security_type"]), ("SCKT", "otc", "common"))
        self.assertEqual(ID.eligibility_of(s), [])
        I = ID.Identity(rows=[[3197, "CECO ENVIRONMENTAL CORP", "CECO", None]], today=TODAY, submissions={"3197": subs(
            ("10-Q", "2026-11-04", "0000003197-26-000050", ""), tickers=["CECO"], exchanges=["TXSE"])},
            covers={"0000003197-26-000050": [("Common Stock", "CECO", "TXSE")]})
        r = I.record(3197)
        self.assertEqual((r["equity_ticker"], r["listing_status"]["status"], r["securities"][0]["exchange"]), ("CECO", "exchange_listed", "TXSE"))


class TestEquityTicker(unittest.TestCase):
    """The equity ticker is the exchange-listed (else OTC) ticker a cover page types common, ordinary, ADS or LP units; a
    debt, preferred, warrant, right, unit or unknown-type line is never one, whatever its symbol looks like."""
    def setUp(self): self.I = fixture_identity()

    def test_tc_energy(self):
        r = self.I.record(1232384)
        self.assertEqual((r["equity_ticker"], r["tickers"][0], r["exchanges"][0]), ("TRP", "TRP", "NYSE"))
        self.assertEqual({x["ticker"]: x["security_type"] for x in r["securities"]}["TCANF"], "unknown")   # never typed by shape
        self.assertEqual(self.I.identity(1232384)["equity_ticker"], "TRP")

    def test_compass_preferreds_are_typed_from_the_cover(self):
        r = self.I.record(1345126)
        self.assertEqual(r["equity_ticker"], "CODI")
        self.assertEqual({x["ticker"]: x["security_type"] for x in r["securities"]},
                         {"CODI": "common", "CODI-PB": "preferred", "CODI-PA": "preferred", "CODI-PC": "preferred"})

    def test_debt_or_preferred_only_lines_leave_the_equity_unresolved(self):
        for cik, lines in ((1348952, [("ELC", "debt")]), (30554, [("CTA-PB", "preferred"), ("CTA-PA", "preferred")])):
            r = self.I.record(cik)
            self.assertEqual((r["equity_ticker"], r["equity_reason"], r["listing_status"]["status"]), (None, "EQUITY_UNRESOLVED", "unresolved"), cik)
            self.assertEqual([(x["ticker"], x["security_type"]) for x in r["securities"]], lines)
            self.assertIn("none is a verified common, ordinary, ADS or LP-unit line", ID.status_note(r["listing_status"]))
            self.assertEqual(r["reporting_status"]["status"], "reporting")            # it reports; its equity is not listed
            self.assertEqual([e["code"] for e in ID.eligibility_of(r)], ["EQUITY_UNRESOLVED"])
        r = self.I.record(1348952)
        self.assertEqual(ID.identity_note(r["reporting_status"], r["listing_status"], r["equity_reason"]),
                         "reporting: current (10-Q 2026-11-02, 0000065984-26-000325); equity security unresolved (SEC lines: ELC debt; "
                         "none is a verified common, ordinary, ADS or LP-unit line)")

    def test_brookfield_infrastructure_partners(self):
        r = self.I.record(1406234)
        self.assertEqual((r["equity_ticker"], r["equity_reason"]), (None, "EQUITY_UNRESOLVED"))
        types = {x["ticker"]: x["security_type"] for x in r["securities"]}
        self.assertEqual((types["BIPH"], types["BIPI"], types["BIPJ"], types["BIP"], types["BIPF-PA"]), ("debt", "debt", "debt", "lp_units", "unknown"))
        succ = r["successor"]
        self.assertEqual((succ["cik"], succ["ticker"], succ["verified"]), ("2155396", "BIP", False))
        self.assertTrue(succ["verification"].startswith("candidate, not verified: successor issuer: 8-K12B 0001104659-26-129929"))
        self.assertIn("no cover page types BIP as its equity", succ["verification"])
        self.assertIn("candidate successor CIK 2155396, BIP (candidate, not verified", ID.status_note(r["listing_status"]))
        self.assertEqual(ID.short_note(r["reporting_status"], r["listing_status"], r["equity_reason"]),
                         "equity security unresolved (equity class delisted 2026-11-23, 25-NSE 0000876661-26-000949; successor not verified)")
        self.assertTrue(ID.eligibility_of(r)[0]["text"].startswith("Equity security unresolved: the equity class was delisted 2026-11-23"))
        self.assertTrue(ID.identity_note(r["reporting_status"], r["listing_status"], r["equity_reason"]).startswith(
            "reporting: current (20-F 2026-03-17, 0001406234-26-000002); equity security unresolved: equity class delisted 2026-11-23 "
            "(25-NSE 0000876661-26-000949); former ticker BIP; candidate successor CIK 2155396, BIP (candidate, not verified"))
        # the candidate successor itself: no periodic report, so no cover page types BIP and nothing is priced
        n = self.I.record(2155396)
        self.assertEqual((n["equity_ticker"], n["equity_reason"], n["reporting_status"]["status"]), (None, "EQUITY_UNRESOLVED", "reports_not_current"))

    def test_verified_successor(self):
        # once the successor files a periodic report whose cover page types BIP as its equity, the successor is verified and
        # the old CIK's equity is simply delisted (a hypothetical filing: none is on file at 2026-12-12)
        def sub(c):
            s = sec_submissions(c)
            return with_filing(s, "10-Q", "2026-12-10", "0002155396-26-000001") if int(c) == 2155396 else s
        I = fixture_identity(submissions=sub, covers=dict(fixture_covers(), **{"0002155396-26-000001": [("Class A Subordinate Voting Shares", "BIP", "NYSE")]}))
        self.assertEqual(I.record(2155396)["equity_ticker"], "BIP")
        r = I.record(1406234)
        self.assertTrue(r["successor"]["verified"]); self.assertEqual(r["equity_reason"], "EQUITY_DELISTED")
        self.assertTrue(r["successor"]["verification"].startswith("verified: successor issuer: 8-K12B 0001104659-26-129929"))
        self.assertIn("now CIK 2155396, BIP", ID.status_note(r["listing_status"]))

    def test_never_from_symbol_shape(self):
        rows = [[915913, "ALBEMARLE CORP", "ALB", "NYSE"], [915913, "ALBEMARLE CORP", "ALB-PA", "NYSE"]]
        r = ID.Identity(rows=rows, submissions={}).record(915913)
        self.assertEqual((r["equity_ticker"], [x["security_type"] for x in r["securities"]]), (None, ["unknown", "unknown"]))
        r = ID.Identity(rows=rows, submissions={}, covers={"915913": [
            ("Common Stock, $.01 Par Value", "ALB", "NYSE"),
            ("Depositary Shares, each representing a 1/20th interest in a share of 7.25% Series A Mandatory Convertible Preferred Stock", "ALB PR A", "NYSE")]}).record(915913)
        self.assertEqual((r["equity_ticker"], [x["security_type"] for x in r["securities"]]), ("ALB", ["common", "preferred"]))
        # one class on the cover page with no symbol, and one SEC ticker: that ticker is the class
        self.assertEqual(ID.Identity(rows=[[5, "X CORP", "XCRP", "OTC"]], submissions={}, covers={"5": [("Common Stock", None, None)]})
                         .record(5)["equity_ticker"], "XCRP")
        # a cover symbol that differs from SEC's ticker (a symbol changed after the cover page): with one SEC ticker and one
        # equity class on the cover, that ticker is the class, and the basis names the cover's symbol (finding R1-8: IA, cover ISSC)
        r = ID.Identity(rows=[[5, "X CORP", "NEWX", "Nasdaq"]], submissions={}, covers={"5": [("Common Stock", "OLDX", "NASDAQ")]}).record(5)
        self.assertEqual(r["equity_ticker"], "NEWX")
        self.assertIn("cover symbol OLDX", r["securities"][0]["type_source"]["basis"])
        # ... but never with two SEC tickers off that exchange, or two equity classes on the cover
        self.assertIsNone(ID.Identity(rows=[[5, "X CORP", "NEWX", "OTC"], [5, "X CORP", "NEWY", "OTC"]], submissions={},
                                      covers={"5": [("Common Stock", "OLDX", "NASDAQ")]}).record(5)["equity_ticker"])
        self.assertIsNone(ID.Identity(rows=[[5, "X CORP", "NEWX", "Nasdaq"]], submissions={},
                                      covers={"5": [("Common Stock", "OLDX", "NASDAQ"), ("Class B Common Stock", "OLDY", "NASDAQ")]}).record(5)["equity_ticker"])
        # a debt or preferred class under the old symbol is not equity: nothing is typed
        self.assertIsNone(ID.Identity(rows=[[5, "X CORP", "NEWX", "Nasdaq"]], submissions={},
                                      covers={"5": [("5.0% Notes due 2031", "OLDX", "NASDAQ")]}).record(5)["equity_ticker"])

    def test_quotes_only_for_the_equity_ticker(self):
        I = ID.Identity(rows=[[915913, "ALBEMARLE CORP", "ALB", "NYSE"], [915913, "ALBEMARLE CORP", "ALB-PA", "NYSE"]], submissions={},
                        covers={"915913": [("Common Stock", "ALB", "NYSE"), ("Depositary Shares, Series A Preferred Stock", "ALB PR A", "NYSE")]})
        out = suppliers(maker("Albemarle", "ALB", "NYSE", "0000915913"), ident=I)
        prov = mock.Mock(licensed=True); prov.quotes.return_value = {"ALB-PA": dict(ticker="ALB-PA", price=None, market_cap=123.0, date="2026-12-02")}
        c, prov = build(out, I, "915913", "Albemarle", prov)
        prov.quotes.assert_called_once_with(["ALB"]); self.assertIsNone(c["market_cap"])
        c, prov = build(suppliers(maker("TC Energy", "TRP", "NYSE / TSX", "0001232384")), fixture_identity(), "1232384", "TC Energy")
        prov.quotes.assert_called_once_with(["TRP"])
        # BIP L.P.: a debt line (BIPH) is never priced; the company fails with the unresolved equity
        out = suppliers(maker("Brookfield Infrastructure Partners", "BIP", "NYSE", "0001406234"))
        prov = mock.Mock(licensed=True); prov.quotes.return_value = {"BIPH": dict(ticker="BIPH", price=None, market_cap=9e9, date="2026-12-02")}
        c, prov = build(out, fixture_identity(), "1406234", "Brookfield Infrastructure Partners L.P.", prov)
        prov.quotes.assert_not_called()
        self.assertIsNone(c["market_cap"]); self.assertIsNone(c["equity_ticker"]); self.assertEqual(c["screen"], "fail")
        self.assertTrue(c["screen_reasons"][0].startswith("Equity security unresolved"))
        self.assertEqual([e["code"] for e in c["eligibility"]], ["EQUITY_UNRESOLVED"])


class TestReportingStatus(unittest.TestCase):
    """reporting_from: periodic reports and Form 15 only (a Form 25 never decides it)."""
    def rep(self, *filings, **kw): return ID.reporting_from(ID.filings_of("7", subs(*filings)), TODAY, **kw)

    def test_the_four_values(self):
        r = self.rep(("10-Q", "2026-11-01", "0000000007-26-000001", ""))
        self.assertEqual((r["status"], r["form"], r["accession"]), ("reporting", "10-Q", "0000000007-26-000001"))
        r = self.rep(("10-K", "2025-06-01", "0000000007-25-000001", ""))
        self.assertEqual((r["status"], r["date"]), ("reports_not_current", "2025-06-01"))
        r = self.rep(("15-12G", "2026-02-01", "0000000007-26-000002", ""), ("10-Q", "2026-01-05", "0000000007-26-000001", ""))
        self.assertEqual((r["status"], r["form"], r["latest_periodic"]["accession"]), ("terminated", "15-12G", "0000000007-26-000001"))
        r = self.rep(("10-Q", "2026-11-01", "0000000007-26-000003", ""), ("15-12G", "2026-02-01", "0000000007-26-000002", ""))
        self.assertEqual(r["status"], "reporting")                         # a later periodic report: reporting again
        r = self.rep(("RW", "2026-05-06", "0000000007-26-000004", ""), ("S-1", "2026-01-06", "0000000007-26-000001", ""))
        self.assertEqual((r["status"], r["form"]), ("not_registered", "RW"))
        self.assertEqual(self.rep(("F-4", "2026-05-06", "0000000007-26-000004", ""))["form"], "F-4")
        r = self.rep(("8-A12B", "2026-05-06", "0000000007-26-000004", ""))
        self.assertEqual((r["status"], r["form"]), ("reports_not_current", "8-A12B"))
        self.assertEqual(self.rep()["status"], "not_registered")

    def test_form_25_never_sets_reporting(self):
        r = self.rep(("25-NSE", "2026-11-20", "0000000007-26-000009", ""), ("10-Q", "2026-11-01", "0000000007-26-000001", ""))
        self.assertEqual((r["status"], r["form"]), ("reporting", "10-Q"))

    def test_a_form_15_that_does_not_end_the_issuer_reporting(self):
        I = fixture_identity()
        o = I.record(1317945)          # Omega Flex: the 15-15D is its 401(k) plan's
        self.assertEqual((o["reporting_status"]["status"], o["equity_ticker"]), ("reporting", "OFLX"))
        self.assertIn("employee benefit plan", o["reporting_status"]["note"])
        w = I.record(1603923)          # Weatherford: the Form 15 deregisters the Irish plc's shares after the successor's 8-K12B
        self.assertEqual(w["reporting_status"]["status"], "reporting")
        self.assertIn("successor issuer notice 8-K12B 0001603923-26-000135", w["reporting_status"]["note"])
        # a Form 15 for a debt class only, while the equity is listed: that class's registration ends, not the reporting
        f = (("15-12B", "2026-11-20", "0000000007-26-000009", "", "f15.htm"), ("10-Q", "2026-11-01", "0000000007-26-000001", ""))
        debt = lambda f: dict(title="5.50% Senior Notes due 2027", types=["debt"], security_type="debt", plan=False)
        self.assertEqual(self.rep(*f, form15=debt, equity_listed=True)["status"], "reporting")
        self.assertEqual(self.rep(*f, form15=debt, equity_listed=False)["status"], "terminated")
        self.assertEqual(self.rep(*f)["status"], "terminated")                 # not read: the form's own rule
        both = lambda f: dict(title="Ordinary Shares ... Fixed Rate Senior Notes Due 2027", types=["debt"], security_type="debt", plan=False)
        self.assertEqual(self.rep(*f, form15=both, equity_listed=True)["status"], "terminated")   # it names the shares too
        # Telefonica: one 15F-12B for its ordinary shares, ADSs and notes ends its reporting
        t = I.record(814052)
        self.assertEqual((t["reporting_status"]["status"], t["reporting_status"]["form"]), ("terminated", "15F-12B"))

    def test_reports_not_current_has_a_reason(self):
        r = self.rep(("10-K", "2025-06-01", "0000000007-25-000001", ""))
        el = ID.eligibility(r, None, None)
        self.assertEqual([e["code"] for e in el], ["REPORTS_NOT_CURRENT"])
        self.assertIn("10-K 2025-06-01, 0000000007-25-000001; more than 15 months old", el[0]["text"])


class TestListingWithoutTickers(unittest.TestCase):
    """A CIK SEC's ticker file no longer lists: the class a Form 25 removed, else an 8-K item 3.01, else not listed."""
    def rec(self, *filings, **kw): return ID.Identity(rows=[], submissions={"7": subs(*filings)}, today=TODAY, **kw).record(7)

    def test_form_25_with_its_class(self):
        r = self.rec(("25-NSE", "2026-07-16", "0000000007-26-000005", "", "xslF25X02/primary_doc.xml"),
                     ("10-Q", "2026-05-11", "0000000007-26-000001", ""),
                     covers={"0000000007-26-000001": [("Common Stock", "SVN", "NYSE")]}, form25={"0000000007-26-000005": dict(title="Common Stock")})
        self.assertEqual((r["listing_status"]["status"], r["listing_status"]["former_ticker"], r["equity_reason"]), ("delisted", "SVN", "EQUITY_DELISTED"))
        self.assertEqual(r["reporting_status"]["status"], "reporting")    # the Form 25 does not touch it
        # a Form 25 for the notes only removes the notes
        r = self.rec(("25-NSE", "2026-07-16", "0000000007-26-000005", "", "xslF25X02/primary_doc.xml"),
                     ("10-Q", "2026-05-11", "0000000007-26-000001", ""),
                     covers={"0000000007-26-000001": [("Common Stock", "SVN", "NYSE"), ("6% Notes due 2030", "SVNN", "NYSE")]},
                     form25={"0000000007-26-000005": dict(title="6% Notes due 2030")})
        self.assertEqual([(x["ticker"], x["security_type"]) for x in r["securities"]], [("SVNN", "debt")])
        self.assertNotEqual(r["listing_status"]["status"], "delisted")

    def test_8k_item_301_and_reverse_merger(self):
        r = self.rec(("8-K", "2026-05-01", "0000000007-26-000010", "3.01"), ("15-12G", "2026-06-29", "0000000007-26-000020", ""))
        self.assertEqual((r["listing_status"]["status"], r["listing_status"]["form"]), ("delisted", "8-K"))
        self.assertEqual((r["reporting_status"]["status"], r["reporting_status"]["form"]), ("terminated", "15-12G"))
        r = self.rec(("8-K", "2013-10-17", "0000000007-13-000001", "2.01,5.01,5.06,9.01"))
        self.assertEqual((r["listing_status"]["status"], r["listing_status"]["form"], r["equity_reason"]), ("none", "8-K", "EQUITY_NOT_LISTED"))
        # the filing that explains it is cited (form, accession, date), never the day the ticker file was read
        self.assertEqual(ID.status_note(r["listing_status"]),
                         f"not listed (no ticker in {ID.TICKERS_SOURCE}); listing filings on file: 8-K 0000000007-13-000001 (2013-10-17; item 2.01)")
        self.assertEqual((r["listing_status"]["date"], r["listing_status"]["accession"]), ("2013-10-17", "0000000007-13-000001"))

    def test_a_listing_transfer_is_not_a_delisting(self):
        # Chart's January 2021 move from Nasdaq to NYSE: 8-K 3.01, 8-A12B, exchange certification, Form 25
        r = self.rec(("25", "2021-01-29", "0000000007-21-000004", ""), ("CERT", "2021-01-28", "0000000007-21-000003", ""),
                     ("8-A12B", "2021-01-27", "0000000007-21-000002", ""), ("8-K", "2021-01-19", "0000000007-21-000001", "3.01,9.01"))
        self.assertEqual(r["listing_status"]["status"], "none")
        self.assertIsNone(ID.transfer_of(dict(form="25", date="2021-06-29"), ID.filings_of("7", subs(("8-A12B", "2021-01-27", "a", "")))))
        # the fixture: Chart's 2021 transfer Form 25 does not make it delisted at a date in 2021
        a = fixture_identity().status_at(892553, "2021-02-01")
        self.assertNotEqual((a or {}).get("listing_status", {}).get("status"), "delisted")

    def test_no_submissions_means_unknown(self):
        r = ID.Identity(rows=[], submissions=lambda c: None).record(6)
        self.assertFalse(r["known"]); self.assertIsNone(r["reporting_status"])
        self.assertFalse(ID.status_known(r["listing_status"])); self.assertEqual(ID.eligibility_of(r), [])   # nothing is assumed
        self.assertEqual(ID.compact_record(r), dict(listing_status=None, reporting_status=None, securities=[], equity_ticker=None, equity_reason=None))
        # a ticker whose submissions (and so cover pages) were not read: the equity is unresolved, and says why
        r = ID.Identity(rows=[[1527166, "Carlyle Group Inc.", "CG", "Nasdaq"]], submissions=lambda c: None).record(1527166)
        self.assertEqual((r["equity_ticker"], r["equity_reason"]), (None, "EQUITY_UNRESOLVED"))
        self.assertIn("cover pages not read", ID.status_note(r["listing_status"]))


class TestPendingListing(unittest.TestCase):
    """Mkango Rare Earths Ltd (CIK 2052373): SEC's ticker file lists MKAR with no exchange and the CIK's submissions (read
    2026-12-12) hold only 425, F-4, 424B3, EFFECT and DRS filings: a proposed symbol, never a ticker or a quote key."""
    ROWS = [[2052373, "Mkango Rare Earths Ltd", "MKAR", None], [1652535, "ICHOR HOLDINGS, LTD.", "ICHR", "Nasdaq"]]
    SUB = subs(("425", "2026-12-11", "0001213900-26-128671", ""), ("424B3", "2026-11-20", "0001213900-26-122438", ""),
               ("EFFECT", "2026-11-04", "9999999995-26-003432", ",,"), ("F-4/A", "2026-10-26", "0001213900-26-112489", ""),
               ("F-4", "2026-05-20", "0001213900-26-059667", ""), ("DRS", "2026-02-13", "0001213900-26-016410", ""))

    def ident(self): return ID.Identity(rows=self.ROWS, submissions={"2052373": self.SUB}, today=TODAY)

    def test_identity_and_status(self):
        I = self.ident()
        idn = I.identity("0002052373")
        self.assertEqual((idn["tickers"], idn["equity_ticker"], idn["proposed"], idn["pending"]), ([], None, ["MKAR"], True))
        r = I.record(2052373)
        self.assertEqual((r["listing_status"]["status"], r["equity_reason"], r["reporting_status"]["status"]), ("pending", "EQUITY_PENDING", "not_registered"))
        self.assertEqual(ID.status_note(r["listing_status"]), "MKAR (proposed; no exchange or periodic report on file)")
        self.assertEqual([x["listing"] for x in r["securities"]], ["pending"])
        self.assertTrue(I.owner("MKAR")["pending"]); self.assertFalse(I.owns(2052373, "MKAR"))

    def test_backlog_fails_it_and_asks_no_quote(self):
        from engine.scoring.pillars import universe as U
        I = self.ident()
        out = suppliers(maker("Mkango Rare Earths", "MKAR", "Nasdaq", "0002052373"), ident=I)
        self.assertEqual((out["2052373"]["tickers"], out["2052373"]["listing_status"]["status"]), ([], "pending"))
        c, prov = build(out, I, "2052373", "Mkango Rare Earths Ltd")
        prov.quotes.assert_not_called()
        self.assertEqual(c["screen"], "fail")
        self.assertIn("Equity not yet listed: MKAR (proposed; no exchange or periodic report on file); not an investable listing.", c["screen_reasons"])
        x = ID.compact_record(I.record(2052373))
        self.assertTrue(U.excluded(x))
        self.assertEqual(U.not_scored_label(x), "not reporting, equity pending listing, not scored")


class TestEligibility(unittest.TestCase):
    """backlog.screen: the explicit eligibility reasons come first, each naming its SEC filing."""
    def test_backlog_reasons(self):
        out = suppliers(maker("Universal Stainless & Alloy Products", "APAM", "Euronext Amsterdam", "0000931584", status="subsidiary"),
                        maker("Crawford United", "CRAWA", "OTC", "0000047307"))
        self.assertEqual((out["931584"]["tickers"], out["931584"]["parent_listing"]), ([], "Euronext Amsterdam:APAM"))
        c, prov = build(out, fixture_identity(), "931584", "UNIVERSAL STAINLESS & ALLOY PRODUCTS INC")
        self.assertFalse(any("APAM" in (k.args[0] if k.args else []) for k in prov.quotes.call_args_list))
        self.assertEqual(c["screen"], "fail")
        self.assertEqual(c["screen_reasons"][:2], ["Not reporting: reporting terminated 2025-02-03 (15-12G 0001193125-25-018936).",
                                                   "Equity delisted 2025-01-23 (25-NSE 0001354457-25-000037); former ticker USAP; not an investable listing."])
        self.assertEqual([e["code"] for e in c["eligibility"]], ["NOT_REPORTING", "EQUITY_DELISTED"])
        self.assertIn("reporting: terminated 2025-02-03 (15-12G 0001193125-25-018936); equity: delisted 2025-01-23 (25-NSE 0001354457-25-000037)", B.id_text(c))
        c, _ = build(out, fixture_identity(), "47307", "CRAWFORD UNITED Corp")
        self.assertEqual([e["code"] for e in c["eligibility"]], ["NOT_REPORTING", "EQUITY_NOT_LISTED"])
        self.assertEqual(c["screen_reasons"][0], "Not reporting: reporting terminated 2026-02-26 (15-12G 0001437749-26-005837).")

    def test_no_periodic_report_on_file(self):
        # Soitec SA (CIK 1445214): SLOIF on OTC, but only F-6EF / F-6 POS / 424B3 filings: not registered for periodic
        # reports, and no cover page types SLOIF
        I = ID.Identity(rows=[[1445214, "Soitec SA", "SLOIF", "OTC"]], today=TODAY, submissions={"1445214": subs(
            ("F-6EF", "2026-06-05", "0001193805-26-000768", ""), ("F-6 POS", "2017-09-29", "0001193805-17-002850", ""),
            ("424B3", "2017-02-10", "0001193805-17-000125", ""))})
        r = I.record(1445214)
        self.assertEqual((r["reporting_status"]["status"], r["equity_reason"]), ("not_registered", "EQUITY_UNRESOLVED"))
        # each fact names its filing: the F-6EF the depositary filed, and the ticker file (with the day it was read)
        self.assertEqual((r["reporting_status"]["form"], r["reporting_status"]["accession"], r["reporting_status"]["date"]),
                         ("F-6EF", "0001193805-26-000768", "2026-06-05"))
        self.assertTrue(ID.no_periodic_on_file(r["reporting_status"]))
        c, _ = build(suppliers(maker("Soitec", "SOI.PA / SLOIF", "Euronext Paris / OTC", "0001445214"), ident=I), I, "1445214", "Soitec SA")
        self.assertEqual([e["code"] for e in c["eligibility"]], ["NOT_REPORTING", "EQUITY_UNRESOLVED"])
        self.assertEqual(c["screen"], "fail")


class TestStatusAt(unittest.TestCase):
    """status_at(cik, as_of): only filings accepted on or before as_of; the ticker file is not used before it was read."""
    def setUp(self): self.I = fixture_identity()

    def test_universal_stainless_through_time(self):
        a = self.I.status_at(931584, "2024-12-31")
        self.assertEqual((a["reporting_status"]["status"], a["listing_status"]["status"], a["equity_ticker"], a["equity_reason"]),
                         ("reporting", "exchange_listed", "USAP", None))
        self.assertEqual((a["listing_status"]["exchange"], a["listing_status"]["accession"]), ("NASDAQ", "0001437749-24-032576"))
        self.assertIn("cover page", a["listing_status"]["note"])        # the ticker file was read later: the cover page says it
        b = self.I.status_at(931584, "2025-01-24")
        self.assertEqual((b["reporting_status"]["status"], b["listing_status"]["status"], b["listing_status"]["accession"], b["equity_reason"]),
                         ("reporting", "delisted", "0001354457-25-000037", "EQUITY_DELISTED"))
        c = self.I.status_at(931584, "2025-02-04")
        self.assertEqual((c["reporting_status"]["status"], c["reporting_status"]["accession"], c["listing_status"]["status"]),
                         ("terminated", "0001193125-25-018936", "delisted"))
        self.assertEqual([e["code"] for e in ID.eligibility_of(c)], ["NOT_REPORTING", "EQUITY_DELISTED"])
        # the 25-NSE was accepted 2025-01-23T14:34:41Z: not yet knowable earlier that day
        self.assertEqual(self.I.status_at(931584, "2025-01-23T14:00:00Z")["listing_status"]["status"], "exchange_listed")
        self.assertEqual(self.I.status_at(931584, "2025-01-23T14:35:00Z")["listing_status"]["status"], "delisted")

    def test_chart_before_and_after_its_form_25(self):
        a = self.I.status_at(892553, "2026-07-15")
        self.assertEqual((a["equity_ticker"], a["listing_status"]["status"], a["reporting_status"]["status"]), ("GTLS", "exchange_listed", "reporting"))
        b = self.I.status_at(892553, "2026-07-17")
        self.assertEqual((b["equity_ticker"], b["listing_status"]["status"], b["listing_status"]["accession"], b["reporting_status"]["status"]),
                         (None, "delisted", "0000876661-26-000623", "reporting"))
        self.assertEqual(self.I.status_at(892553, "2026-07-30")["reporting_status"]["status"], "terminated")

    def test_absent_before_its_first_filing(self):
        self.assertIsNone(self.I.status_at(931584, "2020-01-01"))       # its oldest filing in the slice is 2020-09-28
        self.assertIsNotNone(self.I.status_at(931584, "2020-09-29"))
        self.assertIsNone(self.I.status_at(999999, "2026-01-01"))       # no submissions

    def test_ticker_not_known_at_date(self):
        # before SEC's ticker file was read, with no cover page typing an equity class, the ticker is not known
        sub = {"7": subs(("10-Q", "2026-05-11", "0000000007-26-000001", ""))}
        I = ID.Identity(rows=[[7, "SEVEN CORP", "SVN", "OTC"]], submissions=sub, rows_read_on="2026-12-12", covers={})
        x = I.status_at(7, "2026-06-01")
        self.assertEqual((x["equity_ticker"], x["listing_status"]["status"], x["equity_reason"]), (None, None, "EQUITY_UNRESOLVED"))
        self.assertTrue(x["listing_status"]["note"].startswith(ID.TICKER_NOT_KNOWN))
        # with a cover page typing SVN common (no exchange on it): the symbol is known then, its venue is not
        I = ID.Identity(rows=[[7, "SEVEN CORP", "SVN", "OTC"]], submissions=sub, rows_read_on="2026-12-12",
                        covers={"0000000007-26-000001": [("Common Stock", "SVN", None)]}, today=TODAY)
        y = I.status_at(7, "2026-06-01")
        self.assertEqual((y["equity_ticker"], y["listing_status"]["status"]), ("SVN", None))
        self.assertIn(ID.TICKER_NOT_KNOWN, y["listing_status"]["note"])
        # on or after the day the ticker file was read, it is used: SVN is quoted over the counter
        z = I.status_at(7, "2026-12-12")
        self.assertEqual((z["equity_ticker"], z["listing_status"]["status"]), ("SVN", "otc"))

    def test_retains_companies_that_later_delisted(self):
        # a historical test keeps Chart at a date before its delisting, with the identity it had then
        a = self.I.status_at(892553, "2026-03-31")
        self.assertEqual((a["equity_ticker"], a["equity_reason"]), ("GTLS", None))
        self.assertEqual(ID.eligibility_of(a), [])


class TestCompactAndNotes(unittest.TestCase):
    def test_compact_record(self):
        x = ID.compact_record(fixture_identity().record(931584))
        self.assertEqual(set(x), set(ID.IDENTITY_FIELDS))
        self.assertTrue(set(x["listing_status"]) - set(ID.COMPACT_EXTRA) <= set(ID.COMPACT_KEYS))
        self.assertEqual(x["listing_status"]["scope"], "equity class")
        self.assertEqual((x["reporting_status"]["status"], x["reporting_status"]["accession"]), ("terminated", "0001193125-25-018936"))
        self.assertEqual(x["securities"], [dict(ticker="USAP", exchange="NASDAQ", listing="delisted", security_type="common", title="Common Stock",
                                                source=dict(form="25-NSE", accession="0001354457-25-000037", date="2025-01-23"))])
        self.assertIsNone(ID.compact_status(None))

    def test_no_run_date(self):
        for cik in (76267, 1517302, 931584, 9984, 1406234):
            a = ID.compact_record(fixture_identity(datetime.date(2026, 12, 12)).record(cik))
            b = ID.compact_record(fixture_identity(datetime.date(2027, 1, 15)).record(cik))
            self.assertEqual(a, b, cik)
            self.assertNotIn("2027-01-15", json.dumps(b))

    def test_module_functions_use_the_default(self):
        with mock.patch.object(ID, "default", return_value=fixture_identity()):
            self.assertEqual(ID.sec_identity(1652535)["tickers"], ["ICHR"])
            self.assertEqual(ID.ticker_owner("UCTT")["cik"], "1275014")
            self.assertEqual(ID.listing_status(931584)["status"], "delisted")
            self.assertEqual(ID.identity_record(931584)["reporting_status"]["status"], "terminated")
            self.assertEqual(ID.status_at(931584, "2024-12-31")["equity_ticker"], "USAP")

    def test_quote_ticker(self):
        self.assertIsNone(ID.quote_ticker(dict(tickers=["BIPH"], equity_ticker=None, equity_reason="EQUITY_UNRESOLVED")))
        self.assertEqual(ID.quote_ticker(dict(tickers=["TCANF", "TRP"], equity_ticker="TRP", equity_reason=None)), "TRP")
        self.assertEqual(ID.quote_ticker(dict(tickers=["AAA"])), "AAA")        # a row written before the identity fields

    def test_reads_the_sec_files_through_the_cached_client(self):
        seen = []
        def fetch(url):
            seen.append(url)
            if url == ID.TICKERS_URL:
                with open(os.path.join(FIX, "company_tickers_exchange.json"), "rb") as fh: return fh.read()
            if url == ID.submissions_url(76267): return json.dumps(sec_submissions(76267)).encode()
            if url.endswith("/R1.htm"): return R1.replace("XYZ", "PKE").encode()
            return b""
        with mock.patch("engine.ingestion.sec.http.fetch", side_effect=fetch):
            self.assertEqual(ID.Identity(today=TODAY).record(76267)["equity_ticker"], "PKE")
        self.assertEqual(seen[:2], [ID.TICKERS_URL, "https://data.sec.gov/submissions/CIK0000076267.json"])
        self.assertIn("https://www.sec.gov/Archives/edgar/data/76267/000143774926032567/R1.htm", seen)
        self.assertTrue(all(u.startswith(("https://www.sec.gov/", "https://data.sec.gov/")) for u in seen))

    def test_documents_read_through_fetch_give_the_same_identity(self):
        # the parsers (cover page R1.htm, Form 25 class, Form 15 registrant and class) give what the parsed fixtures give
        def fetch(url):
            if url == ID.TICKERS_URL:
                with open(os.path.join(FIX, "company_tickers_exchange.json"), "rb") as fh: return fh.read()
            return sec_doc(url) or b""
        I, J = ID.Identity(fetch=fetch, today=TODAY, rows_read_on="2026-12-12"), fixture_identity()
        ciks = [f[3:13] for f in os.listdir(os.path.join(FIX, "submissions"))]
        self.assertGreater(len(ciks), 20)
        for c in ciks:
            self.assertEqual(ID.compact_record(I.record(c)), ID.compact_record(J.record(c)), c)

    def test_unreadable_ticker_file_raises(self):
        def bad(url): raise IOError("offline")
        with self.assertRaises(ID.IdentityUnavailable): ID.Identity(fetch=bad).identity(1)


# ---------------------------------------------------------------- research listings and suppliers (D1 rules, unchanged)
class TestResearchListings(unittest.TestCase):
    def test_pairs(self):
        self.assertEqual(ID.research_listings("CG / CGAU", "TSX / NYSE"), [("TSX", "CG"), ("NYSE", "CGAU")])
        self.assertEqual(ID.research_listings("ICHR, UCTT", "Nasdaq"), [("Nasdaq", "ICHR"), ("Nasdaq", "UCTT")])
        self.assertEqual(ID.research_listings("2330.TW / TSM", "TWSE/NYSE"), [("TWSE", "2330.TW"), ("NYSE", "TSM")])
        self.assertEqual(ID.research_listings("CGAU", "TSX/NYSE (per its 40-F, exchange not independently checked)"), [(None, "CGAU")])
        self.assertEqual(ID.research_listings("unverified", "TSE"), [])
        self.assertEqual(ID.research_listings(None, None, "Euronext Amsterdam:APAM"), [("Euronext Amsterdam", "APAM")])

    def test_us_exchanges(self):
        for e in ("NYSE", "Nasdaq", "NASDAQ", "NYSE American", "OTC", "OTCQX", "CBOE", "TXSE"): self.assertTrue(ID.us_exchange(e), e)
        for e in ("TSX", "Euronext Amsterdam", "Nasdaq Stockholm", "Nasdaq Helsinki", "TWSE", "TSE", None, ""): self.assertFalse(ID.us_exchange(e), e)
        for e in ("NYSE", "Nasdaq", "NYSE American", "NasdaqGS", "CBOE", "TXSE"): self.assertTrue(ID.national_exchange(e), e)
        for e in ("OTC", "OTCQX", None, "Nasdaq Stockholm"): self.assertFalse(ID.national_exchange(e), e)
        self.assertTrue(ID.otc_venue("OTC")); self.assertFalse(ID.otc_venue("NYSE"))

    def test_home_symbol(self):
        for raw, want in (("2330.TW", "2330"), ("SOI.PA", "SOI"), ("4063.T", "4063"), ("4971.TWO", "4971"), ("TECK.B", "TECK.B"), ("MTX", "MTX")):
            self.assertEqual(ID.home_symbol(raw), want, raw)


class TestConfirmedSuppliersIdentity(unittest.TestCase):
    def test_multi_listing_paired_by_position(self):
        out = suppliers(maker("Centerra Gold (Langeloth Metallurgical Facility)", "CG / CGAU", "TSX / NYSE", "0001854640"),
                        maker("Centerra Gold Inc.", "CGAU", "TSX/NYSE (per its 40-F, exchange not independently checked)", "0001854640"))
        s = out["1854640"]
        self.assertEqual(s["tickers"], ["CGAU"]); self.assertEqual(s["listings"], ["TSX:CG", "NYSE:CGAU"]); self.assertEqual(s["ticker_conflicts"], [])
        self.assertEqual(s["equity_ticker"], "CGAU")
        c, prov = build(out, fixture_identity(), "1854640", "Centerra Gold Inc.")
        prov.quotes.assert_called_once_with(["CGAU"])                      # CG is never a quote key

    def test_composite_maker_only_owned_tickers(self):
        s = suppliers(maker("Ichor Holdings and Ultra Clean Holdings", "ICHR, UCTT", "Nasdaq", "0001652535"))["1652535"]
        self.assertEqual(s["tickers"], ["ICHR"]); self.assertEqual(s["listings"], ["Nasdaq:ICHR"])
        self.assertEqual([(x["symbol"], x["sec_owner_cik"]) for x in s["ticker_conflicts"]], [("UCTT", "1275014")])
        self.assertIn("Ultra Clean Holdings", s["ticker_conflicts"][0]["note"])

    def test_renamed_ticker_uses_sec(self):
        s = suppliers(maker("Dauch Corp (formerly American Axle and Manufacturing)", "AXL", "NYSE", "0001062231"))["1062231"]
        self.assertEqual(s["tickers"], ["DCH"]); self.assertEqual(s["listings"], ["NYSE:DCH"])
        self.assertEqual([x["symbol"] for x in s["ticker_conflicts"]], ["AXL"])
        self.assertIn("SEC lists DCH for this CIK", s["ticker_conflicts"][0]["note"])

    def test_parent_listing_from_the_parent_field(self):
        out = suppliers(maker("Universal Stainless & Alloy Products (now Aperam)", None, None, "0000931584", status="subsidiary",
                              parent="Aperam (Euronext Amsterdam:APAM)"))
        self.assertEqual(out["931584"]["parent_listing"], "Euronext Amsterdam:APAM"); self.assertEqual(out["931584"]["tickers"], [])

    def test_foreign_listing_keeps_its_exchange(self):
        I = ID.Identity(rows=[[1046179, "TAIWAN SEMICONDUCTOR MANUFACTURING CO LTD", "TSM", "NYSE"], [886986, "TECK RESOURCES LTD", "TECK", "NYSE"],
                              [886986, "TECK RESOURCES LTD", "TCKRF", "OTC"]], submissions={})
        out = suppliers(maker("TSMC", "2330.TW / TSM", "TWSE / NYSE", "0001046179"), maker("TSMC", "2330 / TSM", "TWSE/NYSE", "0001046179"),
                        maker("Teck", "TECK / TECK.B", "NYSE / TSX", "0000886986"), ident=I)
        self.assertEqual((out["1046179"]["tickers"], out["1046179"]["listings"]), (["TSM"], ["TWSE:2330", "NYSE:TSM"]))   # one TWSE listing
        self.assertEqual((out["886986"]["tickers"], out["886986"]["listings"]), (["TECK", "TCKRF"], ["NYSE:TECK", "TSX:TECK.B", "OTC:TCKRF"]))

    def test_acquired_maker_parent_listing(self):
        s = suppliers(maker("Chart Industries", None, None, "0000892553", status="acquired", parent="Baker Hughes", parent_listing="Nasdaq:BKR"))["892553"]
        self.assertEqual((s["tickers"], s["listings"], s["parent_listing"]), ([], [], "Nasdaq:BKR"))
        self.assertEqual((s["listing_status"]["status"], s["listing_status"]["date"], s["reporting_status"]["status"]), ("delisted", "2026-07-16", "terminated"))
        s = suppliers(maker("Park Aerospace", "PKE", "NYSE", "0000076267", parent_listing="Nasdaq:BKR"))["76267"]
        self.assertEqual((s["tickers"], s["parent_listing"]), (["PKE"], None))


class TestExchangeFamilies(unittest.TestCase):
    def test_exchange_fields(self):
        for e, fams in (("TSE", {"JP"}), ("TPEx", {"TW"}), ("XETRA", {"DE"}), ("Nasdaq Copenhagen", {"DK"}), ("OTC Pink", {"US"}),
                        ("NYSE / Euronext Paris", {"US", "FR"}), ("SSE STAR", {"CN"}), ("KRX", {"KR"}), ("", set()), (None, set())):
            self.assertEqual(ID.exchange_families(e), fams, e)
        self.assertEqual(ID.exchange_families("BSE"), {"IN", "CN"})

    def test_symbol_suffixes(self):
        for s, fams in (("4971.TWO", {"TW"}), ("2330.TW", {"TW"}), ("6503.T", {"JP"}), ("SOI.PA", {"FR"}), ("IQE.L", {"UK"}),
                        ("BRK.B", set()), ("MTX", set())):
            self.assertEqual(ID.symbol_families(s), fams, s)

    def test_placeholders(self):
        for t in ("n/a", "N/A (private)", "unverified", "-"):
            self.assertEqual(ID.research_listings(t, "NYSE"), [], t)
        for e in ("unknown", "unknown (US)", "n/a", "", None, "various"): self.assertTrue(ID.placeholder_exchange(e), e)
        self.assertEqual(ID.research_listings("ACCV", "unknown (SEC filer; listing not confirmed)"), [(None, "ACCV")])

    def test_us_exchange_codes(self):
        for e in ("NasdaqGS", "NasdaqGM", "NasdaqCM", "OTCPK", "OTCQB", "NYSEArca", "NYSE American", "US exchange (listing unconfirmed)"):
            self.assertTrue(ID.us_exchange(e), e)
        for e in ("Cboe Canada", "Cboe Australia", "Nasdaq Stockholm", "unknown (US)", "TSX Venture", "NYSE/TSX"):
            self.assertFalse(ID.us_exchange(e), e)


class TestDeepDiveListing(unittest.TestCase):
    def test_mark_listing(self):
        from engine.valuation import deepdive as DD
        data = dict(generated="2026-12-12", companies=[dict(ticker="GTLS", name="Chart", cik="892553", screen="watch", screen_reasons=["x"]),
                                                       dict(ticker="PKE", name="Park", cik="0000076267", screen="pass"), dict(ticker="ZZZ", name="No CIK")])
        d = DD.mark_listing(data, ident=fixture_identity())
        self.assertEqual(data["companies"][0]["screen"], "watch")                                   # the input is not changed
        g, p, z = d["companies"]
        self.assertEqual((g["listing_status"]["status"], g["reporting_status"]["status"], g["screen"]), ("delisted", "terminated", "fail"))
        self.assertEqual(g["screen_reasons"], ["Not reporting: reporting terminated 2026-07-29 (15-12G 0001193125-26-322203).",
                                               "Equity delisted 2026-07-16 (25-NSE 0000876661-26-000623); former ticker GTLS; not an investable listing.", "x"])
        self.assertEqual((p["listing_status"]["status"], p["equity_ticker"], p["screen"]), ("exchange_listed", "PKE", "pass"))
        self.assertNotIn("listing_status", z)
        self.assertEqual(DD.listing_line(g), "Not an investable equity: reporting: terminated 2026-07-29 (15-12G 0001193125-26-322203); "
                                             "equity: delisted 2026-07-16 (25-NSE 0000876661-26-000623); former ticker GTLS; screen fail.")
        self.assertIsNone(DD.listing_line(p))
        md = DD.render(d)
        self.assertIn("| Chart (not an investable equity; formerly GTLS) |", md); self.assertIn("| Park (PKE) |", md)
        self.assertNotIn("(GTLS)", md)                                                              # never labelled by its old symbol
        self.assertEqual(DD.mark_listing(d, ident=fixture_identity()), d)                            # idempotent


class TestConflictsReport(unittest.TestCase):
    def test_report(self):
        import tempfile
        from engine import config
        from engine.discovery import identity_conflicts as IC
        I = ID.Identity(rows=sec_rows() + [[891014, "MINERALS TECHNOLOGIES INC", "MTX", "NYSE"]], submissions=sec_submissions)
        with tempfile.TemporaryDirectory() as root:
            os.makedirs(os.path.join(root, "sectors", "s", "chains"))
            makers = [dict(name="MTU Aero Engines", ticker="MTX", exchange="NYSE", status="public", node_id="n"),
                      dict(name="Universal Stainless & Alloy Products", cik="0000931584", status="subsidiary", node_id="n",
                           listing_status=dict(status="delisted", date="2025-01-23", form="25-NSE", accession="0001354457-25-000037"),
                           reporting_status=dict(status="terminated", date="2025-02-03", form="15-12G", accession="0001193125-25-018936"),
                           equity_reason="EQUITY_DELISTED")]
            with open(os.path.join(root, "sectors", "s", "chains", "c.json"), "w") as fh: json.dump(dict(makers=makers), fh)
            with mock.patch.object(config, "ROOT", root), mock.patch("engine.discovery.recursive.sec_tickers", return_value=({}, {})):
                md = IC.report_text(I, today="2026-12-12")
        self.assertIn("| sectors/s/chains/c.json | n | MTU Aero Engines |  | MTX | NYSE | MINERALS TECHNOLOGIES INC (CIK 891014) |", md)
        self.assertIn("| sectors/s/chains/c.json | Universal Stainless & Alloy Products | 931584 | NOT_REPORTING, EQUITY_DELISTED | terminated | "
                      "15-12G 0001193125-25-018936 2025-02-03 | delisted | 25-NSE 0001354457-25-000037 2025-01-23 |", md)


class TestSuccessor(unittest.TestCase):
    """A re-domiciled or re-registered company whose old CIK's SEC name, latest former name or former ticker now sits under
    another listed CIK gets a successor; it is verified only when the successor filed a successor issuer notice (8-K12B or
    8-K12G3) and a cover page types its ticker as its equity. Values: SEC's ticker file and submissions, read 2026-12-12
    (CBAK's successor filings are a test case)."""
    ROWS = [[2086841, "CBAK Energy Technology Ltd", "CBAT", "Nasdaq"], [1210708, "Star Equity Holdings, Inc.", "STRR", "Nasdaq"],
            [1210708, "Star Equity Holdings, Inc.", "STRRP", "Nasdaq"], [1791942, "JBS N.V.", "JBS", "NYSE"],
            [1560385, "Liberty Media Corp", "FWONA", "Nasdaq"], [1254699, "QVC Group, Inc.", "QVCG", "Nasdaq"]]
    SUBS = {
        "1117171": with_names(subs(("15-12G", "2026-06-29", "0001213900-26-073133", ""), ("10-Q", "2026-05-18", "0001213900-26-058528", ""),
                                   ("8-K", "2026-05-01", "0001213900-26-050980", "3.01")),
                              "CBAK Energy Technology, Inc.", [("CHINA BAK BATTERY INC", "2017-01-13")]),
        "707388": with_names(subs(("15-12G", "2025-09-03", "0001193125-25-195063", ""), ("25-NSE", "2025-08-22", "0001354457-25-000839", ""),
                                  ("8-K", "2025-08-22", "0001193125-25-185785", "2.01,3.01,3.03,5.01,5.02,7.01,9.01")),
                             "STAR OPERATING COMPANIES, INC.", [("STAR EQUITY HOLDINGS, INC.", "2025-08-22"), ("DIGIRAD CORP", "2020-12-28")]),
        "1450123": with_names(subs(("20-F", "2025-03-26", "0001013762-25-002376", ""), ("F-4", "2024-03-27", "0001213900-24-026248", "")),
                              "JBS S.A.", [("JBS S.A.", "2025-11-21")]),
        "1355096": with_names(subs(("15-12G", "2026-08-21", "0001104659-26-099689", ""), ("10-Q", "2026-08-04", "0001355096-26-000027", ""),
                                   ("25-NSE", "2026-06-08", "0001354457-26-000540", ""), ("8-K", "2026-04-20", "0001355096-26-000015", "3.01")),
                              "Old QVC Group, Inc.", [("QVC Group, Inc.", "2026-08-04"), ("Qurate Retail, Inc.", "2025-02-18")]),
        "2086841": with_names(subs(("10-Q", "2026-11-10", "0001213900-26-120000", ""), ("8-K12B", "2026-06-25", "0001213900-26-071000", "")),
                              "CBAK Energy Technology Ltd"),
    }
    COVERS = {"0001213900-26-120000": [("Ordinary Shares", "CBAT", "NASDAQ")]}

    def setUp(self): self.I = ID.Identity(rows=self.ROWS, submissions=self.SUBS, covers=self.COVERS, today=TODAY)

    def test_candidates_and_verified(self):
        for cik, succ, t, verified in (("1117171", "2086841", "CBAT", True), ("707388", "1210708", "STRR", False),
                                       ("1450123", "1791942", "JBS", False), ("1355096", "1254699", "QVCG", False)):
            with self.subTest(cik=cik):
                r = self.I.record(cik)
                s = r["successor"]
                self.assertEqual((s["cik"], s["ticker"], s["verified"]), (succ, t, verified))
                note = ID.succ_note(s)
                self.assertTrue(note.startswith(f"now CIK {succ}, {t}" if verified else f"candidate successor CIK {succ}, {t}"), note)
                if not verified: self.assertEqual(r["equity_reason"], "EQUITY_UNRESOLVED")
        r = self.I.record(1117171)       # CBAK: 8-K 3.01, then a Form 15 (reporting only); the successor CBAT is verified
        self.assertEqual((r["reporting_status"]["status"], r["listing_status"]["status"], r["equity_reason"]), ("terminated", "delisted", "EQUITY_DELISTED"))
        self.assertIn("verified: successor issuer: 8-K12B 0001213900-26-071000", r["successor"]["verification"])
        self.assertIn("former SEC name (to 2026-08-04) QVC Group, Inc.", self.I.record(1355096)["successor"]["basis"])

    def test_old_former_names_and_ambiguous_names_give_none(self):
        sub = dict(self.SUBS["1355096"], formerNames=[dict(name="LIBERTY MEDIA CORP", to="2011-09-21T00:00:00.000Z")])
        self.assertIsNone(self.I.successor(1355096, sub, "2026-06-08"))       # given up 15 years before the Form 25
        self.assertIsNone(self.I.successor(1355096, self.SUBS["1355096"]))    # no status date: no former name is used
        self.assertEqual(self.I.successor(1355096, self.SUBS["1355096"], "2026-06-08")["cik"], "1254699")
        I = ID.Identity(rows=self.ROWS + [[9001, "CBAK Energy Technology Co", "CBAX", "NYSE"]], submissions=self.SUBS)
        self.assertIsNone(I.record(1117171)["successor"])
        self.assertIsNone(self.I.record(2086841)["successor"])                 # an equity listed now has none

    def test_former_ticker_when_the_first_name_word_agrees(self):
        sub = with_names(subs(("15-12G", "2026-01-05", "0000000007-26-000001", "")), "Foo Holdings Inc", tickers=["FOOO"], exchanges=["Nasdaq"])
        I = ID.Identity(rows=[[9002, "Foo Group plc", "FOOO", "Nasdaq"]], submissions={"7": sub})
        self.assertEqual(I.record(7)["successor"]["cik"], "9002")
        self.assertIn("former ticker FOOO", I.record(7)["successor"]["basis"])
        I = ID.Identity(rows=[[9002, "Bar Corp", "FOOO", "Nasdaq"]], submissions={"7": sub})
        self.assertIsNone(I.record(7)["successor"])


if __name__ == "__main__":
    unittest.main()


class TestNoReadDateAndListingFilings(unittest.TestCase):
    """R2: a status read from SEC's ticker file alone ("none", "unresolved") never carries the day the file was read; it cites
    the filing that explains it (the cover page consulted; an 8-A, RW, Form 25 or 8-K item 2.01 for a CIK with no ticker), else
    no date. The file's vintage is recorded once per data file (identity_source)."""
    READ_ON = "2026-12-12"

    def test_xinxu_shape_cites_the_rw_and_the_8a(self):
        # Xinxu (CIK 1875994) as SEC's submissions show it: an 8-A12B 2025-09-30, an RW 2026-05-06, its last 20-F 2025-11-18 for
        # the year ended 2025-06-30 (fiscalYearEnd 0630); no ticker in SEC's ticker file
        sub = subs(("RW", "2026-05-06", "0001213900-26-052849", ""), ("20-F", "2025-11-18", "0001213900-25-111691", ""),
                   ("8-A12B", "2025-09-30", "0001213900-25-093513", ""), fiscalYearEnd="0630")
        sub["filings"]["recent"]["reportDate"] = ["", "2025-06-30", ""]
        r = ID.Identity(rows=[], submissions={"1875994": sub}, today=TODAY, rows_read_on=self.READ_ON).record(1875994)
        ls = r["listing_status"]
        self.assertEqual((ls["status"], ls["form"], ls["accession"], ls["date"]), ("none", "RW", "0001213900-26-052849", "2026-05-06"))
        self.assertEqual(r["equity_reason"], "EQUITY_NOT_LISTED")
        self.assertIn("8-A12B 0001213900-25-093513 (2025-09-30; a class registered for an exchange listing)", ls["note"])
        self.assertEqual([e.get("accession") for e in ls["evidence"]][:2], ["0001213900-26-052849", "0001213900-25-093513"])
        self.assertTrue(any(ID.TICKERS_URL == e.get("url") and not e.get("date") for e in ls["evidence"]))   # the ticker file, undated
        self.assertNotIn(self.READ_ON, json.dumps(r, default=str))
        # its FY2026 20-F (year ended 2026-06-30) was due 2026-10-31 (four months) and is not on file: a note, the status stays
        rs = r["reporting_status"]
        self.assertEqual(rs["status"], "reporting")
        self.assertEqual((rs["overdue"]["form"], rs["overdue"]["fiscal_year_end"], rs["overdue"]["due"]), ("20-F", "2026-06-30", "2026-10-31"))
        self.assertIn("annual report overdue (no 20-F for the fiscal year ended 2026-06-30 on file; due by 2026-10-31)", ID.reporting_text(ID.compact_record(r)["reporting_status"]))

    def test_not_overdue_inside_the_deadline_or_after_a_form_nt(self):
        fl = ID.filings_of("7", subs(("10-K", "2026-03-01", "a", "")))
        fl[0]["period"] = "2025-12-31"
        self.assertIsNone(ID.annual_overdue(fl, "2026-12-12", "1231"))           # the FY2025 10-K is on file
        fl[0]["period"] = "2023-12-31"                                           # FY2024's 10-K (due 2025-03-31) is not
        self.assertEqual(ID.annual_overdue(fl, "2025-04-15", "1231")["due"], "2025-03-31")
        self.assertIsNone(ID.annual_overdue(fl, "2025-03-20", "1231"))           # inside 90 days
        nt = ID.filings_of("7", subs(("NT 10-K", "2025-04-01", "b", "")))
        nt[0]["period"] = "2024-12-31"
        fl2 = nt + fl
        self.assertIsNone(ID.annual_overdue(fl2, "2025-04-10", "1231"))         # 15 more days after the Form NT
        self.assertEqual(ID.annual_overdue(fl2, "2025-04-20", "1231")["due"], "2025-04-15")
        self.assertIsNone(ID.annual_overdue(fl, "2025-04-15", None))             # no fiscal year end: not judged

    def test_unresolved_and_none_carry_no_read_date(self):
        # a ticker with no cover page that types it (submissions read, no periodic report): unresolved, no date
        sub = subs(("10-Q", "2026-11-01", "0000000007-26-000001", ""))
        I = ID.Identity(rows=[[7, "SEVEN CORP", "SVN", "NYSE"], [8, "EIGHT CORP", "EGT", ""]], submissions={"7": sub, "8": sub},
                        today=TODAY, rows_read_on=self.READ_ON, covers={})
        for c in (7, 8):
            ls = I.record(c)["listing_status"]
            self.assertIn(ls["status"], ("unresolved", "none"))
            self.assertIsNone(ls.get("date"), ls)
            self.assertNotIn(self.READ_ON, json.dumps(I.record(c), default=str))

    def test_every_fixture_status_dated_on_the_read_day_cites_a_filing_of_that_day(self):
        I = fixture_identity()
        for row in sec_rows():
            r = I.record(row[0])
            for k in ("listing_status", "reporting_status"):
                st = r.get(k) or {}
                if st.get("date") == self.READ_ON:
                    self.assertTrue(st.get("accession") and st.get("form"), (row, k, st))

    def test_form_25_alone_never_cites_the_form_25_for_reporting(self):
        r = ID.reporting_from(ID.filings_of("7", subs(("25-NSE", "2026-07-16", "0000000007-26-000005", ""))), TODAY)
        self.assertEqual(r["status"], "not_registered")
        self.assertFalse(r.get("form") or r.get("accession") or r.get("date"))
        self.assertIn("only Form 25", r["note"])
        r = ID.reporting_from(ID.filings_of("7", subs(("25-NSE", "2026-07-16", "0000000007-26-000005", ""))), TODAY, registered=True)
        self.assertNotEqual(r.get("form"), "25-NSE")
        self.assertFalse(r.get("date"))

    def test_site_files_carry_no_read_date(self):
        """The site's chain makers and backlog rows: no status dated with identity_source.read_on unless it cites a filing of
        that day, and no listing_check that names a read date."""
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        n = 0
        for rel in ("sectors/datacenter/site/chains.json", "sectors/datacenter/site/backlog.json"):
            p = os.path.join(root, rel)
            if not os.path.exists(p): continue
            with open(p) as fh: d = json.load(fh)
            read_on = (d.get("identity_source") or {}).get("read_on") or self.READ_ON
            rows = [m for c in d.get("chains") or [] for m in c.get("makers") or []] + list(d.get("companies") or [])
            for m in rows:
                for k in ("listing_status", "reporting_status"):
                    st = m.get(k) if isinstance(m.get(k), dict) else {}
                    n += 1
                    if st.get("date") == read_on:
                        self.assertTrue(st.get("accession"), f"{rel}: {m.get('name')} {k} dated {read_on} with no filing")
                self.assertNotRegex(str(m.get("listing_check") or ""), r"\(read \d{4}-\d\d-\d\d\)|SEC SEC", f"{rel}: {m.get('name')}")
        if not n: self.skipTest("no site files")


class TestTickerLabels(unittest.TestCase):
    """R2: a ticker is shown bare only when it is the equity line; every other SEC line carries its type."""
    def test_labels(self):
        sec = lambda *p: [dict(ticker=t, security_type=s) for t, s in p]
        g = dict(tickers=["GOOGL", "GOOG", "GOOGM", "GOOGN"], equity_ticker="GOOGL",
                 securities=sec(("GOOGL", "common"), ("GOOG", "common"), ("GOOGM", "preferred"), ("GOOGN", "unknown")))
        self.assertEqual(ID.ticker_labels(g), ["GOOGL", "GOOG", "GOOGM (preferred)", "GOOGN (type unknown)"])
        m = dict(tickers=["METC", "METCB", "METCI", "METCZ"], equity_ticker="METC",
                 securities=sec(("METC", "common"), ("METCB", "common"), ("METCI", "debt"), ("METCZ", "debt")))
        self.assertEqual(ID.ticker_labels(m), ["METC", "METCB", "METCI (debt)", "METCZ (debt)"])
        # R4 F3: each label comes from its own class; the issuer-level equity reason goes on the issuer line only
        self.assertEqual(ID.ticker_labels(dict(tickers=["GGB"], securities=sec(("GGB", "preferred")), equity_reason="EQUITY_UNRESOLVED")),
                         ["GGB (preferred)"])
        kyo = dict(tickers=["KYOCF", "KYOAY"], equity_reason="EQUITY_DELISTED",
                   securities=[dict(ticker="KYOCF", exchange="OTC", listing="otc", security_type="unknown"),
                               dict(ticker="KYOAY", exchange="OTC", listing="otc", security_type="unknown")])
        self.assertEqual(ID.ticker_labels(kyo), ["KYOCF (type unknown)", "KYOAY (type unknown)"])
        self.assertEqual(ID.ticker_labels(dict(tickers=["ABC"], securities=[dict(ticker="ABC", listing="delisted", security_type="ads")])),
                         ["ABC (ADS; delisted)"])
        self.assertEqual(ID.ticker_labels(dict(tickers=["MKAR"], securities=[dict(ticker="MKAR", listing="pending", security_type="common")])),
                         ["MKAR (common; proposed)"])
        for lab in ID.ticker_labels(kyo) + ID.ticker_labels(dict(tickers=["GGB"], securities=sec(("GGB", "preferred")), equity_reason="EQUITY_UNRESOLVED")):
            self.assertNotIn("equity", lab)
        self.assertEqual(ID.ticker_labels(dict(tickers=["AIRJ", "AIRJW"], equity_ticker="AIRJ", securities=sec(("AIRJ", "common"), ("AIRJW", "warrant")))),
                         ["AIRJ", "AIRJW (warrant)"])
        self.assertEqual(ID.ticker_labels(dict(tickers=["XYZ"])), ["XYZ"])          # a row with no SEC types: bare
        self.assertEqual(ID.ticker_labels(dict(tickers=["XYZ", "XYZW"], securities=sec(("XYZ", "common")))), ["XYZ", "XYZW (type unknown)"])

    def test_renderers_label(self):
        from engine.discovery import parts as P
        sec = [dict(ticker="CODI", security_type="common"), dict(ticker="CODI-PB", security_type="preferred")]
        row = dict(cik="1345126", tickers=["CODI", "CODI-PB"], securities=sec, equity_ticker="CODI")
        self.assertEqual(P.tk(row), "CODI, CODI-PB (preferred)")
        c = dict(row, listings=["NYSE:CODI"], parent_listing=None, reporting_status=None, listing_status=None, equity_reason=None)
        self.assertEqual(B.id_text(c), "CODI, CODI-PB (preferred)")


class TestTickerFileLag(unittest.TestCase):
    """A Form 25 for an equity class stands even while SEC's ticker file still lists its symbol on the exchange, when the
    filings show the ticker file is behind: an 8-K with items 2.01 and 3.01 closed the deal, a Form 15 followed, or the
    submissions JSON already puts the symbol on OTC (AES, Bio-Techne and Personalis in December 2026; Smart Powerr's CREG).
    It does not when the class passed to a successor issuer (Infinity Natural Resources' 8-K12B) or was registered again."""
    COVER = "0000000005-26-000010"

    def ident(self, filings, sub_ex="NYSE", tf_ex="NYSE", title="Common Stock"):
        sub = subs(*filings, ("10-Q", "2026-11-03", self.COVER, ""), tickers=["XCO"], exchanges=[sub_ex])
        return ID.Identity(rows=[[5, "X CORP", "XCO", tf_ex]], today=TODAY, submissions={"5": sub},
                           covers={self.COVER: [("Common Stock", "XCO", "NYSE")]}, form25={"0000876661-26-000979": dict(title=title)},
                           form15={})

    F25 = ("25-NSE", "2026-12-02", "0000876661-26-000979", "")

    def test_closing_8k_delists(self):
        r = self.ident([("8-K", "2026-12-02", "0000000005-26-000020", "2.01,3.01,3.03,5.01"), self.F25]).record(5)
        self.assertEqual((r["listing_status"]["status"], r["equity_ticker"], r["equity_reason"]), ("delisted", None, "EQUITY_DELISTED"))
        self.assertEqual([(x["ticker"], x["listing"]) for x in r["securities"]], [("XCO", "delisted")])
        self.assertIn("items 2.01 and 3.01", r["securities"][0]["ticker_file_lags"])
        self.assertEqual(r["exchanges"], [None])

    def test_form15_after_delists(self):
        r = self.ident([("15-12G", "2026-12-11", "0000000005-26-000030", ""), self.F25]).record(5)
        self.assertEqual(r["listing_status"]["status"], "delisted")

    def test_otc_in_submissions_makes_it_otc(self):
        r = self.ident([self.F25], sub_ex="OTC", tf_ex="Nasdaq").record(5)
        self.assertEqual((r["listing_status"]["status"], r["equity_ticker"], r["exchanges"]), ("otc", "XCO", ["OTC"]))
        self.assertEqual(sorted((x["listing"], x["exchange"]) for x in r["securities"]), [("delisted", "NYSE"), ("otc", "OTC")])

    def test_successor_issuer_keeps_the_listing(self):
        r = self.ident([self.F25, ("8-K12B", "2026-12-01", "0000000005-26-000021", "1.01,2.01,3.01,3.03,5.01")]).record(5)
        self.assertEqual((r["listing_status"]["status"], r["equity_ticker"]), ("exchange_listed", "XCO"))
        self.assertEqual(self.ident([self.F25, ("8-K12B", "2026-12-01", "0000000005-26-000021", "2.01,3.01")])
                         .status_at(5, "2026-12-10")["listing_status"]["status"], "exchange_listed")

    def test_registered_again_or_no_evidence_keeps_the_listing(self):
        r = self.ident([("8-A12B", "2026-12-09", "0000000005-26-000040", ""), self.F25,
                        ("8-K", "2026-12-02", "0000000005-26-000020", "2.01,3.01")]).record(5)
        self.assertEqual(r["equity_ticker"], "XCO")
        self.assertEqual(self.ident([self.F25, ("8-K", "2026-12-02", "0000000005-26-000020", "3.01,3.03,5.03")]).record(5)["equity_ticker"], "XCO")

    def test_non_equity_form25_never_overrides(self):
        r = self.ident([("8-K", "2026-12-02", "0000000005-26-000020", "2.01,3.01"), self.F25], title="4.350% Senior Notes due 2029").record(5)
        self.assertEqual(r["equity_ticker"], "XCO")


class TestAdsFootnote(unittest.TestCase):
    """A 20-F that lists only "Common Shares*" with the US symbol, its footnote saying the shares are registered "not for
    trading, but only in connection with the listing ... of American Depositary Shares" (TSMC's 2025 20-F, TSM on NYSE):
    the US line is the ADS. Without the footnote, or for a 10-K, the class stays common."""
    ACC = "0001628280-26-025362"
    FOOT = (b"<html><body><p>Common Shares, par value NT$10.00 each* TSM New York Stock Exchange</p>"
            b"<p>* Not for trading, but only in connection with the listing on the New York Stock Exchange, Inc. of American "
            b"Depositary Shares (&#8220;ADS&#8221;) representing such Common Shares.</p></body></html>")

    def ident(self, doc, form="20-F"):
        sub = subs((form, "2026-04-16", self.ACC, "", "tsm-20251231.htm"), tickers=["TSM"], exchanges=["NYSE"])
        return ID.Identity(rows=[[1046179, "TAIWAN SEMICONDUCTOR MANUFACTURING CO LTD", "TSM", "NYSE"]], today=TODAY,
                           submissions={"1046179": sub}, covers={self.ACC: [("Common Shares", "TSM", "NYSE")]},
                           form25={}, form15={}, fetch=lambda u: doc)

    def test_footnote_types_the_us_line_ads(self):
        r = self.ident(self.FOOT).record(1046179)
        self.assertEqual((r["equity_ticker"], r["securities"][0]["security_type"]), ("TSM", "ads"))
        self.assertEqual(r["listing_status"]["security_type"], "ads")

    def test_no_footnote_or_not_a_20f_stays_common(self):
        self.assertEqual(self.ident(b"<p>Common Shares TSM New York Stock Exchange</p>").record(1046179)["securities"][0]["security_type"], "common")
        self.assertEqual(self.ident(self.FOOT, form="10-K").record(1046179)["securities"][0]["security_type"], "common")

    def test_reader(self):
        self.assertIsNone(CV.ads_footnote(b"<p>American Depositary Shares, each representing two ordinary shares</p>"))
        self.assertIn("American Depositary Shares", CV.ads_footnote(self.FOOT))


class TestAdsSpellingsAndSharedSymbol(unittest.TestCase):
    def test_depository_spelling_and_adr_footnote(self):
        self.assertEqual(CV.classify("American Depository Shares (as evidenced by American Depository Receipts), each representing "
                                     "20 common shares par value COP 609 per share"), "ads")
        self.assertTrue(CV.ads_footnote(b"<p>Common Shares, par value NT$10.00 each* ASX</p><p>* Traded in the form of American "
                                        b"Depositary Receipts evidencing American Depositary Shares</p>"))

    def test_symbol_on_shares_and_ads_trades_as_the_ads(self):
        cv = dict(classes=[dict(title="common shares", symbols=["EC"], exchange="NYSE", security_type="common"),
                           dict(title="American Depository Shares", symbols=["EC"], exchange="NYSE", security_type="ads")])
        self.assertEqual(ID.type_tickers(["EC"], cv)["EC"][0]["security_type"], "ads")
