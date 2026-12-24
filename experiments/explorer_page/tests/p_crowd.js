const load = require('./harness');
(async () => {
  for (const width of [380, 1000]) {
    const p = await load({ width });
    await p.tick(900);
    const s = p.text('[data-draw="graph-status"]');
    console.log(width, '|', /square pixels/.test(s) ? 'SAYS CROWDED: ' + s.slice(s.search(/At this window size/)) : 'no crowding line');
    console.log('   faults', p.errors.length, p.errors.slice(0,1).join(''));
  }
  // a small view should never say it
  const p = await load({ width: 380 });
  await p.tick(800);
  p.w.pgSelectNode('GENE:TPH2'); p.w.pgState.hops = 1; p.w.pgRedraw && p.w.pgRedraw();
  await p.tick(900);
  const s = p.text('[data-draw="graph-status"]');
  console.log('one hop at 380 |', /square pixels/.test(s) ? 'says crowded' : 'no crowding line', '|', s.slice(0, 90));
  process.exit(0);
})();
