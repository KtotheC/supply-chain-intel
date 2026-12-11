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
- `research/discovery/candidates.json` (evaluated candidates)

Missing files are fine; the page says what to run. If a git-ignored `private/` copy of a file exists and is not older than the public one, the site reads it instead, so licensed prices show only on your computer. Never commit `private/`.
