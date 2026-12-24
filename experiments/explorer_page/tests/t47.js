// "Edges followed": both ways, outward only, inward only. These decide which nodes a reader sees as downstream of
// a perturbation, so the sets are checked against the edge file itself rather than against the page's own words.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 220)); } else console.log('ok  ', what, '|', String(saw).slice(0, 130)); };

  const p = await load({ width: 1200 }), w = p.w;
  await p.tick(1100);
  const idx = w.pgIndex();
  const seed = 'GENE:DRD2';
  const i = idx.byId.get(seed);

  // One hop as the file has it: every edge that touches the seed, split by which end the seed is.
  const outward = new Set(), inward = new Set();
  for (let q = idx.start[i]; q < idx.start[i + 1]; q++) {
    const k = idx.incident[q];
    if (idx.src[k] === i) outward.add(idx.tgt[k]);
    if (idx.tgt[k] === i) inward.add(idx.src[k]);
  }
  check('the seed has edges both ways in the file', outward.size > 0 && inward.size > 0, outward.size + ' out, ' + inward.size + ' in');

  const hoodFor = (dir) => {
    const st = Object.assign({}, w.pgState, { seedMode: 'node', seedId: seed, hops: 1, max: 1000, hopDir: dir, relsOff: new Set(), hideCurrency: false, brainOnly: false });
    return w.pgNeighbourhood(idx, st);
  };
  const setOf = (hood) => new Set(hood.order.filter((n) => n !== i));

  const both = setOf(hoodFor('both')), out = setOf(hoodFor('out')), into = setOf(hoodFor('in'));
  check('outward only holds the nodes the seed points at', out.size === outward.size && [...out].every((n) => outward.has(n)), out.size + ' against ' + outward.size);
  check('inward only holds the nodes that point at it', into.size === inward.size && [...into].every((n) => inward.has(n)), into.size + ' against ' + inward.size);
  const union = new Set([...outward, ...inward]);
  check('both ways is the two together', both.size === union.size && [...both].every((n) => union.has(n)), both.size + ' against ' + union.size);
  check('the three are not the same set', out.size !== both.size || into.size !== both.size, 'out ' + out.size + ', in ' + into.size + ', both ' + both.size);

  // What the page says it did.
  const select = p.$('#pg-hop-dir');
  w.pgSelectNode(seed);
  w.pgState.hops = 1;
  for (const [value, words] of [['out', /outward|from the picked node|written/i], ['in', /inward|into the picked node/i], ['both', /hop/i]]) {
    select.value = value;
    select.dispatchEvent(new w.Event('change', { bubbles: true }));
    await p.tick(900);
    const status = p.text('[data-draw="graph-status"]');
    check(`the status line says it followed edges ${value === 'both' ? 'both ways' : value === 'out' ? 'outward' : 'inward'}`, words.test(status), status.slice(0, 120));
    check(`and the drawing holds nodes with "${value}"`, (w.pgGraphMade.lastNodes || []).length > 1, (w.pgGraphMade.lastNodes || []).length + ' nodes');
  }

  // The help text's claim about what outward means, against the relation-ends table the page draws.
  const ends = p.text('[data-draw="relation-ends"]');
  check('the page counts which way each relation is written', ends.trim().length > 20 && /→|from|to/i.test(ends), ends.slice(0, 120));

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
