// Control listeners: they only update state and redraw.
(() => {
  const st = window.pgState;
  document.querySelectorAll('#pg-search').forEach((input) => input.addEventListener('input', () => { st.query = input.value.trim(); dash.draw('matches'); dash.draw('match-count'); }));
  document.querySelectorAll('#pg-color-by').forEach((sel) => sel.addEventListener('change', () => { st.colorBy = sel.value; dash.draw('graph'); dash.draw('color-scale'); }));
  document.querySelectorAll('#pg-group-by').forEach((sel) => sel.addEventListener('change', () => { st.groupBy = sel.value; window.pgRedraw(); }));
  document.querySelectorAll('#pg-search').forEach((input) => input.addEventListener('keydown', (ev) => {
    if (ev.key !== 'Enter') return;
    const idx = window.pgIndex(); if (!idx) return;
    st.query = input.value.trim();
    if (st.query.length > 1) window.pgPickFound(window.pgSearchFirst(idx, st.query));
  }));
  document.querySelectorAll('#pg-hops').forEach((sel) => sel.addEventListener('change', () => { st.hops = +sel.value; window.pgRedraw(); }));
  document.querySelectorAll('#pg-max').forEach((input) => input.addEventListener('change', () => { const v = Math.max(10, Math.round(+input.value) || 150); st.max = v; input.value = v; window.pgRedraw(); }));
  // 'No limit on nodes drawn' sets the limit aside, so its field is switched off while the box is ticked.
  const applyUnlimited = () => {
    document.querySelectorAll('#pg-unlimited').forEach((box) => { box.checked = !!st.unlimited; });
    document.querySelectorAll('#pg-max').forEach((input) => { input.disabled = !!st.unlimited; });
  };
  document.querySelectorAll('#pg-unlimited').forEach((box) => box.addEventListener('change', () => { st.unlimited = box.checked; applyUnlimited(); window.pgRedraw(); }));
  applyUnlimited();
  document.querySelectorAll('#pg-hide-currency').forEach((box) => box.addEventListener('change', () => { st.hideCurrency = box.checked; window.pgRedraw(); }));
  document.querySelectorAll('#pg-brain-only').forEach((box) => box.addEventListener('change', () => { st.brainOnly = box.checked; window.pgRedraw(); }));
  document.querySelectorAll('#pg-labels').forEach((box) => box.addEventListener('change', () => { st.labels = box.checked; dash.draw('graph'); }));
  // 'Cell layout' places the outlined compartments, so it is switched off while 'Outline compartments' is not ticked.
  // 'Separate compartments' does the same. The two combine: with both ticked, each intracellular compartment gets a box
  // inside the membrane circle.
  const applyCell = () => {
    document.querySelectorAll('#pg-cell-view').forEach((box) => { box.checked = !!st.cellView; box.disabled = st.outlineComps === false; });
    document.querySelectorAll('#pg-split-view').forEach((box) => { box.checked = !!st.splitView; box.disabled = st.outlineComps === false; });
  };
  document.querySelectorAll('#pg-outline-comps').forEach((box) => box.addEventListener('change', () => { st.outlineComps = box.checked; applyCell(); dash.draw('graph'); }));
  document.querySelectorAll('#pg-cell-view').forEach((box) => box.addEventListener('change', () => { st.cellView = box.checked; applyCell(); dash.draw('graph'); }));
  document.querySelectorAll('#pg-split-view').forEach((box) => box.addEventListener('change', () => { st.splitView = box.checked; applyCell(); dash.draw('graph'); }));
  applyCell();
  document.querySelectorAll('[data-type-swatch]').forEach((el) => { el.style.background = window.pgColors.type[el.getAttribute('data-type-swatch')]; });
  document.querySelectorAll('#pg-back').forEach((btn) => btn.addEventListener('click', () => window.pgGoToView(window.pgHistory.at - 1)));
  document.querySelectorAll('#pg-forward').forEach((btn) => btn.addEventListener('click', () => window.pgGoToView(window.pgHistory.at + 1)));
})();

