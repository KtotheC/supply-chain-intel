import { Momentum, MomentumFile, MNumber } from "@/lib/data";
import DataTable from "@/components/DataTable";
import { tableView, type Col, type Query, type Row } from "@/lib/table";
import { Badge, Callout, Card, Ext, Section, StatGrid, StatTile } from "@/components/ui";

/* "Are we late on the move?": has the share price already moved to reflect the backlog growth? Private copy only. */

export const CALL_TEXT: Record<string, string> = { early: "Early", mid: "Mid", late: "Late", priced_in: "Priced in", unclear: "Unclear" };
export const CALL_HELP: Record<string, string> = {
  early: "The price has not moved much on the backlog, and consensus sits below what the backlog or the guided run-rate implies.",
  mid: "The price has moved, but consensus or valuation still leave some room.",
  late: "The big move is done: valuation is above the company's own history and consensus already reflects the backlog.",
  priced_in: "The backlog story is fully known and valued: the price has gone nowhere since it became public and consensus matches it.",
  unclear: "Not enough data to make a call.",
};
const STATUS_TEXT: Record<string, string> = { confirmed: "checked", corrected: "corrected by the check", unconfirmed: "one source", not_rechecked: "not re-checked" };
const CALL_ORDER = ["early", "mid", "priced_in", "late", "unclear"];
const RANK: Record<string, number> = { early: 5, mid: 4, priced_in: 3, late: 2, unclear: 1 };
const CONF: Record<string, number> = { high: 3, moderate: 2, low: 1 };
const PRIVATE = "Built from quote sites and search snippets, so it is in the private copy only and never in the public files.";

export const pctS = (v: number | null) => (v == null ? "n/a" : `${v > 0 ? "+" : ""}${(v * 100).toFixed(0)}%`);
const statusNote = (n: MNumber) => [STATUS_TEXT[n.status] || n.status.replace(/_/g, " "), n.note].filter(Boolean).join(". ");
const day = (s: string) => (/^\d{4}-\d{2}-\d{2}/.test(s) ? s.slice(0, 10) : s);
export const priceText = (c: Momentum) => (c.price.value == null ? "n/a" : c.price.value.toLocaleString("en-US", { maximumFractionDigits: 2 }));

/** The section on the backlog page: counts, the overall answer and one row per company. Renders nothing without the private file. */
export function MomentumSection({ data, linkable, query }: { data: MomentumFile | null; linkable: Set<string>; query: Query }) {
  if (!data || !data.companies.length) return null;
  const rows: Row[] = data.companies.map((c) => ({ id: c.ticker, cells: {
    name: { v: c.name, t: c.name, sub: c.ticker, href: linkable.has(c.ticker) ? `/backlog/${encodeURIComponent(c.ticker)}` : undefined },
    call: { v: RANK[c.call] ?? 0, t: CALL_TEXT[c.call] || c.call, badge: CALL_TEXT[c.call] || c.call, badgeTitle: CALL_HELP[c.call] },
    conf: { v: CONF[c.confidence] ?? 0, t: c.confidence },
    y1: { v: c.change_1y.value, t: pctS(c.change_1y.value), title: [c.change_1y_basis, statusNote(c.change_1y)].filter(Boolean).join(" ") },
    high: { v: c.pct_from_high.value, t: pctS(c.pct_from_high.value), title: statusNote(c.pct_from_high) },
    since: { v: c.since.value, t: c.since.value == null ? "n/a" : pctS(c.since.value), sub: c.since.date ? `${c.since.value == null ? "first public" : "since"} ${day(c.since.date)}` : undefined, title: [c.since.event, statusNote(c.since)].filter(Boolean).join(" ") },
    hist: { v: c.vs_history.label, t: c.vs_history.label || "n/a", title: c.vs_history.text || undefined },
    price: { v: c.price.value, t: priceText(c), sub: c.price.date || day(c.price_date_text) || undefined, title: statusNote(c.price) },
  } }));
  const cols: Col[] = [
    { key: "name", label: "Company", sticky: true },
    { key: "call", label: "Call", num: true, pill: true, hint: "Early, Mid, Late, Priced in or Unclear. Hover a call for what it means." },
    { key: "conf", label: "Confidence", num: true, hint: "How far the numbers behind the call could be checked" },
    { key: "y1", label: "1 year", num: true, hint: "Share price change over about 12 months, split-adjusted. Hover for the start price used." },
    { key: "high", label: "From 52-week high", num: true, hint: "How far the price is below its high of the past year" },
    { key: "since", label: "Since backlog became public", num: true, hint: "Price change since the close just before the filing or release that first showed the backlog jump" },
    { key: "hist", label: "Valuation vs own history", hint: "Today's multiples against the company's own 3-5 year history. Hover for the figures." },
    { key: "price", label: "Price", num: true, hint: "Latest close found, with its date. Hover for whether a second source confirmed it." },
  ];
  return (
    <Section title="Late on the move?" className="mt-10" id="late-on-the-move"
      lede={`For the companies that pass the screen: has the share price already moved to reflect the backlog growth? Dated ${data.as_of || data.generated}. ${PRIVATE}`}>
      <StatGrid>
        {CALL_ORDER.filter((k) => data.counts[k]).map((k) => <StatTile key={k} label={CALL_TEXT[k]} value={data.counts[k]} note={CALL_HELP[k]} />)}
      </StatGrid>
      {data.overall && <Card className="mt-4"><p className="prose-measure text-lg leading-relaxed">{data.overall}</p></Card>}
      <div className="mt-4"><DataTable view={tableView(rows, cols, query, { id: "late-on-the-move-table", name: "the price-move calls", path: "/backlog", prefix: "m_", searchKeys: ["name"], defaultSort: "call", empty: "No companies." })} /></div>
      {data.method && <Card className="mt-4"><p className="prose-measure text-base text-ink-2"><span className="font-medium text-ink">How it was checked. </span>{data.method}</p></Card>}
      <div className="mt-4"><Callout>Most prices are a few days old and many have one source; hover a number to see which. Research output, not investment advice.</Callout></div>
    </Section>);
}

