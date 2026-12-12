# Local site

A local website over the engine's data. It reads JSON files from the repo root on every request, so after you re-run the engine, refresh the page.

## Run it

    cd web
    npm install
    npm run dev

Then open http://localhost:3000.

## Pages

Overview, one page per chain and per part or material, Connections (graph), Parts (companies found in SEC filings), Companies, Candidates.

## Where the data comes from

- `sectors/<sector>/site/chains.json` (chains, parts, makers, cross-chain links), `scores.json` (company scores)
- `sectors/<sector>/parts/<chain>.json` (companies in SEC filings): `python -m engine.discovery.parts build <sector> <chain>`
- `sectors/<sector>/parts/<chain>.triage.json` (research verdicts on each SEC row, read by the engine, not by the site): `python -m engine.discovery.parts triage <sector> <chain> <file>` merges a verdict file into it and re-applies it to the dataset without any SEC search. Verdicts are `maker`, `supplies_input`, `buyer`, `mention`, `unrelated`, `unclear`; each record has `node_id`, `cik` (or `name`), `what`, `evidence` (`url`, `says`, `class`) and `note`. Bad records are skipped and listed. Full format: the docstring of `engine/discovery/parts.py`.
- `python -m engine.discovery.parts build <sector> <chain> --nodes a,b --merge` rebuilds only those parts; `--missing` rebuilds only parts added to the chain since the last build. Both keep every other part and recompute the companies table.
- `research/discovery/candidates.json` (evaluated candidates)

On the Parts page each SEC row shows a plain-text verdict badge ("Makes it", "Supplies inputs or tools", "Buys it", "Only mentions it", "Unclear", "Not checked yet"), what the company makes and the evidence quote under its name, and a "Weak match" flag when the quote looks like boilerplate and no verdict exists. Filings judged unrelated are hidden and listed in a disclosure under the table. "Confirmed only" keeps companies with a maker or supplies-input verdict.

Missing files are fine; the page says what to run. If a git-ignored `private/` copy of a file exists and is not older than the public one, the site reads it instead, so licensed prices show only on your computer. Never commit `private/`.