// Back and forward through the views drawn in the explorer. A view is everything that decides what the drawing shows:
// the picked node or subsystem, hops, the node limit and 'No limit', the relation boxes, the currency, brain and label
// boxes, the colouring, 'Group alike nodes' and the groups opened, and the legend picks. Panning, zooming, dragging
// and the search text are not part of a view. The drawing calls pgHistoryNote each time it draws (graph.js), and a
// view unlike the current one is one step; a step taken after going back drops the views ahead, as a browser does.
// The last pgHistoryMost views are kept. The browser's own back and forward buttons are not tied in: the page runs
// inside claude.ai, and they keep moving between claude.ai's pages.
window.pgHistory = window.pgHistory || { views: [], at: -1 };
window.pgHistoryMost = 100;
window.pgViewOf = (st) => ({
  seedMode: st.seedMode, seedId: st.seedId, subsystem: st.subsystem, hops: st.hops, max: st.max, unlimited: !!st.unlimited,
  relsOff: Array.from(st.relsOff).sort(), hideCurrency: !!st.hideCurrency, brainOnly: !!st.brainOnly, labels: !!st.labels,
  colorBy: st.colorBy, groupBy: st.groupBy || 'none', groupsOpen: Array.from(window.pgOpenGroups(st)).sort(),
  legendPick: Array.from(st.legendPick || []).sort(), outlineComps: st.outlineComps !== false, cellView: !!st.cellView, splitView: !!st.splitView, compFocus: st.compFocus === undefined || st.compFocus === null ? null : [].concat(st.compFocus),
});
window.pgHistoryNote = function () {
  const history = window.pgHistory, view = window.pgViewOf(window.pgState), text = JSON.stringify(view);
  if (history.at >= 0 && history.views[history.at].text === text) return;
  history.views.splice(history.at + 1);
  history.views.push({ view, text });
  if (history.views.length > window.pgHistoryMost) history.views.shift();
  history.at = history.views.length - 1;
  window.pgShowHistory();
};
window.pgShowHistory = function () {
  const history = window.pgHistory, count = history.views.length;
  document.querySelectorAll('#pg-back').forEach((btn) => { btn.disabled = history.at <= 0; });
  document.querySelectorAll('#pg-forward').forEach((btn) => { btn.disabled = history.at >= count - 1; });
  // "View n of m" is written in the page; only its two numbers are drawings, and the line is hidden until there are two views.
  document.querySelectorAll('#pg-history-where').forEach((el) => { el.hidden = count <= 1; });
  dash.draw('history-at'); dash.draw('history-count');
};
dash.draw('history-at', (el) => { el.textContent = String(window.pgHistory.at + 1); });
dash.draw('history-count', (el) => { el.textContent = String(window.pgHistory.views.length); });
// Puts a noted view back: the state first, then every control that shows it, then the drawings.
window.pgGoToView = function (at) {
  const history = window.pgHistory;
  if (at < 0 || at >= history.views.length || at === history.at) return;
  history.at = at;
  const view = history.views[at].view, st = window.pgState;
  Object.assign(st, {
    seedMode: view.seedMode, seedId: view.seedId, subsystem: view.subsystem, hops: view.hops, max: view.max, unlimited: view.unlimited,
    relsOff: new Set(view.relsOff), hideCurrency: view.hideCurrency, brainOnly: view.brainOnly, labels: view.labels,
    colorBy: view.colorBy, groupBy: view.groupBy, legendPick: new Set(view.legendPick), outlineComps: view.outlineComps !== false, cellView: !!view.cellView, splitView: !!view.splitView, compFocus: view.compFocus === undefined || view.compFocus === null ? null : [].concat(view.compFocus),
  });
  st.groupsOpen = { key: window.pgGroupingKey(st), groups: new Set(view.groupsOpen) };
  const each = (selector, set) => document.querySelectorAll(selector).forEach(set);
  each('#pg-hops', (el) => { el.value = String(st.hops); });
  each('#pg-max', (el) => { el.value = st.max; el.disabled = st.unlimited; });
  each('#pg-unlimited', (el) => { el.checked = st.unlimited; });
  each('#pg-hide-currency', (el) => { el.checked = st.hideCurrency; });
  each('#pg-brain-only', (el) => { el.checked = st.brainOnly; });
  each('#pg-labels', (el) => { el.checked = st.labels; });
  each('#pg-outline-comps', (el) => { el.checked = st.outlineComps; });
  each('#pg-cell-view', (el) => { el.checked = st.cellView; el.disabled = !st.outlineComps; });
  each('#pg-split-view', (el) => { el.checked = !!st.splitView; el.disabled = !st.outlineComps; });
  each('#pg-color-by', (el) => { el.value = st.colorBy; });
  each('#pg-group-by', (el) => { el.value = st.groupBy; });
  each('#pg-rels input[type="checkbox"]', (box) => { box.checked = !st.relsOff.has(box.value); });
  window.pgRedraw();
  ['subsystem-select', 'shape-legend'].forEach((name) => dash.draw(name));
  window.pgShowHistory();
};

