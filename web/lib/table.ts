/* Tables that are sorted, searched, filtered and paged on the server. The page sends the browser one page of rows, not the
 * whole list, so long tables stay light on a phone. The table's state lives in the address (?q=...&sort=...&page=...), which
 * keeps every view linkable and working without JavaScript. Pure functions only: this file is used by server pages and by
 * the client table, so it must not import anything that needs Node. */

export type Cell = { v: number | string | null; t?: string; href?: string; title?: string; sub?: string; flag?: string;
  /** Neutral text badge (a research verdict) and, under the row's first cell, what the company makes plus the evidence it was judged on. */
  badge?: string; badgeTitle?: string; links?: { t: string; href: string; title?: string }[]; badges?: { t: string; title?: string; warn?: boolean }[]; what?: string; says?: string; saysHref?: string };
export type Col = { key: string; label: string; num?: boolean; hint?: string; pill?: boolean; sticky?: boolean; clip?: boolean; wide?: boolean };
/** f holds the values filters test. It is used on the server only and is not sent to the browser. */
export type Row = { id: string; cells: Record<string, Cell>; f?: Record<string, number | boolean | null> };
export type Filter = { id: string; label: string; type: "bool"; field: string } | { id: string; label: string; type: "max"; field: string; unit: string; scale: number; note?: string };

/** The page's query string as plain strings (a repeated parameter's values joined with commas). */
export type Query = Record<string, string>;
export type TableState = { q: string; sort: string; desc: boolean; on: string[]; max: Record<string, string>; page: number };
export type TableView = {
  id: string; path: string; prefix: string; query: Query; cols: Col[]; rows: Row[]; filters: Filter[]; state: TableState;
  /** Rows after search and filters; rows in the whole table; this page and the page count; the 1-based number of the first row shown. */
  matched: number; total: number; page: number; pages: number; first: number;
  searchable: boolean; empty: string; defaultSort: string; defaultDesc: boolean;
  /** What the table lists, for labels read aloud ("companies"), so two tables on one page can be told apart. */
  name: string;
};
export type TableOptions = {
  /** The anchor id of the table on the page, also used in page links so the browser lands on the table. */
  id: string;
  /** The page's path, such as "/companies". */
  path: string;
  /** Prefix for this table's parameters, so two tables on one page keep separate state ("" for the page's main table). */
  prefix?: string;
  searchKeys?: string[]; filters?: Filter[]; defaultSort?: string; defaultDesc?: boolean; pageSize?: number; empty?: string;
  /** What the table lists, such as "companies"; used in the search box's label. */
  name?: string;
};

export const PAGE_SIZE = 50;
const MAX_QUERY = 200;

const MAX_KEYS = 24;
/** The parameter names the site uses: a table's own (q, sort, dir, page, f, max_<filter>), optionally behind a short table prefix
 *  such as "p_", and the page-level ones (chain, screen, a, b, ev). Anything else is dropped. */
const KEY = /^(?:[a-z]{1,3}_)?(?:q|sort|dir|page|f|max_[a-z0-9]{1,20}|chain|screen|a|b|ev)$/;

/** Turns Next's searchParams into plain strings. Only the site's own parameter names are kept, at most 24 of them, and values
 *  are capped in length: every kept parameter is echoed into the page's links, so junk in the address must not swell the page. */
export function flatQuery(sp: Record<string, string | string[] | undefined> | undefined): Query {
  const out: Query = {};
  let n = 0;
  for (const [k, v] of Object.entries(sp || {})) {
    const s = Array.isArray(v) ? v.join(",") : v;   // repeated values (ticked filter boxes sent by a plain form) become one list
    if (typeof s !== "string" || s === "" || !KEY.test(k)) continue;
    if (++n > MAX_KEYS) break;
    out[k] = s.slice(0, MAX_QUERY);
  }
  return out;
}

/** The parameter names one table uses. */
export const param = (prefix: string) => ({ q: `${prefix}q`, sort: `${prefix}sort`, dir: `${prefix}dir`, page: `${prefix}page`, f: `${prefix}f`, max: (id: string) => `${prefix}max_${id}` });

/** A link to the same page with some parameters changed. A null or empty value removes the parameter. */
export function hrefWith(path: string, query: Query, changes: Record<string, string | null | undefined>, hash?: string): string {
  const q = new URLSearchParams();
  for (const [k, v] of Object.entries(query)) if (!(k in changes) && v !== "") q.set(k, v);
  for (const [k, v] of Object.entries(changes)) if (v != null && v !== "") q.set(k, v);
  const s = q.toString();
  return `${path}${s ? `?${s}` : ""}${hash ? `#${hash}` : ""}`;
}

