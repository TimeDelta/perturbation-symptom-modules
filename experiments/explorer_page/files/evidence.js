// Symptom evidence from evidence_full (release v0.4) and the model inputs worked out from the node file.
dash.calc('evidence_by_symptom', {
  title: 'Evidence records by symptom',
  description: 'Distinct evidence records (one perturbation, one symptom, one relation) per symptom, split by evidence class and grade.',
  inputs: ['evidence'],
  fn: (rows) => {
    const seen = new Set(), counts = new Map();
    for (const r of rows) {
      const key = [r.perturbation, r.ptype, r.symptom, r.relation].join('|');
      if (seen.has(key)) continue;
      seen.add(key);
      const k = r.symptom + '|' + r.class + '|' + r.grade;
      counts.set(k, (counts.get(k) || 0) + 1);
    }
    return Array.from(counts.entries()).map(([k, count]) => { const [symptom, evidence_class, grade] = k.split('|'); return { symptom, evidence_class, grade, count }; });
  },
});

// The records and the drug targets are two files because their licences cannot be combined in one (see the licence
// section): a drug's record there names no node, and drug_targets lists each drug's nodes with their sign and share.
// They are joined here, in the reader's browser: one row per record and node, in file order. A drug has the same nodes
// in all its records. Gives null until both files are there; built once.
window.pgEvidenceRows = function () {
  const records = dash.data('evidence'), targets = dash.data('drug_targets');
  if (records.status !== 'ok' || targets.status !== 'ok') return null;
  const kept = window.pgEvRows;
  if (kept && kept.records === records.data && kept.targets === targets.data) return kept.rows;
  const nodesOf = new Map();
  for (const t of targets.data) { if (!nodesOf.has(t.drug)) nodesOf.set(t.drug, []); nodesOf.get(t.drug).push(t); }
  const rows = [];
  for (const r of records.data) {
    if (r.ptype !== 'drug') { rows.push(r); continue; }
    for (const t of nodesOf.get(r.perturbation) || []) rows.push({ ...r, i: t.i, sign: t.sign, share: t.share });
  }
  window.pgEvRows = { records: records.data, targets: targets.data, rows };
  return rows;
};

// Evidence rows by node row number, built once.
window.pgEvidenceIndex = function () {
  const rows = window.pgEvidenceRows();
  if (!rows) return null;
  if (window.pgEv && window.pgEv.ref === rows) return window.pgEv;
  const byNode = new Map();
  for (const r of window.pgBlank(rows)) { const i = +r.i; if (!byNode.has(i)) byNode.set(i, []); byNode.get(i).push(r); }
  const symptomsOf = new Map();
  for (const [i, list] of byNode) symptomsOf.set(i, new Set(list.map((r) => r.symptom)).size);
  window.pgEv = { ref: rows, byNode, symptomsOf };
  return window.pgEv;
};
window.pgEvidenceCount = (i) => { const ev = window.pgEvidenceIndex(); return ev ? ev.symptomsOf.get(i) || 0 : 0; };

