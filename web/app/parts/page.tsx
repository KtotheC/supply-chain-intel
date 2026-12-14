import Link from "next/link";
import { getPartsDatasets, getChains, getCapLookup, normName, money, fx, safeUrl, chainColor } from "@/lib/data";
import type { Supplier } from "@/lib/data";
import { partsHasListing, partsTickerText } from "@/lib/companies";
import PartsExplorer from "@/components/PartsExplorer";
import { flatQuery, type Row } from "@/lib/table";
import { Callout, Empty, PageHeader, PillTabs, StatGrid, StatTile } from "@/components/ui";

export const dynamic = "force-dynamic";

/** Wording that shows a filing mentions the part without the company selling it to others. */
/** What each research verdict means, as plain words. Neutral badges: the evidence-class colours are not reused. */
const VERDICT_LABEL: Record<string, string> = { maker: "Makes it", supplies_input: "Supplies inputs or tools", buyer: "Buys it", mention: "Only mentions it", unclear: "Unclear" };
const verdictLabel = (v?: string | null) => (v ? VERDICT_LABEL[v] || "Unclear" : "Not checked yet");
const CONFIRMED = new Set(["maker", "supplies_input"]);
const WEAK = /internal use|captive|in-house|own use|minimal sales|not (?:sell|offer)|exploring|looking at|considering|mitigation|evaluat/i;

