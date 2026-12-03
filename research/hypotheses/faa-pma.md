---
id: faa-pma
sector: aviation
bottleneck: (data source) FAA Parts Manufacturer Approval holders
status: to-build
opened: 2026
expected:
  - list of PMA holders with approvals for GE90 parts
  - map PMA holder names to public companies (CIK or foreign listing)
---
# FAA PMA database

The FAA publishes Parts Manufacturer Approval holders and the parts each may make.
This is free, structured evidence that a company can legally supply a replacement part.

**Plan.** engine/ingestion source for PMA data, per-part lookups (start with the GE90 part numbers in
ge90-aftermarket), name matching to SEC filers, and a relationship type of its own
(`approved_to_make`, evidence = PMA record) kept apart from filing-text relationships.
Also useful: FAA Airworthiness Directives, which create mandatory demand.
