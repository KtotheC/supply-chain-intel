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
  projection: "bg-violet-100 text-violet-800", estimate: "bg-amber-100 text-amber-800",
};
export function Badge({ children, tone }: { children: React.ReactNode; tone?: string }) {
  const c = (tone && clsColor[tone]) || "bg-slate-100 text-slate-700";
  return <span className={`inline-block rounded px-1.5 py-0.5 text-xs font-medium ${c}`}>{children}</span>;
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
