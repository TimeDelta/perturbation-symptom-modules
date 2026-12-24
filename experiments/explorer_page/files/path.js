// Shortest paths between the picked node and a second node. With a node picked and a second node chosen under "Shortest
// paths from the picked node to", the drawing shows the nodes that lie on shortest paths between the two in place of
// the picked node's neighbourhood. A path counts edges. The search runs under the drawing's own filters: switched-off
// relations are not followed, and hidden currency metabolites and (with "Brain-expressed genes only") genes not
// expressed in brain are not passed through. Edges are followed either way unless "Follow edge direction" is ticked,
// when a path runs only from the source of each edge to its target. The hops setting does not apply.
// When the shortest paths hold more nodes than 'Most nodes drawn' allows, whole paths are drawn, as many as fit, the
// first one always; a path whose nodes are better connected is taken earlier. Nothing here is fitted: the paths
// follow from the graph file and the filters.
(() => {
  const st = window.pgState;
  st.pathTo = st.pathTo || null;
  st.pathDirected = !!st.pathDirected;
  st.pathQuery = '';
  const PATHS_MOST = 400;
  const typeLabel = (row) => (typeof typeName === 'object' && typeName[row.type]) || String(row.type);
  const nodeLabel = (row) => row.name + (row.type === 'm' && row.comp ? ' [' + window.pgCompLabel(row.comp) + ']' : '');

  // The path view is on only with one node picked, a second node chosen, and the two different.
  const pathOn = (idx, s) => {
    if (s.seedMode !== 'node' || !s.pathTo || s.pathTo === s.seedId) return false;
    return !idx || (idx.byId.has(s.seedId) && idx.byId.has(s.pathTo));
  };
  window.pgPathOn = (s) => pathOn(window.pgIndex(), s || st);

  // Breadth-first distances from `start` under the filters; `forward` follows edges source to target, `backward` target
  // to source, and neither direction (undirected) when `directed` is false.
  const distances = (idx, s, start, backward, keep) => {
    const dist = new Int32Array(idx.nodes.length).fill(-1);
    dist[start] = 0;
    let frontier = [start];
    for (let h = 1; frontier.length; h++) {
      const next = [];
      for (const u of frontier) {
        for (let p = idx.start[u]; p < idx.start[u + 1]; p++) {
          const k = idx.incident[p];
          if (s.relsOff.has(idx.rel[k])) continue;
          const out = idx.src[k] === u;
          if (s.pathDirected && out === backward) continue;
          const v = out ? idx.tgt[k] : idx.src[k];
          if (dist[v] >= 0 || !keep(v)) continue;
          dist[v] = h; next.push(v);
        }
      }
      frontier = next;
    }
    return dist;
  };

  // The shortest paths themselves: distances from both ends, the nodes whose two distances add up to the shortest
  // length, the number of shortest paths (counted through those layers), and whole paths listed one by one, each
  // taking at every step the best-connected next node not yet used where it can, until PATHS_MOST paths.
  window.pgShortestPaths = function (idx, s) {
    const kept = window.pgPathKept, key = JSON.stringify([s.seedId, s.pathTo, s.pathDirected, Array.from(s.relsOff).sort(), s.hideCurrency, s.brainOnly]);
    if (kept && kept.idx === idx && kept.key === key) return kept.result;
    const from = idx.byId.get(s.seedId), to = idx.byId.get(s.pathTo), nodes = idx.nodes;
    const keep = (i) => {
      if (i === from || i === to) return true;
      const row = nodes[i];
      if (s.hideCurrency && row.currency === '1') return false;
      if (s.brainOnly && row.type === 'g' && row.brain !== '1') return false;
      return true;
    };
    const dFrom = distances(idx, s, from, false, keep), dTo = distances(idx, s, to, true, keep);
    const length = dFrom[to];
    let result;
    if (length < 0) result = { from, to, length: -1, paths: [], count: 0, onPath: 0 };
    else {
      // Layers of the nodes on some shortest path, and each one's next steps toward `to`.
      const layers = Array.from({ length: length + 1 }, () => []);
      for (let i = 0; i < nodes.length; i++) if (dFrom[i] >= 0 && dTo[i] >= 0 && dFrom[i] + dTo[i] === length) layers[dFrom[i]].push(i);
      const onPath = layers.reduce((sum, layer) => sum + layer.length, 0);
      const nextOf = new Map();
      for (let h = 0; h < length; h++) {
        for (const u of layers[h]) {
          const steps = new Set();
          for (let p = idx.start[u]; p < idx.start[u + 1]; p++) {
            const k = idx.incident[p];
            if (s.relsOff.has(idx.rel[k])) continue;
            const out = idx.src[k] === u;
            if (s.pathDirected && !out) continue;
            const v = out ? idx.tgt[k] : idx.src[k];
            if (dFrom[v] === h + 1 && dTo[v] === length - h - 1) steps.add(v);
          }
          nextOf.set(u, Array.from(steps).sort((a, b) => (+nodes[b].degree) - (+nodes[a].degree) || a - b));
        }
      }
      // Number of shortest paths, counted from `to` back (kept as a float; past 2^53 it is approximate).
      const ways = new Map([[to, 1]]);
      for (let h = length - 1; h >= 0; h--) for (const u of layers[h]) ways.set(u, (nextOf.get(u) || []).reduce((sum, v) => sum + (ways.get(v) || 0), 0));
      const count = ways.get(from) || 0;
      // Whole paths, one at a time: each step prefers a next node no earlier path used, then the best-connected one.
      const used = new Set([from, to]), paths = [];
      const seenPaths = new Set();
      for (let tries = 0; paths.length < PATHS_MOST && tries < PATHS_MOST * 4; tries++) {
        const path = [from];
        let u = from;
        while (u !== to) {
          const steps = nextOf.get(u) || [];
          const fresh = steps.find((v) => !used.has(v) && (ways.get(v) || 0) > 0);
          u = fresh !== undefined ? fresh : steps[tries % Math.max(1, steps.length)];
          if (u === undefined) break;
          path.push(u);
        }
        if (u !== to) break;
        const text = path.join(',');
        if (seenPaths.has(text)) { if (path.every((v) => used.has(v))) break; continue; }
        seenPaths.add(text);
        paths.push(path);
        path.forEach((v) => used.add(v));
        if (used.size >= onPath) break;
      }
      result = { from, to, length, paths, count, onPath };
    }
    window.pgPathKept = { idx, key, result };
    return result;
  };

  // In the path view the "reach" is the nodes of the listed paths, in the order the paths add them, with their distance
  // from the picked node as their hop. Both ends count as picked, so both are outlined and labelled.
  const reach = window.pgReach;
  window.pgReach = function (idx, s) {
    if (!pathOn(idx, s)) return reach(idx, s);
    const found = window.pgShortestPaths(idx, s);
    const order = [found.from, found.to], hopOf = new Map([[found.from, 0], [found.to, Math.max(0, found.length)]]), ends = [];
    for (const path of found.paths) {
      path.forEach((v, h) => { if (!hopOf.has(v)) { hopOf.set(v, h); order.push(v); } });
      ends.push(order.length);
    }
    return { seeds: [found.from, found.to], order, hopOf, pathEnds: ends, path: found };
  };
  // A limit on drawn nodes keeps whole paths: the cut moves back to the end of the last path that fits.
  const take = window.pgTake;
  window.pgTake = function (idx, s, r, size) {
    if (!r.pathEnds) return take(idx, s, r, size);
    let cut = Math.min(size, r.order.length);
    if (cut < r.order.length) { const fit = r.pathEnds.filter((e) => e <= cut); cut = fit.length ? fit[fit.length - 1] : Math.min(r.order.length, r.pathEnds[0] || cut); }
    const hood = take(idx, s, r, cut);
    hood.path = r.path; hood.truncated = false; hood.pathsDrawn = r.pathEnds.filter((e) => e <= hood.order.length).length;
    return hood;
  };
  // The path settings are part of what is drawn: the neighbourhood cache, the layout cache and the view history.
  const groupingKey = window.pgGroupingKey;
  window.pgGroupingKey = (s) => groupingKey(s) + (pathOn(window.pgIndex(), s) ? ' path ' + JSON.stringify([s.pathTo, !!s.pathDirected]) : '');
  const viewOf = window.pgViewOf;
  // Only a view with a path end carries the path fields, so every other view (the opening view among them) reads exactly
  // as before and still matches its kept layout (layout-cache.js keys a layout by the view's text).
  window.pgViewOf = (s) => (s.pathTo ? Object.assign(viewOf(s), { pathTo: s.pathTo, pathDirected: !!s.pathDirected }) : viewOf(s));
  const goToView = window.pgGoToView;
  window.pgGoToView = function (at) {
    const history = window.pgHistory;
    if (at >= 0 && at < history.views.length && at !== history.at) {
      const view = history.views[at].view;
      st.pathTo = view.pathTo || null; st.pathDirected = !!view.pathDirected;
      document.querySelectorAll('#pg-path-directed').forEach((box) => { box.checked = st.pathDirected; });
    }
    goToView(at);
    showClear();
  };

  // ---- Controls ----
  const redraw = () => { window.pgRedraw(); dash.draw('path-matches'); dash.draw('path-status'); showClear(); };
  const showClear = () => document.querySelectorAll('#pg-path-clear').forEach((btn) => { btn.disabled = !st.pathTo; });
  const choose = (id) => {
    st.pathTo = id; st.pathQuery = '';
    document.querySelectorAll('#pg-path-search').forEach((input) => { input.value = ''; });
    redraw();
  };
  // For the details shown by a click (inspect.js): shortest paths from the picked node to the clicked one.
  window.pgChoosePathTo = choose;
  document.querySelectorAll('#pg-path-search').forEach((input) => {
    input.addEventListener('input', () => { st.pathQuery = input.value.trim(); dash.draw('path-matches'); });
    input.addEventListener('keydown', (ev) => {
      if (ev.key !== 'Enter') return;
      const idx = window.pgIndex(); if (!idx) return;
      const hit = window.pgFindMatches(idx, st.pathQuery, 1).hits[0];
      if (hit !== undefined) choose(idx.nodes[hit].id);
    });
  });
  document.querySelectorAll('#pg-path-directed').forEach((box) => box.addEventListener('change', () => { st.pathDirected = box.checked; redraw(); }));
  document.querySelectorAll('#pg-path-clear').forEach((btn) => btn.addEventListener('click', () => { st.pathTo = null; redraw(); }));
  showClear();
  // Picking a node or a subsystem elsewhere changes the path's start, or switches the path view off, so the status follows.
  const redrawAll = window.pgRedraw;
  window.pgRedraw = function () { redrawAll(); dash.draw('path-status'); showClear(); };

  dash.draw('path-matches', (ul) => {
    ul.replaceChildren();
    const idx = window.pgIndex();
    if (!idx || st.pathQuery.length < 2) return;
    const found = window.pgFindMatches(idx, st.pathQuery, 12);
    for (const i of found.hits) {
      const row = idx.nodes[i];
      const li = document.createElement('li'), btn = document.createElement('button');
      btn.type = 'button';
      btn.textContent = `${nodeLabel(row)} · ${typeLabel(row)}`;
      btn.addEventListener('click', () => choose(row.id));
      li.appendChild(btn); ul.appendChild(li);
    }
    if (!found.hits.length) { const li = document.createElement('li'); li.className = 'pg-muted'; li.textContent = 'No node matches every word of that search.'; ul.appendChild(li); }
  });

  // One edge between two neighbouring path nodes, written as the relation with its direction.
  const stepText = (idx, s, u, v) => {
    for (let p = idx.start[u]; p < idx.start[u + 1]; p++) {
      const k = idx.incident[p];
      if (s.relsOff.has(idx.rel[k])) continue;
      const out = idx.src[k] === u, w = out ? idx.tgt[k] : idx.src[k];
      if (w !== v || (s.pathDirected && !out)) continue;
      return out ? ` —${window.pgRelLabel(idx.rel[k])}→ ` : ` ←${window.pgRelLabel(idx.rel[k])}— `;
    }
    return ' — ';
  };
  dash.draw('path-status', (el) => {
    el.replaceChildren();
    const idx = window.pgIndex();
    if (!idx || !st.pathTo) return;
    if (!idx.byId.has(st.pathTo)) { el.textContent = 'The chosen end node is not in this graph.'; return; }
    const toRow = idx.nodes[idx.byId.get(st.pathTo)];
    if (st.seedMode !== 'node') { el.textContent = `Path to ${nodeLabel(toRow)} is set aside while a subsystem or group is picked: pick a single node to see the paths.`; return; }
    if (st.seedId === st.pathTo) { el.textContent = 'The picked node and the path’s end are the same node: pick another end.'; return; }
    const found = window.pgShortestPaths(idx, st), fromRow = idx.nodes[found.from];
    if (found.length < 0) {
      el.textContent = `No path from ${nodeLabel(fromRow)} to ${nodeLabel(toRow)}${st.pathDirected ? ' along edge directions' : ''} under these filters. Switched-off edge types, hidden currency metabolites and "Brain-expressed genes only" all close off routes.`;
      return;
    }
    const hood = window.pgNeighbourhood(idx, st);
    const many = found.count === 1 ? 'one shortest path' : `${found.count > 1e15 ? 'more than 10^15' : pgFmt(found.count)} shortest paths`;
    const head = document.createElement('p');
    head.textContent = `From ${nodeLabel(fromRow)} to ${nodeLabel(toRow)}: ${found.length} edge${found.length > 1 ? 's' : ''}${st.pathDirected ? ' along edge directions' : ', edges followed either way'}, ${many} through ${pgFmt(found.onPath)} nodes. ` +
      (hood.order.length < found.onPath
        ? `The node limit leaves room for ${pgFmt(hood.pathsDrawn || 0)} whole path${hood.pathsDrawn === 1 ? '' : 's'} (${pgFmt(hood.order.length)} of the ${pgFmt(found.onPath)} nodes), best-connected nodes first; every edge among the drawn nodes is shown. Raise "Most nodes drawn" for more.`
        : 'Every node on a shortest path is drawn, with every edge among them.');
    // The drawn paths written out, up to LIST_MOST of them; "Show" brings one path forward in the drawing and fades
    // the rest (graph.js), and pressing it again, or another path's, lets it go.
    const LIST_MOST = 10;
    const drawnPaths = hood.order.length < found.onPath ? found.paths.slice(0, hood.pathsDrawn || 1) : found.paths;
    const listed = drawnPaths.slice(0, LIST_MOST);
    const canShow = true;
    const lead = document.createElement('p');
    // Three cases, so the line never reads "the first 4 of the 4": more paths than are listed, all of them listed but
    // not all the shortest paths drawn, or every path there is.
    // The node limit is named only where it is actually cutting the drawing.
    const cut = hood.order.length < found.onPath;
    const others = found.count > drawnPaths.length
      ? (cut ? ' (the other shortest paths reuse these nodes in another order, or the node limit leaves them out)' : ' (the other shortest paths run through these same nodes in another order)')
      : '';
    const show = canShow ? '; "Show" brings one forward in the drawing:' : ':';
    lead.textContent = listed.length === 1 ? 'The path:'
      : drawnPaths.length > listed.length ? `The first ${listed.length} of the ${pgFmt(drawnPaths.length)} drawn paths${others}${show}`
      : `The ${pgFmt(drawnPaths.length)} drawn paths${others}${show}`;
    const list = document.createElement('ol'); list.className = 'pg-path-list';
    const buttons = [];
    window.pgShowPath && window.pgShowPath(null);
    listed.forEach((seq, n) => {
      const item = document.createElement('li');
      const text = document.createElement('span');
      text.textContent = seq.map((v, h) => (h ? stepText(idx, st, seq[h - 1], v) : '') + nodeLabel(idx.nodes[v])).join('');
      if (canShow && listed.length > 1) {
        const btn = document.createElement('button'); btn.type = 'button'; btn.className = 'pg-path-show'; btn.textContent = 'Show';
        btn.setAttribute('aria-pressed', 'false'); btn.setAttribute('aria-label', `Show path ${n + 1} in the drawing`);
        btn.addEventListener('click', () => {
          const on = btn.getAttribute('aria-pressed') !== 'true';
          buttons.forEach((b) => b.setAttribute('aria-pressed', b === btn && on ? 'true' : 'false'));
          if (window.pgShowPath) window.pgShowPath(on ? seq : null);
        });
        buttons.push(btn); item.append(btn, ' ');
      }
      item.append(text); list.append(item);
    });
    el.append(head, lead, list);
  });
  dash.draw('path-status');
})();
