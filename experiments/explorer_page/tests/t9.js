const load = require('./harness');
(async () => {
  const p = await load(), w = p.w; let fails = 0; const ok = (c, m) => { if (!c) { fails++; console.log('FAIL', m); } };
  await p.tick(200);
  for (const s of ['intellectual disability', 'insomnia', 'depressed mood', 'anhedonia', 'irritability or aggression']) {
    p.type('#pg-search', s); p.key('#pg-search', 'Enter'); await p.tick(300);
    console.log('\n' + s, '|', p.text('[data-draw="entity-parts"]'), '| pressed:', (p.$('[data-draw="entity-parts"] [aria-pressed="true"]') || {}).textContent, '| select', p.$('#pg-subsystem').value);
    console.log(p.text('[data-draw="graph-status"]').slice(0, 260)); console.log(p.text('[data-draw="entity-body"]').slice(0, 260));
  }
  w.pgSelectEntity('symptom', 'insomnia'); await p.tick(300);
  const btn = p.$$('[data-draw="entity-parts"] button').find((b) => /relieve/.test(b.textContent)); p.click(btn); await p.tick(300);
  console.log(p.text('[data-draw="graph-status"]').slice(0, 260), w.pgState.subsystem);
  p.click('#pg-back'); await p.tick(300); ok(w.pgState.subsystem === 'symptom:insomnia', 'back ' + w.pgState.subsystem);
  const f = p.$('[data-draw="entity-body"] input');
  if (f) { f.value = 'relieves'; f.dispatchEvent(new w.Event('input')); const d = f.closest('details'); console.log(f.nextElementSibling.textContent, [...d.querySelectorAll('tbody tr')].filter((t) => !t.hidden).slice(0, 4).map((t) => t.textContent)); }
  p.change('#pg-subsystem', 'symptom:intellectual disability'); await p.tick(300); console.log(w.pgState.subsystem);
  console.log('fails', fails, p.errors.slice(0, 3), p.stray); process.exit();
})();
