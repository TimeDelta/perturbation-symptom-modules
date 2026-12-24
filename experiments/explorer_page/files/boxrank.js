// How the box selection (boxpick.js) ranks the nodes inside the box, set by "Rank the box by" beside "Select an area":
// - degree in the whole graph (the default, as everywhere else on the page);
// - edges within the drawing: the node's edges to other drawn nodes, an edge into a closed group counting once for
//   each member it reaches, so a node that ties the drawn nodes together ranks above a hub whose edges mostly leave it;
// - symptoms with evidence: how many symptoms the node has evidence for (evidence.js), so the node most tied to
//   symptoms ranks first.
// Taking this file out leaves the box ranking by whole-graph degree, with no control shown for it.
(function () {
  const measures = {
    degree: () => ({ word: 'degree', of: (d) => +d.row.degree }),
    drawn: () => {
      const made = window.pgGraphMade, within = new Map();
      for (const l of (made && made.lastLinks) || []) {
        const n = l.count || 1;
        within.set(l.source, (within.get(l.source) || 0) + n);
        within.set(l.target, (within.get(l.target) || 0) + n);
      }
      return { word: 'edges within the drawing', of: (d) => within.get(d) || 0 };
    },
    evidence: () => ({ word: 'symptoms with evidence', of: (d) => (window.pgEvidenceCount ? +window.pgEvidenceCount(+d.row.i) || 0 : 0) }),
    drugs: () => ({ word: 'study drugs acting on it', of: (d) => (window.pgDrugsOnNode ? +window.pgDrugsOnNode(+d.row.i) || 0 : 0) }),
  };
  let chosen = 'degree';
  window.pgBoxScore = () => (measures[chosen] || measures.degree)();
  document.querySelectorAll('#pg-box-rank').forEach((sel) => {
    sel.hidden = false;
    sel.value = chosen;
    sel.addEventListener('change', () => { chosen = measures[sel.value] ? sel.value : 'degree'; });
  });
  document.querySelectorAll('#pg-box-rank-label').forEach((el) => { el.hidden = false; });
})();
