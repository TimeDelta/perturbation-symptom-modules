// The force-directed neighbourhood drawing.
// Seconds from opening the page to each loading step of the first drawing, listed in the fold under the drawing, to see
// what makes opening slow. Each step is noted once.
window.pgTimes = window.pgTimes || [];
window.pgTime = function (step, note) {
  if (window.pgTimes.some((t) => t.step === step)) return;
  window.pgTimes.push({ step, note: note || '', at: performance.now() / 1000 });
  dash.draw('loading-times');
};
dash.draw('loading-times', (el) => {
  if (!window.pgTimes.length) { el.textContent = 'Nothing timed yet: the drawing has not loaded.'; return; }
  let before = 0;
  el.textContent = 'In seconds since the page opened: ' + window.pgTimes.map((t) => {
    const text = `${t.step} at ${t.at.toFixed(1)} (+${(t.at - before).toFixed(1)})${t.note ? ', ' + t.note : ''}`;
    before = t.at;
    return text;
  }).join('; ') + '.';
});
// Node colour: by type, or by a parameter shown as the opacity of one colour (0.15 at the low end, 1 at the high end).
window.pgColourScales = {
  tpm: { label: 'Gene brain TPM', domain: [0, 3], value: (row) => (row.type === 'g' && row.brain_tpm !== '' ? Math.log10(1 + (+row.brain_tpm)) : null), ticks: ['0', '10', '100', '1,000+'] },
  degree: { label: 'Degree k', domain: [0, 3], value: (row) => Math.log10(+row.degree || 1), ticks: ['1', '10', '100', '1,000+'] },
  // Hops from the picked node (in the path view, edges along the path from its start): read from the drawn node, not
  // the node row, and nearest darkest. A group takes its nearest member's hop.
  hop: { label: 'Hops from the picked node', byDatum: true, domain: [0, 1], value: () => null, ticks: [] },
  // Study drugs acting on the node (entities.js), which is 0 for most nodes and up to a few dozen on a receptor gene.
  drugs: { label: 'Study drugs acting on it', domain: [0, 1.65], value: (row) => { const n = window.pgDrugsOnNode ? window.pgDrugsOnNode(+row.i) : 0; return n ? Math.log10(1 + n) : null; }, ticks: ['1', '3', '10', '44'] },
  evidence: { label: 'Symptoms with evidence', domain: [0, 1.05], value: (row) => { const n = window.pgEvidenceCount ? window.pgEvidenceCount(+row.i) : 0; return n ? Math.log10(1 + n) : null; }, ticks: ['1', '3', '6', '11'] },
};
// The largest hop a node can have in the view: the hops setting, the path's length in the path view, 0 for "All nodes".
window.pgHopMost = function () {
  const st = window.pgState, idx = window.pgIndex();
  if (idx && window.pgPathOn && window.pgPathOn(st)) return Math.max(1, window.pgShortestPaths(idx, st).length);
  if (window.pgIsAllNodes && window.pgIsAllNodes(st)) return 0;
  return st.hops;
};
// How a drawn node is filled, as [colour, opacity]: one rule for the SVG drawing and for the canvas drawing of large
// neighbourhoods (canvas.js).
window.pgNodePaint = function () {
  const mode = window.pgState.colorBy, colors = window.pgColors;
  if (mode === 'type' || !window.pgColourScales[mode]) return (d) => [colors.type[d.row.type], 1];
  const scale = window.pgColourScales[mode];
  if (scale.byDatum) {
    const most = window.pgHopMost(), fade = d3.scaleLinear().domain([0, Math.max(1, most)]).range([1, 0.2]).clamp(true);
    const colour = (dash.colors && dash.colors[0]) || 'var(--color-fg)';
    return (d) => (d.hop === undefined || d.hop === null ? ['var(--cds-chart-muted)', 0.5] : [colour, fade(d.hop)]);
  }
  const opacity = d3.scaleLinear().domain(scale.domain).range([0.15, 1]).clamp(true);
  const colour = mode === 'tpm' ? colors.type.g : mode === 'evidence' ? dash.colors[3] : (dash.colors && dash.colors[0]) || 'var(--color-fg)';
  // A group of alike nodes takes the mean of its members' values on the scale, over the members that have one.
  const valueOf = (d) => {
    if (!d.memberRows) return scale.value(d.row);
    const values = d.memberRows.map(scale.value).filter((v) => v !== null);
    return values.length ? d3.mean(values) : null;
  };
  return (d) => { const value = valueOf(d); return value === null ? ['var(--cds-chart-muted)', 0.5] : [colour, opacity(value)]; };
};
window.pgApplyColour = function (selection) {
  const paint = window.pgNodePaint();
  selection.style('fill', (d) => paint(d)[0]).style('fill-opacity', (d) => paint(d)[1]);
};

