// Counts shown in the header and tiles are worked out from the attached node and edge files.
// Node type codes. m, r and g are in every release; p, e, v, d and a arrive with the split, neuronal and drug graphs
// of the v5 rebuild (protein, Reactome complex or set, membrane potential, drug, allele).
const typeName = new Proxy({ m: 'metabolite', r: 'reaction', g: 'gene', p: 'protein', e: 'Reactome complex or set', v: 'membrane potential', d: 'drug', a: 'allele' }, { get: (names, code) => (code in names ? names[code] : String(code)) });
window.pgTypeOrder = ['m', 'r', 'g', 'p', 'e', 'v', 'd', 'a'];
// Compartment codes as Human-GEM writes them (the last letter of a metabolite id), with the names the compartment
// chart uses. A reaction's compartment lists several, separated by ';'. A code not named here is shown as it is.
window.pgCompNames = { c: 'cytosol', e: 'extracellular', r: 'endoplasmic reticulum', m: 'mitochondrion', x: 'peroxisome', l: 'lysosome', g: 'Golgi', n: 'nucleus', i: 'inner mitochondrial' };
// A compartment letter the build gives no name for would otherwise read as a bare letter beside nine named ones,
// which looks like a slip rather than a gap. In the long form, used on the picked node's card, it says which it is.
window.pgCompLabel = (comp, withCode) => String(comp || '').split(';').filter(Boolean)
  .map((code) => (window.pgCompNames[code] ? window.pgCompNames[code] + (withCode ? ' (' + code + ')' : '') : code + (withCode ? ' (this build gives no name for this compartment)' : ''))).join(', ');
dash.calc('totals', {
  title: 'Graph size',
  description: 'Rows in the node file and in the edge file.',
  inputs: ['nodes', 'edges'],
  fn: (nodes, edges) => [{ nodes: nodes.length, edges: edges.length }],
});
dash.calc('node_counts', {
  title: 'Nodes by type',
  description: 'Node rows counted by node type.',
  inputs: ['nodes'],
  fn: (nodes) => {
    const counts = {};
    for (const row of nodes) counts[row.type] = (counts[row.type] || 0) + 1;
    // Self-contained: a calc sees only its inputs, not the page's other code.
    const names = { m: 'metabolite', r: 'reaction', g: 'gene', p: 'protein', e: 'Reactome complex or set', v: 'membrane potential', d: 'drug', a: 'allele' };
    const order = ['m', 'r', 'g', 'p', 'e', 'v', 'd', 'a'];
    const codes = order.filter((code) => counts[code] || ['m', 'r', 'g'].includes(code)).concat(Object.keys(counts).filter((code) => !order.includes(code)));
    return codes.map((code) => ({ type: names[code] || code, count: counts[code] || 0 }));
  },
});
dash.calc('relation_counts', {
  title: 'Edges by relation',
  description: 'Edge rows counted by relation; transcription edges split by sign.',
  inputs: ['edges', 'edge_codes'],
  fn: (edges, edgeCodes) => {
    // Self-contained: a calc sees only its inputs, not the page's other code.
    const names = { A: 'activates', S: 'substrate of', P: 'product of', 'T+': 'raises transcription of', B: 'binds', C: 'catalysed by', I: 'inhibits', 'T-': 'lowers transcription of' };
    for (const row of edgeCodes || []) if (row.kind === 'rel' && row.name) names[row.code] = row.name;
    const counts = {};
    for (const row of edges) counts[row.r] = (counts[row.r] || 0) + 1;
    return Object.keys(counts).map((code) => ({ code, relation: names[code] || code, count: counts[code] })).sort((a, b) => b.count - a.count);
  },
});
dash.calc('compartment_counts', {
  title: 'Metabolites by compartment',
  description: 'Metabolite node rows counted by compartment.',
  inputs: ['nodes'],
  fn: (nodes) => {
    const names = { c: 'cytosol', e: 'extracellular', r: 'endoplasmic reticulum', m: 'mitochondrion', x: 'peroxisome', l: 'lysosome', g: 'Golgi', n: 'nucleus', i: 'inner mitochondrial' };
    const counts = {};
    for (const row of nodes) if (row.type === 'm') counts[row.comp] = (counts[row.comp] || 0) + 1;
    return Object.keys(counts).map((comp) => ({ comp, compartment: names[comp] || comp, count: counts[comp] })).sort((a, b) => b.count - a.count);
  },
});

