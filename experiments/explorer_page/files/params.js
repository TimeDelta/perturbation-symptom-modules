// Parameter charts: worked out from the node and edge files and the edge prior table.
dash.calc('brain_tpm_bins', {
  title: 'Genes by brain TPM',
  description: 'Gene nodes counted in bins a quarter of a decade wide of the largest GTEx median TPM over brain tissues (TPM + 0.01 on a log scale).',
  inputs: ['nodes'],
  fn: (nodes) => {
    const width = 0.25, lo = -2, counts = new Map();
    for (const row of nodes) {
      if (row.type !== 'g' || row.brain_tpm === '' || row.brain_tpm === null || row.brain_tpm === undefined) continue;
      const x = Math.log10(+row.brain_tpm + 0.01);
      const b = Math.floor((x - lo) / width);
      counts.set(b, (counts.get(b) || 0) + 1);
    }
    return Array.from(counts.keys()).sort((a, b) => a - b).map((b) => ({ log10_lo: +(lo + b * width).toFixed(2), log10_hi: +(lo + (b + 1) * width).toFixed(2), count: counts.get(b) }));
  },
});
dash.calc('degree_bins', {
  title: 'Nodes by degree',
  description: 'Nodes of each type counted in bins of degree k from 2^j up to 2^(j+1).',
  inputs: ['nodes'],
  fn: (nodes) => {
    const names = new Proxy({ m: 'metabolite', r: 'reaction', g: 'gene', p: 'protein', e: 'Reactome complex or set', v: 'membrane potential', d: 'drug', a: 'allele' }, { get: (t, code) => t[code] || String(code) }), counts = new Map();
    for (const row of nodes) {
      const k = +row.degree;
      if (!(k >= 1)) continue;
      const j = Math.floor(Math.log2(k)), key = row.type + ':' + j;
      counts.set(key, (counts.get(key) || 0) + 1);
    }
    return Array.from(counts.entries()).map(([key, count]) => {
      const [type, j] = key.split(':');
      return { type: names[type], k_lo: 2 ** +j, k_hi: 2 ** (+j + 1), count };
    }).sort((a, b) => (a.type < b.type ? -1 : a.type > b.type ? 1 : a.k_lo - b.k_lo));
  },
});
dash.calc('reaction_flags', {
  title: 'Reaction properties',
  description: 'Reaction nodes that are reversible, that are transport reactions, and that have no catalysed-by edge (in the v5 graph a catalysis edge comes from a protein or a Reactome complex or set, not from a gene, for 23,897 of 23,919; the other 22 start at a gene).',
  inputs: ['nodes', 'edges'],
  fn: (nodes, edges) => {
    const reactions = nodes.filter((row) => row.type === 'r');
    const withGene = new Set();
    for (const row of edges) if (row.r === 'C') { withGene.add(+row.s); withGene.add(+row.t); }
    const total = reactions.length;
    const rows = [
      { property: 'reversible', count: reactions.filter((row) => row.reversible === '1').length },
      { property: 'transport', count: reactions.filter((row) => row.transport === '1').length },
      { property: 'no catalyst edge', count: reactions.filter((row) => !withGene.has(+row.i)).length },
    ];
    return rows.map((row) => ({ ...row, share: total ? row.count / total : 0 }));
  },
});

// A tooltip kept inside a chart's own box.
function pgChartTip(el) {
  let tip = el.querySelector('.pg-tip');
  if (!tip) { tip = document.createElement('div'); tip.className = 'pg-tip'; tip.hidden = true; el.appendChild(tip); }
  return {
    show(ev, title, lines) {
      const b = document.createElement('b'); b.textContent = title;
      tip.replaceChildren(b, ...lines.map((t) => { const s = document.createElement('span'); s.textContent = t; return s; }));
      tip.hidden = false;
      const box = el.getBoundingClientRect();
      let x = ev.clientX - box.left + 12, y = ev.clientY - box.top + 12;
      if (x + 220 > box.width) x = Math.max(4, x - 232);
      tip.style.left = x + 'px'; tip.style.top = y + 'px';
    },
    hide() { tip.hidden = true; },
  };
}
function pgChartStart(el, res, ariaLabel) {
  el.classList.toggle('dash-skeleton', res.status === 'loading');
  el.replaceChildren();
  if (res.status === 'error') { el.textContent = 'This chart could not load its data.'; return null; }
  if (res.status !== 'ok' || !res.data || !res.data.length) { el.textContent = '—'; return null; }
  const width = el.clientWidth || 320;
  const svg = d3.select(el).append('svg').attr('width', width).attr('role', 'img').attr('aria-label', ariaLabel);
  return { svg, width };
}

