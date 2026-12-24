// A returning reader whose saved default view is no longer sound: corrupt text, a subsystem the graph no longer
// has, a view the last visit never finished opening. None of these should leave the page stuck or silent.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 220)); } else console.log('ok  ', what, '|', String(saw).slice(0, 130)); };
  const KEY = 'pg-default-view-v1', OPENING = 'pg-default-view-opening';

  // 1. Text that is not JSON at all.
  let p = await load({ storage: { [KEY]: '{not json' } });
  await p.tick(1200);
  check('a saved default that is not readable is ignored', (w => w.pgGraphMade && (w.pgGraphMade.lastNodes || []).length > 0)(p.w), (p.w.pgGraphMade.lastNodes || []).length + ' nodes drawn');
  check('and nothing faults over it', p.errors.length === 0, p.errors.slice(0, 2).join(' | ') || 'no faults');

  // 2. A view naming a subsystem the graph does not have.
  p = await load({ storage: { [KEY]: JSON.stringify({ seedMode: 'subsystem', subsystem: 'A subsystem that is not here', hops: 1, max: 200 }) } });
  await p.tick(1400);
  const status = p.text('[data-draw="graph-status"]');
  check('a view naming a subsystem that is gone still draws something', (p.w.pgGraphMade.lastNodes || []).length > 0 || /Pick a node or a subsystem/.test(status), status.slice(0, 110));
  check('and says where it is rather than going blank', status.trim().length > 10, status.slice(0, 110));
  check('nothing faults there either', p.errors.length === 0, p.errors.slice(0, 2).join(' | ') || 'no faults');

  // 3. The last visit started opening a saved default and never finished: the bar offers a way past it.
  p = await load({ storage: { [KEY]: JSON.stringify({ hops: 1, max: 200 }), [OPENING]: String(Date.now() - 60000) } });
  await p.tick(1400);
  const bar = p.text('[data-draw="default-alert"]');
  check('the page says the last visit did not finish opening it', bar.trim().length > 0, bar.slice(0, 140));
  const buttons = p.$$('#pg-default-alert button').filter((b) => !b.hidden).map((b) => b.textContent.trim());
  check('and offers a way out of it', buttons.length > 0, buttons.join(' | '));
  check('the drawing is there behind the bar', (p.w.pgGraphMade.lastNodes || []).length > 0, (p.w.pgGraphMade.lastNodes || []).length + ' nodes');

  // 4. Clearing the saved default empties the key.
  const clear = p.$$('#pg-default-alert button').find((b) => /Clear saved default/.test(b.textContent));
  if (clear) {
    clear.click();
    await p.tick(500);
    check('clearing it takes the saved view away', !p.w.localStorage.getItem(KEY), 'key is ' + String(p.w.localStorage.getItem(KEY)));
  } else check('the bar offers to clear the saved view', false, buttons.join(' | '));

  check('nothing faulted in any of the four', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
