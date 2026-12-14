import fs from "node:fs";
import path from "node:path";
import { scrubWithheld, isWithheld, humanizeId } from "./withheld";
import { expandPartsIdentity, securityListings, securityTypes, separateRelated } from "./companies";

/* Typed, forgiving data access. Every reader returns an empty value when a file or field is missing. */

/** The repository root: the folder that holds sectors/. SCI_ROOT overrides it. The site runs from web/, so it is normally the
 *  parent folder; a host that starts the server elsewhere (Vercel runs it from the traced copy) falls back to the next match. */
function findRoot(): string {
  const cwd = /* turbopackIgnore: true */ process.cwd();
  const tries = [process.env.SCI_ROOT, path.resolve(cwd, ".."), cwd, path.resolve(cwd, "..", "..")].filter((p): p is string => !!p);
  const hasSectors = (p: string) => { try { return fs.statSync(path.join(/* turbopackIgnore: true */ p, "sectors")).isDirectory(); } catch { return false; } };
  return tries.find(hasSectors) ?? path.resolve(cwd, "..");
}
export const ROOT = findRoot();
/** A path under the repository root. Not traced by the bundler: next.config.ts lists the public files the site reads. */
const at = (...parts: string[]) => path.join(/* turbopackIgnore: true */ ROOT, ...parts);

type Json = any;
const isObj = (v: unknown): v is Record<string, Json> => !!v && typeof v === "object" && !Array.isArray(v);
/** The date a file or record says it was built (generated / updated / now.date), "" when it has none. */
function dateOf(v: Json): string {
  if (!isObj(v)) return "";
  const d = v.generated ?? v.updated ?? (isObj(v.now) ? v.now.date : undefined);
  return typeof d === "string" ? d : "";
}
/** The fields that can identify a record in a list, tried in this order; a list is merged on the first one every record of
 *  both copies carries and no two records of either copy share. Candidates share their "chain" (25 candidates in four chains)
 *  and are told apart by "id"; triage verdicts share their "node_id" and are told apart by (node_id, cik). */
const KEYS: string[][] = [["id"], ["key"], ["chain"], ["ticker"], ["node_id", "cik"], ["node_id", "ticker"], ["node_id"], ["cik"]];
function keyBy(fields: string[], r: Json): string | null {
  if (!isObj(r) || !fields.every((k) => typeof r[k] === "string" && r[k])) return null;
  return fields.map((k) => `${k}:${r[k]}`).join("|");
}
/** The key fields a list pair is merged on, or null when no field set identifies every record of both copies uniquely. */
export function mergeKey(a: Json[], b: Json[]): string[] | null {
  const unique = (xs: Json[], f: string[]) => {
    const seen = new Set<string>();
    for (const r of xs) { const k = keyBy(f, r); if (k === null || seen.has(k)) return false; seen.add(k); }
    return true;
  };
  return KEYS.find((f) => unique(a, f) && unique(b, f)) ?? null;
}
/** Mirrors engine/ingestion/market_data/licensing.read_full: the private (full) copy is used unless the tracked file is dated
 *  later; lists of records are merged per record, so a partial private file keeps the tracked records it does not hold. A
 *  list whose records no field set identifies uniquely is not merged: the private (full) list is used whole, never collapsed. */
export function mergeFull(pub: Json, priv: Json): Json {
  if (!isObj(pub) || !isObj(priv)) return priv;
  if (dateOf(pub) > dateOf(priv)) return pub;       // a later run without --private: the private copy is stale
  const out: Record<string, Json> = { ...pub, ...priv };
  for (const k of Object.keys(pub)) {
    const a = pub[k], b = priv[k];
    if (!Array.isArray(a) || !Array.isArray(b) || !a.length) continue;
    const f = mergeKey(a, b);
    if (!f) continue;
    const have = new Map<string, Json>(b.map((r: Json) => [keyBy(f, r)!, r]));
    const merged = a.map((r: Json) => {
      const x = have.get(keyBy(f, r)!);
      return x !== undefined && dateOf(x) >= dateOf(r) ? x : r;
    });
    const seen = new Set(a.map((r: Json) => keyBy(f, r)!));
    out[k] = [...merged, ...b.filter((r: Json) => !seen.has(keyBy(f, r)!))];
  }
  return out;
}
/** Parsed files, kept between requests while the file is unchanged (same modification time and size). The big chain file takes
 *  far longer to parse than to use, and tables now ask the server for each page, sort and search. Readers build new objects from
 *  what they read and never change it, so one parsed copy can be shared. */
const parsed = new Map<string, { mtime: number; size: number; value: Json }>();
function readOne(file: string): Json | undefined {
  try {
    const st = fs.statSync(file);
    const hit = parsed.get(file);
    if (hit && hit.mtime === st.mtimeMs && hit.size === st.size) return hit.value;
    const value = JSON.parse(fs.readFileSync(file, "utf8"));
    parsed.set(file, { mtime: st.mtimeMs, size: st.size, value });
    return value;
  } catch { parsed.delete(file); return undefined; }
}
/** Read JSON; when a git-ignored private/ twin exists (full licensed values) it is merged in the way the Python engine does. */
const scrubbed = new Map<string, { pub: Json; priv: Json; value: Json }>();
export function readJson<T>(rel: string, fallback: T): T {
  const pub = readOne(at(rel));
  const priv = readOne(at("private", rel));
  if (pub === undefined && priv === undefined) return fallback;
  const hit = scrubbed.get(rel);
  if (hit && hit.pub === pub && hit.priv === priv) return hit.value as T;
  // withheld-text stubs read as absent everywhere (see lib/withheld.ts); the merge is done first, on the raw files
  const value = scrubWithheld(priv === undefined ? pub : pub === undefined ? priv : mergeFull(pub, priv));
  scrubbed.set(rel, { pub, priv, value });
  return value as T;
}

function listSectors(): string[] {
  try {
    return fs.readdirSync(at("sectors"), { withFileTypes: true }).filter((d) => d.isDirectory() && !d.name.startsWith("__")).map((d) => d.name);
  } catch {
    return [];
  }
}

