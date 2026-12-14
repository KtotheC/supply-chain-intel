# Metric glossary

One definition for each measure, used everywhere: pillars, screens, the screener import, research records, the
paper books, the backtest and the site. When two places seem to disagree, this page wins. The 24-pillar thresholds themselves live in
[`engine/scoring/pillars_v1.json`](../engine/scoring/pillars_v1.json) (version 1.0, frozen) and are explained in
[ROADMAP-SPEC.md](ROADMAP-SPEC.md#the-24-pillar-evaluation-version-10). They are research hypotheses to test,
not proven rules. Research output, not investment advice.

## Evidence classes

Every figure carries exactly one of four classes.

| Class | Meaning |
|---|---|
| `verified` | Stated in a filing, with accession number, URL, period and the quoted passage. |
| `calculated` | Arithmetic on verified inputs (or on prices and consensus, see `source_kind`). |
| `management_projection` | A future figure the company itself stated (guidance, planned capacity). |
| `hypothesis` | Our own judgement, assumption or inference, including our forecasts. |

A separate field, `source_kind`, says where a value came from: `filing`, `market_data`, `consensus`, `research`
or `forecast`. Prices and consensus are never `verified`. Words such as "estimate" or "unreviewed" are flags
(`estimate_flag`, `review_status`), not classes. A strong-looking result resting on weak or unreviewed data stays
a research candidate.

## Measures

**Book-to-bill (pillar S3).** Trailing-twelve-month (TTM) net orders divided by TTM revenue. When the company
states it, it is `verified`. Otherwise orders are worked out as TTM revenue plus the change in backlog over the
same twelve months: `calculated`, marked as an estimate, and unavailable (NA) when an acquisition or a change of
backlog definition affects the backlog. Latest-quarter and rolling views are extra displays, not the pillar value.

**Backlog coverage (pillar S2).** Company-total backlog divided by TTM revenue. Segment-only backlog does not
count. The older backlog screen (15% growth, 0.5x cover, "first book-to-bill found") is screen v0, kept as it is;
the pillars use 20% growth (S1) and 0.75x cover (S2). Coverage of consensus revenue is a different, private
measure called `backlog_to_consensus`.

**Public float (pillar O5).** The market value of shares held by non-affiliates, from the latest 10-K cover page
(`dei:EntityPublicFloat`): public and `verified`. It is measured at the end of the second fiscal quarter, so it can
be about 20 months old by the next 10-K; after 456 days it is stale and the pillar is NA. A float recomputed at
today's price is a separate private field, `float_usd_at_price`.

**Free cash flow (FCF).** Operating cash flow minus capital expenditure. Per share means divided by diluted
weighted-average shares. Capex that is not reported for the same year makes FCF unknown, never zero. The pillars
score plain FCF; when a working-capital swing is larger than 25% of operating cash flow (Powell's FY2026 contract
balances, +$284.2M on $433.7M, are the example), the swing is flagged and shown, not removed.

**Market cap.** Price times the latest cover-page share count filed on or before the price date, split-adjusted.
Fully diluted market cap is shown beside it. Market caps and prices from a provider or a quote site are kept in
`private/` only.

**Share dilution, one year.** Latest cover-page shares outstanding (`dei:EntityCommonStockSharesOutstanding`,
classes on one cover summed) divided by the cover-page count closest to 365 days earlier, within 330 to 400 days,
minus 1, split-adjusted. `calculated` from two `verified` counts, with both dates and accessions shown. Unavailable
as `TAG_MISSING` when either count is missing, as `SHARES_STALE` when the latest count is more than 300 days older
than the latest reported period, and as `SPLIT_UNRESOLVED` for an unexplained jump: the count fell below half, or
more than tripled, while weighted-average shares in the latest filing did not move the same way (below 0.75x, above
1.5x), or the latest filing restates the year-earlier weighted-average shares by a split ratio the counts do not show,
or the count ratio is within 2% of a common split ratio (2, 3, 4, 5 or 10, or the inverse) and no earlier filing gives the
year-earlier weighted-average shares as first reported (no restatement data), so an untagged split cannot be told from
issuance or buybacks. A split is taken out when it is tagged (`StockholdersEquityNoteStockSplitConversionRatio1`) or, untagged, only when
the latest filing restates the year-earlier weighted-average shares by about the same ratio as the count change.
There is no fallback to weighted-average shares. The screen v0 dilution flag is set above 10% (exactly 10% does not flag); it is
informational, listed among the reasons and not among the misses, so it never changes a pass. The value is shown to
one decimal. The same figure feeds the score's dilution input, the research record's exit triggers (item 13), which
set level -1 in book B's rule R1, and `sys-v1`'s kill criteria (shares up more than 25% in a year). A change in
trailing-average diluted shares is a different, lagging measure; weighted-average diluted shares are used only for
per-share figures. Applied by D1 (ROADMAP-SPEC) on 2026-12-12 to the backlog screen and the scores, including
`SPLIT_UNRESOLVED`; the older rule had a weighted-average fallback (used for 14 of 183 backlog companies), cover pairs
300 to 430 days apart, and inferred splits from flat weighted-average shares alone.
The counts come from the cover pages themselves when SEC's company facts are stale (R4, 2026-12-13): the facts carry
only an undimensioned `dei:EntityCommonStockSharesOutstanding`, and a filer that reports one count per class (Vishay:
common and Class B, both on `StatementClassOfStockAxis`) has none after it began doing so (Vishay's last undimensioned
count is 2012-07-27). Then the count is read from the cover page (`R1.htm`, else the FilingSummary's cover report) of
the latest 10-K, 10-Q, 20-F or 40-F, and the year-earlier one from the periodic report filed 330 to 400 days before
it: the classes on `StatementClassOfStockAxis` (or on no axis) typed common, ordinary, ADS or LP units are summed;
a preferred, unknown-type or `LegalEntityAxis` member is left out and named. Two counts compare only when they sum
the same number of classes (Vishay Precision Group's 2025 cover gives one undimensioned count and its 2026 cover Class
A and Class B: no comparable pair, `TAG_MISSING`). When no cover-page count can be read for the latest report, the
balance-sheet `us-gaap:CommonStockSharesOutstanding` at its period end is used, and the basis says so. The basis
names what was read: "undimensioned cover count stale (latest 2012-07-27, ...); latest: 10-Q 0000103730-26-000080
cover page (sum of the classes Common Stock and Class B Common Stock); a year earlier: 10-Q 0000103730-25-000067 cover
page (...)" (Vishay, +13.1%). The backlog screen reads cover pages; the score's dilution input is the one definition
(`engine/scoring/score.py` `share_dilution`), so the scores follow once their build passes the CIK to it.
Two or more classes of common stock are added only as a filing says they compare (round 5, 2026-12-13), read from the
text of the latest report or, when it does not repeat them, of the latest annual report filed on or before it
(`engine/ingestion/sec/cover.py` `conversion_terms`, `class_equivalents`): a class that converts into another at a stated
ratio counts at that ratio, a class that converts one-for-one is added as it is, and classes "identical in all economic
respects except voting" are added as they are. Berkshire Hathaway's 10-Q 0001193125-26-452412 states "Each share of Class
A common stock is convertible, at the option of the holder, into 1,500 shares of Class B common stock", so its count is
in Class B equivalents (Class B plus 1,500 times Class A) and the change is -1.5%, not the +2.25% of the plain sum;
Vishay's 10-K 0000103730-26-000019 says its Class B converts "on a share for share basis". When no filing read states how
the classes compare (an Up-C's non-economic Class B), there is no share-change figure and the basis says why. The basis
names the counts it used: "balance-sheet shares outstanding (us-gaap)" when the us-gaap count stood in for the cover
page, never "cover-page shares outstanding".

**Invested capital (pillar F2).** Book equity plus interest-bearing debt minus cash and non-operating investments.
Cash-rich companies can have tiny or negative invested capital; when the five-year average is zero or negative,
return on invested capital is not meaningful and F2 is NA (`IC_NONPOSITIVE`).

**Intrinsic value.** Only the five-year free-cash-flow-to-the-firm DCF behind pillar O7, base case, on fully
diluted shares. The ten-year reverse DCF is an auxiliary "what does the price imply" view and feeds no pillar.

**Expected return (pillar O8).** ((price in year five + dividends in years one to five) / price today) to the
power 1/5, minus 1. The year-five price is sustainable year-five EPS times the historical median exit P/E, capped
at 18x.

**Purchase-commitment cover (customer demand check).** Inventory purchase obligations divided by backlog at the
same balance-sheet date, both from the same 10-K: `calculated`, NA when either is not disclosed. Kulicke & Soffa
at FY2026: $608,650K / $720,306K = 0.845x.

**Receivables-to-revenue concentration (customer demand check).** A named customer's share of year-end accounts
receivable divided by its share of fiscal-year revenue, both from the concentration note: `calculated`, compared
exactly over the rounding range of the stated percentages. A risk flag shown beside the demand verdict, never part
of it: it reflects payment terms and year-end shipment timing as much as demand.

**Utilization.** Context only; no pillar uses it. Proxy utilization (from asset turnover, construction in
progress and similar) is labelled as a proxy and kept out of pillars and verified counts.

**Stale price.** Older than 7 calendar days on the evaluation date.

**Research confidence.** The existing evidence score (0-100) plus the number of pillars resting on an estimate
or an unreviewed input. It is shown beside the pillar score, never inside it.

**Reason codes.** Every unavailable value carries a code from the list in `pillars_v1.json` (for example
`NO_PRICE`, `FY_HISTORY_SHORT`, `RELATIONSHIP_UNVERIFIED`), each with a hint saying what to fetch next. The customer
demand check's codes live in its own frozen `demand_v1.json`, in the same format. Free text never stands in for a code. `LICENCE_WITHHELD` is different: the value exists but is shown on the private page
only, so public files show the status "withheld", which is not the same as unavailable.

## Identity and time

**Ticker and listing identity.** A company is identified by its SEC CIK. A US ticker is shown only when SEC's
`company_tickers_exchange.json` lists it for that CIK. Any other listing is written `EXCHANGE:SYMBOL` and is never a
quote key; an exchange field that names no venue ("unknown", "unknown (US)", "n/a") is no listing. A subsidiary shows
its parent's listing as `parent_listing`. Three facts about a CIK are kept apart, each with the SEC filing that shows it
(form, accession, date, `knowable_at` = SEC's acceptance time, url), and never merged into one status (A2, ROADMAP-SPEC
D1):

- `reporting_status`, the issuer's SEC registration and periodic reporting: `reporting` (a 10-K, 10-Q, 20-F, 40-F,
  10-KT or 10-QT, not an amendment, within about 15 months), `reports_not_current` (registered, but the latest periodic
  report is older, or none is on file), `terminated` (a Form 15-12B, 15-12G, 15-15D or 15F filed after the latest
  periodic report) or `not_registered` (only offering filings, or a withdrawn registration, RW). Form 15 concerns the
  registration or the reporting obligation: it sets only this field, never a listing.
- `listing`, per ticker (per security class): `exchange_listed` (the ticker file places it on a national exchange:
  NYSE and its markets, Nasdaq's US tiers, Cboe, TXSE), `otc` (quoted, not listed), `delisted` (a Form 25 or 25-NSE
  for that class, whose `descriptionClassSecurity` names it, or an 8-K item 3.01 followed by removal from the ticker
  file), `pending` (a proposed symbol: no exchange and no periodic report on file, such as Mkango Rare Earths' MKAR,
  written "MKAR (proposed; no exchange or periodic report on file)") or `none`. Form 25 concerns the exchange delisting
  of one security class: it sets only this field, never the reporting status, and a Form 25 for notes or preferred
  shares does not delist the common stock. An 8-A12B or exchange certification within 30 days of a Form 25 or 8-K 3.01
  is a transfer of listing, not a delisting. The issuer-level `listing_status` the site shows describes the equity class
  only (`scope` "equity class"): `exchange_listed` or `otc` with the equity ticker, `delisted`, `pending`, `none`, or
  `unresolved` (SEC lists securities for the CIK, but none is verified as its equity).
- `security_type`, per ticker: common, ordinary, ads, lp_units, preferred, debt, warrant, right, unit or unknown, from
  the inline XBRL cover page of the latest periodic report (`dei:Security12bTitle` with its trading symbol and exchange
  per class), with that report's accession, else explicit SEC evidence (a Form 25's class title), else unknown. It is
  never read from the shape of a symbol (a `-P`, `-W`, `-U` suffix or a Nasdaq fifth letter decides nothing).

`equity_ticker` is the exchange-listed (else OTC) ticker whose `security_type` is common, ordinary, ads or lp_units: the
only symbol used for quotes, market caps and share counts. A debt or preferred line never serves as the equity quote
identifier. With no verified equity line it is null, nothing is priced, and `equity_reason` says why:
`EQUITY_DELISTED`, `EQUITY_PENDING`, `EQUITY_NOT_LISTED` or `EQUITY_UNRESOLVED` (only debt, preferred or unknown-type
lines, such as Entergy Louisiana's notes; or the equity moved to a successor issuer that is not verified). A CIK whose
equity left the exchange in a reorganization or re-domicile may carry a `successor` {cik, name, ticker, verified,
verification}: the one other CIK in the ticker file holding its SEC name, its latest former name (given up within a
year) or its former equity symbol. It stays "candidate, not verified", and the equity `EQUITY_UNRESOLVED`, until SEC
filings establish both the successor issuer (an 8-K12B or 8-K12G3 filed by the successor) and that its ticker is
common equity (a cover page types it common, ordinary, ads or lp_units). Brookfield Infrastructure Partners L.P. (CIK
1406234) is the case: its BIP units were delisted (Form 25 of 2026-11-23); CIK 2155396 holds BIP now but has filed no
periodic report, so it is a candidate and BIP L.P.'s equity is shown as "equity security unresolved". CBAK Energy
Technology, Inc. (CIK 1117171) is the same today: CIK 2086841 filed an 8-K12B, but no cover page types CBAT yet. Once
both are on file the old CIK reads "now CIK 2086841, CBAT".

The eligibility reasons that make a company not an investable equity today are `NOT_REPORTING` (terminated or not
registered), `REPORTS_NOT_CURRENT` and the equity reason, each citing its filing; a company with no current SEC reports
always gets one. They are the first gate of the backlog screen and keep a company out of scores ("not scored"). The
site and reports show the two facts side by side, for example Universal Stainless & Alloy Products (CIK 931584):
"reporting: terminated 2025-02-03 (15-12G 0001193125-25-018936); equity: delisted 2025-01-23 (25-NSE
0001354457-25-000037); former ticker USAP". Crawford United's Form 15-12G sets only its reporting status. The short
reason shown in a ticker or Listing cell (on /companies, the node pages, /connections and the chain reports) cites each
filing too: "not an investable equity (equity delisted 2025-01-23, 25-NSE 0001354457-25-000037; reporting terminated
2025-02-03, 15-12G 0001193125-25-018936)"; a company with no ticker in SEC's ticker file names that file and its latest
listing filing. A Form 25 that names only the ADSs (`security_type` ads) delists the US ADS line, not the issuer: while
the company still reports and no other reason applies it reads "US ADS delisted 2025-05-30, 25-NSE 0000876661-25-000410;
home-exchange listing not checked" (Azul, CIK 1432364), never "not an investable equity"; with a separate reason, such as
Telefonica's 15F-12B, the issuer-level words stay, with both filings cited. Azul's current lines AZUL and AZUXY stay
"(type unknown)": its 20-F cover page lists the ADSs without a trading symbol, and a type is never read from a symbol.
On /connections a subsidiary or acquired company that is its own SEC registrant (Universal Stainless & Alloy Products,
CIK 931584, in Aperam's group; Chart Industries in Baker Hughes') is listed as a member of its parent's group, with its
own name, CIK and reason; the group's listing is its own rows' (Aperam: Euronext Amsterdam:APAM), never a member's.