// Compartment outlines ('Outline compartments'). A drawn node is outlined with its compartment when it sits in one
// compartment: a metabolite, or a reaction whose metabolites are all in one compartment; a group of alike nodes when
// all its members share one; a gene goes where its DNA is (pgPlaceOf below). Proteins and other nodes with no compartment
// float free outside the outlines with a dotted ring, except membrane proteins (pgMembraneOf), which sit on
// their membrane, and reactions that span compartments sit between them. The
// layout pulls each compartment's nodes towards a point of its own (the compartment with most nodes in the middle,
// the rest on a ring around it), and each outline is the convex hull of its compartment's nodes with a margin.
window.pgState.outlineComps = window.pgState.outlineComps === undefined ? true : window.pgState.outlineComps;
window.pgCompPull = 0.2;
// Each compartment's colour: its outline's shading, its line and its name, and its entry in the key under the drawing.
// Fixed per compartment code, so a compartment keeps its colour from one drawing to the next; a code not named is grey.
window.pgCompColours = { c: '#59a14f', e: '#76b7b2', m: '#e15759', i: '#ff9d9a', r: '#4e79a7', g: '#b07aa1', n: '#9c755f', x: '#edc948', l: '#f28e2b' };
window.pgCompColour = (comp) => window.pgCompColours[comp] || '#8c8c8c';
window.pgCompOrder = ['e', 'c', 'n', 'r', 'g', 'm', 'i', 'x', 'l'];
// 'Cell layout' (with 'Outline compartments'): the compartments placed roughly as in a cell. The plasma membrane is a
// circle round the cytosol, each organelle's nodes are pulled to a place of its own inside it (nucleus left of the
// middle, ER above it, Golgi above and right, mitochondria right, peroxisomes and lysosomes below), and extracellular
// nodes sit in a ring outside. The places are fixed fractions of the circle's radius; they are a schematic, not data.
window.pgState.cellView = !!window.pgState.cellView;
window.pgCellPlaces = { c: [0.15, 0.1], n: [-0.3, 0], r: [-0.3, -0.45], g: [0.1, -0.5], m: [0.4, 0.15], i: [0.45, 0.35], x: [0.15, 0.5], l: [-0.2, 0.5] };
window.pgCellLayout = function (nodes, width, height) {
  let inside = 0, outside = 0;
  for (const d of nodes) { const c = window.pgCompOf(d); if (c === 'e') outside++; else if (c) inside++; }
  const radius = 60 + 16 * Math.sqrt(inside), cx = width / 2, cy = height / 2, anchors = new Map();
  for (const [c, [u, v]] of Object.entries(window.pgCellPlaces)) anchors.set(c, { x: cx + u * radius, y: cy + v * radius });
  return { anchors, radius, outer: radius + 30 + 8 * Math.sqrt(outside), cx, cy };
};
// 'Separate compartments' (with 'Outline compartments'): each compartment gets a box of its own, sized by its node
// count and packed in rows with a gap between boxes, so no two compartments overlap; nodes in no compartment (proteins
// above all) get no box and float free, and transport reactions sit between their boxes. Each node is laid out inside its own box only,
// and edges between compartments run between the boxes.
window.pgState.splitView = !!window.pgState.splitView;
// The drawing's height follows its width, so the status line can work out the same area without measuring.
window.pgGraphHeight = (width) => Math.max(480, Math.min(720, Math.round(width * 0.62)));
window.pgSplitLayout = function (nodes, width, height, inCell) {
  const counts = new Map();
  // Transport reactions get no box: they sit on the boundary between their compartments (pgBoundaryTargets).
  for (const d of nodes) { if (window.pgTransportComps(d)) continue; const c = window.pgCompOf(d); if (!c) continue; counts.set(c, (counts.get(c) || 0) + 1); }
  const order = window.pgCompOrder.filter((c) => counts.has(c)).concat(Array.from(counts.keys()).filter((c) => c && !window.pgCompOrder.includes(c)).sort());
  if (counts.has('')) order.push('');
  // With 'Cell layout' too, the boxes packed inside the membrane circle are the intracellular compartments only:
  // extracellular nodes stay in the ring outside it, and nodes in no single compartment get a box below the ring.
  const packed = inCell ? order.filter((c) => c !== 'e' && c !== '') : order;
  const gap = inCell ? 36 : 60, side = (c) => 70 + 26 * Math.sqrt(counts.get(c));
  const area = packed.reduce((s, c) => s + (side(c) + gap) ** 2, 0);
  const aspect = inCell ? 1 : width / height;
  const rowWidth = packed.length ? Math.max(Math.sqrt(area * aspect), Math.max(...packed.map(side)) + gap) : 0;
  const regions = new Map();
  let x = 0, y = 0, rowHeight = 0, widest = 0;
  for (const c of packed) {
    const s = side(c);
    if (x > 0 && x + s > rowWidth) { x = 0; y += rowHeight + gap; rowHeight = 0; }
    regions.set(c, { x0: x, y0: y, x1: x + s, y1: y + s, count: counts.get(c) });
    x += s + gap; rowHeight = Math.max(rowHeight, s); widest = Math.max(widest, x - gap);
  }
  const cx = width / 2, cy = height / 2, dx = cx - widest / 2, dy = cy - (y + rowHeight) / 2, anchors = new Map();
  for (const [c, r] of regions) { r.x0 += dx; r.x1 += dx; r.y0 += dy; r.y1 += dy; }
  const layout = { anchors, regions, cx, cy };
  if (inCell) {
    // The circle reaches every corner of the packed boxes, with a margin, so each box lies wholly inside it.
    let reach = 0;
    for (const r of regions.values()) for (const [px, py] of [[r.x0, r.y0], [r.x1, r.y0], [r.x0, r.y1], [r.x1, r.y1]]) reach = Math.max(reach, Math.hypot(px - cx, py - cy));
    layout.radius = Math.max(80, reach + 24);
    layout.outer = layout.radius + 30 + 8 * Math.sqrt(counts.get('e') || 0);
    if (counts.has('')) {
      const s = side(''), top = cy + layout.outer + 50;
      regions.set('', { x0: cx - s / 2, y0: top, x1: cx + s / 2, y1: top + s, count: counts.get('') });
    }
  }
  for (const [c, r] of regions) anchors.set(c, { x: (r.x0 + r.x1) / 2, y: (r.y0 + r.y1) / 2 });
  return layout;
};
// Keeps each node inside its compartment's box in 'Separate compartments'.
window.pgRegionForce = function (split) {
  let nodes = [];
  const force = () => {
    for (const d of nodes) {
      if (window.pgTransportComps(d)) continue;
      const r = split.regions.get(window.pgCompOf(d) || '');
      if (!r) continue;
      const m = 12;
      if (d.x < r.x0 + m) d.x = r.x0 + m; else if (d.x > r.x1 - m) d.x = r.x1 - m;
      if (d.y < r.y0 + m) d.y = r.y0 + m; else if (d.y > r.y1 - m) d.y = r.y1 - m;
    }
  };
  force.initialize = (list) => { nodes = list; };
  // With 'Cell layout' too, extracellular nodes are also kept outside the membrane circle.
  if (split.radius) {
    const membrane = window.pgMembraneForce(split), both = () => { force(); membrane(); };
    both.initialize = (list) => { force.initialize(list); membrane.initialize(list.filter((d) => window.pgCompOf(d) === 'e')); };
    return both;
  }
  return force;
};
// Membrane proteins: protein nodes and Reactome complexes or sets that sit in a membrane in vivo. The graph gives them
// no compartment, so this is placement for the compartment drawings only; the node file is unchanged. The first rule
// that applies decides the membrane, the graph's own edges before the node class:
// 1. transport: the node catalyses transport reactions (a C or Rt edge to a reaction whose metabolites sit in two
//    compartments). It goes on the boundary that most of them cross; a tie goes to the pair that comes first in
//    pgCompOrder. This covers transporters and pumps (SLC carriers, ABC transporters, P-type ATPases and the rest),
//    and any channel or complex Human-GEM or Reactome gives a transport step, wherever the membrane is: inner
//    mitochondrial carriers between cytosol and mitochondrion, SERCA on the ER, SPCA on the Golgi and so on.
// 2. conductance: a Df edge (driving force on the membrane potential), which the graph draws only for pores in the
//    plasma membrane: on the plasma membrane.
// 3. G protein: the target of a Gp or Gs edge (a receptor couples to it). Heterotrimeric G proteins are lipid-anchored
//    to the inner face of the plasma membrane, so they are drawn on it too, though they do not cross it.
// 4. class: by the HGNC gene group, for a protein no edge places: G protein-coupled receptors, receptor kinases,
//    ligand-gated and voltage-gated ion channels on the plasma membrane; IP3 and ryanodine receptors on the ER
//    membrane and two-pore channels (TPCN) on the lysosome's, should a class hold them.
// A transporter, pump or other channel that none of these places keeps floating free with its dotted ring: its group
// spans membranes, and the graph does not say which one it sits in. Nuclear receptors are soluble and float free.
// Returns { side: 'e;c', how, n } (the two compartment codes in pgCompOrder, the rule and, for transport, how many
// reactions), null for none, or undefined while the graph or the node classes are still loading. Worked out once per
// graph.
window.pgMembraneClassSides = { GPCR: 'e;c', 'receptor kinase': 'e;c', 'ligand-gated ion channel': 'e;c', 'voltage-gated ion channel': 'e;c' };
window.pgMembranePair = (a, b) => {
  const rank = (c) => { const k = window.pgCompOrder.indexOf(c); return k < 0 ? 99 : k; };
  return [a, b].sort((x, y) => rank(x) - rank(y) || (x < y ? -1 : 1)).join(';');
};
window.pgMembraneOf = function (row) {
  if (!row || (row.type !== 'p' && row.type !== 'e')) return null;
  const idx = window.pgIndex();
  if (!idx) return undefined;
  if (!window.pgMembraneMemo || window.pgMembraneMemo.idx !== idx) window.pgMembraneMemo = { idx, map: new Map() };
  const memo = window.pgMembraneMemo.map, i = +row.i;
  if (memo.has(i)) return memo.get(i);
  const pairs = new Map();
  let conductance = false, gProtein = false;
  for (let j = idx.start[i]; j < idx.start[i + 1]; j++) {
    const k = idx.incident[j], rel = idx.rel[k], out = idx.src[k] === i, other = out ? idx.tgt[k] : idx.src[k];
    if (rel === 'C' || rel === 'Rt') {
      const r = idx.nodes[other];
      if (!r || r.type !== 'r') continue;
      const comps = String(r.comp || '').split(';').map((c) => c.trim()).filter(Boolean);
      if (comps.length !== 2) continue;
      const key = window.pgMembranePair(comps[0], comps[1]);
      pairs.set(key, (pairs.get(key) || 0) + 1);
    } else if (rel === 'Df+' || rel === 'Df-') conductance = true;
    else if ((rel === 'Gp' || rel === 'Gs') && !out) gProtein = true;
  }
  let answer = null;
  if (pairs.size) {
    const rank = (key) => { const [a, b] = key.split(';'), r = (c) => { const k = window.pgCompOrder.indexOf(c); return k < 0 ? 99 : k; }; return r(a) * 100 + r(b); };
    const [side, n] = Array.from(pairs).sort((a, b) => b[1] - a[1] || rank(a[0]) - rank(b[0]))[0];
    answer = { side, how: 'transport', n };
  } else if (conductance) answer = { side: 'e;c', how: 'conductance' };
  else if (gProtein) answer = { side: 'e;c', how: 'G protein' };
  else if (row.type === 'p') {
    const c = window.pgNodeClass(row.i);
    if (!c && dash.data('node_classes').status !== 'ok') return undefined;
    if (c && window.pgMembraneClassSides[c.node_class]) {
      const symbol = String(row.symbol || row.name || '');
      const side = /^(ITPR|RYR)\d/.test(symbol) ? 'c;r' : /^TPCN\d/.test(symbol) ? 'c;l' : window.pgMembraneClassSides[c.node_class];
      answer = { side, how: 'class', cls: c.node_class };
    }
  }
  memo.set(i, answer);
  return answer;
};
// The membrane's name for a pair of compartment codes.
window.pgMembraneName = function (side) {
  const names = { 'e;c': 'the plasma membrane', 'c;r': 'the ER membrane', 'c;m': 'the mitochondrial membranes', 'c;i': 'the outer mitochondrial membrane', 'm;i': 'the inner mitochondrial membrane',
    'c;l': 'the lysosomal membrane', 'c;g': 'the Golgi membrane', 'c;x': 'the peroxisomal membrane', 'c;n': 'the nuclear envelope' };
  if (names[side]) return names[side];
  const [a, b] = String(side).split(';');
  return 'the boundary between ' + (window.pgCompLabel(a) || a) + ' and ' + (window.pgCompLabel(b) || b);
};
// Why a node sits on its membrane, for its tooltip.
window.pgMembraneWhy = function (m) {
  if (!m) return '';
  if (m.how === 'transport') return 'catalyses ' + m.n + ' transport reaction' + (m.n === 1 ? '' : 's') + ' across it in the graph';
  if (m.how === 'conductance') return 'a pore with a driving-force edge on the membrane potential';
  if (m.how === 'G protein') return 'a G protein a receptor couples to (anchored to its inner face)';
  return 'by its class, ' + m.cls + ' (no edge in the graph places it)';
};
// Nodes held on a boundary between compartments: transport reactions (a reaction, or a group of them, whose metabolites
// sit in more than one compartment) and membrane proteins (pgMembraneOf; a group only when all its members sit in the
// same membrane). Returns the compartment codes it joins, or null for any other node. Kept on the node, like pgCompOf,
// once the graph and the node classes have loaded.
window.pgTransportComps = function (d) {
  if (d.transportComps !== undefined) return d.transportComps;
  let comps = null;
  const rows = d.memberRows || [d.row];
  if (!window.pgCompOf(d) && rows.length) {
    if (rows.every((row) => row && row.type === 'r' && String(row.comp || '').includes(';'))) {
      const set = new Set();
      for (const row of rows) for (const c of String(row.comp).split(';')) if (c.trim()) set.add(c.trim());
      comps = Array.from(set);
    } else if (rows.every((row) => row && (row.type === 'p' || row.type === 'e'))) {
      const found = rows.map((row) => window.pgMembraneOf(row));
      if (found.some((m) => m === undefined)) return null;
      if (found[0] && found.every((m) => m && m.side === found[0].side)) {
        comps = found[0].side.split(';'); d.membrane = found[0].side; d.membraneInfo = rows.length === 1 ? found[0] : null;
      }
    }
  }
  d.transportComps = comps;
  return comps;
};
// Where each transport reaction is held in the compartment layouts: on the boundary between the compartments it joins.
// - Across the plasma membrane (one side extracellular) with the membrane circle drawn: on the circle ({ ring: true }).
// - Between two compartment boxes ('Separate compartments'): the middle of the gap between the two boxes, on the
//   stretch where they face each other.
// - Between cytosol and an organelle in 'Cell layout' alone (organelles have no fixed edge there): halfway between the
//   two compartments' places.
// - Three or more compartments, or a compartment with no place in the drawing: the mean of the places it has (on the
//   circle if one side is extracellular and the circle is drawn); with no place at all, no target.
window.pgBoundaryTargets = function (nodes, cell, anchors) {
  const targets = new Map();
  if (!cell) return targets;
  const facing = (a, b) => ({ x: (Math.max(a.x0, b.x0) + Math.min(a.x1, b.x1)) / 2, y: (Math.max(a.y0, b.y0) + Math.min(a.y1, b.y1)) / 2 });
  for (const d of nodes) {
    const comps = window.pgTransportComps(d);
    if (!comps) continue;
    if (cell.radius && comps.includes('e')) { targets.set(d, { ring: true }); continue; }
    if (comps.length === 2 && cell.regions && cell.regions.has(comps[0]) && cell.regions.has(comps[1])) {
      const a = cell.regions.get(comps[0]), b = cell.regions.get(comps[1]);
      targets.set(d, Object.assign(facing(a, b), { segment: window.pgGapLine(a, b) }));
      continue;
    }
    const places = comps.map((c) => anchors.get(c)).filter(Boolean);
    if (places.length) targets.set(d, { x: d3.mean(places, (p) => p.x), y: d3.mean(places, (p) => p.y) });
  }
  return targets;
};
// The line down the middle of the gap between two compartment boxes, along the stretch where they face each other
// (12 px in from that stretch's ends), as { x0, x1, y0, y1 }: on the axis where the boxes overlap it runs the length of
// the overlap; on the other it is the middle of the gap. Boxes that face on neither axis give the middle point alone.
window.pgGapLine = function (a, b) {
  const span = (lo, hi) => (hi - lo > 24 ? [lo + 12, hi - 12] : [(lo + hi) / 2, (lo + hi) / 2]);
  const along = (a0, a1, b0, b1) => { const lo = Math.max(a0, b0), hi = Math.min(a1, b1); return hi > lo ? span(lo, hi) : [(lo + hi) / 2, (lo + hi) / 2]; };
  const [x0, x1] = along(a.x0, a.x1, b.x0, b.x1), [y0, y1] = along(a.y0, a.y1, b.y0, b.y1);
  return { x0, x1, y0, y1 };
};
// Holds each membrane protein and transport reaction exactly on its boundary in the compartment layouts: on the
// plasma-membrane circle, or on the gap line between two compartment boxes (pgGapLine). Each step it works out where
// the node is about to move and pins it (fx, fy) at the nearest point of the boundary, so it slides along the boundary
// but never leaves it; a node being dragged is pinned at the boundary point nearest the pointer. A node with no
// boundary line in the drawing (cytosol and an organelle in 'Cell layout' alone, where organelles have no fixed edge,
// or three or more compartments) is only pulled, as before. snap() puts every such node on its boundary at once, for
// a layout restored from a kept copy.
window.pgMembraneClamp = function (cell, boundary, getSim) {
  let nodes = [];
  const onto = (d, x, y) => {
    const b = boundary.get(d);
    if (!b) return null;
    if (b.ring) { const dx = x - cell.cx, dy = y - cell.cy, dist = Math.hypot(dx, dy) || 1; return [cell.cx + (dx * cell.radius) / dist, cell.cy + (dy * cell.radius) / dist]; }
    if (b.segment) { const g = b.segment; return [Math.min(Math.max(x, g.x0), g.x1), Math.min(Math.max(y, g.y0), g.y1)]; }
    return null;
  };
  const force = () => {
    const sim = getSim(), keep = sim ? 1 - sim.velocityDecay() : 0.6;
    for (const d of nodes) {
      const dragged = d.fx != null && d.fx !== d.membraneFx;
      const p = dragged ? onto(d, d.fx, d.fy) : onto(d, d.x + (d.vx || 0) * keep, d.y + (d.vy || 0) * keep);
      if (!p) continue;
      d.fx = d.membraneFx = p[0]; d.fy = p[1];
    }
  };
  // Every node held on a boundary: membrane proteins and transport reactions alike.
  force.initialize = (list) => { nodes = list.filter((d) => boundary.has(d)); };
  force.snap = () => {
    for (const d of nodes) {
      if (!Number.isFinite(d.x)) continue;
      const p = onto(d, d.x, d.y);
      if (p) { d.x = d.fx = d.membraneFx = p[0]; d.y = d.fy = p[1]; d.vx = d.vy = 0; }
    }
  };
  return force;
};
// Keeps compartment nodes on their side of the membrane: extracellular ones outside the circle, the rest inside.
window.pgMembraneForce = function (cell) {
  let nodes = [];
  const force = () => {
    for (const d of nodes) {
      const c = window.pgCompOf(d);
      if (!c) continue;
      const dx = d.x - cell.cx, dy = d.y - cell.cy, dist = Math.hypot(dx, dy) || 1, out = c === 'e';
      const limit = out ? cell.radius + 14 : cell.radius - 12;
      if (out ? dist < limit : dist > limit) { d.x = cell.cx + (dx * limit) / dist; d.y = cell.cy + (dy * limit) / dist; }
    }
  };
  force.initialize = (list) => { nodes = list; };
  return force;
};
// The drawings place each gene where its DNA is: the 14 genes of the mitochondrial genome (HGNC symbols MT-…) in the
// mitochondrion and every other gene in the nucleus. The graph itself gives genes no compartment; this is placement
// for the compartment drawings only, and the node file is unchanged.
window.pgMitoGene = (row) => /^MT-/.test(String(row.symbol || row.name || ''));
window.pgPlaceOf = (row) => (!row ? '' : row.comp ? String(row.comp) : row.type === 'g' ? (window.pgMitoGene(row) ? 'm' : 'n') : '');
window.pgCompOf = function (d) {
  if (d.compartment !== undefined) return d.compartment;
  const rows = d.memberRows || [d.row], comp = window.pgPlaceOf(rows[0]);
  d.compartment = comp && !comp.includes(';') && rows.every((row) => window.pgPlaceOf(row) === comp) ? comp : null;
  return d.compartment;
};
// Where each compartment's nodes are pulled to. A compartment's nodes take up about spread(n) around its point.
window.pgCompAnchors = function (nodes, width, height) {
  const counts = new Map();
  for (const d of nodes) { const c = window.pgCompOf(d); if (c) counts.set(c, (counts.get(c) || 0) + 1); }
  const order = Array.from(counts).sort((a, b) => b[1] - a[1]), anchors = new Map();
  if (!order.length) return anchors;
  const spread = (n) => 20 + 14 * Math.sqrt(n), cx = width / 2, cy = height / 2;
  anchors.set(order[0][0], { x: cx, y: cy });
  const rest = order.slice(1);
  if (rest.length) {
    const ring = Math.max(spread(order[0][1]) + d3.max(rest, (r) => spread(r[1])) + 60, d3.sum(rest, (r) => 2 * spread(r[1]) + 60) / (2 * Math.PI));
    rest.forEach(([c], j) => {
      const angle = -Math.PI / 2 + (2 * Math.PI * j) / rest.length;
      anchors.set(c, { x: cx + ring * Math.cos(angle), y: cy + ring * Math.sin(angle) });
    });
  }
  return anchors;
};
// Convex hull of [x, y] points (monotone chain).
window.pgHull = function (points) {
  const p = points.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  if (p.length < 3) return p;
  const cross = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]);
  const lower = [], upper = [];
  for (const q of p) { while (lower.length >= 2 && cross(lower[lower.length - 2], lower[lower.length - 1], q) <= 0) lower.pop(); lower.push(q); }
  for (let j = p.length - 1; j >= 0; j--) { const q = p[j]; while (upper.length >= 2 && cross(upper[upper.length - 2], upper[upper.length - 1], q) <= 0) upper.pop(); upper.push(q); }
  return lower.slice(0, -1).concat(upper.slice(0, -1));
};
// One outline per compartment drawn: the hull of its nodes widened by margin on every side (the hull of a ring of
// points around each corner of the plain hull), largest first, with the point at its top where its name goes.
window.pgCompOutlines = function (nodes, margin, cell) {
  // 'Separate compartments': each region's box is the outline, labelled in its compartment's colour.
  // With 'Cell layout' too, the membrane circle is drawn round the intracellular boxes.
  if (cell && cell.regions) {
    const boxes = Array.from(cell.regions, ([comp, r]) => ({ comp: comp || 'none', name: comp ? window.pgCompLabel(comp) : 'no single compartment',
      polygon: [[r.x0, r.y0], [r.x1, r.y0], [r.x1, r.y1], [r.x0, r.y1]], top: [(r.x0 + r.x1) / 2, r.y0], count: r.count, colour: comp ? window.pgCompColour(comp) : '#8c8c8c' }));
    if (cell.radius) {
      const circle = d3.range(72).map((j) => [cell.cx + cell.radius * Math.cos((Math.PI * j) / 36), cell.cy + cell.radius * Math.sin((Math.PI * j) / 36)]);
      boxes.unshift({ comp: 'membrane', name: 'plasma membrane (extracellular outside)', polygon: circle, top: [cell.cx, cell.cy - cell.radius], count: 0, colour: window.pgCompColour('e') });
    }
    return boxes;
  }
  const byComp = new Map();
  for (const d of nodes) {
    const c = window.pgCompOf(d);
    if (!c || !Number.isFinite(d.x)) continue;
    if (!byComp.has(c)) byComp.set(c, []);
    byComp.get(c).push([d.x, d.y]);
  }
  const ring = d3.range(16).map((j) => [margin * Math.cos((Math.PI * j) / 8), margin * Math.sin((Math.PI * j) / 8)]);
  const outlines = [];
  for (const [comp, all] of byComp) {
    if (cell && (comp === 'c' || comp === 'e')) continue;
    // In a large compartment the outline leaves out the 1% of its nodes farthest from its middle, as the canvas
    // drawing's fit to the box does: a few nodes pulled far off by their edges would stretch it over the others.
    let points = all;
    if (all.length > 200) {
      const mx = d3.median(all, (q) => q[0]), my = d3.median(all, (q) => q[1]);
      const far = all.map((q) => Math.hypot(q[0] - mx, q[1] - my)).sort((a, b) => a - b)[Math.floor(all.length * 0.99)];
      points = all.filter((q) => Math.hypot(q[0] - mx, q[1] - my) <= far);
    }
    const wide = [];
    for (const [x, y] of window.pgHull(points)) for (const [u, v] of ring) wide.push([x + u, y + v]);
    const polygon = window.pgHull(wide);
    let top = polygon[0];
    for (const q of polygon) if (q[1] < top[1]) top = q;
    outlines.push({ comp, name: window.pgCompLabel(comp), polygon, top, count: all.length, colour: window.pgCompColour(comp) });
  }
  outlines.sort((a, b) => b.count - a.count);
  if (cell) {
    const membrane = d3.range(72).map((j) => [cell.cx + cell.radius * Math.cos((Math.PI * j) / 36), cell.cy + cell.radius * Math.sin((Math.PI * j) / 36)]);
    outlines.unshift({ comp: 'c', name: 'cytosol, inside the plasma membrane', polygon: membrane, top: [cell.cx, cell.cy - cell.radius], count: 0, colour: window.pgCompColour('c') });
  }
  return outlines;
};

