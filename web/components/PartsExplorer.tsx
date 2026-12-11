"use client";
import DataTable, { Col, Row, Filter } from "./DataTable";

export type PartsView = { partRows: Row[]; companyRows: Row[]; capsKnown: number };
const partCols: Col[] = [
  { key: "name", label: "Part" }, { key: "level", label: "Level", num: true, hint: "0 is the finished product; higher numbers are deeper inputs" },
  { key: "edgar", label: "Makers named in SEC filings", num: true, hint: "Companies whose own SEC reports mention making or supplying this part" },
  { key: "research", label: "Makers from our research", num: true, hint: "Makers found by the engine's own research, including firms that do not file with the SEC" },
];
const compCols: Col[] = [
  { key: "name", label: "Company", sticky: true }, { key: "tickers", label: "Ticker" },
  { key: "cap", label: "Market cap", num: true, hint: "Value of all shares. Blank means we have no price for it in the public files" },
  { key: "evrev", label: "EV / revenue", num: true, hint: "Enterprise value divided by yearly revenue. Lower can mean cheaper" },
  { key: "pe", label: "P/E", num: true, hint: "Market cap divided by yearly profit. Blank when the company is not profitable or has no price here" },
  { key: "rev", label: "Revenue", num: true }, { key: "ni", label: "Net income", num: true },
  { key: "float", label: "Public float", num: true, hint: "Value of the shares held by outside investors, from the latest annual report. A rough size measure when market cap is missing" },
  { key: "src", label: "Evidence", hint: "Whether an SEC filing says this, or only our own research" },
  { key: "hits", label: "Filing sentences", num: true, hint: "How many SEC filing sentences mention the part with this company. A count of mentions, not a measure of strength" },
  { key: "parts", label: "Parts", num: true, hint: "How many of the chain's parts this company is tied to" },
  { key: "status", label: "Already in our work?", hint: "already scored: in our scoring universe. already researched: a maker named in our chain research. new to us: not seen before" },
  { key: "partNames", label: "Which parts", clip: true },
];
const filters: Filter[] = [
  { id: "tk", label: "Has a ticker", type: "bool", field: "ticker" },
  { id: "sec", label: "Named in SEC filings", type: "bool", field: "edgar" },
  { id: "new", label: "New to us only", type: "bool", field: "isNew" },
  { id: "cap", label: "Max market cap", type: "max", field: "cap", unit: "$M", scale: 1e6, note: "(companies with no market cap stay listed)" },
];

export default function PartsExplorer({ partRows, companyRows, capsKnown }: PartsView) {
  return (
    <div className="space-y-10">
      <section>
        <h2 className="mb-1 text-lg font-semibold">Companies</h2>
        <p className="mb-2 text-sm text-slate-600">Click a column to sort. To hunt for value, sort by market cap or EV / revenue, then read the evidence column: a filing that says the company really makes the part for others is worth more than a passing mention.</p>
        {capsKnown === 0 && <p className="mb-3 rounded border border-amber-200 bg-amber-50 p-2 text-sm text-amber-900">No market caps are loaded for these companies. The public files leave out prices from our data provider because its licence does not allow republishing them. On a machine with the private price files the caps appear here. Until then use public float as a rough size guide.</p>}
        <DataTable cols={compCols} rows={companyRows} filters={filters} searchKeys={["name", "tickers", "partNames"]} defaultSort="hits" />
      </section>
      <section>
        <h2 className="mb-3 text-lg font-semibold">Parts</h2>
        <DataTable cols={partCols} rows={partRows} searchKeys={["name"]} defaultSort="edgar" />
      </section>
    </div>
  );
}
