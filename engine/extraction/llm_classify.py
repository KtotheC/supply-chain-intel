"""LLM classification of the passages the rules could not settle.

Only extracted passages go to the model, never whole filings. A passage is sent
when its relationship needs review (confidence below high, or conflicting
directions for the pair) or when the rules labelled it low confidence. Each
label is stored with the evidence key, so the rules output is never edited and a
re-run only pays for passages it has not seen.

  python -m engine.extraction.llm_classify --sector datacenter --dry-run    # count and price only
  python -m engine.extraction.llm_classify --sector datacenter              # submit a Message Batch (50% price)
  python -m engine.extraction.llm_classify --sector datacenter --collect    # fetch finished batch results
  python -m engine.extraction.llm_classify --sector datacenter --sync       # small runs, immediate answers

Credentials: the zero-argument client reads ANTHROPIC_API_KEY or an `ant auth login` profile.
In:  sectors/<s>/data/passages.json.gz, relationships.json, sec_edges.json, discovered.json
Out: sectors/<s>/data/llm_labels.json  {"<accession>:<offset>:<object>": label}
     sectors/<s>/data/llm_batches.json (submitted batch ids)
"""
import gzip, json, os, sys, time
from concurrent.futures import ThreadPoolExecutor
from engine import config

MODEL = "claude-opus-5-5"
PRICE = {"claude-opus-5-5": (4.0, 20.0)}          # USD per 1M input / output tokens, standard rate
PROMPT_VERSION = "rel-v1"
GROUP = 8                                          # passages per request
TYPES = ["supplies", "purchases_from", "competes_with", "licenses_to", "licenses_from", "contract_with", "partner", "mentions"]

SYSTEM = """You label commercial relationships stated in excerpts from SEC filings.

Each item gives the FILER (company A, whose filing the excerpt comes from), the NAMED company (B), and the excerpt.
Label the relationship the excerpt itself states, read as "A <type> B":
  supplies        A sells products or services to B; B is A's customer, tenant or offtaker
  purchases_from  A buys from B; B is A's supplier, foundry, contract manufacturer or landlord
  competes_with   A and B compete
  licenses_to     A licenses technology or IP to B, or receives royalties from B
  licenses_from   A licenses technology or IP from B, or pays royalties to B
  contract_with   A has an agreement with B and the excerpt does not say who sells to whom
  partner         joint venture, alliance, co-development, or an equity investment between A and B
  mentions        B is named but no relationship between A and B is stated

Rules:
- Use only the excerpt. Do not use outside knowledge about either company, even when you know the relationship exists.
- If the excerpt is about a third party's relationship with B, or B is named as an example of a market, an index, a peer, a former employer of an executive or a risk, label it "mentions".
- If A is a subsidiary, segment or plan of B, or B of A, label it "mentions".
- exposure_pct: B's share of A's revenue in percent, only when the excerpt states it for B; otherwise null.
- contract_value_usd: the dollar value of the agreement or orders between A and B, only when the excerpt states it; otherwise null.
- products: the goods or services exchanged as the excerpt names them (short noun phrases), or an empty list.
- confidence: high when the excerpt states the relationship outright, medium when it is implied, low when you are unsure.
- rationale: one sentence quoting the words that decide the label.
Return one label per item, with the item's id."""

SCHEMA = {
    "type": "object",
    "properties": {"labels": {"type": "array", "items": {
        "type": "object",
        "properties": {
            "id": {"type": "string"},
            "type": {"type": "string", "enum": TYPES},
            "confidence": {"type": "string", "enum": ["high", "medium", "low"]},
            "products": {"type": "array", "items": {"type": "string"}},
            "exposure_pct": {"anyOf": [{"type": "number"}, {"type": "null"}]},
            "contract_value_usd": {"anyOf": [{"type": "number"}, {"type": "null"}]},
            "rationale": {"type": "string"},
        },
        "required": ["id", "type", "confidence", "products", "exposure_pct", "contract_value_usd", "rationale"],
        "additionalProperties": False,
    }}},
    "required": ["labels"],
    "additionalProperties": False,
}

def key(p): return f'{p["accession"]}:{p["offset"]}:{p["object"]}'

def load_names(d):
    E = json.load(open(f"{d}/sec_edges.json"))
    names = {n["id"]: n["name"] for n in E["nodes"]}
    if os.path.exists(f"{d}/discovered.json"):
        for c in json.load(open(f"{d}/discovered.json")).get("companies", []):
            names.setdefault(f'cik:{c["cik"]}', c.get("name", c["cik"]))
    return names

def select(d, labels, include_high=False):
    """Passages that need a model's reading and have no label yet."""
    P = json.load(gzip.open(f"{d}/passages.json.gz", "rt"))["passages"]
    R = json.load(open(f"{d}/relationships.json"))["relationships"]
    review = {(r["subject"], r["object"], r["type"]) for r in R if r["needs_review"] or include_high}
    # a passage with no signal at all names B in passing: not worth a request
    out = [p for p in P if key(p) not in labels and p["signals"] and
           ((p["subject"], p["object"], p["type"]) in review or p["confidence"] == "low")]
    seen, uniq = set(), []
    for p in out:
        if key(p) not in seen: seen.add(key(p)); uniq.append(p)
    return uniq

def groups(ps, names):
    for i in range(0, len(ps), GROUP):
        chunk = ps[i:i + GROUP]
        items = [{"id": str(j), "filer": names.get(p["subject"], p["subject"]), "named": names.get(p["object"], p["object"]),
                  "form": p["form"], "filed": p["filing_date"], "excerpt": p["passage"]} for j, p in enumerate(chunk)]
        yield f"g{i // GROUP:05d}", chunk, json.dumps(items, ensure_ascii=False, indent=1)

