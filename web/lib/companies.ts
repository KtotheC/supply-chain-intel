/* One row per company across scores, chain makers and SEC parts suppliers, merged by SEC identity (D1).
 *
 * A bare US ticker is shown only when SEC's company_tickers_exchange.json gives it to the row's CIK: scores carry SEC's
 * primary ticker, chain makers and SEC parts rows carry the tickers SEC gives their CIK (engine/discovery/recursive.py
 * maker_identity, engine/discovery/parts.py). Every other symbol is written EXCHANGE:SYMBOL and is never matched as a bare
 * ticker, so XETRA:MTX (MTU Aero Engines) and NYSE MTX (Minerals Technologies) stay two companies. The free-text `listing`
 * of a maker ("no current listing (delisted ...); parent Euronext Amsterdam:APAM", "named companies ...") is never read
 * for a ticker. Rows merge by CIK; a row without a CIK joins by the same EXCHANGE:SYMBOL listing, else by name, and a name
 * never joins two different CIKs (whatever the order rows arrive in). Pure functions: no file or network access, so tests
 * can run them on the site's data. */

/** What the merge needs from any source row. */
export type CoInput = {
  name: string;
  /** SEC CIK in any form ("0000931584", "931584", "cik:931584"); empty when the row has none. */
  cik?: string | null;
  /** US tickers SEC's ticker file gives this CIK (the only bare symbols shown). */
  tickers?: string[];
  /** EXCHANGE:SYMBOL listings (non-US ones, or SEC's own). */
  listings?: string[];
  /** Not an investable equity: SEC shows the CIK not reporting or its reports not current, or its equity class delisted,
   *  pending, unresolved or not listed (eligibilityCodes). */
  unlisted?: boolean;
  /** The security type SEC's cover pages give each ticker (identity.py securities: common, ordinary, ads, lp_units,
   *  preferred, debt, warrant, right, unit, unknown); a row with none shows its tickers bare. */
  types?: Record<string, string>;
  /** The ticker of the verified equity line (identity.py equity_ticker), and why there is none (equity_reason). */
  equity?: string;
  reason?: string;
  /** The listing of each SEC line (securities[].listing: exchange_listed, otc, delisted, pending, none). */
  classListing?: Record<string, string>;
  /** Why SEC-based screens do not cover it, beside a live listing (coverageNote); "" when it is covered. */
  note?: string;
  /** A proposed listing ("MKAR (proposed; no exchange or periodic report on file)"); "" otherwise. */
  pending?: string;
  /** Why it is not an investable equity, each fact with its date and SEC filing (identityShort: "equity delisted 2025-01-23,
   *  25-NSE 0001354457-25-000037; reporting terminated 2025-02-03, 15-12G 0001193125-25-018936"); "" when it is investable. */
  why?: string;
  /** A US ADS class's Form 25 is its only eligibility reason (adsDelistingOnly): not called "not an investable equity". */
  adsOnly?: boolean;
  /** A row with no CIK that names a live listing outside the US: the SEC ticker file's coverage reason (engine
   *  connections.row_coverage: "not in SEC's ticker file (...)"), shown beside the home listing as an ex-filer's reason is. */
  coverage?: string;
  /** A public company with no CIK whose listing the research does not give (engine recursive.unverified_listing: "listing not
   *  verified (research names TSE)"), shown with the coverage reason instead of an empty cell (R6). */
  unverified?: string;
};
export type CoGroup<T> = { key: string; name: string; cik: string; tickers: Set<string>; listings: Set<string>; unlisted: boolean;
  types: Map<string, string>; equity: Set<string>; reason: string; classListing: Map<string, string>; note: string; pending: string; why: string; adsOnly: boolean;
  coverage?: string; unverified?: string; items: T[] };

/** A CIK as digits without leading zeros; "" for none. */
export const cikDigits = (v: unknown): string => {
  const m = String(v ?? "").match(/(\d+)/);
  return m ? m[1].replace(/^0+/, "") : "";
};
/** A company name without legal suffixes or punctuation, for matching. */
export const normCo = (s: string) => s.toLowerCase().replace(/\([^)]*\)/g, " ")
  .replace(/\b(inc|corp|corporation|plc|ltd|limited|co|company|holdings?|group|ag|sa|nv|the)\b/g, "").replace(/[^\p{L}\p{N}]/gu, "");
/** Quote-site exchange suffixes (Yahoo style; engine/ingestion/sec/identity.py EXCHANGE_SUFFIXES): 6187.TWO on TPEx is 6187. */
const SUFFIX = /\.(TWO|TW|T|L|AS|DE|F|HK|SS|SZ|TO|V|PA|AX|KS|KQ|SW|MI|MC|BR|ST|HE|CO|OL|SI|NS|BO|TA|SA|MX|IR|VI|WA|NZ|JK|KL|BK|IS|LS|AT|PR|BD|IL|SR|QA|AE|CN|NE|JO|SN|BA|IC|VS)$/;
/** Exchange families whose venues share one symbol namespace (engine/ingestion/sec/identity.py _FAMILY_RULES, the common ones):
 *  "TSE" and "Tokyo Stock Exchange" are one, and so are "XETRA" and "Frankfurt". Checked in order; unknown venues keep their name. */
const FAMILIES: [RegExp, string][] = [[/\bNASDAQ (OMX )?(NORDIC|STOCKHOLM|HELSINKI|COPENHAGEN|ICELAND|TALLINN|RIGA|VILNIUS|BALTIC)\b|\bCBOE (CANADA|AUSTRALIA|JAPAN|EUROPE)\b/, ""],
  [/\b(NYSE\w*|NASDAQ\w*|AMEX|OTC\w*|PINK|CBOE|BATS|TXSE|ARCA)\b|^(US|USA)$/, "US"], [/\bPARIS\b|^EPA$/, "FR"], [/\bAMSTERDAM\b|^AMS$/, "NL"],
  [/\bBRUSSELS\b/, "BE"], [/\bMILAN\b|\bBORSA ITALIANA\b|^(BIT|MIL)$/, "IT"], [/\b(TSE|TYO|TOKYO|JPX)\b/, "JP"], [/\b(TWSE|TPEX|TAIWAN|TAIPEI|GTSM)\b/, "TW"],
  [/\b(SSE|SZSE|SHA|SHE|SHANGHAI|SHENZHEN|STAR|CHINEXT)\b/, "CN"], [/\b(HKEX|HKG|SEHK|HONG KONG)\b/, "HK"], [/\b(KRX|KOSPI|KOSDAQ|KOREA)\b/, "KR"],
  [/\b(XETRA|FRANKFURT|FWB|ETR)\b/, "DE"], [/\b(LSE|LON|AIM|LONDON)\b/, "UK"], [/\b(SIX|SWX|SWISS|ZURICH)\b/, "CH"], [/\b(TSX|TSXV|TORONTO)\b/, "CA"],
  [/\b(ASX)\b/, "AU"], [/\b(NSE|BOMBAY|MUMBAI)\b/, "IN"]];
const famOf = (ex: string) => { for (const [rx, f] of FAMILIES) if (rx.test(ex)) return f; return ""; };
/** A listing label as a key: "Euronext Paris:AI" -> "EURONEXT PARIS:AI"; "LSE:RR." and "LSE:RR" are one listing, and so are
 *  "TPEx:6187" and "TPEX:6187.TWO" (a quote-site suffix on a home-market symbol) and "TSE:4063" and "Tokyo Stock Exchange:4063"
 *  (one exchange family). */
const labelKey = (s: string) => {
  const k = s.toUpperCase().replace(/\s+/g, " ").trim().replace(/\.$/, "");
  const i = k.lastIndexOf(":");
  if (i < 0) return k;
  const ex = k.slice(0, i).trim(), fam = famOf(ex);
  return (fam ? "~" + fam : ex) + ":" + k.slice(i + 1).trim().replace(SUFFIX, "");
};
const symOf = (label: string) => label.split(":").pop()!.trim().toUpperCase();
const strs = (v: unknown): string[] => (Array.isArray(v) ? v : []).filter((x): x is string => typeof x === "string" && !!x.trim()).map((x) => x.trim());