export type Item = { text: string; cls?: string; url?: string | null };
export type Attr = { n: number; label: string; items: Item[] };
export type NodeLink = { chain: string; node_id: string; name: string; relation: string; explanation?: string; class?: string; source?: string };
export type ChildRef = { id: string; name: string; kind?: string | null; terminal?: boolean | null; researched?: boolean };
export type ChainNode = {
  id: string; name: string; level: number; priority?: string | null; parents: string[]; kind?: string | null; terminal?: boolean | null;
  explain?: string | null; constraint?: string | null; substitution?: string | null; known_makers: string[]; qualified_count?: number | null;
  makers: number; makers_confirmed: number; researched: boolean; attrs: Attr[]; children: ChildRef[]; unexplored?: unknown; links: NodeLink[];
};
export type Maker = {
  node_id: string; name: string; country?: string | null;
  /** Human-readable listing text ("NYSE:XYZ", "not an investable equity (equity delisted ...); parent ...", "named companies ..."). Never read
   *  for a ticker: use the SEC fields below (engine/discovery/recursive.py maker_identity). */
  listing?: string | null;
  /** The research row a split maker came from ("Linde plc / Air Liquide / Air Products"): one row named several companies and
   *  was split into one maker per company (engine/discovery/recursive.py apply_splits); null for any other maker. */
  label?: string | null;
  /** SEC CIK (digits), the US tickers SEC's ticker file gives it (primary first), every known listing as EXCHANGE:SYMBOL, a
   *  subsidiary's parent listing, and the SEC listing status. */
  cik?: string | null; tickers?: string[]; listings?: string[]; parent_listing?: string | null; listing_status?: ListingStatus | null;
  /** SEC periodic reporting, kept apart from the equity listing, and why the maker is not an investable equity (A2). */
  reporting_status?: ListingStatus | null; equity_reason?: string | null;
  /** A maker with no CIK that names a live listing outside the US: the SEC ticker file's coverage reason ("not in SEC's ticker
   *  file (...)"; engine connections.row_coverage, read from site/coverage.json by name), shown beside its home listing. */
  sec_coverage?: string | null;
  /** The verified equity line (the only ticker shown bare) and SEC's type for each ticker ({GOOGM: "preferred"}). */
  equity_ticker?: string | null; security_types?: Record<string, string>;
  /** A related company's listing a private or state-owned maker's row carried with its CIK (companies.ts separateRelated:
   *  Vacuumschmelze's buyer, Energy Fuels); the maker then has no CIK, ticker or listing of its own. */
  related_listing?: string | null;
  status?: string | null; market_cap_usd?: number | null;
  market_cap_date?: string | null; verified?: number | null; verdict?: string | null; makes?: string | null; url?: string | null; agreements?: string | null;
  confidence: Confidence; confidence_basis?: string | null; confidence_url?: string | null; confidence_quote?: string | null; conflict?: string | null; spot_check?: string | null;
};
/** How well a "company X makes part Y" claim is backed (see engine/discovery/quality.py). "Unconfirmed" means nobody has shown it yet, not that it is wrong. */
export type Confidence = "filing" | "company" | "unconfirmed";
export const CONFIDENCE_LEVELS: Confidence[] = ["filing", "company", "unconfirmed"];
const CONF_LABEL: Record<Confidence, string> = {
  filing: "Confirmed in an SEC filing", company: "Confirmed from a primary source", unconfirmed: "Not yet confirmed",
};
export const asConfidence = (v: unknown): Confidence => (CONFIDENCE_LEVELS as string[]).includes(v as string) ? (v as Confidence) : "unconfirmed";
export const confidenceLabel = (level: Confidence | string | null | undefined): string => CONF_LABEL[asConfidence(level)];
/** Sort rank: 0 is the best (filing) and 2 the weakest. Older exports may still say "plausible"; it reads as unconfirmed. */
export const confidenceRank = (level: Confidence | string | null | undefined): number => CONFIDENCE_LEVELS.indexOf(asConfidence(level));
export const isConfirmed = (level: Confidence | string | null | undefined): boolean => confidenceRank(level) <= 1;
export type AuditRow = { kind?: string; stratum?: string; chain?: string; n: number; correct: number; partly: number; wrong: number; cannot_tell: number };
/** One audit row in plain words, e.g. "Across all chains, 36 of 43 sampled confirmed maker claims were exactly right; 6 named a related product". */
export function auditSentence(r: AuditRow, chainLabel = "this chain"): string {
  const scope = !r.chain || r.chain === "all" ? "Across all chains" : `In ${chainLabel}`;
  const st = r.stratum && r.stratum !== "all" ? `${r.stratum} ` : "";
  const parts: string[] = [];
  if (r.kind === "edge") {
    parts.push(`${r.correct} of ${r.n} sampled links between parts were right`);
    if (r.partly) parts.push(`${r.partly} loose or indirect`);
  } else if (r.kind === "triage") {
    parts.push(`${r.correct} of ${r.n} sampled SEC filing matches (${r.stratum || "all"}) held up`);
    if (r.wrong) parts.push(`in ${r.wrong} the filing did not show the company makes the part`);
  } else {
    parts.push(`${r.correct} of ${r.n} sampled ${st}maker claims were exactly right`);
    if (r.partly) parts.push(`${r.partly} named a closely related product rather than the exact part`);
  }
  if (r.kind !== "triage" && r.wrong) parts.push(`${r.wrong} ${r.wrong === 1 ? "was" : "were"} wrong`);
  if (r.cannot_tell) parts.push(`${r.cannot_tell} could not be told`);
  return `${scope}, ${parts.join("; ")}.`;
}
export type ChainQuality = { makers: number; makers_by_level: Record<Confidence, number>; public_by_level: Record<Confidence, number>; conflicts: number; researched_nodes_without_confirmed_maker: number; audit: AuditRow[] };
export type EndDemandItem = { metric: string; value: string; period?: string; source?: string; url?: string | null; note?: string };
export type EndDemand = string | EndDemandItem[] | null;
export type Chain = {
  chain: string; short: string; title: string; sector: string; updated?: string; end_demand?: EndDemand;
  walkthrough: string[]; bottlenecks: string[]; surprises: string[]; nodes: ChainNode[]; makers: Maker[]; quality: ChainQuality;
};
export type ChainCandidate = Record<string, unknown> & { id: string; name: string; listing?: string; chain?: string; node_ids?: string[]; market_cap_usd?: number | null };
export type Connections = {
  links: { a: { chain: string; node_id: string; name: string }; b: { chain: string; node_id: string; name: string }; relation: string; explanation?: string; class?: string; source?: string }[];
  pairs: { a: string; b: string; count: number }[];
  /** members: a subsidiary or acquired company in the group that is its own SEC registrant, with its own name, CIK and
   *  listing text (Universal Stainless & Alloy Products, CIK 931584, in Aperam's group). */
  companies: { name: string; listing?: string; chains: { chain: string; node_ids: string[]; nodes?: string[] }[];
    members?: { name: string; cik: string; listing?: string; chains: { chain: string; node_ids: string[]; nodes?: string[] }[] }[] }[];
};
export type ChainsData = { generated: string; chains: Chain[]; candidates: ChainCandidate[]; connections: Connections };

const str = (v: unknown): string => (typeof v === "string" ? v : "");
/** The engine stores terminal as a boolean or as {is_terminal, reason}: only an explicit true means "end of the chain". */
const isTerminal = (t: unknown): boolean => t === true || (!!t && typeof t === "object" && (t as { is_terminal?: unknown }).is_terminal === true);
const arr = <T = unknown>(v: unknown): T[] => (Array.isArray(v) ? (v as T[]) : []);
const textList = (v: unknown): string[] =>
  arr<unknown>(v).map((x) => (typeof x === "string" ? x : x && typeof x === "object" ? str((x as Record<string, unknown>).text) || str((x as Record<string, unknown>).title) : "")).filter(Boolean);
const paras = (v: unknown): string[] => (typeof v === "string" ? v.split(/\n{2,}/).map((s) => s.trim()).filter(Boolean) : textList(v));

/** End demand is a list of {metric, value, period, source}; older files hold one string. A source reads "kind | url | summary". */
function endDemand(v: unknown): EndDemand {
  if (typeof v === "string") return v.trim() || null;
  if (!Array.isArray(v)) return null;
  const out: EndDemandItem[] = [];
  for (const x of v) {
    if (typeof x === "string") { if (x.trim()) out.push({ metric: x, value: "" }); continue; }
    if (!isObj(x)) continue;
    const src = str(x.source);
    out.push({ metric: str(x.metric) || str(x.name), value: str(x.value), period: str(x.period) || undefined, source: src.split("|")[0].trim() || undefined,
      url: src.match(/https?:\/\/[^\s|)]+/)?.[0] ?? null, note: str(x.note) || undefined });
  }
  return out.length ? out : null;
}

/** A short label; some chains store their whole title as "short", so fall back to a tidy version of the chain id. */
function shortName(short: string, id: string): string {
  if (short && short.length <= 32) return short;
  const t = id.replace(/[-_]+/g, " ");
  return t.charAt(0).toUpperCase() + t.slice(1);
}

