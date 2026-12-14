# supply-chain-intel

An investment research and portfolio selection engine. Research starts either from a company that a
private value + momentum ranking puts in its top 30, or from an economic bottleneck, following the
money upstream through verified commercial relationships to overlooked small public suppliers.

The engine is industry-agnostic. A **sector** supplies the starting companies, search terms and
hypotheses; the engine does discovery, extraction, classification, verification and screening.

> Research tooling, not investment advice. A relationship counts only when a filing passage states it,
> and every figure keeps its source, date and passage.

## Where it stands

| Phase | Deliverable | State |
|---|---|---|
| 1 | SEC ingestion and company discovery | done for datacenter: 157 tracked companies, 942 discovered filers |
| 2 | Verified supplier relationship extraction | running on 1,941+ filings; small-company passages hand-reviewed; commitment levels per relationship |
| 3 | Persistent knowledge graph | schema in `database/migrations/001_core.sql`; pipeline writes matching JSON |
| 4 | Autonomous recursive research | chain files L0-L4 for optical interconnect and gas turbines; SEC maker search, input expansion from makers' annual reports, worldwide research agents with adversarial verification |
| 5 | Financial screening and valuation | three scores (business, investment, evidence); one record per contract; customer investments as debt and dilution; valuation history from prices + XBRL once a price provider is connected |
| 6 | News and bottleneck discovery | not started |
| 7 | Sector expansion | aviation starter universe; energy and water stubs |
| 8 | Historical backtesting | not started; research records are the first test cases |
| 9 | Dashboard | the Next.js supply-chain explorer is live; the investment research dashboard is specified in [docs/ROADMAP-SPEC.md](docs/ROADMAP-SPEC.md) (Website plan), with private pages served locally only |

What comes next, in build order, is specified in [docs/ROADMAP-SPEC.md](docs/ROADMAP-SPEC.md). Since the December 2026 pivot, research starts from a private value + momentum ranking (dated screener snapshots, a research queue, one research record per company) beside supply-chain discovery, and paper books A, B and C test whether the research helps; the spec has fifteen items and a first deliverable of ticker and share-dilution fixes, with the reverse DCF, new industries and new pillars deprioritized. Every pillar, screen and paper-book metric is defined in [docs/GLOSSARY.md](docs/GLOSSARY.md).

## Pipeline (datacenter)

Each step is `python -m <module> --sector datacenter` and writes to `sectors/datacenter/data/`.

| Step | Module | Output |
|---|---|---|
| Co-mentions between tracked companies | `engine.ingestion.sec.comention` | `sec_edges.json` |
| Discover outside filers that name them | `engine.discovery.sec_search` | `discovered.json` |
| Refresh profiles and size metrics | `engine.discovery.sec_search --refresh` | `discovered.json` |
| Download latest 10-K / 10-Q / EX-99 text | `engine.ingestion.sec.filing_text` | `docs.json.gz` (not committed) |
| Cut and label passages (rules) | `engine.extraction.passages` | `passages.json.gz` |
| Roll up into relationships | `engine.verification.relationships` | `relationships.json` |
| LLM review of unsettled passages | `engine.extraction.llm_classify` | `llm_labels.json` |
| Re-run roll-up to apply LLM labels | `engine.verification.relationships` | `relationships.json` |
| Build the page's graph | `engine.orchestration.build_graph` | `site/chain.json` |
| Fetch the last year of 8-K press releases | `engine.ingestion.sec.evidence_docs --recent-8k 365 --tickers ...` | `docs.json.gz` |
| Dollar commitments in a company's own filings, named customer or not | `engine.extraction.commitments` | `commitments.json` |
| Normalized contracts (one record per contract) | `engine.valuation.contracts` | `contracts.json`, `research/contracts/contracts.md` |
| Price history, market cap, EV and multiples with percentiles | `engine.valuation.history --provider tiingo` | `valuation.json` |
| Three scores: business, investment, evidence | `engine.scoring.score` | `research/scores/<sector>.md`, `site/scores.json` |
| Customers investing in suppliers (8-K sweep) | `engine.discovery.customer_investments` | `research/customer_investments.json` |

