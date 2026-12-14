// Checks for the site's file reader (web/lib/data.ts readJson / mergeFull): a tracked file and its git-ignored private/ twin are
// merged record by record on a key that identifies every record, never on one records share (R2-I F4: the 25 discovery
// candidates share four "chain" values and collapsed to 4; triage verdicts share their node_id). Called from page_test.cjs.
// Prints counts and equal/not-equal only, never a private value.
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..', '..');

function transpile(ts, file) {
  return ts.transpileModule(fs.readFileSync(file, 'utf8'), { compilerOptions: { module: ts.ModuleKind.CommonJS, target: ts.ScriptTarget.ES2020, esModuleInterop: true } }).outputText;
}
function loadData() {
  let ts;
  try { ts = require(path.join(ROOT, 'web', 'node_modules', 'typescript')); } catch (e) { return null; }
  const companies = { exports: {} };
  new Function('module', 'exports', 'require', transpile(ts, path.join(ROOT, 'web', 'lib', 'companies.ts')))(companies, companies.exports, require);
  const data = { exports: {} };
  const req = m => (m === './companies' || m === '@/lib/companies' ? companies.exports : require(m));
  const old = process.env.SCI_ROOT;
  process.env.SCI_ROOT = ROOT;
  try { new Function('module', 'exports', 'require', transpile(ts, path.join(ROOT, 'web', 'lib', 'data.ts')))(data, data.exports, req); }
  finally { if (old === undefined) delete process.env.SCI_ROOT; else process.env.SCI_ROOT = old; }
  return data.exports;
}
const read = f => { try { return JSON.parse(fs.readFileSync(f, 'utf8')); } catch (e) { return undefined; } };

module.exports = function dataChecks(site, check) {
  const D = loadData();
  if (!D) { console.log('skip data.ts merge checks: web/node_modules/typescript not installed'); return; }

  // synthetic copies: records that share "chain" (candidates) or "node_id" (triage verdicts) stay apart
  const cand = n => Array.from({ length: n }, (_, i) => ({ id: `c${i}`, chain: `ch${i % 3}`, v: 'pub' }));
  const pub = { candidates: cand(7) }, priv = { candidates: cand(7).map(c => ({ ...c, v: 'priv' })) };
  const m = D.mergeFull(pub, priv);
  check('F4 candidates sharing a chain are merged by id: 7 in, 7 out, the private record each time',
        m.candidates.length === 7 && new Set(m.candidates.map(c => c.id)).size === 7 && m.candidates.every(c => c.v === 'priv') && D.mergeKey(pub.candidates, priv.candidates).join() === 'id',
        JSON.stringify(m.candidates.map(c => c.id)));
  const ver = (n, v) => Array.from({ length: n }, (_, i) => ({ node_id: `n${i % 2}`, cik: String(100 + i), v }));
  const tm = D.mergeFull({ verdicts: ver(6, 'pub') }, { verdicts: ver(6, 'priv') });
  check('F4 triage verdicts sharing a node_id are merged by (node_id, cik)', tm.verdicts.length === 6 && tm.verdicts.every(x => x.v === 'priv')
        && D.mergeKey(ver(6, 'a'), ver(6, 'b')).join() === 'node_id,cik', JSON.stringify(tm.verdicts));
  const dup = [{ chain: 'a', v: 1 }, { chain: 'a', v: 2 }];
  const dm = D.mergeFull({ rows: dup }, { rows: dup.map(x => ({ ...x, v: x.v + 10 })) });
  check('F4 a list no key identifies is not collapsed: the private list is kept whole', D.mergeKey(dup, dup) === null && dm.rows.length === 2 && dm.rows[1].v === 12,
        JSON.stringify(dm.rows));
  const part = D.mergeFull({ candidates: cand(5) }, { candidates: cand(3).map(c => ({ ...c, v: 'priv' })) });
  check('F4 a partial private copy keeps the tracked records it does not hold', part.candidates.length === 5 && part.candidates.filter(c => c.v === 'priv').length === 3);

  // the repository's own files: the merged (private) view lists as many distinct records as the tracked file
  const files = ['research/discovery/candidates.json', 'sectors/datacenter/site/chains.json'];
  for (const s of fs.readdirSync(path.join(ROOT, 'sectors'))) {
    const pd = path.join(ROOT, 'sectors', s, 'parts');
    if (fs.existsSync(pd)) for (const f of fs.readdirSync(pd)) if (f.endsWith('.triage.json')) files.push(`sectors/${s}/parts/${f}`);
  }
  let twins = 0;
  for (const rel of files) {
    const a = read(path.join(ROOT, rel)), b = read(path.join(ROOT, 'private', rel));
    if (!a || !b) continue;
    twins++;
    const merged = D.readJson(rel, null);
    for (const k of Object.keys(a)) {
      if (!Array.isArray(a[k]) || !a[k].length || !Array.isArray(b[k])) continue;
      const key = D.mergeKey(a[k], b[k]);
      const ids = xs => new Set(xs.map(r => (key ? key.map(f => r[f]).join('|') : JSON.stringify(r)))).size;
      const want = key ? new Set([...a[k], ...b[k]].map(r => key.map(f => r[f]).join('|'))).size : b[k].length;
      check(`F4 ${rel} ${k}: the merged view keeps every record (${a[k].length} tracked, merged on ${key ? key.join('+') : 'none: private list whole'})`,
            Array.isArray(merged[k]) && merged[k].length === want && (!key || ids(merged[k]) === want), `${merged[k] && merged[k].length} vs ${want}`);
    }
  }
  console.log(`note F4: ${twins} tracked files with a private twin compared` + (twins ? '' : ' (no private/ twins on this machine)'));
  if (read(path.join(ROOT, 'private', 'research/discovery/candidates.json'))) {
    const pubC = (read(path.join(ROOT, 'research/discovery/candidates.json')) || {}).candidates || [];
    const got = D.getCandidates().candidates;
    check('F4 the private view lists as many distinct candidates as the public file, and every public id resolves (/candidates/<id>)',
          got.length === pubC.length && new Set(got.map(c => c.id)).size === pubC.length && pubC.every(c => got.some(x => x.id === c.id)),
          `${got.length} vs ${pubC.length}`);
    const chainsC = D.getChains().candidates;
    const pubCC = ((read(path.join(ROOT, 'sectors/datacenter/site/chains.json')) || {}).candidates || []);
    check('F4 the chains view lists as many candidates as the tracked chains.json', chainsC.length >= pubCC.length && pubCC.length > 0, `${chainsC.length} vs ${pubCC.length}`);
  }
};
