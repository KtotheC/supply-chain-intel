import Link from "next/link";
import { notFound } from "next/navigation";
import { getChain, chainName, getChains, chainColor, tickerOf, CONFIDENCE_LEVELS, confidenceLabel, auditSentence } from "@/lib/data";
import { Badge, Card, ChainDot, Ext, PageHeader, PriorityBadge, Section, StatGrid, StatTile, safeDecode } from "@/components/ui";
import Lanes from "@/components/Lanes";

export const dynamic = "force-dynamic";

const LEVEL_NAME = (lv: number) => (lv === 0 ? "End demand" : lv === 1 ? "Systems" : `Inputs, tier ${lv - 1}`);

export default async function ChainPage({ params }: { params: Promise<{ chain: string }> }) {
  const id = safeDecode((await params).chain);
  const c = id == null ? undefined : getChain(id);
  if (!c) notFound();
  const all = getChains().chains;
  const col = chainColor(all, c.chain);
  const levels = [...new Set([0, ...c.nodes.map((n) => n.level)])].sort((a, b) => a - b);   // Level 0 (end demand) always has a lane
  const demand = Array.isArray(c.end_demand) ? c.end_demand : [];
  const tickers = new Set(c.makers.map((m) => tickerOf(m.listing)).filter(Boolean));
  const high = c.nodes.filter((n) => n.priority === "high").length;
  return (
    <div>
      <PageHeader crumbs={[{ label: "Overview", href: "/" }, { label: c.short }]}
        title={<span className="flex items-center gap-3"><ChainDot color={col} size={18} />{c.short}</span>}
        lede={c.title !== c.short ? c.title : "Every part of this supply chain, level by level, and who makes it."}>
        <Link className="lnk tap-link text-base" href={`/parts?chain=${c.chain}`}>Companies the SEC filings tie to these parts</Link>
      </PageHeader>

      <StatGrid>
        <StatTile color={col} label="Parts and materials" value={c.nodes.length} note={`${levels.length} levels, 0 to ${levels[levels.length - 1]}`} />
        <StatTile color={col} label="Makers named" value={c.makers.length} />
        <StatTile color={col} label="Companies with tickers" value={tickers.size} note="listed makers" />
        <StatTile color={col} label="High-priority parts" value={high} note={c.bottlenecks.length ? `${c.bottlenecks.length} named as bottlenecks` : "rated high by the research"} />
      </StatGrid>

      <Section title="How sure are we?" lede="Each maker claim is rated by the best evidence behind it. Unconfirmed does not mean wrong; it means no one has shown it yet.">
        <Card>
          <dl className="grid grid-cols-1 gap-3 sm:grid-cols-3">
            {CONFIDENCE_LEVELS.map((lv) => (
              <div key={lv} className="rounded-lg border border-line bg-surface-2 p-3"><dt className="text-[0.9375rem] text-ink-2">{confidenceLabel(lv)}</dt><dd className="mt-1 text-2xl font-bold tabular-nums text-ink">{c.quality.makers_by_level[lv]}</dd></div>))}
          </dl>
          {c.quality.conflicts > 0 && <p className="mt-3 text-[0.9375rem] text-muted">{c.quality.conflicts} {c.quality.conflicts === 1 ? "claim conflicts" : "claims conflict"} with what an SEC filing says; they are noted on the part pages.</p>}
          {c.quality.audit.length > 0 && <div className="mt-4 border-t border-line pt-3"><h3 className="text-base font-semibold text-ink">What an independent spot check found</h3>
            <ul className="mt-2 list-disc space-y-1 pl-5 text-base text-ink-2">{c.quality.audit.filter((r) => r.kind !== "triage").map((r, i) => <li key={i}>{auditSentence(r, chainName(all, c.chain))}</li>)}</ul>
            <p className="mt-2 text-[0.9375rem] text-muted">Agents re-checked a random sample against company sites, filings and patents. The usual problem is a near miss: the company makes a related grade or product, not the exact part named.</p></div>}
        </Card>
      </Section>

      <Section title="The chain, level by level" lede="Level 0 is what the end customer buys. Each lane to the right is a deeper input. Click any card for the detail.">
        {levels.length > 1 && (
          <nav aria-label="Jump to level" className="mb-3 flex flex-wrap gap-2">
            {levels.map((lv) => <a key={lv} href={`#lvl-${lv}`} className="tap inline-flex items-center rounded-full border border-line-strong bg-surface px-3 py-1 text-[0.9375rem] font-medium text-ink-2 hover:border-accent hover:text-accent">Level {lv}</a>)}
          </nav>)}
        <Lanes levels={levels.length}>
          {levels.map((lv) => {
            const ns = c.nodes.filter((n) => n.level === lv);
            return (
              <section key={lv} id={`lvl-${lv}`} aria-label={`Level ${lv}`} className="w-72 max-w-[85vw] shrink-0 rounded-xl border border-line bg-surface-2 p-3" style={{ borderTop: `4px solid ${col}` }}>
                <header className="mb-3 px-1">
                  <h3 className="text-lg">Level {lv}</h3>
                  <p className="text-[0.9375rem] text-ink-2">{LEVEL_NAME(lv)}{ns.length > 0 && <> <span aria-hidden>·</span> {ns.length} {ns.length === 1 ? "part" : "parts"}</>}</p>
                </header>
                <ul className="space-y-2.5">
                  {lv === 0 && ns.length === 0 && (
                    <li className="rounded-lg border border-line bg-surface p-3.5 shadow-card">
                      <div className="text-base font-semibold leading-snug text-ink">{c.short}: the finished product</div>
                      <div className="mt-2 text-[0.9375rem] text-ink-2">What buyers want pulls on every lane to the right.</div>
                      {demand.length > 0 && <a href="#end-demand" className="lnk tap-link mt-2 text-[0.9375rem]">{demand.length} demand figures below</a>}
                    </li>)}
                  {ns.map((n) => (
                    <li key={n.id}>
                      <Link href={`/chains/${c.chain}/${n.id}`} className="card-link block rounded-lg border border-line bg-surface p-3.5 shadow-card">
                        <div className="text-base font-semibold leading-snug text-ink [overflow-wrap:anywhere]">{n.name}</div>
                        <div className="mt-2 flex flex-wrap items-center gap-1.5">
                          {n.kind && <Badge>{n.kind.replace("_", " ")}</Badge>}
                          <PriorityBadge priority={n.priority} />
                        </div>
                        <div className="mt-2.5 flex flex-wrap items-center justify-between gap-2 text-[0.9375rem] text-ink-2">
                          <span><b className="tabular-nums text-ink">{n.makers}</b> {n.makers === 1 ? "maker" : "makers"}, <b className="tabular-nums text-ink">{n.makers_confirmed}</b> confirmed</span>
                          {n.links.length > 0 && (
                            <span className="inline-flex items-center gap-1.5 rounded-md border border-line bg-surface-2 px-2 py-0.5 text-[0.8125rem] font-medium" title={`Also in: ${[...new Set(n.links.map((l) => chainName(all, l.chain)))].join(", ")}`}>
                              <span aria-hidden className="flex -space-x-1">{[...new Set(n.links.map((l) => l.chain))].slice(0, 3).map((x) => <span key={x} className="h-2.5 w-2.5 rounded-full ring-2 ring-surface-2" style={{ background: chainColor(all, x) }} />)}</span>
                              {n.links.length} {n.links.length === 1 ? "link" : "links"} to other chains
                            </span>)}
                        </div>
                      </Link>
                    </li>))}
                </ul>
              </section>);
          })}
        </Lanes>
      </Section>
      {c.walkthrough.length > 0 && <Section title="How it works"><Card className="space-y-4 text-lg leading-relaxed">{c.walkthrough.map((p, i) => <p key={i} className="prose-measure">{p}</p>)}</Card></Section>}

      {(c.bottlenecks.length > 0 || c.surprises.length > 0) && (
        <div className="mt-12 grid gap-4 md:grid-cols-2">
          {c.bottlenecks.length > 0 && <Card><h2 className="mb-3 !text-xl">Bottlenecks</h2><ul className="list-disc space-y-2 pl-5 marker:text-muted">{c.bottlenecks.map((b, i) => <li key={i}>{b}</li>)}</ul></Card>}
          {c.surprises.length > 0 && <Card><h2 className="mb-3 !text-xl">Surprises</h2><ul className="list-disc space-y-2 pl-5 marker:text-muted">{c.surprises.map((b, i) => <li key={i}>{b}</li>)}</ul></Card>}
        </div>)}

      {c.end_demand && <Section id="end-demand" title="End demand" lede="How much the buyers of the finished product are spending or ordering, which is what pulls on every part in the chain.">
        <Card>{typeof c.end_demand === "string" ? <p className="prose-measure whitespace-pre-line">{c.end_demand}</p> : (() => {
          const item = (d: (typeof demand)[number], i: number) => (
            <li key={i} className="py-4 first:pt-0 last:pb-0 [overflow-wrap:anywhere]"><div className="text-base font-semibold">{d.metric}</div>
              {d.value && <div className="prose-measure text-base text-ink-2">{d.value}{d.period && <span className="text-muted"> ({d.period})</span>}</div>}
              {d.note && <div className="prose-measure mt-1 text-base text-ink-2">{d.note}</div>}
              {d.url && <div className="mt-1"><Ext tap href={d.url}>{d.source ? `Source: ${d.source.replace(/_/g, " ")}` : "Source"}</Ext></div>}</li>);
          return <>
            <ul className="divide-y divide-line">{demand.slice(0, 3).map(item)}</ul>
            {demand.length > 3 && <details className="group mt-2 border-t border-line pt-2">
              <summary className="tap cursor-pointer list-none py-2 font-medium text-accent [&::-webkit-details-marker]:hidden"><span className="group-open:hidden">Show all {demand.length} items</span><span className="hidden group-open:inline">Show fewer</span></summary>
              <ul className="divide-y divide-line">{demand.slice(3).map((d, i) => item(d, i + 3))}</ul></details>}
          </>; })()}</Card></Section>}

    </div>
  );
}