Permit map: `sectors/datacenter/permits/fetch_echo.py`, `attribute_operators.py`, then
`node sectors/datacenter/site/build_map.mjs`.

### Recursive supply-chain discovery

A chain file (`sectors/<sector>/chains/<chain>.json`) runs from end demand (L0) through equipment (L1),
components (L2) and materials (L3) to manufacturing enablers (L4). Each node keeps its content per parent
unit, why supply is constrained, substitution, and makers with a verdict and evidence. The starting
companies are only starting points:

```bash
python -m engine.discovery.recursive import datacenter optical research/chains/raw/optical.json
```

```bash
python -m engine.discovery.recursive grow datacenter optical
```

```bash
python -m engine.discovery.recursive site datacenter
```

- `import` merges the output of the chain-research workflow (map, worldwide makers checked by an
  adversarial verifier, hypotheses and skeptic reviews). Research covers companies that file nothing
  with the SEC.
- `sec` searches EDGAR full text for each node's product phrases. A filing must pair the phrase with a
  maker verb in the company's own voice ("we manufacture ..."), not a purchase ("we buy ...").
- `expand` reads each maker's latest annual report for the inputs it says it buys (raw materials lists,
  sole and single sources). An input named by two makers of the same node becomes a node one level down.
- `grow` runs one full step; `report` writes `research/chains/<chain>.md`; `site` writes the page data.
- `engine.discovery.product_search "phrase" --cue make` is the same search by hand. A product phrase finds
  makers that never mention AI.
- `discovery` imports the recursive discovery workflow's output
  (`python -m engine.discovery.recursive discovery datacenter optical research/chains/raw/optical-discovery.json`).
  Each researched node carries ten attributes: the physical product, demand growth to 2030, makers worldwide,
  capacity, expansions, qualification requirements and lead times, substitutes, shortage evidence, pricing
  power, and its upstream suppliers and expansion equipment, which become child nodes until a raw material or
  an undecomposable process. Levels go past 4. Every claim carries an evidence class: verified (a primary
  source read), calculated, management_projection or hypothesis. Re-importing a file changes nothing.
- `engine.discovery.candidates` holds full evaluations of discovered public companies (market cap and EV,
  relevant revenue share, commitments, incremental revenue and profit, expansion capex, financing and dilution,
  bear/base/bull to 2030). `engine.valuation.scenarios.reverse` gives the 2030 net income and revenue needed
  for [withheld], [withheld], [withheld] and [withheld] at several P/E multiples, scaled for expected dilution.
  Commands: `python -m engine.discovery.candidates import <file> | report | site`.
  Each record carries an adversarial review (verdict, problems, corrections, evidence grade, situation). The
  computed evidence strength is capped at the reviewer's grade, because the reviewer re-checks what the record
  calls verified. Wave 2 (24 companies) and what survived are in `research/discovery/shortlist.md`.

#### Connections between chains

A research file can carry `explain` (plain English) and `cross_links` on nodes and a top-level `connections`
block (walkthrough, links, shared companies, bottlenecks, surprises); `import` keeps them, and re-importing
changes nothing. `engine.discovery.connections` joins every chain in every sector into one map: explicit
links (kept only when both chain and node exist; others are dropped with a warning), the same node id in two
chains, identical node names, and companies that make things in two or more chains (grouped by listing, else by
name without Inc, Corp, Ltd, NV and similar). Automatic links are marked as hypotheses. `site` writes all of it
to `chains.json` (one map for all sectors), the chain report gains "How it fits together" and "Connections to
other chains", and `python -m engine.discovery.connections report` writes `research/chains/connections.md`.

### Contracts and customer investments

`research/contracts/contracts.json` holds one record per unique contract: total value, term, guaranteed
minimum, revenue recognized, deployment conditions, incremental capex, gross margin, customer credit,
status. Later mentions attach to the record and are never added again. Backlog, RPO and ACV are
aggregates, shown on their own and never summed with contracts or each other. Divested, cancelled and
non-binding contracts are kept but excluded. The total that matters is incremental: annual value not
already in trailing revenue.

