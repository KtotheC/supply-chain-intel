import { getCandidates, money, fx } from "@/lib/data";
import DataTable from "@/components/DataTable";
import { flatQuery, tableView, type Col, type Row } from "@/lib/table";
import { Empty, PageHeader } from "@/components/ui";

export const dynamic = "force-dynamic";
const rank: Record<string, number> = { strong: 3, moderate: 2, weak: 1 };

export default async function Candidates({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) {
  const query = flatQuery(await searchParams);
  const { updated, candidates } = getCandidates();
  const rows: Row[] = candidates.map((c) => {
    const s = c.computed?.strength?.label as string | undefined;
    const mc = c.market?.market_cap_usd; const cap = mc?.value ?? null;
    const capNote = mc?.class ? `${mc.class}${mc.date ? ", " + mc.date : ""}` : "";
    return { id: c.id, cells: {
      name: { v: c.name, href: `/candidates/${encodeURIComponent(c.id)}` }, ticker: { v: c.ticker || "" }, strength: { v: s ? rank[s] ?? 0 : null, t: s || "" },
      cap: { v: cap, t: money(cap), sub: capNote || undefined, flag: mc?.class === "hypothesis" ? "unverified" : undefined, title: mc?.basis }, ni: { v: c.computed?.base_net_income_2030_usd ?? null, t: money(c.computed?.base_net_income_2030_usd) },
      pe: { v: c.computed?.pe_needed_3x ?? null, t: fx(c.computed?.pe_needed_3x, 1, "x") }, verdict: { v: c.review?.verdict || "" }, sit: { v: c.assessment?.situation || "" } } };
  });
  const cols: Col[] = [{ key: "name", label: "Company" }, { key: "ticker", label: "Ticker" }, { key: "strength", label: "Strength", num: true }, { key: "cap", label: "Market cap", num: true, hint: "Shown with how well it is sourced. Unverified means no primary source was read; treat the figure and the ratios built on it as a lead" },
    { key: "ni", label: "Base 2030 net income", num: true }, { key: "pe", label: "P/E needed for 3x", num: true, hint: "The earnings multiple the market would have to pay in 2030 for the stock to triple" },
    { key: "verdict", label: "Review" }, { key: "sit", label: "Situation" }];
  return (
    <div><PageHeader title="Evaluated candidates" lede={`Companies the engine has studied closely (updated ${updated || "date unknown"}). A lower "P/E needed for 3x" means the 3x case is easier to believe, but it is only as good as the market cap beside it: most caps here are unverified hypotheses.`} />
      {rows.length ? <DataTable view={tableView(rows, cols, query, { id: "candidates", name: "candidates", path: "/candidates", searchKeys: ["name", "ticker", "sit"], defaultSort: "strength" })} /> : <Empty>No candidates found in research/discovery/candidates.json.</Empty>}</div>
  );
}
