// What the page says about itself on a narrow window, where the opening view packs a thousand nodes into a
// few hundred pixels. The harness reports the width the page asks for, so these are the page's own words.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 200)); } else console.log('ok  ', what, '|', String(saw).slice(0, 110)); };

  const narrow = await load({ width: 380 });
  await narrow.tick(900);
  const narrowStatus = narrow.text('[data-draw="graph-status"]');
  check('on a phone-width window the opening view says it is too dense to pick from', /square pixels of the drawing/.test(narrowStatus), narrowStatus.slice(narrowStatus.search(/At this window size/), narrowStatus.search(/At this window size/) + 150));
  check('and it names what to change', /Most nodes drawn/.test(narrowStatus) && /subsystem/.test(narrowStatus), 'names the control and the subsystem picker');
  check('nothing faults at that width', narrow.errors.length === 0 && narrow.stray.length === 0, narrow.errors.slice(0, 2).join(' | ') || 'no faults');

  // A small neighbourhood at the same width has room for its nodes, so the line must not appear.
  narrow.w.pgSelectNode('GENE:TPH2');
  narrow.w.pgState.hops = 1;
  if (narrow.w.pgRedraw) narrow.w.pgRedraw();
  await narrow.tick(900);
  const small = narrow.text('[data-draw="graph-status"]');
  check('a small neighbourhood says nothing about density', !/square pixels/.test(small), small.slice(0, 90));

  // A desktop-width window drawing the same thousand nodes has the room, so it says nothing either.
  const wide = await load({ width: 1000 });
  await wide.tick(900);
  const wideStatus = wide.text('[data-draw="graph-status"]');
  check('the same view on a wide window says nothing about density', !/square pixels/.test(wideStatus), wideStatus.slice(0, 90));
  check('both windows draw the same count', /1,000 nodes/.test(wideStatus) && /1,000 nodes/.test(narrowStatus), 'both at the 1,000-node limit');

  // The advice in that line has to name the levers the page actually offers, grouping among them.
  const crowded = narrowStatus || '';
  check('the crowding line names grouping as a way out', !/square pixels/.test(crowded) || /Group alike nodes/.test(crowded), (/square pixels[^.]*\./.exec(crowded) || ['(no crowding line)'])[0].slice(0, 190));

  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
