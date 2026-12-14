"""As-of readers (ROADMAP-SPEC item 4 phase 0): given a cutoff, a reader never returns a row captured after it, and on
the default basis never one imported after it either.

basis "imported" (default; what we knew): a row is visible at a cutoff when its imported_at, its captured_at (when
known) and its as_of are all on or before the cutoff. Decisions use this basis: a file captured early but imported
late was not known to us before it was imported.
basis "captured" (what the source had published): captured_at (imported_at when the capture time is unknown) and
as_of on or before the cutoff.

A cutoff is a timezone-aware datetime, an ISO UTC time ('...Z'), or a date ('YYYY-MM-DD', meaning the end of that UTC
day). Naive datetimes are refused."""
import datetime
from engine.store import snapshots

UTC = datetime.timezone.utc
BASES = ("imported", "captured")

def parse_utc(s):
    """An aware UTC datetime from a store time string ('2026-12-11T21:30:00Z' or with microseconds)."""
    snapshots.check_utc(s, "time")
    return datetime.datetime.fromisoformat(s[:-1]).replace(tzinfo=UTC)

def iso(dt):
    """The store's string for an aware datetime."""
    if dt.tzinfo is None: raise ValueError("naive datetime: give a timezone")
    return dt.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%S.%fZ")

def cutoff_of(x):
    """The cutoff as an aware UTC datetime."""
    if isinstance(x, datetime.datetime):
        if x.tzinfo is None: raise ValueError("naive datetime cutoff: give a timezone")
        return x.astimezone(UTC)
    if isinstance(x, datetime.date):
        return datetime.datetime.combine(x, datetime.time.max, tzinfo=UTC)
    if isinstance(x, str):
        if snapshots.DATE_RE.fullmatch(x): return cutoff_of(datetime.date.fromisoformat(x))
        return parse_utc(x)
    raise TypeError(f"cutoff must be a date, an aware datetime or a string, not {type(x).__name__}")

def visible(row, cutoff, basis="imported"):
    """True when row could be known at cutoff on the given basis."""
    if basis not in BASES: raise ValueError(f"basis must be one of {BASES}")
    c = cutoff_of(cutoff)
    if datetime.date.fromisoformat(row["as_of"]) > c.date(): return False
    imp = parse_utc(row["imported_at"])
    cap = parse_utc(row["captured_at"]) if row.get("captured_at") else None
    if basis == "imported":
        return imp <= c and (cap is None or cap <= c)
    return (cap or imp) <= c

def rows(area, cutoff=None, key=None, key_prefix=None, basis="imported", where=None):
    """The latest visible revision of each key in area (every key when cutoff is None), ordered by as_of then seq.
    key / key_prefix / where (a function of the row) narrow the keys."""
    if basis not in BASES: raise ValueError(f"basis must be one of {BASES}")
    if cutoff is not None: cutoff_of(cutoff)
    best = {}
    for r in snapshots.manifest(area):
        if key is not None and r["key"] != key: continue
        if key_prefix is not None and not r["key"].startswith(key_prefix): continue
        if where is not None and not where(r): continue
        if cutoff is not None and not visible(r, cutoff, basis): continue
        best[r["key"]] = r                      # manifest order: a later visible revision replaces an earlier one
    return sorted(best.values(), key=lambda r: (r["as_of"], r["seq"]))

def latest(area, cutoff=None, key=None, key_prefix=None, basis="imported", where=None):
    """The visible row with the latest as_of (then the latest written), or None."""
    rs = rows(area, cutoff, key, key_prefix, basis, where)
    return rs[-1] if rs else None

def knowable_at(row, basis="imported"):
    """When the row's content could first be used: imported_at on the imported basis (it is never before captured_at
    there), captured_at (imported_at when unknown) on the captured basis."""
    if basis == "imported":
        times = [row["imported_at"]] + ([row["captured_at"]] if row.get("captured_at") else [])
        return iso(max(parse_utc(t) for t in times))
    return row.get("captured_at") or row["imported_at"]
