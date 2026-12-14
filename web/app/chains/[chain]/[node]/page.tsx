import Link from "next/link";
import { notFound } from "next/navigation";
import { getChains, getPartsDatasets, relationText, money, chainName, chainColor, normName, tickerOf, confidenceLabel, confidenceRank, isConfirmed } from "@/lib/data";
import type { Supplier } from "@/lib/data";
import { homeListingsByCik, makerListingText, partsTickerText, secExchangeText, withCompanyIdentity, cikDigits } from "@/lib/companies";
import { Badge, Card, ChainTag, EvidenceBadge, Ext, PageHeader, PriorityBadge, Section, Empty, Muted, Table, Td, safeDecode } from "@/components/ui";

export const dynamic = "force-dynamic";

/** First sentence (or first 90 characters) of a long note, for the small tile. */
const shortOf = (t: string) => { const m = t.match(/^(.{20,110}?[.;:])(\s|$)/); return m ? m[1].replace(/[;:]$/, "") : t.length > 100 ? t.slice(0, 97).trimEnd() + "..." : t; };

function Glance({ label, children }: { label: string; children: React.ReactNode }) {
  return <div className="rounded-xl border border-line bg-surface p-4 shadow-card"><div className="text-[0.9375rem] font-medium text-muted">{label}</div><div className="mt-1">{children}</div></div>;
}

