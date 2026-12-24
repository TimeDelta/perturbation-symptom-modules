// Every way of colouring the nodes: each one has to colour the drawing, show a key that says what the colours
// mean, and leave no node without a colour.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 200)); } else console.log('ok  ', what, '|', String(saw).slice(0, 120)); };

  const p = await load({ width: 1200 }), w = p.w;
  await p.tick(1000);
  w.pgSelectNode('GENE:DRD2');
  w.pgState.hops = 2;
  w.pgState.max = 120;
  if (w.pgRedraw) w.pgRedraw();
  await p.tick(1200);

  const select = p.$('#pg-color-by');
  const options = [...select.options].map((o) => [o.value, o.textContent]);
  check('the page offers several ways to colour', options.length === 6, options.map(([, t]) => t).join(' / '));

  for (const [value, label] of options) {
    select.value = value;
    select.dispatchEvent(new w.Event('change', { bubbles: true }));
    await p.tick(900);
    const made = w.pgGraphMade;
    const paint = w.pgNodePaint ? w.pgNodePaint() : null;
    const nodes = made.lastNodes || [];
    const colours = paint ? nodes.map((d) => paint(d)).filter(Boolean) : [];
    check(`"${label}" gives every node a colour`, colours.length === nodes.length && colours.every((c) => String(c).length > 2), colours.length + ' of ' + nodes.length + ', first ' + colours[0]);
    const key = (p.text('[data-draw="color-scale"]') || '') + ' ' + (p.text('[data-draw="comp-legend"]') || '') + ' ' + (p.text('[data-draw="shape-legend"]') || '');
    check(`and a key that says what "${label}" means`, key.trim().length > 0, key.trim().slice(0, 110));
    check(`nothing faults while colouring by ${value}`, p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  }

  // Back to node type, and the drawing still holds together.
  select.value = 'type';
  select.dispatchEvent(new w.Event('change', { bubbles: true }));
  await p.tick(800);
  check('and it goes back to node type', (w.pgGraphMade.lastNodes || []).length > 0 && w.pgState.colorBy === 'type', w.pgState.colorBy + ', ' + (w.pgGraphMade.lastNodes || []).length + ' nodes');

  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
