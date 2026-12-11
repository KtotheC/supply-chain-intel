"use client";
import DataTable, { Col, Row, Filter } from "./DataTable";
import { Callout, Section } from "./ui";

export type Rejected = { name: string; part: string; note: string };
export type PartsView = { partRows: Row[]; companyRows: Row[]; capsKnown: number; rejected: Rejected[] };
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
const filters: Filter[] = [
  { id: "tk", label: "Has a ticker", type: "bool", field: "ticker" },
  { id: "sec", label: "Named in SEC filings", type: "bool", field: "edgar" },
  { id: "new", label: "New to us only", type: "bool", field: "isNew" },
  { id: "conf", label: "Confirmed only", type: "bool", field: "confirmed" },
  { id: "cap", label: "Max market cap", type: "max", field: "cap", unit: "$M", scale: 1e6, note: "(companies with no market cap stay listed)" },
];

export default function PartsExplorer({ partRows, companyRows, capsKnown, rejected }: PartsView) {
  return (
    <div className="space-y-14">
      <Section id="companies" title="Companies" lede="Click a column heading to sort. To hunt for value, sort by market cap or EV / revenue, then read the evidence quote: a filing that says the company really makes the part for others is worth more than a passing mention.">
        {capsKnown === 0 && <div className="mb-4"><Callout tone="warn">No market caps are loaded for these companies. The public files leave out prices from our data provider because its licence does not allow republishing them. On a machine with the private price files the caps appear here. Until then use public float as a rough size guide.</Callout></div>}
        <DataTable cols={compCols} rows={companyRows} filters={filters} searchKeys={["name", "tickers", "partNames"]} defaultSort="hits" />
        {rejected.length > 0 && (
          <details className="mt-3 text-[0.9375rem] text-ink-2">
            <summary className="tap cursor-pointer py-1 font-medium text-ink">{rejected.length} {rejected.length === 1 ? "filing was" : "filings were"} judged unrelated and left out (the words meant something else). Show them</summary>
            <ul className="mt-2 space-y-1.5">{rejected.map((r, i) => <li key={i}><span className="font-medium text-ink">{r.name}</span>, {r.part}{r.note ? `: ${r.note}` : ""}</li>)}</ul>
          </details>)}
      </Section>
      <Section id="parts" title="Parts" lede="How many makers each part has, from SEC filings and from our own research.">
        <DataTable cols={partCols} rows={partRows} searchKeys={["name"]} defaultSort="edgar" />
      </Section>
    </div>
  );
}
