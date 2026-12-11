import Link from "next/link";
import { getChains } from "@/lib/data";
import { Card, H1, H2, Empty } from "@/components/ui";

export const dynamic = "force-dynamic";

export default function Overview() {
  const { generated, chains, connections } = getChains();
  const count = (a: string, b: string) => connections.pairs.filter((p) => (p.a === a && p.b === b) || (p.a === b && p.b === a)).reduce((s, p) => s + p.count, 0);
  const max = Math.max(1, ...connections.pairs.map((p) => p.count));
  const bottlenecks = chains.flatMap((c) =>
    c.bottlenecks.length
      ? c.bottlenecks.map((t) => ({ chain: c, text: t, href: `/chains/${c.chain}` }))
      : c.nodes.filter((n) => n.priority === "high" && n.constraint).slice(0, 5).map((n) => ({ chain: c, text: `${n.name}: ${n.constraint}`, href: `/chains/${c.chain}/${n.id}` })),
  );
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

          <H2>Biggest bottlenecks</H2>
          {bottlenecks.length ? (
            <ul className="space-y-2">
              {bottlenecks.slice(0, 20).map((b, i) => (
                <li key={i}><Card className="text-sm"><Link className="lnk font-medium" href={b.href}>{b.chain.short}</Link>: {b.text}</Card></li>
              ))}
            </ul>
          ) : <Empty>No bottlenecks recorded yet.</Empty>}
        </>
      )}
    </div>
  );
}
