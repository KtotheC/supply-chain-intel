import Link from "next/link";
import { notFound } from "next/navigation";
import { getChains, getPartsDatasets, relationText, money, chainName, normName, tickerOf } from "@/lib/data";
import type { Supplier } from "@/lib/data";
import { Badge, Card, Ext, H1, H2, Empty, safeDecode, verdictText } from "@/components/ui";

export const dynamic = "force-dynamic";

export default async function NodePage({ params }: { params: Promise<{ chain: string; node: string }> }) {
  const raw = await params;
  const cid = safeDecode(raw.chain), nid = safeDecode(raw.node);
  if (cid == null || nid == null) notFound();
  const all = getChains().chains;
  const c = all.find((x) => x.chain === cid);
  const n = c?.nodes.find((x) => x.id === nid);
  if (!c || !n) notFound();
  const byId = new Map(c.nodes.map((x) => [x.id, x]));
  const makers = c.makers.filter((m) => m.node_id === n.id);
  const ds = getPartsDatasets().filter((d) => d.chain === c.chain);
  const parts = ds.map((d) => ({ d, p: d.parts.find((p) => p.node_id === n.id) })).filter((x) => x.p);
  const secFor = (m: { name: string; listing?: string | null }): Supplier | undefined => {
    const t = tickerOf(m.listing);
    for (const { p } of parts) {
      const hit = p!.suppliers.find((s) => s.source === "edgar" && ((t && s.tickers.map((x) => x.toUpperCase()).includes(t)) || normName(s.name) === normName(m.name)));
      if (hit) return hit;
    }
    return undefined;
  };
  const matched = new Set<Supplier>(makers.map(secFor).filter((x): x is Supplier => !!x));
  const nodeHref = (chain: string, id: string) => `/chains/${chain}/${id}`;
  return (
    <div>
      <p className="mb-2 text-sm"><Link className="lnk" href={`/chains/${c.chain}`}>{c.short}</Link> / level {n.level}</p>
      <H1>{n.name}</H1>
      <div className="mb-4 flex flex-wrap gap-2 text-xs">
        {n.kind && <Badge>{n.kind.replace("_", " ")}</Badge>}{n.priority && <Badge>priority: {n.priority}</Badge>}
        {n.terminal && <Badge>end of the chain</Badge>}{!n.researched && <Badge title="Only the short description is done. The detailed fact sheet (numbered facts with sources) has not been researched for this step yet.">detailed fact sheet not done yet</Badge>}
      </div>
      <Card className="space-y-3 text-sm leading-relaxed">
        {n.explain && <p>{n.explain}</p>}
        {n.constraint && <p><b>What limits supply:</b> {n.constraint}</p>}
        {n.substitution && <p><b>Can it be replaced?</b> {n.substitution}</p>}
        {!n.explain && !n.constraint && !n.substitution && <p className="text-slate-500">No description recorded for this step yet.</p>}
      </Card>

      {n.attrs.length > 0 && (<><H2>Researched facts</H2>
        <div className="space-y-3">{n.attrs.map((a) => (
          <Card key={a.n}><h3 className="mb-1 font-semibold">{a.n}. {a.label}</h3>
            <ul className="space-y-2 text-sm">{a.items.map((it, i) => (
              <li key={i} className="flex flex-wrap items-start gap-2">{it.cls && <Badge tone={it.cls}>{it.cls}</Badge>}<span className="min-w-0 flex-1">{it.text}</span><Ext href={it.url} /></li>))}</ul></Card>))}</div></>)}

      <div className="grid gap-4 md:grid-cols-2">
        <div><H2>Made from (inputs)</H2>
          {n.children.length ? <ul className="space-y-1 text-sm">{n.children.map((k) => <li key={k.id}><Link className="lnk" href={nodeHref(c.chain, k.id)}>{k.name}</Link></li>)}</ul> : <p className="text-sm text-slate-500">None recorded.</p>}</div>
        <div><H2>Goes into (parents)</H2>
          {n.parents.length ? <ul className="space-y-1 text-sm">{n.parents.map((p) => byId.has(p) ? <li key={p}><Link className="lnk" href={nodeHref(c.chain, p)}>{byId.get(p)!.name}</Link></li> : <li key={p} className="text-slate-600">{p === "L0" ? "The finished product" : p}</li>)}</ul> : <p className="text-sm text-slate-500">None recorded.</p>}</div>
      </div>

      <H2>Makers ({makers.length})</H2>
      {makers.length ? (
        <div className="overflow-x-auto rounded-lg border border-slate-200 bg-white"><table className="min-w-full text-sm">
          <thead className="bg-slate-50 text-left text-xs uppercase text-slate-600"><tr><th className="px-3 py-2">Company</th><th className="px-3 py-2">Country</th><th className="px-3 py-2">Listing</th><th className="px-3 py-2 text-right">Market cap</th><th className="px-3 py-2" title="Whether our research was reviewed: see the guide at the foot of the page">Research status</th><th className="px-3 py-2" title="Whether an SEC filing also ties the company to this part">SEC filings say</th><th className="px-3 py-2">What it makes</th><th className="px-3 py-2">Source</th></tr></thead>
          <tbody className="divide-y divide-slate-100">{makers.map((m, i) => (
            <tr key={i} className="align-top"><td className="px-3 py-2 font-medium">{m.name}</td><td className="px-3 py-2">{m.country}</td><td className="px-3 py-2 whitespace-nowrap">{m.listing || m.status}</td>
              <td className="px-3 py-2 text-right whitespace-nowrap">{m.market_cap_usd != null ? <>{money(m.market_cap_usd)}<div className="text-xs text-slate-500">{m.market_cap_date}</div></> : "n/a"}</td>
              <td className="px-3 py-2">{verdictText(m.verdict)}</td>
              <td className="px-3 py-2 text-xs">{(() => { const x = secFor(m); return x ? <>{x.hits} sentences{x.quote && <div className="italic text-slate-600">&ldquo;{x.quote.slice(0, 160)}&rdquo;</div>}<Ext href={x.doc_url}>{x.form || "filing"}</Ext></> : <span className="text-slate-400">nothing found</span>; })()}</td><td className="px-3 py-2 text-slate-700">{m.makes}</td><td className="px-3 py-2"><Ext href={m.url} /></td></tr>))}</tbody></table></div>
      ) : <Empty>No makers recorded for this step.{n.known_makers.length > 0 && <> Names mentioned so far: {n.known_makers.join("; ")}.</>}</Empty>}

      <H2>Connected to other chains</H2>
      {n.links.length ? <div className="space-y-2">{n.links.map((l, i) => (
        <Card key={i} className="text-sm"><Link className="lnk font-medium" href={nodeHref(l.chain, l.node_id)}>{l.name}</Link> <span className="text-slate-500">in {chainName(all, l.chain)}</span>
          <span className="ml-2"><Badge>{relationText(l.relation)}</Badge></span>{l.class && <span className="ml-1"><Badge tone={l.class}>{l.class}</Badge></span>}
          {l.explanation && <p className="mt-1 text-slate-700">{l.explanation}</p>}<div className="mt-1"><Ext href={l.source} /></div></Card>))}</div>
        : <p className="text-sm text-slate-500">No links to other chains recorded.</p>}

      <H2>Other companies found in SEC filings</H2>
      {parts.length ? parts.map(({ d, p }) => (
        <div key={d.sector + d.chain} className="space-y-4">
          <p className="text-xs text-slate-500">From the parts dataset built {d.generated}. Companies already in the table above are not repeated. A &quot;sentence&quot; is a filing sentence that mentions this part with the company; it counts mentions, not strength.</p>
          {p!.suppliers.filter((s) => !matched.has(s)).length ? <div className="space-y-2">{p!.suppliers.filter((s) => !matched.has(s)).map((s, i) => (
            <Card key={i} className="text-sm"><b>{s.name}</b> {s.tickers.length > 0 && <span className="text-slate-600">({s.tickers.join(", ")})</span>} <span className="text-slate-500">{s.hits} sentences{s.cue ? `, ${s.cue}s it` : ""}</span>
              {s.source === "research" && <span className="ml-2"><Badge>research only</Badge></span>}
              {s.quote && <p className="mt-1 italic text-slate-700">&ldquo;{s.quote}&rdquo;</p>}
              <div className="mt-1 text-xs">{s.form} {s.filed} <Ext href={s.doc_url}>{s.source === "edgar" ? "filing" : "research source"}</Ext></div></Card>))}</div> : <p className="text-sm text-slate-500">No further suppliers found.</p>}
          {p!.buyers.length > 0 && <div><h3 className="mb-1 font-semibold text-sm">Buyers of this part (customers, not makers)</h3>
            <ul className="space-y-1 text-sm">{p!.buyers.map((b, i) => <li key={i}>{b.name} {b.tickers.length > 0 && `(${b.tickers.join(", ")})`}, {b.hits} sentences <Ext href={b.doc_url}>filing</Ext></li>)}</ul></div>}
        </div>))
        : <p className="text-sm text-slate-500">No SEC parts data for this node. Build it with <code>python -m engine.discovery.parts build {c.sector} {c.chain}</code>.</p>}
    </div>
  );
}