/* ---------- SEC identity (engine/ingestion/sec/identity.py, A2) ----------
 * Three facts are kept apart, each with the SEC filing that shows it:
 *   reporting_status  the issuer's SEC periodic reporting: reporting, reports_not_current, terminated (a Form 15), not_registered
 *   listing_status    the issuer's EQUITY class only (scope "equity class"): exchange_listed, otc, delisted (a Form 25 for that
 *                     class), pending, none, or unresolved (no SEC line typed common, ordinary, ADS or LP units on a cover page)
 *   equity_reason     why it is not an investable equity (EQUITY_DELISTED, EQUITY_PENDING, EQUITY_UNRESOLVED, EQUITY_NOT_LISTED)
 * A Form 15 never sets the listing and a Form 25 never sets the reporting status. A row written before A2 carries one D1
 * listing_status ("listed", "delisted", "deregistered", "withdrawn", "not_listed"): it is read as the fact it records (a Form 15
 * as reporting terminated, an RW as not registered) until the engine rebuilds it. These texts mirror identity.py. */
/** A reporting or listing status with its SEC evidence (the fields the pages read). */
export type SecStatus = {
  status: string; date: string; form: string; accession: string; url: string;
  ticker: string; former_ticker: string; exchange: string; security_type: string; note: string; proposed: string[];
  successor: { cik: string; ticker: string; verified: boolean; verification: string } | null;
  latest_periodic: { form: string; date: string; accession: string } | null;
};
/** The identity fields a row carries (any of them may be missing). */
export type IdentityFields = { listing_status?: unknown; reporting_status?: unknown; equity_reason?: unknown };
const PERIODIC = new Set(["10-K", "10-Q", "20-F", "40-F", "10-KT", "10-QT"]);
const INVESTABLE = new Set(["exchange_listed", "otc", "listed"]);
const LEGACY_REPORTING: Record<string, string> = { deregistered: "terminated", withdrawn: "not_registered" };
const EQUITY_REASON: Record<string, string> = { pending: "EQUITY_PENDING", delisted: "EQUITY_DELISTED", unresolved: "EQUITY_UNRESOLVED", none: "EQUITY_NOT_LISTED", not_listed: "EQUITY_NOT_LISTED" };
const sstr = (o: Record<string, unknown>, k: string) => (typeof o[k] === "string" ? (o[k] as string) : "");
/** A status object from a data row; null when absent or without a status. */
export function secStatus(v: unknown): SecStatus | null {
  if (!v || typeof v !== "object") return null;
  const o = v as Record<string, unknown>, f = (k: string) => sstr(o, k);
  if (!f("status")) return null;
  const sc = o.successor && typeof o.successor === "object" ? (o.successor as Record<string, unknown>) : null;
  const lp = o.latest_periodic && typeof o.latest_periodic === "object" ? (o.latest_periodic as Record<string, unknown>) : null;
  return { status: f("status"), date: f("date"), form: f("form"), accession: f("accession"), url: f("url"), ticker: f("ticker"),
    former_ticker: f("former_ticker"), exchange: f("exchange"), security_type: f("security_type"), note: f("note"), proposed: strs(o.proposed),
    successor: sc ? { cik: String(sc.cik ?? ""), ticker: sstr(sc, "ticker"), verified: sc.verified === true, verification: sstr(sc, "verification") } : null,
    latest_periodic: lp && sstr(lp, "form") ? { form: sstr(lp, "form"), date: sstr(lp, "date"), accession: sstr(lp, "accession") } : null };
}
/** {reporting, listing, reason} of a row: the A2 fields as they are, or a D1 row's one status read as the fact it records
 *  (deregistered: reporting terminated; withdrawn: not registered; not_listed: equity none; listed: equity listed). */
export function identityOf(x: IdentityFields): { reporting: SecStatus | null; listing: SecStatus | null; reason: string } {
  let reporting = secStatus(x.reporting_status), listing = secStatus(x.listing_status);
  const reason = typeof x.equity_reason === "string" ? x.equity_reason : "";
  if (listing && LEGACY_REPORTING[listing.status]) {            // a D1 row: its Form 15 or RW is a reporting fact, not a listing
    if (!reporting) reporting = { ...listing, status: LEGACY_REPORTING[listing.status] };
    listing = null;
  } else if (listing && listing.status === "not_listed") listing = { ...listing, status: "none" };
  return { reporting, listing, reason };
}
const cite = (x: { form: string; accession: string } | null) => (x && x.form && x.accession ? `${x.form} ${x.accession}` : "");
/** "terminated 2025-02-03 (15-12G 0001193125-25-018936)", "current (10-Q 2026-10-13, 0001437749-26-032567)", "reports not
 *  current (...)", "not registered for periodic reporting (...)"; "" when unknown (identity.py reporting_text). */
export function reportingText(rs: SecStatus | null): string {
  if (!rs) return "";
  const c = cite(rs);
  if (rs.status === "terminated") return `terminated ${rs.date}${c ? ` (${c})` : ""}`;
  if (rs.status === "reporting") return `current (${rs.form} ${rs.date}, ${rs.accession})`;
  if (rs.status === "reports_not_current") {
    const lp = rs.latest_periodic || (PERIODIC.has(rs.form) ? rs : null);
    return lp ? `reports not current (latest periodic report ${lp.form} ${lp.date}, ${lp.accession}; more than 15 months old)`
      : `reports not current (no 10-K, 10-Q, 20-F or 40-F on file${c ? `; registered: ${c} ${rs.date}` : ""})`;
  }
  if (rs.status === "not_registered")
    return c ? `not registered for periodic reporting (${c} ${rs.date}${rs.form === "RW" ? "; registration withdrawn" : ""})`
      : "not registered for periodic reporting (no periodic report or registration on file)";
  return rs.status.replace(/_/g, " ");
}
const succText = (s: SecStatus["successor"]) => !s ? "" : s.verified ? `now CIK ${s.cik}, ${s.ticker || "no ticker"} (${s.verification})`
  : `candidate successor CIK ${s.cik}, ${s.ticker || "no ticker"} (${s.verification || "candidate, not verified"})`;
/** The equity listing in words when it is not an investable listing: "delisted 2025-01-23 (25-NSE ...); former ticker USAP",
 *  "security unresolved", "MKAR (proposed; no exchange or periodic report on file)", "not listed (...)"; "" for an
 *  exchange-listed or OTC equity (identity.py status_note). */
export function equityStatusNote(ls: SecStatus | null): string {
  if (!ls || INVESTABLE.has(ls.status)) return "";
  let out: string, extra = "";
  if (ls.status === "pending") return `${ls.proposed.join(", ") || "ticker"} (proposed; no exchange or periodic report on file)`;
  if (ls.status === "delisted") {
    out = `delisted ${ls.date}${cite(ls) ? ` (${cite(ls)})` : ""}${ls.former_ticker ? `; former ticker ${ls.former_ticker}` : ""}`;
    extra = ls.note;
  } else if (ls.status === "unresolved") out = "security unresolved" + (/not read/.test(ls.note) ? " (cover pages not read)" : "");
  else if (ls.ticker) out = `not listed (${ls.ticker}: ${ls.note || "no exchange"})`;
  else if (/^listing filings on file/.test(ls.note)) return `not listed (no ticker in SEC company_tickers_exchange.json); ${ls.note}`;
  else {
    out = `not listed (no ticker in SEC company_tickers_exchange.json${ls.form && ls.date ? `; latest event ${ls.form} ${ls.accession} on ${ls.date}` : ""})`;
    extra = ls.note;
  }
  if (ls.successor) extra = succText(ls.successor);
  return out + (extra ? `; ${extra}` : "");
}
/** "equity: NYSE:PKE (common; cover page 10-Q ...)", "equity: delisted 2025-01-23 (25-NSE ...)", "equity security unresolved",
 *  "equity security unresolved: equity class delisted 2026-11-23 (...); candidate successor ..." (identity.py equity_text). */