function More({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <details className="group mt-3 rounded-xl border border-line bg-surface px-4 py-3">
      <summary className="cursor-pointer select-none text-base font-semibold text-ink">{title}</summary>
      <div className="mt-3">{children}</div>
    </details>);
}

/** The section on a company page. */
export function MomentumDetail({ c, asOf }: { c: Momentum | null; asOf: string }) {
  if (!c) return null;
  const changed = c.first_call && c.first_call !== c.call ? `First researcher said ${CALL_TEXT[c.first_call] || c.first_call}; changed after the checks.` : "";
  const field = (k: string, v: string) => v ? <div key={k}><dt className="font-semibold text-ink">{k}</dt><dd className="prose-measure text-ink-2">{v}</dd></div> : null;
  return (
    <Section title={`Late on the move? ${CALL_TEXT[c.call] || c.call}`} lede={`Has the share price already moved to reflect the backlog growth? Dated ${asOf}. ${PRIVATE}`} id="late-on-the-move">
      <Card>
        <div className="flex flex-wrap gap-2"><Badge title={CALL_HELP[c.call]}>{CALL_TEXT[c.call] || c.call}</Badge><Badge title="How far the numbers behind the call could be checked">Confidence: {c.confidence}</Badge>
          {c.check.status && c.check.status !== "none" && <Badge title={c.check.reason}>Second check: {c.check.status}</Badge>}</div>
        {c.one_line && <p className="prose-measure mt-3 text-lg leading-relaxed">{c.one_line}</p>}
        {changed && <p className="mt-2 text-base text-ink-2">{changed}</p>}
        <div className="mt-4">
          <StatGrid>
            <StatTile label="Price" value={priceText(c)} note={`${c.price.date || day(c.price_date_text) || "date n/a"}; ${statusNote(c.price)}`} />
            <StatTile label="1 year" value={pctS(c.change_1y.value)} note={statusNote(c.change_1y)} />
            <StatTile label="From 52-week high" value={pctS(c.pct_from_high.value)} note={`high ${c.high_52w.value ?? "n/a"}; ${statusNote(c.high_52w)}`} />
            <StatTile label="Since backlog became public" value={pctS(c.since.value)} note={`${c.since.date ? `since ${day(c.since.date)}; ` : ""}${statusNote(c.since)}`} />
          </StatGrid>
        </div>
        {c.vs_history.label && <p className="prose-measure mt-4 text-base"><span className="font-medium text-ink">Valuation against its own history: {c.vs_history.label}. </span><span className="text-ink-2">{c.vs_history.text}</span></p>}
        {c.backlog_vs_consensus && <p className="prose-measure mt-2 text-base"><span className="font-medium text-ink">Backlog against consensus. </span><span className="text-ink-2">{c.backlog_vs_consensus}</span></p>}
      </Card>
      <More title="Research notes">
        <dl className="grid gap-x-8 gap-y-4 text-base sm:grid-cols-2">
          {field("When the backlog became public", c.since.event)}
          {field("Valuation now", c.valuation_now)}
          {field("Valuation history as found", c.valuation_history)}
          {field("Analyst consensus", c.consensus)}
          {field("Is the story already known?", c.market_awareness)}
          {field("First researcher's reasoning", c.reasoning)}
        </dl>
      </More>
      {(c.check.reason || c.check.corrections.length > 0 || c.resolved.length > 0) && <More title={`What the checks found${c.check.corrections.length ? ` (${c.check.corrections.length} corrections)` : ""}`}>
        {c.check.reason && <p className="prose-measure text-base text-ink-2">{c.check.reason}</p>}
        {c.check.corrections.length > 0 && <ul className="mt-2 list-disc space-y-1.5 pl-5 text-base text-ink-2 marker:text-muted">
          {c.check.corrections.map((x, i) => <li key={i}><span className="font-medium text-ink">{x.field.replace(/_/g, " ")}</span>: {x.new}{x.why ? `. ${x.why}` : ""}</li>)}</ul>}
        {c.resolved.length > 0 && <><h4 className="mt-4 text-base font-semibold text-ink">Resolved by the final review</h4>
          <ul className="mt-1 list-disc space-y-1.5 pl-5 text-base text-ink-2 marker:text-muted">{c.resolved.map((x, i) => <li key={i}><span className="font-medium text-ink">{x.field}</span>: {x.value} {x.effect}</li>)}</ul></>}
        {c.data_problems && <p className="prose-measure mt-3 text-sm text-muted">Data problems: {c.data_problems}</p>}
      </More>}
      {c.sources.length > 0 && <More title={`Sources (${c.sources.length})`}>
        <ul className="space-y-1.5 text-sm text-ink-2">{c.sources.map((s, i) => <li key={i} className="[overflow-wrap:anywhere]">{s.date && <span className="text-muted">{s.date}: </span>}{s.says} {s.url && <Ext href={s.url}>link</Ext>}</li>)}</ul>
      </More>}
    </Section>);
}
