// "Save as default view": keeps the current view settings in this browser (localStorage) and puts them back each time
// the page opens. Saved are the settings: hops, node limit, relations, the currency, brain and label boxes, colouring,
// grouping, legend picks, the compartment outlines and layouts and the compartment buttons. The picked node or
// subsystem, the opened groups and the end of a shortest-path search are left out, since they belong to one neighbourhood.
// A way out when the saved default is too heavy to open: while it opens, a bar at the top of the page offers the
// built-in settings instead, or clearing the saved default. The page notes in this browser that a saved default is
// opening and drops that note once the drawing is done; if a visit ends before then (the tab closed, crashed or was
// given up on), the next visit opens with the built-in settings and offers to open the saved default anyway or to
// clear it.
(() => {
  const KEY = 'pg-default-view-v1', OPENING = 'pg-default-view-opening', SLOW_MS = 15000;
  const store = {
    get: (k) => { try { return window.localStorage.getItem(k); } catch (e) { return null; } },
    set: (k, v) => { try { window.localStorage.setItem(k, v); return true; } catch (e) { return false; } },
    remove: (k) => { try { window.localStorage.removeItem(k); } catch (e) { /* nothing to remove */ } },
  };
  const settingsOf = (st) => {
    const view = window.pgViewOf(st);
    // "All nodes" is a setting rather than one neighbourhood, so it is saved too.
    if (!(window.pgIsAllNodes && window.pgIsAllNodes(st))) { delete view.seedMode; delete view.subsystem; }
    delete view.seedId; delete view.groupsOpen; delete view.pathTo; delete view.pathDirected;
    return view;
  };
  const read = () => { try { const text = store.get(KEY); return text ? JSON.parse(text) : null; } catch (e) { return null; } };
  // The note beside the buttons is a drawing of its own, so its text is only ever written by dash.draw.
  let noteText = '';
  dash.draw('default-note', (el) => { el.textContent = noteText; });
  const say = (text) => { noteText = text; dash.draw('default-note'); };
  // The bar at the top of the page. mode: 'opening' (a saved default is opening), 'failed' (the last visit did not
  // finish opening it), 'slow' (it opened, slowly), 'info', or '' to hide the bar.
  let alertText = '';
  dash.draw('default-alert', (el) => { el.textContent = alertText; });
  const alertBar = (text, mode) => {
    alertText = text; dash.draw('default-alert');
    const shown = { '#pg-default-skip': mode === 'opening', '#pg-default-open': mode === 'failed', '#pg-default-clear': mode === 'opening' || mode === 'failed' || mode === 'slow', '#pg-default-dismiss': mode === 'slow' || mode === 'info' };
    for (const [sel, on] of Object.entries(shown)) document.querySelectorAll(sel).forEach((el) => { el.hidden = !on; });
    document.querySelectorAll('#pg-default-alert').forEach((el) => { el.hidden = !mode; });
  };
  const showReset = () => { const saved = !!read(); document.querySelectorAll('#pg-reset-default').forEach((btn) => { btn.disabled = !saved; }); };
  const clearSaved = () => {
    store.remove(KEY); store.remove(OPENING);
    if (window.pgLayoutCache && window.pgLayoutCache.clearDefaultLayout) window.pgLayoutCache.clearDefaultLayout();
    showReset();
  };

  // ---- Opening the saved default, and watching that it finishes ----
  let opening = false, started = 0, watchToken = 0, builtInAt = -1;
  // Done: the graph files have loaded, the drawing has drawn them and it is not still working out a layout (a drawing
  // waiting for its "Draw N nodes" go-ahead counts as done). Read from the page itself, so it holds whatever the
  // drawing's code does inside.
  const finished = () => {
    const n = dash.data('nodes'), e = dash.data('edges');
    if ((n && n.status === 'error') || (e && e.status === 'error')) return true;
    if (!window.pgIndex || !window.pgIndex()) return false;
    const status = document.querySelector('[data-draw="graph-status"]');
    if (!window.pgLastHood && !(status && status.textContent && !/^Loading/.test(status.textContent))) return false;
    const note = document.querySelector('#pg-graph-box .pg-graph-note');
    return !note || note.hidden || !!note.querySelector('button');
  };
  const done = () => {
    opening = false; watchToken++;
    store.remove(OPENING);
    const took = Date.now() - started;
    if (took > SLOW_MS) alertBar(`Your saved default view took ${Math.round(took / 1000)} s to open. If that is too slow, clear it and the page opens with its built-in settings.`, 'slow');
    else alertBar('', '');
  };
  const watch = () => {
    const token = ++watchToken;
    let calm = 0;
    const tick = () => {
      if (token !== watchToken) return;
      // Two checks in a row, half a second apart, so a drawing about to start its layout is not taken as done.
      if (finished()) { if (++calm >= 2) { done(); return; } } else calm = 0;
      const took = Date.now() - started;
      if (took > SLOW_MS) alertBar(`Still opening your saved default view after ${Math.round(took / 1000)} s.`, 'opening');
      setTimeout(tick, 500);
    };
    setTimeout(tick, 500);
  };
  const apply = (saved) => {
    // Applied as one step of the view history, so Back returns to the built-in settings.
    const st = window.pgState, history = window.pgHistory;
    // A saved "All nodes" pick comes back with the settings; otherwise the page's own picked node stays.
    const allNodes = saved.seedMode === 'subsystem' && saved.subsystem === window.pgAllNodesKey;
    const view = Object.assign(window.pgViewOf(st), saved, allNodes ? { seedId: st.seedId, groupsOpen: [] } : { seedMode: st.seedMode, seedId: st.seedId, subsystem: st.subsystem, groupsOpen: [] });
    if (history.at < 0) { const first = window.pgViewOf(st); history.views.push({ view: first, text: JSON.stringify(first) }); history.at = 0; }
    builtInAt = history.at;
    store.set(OPENING, JSON.stringify({ at: Date.now() }));
    opening = true; started = Date.now();
    alertBar('Opening with your saved default view…', 'opening');
    history.views.push({ view, text: JSON.stringify(view) });
    window.pgGoToView(history.views.length - 1);
    dash.draw('color-scale');
    say('Opened with your saved default view.');
    watch();
  };
  // Back to the view the page had before the saved default was put on.
  const toBuiltIn = () => {
    const history = window.pgHistory;
    if (builtInAt >= 0 && history.views[builtInAt]) { window.pgGoToView(builtInAt); dash.draw('color-scale'); }
  };

  // ---- Buttons ----
  document.querySelectorAll('#pg-save-default').forEach((btn) => btn.addEventListener('click', () => {
    if (!store.set(KEY, JSON.stringify(settingsOf(window.pgState)))) { say('This browser would not let the page save settings, so nothing was saved.'); showReset(); return; }
    say('Saved. The page opens with these settings in this browser.');
    // The drawing's layout is kept with it (layout-cache.js), once the layout has come to rest, so the default
    // opens already laid out.
    const cache = window.pgLayoutCache;
    // A layout is looked up only for the view the page opens with (layout-cache.js), so keeping this one would
    // promise a drawing that never comes back.
    if (cache && cache.isStart && !cache.isStart()) { say('Saved the settings. The drawing on show is not the view the page opened with, so its layout is not kept. Open the page again, which now opens on these settings, and press this once more to keep the layout too.'); showReset(); return; }
    if (cache && cache.saveDefaultLayout) {
      say('Saved the settings. Keeping this view\'s layout too, once it has come to rest…');
      cache.saveDefaultLayout((kept) => say(kept ? 'Saved, with this view\'s layout. The page opens on it in this browser, already laid out.'
        : 'Saved the settings. The layout was not kept (the view changed before it came to rest), so it is worked out when the page opens.'));
    }
    showReset();
  }));
  document.querySelectorAll('#pg-reset-default').forEach((btn) => btn.addEventListener('click', () => {
    clearSaved();
    if (opening) { opening = false; watchToken++; }
    alertBar('', '');
    say('Saved default cleared. The page opens with its built-in settings next time.');
  }));
  // In the bar: clear the saved default; while it is still opening, the page also goes back to its built-in settings.
  document.querySelectorAll('#pg-default-clear').forEach((btn) => btn.addEventListener('click', () => {
    const wasOpening = opening;
    opening = false; watchToken++;
    clearSaved();
    if (wasOpening) toBuiltIn();
    alertBar(wasOpening ? 'Saved default cleared. The page is back on its built-in settings and opens with them from now on.' : 'Saved default cleared. The page opens with its built-in settings from now on.', 'info');
    say('Saved default cleared.');
  }));
  // In the bar while it opens: the built-in settings this time; the saved default stays for the next visit.
  document.querySelectorAll('#pg-default-skip').forEach((btn) => btn.addEventListener('click', () => {
    opening = false; watchToken++;
    store.remove(OPENING);
    toBuiltIn();
    alertBar('The page is on its built-in settings this time. Your saved default stays and opens next time.', 'info');
  }));
  // In the bar after a visit that did not finish: try the saved default again.
  document.querySelectorAll('#pg-default-open').forEach((btn) => btn.addEventListener('click', () => {
    const saved = read();
    if (!saved || typeof saved !== 'object') { store.remove(OPENING); alertBar('There is no saved default view any more.', 'info'); showReset(); return; }
    apply(saved);
  }));
  document.querySelectorAll('#pg-default-dismiss').forEach((btn) => btn.addEventListener('click', () => alertBar('', '')));

  // ---- On opening the page ----
  showReset();
  const saved = read();
  if (!saved || typeof saved !== 'object') { store.remove(OPENING); return; }
  if (store.get(OPENING)) {
    // The last visit put the saved default on and never saw it finish. The note stays until a choice is made, so
    // every visit opens safely until then.
    alertBar('The last time the page opened with your saved default view, it did not finish loading, so this time it opened with its built-in settings.', 'failed');
    say('Your saved default view was not used this time: the last visit did not finish opening it.');
    return;
  }
  apply(saved);
})();
