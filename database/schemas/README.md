# Schemas

`migrations/001_core.sql` is the target store. Until it is in use, the pipeline writes JSON files
under `sectors/<sector>/data/` that map one-to-one onto these tables:

| JSON file | Tables |
|---|---|
| `sec_edges.json` nodes, `discovered.json` | `companies`, `sector_members`, `financial_snapshots` |
| `docs.json.gz` | `filings` |
| `passages.json.gz` | `passages`, `passage_labels` (labeller `rules:v2`) |
| `llm_labels.json` | `passage_labels` (labeller `llm:<model>:<prompt>`) |
| `relationships.json` | `relationships`, `relationship_evidence` |

Rules that the schema enforces and the JSON pipeline follows:
- A relationship exists only with at least one passage behind it.
- Labels are added, never overwritten. Precedence when rolling up: human, then LLM, then rules.
- Public float, market cap, enterprise value and liquidity are separate columns, each with its own date.
