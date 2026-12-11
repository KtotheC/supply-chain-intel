import fs from "node:fs";
import path from "node:path";

/* Typed, forgiving data access. Every reader returns an empty value when a file or field is missing. */

export const ROOT = path.resolve(process.cwd(), "..");

/** Read JSON; prefers the git-ignored private/ twin (full licensed values) when it is not older than the public file. */
export function readJson<T>(rel: string, fallback: T): T {
  const pub = path.join(ROOT, rel);
  const priv = path.join(ROOT, "private", rel);
  let use = pub;
  try {
    if (fs.existsSync(priv)) {
      if (!fs.existsSync(pub) || fs.statSync(priv).mtimeMs >= fs.statSync(pub).mtimeMs) use = priv;
    }
  } catch {}
  try {
    return JSON.parse(fs.readFileSync(use, "utf8")) as T;
  } catch {
    return fallback;
  }
}

function listSectors(): string[] {
  try {
    return fs.readdirSync(path.join(ROOT, "sectors"), { withFileTypes: true }).filter((d) => d.isDirectory() && !d.name.startsWith("__")).map((d) => d.name);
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
  makers: number; researched: boolean; attrs: Attr[]; children: ChildRef[]; unexplored?: unknown; links: NodeLink[];
};
export type Maker = {
  node_id: string; name: string; country?: string | null; listing?: string | null; status?: string | null; market_cap_usd?: number | null;
  market_cap_date?: string | null; verified?: number | null; verdict?: string | null; makes?: string | null; url?: string | null; agreements?: string | null;
};
export type Chain = {
  chain: string; short: string; title: string; sector: string; updated?: string; end_demand?: string | null;
  walkthrough: string[]; bottlenecks: string[]; surprises: string[]; nodes: ChainNode[]; makers: Maker[];
};
export type ChainCandidate = Record<string, unknown> & { id: string; name: string; listing?: string; chain?: string; node_ids?: string[]; market_cap_usd?: number | null };
export type Connections = {
  links: { a: { chain: string; node_id: string; name: string }; b: { chain: string; node_id: string; name: string }; relation: string; explanation?: string; class?: string; source?: string }[];
  pairs: { a: string; b: string; count: number }[];
  companies: { name: string; listing?: string; chains: { chain: string; node_ids: string[]; nodes?: string[] }[] }[];
};
export type ChainsData = { generated: string; chains: Chain[]; candidates: ChainCandidate[]; connections: Connections };

const str = (v: unknown): string => (typeof v === "string" ? v : "");
const arr = <T = unknown>(v: unknown): T[] => (Array.isArray(v) ? (v as T[]) : []);
const textList = (v: unknown): string[] =>
  arr<unknown>(v).map((x) => (typeof x === "string" ? x : x && typeof x === "object" ? str((x as Record<string, unknown>).text) || str((x as Record<string, unknown>).title) : "")).filter(Boolean);
const paras = (v: unknown): string[] => (typeof v === "string" ? v.split(/\n{2,}/).map((s) => s.trim()).filter(Boolean) : textList(v));

/** A short label; some chains store their whole title as "short", so fall back to a tidy version of the chain id. */
function shortName(short: string, id: string): string {
  if (short && short.length <= 32) return short;
  const t = id.replace(/[-_]+/g, " ");
  return t.charAt(0).toUpperCase() + t.slice(1);
}

export function getChains(): ChainsData {
  let generated = "";
  const chains: Chain[] = [];
  const candidates: ChainCandidate[] = [];
  let connections: Connections = { links: [], pairs: [], companies: [] };
  for (const sector of listSectors()) {
    const raw = readJson<Record<string, any>>(`sectors/${sector}/site/chains.json`, {});
    if (!raw || !Array.isArray(raw.chains)) continue;
    if (str(raw.generated) > generated) generated = str(raw.generated);
    for (const c of raw.chains) {
      chains.push({
        chain: str(c.chain), short: shortName(str(c.short), str(c.chain)), title: str(c.title), sector: str(c.sector) || sector, updated: str(c.updated),
        end_demand: typeof c.end_demand === "string" ? c.end_demand : c.end_demand ? JSON.stringify(c.end_demand) : null,
        walkthrough: paras(c.walkthrough), bottlenecks: textList(c.bottlenecks), surprises: textList(c.surprises),
        makers: arr<Maker>(c.makers),
        nodes: arr<any>(c.nodes).map((n) => ({
          id: str(n.id), name: str(n.name), level: Number(n.level) || 0, priority: n.priority ?? null, parents: arr<string>(n.parents), kind: n.kind ?? null,
          terminal: n.terminal ?? null, explain: n.explain ?? null, constraint: n.constraint ?? null, substitution: n.substitution ?? null,
          known_makers: arr<string>(n.known_makers), qualified_count: n.qualified_count ?? null,
          makers: typeof n.makers === "number" ? n.makers : arr(n.makers).length, researched: !!n.researched,
          attrs: arr<any>(n.attrs).map((a) => ({ n: Number(a.n) || 0, label: str(a.label), items: arr<Item>(a.items) })),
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
  ticker: string; name: string; scores: Record<string, ScoreGroup>; situation?: string; market_cap?: number | null; market_cap_date?: string;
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
export type Supplier = {
  cik: string | null; name: string; tickers: string[]; exchange?: string | null; source: "edgar" | "research" | string; cue?: string | null; hits: number;
  doc_url?: string | null; form?: string | null; filed?: string | null; quote?: string | null; also_research_maker?: boolean;
};
export type Buyer = { cik?: string | null; name: string; tickers: string[]; hits: number; doc_url?: string | null; quote?: string | null };
export type Part = { node_id: string; name: string; level: number; kind?: string | null; explain?: string | null; phrases: string[]; suppliers: Supplier[]; buyers: Buyer[] };
export type PartsCompany = {
  key: string; cik: string | null; name: string; tickers: string[]; exchange?: string | null; source?: string; parts: string[]; hits: number; sic?: string | null; sic_desc?: string | null;
  revenue_usd: number | null; net_income_usd: number | null; public_float_usd: number | null; market_cap_usd: number | null; ev_usd: number | null; ev_revenue: number | null; pe: number | null;
  fiscal_end?: string | null; in_universe: boolean; new_to_engine: boolean;
};
export type PartsDataset = { chain: string; sector: string; title: string; generated: string; window: string[]; parts: Part[]; companies: PartsCompany[]; stats: Record<string, number> };

const num = (v: unknown): number | null => (typeof v === "number" && isFinite(v) ? v : null);

export function getPartsDatasets(): PartsDataset[] {
  const out: PartsDataset[] = [];
  for (const sector of listSectors()) {
    const dir = path.join(ROOT, "sectors", sector, "parts");
    let files: string[] = [];
    try { files = fs.readdirSync(dir).filter((f) => f.endsWith(".json")); } catch { continue; }
    for (const f of files) {
      const raw = readJson<Record<string, any>>(`sectors/${sector}/parts/${f}`, {});
      if (!raw || !Array.isArray(raw.parts)) continue;
      out.push({
        chain: str(raw.chain) || f.replace(/\.json$/, ""), sector: str(raw.sector) || sector, title: str(raw.title), generated: str(raw.generated), window: arr<string>(raw.window),
        parts: arr<any>(raw.parts).map((p) => ({
          node_id: str(p.node_id), name: str(p.name), level: Number(p.level) || 0, kind: p.kind ?? null, explain: p.explain ?? null, phrases: arr<string>(p.phrases),
          suppliers: arr<any>(p.suppliers).filter((s) => s.cue !== "buy").map((s) => ({ ...s, tickers: arr<string>(s.tickers), hits: Number(s.hits) || 0 })),
          buyers: arr<any>(p.buyers).map((b) => ({ ...b, tickers: arr<string>(b.tickers), hits: Number(b.hits) || 0 })),
        })),
        companies: arr<any>(raw.companies).map((c) => ({
          ...c, key: str(c.key) || str(c.name), name: str(c.name), tickers: arr<string>(c.tickers), parts: arr<string>(c.parts), hits: Number(c.hits) || 0,
          revenue_usd: num(c.revenue_usd), net_income_usd: num(c.net_income_usd), public_float_usd: num(c.public_float_usd), market_cap_usd: num(c.market_cap_usd),
          ev_usd: num(c.ev_usd), ev_revenue: num(c.ev_revenue), pe: num(c.pe), in_universe: !!c.in_universe, new_to_engine: !!c.new_to_engine,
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

/* ---------- helpers ---------- */
export function safeUrl(u: unknown): string | null {
  return typeof u === "string" && /^https?:\/\//i.test(u) ? u : null;
}
export function money(v: number | null | undefined): string {
  if (v == null || !isFinite(v)) return "n/a";
  const a = Math.abs(v), s = v < 0 ? "-" : "";
  if (a >= 1e12) return `${s}$${(a / 1e12).toFixed(2)}T`;
  if (a >= 1e9) return `${s}$${(a / 1e9).toFixed(2)}B`;
  if (a >= 1e6) return `${s}$${(a / 1e6).toFixed(1)}M`;
  if (a >= 1e3) return `${s}$${(a / 1e3).toFixed(0)}K`;
  return `${s}$${a.toFixed(0)}`;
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
export const CHAIN_COLORS = ["#2563eb", "#dc2626", "#059669", "#d97706", "#7c3aed", "#0891b2", "#db2777", "#65a30d"];
export function chainColor(chains: Chain[], id: string) {
  const i = chains.findIndex((c) => c.chain === id);
  return CHAIN_COLORS[(i < 0 ? 0 : i) % CHAIN_COLORS.length];
}
