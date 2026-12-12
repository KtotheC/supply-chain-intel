"use client";
import { useEffect, useMemo, useRef, useState } from "react";
import { useRouter } from "next/navigation";
import { forceSimulation, forceLink, forceManyBody, forceCenter, forceCollide } from "d3-force";

export type GNode = { id: string; label: string; chain: string; hub?: boolean; href: string; color: string };
/** weight and href: an overview edge between two chains, drawn thicker for more links, with its count as a link to the pair. */
export type GEdge = { s: string; t: string; hub?: boolean; label?: string; weight?: number; href?: string };
type SN = GNode & { x: number; y: number };

const W = 1000, H = 640;

export default function Graph({ nodes, edges, legend, note, label }: { nodes: GNode[]; edges: GEdge[]; legend: { chain: string; name: string; color: string }[]; note?: string; label?: string }) {
  const router = useRouter();
  const [hover, setHover] = useState<string | null>(null);
  const [tf, setTf] = useState({ k: 1, x: 0, y: 0 });
  const drag = useRef<{ x: number; y: number } | null>(null);
  const box = useRef<HTMLDivElement>(null);
  const svg = useRef<SVGSVGElement>(null);
  const [size, setSize] = useState({ w: 1000, h: 640 });
  useEffect(() => {
    const el = box.current, sv = svg.current; if (!el || !sv) return;
    const measure = () => setSize({ w: sv.clientWidth || el.clientWidth || 1000, h: sv.clientHeight || 640 });
    const ro = new ResizeObserver(measure); ro.observe(el); ro.observe(sv); measure();
    return () => ro.disconnect();
  }, []);
  const width = size.w;
  const up = Math.min(2.6, Math.max(1, W / width));   // keeps labels and dots a readable size when the graph is shrunk onto a phone

  const overview = edges.some((e) => e.weight != null);
  // On a narrow, tall screen the chains-only overview uses a taller drawing area, so the circle fills the box instead of a thin strip.
  const narrow = overview && width < 700;
  const VH = narrow ? Math.max(H, Math.round((W * size.h) / Math.max(1, size.w))) : H;
  const layout = useMemo(() => {
    if (overview) {   // chains only: a fixed circle reads better than a force layout for a handful of dots joined to each other
      const R = narrow ? W / 2 - 90 : Math.min(W, H) / 2 - 90;
      return nodes.map((n, i) => { const a = -Math.PI / 2 + (i * 2 * Math.PI) / Math.max(1, nodes.length); return { ...n, x: W / 2 + R * Math.cos(a), y: VH / 2 + R * Math.sin(a) } as SN; });
    }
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
  }, [nodes, edges, overview, narrow, VH]);
  const pos = new Map(layout.map((n) => [n.id, n]));
  const maxW = Math.max(1, ...edges.map((e) => e.weight ?? 0));
  const hov = hover ? pos.get(hover) : null;
  const near = new Set<string>();
  if (hover) { near.add(hover); edges.forEach((e) => { if (e.s === hover) near.add(e.t); if (e.t === hover) near.add(e.s); }); }

  const halo = { stroke: "var(--surface)", strokeWidth: 4 * up, paintOrder: "stroke" as const, strokeLinejoin: "round" as const };
  return (
    <div ref={box} className="overflow-hidden rounded-xl border border-line bg-surface shadow-card">
      <div className="flex flex-wrap items-center gap-x-4 gap-y-2 border-b border-line px-4 py-3" role="list" aria-label="Chain colours">
        {legend.map((l) => <span role="listitem" key={l.chain} className="flex items-center gap-2 text-[0.9375rem] font-medium text-ink"><span aria-hidden className="inline-block h-3 w-3 rounded-full" style={{ background: l.color }} />{l.name}</span>)}
        <span className="flex items-center gap-2 text-[0.9375rem] text-muted"><span aria-hidden className="inline-block h-4 w-4 rounded-full border-2 border-line-strong" />{note || "large dot = chain, small dot = a part linked across chains"}</span>
      </div>
      <svg ref={svg} role="img" aria-label={label || "Network of chains and the parts that link them. Use the lists below for the same information as text."} viewBox={`0 0 ${W} ${VH}`} className="h-[62vh] min-h-[380px] w-full touch-none select-none bg-surface"
        onWheel={(e) => { const k = Math.min(4, Math.max(0.4, tf.k * (e.deltaY < 0 ? 1.1 : 0.9))); setTf({ ...tf, k }); }}
        onPointerDown={(e) => { drag.current = { x: e.clientX, y: e.clientY }; }}
        onPointerMove={(e) => { if (drag.current) { const dx = e.clientX - drag.current.x, dy = e.clientY - drag.current.y; drag.current = { x: e.clientX, y: e.clientY }; setTf((t) => ({ ...t, x: t.x + dx, y: t.y + dy })); } }}
        onPointerUp={() => { drag.current = null; }} onPointerLeave={() => { drag.current = null; }}>
        <g transform={`translate(${tf.x} ${tf.y}) scale(${tf.k})`}>
          {edges.map((e, i) => {
            const a = pos.get(e.s), b = pos.get(e.t); if (!a || !b) return null;
            const dim = hover && !(near.has(e.s) && near.has(e.t));
            if (e.weight != null) return <line key={i} x1={a.x} y1={a.y} x2={b.x} y2={b.y} style={{ stroke: "var(--muted)" }} strokeWidth={(1.5 + 9 * Math.sqrt(e.weight / maxW)) * up} strokeLinecap="round" opacity={dim ? 0.12 : 0.45} />;
            return <line key={i} x1={a.x} y1={a.y} x2={b.x} y2={b.y} style={{ stroke: e.hub ? "var(--border)" : "var(--muted)" }} strokeWidth={(e.hub ? 1.2 : 1.6) * up} opacity={dim ? 0.12 : e.hub ? 1 : 0.7} />;
          })}
          {layout.map((n) => (
            <circle key={n.id} cx={n.x} cy={n.y} r={(n.hub ? 15 : 6.5) * up} style={{ fill: n.color, stroke: "var(--surface)" }} strokeWidth={2 * up} opacity={hover && !near.has(n.id) ? 0.2 : 1}
              className="cursor-pointer" onMouseEnter={() => setHover(n.id)} onMouseLeave={() => setHover(null)} onClick={() => router.push(n.href)}>
              <title>{n.label}</title>
            </circle>))}
          {edges.map((e, i) => {
            if (e.weight == null) return null;
            const a = pos.get(e.s), b = pos.get(e.t); if (!a || !b) return null;
            const dim = hover && !(near.has(e.s) && near.has(e.t));
            return <text key={"w" + i} x={(a.x + b.x) / 2} y={(a.y + b.y) / 2 + 5 * up} textAnchor="middle" fontSize={(narrow ? 12 : 14) * up} fontWeight={700}
              style={{ fill: "var(--ink)", ...halo }} opacity={dim ? 0.2 : 1} className={e.href ? "cursor-pointer" : ""} onClick={e.href ? () => router.push(e.href!) : undefined}>
              <title>{`${pos.get(e.s)?.label} and ${pos.get(e.t)?.label}: ${e.weight} links. Click to read them.`}</title>{e.weight}</text>;
          })}
          {layout.filter((n) => n.hub).map((n) => {
            // Overview: the name sits outside the circle (above, below or beside the dot), away from the lines.
            // On a narrow screen every name goes above or below its dot, kept inside the box (a rough width estimate is enough here).
            const fs = (narrow ? 13 : 15) * up;
            const dx = n.x - W / 2, dy = n.y - VH / 2, side = overview && !narrow && Math.abs(dy) < (H / 2 - 90) * 0.45;
            const half = (0.3 * fs * n.label.length) + 8;
            const x = side ? n.x + Math.sign(dx) * 22 * up : narrow ? Math.min(W - half, Math.max(half, n.x)) : n.x;
            const y = overview ? (side ? n.y + 5 * up : dy < 0 ? n.y - 22 * up : n.y + 34 * up) : n.y - 20 * up;
            return <text key={"t" + n.id} x={x} y={y} textAnchor={side ? (dx < 0 ? "end" : "start") : "middle"} fontSize={fs} fontWeight={700} style={{ fill: "var(--ink)", ...halo }} pointerEvents="none">{n.label}</text>;
          })}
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