def params(model, user):
    return dict(model=model, max_tokens=8000,
                system=[{"type": "text", "text": SYSTEM, "cache_control": {"type": "ephemeral"}}],
                output_config={"effort": "low", "format": {"type": "json_schema", "schema": SCHEMA}},
                messages=[{"role": "user", "content": "Label each item.\n\n" + user}])

def estimate(gs, model, batch):
    inp = sum(len(SYSTEM) + len(u) for _, _, u in gs) / 3.5
    out = sum(len(c) for _, c, _ in gs) * 250   # label + reasoning at low effort, per passage
    pi, po = PRICE.get(model, PRICE[MODEL])
    return (inp * pi + out * po) / 1e6 * (0.5 if batch else 1.0)

def absorb(msg, chunk, model, labels):
    """Store the labels in one response. Returns the number stored."""
    if msg.stop_reason == "refusal" or msg.stop_reason == "max_tokens":
        print(f"  skipped group: stop_reason={msg.stop_reason}", file=sys.stderr); return 0
    text = next((b.text for b in msg.content if b.type == "text"), "")
    try: got = json.loads(text)["labels"]
    except (ValueError, KeyError): print("  unparseable response", file=sys.stderr); return 0
    n = 0
    for lab in got:
        try: p = chunk[int(lab["id"])]
        except (ValueError, IndexError): continue
        lab = {k: v for k, v in lab.items() if k != "id"}
        labels[key(p)] = dict(lab, model=getattr(msg, "model", model), prompt=PROMPT_VERSION, rule_type=p["type"], rule_confidence=p["confidence"])
        n += 1
    return n

def main(sector, model=MODEL, budget=5.0, limit=None, sync=False, collect=False, dry_run=False, include_high=False):
    d = config.data_dir(sector)
    lab_f, bat_f = f"{d}/llm_labels.json", f"{d}/llm_batches.json"
    labels = json.load(open(lab_f)) if os.path.exists(lab_f) else {}
    batches = json.load(open(bat_f)) if os.path.exists(bat_f) else []
    names = load_names(d)
    ps = select(d, labels, include_high)[:limit]
    gs = list(groups(ps, names))
    cost = estimate(gs, model, batch=not sync)
    print(f"{len(ps)} passages to label in {len(gs)} requests; estimated ${cost:.2f} ({'sync' if sync else 'batch, 50% rate'}); {len(labels)} already labelled", file=sys.stderr)
    if dry_run: return
    import anthropic
    client = anthropic.Anthropic()

    if collect:
        pending = []
        for b in batches:
            info = client.messages.batches.retrieve(b["id"])
            if info.processing_status != "ended":
                print(f"  {b['id']}: {info.processing_status}", file=sys.stderr); pending.append(b); continue
            chunks = {gid: chunk for gid, chunk in ((g["gid"], g["passages"]) for g in b["groups"])}
            n = 0
            for res in client.messages.batches.results(b["id"]):   # results come in any order: key by custom_id
                if res.result.type == "succeeded":
                    n += absorb(res.result.message, chunks[res.custom_id], model, labels)
                else:
                    print(f"  {res.custom_id}: {res.result.type}", file=sys.stderr)
            print(f"  {b['id']}: {n} labels", file=sys.stderr)
        json.dump(labels, open(lab_f, "w"), indent=0)
        json.dump(pending, open(bat_f, "w"))
        print(f"{len(labels)} labels in {lab_f}; re-run engine.verification.relationships to apply them", file=sys.stderr)
        return

    if not gs: return
    if cost > budget:
        raise SystemExit(f"estimated ${cost:.2f} is over --budget ${budget:.2f}; lower --limit or raise --budget")

    if sync:
        def one(g):
            gid, chunk, user = g
            # On a policy decline the API re-runs the request on a fallback model it picks by category.
            msg = client.beta.messages.create(**params(model, user), betas=["server-side-fallback-2026-07-01"], fallbacks="default")
            return chunk, msg
        with ThreadPoolExecutor(4) as ex:
            for i, (chunk, msg) in enumerate(ex.map(one, gs)):
                absorb(msg, chunk, model, labels)
                if i % 20 == 0: json.dump(labels, open(lab_f, "w"), indent=0)
        json.dump(labels, open(lab_f, "w"), indent=0)
        print(f"{len(labels)} labels in {lab_f}", file=sys.stderr)
        return

    from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
    from anthropic.types.messages.batch_create_params import Request
    batch = client.messages.batches.create(requests=[
        Request(custom_id=gid, params=MessageCreateParamsNonStreaming(**params(model, user))) for gid, _, user in gs])
    # Keep the exact passages each request carried, so results map back even if passages.json.gz is rebuilt.
    batches.append(dict(id=batch.id, model=model, submitted=time.strftime("%Y-%m-%dT%H:%M:%S"),
                        groups=[dict(gid=gid, passages=[{k: p[k] for k in ("accession", "offset", "object", "type", "confidence")} for p in chunk]) for gid, chunk, _ in gs]))
    json.dump(batches, open(bat_f, "w"))
    print(f"submitted batch {batch.id}; most finish within an hour. Then run with --collect", file=sys.stderr)

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--sector", required=True)
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--budget", type=float, default=5.0, help="refuse to submit above this estimated cost in USD")
    ap.add_argument("--limit", type=int, help="label at most this many passages")
    ap.add_argument("--include-high", action="store_true", help="also re-check relationships the rules rated high (for measuring rule accuracy)")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--sync", action="store_true"); g.add_argument("--collect", action="store_true"); g.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    main(a.sector, a.model, a.budget, a.limit, a.sync, a.collect, a.dry_run, a.include_high)