const levelCounts = (v: unknown): Record<Confidence, number> => { const o = isObj(v) ? v : {}; return { filing: Number(o.filing) || 0, company: Number(o.company) || 0, unconfirmed: (Number(o.unconfirmed) || 0) + (Number(o.plausible) || 0) }; };
function cleanQuality(q: Json): ChainQuality {
  const o = isObj(q) ? q : {};
  return {
    makers: Number(o.makers) || 0, makers_by_level: levelCounts(o.makers_by_level), public_by_level: levelCounts(o.public_by_level), conflicts: Number(o.conflicts) || 0,
    researched_nodes_without_confirmed_maker: Number(o.researched_nodes_without_confirmed_maker) || 0,
    audit: arr<any>(o.audit).filter((r) => isObj(r) && Number(r.n) > 0).map((r) => ({ kind: str(r.kind), stratum: str(r.stratum), chain: str(r.chain), n: Number(r.n) || 0, correct: Number(r.correct) || 0, partly: Number(r.partly) || 0, wrong: Number(r.wrong) || 0, cannot_tell: Number(r.cannot_tell) || 0 })),
  };
}

/** The coverage reasons of listed makers with no SEC company, by maker name (sectors/<sector>/site/coverage.json, written by
 *  engine/discovery/identity_conflicts.py: {absent_note, absent: [names], unmatched: {name: note}}). */
function coverageByName(sector: string): (name: string) => string | null {
  const raw = readJson<Record<string, any>>(`sectors/${sector}/site/coverage.json`, {});
  const note = str(raw?.absent_note), absent = new Set(arr<string>(raw?.absent).filter((x) => typeof x === "string"));
  const un = raw && isObj(raw.unmatched) ? (raw.unmatched as Record<string, unknown>) : {};
  return (name: string) => (typeof un[name] === "string" ? (un[name] as string) : note && absent.has(name) ? note : null);
}

export function getChains(): ChainsData {
  let generated = "";
  const chains: Chain[] = [];
  const candidates: ChainCandidate[] = [];
  let connections: Connections = { links: [], pairs: [], companies: [] };
  for (const sector of listSectors()) {
    const raw = readJson<Record<string, any>>(`sectors/${sector}/site/chains.json`, {});
    if (!raw || !Array.isArray(raw.chains)) continue;
    const covOf = coverageByName(sector);
    if (str(raw.generated) > generated) generated = str(raw.generated);
    for (const c of raw.chains) {
      chains.push({
        chain: str(c.chain), short: shortName(str(c.short), str(c.chain)), title: str(c.title), sector: str(c.sector) || sector, updated: str(c.updated),
        end_demand: endDemand(c.end_demand),
        walkthrough: paras(c.walkthrough), bottlenecks: textList(c.bottlenecks), surprises: textList(c.surprises),
        makers: arr<any>(c.makers).map((m) => separateRelated<Maker>({ ...m, confidence: asConfidence(m.confidence), conflict: str(m.conflict) || null, spot_check: str(m.spot_check) || null,
          confidence_basis: str(m.confidence_basis) || null, confidence_url: str(m.confidence_url) || null, confidence_quote: str(m.confidence_quote) || null,
          cik: str(m.cik) || null, tickers: strs(m.tickers).map((t) => t.toUpperCase()), listings: strs(m.listings).filter((x) => x.includes(":")),
          parent_listing: str(m.parent_listing) || null, listing_status: listingStatus(m.listing_status), reporting_status: listingStatus(m.reporting_status),
          equity_reason: str(m.equity_reason) || null, equity_ticker: str(m.equity_ticker).toUpperCase() || null, security_types: securityTypes(m.securities),
          label: str(m.label) || null, sec_coverage: str(m.cik) ? null : covOf(str(m.name)) }) as Maker),
        quality: cleanQuality(c.quality),
        nodes: arr<any>(c.nodes).map((n) => ({
          id: str(n.id), name: str(n.name), level: Number(n.level) || 0, priority: n.priority ?? null, parents: arr<string>(n.parents), kind: n.kind ?? null,
          terminal: isTerminal(n.terminal), explain: n.explain ?? null, constraint: n.constraint ?? null, substitution: n.substitution ?? null,
          known_makers: arr<string>(n.known_makers), qualified_count: n.qualified_count ?? null,
          makers: typeof n.makers === "number" ? n.makers : arr(n.makers).length, makers_confirmed: Number(n.makers_confirmed) || 0, researched: !!n.researched,
          attrs: arr<any>(n.attrs).map((a) => ({ n: Number(a.n) || 0, label: str(a.label), items: arr<Item>(a.items).filter((it) => it && typeof it.text === "string" && it.text.trim()) }))
            .filter((a) => a.items.length > 0),
          children: arr<ChildRef>(n.children), unexplored: n.unexplored, links: arr<NodeLink>(n.links),
        })),
      });
    }
    candidates.push(...arr<ChainCandidate>(raw.candidates));
    if (raw.connections && typeof raw.connections === "object") {
      const k = raw.connections;
      connections = { links: arr(k.links).concat(connections.links), pairs: arr(k.pairs).concat(connections.pairs), companies: arr(k.companies).concat(connections.companies) } as Connections;
    }
  }
  // a part name that was withheld: the same node's name in the chain data, else the id made readable
  const nameOf = new Map<string, string>();
  for (const c of chains) for (const n of c.nodes) if (n.name && !isWithheld(n.name)) nameOf.set(`${c.chain}/${n.id}`, n.name);
  const partName = (chain: string, id: string, own?: string) => (own && !isWithheld(own) ? own : nameOf.get(`${chain}/${id}`) || humanizeId(id));
  for (const c of chains) for (const n of c.nodes) {
    n.name = partName(c.chain, n.id, n.name);
    n.children = n.children.map((k) => ({ ...k, name: partName(c.chain, k.id, k.name) }));
    n.links = n.links.map((l) => ({ ...l, name: partName(l.chain, l.node_id, l.name) }));
  }
  for (const l of connections.links) {
    l.a = { ...l.a, name: partName(l.a.chain, l.a.node_id, l.a.name) };
    l.b = { ...l.b, name: partName(l.b.chain, l.b.node_id, l.b.name) };
  }
  // fall back to per-node links when the aggregate block is missing
  if (!connections.links.length) {
    const seen = new Set<string>();
    for (const c of chains) for (const n of c.nodes) for (const l of n.links) {
      const key = [`${c.chain}/${n.id}`, `${l.chain}/${l.node_id}`].sort().join("|") + l.relation;
      if (seen.has(key)) continue;
      seen.add(key);
      connections.links.push({ a: { chain: c.chain, node_id: n.id, name: n.name }, b: { chain: l.chain, node_id: l.node_id, name: l.name }, relation: l.relation, explanation: l.explanation, class: l.class, source: l.source });
    }
  }
  if (!connections.pairs.length) {
    const m = new Map<string, number>();
    for (const l of connections.links) { const k = [l.a.chain, l.b.chain].sort().join("|"); m.set(k, (m.get(k) || 0) + 1); }
    connections.pairs = [...m].map(([k, count]) => { const [a, b] = k.split("|"); return { a, b, count }; });
  }
  return { generated, chains, candidates, connections };
}

export function getChain(id: string) { return getChains().chains.find((c) => c.chain === id); }

