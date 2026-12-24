// Label filters and the SVG download for the neighbourhood drawing.
// The filters choose which drawn nodes carry a name, with the same kinds of rule that choose which nodes are drawn
// (node kind as in the shape legend, compartment as in the compartment buttons, hops from the picked node, currency
// metabolites, brain-expressed genes, a most-labels limit), but apart from them: a node can be drawn without its name.
// With no kind or compartment picked, every kind and compartment passes. 'Show labels' still turns every name off, and
// the picked node (in node mode) always keeps its name.
// The download writes the whole drawing as it stands, with these labels, to an SVG file (the downloads capability).
window.pgState.labelFilter = window.pgState.labelFilter || { which: 'auto', kinds: new Set(), comps: new Set(), hops: 'any', max: 0, noCurrency: false, brainOnly: false, overlap: false };
// Picks kept as plain lists (a saved view, say) become sets again.
for (const key of ['kinds', 'comps']) if (!(window.pgState.labelFilter[key] instanceof Set)) window.pgState.labelFilter[key] = new Set(Array.isArray(window.pgState.labelFilter[key]) ? window.pgState.labelFilter[key] : []);

// The picked node keeps its name whatever the filters say (not in subsystem mode or with "All nodes", where every
// drawn node can be a picked one).
window.pgLabelForced = function (d) {
  const st = window.pgState;
  return !!d.seed && !d.group && st.seedMode === 'node' && !(window.pgIsAllNodes && window.pgIsAllNodes(st));
};
window.pgLabelPasses = function (d, auto) {
  const f = window.pgState.labelFilter;
  if (window.pgLabelForced(d)) return true;
  if (f.which !== 'all' && !auto) return false;
  const rows = d.memberRows || [d.row];
  if (f.kinds.size && !rows.some((row) => f.kinds.has(row.type + '|*') || f.kinds.has(row.type + '|' + window.pgShapeKey(row)))) return false;
  if (f.comps.size && !f.comps.has(window.pgFocusOf(d))) return false;
  if (f.hops !== 'any' && Number.isFinite(d.hop) && d.hop > +f.hops) return false;
  if (f.noCurrency && rows.every((row) => row.currency === '1')) return false;
  if (f.brainOnly && rows.every((row) => row.type === 'g') && !rows.some((row) => row.brain === '1')) return false;
  return true;
};
// Labels come in this order wherever there are too many: the picked node, then groups by size, then nodes by degree.
window.pgLabelRank = (a, b) => (b.seed - a.seed) || ((b.count || 0) - (a.count || 0)) || ((+b.row.degree) - (+a.row.degree));
// Given the drawn nodes and the drawing's own rule for which carry a name, returns the test for one node.
window.pgLabelPicker = function (nodes, auto) {
  const f = window.pgState.labelFilter;
  let chosen = nodes.filter((d) => window.pgLabelPasses(d, auto(d)));
  if (f.max > 0 && chosen.length > f.max) {
    const forced = chosen.filter(window.pgLabelForced), rest = chosen.filter((d) => !window.pgLabelForced(d)).sort(window.pgLabelRank);
    chosen = forced.concat(rest.slice(0, Math.max(0, f.max - forced.length)));
  }
  const set = new Set(chosen);
  return (d) => set.has(d);
};

