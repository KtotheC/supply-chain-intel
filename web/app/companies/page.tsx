import { getChains, getScores, getPartsDatasets, money, confidenceLabel, confidenceRank } from "@/lib/data";
import DataTable from "@/components/DataTable";
import { flatQuery, tableView, type Col, type Row } from "@/lib/table";
import { Empty, PageHeader } from "@/components/ui";

export const dynamic = "force-dynamic";

type M = { key: string; name: string; tickers: Set<string>; chains: Set<string>; parts: Set<string>; best: number; cap: number | null; capDate?: string; sc: Record<string, number | null>; situation?: string; sources: Set<string> };
const norm = (s: string) => s.toLowerCase().replace(/\b(inc|corp|corporation|plc|ltd|limited|co|company|holdings?|group|ag|sa|nv|the)\b/g, "").replace(/[^a-z0-9]/g, "");

const CONF = ["filing", "company", "unconfirmed"] as const;

export default async function Companies({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) {
  const query = flatQuery(await searchParams);
  const { chains } = getChains(); const { companies: scored } = getScores(); const sets = getPartsDatasets();
  const cn = (id: string) => chains.find((c) => c.chain === id)?.short || id;
  const byTicker = new Map<string, M>(), byName = new Map<string, M>(); const all = new Set<M>();
  const get = (name: string, tickers: string[]): M => {
    let m = tickers.map((t) => byTicker.get(t)).find(Boolean) || byName.get(norm(name));
    if (!m) { m = { key: name, name, tickers: new Set(), chains: new Set(), parts: new Set(), best: 9, cap: null, sc: {}, sources: new Set() }; all.add(m); }
    tickers.forEach((t) => { m!.tickers.add(t); byTicker.set(t, m!); }); if (norm(name)) byName.set(norm(name), m);
    return m;
  };
  for (const c of scored) {
    const m = get(c.name, c.ticker ? [c.ticker.toUpperCase()] : []);
    m.sources.add("scores"); c.chains.forEach((x) => m.chains.add(x)); if (c.market_cap != null) { m.cap = c.market_cap; m.capDate = c.market_cap_date; }
    for (const g of ["business", "investment", "evidence"]) m.sc[g] = c.scores?.[g]?.pct ?? null; m.situation = c.situation;
  }
  for (const ch of chains) for (const mk of ch.makers) {
    const t = (mk.listing || "").match(/:\s*([A-Za-z0-9.\-]+)\s*$/)?.[1]?.toUpperCase();
    const m = get(mk.name, t ? [t] : []); m.sources.add("chain makers"); m.chains.add(ch.chain);
    if (mk.verdict !== "drop") m.best = Math.min(m.best, confidenceRank(mk.confidence));
    const nd = ch.nodes.find((n) => n.id === mk.node_id); if (nd) m.parts.add(nd.name);
    if (m.cap == null && mk.market_cap_usd != null) { m.cap = mk.market_cap_usd; m.capDate = mk.market_cap_date || undefined; }
  }
  for (const d of sets) {
    const nm = new Map(d.parts.map((p) => [p.node_id, p.name]));
    for (const c of d.companies) {
      const m = get(c.name, c.tickers.map((t) => t.toUpperCase())); m.sources.add("SEC filings"); m.chains.add(d.chain);
      c.parts.forEach((p) => m.parts.add(nm.get(p) || p)); if (m.cap == null && c.market_cap_usd != null) m.cap = c.market_cap_usd;
    }
  }
  const pct = (v: number | null | undefined): { v: number | null; t: string } => ({ v: v ?? null, t: v == null ? "" : `${Math.round(v)}%` });
  const rows: Row[] = [...all].map((m, i) => ({
    id: String(i),
    cells: { name: { v: m.name }, tickers: { v: [...m.tickers].join(", ") }, chains: { v: [...m.chains].map(cn).join(", ") },
      parts: { v: [...m.parts].join("; "), t: [...m.parts].slice(0, 3).join("; ") + (m.parts.size > 3 ? ` (+${m.parts.size - 3})` : "") },
      cap: { v: m.cap, t: m.cap != null ? money(m.cap) + (m.capDate ? ` (${m.capDate})` : "") : "" },
      conf: m.best < 9 ? { v: 3 - m.best, t: confidenceLabel(CONF[m.best]), badge: confidenceLabel(CONF[m.best]) } : { v: null, t: "" },
      business: pct(m.sc.business), investment: pct(m.sc.investment), evidence: pct(m.sc.evidence), situation: { v: m.situation || "" }, src: { v: [...m.sources].join(", ") } },
  }));
  const cols: Col[] = [{ key: "name", label: "Company", sticky: true }, { key: "tickers", label: "Ticker" }, { key: "chains", label: "Chains" }, { key: "parts", label: "Parts" }, { key: "cap", label: "Market cap", num: true },
    { key: "conf", label: "Best evidence", pill: true, hint: "The strongest backing for any claim that this company makes a part. Sort to put confirmed companies first." }, { key: "business", label: "Business", num: true, hint: "How strong the supply-chain position is" }, { key: "investment", label: "Investment", num: true, hint: "Valuation, profit growth, balance sheet" },
    { key: "evidence", label: "Evidence", num: true, hint: "How well the claims are sourced" }, { key: "situation", label: "Situation" }, { key: "src", label: "Seen in" }];
  return (
    <div><PageHeader title="All companies" lede="Every company the engine has met: scored companies, makers named in the chains, and suppliers found in SEC filings, merged by ticker (otherwise by name)." />
      {rows.length ? <DataTable view={tableView(rows, cols, query, { id: "companies", name: "companies", path: "/companies", searchKeys: ["name", "tickers", "chains", "parts", "situation"], defaultSort: "business" })} /> : <Empty>No company data found yet.</Empty>}</div>
  );
}
