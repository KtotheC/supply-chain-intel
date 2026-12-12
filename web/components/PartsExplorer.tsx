import DataTable from "./DataTable";
import { hrefWith, param, tableView, type Col, type Filter, type Query, type Row } from "@/lib/table";
import { Callout, Section } from "./ui";
import Details from "./Details";

export type Rejected = { name: string; part: string; note: string };
export type PartsView = { partRows: Row[]; companyRows: Row[]; capsKnown: number; rejected: Rejected[]; query: Query };
const partCols: Col[] = [
  { key: "name", label: "Part" }, { key: "level", label: "Level", num: true, hint: "0 is the finished product; higher numbers are deeper inputs" },
  { key: "edgar", label: "Makers named in SEC filings", num: true, hint: "Companies whose own SEC reports mention making or supplying this part" },
  { key: "research", label: "Makers from our research", num: true, hint: "Makers found by the engine's own research, including firms that do not file with the SEC" },
];
const compCols: Col[] = [
  { key: "name", label: "Company", sticky: true }, { key: "tickers", label: "Ticker" },
  { key: "src", label: "Evidence",wide: true, hint: "Whether an SEC filing says this, or only our own research" },
  { key: "cap", label: "Market cap", num: true, hint: "Value of all shares. Blank means we have no price for it in the public files" },
  { key: "evrev", label: "EV / revenue", num: true, hint: "Enterprise value divided by yearly revenue. Lower can mean cheaper" },
  { key: "pe", label: "P/E", num: true, hint: "Market cap divided by yearly profit. Blank when the company is not profitable or has no price here" },
  { key: "rev", label: "Revenue", num: true }, { key: "ni", label: "Net income", num: true },
  { key: "float", label: "Public float", num: true, hint: "Value of the shares held by outside investors, from the latest annual report. A rough size measure when market cap is missing" },
  { key: "hits", label: "Filing sentences", num: true, hint: "How many SEC filing sentences mention the part with this company. A count of mentions, not a measure of strength" },
  { key: "parts", label: "Parts", num: true, hint: "How many of the chain's parts this company is tied to" },
  { key: "confirmed", label: "Confirmed parts", num: true, hint: "In how many parts a research check found that the company makes the part or supplies an input, tool or service for it" },
  { key: "status", label: "Already in our work?", hint: "already scored: in our scoring universe. already researched: a maker named in our chain research. new to us: not seen before" },
  { key: "partNames", label: "Which parts", clip: true },
];
const rejCols: Col[] = [{ key: "name", label: "Company" }, { key: "part", label: "Part" }, { key: "note", label: "Why it was left out" }];
const filters: Filter[] = [
  { id: "tk", label: "Has a ticker", type: "bool", field: "ticker" },
  { id: "sec", label: "Named in SEC filings", type: "bool", field: "edgar" },
  { id: "new", label: "New to us only", type: "bool", field: "isNew" },
  { id: "conf", label: "Confirmed only", type: "bool", field: "confirmed" },
  { id: "cap", label: "Max market cap", type: "max", field: "cap", unit: "$M", scale: 1e6, note: "(companies with no market cap stay listed)" },
];

/** The two tables of the parts explorer, and the filings left out. Server-side: each table sends one page of rows. */
export default function PartsExplorer({ partRows, companyRows, capsKnown, rejected, query }: PartsView) {
  const path = "/parts";
  const rejRows: Row[] = rejected.map((r, i) => ({ id: String(i), cells: { name: { v: r.name }, part: { v: r.part }, note: { v: r.note } } }));
  const rp = param("r_");
  const rejOpen = [rp.q, rp.page, rp.sort, rp.dir].some((k) => query[k]);
  return (
    <div className="space-y-14">
      <Section id="companies" title="Companies" lede="Click a column heading to sort. To hunt for value, sort by market cap or EV / revenue, then read the evidence quote: a filing that says the company really makes the part for others is worth more than a passing mention.">
        {capsKnown === 0 && <div className="mb-4"><Callout tone="warn">No market caps are loaded for these companies. The public files leave out prices from our data provider because its licence does not allow republishing them. On a machine with the private price files the caps appear here. Until then use public float as a rough size guide.</Callout></div>}
        <DataTable view={tableView(companyRows, compCols, query, { id: "companies-table", name: "companies", path, filters, searchKeys: ["name", "tickers", "partNames"], defaultSort: "hits" })} />
        {rejected.length > 0 && (
          <Details className="mt-3 text-[0.9375rem] text-ink-2" startOpen={rejOpen}
            summary={<summary className="tap cursor-pointer py-1 font-medium text-ink">{rejected.length} {rejected.length === 1 ? "filing was" : "filings were"} judged unrelated and left out (the words meant something else). Show them</summary>}>
            <div className="mt-3"><DataTable view={tableView(rejRows, rejCols, query, { id: "left-out", name: "filings left out", path, prefix: "r_", searchKeys: ["name", "part", "note"], pageSize: 25 })} /></div>
            {rejOpen && <p className="mt-2"><a className="lnk" href={hrefWith(path, query, { [rp.q]: null, [rp.page]: null, [rp.sort]: null, [rp.dir]: null }, "companies")}>Close this list</a></p>}
          </Details>)}
      </Section>
      <Section id="parts" title="Parts" lede="How many makers each part has, from SEC filings and from our own research.">
        <DataTable view={tableView(partRows, partCols, query, { id: "parts-table", name: "parts", path, prefix: "p_", searchKeys: ["name"], defaultSort: "edgar" })} />
      </Section>
    </div>
  );
}
