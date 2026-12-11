import Link from "next/link";
import { getChains, chainName, chainColor, relationText } from "@/lib/data";
import Graph, { GEdge, GNode } from "@/components/Graph";
import { Badge, Card, ChainTag, EvidenceBadge, Ext, PageHeader, Section, Empty, Muted, PillTabs, Table, Td } from "@/components/ui";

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

  const tag = (id: string) => <ChainTag key={id} name={name(id)} color={chainColor(chains, id)} />;
  return (
    <div>
      <PageHeader title="How the chains connect" lede="Where one supply chain quietly depends on another: the same product, an input in common, or the same factory equipment." />
      {!links.length ? <Empty><p>No cross-chain links have been analysed yet. This does not mean the chains are unrelated: the check has not run.</p><p className="mt-2">The site shows them once <code>sectors/&lt;sector&gt;/site/chains.json</code> has a &quot;connections&quot; block. To read the analysis in a terminal, run <code>python -m engine.discovery.connections report</code>.</p></Empty> : (
        <>
          <Graph nodes={gn} edges={edges} legend={chains.map((c) => ({ chain: c.chain, name: c.short, color: chainColor(chains, c.chain) }))} />

          <Section title={sp.a ? `Links: ${name(sp.a)}${sp.b ? ` and ${name(sp.b)}` : ""}` : "Links by chain pair"} lede="Pick a pair to read the individual links."
            aside={(sp.a || sp.b) ? <Link className="lnk text-base" href="/connections">Show all pairs</Link> : undefined}>
            <div className="mb-6"><PillTabs label="Chain pairs" items={connections.pairs.map((p) => ({ label: `${name(p.a)} / ${name(p.b)}`, href: `/connections?a=${p.a}&b=${p.b}`, active: sp.a === p.a && sp.b === p.b || sp.a === p.b && sp.b === p.a, count: p.count }))} /></div>
            {[...groups].map(([k, ls]) => { const [a, b] = k.split("|"); return (
              <div key={k} className="mb-8">
                <h3 className="mb-3 flex flex-wrap items-center gap-2">{tag(a)} <span className="text-muted" aria-hidden>&harr;</span> {tag(b)} <span className="text-base font-normal text-muted">{ls.length} {ls.length === 1 ? "link" : "links"}</span></h3>
                <div className="grid gap-3 lg:grid-cols-2">{ls.map((l, i) => (
                  <Card key={i} className="!p-4">
                    <div className="flex flex-wrap items-center gap-x-2 gap-y-1 text-base font-medium"><Link className="lnk" href={href(l.a.chain, l.a.node_id)}>{l.a.name}</Link><span className="text-muted" aria-hidden>&harr;</span><Link className="lnk" href={href(l.b.chain, l.b.node_id)}>{l.b.name}</Link></div>
                    <div className="mt-2 flex flex-wrap gap-1.5"><Badge>{relationText(l.relation)}</Badge>{l.class && <EvidenceBadge cls={l.class} />}</div>
                    {l.explanation && <p className="mt-3 text-base text-ink-2">{l.explanation}</p>}<div className="mt-2 text-[0.9375rem]"><Ext href={l.source} /></div></Card>))}</div></div>); })}
            {!groups.size && <Empty>No links for this pair.</Empty>}
          </Section>

          <Section title="Shared parts and materials" lede="Parts that show up in more than one chain, or are the same product under two names.">
            {shared.length ? <Card className="!p-2"><ul className="divide-y divide-line">{shared.slice(0, 60).map((r, i) => <li key={i} className="flex flex-wrap items-center gap-x-3 gap-y-1 px-3 py-2.5"><Link className="lnk font-medium" href={href(r.chain, r.node_id)}>{r.name}</Link>
              <span className="flex flex-wrap items-center gap-1.5 text-[0.9375rem] text-muted">in {tag(r.chain)} linked to {[...r.chains].map(tag)}{r.same ? <Badge>same product</Badge> : null}</span></li>)}</ul></Card> : <Muted>None yet.</Muted>}
          </Section>

          <Section title="Companies in several chains" lede="Makers that appear in more than one chain: a shortage in one can show up in the other.">
            {multi.length ? <Table head={[{ label: "Company" }, { label: "Listing" }, { label: "Chains" }]}>
              {multi.map((c, i) => <tr key={i}><Td first>{c.name}</Td><Td>{c.listing || <Muted>n/a</Muted>}</Td><Td><span className="flex flex-wrap gap-1.5">{c.chains.map((x) => tag(x.chain))}</span></Td></tr>)}</Table> : <Muted>None yet.</Muted>}
          </Section>
        </>)}
    </div>
  );
}
