// What a reader using a screen reader or a keyboard finds: every control named, every table headed, the drawing
// and every chart labelled, and nothing interactive that cannot be reached.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 300)); } else console.log('ok  ', what, '|', String(saw).slice(0, 130)); };

  const p = await load({ width: 1200 }), w = p.w;
  await p.tick(1100);
  w.pgSelectNode('GENE:DRD2');
  await p.tick(900);
  p.$$('details').forEach((d) => { d.open = true; });
  await p.tick(700);

  const named = (el) => {
    const id = el.getAttribute('id');
    const label = id ? w.document.querySelector(`label[for="${id}"]`) : null;
    const wrapping = el.closest('label');
    return !!(el.getAttribute('aria-label') || el.getAttribute('aria-labelledby') || el.getAttribute('title') || label || wrapping);
  };

  // 1. Every input, select and textarea carries a name of some kind.
  const fields = p.$$('input, select, textarea');
  const unnamed = fields.filter((el) => !named(el));
  check('every control the page shows has a name', unnamed.length === 0, unnamed.map((el) => el.tagName + '#' + (el.id || el.type)).join(', ') || fields.length + ' controls, all named');

  // 2. Every button has text or a name of its own.
  const buttons = p.$$('button');
  const silent = buttons.filter((b) => !(b.textContent || '').trim() && !b.getAttribute('aria-label') && !b.getAttribute('title'));
  check('every button says what it does', silent.length === 0, silent.map((b) => b.id || b.className).join(', ') || buttons.length + ' buttons, all named');

  // 3. Every table has a header row.
  const tables = p.$$('table');
  const headless = tables.filter((t) => !t.querySelector('thead th, tr th'));
  check('every table has headers', headless.length === 0, headless.length ? headless.map((t) => (t.closest('[id]') || {}).id).join(', ') : tables.length + ' tables, all headed');

  // 4. The drawing and the charts are labelled images or groups.
  // A swatch beside its own words is decorative and is marked aria-hidden, which is the right treatment; what has
  // to carry a label is a drawing that stands for data on its own.
  const svgs = p.$$('svg').filter((s) => s.closest('[data-draw]') && s.getAttribute('aria-hidden') !== 'true');
  const bare = svgs.filter((s) => !s.getAttribute('aria-label') && !s.getAttribute('role') && !s.querySelector('title'));
  check('every drawing carries a role or a label', bare.length === 0, bare.map((s) => s.closest('[data-draw]').getAttribute('data-draw')).join(', ') || svgs.length + ' drawings, all labelled');

  // 5. The status lines a reader is told about are live regions.
  const live = p.$$('[aria-live]').length;
  check('the lines that change on their own are live regions', live >= 3, live + ' live regions');

  // 6. Nothing interactive is hidden from the keyboard with a negative tabindex.
  const unreachable = p.$$('button, a[href], input, select').filter((el) => el.getAttribute('tabindex') === '-1' && !el.hasAttribute('hidden'));
  check('no control is kept from the keyboard', unreachable.length === 0, unreachable.map((el) => el.tagName + '#' + (el.id || '')).join(', ') || 'none');

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
