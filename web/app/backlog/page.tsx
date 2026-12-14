import { getBacklog, getChains, getDeepDives, getMomentum, chainColor, money, cikKey, BacklogCompany, BacklogQuote, DeepDive } from "@/lib/data";
import { identityText, notInvestable, tickerLabels, type IdentityFields } from "@/lib/companies";
import { MomentumSection } from "@/components/Momentum";
import DataTable from "@/components/DataTable";
import { flatQuery, hrefWith, tableView, type Col, type Row } from "@/lib/table";
import { Badge, Callout, Card, Empty, Ext, PageHeader, Pager, PillTabs, Section, StatGrid, StatTile } from "@/components/ui";

export const dynamic = "force-dynamic";

const SCREEN_LABEL: Record<string, string> = { pass: "Pass", watch: "Watch", fail: "Not passing" };
const SCREEN_HELP: Record<string, string> = {
  pass: "Confirmed supplier, backlog disclosed and growing, covers a real share of a year of sales, no blocking flags. Cancellable orders, a few big customers or dilution can remain and are shown as flags.",
  watch: "Backlog is growing but something needs a closer look (see the reasons and flags).",
  fail: "Does not meet the screen: not an investable equity (not reporting to the SEC, reports not current, or the equity class delisted, pending, unresolved or not listed; checked first), or backlog not disclosed, not growing, or too small next to sales.",
};
const FLAG_HELP: Record<string, string> = {
  acquisition_driven: "Part of the growth may come from buying another company, not from more orders.",
  services_heavy: "A large part of the backlog is services or contracts, not parts.",
  cancellable: "Customers can cancel or reschedule orders, so backlog is softer than it looks.",
  customer_concentration: "A few customers make up most of the orders.",
  going_concern: "The filing doubts the company can keep operating.",
  dilution: "Shares outstanding, from two filing cover pages about a year apart, grew more than 10%, so each share owns less.",
  no_current_filings: "The latest annual or quarterly report (10-K, 10-Q, 20-F or 40-F) was filed more than 15 months ago.",
  jump_suspect: "Growth above 200% in a year is more often a definition change or a deal than real demand. Check it.",
  stale: "The latest backlog figure is more than 9 months old.",
  non_usd: "Backlog is not in US dollars, so no ratios are shown.",
  growth_other_measure: "The headline backlog has no figure from a year earlier, so the growth shown is measured on another figure or period. Check it before relying on it.",
  growth_basis_mismatch: "The growth the extractor stated does not match the headline backlog's own year-on-year change, or the headline fell while the trend says growing. The growth shown is the headline's own when it has a prior figure.",
  stale_float: "The public float is more than 15 months old, so no backlog-to-float ratio is shown.",
  unchecked: "A second reviewer has not checked this extraction yet.",
};
const FLAG_NAME: Record<string, string> = {
  acquisition_driven: "Bought growth", services_heavy: "Services heavy", cancellable: "Cancellable", customer_concentration: "Few customers", going_concern: "Going concern doubt",
  dilution: "Dilution", jump_suspect: "Jump to check", stale: "Old figure", non_usd: "Not USD", unchecked: "Unchecked", growth_basis_mismatch: "Growth mismatch", growth_other_measure: "Growth on other figure", stale_float: "Old float",
  no_current_filings: "No recent report",
};
const WARN = new Set(["going_concern", "jump_suspect", "dilution", "acquisition_driven", "cancellable", "growth_basis_mismatch", "growth_other_measure", "no_current_filings"]);
const pct = (v: number | null, d = 0) => (v == null ? "" : `${(v * 100).toFixed(d)}%`);
const times = (v: number | null) => (v == null ? "" : `${v.toFixed(2)}x`);
const nm = (s: string) => s.replace(/_/g, " ");

/** Who the company is on the market (SEC's ticker file, verified): its US tickers, each with its security type when it is not
 *  the equity line ("GOOGM (preferred)", "KYOCF (ADR; delisted)"), other listings, or "no US ticker" and the
 *  parent's listing for a subsidiary or acquired company. */