/* ---------- scores ---------- */
export type ScoreGroup = { earned?: number; assessed?: number; low?: number; high?: number; pct?: number | null; unknown?: string[] };
export type ScoreCompany = {
  ticker: string; name: string; cik?: string; scores: Record<string, ScoreGroup>; situation?: string; market_cap?: number | null; market_cap_date?: string;
  theme?: string; chains: string[]; user_rank?: number | null; public_float?: number | null;
};
export function getScores(): { generated: string; companies: ScoreCompany[] } {
  let generated = ""; const companies: ScoreCompany[] = [];
  for (const sector of listSectors()) {
    const raw = readJson<Record<string, any>>(`sectors/${sector}/site/scores.json`, {});
    if (str(raw.generated) > generated) generated = str(raw.generated);
    for (const c of arr<any>(raw.companies)) companies.push({ ...c, ticker: str(c.ticker), name: str(c.name), scores: c.scores || {}, chains: arr<string>(c.chains) });
  }
  return { generated, companies };
}

/* ---------- parts datasets ---------- */
/** Identity fields of a parts row (engine/discovery/parts.py, D1): with a CIK, tickers are only the US tickers SEC gives it; other
 *  listings are EXCHANGE:SYMBOL; a research row without a CIK holds research symbols in tickers, shown only through listings.
 *  Render with partsTickerText (lib/companies.ts), never tickers.join. */
export type PartsIdentity = { listings?: string[] | null; parent_listing?: string | null; former_tickers?: string[] | null; listing_status?: ListingStatus | null;
  reporting_status?: ListingStatus | null; equity_ticker?: string | null; equity_reason?: string | null;
  /** A research row with no CIK and a live home listing: the SEC ticker file's coverage reason (engine parts.add_row_identity). */
  sec_coverage?: string | null };
export type Supplier = PartsIdentity & {
  cik: string | null; name: string; tickers: string[]; exchange?: string | null; source: "edgar" | "research" | string; cue?: string | null; hits: number;
  doc_url?: string | null; form?: string | null; filed?: string | null; quote?: string | null; also_research_maker?: boolean;
  quote_ok?: boolean | null; phrase?: string | null;
  /** Research triage verdict (see engine/discovery/parts.py); null or missing means not checked yet. */
  triage?: string | null; triage_what?: string | null; triage_evidence?: { url: string; says?: string; class?: string } | null; triage_note?: string | null;
};
export type Buyer = PartsIdentity & { cik?: string | null; name: string; tickers: string[]; hits: number; doc_url?: string | null; quote?: string | null };
export type Part = { node_id: string; name: string; level: number; kind?: string | null; explain?: string | null; phrases: string[]; suppliers: Supplier[]; rejected: Supplier[]; buyers: Buyer[] };
export type PartsCompany = PartsIdentity & {
  key: string; cik: string | null; name: string; tickers: string[]; exchange?: string | null; source?: string; parts: string[]; hits: number; sic?: string | null; sic_desc?: string | null;
  revenue_usd: number | null; net_income_usd: number | null; public_float_usd: number | null; market_cap_usd: number | null; ev_usd: number | null; ev_revenue: number | null; pe: number | null;
  fiscal_end?: string | null; in_universe: boolean; new_to_engine: boolean; confirmed_parts: string[]; triage_counts: Record<string, number>;
};
export type PartsDataset = { chain: string; sector: string; title: string; generated: string; window: string[]; parts: Part[]; companies: PartsCompany[]; stats: Record<string, number> };

const num = (v: unknown): number | null => (typeof v === "number" && isFinite(v) ? v : null);
const cap = (v: unknown, n: number): string | null => { const t = typeof v === "string" ? v : ""; return t ? (t.length > n ? t.slice(0, n) : t) : null; };
/** A supplier row from disk with every free-text and triage field forced to a string (or null), so a stale or hand-edited file cannot break the page. */
function cleanSupplier(s: any): Supplier {
  const ev = s && s.triage_evidence && typeof s.triage_evidence === "object" ? s.triage_evidence : null;
  return {
    ...s, tickers: arr<string>(s.tickers), hits: Number(s.hits) || 0,
    quote: cap(s.quote, 2000), form: cap(s.form, 40), filed: cap(s.filed, 40), doc_url: typeof s.doc_url === "string" ? s.doc_url : null,
    triage: typeof s.triage === "string" ? s.triage : null, triage_what: cap(s.triage_what, 300), triage_note: cap(s.triage_note, 300),
    triage_evidence: ev && typeof ev.url === "string" ? { url: ev.url, says: cap(ev.says, 2000) || "", class: typeof ev.class === "string" ? ev.class : undefined } : null,
  };
}

export function getPartsDatasets(): PartsDataset[] {
  const out: PartsDataset[] = [];
  for (const sector of listSectors()) {
    const files = new Set<string>();
    for (const dir of [at("sectors", sector, "parts"), at("private", "sectors", sector, "parts")]) {
      try { fs.readdirSync(dir).filter((f) => f.endsWith(".json") && !f.endsWith(".triage.json")).forEach((f) => files.add(f)); } catch {}
    }
    for (const f of files) {
      const file = readJson<Record<string, any>>(`sectors/${sector}/parts/${f}`, {});
      if (!file || !Array.isArray(file.parts)) continue;
      const raw = expandPartsIdentity(file);
      const pc = isObj(raw.sec_coverage) ? raw.sec_coverage : {}, pAbsent = new Set(arr<string>(pc.absent)), pUn = isObj(pc.unmatched) ? pc.unmatched : {};
      const pcov = (s: any) => (s && s.source === "research" && !str(s.cik) ? (typeof pUn[str(s.name)] === "string" ? pUn[str(s.name)] : pAbsent.has(str(s.name)) ? str(pc.absent_note) || null : null) : null);
      out.push({
        chain: str(raw.chain) || f.replace(/\.json$/, ""), sector: str(raw.sector) || sector, title: str(raw.title), generated: str(raw.generated), window: arr<string>(raw.window),
        parts: arr<any>(raw.parts).map((p) => ({
          node_id: str(p.node_id), name: str(p.name), level: Number(p.level) || 0, kind: p.kind ?? null, explain: p.explain ?? null, phrases: arr<string>(p.phrases),
          suppliers: arr<any>(p.suppliers).filter((s) => s.cue !== "buy" && s.triage !== "unrelated").map((s) => ({ ...cleanSupplier(s), sec_coverage: pcov(s) })),
          rejected: [...arr<any>(p.rejected), ...arr<any>(p.suppliers).filter((s) => s.triage === "unrelated")].map(cleanSupplier),
          buyers: arr<any>(p.buyers).map((b) => ({ ...b, tickers: arr<string>(b.tickers), hits: Number(b.hits) || 0 })),
        })),
        companies: arr<any>(raw.companies).map((c) => ({
          ...c, key: str(c.key) || str(c.name), name: str(c.name), tickers: arr<string>(c.tickers), parts: arr<string>(c.parts), hits: Number(c.hits) || 0,
          sec_coverage: pcov(c),
          revenue_usd: num(c.revenue_usd), net_income_usd: num(c.net_income_usd), public_float_usd: num(c.public_float_usd), market_cap_usd: num(c.market_cap_usd),
          ev_usd: num(c.ev_usd), ev_revenue: num(c.ev_revenue), pe: num(c.pe), in_universe: !!c.in_universe, new_to_engine: !!c.new_to_engine,
          confirmed_parts: arr<string>(c.confirmed_parts), triage_counts: c.triage_counts && typeof c.triage_counts === "object" ? c.triage_counts : {},
        })),
        stats: raw.stats || {},
      });
    }
  }
  return out;
}