// Shared state and the graph index, built once from the two files.
window.pgColors = (() => {
  const c = dash.colors || [];
  const pick = (i) => c.length ? c[i % c.length] : 'var(--color-fg)';
  // Codes a release does not name here (new node types, new relations) take the next palette colour, the same one each time.
  const withFallback = (known, firstSpare) => {
    let next = firstSpare;
    return new Proxy(known, { get: (t, code) => { if (typeof code !== 'string') return t[code]; if (!(code in t)) t[code] = pick(next++); return t[code]; } });
  };
  return {
    type: withFallback({ m: pick(0), r: pick(1), g: pick(2), p: pick(6), e: pick(7), v: 'var(--cds-chart-status-critical)', d: pick(4), a: pick(5) }, 8),
    rel: withFallback({ S: 'var(--cds-chart-muted)', P: 'var(--cds-chart-muted)', C: pick(1), A: pick(3), I: 'var(--cds-chart-status-critical)', B: pick(4), 'T+': pick(5), 'T-': 'var(--cds-chart-status-critical)', E: pick(6) }, 7),
  };
})();
window.pgSourceName = { O: 'OmniPath', H: 'Human-GEM', T: 'CollecTRI', G: 'Human-GEM gene rule', M: 'OmniPath small molecule' };
window.pgRelName = { S: 'substrate of', P: 'product of', C: 'catalysed by', A: 'activates', I: 'inhibits', B: 'binds', 'T+': 'raises transcription of', 'T-': 'lowers transcription of' };
// The edge_codes dataset names every relation and source code an edge file uses; the two maps above are the v0.4 names.
window.pgEdgeCodeName = function (kind, code) {
  const res = dash.data('edge_codes');
  if (res && res.status === 'ok') {
    if (!window.pgEdgeCodes || window.pgEdgeCodes.ref !== res.data) {
      const map = new Map();
      for (const row of res.data) map.set(row.kind + ':' + row.code, row.name);
      window.pgEdgeCodes = { ref: res.data, map };
    }
    const name = window.pgEdgeCodes.map.get(kind + ':' + code);
    if (name) return name;
  }
  return null;
};
window.pgRelLabel = (code) => window.pgEdgeCodeName('rel', code) || window.pgRelName[code] || String(code);
window.pgSourceLabel = (code) => window.pgEdgeCodeName('src', code) || window.pgSourceName[code] || (code ? String(code) : '');
// Relations switched off in the filter; any relation not listed is shown, so a release's new relations appear at once.
// The page opens on "All nodes" (all-nodes.js) with no limit on nodes drawn, in the cell layout with compartments
// separated, unless a saved default view says otherwise (defaults.js); the opening view's layout is kept
// (layout-cache.js).
window.pgState = window.pgState || { seedMode: 'subsystem', seedId: 'GENE:TPH2', subsystem: 'all:nodes', cellView: true, splitView: true, hops: 1, max: 1000, relsOff: new Set(), hideCurrency: true, brainOnly: false, labels: true, query: '', colorBy: 'type', unlimited: false, drawApproved: null };

// The page reads an empty CSV cell as null; the drawings compare with '', so rows are read through this copy.
window.pgBlank = (function () {
  const copies = new WeakMap();
  return (rows) => {
    if (!Array.isArray(rows)) return rows;
    let copy = copies.get(rows);
    if (!copy) {
      copy = rows.map((row) => { const clean = {}; for (const key in row) clean[key] = row[key] === null || row[key] === undefined ? '' : row[key]; return clean; });
      copies.set(rows, copy);
    }
    return copy;
  };
})();

window.pgIndex = function () {
  const n = dash.data('nodes'), e = dash.data('edges');
  if (n.status !== 'ok' || e.status !== 'ok') return null;
  if (window.pgIdx && window.pgIdx.nodesRef === n.data && window.pgIdx.edgesRef === e.data) return window.pgIdx;
  const nodes = window.pgBlank(n.data), edges = e.data, N = nodes.length, E = edges.length;
  const byId = new Map();
  nodes.forEach((row, i) => byId.set(row.id, i));
  const src = new Int32Array(E), tgt = new Int32Array(E), rel = new Array(E), esrc = new Array(E);
  const deg = new Int32Array(N);
  for (let k = 0; k < E; k++) {
    const row = edges[k];
    src[k] = +row.s; tgt[k] = +row.t; rel[k] = row.r; esrc[k] = row.src;
    deg[src[k]]++; deg[tgt[k]]++;
  }
  const start = new Int32Array(N + 1);
  for (let i = 0; i < N; i++) start[i + 1] = start[i] + deg[i];
  const fill = start.slice(0, N), incident = new Int32Array(2 * E);
  for (let k = 0; k < E; k++) { incident[fill[src[k]]++] = k; incident[fill[tgt[k]]++] = k; }
  const subsystems = new Map();
  nodes.forEach((row, i) => { if (row.subsystem) { if (!subsystems.has(row.subsystem)) subsystems.set(row.subsystem, []); subsystems.get(row.subsystem).push(i); } });
  // Lower-case search text per node: name and id, then what the node is (gene name, gene group, aliases), then subsystem.
  const nameText = nodes.map((row) => (row.name + ' ' + row.id).toLowerCase());
  // The ids a reader may arrive with (Ensembl gene, UniProt entry, gene symbol) are searched as well as the words.
  const aboutText = nodes.map((row) => [row.description, row.gene_group, row.aliases, row.ensembl, row.uniprot, row.symbol].filter(Boolean).join(' ').toLowerCase());
  const subsystemText = nodes.map((row) => (row.subsystem || '').toLowerCase());
  window.pgIdx = { nodesRef: n.data, edgesRef: e.data, nodes, byId, src, tgt, rel, esrc, start, incident, subsystems, nameText, aboutText, subsystemText };
  return window.pgIdx;
};

