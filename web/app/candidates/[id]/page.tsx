import Link from "next/link";
import { notFound } from "next/navigation";
import { getCandidates, money, fx } from "@/lib/data";
import { Badge, Card, Ext, H1, H2, safeDecode } from "@/components/ui";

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
  return (
    <div>
      <p className="mb-2 text-sm"><Link className="lnk" href="/candidates">Candidates</Link></p>
      <H1 sub={[c.ticker, c.exchange, c.country].filter(Boolean).join(" / ")}>{c.name}</H1>
      <Card className="space-y-2 text-sm leading-relaxed">
        {c.assessment?.situation && <p><b>Situation:</b> {c.assessment.situation}</p>}
        {c.assessment?.summary && <p>{c.assessment.summary}</p>}
        {c.what_it_makes && <p><b>What it makes:</b> {c.what_it_makes}</p>}
        <p className="flex flex-wrap gap-2 text-xs">{comp.strength?.label && <Badge>strength: {comp.strength.label}</Badge>}{c.review?.verdict && <Badge>review: {c.review.verdict}</Badge>}
          <span title={c.market?.market_cap_usd?.basis}>Market cap {money(c.market?.market_cap_usd?.value)}{c.market?.market_cap_usd?.class && <> (<Badge tone={c.market.market_cap_usd.class}>{c.market.market_cap_usd.class}</Badge>{c.market.market_cap_usd.date ? `, ${c.market.market_cap_usd.date}` : ""})</>}, revenue {money(c.total_revenue_usd)}, net income {money(c.net_income_usd)}</span></p>
      </Card>

      {c.market?.market_cap_usd?.basis && <p className="mt-2 text-xs text-slate-500"><b>How the market cap was found:</b> {c.market.market_cap_usd.basis} <Ext href={c.market.market_cap_usd.source} /></p>}

      <H2>Scenarios for 2030</H2>
      <div className="grid gap-3 md:grid-cols-3">
        {["bear", "base", "bull"].map((k) => { const s = scen[k]; const cs = comp.scenarios?.[k]; if (!s) return null; return (
          <Card key={k} className="text-sm"><h3 className="mb-1 font-semibold capitalize">{k} case</h3>
            <p>Revenue {money(s.revenue_2030_usd)}, net margin {s.net_margin_2030 != null ? Math.round(s.net_margin_2030 * 100) + "%" : "n/a"}, net income <b>{money(s.net_income_2030_usd)}</b></p>
            {cs?.eps_2030 != null && <p>EPS about ${fx(cs.eps_2030, 2)}</p>}
            {Array.isArray(cs?.values) && <ul className="mt-1 text-xs text-slate-600">{cs.values.map((v: any, i: number) => <li key={i}>At {v.pe}x earnings: {money(v.equity_value_usd)}{v.per_share_usd != null ? ` (about $${fx(v.per_share_usd, 2)} a share)` : ""}</li>)}</ul>}
            <p className="mt-2 text-slate-700">{s.assumptions}</p></Card>); })}
      </div>

      <H2>What would it take to triple?</H2>
      <Card className="space-y-2 text-sm">
        <p>Base 2030 net income {money(comp.base_net_income_2030_usd)}. To triple the market cap at the multiples tested, the market would need to pay <b>{fx(comp.pe_needed_3x, 1, "x")}</b> earnings, or the company would need about <b>{money(comp.revenue_needed_3x_usd)}</b> of 2030 revenue.</p>
        {comp.rev3_basis && <p className="text-xs text-slate-500">{comp.rev3_basis}</p>}
        {comp.scenarios?.bull?.by_pe && <table className="text-xs"><thead><tr><th className="pr-4 text-left">Bull case at</th><th className="pr-4 text-right">Value</th><th className="text-right">x today&apos;s market cap</th></tr></thead>
          <tbody>{comp.scenarios.bull.by_pe.map((r: any, i: number) => <tr key={i}><td>{r.pe}x earnings</td><td className="pr-4 text-right">{money(r.equity_value_usd)}</td><td className="text-right">{fx(r.multiple_of_market_cap, 2, "x")}</td></tr>)}</tbody></table>}
        {comp.strength?.basis && <p className="text-xs text-slate-500">{comp.strength.basis}</p>}
      </Card>

      <H2>Evidence</H2>
      <div className="space-y-3">
        {Object.entries(ev).map(([cls, items]) => list(items).length > 0 && (
          <Card key={cls}><h3 className="mb-1 flex items-center gap-2 font-semibold"><Badge tone={cls}>{cls}</Badge><span className="text-xs font-normal text-slate-500">{list(items).length} items</span></h3>
            <ul className="list-disc space-y-1 pl-5 text-sm">{list(items).map((t, i) => <li key={i}>{t.replace(/\s*-?\s*https?:\/\/\S+/, "")} <Ext href={urlIn(t)} /></li>)}</ul></Card>))}
      </div>

      {list(c.review?.problems).length > 0 && (<><H2>Problems found in review</H2><Card><ul className="list-disc space-y-1 pl-5 text-sm">{list(c.review?.problems).map((t, i) => <li key={i}>{t}</li>)}</ul></Card></>)}
      {list(c.risks).length > 0 && (<><H2>Risks</H2><Card><ul className="list-disc space-y-1 pl-5 text-sm">{list(c.risks).map((t, i) => <li key={i}>{t}</li>)}</ul></Card></>)}
      {list(c.falsifiers).length > 0 && (<><H2>What would prove this wrong</H2><Card><ul className="list-disc space-y-1 pl-5 text-sm">{list(c.falsifiers).map((t, i) => <li key={i}>{t}</li>)}</ul></Card></>)}
    </div>
  );
}
