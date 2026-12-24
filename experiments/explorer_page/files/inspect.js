// "Clicking a node in the drawing": either recentre the drawing on it (the default, as before), or show its details
// under the drawing and leave the drawing as it is. With details, nothing is redrawn and no view is added to the
// back and forward history; the details carry a button to recentre on the node and, when a single node is picked,
// one for the shortest paths from it to the clicked node. The cards further down stay on the picked node.
(function () {
  const st = window.pgState;
  let inspectedId = null;
  const mode = () => { const sel = document.getElementById('pg-click-does'); return sel && sel.value === 'details' ? 'details' : 'recentre'; };

  window.pgNodeClicked = function (id) {
    if (mode() !== 'details') { inspectedId = null; dash.draw('inspect-note'); window.pgSelectNode(id); return; }
    inspectedId = id;
    dash.draw('inspect-note');
  };
  document.querySelectorAll('#pg-click-does').forEach((sel) => sel.addEventListener('change', () => { if (sel.value !== 'details') { inspectedId = null; dash.draw('inspect-note'); } }));

  const label = (row) => row.name + (row.type === 'm' && row.comp ? ' [' + window.pgCompLabel(row.comp) + ']' : '');
  dash.draw('inspect-note', (el) => {
    el.replaceChildren();
    const idx = window.pgIndex();
    if (!inspectedId || !idx || !idx.byId.has(inspectedId)) return;
    const i = idx.byId.get(inspectedId), row = idx.nodes[i];
    const relationCounts = {};
    for (let p = idx.start[i]; p < idx.start[i + 1]; p++) { const code = idx.rel[idx.incident[p]]; relationCounts[code] = (relationCounts[code] || 0) + 1; }
    const relationText = Object.entries(relationCounts).sort((a, b) => b[1] - a[1]).map(([code, count]) => `${window.pgRelLabel(code)} ${pgFmt(count)}`).join(', ');
    const head = document.createElement('p');
    const name = document.createElement('b'); name.textContent = label(row);
    head.append('Clicked: ', name, `, ${typeName[row.type]}` + (row.comp ? `, ${window.pgCompLabel(row.comp, true)}` : '') + `. Degree ${pgFmt(+row.degree)}` + (relationText ? ` (${relationText}).` : '.'));
    el.append(head);
    if (row.description) { const about = document.createElement('p'); about.className = 'pg-muted'; about.textContent = row.description; el.append(about); }
    const actions = document.createElement('p');
    const recentre = document.createElement('button'); recentre.type = 'button'; recentre.textContent = 'Recentre on it';
    recentre.addEventListener('click', () => { inspectedId = null; dash.draw('inspect-note'); window.pgSelectNode(row.id); });
    actions.append(recentre);
    if (st.seedMode === 'node' && st.seedId && st.seedId !== row.id && idx.byId.has(st.seedId) && window.pgChoosePathTo) {
      const path = document.createElement('button'); path.type = 'button';
      path.textContent = `Shortest paths from ${label(idx.nodes[idx.byId.get(st.seedId)])}`;
      path.addEventListener('click', () => { inspectedId = null; dash.draw('inspect-note'); window.pgChoosePathTo(row.id); });
      actions.append(' ', path);
    }
    const close = document.createElement('button'); close.type = 'button'; close.textContent = 'Close';
    close.addEventListener('click', () => { inspectedId = null; dash.draw('inspect-note'); });
    actions.append(' ', close);
    el.append(actions);
  });
})();
