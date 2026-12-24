// The cards about one picked node are put away while no single node is picked, instead of standing empty down the page;
// a line in "Selected node" then says what picking one brings. The whole tables of chains, signs and constants stay.
(function () {
  const needNode = ['pg-path', 'pg-box-controls'];
  const cards = ['card-neighbours', 'card-node-cells', 'card-node-evidence', 'card-node-constants', 'card-node-features', 'card-node-descriptors', 'card-node-drugs'];
  const show = () => {
    const idx = window.pgIndex(), st = window.pgState;
    // Until the graph has loaded nothing is known to be picked or not, so the cards stay as they are.
    if (!idx) return;
    const one = st.seedMode === 'node' && idx.byId.has(st.seedId);
    for (const id of cards) document.querySelectorAll('#' + id).forEach((card) => { card.hidden = !one; });
    document.querySelectorAll('#pg-node-jump').forEach((nav) => { nav.hidden = !one; });
    document.querySelectorAll('#pg-no-node').forEach((note) => { note.hidden = one; });
    // "Shortest paths from the picked node" needs one; a box picks out of a drawing, so it needs one drawn.
    document.querySelectorAll('#pg-path').forEach((box) => { box.hidden = !one; });
    document.querySelectorAll('#pg-box-controls').forEach((box) => { box.hidden = !(window.pgGraphMade && window.pgGraphMade.lastNodes); });
  };
  // The drawing says whether there is anything to pick out of (graph.js calls this when it has drawn or emptied).
  window.pgShowNodeCards = show;
  const redraw = window.pgRedraw;
  window.pgRedraw = function () { show(); return redraw.apply(this, arguments); };
  dash.onData(show);
})();