// Search: every word of the query must appear; a name or id hit ranks above a hit on what the node is,
// which ranks above a hit on the subsystem alone. Ties go to the node with more edges.
window.pgFindMatches = function (idx, query, limit) {
  const q = (query || '').toLowerCase().trim();
  if (q.length < 2) return { hits: [], total: 0 };
  const words = q.split(/\s+/).filter(Boolean);
  // Common names that HGNC writes another way, so "serotonin receptor" finds the HTR genes.
  const same = { serotonin: ['5-hydroxytryptamine', '5-ht'], '5-ht': ['5-hydroxytryptamine', 'serotonin'], noradrenaline: ['norepinephrine', 'adrenergic'], norepinephrine: ['noradrenaline', 'adrenergic'], adrenaline: ['epinephrine', 'adrenergic'], epinephrine: ['adrenaline', 'adrenergic'], gaba: ['gamma-aminobutyric', '4-aminobutyr'], acetylcholine: ['cholinergic'], glutamate: ['glutamat'] };
  const alts = words.map((w) => [w].concat(same[w] || []));
  const hasAll = (text) => alts.every((list) => list.some((w) => text.includes(w)));
  const tiers = [[], [], [], [], []];
  idx.nodes.forEach((row, i) => {
    const name = row.name.toLowerCase(), id = row.id.toLowerCase();
    if (name === q || id === q || id === 'gene:' + q) tiers[0].push(i);
    else if (name.startsWith(q) || id.startsWith(q) || id.startsWith('gene:' + q)) tiers[1].push(i);
    else if (hasAll(idx.nameText[i])) tiers[2].push(i);
    else if (hasAll(idx.nameText[i] + ' ' + idx.aboutText[i])) tiers[3].push(i);
    else if (hasAll(idx.nameText[i] + ' ' + idx.aboutText[i] + ' ' + idx.subsystemText[i])) tiers[4].push(i);
  });
  const byDegree = (a, b) => (+idx.nodes[b].degree) - (+idx.nodes[a].degree);
  const all = [].concat(...tiers.map((t) => t.sort(byDegree)));
  return { hits: all.slice(0, limit), total: all.length };
};

// Small drawings: header numbers, tiles, bar charts, the subsystem list and search matches.
const pgFmt = d3.format(',');
const pgNumber = (calcId, field, where) => (el) => {
  const res = dash.data(calcId);
  el.classList.toggle('dash-skeleton', res.status === 'loading');
  if (res.status !== 'ok' || !res.data) { el.textContent = '—'; return; }
  const row = where ? res.data.find((r) => r[where[0]] === where[1]) : res.data[0];
  el.textContent = row ? pgFmt(row[field]) : '—';
};
dash.draw('total-nodes', pgNumber('totals', 'nodes'));
dash.draw('total-edges', pgNumber('totals', 'edges'));
dash.draw('count-metabolite', pgNumber('node_counts', 'count', ['type', 'metabolite']));
dash.draw('count-reaction', pgNumber('node_counts', 'count', ['type', 'reaction']));
dash.draw('count-gene', pgNumber('node_counts', 'count', ['type', 'gene']));
dash.draw('count-protein', pgNumber('node_counts', 'count', ['type', 'protein']));
dash.draw('count-complex', pgNumber('node_counts', 'count', ['type', 'Reactome complex or set']));

// Chart text that keeps inside its chart. pgWrapText breaks a label into lines no wider than maxWidth, keeping every
// word; a single word still too wide is cut with an ellipsis (the full label goes in a <title> by the caller).
window.pgWrapText = function (measure, text, maxWidth) {
  const lines = [];
  let cut = false;
  String(text).split(/\s+/).filter(Boolean).forEach((word) => {
    const last = lines[lines.length - 1];
    if (last !== undefined && measure(last + ' ' + word) <= maxWidth) { lines[lines.length - 1] = last + ' ' + word; return; }
    let piece = word;
    if (measure(piece) > maxWidth) { cut = true; while (piece.length > 1 && measure(piece + '…') > maxWidth) piece = piece.slice(0, -1); piece += '…'; }
    lines.push(piece);
  });
  if (!lines.length) lines.push('');
  return { lines, cut };
};
// Writes a wrapped label as tspans centred on y, right-aligned at x (text-anchor end) unless anchor says otherwise.
window.pgWrappedLabel = function (textSel, wrapped, x, y, lineHeight) {
  wrapped.lines.forEach((line, k) => textSel.append('tspan').attr('x', x).attr('y', y + (k - (wrapped.lines.length - 1) / 2) * lineHeight).attr('dy', '0.35em').text(line));
};
// Legend items laid left to right from x0, starting a new row when the next would pass maxX. items: [{text, draw(g)}],
// where draw adds the swatch at (0,0) and returns its width. Returns the number of rows used.
window.pgFlowLegend = function (group, items, x0, maxX, rowHeight) {
  let x = x0, row = 0;
  items.forEach((item) => {
    const g = group.append('g');
    const swatchW = item.draw(g);
    const t = g.append('text').attr('x', swatchW + 4).attr('dy', '0.1em').text(item.text);
    if (item.colour) t.style('fill', item.colour);
    const w = swatchW + 4 + t.node().getComputedTextLength();
    if (x > x0 && x + w > maxX) { x = x0; row++; }
    g.attr('transform', `translate(${x},${row * rowHeight})`);
    x += w + 12;
  });
  return row + 1;
};