dash.draw('evidence-chart', (el) => {
  const res = dash.data('evidence_by_symptom');
  const started = pgChartStart(el, res, 'Stacked bar chart of evidence records per symptom by evidence class and grade');
  if (!started) return;
  const { svg, width } = started;
  const parts = [['monogenic', 'A'], ['monogenic', 'B'], ['monogenic', 'C'], ['pharmacological', 'A'], ['pharmacological', 'B'], ['pharmacological', 'C']]
    .filter(([c, g]) => res.data.some((r) => r.evidence_class === c && r.grade === g));
  const colourOf = (c, g) => (c === 'monogenic' ? dash.colors[2] : dash.colors[4]);
  const opacityOf = (g) => ({ A: 1, B: 0.65, C: 0.35 }[g] || 1);
  const symptoms = Array.from(d3.rollup(res.data, (v) => d3.sum(v, (r) => r.count), (r) => r.symptom)).sort((a, b) => b[1] - a[1]);
  const probe = svg.append('text').style('font-size', 'var(--cds-font-size-caption)');
  let labelW = 0;
  symptoms.forEach(([s]) => { probe.text(s); labelW = Math.max(labelW, probe.node().getComputedTextLength()); });
  probe.remove();
  const left = Math.min(labelW + 10, width * 0.45), right = 44, barH = 18, gap = 6, lineH = 13;
  // The legend runs across the whole width, on as many rows as it needs; a symptom name too long for the space left
  // of the bars wraps, and its row grows to hold it.
  const legend = svg.append('g').attr('transform', 'translate(0,10)');
  const legendRows = window.pgFlowLegend(legend, parts.map(([c, g]) => ({ text: `${c === 'monogenic' ? 'gene' : 'drug'} ${g}`,
    draw: (item) => { item.append('rect').attr('width', 10).attr('height', 8).attr('y', -6).style('fill', colourOf(c, g)).style('fill-opacity', opacityOf(g)); return 10; } })), 0, width, 16);
  const top = 14 + legendRows * 16;
  const probe2 = svg.append('text').style('font-size', 'var(--cds-font-size-caption)');
  const measure = (t) => { probe2.text(t); return probe2.node().getComputedTextLength(); };
  const wrappedOf = new Map(symptoms.map(([s]) => [s, window.pgWrapText(measure, s, left - 8)]));
  probe2.remove();
  const rowY = []; let y0 = top;
  symptoms.forEach(([s]) => { const h = Math.max(barH, wrappedOf.get(s).lines.length * lineH + 4); rowY.push({ y: y0, h }); y0 += h + gap; });
  svg.attr('height', y0);
  const x = d3.scaleLinear().domain([0, d3.max(symptoms, (s) => s[1])]).range([left, width - right]);
  const tip = pgChartTip(el);
  symptoms.forEach(([symptom, total], i) => {
    // The row carries its symptom, which the breakdown (breakdown.js) reads when the row is clicked.
    const g = svg.append('g').datum({ symptom }).attr('transform', `translate(0,${rowY[i].y + (rowY[i].h - barH) / 2})`);
    const label = g.append('text').attr('text-anchor', 'end');
    window.pgWrappedLabel(label, wrappedOf.get(symptom), left - 8, barH / 2, lineH);
    if (wrappedOf.get(symptom).cut) label.append('title').text(symptom);
    let x0 = left;
    parts.forEach(([c, gr]) => {
      const row = res.data.find((r) => r.symptom === symptom && r.evidence_class === c && r.grade === gr);
      if (!row) return;
      const w = x(row.count) - left;
      g.append('rect').attr('x', x0).attr('width', Math.max(0, w - 1)).attr('height', barH).style('fill', colourOf(c, gr)).style('fill-opacity', opacityOf(gr))
        .on('pointermove', (ev) => tip.show(ev, symptom, [`${d3.format(',')(row.count)} ${c} records, grade ${gr}`]))
        .on('pointerleave', () => tip.hide());
      x0 += w;
    });
    g.append('text').attr('x', x0 + 4).attr('y', barH / 2).attr('dy', '0.35em').text(d3.format(',')(total));
    window.pgOpenableRows(svg, g, () => `${symptom}: ${d3.format(',')(total)} records. Opens a breakdown.`);
  });
});

