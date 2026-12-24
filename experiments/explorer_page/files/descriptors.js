// Descriptor values on the picked node: the interpretable (unstandardised) values behind the registered model's
// descriptor blocks, from the 'descriptors' dataset. A value the dataset has no column for is listed as missing, with why;
// columns named bx_<name> (brain-expression descriptor table) or px_<name> (protein descriptor table) are shown as they
// come from the rebuild's own per-node tables.
(function () {
  let cache = { data: null, map: null, columns: null };
  function descriptorTable() {
    const res = dash.data('descriptors');
    if (!res || res.status !== 'ok') return null;
    if (cache.data !== res.data) {
      const map = new Map();
      for (const row of res.data) map.set(+row.i, row);
      cache = { data: res.data, map, columns: new Set(res.data.length ? Object.keys(res.data[0]) : []) };
    }
    return cache;
  }
  const number = (digits) => (v) => (v === '' || v === undefined || v === null || Number.isNaN(+v)) ? '' : d3.format(`,.${digits}~f`)(+v);
  const flag = (v) => (v === '' || v === undefined) ? '' : (+v === 1 ? 'yes' : 'no');
  // Name of the column in docs/generated/node_descriptor_columns.md, which holds the transformed value.
  const modelColumn = { molecular_weight: 'log_molecular_weight', polar_surface_area: 'log_polar_surface_area', hydrogen_bond_donors: 'log_hydrogen_bond_donors', hydrogen_bond_acceptors: 'log_hydrogen_bond_acceptors', rotatable_bonds: 'log_rotatable_bonds', rings: 'log_rings', ec_classes: 'ec_class_1 to ec_class_7' };
  const ecNames = { 1: 'oxidoreductase', 2: 'transferase', 3: 'hydrolase', 4: 'lyase', 5: 'isomerase', 6: 'ligase', 7: 'translocase' };
  const gtexRows = (via) => [
    ['gtex_brain_max', 'Largest GTEx median expression over brain tissues' + via, 'TPM', number(2), 'GTEx median TPM'],
    ['gtex_other_max', 'Largest GTEx median expression over all other tissues' + via, 'TPM', number(2), 'GTEx median TPM'],
  ];
  // Shown from the dataset when it has the column (graphs built after item 37b); listed as missing otherwise.
  const hpaRows = (via) => [
    ['hpa_brain_region_max', 'Largest HPA brain-region expression' + via, 'nTPM', number(2), 'HPA regional bulk table (node column hpa_brain_region_max)',
      'Human Protein Atlas brain region table; not in the v0.4 graph, and the HPA download site is not reachable from here'],
    ['cell_class_ncpm_max', 'Largest HPA single-nucleus brain cell-class expression' + via, 'nCPM', number(2), 'HPA single-nucleus table (node column cell_class_ncpm_max)',
      'Human Protein Atlas single-nucleus table; not in the v0.4 graph, and not reachable from here'],
  ];
  const perRegionMissing = (via) => [
    ['Per-region and per-class values (13 regions, 17 classes)' + via, '', 'the brain-expression descriptor table of the rebuild (node_descriptors/*_brain_expression.parquet); not attached yet'],
  ];
  const plans = {
    m: {
      rows: [
        ['molecular_weight', 'Molecular weight', 'Da', number(2), 'RDKit MolWt on the Human-GEM SMILES'],
        ['logp', 'Octanol-water partition coefficient (logP)', '', number(2), 'RDKit Crippen MolLogP'],
        ['net_charge', 'Net charge', 'e', number(0), 'Human-GEM charge'],
        ['polar_surface_area', 'Topological polar surface area', 'Å²', number(1), 'RDKit CalcTPSA'],
        ['hydrogen_bond_donors', 'Hydrogen-bond donors', 'count', number(0), 'RDKit Lipinski NumHDonors'],
        ['hydrogen_bond_acceptors', 'Hydrogen-bond acceptors', 'count', number(0), 'RDKit Lipinski NumHAcceptors'],
        ['rotatable_bonds', 'Rotatable bonds', 'count', number(0), 'RDKit CalcNumRotatableBonds'],
        ['rings', 'Rings', 'count', number(0), 'RDKit CalcNumRings'],
        ['has_structure', 'Has a complete structure', '', flag, 'SMILES parsed by RDKit'],
        ['partial_structure', 'Structure has R-groups (*)', '', flag, 'SMILES contains *'],
      ],
      hpa: [], perRegion: [], extraPrefix: null, block: 'metabolite',
    },
    g: { rows: gtexRows(''), hpa: hpaRows(''), perRegion: perRegionMissing(''), extraPrefix: 'bx_', block: 'gene_brain' },
    p: {
      rows: [], hpa: [], perRegion: [['64 reduced-rank ESM-2 components, has-embedding and complex flags', '', 'the protein descriptor table of the rebuild (node_descriptors/protein_descriptors.parquet); not attached yet']],
      extraPrefix: 'px_', block: 'protein',
    },
    r: {
      rows: [...gtexRows(' (through the gene rule)'),
        ['ec_classes', 'EC top-level classes', '', (v) => v ? String(v).split(' ').map((c) => `${c} ${ecNames[c] || ''}`.trim()).join(', ') : 'none', 'Human-GEM EC numbers'],
        ['has_ec', 'Any EC number annotated', '', flag, 'Human-GEM EC numbers']],
      hpa: hpaRows(' (through the gene rule)'), perRegion: perRegionMissing(' (through the gene rule)'), extraPrefix: 'bx_', block: 'reaction_brain and reaction_ec',
    },
  };
  // A Reactome complex or set carries the protein descriptor columns (px_), as the descriptor file says.
  plans.e = plans.p;

  dash.draw('node-descriptors', (el) => {
    // The descriptor file (about 15 MB) is read only once a node is picked, so it does not slow the page's opening.
    const idx = window.pgIndex(), st = window.pgState;
    el.replaceChildren();
    if (!idx) { el.classList.toggle('dash-skeleton', dash.data('nodes').status === 'loading'); el.textContent = '—'; return; }
    const i = idx.byId.get(st.seedId);
    if (st.seedMode === 'subsystem' || i === undefined) { el.classList.remove('dash-skeleton'); el.textContent = 'Pick a node to see its descriptor values.'; return; }
    const res = dash.data('descriptors');
    el.classList.toggle('dash-skeleton', !res || res.status === 'loading');
    const node = idx.nodes[i], plan = plans[node.type];
    if (!plan) { el.textContent = `A ${typeName[node.type]} node has no descriptor columns in the registered model.`; return; }
    if (res && res.status === 'error') { el.textContent = 'The descriptor values could not be loaded.'; return; }
    const table = descriptorTable(), values = (table && table.map.get(+node.i)) || {}, columns = (table && table.columns) || new Set();
    const head = document.createElement('p'); head.className = 'pg-muted'; head.style.marginTop = '0';
    // A node the file skips would otherwise show a table of blanks with nothing to say why, as the cell-class card
    // says it plainly, so the caption says it here too.
    const noRow = res && res.status === 'ok' && table && !table.map.has(+node.i);
    head.textContent = `${node.name}: block ${plan.block}. Raw values, before the log transform and standardisation the model applies, unless a row says otherwise.`
      + (noRow ? ` The descriptor file has no row for this ${typeName[node.type]}, so every value below reads as missing.` : '');
    const tableEl = document.createElement('table'); tableEl.className = 'pg-table';
    tableEl.innerHTML = '<thead><tr><th>Descriptor</th><th>Value</th><th>Unit</th><th>Model column</th><th>Source</th></tr></thead>';
    const body = document.createElement('tbody');
    const addRow = (cells, muted) => {
      const tr = document.createElement('tr'); if (muted) tr.className = 'pg-muted';
      cells.forEach((text, k) => { const td = document.createElement('td'); if (k === 3 && text) { const code = document.createElement('code'); code.textContent = text; td.appendChild(code); } else td.textContent = text; if (k === 1) td.className = 'pg-n'; tr.appendChild(td); });
      body.appendChild(tr);
    };
    for (const [column, label, unit, format, source] of plan.rows) {
      const shown = format(values[column]);
      addRow([label, shown === '' ? 'not available for this node' : shown, unit, modelColumn[column] || column, source], shown === '');
    }
    for (const [column, label, unit, format, source, whyMissing] of plan.hpa) {
      if (columns.has(column)) { const shown = format(values[column]); addRow([label, shown === '' ? 'not available for this node' : shown, unit, '', source], shown === ''); }
      else addRow([label, 'no value here', unit, '', whyMissing], true);
    }
    const extra = plan.extraPrefix ? Array.from(columns).filter((c) => c.startsWith(plan.extraPrefix)) : [];
    for (const column of extra) {
      const shown = number(3)(values[column]);
      addRow([column.slice(plan.extraPrefix.length).replace(/_/g, ' '), shown === '' ? 'not available for this node' : shown, '', column.slice(plan.extraPrefix.length), 'the rebuild\'s descriptor table, as stored there (log1p and standardised where its documentation says so)'], shown === '');
    }
    if (!extra.length) for (const [label, unit, why] of plan.perRegion) addRow([label, 'no value here', unit, '', why], true);
    tableEl.appendChild(body); el.append(head, tableEl);
  });
})();
