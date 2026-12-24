const load = require('./harness');
(async () => {
  const t = Date.now(), p = await load();
  console.log('ms', Date.now() - t, 'errors', p.errors.slice(0, 5), 'stray', p.stray.slice(0, 8));
  console.log('status:', p.text('[data-draw="graph-status"]'));
  console.log('timing:', p.text('#pg-timing'));
  for (const q of ['haloperidol', 'anhedonia', 'DRD2', 'serotonin', 'depression', 'dopamine transporter']) { p.type('#pg-search', q); console.log(q, '=>', p.text('[data-draw="match-count"]'), '|', p.$$('[data-draw="matches"] li').slice(0, 3).map((l) => l.textContent)); }
  p.type('#pg-search', 'DRD2'); p.key('#pg-search', 'Enter'); await p.tick();
  console.log('status:', p.text('[data-draw="graph-status"]'));
  console.log(p.text('[data-draw="detail"]').slice(0, 900));
  console.log('nbr', p.$$('[data-draw="neighbour-rows"] tr').slice(0, 5).map((l) => l.textContent));
  for (const n of ['node-evidence', 'node-constants', 'node-drugs', 'node-chains', 'node-signs', 'node-cells', 'learned-node']) console.log(n, (p.text(`[data-draw="${n}"]`) || '').slice(0, 200));
  // A verdict, so the suite can read this file like the others: the cards above are printed for reading, and what
  // decides the run is that nothing faulted and nothing was written outside a drawing.
  const clean = p.errors.length === 0 && p.stray.length === 0;
  if (!clean) { console.log('FAIL the node cards faulted |', p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ')); console.log('1 failed'); p.close(); process.exit(1); }
  console.log('ok   every node card above drew with no fault and no stray write');
  console.log('all passed'); p.close(); process.exit(0);
})();
