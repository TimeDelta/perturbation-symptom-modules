const load = require('./harness');
(async () => {
  const p = await load(), w = p.w;
  const T = (l, f) => { const t = Date.now(); f(); console.log(l, Date.now() - t, 'ms'); };
  T('type dopamine', () => p.type('#pg-search', 'dopamine'));
  T('type a word with no match', () => p.type('#pg-search', 'haloperodol'));
  T('drug', () => w.pgSelectEntity('drug', 'haloperidol'));
  T('symptom', () => w.pgSelectEntity('symptom', 'depressed mood'));
  T('gene DRD2', () => w.pgSelectNode('GENE:DRD2'));
  T('hub TP53', () => w.pgSelectNode('PROTEIN:TP53'));
  T('select list', () => w.dash.draw('subsystem-select'));
  T('symptom ID all', () => w.pgSelectEntity('symptom', 'intellectual disability', ''));
  T('show all', () => p.$$('[data-draw="entity-body"] .pg-entity-more').forEach((b) => b.click()));
  // The page's text for a drug, a symptom and a gene, for a read-through.
  for (const [k, n] of [['drug', 'clozapine'], ['symptom', 'parkinsonism']]) { w.pgSelectEntity(k, n); await p.tick(200); console.log('\n=== ' + n + '\n' + p.$$('#pg-explorer > *').filter((e) => !e.hidden).map((e) => (e.id || e.className) + ': ' + e.textContent.replace(/\s+/g, ' ').slice(0, 330)).join('\n')); }
  process.exit();
})();
