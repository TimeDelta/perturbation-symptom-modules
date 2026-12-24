// "Draw the box": a button under the box selection's note (boxpick.js) that makes every node inside the box the picked
// set, as a subsystem is, so the drawing shows them and their neighbours within the chosen hops. A closed group in the
// box gives all its members. The view is one step in Back and Forward, so Back returns to the drawing before.
// Taking this file out removes the button and nothing else.
(function () {
  const KEY = 'box:area';
  const st = window.pgState;
  const isBox = (s) => s.seedMode === 'subsystem' && s.subsystem === KEY;
  const members = window.pgSubsystemMembers;
  window.pgSubsystemMembers = function (idx, key) {
    if (key !== KEY) return members(idx, key);
    const list = [];
    for (const id of st.boxIds || []) { const i = idx.byId.get(id); if (i !== undefined) list.push(i); }
    return list;
  };
  const what = window.pgSubsystemWhat;
  window.pgSubsystemWhat = (key) => (key === KEY ? 'nodes from the drawn box' : what(key));
  // The box's nodes are what is drawn, so they are part of the neighbourhood's key and of the view history.
  const groupingKey = window.pgGroupingKey;
  window.pgGroupingKey = (s) => groupingKey(s) + (isBox(s) ? ' box ' + JSON.stringify(s.boxIds || []) : '');
  const viewOf = window.pgViewOf;
  window.pgViewOf = (s) => (isBox(s) ? Object.assign(viewOf(s), { boxIds: (s.boxIds || []).slice() }) : viewOf(s));
  const goToView = window.pgGoToView;
  window.pgGoToView = function (at) {
    const history = window.pgHistory;
    if (at >= 0 && at < history.views.length && at !== history.at && history.views[at].view.boxIds) st.boxIds = history.views[at].view.boxIds.slice();
    goToView(at);
  };
  window.pgBoxActions = window.pgBoxActions || [];
  window.pgBoxActions.push((el, box) => {
    const ids = Array.from(new Set(box.memberIds || []));
    if (ids.length < 2) return;
    const btn = document.createElement('button'); btn.type = 'button'; btn.className = 'pg-box-draw';
    btn.textContent = `Draw the ${pgFmt(ids.length)} nodes in the box and their neighbours`;
    btn.addEventListener('click', () => {
      st.boxIds = ids; st.seedMode = 'subsystem'; st.subsystem = KEY;
      document.querySelectorAll('#pg-subsystem').forEach((sel) => { sel.value = ''; });
      window.pgRedraw();
      if (window.pgBoxClear) window.pgBoxClear();
    });
    el.append(' ', btn);
  });
})();
