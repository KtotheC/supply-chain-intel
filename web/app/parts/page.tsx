import Link from "next/link";
import { getPartsDatasets, getChains, getCapLookup, normName, money, fx, safeUrl } from "@/lib/data";
import type { Supplier } from "@/lib/data";
import PartsExplorer from "@/components/PartsExplorer";
import type { Row } from "@/components/DataTable";
import { Empty, H1 } from "@/components/ui";

export const dynamic = "force-dynamic";

/** Wording that shows a filing mentions the part without the company selling it to others. */
const WEAK = /internal use|captive|in-house|own use|minimal sales|not (?:sell|offer)|exploring|looking at|considering|mitigation|evaluat/i;

export default async function PartsPage({ searchParams }: { searchParams: Promise<{ chain?: string }> }) {
  const sp = await searchParams;
  const sets = getPartsDatasets();
  const { chains } = getChains();
  const cn = Object.fromEntries(chains.map((c) => [c.chain, c.short]));
  if (!sets.length) return (
    <div><H1 sub="Which companies the SEC filings say make or supply each part of a product.">Parts explorer</H1>
      <Empty><p>No parts dataset has been built yet. Build one for a product with:</p>
        <pre className="mt-2 overflow-x-auto rounded bg-slate-100 p-2 text-xs">python -m engine.discovery.parts build &lt;sector&gt; &lt;chain&gt;</pre>
        <p className="mt-2">For example <code>python -m engine.discovery.parts build datacenter optical</code>. Then refresh this page.</p></Empty></div>);
  const asked = sp.chain && sets.find((s) => s.chain === sp.chain);
  const d = asked || sets[0];
  const missing = chains.filter((c) => !sets.some((s) => s.chain === c.chain));
  const lookup = getCapLookup();
  const nameOf = new Map(d.parts.map((p) => [p.node_id, p.name]));
  const research = new Map<string, number>();
  for (const c of chains) if (c.chain === d.chain) for (const m of c.makers) research.set(m.node_id, (research.get(m.node_id) || 0) + 1);
  const partRows: Row[] = d.parts.map((p) => ({
    id: p.node_id,
    cells: { name: { v: p.name, href: `/chains/${d.chain}/${p.node_id}` }, level: { v: p.level },
      edgar: { v: p.suppliers.filter((s) => s.source === "edgar").length }, research: { v: research.get(p.node_id) ?? p.suppliers.filter((s) => s.source === "research" || s.also_research_maker).length } },
  }));
  const allSup: Supplier[] = d.parts.flatMap((p) => p.suppliers);
  let capsKnown = 0;
  const companyRows: Row[] = d.companies.map((c) => {
    const names = c.parts.map((id) => nameOf.get(id) || id);
    const tk = c.tickers.map((t) => t.toUpperCase());
    const mine = allSup.filter((s) => (c.cik && s.cik === c.cik) || (s.tickers.length > 0 && s.tickers.some((t) => tk.includes(t.toUpperCase()))) || normName(s.name) === normName(c.name));
    const best = [...mine].sort((a, b) => Number(b.source === "edgar") - Number(a.source === "edgar") || b.hits - a.hits)[0];
    const edgar = !!best && best.source === "edgar";
    const known = c.market_cap_usd != null ? { cap: c.market_cap_usd, date: undefined as string | undefined, note: "from the parts file" }
      : tk.map((t) => lookup.byTicker.get(t)).find(Boolean) || lookup.byName.get(normName(c.name));
    const cap = known?.cap ?? null;
    if (cap != null) capsKnown++;
    const weak = best?.quote && WEAK.test(best.quote);
    const filing = safeUrl(best?.doc_url) || undefined;
    const noCap = "Not loaded. Prices from our data provider are left out of the public files; the number appears on a machine with the private price files.";
    return {
      id: c.key, f: { ticker: c.tickers.length > 0, isNew: c.new_to_engine, cap, edgar },
      cells: {
        name: { v: c.name }, tickers: { v: c.tickers.join(", ") },
        cap: cap != null ? { v: cap, t: money(cap) + (known?.date ? ` (${known.date})` : ""), title: known?.note } : { v: null, t: "not loaded", title: noCap },
        evrev: c.ev_revenue != null ? { v: c.ev_revenue, t: fx(c.ev_revenue, 1, "x") } : { v: null, t: "not loaded", title: noCap },
        pe: c.pe != null ? { v: c.pe, t: fx(c.pe, 1) } : { v: null, t: "n/a", title: "Needs a market cap and positive profit" },
        rev: { v: c.revenue_usd, t: money(c.revenue_usd) }, ni: { v: c.net_income_usd, t: money(c.net_income_usd) }, float: { v: c.public_float_usd, t: money(c.public_float_usd) },
        src: { v: edgar ? 1 : 0, t: edgar ? `SEC filing${best.form ? ` (${best.form}${best.filed ? ", " + best.filed : ""})` : ""}` : "our research only", href: edgar ? filing : undefined,
          flag: weak ? "weak match" : undefined, sub: best?.quote ? `"${best.quote.slice(0, 220)}${best.quote.length > 220 ? "..." : ""}"` : undefined,
          title: edgar ? undefined : "No SEC filing ties this company to the part. The claim comes from our own research (news, company sites)." },
        hits: { v: c.hits }, parts: { v: c.parts.length },
        status: { v: c.in_universe ? 2 : c.new_to_engine ? 0 : 1, t: c.in_universe ? "already scored" : c.new_to_engine ? "new to us" : "already researched" },
        partNames: { v: names.join("; "), t: names.slice(0, 2).join("; ") + (names.length > 2 ? ` (+${names.length - 2})` : "") },
      },
    };
  });
  return (
    <div>
      <H1 sub="Which companies the SEC filings say make or supply each part of a product, and what each is worth. This is where to look for value.">
        Parts explorer: <Link className="lnk" href={`/chains/${d.chain}`}>{cn[d.chain] || d.chain}</Link></H1>
      {sp.chain && !asked && (
        <p className="mb-4 rounded border border-amber-200 bg-amber-50 p-2 text-sm text-amber-900">There is no parts data for &quot;{sp.chain}&quot; yet, so this shows {cn[d.chain] || d.chain} instead. Build it with <code>python -m engine.discovery.parts build {chains.find((c) => c.chain === sp.chain)?.sector || "&lt;sector&gt;"} {sp.chain}</code>.</p>)}
      {sets.length > 1 && <div className="mb-4 flex flex-wrap gap-2 text-sm">{sets.map((s) => <Link key={s.sector + s.chain} href={`/parts?chain=${s.chain}`} className={`rounded border px-3 py-1 ${s.chain === d.chain ? "border-blue-500 bg-blue-50" : "border-slate-300 bg-white"}`}>{cn[s.chain] || s.chain}</Link>)}</div>}
      {missing.length > 0 && <p className="mb-3 text-sm text-slate-600">Chains without parts data yet: {missing.map((c) => c.short).join(", ")}.</p>}
      <p className="mb-4 text-sm text-slate-600">Built {d.generated || "date unknown"}{d.window.length === 2 && `, filings from ${d.window[0]} to ${d.window[1]}`}: {d.parts.length} parts, {d.companies.length} companies, {d.companies.filter((c) => c.tickers.length).length} with tickers. Refresh with <code>python -m engine.discovery.parts build {d.sector} {d.chain}</code>.</p>
      <PartsExplorer partRows={partRows} companyRows={companyRows} capsKnown={capsKnown} />
    </div>
  );
}
