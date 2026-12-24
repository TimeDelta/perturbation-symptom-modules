// The four claims the page's own "From the keyboard" paragraph makes, each tried: the compartment buttons under
// the arrow keys, Escape over an edge note, Enter on a chart row, and a Shift drag over the drawing.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 200)); } else console.log('ok  ', what, '|', String(saw).slice(0, 120)); };

  const p = await load(), w = p.w;
  await p.tick(800);
  // A small neighbourhood, so the drawing is SVG and its edges can be pointed at.
  w.pgSelectNode('GENE:TPH2');
  w.pgState.hops = 1;
  if (w.pgRedraw) w.pgRedraw();
  await p.tick(1000);

  // 1. Left and right arrows step through the compartment buttons.
  const compButtons = p.$$('[data-draw="comp-picker"] button');
  check('the compartment buttons are there to step through', compButtons.length > 1, compButtons.length + ' buttons');
  const focusNow = () => JSON.stringify(w.pgState.compFocus === undefined || w.pgState.compFocus === null ? null : [].concat(w.pgState.compFocus));
  const before = focusNow();
  w.document.dispatchEvent(new w.KeyboardEvent('keydown', { key: 'ArrowRight', bubbles: true }));
  await p.tick(400);
  const afterRight = focusNow();
  check('the right arrow moves the drawing to the next compartment', afterRight !== before, before + ' then ' + afterRight);
  w.document.dispatchEvent(new w.KeyboardEvent('keydown', { key: 'ArrowLeft', bubbles: true }));
  await p.tick(400);
  check('the left arrow goes back to where it was', focusNow() === before, afterRight + ' then ' + focusNow());
  const field = p.$('#pg-search') || p.$$('input[type="text"]')[0];
  if (field) {
    field.focus();
    const held = focusNow();
    field.dispatchEvent(new w.KeyboardEvent('keydown', { key: 'ArrowRight', bubbles: true }));
    await p.tick(300);
    check('an arrow key typed in a text box leaves the drawing alone', focusNow() === held, held);
  }

  // 2. An edge note, opened by pointing at an edge and clicking, and closed with Escape.
  const made = w.pgGraphMade;
  const link = (made.lastLinks || []).find((l) => l.source && l.target && !l.source.group && !l.target.group && Math.hypot(l.target.x - l.source.x, l.target.y - l.source.y) > 40);
  check('the drawing holds an edge long enough to point at', !!link, link ? Math.round(Math.hypot(link.target.x - link.source.x, link.target.y - link.source.y)) + ' pixels long' : 'none');
  const box = p.$('#pg-graph-box');
  // The drawing fits its layout into the box with a zoom transform, so a pointer lands on an edge only once that
  // transform has been applied to the midpoint.
  const fit = (made.svg && made.svg.node().__zoom) || { k: 1, x: 0, y: 0 };
  const at = { clientX: ((link.source.x + link.target.x) / 2) * fit.k + fit.x, clientY: ((link.source.y + link.target.y) / 2) * fit.k + fit.y, bubbles: true };
  box.dispatchEvent(new w.MouseEvent('pointermove', at));
  await p.tick(200);
  const tip = p.$('#pg-graph-box .pg-tip');
  check('pointing at an edge names its source', tip && !tip.hidden && /Click for what stands behind this edge/.test(tip.textContent), tip ? tip.textContent.slice(0, 90) : 'no tip');
  box.dispatchEvent(new w.MouseEvent('click', at));
  await p.tick(400);
  const note = p.text('[data-draw="edge-note"]');
  check('clicking it opens the note about that edge', note.length > 40, note.slice(0, 100));
  w.document.dispatchEvent(new w.KeyboardEvent('keydown', { key: 'Escape', bubbles: true }));
  await p.tick(300);
  check('Escape closes the edge note', p.text('[data-draw="edge-note"]').length < 5, p.text('[data-draw="edge-note"]').slice(0, 60) || 'empty');

  // 3. Tab reaches a chart row, and Enter opens that row's breakdown; Escape closes it.
  const rows = p.$$('#card-relations svg > g[role="button"]');
  check('each chart row is a button for the keyboard', rows.length > 1 && rows[0].getAttribute('tabindex') === '0', rows.length + ' rows, aria-label ' + (rows[0] && rows[0].getAttribute('aria-label') || '').slice(0, 50));
  rows[0].dispatchEvent(new w.KeyboardEvent('keydown', { key: 'Enter', bubbles: true }));
  await p.tick(500);
  const title = p.text('[data-draw="breakdown-title"]');
  check('Enter on a row opens its breakdown', title.length > 3, title.slice(0, 80));
  w.document.dispatchEvent(new w.KeyboardEvent('keydown', { key: 'Escape', bubbles: true }));
  await p.tick(300);
  check('Escape closes the breakdown', p.$$('#pg-breakdown').every((el) => el.hidden) || p.text('[data-draw="breakdown-title"]').length < 3, 'closed');

  // 4. A Shift drag over the drawing starts and ends an area selection.
  const drag = (type, x, y) => { const ev = new w.MouseEvent(type, { clientX: x, clientY: y, bubbles: true, shiftKey: true, button: 0 }); Object.defineProperty(ev, 'pointerId', { value: 1 }); box.dispatchEvent(ev); };
  drag('pointerdown', 40, 40);
  drag('pointermove', 300, 300);
  drag('pointerup', 300, 300);
  await p.tick(500);
  const boxNote = p.text('[data-draw="box-note"]');
  check('a Shift drag ends in a note about the area', boxNote.length > 10, boxNote.slice(0, 110));
  check('nothing faulted through all four', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');

  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
