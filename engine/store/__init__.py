"""Point-in-time store (ROADMAP-SPEC item 4 phase 0; Shared foundations, point-in-time store).

chain      append-only, hash-chained JSONL files (manifests and ledgers)
snapshots  write_once / manifest / verify: each object is bytes + sha256 + a manifest row, under private/ only
asof       readers that take a cutoff and never return a row captured or imported after it
heads      public head lines in research/heads/<file>.txt: area, as_of, captured_at, source and sha256, never names,
           ranks, values or counts
"""
