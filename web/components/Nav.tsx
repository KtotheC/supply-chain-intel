"use client";
import Link from "next/link";
import { usePathname } from "next/navigation";

export type NavChain = { chain: string; short: string; color: string };
const items = [
  ["/", "Overview"], ["/connections", "Connections"], ["/parts", "Parts explorer"], ["/companies", "Companies"], ["/candidates", "Candidates"], ["/backlog", "Backlogs"],
];

export default function Nav({ chains }: { chains: NavChain[] }) {
  const path = usePathname() || "/";
  const on = (h: string) => (h === "/" ? path === "/" || path.startsWith("/chains") : path === h || path.startsWith(h + "/"));
  const cur = chains.find((c) => path === `/chains/${c.chain}` || path.startsWith(`/chains/${c.chain}/`));
  return (
    <header className="sticky top-0 z-30 border-b border-line bg-surface/95 backdrop-blur supports-[backdrop-filter]:bg-surface/85">
      <nav aria-label="Main" className="mx-auto flex max-w-[1200px] min-w-0 flex-wrap items-center gap-x-2 px-4 sm:px-6 lg:gap-x-6">
        <Link href="/" className="tap flex shrink-0 items-center gap-2 py-2.5 text-lg font-bold tracking-tight text-ink">
          <svg aria-hidden viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="var(--accent)" strokeWidth="2.2" strokeLinecap="round"><circle cx="5" cy="6" r="2.2" /><circle cx="19" cy="6" r="2.2" /><circle cx="12" cy="18" r="2.2" /><path d="M7 7l4 9M17 7l-4 9M7.2 6h9.6" /></svg>
          Supply Chain Intel
        </Link>
        <div className="relative order-last w-full min-w-0 lg:order-none lg:w-auto">
          <ul className="scroll-x flex w-full min-w-0 items-center gap-1 overflow-x-auto lg:overflow-visible">
            {items.map(([h, l]) => (
              <li key={h} className="shrink-0">
                <Link href={h} aria-current={on(h) ? "page" : undefined}
                  className={`tap relative inline-flex items-center px-3 py-2.5 text-[0.9375rem] font-medium after:absolute after:inset-x-3 after:bottom-0 after:h-0.5 after:rounded ${on(h)
                    ? "text-ink after:bg-accent" : "text-muted after:bg-transparent hover:text-ink hover:after:bg-line-strong"}`}>{l}</Link>
              </li>
            ))}
          </ul>
          <div aria-hidden className="pointer-events-none absolute inset-y-0 right-0 w-10 bg-gradient-to-l from-[var(--surface)] to-transparent lg:hidden" />
        </div>
        {chains.length > 0 && (
          <details key={path} className="group relative ml-auto">
            <summary className="tap flex cursor-pointer list-none items-center gap-2 rounded-lg border border-line-strong bg-surface px-3 py-1.5 text-[0.9375rem] font-medium text-ink hover:border-accent [&::-webkit-details-marker]:hidden">
              {cur ? <span aria-hidden className="h-2.5 w-2.5 rounded-full" style={{ background: cur.color }} /> : <span aria-hidden className="grid grid-cols-2 gap-0.5">{chains.slice(0, 4).map((c) => <span key={c.chain} className="h-1.5 w-1.5 rounded-full" style={{ background: c.color }} />)}</span>}
              <span className="max-w-[6.5rem] truncate sm:max-w-none">{cur ? cur.short : "Chains"}</span>
              <svg aria-hidden viewBox="0 0 12 12" width="12" height="12" className="text-muted transition-transform group-open:rotate-180" fill="none" stroke="currentColor" strokeWidth="1.8"><path d="M2 4.5 6 8.5l4-4" /></svg>
            </summary>
            <ul className="absolute right-0 z-40 mt-2 max-h-[70vh] w-72 max-w-[calc(100vw-2rem)] overflow-y-auto rounded-xl border border-line bg-surface p-1.5 shadow-[var(--shadow-lg)]">
              {chains.map((c) => (
                <li key={c.chain}>
                  <Link href={`/chains/${c.chain}`} aria-current={cur?.chain === c.chain ? "page" : undefined}
                    className={`tap flex items-center gap-2.5 rounded-lg px-3 py-2 text-[0.9375rem] hover:bg-surface-2 ${cur?.chain === c.chain ? "bg-accent-soft font-semibold text-ink" : "text-ink-2"}`}>
                    <span aria-hidden className="h-2.5 w-2.5 shrink-0 rounded-full" style={{ background: c.color }} />{c.short}
                  </Link>
                </li>
              ))}
            </ul>
          </details>
        )}
      </nav>
    </header>
  );
}