export default async function PartsPage({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) {
  const query = flatQuery(await searchParams);
  const sp = { chain: query.chain };
  const sets = getPartsDatasets();
  const { chains } = getChains();
  const cn = Object.fromEntries(chains.map((c) => [c.chain, c.short]));
  if (!sets.length) return (
    <div><PageHeader title="Parts explorer" lede="Which companies the SEC filings say make or supply each part of a product." />
      <Empty><p>No parts dataset has been built yet. Build one for a product with:</p>
        <pre className="scroll-x mt-2 overflow-x-auto rounded-lg border border-line bg-surface-2 p-3 text-sm">python -m engine.discovery.parts build &lt;sector&gt; &lt;chain&gt;</pre>
        <p className="mt-2">For example <code>python -m engine.discovery.parts build datacenter optical</code>. Then refresh this page.</p></Empty></div>);
  const asked = sp.chain && sets.find((s) => s.chain === sp.chain);
  const d = asked || sets.find((x) => x.chain === "ai-chips") || sets[0];   // the AI chips dataset is the starting point when it exists
  const lookup = getCapLookup();
  const nameOf = new Map(d.parts.map((p) => [p.node_id, p.name]));
  const research = new Map<string, number>();
  for (const c of chains) if (c.chain === d.chain) for (const m of c.makers) research.set(m.node_id, (research.get(m.node_id) || 0) + 1);
  // a part links to its node page only when the chain map has that node (a parts-dataset part the map no longer has has no page)
  const onMap = new Set(chains.filter((c) => c.chain === d.chain).flatMap((c) => c.nodes.map((n) => n.id)));
  const partRows: Row[] = d.parts.map((p) => ({
    id: p.node_id,
    cells: { name: { v: p.name, href: onMap.has(p.node_id) ? `/chains/${d.chain}/${p.node_id}` : undefined }, level: { v: p.level },
      edgar: { v: p.suppliers.filter((s) => s.source === "edgar").length }, research: { v: research.get(p.node_id) ?? p.suppliers.filter((s) => s.source === "research" || s.also_research_maker).length } },
  }));
  const allSup: (Supplier & { node_id: string; i: number })[] = d.parts.flatMap((p) => p.suppliers.map((s) => ({ ...s, node_id: p.node_id }))).map((s, i) => ({ ...s, i }));
  // Suppliers indexed by CIK, ticker and name, so each company finds its rows without scanning every supplier (same matches, same order).
  const idx = { cik: new Map<string, typeof allSup>(), tk: new Map<string, typeof allSup>(), nm: new Map<string, typeof allSup>() };
  const put = (m: Map<string, typeof allSup>, k: string, s: (typeof allSup)[number]) => { const a = m.get(k); if (a) a.push(s); else m.set(k, [s]); };
  for (const s of allSup) { if (s.cik) { put(idx.cik, s.cik, s); for (const t of s.tickers) put(idx.tk, t.toUpperCase(), s); } put(idx.nm, normName(s.name), s); }
  let capsKnown = 0;
  const companyRows: Row[] = d.companies.map((c) => {
    const names = c.parts.map((id) => nameOf.get(id) || id);
    // a row with a CIK carries only the US tickers SEC gives that CIK; any other listing, and a research row's symbols, are
    // written EXCHANGE:SYMBOL and never matched as a bare ticker (Air Liquide's Euronext Paris AI is not C3.ai's AI). A company
    // that is not an investable equity says so, SEC reporting and the equity listing side by side, each with its filing
    // ("reporting: terminated <date> (15-12G ...); equity: delisted <date> (25-NSE ...)"; lib/companies.ts identityText).
    const tk = c.cik ? c.tickers.map((t) => t.toUpperCase()) : [];
    const shown = partsTickerText(c);
    const mine = [...new Set([...(c.cik ? idx.cik.get(c.cik) || [] : []), ...tk.flatMap((t) => idx.tk.get(t) || []), ...(idx.nm.get(normName(c.name)) || [])])].sort((a, b) => a.i - b.i);
    const rank = (s: Supplier) => Number(CONFIRMED.has(s.triage || "")) * 2 + Number(s.source === "edgar");
    const best = [...mine].sort((a, b) => rank(b) - rank(a) || b.hits - a.hits)[0];
    const edgar = !!best && best.source === "edgar";
    const known = c.market_cap_usd != null ? { cap: c.market_cap_usd, date: undefined as string | undefined, note: "from the parts file" }
      : tk.map((t) => lookup.byTicker.get(t)).find(Boolean) || lookup.byName.get(normName(c.name));
    const cap = known?.cap ?? null;
    if (cap != null) capsKnown++;
    const verdict = best?.triage || null;
    const weak = !verdict && edgar && ((best?.quote && WEAK.test(best.quote)) || best?.quote_ok === false);
    const ev = best?.triage_evidence;
    const evUrl = safeUrl(ev?.url) || undefined;
    const confirmed = c.confirmed_parts.map((id) => nameOf.get(id) || id);
    const filing = safeUrl(best?.doc_url) || undefined;
    const noCap = "Not loaded. Prices from our data provider are left out of the public files; the number appears on a machine with the private price files.";
    return {
      id: c.key, f: { ticker: partsHasListing(c), isNew: c.new_to_engine, cap, edgar, confirmed: confirmed.length > 0 },
      cells: {
        name: { v: c.name, what: best?.triage_what || undefined, says: typeof ev?.says === "string" && ev.says ? ev.says.slice(0, 240) : undefined, saysHref: evUrl }, tickers: { v: shown },
        cap: cap != null ? { v: cap, t: money(cap) + (known?.date ? ` (${known.date})` : ""), title: known?.note } : { v: null, t: "not loaded", title: noCap },
        evrev: c.ev_revenue != null ? { v: c.ev_revenue, t: fx(c.ev_revenue, 1, "x") } : { v: null, t: "not loaded", title: noCap },
        pe: c.pe != null ? { v: c.pe, t: fx(c.pe, 1) } : { v: null, t: "n/a", title: "Needs a market cap and positive profit" },
        rev: { v: c.revenue_usd, t: money(c.revenue_usd) }, ni: { v: c.net_income_usd, t: money(c.net_income_usd) }, float: { v: c.public_float_usd, t: money(c.public_float_usd) },
        src: { v: edgar ? 1 : 0, t: edgar ? `SEC filing${best.form ? ` (${best.form}${best.filed ? ", " + best.filed : ""})` : ""}` : "our research only", href: edgar ? filing : undefined,
          flag: weak ? "weak match" : undefined,
          badge: edgar || verdict ? verdictLabel(verdict) : undefined, badgeTitle: verdict ? `Research check of the filing for ${nameOf.get(best.node_id) || "this part"}` : "No research check of this filing yet", sub: best?.quote ? `"${best.quote.slice(0, 220)}${best.quote.length > 220 ? "..." : ""}"` : undefined,
          title: edgar ? undefined : "No SEC filing ties this company to the part. The claim comes from our own research (news, company sites)." },
        hits: { v: c.hits }, parts: { v: c.parts.length },
        confirmed: { v: confirmed.length, title: confirmed.join("; ") || "No part confirmed yet" },
        status: { v: c.in_universe ? 2 : c.new_to_engine ? 0 : 1, t: c.in_universe ? "already scored" : c.new_to_engine ? "new to us" : "already researched" },
        partNames: { v: names.join("; "), t: names.slice(0, 2).join("; ") + (names.length > 2 ? ` (+${names.length - 2})` : "") },
      },
    };
  });
  const rejected = d.parts.flatMap((p) => p.rejected.map((r) => ({ name: r.name, part: p.name, note: r.triage_note || r.triage_what || "" })));
  const withTk = d.companies.filter(partsHasListing).length;
  const edgarNamed = companyRows.filter((r) => r.f?.edgar).length;
  return (
    <div>
      <PageHeader title={<>Parts explorer: {cn[d.chain] || d.chain}</>} lede="Which companies the SEC filings say make or supply each part of a product, and what each is worth. This is where to look for value.">
        <div className="mb-2 text-base font-semibold text-ink" id="pick">Choose a product</div>
        <PillTabs label="Product" items={chains.map((x) => ({ label: x.short, href: `/parts?chain=${x.chain}`, active: x.chain === d.chain, color: chainColor(chains, x.chain), disabled: !sets.some((st) => st.chain === x.chain), note: "No parts data built for this product yet" }))} />
        <p className="mt-4"><Link className="lnk tap-link text-base" href={`/chains/${d.chain}`}>View the {cn[d.chain] || d.chain} supply chain map</Link></p>
      </PageHeader>
      {sp.chain && !asked && (
        <div className="mb-6"><Callout tone="warn">There is no parts data for &quot;{sp.chain}&quot; yet, so this shows {cn[d.chain] || d.chain} instead. Build it with <code>python -m engine.discovery.parts build {chains.find((c) => c.chain === sp.chain)?.sector || "<sector>"} {sp.chain}</code>.</Callout></div>)}
      <StatGrid>
        <StatTile color={chainColor(chains, d.chain)} label="Parts" value={d.parts.length} />
        <StatTile color={chainColor(chains, d.chain)} label="Companies found" value={d.companies.length} />
        <StatTile color={chainColor(chains, d.chain)} label="With tickers" value={withTk} note="can be bought on an exchange" />
        <StatTile color={chainColor(chains, d.chain)} label="Named in SEC filings" value={edgarNamed} note="rest: our research only" />
      </StatGrid>
      <details className="-mt-4 mb-10 text-[0.9375rem] text-ink-2">
        <summary className="tap cursor-pointer py-1 font-medium text-ink">Built {d.generated || "date unknown"}{d.window.length === 2 && `, filings from ${d.window[0]} to ${d.window[1]}`}. How to rebuild</summary>
        <p className="prose-measure mt-1">Refresh with <code>python -m engine.discovery.parts build {d.sector} {d.chain}</code>.</p>
      </details>
      <PartsExplorer partRows={partRows} companyRows={companyRows} capsKnown={capsKnown} rejected={rejected} query={query} />
    </div>
  );
}
