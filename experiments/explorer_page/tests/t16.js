// Cycle 16: the new views inside the history and the saved default view.
const load = require('./harness');
(async () => {
  const p = await load(), w = p.w; let fails = 0; const ok = (c, m) => { if (!c) { fails++; console.log('FAIL', m); } };
  await p.tick(300);
  const where = () => (w.pgState.seedMode === 'node' ? 'node ' + w.pgState.seedId : w.pgState.subsystem);
  const steps = [['drug', 'haloperidol'], ['symptom', 'insomnia'], ['symptom', 'insomnia', 'relieving drugs']];
  for (const [kind, name, part] of steps) { w.pgSelectEntity(kind, name, part); await p.tick(300); }
  w.pgSelectNode('GENE:DRD2'); await p.tick(300);
  const seen = [where()];
  for (let back = 0; back < 5; back++) { p.click('#pg-back'); await p.tick(300); seen.push(where()); }
  console.log('back through:', seen.join(' <- '));
  for (let on = 0; on < 5; on++) { p.click('#pg-forward'); await p.tick(300); }
  console.log('forward to:', where()); ok(where() === 'node GENE:DRD2', 'forward to the node');
  // Saving a default while a symptom is picked must not save the symptom as the opening view.
  w.pgSelectEntity('symptom', 'insomnia'); await p.tick(300);
  p.click('#pg-save-default'); await p.tick(300);
  const saved = JSON.parse(w.localStorage.getItem('pg-default-view-v1') || '{}');
  console.log('saved keys:', Object.keys(saved).join(', '), '| subsystem:', saved.subsystem, '| note:', p.text('[data-draw="default-note"]'));
  ok(!saved.subsystem && !saved.seedMode, 'the picked symptom is not saved');
  const again = await load({ storage: { 'pg-default-view-v1': JSON.stringify(saved) } });
  await again.tick(300);
  console.log('reopened on:', again.w.pgState.subsystem, '| status:', again.text('[data-draw="graph-status"]').slice(0, 90));
  ok(again.w.pgState.subsystem === 'all:nodes', 'reopens on all nodes');
  console.log('fails', fails, p.errors.slice(0, 3), again.errors.slice(0, 3)); process.exit();
})();