/* ---------- candidates ---------- */
export type Candidate = Record<string, any> & { id: string; name: string; ticker?: string; computed?: Record<string, any>; review?: { verdict?: string; problems?: string[] }; assessment?: { situation?: string; summary?: string } };
export function getCandidates(): { updated: string; candidates: Candidate[] } {
  const raw = readJson<Record<string, any>>("research/discovery/candidates.json", {});
  return { updated: str(raw.updated), candidates: arr<Candidate>(raw.candidates).filter((c) => c && c.id) };
}

/* ---------- backlog screen ---------- */
export type BacklogQuote = { kind: string; quote: string; url: string | null; date: string };
export type BacklogMeasure = { measure: string; scope: string; value: number | null; currency: string; as_of: string; url: string | null; quote: string; class: string };
export type BacklogPart = { chain: string; node_id: string; part: string; level: string };
/** An SEC identity status with the filing that shows it (engine/ingestion/sec/identity.py, verified). listing_status is the
 *  issuer's equity class only (scope "equity class"): exchange_listed / otc / delisted / pending / none / unresolved, with the
 *  equity ticker, former ticker and security type when known; reporting_status is SEC periodic reporting: reporting /
 *  reports_not_current / terminated / not_registered. A Form 15 sets only reporting_status, a Form 25 only listing_status. A
 *  row written before A2 has one D1 listing_status (listed / delisted / deregistered / withdrawn / not_listed); lib/companies.ts
 *  identityOf reads it as the fact it records. Other fields of the object (former_ticker, ticker, security_type, note,
 *  successor, latest_periodic, ...) are kept for lib/companies.ts. */
export type ListingStatus = { status: string; date: string; form: string; accession: string; url: string | null; [k: string]: unknown };
/** A research symbol SEC does not give the company's CIK (left out of tickers). */
export type TickerConflict = { symbol: string; exchange: string; sec_owner_cik: string; sec_owner_name: string; note: string };
export type BacklogCompany = {
  cik: string; name: string;
  /** US tickers SEC gives this CIK (primary first); listings are all known listings as "EXCHANGE:SYMBOL", non-US ones included. */
  tickers: string[]; listings: string[]; parent_listing: string; listing_status: ListingStatus | null; ticker_conflicts: TickerConflict[];
  /** Other exchanges the research names for the company with no symbol recorded there ("TSX" for Energy Fuels, whose TSX
   *  symbol differs from UUUU): engine/valuation/backlog.py merge_identity. */
  other_venues: string[];
  /** SEC periodic reporting (separate from the equity listing), the one symbol that may be priced (null when no verified
   *  equity line), why it is not an investable equity, and the eligibility codes (NOT_REPORTING, REPORTS_NOT_CURRENT,
   *  EQUITY_DELISTED, EQUITY_PENDING, EQUITY_UNRESOLVED, EQUITY_NOT_LISTED). */
  reporting_status: ListingStatus | null; equity_ticker: string | null; equity_reason: string | null; eligibility: string[];
  /** SEC's type for each ticker ({GOOGM: "preferred", METCI: "debt"}): only the equity line is shown bare. */
  security_types: Record<string, string>;
  /** Each ticker's own class listing ({GGB: "exchange_listed"}): per-class labels ("KYOCF (delisted)"). */
  security_listings: Record<string, string>;
  parts: BacklogPart[];
  screen: "pass" | "watch" | "fail"; screen_reasons: string[];
  /** Headline backlog: value in the company's currency, as of a date, with the filing sentence it came from. */
  backlog: { measure: string; scope: string; value: number | null; currency: string; as_of: string; url: string | null; quote: string } | null;
  trend: string; yoy_growth: number | null; yoy_basis: string;
  backlog_to_revenue: number | null; next12m_coverage: number | null; book_to_bill: { value: number; period: string; url: string | null } | null;
  revenue_ttm: number | null; revenue_ttm_end: string; revenue_growth_ttm: number | null; gross_margin_ttm: number | null; fcf_ttm: number | null; shares_yoy: number | null;
  /** Share change basis: cover-page shares outstanding at two dates 330 to 400 days apart, with the filing accessions. */
  shares_basis: string; shares_from: number | null; shares_from_date: string; shares_from_accn: string; shares_to: number | null; shares_to_date: string; shares_to_accn: string;
  shares_yoy_weighted_diluted: number | null; shares_weighted_diluted_basis: string;
  latest_filing: { form: string; filed: string; accession: string } | null;
  public_float: number | null; public_float_date: string; backlog_to_float: number | null;
  /** Licensed price-based fields: absent in the public file, present when the private/ twin is merged in. */
  market_cap: number | null; market_cap_date: string; market_cap_source: string; backlog_to_market_cap: number | null; licensed: string[];
  capacity_signals: BacklogQuote[]; risks: BacklogQuote[]; flags: string[];
  check_status: string; check_note: string; summary: string; measures: BacklogMeasure[]; guidance: BacklogQuote[];
};
export type BacklogData = { generated: string; note: string; criteria: Record<string, number | string>; counts: { pass: number; watch: number; fail: number }; companies: BacklogCompany[] };
const quotes = (v: unknown): BacklogQuote[] => arr<Record<string, unknown>>(v).filter(isObj).map((q) => ({ kind: str(q.kind), quote: str(q.quote), url: safeUrl(q.url), date: str(q.date) })).filter((q) => q.quote);
const strs = (v: unknown): string[] => arr<unknown>(v).filter((x): x is string => typeof x === "string" && !!x);
/** A listing or reporting status with its SEC evidence; null when absent or without a status. */
export function listingStatus(v: unknown): ListingStatus | null {
  if (!isObj(v) || !str(v.status)) return null;
  return { ...v, status: str(v.status), date: str(v.date), form: str(v.form), accession: str(v.accession), url: safeUrl(v.url) };
}
/** Eligibility codes a row carries ([{code, ...}] in backlog.json, ["CODE"] in deep-dives.json). */
const codes = (v: unknown): string[] => arr<unknown>(v).map((e) => (typeof e === "string" ? e : isObj(e) ? str(e.code) : "")).filter(Boolean);
/** The CIK without leading zeros, so "0000892553" and "892553" match. */
export const cikKey = (v: string) => v.replace(/^0+/, "");
/** The backlog screen (engine writes sectors/datacenter/site/backlog.json); null when it has not been built. Bad fields become null. */
export function getBacklog(): BacklogData | null {
  const raw = readJson<unknown>("sectors/datacenter/site/backlog.json", null);
  if (!isObj(raw) || !Array.isArray(raw.companies)) return null;
  const companies: BacklogCompany[] = [];
  for (const c of raw.companies) {
    if (!isObj(c) || !str(c.name)) continue;
    const b = isObj(c.backlog) ? c.backlog : null, bt = isObj(c.book_to_bill) && num(c.book_to_bill.value) != null ? c.book_to_bill : null;
    companies.push({
      cik: str(c.cik), name: str(c.name), tickers: strs(c.tickers), listings: strs(c.listings), parent_listing: str(c.parent_listing), other_venues: strs(c.other_venues),
      listing_status: listingStatus(c.listing_status), reporting_status: listingStatus(c.reporting_status),
      equity_ticker: str(c.equity_ticker) || null, equity_reason: str(c.equity_reason) || null, eligibility: codes(c.eligibility),
      security_types: securityTypes(c.securities), security_listings: securityListings(c.securities),
      ticker_conflicts: arr<Record<string, unknown>>(c.ticker_conflicts).filter((x) => isObj(x) && str(x.symbol)).map((x) => ({ symbol: str(x.symbol), exchange: str(x.exchange), sec_owner_cik: str(x.sec_owner_cik), sec_owner_name: str(x.sec_owner_name), note: str(x.note) })),
      parts: arr<Record<string, unknown>>(c.parts).filter((p) => isObj(p) && str(p.chain) && str(p.node_id)).map((p) => ({ chain: str(p.chain), node_id: str(p.node_id), part: str(p.part) || str(p.node_id), level: str(p.level) })),
      screen: c.screen === "pass" || c.screen === "watch" ? c.screen : "fail", screen_reasons: strs(c.screen_reasons),
      backlog: b ? { measure: str(b.measure), scope: str(b.scope), value: num(b.value), currency: str(b.currency), as_of: str(b.as_of), url: safeUrl(b.url), quote: str(b.quote) } : null,
      trend: str(c.trend), yoy_growth: num(c.yoy_growth), yoy_basis: str(c.yoy_basis),
      backlog_to_revenue: num(c.backlog_to_revenue), next12m_coverage: num(c.next12m_coverage),
      book_to_bill: bt ? { value: bt.value as number, period: str(bt.period), url: safeUrl(bt.url) } : null,
      revenue_ttm: num(c.revenue_ttm), revenue_ttm_end: str(c.revenue_ttm_end), revenue_growth_ttm: num(c.revenue_growth_ttm), gross_margin_ttm: num(c.gross_margin_ttm), fcf_ttm: num(c.fcf_ttm), shares_yoy: num(c.shares_yoy),
      shares_basis: str(c.shares_basis), shares_from: num(c.shares_from), shares_from_date: str(c.shares_from_date), shares_from_accn: str(c.shares_from_accn),
      shares_to: num(c.shares_to), shares_to_date: str(c.shares_to_date), shares_to_accn: str(c.shares_to_accn),
      shares_yoy_weighted_diluted: num(c.shares_yoy_weighted_diluted), shares_weighted_diluted_basis: str(c.shares_weighted_diluted_basis),
      latest_filing: isObj(c.latest_filing) && str(c.latest_filing.form) ? { form: str(c.latest_filing.form), filed: str(c.latest_filing.filed), accession: str(c.latest_filing.accession) } : null,
      public_float: num(c.public_float), public_float_date: str(c.public_float_date), backlog_to_float: num(c.backlog_to_float),
      market_cap: num(c.market_cap), market_cap_date: str(c.market_cap_date), market_cap_source: str(c.market_cap_source), backlog_to_market_cap: num(c.backlog_to_market_cap), licensed: strs(c.licensed),
      capacity_signals: quotes(c.capacity_signals), risks: quotes(c.risks), flags: strs(c.flags),
      check_status: str(c.check_status), check_note: str(c.check_note), summary: str(c.summary),
      measures: arr<Record<string, unknown>>(c.measures).filter(isObj).map((m) => ({ measure: str(m.measure), scope: str(m.scope), value: num(m.value), currency: str(m.currency), as_of: str(m.as_of), url: safeUrl(m.url), quote: str(m.quote), class: str(m.class) })),
      guidance: quotes(c.guidance),
    });
  }
  const cnt = { pass: 0, watch: 0, fail: 0 }; for (const c of companies) cnt[c.screen]++;
  return { generated: str(raw.generated), note: str(raw.note), criteria: isObj(raw.criteria) ? (raw.criteria as Record<string, number | string>) : {}, counts: cnt, companies };
}

