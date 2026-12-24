// Load the page with one data file replaced by a copy that has lost a column, and report whether it still draws.
const load = require('/home/user/x/h/harness');
const fs = require('fs'), path = require('path');
// The harness hands the page parsed rows, not CSV text, so a thinned file has to be parsed the same way: an empty
// cell reads as null and the column list rides on the array, which is how the real loader delivers a file.
const d3box = { exports: {} };
new Function('exports', 'module', fs.readFileSync(path.join('/home/user/x/h', 'node_modules/d3/dist/d3.js'), 'utf8'))(d3box.exports, d3box);
const asRows = (text) => { const rows = d3box.exports.csvParse(text); const out = rows.map((r) => { const o = {}; for (const k in r) o[k] = r[k] === '' ? null : r[k]; return o; }); out.columns = rows.columns; return out; };
(async () => {
  const key = process.argv[2];
  const files = process.argv.slice(3);
  for (const file of files) {
    const column = file.replace(/^.*__/, '').replace(/\.csv$/, '');
    const p = await load({ data: { [key]: asRows(fs.readFileSync(file, 'utf8')) } });
    await p.tick(1400);
    p.w.pgSelectNode('GENE:DRD2');
    await p.tick(1300);
    const status = p.text('[data-draw="graph-status"]') || '', detail = p.text('[data-draw="detail"]') || '';
    const cards = ['card-node-evidence', 'card-node-cells', 'card-node-constants', 'card-node-features'].map((id) => { const el = p.$('#' + id); return el ? el.textContent.replace(/\s+/g, ' ').trim().length : 0; });
    console.log(`  without ${column.padEnd(22)} draws:${/Showing \d+ node/.test(status) ? 'yes' : 'NO '} card:${/DRD2/.test(detail) ? 'yes' : 'NO '} thin:${cards.filter((n) => n < 30).length} faults:${p.errors.length} stray:${p.stray.length}` + (p.errors.length ? ' | ' + p.errors[0].slice(0, 120) : ''));
    p.close && p.close();
  }
  process.exit(0);
})();
