import Link from "next/link";
import { getChains, chainName, chainColor, relationText } from "@/lib/data";
import Graph, { GEdge, GNode } from "@/components/Graph";
import { Badge, Card, Ext, H1, H2, Empty } from "@/components/ui";

export const dynamic = "force-dynamic";

export default async function Connections({ searchParams }: { searchParams: Promise<{ a?: string; b?: string }> }) {
  const sp = await searchParams;
  const { chains, connections } = getChains();
  const { links, companies } = connections;
  const name = (id: string) => chainName(chains, id);
  const href = (c: string, n: string) => `/chains/${c}/${n}`;

  const nodes = new Map<string, GNode>();
  const edges: GEdge[] = [];
  for (const c of chains) nodes.set("hub:" + c.chain, { id: "hub:" + c.chain, label: c.short, chain: c.chain, hub: true, href: `/chains/${c.chain}`, color: chainColor(chains, c.chain) });
  const addNode = (e: { chain: string; node_id: string; name: string }) => {
    const id = `${e.chain}/${e.node_id}`;
    if (!nodes.has(id)) { nodes.set(id, { id, label: e.name, chain: e.chain, href: href(e.chain, e.node_id), color: chainColor(chains, e.chain) }); edges.push({ s: "hub:" + e.chain, t: id, hub: true }); }
    return id;
  };
  for (const l of links) edges.push({ s: addNode(l.a), t: addNode(l.b), label: l.relation });
  // keep only hubs that exist
  const gn = [...nodes.values()].filter((n) => !n.hub || chains.some((c) => c.chain === n.chain));

  const filtered = links.filter((l) => {
    if (sp.a && sp.b) return (l.a.chain === sp.a && l.b.chain === sp.b) || (l.a.chain === sp.b && l.b.chain === sp.a);
    if (sp.a) return l.a.chain === sp.a || l.b.chain === sp.a;
    return true;
  });
  const groups = new Map<string, typeof links>();
  for (const l of filtered) { const k = [l.a.chain, l.b.chain].sort().join("|"); groups.set(k, [...(groups.get(k) || []), l]); }

  // shared parts: nodes linked across 3+ chains, or same_product
  const reach = new Map<string, { chain: string; node_id: string; name: string; chains: Set<string>; same: boolean }>();
  for (const l of links) for (const [x, y] of [[l.a, l.b], [l.b, l.a]] as const) {
    const k = `${x.chain}/${x.node_id}`; const r = reach.get(k) || { ...x, chains: new Set<string>(), same: false };
    r.chains.add(y.chain); if (l.relation === "same_product") r.same = true; reach.set(k, r);
  }
  const shared = [...reach.values()].filter((r) => r.chains.size >= 2 || r.same).sort((a, b) => b.chains.size - a.chains.size);
  const multi = companies.filter((c) => c.chains.length >= 2);

  return (
    <div>
      <H1 sub="Where one supply chain quietly depends on another: the same product, an input in common, or the same factory equipment.">How the chains connect</H1>
      {!links.length ? <Empty><p>No cross-chain links have been analysed yet. This does not mean the chains are unrelated: the check has not run.</p><p className="mt-2">The site shows them once <code>sectors/&lt;sector&gt;/site/chains.json</code> has a &quot;connections&quot; block. To read the analysis in a terminal, run <code>python -m engine.discovery.connections report</code>.</p></Empty> : (
        <>
          <Graph nodes={gn} edges={edges} legend={chains.map((c) => ({ chain: c.chain, name: c.short, color: chainColor(chains, c.chain) }))} />
          <H2>Links{sp.a ? `: ${name(sp.a)}${sp.b ? ` and ${name(sp.b)}` : ""}` : " by chain pair"}</H2>
          {(sp.a || sp.b) && <p className="mb-3 text-sm"><Link className="lnk" href="/connections">Show all pairs</Link></p>}
          <div className="mb-3 flex flex-wrap gap-2 text-xs">{connections.pairs.map((p, i) => <Link key={i} href={`/connections?a=${p.a}&b=${p.b}`} className="rounded border border-slate-300 bg-white px-2 py-1 hover:border-blue-400">{name(p.a)} / {name(p.b)}: {p.count}</Link>)}</div>
          {[...groups].map(([k, ls]) => { const [a, b] = k.split("|"); return (
            <div key={k} className="mb-5"><h3 className="mb-2 font-semibold">{name(a)} and {name(b)} <span className="text-sm font-normal text-slate-500">({ls.length})</span></h3>
              <div className="space-y-2">{ls.map((l, i) => (
                <Card key={i} className="text-sm"><Link className="lnk" href={href(l.a.chain, l.a.node_id)}>{l.a.name}</Link> <span className="text-slate-400">&harr;</span> <Link className="lnk" href={href(l.b.chain, l.b.node_id)}>{l.b.name}</Link>
                  <span className="ml-2"><Badge>{relationText(l.relation)}</Badge></span>{l.class && <span className="ml-1"><Badge tone={l.class}>{l.class}</Badge></span>}
                  {l.explanation && <p className="mt-1 text-slate-700">{l.explanation}</p>}<div className="mt-1"><Ext href={l.source} /></div></Card>))}</div></div>); })}
          {!groups.size && <Empty>No links for this pair.</Empty>}

          <H2>Shared parts and materials</H2>
          {shared.length ? <ul className="space-y-1 text-sm">{shared.slice(0, 60).map((r, i) => <li key={i}><Link className="lnk" href={href(r.chain, r.node_id)}>{r.name}</Link> <span className="text-slate-500">in {name(r.chain)}, linked to {[...r.chains].map(name).join(", ")}{r.same ? " (same product)" : ""}</span></li>)}</ul> : <p className="text-sm text-slate-500">None yet.</p>}

          <H2>Companies in several chains</H2>
          {multi.length ? <div className="overflow-x-auto rounded-lg border border-slate-200 bg-white"><table className="min-w-full text-sm"><thead className="bg-slate-50 text-left text-xs uppercase text-slate-600"><tr><th className="px-3 py-2">Company</th><th className="px-3 py-2">Listing</th><th className="px-3 py-2">Chains</th></tr></thead>
            <tbody className="divide-y divide-slate-100">{multi.map((c, i) => <tr key={i}><td className="px-3 py-2 font-medium">{c.name}</td><td className="px-3 py-2">{c.listing}</td><td className="px-3 py-2">{c.chains.map((x) => name(x.chain)).join(", ")}</td></tr>)}</tbody></table></div> : <p className="text-sm text-slate-500">None yet.</p>}
        </>)}
    </div>
  );
}
