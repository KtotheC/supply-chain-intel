import { notFound } from "next/navigation";
import { getDeepDives, getChains, getMomentum, money, DDQuote, DDCorrection } from "@/lib/data";
import { identityOf, identityText, notInvestable } from "@/lib/companies";
import { MomentumDetail } from "@/components/Momentum";
import { Badge, Callout, Card, Ext, L, PageHeader, Section, StatGrid, StatTile } from "@/components/ui";

export const dynamic = "force-dynamic";

const REL: Record<string, { t: string; help: string }> = {
  core: { t: "Core", help: "The backlog is mainly for the mapped part or the segment that makes it." },
  significant: { t: "Significant", help: "A real but partial share of the business and backlog is the mapped part." },
  minor: { t: "Minor", help: "The mapped part is a small piece of this company; its backlog mostly reflects other things." },
  unclear: { t: "Unclear", help: "The filings do not say how much of the business is the mapped part." },
};
const STATUS: Record<string, { t: string; help: string }> = {
  confirmed: { t: "Review confirmed", help: "An independent reviewer reopened the filings and agreed with the backlog, part relevance and fundamentals." },
  corrected: { t: "Review found issues", help: "An independent reviewer found something to correct. The corrections are listed below." },
  not_reviewed: { t: "Not reviewed", help: "No independent review ran." },
};
const VIEW: Record<string, string> = { looks_undervalued: "Looks undervalued", fair: "Fairly valued", looks_expensive: "Looks expensive", cannot_tell: "Cannot tell" };
const pct = (v: number | null, sign = false) => (v == null ? "n/a" : `${sign && v > 0 ? "+" : ""}${(v * 100).toFixed(0)}%`);
const xs = (v: number | null) => (v == null ? "n/a" : `${v.toFixed(1)}x`);
const nm = (s: string) => s.replace(/_/g, " ");

function Quotes({ items, label }: { items: DDQuote[]; label: string }) {
  if (!items.length) return null;
  return (
    <div className="mt-4">
      <h4 className="mb-1.5 text-base font-semibold text-ink">{label}</h4>
      <ul className="space-y-2">
        {items.map((q, i) => (
          <li key={i} className="rounded-lg border-l-[3px] border-line-strong bg-surface-2 px-3 py-2 text-base leading-relaxed text-ink-2 [overflow-wrap:anywhere]">
            {q.kind && <span className="mr-1.5 text-sm font-medium text-ink">{nm(q.kind)}:</span>}
            {q.cls && <Badge tone={q.cls}>{nm(q.cls)}</Badge>} {q.text && <span>{q.text} </span>}
            {q.quote && <>&ldquo;{q.quote}&rdquo; </>}{q.date && <span className="text-sm text-muted">({q.date}) </span>}{q.url && <Ext href={q.url}>source</Ext>}
          </li>))}
      </ul>
    </div>);
}

function Corrections({ items }: { items: DDCorrection[] }) {
  if (!items.length) return null;
  return (
    <ul className="mt-2 list-disc space-y-1 pl-5 text-base text-ink-2 marker:text-muted">
      {items.map((c, i) => <li key={i}><span className="font-medium text-ink">{nm(c.field)}</span>: was {c.was || "n/a"}; should be {c.should_be || "n/a"}{c.quote && <> (&ldquo;{c.quote}&rdquo;)</>} {c.url && <Ext href={c.url}>source</Ext>}</li>)}
    </ul>);
}