/* ---------- backlog deep dives ---------- */
export type DDQuote = { kind: string; text: string; quote: string; url: string | null; date: string; cls: string };
export type DDValuation = {
  price: number | null; price_date: string; price_source: string; market_cap: number | null; market_cap_basis: string; ev: number | null;
  ev_to_sales: number | null; ev_to_ebitda: number | null; pe_ttm: number | null; pe_forward: number | null; pe_forward_source: string; backlog_to_market_cap: number | null;
  peers: string; sources: { url: string | null; title: string; date: string }[]; view: string; reasoning: string; final_view: string;
  review: { valuation_ok: boolean | null; valuation_issue: string; price: number | null; price_date: string; price_source: string; verdict_holds: string; corrected_view: string; corrections: DDCorrection[] };
};
export type DDCorrection = { field: string; was: string; should_be: string; url: string | null; quote: string };
export type DeepDive = {
  ticker: string; name: string; cik: string; date: string; parts: BacklogPart[]; screen: string; screen_flags: string[]; screen_reasons: string[];
  /** SEC identity (deepdive.py listing): the equity listing, SEC periodic reporting, the equity reason and eligibility codes; a
   *  company that is not an investable equity fails the screen. */
  listing_status: ListingStatus | null; reporting_status: ListingStatus | null; equity_reason: string | null; eligibility: string[];
  /** The share change from backlog.json (deepdive.py refresh: the one definition the dilution flag uses; calculated from SEC
   *  cover pages, with both counts' dates and accessions in shares_note). */
  shares_yoy: number | null; shares_note: string;
  backlog: { measure: string; scope: string; value: number | null; as_of: string; prior_value: number | null; prior_as_of: string; growth: number | null; growth_basis: string; url: string | null; quote: string; prior_url: string | null; prior_quote: string; matches_record: boolean | null; corrections: string; next12m_share: number | null; acquisition_effect: string };
  relevance: { relevance: string; summary: string; segment: string; segment_revenue_share: number | null; segment_backlog: number | null; evidence: DDQuote[] };
  capacity: { bottleneck_view: string; signals: DDQuote[] };
  fundamentals: { revenue_ttm: number | null; revenue_ttm_end: string; revenue_growth_ttm: number | null; gross_margin_ttm: number | null; operating_income_ttm: number | null; ebitda_ttm: number | null; net_income_ttm: number | null; fcf_ttm: number | null; cash: number | null; total_debt: number | null; balance_date: string; shares: number | null; shares_date: string; split_or_dilution_note: string; notes: string };
  risks: DDQuote[]; thesis: string; open_questions: string[];
  review: { status: string; backlog_ok: boolean | null; backlog_issue: string; relevance_ok: boolean | null; relevance_issue: string; fundamentals_ok: boolean | null; fundamentals_issue: string; corrections: DDCorrection[]; missed_risks: string[]; notes: string };
  /** Licensed: present only when the private/ copy exists. */
  valuation: DDValuation | null;
};
const bool = (v: unknown): boolean | null => (typeof v === "boolean" ? v : null);
const ddq = (v: unknown): DDQuote[] => arr<Record<string, unknown>>(v).filter(isObj).map((q) => ({ kind: str(q.kind), text: str(q.text), quote: str(q.quote), url: safeUrl(q.url), date: str(q.date), cls: str(q.class) }));
const corr = (v: unknown): DDCorrection[] => arr<Record<string, unknown>>(v).filter(isObj).map((c) => ({ field: str(c.field), was: str(c.was), should_be: str(c.should_be), url: safeUrl(c.url), quote: str(c.quote) }));
/** Deep dives on shortlisted backlog suppliers (engine/valuation/deepdive.py). The valuation block is merged in from private/ when present. */
export function getDeepDives(): { generated: string; note: string; companies: DeepDive[] } {
  const raw = readJson<unknown>("research/backlog/deep-dives.json", null);
  if (!isObj(raw)) return { generated: "", note: "", companies: [] };
  const out: DeepDive[] = [];
  for (const c of arr<Record<string, unknown>>(raw.companies)) {
    if (!isObj(c) || !str(c.ticker)) continue;
    const b = isObj(c.backlog_check) ? c.backlog_check : {}, r = isObj(c.part_relevance) ? c.part_relevance : {}, cp = isObj(c.capacity) ? c.capacity : {};
    const f = isObj(c.fundamentals) ? c.fundamentals : {}, rv = isObj(c.review) ? c.review : {}, v = isObj(c.valuation) ? c.valuation : null, vr = v && isObj(v.review) ? v.review : {};
    out.push({
      ticker: str(c.ticker), name: str(c.name) || str(c.ticker), cik: str(c.cik), date: str(c.date), screen: str(c.screen), screen_flags: strs(c.screen_flags),
      screen_reasons: strs(c.screen_reasons), listing_status: listingStatus(c.listing_status), reporting_status: listingStatus(c.reporting_status),
      equity_reason: str(c.equity_reason) || null, eligibility: codes(c.eligibility), shares_yoy: num(c.shares_yoy), shares_note: str(c.shares_note),
      parts: arr<Record<string, unknown>>(c.parts).filter((p) => isObj(p) && str(p.chain) && str(p.node_id)).map((p) => ({ chain: str(p.chain), node_id: str(p.node_id), part: str(p.part) || str(p.node_id), level: str(p.level) })),
      backlog: { measure: str(b.measure), scope: str(b.scope), value: num(b.value), as_of: str(b.as_of), prior_value: num(b.prior_value), prior_as_of: str(b.prior_as_of), growth: num(b.growth), growth_basis: str(b.growth_basis),
        url: safeUrl(b.url), quote: str(b.quote), prior_url: safeUrl(b.prior_url), prior_quote: str(b.prior_quote), matches_record: bool(b.matches_record), corrections: str(b.corrections), next12m_share: num(b.next12m_share), acquisition_effect: str(b.acquisition_effect) },
      relevance: { relevance: str(r.relevance) || "unclear", summary: str(r.summary), segment: str(r.segment), segment_revenue_share: num(r.segment_revenue_share), segment_backlog: num(r.segment_backlog), evidence: ddq(r.evidence) },
      capacity: { bottleneck_view: str(cp.bottleneck_view), signals: ddq(cp.signals) },
      fundamentals: { revenue_ttm: num(f.revenue_ttm), revenue_ttm_end: str(f.revenue_ttm_end), revenue_growth_ttm: num(f.revenue_growth_ttm), gross_margin_ttm: num(f.gross_margin_ttm), operating_income_ttm: num(f.operating_income_ttm),
        ebitda_ttm: num(f.ebitda_ttm), net_income_ttm: num(f.net_income_ttm), fcf_ttm: num(f.fcf_ttm), cash: num(f.cash), total_debt: num(f.total_debt), balance_date: str(f.balance_date), shares: num(f.shares), shares_date: str(f.shares_date),
        split_or_dilution_note: str(f.split_or_dilution_note), notes: str(f.notes) },
      risks: ddq(c.risks), thesis: str(c.thesis), open_questions: strs(c.open_questions),
      review: { status: str(rv.status) || "not_reviewed", backlog_ok: bool(rv.backlog_ok), backlog_issue: str(rv.backlog_issue), relevance_ok: bool(rv.relevance_ok), relevance_issue: str(rv.relevance_issue),
        fundamentals_ok: bool(rv.fundamentals_ok), fundamentals_issue: str(rv.fundamentals_issue), corrections: corr(rv.corrections), missed_risks: strs(rv.missed_risks), notes: str(rv.notes) },
      valuation: v ? { price: num(v.price), price_date: str(v.price_date), price_source: str(v.price_source), market_cap: num(v.market_cap), market_cap_basis: str(v.market_cap_basis), ev: num(v.ev),
        ev_to_sales: num(v.ev_to_sales), ev_to_ebitda: num(v.ev_to_ebitda), pe_ttm: num(v.pe_ttm), pe_forward: num(v.pe_forward), pe_forward_source: str(v.pe_forward_source), backlog_to_market_cap: num(v.backlog_to_market_cap),
        peers: str(v.peers), sources: arr<Record<string, unknown>>(v.sources).filter(isObj).map((s) => ({ url: safeUrl(s.url), title: str(s.title), date: str(s.date) })),
        view: str(v.view), reasoning: str(v.reasoning), final_view: str(v.final_view),
        review: { valuation_ok: bool(vr.valuation_ok), valuation_issue: str(vr.valuation_issue), price: num(vr.price), price_date: str(vr.price_date), price_source: str(vr.price_source), verdict_holds: str(vr.verdict_holds), corrected_view: str(vr.corrected_view), corrections: corr(vr.corrections) } } : null,
    });
  }
  return { generated: str(raw.generated), note: str(raw.note), companies: out };
}

