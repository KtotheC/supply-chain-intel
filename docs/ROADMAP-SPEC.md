# Development roadmap: specification

Date: 2026-12-12 (revised the same day for the pivot, and on 2026-12-14 to record the user's answers of 2026-12-12 and 2026-12-14)

This document specifies fifteen roadmap items, one first deliverable of data fixes (D1) and a 24-pillar evaluation system (v1.0) for the research engine and its Next.js site. On 2026-12-12 the user decided to pivot: research now starts from the user's quantitative ranking (next section). D1 and items 12-15 were added for it, items 3, 4, 5, 6, 7, 9 and 11 were rescoped, and items 2 and 10 and new pillars were deprioritized; everything specified before stays. It was assembled from per-item drafts and a critique, and checked against the repository where they disagreed. Everything here is research tooling: thresholds are hypotheses to test, not validated rules, and no output is investment advice. Where a fact about an outside service could not be checked from here it is marked "to confirm". Effort codes: S (days), M (1-2 weeks), L (several weeks).

Repository facts confirmed while assembling the first version (before Phase 0; the pivot facts below say what changed): `.gitignore` ignores `private/` (plus caches, `.env`, `*.key`, `node_modules/` and `web/.next/`) but not `research/market_data/`; `tests/test_public_files.py` has `EXEMPT = ("tests/", "web/", "research/scores/", "sectors/datacenter/site/scores.json", "research/market_data/")`, so `research/market_data/quotes.csv` is tracked and unscanned (the test reads only `.json` and `.md` files, so a `.csv` is never scanned even without the exemption); `backlog.CRITERIA` has `float_stale_days=456`, `stale_days=274`, growth 15% and cover 0.5x; no code in `engine/` reads `acceptanceDateTime`; `sectors/` holds `aviation, datacenter, energy, materials, water`.

Repository facts at the pivot (2026-12-12): Phase 0 moved the quote-site rows to `private/research/market_data/quotes.csv` and removed the `research/market_data/` exemption. `EXEMPT` is now `("tests/", "web/", "docs/", "research/scores/", "sectors/datacenter/site/scores.json")`, so this document is not scanned and is checked by hand for licensed values. Further Phase 0 leak fixes are in the working tree, not committed. `acceptanceDateTime` is present in `data.sec.gov` submissions JSON and is UTC (checked on three cached filings); no engine code reads it yet. `private/` holds 119 files and exists only in this cloud container: it was never committed and, at the pivot, nothing backed it up (a downloadable backup has gone to the user after each change since 2026-12-12; Decision 30). No Tiingo key is configured: `api.tiingo.com` is refused by the proxy. There are about 880 test functions in `tests/*.py` at the time of writing, counting uncommitted files; the number is still changing while the Phase 0 fixes are open.

## Pivot: research starts from the ranking

Date: 2026-12-12. The user's decision, in their words: "we need to pivot". Their proposal: turn Supply Chain Intel into the investment research and portfolio selection engine, keep everything already built, and change where research starts.

Until now research started from an industry bottleneck: map the supply chain, then look for listed companies in it. From now on it also starts from the companies the user's quantitative strategy ranks highest, and works backward from each one into its customers, competitors, filings, backlog and risks. Portfolio123 does the quantitative screening and the backtests of the ranking. This engine investigates what might happen next to the companies it ranks. Research output, not investment advice.

### Architecture

The user's flowchart, unchanged:

```mermaid
flowchart TD
    A[US Stock Market] --> B[Stock Analysis / Portfolio123]
    B --> C[Value + Momentum Ranking]
    C --> D[Top 30 Companies]
    D --> E[Supply Chain Intel]
    E --> F[Customer Demand]
    E --> G[Competitor Intelligence]
    E --> H[SEC Filing Changes]
    E --> I[Backlog and Capacity]
    E --> J[Hidden Risks]
    F --> K[Investment Research]
    G --> K
    H --> K
    I --> K
    J --> K
    K --> L[Top 5–10 Paper Portfolio]
    L --> M[Performance Attribution]
    M --> C
```

Where each box lives in this document:

| Box | Spec item | Public or private |
|---|---|---|
| B, C: screener and ranking | The user's own Stock Analysis saved screen and Portfolio123 ranking system; item 12 imports dated snapshots | Private (licensed) |
| D: top 30 | Item 13, the research queue | Private (membership comes from licensed ranks) |
| E: Supply Chain Intel | This engine: everything already built | Public where filing-based |
| F: customer demand | Item 11 | Public filing facts from rank-independent runs on a fixed schedule; queue-driven runs private (membership rule) |
| G: competitor intelligence | Item 14 | As F |
| H: SEC filing changes | Item 5 | As F |
| I: backlog and capacity | Item 6 | As F |
| J: hidden risks | Item 15 (shared risks) and the record's contradicting-evidence section (item 13) | As F; the book-level matrix is private |
| K: investment research | Item 13, the research record (five questions) | Mixed |
| L: paper portfolio | Item 9, books A, B and C plus the benchmark | Private |
| M: attribution | Item 9 attribution and item 4's per-signal study | Private results, public method |

The arrow from M back to C is feedback as suggestions only. The user owns the ranking; the engine never edits it.

### Two discovery methods and their intersection

Both stay alive. Each runs without the other's output, so each can be judged on its own.
- **Quantitative discovery** finds financially attractive companies whose businesses are already improving: the user's value + momentum ranking. Licensed and private.
- **Supply-chain discovery** finds companies whose businesses may improve before it shows in the financial statements: chains, parts, backlog screen v0, deep dives, candidates. Filing-based and public. It is kept intact as the supply-chain explorer.
- Supply-chain discovery keeps finding companies of its own while new chains are paused (Deprioritized for now):
  - screen v0 is rebuilt for a chain supplier when item 5 logs a new periodic filing for it, so a company can newly pass;
  - item 6's public backlog series covers every backlog record and chain supplier on a fixed schedule;
  - in Build order phase 4, item 3's `anchor suppliers` runs once at depth 1, without `promote`, on the pre-pivot anchors KLA and Teledyne.

**The intersection** is a company that surfaces independently through both: ranked in the latest snapshot, and found by supply-chain discovery on its own. One closed list decides what counts, used here, in Shared foundations, in item 12's `engine/screener/overlap.py` and in the glossary:
- **Counts:** a chain maker (chain files and parts datasets), a backlog record (screen v0 pass, watch or fail), a deep dive or an evaluated candidate, whose `discovered_via` is `chain`, `backlog`, `candidate` or `anchor`. `anchor` counts only for the pre-pivot anchors (KLA, Teledyne) and for anchors that are themselves chain makers found by the chains.
- **Does not count:** `discovered_via: queue` (researched only because it was ranked) or `queue_neighbour` (found while researching a queue company: a queue anchor's suppliers, or customers, competitors and peers added by items 3, 11, 14 and 15). An anchor's finds inherit the anchor's own `discovered_via`, so a supplier found from a queue anchor is `queue_neighbour`. Otherwise researching the queue would manufacture intersections.
- Every supply-chain record gains `discovered_via` and `first_seen`. `intersection_strict` also requires the supply-chain `first_seen` to be earlier than the company's first appearance in a snapshot. Both definitions are reported.
- It is one private field, `intersection`, computed by item 12 and joined by CIK.
- Whether it adds anything is a hypothesis. Item 9's attribution and item 4's per-signal study test it like any other signal.

**What the next few months can test.** The user wants the intersection to be the focus for the next few months. The user's own check found 16 ranked companies in the backlog database and none in the top 50, so research that starts only from the top 30 would never reach it. The plan for those months:
- **An intersection lane in the research queue (item 13).** Every ranked company with `intersection` true, whatever its rank, gets a full five-question record and is in item 5's private priority set.
- **A dated intersection tracker (item 12; private).** The intersection is frozen at every snapshot: count, members, entries and exits. Forward returns can then be scored later from end-of-day history, once prices exist.
- **Per company:** whether the filings bear out what supply-chain discovery expected, as evidence for and against in the record.
- **Not possible within months:** a statistical answer. Some 16 names (more once chain makers are matched) held for a few months cannot separate an edge from noise. The first return comparison (intersection against the rest of the ranked list, in item 4's per-signal study) needs prices. A retrospective version is limited by hindsight in the chain research (`known_from`).

### Coverage today and the user's overlap check

Coverage, checked against the repository on 2026-12-12 (the user's figures match):

| Existing capability | Coverage |
|---|---|
| Supply chains mapped | 7 |
| Parts and materials | 1,561 |
| Named manufacturer rows | 4,642 |
| Unique listing tickers among makers | 943 (unique listing symbols; 278 maker CIKs hold an SEC-listed ticker, matched by CIK) |
| Companies evaluated for backlog | 183 |
| Backlog screen v0 passes | 12 |

Two labels are corrected from the user's table, because the site tile counts rows and symbols, not companies. "Named manufacturers" is 4,642 maker rows: one company can make several parts. "Manufacturers with tickers" is 943 unique listing symbols, foreign ones included. A count of US listings must match by CIK: matching bare symbols against SEC's ticker table counts foreign listings whose symbol happens to be a US ticker (the APAM error class D1 fixes).

The user cross-checked the backlog database against their saved Stock Analysis ranking (671 companies in the screen, 401 of them ranked). These figures are **user-reported**: the file is on the user's PC and could not be re-run here.

| Overlap with the ranking | Companies |
|---|---|
| Top 10 | 0 |
| Top 30 | 0 |
| Top 50 | 0 |
| All 401 ranked | 16 |
| Ranked and passing the backlog screen | 2 of the 12 passes (not named here) |

- They stay labelled user-reported until item 12's overlap report reproduces them from the imported file.
- That is a private acceptance test of item 12: the import must give 0, 0, 0, 16 and 2, with the two companies at the rank positions the user reported.
- Which companies are ranked, and at what positions, is licensed (the membership rule). The two names and their rank positions are not written in tracked files. They go now into a private acceptance fixture, `private/screener/acceptance/user-overlap-2026-12.json` (Build order, Phase 0), so they are not lost before item 12 exists. Until that file is written, the user's message is the only record.
- These counts (671, 401, 0, 0, 0, 16 and 2) are aggregate counts with no names, ranks or values. They are public only under the aggregate-count exception (Licensing). Whether the providers' terms allow it is one of the clauses Decision 39 checks; if they do not, these counts are removed.

Reading: research coverage does not follow the ranked opportunities. One cause is in the code. Backlog extraction runs only for confirmed suppliers of mapped parts (`backlog.confirmed_suppliers()`), so a ranked company outside the seven chains is never examined. Item 6 removes that coupling.

### What the research is focused on

The user's hypothetical example (not a real company), with the module that would produce each line:

| Information discovered | Signal (user) | Module | Evidence class |
|---|---|---|---|
| Major customer increases equipment spending | Positive | Item 11 customer signals | `verified` figure; reading `hypothesis` |
| Competitor reports accelerating orders | Positive | Item 14 peer signals | `verified` figure; reading `hypothesis` |
| Supplier backlog grows 45% | Positive | Item 6 backlog series | `calculated` from `verified` |
| Supplier expands manufacturing capacity | Positive | Item 6 capacity facts | `verified`, or `management_projection` for plans |
| Gross margins improve | Positive | `fundamentals.py` | `calculated` |
| Analysts expect only 8% revenue growth | Potential expectations gap | Item 7 | `source_kind: consensus`, private |
| Stock trades at 11x forward earnings | Potential opportunity | Items 1 and 7 | `calculated` from licensed data, private |

The question the research serves: is the market underestimating future earnings? The engine answers it as a dated record of evidence for and against (item 13), never as a recommendation.

### New priority order

The user's order, mapped to this document. Existing items are rescoped where they fit; new items are added where nothing fits.

| Pri | Feature | Purpose (user) | Spec item | What changes |
|---|---|---|---|---|
| 1 | Screener import | Automatically ingest and preserve our rankings | **New item 12** | The user exports by hand (automated downloads are outside the providers' terms, to confirm; a deliberate departure, below); import, identity check, snapshot, diff, overlap and the intersection tracker are automatic |
| 2 | Historical data storage | Preserve exactly what we knew on each date | **Item 4, rescoped** | Its first deliverable becomes the point-in-time store (write-once snapshots, manifest, `knowable_at`, durable private storage); the backtest follows later |
| 3 | Paper portfolio | Track whether our decisions actually work | **Item 9, rescoped** | Books A, B and C plus the benchmark (experiment exp-v1) replace `sys-v1`, which is deferred (Decision 36); the mechanical books A and C are recorded from the first snapshot, book B once exp-v1 is approved (Decision 38); marks wait for prices |
| 4 | Daily SEC monitoring | Detect material changes immediately | **Item 5, rescoped** | The watchlist starts from the ranked names and their neighbours, watched privately and daily (Decision 41): the top 10 and their customers, competitors and suppliers get private document reads and alerts first, then the rest of the top 30, the intersection lane and the book holdings; intraday polling is not in the initial scope; the public log keeps a rank-independent priority list |
| 5 | Customer intelligence | Verify demand independently | **Item 11, rescoped** | Scope moves from the 12 screen passes to the research queue (run privately; the 12 passes stay the public set); adds a supplier-to-customer links table; its verdicts are the main input to book B's research levels, so it runs in Build order phase 2 |
| 6 | Competitor intelligence | Identify industry acceleration or deterioration | **New item 14** | Peer sets and peer signals |
| 7 | Earnings expectations | Estimate whether consensus is too optimistic or pessimistic | **Item 7, rescoped** | The expectations gap per queue company; consensus snapshots first from screener exports |
| 8 | Backlog conversion | Determine when orders become revenue and cash | **Item 6, rescoped** | Conversion to revenue and cash first, capacity and the factory model later; any company, not only chain suppliers |
| 9 | Shared risk detection | Identify companies exposed to the same economic risks | **New item 15** | Exposure lists and pairwise overlaps for the queue and the books |
| 10 | Performance attribution | Discover which research signals generate value | **Item 9 attribution and item 4, rescoped** | B against A decision by decision; forward excess return per signal |
| (all) | Research record and research queue | The five questions per company; the top 30 awaiting investigation | **New item 13** | Not a numbered feature in the user's list, but the dashboard and the five questions need it |
| (first) | Data fixes | APAM and PKE, found by the user | **D1** | Listing identity and one share-dilution definition, before anything keys on tickers |
| (prerequisite) | Prices | Marks and returns | **Item 1** | An enabler for priorities 3 and 10; its no-key MVP and typed consensus store come first (Build order phase 1); price runs wait for the Tiingo key |

The Build order follows data dependencies, so in places it differs from the priority numbers. Item 6's backlog series, for example, is built before items 7 and 14, because they read it. Item 11 runs earlier (Build order phase 2), because book B's research levels come from it.

### Deliberate departures from the user's proposal

Each is for the user to accept or overrule; the default applies if not answered.
- **Screener import is manual export plus automatic import,** not an automatic download: the providers' terms appear to forbid bots and scripts (to confirm; Decision 39).
- **Daily SEC monitoring is a daily digest,** within 24 hours of acceptance, not "immediately". The user accepted this (Decision 41, 2026-12-12): daily monitoring initially, starting with the top 10 and their customers, competitors and suppliers, in the private log. Intraday polling of SEC's current-events feed is not part of the initial scope (item 5 phase 6, later).
- **The public website keeps `/` as the supply-chain explorer.** The dashboard is the primary view only on the local private build, because most of its pages hold licensed data and the public site has no access control (Decision 33; the user keeps the investment dashboard private initially). The public site gains only the public parts: filing events at `/signals` and public company pages. This departs from "change the website".
- **Public pages do not use the five-question wording.** "Why is this company attractive today?" and "What would cause us to exit?" read as recommendations on a public site, so the public part of a company page uses neutral headings (item 13), and the five questions appear only on private pages.
- **The coverage labels are corrected** (Coverage today, above).
- **The experiment's counted period starts only when item 11 can give research levels** (item 9, P6). Rebalances before that are recorded as a labelled pilot, because until then B equals A by construction.
- **The automatic exit triggers and swap rules differ from the user's brief** (the user, 2026-12-12). The differences are listed before exp-v1 is frozen (item 9, Differences from the user's brief; Decision 38), and a mechanical baseline (books A and C) is always kept.
- **The intersection gets an intersection lane and a dated tracker,** but no statistical answer within months (Two discovery methods, above).

### Deprioritized for now

"Deprioritized" means:
- no new work is scheduled;
- existing code stays in the repository and keeps its tests, and the suite stays green;
- the specification is kept unchanged, so work can resume later;
- a deprioritized module is still fixed when a data fix (such as D1) or a failing test needs it.

What is deprioritized:
- **Expanding industry maps:** item 10 and any new chain. The seven existing chains stay and are maintained (D1 corrects their maker listings).
- **Reverse DCF:** item 2. `reverse.py` and `scenarios.py` stay; `dcf.py` and `reverse_dcf.py` are not built. O7 and O8 stay NA, so no company ranks on the pillars (already the case, Decision 10). For now item 7's expectations gap answers "what does the market already expect".
- **Adding pillars:** none. Pillars v1.0 stays frozen (commit `0a73602`, hash test) and is shown as an eye-test column on queue and company pages. No v1.1 work starts. Built, with tests: `config`, `compare`, `aggregate`, `financial`, `supply`, `opportunity`, `model`. A runner for the existing pillars (`annual`, `run`) is built only when item 13 needs the eye-test column (item 13 phase 3); `render` waits.
- **`sys-v1`:** deferred to reduce scope (Decision 36, answered by the user on 2026-12-12). Its definition in item 9 stays; no shadow record, ledger or marks are built.
- Lower priority as a consequence: item 3 (anchors become queue companies; the KLA and Teledyne runs shrink to one depth-1 run each without `promote`, so supply-chain discovery keeps finding companies of its own; the small-float universe pauses) and item 8 (not in the user's list; it may feed Signals through item 5 later).

### The research record: five questions

Every company found by either discovery method gets a record (item 13): a private stub for every company in a screener snapshot, ranked or not, and a public stub for every company with a CIK in the public engine, built on a fixed schedule whatever the ranking says. Full research goes to the research queue (the top 30, the books' holdings and the intersection lane; private) and to the 12 screen v0 passes (public). The rest keep a stub (identity, listing status, what the engine already knows; the intersection flag only in the private twin) until they enter one of those groups. A record is never deleted when its company leaves the queue.

"Continually updated" means these refresh triggers (item 13): a new snapshot rebuilds the queue and the private stubs; an item 5 event for a CIK with a record rebuilds the sections it affects; queue and holdings records are rebuilt at least weekly; the public stubs and modules are rebuilt on their own fixed schedule; a record not rebuilt for 90 days is `stale`.

| Question (user) | Answered by | Evidence classes | Public or private |
|---|---|---|---|
| 1. Why is this company attractive today? | Rank and factor columns (item 12); intersection flag; filing evidence that the business is improving (items 5, 6) | Rank: `source_kind: market_data`. Filings: `verified`, `calculated` | Rank, factors and "why selected" private; filing evidence public as "Filing evidence of business change" (membership rule) |
| 2. What could change its earnings over the next 3-18 months? | Backlog conversion and capacity (item 6), customers (item 11), competitors (item 14), filing events (item 5), guidance | `verified`, `calculated`, `management_projection`; readings `hypothesis` | Public under the membership rule |
| 3. What does the market already expect? | Consensus and the expectations gap (item 7); valuation multiples (item 1); reverse DCF deferred (item 2) | `source_kind: consensus` or `market_data`; the gap is `hypothesis` | Private |
| 4. What evidence contradicts our thesis? | A mandatory section: item 11 contradictions, item 14 deterioration, item 5 risk filings, item 15 shared exposures, D1 identity conflicts, reviewer notes | As found; readings `hypothesis` | Public as "Evidence against" (membership rule) |
| 5. What would cause us to exit? | Explicit exit triggers: item 9 kill criteria plus record-specific rules | Rules `hypothesis`; the evidence that fires one is `verified` | Rules public as "Monitoring rules" (membership rule); holdings private |

The five-question wording is used only on private pages. Public pages use the neutral headings in the last column, never words such as attractive, buy, exit, opportunity or thesis (a public-scan test checks public company files, item 13), and every public page carries "Research output, not investment advice".

Rules for every record:
- Every row carries `knowable_at` (when the fact became public: SEC acceptance time, an exchange's publication time, or a snapshot's `captured_at`) and `as_of`. A row without `knowable_at` is treated conservatively as NA `NOT_KNOWN_YET` and is never used in a decision.
- The contradicting-evidence section is mandatory. It is never left out. When nothing is found it says so and lists the checks that were run. A record without it is `incomplete`: under book B's rule R1 it can never be +1, so it is level 0 unless a -1 condition holds (item 9, P4).
- Exit triggers are explicit, testable rules, each with an input, a threshold and a source, and each `armed` or `fired` (with date and accession). In book B a fired default trigger sets level -1 (item 9, P4); in books A and C triggers are information only.
- Records are append-only and hashed. A decision references the exact version it used, and later edits never change a past decision.

### The experiment: does the research help?

This is the most important part of the pivot. The full pre-registered protocol (exp-v1) is in item 9. The user has not approved it yet (Decision 38): the differences from the user's brief come first, and the mechanical books A and C are kept as the baseline and recorded from the first snapshot. The essentials:

| Book | Selection method (user) | Rule as specified |
|---|---|---|
| A | Mechanical top 5 | Ranks 1-5 of the snapshot, equal weight (20% each) |
| B | Top 5 with supply-chain research influencing selection from the top 10 | A, with at most one name replaced per rebalance by one name from ranks 6-10 under rule R1 |
| C | Mechanical top 10 | Ranks 1-10, equal weight (10% each) |
| Benchmark | Russell 2000 | IWM total return from the same price source, because the index data is FTSE Russell licensed (to confirm; Decision 35) |

- **B's one replacement (rule R1).** Each name gets a research level from independently confirmed customer demand and contradictory evidence: +1 when an item 11 verdict is `confirmed downstream`, none is contradicted and the record is complete; -1 when a verdict is `contradicted`, the company has an open reviewer-confirmed conflict note, or a default exit trigger (item 13) has fired; 0 otherwise. Missing information stays unknown (level 0): it is never a pass or a fail and never imputed. B swaps the lowest-level name in ranks 1-5 for the highest-level name in ranks 6-10, only when the incoming level is strictly higher. So an unresearched name (0) can replace a contradicted one (-1), but two names at the same level never swap. B is always A plus or minus one name, so the portfolio size stays constant.
- **Consistency.** All books are built from the same snapshot, on the same dates, with the same allocation, fills, costs and corporate-action rules (item 9, trading assumptions).
- **Pre-registration.** Hypotheses, rules, costs, stopping rules and the sha256 of every file that defines a level (`demand_v1.json`, the conflict-note schema, the exit-trigger rules) are frozen in a private `params.json` before exp-v1's first decision. Every rebalance decision is frozen, and its hash pushed to GitHub, before the fill session opens; fills are at that session's open, as in the user's earlier backtests (Decision 32). The counted experiment starts at the first rebalance after item 11 can give levels for the top 10; earlier rebalances are a labelled pilot.
- **Attribution.** B against A, decision by decision, shows what the research adds. C against A shows the ranking's own slope between ranks 1-5 and 6-10. B against a matched placebo (same periods and same outgoing name as B, incoming name drawn at random) shows whether research beats chance.
- **Power, honestly.** Detecting a 1-2% edge per swap from B against A needs roughly 500 to 2,000 swap decisions: decades at one swap a month. After three years the smallest detectable edge is about 7.4% per swap-month, several times a plausible one. So B against A is reported descriptively, with confidence intervals; as a formal test it comes second, after the shadow ranking, and no efficacy claim is made before 36 months.
- **A higher-power complement.** A shadow ranking scores the research level of the whole top 30, frozen before prices are known. It is about 10-12 times faster than B against A, and still needs about 5 years at a 2% edge with every name researched. The only route to an answer within months is a retrospective point-in-time test (item 4), once history and prices exist; on the price window item 4 can secure (2018-2022 once the AI-infrastructure episode is excluded) it can detect only an edge of about 2% or more.
- **Stop or change.** In the user's words: "If our research consistently underperforms the mechanical strategy, we need to know that too."
  - Every annual look sends the user a consistency report, whatever the significance: cumulative net B-A with its confidence interval, the share of rolling 12-month windows with B below A, and the median per-decision difference between the incoming and outgoing names.
  - A harm rule stops B for review when net B-A, or the shadow ranking, crosses a boundary set by simulation so that false stops stay under 10% (about t <= -2.4). It can fire before 36 months; it is a stop for review, not an efficacy claim.
  - A coverage-futility rule changes the research process when too few names have a level.
  - Any rule change starts a new version, and the old one keeps running in shadow.
- **Not a track record.** A paper record is not a record of real trading, and none of this is investment advice.

### Website plan

Keep the supply-chain explorer as it is. Add an investment research dashboard. On the public Vercel site `/` stays the supply-chain explorer; the dashboard is the primary view only on the local private build, until Decision 33 changes. This departs from the user's "change the website" (Deliberate departures, above): the public site gains only the public parts (filing events at `/signals`, public company pages), because the other dashboard pages hold licensed data and the public site has no access control. Each page is marked public (filing-based; may deploy to the public Vercel site) or private (licensed rankings, prices, consensus, portfolio returns), with the item phase that builds it.

| Page (user) | Function (user) | Public or private | Data, route and owner |
|---|---|---|---|
| Rankings | Quantitative rankings and historical changes | Private | Item 12 snapshots, diffs, entries and exits, the intersection flag and tracker; `/research/rankings`; item 12 phase 3 |
| Research queue | Top 30 companies awaiting investigation | Private (membership and order) | Item 13 queue (top 30, holdings, intersection lane): research status per module, eye-test grid, what to fetch next; `/research/queue`; item 13 phase 2 |
| Signals | New filings, contracts, orders and customer developments | Public, with a private overlay | Item 5 events with `accepted_at`, contracts, item 11 signals, item 14 industry strip; public heading "Filing events"; the overlay adds price reaction, rank-based priority and, once polled (item 5 phase 6; Decision 41), intraday events; `/signals`; item 5 phase 2 |
| Company intelligence | Complete investment thesis and contradictory evidence | Mixed | Item 13 record: public filing-based sections under neutral headings and a private twin with the five questions (rank, consensus, valuation, expectations gap, why selected); `/companies/[cik]`; item 13 phase 3 |
| Supply chains | Existing mapping functionality | Public | Existing `/`, `/chains/[chain]`, `/chains/[chain]/[node]`, `/connections`, `/parts`, `/companies`, `/candidates`, `/backlog`; a private overlay marks queue companies |
| Portfolio | Paper positions and investment theses | Private | Item 9 books, decisions with evidence references, theses, item 15's shared-risk matrix; `/portfolio`; item 9 phase 3. Public: generic book rules, the head line, method |
| Backtesting | Historical strategy comparisons | Private results, public method | Portfolio123 backtests (an import of licensed exports) and item 4's internal backtest; `/backtests`; item 4 phase 6. Public: method, `backtest_params.json`, `episodes.json`, the filing-only signal ledger (Decision 16) |
| Performance | Which signals and decisions worked | Private | Item 9 attribution and item 4's per-signal study; `/performance`; item 9 phase 3. Public: the method page only |

The dashboard home (`/research`, linking the eight pages) and its navigation are item 13 phase 3.

How private pages are served:
- Never on the public Vercel deployment. The production site has password protection off (Vercel project settings, read 2026-12-12). The providers' terms (Tiingo "Internal Use Only", the screener terms) would not allow it anyway.
- As the user answered (Decision 33): run the Next.js site locally where `private/` exists. `web/lib/data.ts` already merges private twins (`readJson`), and `getMomentum()` already reads `private/` only and returns null when it is absent. Private pages follow that pattern and show "private data not present" on the public build.
- Read-only private summaries can also be private claude.ai artifacts, like the existing private backlog artifact. Until the providers' terms are checked on whether licensed values may be hosted there (Decision 39, per clause), new artifacts hold counts and statuses only, never a raw rank, price, cap or consensus value.
- `web/next.config.ts` `DATA` never lists `private/` or a screener path; a test checks this.
- Every public page carries "Research output, not investment advice".

### Data issues found by the user

Both were real. Fixing them is the first deliverable (D1, after Shared foundations).
- **APAM.** Our backlog report shows Universal Stainless (CIK 931584) as "APAM". On a US exchange APAM is Artisan Partners Asset Management (CIK 1517302, NYSE), as SEC's ticker table shows. On Euronext Amsterdam it is Aperam, which bought Universal Stainless in January 2025. Root cause: a research agent stored the parent's foreign symbol on the subsidiary's maker record, and `backlog.confirmed_suppliers()` copied it without checking SEC's ticker table for the CIK. A sweep found the same class of error elsewhere: 12 of 183 backlog companies carry a ticker their CIK does not own.
- **PKE.** Our 11% is a correct +10.68% on point-in-time cover-page shares outstanding (October 2025 to October 2026, after an at-the-market share sale). Other bases on the same SEC data give different figures (D1 lists six, from -0.36% to +10.68%), because most of the issuance was recent. The user reported a different figure from another source; it is not reproduced here, and which basis it uses is to confirm privately. Under screen v0 the dilution flag is informational (`backlog.screen()` lists it among the reasons, not among the misses), so PKE stays a pass on either basis: the basis flips the flag, not eligibility. The user answered on 2026-12-12 (Decision 40): "our dilution rule" is a rule in their own Stock Analysis screen, separate from screen v0's flag, and its threshold stays private. Both outcomes are shown, that rule's privately and screen v0's flag publicly, and the original source snapshot behind the user-reported figure is preserved privately, unchanged. D1 adopts one definition (Shared foundations, share dilution).

### Licensing: screener data and prices

- **Screener exports** (Stock Analysis, Portfolio123) are licensed. The raw files, the snapshots, the ranks, scores, factor columns, prices, caps and estimates in them, and anything computed from them (rank history, rank changes, membership, queue order, the intersection flag, book holdings) stay in `private/`.
  - Stock Analysis terms, as indexed by a search engine and not read on the site (to confirm): personal, manual use through the browser or app; no bots, scripts or scrapers; no republishing in full; no competing database or product; no AI or machine-learning training. The Pro plan allows one download a day (to confirm). So exports are made by hand, kept privately and processed locally.
  - Whether keeping dated snapshots and analysing them with an LLM (not training one) fits personal use is to confirm with Stock Analysis (Decision 39).
  - Portfolio123, from its FAQ and forum posts via search (to confirm): without a vendor data licence, a download carries data for only the first 500 tickers when the as-of date is within 9 days, and only the first 5 columns when it is 10 or more days back; downloads have a 100-column limit; ranks can be downloaded without a licence; redistribution and research products such as websites need a licence. So snapshots are captured on the day, and the public site shows filing-derived research only.
- **Prices.** The user reports Tiingo's licence as "Internal Use Only". The key is still not configured: `api.tiingo.com` is refused by the proxy. Prices, marks, returns, benchmark series and anything computed from them are private. Russell 2000 index levels are FTSE Russell licensed (to confirm); the IWM series from the price provider is private too. The user's Decision 1 answer limits Tiingo to "the companies we track". Pricing the screener's whole eligible universe for an equal-weight benchmark widens that, and may exceed the free plan's symbol limit (to confirm), so that benchmark is not added: the user chose IWM total return (Decision 35).
- **Consensus**, from any source, is licensed and private (item 1's store).
- **Public:** SEC-derived facts; the CIK-ticker identity map built from SEC's whole ticker list (so it reveals no membership); head lines holding dates and hashes only (and row counts once the providers' terms allow public counts; Decision 39); method pages and rules.
- **Aggregate counts (proposed exception; Decision 39).** Counts with no names, ranks or values would be public if the providers' terms allow: the screen's size and number ranked, the user-reported overlap counts, head and manifest row counts, and exp-v1's counts of rebalances, swaps, deviations and coverage share. Publishing new counts waits for that clause (Decision 39); the counts already in this document stay unless the terms rule them out. Everything else computed from a screener export stays private.
- **Membership rule.** Which companies are ranked or queued is private, and no public output may depend on it, by its content, its existence or its timing.
  - Public modules run on a rank-independent public universe (every company with a CIK in the public engine) on a fixed schedule.
  - Anything started by queue membership, the intersection lane or a book holding is written to `private/` first, whatever `discovered_via` says, even for a company that is already public. It is published only in a batch whose company set is defined without the ranking, never on its own.
  - A test checks that the set and timestamps of public files are the same with and without a snapshot present (Shared foundations; Decision 37).
- **Guards extend to screener files** (Shared foundations, Public/private split): spreadsheet extensions and screener paths blocked in tracked files; CSV headers normalised before the licensed-column check; a licensed key list for screener fields; `next.config.ts` checked.
- This document sits under `docs/`, which `tests/test_public_files.py` does not scan, so it is checked by hand, with a docs guard planned (Shared foundations). It holds no licensed value.

### Research basis

The user cites Cohen and Frazzini (2008). Checked on 2026-12-12 against bibliographic records and abstracts. The full texts could not be read: aqr.com and the authors' pages are not reachable from this session.
- Confirmed: Cohen, L. and Frazzini, A., "Economic Links and Predictable Returns", Journal of Finance 63(4), August 2008, pp. 1977-2011, DOI 10.1111/j.1540-6261.2008.01379.x.
- Confirmed (abstract): investors have limited attention, so prices are slow to reflect news about economically linked firms, and returns become predictable across those firms.
- Confirmed (working paper): the links are the principal customers that suppliers must disclose under SFAS 131 (now ASC 280), that is, customers with at least 10% of sales.
- Confirmed (abstract): a long/short "customer momentum" strategy earns monthly alphas of over 150 basis points. Per the working paper it is long suppliers whose customers had the best returns last month and short those whose customers had the worst.
- To confirm against the published tables: that the result survives controls for own-firm and industry momentum and the three-factor model (the user's "even after controlling for momentum and other factors"); the raw return and its t-statistics; the sample window; the number of pairs; and the paper's own wording on slow incorporation of customer news into supplier prices.

Later work (records and abstracts confirmed; details to confirm):
- Out of sample and after publication, anomaly returns fall on average by about 26% and 58% (McLean and Pontiff 2016, Journal of Finance 71(1)).
- A replication finds customer momentum smaller and no longer significant after its discovery (Pinchuk, arXiv 2301.11394; a working paper, not peer reviewed).
- Controlling for momentum among stocks with shared analyst coverage leaves customer momentum insignificant (Ali and Hirshleifer 2020, Journal of Financial Economics 136(3)).
- Predictability across linked firms fits shared momentum at least as well as slow information (Burt and Hrdlicka 2021, JFQA 56(8)).
- Supplier and customer industries predict each other's returns, less so with more analyst coverage (Menzly and Ozbas 2010, Journal of Finance 65(4)).

What this means here:
- The papers support the mechanism: information spreads slowly along disclosed customer links, more so in low-attention small caps.
- They do not test our signal. Item 11's verdict comes from customers' filed capex and machine counts and lags by a quarter or more; Cohen and Frazzini trade on the customer's stock return last month. Their 150 bp is not our prior. The prior edge is small, and smaller still inside a ranking that already contains momentum.
- It is worth testing independently, as the user says. Item 11 adds a links table (supplier, 10% customer, share of revenue, accession, `knowable_at`; public from rank-independent runs, private from queue-driven ones), the filing equivalent of the Compustat customer-segment data the paper used. Item 4 runs the price-based test privately, with a Cohen-Frazzini-style customer-return signal as a shadow beside our filing-based verdict, to see whether the verdict adds anything beyond the classic signal.

### What else this changes in this document
- Summary table and Build order: rewritten for the pivot.
- Shared foundations: one share-dilution definition, ticker and listing identity, the intersection, ADV, `knowable_at`, the SEC User-Agent rule, the membership rule, screener guards and the planned docs guard, the point-in-time store and its head lines.
- D1 (new, the first deliverable) and items 12-15 (new).
- Items 3, 4, 5, 6, 7, 9 and 11 carry a "Pivot" note and rescoped text; items 2 and 10 are marked deprioritized; items 1 and 8 and the pillar section carry a note.
- Decisions 30-41 (new); Decisions 1, 3, 20, 21, 22, 24, 26 and 27 carry pivot notes.
- Deliberate departures from the user's proposal are listed in their own subsection above, for the user to accept.
- Risks: new risks for the experiment, licensing, storage and identity.
- The user's development brief (`Supply-Chain-Pivot.md`) is on the user's Windows PC and is not in this container yet. The user says this document's automatic exit triggers and swap rules differ from it (2026-12-12); item 9 lists those differences before exp-v1 is frozen (Decision 38). Other differences are reconciled when it is read.

## Summary table

"Pivot priority" is the user's order of 2026-12-12 (Pivot section). Items keep their numbers; D1 and items 12-15 are new.

| Item | Feature | Pivot priority | Importance | Depends on | First deliverable | Effort |
|---|---|---|---|---|---|---|
| D1 | Listing identity and share-dilution fixes | First deliverable (issues the user found) | Critical | The other workflow's Phase 0 leak fixes committed | SEC identity helper, delisting gate, one dilution definition, data fixes and rebuilds | M |
| 1 | Reliable price and valuation integration | Prerequisite for 3 and 10 | Critical (enabler) | Shared foundations; the Tiingo key (user action; not configured) for price runs only | No-key MVP: valuation snapshot on SEC data plus typed quotes, the `div` column, the typed consensus store; then, with the key, the delisted-ticker pilot and the IWM benchmark with dividends | M (MVP), L (consensus feed) |
| 2 | Reverse DCF valuation | Deprioritized | Deferred | 1; pillar config | None scheduled | M + M |
| 3 | Cross-industry supplier discovery | Rescoped: anchors are queue companies | Later | 12, 13 | `anchor suppliers` and `reverse` on a queue company (results private, `queue_neighbour`); queue companies placed in the chains by CIK; one depth-1 run each on KLA and Teledyne | M |
| 4 | Point-in-time history store and backtesting | 2 (store); 10 (per-signal study) | Critical | Store: Decision 30. Backtest: 1 (prices incl. delisted), 5, 6, pillar `known_from` | Write-once store with hash-chained manifest, public heads, as-of readers, SEC vintages | M (store), then M, L |
| 5 | Automated daily SEC filing monitoring | 4 | High | D1; 12 and 13 for the watchlist | Event log with acceptance time; ranked names and queue neighbours watched privately, daily; private reads and alerts first for the top 10 and their counterparties, then the rest of the top 30, the intersection lane and the holdings (Decision 41) | M |
| 6 | Backlog conversion, capacity and utilization | 8 | High | 5, fundamentals additions | Append-only backlog series and conversion-to-cash measures: public on a fixed schedule for the 12 passes and the backlog records, private for the queue; factory model later | M, M, L |
| 7 | Earnings expectations gap and surprise prediction | 7 | High | 6 (series), 1 (consensus store), 12 (consensus columns) | Expectations-gap view per queue company; guidance and naive-baseline forecast with walk-forward evaluation | M |
| 8 | Insider purchasing and ownership changes | Not in the user's list | Later | 5 | Form 4 parser and code-P cluster signal | M |
| 9 | Paper portfolios (books A, B and C) and attribution | 3 (books); 10 (attribution) | Critical | 12, 13, 4 (store), D1; 11 steps 1-3 (levels; the counted period starts when they exist); 1 for marks | The mechanical books A (five stocks) and C (ten stocks) from the first imported snapshot, frozen and heads pushed before the next open, reproducible without prices; once exp-v1 is approved (Decision 38), the private `params.json` with the level-defining hashes pinned, and book B, R1, placebo P and S30 levels at every rebalance snapshot; marks once prices exist | S, M, M, M |
| 10 | Additional industries | Deprioritized | Deferred | 3, stable sector contract | None scheduled | S-M |
| 11 | Customer intelligence: customer demand check | 5 | High | 13 (queue); 5 for 6-K detection and acceptance times; foreign hosts (Decision 29); 6 only for some risk flags (NA until it lands) | `demand_v1.json` frozen; supplier risk flags, customer map and readings for the top 10, then the top 30 (private); KLIC worked example end to end; links table | S, then M + M |
| 12 | Screener import and dated snapshots | 1 | Critical | D1 identity helper; 4 (store); Decisions 30, 31, 39 | Stock Analysis CSV import into a write-once snapshot keyed by CIK; diff; overlap with the private acceptance test; the intersection tracker | S, S, S |
| 13 | Research record and research queue | Serves 1-10 | Critical | 12; 4 (store); D1 | Queue (top 30, holdings, intersection lane) and five-question record stubs, with refresh triggers | S, M, M |
| 14 | Competitor intelligence | 6 | High | 6, 5, 11, D1 | Peer sets from 10-K Competition sections and chain nodes | S, M, S |
| 15 | Shared risk detection | 9 | Medium | `connections.py`, relationships, 11, 13; 1 for the correlation check | Exposure lists from chains and relationships; overlap matrix for the queue and the books | S, M, S, S |
| P | 24-pillar evaluation v1.0 (user request) | Frozen: no new pillars, eye test only | Eye test | 1 and 2 for price pillars | Built: frozen config, exact comparators, aggregator, pillar functions; a runner when item 13 needs the eye-test column | S, then M |

## Build order

The order still follows data dependencies, and work that needs no paid data still goes first. No Tiingo key is configured (`api.tiingo.com` is refused by the proxy), so nothing price-based can run until the user adds one. The phases of the first version (2026-12-12, before the pivot) are superseded. What they built stays: the frozen pillar config, the comparator, the pillar functions, the quote-row move.

**The user's order after D1 (2026-12-12).** "Finish and verify D1, then prioritize importing the ranking, preserving its dated history, and recording the first paper-portfolio decisions." D1 is finished and pushed. The next steps, in Phase 1 below:
1. Import the ranking snapshot the user provides, privately (item 12, with D1's identity check; Decision 31).
2. Preserve its dated history: the write-once snapshot, its manifest and its public head (item 4 phase 0), with the downloadable backup after each change (Decision 30).
3. Record the first paper-portfolio decisions: the mechanical books A (five stocks) and C (ten stocks), frozen and their head pushed before the next session's open (Decision 32), reproducible from the snapshot and their frozen rules (item 9, step 0, and Differences from the user's brief). Book B waits for exp-v1's approval (Decision 38).

The next milestone, in the user's words: "a dated top-ten list, evidence attached to each company, and reproducible five- and ten-stock paper portfolios." The top-ten list itself is private (membership rule). The evidence is item 13's record for each of the top 10, with item 11's checks (Phase 2, steps 1 and 3).

**Phase 0: finish the leak fixes.**
Another workflow's Phase 0 follow-ups are in the working tree, not committed: price-date scrubbing, a stricter quote-site label rule, and their tests (`tests/test_phase0b_licensed_scope.py`, `tests/test_phase0c_quote_scope.py`). They are committed first. No later phase edits `engine/`, `research/`, `sectors/` or `tests/` before that, so the two changes do not collide. (D1's line numbers are from the working tree, which already includes those edits.) Already done in Phase 0: the frozen pillar config and its hash test, the comparator and pillar functions, the quote-site rows moved to `private/`, the CSV scan.
Also now, because they touch only `private/`:
- the private acceptance fixture `private/screener/acceptance/user-overlap-2026-12.json` is written with the two ranked screen passes the user named and their rank positions (Coverage today);
- a downloadable backup (Decision 30, answered): an archive of `private/` with a sha256 manifest is delivered to the user after each change (done on 2026-12-12 and 2026-12-14), with no licensed value printed or committed.

**Phase 1: screener import, history store, data fixes, the first decisions for books A and C, and the no-key price parts (no price key).**
D1: identity helper, delisting gate, one dilution definition, data fixes, rebuilds (finished and pushed). Item 4 phase 0: the point-in-time store. Item 12 phases 1-2, ending with the private acceptance test that reproduces the user's overlap. Item 1 phase 1 (the no-key snapshot MVP and the CSV provider's `div` column) and the typed consensus store (the first part of item 1 phase 5), so the books can be marked the day the key arrives and item 12's consensus bridge has its store. Decision 30 is answered in principle (durable private storage, plus a downloadable backup immediately), so the first real snapshot does not wait for the store: each change is backed up to the user with a sha256 manifest, and the store follows once it is chosen and created. Decision 31 is answered, and under Decision 39's per-clause rule manual exports, private storage and private analysis proceed. Then item 9's first decisions for books A and C (above). Why first: every later item keys on CIK and reads dated snapshots; a wrong ticker (APAM) attaches research to the wrong company; and a snapshot not captured on the day cannot be recovered later.

**Phase 2: research queue and records, item 11 on the queue, the frozen experiment, and SEC monitoring.**
1. Item 13 phases 1-2: the queue (top 30, holdings and the intersection lane), record stubs, the five-question schema, the refresh triggers. Item 12's intersection tracker: the intersection frozen at every snapshot (count, members, entries, exits; private).
2. Item 5 phases 1-2 with the rescoped watchlist; the ranked-only and queue-driven parts run privately, daily, with the top 10 and their counterparties first (Decision 41).
3. Item 11 steps 1-3 on the top 10, then the top 30 and the intersection lane: `demand_v1.json` frozen first; supplier risk flags (those that need item 6 are NA until it lands); customer map and readings where linked customers file with the SEC; the links table. Queue-driven outputs are private (membership rule).
4. Item 9 phase 1, once the user approves exp-v1 (Decision 38; it waits for the list of differences from the user's brief): the private `params.json` pre-registered, pinning the sha256 of `demand_v1.json`, the conflict-note schema and the exit-trigger rules. Then at every rebalance snapshot, before prices exist, books A, B and C, R1, placebo P and the S30 levels are computed, and one decision record is frozen and its head pushed. Books A and C have run since Phase 1, so the live clock is already running; returns can be computed later from end-of-day history. The counted experiment starts at the first rebalance after item 11 step 3 covers the top 10; earlier rebalances are a labelled pilot (item 9, P6).

Why: the queue is what everything else researches; without item 11 verdicts every level is 0 and B equals A by construction (item 11 step 1 alone gives risk flags, never a level); monitoring keeps the records current.

**Phase 3: marks, when prices exist.**
Blocked until the user adds the Tiingo key (Decision 1). Item 1 phases 2-3: the delisted-ticker pilot first (including the names D1 found delisted), the first real run, the IWM benchmark series, daily refresh. Item 9 phase 2: marks and costs for books A, B and C, placebo P and S30 from the first frozen decision; reports.

**Phase 4: intelligence items.**
None of it needs prices except item 7's private consensus columns and item 15's correlation check, so it does not wait for phase 3. The order inside follows dependencies, not the priority numbers:
1. Item 6's series, conversion measures and `fundamentals.py` additions (items 7 and 14 read them; item 11's remaining risk flags are filled in).
2. Item 11 on the public set (the 12 screen passes, then a rank-independent priority list) and its site section.
3. Item 14, then item 7's expectations gap, then item 15.
4. Item 3 (rescoped) as items 11 and 14 need it, plus one depth-1 `anchor suppliers` run each on KLA and Teledyne without `promote`; item 13 phase 3 (company pages, eye-test grid, the dashboard home and navigation); item 12 phase 3 (the Rankings page).

**Phase 5: attribution and backtesting.**
Item 9 phase 3: attribution of decisions and signals (B against A decision by decision, the ranking slope, the placebo, per-signal groups) and the private `/portfolio` and `/performance` pages. Numbers are shown from the start, "too few to judge" below 15 observations, and no efficacy claim is made before 36 months. Item 1 phase 4 (the point-in-time price store and `valuation_at`). Item 4 phases 1 and 7 first, then 2-6:
- phase 1: point-in-time prices including delisted names, total return, costs, one episode, the coverage report;
- phase 7, straight after: the retrospective test of R1 and S30 with point-in-time ranks (a labelled Portfolio123 reconstruction, terms to confirm) and the per-signal study, including the intersection flag and the private Cohen-Frazzini-style signal. It needs nothing from phases 2-6;
- phases 2-6: historical backlog extraction, the full strategy, five episodes, pillar mode and the `/backtests` page with the Portfolio123 backtest import.

Item 7's walk-forward evaluation and, later, item 8 reuse the same history.

**Deferred:** items 2 and 10, any new pillar (Pivot section) and `sys-v1` (Decision 36). Item 8 is later.

Until a price source with a named licence path is configured, items 1, 2, 4 and 9 cannot produce any price-based result. This document does not budget for data it cannot name a licence for.

## Shared foundations

### Evidence classes and source kinds
Exactly four evidence classes everywhere: `verified` (stated in a filing, with accession, URL, period and quote), `calculated` (arithmetic on verified inputs), `management_projection` (a company-stated future figure), `hypothesis` (our judgement, assumption or inference). A separate field `source_kind` carries where a value came from: `filing`, `market_data`, `consensus`, `research`, `forecast`. Consensus and prices are never `verified`; they are `calculated` or `hypothesis` with `source_kind` set. Words such as `estimate` or `unreviewed` are flags (`estimate_flag`, `review_status`), not classes. A great-looking result backed by weak or unreviewed data stays a research candidate.

### Metric glossary (one definition each)
- **Book-to-bill (S3):** TTM net orders / TTM revenue. Stated by the company for the TTM: `verified`. Otherwise orders = revenue + change in backlog over the TTM, `calculated`, `derived=true`, marked as an estimate and NA when an acquisition or scope change affects backlog. One function, `backlog_measures.book_to_bill()`, used by pillars, item 7, item 9 exits and the factory model. Latest-quarter and rolling views are extra displays, not the pillar value.
- **Backlog coverage (S2):** backlog / TTM revenue, company-total backlog only. The old `backlog.py` screen (growth 15%, cover 0.5x, `next12m_coverage`, "first book_to_bill found") is renamed "screen v0 (legacy)" and kept as is; pillars use 20% and 0.75x. "Coverage of consensus revenue" from item 6 is renamed `backlog_to_consensus` (private).
- **Public float (O5):** one record, `float_usd`, `float_date`, `float_source` = `dei:EntityPublicFloat` from the latest 10-K cover (public, `verified`). Stale after 456 days (the existing `float_stale_days`; one constant, defined in config). A float recomputed at today's price is a separate private field `float_usd_at_price`. Item 3 and item 8 consume this record and never recompute it. The cover float is dated to the end of the second fiscal quarter, so it can be about 20 months old at the next 10-K; stale floats are flagged, not treated as out of range.
- **FCF:** operating cash flow minus capital expenditures, one definition. Per share = FCF / diluted weighted-average shares. v1.0 pillars score plain figures only. Working-capital-swing variants (whole swing removed; excess over normal removed) are shown as a flag and sensitivity, never as the scored value.
- **Market cap:** price x latest cover-page share count filed on or before the price date, split-adjusted (the existing `market_cap_series` rule). Fully diluted market cap is shown beside it. F1, F8, O3 use market cap per v1.0; O7 uses fully diluted shares per v1.0.
- **Intrinsic value:** only the five-year FCFF DCF of O7 (item 2's `dcf.py`). The 10-year reverse DCF is an auxiliary "implied expectations" view and does not feed any pillar.
- **Utilization:** context and input only; no v1.0 pillar uses it. The factory model's 100% default never feeds S5. Proxy utilization is excluded from pillars and verified counts.
- **Stale price:** older than 7 calendar days relative to the evaluation date (one constant in config; item 1's 5-business-day rule is dropped).
- **Research confidence:** one definition: the evidence score (0-100, existing) plus the count of pillars flagged `estimate_flag` or on an unreviewed input, shown beside, never inside, the pillar score.
- **Reason codes:** every unavailable value in every module emits a code from the pillar reason-code list, or for item 11 from the frozen list in `demand_v1.json` (same `fetch_hint` format), not free text.
- **Purchase-commitment cover (item 11):** inventory purchase obligations / backlog at the same balance-sheet date, both from the same 10-K, `calculated`; NA when either is undisclosed.
- **Receivables-to-revenue concentration (item 11):** a named customer's share of year-end accounts receivable / its share of fiscal-year revenue, both from the concentration note, `calculated`, compared exactly over the rounding range of the stated percentages.
- **Share dilution, one year (screen v0 `dilution` flag; score `dilution`; the exit trigger in item 13, which sets level -1 in book B's rule R1; `sys-v1`'s kill criterion) (D1):** latest cover-page shares outstanding (`dei:EntityCommonStockSharesOutstanding`, classes of one cover summed) / the cover-page count closest to 365 days earlier, within 330-400 days, minus 1, split-adjusted by the split rule. `calculated` from two `verified` counts, with both dates and accessions shown. NA `TAG_MISSING` when either count is missing; NA `SHARES_STALE` when the latest is more than 300 days older than the latest reported period; NA `SPLIT_UNRESOLVED` for an unexplained jump. No fallback to weighted-average shares. The flag is set above 10% (10% does not flag). Shown to one decimal, so 10.7% does not read as 11% against a 10% bar. Weighted-average diluted shares are used only for per-share figures (F4, F5); a trailing-average diluted change is a different, lagging measure. The F3 data-source text in this spec's v1.0 table ("year-end or cover share counts") stays (the frozen `pillars_v1.json` entry names only "shares FY-5" and "shares FY0"); naming the same cover basis there is a v1.1 note. Source differences are kept (Decision 40, answered by the user): another source's figure, such as a screener's share growth, is stored privately with its source, field and date beside this one, and never replaces it.
- **Ticker and listing identity (D1, corrected by A2):** a US ticker is shown only when SEC `company_tickers_exchange.json` lists it for the record's CIK on the run date. Any other listing is written `EXCHANGE:SYMBOL` and is never a quote key. A subsidiary shows its parent's listing as `parent_listing`. Three facts are kept apart, each with the SEC filing that shows it (form, accession, date, `knowable_at`, url): `reporting_status` (reporting, reports_not_current, terminated, not_registered; a Form 15 sets only this), a `listing` per ticker (exchange_listed, otc, delisted, pending, none; a Form 25 or 25-NSE delists only the class it names and never sets the reporting status) and a `security_type` per ticker (common, ordinary, ads, lp_units, preferred, debt, warrant, right, unit or unknown, from the latest periodic report's inline XBRL cover page, else explicit SEC evidence, else unknown; never from the shape of a symbol). The issuer-level `listing_status` describes the equity class only. The quote key is `equity_ticker`: the exchange-listed (else OTC) ticker typed common, ordinary, ads or lp_units. A debt or preferred line never is; with no verified equity line it is null, nothing is priced, and `equity_reason` is `EQUITY_UNRESOLVED` (or `EQUITY_DELISTED`, `EQUITY_PENDING`, `EQUITY_NOT_LISTED`). A company not reporting (`NOT_REPORTING`), with reports not current (`REPORTS_NOT_CURRENT`) or with an equity reason is kept out of today's screens and scores with that explicit reason. Today's selections use the current record. Historical tests read `status_at(cik, as_of)`, built only from filings accepted on or before `as_of` (SEC's current ticker file is not used before the date it was read), so a company that later delisted keeps its identity and eligibility at each past date. The ticker list in submissions JSON never makes a CIK listed, because it can still show a ticker after delisting. Screener rows are matched the same way (item 12).
- **Intersection (item 12):** ranked in the latest screener snapshot, and also found by supply-chain discovery on its own, joined by CIK. Counts: a chain maker, backlog record, deep dive or evaluated candidate whose `discovered_via` is `chain`, `backlog`, `candidate` or a qualifying `anchor` (the Pivot section's closed list). Never counts: `queue` or `queue_neighbour`. `intersection_strict` also needs the supply-chain `first_seen` before the company's first snapshot. `calculated`, private.
- **Average daily dollar volume (ADV):** `adv_usd_30d`, the mean of close x volume over the last 30 sessions (`market_data.adv()`), private. One definition for the cost tiers and the participation cap in items 4 and 9.
- **`knowable_at`:** the time a fact became public: SEC acceptance time (`acceptanceDateTime`, UTC), an exchange's publication time, a snapshot's `captured_at`, or a price's session close plus the provider's lag. Every research row carries it. Without it a row is treated conservatively as NA `NOT_KNOWN_YET` in any as-of use. (The frozen `fetch_hint` for that code says the evidence was first known after the evaluation date; a separate code for a missing date is a v1.1 note.)

### Price and corporate-actions store (owned by item 1)
- Module layout: provider code in `engine/ingestion/market_data/` (`tiingo.py`, `quality.py`, `consensus.py`); the snapshot builder and CLI in `engine/valuation/snapshot.py` (`python -m engine.valuation.snapshot`). One entry point for pillars, item 2, item 5 and item 9.
- Stores the unadjusted open and close, the adjusted open, volume, split factor and cash dividend per ticker and date (the open because exp-v1 fills at the next session's open, Decision 32), keyed by CIK through `research/backtest/ticker_map.csv` (public, no prices; since the pivot `research/identity/ticker_map.csv`, built by item 12 from SEC's whole ticker list). Built so `snapshot --as-of D` uses only facts filed on or before D.
- Split handling, defined once: a provider split factor or a clean-ratio XBRL split resolves a share series; a share-count jump with no explanation is `SPLIT_UNRESOLVED`, and every pillar or measure needing a split-adjusted share count becomes NA. (A flag alone is not enough for F3, F4, F5, S4.)
- CSV provider must also read a `div` column so total return is possible.
- Delisted-name coverage is unconfirmed: Tiingo's coverage of delisted US tickers is believed but not verified. The 40-name pilot is the first task of item 1 phase 2, the first phase that needs the key.
- Consensus store (one, owned by item 1): `private/research/market_data/consensus_snapshots.csv`, append-only, columns `ticker, captured_at, fiscal_period, metric (eps|revenue), basis (gaap|adjusted), mean, high, low, n_analysts, source`. Missing returns None, not zero. A snapshot captured after the release time of its period is rejected. Everything it returns is tagged licensed.

### SEC filing feed and state (owned by item 5)
- One global event log keyed by accession (not per sector): `research/monitor/filing_events.json`, public, with `filed`, `accepted_at`, forms, 8-K items, CIK. Items 4, 6, 7, 8 and 9 read it; item 8's `--since` path reads it. Add the file to the `DATA` list in `web/next.config.ts` or the site will not see it.
- `structural.filings()` gains `accepted` (from `acceptanceDateTime`; present and UTC in submissions JSON, checked on 2026-12-12 on three cached filings: KLIC 10-K 0000056978-26-000040, PKE 10-Q 0001437749-26-032567, an after-close case, and POWL 10-K 0000080420-26-000143), size and XBRL flags, and reads old pages listed under `filings.files`. This is a prerequisite for item 4's bankruptcy and delisting events.
- Acceptance cut-off: treat a filing accepted after 17:30 ET as next business day for tests until the SEC rule by form is confirmed (some form types have a later cut-off, to confirm).
- Any caller needing fresh submissions passes `max_age=0` to `http.fetch` (default cache expiry is one day).
- Watchlist (`engine/monitor/watchlist.py`) reads the universe from item 3's file plus `sec_edges.json` and `discovered.json`; it does not rebuild one. Pivot: it also starts from the ranked names and their neighbours, daily, the top 10 and their counterparties first (item 5's note, Decision 41); ranked-only CIKs are watched privately.
- SEC limits: requests need a declared contact in the User-Agent (`http.py` reads `$SEC_CONTACT` or `~/.config/dc-supply-chain/sec_contact`; with none it sends the generic `DCSupplyChainMap/0.1` and a cloud proxy that holds the contact replaces it), 10 requests per second (`http.py` paces at about 7).
- Every scheduled job, public or private, uses `http.py` with the generic User-Agent, or a non-personal role contact supplied as a secret. Never the user's personal name or email. User-Agent values are never printed in logs.

### Scheduler
- Collector (public SEC data only, no secrets): GitHub Actions on weekdays plus a weekly reconcile, with a `concurrency` group, committing only on change. Whether SEC accepts GitHub runner IPs is untested; fallback is a Claude scheduled task or local cron running the same command. `.github/` does not exist yet. Public-repo logs: print accessions and tickers only.
- Committing data to `main` is expected to trigger a Vercel redeploy (the git connection is to confirm; there is no `vercel.json`); add an Ignored Build Step so only `web/`, site data and files listed in `next.config.ts` rebuild.
- Interpreter (optional LLM review of new passages): a Claude scheduled task, output labelled `hypothesis` until checked.
- Anything licensed or key-dependent (daily marks, price snapshots) runs where `private/` lives (local machine or a session with the key as a network secret). Vercel cron is not used.
- Pivot: private jobs (the snapshot capture check, the private watchlist, decision freezing, marks; intraday polling only once item 5 phase 6 adds it) run where `private/` lives: a workflow in the durable private store if it is a repository (Decision 30; the store is not chosen yet), a Claude scheduled task with access to it, or the user's machine. The public repository's workflows never read private data. Their SEC requests follow the User-Agent rule above.

### Public/private split
- Every writer uses `licensing.write_split` / `write_json` / `public_view`. New price-derived key names (for example `pe_5y_total`, `p_fcf_5y_total`, `fcf_yield_ttm`, `ev_fcf`, `implied_*`, `margin_of_safety`, `expected_return`, `intrinsic_value_*`, `float_usd_at_price`, `backlog_to_consensus`, `p_beat_vs_consensus`) are added to `licensing.PRICE_DERIVED`, with a test that walks each new output with a sentinel price and asserts the public view holds none. Filing figures that look like prices (Form 4 `txn_price_per_share`, `dollars_calc`) are public; a test confirms `licensing.scrub(d) == d`.
- `quotes.csv`: quote-site rows move to `private/research/market_data/quotes.csv`; the reader checks `private/` first. Remove `research/market_data/` from `EXEMPT`. The rows already committed remain in git history; the leak is not closed until the user decides whether to purge history (Decision 3). Also confirm that the POWL `valuation` block (price date, market cap, P/E) in `deep-dives.json` and momentum files are not tracked.
- Price pillars show as `withheld` (reason `LICENCE_WITHHELD`) in public files; withheld is not NA.
- Public thesis files (item 9) list company and nodes; this is intended to be disclosed as research theses, or drop the CIK (Decision 22). Pivot: private now (Decision 37, answered by the user: ranking-driven research stays private initially).
- Item 4's public signal ledger may hold only filing-derived inputs; the price-based "late move" and 52-week-high tests are private.
- **Screener data (pivot).** Screener fields get distinct key names (`rank_value`, `rank_position`, `rank_kind`, `rank_source`, `screen_score`, `rank_change`, `factor_ranks`, `intersection`; item 12) in a new `licensing.SCREEN_LICENSED` list, because the generic key `rank` already appears in tracked chain JSON (`gas-turbines.json`, `optical.json`, the site `chains.json`). Small integer ranks cannot be caught by the value guard (`tests/test_quotes_private.py`), so screener data is guarded by path and key name:
  - `.gitignore` patterns for `*.xlsx`, `*.xls`, `*.ods` and screener folders outside `private/`;
  - a test that no tracked file has a spreadsheet extension or sits under a screener path;
  - CSV headers normalised (lower case, snake_case) before the licensed-column check. Today `quote_rows()` flags only columns named exactly `market_cap`, `price` or `close`, so "Market Cap", "Stock Price", "Rank" or "PE Ratio" would pass;
  - licensed column names: market cap, stock price, rank, score, P/E ratio, forward P/E, estimates;
  - a test that `web/next.config.ts` `DATA` never lists `private/` or a screener path;
  - the public scan run over every new research output (queue, companies, demand, competitors, risk).
- **Membership rule (pivot).** Which companies are ranked or queued derives from licensed ranks and is private. No public output may depend on it: not its content, not whether a file exists, not when it appears.
  - The public universe is defined without the ranking: every company with a CIK in the public engine (chain maker, backlog record, deep dive, discovered filer, candidate). Public stubs and public module outputs (items 6, 11, 13, 14 and 15) are produced for that universe, or for a named rank-independent subset (such as the 12 screen v0 passes), on a fixed schedule.
  - Anything started by queue membership, the intersection lane or a book holding is written to `private/` through `licensing.write_split` with a membership tag, whatever `discovered_via` says, even for a company that is already public. It is published only in a batch whose company set is defined without the ranking, never on its own.
  - Neighbours added only because of the queue (`queue_neighbour`) are researched and watched privately.
  - The public CIK-ticker map is built from SEC's whole ticker list, so it reveals nothing.
  - Test: with the same inputs, a run with a snapshot present and a run without one create the same set of public files, rows and timestamps.
  - The user's answer to Decision 37 keeps this rule initially; a later answer can widen or narrow it.
- **Docs are not scanned.** `docs/` is in `EXEMPT`, so authors of this spec and the glossary check by hand that no licensed value (screener rank, price, cap, consensus) enters them. A docs guard is planned: when `private/` is present, a test loads the private caps and prices and the acceptance fixture's rank positions, and asserts that none appears in `docs/` in a money or rank format ($ amounts, M or B suffixes, "#n", "rank n"). The general exemption stays, because thresholds and filing figures would give false positives.

### Point-in-time store (owned by item 4; pivot)
- One write-once primitive used by the screener import (item 12), consensus snapshots (item 1), price snapshots (item 1), research records and queues (item 13), decisions and ledgers (item 9), and SEC vintages. Each object is stored as bytes plus sha256 plus a manifest row (`as_of`, `captured_at` UTC, `imported_at`, source, licence class, `prev_hash`). The same bytes again are a no-op; different bytes for the same key are refused.
- Manifests are append-only and hash-chained. Public heads are committed to `research/heads/<area>.txt`, so a later edit of a private file is detectable. One head line format for every area: area, `as_of`, `captured_at`, source (provider name), the sha256 of the latest manifest row, and its row count (left out until the providers' terms allow public counts; Decision 39). Never names, ranks or values. The portfolio's head file is `research/heads/portfolio.txt`.
- Push times: GitHub records server-side push times, but whether they can be retrieved years later is to confirm (the public Events API keeps about 90 days). So a second, independent timestamp of each head (RFC 3161 or OpenTimestamps) becomes part of the protocol once its host is allowed (Decision 30).
- Every derived row carries `knowable_at`; every reader takes `as_of`.
- Durable home: Decision 30, answered by the user in principle: durable private storage, plus a downloadable backup immediately. The store itself is not chosen or created yet. Today `private/` exists only in this cloud container; an archive of `private/` with a sha256 manifest goes to the user after each change (first on 2026-12-12 and 2026-12-14; Build order, Phase 0).
- Capture on the day. A missed Portfolio123 day cannot be re-downloaded later without a data licence (to confirm), and a Stock Analysis export shows only today's survivors.

### Testing
Pytest tests in `tests/`, unittest-style as in the repo, synthetic fixtures, mocked network. `tests/test_public_files.py` stays green and is extended per item. Every acceptance bar in this document is a hypothesis set before results are read. Tests that restate worked examples use the exact values in the brief.

## D1. Listing identity and share-dilution fixes (first deliverable)

### Goal
Fix the two data issues the user found (APAM and PKE) and the same classes of error a sweep found elsewhere. After D1:
- every ticker shown belongs to the record's CIK in SEC's current ticker table, and the only ticker used for a quote is the verified equity line (A2: `equity_ticker`);
- companies that are not an investable equity today (not reporting, reports not current, equity delisted, pending or unresolved) leave the screens, with the filing that shows each fact;
- share dilution has one definition, with dates and accessions shown.

D1 is applied after the other workflow commits its Phase 0 leak fixes.

**Status (2026-12-14):** finished and pushed.

**Confirmed by the user (2026-12-12).** The user's message confirms these rules. Most are already in the A2 correction (Design, step 1); the parts not yet written there are added here.
- **Security type (Brookfield).** A debt ticker never serves as the equity quote identifier. BIP L.P.'s SEC lines include a debt line (BIPH), which is never the equity quote key. Its equity security stays unresolved (`EQUITY_UNRESOLVED`) until the successor issuer and that issuer's common equity (common units or shares) are verified: the successor's own 8-K12B or 8-K12G3, and a cover page typing the line as equity.
- **Historical listings.** Today's selections use the current record. Historical tests use `status_at(cik, as_of)`, so companies that later delisted stay in, with their identity and eligibility at each historical date.
- **Reporting versus listing.** SEC reporting status, exchange listing status and security type stay three separate facts. A Form 15 concerns registration or reporting obligations; a Form 25 the exchange delisting of one class of securities. Treating them as interchangeable would recreate the identity errors, so item 5's identity events follow the same split.
- **Missing current SEC reports** always give an explicit reason: `NOT_REPORTING` or `REPORTS_NOT_CURRENT` in the eligibility gate (Design, step 4), or, for a company with a live listing elsewhere, a coverage reason beside that listing (for example "no current SEC reports") that says why SEC-based screens and scores do not cover it.
- **Dilution.** Decision 40 is answered: one consistent, split-adjusted definition, with each source's own figure kept privately beside it (item 12).

### What exists today
**APAM, root cause.** SEC data was fetched on 2026-12-12 with the repo's cached client and the generic User-Agent.
1. The aero-engines discovery research (`research/chains/raw/aero-engines-discovery.json`, about line 7098) stored the parent's foreign listing on the subsidiary: name "Universal Stainless & Alloy Products", status `subsidiary`, exchange "Euronext Amsterdam", ticker "APAM", CIK 0000931584. Its verifier entry (about line 12132) said the listing must be corrected because the company is no longer separately listed. The fields were never changed.
2. `recursive.import_research()` → `resolve()` (a CIK was present, so it was kept) → `add_maker()` wrote maker `superalloy-melt-stock` in `sectors/aviation/chains/aero-engines.json`: ticker APAM, exchange Euronext Amsterdam, status subsidiary, verdict keep. Its quality level is `filing`, from the SEC parts filing index (the pre-merger 10-Q filed 2024-10-30); the verifier's product evidence is the 2025-01-23 8-K exhibit 99.1 announcing the acquisition.
3. `backlog.confirmed_suppliers()` (lines 115-123 of the working tree) appends every `R._ticker_candidates(m["ticker"])`. It never reads `exchange` or `status` and never checks SEC's ticker table for the CIK. No code wrote "Euronext Amsterdam:APAM" and split it later; the exchange sits in a separate field that `backlog.py` never reads, so in effect it is dropped.
4. `build()` → `analyse()` gives tickers ["APAM"]. `render()` writes "UNIVERSAL STAINLESS & ALLOY PRODUCTS INC (APAM)" to `research/backlog.md`. The same value reaches `sectors/datacenter/site/backlog.json`, which `/backlog` shows, and the private twins.
5. A latent wrong valuation: the same tickers go to `prov.quotes()` (`build()`, lines 320-326). An APAM quote would be Artisan's price times Universal Stainless's share count. Checked for presence only: no APAM quote exists today and no market cap was computed for this record. Once Tiingo is configured, one would be.
6. No delisting gate. Screen v0 fails the company only because its backlog is shrinking; its backlog, revenue and share figures all come from 2024 filings.

SEC facts for APAM:
- `company_tickers.json` and `company_tickers_exchange.json` list APAM under CIK 1517302, Artisan Partners Asset Management Inc., on NYSE. CIK 931584 is in neither file, and its submissions show no tickers and no exchanges.
- Merger agreement: 8-K 0001193125-24-238389, filed 2024-10-17.
- Completion: 8-K 0001193125-25-011290, filed 2025-01-23: "Merger Sub merged with and into the Company"; the company became a wholly owned subsidiary of Aperam US Holdco LLC.
- Form 25-NSE 0001354457-25-000037 (2025-01-23, Nasdaq, USAP) and Form 15-12G 0001193125-25-018936 (2025-02-03, one holder of record).
- Last periodic filing: the 10-Q for 2024-09-30 (0001437749-24-032576).
- Related site effects: `connections._lkey` keys on the symbol after ":", so it groups Universal Stainless with Aperam's two electrical-distribution makers under "Euronext Amsterdam:APAM". The gas-turbines map still shows a maker "NASDAQ:USAP" as public.

**PKE, where our 11% comes from.**
- `backlog.share_change()` uses `fundamentals.fundamentals()` → `cover_counts()` (`dei:EntityCommonStockSharesOutstanding`). It compares the latest cover count with the one closest to 365 days earlier, within 300-430 days: 22,031,235 as of 2026-10-05 (10-Q 0001437749-26-032567) against 19,905,823 as of 2025-10-07 (10-Q 0001437749-25-030897). That is +10.68%, with no split.
- `_pct()` rounds it to "11%". It is above `max_shares_yoy` 10%, so the `dilution` flag and the sentence "Shares outstanding rose 11% in a year" are set. The deep dive says the same.
- The same company on other bases (SEC data, `calculated`):

| Basis | Change |
|---|---|
| Cover-page shares, Oct 2025 to Oct 2026 | +10.68% |
| Cover-page shares, Jul 2025 to Jul 2026 | +9.55% |
| Cover-page shares, 10-K cover to 10-K cover (May 2025 to May 2026) | +5.17% |
| Weighted-average diluted shares, quarter to 2026-08-30 against 2025-08-31 | +9.68% (basic +9.35%) |
| Weighted-average diluted shares, 26 weeks to the same dates | +7.99% |
| Weighted-average diluted shares, FY2026 against FY2025 | -0.36% |

- Share events, all from filings: an at-the-market program of up to $50.0M (S-3 0001437749-26-001192, effective 2026-01-21; equity distribution agreement dated 2026-01-13); 942,749 shares sold from treasury between 2026-01-21 (effectiveness) and 2026-03-01, at an average of $24.21 (FY2026 10-K); the program completed in June 2026 with 869,852 shares (852,000 newly issued); option exercises of 99,397 in FY2026 and 283,524 in the first 26 weeks of FY2027; no buyback since the first quarter of FY2026. The ATM sales (about 1.81M shares) plus the option exercises explain the net +2,125,412 shares from 2025-10-07 to 2026-10-05.
- The bases differ because most of PKE's issuance came in the last three quarters, so averages and 10-K-to-10-K comparisons lag the latest cover count.
- The user-reported figure is not written here. Which basis it uses cannot be checked from here (to confirm privately from the provider's field definition). Its original source snapshot is preserved privately, unchanged, and the source's figure is kept beside D1's (Decision 40).
- Eligibility under screen v0 does not change. On the cover basis PKE is +10.7%, so the flag stays. In screen v0 the flag is informational, so PKE stays a pass (backlog +99%, cover 0.64x). F3 passes on either basis. On F3's own formula, FY-5 to FY0 on 10-K cover counts (20,382,876 on 2021-05-03, 0001437749-21-012145, to 20,877,859 on 2026-05-18, 0001437749-26-018900), it is about 0.48% a year; even on the latest cover pair (20,458,210 on 2021-10-01, 0001437749-21-023483, to 22,031,235) it is 1.49% a year. The basis matters for the displayed sentence and for the dilution exit trigger (shares up more than 25% in a year; item 13, and R1 in item 9). The user's own screen applies its own dilution rule (Decision 40); that outcome is shown privately, beside screen v0's, and the rule's threshold stays private.

**Sweep of every tracked ticker.** 13,360 (ticker, CIK) rows from 17 tracked sources were compared with SEC's two ticker files as of 2026-12-12. The 73 CIKs missing from those files had their submissions read for Form 25, Form 15, 8-K items 2.01 and 3.01, and RW.
- **Backlog screen:** 12 of 183 companies carry a ticker their CIK does not own.
  - Owned by another CIK: Universal Stainless "APAM" (Artisan, 1517302); Centerra Gold "CG" (CIK 1854640; US CG is Carlyle, 1527166; SEC lists CGAU on NYSE for Centerra); Ichor "UCTT" (Ultra Clean, 1275014, from the composite maker "Ichor Holdings and Ultra Clean Holdings").
  - The CIK now has a different SEC ticker: Dauch "AXL" (SEC: DCH); Teck "TECK-B" (SEC: TECK and TCKRF).
  - Foreign symbols turned into fake US class tickers by `recursive._ticker_candidates` (".PA", ".TW", ".B" become "-PA", "-TW", "-B"): SOI-PA (Soitec; SEC: SLOIF), 2330-TW (TSMC), 2303-TW (UMC), 3711-TW (ASE), TECK-B.
  - Delisted or unlisted CIKs still in the screen: Chart Industries (892553, still `watch`; acquired by Baker Hughes: 8-K 0001193125-26-305482 of 2026-07-16, Form 25-NSE 0000876661-26-000623, Form 15-12G 0001193125-26-322203), Universal Stainless, Crawford United (47307; merger 8-K 0001437749-26-003270, Form 15-12G 0001437749-26-005837), Xinxu Copper (1875994; no SEC ticker; F-1 withdrawn, RW 0001213900-26-052849). The same four are in `records.json`.
- **Deep dives:** 1 of 41. GTLS (Chart, delisted) is still `watch`.
- **Scores** (site and research copies): 3 delisted (PCRX, ADNH, SELXF) and 3 non-primary tickers (WSKEF where SEC's primary is WQEY; ENJ for ENO; WELPP, a preferred).
- **`discovered.json`:** 11 delisted or deregistered CIKs, and 7 tickers that SEC no longer gives the CIK.
- **Chain makers:** 14 rows whose ticker belongs to another CIK (mostly composite makers such as "Linde plc / Air Liquide / Air Products"), 8 with a different SEC ticker, and 8 delisted CIKs (Crawford, Servotronics, EMCORE, Chart, Universal Stainless, Luxfer, Desktop Metal, SkyWater). Also Novelis (a debt-only filer), Xinxu, and the "NASDAQ:USAP" maker shown as public.
- **Parts files (site):** 63 delisted or deregistered CIKs listed under their old tickers, 10 debt-only or cooperative filers with no listing, and 9 rows whose ticker now belongs to another CIK (for example Barnes "B", now Barrick). Cause: `parts.build_node` falls back to EDGAR full-text-search display-name tickers, which are historical.
- **Site connections:** `connections._lkey` keeps only the symbol after ":". It wrongly merged MTU Aero Engines (XETRA:MTX) with Minerals Technologies (NYSE:MTX), IntelliEPI (TPEx:4971) with MEC Company and Namics (TSE:4971), and two makers whose ticker was the placeholder "unverified". `recursive._matches` has the same bare-symbol rule; it is latent, because no matching verified claim has been applied yet.
- **Share growth (183 backlog companies):** 162 on the cover basis (4 of them split-adjusted), 14 on a weighted-average fallback that is mislabelled "Shares outstanding rose", 7 with no basis.
  - Four of the 14 get a dilution flag from the fallback: VSH, ELMT, DPC and USAR.
  - 47 companies differ by more than 3 points between the cover basis and a trailing-average diluted basis, partly from XBRL noise. Real basis cases besides PKE: ESE (+20.0% cover; shares issued for Megger on 2026-10-01, 8-K 0001104659-26-113300), TSLA (restricted award shares counted on covers), NOVT (basic weighted average above the cover count, so the cover basis may understate) and QUBT (issuance before the window).
  - One cover pair is 411 days apart (ALOY).
  - `score.py`'s dilution already uses the cover basis with no fallback, so the mixed basis is limited to `backlog.share_change`.

### Data sources
SEC `company_tickers.json` and `company_tickers_exchange.json` (www.sec.gov/files), and `data.sec.gov` submissions and companyfacts, all through `engine/ingestion/sec/http.py` (cached, paced, generic User-Agent). Free and public. Item 4's store keeps daily vintages of the ticker files, so identity can be read as of a date.

### Design
Line numbers are from the working tree, which already includes the other workflow's uncommitted edits (`recursive.py` lines are about 7 higher than in HEAD); they change only if those edits change before commit.
1. **SEC identity helper:** new `engine/ingestion/sec/identity.py`, built on `parts.ticker_tables()` and `http.fetch`.
   - `sec_identity(cik)` returns `{tickers, exchange, ...}`. Tickers come only from `company_tickers_exchange.json` rows for that CIK, in file order.
   - **A2 correction (the owner's review of D1).** D1's single `listing_status` (listed / delisted / deregistered / withdrawn / not_listed) and its primary-ticker rule (the first NYSE or Nasdaq row without a preferred, warrant, unit or right suffix) are replaced, because they merged a Form 15 (registration and reporting) with a Form 25 (exchange delisting of one class) and could take a debt line as the quote key (BIP L.P.: BIPH). `record(cik)` returns three separate facts: `reporting_status` {status: reporting | reports_not_current | terminated | not_registered, form, accession, date, knowable_at, url}; `securities`, one per ticker, with `listing` (exchange_listed | otc | delisted | pending | none) and `security_type` from the latest periodic report's inline XBRL cover page (`engine/ingestion/sec/cover.py`: EDGAR's R1 cover rendering, `dei:Security12bTitle` per class), else a Form 25's `descriptionClassSecurity`, else unknown; and the issuer-level `listing_status` of the equity class only. Form 15 never sets a listing; Form 25 never sets reporting. `equity_ticker` is the exchange-listed (else OTC) common, ordinary, ADS or LP-unit line, else null with `equity_reason`. A candidate successor (BIP L.P., CIK 1406234, and CIK 2155396) stays "candidate, not verified" and the equity `EQUITY_UNRESOLVED` until the successor's own 8-K12B or 8-K12G3 and a cover page typing its ticker as common equity are on file. `status_at(cik, as_of)` returns the same facts from filings accepted on or before `as_of`.
   - Item 12 uses the same helper for screener rows.
2. **`backlog.confirmed_suppliers()`:** tickers come only from `sec_identity(cik)`.
   - Research symbols become position-paired listings: "CG / CGAU" with "TSX / NYSE" gives `TSX:CG` and `NYSE:CGAU`.
   - A `subsidiary` maker adds `parent_listing` (`Euronext Amsterdam:APAM`), never a ticker.
   - Research symbols that disagree with SEC go to `ticker_conflicts`.
   - Each supplier carries `listing_status`.
3. **Quotes:** `build()` requests quotes only for SEC-owned tickers. `analyse()` drops any quote whose ticker's SEC owner is not the record's CIK (defence in depth, before Tiingo is turned on).
4. **Eligibility gate,** first in `screen()` (A2): each reason `identity.eligibility()` gives fails the company, in this order and each with its filing: `NOT_REPORTING` ("Not reporting: reporting terminated 2025-02-03 (15-12G 0001193125-25-018936)."), `REPORTS_NOT_CURRENT` (the latest periodic report more than 15 months old, or none on file), then the equity reason (`EQUITY_DELISTED` "Equity delisted 2025-01-23 (25-NSE 0001354457-25-000037); former ticker USAP; not an investable listing.", `EQUITY_PENDING`, `EQUITY_UNRESOLVED`, `EQUITY_NOT_LISTED`). Chart moves from watch to fail; Universal Stainless (NOT_REPORTING and EQUITY_DELISTED), Crawford (its Form 15-12G gives NOT_REPORTING only; it has no SEC ticker, so EQUITY_NOT_LISTED), Xinxu and Soitec fail with these reasons first.
5. **Render:** the header shows SEC tickers or "no US ticker", plus the listings or the parent listing and the identity note. It never prints a bare foreign symbol. `getBacklog()` in `web/lib/data.ts` reads and shows `listings`, `parent_listing`, `listing_status`, `reporting_status` and the eligibility codes; the site shows SEC reporting and the equity listing separately ("reporting: terminated 2025-02-03 (15-12G ...); equity: delisted 2025-01-23 (25-NSE ...)"; "equity security unresolved").
6. **`recursive._ticker_candidates()`:** "X.Y" becomes "X-Y" only when Y is a single-letter share class. Exchange suffixes (.PA .TW .TWO .T .L .AS .DE .HK .SS .SZ .TO and the like) and numeric symbols give no US candidate. `quality._tickers` and `resolve()` inherit this.
7. **Connections:** `connections._lkey()` and `companies()` key on (exchange family, symbol). Rows merge only when their exchange families intersect, or when one side has none and `R._same_company(names)` holds. Placeholder symbols (unverified, n/a, none, private, tbd, "-") never group. The existing Mitsubishi Electric 6503 / 6503.T and STM groupings are kept. `recursive._matches()` compares symbols only within one exchange family, otherwise it falls back to names.
8. **Parts:** `parts.build_node()` (lines 257-261 and 276-277) drops the fallback to full-text-search display-name tickers. Those symbols become `former_tickers`, and the identity fields are set (`listing_status`, `reporting_status`, `equity_ticker`, `equity_reason`). The site shows the two facts side by side, "reporting: terminated <date> (<form> <accession>); equity: delisted <date> (<form> <accession>)".
9. **Discovery and scores:** `sec_search.profile()`, `discovered.json` and `score.py` carry the identity fields, put the `equity_ticker` first and drop symbols SEC does not list for the CIK; only the `equity_ticker` is priced. `score.main` leaves out every CIK with an eligibility reason, marked with it ("not reporting, equity delisted, not scored" for PCRX; "equity delisted, not scored" for ADNH and SELXF; "equity security unresolved, not scored" for a debt- or preferred-only issuer such as the Entergy utilities). The pillar universe excludes them before scoring. A `DELISTED` reason code in the frozen `pillars_v1.json` would need v1.1, so none is added.
10. **Dilution** (Shared foundations, share dilution; Decision 40):
    - `backlog.share_change()` (lines 254-264) loses the weighted-average fallback. A missing cover count returns NA `TAG_MISSING`, and a stale one (more than 300 days older than the latest reported period) NA `SHARES_STALE`, each with the reason.
    - `fundamentals.fundamentals()` narrows the cover-pair window from 300-430 to 330-400 days, the window of backlog pairs and S1.
    - `backlog.json` carries `shares_from`, `shares_from_date`, `shares_from_accn`, `shares_to`, `shares_to_date` and `shares_to_accn`.
    - The basis renders as "cover-page shares outstanding 19,905,823 (2025-10-07) to 22,031,235 (2026-10-05)", to one decimal.
    - A weighted-average diluted change may be shown under its own key (`shares_yoy_weighted_diluted`). It never sets the flag or the "Shares outstanding rose" sentence.
11. **Docs:** the two glossary definitions (Shared foundations here and `docs/GLOSSARY.md`), written with this pivot. F3's data-source text in the v1.0 table stays; noted for v1.1.
12. **Data fixes,** through `recursive.import_research` or a hand record, then rebuilds:
    - aero-engines Universal Stainless: ticker null, exchange null, parent "Aperam S.A.", `parent_listing` `Euronext Amsterdam:APAM`, `listing_status` delisted 2025-01-23 with the 8-K, Form 25 and Form 15 above. The gas-turbines "NASDAQ:USAP" maker: status subsidiary, ticker null.
    - Split the composite makers: Ichor + Ultra Clean (aero-engines, process-control MFC/CVI), Linde / Air Liquide / Air Products, Marvell / Lumentum, Broadcom / MACOM, the chlor-alkali majors, Honeywell / RTX / Safran.
    - Centerra listings `TSX:CG` and `NYSE:CGAU`. AXL → DCH; CGEH → CEPL; JUPGF → ATCX; 3DA → its ASX listing plus SEC's AMRO; MKAR on CIK 2052373.
    - Mark as acquired: Chart, Crawford, EMCORE, Servotronics, SkyWater, Desktop Metal, Luxfer. Mark Xinxu's listing as unconfirmed.
    - Rebuild: `python -m engine.valuation.backlog build` (and `--private`), the parts builds, the site chains and connections, the scores, and the GTLS deep dive marked delisted.
    - The user-reported share figure is not written into any tracked file.

### Outputs and evidence classes
`listings`, `parent_listing`, `listing_status` (equity class, with form, accession, date, `knowable_at` and URL), `reporting_status`, `securities` (listing and security type per ticker, with the cover page or Form 25 that shows each), `equity_ticker`, `equity_reason`, `ticker_conflicts` and `former_tickers` are `verified` from SEC files. The eligibility gate and the share change are `calculated`; a candidate successor is a `hypothesis` until verified. All are public and SEC-derived; no licensed value enters tracked files through the new fields. `research/identity/conflicts.md` lists the conflicts in chain, backlog and score records, with SEC facts only (item 12 keeps screener-row conflicts private).

### Edge cases and failure modes
- Share-class tickers: BRK.B stays BRK-B.
- Several US tickers for one CIK: SEC's primary first.
- Foreign private issuers with an OTC symbol and a home listing: the home listing is written `EXCHANGE:SYMBOL`.
- A subsidiary whose parent files with the SEC: the parent's ticker goes in `parent_listing`, never as the subsidiary's ticker.
- Composite maker rows: split before rebuilding.
- A CIK reused after a merger: status from the latest forms.
- Multi-class filers whose cover counts may be dimensional facts that companyfacts leaves out (VSH, HEI): likely, not confirmed. Check one filing's XBRL before relying on it.
- NOVT: its basic weighted average is above its cover count, so the cover basis may understate.
- SEC's ticker files change daily: the vintage and run date are recorded.

### Tests and acceptance criteria
A new `tests/test_listing_identity.py` with fixture slices of `company_tickers_exchange.json`, submissions, cover-page classes and Form 25 / Form 15 class titles (no signature fields) for CIKs 931584, 1517302, 1854640, 1652535, 1275014, 1062231, 892553 and 76267 (A2 added more, among them 1406234, 2155396, 1348952 and 47307, with tests that Form 15 sets only reporting and Form 25 only the listing, that a debt line is never the equity ticker, and `status_at` for Universal Stainless at 2024-12-31, 2025-01-24 and 2025-02-04 and for Chart before and after 2026-07-16); extensions to `test_backlog.py`, `test_connections.py`, `test_parts.py`, `test_fix_recursive.py` and `test_valuation.py`.
- A `subsidiary` maker with ticker APAM, exchange Euronext Amsterdam and CIK 931584, where SEC gives APAM to 1517302 and 931584 has no rows: tickers [], `parent_listing` `Euronext Amsterdam:APAM`, and no quote requested for APAM (a spy on `provider.quotes`).
- "CG / CGAU" with "TSX / NYSE" on 1854640: tickers ["CGAU"], listings ["TSX:CG", "NYSE:CGAU"]. CG is never a quote key.
- The composite "ICHR, UCTT" on 1652535: tickers ["ICHR"], and `ticker_conflicts` names UCTT and 1275014.
- AXL on 1062231, where SEC lists DCH: tickers ["DCH"] and a conflict note for AXL.
- `_ticker_candidates` gives no US candidate for SOI.PA, 2330.TW or 4063.T; BRK.B gives BRK-B.
- Delisted 892553 (Form 25-NSE 0000876661-26-000623): screen `fail`; the first reason names the date and the accession; the company is not counted in pass or watch.
- `render()` for 931584 prints "no US ticker" and "parent listing Euronext Amsterdam:APAM"; the string "(APAM" does not appear.
- A synthetic quote keyed APAM (no real price) passed for 931584 leaves `market_cap` None.
- Connections: MTU (XETRA, MTX) and Minerals Technologies (NYSE, MTX, CIK 891014) give two groups; IntelliEPI (TPEx, 4971.TWO) and MEC Company (TSE, 4971) give two; "unverified" never groups; `test_listing_variants_group_one_company` still passes. `_matches`: a verified ticker TPEx:4971 does not match a TSE maker 4971.
- Parts: a full-text-search hit "BARNES GROUP INC (B) (CIK 0000009984)" with 9984 absent from SEC's table gives tickers [], `former_tickers` ["B"], and `listing_status` set.
- Dilution: cover counts 19,905,823 (2025-10-07) and 22,031,235 (2026-10-05) give 0.106773 within 1e-6, with a basis naming both dates; the flag is set; screen v0 still gives `pass`; the text reads "shares +10.7% y/y (cover-page shares outstanding ...)".
- A VSH-like last cover count (2012-07-27) with revenue through 2026-10-03 gives None, a `SHARES_STALE` reason and no flag. A weighted value, if shown, sits under its own key and produces no "Shares outstanding rose" sentence.
- A cover pair 411 days apart gives None; pairs 363 and 371 days apart are kept; `score.py` reads the same value.

Real-data checks after the rebuild:
- Every ticker of every company in `sectors/datacenter/site/backlog.json` belongs to that company's CIK in SEC's `company_tickers_exchange.json` (the check in `tests/page/companies_check.cjs`). The foreign-suffix test applies only to symbols SEC does not list for the CIK: such a symbol is never a ticker, and in particular none ending in a foreign suffix (-PA, -TW, -TWO, -T, -L, -AS, -DE, -HK, -SS, -SZ) and no TECK-B. A symbol SEC lists for the CIK passes whatever its shape, so a preferred series under the issuer's own CIK (CODI-PA, ALB-PA) is not a foreign suffix. No pass or watch company has a CIK missing from `company_tickers.json`. `research/backlog.md` has no "(APAM", no "CG," and no UCTT under Ichor.
- Chart is not `watch`; GTLS is marked delisted in `deep-dives.json`; PCRX, ADNH and SELXF are delisted or not scored; no connections group mixes exchange families (MTX, 4971, unverified).
- PKE in `backlog.json`: `shares_yoy` 0.1068 (to 4 decimals), from 2025-10-07 to 2026-10-05, accessions 0001437749-25-030897 and 0001437749-26-032567, the `dilution` flag kept, screen `pass`. No tracked file contains the user-reported figure.
- `tests/test_public_files.py` and the licensing scan pass. The new SEC calls go through `http.fetch` with the generic User-Agent.

### Dependencies
The other workflow's leak fixes are committed first. D1 feeds item 12 (identity for screener rows), item 5 (listing-status events), items 9 and 13 (the delisting and dilution exit triggers, and R1), item 4 (vintages; delisted names for the price pilot) and item 13 (identity conflicts in the contradicting-evidence section).

### Phasing and effort
1. (S) Identity helper, `_ticker_candidates`, backlog tickers, quote guard, delisting gate, render, tests.
2. (S) The dilution definition and its tests.
3. (S) Connections, parts, discovery and scores.
4. (S-M) Data fixes, rebuilds and the real-data checks.

Total M.

## 1. Reliable price and valuation integration

**Pivot (2026-12-12).** Item 1 is now an enabler, not a user priority: the paper books' marks (item 9), attribution and the per-signal study need its prices. The Tiingo key is still not configured (`api.tiingo.com` is refused by the proxy), so the books cannot be marked and every price pillar stays NA until the user adds it (Decision 1). The user reports Tiingo's licence as "Internal Use Only": every price and anything computed from it stays in `private/`. Prices and market caps in screener exports are licensed too; they never replace the snapshot's price source (a cross-check at most). The benchmark (IWM total return, Decision 35) comes from the same provider and needs the CSV provider's `div` column. The delisted-ticker pilot includes the names D1 found delisted. `ticker_map.csv` moves to `research/identity/ticker_map.csv` (item 12). Phase 1 (the MVP, no key) and the typed consensus CSV of phase 5 run in Build order phase 1, so the books can be marked the day the key arrives; phases 2-3 wait for the key (Build order phase 3); phase 4 gates item 4 (Build order phase 5).

### Goal
Every price-based number (market cap, EV, multiples, FCF yield, percentiles, analyst count, forward P/E) comes from one dated, source-tagged, quality-checked snapshot per company, built on point-in-time SEC figures. Licensed data stays in `private/`. A missing or stale price shows as unavailable with a reason code, never a guess.

### What exists today
- `engine/ingestion/market_data/__init__.py` (`Provider`, `CSVProvider`, `TiingoProvider`, `adv()`), `tiingo.py` (daily-TTL cache under `private/market_data/tiingo/`, local limits 50/hour and 1000/day, statuses `ok, no_key, not_entitled, unknown_ticker, rate_limited, blocked, error`, `crosscheck()` at 10%), `licensing.py` (`PRICE_DERIVED`, `SPLIT_DERIVED`, `tag`, `public_view`, `write_json`, `read_full`, `scrub`, `redact_text`).
- `valuation/history.py` (`valuation()`, `market_cap_series()`, percentiles over the comparable window), `fundamentals.py` (`fundamentals_as_of`, TTM fields, `fcf_ttm` None when capex is for a different period), `refresh.py` (`DATASETS`, state files, `--dry-run`), `metrics.py`, `scoring/score.py` (`_valuation_core`, `history_part`), `momentum.py` and `deepdive.py` (private, typed quote-site prices).
- Tests: `test_market_data_v2.py`, `test_fix_valuation.py`, `test_valuation.py`, `test_public_files.py`.
- Gaps: no real price run has happened (no `valuation.json` anywhere, no Tiingo key, `private/market_data` absent); no consensus or analyst-count source; `quotes.csv` tracked and unscanned; no price staleness rule; only trailing FCF, no five-year series; share-count basis after splits must be explicit (Powell's 3-for-1 split on 2026-04-02 would make an unadjusted `shares_yoy` read about +202%; the backlog screen adjusts it to +0.5%).

### Data sources
| Source | Provides | Access | Cost / licence | Shown | Point in time |
|---|---|---|---|---|---|
| SEC companyfacts | Statements, shares, debt, cash, contract balances | `http.py` (generic or role-contact User-Agent, never a personal one), 10 req/s | Free, public | Public | Yes, by `filed` |
| SEC submissions | Filing list, acceptance time (to confirm), 8-K items, Forms 15/25 | same | Free | Public | Yes |
| Tiingo prices (existing plug-in) | Unadjusted open and close, adjusted open, volume, splits, dividends | key as network secret for `api.tiingo.com`; none today | Paid; individual plans believed to forbid redistribution (to confirm) | Private only | Yes for opens and closes; delisted coverage to confirm |
| Tiingo fundamentals add-on | Own market cap, as-reported statements | same | Extra add-on | Private; cross-check only | Statement dating undocumented, not used for PIT |
| Typed quotes (`quotes.csv`) | Dated price or market cap | CSV | Quote-site terms bar redistribution; treated as unlicensed | Private only | As accurate as typed date |
| Consensus (forward EPS, revenue, analyst count) | none today | typed snapshots from the user's own subscription; paid vendors (FMP, Finnhub, LSEG, FactSet and others) have unverified terms | Unknown; assume private-only | Private only | Only if snapshots are saved when captured |

No paid data is assumed. MVP runs on SEC data plus typed quotes.

### Design
- `engine/valuation/snapshot.py`: `build_snapshot(ticker, as_of)` returns `price{value,date,source,license_class,age_days,status}`, `shares{cover,balance_sheet,fd,filed,split_basis}`, `market_cap`, `fd_market_cap`, `net_debt`, `ev`, `adv_usd_30d`, `multiples{pe_ttm, pe_5y_total, p_fcf_5y_total, fcf_yield_ttm, ev_ebitda, ev_revenue, ev_fcf}`, `percentiles`, `consensus{analysts, eps_fy1, eps_fy2, basis, captured_at}`, `flags[]`, `licensed[]`. Status per field: `ok, stale, unavailable, conflict`, each unavailable with a reason code.
- `engine/ingestion/market_data/quality.py`: `check_price` flags `stale` (7 days), `zero_volume_run` (>3 sessions), `unflagged_split` (>40% close jump with no factor), `typed_vs_provider` (>10%, gives `PRICE_CONFLICT`, neither used until resolved), `cap_vs_crosscheck`, `cover_vs_xbrl_shares` (>5%).
- `engine/valuation/normalise.py`: five-year series as of a date, shared with the pillar `annual.py` (built once, here and in item 6's fundamentals additions): mean net income, mean FCF, ROIC inputs, split-adjusted share CAGR, and `contract_swing` (change in net contract liabilities from the contract asset/liability cash-flow line; Powell reports it under the company custom tag `powl_IncreaseDecreaseInContractWithCustomerAssetAndLiabilityNet`, which the SEC companyfacts API does not include, so the engine must read the filing's financial statements (R pages or the XBRL instance) to see custom-tag lines like this). Five-year figures require all five fiscal years, otherwise NA (`FY_HISTORY_SHORT`).
- `history.py`: add `ev_fcf` and median series so "valuation below its own median" (O2) can use a median; add all new keys to `PRICE_DERIVED`.
- `refresh.py`: add `consensus` (manual) and `snapshot` datasets; update `test_table_has_every_dataset_and_cadence`.
- Formulas: `market_cap = close x shares` (existing rule, unchanged); `ev = fd_market_cap + debt + noncontrolling - cash - short-term investments` (existing). Five-year P/E and P/FCF follow v1.0: market cap / average annual total net income or FCF (not price over average per-share figures).
- Scoring plug-in: `score.py _valuation_core()` reads the snapshot; `price.status != ok` gives points None (unknown), as today. The existing 30 valuation points are not reduced.
- CLI: `python -m engine.valuation.snapshot --sector datacenter --provider tiingo|csv [--tickers POWL,PKE] [--as-of DATE] [--private]`; `python -m engine.valuation.refresh --sector datacenter --dry-run`.

### Outputs and evidence classes
`sectors/<sector>/data/valuation_snapshot.json` (public view: SEC-derived fields and `withheld: price data private`) and the private twin. Prices and consensus carry `source_kind` market_data/consensus and a date; multiples are `calculated`; normalisation choices are `hypothesis` until backtested.

### Edge cases and failure modes
No key: status `no_key`, typed quote fallback, SEC-only fields still computed. Proxy blocks the host: stale cache marked with `age_days`. Splits: share jump with no factor leaves share pillars NA. Dual-class, convertibles, customer warrants: reuse `history.py`; unreported instruments listed. 20-F filers: IFRS fallback for revenue only; other fields NA. Negative or tiny FCF: yield shown, P/FCF fails or is NA per pillar rules. Working-capital swing (Powell): shown as flag and sensitivity next to the scored value. Delisting: last price kept with `delisted` flag, never forward-filled. Rate limit: dataset marked `partial`.

### Tests and acceptance criteria
New: `test_snapshot.py`, `test_price_quality.py`, `test_normalise.py`; extend `test_public_files.py` and `test_market_data_v2.py`.
- stale price marked and scored unknown; no-key snapshot uses typed quote and SEC fields; unflagged split flagged not adjusted and share pillars NA; typed-vs-provider conflict blocks scoring; cover vs balance-sheet mismatch flags; five-year series needs all five years; contract swing fixture (OCF $433.7M, capex $18.5M, swing +$284M, flag set, scored value unchanged); per-share series split-adjusted (3-for-1 fixture); every new price-derived key in `PRICE_DERIVED`; `quotes.csv` quote-site rows absent from tracked files; snapshot `--as-of` uses only facts filed by the date.
- Acceptance: a run for the 8 priority and anchor tickers (the priority six, KLA, Teledyne) with a key gives zero silent defaults and a reason for every unavailable field; 100% of price-derived fields absent or withheld in public files; for three hand-checked companies including POWL, market cap matches price x cover count within 0.5%.
- The Powell filing check is owned by the pillar section (named deliverable there); item 1 consumes its result.

### Dependencies
Feeds items 2, 4 (needs `--as-of` and delisted coverage), 5 (filing triggers snapshot refresh), 7 (consensus store), 9 (daily prices). Item 3 supplies the universe to price.

### Phasing and effort
1. MVP (M): `snapshot.py`, `quality.py`, `normalise.py`, `quotes.csv` move and exemption removal, tests; no key needed.
2. (S) User adds the Tiingo key (via `request_credential`, never in chat); delisted-ticker pilot of 40 names first; first real run for the priority six plus KLA and Teledyne.
3. (M) Daily refresh, partial-run handling, crosscheck report.
4. (M) Point-in-time price store and `valuation_at(as_of)` for item 4 (moved forward, it gates the backtest).
5. (S) Typed consensus CSV; (L) paid feed only after licence reading.

## 2. Reverse discounted cash flow valuation

**Deprioritized (pivot, 2026-12-12).** No new work is scheduled. `reverse.py` and `scenarios.py` stay with their tests; `dcf.py` and `reverse_dcf.py` are not built. O7 and O8 stay NA, as before (no forecast). For now item 7's expectations gap answers "what does the market already expect". The design below is kept unchanged so work can resume.

### Goal
Two views of value. (a) The five-year bear/base/bull FCFF DCF defined by pillar O7/O8 gives intrinsic value, margin of safety and expected return. (b) A reverse DCF shows what growth and margins today's price already implies, compared with history, backlog and the internal forecast.

### What exists today
`engine/valuation/reverse.py` (`required()`, `grid()`: future market cap needed, no discount rate), `scenarios.py` (`scenario()`, `reverse()`: 2030 EPS and value at exit P/E 10-25, target-return based), candidate bear/base/bull records, `fundamentals.py`, `backlog.py`, `score.py` (`future_earnings()`, valuation worth 30 points of the 100-point investment score), `momentum.py` (private, judgement). Gaps: no discount rate, terminal value, EV-to-equity bridge, intrinsic value, margin of safety or expected return; nothing solves for implied growth.

### Data sources
Item 1 snapshot (price-derived: private), SEC XBRL and filings (public, PIT by `filed`), backlog and capacity records (items 5/6), management guidance (`management_projection`), consensus (item 1 store, private), assumptions in `research/valuation/assumptions.json` (new, tracked, hypotheses).

### Design
**Module 1: `engine/valuation/dcf.py` (O7/O8, v1.0).** Per case (bear, base, bull): five explicit years of `FCFF_t = NOPAT + D&A - CapEx - change in working capital`; `TV = FCFF_6 / (WACC - g)`; `EV = sum_{t=1..5} FCFF_t/(1+WACC)^t + TV/(1+WACC)^5`; equity = EV + cash and nonoperating investments - debt - noncontrolling interests - other claims (pensions, customer notes from `contracts.json`); divide by fully diluted shares. Guard: WACC - g at least 4 percentage points, else `DCF_INPUT_MISSING`. One shared EV-to-equity bridge function used here, in reverse DCF and in snapshot.
`expected_return_5y` uses the O8 definition exactly: exit price = sustainable year-five EPS x min(historical median exit P/E, 18); `((Price_5 + dividends_1..5)/Price_0)^(1/5) - 1`. Worked examples are tests: from $10: $15 = 8.4% fail; $20 = 14.9% fail; $25 = 20.1% pass; $30 = 24.6% pass; $50 = 38.0% pass; tripling needs 24.57%/yr; price 75 vs value 100 = 25% pass; 85 = 15% fail; 110 = -10% fail.
**Forecast file (owned by item 2):** `research/forecasts/<ticker>.json`, private by default, with `as_of`, never overwritten (new dated file or version), every driver having `source`, `evidence_class`, `source_kind`; must model backlog conversion, capacity, pricing, margins, expenses and dilution (field-list check); `review_status` = `unreviewed | reviewed`. Until a second reviewer marks it `reviewed`, O6/O7/O8 are NA with `FORECAST_UNREVIEWED`. If more than half of base-case revenue growth rests on `hypothesis` drivers, status is `research_candidate`, never "undervalued". This is deliberate: it means zero companies can rank at first (see Risks).
**Module 2: `engine/valuation/reverse_dcf.py`** (pure functions, auxiliary): ten-year two-stage model, growth fading linearly from `g1` to terminal 2.5%; `implied_growth` by bisection on [-20%, +80%] reporting the equivalent five-year revenue CAGR; `implied_margin`; `implied_years_of_growth`; sensitivity grid (8/10/12% rate, 2/2.5/3% terminal) with terminal share flagged above 75%; refuses `r <= g_T`; no solution returns the bound reached and `no_solution`. It does not feed any pillar.
**Bottleneck factory-economics overlay:** owned by item 6 `factory.py`; item 2 consumes its output as a scenario input, tagged `hypothesis`. See the worked example under item 6.
**Scoring weights v2:** not computed here. The 25-point block from the earlier draft is removed; v2 exists only as the secondary lens in the pillar section. The existing 30-point valuation criterion stays.
- CLI: `python -m engine.valuation.dcf --ticker POWL --explain`; `python -m engine.valuation.reverse_dcf --sector datacenter --tickers POWL,PKE [--private]`.

### Outputs and evidence classes
Per company: `scenarios.{bear,base,bull}` with `value_per_share` and `drivers[]` each tagged; `margin_of_safety`, `expected_return`, `implied` growth/margin: `calculated`, licensed, private only. Intrinsic values per share are private as well, since a reader with a public price could compute the margin of safety (resolved toward private; Decision 17). Public site may show the assumption list and driver table without per-share values. Output is research, not investment advice.

### Edge cases and failure modes
Negative or near-zero FCF: start from normalised margin; if still negative, `implied_margin`. Peak margins: show a mean-reversion case at the five-year average. Stale net debt (300-day rule in `score.py`) and share-count uncertainty: per-share value NA, EV-level shown. Acquisitions or recasts: use the post-break comparable window. Backlog with acquired or cancellable orders: organic only, else `hypothesis`. Micro-cap beta unreliable: fixed WACC grid, no CAPM from prices. Overlay above capacity is capped and reported as an error.

### Tests and acceptance criteria
`tests/test_dcf.py` and `tests/test_reverse_dcf.py`: hand-computed DCF including terminal value and the WACC - g guard; O7/O8 worked examples; reverse/forward round trip within 0.1%; monotonic implied growth; no-solution bound; rate guard; terminal share flag; negative FCF path; dilution scaling; hypothesis-driven gap is `research_candidate`; pillar NA without consensus or with unreviewed forecast; public view holds no implied growth, margin of safety, expected return or intrinsic value; `as_of` uses only facts filed by the date.
Acceptance: reverse and forward agree within 0.1% on 20 synthetic cases; for POWL the normalised-FCF sensitivity shows a lower margin of safety than trailing FCF and names the contract swing (verified in Powell's FY2026 10-K, accession 0000080420-26-000143, cash flow statement R9.htm: +$284.2M); zero untagged drivers.

### Dependencies
Item 1 (required), item 6 (factory output, capacity), item 7 (base EPS vs consensus), item 4 (calibration of defaults only; none in v1.0).

### Phasing and effort
1. (M) `dcf.py`, forecast file, review flow, O7/O8 tests. 2. (M) `reverse_dcf.py`, CLI, tests, priority six. 3. (S) licensing wiring and private-page panel. 4. (M) scenario sources (history, backlog conversion, guidance, overlay). 5. (L) any recalibration after the backtest becomes v1.1.

## 3. Cross-industry supplier discovery

**Pivot (2026-12-12): rescoped, lower priority.**
- Anchors become the research-queue companies. `anchor suppliers` and `reverse` run on a queue company to find, in filings, the suppliers it names and the filers that name it as a customer; these are inputs to items 11, 14 and 15.
- Everything found from a queue anchor is `discovered_via: queue_neighbour` (an anchor's finds inherit the anchor's own `discovered_via`). It is written to `private/` (membership rule), never promoted into the public chains, and never counts toward the intersection.
- Each queue company is placed in the existing chains by CIK lookup across chain makers and the parts datasets (a lookup, not a new maker row).
- No new chains are built (item 10 is deprioritized).
- The KLA and Teledyne runs shrink to one depth-1 `anchor suppliers` run each, without `promote`, in Build order phase 4, so supply-chain discovery keeps finding companies of its own. Their finds are `discovered_via: anchor` and count toward the intersection.
- The small-float universe is paused; the design below stays.

### Goal
From a named anchor company (KLA, Teledyne) find the smaller listed companies that sell parts, materials or tools into its products; run discovery once across all chains; keep a separate research universe for the original $20M-$500M public-float strategy.

### What exists today
`engine/discovery/recursive.py` (`discover_sec`, `expand` via `inputs_in`, `FLOOR = 4`, `is_dropped`, `small_caps(c, cap=2e9)` ranking by `market_cap_usd`, which is price-derived), `parts.py` (parts files with `public_float_usd`, `in_universe`, `new_to_engine`, triage), `product_search.py`, `sec_search.py`, `confirm.py`, `quality.py`, `candidates.py`, `customer_investments.py`, `connections.py`. Chains: ai-chips, optical, cooling, electrical-distribution, gas-turbines (datacenter sector folder), aero-engines (aviation), rare-earth-magnets (materials). KLA is in the datacenter universe; Teledyne is in no universe file. Gaps: no "start from company X" command, no ranked supplier list per anchor, searches repeated per chain, size filter on market cap, no small-float universe file, non-SEC makers only through research imports.

### Data sources
EDGAR full-text search and filing documents (free, public, PIT by filing date; indexed years and result caps to confirm), `data.sec.gov` submissions and companyfacts including `dei:EntityPublicFloat` (a filed number, public), research agents for non-SEC makers (claims with links). Paid supplier-relationship databases: not used, no licence path named.

### Design
- `engine/discovery/anchor.py`: `suppliers --ticker KLAC [--depth 2] [--forms 10-K,10-Q] [--years 3]` writes `research/anchors/KLAC.json` and `.md`; `reverse` finds EDGAR filers naming the anchor as customer (reuses `sec_search.search`); `promote KLAC --chain ai-chips` adds proposed nodes and makers via `recursive.add_node/add_maker`.
- Extraction: sentences with input cues plus sole/single-source and supplier-concentration rules; rows `{anchor_cik, input_phrase, supplier_name, supplier_cik, ticker, passage, form, accession, filed, accepted_at, cue, evidence_class, concentration_flag, segment}`; names resolved with `recursive.resolve` and `_same_company`, otherwise `unresolved`; new inputs become proposed child nodes with the existing stop rules; depth 2 repeats on SEC-filing suppliers passing the float filter; cap 60 candidates per anchor.
- `python -m engine.discovery.cross search --phrase-set all` searches each normalised phrase once and fans out to every chain with it.
- Universe: `python -m engine.discovery.universe build [--float-min 20e6 --float-max 500e6]` writes `research/universe/small_float.json`, one row per CIK using the shared float record (`float_usd`, `float_date`, `float_source`), SIC, ticker, parts, `confidence`, `new_to_engine`, `last_seen`, `float_state` in {`in_range`, `out_of_range`, `float_stale`, `float_unknown`}. It is a separate research universe, not a gate inside the pillars: out-of-range and stale companies still get a full pillar evaluation (O5 fails or is NA). Stale uses the shared 456-day constant and means "flag", not "exclude". A company that grew into range is missed until its next 10-K; documented.
- Row additions: `discovered_via[]`, `sectors_seen[]`, and structured qualification fields (see Pillar section schema): item 3 fills `qualified_low/high`, `list_complete`, `months_low/high` where passages state them; it does not define its own schema.
- `connections.compute` gains anchor links marked `hypothesis`. Site: `web/app/anchors/[ticker]` with public data only; market cap columns only on the private page.
- Conglomerates (Teledyne): keep the segment word when the passage has one, else `segment: unknown`.

### Outputs and evidence classes
Anchor says it buys X from a named supplier: `verified` for that statement only (not that the part is scarce). Supplier's own filing says it makes the part: `verified`. Research claims without a primary source read, unresolved names, automatic cross-chain links: `hypothesis`. Nothing becomes a candidate here; it enters `candidates.py` after existing review.

### Edge cases and failure modes
Parent versus subsidiary float; non-SEC suppliers (`unresolved`/`non_sec`, to research queue); name collisions need legal-name match; suppliers that compete with the anchor labelled `peer`; no 10-K yet means `float_unknown`; shells and financials dropped via SIC filter; search volume capped and cached; re-runs idempotent; EDGAR search caps recorded when hit. Recall is unmeasured until the first test.

### Tests and acceptance criteria
Offline fixtures in `tests/fixtures/anchor/`: named supplier from sole-source sentence; customer-side sentences ignored; segment tag; unresolved stays unresolved; promote idempotent; dropped maker not re-added; depth-2 stops at floor and filter; float boundaries (20e6 and 500e6 inclusive, missing float unknown, stale flagged); universe uses float not market cap; cross search runs each phrase once; connections mark anchor links `hypothesis`; public files hold no licensed fields.
Acceptance: on KLA and Teledyne every row has passage, accession, filing date and form; at least 20 candidates per anchor with at least 80% correct in a hand check of 20 rows (targets are hypotheses); recall check against fab-tool inputs already in `sectors/datacenter/parts/ai-chips.json`; second run byte-identical; universe reproduces existing `new_to_engine` companies in range.

### Dependencies
Not blocked by item 1. Item 5 can refresh anchors on new filings. Items 6 and the pillar section consume qualification fields. Item 10 reuses everything. Item 11 runs `anchor suppliers` with a customer as the anchor and `reverse` to link customers to suppliers.

### Phasing and effort
1. (M) `anchor suppliers` for KLA depth 1, JSON and Markdown, no chain writes. 2. (S) `reverse`, `promote`, Teledyne. 3. (M) universe build and site filter. 4. (M) cross-chain search and anchor links. 5. (M) depth 2, segment tags, qualification fields. 6. (S) site anchor page. 7. (L, later) non-SEC suppliers only if a source with a clear licence is named.

## 4. Point-in-time history store and backtesting

**Pivot (2026-12-12).** User priority 2: "preserve exactly what we knew on each date". Item 4 now starts with the point-in-time store (Design, first bullet; phasing step 0), which items 1, 9, 12 and 13 write to and every as-of reader uses. The backtest phases follow later (Build order phase 5), in the order 1, 7, then 2-6, because phase 7 (the retrospective test) is the only route to an answer within months and needs only phase 1. Item 4 also hosts priority 10's per-signal study and the retrospective test of book B's rule (item 9, P9). It takes over the point-in-time parts of item 1 (`snapshot --as-of`), item 5 (`accepted_at`), item 6 (the append-only series) and item 9 (the hash-chained ledger and public heads) as one shared primitive; those items keep their own logic.

### Goal
Show with dated evidence whether the screens would have beaten benchmarks in past shortages, and whether the full strategy beats a simple backlog-growth screen, including losers, takeovers, bankruptcies and costs. Every input must be what was knowable on the day. Before that, keep a write-once, dated record of what the engine and the user knew on each date, so the backtest and the paper books can prove it.

### What exists today
No backtest code (`README` phase 8 not started). Useful base: `fundamentals.facts_as_of`, `fundamentals_as_of`, `structural.build()` (events with `date`, `filed`, `kind`; `comparable_since`, `possible_breaks` take `as_of`), `history.market_cap_series()`, `backlog.CRITERIA`, `licensing`. Gaps: `filed` is a date not an acceptance time; `history.point()` uses quarter-end price with fundamentals filed up to six weeks later (not tradable); no `valuation_at(D)`; `structural.filings()` reads only about the latest 1,000 filings; `records.json` is one snapshot (2026-12-11, 184 companies, 83 without measure, only 3 measure dates before 2025); `confirmed_suppliers()` uses today's chain files; `judgments.json` and chain research contain hindsight; CSV provider drops dividends. Pivot facts: import overwrites a company's record in `records.json`; cached submissions and companyfacts are overwritten after a day, so no vintages are kept; `acceptanceDateTime` is present and UTC in submissions JSON (checked on three cached filings) but `structural.filings()` drops it; `private/` (119 files at the pivot) exists only in this container, with a downloadable backup to the user after each change since 2026-12-12 (Decision 30); the public repository's git history (114 commits on main) is a dated archive of public files only.

### Data sources
SEC XBRL facts and submissions (free, public, PIT by `filed`; freeze one snapshot per run in a manifest), EDGAR quarterly form index for the dated universe (reachability from the cloud session untested), full-text search with date range (to verify), historical backlog extraction (LLM, `--dry-run` first), price history including delisted names and benchmark ETFs from 2018 (licensed, private only; no key today; Tiingo delisted coverage unconfirmed; fallback options such as a delisted-inclusive bulk dataset have unverified licences), Treasury bill rate as a config constant first.

### Design
- **Point-in-time store (pivot; first deliverable).** `engine/store/snapshots.py` (`write_once`, `manifest`, `verify`), `engine/store/asof.py` (readers that take `as_of`) and `engine/store/heads.py` (public heads); see Shared foundations. Every object is bytes plus sha256 plus a manifest row (`snapshot_id`, `area`, `source`, `as_of`, `captured_at` UTC, `imported_at`, `licence_class`, `prev_hash`, `hash`). Areas: screener snapshots (item 12), consensus and price snapshots (item 1), research records and queues (item 13), decisions and ledgers (item 9), and SEC vintages (daily `company_tickers_exchange.json`, and submissions for watched CIKs, so identity and listing status can be read as of a date). Private areas live in the durable store (Decision 30); `research/heads/<area>.txt` holds each area's head line (Shared foundations: area, `as_of`, `captured_at`, source, sha256, and the row count once the providers' terms allow public counts, Decision 39), never names, ranks or values.
- **Capture check (pivot).** On every weekday, check that the expected captures exist. SEC vintages are fetched automatically; screener exports are made by hand on the snapshot day, with a reminder when one is missing (a missed Portfolio123 day cannot be re-downloaded without a data licence, to confirm).
- **Per-signal study (pivot; user priority 10).** Forward excess return by signal: item 11 verdict, item 14 industry reading, item 6 conversion measures, item 5 event categories, item 7 expectations gap, and the intersection flag. Each signal's `knowable_at` comes before the decision date. Exploratory, t > 3; groups under 15 observations are "too few to judge". It includes a Cohen-Frazzini-style shadow signal: last month's return of the SEC-filer customers named in item 11's links table, which needs customer prices and is private.
- **Retrospective test of book B's rule** (item 9, P9): R1 and S30 replayed with point-in-time ranks, as-of verdicts and prices including delisted names, over the window P9 names (default 2018-2022).

Package `engine/backtest/`: `pit.py` (decision date = first session after acceptance; guard raising if any input has `filed > date`), `universe.py` (`universe_at(date)` from EDGAR filer lists, keyed by CIK via `ticker_map.csv`; does not use today's chain files; identity and eligibility at each date come from D1's `status_at`, so companies that later delisted stay in; confirmed by the user, 2026-12-12), `signals.py`, `prices.py` (`total_return`, delisting terminal rules), `events.py`, `costs.py`, `report.py`, `run.py`.
- **Backlog history is not a new store.** It uses item 6's append-only `research/backlog/series.json`, extended with item 4's fields (`accn`, `filed`, `accepted_at`, `check_status`, `source`). One store.
- **Rule sets, named exactly.** `screen_v0` = the legacy `backlog.CRITERIA` rules (15% growth, 0.5x cover, staleness 274 days); dilution above 10% sets an informational flag, not a filter, as in `backlog.screen()` today and D1. `pillar_screen` = S1 and S2 as v1.0 (20%, 0.75x) with S4. The "simple backlog-growth screen" in comparisons is `screen_v0` and, as a second run, S1 alone; the report names which. `full_strategy` = `screen_v0` plus supplier status of a constrained node as of date, filing-only PIT valuation and balance-sheet filters, public float $20M-$500M from the cover as of date, and a mechanical price-based late-move test (private; thresholds frozen in `backtest_params.json` with hash before results are read; the name keeps it apart from exp-v1's private `params.json`).
- **Pillar mode.** Replay the pillars with `known_from`: S5, S6, S7 and any chain-research evidence are NA before their `known_from` date, so a 2021 evaluation never uses 2026 knowledge. `judgments.json` criteria form a separately reported hindsight arm, never in the headline.
- **v1.0 is frozen.** No threshold tuning on any episode. Any change creates v1.1, which is evaluated only on episodes not used to motivate it. (This replaces the earlier "tune on semiconductor and aviation, hold out three" proposal.) The earlier draft's tuning split is dropped.
- **Episodes** (`research/backtest/episodes.json`, proposals to confirm): semiconductor shortage 2020-09-01 to 2022-09-30; post-COVID aviation 2020-11-01 to 2023-12-31; transformer shortage 2022-01-01 to 2025-12-31; AI infrastructure 2023-01-01 to open; data-center cooling 2023-06-01 to open. The strategy runs monthly across 2019-2026; episodes are slices; signals outside any episode form a control slice. Because three episodes are recent or open-ended, 36-month results exist for the semiconductor and aviation episodes only; unfinished windows are `censored`, never filled.
- **Horizons** 3/6/12/24/36 months. **Benchmarks** (total return): SPY, IWM, IJR, SMH or SOXX, ITA, XLI, plus a matched control (1,000 random draws of same-universe, same 2-digit SIC, same size tercile, no signal) with permutation percentile.
- **Fills:** at the open of the first session after the decision date, as in the user's earlier backtests (Decision 32). If the next close were chosen instead, those backtests are rerun under it first.
- **Costs** (hypotheses): one-way 50 bps above $5M of daily dollar volume (`adv_usd_30d`, Shared foundations), 100 bps for $1M-$5M, 200 bps below $1M, plus 50 bps under $5/share; volume cap 10% of ADV per day; entry over 20 sessions marks `not_tradable`; sensitivity at 0x, 1x, 2x.
- **Survivorship control:** full-universe versus still-listed-only run; coverage report per decision date; if price coverage below 90% of the universe, the run is "not valid for conclusions"; names with no prices get exit `no_price` and are counted.
- **Exits:** bankruptcy last price else -100% (sensitivity -55%, figure to check before quoting); cash acquisition holds cash at the Treasury rate; stock deals follow the acquirer only if the exchange ratio is read from the filing; other delistings last price then OTC then the no-price rule; keyed by CIK; spin-offs flagged and the window excluded. Cooldown: a company re-enters at most 12 months after its last entry.
- **Statistics:** n, mean, median, 5% trimmed mean, hit rate versus each benchmark, worst decile, cluster bootstrap by decision month; under 15 observations labelled "too few to judge".
- **Full versus simple:** three groups (both, simple only, full only which should be empty); also simple screen on the wider all-filers-with-backlog universe to test whether the supply-chain map adds anything. Not beating the simple screen is a valid, reported result.
- **Failed theses:** every signal kept; later-filing tags (`backlog_fell`, `backlog_cancelled`, `dilution_over_25pct`, `going_concern`, `bankrupt`, `margin_collapse`, `price_down_50pct`) used for analysis only.
- **Per-pillar view:** forward excess return by pass, fail and NA as three separate groups. Whole-pillar-system backtest (the 24-pillar overall score and bands against benchmarks) is a named deliverable in phase 5. Not testable honestly now: O1, O4, O6 (no consensus history), S5-S7 and S8 before `known_from` (hindsight), O7/O8 (need item 2 with point-in-time forecasts).
- CLI: `python -m engine.backtest.run --strategy simple|full|pillars|hindsight --start 2019-01-01 --end 2026-12-01 --horizons 3,6,12,24,36 --cost-mult 1 --private`; `--coverage`; `report --private`.

### Outputs and evidence classes
Signal inputs `verified` (backlog extractions only when `check_status` ok or corrected; unchecked extractions form a separate stratum). Returns, intervals `calculated`. Public: `backtest_params.json`, `episodes.json`, `ticker_map.csv`, signal ledger with filing-derived inputs only. Private: results, failures, coverage (`licensing.write_split`). Reports state that past episodes do not predict future ones.

### Edge cases and failure modes
After-close acceptance goes to next session (cut-off per form to confirm); restatements handled by `filed <= date` with a test; missing backlog disclosure is missing-not-at-random and reported as share of universe with usable backlog; LLM look-ahead limited to quoted figures verified against filing text; bankruptcy events before the last 1,000 filings need the extended `structural.filings()` (prerequisite from item 5); overlapping episodes handled by cluster bootstrap; SEC pacing.

### Tests and acceptance criteria
`test_backtest_pit` (no row filed after decision date; after-close entry; restatement does not change earlier signal), `test_backtest_universe` (delisted company present before delisting; not today's chain files; coverage under 90% invalid), `test_backtest_returns` (split and dividend total return; reverse split; censoring), `test_backtest_delisting`, `test_backtest_costs`, `test_backtest_signals` (full subset of simple; judgments excluded from headline; S5-S7 NA before `known_from`), `test_backtest_licensing`, `test_backtest_stats`. Checks: a 20-name fixture reproduces hand-computed excess return to 0.01 percentage points; identical results from identical snapshot and params; survivorship control prints a difference; pilot of 40 known delisted tickers at least 90% priced. Pivot: `test_store_snapshots` (write once; refuse an overwrite; the hash chain detects a one-byte edit; heads match the manifest) and `test_store_asof` (a reader never returns a row captured after the as-of date).

### Dependencies
Store: Decision 30 only (answered in principle; until the durable store exists, a backup after each change), no price key. Backtest: item 1 (hard: prices, delisted coverage, `valuation_at`), item 5 (acceptance times, old filing pages), item 6 (backlog series), item 3 (dated universe; simple screen on all filers runs without it), pillar `known_from`; item 2 for O7/O8 later; items 7, 8 and 11 as later signals.

### Phasing and effort
0. (M, pivot) The point-in-time store: write-once primitive, hash-chained manifests, public heads, as-of readers, SEC vintages, capture check; no price key; Build order phase 1. 1. (M) PIT, universe from EDGAR index, total return, delisting, costs, `screen_v0` on XBRL RPO only, one episode, coverage report, tests; needs key and pilot. 2. (L) historical backlog extraction for about 60 mapped companies, dry-run first. 3. (M) full strategy, late-move test, float filter, full-vs-simple, failure tags. 4. (M) five episodes, matched control, cost sensitivity. 5. (M) pillar mode and whole-system backtest; v2-weights lens comparison. 6. (M) public methodology page and ledger; the private results page (`/backtests`), including an import of the user's Portfolio123 backtest exports (licensed, private). 7. (M, pivot) The per-signal study and the retrospective test of R1 and S30 (item 9, P9); needs prices including delisted names. Run order: 0, 1, 7, then 2-6; phase 7 needs only phase 1's prices and history, not the backlog extraction, episodes or pillar mode.

## 5. Automated daily SEC filing monitoring

**Pivot (2026-12-12).** User priority 4.
- The watchlist starts from the ranked universe (Decision 41, answered by the user): first the top 10 of the latest snapshot and their customers, competitors and suppliers; then every other CIK in the latest snapshot and the other queue companies' customers, competitors and suppliers (items 11, 14 and 3); then the existing union below.
- Membership must not show in public output (membership rule). Events for CIKs watched only because they are ranked, or added only as neighbours of queue companies, go to a private log (`private/research/monitor/filing_events.json`) and a private digest overlay. The public log and digest cover the public union as before.
- Document reads (the 40-a-run budget): the public log follows a rank-independent priority list (screen v0 passes, the priority six, deep dives). Reads driven by rank go to the private log only, where they come first: the top 10 and their counterparties, then the rest of the top 30, the intersection lane and the books' holdings, with alerts ranked by queue position.
- Daily first (Decision 41, answered by the user on 2026-12-12): monitoring starts daily, within 24 hours of acceptance, for the whole watchlist. Intraday polling of SEC's current-events Atom feed is not part of the initial scope; it is phase 6 (later).
- The private part runs where `private/` lives (Decision 30), never in the public repository's workflow.
- Identity events (Forms 25 and 15, 8-K items 2.01 and 3.01) update D1's identity record, each only the fact it shows: a Form 15 only the `reporting_status`; a Form 25 or an 8-K item 3.01 only the listing of the class it names, and `listing_status` only when that class is the equity; an 8-K item 2.01 (a completed acquisition or disposition) is cited as evidence and changes neither fact on its own. A Form 15 never delists and a Form 25 never ends reporting (D1; confirmed by the user, 2026-12-12). Each new event for a CIK with a research record triggers a rebuild of the record sections it affects (item 13).
- `acceptanceDateTime` is confirmed present and UTC; step 1 still has to read it into `structural.filings()`.
- The site page is `/signals`, the dashboard's Signals page, which replaces the planned `/filings`. Its public heading is "Filing events".

### Goal
Each business morning learn which watched companies filed what, store each filing once, flag what matters (backlog, offerings, auditor change, late filing), and produce a short digest; trigger refresh of only the stale datasets.

### What exists today
`valuation/refresh.py` (`DATASETS`, `get_submissions`, `latest_filings`, `is_new`, `due`, `plan`; only valuation datasets self-run; `companies()` reads only `discovered.json`; no filing record, no alerts), `structural.filings()` (has `items`, `doc`, `accn`, no acceptance time), `http.fetch` (cached, rate-limited; submissions expire after one day, so use `max_age=0`), `evidence_docs.recent_8k()`, `filing_text.to_text()`, `commitments.py`, `passages.py`. No `.github/`, no `vercel.json`; `web/next.config.ts` lists shippable files.

### Data sources
EDGAR daily index `Archives/edgar/daily-index/<year>/QTR<n>/form.<YYYYMMDD>.idx` (filing date only; publication time to test), `data.sec.gov` submissions with `max_age=0` (acceptance time, 8-K items), current-events Atom feed (intraday, optional), full-text search (phrase checks), filing documents (cached forever), quarterly full-index (back-fill). All free and public.
Forms: 10-K/10-Q/20-F/40-F/6-K and amendments trigger periodic refresh; 8-K by item (2.02, 1.01, 1.02, 2.01, 2.03, 3.02, 3.03, 4.01, 4.02, 5.02, 7.01, 8.01, 9.01; confirm item list against the current form); S-1, S-3, S-3ASR, 424B2/3/5/7, S-8 for dilution; NT 10-K and NT 10-Q late-filing risk; Forms 3/4/5, SC 13D/G, 13F-HR passed to item 8; DEF 14A stored only.

### Design
- Cheap broad check (daily index, one request per business day) then narrow check (submissions only for companies with a hit, about 5-40 requests/day), plus a weekly reconciliation over all watched CIKs (about 3 minutes at 7 requests/s).
- `engine/monitor/{watchlist,daily_index,events,alerts,run}.py`; watchlist is the union of item 3's universe file, `sec_edges.json`, `discovered.json`, `records.json` names and the customer CIKs in item 11's `research/demand/customers.json`, deduplicated by CIK; delisted companies kept as `inactive` so a final Form 15 or 25 is recorded.
- Event log (global, keyed by accession): `{accession, cik, ticker, form, items[], filed, accepted_at, report_date, primary_url, index_url, is_amendment, amends, source, category, priority, observed_at, status, flags[]}`; `observed_at` is when we saw it and is not point-in-time truth. All fields `verified` except `category`, `priority`, `flags` (`calculated`).
- `structural.filings()` gains `accepted`, `size`, `isXBRL`, `isInlineXBRL` (additive) and reads `filings.files` pages.
- `refresh.py`: new `filings_from_events()` with the same shape as `latest_filings()`; `main()` uses events when newer; `due()` unchanged. Add `filing_events` to `DATASETS` only with the pinned-set test updated.
- Algorithm: advance a watermark day by day; a missing weekday file does not advance the watermark for today/yesterday, and older gaps are treated as holidays only if a known US federal holiday, else logged for reconciliation; merge idempotently by accession; fetch up to 40 high-priority documents per run, regex flags first (`backlog`, `book-to-bill`, `at-the-market`, `sales agreement`, `substantial doubt`); write atomically.
- Alert rules (to tune): results, backlog language with a dollar figure, agreements (1.01/1.02), dilution filings, going-concern/non-reliance (4.02), auditor change, late filing: high; leadership change: normal; proxy: low. Digest shows `verified` facts with link and accession, never "buy", priority companies first (backlog screen passes and the research-priority six).
- Scheduling: see Shared foundations. Recommendation: GitHub Actions collector, Claude scheduled task for interpretation, local private overlay later.
- CLI: `python -m engine.monitor.run --sector datacenter [--dry-run] [--since DATE] [--reconcile] [--tickers POWL,PKE]`.
- Site: `getFilingEvents()` in `web/lib/data.ts`, `/signals` page (pivot; was `/filings`), strip on `web/app/backlog/[ticker]/page.tsx`, entry in `next.config.ts`. Private page may add price reaction.

### Outputs and evidence classes
`research/monitor/filing_events.json`, `research/monitor/digest-<date>.md/.json` (public); an LLM summary, if added, is `hypothesis` until checked. No licensed value.

### Edge cases and failure modes
Missing index file; SEC block page (non-zero exit, watermark not advanced); multiple CIKs and ticker changes; amendments stored with `amends`, full refresh only when financials restated; filings under filer-agent CIK (reconciliation catches); after-cut-off acceptance dated next business day, store both `filed` and `accepted_at`; 8-K without items classified `other`; idempotence and `concurrency`; workflow disabled after inactivity (digest warns after more than 3 business days without a run; the inactivity rule is to verify); public logs.

### Tests and acceptance criteria
`tests/test_monitor.py`: daily index column parse (names with spaces); watchlist union dedupes by CIK; events idempotent (byte-identical); watermark does not skip a missing weekday; weekend skipped; `--since` back-fill without duplicates; amendment links to original; 8-K items classified; dilution filings high priority; acceptance time kept (and `test_market_data_v2` still passes); refresh uses events when newer without calling submissions fetch; User-Agent header set as in `http.py`; events and digest pass the public scan.
Checks: fewer than 100 requests per normal run; reconciliation finds 0 missed accessions on a clean week; one past week replay finds every 10-K, 10-Q and 8-K that submissions list for the watchlist; under 24 hours from acceptance to digest (the same day for CIKs polled intraday, once phase 6 adds polling). Pivot: the public log, digest and document reads are identical with and without a snapshot present.

### Dependencies
Required by 4 (acceptance times), 8 (ownership events), 6/7 (text triggers), 9 (thesis checks), 11 (customers' results 6-Ks and 10-Qs, `knowable_at`), 13 (record refresh on new events). Item 1 only for the optional price-reaction overlay.

### Phasing and effort
1. (M) watchlist, daily index, events, classification, digest, `structural.filings` changes, tests, local CLI. 2. (S) refresh reads events; `next.config.ts`; `/signals` page; the private priority set read first, daily: the top 10 and their counterparties, then the rest of the top 30, the intersection lane and the holdings (Decision 41). 3. (S) Actions workflow. 4. (M) text fetch and flags; `commitments.py` on new 8-K exhibits. 5. (M) scheduled-task LLM review. 6. (S/M later) Atom intraday polling (not in the initial scope, Decision 41), private price reaction, Vercel Ignored Build Step.

## 6. Backlog conversion, capacity and utilization

**Pivot (2026-12-12).** User priority 8: when orders become revenue and cash. Conversion comes first: the series, the measures and a new conversion-to-cash measure (Design, step 2). Capacity facts, the project tracker and the factory model come later (phases 2, 3 and 5 below, unchanged, lower priority). The universe changes from confirmed chain suppliers to the research queue plus the chain suppliers: `backlog import` and the series accept any CIK. Today extraction runs only for `backlog.confirmed_suppliers()`, so ranked companies outside the chains are never examined, one reason the user's overlap is 0 in the top 50. Public series rows come from a fixed schedule over every backlog record and chain supplier, whatever the ranking says. Rows imported because a company is in the queue go to a private series (`private/research/backlog/series.json`, same schema, read together with the public one by `as_of_view` where `private/` exists), even for companies already public (membership rule).

### Goal
For each confirmed supplier of a constrained part, show how full its factories are, whether it is adding capacity, and when relief arrives; produce the backlog measures table and a factory-economics model, each figure with filing, date and evidence class.

### What exists today
`backlog.py` (`headline`, `headline_growth` with 330-400 day pairing, `analyse`, `screen`; `import_files` overwrites a company's record), `research/backlog/records.json` (184 companies; measure counts backlog 112, rpo 98, bookings 8, firm_backlog 4, total_backlog 7; 15 with book-to-bill; capacity_signals are quotes without numbers, 92 companies none), `sectors/datacenter/site/backlog.json` (183 companies; 12 pass, 58 watch, 113 fail), `deepdive.py` capacity blocks (free-text signal kinds), `fundamentals.py` (`quarter()` finds only 80-100 day periods so Q4 is never produced; no PP&E, CIP, depreciation, inventory, contract liabilities), `contracts.py`, `scenarios.py`, `commitments.py`, `passages.py`, `llm_classify.py`, `score.py` (capacity criterion of 15 points is a hand judgement), `echo.py` permits. Gaps: no backlog time series, no capacity numbers, no acquired-backlog or cancellation fields beyond a flag, no point-in-time store.

### Data sources
SEC 10-K/10-Q/8-K text (free, public, PIT by acceptance time; backlog is not required quarterly so gaps are shown as gaps), XBRL companyfacts (PP&E, CIP, depreciation, capex, inventory, contract liabilities, RPO; no standard backlog tag known, so text extraction), submissions (acceptance time to confirm), full-text search, optional context only: Federal Reserve G.17 and Census M3 (public, revised data so label vintage; hosts not allowed in the cloud proxy today; series codes to confirm). Not planned: transcripts, satellite or job-posting data (no licence path). Anything divided by price, market cap or consensus is licensed and private.

### Design
1. `engine/valuation/backlog_series.py` (owner of the single point-in-time backlog store): append-only `research/backlog/series.json`, one row per `(cik, measure, scope, period_end, vintage)` with `value, currency, next12m_share, acquired_backlog, acquired_note, accession, url, quote, class, supersedes`, plus item 4's `filed`, `accepted_at` (knowable_at), `check_status`, `source`. `as_of_view(series, date)` returns only rows knowable by the date. Needs `shares` paired at each backlog date (store split-adjusted diluted weighted shares and cover shares with the row) for S4.
2. `engine/valuation/backlog_measures.py`: one function per measure, used everywhere (see glossary). Table: book-to-bill (TTM; derived flagged); backlog / TTM revenue; `backlog_to_consensus` (private); revenue beyond opening backlog (median and range of past four-quarter windows; implied next-12-month revenue public; surprise vs consensus private); quarterly acceleration (needs three quarters); backlog gross-profit estimate (TTM, lowest-of-eight-quarters and best margin cases); organic backlog growth (None when acquisition effect is unquantified); cancellation exposure tier with sensitivity at 0/25/50% cancelled; capacity utilization. Public outputs in `sectors/datacenter/site/backlog_measures.json`; private twin adds consensus-based fields. **Conversion to cash (pivot):** contract liabilities against backlog; receivables days (year-end receivables / revenue x days in the period); operating cash flow / net income over the TTM and over three years; and revenue beyond opening backlog (above). Each is `calculated` from `verified` inputs, with `knowable_at`, and NA with a code when an input is missing.
3. `engine/extraction/capacity_facts.py`: rules first, LLM only for unsettled passages (dry-run, per-run budget about $5, `PROMPT_VERSION`, labels keyed by accession and offset). Controlled `fact_type` list: `utilization_pct, capacity_units, capacity_area_sqft, shifts, headcount, lead_time_weeks, allocation_or_sold_out, expansion_announced, expansion_online, expansion_delayed, capex_planned, qualification_months`; `qualified_competitor_count` and `list_complete` facts are filled here and by item 3 into the pillar schema. Each fact: value, unit, scope, site, period, `knowable_at`, accession, URL, quote, class.
4. `engine/valuation/capacity.py`: capacity state (utilization stated or proxy, constraint type, pending expansion, months to relief, confidence, missing reasons) and project tracker (status history keeps old expected dates so slippage is measurable). Proxies (asset turnover against own best year, CIP / net PP&E, capex / depreciation, revenue per sq ft) are `calculated`, labelled proxy, excluded from pillars and verified counts; no stated figure and no proxy gives None.
5. `engine/valuation/factory.py` (pure functions, owner of the bottleneck economics; item 2 consumes it). Steps: revenue per unit; fair-share demand growth; overflow from competitors at capacity goes to incumbents with spare capacity (new entrants cannot arrive inside a 24-36 month qualification window); our units = min(capacity after expansion online and ramped, fair share + overflow); extra revenue; extra operating profit at incremental margin; tax at the engine's 21%; extra EPS; value at the market's own multiple; capex and dilution if equity-funded; implied multiple on net income including the expansion.
6. Other changes: `fundamentals.py` adds PP&E, CIP, depreciation, inventory, contract balances, fourth-quarter derivation (annual minus nine-month year to date), built once and imported by item 7 and the pillar `annual.py`; `score.py` capacity computed when facts exist, judged otherwise; `refresh.py` datasets `capacity_facts`, `backlog_series`; site Capacity block and Measures table.

**Worked example (hypothesis class; one margin, one tax, one owner).** User inputs: market cap $180M, revenue $120M, capacity 40,000 units/yr, industry demand growth 35%, three qualified suppliers, 24-36 month qualification, +50% expansion, 12% operating margin, one analyst. Added assumptions, all stated: utilization 100% (so $3,000 per unit), equal one-third shares (industry 120,000 units), tax 21%, price flat, no net debt, capex $30M placeholder, base-case incremental margin 12% (the given operating margin) with a 25% sensitivity.

- Industry adds 42,000 units; one-third is 14,000. After a 50% expansion capacity is 60,000, so 54,000 units sold (90% utilization): extra revenue $42M, revenue $162M. Without expansion capacity is 40,000, so extra units sold are zero. Upper bound if rivals are full: 20,000 extra units, $60M.
- Today's NOPAT = $120M x 12% x 0.79 = $11.4M, so $180M is about 15.8x. Extra NOPAT at 12%: $42M x 12% x 0.79 = $4.0M (+35%); value at the same multiple about $63M; less $30M capex about +$33M (+18% of market cap).
- If the capex were equity-funded at today's price, dilution would be about 17% (30/180), so NOPAT per share rises about 16% rather than 35%.

| Case | Extra units | Extra revenue | Extra NOPAT | Value at 15.8x | Less capex $30M | Gain / market cap |
|---|---|---|---|---|---|---|
| Bear (demand fades, +7,000 units, 12%) | 7,000 | $21M | $2.0M | $31.5M | $30M | about +$1.5M (+1%) |
| Base (14,000 units, 12%) | 14,000 | $42M | $4.0M | $63M | $30M | about +$33M (+18%) |
| Base, 25% incremental margin (sensitivity) | 14,000 | $42M | $8.3M | $131M | $30M | about +$101M (+56%) |
| Bull (rivals do not expand, 12%) | 20,000 | $60M | $5.7M | $90M | $30M | about +$60M (+33%) |

Reading: the base case adds 35% revenue; whether the market already prices this is answered only by running the reverse DCF on a real price. One analyst is a neglect signal, not proof of mispricing. Real companies need net debt, interest and actual capex per unit from filings, which stay None until found. This is arithmetic on stated assumptions, `hypothesis`, not a forecast.

Powell example (from the deep dive; to verify in the 10-K): backlog $2.7B and gross margin 31.3% give about $845M estimated backlog gross profit, and about $407M on the $1.3B the company says converts in fiscal 2027. These are not profit forecasts; the company bears cost-overrun risk and new orders may carry other margins.

### Outputs and evidence classes
Capacity facts `verified` (stated number) or `hypothesis` (inference); stated plans (`capex_planned`, `expansion_announced`) are `management_projection`, as in the glossary and S5-S7; utilization `verified` if stated, else `calculated` proxy; `months_to_relief` `calculated` or `management_projection`; measures `verified` inputs and `calculated` ratios; factory model `hypothesis`. All records carry accession, URL, quote and `knowable_at`.

### Edge cases and failure modes
Never mix backlog definitions (firm, funded, RPO) in one series; rounded figures (Powell $2.7B vs $1.4B) give a rounding range; 52/53-week years and non-USD (no ratios); restatements are new vintages; acquisitions make organic growth None; derived orders flagged lower quality; a quarter without disclosure is a gap, never a zero or interpolation; "capacity" of a credit line excluded by nearby plant words; cancellable backlog (83 of 184 records flagged) always shown with its cancellation tier; unknown competitor capacity uses an equal-share default and is flagged; the factory model's 100% utilization default never feeds S5; public-file test proves no market cap, price, multiple or consensus reaches tracked files.

### Tests and acceptance criteria
`test_backlog_series` (append-only keeps old vintage; as-of excludes later acceptance; gap is missing not zero), `test_backlog_measures` (reported vs derived book-to-bill; acceleration needs three quarters; organic unknown when acquisition unquantified; gross-profit three cases with Powell inputs about $845M; cancellation tier; `backlog_to_consensus` private only; revenue beyond opening backlog uses only known history), `test_capacity_facts` (stated utilization; credit capacity rejected; LLM only on unsettled passages with mocked client), `test_capacity_state` (stated beats proxy; no evidence gives None; slippage kept; expansion input unavailable when filings not read), `test_factory_economics` (worked example: 14,000 units, $42M, extra NOPAT $4.0M, values above to within rounding; zero extra without expansion; qualification window blocks entrants; unknown input returns None with reason; output feeds `scenarios.scenario`).
Acceptance: quarterly series for all 12 companies passing the screen (the six priority names are among them) and the top 10 of the research queue, with every gap listed; 50 random capacity facts at least 90% correct and no wrong `verified` number; `as_of_view` reproduces the series on 10 past dates against EDGAR acceptance times; `score.py` capacity points computed for those 12.

### Dependencies
Item 5 (detection), item 1 (private market-cap items), item 7 (consumes the series; item 6 owns the Q4 and measure functions), item 4 (consumes the series), item 3 (qualified competitors and qualification time), item 2 (factory case), item 11 (consumes the series, the cancellation tier, contract balances, inventory and customers' `capacity_facts`).

### Phasing and effort
1. (M) series, measures including conversion to cash, `fundamentals.py` additions, import for the 12 passing companies and the backlog records (public, scheduled) and for the top 30 of the research queue (private). 2. (M) `factory.py` with example as test; Powell and AAON pilots (private). 3. (L) capacity facts and tracker. 4. (S) score integration, pillar inputs, site blocks. 5. (M) watch list; optional G.17/M3 context if hosts allowed.

## 7. Earnings expectations gap and surprise prediction

**Pivot (2026-12-12).** User priority 7: is consensus too optimistic or too pessimistic? The first output becomes an expectations-gap view per queue company: the internal revenue forecast from backlog conversion (item 6) against consensus (private) and guidance (public), with the drivers listed, labelled `hypothesis`. Consensus snapshots come first from screener exports, when they carry estimates (Stock Analysis forward estimates; Portfolio123 FactSet estimates; both to confirm on a real export). `engine/screener/consensus_bridge.py` appends them to item 1's single consensus store with `captured_at` = export time, licensed and private, and a snapshot captured after a release is rejected. The gap fills question 3 of the research record (item 13) and is a signal in item 4's per-signal study. Item 7 still depends on item 6. P(beat) and the track record follow as below.

### Goal
Before a company reports, estimate next-quarter revenue and EPS from backlog, capacity and pricing, compare with expectations, state a calibrated probability of a beat with drivers, and score every prediction against the result.

### What exists today
`fundamentals.py` (TTM revenue, margins, net income, OCF; no operating income or EPS series, no Q4), `backlog.py` and `records.json` (latest view, guidance quotes), `momentum.py` (private free-text consensus, not usable for a backtest), `refresh.py`, `deepdive.py`, `scenarios.py`, `evidence_docs.recent_8k()`. Nothing stores estimates, earnings dates or predictions. No consensus endpoint is known in the Tiingo plug-in (to confirm).

### Data sources
SEC filings (10-Q, 10-K, 8-K 2.02 with EX-99.1; free, public, PIT by acceptance time), XBRL actuals including diluted EPS, items 5/6 outputs, prices for reaction (private), consensus (weak point; the SEC does not publish it): typed snapshots from the user's own subscription (private only, per the shared consensus store); quote-site research (rough read only, not for backtest); paid vendors (unverified terms; only some carry point-in-time estimate history); company guidance (public, `management_projection`). Earnings dates are inferred from the company's own history until an announcement confirms them.

### Design
- `engine/valuation/earnings_history.py`: company-quarter table (`period_end`, `release_acceptance_time`, revenue, operating income, net income, diluted EPS, shares, guidance, backlog open/close, orders), Q4 from item 6's `fundamentals.quarter` derivation; restatements are new vintages and the first-reported actual is scored.
- Consensus plug-in code is the single store defined in Shared foundations (`engine/ingestion/market_data/consensus.py`); item 7 adds no second store.
- `earnings_forecast.py`, `surprise_eval.py`. Revenue forecast: backlog conversion at the company's own historical rate plus book-and-ship plus price effects, capped by the capacity ceiling; range from the company's own past forecast errors. EPS from incremental margin (last eight quarters), interest, tax from history, and share count. Beat = surprise above a materiality band (2% revenue, 5% EPS; hypotheses). P(beat): small interpretable logistic model, expanding window, shrinkage to 50%, pre-registered features.
- Expectation hierarchy never blended: consensus (private), guidance midpoint (public), seasonal naive (public); each statistic within one source.
- **O6 definition:** v1.0 O6 is EPS against consensus EPS, so the first version targets next-fiscal-year EPS with a basis check (GAAP vs adjusted, matching periods); revenue-only versions are supplementary and never satisfy O6. Output stays NA until O6 conditions (two independent analysts, matching definitions, reviewed internal forecast) hold.
- **Pillar gate:** the item 7 forecast feeds O6 only when both gates pass: the acceptance bars below are met and the forecast file is `reviewed`.
- Prediction record (append-only, committed before the report date): `ticker, fiscal_period, predicted_at, est_report_date, forecast, expectation{source, basis, n_analysts, captured_at}, gap_pct, p_beat_*, drivers[with quotes], model_version, knowable_inputs_as_of`; scoring row after release.
- Site: public next-report block (guidance and naive baselines); private page adds consensus columns, P(beat) and reaction.

### Outputs and evidence classes
Forecast `hypothesis` until backtested (inputs keep their classes); consensus `source_kind: consensus`, private, never `verified`; actuals `verified`; weak-input predictions shown as research candidates with missing inputs listed. Files: public `earnings_outlook.json`, private twin with consensus items, `research/earnings/predictions.jsonl`, `track_record.md`.

### Edge cases and failure modes
Look-ahead (use acceptance time; consensus snapshots after release rejected); GAAP vs adjusted or pre-split basis mismatches refused; fewer than two analysts means no P(beat) against consensus; lumpy long-cycle names get wide ranges; structural breaks suppress or widen forecasts; report dates frozen at least 24 hours before; selection bias (priority names chosen with backlog growth known) addressed by walk-forward plus evaluation outside the priority list; predict revenue and EPS only, not cash flow.

### Tests and acceptance criteria
`test_earnings_history` (Q4 = annual minus nine months; restatement new vintage; release time from acceptance), `test_consensus` (post-release snapshot rejected; all values licensed; basis mismatch refused; missing is None), `test_earnings_forecast` (capacity cap; backlog conversion uses known history only; guidance is `management_projection`; sources never mixed; no series gives no prediction with reasons), `test_surprise_eval` (no future rows; calibration and Brier; seasonal naive baseline), public file contains no consensus, price or P(beat) against consensus.
Acceptance (hypotheses set before results): on at least 150 company-quarters revenue MAPE at least 10% lower than seasonal naive; against guidance, hit rate 95% lower bound above 50% on at least 100 company-quarters else "experimental"; Brier beats base rate; consensus accuracy unmeasured until 8 saved snapshots per company or a point-in-time vendor history; predictions committed before each report date, checked in git history.

### Dependencies
Item 6 (hard), item 1 (consensus store, prices), item 5, item 4 (shared PIT tools), item 8 (share count), item 2 (near-term forecast anchors DCF), item 9.

### Phasing and effort
1. (M) earnings history, naive and guidance expectations, backlog-conversion revenue forecast, walk-forward evaluation, public outputs only. 2. (M) typed consensus snapshots, private columns, analyst count. 3. (M) EPS model, P(beat), track record. 4. (L, optional) point-in-time estimate vendor after licence check, only if step 1 shows signal. 5. (S) refresh and site block.

## 8. Insider purchasing and ownership changes

**Pivot (2026-12-12): later.** Not in the user's list, and nothing is built. Once item 5 runs, ownership filings can feed the Signals page; the design below is unchanged.

### Goal
Show who inside each company is buying or selling with their own money, who owns more than 5%, and how it changed, all from SEC filings, with real open-market buying clusters marked as an unproven research signal. It never turns a weak candidate into a verified one.

### What exists today
No code reads Forms 3, 4, 5, 13D/G or 13F. `fundamentals.py` gives share counts and dilution; `score.py` has `dilution`, `customer_confirmation`, `primary_source` and no ownership part; `sec_search.profile()` reads `EntityPublicFloat`; `licensing.py` and `test_public_files.py` define tracked-file rules; web has no ownership view.

### Data sources
Form 4 (due within 2 business days; XML in the accession folder), Form 3, Form 5, Schedule 13D/13G (structured XML since a 2024 rule change and shortened deadlines: schema and deadlines to verify), Form 13F-HR (about 45 days late, long positions only; reverse lookup deferred), DERA bulk insider and 13F data sets (cross-check and back-fill; URLs and layout to verify), all free and public, PIT by acceptance time. The raw XML path (the `primaryDocument` may be an `xsl...` rendering; raw XML sits in the same folder) must be confirmed on a real filing as the first MVP task. Commercial vendors: not used.

### Design
- `engine/ingestion/sec/ownership.py`: `parse_form4`, `parse_13dg`, `parse_13f_info_table`. Routing comes from item 5's global event log (`category=ownership`); `--since` runs read that log.
- `engine/valuation/insiders.py`: window default 90 days by `filed` (not `txn_date`). Code P non-derivative purchases only count as buying; A, M, F, G, exercise-and-sell same day, purchases in an offering (check same-week S-1/S-3/424B), and 10%-holder fund purchases are excluded or labelled. Signals `cluster_buying` (at least 3 distinct buyers, at least 2 officers or directors, within 30 days, $5,000 floor), `single_insider_buying`, `none`, `heavy_selling` (never presented as bearish). Thresholds are hypotheses tested by item 4.
- Data: `sectors/<sector>/data/insider_transactions.json` (txn rows with `txn_price_per_share` and `source: "filing"`, `dollars_calc`, `plan_10b5_1`, `amends`, footnotes), `ownership.json`, `site/insiders.json`, all public. Price-based ratios (purchase as share of market cap, versus current price, dollar float) go only to the private twin.
- **Scoring plug-in.** Insiders are not a pillar in v1.0 and change no threshold. They enter as (1) a research-confidence note (`calculated`, never `verified`), (2) an optional classification hint shown beside pattern tags (not an input to tag rules in v1.0), (3) a "pending dilution" note beside F3 from item 5 filings and Form 4 grants (F3 stays computed from share counts), (4) a filings-based affiliate share fraction as context for O5. This fraction is a proxy: the SEC "non-affiliate" definition is the issuer's and is not the same as officers, directors and 10% holders from Form 4; O5 itself uses the cover float.
- CLI: `python -m engine.ingestion.sec.ownership --sector datacenter --since 2026-01-01|--backfill 2023-01-01`; `python -m engine.valuation.insiders --sector datacenter [--tickers POWL,PKE] [--window 90] [--private]`.
- Site: "Insiders and owners" panel on the company page; `getInsiders()` and a `next.config.ts` entry.

### Outputs and evidence classes
Rows, holders, percents: `verified`. Dollars, counts, ratios: `calculated`. "Management is confident": `hypothesis`, labelled unproven. Price ratios: `calculated`, private. A cluster buy on weakly evidenced company stays a research candidate.

### Edge cases and failure modes
Joint filers and double counting; 4/A supersedes originals; indirect holdings; foreign private issuers exempt from Section 16 (show "not applicable"); penny-stock share counts (dollar floor); splits (use `shares_after` in the same filing); parse error budget (fail run above 2%); 13F incomplete and late; 13D/G prose limited to numbers and a short quote; person identity by owner CIK; acceptance time is the knowable date.

### Tests and acceptance criteria
`tests/test_ownership.py` with fixtures: single open-market buy; joint filers no double count; amendment supersedes; codes A/M/F/G excluded; exercise-and-sell not counted; cluster rules (one less of each fails); signal by filed date not trade date; dollars from filed price; shares as of filing; 13D/G new and exit; foreign filer marked not applicable; missing affiliate data gives NA (`AFFILIATE_DATA_INCOMPLETE`); files pass the public scan; private fields only under `private/`; parser error budget; idempotent rerun.
Checks: at least 99% row match against the DERA data set for 5 companies in a quarter (if layout confirmed); 20 random rows hand-checked with zero mismatches; all 10 hand-labelled clusters found with no false positive from option exercises.

### Dependencies
Item 5 (hard for daily running), item 4 (back-fill and tests of signal value), item 1 (private ratios), item 9 (attribution factor later), pillar section (context only).

### Phasing and effort
1. (M) confirm XML paths, `parse_form4`, code-P signal for the priority six (KLA and Teledyne are upstream discovery aids, not targets). 2. (S) site panel. 3. (M) 13D/G parser. 4. (M) back-fill from 2019. 5. (S) item 5 alerts. 6. (M) private overlay. 7. (L later) 13F reverse lookup.

## 9. Paper portfolios (books A, B and C) and attribution

**Pivot (2026-12-12).** User priorities 3 and 10. The entry rule is now the user's ranking: books A, B and C plus the benchmark, run as the pre-registered experiment exp-v1 (Design, below). `sys-v1` is deferred to reduce scope (Decision 36, answered by the user): it is not built now, and its definition below stays so work can resume. Decision records can be frozen from the first snapshot, before any price exists; marks need item 1. Attribution is rescoped to decisions and signals.

### Goal
Keep an honest, time-stamped record of rule-based paper books built from the user's ranking: A (mechanical top 5), B (top 5 with at most one research-driven replacement from ranks 6-10) and C (mechanical top 10), marked against the benchmark with identical assumptions. The record must show whether the research improves results, or makes them worse. Attribute results to decisions and signals, and check whether theses came true. A manual book, if the user keeps one, is separate and never in the statistics. It is the only real out-of-sample test.

### What exists today
Nothing (no portfolio code). Seeds: `backlog.screen()` (12 pass, 58 watch, 113 fail in `sectors/datacenter/site/backlog.json`; the 12 pass: KLIC, PKE, POWL, VSH, KLAC, LPTH, ALNT, AAON, ESE, SIF, TDY, ATI), `score.py` scores and situations, `momentum.py` private calls (2026-12-12), `structural.py` events, `refresh.py` datasets, market-data providers, `licensing.write_split`. Gaps: CSV provider drops dividends, no `valuation_at`, no cost model, no benchmark series. Pivot: no screener snapshot, queue or research record exists yet (items 12, 13); no price source is configured; no item 11 verdict exists yet (item 11 is designed, not built).

### Data sources
Provider daily prices (private, no key today), SEC facts (public), rule outputs, Treasury bill constant, the ledger itself (private; hash heads public). Pivot: screener snapshots (item 12, private), research records and item 11 levels (item 13), IWM (private; the equal-weight universe benchmark is not added, Decision 35).

### Design
Package `engine/portfolio/`: `ledger.py`, `rules.py`, `books.py` (A, B and C; pivot), `decisions.py` (pivot), `sizing.py`, `mark.py`, `costs.py`, `exits.py`, `theses.py`, `attribution.py`, `signals_eval.py` (pivot) (reuse item 4's `prices.total_return`, `costs`, exit rules).
- **Ledger** `private/research/portfolio/<id>.jsonl`, append-only, hash-chained, with licensed fields (fill price, shares, notional, cost) and `inputs_ref[{path, sha256}]`; corrections are new entries. Tracked: the head line in `research/heads/portfolio.txt` (Shared foundations, point-in-time store).
- **Persistence.** The ledger lives in `private/` and a fresh cloud session has no copy. Define it as living on the user's local machine (or a private storage location the user chooses); `verify-ledger` runs there against the tracked heads. A cloud session without the ledger cannot append. Who commits heads: the user, weekly, or a scheduled local job; stated as a decision (Decision 21). Pivot: the durable home is Decision 30 (answered in principle: durable private storage, plus a downloadable backup after each change; the store, for example a separate private repository, is not chosen yet), which supersedes the local-machine default; for exp-v1 a head is pushed before every fill session.
- **Entry rule for `sys-v1`** (replaces "full strategy only"; deferred and not built now, Decision 36, kept so work can resume; exp-v1 below is the main record): company is ranked (not `Incomplete` or `Evidence Review`), band Promising or better, thesis file `reviewed` by an independent pass, not a `research_candidate`, plus eligibility under the legacy screen as a secondary filter if the user wants it. With zero ranked companies initially (reviewed forecasts do not exist yet), `sys-v1` stays in cash until the first reviewed name; this is expected.
- Sizing defaults for `sys-v1` (hypotheses; exp-v1 has its own below): $1,000,000 notional, equal weight, at most 15 positions and 10% per name, cash at the Treasury rate below 5 names, fills at the next session's open (as exp-v1; Decision 32), 10% of 30-day average dollar volume cap, entry cancelled after 20 sessions.
- Exits: kill criteria (backlog fell for two filings; book-to-bill under 1.0 using the single S3 function, once supplied; shares up more than 25% in a year; going-concern language; bankruptcy or change-of-control event), price reaching item 2 value (optional), 36 months held with review at 12. Pivot: books A, B and C trade only at rebalances and on corporate events, so the books stay comparable. In A and C leaving the ranks is the only exit; exit triggers are information there. In B the default exit triggers (item 13, Q5: the kill criteria above, with delisting) act through R1 at the next rebalance: a fired one sets level -1 (P4). Record-specific triggers reach R1 only through a reviewer-confirmed conflict note. `sys-v1` keeps the kill criteria as its own exits.
- Theses `research/portfolio/theses/<thesis_id>.json` (public, no prices or weights; wording "research thesis"), claims with class and `due_date`, status history checked against later filings. Pivot: private (`private/research/portfolio/theses/`), because holdings now derive from licensed ranks (Decision 37, answered by the user: private initially).
- Attribution: total return less costs; market leg (beta from 2 years of weekly returns before entry, shrunk 0.67 x beta + 0.33; under a year of history beta 1, stated); sector leg; revenue-per-share versus re-rating split (`ln(P1/P0) = ln(RPS1/RPS0) + ln(PS1/PS0)`), margin split only where TTM income positive at both ends, else "not separated"; costs; group attribution by entry score, situation, momentum call, pillar band and counts, pattern tag, part node and theme. Groups under 8 positions or under 12 months of history show numbers but no ranking. All attribution is private. Pivot: exp-v1 adds B against A decision by decision, the ranking slope 2(C - A), B against placebo P, per-signal groups (with item 4's study) and its own rule that groups under 15 observations are "too few to judge". A feedback note to the ranking holds suggestions only; the user owns the ranking.
- CLI: `python -m engine.portfolio run-rules|open|mark|check-theses|report|verify-ledger`. Refresh datasets `paper_portfolio` (daily, licensed) and `thesis_checks` (on new filing).
- Seeding (`sys-v1`, deferred with it): first `run-rules` on the first session after a price source works; no back-fill; the 12 current pass names are recorded as qualifying or "screened out" with reasons.

### Differences from the user's brief (to document before exp-v1 is frozen)
The user said on 2026-12-12 that the automatic exit triggers and swap rules proposed here differ from the user's original brief (`Supply-Chain-Pivot.md`), and asked that the differences be documented before the experiment is frozen and that a mechanical baseline be kept.
- Known areas so far, with this document's rule:
  - **Automatic exit triggers.** In book B a fired default exit trigger (item 13, Q5: the kill criteria, with delisting) sets level -1 and acts through R1 at the next rebalance; in books A and C triggers are information only (P4; Decision 38, option a; option b keeps them information only in every book).
  - **Swap rules.** Rule R1: in book B at most one swap per rebalance, the lowest-level name in ranks 1-5 replaced by the highest-level name in ranks 6-10, only when level(IN) > level(OUT) (P4).
- The full list, each difference with the brief's rule, this document's rule and the reason, is written when the brief is read. The brief is not in this container yet; the user was asked to attach it again.
- A purely mechanical baseline is always kept: book A (mechanical top 5) and book C (mechanical top 10), with no research input and no swaps; exit triggers are information only there.
- Until exp-v1 is approved, the first paper-portfolio decisions record this baseline only: books A and C at each rebalance snapshot, frozen and their head pushed before the next session's open, under a private rules file with their mechanical rules (P1-P3 and the trading assumptions: ranking source, ranks 1-5 and 1-10 with ineligible ranks skipped, equal weight, cadence, fills at the open, costs), whose sha256 is pushed before the first of them. They are a labelled pilot (P6), reproducible from the snapshot and that file. Once exp-v1 is frozen, A and C continue under its params; a change to their rules is a new version.
- exp-v1 (book B, R1, the placebos and S30) is approved and frozen only after this list (Decision 38).

### Experiment exp-v1 (pivot; pre-registered)
The main record from the pivot on. It answers the user's question: do our research decisions improve results, or make them worse? Research tooling, not investment advice. **Not approved yet** (Decision 38): it is frozen only after the differences from the user's brief are documented (above); meanwhile the mechanical books A and C are recorded.

**P1. Books.** All books are built from the same snapshot, on the same dates, with the same fills, costs and corporate-action rules.
- A: ranks 1-5, equal weight.
- C: ranks 1-10, equal weight.
- Ineligible ranks are skipped (answered by the user, 2026-12-14). "Ranks 1-5" and "ranks 1-10" mean the first five and the first ten eligible ranks: a ranked company with a D1 eligibility reason on the decision date (equity delisted, not reporting, reports not current, or no verified equity line) is passed over, and the book takes the next eligible rank. The reasons come from SEC filings accepted before the decision is frozen, and the decision record lists each skipped rank with its reason and filing. If a snapshot has too few eligible names, the empty slots are held as cash. Book B and the shadow records use the same eligible order: B starts from A's five names, and its ranks 6-10 are the next five eligible ranks (part of exp-v1, Decision 38).
- B: A's five names, with at most one replaced by one name from ranks 6-10 under rule R1. B is always A plus or minus one name. "One replacement per rebalance" caps how far B may differ from A, not the number of trades, so B cannot drift several names away from A.
- Benchmark: IWM total return (Decision 35, answered by the user). The equal-weight total return of the screener's whole eligible universe is not added (it would price far more names than Decision 1's "companies we track" and may exceed the free plan's symbol limit, to confirm). IJR stays optional.
- Shadow records (no money):
  - S30: the research level of every name in the top 30 (S10 is its top-10 subset);
  - P, the matched placebo: in each period where B swaps, P removes the same OUT name as B and takes an IN name drawn at random from ranks 6-10, seeded by the snapshot's sha256; in other periods P equals A. So B and P differ only in which name comes in, not in swap frequency, costs or the slot removed;
  - P-out: in the same periods, B's IN name, with OUT drawn at random from ranks 1-5 (same seed rule);
  - P-all: the earlier placebo, a random rank 6-10 name into the rank-5 slot every period, kept as a labelled reference only;
  - R1-strict: swaps only when a top-5 name is at level -1 (any higher-level name from ranks 6-10 may then come in, a level-0 one included);
  - `sys-v1`: deferred (Decision 36), so not recorded for now.

**P2. Ranking snapshot.**
- One primary source per version, named in the private `params.json` (Decision 31).
- Snapshot date D is the last session of each cycle. Export after D's end-of-day data has loaded. When each screener refreshes is to confirm, so `captured_at` is recorded.
- The full export (all ranked rows, unmodified) is saved through item 12, with its sha256. The public head line holds area, `as_of`, `captured_at`, source and sha256 only, plus the row count once the providers' terms allow public counts (Shared foundations; Decision 39), never ranks or values.
- Names are mapped by CIK. A name that fails to map stays in, flagged, at level 0. It has no verified stock, so the books skip it like an ineligible rank (P1) unless its CIK is verified before the decision is frozen.
- Eligibility filters (for example liquidity) are the screener's own, frozen in params. A and C take ranks after the filters. Ties keep export order.
- The research queue (item 13) is ranks 1-30 of the same snapshot.

**P3. Cadence.** Every 4 weeks on a fixed weekday (Decision 32, answered by the user): weekly snapshots after Friday's close, every fourth one a rebalance snapshot, filled at the open of the next NYSE session (normally Monday), as in the user's earlier backtests. Power per calendar year is the same as monthly (simulation below); periods are equal in length; trading costs are about 8% higher. Monthly, on the last session of the month, was the alternative (not chosen). The cadence never changes within a version.

**P4. Rule R1, mechanical.** The human contributes research, not the swap choice. Each name gets a level from item 11 verdicts, reviewer-confirmed conflict notes and fired default exit triggers:
- +1: any product-line verdict is `confirmed downstream` (which already means leading readings covering at least `min_coverage` of company revenue), none is `contradicted`, no -1 condition holds, and the record has its contradicting-evidence section.
- -1: any of these, recorded with `knowable_at` before the freeze:
  - any product-line verdict is `contradicted`;
  - the company has an open reviewer-confirmed conflict note on the v1.0 conflict list. Contradictions from the record's section 4 (item 13), such as a customer's filing that contradicts a specific supplier claim, reach R1 only this way, and so do record-specific exit triggers;
  - a default exit trigger (item 13, Q5) is `fired`: backlog fell for two filings; book-to-bill under 1.0 by the S3 function; shares up more than 25% in a year (D1 definition); going-concern language; bankruptcy, change of control or delisting (D1 `listing_status`). A trigger that cannot be evaluated (for example book-to-bill before item 6 exists) stays `armed` and never fires.
- 0: everything else: `generic capex boom`, `inconclusive`, `not checkable`, mixed readings, no record, an unmapped name, or a record without its contradicting-evidence section when no -1 condition holds.

Further rules:
- Only verified customer links count. Read-across never counts.
- A provisional verdict (`WINDOW_OPEN`) counts at its level, flagged, if every input is knowable at the freeze. This is pre-registered, because without it there would be almost no swaps.
- OUT is the lowest level in ranks 1-5 (ties go to the worst rank). IN is the highest level in ranks 6-10 (ties go to the best rank). Swap only if level(IN) > level(OUT). So a level-0 name swaps in only when OUT is -1, a +1 name swaps in when OUT is 0 or -1, and two names at the same level never swap. At most one swap.
- Each decision records the reason code of each level (verdict, conflict note or trigger id), so attribution can separate swaps driven by customer evidence from swaps driven by triggers.
- The swap is recomputed from each new snapshot. A repeated pair links to the previous decision (`continuation_of`).
- Two unknowns are never compared, and a contradiction is never inferred from missing data.

**P5. Missing information stays unknown.** Level 0, with item 11's reason codes recorded. Reported as its own group, never imputed, never counted as a pass or a fail. A verdict later found wrong is corrected by a new ledger entry; the original decision stands.

**P6. Pre-registration and freezing.**
- The file is `private/research/experiments/exp-v1/params.json`, kept in the durable private store (Decision 30). Only its sha256 is public: a head line with area `exp-v1-params` in `research/heads/portfolio.txt`, in the one head line format (Shared foundations), pushed before exp-v1's first decision. The screen settings text and the filter values live only in this private file and never enter tracked files; the public `research/portfolio/rules.json` holds the generic book rules.
- Before exp-v1's first decision, `params.json` is frozen and its hash pushed, with:
  - the sha256 of every file that defines a level: `demand_v1.json`, the conflict-note schema and its version, and the default exit-trigger rules (item 13), plus `competitors_v1.json` only if a later version lets item 14 feed R1. A decision whose pinned hash differs from params raises. Any change to a pinned file starts a new version;
  - the start rule: the counted period of exp-v1 starts at the first rebalance after item 11 step 3 covers the top 10 of that rebalance's snapshot (customer map and readings, so a non-zero level is possible). Earlier rebalances are recorded the same way as a labelled pilot, outside H1, H2 and the stopping rules;
  - H2 (primary, tested first): the mean S30 level information coefficient (IC) differs from 0. IC is defined once: at rebalance dates only, the Spearman rank correlation across the top 30 between level and the next period's total return, after the return is residualised on `rank_position` (a cross-sectional regression of return on `rank_position`). Next-period returns do not overlap. A period where all 30 levels are equal counts as IC = 0 and stays in the denominator. P9 and the power simulation use the same definition (the simulation is re-run with it before the freeze; the figures below used a plain level-return correlation);
  - H1 (tested second, in a fixed sequence): mean net-of-cost B-A per period differs from 0. It is tested at 5% only if H2 is rejected, so the family-wise error stays at 5%. B-A is reported descriptively at every look, whatever the sequence;
  - the expected power of H2 and H1 at their final looks, computed with a realistic coverage q;
  - secondary measures, all exploratory: the gross per-decision return of the incoming minus the outgoing name; the within-bucket skill measure (r_in - mean of ranks 6-10) - (r_out - mean of ranks 1-5); the ranking's slope 2(C - A) = mean(ranks 6-10) - mean(ranks 1-5); B against placebo P (and P-out), net and gross; cost sensitivities;
  - the harm boundary with its simulated false-stop rate, and the other stopping rules (P8).
- At each rebalance, before the fill session opens, one decision record is appended to the hash-chained ledger (private jsonl): experiment id, version and params sha256; the `demand_v1.json` sha256 (it must equal the pinned hash); the snapshot manifest sha256; every verdict, trigger and record row used, as {path, sha256, as_of, knowable_at}; S30 levels and an optional -2..+2 conviction score (exploratory; it never enters H1 or H2); A, B and C holdings and the placebos; the swap (in, out, levels, reason codes); `frozen_at`, `prev_hash`, `hash`.
- The head line is pushed to `research/heads/portfolio.txt` on GitHub before the open. GitHub records server-side push times; commit dates can be set by the author, so they are not proof on their own. Whether push times can be retrieved years later is to confirm (the public Events API keeps about 90 days), so a second, independent timestamp of each head (RFC 3161 or OpenTimestamps) is part of the protocol once its host is allowed (Decision 30).
- Fill timing, for every book alike: the fill session is the first session that opens after both the snapshot's `captured_at` and the head push, and fills are at its open (Decision 32). A fill later than planned is a protocol deviation, logged for every book.

**P7. Analysis.**
- Per-period B-A, net and gross.
- Per decision: mean, median and 5% trimmed mean, so one big mover does not dominate.
- Bootstrap clustered by decision chain.
- The ranking slope; S30 and S10 level IC; the confirmed-minus-contradicted spread.
- Groups under 15 observations are "too few to judge".
- Interim efficacy looks once a year from month 36 of the counted period, with Haybittle-Peto boundaries. An efficacy claim needs |t| >= 3.29 at an interim look, or >= 1.96 at the pre-registered final look (year 5 for H2; year 10 for H1), in the fixed sequence of P6. It also needs the same sign in the retrospective test (P9).
- H2's final look may be extended once, by five years, only if the realised coverage q over years 1-5 is below the q assumed in params. This is decided from coverage counts alone, before the year-5 IC is computed.
- No efficacy claim before 36 months. A harm stop (P8) can come earlier; it is a stop for review, not a claim.
- Consistency report, at every annual look, to the user, whatever the significance: cumulative net B-A with its confidence interval; the share of rolling 12-month windows with B below A; the median per-decision return of the incoming minus the outgoing name. This is how "consistently underperforms" is reported even when no test fires, since the power table shows a harm test rarely fires for moderate, steady underperformance.
- The per-signal attribution (about 10 signals) is exploratory and uses t > 3 (Harvey, Liu and Zhu 2016). Only exp-v1's H2 and H1 are confirmatory. A later version is exploratory unless it is replicated on data after its own start.

**P8. Stop or change.** The user's rule: "If our research consistently underperforms the mechanical strategy, we need to know that too."
- Process stop: any input with `knowable_at` after `frozen_at`; `verify-ledger` fails; a missing snapshot; two deviations in 12 months. Pause and audit.
- Coverage futility, the most likely failure: counted from the start of the counted period (P6), never during the pilot. After 6 counted rebalances, if fewer than 10% of top-10 name-periods have a non-zero level, or B differed from A in fewer than 2 of the 6, the experiment cannot learn. Change the research process (item 11 on the current top 30 first), not R1.
- Harm: at any annual look with at least 24 swap decisions (for net B-A) or 24 periods (for the S30 IC), stop B as configured and review if either statistic falls below the harm boundary. The boundary is set by simulation so that the cumulative false-stop rate under no effect, over both statistics and all looks, is at most 10%. A simulation on synthetic data (13 periods a year, looks in years 2-10) gives about t <= -2.4, a 7.5% rate for the two together; t <= -2.0 would give about 16%. The boundary and its rate are written into params. A harm stop can come before 36 months; it is a stop for review, not a finding that the research makes results worse. The review checks for inverted verdicts and for costs swamping the edge, and its result is reported, not hidden.
- Cost dominance: if the median swap lasts under 2 periods and cost drag exceeds the gross edge, start the planned v2 with hysteresis (keep a swap until the incoming name leaves the top 10 or its level falls).
- Any change to a rule or threshold is a new version with a new start date. The old version keeps running in shadow and is never re-scored.

**P9. Retrospective complement (item 4; not live).**
- Replay R1 and S30 with point-in-time ranks (a Portfolio123 reconstruction, labelled as such; export terms to confirm), as-of item 11 verdicts from filing inputs only, and end-of-day prices including delisted names.
- Window: the years item 4's prices cover. The default is 2018-2022 once the AI-infrastructure episode is excluded (below), about T = 60 months. It reaches back to 2011 only if prices including delisted names are licensed back to then (small filers' XBRL starts around 2011).
- The effective window, and an estimate of n (names with a checkable verdict per month, from item 11's realised `not checkable` rate), are written into params before any retrospective result is read. At T = 60 and n = 20 the smallest detectable rank IC is 0.083, about a 2.3% edge; n is likely smaller, because most verdicts today are `not checkable`.
- Exclude the AI-infrastructure episode from verdict tests: item 11's limits were set on it.
- Also test level IC across the whole mapped universe.
- Only after this test may a demand pillar be proposed for v1.1 (item 11's rule).

**Trading assumptions.** Identical for every book. Every value derived from them is private.
- Data: end-of-day only (open, close, volume, split factor, cash dividend) from the configured price source (Tiingo once the key is added; licence "Internal Use Only"). No intraday data, no VWAP.
- Timing: the decision is frozen, and its head pushed, before the open of the first NYSE session after D; fills at that session's open (Decision 32, answered by the user: the user's earlier backtests filled at the next opening price, so exp-v1 stays comparable with them). If `captured_at` or the head push comes later, every book fills at the open of the first session that opens after both, and the deviation is logged (P6). Sensitivities: fill at that session's close, and at the second session's open (delay cost). If the next close were chosen instead, the user's baseline backtests would be rerun with next-close fills first, so the comparison stays like for like. Holidays roll to the next session.
- Notional and sizing: $1,000,000 notional per book; fractional shares; A and B 20% per name, C 10% per name; every book reset to equal weight at each rebalance, with weights drifting in between; no leverage, no shorting, no trading within a period except for corporate events. Concentration (two names sharing a customer or node, item 15) is shown, not capped, in v1.
- Costs (item 4's tiers, hypotheses), charged one way on every traded dollar, trims included: 50 bp when `adv_usd_30d` is above $5M; 100 bp for $1M-$5M; 200 bp below $1M; plus 50 bp under $5 a share. These include the half-spread; commissions are $0. Sensitivity at 0x, 1x and 2x. Gross and net are both reported; H1 is on net.
- Liquidity: participation capped at 10% of `adv_usd_30d` a day (the same ADV as the cost tiers); the rest fills at the opens of later sessions; anything unfilled after 20 sessions is `not_tradable` and held as cash. Unfilled weight follows this rule in every book, and cash drag is reported per book, so fill mechanics are not read as research. A 20% position of a $1M book needs about $2M of ADV to fill in one session, so A and B (20% positions) are more exposed than C (10%). Before the freeze, the screener's liquidity filter (frozen in params) is checked against that level; if it does not ensure it for ranks 1-10, params records an ADV floor applied to every book alike (Decision 38).
- Dividends: total return. Cash dividends are credited at the ex-date close and reinvested in the same name at no cost; the benchmark ETF is treated the same way.
- Splits from the provider's split factor. An unexplained jump in share count freezes the mark and is flagged.
- Delistings and mergers (item 4's rules, keyed by CIK): a cash deal at the deal price, then cash at the T-bill rate; a stock deal into acquirer shares at the exchange ratio read from the filing; bankruptcy or another delisting at the last price, then an OTC price if available, else -100% with item 4's sensitivity; a spin-off held and flagged. Nothing is replaced within a period; the slot is refilled at the next rebalance from the new snapshot.
- Cash arises only from corporate events or unfilled orders. It earns a 3-month T-bill rate held as a config constant (a free official source and its host are to confirm). Taxes are ignored.
- This is a paper record only, not a record of real trading.

**Look-ahead controls.**
- `knowable_at` on every row; unknown means NA `NOT_KNOWN_YET`, never used. Filings: SEC acceptance time (`acceptanceDateTime`; acceptance after 17:30 ET counts as the next business day until the per-form cut-offs are confirmed). Foreign exchange filings: publication time. Item 11 rows: the latest `knowable_at` of their inputs, plus `computed_at`. Ranking rows: the export's `captured_at`, not the screener's "as of" label. Prices: the session close plus the provider's publication lag. Consensus: `captured_at`; snapshots captured after the release are rejected.
- The decision builder reuses item 4's `pit.py` and raises if any referenced row has `knowable_at` after `frozen_at`. Tests: an after-close filing waits for the next decision; a restatement never changes an earlier decision; an input with no `knowable_at` is rejected.
- Ranking snapshots are immutable and append-only, never re-downloaded, edited or back-filled. A change in the screener's definition starts a new version. Today's Stock Analysis export lists only companies that survived to today, so it is never used as history.
- Research records and verdicts are append-only and hashed; later edits never alter a past decision. Chain research and `judgments.json` contain hindsight and are excluded from any retrospective level unless `known_from` is on or before the as-of date. LLM-extracted historical figures must match quoted filing text, and LLM judgements about past periods are excluded from the retrospective (the model was trained on later data). The 12 backlog passes and the priority six were chosen in 2026 and never define the retrospective universe.
- Survivorship: live, no name leaves the ledger except by a rule with a terminal value. Retrospective, the universe comes from point-in-time rank history including delisted companies, and prices must include delisted tickers; below 90% price coverage the run is "not valid for conclusions" (item 4). A full-universe run is reported beside a still-listed-only run.
- Identity: everything is keyed on CIK (D1). A CIK mismatch at import gives level 0, flagged. Live decisions use each name's current SEC record; the retrospective test (P9) uses `status_at` at each past date, so companies that later delisted keep their identity and eligibility then (D1; confirmed by the user, 2026-12-12).
- Restatements: first-filed values as of the decision date.
- In-sample screen: if the value + momentum ranking was designed on backtests, retrospective results for A and C are in-sample. B-A is less affected but carries the same caveat.

**Power analysis.** A simulation on synthetic data only; no licensed value was read. Assumptions: monthly volatility of one small-cap stock 10%, 13% or 16% (base 13%); pairwise correlation 0.15, 0.25 or 0.40 (base 0.25); normal and fat-tailed (Student-t, 4 degrees of freedom) returns; 80% power; 5% two-sided. B-A = (r_in - r_out)/5 in a swap month and 0 otherwise; at base, sd(r_in - r_out) = 15.9%.
- Swap decisions needed (test of paired per-decision returns): about 1,992 for a 1% edge per swap-month (944 to 3,418 across the grid); about 500 for 2% (238 to 856). Months needed = decisions / the share of rebalances with a swap: a 2% edge needs 500 months (42 years) with a swap every month, 1,000 with a swap in half of them. Cadence makes no difference to power per calendar year.
- Smallest detectable edge, % per swap-month, monthly, base volatility:

| Years | Swap every month | Swap in half the months |
|---|---|---|
| 1 | 12.9 | 18.2 |
| 2 | 9.1 | 12.9 |
| 3 | 7.4 | 10.5 |
| 5 | 5.8 | 8.1 |
| 10 | 4.1 | 5.8 |

- Costs: relative to A, each swap drags r_in - r_out by 4c/H per swap-month, where c is the one-way cost and H the holding in periods. At c = 100 bp: 4% for one period, 2% for two, 1.33% for three, 0.67% for six. With a 1-2% edge, net B-A is zero or negative unless swaps last 3-6 periods.
- Rank-slope confound: E[r_in - r_out] = research skill minus the ranking's own slope between ranks 1-5 and 6-10. If ranks 1-5 truly beat 6-10, every swap starts behind; measured each period as 2(C - A).
- The higher-power complement, a shadow ranking frozen before prices are known. Levels: +1 confirmed downstream, -1 contradicted, 0 for everything else (unknown is neutral). q is the share of names with a known level. Months to 80% power:

| Edge | q | B swap test | Level IC, top 10 | Level IC, top 30 |
|---|---|---|---|---|
| 2% | 1.0 | 704 | 205 | 59 |
| 2% | 0.5 | 1,340 | 414 | 123 |
| 2% | 0.3 | 2,064 | 690 | 202 |
| 2% | 0.15 | 4,440 | 1,300 | 424 |
| 1% | 1.0 | 2,844 | 797 | 235 |
| 1% | 0.5 | 5,461 | 1,638 | 451 |
| 1% | 0.3 | 6,327 | 2,530 | 772 |
| 1% | 0.15 | 26,952 | 7,562 | 1,824 |

  - The top-30 shadow ranking is about 10-12 times faster than the B-A test, the top 10 about 3.5 times. A continuous conviction score over the top 30 (2% edge, full coverage) needs about 54 months (a direct check gave 0.802 power at 55).
  - Scoring every name, with unknowns kept as a neutral 0, beats ranking only the known names when coverage is low.
- The retrospective test. The smallest detectable rank IC with n names carrying a verdict each month over T months:

| n | T = 60 | T = 120 | T = 180 |
|---|---|---|---|
| 20 | 0.083 | 0.059 | 0.048 |
| 50 | 0.052 | 0.037 | 0.030 |
| 100 | 0.036 | 0.026 | 0.021 |

  A 1% edge is about rank IC 0.036 and a 2% edge about 0.073, so 50 names with verdicts over 10 years could detect roughly a 1% edge. But item 4's default price window gives about T = 60 (P9), where 20 names detect only about a 2.3% edge. That tests whether the verdict predicts returns across the mapped universe, not B-A within the top 10.
- The honest timeline:
  - The live B-A comparison will not give a statistical conclusion within any planning horizon. It is reported descriptively, with confidence intervals and per-decision results; as a formal test (H1) it comes second in the fixed sequence (P6).
  - The top-30 shadow ranking needs about 5 years, and only if the edge is 2% and every name carries a verdict; at q = 0.3, about 17 years.
  - The only route to an answer within months of building is the retrospective test (P9). It needs the history store, a reconstructed as-of verdict history, point-in-time ranks and prices including delisted names. On the default 2018-2022 window it can detect only an edge of about 2% or more.
- The plan: start the live clock now, freezing snapshots and decisions from the first snapshot (returns can be computed later from end-of-day history once the key exists; rebalances before item 11 can give levels are a labelled pilot); make no efficacy claim before 36 months; report consistency to the user every year; use the live record mainly as out-of-sample confirmation of the retrospective result and as a check on process and costs.

### Outputs and evidence classes
Entries and exits `calculated` with input references; thesis claims `management_projection` or `hypothesis` until a filing confirms (`verified`); returns and attribution `calculated`, private. Pivot: exp-v1's `params.json`, decision records, levels, holdings, marks and attribution are private. Public: `research/portfolio/rules.json` (generic book rules, no tickers, no screen settings or filter values), the head lines in `research/heads/portfolio.txt` (the params line and the ledger line), counts of rebalances, swaps, deviations and coverage share (under the aggregate-count exception, Decision 39) and `withheld` in place of performance. Item 11 levels on queue names are not public: they would reveal membership (the membership rule). Reports end with: research output, not investment advice; a paper record is not a track record of real trading.

### Edge cases and failure modes
Hindsight edits (append-only plus hashes; an owner of the private folder could rewrite before the next head push, so a head is pushed before every rebalance's fill session and at least weekly); same-day filings (only filings accepted before decision time; fill at the next session's open); illiquid fills; corporate actions (unexplained share jump freezes the mark and flags); takeover and bankruptcy per item 4 rules; provider outage carries last mark flagged stale, never estimated; concentration shown when two names share a node or customer.

### Tests and acceptance criteria
`test_portfolio_ledger` (hash chain detects edit; correction preserves history; heads match), `test_portfolio_rules` (filings before decision only; research candidate and unranked ineligible; cash below five names), `test_portfolio_mark`, `test_portfolio_exits`, `test_portfolio_attribution` (legs sum to total within 1e-9; beta uses prior data; negative income leaves split unavailable; small group not ranked), `test_portfolio_theses`, `test_portfolio_licensing`. Pivot: `test_portfolio_books` (A, B and C share dates, weights and fills, at the open of the fill session; an ineligible or unmapped rank is skipped and the next eligible rank taken, the same in every book, with each skip and its reason in the decision record; B differs from A by at most one name, only from ranks 6-10, only with a frozen decision record; a swap happens only when level(IN) > level(OUT), checked for each of the nine (IN, OUT) level pairs, so a level-0 name swaps in only when the OUT name is -1 and equal levels never swap; a fired default exit trigger gives -1; an incomplete record is never +1; missing evidence never counts as positive; ties as specified), `test_portfolio_decisions` (an input with `knowable_at` after `frozen_at` raises; a pinned hash that differs from params raises; a late head moves every book's fill to the next session and is logged as a deviation; a later verdict correction leaves the decision unchanged; a pilot rebalance is labelled and excluded from H1, H2 and the stopping rules) and `test_portfolio_placebo` (P swaps in exactly the periods B swaps, removes B's OUT name and draws its IN name from ranks 6-10; P-out and P-all as defined in P1; seeded by the snapshot hash; reproducible). Checks: 5-position synthetic book over 120 days matches a hand value to the cent; `verify-ledger` fails on one changed byte; daily mark under 2 minutes for 15 names and 6 benchmarks.

### Dependencies
Pivot: exp-v1 needs items 12 (snapshots), 13 (records and exit triggers), 4 phase 0 (store), 11 steps 1-3 (levels; the counted period starts once they cover the top 10, P6) and D1 (identity, delisting); its marks need item 1. The mechanical books A and C need only items 12, 4 phase 0 and D1, so they start first. `sys-v1` (deferred, Decision 36): items 1 and 4 (hard), 5 (thesis checks), pillar bands and review flow, item 2 (optional exit), items 6/7/8 (later signals), 3 and 10 (new candidates, sectors).

### Phasing and effort
Pivot, for exp-v1: 0. (S) The mechanical baseline first (the user's order, 2026-12-12): books A and C from the first imported snapshot, their private rules file, decision records, `verify-ledger` and the head push, without prices (Build phase 1). 1. (M) Once exp-v1 is approved (Decision 38): `rules.json`, the private `params.json` with pinned hashes, book B, R1, the placebos (P, P-out, P-all), shadow S30 and their decision records, frozen from the next rebalance snapshot, without prices (Build phase 2). 2. (M) Marks, costs and reports, once prices exist (Build phase 3). 3. (M) Attribution of decisions and signals; the private `/portfolio` and `/performance` pages (Build phase 5). The steps below are `sys-v1`'s, deferred with it (Decision 36) and not scheduled; the ledger, costs, marks and reports they name are built by exp-v1's steps above: 1. (M) ledger, `sys-v1`, cost model, mark, benchmarks, report. 2. (M) theses and exits. 3. (M) attribution. 4. (S) group attribution and private page file. 5. (S) refresh and weekly head commit. 6. (S) manual book and public thesis page. 7. (S) comparison with backtest after 12 months.

## 10. Additional industries

**Deprioritized (pivot, 2026-12-12).** No new work is scheduled and no new chain is started. The seven existing chains stay and are maintained (D1 corrects their maker listings). The design below is kept so work can resume.

### Goal
Add an industry by filling a template and running the same pipeline without engine code changes; each ships only when it passes the same quality gate as the current seven chains.

### What exists today
`engine/config.py` (`load_sector`, `chain_sectors`), sectors `datacenter` (157 companies, five chains), `aviation` (13 companies, `aero-engines` 244 nodes), `materials` (empty `COMPANIES`, `rare-earth-magnets`), `energy` and `water` (empty stubs, no chains). `gas-turbines` and `electrical-distribution` chains live in the datacenter folder. Tools are sector-parameterised (`recursive`, `parts`, `connections`, `quality`, `confirm`, `candidates`); datacenter-only steps exist (co-mentions, relationships, permits, site build); which steps run for aviation and materials end to end was not verified. Gaps: no template, no readiness gate, some datacenter path assumptions.

### Data sources
SEC (as item 3). Possible regulator sources per industry, licence unconfirmed until checked: FAA PMA database (named in `research/README.md`, to build), EPA ECHO (already used), DOE/NRC lists. Prices and consensus belong to item 1, private only.

### Design
- `sectors/_template/` (`universe.py` with `TIERS, ANCHOR_TIERS, COMPANIES, EXCLUDE`; `chains/README.md`; `brief.json`) and `python -m engine.orchestration.new_sector <name> --anchors TICKER,TICKER --end-demand "..."`. `brief.json`: name, end demand, constraint hypothesis, anchors, `excluded_sic` overrides, seed phrases, regulator sources, licence notes, start date.
- Steps: brief; chain research and `recursive import/discovery`; `recursive sec/expand/grow`; `parts build/triage`, `confirm`, `quality report`; item 3 `anchor suppliers` and `universe build` (the watchlist and universe come from item 3's file, no second CLI); `connections report`; `candidates import` for reviewed shortlist only; backlog and scoring where backlog is reported.
- `python -m engine.orchestration.sector_ready <name>`: gate (initial hypotheses): at least 3 chains or one chain with at least 40 nodes and depth 3; at least 70% of public makers with `quality.confidence` of `filing` or `company`; zero chain-validation errors; at least 15 SEC-filing companies with float and SIC; recall of 3 hand-picked known suppliers. Below the gate a sector is "draft": shown publicly if the user allows, with no ranking, no scoring and no price views.
- Energy stub: link, do not move. Make `energy` reference the existing `gas-turbines` and `electrical-distribution` chains by link while files stay where they are, so datacenter, aviation and materials output stays byte-identical.
- Sector rule: price-derived files go through `licensing.write_split`; the contract test fails if a sector writes a licensed field to a tracked path.
- Site lists sectors from exported `chains.json` with a readiness badge, no web code change.
- Proposed first industries (my judgement): semiconductor equipment and materials (KLA anchor), then defence electronics and sensors (Teledyne anchor), then nuclear fuel and components, grid and transformers, water treatment.

### Outputs and evidence classes
Per sector: chains, parts, quality report, connections, readiness report, reviewed candidates. Unreviewed research claims stay `hypothesis`; below-gate sectors are draft.

### Edge cases and failure modes
A company in two sectors has one record with sectors listed; near-duplicate nodes need manual `cross_link`; few SEC filers keep a sector at draft; SIC filter overrides must be explicit; foreign filers without float tag; defence and export-controlled data (public filings only, restricted programs flagged); datacenter-specific code paths caught by the fixture-sector contract test.

### Tests and acceptance criteria
`test_sector_contract_loads_every_sector`, `test_new_sector_creates_template_and_is_idempotent`, `test_sector_ready_fails_on_empty_chain` and `..._passes_on_fixture_chain`, `test_pipeline_runs_on_fixture_sector_offline`, `test_cross_sector_company_has_one_record`, `test_no_licensed_field_in_sector_public_output`, `test_site_export_lists_new_sector_without_code_change`. Acceptance: a fixture sector goes from template to gate report with no code change; existing sectors produce byte-identical output; the report lists each failed rule with its number.

### Dependencies
Item 3 (required), item 1 (private views), items 5 and 6 once a sector passes, item 4 (adds no episodes by itself).

### Phasing and effort
1. (S-M) contract test and `sector_ready` for five sectors, energy link. 2. (S) template and `new_sector`. 3. (M) semiconductor equipment and materials to the gate. 4. (M) defence electronics. 5. (M each, later) others. 6. (S) readiness badge.

## 11. Customer intelligence: customer demand check

**Pivot (2026-12-12).** User priority 5: verify demand independently.
- Scope moves from the 12 screen passes to the research queue (top 30, the intersection lane and the books' holdings). Queue-driven runs are private: their outputs go to `private/research/demand/`. The 12 passes and the KLIC worked example stay as the public test set, run on a fixed schedule whatever the ranking says (the membership rule, Licensing).
- New: a links table (supplier CIK, customer CIK or exchange code, share of revenue, share of receivables, period, accession, `knowable_at`), built from 10-K concentration notes (ASC 280). The public `research/demand/links.json` is written only by rank-independent runs; links found by queue-driven runs stay in `private/research/demand/links.json`. It is the filing equivalent of the Compustat customer-segment data Cohen and Frazzini used (Pivot section, Research basis). Testing their lagged customer-return effect needs prices, so it is a private item 4 study.
- New: the verdicts are one input to book B's research levels (item 9, rule R1: `confirmed downstream` can give +1 and `contradicted` gives -1; conflict notes and fired default exit triggers also give -1). Nothing else about the verdict changes.
- Order (Build order phase 2): `demand_v1.json` is frozen first and its sha256 pinned in exp-v1's params; then steps 1-3 run on the current top 10, then the rest of the top 30 and the intersection lane. Coverage is the experiment's most likely failure, and the counted period of exp-v1 starts only once steps 1-3 cover the top 10 (item 9, P6).
- The verdict does not need item 6. Risk flags that need item 6's measures (for example purchase commitments against backlog, where backlog needs item 6's series) show `NA` until item 6 exists.
- The site section also goes on the company intelligence page (item 13) once it exists. Decision 29 (foreign hosts) still applies.

### Goal
Test a supplier's demand story against its customers' own filings. A growing backlog can come from a real shortage of the supplier's product, or from a general capex boom, or from front-loaded orders that a few customers can cancel. The check reads what customers report (equipment capex by type, operated machine counts, prepayments, purchase commitments) and gives one verdict per supplier and product line: **confirmed downstream**, **generic capex boom**, **contradicted**, **inconclusive** or **not checkable**. Beside the verdict, never inside it, it shows the supplier's own risk flags (receivables concentration against revenue concentration, purchase commitments against backlog). It is research context: it changes no v1.0 pillar or ranking rule, never turns a weak candidate into a verified one, and shows a contradiction rather than hiding it.

Worked example, from SEC filings read on 2026-12-12:
- **Kulicke & Soffa (FY2026 10-K, accession 0000056978-26-000040).** Bookings $1,664.7M against revenue $1,182.9M (book-to-bill 1.41x, calculated). Backlog $720.3M vs $245.3M. Ball-bonding revenue +$475.0M, 89.8% of the +$528.9M growth (calculated). Two 10% customers: Haoseng Industrial, 16.1% of revenue and 32.6% of receivables; Tianshui Huatian, 13.5% and 22.2%. Inventory purchase obligations $608.7M, "a portion" non-cancellable; the FY2025 figure, $177.3M, is from the FY2025 10-K (0000056978-25-000081), because the FY2026 table has no prior-year column. And "a majority of our orders are subject to cancellation or deferral by our customers with limited or no penalties."
- **KLIC's named customers.** Neither is an EDGAR filer (EDGAR company search, 2026-12-12). The 10-K says nothing else about Haoseng: no location, listing or role. Tianshui Huatian is understood to be listed in Shenzhen (002185), to confirm on cninfo. So KLIC's customer side is **not checkable** from SEC filings alone.
- **KLIC's risk flags (beside the verdict, not part of it).** One flag is raised: Haoseng's receivables share is 2.02x its revenue share (32.6 / 16.1). Purchase obligations are 0.845x backlog (608,650 / 720,306, in thousands), under the limit. The cancellation wording is shown as a fact.
- **ASE Technology Holding (CIK 1122411), a category signal.** Its 2025 20-F (0001193125-26-135585) calls it "a leading provider of semiconductor manufacturing services in assembly and testing". The 20-F says "As of January 31, 2026, we operated an aggregate of 25,001 wire bonders" and that the number of bonders "is commonly used as a measure of the packaging capacity". Its quarterly results 6-Ks give:
  - ATM (assembly, testing and materials) equipment capex: US$2,063M in 3Q26 vs US$736M in 3Q25, +180%. The group figure is US$2,104M vs US$779M, +170%.
  - "Number of Wirebonders": 24,801 vs 25,120, -1.3%, falling every quarter since 3Q24 (25,373), eight declines in a row.
  - "Number of Testers": 8,831 vs 7,066, +25%.
  - Testing's share of group equipment capex: 51% (US$1,067M of 2,104), up from 26% (US$199M of 779).
  - Sources: results 6-Ks 0000950103-26-016324 (3Q26), -26-011351 (2Q26), -26-006339 (1Q26), -26-001661 (4Q25) and -25-013870 (3Q25).

  Neither KLIC's 10-K nor ASE's 20-F names the other. ASE lists its packaging-equipment suppliers "including" All Ring Tech, Marketech International, Grand Process Technology, Tokyo Electron and Lam Research. So ASE is read-across for the wire-bonder category, not a KLIC customer. Its reading is **boom without the category**: capex is up but wire bonders are not leading, and replacement demand is not ruled out. The reading stays provisional until the window after KLIC's FY2026 bookings closes.

### What exists today
Little of what this check needs.
- **Customer concentration** is a free-text quote in `research/backlog/records.json` risks: kind `customer_concentration` in 59 of 184 companies (60 quotes), `cancellable` in 83 companies (87 quotes, the 83 that item 6 cites). Customer name, revenue share, receivables share and period are not fields. KLIC's quote is a broken table row.
- **`sectors/datacenter/data/relationships.json`** has 3,672 relationships. It already has structured customer fields: `commitment` `customer` on 287 rows, `material_customer` on 14, `exposure_pct` on 17. But none of the 12 backlog-screen passes (the priority six are among them) has a `supplies` row. POWL, KLAC, VSH and PKE appear as subjects only in 14 `competes_with` or `mentions` rows. The only customer-side rows are two filers that `purchases_from` VSH (plus one `contract_with` VSH), so no priority-six supplier has a list of its customers.
- **Chain files.** Every chain file's `buyers` list is empty. The only named counterparties are maker `agreements[].counterparty` and `qualified_with`, and KLIC has neither.
- **`sec_edges.json`** lists 157 tracked companies in 13 tiers, from raw materials to hyperscalers. 112 have a CIK (among them Amkor 1047127, ASE 1122411, Micron, Intel and TSMC). The engine already fetches their latest annual report and 10-Q.
- **`docs.json.gz`** already holds ASE's 2025 20-F, Amkor's FY2025 10-K and 3Q26 10-Q, and 57 6-K documents from full-text search, none of them an ASE results release.
- **`research/customer_investments.json`** covers customers investing in or prepaying suppliers: equity, warrants, convertible notes and prepayments; 36 candidates, 27 confirmed. It does not cover customers' own capex.
- **SEC tooling:**
  - `http.fetch` is cached and paced.
  - `structural.filings()` lists every form, 6-K included, with its primary document; no acceptance time yet.
  - `filing_text.latest_docs` fetches the latest 10-K/20-F/40-F and 10-Q only.
  - `evidence_docs.recent_8k` parses index pages for EX-99 exhibits.
  - `fundamentals.py` reads companyfacts. Its `ifrs-full` fallback covers only revenue and net income, and `_rows` reads only USD units, which for a 20-F filer are convenience translations at each year's own rate. Capex and operating cash flow come only from US-GAAP tags, so Amkor's capex is read and ASE's is not. No inventory, receivables, PP&E, contract-liability or purchase-obligation tags are read.
- **Extraction** follows one pattern: workflow output JSON carrying quote, URL, class and review status, imported by `backlog.py import` and `deepdive.py import`.
- **Scoring.** `aggregate._gates` has a `no_open_conflicts` rule, but nothing builds the conflict list yet. `score.customer_confirmation` scores 25 points for a customer investment or a corroborated relationship, 15 for a binding agreement or EX-10 exhibit, and 5 for a customer named only in the company's own releases.
- **Planned, not built:** item 3's `anchor.py` (`anchor suppliers`, `reverse`), and item 6's `capacity_facts.py` and `backlog_measures.py`.

### Data sources
- **SEC (allowed hosts, free).**
  - Supplier 10-K/10-Q: concentration note, receivables concentration, purchase obligations, backlog and cancellation wording, contract liabilities, inventories.
  - US customers' 10-K/10-Q: capex, PP&E, purchase commitments, prepayments to suppliers.
  - Foreign customers' 20-F and 6-K: ASE's results 6-K has a three-column table (current, prior and year-ago quarter) with ATM and EMS (electronic manufacturing services) equipment capex, wire-bonder and tester counts. Each table value therefore appears in up to three filings, so it is cross-checked up to twice (in the five fixtures only 3Q25 appears three times; 3Q24, 4Q24, 1Q25 and 3Q26 appear once). The packaging / testing / EMS split of group capex is given for the current quarter only, in the Liquidity and Capital Resources text, and is not cross-checked.
  - XBRL companyfacts covers 10-K/10-Q and 20-F facts, not 6-K tables, which are parsed from the HTML.
- **Foreign exchanges (not reachable from here; each host only when the user allows it, Decision 29).** www.cninfo.com.cn and static.cninfo.com.cn (Shenzhen and Shanghai filings), mops.twse.com.tw (Taiwan), dart.fss.or.kr (Korea), disclosure2.edinet-fsa.go.jp (Japan, EDINET) and www1.hkexnews.hk (Hong Kong). Exact hosts are to confirm when each is first allowed.
  - Reports are in the local language. The original passage is stored with a translation, marked `translated` with the method.
  - A figure counts as `verified` only with the exchange's own document id, URL and publication time in place of an SEC accession and acceptance time. Without a publication time it is NA `NOT_KNOWN_YET` in any as-of run.
- **Not used:** earnings-call transcripts, paid data, and IR pages (an IR figure counts only when the same figure is in a filing).

### Design
- **Customer map** (`research/demand/customers.json`).
  - Sources: customers named in the supplier's own filings (10% customers, receivables concentration, MD&A), each with revenue and receivables share, period, accession and quote; customers whose own filing names the supplier (item 3's `reverse`); and counterparties from chain research where they exist, marked `research`, class `hypothesis`, with `known_from`.
  - Each customer is matched to an SEC CIK, an exchange code or "private".
  - `role` is `customer`, `distributor` or `in_house` only when a filing says what the counterparty does with the product; being listed in a 10% customer table sets `role: unknown`. Haoseng is `unknown` (`CUSTOMER_ROLE_UNKNOWN`) until a filing says what it does; KLIC's 10-K never calls it a distributor. A distributor or unknown-role customer is not read for a category: its share counts as not checked (`CUSTOMER_ROLE_UNKNOWN`) unless a filing names its end customers.
  - Every row carries `knowable_at`, the acceptance time of the filing it came from. An as-of run uses only rows knowable by that date, through item 6's `as_of_view`. Example: Haoseng first appears in KLIC's FY2025 10-K (0000056978-25-000081), as 13.0% of receivables at 4 October 2025 while under 10% of revenue; it enters the map at that filing's acceptance, and its revenue share (16.1%) arrives only with the FY2026 10-K.
- **Customer signals** (`research/demand/signals.json`, append-only).
  - Controlled `signal_type`: `equipment_capex_total`, `equipment_capex_by_type` (packaging, testing, EMS, other), `installed_count` (with the filing's own label, e.g. "Number of Wirebonders"), `prepayment_to_suppliers`, `purchase_commitments`.
  - Capacity, utilization and capex-guidance statements are item 6's `capacity_facts` rows, read for the customer's CIK and linked here, not new types.
  - Each signal carries: value, unit, label as filed, scope (segment or group), currency, period end, accession, URL, quote, `knowable_at`, `source_kind: filing`, and class `verified`.
  - Only reported counts and capex decide a reading. Prepayments, commitments and item 6 facts are context.
  - Series rules:
    - a value that appears in several filings must agree (ASE's 3Q25 counts appear identically in the 3Q25, 4Q25 and 3Q26 6-Ks);
    - a revision is a new row from the later filing, never an overwrite;
    - a 20-F count dated after a quarter end is its own dated point, never used to cross-check a quarter column (testers 7,456 at January 31, 2026 vs 7,359 in the 4Q25 column).
- **Parsers.**
  - `engine/ingestion/sec/fpi.py` (foreign-private-issuer forms) lists 6-K and 20-F filings with `structural.filings()` and fetches with `http.fetch`.
  - On each ASE earnings date there are two 6-Ks: the tables are in the primary document of the text release (e.g. `dp255760_6k.htm`), not in the slide deck. For filers that put results in an EX-99, the index parse in `evidence_docs.recent_8k` is reused.
  - A table reader keyed on the row label pulls the three columns. One layout per company where needed, ASE first.
  - Amkor needs no parser: its total capex is tagged in XBRL and read by `fundamentals.py`. It has no breakdown or counts, and includes its Arizona facility, so it is labelled the broader scope.
  - Readers for non-SEC exchanges go in `engine/ingestion/exchanges/`, one module per host.
- **Supplier risk flags** (`engine/demand/supplier_risk.py`, all `calculated`, each showing its inputs and filings, with `knowable_at`). Shown beside the verdict; they never set it.
  - **Receivables-to-revenue concentration** per named customer: Haoseng 2.02x (32.6 / 16.1), Huatian 1.64x, though Huatian was 2.53x in FY2025 (30.3 / 12.0), before the upturn. It is compared exactly over the rounding range of the filing's one-decimal percentages, and a range that straddles the limit is undecided. It reflects payment terms and year-end shipment timing as much as demand.
  - **Purchase-commitment cover**: purchase obligations / backlog, 0.845x (0.723x a year earlier). Commitment growth is shown against backlog growth (3.43x vs 2.94x).
  - **Customer deposits**: contract liabilities / backlog, 8.9%, with the first non-current portion.
  - **Concentration trend**: top-ten customer share and its change (64.5% from 54.8%).
  - **Inventory growth** against revenue growth.
  - **Cancellation exposure** is item 6's `backlog_measures` tier, read here, not redefined; the filing's wording is shown as a fact.
- **Readings and verdict** (`engine/demand/verdict.py`).
  - Every limit is a hypothesis in `engine/demand/demand_v1.json`: `min_coverage` 20% of the supplier's latest fiscal-year revenue; `min_move` (year-on-year change at a quarter-end for counts, four-quarter sums for capex reported by machine type) and `min_capex_growth` (four-quarter sums); `window_quarters` 0-3 (from the booking period to three quarters after it); `recv_rev_ratio_max` 2x; purchase-commitment cover limit 1.0x; and the reason codes with a `fetch_hint` each.
  - The file is frozen with a SHA-256 test before item 4 reads any result, as `tests/test_pillars_config.py` pins `pillars_v1.json`.
  - Comparisons use `engine/scoring/pillars/compare.py` (exact).
  - Only customers with a verified link (named in the supplier's filing, or naming the supplier in theirs) are counted. Read-across customers are shown, never counted.
  - Per customer and product line, a reading:
    - **leading**: the category (an installed count for that machine type, or capex reported for that machine type) is up by at least `min_move` year on year at two consecutive quarter-ends, and faster than the customer's other reported categories. A broader bucket, such as ASE's packaging capex (+86%, not split by tool type), is context and never confirms. When a count and a bucket disagree, the count decides.
    - **boom without the category**: equipment capex in the scope holding the category is up by at least `min_capex_growth`, but the category is flat, down, or no faster than the others. Carries `replacement_not_excluded`.
    - **contradicting**: the category is down by more than `min_move` while capex in that scope is not up, or a filing states a cancellation or deferral of that customer's orders with the supplier.
  - The supplier verdict per product line is the first rule met:
    1. `not checkable`: linked customers with readable category data cover less than `min_coverage`;
    2. `contradicted`: contradicting readings cover at least `min_coverage`;
    3. `confirmed downstream`: leading readings cover at least `min_coverage`;
    4. `generic capex boom`: the readings show capex up without the category leading;
    5. otherwise `inconclusive`.

    Readings pointing both ways are marked `mixed`. Coverage is labelled "share of company revenue", because customer shares are not given per product line.
  - Until every quarter of the window is knowable at the as-of date, the verdict is provisional with `WINDOW_OPEN`. KLIC's FY2026 window is open until ASE's 2Q27 results are filed (4Q26, 1Q27 and 2Q27 are not yet filed).
  - Each customer not checked carries a code: `CUSTOMER_UNNAMED`, `CUSTOMER_HOST_NOT_ALLOWED` (host named), `CUSTOMER_ROLE_UNKNOWN`, `CATEGORY_UNDISCLOSED`, `WINDOW_OPEN`, or the existing `NOT_KNOWN_YET`, `CURRENCY_MISMATCH`, `RELATIONSHIP_UNVERIFIED`.
  - Verdicts are appended to `research/demand/verdicts.json` with `as_of`, `config_version` and hash, never overwritten.
- **Scoring plug-in.**
  - No v1.0 pillar, threshold, rule or code changes; `pillars_v1.json` is untouched.
  - No verdict or flag enters the conflict list automatically. When a reviewer confirms that a customer's own filing contradicts a specific claim in the supplier's filing (for example, a capex cut at a customer the supplier names as its growth driver), the reviewer records a reviewer note, which is already on the v1.0 conflict list. The note goes on the (company, chain) record of the chain that product line serves.
  - Verdicts and flags are shown beside S1-S4.
  - A demand pillar can be proposed for v1.1 only after item 4 reports forward excess return by verdict, each verdict a separate group and `not checkable` included, on episodes not used to motivate it. The limits here were set while reading KLIC and ASE in the AI-infrastructure episode, so that episode cannot be the test. Verdicts resting on one customer's signal are clustered by that signal. With fewer than 15 checkable verdicts the result is "too few to judge" and no pillar is proposed.
- **Competitor read-across.**
  - A customer's category signal is evidence about that category at that customer, not about any one supplier: share can move between bonder makers while the fleet shrinks.
  - Signals are stored once per customer and shown on every supplier page for that category, as `hypothesis` when the supplier has no verified link to the customer.
  - Read-across never sets a verdict or raises a conflict.
  - A customer that makes the tool type itself (`in_house`, only when a filing says so) is shown but not counted.
- **Outputs.** All public, written with `licensing.write_json`, none under an `EXEMPT` path of `tests/test_public_files.py`:
  - `research/demand/customers.json`;
  - `signals.json`;
  - `verdicts.json`;
  - `research/demand/<sector>.json` and `.md` (flags and verdicts);
  - `research/demand/todo.md` (customers needing a host or a hand read, grouped by `fetch_hint`);
  - `sectors/<sector>/site/demand.json`.
- **CLI.**
  - `python -m engine.demand --sector datacenter --tickers KLIC [--as-of 2026-12-12]`;
  - `... customers` builds the map;
  - `... todo` writes the to-do list.
- **Site.**
  - A "Customer demand check" section on `web/app/backlog/[ticker]/page.tsx` (there is no `/companies/[ticker]` route; all 12 screen passes have a deep-dive page), right after "The backlog, re-checked", because it tests that backlog.
  - It shows the verdict, the linked customers checked and their share of revenue, a small inline-SVG series chart per signal (the site has no chart library; e.g. ASE wire bonders vs testers), the risk flags, read-across signals, and the customers not checked with their codes.
  - Data comes from `getDemand()` in `web/lib/data.ts`, reading `sectors/<sector>/site/demand.json`, which is added to the `DATA` list in `web/next.config.ts`.

### Outputs and evidence classes
- **Customer and supplier figures read from filings:** `verified`.
- **Ratios, growth, coverage shares and flags:** `calculated`.
- **Capex guidance (item 6 `capex_planned` rows):** `management_projection`.
- **Chain-research counterparties and read-across links:** `hypothesis`.
- **Readings and verdicts:** `hypothesis`, labelled as a research reading.
- **Translated passages** keep the original text and a `translated` flag.
- Everything here is filing figures only; nothing is price-based. Results of rank-independent runs (the 12 passes and the KLIC example, on a fixed schedule) are public. Results of queue-driven runs (the top 30, the intersection lane and holdings) stay in `private/research/demand/` under the membership rule, until the same company is reached by a rank-independent run.

### Edge cases and failure modes
- **Machine counts.** ASE's 6-K rows carry no definition; the 20-F says "operated". The series is compared only with itself over time, and a label change breaks it.
- **Segment vs group totals** (ASE ATM US$2,063M vs group US$2,104M): store both and name which one is used.
- **Broader scopes.** A capex total that includes buildings (Amkor's Arizona facility) is a broader scope.
- **Distributors and unknown roles** hide the end customer.
- **Customer listings.** Customers listed in mainland China file on cninfo, H shares on HKEXnews; an unlisted customer files nowhere we can read.
- **Fiscal calendars.** KLIC's fiscal year ends on a Saturday around 30 September (3 October 2026, 4 October 2025, 28 September 2024); ASE's quarters are calendar quarters. Align by quarter end and show the gap.
- **Replacement demand** can raise a supplier's sales while the installed count is flat.
- **Capex by category** may mix new tools with upgrades.
- **Currency.** ASE's 6-K states equipment capex in US$ and the rest in NT$. In companyfacts, its 20-F facts come in TWD and in USD convenience translations at each year's rate. So growth is computed within one series in its own currency, USD convenience rows are never compared across years, and series in different currencies are never combined (`CURRENCY_MISMATCH`).
- **Lag.** The lag between booking and installation is a window, not a fixed number (`window_quarters`).
- **Rounded percentages.** Rounded concentration percentages make boundary cases undecidable; they are left undecided, as in S7.

### Tests and acceptance criteria
`tests/test_demand.py`, with fixtures from the five ASE results 6-Ks in `tests/fixtures/demand/`:
- The fixtures parse to the nine-quarter series 3Q24-3Q26, with every overlapping column agreeing:
  - wire bonders: 25,373, 25,328, 25,222, 25,156, 25,120, 25,001, 24,926, 24,815, 24,801;
  - testers: 5,966, 6,300, 6,686, 6,797, 7,066, 7,359, 7,585, 8,348, 8,831;
  - ATM equipment capex (US$M): 588, 616, 869, 942, 736, 704, 963, 1,646, 2,063.
- A conflicting overlap is flagged.
- The KLIC concentration note gives Haoseng 16.1% / 32.6% and Huatian 13.5% / 22.2%.
- Purchase-commitment cover = 0.845.
- KLIC's verdict is `not checkable`, the Haoseng flag is raised (2.02x), and the verdict is unchanged by it.
- The ASE wire-bonder reading is `boom without the category`, marked read-across and provisional (`WINDOW_OPEN`).
- ASE's packaging-capex rise does not confirm, and a +0.06% year-on-year count rise at two consecutive quarter-ends does not confirm.
- A synthetic linked customer with a leading count above `min_coverage` gives `confirmed downstream`.
- A distributor gives `CUSTOMER_ROLE_UNKNOWN`.
- An as-of date before the FY2025 10-K's acceptance excludes Haoseng; a date between the FY2025 and FY2026 acceptances includes it with a receivables share (13.0%) and no revenue share.
- A cninfo-only customer gives `CUSTOMER_HOST_NOT_ALLOWED`, with the host named.
- Translated passages keep the original.
- No verdict or flag reaches the conflict list without a reviewer note.
- `demand_v1.json`'s hash is pinned, and equals the hash in exp-v1's params.
- A queue-driven run writes nothing to tracked files; the public files are identical with and without a snapshot.
- Flags that need item 6 show `NA` when item 6's measures are absent, and the verdict is unchanged.
- Files pass the public scan.

Checks: the ASE series hand-checked against all five filings with zero mismatches; the customer map for the 12 screen passes hand-checked against their 10-K concentration notes.

### Dependencies
- **Item 13:** the research queue and intersection lane, which choose the queue-driven runs (private).
- **Item 6 (flags and context only; the verdict does not need it):** backlog series, the cancellation tier in `backlog_measures`, contract balances and inventory in `fundamentals.py`, and customers' `capacity_facts`. Until item 6 exists, the flags that need it show `NA`.
- **Item 5:** 6-K detection and acceptance times for `knowable_at`; until then the filing date is used, flagged.
- **Item 3:** `anchor suppliers` run with a customer as the anchor reads the suppliers it names (e.g. ASE's 20-F equipment-supplier list); `reverse` finds filers that name a company as a customer.
- **Item 4:** tests the verdict before any v1.1 pillar.
- **Pillar section:** reviewer notes on the conflict list.
- **Decision 29:** foreign exchange hosts are a user decision.

### Phasing and effort
1. (S) `demand_v1.json` frozen first, its sha256 pinned in exp-v1's params. Then the supplier side from 10-Ks: concentration note, receivables concentration, purchase obligations, contract liabilities, and the risk flags (`NA` where item 6 is needed). Queue-driven and private (Build phase 2): the current top 10, then the rest of the top 30 and the intersection lane. Rank-independent and public, on a fixed schedule (Build phase 4): the 12 screen passes, the priority six first.
2. (M) `fpi.py` and the ASE 6-K series; the KLIC worked example end to end.
3. (M) Customer map and readings where linked customers file with the SEC, in the same order (top 10, then the top 30 and the lane, private; the 12 passes, public); the links table (public part from rank-independent runs only). Steps 1-3 run on the queue in Build phase 2 and on the public set in Build phase 4; exp-v1's counted period starts when they cover the top 10 (item 9, P6).
4. (S) Site section.
5. (M, needs hosts) Foreign exchange filings with translation, starting with cninfo for Tianshui Huatian and an identity check for Haoseng.
6. (later) A v1.1 demand pillar proposal, once item 4 can test it.

## 12. Screener import and dated snapshots

### Goal
Import every ranking export the user makes from Stock Analysis or Portfolio123, unchanged, as a dated, write-once, hash-checked snapshot keyed by CIK. Show rank changes, entries and exits between snapshots. Compute the overlap with supply-chain discovery (the intersection). Feed the research queue (item 13), the books (item 9), the watchlist priority (item 5) and, when an export carries estimates, the consensus store (item 7). Nothing from an export reaches a tracked file. User priority 1.

### What exists today
- Nothing imports a screener, and no screener file exists in the repo or in this container. The user's saved 671-company screen (401 ranked) is on the user's PC. On 2026-12-12 the user said they can provide a processed screener snapshot with calculated rankings (a derived research file, not a fresh Portfolio123 export; no saved Portfolio123 export was found) and an earlier screener export with different coverage and columns. Each is imported privately as it is, labelled with its source and how its ranks were made, with the original file kept unchanged.
- Pieces to reuse:
  - `engine/ingestion/market_data/__init__.py`: `CSVProvider` and `quotes_paths()` read a private CSV first and label its rows licensed.
  - `licensing.py`: `public_view`, `write_split`, `write_json`, `read_full`, `private_twin`, `scrub`.
  - `engine/discovery/recursive.py`: `sec_tickers()` (`company_tickers.json`, ticker to CIK), `resolve()`, `_same_company()`, `_ticker_candidates()` (fixed by D1).
  - `sec_search.profile(cik)`: float and SIC from SEC data.
  - `backlog.confirmed_suppliers()`: a CIK-keyed supplier list. Its tickers were copied from chain-research text, the cause of the APAM error; D1's identity helper replaces that logic and is shared here.
  - `connections.companies()`: 418 makers that appear in two or more chains.
  - Tests: `tests/test_public_files.py` and the value guard in `tests/test_quotes_private.py`.
- The engine uses only the standard library plus `anthropic`. openpyxl 3.1.5 is installed in this container but is not in `requirements.txt`.

### Data sources
| Source | Provides | Access | Terms (to confirm) | Shown | Point in time |
|---|---|---|---|---|---|
| Stock Analysis screener export (CSV, Excel or Google Sheets) | The rows matching the saved screen and the columns of the selected view. Likely default headers: "No.", "Symbol", "Company Name", "Market Cap", "Stock Price", "% Change", "Industry", "Volume", "PE Ratio", plus chosen indicators (to confirm on a real export) | Manual download by the user; Pro allows 1 download a day | Personal, manual use; no bots or scrapers; no competing database; no AI training | Private only | Only if captured on the day; today's export lists survivors only |
| Portfolio123 screen report or ranking download | "Ticker", "Name", the report columns, and "Rank" when a ranking system is attached (likely a 0-100 percentile, higher is better), possibly node ranks | Manual download; DataMiner or API later only if the terms allow | Without a vendor data licence: 500-ticker cap within 9 days, back-dated downloads of 10 or more days mostly N/A, 100-column limit; ranks downloadable without a licence | Private only | The screen's as-of date; captured on the day |
| SEC `company_tickers.json`, `company_tickers_exchange.json`, submissions | Ticker to CIK, exchange, listing status | `http.py` | Free, public | Public | Daily vintages kept by item 4's store |

### Design
- **Package** `engine/screener/`: `formats.py`, `snapshots.py`, `diff.py`, `overlap.py`, `consensus_bridge.py` (item 7) and `__main__.py`. Identity comes from D1's `engine/ingestion/sec/identity.py`. The queue builder is item 13.
- **CLI:** `python -m engine.screener import <file> --provider stockanalysis|p123 --screen <name> --as-of YYYY-MM-DD [--captured-at <UTC time>]`; `python -m engine.screener diff <screen> <as_of_1> <as_of_2>`; `python -m engine.screener overlap <screen> [--as-of D]`.
- **Readers.**
  - Detect the provider from the headers, or take `--provider`.
  - Map headers through a versioned column map (`column_map_v1.json`): lower case, snake_case, with the raw header kept.
  - Parse numbers: raw numbers and abbreviations (1.23B), percent strings and fractions; "-" or blank is missing (None), never zero.
  - CSV first. XLSX (one sheet) only after openpyxl is added to `requirements.txt`.
- **Rank.** Stored as `rank_value` (as given), `rank_position` (ordinal 1..n after the screener's own filters; ties keep export order), `rank_kind` (`percentile` or `ordinal`) and `rank_source` (the column or sort, and the ranking-system name). Stock Analysis has no native composite rank: the user's rank may be the sort position ("No.") under a chosen sort, or a column the user computed (to confirm with the user). The importer records which.
- **Identity.** Every row resolves to a CIK (Shared foundations, ticker and listing identity). A ticker is accepted only when SEC's table maps it to that CIK on the snapshot date and the names agree (`_same_company`). Unresolved and conflicting rows are listed, never dropped. They stay in the snapshot, flagged, and get research level 0 in book B's rule. Each row also carries its current eligibility or coverage reason from D1 (for example "no current SEC reports"), privately, with the filing that shows it (confirmed by the user, 2026-12-12).
- **Write-once snapshot** (item 4's store primitive):
  - raw bytes at `private/screener/raw/<provider>/<as_of>/<sha12>-<original name>`, made read-only;
  - a manifest row in `private/screener/manifest.jsonl` (append-only, hash-chained): `snapshot_id`, provider, screen name and settings text, `as_of` (the screen date), `captured_at` (export time, UTC), `imported_at`, sha256, row and column counts, `column_map` version, a plan and limits note, `licence_class: licensed`;
  - the normalised JSON at `private/screener/snapshots/<provider>/<screen>/<as_of>.json`;
  - the same bytes again are a no-op; different bytes for the same (provider, screen, as_of) are refused.
- **Diff.** Entries, exits and rank moves between two snapshots, computed, never by editing a snapshot.
- **Overlap and the intersection.** For each ranked CIK: `in_backlog_records`, `chain_maker`, `screen_v0_status`, `deep_dive`, `discovered_via`, `first_seen`, `first_snapshot` (the `as_of` of the first snapshot that ranked it). `intersection` = ranked, and a chain maker, backlog record, deep dive or evaluated candidate whose `discovered_via` is on the closed list (`chain`, `backlog`, `candidate`, or `anchor` for the pre-pivot KLA and Teledyne runs and anchors that supply-chain discovery itself found; Pivot section). `queue` and `queue_neighbour` never count. `intersection_strict` also needs `first_seen` < `first_snapshot`. The overlap report gives both, at top 10, 30, 50 and all ranked, and the screen v0 passes among them.
- **Intersection tracker (private).** At every snapshot, `private/screener/intersection/<as_of>.json` freezes the intersection and the strict variant: count, members with rank position and `discovered_via`, entries and exits since the previous snapshot, and the snapshot sha256. It is write-once like the snapshot. Forward returns are scored later from end-of-day history (item 4 phase 7), and item 13's intersection lane reads it.
- **Public by-products.** `research/identity/ticker_map.csv` (CIK, ticker, name, exchange) is built from SEC's whole ticker list, so it reveals no screen membership; it replaces item 1's planned `research/backtest/ticker_map.csv`. Identity conflicts for screener rows are private.
- **Consensus bridge.** When an export carries forward estimates, they are appended to item 1's consensus store with `captured_at` = export time (item 7).
- **Source differences (Decision 40, answered by the user).** A screener's own share-growth figure is kept as that source's figure, labelled with its source, field and date, beside D1's figure, which alone sets the dilution flag and the exit trigger. Where the user's screen applies its own dilution rule, the private record shows both outcomes: that rule's (its threshold stays private) and screen v0's informational flag. The original snapshot is kept unchanged.
- **Feedback** to the ranking (the arrow M → C) is a private note of suggestions; the importer never writes back to a screener.

### Outputs and evidence classes
- Ranks, scores, factor columns, prices, caps and estimates: `source_kind` `market_data` or `consensus`, licensed, private, never `verified`. `rank_position` is `calculated` from the export, licensed.
- Identity matches: `verified` (a SEC table row) when the CIK agrees; conflicts stay `hypothesis` until resolved.
- The intersection flag and the overlap report: `calculated`, private.
- Public: the identity map from SEC's whole list, and the head line in `research/heads/screener.txt` (area, `as_of`, `captured_at`, source, sha256, and the row count once the providers' terms allow public counts; Shared foundations, Decision 39), never names, ranks or values. Intersection counts are public only under the aggregate-count exception (Decision 39).

### Edge cases and failure modes
- Ticker reuse and errors (APAM): CIK agreement is required.
- Share classes (BRK.B against BRK-B); Portfolio123 suffix conventions for classes and delisted names are to confirm.
- Duplicate rows, ties, blank ranks, a rank column missing from the export.
- Mixed data dates: the screeners' refresh times are unknown. Record `captured_at` and the data date the source shows; test it on the first snapshots.
- A changed screen definition starts a new screen name or version.
- A truncated export (Portfolio123's 500-ticker cap; a Stock Analysis row limit, to confirm): noted in the manifest, never used as the full universe.
- Back-filled history is refused for the live experiment. Portfolio123 point-in-time reconstructions for the retrospective test are a separate, labelled dataset.
- A day not captured cannot be fetched later (Portfolio123 back-dated N/A, to confirm).

### Tests and acceptance criteria
New `tests/test_screener_formats.py`, `test_screener_identity.py`, `test_screener_snapshots.py`, `test_screener_diff.py` and `test_screener_overlap.py`, with synthetic fixtures in both formats in `tests/fixtures/screener/`. No real export is ever committed.
- Formats: both synthetic layouts parse; "1.23B", "12.5%" and "-" parse as specified; the column-map version is recorded.
- Identity: an APAM row resolves to Artisan Partners (1517302), never to Universal Stainless; a conflicting ticker is listed; an unresolved row is kept and flagged.
- Snapshots: re-importing the same bytes is a byte-identical no-op; changed bytes for the same as_of are refused; the raw file is read-only; the manifest hash chain detects a one-byte edit.
- Diff: entries, exits and moves are right on a two-snapshot fixture.
- Overlap: a company with `discovered_via: queue` or `queue_neighbour` is not in the intersection; a supplier found by `anchor suppliers` from a queue anchor inherits `queue_neighbour` and is not in it; a KLA or Teledyne `anchor` find is; `intersection_strict` drops a company whose `first_seen` is on or after its `first_snapshot`.
- Tracker: one write-once file per snapshot; entries and exits match a two-snapshot fixture; re-running on the same snapshot is a byte-identical no-op; nothing is written to tracked files.
- Guards (`test_public_files.py` extended): no spreadsheet extension or screener path tracked; licensed column names caught after header normalisation; `next.config.ts` `DATA` lists no `private/` or screener path; a sentinel test that `SCREEN_LICENSED` keys never reach tracked files.

Acceptance (private, on the user's file): importing the saved 671-company Stock Analysis screen reproduces the user-reported overlap. Top 10, 30 and 50: 0. All 401 ranked: 16. Ranked and passing screen v0: 2, the two companies and rank positions the user reported, held in the private fixture `private/screener/acceptance/user-overlap-2026-12.json` (written in Build phase 0; not named here). The test runs against the backlog files as of the user's check and again after D1, which changes some screen statuses; any difference is explained before anything else uses the import.

### Dependencies
D1 (identity helper); item 4 phase 0 (store primitive); Decision 30 (storage; answered in principle, with a backup after each change until the durable store exists), Decision 31 (source of record and frequency; answered), Decision 39 (terms; checked per clause, so manual exports and private storage proceed). Feeds items 13, 9, 5, 7, 14 and 15.

### Phasing and effort
1. (S) Synthetic fixtures, the Stock Analysis CSV reader, identity, the write-once snapshot, the guards.
2. (S) The Portfolio123 reader, diff, overlap, and the private acceptance test on the user's file (Build phase 1); the intersection tracker (Build phase 2).
3. (S) The private Rankings page `/research/rankings`: snapshots, rank changes, entries and exits, the intersection flag and tracker (Build phase 4).
4. (S) XLSX, if needed.
5. (M, later) Portfolio123 DataMiner or API, only if the terms allow (to confirm).

## 13. Research record and research queue

### Goal
Give every company found by either discovery method one continuously updated, dated, append-only research record that answers the user's five questions, with evidence classes and `knowable_at` on every row, a mandatory contradicting-evidence section and explicit exit triggers. Keep a research queue: the top 30 of the latest snapshot, plus the books' holdings and the intersection lane, with each company's research status and what to fetch next. This is the "Investment Research" box of the architecture and the data behind the Research queue and Company intelligence pages.

### What exists today
- Deep dives: 41 companies with thesis, open questions, risks and a review, shown at `/backlog/[ticker]`; their valuation block is merged only from the private copy.
- Candidates: 25 evaluated companies, each with an adversarial review (`/candidates/[id]`).
- Scores (`scores.json`), backlog records (`records.json`, a latest view), the pillar functions (no runner and no `/pillars` route yet).
- There is no `/companies/[ticker]` route; `/companies` is a list page.
- Designed, not built: `pillars todo` (`research/pillars/todo.md`) and item 11's `research/demand/todo.md`.

### Data sources
Item 12 snapshots (private); SEC filings through items 5, 6, 11, 14 and 15 (public); consensus (item 7, private) and prices (item 1, private); deep dives and candidates (own research: `hypothesis` unless a filing confirms a figure); reviewer notes.

### Design
- **Queue:** `python -m engine.research queue --top 30 [--as-of D]` writes `private/research/queue/<as_of>.json`.
  - Per company: `rank_position` (private), CIK, name, intersection flag, `discovered_via`, and research status per module (customer check, competitor set, backlog conversion, filing events, expectations, shared risks, contradicting-evidence search, exit triggers), open questions, what to fetch next (`fetch_hint` reason codes), and the pillar eye-test grid once a runner exists.
  - The books' holdings are always in the queue, even after they leave the top 30.
  - The intersection lane: every ranked company with `intersection` true in item 12's tracker, whatever its rank, is in the queue and in item 5's private priority set. Its lane membership (strict or not) is recorded.
  - N (default 30) and the tie rule (export order) are configurable and recorded.
  - The queue is private. The rank-independent public set (the 12 screen v0 passes) is not part of it and runs on its own schedule.
- **Record:** `python -m engine.research record --cik <cik> [--as-of D]`. Each version is a dated file through item 4's store; the latest full record goes to `private/research/companies/<cik>.json`. The public part, `research/companies/<cik>.json` (via `licensing.write_split`), is written only by the scheduled public run (`python -m engine.research public`) for the public universe (membership rule). A queue-driven rebuild writes only the private twin, even for a company that already has a public part.
  - **Stubs:** a private stub for every company in any snapshot, ranked or not; a public stub for every company with a CIK in the public engine, built on the public schedule whatever the ranking says. A stub holds identity (D1), listing status, what the engine already knows (chain nodes, backlog record, deep dive, scores), and in the private twin only, the intersection flag.
  - **Refresh triggers:** a new snapshot rebuilds the queue and the private stubs; an item 5 event for a CIK with a record rebuilds the sections it affects; queue and holdings records are rebuilt at least weekly; the public stubs and modules are rebuilt on their own fixed schedule; a record not rebuilt for 90 days is `stale`.
  - **Q1, why attractive today:** rank, factor columns and rank history (private, `market_data`); the intersection flag; "why selected" (private); filing evidence that the business is already improving (`verified`, `calculated`).
  - **Q2, what could change earnings in 3-18 months:** claims from item 6 (backlog conversion, capacity), item 11 (customers), item 14 (competitors), item 5 (filing events) and guidance (`management_projection`). Each claim has a horizon window, a direction, an evidence class and the module that produced it.
  - **Q3, what the market expects:** consensus revenue and EPS and the expectations gap (item 7, private, gap `hypothesis`); valuation multiples (item 1, private); implied expectations from item 2 are NA while item 2 is deferred.
  - **Q4, contradicting evidence (mandatory):** item 11 `contradicted` readings and supplier risk flags; item 14 deterioration; item 5 risk filings (going concern, non-reliance 4.02, late-filing NT forms, dilution filings, auditor change); item 15 shared exposures; risk-factor changes; customer concentration and cancellable backlog; D1 identity conflicts; reviewer notes. When nothing is found, the section says `searched_none_found` and lists every check run, with dates. A record without the section, or with an empty section and no search log, is `incomplete`: under R1 it can never be +1, so it is level 0 unless a -1 condition holds (item 9, P4).
  - **Q5, exit triggers (explicit):** each with a rule id, input, threshold, source, check cadence and state (`armed`, or `fired` with date and accession). The default triggers are item 9's kill criteria: backlog fell for two filings; book-to-bill under 1.0 by the S3 function; shares up more than 25% in a year (D1 definition); going-concern language; bankruptcy, change of control or delisting (D1 `listing_status`). Also tracked, as information: thesis claims past their due date without confirmation (a `contradicted` verdict already gives -1 in R1 on its own).
    - In book B a fired default trigger sets level -1 under R1 (item 9, P4). A record-specific trigger reaches R1 only through a reviewer-confirmed conflict note. A trigger that cannot be evaluated (its input does not exist yet) stays `armed` and never fires. The default trigger rules are a versioned file whose sha256 is pinned in exp-v1's params.
    - For the mechanical books A and C, leaving the ranks at the next snapshot is the exit; triggers are research information there.
  - **Every row:** claim, value, `evidence_class`, `source_kind`, source (accession, URL and quote, or `snapshot_id`), `knowable_at`, `as_of`, `review_status`. A row without `knowable_at` is treated conservatively as NA `NOT_KNOWN_YET` and is never used in a decision.
  - **Versions** are append-only and hashed. Item 9's decisions reference `{path, sha256, as_of, knowable_at}`. Later edits never change a past decision.
  - **LLM drafting:** any drafted text (a thesis summary, a reading) is `hypothesis` until checked. LLM judgements about past periods are excluded from the retrospective test.
- **Public wording.** The five-question wording is used only in the private twin and on private pages. The public part uses the neutral headings "Filing evidence of business change", "Evidence against" and "Monitoring rules", never words such as attractive, buy, exit, opportunity or thesis, and carries "Research output, not investment advice".
- **Site:** private `/research/queue`; `/companies/[cik]` with the public part, and its private twin locally; the dashboard home `/research` and its navigation (Website plan).

### Outputs and evidence classes
`private/research/queue/<as_of>.json` (private); `research/companies/<cik>.json` (public part, written only by the scheduled public run, membership rule) and its private twin; dated versions through item 4's store. Each row keeps its own class. Rank and market data are never `verified`. A record's overall status (`stub`, `in_progress`, `complete`, `incomplete`, `stale`) is `calculated` from its sections.

### Edge cases and failure modes
- A company leaves the top 30: its record stays (status `dormant`); a holding stays in the queue until sold.
- An identity conflict: the record is held, flagged, and shown in Q4.
- 20-F and 40-F filers have fewer modules; companies with no SEC filings are `not checkable`.
- A record not updated for 90 days is flagged `stale`.
- Membership could leak through public files' content, existence or timing: queue-driven rebuilds write only private twins, public parts change only at the scheduled public run, and a test checks it.
- A company in both the queue and the public universe: the private twin is current; the public part may lag until the next scheduled run. That lag is intended.
- Rank history is licensed: it lives only in the private twin.

### Tests and acceptance criteria
`tests/test_research_queue.py` and `tests/test_research_record.py`:
- top N and ties; holdings always included; an unresolved CIK kept and flagged;
- every row has `knowable_at`, else NA `NOT_KNOWN_YET` and excluded from decisions;
- a missing contradicting-evidence section gives `incomplete`; an empty section needs a search log;
- every exit trigger has a rule, an input, a threshold and a source;
- versions are append-only; a one-byte edit breaks the hash; a past decision's reference still resolves;
- private fields appear only in the twin; a `discovered_via: queue` or `queue_neighbour` company has no public record; queue membership is in no tracked file;
- with the same inputs, a run with a snapshot present and a run without one create the same public files, rows and timestamps;
- a queue-driven rebuild of a company that already has a public part leaves the public part byte-identical;
- an intersection-lane company ranked below 30 is in the queue; an `incomplete` record is flagged for R1 as never +1;
- each refresh trigger rebuilds what it should (a new snapshot, an item 5 event, the weekly rebuild) and nothing else; 90 days without a rebuild gives `stale`;
- a row without `knowable_at` is excluded from decisions; a default trigger whose input is missing stays `armed`;
- the public wording scan finds none of the listed words in public company files;
- the public scan passes.

Acceptance (hypotheses): from a synthetic snapshot the queue and stubs build offline. On the first real snapshot, all 30 queue companies and every intersection-lane company have a stub with identity resolved or a listed conflict, and the top 10 have all five sections, with every row dated. By the end of Build phase 2, every intersection-lane company has all five sections.

### Dependencies
Items 12 (snapshots and the intersection tracker) and 4 (store) and D1. The modules that fill the sections: items 5, 6, 7, 11, 14 and 15; item 5's events also trigger refreshes once it runs. Feeds item 9 (decision inputs, R1's record check and exit triggers) and item 5 (watchlist priority).

### Phasing and effort
1. (S) Queue builder (top 30, holdings, the intersection lane) and record stubs (private for snapshot companies; public for the public universe, on its schedule).
2. (M) The record schema, versions, contradicting-evidence and exit-trigger sections (default trigger rules frozen for exp-v1's params), the refresh triggers, the private queue page.
3. (M) The company page (public part and private twin); the dashboard home `/research` and navigation; the eye-test pillar grid once `annual` and `run` exist.

## 14. Competitor intelligence

### Goal
For each queue company, a peer set with the source and evidence class of each peer, and peer signals (orders, backlog, contracts, capacity) rolled up into an industry reading: accelerating, deteriorating, mixed, or too few peers to tell. The reading is labelled `hypothesis` and is shown beside the company's own figures. User priority 6.

### What exists today
- `relationships.json` `competes_with` rows.
- Chain nodes list every maker of a part (4,642 maker rows over 1,561 parts); other makers of the same node are competitors.
- `connections.py`: makers shared across chains (418 companies, 1,431 links).
- Pillar S6 (qualified competitors) has a structured-field design.
- Item 11 defines read-across: a category signal is shown on every supplier page for that category and never sets a verdict. Item 3 labels suppliers that compete with the anchor `peer`.
- Nothing measures competitors' orders or backlog trends.

### Data sources
- The 10-K "Competition" section (Item 1): named rivals, `verified` for the statement only.
- Same-node chain makers: `hypothesis` unless the maker's verdict level is `filing` or `company`.
- Same 4-digit SIC and size band (cover float): `calculated`.
- Peers' own SEC filings: backlog series (item 6), order and contract 8-Ks (item 5), capacity facts (item 6).
- Peers outside the SEC: `not checkable`, or foreign hosts one at a time (Decision 29).
- No prices.

### Design
- `engine/competitors/peers.py`: a peer set per CIK from the three sources, each peer tagged with source and class, deduplicated by CIK (D1 identity), at most 12 peers, the 10-K-named rivals first.
- `engine/competitors/signals.py`: per peer, latest backlog growth (pairs 330-400 days apart, as S1), book-to-bill (the S3 function), order and contract 8-Ks (item 5 categories) and capacity facts, each with `knowable_at`.
- Industry reading per node or SIC group: `accelerating` when at least two reporting peers show backlog or orders up by at least `min_move` and none down by more; `deteriorating` the mirror; `mixed`; `too few peers` when fewer than two report. Limits are hypotheses in `engine/competitors/competitors_v1.json`, frozen with a SHA-256 test, as `demand_v1.json` is.
- The reading is category-level: share can move between rivals while the industry grows, so a company's own figures are always shown beside it.
- It never sets an item 11 verdict or a book B level. A deteriorating reading is listed in the record's contradicting-evidence section; it reaches R1 only if a reviewer records a conflict note.
- CLI: `python -m engine.competitors --cik <cik> [--as-of D]`.

### Outputs and evidence classes
Public `research/competitors/<cik>.json` and `research/competitors/industry.json` only from rank-independent runs (the public universe or the 12 screen passes, on a fixed schedule). Runs started by the queue write to `private/research/competitors/` (membership rule), and peers found only from a queue company are `discovered_via: queue_neighbour`, researched privately and never counted toward the intersection. Peer lists: as tagged. Peer figures: `verified`. Growth: `calculated`. Readings: `hypothesis`. Site: a section on the company page and an industry strip on `/signals`.

### Edge cases and failure modes
- Peers that are much larger or diversified: segment figures when a filing gives them, else flagged.
- Backlog definitions differ between peers (firm, funded, RPO): never mixed in one reading.
- Peers with no backlog disclosure: not reporting, not zero.
- A rival that is also a customer or supplier: shown with both roles.
- 10-K Competition sections that name no rivals: same-node and SIC peers only, flagged.
- Stale peer filings: excluded after the S1 window.

### Tests and acceptance criteria
`tests/test_competitors.py`: peer sources tagged; same-node makers deduplicated by CIK; a reading needs two reporting peers; a peer outside the SEC is `not checkable`; an as-of date excludes later filings; every row has `knowable_at`; the config hash is pinned; a queue-driven run writes nothing to tracked files and tags new peers `queue_neighbour`; outputs pass the public scan and the membership rule.

Acceptance (hypotheses): for 10 queue companies, at least 80% of the rivals named in their 10-K Competition sections are found; peer backlog figures match item 6's series exactly.

### Dependencies
Item 6 (series, the S3 function), item 5 (events), item 11 (read-across rules), item 3 (`peer` label, rescoped), D1, item 13.

### Phasing and effort
1. (S) Peer sets from 10-K Competition sections and chain nodes.
2. (M) Signals and the industry reading, once item 6's series exists.
3. (S) Site section and strip.

## 15. Shared risk detection

### Goal
Find which companies in the queue and in each book are exposed to the same economic risks: shared customers, suppliers, constrained inputs, end markets, countries and named risk themes. Show the overlaps pair by pair, and flag a book that holds two names sharing a customer or a constrained input. User priority 9.

### What exists today
- `connections.py` and the site's `chains.json`: 1,431 cross-chain links and 418 companies in two or more chains, with shared inputs such as rare earths and gallium.
- `relationships.json` customers and suppliers; customer-concentration quotes in `records.json` (59 of 184 companies).
- Item 9 lists the edge case "concentration shown when two names share a node or customer"; item 11's customer map is planned.
- Nothing computes shared exposure across a book or the queue.

### Data sources
SEC 10-K: concentration notes (ASC 280), segment and geographic revenue (XBRL where tagged; the tags to confirm), risk factors (Item 1A) and properties (Item 2) for countries of manufacture. `relationships.json`, chain nodes, item 11's customer map and links table. Prices only for a private correlation check (item 1).

### Design
- `engine/risk/exposures.py`: an exposure list per company. Types: `customer` (CIK), `supplier` (CIK), `input` (chain node id), `end_market` (controlled list), `country_sales`, `country_manufacture`, `risk_theme` (controlled list, for example export controls, tariffs, single customer, rare earths, gallium and germanium). Each has an evidence class, accession, `knowable_at` and a weight (share of revenue when stated, else unknown).
- `engine/risk/shared.py`: for the queue and each book, the shared exposures pair by pair, with type and the weaker of the two evidence classes, and counts by type. There is no single blended score. `shared_customer` and `shared_input` flags need `verified` links on both sides; read-across is shown, never counted.
- Private: one-year weekly return correlation between holdings, from prices. It sets nothing.
- Alerts: a book holding two names that share a customer or input goes to item 5's private digest overlay.
- CLI: `python -m engine.risk exposures --cik <cik>`; `python -m engine.risk shared --book A|B|C [--as-of D] --private`.

### Outputs and evidence classes
Public `research/risk/<cik>.json` only from rank-independent runs (the public universe or the 12 screen passes, on a fixed schedule); runs started by the queue or a book write to `private/research/risk/` (membership rule), and companies first found there (shared customers or suppliers of a queue company) are `discovered_via: queue_neighbour`. `private/research/risk/books-<date>.json` holds the matrix for the queue and the books. Exposures: `verified` (filing) or `hypothesis` (chain research, risk-theme matching). Overlaps and counts: `calculated`. Correlations: private. Site: a "Shared risks" panel on `/portfolio` (private) and on the company page (public part).

### Edge cases and failure modes
- Unknown weights stay unknown, never zero.
- Conglomerates: exposures by segment when the filing gives them.
- A customer named differently across filings: CIK resolution, else a flagged name match.
- Risk-factor boilerplate: themes only from the controlled phrase list, `hypothesis`.
- Geography in 20-F filers under IFRS: read only where tagged.
- Correlation needs prices: NA until item 1 runs.

### Tests and acceptance criteria
`tests/test_risk.py`: every exposure tagged and dated; an unknown weight stays None; two names sharing a customer CIK are flagged; same-node makers share an input; read-across is never counted; the book matrix appears only under `private/`; a queue-driven run writes nothing to tracked files and tags new companies `queue_neighbour`; public outputs pass the scan and the membership rule.

Acceptance (hypotheses): on the 12 screen passes (public data), shared-customer and shared-input lists match a hand check; for the books, a matrix exists for every rebalance.

### Dependencies
`connections.py`, relationships, item 11 (customer map, links table), item 13, D1. Item 9 reads it. Item 1 for the correlation check.

### Phasing and effort
1. (S) Exposures from existing data: chains, relationships, connections.
2. (M) 10-K concentration, geography and risk-theme extraction.
3. (S) The book matrix and alerts.
4. (S, needs prices) The correlation check.

## The 24-pillar evaluation, version 1.0

**Pivot (2026-12-12): frozen, eye test only.** No pillar is added and no v1.1 work starts (adding pillars is deprioritized). The grid is shown as an eye-test column on queue and company pages (item 13). Two notes for a future v1.1, from D1: F3's data-source text in this spec's v1.0 table ("year-end or cover share counts"; the frozen config itself names only "shares FY-5" and "shares FY0") should name the same cover basis as the one-year dilution definition; and a `DELISTED` reason code would need v1.1, so D1 removes delisted CIKs before scoring instead.

### Goal
Each company gets pass, fail or NA on 24 fixed pillars: eight for financial health, eight for supply-chain strength and eight for investment opportunity, three independent equal-weight categories (33.33% each). Every pillar needs a reproducible calculation or documented evidence, every NA stores a reason code that says what to fetch next, and thresholds are frozen as v1.0 before any backtest. They are research hypotheses, not validated rules. The user's detailed v1.0 supersedes the rough list wherever they differ. The user's note that a specification file and JSON config exist on another service is not usable; the config below is proposed by us. Development focuses on the investment-opportunity category first. Research output, not investment advice.

### What exists today
- `engine/scoring/score.py`: three 0-100 scores (business, investment, evidence), `tally()` with unknown never zero, `situation()` labels, `scores_public`/`situation_public` via `licensing.public_view`, helpers (`stale_shares`, `balance_inputs`, `cached_companyfacts`, `chain_makers`). Gap: `chain_makers` takes the first integer in text `qualified_count`, so "3-5" becomes 3; unsafe for S6.
- `fundamentals.py` (TTM and one-year only; `fundamentals_as_of`, `split_tags`, `split_between`; no multi-year series, diluted EPS, tax, equity, contract-balance tags), `history.py` (quarter-end points, `debt_at`, `shares_at`; no median or valid-observation count), `structural.py`, `metrics.py` (`public_float`), `backlog.py`, `deepdive.py` (41 deep dives; `part_relevance` one value per company; Powell note on working-capital flattering of FCF), chain files (free text `qualified_count`, `qualification`, `capacity`), `licensing.py`, web (`getScores()`, no pillar component or route).
- Not in the repo: consensus or analyst-count source, WACC or beta source, forecast file format, XBRL reads of `EarningsPerShareDiluted`, `IncomeTaxExpenseBenefit`, `ContractWithCustomerLiability`, contract asset tags or `IncreaseDecreaseInContractWithCustomerLiability`.

### Data sources
SEC companyfacts and filing text (public; date-only PIT, so treat a fact as known at the next market open, or at acceptance time once confirmed); chain research and `judgments.json` (own work, not PIT: add `known_from`); prices (item 1, private); typed consensus store (item 1, private); forecast files (item 2, private by default); fixed documented WACC grid in config (public); no beta from prices.

### Frozen config and modules
`engine/scoring/pillars_v1.json` holds `version: "1.0"`, `frozen_on`, the 24 definitions, thresholds with named operators (`gt, ge, lt, le`), windows, band edges, minimum-ranking rules, pattern rules, reason codes with `fetch_hint`, DCF defaults (flagged hypotheses), `public_pillars` and `private_pillars`. A test stores its SHA-256; any edit needs a version bump; every output carries `config_version` and hash. Package `engine/scoring/pillars/`: `compare.py` (Fraction/Decimal; no float comparisons, so 1.10 and 22.5 never flip), `annual.py` (fiscal-year series as of a date, shared with item 1's `normalise.py`), `financial.py`, `supply.py` (takes a chain id), `opportunity.py`, `aggregate.py`, `run.py`, `render.py`. CLI: `python -m engine.scoring.pillars --sector datacenter [--chain gas-turbines] [--tickers POWL,PKE] [--as-of 2026-12-12] [--private]`; `... todo` writes the `pillars todo` list grouped by `fetch_hint` (a list of missing evidence, not item 13's research queue).

Period and per-share rules (all pillars): a fiscal year is a 330-400 day 10-K duration deduplicated by `(start, end)` keeping the latest filing, tolerance 12 days for 52/53-week years; a year-end change or transition period gives NA `FY_GAP`. "Current" = latest completed fiscal year FY0 (Decision 5); five-year averages use FY-4..FY0; "five years ago" is FY-5 (F3, F4, F5, F6 need six annual rows). TTM is used only for S-pillars, O2 and O3. Per share = diluted weighted-average shares, older values put on the latest basis with `split_tags`/`split_between`; unexplained jump gives `SPLIT_UNRESOLVED`. Restated or recast revenue with endpoints on different bases gives `REVENUE_RECAST`. Capex not reported for the same year gives `CAPEX_UNKNOWN`, never zero. Each pillar has plausibility bounds (for example diluted shares within 0.1x-1.5x of basic) giving `IMPLAUSIBLE_INPUT`.

### Pillar definitions (v1.0)
Status per pillar: PASS (1 point, in denominator), FAIL (0, in denominator), NA (excluded). All boundaries are exact.

| ID | Formula | Threshold | Exceptions | Data source | Public/private |
|---|---|---|---|---|---|
| F1 | Five-year normalized P/E = market cap / average annual net income (5 fiscal years) | Pass < 22.5x (22.5 fails) | Negative average earnings FAIL; no earnings data NA; no or stale price NA | Market cap from snapshot (price x cover shares, split-adjusted); `NetIncomeLoss` FY-4..FY0 | Private |
| F2 | Five-year ROIC = average annual NOPAT / average invested capital, computed annually. NOPAT = operating income x (1 - normalized tax rate). IC = book equity + interest-bearing debt - cash and nonoperating investments | Pass > 12% (12% fails) | Mean IC <= 0: NA `IC_NONPOSITIVE` (our documented choice); missing equity or operating income NA. Tax rate config hypothesis: five-year total tax / total pre-tax income when both positive, clamped 15%-30%, else 21%. Operating leases excluded. Non-scored display: ROIC keeping cash in | Filings | Public |
| F3 | Share dilution = five-year split-adjusted share-count CAGR | Pass < 2% a year (2% fails; negative passes) | Splits and reverse splits removed; unresolved split NA | Year-end or cover share counts | Public |
| F4 | FCF per share growth = current FCF/share - FCF/share five years ago. FCF = OCF - capex; per share on diluted weighted-average shares | Pass if difference > 0 AND current value > 0 | Capex unknown, split unresolved, short history NA; `wc_swing_flag` shown | Filings | Public |
| F5 | EPS growth = current diluted EPS - diluted EPS five years ago | Pass if difference > 0 AND current > 0 | Diluted EPS vs NI / diluted shares must agree within 5% else NA `EPS_INCONSISTENT`; split-adjusted | Filings | Public |
| F6 | Revenue CAGR = (end/begin)^(1/5) - 1, endpoints exactly five years apart | Pass > 5% (5% fails) | Recast endpoints NA; `acquisition_driven` flagged, not corrected | Filings | Public |
| F7 | Debt coverage = long-term debt / five-year average annual FCF | Pass < 4x (4x fails) | Average FCF <= 0 FAILS; confirmed zero debt with positive average FCF PASSES (needs explicit zero or reviewer note; missing debt tags alone give NA `DEBT_UNKNOWN`). Long-term debt per v1.0; total interest-bearing debt shown as sensitivity | Filings | Public |
| F8 | Normalized price/FCF = market cap / five-year average annual FCF | Pass < 20x (20x fails) | Average FCF <= 0 FAILS; no or stale price NA | Snapshot plus filings | Private |
| S1 | Backlog growth = current backlog / prior-year backlog - 1 | Pass > 20% (20% fails) | No disclosure NA; pair 330-400 days apart; organic figure used when stated, else reported with `inorganic` flag | Backlog series | Public |
| S2 | Backlog coverage = backlog / TTM revenue | Pass > 0.75x (0.75 fails) | Company-total backlog only; segment-only NA | Backlog series, revenue | Public |
| S3 | Book-to-bill = TTM net orders / TTM revenue | Pass > 1.10x (1.10 fails) | Derived orders flagged estimate; NA when acquisition effect nonzero or scope changed | Backlog series | Public |
| S4 | Backlog per share growth = current backlog/share - prior-year backlog/share | Pass if > 0 | Split-adjusted at both dates; unresolved split NA. Example: backlog 100M to 154M with shares 100M to 157M: S1 pass, S4 fail at -1.9% | Backlog series with paired shares | Public |
| S5 | Capacity expansion | PASS if new productive capacity commissioned within 12 months, or funded expansion scheduled within 24 months, or relevant facility under construction within that window | FAIL if confirmed flat or declining capacity without qualifying expansion; NA if only considering expansion or no reliable information; stated plans are `management_projection`; NA before `known_from` | Capacity facts, filings | Public |
| S6 | Qualified competitors = independent manufacturers able to make the product at required spec and volume | PASS if five or fewer verified alternatives with adequate market coverage | FAIL if six or more verified; NA if the landscape is incomplete (a partial list of three proves nothing); needs `list_complete` | Chain node fields | Public |
| S7 | Supplier replacement time = qualification plus production ramp | Pass > 12 months | PASS if `months_low` > 12; FAIL if `months_high` <= 12; range straddling 12 NA | Chain node fields | Public |
| S8 | Bottleneck exposure = relevant backlog / total backlog | Core >= 50% PASS; Significant 20% to < 50% PASS (20% passes); Minor < 20% FAIL; Unknown NA | Documented revenue-mix proxy allowed when product-level backlog undisclosed and evidence supports comparable order mix; flagged `estimate_flag`, `hypothesis` | `segment_backlog`, deep dives, per chain | Public |
| O1 | Forward P/E = price / next-12-month consensus EPS | Pass < 18x (18x fails) | NTM EPS <= 0 FAILS; no consensus NA; stale price NA; analyst count stored (one is enough) | Price, consensus store | Private |
| O2 | Historical valuation = current EV/EBITDA / five-year median EV/EBITDA | Pass < 1.0x | Previous 20 completed fiscal quarters; at least 12 valid comparable observations else NA (11 NA, 12 ok); exclude periods before major structural changes; current EBITDA <= 0 FAILS | History, `structural.comparable_since` | Private |
| O3 | FCF yield = TTM FCF / market cap | Pass > 5% (5% fails) | Negative FCF FAILS; `wc_swing_flag` shown | Snapshot, filings | Private |
| O4 | Analyst coverage = active independent analyst firms | Pass <= 5 | Confirmed zero PASSES; no analyst provider NA | Consensus store or provider | Private (depends on provider licence) |
| O5 | Public float = market value of non-affiliate common equity | Pass from $20M to $500M inclusive | Cover float (`dei:EntityPublicFloat`, `verified`); older than 456 days NA `FLOAT_STALE`; no tag NA | Filings | Public |
| O6 | Earnings expectations gap = internal forecast EPS / consensus EPS - 1 | Pass >= 15% (15% passes) | Internal forecast must model backlog conversion, capacity, pricing, margins, expenses and dilution; at least two independent analysts; matching fiscal periods and accounting definitions; no consensus NA; unreviewed forecast NA. Example: consensus $4.00, internal $5.10, +27.5% pass | Forecast file, consensus store | Private |
| O7 | Margin of safety = 1 - price / intrinsic value (base case) | Pass >= 25% (25% passes) | Five-year DCF bear/base/bull per item 2 formulas; unreviewed forecast NA. Examples: $75 vs $100 = 25% pass; $85 = 15% fail; $110 = -10% fail | `dcf.py`, price | Private |
| O8 | Expected annualized return = ((Price_5 + Dividends_1..5) / Price_0)^(1/5) - 1 | Pass > 15% (15% fails) | Exit price = sustainable year-five EPS x historical median exit P/E capped at 18x. Examples from $10: $15 = 8.4% fail; $20 = 14.9% fail; $25 = 20.1% pass; $30 = 24.6% pass; $50 = 38.0% pass; tripling in five years needs about 24.57%/yr. Dividends from the forecast; no dividend tag in five years is a confirmed non-payer | `dcf.py`, price history | Private |

Notes. The supplier relationship is not a pillar; if it is unverified (maker verdict level below `filing` or `company`, the `backlog.CONFIRMED` rule), S5-S8 are NA `RELATIONSHIP_UNVERIFIED`. F1 and F8 use market cap per v1.0 (fully diluted shown); O7 uses fully diluted shares per v1.0.

**Powell check (named deliverable, owned here; item 1 consumes the result).** Verified from the FY2026 10-K (accession 0000080420-26-000143, cash flow statement R9.htm): operating cash flow $433.7M (433,690 thousand), capex $18.5M, receivables -$135.4M, and "Contract assets and liabilities, net" +$284.2M (284,199 thousand), a large favourable swing in operating cash flow. The deep dive shows FY2026 FCF about $415M against net income $221M. The line uses the company custom tag `powl_IncreaseDecreaseInContractWithCustomerAssetAndLiabilityNet`. Remaining deliverable: store the R9.htm passage with the pillar input. Rule: if the swing exceeds 25% of OCF (config), set `wc_swing_flag` on F4, F7, F8 and O3 and show it in the explanation. Scores stay on plain v1.0 values; five-year averages in F7/F8 are the stated defence against the swing. The deep-dive `total_debt: 0` and $861M cash are confirmed by the same 10-K's balance sheet (R3.htm): no borrowings and cash $860.8M; equity is $836.9M, so FY2026 invested capital is about -$23.9M (see F2).

### NA reason codes
`NO_PRICE, STALE_PRICE, PRICE_CONFLICT, LICENCE_WITHHELD (status withheld, not NA), FY_HISTORY_SHORT, FY_GAP, TAG_MISSING, CAPEX_UNKNOWN, SPLIT_UNRESOLVED, SHARES_STALE, REVENUE_RECAST, EPS_INCONSISTENT, IC_NONPOSITIVE, DEBT_UNKNOWN, NO_BACKLOG_DISCLOSURE, NO_PRIOR_BACKLOG, BACKLOG_SCOPE_MISMATCH, BACKLOG_ACQUISITION_EFFECT, SEGMENT_BACKLOG_UNDISCLOSED, NO_CAPACITY_INFO, CAPACITY_ONLY_CONSIDERED, COMPETITOR_LIST_INCOMPLETE, QUALIFICATION_UNKNOWN, QUALIFICATION_STRADDLES_THRESHOLD, RELATIONSHIP_UNVERIFIED, EBITDA_HISTORY_THIN, STRUCTURAL_BREAK_UNSIZED, NO_ANALYST_PROVIDER, NO_CONSENSUS, CONSENSUS_THIN, CONSENSUS_MISMATCH, CONSENSUS_NONPOSITIVE (consensus EPS zero or negative, so O6's ratio means nothing), NO_FORECAST, FORECAST_UNREVIEWED, DCF_INPUT_MISSING, NO_PE_HISTORY, FLOAT_STALE, NO_FLOAT_TAG, CURRENCY_MISMATCH, IMPLAUSIBLE_INPUT, AFFILIATE_DATA_INCOMPLETE, NOT_KNOWN_YET (before `known_from`)`. Every code has a `fetch_hint` in the config (what to fetch, from where). Statuses follow the rules: negative earnings fail F1; no earnings data NA; no backlog disclosure NA; unverified supplier relationship NA for affected pillars; stale market price NA for dependent valuations; unresolved split NA for share metrics; never award or deduct points for missing information.

### Phase 0 implementation decisions (v1.0 as built)
The frozen file is `engine/scoring/pillars_v1.json` (the proposal below was its draft); `tests/test_pillars_config.py` stores its SHA-256, so any edit fails the suite until it becomes a new version. The freeze point is commit `0a73602` (SHA-256 `941a45cc...`): two earlier commits carried a draft of the same file under version 1.0 with fewer NA codes, and any result stamped with a different hash for 1.0 predates the freeze. Choices the spec left open, now fixed in code and pinned by tests:
- **Order of checks** in every pillar: relationship gate (S5-S8), then `known_from` (S5-S7), then forecast gate (O6-O8: no forecast, unreviewed), then missing or implausible inputs, then a FAIL the definition makes certain without a price (average earnings or FCF <= 0 for F1, F7, F8; NTM EPS <= 0 for O1; TTM FCF < 0 for O3; intrinsic value <= 0 for O7; nothing left in year five for O8), then price problems (missing, conflicting, older than 7 days), then the threshold. So a company with negative five-year earnings fails F1 even before a price exists. O2 is the exception in effect: thin history (under 12 valid quarters) is NA before "current EBITDA <= 0 fails", because history is an input.
- **Unusable numbers** (text, infinities, magnitudes beyond 10^60) give NA `IMPLAUSIBLE_INPUT`, never a crash; added to the na_codes of S6, S7, O4, O6 and O7. `FY_GAP` is listed for every F pillar and is emitted by the period builder, not the pure functions.
- **Working-capital swing flag** uses the absolute swing against operating cash flow of the same period (a swing distorts FCF either way); exactly 25% does not flag.
- **Stated zero and unusable prices.** A stated book-to-bill of 0 FAILs S3 (it is a real figure, not a missing one). O5 with no float date is `FLOAT_STALE`. O7 with a price of zero or below, or an unusable price, is `IMPLAUSIBLE_INPUT`; a missing price stays `NO_PRICE`. O6 with an unusable analyst count is `IMPLAUSIBLE_INPUT`; an unknown count stays `CONSENSUS_THIN`, and the gates (forecast, drivers, review) are checked before the EPS figures are parsed.
- **S6** counts alternatives other than the company, de-duplicated by name; free text such as "3-5" is never parsed into a count.
- **S7** with only one end of the months range known is NA (straddles) unless that end already decides it.
- **O6** needs the forecast's driver list (backlog conversion, capacity, pricing, margins, expenses, dilution); a forecast that does not show it is `NO_FORECAST`. Consensus EPS <= 0 is NA `CONSENSUS_NONPOSITIVE`.
- **O8** floors the year-five price at zero; dividends must be stated (a confirmed non-payer passes zero), else `DCF_INPUT_MISSING`. The WACC grid is a forecast input set with item 2 in its own file, not part of the frozen pillar config; the frozen file holds only the exit P/E cap (18x), terminal-growth cap (3%) and the WACC - g minimum (4 points).
- **Growth tests** (F3, F6, O8) are decided exactly as end/begin against (1 + rate)^5; the CAGR shown is a rounded display figure, and the exact factor is stored beside it.
- **Unranked labels**: when both kinds of ranking rule fail, the label is Evidence Review (fix the evidence first); every failed rule is listed. A turnaround pattern sends the company to the turnaround queue (labelled "Turnaround queue" in code; not item 13's research queue), unranked, band still shown for information.
- **Public card** shows the 15 filing-based pillars with counts over those 15 ("public view"), the 9 price or consensus pillars as withheld, no overall score, band or lens.

### Scoring, coverage and ranking
- Category score = passes / (passes + failures) x 100 over assessed pillars; no assessed pillar gives null.
- Coverage = (passes + failures) / 24 x 100.
- Overall = (Financial + Supply-chain + Opportunity) / 3, computed only when all three categories have a score, else null and `Incomplete`. Scores rounded half-up to two decimals before banding.
- Possible final range: low = current passes, high = passes + all NA. Example: Financial 7 pass 1 fail = 87.5; Supply-chain 6 pass 1 fail 1 NA = 85.7; Opportunity 4 pass 2 fail 2 NA = 66.7; overall 79.96 (from the unrounded category scores). Together that is 17 pass, 4 fail, 3 NA, giving coverage 21/24 = 87.5% and a possible final range of 17-20 passes out of 24.
- Minimum ranking requirements (else `Incomplete` for count rules or `Evidence Review` for evidence rules): at least six assessed pillars in each category; at least 18 assessed overall; verified manufacturer relationship; existing evidence score >= 60/100; S8 assessed; at least one assessed relative or forward valuation metric (O1, O2 or O3; F1 and F8 are history quality checks, Decision 6); at least one assessed intrinsic-value or projected-return metric (O7 or O8); no unresolved material evidence conflict (conflict list: backlog `check.status` rejected, deep-dive review corrected with open issue, `growth_basis_mismatch`, reviewer notes; an item 11 customer demand contradiction enters only as a reviewer note, never automatically). Consequence stated openly: because O6-O8 are NA until a forecast is reviewed, no company can rank until the first reviewed forecast exists. The user accepts this (Decision 10): the pillars are a quick eye test, so an unranked company still shows its full grid.
- Classification bands: 90-100 Exceptional (immediate deep dive); 80-89.99 Strong (prioritize); 75-79.99 Promising (complete thesis); 60-74.99 Watchlist (monitor); 40-59.99 Weak (revisit after material changes); under 40 Low priority (archive); insufficient data Incomplete (acquire missing evidence).
- **Priority Research** (flag, not a band): ranked, every category >= 60, meaningful bottleneck exposure (S8 Core or Significant), and a passing O7 or O8. v1.0 sets no additional 75 cutoff; it is dropped.
- **Pattern tags** (several may apply; our own hypotheses on top of the bands, thresholds in config, to backtest): Compounder (Financial >= 75, F2, F3, F4, F5, F6 pass); Bottleneck beneficiary (Supply >= 60, S8 pass, S6 or S7 pass); Deep value (O7 pass, or O3 and O2 both pass, with F7 not failing); Turnaround (at least 4 of 8 F pillars fail and S1 or S3 pass; goes to the separate turnaround queue (not item 13's research queue), not ranked, not eliminated; Air Industries is the test case); Speculative growth (S1 and F6 pass, F4 or F5 fail); Value trap (at least two of O1-O3 pass, Supply < 40, Financial < 50). Insiders are not an input in v1.0.

### Per-chain supply-chain scoring
Financial health and opportunity are computed once per company. The supply-chain category is scored against one chain: a company has one S-record per (company, chain), using that chain's node and a per-chain `chain_exposure` block (relevant backlog or revenue in the chain's mapped parts over total). The same manufacturer can be core to aviation and minor to AI infrastructure; the overall score and band are per (company, chain), the company page shows the best chain and links the rest, and unreviewed chain mapping gives NA. Structured node fields (single schema, owned here; items 3 and 6 fill): `qualified_low, qualified_high, list_complete, names[], months_low, months_high, known_from, evidence[{accession, url, passage, class}]`. `score.py` `chain_makers` stops parsing the first integer from text for S6.

### Display
**Eye test first.** The pillar grid is a quick visual check of strengths and gaps, not a verdict or a gate, and a company failing the ranking gates is normal. Every evaluated company is listed on `/pillars`, ranked or not, with its dots, category scores, tallies and coverage; `Incomplete` or `Evidence Review` takes the place of the band label and nothing else is hidden. Default list order: most passes, then fewest fails, so the page is useful before any company ranks.

Per company and per chain: overall score; three rows of 8 dots (green pass, red fail, grey NA, hatched withheld) with category scores; "17 passing - 4 failing - 3 unavailable"; data coverage; possible final range; evidence score; margin of safety (O7); expected annualized return (O8); bear/base/bull values; research confidence; classification (band, queue, pattern tags, Priority Research flag). Every pillar is clickable and opens: calculation with numbers, historical values, filing passage, source URL, reporting period, verification status, explanation. Components `web/components/Pillars.tsx`, routes `/pillars` and `/pillars/[ticker]`, `getPillars()` in `web/lib/data.ts`, reusing `Badge`, `Callout`, `Ext`, `Quotes` patterns.
Public site shows only public pillars (F2-F7, S1-S8, O5 = 15) with tallies labelled "public view". The public Financial row has six pillars (the minimum), Opportunity has one; no public overall score or band, and the page says why. Private page holds all 24, overall, bands, margin of safety, expected return, bear/base/bull, research confidence and the weighted lens. Private (or public if a licence allows): F1, F8, O1, O2, O3, O6, O7, O8, and O4/O5-from-a-licensed-provider; filing-only pillars public. Public files must pass `tests/test_public_files.py`; pillar output must not go under the `research/scores/` exemption (use `research/pillars/<sector>.json` and `.md`, `sectors/<sector>/site/pillars.json`, `research/pillars/todo.md`, history under `research/pillars/history/<as_of>.json`, private twins via `licensing.write_split`).
Flow: discovery (item 3) -> verified supplier -> 24-pillar evaluation -> combined scoring -> sufficient evidence and coverage? (no: the `pillars todo` list, re-evaluate when item 5 detects new filings or data arrives) -> rank -> independent thesis review -> paper portfolio (item 9) and monitoring (item 5). Since the pivot the ranking is a second entry: screener snapshot (item 12) -> research queue and record (item 13), with this grid shown beside the record as an eye test.

### Relation to existing scores, scoring weights v2 and evidence confidence
- Existing business, investment and evidence scores in `score.py` stay unchanged and sit beside the pillars. `situation()` labels are shown as "situation" so they are not confused with bands.
- **Recommendation:** the equal-weight pillar score is the primary ranking. Scoring weights v2 (25/20/20/15/10/10) is not a second data pipeline: it regroups the same 24 results into six factors and appears as a secondary "weighted lens", used only to order companies inside one band, never added to the pillar score and never a headline. Mapping, each pillar in exactly one factor: valuation and implied expectations 25%: F1, F8, O1, O2, O3, O7, O8; supply bottleneck and competitive advantage 20%: S5, S6, S7, S8; earnings growth potential 20%: F4, F5, F6, O6; financial health and dilution 15%: F2, F3, F7; backlog quality and conversion 10%: S1, S2, S3, S4; market neglect and analyst coverage 10%: O4, O5. Lens = sum of weight x factor pass rate, renormalised over factors with at least one assessed pillar. The mapping is judgemental (our own). Item 2 no longer builds a separate 25-point block. If item 4 later shows v2 ranks better, the primary can switch via v1.1. Never run both as headline scores.
- **Evidence confidence** is not a pillar and not a v2 factor. It stays the existing 0-100 evidence score, acts as a ranking gate (>= 60) and is shown beside the score; some overlap with coverage exists but it is never added in, so nothing is counted twice. One fact feeds one pillar (S1 and S4 use the same backlog for different tests; F1 and F8 use the same market cap with different denominators).

### Proposed JSON config format
The draft that became `engine/scoring/pillars_v1.json`; where they differ, the file wins.
```json
{
  "version": "1.0",
  "frozen_on": "2026-12-12",
  "hypothesis_notice": "thresholds are research hypotheses to backtest, not validated rules",
  "categories": ["financial", "supply_chain", "opportunity"],
  "pillars": [
    {"id": "F1", "category": "financial", "name": "five_year_normalized_pe",
     "op": "lt", "threshold": "22.5", "unit": "x",
     "inputs": ["market_cap", "net_income_5y_mean"],
     "negative_denominator": "fail", "licensed": true,
     "na_codes": ["NO_PRICE", "STALE_PRICE", "FY_HISTORY_SHORT", "TAG_MISSING"]},
    {"id": "S8", "category": "supply_chain", "name": "bottleneck_exposure",
     "bands": [{"label": "core", "ge": "0.50", "status": "pass"},
               {"label": "significant", "ge": "0.20", "lt": "0.50", "status": "pass"},
               {"label": "minor", "lt": "0.20", "status": "fail"}],
     "per_chain": true, "licensed": false}
  ],
  "bands": [{"label": "Exceptional", "ge": "90"}, {"label": "Strong", "ge": "80"},
            {"label": "Promising", "ge": "75"}, {"label": "Watchlist", "ge": "60"},
            {"label": "Weak", "ge": "40"}, {"label": "Low priority", "ge": "0"}],
  "minimum_ranking": {"per_category_assessed": 6, "overall_assessed": 18,
     "evidence_score_ge": 60, "verified_relationship": true, "require": ["S8"], "any_of_valuation": ["O1","O2","O3"],
     "any_of_intrinsic": ["O7","O8"], "no_open_conflicts": true},
  "priority_research": {"each_category_ge": 60, "s8_in": ["core","significant"], "any_pass": ["O7","O8"]},
  "limits": {"price_max_age_days": 7, "float_stale_days": 456, "wc_swing_flag_pct_of_ocf": 25},
  "tax": {"min": "0.15", "max": "0.30", "default": "0.21"},
  "dcf": {"wacc_grid": "hypothesis, set with item 2", "terminal_growth_max": "0.03", "min_wacc_minus_g": "0.04"},
  "reason_codes": {"NO_PRICE": {"fetch_hint": "add dated price to the snapshot"}},
  "patterns": {"compounder": {"financial_ge": 75, "all_pass": ["F2","F3","F4","F5","F6"]}},
  "public_pillars": ["F2","F3","F4","F5","F6","F7","S1","S2","S3","S4","S5","S6","S7","S8","O5"],
  "private_pillars": ["F1","F8","O1","O2","O3","O4","O6","O7","O8"]
}
```
Thresholds are strings parsed to Fraction/Decimal. Result record per pillar: `id, category, status (pass|fail|na|withheld), value, threshold, op, unit, reason_code, explanation, inputs[{field, tag, value, fy, period_start, period_end, filed, accession, form, url, passage}], history[{fy, value}], evidence_class, source_kind, review_status, estimate_flag, known_from, as_of, licensed, config_version`.

### Outputs and evidence classes
F2-F7, S1, S2, S4 `calculated` from `verified` inputs; S3 `verified` when stated else `calculated` with estimate flag; S5-S7 `verified` from a filing, `management_projection` for plans, `hypothesis` for judgement; S8 `calculated` or `hypothesis` with flag for proxy; F1, F8, O1-O3 `calculated` (`source_kind` market_data/consensus); O5 `verified`; O6-O8 `hypothesis` (our forecast, even with exact arithmetic). A pass resting on a hypothesis or unreviewed input never reads as verified; the explanation states what it rests on.

### Edge cases and failure modes
Fewer than six fiscal years: F3-F6 NA; fewer than five: F1, F2, F7, F8 NA. 20-F/40-F: IFRS fallbacks only for revenue and net income; other pillars NA `TAG_MISSING`. Cash-rich firms: IC can be tiny or negative. Powell is one: its FY2026 10-K shows equity $836.9M, cash $860.8M and no borrowings, so FY2026 IC is about -$23.9M; F2 stays assessable only if the five-year mean IC is positive (earlier years not yet computed). F4/F5 compare differences, not percentages; show percentage in the explanation. Cover float up to about 20 months old: stale (over 456 days) means NA. Several share classes: summed (`cover_counts`). Acquisitions inflate S1 and F6 (flagged). Going-concern, bankruptcy, delisting: computed but conflict list blocks ranking; item 4 keeps delisted names. Two price sources disagree by more than 10%: `PRICE_CONFLICT`. Look-ahead: S5-S7 and forecasts NA before `known_from`; backlog needs filing dates.

### Tests and acceptance criteria
`tests/test_pillars.py` and `tests/test_pillars_config.py`, all brief examples reproduced exactly:
- Config: SHA-256 frozen, all 24 ids present.
- Boundaries: F1 22.5 fails, 22.4 passes, negative average fails; F2 exactly 12% fails; F3 exactly 2% fails; F6 exactly 5% fails; F7 4x fails, zero debt passes, non-positive average FCF fails, untagged debt NA; F8 20x fails; S1 exactly 20% fails; S2 0.75 fails; S3 1.10 fails; S8 50% core, 20% significant, 19.99% minor; O1 18x fails; O3 5% fails and negative FCF fails; O5 $20M and $500M pass; O6 exactly 15% passes; O7 exactly 25% passes; O2 exactly 1.0x fails; O4 five analysts passes and six fails; O8 exactly 15% fails; S7 exactly 12 months fails; F4, F5 and S4 zero difference fails.
- Worked examples: S4 issuance example (S1 pass, S4 fail, -1.9%); O6 $4.00 vs $5.10 = +27.5% pass; O7 75/100, 85, 110; O8 from $10: $15 = 8.4% fail, $20 = 14.9% fail, $25 = 20.1% pass, $30 = 24.6% pass, $50 = 38.0% pass, 24.57% tripling, with dividends; F6 CAGR endpoints; 17/4/3 example with categories 87.5, 85.7 and 66.7, overall 79.96, coverage 87.5 and range 17-20.
- NA rules: NA never counted (same category score as with those pillars absent); no backlog NA for S1-S4; stale price NA for dependent pillars; unresolved split NA for share pillars; S6 partial list NA and six verified FAIL; S7 straddle NA; S5 "considered only" NA; unverified supplier NA for S5-S8; O4 no provider NA and zero confirmed pass; O6 needs two analysts and matching periods; O2 11 observations NA and 12 ok; unreviewed forecast NA for O6-O8; every NA has a code in the config.
- DCF hand-computed case including the WACC - g guard.
- Aggregation: overall null when a category is unscored; an `Incomplete` company still appears in the `/pillars` list with its grid, category scores and tallies; band edges (89.99, 90, 79.99, 80, 74.99, 75, 59.99, 60, 39.99, 40); each ranking gate routes to `Incomplete` or `Evidence Review`; Priority Research needs all conditions; one test per pattern tag; turnaround queue with an Air-Industries-like fixture.
- Point in time: as-of ignores later filings; S5-S7 NA before `known_from`.
- Public/private: price pillars withheld in tracked files; public totals use public pillars only; no public overall; `test_public_files.py` green with new files; no `research/market_data/` exemption.
- Powell: `test_wc_swing_flag_fixture` on a synthetic fixture, plus the manual 10-K check above as a named deliverable.
- Cohort: run all 24 pillars on the six priority names (Powell, Park Aerospace, Allient, AAON, Kulicke & Soffa, LightPath) first, then the 41 deep dives, with no exception and every NA coded; reads the cache with no network request; under 60 seconds for the datacenter sector. The research-priority six are the explicit first test cohort; KLA and Teledyne are used to discover upstream suppliers, not scored as targets.

### Dependencies
Item 1 for price pillars (until a key exists, price pillars are NA `NO_PRICE` and every company is `Incomplete`; typed quotes are the only bridge); item 2 for `dcf.py` and forecast file; item 3 for verified suppliers, structured S6/S7 fields, and the small-float universe as an input list to `pillars todo`; item 4 to test thresholds (v1.1 only); item 5 to trigger re-evaluation; item 6 for S1-S5 and capacity facts; item 7 for O6; item 9 consumes bands, queues, tags; item 8 context only; item 10 needs chain files with structured fields; item 11 verdicts and supplier risk flags shown beside S1-S4, never inside a pillar.

### Phasing and effort
1. (S) config, `compare.py`, `aggregate.py`, reason codes, pure O-pillar functions and all worked-example tests. 2. (M) `annual.py`, F2-F7, O5, first real run on the priority six, then 41 deep dives; public JSON and `todo`; Powell check. 3. (M) S1-S4 from the backlog series with paired shares and filing dates; S8 with per-chain exposure. 4. (M) price pillars once the snapshot exists; `dcf.py`, forecast file, review flow (L). 5. (M) S5-S7 structured fields for the priority six. 6. (M) web pages, panels, private export. 7. (L) thesis-review queue, backtest hook, weighted-lens comparison, any v1.1.

## Folded-in earlier priorities (where each earlier item now lives)

| Earlier item | Lives in |
|---|---|
| Backlog measures table: book-to-bill, backlog coverage of consensus revenue, historical revenue beyond opening backlog, quarterly acceleration, backlog gross-profit estimate, organic backlog growth, cancellation exposure, capacity utilization | Item 6, `backlog_measures.py` (one owner, one definition each). Pillar-facing versions: S1 (growth), S2 (coverage), S3 (book-to-bill), S4 (per share). Coverage of consensus renamed `backlog_to_consensus`, private. Utilization is context only |
| Quantify the bottleneck: factory economics ($180M cap, $120M revenue, 40,000 units, 35% demand growth, three suppliers, 24-36 month qualification, 50% expansion, 12% margin, one analyst) | Item 6 `factory.py` with the worked example; consumed by item 2 as a `hypothesis` scenario; qualification and competitor inputs from the pillar schema (S6/S7) |
| Point-in-time backtest over five episodes with 3/6/12/24/36-month returns, benchmarks, bankruptcies, acquisitions, delistings, costs, failed theses, full vs simple | Item 4 |
| Scoring weights v2 (25/20/20/15/10/10), evidence confidence separate | Pillar section: secondary weighted lens over the 24 pass/fail results; evidence score stays separate and gates ranking; no separate 25-point block in item 2 |
| Research priority: Powell, Park Aerospace, Allient, AAON, Kulicke & Soffa, LightPath; KLA and Teledyne for upstream discovery; separate $20M-$500M universe | The six are the first test cohort for the pillars (pillar phase 2), item 6 acceptance, items 7 and 8 MVP; KLA and Teledyne are item 3 anchors (since the pivot, one depth-1 `anchor suppliers` run each without `promote`, Build phase 4); the small-float universe is item 3's `small_float.json`, an input list to `pillars todo` and item 9 candidates (paused since the pivot) |
| Classifications (compounder, bottleneck beneficiary, deep value, turnaround, speculative growth, value trap) | Pillar section pattern tags; item 9 attribution groups by them |
| Display of pillar rows, counts, bear/base/bull, margin of safety, research confidence, clickable pillars | Pillar section display; bear/base/bull and margin of safety from item 2 (private) |
| Concentrate development on investment opportunity first | Done in the first version's build (the pure O functions and their tests). Since the pivot the pillars are frozen and used as an eye test only; price pillars wait for item 1's key (build order phase 3), and O7/O8 wait for item 2 (deferred) |
| Roadmap priority 10 additional industries | Item 10 |
| Pivot (2026-12-12): "we need to pivot"; research starts from the value + momentum ranking | Pivot section; D1 and items 12-15 (new); items 3, 4, 5, 6, 7, 9 and 11 rescoped |
| New priorities 1-10: screener import, historical storage, paper portfolio, daily SEC monitoring, customer intelligence, competitor intelligence, earnings expectations, backlog conversion, shared risk detection, performance attribution | Pivot section, New priority order (each mapped to an item) |
| Data issues: APAM shown for Universal Stainless; PKE share growth | D1, with the ticker identity sweep; glossary: share dilution, ticker and listing identity |
| Three paper portfolios A, B and C plus the Russell 2000 | Item 9, experiment exp-v1; Decisions 35, 36 and 38 |
| Five questions per company | Item 13, the research record |
| Investment research dashboard (Rankings, Research queue, Signals, Company intelligence, Supply chains, Portfolio, Backtesting, Performance) | Pivot section, Website plan, with an owner per page: Rankings item 12 phase 3; Research queue item 13 phase 2; Signals item 5 phase 2; Company intelligence and the dashboard home item 13 phase 3; Portfolio and Performance item 9 phase 3; Backtesting item 4 phase 6. Public `/` stays the explorer (Deliberate departures; Decision 33) |
| Cohen and Frazzini (2008), economic links | Pivot section, Research basis; item 11 links table; item 4 per-signal study |
| Deprioritize industry maps, reverse DCF and more pillars | Pivot section, Deprioritized for now; items 2 and 10; pillar section note |
| Two independent discovery methods and their intersection | Pivot section (the closed list of what counts, `queue_neighbour`, `intersection_strict`); item 12 `intersection` field and the intersection tracker; item 13's intersection lane; supply-chain discovery kept running through item 5 rebuilds of screen v0, item 6's public series and the KLA and Teledyne runs |
| The user's development brief (`Supply-Chain-Pivot.md`, on the user's PC) | Not read here yet. The user says the automatic exit triggers and swap rules differ from it; item 9 lists those differences before exp-v1 is frozen (Decision 38); other differences are reconciled when it is read |

## Decisions for the user

Each has a recommended default; defaults are used if you do not answer.

Pivot note (2026-12-12): Decisions 1-29 stand unless a pivot note below or one of Decisions 30-41 says otherwise.

Answers of 2026-12-12: the user answered Decisions 30-33 and 35-41, each marked below (Decision 38: not approved yet). Decisions 3 and 34 (history rewrite and repository visibility) remain the user's separate decisions: not answered and not authorized. No default is applied to them: git history is not rewritten and the repository's visibility does not change until the user chooses. On 2026-12-14 the user also settled how the books treat a ranked company that is not eligible: skip it and take the next eligible rank (item 9, P1).

1. **Price source.** **Answered by the user (2026-12-12): Tiingo's free plan, personal use only, prices only for the companies we track, shown on the private page and local site only.** The key goes in the environment's network secrets for `api.tiingo.com` (header `Authorization`, prefix `Token`); the client already paces to 50 requests an hour and 1,000 a day. Original options: (a) buy a Tiingo plan and save the key as a network secret, (b) keep typing prices, (c) another provider. Default: (a) after you confirm that private-page-only display fits the plan terms (not verifiable here), starting with (b). First step: a pilot on 40 delisted tickers; if delisted names are missing, consider a delisted-inclusive bulk dataset (licence to read first). **Status at the pivot (2026-12-12): the key is still not configured (`api.tiingo.com` is refused by the proxy), so the paper books cannot be marked and the price pillars stay NA until you add it. You report the licence as "Internal Use Only": every price-derived value stays private.**
2. **Consensus and analyst-count data.** Typed dated snapshots from your own subscription into a private CSV (default) versus a paid feed later. Buy a feed only after the item 7 MVP shows signal.
3. **Quote-site rows already committed.** **Done in Phase 0 (2026-12-12): the rows now live only in `private/research/market_data/quotes.csv`; the public copies of the five market caps in `discovered.json`, the site backlog and the scores are withheld, and the public-files test scans CSV files too.** Whether to purge git history is still your call (not answered on 2026-12-12: it remains your separate decision, and no rewrite is authorized); until then the old values stay readable in past commits: all five market caps are still in the history of `main` (checked with `git log -S`, 2026-12-12; values not repeated here). Decision 34 depends on this: keeping the repository public is safe only after the purge.
4. **Working-capital swing.** Scored values stay plain v1.0; the swing is shown as a flag and sensitivity (default), when it exceeds 25% of OCF.
5. **"Current" meaning.** Latest completed fiscal year for F2-F8 (default) rather than TTM.
6. **Valuation gate metrics.** O1, O2, O3 (default); F1 and F8 do not count.
7. **Negative or zero values.** O1 NTM EPS <= 0 and O2 EBITDA <= 0 FAIL (default) versus NA.
8. **Analyst thresholds.** One analyst is enough for O1 and O4; O6 needs two (default).
9. **Primary score.** Equal-weight pillars primary; weights v2 only as a secondary lens inside a band (default); switch only if the backtest favours v2 (via v1.1).
10. **Forecast review.** O6-O8 stay NA until a second reviewer marks the forecast file `reviewed`. This means no company ranks at first. **Answered by the user: that is fine, because the 24 pillars are a quick eye test, not a gate.** Unranked companies still show their full grid (see Display).
11. **Verified manufacturer level.** `company` or `filing` (default, as `backlog.py` does), level shown.
12. **Priority Research.** v1.0 conditions only, no 75 cutoff (default).
13. **v1.0 freeze.** No threshold tuning on any episode; changes create v1.1 tested on held-out episodes (default).
14. **Episode dates.** Use the proposals (default); confirm them.
15. **Delisting without a price.** -100% for bankruptcy with a -55% sensitivity (default); other delistings use the last price. Cost tiers as given with 0x and 2x sensitivity.
16. **Backtest numbers public?** Private only; public gets method and signal ledger (default).
17. **Intrinsic values and margin of safety public?** No; private page only (default); assumptions and driver tables may be public.
18. **Public O5 and O4.** O5 public (cover figure), O4 private (default); public Financial row shown with no public overall (default).
19. **Discount rate.** Fixed documented WACC grid per case and terminal growth capped at 3%, no beta from prices (default; exact numbers set when item 2 is built). Reverse DCF uses 10% with 8% and 12% sensitivity and 2.5% terminal growth.
20. **Where the SEC collector runs.** GitHub Actions collector plus Claude scheduled task for interpretation (default); commit to `main` only when data changed with a Vercel Ignored Build Step; alerts through the committed digest plus email or push from the scheduled task, no public GitHub issues. Watchlist: the union defined in item 5 (default) with alerts ranked by candidate status. Pivot: the watchlist now starts from the ranked names (Decision 41); the part that reads private data runs where `private/` lives (Decision 30), not in GitHub Actions on the public repository.
21. **Paper-portfolio ledger home and head commits.** Ledger on your local machine (default); you or a local job commit hash heads at least weekly. `sys-v1` entry requires ranked, band Promising or better, reviewed thesis (default). Size rules: $1M, equal weight, 15 positions, 10% cap, 10% of daily volume. Manual book separate and never in rule statistics. Pivot: storage is now Decision 30; `sys-v1` is deferred (Decision 36); books A, B and C follow exp-v1's sizing (item 9).
22. **Public thesis files.** Include CIK and part nodes (shows what the paper book holds) or drop the CIK (default: keep, wording "research thesis"). Pivot: re-asked as Decision 37, because holdings now derive from licensed ranks; answered there: private initially.
23. **Insider rules.** Open-market purchases by officers and directors only; 10% holders shown separately; cluster thresholds 3 buyers, 2 officers or directors, 30 days, $5,000 floor (hypotheses); show sales without scoring; skip 13F; back-fill from 2019.
24. **Capacity.** First companies: the 12 screen passes (the six priority names are among them; pivot: plus the top 30 of the research queue for the backlog series and conversion measures, while capacity facts come later); allow federalreserve.gov and census.gov as context only (default yes); proxy utilization shown publicly labelled and excluded from pillars; "confirmed capacity expansion" with no mention is NA (`NO_CAPACITY_INFO`); S5 FAILS only when flat or declining capacity is confirmed without a qualifying expansion; LLM budget about $5 per run with dry-run first.
25. **Earnings predictions.** Publish public predictions (against guidance and naive baseline) committed before each report date, consensus-based numbers private; accuracy bars as stated; minimum two analysts for a consensus comparison.
26. **Discovery.** (Pivot: paused, and item 3's anchors become queue companies, with one exception: one depth-1 `anchor suppliers` run each on KLA and Teledyne without `promote`, in Build phase 4, so supply-chain discovery keeps finding companies of its own. Default: run them; alternative: keep item 3 fully paused.) Float basis: the 10-K cover float for the public $20M-$500M filter (default); next anchors after KLA and Teledyne: Applied Materials, Lam Research, Amkor; depth 2 with 60-candidate cap; no paid supplier data.
27. **Industries.** (Pivot: deprioritized; no new industry is started.) Semiconductor equipment and materials first; fold gas-turbine and electrical chains into `energy` by link, no file moves; leave `water`; start with the gate numbers above; draft sectors may appear publicly labelled "draft" with no ranking or price views.
28. **Stale price limit.** 7 calendar days (default).
29. **Customer filings outside the SEC (item 11).** Allow foreign disclosure hosts one at a time, only when a named customer needs them: cninfo first (www.cninfo.com.cn and static.cninfo.com.cn, exact hosts to confirm) for Tianshui Huatian, then mops.twse.com.tw, dart.fss.or.kr, disclosure2.edinet-fsa.go.jp and www1.hkexnews.hk (default: none until you allow one). Passages are stored in the original language with a marked translation and its method; until a host is allowed, those customers stay `not checkable` with the host named. A `contradicted` verdict reaches ranking only through a reviewer note (default), never automatically; no demand pillar in v1.0.
30. **Durable storage for private history (pivot).** **Answered by the user (2026-12-12): durable private storage, plus a downloadable backup immediately.** Backups of `private/` with a sha256 manifest were delivered to the user on 2026-12-12 and 2026-12-14 and continue after each change, with no licensed value printed or committed. The specific store is not chosen or created yet: the user has not created a private repository and has not authorized one, so the options below stay open and (a) stays the recommendation. When asked, `private/` existed only in this ephemeral cloud container: 119 files, never committed, no backup. Until the store exists, a recycled container loses whatever changed since the last backup, and priority 2 rests on the backups. Options: (a) a separate private GitHub repository (for example `supply-chain-intel-private`) cloned as `private/` inside the public checkout, which keeps ignoring it; (b) make this repository private (Decision 34); (c) versioned cloud object storage with a retention lock (needs an account and a credential saved as a network secret); (d) the user's PC only (item 9's earlier default); (e) claude.ai artifacts (good for viewing, not an archive: no immutability guarantee, not reachable by engine code). Recommendation: (a), with hash heads committed to this public repository for tamper evidence; add (c) later as a second, write-once copy of raw screener exports and ledgers if you want the strongest proof of what we knew. Whether storing screener exports in a private repository fits the providers' terms is to confirm; it is storage, not redistribution. First step, once you choose (a): you create the private repository and give this session access; then `private/` is pushed to it. The first real snapshot does not wait for it: meanwhile, after each change, an archive of `private/` with a sha256 manifest is delivered to you through the Claude app, with no licensed value printed or committed. Whatever the store, each public head also gets a second, independent timestamp (RFC 3161 or OpenTimestamps) once its host is allowed, because whether GitHub push times can be retrieved years later is to confirm (item 9, P6). This supersedes the storage part of Decision 21.
31. **Source of record for the top 30, and snapshot frequency (pivot).** **Answered by the user (2026-12-12): one documented ranking source per experiment, weekly snapshots, rebalance every four weeks (Decision 32).** The source is named and documented in `params.json`: provider, screen or ranking system, and how its ranks are made, so a derived file (such as the processed snapshot with calculated rankings the user can provide) is labelled as derived. No saved Portfolio123 export was found (the user, 2026-12-12). Which source is named is not decided by this answer: it is named in `params.json` when the first snapshot is imported. As proposed: one source of record per experiment version, named in `params.json`; the other source, if used, is a labelled cross-check and never mixed in. Recommendation: Portfolio123, if its ranking system is your value + momentum ranking and its terms allow a private export of point-in-time ranks (to confirm), because the live books and the retrospective test can then share one ranking. Until that is confirmed, the Stock Analysis saved screen, which your cross-check used. Frequency: one snapshot every week after Friday's close (Stock Analysis Pro allows one download a day, and a missed Portfolio123 day cannot be recovered), with every fourth weekly snapshot as the rebalance snapshot (Decision 32). You export by hand; the import is automatic.
32. **Rebalance cadence (pivot).** **Answered by the user (2026-12-12): rebalance every four weeks, with fills at the next session's open.** The user's earlier backtests filled at the next opening price, so exp-v1 fills at the open, which keeps it comparable; every decision is frozen, and its head pushed, before that open. If the next close were chosen instead, the user's baseline backtests would be rerun under next-close fills. Every 4 weeks on a fixed weekday: snapshot after Friday's close, fill at the next session's open (the earlier default filled at its close). Monthly, on the last session, was the alternative. Power per calendar year is the same either way; costs are about 8% higher than monthly. The cadence never changes within a version.
33. **Hosting the private dashboard pages (pivot).** **Answered by the user (2026-12-12): keep the investment dashboard private initially.** The default applies. Local only: run the Next.js site where `private/` exists, plus private claude.ai artifacts for read-only summaries (until the providers' terms are checked on hosting licensed values there, Decision 39, artifacts hold counts and statuses only). On the public Vercel site `/` stays the supply-chain explorer and gains only the public pages (filing events at `/signals`, public company pages); the dashboard is the primary view only on the local build. This departs from "change the website" (Deliberate departures); the alternative is a public dashboard home that links to the explorer and to the public pages only. Never on the public Vercel deployment. A second, access-controlled deployment is possible later only if the Tiingo and screener terms allow it (to confirm) and the hosting plan's access control is confirmed (to confirm).
34. **Should the GitHub repository become private? (pivot)** **Not answered (2026-12-12): repository visibility remains the user's separate decision. The user has not authorized a change and has not created a private repository, so the repository stays as it is.** Recommendation: keep it public, with licensed data in the durable private store (Decision 30; for example a separate private repository), but only once the history purge (Decision 3) is done: all five quote-site market caps are still readable in the history of `main`. If you do not want the purge, make the repository private until it is purged. A private repository hides those figures, and Vercel can deploy from a private repository. But the public research record would be lost, the public website would still need the public/private split, and licensed data must never enter this repository's history either way, or it could never be made public again without a rewrite. Choose private only if you want no public repository at all.
35. **Benchmark (pivot).** **Answered by the user (2026-12-12): IWM total return.** The optional equal-weight benchmark is not added. You chose the Russell 2000. Recommendation: measure it with IWM total return from the same price source, because Russell index levels and total-return series are FTSE Russell licensed (to confirm). The fund's expense ratio stays in the return, which is right for an investable benchmark. Optional, if you agree: the equal-weight return of the screener's eligible universe as a private style benchmark. It prices far more names than Decision 1's "companies we track" and may exceed the free plan's symbol limit (to confirm), so it is not added. IJR optional.
36. **`sys-v1` (pivot).** **Answered by the user (2026-12-12): defer `sys-v1` to reduce scope.** It is not built now: no shadow record, no ledger, no marks. Its definition in item 9 stays, marked deferred, so work can resume later. The options were: keep it as a shadow record outside exp-v1's statistics (the earlier default; it would stay in cash until a company ranks on the pillars), or drop it.
37. **Public research about ranked companies (pivot; re-asks Decision 22).** **Answered by the user (2026-12-12): keep ranking-driven research private initially.** The default below applies. Which companies are ranked or queued derives from licensed ranks. Default (rank-independent): membership and theses private (Decision 22's default was public); no public output depends on the ranking by content, existence or timing; public modules (items 6, 11, 13, 14 and 15) run on the rank-independent public universe, or a named rank-independent subset such as the 12 screen passes, on a fixed schedule; anything started by the queue, the intersection lane or a holding goes to `private/` first, even for a company already public, and is published only in such a scheduled batch; `queue_neighbour` finds stay private. A test checks that public files are the same with and without a snapshot. Alternatives: publish filing-based research for every company researched (this reveals, roughly, the queue), or keep all new research private.
38. **Experiment exp-v1 (pivot).** **Answered by the user (2026-12-12): not approved yet.** The automatic exit triggers and swap rules proposed here differ from the user's original brief. Those differences are documented first (item 9, Differences from the user's brief), with a purely mechanical baseline kept (books A and C); approval waits for that list. Meanwhile books A and C are recorded from the first imported snapshot as a labelled pilot. The question stays: approve item 9's protocol before exp-v1's first decision (the earlier default, approve, is not applied). Any later change is a new version. It includes:
    - R1 mechanical, swap only if level(IN) > level(OUT); an incomplete record is never +1; provisional verdicts count at their level, flagged;
    - exit triggers: in book B a fired default trigger sets level -1 (default, option a). Option (b): triggers stay information only in every book, and only verdicts and conflict notes set levels;
    - the private `params.json` pinning the sha256 of `demand_v1.json`, the conflict-note schema and the default trigger rules;
    - the counted period starts when item 11 steps 1-3 cover the top 10; earlier rebalances are a labelled pilot;
    - H2 (S30 level IC, defined in P6) tested first, H1 (net B-A) second in a fixed sequence; the alternative is H2 alone confirmatory and B-A descriptive only;
    - the matched placebo P, with P-out and P-all;
    - interim efficacy looks yearly from month 36 (Haybittle-Peto); a consistency report to you at every annual look;
    - the harm boundary set by simulation (about t <= -2.4) as a stop for review, the coverage-futility and cost-dominance rules;
    - costs, notional and fill rules as written: every book fills at the open of the first session after both `captured_at` and the head push (Decision 32); an ADV floor for every book only if the screener's liquidity filter does not ensure about $2M of `adv_usd_30d` for ranks 1-10.
39. **Screener terms (pivot).** **Answered by the user (2026-12-12): check the providers' actual terms and identify the specific unresolved clauses; do not treat every uncertainty as a blanket development blocker.** Each provider's actual terms (Stock Analysis, Portfolio123, Tiingo) are read, and each unresolved clause is listed with the step that depends on it. An uncertainty blocks only that step. The questions stay: ask Stock Analysis whether keeping dated snapshots privately and analysing them with an LLM (not training one) fits personal use. Ask Portfolio123 whether private export of ranks, and of point-in-time rank history, is allowed on your plan. Also ask both, and Tiingo:
    - whether aggregate counts with no names, ranks or values (the screen's size, the number ranked, the overlap counts, row counts, exp-v1's counts) may be public (the proposed exception, Licensing);
    - whether licensed values may be hosted in a private claude.ai artifact or delivered as an archive through the Claude app.
    Per clause, not a blanket rule. Manual exports, private storage (including the backup you asked for, Decision 30) and private analysis proceed. What waits, each on its own clause:
    - automated downloads, until the terms allow bots or scripts (manual exports meanwhile);
    - hosting licensed values in a claude.ai artifact, until that clause allows it (artifacts hold counts and statuses only meanwhile);
    - publishing aggregate counts, until that clause allows it: no new count is published and public head lines leave out the row count; the counts already in this document stay unless the terms rule them out;
    - any deployment of licensed pages beyond the local build (Decision 33).
    If counts are not allowed, the public spec, heads and reports drop them.
40. **Share-dilution basis (pivot; D1).** **Answered by the user (2026-12-12): accept the one consistent, split-adjusted definition, while preserving source differences.** Each source's own figure (the user-reported figure among them) is kept privately, labelled with its source and basis, beside the definition, and never replaces it. The user also said which rule "our dilution rule" meant: a rule in the user's own Stock Analysis screen, separate from screen v0's flag; its threshold stays private. Both outcomes are shown, the user's screen rule privately and screen v0's informational flag publicly (D1, PKE), and the original source snapshot behind the user-reported figure is preserved privately, unchanged (item 12). As proposed, and now adopted: one definition: point-in-time cover-page shares outstanding, year on year, split-adjusted, a pair 330-400 days apart, no weighted-average fallback, shown to one decimal (default). A weighted-average diluted change may be shown under its own label and never sets the flag. The question of which rule "our dilution rule" meant (this spec had read it as screen v0's informational flag) is answered above.
41. **Monitoring scope (pivot; item 5).** **Answered by the user (2026-12-12): daily monitoring initially, with the top ten and their relevant counterparties first.** Item 5 starts daily. The top 10 of the latest snapshot and their customers, competitors and suppliers are watched, read and alerted first, privately; then the rest of the top 30, the intersection lane, the books' holdings, every other CIK in the latest snapshot and the queue companies' neighbours. Ranked-only CIKs and `queue_neighbour` CIKs are watched privately. The public log's document reads follow a rank-independent priority list. Intraday polling of SEC's current-events feed is not part of the initial scope; it is item 5 phase 6 (later). The earlier default added intraday polling for the top 30, the intersection lane and the holdings from item 5 phase 2; the alternatives were the top 50 only, or daily only with no intraday polling.

## Risks and what would make this wrong

- **No price key.** Nothing price-based runs: F1, F8, O1-O3, O7, O8 are NA, so every company is `Incomplete` and the user's priority category cannot be scored. Mitigation: typed quotes as a bridge and the key as the first user action. Since the pivot it also blocks the paper books' marks and attribution; decisions are still frozen from the first snapshot, so the record can be marked later.
- **Zero ranked companies initially.** Ranking requires O7 or O8, which require a reviewed forecast. Expect an empty ranked list until the first forecast is reviewed. This is intended but may surprise.
- **Delisted-name coverage.** If the price provider lacks delisted tickers, the backtest is survivorship-biased and flagged invalid below 90% coverage. Provider terms and coverage are unverified.
- **Licence terms.** Provider plans may not allow even private-page use; consensus vendor terms are unknown. Nothing here assumes a licence we cannot name.
- **Backlog data thin and non-random.** Quarterly backlog exists only for companies that disclose it; missing disclosure correlates with outcomes. `records.json` is a latest view with few prior dates; a backtest on it would be small and biased.
- **Hindsight in supply-chain evidence.** S5-S7 and `judgments.json` come from 2026 research. Without `known_from` discipline, a historical test leaks the future. The hindsight arm is reported separately.
- **Small samples and overlap.** About 12 priority companies and few episodes; 36-month windows exist only for two episodes; results may be statistically indistinguishable from chance. "Too few to judge" labels are mandatory.
- **Thresholds are hypotheses.** F2 > 12%, F7 < 4x, S2 > 0.75x and others may not predict anything. A backtest can show a pillar is noise; the design allows that result. Equal weights may rank worse than v2 weights.
- **Definitions that bite.** F2's invested capital subtracts all cash, so cash-rich firms can show negative or tiny IC (NA by our rule when the five-year mean is not positive; Powell's FY2026 IC is about -$23.9M). F4/F5 compare differences, not percentages. The cover float can be about 20 months old. Working-capital swings (Powell) can flatter TTM FCF; five-year averages reduce but do not eliminate it.
- **Unverified claims.** Powell's zero debt, $860.8M cash and the +$284.2M contract-balance swing are now verified in the FY2026 10-K (R3.htm, R9.htm); `acceptanceDateTime` is now confirmed present and UTC in submissions JSON (three filings), but per-form acceptance cut-offs are not; SEC acceptance cut-offs, EDGAR search coverage years, 13D/G schema and deadlines, DERA data layout, GitHub-runner access to SEC, and GitHub scheduled-workflow inactivity rules are all to confirm.
- **Git history leak.** Quote-site figures already committed stay in history unless purged: all five market caps are still in the history of `main` (checked 2026-12-12). Mitigation: keeping the repository public (Decision 34) is safe only after the purge (Decision 3); both remain the user's separate decisions, not answered.
- **Operational.** SEC blocks or rate-limit pages; scheduled workflows may pause; committing data redeploys the site; a private-folder ledger can be rewritten between head commits.
- **Customer demand check sees few customers.** Most screen companies name no customer, and named ones are often outside the SEC (KLIC's two 10% customers are not EDGAR filers), so most verdicts will be `not checkable` until foreign hosts are allowed (Decision 29). A customer's machine count is a category signal, not proof of which supplier sold the machines (ASE's 20-F lists packaging-equipment suppliers without Kulicke & Soffa); counts can change definition without notice; a translation can misread a figure.
- **Scope.** Fifteen items, D1 and the pillar system are large. The pivot narrows the near-term work to the ranking-driven items and defers items 2 and 10, any new pillar and `sys-v1` (Decision 36); the build order still puts free-data work first, so something verifiable ships before any paid data is bought.
- **The experiment may learn nothing for years (pivot).** Detecting a 1-2% edge per swap from B against A needs about 500-2,000 swap decisions. Early results will be noise, and stories about one big winner or loser will be tempting. Mitigation: no efficacy claim before 36 months, the pre-registered tests with Haybittle-Peto boundaries from month 36, the yearly consistency report, the top-30 shadow ranking, and mainly the retrospective point-in-time test (which on the default 2018-2022 price window detects only an edge of about 2% or more).
- **Coverage (pivot).** Backlog research overlaps none of the top 50 ranked names today (user-reported), and no item 11 verdict exists yet (item 11 is designed, not built). B would then equal A in most rebalances, and the experiment would learn nothing. Mitigation: item 11 steps 1-3 on the current top 10, then the top 30, in Build phase 2; the counted period starts only when they cover the top 10 (earlier rebalances are a pilot); the coverage-futility rule after 6 counted rebalances.
- **Costs and the rank slope (pivot).** Small-cap costs (100 bp one way gives a 2-4% drag on a swap held 1-2 months) can exceed the edge, so net B-A may be negative even if the research has skill. If ranks 1-5 truly beat ranks 6-10, every swap starts behind. Mitigation: gross and net reported; the slope 2(C - A), the within-bucket skill measure and the placebo; the planned v2 hysteresis rule.
- **The literature supports the mechanism, not our signal (pivot).** The classic customer-momentum effect looks smaller and insignificant after publication (Pinchuk; McLean and Pontiff) and is partly momentum, which the ranking already contains (Ali and Hirshleifer; Burt and Hrdlicka). Item 11's verdicts lag by 1-3 quarters and are often provisional; by the time demand is confirmed, the price may have moved. The prior edge is small. Cohen and Frazzini's table figures are to confirm.
- **Discretion creep (pivot).** Overriding R1 by hand makes the result impossible to replicate or test. R1 stays mechanical; a discretionary view goes only in the shadow fields.
- **Multiple testing and regime (pivot).** The per-signal attribution is exploratory (t > 3); only exp-v1's H2 and H1 are confirmatory, tested in a fixed sequence (H2 first) so the family-wise error stays at 5%; later versions are exploratory unless replicated. A few years of live data cover perhaps one small-cap, value and momentum regime.
- **Independence erodes (pivot).** Researching queue companies with the supply-chain tools makes them look like supply-chain finds. `discovered_via` (with `queue` and `queue_neighbour` never counting), `first_seen` and the `intersection_strict` variant keep the intersection honest.
- **Licensing of screener data (pivot).** The Stock Analysis and Portfolio123 terms were read only through search-result snippets. The repository is public, and `docs/` is not scanned. Rank values, membership or a licensed figure could leak through a doc, a public research file or a log, and membership could also leak through whether or when a public file appears. Mitigation: the rank-independent membership rule with its with-and-without-snapshot test, the screener guards, hand checks of docs and the planned docs guard, Decision 39.
- **Private data is not yet in a durable store (pivot).** `private/` lives only in this container. The user answered Decision 30 in principle (durable private storage, plus a downloadable backup immediately), and a backup with a sha256 manifest goes to the user after each change, but the store itself is not chosen or created. Until it is, a snapshot, decision or ledger between two backups can be lost, and "what we knew on each date" rests on the backups and the public heads. The owner of private files could also rewrite them before a head is pushed; heads are pushed before every fill session.
- **Identity errors (pivot).** A wrong ticker (APAM) attaches research, a quote or a verdict to the wrong company, and a mismatched share-growth figure (PKE) can flip a flag. Mitigation: D1 first (finished and pushed); CIK keys everywhere; reporting status, exchange listing and security type kept apart, so a Form 15 and a Form 25 are never treated as interchangeable and a debt ticker is never the equity quote key (confirmed by the user, 2026-12-12); sources reconciled, with each source's figure kept (Decision 40), before a decision is frozen.
- **Screener refresh times and survivorship (pivot).** Unknown refresh times risk a snapshot that mixes data dates; today's export lists only survivors. Mitigation: `captured_at` and the source's data date recorded, checked on the first snapshots; exports never used as history.
- **The user's brief was not read.** It is on the user's PC and not in this container yet. The user says the automatic exit triggers and swap rules differ from it, so exp-v1 is not frozen until those differences are listed (Decision 38), and the mechanical books A and C are kept whatever the outcome. Other differences are reconciled when it is read.
- **Read as advice (pivot).** Public pages about companies that also appear in a private ranking could be read as recommendations. Mitigation: neutral public headings (item 13), the public wording scan, the membership rule, and "Research output, not investment advice" on every public page and report.
- Research output, not investment advice. A paper record is not a track record of real trading.
