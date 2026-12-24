// What the saved SVG holds, against the two claims the page makes about it: the whole drawing however it is
// zoomed, and the labels the label filters choose rather than the ones on screen.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 220)); } else console.log('ok  ', what, '|', String(saw).slice(0, 130)); };

  const p = await load(), w = p.w;
  await p.tick(900);
  w.pgSelectNode('GENE:DRD2');
  w.pgState.hops = 1;
  if (w.pgRedraw) w.pgRedraw();
  await p.tick(900);

  const built = () => { const out = w.pgBuildSvg(); return out && (out.svg || out.text || out); };
  const first = built();
  check('the drawing can be written out', typeof first === 'string' && first.indexOf('<svg') === 0, String(first).slice(0, 60));
  const box = /viewBox="([^"]+)"/.exec(first);
  check('it carries a view box of real numbers', !!box && box[1].split(' ').every((n) => Number.isFinite(+n)), box && box[1]);
  const nodes = w.pgGraphMade.lastNodes;
  const [bx, by, bw, bh] = box[1].split(' ').map(Number);
  const outside = nodes.filter((d) => d.x < bx || d.y < by || d.x > bx + bw || d.y > by + bh);
  check('every drawn node is inside it', outside.length === 0, outside.length + ' of ' + nodes.length + ' outside');

  // Zoomed in: the file still holds the whole drawing, not the part on screen.
  const surface = w.pgGraphMade.svg.node();
  surface.__zoom = Object.assign(Object.create(Object.getPrototypeOf(surface.__zoom || {})), surface.__zoom, { k: 4, x: -600, y: -400 });
  await p.tick(300);
  const zoomed = built();
  check('a zoomed drawing writes out the same view box', /viewBox="([^"]+)"/.exec(zoomed)[1] === box[1], /viewBox="([^"]+)"/.exec(zoomed)[1]);

  // The label filters, not the screen: every drawn node, then none.
  const count = (svg) => (svg.match(/<text/g) || []).length;
  const withDefaults = count(first);
  const which = p.$('#pg-label-which');
  which.value = 'all';
  which.dispatchEvent(new w.Event('change', { bubbles: true }));
  await p.tick(600);
  const withAll = count(built());
  check('"every drawn node" puts at least as many labels in the file', withAll >= withDefaults, withDefaults + ' by default, ' + withAll + ' with every node');
  const labels = p.$('#pg-labels');
  labels.checked = false;
  labels.dispatchEvent(new w.Event('change', { bubbles: true }));
  await p.tick(600);
  const withNone = built();
  check('turning labels off leaves only the caption', count(withNone) < withAll, count(withNone) + ' text elements left');
  check('and the caption is still the status line', /Showing 7 nodes|Showing \d+ nodes/.test(withNone), (withNone.match(/>[^<]*Showing[^<]*</) || ['none'])[0].slice(0, 80));

  // The caption can be turned off, and the title keeps it, as the checkbox says.
  labels.checked = true; labels.dispatchEvent(new w.Event('change', { bubbles: true }));
  const caption = p.$('#pg-export-caption');
  caption.checked = false; caption.dispatchEvent(new w.Event('change', { bubbles: true }));
  await p.tick(600);
  const noCaption = built();
  check('with the caption off the title still says what it shows', /<title>[^<]*Showing/.test(noCaption) && !/>[^<]*Showing[^<]*<\/text>/.test(noCaption), (noCaption.match(/<title>[^<]{0,60}/) || ['none'])[0]);

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