// Grouping of alike nodes, off by default ('Group alike nodes'). Colour refinement on the drawn neighbourhood: every
// node starts with a colour for its node type and class (the class that sets its shape); each step gives it a new
// colour from its old colour and the set of (relation, direction, neighbour colour) over its drawn edges. Nodes keep
// one colour only while they have the same kinds of edges to the same groups of neighbours. It is a set, not a count:
// five edges to one group match one edge to it. Run until a step splits no group, this is the coarsest regular
// equivalence that keeps node types and classes apart (the CATREGE procedure of Borgatti and Everett 1993). The
// picked node is never grouped; in subsystem mode the subsystem's reactions group only among themselves.
// It adds no fitted parameter: the step count is the viewer's choice.
window.pgState.groupBy = window.pgState.groupBy || 'none';
window.pgGroupSteps = { none: 0, '1': 1, '2': 2, stable: Infinity };
window.pgGroupingKey = (st) => JSON.stringify([st.seedMode, st.seedId, st.subsystem, st.hops, st.max, Array.from(st.relsOff).sort(), st.hideCurrency, st.brainOnly, (dash.data('node_classes') || {}).status, st.groupBy, !!st.unlimited]);
// Above this many drawn nodes (a closed group is one drawn node) the layout is worked out once and shown without
// animation, and the drawing first says how much there is and waits for a go-ahead.
window.pgStaticAbove = 2000;
// Groups the viewer opened by clicking them; kept only while the neighbourhood and the grouping stay the same.
window.pgOpenGroups = function (st) {
  const key = window.pgGroupingKey(st);
  if (!st.groupsOpen || st.groupsOpen.key !== key) st.groupsOpen = { key, groups: new Set() };
  return st.groupsOpen.groups;
};
// With countOnly it returns only how many nodes the grouped neighbourhood draws (every group closed), which is what
// 'Most nodes drawn' counts.
window.pgGrouping = function (idx, st, hood, countOnly) {
  const steps = window.pgGroupSteps[st.groupBy];
  if (!steps || !hood.order.length) return null;
  // The drawing and the status line group the same neighbourhood: the answer is kept with it.
  if (!countOnly && hood.grouping && hood.grouping.by === st.groupBy) return hood.grouping.value;
  const order = hood.order, size = order.length, seedSet = new Set(hood.seeds);
  // Each node's place in the nearest-first order; a neighbourhood from pgTake carries it for every node in reach.
  let position = hood.place;
  if (!position) { position = new Int32Array(idx.nodes.length).fill(-1); for (let j = 0; j < size; j++) position[order[j]] = j; }
  // Relation codes numbered once per graph.
  if (!idx.relNumber) {
    const numberOf = new Map(), relNumber = new Int32Array(idx.rel.length);
    for (let k = 0; k < idx.rel.length; k++) { let r = numberOf.get(idx.rel[k]); if (r === undefined) { r = numberOf.size; numberOf.set(idx.rel[k], r); } relNumber[k] = r; }
    idx.relNumber = relNumber;
  }
  const relNumber = idx.relNumber, links = hood.links, linkCount = links.length;
  // Each node's drawn edges as (relation and direction, node at the other end), in one run of numbers per node.
  const runStart = new Int32Array(size + 1);
  for (let e = 0; e < linkCount; e++) { const k = links[e]; runStart[position[idx.src[k]] + 1]++; runStart[position[idx.tgt[k]] + 1]++; }
  let longestRun = 0;
  for (let j = 0; j < size; j++) { longestRun = Math.max(longestRun, runStart[j + 1]); runStart[j + 1] += runStart[j]; }
  const nextSlot = runStart.slice(0, size), edgeKind = new Int32Array(2 * linkCount), edgeOther = new Int32Array(2 * linkCount);
  for (let e = 0; e < linkCount; e++) {
    const k = links[e], a = position[idx.src[k]], b = position[idx.tgt[k]];
    edgeKind[nextSlot[a]] = 2 * relNumber[k]; edgeOther[nextSlot[a]++] = b;
    edgeKind[nextSlot[b]] = 2 * relNumber[k] + 1; edgeOther[nextSlot[b]++] = a;
  }
  const onePicked = st.seedMode !== 'subsystem';
  // Starting colours: node type and class, each node's numbered the first time it is drawn and kept per graph and class
  // file; the picked node apart (in subsystem mode the picked nodes apart from the rest, by type and class).
  const classData = (dash.data('node_classes') || {}).data;
  if (!idx.kindOf || idx.kindOf.classData !== classData) idx.kindOf = { classData, kind: new Int32Array(idx.nodes.length).fill(-1), numberOf: new Map() };
  const kindCache = idx.kindOf, kindOf = kindCache.kind;
  for (let j = 0; j < size; j++) {
    const i = order[j];
    if (kindOf[i] >= 0) continue;
    const row = idx.nodes[i], label = row.type + ' ' + window.pgShapeKey(row);
    let c = kindCache.numberOf.get(label);
    if (c === undefined) { c = kindCache.numberOf.size; kindCache.numberOf.set(label, c); }
    kindOf[i] = c;
  }
  // Picked nodes in subsystem mode are numbered above every kind number (kinds stay below the node count).
  const kinds = idx.nodes.length;
  let colour = new Int32Array(size), colourCount = 0;
  {
    const numberOf = new Map();
    for (let j = 0; j < size; j++) {
      const i = order[j];
      const label = !seedSet.has(i) ? kindOf[i] : onePicked ? -1 - i : kinds + kindOf[i];
      let c = numberOf.get(label);
      if (c === undefined) { c = numberOf.size; numberOf.set(label, c); }
      colour[j] = c;
    }
    colourCount = numberOf.size;
  }
  // A step gives each node a new colour from its old colour and the set of (edge kind, neighbour colour) over its
  // edges, numbered in order of first appearance. The signatures are compared as integer runs: a hash picks the
  // bucket and equal runs share a colour, so the numbering is the same as comparing them written out as text.
  let stepsRun = 0, stable = false;
  const scratch = new Int32Array(longestRun + 1), pool = new Int32Array(size + 2 * linkCount), next = new Int32Array(size);
  const poolStart = new Int32Array(size + 1);
  while (stepsRun < steps) {
    const buckets = new Map();
    let poolEnd = 0, colours = 0;
    for (let j = 0; j < size; j++) {
      const from = runStart[j], span = runStart[j + 1] - from;
      for (let p = 0; p < span; p++) scratch[p] = edgeKind[from + p] * colourCount + colour[edgeOther[from + p]];
      const sorted = scratch.subarray(0, span).sort();
      // The signature: old colour, then the distinct values.
      let length = 1, hash = Math.imul(colour[j] ^ 0x9e3779b9, 0x85ebca6b);
      const at = poolEnd;
      pool[at] = colour[j];
      for (let p = 0; p < span; p++) {
        if (p > 0 && sorted[p] === sorted[p - 1]) continue;
        pool[at + length++] = sorted[p];
        hash = Math.imul(hash ^ sorted[p], 0x01000193) + 0x27d4eb2d | 0;
      }
      hash = (hash ^ length) | 0;
      let found = -1;
      const bucket = buckets.get(hash);
      if (bucket !== undefined) {
        for (const c of bucket) {
          const s = poolStart[c], n = poolStart[c + 1] - s;
          if (n !== length) continue;
          let same = true;
          for (let q = 0; q < length; q++) if (pool[s + q] !== pool[at + q]) { same = false; break; }
          if (same) { found = c; break; }
        }
      }
      if (found < 0) {
        found = colours++;
        poolStart[found] = at; poolEnd = at + length; poolStart[found + 1] = poolEnd;
        if (bucket === undefined) buckets.set(hash, [found]); else bucket.push(found);
      }
      next[j] = found;
    }
    if (colours === colourCount) { stable = true; break; }
    colour.set(next); colourCount = colours; stepsRun++;
  }
  // Each colour is one drawn node while its group is closed, so the number of colours is the number of drawn nodes.
  if (countOnly) return { drawn: colourCount };
  const membersOf = new Map();
  for (let j = 0; j < size; j++) { if (!membersOf.has(colour[j])) membersOf.set(colour[j], []); membersOf.get(colour[j]).push(order[j]); }
  const groupOf = new Map(), groups = new Map();
  for (const [c, members] of membersOf) {
    if (members.length < 2) continue;
    const key = 'group ' + c;
    groups.set(key, { key, members });
    for (const i of members) groupOf.set(i, key);
  }
  const value = { groupOf, groups, stepsRun, stable, drawn: colourCount };
  hood.grouping = { by: st.groupBy, value };
  return value;
};
// Legend picks: the kinds the viewer clicked in the shape legend, as 'type|class' (one class of one node type) or
// 'type|*' (a whole node type, from a row heading). Drawn nodes of a picked kind keep full opacity and the rest of the
// drawing fades; an edge stays clear while either end is picked. Empty, the default, fades nothing. A group of alike
// nodes counts as its members' kind, which all its members share.
window.pgState.legendPick = window.pgState.legendPick || new Set();
window.pgLegendMatch = function (row) {
  const picks = window.pgState.legendPick;
  return !picks.size || picks.has(row.type + '|*') || picks.has(row.type + '|' + window.pgShapeKey(row));
};
window.pgApplyLegendPick = function (made) {
  const on = window.pgState.legendPick.size > 0, match = (d) => window.pgLegendMatch(d.row);
  made.nodeLayer.selectAll('path').style('opacity', (d) => (!on || match(d) ? null : 0.12));
  made.labelLayer.selectAll('text').style('opacity', (d) => (!on || match(d) ? null : 0.15));
  made.linkLayer.selectAll('line').style('opacity', (d) => (!on || match(d.source) || match(d.target) ? null : 0.08));
};
// What a group is called: its class, and for genes and proteins (which share the gene classes) the node type.
window.pgGroupLabel = function (row, long) {
  const lists = [window.pgMetaboliteClassList, window.pgOtherClassList, window.pgReactionClassList, window.pgGeneClassList].filter(Boolean).flat();
  const key = window.pgShapeKey(row), entry = lists.find((c) => c.key === key);
  const typeWord = typeName[row.type];
  const name = (row.type === 'g' || row.type === 'p') && !long ? key : (entry ? entry.label : key);
  return (row.type === 'g' || row.type === 'p') && !name.endsWith(typeWord) ? name + ' (' + typeWord + ')' : name;
};
dash.draw('graph', {
  mount(el) {
    el.replaceChildren();
    const svg = d3.select(el).append('svg').attr('role', 'img').attr('aria-label', 'Network drawing of the chosen node and its neighbours');
    const defs = svg.append('defs');
    Object.entries(window.pgColors.rel).forEach(([code, color]) => {
      defs.append('marker').attr('id', 'pg-arrow-' + code.replace(/[+-]/, (s) => (s === '+' ? 'p' : 'm'))).attr('viewBox', '0 -4 8 8').attr('refX', 8).attr('refY', 0).attr('markerWidth', 6).attr('markerHeight', 6).attr('orient', 'auto')
        .append('path').attr('d', 'M0,-4L8,0L0,4').style('fill', color);
    });
    const root = svg.append('g');
    const hullLayer = root.append('g'), linkLayer = root.append('g').attr('class', 'pg-links'), nodeLayer = root.append('g').attr('class', 'pg-nodes'), labelLayer = root.append('g').attr('class', 'pg-labels');
    // moved.by: the viewer has panned or zoomed this layout, so it is no longer fitted to the box.
    const moved = { by: false };
    const zoom = d3.zoom().scaleExtent([0.02, 6]).on('zoom', (ev) => { root.attr('transform', ev.transform); if (ev.sourceEvent) moved.by = true; });
    svg.call(zoom);
    const tip = document.createElement('div'); tip.className = 'pg-tip'; tip.hidden = true; el.appendChild(tip);
    // A message over the drawing: the go-ahead for a very large neighbourhood, and progress while its layout is worked out.
    const note = document.createElement('div'); note.className = 'pg-graph-note'; note.hidden = true; el.appendChild(note);
    return { svg, root, hullLayer, linkLayer, nodeLayer, labelLayer, zoom, moved, tip, note, key: null, sim: null, job: null };
  },
  update(el, made) {
    const idx = window.pgIndex(), st = window.pgState;
    const n = dash.data('nodes'), e = dash.data('edges');
    el.classList.toggle('dash-skeleton', n.status === 'loading' || e.status === 'loading');
    const width = el.clientWidth || 600, height = window.pgGraphHeight(width);
    made.svg.attr('width', width).attr('height', height);
    if (!idx) {
      if (made.job) made.job.cancelled = true;
      made.job = null; made.key = null; made.note.hidden = true; made.root.style('display', null);
      window.pgCanvasGraph.hide(made);
      made.hullLayer.selectAll('*').remove(); made.linkLayer.selectAll('*').remove(); made.nodeLayer.selectAll('*').remove(); made.labelLayer.selectAll('*').remove();
      return;
    }
    window.pgGraphEl = el;
    window.pgTime('Graph files loaded and indexed');
    const groupingKey = window.pgGroupingKey(st), openGroups = window.pgOpenGroups(st);
    // Every change of view reaches this drawing, so the back and forward history (ui.js) is noted here.
    if (window.pgHistoryNote) window.pgHistoryNote();
    const key = groupingKey + ' open ' + Array.from(openGroups).sort().join(',') + (st.outlineComps ? ' outlined' + (st.splitView ? ' split' : '') + (st.cellView ? ' cell' : '') : '') + ' focus ' + window.pgFocusKey(st);
    made.labelLayer.style('display', st.labels ? null : 'none');
    window.pgApplyColour(made.nodeLayer.selectAll('path'));
    window.pgApplyLegendPick(made);
    window.pgCanvasGraph.refresh(made, width, height);
    // Same drawing: only the label filters (labels.js) can have changed which nodes carry a name.
    if (key === made.key) { if (made.relabel) made.relabel(); return; }
    // Only a group was opened or closed: the layout continues from where the nodes were.
    const sameNeighbourhood = made.groupingKey === groupingKey;
    made.key = key; made.groupingKey = groupingKey;
    if (made.sim) made.sim.stop();
    if (made.job) made.job.cancelled = true;
    made.job = null; made.note.hidden = true; made.root.style('display', null);
    window.pgCanvasGraph.pause(made);
    const hood = window.pgNeighbourhood(idx, st);
    window.pgLastHood = hood;
    window.pgTime('Nodes and edges picked', pgFmt(hood.order.length) + ' nodes');
    const seedSet = new Set(hood.seeds);
    const grouping = window.pgGrouping(idx, st, hood);
    let nodeData, linkData;
    if (!grouping) {
      nodeData = hood.order.map((i) => ({ i, row: idx.nodes[i], hop: hood.hopOf.get(i), seed: seedSet.has(i) }));
      const pos = new Map(nodeData.map((d) => [d.i, d]));
      linkData = hood.links.map((k) => ({ k, source: pos.get(idx.src[k]), target: pos.get(idx.tgt[k]), rel: idx.rel[k] }));
    } else {
      // A closed group is drawn as one node; its edges are merged per (drawn end, drawn end, relation), with the count.
      const drawnAs = (i) => { const g = grouping.groupOf.get(i); return g && !openGroups.has(g) ? g : i; };
      const datumOf = new Map();
      nodeData = [];
      for (const i of hood.order) {
        const at = drawnAs(i);
        if (at === i) {
          const d = { i, row: idx.nodes[i], hop: hood.hopOf.get(i), seed: seedSet.has(i), openedFrom: grouping.groupOf.get(i) || null };
          datumOf.set(i, d); nodeData.push(d);
          continue;
        }
        let d = datumOf.get(at);
        if (!d) { d = { i: at, group: at, members: [], memberRows: [], row: null, hop: Infinity, seed: true, count: 0, inside: 0 }; datumOf.set(at, d); nodeData.push(d); }
        d.members.push(i); d.memberRows.push(idx.nodes[i]); d.count++;
        d.hop = Math.min(d.hop, hood.hopOf.get(i)); d.seed = d.seed && seedSet.has(i);
      }
      // The member of highest degree stands for the group in shape and colour by type (all members share both).
      for (const d of nodeData) if (d.group) d.row = d.memberRows.reduce((best, row) => ((+row.degree) > (+best.degree) ? row : best));
      const linkOf = new Map();
      linkData = [];
      for (const k of hood.links) {
        const a = drawnAs(idx.src[k]), b = drawnAs(idx.tgt[k]);
        if (a === b && datumOf.get(a).group) { datumOf.get(a).inside++; continue; }
        const linkKey = a + '>' + b + ' ' + idx.rel[k];
        let l = linkOf.get(linkKey);
        if (!l) { l = { k: linkKey, source: datumOf.get(a), target: datumOf.get(b), rel: idx.rel[k], count: 0 }; linkOf.set(linkKey, l); linkData.push(l); }
        l.count++;
      }
      if (sameNeighbourhood && made.lastNodes) {
        const before = new Map(made.lastNodes.map((d) => [d.i, d]));
        nodeData.forEach((d, j) => {
          const old = before.get(d.i), from = !old && d.openedFrom ? before.get(d.openedFrom) : null, at = old || from;
          if (at && at.x !== undefined) { d.x = at.x + (from ? ((j % 7) - 3) * 5 : 0); d.y = at.y + (from ? ((j % 5) - 2) * 5 : 0); }
        });
      }
    }
    // Compartment buttons above the drawing: count each compartment's nodes in this view (a group counts its members),
    // then, with compartments picked, keep only their nodes (the union) and the edges between them.
    const compCounts = new Map();
    for (const d of nodeData) { const c = window.pgFocusOf(d); compCounts.set(c, (compCounts.get(c) || 0) + (d.group ? d.count : 1)); }
    // With "All nodes" picked the buttons pick from the whole graph, so they carry the whole graph's counts (all-nodes.js).
    window.pgCompCounts = window.pgIsAllNodes && window.pgIsAllNodes(st) ? window.pgAllNodesCounts(idx, st) : { counts: compCounts, total: hood.order.length };
    const focus = window.pgFocusSet(st, compCounts);
    if (focus) {
      const keep = new Set(nodeData.filter((d) => focus.has(window.pgFocusOf(d))));
      nodeData = nodeData.filter((d) => keep.has(d));
      linkData = linkData.filter((l) => keep.has(l.source) && keep.has(l.target));
    }
    dash.draw('comp-picker');
    // More than pgStaticAbove drawn nodes (a closed group is one), whether from a high limit or no limit: no
    // animation, and the drawing first says how much there is to draw and waits for a go-ahead for this neighbourhood.
    // The opening view's layout, kept from an earlier visit in this browser (layout-cache.js): no go-ahead and no layout run.
    // The opening view is drawn without a go-ahead, however large; while the layout saved for everyone is still being
    // read, the drawing waits for it (at most 10 seconds) rather than working one out.
    const cache = window.pgLayoutCache;
    window.pgGraphMade = made; made.layoutWaiting = false; made.layoutKey = null; made.layoutFromCache = false;
    if (cache) cache.clearBar();
    const cacheKey = cache && cache.isStart() ? cache.keyFor(key, nodeData, linkData, idx) : null;
    if (cacheKey && cache.waiting(cacheKey)) {
      made.hullLayer.selectAll('*').remove(); made.linkLayer.selectAll('*').remove(); made.nodeLayer.selectAll('*').remove(); made.labelLayer.selectAll('*').remove();
      window.pgCanvasGraph.hide(made);
      const wait = document.createElement('p'); wait.textContent = 'Loading the saved layout…';
      made.note.replaceChildren(wait); made.note.hidden = false;
      made.layoutWaiting = true; made.key = null;
      return;
    }
    const cached = cacheKey ? cache.lookup(cacheKey) : null;
    made.layoutKey = cacheKey;
    const big = nodeData.length > window.pgStaticAbove;
    // A kept layout is only loaded: with none matching, even the opening view waits for the go-ahead.
    if (big && st.drawApproved !== groupingKey && !cached) {
      made.hullLayer.selectAll('*').remove(); made.linkLayer.selectAll('*').remove(); made.nodeLayer.selectAll('*').remove(); made.labelLayer.selectAll('*').remove();
      made.lastNodes = null; made.groupingKey = null; made.relabel = null; window.pgExportState = null;
      if (window.pgLabelPanelRedraw) window.pgLabelPanelRedraw();
      const say = document.createElement('p');
      say.textContent = `${pgFmt(nodeData.length)} nodes and ${pgFmt(linkData.length)} edges to draw. The layout is worked out once, without animation, which can take a while.` + (grouping ? '' : ' "Group alike nodes" draws fewer.');
      const go = document.createElement('button'); go.type = 'button'; go.textContent = `Draw ${pgFmt(nodeData.length)} nodes`;
      go.addEventListener('click', () => { window.pgState.drawApproved = groupingKey; made.key = null; dash.draw('graph'); dash.draw('graph-status'); });
      made.note.replaceChildren(say, go); made.note.hidden = false;
      return;
    }
    // A large drawing is painted on a canvas (canvas.js), which does not hold the page up the way thousands of SVG
    // elements do. The SVG layers below are then given nothing to draw; the layout forces still get the full lists.
    // What the drawing holds, for a reader who cannot see it (the picture itself says nothing).
    made.svg.attr('aria-label', `Network drawing of ${pgFmt(nodeData.length)} nodes and ${pgFmt(linkData.length)} edges: ${st.seedMode === 'node' && idx.byId.has(st.seedId) ? idx.nodes[idx.byId.get(st.seedId)].name + ' and its neighbours' : window.pgSubsystemWhat(st.subsystem)}. The tables below say what is in it.`);
    const allNodes = nodeData, allLinks = linkData;
    const fromCache = !!cached && cache.apply(allNodes, cached, width, height);
    made.layoutFromCache = fromCache;
    window.pgTime('Layout looked up', fromCache ? { browser: 'used the copy kept in this browser', default: 'used the layout saved with your default view', shared: 'used the layout saved for everyone' }[cache.lastSource] || 'used a kept layout'
      : cacheKey ? 'no kept layout matched, so it is worked out now' : 'not the opening view');
    const useCanvas = allNodes.length > window.pgCanvasAbove.nodes || allLinks.length > window.pgCanvasAbove.links;
    if (useCanvas) { nodeData = []; linkData = []; }
    made.usesCanvas = useCanvas;
    made.lastNodes = allNodes;
    if (window.pgShowNodeCards) window.pgShowNodeCards();
    // What "Save as default view" keeps of this drawing (layout-cache.js).
    made.lastLinks = allLinks; made.drawKey = key; made.lastWidth = width; made.lastHeight = height;
    // Compartment outlines: each compartment's nodes are pulled to a point of their own and outlined under the edges
    // (canvas.js paints them in a large drawing). Nodes outside every compartment keep only a faint pull to the middle.
    const outlined = !!st.outlineComps, outlineMargin = 16;
    const cell = outlined && st.splitView ? window.pgSplitLayout(allNodes, width, height, !!st.cellView) : outlined && st.cellView ? window.pgCellLayout(allNodes, width, height) : null;
    const anchors = cell ? cell.anchors : outlined ? window.pgCompAnchors(allNodes, width, height) : new Map();
    // Transport reactions are held on the boundary between their compartments in the compartment layouts.
    const boundary = cell ? window.pgBoundaryTargets(allNodes, cell, anchors) : new Map();
    if (cell) cell.boundary = boundary;
    // Pins the membrane clamp left from an earlier drawing are let go; this drawing's clamp sets its own.
    for (const d of allNodes) if (d.membraneFx !== undefined) { if (d.fx === d.membraneFx) { d.fx = null; d.fy = null; } d.membraneFx = undefined; }
    const membraneClamp = cell ? window.pgMembraneClamp(cell, boundary, () => made.sim) : null;
    const anchorOf = (d) => { const b = boundary.get(d); if (b) return b.ring ? null : b; return anchors.get(window.pgCompOf(d) || (cell && cell.regions ? '' : null)) || null; };
    const pull = (d) => { const b = boundary.get(d); if (b) return b.ring ? 0 : 0.5; return cell && cell.radius && window.pgCompOf(d) === 'e' ? 0 : anchorOf(d) ? window.pgCompPull : outlined ? 0.015 : 0.04; };
    // With outlines, a node in no compartment that is not a transport reaction (proteins above all) floats free, held
    // only by its edges and a faint pull to the middle, and wears a dotted ring; canvas.js reads the same flag.
    // A membrane protein keeps the ring when no layout gives it a membrane to sit on (outlines alone).
    for (const d of allNodes) d.noComp = outlined && !window.pgCompOf(d) && !(window.pgTransportComps(d) && (cell || !d.membrane));
    // The key under the drawing lists the compartments drawn here.
    window.pgDrawnComps = outlined ? Array.from(new Set(allNodes.map(window.pgCompOf).filter(Boolean))) : [];
    dash.draw('comp-legend');
    made.hullLayer.selectAll('*').remove();
    const drawOutlines = () => {
      if (!outlined || useCanvas) return;
      const shapes = window.pgCompOutlines(allNodes, outlineMargin, cell);
      made.hullLayer.selectAll('path').data(shapes, (o) => o.comp).join('path').attr('class', 'pg-hull').attr('d', (o) => 'M' + o.polygon.join('L') + 'Z')
        .style('fill', (o) => o.colour).style('stroke', (o) => o.colour);
      made.hullLayer.selectAll('text').data(shapes, (o) => o.comp).join('text').attr('class', 'pg-hull-label').style('fill', (o) => o.colour)
        .attr('x', (o) => o.top[0]).attr('y', (o) => o.top[1] - 6).attr('text-anchor', 'middle').text((o) => o.name);
    };
    // Compartments set apart can reach past the box: until the viewer pans or zooms, the drawing is fitted to the box
    // as it settles (never enlarged).
    const fitOutlined = () => {
      if (!outlined || useCanvas || made.moved.by || !allNodes.length) return;
      const pad = outlineMargin + 24, [x0, x1] = d3.extent(allNodes, (d) => d.x), [y0, y1] = d3.extent(allNodes, (d) => d.y);
      if (!Number.isFinite(x0) || !Number.isFinite(y0)) return;
      const k = Math.max(0.02, Math.min(1, width / (x1 - x0 + 2 * pad), height / (y1 - y0 + 2 * pad)));
      made.svg.call(made.zoom.transform, d3.zoomIdentity.translate(width / 2 - k * (x0 + x1) / 2, height / 2 - k * (y0 + y1) / 2).scale(k));
    };
    const colors = window.pgColors;
    const size = (d) => (d.group ? Math.min(24, 6 + 2.4 * Math.sqrt(d.count)) : d.seed ? 9 : 5 + Math.min(4, Math.log10(1 + (+d.row.degree))));
    const markerId = (code) => 'pg-arrow-' + String(code).replace(/[^A-Za-z0-9]/g, (s) => (s === '+' ? 'p' : s === '-' ? 'm' : '_'));
    // A relation first seen in this release gets its arrowhead here.
    const defs = made.svg.select('defs');
    for (const code of new Set(linkData.map((d) => d.rel))) {
      if (!defs.select('#' + markerId(code)).empty()) continue;
      defs.append('marker').attr('id', markerId(code)).attr('viewBox', '0 -4 8 8').attr('refX', 8).attr('refY', 0).attr('markerWidth', 6).attr('markerHeight', 6).attr('orient', 'auto')
        .append('path').attr('d', 'M0,-4L8,0L0,4').style('fill', colors.rel[code]);
    }

    const links = made.linkLayer.selectAll('line').data(linkData, (d) => d.k).join('line')
      .style('stroke', (d) => colors.rel[d.rel]).style('stroke-opacity', 0.75).attr('stroke-width', (d) => (d.rel === 'S' || d.rel === 'P' ? 1 : 1.4) + (d.count > 1 ? 0.8 * Math.log2(d.count) : 0))
      .attr('stroke-dasharray', (d) => (d.rel === 'T-' ? '4 3' : null)).attr('marker-end', (d) => `url(#${markerId(d.rel)})`);
    // A merged edge between groups names its relation and how many edges it stands for.
    links.selectAll('title').data((d) => (d.count > 1 ? [d] : [])).join('title').text((d) => `${window.pgRelLabel(d.rel)}: ${pgFmt(d.count)} edges`);
    const shape = (d) => window.pgShapePath[window.pgShapeKey(d.row)](size(d));
    const tip = made.tip;
    const groupTip = (d) => {
      const names = d.memberRows.slice().sort((a, b) => (+b.degree) - (+a.degree)).map((row) => row.name + (row.type === 'm' && row.comp ? ' [' + window.pgCompLabel(row.comp) + ']' : ''));
      const lines = [window.pgGroupLabel(d.row, true) + ': the same class, and the same kinds of edges to the same groups of neighbours',
        names.slice(0, 12).join(', ') + (names.length > 12 ? `, and ${pgFmt(names.length - 12)} more` : '')];
      if (d.inside) lines.push(`${pgFmt(d.inside)} edge${d.inside > 1 ? 's' : ''} between members, not drawn`);
      lines.push(d.seed ? 'picked (members of the chosen subsystem or group)' : 'nearest member at hop ' + d.hop);
      lines.push('Click to show the members one by one');
      return [d.count + ' × ' + window.pgGroupLabel(d.row, true), lines];
    };
    const showTip = (ev, d) => {
      if (d.group) {
        const [title, groupLines] = groupTip(d), b = document.createElement('b'); b.textContent = title;
        tip.replaceChildren(b, ...groupLines.map((t) => { const s = document.createElement('span'); s.textContent = t; return s; }));
        tip.hidden = false;
        const box = el.getBoundingClientRect();
        let x = ev.clientX - box.left + 12, y = ev.clientY - box.top + 12;
        if (x + 280 > box.width) x = Math.max(4, x - 300);
        if (y + 160 > box.height) y = Math.max(4, y - 170);
        tip.style.left = x + 'px'; tip.style.top = y + 'px';
        return;
      }
      const row = d.row, lines = [typeName[row.type] + (row.comp ? ' · ' + window.pgCompLabel(row.comp) : ''), row.id];
      if (row.description) lines.unshift(row.description);
      lines.push('class: ' + window.pgShapeKey(row));
      if (outlined && row.type === 'g') lines.push(window.pgMitoGene(row) ? 'drawn in the mitochondrion: encoded in mitochondrial DNA' : 'drawn in the nucleus: encoded in nuclear DNA');
      if (d.noComp) lines.push('no compartment in the graph: drawn free (dotted ring)');
      if (outlined && d.membrane && !d.noComp) lines.push('drawn on ' + window.pgMembraneName(d.membrane) + (d.membraneInfo ? ': ' + window.pgMembraneWhy(d.membraneInfo) : ': every member placed there') + ' (no compartment in the graph)');
      if (row.type === 'g' && row.brain_tpm !== '') lines.push('brain TPM ' + d3.format(',.3~f')(+row.brain_tpm));
      if (row.type === 'p' && row.uniprot) lines.push('UniProt ' + row.uniprot);
      if (row.subsystem) lines.push(row.subsystem);
      if (row.type === 'g') lines.push(row.brain === '1' ? 'brain-expressed' : row.brain === '0' ? 'not brain-expressed' : 'brain expression unknown');
      lines.push('degree ' + row.degree + (d.seed ? ' · picked' : ' · hop ' + d.hop));
      // The node's edges in this drawing, by relation and direction (out of the node →, into it ←).
      const drawnOut = new Map(), drawnIn = new Map();
      for (const l of linkData) {
        if (l.source === d) drawnOut.set(l.rel, (drawnOut.get(l.rel) || 0) + (l.count || 1));
        else if (l.target === d) drawnIn.set(l.rel, (drawnIn.get(l.rel) || 0) + (l.count || 1));
      }
      const edgeText = [...Array.from(drawnOut, ([r, c]) => `→ ${window.pgRelLabel(r)} ${pgFmt(c)}`), ...Array.from(drawnIn, ([r, c]) => `← ${window.pgRelLabel(r)} ${pgFmt(c)}`)];
      lines.push(edgeText.length ? 'edges drawn here: ' + edgeText.join(', ') : 'no edge drawn here');
      const b = document.createElement('b'); b.textContent = row.name;
      tip.replaceChildren(b, ...lines.map((t) => { const s = document.createElement('span'); s.textContent = t; return s; }));
      tip.hidden = false;
      const box = el.getBoundingClientRect();
      let x = ev.clientX - box.left + 12, y = ev.clientY - box.top + 12;
      if (x + 280 > box.width) x = Math.max(4, x - 300);
      if (y + 120 > box.height) y = Math.max(4, y - 130);
      tip.style.left = x + 'px'; tip.style.top = y + 'px';
    };
    // Pointing at a node keeps it, its drawn edges and the nodes at their other ends clear and fades the rest (CSS on
    // the pg-hovering and pg-near classes), so one node's connections can be read in a crowded drawing.
    // A path picked from the list under the path search (path.js) stays brought forward the same way until another
    // is picked or the view changes; pointing at a node shows that node's edges for as long as the pointer stays.
    if (made.pathShown) { const drawnIds = new Set(allNodes.filter((n) => !n.group).map((n) => n.i)); if (!made.pathShown.every((v) => drawnIds.has(v))) made.pathShown = null; }
    const showPath = (seq) => {
      made.svg.classed('pg-hovering', !!seq);
      if (!seq) return;
      const at = new Map(seq.map((v, h) => [v, h]));
      const onPath = (n) => !n.group && at.has(n.i);
      made.linkLayer.selectAll('line').classed('pg-near', (l) => onPath(l.source) && onPath(l.target) && Math.abs(at.get(l.source.i) - at.get(l.target.i)) === 1);
      made.nodeLayer.selectAll('path').classed('pg-near', onPath);
      made.labelLayer.selectAll('text').classed('pg-near', onPath);
    };
    window.pgShowPath = (seq) => { made.pathShown = seq || null; showMarked(); return true; };
    // Nodes matching "Find in the drawing" (find.js) are brought forward the same way, a closed group when any of its
    // members matches; a shown path takes precedence over them.
    made.findShown = window.pgFoundIn ? window.pgFoundIn(allNodes) : null;
    const showFound = (found) => {
      made.svg.classed('pg-hovering', true);
      made.linkLayer.selectAll('line').classed('pg-near', false);
      made.nodeLayer.selectAll('path').classed('pg-near', (n) => found.has(n));
      made.labelLayer.selectAll('text').classed('pg-near', (n) => found.has(n));
    };
    // The canvas drawing (canvas.js) is told the same thing as a mark: the nodes to keep clear and which edges.
    const markOf = () => {
      if (made.pathShown) {
        const at = new Map(made.pathShown.map((v, h) => [v, h]));
        const onPath = (n) => !n.group && at.has(n.i);
        return { nodes: new Set(allNodes.filter(onPath)), link: (l) => onPath(l.source) && onPath(l.target) && Math.abs(at.get(l.source.i) - at.get(l.target.i)) === 1 };
      }
      if (made.findShown) return { nodes: made.findShown, link: () => false };
      // A picked paper (papers.js) marks its own edges and their ends inside the drawing.
      return window.pgPaperMark ? window.pgPaperMark(allNodes) : null;
    };
    const showMarked = () => {
      if (made.usesCanvas) { window.pgCanvasGraph.mark(made, markOf()); return; }
      if (made.pathShown) { showPath(made.pathShown); return; }
      if (made.findShown) { showFound(made.findShown); return; }
      const paper = window.pgPaperMark ? window.pgPaperMark(allNodes) : null;
      if (paper) {
        made.svg.classed('pg-hovering', true);
        made.linkLayer.selectAll('line').classed('pg-near', paper.link);
        made.nodeLayer.selectAll('path').classed('pg-near', (n) => paper.nodes.has(n));
        made.labelLayer.selectAll('text').classed('pg-near', (n) => paper.nodes.has(n));
        return;
      }
      made.svg.classed('pg-hovering', false);
    };
    made.markOf = markOf;
    window.pgShowFound = (found) => { made.findShown = found || null; showMarked(); return true; };
    const showNear = (d) => {
      if (!d) { showMarked(); return; }
      made.svg.classed('pg-hovering', true);
      const near = new Set([d]);
      made.linkLayer.selectAll('line').classed('pg-near', (l) => {
        const on = l.source === d || l.target === d;
        if (on) { near.add(l.source); near.add(l.target); }
        return on;
      });
      made.nodeLayer.selectAll('path').classed('pg-near', (n) => near.has(n));
      made.labelLayer.selectAll('text').classed('pg-near', (n) => near.has(n));
    };
    const nodes = made.nodeLayer.selectAll('path').data(nodeData, (d) => d.i).join('path')
      .attr('d', shape).style('fill-rule', 'evenodd')
      .style('stroke', (d) => (d.seed || d.group ? 'var(--color-fg)' : 'var(--color-bg)')).attr('stroke-width', (d) => (d.group ? (d.seed ? 2 : 1.2) : d.seed ? 2.5 : 1))
      .attr('stroke-dasharray', (d) => (d.group ? '3 2' : null))
      .style('cursor', 'pointer')
      .on('pointermove', showTip).on('pointerenter', (ev, d) => showNear(d)).on('pointerleave', () => { tip.hidden = true; showNear(null); })
      .on('click', (ev, d) => {
        tip.hidden = true; showNear(null);
        if (d.group) { window.pgOpenGroups(window.pgState).add(d.group); dash.draw('graph'); dash.draw('graph-status'); return; }
        (window.pgNodeClicked || window.pgSelectNode)(d.row.id);
      });
    window.pgApplyColour(nodes);
    // The dotted ring round each node in no compartment (outlines only).
    const rings = made.nodeLayer.selectAll('circle.pg-free').data(nodeData.filter((d) => d.noComp), (d) => d.i).join('circle')
      .attr('class', 'pg-free').attr('r', (d) => size(d) + 4);
    const labelAll = allNodes.length <= 60;
    // A metabolite drawn here in more than one compartment gets its compartment code after its name, as in glycine (c)
    // and glycine (x); the name is shortened before the code is.
    const copies = new Map();
    for (const d of allNodes) if (!d.group && d.row.type === 'm') copies.set(d.row.name, (copies.get(d.row.name) || 0) + 1);
    const labelText = (d) => {
      if (d.group) { const text = d.count + ' × ' + window.pgGroupLabel(d.row, false); return text.length > 36 ? text.slice(0, 35) + '…' : text; }
      // A node file without a name column would leave every label undefined and throw here, so the id stands in.
      const shown = String(d.row.name == null ? (d.row.id || '') : d.row.name);
      const tag = d.row.type === 'm' && d.row.comp && copies.get(d.row.name) > 1 ? ' (' + d.row.comp + ')' : '', most = 28 - tag.length;
      return (shown.length > most ? shown.slice(0, most - 1) + '…' : shown) + tag;
    };
    // Which drawn nodes carry a name: every node up to 60, else the picked node, groups and the best-connected direct
    // neighbours; the label filters (labels.js) narrow or widen this.
    const autoLabel = (d) => labelAll || d.seed || d.group || (d.hop <= 1 && (+d.row.degree) > 20);
    const makeLabelPick = () => (window.pgLabelPicker ? window.pgLabelPicker(allNodes, autoLabel) : autoLabel);
    let labelPick = makeLabelPick(), labels = null;
    const joinLabels = () => {
      labels = made.labelLayer.selectAll('text').data(nodeData.filter(labelPick), (d) => d.i).join('text')
        .attr('class', 'pg-label').attr('dy', (d) => (d.group ? -(size(d) + 4) : -10)).attr('text-anchor', 'middle').text(labelText);
    };
    joinLabels();
    showMarked();

    window.pgApplyLegendPick(made);
    const drag = d3.drag()
      .on('start', (ev, d) => { if (!ev.active) made.sim.alphaTarget(0.2).restart(); d.fx = d.x; d.fy = d.y; })
      .on('drag', (ev, d) => { d.fx = ev.x; d.fy = ev.y; })
      .on('end', (ev, d) => { if (!ev.active) made.sim.alphaTarget(0); d.fx = null; d.fy = null; });
    // A drawing laid out without animation stays put: a drag would restart the layout for every node.
    if (big) nodes.on('.drag', null); else nodes.call(drag);

    const edgeEnd = (d) => {
      const dx = d.target.x - d.source.x, dy = d.target.y - d.source.y, len = Math.hypot(dx, dy) || 1, r = size(d.target) + 2;
      return [d.target.x - (dx / len) * r, d.target.y - (dy / len) * r];
    };
    const ticked = () => {
      links.attr('x1', (d) => d.source.x).attr('y1', (d) => d.source.y).attr('x2', (d) => edgeEnd(d)[0]).attr('y2', (d) => edgeEnd(d)[1]);
      nodes.attr('transform', (d) => `translate(${d.x},${d.y})`);
      rings.attr('cx', (d) => d.x).attr('cy', (d) => d.y);
      labels.attr('x', (d) => d.x).attr('y', (d) => d.y);
      drawOutlines();
      if ((tickCount++ % 5) === 0) cullLabels();
      if ((tickCount % 10) === 1) fitOutlined();
    };
    // Hide labels that would overlap one already placed; the picked node first, then by degree.
    let tickCount = 0;
    const labelWidth = new Map();
    const cullLabels = () => {
      // With 'Let labels overlap' (labels.js) none is hidden for crowding.
      const placed = [], overlap = !!(window.pgState.labelFilter && window.pgState.labelFilter.overlap);
      const ordered = labels.nodes().map((node) => ({ node, d: d3.select(node).datum() }))
        .sort((a, b) => (b.d.seed - a.d.seed) || ((b.d.count || 0) - (a.d.count || 0)) || ((+b.d.row.degree) - (+a.d.row.degree)));
      for (const { node, d } of ordered) {
        if (!labelWidth.has(d.i) || !labelWidth.get(d.i)) labelWidth.set(d.i, node.getComputedTextLength ? node.getComputedTextLength() : 0);
        const w = (labelWidth.get(d.i) || node.textContent.length * 6.2) + 4, lift = d.group ? size(d) - 6 : 0;
        const box = { x0: d.x - w / 2, x1: d.x + w / 2, y0: d.y - 24 - lift, y1: d.y - 8 - lift };
        const clash = !overlap && placed.some((p) => box.x0 < p.x1 && box.x1 > p.x0 && box.y0 < p.y1 && box.y1 > p.y0);
        node.setAttribute('visibility', clash ? 'hidden' : 'visible');
        if (!clash) placed.push(box);
      }
    };
    made.sim = d3.forceSimulation(allNodes)
      .force('link', d3.forceLink(allLinks).distance((d) => (d.rel === 'S' || d.rel === 'P' || d.rel === 'C' ? 40 : 70) + (d.source.group || d.target.group ? size(d.source) + size(d.target) : 0)).strength(0.4))
      .force('charge', d3.forceManyBody().strength(allNodes.length > 200 ? -60 : -140))
      // A very large layout goes without the collision force: it was close to half of each step's time there.
      .force('collide', big ? null : d3.forceCollide().radius((d) => size(d) + 3))
      .force('x', d3.forceX((d) => (anchorOf(d) || { x: width / 2 }).x).strength(pull)).force('y', d3.forceY((d) => (anchorOf(d) || { y: height / 2 }).y).strength(pull))
      .force('outside', cell && cell.radius ? d3.forceRadial(cell.outer, cell.cx, cell.cy).strength((d) => (window.pgCompOf(d) === 'e' ? 0.2 : 0)) : null)
      .force('on-membrane', cell && cell.radius ? d3.forceRadial(cell.radius, cell.cx, cell.cy).strength((d) => (boundary.get(d) && boundary.get(d).ring ? 0.6 : 0)) : null)
      .force('membrane', cell ? (cell.regions ? window.pgRegionForce(cell) : window.pgMembraneForce(cell)) : null)
      // Last, so it sees every other force's push: receptors pinned exactly on their membrane.
      .force('membrane-clamp', membraneClamp)
      .on('tick', ticked).on('end', () => { cullLabels(); fitOutlined(); });
    // The label filters changed (labels.js): the same drawing, with names on other nodes.
    made.relabel = () => {
      labelPick = makeLabelPick();
      if (useCanvas) { window.pgCanvasGraph.relabel(made, labelPick); return; }
      joinLabels();
      showMarked();
      labels.attr('x', (d) => d.x).attr('y', (d) => d.y);
      cullLabels(); window.pgApplyLegendPick(made);
    };
    // What the SVG download writes (labels.js): this drawing's nodes, edges and outlines, and its rule for names.
    window.pgExportState = { nodes: allNodes, links: allLinks, size, labelText, autoLabel, outlines: outlined ? () => window.pgCompOutlines(allNodes, outlineMargin, cell) : null };
    if (window.pgLabelPanelRedraw) window.pgLabelPanelRedraw();
    const reduce = !window.matchMedia('(prefers-reduced-motion: no-preference)').matches;
    if (sameNeighbourhood && grouping) made.sim.alpha(0.5);
    if (!(sameNeighbourhood && grouping)) { made.svg.call(made.zoom.transform, d3.zoomIdentity); made.moved.by = false; }
    if (fromCache) {
      // Laid out already: the nodes stay where they were kept (a drag still moves them), receptors put on their membrane.
      if (membraneClamp) membraneClamp.snap();
      made.sim.alpha(0);
      if (!useCanvas) { made.sim.stop(); ticked(); cullLabels(); fitOutlined(); }
      cache.offer(made, allNodes, cacheKey, width, height);
    } else if (cacheKey) cache.watch(made, allNodes, cacheKey, width, height);
    if (reduce && !useCanvas && !fromCache) { made.sim.stop(); for (let t = 0; t < 300; t++) made.sim.tick(); ticked(); cullLabels(); fitOutlined(); }
    if (useCanvas) {
      // The canvas runs the layout itself, a step or two a frame, and paints in slices (canvas.js). Above pgStaticAbove
      // nodes, or for a viewer who asked for less motion, the layout is worked out first, with a progress line: fewer
      // rounds for more nodes, cooling over exactly those rounds.
      made.sim.stop();
      const rounds = big ? Math.max(60, Math.min(300, Math.round(300 * window.pgStaticAbove / allNodes.length))) : 300;
      if (big) made.sim.alphaDecay(1 - Math.pow(made.sim.alphaMin(), 1 / rounds));
      window.pgCanvasGraph.show(el, made, {
        sim: made.sim, nodes: allNodes, links: allLinks, width, height, size, labelText, labelAll: allNodes.length <= 60, labelPick, showTip,
        onClick: (ev, d) => {
          tip.hidden = true;
          if (d.group) { window.pgOpenGroups(window.pgState).add(d.group); dash.draw('graph'); dash.draw('graph-status'); return; }
          (window.pgNodeClicked || window.pgSelectNode)(d.row.id);
        },
        fixed: big || reduce || fromCache, rounds: fromCache ? 1 : rounds, keepView: !!(sameNeighbourhood && grouping),
        outlines: outlined ? (nodes) => window.pgCompOutlines(nodes, outlineMargin, cell) : null,
        marked: markOf(),
      });
    } else window.pgCanvasGraph.hide(made);
  },
  unmount(el, made) { if (made && made.sim) made.sim.stop(); if (made) window.pgCanvasGraph.hide(made); },
});

