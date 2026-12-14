// Regression checks for sectors/datacenter/site/index.html (findings on commit 316de4c, area "page").
// Usage: NODE_PATH=$(npm root -g) node tests/page/page_test.cjs sectors/datacenter/site
// Serves the site with python -m http.server on a free port, loads it in chromium, and checks:
//  real data: no page errors; table and panel behaviours for each finding
//  hostile data (served through route interception): no script runs and no javascript: links
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const net = require('net');
const fs = require('fs');
const path = require('path');

const SITE = path.resolve(process.argv[2] || '.');
let failures = 0, passes = 0;
function check(name, cond, detail) {
  if (cond) { passes++; console.log('ok   ' + name); }
  else { failures++; console.log('FAIL ' + name + (detail !== undefined ? '\n     ' + String(detail).slice(0, 600) : '')); }
}
const freePort = () => new Promise(r => { const s = net.createServer(); s.listen(0, '127.0.0.1', () => { const p = s.address().port; s.close(() => r(p)); }); });
const wait = ms => new Promise(r => setTimeout(r, ms));

async function waitUp(url) {
  for (let i = 0; i < 100; i++) {
    try { if (await new Promise(res => { const q = require('http').get(url, r => { r.resume(); res(r.statusCode === 200); }); q.on('error', () => res(false)); })) return; } catch (e) {}
    await wait(100);
  }
  throw new Error('server did not start');
}

async function openPage(browser, base, routes) {
  const page = await browser.newPage();
  const errors = [];
  page.on('pageerror', e => errors.push('pageerror: ' + e.message));
  page.on('console', m => { if (m.type() === 'error' && !/fonts\.(googleapis|gstatic)/.test(m.text()) && !/ERR_|Failed to load resource/.test(m.text())) errors.push('console: ' + m.text()); });
  page.on('dialog', d => { errors.push('dialog: ' + d.message()); d.dismiss(); });
  // no network outside the local server (fonts)
  await page.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  for (const [file, body] of Object.entries(routes || {}))
    await page.route(base + '/' + file, r => r.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(body) }));
  await page.goto(base + '/index.html');
  await page.waitForFunction(() => document.querySelector('#prio tbody tr') || document.querySelector('#prio-sec').hidden, null, { timeout: 15000 });
  return { page, errors };
}

// The reverse-valuation calculator's multiples for a company, worked out the way index.html works them out (rv(): calc),
// from the company's page data (market_cap, f.revenue_ttm, f.revenue_q) and the inputs the calculator shows (#rv-m, #rv-pe,
// #rv-mg, #rv-dl); the money labels come from the page's own fmt. { ttm, q4 } are strings such as 'N.N×' (null when the
// page shows none), ttmBase and q4Base the revenue labels.
function calcStrings(c, inp, fmtv) {
  const f = c.f || {}, cap = c.market_cap;
  const ttm = f.revenue_restated ? null : f.revenue_ttm > 0 ? f.revenue_ttm : null, q4 = f.revenue_q > 0 ? f.revenue_q * 4 : null;
  const m = inp.m, pe = inp.pe, mgp = inp.mg, dlp = inp.dl;
  const mg = mgp / 100, fut = cap * m * (1 + dlp / 100), ni = fut / pe, rev = ni / mg;
  return { ttm: ttm ? (rev / ttm).toFixed(1) + '×' : null, q4: q4 ? (rev / q4).toFixed(1) + '×' : null,
           ttmBase: ttm ? fmtv(ttm) : null, q4Base: q4 ? fmtv(q4) : null };
}
// the page's own money formatter (its fmt sits inside a block, out of reach of page.evaluate), read from the page source
function pageFmt() {
  const m = fs.readFileSync(path.join(SITE, 'index.html'), 'utf8').match(/^const fmt=(v=>[^\n]*?);?[ \t]*$/m);
  if (!m) throw new Error('fmt not found in index.html');
  return new Function('return (' + m[1] + ')')();
}
async function calcExpected(page, c) {
  const inp = await page.evaluate(() => Object.fromEntries(['m', 'pe', 'mg', 'dl'].map(i => [i, parseFloat(document.querySelector('#rv-' + i).value)])));
  return calcStrings(c, inp, pageFmt());
}
const reEsc = s => String(s).replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
// "<label> <multiple> <base>", with any white space between the parts, as the calculator's output reads
const multipleRx = (label, multiple, base) => new RegExp(reEsc(label) + '\\s*' + reEsc(multiple) + '\\s*' + reEsc(base));

const rowText = (page, t) => page.evaluate(t => { const b = document.querySelector(`#prio [data-rv="${t}"]`); return b ? b.closest('tr').innerText : null; }, t);
const cellHTML = (page, t, i) => page.evaluate(([t, i]) => { const b = document.querySelector(`#prio [data-rv="${t}"]`); return b ? b.closest('tr').cells[i].innerText : null; }, [t, i]);
async function openRv(page, t) {
  await page.click(`#prio [data-rv="${t}"]`);
  return page.evaluate(() => document.querySelector('#rv').innerText);
}

