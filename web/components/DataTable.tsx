"use client";
import Link from "next/link";
import { useMemo, useState } from "react";
import { Flag } from "./ui";

export type Cell = { v: number | string | null; t?: string; href?: string; title?: string; sub?: string; flag?: string };
export type Col = { key: string; label: string; num?: boolean; hint?: string; sticky?: boolean; clip?: boolean; wide?: boolean };
export type Row = { id: string; cells: Record<string, Cell>; f?: Record<string, number | boolean | null> };
export type Filter = { id: string; label: string; type: "bool"; field: string } | { id: string; label: string; type: "max"; field: string; unit: string; scale: number; note?: string };

const MUTED = new Set(["n/a", "not loaded", "nothing found", "unknown"]);
function safeHref(h?: string) { return h && (h.startsWith("/") || /^https?:\/\//i.test(h)) ? h : undefined; }

export default function DataTable({ cols, rows, filters = [], searchKeys, defaultSort, defaultDesc = true, empty = "No rows." }: {
  cols: Col[]; rows: Row[]; filters?: Filter[]; searchKeys?: string[]; defaultSort?: string; defaultDesc?: boolean; empty?: string;
}) {
  const [q, setQ] = useState("");
  const [sort, setSort] = useState(defaultSort || "");
  const [desc, setDesc] = useState(defaultDesc);
  const [on, setOn] = useState<Record<string, boolean>>({});
  const [max, setMax] = useState<Record<string, string>>({});
  const [limit, setLimit] = useState(200);

  const shown = useMemo(() => {
    const needle = q.trim().toLowerCase();
    let r = rows.filter((row) => {
      if (needle) {
        const keys = searchKeys || cols.map((c) => c.key);
        if (!keys.some((k) => String(row.cells[k]?.t ?? row.cells[k]?.v ?? "").toLowerCase().includes(needle))) return false;
      }
      for (const f of filters) {
        if (f.type === "bool" && on[f.id] && !row.f?.[f.field]) return false;
        if (f.type === "max" && max[f.id]) {
          const lim = parseFloat(max[f.id]) * f.scale; const v = row.f?.[f.field];
          if (isFinite(lim) && typeof v === "number" && v > lim) return false;   // a company with no figure stays listed
        }
      }
      return true;
    });
    if (sort) {
      r = [...r].sort((a, b) => {
        const x = a.cells[sort]?.v, y = b.cells[sort]?.v;
        if (x == null && y == null) return 0;
        if (x == null) return 1; // blanks always last
        if (y == null) return -1;
        const c = typeof x === "number" && typeof y === "number" ? x - y : String(x).localeCompare(String(y));
        return desc ? -c : c;
      });
    }
    return r;
  }, [rows, q, sort, desc, on, max, cols, filters, searchKeys]);

  const field = "tap w-full rounded-lg border border-line-strong bg-surface px-3 py-1.5 text-base text-ink placeholder:text-muted sm:min-h-10";
  const chip = (checked: boolean) => `tap inline-flex cursor-pointer select-none items-center gap-2 rounded-full border px-3.5 py-1.5 text-[0.9375rem] font-medium has-[:focus-visible]:outline has-[:focus-visible]:outline-[3px] has-[:focus-visible]:outline-offset-2 has-[:focus-visible]:outline-[var(--focus)] ${checked ? "border-accent bg-accent-soft text-ink" : "border-line-strong bg-surface text-ink-2 hover:border-accent"}`;
  return (
    <div>
      <div role="search" className="mb-3 flex flex-wrap items-center gap-x-3 gap-y-3 rounded-xl border border-line bg-surface p-3 shadow-card">
        <div className="relative w-full sm:w-64">
          <svg aria-hidden viewBox="0 0 20 20" width="16" height="16" className="pointer-events-none absolute left-3 top-1/2 -translate-y-1/2 text-muted" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round"><circle cx="8.5" cy="8.5" r="5.5" /><path d="m13 13 4 4" /></svg>
          <input value={q} onChange={(e) => setQ(e.target.value)} placeholder="Search this table" className={`${field} pl-9`} aria-label="Search this table" />
        </div>
        {filters.map((f) => f.type === "bool" ? (
          <label key={f.id} className={chip(!!on[f.id])}>
            <input type="checkbox" className="h-4 w-4 accent-[var(--accent)]" checked={!!on[f.id]} onChange={(e) => setOn({ ...on, [f.id]: e.target.checked })} />{f.label}
          </label>
        ) : (
          <label key={f.id} className="flex flex-wrap items-center gap-2 text-[0.9375rem] font-medium text-ink-2">{f.label}
            <span className="flex items-center gap-1.5">
              <input value={max[f.id] || ""} onChange={(e) => setMax({ ...max, [f.id]: e.target.value })} inputMode="decimal" placeholder="any" className={`${field} !w-24 text-right`} />
              <span className="text-muted">{f.unit}</span></span>
            {f.note && <span className="text-sm font-normal text-muted">{f.note}</span>}
          </label>
        ))}
        <span className="ml-auto text-[0.9375rem] tabular-nums text-muted" aria-live="polite">{shown.length} of {rows.length}</span>
      </div>
      <p className="mb-2 text-sm text-muted sm:hidden">Swipe sideways to see more columns. The first column stays in place.</p>
      <div className="scroll-x max-h-[min(78vh,1000px)] overflow-auto rounded-xl border border-line bg-surface shadow-card">
        <table className="min-w-full border-separate border-spacing-0 text-[0.9375rem] leading-snug">
          <thead>
            <tr>{cols.map((c, ci) => {
              const active = sort === c.key;
              return (
                <th key={c.key} scope="col" title={c.hint} aria-sort={active ? (desc ? "descending" : "ascending") : "none"}
                  className={`sticky top-0 border-b border-line-strong bg-surface-2 p-0 text-[0.8125rem] font-semibold uppercase tracking-wide text-ink-2 ${c.num ? "text-right" : "text-left"} ${ci === 0 ? "left-0 z-30" : "z-20"}`}>
                  <button type="button" onClick={() => { if (sort === c.key) setDesc(!desc); else { setSort(c.key); setDesc(!!c.num); } }}
                    className={`tap flex w-full items-center gap-1.5 whitespace-nowrap px-3.5 py-3 uppercase tracking-wide hover:text-ink ${c.num ? "justify-end" : "justify-start"} ${active ? "text-ink" : ""}`}>
                    {c.label}
                    <svg aria-hidden viewBox="0 0 10 14" width="9" height="12" className={active ? "text-accent" : "text-line-strong"} fill="currentColor">
                      <path d="M5 0 9.5 5.5h-9Z" opacity={active && !desc ? 1 : 0.35} /><path d="M5 14 .5 8.5h9Z" opacity={active && desc ? 1 : 0.35} />
                    </svg>
                  </button>
                </th>);
            })}</tr>
          </thead>
          <tbody>
            {shown.slice(0, limit).map((r) => (
              <tr key={r.id} className="group align-top">
                {cols.map((c, ci) => {
                  const cell = r.cells[c.key]; const t = cell?.t ?? (cell?.v == null ? "" : String(cell.v)); const h = safeHref(cell?.href);
                  const muted = MUTED.has(t.toLowerCase());
                  const first = ci === 0;
                  return <td key={c.key} title={cell?.title ?? (c.clip ? String(cell?.v ?? "") : undefined)}
                    className={`border-b border-line px-3.5 py-3 group-hover:bg-surface-2 ${c.num ? "text-right tabular-nums whitespace-nowrap" : ""} ${first ? "sticky left-0 z-10 min-w-[9rem] max-w-[10rem] bg-surface font-medium text-ink sm:max-w-[18rem]" : "bg-surface"} ${c.clip ? "max-w-[16rem] truncate" : ""} ${c.wide ? "min-w-[22rem]" : ""} ${muted ? "!text-muted font-normal" : ""}`}>
                    {h ? (h.startsWith("/") ? <Link href={h} className="lnk">{t}</Link> : <a className="lnk" href={h} target="_blank" rel="noopener noreferrer">{t}</a>) : t}
                    {cell?.flag && <span className="ml-1.5 inline-block align-middle">{cell.flag === "weak match" ? <Flag title="The filing mentions this part but does not say the company sells it to others (it may be internal use, a plan, or a mitigation). Read the quote.">Weak match</Flag> : <Flag>{cell.flag}</Flag>}</span>}
                    {cell?.sub && (cell.sub.length > 60
                      ? <div className="mt-2 max-w-[26rem] whitespace-normal border-l-[3px] border-line-strong pl-3 text-[0.9375rem] font-normal leading-relaxed text-ink-2">{cell.sub}</div>
                      : <div className="text-sm font-normal text-muted">{cell.sub}</div>)}</td>;
                })}
              </tr>))}
            {!shown.length && <tr><td colSpan={cols.length} className="px-4 py-10 text-center text-muted">{empty}</td></tr>}
          </tbody>
        </table>
      </div>
      {shown.length > limit && <button className="tap mt-3 rounded-lg border border-line-strong bg-surface px-4 py-2 text-[0.9375rem] font-medium text-ink hover:border-accent" onClick={() => setLimit(limit + 300)}>Show more ({shown.length - limit} left)</button>}
    </div>
  );
}