// Key to the compartment colours: the compartments in the drawing, in a fixed order.
dash.draw('comp-legend', (el) => {
  el.replaceChildren();
  const st = window.pgState, drawn = new Set(window.pgDrawnComps || []);
  if (!st.outlineComps || !drawn.size) return;
  const order = window.pgCompOrder.filter((c) => drawn.has(c)).concat(Array.from(drawn).filter((c) => !window.pgCompOrder.includes(c)).sort());
  el.append('Compartments:');
  for (const c of order) {
    const item = document.createElement('span'), dot = document.createElement('i'), colour = window.pgCompColour(c);
    dot.className = 'pg-comp-swatch'; dot.style.background = colour; dot.style.borderColor = colour;
    item.append(dot, window.pgCompLabel(c) || c);
    if (!window.pgCompNames[c]) item.title = `The node file writes this compartment as "${c}" and the page has no name for it.`;
    el.appendChild(item);
  }
  if (st.splitView && st.cellView) el.append('Circle: plasma membrane, with one box per compartment inside it');
  else if (st.splitView) el.append('Boxes: one region per compartment');
  else if (st.cellView) el.append('Circle: plasma membrane');
  if (st.splitView || st.cellView) el.append('Membrane proteins sit on their membrane: from the transport reactions they catalyse, else pores and G proteins on the plasma membrane, else receptors and gated channels by class');
});

