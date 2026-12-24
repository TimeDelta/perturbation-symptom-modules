const load = require('./harness');
(async () => {
  const p = await load(), w = p.w;
  w.pgSelectNode('GENE:SLC6A4'); await p.tick(400);
  for (const n of ['node-constants', 'node-features', 'node-descriptors', 'node-drugs', 'node-chains', 'node-signs', 'node-cells', 'learned-node', 'learned-global', 'symptom-view', 'all-constants', 'descriptor-blocks', 'evidence-chart']) {
    const el = p.$('[data-draw="' + n + '"]');
    if (el) console.log('\n##', n, el.textContent.length, el.textContent.slice(0, 450)); else console.log('no', n);
  }
  console.log(Array.from(p.$$('[data-draw]')).map((e) => e.getAttribute('data-draw')).join(' '));
  for (const q of ['serotonin', 'SERT', 'Prozac', 'fluoxetine', '5-HT2A', 'dopamine receptor', 'NMDA', 'sleep', 'sad', 'low mood', 'suicidal', 'tired', 'mania', 'SSRI']) {
    p.type('#pg-search', q);
    console.log(q, '=>', p.$$('[data-draw="matches"] li').slice(0, 4).map((l) => l.textContent).join(' | '));
  }
  process.exit();
})();
