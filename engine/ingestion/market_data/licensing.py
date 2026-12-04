"""What a public file may contain.

The repo is public and a price provider's individual plan does not allow redistribution, so every value
computed from a licensed provider's price or field (price, volume, market cap, enterprise value, a multiple
or its percentile, a provider market cap used as a cross-check) is tagged licensed:

    record["licensed"] = ["price", "market_cap", ...]     names of the keys of that record that are licensed
    record["market_cap_public"] = "..."                    optional: what a public file shows for that key

public_view(obj) is the one function that decides what a tracked file may hold: it drops every licensed
key (or swaps in its "<key>_public" text), removes the tag, and leaves "withheld": "price data private".
Every writer of tracked files (research/**, sectors/*/site/*.json, sectors/*/data/**) writes
public_view(x); with --private the full x is also written under private/ (engine.config.PRIVATE_DIR, ignored
by git). Prices a person typed into research/market_data/quotes.csv are not licensed and are never tagged.
Missing values stay missing: nothing here replaces a dropped number with an estimate.
"""
import copy, json, os, shutil
from engine import config

NOTE = "price data private"
# keys of a valuation point that are computed from a licensed price (or from a provider split factor)
PRICE_DERIVED = ("price", "market_cap", "fd_market_cap", "fd_shares", "ev", "ev_revenue", "ev_ebitda", "fcf_yield", "adv_usd_30d",
                 "conversion_shares", "converted_debt", "ev_revenue_pct", "ev_ebitda_pct", "fcf_yield_pct", "market_cap_pct",
                 "ev_revenue_pct_full", "ev_ebitda_pct_full", "fcf_yield_pct_full", "market_cap_pct_full", "crosscheck", "series")
SPLIT_DERIVED = ("shares", "diluted_shares")   # put on one share basis with the provider's split factors

def tag(rec, keys):
    """Mark the keys of rec that exist as licensed; returns rec."""
    have = [k for k in keys if k in rec]
    if have: rec["licensed"] = sorted(set(rec.get("licensed") or []) | set(have))
    return rec

def public_view(obj):
    """A copy of obj with every licensed value dropped (see the module docstring)."""
    if isinstance(obj, list): return [public_view(x) for x in obj]
    if not isinstance(obj, dict): return copy.deepcopy(obj)
    lic = obj.get("licensed")
    if not isinstance(lic, list): return {k: public_view(v) for k, v in obj.items()}
    out = {}
    for k, v in obj.items():
        if k == "licensed" or k.endswith("_public") and k[:-7] in lic: continue
        if k in lic:
            if k + "_public" in obj: out[k] = public_view(obj[k + "_public"])
            continue
        out[k] = public_view(v)
    out["withheld"] = NOTE
    return out

def has_licensed(obj):
    if isinstance(obj, list): return any(has_licensed(x) for x in obj)
    if isinstance(obj, dict): return bool(obj.get("licensed")) or any(has_licensed(v) for v in obj.values())
    return False

def private_twin(path, create=True):
    """The path under private/ that mirrors a path in the repo (its folder is created unless create=False)."""
    rel = os.path.relpath(path, config.ROOT)
    p = config.private_dir(os.path.dirname(rel), create=create)
    return os.path.join(p, os.path.basename(rel))

def read_full(path, date_of=lambda v: ((v or {}).get("now") or {}).get("date") or ""):
    """{key: record} from a tracked file and its twin under private/: per key the private (full) record unless the tracked one
    is dated later (a later run without --private updated only the tracked file), so a stale private copy is never used."""
    def rd(p):
        if not os.path.exists(p): return {}
        with open(p) as fh: return json.load(fh)
    pub, priv = rd(path), rd(private_twin(path, create=False))
    out = dict(pub)
    for k, v in priv.items():
        if k not in pub or date_of(v) >= date_of(pub[k]): out[k] = v
    return out

def write_text(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = f"{path}.{os.getpid()}.tmp"
    with open(tmp, "w") as fh: fh.write(text)
    os.replace(tmp, path)

def write_json(path, obj, private=False, **kw):
    """Write public_view(obj) to path (a tracked file), and the full obj to its twin under private/ when
    private is true. Returns the private path or None."""
    kw = kw or dict(indent=1)
    write_text(path, json.dumps(public_view(obj), **kw))
    if not private: return None
    tw = private_twin(path)
    write_text(tw, json.dumps(obj, **kw))
    return tw

def copy_site(sector, replace=None):
    """private/sectors/<sector>/site/: copies of the page files, with the full version of the data files
    named in replace ({file name: object}), for a private dashboard."""
    src = os.path.join(config.sector_dir(sector), "site")
    dst = config.private_dir("sectors", sector, "site")
    for root, dirs, files in os.walk(src):
        dirs[:] = [d for d in dirs if d not in ("node_modules", "__pycache__")]
        for fn in files:
            rel = os.path.relpath(os.path.join(root, fn), src)
            os.makedirs(os.path.dirname(os.path.join(dst, rel)), exist_ok=True)
            shutil.copy2(os.path.join(root, fn), os.path.join(dst, rel))
    for fn, obj in (replace or {}).items():
        write_text(os.path.join(dst, fn), json.dumps(obj, separators=(",", ":")))
    return dst