dash.draw('graph-status', (el) => {
  const idx = window.pgIndex(), st = window.pgState;
  const n = dash.data('nodes'), e = dash.data('edges');
  if (n.status === 'error' || e.status === 'error') { el.textContent = 'The graph files could not load.'; return; }
  if (!idx) { el.textContent = 'Loading the graph files (about 11 MB)…'; return; }
  const hood = window.pgNeighbourhood(idx, st);
  if (!hood.seeds.length) { el.textContent = (window.pgEntityEmpty && window.pgEntityEmpty()) || 'Pick a node or a subsystem to start.'; return; }
  const what = st.seedMode === 'subsystem' ? `the ${pgFmt(hood.seeds.length)} ${window.pgSubsystemWhat(st.subsystem)}` : idx.nodes[hood.seeds[0]].name;
  const grouping = window.pgGrouping(idx, st, hood), open = window.pgOpenGroups(st);
  let drawn = hood.order.length, closed = 0;
  if (grouping) for (const [key, group] of grouping.groups) if (!open.has(key)) { closed++; drawn -= group.members.length - 1; }
  // The drawing's own two tests: more than pgStaticAbove drawn nodes, and a go-ahead for them still to come.
  const big = drawn > window.pgStaticAbove, waiting = big && st.drawApproved !== window.pgGroupingKey(st) && !(window.pgGraphMade && window.pgGraphMade.layoutFromCache);
  el.textContent = `${waiting ? 'This neighbourhood holds' : 'Showing'} ${pgFmt(hood.order.length)} node${hood.order.length === 1 ? '' : 's'} and ${pgFmt(hood.links.length)} edge${hood.links.length === 1 ? '' : 's'} ${hood.path ? `on shortest paths between ${idx.nodes[hood.path.from].name} and ${idx.nodes[hood.path.to].name} (hops do not apply; the path is described under the path search)` : window.pgIsAllNodes && window.pgIsAllNodes(st) ? 'from the whole graph (hops do not apply)' : (+st.hops === 0 ? (st.seedMode === 'node' ? `of ${what}, with no neighbours` : `among ${what}, with no neighbours`) : `within ${st.hops} hop${st.hops > 1 ? 's' : ''} of ${what}${window.pgHopDirWords ? window.pgHopDirWords(st) : ''}`)}` +
    (hood.truncated ? `. ${pgFmt(hood.reached)} nodes are reachable under these filters, so the drawing stops at the limit of ${pgFmt(st.max)} drawn nodes, ${window.pgIsAllNodes && window.pgIsAllNodes(st) ? 'best-connected first. Tick "No limit on nodes drawn" to draw every node (above ' + pgFmt(window.pgStaticAbove) + ' it asks first)' : 'nearest first, and within a hop best-connected first'}` + (grouping ? '; a group counts as one node towards the limit.' : '.') : '.') +
    (big && !waiting ? ` With more than ${pgFmt(window.pgStaticAbove)} nodes drawn, the layout is worked out once, without animation or dragging.` : '');
  // A single node with no edge drawn, where the node has edges in the file and every relation they use is switched
  // off: the status said only "0 edges", which reads as a node with nothing on it. This names the switch instead.
  if (hood.links.length === 0 && st.seedMode === 'node' && +st.hops !== 0) {
    const seed = hood.seeds[0];
    const own = idx.start[seed + 1] - idx.start[seed];
    let left = 0;
    for (let q = idx.start[seed]; q < idx.start[seed + 1]; q++) if (!st.relsOff.has(idx.rel[idx.incident[q]])) left++;
    if (own > 0 && left === 0) el.append(` None of the relations its ${pgFmt(own)} edge${own === 1 ? '' : 's'} use is switched on, so none of them is drawn; switch one on under "Relations shown" to see its neighbours.`);
  }
  // A drawing with nodes but no edges looks broken, so it says plainly that the nodes it holds are not joined here.
  if (hood.links.length === 0 && hood.order.length > 1) el.append(' No edge joins two of the nodes drawn here, so they stand apart; raising "Hops" brings in the nodes that join them.');
  // On a narrow window the opening view packs a thousand nodes into a few hundred pixels, where a reader sees a
  // shape and not nodes to pick. The drawing's height follows its width, so the room each node has can be worked
  // out here without measuring the drawing.
  if (!waiting && drawn > 200) {
    const box = document.querySelector('[data-draw="graph"]');
    const width = box ? box.clientWidth : 0, room = width ? Math.round((width * window.pgGraphHeight(width)) / drawn) : 0;
    if (room && room < 250) el.append(` At this window size each node has about ${pgFmt(room)} square pixels of the drawing, so it reads as a shape rather than as nodes to pick. Lower "Most nodes drawn", switch "Group alike nodes" on, pick one subsystem, or open the page wider.`);
  }
  // When the limit cuts a neighbourhood, how much of each hop is drawn, so it is plain which hops the cut fell on.
  if (hood.truncated && !hood.path && !(window.pgIsAllNodes && window.pgIsAllNodes(st)) && st.hops > 0) {
    const reachedAt = new Array(st.hops + 1).fill(0), drawnAt = new Array(st.hops + 1).fill(0);
    for (const h of hood.hopOf.values()) if (h <= st.hops) reachedAt[h]++;
    for (const i of hood.order) { const h = hood.hopOf.get(i); if (h <= st.hops) drawnAt[h]++; }
    const parts = [];
    for (let h = 1; h <= st.hops; h++) parts.push(`hop ${h}, ${pgFmt(drawnAt[h])} of ${pgFmt(reachedAt[h])}`);
    el.append(` Drawn by hop: ${parts.join('; ')}.`);
  }
  if (st.legendPick && st.legendPick.size) {
    const matching = hood.order.filter((i) => window.pgLegendMatch(idx.nodes[i])).length;
    el.append(matching ? ` Picked in the legend: ${pgFmt(matching)} of the ${pgFmt(hood.order.length)} nodes here; the rest are faded.` : ' None of the nodes here is of a kind picked in the legend.');
  }
  const info = window.pgCompCounts;
  const focusSet = info ? window.pgFocusSet(st, info.counts) : null;
  if (focusSet) {
    const picked = window.pgCompFocusOrder().filter((c) => c !== null && focusSet.has(c));
    const names = picked.map((c) => window.pgFocusLabel(c));
    const n = picked.reduce((s, c) => s + info.counts.get(c), 0);
    el.append(` Only ${names.join(' + ')} ${picked.length > 1 ? 'are' : 'is'} drawn: ${pgFmt(n)} of these nodes, and the edges between them${picked.length > 1 ? ', within and across the picked compartments' : ''}.`);
  }
  if (!grouping) return;
  const stepText = `${grouping.stepsRun} refinement step${grouping.stepsRun === 1 ? '' : 's'}`;
  el.append(` Alike nodes grouped: ${pgFmt(drawn)} drawn node${drawn === 1 ? '' : 's'}, of which ${pgFmt(closed)} ${closed === 1 ? 'is a group' : 'are groups'} (dashed outline; click one to show its members). ` +
    (grouping.stable ? `Grouped after ${stepText}; a further step splits no group.` : `Grouped after ${stepText}.`));
  if (open.size) {
    const btn = document.createElement('button'); btn.type = 'button';
    btn.textContent = `Close the ${pgFmt(open.size)} opened group${open.size > 1 ? 's' : ''}`;
    btn.addEventListener('click', () => { open.clear(); dash.draw('graph'); dash.draw('graph-status'); });
    el.append(' ', btn);
  }
});

