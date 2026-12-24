// A cold reader's four tasks, done only through what the page shows: the search box, the lists it draws and the
// buttons on the cards. No page function is called directly, so this is what a reader can reach with a pointer.
// What it reports is the number of presses each task takes and whether the answer is on the screen at the end.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 240)); } else console.log('ok  ', what, '|', String(saw).slice(0, 170)); };

  const p = await load(), w = p.w;
  await p.tick(1100);
  let presses = 0;
  const press = async (el, wait = 800) => { presses++; el.dispatchEvent(new w.MouseEvent('click', { bubbles: true })); await p.tick(wait); };
  const type = async (text) => { const box = p.$('#pg-search'); box.value = text; box.dispatchEvent(new w.Event('input', { bubbles: true })); await p.tick(600); };
  const matches = () => p.$$('[data-draw="matches"] button');
  const firstMatch = (wanted) => matches().find((b) => wanted.test(b.textContent));

  // Task 1: a drug, and what it acts on.
  presses = 0;
  await type('haloperidol');
  const drugRow = firstMatch(/haloperidol/i);
  check('a reader can find a drug by name', Boolean(drugRow), drugRow ? drugRow.textContent.trim() : matches().map((b) => b.textContent.trim()).join(' / '));
  await press(drugRow);
  const entityCard = p.text('#card-entity');
  check('its card names what it does and what it acts on', /target|acts on|Targets/i.test(entityCard), presses + ' press: ' + entityCard.slice(0, 150));
  const drawTargets = p.$$('#card-entity button').find((b) => /acts on|targets/i.test(b.textContent));
  if (drawTargets) { await press(drawTargets, 1200); check('and one more press draws them', /Showing \d+ node/.test(p.text('[data-draw="graph-status"]')), presses + ' presses: ' + p.text('[data-draw="graph-status"]').slice(0, 110)); }

  // Task 2: a gene, and the symptoms recorded for it.
  presses = 0;
  await type('TPH2');
  const geneRow = firstMatch(/TPH2\s*·\s*gene/i) || firstMatch(/TPH2/i);
  await press(geneRow);
  const card = p.text('[data-draw="detail"]');
  check('a gene card is two presses away', /TPH2/.test(card), presses + ' presses: ' + card.slice(0, 110));
  const geneCardText = p.text('[data-draw="detail"]');
  check('and the records held against it are on the same card', /Symptom records/.test(geneCardText), (/Symptom records[^.]*\./.exec(geneCardText) || ['(no line)'])[0]);
  check('and it points at the card that holds them', /Symptom evidence card/.test(geneCardText), (/All of them[^.]*\./.exec(geneCardText) || ['(no pointer)'])[0]);
  const evidenceCard = p.$('#card-node-evidence');
  check('which lists them for this node', Boolean(evidenceCard) && /records? names? this node/.test(evidenceCard.textContent), evidenceCard ? evidenceCard.textContent.replace(/\s+/g, ' ').slice(0, 110) : 'no card');

  // Task 3: a symptom, and the perturbations recorded under it.
  presses = 0;
  await type('insomnia');
  const symptomRow = firstMatch(/insomnia/i);
  check('a reader can find a symptom by name', Boolean(symptomRow), symptomRow ? symptomRow.textContent.trim() : 'no row');
  await press(symptomRow);
  const symptomCard = p.text('#card-entity');
  check('its card counts the drugs and genes under it', /\d/.test(symptomCard) && /drug|gene|perturbation/i.test(symptomCard), presses + ' press: ' + symptomCard.slice(0, 170));

  // Task 4: the evidence behind an edge, from a node's own table.
  presses = 0;
  await type('DRD2');
  await press(firstMatch(/DRD2\s*·\s*gene/i) || firstMatch(/DRD2/i));
  const sourceButton = p.$$('[data-draw="neighbour-rows"] button')[0];
  check('a neighbour row offers its source', Boolean(sourceButton), sourceButton ? sourceButton.textContent.trim() : 'none');
  await press(sourceButton);
  const details = p.text('[data-draw="neighbour-rows"]');
  check('pressing it shows what stands behind that edge', /source|PMID|reference|Reactome|OmniPath|Human-GEM|CollecTRI/i.test(details), presses + ' presses from the search box: ' + details.slice(0, 180));

  // Task 5: the round trip, symptom to one of its genes to that gene's own records.
  presses = 0;
  await type('insomnia');
  await press(firstMatch(/insomnia/i));
  const geneTable = [...p.$('#card-entity').querySelectorAll('table')].find((table) => [...table.querySelectorAll('th')].some((th) => th.textContent.trim() === 'Gene'));
  check('the symptom card lists the genes recorded under it', Boolean(geneTable), geneTable ? [...geneTable.querySelectorAll('tbody tr')].length + ' rows' : 'no gene table');
  const geneCell = geneTable && geneTable.querySelector('tbody tr td button');
  check('and each gene is pressable', Boolean(geneCell), geneCell ? geneCell.textContent.trim() : 'plain text');
  if (geneCell) {
    const geneName = geneCell.textContent.trim();
    await press(geneCell, 1000);
    check('pressing one opens that gene', new RegExp(geneName).test(p.text('[data-draw="detail"]')), presses + ' presses: ' + p.text('[data-draw="detail"]').slice(0, 70));
    check('and its own records are counted there to go back the other way', /Symptom records/.test(p.text('[data-draw="detail"]')), (/Symptom records[^.]*\./.exec(p.text('[data-draw="detail"]')) || ['(no line)'])[0]);
  }

  check('nothing faulted through all five tasks', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
