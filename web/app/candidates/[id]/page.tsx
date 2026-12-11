import { notFound } from "next/navigation";
import { getCandidates, money, fx } from "@/lib/data";
import { Badge, Card, EvidenceBadge, Ext, PageHeader, Section, StatGrid, StatTile, safeDecode } from "@/components/ui";

export const dynamic = "force-dynamic";

const urlIn = (s: string) => s.match(/https?:\/\/[^\s)]+/)?.[0];

export default async function CandidatePage({ params }: { params: Promise<{ id: string }> }) {
  const id = safeDecode((await params).id);
  const c = id == null ? undefined : getCandidates().candidates.find((x) => x.id === id);
  if (!c) notFound();
  const comp = c.computed || {};
  const scen = c.scenarios || {};
  const ev = c.evidence || {};
  const list = (v: unknown): string[] => (Array.isArray(v) ? v.filter((x) => typeof x === "string") : []);
  const mc = c.market?.market_cap_usd;
  const Bullets = ({ items }: { items: string[] }) => <ul className="list-disc space-y-2 pl-5 marker:text-muted">{items.map((t, i) => <li key={i} className="prose-measure">{t}</li>)}</ul>;
  return (
    <div>
      <PageHeader crumbs={[{ label: "Candidates", href: "/candidates" }, { label: c.name }]} title={c.name}
        lede={[c.ticker, c.exchange, c.country].filter(Boolean).join(" / ") || undefined}>
        <div className="flex flex-wrap gap-2">{comp.strength?.label && <Badge>strength: {comp.strength.label}</Badge>}{c.review?.verdict && <Badge>review: {c.review.verdict}</Badge>}</div>
      </PageHeader>

      <div className="prose-measure space-y-4 text-xl leading-relaxed">
        {c.assessment?.situation && <p><b>Situation:</b> {c.assessment.situation}</p>}
        {c.assessment?.summary && <p className="!text-lg text-ink-2">{c.assessment.summary}</p>}
        {c.what_it_makes && <p className="!text-lg"><b>What it makes:</b> {c.what_it_makes}</p>}
      </div>

      <h2 className="sr-only">At a glance</h2>
      <div className="mt-8"><StatGrid>
        <StatTile label="Market cap" value={money(mc?.value)} note={mc?.class ? <span className="inline-flex flex-wrap items-center gap-1.5"><EvidenceBadge cls={mc.class} />{mc.date}</span> : undefined} />
        <StatTile label="Revenue" value={money(c.total_revenue_usd)} />
        <StatTile label="Net income" value={money(c.net_income_usd)} />
        <StatTile label="P/E needed for 3x" value={fx(comp.pe_needed_3x, 1, "x")} note="in 2030, base case" />
      </StatGrid></div>
      {mc?.basis && <p className="prose-measure -mt-4 mb-6 text-[0.9375rem] text-muted"><b className="text-ink-2">How the market cap was found:</b> {mc.basis} <Ext href={mc.source} /></p>}

      <Section title="Scenarios for 2030">
        <div className="grid gap-4 md:grid-cols-3">
          {["bear", "base", "bull"].map((k) => { const s = scen[k]; const cs = comp.scenarios?.[k]; if (!s) return null; return (
            <Card key={k}><h3 className="mb-2 capitalize">{k} case</h3>
              <p className="text-base">Revenue <b>{money(s.revenue_2030_usd)}</b>, net margin <b>{s.net_margin_2030 != null ? Math.round(s.net_margin_2030 * 100) + "%" : "n/a"}</b>, net income <b>{money(s.net_income_2030_usd)}</b></p>
              {cs?.eps_2030 != null && <p className="mt-1 text-base">EPS about ${fx(cs.eps_2030, 2)}</p>}
              {Array.isArray(cs?.values) && <ul className="mt-3 space-y-1 border-t border-line pt-3 text-[0.9375rem] text-ink-2">{cs.values.map((v: any, i: number) => <li key={i}>At {v.pe}x earnings: {money(v.equity_value_usd)}{v.per_share_usd != null ? ` (about $${fx(v.per_share_usd, 2)} a share)` : ""}</li>)}</ul>}
              <p className="mt-3 text-[0.9375rem] text-muted">{s.assumptions}</p></Card>); })}
        </div>
      </Section>

      <Section title="What would it take to triple?">
        <Card className="space-y-3">
          <p className="prose-measure text-lg">Base 2030 net income is {money(comp.base_net_income_2030_usd)}. To triple the market cap at the multiples tested, the market would need to pay <b>{fx(comp.pe_needed_3x, 1, "x")}</b> earnings, or the company would need about <b>{money(comp.revenue_needed_3x_usd)}</b> of 2030 revenue.</p>
          {comp.rev3_basis && <p className="prose-measure text-[0.9375rem] text-muted">{comp.rev3_basis}</p>}
          {comp.scenarios?.bull?.by_pe && <div className="scroll-x overflow-x-auto"><table className="min-w-[24rem] text-base"><thead><tr className="text-left text-[0.8125rem] uppercase tracking-wide text-muted"><th className="py-2 pr-6 font-semibold">Bull case at</th><th className="py-2 pr-6 text-right font-semibold">Value</th><th className="py-2 text-right font-semibold">x today&apos;s market cap</th></tr></thead>
            <tbody className="divide-y divide-line">{comp.scenarios.bull.by_pe.map((r: any, i: number) => <tr key={i}><td className="py-2 pr-6">{r.pe}x earnings</td><td className="py-2 pr-6 text-right tabular-nums">{money(r.equity_value_usd)}</td><td className="py-2 text-right tabular-nums">{fx(r.multiple_of_market_cap, 2, "x")}</td></tr>)}</tbody></table></div>}
          {comp.strength?.basis && <p className="prose-measure text-[0.9375rem] text-muted">{comp.strength.basis}</p>}
        </Card>
      </Section>

      <Section title="Evidence" lede="Grouped by how well each claim is sourced.">
        <div className="space-y-4">
          {Object.entries(ev).map(([cls, items]) => list(items).length > 0 && (
            <Card key={cls}><h3 className="mb-3 flex items-center gap-3"><EvidenceBadge cls={cls} /><span className="text-base font-normal text-muted">{list(items).length} items</span></h3>
              <ul className="divide-y divide-line">{list(items).map((t, i) => <li key={i} className="prose-measure py-2.5 first:pt-0 last:pb-0">{t.replace(/\s*-?\s*https?:\/\/\S+/, "")} <Ext href={urlIn(t)} /></li>)}</ul></Card>))}
        </div>
      </Section>

      {list(c.review?.problems).length > 0 && <Section title="Problems found in review"><Card><Bullets items={list(c.review?.problems)} /></Card></Section>}
      {list(c.risks).length > 0 && <Section title="Risks"><Card><Bullets items={list(c.risks)} /></Card></Section>}
      {list(c.falsifiers).length > 0 && <Section title="What would prove this wrong"><Card><Bullets items={list(c.falsifiers)} /></Card></Section>}
    </div>
  );
}
