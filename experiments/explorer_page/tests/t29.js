// The brief's own test, run as the page offers it: press each of the four "Try one" buttons and see whether a
// reader reaches the drug, the symptom, the gene and the evidence behind an edge without being told how.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 220)); } else console.log('ok  ', what, '|', String(saw).slice(0, 130)); };

  const p = await load(), w = p.w;
  await p.tick(900);
  const buttons = () => p.$$('[data-draw="try-these"] button');
  const press = async (label) => { const b = buttons().find((x) => x.textContent === label); b.click(); await p.tick(900); };
  const entity = () => p.text('[data-draw="entity-card"]') || p.text('#card-entity') || '';

  // 1. A drug.
  await press('aripiprazole');
  const drug = entity() || p.text('[data-draw="detail"]');
  check('the drug opens a card of its own', /aripiprazole/i.test(drug), drug.slice(0, 130));
  check('the card names the targets it acts on', /share|target/i.test(drug), drug.slice(0, 160));
  // The nodes this drug acts on, from the drug-target file, so the test presses a target and not a symptom.
  const idx = w.pgIndex(), targets = w.dash.data('drug_targets');
  const targetNames = (targets.data || []).filter((r) => String(r.drug).toLowerCase() === 'aripiprazole').map((r) => idx.nodes[+r.i] && idx.nodes[+r.i].name).filter(Boolean);
  check('the drug file names the nodes it acts on', targetNames.length > 0, targetNames.join(', '));
  const targetButton = p.$$('button').find((b) => targetNames.includes((b.textContent || '').trim()));
  check('one of those nodes can be pressed on the page', !!targetButton, targetButton ? targetButton.textContent : 'no button carries a target name');
  if (targetButton) { targetButton.click(); await p.tick(900); }
  const afterTarget = p.text('[data-draw="detail"]');
  check('pressing a target opens that node', targetNames.some((n) => afterTarget.indexOf(n) >= 0) && /Degree|Type/.test(afterTarget), afterTarget.slice(0, 130));

  // 2. A symptom.
  await press('intellectual disability');
  const symptom = entity();
  check('the symptom opens a card of its own', /intellectual disability/i.test(symptom), symptom.slice(0, 130));
  check('the card carries the records behind it', /grade|record|weight/i.test(symptom), symptom.slice(0, 200));
  // The count beside "drugs that induce it" is nodes, not drugs, so the button has to say so where it is read.
  const partButtons = p.$$('[data-draw="entity-parts"] button');
  const drugPart = partButtons.find((b) => /drugs that induce it/.test(b.textContent));
  check('the drug part says what its count counts', !!drugPart && /nodes that the \d+ drugs inducing it act on/.test(drugPart.title), drugPart ? drugPart.title : 'no inducing-drugs button');
  check('every part button carries that sentence for a screen reader', partButtons.every((b) => (b.getAttribute('aria-label') || '').indexOf('Draws') === 0), partButtons.map((b) => (b.getAttribute('aria-label') || '').slice(0, 24)).join(' | '));

  // 3. A gene, and the evidence behind one of its edges.
  await press('DRD2');
  const gene = p.text('[data-draw="detail"]');
  check('the gene opens its node card', /DRD2/.test(gene) && /Degree/.test(gene), gene.slice(0, 130));
  const neighbours = p.text('#card-neighbours');
  check('its neighbours are listed', neighbours.length > 60, neighbours.slice(0, 120));
  const made = w.pgGraphMade;
  const fit = (made.svg && made.svg.node() && made.svg.node().__zoom) || { k: 1, x: 0, y: 0 };
  const link = (made.lastLinks || []).find((l) => l.source && l.target && !l.source.group && !l.target.group && Math.hypot(l.target.x - l.source.x, l.target.y - l.source.y) > 40);
  if (link && !made.usesCanvas) {
    const box = p.$('#pg-graph-box');
    const at = { clientX: ((link.source.x + link.target.x) / 2) * fit.k + fit.x, clientY: ((link.source.y + link.target.y) / 2) * fit.k + fit.y, bubbles: true };
    box.dispatchEvent(new w.MouseEvent('pointermove', at));
    await p.tick(150);
    box.dispatchEvent(new w.MouseEvent('click', at));
    await p.tick(500);
    const note = p.text('[data-draw="edge-note"]');
    check('an edge of that gene says what stands behind it', /Source in the edge file/.test(note), note.slice(0, 150));
    check('and it says where to look that source up', /look|query|page/i.test(note), note.slice(note.search(/look|query|page/i), note.search(/look|query|page/i) + 90));
  } else {
    check('the gene view draws edges to point at', false, made.usesCanvas ? 'canvas view, pointing tested in t13' : 'no edge found');
  }

  // 4. A paper.
  await press('PMID 24944211');
  const status = p.text('[data-draw="graph-status"]');
  check('the paper draws the edges that name it', /paper|PMID/i.test(status), status.slice(0, 150));

  check('nothing faulted on any of the four', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