A customer's note, warrant, equity purchase or prepayment is a separate signal, not revenue: notes add
debt, prepayments add a liability, notes and warrants add potential dilution. A warrant that vests on
purchases discloses the most the customer may buy; that cap is not a commitment.

### Three scores

Each company gets three independent scores out of 100, in whole points:

| Business | Investment | Evidence |
|---|---|---|
| bottleneck severity 25 | valuation vs future earnings 30 | primary-source verification 30 |
| substitution difficulty 20 | incremental profitability 25 | independent customer confirmation 25 |
| demand growth 20 | balance sheet and cash flow 20 | financial data completeness 20 |
| commercial commitments 20 | capacity to scale 15 | product and chain specificity 15 |
| pricing power 15 | dilution risk 10 | freshness 10 |

A criterion with no input is **unknown**, not zero and not half: the score reads earned / assessed with the
range it could still reach. Bottleneck, substitution, pricing power and capacity are judgments in
`research/scores/judgments.json` until chain research supplies them. The combination gives a situation:
*candidate*, *exceptional business, priced in*, *cheap, no moat*, *promising, needs research*, *pass* or
*insufficient data*. `engine.valuation.reverse` works backward from a target return to the profit and
revenue it requires.

### Relationship types

Read as "A *type* B", where A is the filer and B the company its filing names.

| Type | Meaning | Why it matters |
|---|---|---|
| `supplies` | A sells to B | A is a potential beneficiary; `exposure_pct` when disclosed |
| `purchases_from` | A buys from B | B is A's supplier: next hop upstream |
| `licenses_to` / `licenses_from` | technology licensing | royalty revenue |
| `contract_with` | agreement, direction not stated | quantifiable when a value is disclosed |
| `competes_with` | competitors | competitive context |
| `partner` | JV, alliance, investment | context |
| `mentions` | named only | not evidence |

