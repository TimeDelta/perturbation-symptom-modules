const load = require('./harness');
(async () => {
  const p = await load({ width: 380 });
  await p.tick(900);
  const w = p.w;
  const svg = p.$('[data-draw="graph"] svg');
  console.log('faults', p.errors.length, p.errors.slice(0, 2).join(' | '));
  console.log('svg size', svg && svg.getAttribute('width'), svg && svg.getAttribute('height'), 'viewBox', svg && svg.getAttribute('viewBox'));
  console.log('nodes drawn', p.$$('[data-draw="graph"] svg circle, [data-draw="graph"] svg rect, [data-draw="graph"] svg polygon').length);
  console.log('labels', p.$$('[data-draw="graph"] svg text').length);
  console.log('status', p.text('[data-draw="graph-status"]').slice(0, 160));
  // a neighbourhood with many nodes, where the label rule has to drop most of them
  w.pgSelectNode('GENE:TPH2'); await p.tick(600);
  w.pgState.hops = 2; w.pgRedraw && w.pgRedraw(); await p.tick(1200);
  console.log('two hops: labels', p.$$('[data-draw="graph"] svg text').length, '| status', p.text('[data-draw="graph-status"]').slice(0, 120));
  const positions = p.$$('[data-draw="graph"] svg circle').slice(0, 400).map((c) => [+c.getAttribute('cx'), +c.getAttribute('cy')]);
  const outside = positions.filter(([x, y]) => !Number.isFinite(x) || !Number.isFinite(y) || x < -5 || y < -5 || x > 400 || y > 2000);
  console.log('circles off the canvas', outside.length, 'of', positions.length, outside.slice(0, 3));
  console.log('faults after', p.errors.length, p.errors.slice(0, 2).join(' | '));
  process.exit(0);
})();
