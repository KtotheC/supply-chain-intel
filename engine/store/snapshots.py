"""Write-once objects with one hash-chained manifest per area (ROADMAP-SPEC item 4 phase 0; Shared foundations).

write_once(area, key, data, path, ...) stores data (bytes) at path, a file under private/, makes it read-only and
appends a manifest row: seq, snapshot_id, area, key, path ("private/..."), sha256, bytes, source, as_of, captured_at
(UTC, or None when unknown), imported_at (UTC), licence_class, meta, supersedes, prev_hash, hash.
- The same bytes again for a key are a no-op that returns the existing row.
- Different bytes for a key are refused (WriteConflict), unless supersede=True: then a new revision is stored at a
  new path and its row names the row it supersedes. Nothing is ever overwritten or deleted.
- Objects live under private/ only (licensed or derived data); the public trace of an area is its head line
  (engine.store.heads), never the object or the manifest.
"""
import datetime, json, os, re
from engine import config
from engine.store import chain

AREA_DIRS = {
    "screener": ("screener",),                       # raw exports and normalised snapshots (item 12)
    "intersection": ("screener", "intersection"),    # the intersection tracker (item 12)
    "queue": ("research", "queue"),                  # research queues (item 13)
    "portfolio": ("research", "portfolio"),          # book rules files (item 9); ledgers are separate chains there
    "sec-vintages": ("store", "sec"),                # dated copies of SEC's ticker file (item 4 phase 0)
}
LICENCE_CLASSES = ("licensed", "licensed_derived", "own", "public")
AREA_RE = re.compile(r"[a-z0-9][a-z0-9-]{0,63}")
SOURCE_RE = re.compile(r"[a-z0-9][a-z0-9.-]{0,63}")
DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}")
UTC_RE = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d{1,6})?Z")

class StoreError(RuntimeError):
    """The store cannot do what was asked without breaking write-once or the hash chain."""

class WriteConflict(StoreError):
    """Different bytes for a key that already holds an object (or a file in the way)."""

def utc_now():
    """The current time as the store writes it: ISO 8601, UTC, microseconds, 'Z'."""
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")

def check_date(v, what="as_of"):
    if not (isinstance(v, str) and DATE_RE.fullmatch(v)): raise ValueError(f"{what} must be YYYY-MM-DD, not {v!r}")
    datetime.date.fromisoformat(v)
    return v

def check_utc(v, what="captured_at", allow_none=False):
    if v is None and allow_none: return None
    if not (isinstance(v, str) and UTC_RE.fullmatch(v)):
        raise ValueError(f"{what} must be a UTC time like 2026-12-11T21:30:00Z, not {v!r}")
    datetime.datetime.fromisoformat(v[:-1])
    return v

def private_base():
    """The private folder (created if missing); it follows config.ROOT and config.PRIVATE_DIR as tests patch them."""
    return config.private_dir()

def manifest_path(area):
    if not (isinstance(area, str) and AREA_RE.fullmatch(area)): raise ValueError(f"bad area name {area!r}")
    return os.path.join(config.private_dir(*(AREA_DIRS.get(area) or ("store", area))), "manifest.jsonl")

def rel_path(path):
    """'private/<relative path>' for an absolute path under the private folder; raises for any other path."""
    base = os.path.realpath(private_base())
    p = os.path.realpath(os.path.abspath(path))
    if not (p == base or p.startswith(base + os.sep)):
        raise StoreError(f"store objects live under private/ only, not {path}")
    return "private/" + os.path.relpath(p, base).replace(os.sep, "/")

def abs_path(row_or_path):
    """The absolute path of a manifest row's object (or of a 'private/...' path)."""
    p = row_or_path["path"] if isinstance(row_or_path, dict) else row_or_path
    if not p.startswith("private/") or ".." in p.split("/"): raise StoreError(f"not a store path: {p!r}")
    return os.path.join(private_base(), *p[len("private/"):].split("/"))

def manifest(area):
    """Every manifest row of area, in order (raises chain.ChainError when the manifest does not verify)."""
    return chain.read(manifest_path(area))

def find(area, key):
    """The latest revision's row for key, or None."""
    rows = [r for r in manifest(area) if r.get("key") == key]
    return rows[-1] if rows else None

def _sha_file(p):
    with open(p, "rb") as f: return chain.sha256(f.read())

def _write_object(p, data):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    tmp = f"{p}.tmp-{os.getpid()}"
    with open(tmp, "wb") as f:
        f.write(data); f.flush(); os.fsync(f.fileno())
    os.chmod(tmp, 0o444)
    os.replace(tmp, p)

