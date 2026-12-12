import Link from "next/link";
/* No import from lib/data here: client components use this file, and lib/data reads the disk. */
const safeUrl = (u: unknown): string | null => (typeof u === "string" && /^https?:\/\//i.test(u) ? u : null);

/* ================= Page structure ================= */
export type Crumb = { label: string; href?: string };

export function Crumbs({ items }: { items: Crumb[] }) {
  if (!items.length) return null;
  return (
    <nav aria-label="Breadcrumb" className="mb-3 text-[0.9375rem] text-muted">
      <ol className="flex flex-wrap items-center gap-x-2 gap-y-1">
        {items.map((c, i) => (
          <li key={i} className="flex items-center gap-2">
            {i > 0 && <span aria-hidden className="text-line-strong">/</span>}
            {c.href ? <Link href={c.href} className="lnk tap-link">{c.label}</Link> : <span aria-current="page" className="text-ink-2">{c.label}</span>}
          </li>
        ))}
      </ol>
    </nav>
  );
}

/** Every page starts with this: breadcrumbs (deeper pages), a title, one plain-English sentence on what the page answers. */
export function PageHeader({ title, lede, crumbs = [], children }: { title: React.ReactNode; lede?: React.ReactNode; crumbs?: Crumb[]; children?: React.ReactNode }) {
  return (
    <header className="mb-8 border-b border-line pb-6">
      <Crumbs items={crumbs} />
      <h1 className="max-w-4xl">{title}</h1>
      {lede && <p className="prose-measure mt-3 text-lg text-ink-2">{lede}</p>}
      {children && <div className="mt-4">{children}</div>}
    </header>
  );
}
/** Kept for pages that still use the older name. */
export function H1({ children, sub }: { children: React.ReactNode; sub?: React.ReactNode }) { return <PageHeader title={children} lede={sub} />; }

export function Section({ title, lede, children, id, aside, className = "mt-12" }: { className?: string; title: React.ReactNode; lede?: React.ReactNode; children: React.ReactNode; id?: string; aside?: React.ReactNode }) {
  return (
    <section id={id} className={className}>
      <div className="mb-4 flex flex-wrap items-end justify-between gap-x-6 gap-y-1">
        <div><h2>{title}</h2>{lede && <p className="prose-measure mt-1 text-ink-2">{lede}</p>}</div>
        {aside}
      </div>
      {children}
    </section>
  );
}
export function H2({ children }: { children: React.ReactNode }) { return <h2 className="mb-4 mt-12">{children}</h2>; }

export function Card({ children, className = "" }: { children: React.ReactNode; className?: string }) {
  return <div className={`rounded-xl border border-line bg-surface p-5 shadow-card ${className}`}>{children}</div>;
}

/** Key figure: big number, short label, optional one-line note. */
export function StatTile({ label, value, note, color }: { label: string; value: React.ReactNode; note?: React.ReactNode; color?: string }) {
  return (
    <div className="rounded-xl border border-line bg-surface p-4 shadow-card" style={color ? { borderTop: `4px solid ${color}` } : undefined}>
      <div className="text-[0.9375rem] font-medium text-muted">{label}</div>
      <div className="mt-1 text-3xl font-bold leading-tight tracking-tight tabular-nums">{value}</div>
      {note && <div className="mt-1 text-sm text-muted">{note}</div>}
    </div>
  );
}
export function StatGrid({ children }: { children: React.ReactNode }) {
  return <div className="mb-10 grid grid-cols-2 gap-3 sm:gap-4 lg:grid-cols-4">{children}</div>;
}

/* ================= Chain colours ================= */
/** A chain's fixed colour (a CSS variable, so it follows light/dark) as a dot, beside its name. */
export function ChainDot({ color, size = 10 }: { color: string; size?: number }) {
  return <span aria-hidden className="inline-block shrink-0 rounded-full" style={{ width: size, height: size, background: color }} />;
}
export function ChainTag({ name, color, href }: { name: string; color: string; href?: string }) {
  const inner = <><ChainDot color={color} /><span>{name}</span></>;
  const cls = "inline-flex items-center gap-1.5 rounded-full border border-line bg-surface-2 px-2.5 py-0.5 text-sm font-medium text-ink";
  return href ? <Link href={href} className={`${cls} hover:border-line-strong`}>{inner}</Link> : <span className={cls}>{inner}</span>;
}

/* ================= Badges ================= */
const TONE: Record<string, string> = {
  verified: "bg-[var(--ev-verified-bg)] text-[var(--ev-verified-fg)] border-[var(--ev-verified-bd)]",
  calculated: "bg-[var(--ev-calculated-bg)] text-[var(--ev-calculated-fg)] border-[var(--ev-calculated-bd)]",
  projection: "bg-[var(--ev-projection-bg)] text-[var(--ev-projection-fg)] border-[var(--ev-projection-bd)]",
  hypothesis: "bg-[var(--ev-hypothesis-bg)] text-[var(--ev-hypothesis-fg)] border-[var(--ev-hypothesis-bd)]",
  unknown: "bg-transparent text-[var(--ev-unknown-fg)] border-[var(--ev-unknown-bd)] border-dashed",
};
const TONE_ALIAS: Record<string, string> = { management_projection: "projection", estimate: "hypothesis" };
/** Plain-English meaning of each evidence class: shown as a hover note on every badge and in the legend. */
export const CLASS_HELP: Record<string, string> = {
  verified: "Verified: read from a primary source such as a filing, an exchange or the company itself.",
  calculated: "Calculated: worked out from other numbers in the record. Only as good as its inputs.",
  hypothesis: "Hypothesis: a plausible claim that no primary source has confirmed yet. Treat it as a lead, not a fact.",
  estimate: "Estimate: an outside analyst or a rough guess. Check before relying on it.",
  projection: "Management projection: a forecast, usually from company management. It is a hope, not a result.",
  management_projection: "Management projection: a forecast, usually from company management. It is a hope, not a result.",
  unknown: "Unknown: no one has checked this claim.",
};
export const VERDICTS: Record<string, string> = {
  keep: "kept (checked)", keep_flagged: "kept, with a doubt noted", not_checked: "not checked yet", drop: "dropped",
};
export const verdictText = (v?: string | null) => (v ? VERDICTS[v] || v.replace(/_/g, " ") : "");
export function safeDecode(s: string): string | null {
  try { return decodeURIComponent(s); } catch { return null; }
}
const BASE = "inline-flex items-center whitespace-nowrap rounded-md border px-2 py-0.5 text-sm font-medium leading-5";
/** A small label. With `tone` set to an evidence class it takes that class's colour; otherwise it is neutral. */
export function Badge({ children, tone, title }: { children: React.ReactNode; tone?: string; title?: string }) {
  const key = tone ? TONE_ALIAS[tone] || tone : undefined;
  const c = (key && TONE[key]) || (tone ? TONE.unknown : "bg-surface-2 text-ink-2 border-line");
  return <span title={title ?? (tone ? CLASS_HELP[tone] : undefined)} className={`${BASE} ${c}`}>{children}</span>;
}
export function EvidenceBadge({ cls }: { cls: string }) { return <Badge tone={cls}>{cls.replace(/_/g, " ")}</Badge>; }
export function PriorityBadge({ priority }: { priority?: string | null }) {
  if (!priority) return null;
  const c = priority === "high" ? "bg-[var(--high-bg)] text-[var(--high-fg)] border-[var(--high-bd)]"
    : priority === "medium" ? "bg-[var(--ev-projection-bg)] text-[var(--ev-projection-fg)] border-[var(--ev-projection-bd)]" : "bg-surface-2 text-ink-2 border-line";
  return <span className={`${BASE} ${c}`}>{priority} priority</span>;
}
/** Used for flags such as "weak match" that must be noticed. */
export function Flag({ children, title }: { children: React.ReactNode; title?: string }) {
  return (
    <span title={title} className="inline-flex items-center gap-1 rounded-md border border-[var(--warn-bd)] bg-[var(--warn-bg)] px-2 py-0.5 text-sm font-semibold text-[var(--warn-fg)]">
      <svg aria-hidden viewBox="0 0 16 16" width="13" height="13" fill="currentColor"><path d="M8 1.5 15 14H1L8 1.5Zm-.75 4.5v4h1.5V6h-1.5Zm0 5v1.5h1.5V11h-1.5Z" /></svg>{children}
    </span>
  );
}

/* ================= Navigation helpers ================= */
export function PillTabs({ label, items }: { label: string; items: { label: string; href: string; active: boolean; color?: string; count?: number; disabled?: boolean; note?: string }[] }) {
  return (
    <div role="group" aria-label={label} className="flex flex-wrap gap-2">
      {items.map((t) => t.disabled ? (
        <span key={t.href} title={t.note} className="tap inline-flex cursor-not-allowed items-center gap-2 rounded-full border border-dashed border-line-strong px-4 py-2 text-base text-muted">
          {t.color && <span aria-hidden className="inline-block h-2.5 w-2.5 rounded-full opacity-50" style={{ background: t.color }} />}{t.label}<span className="text-sm">not built</span>
        </span>
      ) : (
        <Link key={t.href} href={t.href} aria-current={t.active ? "page" : undefined}
          className={`tap inline-flex items-center gap-2 rounded-full border px-4 py-2 text-base font-medium transition-colors ${t.active
            ? "border-accent bg-accent text-[var(--accent-ink)]" : "border-line-strong bg-surface text-ink hover:border-accent hover:text-accent"}`}>
          {t.color && <span aria-hidden className="inline-block h-2.5 w-2.5 rounded-full ring-2 ring-surface" style={{ background: t.color }} />}
          {t.label}{t.count != null && <span className={`text-sm ${t.active ? "opacity-80" : "text-muted"}`}>{t.count}</span>}
        </Link>
      ))}
    </div>
  );
}

export function Callout({ children, tone = "info" }: { children: React.ReactNode; tone?: "info" | "warn" }) {
  const c = tone === "warn" ? "border-[var(--warn-bd)] bg-[var(--warn-bg)] text-[var(--warn-fg)]" : "border-line bg-surface-2 text-ink-2";
  return <div className={`prose-measure rounded-xl border px-4 py-3 text-base ${c}`}>{children}</div>;
}
export function Ext({ href, children, tap }: { href?: string | null; children?: React.ReactNode; tap?: boolean }) {
  const u = safeUrl(href);
  if (!u) return null;
  return <a className={tap ? "lnk tap-link" : "lnk"} href={u} target="_blank" rel="noopener noreferrer">{children ?? "source"}</a>;
}
export function Empty({ children }: { children: React.ReactNode }) {
  return <div className="prose-measure rounded-xl border border-dashed border-line-strong bg-surface p-6 text-base text-ink-2">{children}</div>;
}
export function Muted({ children }: { children: React.ReactNode }) { return <span className="text-muted">{children}</span>; }
export function L({ href, children }: { href: string; children: React.ReactNode }) { return <Link href={href} className="lnk">{children}</Link>; }
export const enc = encodeURIComponent;

export function TrustLegend() {
  return (
    <details className="mx-auto mt-16 max-w-[1200px] px-4 pb-12 text-base text-ink-2 sm:px-6">
      <summary className="tap cursor-pointer py-2 font-semibold text-ink">How much to trust each claim</summary>
      <ul className="mt-2 space-y-2">
        {["verified", "calculated", "projection", "hypothesis", "unknown"].map((k) => (
          <li key={k} className="flex flex-wrap items-start gap-x-3 gap-y-1"><span className="w-28 shrink-0"><Badge tone={k}>{k === "projection" ? "projection" : k}</Badge></span><span className="min-w-0 flex-1">{CLASS_HELP[k].split(": ")[1]}</span></li>
        ))}
      </ul>
      <p className="prose-measure mt-4">A company&apos;s &quot;checked&quot; status says whether our research was reviewed: &quot;kept&quot; is checked, &quot;kept, with a doubt noted&quot; passed with a caveat, &quot;not checked yet&quot; is a lead. Market values marked n/a are withheld in the public files because the price provider&apos;s licence does not allow republishing them.</p>
    </details>
  );
}

/* ================= Plain tables (server-rendered, not sortable) ================= */
export function Table({ head, children }: { head: { label: string; num?: boolean; hint?: string }[]; children: React.ReactNode }) {
  return (
    <div className="scroll-x max-h-[75vh] overflow-auto rounded-xl border border-line bg-surface shadow-card">
      <table className="min-w-full border-separate border-spacing-0 text-[0.9375rem] leading-snug">
        <thead><tr>{head.map((h, i) => (
          <th key={i} scope="col" title={h.hint} className={`sticky top-0 border-b border-line-strong bg-surface-2 px-3.5 py-3 text-[0.8125rem] font-semibold uppercase tracking-wide text-ink-2 ${h.num ? "text-right" : "text-left"} ${i === 0 ? "left-0 z-30" : "z-20"}`}>{h.label}</th>))}</tr></thead>
        <tbody className="[&_tr:hover_td]:bg-surface-2">{children}</tbody>
      </table>
    </div>
  );
}
export function Td({ children, num, first, className = "" }: { children?: React.ReactNode; num?: boolean; first?: boolean; className?: string }) {
  return <td className={`border-b border-line bg-surface px-3.5 py-3 align-top ${num ? "text-right tabular-nums whitespace-nowrap" : ""} ${first ? "sticky left-0 z-10 min-w-[9rem] max-w-[10rem] font-medium text-ink sm:max-w-[16rem]" : ""} ${className}`}>{children}</td>;
}

/** Previous / Next links and the page number. Plain links: they work without JavaScript and can be shared. */
export function Pager({ label, page, pages, prev, next }: { label: string; page: number; pages: number; prev?: string; next?: string }) {
  if (pages <= 1) return null;
  const btn = "tap inline-flex items-center rounded-lg border border-line-strong bg-surface px-4 py-2 text-[0.9375rem] font-medium text-ink hover:border-accent";
  const off = "inline-flex items-center rounded-lg border border-line px-4 py-2 text-[0.9375rem] font-medium text-muted opacity-60";
  return (
    <nav aria-label={label} className="mt-3 flex flex-wrap items-center gap-3">
      {prev ? <Link prefetch={false} className={btn} href={prev} rel="prev">&larr; Previous</Link> : <span className={off} aria-disabled="true">&larr; Previous</span>}
      <span className="text-[0.9375rem] tabular-nums text-ink-2">Page {page} of {pages}</span>
      {next ? <Link prefetch={false} className={btn} href={next} rel="next">Next &rarr;</Link> : <span className={off} aria-disabled="true">Next &rarr;</span>}
    </nav>);
}
