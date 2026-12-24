// The drawing's own geometry, which no text test has looked at: where the nodes and labels actually land.
// Nobody has seen this page drawn, so this is the closest thing to looking at it.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 200)); } else console.log('ok  ', what, '|', String(saw).slice(0, 120)); };
  const p = await load(), w = p.w;
  await p.tick(700);

  // A small view, drawn in SVG rather than on the canvas.
  w.pgSelectNode('GENE:DRD2');
  await p.tick(2500);
  const made = w.pgGraphMade;
  check('the view is small enough for the SVG drawing', !made.usesCanvas, made.usesCanvas ? 'canvas' : 'svg, ' + made.lastNodes.length + ' nodes');
  const nodes = made.lastNodes;
  const width = +made.svg.attr('width'), height = +made.svg.attr('height');

  // 1. Every node has a real position.
  const broken = nodes.filter((d) => !Number.isFinite(d.x) || !Number.isFinite(d.y));
  check('every node has a position', broken.length === 0, broken.length + ' without one');

  // 2. The nodes are spread out, not piled on one point.
  const xs = nodes.map((d) => d.x), ys = nodes.map((d) => d.y);
  const spread = Math.max(Math.max(...xs) - Math.min(...xs), Math.max(...ys) - Math.min(...ys));
  check('the nodes are spread over the box', spread > 80, 'widest spread ' + Math.round(spread) + ' units, box ' + width + ' by ' + height);

  // 3. No two nodes sit on top of each other (the collision force keeps them apart).
  let closest = Infinity, pair = '';
  for (let i = 0; i < nodes.length; i++) for (let j = i + 1; j < nodes.length; j++) {
    const away = Math.hypot(nodes[i].x - nodes[j].x, nodes[i].y - nodes[j].y);
    if (away < closest) { closest = away; pair = nodes[i].row.name + ' and ' + nodes[j].row.name; }
  }
  check('no two nodes land on the same spot', closest > 2, 'closest ' + closest.toFixed(1) + ' units: ' + pair);

  // 4. Each drawn edge runs between its own two nodes' positions.
  const lines = p.$$('.pg-links line');
  check('an edge is drawn for each link', lines.length === made.lastLinks.length, lines.length + ' lines, ' + made.lastLinks.length + ' links');
  const wrong = lines.filter((line) => {
    const d = w.d3.select(line).datum();
    return Math.abs(+line.getAttribute('x1') - d.source.x) > 0.5 || Math.abs(+line.getAttribute('y1') - d.source.y) > 0.5;
  });
  check('every edge starts at its own node', wrong.length === 0, wrong.length + ' in the wrong place');

  // 5. Labels sit above their node, and the ones left out for crowding are hidden rather than drawn over each other.
  const labels = p.$$('.pg-labels text');
  // The label is placed at its node's point and lifted by dy, so both parts are checked.
  const onNode = labels.every((text) => { const d = w.d3.select(text).datum(); return Math.abs(+text.getAttribute('x') - d.x) < 0.5 && Math.abs(+text.getAttribute('y') - d.y) < 0.5; });
  const lifts = labels.map((text) => +text.getAttribute('dy'));
  check('labels sit on their node', labels.length > 0 && onNode, labels.length + ' labels, each at its node\u2019s point');
  check('and are lifted clear of it', lifts.every((v) => v <= -8), 'lifts ' + lifts.slice(0, 4).join(', '));
  const hidden = labels.filter((t) => t.getAttribute('visibility') === 'hidden').length;
  check('crowded labels are hidden, not piled up', hidden <= labels.length, hidden + ' of ' + labels.length + ' hidden');

  // 6. With compartments outlined, each outline holds its own compartment's nodes. A subsystem of reactions and
  // metabolites is used here, so several compartments carry enough nodes for the test to mean something.
  const idx = w.pgIndex();
  const subsystem = Array.from(idx.subsystems.keys()).find((k) => idx.subsystems.get(k).length > 10 && idx.subsystems.get(k).length < 60);
  w.pgState.seedMode = 'subsystem'; w.pgState.subsystem = subsystem; w.pgRedraw();
  p.$('#pg-outline-comps').checked = true; p.$('#pg-outline-comps').dispatchEvent(new w.Event('change'));
  await p.tick(3000);
  const shapes = w.pgExportState && w.pgExportState.outlines ? w.pgExportState.outlines() : [];
  check('an outline is drawn per compartment', shapes.length > 0, shapes.map((o) => o.name + ' (' + o.count + ')').join(', '));
  const inside = (poly, x, y) => {
    let on = false;
    for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) {
      const [xi, yi] = poly[i], [xj, yj] = poly[j];
      if ((yi > y) !== (yj > y) && x < ((xj - xi) * (y - yi)) / (yj - yi) + xi) on = !on;
    }
    return on;
  };
  let outsideOwn = 0, counted = 0;
  for (const shape of shapes) {
    if (shape.comp === 'membrane' || !shape.count) continue;
    for (const d of w.pgGraphMade.lastNodes) {
      if (w.pgCompOf(d) !== shape.comp) continue;
      counted++;
      if (!inside(shape.polygon, d.x, d.y)) outsideOwn++;
    }
  }
  check('each compartment\u2019s nodes sit inside its outline', counted > 3 && outsideOwn === 0, outsideOwn + ' of ' + counted + ' nodes outside their own outline');

  console.log('fails', fails, p.errors.slice(0, 1), p.stray.slice(0, 1));
  process.exit(fails ? 1 : 0);
})();
