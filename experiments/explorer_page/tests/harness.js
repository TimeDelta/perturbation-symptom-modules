// Loads the explorer's files in jsdom with a stand-in for `dash`. Behaviour only: no layout, no pictures.
const fs = require('fs'), path = require('path'), vm = require('vm');
const { JSDOM } = require('jsdom');
const d3src = fs.readFileSync(path.join(__dirname, 'node_modules/d3/dist/d3.js'), 'utf8');
const d3box = { exports: {} }; new Function('exports', 'module', d3src)(d3box.exports, d3box); const d3n = d3box.exports;
const D = path.join(__dirname, '../data/');
const csv = (f) => { const rows = d3n.csvParse(fs.readFileSync(D + f, 'utf8')); const out = rows.map((r) => { const o = {}; for (const k in r) o[k] = r[k] === '' ? null : r[k]; return o; }); out.columns = rows.columns; return out; };
let cached = null;
const dataset = () => (cached = cached || { nodes: csv('nodes.csv'), edges: csv('edges.csv'), edge_codes: csv('edge_codes.csv'), evidence: csv('symptom_records.csv'), drug_targets: csv('drug_targets.csv'), node_classes: csv('node_classes.csv'), constants: csv('constants.csv'), graph_info: csv('graph_info.csv'), population_splits: csv('population_splits.csv'), edge_priors: csv('edge_prior_tiers.csv'), descriptors: csv('descriptors.csv'), cell_classes: csv('cell_classes.csv'), cell_class_key: csv('cell_class_key.csv') });
module.exports = async function load({ dir = path.join(__dirname, '../files'), width = 1000, storage = {}, hash = '', loading = false, failed = [], data = null } = {}) {
  let html = fs.readFileSync(path.join(dir, 'index.html'), 'utf8');
  const scripts = [...html.matchAll(/<script src="([^"]+)"><\/script>/g)].map((m) => m[1]);
  html = html.replace(/<script src="[^"]+"><\/script>/g, '');
  const dom = new JSDOM(`<!doctype html><html><body><div id="dash-root">${html}</div></body></html>`, { runScripts: 'outside-only', pretendToBeVisual: true, url: 'https://example.test/' + hash });
  const w = dom.window, errors = [], stray = [];
  w.HTMLElement.prototype.scrollIntoView = function (o) { (w.__scrolled = w.__scrolled || []).push(this.id || this.className); };
  Object.defineProperty(w.HTMLElement.prototype, 'clientWidth', { get() { return width; } });
  w.matchMedia = () => ({ matches: false, addEventListener() {}, removeEventListener() {} });
  w.SVGElement.prototype.getComputedTextLength = function () { return (this.textContent || '').length * 6.2; };
  for (const k of ['width', 'height']) Object.defineProperty(w.SVGSVGElement.prototype, k, { get() { return { baseVal: { value: +this.getAttribute(k) || 900 } }; } });
  w.SVGElement.prototype.getBBox = () => ({ x: 0, y: 0, width: 10, height: 10 });
  const ctx = new Proxy({}, { get: (t, k) => (k in t ? t[k] : k === 'measureText' ? (s) => ({ width: s.length * 6 }) : k === 'canvas' ? {} : () => ({ addColorStop() {} })), set: (t, k, v) => { t[k] = v; return true; } });
  w.HTMLCanvasElement.prototype.getContext = () => ctx;
  w.Path2D = class { constructor(d) { this.d = d; } addPath() {} };
  // A recording 2D context, so the canvas drawing's painting actually runs here rather than throwing on a null
  // context. jsdom draws nothing; what this catches is the painting's own faults: a coordinate that is not a
  // number, a colour that comes out empty, a method the page calls that a browser does not have.
  const paint = { calls: 0, texts: 0, badNumbers: [], badStyles: [] };
  const numbers = (name, args) => { for (const v of args) if (typeof v === 'number' && !Number.isFinite(v)) paint.badNumbers.push(name + '(' + args.join(',') + ')'); };
  const makeContext = () => {
    const style = {};
    const ctx = {
      canvas: null,
      measureText: (t) => { paint.texts++; return { width: String(t).length * 6 }; },
      setLineDash() {}, save() {}, restore() {},
    };
    for (const name of ['setTransform', 'clearRect', 'translate', 'scale', 'beginPath', 'moveTo', 'lineTo', 'arc', 'closePath', 'rect', 'stroke', 'fill', 'fillText', 'strokeText', 'drawImage']) {
      ctx[name] = (...args) => { paint.calls++; numbers(name, args); if (name === 'fillText' || name === 'strokeText') paint.texts++; };
    }
    for (const name of ['fillStyle', 'strokeStyle', 'globalAlpha', 'lineWidth', 'lineJoin', 'font', 'textAlign', 'textBaseline']) {
      Object.defineProperty(ctx, name, {
        get: () => style[name],
        set: (v) => {
          if ((name === 'fillStyle' || name === 'strokeStyle') && (v === '' || v === undefined || v === null || String(v).indexOf('undefined') >= 0)) paint.badStyles.push(name + ' = ' + String(v));
          if (name === 'globalAlpha' && !Number.isFinite(v)) paint.badNumbers.push('globalAlpha = ' + v);
          style[name] = v;
        },
      });
    }
    return ctx;
  };
  w.HTMLCanvasElement.prototype.getContext = function () { return makeContext(); };
  // A fault inside an animation frame is reported nowhere in jsdom, so each frame is watched here.
  const frame = w.requestAnimationFrame.bind(w);
  w.requestAnimationFrame = (fn) => frame((t) => { try { fn(t); } catch (e) { errors.push('frame: ' + e.stack); } });
  w.CSS = w.CSS || {}; w.CSS.escape = w.CSS.escape || ((s) => String(s).replace(/[^\w-]/g, (c) => '\\' + c));
  w.fetch = async (u) => ({ ok: true, json: async () => JSON.parse(fs.readFileSync(D + (u.includes('ed2d88') ? 'drug-target-tables.json' : 'repo-tables.json'), 'utf8')) });
  w.eval(d3src);
  const sets = Object.assign({}, dataset(), data || {}), calcs = {}, draws = {}, onData = [], memo = {}, state = { loading, failed };
  let inDraw = 0; const params = {};
  const dash = {
    colors: ['var(--a0)', 'var(--a1)', 'var(--a2)', 'var(--a3)', 'var(--a4)', 'var(--a5)', 'var(--a6)', 'var(--a7)'],
    data(id) {
      if (state.loading) return { status: 'loading', data: calcs[id] ? null : [] };
      if (state.failed.includes(id)) return { status: 'error', data: null };
      if (calcs[id] && calcs[id].inputs.some((x) => state.failed.includes(x))) return { status: 'error', data: null };
      if (id in sets) return { status: 'ok', data: sets[id] };
      if (calcs[id]) { if (!(id in memo)) { try { memo[id] = { status: 'ok', data: calcs[id].fn(...calcs[id].inputs.map((x) => dash.data(x).data)) }; } catch (e) { errors.push('calc ' + id + ': ' + e.stack); memo[id] = { status: 'error', data: null }; } } return memo[id]; }
      return { status: 'missing', data: [] };
    },
    calc(id, c) { calcs[id] = c; }, loader() {}, refresh() {}, params: () => params, setParams(p) { Object.assign(params, p); }, resetParams() {}, setLink(n) { w.__link = n; },
    onData(fn) { onData.push(fn); if (dash.ready) fn(); },
    draw(name, fn) {
      if (fn) { draws[name] = typeof fn === 'function' ? { fn } : { ...fn, mounted: new Map() }; if (!dash.ready) return; }
      if (!dash.ready) return;
      const d = draws[name]; if (!d) return;
      w.document.querySelectorAll(`[data-draw="${name}"]`).forEach((el) => {
        if (el.closest('[hidden]') && !el.hidden) return; if (el.hidden) return;
        inDraw++;
        try { if (d.fn) d.fn(el); else { if (!d.mounted.has(el)) { el.replaceChildren(); d.mounted.set(el, d.mount ? d.mount(el) : null); } d.update(el, d.mounted.get(el)); } }
        catch (e) { errors.push('draw ' + name + ': ' + e.stack); } finally { inDraw--; }
      });
    },
  };
  w.dash = dash; w.claude = { use: async () => { throw new Error('no db'); } };
  // Anything added or changed outside a drawing is a stray write (the page's one-writer rule).
  const obs = new w.MutationObserver((list) => { for (const m of list) { const el = m.target.nodeType === 1 ? m.target : m.target.parentElement; if (el && el.isConnected && !el.closest('[data-draw]')) stray.push((el.id || el.getAttribute('class') || el.tagName) + ': ' + (m.addedNodes[0] ? (m.addedNodes[0].textContent || '').slice(0, 60) : m.type)); } });
  obs.observe(w.document.getElementById('dash-root'), { childList: true, characterData: true, subtree: true });
  w.addEventListener('error', (e) => errors.push('event: ' + (e.error ? e.error.stack : e.message)));
  for (const k in storage) w.localStorage.setItem(k, storage[k]);
  for (const s of scripts) { try { vm.runInContext(fs.readFileSync(path.join(dir, s), 'utf8'), dom.getInternalVMContext(), { filename: s }); } catch (e) { errors.push('script ' + s + ': ' + e.stack); } }
  dash.ready = true;
  const drawAll = () => { onData.forEach((f) => { try { f(); } catch (e) { errors.push('onData: ' + e.stack); } }); Object.keys(draws).forEach((n) => dash.draw(n)); };
  drawAll();
  const tick = (ms = 30) => new Promise((r) => setTimeout(r, ms));
  await tick(50);
  const $ = (s) => w.document.querySelector(s), $$ = (s) => [...w.document.querySelectorAll(s)];
  return { w, dom, dash, errors, stray, paint, $, $$, tick, drawAll, state, draws,
    text: (s) => { const e = $(s); return e ? e.textContent.replace(/\s+/g, ' ').trim() : null; },
    type: (s, v) => { const e = $(s); e.value = v; e.dispatchEvent(new w.Event('input', { bubbles: true })); },
    key: (s, k, o = {}) => { const e = typeof s === 'string' ? $(s) : s; e.dispatchEvent(new w.KeyboardEvent('keydown', { key: k, bubbles: true, cancelable: true, ...o })); },
    click: (e) => { e = typeof e === 'string' ? $(e) : e; e.dispatchEvent(new w.MouseEvent('click', { bubbles: true, cancelable: true })); },
    change: (s, v) => { const e = $(s); if (e.type === 'checkbox') e.checked = v; else e.value = v; e.dispatchEvent(new w.Event('change', { bubbles: true })); },
    close: () => { w.close(); } };
};