/* ---------- are we late on the move? (private only) ---------- */
export type MNumber = { value: number | null; status: string; note: string; date: string };
export type Momentum = {
  ticker: string; name: string; call: string; confidence: string; first_call: string; check_call: string; one_line: string;
  price: MNumber; price_date_text: string; high_52w: MNumber; pct_from_high: MNumber; change_1y: MNumber; change_1y_basis: string; change_3y: number | null;
  since: MNumber & { event: string; price_before: number | null };
  vs_history: { label: string; text: string };
  valuation_now: string; valuation_history: string; consensus: string; backlog_vs_consensus: string; market_awareness: string; reasoning: string; data_problems: string;
  check: { status: string; reason: string; corrections: { field: string; old: string; new: string; why: string; source: string }[] };
  resolved: { field: string; value: string; sources: string; effect: string }[];
  sources: { url: string | null; date: string; says: string }[];
};
export type MomentumFile = { generated: string; as_of: string; question: string; overall: string; method: string; counts: Record<string, number>; calls: Record<string, string>; inconsistencies: { tickers: string; issue: string; fix: string }[]; companies: Momentum[] };
const mnum = (v: unknown): MNumber => { const o = isObj(v) ? v : {}; return { value: num(o.value), status: str(o.status) || "not_rechecked", note: str(o.note), date: str(o.date) }; };
/** The private "are we late on the move?" file (engine/valuation/momentum.py). Read only from private/: there is no public copy,
 *  because every price in it comes from a quote site. null when it is not on this machine. */
export function getMomentum(): MomentumFile | null {
  const raw = readOne(at("private", "research", "backlog", "momentum.json"));
  if (!isObj(raw)) return null;
  const companies: Momentum[] = [];
  for (const c of arr<Record<string, unknown>>(raw.companies)) {
    if (!isObj(c) || !str(c.ticker)) continue;
    const s = isObj(c.since) ? c.since : {}, h = isObj(c.vs_history) ? c.vs_history : {}, k = isObj(c.check) ? c.check : {};
    companies.push({
      ticker: str(c.ticker), name: str(c.name) || str(c.ticker), call: str(c.call) || "unclear", confidence: str(c.confidence) || "low",
      first_call: str(c.first_call), check_call: str(c.check_call), one_line: str(c.one_line),
      price: mnum(c.price), price_date_text: str(c.price_date_text), high_52w: mnum(c.high_52w), pct_from_high: mnum(c.pct_from_high),
      change_1y: mnum(c.change_1y), change_1y_basis: str(c.change_1y_basis), change_3y: num(c.change_3y),
      since: { ...mnum(s), event: str(s.event), price_before: num(s.price_before) },
      vs_history: { label: str(h.label), text: str(h.text) },
      valuation_now: str(c.valuation_now), valuation_history: str(c.valuation_history), consensus: str(c.consensus), backlog_vs_consensus: str(c.backlog_vs_consensus),
      market_awareness: str(c.market_awareness), reasoning: str(c.reasoning), data_problems: str(c.data_problems),
      check: { status: str(k.status), reason: str(k.reason), corrections: arr<Record<string, unknown>>(k.corrections).filter(isObj).map((x) => ({ field: str(x.field), old: str(x.old), new: str(x.new), why: str(x.why), source: str(x.source) })) },
      resolved: arr<Record<string, unknown>>(c.resolved).filter(isObj).map((x) => ({ field: str(x.field), value: str(x.value), sources: str(x.sources), effect: str(x.effect) })),
      sources: arr<Record<string, unknown>>(c.sources).filter(isObj).map((x) => ({ url: safeUrl(x.url), date: str(x.date), says: str(x.says) })),
    });
  }
  const counts: Record<string, number> = {};
  for (const c of companies) counts[c.call] = (counts[c.call] || 0) + 1;
  return { generated: str(raw.generated), as_of: str(raw.as_of), question: str(raw.question), overall: str(raw.overall), method: str(raw.method), counts,
    calls: isObj(raw.calls) ? Object.fromEntries(Object.entries(raw.calls).filter(([, v]) => typeof v === "string")) as Record<string, string> : {},
    inconsistencies: arr<Record<string, unknown>>(raw.inconsistencies).filter(isObj).map((x) => ({ tickers: str(x.tickers), issue: str(x.issue), fix: str(x.fix) })), companies };
}

