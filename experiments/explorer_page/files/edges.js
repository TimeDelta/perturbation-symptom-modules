// What stands behind one edge. Pointing at an edge in the drawing names it; clicking it, or pressing its source in the
// neighbour table, lists the edge as the file holds it: relation, source as written, the papers that source names, a
// corrected sign if the repository records one, the other edges between the same two nodes and where to look the pair up.
// Nothing is fetched here: the links open the source's own site in a new tab.
(function () {
  const make = (tag, cls, text) => { const el = document.createElement(tag); if (cls) el.className = cls; if (text !== undefined) el.textContent = text; return el; };
  const label = (row) => row.name + (row.type === 'm' && row.comp ? ' [' + window.pgCompLabel(row.comp) + ']' : '');
  const outside = (url, text) => { const a = make('a', '', text); a.href = url; a.target = '_blank'; a.rel = 'noopener noreferrer'; return a; };
  const accessions = (row) => String(row.uniprot || '').split(/[;,]\s*/).map((id) => id.trim()).filter((id) => /^[A-Z0-9]{6,10}(-\d+)?$/.test(id));
  const interactions = (from, to, sets) => 'https://omnipathdb.org/interactions/?genesymbols=1&fields=sources,references&datasets=' + sets + '&partners=' + from.concat(to).map(encodeURIComponent).join(',') + '&source_target=AND';

  // Pages about one node, by the ids the node file holds.
  window.pgNodeLinks = (row) => {
    const out = [], reaction = /^RCT_(\d+)$/.exec(row.id);
    if (reaction) out.push(outside('https://reactome.org/content/detail/R-HSA-' + reaction[1], 'Reactome'));
    if (row.type === 'p') accessions(row).forEach((id, j, all) => out.push(outside(`https://www.uniprot.org/uniprotkb/${id}/entry`, all.length > 1 ? 'UniProt ' + id : 'UniProt')));
    if (row.type === 'g') String(row.ensembl || '').split(/[;,\s]+/).filter((id) => /^ENSG\d+$/.test(id)).slice(0, 2).forEach((id) => out.push(outside('https://www.ensembl.org/id/' + id, 'Ensembl')));
    // A gene that entered through the signalling or transcription layer carries no Ensembl id, only a symbol, so it
    // had nowhere to look up at all. HGNC's search takes the symbol, and HGNC is the set the build pins for gene
    // names, so that is where the symbol is looked up.
    if (row.type === 'g' && !out.length) {
      const symbol = String(row.symbol || row.name || '').trim();
      // A few gene nodes are named by an accession rather than a symbol (a letter, a digit, then more of either),
      // and HGNC holds nothing under those, so they are left without a link rather than sent to an empty search.
      const looksLikeAccession = /^[A-Z][0-9][A-Z0-9]{3,8}$/.test(symbol);
      if (!looksLikeAccession && /^[A-Za-z0-9][A-Za-z0-9-]{0,18}$/.test(symbol)) {
        const link = outside('https://www.genenames.org/tools/search/#!/?query=' + encodeURIComponent(symbol), 'HGNC');
        link.title = 'Search HGNC for ' + symbol + ', the set this build pins for gene names';
        out.push(link);
      }
    }
    return out;
  };
  // Where a node or a pair can be looked up, by the ids the node file holds.
  const lookups = (idx, k) => {
    const from = idx.nodes[idx.src[k]], to = idx.nodes[idx.tgt[k]], source = window.pgSourceLabel(idx.esrc[k]), out = [];
    const papers = Array.from(new Set((source.match(/PMID:?\s*\d+/g) || []).map((m) => m.replace(/\D+/g, ''))));
    const ids = (row) => (row.type === 'g' ? [String(row.symbol || row.name)].filter((s) => /^[A-Za-z0-9-]+$/.test(s)) : accessions(row));
    if (source === 'OmniPath' && ids(from).length && ids(to).length) out.push(outside(interactions(ids(from), ids(to), 'omnipath,pathwayextra,kinaseextra,ligrecextra'), 'This pair at OmniPath (a plain table of its databases and papers)'));
    if (source === 'CollecTRI' && ids(from).length && ids(to).length) out.push(outside(interactions(ids(from), ids(to), 'collectri'), 'This pair in CollecTRI, through OmniPath (a plain table of its databases and papers)'));
    for (const row of from === to ? [from] : [from, to]) {
      const reaction = /^RCT_(\d+)$/.exec(row.id);
      if (reaction) out.push(outside('https://reactome.org/content/detail/R-HSA-' + reaction[1], `${label(row)} at Reactome`));
      if (row.type === 'p') accessions(row).slice(0, 1).forEach((id) => out.push(outside(`https://www.uniprot.org/uniprotkb/${id}/entry`, `${row.name} at UniProt`)));
    }
    return { papers, source, links: out };
  };
  // The edges joining the same two nodes, in either direction, the one asked for first.
  const between = (idx, k) => {
    const s = idx.src[k], t = idx.tgt[k], all = [k];
    for (let p = idx.start[s]; p < idx.start[s + 1]; p++) {
      const other = idx.incident[p];
      if (other !== k && !all.includes(other) && ((idx.src[other] === s && idx.tgt[other] === t) || (idx.src[other] === t && idx.tgt[other] === s))) all.push(other);
    }
    return all;
  };
  const sentence = (idx, k) => `${label(idx.nodes[idx.src[k]])} → ${window.pgRelLabel(idx.rel[k])} → ${label(idx.nodes[idx.tgt[k]])}`;

  window.pgEdgeDetails = function (idx, k, close) {
    const box = make('div', 'pg-edge-note'), from = idx.nodes[idx.src[k]], to = idx.nodes[idx.tgt[k]], found = lookups(idx, k);
    const node = (row) => { const btn = make('button', 'pg-inline-link', label(row)); btn.type = 'button'; btn.title = 'Pick this ' + typeName[row.type]; btn.addEventListener('click', () => window.pgSelectNode(row.id)); return btn; };
    const head = make('p');
    head.append(node(from), ` (${typeName[from.type]}) → `, make('b', '', window.pgRelLabel(idx.rel[k])), ' → ', node(to), ` (${typeName[to.type]})`);
    box.append(head);
    const list = make('dl'), add = (term, ...parts) => { const dd = make('dd'); dd.append(...parts); list.append(make('dt', '', term), dd); };
    const joined = (parts) => parts.flatMap((part, j) => (j ? [', ', part] : [part]));
    // How much else in the graph rests on the same source, and, for a source small enough to draw, a way to see it.
    const sourceCount = window.pgSourceEdgeCount ? window.pgSourceEdgeCount(idx.esrc[k]) : 0;
    const sourceParts = [found.source || 'none given'];
    if (sourceCount > 1) {
      sourceParts.push(` · ${pgFmt(sourceCount)} edges in the graph carry it`);
      if (window.pgSelectSource && sourceCount <= (window.pgSourceDrawable || 0)) {
        const draw = make('button', 'pg-inline-link', 'draw them');
        draw.type = 'button'; draw.title = 'Draw the nodes of every edge from this source';
        draw.addEventListener('click', () => window.pgSelectSource(idx.esrc[k]));
        sourceParts.push(' · ', draw);
      }
    }
    add('Source in the edge file', ...sourceParts);
    if (found.papers.length) add(found.papers.length > 1 ? 'Papers it names' : 'Paper it names', ...joined(found.papers.map((id) => outside(`https://pubmed.ncbi.nlm.nih.gov/${id}/`, 'PMID ' + id))));
    for (const row of from === to ? [from] : [from, to]) {
      if (row.type !== 'r') continue;
      add('Reaction', [row.id, row.subsystem, row.gene_rule && 'gene rule ' + window.pgGeneRule(idx, row.gene_rule)].filter(Boolean).join('; '));
    }
    const upper = (row) => String(row.symbol || row.name).toUpperCase();
    const signs = ((window.pgRepoRows || {}).signs || []).filter((r) => String(r.source_symbol).toUpperCase() === upper(from) && String(r.target_symbol).toUpperCase() === upper(to));
    for (const r of signs) add('Corrected sign', `${String(r.relation_type_as_sourced).replace(/_/g, ' ')} as sourced, ${String(r.relation_type_corrected).replace(/_/g, ' ')} (${r.sign_corrected}) as corrected: ${r.reason}`);
    const others = between(idx, k).slice(1);
    if (others.length) add('Also between these two', ...joined(others.map((other) => `${sentence(idx, other)} (${window.pgSourceLabel(idx.esrc[other])})`)));
    if (found.links.length) add('Look it up', ...joined(found.links));
    box.append(list);
    if (found.source === 'OmniPath' || found.source === 'CollecTRI') box.append(make('p', 'pg-muted', `The edge file keeps the name ${found.source} and not the databases or papers behind the pair, so they are read at the source. That answer is today's, not that of this release; a heading row alone means the pair is not listed there under these ids.`));
    if (close) { const btn = make('button', '', 'Close'); btn.type = 'button'; btn.addEventListener('click', close); const p = make('p'); p.append(btn); box.append(p); }
    return box;
  };

  // ---- In the drawing ----
  let picked = null, near = null;
  const forget = () => { if (picked === null) return; picked = null; if (window.pgShowPath && window.pgGraphMade) window.pgShowPath(null); dash.draw('edge-note'); };
  dash.draw('edge-note', (el) => {
    const idx = window.pgIndex();
    if (picked === null || !idx) { el.replaceChildren(); return; }
    el.replaceChildren(window.pgEdgeDetails(idx, picked, forget));
  });
  const REACH = 5;
  // The drawn edge under the pointer: the closest within a few pixels. Where edges of more than two pairs of nodes run
  // that close, none is named, since pointing could not tell them apart; zooming in separates them.
  const edgeUnder = (made, ev) => {
    const links = made.lastLinks;
    if (!links || !links.length || links.length > 60000 || !made.lastNodes) return null;
    const canvas = made.usesCanvas, surface = canvas ? made.canvasView && made.canvasView.stage : made.svg.node();
    if (!surface) return null;
    const box = surface.getBoundingClientRect(), t = canvas ? made.canvasView.transform : d3.zoomTransform(surface);
    const x = (ev.clientX - box.left - t.x) / t.k, y = (ev.clientY - box.top - t.y) / t.k, reach = REACH / t.k;
    let best = null, least = reach;
    const pairs = new Set();
    for (const l of links) {
      const a = l.source, b = l.target;
      if ((x < a.x - reach && x < b.x - reach) || (x > a.x + reach && x > b.x + reach) || (y < a.y - reach && y < b.y - reach) || (y > a.y + reach && y > b.y + reach)) continue;
      const dx = b.x - a.x, dy = b.y - a.y, length2 = dx * dx + dy * dy;
      if (!length2) continue;
      const along = Math.max(0, Math.min(1, ((x - a.x) * dx + (y - a.y) * dy) / length2)), away = Math.hypot(x - a.x - along * dx, y - a.y - along * dy);
      if (away > reach) continue;
      pairs.add(a.i < b.i ? a.i + '|' + b.i : b.i + '|' + a.i);
      if (pairs.size > 2) return null;
      if (away <= least) { best = l; least = away; }
    }
    return best;
  };
  // A tap has no pointing before it, so the edge is looked for where the finger landed, unless a node is there.
  const touched = (made, ev) => {
    const surface = made.usesCanvas ? made.canvasView.stage : made.svg.node(), box = surface.getBoundingClientRect(), t = made.usesCanvas ? made.canvasView.transform : d3.zoomTransform(surface);
    const x = (ev.clientX - box.left - t.x) / t.k, y = (ev.clientY - box.top - t.y) / t.k;
    return (made.lastNodes || []).some((n) => Math.hypot(n.x - x, n.y - y) < 14 / t.k) ? null : edgeUnder(made, ev);
  };
  const overNode = (made, ev) => (made.usesCanvas ? !made.tip.hidden : made.nodeLayer.node().contains(ev.target));
  const point = (ev) => {
    const made = window.pgGraphMade, el = ev.currentTarget;
    if (!made || !made.tip || ev.buttons || el.classList.contains('pg-box-armed') || !made.note.hidden) return;
    if (overNode(made, ev)) { near = null; return; }
    const link = edgeUnder(made, ev), idx = window.pgIndex();
    near = link && !link.source.group && !link.target.group ? link : null;
    if (!link || !idx) { made.tip.hidden = true; if (!made.usesCanvas) made.svg.style('cursor', null); return; }
    const lines = near ? [window.pgSourceLabel(idx.esrc[link.k]) || 'no source given', 'Click for what stands behind this edge'] : [`${pgFmt(link.count || 1)} edge${link.count > 1 ? 's' : ''} between two groups; open a group to see them one by one`];
    made.tip.replaceChildren(make('b', '', near ? sentence(idx, link.k) : window.pgRelLabel(link.rel)), ...lines.map((text) => make('span', '', text)));
    made.tip.hidden = false;
    const box = el.getBoundingClientRect(); let x = ev.clientX - box.left + 12, y = ev.clientY - box.top + 12;
    if (x + 280 > box.width) x = Math.max(4, x - 300);
    if (y + 90 > box.height) y = Math.max(4, y - 100);
    made.tip.style.left = x + 'px'; made.tip.style.top = y + 'px';
    if (near) { if (made.usesCanvas) made.canvasView.stage.style.cursor = 'pointer'; else made.svg.style('cursor', 'pointer'); }
  };
  document.querySelectorAll('#pg-graph-box').forEach((el) => {
    el.addEventListener('pointermove', point);
    el.addEventListener('pointerleave', () => { near = null; const made = window.pgGraphMade; if (made && made.tip) made.tip.hidden = true; });
    el.addEventListener('click', (ev) => {
      const made = window.pgGraphMade;
      if (!made || !made.note.hidden || (!made.usesCanvas && overNode(made, ev)) || el.classList.contains('pg-box-armed')) return;
      if (ev.pointerType === 'touch') { const link = touched(made, ev); near = link && !link.source.group && !link.target.group ? link : null; }
      if (!near) return;
      picked = near.k; made.tip.hidden = true;
      if (window.pgShowPath) window.pgShowPath([near.source.i, near.target.i]);
      dash.draw('edge-note');
    });
  });
  document.addEventListener('keydown', (ev) => { if (ev.key === 'Escape' && picked !== null) forget(); });
  const redraw = window.pgRedraw;
  window.pgRedraw = function () { if (picked !== null && window.pgGraphMade) window.pgGraphMade.pathShown = null; picked = null; near = null; const out = redraw.apply(this, arguments); dash.draw('edge-note'); return out; };
})();
