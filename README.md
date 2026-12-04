# supply-chain-intel

Find overlooked small public suppliers by starting from an economic bottleneck and following the
money upstream through verified commercial relationships.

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
| 4 | Autonomous recursive research | not started |
| 5 | Financial screening and valuation | XBRL growth, cash runway, dilution, RPO; [withheld]-point research score; reverse valuation; market caps from a dated CSV until a price source is connected |
| 6 | News and bottleneck discovery | not started |
| 7 | Sector expansion | aviation starter universe; energy and water stubs |
| 8 | Historical backtesting | not started; research records are the first test cases |
| 9 | Dashboard | static datacenter page is the prototype |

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
| Research-priority score (moat, valuation, commitments, growth, health, capacity) | `engine.scoring.score` | `research/scores/<sector>.md`, `site/scores.json` |

Permit map: `sectors/datacenter/permits/fetch_echo.py`, `attribute_operators.py`, then
`node sectors/datacenter/site/build_map.mjs`.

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

### Research score

`engine.scoring.score` scores companies out of [withheld]: moat [withheld], valuation 20, committed demand 20, growth 15,
financial health and dilution 10, capacity 10. Moat and capacity are judgments in `research/scores/judgments.json`;
the rest are computed. A part with no input is left out of the denominator rather than scored zero.
`engine.valuation.reverse` works backward from a target return to the profit and revenue it requires.

### Size metrics are separate

`public_float` (10-K cover, non-affiliate value at Q2 end), `market_cap` (price x shares),
`enterprise_value` (market cap + debt - cash) and `adv_usd_30d` (liquidity) are stored side by side
with their own dates (`engine/valuation/metrics.py`). Without a price, market cap, EV and liquidity
stay empty; the float is never used in their place. Prices come from a provider in
`engine/ingestion/market_data` (today: a CSV at `research/market_data/quotes.csv`).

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
apps/        dashboard (phase 9)
tests/
```
