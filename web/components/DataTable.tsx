"use client";
import Link from "next/link";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { Badge, Flag } from "./ui";

export type Cell = { v: number | string | null; t?: string; href?: string; title?: string; sub?: string; flag?: string;
  /** Neutral text badge (a research verdict) and, under the row's first cell, what the company makes plus the evidence it was judged on. */
  badge?: string; badgeTitle?: string; links?: { t: string; href: string; title?: string }[]; badges?: { t: string; title?: string; warn?: boolean }[]; what?: string; says?: string; saysHref?: string };
export type Col = { key: string; label: string; num?: boolean; hint?: string; pill?: boolean; sticky?: boolean; clip?: boolean; wide?: boolean };
export type Row = { id: string; cells: Record<string, Cell>; f?: Record<string, number | boolean | null> };
export type Filter = { id: string; label: string; type: "bool"; field: string } | { id: string; label: string; type: "max"; field: string; unit: string; scale: number; note?: string };

const MUTED = new Set(["n/a", "not loaded", "nothing found", "unknown"]);
function safeHref(h?: string) { return h && (h.startsWith("/") || /^https?:\/\//i.test(h)) ? h : undefined; }

const WEAK_HELP = "The filing mentions this part but does not say the company sells it to others (it may be internal use, a plan, or a mitigation). Read the quote.";
function CellText({ cell, c }: { cell?: Cell; c: Col }) {
  const t = cell?.t ?? (cell?.v == null ? "" : String(cell.v)); const h = safeHref(cell?.href);
  if (cell?.links?.length) return <ul className="space-y-1">{cell.links.map((l, i) => <li key={i}><Link href={l.href} title={l.title} className="lnk">{l.t}</Link></li>)}</ul>;
  if (cell?.badges?.length) return <span className="flex flex-wrap gap-1.5">{cell.badges.map((b, i) => b.warn ? <Flag key={i} title={b.title}>{b.t}</Flag> : <Badge key={i} title={b.title}>{b.t}</Badge>)}</span>;
  if (!h) return <>{t}</>;
  return h.startsWith("/") ? <Link href={h} className="lnk">{t}</Link> : <a className="lnk" href={h} target="_blank" rel="noopener noreferrer">{t}</a>;
}
function Under({ cell }: { cell?: Cell }) {
  if (!cell || (!cell.what && !cell.says)) return null;
  const h = safeHref(cell.saysHref);
  return (
    <div className="mt-1 whitespace-normal text-sm font-normal leading-snug text-ink-2">
      {cell.what && <div><span className="font-medium text-ink">Makes or supplies: </span>{cell.what}</div>}
      {cell.says && <div className="mt-0.5 text-muted">&ldquo;{cell.says}&rdquo;{h && <> <a className="lnk" href={h} target="_blank" rel="noopener noreferrer">source</a></>}</div>}
    </div>);
}
function Quote({ cell, weak }: { cell: Cell; weak: boolean }) {
  if (!cell.sub) return null;
  return <div className={`mt-2 whitespace-normal rounded-lg border-l-[3px] px-3 py-2 text-base font-normal leading-relaxed ${weak ? "border-[var(--warn-bd)] bg-[var(--warn-bg)] text-[var(--warn-fg)]" : "border-line-strong bg-surface-2 text-ink-2"}`}>{cell.sub}</div>;
}

export default function DataTable({ cols, rows, filters = [], searchKeys, defaultSort, defaultDesc = true, empty = "No rows." }: {
  cols: Col[]; rows: Row[]; filters?: Filter[]; searchKeys?: string[]; defaultSort?: string; defaultDesc?: boolean; empty?: string;
}) {
  const [q, setQ] = useState("");
  const [sort, setSort] = useState(defaultSort || "");
  const [desc, setDesc] = useState(defaultDesc);
  const [on, setOn] = useState<Record<string, boolean>>({});
  const [max, setMax] = useState<Record<string, string>>({});
  const [limit, setLimit] = useState(200);
  const wrap = useRef<HTMLDivElement>(null);
  const [more, setMore] = useState(false);
  const check = useCallback(() => { const el = wrap.current; if (el) setMore(el.scrollLeft + el.clientWidth < el.scrollWidth - 8); }, []);
  useEffect(() => { check(); const el = wrap.current; if (!el) return; const ro = new ResizeObserver(check); ro.observe(el); if (el.firstElementChild) ro.observe(el.firstElementChild); return () => ro.disconnect(); }, [check, rows]);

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
              <input value={max[f.id] || ""} onChange={(e) => setMax({ ...max, [f.id]: e.target.value })} inputMode="decimal" placeholder="No limit" className={`${field} !w-28`} />
              <span className="text-muted">{f.unit}</span></span>
            {f.note && <span className="text-sm font-normal text-muted">{f.note}</span>}
          </label>
        ))}
        <span className="text-[0.9375rem] font-medium tabular-nums text-ink-2 sm:ml-auto" aria-live="polite">Showing {shown.length} of {rows.length}</span>
      </div>
      <div className="mb-3 flex items-center gap-2 sm:hidden">
        <label className="flex flex-1 items-center gap-2 text-[0.9375rem] font-medium text-ink-2">Sort by
          <select className={`${field} flex-1`} value={sort} onChange={(e) => { const c = cols.find((x) => x.key === e.target.value); setSort(e.target.value); setDesc(!!c?.num); }}>
            {!sort && <option value="">(default)</option>}{cols.map((c) => <option key={c.key} value={c.key}>{c.label}</option>)}
          </select></label>
        <button type="button" className="tap rounded-lg border border-line-strong bg-surface px-3 text-[0.9375rem] font-medium text-ink" onClick={() => setDesc(!desc)} aria-label={desc ? "Sorted high to low, tap to reverse" : "Sorted low to high, tap to reverse"}>{desc ? "High to low" : "Low to high"}</button>
      </div>
      <ul className="space-y-3 sm:hidden">
        {shown.slice(0, limit).map((r) => {
          const first = cols[0], second = cols[1] && !cols[1].num && !cols[1].wide ? cols[1] : undefined;
          const wide = cols.find((c) => c.wide);
          const rest = cols.filter((c) => c !== first && c !== second && c !== wide);
          const small = rest.filter((c) => !c.clip), long = rest.filter((c) => c.clip);
          const wc = wide ? r.cells[wide.key] : undefined;
          return (
            <li key={r.id} className="rounded-xl border border-line bg-surface p-4 shadow-card">
              <div className="flex flex-wrap items-baseline gap-x-2 text-lg font-semibold leading-snug text-ink"><span className="[overflow-wrap:anywhere]"><CellText cell={r.cells[first.key]} c={first} /></span>
                {second && r.cells[second.key]?.v ? <span className="text-base font-medium text-ink-2">{r.cells[second.key]?.t ?? r.cells[second.key]?.v}</span> : null}</div>
              <Under cell={r.cells[first.key]} />
              {wide && wc && <div className="mt-2 text-[0.9375rem]">
                {(wc.badge || wc.flag) && <div className="mb-1 flex flex-wrap items-center gap-1.5">{wc.badge && <Badge title={wc.badgeTitle}>{wc.badge}</Badge>}{wc.flag && (wc.flag === "weak match" ? <Flag title={WEAK_HELP}>Weak match</Flag> : <Flag>{wc.flag}</Flag>)}</div>}
                <div className="text-ink-2"><CellText cell={wc} c={wide} /></div><Quote cell={wc} weak={wc.flag === "weak match"} /></div>}
              <dl className="mt-3 grid grid-cols-2 gap-x-4 gap-y-2 border-t border-line pt-3 text-[0.9375rem]">
                {small.map((c) => { const cell = r.cells[c.key]; const t = cell?.t ?? (cell?.v == null ? "" : String(cell.v)); const muted = !t || MUTED.has(t.toLowerCase());
                  return <div key={c.key}><dt className="text-sm text-muted">{c.label}</dt><dd className={`tabular-nums [overflow-wrap:anywhere] ${muted ? "text-muted" : "font-medium text-ink"}`}>{t || "n/a"}</dd></div>; })}
              </dl>
              {long.map((c) => { const cell = r.cells[c.key]; return cell?.v ? <p key={c.key} className="mt-2 text-sm text-muted"><span className="font-medium text-ink-2">{c.label}: </span>{cell.v}</p> : null; })}
            </li>);
        })}
        {!shown.length && <li className="rounded-xl border border-dashed border-line-strong p-6 text-center text-muted">{empty}</li>}
      </ul>
      <div className="relative hidden sm:block">
      <div ref={wrap} onScroll={check} className={`scroll-x overflow-x-auto rounded-xl border border-line bg-surface shadow-card ${shown.length > 25 ? "max-h-[80vh] overflow-y-auto" : ""}`}>
        <table className="min-w-full border-separate border-spacing-0 text-[0.9375rem] leading-snug">
          <thead>
            <tr>{cols.map((c, ci) => {
              const active = sort === c.key;
              return (
                <th key={c.key} scope="col" title={c.hint} aria-sort={active ? (desc ? "descending" : "ascending") : "none"}
                  className={`sticky top-0 border-b border-line-strong bg-surface-2 p-0 align-bottom ${c.num ? "min-w-[6.5rem]" : ""} text-[0.8125rem] font-semibold uppercase tracking-wide text-ink-2 ${c.num ? "text-right" : "text-left"} ${ci === 0 ? "left-0 z-30" : "z-20"}`}>
                  <button type="button" onClick={() => { if (sort === c.key) setDesc(!desc); else { setSort(c.key); setDesc(!!c.num); } }}
                    className={`tap flex w-full items-center gap-1.5 px-3.5 py-3 text-left leading-tight uppercase tracking-wide hover:text-ink ${c.num ? "justify-end" : "justify-start"} ${active ? "text-ink" : ""}`}>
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
                  const cell = r.cells[c.key]; const t = cell?.t ?? (cell?.v == null ? "" : String(cell.v));
                  const muted = MUTED.has(t.toLowerCase());
                  const first = ci === 0;
                  const weak = cell?.flag === "weak match";
                  return <td key={c.key} title={cell?.title ?? (c.clip ? String(cell?.v ?? "") : undefined)}
                    className={`border-b border-line px-3.5 py-3.5 group-hover:bg-surface-2 ${c.num ? "text-right tabular-nums whitespace-nowrap" : ""} ${first ? "sticky left-0 z-10 min-w-[9rem] max-w-[10rem] bg-surface font-medium text-ink sm:max-w-[16rem]" : "bg-surface"} ${c.clip ? "max-w-[14rem] truncate" : ""} ${c.wide ? "min-w-[24rem] max-w-[34rem]" : ""} ${muted ? "!text-muted font-normal" : ""}`}>
                    {c.wide && (cell?.flag || cell?.badge) && <div className="mb-1 flex flex-wrap items-center gap-1.5">{cell.badge && <Badge title={cell.badgeTitle}>{cell.badge}</Badge>}{cell.flag && (weak ? <Flag title={WEAK_HELP}>Weak match</Flag> : <Flag>{cell.flag}</Flag>)}</div>}
                    {c.pill && cell?.badge ? <Badge title={cell.badgeTitle}>{cell.badge}</Badge> : <CellText cell={cell} c={c} />}
                    {first && <Under cell={cell} />}
                    {!c.wide && cell?.flag && <span className="ml-1.5 inline-block align-middle">{weak ? <Flag title={WEAK_HELP}>Weak match</Flag> : <Flag>{cell.flag}</Flag>}</span>}
                    {cell?.sub && (c.wide ? <Quote cell={cell} weak={weak} /> : <div className="text-sm font-normal text-muted">{cell.sub}</div>)}</td>;
                })}
              </tr>))}
            {!shown.length && <tr><td colSpan={cols.length} className="px-4 py-10 text-center text-muted">{empty}</td></tr>}
          </tbody>
        </table>
      </div>
      {more && <div aria-hidden className="pointer-events-none absolute inset-y-0 right-0 flex w-20 items-end justify-end rounded-r-xl bg-gradient-to-l from-[var(--surface)] to-transparent pb-3 pr-2 text-sm font-medium text-muted"><span className="rounded-md bg-surface px-1.5 py-0.5 shadow-card">more &rarr;</span></div>}
      </div>
      {shown.length > limit && <button className="tap mt-3 rounded-lg border border-line-strong bg-surface px-4 py-2 text-[0.9375rem] font-medium text-ink hover:border-accent" onClick={() => setLimit(limit + 300)}>Show more ({shown.length - limit} left)</button>}
    </div>
  );
}
