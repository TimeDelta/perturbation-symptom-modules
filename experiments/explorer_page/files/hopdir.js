// "Edges followed" beside Hops: both ways (the default), outward only, or inward only. Outward follows an edge from the
// node it is written from to the node it is written to, as from A to B in "A activates B"; inward follows it back.
// pgReach (core.js) does the following; this file makes the setting part of the neighbourhood's key, the view
// history and the status line, and switches the control off where hops do not apply ("All nodes"). A view with both
// ways carries no direction field, so every earlier view, the opening one among them, reads as before and still
// matches its kept layout (layout-cache.js keys a layout by the view's text).
(function () {
  const st = window.pgState;
  const dirOf = (s) => (s.hopDir === 'out' || s.hopDir === 'in' ? s.hopDir : 'both');
  const applies = (s) => !(window.pgIsAllNodes && window.pgIsAllNodes(s));
  const groupingKey = window.pgGroupingKey;
  window.pgGroupingKey = (s) => groupingKey(s) + (dirOf(s) !== 'both' && applies(s) ? ' dir ' + dirOf(s) : '');
  const viewOf = window.pgViewOf;
  window.pgViewOf = (s) => (dirOf(s) !== 'both' ? Object.assign(viewOf(s), { hopDir: dirOf(s) }) : viewOf(s));
  const goToView = window.pgGoToView;
  window.pgGoToView = function (at) {
    const history = window.pgHistory;
    if (at >= 0 && at < history.views.length && at !== history.at) {
      st.hopDir = history.views[at].view.hopDir || 'both';
      document.querySelectorAll('#pg-hop-dir').forEach((sel) => { sel.value = st.hopDir; });
    }
    goToView(at);
  };
  // Words for the status line under the drawing (graph.js), after "within n hops of X".
  window.pgHopDirWords = (s) => ({ out: ', following edges outward from it only', in: ', following edges inward to it only' })[dirOf(s)] || '';
  const showDir = () => document.querySelectorAll('#pg-hop-dir').forEach((sel) => { sel.disabled = !applies(window.pgState); });
  document.querySelectorAll('#pg-hop-dir').forEach((sel) => {
    sel.value = dirOf(st);
    sel.addEventListener('change', () => { st.hopDir = sel.value; window.pgRedraw(); });
  });
  const redraw = window.pgRedraw;
  window.pgRedraw = function () { showDir(); return redraw.apply(this, arguments); };
  showDir();
})();
