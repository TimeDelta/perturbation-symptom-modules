// Cycle 3 again, in the canvas drawing (above 400 nodes or 2,500 edges): pointing at an edge and clicking it.
const load = require('./harness');
(async () => {
  const p = await load(), w = p.w; let fails = 0; const ok = (c, m) => { if (!c) { fails++; console.log('FAIL', m); } };
  w.pgSelectNode('PROTEIN:TP53'); await p.tick(14000);
  const made = w.pgGraphMade;
  console.log('canvas', made.usesCanvas, 'nodes', made.lastNodes.length, 'links', made.lastLinks.length, 'view', !!made.canvasView);
  if (!made.usesCanvas) { console.log('not on canvas, nothing tested'); process.exit(); }
  made.sim.stop(); made.lastNodes.forEach((n, j) => { n.x = 400 * (j % 40); n.y = 400 * Math.floor(j / 40); });
  const stage = made.canvasView.stage;
  stage.getBoundingClientRect = () => ({ left: 0, top: 0, width: 1000, height: 700 });
  let hits = 0;
  for (const l of made.lastLinks.slice(0, 30)) {
    const t = made.canvasView.transform, x = (l.source.x + l.target.x) / 2 * t.k + t.x, y = (l.source.y + l.target.y) / 2 * t.k + t.y;
    p.$('#pg-graph-box').dispatchEvent(new w.MouseEvent('pointermove', { bubbles: true, clientX: x, clientY: y }));
    if (!made.tip.hidden) {
      hits++;
      if (hits === 1) {
        console.log('TIP', made.tip.textContent);
        p.$('#pg-graph-box').dispatchEvent(new w.MouseEvent('click', { bubbles: true, clientX: x, clientY: y }));
        console.log('NOTE', p.text('[data-draw="edge-note"]').slice(0, 200));
        ok(p.text('[data-draw="edge-note"]').length > 20, 'the note is filled on canvas');
      }
    }
  }
  console.log('named', hits, 'of 30');
  // A tap, with no pointing before it.
  p.$('#pg-graph-box').dispatchEvent(new w.MouseEvent('pointerleave', { bubbles: true }));
  const far = made.lastLinks.find((m) => Math.hypot(m.source.x - m.target.x, m.source.y - m.target.y) > 300), t2 = made.canvasView.transform;
  const ev = new w.MouseEvent('click', { bubbles: true, clientX: (far.source.x + far.target.x) / 2 * t2.k + t2.x, clientY: (far.source.y + far.target.y) / 2 * t2.k + t2.y });
  Object.defineProperty(ev, 'pointerType', { value: 'touch' });
  p.$('#pg-graph-box').dispatchEvent(ev);
  console.log('tap:', p.text('[data-draw="edge-note"]').slice(0, 120));
  console.log('fails', fails, p.errors.slice(0, 3), p.stray.filter((s) => !/Loading times/.test(s))); process.exit();
})();