function idText(c: BacklogCompany): string {
  const other = c.listings.filter((l) => !c.tickers.includes(l.split(":").pop() || ""));
  // a venue the research names with no symbol recorded there is said as such, never given the US symbol
  const venues = (c.other_venues || []).length ? `; also listed on ${c.other_venues.join(", ")} (symbol there not recorded)` : "";
  if (c.tickers.length) return tickerLabels(c.tickers, c.security_types, c.equity_ticker || "", c.security_listings, c.equity_reason).join(", ") + (other.length ? ` (also ${other.join(", ")})` : "") + venues;
  return ["no US ticker", ...other, c.parent_listing ? `parent ${c.parent_listing}` : ""].filter(Boolean).join("; ") + venues;
}
/** "Not an investable equity: reporting: terminated 2025-02-03 (15-12G ...); equity: delisted 2025-01-23 (25-NSE ...)": SEC
 *  reporting and the equity listing side by side, each from the filing that shows it; "" for an investable equity. */
const delistText = (c: IdentityFields) => (notInvestable(c) ? `Not an investable equity: ${identityText(c) || "SEC identity"}` : "");
/** The share change and its basis: cover-page counts at two dates with their filings. */
function sharesText(c: BacklogCompany): string {
  if (c.shares_yoy == null || !c.shares_basis) return "";
  const accn = [c.shares_from_accn, c.shares_to_accn].filter(Boolean).join(" and ");
  return `${c.shares_yoy > 0 ? "+" : ""}${pct(c.shares_yoy, 1)} in a year: ${c.shares_basis}${accn ? `; filings ${accn}` : ""}.`;
}

/** Backlog as a share of market cap, when we hold (licensed) market data. Shown only in the private copy. */
function capLens(c: BacklogCompany): { v: number | null; t: string; sub?: string; title?: string } {
  if (c.backlog_to_market_cap == null) return { v: null, t: "" };
  return { v: c.backlog_to_market_cap, t: `${pct(c.backlog_to_market_cap)} of market cap`, sub: `market cap ${c.market_cap != null ? money(c.market_cap) : "n/a"}${c.market_cap_date ? ` on ${c.market_cap_date}` : ""}`, title: "Backlog divided by the market value of the shares. Market data is licensed, so this shows only in the private copy." };
}
/** Backlog as a share of the dated public float (shares held outside insiders, from the annual report cover page). Not a market cap. */
function floatLens(c: BacklogCompany): { v: number | null; t: string; sub?: string; title?: string } {
  if (c.backlog_to_float == null) return { v: null, t: "" };
  return { v: c.backlog_to_float, t: `${pct(c.backlog_to_float)} of float`, sub: c.public_float_date ? `float as of ${c.public_float_date} (dated)` : "float date unknown", title: "Backlog divided by the value of shares held by the public (excludes insiders), as reported on the annual report cover page. A dated figure, not today's price and not market cap." };
}

function Quotes({ items, cls, label }: { items: BacklogQuote[]; cls: string; label: string }) {
  if (!items.length) return null;
  return (
    <div className="mt-4">
      <h4 className="mb-1.5 flex flex-wrap items-center gap-2 text-base font-semibold text-ink">{label} <Badge tone={cls}>{nm(cls)}</Badge></h4>
      <ul className="space-y-2">
        {items.map((q, i) => (
          <li key={i} className="rounded-lg border-l-[3px] border-line-strong bg-surface-2 px-3 py-2 text-base leading-relaxed text-ink-2 [overflow-wrap:anywhere]">
            {q.kind && <span className="mr-1.5 text-sm font-medium text-ink">{nm(q.kind)}:</span>}&ldquo;{q.quote}&rdquo; {q.date && <span className="text-sm text-muted">({q.date}) </span>}<Ext href={q.url}>source</Ext>
          </li>))}
      </ul>
    </div>);
}

const EVIDENCE_PAGE = 10;