export function equityText(ls: SecStatus | null, reason = ""): string {
  if (!ls) return "";
  if (ls.status === "listed") return "";                       // a D1 row: listed, with no class or cover page to cite
  if (ls.status === "exchange_listed" || ls.status === "otc") {
    const where = ls.status === "exchange_listed" ? `${ls.exchange || "US"}:${ls.ticker}` : `OTC:${ls.ticker}`;
    return `equity: ${where} (${ls.security_type || "type unknown"}${ls.form ? `; cover page ${ls.form} ${ls.accession}` : ""})`;
  }
  if (ls.status === "unresolved") return "equity " + equityStatusNote(ls);
  if (ls.status === "delisted" && reason === "EQUITY_UNRESOLVED") return "equity security unresolved: equity class " + equityStatusNote(ls);
  // a Form 25 for a US ADS class removed that class only; the home-exchange shares are not checked here
  if (ls.status === "delisted" && ls.security_type === "ads") return `equity: US ADS ${equityStatusNote(ls)}; ${ADS_HOME_NOTE}`;
  if (ls.status === "none" && reason === "EQUITY_UNRESOLVED") return "equity listing unresolved: " + equityStatusNote(ls);
  return "equity: " + equityStatusNote(ls);
}
/** The explicit codes that make a row not an investable equity today (identity.py eligibility): NOT_REPORTING or
 *  REPORTS_NOT_CURRENT, then the equity reason; [] when it reports and its equity is exchange-listed or OTC, or nothing is known. */
export function eligibilityCodes(x: IdentityFields): string[] {
  const { reporting, listing, reason } = identityOf(x), out: string[] = [];
  if (reporting && (reporting.status === "terminated" || reporting.status === "not_registered")) out.push("NOT_REPORTING");
  else if (reporting && reporting.status === "reports_not_current") out.push("REPORTS_NOT_CURRENT");
  const eq = reason || (listing && !INVESTABLE.has(listing.status) ? EQUITY_REASON[listing.status] || "EQUITY_NOT_LISTED" : "");
  if (eq) out.push(eq);
  return out;
}
/** True when a row is not an investable equity today (any eligibility code). */
export const notInvestable = (x: IdentityFields) => eligibilityCodes(x).length > 0;
/** "reporting: terminated 2025-02-03 (15-12G 0001193125-25-018936); equity: delisted 2025-01-23 (25-NSE 0001354457-25-000037);
 *  former ticker USAP": the reporting status and the equity listing side by side, each with its filing (identity.py
 *  identity_note); "" when nothing is known. */
export function identityText(x: IdentityFields): string {
  const { reporting, listing, reason } = identityOf(x);
  const r = reportingText(reporting), e = equityText(listing, reason);
  return [r ? `reporting: ${r}` : "", e].filter(Boolean).join("; ");
}
/** " 2025-01-23, 25-NSE 0001354457-25-000037": a status's date and the filing that shows it (identity.py _dated). */
const dated = (x: SecStatus | null) => { const d = x?.date || "", c = cite(x); return (d ? ` ${d}` : "") + (c ? `${d ? "," : ""} ${c}` : ""); };
/** What the reason of a US ADS class's Form 25 adds: the issuer's home-exchange shares are not checked (identity.py ADS_HOME_NOTE). */
export const ADS_HOME_NOTE = "home-exchange listing not checked";
/** True when a Form 25 for a US ADS class is the only eligibility reason (identity.py ads_delisting_only): that Form 25 removed
 *  one class, not the issuer's home-exchange shares, so the issuer is not called "not an investable equity". */
export function adsDelistingOnly(x: IdentityFields): boolean {
  const ls = identityOf(x).listing, codes = eligibilityCodes(x);
  return ls?.status === "delisted" && ls.security_type === "ads" && codes.length === 1 && codes[0] === "EQUITY_DELISTED";
}
/** A short label for a row that is not an investable equity, each fact with its date and its SEC filing (form and accession):
 *  "equity delisted 2025-01-23, 25-NSE 0001354457-25-000037; reporting terminated 2025-02-03, 15-12G 0001193125-25-018936",
 *  "US ADS delisted 2025-05-30, 25-NSE 0000876661-25-000410; home-exchange listing not checked", "equity security
 *  unresolved"; "" otherwise (identity.py short_note). */
export function identityShort(x: IdentityFields): string {
  const { reporting, listing, reason } = identityOf(x), out: string[] = [];
  const st = listing?.status || "";
  if (st === "pending") out.push(equityStatusNote(listing));
  else if (reason === "EQUITY_UNRESOLVED" && st === "delisted") out.push(`equity security unresolved (equity class delisted${dated(listing)}; successor not verified)`);
  else if (st === "delisted" && listing?.security_type === "ads") out.push(`US ADS delisted${dated(listing)}${adsDelistingOnly(x) ? `; ${ADS_HOME_NOTE}` : ""}`);
  else if (st === "delisted") out.push(`equity delisted${dated(listing)}`);
  else if (st === "unresolved") out.push("equity security unresolved");
  else if (st === "none" && reason === "EQUITY_UNRESOLVED") out.push("equity listing unresolved (candidate successor not verified)");
  else if (st === "none") {
    const why = listing!.ticker ? `${listing!.ticker}: ${listing!.note || "no exchange"}`
      : `no ticker in SEC company_tickers_exchange.json${cite(listing) ? `; latest listing filing ${cite(listing)}${listing!.date ? `, ${listing!.date}` : ""}` : ""}`;
    out.push(`equity not listed (${why})`);
  }
  const r = reporting?.status || "";
  if (r === "terminated") out.push(`reporting terminated${dated(reporting)}`);
  else if (r === "reports_not_current") {
    const lp = reporting!.latest_periodic || (PERIODIC.has(reporting!.form) ? reporting : null);
    out.push("SEC reports not current" + (lp && lp.accession ? ` (latest periodic report ${lp.form} ${lp.date}, ${lp.accession})`
      : ` (no periodic report on file${cite(reporting) ? `; registered:${dated(reporting)}` : ""})`));
  } else if (r === "not_registered")
    out.push("not registered for periodic reports" + (cite(reporting) ? ` (${reporting!.form === "RW" ? "registration withdrawn" : "latest filing"}${dated(reporting)})` : ""));
  return out.join("; ");
}
/** The listing words for a row with an eligibility reason and no live listing known (identity.py not_investable_text): "not an
 *  investable equity (<identityShort>)"; for a US ADS class's Form 25 alone, that class's delisting itself, never the
 *  issuer-level words; "" when it has no eligibility reason. */
export function notInvestableText(x: IdentityFields): string {
  if (!notInvestable(x)) return "";
  const sn = identityShort(x);
  if (adsDelistingOnly(x)) return sn;
  return `not an investable equity${sn ? ` (${sn})` : ""}`;
}

/* ---------- a ticker with its security type (identity.py ticker_label) ---------- */
export const EQUITY_TYPES = new Set(["common", "ordinary", "ads", "lp_units"]);
const TYPE_WORDS: Record<string, string> = { common: "common", ordinary: "ordinary", ads: "ADS", lp_units: "LP units", preferred: "preferred",
  debt: "debt", warrant: "warrant", right: "right", unit: "unit", unknown: "type unknown" };
