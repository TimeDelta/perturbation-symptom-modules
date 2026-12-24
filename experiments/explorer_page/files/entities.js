// Study drugs and symptoms as things a reader can look up. Neither is a node of the graph: a drug reaches it through the
// nodes it acts on (drug_targets) and a symptom through the nodes its evidence records name. Each is a node group here
// ('drug:<name>' or 'symptom:<name>'), so picking one draws those nodes and what is around them, and Back and Forward
// step through it like any other view. The card above the drawing lists the rows the attached files hold for it. Nothing
// is worked out here beyond counting, sorting and matching names.
(function () {
  const DRUG = 'drug:', SYMPTOM = 'symptom:', ROWS_SHOWN = 25;
  const st = window.pgState;
  const plain = (v) => String(v === null || v === undefined ? '' : v).replace(/_/g, ' ').toLowerCase().trim();
  const number = (n) => d3.format(',')(n);
  const plural = (n, one, many) => number(n) + ' ' + (n === 1 ? one : many || one + 's');
  // A symptom's key can end in the part of its records whose nodes are drawn: 'symptom:insomnia|relieving drugs'.
  const parse = (key) => { const m = /^(drug|symptom):([^|]+)(?:\|(.+))?$/.exec(String(key || '')); return m ? { kind: m[1], name: m[2], part: m[3] || '' } : null; };
  const TERMS = 'through its terms';
  // Each part: its key, the button's label, which records it holds, and a sentence saying what its count counts.
  // A drug's record has no node of its own, so it stands for the nodes that drug acts on: the count beside
  // "drugs that induce it" is those nodes and not the drugs, which the sentence says in full.
  const PARTS = [
    ['', 'all records', () => true, (n, from) => `Draws every node its records name: ${plural(n, 'node')}, from ${plural(from, 'perturbation')}.`],
    [TERMS, 'the records under its HPO and MedDRA terms', () => false, (n) => `Draws the ${number(n)} nodes of the records held under its HPO and MedDRA terms.`],
    ['relieving drugs', 'drugs that relieve it', (r) => r.ptype === 'drug' && r.relation === 'relieves', (n, from) => `Draws the ${number(n)} nodes that the ${plural(from, 'drug')} relieving it act on.`],
    ['inducing drugs', 'drugs that induce it', (r) => r.ptype === 'drug' && r.relation === 'induces', (n, from) => `Draws the ${number(n)} nodes that the ${plural(from, 'drug')} inducing it act on.`],
    ['drugs', 'any drug', (r) => r.ptype === 'drug', (n, from) => `Draws the ${number(n)} nodes that its ${plural(from, 'drug')} act on.`],
    ['genes', 'genes', (r) => r.ptype !== 'drug', (n, from) => `Draws ${plural(n, 'gene node')}, from the ${plural(from, 'gene perturbation')} in its records.`],
  ];
  window.pgEntityOf = (s) => ((s || st).seedMode === 'subsystem' ? parse((s || st).subsystem) : null);

  // 'loading', 'error' or 'ok' for the two files the drugs and symptoms are built from.
  const filesState = () => {
    const states = ['evidence', 'drug_targets'].map((id) => dash.data(id).status);
    return states.includes('error') ? 'error' : states.every((state) => state === 'ok') ? 'ok' : 'loading';
  };
  window.pgEntityFilesState = filesState;
  // Every drug and symptom the files name, with their records and nodes. Built once the evidence files are there, and
  // again when the repository tables arrive (they add the crosswalk's terms and the validation chains).
  let kept = null;
  const catalogue = () => {
    const rows = window.pgEvidenceRows ? window.pgEvidenceRows() : null;
    if (!rows) return null;
    const records = dash.data('evidence').data, targets = dash.data('drug_targets').data, tables = window.pgRepoRows || {};
    const tableRows = (tables.symptoms || []).length + (tables.chains || []).length + (tables.targets || []).length;
    if (kept && kept.rows === rows && kept.tableRows === tableRows) return kept;
    const drugs = new Map(), symptoms = new Map();
    const drugOf = (name) => { const key = plain(name); if (!drugs.has(key)) drugs.set(key, { kind: 'drug', name: String(name), records: [], targets: [], terms: [] }); return drugs.get(key); };
    const symptomOf = (name) => { const key = plain(name); if (!symptoms.has(key)) symptoms.set(key, { kind: 'symptom', name: key, records: [], nodes: new Set(), parts: new Map(PARTS.map(([part]) => [part, new Set()])), terms: [], crosswalk: null }); return symptoms.get(key); };
    for (const t of targets) drugOf(t.drug).targets.push(t);
    for (const r of rows) { const symptom = symptomOf(r.symptom); symptom.nodes.add(+r.i); for (const [part, , holds] of PARTS) if (holds(r)) symptom.parts.get(part).add(+r.i); }
    // One record per perturbation, perturbation type, symptom and relation, as the evidence chart counts them.
    const seen = new Set();
    for (const r of records) {
      const key = [r.perturbation, r.ptype, r.symptom, r.relation].join('|');
      if (seen.has(key)) continue;
      seen.add(key);
      symptomOf(r.symptom).records.push(r);
      if (r.ptype === 'drug') drugOf(r.perturbation).records.push(r);
    }
    for (const c of tables.chains || []) { if (c.perturbation_type === 'drug') drugOf(c.perturbation); symptomOf(c.symptom); }
    for (const row of tables.symptoms || []) {
      const symptom = symptomOf(row.target_symptom);
      symptom.crosswalk = row;
      symptom.terms = [row.hpo_names, row.meddra_preferred_terms].flatMap((list) => String(list || '').split(';')).map((term) => term.trim()).filter(Boolean);
      // The HPO ids are kept apart from the terms, because the terms are also matched against node names to gather
      // what a crosswalk symptom draws, and an id would match nothing there. The search reads them.
      symptom.codes = String(row.hpo_ids || '').split(';').map((code) => code.trim()).filter(Boolean);
      // The questionnaire item and the RDoC domain are on the symptoms card, so a reader may search them too. The
      // domain is written with underscores in the file and shown without, so both forms are searchable.
      symptom.item = String(row.questionnaire_item || '').trim();
      symptom.domain = String(row.rdoc_domain || '').trim();
    }
    // A crosswalk symptom often carries no record of its own, because the records sit under one of its own HPO or
    // MedDRA terms. Those terms' nodes are gathered here so the symptom can still draw something.
    for (const symptom of symptoms.values()) {
      for (const term of symptom.terms) {
        const named = symptoms.get(plain(term));
        if (named && named !== symptom) for (const node of named.nodes) symptom.parts.get(TERMS).add(node);
      }
    }
    kept = { rows, tableRows, drugs, symptoms };
    return kept;
  };
  // Symptoms of the evidence table that go by the name of one of this symptom's HPO or MedDRA terms, matched by name only.
  const underOtherNames = (symptom) => Array.from(new Set(symptom.terms.map((t) => catalogue().symptoms.get(plain(t))).filter((s) => s && s !== symptom && s.records.length)));
  window.pgEntityCount = (entity) => {
    const n = entity.records.length, others = entity.kind === 'symptom' && !n ? underOtherNames(entity) : [];
    return others.length ? `records under ${others.map((s) => s.name).join(', ')}` : `${n ? number(n) : 'no'} record${n === 1 ? '' : 's'}`;
  };
  const find = (kind, name) => { const all = catalogue(); return all ? (kind === 'drug' ? all.drugs : all.symptoms).get(plain(name)) || null : null; };
  window.pgEntityFind = find;

  // Search over both: every word of the query must appear in the name, or in one of a symptom's HPO or MedDRA terms.
  // rank 0 is the exact name, 1 the start of it, 2 anywhere in it, 3 a term, which is then given as the reason.
  window.pgFindEntities = function (query, most) {
    const q = plain(query), all = catalogue();
    if (q.length < 2 || !all) return [];
    const words = q.split(/\s+/), has = (text) => words.every((w) => text.includes(w)), hits = [];
    for (const entity of [...all.drugs.values(), ...all.symptoms.values()]) {
      const name = plain(entity.name), term = entity.terms.find((t) => has(plain(t)));
      // An HPO id is matched whole, since a reader with one in hand has it exactly as the crosswalk writes it.
      const code = (entity.codes || []).find((c) => plain(c) === q);
      // The questionnaire item and the RDoC domain are matched by every word of the search, so "PHQ-9" reaches each
      // symptom carrying a PHQ-9 item and "negative valence" each symptom in that domain.
      const item = entity.item && has(plain(entity.item)) ? entity.item : null;
      const domain = entity.domain && has(plain(entity.domain).replace(/_/g, ' ')) ? entity.domain : null;
      const rank = name === q ? 0 : name.startsWith(q) ? 1 : has(name) ? 2 : code ? 2.5 : term ? (plain(term) === q ? 2.5 : 3) : item || domain ? 3.5 : null;
      if (rank !== null) hits.push({ entity, rank, term: rank > 2 && rank < 3.5 ? term : null, code: code || null, item: rank === 3.5 ? item : null, domain: rank === 3.5 && !item ? domain : null });
    }
    if (hits.length) return hits.sort((a, b) => a.rank - b.rank || b.entity.records.length - a.entity.records.length || (a.entity.name < b.entity.name ? -1 : 1)).slice(0, most);
    // Two names at once, such as a drug and a symptom: each part of the query matched on its own.
    for (let cut = 1; cut < words.length; cut++) {
      const parts = [words.slice(0, cut).join(' '), words.slice(cut).join(' ')].map((part) => {
        for (const entity of [...all.drugs.values(), ...all.symptoms.values()]) {
          const name = plain(entity.name);
          if (name === part || name.startsWith(part) || name.includes(part) || entity.terms.some((term) => plain(term) === part)) return entity;
        }
        return null;
      });
      if (parts[0] && parts[1] && parts[0] !== parts[1]) return parts.map((entity) => ({ entity, rank: 2, term: null, alsoAsked: true }));
    }
    return [];
  };

  // How many study drugs act on a node, counted once per node from the drug target file.
  let drugsOnNodes = null;
  window.pgDrugsOnNode = (i) => {
    const all = catalogue();
    if (!all) return 0;
    if (!drugsOnNodes || drugsOnNodes.all !== all) {
      const counts = new Map();
      for (const drug of all.drugs.values()) for (const node of new Set(drug.targets.map((t) => +t.i))) counts.set(node, (counts.get(node) || 0) + 1);
      drugsOnNodes = { all, counts };
    }
    return drugsOnNodes.counts.get(+i) || 0;
  };
  // For a search that matched nothing: drug, symptom, gene and metabolite names a letter or two away, the closest first.
  // An edit is a letter added, dropped, changed or swapped with its neighbour: one for short words, two from seven letters.
  const edits = (a, b, most) => {
    if (Math.abs(a.length - b.length) > most) return most + 1;
    let before = [], last = Array.from({ length: b.length + 1 }, (_, j) => j);
    for (let i = 1; i <= a.length; i++) {
      const row = [i]; let least = i;
      for (let j = 1; j <= b.length; j++) {
        row[j] = Math.min(last[j] + 1, row[j - 1] + 1, last[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
        if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) row[j] = Math.min(row[j], before[j - 2] + 1);
        if (row[j] < least) least = row[j];
      }
      if (least > most) return most + 1;
      before = last; last = row;
    }
    return last[b.length];
  };
  let closest = null;
  window.pgClosestNames = function (idx, query) {
    const q = plain(query), all = catalogue();
    if (closest && closest.q === q && closest.all === all && closest.idx === idx) return closest.names;
    // Offered for one piece of text at a time, so a phrase that matches nothing as a whole can be tried word by word.
    const namesFor = (q) => {
    const names = [], most = q.length < 4 ? 0 : q.length < 7 ? 1 : 2;
    if (most && all) {
      const offer = (text, name, kind, pick, order) => { const away = edits(q, text, most); if (away <= most) names.push({ name, kind, pick, away, order }); };
      for (const entity of [...all.drugs.values(), ...all.symptoms.values()]) {
        // A symptom is also reached by a word of its name or by one of its terms.
        const texts = entity.kind === 'drug' ? [plain(entity.name)] : [plain(entity.name), ...plain(entity.name).split(' ').filter((word) => word.length > 3), ...entity.terms.map(plain)];
        const best = texts.map((text) => ({ text, away: edits(q, text, most) })).sort((a, b) => a.away - b.away)[0];
        offer(best.text, entity.name, entity.kind === 'drug' ? 'study drug' : 'symptom', { entity }, 0);
      }
      const seen = new Set();
      idx.nodes.forEach((row, i) => { if ((row.type === 'g' || row.type === 'm') && !seen.has(row.name)) { seen.add(row.name); offer(row.name.toLowerCase(), row.name, typeName[row.type], { node: i }, 1); } });
    }
    names.sort((a, b) => a.away - b.away || a.order - b.order || (a.name < b.name ? -1 : 1));
    return names.slice(0, 6);
    };
    let names = namesFor(q);
    // "serotonin reuptake" is nothing's name, so nothing is within two edits of the phrase and the reader used to be
    // left with no suggestion at all. The longest word in it is tried next, which offers serotonin.
    if (!names.length && /\s/.test(q)) {
      const longest = q.split(/\s+/).filter((word) => word.length >= 4).sort((a, b) => b.length - a.length)[0];
      if (longest) names = namesFor(longest);
    }
    closest = { q, all, idx, names };
    return closest.names;
  };

  // ---- As node groups ----
  const members = window.pgSubsystemMembers;
  window.pgSubsystemMembers = function (idx, key) {
    const entity = parse(key);
    if (!entity) return members(idx, key);
    const found = find(entity.kind, entity.name);
    if (!found) return [];
    const list = entity.kind === 'drug' ? found.targets.map((t) => +t.i) : Array.from(found.parts.get(entity.part) || found.nodes);
    return Array.from(new Set(list)).filter((i) => idx.nodes[i]);
  };
  const what = window.pgSubsystemWhat;
  window.pgSubsystemWhat = (key) => {
    const entity = parse(key);
    if (!entity) return what(key);
    if (entity.part === TERMS) return `nodes named by the records under ${entity.name}'s HPO and MedDRA terms`;
    return entity.kind === 'drug' ? `nodes ${entity.name} acts on` : `nodes named by the records for ${entity.name}` + (entity.part ? `, from ${PARTS.find(([part]) => part === entity.part)[1]}` : '');
  };
  // The group is empty until its files have loaded, so their state is part of the neighbourhood's key.
  const groupingKey = window.pgGroupingKey;
  window.pgGroupingKey = (s) => groupingKey(s) + (window.pgEntityOf(s) ? ' evidence ' + (catalogue() ? 'ok' : 'loading') : '');

  // What the status line says when a picked drug or symptom has nothing to draw.
  window.pgEntityEmpty = () => {
    const e = window.pgEntityOf(), found = e && find(e.kind, e.name);
    if (!e) return null;
    if (!found) return filesState() === 'error' ? 'The evidence files could not load, so nothing can be drawn for it.' : 'Loading the evidence files…';
    return `Nothing to draw for ${found.name}: ${e.kind === 'drug' ? 'the drug target file places it on no graph node' : 'no evidence record under this name points at a graph node'}. What the files hold for it is above.`;
  };

  // The parts worth a button: with nodes, and not the same nodes as one already offered.
  const partsOf = (symptom) => {
    const sets = [], same = (a, b) => a.size === b.size && Array.from(a).every((i) => b.has(i));
    return PARTS.filter(([part]) => { const nodes = symptom.parts.get(part); if (!nodes.size || sets.some((other) => same(nodes, other))) return false; sets.push(nodes); return true; });
  };
  // stay: leave the page where it is (a pick made in the list or in the card itself).
  window.pgSelectEntity = function (kind, name, part, stay) {
    const found = find(kind, name);
    if (!found) return;
    // A symptom whose nodes outnumber the drawing would show them without one edge, so it opens on its drugs' nodes.
    // A symptom with no record of its own opens on the records under its terms, where there are any.
    if (kind === 'symptom' && part === undefined && !found.nodes.size && found.parts.get(TERMS).size) part = TERMS;
    else if (kind === 'symptom' && part === undefined && !st.unlimited && found.nodes.size > st.max && found.parts.get('drugs').size) part = partsOf(found).find(([key]) => key && found.parts.get(key).size === found.parts.get('drugs').size)[0];
    st.seedMode = 'subsystem'; st.subsystem = (kind === 'drug' ? DRUG : SYMPTOM) + found.name + (part ? '|' + part : '');
    window.pgRedraw();
    dash.draw('subsystem-select');
    if (!stay) window.pgMoveToDrawing();
  };
  // Which of a symptom's records the drawing takes its nodes from.
  dash.draw('entity-parts', (el) => {
    const e = window.pgEntityOf(), found = e && e.kind === 'symptom' ? find(e.kind, e.name) : null;
    el.replaceChildren();
    if (!found || partsOf(found).length < 2) return;
    el.append('Draw the nodes of: ');
    for (const [part, label, holds, says] of partsOf(found)) {
      const n = found.parts.get(part).size;
      const from = new Set(found.records.filter((r) => holds(r)).map((r) => plain(r.perturbation))).size;
      const btn = document.createElement('button'); btn.type = 'button'; btn.textContent = `${label} (${number(n)})`;
      const sentence = says ? says(n, from) : '';
      if (sentence) { btn.title = sentence; btn.setAttribute('aria-label', sentence); }
      btn.setAttribute('aria-pressed', String(e.part === part));
      btn.addEventListener('click', () => window.pgSelectEntity('symptom', found.name, part, true));
      el.append(btn, ' ');
    }
  });
  // Drug and symptom names in the tables further down the page (repo-extras.js).
  document.addEventListener('click', (ev) => {
    const btn = ev.target.closest && ev.target.closest('#dash-root [data-look]');
    if (!btn) return;
    const [, kind, name] = /^(drug|symptom):(.+)$/.exec(btn.getAttribute('data-look')) || [];
    if (kind) window.pgSelectEntity(kind, name);
  });
  // The lists behind the search, for the subsystem and group list (ui.js).
  window.pgEntityLists = () => {
    const all = catalogue();
    if (!all) return null;
    const sorted = (map) => Array.from(map.values()).sort((a, b) => (plain(a.name) < plain(b.name) ? -1 : 1));
    return { symptoms: sorted(all.symptoms), drugs: sorted(all.drugs) };
  };

  // ---- Small builders ----
  const make = (tag, cls, text) => { const el = document.createElement(tag); if (cls) el.className = cls; if (text !== undefined) el.textContent = text; return el; };
  const link = (text, onClick, title) => { const btn = make('button', '', text); btn.type = 'button'; if (title) btn.title = title; btn.addEventListener('click', onClick); return btn; };
  const entityLink = (kind, name) => link(kind === 'symptom' ? plain(name) : name, () => window.pgSelectEntity(kind, name), kind === 'drug' ? 'Look up this drug' : 'Look up this symptom');
  window.pgEntityLink = entityLink;
  const tidy = (v) => (v === null || v === undefined ? '' : String(v));
  const decimals = (v) => (tidy(v) === '' || !Number.isFinite(+v) ? tidy(v) : d3.format('.3~f')(+v));
  // Reliability sits between 0.9947 and 1 in this build, so three decimals would show 0.9997 as 1 and tell a reader
  // the claim is certain when the file does not. The file carries four decimals, so four is what is shown.
  const reliabilityText = (v) => (tidy(v) === '' || !Number.isFinite(+v) ? tidy(v) : d3.format('.4~f')(+v));
  // A table that shows its first rows and opens to all of them. columns: [heading, cell(row), numeric?].
  const table = (columns, rows, caption, open) => {
    if (!rows.length) return document.createDocumentFragment();
    const box = make('details', 'pg-entity-part');
    box.open = !!open;
    box.append(make('summary', '', `${caption} (${number(rows.length)})`));
    const wrap = make('div', 'pg-tablewrap'), grid = make('table', 'pg-table'), head = make('tr'), body = make('tbody');
    // Every heading sorts, the way the neighbour table's headings do, since the cards say that they can. The order the
    // caller gave stands until a heading is pressed, so a table that arrives sorted by records keeps that order.
    let sortAt = -1, falling = true, whole = false;
    const sortMark = [];
    columns.forEach(([heading, , numeric], at) => {
      const th = make('th', numeric ? 'pg-n' : '');
      const button = make('button', 'pg-sort', heading);
      button.type = 'button';
      const mark = make('span', 'pg-sort-mark');
      button.append(mark);
      sortMark[at] = mark;
      th.setAttribute('aria-sort', 'none');
      button.addEventListener('click', () => {
        falling = sortAt === at ? !falling : true;
        sortAt = at;
        columns.forEach((unused, other) => {
          const cell = head.children[other];
          cell.setAttribute('aria-sort', other === at ? (falling ? 'descending' : 'ascending') : 'none');
          sortMark[other].textContent = other === at ? (falling ? ' \u2193' : ' \u2191') : '';
        });
        render();
      });
      th.append(button);
      head.append(th);
    });
    const thead = make('thead'); thead.append(head); grid.append(thead, body); wrap.append(grid); box.append(wrap);
    // What a cell is worth when the table is sorted by it: the file's own value where the column carries one.
    const sortValue = (row, at) => {
      const column = columns[at];
      const made = column[3] ? column[3](row) : column[1](row);
      if (made === null || made === undefined) return '';
      const text = typeof made === 'object' ? made.textContent : String(made);
      const number = Number(String(text).replace(/,/g, ''));
      return text.trim() !== '' && Number.isFinite(number) ? number : plain(text);
    };
    const inOrder = () => {
      if (sortAt < 0) return rows;
      const marked = rows.map((row, at) => ({ row, at, key: sortValue(row, sortAt) }));
      marked.sort((a, b) => {
        const x = a.key, y = b.key;
        const bothNumbers = typeof x === 'number' && typeof y === 'number';
        let order;
        if (bothNumbers) order = x - y;
        else if (typeof x === 'number') order = 1;
        else if (typeof y === 'number') order = -1;
        else order = x < y ? -1 : x > y ? 1 : 0;
        return (falling ? -order : order) || a.at - b.at;
      });
      return marked.map((d) => d.row);
    };
    const fill = (list) => { for (const row of list) { const tr = make('tr'); for (const [, cell, numeric] of columns) { const td = make('td', numeric ? 'pg-n' : ''); const value = cell(row); if (value !== null && value !== undefined) td.append(value); tr.append(td); } body.append(tr); } };
    // One place that draws the rows: sorted as the reader asked, folded unless they opened it, then filtered again.
    let refilter = () => {};
    let view = rows;
    const render = () => {
      view = inOrder();
      body.replaceChildren();
      fill(whole ? view : view.slice(0, ROWS_SHOWN));
      refilter();
    };
    fill(rows.slice(0, ROWS_SHOWN));
    if (rows.length > ROWS_SHOWN) {
      const more = link(`Show all ${number(rows.length)} rows`, () => all());
      const all = () => { if (!whole) { whole = true; render(); more.hidden = true; } };
      more.className = 'pg-entity-more';
      // The filter looks through every row, shown yet or not.
      const label = make('label', 'pg-field pg-row-filter', 'Filter these rows '), input = make('input', 'pg-input pg-wide'), count = make('span', 'pg-muted');
      input.type = 'search'; input.autocomplete = 'off'; count.setAttribute('aria-live', 'polite');
      const applyFilter = () => {
        const words = plain(input.value).split(/\s+/).filter(Boolean); let shown = 0;
        for (const tr of body.children) { const text = plain(tr.textContent), on = words.every((word) => text.includes(word)); tr.hidden = !on; if (on) shown++; }
        count.textContent = words.length ? `${number(shown)} of ${number(rows.length)} rows` : '';
      };
      refilter = applyFilter;
      input.addEventListener('input', () => {
        if (plain(input.value).split(/\s+/).filter(Boolean).length) all();
        applyFilter();
      });
      label.append(input, count); wrap.before(label); box.append(more);
    }
    // The whole table as a file, for a reader who wants to work on the rows elsewhere.
    if (rows.length > 4) {
      const note = make('span', 'pg-muted'); note.setAttribute('aria-live', 'polite');
      const name = (caption || 'rows').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
      const save = link('Save these rows as a CSV file', () => saveCsv(`${name}.csv`, asCsv(columns, view), (text) => { note.textContent = ' ' + text; }));
      save.className = 'pg-entity-more';
      const p = make('p'); p.append(save, note); box.append(p);
    }
    return box;
  };
  // The rows of one table as CSV: the headings, then every row, shown yet or not.
  const asCsv = (columns, rows) => {
    const cell = (column, row) => {
      // column[3], where a column has one, is the value as the file holds it, since the cell may shorten it.
      const made = column[3] ? column[3](row) : column[1](row);
      const text = made === null || made === undefined ? '' : typeof made === 'object' ? made.textContent : String(made);
      return /[",\n]/.test(text) ? '"' + text.replace(/"/g, '""') + '"' : text;
    };
    return [columns.map((column) => column[0]).join(','), ...rows.map((row) => columns.map((column) => cell(column, row)).join(','))].join('\n');
  };
  // say reports what became of the save, next to the button that asked for it. A caller that forgets it used to
  // throw here and save nothing, so it falls back to a no-op and the save still runs.
  const saveCsv = (name, text, report) => {
    const say = typeof report === 'function' ? report : () => {};
    say('Waiting for you to confirm the file…');
    Promise.resolve(window.claude && window.claude.use ? window.claude.use('downloads') : null)
      .then((downloads) => (downloads ? downloads.save({ filename: name, data: text }) : Promise.reject(new Error('no downloads'))))
      .then(() => say('Saved ' + name + '.'))
      .catch((err) => say(err && err.code === 'declined' ? 'Not saved.' : err && err.code === 'rate_limited' ? 'A save is already waiting for an answer; try again in a moment.' : 'The file could not be saved here.'));
  };
  // Shared with the sources card (papers.js), so one kind of folding table serves the whole page.
  window.pgRowTable = (columns, rows, caption, open) => table(columns, rows, caption, open);
  // Shared with the repository tables further down the page (repo-extras.js).
  window.pgSaveCsv = (name, columns, rows, say) => saveCsv(name, [columns.join(','), ...rows.map((row) => row.map((cell) => { const text = cell === null || cell === undefined ? '' : String(cell); return /[",\n]/.test(text) ? '"' + text.replace(/"/g, '""') + '"' : text; }).join(','))].join('\n'), say);
  const value = (v) => (tidy(v) === '' || !Number.isFinite(+v) ? -Infinity : +v);
  const byReports = (a, b) => value(b.reports) - value(a.reports) || value(b.reliability) - value(a.reliability) || (plain(a.perturbation) < plain(b.perturbation) ? -1 : 1);
  const relationCounts = (records) => Array.from(d3.rollup(records, (v) => v.length, (r) => tidy(r.relation) || 'not stated')).sort((a, b) => b[1] - a[1]).map(([relation, n]) => `${number(n)} ${relation}`).join(', ');
  const recordColumns = [['Relation', (r) => tidy(r.relation)], ['Grade', (r) => tidy(r.grade)], ['Weight', (r) => decimals(r.weight), true, (r) => tidy(r.weight)], ['Reports', (r) => tidy(r.reports), true], ['Reliability', (r) => reliabilityText(r.reliability), true, (r) => tidy(r.reliability)]];
  // The node file's own brain_expressed field, in the same words the Selected node card uses for it.
  const brainWord = (row) => (row.brain === '1' ? 'yes' : row.brain === '0' ? 'no' : '');
  const nodeLink = (idx, i) => { const row = idx.nodes[i]; return link(row.name, () => window.pgSelectNode(row.id), row.id); };
  // The record tables below use the four columns the evidence card explains, so each card says where to read them.
  const columnsNote = 'Grade, weight, reports and reliability are explained under "Symptom evidence records" further down this page.';
  const chainsOf = (test) => ((window.pgRepoRows || {}).chains || []).filter(test);
  const chainTable = (rows) => table([['Kind', (r) => plain(r.kind)], ['Perturbation', (r) => (r.perturbation_type === 'drug' ? entityLink('drug', r.perturbation) : tidy(r.perturbation))], ['Target', (r) => tidy(r.target_gene)], ['Direction', (r) => plain(r.direction)], ['Symptom', (r) => entityLink('symptom', r.symptom)], ['Relation', (r) => plain(r.relation)], ['Tier', (r) => tidy(r.tier)], ['Source', (r) => tidy(r.citation)]], rows, 'Validation chains');

  const drugBody = (idx, drug) => {
    const out = [], tables = window.pgRepoRows || {}, same = (r) => plain(r.drug) === plain(drug.name);
    out.push(make('p', 'pg-muted', drug.targets.length
      ? `Acts on ${plural(new Set(drug.targets.map((t) => +t.i)).size, 'graph node')}, drawn below with their neighbours. ${drug.records.length ? plural(drug.records.length, 'symptom record') + ': ' + relationCounts(drug.records) + '.' : 'No symptom record names it.'}`
      : 'The drug target file places it on no graph node, so the drawing is empty; the tables below still hold rows for it.'));
    if (drug.records.length) out.push(make('p', 'pg-muted', columnsNote));
    // A validation chain for this drug and that symptom, from the repository's table below.
    const chainOn = new Set(chainsOf((r) => r.perturbation_type === 'drug' && plain(r.perturbation) === plain(drug.name)).map((r) => plain(r.symptom) + '|' + plain(r.relation)));
    out.push(table([['Symptom', (r) => entityLink('symptom', r.symptom)], ...recordColumns].concat(chainOn.size ? [['Validation chain', (r) => (chainOn.has(plain(r.symptom) + '|' + plain(r.relation)) ? 'yes' : '')]] : []),
      drug.records.slice().sort((a, b) => (a.relation === b.relation ? byReports(a, b) : a.relation === 'relieves' ? -1 : 1)), 'Symptoms on record', true));
    if (idx && drug.targets.length) out.push(table([['Node', (t) => nodeLink(idx, +t.i)], ['Type', (t) => typeName[idx.nodes[+t.i].type]], ['What it is', (t) => idx.nodes[+t.i].description], ['Sign', (t) => (+t.sign > 0 ? '↑ ' : +t.sign < 0 ? '↓ ' : '') + tidy(t.sign), true, (t) => tidy(t.sign)], ['Share', (t) => decimals(t.share), true, (t) => tidy(t.share)], ['Brain-expressed', (t) => brainWord(idx.nodes[+t.i])]],
      drug.targets.filter((t) => idx.nodes[+t.i]), 'Where it acts; sign ↑ raises the node, ↓ lowers it, 0 gives no direction', !drug.records.length));
    const curated = (tables.targets || []).filter(same), sites = (tables.sites || []).filter(same), clearing = (tables.clearing || []).filter((r) => same(r) && r.enzyme_gene);
    if (curated.length) out.push(table([['Target', (r) => tidy(r.gene)], ['Action', (r) => plain(r.action_type)], ['Sign', (r) => tidy(r.sign), true], ['Affinity', (r) => (r.p_affinity ? r.p_affinity_type + ' ' + r.p_affinity : '')], ['Source', (r) => tidy(r.source)]], curated, 'Curated targets'));
    if (sites.length) out.push(table([['Target', (r) => tidy(r.gene)], ['Site', (r) => tidy(r.site)], ['Source', (r) => tidy(r.source)]], sites, 'Binding sites'));
    if (clearing.length) out.push(table([['Enzyme', (r) => tidy(r.enzyme_gene)], ['Who', (r) => tidy(r.fda_table_subgroup)], ['Reason', (r) => tidy(r.reason)]], clearing, 'Drug-clearing enzymes (FDA pharmacogenomic table)'));
    const chains = chainsOf((r) => r.perturbation_type === 'drug' && plain(r.perturbation) === plain(drug.name));
    if (chains.length) out.push(chainTable(chains));
    return out;
  };
  const symptomBody = (unused, symptom) => {
    const out = [], all = catalogue(), idx = window.pgIndex();
    const drugs = symptom.records.filter((r) => r.ptype === 'drug').sort(byReports), genes = symptom.records.filter((r) => r.ptype !== 'drug').sort(byReports);
    out.push(make('p', 'pg-muted', symptom.records.length
      ? `${plural(symptom.records.length, 'record')} (${relationCounts(symptom.records)}): ${plural(drugs.length, 'from a drug', 'from drugs')} and ${plural(genes.length, 'from a gene', 'from genes')}. They name ${plural(symptom.nodes.size, 'graph node')}` + (partsOf(symptom).length > 1 ? '; the buttons above choose which of them are drawn, with their neighbours.' : ', drawn below with their neighbours.')
      : 'No evidence record carries this name.'));
    if (symptom.records.length) out.push(make('p', 'pg-muted', columnsNote));
    // The crosswalk's target symptoms and the evidence table's symptoms are named separately; records can sit under the
    // name of one of the target's own HPO or MedDRA terms. Matched by name only.
    const finer = underOtherNames(symptom);
    if (finer.length) {
      const p = make('p', 'pg-muted', `Records under the name of one of its HPO or MedDRA terms (matched by name), ${symptom.records.length ? 'and not counted above' : 'whose nodes are the ones drawn below'}: `);
      finer.forEach((s, j) => p.append(j ? ', ' : '', entityLink('symptom', s.name), ` (${number(s.records.length)})`));
      p.className += ' pg-entity-links'; out.push(p);
    }
    if (drugs.length) out.push(table([['Drug', (r) => entityLink('drug', r.perturbation)], ...recordColumns], drugs, 'Drugs, most reports first', true));
    if (genes.length) out.push(table([['Gene', (r) => (idx && idx.byId.has('GENE:' + r.perturbation) ? link(r.perturbation, () => window.pgSelectNode('GENE:' + r.perturbation)) : r.perturbation)], ...recordColumns, ['Diseases', (r) => { const d = tidy(r.diseases).split(';').filter(Boolean); return d.slice(0, 3).join(', ') + (d.length > 3 ? `, ${d.length - 3} more` : ''); }]], genes, 'Genes, most reports first', !drugs.length));
    // The nodes the records name, most records first, counted here from the records themselves.
    if (idx) {
      const counts = new Map();
      for (const r of symptom.records) {
        const nodes = r.ptype === 'drug' ? (all.drugs.get(plain(r.perturbation)) || { targets: [] }).targets.map((t) => +t.i) : [+r.i];
        for (const i of nodes) { if (!counts.has(i)) counts.set(i, { i, records: 0, drugs: 0, genes: 0 }); const at = counts.get(i); at.records++; at[r.ptype === 'drug' ? 'drugs' : 'genes']++; }
      }
      const nodes = Array.from(counts.values()).filter((d) => idx.nodes[d.i]).sort((a, b) => b.records - a.records || (idx.nodes[a.i].name < idx.nodes[b.i].name ? -1 : 1));
      out.push(table([['Node', (d) => nodeLink(idx, d.i)], ['Type', (d) => typeName[idx.nodes[d.i].type]], ['What it is', (d) => idx.nodes[d.i].description], ['Records', (d) => number(d.records), true], ['From drugs', (d) => number(d.drugs), true], ['From genes', (d) => number(d.genes), true], ['Brain-expressed', (d) => brainWord(idx.nodes[d.i])], ['Degree', (d) => number(+idx.nodes[d.i].degree), true]],
        nodes, 'Graph nodes the records name'));
    }
    const row = symptom.crosswalk;
    if (row) out.push(table([['HPO', (r) => tidy(r.hpo_ids).split(';').join(', ') + (r.hpo_names ? ' (' + tidy(r.hpo_names).split(';').join(', ') + ')' : '')], ['MedDRA preferred terms', (r) => tidy(r.meddra_preferred_terms).split(';').join(', ')], ['Questionnaire item', (r) => tidy(r.questionnaire_item)], ['RDoC domain', (r) => plain(r.rdoc_domain)]], [row], 'How it is mapped'));
    const chains = chainsOf((r) => plain(r.symptom) === plain(symptom.name));
    if (chains.length) out.push(chainTable(chains));
    return out;
  };
  dash.draw('entity-title', (el) => { const e = window.pgEntityOf(); el.textContent = e ? `${e.name} (${e.kind === 'drug' ? 'study drug' : 'symptom'})` : '—'; });
  let drawnIn = null, drawnFor = null;
  dash.draw('entity-body', (el) => {
    const e = window.pgEntityOf(), found = e && find(e.kind, e.name);
    if (!found) { el.textContent = !e ? '—' : filesState() === 'error' ? 'The evidence files could not load, so there is nothing to show for it.' : 'Loading the evidence files…'; drawnFor = null; return; }
    // Left as it is while only the drawing's options change, so an opened table stays open.
    if (drawnIn === el && drawnFor === found && drawnFor.withIndex === !!window.pgIndex() && el.childElementCount) return;
    drawnIn = el; drawnFor = found; found.withIndex = !!window.pgIndex();
    el.replaceChildren(...(e.kind === 'drug' ? drugBody : symptomBody)(window.pgIndex(), found));
  });
  dash.draw('node-study-drugs', (el) => {
    const idx = window.pgIndex(), all = catalogue(), st2 = window.pgState;
    el.replaceChildren();
    if (!idx || st2.seedMode !== 'node') { el.textContent = 'Pick a node to see the study drugs that act on it.'; return; }
    if (!all) { el.textContent = filesState() === 'error' ? 'The drug target file could not load.' : 'Loading the drug target file…'; return; }
    const i = idx.byId.get(st2.seedId);
    const actOn = (node) => Array.from(all.drugs.values()).map((drug) => ({ drug, rows: drug.targets.filter((t) => +t.i === node) })).filter((d) => d.rows.length);
    let drugs = i === undefined ? [] : actOn(i), through = null;
    // The file names genes, so a protein's drugs sit on the gene that encodes it, and a reaction's or a complex's on
    // the genes behind the proteins that catalyse it or belong to it (the same walk the evidence card makes).
    if (i !== undefined && !drugs.length && window.pgEncodingGenes) {
      const genes = idx.nodes[i].type === 'p' ? window.pgEncodingGenes(idx, i)
        : (window.pgEvidenceNearby && window.pgEvidenceIndex() ? window.pgEvidenceNearby(idx, window.pgEvidenceIndex(), i).map((d) => d.gene) : []);
      const found = new Map();
      for (const gene of genes) for (const d of actOn(gene)) { if (!found.has(d.drug)) found.set(d.drug, { drug: d.drug, rows: d.rows, through: idx.nodes[gene] }); }
      if (found.size) { drugs = Array.from(found.values()); through = idx.nodes[i].type === 'p' ? drugs[0].through : null; }
    }
    if (!drugs.length) { el.textContent = 'No study drug in the drug target file acts on this node.'; return; }
    drugs.sort((a, b) => b.drug.records.length - a.drug.records.length || (plain(a.drug.name) < plain(b.drug.name) ? -1 : 1));
    const elsewhere = through ? 'the gene that encodes it, ' + through.name : drugs.some((d) => d.through) ? 'the genes behind it' : '';
    el.append(make('p', 'pg-muted', `${plural(drugs.length, 'study drug acts', 'study drugs act')} on ${elsewhere || 'this node'}, by the drug target file. Sign is the drug's direction on ${elsewhere ? 'that gene' : 'the node'} (↑ raises it, ↓ lowers it, 0 no direction given) and share is ${elsewhere ? 'that gene\u2019s' : 'this node\u2019s'} part of the drug's action. A drug with no symptom record still acts on its nodes.`),
      table([['Drug', (d) => entityLink('drug', d.drug.name)], ['Sign', (d) => (+d.rows[0].sign > 0 ? '↑ ' : +d.rows[0].sign < 0 ? '↓ ' : '') + tidy(d.rows[0].sign), true, (d) => tidy(d.rows[0].sign)], ['Share', (d) => decimals(d.rows[0].share), true, (d) => tidy(d.rows[0].share)], ['Nodes it acts on', (d) => number(new Set(d.drug.targets.map((t) => +t.i)).size), true], ['Symptom records', (d) => number(d.drug.records.length), true]].concat(drugs.some((d) => d.through) ? [['Through the gene', (d) => (d.through ? d.through.name : '')]] : []),
        drugs, 'Study drugs that act on this node', true));
  });
  // Four worked examples under the search box, for a reader who does not know what this page can be asked. Each one is
  // picked from the data rather than written in, so none of them can name something the build no longer holds: the gene
  // with the most records behind it, the study drug and the symptom with the most records, and a route from that gene to
  // a well-connected node two hops away.
  dash.draw('examples', (el) => {
    el.replaceChildren();
    const idx = window.pgIndex(), records = dash.data('evidence');
    if (!idx || records.status !== 'ok') { el.textContent = ''; return; }
    // Only while the reader has picked nothing: the opening view of the whole graph, with no entity card open.
    const st = window.pgState;
    const opening = st.seedMode !== 'node' && (!window.pgIsAllNodes || window.pgIsAllNodes(st)) && !window.pgEntityOf();
    if (!opening) { el.textContent = ''; return; }
    const evidence = window.pgEvidenceIndex && window.pgEvidenceIndex();
    if (!evidence) { el.textContent = ''; return; }
    const countFor = (name, which) => { const found = window.pgEntityFind(which, name); return found && found.records ? found.records.length : 0; };
    const mostRecorded = (which) => {
      const names = new Map();
      for (const row of records.data) {
        const name = String((which === 'drug' ? row.perturbation : row.symptom) || '').trim();
        if (!name) continue;
        if (which === 'drug' && String(row.ptype) !== 'drug') continue;
        names.set(name, (names.get(name) || 0) + 1);
      }
      let best = null, most = -1;
      for (const [name, count] of names) if (count > most) { best = name; most = count; }
      return best;
    };
    // The gene node that carries the most records, by the evidence index's own count per node.
    let gene = null, geneRecords = -1;
    for (const [node, rows] of evidence.byNode) {
      const row = idx.nodes[node];
      if (!row || row.type !== 'g' || !rows.length) continue;
      if (rows.length > geneRecords) { gene = node; geneRecords = rows.length; }
    }
    const drug = mostRecorded('drug'), symptom = mostRecorded('symptom');
    // A node two hops from that gene, well connected, so the route example always has a route.
    let other = null;
    if (gene !== null) {
      const firstHop = new Set();
      for (let q = idx.start[gene]; q < idx.start[gene + 1]; q++) { const e = idx.incident[q]; firstHop.add(idx.src[e] === gene ? idx.tgt[e] : idx.src[e]); }
      let bestDegree = -1;
      for (const near of firstHop) {
        for (let q = idx.start[near]; q < idx.start[near + 1]; q++) {
          const e = idx.incident[q], far = idx.src[e] === near ? idx.tgt[e] : idx.src[e];
          if (far === gene || firstHop.has(far)) continue;
          const degree = +idx.nodes[far].degree;
          if (Number.isFinite(degree) && degree > bestDegree) { bestDegree = degree; other = far; }
        }
      }
    }
    const buttons = [];
    const named = (row) => String(row.name == null ? row.id : row.name);
    if (gene !== null) buttons.push(['A gene: ' + named(idx.nodes[gene]), () => window.pgSelectNode(idx.nodes[gene].id)]);
    if (drug) buttons.push(['A study drug: ' + drug, () => window.pgSelectEntity('drug', drug)]);
    if (symptom) buttons.push(['A symptom: ' + symptom, () => window.pgSelectEntity('symptom', symptom)]);
    if (gene !== null && other !== null && window.pgChoosePathTo) {
      buttons.push(['A route: ' + named(idx.nodes[gene]) + ' to ' + named(idx.nodes[other]), () => { window.pgSelectNode(idx.nodes[gene].id); window.pgChoosePathTo(idx.nodes[other].id); }]);
    }
    if (!buttons.length) { el.textContent = ''; return; }
    el.append('Not sure where to start? Press one: ');
    buttons.forEach(([label, press], n) => {
      if (n) el.append(' ');
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'pg-example';
      button.textContent = label;
      button.addEventListener('click', press);
      el.append(button);
    });
  });
  const show = () => { const on = !!window.pgEntityOf(); document.querySelectorAll('#card-entity').forEach((card) => { card.hidden = !on; }); };
  const redraw = window.pgRedraw;
  window.pgRedraw = function () { show(); const out = redraw.apply(this, arguments); ['entity-title', 'entity-parts', 'entity-body', 'node-study-drugs', 'examples'].forEach((name) => dash.draw(name)); return out; };
  show();
  dash.onData(show);
})();
