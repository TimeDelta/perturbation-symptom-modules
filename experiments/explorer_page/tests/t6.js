const load = require('./harness');
(async () => {
  const p = await load(), w = p.w; let fails = 0; const ok = (c, m) => { if (!c) { fails++; console.log('FAIL', m); } };
  await p.tick(300);
  const sel = p.$('#pg-subsystem'); console.log(Array.from(sel.querySelectorAll('optgroup')).map((g) => g.label + ' ' + g.children.length).join(', '), '| value', sel.value);
  p.change('#pg-subsystem', 'drug:clozapine'); await p.tick(300); ok(p.text('[data-draw="entity-title"]').startsWith('clozapine'), 'select drug'); ok(sel.value === 'drug:clozapine', 'select value ' + sel.value);
  const btn = p.$('[data-draw="symptom-view"] [data-look]'); console.log(btn.textContent, p.$('[data-draw="symptom-view"] tr:nth-child(1) td:nth-child(6)').textContent);
  p.click(btn); await p.tick(300); console.log(p.text('[data-draw="entity-title"]'), w.__scrolled);
  w.pgSelectNode('GENE:SLC6A4'); await p.tick(300); console.log(p.text('[data-draw="node-cells"]'));
  p.click(p.$('[data-draw="node-chains"] [data-look^="drug"]')); await p.tick(300); console.log(p.text('[data-draw="entity-title"]'));
  console.log('fails', fails, p.errors.slice(0, 3), p.stray); process.exit();
})();
