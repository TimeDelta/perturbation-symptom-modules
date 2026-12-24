// Sourced physical constants from the repository's code (graph/membrane_potential.py and graph/compartment_resting_ph.py),
// matched to graph v0.4 nodes by make_constants.py: per node (ion pools, pore genes) or per compartment (resting pH).
window.pgConstantsFor = function (idx, i) {
  const res = dash.data('constants');
  if (res.status !== 'ok' || !idx) return null;
  const row = idx.nodes[i];
  const comps = (row.type === 'm' || row.type === 'r') ? (row.comp || '').split(';').filter(Boolean) : [];
  const compKeys = new Set(comps.map((c) => 'comp:' + c));
  return window.pgBlank(res.data).filter((c) => (c.applies_to === '' && +c.i === i) || compKeys.has(c.applies_to));
};

function pgConstantsTable(list, withScope) {
  const wrap = document.createElement('div'); wrap.className = 'pg-tablewrap';
  const table = document.createElement('table'); table.className = 'pg-table';
  const head = (withScope ? ['Applies to'] : []).concat(['Constant', 'Value', 'Unit', 'Kind', 'Source', 'In the code']);
  table.innerHTML = '<thead><tr>' + head.map(() => '<th></th>').join('') + '</tr></thead><tbody></tbody>';
  table.querySelectorAll('th').forEach((th, j) => { th.textContent = head[j]; });
  const tbody = table.querySelector('tbody');
  // A doi or a PubMed number written inside a source becomes a link to that paper. The text is written as text and only
  // the number itself is put in the address, so nothing from the file can reach the page as markup.
  const written = (td, text) => {
    const parts = String(text == null ? '' : text).split(/(doi[:\s]*10\.\d{4,9}\/[^\s,;)]+|PMID:?\s*\d+)/g);
    parts.forEach((part, at) => {
      if (at % 2 === 0) { td.append(part); return; }
      const pmid = /^PMID:?\s*(\d+)$/.exec(part);
      const doi = /^doi[:\s]*(10\.\d{4,9}\/[^\s,;)]+)$/.exec(part);
      const link = document.createElement('a');
      link.href = pmid ? 'https://pubmed.ncbi.nlm.nih.gov/' + pmid[1] + '/' : 'https://doi.org/' + doi[1];
      link.target = '_blank'; link.rel = 'noopener noreferrer'; link.textContent = part;
      td.append(link);
    });
  };
  for (const c of list) {
    const tr = document.createElement('tr');
    const cells = (withScope ? [c.scope] : []).concat([c.constant, c.value, c.unit, c.kind, c.source]);
    cells.forEach((v, j) => {
      const td = document.createElement('td');
      if (v === c.source) written(td, v); else td.textContent = v == null ? '' : v;
      if (cells[j] === c.value) td.className = 'pg-n';
      tr.appendChild(td);
    });
    const codeTd = document.createElement('td'); const code = document.createElement('code');
    // Read through a guard: a build that renames or drops a column should cost this cell, not the whole card.
    code.textContent = String(c.where == null ? '' : c.where).replace('mechanistic_pathway_learning/graph/', ''); codeTd.appendChild(code); tr.appendChild(codeTd);
    tbody.appendChild(tr);
  }
  wrap.appendChild(table);
  return wrap;
}

dash.draw('node-constants', (el) => {
  el.replaceChildren();
  const idx = window.pgIndex(), st = window.pgState, res = dash.data('constants');
  el.classList.toggle('dash-skeleton', res.status === 'loading');
  if (res.status === 'error') { el.textContent = 'The constants file could not load.'; return; }
  if (!idx || res.status !== 'ok') { el.textContent = '—'; return; }
  if (st.seedMode !== 'node') { el.textContent = 'Pick a node to see its sourced constants.'; return; }
  const i = idx.byId.get(st.seedId);
  const list = i === undefined ? [] : window.pgConstantsFor(idx, i);
  if (!list.length) {
    el.textContent = idx.nodes[i] && idx.nodes[i].type === 'g'
      ? 'No sourced constant attaches to this gene in the code: only the mixed-cation pore genes (nicotinic, AMPA, kainate, NMDA, 5-HT3, P2X, TRPM4/5, NALCN, HCN and Nav) carry one.'
      : 'No sourced constant attaches to this node in the code.';
    return;
  }
  el.appendChild(pgConstantsTable(list, false));
});

dash.draw('all-constants', (el) => {
  el.replaceChildren();
  const idx = window.pgIndex(), res = dash.data('constants');
  el.classList.toggle('dash-skeleton', res.status === 'loading');
  if (res.status === 'error') { el.textContent = 'The constants file could not load.'; return; }
  if (res.status !== 'ok') { el.textContent = '—'; return; }
  // One row per distinct constant: global ones, one per compartment, and node ones merged across the nodes that share them.
  const merged = new Map();
  // Every column is read through these, so a build that renames or drops one loses a field here and not the card.
  const text = (v) => (v == null ? '' : String(v));
  for (const c of window.pgBlank(res.data)) {
    const appliesTo = text(c.applies_to), constant = text(c.constant);
    let scope;
    if (appliesTo === 'global') scope = 'no single node';
    else if (appliesTo.startsWith('comp:')) scope = 'every metabolite and reaction in ' + constant.split(', ').slice(1).join(', ').replace(/ \(.*$/, '');
    else scope = null;
    const key = [appliesTo.startsWith('comp:') || appliesTo === 'global' ? appliesTo : 'node', constant, text(c.value), text(c.source)].join('|');
    if (!merged.has(key)) merged.set(key, { ...c, scope, names: [] });
    const node = !scope && idx && c.i != null ? idx.nodes[+c.i] : null;
    if (node) merged.get(key).names.push(node.name + (node.type === 'm' ? ' [' + window.pgCompLabel(node.comp) + ']' : ''));
  }
  const list = Array.from(merged.values()).map((c) => ({ ...c, scope: c.scope || (c.names.length > 3 ? `${c.names.length} nodes (${c.names.slice(0, 3).join(', ')}…)` : c.names.join(', ')) }));
  el.appendChild(pgConstantsTable(list, true));
});