// Nodes of a reaction that amendment item 37a splits by pore class, from the population_splits dataset (v0.5 on).
window.pgSplitOf = function (id) {
  const res = dash.data('population_splits');
  if (!res || res.status !== 'ok') return null;
  if (!window.pgSplits || window.pgSplits.ref !== res.data) {
    const map = new Map();
    for (const row of window.pgBlank(res.data)) map.set(row.id, row);
    window.pgSplits = { ref: res.data, map };
  }
  return window.pgSplits.map.get(id) || null;
};
// A Human-GEM gene rule names genes by Ensembl id; written here with the symbols of the gene nodes that carry those ids.
window.pgGeneRule = function (idx, rule) {
  if (!idx.symbolOfEnsembl) {
    idx.symbolOfEnsembl = new Map();
    for (const row of idx.nodes) if (row.type === 'g' && row.ensembl) for (const id of String(row.ensembl).split(/[;,\s]+/)) if (id) idx.symbolOfEnsembl.set(id, row.symbol || row.name);
  }
  return String(rule).replace(/ENSG\d+/g, (id) => idx.symbolOfEnsembl.get(id) || id);
};
const pgNumberField = (v) => (v === '' || v === undefined || v === null || Number.isNaN(+v) ? '' : d3.format(',.3~f')(+v));
dash.draw('detail', (el) => {
  const idx = window.pgIndex(), st = window.pgState;
  el.classList.toggle('dash-skeleton', dash.data('nodes').status === 'loading');
  el.replaceChildren();
  if (!idx) { el.textContent = '—'; return; }
  if (st.seedMode === 'subsystem') { el.textContent = `${pgFmt(window.pgSubsystemMembers(idx, st.subsystem).length)} ${window.pgSubsystemWhat(st.subsystem)}. Click a node to see its details.`; return; }
  const i = idx.byId.get(st.seedId);
  if (i === undefined) { el.textContent = 'No node is picked.'; return; }
  const row = idx.nodes[i];
  const brain = row.brain === '1' ? 'yes' : row.brain === '0' ? 'no' : '';
  const rels = {};
  for (let p = idx.start[i]; p < idx.start[i + 1]; p++) { const r = idx.rel[idx.incident[p]]; rels[r] = (rels[r] || 0) + 1; }
  const relText = Object.entries(rels).sort((a, b) => b[1] - a[1]).map(([r, c]) => `${window.pgRelLabel(r)} ${pgFmt(c)}`).join(', ');
  const yesNo = (v) => (v === '1' ? 'yes' : v === '0' ? 'no' : '');
  const split = window.pgSplitOf(row.id);
  // Read every split column through this, so that a build which renames or drops one leaves the field out
  // rather than emptying the whole card.
  const splitText = (v) => (v === undefined || v === null ? '' : String(v));
  const splitList = (v) => splitText(v).replace(/;\s*/g, ', ');
  const splitFrom = splitText(split && split.split_from), splitFromName = splitText(split && split.split_from_name);
  // A split names its sibling population by id. Where that id is a node of this graph, the field offers it by name
  // and a press picks it, as the neighbour table does; where it is not (a reaction replaced by its populations keeps
  // no node), the id stands as plain text.
  const nodeRef = (id) => {
    const at = idx.byId.get(id);
    if (at === undefined) return document.createTextNode(id);
    const other = idx.nodes[at];
    const button = document.createElement('button');
    button.type = 'button';
    button.textContent = String(other.name == null || other.name === '' ? other.id : other.name);
    button.title = other.id;
    button.addEventListener('click', () => window.pgSelectNode(other.id));
    return button;
  };
  const nodeRefs = (value) => {
    const ids = splitText(value).split(/;\s*/).map((v) => v.trim()).filter(Boolean);
    if (!ids.length) return '';
    const holder = document.createDocumentFragment();
    ids.forEach((id, at) => { if (at) holder.append(', '); holder.append(nodeRef(id)); });
    return holder;
  };
  const splitFields = split ? [
    ['Split from (amendment 37a)', !splitFrom ? '' : (splitFromName ? `${splitFrom} (${splitFromName})` : splitFrom) + (splitFrom === row.id ? "; this node keeps the reaction's id" : '')],
    ['Pore type', [splitText(split.population), splitText(split.pore_type)].filter(Boolean).join(': ')],
    ['Population catalysts', splitList(split.catalysts)],
    ['Other node of the split', nodeRefs(split.other_nodes)],
    ['Split note', splitText(split.note)],
    ['Split source', splitText(split.source)],
  ] : [];
  const fields = [['Name', row.name], ['What it is', row.description], ['Gene group', row.gene_group], ['Other symbols', row.aliases], ['Id', row.id], ['Type', typeName[row.type]], ...splitFields, ['Class (node shape)', (() => {
    // With the node class file gone, every node falls back to the shape for its type, which would read here as the
    // node's own class. It says so instead, since a wrong-looking class is worse than a missing one.
    if (dash.data('node_classes').status === 'error') return 'not known: the node class file could not be loaded, so the drawing uses the shape for its type';
    const c = window.pgNodeClass(row.i); return window.pgShapeKey(row) + (c && c.basis ? ' (' + c.basis + ')' : '');
  })()], ['EC numbers (Human-GEM)', (window.pgNodeClass(row.i) || {}).ec || ''], ['Ensembl gene', row.ensembl], ['UniProt entry', row.uniprot], ['Gene symbol', row.symbol && row.symbol !== row.name ? row.symbol : ''], ['Base metabolite (all compartments)', row.base_metabolite], ['Gene rule', row.gene_rule ? window.pgGeneRule(idx, row.gene_rule) : ''], ['Compartment', window.pgCompLabel(row.comp, true)], ['Subsystem', row.subsystem], ['Reversible', yesNo(row.reversible)], ['Transport reaction', yesNo(row.transport)], ['In metabolic layer', yesNo(row.metabolic)], ['Brain median TPM (largest over brain tissues)', row.brain_tpm === '' ? '' : d3.format(',.3~f')(+row.brain_tpm)], ['Body median TPM (largest over all tissues)', pgNumberField(row.body_tpm)], ['HPA brain region TPM (largest region)', pgNumberField(row.hpa_region)], ['HPA brain cell class nCPM (largest class)', pgNumberField(row.cell_ncpm)], ['Cell-class expression known', yesNo(row.cell_known)], ['Below detection in every cell class', yesNo(row.below_detection)], ['Brain expression known', yesNo(row.brain_known)], ['Brain-expressed', brain], ['Currency metabolite', row.currency === '1' ? 'yes' : ''], ['Degree', row.degree], ['Edges in the file', relText]];
  const dl = document.createElement('dl');
  for (const [label, value] of fields) {
    if (value === '' || value === undefined || value === null) continue;
    const dt = document.createElement('dt'), dd = document.createElement('dd');
    dt.textContent = label;
    // A field's value is text, or a node where the field offers something to press.
    if (value && typeof value === 'object' && value.nodeType) dd.append(value); else dd.textContent = value;
    dl.append(dt, dd);
  }
  // Pages about the node at its own sources (edges.js), opened in a new tab.
  const pages = window.pgNodeLinks ? window.pgNodeLinks(row) : [];
  if (pages.length) {
    const dt = document.createElement('dt'), dd = document.createElement('dd');
    dt.textContent = 'Look it up'; pages.forEach((page, j) => dd.append(j ? ', ' : '', page)); dl.append(dt, dd);
  }
  // The papers the sources of this node's own edges name (papers.js); pressing one opens that paper's edges.
  const papers = window.pgNodePapers ? window.pgNodePapers(row) : [];
  if (papers.length) {
    const dt = document.createElement('dt'), dd = document.createElement('dd');
    dt.textContent = 'Papers its edges name'; papers.forEach((paper, j) => dd.append(j ? ', ' : '', paper)); dl.append(dt, dd);
  }
  // The symptom records the evidence file holds against this node (evidence.js), counted here as one line. The
  // records themselves, with their sign, share and diseases, are on the Symptom evidence card further down the
  // page, so this says what is there rather than repeating it. A record reaches a node two ways, its own
  // perturbation carries it or a study drug acting on it does, and those are counted apart so that a gene with
  // three records of its own does not read as having hundreds. The evidence index is read through a guard,
  // because a page whose evidence file failed has none.
  const evidence = window.pgEvidenceIndex ? window.pgEvidenceIndex() : null;
  const records = evidence && evidence.byNode ? (evidence.byNode.get(i) || []) : [];
  if (records.length) {
    const ownRecords = records.filter((r) => String(r.ptype) !== 'drug');
    const drugRecords = records.filter((r) => String(r.ptype) === 'drug');
    const drugsNaming = new Set(drugRecords.map((r) => String(r.perturbation)));
    const relationCounts = (rows) => Object.entries(rows.reduce((counts, r) => { const k = String(r.relation || 'not stated'); counts[k] = (counts[k] || 0) + 1; return counts; }, {}))
      .sort((a, b) => b[1] - a[1]).map(([relation, n]) => `${pgFmt(n)} ${relation}`).join(', ');
    const said = [];
    if (ownRecords.length) said.push(`${pgFmt(ownRecords.length)} name this node's own perturbation (${relationCounts(ownRecords)})`);
    if (drugRecords.length) said.push(`${pgFmt(drugRecords.length)} come from ${pgFmt(drugsNaming.size)} study ${drugsNaming.size === 1 ? 'drug' : 'drugs'} acting on it`);
    const dt = document.createElement('dt'), dd = document.createElement('dd');
    dt.textContent = 'Symptom records';
    dd.textContent = said.join('; ') + '. All of them are listed on the Symptom evidence card further down this page.';
    dl.append(dt, dd);
  }
  el.appendChild(dl);
});