dash.draw('node-evidence', (el) => {
  el.replaceChildren();
  const idx = window.pgIndex(), ev = window.pgEvidenceIndex(), st = window.pgState;
  const parts = [dash.data('evidence'), dash.data('drug_targets')];
  el.classList.toggle('dash-skeleton', parts.some((res) => res.status === 'loading'));
  if (parts.some((res) => res.status === 'error')) { el.textContent = 'The evidence files could not load.'; return; }
  if (!idx || !ev) { el.textContent = '—'; return; }
  if (st.seedMode !== 'node') { el.textContent = 'Pick a node to see its symptom evidence.'; return; }
  const i = idx.byId.get(st.seedId);
  const list = i === undefined ? [] : (ev.byNode.get(i) || []);
  // Records name the gene of a protein, not the protein, so a protein's evidence is found on the gene that encodes it.
  const genes = i === undefined ? [] : window.pgEncodingGenes(idx, i).filter((gene) => (ev.byNode.get(gene) || []).length);
  const nearby = i === undefined || list.length || genes.length ? [] : window.pgEvidenceNearby(idx, ev, i);
  if (nearby.length) {
    const p = document.createElement('p'), by = idx.nodes[i].type === 'r' ? 'the genes of the proteins that catalyse it' : idx.nodes[i].type === 'e' ? 'the genes of its member proteins' : 'its protein';
    p.append(`No record names this node itself. Records name ${by}: `);
    nearby.forEach(({ gene, count }, j) => {
      const row = idx.nodes[gene], btn = document.createElement('button'); btn.type = 'button'; btn.className = 'pg-inline-link'; btn.textContent = row.name;
      btn.addEventListener('click', () => window.pgSelectNode(row.id));
      p.append(j ? ', ' : '', btn, ` (${d3.format(',')(count)})`);
    });
    p.append('. Pick one for its records.');
    el.append(p); return;
  }
  if (!list.length && !genes.length) { el.textContent = 'No record in the v5 evidence table (evidence_full_v5) names this node as a perturbation node.'; return; }
  if (list.length) el.append(...evidenceTable(list, `${list.length} record${list.length > 1 ? 's name' : ' names'} this node.`, String(idx.nodes[i].name || idx.nodes[i].id).replace(/[^A-Za-z0-9]+/g, '-') + '-symptom-records.csv'));
  for (const gene of genes) {
    const records = ev.byNode.get(gene), row = idx.nodes[gene];
    const parts = evidenceTable(records, `${list.length ? '' : 'No record names this protein itself. '}${records.length} record${records.length > 1 ? 's name' : ' names'} the gene that encodes it, ${row.name}, listed here.`, String(row.name || row.id).replace(/[^A-Za-z0-9]+/g, '-') + '-symptom-records.csv');
    const btn = document.createElement('button'); btn.type = 'button'; btn.className = 'pg-inline-link'; btn.textContent = `Pick the gene ${row.name}`;
    btn.addEventListener('click', () => window.pgSelectNode(row.id));
    parts[0].append(' ', btn);
    el.append(...parts);
  }
});
// The genes joined to a node by an 'encodes' edge pointing at it.
window.pgEncodingGenes = function (idx, i) {
  const genes = new Set();
  if (idx.nodes[i].type !== 'p') return [];
  for (let p = idx.start[i]; p < idx.start[i + 1]; p++) {
    const k = idx.incident[p];
    if (idx.tgt[k] === i && window.pgRelLabel(idx.rel[k]) === 'encodes') genes.add(idx.src[k]);
  }
  return Array.from(genes);
};
// For a reaction or a complex: the genes with records that encode the proteins catalysing it or belonging to it, the
// most records first. A complex inside a complex is opened too.
window.pgEvidenceNearby = function (idx, ev, i) {
  const type = idx.nodes[i].type;
  if (type !== 'r' && type !== 'e') return [];
  const proteins = new Set(), seen = new Set([i]), open = [i];
  while (open.length) {
    const at = open.pop();
    for (let p = idx.start[at]; p < idx.start[at + 1]; p++) {
      const k = idx.incident[p], from = idx.src[k], relation = window.pgRelLabel(idx.rel[k]);
      if (idx.tgt[k] !== at || seen.has(from) || (relation !== 'member of' && relation !== 'catalysed by')) continue;
      seen.add(from);
      if (idx.nodes[from].type === 'p') proteins.add(from); else if (idx.nodes[from].type === 'e') open.push(from);
    }
  }
  const genes = new Set();
  for (const protein of proteins) for (const gene of window.pgEncodingGenes(idx, protein)) genes.add(gene);
  return Array.from(genes, (gene) => ({ gene, count: (ev.byNode.get(gene) || []).length })).filter((d) => d.count).sort((a, b) => b.count - a.count || (idx.nodes[a.gene].name < idx.nodes[b.gene].name ? -1 : 1));
};
// A line of explanation and a table of evidence records, with a box that filters the rows once there are many.
const evidenceTable = (list, says, saveAs) => {
  const p = document.createElement('p'); p.className = 'pg-muted'; p.style.marginTop = '0';
  p.textContent = `${says} Sign is the perturbation's direction on the node (-1 lowers, +1 raises, 0 no direction given); share is the node's part of a perturbation that acts on several nodes, as the evidence file gives it; for 93 of the 261 study drugs those shares add up to more than 1, so a part here can be larger than the whole. Grade, weight, reports and reliability are explained under "Symptom evidence records" further down this page.`;
  const wrap = document.createElement('div'); wrap.className = 'pg-tablewrap';
  const table = document.createElement('table'); table.className = 'pg-table';
  const head = ['Perturbation', 'Symptom', 'Relation', 'Class', 'Grade', 'Weight', 'Sign', 'Share', 'Reports', 'Reliability', 'Diseases'];
  table.innerHTML = '<thead><tr>' + head.map((h) => '<th></th>').join('') + '</tr></thead><tbody></tbody>';
  table.querySelectorAll('th').forEach((th, j) => { th.textContent = head[j]; });
  const tbody = table.querySelector('tbody');
  list.slice().sort((a, b) => (a.symptom < b.symptom ? -1 : a.symptom > b.symptom ? 1 : 0)).forEach((r) => {
    const tr = document.createElement('tr');
    [r.perturbation + (r.ptype === 'drug' ? ' (drug)' : ''), r.symptom, r.relation, r.class, r.grade, r.weight, r.sign, r.share, r.reports, Number.isFinite(+r.reliability) ? d3.format('.4~f')(+r.reliability) : r.reliability, r.diseases.replace(/;/g, ', ')].forEach((v, j) => {
      const td = document.createElement('td'); if (j >= 5 && j <= 9) td.className = 'pg-n'; tr.appendChild(td);
      if (window.pgEntityLink && (j === 1 || (j === 0 && r.ptype === 'drug'))) td.append(j === 1 ? window.pgEntityLink('symptom', r.symptom) : window.pgEntityLink('drug', r.perturbation), j === 0 ? ' (drug)' : ''); else td.textContent = v;
      // Shares and reliabilities run to sixteen digits in the file: shown to three decimals, in full on hover.
      if ((j === 5 || j === 7 || j === 9) && v !== '' && v !== null && Number.isFinite(+v) && String(v).length > 6) { td.textContent = d3.format('.3~f')(+v); td.title = String(v); }
    });
    tbody.appendChild(tr);
  });
  wrap.appendChild(table);
  // The records as a file, since this is the fullest table on the page and a reader may want to keep it. It saves
  // every row the filter leaves, not only what is on screen, which is how the neighbour table's save works too.
  const saver = (rowsNow) => {
    if (!saveAs || !window.pgSaveCsv) return null;
    const hold = document.createElement('p'); hold.style.marginTop = '0';
    const save = document.createElement('button'); save.type = 'button'; save.className = 'pg-entity-save';
    save.textContent = 'Save these rows as a CSV file';
    const note = document.createElement('span'); note.className = 'pg-muted'; note.setAttribute('aria-live', 'polite');
    save.addEventListener('click', () => window.pgSaveCsv(saveAs,
      ['Perturbation', 'Type', 'Symptom', 'Relation', 'Class', 'Grade', 'Weight', 'Sign', 'Share', 'Reports', 'Reliability', 'Diseases'],
      rowsNow().map((r) => [r.perturbation, r.ptype, r.symptom, r.relation, r.class, r.grade, r.weight, r.sign, r.share, r.reports, r.reliability, String(r.diseases || '').split(';').join(', ')]),
      (text) => { note.textContent = ' ' + text; }));
    hold.append(save, note);
    return hold;
  };
  if (list.length < 15) { const only = saver(() => list.slice()); return only ? [p, wrap, only] : [p, wrap]; }
  const label = document.createElement('label'); label.className = 'pg-field pg-row-filter'; label.append('Filter by drug, gene, symptom, relation or disease ');
  const input = document.createElement('input'); input.type = 'search'; input.className = 'pg-input pg-wide'; input.autocomplete = 'off';
  const count = document.createElement('span'); count.className = 'pg-muted'; count.setAttribute('aria-live', 'polite');
  input.addEventListener('input', () => {
    const words = input.value.toLowerCase().split(/\s+/).filter(Boolean); let shown = 0;
    for (const tr of tbody.children) { const text = tr.textContent.toLowerCase(), on = words.every((word) => text.includes(word)); tr.hidden = !on; if (on) shown++; }
    count.textContent = words.length ? `${d3.format(',')(shown)} of ${d3.format(',')(list.length)} records` : '';
  });
  label.append(input, count);
  // The filter is matched on the row's own text, as the table does, so the file holds exactly the rows left showing.
  const matching = () => { const words = input.value.toLowerCase().split(/\s+/).filter(Boolean); return !words.length ? list.slice() : list.filter((r) => { const text = [r.perturbation, r.ptype, r.symptom, r.relation, r.class, r.grade, r.weight, r.sign, r.share, r.reports, r.reliability, r.diseases].join(' ').toLowerCase(); return words.every((word) => text.includes(word)); }); };
  const save = saver(matching);
  return save ? [p, label, wrap, save] : [p, label, wrap];
};

