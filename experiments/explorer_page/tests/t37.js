// Where the compartment layouts put a transport reaction, against the sentence the page makes of it: on the
// membrane circle when one side is extracellular, halfway between cytosol and an organelle in the cell layout, and
// at the mean of its places when it joins three or more compartments.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 220)); } else console.log('ok  ', what, '|', String(saw).slice(0, 130)); };

  const p = await load({ width: 1000 }), w = p.w;
  await p.tick(900);
  const geometry = () => {
    const nodes = w.pgGraphMade.lastNodes || [];
    const box = p.$('[data-draw="graph"]');
    const width = box.clientWidth || 1000;
    return { nodes, cell: w.pgCellLayout(nodes, width, w.pgGraphHeight(width)) };
  };
  const draw = async (id, hops, max) => {
    w.pgState.cellView = true; w.pgState.splitView = false; w.pgState.outlineComps = true;
    w.pgState.hops = hops; w.pgState.max = max;
    w.pgSelectNode(id);
    if (w.pgRedraw) w.pgRedraw();
    await p.tick(1400);
    return geometry();
  };

  // 1. One side extracellular: on the membrane circle.
  let { nodes, cell } = await draw('GENE:DRD2', 2, 90);
  check('the cell layout gives a circle and one anchor per compartment', cell.radius > 0 && cell.anchors.size > 2, 'radius ' + Math.round(cell.radius) + ', ' + cell.anchors.size + ' anchors');
  const onRing = nodes.filter((d) => d.row && w.pgTransportComps(d) && w.pgTransportComps(d).includes('e'));
  check('the drawing holds a node that spans the plasma membrane', onRing.length > 0, onRing.length + ' of ' + nodes.length);
  const offRing = onRing.filter((d) => Math.abs(Math.hypot(d.x - cell.cx, d.y - cell.cy) - cell.radius) > 2);
  check('every one of them sits on the membrane circle', offRing.length === 0, offRing.length ? offRing.map((d) => d.row.name + ' at ' + Math.round(Math.hypot(d.x - cell.cx, d.y - cell.cy))).join(', ') : 'all at radius ' + Math.round(cell.radius));

  // 2. Cytosol and one organelle: halfway between their places.
  ({ nodes, cell } = await draw('MAR12963', 0, 40));
  const pair = nodes.find((d) => d.row && d.row.id === 'MAR12963');
  const comps = pair && w.pgTransportComps(pair);
  check('a cytosol-to-organelle reaction is drawn', !!pair && comps && comps.length === 2 && !comps.includes('e'), comps ? comps.join(' + ') : 'not drawn');
  if (pair) {
    const places = comps.map((c) => cell.anchors.get(c)).filter(Boolean);
    const mid = { x: (places[0].x + places[1].x) / 2, y: (places[0].y + places[1].y) / 2 };
    check('it sits halfway between the two places', Math.hypot(pair.x - mid.x, pair.y - mid.y) < 3, 'off by ' + Math.round(Math.hypot(pair.x - mid.x, pair.y - mid.y)) + ' pixels');
  }

  // 3. Three compartments: the mean of its places.
  ({ nodes, cell } = await draw('MAR06618', 0, 40));
  const three = nodes.find((d) => d.row && d.row.id === 'MAR06618');
  const comps3 = three && w.pgTransportComps(three);
  check('a three-compartment reaction is drawn', !!three && comps3 && comps3.length >= 3, comps3 ? comps3.join(' + ') : 'not drawn');
  if (three) {
    const places = comps3.map((c) => cell.anchors.get(c)).filter(Boolean);
    const mean = { x: places.reduce((s, q) => s + q.x, 0) / places.length, y: places.reduce((s, q) => s + q.y, 0) / places.length };
    check('it sits at the mean of its places', Math.hypot(three.x - mean.x, three.y - mean.y) < 3, 'off by ' + Math.round(Math.hypot(three.x - mean.x, three.y - mean.y)) + ' pixels');
  }

  // The box layout's own case, a reaction in the gap where two boxes face each other, is not covered here: a view
  // with two well-populated boxes and an inner transport reaction in it did not turn up in the test data, and a
  // contrived one would only test pgGapLine, which the cell cases above already reach through pgBoundaryTargets.

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
