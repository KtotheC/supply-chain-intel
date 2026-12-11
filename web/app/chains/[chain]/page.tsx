import Link from "next/link";
import { notFound } from "next/navigation";
import { getChain, chainName, getChains } from "@/lib/data";
import { Badge, Card, Ext, H1, H2, safeDecode } from "@/components/ui";

export const dynamic = "force-dynamic";

export default async function ChainPage({ params }: { params: Promise<{ chain: string }> }) {
  const id = safeDecode((await params).chain);
  const c = id == null ? undefined : getChain(id);
  if (!c) notFound();
  const all = getChains().chains;
  const levels = [...new Set(c.nodes.map((n) => n.level))].sort((a, b) => a - b);
  const prio: Record<string, string> = { high: "bg-red-100 text-red-800", medium: "bg-amber-100 text-amber-800", low: "bg-slate-100 text-slate-600" };
  return (
    <div>
      <H1 sub={c.title}>{c.short}</H1>
      <p className="-mt-3 mb-4 text-sm"><Link className="lnk" href={`/parts?chain=${c.chain}`}>Companies the SEC filings tie to these parts</Link></p>
      {c.walkthrough.length > 0 && <Card className="mb-4 space-y-2 text-sm leading-relaxed">{c.walkthrough.map((p, i) => <p key={i}>{p}</p>)}</Card>}
      <div className="grid gap-4 md:grid-cols-2">
        {c.bottlenecks.length > 0 && <Card><h2 className="mb-2 font-semibold">Bottlenecks</h2><ul className="list-disc space-y-1 pl-5 text-sm">{c.bottlenecks.map((b, i) => <li key={i}>{b}</li>)}</ul></Card>}
        {c.surprises.length > 0 && <Card><h2 className="mb-2 font-semibold">Surprises</h2><ul className="list-disc space-y-1 pl-5 text-sm">{c.surprises.map((b, i) => <li key={i}>{b}</li>)}</ul></Card>}
      </div>
      {c.end_demand && <><H2>End demand</H2><p className="mb-2 text-sm text-slate-600">How much the buyers of the finished product are spending or ordering, which is what pulls on every part below.</p>
        <Card className="text-sm">{typeof c.end_demand === "string" ? <p className="whitespace-pre-line">{c.end_demand}</p> : (
          <ul className="space-y-2">{c.end_demand.map((d, i) => (
            <li key={i}><b>{d.metric}</b>{d.value && <>: {d.value}</>}{d.period && <span className="text-slate-500"> ({d.period})</span>}
              {d.url && <> <Ext href={d.url}>{d.source ? `source: ${d.source.replace(/_/g, " ")}` : "source"}</Ext></>}
              {d.note && <div className="text-xs text-slate-500">{d.note}</div>}</li>))}</ul>)}</Card></>}
      <H2>The chain, level by level</H2>
      <p className="mb-3 text-sm text-slate-600">Level 0 is the finished product. Each step right is a deeper input. Click any card for the detail.</p>
      <div className="flex gap-4 overflow-x-auto pb-4">
        {levels.map((lv) => (
          <div key={lv} className="w-64 shrink-0 space-y-2">
            <div className="sticky left-0 text-xs font-semibold uppercase tracking-wide text-slate-500">Level {lv}</div>
            {c.nodes.filter((n) => n.level === lv).map((n) => (
              <Link key={n.id} href={`/chains/${c.chain}/${n.id}`} className="block rounded-lg border border-slate-200 bg-white p-3 text-sm shadow-sm hover:border-blue-400">
                <div className="font-medium leading-snug">{n.name}</div>
                <div className="mt-1.5 flex flex-wrap items-center gap-1 text-xs text-slate-500">
                  {n.kind && <Badge>{n.kind.replace("_", " ")}</Badge>}
                  {n.priority && <span className={`rounded px-1.5 py-0.5 font-medium ${prio[n.priority] || prio.low}`}>{n.priority}</span>}
                  <span>{n.makers} makers</span>
                  {n.links.length > 0 && <span className="rounded bg-blue-100 px-1.5 py-0.5 font-medium text-blue-800" title={n.links.map((l) => chainName(all, l.chain)).join(", ")}>{n.links.length} links</span>}
                </div>
              </Link>))}
          </div>))}
      </div>
    </div>
  );
}
