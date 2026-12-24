// The brain cell-class card. The real values are a 3.7 MB file the test bed cannot hold, so the values here are a
// fixture in the real file's shape; the class key is the page's own, read from the artifact's asset.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 220)); } else console.log('ok  ', what, '|', String(saw).slice(0, 130)); };

  const p = await load(), w = p.w;
  await p.tick(900);
  const card = () => p.text('[data-draw="node-cells"]');
  const bars = () => p.$$('[data-draw="node-cells"] svg g rect').filter((r) => r.style.fill && r.style.fill !== 'transparent');

  // A gene: every class with a value, largest first, in plain words.
  w.pgSelectNode('GENE:DRD2');
  await p.tick(700);
  check('a gene gets one bar per class', bars().length === 17, bars().length + ' bars');
  const labels = p.$$('[data-draw="node-cells"] svg g text').map((t) => t.textContent);
  check('the classes read in plain words', labels.includes('medium spiny neuron') && labels.includes('ependymal and choroid plexus'), labels.slice(0, 4).join(', '));
  const values = labels.filter((t) => /^[\d,]+\.\d$/.test(t)).map((t) => +t.replace(/,/g, ''));
  check('the bars are sorted largest first', values.length > 3 && values.every((v, k) => k === 0 || values[k - 1] >= v), values.slice(0, 5).join(' '));

  // Pointing at the Purkinje bar: the pooled types and the caveat the caption promises.
  const purkinje = p.$$('[data-draw="node-cells"] svg g').find((g) => (g.textContent || '').indexOf('purkinje neuron') === 0);
  const hit = purkinje && [...purkinje.querySelectorAll('rect')].find((r) => r.style.fill === 'transparent');
  if (hit) {
    hit.dispatchEvent(new w.MouseEvent('pointermove', { clientX: 40, clientY: 40, bubbles: true }));
    await p.tick(200);
    const tip = p.$('[data-draw="node-cells"] .pg-tip') || p.$('.pg-tip');
    const tipText = tip ? tip.textContent : '';
    check('the Purkinje bar says what it pools', /cerebellar purkinje cells/i.test(tipText), tipText.slice(0, 120));
    check('and carries the caveat about the 31 extra nuclei', /not a value HPA publishes/.test(tipText), tipText.slice(tipText.search(/With 31/), tipText.search(/With 31/) + 90));
  } else check('the Purkinje bar is there to point at', false, 'no purkinje row');

  // The node file's own largest value, where it is larger than any of the 17 classes.
  check('the card reconciles the node file\u2019s stored value', /stores 223.8 nCPM/.test(card()) && /more than the largest of these 17 brain classes/.test(card()), card().slice(card().search(/The node file stores/), card().search(/The node file stores/) + 150));

  // A protein carries the values of the gene that encodes it.
  w.pgSelectNode('PROTEIN:DRD2');
  await p.tick(600);
  check('a protein shows the gene\u2019s values', bars().length === 17, bars().length + ' bars');

  // A gene whose row is there but empty, and a node type that carries no values at all.
  w.pgSelectNode('GENE:DRD3');
  await p.tick(600);
  check('an empty row says the HPA data has no row for the gene', /No values/.test(card()) && /gene/.test(card()), card().slice(0, 120));
  w.pgSelectNode('MAM00001c');
  await p.tick(600);
  check('a metabolite says which node types carry values', /only genes, proteins and reactions carry them/.test(card()), card().slice(0, 120));

  // A gene with no row in the file at all.
  const idx = w.pgIndex();
  const missing = idx.nodes.find((n) => n.type === 'g' && n.id !== 'GENE:DRD2' && n.id !== 'GENE:DRD3');
  w.pgSelectNode(missing.id);
  await p.tick(600);
  check('a gene the file skips says so', /has no row for this gene/.test(card()), card().slice(0, 120));

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
