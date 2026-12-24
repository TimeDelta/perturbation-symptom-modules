// Drop one column at a time from a data file and see that the page still draws, its cards still fill in and nothing
// faults. A rebuild that renames a column is the realistic case, and it used to take a card out in silence.
const load = require('./harness');
const fs = require('fs'), path = require('path');
const d3box = { exports: {} };
new Function('exports', 'module', fs.readFileSync(path.join(__dirname, 'node_modules/d3/dist/d3.js'), 'utf8'))(d3box.exports, d3box);
const d3n = d3box.exports;
// The loader hands the page parsed rows, an empty cell as null, with the column list on the array.
const asRows = (text) => { const rows = d3n.csvParse(text); const out = rows.map((r) => { const o = {}; for (const k in r) o[k] = r[k] === '' ? null : r[k]; return o; }); out.columns = rows.columns; return out; };
const withoutColumn = (text, at) => {
  const rows = d3n.csvParseRows(text);
  return d3n.csvFormatRows(rows.map((row) => row.filter((_, j) => j !== at)));
};

(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 300)); } else console.log('ok  ', what, '|', String(saw).slice(0, 170)); };

  // The files a rebuild is most likely to rename something in, with the key the page reads them under.
  const files = [['constants.csv', 'constants'], ['drug_targets.csv', 'drug_targets'], ['population_splits.csv', 'population_splits'], ['edge_prior_tiers.csv', 'edge_priors']];
  for (const [file, key] of files) {
    const text = fs.readFileSync(path.join(__dirname, '../data/', file), 'utf8');
    const head = d3n.csvParseRows(text)[0];
    const broke = [];
    for (let at = 0; at < head.length; at++) {
      const p = await load({ data: { [key]: asRows(withoutColumn(text, at)) } });
      await p.tick(1300);
      p.w.pgSelectNode('GENE:DRD2');
      await p.tick(1100);
      const drew = /Showing \d+ node/.test(p.text('[data-draw="graph-status"]') || '');
      const named = /DRD2/.test(p.text('[data-draw="detail"]') || '');
      const thin = ['card-all-constants', 'card-node-constants', 'card-node-drugs', 'card-edge-priors'].filter((id) => { const el = p.$('#' + id); return !el || el.textContent.replace(/\s+/g, ' ').trim().length < 30; });
      if (!drew || !named || p.errors.length || p.stray.length || thin.length) broke.push(`${head[at]}: ${!drew ? 'no drawing ' : ''}${!named ? 'no card ' : ''}${thin.length ? 'thin ' + thin.join(',') + ' ' : ''}${(p.errors[0] || p.stray[0] || '').slice(0, 90)}`);
      p.close && p.close();
    }
    check(`${file} survives losing any one column`, broke.length === 0, broke.slice(0, 3).join(' | ') || head.length + ' columns, each dropped in turn');
  }
  // The node file's two load-bearing columns, kept here rather than sweeping all 27 (that takes minutes): without a
  // name the labels used to throw, and without an id nothing can be picked though the graph still draws.
  const nodeText = fs.readFileSync(path.join(__dirname, '../data/nodes.csv'), 'utf8');
  const nodeHead = d3n.csvParseRows(nodeText)[0];
  for (const column of ['name', 'id']) {
    const at = nodeHead.indexOf(column);
    const p = await load({ data: { nodes: asRows(withoutColumn(nodeText, at)) } });
    await p.tick(1500);
    const status = p.text('[data-draw="graph-status"]') || '';
    check(`a node file with no ${column} column still draws`, /nodes? and [\d,]+ edges?/.test(status) && p.errors.length === 0 && p.stray.length === 0, (p.errors[0] || p.stray[0] || status).slice(0, 150));
    p.close && p.close();
  }

  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