Each relationship keeps its passages (exact text, form, filing date, accession, URL), confidence,
corroboration (B's own filing states the mirror relationship), and any disclosed revenue share,
purchase share or contract value. Rules label every passage
(`engine/extraction/classify_rules.py`); the LLM sees only passages the rules could not settle.

### Commitment levels

A `supplies` relationship also records how firmly the customer is committed, strongest first:
`capacity_reservation` / `purchase_commitment` (reserved capacity, take-or-pay, minimum purchases) →
`supply_agreement` / `material_contract` / `contracted` (signed agreement, a dollar contract) →
`material_customer` (≥10% of total revenue) → `distribution` / `strategic_investment` → `customer` → `prospective`
(MOU, letter of intent, "potential customers"; never confirmed). A share of one segment's sales is kept as
`exposure_basis: segment`, not as a share of revenue, and a relationship the filer's newer annual report no
longer mentions is `stale`.

### Size metrics are separate

`public_float` (10-K cover, non-affiliate value at Q2 end), `market_cap` (price x shares),
`enterprise_value` (market cap + debt - cash) and `adv_usd_30d` (liquidity) are stored side by side
with their own dates (`engine/valuation/metrics.py`). Without a price, market cap, EV and liquidity
stay empty; the float is never used in their place. Prices come from a provider in
`engine/ingestion/market_data`: a dated CSV (`private/research/market_data/quotes.csv` first, for quote-site or typed market caps; a public `research/market_data/quotes.csv` only for figures that may be redistributed), or Tiingo daily prices
(read-only; the key is sent in an `Authorization: Token` header, which the cloud proxy can inject so the key
never enters the repo or the session). With price history, `engine.valuation.history` computes market cap,
fully diluted market cap, EV (fully diluted market cap + debt + noncontrolling interests - cash and
short-term investments), EV/revenue, EV/EBITDA and FCF yield at every quarter end, and where today's
multiples sit in their own five-year range.

### Market data, licensing and structural breaks

- **Point in time.** `fundamentals_as_of(f, date)` uses only SEC facts filed on or before the date and the
  share count from the latest cover page filed by then, so a backtest never sees later filings or restatements.
- **Historical market cap** is the share count known on each date (count date and filing date on or before it,
  share classes summed) times the as-traded close, with provider split factors applied between the count date
  and the price date. It is never today's share count times old prices. The fully diluted series adds options
  and warrants (treasury method when a strike is reported), in-the-money convertibles, and customer warrants and
  notes from `research/contracts/contracts.json` by issue date. Instruments not reported are listed, not guessed.
- **Structural breaks** (`engine/valuation/structural.py`): 8-K items [withheld] (acquisition or divestiture, read
  from the filing), 1.03, 5.01, 3.03/5.03 (splits only when a ratio is named), Forms 15 and 25, XBRL discontinued
  operations, business combinations, fresh-start items, share count jumps of 25% or more, and provider splits.
  Valuation percentiles use only the comparable window since the last break and need two years of it; the
  full-window figure is kept and marked not comparable. A break of unknown size is flagged, not decided.
  Broadwind: the tower plants were sold on 2025-09-08 (Manitowoc) and 2026-04-30 (Abilene, the exit from wind,
  about 65% of revenue per the recast 10-Q), and MCM was acquired on 2026-10-30, so its comparable history
  starts there and its percentile is unknown.
- **Licensing.** Tiingo's individual plans do not allow redistribution and this repo is public. Every value
  computed from a provider price is tagged licensed; `engine.ingestion.market_data.licensing.public_view` is
  the one function that decides what tracked files may hold (licensed values are dropped and marked "price
  data private"). `--private` on `engine.valuation.history` and `engine.scoring.score` writes the full version
  under `private/` (git-ignored), including a private copy of the page. Market caps read off quote sites or typed by a person
  belong in `private/research/market_data/quotes.csv` (read first; its rows are marked licensed); only rows of a public
  `research/market_data/quotes.csv` are not licensed. Tracked JSON files and the reports rendered from them are
  `licensing.public_copy` of their private twins, followed by the text freeze (`engine/ingestion/market_data/freeze.py`):
  a public data file holds only text that was public at commit e277a58, SEC identity fields, or a stub; the full text
  stays in the private twin. The rules are in the docstrings of `licensing.py` and `freeze.py`.
- **Tiingo** (`engine/ingestion/market_data/tiingo.py`): daily prices with split factors, daily fundamentals
  (market cap and EV, a cross-check only, flagged over [withheld]), as-reported statements and metadata. Statuses:
  ok, no_key, not_entitled, unknown_ticker, rate_limited, blocked. Raw replies are cached under `private/`. To
  enable it, save a network secret for `api.tiingo.com` (header `Authorization`, value `Token <key>`) in the
  cloud environment's settings, or set `TIINGO_TOKEN` locally.
- **Refresh cadence** (`python -m engine.valuation.refresh --sector datacenter [--private] [--dry-run]`): prices,
  market cap, EV and percentiles daily; shares, warrants and convertibles, relationships and commitments on new
  SEC filings (detected by accession number); revenue and earnings quarterly. State is kept per company.

## Setup

Python 3.10+, Node 18+ for the map build.

```bash
pip install -r requirements.txt
```

```bash
npm install
```

SEC asks automated clients for a contact address in the User-Agent on `www.sec.gov`. Put yours in a
file the scripts read (it is never written into the repo):

```bash
mkdir -p ~/.config/dc-supply-chain && echo 'you@example.com' > ~/.config/dc-supply-chain/sec_contact
```

or set `SEC_CONTACT` in the environment. The LLM stage uses `ANTHROPIC_API_KEY` or an
`ant auth login` profile; run it with `--dry-run` first to see the count and estimated cost.

Tests:

```bash
python -m unittest discover -s tests -t .
```

## Layout

```
engine/      ingestion (sec, permits, market_data, news), discovery, extraction,
             verification, valuation, orchestration
sectors/     datacenter (universe, permits, site, data), aviation, energy, water
database/    Postgres migrations and the JSON-to-table map
research/    hypotheses (manual research kept as test cases) and candidate leads
apps/        dashboard (phase 9; placeholder)
web/         Next.js site: the public supply-chain explorer
tests/
```
