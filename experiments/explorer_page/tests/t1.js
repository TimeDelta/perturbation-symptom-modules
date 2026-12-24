const load = require('./harness');
(async () => {
  const p = await load(); let fails = 0; const ok = (c, m) => { if (!c) { fails++; console.log('FAIL', m); } };
  for (const q of ['haloperidol', 'anhedonia', 'depression', 'GABA', 'melatonin', 'DRD2', 'lumateperone', 'domperidone', 'xyzzy']) { p.type('#pg-search', q); console.log(q, '=>', p.text('[data-draw="match-count"]'), '|', p.$$('[data-draw="matches"] li').slice(0, 4).map((l) => l.textContent + (l.querySelector('[data-first]') ? ' <ENTER' : ''))); }
  for (const q of ['haloperidol', 'anhedonia', 'irritability or aggression', 'domperidone', 'intellectual disability', 'DRD2']) {
    const t = Date.now(); p.type('#pg-search', q); p.key('#pg-search', 'Enter'); await p.tick();
    console.log('\n##', q, Date.now() - t, 'ms card hidden', p.$('#card-entity').hidden, '|', p.text('[data-draw="entity-title"]'), '| select', p.$('#pg-subsystem').value);
    console.log(p.text('[data-draw="graph-status"]')); if (!p.$('#card-entity').hidden) console.log(p.text('[data-draw="entity-body"]').slice(0, 700));
    ok(p.$$('[data-draw="matches"] li').length === 0, 'list put away');
  }
  p.click('#pg-back'); await p.tick(); ok(p.text('[data-draw="entity-title"]').startsWith('intellectual'), 'back'); 
  p.click('#pg-back'); await p.tick(); console.log('back2', p.text('[data-draw="entity-title"]'));
  console.log('errors', p.errors.slice(0, 3), 'stray', p.stray.filter((s) => !s.includes('Loading times')).slice(0, 5), 'fails', fails); process.exit();
})();