function pgBarChart(el, res, labelKey, colorFor, ariaLabel) {
  el.classList.toggle('dash-skeleton', res.status === 'loading');
  el.replaceChildren();
  if (res.status === 'error') { el.textContent = 'This chart could not load its data.'; return; }
  if (res.status !== 'ok' || !res.data) { el.textContent = '—'; return; }
  const rows = res.data, width = el.clientWidth || 320, barH = 22, gap = 6;
  const svg = d3.select(el).append('svg').attr('width', width).attr('role', 'img').attr('aria-label', ariaLabel);
  const probe = svg.append('text').style('font-size', 'var(--cds-font-size-caption)');
  let labelW = 0, valueW = 0;
  rows.forEach((r) => { probe.text(r[labelKey]); labelW = Math.max(labelW, probe.node().getComputedTextLength()); probe.text(pgFmt(r.count)); valueW = Math.max(valueW, probe.node().getComputedTextLength()); });
  probe.remove();
  const left = Math.min(labelW + 8, width * 0.5), right = valueW + 8, lineH = 13;
  // A label wider than the space left of the bars wraps onto more lines, and its row grows to hold them.
  const measureSvg = svg.append('text').style('font-size', 'var(--cds-font-size-caption)');
  const measure = (t) => { measureSvg.text(t); return measureSvg.node().getComputedTextLength(); };
  rows.forEach((r) => { r.wrapped = window.pgWrapText(measure, r[labelKey], left - 8); });
  measureSvg.remove();
  const rowH = rows.map((r) => Math.max(barH, r.wrapped.lines.length * lineH + 4));
  const rowY = []; let y0 = 0;
  rowH.forEach((h) => { rowY.push(y0); y0 += h + gap; });
  svg.attr('height', y0);
  const x = d3.scaleLinear().domain([0, d3.max(rows, (r) => r.count) || 1]).range([0, Math.max(10, width - left - right)]);
  const g = svg.selectAll('g').data(rows).join('g').attr('transform', (r, i) => `translate(0,${rowY[i] + (rowH[i] - barH) / 2})`);
  g.append('text').attr('text-anchor', 'end').each(function (r) {
    const t = d3.select(this);
    window.pgWrappedLabel(t, r.wrapped, left - 8, barH / 2, lineH);
    if (r.wrapped.cut) t.append('title').text(r[labelKey]);
  });
  g.append('rect').attr('x', left).attr('height', barH).attr('rx', 3).attr('width', (r) => x(r.count)).style('fill', colorFor);
  g.append('text').attr('x', (r) => left + x(r.count) + 4).attr('y', barH / 2).attr('dy', '0.35em').text((r) => pgFmt(r.count));
  window.pgOpenableRows(svg, g, (r) => `${r[labelKey]}: ${pgFmt(r.count)}. Opens a breakdown.`);
}
// The rows of a chart that opens a breakdown when a row is clicked are buttons for the keyboard too: Tab reaches each
// row and Enter or Space opens it (breakdown.js listens). The chart becomes a group so its rows can be reached.
window.pgOpenableRows = function (svg, rowSelection, describe) {
  svg.attr('role', 'group');
  rowSelection.attr('tabindex', 0).attr('role', 'button').attr('class', 'pg-openrow').attr('aria-label', describe);
};
dash.draw('relation-chart', (el) => pgBarChart(el, dash.data('relation_counts'), 'relation', (r) => window.pgColors.rel[r.code] === 'var(--cds-chart-muted)' ? 'var(--cds-chart-axis)' : window.pgColors.rel[r.code], 'Bar chart of edge counts by relation'));
dash.draw('compartment-chart', (el) => pgBarChart(el, dash.data('compartment_counts'), 'compartment', () => window.pgColors.type.m, 'Bar chart of metabolite node counts by compartment'));

