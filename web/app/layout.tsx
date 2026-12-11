import type { Metadata } from "next";
import "./globals.css";
import Nav from "@/components/Nav";
import { TrustLegend } from "@/components/ui";

export const metadata: Metadata = { title: "Supply Chain Intel", description: "Physical supply chains, who makes each part, and where the value is" };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="min-h-screen">
        <Nav />
        <main className="mx-auto max-w-7xl px-4 py-6">{children}</main>
        <TrustLegend />
      </body>
    </html>
  );
}
