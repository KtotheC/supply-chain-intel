import Link from "next/link";
import { getPartsDatasets, money, fx } from "@/lib/data";
import PartsExplorer from "@/components/PartsExplorer";
import type { Row } from "@/components/DataTable";
import { Empty, H1 } from "@/components/ui";
import { getChains } from "@/lib/data";

export const dynamic = "force-dynamic";

export default async function PartsPage({ searchParams }: { searchParams: Promise<{ chain?: string }> }) {
  const sp = await searchParams;
  const sets = getPartsDatasets();
  if (!sets.length) return (
    <div><H1 sub="Which companies the SEC filings say make or supply each part of a product.">Parts explorer</H1>
      <Empty><p>No parts dataset has been built yet. Build one for a product with:</p>
        <pre className="mt-2 overflow-x-auto rounded bg-slate-100 p-2 text-xs">python -m engine.discovery.parts build &lt;sector&gt; &lt;chain&gt;</pre>
        <p className="mt-2">For example <code>python -m engine.discovery.parts build datacenter optical</code>. Then refresh this page.</p></Empty></div>);
  const d = sets.find((s) => s.chain === sp.chain) || sets[0];
  const cn = Object.fromEntries(getChains().chains.map((c) => [c.chain, c.short]));
  const nameOf = new Map(d.parts.map((p) => [p.node_id, p.name]));
  const research = new Map<string, number>();
  for (const c of getChains().chains) if (c.chain === d.chain) for (const m of c.makers) research.set(m.node_id, (research.get(m.node_id) || 0) + 1);
  const partRows: Row[] = d.parts.map((p) => ({
    id: p.node_id,
    cells: { name: { v: p.name, href: `/chains/${d.chain}/${p.node_id}` }, level: { v: p.level },
      edgar: { v: p.suppliers.filter((s) => s.source === "edgar").length }, research: { v: research.get(p.node_id) ?? p.suppliers.filter((s) => s.source === "research" || s.also_research_maker).length } },
  }));
  const companyRows: Row[] = d.companies.map((c) => {
    const names = c.parts.map((id) => nameOf.get(id) || id);
    return {
      id: c.key, f: { ticker: c.tickers.length > 0, isNew: c.new_to_engine, cap: c.market_cap_usd },
      cells: {
        name: { v: c.name }, tickers: { v: c.tickers.join(", ") }, parts: { v: c.parts.length }, partNames: { v: names.join("; "), t: names.slice(0, 3).join("; ") + (names.length > 3 ? ` (+${names.length - 3})` : "") },
        hits: { v: c.hits }, rev: { v: c.revenue_usd, t: money(c.revenue_usd) }, ni: { v: c.net_income_usd, t: money(c.net_income_usd) },
        float: { v: c.public_float_usd, t: money(c.public_float_usd) }, cap: { v: c.market_cap_usd, t: money(c.market_cap_usd) },
        evrev: { v: c.ev_revenue, t: fx(c.ev_revenue, 1, "x") }, pe: { v: c.pe, t: fx(c.pe, 1) },
        status: { v: c.in_universe ? 2 : c.new_to_engine ? 0 : 1, t: c.in_universe ? "in universe" : c.new_to_engine ? "new" : "known" },
      },
    };
  });
  return (
    <div>
      <H1 sub="Which companies the SEC filings say make or supply each part of a product. This is where to look for value.">Parts explorer: {cn[d.chain] || d.chain}</H1>
      {sets.length > 1 && <div className="mb-4 flex flex-wrap gap-2 text-sm">{sets.map((s) => <Link key={s.sector + s.chain} href={`/parts?chain=${s.chain}`} className={`rounded border px-3 py-1 ${s.chain === d.chain ? "border-blue-500 bg-blue-50" : "border-slate-300 bg-white"}`}>{cn[s.chain] || s.chain}</Link>)}</div>}
      <p className="mb-4 text-sm text-slate-600">Built {d.generated || "date unknown"}{d.window.length === 2 && `, filings from ${d.window[0]} to ${d.window[1]}`}: {d.parts.length} parts, {d.companies.length} companies, {d.companies.filter((c) => c.tickers.length).length} with tickers. Refresh with <code>python -m engine.discovery.parts build {d.sector} {d.chain}</code>.</p>
      <PartsExplorer partRows={partRows} companyRows={companyRows} />
    </div>
  );
}
