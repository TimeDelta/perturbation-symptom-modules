// Kept layout of the opening view. The view the page opens on (the built-in one, or the view saved with "Save as
// default view") is laid out once and its node positions are kept, so later visits put the nodes straight where they
// were, without working the layout out again and without the go-ahead for a large drawing.
// - In this browser (localStorage), for whatever the opening view is.
// - For everyone (the explorer's shared storage, documents layouts/opening and layouts/opening-<k>), for the built-in
//   opening view only. An editor saves it with the button that shows under the drawing once the layout has come to
//   rest and no saved layout matches it; the page never saves it without that press.
// A kept layout is used only when its fingerprint matches the drawing: the view, and every drawn node with its
// compartment and every drawn edge, in order. A change to the graph (a node or edge added or dropped, a node moved to
// another compartment) gives another fingerprint, and the page then lays the view out itself.
// Positions are kept relative to the middle of the drawing, as whole pixels (scaled down if the layout is wider than
// 16-bit numbers hold), so they do not depend on the width of the box.
(() => {
  // Load only (15 Dec 2026, at B's request): a kept layout that matches is still put straight in place, but when none
  // matches the opening drawing waits for the "Draw N nodes" go-ahead (graph.js) instead of working one out on its
  // own. Set to true to turn kept layouts off altogether.
  const TURNED_OFF = false;
  if (TURNED_OFF) return;
  const STORE = 'pg-layout-cache-v2', SHARED = 'layouts/opening', CHUNK = 12000;
  const viewText = () => JSON.stringify(window.pgViewOf(window.pgState));
  let builtIn = null;
  try { builtIn = viewText(); } catch (e) { builtIn = null; }
  let startView = null;
  const api = (window.pgLayoutCache = {});

  // FNV-1a over the drawing's nodes, their compartments and its edges.
  const hashText = (h, text) => { for (let j = 0; j < text.length; j++) { h ^= text.charCodeAt(j); h = Math.imul(h, 16777619); } return h; };
  const hashInt = (h, v) => { h ^= v & 0xffff; h = Math.imul(h, 16777619); h ^= v >>> 16; return Math.imul(h, 16777619); };
  api.fingerprint = (nodes, links) => {
    let a = 2166136261 | 0, b = 0x9747b28c | 0;
    const at = new Map();
    nodes.forEach((d, j) => {
      at.set(d, j);
      a = hashText(hashInt(a, typeof d.i === 'number' ? d.i : 0), String(d.i) + '|' + (window.pgCompOf(d) || '') + '|' + ((window.pgTransportComps(d) || []).join(',')));
    });
    for (const l of links) { b = hashInt(hashInt(b, at.get(l.source) || 0), at.get(l.target) || 0); b = hashText(b, String(l.rel)); }
    return [nodes.length, links.length, (a >>> 0).toString(36), (b >>> 0).toString(36)].join('.');
  };
  api.keyFor = (drawKey, nodes, links, idx) => [drawKey, viewText(), window.pgGraphInfo ? window.pgGraphInfo('version') : '', idx.nodes.length, idx.rel.length, api.fingerprint(nodes, links)].join(' | ');

  // True while the view on show is the one the page opened with.
  api.isStart = () => {
    const text = viewText();
    if (startView === null) startView = text;
    return text === startView;
  };
  const isBuiltIn = () => builtIn !== null && api.isStart() && startView === builtIn;

  // Base64 of the positions, two 16-bit numbers per node.
  const toBase64 = (bytes) => { let s = ''; for (let j = 0; j < bytes.length; j += 0x8000) s += String.fromCharCode.apply(null, bytes.subarray(j, j + 0x8000)); return btoa(s); };
  const fromBase64 = (text) => { const s = atob(text), bytes = new Uint8Array(s.length); for (let j = 0; j < s.length; j++) bytes[j] = s.charCodeAt(j); return new Int16Array(bytes.buffer); };
  const encode = (nodes, width, height) => {
    const cx = width / 2, cy = height / 2;
    let most = 1;
    for (const d of nodes) most = Math.max(most, Math.abs(d.x - cx), Math.abs(d.y - cy));
    const scale = Math.max(1, most / 32000), pos = new Int16Array(2 * nodes.length);
    nodes.forEach((d, j) => { pos[2 * j] = Math.round((d.x - cx) / scale); pos[2 * j + 1] = Math.round((d.y - cy) / scale); });
    return { n: nodes.length, scale, pos };
  };

  const readLocal = () => {
    try {
      const text = window.localStorage.getItem(STORE);
      if (!text) return null;
      const kept = JSON.parse(text);
      return { key: kept.key, n: kept.n, scale: kept.scale, pos: fromBase64(kept.pos) };
    } catch (e) { return null; }
  };
  const writeLocal = (key, entry) => {
    try { window.localStorage.setItem(STORE, JSON.stringify({ key, at: Date.now(), n: entry.n, scale: entry.scale, pos: toBase64(new Uint8Array(entry.pos.buffer)) })); } catch (e) { /* the browser would not keep it */ }
  };

  // The layout saved for everyone, read once when the page opens.
  let shared = null, sharedDone = false, db = null;
  const docData = (snap) => {
    if (!snap || snap.exists === false) return null;
    if (typeof snap.data === 'function') return snap.data();
    if (snap.data && typeof snap.data === 'object') return snap.data;
    return snap;
  };
  const finish = () => {
    sharedDone = true;
    // A drawing that was held for this read, or that is still laying out the opening view, starts again.
    const made = window.pgGraphMade;
    if (made && made.layoutWaiting) { made.layoutWaiting = false; made.key = null; dash.draw('graph'); dash.draw('graph-status'); }
    else if (made && made.layoutKey && !made.layoutFromCache && sameShared(made.layoutKey)) { made.key = null; dash.draw('graph'); }
  };
  (async () => {
    try {
      db = window.claude && window.claude.use ? await window.claude.use('db') : null;
      if (!db || builtIn === null) return;
      const meta = docData(await db.doc(SHARED).get());
      if (!meta || !meta.key || !meta.chunks) return;
      const parts = [];
      for (let k = 0; k < meta.chunks; k++) {
        const part = docData(await db.doc(SHARED + '-' + k).get());
        if (!part || part.key !== meta.key || typeof part.pos !== 'string') return;
        parts.push(fromBase64(part.pos));
      }
      const pos = new Int16Array(2 * meta.n);
      let at = 0;
      for (const p of parts) { pos.set(p.subarray(0, Math.min(p.length, pos.length - at)), at); at += p.length; }
      if (at !== pos.length) return;
      shared = { key: meta.key, n: meta.n, scale: meta.scale, pos };
    } catch (e) { shared = null; } finally { finish(); }
  })();
  // At most 10 seconds are spent waiting for that read.
  setTimeout(() => { if (!sharedDone) finish(); }, 10000);

  // "Save as default view" (defaults.js) also keeps that view's layout in this browser, in a store of its own, so the
  // saved default opens already laid out. It is matched on the layout options (outlines, separate compartments, cell
  // layout) and the drawing's fingerprint, since the view the page opens with differs from the saved one in small ways
  // (the picked node, the opened groups) that do not change what is drawn.
  const DEFAULT_STORE = 'pg-layout-default-v1';
  const shapeOf = (key) => { const text = String(key), m = /outlined( split)?( cell)?/.exec(text); return (m ? m[0] : 'plain') + ' | ' + text.split(' | ').pop(); };
  const readDefault = () => {
    try {
      const text = window.localStorage.getItem(DEFAULT_STORE);
      if (!text) return null;
      const kept = JSON.parse(text);
      return { key: kept.key, n: kept.n, scale: kept.scale, pos: fromBase64(kept.pos) };
    } catch (e) { return null; }
  };
  api.saveDefaultLayout = (done) => {
    const made = window.pgGraphMade;
    if (!made || !made.lastNodes || !made.lastLinks || !made.drawKey || !made.sim) { done(false); return; }
    const sim = made.sim, drawKey = made.drawKey, nodes = made.lastNodes, links = made.lastLinks, width = made.lastWidth, height = made.lastHeight;
    let tries = 0;
    const check = () => {
      if (made.sim !== sim || made.drawKey !== drawKey || tries++ > 1200) { done(false); return; }
      // Kept once the layout has come to rest (a layout put straight where it was kept is at rest already).
      if (!made.layoutFromCache && sim.alpha() >= sim.alphaMin()) { setTimeout(check, 1000); return; }
      const entry = encode(nodes, width, height), key = shapeOf(drawKey + ' | ' + api.fingerprint(nodes, links));
      try {
        window.localStorage.setItem(DEFAULT_STORE, JSON.stringify({ key, at: Date.now(), n: entry.n, scale: entry.scale, pos: toBase64(new Uint8Array(entry.pos.buffer)) }));
        done(true);
      } catch (e) { done(false); }
    };
    check();
  };
  api.clearDefaultLayout = () => { try { window.localStorage.removeItem(DEFAULT_STORE); } catch (e) { /* nothing kept */ } };
  // The layout saved for everyone matches on the same terms, so a small difference in how the page got to the
  // opening view (such as which data files had loaded when it first drew) does not set it aside.
  const sameShared = (key) => !!shared && (shared.key === key || shapeOf(shared.key) === shapeOf(key));
  const lookupDefault = (key) => { const kept = readDefault(); return kept && kept.key === shapeOf(key) ? kept : null; };

  // True while the opening view should wait for the layout saved for everyone.
  api.waiting = (key) => !sharedDone && isBuiltIn() && !api.lookupLocal(key);
  api.lookupLocal = (key) => { if (!api.isStart()) return null; const kept = readLocal(); return kept && kept.key === key ? kept : null; };
  // The kept positions for this key: this browser's first, then the layout saved for everyone.
  // api.lastSource says which one was used: 'browser', 'default' or 'shared'.
  api.lastSource = null;
  api.lookup = (key) => {
    api.lastSource = null;
    if (!api.isStart()) return null;
    let kept = api.lookupLocal(key);
    if (kept) { api.lastSource = 'browser'; return kept; }
    kept = lookupDefault(key);
    if (kept) { api.lastSource = 'default'; return kept; }
    if (isBuiltIn() && sameShared(key)) { api.lastSource = 'shared'; return shared; }
    return null;
  };
  // Puts the nodes where they were kept; false if the counts differ, and then nothing is used.
  api.apply = (nodes, kept, width, height) => {
    if (!kept || kept.n !== nodes.length || kept.pos.length !== 2 * nodes.length) return false;
    const cx = width / 2, cy = height / 2;
    nodes.forEach((d, j) => { d.x = cx + kept.pos[2 * j] * kept.scale; d.y = cy + kept.pos[2 * j + 1] * kept.scale; d.vx = 0; d.vy = 0; });
    return true;
  };

  // The button that saves the opening layout for everyone.
  let bar = null;
  api.clearBar = () => { if (bar) { bar.remove(); bar = null; } };
  const offerShare = (made, key, entry) => {
    if (!db || !isBuiltIn() || sameShared(key)) return;
    const box = made.svg.node().parentNode;
    api.clearBar();
    bar = document.createElement('div');
    bar.className = 'pg-share-layout';
    bar.style.cssText = 'margin:6px 0;font-size:0.85em';
    const say = document.createElement('span');
    say.textContent = shared ? 'The graph has changed since the opening layout was saved for everyone. ' : 'No opening layout is saved for everyone yet. ';
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.textContent = 'Save this layout for everyone';
    btn.addEventListener('click', async () => {
      btn.disabled = true; btn.textContent = 'Saving…';
      try {
        const bytes = new Uint8Array(entry.pos.buffer), per = 4 * CHUNK, chunks = Math.max(1, Math.ceil(bytes.length / per));
        for (let k = 0; k < chunks; k++) await db.doc(SHARED + '-' + k).set({ key, pos: toBase64(bytes.subarray(k * per, (k + 1) * per)) });
        await db.doc(SHARED).set({ key, n: entry.n, scale: entry.scale, chunks, at: new Date().toISOString() });
        shared = { key, n: entry.n, scale: entry.scale, pos: entry.pos };
        say.textContent = 'Saved: the explorer now opens on this layout for everyone. ';
        btn.remove();
      } catch (e) {
        say.textContent = 'Not saved: only an editor of the explorer can save it. ';
        btn.disabled = false; btn.textContent = 'Try again';
      }
    });
    bar.append(say, btn);
    box.appendChild(bar);
  };

  // Keeps the positions once this layout has come to rest, if it is the opening view's, and then offers to save
  // them for everyone.
  api.watch = (made, nodes, key, width, height) => {
    if (!api.isStart()) return;
    const sim = made.sim, drawKey = made.key;
    let tries = 0;
    const check = () => {
      if (made.sim !== sim || made.key !== drawKey || tries++ > 1200) return;
      if (sim.alpha() >= sim.alphaMin()) { setTimeout(check, 1000); return; }
      const entry = encode(nodes, width, height);
      writeLocal(key, entry);
      offerShare(made, key, entry);
    };
    setTimeout(check, 1000);
  };
  // A drawing put straight where it was kept can still be offered for everyone, if no saved layout matches it.
  api.offer = (made, nodes, key, width, height) => { if (api.isStart()) offerShare(made, key, encode(nodes, width, height)); };
})();