dash.draw('subsystem-select', (sel) => {
  const idx = window.pgIndex();
  const names = idx ? Array.from(idx.subsystems.keys()).sort() : [];
  // Node groups: every node class, under a heading per node type; a class with no node in this graph is left out.
  const groupBoxes = new Map();
  if (idx) for (const g of window.pgAllNodeGroups()) {
    const n = window.pgSubsystemMembers(idx, g.key).length;
    if (!n) continue;
    const heading = g.heading || 'Node groups';
    if (!groupBoxes.has(heading)) { const box = document.createElement('optgroup'); box.label = heading; groupBoxes.set(heading, box); }
    groupBoxes.get(heading).appendChild(new Option(`${g.label} (${pgFmt(n)} nodes)`, g.key));
  }
  const subsystemBox = document.createElement('optgroup'); subsystemBox.label = 'Human-GEM subsystems';
  subsystemBox.append(...names.map((name) => new Option(`${name} (${idx.subsystems.get(name).length} reactions)`, name)));
  // "All nodes" (all-nodes.js) picks every node, not limited by subsystem.
  const wholeBox = document.createElement('optgroup'); wholeBox.label = 'Whole graph';
  if (idx && window.pgAllNodesKey) wholeBox.appendChild(new Option(`All nodes (${pgFmt(idx.nodes.length)} nodes)`, window.pgAllNodesKey));
  sel.replaceChildren(new Option('Choose one', ''), ...(wholeBox.children.length ? [wholeBox] : []), ...groupBoxes.values(), subsystemBox);
  // The symptoms and study drugs (entities.js), listed once their files are there.
  const lists = window.pgEntityLists ? window.pgEntityLists() : null;
  if (lists) for (const [heading, kind, entities] of [['Symptoms', 'symptom', lists.symptoms], ['Study drugs', 'drug', lists.drugs]]) {
    const box = document.createElement('optgroup'); box.label = heading;
    box.append(...entities.map((entity) => new Option(`${entity.name} (${window.pgEntityCount(entity)})`, kind + ':' + entity.name)));
    sel.insertBefore(box, groupBoxes.size ? groupBoxes.values().next().value : subsystemBox);
  }
  // A picked paper (papers.js) is no standing option, so it is listed while it is picked, to keep the select and the
  // drawing saying the same thing.
  const paperPicked = window.pgPaperOf ? window.pgPaperOf() : null;
  if (paperPicked) {
    const box = document.createElement('optgroup'); box.label = 'Paper';
    box.appendChild(new Option(`PMID ${paperPicked.pmid} (${pgFmt(paperPicked.edges.length)} edges)`, window.pgPaperKey(paperPicked.pmid)));
    sel.insertBefore(box, sel.children[1] || null);
  }
  // A picked source (papers.js) is listed the same way, for the same reason.
  const sourcePicked = window.pgSourceOf ? window.pgSourceOf() : null;
  if (sourcePicked) {
    const box = document.createElement('optgroup'); box.label = 'Edge source';
    const written = window.pgSourceLabel(sourcePicked.code) || sourcePicked.code;
    box.appendChild(new Option(`${written.length > 60 ? written.slice(0, 59) + '\u2026' : written} (${pgFmt(sourcePicked.edges.length)} edges)`, 'source:' + sourcePicked.code));
    sel.insertBefore(box, sel.children[1] || null);
  }
  const entity = window.pgEntityOf ? window.pgEntityOf() : null;
  sel.value = entity ? entity.kind + ':' + entity.name
    : paperPicked && window.pgState.seedMode === 'subsystem' ? window.pgPaperKey(paperPicked.pmid)
    : window.pgState.seedMode === 'subsystem' ? window.pgState.subsystem : '';
  sel.onchange = () => {
    const st = window.pgState;
    const picked = /^(drug|symptom):(.+)$/.exec(sel.value);
    if (picked) { window.pgSelectEntity(picked[1], picked[2], undefined, true); return; }
    const paper = /^paper:(\d+)$/.exec(sel.value);
    if (paper) { window.pgSelectPaper(paper[1]); return; }
    const source = /^source:(.+)$/.exec(sel.value);
    if (source && window.pgSelectSource) { window.pgSelectSource(source[1]); return; }
    if (sel.value) { st.seedMode = 'subsystem'; st.subsystem = sel.value; } else { st.seedMode = 'node'; }
    window.pgRedraw();
  };
});

