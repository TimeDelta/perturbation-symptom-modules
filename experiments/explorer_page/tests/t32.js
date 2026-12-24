// Cycle 32: the new views under the page's own filters and grouping.
const load = require('./harness');
(async () => {
  const p = await load(), w = p.w; let fails = 0; const ok = (c, m) => { if (!c) { fails++; console.log('FAIL', m); } };
  await p.tick(300);
  const st = w.pgState;
  const show = (what) => console.log(what, '|', p.text('[data-draw="graph-status"]').replace(/\s+/g, ' ').slice(0, 150));
  // Brain-expressed genes only, currency shown, grouping on, two relations off.
  st.brainOnly = true; st.hideCurrency = false; st.groupBy = 'stable';
  st.relsOff = new Set(['A', 'T+']);
  w.pgSelectEntity('symptom', 'insomnia'); await p.tick(600); show('symptom, filtered and grouped');
  w.pgSelectEntity('drug', 'clozapine'); await p.tick(600); show('drug, filtered and grouped');
  w.pgSelectNode('GENE:DRD2'); await p.tick(600); show('node, filtered and grouped');
  console.log('cards:', p.text('[data-draw="node-study-drugs"]').slice(0, 80), '||', p.text('[data-draw="node-evidence"]').slice(0, 80));
  // Every relation off: nothing to draw.
  st.relsOff = new Set(Array.from(new Set(Array.from(w.pgIndex().rel))));
  w.pgSelectEntity('symptom', 'anhedonia'); await p.tick(600); show('every relation off');
  // No limit on nodes drawn, with a small symptom.
  st.relsOff = new Set(); st.unlimited = true; st.groupBy = 'none'; st.brainOnly = false;
  w.pgSelectEntity('symptom', 'anhedonia'); await p.tick(600); show('no limit');
  ok(!p.errors.length, 'no error: ' + p.errors.slice(0, 2));
  console.log('fails', fails, 'stray', p.stray.filter((s) => !/Loading times/.test(s)).slice(0, 3)); process.exit();
})();