export default async function BacklogPage({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) {
  const query = flatQuery(await searchParams);
  const sp = { chain: query.chain, screen: query.screen };
  const data = getBacklog();
  const lede = "Listed companies that confirmed filings say supply parts in our maps, and whose order backlog is growing. A starting list for finding companies that may be undervalued, not a recommendation.";
  if (!data) return (
    <div><PageHeader title="Growing backlogs" lede={lede} />
      <Empty>The backlog screen has not been built yet. Once the engine has imported backlog records and run the screen, this page will list the results.</Empty></div>);

  const { chains } = getChains();
  const dives = getDeepDives().companies;
  const momentum = getMomentum();
  // matched on CIK first: a delisted company keeps its deep dive but has no US ticker left
  const diveOf = (c: BacklogCompany): DeepDive | undefined => dives.find((d) => (!!d.cik && cikKey(d.cik) === cikKey(c.cik)) || c.tickers.includes(d.ticker));
  const cn = (id: string) => chains.find((c) => c.chain === id)?.short || id;
  const chainIds = [...new Set(data.companies.flatMap((c) => c.parts.map((p) => p.chain)))];
  const chain = sp.chain && chainIds.includes(sp.chain) ? sp.chain : "";
  const screen = sp.screen && sp.screen in SCREEN_LABEL ? sp.screen : "";
  const href = (o: { chain?: string; screen?: string }) => { const q = new URLSearchParams(); if (o.chain) q.set("chain", o.chain); if (o.screen) q.set("screen", o.screen); const s = q.toString(); return s ? `/backlog?${s}` : "/backlog"; };
  const list = data.companies.filter((c) => (!chain || c.parts.some((p) => p.chain === chain)) && (!screen || c.screen === screen));
  const rank: Record<string, number> = { pass: 3, watch: 2, fail: 1 };
  const crit = data.criteria;
  const minGrowth = typeof crit.min_growth === "number" ? crit.min_growth : null, minCover = typeof crit.min_cover === "number" ? crit.min_cover : null;

  const rows: Row[] = list.map((c) => {
    const b = c.backlog, LC = capLens(c), LF = floatLens(c);
    const foreign = !!b && !!b.currency && b.currency !== "USD";
    const bt = b?.value != null ? (foreign ? `${b.currency} ${b.value.toLocaleString("en-US", { notation: "compact" })}` : money(b.value)) : "";
    return { id: c.cik || c.name, cells: {
      name: { v: c.name, t: c.name, sub: [idText(c), delistText(c), diveOf(c) ? "deep dive" : ""].filter(Boolean).join(" · ") || undefined, href: diveOf(c) ? `/backlog/${encodeURIComponent(diveOf(c)!.ticker)}` : undefined },
      parts: { v: c.parts.map((p) => p.part).join("; "), t: c.parts.map((p) => p.part).join("; "), links: c.parts.map((p) => ({ t: `${p.part} (${cn(p.chain)})`, href: `/chains/${encodeURIComponent(p.chain)}/${encodeURIComponent(p.node_id)}`, title: p.level === "filing" ? "Confirmed by a filing" : "Confirmed by the company" })) },
      backlog: { v: b?.value != null && !foreign ? b.value : null, t: bt, sub: b ? `${nm(b.measure)}, ${b.scope}, as of ${b.as_of || "unknown date"}` : undefined },
      growth: { v: c.yoy_growth, t: c.yoy_growth != null ? `${c.yoy_growth > 0 ? "+" : ""}${pct(c.yoy_growth)}` : "", title: c.yoy_basis || undefined },
      cover: { v: c.backlog_to_revenue, t: times(c.backlog_to_revenue), sub: c.backlog_to_revenue != null && c.revenue_ttm_end ? `sales to ${c.revenue_ttm_end}` : undefined },
      next12: { v: c.next12m_coverage, t: times(c.next12m_coverage) },
      btb: { v: c.book_to_bill?.value ?? null, t: c.book_to_bill ? `${c.book_to_bill.value.toFixed(2)} (${c.book_to_bill.period})` : "" },
      mcap: { v: LC.v, t: LC.t, sub: LC.sub, title: LC.title },
      float: { v: LF.v, t: LF.t, sub: LF.sub, title: LF.title },
      flags: { v: c.flags.length, t: c.flags.map((f) => FLAG_NAME[f] || nm(f)).join(", "), badges: c.flags.map((f) => ({ t: FLAG_NAME[f] || nm(f), title: FLAG_HELP[f], warn: WARN.has(f) })) },
      screen: { v: rank[c.screen], t: SCREEN_LABEL[c.screen], badge: SCREEN_LABEL[c.screen], badgeTitle: SCREEN_HELP[c.screen] },
    } };
  });
  const cols: Col[] = [
    { key: "name", label: "Company", sticky: true },
    { key: "parts", label: "Parts it makes", hint: "Parts in our maps this company is confirmed to supply. Click one to see the part." },
    { key: "backlog", label: "Backlog", num: true, hint: "Orders received but not yet delivered, with the date of the figure" },
    { key: "growth", label: "Growth over a year", num: true, hint: "How much the backlog grew compared with a year earlier. Hover for how it was worked out." },
    { key: "cover", label: "Backlog / sales", num: true, hint: "Backlog divided by the last 12 months of sales. 0.5x means half a year of sales is already ordered." },
    { key: "next12", label: "Next 12 months covered", num: true, hint: "The part of the backlog due within a year, divided by the last 12 months of sales" },
    { key: "btb", label: "Book-to-bill", num: true, hint: "New orders divided by sales in a period. Above 1.0 means orders are arriving faster than sales." },
    { key: "mcap", label: "Backlog / market cap", num: true, hint: "Backlog compared with the company's market value, for orientation only. It does not show that the shares are cheap." },
    { key: "float", label: "Backlog / public float", num: true, hint: "Backlog compared with the dated public float (shares held outside insiders). Not market cap; for orientation only. It does not show that the shares are cheap." },
    { key: "flags", label: "Flags", hint: "Reasons to look closer. Hover a badge for what it means." },
    { key: "screen", label: "Screen", num: true, pill: true, hint: "Pass, Watch or Not passing, against the rules listed above" },
  ];
  const tab = (label: string, o: { chain?: string; screen?: string }, active: boolean, color?: string) => ({ label, href: href(o), active, color });

  const detailAll = list.filter((c) => c.screen !== "fail").sort((a, b) => rank[b.screen] - rank[a.screen] || (b.yoy_growth ?? -1) - (a.yoy_growth ?? -1));
  // The evidence cards are long (every quote), so they come ten at a time.
  const evPages = Math.max(1, Math.ceil(detailAll.length / EVIDENCE_PAGE));
  const evPage = Math.min(evPages, Math.max(1, Math.floor(Number(query.ev) || 1)));
  const detail = detailAll.slice((evPage - 1) * EVIDENCE_PAGE, evPage * EVIDENCE_PAGE);
  const evHref = (n: number) => hrefWith("/backlog", query, { ev: n > 1 ? String(n) : null }, "evidence");
  return (
    <div>
      <PageHeader title="Growing backlogs" lede={lede} />
      <Card className="mb-6 space-y-3 text-lg leading-relaxed">
        <p className="prose-measure"><b>What is a backlog?</b> It is the value of orders a company has already won but not yet delivered. It is a rough picture of work booked for the coming months.</p>
        <p className="prose-measure"><b>Why a growing one matters.</b> If orders pile up faster than sales, revenue is likely to rise later, and the share price may not yet reflect it. That is a reason to look, not a reason to buy.</p>
        <p className="prose-measure">This is a screen of confirmed suppliers of the parts in our maps. It is research output, not investment advice, and every figure is dated and extracted from a filing (a second pass checks some of them; see the second-check line for each company).</p>
        {data.note && <p className="prose-measure text-base text-ink-2">{data.note}</p>}
        <p className="text-base text-muted">Screen built {data.generated || "on an unknown date"}.</p>
      </Card>

      <StatGrid>
        <StatTile label="Pass" value={data.counts.pass} note="meets the rules, flags may remain" />
        <StatTile label="Watch" value={data.counts.watch} note="growing, but check first" />
        <StatTile label="Not passing" value={data.counts.fail} note="not disclosed, flat, too small, or not listed" />
        <StatTile label="Rules used" value={`${minGrowth != null ? pct(minGrowth) : "n/a"} / ${minCover != null ? minCover + "x" : "n/a"}`} note="minimum growth / minimum backlog cover" />
      </StatGrid>

      {dives.length > 0 && <Section title="Deep dives" className="mt-10" lede="Shortlisted companies whose backlog was re-checked in the filings, with how much of the business is the mapped part, capacity evidence and an independent review. Click a name to read it.">
        <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
          {dives.map((d) => (
            <Card key={d.ticker}>
              <div className="flex flex-wrap items-baseline gap-2"><a href={`/backlog/${encodeURIComponent(d.ticker)}`} className="lnk text-lg font-semibold">{d.name}</a><span className="text-base text-ink-2">{notInvestable(d) ? `not an investable equity; formerly ${d.ticker}` : d.ticker}</span></div>
              {delistText(d) && <p className="mt-1 text-sm text-muted">{delistText(d)}. Kept for the record; it fails the screen.</p>}
              <p className="mt-1 text-base text-ink-2">Backlog {money(d.backlog.value)}{d.backlog.growth != null ? `, ${d.backlog.growth > 0 ? "+" : ""}${(d.backlog.growth * 100).toFixed(0)}% on a year` : ""}. Part relevance: {d.relevance.relevance}.</p>
              <div className="mt-2 flex flex-wrap gap-1.5">{delistText(d) && <Badge title="SEC shows the company not reporting, or its equity class delisted, pending, unresolved or not listed">Not an investable equity</Badge>}<Badge>{d.review.status === "confirmed" ? "Review confirmed" : d.review.status === "corrected" ? "Review found issues" : "Not reviewed"}</Badge>
                {d.valuation && <Badge title="After review; private copy only">{({ looks_undervalued: "Looks undervalued", fair: "Fairly valued", looks_expensive: "Looks expensive", cannot_tell: "Cannot tell" } as Record<string, string>)[d.valuation.final_view] || "Cannot tell"}</Badge>}</div>
            </Card>))}
        </div>
      </Section>}

      <MomentumSection data={momentum} linkable={new Set(dives.map((d) => d.ticker))} query={query} />

      <Section title="How to read this" className="mt-10">
        <Card>
          <dl className="grid gap-x-8 gap-y-3 text-base sm:grid-cols-2">
            {([["Backlog", "Orders won but not yet delivered, with the date of the figure and what it covers."], ["Growth over a year", "Backlog now compared with a year before. Hover for the working."],
              ["Backlog / sales", "Backlog divided by the last 12 months of sales. Higher means more is already booked."], ["Next 12 months covered", "The share of the backlog due within a year, divided by the last 12 months of sales."],
              ["Book-to-bill", "New orders divided by sales. Above 1.0, orders are coming in faster than the company ships."], ["Backlog / market cap and / public float", "Two separate columns, for orientation only. Market cap needs market data we may not hold; the float is a dated figure from the annual report that leaves out insiders. Neither shows that shares are cheap."],
              ["Flags", "Reasons to look closer, such as growth from a purchase or orders that can be cancelled."], ["Screen", `Pass needs growth of at least ${pct(minGrowth ?? 0.15)} and cover of at least ${minCover ?? 0.5}x of a year of sales, with no blocking flags (cancellable orders, a few big customers or dilution can remain). Watch is growing but needs a closer look.`]] as const).map(([k, v]) => (
              <div key={k}><dt className="font-semibold text-ink">{k}</dt><dd className="text-ink-2">{v}</dd></div>))}
          </dl>
        </Card>
      </Section>

      <Section title="The screen" className="mt-10">
        <div className="mb-3 space-y-3">
          <PillTabs label="Filter by chain" items={[tab("All chains", { screen }, !chain), ...chainIds.map((id) => tab(cn(id), { chain: id, screen }, chain === id, chainColor(chains, id)))]} />
          <PillTabs label="Filter by screen result" items={[tab("All results", { chain }, !screen), ...(["pass", "watch", "fail"] as const).map((s) => tab(SCREEN_LABEL[s], { chain, screen: s }, screen === s))]} />
        </div>
        {rows.length ? <DataTable view={tableView(rows, cols, query, { id: "screen-table", name: "the screen", path: "/backlog", searchKeys: ["name", "parts"], defaultSort: "screen", empty: "No companies match." })} /> : <Empty>No companies match these filters.</Empty>}
      </Section>

      {detail.length > 0 && <Section id="evidence" title="The evidence, company by company" lede={`Only Pass and Watch companies${chain || screen ? " in the filters above" : ""}, ${detailAll.length} in all, ${EVIDENCE_PAGE} to a page. Quotes are copied from filings; guidance is management's own forecast, not a result.`}>
        <div className="space-y-4">
          {detail.map((c) => (
            <Card key={c.cik || c.name}>
              <div className="flex flex-wrap items-center gap-2"><h3 className="!text-xl">{c.name}</h3>{idText(c) && <span className="text-base text-ink-2">{idText(c)}</span>}
                <Badge title={SCREEN_HELP[c.screen]}>{SCREEN_LABEL[c.screen]}</Badge>
                {c.flags.map((f) => <Badge key={f} title={FLAG_HELP[f]}>{FLAG_NAME[f] || nm(f)}</Badge>)}</div>
              {c.summary && <p className="prose-measure mt-2 text-lg">{c.summary}</p>}
              {c.screen_reasons.length > 0 && <ul className="mt-3 list-disc space-y-1 pl-5 text-base text-ink-2 marker:text-muted">{c.screen_reasons.map((r, i) => <li key={i}>{r}</li>)}</ul>}
              {delistText(c) && <p className="prose-measure mt-2 text-base text-ink-2"><Badge tone="verified">verified</Badge> {delistText(c)}.</p>}
              {c.yoy_basis && <p className="prose-measure mt-3 text-base text-ink-2"><span className="font-medium text-ink">How growth was worked out </span><Badge tone="calculated">calculated</Badge> {c.yoy_basis}</p>}
              {sharesText(c) && <p className="prose-measure mt-2 text-base text-ink-2"><span className="font-medium text-ink">Shares outstanding </span><Badge tone="calculated">calculated</Badge> {sharesText(c)}</p>}
              <Quotes cls="verified" label="Backlog figures" items={c.measures.map((m) => ({ kind: `${nm(m.measure)}, ${m.scope}, ${m.currency} ${m.value != null ? m.value.toLocaleString("en-US") : "n/a"}, as of ${m.as_of || "unknown date"}`, quote: m.quote, url: m.url, date: "" }))} />
              <Quotes cls="verified" label="Capacity signals" items={c.capacity_signals} />
              <Quotes cls="verified" label="Risks" items={c.risks} />
              <Quotes cls="management_projection" label="Guidance (management projection)" items={c.guidance} />
              {c.check_status && <p className="mt-4 text-base text-ink-2"><span className="font-medium text-ink">Second check: </span>{nm(c.check_status)}{c.check_note ? `. ${c.check_note}` : ""}</p>}
              {c.public_float != null && c.backlog_to_market_cap == null && (c.public_float > 0
                ? <p className="mt-2 text-sm text-muted">Public float {money(c.public_float)} as of {c.public_float_date || "an unknown date"}. This is a dated figure from the annual report, not a current price.</p>
                : <p className="mt-2 text-sm text-muted">The annual report gives no public float as of {c.public_float_date || "its float date"}, most likely because the shares were not yet listed then.</p>)}
            </Card>))}
        </div>
        <Pager label="Pages of company evidence" page={evPage} pages={evPages} prev={evPage > 1 ? evHref(evPage - 1) : undefined} next={evPage < evPages ? evHref(evPage + 1) : undefined} />
      </Section>}
      <div className="mt-10"><Callout>Research output, not investment advice. Backlog can be cancelled, delayed or bought. Always read the filing sentence behind a number.</Callout></div>
    </div>
  );
}
