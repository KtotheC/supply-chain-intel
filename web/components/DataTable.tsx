"use client";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { useCallback, useEffect, useRef, useState, useTransition } from "react";
import { Badge, Flag, Pager } from "./ui";
import { cellText, hrefWith, param, withChanges, type Cell, type Col, type Query, type TableView } from "@/lib/table";

export type { Cell, Col, Row, Filter, TableView } from "@/lib/table";

const MUTED = new Set(["n/a", "not loaded", "nothing found", "unknown"]);
function safeHref(h?: string) { return h && (h.startsWith("/") || /^https?:\/\//i.test(h)) ? h : undefined; }
const fmt = (n: number) => n.toLocaleString("en-US");

const WEAK_HELP = "The filing mentions this part but does not say the company sells it to others (it may be internal use, a plan, or a mitigation). Read the quote.";
function CellText({ cell }: { cell?: Cell }) {
  const t = cellText(cell); const h = safeHref(cell?.href);
  if (cell?.links?.length) return <ul className="space-y-1">{cell.links.map((l, i) => <li key={i}><Link prefetch={false} href={l.href} title={l.title} className="lnk">{l.t}</Link></li>)}</ul>;
  if (cell?.badges?.length) return <span className="flex flex-wrap gap-1.5">{cell.badges.map((b, i) => b.warn ? <Flag key={i} title={b.title}>{b.t}</Flag> : <Badge key={i} title={b.title}>{b.t}</Badge>)}</span>;
  if (!h) return <>{t}</>;
  return h.startsWith("/") ? <Link prefetch={false} href={h} className="lnk">{t}</Link> : <a className="lnk" href={h} target="_blank" rel="noopener noreferrer">{t}</a>;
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

/** Waits until typing pauses before calling back. */
function useDebounced(fn: (v: string) => void, ms: number) {
  const t = useRef<ReturnType<typeof setTimeout> | null>(null);
  useEffect(() => () => { if (t.current) clearTimeout(t.current); }, []);
  return useCallback((v: string) => { if (t.current) clearTimeout(t.current); t.current = setTimeout(() => fn(v), ms); }, [fn, ms]);
}

/** One page of a table that is sorted, searched, filtered and paged on the server (see lib/table.ts). Every control changes the
 *  address; the server sends back the new page. Sort headings and page links are plain links, so they work without JavaScript. */
export default function DataTable({ view }: { view: TableView }) {
  const { id, path, prefix, query, cols, rows, filters, state, matched, total, page, pages, first, empty, defaultSort, defaultDesc, name } = view;
  const p = param(prefix);
  const router = useRouter();
  const [pending, start] = useTransition();
  // The address as last asked for. Changes build on it, not on the last answer, so a search sent while a ticked filter is still
  // loading keeps that filter. It follows the server again once nothing is loading (back button, a link, the answer itself).
  const cur = useRef<Query>(query);
  useEffect(() => { if (!pending) cur.current = query; }, [query, pending]);
  const go = useCallback((changes: Record<string, string | null>) => {
    const next = withChanges(cur.current, { ...changes, [p.page]: null });
    cur.current = next;
    start(() => router.replace(hrefWith(path, next, {}), { scroll: false }));
  }, [router, path, p.page]);

  // The search and the number boxes keep what is typed; they follow the address when it changes from elsewhere (back button, a link).
  const [q, setQ] = useState(state.q);
  const [max, setMax] = useState<Record<string, string>>(state.max);
  const [on, setOn] = useState<string[]>(state.on);   // ticked filters show at once, before the server answers
  const typing = useRef(false);
  const onKey = state.on.join(","), maxKey = JSON.stringify(state.max);
  useEffect(() => { if (!typing.current && !pending) { setQ(state.q); setMax(JSON.parse(maxKey)); } }, [state.q, maxKey, pending]);
  useEffect(() => { if (!pending) setOn(onKey ? onKey.split(",") : []); }, [onKey, pending]);
  const sendQ = useDebounced(useCallback((v: string) => { typing.current = false; go({ [p.q]: v.trim() || null }); }, [go, p.q]), 350);
  const sendMax = useDebounced(useCallback((v: string) => {
    typing.current = false; const [fid, val] = v.split("\u0000"); go({ [p.max(fid)]: val.trim() || null });
  }, [go, p]), 450);

  const wrap = useRef<HTMLDivElement>(null);
  const [more, setMore] = useState(false);
  const check = useCallback(() => { const el = wrap.current; if (el) setMore(el.scrollLeft + el.clientWidth < el.scrollWidth - 8); }, []);
  useEffect(() => { check(); const el = wrap.current; if (!el) return; const ro = new ResizeObserver(check); ro.observe(el); if (el.firstElementChild) ro.observe(el.firstElementChild); return () => ro.disconnect(); }, [check, rows]);

  const sortHref = (c: Col) => {
    const desc = state.sort === c.key ? !state.desc : !!c.num;
    const isDefault = c.key === defaultSort && desc === defaultDesc;
    return hrefWith(path, query, { [p.sort]: isDefault ? null : c.key, [p.dir]: isDefault ? null : desc ? "desc" : "asc", [p.page]: null }, id);
  };
  const sortTo = (key: string, desc: boolean) => {
    const isDefault = key === defaultSort && desc === defaultDesc;
    go({ [p.sort]: isDefault ? null : key, [p.dir]: isDefault ? null : desc ? "desc" : "asc" });
  };
  const pageHref = (n: number) => hrefWith(path, query, { [p.page]: n > 1 ? String(n) : null }, id);
  const last = first ? first + rows.length - 1 : 0;
  const filtered = matched !== total;
  const counted = matched === 0 ? `No matches (${fmt(total)} in all)` : pages > 1 ? `Showing ${fmt(first)}–${fmt(last)} of ${fmt(matched)}${filtered ? ` matches (${fmt(total)} in all)` : ""}` : filtered ? `${fmt(matched)} of ${fmt(total)}` : `${fmt(total)} ${total === 1 ? "row" : "rows"}`;

  const field = "tap w-full rounded-lg border border-line-strong bg-surface px-3 py-1.5 text-base text-ink placeholder:text-muted sm:min-h-10";
  const chip = (checked: boolean) => `tap inline-flex cursor-pointer select-none items-center gap-2 rounded-full border px-3.5 py-1.5 text-[0.9375rem] font-medium has-[:focus-visible]:outline has-[:focus-visible]:outline-[3px] has-[:focus-visible]:outline-offset-2 has-[:focus-visible]:outline-[var(--focus)] ${checked ? "border-accent bg-accent-soft text-ink" : "border-line-strong bg-surface text-ink-2 hover:border-accent"}`;
  // Without JavaScript the toolbar is a plain form: Enter sends the search and the ticked filters. Other parameters ride along.
  const keep = Object.entries(query).filter(([k]) => ![p.q, p.page, p.f].includes(k) && !filters.some((f) => f.type === "max" && k === p.max(f.id)));
  return (
    <div id={id}>
      <form role="search" method="get" action={`${path}#${id}`} aria-label={`Search and filter ${name}`}
        onSubmit={(e) => { e.preventDefault(); typing.current = false; go({ [p.q]: q.trim() || null }); }}
        className="mb-3 flex flex-wrap items-center gap-x-3 gap-y-3 rounded-xl border border-line bg-surface p-3 shadow-card">
        {keep.map(([k, v]) => <input key={k} type="hidden" name={k} value={v} />)}
        <div className="relative w-full sm:w-64">
          <svg aria-hidden viewBox="0 0 20 20" width="16" height="16" className="pointer-events-none absolute left-3 top-1/2 -translate-y-1/2 text-muted" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round"><circle cx="8.5" cy="8.5" r="5.5" /><path d="m13 13 4 4" /></svg>
          <input name={p.q} value={q} onChange={(e) => { typing.current = true; setQ(e.target.value); sendQ(e.target.value); }} placeholder="Search this table" className={`${field} pl-9`} aria-label={`Search ${name}`} type="search" maxLength={200} />
        </div>
        {filters.map((f) => f.type === "bool" ? (
          <label key={f.id} className={chip(on.includes(f.id))}>
            <input type="checkbox" name={p.f} value={f.id} className="h-4 w-4 accent-[var(--accent)]" checked={on.includes(f.id)}
              onChange={(e) => { const next = e.target.checked ? [...on, f.id] : on.filter((x) => x !== f.id); setOn(next); go({ [p.f]: next.join(",") || null }); }} />{f.label}
          </label>
        ) : (
          <label key={f.id} className="flex flex-wrap items-center gap-2 text-[0.9375rem] font-medium text-ink-2">{f.label}
            <span className="flex items-center gap-1.5">
              <input name={p.max(f.id)} value={max[f.id] || ""} onChange={(e) => { typing.current = true; setMax({ ...max, [f.id]: e.target.value }); sendMax(`${f.id}\u0000${e.target.value}`); }} inputMode="decimal" placeholder="No limit" className={`${field} !w-28`} maxLength={20} />
              <span className="text-muted">{f.unit}</span></span>
            {f.note && <span className="text-sm font-normal text-muted">{f.note}</span>}
          </label>
        ))}
        <button type="submit" className="sr-only">Apply</button>
        {/* Without JavaScript the boxes and ticks do nothing until the form is sent, so show the button. */}
        {filters.length > 0 && <noscript><button type="submit" className="tap rounded-lg border border-line-strong bg-surface px-3 py-1.5 text-[0.9375rem] font-medium text-ink">Apply</button></noscript>}
        <span className="text-[0.9375rem] font-medium tabular-nums text-ink-2 sm:ml-auto" aria-live="polite">{pending ? "Updating…" : counted}</span>
      </form>
      {/* Without JavaScript the phone's sort box cannot act, so plain sort links stand in for it. */}
      <noscript><p className="mb-3 flex flex-wrap gap-x-3 gap-y-1 text-[0.9375rem] sm:hidden"><span className="text-ink-2">Sort by:</span>{cols.map((c) => <a key={c.key} className="lnk" href={sortHref(c)}>{c.label}</a>)}</p></noscript>
      <div className="mb-3 flex items-center gap-2 sm:hidden">
        <label className="flex flex-1 items-center gap-2 text-[0.9375rem] font-medium text-ink-2">Sort by
          <select className={`${field} flex-1`} value={state.sort} onChange={(e) => { const c = cols.find((x) => x.key === e.target.value); if (c) sortTo(c.key, !!c.num); }}>
            {!state.sort && <option value="">(default)</option>}{cols.map((c) => <option key={c.key} value={c.key}>{c.label}</option>)}
          </select></label>
        <button type="button" disabled={!state.sort} className="tap rounded-lg border border-line-strong bg-surface px-3 text-[0.9375rem] font-medium text-ink disabled:opacity-40" onClick={() => sortTo(state.sort, !state.desc)} aria-label={state.desc ? "Sorted high to low, tap to reverse" : "Sorted low to high, tap to reverse"}>{state.desc ? "High to low" : "Low to high"}</button>
      </div>
      <div className={`transition-opacity ${pending ? "opacity-60" : ""}`} aria-busy={pending}>
      <ul className="space-y-3 sm:hidden">
        {rows.map((r) => {
          const firstCol = cols[0], second = cols[1] && !cols[1].num && !cols[1].wide ? cols[1] : undefined;
          const wide = cols.find((c) => c.wide);
          const rest = cols.filter((c) => c !== firstCol && c !== second && c !== wide);
          const small = rest.filter((c) => !c.clip), long = rest.filter((c) => c.clip);
          const wc = wide ? r.cells[wide.key] : undefined;
          return (
            <li key={r.id} className="rounded-xl border border-line bg-surface p-4 shadow-card">
              <div className="flex flex-wrap items-baseline gap-x-2 text-lg font-semibold leading-snug text-ink"><span className="[overflow-wrap:anywhere]"><CellText cell={r.cells[firstCol.key]} /></span>
                {second && r.cells[second.key]?.v ? <span className="text-base font-medium text-ink-2">{cellText(r.cells[second.key])}</span> : null}</div>
              <Under cell={r.cells[firstCol.key]} />
              {wide && wc && <div className="mt-2 text-[0.9375rem]">
                {(wc.badge || wc.flag) && <div className="mb-1 flex flex-wrap items-center gap-1.5">{wc.badge && <Badge title={wc.badgeTitle}>{wc.badge}</Badge>}{wc.flag && (wc.flag === "weak match" ? <Flag title={WEAK_HELP}>Weak match</Flag> : <Flag>{wc.flag}</Flag>)}</div>}
                <div className="text-ink-2"><CellText cell={wc} /></div><Quote cell={wc} weak={wc.flag === "weak match"} /></div>}
              <dl className="mt-3 grid grid-cols-2 gap-x-4 gap-y-2 border-t border-line pt-3 text-[0.9375rem]">
                {small.map((c) => { const cell = r.cells[c.key]; const t = cellText(cell); const muted = !t || MUTED.has(t.toLowerCase());
                  return <div key={c.key}><dt className="text-sm text-muted">{c.label}</dt><dd className={`tabular-nums [overflow-wrap:anywhere] ${muted ? "text-muted" : "font-medium text-ink"}`}>{cell?.links?.length || cell?.badges?.length ? <CellText cell={cell} /> : t || "n/a"}</dd></div>; })}
              </dl>
              {long.map((c) => { const cell = r.cells[c.key]; return cell?.v ? <p key={c.key} className="mt-2 text-sm text-muted"><span className="font-medium text-ink-2">{c.label}: </span>{cell.v}</p> : null; })}
            </li>);
        })}
        {!rows.length && <li className="rounded-xl border border-dashed border-line-strong p-6 text-center text-muted">{empty}</li>}
      </ul>
      <div className="relative hidden sm:block">
      <div ref={wrap} onScroll={check} className={`scroll-x overflow-x-auto rounded-xl border border-line bg-surface shadow-card ${rows.length > 25 ? "max-h-[80vh] overflow-y-auto" : ""}`}>
        <table className="min-w-full border-separate border-spacing-0 text-[0.9375rem] leading-snug">
          <thead>
            <tr>{cols.map((c, ci) => {
              const active = state.sort === c.key;
              return (
                <th key={c.key} scope="col" title={c.hint} aria-sort={active ? (state.desc ? "descending" : "ascending") : "none"}
                  className={`sticky top-0 border-b border-line-strong bg-surface-2 p-0 align-bottom ${c.num ? "min-w-[6.5rem]" : ""} text-[0.8125rem] font-semibold uppercase tracking-wide text-ink-2 ${c.num ? "text-right" : "text-left"} ${ci === 0 ? "left-0 z-30" : "z-20"}`}>
                  <Link prefetch={false} scroll={false} replace href={sortHref(c)}
                    onClick={(e) => { if (e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return; e.preventDefault(); sortTo(c.key, active ? !state.desc : !!c.num); }}
                    className={`tap flex w-full items-center gap-1.5 px-3.5 py-3 text-left leading-tight uppercase tracking-wide hover:text-ink ${c.num ? "justify-end" : "justify-start"} ${active ? "text-ink" : ""}`}>
                    {c.label}
                    <svg aria-hidden viewBox="0 0 10 14" width="9" height="12" className={active ? "text-accent" : "text-line-strong"} fill="currentColor">
                      <path d="M5 0 9.5 5.5h-9Z" opacity={active && !state.desc ? 1 : 0.35} /><path d="M5 14 .5 8.5h9Z" opacity={active && state.desc ? 1 : 0.35} />
                    </svg>
                  </Link>
                </th>);
            })}</tr>
          </thead>
          <tbody>
            {rows.map((r) => (
              <tr key={r.id} className="group align-top">
                {cols.map((c, ci) => {
                  const cell = r.cells[c.key]; const t = cellText(cell);
                  const muted = MUTED.has(t.toLowerCase());
                  const isFirst = ci === 0;
                  const weak = cell?.flag === "weak match";
                  return <td key={c.key} title={cell?.title ?? (c.clip ? String(cell?.v ?? "") : undefined)}
                    className={`border-b border-line px-3.5 py-3.5 group-hover:bg-surface-2 ${c.num ? "text-right tabular-nums whitespace-nowrap" : ""} ${isFirst ? "sticky left-0 z-10 min-w-[9rem] max-w-[10rem] bg-surface font-medium text-ink sm:max-w-[16rem]" : "bg-surface"} ${c.clip ? "max-w-[14rem] truncate" : ""} ${c.wide ? "min-w-[24rem] max-w-[34rem]" : ""} ${muted ? "!text-muted font-normal" : ""}`}>
                    {c.wide && (cell?.flag || cell?.badge) && <div className="mb-1 flex flex-wrap items-center gap-1.5">{cell.badge && <Badge title={cell.badgeTitle}>{cell.badge}</Badge>}{cell.flag && (weak ? <Flag title={WEAK_HELP}>Weak match</Flag> : <Flag>{cell.flag}</Flag>)}</div>}
                    {c.pill && cell?.badge ? <Badge title={cell.badgeTitle}>{cell.badge}</Badge> : <CellText cell={cell} />}
                    {isFirst && <Under cell={cell} />}
                    {!c.wide && cell?.flag && <span className="ml-1.5 inline-block align-middle">{weak ? <Flag title={WEAK_HELP}>Weak match</Flag> : <Flag>{cell.flag}</Flag>}</span>}
                    {cell?.sub && (c.wide ? <Quote cell={cell} weak={weak} /> : <div className="text-sm font-normal text-muted">{cell.sub}</div>)}</td>;
                })}
              </tr>))}
            {!rows.length && <tr><td colSpan={cols.length} className="px-4 py-10 text-center text-muted">{empty}</td></tr>}
          </tbody>
        </table>
      </div>
      {more && <div aria-hidden className="pointer-events-none absolute inset-y-0 right-0 flex w-20 items-end justify-end rounded-r-xl bg-gradient-to-l from-[var(--surface)] to-transparent pb-3 pr-2 text-sm font-medium text-muted"><span className="rounded-md bg-surface px-1.5 py-0.5 shadow-card">more &rarr;</span></div>}
      </div>
      </div>
      <Pager label={`Pages of ${name}`} page={page} pages={pages} prev={page > 1 ? pageHref(page - 1) : undefined} next={page < pages ? pageHref(page + 1) : undefined} />
    </div>
  );
}