export default async function DeepDivePage({ params }: { params: Promise<{ ticker: string }> }) {
  const { ticker } = await params;
  const dd = getDeepDives();
  const c = dd.companies.find((x) => x.ticker.toLowerCase() === decodeURIComponent(ticker).toLowerCase());
  if (!c) notFound();
  const { chains } = getChains();
  const cn = (id: string) => chains.find((x) => x.chain === id)?.short || id;
  const b = c.backlog, f = c.fundamentals, r = c.relevance, rv = c.review, v = c.valuation;
  const st = STATUS[rv.status] || STATUS.not_reviewed, rel = REL[r.relevance] || REL.unclear;
  const mo = getMomentum(), m = mo?.companies.find((x) => x.ticker === c.ticker) ?? null;
  // SEC reporting and the equity listing, side by side, each with its filing ("reporting: terminated ...; equity: delisted ...")
  const delisted = notInvestable(c) ? identityText(c) || "SEC identity" : "";
  const ids = identityOf(c), filings = [ids.reporting, ids.listing].filter((x) => x && x.url && /^https:\/\//.test(x.url));

  return (
    <div>
      <PageHeader title={delisted ? `${c.name} (not an investable equity; formerly ${c.ticker})` : `${c.name} (${c.ticker})`} crumbs={[{ label: "Growing backlogs", href: "/backlog" }, { label: c.ticker }]}
        lede="A deep dive: the backlog re-checked in the filings, how much of the business is the mapped part, capacity evidence and the numbers, then an independent review that tried to find what is wrong.">
        <div className="mt-3 flex flex-wrap gap-2">
          <Badge title={st.help}>{st.t}</Badge><Badge title={rel.help}>Part relevance: {rel.t}</Badge>
          {delisted && <Badge title="SEC shows the company not reporting, or its equity class delisted, pending, unresolved or not listed">Not an investable equity</Badge>}
          {c.screen && <Badge>Screen: {c.screen === "fail" ? "not passing" : c.screen}</Badge>}
          {v && <Badge title="After the independent review. Private copy only: built from third-party prices.">{VIEW[v.final_view] || "Cannot tell"}</Badge>}
          {m && <a href="#late-on-the-move" className="no-underline"><Badge title="Has the price already moved to reflect the backlog? Private copy only.">Late on the move? {({ early: "Early", mid: "Mid", late: "Late", priced_in: "Priced in", unclear: "Unclear" } as Record<string, string>)[m.call] || m.call}</Badge></a>}
        </div>
        {delisted && <p className="prose-measure mt-3 text-base text-ink-2"><Badge tone="verified">verified</Badge> Not an investable equity: {delisted}{filings.map((x, i) => <span key={i}> <Ext href={x!.url}>{x!.form || "SEC filing"}</Ext></span>)}. {c.ticker} is not a verified equity ticker today; this deep dive is kept for the record and the company fails the screen.</p>}
      </PageHeader>

      {c.thesis && <Card className="mb-6"><p className="prose-measure text-lg leading-relaxed">{c.thesis}</p>
        {c.parts.length > 0 && <p className="mt-3 text-base text-ink-2">Mapped parts: {c.parts.map((p, i) => <span key={i}>{i > 0 && "; "}<L href={`/chains/${encodeURIComponent(p.chain)}/${encodeURIComponent(p.node_id)}`}>{p.part}</L> ({cn(p.chain)})</span>)}</p>}</Card>}

      <StatGrid>
        <StatTile label="Backlog" value={money(b.value)} note={`${nm(b.measure)}${b.scope ? `, ${b.scope}` : ""}, as of ${b.as_of || "n/a"}`} />
        <StatTile label="Growth over a year" value={pct(b.growth, true)} note={b.prior_value != null ? `from ${money(b.prior_value)} on ${b.prior_as_of || "n/a"}` : "no year-earlier figure"} />
        <StatTile label="Sales, last 12 months" value={money(f.revenue_ttm)} note={f.revenue_growth_ttm != null ? `${pct(f.revenue_growth_ttm, true)} on a year earlier` : "no year-earlier figure"} />
        <StatTile label="Backlog / sales" value={b.value != null && f.revenue_ttm ? `${(b.value / f.revenue_ttm).toFixed(2)}x` : "n/a"} note="years of sales already ordered" />
      </StatGrid>

      <Section title="The backlog, re-checked" className="mt-10">
        <Card>
          <p className="prose-measure text-base text-ink-2"><Badge tone="verified">verified</Badge> {b.quote && <>&ldquo;{b.quote}&rdquo; </>}{b.url && <Ext href={b.url}>filing</Ext>}</p>
          {b.prior_quote && <p className="prose-measure mt-2 text-base text-ink-2"><span className="font-medium text-ink">A year earlier: </span>&ldquo;{b.prior_quote}&rdquo; {b.prior_url && <Ext href={b.prior_url}>filing</Ext>}</p>}
          {b.growth_basis && <p className="prose-measure mt-2 text-base text-ink-2"><Badge tone="calculated">calculated</Badge> {b.growth_basis}</p>}
          {b.next12m_share != null && <p className="mt-2 text-base text-ink-2">About {pct(b.next12m_share)} is expected to ship within 12 months.</p>}
          {b.acquisition_effect && <p className="prose-measure mt-2 text-base text-ink-2"><span className="font-medium text-ink">Acquisitions: </span>{b.acquisition_effect}</p>}
          {b.corrections && <p className="prose-measure mt-2 text-base text-ink-2"><span className="font-medium text-ink">Changes to the screen&apos;s figure: </span>{b.corrections}</p>}
        </Card>
      </Section>

      <Section title={`How much of the business is the mapped part: ${rel.t.toLowerCase()}`} lede={rel.help}>
        <Card>
          <p className="prose-measure text-lg">{r.summary}</p>
          {(r.segment || r.segment_revenue_share != null || r.segment_backlog != null) && <p className="mt-2 text-base text-ink-2">{r.segment && <>Segment: {r.segment}. </>}{r.segment_revenue_share != null && <>Share of sales: {pct(r.segment_revenue_share)}. </>}{r.segment_backlog != null && <>Segment backlog: {money(r.segment_backlog)}.</>}</p>}
          <Quotes items={r.evidence} label="Evidence" />
        </Card>
      </Section>

      <Section title="Capacity and bottlenecks">
        <Card><p className="prose-measure text-lg">{c.capacity.bottleneck_view || "No view recorded."}</p><Quotes items={c.capacity.signals} label="Signals" /></Card>
      </Section>

      <Section title="The numbers from the filings" lede="From the company's own tagged statements on SEC EDGAR (XBRL). Dates show how current each figure is.">
        <Card>
          <dl className="grid gap-x-8 gap-y-3 text-base sm:grid-cols-3">
            {([["Sales, last 12 months", `${money(f.revenue_ttm)}${f.revenue_ttm_end ? ` to ${f.revenue_ttm_end}` : ""}`], ["Gross margin", pct(f.gross_margin_ttm)], ["Operating income, 12 months", money(f.operating_income_ttm)],
              ["EBITDA, 12 months", money(f.ebitda_ttm)], ["Net income, 12 months", money(f.net_income_ttm)], ["Free cash flow, 12 months", money(f.fcf_ttm)],
              ["Cash", `${money(f.cash)}${f.balance_date ? ` (${f.balance_date})` : ""}`], ["Debt", money(f.total_debt)], ["Shares", `${f.shares != null ? f.shares.toLocaleString("en-US") : "n/a"}${f.shares_date ? ` (${f.shares_date})` : ""}`]] as const).map(([k, val]) => (
              <div key={k}><dt className="font-semibold text-ink">{k}</dt><dd className="text-ink-2">{val}</dd></div>))}
          </dl>
          {c.shares_note && <p className="prose-measure mt-3 text-base text-ink-2"><span className="font-medium text-ink">Share change (calculated, the screen&apos;s figure): </span>{c.shares_note}</p>}
          {f.split_or_dilution_note && <p className="prose-measure mt-3 text-base text-ink-2"><span className="font-medium text-ink">Researcher&apos;s note on shares{c.shares_note ? " (not the screen figure)" : ""}: </span>{f.split_or_dilution_note}</p>}
          {f.notes && <p className="prose-measure mt-3 text-base text-ink-2">{f.notes}</p>}
        </Card>
      </Section>

      {c.risks.length > 0 && <Section title="Risks"><Card><Quotes items={c.risks} label="" /></Card></Section>}

      <Section title={st.t} lede="A second researcher, working independently, reopened the filings and tried to refute the deep dive.">
        <Card>
          {([["Backlog", rv.backlog_ok, rv.backlog_issue], ["Part relevance", rv.relevance_ok, rv.relevance_issue], ["Fundamentals", rv.fundamentals_ok, rv.fundamentals_issue]] as const).map(([k, ok, issue]) => (
            <p key={k} className="prose-measure mt-1 text-base text-ink-2"><span className="font-medium text-ink">{k}: </span>{ok === true ? "agreed" : ok === false ? "questioned" : "not checked"}{issue ? `. ${issue}` : ""}</p>))}
          <Corrections items={rv.corrections} />
          {rv.missed_risks.length > 0 && <><h4 className="mt-4 text-base font-semibold text-ink">Risks the deep dive missed</h4><ul className="mt-1 list-disc space-y-1 pl-5 text-base text-ink-2 marker:text-muted">{rv.missed_risks.map((m, i) => <li key={i}>{m}</li>)}</ul></>}
          {rv.notes && <p className="prose-measure mt-3 text-base text-ink-2">{rv.notes}</p>}
        </Card>
      </Section>

      <Section title="Valuation" lede="Built from third-party share prices, so it is kept in the private copy and never in the public files.">
        {v ? (
          <Card>
            <StatGrid>
              <StatTile label="Market cap" value={money(v.market_cap)} note={`price ${v.price ?? "n/a"} on ${v.price_date || "n/a"}`} />
              <StatTile label="EV / sales" value={xs(v.ev_to_sales)} note={`EV ${money(v.ev)}`} />
              <StatTile label="EV / EBITDA" value={xs(v.ev_to_ebitda)} note={`P/E ${xs(v.pe_ttm)} trailing${v.pe_forward != null ? `, ${xs(v.pe_forward)} forward` : ""}`} />
              <StatTile label="Backlog / market cap" value={xs(v.backlog_to_market_cap)} note="orientation only" />
            </StatGrid>
            <p className="prose-measure mt-4 text-base text-ink-2"><span className="font-medium text-ink">Price source: </span>{v.price_source || "n/a"}. {v.market_cap_basis}</p>
            {v.peers && <p className="prose-measure mt-2 text-base text-ink-2"><span className="font-medium text-ink">Peers: </span>{v.peers}</p>}
            <p className="prose-measure mt-3 text-base"><span className="font-medium text-ink">Researcher: {VIEW[v.view] || "Cannot tell"}. </span><span className="text-ink-2">{v.reasoning}</span></p>
            <p className="prose-measure mt-3 text-base"><span className="font-medium text-ink">Reviewer: {VIEW[v.review.corrected_view] || "n/a"} (verdict holds: {v.review.verdict_holds || "n/a"}). </span>
              <span className="text-ink-2">Their price: {v.review.price ?? "n/a"} on {v.review.price_date || "n/a"} ({v.review.price_source || "n/a"}). {v.review.valuation_issue}</span></p>
            <Corrections items={v.review.corrections} />
            {v.sources.length > 0 && <p className="mt-3 text-sm text-muted">Sources: {v.sources.map((s, i) => <span key={i}>{i > 0 && " · "}{s.url ? <Ext href={s.url}>{s.title || "link"}</Ext> : s.title}{s.date ? ` (${s.date})` : ""}</span>)}</p>}
          </Card>
        ) : <Card><p className="text-base text-ink-2">Not in this copy. The valuation snapshot exists only in the private copy, because it uses share prices from third-party sites.</p></Card>}
      </Section>

      <MomentumDetail c={m} asOf={mo?.as_of || mo?.generated || ""} />

      {c.open_questions.length > 0 && <Section title="Open questions"><Card><ul className="list-disc space-y-1 pl-5 text-base text-ink-2 marker:text-muted">{c.open_questions.map((q, i) => <li key={i}>{q}</li>)}</ul></Card></Section>}
      <p className="mt-8 text-sm text-muted">Deep dive dated {c.date || "n/a"}.</p>
      <div className="mt-6"><Callout>Research output, not investment advice. Backlog can be cancelled, delayed or bought; prices move.</Callout></div>
    </div>
  );
}
