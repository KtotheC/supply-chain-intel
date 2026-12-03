# Dashboard (phase 9)

Not started on purpose: the relationship database comes first.

Today each sector has a static page, built from pipeline output:
`sectors/datacenter/site/index.html` reads `data.json` (permit map) and `chain.json`
(graph, verified relationships, screen). That page is the prototype for this app.

When it is built, it reads the Postgres store (`database/migrations`) rather than JSON files.