(async () => {
  const port = await freePort();
  const srv = spawn('python3', ['-m', 'http.server', String(port), '--bind', '127.0.0.1', '--directory', SITE], { stdio: 'ignore' });
  const base = `http://127.0.0.1:${port}`;
  const browser = await chromium.launch();
  try {
    await waitUp(base + '/index.html');
    const scores = JSON.parse(fs.readFileSync(path.join(SITE, 'scores.json')));
    const byT = Object.fromEntries(scores.companies.map(c => [c.ticker, c]));

    // ---------------------------------------------------------------- real data
    {
      const { page, errors } = await openPage(browser, base);
      await page.click('[data-p="all"]');
      check('real data: page loads, prio table filled', await page.$$eval('#prio tbody tr', r => r.length) > 10);

      // finding 7: customer-investment column lists every investment, warrants by shares and dilution, non-customers marked
      if (byT.AXTI) {
        const t = await cellHTML(page, 'AXTI', 6);
        check('F7 AXTI column lists Lumentum and Coherent', /Lumentum/.test(t) && /Coherent/.test(t) && /capacity prepayment/.test(t), t);
      }
      if (byT.BLZE) {
        const t = await cellHTML(page, 'BLZE', 6);
        check('F7 BLZE warrant shows shares and dilution, not a dash', /4,194,876 shares/.test(t) && /up to 6\.6% dilution/.test(t) && !/warrants\s*–/.test(t), t);
      }
      if (byT.NLST) {
        const t = await cellHTML(page, 'NLST', 6);
        check('F7 NLST non-customer purchase is marked', /not as a customer/.test(t), t);
        const rv = await openRv(page, 'NLST');
        check('F7 NLST panel does not call it a customer investment', /Investment, not as a customer/.test(rv) && !/Customer investment: Micron/.test(rv), rv);
      }

      // finding 2: a dilutive investment with unknown dilution says so; debt and liability both shown
      if (byT.SVCO) {
        const rv = await openRv(page, 'SVCO');
        check('F2 SVCO convertible note: debt and potential dilution unknown', /adds debt \$10(\.0)?M; potential dilution unknown \(/.test(rv), rv);
      }
      if (byT.AXTI) {
        const rv = await openRv(page, 'AXTI');
        check('F2 AXTI deposits: liability, no dilution clause', /Lumentum capacity reservation deposits \$87M[^\n]*adds a liability \$4[34](\.5)?M\./.test(rv) && !/Lumentum[^\n]*dilution/.test(rv), rv);
      }

      // finding 3: committed total split by status, no "Active individual contracts"
      if (byT.DUOT && byT.DUOT.contracts) {
        const rv = await openRv(page, 'DUOT');
        check('F3 DUOT summary is not labelled active', !/Active individual contracts/.test(rv), rv);
        // the anchor contract's year is "more than $6.5M a month" x 12: "at least" once score.py exports annual_qualifier,
        // until then the page cannot tell and must not show it as exact
        const anchorQ = byT.DUOT.contracts.contracts.some(x => 'annual_qualifier' in x);
        check('F3 DUOT summary splits active and signed-not-billing', (anchorQ ? /active at least \$78M; signed, not yet billing at least \$162M/ : /active \$78M \(may be a minimum or an estimate\); signed, not yet billing at least \$162M/).test(rv), rv.match(/Signed contracts[^\n]*/));
        check('F3 only not-yet-billing contracts are said to depend on conditions', /Contracts not yet billing depend on the conditions in the table\./.test(rv) && !/Only active contracts are billing/.test(rv), rv.match(/Signed contracts[^\n]*/));
        const anchor = rv.match(/DUOT-COLUMBUS-ANCHOR-HOSTING-5MW[\s\S]{0,160}/);
        check('F4 DUOT anchor year is qualified (> when exported, else flagged)', anchorQ ? /DUOT-COLUMBUS-ANCHOR-HOSTING-5MW[\s\S]{0,120}> \$78M/.test(rv) : /DUOT-COLUMBUS-ANCHOR-HOSTING-5MW[\s\S]{0,120}\$78M\s+may be a minimum or an estimate/.test(rv), anchor);
        // finding 4: qualifiers on per-year values derived from a "more than" total
        check('F4 DUOT Axe row: > on total and on a year', /> \$500M\s+5 y\s+> \$100M\s+> \$100M/.test(rv), rv.match(/Axe Compute[^\n]*\n[^\n]*\n?[^\n]*/));
      }
      // finding 4: estimated total gets ~
      if (byT.BLZE) {
        const rv = await openRv(page, 'BLZE');
        check('F4 BLZE estimated total shows ~', /~\$335M/.test(rv), rv);
        const bz = byT.BLZE.contracts.contracts[0];
        if (Array.isArray(bz.term_years_range)) check('F4 BLZE term shows the 5–7 y range', /~\$335M\s+5–7 y/.test(rv), rv.match(/~\$335M[^\n]*\n?[^\n]*/));
        else check('F4 BLZE unknown term reads unknown, not a dash', /~\$335M\s+unknown/.test(rv), rv.match(/~\$335M[^\n]*\n?[^\n]*/));
        if ('annual_qualifier' in bz) check('F4 BLZE year is a minimum (≥)', /≥ \$48M/.test(rv), rv.match(/~\$335M[^\n]*\n?[^\n]*\n?[^\n]*/));
        else check('F4 BLZE year without exported qualifier is flagged, not shown as exact', /\$48M\s+may be a minimum or an estimate/.test(rv), rv.match(/~\$335M[^\n]*\n?[^\n]*\n?[^\n]*/));
      }

      // finding 6: group heading reads unknown when nothing is assessed, range when partial
      const pso = scores.companies.find(c => c.scores.business.assessed === 0 && c.scores.investment.assessed > 0 && c.scores.investment.assessed < 100);
      if (pso) {
        await page.click('[data-p="all"]');
        const rv = await openRv(page, pso.ticker);
        check(`F6 ${pso.ticker} heading: Business unknown, not 0/0`, /Business unknown/.test(rv) && !/Business 0\/0/.test(rv), rv.match(/Business[^\n]*/));
        const i = pso.scores.investment;
        check(`F6 ${pso.ticker} partial heading shows the range`, rv.includes(`Investment ${i.earned}/${i.assessed} (${i.low}–${i.high})`), rv.match(/Investment[^\n]*/));
      }

      // finding 5: calculator labels TTM and quarter x4 separately; empty margin is not 0
      if (byT.AXTI && byT.AXTI.market_cap) {
        await page.click('[data-p="all"]');
        await openRv(page, 'AXTI');
        const out = await page.evaluate(() => document.querySelector('#rv-out').innerText);
        // the expected multiples are worked out here, from the page data and the calculator's inputs as the page holds them:
        // this file holds no multiple and no other figure worked out from a market cap (on failure the figures are masked)
        const exp = await calcExpected(page, byT.AXTI);
        const masked = s => String(s).replace(/\d[\d.,]*/g, '#');
        check('F5 AXTI multiple vs trailing 12 months labelled as such', exp.ttm !== null && multipleRx('Versus trailing 12-month revenue', exp.ttm, 'trailing 12 months ' + exp.ttmBase).test(out), masked(out));
        check('F5 AXTI multiple vs latest quarter x4 shown', exp.q4 !== null && multipleRx('Versus latest quarter × 4', exp.q4, 'run rate ' + exp.q4Base).test(out), masked(out));
        check('F5 no "current run rate" label', !/current run rate/.test(out), masked(out));
        await page.fill('#rv-mg', '');
        const out2 = await page.evaluate(() => document.querySelector('#rv-out').innerText);
        check('F5 cleared margin: no Infinity, asks for a valid input', !/Infinity/.test(out2) && /Enter a valid net margin/.test(out2), masked(out2));
        await page.fill('#rv-mg', '0');
        const out3 = await page.evaluate(() => document.querySelector('#rv-out').innerText);
        check('F5 zero margin: no Infinity', !/Infinity/.test(out3) && /–/.test(out3), masked(out3));
        await page.fill('#rv-mg', '10'); await page.fill('#rv-dl', '');
        const out4 = await page.evaluate(() => document.querySelector('#rv-out').innerText);
        check('F5 cleared dilution is not 0', /Enter a valid dilution/.test(out4), masked(out4));
        await page.fill('#rv-dl', '0');
        const out5 = await page.evaluate(() => document.querySelector('#rv-out').innerText);
        check('F5 valid inputs compute again', /Required revenue\s*\$/.test(out5) && !/Infinity|NaN/.test(out5), masked(out5));
      }
      // restated revenue: TTM not used, quarter x4 used
      const rest = scores.companies.find(c => c.market_cap && c.f.revenue_ttm == null && c.f.revenue_q > 0);
      if (rest) {
        await page.click('[data-p="all"]');
        await openRv(page, rest.ticker);
        const out = await page.evaluate(() => document.querySelector('#rv-out').innerText);
        check(`F5 ${rest.ticker} without TTM: TTM multiple is a dash, quarter x4 computed`, /Versus trailing 12-month revenue\s*–/.test(out) && /Versus latest quarter × 4\s*[\d.]+×/.test(out), out);
      }
      // chains section draws with real data
      check('real data: chain section renders nodes', await page.$$eval('#scCols .nd', n => n.length) > 0);
      await page.click('#scCols .nd');
      check('real data: node detail renders', /Select a node|No verified makers|Maker/.test(await page.evaluate(() => document.querySelector('#scNode').innerText)));
      check('real data: no page errors', errors.length === 0, errors.join('\n'));
      await page.close();
    }

    // ---------------------------------------------------------------- engine fields the page uses when exported (findings 2, 3, 4)
    {
      const mk = (ticker, contracts, investments, totals) => ({
        ticker, name: ticker + ' test', situation: 'mixed', market_cap: null, public_float: null, user_rank: 1, judged_by: 'x', chains: [],
        scores: { business: { earned: 0, assessed: 0, low: 0, high: 100 }, investment: { earned: 0, assessed: 0, low: 0, high: 100 }, evidence: { earned: 10, assessed: 100, low: 10, high: 10 } },
        parts: {}, f: {}, contracts: { totals, contracts, aggregates: [], excluded: [], investments } });
      const base_c = { kind: 'k', conditions: '', value_qualifier: null, term_years: null, incremental_annual_usd: null };
      const sc = { scores: scores.scores, generated: 'x', companies: [
        mk('ZZA', [
          Object.assign({}, base_c, { id: 'A1', counterparty: 'Range Co', status: 'active', total_value_usd: 335e6, value_qualifier: 'estimated', term_years_range: [5, 7], annual_usd: 335e6 / 7, annual_qualifier: 'at_least', annual_basis: 'total / 7 years (longest of the 5-7 year terms; up to 67M a year)' }),
          Object.assign({}, base_c, { id: 'A2', counterparty: 'Monthly Co', status: 'ramping', total_value_usd: null, term_years: 5, annual_usd: 78e6, annual_qualifier: 'more_than', incremental_annual_usd: 78e6 }),
          Object.assign({}, base_c, { id: 'A3', counterparty: 'Unsized Co', status: 'signed_not_billing', total_value_usd: null, annual_usd: null, annual_qualifier: null }),
        ], [
          { investor: 'Holder', instrument: 'common stock', principal_usd: 5e6, date: '2026-01-01', debt_usd: 0, liability_usd: 0, issued_shares: 1000000, issued_shares_in_share_count: true, dilution_at_current_price: 0, investor_is_customer: true, evidence: [{ url: 'https://example.com/x' }] },
          { investor: 'Both', instrument: 'prepaid convertible note', principal_usd: 20e6, date: '2026-02-01', debt_usd: 12e6, liability_usd: 8e6, dilutive: true, dilution_at_current_price: null, investor_is_customer: true, evidence: [] },
          { investor: 'NotDil', instrument: 'share-settled prepayment', principal_usd: 3e6, date: '2026-03-01', debt_usd: 0, liability_usd: 3e6, dilutive: false, dilution_at_current_price: null, investor_is_customer: true, evidence: [] },
          { investor: 'Nulls', instrument: 'deposit', principal_usd: null, date: null, debt_usd: null, liability_usd: null, dilution_at_current_price: null, investor_is_customer: true, evidence: [] },
          { investor: 'NoteNull', instrument: 'convertible note', principal_usd: 5e6, date: '2026-04-01', debt_usd: null, liability_usd: 0, dilutive: true, dilution_at_current_price: null, investor_is_customer: true, evidence: [] },
          { investor: 'DepNull', instrument: 'customer deposit', principal_usd: 4e6, date: '2026-05-01', debt_usd: 0, liability_usd: null, dilutive: false, dilution_at_current_price: null, investor_is_customer: true, evidence: [] },
        ], { committed_annual_usd: 335e6 / 7 + 78e6, committed_qualifier: 'at least', committed_unknown: 1, incremental_annual_usd: 78e6, incremental_qualifier: 'at least', incremental_unknown: 2, gross_margin_known: false }),
        mk('ZZB', [Object.assign({}, base_c, { id: 'B1', counterparty: 'Unknown Co', status: 'active', total_value_usd: null, annual_usd: null })], [],
           { committed_annual_usd: null, committed_qualifier: null, incremental_annual_usd: null, incremental_unknown: 1, gross_margin_known: false }),
        // second pass, F3 regression: amended and ramping contracts are billing (ramping partly), not "depend on conditions"
        mk('ZZD', [
          Object.assign({}, base_c, { id: 'D1', counterparty: 'Act Co', status: 'active', total_value_usd: 100e6, term_years: 5, annual_usd: 20e6, annual_qualifier: null }),
          Object.assign({}, base_c, { id: 'D2', counterparty: 'Amd Co', status: 'amended', total_value_usd: 50e6, term_years: 5, annual_usd: 10e6, annual_qualifier: null }),
          Object.assign({}, base_c, { id: 'D3', counterparty: 'Rmp Co', status: 'ramping', total_value_usd: 30e6, term_years: 3, annual_usd: 10e6, annual_qualifier: null }),
        ], [], { committed_annual_usd: 40e6, committed_qualifier: null, committed_unknown: 0, status_unknown: 0, incremental_annual_usd: null, incremental_unknown: 3, gross_margin_known: false }),
        // second pass, F4: rows as exported before score.py sends annual_qualifier (no such key)
        mk('ZZC', [
          Object.assign({}, base_c, { id: 'C1', counterparty: 'Est Co', status: 'active', total_value_usd: 335.1e6, value_qualifier: 'estimated', annual_usd: 335.1e6 / 7 }),
          Object.assign({}, base_c, { id: 'C2', counterparty: 'Exact Co', status: 'amended', total_value_usd: 600e6, term_years: 5, annual_usd: 120e6 }),
          Object.assign({}, base_c, { id: 'C3', counterparty: 'Mo Co', status: 'signed_not_billing', total_value_usd: null, term_years: 5, annual_usd: 78e6, incremental_annual_usd: 78e6 }),
        ], [], { committed_annual_usd: 335.1e6 / 7 + 120e6 + 78e6, committed_qualifier: 'at least', committed_unknown: 0, status_unknown: 0, incremental_annual_usd: 78e6, incremental_qualifier: 'at least', incremental_unknown: 2, gross_margin_known: false }),
        // second pass, F5: calculator revenue bases
        Object.assign(mk('ZZE', [], [], {}), { contracts: null, market_cap: 1e9, market_cap_date: '2026-12-01', f: { revenue_ttm: 100e6, revenue_restated: true, revenue_q: 30e6, revenue_q_end: '2026-09-30' } }),
        Object.assign(mk('ZZF', [], [], {}), { contracts: null, market_cap: 1e9, market_cap_date: '2026-12-01', f: { revenue_ttm: 0, revenue_q: 0 } }),
        Object.assign(mk('ZZG', [], [], {}), { contracts: null, market_cap: 1.2e9, market_cap_date: '2026-12-01', f: { revenue_ttm: 50e6, revenue_q: null } }),
        Object.assign(mk('ZZH', [], [], {}), { contracts: null, market_cap: 1e9, market_cap_date: '2026-12-01', f: {} }),
      ] };
      const { page, errors } = await openPage(browser, base, { 'scores.json': sc });
      let rv = await openRv(page, 'ZZA');
      check('F4 term range shown as 5–7 y with ≥ on a year', /~\$335M\s+5–7 y\s+≥ \$48M/.test(rv), rv.match(/Range Co[^\n]*\n[^\n]*/));
      check('F4 monthly "more than" year shows >', /unknown\s+5 y\s+> \$78M\s+> \$78M/.test(rv), rv.match(/Monthly Co[^\n]*\n[^\n]*/));
      check('F3 split: active ≥, ramping >, unsized signed contract unknown', /active at least \$48M; ramping, partly billing at least \$78M; signed, not yet billing unknown \(1 contract\(s\) with value or term not disclosed\)\. Contracts not yet billing depend on the conditions in the table\./.test(rv), rv.match(/Signed contracts[^\n]*/));
      check('F3 incremental qualifier used', /Of this, at least \$78M is not yet in reported revenue \(for 2 contract/.test(rv), rv.match(/Of this[^\n]*/));
      check('F2 shares already counted: no further dilution', /the 1,000,000 shares issued are already in the reported share count, so no further dilution/.test(rv), rv);
      check('F2 debt and liability both shown, dilution unknown', /adds debt \$12M; adds a liability \$8\.0M; potential dilution unknown/.test(rv), rv.match(/Both[^\n]*/));
      check('F2 engine dilutive=false wins over the instrument name', /NotDil share-settled prepayment \$3\.0M on 2026-03-01\. Not revenue; adds a liability \$3\.0M\.(?! potential)/.test(rv) && !/NotDil[^\n]*dilution/.test(rv), rv.match(/NotDil[^\n]*/));
      check('F2 unsized deposit says so', /Nulls deposit \(amount unknown\) on \?\. Not revenue; debt and liability not sized\./.test(rv), rv.match(/Nulls[^\n]*/));
      check('F2 note with debt unknown and no liability says debt not sized', /NoteNull convertible note \$5\.0M on 2026-04-01\. Not revenue; debt not sized; potential dilution unknown \(/.test(rv), rv.match(/NoteNull[^\n]*/));
      check('F2 deposit with no debt and liability unknown says liability not sized', /DepNull customer deposit \$4\.0M on 2026-05-01\. Not revenue; liability not sized\./.test(rv), rv.match(/DepNull[^\n]*/));
      check('F4 basis note from the engine shown under a year', /longest of the 5-7 year terms; up to 67M a year/.test(rv), rv.match(/Range Co[^\n]*\n[^\n]*/));
      check('F2 a missing evidence url renders no link', await page.$$eval('#rv a', as => as.length) === 1);
      rv = await openRv(page, 'ZZB');
      check('F3 no sized contract: committed value unknown, stated', /committed annual value is unknown/.test(rv), rv);
      await page.click('[data-p="all"]');
      rv = await openRv(page, 'ZZD');
      check('F3 amended and ramping described as billing', /add up to \$40M a year: active \$20M; amended, billing \$10M; ramping, partly billing \$10M\./.test(rv), rv.match(/Signed contracts[^\n]*/));
      check('F3 no "only active are billing" or "depend on conditions" without a not-yet-billing contract', !/Only active contracts are billing/.test(rv) && !/depend on the conditions/.test(rv), rv.match(/Signed contracts[^\n]*/));
      rv = await openRv(page, 'ZZC');
      check('F4 old export: unverifiable year flagged, not exact', /~\$335M\s+unknown\s+\$48M\s+may be a minimum or an estimate/.test(rv), rv.match(/Est Co[\s\S]{0,200}/));
      check('F4 old export: year that is exactly total / term carries the total qualifier, no flag', /\$600M\s+5 y\s+\$120M\s+unknown/.test(rv) && !/\$120M\s+may be/.test(rv), rv.match(/Exact Co[\s\S]{0,200}/));
      check('F4 old export: not-yet-in-revenue figure flagged too', /\$78M\s+may be a minimum or an estimate\s+\$78M\s+may be a minimum or an estimate/.test(rv), rv.match(/Mo Co[\s\S]{0,200}/));
      check('F4 old export: status split flags an unverifiable sum', /active \$48M \(may be a minimum or an estimate\); amended, billing \$120M; signed, not yet billing \$78M \(may be a minimum or an estimate\)\. Contracts not yet billing depend on the conditions in the table\./.test(rv), rv.match(/Signed contracts[^\n]*/));
      const calcOut = async t => { await openRv(page, t); return page.evaluate(() => document.querySelector('#rv-out').innerText); };
      let out = await calcOut('ZZE');
      check('F5 restated revenue: TTM not used, quarter x4 is', /Versus trailing 12-month revenue\s*–\s*not used: revenue restated/.test(out) && /Versus latest quarter × 4\s*[\d.]+×\s*run rate \$120M/.test(out), out);
      // the calculator's default inputs and the page's money formatter, pinned on synthetic figures (the market-cap checks above
      // work their expected strings out from these, so a change to either fails here): at a 5x return, a 20x P/E, a 10%
      // margin and no dilution, a $1B cap needs $120M of quarterly revenue x 4 times 20.8, and a $1.2B cap (ZZG, below)
      // needs $6.0B of cap, $300M of profit and $3.0B of revenue, 60.0 times its $50M of trailing revenue
      const inp = await page.evaluate(() => Object.fromEntries(['m', 'pe', 'mg', 'dl'].map(i => [i, document.querySelector('#rv-' + i).value])));
      check('F5 calculator default inputs: 5x return, 20x P/E, 10% margin, 0% dilution', JSON.stringify(inp) === JSON.stringify({ m: '5', pe: '20', mg: '10', dl: '0' }), JSON.stringify(inp));
      check('F5 quarter x4 multiple at the defaults', /Versus latest quarter × 4\s*20\.8×\s*run rate \$120M/.test(out), out);
      const pf = pageFmt();
      check('F5 page money formatter', pf(7e9) === '$7.0B' && pf(120e6) === '$120M' && pf(5.5e6) === '$5.5M' && pf(50e3) === '$50K' && pf(-3e6) === '−$3.0M' && pf(null) === '–',
            [pf(7e9), pf(120e6), pf(5.5e6), pf(50e3), pf(-3e6), pf(null)].join(' '));
      out = await calcOut('ZZF');
      check('F5 known zero revenue reads as no revenue, not unknown', /Versus trailing 12-month revenue\s*–\s*no trailing revenue/.test(out) && /Versus latest quarter × 4\s*–\s*no revenue in the latest quarter/.test(out) && !/Infinity|NaN/.test(out), out);
      out = await calcOut('ZZG');
      check('F5 TTM used when not restated; missing quarter unknown', /Versus trailing 12-month revenue\s*[\d.]+×\s*trailing 12 months \$50M/.test(out) && /Versus latest quarter × 4\s*–\s*unknown/.test(out), out);
      check('F5 trailing multiple at the defaults', /Versus trailing 12-month revenue\s*60\.0×\s*trailing 12 months \$50M/.test(out), out);
      check('F5 required cap, profit and revenue at the defaults', /Required market cap\s*\$6\.0B/.test(out) && /Required net profit\s*\$300M/.test(out) && /Required revenue\s*\$3\.0B/.test(out), out);
      out = await calcOut('ZZH');
      check('F5 missing revenue reads unknown', /Versus trailing 12-month revenue\s*–\s*unknown/.test(out) && /Versus latest quarter × 4\s*–\s*unknown/.test(out), out);
      check('engine fields: no page errors', errors.length === 0, errors.join('\n'));
      await page.close();
    }

    // ---------------------------------------------------------------- hostile data (finding 1)
    {
      const ch = JSON.parse(fs.readFileSync(path.join(SITE, 'chains.json')));
      const c0 = JSON.parse(JSON.stringify(ch.chains[0]));
      const n0 = c0.nodes.find(n => n.level === 1);
      n0.priority = 'high"><img src=x onerror="window.__xss=1">';
      n0.id = 'n-xss';
      c0.makers = [{ node_id: 'n-xss', name: 'Evil maker', listing: 'X', market_cap_usd: null, verdict: 'keep', makes: 'stuff', url: 'javascript:window.__xss=3', agreements: '' },
                   { node_id: 'n-xss', name: 'Good maker', listing: 'Y', market_cap_usd: 1e9, verdict: 'keep', makes: 'stuff', url: 'https://example.com/a', agreements: '' },
                   { node_id: 'n-xss', name: 'Spaced maker', listing: 'Z', market_cap_usd: null, verdict: 'keep', makes: 'stuff', url: '  JaVaScRiPt:window.__xss=4', agreements: '' }];
      c0.hypotheses = [{ rank: '<svg onload="window.__xss=2">', evidence_quality: 'low', chain_path: ['a', 'b'], statement: 'test', unknowns: [] }];
      const hostileChains = { generated: ch.generated, chains: [c0] };
      const sc = JSON.parse(JSON.stringify(scores));
      const tgt = sc.companies.find(c => c.contracts && c.contracts.investments && c.contracts.investments.length);
      for (const a of tgt.contracts.investments) a.evidence = [{ url: 'javascript:window.__xss=5' }];
      tgt.user_rank = '<img src=x onerror="window.__xss=6">';
      tgt.contracts.contracts.forEach(x => { x.term_years = '<img src=x onerror="window.__xss=7">'; });
      tgt.market_cap = null; tgt.withheld = '<img src=x onerror="window.__xss=8">price data private';
      const { page, errors } = await openPage(browser, base, { 'chains.json': hostileChains, 'scores.json': sc });
      await page.click('[data-p="all"]');
      check('withheld market cap shows the note as text', (await rowText(page, tgt.ticker) || '').includes('price data private') && await page.$$eval('#prio img', x => x.length) === 0, await rowText(page, tgt.ticker));
      check('F1 hostile priority: no injected img in chain columns', await page.$$eval('#scCols img', x => x.length) === 0, await page.evaluate(() => document.querySelector('#scCols').innerHTML.slice(0, 400)));
      check('F1 hostile priority: class is not the payload', await page.$eval('[data-nd="n-xss"]', b => b.className.trim()) === 'nd', await page.$eval('[data-nd="n-xss"]', b => b.className));
      check('F1 hostile priority shown as text', /onerror/.test(await page.$eval('[data-nd="n-xss"]', b => b.innerText)));
      check('F1 hostile rank: no svg in hypotheses', await page.$$eval('#scHyp svg', x => x.length) === 0);
      check('F1 hostile rank shown as text', (await page.$eval('#scHyp', e => e.innerText)).includes('#<svg onload'));
      await page.click('[data-nd="n-xss"]');
      const hrefs = await page.$$eval('#scNode a', as => as.map(a => a.getAttribute('href')));
      // The node panel also links the node's own sources, so check the makers' links rather than counting every link.
      check('F1 maker javascript: url is not a link; https url still is', !hrefs.some(h => /^\s*javascript:/i.test(h || '')) && hrefs.includes('https://example.com/a'), JSON.stringify(hrefs));
      await openRv(page, tgt.ticker);
      check('F1 investment javascript: evidence url is not a link', await page.$$eval('#rv a', as => as.filter(a => /^\s*javascript:/i.test(a.getAttribute('href') || '')).length) === 0);
      check('F1 contract term and user rank are escaped', await page.$$eval('#rv img, #prio img', x => x.length) === 0);
      // click every link that remains, to be sure none runs script
      check('F1 no javascript: link anywhere on the page', await page.$$eval('a', as => as.filter(a => /^\s*javascript:/i.test(a.getAttribute('href') || '')).length) === 0);
      await wait(300);
      check('F1 no injected script ran', await page.evaluate(() => window.__xss) === undefined, await page.evaluate(() => window.__xss));
      check('hostile data: no page errors', errors.length === 0, errors.join('\n'));
      await page.close();
    }

    // ---------------------------------------------------------------- discovery: ten attributes, children, candidates table
    {
      const ch = JSON.parse(fs.readFileSync(path.join(SITE, 'chains.json')));
      const mkChains = (nodeOver, cand) => {
        const c0 = JSON.parse(JSON.stringify(ch.chains[0]));
        c0.nodes = c0.nodes.filter(n => n.level <= 4);   // column checks below assume a base chain of levels 1-4
        const n0 = c0.nodes.find(n => n.level === 1);
        Object.assign(n0, { id: 'n-disc', researched: true, class_counts: { verified: 2, calculated: 0, management_projection: 1, hypothesis: 1, unknown: 0 }, terminal: { is_terminal: false },
          attrs: [{ n: 1, label: 'Product', items: [{ text: 'InP laser chips, 100G per lane', cls: '', url: null }] },
                  { n: 2, label: 'Demand growth to 2030', items: [{ text: 'About 3x', cls: 'management_projection', url: 'https://example.com/g1' }] },
                  { n: 4, label: 'Capacity', items: [{ text: '40M chips a year', cls: 'hypothesis', url: null }] },
                  { n: 7, label: 'Substitutes', items: [{ text: 'unknown', cls: 'unknown', url: null }] }],
          children: [{ id: 'kid-known', name: 'Child in the chain', kind: 'material', terminal: false, researched: false },
                     { id: 'kid-x', name: 'Raw indium', kind: 'raw_material', terminal: true, terminal_reason: 'mined byproduct', researched: false }],
          unexplored: [{ name: 'Wet bench tools', reason: 'depth limit' }] }, nodeOver || {});
        c0.nodes.push({ id: 'kid-known', name: 'Child in the chain', level: 2, priority: 'medium', parents: ['n-disc'], makers: 0, small: 0, unknown_cap: 0, researched: false });
        c0.nodes.push({ id: 'deep-5', name: 'Level five input', level: 5, priority: 'low', parents: ['kid-known'], makers: 0, small: 0, unknown_cap: 0, researched: false });
        c0.makers = [];
        return { generated: ch.generated, chains: [c0], candidates: cand };
      };
      const good = [
        { name: 'Alpha Photonics Inc', listing: 'NASDAQ:APHO', country: 'US', node_ids: ['n-disc'], market_cap_usd: 450e6, market_cap_date: '2026-12-01', market_cap_source: 'https://example.com/mc1', strength: 'strong', strength_basis: 'verified 3x2 = 8', base_net_income_2030_usd: 36e6, revenue_needed_3x_usd: 1.8e9, rev3_basis: '3x at 15x P/E', review: 'pass', new_to_engine: true },
        { name: 'Unsized Co', listing: 'unlisted or unknown', node_ids: ['gone-node'], market_cap_usd: null, market_cap_date: null, strength: 'weak', base_net_income_2030_usd: null, revenue_needed_3x_usd: null, rev3_basis: 'no market cap' }];
      const { page, errors } = await openPage(browser, base, { 'chains.json': mkChains(null, good) });
      check('D1 candidates table shown with its heading', await page.$$eval('#cands tbody tr', r => r.length) === 2 && !(await page.$eval('#scCandH', e => e.hidden)));
      const row = await page.$eval('#cands tbody tr', r => r.innerText);
      check('D1 candidate row: name, listing, market cap, node, strength, net income, revenue for 3x', /Alpha Photonics Inc/.test(row) && /NASDAQ:APHO/.test(row) && /\$450M/.test(row) && /strong/.test(row) && /\$36\.0M|\$36M/.test(row) && /\$1\.8B/.test(row), row);
      const row2 = await page.$$eval('#cands tbody tr', r => r[1].innerText);
      check('D1 unknown market cap, net income and revenue read unknown, not zero', (row2.match(/unknown/g) || []).length >= 3 && !/\$0/.test(row2) && /gone-node/.test(row2), row2);
      await page.click('[data-nd="n-disc"]');
      const nodeTxt = await page.$eval('#scNode', e => e.innerText);
      check('D2 node panel lists attributes with class tags', /Demand growth to 2030: About 3x\s+management projection/.test(nodeTxt) && /Capacity: 40M chips a year\s+hypothesis/.test(nodeTxt) && /Substitutes: unknown\s+unknown/.test(nodeTxt), nodeTxt.slice(0, 700));
      check('D2 node panel shows class counts and upstream children with terminal reason and unexplored branch', /verified 2/.test(nodeTxt) && /Raw indium[\s\S]*terminal: mined byproduct/.test(nodeTxt) && /Wet bench tools\s+not followed: depth limit/.test(nodeTxt), nodeTxt);
      check('D2 a known child is a button, an unknown one plain text', await page.$$eval('#scNode button[data-nd]', b => b.map(x => x.dataset.nd).join()) === 'kid-known');
      check('D3 a node below level 4 gets its own column', await page.$$eval('#scCols h4', h => h.length) === 5 && await page.$$eval('#scCols [data-nd="deep-5"]', x => x.length) === 1);
      check('D2 class tag has the fixed css class', await page.$$eval('#scNode .badge.cl-management_projection', x => x.length) === 2);   // one in the class counts, one on the attribute
      check('discovery data: no page errors', errors.length === 0, errors.join('\n'));
      await page.close();
    }

    // ---------------------------------------------------------------- hostile discovery data
    {
      const ch = JSON.parse(fs.readFileSync(path.join(SITE, 'chains.json')));
      const c0 = JSON.parse(JSON.stringify(ch.chains[0]));
      c0.nodes = c0.nodes.filter(n => n.level <= 4);   // column checks below assume a base chain of levels 1-4
      const n0 = c0.nodes.find(n => n.level === 1);
      const X = n => `<img src=x onerror="window.__xss=${n}">`;
      Object.assign(n0, { id: 'n-h', researched: true, class_counts: { verified: X(20) }, terminal: { is_terminal: true, reason: X(21) },
        attrs: [{ n: 1, label: X(22), items: [{ text: X(23), cls: 'verified"><svg onload="window.__xss=24">', url: 'javascript:window.__xss=25' }, { text: 'ok', cls: 'hypothesis', url: 'https://example.com/ok' }] }],
        children: [{ id: 'k', name: X(26), kind: X(27), terminal: true, terminal_reason: X(28) }], unexplored: [{ name: X(29), reason: X(30) }] });
      c0.makers = [];
      c0.nodes.push({ id: 'lvl-x', name: 'bad level', level: '<b>9</b>', priority: 'low', parents: [], makers: 0 }, { id: 'lvl-y', name: 'huge level', level: 5000, priority: 'low', parents: [], makers: 0 });
      const cand = [{ name: X(31), listing: X(32), country: X(33), node_ids: [X(34)], market_cap_usd: X(35), market_cap_date: X(36), market_cap_source: 'javascript:window.__xss=37',
                      strength: 'strong"><svg onload="window.__xss=38">', strength_basis: X(39), base_net_income_2030_usd: '<b>1</b>', revenue_needed_3x_usd: Infinity, rev3_basis: X(40), review: X(41), situation: X(42), new_to_engine: true }];
      const { page, errors } = await openPage(browser, base, { 'chains.json': { generated: ch.generated, chains: [c0], candidates: cand } });
      await page.click('[data-nd="n-h"]');
      check('H1 hostile attributes: no injected elements in node panel, candidates or columns', await page.$$eval('#scNode img, #scNode svg, #scCand img, #scCand svg, #scCols img, #scCols b', x => x.length) === 0, await page.$eval('#scNode', e => e.innerHTML.slice(0, 500)));
      check('H1 hostile text is shown as text', /onerror/.test(await page.$eval('#scNode', e => e.innerText)) && /onerror/.test(await page.$eval('#scCand', e => e.innerText)));
      const hrefs = await page.$$eval('#scNode a, #scCand a', as => as.map(a => a.getAttribute('href')));
      check('H1 javascript: urls are not links; the https one is', hrefs.length === 1 && hrefs[0] === 'https://example.com/ok', JSON.stringify(hrefs));
      check('H1 hostile class is not a css class', await page.$$eval('#scNode .badge, #scCand .badge', bs => bs.every(b => b.className.split(/\s+/).every(c => /^(badge|cl-[a-z_]+)$/.test(c)))));
      check('H1 non-numeric money reads unknown, not NaN or Infinity', !/NaN|Infinity/.test(await page.$eval('#scCand', e => e.innerText)));
      check('H1 odd level values add no columns (string and huge levels ignored)', await page.$$eval('#scCols h4', h => h.length) === 4);
      await wait(300);
      check('H1 no injected script ran', await page.evaluate(() => window.__xss) === undefined, await page.evaluate(() => window.__xss));
      check('hostile discovery data: no page errors', errors.length === 0, errors.join('\n'));
      await page.close();
    }

    // ---------------------------------------------------------------- cross-chain connections
    {
      const mkNode = (id, name, level, extra) => Object.assign({ id, name, level, priority: 'high', parents: [], makers: 0, small: 0, unknown_cap: 0, researched: false }, extra || {});
      const lk = (a, an, b, bn, rel, cl, expl) => ({ a: { chain: a[0], node_id: a[1], name: an }, b: { chain: b[0], node_id: b[1], name: bn }, relation: rel, explanation: expl || 'They overlap.', class: cl, source: 'research' });
      const nl = (chain, node_id, name, relation, cl, explanation) => ({ chain, node_id, name, relation, explanation, class: cl, source: 'research' });
      const mk = (over) => {
        const C1 = { chain: 'ai-chips', short: 'AI chips', sector: 'datacenter', walkthrough: 'First paragraph about chips.\n\nSecond paragraph.', bottlenecks: [{ node_id: 'hbm', why: 'Only three makers.', class: 'verified' }], surprises: ['Packaging matters most.'], end_demand: [], hypotheses: [], makers: [],
          nodes: [mkNode('gpu', 'GPU', 1, { explain: 'A GPU is a chip.', links: [nl('aero-engines', 'blade', 'Turbine blade', 'shared_equipment', 'calculated', 'Same casting furnaces.'), nl('cooling', 'pump', 'Pump', 'same_product', 'hypothesis', 'Same pump.')] }), mkNode('hbm', 'HBM memory', 2), mkNode('pump', 'Pump', 2, { links: [nl('cooling', 'pump', 'Pump', 'same_product', 'verified', 'x'), nl('aero-engines', 'pump', 'Fuel pump', 'same_product', 'verified', 'y')] })] };
        const C2 = { chain: 'aero-engines', short: 'Jet engines', sector: 'aviation', walkthrough: null, bottlenecks: [], surprises: [], end_demand: [], hypotheses: [], makers: [],
          nodes: [mkNode('blade', 'Turbine blade', 1, { links: [nl('ai-chips', 'gpu', 'GPU', 'shared_equipment', 'calculated', 'Same casting furnaces.')] }), mkNode('pump', 'Fuel pump', 2)] };
        const C3 = { chain: 'cooling', short: 'Cooling', sector: 'datacenter', end_demand: [], hypotheses: [], makers: [], nodes: [mkNode('pump', 'Pump', 1)] };
        const cx = { links: [lk(['ai-chips', 'gpu'], 'GPU', ['aero-engines', 'blade'], 'Turbine blade', 'shared_equipment', 'calculated', 'Same casting furnaces.'), lk(['ai-chips', 'pump'], 'Pump', ['cooling', 'pump'], 'Pump', 'same_product', 'verified'), lk(['ai-chips', 'pump'], 'Pump', ['aero-engines', 'pump'], 'Fuel pump', 'same_product', 'verified')],
          pairs: [], companies: [{ name: 'Acme Metals', listing: 'NYSE:ACM', chains: [{ chain: 'ai-chips', node_ids: ['hbm'], nodes: ['HBM memory'] }, { chain: 'aero-engines', node_ids: ['blade'], nodes: ['Turbine blade'] }] }] };
        return Object.assign({ generated: '2026-01-01', chains: [C1, C2, C3], connections: cx }, over || {});
      };
      const clone = o => JSON.parse(JSON.stringify(o));
      // a good fixture
      {
        const { page, errors } = await openPage(browser, base, { 'chains.json': mk() });
        check('X1 chain buttons carry the short labels', (await page.$$eval('#scBtns button', b => b.map(x => x.innerText))).join() === 'AI chips,Jet engines,Cooling');
        check('X2 walkthrough block shows paragraphs, bottleneck with class badge, surprise and sector tag', await page.$eval('#scHow', e => !e.hidden && e.querySelectorAll('p').length === 2 && /HBM memory: Only three makers\./.test(e.innerText) && !!e.querySelector('.badge.cl-verified') && /Packaging matters most/.test(e.innerText) && /datacenter/.test(e.innerText)));
        await page.click('[data-ch="aero-engines"]');
        check('X2 walkthrough block hides for a chain without one', await page.$eval('#scHow', e => e.hidden));
        await page.click('[data-ch="ai-chips"]');
        check('X3 connections section shown', await page.$eval('#conn-sec', e => !e.hidden));
        const grid = await page.$$eval('#cnGrid tbody tr', rs => rs.map(r => [...r.cells].map(c => c.innerText.trim()).join('|')));
        check('X3 grid shows node counts on the diagonal and link counts off it, empty for none', grid.join(' / ') === 'AI chips|3|2|1 / Jet engines|2|2| / Cooling|1||1', grid.join(' / '));
        await page.click('#cnGrid [data-pa="ai-chips"][data-pb="aero-engines"]');
        let pair = await page.$eval('#cnPair', e => e.innerText);
        check('X4 clicking a cell lists that pair\'s links with relation words, explanation and class', /2 links/.test(pair) && /uses the same equipment/.test(pair) && /same product/.test(pair) && /Same casting furnaces\./.test(pair) && !/Cooling/.test(pair.replace(/AI chips and Jet engines/, '')), pair);
        check('X4 pair links carry class badges', await page.$$eval('#cnPair .badge.cl-calculated, #cnPair .badge.cl-verified', x => x.length) === 2);
        await page.click('#cnPair [data-gc="aero-engines"][data-gn="blade"]');
        check('X5 clicking a link opens the node in the other chain', await page.$eval('[data-ch="aero-engines"]', b => b.getAttribute('aria-pressed')) === 'true' && /Turbine blade/.test(await page.$eval('#scNode h3', e => e.innerText)));
        check('X5 the opened node lists its link back, both directions', /Connected to other chains/.test(await page.$eval('#scNode', e => e.innerText)) && await page.$$eval('#scNode [data-gc="ai-chips"][data-gn="gpu"]', x => x.length) === 1);
        await page.click('#scNode [data-gc="ai-chips"][data-gn="gpu"]');
        const nt = await page.$eval('#scNode', e => e.innerText);
        check('X6 node panel starts with explain, then shows other chain, node, relation in words, explanation and class', /^GPU\s+A GPU is a chip\./.test(nt) && /Jet engines: Turbine blade\s+uses the same equipment\s+calculated/.test(nt) && /Same casting furnaces\./.test(nt) && /Cooling: Pump\s+same product\s+hypothesis/.test(nt), nt.slice(0, 500));
        const sh = await page.$eval('#cnShared', e => e.innerText);
        check('X7 shared parts lists the node linked across 3 chains', /Pump[\s\S]*in 3 chains/.test(sh) && /Cooling: Pump/.test(sh) && /Jet engines: Fuel pump/.test(sh), sh);
        const co = await page.$eval('#cnCo', e => e.innerText);
        check('X8 companies table shows name, listing and node names per chain', /Acme Metals/.test(co) && /NYSE:ACM/.test(co) && /AI chips: HBM memory/.test(co) && /Jet engines: Turbine blade/.test(co), co);
        await page.click('#cnCo [data-gc="aero-engines"][data-gn="blade"]');
        check('X8 a company node button opens the node', /Turbine blade/.test(await page.$eval('#scNode h3', e => e.innerText)));
        check('connections: no page errors', errors.length === 0, errors.join('\n'));
        await page.close();
      }
      // old chains.json: none of the new fields
      {
        const old = mk(); delete old.connections;
        for (const c of old.chains) { delete c.walkthrough; delete c.bottlenecks; delete c.surprises; delete c.sector; for (const n of c.nodes) { delete n.explain; delete n.links; } }
        const { page, errors } = await openPage(browser, base, { 'chains.json': old });
        check('X9 old chains.json: connections section hidden, how-block hidden', await page.$eval('#conn-sec', e => e.hidden) && await page.$eval('#scHow', e => e.hidden));
        await page.click('[data-nd="gpu"]');
        check('X9 old chains.json: node panel works with no explain or links', /GPU/.test(await page.$eval('#scNode', e => e.innerText)) && !/Connected to other chains/.test(await page.$eval('#scNode', e => e.innerText)));
        check('X9 old chains.json: no page errors', errors.length === 0, errors.join('\n'));
        await page.close();
        const empty = mk(); empty.connections = { links: [], pairs: [], companies: [] };
        const r2 = await openPage(browser, base, { 'chains.json': empty });
        check('X9 empty connections: section hidden, no errors', await r2.page.$eval('#conn-sec', e => e.hidden) && r2.errors.length === 0, r2.errors.join('\n'));
        await r2.page.close();
      }
      // hostile
      {
        const X = n => `<img src=x onerror="window.__xss=${n}">`;
        const h = mk();
        const c1 = h.chains[0];
        c1.short = X(40); c1.sector = X(41); c1.walkthrough = X(42) + '\n\n<svg onload="window.__xss=43">';
        c1.bottlenecks = [{ node_id: X(44), why: X(45), class: 'verified"><svg onload="window.__xss=46">' }]; c1.surprises = [X(47)];
        c1.nodes[0].explain = X(48);
        c1.nodes[0].links = [{ chain: 'aero-engines', node_id: 'blade', name: X(49), relation: 'x"><img src=x onerror="window.__xss=50">', explanation: X(51), class: 'verified"><svg onload="window.__xss=52">', source: 'research' }];
        h.connections.links.push(lk(['ai-chips', 'gpu'], X(53), ['cooling', 'pump'], X(54), 'bad rel "><b>', 'bad cls "><b>', X(55)));
        h.connections.companies.push({ name: X(56), listing: X(57), chains: [{ chain: X(58), node_ids: [X(59)], nodes: [X(60)] }, { chain: 'cooling', node_ids: ['pump'], nodes: [X(61)] }] });
        h.chains[1].short = 'javascript:window.__xss=62';
        const { page, errors } = await openPage(browser, base, { 'chains.json': h });
        await page.click('[data-nd="gpu"]');
        await page.click('#cnGrid [data-pa="ai-chips"][data-pb="cooling"]');
        const sel = '#scBtns, #scHow, #scNode, #conn-sec';
        check('H2 no injected img or svg anywhere in chain or connection areas', await page.$$eval(sel.split(', ').map(x => x + ' img, ' + x + ' svg').join(', '), x => x.length) === 0);
        check('H2 hostile text shown as text', /onerror/.test(await page.$eval('#scHow', e => e.innerText)) && /onerror/.test(await page.$eval('#scNode', e => e.innerText)) && /onerror/.test(await page.$eval('#cnCo', e => e.innerText)) && /onerror/.test(await page.$eval('#cnPair', e => e.innerText)));
        check('H2 unknown relation and class show as plain text', /bad rel "><b>/.test(await page.$eval('#cnPair', e => e.innerText)) && /bad cls "><b>/.test(await page.$eval('#cnPair', e => e.innerText)));
        check('H2 badge classes are only allow-listed names', await page.$$eval('#scHow .badge, #scNode .badge, #conn-sec .badge', bs => bs.every(b => b.className.split(/\s+/).every(c => /^(badge|cl-(verified|calculated|management_projection|hypothesis|unknown))$/.test(c)))));
        check('H2 javascript: text in a chain label is not a link', await page.$$eval('a', as => as.filter(a => /^\s*javascript:/i.test(a.getAttribute('href') || '')).length) === 0);
        check('H2 no b element injected from relation or class', await page.$$eval('#conn-sec b, #scNode b', bs => bs.every(b => !/^bad/.test(b.innerText))) && await page.$$eval('#cnPair b', x => x.length) === 0);
        await wait(300);
        check('H2 no injected script ran', await page.evaluate(() => window.__xss) === undefined, await page.evaluate(() => window.__xss));
        check('H2 hostile connections: no page errors', errors.length === 0, errors.join('\n'));
        await page.close();
      }
    }
    // ---------------------------------------------------------------- /companies merge (web/lib/companies.ts, D1)
    require('./companies_check.cjs')(SITE, check);
    // ---------------------------------------------------------------- private twin merge (web/lib/data.ts, R2-I F4)
    require('./data_check.cjs')(SITE, check);
  } catch (e) {
    failures++; console.log('FAIL exception: ' + (e.stack || e));
  } finally {
    await browser.close();
    srv.kill();
  }
  console.log(`\n${passes} passed, ${failures} failed`);
  process.exit(failures ? 1 : 0);
})();
