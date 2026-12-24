// Every input on the page changed once, and the state a reader can reach by switching relations off: a node whose
// own edges all use switched-off relations drew nothing and the status said only "0 edges", which reads as a node
// with nothing on it rather than as a filter.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 300)); } else console.log('ok  ', what, '|', String(saw).slice(0, 170)); };

  const p = await load(), w = p.w;
  process.on('unhandledRejection', (e) => { p.errors.push('unhandled rejection: ' + ((e && e.message) || e)); });
  await p.tick(1300);
  w.pgSelectNode('GENE:DRD2');
  await p.tick(1200);

  // Every input changed once: searches, selects, numbers and checkboxes.
  const inputs = p.$$('input, select');
  check('the page has its inputs up', inputs.length > 40, inputs.length + ' inputs');
  const faulted = [];
  for (const el of inputs) {
    if (!el.isConnected) continue;
    const name = el.id || el.name || el.getAttribute('aria-label') || el.type;
    const before = p.errors.length;
    try {
      if (el.tagName === 'SELECT') { const values = [...el.options].map((o) => o.value); el.value = values[values.length - 1]; el.dispatchEvent(new w.Event('change', { bubbles: true })); }
      else if (el.type === 'checkbox' || el.type === 'radio') { el.checked = !el.checked; el.dispatchEvent(new w.Event('change', { bubbles: true })); }
      else if (el.type === 'range') { el.value = String(el.max || el.value); el.dispatchEvent(new w.Event('input', { bubbles: true })); }
      else { el.value = 'zz'; el.dispatchEvent(new w.Event('input', { bubbles: true })); }
    } catch (e) { faulted.push(name + ' threw ' + e.message); continue; }
    await p.tick(240);
    if (p.errors.length > before) faulted.push(name + ': ' + p.errors.slice(before).join(' ').slice(0, 100));
  }
  check('each one can be changed without a fault', faulted.length === 0, faulted.slice(0, 3).join(' | ') || inputs.length + ' changed, none faulted');
  check('and none of them writes outside a drawing', p.stray.length === 0, p.stray.slice(0, 3).join(' | ') || 'no stray writes');

  // Now the relation switches, from a clean load.
  const q = await load();
  await q.tick(1300);
  q.w.pgSelectNode('GENE:DRD2');
  await q.tick(1200);
  const relationBoxes = () => q.$$('input[type=checkbox]').filter((c) => !c.id);
  const labelOf = (c) => ((c.closest('label') || {}).textContent || '');
  check('the relations are switches of their own', relationBoxes().length > 20, relationBoxes().length + ' switches, first: ' + labelOf(relationBoxes()[0]).slice(0, 30));
  for (;;) { const on = relationBoxes().filter((c) => c.checked)[0]; if (!on) break; on.checked = false; on.dispatchEvent(new q.w.Event('change', { bubbles: true })); await q.tick(120); }
  await q.tick(1200);
  const status = q.text('[data-draw="graph-status"]');
  check('with every relation off the status names the switch', /None of the relations its 20 edges use is switched on/.test(status), status.slice(0, 200));
  check('and points at the control by its own name', /"Relations shown"/.test(status), (/switch one on[^.]*\./.exec(status) || ['(no pointer)'])[0]);

  const own = relationBoxes().find((c) => /^raises transcription of/.test(labelOf(c)));
  own.checked = true; own.dispatchEvent(new q.w.Event('change', { bubbles: true }));
  await q.tick(1600);
  const back = q.text('[data-draw="graph-status"]');
  check('switching its own relation back on draws its edges', /18 edges/.test(back) && !/None of the relations/.test(back), back.slice(0, 120));
  check('nothing faulted', q.errors.length === 0 && q.stray.length === 0, q.errors.slice(0, 2).join(' | ') || q.stray.slice(0, 2).join(' | ') || 'no faults');

  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
