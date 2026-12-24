// Drop one column at a time from a data file and see whether the page still draws and its cards still fill in.
const load = require('/home/user/x/h/harness');
const fs = require('fs');
const path = require('path');

const parse = (text) => {
  const lines = text.split('\n');
  return { head: lines[0].split(','), lines };
};
const without = (text, column) => {
  const { head, lines } = parse(text);
  const at = head.indexOf(column);
  if (at < 0) return null;
  // Only files with no quoted commas are swept this way, which is checked by the caller.
  return lines.map((line) => (line === '' ? line : line.split(',').filter((_, j) => j !== at).join(','))).join('\n');
};

(async () => {
  const which = process.argv[2], key = process.argv[3];
  const text = fs.readFileSync(path.join('data', which), 'utf8');
  const { head } = parse(text);
  const quoted = /"/.test(text);
  console.log(which, '| columns:', head.join(', '), quoted ? '| has quoted fields, dropping by position is unsafe' : '');
  if (quoted) process.exit(0);
  for (const column of head) {
    const thinned = without(text, column);
    const p = await load({ data: { [key]: thinned } });
    await p.tick(1400);
    p.w.pgSelectNode('GENE:DRD2');
    await p.tick(1300);
    const status = p.text('[data-draw="graph-status"]') || '';
    const detail = p.text('[data-draw="detail"]') || '';
    const cards = ['card-node-evidence', 'card-node-drugs', 'card-node-cells', 'card-node-constants'].map((id) => {
      const el = p.$('#' + id);
      return (el ? el.textContent.replace(/\s+/g, ' ').trim().length : 0);
    });
    const drew = /Showing \d+ node/.test(status), named = /DRD2/.test(detail);
    const thin = cards.filter((n) => n < 30).length;
    const faults = p.errors.length, stray = p.stray.length;
    console.log(`  without ${column.padEnd(14)} draws:${drew ? 'yes' : 'NO '} card:${named ? 'yes' : 'NO '} thin cards:${thin} faults:${faults} stray:${stray}` + (faults ? ' | ' + p.errors[0].slice(0, 110) : ''));
    p.close && p.close();
  }
  process.exit(0);
})();
