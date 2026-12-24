const load = require('./harness');
(async () => {
  const p = await load(), w = p.w; let fails = 0; const ok = (c, m) => { if (!c) { fails++; console.log('FAIL', m); } };
  await p.tick(200); const hidden = () => p.$$('.pg-card').filter((c) => c.hidden).map((c) => c.id).join(' ');
  console.log('open:', hidden()); ok(p.$('#card-node-evidence').hidden && !p.$('#pg-no-node').hidden, 'put away');
  w.pgSelectNode('GENE:DRD2'); await p.tick(300); console.log('node:', hidden()); ok(p.$$('[data-draw="neighbour-rows"] tr').length > 5, 'rows'); ok(p.$$('[data-draw="node-evidence"] tbody tr').length === 695, 'evidence'); ok(/Drug/.test(p.text('[data-draw="node-drugs"]')), 'drugs');
  p.click('#pg-back'); await p.tick(300); console.log('back:', hidden());
  p.click('#pg-forward'); await p.tick(300); ok(!p.$('#card-node-evidence').hidden, 'forward');
  const q = await load({ loading: true }); console.log('loading:', q.$$('.pg-card').filter((c) => c.hidden).map((c) => c.id), q.errors.slice(0, 2));
  console.log('fails', fails, p.errors.slice(0, 3), p.stray); process.exit();
})();
