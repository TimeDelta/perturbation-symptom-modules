// The canvas drawing, which carries every view above 400 nodes or 2,500 edges, including the one the page opens on.
// jsdom paints nothing, so the harness hands it a recording context: what this checks is that the painting runs,
// that every coordinate it paints with is a real number and that no colour comes out empty.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 200)); } else console.log('ok  ', what, '|', String(saw).slice(0, 120)); };
  const p = await load(), w = p.w;
  await p.tick(700);

  // A view a little over the canvas threshold, so its layout settles quickly here.
  const idx = w.pgIndex();
  w.pgState.max = 450; w.pgState.unlimited = false; w.pgState.hops = 0;
  w.pgState.seedMode = 'subsystem'; w.pgState.subsystem = w.pgAllNodesKey;
  w.pgRedraw();
  for (let i = 0; i < 24 && p.paint.calls === 0; i++) await p.tick(2500);
  const made = w.pgGraphMade;

  check('the view is painted on the canvas', !!made.usesCanvas, made.usesCanvas ? made.lastNodes.length + ' nodes, ' + made.lastLinks.length + ' edges' : 'svg');
  check('the painting runs', p.paint.calls > 100, p.paint.calls + ' drawing calls, ' + p.paint.texts + ' of them text');
  check('every coordinate it paints with is a number', p.paint.badNumbers.length === 0, p.paint.badNumbers.slice(0, 3).join(' | ') || 'none');
  check('no colour comes out empty', p.paint.badStyles.length === 0, p.paint.badStyles.slice(0, 3).join(' | ') || 'none');
  check('nothing threw inside an animation frame', p.errors.length === 0, p.errors.slice(0, 1).map((e) => e.slice(0, 160)));

  // A search inside the drawing marks nodes, which repaints the same picture rather than laying it out again.
  const before = p.paint.calls;
  const name = made.lastNodes[0].row.name.slice(0, 6);
  p.type('#pg-find-drawn', name);
  for (let i = 0; i < 12 && p.paint.calls === before; i++) await p.tick(1500);
  check('finding in the drawing paints again', p.paint.calls > before, (p.paint.calls - before) + ' further calls for "' + name + '"');
  check('still every coordinate a number', p.paint.badNumbers.length === 0, p.paint.badNumbers.slice(0, 3).join(' | ') || 'none');
  check('and no colour empty', p.paint.badStyles.length === 0, p.paint.badStyles.slice(0, 3).join(' | ') || 'none');

  console.log('fails', fails, p.errors.slice(0, 1), p.stray.slice(0, 1));
  process.exit(fails ? 1 : 0);
})();