// Every study drug the drug-target file names. The symptom side has the symptoms card; this is its counterpart, so a
// reader can see what the medication side holds rather than searching one name at a time. The rows are built from the
// drug-target file and the evidence records, both of which the page already loads.
dash.draw('drug-list', (el) => {
  el.replaceChildren();
  const targets = dash.data('drug_targets'), records = dash.data('evidence');
  el.classList.toggle('dash-skeleton', targets.status === 'loading' || records.status === 'loading');
  if (targets.status === 'error' || records.status === 'error') { el.textContent = 'The study drug files could not load.'; return; }
  if (targets.status !== 'ok' || records.status !== 'ok') { el.textContent = '—'; return; }
  const idx = window.pgIndex();
  // One row per drug name as the file writes it, with the nodes it acts on and the records held under it.
  const byDrug = new Map();
  for (const t of targets.data) {
    const name = String(t.drug == null ? '' : t.drug).trim();
    if (!name) continue;
    if (!byDrug.has(name)) byDrug.set(name, { name, nodes: new Set() });
    if (t.i !== null && t.i !== undefined) byDrug.get(name).nodes.add(String(t.i));
  }
  // The repository's validation chains arrive after the graph does, so this column appears once they land.
  const plainName = (v) => String(v == null ? '' : v).trim().toLowerCase();
  const chainRows = ((window.pgRepoRows || {}).chains || []).filter((r) => r.perturbation_type === 'drug');
  const chainsByDrug = new Map();
  for (const row of chainRows) {
    const name = plainName(row.perturbation);
    chainsByDrug.set(name, (chainsByDrug.get(name) || 0) + 1);
  }
  const rows = Array.from(byDrug.values()).map((drug) => {
    const entity = window.pgEntityFind ? window.pgEntityFind('drug', drug.name) : null;
    const own = entity ? entity.records : [];
    const counted = (relation) => own.filter((r) => String(r.relation) === relation).length;
    const drawn = idx ? Array.from(drug.nodes).filter((i) => idx.nodes[+i]).length : drug.nodes.size;
    return { name: drug.name, nodes: drawn, records: own.length, induces: counted('induces'), relieves: counted('relieves'),
      chains: chainsByDrug.get(plainName(drug.name)) || 0 };
  }).sort((a, b) => b.records - a.records || b.nodes - a.nodes || (a.name < b.name ? -1 : 1));
  const anyChains = rows.some((r) => r.chains > 0);
  const chainColumn = anyChains ? [['Validation chains', (r) => (r.chains ? d3.format(',')(r.chains) : ''), true, (r) => r.chains]] : [];
  if (!rows.length) { el.textContent = 'The drug-target file names no medication.'; return; }
  if (window.pgRowTable && window.pgEntityLink) {
    el.appendChild(window.pgRowTable([
      ['Drug', (r) => window.pgEntityLink('drug', r.name)],
      ['Nodes it acts on', (r) => d3.format(',')(r.nodes), true, (r) => r.nodes],
      ['Symptom records', (r) => d3.format(',')(r.records), true, (r) => r.records],
      ['Induces', (r) => d3.format(',')(r.induces), true, (r) => r.induces],
      ['Relieves', (r) => d3.format(',')(r.relieves), true, (r) => r.relieves],
      ...chainColumn,
    ], rows, 'Study drugs in the drug-target file', false));
  }
  if (window.pgSaveCsv) {
    const hold = document.createElement('p');
    const save = document.createElement('button'); save.type = 'button'; save.className = 'pg-entity-save';
    save.textContent = 'Save these rows as a CSV file';
    const note = document.createElement('span'); note.className = 'pg-muted'; note.setAttribute('aria-live', 'polite');
    save.addEventListener('click', () => window.pgSaveCsv('study-drugs.csv',
      ['Drug', 'Nodes it acts on', 'Symptom records', 'Induces', 'Relieves'].concat(anyChains ? ['Validation chains'] : []),
      rows.map((r) => [r.name, r.nodes, r.records, r.induces, r.relieves].concat(anyChains ? [r.chains] : [])), (text) => { note.textContent = ' ' + text; }));
    hold.append(save, note);
    el.appendChild(hold);
  }
});