export default async function NodePage({ params }: { params: Promise<{ chain: string; node: string }> }) {
  const raw = await params;
  const cid = safeDecode(raw.chain), nid = safeDecode(raw.node);
  if (cid == null || nid == null) notFound();
  const all = getChains().chains;
  const c = all.find((x) => x.chain === cid);
  const n = c?.nodes.find((x) => x.id === nid);
  if (!c || !n) notFound();
  const byId = new Map(c.nodes.map((x) => [x.id, x]));
  const isPub = (m: { status?: string | null }) => m.status === "public" ? 0 : 1;
  const makers = c.makers.filter((m) => m.node_id === n.id && m.verdict !== "drop")
    .sort((a, b) => confidenceRank(a.confidence) - confidenceRank(b.confidence) || isPub(a) - isPub(b) || a.name.localeCompare(b.name));
  const nConfirmed = makers.filter((m) => isConfirmed(m.confidence)).length;
  // every home listing a maker row of any chain names for a CIK: a row that names none still shows the issuer's live listing
  const homeByCik = homeListingsByCik(all.flatMap((x) => x.makers));
  const ds = getPartsDatasets().filter((d) => d.chain === c.chain);
  const parts = ds.map((d) => ({ d, p: d.parts.find((p) => p.node_id === n.id) })).filter((x) => x.p);
  // the SEC row of a maker: same CIK, else a ticker SEC gives the maker's CIK, else the same name (never a symbol read from
  // the listing text, which can be a parent's or a foreign listing)
  const secFor = (m: { name: string; cik?: string | null; tickers?: string[] }): Supplier | undefined => {
    const t = tickerOf(m), ck = m.cik ? m.cik.replace(/^0+/, "") : "";
    for (const { p } of parts) {
      const hit = p!.suppliers.find((s) => s.source === "edgar" && ((ck && (s.cik || "").replace(/^0+/, "") === ck) || (t && s.tickers.map((x) => x.toUpperCase()).includes(t)) || normName(s.name) === normName(m.name)));
      if (hit) return hit;
    }
    return undefined;
  };
  const matched = new Set<Supplier>(makers.map(secFor).filter((x): x is Supplier => !!x));
  const nodeHref = (chain: string, id: string) => `/chains/${chain}/${id}`;
  const qual = n.attrs.find((a) => a.n === 6)?.items[0]?.text || (n.qualified_count != null ? String(n.qualified_count) : null);
  const col = chainColor(all, c.chain);
  const lead = n.explain || null;
  return (
    <div>
      <PageHeader crumbs={[{ label: "Overview", href: "/" }, { label: c.short, href: `/chains/${c.chain}` }, { label: `Level ${n.level}` }]} title={n.name}>
        <div className="flex flex-wrap items-center gap-2">
          <ChainTag name={c.short} color={col} href={`/chains/${c.chain}`} />
          {n.kind && <Badge>{n.kind.replace("_", " ")}</Badge>}
          {n.terminal && <Badge>end of the chain</Badge>}
          {!n.researched && <Badge title="Only the short description is done. The detailed fact sheet (numbered facts with sources) has not been researched for this step yet.">detailed fact sheet not done yet</Badge>}
        </div>
      </PageHeader>

      <div className="prose-measure space-y-4 text-xl leading-relaxed text-ink">
        {lead ? <p>{lead}</p> : <p className="text-muted">No description recorded for this step yet.</p>}
      </div>

      <h2 className="sr-only">At a glance</h2>
      <div className="mt-8 grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
        <Glance label="Makers"><div className="text-3xl font-bold tabular-nums leading-tight">{makers.length}</div><div className="text-sm text-muted">{nConfirmed} confirmed</div></Glance>
        <Glance label="What limits supply">{n.constraint ? <><p className="line-clamp-2 text-base font-medium leading-snug text-ink" title={n.constraint}>{shortOf(n.constraint)}</p><a href="#supply" className="lnk tap-link text-[0.9375rem]">Read the full note</a></>  : <Muted>not recorded</Muted>}</Glance>
        <Glance label="Qualification time">{qual ? <p className="line-clamp-3 text-base leading-snug text-ink" title={qual}>{qual}</p> : <Muted>not researched yet</Muted>}</Glance>
        <Glance label="Priority">{n.priority ? <PriorityBadge priority={n.priority} /> : <Muted>not set</Muted>}<div className="mt-2 text-sm text-muted">How much this part matters to the chain.</div></Glance>
      </div>

      {(n.constraint || n.substitution) && (
        <Section id="supply" title="Supply and substitutes">
          <Card className="space-y-4">
            {n.constraint && <div><h3 className="text-base text-muted">What limits supply</h3><p className="prose-measure mt-1">{n.constraint}</p></div>}
            {n.substitution && <div><h3 className="text-base text-muted">Can it be replaced?</h3><p className="prose-measure mt-1">{n.substitution}</p></div>}
          </Card>
        </Section>)}

      {n.attrs.length > 0 && (
        <Section title="Researched facts" lede="Each fact carries a badge for how well it is sourced.">
          <div className="space-y-4">{n.attrs.map((a) => (
            <Card key={a.n}><h3 className="mb-3 flex items-baseline gap-3"><span className="text-muted tabular-nums">{a.n}</span>{a.label}</h3>
              <ul className="divide-y divide-line">{a.items.map((it, i) => (
                <li key={i} className="flex flex-wrap items-start gap-x-3 gap-y-1 py-3 first:pt-0 last:pb-0">
                  <span className="w-28 shrink-0 pt-0.5">{it.cls && <EvidenceBadge cls={it.cls} />}</span>
                  <span className="min-w-[14rem] flex-1 text-base text-ink">{it.text}</span><span className="text-[0.9375rem]"><Ext href={it.url} /></span></li>))}</ul></Card>))}</div></Section>)}

      <div className="mt-12 grid gap-x-8 gap-y-12 md:grid-cols-2">
        <Section className="" title="Made from (inputs)">
          {n.children.length ? <Card className="!p-2"><ul>{n.children.map((k) => { const kn = byId.get(k.id); return <li key={k.id}><Link className="tap flex flex-wrap items-center justify-between gap-x-3 gap-y-1 rounded-lg px-3 py-2 text-base text-accent hover:bg-surface-2" href={nodeHref(c.chain, k.id)}><span className="[overflow-wrap:anywhere]">{k.name}</span>{kn && <span className="flex items-center gap-2 text-sm text-ink-2"><span>{kn.makers} {kn.makers === 1 ? "maker" : "makers"}</span><PriorityBadge priority={kn.priority} /></span>}</Link></li>; })}</ul></Card> : <Muted>None recorded.</Muted>}</Section>
        <Section className="" title="Goes into (parents)">
          {n.parents.length ? <Card className="!p-2"><ul>{n.parents.map((p) => byId.has(p) ? <li key={p}><Link className="tap flex items-center rounded-lg px-3 py-2 text-base text-accent hover:bg-surface-2" href={nodeHref(c.chain, p)}>{byId.get(p)!.name}</Link></li> : <li key={p} className="px-3 py-2 text-ink-2">{p === "L0" ? `Goes into the finished ${c.short} product` : p}</li>)}</ul></Card> : <Muted>None recorded.</Muted>}</Section>
      </div>

      <Section title={`Makers (${makers.length})`}>
        {makers.length ? (<>
          <p className="prose-measure mb-3 text-base text-ink-2">{nConfirmed} of {makers.length} makers confirmed (in a filing or by the company). The rest are leads from research that no one has confirmed yet.</p>
          <Table head={[{ label: "Company" }, { label: "Country" }, { label: "Listing" }, { label: "Market cap", num: true }, { label: "SEC filings say", hint: "Whether an SEC filing also ties the company to this part" }, { label: "What it makes" }, { label: "Source" }]}>
            {makers.map((m, i) => { const x = secFor(m); const weak = !isConfirmed(m.confidence); const fq = m.confidence === "filing" && m.confidence_quote ? m : null; return (
              <tr key={i}>
                <Td first>{m.name}{m.label && <div className="mt-1 text-sm font-normal text-muted">Research row: {m.label}</div>}<div className="mt-1 flex flex-wrap items-center gap-1.5"><Badge title={m.confidence_basis || undefined}>{confidenceLabel(m.confidence)}</Badge></div>
                  {m.conflict && <div className="mt-1 text-sm font-normal text-[var(--high-fg)]">Note: {secExchangeText(m.conflict, m)}</div>}
                  {m.spot_check && !m.conflict && <div className="mt-1 text-sm font-normal text-ink-2">{secExchangeText(m.spot_check, m)}</div>}</Td><Td className={weak ? "text-muted" : undefined}>{m.country}</Td><Td className={"whitespace-nowrap" + (weak ? " text-muted" : "")}>{makerListingText(m, homeByCik.get(cikDigits(m.cik)))}</Td>
                <Td num>{m.market_cap_usd != null ? <>{money(m.market_cap_usd)}<div className="text-sm text-muted">{m.market_cap_date}</div></> : <Muted>n/a</Muted>}</Td>
                <Td className="min-w-[14rem]">{x ? <>{x.hits} sentences{x.quote && <div className="mt-1 border-l-[3px] border-line-strong pl-3 text-ink-2">&ldquo;{x.quote.slice(0, 160)}&rdquo;</div>}<Ext href={x.doc_url}>{x.form || "filing"}</Ext></>
                  : fq ? <>{<div className="border-l-[3px] border-line-strong pl-3 text-ink-2">&ldquo;{fq.confidence_quote!.slice(0, 160)}&rdquo;</div>}<Ext href={fq.confidence_url}>filing</Ext></> : <Muted>nothing found</Muted>}</Td>
                <Td className={`min-w-[14rem] ${weak ? "" : "text-ink-2"}`}>{m.makes || <Muted>&mdash;</Muted>}</Td><Td><Ext href={m.url} /></Td></tr>); })}
          </Table></>
        ) : <Empty>No makers recorded for this step.{n.known_makers.length > 0 && <> Names mentioned so far: {n.known_makers.join("; ")}.</>}</Empty>}
      </Section>

      {!n.links.length && !parts.length && <p className="mt-12 text-base text-muted">No links to other chains and no SEC parts data for this step yet. Build the SEC data with <code>python -m engine.discovery.parts build {c.sector} {c.chain}</code>.</p>}
      {n.links.length > 0 && <Section title="Connected to other chains">
        {n.links.length ? <div className="grid gap-3 md:grid-cols-2">{n.links.map((l, i) => (
          <Card key={i} className="!p-4">
            <div className="flex flex-wrap items-center gap-2"><Link className="lnk font-semibold" href={nodeHref(l.chain, l.node_id)}>{l.name}</Link><ChainTag name={chainName(all, l.chain)} color={chainColor(all, l.chain)} /></div>
            <div className="mt-2 flex flex-wrap gap-1.5"><Badge>{relationText(l.relation)}</Badge>{l.class && <EvidenceBadge cls={l.class} />}</div>
            {l.explanation && <p className="mt-3 text-base text-ink-2">{l.explanation}</p>}<div className="mt-2 text-[0.9375rem]"><Ext href={l.source} /></div></Card>))}</div>
          : <Muted>No links to other chains recorded.</Muted>}
      </Section>}

      {parts.length > 0 && <Section title="Other companies found in SEC filings">
        {parts.length ? parts.map(({ d, p }) => (
          <div key={d.sector + d.chain} className="space-y-5">
            <p className="prose-measure text-[0.9375rem] text-muted">From the parts dataset built {d.generated}. Companies already in the table above are not repeated. A &quot;sentence&quot; is a filing sentence that mentions this part with the company; it counts mentions, not strength. These are keyword matches read by an automated step, not confirmed makers: in a spot check, fewer than half held up when our own research did not also name the company.</p>
            {p!.suppliers.filter((s) => !matched.has(s)).length ? <div className="grid gap-3 lg:grid-cols-2">{p!.suppliers.filter((s) => !matched.has(s)).map((s, i) => { const tk = partsTickerText(withCompanyIdentity(s, d.companies)); return (
              <Card key={i} className="!p-4"><div className="flex flex-wrap items-baseline gap-x-2"><b className="text-lg">{s.name}</b>{tk && <span className="font-medium text-ink-2">{tk}</span>}
                {s.source === "research" && <Badge>research only</Badge>}</div>
                <div className="mt-0.5 text-[0.9375rem] text-muted">{s.hits} sentences{s.cue ? `, ${s.cue}s it` : ""}</div>
                {s.quote && <blockquote className="mt-3 border-l-[3px] border-line-strong pl-3 text-base text-ink-2">&ldquo;{s.quote}&rdquo;</blockquote>}
                <div className="mt-2 text-[0.9375rem] text-muted">{s.form} {s.filed} <Ext href={s.doc_url}>{s.source === "edgar" ? "filing" : "research source"}</Ext></div></Card>); })}</div> : <Muted>No further suppliers found.</Muted>}
            {p!.buyers.length > 0 && <div><h3 className="mb-2">Buyers of this part <span className="text-base font-normal text-muted">(customers, not makers)</span></h3>
              <ul className="space-y-1.5 text-base">{p!.buyers.map((b, i) => { const tk = partsTickerText(withCompanyIdentity(b, d.companies)); return <li key={i}>{b.name} {tk && `(${tk})`}, <span className="text-muted">{b.hits} sentences</span> <Ext href={b.doc_url}>filing</Ext></li>; })}</ul></div>}
          </div>))
          : null}
      </Section>}
    </div>
  );
}
