// Press every control on the page once, with a node picked, and see that nothing faults and nothing is written
// outside a drawing. Table rows are left out, since there are thousands of them and the cards cover those routes;
// this is about the controls a reader can see: the buttons in the panels, the cards and the help.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 400)); } else console.log('ok  ', what, '|', String(saw).slice(0, 150)); };

  const p = await load(), w = p.w;
  // A rejected capability (no download, no database in this harness) must not land as an unhandled rejection.
  process.on('unhandledRejection', (e) => { p.errors.push('unhandled rejection: ' + ((e && e.message) || e)); });
  await p.tick(1300);
  w.pgSelectNode('GENE:DRD2');
  await p.tick(1200);

  const controls = p.$$('button').filter((b) => !b.closest('tbody') && b.textContent.trim().length > 0);
  check('the page has its controls up', controls.length > 60, controls.length + ' buttons outside the tables');

  const faulted = [];
  for (const b of controls) {
    if (!b.isConnected) continue;
    const label = b.textContent.trim().slice(0, 36), card = (b.closest('.pg-card') || {}).id || '(page)';
    const before = p.errors.length;
    try { b.dispatchEvent(new w.MouseEvent('click', { bubbles: true })); } catch (e) { faulted.push(label + ' @' + card + ' threw ' + e.message); continue; }
    await p.tick(200);
    if (p.errors.length > before) faulted.push(label + ' @' + card + ': ' + p.errors.slice(before).join(' ').slice(0, 100));
  }
  check('each one can be pressed without a fault', faulted.length === 0, faulted.slice(0, 4).join(' | ') || controls.length + ' pressed, none faulted');
  check('and none of them writes outside a drawing', p.stray.length === 0, p.stray.slice(0, 3).join(' | ') || 'no stray writes');

  // The page is still usable at the end of all that.
  w.pgSelectNode('GENE:TPH2');
  await p.tick(1000);
  check('the page still draws afterwards', /Showing \d+ node/.test(p.text('[data-draw="graph-status"]')), p.text('[data-draw="graph-status"]').slice(0, 110));
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