// The subsystem list also holds node groups taken from a node class (value 'class:<class>'), such as neurotransmitters,
// which Human-GEM has no subsystem for.
window.pgNodeGroups = [{ key: 'class:neurotransmitter', cls: 'neurotransmitter', label: 'Neurotransmitters', what: 'neurotransmitter nodes (one per compartment, from the repository transmitter list)' }];
window.pgSubsystemMembers = function (idx, key) {
  const group = window.pgAllNodeGroups().find((g) => g.key === key);
  if (!group) return idx.subsystems.has(key) ? idx.subsystems.get(key).slice() : [];
  const res = dash.data('node_classes');
  if (!res || res.status !== 'ok') return [];
  if (!window.pgGroupCache || window.pgGroupCache.ref !== res.data) window.pgGroupCache = { ref: res.data, lists: new Map() };
  if (!window.pgGroupCache.lists.has(group.key)) {
    // A group with a node type takes that type's nodes of the class only: genes and proteins share the gene classes.
    const list = [];
    for (const row of res.data) if (row.node_class === group.cls && idx.nodes[+row.i] && (!group.type || idx.nodes[+row.i].type === group.type)) list.push(+row.i);
    window.pgGroupCache.lists.set(group.key, list);
  }
  return window.pgGroupCache.lists.get(group.key).slice();
};
// Every node class as a group, one per node type and class, added to the list the first time it is asked for (the
// class lists are in shapes.js, which loads later). The neurotransmitter group above keeps its key.
window.pgAllNodeGroups = function () {
  const groups = window.pgNodeGroups;
  if (groups.complete || !window.pgGeneClassList) return groups;
  groups[0].heading = 'Metabolite classes';
  const add = (type, heading, list) => {
    for (const c of list) {
      const nodeType = c.type || type;
      if (nodeType === 'm' && c.key === 'neurotransmitter') continue;
      groups.push({ key: 'class:' + nodeType + '|' + c.key, cls: c.key, type: nodeType, heading, label: c.label, what: (type ? typeName[nodeType] + ' nodes of class ' + c.label : c.label + ' nodes') });
    }
  };
  add('m', 'Metabolite classes', window.pgMetaboliteClassList);
  add('r', 'Reaction classes', window.pgReactionClassList);
  add('g', 'Gene classes', window.pgGeneClassList);
  add('p', 'Protein classes', window.pgGeneClassList);
  add(null, 'Other node types', window.pgOtherClassList);
  groups.complete = true;
  return groups;
};
window.pgSubsystemWhat = function (key) {
  const group = window.pgAllNodeGroups().find((g) => g.key === key);
  return group ? group.what : 'reactions of ' + key;
};

