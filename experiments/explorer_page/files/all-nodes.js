// "All nodes" in the subsystem and group list: every node in the graph is picked, so nothing is limited by subsystem.
// The picked nodes come best-connected first (by degree), so under 'Most nodes drawn' the drawing shows the hubs of
// the whole graph; 'No limit on nodes drawn' takes every node (with the usual go-ahead above pgStaticAbove drawn nodes,
// laid out once on the canvas). 'Hide currency metabolites' and 'Brain-expressed genes only' apply to the picked nodes.
// The compartment buttons pick from the whole graph here: their counts are the whole graph's, and with compartments
// picked only their nodes are taken before the limit, so the limit is spent on the picked compartments.
(() => {
  const KEY = 'all:nodes';
  window.pgAllNodesKey = KEY;
  const isAll = (st) => st.seedMode === 'subsystem' && st.subsystem === KEY;
  window.pgIsAllNodes = isAll;
  // A node row's compartment button, as pgFocusOf gives it for a drawn node.
  const focusOfRow = (row) => {
    // Genes count in the nucleus or the mitochondrion, where the drawing places them (pgPlaceOf in graph.js).
    const comp = window.pgPlaceOf ? window.pgPlaceOf(row) : String(row.comp || '');
    if (comp && !comp.includes(';')) return comp;
    return row.type === 'r' ? '~tr' : '~gp';
  };
  const allowed = (st, row) => !(st.hideCurrency && row.currency === '1') && !(st.brainOnly && row.type === 'g' && row.brain !== '1');
  // Every allowed node, best-connected first, with the whole graph's count per compartment button.
  const base = (idx, st) => {
    const key = [st.hideCurrency, st.brainOnly].join('|');
    const kept = window.pgAllNodesBase;
    if (kept && kept.idx === idx && kept.key === key) return kept;
    const list = [], counts = new Map();
    idx.nodes.forEach((row, i) => {
      if (!allowed(st, row)) return;
      list.push(i);
      const c = focusOfRow(row);
      counts.set(c, (counts.get(c) || 0) + 1);
    });
    list.sort((a, b) => (+idx.nodes[b].degree) - (+idx.nodes[a].degree) || a - b);
    window.pgAllNodesBase = { idx, key, list, counts };
    return window.pgAllNodesBase;
  };
  window.pgAllNodesCounts = (idx, st) => { const b = base(idx, st); return { counts: b.counts, total: b.list.length }; };
  const members = window.pgSubsystemMembers;
  window.pgSubsystemMembers = function (idx, key) {
    if (key !== KEY) return members(idx, key);
    const st = window.pgState, b = base(idx, st);
    const focus = window.pgFocusSet ? window.pgFocusSet(st, b.counts) : null;
    return focus ? b.list.filter((i) => focus.has(focusOfRow(idx.nodes[i]))) : b.list.slice();
  };
  const what = window.pgSubsystemWhat;
  window.pgSubsystemWhat = (key) => (key === KEY ? 'nodes of the whole graph' : what(key));
  // The compartment picks change which nodes are taken, so they are part of the neighbourhood's key here.
  // Hops are ignored here, so changing them does not change the neighbourhood either.
  const groupingKey = window.pgGroupingKey;
  window.pgGroupingKey = (st) => (isAll(st) ? groupingKey(Object.assign({}, st, { hops: 0 })) + ' all ' + window.pgFocusKey(st) : groupingKey(st));
  // Every node is already picked, so the hops setting is ignored: no neighbours are added past the picked nodes (with
  // compartments picked, that keeps the drawing to them). The hops control is switched off while "All nodes" is on.
  const reach = window.pgReach;
  window.pgReach = (idx, st) => reach(idx, isAll(st) ? Object.assign({}, st, { hops: 0 }) : st);
  const showHops = () => {
    const off = isAll(window.pgState);
    // The reason is a note written in the page under the control, shown or hidden here (a tooltip would not show on a
    // touch screen, and the page's text is not written by scripts).
    document.querySelectorAll('#pg-hops').forEach((sel) => { sel.disabled = off; });
    document.querySelectorAll('#pg-hops-off').forEach((note) => { note.hidden = !off; });
  };
  const redraw = window.pgRedraw;
  window.pgRedraw = function () { showHops(); return redraw.apply(this, arguments); };
  showHops();
})();