// Sorting of the neighbour table: click a header to sort by it; click again to reverse. Text sorts A to Z first, numbers largest first.
window.pgNeighbourSort = { key: 'degree', dir: 'desc' };
window.pgNeighbourFilter = '';
document.querySelectorAll('#pg-neighbour-filter').forEach((input) => input.addEventListener('input', () => { window.pgNeighbourFilter = input.value; dash.draw('neighbour-rows'); }));
// Saves the neighbour table as it stands: the rows the filter and the sort leave, all of them. The button and its
// note are drawn here, inside this drawing, so that nothing outside a drawing is written to.
dash.draw('neighbour-save', (el) => {
  el.replaceChildren();
  const job = window.pgNeighbourCsv;
  if (!job || !window.pgSaveCsv) return;
  const btn = document.createElement('button'), note = document.createElement('span');
  btn.type = 'button'; btn.className = 'pg-entity-more'; btn.textContent = 'Save these rows as a CSV file';
  note.className = 'pg-muted'; note.setAttribute('aria-live', 'polite');
  btn.addEventListener('click', () => window.pgSaveCsv(job.name, job.columns, job.rows, (text) => { note.textContent = ' ' + text; }));
  el.append(btn, note);
});
document.querySelectorAll('#card-neighbours th[data-sort] button').forEach((btn) => btn.addEventListener('click', () => {
  const key = btn.closest('th').getAttribute('data-sort'), st = window.pgNeighbourSort;
  if (st.key === key) st.dir = st.dir === 'asc' ? 'desc' : 'asc';
  else { st.key = key; st.dir = key === 'degree' ? 'desc' : 'asc'; }
  dash.draw('neighbour-rows');
}));
dash.draw('neighbour-rows', (tbody) => {
  tbody.replaceChildren();
  const idx = window.pgIndex(), st = window.pgState;
  const say = (text) => { const tr = document.createElement('tr'), td = document.createElement('td'); tr.setAttribute('data-key', 'pg-table-note'); td.colSpan = 5; td.className = 'pg-muted'; td.textContent = text; tr.appendChild(td); tbody.appendChild(tr); };
  if (!idx) return;
  if (st.seedMode !== 'node') { say('Pick a single node to list its neighbours.'); return; }
  const i = idx.byId.get(st.seedId);
  if (i === undefined) { say('No node is picked.'); return; }
  const hood = window.pgNeighbourhood(idx, st);
  const shown = new Set(hood.order), rows = [];
  for (let p = idx.start[i]; p < idx.start[i + 1]; p++) {
    const k = idx.incident[p];
    if (st.relsOff.has(idx.rel[k])) continue;
    const out = idx.src[k] === i, v = out ? idx.tgt[k] : idx.src[k];
    if (!shown.has(v)) continue;
    rows.push({ v, k, rel: (out ? '→ ' : '← ') + window.pgRelLabel(idx.rel[k]), source: window.pgSourceLabel(idx.esrc[k]) });
  }
  // The filter above the table: every word must be in the row's name, type, relation or source. It runs before the cut
  // at 300 rows, so a hub's every drawn neighbour can be found.
  const words = String(window.pgNeighbourFilter || '').toLowerCase().split(/\s+/).filter(Boolean), unfiltered = rows.length;
  if (words.length) {
    const kept = rows.filter((r) => { const node = idx.nodes[r.v], text = [node.name, node.id, typeName[node.type], window.pgCompLabel(node.comp), r.rel, r.source].join(' ').toLowerCase(); return words.every((word) => text.includes(word)); });
    rows.length = 0; rows.push(...kept);
  }
  const sortState = window.pgNeighbourSort;
  const sortValue = {
    name: (r) => idx.nodes[r.v].name.toLowerCase(),
    type: (r) => typeName[idx.nodes[r.v].type],
    rel: (r) => r.rel.slice(2),
    source: (r) => r.source,
    degree: (r) => +idx.nodes[r.v].degree,
  }[sortState.key];
  const direction = sortState.dir === 'asc' ? 1 : -1;
  rows.sort((a, b) => {
    const va = sortValue(a), vb = sortValue(b);
    const primary = typeof va === 'number' ? va - vb : String(va).localeCompare(String(vb), undefined, { numeric: true });
    return direction * primary || (+idx.nodes[b.v].degree) - (+idx.nodes[a.v].degree);
  });
  // The rows as the table holds them now, filtered and sorted, for the CSV button below it. The table shows the
  // first 300; the file carries every row, since a hub's list is cut on screen and not in the data.
  window.pgNeighbourCsv = !rows.length ? null : {
    name: String(idx.nodes[i].id).replace(/[^A-Za-z0-9]+/g, '-') + '-neighbours.csv',
    columns: ['Name', 'Id', 'Type', 'Compartment', 'Relation', 'Source as written', 'Degree'],
    rows: rows.map((r) => { const node = idx.nodes[r.v]; return [node.name, node.id, typeName[node.type], window.pgCompLabel(node.comp, true), r.rel.replace(/^[→←]\s*/, (m) => (m.trim() === '→' ? 'from the picked node, ' : 'into the picked node, ')), r.source, node.degree]; }),
  };
  dash.draw('neighbour-save');
  document.querySelectorAll('#card-neighbours th[data-sort]').forEach((th) => {
    const on = th.getAttribute('data-sort') === sortState.key;
    th.setAttribute('aria-sort', on ? (sortState.dir === 'asc' ? 'ascending' : 'descending') : 'none');
  });
  for (const r of rows.slice(0, 300)) {
    const row = idx.nodes[r.v], tr = document.createElement('tr');
    tr.setAttribute('data-key', encodeURIComponent(row.id));
    const nameTd = document.createElement('td'), btn = document.createElement('button');
    btn.type = 'button'; btn.textContent = row.name + (row.type === 'm' && row.comp ? ' [' + window.pgCompLabel(row.comp) + ']' : '');
    btn.addEventListener('click', () => window.pgSelectNode(row.id));
    nameTd.appendChild(btn);
    const typeTd = document.createElement('td'); typeTd.textContent = typeName[row.type];
    const relTd = document.createElement('td'); relTd.textContent = r.rel;
    const srcTd = document.createElement('td'), srcBtn = document.createElement('button');
    // The source opens a row under this one with what stands behind the edge (edges.js).
    srcBtn.type = 'button'; srcBtn.textContent = r.source || 'none given'; srcBtn.title = 'What stands behind this edge'; srcBtn.setAttribute('aria-expanded', 'false');
    srcBtn.addEventListener('click', () => {
      const open = tr.nextElementSibling && tr.nextElementSibling.classList.contains('pg-edge-row');
      if (open) tr.nextElementSibling.remove();
      else { const more = document.createElement('tr'), cell = document.createElement('td'); more.className = 'pg-edge-row'; more.setAttribute('data-key', 'pg-edge-' + r.k); cell.colSpan = 5; cell.append(window.pgEdgeDetails(idx, r.k)); more.append(cell); tr.after(more); }
      srcBtn.setAttribute('aria-expanded', String(!open));
    });
    srcTd.append(srcBtn);
    const degTd = document.createElement('td'); degTd.className = 'pg-n'; degTd.textContent = row.degree;
    tr.append(nameTd, typeTd, relTd, srcTd, degTd); tbody.appendChild(tr);
  }
  // A last row says what the table leaves out: edges not drawn, and rows past the first 300.
  const allEdges = idx.start[i + 1] - idx.start[i], notListed = allEdges - unfiltered;
  const parts = [];
  // A handful of metabolite nodes carry no edge at all, and for those the table is empty because the graph holds
  // nothing to list, not because a filter or the hop setting hid it. Saying so keeps a reader from hunting settings.
  if (allEdges === 0) parts.push('This node has no edge anywhere in the graph, so there is nothing to list. It is in the graph because the metabolite file names it.');
  else if (words.length) parts.push(`${pgFmt(rows.length)} of ${pgFmt(unfiltered)} rows match the filter.`);
  else if (!rows.length && +st.hops !== 0) parts.push('None of this node\u2019s edges is drawn above.');
  if (rows.length > 300) parts.push(`The first 300 of ${pgFmt(rows.length)} rows in this order; sort by another column to see others.`);
  // At 0 hops no neighbour is drawn at all, so the reason is the hop setting and not a filter or the node limit.
  if (notListed > 0) parts.push(+st.hops === 0
    ? `None of the node\u2019s ${pgFmt(allEdges)} edges is drawn, because Hops is 0. Raise it to 1 to see its neighbours.`
    : `${pgFmt(notListed)} of the node\u2019s ${pgFmt(allEdges)} edges are not drawn (a relation switched off, or the neighbour left out by the node limit), so they are not listed.`);
  if (parts.length) {
    const tr = document.createElement('tr'), td = document.createElement('td');
    tr.setAttribute('data-key', 'pg-table-note'); td.colSpan = 5; td.className = 'pg-muted'; td.textContent = parts.join(' ');
    // Neighbours left out by the node limit: one press raises the limit far enough for all of them.
    const limited = notListed > 0 && !st.unlimited && allEdges + 1 > st.max;
    if (limited) {
      const btn = document.createElement('button'); btn.type = 'button';
      btn.textContent = `Raise the limit to ${pgFmt(allEdges + 1)} nodes and draw them`;
      btn.addEventListener('click', () => { window.pgState.max = allEdges + 1; document.querySelectorAll('#pg-max').forEach((input) => { input.value = window.pgState.max; }); window.pgRedraw(); });
      td.append(' ', btn);
    }
    tr.appendChild(td); tbody.appendChild(tr);
  }
});

