/* The public data files replace withheld text with this exact string (STUB in engine/ingestion/market_data/freeze.py).
 * The web layer treats it as absent: pages hide it or fall back, and never print it. */
export const STUB = "[note kept private]";

/** True for a value that is exactly the withheld-text stub (after trim). */
export function isWithheld(v: unknown): boolean {
  return typeof v === "string" && v.trim() === STUB;
}

/** The value, or undefined when it is the stub (so `shown(x) ?? fallback` and `shown(x) && ...` work). */
export function shown<T>(v: T): T | undefined {
  return isWithheld(v) ? undefined : v;
}

/** A copy of parsed JSON with every stub removed: a stub in an object becomes "" (falsy, safe for string methods), a stub in a
 *  list is dropped. Anything without a stub is returned as is (same object), so unchanged data costs nothing to keep. */
export function scrubWithheld<T>(v: T): T {
  if (isWithheld(v)) return "" as unknown as T;
  if (Array.isArray(v)) {
    let out: unknown[] | null = null;
    v.forEach((x, i) => {
      const y = isWithheld(x) ? undefined : scrubWithheld(x);
      if (out === null && (y !== x || isWithheld(x))) out = v.slice(0, i);
      if (out !== null && !isWithheld(x)) out.push(y);
    });
    return (out ?? v) as unknown as T;
  }
  if (v && typeof v === "object") {
    const o = v as Record<string, unknown>;
    let out: Record<string, unknown> | null = null;
    for (const k of Object.keys(o)) {
      const y = scrubWithheld(o[k]);
      if (y !== o[k]) { if (out === null) out = { ...o }; out[k] = y; }
    }
    return (out ?? v) as T;
  }
  return v;
}

/** 'sic-substrates' -> 'Sic substrates' */
export function humanizeId(id: string): string {
  const s = String(id || "").replace(/[-_]+/g, " ").trim();
  return s ? s[0].toUpperCase() + s.slice(1) : "";
}