/** The listing of one class as its ticker label says it, when it is not an exchange listing or an OTC quote. */
const CLASS_LISTING_WORDS: Record<string, string> = { delisted: "delisted", pending: "proposed", none: "no exchange" };
/** A ticker as shown, from its own class (identity.py ticker_label): bare for the equity line (or a common, ordinary, ADS or
 *  LP-unit type that is exchange-listed or quoted OTC), every other line with its type ("GOOGM (preferred)", "METCI (debt)",
 *  "KYOCF (type unknown)") and with its class's listing when that is not an exchange listing or an OTC quote ("XYZ (common;
 *  no exchange)"). The issuer-level equity reason is not repeated on each ticker: the issuer line says it. With no type (a
 *  row that carries no security types) the ticker is bare. */
export function tickerLabel(t: string, type?: string, listing?: string, equity = false): string {
  const w = type ? TYPE_WORDS[type] || type : "", lw = listing ? CLASS_LISTING_WORDS[listing] || "" : "";
  if (!lw && (equity || !type || EQUITY_TYPES.has(type))) return t;
  return `${t} (${[w, lw].filter(Boolean).join("; ")})`;
}
/** {TICKER: security_type} of a row's securities (identity.py ticker_types); {} when it carries none. */
export function securityTypes(v: unknown): Record<string, string> {
  const out: Record<string, string> = {};
  for (const x of Array.isArray(v) ? v : []) {
    if (!x || typeof x !== "object") continue;
    const o = x as Record<string, unknown>, t = typeof o.ticker === "string" ? o.ticker.trim().toUpperCase() : "";
    if (t && !(t in out)) out[t] = typeof o.security_type === "string" && o.security_type ? o.security_type : "unknown";
  }
  return out;
}
/** {TICKER: listing} of a row's securities (identity.py ticker_listings); {} when it carries none. */
export function securityListings(v: unknown): Record<string, string> {
  const out: Record<string, string> = {};
  for (const x of Array.isArray(v) ? v : []) {
    if (!x || typeof x !== "object") continue;
    const o = x as Record<string, unknown>, t = typeof o.ticker === "string" ? o.ticker.trim().toUpperCase() : "";
    if (t && !(t in out) && typeof o.listing === "string" && o.listing) out[t] = o.listing;
  }
  return out;
}
/** The labels of a row's tickers (identity.py ticker_labels): each from its own class's type and listing; a row with
 *  securities shows a ticker they do not list as "type unknown", and so does a row without them that carries an equity
 *  reason (no line of it is a verified equity: "JETMF (type unknown)", never bare). */
export function tickerLabels(tickers: string[], types: Record<string, string> | Map<string, string>, equity?: string | Set<string>,
  listings: Record<string, string> | Map<string, string> = {}, reason?: string | null): string[] {
  const get = (t: string) => (types instanceof Map ? types.get(t) : types[t]);
  const lst = (t: string) => (listings instanceof Map ? listings.get(t) : listings[t]);
  const any = (types instanceof Map ? types.size > 0 : Object.keys(types).length > 0) || !!reason;
  const isEq = (t: string) => (equity instanceof Set ? equity.has(t) : !!equity && equity.toUpperCase() === t);
  return tickers.map((t) => t.toUpperCase()).map((t) => tickerLabel(t, get(t) || (any && !isEq(t) ? "unknown" : undefined), lst(t), isEq(t)));
}

/* ---------- a live listing beside the SEC coverage facts (identity.py home_listings, coverage_note) ---------- */
const HOME_KIND: Record<string, string> = { ads: "ADR", ordinary: "ordinary shares", common: "common stock", lp_units: "LP units", unknown: "equity line" };
const OTC_VENUE = /^(OTC|PINK)/i;
/** The listings that are not US (not an SEC exchange line, not an OTC quote): "TSE:6971", "XETRA:IFX". */
export function homeListings(ls: Iterable<string>): string[] {
  const out: string[] = [];
  for (const raw of ls) {
    const x = String(raw || "").trim(), i = x.lastIndexOf(":");
    if (i <= 0) continue;
    const ex = x.slice(0, i).trim();
    if (PLACEHOLDER_EX.test(ex) || usExchange(ex) || OTC_VENUE.test(ex)) continue;
    if (!out.some((y) => labelKey(y) === labelKey(x))) out.push(x);
  }
  return out;
}
/** Why SEC-based screens and scores do not cover a company, as a reason beside a live listing (the SEC facts are about its SEC
 *  reporting and its US lines, not its home equity): "no current SEC reports (latest periodic report 20-F 2018-06-27,
 *  0001193125-18-204611); US ADR delisted 2018-06-15, Form 25 0001193125-18-193509"; "" when it is covered (identity.py
 *  coverage_note). */
export function coverageNote(x: IdentityFields): string {
  if (!notInvestable(x)) return "";
  const { reporting: rs, listing: ls, reason } = identityOf(x), out: string[] = [];
  if (rs?.status === "terminated") out.push(`no current SEC reports (SEC reporting terminated ${rs.date}${cite(rs) ? `, ${cite(rs)}` : ""})`);
  else if (rs?.status === "reports_not_current") {
    const lp = rs.latest_periodic || (PERIODIC.has(rs.form) ? rs : null);
    out.push("no current SEC reports" + (lp ? ` (latest periodic report ${lp.form} ${lp.date}, ${lp.accession})` : ` (no periodic report on file${cite(rs) ? `; registered: ${cite(rs)}${rs.date ? ` ${rs.date}` : ""}` : ""})`));
  } else if (rs?.status === "not_registered") out.push("not registered for SEC periodic reports" + (cite(rs) ? ` (${cite(rs)} ${rs.date})` : ""));
  const st = ls?.status || "", kind = HOME_KIND[ls?.security_type || ""] || "equity line";
  if (st === "delisted") {
    const f = ls!.form, how = f && ls!.accession ? (f.startsWith("25") ? `Form ${f} ${ls!.accession}` : `${f} ${ls!.accession}`) : "";
    out.push(`US ${kind} delisted ${ls!.date}${how ? `, ${how}` : ""}${reason === "EQUITY_UNRESOLVED" ? "; candidate successor not verified" : ""}`);
  } else if (st === "unresolved") out.push("no verified US equity line");
  else if (st === "none") out.push("no US line in SEC's ticker file" + (reason === "EQUITY_UNRESOLVED" ? "; candidate successor not verified" : ""));
  else if (st === "pending") out.push(`US symbol ${ls!.proposed.join(", ") || "proposed"} proposed`);
  return out.join("; ");
}
/** Whether a row's own SEC equity line is an ADS: depositary shares stand for the issuer's own home shares, so the non-US
 *  listings research names for it are its own, whatever its research status ("subsidiary" Sinopec Shanghai Petrochemical,
 *  ADS SPTJF: SSE:600688 and HKEX:0338 are its own listings, not a parent's). */
export function adsIssuer(m: { cik?: unknown; securities?: unknown; listing_status?: unknown }): boolean {
  if (!cikDigits(m.cik)) return false;
  const ls = secStatus(m.listing_status);
  if (ls?.security_type === "ads") return true;
  return Object.values(securityTypes(m.securities)).includes("ads");
}
/** A row's own listings and its parent's: the parent listing counts as the row's own for an ADS issuer (adsIssuer). */
export function ownListings(m: { cik?: unknown; listings?: unknown; parent_listing?: unknown; securities?: unknown; listing_status?: unknown }): { own: string[]; parent: string } {
  const own = strs(m.listings).filter((x) => x.includes(":"));
  const pl = typeof m.parent_listing === "string" ? m.parent_listing.trim() : "";
  if (pl && adsIssuer(m)) {
    for (const x of pl.split(/\s*\/\s*/)) if (x.includes(":") && !own.some((y) => labelKey(y) === labelKey(x))) own.push(x);
    return { own, parent: "" };
  }
  return { own, parent: pl };
}
const strOr = (v: unknown) => (typeof v === "string" ? v.trim() : "");

