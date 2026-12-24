const load = require('./harness');
(async () => {
  const p = await load(); await p.tick(300);
  for (const q of ['halperidol', 'halopridol', 'anhedona', 'insomina', 'DRD22', 'seratonin', 'dopmaine', 'Prozac', 'xyzzyplugh', 'tiredness', 'fatuige', 'psychosys']) {
    const t = Date.now(); p.type('#pg-search', q); const ms = Date.now() - t;
    console.log(q, ms + ' ms', p.text('[data-draw="match-count"]').slice(-60), '|', p.$$('[data-draw="matches"] li').map((l) => l.textContent).join(' / '));
  }
  p.type('#pg-search', 'halperidol'); p.key('#pg-search', 'Enter'); await p.tick(100); console.log('Enter picks nothing:', p.$('#card-entity').hidden);
  p.click(p.$('[data-draw="matches"] button')); await p.tick(300); console.log(p.text('[data-draw="entity-title"]'));
  // A verdict, so the suite reads this file like the others: what it prints above is for reading, and what decides
  // the run is that nothing faulted and nothing was written outside a drawing.
  if (p.errors.length || p.stray.length) { console.log('FAIL the search and the entity card faulted |', p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ')); console.log('1 failed'); process.exit(1); }
  console.log('ok   the search and the entity card ran with no fault and no stray write');
  console.log('all passed'); process.exit(0);
})();
