// Node shapes by class. Every node has a class in the node_classes dataset, with the rule that matched.
// Genes: the HGNC gene-group hierarchy (a gene counts if any of its groups sits under the named group), then the gene's
// own v0.4 edges (transcription-factor edges, then catalysis edges).
// Metabolites: the repository's transmitter list, then a carbon-free Human-GEM formula, then the v0.4 currency tag,
// then a LIPID MAPS id in Human-GEM. Reactions: Human-GEM's exchange/demand subsystem, the v0.4 transport flag, then
// whether the reaction has a gene rule.
window.pgMetaboliteClassList = [
  { key: 'neurotransmitter', label: 'neurotransmitter', basisNote: 'the repository transmitter list' },
  { key: 'inorganic', label: 'inorganic ion or molecule', basisNote: 'a Human-GEM formula with no carbon' },
  { key: 'currency metabolite', label: 'currency metabolite', basisNote: 'the graph\'s currency tag' },
  { key: 'lipid', label: 'lipid', basisNote: 'a LIPID MAPS id in Human-GEM' },
  { key: 'other metabolite', label: 'other metabolite', basisNote: '' },
  { key: 'ion pool or store', label: 'neuronal ion pool or calcium store', basisNote: 'a NEURON_ pool id (v5 neuronal graphs)', onlyWhenPresent: true },
  { key: 'redox pool', label: 'redox pool', basisNote: 'a REDOX_ pool id (v5 neuronal graphs)', onlyWhenPresent: true },
];
window.pgOtherClassList = [
  { key: 'Reactome complex or set', label: 'Reactome complex or set', type: 'e', basisNote: 'node type protein_entity' },
  { key: 'membrane potential', label: 'membrane potential', type: 'v', basisNote: 'node type membrane_potential' },
  { key: 'drug', label: 'drug', type: 'd', basisNote: 'node type drug' },
  { key: 'allele', label: 'allele', type: 'a', basisNote: 'node type allele' },
];
window.pgReactionClassList = [
  { key: 'gene-catalysed', label: 'gene-catalysed reaction', basisNote: 'a gene rule in the graph' },
  { key: 'transport', label: 'transport', basisNote: 'the graph\'s transport flag' },
  { key: 'exchange or demand', label: 'exchange or demand', basisNote: 'the Human-GEM subsystem' },
  { key: 'no gene assigned', label: 'reaction with no gene', basisNote: 'an empty gene rule in the graph' },
];
window.pgGeneClassList = [
  { key: 'ligand-gated ion channel', label: 'ligand-gated ion channel', basisNote: 'HGNC group 161' },
  { key: 'voltage-gated ion channel', label: 'voltage-gated ion channel', basisNote: 'HGNC group 178' },
  { key: 'other ion channel', label: 'other ion channel', basisNote: 'HGNC group 177' },
  { key: 'GPCR', label: 'G protein-coupled receptor', basisNote: 'HGNC group 139' },
  { key: 'receptor kinase', label: 'receptor kinase', basisNote: 'HGNC groups 320 and 321' },
  { key: 'nuclear receptor', label: 'nuclear receptor', basisNote: 'HGNC group 71' },
  { key: 'transporter or pump', label: 'transporter or pump', basisNote: 'HGNC SLC, ABC and ATPase groups' },
  { key: 'transcription factor', label: 'transcription factor', basisNote: 'has a T+ or T- edge out' },
  { key: 'enzyme', label: 'enzyme', basisNote: 'catalyses a reaction' },
  { key: 'other gene', label: 'other gene', basisNote: '' },
];
(function () {
  const f = (v) => +v.toFixed(2);
  const poly = (pts) => 'M' + pts.map(([x, y]) => f(x) + ',' + f(y)).join('L') + 'Z';
  const rect = (x0, y0, x1, y1) => poly([[x0, y0], [x1, y0], [x1, y1], [x0, y1]]);
  const circle = (cx, cy, rad) => `M${f(cx - rad)},${f(cy)}a${f(rad)},${f(rad)} 0 1,0 ${f(2 * rad)},0a${f(rad)},${f(rad)} 0 1,0 ${f(-2 * rad)},0Z`;
  const regular = (n, rad, rot) => poly(d3.range(n).map((k) => { const a = rot + 2 * Math.PI * k / n; return [rad * Math.cos(a), rad * Math.sin(a)]; }));
  const star = (n, outer, inner) => poly(d3.range(2 * n).map((k) => { const a = -Math.PI / 2 + Math.PI * k / n, rr = k % 2 ? inner : outer; return [rr * Math.cos(a), rr * Math.sin(a)]; }));
  // Two membrane bars with a pore between them.
  const pore = (r, top) => rect(-r, top, -0.3 * r, r) + rect(0.3 * r, top, r, r);
  window.pgShapePath = {
    // metabolites: the circle family
    'other metabolite': (r) => circle(0, 0, r),
    neurotransmitter: (r) => circle(0, 0, 1.1 * r) + circle(0, 0, 0.62 * r) + circle(0, 0, 0.3 * r),
    inorganic: (r) => circle(0, 0, 1.05 * r) + circle(0, 0, 0.5 * r),
    'currency metabolite': (r) => circle(0, 0, 0.7 * r),
    lipid: (r) => circle(0, -0.35 * r, 0.62 * r) + rect(-0.5 * r, 0.3 * r, -0.18 * r, 1.15 * r) + rect(0.18 * r, 0.3 * r, 0.5 * r, 1.15 * r),
    // reactions: the square family
    'gene-catalysed': (r) => rect(-0.9 * r, -0.9 * r, 0.9 * r, 0.9 * r),
    'no gene assigned': (r) => rect(-0.6 * r, -0.6 * r, 0.6 * r, 0.6 * r),
    'exchange or demand': (r) => rect(-0.95 * r, -0.95 * r, 0.95 * r, 0.95 * r) + rect(-0.5 * r, -0.5 * r, 0.5 * r, 0.5 * r),
    transport: (r) => poly([[-r, -0.75 * r], [0.25 * r, -0.75 * r], [r, 0], [0.25 * r, 0.75 * r], [-r, 0.75 * r]]),
    'voltage-gated ion channel': (r) => pore(r, -r) + poly([[-0.12 * r, -0.7 * r], [0.18 * r, -0.05 * r], [-0.05 * r, -0.05 * r], [0.12 * r, 0.7 * r], [-0.18 * r, 0.05 * r], [0.05 * r, 0.05 * r]]),
    'ligand-gated ion channel': (r) => pore(r, -0.35 * r) + circle(0, -0.8 * r, 0.32 * r),
    'other ion channel': (r) => pore(r, -r),
    GPCR: (r) => star(7, 1.15 * r, 0.6 * r),
    'nuclear receptor': (r) => d3.symbol(d3.symbolCross, 3.4 * r * r)(),
    'receptor kinase': (r) => d3.symbol(d3.symbolWye, 3.4 * r * r)(),
    'transporter or pump': (r) => regular(6, 1.05 * r, 0),
    'transcription factor': (r) => d3.symbol(d3.symbolTriangle, 3.4 * r * r)(),
    // A diamond with a wedge cut out of its right side (the active site), so it does not look like 'other gene'.
    enzyme: (r) => poly([[0, -1.66 * r], [0.62 * r, -0.58 * r], [0.05 * r, 0], [0.62 * r, 0.58 * r], [0, 1.66 * r], [-0.96 * r, 0]]),
    'other gene': (r) => d3.symbol(d3.symbolDiamond, 1.8 * r * r)(),
    // node types of the v5 graphs
    'ion pool or store': (r) => circle(0, 0, 1.05 * r) + rect(-0.35 * r, -0.35 * r, 0.35 * r, 0.35 * r),
    'redox pool': (r) => circle(0, 0, 1.05 * r) + rect(-0.6 * r, -0.15 * r, 0.6 * r, 0.15 * r),
    'Reactome complex or set': (r) => circle(-0.5 * r, 0.35 * r, 0.5 * r) + circle(0.5 * r, 0.35 * r, 0.5 * r) + circle(0, -0.5 * r, 0.5 * r),
    'membrane potential': (r) => poly([[0.2 * r, -1.1 * r], [-0.6 * r, 0.15 * r], [-0.05 * r, 0.15 * r], [-0.25 * r, 1.1 * r], [0.6 * r, -0.2 * r], [0.05 * r, -0.2 * r]]),
    drug: (r) => rect(-0.45 * r, -0.5 * r, 0.45 * r, 0.5 * r) + circle(-0.45 * r, 0, 0.5 * r) + circle(0.45 * r, 0, 0.5 * r),
    allele: (r) => star(5, 1.1 * r, 0.45 * r),
  };
  let cache = { data: null, map: null };
  window.pgNodeClass = function (i) {
    const res = dash.data('node_classes');
    if (!res || res.status !== 'ok') return null;
    if (cache.data !== res.data) {
      const map = new Map();
      for (const row of res.data) map.set(+row.i, row);
      cache = { data: res.data, map };
    }
    return cache.map.get(+i) || null;
  };
  const fallback = { m: 'other metabolite', r: 'gene-catalysed', g: 'other gene', p: 'other gene', e: 'Reactome complex or set', v: 'membrane potential', d: 'drug', a: 'allele' };
  window.pgShapeKey = function (row) {
    const c = window.pgNodeClass(row.i);
    return c && window.pgShapePath[c.node_class] ? c.node_class : (fallback[row.type] || 'other metabolite');
  };
})();
// Clicking a legend entry picks that kind out in the drawing (see pgApplyLegendPick in graph.js); clicking it again
// lets it go, and several kinds can be picked at once. null clears every pick.
window.pgToggleLegendPick = function (key) {
  const picks = (window.pgState.legendPick = window.pgState.legendPick || new Set());
  if (key === null) picks.clear(); else if (picks.has(key)) picks.delete(key); else picks.add(key);
  ['shape-legend', 'graph', 'graph-status'].forEach((name) => dash.draw(name));
};
dash.draw('shape-legend', (el) => {
  el.replaceChildren();
  const picks = (window.pgState.legendPick = window.pgState.legendPick || new Set());
  el.classList.toggle('pg-picking', picks.size > 0);
  const pickButton = (key, title) => {
    const button = document.createElement('button');
    button.type = 'button'; button.className = 'pg-legend-item'; button.title = title;
    button.setAttribute('aria-pressed', picks.has(key) ? 'true' : 'false');
    button.addEventListener('click', () => window.pgToggleLegendPick(key));
    return button;
  };
  const colors = window.pgColors;
  const counts = new Map();
  const res = dash.data('node_classes');
  // Counts per node type and class, so genes and proteins (which share the gene classes) are counted apart.
  const idx = window.pgIndex();
  if (res && res.status === 'ok') for (const row of res.data) {
    const type = idx && idx.nodes[+row.i] ? idx.nodes[+row.i].type : '';
    counts.set(type + '|' + row.node_class, (counts.get(type + '|' + row.node_class) || 0) + 1);
    counts.set('*|' + row.node_class, (counts.get('*|' + row.node_class) || 0) + 1);
  }
  const typeCount = new Map();
  if (idx) for (const row of idx.nodes) typeCount.set(row.type, (typeCount.get(row.type) || 0) + 1);
  const ns = 'http://www.w3.org/2000/svg';
  const groups = [['Metabolites', 'm', window.pgMetaboliteClassList], ['Reactions', 'r', window.pgReactionClassList], ['Genes', 'g', window.pgGeneClassList]];
  if (typeCount.get('p')) groups.push(['Proteins', 'p', window.pgGeneClassList]);
  const others = window.pgOtherClassList.filter((c) => typeCount.get(c.type));
  if (others.length) groups.push(['Other node types', null, others]);
  for (const [heading, groupType, list] of groups) {
    const row = document.createElement('div'); row.className = 'pg-shape-row';
    let head;
    if (groupType) {
      head = pickButton(groupType + '|*', `Click to pick out every drawn ${typeName[groupType]}; click again to let go.`);
      const bold = document.createElement('b'); bold.textContent = heading; head.appendChild(bold);
      head.classList.add('pg-legend-head');
    } else { head = document.createElement('b'); head.textContent = heading; }
    row.appendChild(head);
    for (const c of list) {
      const type = groupType || c.type;
      if (c.onlyWhenPresent && !counts.get(type + '|' + c.key)) continue;
      const span = pickButton(type + '|' + c.key, (c.basisNote ? 'Class from ' + c.basisNote + '. ' : '') + 'Click to pick out the drawn nodes of this kind; click again to let go.');
      const svg = document.createElementNS(ns, 'svg');
      svg.setAttribute('width', '16'); svg.setAttribute('height', '16'); svg.setAttribute('viewBox', '-8 -8 16 16'); svg.setAttribute('aria-hidden', 'true');
      const path = document.createElementNS(ns, 'path');
      path.setAttribute('d', window.pgShapePath[c.key](5.6));
      path.style.fill = colors.type[type]; path.style.fillRule = 'evenodd';
      svg.appendChild(path);
      const n = groupType ? (counts.get(type + '|' + c.key) || (idx ? 0 : counts.get('*|' + c.key))) : typeCount.get(c.type);
      span.append(svg, c.label + (n ? ` (${pgFmt(n)})` : ''));
      row.appendChild(span);
    }
    el.appendChild(row);
  }
  if (picks.size) {
    const row = document.createElement('div'); row.className = 'pg-shape-row';
    const clear = document.createElement('button'); clear.type = 'button'; clear.className = 'pg-legend-clear';
    clear.textContent = 'Show every kind again';
    clear.addEventListener('click', () => window.pgToggleLegendPick(null));
    row.appendChild(clear);
    el.appendChild(row);
  }
});