// What grade, weight, reports and reliability mean, in plain words, with what each one ranges over in the file
// this page serves. The meanings come from docs/evidence_reports_spec.md (the evidence layer's own specification);
// every figure in the last column is counted here from the records themselves, so it stays true if the file changes.
dash.draw('evidence-glossary', (el) => {
  el.replaceChildren();
  const records = dash.data('evidence');
  if (records.status === 'error') { el.textContent = 'The evidence file could not load, so these four terms cannot be explained against it.'; return; }
  if (records.status !== 'ok') { el.textContent = '—'; return; }
  const rows = records.data;
  const text = (v) => String(v == null ? '' : v).trim();
  const numbers = (pick) => rows.map(pick).filter((v) => Number.isFinite(v));
  const span = (values, digits) => {
    if (!values.length) return 'not given on any record';
    const low = Math.min(...values), high = Math.max(...values);
    const show = (v) => (digits === 0 ? d3.format(',')(v) : String(+v.toFixed(digits)));
    return low === high ? show(low) + ' on every record' : show(low) + ' to ' + show(high);
  };
  const grades = Array.from(d3.rollup(rows, (v) => v.length, (r) => text(r.grade) || 'not given')).sort((a, b) => b[1] - a[1]);
  const weights = numbers((r) => +text(r.weight));
  const reports = numbers((r) => +text(r.reports));
  const reliability = numbers((r) => +text(r.reliability));
  const zeroRows = rows.filter((r) => +text(r.weight) === 0);
  const zeroWeight = zeroRows.length;
  const zeroGrades = new Set(zeroRows.map((r) => text(r.grade)));
  const zeroSays = !zeroWeight ? 'none at 0'
    : d3.format(',')(zeroWeight) + ' at 0' + (zeroGrades.size === 1 ? ', every one of them grade ' + Array.from(zeroGrades)[0] : ', over grades ' + Array.from(zeroGrades).sort().join(' and '));
  const oneReport = reports.filter((n) => n === 1).length;
  const certain = reliability.filter((v) => v === 1).length;
  // Where a column is empty on every row of one class, a reader should be told which class rather than left guessing.
  const emptySign = rows.filter((r) => text(r.sign) === '');
  const emptySignClasses = new Set(emptySign.map((r) => text(r.class)));
  const signEmptyOnly = emptySign.length && emptySignClasses.size === 1 ? Array.from(emptySignClasses)[0] : '';
  const diseaseLists = rows.map((r) => text(r.diseases)).filter((v) => v !== '');
  const withDiseases = diseaseLists.length;
  const mostDiseases = diseaseLists.reduce((most, v) => Math.max(most, v.split(';').filter(Boolean).length), 0);
  // A relation whose records all carry one value tells a reader nothing, so the glossary says which.
  const flat = (relation, pick) => {
    const values = new Set(rows.filter((r) => text(r.relation) === relation).map((r) => text(pick(r))));
    return values.size === 1 ? Array.from(values)[0] : null;
  };
  const relieves = rows.filter((r) => text(r.relation) === 'relieves').length;
  const flatGrade = flat('relieves', (r) => r.grade), flatWeight = flat('relieves', (r) => r.weight), flatReliability = flat('relieves', (r) => r.reliability);
  const sameOnRelieves = relieves && flatGrade && flatWeight && flatReliability
    ? ' Every one of the ' + d3.format(',')(relieves) + ' relieves records carries grade ' + flatGrade + ', weight ' + flatWeight + ' and reliability ' + flatReliability + ', so on those rows these three columns separate nothing.'
    : '';

  const terms = [
    ['Grade', 'The evidence grade of the pair, worked out from the reports that assert the symptom: for a gene, how many disease entries name it, whether an OMIM clinical synopsis carries it and how many separate case series stand behind it. A gene pair whose gene-disease links are all typed as something other than disease-causing is graded C, and so is one with no asserting report.',
      grades.map(([letter, count]) => letter + ' ' + d3.format(',')(count)).join(', ')],
    ['Weight', 'How much the record counts when the model is fitted. The grade sets the band and the reported frequency moves the weight inside it, and where no frequency is known the grade\u2019s own base stands.',
      span(weights, 2) + '; ' + zeroSays],
    ['Reports', 'How many separate statements in the sources stand behind the pair: one HPO annotation row for a gene, one frequency statement, label mention or indication for a drug. Several rows of one disease entry, or several labels of one drug, count as one observation and not as independent ones.',
      span(reports, 0) + '; ' + d3.format(',')(oneReport) + ' rest on a single report'],
    ['Reliability', 'The fitted probability that the claim holds, from a model that gives each source its own hit rate and false-alarm rate and reads a source\u2019s silence about a pair as evidence against it, fitted separately over the gene records and the drug records. The project\u2019s decisions keep it as a diagnostic that sets no weight, and call the fit weakly identified while no pair is covered by three sources, which no pair here is; the fitted rate of true claims for both classes in a table like this one is itself near 1, which is why the column barely moves.',
      span(reliability, 4) + '; ' + d3.format(',')(certain) + ' at 1'],
    ['Class', 'Which kind of perturbation the record is about: a gene whose loss causes a disease, or a drug and its label.',
      Array.from(d3.rollup(rows, (v) => v.length, (r) => text(r.class) || 'not given')).sort((a, b) => b[1] - a[1]).map(([name, count]) => name + ' ' + d3.format(',')(count)).join(', ')],
    ['Sign', 'Which way the perturbation moves the node. The evidence file leaves it blank on a drug record, because the nodes a drug acts on and its direction on each are in the drug-target file; the tables on this page fill it from that file, so they show 0 where a drug has no direction on a node rather than leaving the cell empty. A saved CSV keeps the file\u2019s own blank.',
      Array.from(d3.rollup(rows, (v) => v.length, (r) => (text(r.sign) === '' ? 'empty' : text(r.sign)))).sort((a, b) => b[1] - a[1]).map(([value, count]) => value + ' on ' + d3.format(',')(count) + ' rows').join(', ')
        + (signEmptyOnly ? ', and the empty ones are every one of the ' + signEmptyOnly + ' records' : '')],
    ['Diseases', 'The disease entries a gene record rests on, as OMIM and Orphanet ids. A drug record names none, since its evidence is the label rather than a disease entry.',
      d3.format(',')(withDiseases) + ' rows carry at least one, up to ' + d3.format(',')(mostDiseases) + ' on a row'],
  ];
  if (window.pgRowTable) {
    el.appendChild(window.pgRowTable([
      ['Term', (r) => r[0]],
      ['What it means', (r) => r[1]],
      ['In this file', (r) => r[2]],
    ], terms, 'What the columns of a record mean', true));
  }
  // The file holds one row per graph node a record acts on, so its rows outnumber the records the page counts
  // elsewhere; saying which is which keeps this card and the sources paragraph from reading as a contradiction.
  const distinctRecords = new Set(rows.map((r) => text(r.perturbation) + '|' + text(r.symptom) + '|' + text(r.relation))).size;
  const note = document.createElement('p');
  note.className = 'pg-muted';
  note.textContent = 'The meanings are the evidence layer\u2019s own, from its specification in the repository. The last column is counted here from the '
    + d3.format(',')(rows.length) + ' rows this page loads, which are ' + d3.format(',')(distinctRecords) + ' records: a record that acts on several graph nodes has a row for each.'
    + sameOnRelieves;
  el.appendChild(note);
});

