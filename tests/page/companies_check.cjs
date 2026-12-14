// Checks for the /companies page's merge (web/lib/companies.ts) on the site's own data and on synthetic rows (D1 listing identity).
// Called from page_test.cjs with the site folder (sectors/datacenter/site or private/sectors/datacenter/site). The TypeScript
// file is transpiled with the web app's own typescript package; without web/node_modules the checks are skipped (said so).
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..', '..');

// SEC's company_tickers_exchange.json as the engine's SEC client cached it (engine/ingestion/sec/http.py: .cache/docs/<sha1 of
// the URL>.gz); null when this machine has no cached copy (the checks that need it are skipped, and say so).
function secTickers() {
  const url = 'https://www.sec.gov/files/company_tickers_exchange.json';
  const f = path.join(ROOT, '.cache', 'docs', require('crypto').createHash('sha1').update(url).digest('hex') + '.gz');
  if (!fs.existsSync(f)) return null;
  try {
    const d = JSON.parse(require('zlib').gunzipSync(fs.readFileSync(f)).toString('utf8'));
    const i = d.fields.indexOf('cik'), j = d.fields.indexOf('ticker'), owner = new Map();
    for (const r of d.data) { const t = String(r[j] || '').toUpperCase(); if (t && !owner.has(t)) owner.set(t, String(r[i])); }
    return owner;
  } catch (e) { return null; }
}

function loadCompanies() {
  let ts;
  try { ts = require(path.join(ROOT, 'web', 'node_modules', 'typescript')); } catch (e) { return null; }
  const src = fs.readFileSync(path.join(ROOT, 'web', 'lib', 'companies.ts'), 'utf8');
  const js = ts.transpileModule(src, { compilerOptions: { module: ts.ModuleKind.CommonJS, target: ts.ScriptTarget.ES2020 } }).outputText;
  const mod = { exports: {} };
  new Function('module', 'exports', 'require', js)(mod, mod.exports, require);
  return mod.exports;
}

// The rows the page builds (web/app/companies/page.tsx): scores, then chain makers, then SEC parts companies.
// The SEC parts datasets the site reads (web/lib/data.ts getPartsDatasets) for a site folder.
function partsSets(site) {
  const base = path.resolve(site, '..', '..', '..');           // <base>/sectors/<sector>/site
  const read = f => JSON.parse(fs.readFileSync(f, 'utf8'));
  const sets = [];
  for (const s of fs.readdirSync(path.join(base, 'sectors'))) {
    const pd = path.join(base, 'sectors', s, 'parts');
    if (!fs.existsSync(pd)) continue;
    for (const f of fs.readdirSync(pd)) if (f.endsWith('.json') && !f.endsWith('.triage.json')) sets.push(read(path.join(pd, f)));
  }
  return sets;
}

// The coverage reason of a listed maker with no SEC company, by maker name, as web/lib/data.ts reads it (coverageByName:
// site/coverage.json, written by engine/discovery/identity_conflicts.py); () => null when the site has no such file.
function coverageOf(site) {
  const p = path.join(site, 'coverage.json');
  if (!fs.existsSync(p)) return () => null;
  const raw = JSON.parse(fs.readFileSync(p, 'utf8')) || {}, absent = new Set(raw.absent || []), un = raw.unmatched || {};
  return name => (typeof un[name] === 'string' ? un[name] : raw.absent_note && absent.has(name) ? raw.absent_note : null);
}
// a chain maker as web/lib/data.ts getChains gives it to the pages: the coverage reason on a row with no CIK, then the related
// company's listing kept apart (separateRelated)
const siteMaker = (C, cov, m) => C.separateRelated({ ...m, sec_coverage: C.cikDigits(m.cik) ? null : cov(m.name) });
// a parts research row or company as getPartsDatasets gives it: the dataset's coverage reason (engine parts.add_row_identity)
function partsCoverage(d) {
  const pc = d.sec_coverage || {}, absent = new Set(pc.absent || []), un = pc.unmatched || {};
  return r => (r && r.source === 'research' && !r.cik ? (typeof un[r.name] === 'string' ? un[r.name] : absent.has(r.name) ? pc.absent_note || null : null) : null);
}

function pageRows(C, site) {
  const read = f => JSON.parse(fs.readFileSync(f, 'utf8'));
  const chains = read(path.join(site, 'chains.json')).chains || [];
  const cov = coverageOf(site);
  const scores = fs.existsSync(path.join(site, 'scores.json')) ? read(path.join(site, 'scores.json')).companies || [] : [];
  const sets = partsSets(site);
  const idx = new C.CompanyIndex(), info = new Map();
  const get = x => { const g = idx.add(x, null); if (!info.has(g)) info.set(g, { chains: new Set(), parts: new Set(), situation: '', srcs: new Set(), names: new Set() }); info.get(g).names.add(x.name); return info.get(g); };
  const short = Object.fromEntries(chains.map(c => [c.chain, c.short || c.chain]));
  for (const c of scores) { const m = get(C.scoreInput(c)); m.srcs.add('scores'); (c.chains || []).forEach(x => m.chains.add(x)); m.situation = c.situation || ''; }
  for (const ch of chains) for (const mk of ch.makers || []) {
    const m = get(C.makerInput(siteMaker(C, cov, mk))); m.srcs.add('makers'); m.chains.add(ch.chain);     // as web/lib/data.ts loads it
    const nd = (ch.nodes || []).find(n => n.id === mk.node_id); if (nd) m.parts.add(nd.name);
  }
  for (const d of sets) {
    const nm = new Map((d.parts || []).map(p => [p.node_id, p.name])), pcov = partsCoverage(d);
    for (const c of d.companies || []) { const m = get(C.partsInput({ ...c, sec_coverage: pcov(c) })); m.srcs.add('parts'); m.chains.add(d.chain); (c.parts || []).forEach(p => m.parts.add(nm.get(p) || p)); }
  }
  return idx.groups.map(g => {
    const m = info.get(g), parts = [...m.parts];
    return { g, name: g.name, names: [...m.names], tickers: C.tickerText(g), chains: [...m.chains].map(x => short[x] || x).join(', '),
             parts: parts.slice(0, 3).join('; ') + (parts.length > 3 ? ` (+${parts.length - 3})` : ''), situation: m.situation };
  });
}
// the page's search: a case-insensitive substring of any search key (name, tickers, chains, parts, situation)
const search = (rows, q) => rows.filter(r => ['name', 'tickers', 'chains', 'parts', 'situation'].some(k => String(r[k] || '').toLowerCase().includes(q.toLowerCase())));

// A2 identity rows as the engine writes them (engine/ingestion/sec/identity.py compact_record; the filings are SEC's, the same
// ones tests/test_listing_identity.py checks): Universal Stainless (Form 25 for its common stock, then a Form 15), BIP L.P.
// (units delisted, candidate successor not verified), a debt-only issuer (equity security unresolved) and an NYSE common line.
const USAP = { listing_status: { status: 'delisted', scope: 'equity class', date: '2025-01-23', form: '25-NSE', accession: '0001354457-25-000037',
                                 former_ticker: 'USAP', security_type: 'common' },
               reporting_status: { status: 'terminated', date: '2025-02-03', form: '15-12G', accession: '0001193125-25-018936' },
               equity_ticker: null, equity_reason: 'EQUITY_DELISTED' };
const BIP = { listing_status: { status: 'delisted', scope: 'equity class', date: '2026-11-23', form: '25-NSE', accession: '0000876661-26-000949', former_ticker: 'BIP',
                                security_type: 'lp_units', successor: { cik: '2155396', ticker: 'BIP', verified: false, verification: 'candidate, not verified: successor issuer: 8-K12B 0001104659-26-129929' } },
              reporting_status: { status: 'reporting', date: '2026-03-17', form: '20-F', accession: '0001406234-26-000002' },
              equity_ticker: null, equity_reason: 'EQUITY_UNRESOLVED' };
// the reason a company without current SEC reports is not investable cites each filing: form, accession and date (R2-I F3)
const USAP_WHY = 'not an investable equity (equity delisted 2025-01-23, 25-NSE 0001354457-25-000037; reporting terminated 2025-02-03, 15-12G 0001193125-25-018936)';
const ELC = { listing_status: { status: 'unresolved', scope: 'equity class' }, reporting_status: { status: 'reporting', date: '2026-11-02', form: '10-Q', accession: '0000065984-26-000325' },
              equity_ticker: null, equity_reason: 'EQUITY_UNRESOLVED' };
const PKE = { listing_status: { status: 'exchange_listed', scope: 'equity class', ticker: 'PKE', exchange: 'NYSE', security_type: 'common', date: '2026-10-13', form: '10-Q', accession: '0001437749-26-032567' },
              reporting_status: { status: 'reporting', date: '2026-10-13', form: '10-Q', accession: '0001437749-26-032567' }, equity_ticker: 'PKE', equity_reason: null };

