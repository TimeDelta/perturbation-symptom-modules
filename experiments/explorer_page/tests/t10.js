const load = require('./harness');
(async () => {
  const p = await load(), w = p.w, idx = w.pgIndex(); let fails = 0; const ok = (c, m) => { if (!c) { fails++; console.log('FAIL', m); } };
  w.pgSelectNode('PROTEIN:DRD2'); await p.tick(300);
  console.log([...p.$$('[data-draw="detail"] a')].map((a) => a.textContent + ' ' + a.href));
  const f = p.$('#pg-neighbour-filter'); f.value = 'inhibits'; f.dispatchEvent(new w.Event('input', { bubbles: true }));
  const rows = p.$$('[data-draw="neighbour-rows"] tr'); console.log(rows.length, rows[0].textContent, '|', rows[rows.length - 1].textContent);
  f.value = 'zzz'; f.dispatchEvent(new w.Event('input', { bubbles: true })); console.log(p.text('[data-draw="neighbour-rows"]'));
  f.value = ''; f.dispatchEvent(new w.Event('input', { bubbles: true })); ok(p.$$('[data-draw="neighbour-rows"] tr').length > 40, "cleared");
  const withRecords = (type, rel) => idx.nodes.find((n, i) => n.type === type && w.pgEvidenceNearby(idx, w.pgEvidenceIndex(), i).length > 2);
  for (const n of [withRecords('r'), withRecords('e'), idx.nodes[idx.byId.get('RCPT_DRD2')]]) { w.pgSelectNode(n.id); await p.tick(300); console.log(n.id, n.name, '=>', p.text('[data-draw="node-evidence"]').slice(0, 260)); console.log([...p.$$('[data-draw="detail"] a')].map((a) => a.href)); }
  console.log('fails', fails, p.errors.slice(0, 3), p.stray); process.exit();
})();
