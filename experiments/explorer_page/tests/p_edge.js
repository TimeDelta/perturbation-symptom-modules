const load = require('./harness');
(async () => {
  const p = await load(), w = p.w;
  await p.tick(800);
  w.pgSelectNode('GENE:TPH2'); w.pgState.hops = 1; if (w.pgRedraw) w.pgRedraw();
  await p.tick(900);
  const made = w.pgGraphMade;
  console.log('usesCanvas', made.usesCanvas, '| note hidden', made.note && made.note.hidden, '| tip?', !!made.tip, '| links', (made.lastLinks||[]).length);
  const l = made.lastLinks[0];
  console.log('link ends', l.source.x, l.source.y, l.target.x, l.target.y, '| group?', !!l.source.group, !!l.target.group);
  const box = p.$('#pg-graph-box');
  console.log('box classes', box.className, '| rect', JSON.stringify(box.getBoundingClientRect()));
  const svg = made.svg && made.svg.node();
  console.log('svg rect', svg && JSON.stringify(svg.getBoundingClientRect()));
  console.log('__zoom', svg && JSON.stringify(svg.__zoom));
  for (const link of made.lastLinks) {
    const t = svg.__zoom || { k: 1, x: 0, y: 0 };
    const mx = (link.source.x + link.target.x) / 2, my = (link.source.y + link.target.y) / 2;
    const ev = new w.MouseEvent('pointermove', { clientX: mx * t.k + t.x, clientY: my * t.k + t.y, bubbles: true });
    box.dispatchEvent(ev);
    await p.tick(60);
    if (!made.tip.hidden) { console.log('HIT at', Math.round(mx), Math.round(my), '|', (made.tip.textContent || '').slice(0, 90)); break; }
  }
  console.log('tip hidden at end', made.tip.hidden);
  process.exit(0);
})();
