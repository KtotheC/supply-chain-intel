"""The frozen v1.0 pillar config (engine/scoring/pillars_v1.json): loaded once, with its SHA-256.

Every pillar result carries config_version and config_sha256, so an output can always be traced to the exact
definitions that produced it. Thresholds are strings in the file and are read as Fractions (compare.exact)."""
import functools, hashlib, json, os
from . import compare as C

PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "pillars_v1.json")


@functools.lru_cache(maxsize=None)
def _load(path=PATH):
    with open(path, "rb") as f:
        raw = f.read()
    return json.loads(raw), hashlib.sha256(raw).hexdigest()


def cfg():
    return _load()[0]


def sha256():
    return _load()[1]


def version():
    return cfg()["version"]


@functools.lru_cache(maxsize=None)
def _by_id():
    return {p["id"]: p for p in cfg()["pillars"]}


def pillar(pid):
    try:
        return _by_id()[pid]
    except KeyError:
        raise KeyError(f"unknown pillar {pid!r}") from None


def ids(category=None):
    return [p["id"] for p in cfg()["pillars"] if category is None or p["category"] == category]


def category(pid):
    return pillar(pid)["category"]


def threshold(pid):
    """The pillar's threshold as a Fraction (None for categorical pillars)."""
    t = pillar(pid).get("threshold")
    return C.exact(t) if t is not None else None


def op(pid):
    return pillar(pid).get("op")


def limit(name):
    """A value from "limits": strings are read as Fractions, whole numbers stay ints."""
    v = cfg()["limits"][name]
    return C.exact(v) if isinstance(v, str) else v


def tax(name):
    return C.exact(cfg()["tax"][name])


def valuation(name):
    v = cfg()["valuation_constants"][name]
    return C.exact(v) if isinstance(v, str) else v


def reason_codes():
    return cfg()["reason_codes"]


def is_reason_code(code):
    return code in cfg()["reason_codes"]


def fetch_hint(code):
    return cfg()["reason_codes"][code]["fetch_hint"]


def licensed(pid):
    return bool(pillar(pid).get("licensed"))


def public_ids():
    return list(cfg()["public_pillars"])


def private_ids():
    return list(cfg()["private_pillars"])
