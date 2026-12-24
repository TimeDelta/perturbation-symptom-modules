// Box selection: hold Shift and drag over the drawing (or press "Select an area" first, which also works by touch),
// and the drawn node that ranks first inside the box becomes the picked node, as a click on it would make it. The
// ranking is the node's degree in the whole graph unless boxrank.js offers another measure. Closed groups (from "Group
// alike nodes") are not single nodes, so they are left out of the choice and counted. The note under the drawing names
// the next nodes in the box by the same measure, each with a button to pick it instead.
(function () {
  const OTHERS_LISTED = 5;
  const SMALLEST_BOX_PIXELS = 6;
  const frame = document.getElementById('pg-graph-frame');
  const graphBox = document.getElementById('pg-graph-box');
  const boxShape = document.getElementById('pg-box');
  const armButton = document.getElementById('pg-box-arm');
  if (!frame || !graphBox || !boxShape) return;

  let armed = false;
  let boxing = null; // { pointerId, startX, startY, endX, endY } in pixels from the frame's top left
  let swallowClicksUntil = 0; // the click a browser sends at the end of a box drag comes at once, or not at all
  let lastBox = null; // what the note under the drawing reports: { inBox, groupsInBox, picked, others } or { empty: true }
  // Clears the note, for a button that changes the drawing another way (boxgroup.js).
  window.pgBoxClear = () => { lastBox = null; dash.draw('box-note'); };

  const setArmed = (value) => {
    armed = value;
    if (armButton) armButton.setAttribute('aria-pressed', value ? 'true' : 'false');
    graphBox.classList.toggle('pg-box-armed', value);
  };
  if (armButton) armButton.addEventListener('click', () => setArmed(!armed));

  // The drawing's visible surface (the SVG, or the canvas's stage in a large drawing) and its pan and zoom.
  const surfaceAndTransform = () => {
    const made = window.pgGraphMade;
    if (!made) return null;
    if (made.usesCanvas && made.canvasView && made.canvasView.active) return { surface: made.canvasView.stage, transform: made.canvasView.transform, nodes: made.lastNodes || [] };
    return { surface: made.svg.node(), transform: d3.zoomTransform(made.svg.node()), nodes: made.lastNodes || [] };
  };

  const pointInFrame = (ev) => { const r = frame.getBoundingClientRect(); return [ev.clientX - r.left, ev.clientY - r.top]; };

  const drawShape = () => {
    const left = Math.min(boxing.startX, boxing.endX), top = Math.min(boxing.startY, boxing.endY);
    boxShape.style.left = left + 'px'; boxShape.style.top = top + 'px';
    boxShape.style.width = Math.abs(boxing.endX - boxing.startX) + 'px'; boxShape.style.height = Math.abs(boxing.endY - boxing.startY) + 'px';
    boxShape.hidden = false;
  };

  const finishBox = () => {
    const box = boxing; boxing = null; boxShape.hidden = true; setArmed(false);
    if (Math.abs(box.endX - box.startX) < SMALLEST_BOX_PIXELS || Math.abs(box.endY - box.startY) < SMALLEST_BOX_PIXELS) return;
    swallowClicksUntil = performance.now() + 400;
    const found = surfaceAndTransform();
    if (!found) return;
    // Box corners from frame pixels to the surface's pixels, then through the inverse pan and zoom to layout units.
    const frameRect = frame.getBoundingClientRect(), surfaceRect = found.surface.getBoundingClientRect();
    const dx = surfaceRect.left - frameRect.left, dy = surfaceRect.top - frameRect.top;
    const cornerA = found.transform.invert([Math.min(box.startX, box.endX) - dx, Math.min(box.startY, box.endY) - dy]);
    const cornerB = found.transform.invert([Math.max(box.startX, box.endX) - dx, Math.max(box.startY, box.endY) - dy]);
    const inside = (d) => d.x >= cornerA[0] && d.x <= cornerB[0] && d.y >= cornerA[1] && d.y <= cornerB[1];
    const inBox = found.nodes.filter((d) => d.x !== undefined && inside(d));
    // What ranks the nodes in the box: whole-graph degree, unless boxrank.js offers another measure.
    const score = window.pgBoxScore ? window.pgBoxScore(found) : { word: 'degree', of: (d) => +d.row.degree };
    const singles = inBox.filter((d) => !d.group && d.row).map((d) => ({ d, value: score.of(d) }))
      .sort((a, b) => b.value - a.value || (+b.d.row.degree) - (+a.d.row.degree) || String(a.d.row.name).localeCompare(String(b.d.row.name)));
    // Every graph node inside the box, a closed group's members included, for "draw the box" (boxgroup.js).
    const idx = window.pgIndex();
    const memberIds = [];
    for (const d of inBox) {
      if (d.group) { for (const i of d.members || []) if (idx && idx.nodes[i]) memberIds.push(idx.nodes[i].id); } else if (d.row) memberIds.push(d.row.id);
    }
    if (!singles.length) { lastBox = { empty: true, inBox: inBox.length, groupsInBox: inBox.length, memberIds }; dash.draw('box-note'); return; }
    const entry = (item) => ({ row: item.d.row, value: item.value });
    lastBox = { word: score.word, inBox: inBox.length, groupsInBox: inBox.length - singles.length, picked: entry(singles[0]), others: singles.slice(1, 1 + OTHERS_LISTED).map(entry), moreCount: Math.max(0, singles.length - 1 - OTHERS_LISTED), memberIds };
    dash.draw('box-note');
    window.pgSelectNode(singles[0].d.row.id);
  };

  // Capture listeners on the frame run before the drawing's own pan, zoom and node dragging, so a box drag never pans.
  frame.addEventListener('pointerdown', (ev) => {
    if (ev.button !== 0 || !(armed || ev.shiftKey) || !window.pgGraphMade || graphBox.contains(ev.target) === false) return;
    if (ev.target.closest && ev.target.closest('button, .pg-graph-note')) return;
    ev.preventDefault(); ev.stopPropagation();
    const [x, y] = pointInFrame(ev);
    boxing = { pointerId: ev.pointerId, startX: x, startY: y, endX: x, endY: y };
    if (frame.setPointerCapture) frame.setPointerCapture(ev.pointerId);
    drawShape();
  }, true);
  for (const type of ['mousedown', 'touchstart']) {
    frame.addEventListener(type, (ev) => { if (boxing) { ev.stopPropagation(); if (ev.cancelable) ev.preventDefault(); } }, { capture: true, passive: false });
  }
  frame.addEventListener('pointermove', (ev) => {
    if (!boxing || ev.pointerId !== boxing.pointerId) return;
    ev.stopPropagation();
    [boxing.endX, boxing.endY] = pointInFrame(ev);
    drawShape();
  }, true);
  const end = (ev) => {
    if (!boxing || ev.pointerId !== boxing.pointerId) return;
    ev.stopPropagation();
    [boxing.endX, boxing.endY] = pointInFrame(ev);
    finishBox();
  };
  frame.addEventListener('pointerup', end, true);
  frame.addEventListener('pointercancel', (ev) => { if (boxing && ev.pointerId === boxing.pointerId) { boxing = null; boxShape.hidden = true; } }, true);
  // The click that ends a box drag is not a click on a node.
  frame.addEventListener('click', (ev) => { if (performance.now() < swallowClicksUntil) { swallowClicksUntil = 0; ev.stopPropagation(); ev.preventDefault(); } }, true);
  document.addEventListener('keydown', (ev) => { if (ev.key === 'Escape' && (armed || boxing)) { boxing = null; boxShape.hidden = true; setArmed(false); } });

  const label = (row) => row.name + (row.type === 'm' && row.comp ? ' [' + window.pgCompLabel(row.comp) + ']' : '');
  // Further buttons under the box's note (boxgroup.js adds one); each is a function of (note element, box).
  window.pgBoxActions = window.pgBoxActions || [];
  dash.draw('box-note', (el) => {
    el.replaceChildren();
    if (!lastBox) return;
    const extras = () => { for (const add of window.pgBoxActions) add(el, lastBox); };
    const groupWords = (n) => (n ? ` ${pgFmt(n)} ${n === 1 ? 'was a group' : 'were groups'} of alike nodes, left out of the choice.` : '');
    if (lastBox.empty) {
      el.textContent = lastBox.inBox ? `The box held ${pgFmt(lastBox.inBox)} drawn node${lastBox.inBox === 1 ? '' : 's'}, all of them groups of alike nodes; open a group to pick from its members.` : 'The box held no drawn node.';
      if (lastBox.inBox) extras();
      return;
    }
    const valueText = (item) => `${lastBox.word} ${pgFmt(item.value)}`;
    const lead = document.createElement('span');
    lead.textContent = `The box held ${pgFmt(lastBox.inBox)} drawn node${lastBox.inBox === 1 ? '' : 's'}; ${label(lastBox.picked.row)} ranks first by ${lastBox.word} (${pgFmt(lastBox.picked.value)}) and is now picked.` + groupWords(lastBox.groupsInBox);
    el.append(lead);
    if (lastBox.others.length) {
      el.append(` Next in the box by ${lastBox.word}:`);
      for (const item of lastBox.others) {
        const btn = document.createElement('button'); btn.type = 'button'; btn.className = 'pg-box-other';
        btn.textContent = `${label(item.row)} (${pgFmt(item.value)})`;
        btn.setAttribute('aria-label', `Pick ${label(item.row)}, ${valueText(item)}`);
        btn.addEventListener('click', () => window.pgSelectNode(item.row.id));
        el.append(' ', btn);
      }
      if (lastBox.moreCount) el.append(` and ${pgFmt(lastBox.moreCount)} more.`);
    }
    extras();
  });
})();
