// "Find in the drawing": the drawn nodes whose name, id or description matches every word typed (the same matching as
// the node search, pgFindMatches in ui.js) are brought forward and the rest faded (graph.js), so a node can be found
// among hundreds without a label on each. A closed group counts as matching when any member does. The search text is
// not part of a view: it stays as the drawing changes, and each new drawing is matched again.
(function () {
  const st = window.pgState;
  st.findDrawn = st.findDrawn || '';
  let matchedFor = null, matched = null;
  const matches = () => {
    const idx = window.pgIndex();
    if (!idx || st.findDrawn.length < 2) return null;
    if (matchedFor !== st.findDrawn || !matched || matched.idx !== idx) {
      matched = { idx, set: new Set(window.pgFindMatches(idx, st.findDrawn, Infinity).hits) };
      matchedFor = st.findDrawn;
    }
    return matched.set;
  };
  // The drawn nodes (graph.js's node data) that match, or null with no search.
  window.pgFoundIn = (nodeData) => {
    const set = matches();
    if (!set) return null;
    return new Set(nodeData.filter((d) => (d.group ? d.members.some((i) => set.has(i)) : set.has(d.i))));
  };
  dash.draw('find-count', (el) => {
    const set = matches(), made = window.pgGraphMade;
    if (!set) { el.textContent = ''; return; }
    const drawn = made && made.lastNodes ? made.lastNodes : [];
    const found = window.pgFoundIn(drawn);
    let inGroups = 0;
    for (const d of found) if (d.group) inGroups++;
    const n = found.size;
    if (!n) { el.textContent = set.size ? `None of the drawn nodes matches; ${pgFmt(set.size)} node${set.size === 1 ? '' : 's'} in the whole graph do${set.size === 1 ? 'es' : ''}.` : 'No node in the graph matches every word.'; return; }
    el.textContent = `${pgFmt(n)} of the drawn nodes match${n === 1 ? 'es' : ''}${inGroups ? ` (${pgFmt(inGroups)} of them closed groups holding a match)` : ''}, brought forward and named in the drawing${made && !made.usesCanvas ? ' where they carry a label' : ''}.`;
  });
  document.querySelectorAll('#pg-find-drawn').forEach((input) => {
    input.value = st.findDrawn;
    input.addEventListener('input', () => {
      st.findDrawn = input.value.trim();
      const made = window.pgGraphMade;
      if (window.pgShowFound && made && made.lastNodes) window.pgShowFound(window.pgFoundIn(made.lastNodes));
      dash.draw('find-count');
    });
  });
  const redraw = window.pgRedraw;
  window.pgRedraw = function () { const out = redraw.apply(this, arguments); dash.draw('find-count'); return out; };
})();