(function () {
  const st = window.pgState, f = st.labelFilter;
  const apply = () => { dash.draw('label-kinds'); dash.draw('label-comps'); dash.draw('graph'); };
  window.pgLabelPanelRedraw = () => { dash.draw('label-kinds'); dash.draw('label-comps'); };
  const each = (sel, fn) => document.querySelectorAll(sel).forEach(fn);
  const sync = () => {
    each('#pg-label-which', (el) => { el.value = f.which; });
    each('#pg-label-hops', (el) => { el.value = f.hops; });
    each('#pg-label-max', (el) => { el.value = f.max > 0 ? String(f.max) : ''; });
    each('#pg-label-currency', (el) => { el.checked = f.noCurrency; });
    each('#pg-label-brain', (el) => { el.checked = f.brainOnly; });
    each('#pg-label-overlap', (el) => { el.checked = f.overlap; });
  };
  each('#pg-label-which', (el) => el.addEventListener('change', () => { f.which = el.value; apply(); }));
  each('#pg-label-hops', (el) => el.addEventListener('change', () => { f.hops = el.value; apply(); }));
  each('#pg-label-max', (el) => el.addEventListener('change', () => {
    const n = Math.round(+el.value);
    f.max = el.value.trim() === '' || !(n > 0) ? 0 : n;
    el.value = f.max > 0 ? String(f.max) : '';
    apply();
  }));
  each('#pg-label-currency', (el) => el.addEventListener('change', () => { f.noCurrency = el.checked; apply(); }));
  each('#pg-label-brain', (el) => el.addEventListener('change', () => { f.brainOnly = el.checked; apply(); }));
  each('#pg-label-overlap', (el) => el.addEventListener('change', () => { f.overlap = el.checked; apply(); }));
  each('#pg-label-clear', (el) => el.addEventListener('click', () => {
    Object.assign(f, { which: 'auto', hops: 'any', max: 0, noCurrency: false, brainOnly: false, overlap: false });
    f.kinds.clear(); f.comps.clear(); sync(); apply();
  }));
  sync();

  // ---- Chips: the node kinds and compartments in the drawing, with counts (a picked one stays listed when absent) ----
  const classLabel = (type, key) => {
    const list = type === 'm' ? window.pgMetaboliteClassList : type === 'r' ? window.pgReactionClassList
      : type === 'g' || type === 'p' ? window.pgGeneClassList : window.pgOtherClassList;
    const entry = (list || []).find((c) => c.key === key);
    return entry ? entry.label : key;
  };
  const chip = (text, n, pressed, onClick, colour) => {
    const btn = document.createElement('button');
    btn.type = 'button'; btn.setAttribute('aria-pressed', String(pressed));
    if (colour) { const dot = document.createElement('i'); dot.className = 'pg-comp-swatch'; dot.style.background = colour; dot.style.borderColor = colour; btn.append(dot); }
    btn.append(text + ' ');
    const count = document.createElement('small'); count.textContent = pgFmt(n); btn.append(count);
    btn.addEventListener('click', onClick);
    return btn;
  };
  const drawnNodes = () => (window.pgExportState && window.pgExportState.nodes) || [];
  dash.draw('label-kinds', (el) => {
    el.replaceChildren();
    const byType = new Map();
    for (const d of drawnNodes()) {
      for (const row of d.memberRows || [d.row]) {
        if (!row) continue;
        const key = window.pgShapeKey(row);
        if (!byType.has(row.type)) byType.set(row.type, new Map());
        byType.get(row.type).set(key, (byType.get(row.type).get(key) || 0) + 1);
      }
    }
    for (const k of f.kinds) {
      const [type, key] = k.split('|');
      if (!byType.has(type)) byType.set(type, new Map());
      if (key !== '*' && !byType.get(type).has(key)) byType.get(type).set(key, 0);
    }
    if (!byType.size) { el.textContent = 'Nothing is drawn yet.'; return; }
    const known = Object.keys(typeName);
    const order = known.filter((t) => byType.has(t)).concat(Array.from(byType.keys()).filter((t) => !known.includes(t)));
    const toggle = (k) => () => { if (f.kinds.has(k)) f.kinds.delete(k); else f.kinds.add(k); apply(); };
    for (const type of order) {
      const classes = byType.get(type), total = Array.from(classes.values()).reduce((s, n) => s + n, 0);
      const row = document.createElement('div'); row.className = 'pg-label-kind-row';
      const head = chip('Every ' + (typeName[type] || type), total, f.kinds.has(type + '|*'), toggle(type + '|*'));
      head.classList.add('pg-label-head');
      row.append(head);
      for (const [key, n] of Array.from(classes).sort((a, b) => b[1] - a[1])) row.append(chip(classLabel(type, key), n, f.kinds.has(type + '|' + key), toggle(type + '|' + key)));
      el.append(row);
    }
  });
  dash.draw('label-comps', (el) => {
    el.replaceChildren();
    const counts = new Map();
    for (const d of drawnNodes()) { const c = window.pgFocusOf(d); counts.set(c, (counts.get(c) || 0) + (d.group ? d.count : 1)); }
    for (const c of f.comps) if (!counts.has(c)) counts.set(c, 0);
    if (!counts.size) { el.textContent = 'Nothing is drawn yet.'; return; }
    const known = window.pgCompOrder || [];
    const order = known.filter((c) => counts.has(c))
      .concat(Array.from(counts.keys()).filter((c) => c && c[0] !== '~' && !known.includes(c)).sort(), ['~gp', '~tr'].filter((c) => counts.has(c)));
    for (const c of order) {
      el.append(chip(window.pgFocusLabel(c), counts.get(c), f.comps.has(c), () => { if (f.comps.has(c)) f.comps.delete(c); else f.comps.add(c); apply(); },
        (window.pgFocusColours && window.pgFocusColours[c]) || window.pgCompColour(c)));
    }
  });

  // ---- SVG download ----
  let exportNote = '';
  dash.draw('export-note', (el) => { el.textContent = exportNote; });
  const say = (text) => { exportNote = text; dash.draw('export-note'); };
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const num = (v) => String(Math.round(v * 100) / 100);

  // Returns { svg, nodes, labels } for the drawing as it stands, or null when nothing is drawn.
  window.pgBuildSvg = function () {
    const job = window.pgExportState;
    if (!job || !job.nodes || !job.nodes.length || !job.nodes.every((d) => Number.isFinite(d.x) && Number.isFinite(d.y))) return null;
    const host = document.getElementById('pg-graph-box') || document.body;
    // Theme colours are var(--name) strings: the file gets the colours they stand for in the theme on screen now. The
    // download button, which sits in the same theme, is lent each colour in turn and read back; nothing is added to the page.
    const probe = document.getElementById('pg-export-svg') || host, before = probe.style.color;
    const resolved = new Map();
    const colour = (value) => {
      const key = String(value || 'var(--color-fg)');
      if (!resolved.has(key)) { probe.style.color = ''; probe.style.color = key; resolved.set(key, getComputedStyle(probe).color || '#888888'); }
      return resolved.get(key);
    };
    try {
      const fg = colour('var(--color-fg)'), bg = colour('var(--color-bg)'), muted = colour('var(--color-fg-muted)');
      const font = getComputedStyle(host).fontFamily || 'sans-serif';
      const nodes = job.nodes, links = job.links || [], size = job.size;
      const picking = !!(st.legendPick && st.legendPick.size), match = (d) => !picking || window.pgLegendMatch(d.row);
      const paint = window.pgNodePaint();
      // Labels as the drawing chooses them; one that would cover a label already placed is left out unless overlap is on.
      const measure = document.createElement('canvas').getContext('2d');
      measure.font = '11px ' + font;
      const pick = window.pgLabelPicker(nodes, job.autoLabel);
      const labels = [], placed = [];
      if (st.labels) for (const d of nodes.filter(pick).sort(window.pgLabelRank)) {
        const text = job.labelText(d), w = measure.measureText(text).width + 4, y = d.y + (d.group ? -(size(d) + 4) : -10);
        const b = { x0: d.x - w / 2, x1: d.x + w / 2, y0: y - 11, y1: y + 3 };
        if (!f.overlap && placed.some((p) => b.x0 < p.x1 && b.x1 > p.x0 && b.y0 < p.y1 && b.y1 > p.y0)) continue;
        placed.push(b); labels.push({ d, text, y, b });
      }
      const outlines = job.outlines ? job.outlines() : [];
      let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
      const grow = (x, y) => { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; };
      for (const d of nodes) { const r = size(d) + 5; grow(d.x - r, d.y - r); grow(d.x + r, d.y + r); }
      for (const l of labels) { grow(l.b.x0, l.b.y0); grow(l.b.x1, l.b.y1); }
      for (const o of outlines) { for (const [x, y] of o.polygon) grow(x, y); grow(o.top[0], o.top[1] - 20); }
      const pad = 20;
      x0 -= pad; y0 -= pad; x1 += pad; y1 += pad;
      // The figure carries the drawing's own status line along its foot, so a saved picture says what it shows.
      const wanted = document.getElementById('pg-export-caption');
      // The status line names the figure whether or not it is drawn along the foot, so that a saved file still says
      // what it shows to anyone reading it with a screen reader, as the caption checkbox says it does.
      const statusLine = ((document.querySelector('[data-draw="graph-status"]') || {}).textContent || '').trim();
      const caption = wanted && !wanted.checked ? '' : statusLine;
      // Wrapped to the figure's own width, up to three lines, so a long line is not cut off at the edge.
      const captionLines = [];
      if (caption) {
        const room = Math.max(24, Math.floor((x1 - x0) / 5.6));
        let line = '';
        for (const word of caption.split(/\s+/)) {
          if (!line.length) line = word;
          else if ((line + ' ' + word).length <= room) line += ' ' + word;
          else { captionLines.push(line); line = word; if (captionLines.length === 3) break; }
        }
        if (captionLines.length < 3 && line.length) captionLines.push(line);
        if (captionLines.length === 3) {
          const said = captionLines.join(' ');
          if (said.length < caption.length) captionLines[2] = captionLines[2].replace(/[\s,.;]+$/, '') + '…';
        }
      }
      const captionHeight = captionLines.length ? 12 + 14 * captionLines.length : 0;
      const W = x1 - x0, H = y1 - y0 + captionHeight, out = [];
      out.push(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="${num(x0)} ${num(y0)} ${num(W)} ${num(H)}" width="${num(W)}" height="${num(H)}" font-family="${esc(font)}">`);
      // The figure's own name comes first, so a reader is told what the picture is before anything in it.
      if (statusLine) out.push(`<title>${esc(statusLine)}</title>`);
      out.push(`<rect x="${num(x0)}" y="${num(y0)}" width="${num(W)}" height="${num(H)}" fill="${esc(bg)}"/>`);
      // One arrowhead per relation, in its colour.
      const rels = Array.from(new Set(links.map((l) => l.rel)));
      out.push('<defs>' + rels.map((r, j) => `<marker id="a${j}" viewBox="0 -4 8 8" refX="8" refY="0" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,-4L8,0L0,4" fill="${esc(colour(window.pgColors.rel[r]))}"/></marker>`).join('') + '</defs>');
      out.push('<g id="compartments">');
      for (const o of outlines) {
        const c = esc(colour(o.colour || 'var(--color-fg)'));
        out.push(`<path d="M${o.polygon.map(([x, y]) => num(x) + ',' + num(y)).join('L')}Z" fill="${c}" fill-opacity="0.09" stroke="${c}" stroke-opacity="0.7" stroke-width="1.2" stroke-linejoin="round"/>`);
        out.push(`<text x="${num(o.top[0])}" y="${num(o.top[1] - 6)}" text-anchor="middle" font-size="12" font-style="italic" fill="${c}" stroke="${esc(bg)}" stroke-width="3" paint-order="stroke">${esc(o.name)}</text>`);
      }
      out.push('</g><g id="edges">');
      for (const l of links) {
        const a = l.source, b = l.target;
        if (!a || !b) continue;
        const dx = b.x - a.x, dy = b.y - a.y, len = Math.hypot(dx, dy) || 1, r = size(b) + 2;
        const width = (l.rel === 'S' || l.rel === 'P' ? 1 : 1.4) + (l.count > 1 ? 0.8 * Math.log2(l.count) : 0);
        const faded = picking && !(match(a) || match(b));
        out.push(`<line x1="${num(a.x)}" y1="${num(a.y)}" x2="${num(b.x - (dx / len) * r)}" y2="${num(b.y - (dy / len) * r)}" stroke="${esc(colour(window.pgColors.rel[l.rel]))}" stroke-opacity="${faded ? 0.06 : 0.75}" stroke-width="${num(width)}"${l.rel === 'T-' ? ' stroke-dasharray="4 3"' : ''} marker-end="url(#a${rels.indexOf(l.rel)})"/>`);
      }
      out.push('</g><g id="nodes">');
      for (const d of nodes) {
        const [fill, opacity] = paint(d), fade = match(d) ? 1 : 0.12, outlined = d.seed || d.group;
        const path = window.pgShapePath[window.pgShapeKey(d.row)](size(d));
        out.push(`<path transform="translate(${num(d.x)},${num(d.y)})" d="${esc(path)}" fill="${esc(colour(fill))}" fill-opacity="${num(opacity * fade)}" fill-rule="evenodd" stroke="${esc(outlined ? fg : bg)}" stroke-opacity="${fade}" stroke-width="${d.group ? (d.seed ? 2 : 1.2) : d.seed ? 2.5 : 1}"${d.group ? ' stroke-dasharray="3 2"' : ''}><title>${esc(d.group ? job.labelText(d) : d.row.name + ' (' + d.row.id + ')')}</title></path>`);
        if (d.noComp) out.push(`<circle cx="${num(d.x)}" cy="${num(d.y)}" r="${num(size(d) + 4)}" fill="none" stroke="${esc(muted)}" stroke-opacity="${num(0.85 * fade)}" stroke-width="1" stroke-dasharray="1.5 2.5"/>`);
      }
      out.push('</g><g id="labels" font-size="11" text-anchor="middle">');
      for (const l of labels) out.push(`<text x="${num(l.d.x)}" y="${num(l.y)}" fill="${esc(fg)}" fill-opacity="${match(l.d) ? 1 : 0.15}" stroke="${esc(bg)}" stroke-width="3" paint-order="stroke">${esc(l.text)}</text>`);
      out.push('</g>');
      captionLines.forEach((line, at) => out.push(`<text x="${num(x0 + 8)}" y="${num(y0 + H - 9 - 14 * (captionLines.length - 1 - at))}" font-size="11" fill="${esc(muted)}">${esc(line)}</text>`));
      out.push('</svg>');
      return { svg: out.join('\n'), nodes: nodes.length, labels: labels.length };
    } finally { probe.style.color = before; }
  };

  each('#pg-export-svg', (btn) => btn.addEventListener('click', async () => {
    let built;
    try { built = window.pgBuildSvg(); } catch (err) { say('The drawing could not be written out.'); return; }
    if (!built) { say('Nothing is drawn yet.'); return; }
    const idx = window.pgIndex(), i = idx && st.seedMode === 'node' ? idx.byId.get(st.seedId) : undefined;
    const named = i !== undefined ? idx.nodes[i].name : st.seedMode === 'subsystem' ? st.subsystem : 'graph';
    const filename = ('neighbourhood ' + String(named || 'graph').replace(/[^A-Za-z0-9 ._-]+/g, ' ').replace(/\s+/g, ' ').trim()).slice(0, 80).trim() + '.svg';
    say('Waiting for you to confirm the file…');
    // If asking for the capability fails, the reader hears so; awaiting it bare left the note reading "waiting" for good.
    const downloads = await Promise.resolve(window.claude && window.claude.use ? window.claude.use('downloads') : null).catch(() => null);
    if (!downloads) { say('Files cannot be saved from this view.'); return; }
    try {
      await downloads.save({ filename, data: built.svg });
      say(`Saved: ${pgFmt(built.nodes)} nodes, ${pgFmt(built.labels)} labels.`);
    } catch (err) {
      const code = err && err.code;
      say(code === 'declined' ? 'Not saved.' : code === 'rate_limited' ? 'A save is already waiting for an answer; try again in a moment.' : 'The file could not be saved here.');
    }
  }));
})();
