import Link from "next/link";
import { safeUrl } from "@/lib/data";

export function H1({ children, sub }: { children: React.ReactNode; sub?: React.ReactNode }) {
  return (<div className="mb-5"><h1 className="text-2xl font-bold tracking-tight">{children}</h1>{sub && <p className="mt-1 text-sm text-slate-600">{sub}</p>}</div>);
}
export function H2({ children }: { children: React.ReactNode }) { return <h2 className="mb-3 mt-8 text-lg font-semibold">{children}</h2>; }
export function Card({ children, className = "" }: { children: React.ReactNode; className?: string }) {
  return <div className={`rounded-lg border border-slate-200 bg-white p-4 shadow-sm ${className}`}>{children}</div>;
}
const clsColor: Record<string, string> = {
  verified: "bg-emerald-100 text-emerald-800", calculated: "bg-sky-100 text-sky-800", hypothesis: "bg-amber-100 text-amber-800",
  projection: "bg-violet-100 text-violet-800", management_projection: "bg-violet-100 text-violet-800", estimate: "bg-amber-100 text-amber-800",
};
/** Plain-English meaning of each evidence class: shown as a hover note on every badge and in the legend. */
export const CLASS_HELP: Record<string, string> = {
  verified: "Verified: read from a primary source such as a filing, an exchange or the company itself.",
  calculated: "Calculated: worked out from other numbers in the record. Only as good as its inputs.",
  hypothesis: "Hypothesis: a plausible claim that no primary source has confirmed yet. Treat it as a lead, not a fact.",
  estimate: "Estimate: an outside analyst or a rough guess. Check before relying on it.",
  projection: "Projection: a forecast, usually from company management. It is a hope, not a result.",
  management_projection: "Projection: a forecast, usually from company management. It is a hope, not a result.",
  unknown: "Unknown: no one has checked this claim.",
};
export const VERDICTS: Record<string, string> = {
  keep: "kept (checked)", keep_flagged: "kept, with a doubt noted", not_checked: "not checked yet", drop: "dropped",
};
export const verdictText = (v?: string | null) => (v ? VERDICTS[v] || v.replace(/_/g, " ") : "");
export function safeDecode(s: string): string | null {
  try { return decodeURIComponent(s); } catch { return null; }
}
export function Badge({ children, tone, title }: { children: React.ReactNode; tone?: string; title?: string }) {
  const c = (tone && clsColor[tone]) || "bg-slate-100 text-slate-700";
  return <span title={title ?? (tone ? CLASS_HELP[tone] : undefined)} className={`inline-block rounded px-1.5 py-0.5 text-xs font-medium ${c}`}>{children}</span>;
}
export function Ext({ href, children }: { href?: string | null; children?: React.ReactNode }) {
  const u = safeUrl(href);
  if (!u) return null;
  return <a className="lnk" href={u} target="_blank" rel="noopener noreferrer">{children ?? "source"}</a>;
}
export function Empty({ children }: { children: React.ReactNode }) {
  return <div className="rounded-lg border border-dashed border-slate-300 bg-white p-6 text-sm text-slate-600">{children}</div>;
}
export function L({ href, children }: { href: string; children: React.ReactNode }) { return <Link href={href} className="lnk">{children}</Link>; }
export const enc = encodeURIComponent;
export function TrustLegend() {
  return (
    <details className="mx-auto mt-10 max-w-7xl px-4 pb-8 text-sm text-slate-600">
      <summary className="cursor-pointer font-medium text-slate-700">How much to trust each claim</summary>
      <ul className="mt-2 space-y-1">
        {["verified", "calculated", "estimate", "projection", "hypothesis", "unknown"].map((k) => <li key={k}><Badge tone={k}>{k.replace("_", " ")}</Badge> <span className="ml-1">{CLASS_HELP[k].split(": ")[1]}</span></li>)}
      </ul>
      <p className="mt-2">A company&apos;s &quot;checked&quot; status says whether our research was reviewed: &quot;kept&quot; is checked, &quot;kept, with a doubt noted&quot; passed with a caveat, &quot;not checked yet&quot; is a lead. Market values marked n/a are withheld in the public files because the price provider&apos;s licence does not allow republishing them.</p>
    </details>
  );
}