/** A scored company: SEC's primary ticker for its CIK. */
export function scoreInput(c: { name?: unknown; ticker?: unknown; cik?: unknown }): CoInput {
  const t = typeof c.ticker === "string" ? c.ticker.trim().toUpperCase() : "";
  return { name: String(c.name ?? ""), cik: cikDigits(c.cik), tickers: t ? [t] : [] };
}
/** The proposed listing of a pending row ("MKAR (proposed; no exchange or periodic report on file)"); "" otherwise. */
const pendingText = (x: IdentityFields) => { const ls = identityOf(x).listing; return ls?.status === "pending" ? equityStatusNote(ls) : ""; };
/** A chain maker from site chains.json: only its structured SEC fields (cik, tickers, listings and the identity fields) are read. */
export function makerInput(m: { name?: unknown; cik?: unknown; tickers?: unknown; listings?: unknown; parent_listing?: unknown; securities?: unknown; equity_ticker?: unknown;
  sec_coverage?: unknown; listing?: unknown } & IdentityFields): CoInput {
  const lt = typeof m.listing === "string" ? m.listing.trim() : "";
  return { name: String(m.name ?? ""), cik: cikDigits(m.cik), tickers: strs(m.tickers).map((t) => t.toUpperCase()), listings: ownListings(m).own,
    unlisted: notInvestable(m), types: securityTypes(m.securities), equity: strOr(m.equity_ticker).toUpperCase(), reason: strOr(m.equity_reason),
    classListing: securityListings(m.securities), note: coverageNote(m), pending: pendingText(m), why: identityShort(m), adsOnly: adsDelistingOnly(m),
    coverage: cikDigits(m.cik) ? "" : strOr(m.sec_coverage), unverified: !cikDigits(m.cik) && UNVERIFIED_LISTING.test(lt) ? lt : "" };
}
/** The engine's text for a public company with no CIK whose listing the research does not give (recursive.unverified_listing). */
export const UNVERIFIED_LISTING = /^listing not verified\b/;
/** A parts row's or company's "listing not verified (...)" text (engine parts.unverified_of) when it has no CIK; else "". */
const unverifiedOf = (c: PartsIdent) => { const t = !cikDigits(c.cik) && typeof c.listing === "string" ? c.listing.trim() : ""; return UNVERIFIED_LISTING.test(t) ? t : ""; };
/** The identity fields a row or company of an SEC parts dataset carries (engine/discovery/parts.py research_identity). */
export type PartsIdent = { name?: unknown; cik?: unknown; tickers?: unknown; exchange?: unknown; listings?: unknown; parent_listing?: unknown;
  former_tickers?: unknown; listing_status?: unknown; reporting_status?: unknown; equity_reason?: unknown; securities?: unknown; equity_ticker?: unknown;
  sec_coverage?: unknown;
  /** The listing text of a research row with no CIK that is neither a listing nor a ticker (engine parts.research_identity,
   *  R6): a private maker whose records carry only a related company's CIK or symbol, a buyer or a SPAC (parts.related_of:
   *  "private (being acquired by Energy Fuels, NYSE American:UUUU)"), or a public company whose research gives no usable
   *  symbol (parts.unverified_of: "listing not verified (research names TSE)"); shown in place of any ticker. */
  listing?: unknown; related_listings?: unknown };
