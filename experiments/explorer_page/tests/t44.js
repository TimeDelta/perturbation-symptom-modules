// Files that arrive sound but thinner than the page expects: a node file that has lost a column, an evidence file
// with no rows at all, and two files failing at once. The page should carry on and say what is missing.
const fs = require('fs'), path = require('path');
const load = require('./harness');
const d3src = fs.readFileSync(path.join(__dirname, 'node_modules/d3/dist/d3.js'), 'utf8');
const d3box = { exports: {} }; new Function('exports', 'module', d3src)(d3box.exports, d3box); const d3 = d3box.exports;

const D = path.join(__dirname, '../data/');
const rowsOf = (file) => { const rows = d3.csvParse(fs.readFileSync(D + file, 'utf8')); const out = rows.map((r) => { const o = {}; for (const k in r) o[k] = r[k] === '' ? null : r[k]; return o; }); out.columns = rows.columns; return out; };
const without = (rows, drop) => { const out = rows.map((r) => { const o = Object.assign({}, r); for (const c of drop) delete o[c]; return o; }); out.columns = (rows.columns || []).filter((c) => !drop.includes(c)); return out; };
const empty = (columns) => { const out = []; out.columns = columns; return out; };

(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 220)); } else console.log('ok  ', what, '|', String(saw).slice(0, 130)); };

  // 1. A node file without the HGNC text columns, as a rebuild that stopped pinning them would leave it.
  const nodes = rowsOf('nodes.csv');
  let p = await load({ data: { nodes: without(nodes, ['description', 'gene_group', 'aliases']) } });
  await p.tick(1200);
  p.w.pgSelectNode('GENE:DRD2');
  await p.tick(800);
  const card = p.text('[data-draw="detail"]');
  check('a node file without the HGNC text still draws its card', /DRD2/.test(card) && /Degree/.test(card), card.slice(0, 110));
  check('and the card simply leaves those rows out', !/What it is/.test(card) && !/Gene group/.test(card), 'no empty rows for the missing columns');
  check('nothing faults over the missing columns', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || 'no faults');
  const search = p.$('#pg-search');
  search.value = 'DRD2'; search.dispatchEvent(new p.w.Event('input', { bubbles: true }));
  await p.tick(600);
  check('and the search still works without the alias column', !/No drug, symptom or node matches/.test(p.text('[data-draw="match-count"]')), p.text('[data-draw="match-count"]').slice(0, 90));

  // 2. An evidence file that loads with no rows.
  const evidence = rowsOf('symptom_records.csv');
  p = await load({ data: { evidence: empty(evidence.columns) } });
  await p.tick(1300);
  const evidenceCard = p.text('[data-draw="evidence-chart"]') || p.text('#card-evidence');
  check('an empty evidence file leaves the page standing', (p.w.pgGraphMade.lastNodes || []).length > 0, (p.w.pgGraphMade.lastNodes || []).length + ' nodes still drawn');
  check('and the evidence card says there is nothing rather than drawing nothing', evidenceCard.trim().length > 0, evidenceCard.slice(0, 110));
  p.w.pgSelectNode('GENE:DRD2');
  await p.tick(700);
  check('a node card holds up with no evidence at all', /DRD2/.test(p.text('[data-draw="detail"]')), p.text('[data-draw="node-evidence"]').slice(0, 90) || 'node card drawn');
  check('nothing faults on an empty file', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || 'no faults');

  // 3. Two files failing at once: the two the drawing itself waits on.
  p = await load({ failed: ['nodes', 'edges'] });
  await p.tick(1200);
  check('with both graph files broken the page says so once', /could not load/i.test(p.text('[data-draw="graph-status"]')), p.text('[data-draw="graph-status"]').slice(0, 110));
  check('and nothing faults', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || 'no faults');

  // 4. The two files the symptom and drug cards rest on, failing together.
  p = await load({ failed: ['evidence', 'drug_targets'] });
  await p.tick(1300);
  const box = p.$('#pg-search');
  box.value = 'haloperidol';
  box.dispatchEvent(new p.w.Event('input', { bubbles: true }));
  await p.tick(700);
  const sources = p.text('[data-draw="match-count"]');
  check('with both evidence files broken the search says which part is missing', /could not load|failed|not load/i.test(sources), sources.slice(0, 140));
  check('the drawing is still there', (p.w.pgGraphMade.lastNodes || []).length > 0, (p.w.pgGraphMade.lastNodes || []).length + ' nodes drawn');
  check('and nothing faults', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || 'no faults');

  // Each data file failing on its own: the page must not fault, and where a card would otherwise state something
  // that is not true (a node's class falling back to the shape for its type) it has to say the file is missing.
  const sets = ['nodes', 'edges', 'edge_codes', 'evidence', 'drug_targets', 'node_classes', 'constants', 'graph_info', 'population_splits', 'edge_priors', 'descriptors', 'cell_classes', 'cell_class_key'];
  const broke = [];
  for (const set of sets) {
    const q = await load({ failed: [set] });
    await q.tick(1500);
    q.w.pgSelectNode('GENE:DRD2');
    await q.tick(1200);
    if (q.errors.length || q.stray.length) broke.push(set + ': ' + (q.errors[0] || q.stray[0] || '').slice(0, 80));
    if (set === 'node_classes') {
      const field = (/Class \(node shape\)[^A-Z]*/.exec(q.text('[data-draw="detail"]')) || [''])[0];
      check('a missing node class file says so on the card', /could not be loaded/.test(field), field.slice(0, 120) || '(no field)');
    }
    q.close && q.close();
  }
  check('any one data file can fail without a fault', broke.length === 0, broke.slice(0, 3).join(' | ') || sets.length + ' files failed in turn, none faulted');

  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