def write_once(area, key, data, path, *, as_of, source, licence_class, captured_at=None, imported_at=None, meta=None,
               supersede=False):
    """Store data (bytes) under (area, key) at path (absolute, under private/) and return its manifest row.
    as_of: the date the object describes (YYYY-MM-DD). captured_at: when the source produced it (UTC), None when unknown.
    imported_at: when it entered the store (default now). source: provider or producer name (lower case, e.g.
    'stockanalysis', 'sec', 'engine'). licence_class: one of LICENCE_CLASSES. meta: a JSON-able dict kept in the row.
    The same bytes again: the existing row (no-op). Different bytes: WriteConflict unless supersede=True."""
    if not isinstance(data, (bytes, bytearray)): raise TypeError("write_once stores bytes")
    data = bytes(data)
    if not (isinstance(key, str) and key and key == key.strip() and ".." not in key.split("/") and "\n" not in key):
        raise ValueError(f"bad key {key!r}")
    check_date(as_of)
    check_utc(captured_at, allow_none=True)
    imported_at = check_utc(imported_at or utc_now(), "imported_at")
    if not (isinstance(source, str) and SOURCE_RE.fullmatch(source)): raise ValueError(f"bad source name {source!r}")
    if licence_class not in LICENCE_CLASSES: raise ValueError(f"licence_class must be one of {LICENCE_CLASSES}")
    if meta is not None and not isinstance(meta, dict): raise TypeError("meta is a dict")
    chain.canonical(meta or {})                       # must be JSON-able, no NaN
    rel = rel_path(path)
    p = abs_path(rel)
    mp = manifest_path(area)
    h = chain.sha256(data)
    prev = find(area, key)
    if prev is not None:
        if prev["sha256"] == h:
            ap = abs_path(prev)
            if not os.path.exists(ap): raise StoreError(f"{area}:{key}: the manifest names {prev['path']}, which is missing")
            if _sha_file(ap) != h: raise StoreError(f"{area}:{key}: {prev['path']} no longer matches its manifest hash")
            return prev
        if not supersede:
            raise WriteConflict(f"{area}:{key} already holds different bytes (sha256 {prev['sha256'][:12]}); "
                                "a revision needs supersede=True and a new path")
        if rel == prev["path"]: raise WriteConflict(f"{area}:{key}: a revision needs a new path, not {rel}")
    if any(r.get("path") == rel for r in manifest(area)):
        raise WriteConflict(f"{rel} already belongs to another manifest row")
    if os.path.exists(p):
        if _sha_file(p) != h: raise WriteConflict(f"{rel} exists with different bytes; nothing is overwritten")
    else:
        _write_object(p, data)
    row = dict(snapshot_id=f"{area}/{key}@{h[:12]}", area=area, key=key, path=rel, sha256=h, bytes=len(data),
               source=source, as_of=as_of, captured_at=captured_at, imported_at=imported_at,
               licence_class=licence_class, meta=meta or {}, supersedes=prev["hash"] if prev else None)
    return chain.append(mp, row)

def read_bytes(row):
    """The object's bytes, checked against the row's sha256 (StoreError on a mismatch)."""
    with open(abs_path(row), "rb") as f: data = f.read()
    if chain.sha256(data) != row["sha256"]: raise StoreError(f"{row['path']} does not match its manifest hash")
    return data

def read_json(row):
    return json.loads(read_bytes(row).decode("utf-8"))

def verify(area):
    """{ok, n, errors, last_hash} for an area: the manifest chain, every object's bytes, and each key's revisions
    (a second row for a key must supersede the key's previous row)."""
    res = chain.verify(manifest_path(area))
    if not res["ok"]: return res
    errors, latest = list(res["errors"]), {}
    for r in chain.read(manifest_path(area)):
        try:
            ap = abs_path(r)
            if not os.path.exists(ap): errors.append(f"seq {r['seq']}: {r['path']} is missing")
            elif _sha_file(ap) != r["sha256"]: errors.append(f"seq {r['seq']}: {r['path']} does not match its sha256")
        except StoreError as e:
            errors.append(f"seq {r.get('seq')}: {e}")
        k = r.get("key")
        if k in latest and r.get("supersedes") != latest[k]:
            errors.append(f"seq {r['seq']}: a second row for {k!r} that does not supersede the previous one")
        if k not in latest and r.get("supersedes") is not None:
            errors.append(f"seq {r['seq']}: supersedes a row that is not an earlier revision of {k!r}")
        latest[k] = r["hash"]
    return dict(res, ok=not errors, errors=errors)