dash.draw('edge-priors', (el) => {
  const res = dash.data('edge_priors');
  const started = pgChartStart(el, res, 'Bar chart of prior probability and unit strength for each edge evidence tier');
  if (!started) return;
  const { svg, width } = started;
  const rows = res.data.map((r) => ({ label: `${String(r.family).replace(/_/g, ' ')} · ${String(r.kind).replace(/_/g, ' ')}`, p: +r.prior_probability, w: +r.unit_strength, note: r.note }));
  const probe = svg.append('text').style('font-size', 'var(--cds-font-size-caption)');
  const measure = (s) => { probe.text(s); return probe.node().getComputedTextLength(); };
  let labelW = 0;
  rows.forEach((r) => { labelW = Math.max(labelW, measure(r.label)); });
  const left = Math.min(labelW + 10, width * 0.55), right = 40, barH = 10, lineH = 13;
  rows.forEach((r) => { // wrap a label that would not fit left of the bars onto further lines, keeping every word
    r.wrapped = window.pgWrapText(measure, r.label, left - 12);
    r.lines = r.wrapped.lines;
  });
  probe.remove();
  const series = [{ key: 'p', name: 'prior probability p', colour: dash.colors[0] }, { key: 'w', name: 'unit strength w', colour: dash.colors[1] }];
  // The legend runs across the whole width, on as many rows as it needs, above the bars.
  const legend = svg.append('g').attr('transform', 'translate(0,10)');
  const legendRows = window.pgFlowLegend(legend, series.map((s) => ({ text: s.name, draw: (g) => { g.append('rect').attr('width', 10).attr('height', 8).attr('y', -6).style('fill', s.colour); return 10; } })), 0, width, 16);
  const top = 8 + legendRows * 16;
  const rowH = Math.max(34, d3.max(rows, (r) => r.lines.length) * lineH + 8);
  const height = top + rows.length * rowH + 24;
  svg.attr('height', height);
  const x = d3.scaleLinear().domain([0, 1]).range([left, width - right]);
  svg.append('g').attr('transform', `translate(0,${height - 20})`).call(d3.axisBottom(x).ticks(5).tickSize(-rows.length * rowH)).call((g) => g.selectAll('.tick line').style('stroke', 'var(--cds-chart-grid)')).call((g) => g.select('.domain').remove());
  const tip = pgChartTip(el);
  const g = svg.selectAll('g.pg-row').data(rows).join('g').attr('class', 'pg-row').attr('transform', (r, i) => `translate(0,${top + i * rowH})`);
  g.append('text').attr('text-anchor', 'end').each(function (r) { // one line per wrapped piece, centred on the two bars
    r.lines.forEach((line, k) => d3.select(this).append('tspan').attr('x', left - 8)
      .attr('y', barH + 2 + (k - (r.lines.length - 1) / 2) * lineH).attr('dy', '0.35em').text(line));
    if (r.wrapped.cut) d3.select(this).append('title').text(r.label);
  });
  series.forEach((s, j) => {
    g.append('rect').attr('x', left).attr('y', j * (barH + 4)).attr('height', barH).attr('rx', 2).attr('width', (r) => x(r[s.key]) - left).style('fill', s.colour);
    g.append('text').attr('x', (r) => x(r[s.key]) + 3).attr('y', j * (barH + 4) + barH / 2).attr('dy', '0.35em').text((r) => r[s.key]);
  });
  g.append('rect').attr('x', 0).attr('width', width).attr('height', rowH - 4).style('fill', 'transparent')
    .on('pointermove', (ev, r) => tip.show(ev, r.label, [`p = ${r.p}`, `w = ${r.w}`, r.note.length > 160 ? r.note.slice(0, 159) + '…' : r.note]))
    .on('pointerleave', () => tip.hide())
    // The pointer's note is cut at 160 characters, and these notes carry the reason for the tier, so each row also
    // holds its whole note where a reader can take it in: as the row's own title, and in the list below the chart.
    .append('title').text((r) => `${r.label}: p = ${r.p}, w = ${r.w}. ${r.note}`);
  const panel = el.appendChild(document.createElement('details'));
  panel.className = 'pg-muted';
  panel.style.marginTop = '6px';
  const head = panel.appendChild(document.createElement('summary'));
  head.style.cursor = 'pointer';
  head.textContent = 'What each tier is, in full';
  for (const r of rows) {
    const para = panel.appendChild(document.createElement('p'));
    para.style.margin = '0 0 6px';
    const lead = para.appendChild(document.createElement('b'));
    lead.textContent = `${r.label} · p = ${r.p} · w = ${r.w}. `;
    para.appendChild(document.createTextNode(r.note));
  }
});

