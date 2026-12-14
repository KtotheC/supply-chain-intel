"""Public head lines (ROADMAP-SPEC, Shared foundations: point-in-time store).

research/heads/<file>.txt holds one line per area: area, as_of, captured_at, source and the sha256 of the area's
latest manifest (or ledger) record. A later edit of a private file then shows against the committed head. A head never
holds names, ranks, values or counts (the row count waits for the providers' terms, Decision 39): every field must
match a strict pattern, so nothing else can be written into a tracked head file. The portfolio's file is
research/heads/portfolio.txt (its params line and its ledger line)."""
import os, re
from engine import config
from engine.store import chain, snapshots

FIELDS = ("area", "as_of", "captured_at", "source", "sha256")
PATTERNS = {
    "area": re.compile(r"[a-z0-9][a-z0-9-]{0,63}"),
    "as_of": re.compile(r"\d{4}-\d{2}-\d{2}"),
    "captured_at": re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d{1,6})?Z|unknown"),
    "source": re.compile(r"[a-z0-9][a-z0-9.-]{0,63}"),
    "sha256": re.compile(r"[0-9a-f]{64}"),
}
FILE_RE = re.compile(r"[a-z0-9][a-z0-9-]{0,63}")
HEADER = ("# Head lines (ROADMAP-SPEC, Shared foundations): area, as_of, captured_at, source and the sha256 of the "
          "area's latest private record. No names, ranks, values or counts.")

def heads_dir():
    return os.path.join(config.ROOT, "research", "heads")

def head_path(file_name):
    if not FILE_RE.fullmatch(file_name or ""): raise ValueError(f"bad head file name {file_name!r}")
    return os.path.join(heads_dir(), file_name + ".txt")

def format_line(area, as_of, captured_at, source, sha256):
    vals = dict(area=area, as_of=as_of, captured_at=captured_at or "unknown", source=source, sha256=sha256)
    for k in FIELDS:
        if not (isinstance(vals[k], str) and PATTERNS[k].fullmatch(vals[k])):
            raise ValueError(f"head field {k}={vals[k]!r} does not match its pattern")
    return "\t".join(f"{k}={vals[k]}" for k in FIELDS)

def parse_line(line):
    """{area, as_of, captured_at, source, sha256} from one head line; ValueError for anything else."""
    parts = line.rstrip("\n").split("\t")
    kv = dict(p.split("=", 1) for p in parts if "=" in p)
    if len(parts) != len(FIELDS) or tuple(kv) != FIELDS:
        raise ValueError(f"not a head line: {line!r}")
    for k in FIELDS:
        if not PATTERNS[k].fullmatch(kv[k]): raise ValueError(f"head field {k}={kv[k]!r} does not match its pattern")
    return kv

def read_heads(file_name):
    """{area: fields} from research/heads/<file_name>.txt ({} when it does not exist)."""
    p = head_path(file_name)
    if not os.path.exists(p): return {}
    out = {}
    with open(p, encoding="utf-8") as f:
        for line in f:
            if not line.strip() or line.startswith("#"): continue
            h = parse_line(line); out[h["area"]] = h
    return out

def write_head(file_name, area, *, as_of, captured_at, source, sha256):
    """Set area's line in research/heads/<file_name>.txt (other areas' lines are kept; lines sorted by area) and return
    the file's path. The caller decides whether the file is committed."""
    line = format_line(area, as_of, captured_at, source, sha256)
    heads = read_heads(file_name)
    heads[area] = parse_line(line)
    os.makedirs(heads_dir(), exist_ok=True)
    p = head_path(file_name)
    body = HEADER + "\n" + "".join(format_line(**heads[a]) + "\n" for a in sorted(heads))
    tmp = f"{p}.tmp-{os.getpid()}"
    with open(tmp, "w", encoding="utf-8") as f: f.write(body)
    os.replace(tmp, p)
    return p

def write_area_head(area, file_name=None):
    """The head of a store area from its latest manifest row (file research/heads/<area>.txt unless file_name)."""
    rows = snapshots.manifest(area)
    if not rows: raise snapshots.StoreError(f"area {area!r} has no manifest rows")
    r = rows[-1]
    return write_head(file_name or area, area, as_of=r["as_of"], captured_at=r.get("captured_at"), source=r["source"],
                      sha256=r["hash"])

def check(file_name, area, chain_path):
    """(ok, message): the head's sha256 is the hash of a record in chain_path (a manifest or a ledger) and the chain
    verifies. The head may trail the chain (records appended since the last head); it may not name a record the chain
    does not hold."""
    h = read_heads(file_name).get(area)
    if h is None: return False, f"no head line for {area!r} in {file_name}.txt"
    res = chain.verify(chain_path)
    if not res["ok"]: return False, f"{chain_path} does not verify: " + "; ".join(res["errors"][:3])
    hashes = [r["hash"] for r in chain.read(chain_path)]
    if h["sha256"] not in hashes: return False, f"the {area} head names a record that is not in {chain_path}"
    behind = len(hashes) - 1 - hashes.index(h["sha256"])
    return True, ("head matches the latest record" if behind == 0 else f"head matches; {behind} record(s) since the head")

def check_area(area, file_name=None):
    return check(file_name or area, area, snapshots.manifest_path(area))
