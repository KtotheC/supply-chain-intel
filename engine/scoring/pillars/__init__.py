"""The 24-pillar evaluation, version 1.0 (docs/ROADMAP-SPEC.md, "The 24-pillar evaluation, version 1.0").

Pass, fail or NA on 24 fixed pillars in three equal-weight categories: financial health (F1-F8), supply-chain
strength (S1-S8) and investment opportunity (O1-O8). Definitions live in engine/scoring/pillars_v1.json, frozen
and hashed. Every decision is exact (compare.py); every NA has a reason code that says what to fetch next.

Modules: compare (exact arithmetic), config (the frozen file), model (one result record), financial, supply and
opportunity (pure pillar functions on already-gathered inputs), aggregate (category scores, coverage, bands,
ranking rules, patterns, weighted lens, public view). Gathering inputs from filings and prices comes later
(annual.py, run.py). The pillars are a quick eye test of strengths and gaps, not a verdict or a buy list.
Research output, not investment advice."""