dash.draw('tpm-hist', (el) => {
  const res = dash.data('brain_tpm_bins');
  const started = pgChartStart(el, res, 'Histogram of genes by largest brain median TPM, log scale');
  if (!started) return;
  const { svg, width } = started;
  const rows = res.data, height = 230, m = { l: 44, r: 12, t: 22, b: 40 };
  svg.attr('height', height);
  const x = d3.scaleLinear().domain([-2, d3.max(rows, (r) => r.log10_hi)]).range([m.l, width - m.r]);
  const y = d3.scaleLinear().domain([0, d3.max(rows, (r) => r.count)]).nice().range([height - m.b, m.t]);
  const tpmLabel = (v) => (v <= -2 ? '0' : d3.format('~s')(10 ** v));
  svg.append('g').attr('transform', `translate(0,${height - m.b})`).call(d3.axisBottom(x).tickValues(d3.range(-2, Math.floor(x.domain()[1]) + 1)).tickFormat(tpmLabel));
  svg.append('g').attr('transform', `translate(${m.l},0)`).call(d3.axisLeft(y).ticks(4).tickFormat(d3.format('~s')));
  svg.append('text').attr('class', 'pg-axis-label').attr('x', (m.l + width - m.r) / 2).attr('y', height - 6).attr('text-anchor', 'middle').text('TPM (log scale, + 0.01)');
  const axisLabelW = svg.append('text').attr('class', 'pg-axis-label').attr('x', m.l).attr('y', 12).text('genes N').node().getComputedTextLength();
  const tip = pgChartTip(el);
  svg.append('g').selectAll('rect').data(rows).join('rect')
    .attr('x', (r) => x(r.log10_lo) + 0.5).attr('width', (r) => Math.max(1, x(r.log10_hi) - x(r.log10_lo) - 1))
    .attr('y', (r) => y(r.count)).attr('height', (r) => y(0) - y(r.count)).style('fill', window.pgColors.type.g)
    .on('pointermove', (ev, r) => tip.show(ev, `${d3.format(',')(r.count)} genes`, [`TPM from ${d3.format('~g')(Math.max(0, 10 ** r.log10_lo - 0.01))} to ${d3.format('~g')(10 ** r.log10_hi - 0.01)}`]))
    .on('pointerleave', () => tip.hide());
  const one = Math.log10(1.01);
  svg.append('line').attr('class', 'pg-ref').attr('x1', x(one)).attr('x2', x(one)).attr('y1', m.t).attr('y2', height - m.b);
  svg.append('text').attr('x', x(one) + 4).attr('y', m.t + 10).text('1 TPM');
  const idx = window.pgIndex(), st = window.pgState;
  const i = idx && st.seedMode === 'node' ? idx.byId.get(st.seedId) : undefined;
  const picked = i === undefined ? null : idx.nodes[i];
  if (picked && picked.type === 'g' && picked.brain_tpm !== '') {
    const px = x(Math.log10(+picked.brain_tpm + 0.01));
    svg.append('line').attr('class', 'pg-mark').attr('x1', px).attr('x2', px).attr('y1', m.t).attr('y2', height - m.b);
    const label = svg.append('text').attr('y', 12).text(`${picked.name} ${d3.format(',.3~f')(+picked.brain_tpm)}`);
    const w = label.node().getComputedTextLength(), afterAxisLabel = m.l + axisLabelW + 10;
    label.attr('x', Math.max(afterAxisLabel, Math.min(px - w / 2, width - m.r - w)));
  }
});