/* ---------- helpers ---------- */
export function safeUrl(u: unknown): string | null {
  return typeof u === "string" && /^https?:\/\//i.test(u) ? u : null;
}
export function money(v: number | null | undefined): string {
  if (v == null || !isFinite(v)) return "n/a";
  const a = Math.abs(v), sg = v < 0 ? "-" : "";
  const fmt = (x: number, u: string) => `${sg}$${(x < 100 ? x.toFixed(1).replace(/\.0$/, "") : x.toFixed(0))}${u}`;
  if (a >= 1e12) return fmt(a / 1e12, "T");
  if (a >= 1e9) return fmt(a / 1e9, "B");
  if (a >= 1e6) return fmt(a / 1e6, "M");
  if (a >= 1e3) return fmt(a / 1e3, "K");
  return `${sg}$${a.toFixed(0)}`;
}
export function fx(v: number | null | undefined, d = 1, suffix = ""): string {
  return v == null || !isFinite(v) ? "n/a" : v.toFixed(d) + suffix;
}
export const RELATIONS: Record<string, string> = {
  same_product: "same product", shared_input: "shares an input", same_equipment: "uses the same equipment", same_maker: "same maker",
  derived_product: "derived product", competes_capacity: "competes for the same capacity", shared_capacity: "competes for the same capacity",
};
export const relationText = (r: string) => RELATIONS[r] || r.replace(/_/g, " ");
export function chainName(chains: Chain[], id: string) { return chains.find((c) => c.chain === id)?.short || id; }
/** Eight fixed chain colours live in globals.css as --chain-1 .. --chain-8 (light and dark variants). Known chains keep one slot for good;
 *  any other chain takes the next free slot in the order it appears, so adding chains never recolours the existing ones. */
export const CHAIN_SLOTS: Record<string, number> = {
  "ai-chips": 1, "aero-engines": 2, optical: 3, power: 4, "gas-turbines": 5, cooling: 6, "electrical-distribution": 7, "rare-earth-magnets": 8,
};
export const CHAIN_COLORS = [1, 2, 3, 4, 5, 6, 7, 8].map((n) => `var(--chain-${n})`);
export function chainSlot(chains: { chain: string }[], id: string): number {
  if (CHAIN_SLOTS[id]) return CHAIN_SLOTS[id];
  const present = new Set(chains.map((c) => c.chain));
  const reserved = new Set(Object.keys(CHAIN_SLOTS).map((k) => CHAIN_SLOTS[k]));
  const spare = [1, 2, 3, 4, 5, 6, 7, 8].filter((n) => !reserved.has(n));   // never used by a named chain: always safe
  const lent = Object.keys(CHAIN_SLOTS).filter((k) => !present.has(k)).map((k) => CHAIN_SLOTS[k]);   // slots of named chains not loaded
  const pool = [...spare, ...lent];
  const others = chains.map((c) => c.chain).filter((k) => !CHAIN_SLOTS[k]);
  return pool[Math.max(0, others.indexOf(id)) % pool.length];
}
export function chainColor(chains: { chain: string }[], id: string) { return `var(--chain-${chainSlot(chains, id)})`; }

/* ---------- market caps already known elsewhere on the site ---------- */
export type CapInfo = { cap: number; date?: string; note: string };
export const normName = (s: string) => s.toLowerCase().replace(/\([^)]*\)/g, " ").replace(/\b(inc|corp|corporation|plc|ltd|limited|co|company|holdings?|group|ag|sa|nv|the)\b/g, "").replace(/[^\p{L}\p{N}]/gu, "");
/** A maker's US equity ticker: the verified equity line SEC gives its CIK (maker.equity_ticker), else, for a row written
 *  before the A2 fields, SEC's primary ticker; undefined when the row's equity is unresolved, delisted, pending or not listed
 *  (never a preferred, debt or unknown-type line). Never parsed out of the listing text, which can name a parent ("...;
 *  parent Euronext Amsterdam:APAM") or a foreign listing whose symbol another US company owns. */
export const tickerOf = (m: { tickers?: string[] | null; equity_ticker?: string | null; equity_reason?: string | null; security_types?: Record<string, string> }) =>
  m.equity_ticker ? m.equity_ticker.toUpperCase() : m.equity_reason || Object.keys(m.security_types || {}).length ? undefined : m.tickers?.[0]?.toUpperCase() || undefined;
/** A key for the listed company a maker is: its CIK when SEC gives that CIK a ticker, else its first EXCHANGE:SYMBOL listing;
 *  "" when it has neither. Counts listed companies without merging two companies that share a bare symbol. */
export const listedKey = (m: { cik?: string | null; tickers?: string[] | null; listings?: string[] | null }) =>
  m.tickers?.length ? `cik:${cikKey(m.cik || m.tickers[0])}` : (m.listings?.[0] || "").toUpperCase();
/** Market caps the engine holds outside the parts file, by ticker and by company name: scores first, then chain makers, then candidates. */
export function getCapLookup(): { byTicker: Map<string, CapInfo>; byName: Map<string, CapInfo> } {
  const byTicker = new Map<string, CapInfo>(), byName = new Map<string, CapInfo>();
  const put = (names: string[], tickers: string[], info: CapInfo) => {
    for (const t of tickers) if (t && !byTicker.has(t)) byTicker.set(t, info);
    for (const n of names) if (normName(n) && !byName.has(normName(n))) byName.set(normName(n), info);
  };
  for (const c of getScores().companies) if (typeof c.market_cap === "number") put([c.name], [c.ticker.toUpperCase()], { cap: c.market_cap, date: c.market_cap_date, note: "from the engine's company scores" });
  for (const ch of getChains().chains) for (const m of ch.makers) if (typeof m.market_cap_usd === "number")
    put([m.name], m.tickers || [], { cap: m.market_cap_usd, date: m.market_cap_date || undefined, note: "from the chain research (not re-checked)" });
  for (const c of getCandidates().candidates) {
    const mc = c.market?.market_cap_usd;
    if (mc && typeof mc.value === "number") put([c.name], [String(c.ticker || "").toUpperCase()], { cap: mc.value, date: mc.date, note: `from candidate research, ${mc.class || "unclassified"}` });
  }
  return { byTicker, byName };
}
