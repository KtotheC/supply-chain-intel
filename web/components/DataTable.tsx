"use client";
import Link from "next/link";
import { useMemo, useState } from "react";

export type Cell = { v: number | string | null; t?: string; href?: string; title?: string; sub?: string; flag?: string };
export type Col = { key: string; label: string; num?: boolean; hint?: string; sticky?: boolean; clip?: boolean };
export type Row = { id: string; cells: Record<string, Cell>; f?: Record<string, number | boolean | null> };
export type Filter = { id: string; label: string; type: "bool"; field: string } | { id: string; label: string; type: "max"; field: string; unit: string; scale: number; note?: string };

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

  return (
    <div>
      <div className="mb-3 flex flex-wrap items-center gap-x-4 gap-y-2 text-sm">
        <input value={q} onChange={(e) => setQ(e.target.value)} placeholder="Search..." className="w-48 rounded border border-slate-300 bg-white px-2 py-1" aria-label="Search" />
        {filters.map((f) => f.type === "bool" ? (
          <label key={f.id} className="flex items-center gap-1.5"><input type="checkbox" checked={!!on[f.id]} onChange={(e) => setOn({ ...on, [f.id]: e.target.checked })} />{f.label}</label>
        ) : (
          <label key={f.id} className="flex items-center gap-1.5">{f.label}
            <input value={max[f.id] || ""} onChange={(e) => setMax({ ...max, [f.id]: e.target.value })} inputMode="decimal" placeholder="any" className="w-20 rounded border border-slate-300 bg-white px-2 py-1" />{f.unit}{f.note && <span className="text-xs text-slate-500">{f.note}</span>}
          </label>
        ))}
        <span className="text-slate-500">{shown.length} of {rows.length}</span>
      </div>
      <p className="mb-1 text-xs text-slate-500 sm:hidden">Swipe sideways to see more columns.</p>
      <div className="overflow-x-auto rounded-lg border border-slate-200 bg-white">
        <table className="min-w-full text-sm">
          <thead className="bg-slate-50 text-left text-xs uppercase tracking-wide text-slate-600">
            <tr>{cols.map((c) => (
              <th key={c.key} title={c.hint} className={`cursor-pointer select-none whitespace-nowrap px-3 py-2 ${c.num ? "text-right" : ""} ${c.sticky ? "sticky left-0 z-10 bg-slate-50" : ""}`}
                onClick={() => { if (sort === c.key) setDesc(!desc); else { setSort(c.key); setDesc(!!c.num); } }}>
                {c.label}{sort === c.key ? (desc ? " ▼" : " ▲") : ""}
              </th>))}</tr>
          </thead>
          <tbody className="divide-y divide-slate-100">
            {shown.slice(0, limit).map((r) => (
              <tr key={r.id} className="hover:bg-slate-50 align-top">
                {cols.map((c) => {
                  const cell = r.cells[c.key]; const t = cell?.t ?? (cell?.v == null ? "" : String(cell.v)); const h = safeHref(cell?.href);
                  return <td key={c.key} title={cell?.title ?? (c.clip ? String(cell?.v ?? "") : undefined)} className={`px-3 py-2 ${c.num ? "text-right tabular-nums whitespace-nowrap" : ""} ${c.sticky ? "sticky left-0 z-10 bg-white" : ""} ${c.clip ? "max-w-[14rem] truncate" : ""}`}>
                    {h ? (h.startsWith("/") ? <Link href={h} className="lnk">{t}</Link> : <a className="lnk" href={h} target="_blank" rel="noopener noreferrer">{t}</a>) : t}
                    {cell?.flag && <span className="ml-1 rounded bg-amber-100 px-1.5 py-0.5 text-xs font-medium text-amber-800">{cell.flag}</span>}
                    {cell?.sub && <div className="mt-1 w-72 whitespace-normal text-xs italic text-slate-600">{cell.sub}</div>}</td>;
                })}
              </tr>))}
            {!shown.length && <tr><td colSpan={cols.length} className="px-3 py-6 text-center text-slate-500">{empty}</td></tr>}
          </tbody>
        </table>
      </div>
      {shown.length > limit && <button className="mt-2 rounded border border-slate-300 bg-white px-3 py-1 text-sm" onClick={() => setLimit(limit + 300)}>Show more ({shown.length - limit} left)</button>}
    </div>
  );
}
