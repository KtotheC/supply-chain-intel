"""Shared paths and sector loading. The engine is industry-agnostic: everything
sector-specific (companies, tiers, search phrases, exclusions) lives in
sectors/<name>/universe.py and is loaded by name."""
import importlib, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, ".cache")
# Licensed data (provider prices and what is computed from them) lives here and is never committed
# (.gitignore). Tracked files get engine.ingestion.market_data.licensing.public_view of the same content.
PRIVATE_DIR = os.path.join(ROOT, "private")
_DEFAULT_PRIVATE = PRIVATE_DIR

def private_dir(*parts, create=True):
    """A path under private/. It follows ROOT when ROOT is pointed elsewhere (tests, another checkout)
    unless PRIVATE_DIR itself was changed. The folder is created unless create=False."""
    base = PRIVATE_DIR if PRIVATE_DIR != _DEFAULT_PRIVATE else os.path.join(ROOT, "private")
    d = os.path.join(base, *parts)
    if create: os.makedirs(d, exist_ok=True)
    return d

def sector_dir(name):
    d = os.path.join(ROOT, "sectors", name)
    if not os.path.isdir(d):
        raise SystemExit(f"unknown sector {name!r}: no folder {d}")
    return d

def data_dir(name):
    d = os.path.join(sector_dir(name), "data"); os.makedirs(d, exist_ok=True)
    return d

def load_sector(name):
    """Return the sector's universe module: TIERS, COMPANIES, EXCLUDE (optional), ANCHOR_TIERS (optional)."""
    sector_dir(name)
    m = importlib.import_module(f"sectors.{name}.universe")
    if not hasattr(m, "EXCLUDE"): m.EXCLUDE = {}
    return m

def chain_sectors():
    """Names of the sectors that have chain files (sectors/<name>/chains/*.json), sorted."""
    base = os.path.join(ROOT, "sectors")
    if not os.path.isdir(base): return []
    return sorted(n for n in os.listdir(base) if os.path.isdir(os.path.join(base, n, "chains"))
                  and any(f.endswith(".json") for f in os.listdir(os.path.join(base, n, "chains"))))
