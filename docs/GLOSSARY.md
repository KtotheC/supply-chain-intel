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
than the latest reported period, and as `SPLIT_UNRESOLVED` for an unexplained jump. There is no fallback to
weighted-average shares. The screen v0 dilution flag is set above 10% (exactly 10% does not flag); it is
informational, listed among the reasons and not among the misses, so it never changes a pass. The value is shown to
one decimal. The same figure feeds the score's dilution input, the research record's exit triggers (item 13), which
set level -1 in book B's rule R1, and `sys-v1`'s kill criteria (shares up more than 25% in a year). A change in
trailing-average diluted shares is a different, lagging measure; weighted-average diluted shares are used only for
per-share figures. Applied by D1 (ROADMAP-SPEC); until D1 lands, site values may still use the older rule (a
weighted-average fallback, used for 14 of 183 backlog companies, and cover pairs 300 to 430 days apart).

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

**Ticker and listing identity.** A company is identified by its SEC CIK. A US ticker is shown, or used to look up a
quote, only when SEC's `company_tickers_exchange.json` lists it for that CIK on the run date. Any other listing is
written `EXCHANGE:SYMBOL` and is never a quote key. A subsidiary shows its parent's listing as `parent_listing`. A
CIK with no row in `company_tickers_exchange.json` gets a listing status from its submissions: a Form 25 or 25-NSE,
a Form 15-12G, 15-12B, 15-15D or 15F, an 8-K with item 2.01 or 3.01, or a withdrawn registration (RW). Any status
other than listed (delisted, deregistered, withdrawn, or not listed, such as a debt-only filer) keeps it out of
screens. The ticker list in submissions JSON is not used for this, because it can still show a ticker after
delisting. Screener rows are matched to companies the same way. Applied by D1 (ROADMAP-SPEC); until D1 lands, site
values may still use the older rule.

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