Today's selections use the current record. Historical tests use `status_at(cik, as_of)`: the same three facts from
filings whose `acceptanceDateTime` is on or before `as_of` only, the equity line from the latest periodic report's cover
page knowable then. SEC's current ticker file is not used for a date before it was read ("ticker not known at date"), a
CIK with no filing on or before `as_of` is absent, and a company that later delisted keeps its identity and eligibility
at each past date (Universal Stainless is reporting with its common stock listed on 2024-12-31, delisted but still
reporting on 2025-01-24, and terminated on 2025-02-04). No status carries the run date or the day SEC's ticker file
was read: a status read from the ticker file alone ("none", "unresolved") cites the filing that explains it when there is
one (the cover page consulted; for a CIK with no ticker the newest 8-A, RW, Form 25 or 8-K item 2.01, as for Xinxu Copper's
RW of 2026-05-06 after its 8-A12B of 2025-09-30), else it has no date, so a rebuild on the same SEC data writes the same
file. The run date decides only whether the latest periodic report is within 15 months, and whether a reporting
company's annual report is past due (a note: "annual report overdue (no 20-F for the fiscal year ended 2026-06-30 on file;
due by 2026-10-31)", a 10-K counted 90 days and a 20-F four months after the fiscal year end, 15 more days after a Form NT).
Wherever a ticker is shown, a line SEC's cover pages do not type as common, ordinary, ADS or LP units carries its type
("GOOGM (preferred)", "METCI (debt)", "GOOGN (type unknown)"), and a line whose own class is not exchange-listed or
quoted carries that too ("ABC (ADS; delisted)", "XYZ (common; no exchange)", a proposed symbol "(proposed)"). Each label
comes from the ticker's own class (its `security_type` and `listing`); the issuer-level reason (equity delisted,
unresolved) is said once, on the issuer line, never on each ticker ("GGB (preferred); not an investable equity
(equity security unresolved)", not "GGB (preferred; equity unresolved)"). A row with no verified equity line and no
type for a ticker shows it "type unknown", never bare. A part's supplier and buyer rows carry no securities of their
own: the node pages and the parts report take them from the dataset company with the same CIK. A company whose equity
is unresolved is marked not an investable equity, unless it has a live listing (below).

A company that SEC-based screens do not cover (no current SEC reports, or its US line delisted or unverified) but that
has a live listing on its home exchange keeps that listing in the Listing column, and the SEC facts become a coverage
reason that cites the filing: Kyocera (CIK 57083) reads "TSE:6971 (no current SEC reports (latest periodic report 20-F
2018-06-27, 0001193125-18-204611); US ADR delisted 2018-06-15, Form 25 0001193125-18-193509)", Hitachi (CIK 47710)
"TSE:6501 (no current SEC reports (SEC reporting terminated 2012-04-27, 15F-12B 0001193125-12-188106); no verified US
equity line)". "Not an investable equity" is said only when no live listing is known. Eligibility does not change:
such a company is still left out of SEC-based screens and scores. A company with an ADS as its SEC equity line owns
the home listings of the shares the ADS represents, so they are its own listings, never a "parent": Sinopec Shanghai
Petrochemical (CIK 908732) reads "SSE:600688 / HKEX:0338 (no current SEC reports (SEC reporting terminated 2024-03-15,
15F-12B 0001193125-24-069155))"; "parent" is said only of a different issuer. A CIK SEC's ticker file gives no
ticker whose candidate successor is not verified reads "equity listing unresolved (candidate successor not verified)"
(BOXABL, CIK 1816937; JBS S.A., CIK 1450123), not "equity not listed". When the successor's SEC name differs from the
CIK's own and they match only once legal forms and punctuation are left out, the basis says so and quotes both names
("... match once legal forms and punctuation are left out (name_key): 'BOXABL Corp.' vs 'BOXABL Inc.'"). A US parent
listing takes the exchange SEC shows for the symbol (Linde Advanced Material Technologies: parent Nasdaq:LIN), and a
verifier's note shown on a page reads the same exchange ("Linde plc is correctly Nasdaq:LIN").
SEC's ticker file names every market of the NYSE group "NYSE"; the cover page that types the class names the market
(`dei:SecurityExchangeName` NYSEAMER, NYSEARCA), and that name is shown: Energy Fuels reads NYSE American:UUUU (10-Q
0001385849-26-000037), not NYSE:UUUU (`identity.cover_exchange`; the security's listing source cites the cover page).
One research symbol named on several exchanges ("UUUU" on "NYSE American / TSX") is not repeated on the other exchanges,
because the home symbol often differs (Energy Fuels is EFR on the TSX, Magna MG, POET PTK, Sibanye-Stillwater SSW on the
JSE): those exchanges are kept as `other_venues` and shown "also listed on TSX (symbol there not recorded)"; a listing
the research names with its own symbol ("TSE (also NYSE ADR: CAJ)", "SSE (and HKEX:2600)") is kept as named, and one
symbol on venues of one exchange family ("IFX" on "XETRA/Frankfurt") is that family's symbol (XETRA:IFX). A phrase in a
research ticker field is no symbol, nor are the symbols glued to it: "1301/1304 family" gives Chang Chun Group no listing
(its verifier found 1301 is Formosa Plastics), while "300757.SZ (A); H-share listed HKEX 2026-09-29" keeps 300757.SZ. One
venue written two ways ("TSE:4183", "Tokyo Stock Exchange:4183") is one home listing. Every home
listing any maker row names for a CIK is shown on every row of that CIK (Infineon, CIK 1107457, reads XETRA:IFX on the
gas-turbines IGBT row too). A maker the research calls a subsidiary keeps its own listings when SEC's name for its CIK is
its own name (Sinopec Shanghai Petrochemical, CIK 908732). A private or state-owned maker whose row carries another
company's CIK (Vacuumschmelze's row carries CIK 1385849, Energy Fuels, its buyer) has no ticker or CIK of its own on the
site: "private (being acquired by Energy Fuels, NYSE American:UUUU)"; a research symbol marked "(buyer)", "(parent)",
"(owner)" or "(proposed)" is never the maker's listing. A cover class flagged with no trading symbol
(`dei:NoTradingSymbolFlag`) does not type an OTC ticker of the CIK by the single-class rule (Sinopec Shanghai's SPTJF
stays "type unknown"). A backlog company that only subsidiary rows name reads SEC's issuer name first ("USA Rare Earth,
Inc. (Less Common Metals Ltd (UK))"). A research symbol marked "(unverified)" keeps the mark as a flag (`tickers_unverified`), never inside the
symbol ("033100", not "033100 (UNVERIFIED)"), and a placeholder ("UNVERIFIED") is no symbol; any other bracketed note is
dropped from the symbol too, and a symbol the record marks "(parent)" that is the parent listing's stays in the parent listing
only (Haynes International: no ticker of its own, parent BME:ACX). Connections join makers
that share a CIK into one company, whatever their names or listing text, before the listing-key and name rules. A
subsidiary or acquired maker with no listing of its own joins its listed parent by the listing its parent field names
(Leybold and Edwards Vacuum join Atlas Copco AB, Nasdaq Stockholm:ATCO-A; PCC's units join Berkshire Hathaway), and a
group is named after the listed company ("Atlas Copco AB", not "Edwards Vacuum"); a group of subsidiaries alone reads
"<parent> (<subsidiaries>)" with the parent's listing as its own. A company SEC-based screens do not cover shows the
listing read with its CIK's SEC identity, coverage reason included ("TSE:6501 (no current SEC reports (...))"). The ticker list in submissions JSON never makes a CIK listed, because it can still show a
ticker after delisting; it is read only to tell whether a CIK ever had an exchange listing and to find a successor.
A listed maker with no SEC company (no CIK, a live listing outside the US, not a subsidiary, not a row naming several
companies) carries a coverage reason that cites SEC's ticker file, shown beside its listing as an ex-filer's reason is:
Mitsubishi Heavy Industries reads "TSE:7011 (not in SEC's ticker file (no company of this name in SEC
company_tickers_exchange.json, read 2026-12-12))", and Safran the same on Euronext Paris:SAF. A maker whose research
symbol cannot be paired with each of its venues, one of them outside the US, keeps that label and takes the same reason:
"AZAD (listings unpaired: NSE / BSE); not in SEC's ticker file (...)" (`connections.unpaired_label`; a parts row shows
that label instead of "no ticker"). A maker the research calls public whose symbol it does not give ("unverified",
"(listed; code not verified)") reads "listing not verified (research names TSE)" with the same reason, never a bare
"public" (`recursive.unverified_listing`; a row naming several companies takes neither). "Not in SEC's ticker file" is
said only when the file has nothing for the company by name (its name before any bracket and each bracketed name, with
legal forms, ADR or state marks and spaces left out: "JEOL" is JEOL LTD/ADR, "MinebeaMitsumi" is MINEBEA MITSUMI Inc.), by
a US or OTC symbol its research names ("TSM" for TSMC; a home-market symbol such as the LSE's RR is never looked up in the
US table), or by a home listing another row carries a CIK for (`connections.listing_aliases`). When something matches,
the reason says the registration was not checked and names what matched ("SEC registration not checked (SEC
company_tickers_exchange.json, read 2026-12-12, lists JEOL LTD/ADR (CIK 2089509); not verified as this company)", "...
gives TSM to TAIWAN SEMICONDUCTOR MANUFACTURING CO LTD (CIK 1046179) ...", "... another row names TSXV:UCU with ...");
no CIK is taken from it (`identity.ticker_file_check`, `identity.us_research_symbols`, `connections.row_coverage`; the
site reads the reasons from `site/coverage.json`, the parts files from `sec_coverage`, and
`research/identity/conflicts.md` lists them). A parts research row takes the CIK its maker's chain row carries, by the
same rules as the chain (`parts.refresh_research_rows`, `recursive.alias_cik`), so a parts file never says "not verified
as this company" of a CIK the issuer's chain rows carry. Rows of one issuer read alike: a row without a CIK takes its issuer's
CIK only by a rule that can be checked (`connections.same_issuer`): one of its non-US research listings is a home listing
another row of the CIK names (Shin-Etsu's TSE:4063), or its name, its names in another order ("SPTS Technologies (KLA)"
and "KLA (SPTS Technologies)"), or its name before any bracket ("Mkango Rare Earths") is that of a row carrying the CIK,
both rows being subsidiaries or both not; every rule must give the same single CIK, a blank-check company's CIK is never
given, and anything else stays unmatched. These CIKs are hand records in `research/chains/raw/<chain>-splits.json`
(`cik`, `cik_basis`), and a second row of one issuer on one node is merged into the first by a split record
(`split_from`). A private maker merging with a blank-check company shows the SPAC's line as a related listing with its
type, never as its own ticker: "private (merging with Hall Chadwick Acquisition Corp, Nasdaq:HCAC (SPAC; type unknown))".
A CIK a research row carries that is a blank-check company's while the row names another company (REEcycle Holdings,
CIK 2079013 of Hall Chadwick Acquisition Corp) is dropped from the row (`recursive.spac_of_another`), and a private maker
being bought (Vacuumschmelze, by Energy Fuels) never carries the buyer's CIK, tickers or listing: the buyer shows only in
the note "private (being acquired by Energy Fuels, NYSE American:UUUU)", in the chains, the parts files
(`parts.related_of`) and the site.
A buyer row whose CIK is no dataset company carries its CIK's SEC lines in the parts files, so its tickers are typed too
("CODI-PB (preferred)"), and a former ticker reads with its type ("formerly CPTNW (warrant; delisted)"). A cover title of
"Depositary Shares" that names no underlying class (Duke Energy's DUK-PA, a preferred series) is of unknown type, never an
ADS. Parts files leave out the status fields no page reads (`knowable_at`, `listing_url`, a class's `title`).
A filed document SEC answers 404 for (the R1.htm or FilingSummary.xml of a filing made without XBRL) is recorded once
beside the SEC cache and not asked for again, so a cache-only rebuild does not depend on which pages were requested before.
An XBRL companyfacts 404 (a filer with no tagged statements, Soitec CIK 1445214) is recorded too, but only for as long as a
cached companyfacts copy stays current (a day; any age in a cache-only run).
When `company_tickers_exchange.json` cannot be read, the parts build reads `company_tickers.json` instead (CIK to
ticker, no exchanges, SEC's row order, nothing pending), and the scores score nothing ("listing not checked, not
scored"). Screener rows are matched to companies the same way. Applied (D1 on 2026-12-12, A2 after it) to the backlog
screen, deep dives, scores, discovered companies, chain makers on the site (`cik`, `tickers`, `listings`,
`parent_listing`, `listing_status`, `reporting_status`, `equity_ticker`, `equity_reason`), the companies page (merged
by CIK), parts files and connections. In parts files every row with a CIK, research rows included, carries only SEC's
tickers for that CIK; a research row's own symbols become `listings` (`EXCHANGE:SYMBOL`) or, for a subsidiary or
acquired company, `parent_listing`. A research row without a CIK keeps its symbols in `tickers`, but the parts report
and the site show them only as `EXCHANGE:SYMBOL` listings, never as bare tickers. Some research maker rows for
subsidiaries in the chain files still hold the parent's symbol as their ticker; the backlog screen and the site read it
as `parent_listing`.

**`knowable_at`.** The time a fact became public: the SEC acceptance time (`acceptanceDateTime`, UTC), an
exchange's publication time, a screener snapshot's `captured_at` (the export time, not the screener's "as of"
label), or a price's session close plus the provider's publication lag. Every research row carries it. A row
without it is treated conservatively as unavailable (`NOT_KNOWN_YET`) in any point-in-time use and is never used in
a decision.

**Point-in-time store.** Write-once storage for dated snapshots: screener exports, consensus and price snapshots,
research records and queues, portfolio decisions and SEC vintages. Each object is kept as its bytes plus a sha256
hash and a row in a hash-chained manifest; the same bytes again change nothing, and different bytes for the same
key are refused. Only a head line per area is public, in `research/heads/<area>.txt`: area, `as_of`, `captured_at`,
source, the sha256 of the latest manifest row and its row count. Never names, ranks or values.

**Average daily dollar volume (ADV).** `adv_usd_30d`: the mean of close times volume over the last 30 sessions
(`market_data.adv()`). Price-derived, so private. One definition for the cost tiers and the participation cap of
the backtest and the paper books.

## Fiscal periods

A fiscal year is a 10-K duration of 330 to 400 days (52/53-week years allowed). "Current" means the latest
completed fiscal year (FY0). Five-year averages use FY-4 to FY0; "five years ago" is FY-5, so pillars that compare
with five years ago need six annual figures. Trailing-twelve-month figures are used only by the supply-chain
pillars, O2 and O3. Older per-share figures are put on the latest split basis; an unexplained jump in the share
count makes share-based pillars NA (`SPLIT_UNRESOLVED`).

## Research workflow (pivot, 2026-12-12)

Research now starts from the user's value + momentum ranking. These terms are defined in
[ROADMAP-SPEC.md](ROADMAP-SPEC.md#pivot-research-starts-from-the-ranking).

**Screener snapshot.** One dated export of the user's ranking, from Stock Analysis or Portfolio123, saved unmodified
in the point-in-time store with its `as_of` (the screen date) and `captured_at`. Ranks, scores, factor columns,
prices, caps and estimates in it are licensed: `source_kind` `market_data` or `consensus`, never `verified`, and kept
in `private/` only.

**Research queue.** Ranks 1-30 of the latest screener snapshot, plus the paper books' holdings and the intersection
lane (every ranked company in the intersection, whatever its rank), with each company's research status and what to
fetch next. Private, because it shows which companies are ranked. It is not the `pillars todo` list of missing
pillar evidence, nor the pillars' "Turnaround queue" (a label in code).

**Intersection.** A company that surfaces independently through both discovery methods: ranked in the latest
snapshot, and also found by supply-chain discovery on its own, joined by CIK. One closed list decides what counts:
a chain maker, a backlog record, a deep dive or an evaluated candidate whose `discovered_via` is `chain`,
`backlog`, `candidate` or `anchor` (only the pre-pivot anchors KLA and Teledyne, and anchors that are themselves
chain makers found by the chains). A company researched only because it was ranked (`discovered_via: queue`), or
found while researching one (`queue_neighbour`, which a queue anchor's finds inherit), never counts.
`intersection_strict` also requires the supply-chain `first_seen` to be earlier than the company's first snapshot.
`calculated`, private. Whether the intersection adds anything is a hypothesis to test.

**Research record.** One dated, append-only record per company found by either discovery method: a private stub for
every company in a screener snapshot, and a public stub for every company in the public engine, rebuilt on a fixed
schedule. Full research goes to the research queue (private) and the 12 screen v0 passes (public). The record
answers five questions: why it is attractive today; what could change its earnings over the next 3-18 months; what
the market already expects; what evidence contradicts the thesis; and what would cause an exit. Public pages use
neutral headings instead ("Filing evidence of business change", "Evidence against", "Monitoring rules"). The
contradicting-evidence section is mandatory: when nothing is found it says so and lists the checks run. Exit
triggers are explicit rules, each `armed` or `fired`. Every row carries an evidence class and `knowable_at`.
Refresh triggers: a new snapshot, a new filing event for the company, a weekly rebuild for queue and holdings
records, and the public schedule; a record not rebuilt for 90 days is `stale`.

**Membership rule.** Which companies are ranked or queued comes from licensed ranks and is private. No public
output may depend on it: not its content, not whether a file exists, not when it appears. Public modules run on a
public universe defined without the ranking (every company with a CIK in the public engine), or a named
rank-independent subset such as the 12 screen v0 passes, on a fixed schedule. Anything started by the queue, the
intersection lane or a book holding is written to `private/` first, even for a company that is already public, and
is published only in such a scheduled batch. A test checks that the public files are the same with and without a
snapshot present.

**Paper books A, B and C, and the benchmark.** Three paper portfolios built from the same snapshot, on the same
dates, with the same costs and rules. A: ranks 1-5, equal weight. C: ranks 1-10, equal weight. B: A's five names,
with at most one replaced per rebalance by a name from ranks 6-10 under rule R1. The benchmark is the Russell 2000,
tracked through IWM's total return because the index data itself is licensed (to confirm). A paper record is not
a record of real trading.

**Research level (rule R1).** A name's level for book B, from customer demand check verdicts, reviewer-confirmed conflict notes
and fired default exit triggers. +1 when a customer demand check verdict is `confirmed downstream`, none is
`contradicted`, no -1 condition holds and the record is complete (an incomplete record, one without its
contradicting-evidence section, is never +1). -1 when a verdict is `contradicted`, a reviewer-confirmed conflict
note is open, or a default exit trigger has fired (backlog fell for two filings, book-to-bill under 1.0, shares up
more than 25% in a year, going-concern language, bankruptcy, change of control or delisting). 0 otherwise. Missing
information is level 0, never a pass or a fail. B swaps the lowest-level name in ranks 1-5 for the highest-level
name in ranks 6-10 only when the incoming level is strictly higher: a 0 can replace a -1, and two names at the same
level never swap.

**Shadow ranking (S30) and placebo (P).** Records with no money attached. S30 freezes the research level of every
name in the top 30 before prices are known, to test the research with more observations than book B gives. P is the
matched placebo: in each period where B swaps, P removes the same outgoing name and takes an incoming name drawn at
random from ranks 6-10; otherwise P equals A. So B and P differ only in which name comes in, which shows whether
research beats chance.

**Experiment exp-v1.** The pre-registered comparison of the books. Hypotheses, rules, costs, stopping rules and the
sha256 of every file that defines a level (`demand_v1.json`, the conflict-note schema, the exit-trigger rules) are
frozen in a private `params.json` before the first decision; only its hash is public. Each rebalance decision is
frozen, and its hash pushed, before the fill session opens. The counted period starts once item 11 gives levels for
the top 10; earlier rebalances are a labelled pilot. The shadow ranking's level IC is tested first and net B minus
A second. No efficacy claim is made before 36 months, when yearly interim looks start; a harm rule can stop B for
review earlier; every yearly look sends the user a consistency report. Any rule change starts a new version, and
the old one keeps running in shadow.

**Deprioritized.** No new work is scheduled. Existing code stays in the repository with its tests; the
specification is kept unchanged so work can resume; and a deprioritized module is still fixed when a data fix or a
failing test needs it. Deprioritized at the pivot: new industry maps (item 10), the reverse DCF (item 2) and new
pillars.
