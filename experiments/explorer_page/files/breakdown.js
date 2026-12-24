// Breakdowns behind four bar charts. Clicking a row of Edges by relation, Metabolite nodes by compartment, Symptom
// evidence records or Reaction properties opens a pop-up that splits the row's count further. Each split is a calc
// over the attached files, so Sources shows how it is worked out. Every calc gives rows of { row, part, label, count }:
// row is the chart row's key, part names the split.
dash.calc('relation_breakdown', {
  title: 'Edges of each relation, split further',
  description: 'Edge rows of each relation counted by evidence source and by the node types the edge joins (from, to).',
  inputs: ['edges', 'nodes', 'edge_codes'],
  fn: (edges, nodes, edgeCodes) => {
    const typeNames = { m: 'metabolite', r: 'reaction', g: 'gene', p: 'protein', e: 'Reactome complex or set', v: 'membrane potential', d: 'drug', a: 'allele' };
    const sourceNames = { O: 'OmniPath', H: 'Human-GEM', T: 'CollecTRI', G: 'Human-GEM gene rule', M: 'OmniPath small molecule' };
    for (const row of edgeCodes || []) if (row.kind === 'src' && row.name) sourceNames[row.code] = row.name;
    const typeOf = (i) => { const node = nodes[+i]; return node ? typeNames[node.type] || String(node.type) : 'unknown'; };
    const counts = new Map();
    const add = (row, part, label) => { const key = row + '\u0001' + part + '\u0001' + label; counts.set(key, (counts.get(key) || 0) + 1); };
    for (const edge of edges) {
      add(edge.r, 'Evidence source', sourceNames[edge.src] || (edge.src ? String(edge.src) : 'not stated'));
      add(edge.r, 'Node types joined', typeOf(edge.s) + ' → ' + typeOf(edge.t));
    }
    return Array.from(counts, ([key, count]) => { const [row, part, label] = key.split('\u0001'); return { row, part, label, count }; }).sort((a, b) => b.count - a.count);
  },
});
dash.calc('compartment_breakdown', {
  title: 'Metabolites of each compartment by class',
  description: 'Metabolite node rows of each compartment counted by node class (the class that sets the node shape).',
  inputs: ['nodes', 'node_classes'],
  fn: (nodes, classes) => {
    const classOf = new Map();
    for (const row of classes || []) classOf.set(+row.i, row.node_class);
    const counts = new Map();
    for (const node of nodes) {
      if (node.type !== 'm') continue;
      const key = node.comp + '\u0001Metabolite class\u0001' + (classOf.get(+node.i) || 'no class');
      counts.set(key, (counts.get(key) || 0) + 1);
    }
    return Array.from(counts, ([key, count]) => { const [row, part, label] = key.split('\u0001'); return { row, part, label, count }; }).sort((a, b) => b.count - a.count);
  },
});
dash.calc('evidence_breakdown', {
  title: 'Evidence records of each symptom, split further',
  description: 'Distinct evidence records (one perturbation, one symptom, one relation) of each symptom counted by evidence class and grade, by relation and by perturbation type.',
  inputs: ['evidence'],
  fn: (rows) => {
    const seen = new Set(), counts = new Map();
    const add = (row, part, label) => { const key = row + '\u0001' + part + '\u0001' + label; counts.set(key, (counts.get(key) || 0) + 1); };
    for (const r of rows) {
      const record = [r.perturbation, r.ptype, r.symptom, r.relation].join('|');
      if (seen.has(record)) continue;
      seen.add(record);
      add(r.symptom, 'Evidence class and grade', r.class + ', grade ' + r.grade);
      add(r.symptom, 'Relation', r.relation === null || r.relation === '' ? 'not stated' : String(r.relation));
      add(r.symptom, 'Perturbation type', r.ptype === null || r.ptype === '' ? 'not stated' : String(r.ptype));
    }
    return Array.from(counts, ([key, count]) => { const [row, part, label] = key.split('\u0001'); return { row, part, label, count }; }).sort((a, b) => b.count - a.count);
  },
});
dash.calc('reaction_breakdown', {
  title: 'Reactions with each property, split further',
  description: 'Reaction nodes that are reversible, that are transport reactions, and that have no catalysed-by edge (the Reaction properties counts), each counted by reaction class and by Human-GEM subsystem.',
  inputs: ['nodes', 'edges', 'node_classes'],
  fn: (nodes, edges, classes) => {
    const classOf = new Map();
    for (const row of classes || []) classOf.set(+row.i, row.node_class);
    const withGene = new Set();
    for (const edge of edges) if (edge.r === 'C') { withGene.add(+edge.s); withGene.add(+edge.t); }
    const counts = new Map();
    const add = (row, part, label) => { const key = row + '\u0001' + part + '\u0001' + label; counts.set(key, (counts.get(key) || 0) + 1); };
    for (const node of nodes) {
      if (node.type !== 'r') continue;
      const has = { reversible: node.reversible === '1', transport: node.transport === '1', 'no catalyst edge': !withGene.has(+node.i) };
      for (const property in has) {
        if (!has[property]) continue;
        add(property, 'Reaction class', classOf.get(+node.i) || 'no class');
        add(property, 'Subsystem', node.subsystem || 'no subsystem');
      }
    }
    return Array.from(counts, ([key, count]) => { const [row, part, label] = key.split('\u0001'); return { row, part, label, count }; }).sort((a, b) => b.count - a.count);
  },
});