// Every node within the chosen number of hops of the picked node or subsystem under the current filters, nearest
// first and, within a hop, best-connected first, whatever the limit on nodes drawn.
window.pgReach = function (idx, st) {
  const nodes = idx.nodes;
  const allowed = (i) => {
    const row = nodes[i];
    if (st.hideCurrency && row.currency === '1') return false;
    if (st.brainOnly && row.type === 'g' && row.brain !== '1') return false;
    return true;
  };
  let seeds = [];
  if (st.seedMode === 'subsystem') seeds = window.pgSubsystemMembers(idx, st.subsystem);
  else if (idx.byId.has(st.seedId)) seeds = [idx.byId.get(st.seedId)];
  const dir = st.hopDir === 'out' || st.hopDir === 'in' ? st.hopDir : 'both';
  const hopOf = new Map(), order = [];
  for (const s of seeds) { hopOf.set(s, 0); order.push(s); }
  let frontier = order.slice();
  for (let h = 1; h <= st.hops; h++) {
    const next = [];
    for (const u of frontier) {
      for (let p = idx.start[u]; p < idx.start[u + 1]; p++) {
        const k = idx.incident[p];
        if (st.relsOff.has(idx.rel[k])) continue;
        const out = idx.src[k] === u, v = out ? idx.tgt[k] : idx.src[k];
        // "Edges followed" (hopdir.js): outward takes only edges written from u, inward only edges written to u.
        if ((dir === 'out' && !out) || (dir === 'in' && out)) continue;
        if (hopOf.has(v) || !allowed(v)) continue;
        hopOf.set(v, h); next.push(v);
      }
    }
    // Within a hop the best-connected nodes come first (ties by place in the node file), so a limit on nodes drawn keeps
    // the hop's hubs rather than whichever neighbours the edge file happens to list first.
    next.sort((a, b) => (+nodes[b].degree) - (+nodes[a].degree) || a - b);
    for (const v of next) order.push(v);
    frontier = next;
  }
  return { seeds, order, hopOf };
};
// The nearest `size` of those nodes and the edges among them. The edges among all the nodes in reach are listed once per
// reach, in the order a scan from the nearest node finds them, each with the later of its two ends' places in the
// nearest-first order; the edges among the nearest `size` nodes are then those whose later end comes before `size`.
window.pgReachLinks = function (idx, st, reach) {
  if (reach.linkList) return reach.linkList;
  const order = reach.order, place = new Int32Array(idx.nodes.length).fill(-1);
  for (let j = 0; j < order.length; j++) place[order[j]] = j;
  const links = [], later = [], seen = new Uint8Array(idx.rel.length);
  for (let j = 0; j < order.length; j++) {
    const u = order[j];
    for (let p = idx.start[u]; p < idx.start[u + 1]; p++) {
      const k = idx.incident[p];
      if (seen[k] || st.relsOff.has(idx.rel[k])) continue;
      const a = place[idx.src[k]], b = place[idx.tgt[k]];
      if (a < 0 || b < 0) continue;
      seen[k] = 1; links.push(k); later.push(a > b ? a : b);
    }
  }
  reach.linkList = { place, links, later: Int32Array.from(later) };
  return reach.linkList;
};
window.pgTake = function (idx, st, reach, size) {
  const order = size >= reach.order.length ? reach.order : reach.order.slice(0, size);
  const list = window.pgReachLinks(idx, st, reach);
  let links = list.links;
  if (order.length < reach.order.length) { links = []; for (let e = 0; e < list.links.length; e++) if (list.later[e] < order.length) links.push(list.links[e]); }
  return { seeds: reach.seeds, order, hopOf: reach.hopOf, links, place: list.place, truncated: order.length < reach.order.length, reached: reach.order.length };
};
// The neighbourhood that is drawn. 'Most nodes drawn' counts drawn nodes, so with alike nodes grouped a group counts
// as one: the drawing takes the longest nearest-first run of nodes that groups into no more than the limit (found by
// doubling the run and then halving the gap; the last hundredth of a long run is not searched). 'No limit on nodes
// drawn' takes every node in reach. Kept until the picked node, a filter or the grouping changes.
window.pgNeighbourhood = function (idx, st) {
  const key = window.pgGroupingKey(st), classes = (dash.data('node_classes') || {}).data;
  const kept = window.pgHoodKept;
  if (kept && kept.idx === idx && kept.key === key && kept.classes === classes) return kept.hood;
  const reach = window.pgReach(idx, st), total = reach.order.length;
  const take = (size) => window.pgTake(idx, st, reach, size);
  let hood;
  if (st.unlimited || total <= st.max) hood = take(total);
  else if (!window.pgGroupSteps[st.groupBy]) hood = take(st.max);
  else {
    const fits = (size) => window.pgGrouping(idx, st, take(size), true).drawn <= st.max;
    let most = st.max, tooMany = null;
    while (most < total) { const size = Math.min(total, most * 2); if (fits(size)) most = size; else { tooMany = size; break; } }
    while (tooMany !== null && tooMany - most > Math.max(1, Math.floor(most / 100))) { const size = (most + tooMany) >> 1; if (fits(size)) most = size; else tooMany = size; }
    hood = take(most);
  }
  window.pgHoodKept = { idx, key, classes, hood };
  return hood;
};

window.pgRedraw = function () { ['graph', 'graph-status', 'detail', 'neighbour-rows', 'matches', 'match-count', 'tpm-hist', 'color-scale', 'node-evidence', 'node-features', 'node-constants', 'node-descriptors', 'node-cells'].forEach((name) => dash.draw(name)); };
window.pgSelectNode = function (id) {
  const st = window.pgState; st.seedMode = 'node'; st.seedId = id;
  document.querySelectorAll('#pg-subsystem').forEach((sel) => { sel.value = ''; });
  window.pgRedraw();
};
