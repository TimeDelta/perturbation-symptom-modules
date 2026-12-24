// Four worked examples under the search box, for a reader who does not know what to ask. They are picked from the
// data, they open what they name, and they go once the reader has picked something of their own.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 260)); } else console.log('ok  ', what, '|', String(saw).slice(0, 150)); };
  const p = await load(), w = p.w;
  await p.tick(2200);

  const where = () => p.$('[data-draw="examples"]');
  const text = () => (where().textContent || '').replace(/\s+/g, ' ').trim();
  const buttons = () => [...where().querySelectorAll('button')];
  check('the examples are on the opening view', /Not sure where to start/.test(text()), text().slice(0, 120));
  check('there are four of them', buttons().length === 4, buttons().map((b) => b.textContent).join(' | '));

  // Each one names something the data holds, not a name written into the page.
  const labels = buttons().map((b) => b.textContent);
  const gene = (/A gene: (.+)/.exec(labels[0]) || [])[1];
  const drug = (/A study drug: (.+)/.exec(labels[1]) || [])[1];
  const symptom = (/A symptom: (.+)/.exec(labels[2]) || [])[1];
  const route = (/A route: (.+) to (.+)/.exec(labels[3]) || []).slice(1);
  const idx = w.pgIndex();
  check('the gene it offers is a gene node', Boolean(gene) && idx.nodes.some((r) => r.name === gene && r.type === 'g'), gene);
  check('the drug it offers is in the drug-target file', Boolean(drug) && w.dash.data('drug_targets').data.some((t) => String(t.drug).trim() === drug), drug);
  check('the symptom it offers is in the evidence table', Boolean(symptom) && w.dash.data('evidence').data.some((r) => String(r.symptom).trim() === symptom), symptom);
  check('the route it offers names two nodes', route.length === 2 && route[0] !== route[1], route.join(' to '));

  // Pressing each one opens what it names.
  buttons()[1].dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
  await p.tick(1200);
  const opened = w.pgEntityOf();
  check('the drug example opens that drug', Boolean(opened) && opened.kind === 'drug' && opened.name === drug, JSON.stringify(opened));
  check('and the examples step aside once something is picked', text() === '', JSON.stringify(text()));

  const back = p.$('#pg-subsystem');
  back.value = 'all:nodes';
  back.dispatchEvent(new w.Event('change', { bubbles: true }));
  await p.tick(2500);
  check('they come back on the whole-graph view', /Not sure where to start/.test(text()), text().slice(0, 80));

  buttons()[0].dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
  await p.tick(1300);
  check('the gene example picks that gene', w.pgState.seedMode === 'node' && idx.nodes[idx.byId.get(w.pgState.seedId)].name === gene, w.pgState.seedId);

  back.value = 'all:nodes';
  back.dispatchEvent(new w.Event('change', { bubbles: true }));
  await p.tick(2500);
  buttons()[3].dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
  await p.tick(1500);
  const status = (p.text('[data-draw="path-status"]') || '').replace(/\s+/g, ' ');
  check('the route example really finds a route', new RegExp('From ' + route[0] + ' to ' + route[1] + ': \\d+ edges').test(status), status.slice(0, 120));

  // With the evidence file gone there is nothing to offer, and the line stays empty rather than half-built.
  const q = await load({ failed: ['evidence'] });
  await q.tick(2000);
  check('a missing evidence file leaves no half-built line', ((q.$('[data-draw="examples"]') || {}).textContent || '').trim() === '', 'empty');

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0 && q.errors.length === 0 && q.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || q.errors.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
