// Cards drawn from the curated repository tables (two assets built from commit a09cfe2f: the drug targets and binding
// sites are in a file of their own, because their licence differs from the rest; see the licence section) of
// configs/curated_drug_targets.csv, binding_sites.csv, drug_clearing_enzymes.csv, physiology_validation_set.csv,
// curated_edge_sign_overrides.csv and docs/symptom_crosswalk.csv): study drugs on the picked node, validation chains,
// corrected edge signs and the symptom view. Also adds "Validation chain targets" to the subsystem list.
(function () {
  let T = {};
  const table = (name) => {
    const t = T[name]; if (!t) return [];
    const rows = t.rows.map((r) => Object.fromEntries(t.cols.map((c, j) => [c, r[j]])));
    return t.split ? rows.flatMap((r) => String(r[t.split]).split(' ').map((g) => Object.assign({}, r, { [t.split]: g }))) : rows;
  };
  const tabs = { targets: [], sites: [], clearing: [], chains: [], signs: [], symptoms: [] };
  let loaded = false, failed = false;
  const drawNames = ['node-drugs', 'node-chains', 'node-signs', 'all-chains', 'all-signs', 'symptom-view', 'drug-list'];
  const read = (url) => fetch(url).then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); });
  Promise.all([read('/_blob/aceaee2a5c3923956b72c56fc7953648'), read('/_blob/ed2d88d14780356d6b78104aed1f4480')])
    .then(([general, drugTargets]) => { T = { ...general, ...drugTargets }; for (const k of Object.keys(tabs)) tabs[k] = table(k); loaded = true; })
    .catch(() => { failed = true; })
    .then(() => drawNames.forEach((n) => dash.draw(n)));
  window.pgRepoRows = tabs;
  const notReady = (el) => { if (loaded) return false; el.innerHTML = muted(failed ? 'The repository tables could not be loaded.' : 'Loading the repository tables.'); return true; };
  const esc = (v) => String(v == null ? '' : v).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const nice = (v) => esc(String(v || '').replace(/_/g, ' '));
  // A PubMed number written inside a source or a reason becomes a link, so the paper behind a curated row can be read.
  // The text is escaped first, so only digits and this one address are added to it.
  const cite = (v) => esc(v)
    .replace(/PMID:?\s*(\d+)/g, (whole, id) => '<a href="https://pubmed.ncbi.nlm.nih.gov/' + id + '/" target="_blank" rel="noopener noreferrer">' + whole + '</a>')
    .replace(/doi:?\s*(10\.\d{4,9}\/[^\s,;)<]+)/gi, (whole, id) => '<a href="https://doi.org/' + id + '" target="_blank" rel="noopener noreferrer">' + whole + '</a>');
  // A drug or symptom name that looks itself up when pressed (entities.js listens for data-look).
  const look = (kind, name) => '<button type="button" data-look="' + kind + ':' + esc(name) + '" title="Look up this ' + kind + '">' + (kind === 'symptom' ? nice(name) : esc(name)) + '</button>';
  const grid = (cols, rows) => '<div class="pg-tablewrap"><table class="pg-table"><thead><tr>' + cols.map((c) => '<th>' + c + '</th>').join('') + '</tr></thead><tbody>'
    + rows.map((r) => '<tr>' + r.map((v) => '<td>' + v + '</td>').join('') + '</tr>').join('') + '</tbody></table></div>';
  // A button under a table that saves its rows as a CSV file (entities.js does the saving).
  const saveRows = (el, name, columns, rows) => {
    if (!window.pgSaveCsv || !rows.length) return;
    const p = document.createElement('p'), btn = document.createElement('button'), note = document.createElement('span');
    btn.type = 'button'; btn.className = 'pg-entity-more'; btn.textContent = 'Save these rows as a CSV file';
    note.className = 'pg-muted'; note.setAttribute('aria-live', 'polite');
    btn.addEventListener('click', () => window.pgSaveCsv(name, columns, rows, (text) => { note.textContent = ' ' + text; }));
    p.append(btn, note); el.appendChild(p);
  };
  const muted = (t) => '<p class="pg-muted">' + t + '</p>';
  // The picked node, with the gene symbol it stands for (GENE:X and PROTEIN:X both give X) and its lower-case name.
  const picked = () => {
    const idx = window.pgIndex(), st = window.pgState;
    if (!idx || st.seedMode !== 'node') return null;
    const i = idx.byId.get(st.seedId);
    if (i === undefined) return null;
    const node = idx.nodes[i], id = String(node.id), m = /^(GENE|PROTEIN):(.+)$/.exec(id);
    return { node, symbol: m ? m[2].toUpperCase() : String(node.name || '').toUpperCase(), name: String(node.name || '').toLowerCase() };
  };
  // Two of these cards also hold the whole table in a fold below, so the note says so.
  const pickFirst = muted('Pick a node to see its rows.');
  const pickFirstOrAll = muted('Pick a node to see its rows, or open the whole table below.');

  dash.draw('node-drugs', (el) => { if (notReady(el)) return;
    const p = picked(); if (!p) { el.innerHTML = pickFirst; return; }
    const isDrug = p.node.type === 'd';
    const hit = (r, key) => (isDrug ? String(r.drug).toLowerCase() === p.name : String(r[key]).toUpperCase() === p.symbol);
    const targets = tabs.targets.filter((r) => hit(r, 'gene')), sites = tabs.sites.filter((r) => hit(r, 'gene')), clearing = tabs.clearing.filter((r) => hit(r, 'enzyme_gene'));
    if (!targets.length && !sites.length && !clearing.length) { el.innerHTML = muted('No curated drug-target, binding-site or drug-clearing row names this node.'); return; }
    let html = '';
    if (targets.length) html += '<h4>Curated drug targets</h4>' + grid(['Drug', 'Target', 'Action', 'Sign', 'Magnitude', 'Affinity', 'Source'],
      targets.map((r) => [look('drug', r.drug), esc(r.gene), nice(r.action_type).toLowerCase(), esc(r.sign), esc(r.magnitude), r.p_affinity ? esc(r.p_affinity_type + ' ' + r.p_affinity) : '', '<span class="pg-muted">' + cite(r.source) + '</span>']));
    if (sites.length) html += '<h4>Binding sites</h4>' + grid(['Drug', 'Target', 'Site', 'Source'], sites.map((r) => [look('drug', r.drug), esc(r.gene), esc(r.site), cite(r.source)]));
    if (clearing.length) html += '<h4>Drug-clearing enzymes (FDA pharmacogenomic table)</h4>' + grid(['Drug', 'Enzyme', 'Gives an edge', 'Who', 'Reason'],
      clearing.map((r) => [look('drug', r.drug), esc(r.enzyme_gene), r.gives_an_edge === 'True' ? 'yes' : 'no', esc(r.fda_table_subgroup), esc(r.reason)]));
    el.innerHTML = html;
  });

  const chainRows = (rows) => grid(['Kind', 'Perturbation', 'Target', 'Direction', 'Symptom', 'Relation', 'Tier', 'Source and quote'],
    rows.map((r) => [nice(r.kind), (r.perturbation_type === 'drug' ? look('drug', r.perturbation) : esc(r.perturbation)) + ' <span class="pg-muted">(' + esc(r.perturbation_type) + ')</span>', esc(r.target_gene), nice(r.direction), look('symptom', r.symptom), nice(r.relation), esc(r.tier) + (r.status ? ' <span class="pg-muted">' + nice(r.status) + '</span>' : ''),
      cite(r.citation) + (r.quote ? '<br><span class="pg-muted">"' + esc(r.quote) + '"</span>' : '')]));
  dash.draw('node-chains', (el) => { if (notReady(el)) return;
    const p = picked(); if (!p) { el.innerHTML = pickFirstOrAll; return; }
    const rows = tabs.chains.filter((r) => String(r.target_gene).toUpperCase() === p.symbol || String(r.perturbation).toLowerCase() === p.name || String(r.perturbation).toUpperCase() === p.symbol);
    el.innerHTML = rows.length ? chainRows(rows) : muted('No validation chain runs through this node.');
  });
  dash.draw('all-chains', (el) => { if (notReady(el)) return;
    el.innerHTML = chainRows(tabs.chains);
    saveRows(el, 'validation-chains.csv', ['Kind', 'Perturbation', 'Perturbation type', 'Target gene', 'Direction', 'Symptom', 'Relation', 'Tier', 'Status', 'Source', 'Quote'],
      tabs.chains.map((r) => [r.kind, r.perturbation, r.perturbation_type, r.target_gene, r.direction, r.symptom, r.relation, r.tier, r.status, r.citation, r.quote]));
  });

  const signRows = (rows) => grid(['Source', 'Target', 'As sourced', 'Corrected', 'Reason'],
    rows.map((r) => [esc(r.source_symbol), esc(r.target_symbol), nice(r.relation_type_as_sourced), nice(r.relation_type_corrected) + ' (' + esc(r.sign_corrected) + ')', '<span class="pg-muted">' + cite(r.reason) + '</span>']));
  dash.draw('node-signs', (el) => { if (notReady(el)) return;
    const p = picked(); if (!p) { el.innerHTML = pickFirstOrAll; return; }
    const rows = tabs.signs.filter((r) => String(r.source_symbol).toUpperCase() === p.symbol || String(r.target_symbol).toUpperCase() === p.symbol);
    el.innerHTML = rows.length ? signRows(rows) : muted('None of this node\'s edges has a corrected sign.');
  });
  dash.draw('all-signs', (el) => { if (notReady(el)) return; el.innerHTML = signRows(tabs.signs); });

  dash.draw('symptom-view', (el) => { if (notReady(el)) return;
    const chainCount = {};
    // Evidence records under the symptom's name, or the names they sit under instead (entities.js).
    const recordsOf = (name) => { const entity = window.pgEntityFind ? window.pgEntityFind('symptom', name) : null; return entity ? window.pgEntityCount(entity) : ''; };
    for (const r of tabs.chains) chainCount[r.symptom] = (chainCount[r.symptom] || 0) + 1;
    el.innerHTML = grid(['Symptom', 'RDoC domain', 'HPO', 'MedDRA preferred terms', 'Questionnaire item', 'Evidence', 'Validation chains', 'Notes'],
      tabs.symptoms.map((r) => [look('symptom', r.target_symptom), nice(r.rdoc_domain), esc(r.hpo_ids) + (r.hpo_names ? '<br><span class="pg-muted">' + esc(r.hpo_names) + '</span>' : ''), esc(String(r.meddra_preferred_terms).split(';').join(', ')), esc(r.questionnaire_item), esc(recordsOf(r.target_symptom)), esc(chainCount[r.target_symptom] || 0), '<span class="pg-muted">' + esc(r.notes) + '</span>']));
    // The file carries the count as a number, where the table shows it in words.
    const recordCount = (name) => { const entity = window.pgEntityFind ? window.pgEntityFind('symptom', name) : null; return entity ? entity.records.length : ''; };
    saveRows(el, 'symptoms.csv', ['Symptom', 'RDoC domain', 'HPO ids', 'HPO names', 'MedDRA preferred terms', 'Questionnaire item', 'Evidence records', 'Validation chains', 'Notes'],
      tabs.symptoms.map((r) => [r.target_symptom, r.rdoc_domain, r.hpo_ids, r.hpo_names, r.meddra_preferred_terms, r.questionnaire_item, recordCount(r.target_symptom), chainCount[r.target_symptom] || 0, r.notes]));
  });

  // "Validation chain targets" in the subsystem list: the gene and protein nodes of every chain's target gene.
  if (window.pgNodeGroups && !window.pgNodeGroups.some((g) => g.key === 'chain:targets'))
    window.pgNodeGroups.push({ key: 'chain:targets', heading: 'Repository tables', label: 'Validation chain targets', what: 'gene and protein nodes that a validation chain targets' });
  const members = window.pgSubsystemMembers;
  window.pgSubsystemMembers = function (idx, key) {
    if (key !== 'chain:targets') return members(idx, key);
    const targets = new Set(tabs.chains.map((r) => String(r.target_gene).toUpperCase()).filter(Boolean));
    const list = [];
    idx.nodes.forEach((row, i) => { const m = /^(GENE|PROTEIN):(.+)$/.exec(String(row.id)); if (m && targets.has(m[2].toUpperCase())) list.push(i); });
    return list;
  };

  const before = window.pgRedraw;
  window.pgRedraw = function () { if (before) before.apply(this, arguments); ['node-drugs', 'node-chains', 'node-signs'].forEach((n) => dash.draw(n)); };
})();