/** An exchange field that names no venue ("unknown", "unknown (US)", "n/a", "-"): no listing. */
const PLACEHOLDER_EX = /^\s*(-+|n\/?a|none|null|private|tbd|unverified|unknown|various|mixed|not (listed|known))(\b|\s|\(|$)/i;
/** A US venue (NYSE and its markets, Nasdaq's US markets, OTC, Cboe US, TXSE); the Nordic Nasdaq markets are not US. */
export const usExchange = (e: string) => /^(NYSE|NASDAQ|OTC|AMEX|CBOE|BATS|TXSE|US\b|PINK)/i.test(e.trim())
  && !/NASDAQ\s+(OMX\s+)?(NORDIC|STOCKHOLM|HELSINKI|COPENHAGEN|ICELAND|REYKJAVIK|TALLINN|RIGA|VILNIUS|BALTIC)|CBOE\s+(CANADA|AUSTRALIA|JAPAN|EUROPE)/i.test(e);
/** Bare tickers and EXCHANGE:SYMBOL listings a parts row shows: SEC's tickers for its CIK (bare), then its other listings (a US
 *  listing repeating one of those tickers is left out). A row without a CIK never shows a bare symbol: its research symbols
 *  appear only as listings. A row written before listings existed shows its symbols with its exchange (none without one). */
export function partsListings(c: PartsIdent): { tickers: string[]; listings: string[] } {
  const cik = cikDigits(c.cik), tickers = cik ? strs(c.tickers).map((t) => t.toUpperCase()) : [];
  const ex = typeof c.exchange === "string" ? c.exchange.trim() : "";
  const raw = Array.isArray(c.listings) ? strs(c.listings) : !cik && ex && !PLACEHOLDER_EX.test(ex) ? strs(c.tickers).map((t) => (t.includes(":") ? t : `${ex}:${t}`)) : [];
  const listings: string[] = [];
  for (const l of raw) {
    const i = l.lastIndexOf(":");
    if (i < 0) continue;
    if (usExchange(l.slice(0, i)) && tickers.includes(l.slice(i + 1).trim().toUpperCase().replace(/\./g, "-"))) continue;
    if (!listings.some((x) => labelKey(x) === labelKey(l))) listings.push(l);
  }
  return { tickers, listings };
}
/** The ticker cell of a parts row, company or buyer (the rule of engine/discovery/parts.py tk): bare SEC tickers, other listings as
 *  EXCHANGE:SYMBOL, "parent <listing>" for a subsidiary or acquired company, then, for a row that is not an investable equity,
 *  its reporting status and its equity listing side by side, each with its SEC filing ("reporting: terminated 2025-02-03
 *  (15-12G ...); equity: delisted 2025-01-23 (25-NSE ...); former ticker USAP", "equity security unresolved"; identityText),
 *  and "formerly <symbols>" (a former ticker the note already names is not repeated). "" when there is nothing to show. */
export function partsTickerText(c: PartsIdent): string {
  // R6: a buyer's or SPAC's CIK, tickers and listing are never the row's own; the relation is shown instead. A public company
  // whose listing the research does not give reads "listing not verified (research names TSE)" with the SEC ticker file's reason
  const lt = !cikDigits(c.cik) && typeof c.listing === "string" ? c.listing.trim() : "";
  if (lt) return UNVERIFIED_LISTING.test(lt) && strOr(c.sec_coverage) ? `${lt}; ${strOr(c.sec_coverage)}` : lt;
  const { tickers, listings } = partsListings(c);
  const labels = tickerLabels(tickers, securityTypes(c.securities), strOr(c.equity_ticker), securityListings(c.securities), strOr(c.equity_reason));
  const { own, parent } = ownListings({ ...c, listings });
  // a row with no CIK whose research symbols and venues cannot be paired shows them as the engine does (parts.tk)
  const up = !cikDigits(c.cik) && !listings.length ? unpairedText(c) : "";
  const out = [[...labels, ...own, ...(up ? [up] : [])].join(", ")];
  if (parent) out.push(`parent ${pairListingText(parent)}`);
  const bad = notInvestable(c), ls = identityOf(c).listing;
  // a live home listing stands: the SEC facts are a coverage reason (coverageNote), not a statement about its equity
  if (bad && homeListings(own).length) out.push(coverageNote(c));
  else if (bad) out.push(identityText(c));
  else if (ls?.note) out.push(ls.note);
  // a row with no CIK and a live home listing: the SEC ticker file's coverage reason (R5 F3)
  if (!cikDigits(c.cik) && strOr(c.sec_coverage) && (homeListings(own).length || up)) out.push(strOr(c.sec_coverage));
  // a former ticker reads with the type its SEC lines give it ("formerly CPTNW (warrant; delisted)"); one they do not list, on
  // a row that carries types, reads "type unknown" (engine parts.tk, R5 F4)
  const former = strs(c.former_tickers).filter((t) => !(bad && ls?.former_ticker === t));
  if (former.length) out.push(`formerly ${tickerLabels(former, securityTypes(c.securities), "", securityListings(c.securities), strOr(c.equity_reason)).join(", ")}`);
  return out.filter(Boolean).join("; ");
}
/** A parts row (a part's supplier or buyer) with the SEC identity of the dataset company of the same CIK filled in where the
 *  row has none (securities, equity_ticker, equity_reason, listing and reporting status): supplier rows carry no securities,
 *  so their tickers are labelled from the company record, as /parts labels them ("CODI-PB (preferred)"). */
export function withCompanyIdentity<T extends PartsIdent>(row: T, companies: readonly PartsIdent[]): T {
  const k = cikDigits(row.cik);
  if (!k) return row;
  const c = companies.find((x) => cikDigits(x.cik) === k);
  if (!c) return row;
  const out: Record<string, unknown> = { ...row };
  for (const f of ["securities", "equity_ticker", "equity_reason", "listing_status", "reporting_status"] as const) {
    const v = (row as Record<string, unknown>)[f];
    if (v == null || (Array.isArray(v) && !v.length)) out[f] = c[f];
  }
  return out as T;
}
/** Whether a parts row or company can be bought on an exchange: an SEC ticker for its CIK, or a listing. */
export const partsHasListing = (c: PartsIdent) => { const x = partsListings(c); return x.tickers.length > 0 || x.listings.length > 0; };

/** A company of an SEC parts dataset. A row with a CIK carries the tickers SEC gives that CIK, plus its other listings; a research
 *  row without a CIK has research symbols only, read as EXCHANGE:SYMBOL listings (a symbol with no exchange is not shown). */
export function partsInput(c: PartsIdent): CoInput {
  const cik = cikDigits(c.cik), { tickers, listings } = partsListings(c);
  return cik ? { name: String(c.name ?? ""), cik, tickers, listings: ownListings({ ...c, listings }).own, unlisted: notInvestable(c), types: securityTypes(c.securities),
    equity: strOr(c.equity_ticker).toUpperCase(), reason: strOr(c.equity_reason), classListing: securityListings(c.securities), note: coverageNote(c), pending: pendingText(c),
    why: identityShort(c), adsOnly: adsDelistingOnly(c) }
    : { name: String(c.name ?? ""), cik: "", tickers: [], listings, coverage: homeListings(listings).length || unverifiedOf(c) ? strOr(c.sec_coverage) : "",
        unverified: unverifiedOf(c) };
}

/** Groups rows into companies (see the file comment). add() returns the group the row joined. */
export class CompanyIndex<T> {
  readonly groups: CoGroup<T>[] = [];
  private byCik = new Map<string, CoGroup<T>>();
  private byLabel = new Map<string, CoGroup<T>>();
  private byName = new Map<string, CoGroup<T>>();
  private ok = (g: CoGroup<T> | undefined, cik: string) => !!g && (!cik || !g.cik || g.cik === cik);
  add(x: CoInput, item: T): CoGroup<T> {
    const cik = cikDigits(x.cik), labels = strs(x.listings), nm = normCo(x.name || "");
    let g = cik ? this.byCik.get(cik) : undefined;
    if (!g) g = labels.map((l) => this.byLabel.get(labelKey(l))).find((h) => this.ok(h, cik));
    if (!g && nm) { const h = this.byName.get(nm); if (this.ok(h, cik)) g = h; }
    if (!g) { g = { key: x.name, name: x.name, cik: "", tickers: new Set(), listings: new Set(), unlisted: false, types: new Map(), equity: new Set(), reason: "",
      classListing: new Map(), note: "", pending: "", why: "", adsOnly: false, coverage: "", unverified: "", items: [] }; this.groups.push(g); }
    if (cik && !g.cik) { g.cik = cik; this.byCik.set(cik, g); }
    for (const t of x.tickers || []) g.tickers.add(t.toUpperCase());
    for (const [t, ty] of Object.entries(x.types || {})) if (!g.types.has(t) || g.types.get(t) === "unknown") g.types.set(t, ty);
    if (x.equity) g.equity.add(x.equity.toUpperCase());
    if (x.reason && cik && !g.reason) g.reason = x.reason;
    for (const [t, l] of Object.entries(x.classListing || {})) if (!g.classListing.has(t)) g.classListing.set(t, l);
    if (x.note && cik && !g.note) g.note = x.note;
    if (x.pending && cik && !g.pending) g.pending = x.pending;
    if (x.why && cik && !g.why) { g.why = x.why; g.adsOnly = !!x.adsOnly; }
    for (const l of labels) { g.listings.add(l); if (!this.byLabel.has(labelKey(l))) this.byLabel.set(labelKey(l), g); }
    if (x.unlisted && cik) g.unlisted = true;
    if (x.coverage && !cik && !g.coverage) g.coverage = x.coverage;
    if (x.unverified && !cik && !g.unverified) g.unverified = x.unverified;
    // order does not matter: a group without a CIK that took this name first joins the CIK row's group
    const h = nm ? this.byName.get(nm) : undefined;
    if (cik && h && h !== g && !h.cik) this.absorb(g, h);
    if (nm && !this.byName.has(nm)) this.byName.set(nm, g);
    g.items.push(item);
    return g;
  }
  private absorb(g: CoGroup<T>, h: CoGroup<T>) {
    for (const t of h.tickers) g.tickers.add(t);
    for (const [t, ty] of h.types) if (!g.types.has(t)) g.types.set(t, ty);
    for (const t of h.equity) g.equity.add(t);
    for (const [t, l] of h.classListing) if (!g.classListing.has(t)) g.classListing.set(t, l);
    for (const l of h.listings) g.listings.add(l);
    g.items.push(...h.items);
    for (const m of [this.byLabel, this.byName]) for (const [k, v] of m) if (v === h) m.set(k, g);
    this.groups.splice(this.groups.indexOf(h), 1);
  }
}

const REASON_SHORT: Record<string, string> = { EQUITY_UNRESOLVED: "equity security unresolved", EQUITY_DELISTED: "equity delisted",
  EQUITY_PENDING: "equity not yet listed", EQUITY_NOT_LISTED: "equity not listed" };
/** The ticker cell: SEC tickers, each labelled from its own class when it is not the equity line ("GOOGL, GOOG, GOOGM
 *  (preferred), GOOGN (type unknown)"; tickerLabel), then other listings as EXCHANGE:SYMBOL (a listing repeating an SEC ticker
 *  is left out). For a CIK that SEC-based screens do not cover (not reporting, or its equity class delisted, pending,
 *  unresolved or not listed): a live home listing stands, with the coverage reason ("TSE:6971; no current SEC reports (...);
 *  US ADR delisted 2018-06-15, Form 25 ..."; coverageNote); a proposed symbol is shown with its reason ("MKAR (proposed; no
 *  exchange or periodic report on file); not an investable equity"); otherwise "not an investable equity", with the
 *  issuer-level reason when there is one ("GGB (preferred); not an investable equity (equity security unresolved)"). */
export function tickerText(g: { tickers: Set<string>; listings: Set<string>; unlisted: boolean; types?: Map<string, string>; equity?: Set<string>; reason?: string;
  classListing?: Map<string, string>; note?: string; pending?: string; why?: string; adsOnly?: boolean; cik?: string; coverage?: string; unverified?: string }): string {
  const out = tickerLabels([...g.tickers], g.types || new Map(), g.equity || new Set(), g.classListing || new Map(), g.reason);
  const seen = new Set([...g.tickers].map(labelKey));   // "Euronext Amsterdam:APAM" and "EURONEXT AMSTERDAM:APAM" are one
  for (const l of g.listings) if (!g.tickers.has(symOf(l)) && !seen.has(labelKey(l))) { out.push(l); seen.add(labelKey(l)); }
  // R6: a public company with no CIK and no verified listing: the engine's "listing not verified (...)" with the coverage reason
  if (!out.length && !g.unlisted && !g.cik && g.unverified) return g.unverified + (g.coverage ? `; ${g.coverage}` : "");
  // R5 F3: a company with no CIK and a live home listing: the SEC ticker file's coverage reason, as an ex-filer's reads
  if (!g.unlisted) return out.join(", ") + (g.coverage && !(g as { cik?: string }).cik && homeListings(g.listings).length ? `; ${g.coverage}` : "");
  if (g.pending) out.unshift(g.pending);
  if (homeListings(g.listings).length && !g.pending) return out.join(", ") + `; ${g.note || "no current SEC reports"}`;
  // a US ADS class's Form 25 alone: that class's delisting, with its filing; never the issuer-level words
  if (g.adsOnly && g.why && !g.pending) return (out.length ? out.join(", ") + "; " : "") + g.why;
  // the reason with each fact's date and SEC filing (identityShort); a row without one says its code's words
  const why = g.pending ? "" : g.why ? ` (${g.why})` : g.reason && REASON_SHORT[g.reason] ? ` (${REASON_SHORT[g.reason]})` : "";
  return (out.length ? out.join(", ") + "; " : "") + "not an investable equity" + why;
}

/** One "VENUES:SYMBOLS" piece re-paired: venues and symbols named in the same order pair by position, as the engine pairs them
 *  (engine/discovery/recursive.py listing_label): "TSX / NYSE:CG / CGAU" reads "TSX:CG / NYSE:CGAU", never the glued form.
 *  When the counts differ the symbols are shown with "(listings unpaired: ...)". Any other text is returned as it is. */
function pairPiece(t: string): string {
  const m = /^([^:()]+?):(.+)$/.exec(t.trim());
  if (!m) return t.trim();
  const venues = m[1].split(/\s*(?:\/|,|;|&|\band\b)\s*/).map((x) => x.trim()).filter(Boolean);
  if (venues.length < 2) return t.trim();
  const note = /\s*(\([^)]*\))\s*$/.exec(m[2]);
  const syms = (note ? m[2].slice(0, note.index) : m[2]).split(/\s*[\/,;]\s*/).map((x) => x.trim()).filter(Boolean);
  if (!syms.length || syms.some((x) => x.includes(":"))) return t.trim();
  const tail = note ? " " + note[1] : "";
  if (syms.length === venues.length)
    return venues.map((v, i) => `${v}:${usExchange(v) ? syms[i].toUpperCase().replace(/\./g, "-") : syms[i].replace(SUFFIX, "")}`).join(" / ") + tail;
  return `${syms.map((x) => x.replace(SUFFIX, "")).join(" / ")} (listings unpaired: ${venues.join(" / ")})` + tail;
}

