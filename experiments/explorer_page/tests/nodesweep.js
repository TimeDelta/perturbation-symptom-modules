// The node file is the one a rebuild is most likely to change, so each of its columns is dropped in turn.
const load = require('./harness');
const fs = require('fs'), path = require('path');
const d3box = { exports: {} };
new Function('exports', 'module', fs.readFileSync(path.join(__dirname, 'node_modules/d3/dist/d3.js'), 'utf8'))(d3box.exports, d3box);
const d3n = d3box.exports;
const asRows = (text) => { const rows = d3n.csvParse(text); const out = rows.map((r) => { const o = {}; for (const k in r) o[k] = r[k] === '' ? null : r[k]; return o; }); out.columns = rows.columns; return out; };
(async () => {
  const text = fs.readFileSync(path.join(__dirname, '../data/nodes.csv'), 'utf8');
  const rows = d3n.csvParseRows(text), head = rows[0];
  const from = +(process.argv[2] || 0), to = +(process.argv[3] || head.length);
  for (let at = from; at < to && at < head.length; at++) {
    const thinned = d3n.csvFormatRows(rows.map((row) => row.filter((_, j) => j !== at)));
    const p = await load({ data: { nodes: asRows(thinned) } });
    await p.tick(1500);
    const lede = p.text('[data-draw="total-nodes"]') || '';
    p.w.pgSelectNode('GENE:DRD2');
    await p.tick(1200);
    const drew = /Showing \d+ node/.test(p.text('[data-draw="graph-status"]') || '');
    const card = (p.text('[data-draw="detail"]') || '').length;
    const charts = ['tpm-hist', 'compartment-chart', 'relation-chart', 'degree-hist', 'evidence-chart'].filter((d) => { const el = p.$(`[data-draw="${d}"]`); return !el || el.textContent.trim().length + el.querySelectorAll('*').length < 3; });
    console.log(`  without ${head[at].padEnd(16)} lede:${(lede || '-').padEnd(7)} draws:${drew ? 'yes' : 'NO '} card:${String(card).padStart(4)} emptycharts:${charts.join(',') || '-'} faults:${p.errors.length} stray:${p.stray.length}` + (p.errors.length ? ' | ' + p.errors[0].slice(0, 100) : ''));
    p.close && p.close();
  }
  process.exit(0);
})();
