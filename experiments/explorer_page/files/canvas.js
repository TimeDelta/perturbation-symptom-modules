// Canvas drawing of large neighbourhoods. The SVG drawing has one element per node and per edge, which the browser
// restyles and repaints on every layout step, pan and zoom; past a few hundred nodes that blocks the page. Here the
// same picture is painted on one canvas, and nothing holds the page for long:
// - a painting is done in slices of a few milliseconds per frame, on a spare canvas, and shown when it is complete;
// - while the viewer pans or zooms, the last finished painting is moved and scaled, and a sharp one follows;
// - the layout runs a few steps per frame between paintings, or, for a very large drawing, with a progress line.
// graph.js still builds the nodes, the edges and the layout forces, and hands them over with pgCanvasGraph.show.
window.pgCanvasAbove = { nodes: 400, links: 2500 };
(function () {
  const api = (window.pgCanvasGraph = {});
  const FRAME_MS = 12;        // work per frame before the page gets its turn
  const THIN_ABOVE = 20000;   // more edges than this in view are drawn hair-thin and without arrowheads

  function halt(view) {
    view.token = {};
    if (view.raf) cancelAnimationFrame(view.raf);
    view.raf = null; view.painter = null; view.dirty = false; view.settling = false; view.stepsDue = 0;
  }
  // Which nodes carry a name (graph.js decides, with the label filters of labels.js), in the order they are placed:
  // the picked node, then groups by size, then nodes by degree. fresh: a new drawing, whose names are worked out anew.
  function label(data, pick, fresh) {
    data.labelled = data.nodes.filter(pick).sort((a, b) => (b.seed - a.seed) || ((b.count || 0) - (a.count || 0)) || ((+b.row.degree) - (+a.row.degree)));
    for (const d of data.labelled) if (fresh || d.label === undefined) { d.label = data.labelText(d); d.labelWidth = undefined; }
  }
  // Theme colours are var(--name) strings, which a canvas cannot take: the browser resolves each one once.
  function colour(view, value) {
    let resolved = view.colours.get(value);
    if (resolved === undefined) {
      if (!view.probe) { view.probe = document.createElement('span'); view.probe.style.display = 'none'; view.el.appendChild(view.probe); }
      view.probe.style.color = ''; view.probe.style.color = value;
      resolved = getComputedStyle(view.probe).color;
      view.colours.set(value, resolved);
    }
    return resolved;
  }
  function nodeAt(view, x, y) {
    const data = view.data, k = view.transform.k;
    if (!data.tree) data.tree = d3.quadtree(data.nodes, (d) => d.x, (d) => d.y);
    const d = data.tree.find(x, y, Math.max(data.largest + 4, 8 / k));
    return d && Math.hypot(d.x - x, d.y - y) <= Math.max(d.r + 3, 6 / k) ? d : null;
  }
  function nodeUnder(view, ev) {
    if (!view.data || view.settling) return null;
    const box = view.stage.getBoundingClientRect();
    const at = view.transform.invert([ev.clientX - box.left, ev.clientY - box.top]);
    return nodeAt(view, at[0], at[1]);
  }
  // The canvas shows the painting made at view.shown; until a new one is ready it is moved and scaled to the current view.
  function place(view) {
    const now = view.transform, was = view.shown, s = now.k / was.k;
    view.canvas.style.transform = s === 1 && now.x === was.x && now.y === was.y ? '' : `translate(${now.x - s * was.x}px,${now.y - s * was.y}px) scale(${s})`;
  }
  function setTransform(view, transform) {
    view.quiet = true;
    d3.select(view.stage).call(view.zoom.transform, transform);
    view.quiet = false;
  }
  // The drawing in the box, never enlarged.
  function fit(view) {
    const data = view.data, pad = data.largest + 16;
    // In a large drawing the box takes the middle 99% of the nodes each way: a few stray ones would shrink the rest to a dot.
    const span = (of) => { const v = Float64Array.from(data.nodes, of).sort(), cut = v.length > 300 ? Math.floor(v.length / 200) : 0; return [v[cut], v[v.length - 1 - cut]]; };
    const xs = span((d) => d.x), ys = span((d) => d.y);
    const k = Math.max(0.02, Math.min(1, Math.min(data.width / (xs[1] - xs[0] + 2 * pad), data.height / (ys[1] - ys[0] + 2 * pad))));
    setTransform(view, d3.zoomIdentity.translate(data.width / 2 - k * (xs[0] + xs[1]) / 2, data.height / 2 - k * (ys[0] + ys[1]) / 2).scale(k));
  }

  // One painting at transform t, on the spare canvas. It yields whenever the frame's time is used up. While the
  // layout is still moving it is a draft: hair-thin edges and no arrowheads, dashes or node rims, which cost the
  // most to paint and are gone a moment later anyway; the painting once the layout rests has them all.
  function* painting(view, t) {
    const data = view.data, ctx = view.spareCtx, k = t.k, st = window.pgState, w = data.width, h = data.height, draft = data.moving;
    const late = () => performance.now() > view.deadline;
    ctx.setTransform(view.dpr, 0, 0, view.dpr, 0, 0);
    ctx.clearRect(0, 0, w, h);
    ctx.translate(t.x, t.y); ctx.scale(k, k);
    const pad = data.largest + 6, x0 = -t.x / k - pad, x1 = (w - t.x) / k + pad, y0 = -t.y / k - pad, y1 = (h - t.y) / k + pad;
    // Legend picks fade what is not picked, as in the SVG drawing: nodes to 0.12, labels to 0.15, edges with neither end picked to 0.08.
    const picking = !!(st.legendPick && st.legendPick.size);
    // A mark (a node pointed at, a path shown or "Find in the drawing", graph.js) fades everything it does not hold
    // instead, as the SVG drawing does: other nodes to 0.18, other edges to 0.06, other names to 0.12; marked nodes
    // are named whether or not their label is on.
    const marked = data.hoverMark || data.marked || null;
    const fading = !!marked || picking;
    const linkFaded = (l) => (marked ? !marked.link(l) : !(l.source.picked || l.target.picked));
    const nodeFade = (d) => (marked ? (marked.nodes.has(d) ? 1 : 0.18) : !picking || d.picked ? 1 : 0.12);
    if (picking) {
      const pickKey = Array.from(st.legendPick).sort().join('|');
      if (data.pickKey !== pickKey) { for (const d of data.nodes) d.picked = window.pgLegendMatch(d.row); data.pickKey = pickKey; }
    }
    const fg = colour(view, 'var(--color-fg)'), bg = colour(view, 'var(--color-bg)'), solid = [];
    // Compartment outlines ('Outline compartments', graph.js), under everything else: a faint fill and a thin line.
    data.outlineShapes = data.outlines ? data.outlines(data.nodes) : null;
    if (data.outlineShapes) {
      ctx.setLineDash(solid); ctx.lineJoin = 'round'; ctx.lineWidth = 1.2 / k;
      for (const o of data.outlineShapes) {
        ctx.fillStyle = ctx.strokeStyle = o.colour ? colour(view, o.colour) : fg;
        ctx.beginPath();
        o.polygon.forEach(([x, y], j) => (j ? ctx.lineTo(x, y) : ctx.moveTo(x, y)));
        ctx.closePath();
        ctx.globalAlpha = 0.09; ctx.fill();
        ctx.globalAlpha = 0.7; ctx.stroke();
      }
      if (late()) yield;
    }
    // Edges in view, by relation and by whether a legend pick fades them.
    const batches = [];
    let inView = 0;
    for (const group of data.linkGroups) {
      for (const faded of fading ? [false, true] : [false]) {
        const shown = [];
        for (const l of group.links) {
          const a = l.source, b = l.target;
          if (fading && linkFaded(l) !== faded) continue;
          if ((a.x < x0 && b.x < x0) || (a.x > x1 && b.x > x1) || (a.y < y0 && b.y < y0) || (a.y > y1 && b.y > y1)) continue;
          shown.push(l);
        }
        if (shown.length) { batches.push({ group, faded, shown }); inView += shown.length; }
      }
      if (late()) yield;
    }
    const thin = draft || inView > THIN_ABOVE, arrows = !thin && k >= 0.45;
    // Edges are stroked a run at a time. How long a run takes depends on the machine and on how much of the screen
    // the edges cross, so the run grows while it is quick and shrinks when it is slow.
    let run = 20;
    const paced = (began) => { const took = performance.now() - began; if (took < 2) run = Math.min(800, run * 2); else if (took > 6) run = Math.max(10, run >> 1); };
    for (const { group, faded, shown } of batches) {
      ctx.strokeStyle = ctx.fillStyle = colour(view, group.colour);
      ctx.globalAlpha = faded ? 0.06 : 0.75;
      ctx.setLineDash(group.dashed && !thin ? [4, 3] : solid);
      const width = thin ? Math.min(group.width, 0.6 / k) : group.width;
      ctx.lineWidth = width;
      for (let i = 0; i < shown.length;) {
        const began = performance.now(), end = Math.min(shown.length, i + run);
        ctx.beginPath();
        for (; i < end; i++) { const l = shown[i]; if (!(l.count > 1)) { ctx.moveTo(l.source.x, l.source.y); ctx.lineTo(l.target.x, l.target.y); } }
        ctx.stroke();
        paced(began);
        if (late()) yield;
      }
      // A merged edge between groups is thicker the more edges it stands for.
      let since = 0;
      for (const l of shown) if (l.count > 1) {
        ctx.lineWidth = thin ? width : group.width + 0.8 * Math.log2(l.count);
        ctx.beginPath(); ctx.moveTo(l.source.x, l.source.y); ctx.lineTo(l.target.x, l.target.y); ctx.stroke();
        if (++since % 20 === 0 && late()) yield;
      }
      if (!arrows) continue;
      // Arrowheads at the target's edge, once few enough edges are in view, close enough, for a direction to be read.
      ctx.setLineDash(solid);
      for (let i = 0; i < shown.length;) {
        const began = performance.now(), end = Math.min(shown.length, i + run);
        ctx.beginPath();
        for (; i < end; i++) {
          const l = shown[i], dx = l.target.x - l.source.x, dy = l.target.y - l.source.y, len = Math.hypot(dx, dy);
          if (len < l.target.r + 12) continue;
          const ux = dx / len, uy = dy / len, tipX = l.target.x - ux * (l.target.r + 2), tipY = l.target.y - uy * (l.target.r + 2);
          const baseX = tipX - ux * 7, baseY = tipY - uy * 7;
          ctx.moveTo(tipX, tipY); ctx.lineTo(baseX - uy * 3, baseY + ux * 3); ctx.lineTo(baseX + uy * 3, baseY - ux * 3); ctx.closePath();
        }
        ctx.fill();
        paced(began);
        if (late()) yield;
      }
    }
    if (data.paintKey !== st.colorBy) {
      const paint = window.pgNodePaint();
      for (const d of data.nodes) d.paint = paint(d);
      data.paintKey = st.colorBy;
    }
    let dashed = false, drawn = 0;
    ctx.setLineDash(solid);
    for (const d of data.nodes) {
      if (d.x < x0 || d.x > x1 || d.y < y0 || d.y > y1) continue;
      const fade = nodeFade(d), outlined = d.seed || d.group;
      ctx.translate(d.x, d.y);
      ctx.fillStyle = colour(view, d.paint[0]);
      ctx.globalAlpha = d.paint[1] * fade;
      ctx.fill(d.path, 'evenodd');
      // The thin background-coloured rim of an ordinary node is too fine to see when zoomed far out.
      if (outlined || (k >= 0.3 && !draft)) {
        if (!!d.group !== dashed) { dashed = !!d.group; ctx.setLineDash(dashed ? [3, 2] : solid); }
        ctx.globalAlpha = fade;
        ctx.strokeStyle = outlined ? fg : bg;
        ctx.lineWidth = d.group ? (d.seed ? 2 : 1.2) : d.seed ? 2.5 : 1;
        ctx.stroke(d.path);
      }
      // A node in no compartment wears a dotted ring in the compartment drawings (graph.js sets noComp).
      if (d.noComp && !draft) {
        ctx.setLineDash([1.5, 2.5]); dashed = null;
        ctx.globalAlpha = 0.85 * fade; ctx.strokeStyle = colour(view, 'var(--color-fg-muted)'); ctx.lineWidth = 1;
        ctx.beginPath(); ctx.arc(0, 0, d.r + 4, 0, 2 * Math.PI); ctx.stroke();
      }
      ctx.translate(-d.x, -d.y);
      if (++drawn % 40 === 0 && late()) yield;
    }
    // Each outline's compartment name, above it, at a fixed size on screen, whether or not node labels are shown.
    if (data.outlineShapes && data.outlineShapes.length) {
      ctx.setTransform(view.dpr, 0, 0, view.dpr, 0, 0);
      ctx.setLineDash(solid); ctx.globalAlpha = 1;
      ctx.font = 'italic 12px ' + data.fontFamily; ctx.textAlign = 'center'; ctx.textBaseline = 'alphabetic';
      ctx.lineJoin = 'round'; ctx.lineWidth = 3; ctx.strokeStyle = bg; ctx.fillStyle = colour(view, 'var(--color-fg-muted)');
      const muted = ctx.fillStyle;
      for (const o of data.outlineShapes) { const x = t.applyX(o.top[0]), y = t.applyY(o.top[1]) - 6; ctx.fillStyle = o.colour ? colour(view, o.colour) : muted; ctx.strokeText(o.name, x, y); ctx.fillText(o.name, x, y); }
    }
    if (st.labels || marked) {
      // Labels keep their size on screen. The picked node comes first, then groups by size, then nodes by degree; a
      // label that would overlap one already placed is left out.
      ctx.setTransform(view.dpr, 0, 0, view.dpr, 0, 0);
      ctx.setLineDash(solid);
      ctx.font = '11px ' + data.fontFamily; ctx.textAlign = 'center'; ctx.textBaseline = 'alphabetic';
      ctx.lineJoin = 'round'; ctx.lineWidth = 3; ctx.strokeStyle = bg; ctx.fillStyle = fg;
      // With 'Let labels overlap' (labels.js) none is left out for crowding, up to 2,000 in view.
      const overlap = !!(st.labelFilter && st.labelFilter.overlap), most = overlap ? 2000 : 300;
      const placed = [];
      // Marked nodes are named first, then the usual labels (none of them when "Show labels" is off).
      const named = marked ? Array.from(marked.nodes).concat(st.labels ? data.labelled.filter((d) => !marked.nodes.has(d)) : []) : data.labelled;
      for (const d of named) {
        if (placed.length >= most) break;
        if (d.x < x0 || d.x > x1 || d.y < y0 || d.y > y1) continue;
        if (d.label === undefined) d.label = data.labelText(d);
        if (d.labelWidth === undefined) d.labelWidth = ctx.measureText(d.label).width;
        const x = t.applyX(d.x), y = t.applyY(d.y) - d.r * k - 4, half = d.labelWidth / 2 + 2;
        const box = { x0: x - half, x1: x + half, y0: y - 11, y1: y + 3 };
        if (!overlap && placed.some((p) => box.x0 < p.x1 && box.x1 > p.x0 && box.y0 < p.y1 && box.y1 > p.y0)) continue;
        placed.push(box);
        ctx.globalAlpha = marked ? (marked.nodes.has(d) ? 1 : 0.12) : !picking || d.picked ? 1 : 0.15;
        ctx.strokeText(d.label, x, y); ctx.fillText(d.label, x, y);
      }
    }
    ctx.globalAlpha = 1;
  }
  // The finished painting replaces the one on show.
  function reveal(view, t) {
    const ctx = view.ctx;
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.clearRect(0, 0, view.canvas.width, view.canvas.height);
    ctx.drawImage(view.spare, 0, 0);
    view.shown = t; place(view);
    if (window.pgTime) window.pgTime('Drawing shown');
    if (view.waiting) { view.waiting = false; view.made.note.hidden = true; }
  }

  // The one loop: each frame it carries on the painting in hand, or advances the layout and starts the next
  // painting, for FRAME_MS at most, and stops when there is nothing left to do.
  function pump(view) {
    if (view.raf || !view.data) return;
    const token = view.token;
    const frame = () => {
      view.raf = null;
      if (view.token !== token || !view.data) return;
      const data = view.data, sim = data.sim, begun = performance.now();
      view.deadline = begun + FRAME_MS;
      if (view.settling) {
        // A very large layout, or any layout for a viewer who asked for less motion: steps with a progress line.
        do { sim.tick(); view.settled++; } while (view.settled < data.rounds && performance.now() < view.deadline);
        if (view.settled < data.rounds) view.say.textContent = `Working out the layout of ${pgFmt(data.nodes.length)} nodes: ${Math.round(100 * view.settled / data.rounds)}%`;
        else {
          view.settling = false; data.tree = null;
          if (window.pgTime) window.pgTime('Layout worked out', pgFmt(data.rounds) + ' round' + (data.rounds === 1 ? '' : 's'));
          view.say.textContent = `Drawing ${pgFmt(data.nodes.length)} nodes and ${pgFmt(data.links.length)} edges…`;
          if (!data.keepView) fit(view);
          view.dirty = true;
        }
      } else if (!view.painter && data.moving) {
        // The layout runs between paintings: one step after a quick painting, more after a slow one, so a slow
        // canvas costs frames of the animation, not minutes of layout.
        if (view.stepsDue < 1) view.stepsDue = 1;
        do { sim.tick(); view.stepsDue--; } while (view.stepsDue > 0 && performance.now() < view.deadline);
        data.tree = null;
        if (sim.alpha() < sim.alphaMin()) { data.moving = false; view.stepsDue = 0; view.painter = null; }
        if (view.stepsDue < 1) { if (!data.keepView && !view.moved) fit(view); view.dirty = true; }
      }
      if (!view.settling) {
        if (!view.painter && view.dirty && begun >= view.holdUntil) {
          view.dirty = false; view.painter = painting(view, view.transform); view.painterAt = view.transform; view.paintBegun = begun;
        }
        if (view.painter && view.painter.next().done) {
          const took = performance.now() - view.paintBegun;
          view.painter = null; view.lastPaintMs = took;
          reveal(view, view.painterAt);
          view.stepsDue = Math.max(1, Math.min(30, Math.round(took / 25)));
        }
      }
      if (view.settling || view.painter || view.dirty || data.moving) view.raf = requestAnimationFrame(frame);
    };
    view.raf = requestAnimationFrame(frame);
  }
  function repaint(view) { if (!view.data) return; view.dirty = true; pump(view); }
  // Pointing at a node keeps it, its edges and the nodes at their other ends clear, as in the SVG drawing; in drawings of
  // more than HOVER_MOST nodes a repaint per node pointed at would lag, so there only the tooltip shows.
  const HOVER_MOST = 5000;
  function hover(view, d) {
    const data = view.data;
    if (!data || data.nodes.length > HOVER_MOST || data.moving || view.settling) return;
    if ((data.hoverMark ? data.hoverMark.node : null) === (d || null)) return;
    if (!d) { data.hoverMark = null; repaint(view); return; }
    const near = new Set([d]);
    for (const l of data.links) { if (l.source === d) near.add(l.target); else if (l.target === d) near.add(l.source); }
    data.hoverMark = { node: d, nodes: near, link: (l) => l.source === d || l.target === d };
    repaint(view);
  }

  function ensure(el, made) {
    if (made.canvasView) return made.canvasView;
    const stage = document.createElement('div'), canvas = document.createElement('canvas'), spare = document.createElement('canvas');
    canvas.setAttribute('role', 'img'); canvas.setAttribute('aria-label', 'Network drawing of the chosen node and its neighbours');
    // The canvas is moved and scaled while a painting is on its way, so the pointer is read on a stage that stays put.
    stage.style.display = 'none'; stage.style.overflow = 'hidden'; stage.style.cursor = 'grab';
    canvas.style.display = 'block'; canvas.style.transformOrigin = '0 0';
    stage.appendChild(canvas); el.insertBefore(stage, made.tip);
    const view = made.canvasView = { el, made, stage, canvas, spare, ctx: canvas.getContext('2d'), spareCtx: spare.getContext('2d'), transform: d3.zoomIdentity, shown: d3.zoomIdentity, token: {}, raf: null, painter: null, dirty: false, settling: false, waiting: false, moved: false, quiet: false, active: false, holdUntil: 0, lastPaintMs: 0, stepsDue: 0, data: null, dpr: 1, colours: new Map(), paths: new Map(), probe: null };
    view.zoom = d3.zoom().scaleExtent([0.02, 6]).on('zoom', (ev) => {
      view.transform = ev.transform;
      if (view.quiet) return;
      if (ev.sourceEvent) view.moved = true;
      place(view);
      // A slow painting is not started over on every wheel notch: it waits for the gesture to pause.
      if (view.lastPaintMs > 30) { view.painter = null; view.holdUntil = performance.now() + 140; }
      repaint(view);
    });
    // Dragging a node, in drawings that animate. d3-drag reports the pointer as the subject's x and y plus its
    // movement, so the subject carries the node's position on screen.
    const drag = d3.drag().container(stage)
      .subject((ev) => {
        if (!view.data || view.data.fixed || view.settling) return null;
        const at = view.transform.invert([ev.x, ev.y]), d = nodeAt(view, at[0], at[1]);
        return d ? { node: d, x: view.transform.applyX(d.x), y: view.transform.applyY(d.y) } : null;
      })
      .on('start', (ev) => { const d = ev.subject.node; if (!ev.active) view.data.sim.alphaTarget(0.2); d.fx = d.x; d.fy = d.y; view.moved = true; view.data.moving = true; made.tip.hidden = true; pump(view); })
      .on('drag', (ev) => { const d = ev.subject.node, at = view.transform.invert([ev.x, ev.y]); d.fx = at[0]; d.fy = at[1]; })
      .on('end', (ev) => { const d = ev.subject.node; if (!ev.active) view.data.sim.alphaTarget(0); d.fx = null; d.fy = null; });
    d3.select(stage).call(drag).call(view.zoom);
    stage.addEventListener('pointermove', (ev) => {
      if (ev.buttons) return;
      const d = nodeUnder(view, ev);
      stage.style.cursor = d ? 'pointer' : 'grab';
      if (d) view.data.showTip(ev, d); else made.tip.hidden = true;
      hover(view, d);
    });
    stage.addEventListener('pointerleave', () => { made.tip.hidden = true; hover(view, null); });
    stage.addEventListener('click', (ev) => { const d = nodeUnder(view, ev); if (d) view.data.onClick(ev, d); });
    return view;
  }
  function resize(view, width, height) {
    view.dpr = Math.min(window.devicePixelRatio || 1, 2);
    for (const c of [view.canvas, view.spare]) { c.width = Math.round(width * view.dpr); c.height = Math.round(height * view.dpr); }
    for (const box of [view.stage, view.canvas]) { box.style.width = width + 'px'; box.style.height = height + 'px'; }
    if (view.data) { view.data.width = width; view.data.height = height; }
  }

  // job: { sim, nodes, links, width, height, size, labelText, labelAll, showTip, onClick, fixed, rounds, keepView }
  api.show = function (el, made, job) {
    const view = ensure(el, made);
    halt(view);
    const keepView = !!job.keepView && view.active;
    made.svg.style('display', 'none'); view.stage.style.display = 'block'; view.active = true;
    view.colours.clear();
    const data = view.data = { sim: job.sim, nodes: job.nodes, links: job.links, width: job.width, height: job.height, showTip: job.showTip, onClick: job.onClick, fixed: !!job.fixed, rounds: job.rounds, keepView, moving: !job.fixed, tree: null, largest: 0, outlines: job.outlines || null, marked: job.marked || null, hoverMark: null };
    if (!keepView || view.canvas.width !== Math.round(job.width * Math.min(window.devicePixelRatio || 1, 2))) resize(view, job.width, job.height);
    for (const d of data.nodes) {
      const shapeKey = window.pgShapeKey(d.row);
      d.r = Math.round(job.size(d) * 4) / 4;
      if (d.r > data.largest) data.largest = d.r;
      const pathKey = shapeKey + '|' + d.r;
      let path = view.paths.get(pathKey);
      if (!path) { path = new Path2D(window.pgShapePath[shapeKey](d.r)); view.paths.set(pathKey, path); }
      d.path = path;
    }
    const groups = new Map();
    for (const l of data.links) {
      let group = groups.get(l.rel);
      if (!group) { group = { colour: window.pgColors.rel[l.rel], dashed: l.rel === 'T-', width: l.rel === 'S' || l.rel === 'P' ? 1 : 1.4, links: [] }; groups.set(l.rel, group); }
      group.links.push(l);
    }
    data.linkGroups = Array.from(groups.values());
    data.labelText = job.labelText;
    label(data, job.labelPick || ((d) => job.labelAll || d.seed || d.group || (d.hop <= 1 && (+d.row.degree) > 20)), true);
    data.fontFamily = getComputedStyle(el).fontFamily || 'sans-serif';
    view.holdUntil = 0; view.lastPaintMs = 0;
    if (!keepView) { view.moved = false; setTransform(view, d3.zoomIdentity); view.shown = d3.zoomIdentity; place(view); }
    if (data.fixed) {
      view.settling = true; view.settled = 0; view.waiting = true;
      view.say = document.createElement('p');
      view.say.textContent = `Working out the layout of ${pgFmt(data.nodes.length)} nodes…`;
      made.note.replaceChildren(view.say); made.note.hidden = false;
    } else if (!keepView) { view.ctx.setTransform(1, 0, 0, 1, 0, 0); view.ctx.clearRect(0, 0, view.canvas.width, view.canvas.height); }
    pump(view);
  };
  // A path shown or a "Find in the drawing" search changed (graph.js): the same drawing, faded around the mark.
  api.mark = function (made, marked) {
    const view = made.canvasView;
    if (!view || !view.active || !view.data) return;
    view.data.marked = marked || null;
    repaint(view);
  };
  // The label filters changed (labels.js): the same drawing, with names on other nodes.
  api.relabel = function (made, pick) {
    const view = made.canvasView;
    if (!view || !view.active || !view.data) return;
    label(view.data, pick, false);
    repaint(view);
  };
  // The SVG drawing is in use, or there is nothing to draw.
  api.hide = function (made) {
    const view = made.canvasView;
    made.svg.style('display', null);
    if (!view) return;
    halt(view);
    view.stage.style.display = 'none'; view.active = false; view.data = null;
  };
  // The neighbourhood is about to be worked out again: the running layout stops, the picture stays.
  api.pause = function (made) { if (made.canvasView) halt(made.canvasView); };
  // Colours, legend picks, labels or the box's width changed: paint again.
  api.refresh = function (made, width, height) {
    const view = made.canvasView;
    if (!view || !view.active || !view.data) return;
    view.colours.clear(); view.data.paintKey = null; view.data.pickKey = null;
    // A new size empties both canvases, so a painting in hand is dropped and started again.
    if (view.data.width !== width || view.data.height !== height) { view.painter = null; resize(view, width, height); view.shown = view.transform; place(view); }
    repaint(view);
  };
})();