/** A listing text with any glued "TSX / NYSE:CG / CGAU" piece re-paired (pairPiece); "; "-separated parts and a "parent "
 *  prefix are kept. For listing text written before the engine paired listings. */
/** The label of a listing whose venues and symbols cannot be paired ("AZAD (listings unpaired: NSE / BSE)"). */
const UNPAIRED = /\(listings unpaired: [^)]*\)/;
/** The symbols of a row with no CIK and no paired listing whose research venues cannot be paired with them, when one venue is
 *  outside the US (engine/discovery/connections.py unpaired_label): "KMR (listings unpaired: LSE / EURONEXT DUBLIN)"; "" else. */
export function unpairedText(c: { cik?: unknown; tickers?: unknown; exchange?: unknown }): string {
  const ex = typeof c.exchange === "string" ? c.exchange.replace(/\([^)]*\)/g, " ").trim() : "", syms = strs(c.tickers);
  if (cikDigits(c.cik) || !ex || PLACEHOLDER_EX.test(ex) || !syms.length || syms.some((x) => x.includes(":"))) return "";
  const t = pairPiece(`${ex}:${syms.join(" / ")}`), venues = (/\(listings unpaired: ([^)]*)\)/.exec(t) || [])[1];
  return venues && venues.split(" / ").some((v) => !usExchange(v) && !PLACEHOLDER_EX.test(v)) ? t : "";
}
export function pairListingText(s: unknown): string {
  if (typeof s !== "string") return "";
  return s.split("; ").map((p) => (/^parent /.test(p) ? "parent " + pairPiece(p.slice(7)) : pairPiece(p))).join("; ");
}

/* ---------- a CIK that is a related company's, and every home listing known for a CIK ---------- */
/** Research statuses that say a maker has no listing of its own. */
const NOT_LISTED_STATUS = /^(private|state[_ -]?owned)$/i;
type RelatedIn = { name?: unknown; status?: unknown; cik?: unknown; tickers?: unknown; listings?: unknown; equity_ticker?: unknown;
  securities?: unknown; listing_status?: unknown; reporting_status?: unknown; equity_reason?: unknown; related_listing?: unknown; related_listings?: unknown };
/** A maker the research calls private or state-owned that carries a CIK with a listed equity line: the CIK is a related
 *  company's, not the maker's (Vacuumschmelze's row carries CIK 1385849, Energy Fuels, the buyer named in the row). Its
 *  listings move to related_listing and the maker keeps no CIK, ticker, listing or SEC identity of its own, so no page
 *  shows the buyer's ticker as the maker's equity ticker. Any other maker is returned as it is. */
export function separateRelated<T extends RelatedIn>(m: T): T {
  const eq = typeof m.equity_ticker === "string" ? m.equity_ticker.trim() : "";
  // a row the engine already wrote with the related company's listings apart (recursive.maker_identity: related_listings)
  const rls = strs(m.related_listings).filter((x) => x.includes(":"));
  if (rls.length && !cikDigits(m.cik) && !(typeof m.related_listing === "string" && m.related_listing.trim())) return { ...m, related_listing: rls.join(" / ") };
  if (!NOT_LISTED_STATUS.test(String(m.status ?? "").trim()) || !cikDigits(m.cik) || !eq) return m;
  const l = strs(m.listings).filter((x) => x.includes(":"));
  return { ...m, related_listing: (l.length ? l : [eq]).join(" / "), cik: null, tickers: [], listings: [], equity_ticker: null, securities: [],
    security_types: {}, listing_status: null, reporting_status: null, equity_reason: null };
}
/** "private (being acquired by Energy Fuels, NYSE American:UUUU)": a related company's listing, with the relation the maker's
 *  research name gives ("being acquired by X", "owned by X", ...); "private (listing of a related company: ...)" without one. */
export function relatedListingText(m: { name?: unknown; status?: unknown; related_listing?: unknown }): string {
  const rl = typeof m.related_listing === "string" ? m.related_listing.trim() : "", st = String(m.status ?? "").trim().replace(/_/g, "-");
  if (!rl) return "";
  const nm = String(m.name ?? ""), rel = nm.match(/\b((?:being |to be )?acquired by|merging with|owned by|subsidiary of|part of)\s+([^,;()]+?)\s*(?=[,;()]|$)/gi);
  const last = rel && rel.length ? rel.find((r) => /acquired|merging/i.test(r)) || rel[rel.length - 1] : "";
  return `${st} (${last ? `${last.trim()}, ${rl}` : `listing of a related company: ${rl}`})`;
}
/** Every home listing (homeListings) the makers of all chains give a CIK, by CIK: the listing a row with that CIK names is
 *  the issuer's wherever it is named (Infineon, CIK 1107457: XETRA:IFX, named on one row and not on another). */
