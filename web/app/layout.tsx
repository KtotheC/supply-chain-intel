import type { Metadata, Viewport } from "next";
import { Inter } from "next/font/google";
import "./globals.css";
import Nav from "@/components/Nav";
import { TrustLegend } from "@/components/ui";
import { getChains, chainColor } from "@/lib/data";

const inter = Inter({ subsets: ["latin"], variable: "--font-inter", display: "swap" });

export const metadata: Metadata = { title: "Supply Chain Intel", description: "Physical supply chains, who makes each part, and where the value is" };
export const viewport: Viewport = { colorScheme: "light dark", themeColor: [{ media: "(prefers-color-scheme: light)", color: "#ffffff" }, { media: "(prefers-color-scheme: dark)", color: "#162030" }] };
export const dynamic = "force-dynamic";   // the chain switcher reads the data files on every request, like the pages

export default function RootLayout({ children }: { children: React.ReactNode }) {
  const { chains } = getChains();
  return (
    <html lang="en" className={inter.variable}>
      <body className="min-h-screen">
        <a href="#main" className="sr-only focus:not-sr-only focus:fixed focus:left-3 focus:top-3 focus:z-50 focus:rounded-lg focus:bg-accent focus:px-4 focus:py-2 focus:text-[var(--accent-ink)]">Skip to content</a>
        <Nav chains={chains.map((c) => ({ chain: c.chain, short: c.short, color: chainColor(chains, c.chain) }))} />
        <main id="main" className="mx-auto max-w-[1200px] px-4 py-8 sm:px-6 sm:py-10">{children}</main>
        <TrustLegend />
      </body>
    </html>
  );
}
