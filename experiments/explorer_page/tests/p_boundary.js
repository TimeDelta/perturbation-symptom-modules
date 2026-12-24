const load = require('./harness');
(async () => {
  const p = await load({ width: 1000 }), w = p.w;
  await p.tick(900);
  // A subsystem small enough to draw as SVG, with transport reactions in it.
  w.pgState.cellView = true; w.pgState.splitView = false; w.pgState.outlineComps = true;
  w.pgSelectNode('GENE:DRD2'); w.pgState.hops = 2; w.pgState.max = 90;
  if (w.pgRedraw) w.pgRedraw();
  await p.tick(1400);
  const made = w.pgGraphMade;
  const nodes = made.lastNodes || [];
  const transports = nodes.filter((d) => d.row && w.pgTransportComps && w.pgTransportComps(d));
  console.log('nodes', nodes.length, '| transport reactions', transports.length, '| canvas', made.usesCanvas);
  const box = p.$('[data-draw="graph"]');
  const width = box.clientWidth || 1000, height = w.pgGraphHeight(width);
  const cell = w.pgCellLayout(nodes, width, height);
  console.log('cell', JSON.stringify({ radius: Math.round(cell.radius), cx: Math.round(cell.cx), cy: Math.round(cell.cy), anchors: cell.anchors.size }));
  for (const d of transports.slice(0, 6)) {
    const comps = w.pgTransportComps(d);
    const line = [d.row.name.slice(0, 28), comps.join('+')];
    if (cell && cell.radius) {
      const dist = Math.hypot(d.x - cell.cx, d.y - cell.cy);
      line.push('distance from centre ' + Math.round(dist) + ' against radius ' + Math.round(cell.radius));
    }
    console.log(' -', line.join(' | '));
  }
  process.exit(0);
})();
