# Metric glossary

One definition for each measure, used everywhere: pillars, screens, the backtest and the site. When two places
seem to disagree, this page wins. The 24-pillar thresholds themselves live in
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

## Fiscal periods

A fiscal year is a 10-K duration of 330 to 400 days (52/53-week years allowed). "Current" means the latest
completed fiscal year (FY0). Five-year averages use FY-4 to FY0; "five years ago" is FY-5, so pillars that compare
with five years ago need six annual figures. Trailing-twelve-month figures are used only by the supply-chain
pillars, O2 and O3. Older per-share figures are put on the latest split basis; an unexplained jump in the share
count makes share-based pillars NA (`SPLIT_UNRESOLVED`).