(function () {
  // Which calc splits which chart, and how a clicked row names itself. The evidence chart's rows carry no data, so
  // the symptom is read from the row's own label. Each line of a split opens in place to show what is behind it:
  // the evidence records, the edges' end nodes, the metabolites or the reactions.
  const charts = {
    'card-relations': { calc: 'relation_breakdown', key: (r) => r.code, name: (r) => r.relation, unit: 'edges', detail: relationDetail },
    'card-compartments': { calc: 'compartment_breakdown', key: (r) => String(r.comp), name: (r) => r.compartment, unit: 'metabolite nodes', detail: compartmentDetail },
    'card-evidence': { calc: 'evidence_breakdown', key: (r) => r.symptom, name: (r) => r.symptom, unit: 'records', detail: evidenceDetail },
    'card-reaction-flags': { calc: 'reaction_breakdown', key: (r) => r.property, name: (r) => 'Reactions: ' + r.property, unit: 'reactions', detail: reactionDetail },
  };
  const SHOWN = 12, LIST_MOST = 500, ENDS_MOST = 100;
  const fmt = (n) => (typeof pgFmt === 'function' ? pgFmt(n) : d3.format(',')(n));
  const plural = (n, one, many) => fmt(n) + ' ' + (n === 1 ? one : many || one + 's');
  let pick = null, opener = null;
  const pops = () => document.querySelectorAll('#pg-breakdown');
  // Closing hands the keyboard back to the chart row that opened the pop-up, if that row is still drawn.
  const close = () => {
    pick = null;
    pops().forEach((pop) => { pop.hidden = true; });
    if (opener && opener.isConnected && document.activeElement && document.activeElement.closest && document.activeElement.closest('#pg-breakdown')) opener.focus();
    opener = null;
  };
  // Opens the pop-up for one chart row, placed at (clientX, clientY): the pointer for a click, the row itself for a key.
  const openRow = (cardId, rowEl, clientX, clientY, fromKey) => {
    const chart = charts[cardId], datum = d3.select(rowEl).datum(), first = rowEl.firstElementChild;
    if (datum && chart.key) pick = { chart, key: chart.key(datum), name: chart.name(datum), open: new Set() };
    else if (!chart.key && first && first.tagName.toLowerCase() === 'text') pick = { chart, key: first.textContent, name: first.textContent, open: new Set() };
    else return false;
    opener = rowEl;
    pops().forEach((pop) => {
      pop.hidden = false;
      pop.scrollTop = 0;
      const frame = pop.parentElement.getBoundingClientRect();
      pop.style.left = Math.max(8, Math.min(clientX - frame.left - 24, frame.width - pop.offsetWidth - 8)) + 'px';
      pop.style.top = (clientY - frame.top + 14) + 'px';
      if (fromKey) { const closeButton = pop.querySelector('#pg-breakdown-close'); if (closeButton) closeButton.focus(); }
    });
    ['breakdown-title', 'breakdown-open', 'breakdown'].forEach((name) => dash.draw(name));
    return true;
  };
  for (const cardId of Object.keys(charts)) {
    document.querySelectorAll('#' + cardId).forEach((card) => {
      card.addEventListener('click', (ev) => {
        const rowEl = ev.target.closest ? ev.target.closest('svg > g') : null;
        if (!rowEl || !card.contains(rowEl)) return;
        if (openRow(cardId, rowEl, ev.clientX, ev.clientY, false)) ev.stopPropagation();
      });
      // Enter or Space on a chart row (each row is a button for the keyboard, see pgOpenableRows) opens it as a click does.
      card.addEventListener('keydown', (ev) => {
        if (ev.key !== 'Enter' && ev.key !== ' ') return;
        const rowEl = ev.target.closest ? ev.target.closest('svg > g') : null;
        if (!rowEl || !card.contains(rowEl) || rowEl !== ev.target) return;
        const box = rowEl.getBoundingClientRect();
        if (openRow(cardId, rowEl, box.left + 24, box.bottom - 14, true)) { ev.preventDefault(); ev.stopPropagation(); }
      });
    });
  }
  document.querySelectorAll('#pg-breakdown-close').forEach((btn) => btn.addEventListener('click', close));
  document.addEventListener('click', (ev) => { if (pick && !(ev.target.closest && ev.target.closest('#pg-breakdown'))) close(); });
  document.addEventListener('keydown', (ev) => { if (ev.key === 'Escape' && pick) close(); });

  // ---- Small builders ----
  const make = (tag, cls, text) => { const node = document.createElement(tag); if (cls) node.className = cls; if (text !== undefined) node.textContent = text; return node; };
  // A table of rows; numeric lists the columns to right-align. A cell may be text or { text, title }.
  function listTable(head, rows, numeric) {
    const table = make('table', 'pg-table');
    const tr = make('tr');
    head.forEach((h, j) => { const th = make('th', numeric.includes(j) ? 'pg-n' : '', h); tr.appendChild(th); });
    const thead = make('thead'); thead.appendChild(tr);
    const tbody = make('tbody');
    for (const row of rows) {
      const line = make('tr');
      row.forEach((cell, j) => {
        const td = make('td', numeric.includes(j) ? 'pg-n' : '');
        if (cell && cell.nodeType) td.appendChild(cell);
        else if (cell && typeof cell === 'object') { td.textContent = cell.text; if (cell.title) td.title = cell.title; }
        else td.textContent = cell === undefined || cell === null ? '' : String(cell);
        line.appendChild(td);
      });
      tbody.appendChild(line);
    }
    table.append(thead, tbody);
    return table;
  }
  const note = (text) => make('p', 'pg-muted pg-break-note', text);
  const loading = (names, what) => {
    const res = names.map((name) => dash.data(name) || { status: 'loading' });
    if (res.some((r) => r.status === 'loading')) return `Loading ${what}…`;
    if (res.some((r) => r.status !== 'ok' || !r.data)) return `The ${what} could not load.`;
    return null;
  };
  const nodeName = (nodes, i) => { const node = nodes[i]; return node ? node.name || node.id : 'row ' + i; };
  // A name in a breakdown picks that node, as a name does everywhere else on the page; the pop-up closes with it.
  const nodeButton = (nodes, i) => {
    const node = nodes[i];
    if (!node) return 'row ' + i;
    const btn = make('button', 'pg-inline-link', node.name || node.id);
    btn.type = 'button'; btn.title = 'Pick ' + (node.name || node.id);
    btn.addEventListener('click', (ev) => { ev.stopPropagation(); close(); window.pgSelectNode(node.id); if (window.pgMoveToDrawing) window.pgMoveToDrawing(); });
    return btn;
  };

  // ---- What is behind one line of a split ----
  // Each takes the chart row's key, the split's name and the set of labels on the line (several for the "more" line)
  // and gives a fragment for the scrolling box or a sentence.

  // Evidence records of the symptom, counted as the calc counts them: one record per perturbation, perturbation type,
  // symptom and relation, its class and grade taken from its first row. A record has one row per graph node it names.
  function evidenceDetail(symptom, part, labels) {
    const wait = loading(['evidence', 'drug_targets', 'nodes'], 'evidence records');
    if (wait) return wait;
    const nodes = dash.data('nodes').data;
    const labelOf = {
      'Evidence class and grade': (r) => r.class + ', grade ' + r.grade,
      Relation: (r) => (r.relation === null || r.relation === '' ? 'not stated' : String(r.relation)),
      'Perturbation type': (r) => (r.ptype === null || r.ptype === '' ? 'not stated' : String(r.ptype)),
    }[part];
    const records = new Map();
    for (const r of window.pgEvidenceRows() || []) {
      if (r.symptom !== symptom) continue;
      const key = [r.perturbation, r.ptype, r.symptom, r.relation].join('|');
      let rec = records.get(key);
      if (!rec) { rec = { first: r, nodes: new Map() }; records.set(key, rec); }
      const i = +r.i;
      if (!rec.nodes.has(i)) rec.nodes.set(i, +r.sign);
    }
    const list = Array.from(records.values()).filter((rec) => labelOf && labels.has(labelOf(rec.first)));
    if (!list.length) return 'No record matches this line.';
    const num = (v) => (v === null || v === '' || !Number.isFinite(+v) ? -Infinity : +v);
    list.sort((a, b) => num(b.first.reports) - num(a.first.reports) || num(b.first.reliability) - num(a.first.reliability) || String(a.first.perturbation).localeCompare(String(b.first.perturbation)));
    const showRelation = part !== 'Relation', showClass = part !== 'Evidence class and grade';
    const hasDiseases = list.some((rec) => rec.first.diseases);
    const head = ['Perturbation'].concat(showRelation ? ['Relation'] : [], showClass ? ['Class, grade'] : [], ['Reports', 'Reliability', 'Graph nodes it names'], hasDiseases ? ['Diseases'] : []);
    const relCol = 1 + (showRelation ? 1 : 0) + (showClass ? 1 : 0);
    // Four decimals, as the file carries them: two would show every reliability as 1.00 or 0.99.
    const two = d3.format('.4~f');
    const rows = list.map(({ first: r, nodes: named }) => {
      const names = Array.from(named, ([i, sign]) => (sign > 0 ? '↑ ' : sign < 0 ? '↓ ' : '') + nodeName(nodes, i));
      const cells = [r.perturbation + (r.ptype === 'drug' ? ' (drug)' : '')];
      if (showRelation) cells.push(r.relation === null || r.relation === '' ? 'not stated' : r.relation);
      if (showClass) cells.push(r.class + ', ' + r.grade);
      cells.push(r.reports === null ? '' : r.reports, Number.isFinite(+r.reliability) && r.reliability !== null && r.reliability !== '' ? two(+r.reliability) : r.reliability);
      cells.push({ text: names.length > 4 ? names.slice(0, 4).join(', ') + `, ${fmt(names.length - 4)} more` : names.join(', '), title: names.join(', ') });
      if (hasDiseases) { const d = String(r.diseases || '').split(';').filter(Boolean); cells.push({ text: d.length > 2 ? d.slice(0, 2).join(', ') + `, ${fmt(d.length - 2)} more` : d.join(', '), title: d.join(', ') }); }
      return cells;
    });
    const perturbations = new Set(list.map((rec) => rec.first.perturbation)).size;
    const reached = new Set(); list.forEach((rec) => rec.nodes.forEach((s, i) => reached.add(i)));
    const out = document.createDocumentFragment();
    out.append(note(`${plural(list.length, 'record')} from ${plural(perturbations, 'perturbation')}, naming ${plural(reached.size, 'graph node')}. Most reports first. ↑ the perturbation raises the node, ↓ it lowers it.`),
      listTable(head, rows, [relCol, relCol + 1]));
    return out;
  }

  // Edges of the relation on this line, by the nodes they start and end at.
  function relationDetail(code, part, labels) {
    const wait = loading(['edges', 'nodes'], 'edges');
    if (wait) return wait;
    const nodes = dash.data('nodes').data, codes = dash.data('edge_codes');
    const typeNames = { m: 'metabolite', r: 'reaction', g: 'gene', p: 'protein', e: 'Reactome complex or set', v: 'membrane potential', d: 'drug', a: 'allele' };
    const sourceNames = { O: 'OmniPath', H: 'Human-GEM', T: 'CollecTRI', G: 'Human-GEM gene rule', M: 'OmniPath small molecule' };
    if (codes && codes.status === 'ok') for (const row of codes.data || []) if (row.kind === 'src' && row.name) sourceNames[row.code] = row.name;
    const typeOf = (i) => { const node = nodes[+i]; return node ? typeNames[node.type] || String(node.type) : 'unknown'; };
    const labelOf = part === 'Evidence source' ? (e) => sourceNames[e.src] || (e.src ? String(e.src) : 'not stated') : (e) => typeOf(e.s) + ' → ' + typeOf(e.t);
    const from = new Map(), to = new Map();
    let count = 0;
    for (const e of dash.data('edges').data) {
      if (e.r !== code || !labels.has(labelOf(e))) continue;
      count++;
      from.set(+e.s, (from.get(+e.s) || 0) + 1);
      to.set(+e.t, (to.get(+e.t) || 0) + 1);
    }
    if (!count) return 'No edge matches this line.';
    const out = document.createDocumentFragment();
    out.append(note(`${plural(count, 'edge')} from ${plural(from.size, 'node')} to ${plural(to.size, 'node')}. The nodes with the most of these edges at each end:`));
    for (const [title, ends] of [['At the start of the edge', from], ['At the end of the edge', to]]) {
      const top = Array.from(ends).sort((a, b) => b[1] - a[1] || nodeName(nodes, a[0]).localeCompare(nodeName(nodes, b[0])));
      out.append(make('h4', '', top.length > ENDS_MOST ? `${title}: the ${fmt(ENDS_MOST)} of ${fmt(top.length)} nodes with most edges` : title),
        listTable(['Node', 'Type', 'Edges'], top.slice(0, ENDS_MOST).map(([i, n]) => [nodeButton(nodes, i), typeOf(i), fmt(n)]), [2]));
    }
    return out;
  }

  // Node lists for the two node charts: most edges first, at most LIST_MOST rows.
  function nodeList(found, what, head, cells) {
    if (!found.length) return `No ${what} matches this line.`;
    found.sort((a, b) => (+b.row.degree || 0) - (+a.row.degree || 0) || String(a.row.name || a.row.id).localeCompare(String(b.row.name || b.row.id)));
    const out = document.createDocumentFragment();
    out.append(note(found.length > LIST_MOST ? `${plural(found.length, what)}; the ${fmt(LIST_MOST)} with the most edges are listed.` : `${plural(found.length, what)}, most edges first.`),
      listTable(head, found.slice(0, LIST_MOST).map(cells), [head.length - 1]));
    return out;
  }
  const classMap = () => { const map = new Map(); for (const row of dash.data('node_classes').data || []) map.set(+row.i, row.node_class); return map; };

  function compartmentDetail(comp, part, labels) {
    const wait = loading(['nodes', 'node_classes'], 'metabolites');
    if (wait) return wait;
    const classOf = classMap(), found = [];
    dash.data('nodes').data.forEach((row, i) => { if (row.type === 'm' && String(row.comp) === comp && labels.has(classOf.get(+row.i) || 'no class')) found.push({ i, row }); });
    const nodes = dash.data('nodes').data;
    return nodeList(found, 'metabolite', ['Metabolite', 'Id', 'Degree'], ({ i, row }) => [nodeButton(nodes, i), row.id, fmt(+row.degree || 0)]);
  }

  function reactionDetail(property, part, labels) {
    const wait = loading(['nodes', 'edges', 'node_classes'], 'reactions');
    if (wait) return wait;
    const classOf = classMap(), withGene = new Set();
    for (const edge of dash.data('edges').data) if (edge.r === 'C') { withGene.add(+edge.s); withGene.add(+edge.t); }
    const byClass = part === 'Reaction class', found = [];
    dash.data('nodes').data.forEach((row, i) => {
      if (row.type !== 'r') return;
      const has = property === 'reversible' ? row.reversible === '1' || row.reversible === 1 : property === 'transport' ? row.transport === '1' || row.transport === 1 : property === 'no catalyst edge' ? !withGene.has(+row.i) : false;
      if (!has) return;
      const label = byClass ? classOf.get(+row.i) || 'no class' : row.subsystem || 'no subsystem';
      if (labels.has(label)) found.push({ i, row });
    });
    const all = dash.data('nodes').data;
    return nodeList(found, 'reaction', ['Reaction', 'Id', byClass ? 'Subsystem' : 'Class', 'Degree'],
      ({ i, row }) => [nodeButton(all, i), row.id, byClass ? row.subsystem || '' : classOf.get(+row.i) || 'no class', fmt(+row.degree || 0)]);
  }

  // The "more" line opens to the lines it groups.
  function restDetail(rest, total) {
    const share = d3.format('.1%');
    const out = document.createDocumentFragment();
    out.append(note(`The ${plural(rest.length, 'line')} not shown above, largest first. Each is counted the same way.`),
      listTable(['Line', 'Count', 'Share'], rest.map((r) => [r.label, fmt(r.count), share(r.count / total)]), [1, 2]));
    return out;
  }

  dash.draw('breakdown-title', (el) => { el.textContent = pick ? pick.name : '—'; });
  // From the symptom chart's breakdown into the explorer: the same symptom, with its records and the nodes they name.
  dash.draw('breakdown-open', (el) => {
    el.replaceChildren();
    if (!pick || pick.chart !== charts['card-evidence'] || !window.pgSelectEntity || !window.pgEntityFind) return;
    if (!window.pgEntityFind('symptom', pick.key)) return;
    const btn = make('button', '', `Open ${pick.name} in the explorer`);
    btn.type = 'button';
    btn.addEventListener('click', () => { const name = pick.key; close(); window.pgSelectEntity('symptom', name); });
    el.appendChild(btn);
  });
  dash.draw('breakdown', (el) => {
    el.replaceChildren();
    if (!pick) { el.textContent = '—'; return; }
    const res = dash.data(pick.chart.calc);
    if (res.status === 'loading') { el.textContent = 'Working out the breakdown…'; return; }
    if (res.status !== 'ok' || !res.data) { el.textContent = 'The breakdown could not be worked out.'; return; }
    const rows = res.data.filter((r) => r.row === pick.key);
    if (!rows.length) { el.textContent = 'There is nothing to split in this row.'; return; }
    const share = d3.format('.1%'), current = pick;
    for (const [part, list] of d3.group(rows, (r) => r.part)) {
      const total = d3.sum(list, (r) => r.count), rest = list.slice(SHOWN);
      const head = make('h3', '', `${part}: ${fmt(total)} ${current.chart.unit}`);
      const table = make('table', 'pg-table pg-break');
      const cols = make('colgroup'); cols.append(make('col'), make('col', 'pg-break-num'), make('col', 'pg-break-num'));
      const tbody = make('tbody');
      table.append(cols, tbody);
      const addRow = (label, count, fill) => {
        const openKey = part + '\u0001' + label;
        const line = make('tr', 'pg-break-row');
        const first = make('td'), button = make('button', 'pg-expand', label);
        button.type = 'button'; button.setAttribute('aria-expanded', 'false');
        first.appendChild(button);
        line.append(first, make('td', 'pg-n', fmt(count)), make('td', 'pg-n', share(count / total)));
        const more = make('tr', 'pg-break-more'), cell = make('td');
        cell.colSpan = 3; more.hidden = true; more.appendChild(cell);
        const toggle = (open) => {
          button.setAttribute('aria-expanded', String(open));
          more.hidden = !open;
          if (!open) { current.open.delete(openKey); return; }
          current.open.add(openKey);
          const box = make('div', 'pg-break-scroll');
          let got;
          try { got = fill(); } catch (err) { got = 'This line could not be broken down.'; }
          if (typeof got === 'string') box.appendChild(note(got)); else box.appendChild(got);
          cell.replaceChildren(box);
        };
        line.addEventListener('click', () => toggle(more.hidden));
        tbody.append(line, more);
        if (current.open.has(openKey)) toggle(true);
      };
      for (const r of list.slice(0, SHOWN)) addRow(r.label, r.count, () => current.chart.detail(current.key, part, new Set([r.label])));
      if (rest.length) addRow(`${fmt(rest.length)} more, together`, d3.sum(rest, (r) => r.count), () => restDetail(rest, total));
      el.append(head, table);
    }
  });
})();
