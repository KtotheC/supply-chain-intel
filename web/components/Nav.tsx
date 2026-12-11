import Link from "next/link";

const items = [
  ["/", "Overview"], ["/connections", "Connections"], ["/parts", "Parts"], ["/companies", "Companies"], ["/candidates", "Candidates"],
];
export default function Nav() {
  return (
    <header className="sticky top-0 z-20 border-b border-slate-200 bg-white/95 backdrop-blur">
      <nav className="mx-auto flex max-w-7xl flex-wrap items-center gap-x-5 gap-y-1 px-4 py-2 text-sm">
        <Link href="/" className="font-bold text-slate-900">Supply Chain Intel</Link>
        {items.map(([h, l]) => (
          <Link key={h} href={h} className="text-slate-600 hover:text-slate-900">{l}</Link>
        ))}
      </nav>
    </header>
  );
}