dash.draw('color-scale', (el) => {
  el.replaceChildren();
  const mode = window.pgState.colorBy, scale = window.pgColourScales[mode];
  if (!scale) return;
  if (scale.byDatum) {
    const most = window.pgHopMost(), fade = d3.scaleLinear().domain([0, Math.max(1, most)]).range([1, 0.2]).clamp(true);
    el.append(scale.label + ': ');
    for (let h = 0; h <= most; h++) {
      const dot = document.createElement('i'); dot.className = 'pg-dot';
      dot.style.background = (dash.colors && dash.colors[0]) || 'var(--color-fg)'; dot.style.opacity = String(fade(h));
      dot.style.borderRadius = '50%'; dot.style.margin = '0 2px 0 6px';
      el.append(dot, h === 0 ? 'picked' : String(h));
    }
    if (!most) el.append(' (every node is picked under "All nodes")');
    return;
  }
  const colour = mode === 'tpm' ? window.pgColors.type.g : mode === 'evidence' ? dash.colors[3] : (dash.colors && dash.colors[0]) || 'var(--color-fg)';
  el.append(scale.label + ': ');
  scale.ticks.forEach((t, j) => {
    const dot = document.createElement('i'); dot.className = 'pg-dot';
    dot.style.background = colour; dot.style.opacity = String(0.15 + 0.85 * j / (scale.ticks.length - 1));
    dot.style.borderRadius = '50%'; dot.style.margin = '0 2px 0 6px';
    el.append(dot, t);
  });
  if (mode === 'tpm') el.append(' · grey: not a gene');
  if (mode === 'evidence') el.append(' · grey: no symptom evidence');
});

// Compartment buttons above the drawing: "All" and one button per compartment in the current view, each with its node
// count. Each compartment button turns that compartment on or off, and the drawing shows the union of the ones on:
// their nodes and every edge between two of them, within or across compartments. "All" turns them all off. The left
// and right arrow keys step through one compartment at a time (not while typing in a field). The picks are kept as
// the view changes; picked compartments with no nodes in the view are skipped, and with none left everything is drawn.
// st.compFocus is a list of compartment codes ('~gp' and '~tr' for nodes in no single compartment), or null for all.
window.pgState.compFocus = window.pgState.compFocus === undefined ? null : window.pgState.compFocus;
window.pgFocusList = (st) => (st.compFocus === null || st.compFocus === undefined ? [] : [].concat(st.compFocus));
window.pgFocusSet = function (st, counts) {
  const set = new Set(window.pgFocusList(st).filter((c) => counts.has(c)));
  return set.size ? set : null;
};
window.pgFocusKey = (st) => { const list = window.pgFocusList(st).slice().sort(); return list.length ? JSON.stringify(list) : '*'; };
// Nodes in no single compartment get one of two buttons: reactions (and groups of them) that span compartments,
// all of which the graph flags as transport, under '~tr'; proteins and anything else without a compartment (the odd
// drug or module node, or a group whose members sit in different compartments) under '~gp'. Genes have a button of
// their compartment, the nucleus or the mitochondrion, as they are drawn (pgPlaceOf).
window.pgFocusOf = function (d) {
  const c = window.pgCompOf(d);
  if (c) return c;
  const rows = d.memberRows || [d.row];
  return rows.length && rows.every((row) => row.type === 'r') ? '~tr' : '~gp';
};
window.pgFocusColours = { '~gp': '#8c8c8c', '~tr': '#bab0ac' };
window.pgFocusHelp = {
  '~gp': 'Proteins, which carry no compartment in the graph, and any other node without one (genes are drawn where their DNA is: the nucleus or the mitochondrion)',
  '~tr': 'Reactions whose metabolites sit in two compartments, such as cytosol and extracellular space',
};
window.pgFocusLabel = (c) => (c === '~gp' ? 'No compartment' : c === '~tr' ? 'Transport across compartments' : window.pgCompLabel(c) || c);
window.pgCompFocusOrder = function () {
  const counts = (window.pgCompCounts || {}).counts || new Map(), keys = Array.from(counts.keys());
  const order = window.pgCompOrder.filter((c) => counts.has(c)).concat(keys.filter((c) => c && c[0] !== '~' && !window.pgCompOrder.includes(c)).sort());
  for (const c of ['~gp', '~tr']) if (counts.has(c)) order.push(c);
  return [null, ...order];
};
window.pgSetCompFocus = function (c) {
  window.pgState.compFocus = c;
  dash.draw('graph'); dash.draw('graph-status'); dash.draw('comp-picker');
};
dash.draw('comp-picker', (el) => {
  el.replaceChildren();
  const info = window.pgCompCounts;
  if (!info || !info.counts.size) return;
  const st = window.pgState, active = window.pgFocusSet(st, info.counts);
  for (const c of window.pgCompFocusOrder()) {
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.setAttribute('aria-pressed', String(c === null ? !active : !!active && active.has(c)));
    const n = c === null ? info.total : info.counts.get(c);
    if (c !== null) {
      const dot = document.createElement('i');
      dot.className = 'pg-comp-swatch';
      const colour = window.pgFocusColours[c] || window.pgCompColour(c);
      dot.style.background = colour; dot.style.borderColor = colour;
      btn.append(dot);
    }
    btn.append((c === null ? 'All' : window.pgFocusLabel(c)) + ' ');
    // A compartment letter the page has no name for shows as the letter itself, so the button says that plainly
    // rather than leaving a reader to guess what it stands for.
    if (window.pgFocusHelp[c]) btn.title = window.pgFocusHelp[c];
    else if (c && c[0] !== '~' && !window.pgCompNames[c]) btn.title = `The node file writes this compartment as "${c}" and the page has no name for it.`;
    const count = document.createElement('small'); count.textContent = pgFmt(n);
    btn.append(count);
    btn.addEventListener('click', () => {
      if (c === null) { window.pgSetCompFocus(null); return; }
      // Toggle this compartment within the picks that have nodes in this view.
      const now = window.pgFocusSet(window.pgState, info.counts) || new Set();
      if (now.has(c)) now.delete(c); else now.add(c);
      window.pgSetCompFocus(now.size ? window.pgCompFocusOrder().filter((x) => x !== null && now.has(x)) : null);
    });
    el.appendChild(btn);
  }
  const hint = document.createElement('span');
  hint.textContent = window.pgFocusList(st).length && !active ? 'None of the picked compartments has nodes in this view, so all are drawn.' : 'Click several to combine them; click again to drop one.';
  el.appendChild(hint);
});
document.addEventListener('keydown', (ev) => {
  if ((ev.key !== 'ArrowLeft' && ev.key !== 'ArrowRight') || ev.altKey || ev.ctrlKey || ev.metaKey || ev.shiftKey) return;
  const t = ev.target;
  if (t && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName))) return;
  if (!window.pgCompCounts || !document.getElementById('pg-explorer')) return;
  const order = window.pgCompFocusOrder();
  if (order.length < 2) return;
  // Steps one compartment at a time, from the first picked one in button order.
  const active = window.pgFocusSet(window.pgState, window.pgCompCounts.counts);
  const at = active ? order.findIndex((c) => c !== null && active.has(c)) : 0;
  const next = order[(at + (ev.key === 'ArrowRight' ? 1 : order.length - 1)) % order.length];
  ev.preventDefault();
  window.pgSetCompFocus(next === null ? null : [next]);
});
