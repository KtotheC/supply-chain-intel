"""Append-only, hash-chained JSONL (ROADMAP-SPEC item 4 phase 0). Store manifests and the portfolio ledger use it.

Every record carries seq (0, 1, ...), prev_hash (the previous record's hash; GENESIS for the first) and hash, the
sha256 of the record's canonical JSON without "hash". An edit of any written byte breaks the chain at that record or
the next, and verify() says where. append() verifies the whole file first and refuses to extend a broken chain."""
import fcntl, hashlib, json, os

GENESIS = "0" * 64
RESERVED = ("seq", "prev_hash", "hash")

class ChainError(RuntimeError):
    """A hash-chained file failed verification; nothing more is appended to it."""

def canonical(obj):
    """The bytes every hash in the store is computed over: sorted keys, no spaces, UTF-8, no NaN or infinity."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")

def sha256(b):
    return hashlib.sha256(b).hexdigest()

def record_hash(rec):
    """The hash a record must carry: sha256 of its canonical JSON without the "hash" key."""
    return sha256(canonical({k: v for k, v in rec.items() if k != "hash"}))

def _check(raw):
    """(records, errors, last_hash) for the bytes of a chain file."""
    recs, errors, prev = [], [], GENESIS
    lines = raw.split(b"\n")
    if raw and lines[-1] != b"":
        errors.append("the file does not end with a newline (a torn or edited last line)")
    body = lines[:-1] if lines[-1] == b"" else lines
    for i, line in enumerate(body):
        if not line:
            errors.append(f"line {i + 1}: empty line"); continue
        try:
            rec = json.loads(line.decode("utf-8"))
        except (UnicodeDecodeError, ValueError) as e:
            errors.append(f"line {i + 1}: not JSON ({e.__class__.__name__})"); prev = None; continue
        if not isinstance(rec, dict):
            errors.append(f"line {i + 1}: not a JSON object"); prev = None; continue
        n = len(recs)
        if rec.get("seq") != n: errors.append(f"line {i + 1}: seq is {rec.get('seq')!r}, expected {n}")
        if prev is not None and rec.get("prev_hash") != prev:
            errors.append(f"line {i + 1}: prev_hash does not match the previous record's hash")
        h = record_hash(rec)
        if rec.get("hash") != h: errors.append(f"line {i + 1}: hash does not match the record's content")
        recs.append(rec); prev = h          # the next record must point at this record's true hash
    return recs, errors, (recs[-1].get("hash") if recs else GENESIS)

def read(path):
    """The records of path in order; [] when the file does not exist. Raises ChainError when the file does not verify."""
    if not os.path.exists(path): return []
    with open(path, "rb") as f: raw = f.read()
    recs, errors, _ = _check(raw)
    if errors: raise ChainError(f"{path}: " + "; ".join(errors[:5]))
    return recs

def verify(path):
    """{ok, n, errors, last_hash} for path. A missing file is an empty, valid chain."""
    if not os.path.exists(path): return dict(ok=True, n=0, errors=[], last_hash=GENESIS)
    with open(path, "rb") as f: raw = f.read()
    recs, errors, last = _check(raw)
    return dict(ok=not errors, n=len(recs), errors=errors, last_hash=last)

def append(path, rec):
    """Append rec (a dict without seq, prev_hash or hash) under an exclusive lock and return the stored record (with
    seq, prev_hash and hash). The file is verified first; a broken chain raises ChainError and nothing is written."""
    if not isinstance(rec, dict): raise TypeError("a chain record is a dict")
    bad = [k for k in RESERVED if k in rec]
    if bad: raise ValueError(f"a new record may not set {bad}: the chain sets them")
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "a+b") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        try:
            f.seek(0); raw = f.read()
            recs, errors, last = _check(raw)
            if errors: raise ChainError(f"{path}: " + "; ".join(errors[:5]))
            out = dict(rec, seq=len(recs), prev_hash=last)
            out["hash"] = record_hash(out)
            f.seek(0, os.SEEK_END)
            f.write(canonical(out) + b"\n"); f.flush(); os.fsync(f.fileno())
            return out
        finally:
            fcntl.flock(f, fcntl.LOCK_UN)

def last(path):
    """The last record of path, or None."""
    recs = read(path)
    return recs[-1] if recs else None
