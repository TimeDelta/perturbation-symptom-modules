// Brain cell-class expression of the picked node, from the cell_classes dataset: raw HPA 26.0 single-nucleus nCPM,
// pooled into the 17 classes of the model's brain-expression descriptors (cell_class_key says which HPA cell types
// each class pools). Genes, proteins and reactions carry values; other node types have no row.
(function () {
  let cache = { data: null, map: null };
  const rowOf = (i) => {
    const res = dash.data('cell_classes');
    if (!res || res.status !== 'ok') return null;
    if (cache.data !== res.data) {
      const map = new Map();
      for (const row of res.data) map.set(+row.i, row);
      cache = { data: res.data, map };
    }
    return cache.map.get(+i) || null;
  };
  const pooledOf = () => {
    const res = dash.data('cell_class_key'), map = new Map();
    if (res && res.status === 'ok') for (const row of res.data) map.set(row.csv_column, row.hpa_cell_types_pooled || '');
    return map;
  };
  const className = (column) => (column === 'ependymal_choroid' ? 'ependymal and choroid plexus' : column.replace(/_/g, ' '));
  const nCPM = d3.format(',.1f');

  dash.draw('node-cells', (el) => {
    el.replaceChildren();
    // The cell-class file (about 4 MB) is read only once a node is picked, so it does not slow the page's opening.
    const idx = window.pgIndex(), st = window.pgState;
    const i = idx && st.seedMode === 'node' ? idx.byId.get(st.seedId) : undefined;
    if (idx && i === undefined) { el.classList.remove('dash-skeleton'); el.textContent = 'Pick a gene, protein or reaction to see its brain cell-class expression.'; return; }
    const res = idx ? dash.data('cell_classes') : null;
    el.classList.toggle('dash-skeleton', !idx || !res || res.status === 'loading');
    if (res && res.status === 'error') { el.textContent = 'The cell-class file could not load.'; return; }
    if (!idx || !res || res.status !== 'ok') { el.textContent = '—'; return; }
    const node = idx.nodes[i], row = rowOf(i);
    if (!row && (node.type === 'g' || node.type === 'p' || node.type === 'r')) { el.textContent = `The cell-class file has no row for this ${typeName[node.type]}.`; return; }
    if (!row) { el.textContent = `A ${typeName[node.type]} node has no cell-class values: only genes, proteins and reactions carry them.`; return; }
    const columns = (res.columns || Object.keys(row)).filter((c) => c !== 'i' && c !== 'id' && c !== 'type');
    const bars = columns.map((c) => ({ c, v: row[c] === null || row[c] === '' || row[c] === undefined ? null : +row[c] }))
      .filter((d) => d.v !== null && Number.isFinite(d.v)).sort((a, b) => b.v - a.v);
    if (!bars.length) {
      el.textContent = node.type === 'r' ? 'No values: none of the genes in this reaction’s gene rule has HPA single-nucleus data, or it has no gene rule.'
        : node.type === 'p' ? 'No values: the HPA single-nucleus brain data has no row for the gene that encodes this protein.'
        : 'No values: the HPA single-nucleus brain data has no row for this gene.';
      return;
    }
    const pooled = pooledOf(), width = el.clientWidth || 360, barH = 14, gap = 5, top = 4;
    const svg = d3.select(el).append('svg').attr('width', width).attr('role', 'img')
      .attr('aria-label', `Bar chart of ${node.name}'s expression in each of ${bars.length} brain cell classes, in nCPM`);
    const probe = svg.append('text').style('font-size', 'var(--cds-font-size-caption)');
    let labelW = 0, valueW = 0;
    bars.forEach((d) => { probe.text(className(d.c)); labelW = Math.max(labelW, probe.node().getComputedTextLength()); probe.text(nCPM(d.v)); valueW = Math.max(valueW, probe.node().getComputedTextLength()); });
    probe.remove();
    const left = Math.min(labelW + 10, width * 0.45), right = valueW + 10;
    svg.attr('height', top + bars.length * (barH + gap));
    const x = d3.scaleLinear().domain([0, d3.max(bars, (d) => d.v) || 1]).range([0, Math.max(10, width - left - right)]);
    const tip = pgChartTip(el);
    const g = svg.selectAll('g').data(bars).join('g').attr('transform', (d, k) => `translate(0,${top + k * (barH + gap)})`);
    g.append('text').attr('x', left - 8).attr('y', barH / 2).attr('dy', '0.35em').attr('text-anchor', 'end').text((d) => className(d.c));
    g.append('rect').attr('x', left).attr('height', barH).attr('rx', 2).attr('width', (d) => Math.max(d.v > 0 ? 1 : 0, x(d.v))).style('fill', window.pgColors.type[node.type]);
    g.append('text').attr('x', (d) => left + x(d.v) + 4).attr('y', barH / 2).attr('dy', '0.35em').text((d) => nCPM(d.v));
    g.append('rect').attr('width', width).attr('height', barH + gap).attr('y', -gap / 2).style('fill', 'transparent')
      .on('pointermove', (ev, d) => tip.show(ev, `${className(d.c)}: ${nCPM(d.v)} nCPM`, [pooled.get(d.c) ? 'Largest over the HPA cell types ' + pooled.get(d.c) : '']
        .concat(d.c === 'purkinje_neuron' ? ['With 31 more nuclei of atlas cluster 314 on HPA’s scale: not a value HPA publishes'] : []).filter(Boolean)))
      .on('pointerleave', () => tip.hide());
    // The node file's own largest cell-class value, where it is larger than the largest of these 17 classes.
    const stored = node.cell_ncpm === '' || node.cell_ncpm === undefined ? NaN : +node.cell_ncpm;
    if (Number.isFinite(stored) && stored > bars[0].v * 1.0001 + 1e-6) {
      const p = document.createElement('p'); p.className = 'pg-muted';
      p.textContent = `The node file stores ${nCPM(stored)} nCPM as this node’s largest cell-class value (cell_class_ncpm_max), more than the largest of these 17 brain classes (${nCPM(bars[0].v)}, ${className(bars[0].c)}).`;
      el.appendChild(p);
    }
  });
})();