// "A, B (x; y), C" split on sep outside brackets; the symbol of a ticker label ("GOOGM (preferred)" -> GOOGM)
function topSplit(s, sep) {
  s = s || '';
  const out = []; let depth = 0, cur = '';
  for (let i = 0; i < s.length; i++) {
    const ch = s[i];
    if (ch === '(') depth++; else if (ch === ')') depth = Math.max(0, depth - 1);
    if (depth === 0 && s.startsWith(sep, i)) { out.push(cur); cur = ''; i += sep.length - 1; continue; }
    cur += ch;
  }
  out.push(cur);
  return out.map(x => x.trim()).filter(Boolean);
}
const symOfLabel = t => t.replace(/\s*\(.*$/, '').trim();
const EQUITY = new Set(['common', 'ordinary', 'ads', 'lp_units']);

module.exports = function companiesChecks(site, check) {
  const C = loadCompanies();
  if (!C) { console.log('skip companies merge checks: web/node_modules/typescript not installed'); return; }

  // I: SEC reporting and the equity listing are two facts, each with its filing (A2; identity.py identity_note)
  {
    const t = r => C.identityText(r);
    check('I1 Universal Stainless reads reporting and equity separately',
          t(USAP) === 'reporting: terminated 2025-02-03 (15-12G 0001193125-25-018936); equity: delisted 2025-01-23 (25-NSE 0001354457-25-000037); former ticker USAP', t(USAP));
    check('I1 its codes are NOT_REPORTING then EQUITY_DELISTED', C.eligibilityCodes(USAP).join(' ') === 'NOT_REPORTING EQUITY_DELISTED', C.eligibilityCodes(USAP).join(' '));
    check('I1 a Form 15 alone (reporting terminated, equity class still listed) sets only the reporting fact',
          t({ ...PKE, reporting_status: USAP.reporting_status }) === 'reporting: terminated 2025-02-03 (15-12G 0001193125-25-018936); equity: NYSE:PKE (common; cover page 10-Q 0001437749-26-032567)'
            && C.eligibilityCodes({ ...PKE, reporting_status: USAP.reporting_status }).join(' ') === 'NOT_REPORTING', t({ ...PKE, reporting_status: USAP.reporting_status }));
    check('I1 a Form 25 alone (equity delisted, still reporting) sets only the equity fact',
          t({ ...USAP, reporting_status: PKE.reporting_status }) === 'reporting: current (10-Q 2026-10-13, 0001437749-26-032567); equity: delisted 2025-01-23 (25-NSE 0001354457-25-000037); former ticker USAP'
            && C.eligibilityCodes({ ...USAP, reporting_status: PKE.reporting_status }).join(' ') === 'EQUITY_DELISTED', t({ ...USAP, reporting_status: PKE.reporting_status }));
    check('I2 BIP L.P. shows equity security unresolved with the candidate successor not verified',
          t(BIP).startsWith('reporting: current (20-F 2026-03-17, 0001406234-26-000002); equity security unresolved: equity class delisted 2026-11-23 (25-NSE 0000876661-26-000949); former ticker BIP; candidate successor CIK 2155396, BIP (candidate, not verified')
            && C.identityShort(BIP) === 'equity security unresolved (equity class delisted 2026-11-23, 25-NSE 0000876661-26-000949; successor not verified)', t(BIP));
    check('I2 a debt-only issuer shows equity security unresolved and no ticker',
          t(ELC) === 'reporting: current (10-Q 2026-11-02, 0000065984-26-000325); equity security unresolved' && C.eligibilityCodes(ELC).join(' ') === 'EQUITY_UNRESOLVED'
            && C.partsTickerText({ name: 'Entergy Louisiana', cik: '1348952', tickers: [], ...ELC }) === t(ELC), C.partsTickerText({ name: 'Entergy Louisiana', cik: '1348952', tickers: [], ...ELC }));
    check('I2 an exchange-listed common line is investable: no note in the ticker cell', !C.notInvestable(PKE) && C.partsTickerText({ name: 'Park Aerospace', cik: '76267', tickers: ['PKE'], ...PKE }) === 'PKE');
    check('I3 the parts cell names a former ticker once', C.partsTickerText({ name: 'Universal Stainless', cik: '931584', tickers: [], former_tickers: ['USAP'], ...USAP }) === t(USAP));
    const legacy = { listing_status: { status: 'deregistered', date: '2026-02-26', form: '15-12G', accession: '0000000000-26-000001' } };
    check('I3 a D1 row\'s Form 15 status reads as reporting terminated, not as a listing', t(legacy) === 'reporting: terminated 2026-02-26 (15-12G 0000000000-26-000001)'
          && C.eligibilityCodes(legacy).join(' ') === 'NOT_REPORTING', t(legacy));
    check('I3 a D1 row\'s RW reads as not registered', t({ listing_status: { status: 'withdrawn', date: '2026-05-06', form: 'RW', accession: '0000000000-26-000002' } })
          === 'reporting: not registered for periodic reporting (RW 0000000000-26-000002 2026-05-06; registration withdrawn)');
    const idx = new C.CompanyIndex(), g = idx.add(C.makerInput({ name: 'Entergy Louisiana', cik: '1348952', tickers: [], ...ELC }), 'elc');
    check('I3 a company with no verified equity line shows "not an investable equity" and why in the ticker cell', C.tickerText(g) === 'not an investable equity (equity security unresolved)', C.tickerText(g));
    // R2-I F3: the reason cites each filing (form, accession and date) for the Form 25 and the Form 15
    check('I3 a maker without engine text names why it is not investable, citing the Form 25 and the Form 15', C.makerListingText({ cik: '931584', listings: [], ...USAP })
          === USAP_WHY, C.makerListingText({ cik: '931584', listings: [], ...USAP }));
    check('I3 an engine text without the filings is replaced by the cited reason; the parent stays',
          C.makerListingText({ cik: '931584', listings: [], listing: 'not an investable equity (equity delisted 2025-01-23; reporting terminated 2025-02-03); parent Euronext Amsterdam:APAM', ...USAP })
            === USAP_WHY + '; parent Euronext Amsterdam:APAM');
    // R2-I F5: a Form 25 for the ADSs only (Azul, CIK 1432364: 25-NSE 0000876661-25-000410, "ADS each representing three
    // preferred shares"; still filing 20-F) is the US ADS line's delisting, not the issuer's: no "not an investable equity",
    // the home-exchange listing not checked; its SEC lines of unknown type stay "(type unknown)" (SEC types none of them)
    const AZUL = { listing_status: { status: 'delisted', scope: 'equity class', date: '2025-05-30', form: '25-NSE', accession: '0000876661-25-000410', former_ticker: null, security_type: 'ads' },
                   reporting_status: { status: 'reporting', date: '2026-04-03', form: '20-F', accession: '0001628280-26-023423' }, equity_ticker: null, equity_reason: 'EQUITY_DELISTED' };
    const azulWhy = 'US ADS delisted 2025-05-30, 25-NSE 0000876661-25-000410; home-exchange listing not checked';
    check('F5 an ADS-only Form 25 reads "US ADS delisted <date>, <form> <accession>; home-exchange listing not checked"',
          C.identityShort(AZUL) === azulWhy && C.notInvestableText(AZUL) === azulWhy && C.makerListingText({ cik: '1432364', listings: [], ...AZUL }) === azulWhy
            && C.identityText(AZUL) === 'reporting: current (20-F 2026-04-03, 0001628280-26-023423); equity: US ADS delisted 2025-05-30 (25-NSE 0000876661-25-000410); home-exchange listing not checked',
          C.identityShort(AZUL) + ' | ' + C.makerListingText({ cik: '1432364', listings: [], ...AZUL }) + ' | ' + C.identityText(AZUL));
    const azIdx = new C.CompanyIndex(), azG = azIdx.add(C.makerInput({ name: 'Azul S.A.', cik: '1432364', tickers: ['AZUL', 'AZUXY'], listings: [],
      securities: [{ ticker: 'AZUL', security_type: 'unknown', listing: 'exchange_listed', exchange: 'NYSE' }, { ticker: 'AZUXY', security_type: 'unknown', listing: 'otc', exchange: 'OTC' }], ...AZUL }), 'az');
    check('F5 /companies shows the ADS-only delisting without "not an investable equity"', C.tickerText(azG) === 'AZUL (type unknown), AZUXY (type unknown); ' + azulWhy, C.tickerText(azG));
    const tef = { ...AZUL, reporting_status: { status: 'terminated', date: '2026-01-20', form: '15F-12B', accession: '0001193125-26-015973' },
                  listing_status: { status: 'delisted', scope: 'equity class', date: '2026-01-08', form: '25-NSE', accession: '0001193125-26-006936', former_ticker: 'TEF', security_type: 'ads' } };
    check('F5 a Form 15F as well (Telefonica, CIK 814052) keeps the issuer-level reason, citing both filings',
          C.notInvestableText(tef) === 'not an investable equity (US ADS delisted 2026-01-08, 25-NSE 0001193125-26-006936; reporting terminated 2026-01-20, 15F-12B 0001193125-26-015973)',
          C.notInvestableText(tef));
  }

  // synthetic rows: a delisted subsidiary whose listing text names its parent, a foreign listing sharing a US symbol, composites
  {
    const idx = new C.CompanyIndex();
    const us = idx.add(C.makerInput({ name: 'Universal Stainless & Alloy Products', cik: '931584', tickers: [], listings: [],
      listing: 'not an investable equity (equity delisted 2025-01-23; reporting terminated 2025-02-03); parent Euronext Amsterdam:APAM', ...USAP }), 'us');
    const art = idx.add(C.scoreInput({ name: 'Artisan Partners Asset Management', ticker: 'APAM', cik: 'cik:1517302' }), 'art');
    const ape = idx.add(C.makerInput({ name: 'Aperam', listings: ['Euronext Amsterdam:APAM'], listing: 'Euronext Amsterdam:APAM' }), 'ape');
    const usp = idx.add(C.partsInput({ name: 'UNIVERSAL STAINLESS & ALLOY PRODUCTS INC', cik: '0000931584', tickers: [], listing_status: { status: 'delisted' } }), 'usp');   // a D1 row
    const mtu = idx.add(C.makerInput({ name: 'MTU Aero Engines', listings: ['XETRA:MTX'] }), 'mtu');
    const mtx = idx.add(C.makerInput({ name: 'Minerals Technologies', cik: '891014', tickers: ['MTX'], listings: ['NYSE:MTX'] }), 'mtx');
    const mtuP = idx.add(C.partsInput({ name: 'MTU Aero Engines (MTU Maintenance)', tickers: ['MTX'], exchange: 'XETRA' }), 'mtuP');
    const al = idx.add(C.partsInput({ name: 'Air Liquide', tickers: ['AI'], exchange: 'EURONEXT PARIS' }), 'al');
    const c3 = idx.add(C.scoreInput({ name: 'C3.ai', ticker: 'AI', cik: 'cik:1577526' }), 'c3');
    const comp = idx.add(C.makerInput({ name: 'Chlor-alkali majors: Olin, OxyChem, Westlake, Dow', listing: 'named companies NYSE:OLN, NYSE:WLK, NYSE:DOW' }), 'comp');
    const dow = idx.add(C.scoreInput({ name: 'Dow Inc.', ticker: 'DOW', cik: 'cik:1751788' }), 'dow');
    const sameName = idx.add(C.partsInput({ name: 'Universal Stainless & Alloy Products', cik: '999999', tickers: ['ZZZZ'] }), 'other');
    check('C1 a delisted subsidiary and its SEC parts row are one company with no ticker, its reason citing the filings', us === usp && C.tickerText(us) === USAP_WHY, C.tickerText(us));
    check('C1 the parent listing in the listing text is no merge key: Artisan, Aperam and Universal Stainless are three rows', new Set([us, art, ape]).size === 3);
    check('C1 Aperam shows its listing as EXCHANGE:SYMBOL, Artisan its SEC ticker', C.tickerText(ape) === 'Euronext Amsterdam:APAM' && C.tickerText(art) === 'APAM', C.tickerText(ape) + ' | ' + C.tickerText(art));
    check('C2 XETRA:MTX (MTU) and NYSE MTX (Minerals Technologies) are two rows; MTU rows join by listing', mtu !== mtx && mtu === mtuP && !/(^|, )MTX(,|$)/.test(C.tickerText(mtu)), C.tickerText(mtu));
    check('C2 a research row\'s symbol is EXCHANGE:SYMBOL and does not join the US ticker', al !== c3 && C.tickerText(al) === 'EURONEXT PARIS:AI', C.tickerText(al));
    check('C3 a composite row named after several companies joins none of them', comp !== dow && C.tickerText(comp) === '', C.tickerText(comp));
    check('C3 a name never joins two different CIKs', sameName !== us);
    const apeP = idx.add(C.partsInput({ name: 'Aperam', tickers: ['APAM'], exchange: 'EURONEXT AMSTERDAM' }), 'apeP');
    const geA = idx.add(C.makerInput({ name: 'GE Aerospace (captive composite fan blades)' }), 'geA');
    const geB = idx.add(C.makerInput({ name: 'GE Aerospace (GE Engine Services)', cik: '40545', tickers: ['GE'] }), 'geB');
    const geS = idx.add(C.scoreInput({ name: 'GENERAL ELECTRIC CO', ticker: 'GE', cik: 'cik:40545' }), 'geS');
    check('C3 a row without a CIK named first joins the CIK row of the same name that comes later', geA === geB && geB === geS && idx.groups.indexOf(geA) >= 0 && C.tickerText(geB) === 'GE', C.tickerText(geB));
    check('C3 one listing in two letter cases is shown once', apeP === ape && C.tickerText(ape) === 'Euronext Amsterdam:APAM', C.tickerText(ape));
    const rr1 = idx.add(C.makerInput({ name: 'Rolls-Royce Holdings', listings: ['LSE:RR.'] }), 'rr1');
    const rr2 = idx.add(C.partsInput({ name: 'Rolls-Royce plc', tickers: ['RR'], exchange: 'LSE' }), 'rr2');
    check('C3 LSE:RR. and LSE:RR are one listing, shown once', rr1 === rr2 && C.tickerText(rr1) === 'LSE:RR.', C.tickerText(rr1));
    const se1 = idx.add(C.makerInput({ name: 'Shin-Etsu Chemical', cik: '1442651', tickers: ['SHECF'], listings: ['TSE:4063', 'OTC:SHECF'] }), 'se1');
    const se2 = idx.add(C.partsInput({ name: 'Shin-Etsu Chemical', cik: '0001442651', tickers: ['SHECF'], listings: ['Tokyo Stock Exchange:4063', 'OTC:SHECF'] }), 'se2');
    const ar1 = idx.add(C.makerInput({ name: 'Allring Tech', listings: ['TPEx:6187'] }), 'ar1');
    const ar2 = idx.add(C.partsInput({ name: 'Allring Tech', tickers: ['6187.TWO'], exchange: 'TPEX' }), 'ar2');
    check('C3 one listing under two names of its exchange, or with a quote-site suffix, is shown once', se1 === se2 && C.tickerText(se1) === 'SHECF, TSE:4063'
          && ar1 === ar2 && C.tickerText(ar1) === 'TPEx:6187', C.tickerText(se1) + ' | ' + C.tickerText(ar1));
    const mec = idx.add(C.makerInput({ name: 'MEC Company', listings: ['TSE:4971'] }), 'mec');
    const iepi = idx.add(C.makerInput({ name: 'IntelliEPI', listings: ['TPEx:4971'] }), 'iepi');
    check('C3 the same symbol in two exchange families stays two companies', mec !== iepi);
  }

  // T: a ticker is shown with its security type unless it is the equity line (identity.py ticker_label; R2 finding: GOOGM,
  // METCI, CODI-PB and GGB read as if they were the common stock)
  {
    const sec = (pairs) => pairs.map(([ticker, security_type]) => ({ ticker, security_type, listing: 'exchange_listed', exchange: 'Nasdaq' }));
    const goog = { name: 'Alphabet', cik: '1652044', tickers: ['GOOGL', 'GOOG', 'GOOGM', 'GOOGN'], equity_ticker: 'GOOGL', equity_reason: null,
                   securities: sec([['GOOGL', 'common'], ['GOOG', 'common'], ['GOOGM', 'preferred'], ['GOOGN', 'unknown']]), ...PKE, equity_ticker: 'GOOGL' };
    const ggb = { name: 'Gerdau', cik: '1073404', tickers: ['GGB'], securities: sec([['GGB', 'preferred']]), ...ELC };
    const metc = { name: 'Ramaco', cik: '1687187', tickers: ['METC', 'METCB', 'METCI', 'METCZ'], equity_ticker: 'METC',
                   securities: sec([['METC', 'common'], ['METCB', 'common'], ['METCI', 'debt'], ['METCZ', 'debt']]) };
    const idx = new C.CompanyIndex();
    const g1 = idx.add(C.makerInput(goog), 'g'), g2 = idx.add(C.makerInput(ggb), 'b'), g3 = idx.add(C.partsInput(metc), 'm');
    check('T1 /companies labels every line that is not the equity: GOOGL, GOOG, GOOGM (preferred), GOOGN (type unknown)',
          C.tickerText(g1) === 'GOOGL, GOOG, GOOGM (preferred), GOOGN (type unknown)', C.tickerText(g1));
    check('T1 a row whose equity is unresolved labels its ticker from its own class and says why it is not investable on the issuer line',
          C.tickerText(g2) === 'GGB (preferred); not an investable equity (equity security unresolved)', C.tickerText(g2));
    check('T1 a parts row labels its debt lines', C.partsTickerText(metc) === 'METC, METCB, METCI (debt), METCZ (debt)' && C.tickerText(g3) === 'METC, METCB, METCI (debt), METCZ (debt)',
          C.partsTickerText(metc) + ' | ' + C.tickerText(g3));
    check('T1 a row with no security types shows its tickers bare', C.partsTickerText({ name: 'X', cik: '1', tickers: ['XYZ'] }) === 'XYZ');
  }

  // the parts tables (/parts, the node pages' supplier cards and buyers; partsTickerText): bare SEC tickers only for a row with a
  // CIK, other listings as EXCHANGE:SYMBOL, a parent listing named as one, and a delisted company says so with its filing
  {
    const cent = { name: 'Centerra Gold (Langeloth Metallurgical Facility)', cik: '0001854640', tickers: ['CGAU'], exchange: 'NYSE', listings: ['TSX:CG', 'NYSE:CGAU'], source: 'research' };
    check('P1 a research row with a CIK shows SEC\'s ticker and its home listing, never bare CG', C.partsTickerText(cent) === 'CGAU, TSX:CG', C.partsTickerText(cent));
    const al = { name: 'Air Liquide', cik: null, tickers: ['AI'], exchange: 'EURONEXT PARIS' };
    check('P1 a research row without a CIK never shows a bare symbol', C.partsTickerText(al) === 'EURONEXT PARIS:AI' && C.partsTickerText({ ...al, listings: ['Euronext Paris:AI'] }) === 'Euronext Paris:AI'
          && C.partsTickerText({ ...al, exchange: 'unknown' }) === '', C.partsTickerText(al));
    const chart = { name: 'CHART INDUSTRIES INC', cik: '0000892553', tickers: [], former_tickers: ['GTLS'], listings: [], parent_listing: 'Nasdaq:BKR',
                    listing_status: { status: 'delisted', date: '2026-07-16', form: '25-NSE', accession: '0000876661-26-000623' } };
    check('P1 a delisted company (a D1 row) shows its equity delisted with its filing, its parent and its former ticker',
          C.partsTickerText(chart) === 'parent Nasdaq:BKR; equity: delisted 2026-07-16 (25-NSE 0000876661-26-000623); formerly GTLS', C.partsTickerText(chart));
    const chart2 = { ...chart, listing_status: { ...chart.listing_status, scope: 'equity class', former_ticker: 'GTLS', security_type: 'common' }, equity_reason: 'EQUITY_DELISTED',
                     reporting_status: { status: 'terminated', date: '2026-07-29', form: '15-12G', accession: '0001193125-26-322203' } };
    check('P1 rebuilt (A2), it shows SEC reporting and the equity listing separately',
          C.partsTickerText(chart2) === 'parent Nasdaq:BKR; reporting: terminated 2026-07-29 (15-12G 0001193125-26-322203); equity: delisted 2026-07-16 (25-NSE 0000876661-26-000623); former ticker GTLS',
          C.partsTickerText(chart2));
    const sub = { name: 'Solar Turbines Incorporated', cik: null, tickers: ['CAT'], exchange: 'NYSE', listings: [], parent_listing: 'NYSE:CAT' };
    check('P1 a subsidiary shows its parent listing, not a ticker', C.partsTickerText(sub) === 'parent NYSE:CAT', C.partsTickerText(sub));
  }
  const sets = partsSets(site), secOwner = secTickers();
  const partRows = sets.flatMap(d => [...(d.parts || []).flatMap(p => [...(p.suppliers || []), ...(p.rejected || []), ...(p.buyers || [])]),
                                      ...(d.companies || []), ...(d.rejected_companies || [])].map(r => [d.chain, r]));
  check('P2 parts rows read from the site\'s parts files', partRows.length > 1000, partRows.length);
  // the tickers come first in partsTickerText; a first segment that is an identity note ("reporting: reports not current
  // (latest periodic report 10-Q <day>, <accession>; ...)") holds no ticker, so its commas do not make tokens
  const NOTE_HEAD = /^(parent|reporting|equity|not an investable equity|not listed|no current listing|formerly|former ticker)\b/;
  // a ticker label carries its type in brackets ("GOOGM (preferred)", "KYOCF (ADS; delisted)"): split outside them
  // a row with no CIK whose research symbols and venues cannot be paired names its venues beside them ("KMR (listings
  // unpaired: LSE / EURONEXT DUBLIN)", R5 F3; C.unpairedText): not a bare ticker, and only for such a row, with a venue
  // outside the US
  const unpairedOk = (r, l) => !C.cikDigits(r.cik) && l === C.unpairedText(r) && /\(listings unpaired: [^)]+\)$/.test(l);
  // R6: a row with no CIK may read its own listing text instead of symbols: "listing not verified (research names TSE)" (a
  // company the research calls public that SEC data does not show) or "private (being acquired by Energy Fuels, NYSE
  // American:UUUU)" (a private company named beside its buyer). A note, not a bare ticker, and only as that row's own text
  const LISTING_NOTE = /^(listing not verified|private)\b/;
  const listingNoteOk = (r, head) => !C.cikDigits(r.cik) && LISTING_NOTE.test(head) && typeof r.listing === 'string' && head === r.listing.trim();
  const bareOf = r => { const head = topSplit(C.partsTickerText(r), '; ')[0] || '';
                        return NOTE_HEAD.test(head) || listingNoteOk(r, head) ? [] : topSplit(head, ', ').filter(l => !unpairedOk(r, l)).map(symOfLabel).filter(t => t && !t.includes(':') && !NOTE_HEAD.test(t)); };
  const badBare = partRows.filter(([, r]) => bareOf(r).some(t => !C.cikDigits(r.cik) || (secOwner ? secOwner.get(t) !== C.cikDigits(r.cik) : !(r.tickers || []).includes(t))));
  check('P2 every bare ticker in the parts tables is one SEC gives the row\'s CIK' + (secOwner ? '' : ' (no cached SEC ticker file: checked against the row\'s own tickers)'),
        badBare.length === 0, badBare.slice(0, 8).map(([ch, r]) => `${ch}: ${r.name} | ${C.partsTickerText(r)}`).join('\n'));
  const chartRows = sets.filter(d => d.chain === 'cooling').flatMap(d => (d.companies || []).filter(c => C.cikDigits(c.cik) === '892553'));
  check('P2 /parts?chain=cooling: Chart Industries shows its equity delisted 2026-07-16 (25-NSE 0000876661-26-000623) and its former ticker GTLS',
        chartRows.length === 1 && C.partsTickerText(chartRows[0]).includes('equity: delisted 2026-07-16 (25-NSE 0000876661-26-000623)') && /(^|; )(formerly|former ticker) GTLS\b/.test(C.partsTickerText(chartRows[0]))
          && C.notInvestable(chartRows[0]) && !/no current listing/.test(C.partsTickerText(chartRows[0]))
          && C.partsListings(chartRows[0]).tickers.length === 0,
        chartRows.map(c => c.name + ' | ' + C.partsTickerText(c)).join('\n'));
  const cg = partRows.filter(([, r]) => C.cikDigits(r.cik) === '1854640');
  check('P2 Centerra Gold (CIK 1854640) is never shown with bare CG', cg.length > 0 && cg.every(([, r]) => !bareOf(r).includes('CG')),
        cg.map(([ch, r]) => `${ch}: ${r.name} | ${C.partsTickerText(r)}`).join('\n'));

  // the site's own data
  const rows = pageRows(C, site);
  check('C4 companies page rows built from ' + path.relative(ROOT, site), rows.length > 100, rows.length);
  const apam = search(rows, 'APAM');
  check('C4 /companies?q=APAM has no Universal Stainless row', apam.length > 0 && !apam.some(r => /universal stainless/i.test(r.name)), apam.map(r => r.name + ' | ' + r.tickers).join('\n'));
  const usr = rows.filter(r => /universal stainless/i.test(r.name));
  check('C4 Universal Stainless shows no ticker and no APAM', usr.length > 0 && usr.every(r => !/APAM/.test(r.tickers) && !/\bUSAP\b/.test(r.tickers)), usr.map(r => r.name + ' | ' + r.tickers).join('\n'));
  const has = (r, rx) => r.names.some(n => rx.test(n));
  const mtu = rows.filter(r => has(r, /^MTU Aero/i)), mtx = rows.filter(r => has(r, /minerals technologies/i));
  check('C4 MTU Aero Engines and Minerals Technologies are separate rows', mtu.length > 0 && mtx.length > 0 && !mtu.some(r => mtx.includes(r)) && mtu.every(r => !/(^|, )MTX(,|$)/.test(r.tickers)),
        mtu.concat(mtx).map(r => r.names.join(' / ') + ' | ' + r.tickers).join('\n'));
  const shown = rows.flatMap(r => [...r.g.tickers].map(t => [t, r]));
  check('C4 every bare ticker belongs to a row with a CIK', shown.every(([, r]) => r.g.cik), shown.filter(([, r]) => !r.g.cik).map(([t, r]) => t + ' ' + r.name).join('\n'));
  const owner = new Map(); let clash = [];
  for (const [t, r] of shown) { if (owner.has(t) && owner.get(t) !== r.g.cik) clash.push(t); owner.set(t, r.g.cik); }
  check('C4 no bare ticker is shown for two different CIKs', clash.length === 0, clash.join(', '));
  if (secOwner) {
    const notOwned = shown.filter(([t, r]) => secOwner.get(t) !== r.g.cik);
    check('C4 every bare ticker on /companies is one SEC\'s company_tickers_exchange.json gives the row\'s CIK', notOwned.length === 0,
          notOwned.slice(0, 10).map(([t, r]) => `${t} ${r.name} (CIK ${r.g.cik}; SEC owner ${secOwner.get(t) || 'none'})`).join('\n'));
  } else console.log('skip C4 SEC owner check: no cached company_tickers_exchange.json');
  // the backlog screen's tickers (acceptance check 1, as restated): every one is a symbol SEC gives the row's CIK. A preferred
  // series SEC lists under the same CIK (CODI-PA, ALB-PA) passes; a stale or another company's symbol does not.
  const blf = path.join(site, 'backlog.json');
  if (secOwner && fs.existsSync(blf)) {
    const bl = (JSON.parse(fs.readFileSync(blf, 'utf8')).companies || []);
    const notOwnedBl = bl.flatMap(c => (c.tickers || []).filter(t => secOwner.get(String(t).toUpperCase()) !== C.cikDigits(c.cik)).map(t => `${t} ${c.name} (CIK ${c.cik})`));
    check('C4 every backlog ticker is one SEC gives the row\'s CIK', bl.length > 50 && notOwnedBl.length === 0, notOwnedBl.slice(0, 10).join('\n') || bl.length);
  } else console.log('skip C4 backlog owner check: no cached company_tickers_exchange.json or no backlog.json');
  // T2: on the site's own data no line SEC types as anything but the equity is shown bare, on /companies, in the parts tables
  // and on the backlog screen, and every chain maker with a CIK and tickers carries its SEC lines' types
  {
    const unlabeled = (tickers, types, eq, reason, text) => {
      const shownBare = new Set(topSplit(topSplit(text, '; ')[0] || '', ', ').filter(t => !t.includes('(') && !t.includes(':')));
      return tickers.filter(t => shownBare.has(t) && (reason || (types.get ? (types.get(t) && !EQUITY.has(types.get(t)) && !eq.has(t)) : false)));
    };
    const badCo = rows.filter(r => unlabeled([...r.g.tickers], r.g.types, r.g.equity, r.g.reason, r.tickers).length);
    check('T2 /companies shows no preferred, debt, warrant, unit or unknown-type line bare, nor a ticker of an unresolved equity',
          badCo.length === 0, badCo.slice(0, 8).map(r => r.name + ' | ' + r.tickers).join('\n'));
    const typed = rows.filter(r => [...r.g.types.values()].some(t => !EQUITY.has(t)));
    check('T2 /companies has rows with non-equity lines to label', typed.length > 5, typed.length);
    const chainsT = JSON.parse(fs.readFileSync(path.join(site, 'chains.json'), 'utf8'));
    const mk = (chainsT.chains || []).flatMap(c => c.makers || []).filter(m => C.cikDigits(m.cik) && (m.tickers || []).length);
    const noSec = mk.filter(m => !Array.isArray(m.securities) || !m.securities.length);
    check('T2 every chain maker with a CIK and tickers carries its SEC lines (securities with security_type)', mk.length > 100 && noSec.length === 0,
          noSec.slice(0, 8).map(m => m.name + ' ' + m.cik).join('\n') || mk.length);
    const nonEqListing = mk.filter(m => (m.listings || []).some(l => { const t = l.split(':').pop().toUpperCase(); const s = (m.securities || []).find(x => x.ticker === t); return s && !EQUITY.has(s.security_type); }));
    check('T2 a chain maker\'s listings hold only its equity lines (never Nasdaq:GOOGN, Nasdaq:SMCIP, Nasdaq:NOVTU)', nonEqListing.length === 0,
          nonEqListing.slice(0, 8).map(m => m.name + ' | ' + m.listings.join(' / ')).join('\n'));
    const badParts = partRows.filter(([, r]) => {
      const types = new Map(Object.entries(C.securityTypes(r.securities))); if (!types.size && !r.equity_reason) return false;
      const eq = new Set([String(r.equity_ticker || '').toUpperCase()].filter(Boolean));
      return unlabeled(C.partsListings(r).tickers, types, eq, r.equity_reason, C.partsTickerText(r)).length > 0;
    });
    check('T2 the parts tables show no non-equity line bare', badParts.length === 0, badParts.slice(0, 8).map(([ch, r]) => `${ch}: ${r.name} | ${C.partsTickerText(r)}`).join('\n'));
    // R4 F1: the node pages' "Other companies found in SEC filings" (suppliers and buyers of a part; they carry no securities)
    // label every line from the dataset company of the same CIK (withCompanyIdentity), as /parts does
    const nodeRows = sets.flatMap(d => (d.parts || []).flatMap(p => [...(p.suppliers || []), ...(p.buyers || [])]).map(r => [d.chain, C.withCompanyIdentity(r, d.companies || [])]));
    const badNode = nodeRows.filter(([, r]) => {
      const types = new Map(Object.entries(C.securityTypes(r.securities))); if (!types.size && !r.equity_reason) return false;
      const eq = new Set([String(r.equity_ticker || '').toUpperCase()].filter(Boolean));
      return unlabeled(C.partsListings(r).tickers, types, eq, r.equity_reason, C.partsTickerText(r)).length > 0;
    });
    const codiNode = nodeRows.filter(([, r]) => C.cikDigits(r.cik) === '1345126');
    check('T2 node pages show no preferred, debt, warrant, unit or unknown-type line bare (CODI-PB reads "CODI-PB (preferred)")',
          nodeRows.length > 500 && badNode.length === 0 && codiNode.length > 0 && codiNode.every(([, r]) => /CODI-PB \(preferred\)/.test(C.partsTickerText(r))),
          badNode.slice(0, 8).map(([ch, r]) => `${ch}: ${r.name} | ${C.partsTickerText(r)}`).join('\n') || codiNode.map(([, r]) => C.partsTickerText(r)).join('\n'));
    const typedNode = nodeRows.filter(([, r]) => Object.values(C.securityTypes(r.securities)).some(t => !EQUITY.has(t)));
    check('T2 node pages have supplier or buyer rows with non-equity lines to label', typedNode.length > 20, typedNode.length);
    if (fs.existsSync(blf)) {
      const bl = JSON.parse(fs.readFileSync(blf, 'utf8')).companies || [];
      const badBl = bl.filter(c => {
        const labels = C.tickerLabels(c.tickers || [], C.securityTypes(c.securities), c.equity_ticker || '', C.securityListings(c.securities), c.equity_reason || '');
        return labels.some((l, i) => { const t = String(c.tickers[i]).toUpperCase(), ty = C.securityTypes(c.securities)[t];
          return l === t && (c.equity_reason || (ty && !EQUITY.has(ty) && t !== String(c.equity_ticker || '').toUpperCase())); });
      });
      check('T2 /backlog labels every ticker that is not the equity line', bl.length > 50 && badBl.length === 0, badBl.slice(0, 8).map(c => c.name).join('\n'));
      const withTypes = bl.filter(c => (c.tickers || []).length && !(c.securities || []).length && C.cikDigits(c.cik));
      check('T2 every backlog company with tickers carries its SEC lines', withTypes.length === 0, withTypes.slice(0, 8).map(c => c.name).join('\n'));
    }
  }
  // R4 identity display on the site's own data. F0: a maker without current SEC reports keeps its live home listing, with the
  // SEC facts as a coverage reason that cites the filing; F2: an ADS issuer's home listings are its own, never "parent"; F10: a
  // pending SPAC symbol is shown with its reason, and a CIK with no ticker and an unverified successor reads "listing unresolved"
  {
    const chainsR = JSON.parse(fs.readFileSync(path.join(site, 'chains.json'), 'utf8'));
    const makers = (chainsR.chains || []).flatMap(c => c.makers || []);
    const byCik = k => makers.filter(m => C.cikDigits(m.cik) === k);
    const kyo = byCik('57083');
    check('R4 F0 Kyocera keeps TSE:6971 in its Listing cell, with the SEC facts as a coverage reason citing the 20-F and the Form 25',
          kyo.length > 0 && kyo.every(m => { const t = C.makerListingText(m); return t.startsWith('TSE:6971 (no current SEC reports (latest periodic report 20-F 2018-06-27, 0001193125-18-204611)')
            && t.includes('US ADR delisted 2018-06-15, Form 25 0001193125-18-193509') && !/not an investable equity/.test(t); }),
          kyo.map(m => C.makerListingText(m)).join('\n'));
    const homeBad = makers.filter(m => C.notInvestable(m) && C.homeListings(m.listings || []).length && /not an investable equity/.test(C.makerListingText(m)));
    check('R4 F0 no maker with a live home listing reads "not an investable equity"', homeBad.length === 0,
          homeBad.slice(0, 8).map(m => m.name + ' | ' + C.makerListingText(m)).join('\n'));
    const spt = byCik('908732');
    check('R4 F2 Sinopec Shanghai\'s own SSE:600688 / HKEX:0338 listings are not shown as a parent\'s',
          spt.length > 0 && spt.every(m => { const t = C.makerListingText(m); return /^SSE:600688 \/ HKEX:0338 \(/.test(t) && !/parent/.test(t) && !/parent/.test(C.partsTickerText(m)); }),
          spt.map(m => C.makerListingText(m) + ' | ' + C.partsTickerText(m)).join('\n'));
    const mk = byCik('2052373');
    const mkIdx = new C.CompanyIndex(), mkG = mk.map(m => mkIdx.add(C.makerInput(m), m.name));
    check('R4 F10 /companies shows Mkango\'s proposed MKAR with its reason', mk.length > 0 && mkG.every(g => C.tickerText(g).startsWith('MKAR (proposed; ')),
          mkG.map(g => C.tickerText(g)).join('\n'));
    const unres = sets.flatMap(d => [...(d.companies || []), ...(d.rejected_companies || [])]).filter(c => c.equity_reason === 'EQUITY_UNRESOLVED' && (c.listing_status || {}).status === 'none');
    check('R4 F10 a CIK with no ticker and an unverified successor reads "equity listing unresolved", never "equity not listed"',
          unres.length > 0 && unres.every(c => C.identityShort(c).startsWith('equity listing unresolved') && !/not listed/.test(C.identityShort(c)) && C.identityText(c).includes('equity listing unresolved: ')),
          unres.slice(0, 6).map(c => c.name + ' | ' + C.identityShort(c) + ' | ' + C.identityText(c)).join('\n'));
    // a company registered by an 8-A with no periodic report on file: the coverage reason cites form, accession and date
    // (SK hynix, CIK 2120882, 8-A12B 0001193125-26-299071 2026-07-09)
    const reg = { cik: '0002120882', listings: ['KRX:000660'], equity_reason: 'EQUITY_UNRESOLVED',
                  reporting_status: { status: 'reports_not_current', date: '2026-07-09', form: '8-A12B', accession: '0001193125-26-299071' },
                  listing_status: { status: 'unresolved', scope: 'equity class' } };
    check('R4 a registration-only coverage reason cites the 8-A form, accession and date',
          C.coverageNote(reg) === 'no current SEC reports (no periodic report on file; registered: 8-A12B 0001193125-26-299071 2026-07-09); no verified US equity line',
          C.coverageNote(reg));
  }
  // R5 (round-5 findings): F-A a CIK whose home listing any maker row names shows it on every row of the CIK (the node page
  // passes homeListingsByCik), never "not an investable equity"; F-D a private maker's row carrying its buyer's CIK shows the
  // buyer as a related company, with no ticker of its own; Linde's verifier note reads SEC's exchange for LIN
  {
    const chainsR = JSON.parse(fs.readFileSync(path.join(site, 'chains.json'), 'utf8'));
    const makers = (chainsR.chains || []).flatMap(c => (c.makers || []).map(m => C.separateRelated(m)));
    const home = C.homeListingsByCik(makers);
    const cell = m => C.makerListingText(m, home.get(C.cikDigits(m.cik)));
    const inf = makers.filter(m => C.cikDigits(m.cik) === '1107457');
    check('R5 F-A Infineon (CIK 1107457) reads XETRA:IFX on every row, the gas-turbines IGBT row included',
          inf.length > 1 && inf.some(m => m.node_id === 'sic-igbt-power-modules') && inf.every(m => cell(m).startsWith('XETRA:IFX (')),
          inf.map(m => m.node_id + ' | ' + cell(m)).join('\n'));
    const hidden = makers.filter(m => (home.get(C.cikDigits(m.cik)) || []).length && /not an investable equity/.test(cell(m)));
    check('R5 F-A no maker row of a CIK with a known home listing reads "not an investable equity"', hidden.length === 0,
          hidden.slice(0, 8).map(m => m.name + ' | ' + cell(m)).join('\n'));
    for (const [ck, want] of [['1158838', 'TSE:6857'], ['1034983', 'TSE:6479'], ['2120882', 'KRX:000660'], ['16988', 'TSE:7751'], ['57083', 'TSE:6971']]) {
      const rows = makers.filter(m => C.cikDigits(m.cik) === ck);
      check(`R5 F-A CIK ${ck} reads ${want}`, rows.length > 0 && rows.every(m => cell(m).startsWith(want + ' (')), rows.map(cell).join('\n'));
    }
    const raw = (chainsR.chains || []).flatMap(c => c.makers || []);
    const vac = raw.filter(m => /^Vacuumschmelze \(VAC\), owned by Ara Partners, being acquired by Energy Fuels/.test(m.name || ''));
    const vacS = vac.map(m => C.separateRelated(m));
    check('R5 F-D Vacuumschmelze reads "private (being acquired by Energy Fuels, ...:UUUU)" with no CIK or ticker of its own',
          vac.length > 0 && vacS.every(m => /^private \(being acquired by Energy Fuels, NYSE( American)?:UUUU\)$/.test(cell(m))
            && !C.cikDigits(m.cik) && !(m.tickers || []).length && !m.equity_ticker && !C.makerInput(m).tickers.length),
          vacS.map(m => cell(m) + ' | ' + JSON.stringify(C.makerInput(m).tickers)).join('\n'));
    const vacRows = rows.filter(r => r.names.some(n => /^Vacuumschmelze \(VAC\), owned by/.test(n)));
    check('R5 F-D /companies does not merge Vacuumschmelze into Energy Fuels', vacRows.length > 0 && vacRows.every(r => !r.names.some(n => /^Energy Fuels/i.test(n)) && !/UUUU/.test(r.tickers)),
          vacRows.map(r => r.names.join(' / ') + ' | ' + r.tickers).join('\n'));
    const pub = { name: 'Energy Fuels Inc.', status: 'public', cik: '1385849', tickers: ['UUUU'], listings: ['NYSE American:UUUU'], equity_ticker: 'UUUU' };
    check('R5 F-D a public maker keeps its own CIK and listing', C.separateRelated(pub) === pub && C.makerListingText(pub) === 'NYSE American:UUUU');
    // the same row as the engine writes it once maker_identity keeps the buyer apart (no CIK; related_listings)
    const vacE = C.separateRelated({ name: 'Vacuumschmelze (VAC), owned by Ara Partners, being acquired by Energy Fuels', status: 'private', cik: null,
                                     tickers: [], listings: [], related_listings: ['NYSE American:UUUU'], listing: 'private (being acquired by Energy Fuels, NYSE American:UUUU)' });
    check('R5 F-D an engine row with related_listings reads the same, with no ticker of its own',
          C.makerListingText(vacE) === 'private (being acquired by Energy Fuels, NYSE American:UUUU)' && !C.makerInput(vacE).tickers.length, C.makerListingText(vacE));
    const lin = raw.filter(m => /NYSE:LIN/.test(m.spot_check || '') || /NYSE:LIN/.test(m.conflict || ''));
    check('R5 Linde\'s verifier note reads Nasdaq:LIN (SEC\'s exchange for LIN), never NYSE:LIN',
          lin.length > 0 && lin.every(m => { const t = C.secExchangeText(m.spot_check || m.conflict, m); return t.includes('Nasdaq:LIN') && !t.includes('NYSE:LIN'); }),
          lin.map(m => C.secExchangeText(m.spot_check || m.conflict, m)).join('\n'));
    check('R5 a verifier note naming a symbol the row does not list is unchanged',
          C.secExchangeText('see NYSE:ABC', { listings: ['Nasdaq:LIN'] }) === 'see NYSE:ABC');
    // a parts dataset gives each CIK's SEC status once (engine/discovery/parts.py compact_identity); the site's loader puts it
    // back on every row (expandPartsIdentity), as parts.expand_identity does
    const LS = { status: 'exchange_listed', exchange: 'NYSE' }, RS = { status: 'reporting' };
    const packed = { parts: [{ node_id: 'n', suppliers: [{ cik: '0000000001', name: 'A' }, { cik: '0000000001', name: 'A', listing_status: { status: 'otc' } },
                                                        { cik: '0000000003', name: 'B', listing_status: null, reporting_status: null }, { cik: null, name: 'R' }],
                                buyers: [{ cik: '2', name: 'Buyer' }] }],
                     companies: [{ cik: '0000000001', name: 'A', listing_status: LS, reporting_status: RS }], identities: { 2: { listing_status: LS } } };
    const ex = C.expandPartsIdentity(packed), s0 = ex.parts[0].suppliers;
    check('R5 parts rows take their CIK\'s SEC status from the dataset company or the identities map, never over their own',
          !('identities' in ex) && s0[0].listing_status === LS && s0[0].reporting_status === RS && s0[1].listing_status.status === 'otc' && s0[1].reporting_status === RS
            && s0[2].listing_status === null && s0[2].reporting_status === null && !('listing_status' in s0[3]) && ex.parts[0].buyers[0].listing_status === LS
            && !('reporting_status' in ex.parts[0].buyers[0]),
          JSON.stringify(ex));
    const plain = { parts: [{ node_id: 'n', suppliers: [{ cik: '1', name: 'A' }] }], companies: [{ cik: '1', listing_status: LS }] };
    check('R5 a parts file written without the identities map is read as it is', C.expandPartsIdentity(plain) === plain);
  }
  // pairs the old ticker-text merge joined (a parent's symbol in a delisted maker's listing text, a composite row's first
  // company, a foreign symbol another US company owns): no row holds members of both
  for (const [a, b] of [[/^Chart Industries/i, /^Baker Hughes/i], [/^Servotronics/i, /^TransDigm/i], [/^Chlor-alkali majors/i, /^Dow\b/i],
                        [/^Capstone Energy Plus; Tecogen/i, /^Tecogen\b/i], [/^Universal Stainless/i, /^Aperam/i], [/^Air Liquide$/i, /^C3\.?ai/i],
                        [/^Rolls-Royce/i, /^Richtech/i], [/^Danieli/i, /^Dana\b/i], [/^AT&S/i, /^ATS Corp/i], [/^Rain Carbon/i, /^Rain Enhancement/i]]) {
    const both = rows.filter(r => has(r, a) && has(r, b));
    check(`C4 ${a.source} and ${b.source} are not one row`, both.length === 0, both.map(r => r.names.join(' / ') + ' | ' + r.tickers).join('\n'));
  }
  // L: listing labels (D1 findings 0 and 7). A venue list is never glued to a symbol list ("TSX / NYSE:CG / CGAU"): the Listing
  // cell of every chain maker (makerListingText) and of every company in several chains (pairListingText) pairs them.
  // the second form is the finding's own pattern, with a following listing that has its own venue allowed (A:1 / B:2 / C:3)
  const GLUED = [C.GLUED_LISTING, /\/ [A-Z ]+:[^ ]+ \/ (?![A-Za-z][A-Za-z ]*:)/];
  const glued = s => GLUED.some(rx => rx.test(s));
  for (const [inp, want] of [['TSX / NYSE:CG / CGAU', 'TSX:CG / NYSE:CGAU'], ['TWSE / NYSE:2330.TW / TSM', 'TWSE:2330 / NYSE:TSM'],
                             ['NYSE/TWSE:ASX / 3711', 'NYSE:ASX / TWSE:3711'], ['NYSE / TWSE:UMC / 2303', 'NYSE:UMC / TWSE:2303'],
                             ['HKEX/SSE:1133 / 600875 / 601727', '1133 / 600875 / 601727 (listings unpaired: HKEX / SSE)'],
                             ['no current listing (delisted 2025-01-23); parent Euronext Amsterdam:APAM', 'no current listing (delisted 2025-01-23); parent Euronext Amsterdam:APAM'],
                             ['not an investable equity (equity delisted 2025-01-23; reporting terminated 2025-02-03); parent Euronext Amsterdam:APAM',
                              'not an investable equity (equity delisted 2025-01-23; reporting terminated 2025-02-03); parent Euronext Amsterdam:APAM'],
                             ['NYSE:PKE', 'NYSE:PKE']])
    check(`L1 ${inp} reads ${want}`, C.pairListingText(inp) === want && !glued(C.pairListingText(inp)), C.pairListingText(inp));
  check('L1 the glued forms are caught', ['TSX / NYSE:CG / CGAU', 'TWSE / NYSE:2330.TW / TSM', 'NYSE/TWSE:ASX / 3711', 'TWSE/NYSE:2330/TSM'].every(glued)
        && !['TSX:CG / NYSE:CGAU', 'TWSE:2330 / NYSE:TSM / OTC:TSMWF', 'Nasdaq Stockholm:ATCO A / Nasdaq Stockholm:ATCO B', 'AZAD (listings unpaired: NSE / BSE)'].some(glued));
  check('L2 a two-venue two-ticker maker with a CIK reads its SEC-checked listings',
        C.makerListingText({ listing: 'TSX / NYSE:CG / CGAU', cik: '1854640', listings: ['TSX:CG', 'NYSE:CGAU'], listing_status: { status: 'listed' } }) === 'TSX:CG / NYSE:CGAU'
        && C.makerListingText({ listing: 'TWSE / NYSE:2330 / TSM', cik: '1046179', listings: ['TWSE:2330', 'NYSE:TSM', 'OTC:TSMWF'], listing_status: { status: 'listed' } }) === 'TWSE:2330 / NYSE:TSM'
        && C.makerListingText({ listing: 'TSX / NYSE:CG / CGAU' }) === 'TSX:CG / NYSE:CGAU'
        && C.makerListingText({ listing: 'TSX / NYSE:CG / CGAU', cik: '1854640', listings: ['TSX:CG', 'NYSE:CGAU'], listing_status: { status: 'exchange_listed', ticker: 'CGAU', exchange: 'NYSE', security_type: 'common' } }) === 'TSX:CG / NYSE:CGAU'
        && C.makerListingText({ listing: 'no current listing (delisted 2026-07-16)', cik: '892553', listings: ['NYSE:GTLS'], listing_status: { status: 'delisted' } }) === 'no current listing (delisted 2026-07-16)'
        && C.makerListingText({ listing: 'not an investable equity (equity security unresolved)', cik: '1348952', listings: ['NYSE:ELC'], ...ELC }) === 'not an investable equity (equity security unresolved)');
  const chainsL = JSON.parse(fs.readFileSync(path.join(site, 'chains.json'), 'utf8'));
  const cells = [];
  const homeL = C.homeListingsByCik((chainsL.chains || []).flatMap(c => c.makers || []));
  for (const c of chainsL.chains || []) for (const m0 of c.makers || []) { const m = C.separateRelated(m0); cells.push([`${c.chain}/${m.node_id} ${m.name}`, C.makerListingText(m, homeL.get(C.cikDigits(m.cik)))]); }
  for (const co of (chainsL.connections || {}).companies || []) cells.push([`connections ${co.name}`, C.pairListingText(co.listing)]);
  const bad = cells.filter(([, t]) => glued(t));
  check('L3 no chain maker or connections company shows a glued listing', cells.length > 100 && bad.length === 0, bad.slice(0, 10).map(x => x.join(' | ')).join('\n') || cells.length);

  // R2-I F3: a company without current SEC reports (a Form 25, a Form 15, reports not current, not registered) carries a reason
  // that cites the filing (form, accession and date) or SEC's ticker file, wherever a not-investable reason is shown: the
  // /companies ticker cell, a chain maker's Listing cell (node pages) and /connections (groups and their members)
  {
    const FACT = /(equity delisted|ADS delisted|equity class delisted|reporting terminated|reports not current|not registered|deregistered|withdrawn|no current listing)/;
    const cites = t => C.ACCESSION.test(t) || /SEC company_tickers(_exchange)?\.json/.test(t);
    const uncited = xs => xs.filter(([, t]) => FACT.test(t) && /not an investable equity|no current listing|ADS delisted|reports not current/.test(t) && !cites(t));
    const coCells = rows.map(r => [`/companies ${r.name}`, r.tickers]);
    const mkCells = cells.filter(([w]) => !w.startsWith('connections '));
    const cn = (chainsL.connections || {}).companies || [];
    const cnCells = cn.flatMap(co => [[`/connections ${co.name}`, C.pairListingText(co.listing)], ...(co.members || []).map(m => [`/connections ${co.name} member ${m.name}`, C.pairListingText(m.listing)])]);
    for (const [label, xs] of [['/companies', coCells], ['node pages (chain makers)', mkCells], ['/connections', cnCells]]) {
      const u = uncited(xs), n = xs.filter(([, t]) => FACT.test(t)).length;
      check(`F3 ${label}: every not-investable reason of a company without current SEC reports cites its filing (${n} with such a fact)`, xs.length > 0 && u.length === 0,
            u.slice(0, 8).map(x => x.join(' | ')).join('\n'));
    }
    // R2-I F1: Universal Stainless (CIK 931584, Aperam's subsidiary) is findable on /connections under its own name, with its own
    // delisting and Form 15; the Aperam group keeps Aperam's own listing
    const ape = cn.filter(co => /^Aperam\b/.test(co.name));
    const usm = ape.flatMap(co => co.members || []).filter(m => C.cikDigits(m.cik) === '931584');
    check('F1 /connections: the Aperam group reads Euronext Amsterdam:APAM (with the SEC ticker file\'s reason, R5 F3), Universal Stainless is its member with its own reason',
          ape.length === 1 && /^Euronext Amsterdam:APAM( \(not in SEC's ticker file \(no company of this name in SEC company_tickers_exchange\.json, read [\d-]+\)\))?$/.test(ape[0].listing) && usm.length === 1 && /^Universal Stainless/.test(usm[0].name)
            && usm[0].listing.includes('25-NSE 0001354457-25-000037') && usm[0].listing.includes('15-12G 0001193125-25-018936') && usm[0].listing.endsWith('; parent Euronext Amsterdam:APAM'),
          JSON.stringify(ape.map(co => [co.name, co.listing, co.members || []])));
    const noOwn = cn.filter(co => !/^parent /.test(co.listing || '') && /not an investable equity[^;]*\); parent /.test(co.listing || '') && (co.members || []).length);
    check('F1 /connections: no group with members shows a member\'s not-investable reason as its own listing', noOwn.length === 0, noOwn.map(co => co.name + ' | ' + co.listing).join('\n'));
  }
  // R5-I (identity and display): F3 a listed maker with no SEC company reads its home listing with the SEC ticker file's reason,
  // as an ex-filer's does; F2/F5 one issuer's rows with and without its CIK read alike (Mkango's pending MKAR); F5 a SPAC's
  // ticker on a private maker's row carries its type (REEcycle, HCAC); F4 buyer and former tickers carry their types
  {
    const NOTE = "not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)";
    const idx = new C.CompanyIndex();
    const saf = idx.add(C.makerInput({ name: 'Safran', status: 'public', cik: null, listings: ['Euronext Paris:SAF'], sec_coverage: NOTE }), 's1');
    check('R5-I F3 /companies: a listed maker with no SEC company shows its listing with the ticker file\'s reason',
          C.tickerText(saf) === `Euronext Paris:SAF; ${NOTE}`, C.tickerText(saf));
    check('R5-I F3 node page: the Listing cell reads like an ex-filer\'s ("TSE:7011 (not in SEC\'s ticker file (...))")',
          C.makerListingText({ name: 'Mitsubishi Heavy Industries', status: 'public', cik: null, listing: 'TSE:7011', listings: ['TSE:7011'], sec_coverage: NOTE }) === `TSE:7011 (${NOTE})`
            && C.makerListingText({ name: 'X', status: 'private', cik: null, listing: 'private', listings: [], sec_coverage: NOTE }) === 'private'
            && C.makerListingText({ name: 'Safran Ceramics', status: 'subsidiary', cik: null, listing: 'parent Euronext Paris:SAF', listings: [], parent_listing: 'Euronext Paris:SAF', sec_coverage: NOTE }).indexOf(NOTE) < 0,
          C.makerListingText({ name: 'Mitsubishi Heavy Industries', status: 'public', cik: null, listing: 'TSE:7011', listings: ['TSE:7011'], sec_coverage: NOTE }));
    check('R5-I F3 a parts research row with no CIK carries the reason; a row with a CIK never does',
          C.partsTickerText({ name: 'Safran', cik: null, listings: ['Euronext Paris:SAF'], sec_coverage: NOTE }) === `Euronext Paris:SAF; ${NOTE}`
            && !C.partsTickerText({ name: 'Y', cik: '1', tickers: ['Y'], listings: [], sec_coverage: NOTE }).includes(NOTE),
          C.partsTickerText({ name: 'Safran', cik: null, listings: ['Euronext Paris:SAF'], sec_coverage: NOTE }));
    // a listing whose venues cannot be paired with its symbols reads that way, with the same reason (Azad on NSE/BSE, Kenmare)
    const azad = C.makerListingText({ name: 'Azad Engineering', status: 'public', cik: null, listing: 'AZAD (listings unpaired: NSE / BSE)', listings: [], sec_coverage: NOTE });
    const kmr = C.partsTickerText({ name: 'Kenmare Resources plc', cik: null, tickers: ['KMR'], exchange: 'LSE / EURONEXT DUBLIN', listings: [], sec_coverage: NOTE });
    check('R5-I F3 an unpaired listing outside the US keeps its label and takes the reason; a US-only or private one does not',
          azad === `AZAD (listings unpaired: NSE / BSE); ${NOTE}` && kmr === `KMR (listings unpaired: LSE / EURONEXT DUBLIN); ${NOTE}`
            && C.makerListingText({ name: 'U', status: 'public', cik: null, listing: 'U (listings unpaired: NYSE / Nasdaq)', listings: [], sec_coverage: null }) === 'U (listings unpaired: NYSE / Nasdaq)'
            && C.partsTickerText({ name: 'U', cik: null, tickers: ['U'], exchange: 'NYSE / Nasdaq', listings: [], sec_coverage: NOTE }) === ''
            && C.partsTickerText({ name: 'Azad Engineering', cik: null, tickers: [], listings: [], sec_coverage: NOTE }) === '',
          [azad, kmr].join('\n'));
    const fmr = C.partsTickerText({ name: 'Z', cik: '1', tickers: ['ABC'], equity_ticker: 'ABC', former_tickers: ['ABCW', 'OLD'],
                                     securities: [{ ticker: 'ABC', security_type: 'common', listing: 'exchange_listed' }, { ticker: 'ABCW', security_type: 'warrant', listing: 'delisted' }] });
    check('R5-I F4 a former ticker carries the type its SEC lines give it, else "type unknown"', /formerly ABCW \(warrant; delisted\), OLD \(type unknown\)/.test(fmr), fmr);
    // the site's own data, once it is rebuilt with the coverage file (identity_conflicts writes site/coverage.json)
    const covFile = path.join(site, 'coverage.json');
    if (!fs.existsSync(covFile)) console.log('note R5-I: no site/coverage.json here (built by engine/discovery/identity_conflicts.py); the site-data checks are skipped');
    else {
      const cov = coverageOf(site), chainsI = JSON.parse(fs.readFileSync(path.join(site, 'chains.json'), 'utf8'));
      const makers = (chainsI.chains || []).flatMap(c => (c.makers || []).map(m => siteMaker(C, cov, m)));
      const home = C.homeListingsByCik(makers), cell = m => C.makerListingText(m, home.get(C.cikDigits(m.cik)));
      for (const [rx, want] of [[/^Mitsubishi Heavy Industries\b/, '(TSE):7011'], [/^Safran( \(|$)/, '(Euronext Paris|EPA):SAF']]) {
        const rows = makers.filter(m => rx.test(m.name || '') && !C.cikDigits(m.cik) && !/subsidiary/.test(m.status || ''));
        check(`R5-I F3 ${rx.source} reads ${want} with the SEC ticker file's reason on every row`,
              rows.length > 0 && rows.every(m => new RegExp(`^${want} \\(not in SEC's ticker file \\(no company of this name in SEC company_tickers_exchange\\.json, read \\d{4}-\\d\\d-\\d\\d\\)\\)$`).test(cell(m))),
              rows.map(m => m.node_id + ' | ' + cell(m)).join('\n'));
      }
      const unp = makers.filter(m => !C.cikDigits(m.cik) && /^(Azad Engineering|Kenmare Resources)\b/.test(m.name || '') && /\(listings unpaired: /.test(m.listing || ''));
      check('R5-I F3 an unpaired listing outside the US (Azad, Kenmare) reads with the SEC ticker file\'s reason',
            unp.every(m => /\(listings unpaired: [^)]*\); (not in SEC's ticker file|SEC registration not checked) \(/.test(cell(m))), unp.map(m => m.name + ' | ' + cell(m)).join('\n'));
      const mk = makers.filter(m => /^Mkango Rare Earths\b/.test(m.name || ''));
      check('R5-I F5 every "Mkango Rare Earths" row reads the pending MKAR, with or without a CIK of its own in the research',
            mk.length >= 4 && mk.every(m => C.cikDigits(m.cik) === '2052373' && cell(m).startsWith('MKAR (proposed; ')), mk.map(m => m.name + ' | ' + cell(m)).join('\n'));
      const hc = makers.filter(m => /\bHCAC\b/.test(cell(m)));
      check('R5-I F5 HCAC is shown only with its type label', hc.length > 0 && hc.every(m => !/HCAC(?! \()/.test(cell(m)) && /HCAC \((SPAC; )?type unknown\)/.test(cell(m))),
            hc.map(m => m.name + ' | ' + cell(m)).join('\n'));
      const gone = makers.filter(m => /^(SPTS Technologies \(KLA\)|Soitec S\.A\.)$/.test(m.name || ''));
      check('R5-I F24 SPTS (KLA) and Soitec S.A. rows are merged into their issuer\'s row of the same node', gone.length === 0, gone.map(m => m.node_id + ' ' + m.name).join('\n'));
      for (const [nm, want] of [['Syensqo', 'Euronext Brussels:SYENS'], ['Rolls-Royce', 'LSE:RR.'], ['ElvalHalcor (Halcor copper tube)', 'Athens:ELHA']]) {
        const rows = makers.filter(m => m.name === nm);
        check(`R5-I F22 the split row ${nm} keeps its company's listing ${want}`, rows.length > 0 && rows.every(m => cell(m).startsWith(want)), rows.map(cell).join('\n'));
      }
      const coRows = rows.filter(r => r.names.some(n => /^Safran$/.test(n)));
      check('R5-I F3 /companies: Safran reads its listing with the ticker file\'s reason', coRows.length === 1 && /^(Euronext Paris|EPA):SAF; not in SEC's ticker file/.test(coRows[0].tickers),
            coRows.map(r => r.tickers).join('\n'));
      const built = sets.filter(d => 'sec_coverage' in d);
      if (!built.length) console.log('note R5-I: the parts datasets here predate add_row_identity; the buyer checks are skipped');
      for (const d0 of built) {
        const d = C.expandPartsIdentity(d0);
        const bare = [];
        for (const p of d.parts || []) for (const b of p.buyers || []) {
          if (!C.cikDigits(b.cik) || !(b.tickers || []).length) continue;
          const r = C.withCompanyIdentity(b, d.companies || []), t = C.partsTickerText(r), types = C.securityTypes(r.securities);
          if (!Object.keys(types).length) { bare.push(`${b.name}: no SEC lines`); continue; }
          for (const tk of b.tickers || []) if (String(tk).toUpperCase() !== String(r.equity_ticker || '').toUpperCase() && !EQUITY.has(types[String(tk).toUpperCase()]) && !new RegExp(`\\b${String(tk).replace(/[.*+?^${}()|[\]\\]/g, '\\$&')} \\(`).test(t)) bare.push(`${b.name}: ${tk} | ${t}`);
        }
        check(`R5-I F4 ${d0.chain}: every buyer ticker that is not an equity class carries its type`, bare.length === 0, bare.slice(0, 8).join('\n'));
      }
    }
  }
  // R6-I (identity): "not in SEC's ticker file" only when the file has nothing for the company (else "SEC registration not
  // checked (...)"); a private maker never carries its buyer's or a SPAC's CIK, tickers or listing (Vacuumschmelze, Energy
  // Fuels; REEcycle, Hall Chadwick Acquisition Corp CIK 2079013); a public maker whose research gives no usable symbol reads
  // "listing not verified (research names TSE)" with the reason; parts rows take the CIK the issuer's chain rows carry
  {
    const NOTE = "not in SEC's ticker file (no company of this name in SEC company_tickers_exchange.json, read 2026-12-12)";
    const UNCHECKED = 'SEC registration not checked (SEC company_tickers_exchange.json, read 2026-12-12, lists JEOL LTD/ADR (CIK 2089509); not verified as this company)';
    const unv = { name: 'Tateho Chemical Industries Co., Ltd.', status: 'public', cik: null, listing: 'listing not verified (research names TSE)', listings: [], sec_coverage: NOTE };
    const idx = new C.CompanyIndex(), g = idx.add(C.makerInput(unv), 'n1');
    check('R6-I a public maker whose listing the research does not give reads "listing not verified (research names ...)" with the reason, on the node page and /companies',
          C.makerListingText(unv) === `listing not verified (research names TSE); ${NOTE}` && C.tickerText(g) === `listing not verified (research names TSE); ${NOTE}`,
          [C.makerListingText(unv), C.tickerText(g)].join('\n'));
    check('R6-I a "SEC registration not checked" reason stands beside the home listing as the ticker file\'s other reason does',
          C.makerListingText({ name: 'JEOL Ltd.', status: 'public', cik: null, listing: 'TSE:6951', listings: ['TSE:6951'], sec_coverage: UNCHECKED }) === `TSE:6951 (${UNCHECKED})`);
    const rel = 'private (being acquired by Energy Fuels, NYSE American:UUUU)';
    check('R6-I a parts row of a private maker being bought shows the buyer only in its note, never as its own ticker',
          C.partsTickerText({ name: 'Vacuumschmelze (VAC), owned by Ara Partners, being acquired by Energy Fuels', cik: null, tickers: [], listings: [], listing: rel,
                              related_listings: ['NYSE American:UUUU'] }) === rel);
    const tat = { name: 'Saginomiya Seisakusho', source: 'research', cik: null, tickers: [], exchange: 'TSE', listings: [], listing: 'listing not verified (research names TSE)', sec_coverage: NOTE };
    const tg = new C.CompanyIndex().add(C.partsInput(tat), 'p1');
    check('R6-I a parts row or company whose listing the research does not give reads it with the reason (node page, /parts, /companies)',
          C.partsTickerText(tat) === `listing not verified (research names TSE); ${NOTE}` && C.tickerText(tg) === `listing not verified (research names TSE); ${NOTE}`,
          [C.partsTickerText(tat), C.tickerText(tg)].join('\n'));
    check('R6-I a subsidiary\'s parent listing whose symbol cannot be paired with its venues reads as the chain row does',
          C.partsTickerText({ name: 'Elval Halcor (Cenergy Holdings)', cik: null, tickers: [], listings: [], parent_listing: 'Euronext Brussels/Athens:CENER' })
            === 'parent CENER (listings unpaired: Euronext Brussels / Athens)',
          C.partsTickerText({ name: 'Elval Halcor (Cenergy Holdings)', cik: null, tickers: [], listings: [], parent_listing: 'Euronext Brussels/Athens:CENER' }));
    const covFile = path.join(site, 'coverage.json');
    if (!fs.existsSync(covFile)) console.log('note R6-I: no site/coverage.json here; the site-data checks are skipped');
    else {
      const cov = coverageOf(site), chainsI = JSON.parse(fs.readFileSync(path.join(site, 'chains.json'), 'utf8'));
      const makers = (chainsI.chains || []).flatMap(c => (c.makers || []).map(m => siteMaker(C, cov, m)));
      const home = C.homeListingsByCik(makers), cell = m => C.makerListingText(m, home.get(C.cikDigits(m.cik)));
      const BUYER = { Vacuumschmelze: '1385849', REEcycle: '2079013' };
      for (const [nm, ck] of Object.entries(BUYER)) {
        const rows = makers.filter(m => new RegExp(`^${nm}\\b`).test(m.name || ''));
        check(`R6-I ${nm} rows carry no CIK of their buyer or SPAC (CIK ${ck}) and show its symbol only in the typed note`,
              rows.length > 0 && rows.every(m => C.cikDigits(m.cik) !== ck && !(m.tickers || []).length && !(m.listings || []).length
                && !/\b(UUUU|HCAC)\b(?! \(SPAC; type unknown\)|\))/.test(cell(m))),
              rows.map(m => m.node_id + ' | ' + m.name + ' | ' + m.cik + ' | ' + cell(m)).join('\n'));
      }
      const ph = makers.filter(m => /^(Tateho Chemical Industries Co\.|Konoshima Chemical|Saginomiya Seisakusho|Chang Chun Group|Cobetter Filtration)/.test(m.name || '') && /public/.test(m.status || ''));
      check('R6-I former placeholder rows read "listing not verified (research names ...)" with the SEC ticker file\'s reason',
            ph.length >= 6 && ph.every(m => /^listing not verified( \(research names [^)]+\))?; (not in SEC's ticker file|SEC registration not checked) \(/.test(cell(m))),
            ph.map(m => m.node_id + ' | ' + m.name + ' | ' + cell(m)).join('\n'));
      const carried = new Set(makers.map(m => C.cikDigits(m.cik)).filter(Boolean));
      const raw = JSON.parse(fs.readFileSync(covFile, 'utf8')) || {};
      const said = Object.entries(raw.unmatched || {}).filter(([n, v]) => (String(v).match(/CIK (\d+)/g) || []).some(x => carried.has(x.slice(4))));
      check('R6-I site/coverage.json never says "not verified as this company" of a CIK a chain row carries', said.length === 0, said.slice(0, 6).join('\n'));
      for (const d0 of sets.filter(d => 'sec_coverage' in d)) {
        const d = C.expandPartsIdentity(d0), pc = d.sec_coverage || {};
        const bad = Object.entries(pc.unmatched || {}).filter(([n, v]) => (String(v).match(/CIK (\d+)/g) || []).some(x => carried.has(x.slice(4))));
        check(`R6-I ${d0.chain}: the parts file never says "not verified as this company" of a CIK the issuer's chain rows carry`, bad.length === 0, bad.slice(0, 6).join('\n'));
        const own = [];
        for (const p of d.parts || []) for (const k of ['suppliers', 'rejected']) for (const r of p[k] || []) {
          const m = /^(Vacuumschmelze|REEcycle)\b/.exec(r.name || '');
          if (m && (C.cikDigits(r.cik) === BUYER[m[1]] || (r.tickers || []).length || (r.listings || []).length)) own.push(`${p.node_id} | ${r.name} | ${r.cik} | ${(r.tickers || []).join(',')}`);
        }
        check(`R6-I ${d0.chain}: no Vacuumschmelze or REEcycle parts row carries its buyer's or SPAC's CIK or tickers`, own.length === 0, own.slice(0, 6).join('\n'));
      }
    }
  }
};