// The structural input features of ExperimentData.structural_node_features (mechanistic_pathway_learning/evaluation/
// experiment_data.py), worked out here from the v0.4 node file; names as docs/generated/node_descriptor_columns.md gives them.
dash.draw('node-features', (el) => {
  el.replaceChildren();
  const idx = window.pgIndex(), st = window.pgState;
  if (!idx || st.seedMode !== 'node') { el.textContent = idx ? 'Pick a node to see its input features.' : '—'; return; }
  const i = idx.byId.get(st.seedId);
  if (i === undefined) { el.textContent = '—'; return; }
  const typeFull = { m: 'metabolite', r: 'reaction', g: 'gene' };
  const row = idx.nodes[i], full = typeFull[row.type];
  // As ExperimentData.structural_node_features builds them: one column per node type and per compartment present in the graph.
  if (!idx.featureSets) {
    idx.featureSets = {
      types: Array.from(new Set(idx.nodes.map((n) => typeFull[n.type] || n.type))).sort(),
      comps: Array.from(new Set(idx.nodes.flatMap((n) => (n.comp || '').split(';').filter(Boolean)))).sort(),
    };
  }
  const comps = idx.featureSets.comps;
  const inComp = new Set((row.comp || '').split(';').filter(Boolean));
  const fmt = d3.format(',.4~f');
  const features = [
    ...idx.featureSets.types.map((t) => ['type_' + t, t === full ? 1 : 0]),
    ...comps.map((c) => ['compartment_' + c, inComp.has(c) ? 1 : 0]),
    ['log1p_degree', fmt(Math.log1p(+row.degree))],
    ['is_currency', row.currency === '1' ? 1 : 0],
    ['is_transport', row.transport === '1' ? 1 : 0],
    ['is_reversible', row.reversible === '1' ? 1 : 0],
    ['log1p_gtex_brain_median_tpm_max', row.brain_tpm === '' ? 0 : fmt(Math.log1p(+row.brain_tpm))],
    ['brain_expressed', row.brain === '1' ? 1 : 0],
  ];
  const wrap = document.createElement('div'); wrap.className = 'pg-tablewrap';
  const table = document.createElement('table'); table.className = 'pg-table';
  table.innerHTML = '<thead><tr><th>Feature</th><th>Value</th><th>What it stands for</th></tr></thead><tbody></tbody>';
  const tbody = table.querySelector('tbody');
  // The column names are the model's own. The last column says what the short ones mean, in the page's own words for a
  // node type (core.js) and a compartment (graph.js), since a reader cannot read type_e or compartment_i.
  const stands = (name) => {
    const type = /^type_(.+)$/.exec(name);
    if (type) return 'node type: ' + (typeName[type[1]] || type[1]);
    const comp = /^compartment_(.+)$/.exec(name);
    if (comp) return 'compartment: ' + (window.pgCompLabel ? window.pgCompLabel(comp[1]) : comp[1]);
    return '';
  };
  for (const [name, value] of features) {
    const tr = document.createElement('tr');
    const a = document.createElement('td'); const code = document.createElement('code'); code.textContent = name; a.appendChild(code);
    const b = document.createElement('td'); b.className = 'pg-n'; b.textContent = value;
    const c = document.createElement('td'); c.className = 'pg-muted'; c.textContent = stands(name);
    if (value === 0) tr.style.opacity = '0.55';
    tr.append(a, b, c); tbody.appendChild(tr);
  }
  wrap.appendChild(table); el.appendChild(wrap);
});