/** The query with some parameters changed (a null or empty value removes one). */
export function withChanges(query: Query, changes: Record<string, string | null | undefined>): Query {
  const out: Query = {};
  for (const [k, v] of Object.entries(query)) if (!(k in changes) && v !== "") out[k] = v;
  for (const [k, v] of Object.entries(changes)) if (v != null && v !== "") out[k] = v;
  return out;
}

export function readState(query: Query, cols: Col[], o: Pick<TableOptions, "prefix" | "filters" | "defaultSort" | "defaultDesc">): TableState {
  const p = param(o.prefix || "");
  const keys = new Set(cols.map((c) => c.key));
  const fallback = o.defaultSort && keys.has(o.defaultSort) ? o.defaultSort : "";
  const asked = query[p.sort] || "";
  const sort = keys.has(asked) ? asked : fallback;
  const dir = query[p.dir];
  // No direction given: the default direction for the default column, otherwise numbers high to low and text A to Z.
  const desc = dir === "asc" ? false : dir === "desc" ? true : sort === fallback ? o.defaultDesc ?? true : !!cols.find((c) => c.key === sort)?.num;
  const filters = o.filters || [];
  const bools = new Set(filters.filter((f) => f.type === "bool").map((f) => f.id));
  const on = (query[p.f] || "").split(",").filter((id) => bools.has(id));
  const max: Record<string, string> = {};
  for (const f of filters) if (f.type === "max") { const v = (query[p.max(f.id)] || "").trim(); if (v && isFinite(parseFloat(v))) max[f.id] = v.slice(0, 20); }
  const page = Math.max(1, Math.floor(Number(query[p.page]) || 1));
  return { q: (query[p.q] || "").trim().slice(0, MAX_QUERY), sort, desc, on, max, page };
}

/** The text of a cell, as shown and as searched. */
export const cellText = (cell?: Cell) => cell?.t ?? (cell?.v == null ? "" : String(cell.v));

/** Search, filter and sort all rows; return the requested page. Same rules the browser table used before it moved here. */
export function applyTable(rows: Row[], cols: Col[], st: TableState, o: { searchKeys?: string[]; filters?: Filter[]; pageSize?: number }) {
  const needle = st.q.toLowerCase();
  const keys = o.searchKeys || cols.map((c) => c.key);
  const filters = o.filters || [];
  let r = rows.filter((row) => {
    if (needle && !keys.some((k) => cellText(row.cells[k]).toLowerCase().includes(needle))) return false;
    for (const f of filters) {
      if (f.type === "bool" && st.on.includes(f.id) && !row.f?.[f.field]) return false;
      if (f.type === "max" && st.max[f.id]) {
        const lim = parseFloat(st.max[f.id]) * f.scale; const v = row.f?.[f.field];
        if (isFinite(lim) && typeof v === "number" && v > lim) return false;   // a row with no figure stays listed
      }
    }
    return true;
  });
  if (st.sort) {
    const k = st.sort;
    r = [...r].sort((a, b) => {
      const x = a.cells[k]?.v, y = b.cells[k]?.v;
      if (x == null && y == null) return 0;
      if (x == null) return 1;   // blanks always last
      if (y == null) return -1;
      const c = typeof x === "number" && typeof y === "number" ? x - y : String(x).localeCompare(String(y));
      return st.desc ? -c : c;
    });
  }
  const size = Math.max(1, o.pageSize || PAGE_SIZE);
  const pages = Math.max(1, Math.ceil(r.length / size));
  const page = Math.min(st.page, pages);
  const start = (page - 1) * size;
  return { rows: r.slice(start, start + size), matched: r.length, total: rows.length, page, pages, first: r.length ? start + 1 : 0 };
}

/** Everything the table component needs for one page, worked out on the server from all the rows and the address. */
export function tableView(rows: Row[], cols: Col[], query: Query, o: TableOptions): TableView {
  const filters = o.filters || [];
  const state = readState(query, cols, o);
  const v = applyTable(rows, cols, state, { searchKeys: o.searchKeys, filters, pageSize: o.pageSize });
  return {
    id: o.id, path: o.path, prefix: o.prefix || "", query, cols, filters, state: { ...state, page: v.page },
    rows: v.rows.map(({ id, cells }) => ({ id, cells })),   // the filter values stay on the server
    matched: v.matched, total: v.total, page: v.page, pages: v.pages, first: v.first,
    searchable: true, empty: o.empty || "No rows.", defaultSort: o.defaultSort || "", defaultDesc: o.defaultDesc ?? true,
    name: o.name || "this table",
  };
}
