import Link from "next/link";
import { getChains, chainName, chainColor, relationText } from "@/lib/data";
import { pairListingText } from "@/lib/companies";
import Graph, { GEdge, GNode } from "@/components/Graph";
import DataTable from "@/components/DataTable";
import { flatQuery, hrefWith, tableView, type Col, type Row } from "@/lib/table";
import { Badge, Card, ChainTag, EvidenceBadge, Ext, PageHeader, Pager, Section, Empty, Muted, PillTabs } from "@/components/ui";

export const dynamic = "force-dynamic";

const LINKS_PAGE = 30;

/* How the chains connect. The page used to draw every one of the ~1,400 links and an 800-dot graph at once, which was slow on a
 * phone. Now it opens on a chain-level graph and one card per pair of chains; picking a pair shows that pair's graph and its
 * links, a page at a time. */
export default async function Connections({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) {
  const query = flatQuery(await searchParams);
  const { chains, connections } = getChains();
  const { links, companies } = connections;
  const ids = new Set(chains.map((c) => c.chain));
  const a = query.a && ids.has(query.a) ? query.a : "";
  const b = query.b && ids.has(query.b) && query.b !== a ? query.b : "";
  const name = (id: string) => chainName(chains, id);
  const color = (id: string) => chainColor(chains, id);
  const href = (c: string, n: string) => `/chains/${c}/${n}`;
  const pairHref = (x: string, y: string) => `/connections?a=${encodeURIComponent(x)}&b=${encodeURIComponent(y)}#links`;
  const tag = (id: string) => <ChainTag key={id} name={name(id)} color={color(id)} />;
  const legend = chains.map((c) => ({ chain: c.chain, name: c.short, color: color(c.chain) }));

  // One record per pair of chains: how many links, and of which kinds.
  type Pair = { a: string; b: string; count: number; rel: Map<string, number> };
  const pairs = new Map<string, Pair>();
  for (const l of links) {
    const [x, y] = [l.a.chain, l.b.chain].sort(); const k = `${x}|${y}`;
    const p = pairs.get(k) || { a: x, b: y, count: 0, rel: new Map<string, number>() };
    p.count++; p.rel.set(l.relation, (p.rel.get(l.relation) || 0) + 1); pairs.set(k, p);
  }
  const pairList = [...pairs.values()].filter((p) => ids.has(p.a) && ids.has(p.b)).sort((x, y) => y.count - x.count);
  const pairLinks = a && b ? links.filter((l) => (l.a.chain === a && l.b.chain === b) || (l.a.chain === b && l.b.chain === a)) : [];

  // The graph: chains only, with a line per pair, or one pair's parts.
  const nodes = new Map<string, GNode>();
  const edges: GEdge[] = [];
  if (a && b) {
    for (const c of [a, b]) nodes.set("hub:" + c, { id: "hub:" + c, label: name(c), chain: c, hub: true, href: `/chains/${c}`, color: color(c) });
    const addNode = (e: { chain: string; node_id: string; name: string }) => {
      const id = `${e.chain}/${e.node_id}`;
      if (!nodes.has(id)) { nodes.set(id, { id, label: e.name, chain: e.chain, href: href(e.chain, e.node_id), color: color(e.chain) }); edges.push({ s: "hub:" + e.chain, t: id, hub: true }); }
      return id;
    };
    for (const l of pairLinks) edges.push({ s: addNode(l.a), t: addNode(l.b), label: l.relation });
  } else {
    for (const c of chains) nodes.set("hub:" + c.chain, { id: "hub:" + c.chain, label: c.short, chain: c.chain, hub: true, href: `/connections?a=${encodeURIComponent(c.chain)}#links`, color: color(c.chain) });
    for (const p of pairList) if (!a || p.a === a || p.b === a) edges.push({ s: "hub:" + p.a, t: "hub:" + p.b, weight: p.count, href: pairHref(p.a, p.b) });
  }

  // The selected pair's links, a page at a time.
  const pages = Math.max(1, Math.ceil(pairLinks.length / LINKS_PAGE));
  const page = Math.min(pages, Math.max(1, Math.floor(Number(query.page) || 1)));
  const shown = pairLinks.slice((page - 1) * LINKS_PAGE, page * LINKS_PAGE);
  const pageHref = (n: number) => hrefWith("/connections", query, { page: n > 1 ? String(n) : null }, "links");

  // Shared parts: nodes linked to two or more other chains, or the same product under two names.
  const reach = new Map<string, { chain: string; node_id: string; name: string; chains: Set<string>; same: boolean }>();
  for (const l of links) for (const [x, y] of [[l.a, l.b], [l.b, l.a]] as const) {
    const k = `${x.chain}/${x.node_id}`; const r = reach.get(k) || { ...x, chains: new Set<string>(), same: false };
    r.chains.add(y.chain); if (l.relation === "same_product") r.same = true; reach.set(k, r);
  }
  const shared = [...reach.values()].filter((r) => r.chains.size >= 2 || r.same).sort((x, y) => y.chains.size - x.chains.size);

  // Companies in several chains, as a paged table.
  // A subsidiary or acquired company that is its own SEC registrant (Universal Stainless & Alloy Products in Aperam's group)
  // has a row of its own under the group's: its own name, CIK and listing text (a delisting and Form 15 with their filings),
  // never the group's listing.
  const multi = companies.filter((c) => c.chains.length >= 2);
  const coRows: Row[] = multi.flatMap((c, i) => {
    const ms = c.members || [];
    const row = (id: string, nm: string, listing: string | undefined, ch: typeof c.chains, sub?: string): Row => ({ id, cells: {
      name: { v: nm || listing || "Unnamed company", sub }, listing: { v: pairListingText(listing), t: pairListingText(listing) || "n/a" },
      chains: { v: ch.map((x) => name(x.chain)).join(", ") }, n: { v: ch.length } } });
    return [row(String(i), c.name, c.listing, c.chains, ms.length ? `includes ${ms.map((m) => m.name).join(", ")}` : undefined),
      ...ms.map((m, j) => row(`${i}.${j}`, m.name, m.listing, m.chains, `in the ${c.name} group; its own SEC registrant, CIK ${m.cik}`))];
  });
  const coCols: Col[] = [{ key: "name", label: "Company", sticky: true }, { key: "listing", label: "Listing" }, { key: "chains", label: "Chains" },
    { key: "n", label: "How many chains", num: true, hint: "In how many of our chains this company is named as a maker" }];

  const relSummary = (p: Pair) => [...p.rel].sort((x, y) => y[1] - x[1]).slice(0, 3).map(([r, n]) => `${relationText(r)} ${n}`).join(", ");
  return (
    <div>
      <PageHeader title="How the chains connect" lede="Where one supply chain quietly depends on another: the same product, an input in common, or the same factory equipment." />
      {!links.length ? <Empty><p>No cross-chain links have been analysed yet. This does not mean the chains are unrelated: the check has not run.</p><p className="mt-2">The site shows them once <code>sectors/&lt;sector&gt;/site/chains.json</code> has a &quot;connections&quot; block. To read the analysis in a terminal, run <code>python -m engine.discovery.connections report</code>.</p></Empty> : (
        <>
          <Graph nodes={[...nodes.values()]} edges={edges} legend={a && b ? legend.filter((l) => l.chain === a || l.chain === b) : legend}
            note={a && b ? `large dot = chain, small dot = a part linked between ${name(a)} and ${name(b)}` : "line thickness = number of links between two chains; click a number to read them"}
            label={a && b ? `The parts that link ${name(a)} and ${name(b)}. The list below has the same links as text.` : "The chains and how many links join each pair. The cards below have the same counts as text."} />

          <Section id="links" title={a && b ? `Links: ${name(a)} and ${name(b)}` : a ? `Chains linked to ${name(a)}` : "Links by chain pair"}
            lede={a && b ? `${pairLinks.length} ${pairLinks.length === 1 ? "link" : "links"}${pages > 1 ? `, ${LINKS_PAGE} to a page` : ""}.` : "Pick a pair to read the individual links."}
            aside={(a || b) ? <Link className="lnk text-base" href="/connections">Show all pairs</Link> : undefined}>
            {a && b ? (
              <>
                <div className="mb-6"><PillTabs label="Chain pairs" items={pairList.map((p) => ({ label: `${name(p.a)} / ${name(p.b)}`, href: pairHref(p.a, p.b), active: (p.a === a && p.b === b) || (p.a === b && p.b === a), count: p.count }))} /></div>
                {shown.length ? <div className="grid gap-3 lg:grid-cols-2">{shown.map((l, i) => (
                  <Card key={i} className="!p-4">
                    <div className="flex flex-wrap items-center gap-x-2 gap-y-1 text-base font-medium"><Link prefetch={false} className="lnk" href={href(l.a.chain, l.a.node_id)}>{l.a.name}</Link><span className="text-muted" aria-hidden>&harr;</span><Link prefetch={false} className="lnk" href={href(l.b.chain, l.b.node_id)}>{l.b.name}</Link></div>
                    <div className="mt-2 flex flex-wrap gap-1.5"><Badge>{relationText(l.relation)}</Badge>{l.class && <EvidenceBadge cls={l.class} />}</div>
                    {l.explanation && <p className="mt-3 text-base text-ink-2">{l.explanation}</p>}<div className="mt-2 text-[0.9375rem]"><Ext href={l.source} /></div></Card>))}</div>
                  : <Empty>No links for this pair.</Empty>}
                <Pager label="Pages of links" page={page} pages={pages} prev={page > 1 ? pageHref(page - 1) : undefined} next={page < pages ? pageHref(page + 1) : undefined} />
              </>
            ) : (
              <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
                {pairList.filter((p) => !a || p.a === a || p.b === a).map((p) => (
                  <Card key={`${p.a}|${p.b}`} className="!p-4">
                    <div className="flex flex-wrap items-center gap-2">{tag(p.a)} <span className="text-muted" aria-hidden>&harr;</span> {tag(p.b)}</div>
                    <p className="mt-2 text-base text-ink-2"><b className="tabular-nums text-ink">{p.count}</b> {p.count === 1 ? "link" : "links"}: {relSummary(p)}{p.rel.size > 3 ? ", and more" : ""}.</p>
                    <p className="mt-2"><Link prefetch={false} className="lnk tap-link text-base font-medium" href={pairHref(p.a, p.b)}>Read the {p.count === 1 ? "link" : `${p.count} links`}</Link></p>
                  </Card>))}
              </div>
            )}
          </Section>

          <Section title="Shared parts and materials" lede="Parts that show up in more than one chain, or are the same product under two names.">
            {shared.length ? <Card className="!p-2"><ul className="divide-y divide-line">{shared.slice(0, 60).map((r, i) => <li key={i} className="flex flex-wrap items-center gap-x-3 gap-y-1 px-3 py-2.5"><Link prefetch={false} className="lnk font-medium" href={href(r.chain, r.node_id)}>{r.name}</Link>
              <span className="flex flex-wrap items-center gap-1.5 text-[0.9375rem] text-muted">in {tag(r.chain)} linked to {[...r.chains].map(tag)}{r.same ? <Badge>same product</Badge> : null}</span></li>)}</ul></Card> : <Muted>None yet.</Muted>}
            {shared.length > 60 && <p className="mt-2 text-[0.9375rem] text-muted">The 60 most connected of {shared.length}. Pick a pair above for the rest.</p>}
          </Section>

          <Section title="Companies in several chains" lede="Makers that appear in more than one chain: a shortage in one can show up in the other.">
            {multi.length ? <DataTable view={tableView(coRows, coCols, query, { id: "several-chains", name: "companies in several chains", path: "/connections", prefix: "co_", searchKeys: ["name", "listing", "chains"], defaultSort: "n", pageSize: 25 })} /> : <Muted>None yet.</Muted>}
          </Section>
        </>)}
    </div>
  );
}
