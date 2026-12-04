"""Dollar commitments a company announces in its own filings, named customer or not.

Contracts, orders, awards and backlog often appear first in 8-K press releases, and the
customer is often unnamed ("a leading hyperscaler", "a natural gas turbine OEM"). Those never
become relationships, because there is no company B to link to, but they are the clearest
evidence of demand committed before it reaches the income statement.

A ceiling (IDIQ vehicle, "up to", not-to-exceed) is kept as kind "ceiling" and scores little.
A sentence qualifies when it is in the company's own filing and has a dollar amount, a
commitment word (agreement, contract, order, award, backlog, reservation...) and a customer
word, and is not about the company's own financing, acquisitions or leases.

Run: python -m engine.extraction.commitments --sector datacenter
In:  docs.json.gz, discovered.json, sec_edges.json   Out: commitments.json {cik: [commitment, ...]}
"""
import gzip, json, re, sys
from engine import config
from engine.extraction.classify_rules import MONEY, SCALE

SENT = re.compile(r"(?<=[.!?])\s+(?=[A-Z•“\"(])")
KIND = [("capacity reservation", r"capacity reservation|reserv\w+ capacity"),
        ("purchase commitment", r"take-or-pay|minimum purchase|purchase commitment"),
        ("supply agreement", r"supply agreement"),
        ("colocation / lease", r"colocation|co-location|lease agreement|master lease|hosting agreement"),
        ("order", r"purchase orders?|\border(s|ed)?\b|bookings"),
        ("award", r"\baward(s|ed)?\b"),
        ("backlog", r"\bbacklog\b|remaining performance obligations?"),
        ("contract", r"\bcontract(s|ed)?\b(?!\s+(logistics|manufactur\w*|research|development organi[sz]ation|liabilit\w+|assets?|balances?))|\bagreement\b")]
CUSTOMER = re.compile(r"\b(customer|client|tenant|offtaker|hyperscal\w*|neocloud|utility|utilities|OEM|operator|developer|"
                      r"data cent(er|re)s?|purchaser|end user|government|department of|navy|army|air force)\b", re.I)
EXCLUDE = re.compile(r"\b(credit (agreement|facility)|loan|notes? (offering|due|payable)|convertible|private placement|"
                     r"public offering|at[- ]the[- ]market|underwrit\w+|warrants? to purchase|purchase price|acquisition of|to acquire|"
                     r"merger|consideration|share repurchase|financing|term loan|revolv\w+|we (leased|lease)|our lease|"
                     r"severance|compensation|bonus|grant|note purchase|of cash|cash and cash equivalents|cash balance|net loss|guidance)\b", re.I)
TERM = re.compile(r"\b(\d{1,2}|one|two|three|four|five|six|seven|eight|nine|ten|fifteen|twenty)[- ](\(\d+\)[- ])?years?\b", re.I)
MW = re.compile(r"\b(\d[\d,.]*)\s?(MW|megawatts?|GW|gigawatts?)\b")
UNNAMED = re.compile(r"\b(an?|one|two|three)\s+((leading|large|major|global|new|existing|u\.s\.|top)\s+){0,3}"
                     r"(investment[- ]grade\s+)?(hyperscal\w*|customer|client|tenant|oem|utility|operator|developer|technology company|"
                     r"cloud (service )?provider|neocloud|natural gas turbine oem|of natural gas turbines)\b[^,.;]{0,40}", re.I)
WORDNUM = dict(one=1, two=2, three=3, four=4, five=5, six=6, seven=7, eight=8, nine=9, ten=10, fifteen=15, twenty=20)

def money(s):
    m = MONEY.search(s)
    return float(m.group(1).replace(",", "")) * SCALE[m.group(2).lower()] if m else None

CEILING = re.compile(r"\b(ceiling|idiq|indefinite[- ]delivery|multiple[- ]award|eligible to compete|up to \$|not-to-exceed|potential value)\b", re.I)
REVENUE_FIG = re.compile(r"^\s*(of|in)\s+(total\s+|net\s+|annual\s+)?(revenues?|net sales|sales)\b", re.I)

def extract(text, names):
    out = []
    for s in SENT.split(text):
        if len(s) > 700 or "$" not in s or EXCLUDE.search(s) or not CUSTOMER.search(s): continue
        m = MONEY.search(s)
        if not m or REVENUE_FIG.match(s[m.end():]): continue          # "$1.7 billion of revenue" is not a contract
        v = money(s)
        window = s[max(0, m.start() - 150):m.end() + 150]               # the commitment word must be near the amount
        kind = next((k for k, rx in KIND if re.search(rx, window, re.I)), None)
        if not kind or not v or v < 1e6: continue
        if CEILING.search(window): kind = "ceiling"                     # a cap or vehicle, not a commitment
        named = [n for n, rx in names if rx.search(s)]
        u = UNNAMED.search(s)
        term = TERM.search(s)
        mw = MW.search(s)
        out.append(dict(kind=kind, value_usd=v, counterparty=", ".join(named) if named else (u.group(0).strip() if u else "not named"),
                        named=named, term_years=(int(term.group(1)) if term.group(1).isdigit() else WORDNUM[term.group(1).lower()]) if term else None,
                        mw=mw.group(0) if mw else None, passage=s.strip()))
    return out

def main(sector):
    d = config.data_dir(sector)
    E = json.load(open(f"{d}/sec_edges.json"))
    names = [(n["id"], re.compile(r"(?<![A-Za-z])(" + "|".join(re.escape(t) for t in n["terms"]) + r")(?![A-Za-z])")) for n in E["nodes"] if n.get("terms")]
    disc = {"cik:" + c["cik"] for c in json.load(open(f"{d}/discovered.json"))["companies"]}
    res = {}
    for x in json.load(gzip.open(f"{d}/docs.json.gz", "rt")):
        if x["filer"] not in disc: continue
        for c in extract(x["text"], names):
            res.setdefault(x["filer"], []).append(dict(c, form=x["form"], date=x["date"], accession=x["accession"], url=x["url"]))
    for k, cs in res.items():   # one entry per (value, kind): the same deal is repeated across releases and 10-Qs
        best = {}
        for c in sorted(cs, key=lambda c: c["date"]):
            best.setdefault((round(c["value_usd"], -5), c["kind"]), c)
        res[k] = sorted(best.values(), key=lambda c: -c["value_usd"])
    json.dump(res, open(f"{d}/commitments.json", "w"), indent=1)
    print(f"{sum(map(len, res.values()))} commitments for {len(res)} companies -> commitments.json", file=sys.stderr)

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--sector", required=True)
    main(ap.parse_args().sector)
