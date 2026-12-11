import Link from "next/link";
import { getChains, chainColor, tickerOf } from "@/lib/data";
import { Card, Empty, PageHeader, Section, StatGrid, StatTile, ChainDot, ChainTag, Muted } from "@/components/ui";

export const dynamic = "force-dynamic";

export default function Overview() {
  const { generated, chains, connections } = getChains();
  const count = (a: string, b: string) => connections.pairs.filter((p) => (p.a === a && p.b === b) || (p.a === b && p.b === a)).reduce((s, p) => s + p.count, 0);
  const max = Math.max(1, ...connections.pairs.map((p) => p.count));
  const hasPairs = connections.pairs.some((p) => p.count > 0);
  /** Link a bottleneck to the part it is about when its text names one; otherwise to the chain. */
  const partFor = (c: (typeof chains)[number], t: string) => {
    const low = t.toLowerCase();
    return c.nodes.filter((n) => n.name.length > 4 && low.includes(n.name.toLowerCase().replace(/\s*[\(\[].*$/, "").trim())).sort((x, y) => y.name.length - x.name.length)[0];
  };
  const bottlenecks = chains.map((c) => ({
    chain: c,
    items: (c.bottlenecks.length
      ? c.bottlenecks.map((t) => ({ text: t, node: partFor(c, t) }))
      : c.nodes.filter((n) => n.priority === "high" && n.constraint).map((n) => ({ text: `${n.name}: ${n.constraint}`, node: n }))),
  })).filter((b) => b.items.length);
  const PER = 4;
  const totalParts = chains.reduce((s, c) => s + c.nodes.length, 0);
  const totalMakers = chains.reduce((s, c) => s + c.makers.length, 0);
  const tickers = new Set(chains.flatMap((c) => c.makers.map((m) => tickerOf(m.listing)).filter(Boolean)));
  const totalLinks = connections.links.length;
  return (
    <div>
      <PageHeader title="What the map covers" lede="Which physical supply chains we have mapped, which parts are scarce, and which public companies make them." />
      {!chains.length ? <Empty>No chain data found. Run the engine to create <code>sectors/&lt;sector&gt;/site/chains.json</code>, then refresh.</Empty> : (
        <>
          <StatGrid>
            <StatTile label="Chains mapped" value={chains.length} note={`Data generated ${generated || "date unknown"}`} />
            <StatTile label="Parts and materials" value={totalParts.toLocaleString("en-US")} note="across all chains" />
            <StatTile label="Makers named" value={totalMakers.toLocaleString("en-US")} note={`${tickers.size} with a stock ticker`} />
            <StatTile label="Links between chains" value={totalLinks} note="shared parts, inputs or equipment" />
          </StatGrid>

          <Section title="The chains" lede="Pick one to see it level by level, from the finished product down to raw materials.">
            <div className={`grid gap-4 sm:grid-cols-2 ${chains.length === 4 ? "xl:grid-cols-4" : "lg:grid-cols-3"}`}>
              {chains.map((c) => {
                const col = chainColor(chains, c.chain);
                const hi = c.nodes.filter((n) => n.priority === "high").length;
                return (
                  <Link key={c.chain} href={`/chains/${c.chain}`} className="card-link group block rounded-xl border border-line bg-surface shadow-card" style={{ borderTop: `4px solid ${col}` }}>
                    <div className="p-5">
                      <div className="flex items-center gap-2"><ChainDot color={col} size={12} /><h3 className="text-xl font-semibold group-hover:text-accent">{c.short}</h3></div>
                      {c.title !== c.short && <div className="mt-1 line-clamp-3 text-[0.9375rem] text-ink-2" title={c.title}>{c.title}</div>}
                      <dl className="mt-4 grid grid-cols-3 gap-2 border-y border-line py-3 text-center">
                        {[["Parts", c.nodes.length], ["Makers", c.makers.length], ["Bottlenecks", hi]].map(([k, v]) => (
                          <div key={k}><dd className="text-xl font-bold tabular-nums">{v}</dd><dt className="text-sm text-muted">{k}</dt></div>))}
                      </dl>
                      {c.walkthrough[0] && <p className="mt-4 line-clamp-4 text-base text-ink-2" title={c.walkthrough[0]}>{c.walkthrough[0]}</p>}
                    </div>
                  </Link>);
              })}
            </div>
          </Section>

          <Section title="How it all connects" lede={hasPairs ? "Each number is how many parts or materials two chains have in common. Click a number to see them." : undefined}>
            {!hasPairs ? <Empty>Links between chains have not been analysed yet, so there is nothing to show here (this does not mean the chains are unrelated). They appear once <code>chains.json</code> has a &quot;connections&quot; block; <code>python -m engine.discovery.connections report</code> prints the analysis in a terminal.</Empty> : (
              <div className="scroll-x overflow-x-auto rounded-xl border border-line bg-surface p-3 shadow-card sm:p-4">
                <table className="w-full border-separate border-spacing-1.5 text-base">
                  <thead><tr><td />{chains.map((c) => <th key={c.chain} scope="col" className="min-w-24 px-1 pb-2 align-bottom text-[0.9375rem] font-semibold leading-tight text-ink-2"><span className="flex flex-col items-center gap-1"><ChainDot color={chainColor(chains, c.chain)} />{c.short}</span></th>)}</tr></thead>
                  <tbody>
                    {chains.map((r) => (
                      <tr key={r.chain}>
                        <th scope="row" className="sticky left-0 z-10 min-w-32 max-w-44 bg-surface py-1 pr-3 text-right text-[0.9375rem] font-semibold leading-tight text-ink-2"><span className="inline-flex items-center justify-end gap-1.5"><span>{r.short}</span><ChainDot color={chainColor(chains, r.chain)} /></span></th>
                        {chains.map((c) => {
                          if (r.chain === c.chain) return <td key={c.chain} className="h-14 rounded-md bg-surface-2" aria-label="same chain" />;
                          const n = count(r.chain, c.chain);
                          return (
                            <td key={c.chain} className="h-14 rounded-md border border-line p-0 text-center" style={{ background: n ? `color-mix(in srgb, var(--accent) ${12 + 30 * (n / max)}%, var(--surface))` : "var(--surface)" }}>
                              {n ? <Link className="flex h-14 items-center justify-center text-lg font-bold tabular-nums text-ink hover:underline" aria-label={`${r.short} and ${c.short}: ${n} shared`} href={`/connections?a=${r.chain}&b=${c.chain}`}>{n}</Link> : <span className="text-muted" aria-label="none shared">-</span>}
                            </td>);
                        })}
                      </tr>))}
                  </tbody>
                </table>
              </div>)}
          </Section>

          <Section title="Biggest bottlenecks" lede={<>Where supply is tightest, a few per chain. Each links to the part involved; from there you can see who makes it. See also the <Link className="lnk" href="/parts">parts explorer</Link> for the companies the SEC filings tie to each part.</>}>
            {bottlenecks.length ? (
              <div className="space-y-10">
                {bottlenecks.map(({ chain, items }) => (
                  <div key={chain.chain}>
                    <div className="mb-3 flex flex-wrap items-center gap-3">
                      <h3 className="flex items-center gap-2 text-xl"><ChainDot color={chainColor(chains, chain.chain)} size={12} /><Link className="hover:text-accent" href={`/chains/${chain.chain}`}>{chain.short}</Link></h3>
                      {items.length > PER && <Muted><span className="text-sm">showing {PER} of {items.length}</span></Muted>}
                    </div>
                    <ul className="grid gap-3 md:grid-cols-2">
                      {items.slice(0, PER).map((b, i) => (
                        <li key={i}><Card className="flex h-full flex-col !p-4" ><p className="text-base text-ink">{b.text}</p>
                          <div className="mt-auto pt-3 text-[0.9375rem]">{b.node ? <Link className="lnk font-medium" href={`/chains/${chain.chain}/${b.node.id}`}>Part: {b.node.name}</Link> : <Link className="lnk font-medium" href={`/chains/${chain.chain}`}>See the {chain.short} chain</Link>}</div></Card></li>
                      ))}
                    </ul>
                    {items.length > PER && <p className="mt-2 text-[0.9375rem] text-muted">{items.length - PER} more on the <Link className="lnk" href={`/chains/${chain.chain}`}>{chain.short} page</Link>.</p>}
                  </div>
                ))}
              </div>
            ) : <Empty>No bottlenecks recorded yet.</Empty>}
          </Section>
        </>
      )}
    </div>
  );
}