dash.draw('degree-hist', (el) => {
  const res = dash.data('degree_bins');
  const started = pgChartStart(el, res, 'Log-log plot of node counts by degree for each node type');
  if (!started) return;
  const { svg, width } = started;
  const rows = res.data, m = { l: 44, r: 12, t: 22, b: 40 };
  const typeCode = Object.fromEntries(window.pgTypeOrder.map((code) => [typeName[code], code]));
  const groups = d3.group(rows, (r) => r.type);
  // The node-type key, one coloured name per type, on as many rows as the width needs; the plot starts below it.
  const legend = svg.append('g').attr('transform', 'translate(0,12)');
  const legendRows = window.pgFlowLegend(legend, Array.from(groups.keys()).map((type) => ({ text: type, colour: window.pgColors.type[typeCode[type]],
    draw: (g) => { g.append('circle').attr('cx', 4).attr('cy', -3).attr('r', 3).style('fill', window.pgColors.type[typeCode[type]]); return 8; } })), 0, width - m.r, 15);
  m.t = 16 + legendRows * 15 + 14;
  const height = 190 + m.t;
  svg.attr('height', height);
  const x = d3.scaleLog().domain([1, d3.max(rows, (r) => r.k_hi)]).range([m.l, width - m.r]);
  const y = d3.scaleLog().domain([1, d3.max(rows, (r) => r.count)]).nice().range([height - m.b, m.t]);
  svg.append('g').attr('transform', `translate(0,${height - m.b})`).call(d3.axisBottom(x).ticks(width < 360 ? 3 : 5, '~s'));
  svg.append('g').attr('transform', `translate(${m.l},0)`).call(d3.axisLeft(y).ticks(4, '~s'));
  svg.append('text').attr('class', 'pg-axis-label').attr('x', (m.l + width - m.r) / 2).attr('y', height - 6).attr('text-anchor', 'middle').text('degree k');
  svg.append('text').attr('class', 'pg-axis-label').attr('x', m.l).attr('y', m.t - 6).text('N(k)');
  const tip = pgChartTip(el);
  for (const [type, list] of groups) {
    const colour = window.pgColors.type[typeCode[type]];
    const cx = (r) => x(Math.sqrt(r.k_lo * r.k_hi));
    svg.append('path').datum(list).attr('d', d3.line().x(cx).y((r) => y(r.count))).style('fill', 'none').style('stroke', colour).attr('stroke-width', 1.5);
    svg.append('g').selectAll('circle').data(list).join('circle').attr('cx', cx).attr('cy', (r) => y(r.count)).attr('r', 3).style('fill', colour)
      .on('pointermove', (ev, r) => tip.show(ev, `${d3.format(',')(r.count)} ${type} nodes`, [`k from ${r.k_lo} to ${r.k_hi - 1}`]))
      .on('pointerleave', () => tip.hide());
  }
  // The bins start at one edge, so a node with none falls in no bin and the points add up to less than the graph's
  // node count. Counted here from the node file, so it follows a rebuild rather than standing as a figure.
  const idx = window.pgIndex();
  if (idx) {
    const none = idx.nodes.filter((row) => String(row.degree || '').trim() === '' || +row.degree === 0);
    if (none.length) {
      const kinds = Array.from(new Set(none.map((row) => typeName[row.type])));
      const note = document.createElement('p');
      note.className = 'pg-muted';
      note.style.margin = '4px 0 0';
      note.textContent = `${d3.format(',')(none.length)} ${kinds.join(' and ')} node${none.length === 1 ? '' : 's'} in the graph have no edge at all, so they fall in no bin here.`;
      el.appendChild(note);
    }
  }
});

dash.draw('reaction-flags', (el) => {
  const res = dash.data('reaction_flags');
  const started = pgChartStart(el, res, 'Bar chart of reaction counts that are reversible, transport or without a catalyst edge');
  if (!started) return;
  const { svg, width } = started;
  const rows = res.data, barH = 22, gap = 8, right = 110;
  const probe = svg.append('text').style('font-size', 'var(--cds-font-size-caption)');
  const left = Math.min(d3.max(rows, (r) => { probe.text(r.property); return probe.node().getComputedTextLength(); }) + 12, width * 0.4);
  probe.remove();
  svg.attr('height', rows.length * (barH + gap));
  const x = d3.scaleLinear().domain([0, 1]).range([0, Math.max(10, width - left - right)]);
  const g = svg.selectAll('g').data(rows).join('g').attr('transform', (r, i) => `translate(0,${i * (barH + gap)})`);
  g.append('text').attr('x', left - 8).attr('y', barH / 2).attr('dy', '0.35em').attr('text-anchor', 'end').text((r) => r.property);
  g.append('rect').attr('x', left).attr('height', barH).attr('rx', 3).attr('width', x(1)).style('fill', 'var(--cds-chart-grid)');
  g.append('rect').attr('x', left).attr('height', barH).attr('rx', 3).attr('width', (r) => x(r.share)).style('fill', window.pgColors.type.r);
  g.append('text').attr('x', left + x(1) + 6).attr('y', barH / 2).attr('dy', '0.35em').text((r) => `${d3.format(',')(r.count)} (${d3.format('.0%')(r.share)})`);
  window.pgOpenableRows(svg, g, (r) => `Reactions ${r.property}: ${d3.format(',')(r.count)} (${d3.format('.0%')(r.share)}). Opens a breakdown.`);
});
