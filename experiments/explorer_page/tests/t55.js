// Every "Save these rows as a CSV file" button on the page: pressing one must run, report what became of it next to
// itself, and fault nothing. Two of them used to throw, because the save needs a way to report and those callers
// passed none, so the reader got no file and no message.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 240)); } else console.log('ok  ', what, '|', String(saw).slice(0, 150)); };

  const p = await load(), w = p.w;
  await p.tick(1300);
  // A picked node and a picked paper open the cards that carry the other save buttons.
  w.pgSelectNode('GENE:DRD2');
  await p.tick(1200);
  // A paper, reached as a reader reaches one: open the whole sources table and press a PMID in a source's own text.
  // Its own save is a separate caller of the shared helper, and the only one a press sweep would otherwise miss.
  const sources = p.$('#card-sources');
  const showAll = [...sources.querySelectorAll('button')].find((b) => /Show all/.test(b.textContent));
  if (showAll) { showAll.dispatchEvent(new w.MouseEvent('click', { bubbles: true })); await p.tick(1200); }
  const paperButton = [...sources.querySelectorAll('button')].find((b) => /^PMID \d{6,8}$/.test(b.textContent.trim()));
  check('a source names a paper to open', Boolean(paperButton), paperButton ? paperButton.textContent.trim() : 'none found');
  if (paperButton) {
    paperButton.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    await p.tick(1500);
    const paperCard = p.$('#card-paper');
    check('the paper card opens', !paperCard.hidden && /^PMID \d/.test(p.text('#pg-paper-title') || ''), p.text('#pg-paper-title') || '(no title)');
    const paperSave = [...paperCard.querySelectorAll('button')].find((b) => /Save these rows/.test(b.textContent));
    check('its edges can be saved', Boolean(paperSave), paperSave ? 'yes' : 'none');
    if (paperSave) {
      const before = p.errors.length;
      paperSave.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
      await p.tick(400);
      const note = ((paperSave.nextSibling || {}).textContent || '').trim();
      check('and pressing it runs and reports', p.errors.length === before && note.length > 0, note || 'no note | faults ' + (p.errors.length - before));
    }
  }

  const saves = p.$$('button').filter((b) => /Save these rows as a CSV/i.test(b.textContent));
  check('the page offers saves on its tables', saves.length >= 4, saves.length + ' buttons, in ' + saves.map((b) => (b.closest('.pg-card') || {}).id || '(no card)').join(', '));

  const silent = [], faulted = [];
  for (const b of saves) {
    const where = (b.closest('.pg-card') || {}).id || '(no card)';
    const before = p.errors.length;
    b.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    await p.tick(400);
    if (p.errors.length > before) faulted.push(where + ': ' + p.errors.slice(before).join(' ').slice(0, 90));
    // The note sits beside the button and carries the outcome; in this harness no download exists, so it says so.
    const note = b.nextSibling && b.nextSibling.textContent ? b.nextSibling.textContent.trim() : '';
    if (!note) silent.push(where);
  }
  check('pressing each one faults nothing', faulted.length === 0, faulted.join(' | ') || saves.length + ' pressed, no faults');
  check('and each one says what became of it', silent.length === 0, silent.join(', ') || 'every button reported');

  // The evidence card is the fullest table on the page, and its save writes the rows the filter leaves, not the page.
  w.pgSelectNode('GENE:DRD2');
  await p.tick(1400);
  const evidenceCard = p.$('#card-node-evidence');
  const evidenceSave = [...evidenceCard.querySelectorAll('button')].find((b) => /Save these rows/.test(b.textContent));
  check('the symptom evidence table offers a save', Boolean(evidenceSave), evidenceSave ? 'yes' : 'none');
  if (evidenceSave) {
    const before = p.errors.length;
    evidenceSave.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    await p.tick(400);
    check('pressing it runs and reports', p.errors.length === before && /./.test((evidenceSave.nextSibling || {}).textContent || ''), ((evidenceSave.nextSibling || {}).textContent || '').trim() || 'no note');
  }
  // A card with only a few records gets one too, where there is no filter.
  w.pgSelectNode('GENE:AARS1');
  await p.tick(1200);
  const fewSave = [...p.$('#card-node-evidence').querySelectorAll('button')].find((b) => /Save these rows/.test(b.textContent));
  check('and so does a card with only a few records', Boolean(fewSave), fewSave ? 'yes' : 'none');

  check('nothing faulted overall', p.stray.length === 0, p.stray.slice(0, 2).join(' | ') || 'no stray writes');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
