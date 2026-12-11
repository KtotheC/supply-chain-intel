"use client";
import DataTable, { Col, Row, Filter } from "./DataTable";

export type PartsView = {
  partRows: Row[]; companyRows: Row[];
};
const partCols: Col[] = [
  { key: "name", label: "Part" }, { key: "level", label: "Level", num: true }, { key: "edgar", label: "SEC suppliers", num: true, hint: "Companies whose filings tie them to this part" },
  { key: "research", label: "Research makers", num: true, hint: "Makers found by the engine's own research" },
];
const compCols: Col[] = [
  { key: "name", label: "Company" }, { key: "tickers", label: "Tickers" }, { key: "parts", label: "Parts supplied", num: true }, { key: "partNames", label: "Which parts" },
  { key: "hits", label: "SEC hits", num: true }, { key: "rev", label: "Revenue", num: true }, { key: "ni", label: "Net income", num: true },
  { key: "float", label: "Public float", num: true }, { key: "cap", label: "Market cap", num: true }, { key: "evrev", label: "EV / revenue", num: true },
  { key: "pe", label: "P/E", num: true }, { key: "status", label: "In engine?" },
];
const filters: Filter[] = [
  { id: "tk", label: "Public with a ticker only", type: "bool", field: "ticker" },
  { id: "new", label: "New to the engine only", type: "bool", field: "isNew" },
  { id: "cap", label: "Max market cap", type: "max", field: "cap", unit: "$M", scale: 1e6 },
];

export default function PartsExplorer({ partRows, companyRows }: PartsView) {
  return (
    <div className="space-y-10">
      <section>
        <h2 className="mb-1 text-lg font-semibold">Companies</h2>
        <p className="mb-3 text-sm text-slate-600">Click a column to sort. &quot;New to the engine&quot; means the company is not yet scored anywhere else here. Look for small market cap, high SEC hits and several parts.</p>
        <DataTable cols={compCols} rows={companyRows} filters={filters} searchKeys={["name", "tickers", "partNames"]} defaultSort="hits" />
      </section>
      <section>
        <h2 className="mb-3 text-lg font-semibold">Parts</h2>
        <DataTable cols={partCols} rows={partRows} searchKeys={["name"]} defaultSort="edgar" />
      </section>
    </div>
  );
}
