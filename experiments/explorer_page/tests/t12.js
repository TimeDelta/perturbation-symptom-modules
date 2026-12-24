const load = require('./harness');
(async () => {
  const p = await load(), w = p.w; let fails = 0; const ok = (c, m) => { if (!c) { fails++; console.log('FAIL', m); } };
  await p.tick(300);
  const state = () => ['pg-path', 'pg-box-controls'].map((id) => id + (p.$('#' + id).hidden ? ' hidden' : ' shown')).join(', ');
  console.log('all nodes:', state()); ok(p.$('#pg-path').hidden && !p.$('#pg-box-controls').hidden, 'at the start');
  w.pgSelectNode('GENE:DRD2'); await p.tick(300); console.log('node:', state()); ok(!p.$('#pg-path').hidden, 'with a node');
  w.pgSelectEntity('drug', 'haloperidol'); await p.tick(300); console.log('drug:', state()); ok(p.$('#pg-path').hidden, 'with a drug');
  p.type('#pg-path-search', 'dopamine'); console.log(p.$$('[data-draw="path-matches"] li').length);
  console.log('fails', fails, p.errors.slice(0, 3), p.stray); process.exit();
})();
