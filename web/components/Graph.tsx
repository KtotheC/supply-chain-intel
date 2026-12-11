"use client";
import { useMemo, useRef, useState } from "react";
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

  return (
    <div className="relative rounded-lg border border-slate-200 bg-white">
      <svg viewBox={`0 0 ${W} ${H}`} className="h-[60vh] min-h-[360px] w-full touch-none select-none"
        onWheel={(e) => { const k = Math.min(4, Math.max(0.4, tf.k * (e.deltaY < 0 ? 1.1 : 0.9))); setTf({ ...tf, k }); }}
        onPointerDown={(e) => { drag.current = { x: e.clientX, y: e.clientY }; }}
        onPointerMove={(e) => { if (drag.current) { const dx = e.clientX - drag.current.x, dy = e.clientY - drag.current.y; drag.current = { x: e.clientX, y: e.clientY }; setTf((t) => ({ ...t, x: t.x + dx, y: t.y + dy })); } }}
        onPointerUp={() => { drag.current = null; }} onPointerLeave={() => { drag.current = null; }}>
        <g transform={`translate(${tf.x} ${tf.y}) scale(${tf.k})`}>
          {edges.map((e, i) => {
            const a = pos.get(e.s), b = pos.get(e.t); if (!a || !b) return null;
            const dim = hover && !(near.has(e.s) && near.has(e.t));
            return <line key={i} x1={a.x} y1={a.y} x2={b.x} y2={b.y} stroke={e.hub ? "#e2e8f0" : "#64748b"} strokeWidth={e.hub ? 1 : 1.3} opacity={dim ? 0.1 : 0.8} />;
          })}
          {layout.map((n) => (
            <circle key={n.id} cx={n.x} cy={n.y} r={n.hub ? 14 : 6} fill={n.color} stroke="#fff" strokeWidth={1.5} opacity={hover && !near.has(n.id) ? 0.2 : 1}
              className="cursor-pointer" onMouseEnter={() => setHover(n.id)} onMouseLeave={() => setHover(null)} onClick={() => router.push(n.href)}>
              <title>{n.label}</title>
            </circle>))}
          {layout.filter((n) => n.hub).map((n) => <text key={"t" + n.id} x={n.x} y={n.y - 18} textAnchor="middle" fontSize={13} fontWeight={600} fill="#0f172a" pointerEvents="none">{n.label}</text>)}
          {hov && !hov.hub && <text x={hov.x + 10} y={hov.y - 10} fontSize={12} fill="#0f172a" stroke="#fff" strokeWidth={3} paintOrder="stroke" pointerEvents="none">{hov.label}</text>}
        </g>
      </svg>
      <div className="flex flex-wrap items-center gap-3 border-t border-slate-100 px-3 py-2 text-xs text-slate-600">
        {legend.map((l) => <span key={l.chain} className="flex items-center gap-1"><span className="inline-block h-2.5 w-2.5 rounded-full" style={{ background: l.color }} />{l.name}</span>)}
        <span className="ml-auto">Hover for names, click to open, scroll to zoom, drag to pan.</span>
        <button className="rounded border px-2 py-0.5" onClick={() => setTf({ k: 1, x: 0, y: 0 })}>Reset</button>
      </div>
    </div>
  );
}
