// Papers. The source of some edges is written out with the PubMed number of the paper it rests on. This makes those
// papers findable by their number and draws the edges that name them, so a reader holding a paper can see what in the
// graph stands on it. Runs after entities.js, whose wrappers it wraps in turn.
(function () {
  const dash = window.dash;
  if (!dash) return;
  const KEY = 'paper:';
  let built = null;

  // One pass over the edges, kept until the index itself changes.
  const build = () => {
    const idx = window.pgIndex();
    if (!idx) return null;
    if (built && built.idx === idx) return built;
    const byPaper = new Map();
    // The graph has a few hundred distinct source codes and a quarter of a million edges, so each code's text is
    // read for PubMed numbers once rather than once per edge.
    const papersOfCode = new Map();
    const codePapers = (code) => {
      let found = papersOfCode.get(code);
      if (!found) {
        const written = window.pgSourceLabel(code) || '';
        found = { written, pmids: written.indexOf('PMID') < 0 ? [] : Array.from(new Set((written.match(/PMID:?\s*\d+/g) || []).map((m) => m.replace(/\D+/g, '')))) };
        papersOfCode.set(code, found);
      }
      return found;
    };
    for (let k = 0; k < idx.src.length; k++) {
      const code = codePapers(idx.esrc[k]);
      if (!code.pmids.length) continue;
      const written = code.written;
      for (const pmid of code.pmids) {
        let paper = byPaper.get(pmid);
        if (!paper) { paper = { pmid, edges: [], nodes: new Set(), written: new Set() }; byPaper.set(pmid, paper); }
        paper.edges.push(k);
        paper.nodes.add(idx.src[k]);
        paper.nodes.add(idx.tgt[k]);
        paper.written.add(written);
      }
    }
    built = { idx, byPaper };
    return built;
  };

  // A query is a paper when it is a bare PubMed number, "PMID 123…", or a PubMed address.
  const numberIn = (query) => {
    const text = String(query || '').trim();
    const bare = text.match(/^(?:pmid[:\s]*)?(\d{6,9})$/i);
    if (bare) return bare[1];
    const address = text.match(/pubmed\.ncbi\.nlm\.nih\.gov\/(\d{6,9})/i);
    return address ? address[1] : null;
  };

  window.pgFindPaper = (query) => {
    const pmid = numberIn(query), all = pmid && build();
    return all ? all.byPaper.get(pmid) || null : null;
  };
  window.pgPaperKey = (pmid) => KEY + pmid;
  // One source's own edges as a view of their own, for a curated source small enough to draw.
  const SOURCE = 'source:';
  const sourceEdges = (code) => {
    const idx = window.pgIndex();
    if (!idx) return null;
    if (!sourceEdges.kept || sourceEdges.kept.idx !== idx) sourceEdges.kept = { idx, byCode: new Map() };
    const byCode = sourceEdges.kept.byCode;
    if (!byCode.has(code)) {
      const edges = [], nodes = new Set();
      for (let k = 0; k < idx.src.length; k++) if (idx.esrc[k] === code) { edges.push(k); nodes.add(idx.src[k]); nodes.add(idx.tgt[k]); }
      byCode.set(code, { code, edges, nodes });
    }
    return byCode.get(code);
  };
  window.pgSourceOf = () => {
    const key = window.pgState && window.pgState.subsystem;
    return key && key.indexOf(SOURCE) === 0 ? sourceEdges(key.slice(SOURCE.length)) : null;
  };
  window.pgSelectSource = (code) => {
    const found = sourceEdges(code);
    if (!found || !found.edges.length) return false;
    window.pgState.seedMode = 'subsystem';
    window.pgState.subsystem = SOURCE + code;
    if (window.pgRedraw) window.pgRedraw();
    dash.draw('subsystem-select');
    if (window.pgMoveToDrawing) window.pgMoveToDrawing();
    return true;
  };
  window.pgPaperOf = () => {
    const key = window.pgState && window.pgState.subsystem;
    const all = key && key.indexOf(KEY) === 0 ? build() : null;
    return all ? all.byPaper.get(key.slice(KEY.length)) || null : null;
  };

  // The nodes the drawing takes as its seeds, and the words the status line uses for them.
  const members = window.pgSubsystemMembers;
  window.pgSubsystemMembers = (idx, key) => {
    // Best-connected first, as the other node groups are, so a node limit keeps the hubs of a source's own edges
    // rather than whichever nodes the edge file happens to list first.
    const byDegree = (list) => list.sort((a, b) => (+idx.nodes[b].degree) - (+idx.nodes[a].degree) || a - b);
    if (String(key || '').indexOf(SOURCE) === 0) { const found = sourceEdges(String(key).slice(SOURCE.length)); return found ? byDegree(Array.from(found.nodes)) : []; }
    if (String(key || '').indexOf(KEY) !== 0) return members(idx, key);
    const paper = (build() || { byPaper: new Map() }).byPaper.get(String(key).slice(KEY.length));
    return paper ? byDegree(Array.from(paper.nodes)) : [];
  };
  const what = window.pgSubsystemWhat;
  window.pgSubsystemWhat = (key) => {
    if (String(key || '').indexOf(KEY) === 0) return `nodes of the edges whose source names PMID ${String(key).slice(KEY.length)}`;
    if (String(key || '').indexOf(SOURCE) === 0) {
      const code = String(key).slice(SOURCE.length), written = window.pgSourceLabel(code) || code;
      return `nodes of the edges whose source is ${written.length > 60 ? written.slice(0, 59) + '\u2026' : written}`;
    }
    return what(key);
  };


  // The papers named by the sources of one node's own edges, for the Selected node card (graph.js draws the row).
  window.pgNodePapers = (row) => {
    const idx = window.pgIndex(), all = build();
    if (!idx || !all || !row) return [];
    const i = idx.byId.get(row.id);
    if (i === undefined) return [];
    const papers = new Set();
    for (let p = idx.start[i]; p < idx.start[i + 1]; p++) {
      const written = window.pgSourceLabel(idx.esrc[idx.incident[p]]) || '';
      for (const match of written.match(/PMID:?\s*\d+/g) || []) papers.add(match.replace(/\D+/g, ''));
    }
    const out = [];
    for (const pmid of Array.from(papers).slice(0, 8)) {
      const button = make('button', '', 'PMID ' + pmid);
      button.type = 'button'; button.title = 'Open the edges that rest on this paper';
      button.addEventListener('click', () => window.pgSelectPaper(pmid));
      out.push(button);
    }
    if (papers.size > 8) out.push(make('span', 'pg-muted', `and ${papers.size - 8} more`));
    return out;
  };

  // Which of the drawn edges rest on the picked paper, for the drawing's own marking (graph.js).
  window.pgPaperMark = (drawn) => {
    const picked = window.pgPaperOf() || window.pgSourceOf(), idx = window.pgIndex();
    if (!picked || !idx) return null;
    // Marking every edge of a large source would fade nothing and cost a pass over all of them.
    if (picked.edges.length > 4000) return null;
    const paper = picked;
    const ends = new Set();
    for (const k of paper.edges) { ends.add(idx.src[k]); ends.add(idx.tgt[k]); }
    const pairs = new Set(paper.edges.map((k) => idx.src[k] + ':' + idx.tgt[k]).concat(paper.edges.map((k) => idx.tgt[k] + ':' + idx.src[k])));
    const nodes = new Set((drawn || []).filter((n) => !n.group && ends.has(n.i)));
    return { nodes, link: (l) => !l.source.group && !l.target.group && pairs.has(l.source.i + ':' + l.target.i) };
  };

  window.pgSelectPaper = (pmid) => {
    const paper = (build() || { byPaper: new Map() }).byPaper.get(String(pmid));
    if (!paper) return false;
    // Without the seed mode the drawing would stay on whatever node was picked before, and the paper would do nothing.
    window.pgState.seedMode = 'subsystem';
    window.pgState.subsystem = KEY + paper.pmid;
    if (window.pgRedraw) window.pgRedraw();
    dash.draw('subsystem-select');
    if (window.pgMoveToDrawing) window.pgMoveToDrawing();
    return true;
  };

  const make = (tag, cls, text) => { const el = document.createElement(tag); if (cls) el.className = cls; if (text !== undefined) el.textContent = text; return el; };
  // The page's own words for a node type (core.js), so a Reactome set and a membrane potential read as themselves.
  const typeWord = (type) => (typeof typeName !== 'undefined' && typeName[type]) || type;

  const body = (idx, paper) => {
    const out = [];
    const link = make('a', '', 'PMID ' + paper.pmid + ' at PubMed');
    link.href = `https://pubmed.ncbi.nlm.nih.gov/${paper.pmid}/`;
    link.target = '_blank'; link.rel = 'noopener noreferrer';
    const head = make('p', 'pg-muted');
    head.append(`The source of ${paper.edges.length} edge${paper.edges.length === 1 ? '' : 's'} names this paper, over ${paper.nodes.size} nodes. The drawing keeps those edges clear and fades the rest. `, link);
    out.push(head);
    const rows = paper.edges.map((k) => {
      const from = idx.nodes[idx.src[k]], to = idx.nodes[idx.tgt[k]];
      return [from.name, typeWord(from.type), window.pgRelLabel(idx.rel[k]), to.name, typeWord(to.type), window.pgSourceLabel(idx.esrc[k])];
    });
    // The two node names are buttons, as they are in the neighbour table, so a reader can step from the paper to a node.
    const nodeButton = (row) => { const button = make('button', '', row.name); button.type = 'button'; button.title = 'Pick this node'; button.addEventListener('click', () => window.pgSelectNode(row.id)); return button; };
    // Nearly every paper is named by one source, so that text is given once above the table rather than on every row.
    const oneSource = paper.written.size === 1 ? Array.from(paper.written)[0] : null;
    if (oneSource) out.push(make('p', 'pg-muted', 'Source as written: ' + oneSource));
    const table = make('table', 'pg-table'), headRow = make('tr'), thead = make('thead');
    for (const column of ['From', 'Type', 'Relation', 'To', 'Type', oneSource ? 'The edge' : 'Source as written']) headRow.append(make('th', '', column));
    thead.append(headRow);
    table.append(thead);
    const tbody = make('tbody');
    paper.edges.slice(0, 40).forEach((k, at) => {
      const tr = make('tr');
      rows[at].forEach((cell, column) => {
        // The source cell opens a row under this one with what stands behind the edge (edges.js).
        if (column === 0 || column === 3) {
          const td = make('td');
          td.append(nodeButton(idx.nodes[column === 0 ? idx.src[k] : idx.tgt[k]]));
          tr.append(td);
        } else if (column === 5 && window.pgEdgeDetails) {
          const td = make('td'), button = make('button', '', oneSource ? 'What stands behind it' : cell || 'none given');
          button.type = 'button'; button.title = 'What stands behind this edge'; button.setAttribute('aria-expanded', 'false');
          button.addEventListener('click', () => {
            const open = tr.nextElementSibling && tr.nextElementSibling.classList.contains('pg-edge-row');
            if (open) tr.nextElementSibling.remove();
            else {
              const more = make('tr', 'pg-edge-row'), cell2 = make('td');
              cell2.colSpan = 6; cell2.append(window.pgEdgeDetails(idx, k));
              more.append(cell2); tr.after(more);
            }
            button.setAttribute('aria-expanded', String(!open));
          });
          td.append(button); tr.append(td);
        } else tr.append(make('td', '', cell));
      });
      tbody.append(tr);
    });
    table.append(tbody);
    const wrap = make('div', 'pg-tablewrap');
    wrap.append(table);
    out.push(wrap);
    if (rows.length > 40) out.push(make('p', 'pg-muted', `The first 40 of ${rows.length} edges are shown. The file below holds them all.`));
    if (window.pgSaveCsv) {
      const save = make('button', 'pg-entity-save', 'Save these rows as a CSV file');
      save.type = 'button';
      // The note carries what became of the save, and the save needs it: without a way to report, it throws.
      const note = make('span', 'pg-muted', ''); note.setAttribute('aria-live', 'polite');
      save.addEventListener('click', () => window.pgSaveCsv(`pmid-${paper.pmid}-edges.csv`, ['From', 'From type', 'Relation', 'To', 'To type', 'Source as written'], rows, (text) => { note.textContent = ' ' + text; }));
      out.push(save, note);
    }
    return out;
  };

  // Every source the edge file names, so the graph's own backbone and its papers can be read without knowing a number.
  // The counts are kept per graph, since the edge note asks for one source's count on every edge it opens.
  const sourceCounts = () => {
    const idx = window.pgIndex();
    if (!idx) return null;
    if (!sourceCounts.kept || sourceCounts.kept.idx !== idx) {
      const counts = new Map();
      for (let k = 0; k < idx.src.length; k++) counts.set(idx.esrc[k], (counts.get(idx.esrc[k]) || 0) + 1);
      sourceCounts.kept = { idx, counts };
    }
    return sourceCounts.kept.counts;
  };
  window.pgSourceEdgeCount = (code) => { const counts = sourceCounts(); return counts ? counts.get(code) || 0 : 0; };
  // How many edges a source may have before the page stops offering to draw it whole: the marking's own cap, so a
  // drawn source always carries its marking.
  window.pgSourceDrawable = 4000;
  const sourceRows = () => {
    const counts = sourceCounts();
    if (!counts) return null;
    return Array.from(counts.entries())
      .map(([code, edges]) => {
        const written = window.pgSourceLabel(code) || code;
        const papers = Array.from(new Set((written.match(/PMID:?\s*\d+/g) || []).map((m) => m.replace(/\D+/g, ''))));
        return { code, written, edges, papers };
      })
      .sort((a, b) => b.edges - a.edges || (a.written < b.written ? -1 : 1));
  };
  dash.draw('edge-sources', (el) => {
    const rows = sourceRows();
    if (!rows) {
      const broken = dash.data('nodes').status === 'error' || dash.data('edges').status === 'error';
      el.textContent = broken ? 'The graph files could not load, so the sources cannot be listed.' : 'Loading the graph files…';
      return;
    }
    if (el.dataset.drawnFor === String(rows.length) && el.childElementCount) return;
    el.dataset.drawnFor = String(rows.length);
    const papersCell = (row) => {
      if (!row.papers.length) return '';
      const box = document.createElement('span');
      row.papers.forEach((pmid, at) => {
        if (at) box.append(', ');
        const button = make('button', '', 'PMID ' + pmid);
        button.type = 'button'; button.title = 'Open the edges that rest on this paper';
        button.addEventListener('click', () => window.pgSelectPaper(pmid));
        box.append(button);
      });
      return box;
    };
    const drawCell = (row) => {
      if (row.edges > window.pgSourceDrawable) return '';
      const button = make('button', '', 'Draw them');
      button.type = 'button'; button.title = 'Draw the nodes of this source\u2019s edges, with its edges marked';
      button.addEventListener('click', () => window.pgSelectSource(row.code));
      return button;
    };
    const parts = [];
    if (window.pgRowTable) {
      parts.push(window.pgRowTable([
        ['Source as written', (row) => row.written],
        ['Edges', (row) => row.edges.toLocaleString(), true, (row) => row.edges],
        ['Papers it names', papersCell, false, (row) => row.papers.join('; ')],
        ['In the drawing', drawCell, false, () => ''],
      ], rows, 'Sources in the edge file', true));
    }
    if (window.pgSaveCsv) {
      const save = make('button', 'pg-entity-save', 'Save these rows as a CSV file');
      save.type = 'button';
      const note = make('span', 'pg-muted', ''); note.setAttribute('aria-live', 'polite');
      save.addEventListener('click', () => window.pgSaveCsv('edge-sources.csv', ['Source as written', 'Edges', 'Papers it names'], rows.map((row) => [row.written, row.edges, row.papers.join('; ')]), (text) => { note.textContent = ' ' + text; }));
      parts.push(save, note);
    }
    el.replaceChildren(...parts);
  });
  // A row of examples under the search box, taken from the data itself so nothing here can point at a name the files do
  // not hold. It answers the reader who cannot know what is in the graph until they have looked.
  dash.draw('try-these', (el) => {
    const idx = window.pgIndex(), lists = window.pgEntityLists ? window.pgEntityLists() : null;
    if (!idx || !lists) { el.replaceChildren(); return; }
    const most = (entities) => entities.slice().sort((a, b) => b.records.length - a.records.length)[0];
    const drug = most(lists.drugs), symptom = most(lists.symptoms);
    const ev = window.pgEvidenceIndex ? window.pgEvidenceIndex() : null;
    let gene = null;
    if (ev) {
      let best = 0;
      for (const [i, n] of ev.symptomsOf) { const row = idx.nodes[i]; if (row && row.type === 'g' && n > best) { best = n; gene = row; } }
    }
    // The example paper is taken from the source labels, not from the paper index, so opening the page does not pay
    // for a pass over every edge before anyone has asked for one.
    const counts = sourceCounts();
    let paper = null, mostEdges = 0;
    if (counts) for (const [code, edges] of counts) {
      if (edges <= mostEdges) continue;
      const written = window.pgSourceLabel(code) || '';
      if (written.indexOf('PMID') < 0) continue;
      const pmid = (written.match(/PMID:?\s*(\d+)/) || [])[1];
      if (pmid) { paper = { pmid }; mostEdges = edges; }
    }
    const picks = [];
    if (drug) picks.push([drug.name, () => window.pgSelectEntity('drug', drug.name)]);
    if (symptom) picks.push([symptom.name, () => window.pgSelectEntity('symptom', symptom.name)]);
    if (gene) picks.push([gene.name, () => window.pgSelectNode(gene.id)]);
    if (paper) picks.push(['PMID ' + paper.pmid, () => window.pgSelectPaper(paper.pmid)]);
    if (!picks.length) { el.replaceChildren(); return; }
    const parts = [make('span', '', 'Try one:')];
    picks.forEach(([label, pick], at) => {
      if (at) parts.push(make('span', '', '·'));
      const button = make('button', '', label);
      button.type = 'button';
      button.addEventListener('click', () => { pick(); if (window.pgMoveToDrawing) window.pgMoveToDrawing(); });
      parts.push(button);
    });
    el.replaceChildren(...parts);
  });
  dash.draw('paper-title', (el) => { const paper = window.pgPaperOf(); el.textContent = paper ? 'PMID ' + paper.pmid : '—'; });
  let drawnFor = null;
  dash.draw('paper-body', (el) => {
    const paper = window.pgPaperOf(), idx = window.pgIndex();
    if (!paper || !idx) { el.textContent = '—'; drawnFor = null; return; }
    if (drawnFor === paper && el.childElementCount) return;
    drawnFor = paper;
    el.replaceChildren(...body(idx, paper));
  });
  const show = () => { const on = !!window.pgPaperOf(); document.querySelectorAll('#card-paper').forEach((card) => { card.hidden = !on; }); };
  const redraw = window.pgRedraw;
  window.pgRedraw = function () { show(); const out = redraw.apply(this, arguments); ['paper-title', 'paper-body'].forEach((name) => dash.draw(name)); dash.draw('subsystem-select'); return out; };
  show();
  dash.onData(show);
})();