// Subsystems and node groups the query names. They are not nodes, so a search for "glycolysis" would otherwise
// return its reactions one by one and never offer the subsystem itself, which the select holds.
// rank 0 is the whole name, 1 its start, 2 anywhere in it.
window.pgFindSubsystems = function (idx, query, most) {
  const q = String(query || '').toLowerCase().trim();
  if (!idx || q.length < 2) return [];
  const words = q.split(/\s+/).filter(Boolean), has = (text) => words.every((word) => text.includes(word));
  const found = [];
  const offer = (key, label, count) => {
    if (!count) return;
    const text = label.toLowerCase();
    const rank = text === q ? 0 : text.startsWith(q) ? 1 : has(text) ? 2 : null;
    if (rank !== null) found.push({ key, label, count, rank });
  };
  for (const [key, list] of idx.subsystems) offer(key, key, list.length);
  for (const group of window.pgAllNodeGroups ? window.pgAllNodeGroups() : []) offer(group.key, group.label, window.pgSubsystemMembers(idx, group.key).length);
  return found.sort((a, b) => a.rank - b.rank || b.count - a.count || (a.label < b.label ? -1 : 1)).slice(0, most);
};
dash.draw('matches', (ul) => {
  ul.replaceChildren();
  const idx = window.pgIndex();
  if (!idx) return;
  const query = window.pgState.query, hits = window.pgFindMatches(idx, query, 24).hits;
  // Study drugs and symptoms are not nodes, so they are matched on their own (entities.js) and listed first.
  const first = window.pgSearchFirst(idx, query);
  // A PubMed number finds the paper whose edges name it, ahead of everything else.
  const paper = window.pgFindPaper ? window.pgFindPaper(query) : null;
  if (paper) {
    const li = document.createElement('li'), btn = document.createElement('button');
    btn.type = 'button'; btn.className = 'pg-match-entity';
    btn.textContent = `PMID ${paper.pmid} · paper`;
    const small = document.createElement('small');
    small.textContent = ` · named by the source of ${pgFmt(paper.edges.length)} edge${paper.edges.length === 1 ? '' : 's'}`;
    btn.appendChild(small);
    btn.setAttribute('data-first', '');
    btn.addEventListener('click', () => window.pgPickFound({ paper: paper.pmid }));
    li.appendChild(btn); ul.appendChild(li);
  }
  for (const group of window.pgFindSubsystems ? window.pgFindSubsystems(idx, query, 3) : []) {
    const li = document.createElement('li'), btn = document.createElement('button');
    btn.type = 'button'; btn.className = 'pg-match-entity';
    btn.textContent = `${group.label} · ${group.key.indexOf('class:') === 0 ? 'node group' : 'subsystem'}`;
    const small = document.createElement('small');
    small.textContent = ` · ${pgFmt(group.count)} node${group.count === 1 ? '' : 's'}, drawn together`;
    btn.appendChild(small);
    btn.addEventListener('click', () => window.pgPickFound({ group: group.key }));
    li.appendChild(btn); ul.appendChild(li);
  }
  for (const hit of window.pgFindEntities ? window.pgFindEntities(query, 8) : []) {
    const li = document.createElement('li'), btn = document.createElement('button'), kind = hit.entity.kind;
    btn.type = 'button'; btn.className = 'pg-match-entity';
    btn.textContent = `${hit.entity.name} · ${kind === 'drug' ? 'study drug' : 'symptom'}`;
    const small = document.createElement('small');
    small.textContent = ' · ' + window.pgEntityCount(hit.entity) + (hit.term ? ` · mapped from "${hit.term}"` : '') + (hit.code ? ` · its HPO id ${hit.code}` : '') + (hit.item ? ` · its questionnaire item, ${hit.item}` : '') + (hit.domain ? ` · its RDoC domain, ${String(hit.domain).replace(/_/g, ' ')}` : '') + (hit.alsoAsked ? ' · one of the two names searched for' : '');
    btn.appendChild(small);
    if (first && first.entity === hit.entity) btn.setAttribute('data-first', '');
    btn.addEventListener('click', () => window.pgPickFound({ entity: hit.entity }));
    li.appendChild(btn); ul.appendChild(li);
  }
  // Nothing matched: the closest names, to be pressed; Enter never picks one.
  if (query.length > 1 && !hits.length && !ul.childElementCount && window.pgClosestNames) for (const near of window.pgClosestNames(idx, query)) {
    const li = document.createElement('li'), btn = document.createElement('button');
    btn.type = 'button'; btn.textContent = near.name + ' · ' + near.kind;
    btn.addEventListener('click', () => window.pgPickFound(near.pick));
    li.appendChild(btn); ul.appendChild(li);
  }
  for (const i of hits) {
    const row = idx.nodes[i];
    const li = document.createElement('li'), btn = document.createElement('button');
    btn.type = 'button';
    btn.textContent = `${row.name}${row.comp && row.type === 'm' ? ' [' + window.pgCompLabel(row.comp) + ']' : ''} · ${typeName[row.type]}`;
    const ev = window.pgEvidenceIndex ? window.pgEvidenceIndex() : null, records = ev ? (ev.byNode.get(i) || []).length : 0;
    if (records) { const mark = document.createElement('small'); mark.textContent = ` · ${pgFmt(records)} symptom record${records === 1 ? '' : 's'}`; btn.appendChild(mark); }
    // A node that matched one of its other names, not its own name or id, says so, so "5-HT2A" finding HTR2A reads plainly.
    const q = query.toLowerCase().trim();
    const other = [row.aliases, row.symbol, row.ensembl, row.uniprot].filter(Boolean).join(' ').toLowerCase();
    if (q.length > 1 && other.includes(q) && !(row.name + ' ' + row.id).toLowerCase().includes(q)) {
      const mark = document.createElement('small'); mark.textContent = ' · matched one of its other names'; btn.appendChild(mark);
    }
    if (row.description) { const small = document.createElement('small'); small.textContent = ' · ' + row.description; btn.appendChild(small); }
    btn.addEventListener('click', () => window.pgPickFound({ node: i }));
    li.appendChild(btn);
    // What Enter picks is always the first in the list.
    if (first && first.node === i) {
      btn.setAttribute('data-first', '');
      // The paper, subsystem, drug and symptom entries stay above the nodes, so the node Enter picks goes first
      // among the nodes rather than above them.
      const tops = Array.from(ul.children).filter((row) => row.firstChild && row.firstChild.classList.contains('pg-match-entity'));
      ul.insertBefore(li, tops.length ? tops[tops.length - 1].nextSibling : ul.firstChild);
    } else ul.appendChild(li);
  }
});
// What Enter picks: a drug or symptom of exactly that name, else a node of exactly that name, else the first in the list.
window.pgSearchFirst = function (idx, query) {
  const paper = window.pgFindPaper ? window.pgFindPaper(query) : null;
  if (paper) return { paper: paper.pmid };
  const entity = window.pgFindEntities ? window.pgFindEntities(query, 1)[0] : null, node = window.pgFindMatches(idx, query, 1).hits[0];
  if (entity && entity.rank === 0) return { entity: entity.entity };
  if (node !== undefined) {
    const row = idx.nodes[node], q = query.toLowerCase().trim();
    if (!entity || row.name.toLowerCase() === q || row.id.toLowerCase() === q) return { node };
  }
  return entity ? { entity: entity.entity } : null;
};
// Picks a search result and puts the list away, so the drawing is not pushed down by it; typing brings it back.
window.pgPickFound = function (found) {
  const idx = window.pgIndex();
  if (!found || !idx) return;
  window.pgState.query = '';
  if (found.paper) window.pgSelectPaper(found.paper);
  else if (found.group) { window.pgState.seedMode = 'subsystem'; window.pgState.subsystem = found.group; window.pgRedraw(); dash.draw('subsystem-select'); }
  else if (found.entity) window.pgSelectEntity(found.entity.kind, found.entity.name);
  else window.pgSelectNode(idx.nodes[found.node].id);
  window.pgMoveToDrawing();
};
// The settings lie between the search box and the drawing, so the page moves to what was found.
window.pgMoveToDrawing = function () {
  const at = Array.from(document.querySelectorAll('#card-entity, #card-paper, #pg-graph-frame')).find((el) => !el.hidden);
  if (!at) return;
  at.scrollIntoView({ behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
  // Focus follows, so a reader who cannot see the page jump is told what was picked and reads on from there.
  if (at.hasAttribute('tabindex')) at.focus({ preventScroll: true });
};

dash.draw('match-count', (el) => {
  const idx = window.pgIndex(), q = window.pgState.query;
  if (q.length < 2) { el.textContent = ''; return; }
  // The search box sits far above the drawing's status line, so a reader who types here is told
  // in this line too that the graph files failed, rather than left with nothing.
  if (!idx) {
    const broken = dash.data('nodes').status === 'error' || dash.data('edges').status === 'error';
    el.textContent = broken ? 'The graph files could not load, so nothing can be searched. Reloading the page may help.' : 'Loading the graph files; the search answers once they are here.';
    return;
  }
  const say = (text) => { el.textContent = text; };
  const found = window.pgFindMatches(idx, q, 24), named = window.pgFindEntities ? window.pgFindEntities(q, 8).length : 0;
  // A PubMed number is answered on its own, since nothing else in the graph carries that number.
  const paperHit = window.pgFindPaper ? window.pgFindPaper(q) : null;
  if (paperHit) { say(`PMID ${paperHit.pmid} is named by the source of ${pgFmt(paperHit.edges.length)} edge${paperHit.edges.length === 1 ? '' : 's'}, over ${pgFmt(paperHit.nodes.size)} nodes. Picking it draws those nodes and lists the edges.`); return; }
  // A gene and its protein (and sometimes a metabolite) share one name, so a reader who types a symbol is told that
  // the name belongs to more than one node here rather than wondering why a protein was picked.
  const typed = String(q || '').toLowerCase().trim();
  const exact = found.hits.filter((i) => String(idx.nodes[i].name).toLowerCase() === typed);
  const sameName = exact.length > 1 ? ` That name belongs to ${pgFmt(exact.length)} nodes here, ${(() => {
    const kinds = Array.from(new Set(exact.map((i) => typeName[idx.nodes[i].type])));
    return kinds.length > 1 ? kinds.slice(0, -1).join(', ') + ' and ' + kinds[kinds.length - 1] : kinds[0] + ' nodes';
  })()}, all listed below.` : '';
  // A subsystem or node group of that name can be drawn whole, which the node hits do not say.
  const groups = window.pgFindSubsystems ? window.pgFindSubsystems(idx, q, 3) : [];
  const groupNote = groups.length ? ` ${groups.length === 1 ? 'A subsystem or node group of that name holds' : 'Subsystems or node groups of that name hold'} ${groups.map((g) => pgFmt(g.count)).join(' and ')} nodes, which can be drawn together: ${groups.map((g) => g.label).join(', ')}.` : '';
  // The drugs and symptoms come from two files of their own, so the line says when those are missing.
  const files = window.pgEntityFilesState ? window.pgEntityFilesState() : 'ok';
  // Why a drug or a symptom may be missing from the hits comes first, since a reader who stops at "No match"
  // would otherwise take the search as the answer.
  const fileNote = files === 'error' ? 'The study drugs and symptoms could not be searched: their files did not load. ' : files === 'loading' ? 'The study drugs and symptoms are still loading. ' : '';
  const about = sameName + groupNote;
  say(fileNote + ((found.total === 0 && named ? (window.pgFindEntities(q, 8).every((hit) => hit.alsoAsked) ? 'No one name holds every word. Each of these matches a part of the search; pick one and the other is in its tables.'
      : `${named} match${named > 1 ? 'es' : ''} among the study drugs and symptoms. These are not nodes themselves: picking one draws the nodes it is tied to and lists its records.`)
    : found.total === 0 ? 'No drug, symptom or node matches every word of that search. Study drugs go by their generic names.' + (window.pgClosestNames && window.pgClosestNames(idx, q).length ? ' The closest names:' : '')
    : found.total > found.hits.length ? `${pgFmt(found.total)} nodes match; the first ${found.hits.length} are listed, name matches first. Add a word to narrow it.`
    : `${pgFmt(found.total)} ${found.total > 1 ? 'nodes match' : 'node matches'}.`) + about));
});

// Relation filter: one box per relation the edge file uses, so a release's new relations get their own box.
dash.draw('relation-filters', (el) => {
  const idx = window.pgIndex(), st = window.pgState;
  if (!idx) return;
  const counts = new Map();
  for (const code of idx.rel) counts.set(code, (counts.get(code) || 0) + 1);
  const key = Array.from(counts.keys()).sort().join('|') + '#' + (dash.data('edge_codes') || {}).status;
  if (el.dataset.key === key) return;
  el.dataset.key = key;
  el.classList.remove('dash-skeleton');
  el.replaceChildren();
  for (const [code] of Array.from(counts.entries()).sort((a, b) => b[1] - a[1])) {
    const label = document.createElement('label');
    const box = document.createElement('input'); box.type = 'checkbox'; box.value = code; box.checked = !st.relsOff.has(code);
    box.addEventListener('change', () => { box.checked ? st.relsOff.delete(code) : st.relsOff.add(code); window.pgRedraw(); });
    const swatch = document.createElement('span'); swatch.className = 'pg-swatch' + (code === 'T-' ? ' pg-dashed' : '');
    swatch.style.background = window.pgColors.rel[code]; swatch.style.borderColor = window.pgColors.rel[code];
    const count = document.createElement('span'); count.className = 'pg-rel-n'; count.textContent = pgFmt(counts.get(code));
    label.append(box, swatch, window.pgRelLabel(code), count);
    // "only" keeps this one edge type and switches every other off.
    const only = document.createElement('button'); only.type = 'button'; only.className = 'pg-rel-only'; only.textContent = 'only';
    only.setAttribute('aria-label', 'Show only ' + window.pgRelLabel(code) + ' edges');
    only.addEventListener('click', () => {
      st.relsOff = new Set(Array.from(counts.keys()).filter((c) => c !== code));
      el.querySelectorAll('input[type="checkbox"]').forEach((b) => { b.checked = !st.relsOff.has(b.value); });
      window.pgRedraw();
    });
    const item = document.createElement('span'); item.className = 'pg-rel-item';
    item.append(label, only);
    el.appendChild(item);
  }
  const all = document.createElement('button'); all.type = 'button'; all.className = 'pg-rel-only'; all.textContent = 'Show every edge type';
  all.addEventListener('click', () => {
    st.relsOff = new Set();
    el.querySelectorAll('input[type="checkbox"]').forEach((b) => { b.checked = true; });
    window.pgRedraw();
  });
  el.appendChild(all);
});

// Which graph the attached files hold, from the graph_info dataset (one row per key).
window.pgGraphInfo = function (key) {
  const res = dash.data('graph_info');
  if (!res || res.status !== 'ok') return '';
  const row = res.data.find((r) => r.key === key);
  return row ? row.value : '';
};
dash.draw('graph-version', (el) => {
  const field = el.getAttribute('data-info') || 'version';
  const value = window.pgGraphInfo(field);
  el.classList.toggle('dash-skeleton', !value);
  el.textContent = value || '—';
});
