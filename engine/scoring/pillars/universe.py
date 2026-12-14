"""The scoring universe: which companies the 24-pillar evaluation and the three scores may score (D1, docs/ROADMAP-SPEC.md;
docs/GLOSSARY.md, "Ticker and listing identity").

A company is scored only when it is an investable equity today: SEC reporting status "reporting" (a 10-K, 10-Q, 20-F or 40-F
within 15 months and no later Form 15) and an equity_ticker (its exchange-listed, else OTC, line that a cover page types
common, ordinary, ADS or LP units; engine.ingestion.sec.identity). Otherwise it has an explicit eligibility reason, with the
SEC filing that shows it:

  NOT_REPORTING        reporting terminated (Form 15 after the latest periodic report) or not registered for periodic reports
  REPORTS_NOT_CURRENT  no periodic report within 15 months
  EQUITY_DELISTED      the equity class was removed from its exchange (Form 25 / 25-NSE for that class)
  EQUITY_PENDING       a proposed symbol with no exchange and no periodic report (a combination not yet closed)
  EQUITY_UNRESOLVED    SEC lines remain but none is a verified common, ordinary, ADS or LP-unit line (debt, preferred, unknown)
  EQUITY_NOT_LISTED    no SEC ticker for the equity

and is left out before any criterion or pillar runs, listed as "<reasons>, not scored", never given points or an NA.
Reporting status (Form 15, periodic reports) and listing (Form 25, ticker file) are separate facts: both are cited.

pillars_v1.json is frozen: it has none of these reason codes, and adding one would need version 1.1. So such companies are
excluded here, in code, and the frozen file is not touched.

An unknown identity (SEC's data could not be read for the CIK) is not taken as "not listed": the company stays in, and
nothing is assumed. When SEC's ticker file itself cannot be read, the caller (score.main) fails closed and scores nothing,
each company "listing not checked, not scored" (UNCHECKED). Pure functions: the caller passes each company's identity
fields. Research output, not investment advice.
"""
from engine.ingestion.sec import identity as ID

LABEL = dict(NOT_REPORTING="not reporting", REPORTS_NOT_CURRENT="SEC reports not current", EQUITY_DELISTED="equity delisted",
             EQUITY_PENDING="equity pending listing", EQUITY_UNRESOLVED="equity security unresolved", EQUITY_NOT_LISTED="equity not listed")
UNCHECKED = "listing not checked, not scored"

def fields(x):
    """The identity fields {listing_status, reporting_status, equity_reason} of x: a record or data row that carries them,
    or a bare listing status (then the equity reason follows from its status). None when unknown."""
    if not x: return None
    if "status" in x and "listing_status" not in x:
        return dict(listing_status=x, reporting_status=None, equity_reason=None)     # identity.eligibility derives it
    return x

def reasons(x):
    """The eligibility reasons of x ([] when it is an investable equity or its identity is unknown): identity.eligibility."""
    f = fields(x)
    if not f: return []
    if f.get("listing_status") is not None and not ID.status_known(f["listing_status"]): return []
    return ID.eligibility(f.get("reporting_status"), f.get("listing_status"), f.get("equity_reason"))

def excluded(x):
    """True when the identity keeps a company out of the universe: any eligibility reason."""
    return bool(reasons(x))

def not_scored_label(x):
    """'not reporting, equity delisted, not scored' (each reason, in order) for an excluded company; None otherwise."""
    el = reasons(x)
    return ", ".join(LABEL.get(e["code"], e["code"]) for e in el) + ", not scored" if el else None

def split(companies, status_of):
    """(kept, left_out) for a list of company records. status_of(company) gives its identity fields (a record, a data row,
    a bare listing status, or None when unknown). left_out rows: {cik, name, former_tickers, listing_status,
    reporting_status, equity_reason, eligibility, situation, reason}."""
    kept, out = [], []
    for c in companies:
        x = status_of(c)
        el = reasons(x)
        if not el:
            kept.append(c); continue
        f = fields(x)
        ls, rs = f.get("listing_status"), f.get("reporting_status")
        out.append(dict(cik=c.get("cik"), name=c.get("name"), former_tickers=list(c.get("former_tickers") or c.get("tickers") or []),
                        listing_status=ID.compact_status(ls) if ls and "scope" not in ls else ls,
                        reporting_status=ID.compact_reporting(rs) if rs else None, equity_reason=f.get("equity_reason"),
                        eligibility=[{k: e.get(k) for k in ("code", "form", "accession", "date")} for e in el],
                        situation=not_scored_label(x), reason="; ".join(e["text"].rstrip(".") for e in el)))
    return kept, out
