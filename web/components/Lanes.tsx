"use client";
import { useCallback, useEffect, useRef, useState } from "react";

/** Horizontal scroller for the level lanes: shows a fade and a hint while there is more to the right, and a "back to start" button once scrolled. */
export default function Lanes({ children, levels }: { children: React.ReactNode; levels: number }) {
  const ref = useRef<HTMLDivElement>(null);
  const [more, setMore] = useState(false);
  const [left, setLeft] = useState(false);
  const check = useCallback(() => {
    const el = ref.current; if (!el) return;
    setMore(el.scrollLeft + el.clientWidth < el.scrollWidth - 8); setLeft(el.scrollLeft > 8);
  }, []);
  useEffect(() => {
    check(); const el = ref.current; if (!el) return;
    const ro = new ResizeObserver(check); ro.observe(el); return () => ro.disconnect();
  }, [check]);
  const by = (dir: number) => ref.current?.scrollBy({ left: dir * Math.max(300, (ref.current?.clientWidth || 600) * 0.8), behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
  const btn = "tap rounded-lg border border-line-strong bg-surface px-3 py-1 text-[0.9375rem] font-medium text-ink hover:border-accent disabled:opacity-40";
  return (
    <div>
      <div className="mb-2 flex items-center justify-between gap-3 text-[0.9375rem] text-muted">
        <span>{levels > 1 ? `${levels} levels. ${more ? "Scroll sideways to see deeper inputs." : ""}` : ""}</span>
        <span className="flex gap-2"><button type="button" className={btn} disabled={!left} onClick={() => by(-1)} aria-label="Scroll lanes left">&larr; Back</button><button type="button" className={btn} disabled={!more} onClick={() => by(1)} aria-label="Scroll lanes right">Deeper &rarr;</button></span>
      </div>
      <div className="relative">
        <div ref={ref} onScroll={check} className="scroll-x flex gap-4 overflow-x-auto pb-4" tabIndex={0} role="region" aria-label="Chain levels, scrollable">{children}</div>
        {more && <div aria-hidden className="pointer-events-none absolute inset-y-0 right-0 w-16 bg-gradient-to-l from-[var(--bg)] to-transparent" />}
      </div>
    </div>
  );
}
