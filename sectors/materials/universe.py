"""Materials: rare-earth permanent magnets and the metals, oxides and mines behind them.

Holds the rare-earth-magnets chain (sectors/materials/chains), which is the deep version of the
magnet branches that appear in the cooling, AI chips, jet engine, optical and electrical chains.
Empty on purpose: companies come from the chain research and the EDGAR parts build, each with
its own sources, rather than from a hand-written list. Same format as datacenter.
"""
TIERS = {
    "mining":     ("Mining & concentrate", 0),
    "refining":   ("Separation & refining", 1),
    "metals":     ("Metals & alloys", 2),
    "magnets":    ("Magnet makers", 3),
    "equipment":  ("Equipment & recycling", 4),
}
ANCHOR_TIERS = set(TIERS)
COMPANIES = []
