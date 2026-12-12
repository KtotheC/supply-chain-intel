"use client";
import { useEffect, useMemo, useRef, useState } from "react";
import { useRouter } from "next/navigation";
import { forceSimulation, forceLink, forceManyBody, forceCenter, forceCollide } from "d3-force";

export type GNode = { id: string; label: string; chain: string; hub?: boolean; href: string; color: string };
export type GEdge = { s: string; t: string; hub?: boolean; label?: string };
type SN = GNode & { x: number; y: number };

const W = 1000, H = 640;

export default function Graph({ nodes, edges, legend }: { nodes: GNode[]; edges: GEdge[]; legend: { chain: string; name: string; color: string }[] }) {
  const router = useRouter();
  const [hover, setHover] = useState<string | null>(null);
  const [tf, setTf] = useState({ k: 1, x: 0, y: 0 });
  const drag = useRef<{ x: number; y: number } | null>(null);
  const box = useRef<HTMLDivElement>(null);
  const [width, setWidth] = useState(1000);
  useEffect(() => {
    const el = box.current; if (!el) return;
    const ro = new ResizeObserver(() => setWidth(el.clientWidth || 1000)); ro.observe(el); setWidth(el.clientWidth || 1000);
    return () => ro.disconnect();
  }, []);
  const up = Math.min(2.6, Math.max(1, W / width));   // keeps labels and dots a readable size when the graph is shrunk onto a phone

  const layout = useMemo(() => {
    const ns: SN[] = nodes.map((n, i) => ({ ...n, x: W / 2 + Math.cos(i) * 200, y: H / 2 + Math.sin(i) * 200 }));
    const links = edges.map((e) => ({ source: e.s, target: e.t, hub: e.hub }));
    const sim = forceSimulation(ns as any)
      .force("link", forceLink(links as any).id((d: any) => d.id).distance((l: any) => (l.hub ? 60 : 110)).strength((l: any) => (l.hub ? 0.8 : 0.3)))
      .force("charge", forceManyBody().strength(-90))
      .force("center", forceCenter(W / 2, H / 2))
      .force("collide", forceCollide(9))
      .stop();
    for (let i = 0; i < 300; i++) sim.tick();
    return ns;
  }, [nodes, edges]);
  const pos = new Map(layout.map((n) => [n.id, n]));
  const hov = hover ? pos.get(hover) : null;
  const near = new Set<string>();
  if (hover) { near.add(hover); edges.forEach((e) => { if (e.s === hover) near.add(e.t); if (e.t === hover) near.add(e.s); }); }

  const halo = { stroke: "var(--surface)", strokeWidth: 4 * up, paintOrder: "stroke" as const, strokeLinejoin: "round" as const };
  return (
    <div ref={box} className="overflow-hidden rounded-xl border border-line bg-surface shadow-card">
      <div className="flex flex-wrap items-center gap-x-4 gap-y-2 border-b border-line px-4 py-3" role="list" aria-label="Chain colours">
        {legend.map((l) => <span role="listitem" key={l.chain} className="flex items-center gap-2 text-[0.9375rem] font-medium text-ink"><span aria-hidden className="inline-block h-3 w-3 rounded-full" style={{ background: l.color }} />{l.name}</span>)}
        <span className="flex items-center gap-2 text-[0.9375rem] text-muted"><span aria-hidden className="inline-block h-4 w-4 rounded-full border-2 border-line-strong" />large dot = chain, small dot = a part linked across chains</span>
      </div>
      <svg role="img" aria-label="Network of chains and the parts that link them. Use the lists below for the same information as text." viewBox={`0 0 ${W} ${H}`} className="h-[62vh] min-h-[380px] w-full touch-none select-none bg-surface"
        onWheel={(e) => { const k = Math.min(4, Math.max(0.4, tf.k * (e.deltaY < 0 ? 1.1 : 0.9))); setTf({ ...tf, k }); }}
        onPointerDown={(e) => { drag.current = { x: e.clientX, y: e.clientY }; }}
        onPointerMove={(e) => { if (drag.current) { const dx = e.clientX - drag.current.x, dy = e.clientY - drag.current.y; drag.current = { x: e.clientX, y: e.clientY }; setTf((t) => ({ ...t, x: t.x + dx, y: t.y + dy })); } }}
        onPointerUp={() => { drag.current = null; }} onPointerLeave={() => { drag.current = null; }}>
        <g transform={`translate(${tf.x} ${tf.y}) scale(${tf.k})`}>
          {edges.map((e, i) => {
            const a = pos.get(e.s), b = pos.get(e.t); if (!a || !b) return null;
            const dim = hover && !(near.has(e.s) && near.has(e.t));
            return <line key={i} x1={a.x} y1={a.y} x2={b.x} y2={b.y} style={{ stroke: e.hub ? "var(--border)" : "var(--muted)" }} strokeWidth={(e.hub ? 1.2 : 1.6) * up} opacity={dim ? 0.12 : e.hub ? 1 : 0.7} />;
          })}
          {layout.map((n) => (
            <circle key={n.id} cx={n.x} cy={n.y} r={(n.hub ? 15 : 6.5) * up} style={{ fill: n.color, stroke: "var(--surface)" }} strokeWidth={2 * up} opacity={hover && !near.has(n.id) ? 0.2 : 1}
              className="cursor-pointer" onMouseEnter={() => setHover(n.id)} onMouseLeave={() => setHover(null)} onClick={() => router.push(n.href)}>
              <title>{n.label}</title>
            </circle>))}
          {layout.filter((n) => n.hub).map((n) => <text key={"t" + n.id} x={n.x} y={n.y - 20 * up} textAnchor="middle" fontSize={15 * up} fontWeight={700} style={{ fill: "var(--ink)", ...halo }} pointerEvents="none">{n.label}</text>)}
          {hov && !hov.hub && <text x={hov.x + 11 * up} y={hov.y - 10 * up} fontSize={13 * up} fontWeight={500} style={{ fill: "var(--ink)", ...halo }} pointerEvents="none">{hov.label}</text>}
        </g>
      </svg>
      <div className="flex flex-wrap items-center gap-3 border-t border-line px-4 py-2.5 text-[0.9375rem] text-muted">
        <span>Hover for names, click to open, scroll to zoom, drag to pan.</span>
        <button className="tap ml-auto rounded-lg border border-line-strong bg-surface px-3 py-1 font-medium text-ink hover:border-accent" onClick={() => setTf({ k: 1, x: 0, y: 0 })}>Reset view</button>
      </div>
    </div>
  );
}