export function homeListingsByCik(makers: Iterable<{ cik?: unknown; listings?: unknown; parent_listing?: unknown; securities?: unknown; listing_status?: unknown }>): Map<string, string[]> {
  const out = new Map<string, string[]>();
  for (const m of makers) {
    const ck = cikDigits(m.cik);
    if (!ck) continue;
    const have = out.get(ck) || [];
    for (const x of homeListings(ownListings(m).own)) if (!have.some((y) => labelKey(y) === labelKey(x))) have.push(x);
    out.set(ck, have);
  }
  return out;
}

/** Free research text (a verifier's note) with each "EXCHANGE:SYMBOL" of a US exchange read against the maker's SEC-checked
 *  listings: a symbol its listings or parent listing name on another US exchange takes that exchange ("Linde plc is
 *  correctly NYSE:LIN" reads Nasdaq:LIN: SEC's ticker file lists LIN on Nasdaq). Other text is unchanged. */
export function secExchangeText(text: unknown, m: { listings?: unknown; parent_listing?: unknown }): string {
  const t = typeof text === "string" ? text : "";
  const known = new Map<string, string>();
  const pl = typeof m.parent_listing === "string" ? m.parent_listing.split(/\s*\/\s*/) : [];
  for (const x of [...strs(m.listings), ...pl]) {
    const i = x.lastIndexOf(":");
    if (i > 0 && usExchange(x.slice(0, i))) known.set(x.slice(i + 1).trim().toUpperCase(), x.slice(0, i).trim());
  }
  if (!known.size) return t;
  return t.replace(/\b(NYSE American|NYSE Arca|NYSE MKT|NYSE|NASDAQ|Nasdaq|AMEX)\s*:\s*([A-Z][A-Z0-9.\-]*)\b/g,
    (all, ex: string, sym: string) => { const k = known.get(sym.toUpperCase()); return k && k.toUpperCase() !== ex.toUpperCase() ? `${k}:${sym}` : all; });
}

/** The Listing cell of a chain maker: for a CIK that is an investable equity, its SEC-checked listings (an OTC line only when
 *  it is the only one: "TWSE:2330 / NYSE:TSM"); a CIK that is not an investable equity (not reporting, or its equity class
 *  delisted, pending, unresolved or not listed) shows its live home listings with the coverage reason when any row names one
 *  for the CIK (cikHome: homeListingsByCik), else keeps the engine's text, which says why ("not an investable equity (equity
 *  delisted 2025-01-23; reporting terminated 2025-02-03); parent ..."), or, without one, "not an investable equity (<the
 *  short identity note>)"; a private maker carrying a related company's listing reads "private (being acquired by ...)";
 *  else the engine's listing text, re-paired (pairListingText), else the maker's status. */
export function makerListingText(m: { name?: unknown; listing?: unknown; status?: unknown; cik?: unknown; listings?: unknown; parent_listing?: unknown; securities?: unknown; related_listing?: unknown } & IdentityFields,
  cikHome?: string[]): string {
  const bad = notInvestable(m), text = typeof m.listing === "string" ? m.listing.trim() : "";
  const related = relatedListingText(m);
  if (related) return related;
  // R5 F3: a row with no CIK and a live home listing reads with the SEC ticker file's coverage reason, as an ex-filer's does;
  // one whose venues cannot be paired with its symbols keeps that label ("AZAD (listings unpaired: NSE / BSE); not in ...")
  const cov = cikDigits(m.cik) ? "" : strOr((m as { sec_coverage?: unknown }).sec_coverage), home = homeListings(strs(m.listings));
  const own = !NOT_LISTED_STATUS.test(String(m.status ?? "").trim()) && !/^(subsidiary|acquired)$/i.test(String(m.status ?? "").trim());
  if (cov && home.length && own) return `${home.join(" / ")} (${cov})`;
  if (cov && !home.length && own && (UNPAIRED.test(text) || UNVERIFIED_LISTING.test(text))) return `${pairListingText(text)}; ${cov}`;
  if (bad) {
    // a live listing (home exchange included) stands; the SEC facts are its coverage reason (coverageNote). "Not an investable
    // equity" only when no live listing of the equity is known at all.
    const { own, parent } = ownListings(m), home = homeListings([...own, ...(cikHome || [])]);
    if (home.length) return `${home.join(" / ")} (${coverageNote(m)})${parent ? `; parent ${pairListingText(parent)}` : ""}`;
    if (identityOf(m).listing?.status === "pending") return equityStatusNote(identityOf(m).listing);
    // the reason from the identity fields when they cite the SEC filings (notInvestableText: each fact with its date, form and
    // accession), whatever text the engine wrote; else the engine's text, which says why; else the identity's words
    const why = identityOf(m).listing || identityOf(m).reporting ? notInvestableText(m) : "";
    if (!ACCESSION.test(why) && text && !/\bparent\b/.test(text)) return text;
    // the parent named in the row's parent_listing, else the one the engine's text names ("...; parent Euronext Amsterdam:APAM")
    const par = parent || pairListingText((text.match(/(?:^|; )parent (.+)$/) || [])[1] || "");
    return `${why || "not an investable equity"}${par ? `; parent ${par}` : ""}`;
  }
  const l = strs(m.listings).filter((x) => x.includes(":"));
  if (cikDigits(m.cik) && l.length) {
    const main = l.filter((x) => !/^OTC/i.test(x));
    return (main.length ? main : l).join(" / ");
  }
  return text ? pairListingText(text) : typeof m.status === "string" ? m.status : "";
}

/** An SEC accession number ("0001354457-25-000037"). */
export const ACCESSION = /\b\d{10}-\d{2}-\d{6}\b/;

/** A glued listing text: a venue list joined to a symbol list ("TSX / NYSE:CG / CGAU", "NYSE/TWSE:ASX / 3711"). Pages never
 *  show one (tests/page/companies_check.cjs). */
export const GLUED_LISTING = /[A-Za-z]\s*\/\s*[A-Za-z][A-Za-z ]*:[^\s\/]+\s*\/\s*[^\s:\/()]+(?=$|[\s\/(;,])/;

/** The rows of a parts dataset file with their SEC listing and reporting status back where the file gives them once per CIK
 *  (engine/discovery/parts.py compact_identity): a row that omits them takes the dataset's "identities" entry for its CIK,
 *  else the dataset company of that CIK. A file written without the "identities" map is read as it is. */
export function expandPartsIdentity(raw: Record<string, any>): Record<string, any> {
  const ids = raw.identities;
  if (!ids || typeof ids !== "object" || Array.isArray(ids)) return raw;
  const digits = (v: unknown) => String(v ?? "").trim().replace(/^0+/, "");
  const list = (v: unknown): any[] => (Array.isArray(v) ? v : []);
  const fields = ["listing_status", "reporting_status", "securities"] as const;
  const comp = new Map<string, Record<string, unknown>>();
  for (const c of [...list(raw.companies), ...list(raw.rejected_companies)]) {
    const k = digits(c?.cik);
    if (!k || comp.has(k)) continue;
    const e: Record<string, unknown> = {};
    for (const f of fields) if (c[f] != null && !(typeof c[f] === "object" && !Array.isArray(c[f]) && !Object.keys(c[f]).length)) e[f] = c[f];
    comp.set(k, e);
  }
  const fill = (r: any) => {
    const k = r && typeof r === "object" ? digits(r.cik) : "";
    if (!k) return r;
    const e = { ...(comp.get(k) || {}), ...(ids[k] && typeof ids[k] === "object" ? ids[k] : {}) };
    const add = Object.fromEntries(Object.entries(e).filter(([f]) => !(f in r)));
    return Object.keys(add).length ? { ...r, ...add } : r;
  };
  const rest = Object.fromEntries(Object.entries(raw).filter(([k]) => k !== "identities"));
  return { ...rest, parts: list(raw.parts).map((p) => ({ ...p, ...Object.fromEntries((["suppliers", "rejected", "buyers"] as const).filter((x) => x in p).map((x) => [x, list(p[x]).map(fill)])) })) };
}
