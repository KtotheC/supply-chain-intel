import Link from "next/link";
import { getChains } from "@/lib/data";
import { Card, H1, H2, Empty } from "@/components/ui";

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
  return (
    <div>
      <H1 sub="A map of what physical things are made of, who makes each part, and which public companies are worth a closer look.">What the map covers</H1>
      {!chains.length ? <Empty>No chain data found. Run the engine to create <code>sectors/&lt;sector&gt;/site/chains.json</code>, then refresh.</Empty> : (
        <>
          <p className="mb-4 text-sm text-slate-600">Data generated {generated || "date unknown"}. Refresh the page after re-running the engine.</p>
          <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
            {chains.map((c) => (
              <Link key={c.chain} href={`/chains/${c.chain}`} className="block">
                <Card className="h-full hover:border-blue-400">
                  <div className="text-lg font-semibold">{c.short}</div>
                  {c.title !== c.short && <div className="text-sm text-slate-600 line-clamp-3">{c.title}</div>}
                  <div className="mt-2 text-xs text-slate-500">{c.nodes.length} parts and materials, {c.makers.length} makers</div>
                  {c.walkthrough[0] && <p className="mt-2 line-clamp-4 text-sm text-slate-700">{c.walkthrough[0]}</p>}
                </Card>
              </Link>
            ))}
          </div>

          <H2>How it all connects</H2>
          {!hasPairs ? <Empty>Links between chains have not been analysed yet, so there is nothing to show here (this does not mean the chains are unrelated). They appear once <code>chains.json</code> has a &quot;connections&quot; block; <code>python -m engine.discovery.connections report</code> prints the analysis in a terminal.</Empty> : <>
          <p className="mb-3 text-sm text-slate-600">Each number is how many parts or materials two chains have in common. Click a number to see them.</p>
          <div className="overflow-x-auto">
            <table className="border-collapse text-sm">
              <thead><tr><th className="p-2" />{chains.map((c) => <th key={c.chain} className="p-2 text-xs font-medium text-slate-600">{c.short}</th>)}</tr></thead>
              <tbody>
                {chains.map((r) => (
                  <tr key={r.chain}>
                    <th className="whitespace-nowrap p-2 text-right text-xs font-medium text-slate-600">{r.short}</th>
                    {chains.map((c) => {
                      if (r.chain === c.chain) return <td key={c.chain} className="h-12 w-20 border border-slate-200 bg-slate-100" />;
                      const n = count(r.chain, c.chain);
                      return (
                        <td key={c.chain} className="h-12 w-20 border border-slate-200 text-center" style={{ background: n ? `rgba(37,99,235,${0.1 + 0.6 * (n / max)})` : "white" }}>
                          {n ? <Link className="block py-3 font-semibold" href={`/connections?a=${r.chain}&b=${c.chain}`}>{n}</Link> : <span className="text-slate-300">0</span>}
                        </td>
                      );
                    })}
                  </tr>))}
              </tbody>
            </table>
          </div>
          </>}

          <H2>Biggest bottlenecks</H2>
          <p className="mb-3 text-sm text-slate-600">Where supply is tightest, a few per chain. Each links to the part involved; from there you can see who makes it. See also the <Link className="lnk" href="/parts">parts explorer</Link> for the companies the SEC filings tie to each part.</p>
          {bottlenecks.length ? (
            <div className="space-y-5">
              {bottlenecks.map(({ chain, items }) => (
                <div key={chain.chain}>
                  <h3 className="mb-2 font-semibold"><Link className="lnk" href={`/chains/${chain.chain}`}>{chain.short}</Link></h3>
                  <ul className="space-y-2">
                    {items.slice(0, PER).map((b, i) => (
                      <li key={i}><Card className="text-sm">{b.text}
                        <div className="mt-1 text-xs">{b.node ? <Link className="lnk" href={`/chains/${chain.chain}/${b.node.id}`}>Part: {b.node.name}</Link> : <Link className="lnk" href={`/chains/${chain.chain}`}>See the {chain.short} chain</Link>}</div></Card></li>
                    ))}
                  </ul>
                  {items.length > PER && <p className="mt-1 text-xs text-slate-500">{items.length - PER} more on the <Link className="lnk" href={`/chains/${chain.chain}`}>{chain.short} page</Link>.</p>}
                </div>
              ))}
            </div>
          ) : <Empty>No bottlenecks recorded yet.</Empty>}
        </>
      )}
    </div>
  );
}
