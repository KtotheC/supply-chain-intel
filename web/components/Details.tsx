"use client";
import { useState, type ReactNode } from "react";

/** A <details> that starts open when the address asks for it and is then left to the reader: a later answer from the server
 *  (a new search, a page change) never snaps it shut under them. */
export default function Details({ startOpen, className, summary, children }: { startOpen: boolean; className?: string; summary: ReactNode; children: ReactNode }) {
  const [open] = useState(startOpen);
  return <details className={className} open={open}>{summary}{children}</details>;
}
