// Reliability reads the same in all three tables that show it, and to the precision the file carries, so a value of
// 0.9997 never appears as 1.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 260)); } else console.log('ok  ', what, '|', String(saw).slice(0, 150)); };
  const p = await load(), w = p.w;
  await p.tick(2000);
  const rows = w.dash.data('evidence').data;
  const shown = (v) => String(+(+v).toFixed(4));

  // The file's own values, and how many of them three decimals would round to 1.
  const values = rows.map((r) => +r.reliability).filter(Number.isFinite);
  const roundedToOne = values.filter((v) => v !== 1 && +v.toFixed(3) === 1).length;
  check('the file holds values that three decimals would call 1', roundedToOne > 0, roundedToOne + ' records');

  // A drug card.
  const drugRow = rows.find((r) => String(r.ptype) === 'drug' && +r.reliability !== 1 && +r.reliability > 0.99);
  w.pgSelectEntity('drug', String(drugRow.perturbation).trim());
  await p.tick(1700);
  const drugCard = (p.text('#card-entity') || '').replace(/\s+/g, ' ');
  check('the drug card shows it in full', drugCard.includes(shown(drugRow.reliability)), String(drugRow.perturbation) + ' at ' + shown(drugRow.reliability));

  // A symptom card.
  const symptomRow = rows.find((r) => +r.reliability !== 1 && +r.reliability > 0.99 && String(r.symptom).trim());
  w.pgSelectEntity('symptom', String(symptomRow.symptom).trim());
  await p.tick(1700);
  const symptomCard = (p.text('#card-entity') || '').replace(/\s+/g, ' ');
  check('the symptom card shows one in full', /0\.99[0-9][0-9]/.test(symptomCard), (/0\.99[0-9][0-9]/.exec(symptomCard) || [''])[0]);

  // The node evidence card.
  const index = w.pgIndex();
  let node = null;
  const evidence = w.pgEvidenceIndex();
  for (const [i, list] of evidence.byNode) { if (list.some((r) => +r.reliability !== 1 && +r.reliability > 0.99)) { node = i; break; } }
  w.pgSelectNode(index.nodes[node].id);
  await p.tick(1700);
  const nodeCard = (p.text('#card-node-evidence') || '').replace(/\s+/g, ' ');
  check('the node evidence card shows one in full', /0\.99[0-9][0-9]/.test(nodeCard), (/0\.99[0-9][0-9]/.exec(nodeCard) || [''])[0]);

  // A record that really is 1 still reads 1, not 1.0000.
  const certain = rows.find((r) => +r.reliability === 1 && String(r.ptype) === 'drug');
  if (certain) {
    w.pgSelectEntity('drug', String(certain.perturbation).trim());
    await p.tick(1700);
    const card = (p.text('#card-entity') || '').replace(/\s+/g, ' ');
    check('a reliability of 1 still reads 1', !/1\.0000/.test(card), 'no 1.0000 on the card');
  }

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
