// A symptom from the crosswalk that no record carries by that name: four of the 24 constructs are in that state, and
// the card has to say so and still draw something, through the terms each was mapped from.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 220)); } else console.log('ok  ', what, '|', String(saw).slice(0, 130)); };

  const p = await load(), w = p.w;
  await p.tick(1200);
  const card = () => (p.text("#card-entity") || "").replace(/\s+/g, ' ');

  for (const name of ['irritability or aggression', 'suicidality', 'psychomotor agitation', 'increased appetite']) {
    w.pgSelectEntity('symptom', name);
    await p.tick(700);
    const text = card();
    check(`"${name}" says no record carries that name`, /No evidence record carries this name/.test(text), text.slice(0, 90));
    check('and names the terms whose records it draws instead', /Records under the name of one of its HPO or MedDRA terms/.test(text) && /\(\d+\)/.test(text), text.slice(text.search(/terms \(matched by name\)/), text.search(/terms \(matched by name\)/) + 110));
    const drawn = (w.pgGraphMade.lastNodes || []).length;
    check('and the drawing holds those nodes', drawn > 0, drawn + ' nodes drawn');
  }

  // A symptom that does carry records of its own keeps the ordinary card.
  w.pgSelectEntity('symptom', 'insomnia');
  await p.tick(700);
  check('a symptom with its own records says nothing of the sort', !/No evidence record carries this name/.test(card()), card().slice(0, 100));

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
