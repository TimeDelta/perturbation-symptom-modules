// The study drugs card: the medication side's counterpart to the symptoms card. A reader should be able to see what
// the drug-target file holds, sort it, filter it, press a drug through to its own card and keep the rows as a file.
const load = require('./harness');
const fs = require('fs'), path = require('path');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 260)); } else console.log('ok  ', what, '|', String(saw).slice(0, 160)); };

  const p = await load(), w = p.w;
  await p.tick(1800);
  const card = p.$('#card-drugs');
  check('the card is on the page', Boolean(card), card ? 'yes' : 'missing');
  const summary = (card.querySelector('summary') || {}).textContent || '';
  check('it counts the drugs the file names', /\(\d{3}\)$/.test(summary.trim()), summary.trim());

  // The count has to be the file's own count of distinct drug names.
  const csv = fs.readFileSync(path.join(__dirname, '../data/drug_targets.csv'), 'utf8').trim().split('\n');
  const head = csv[0].split(',');
  const at = head.indexOf('drug');
  const names = new Set(csv.slice(1).map((line) => line.split(',')[at].trim()).filter(Boolean));
  check('and that count matches the file', summary.includes('(' + names.size.toLocaleString('en-US') + ')'), names.size + ' names in the file against ' + summary.trim());

  const details = card.querySelector('details');
  details.open = true;
  await p.tick(300);
  const rowText = () => [...card.querySelectorAll('tbody tr')].map((tr) => [...tr.querySelectorAll('td')].map((td) => td.textContent.trim()));
  const first = rowText()[0] || [];
  check('the first row carries its counts', first.length >= 5 && /^\d/.test(first[1]) && /^\d/.test(first[2]), first.join(' | '));
  // Sorted by records, most first.
  const records = rowText().map((r) => +String(r[2]).replace(/,/g, ''));
  check('the rows start with the drug holding the most records', records.length > 2 && records[0] >= records[1] && records[1] >= records[2], records.slice(0, 4).join(' >= '));

  const showAll = [...card.querySelectorAll('button')].find((b) => /Show all \d+ rows/.test(b.textContent));
  check('the rest of the rows can be opened', Boolean(showAll), showAll ? showAll.textContent.trim() : 'none');
  if (showAll) { showAll.dispatchEvent(new w.MouseEvent('click', { bubbles: true })); await p.tick(700); check('and then every drug is listed', card.querySelectorAll('tbody tr').length === names.size, card.querySelectorAll('tbody tr').length + ' rows'); }

  // Pressing a drug opens its own card, with the same counts.
  const firstButton = card.querySelector('tbody tr td button');
  const drugName = firstButton.textContent.trim();
  const rowCounts = rowText()[0];
  firstButton.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
  await p.tick(1500);
  check('pressing a drug opens that drug', new RegExp('^' + drugName).test(p.text('#pg-entity-title') || ''), p.text('#pg-entity-title') || '(no title)');
  const body = p.text('[data-draw="entity-body"]') || '';
  check('and its own card agrees on the counts', body.includes(rowCounts[1]) && body.includes(rowCounts[2]), rowCounts.join(' | ') + ' against ' + body.slice(0, 90));

  // The rows can be kept.
  const save = [...card.querySelectorAll('button')].find((b) => /Save these rows/.test(b.textContent));
  check('the rows can be saved', Boolean(save), save ? 'yes' : 'none');
  if (save) {
    const before = p.errors.length;
    save.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    await p.tick(400);
    check('and the save reports what became of it', p.errors.length === before && ((save.nextSibling || {}).textContent || '').trim().length > 0, ((save.nextSibling || {}).textContent || '').trim() || 'no note');
  }

  // The validation-chains column, which only appears once the repository tables have landed.
  const headings = [...p.$('#card-drugs').querySelectorAll('thead th')].map((th) => th.textContent.trim());
  const chainColumn = headings.findIndex((h) => /Validation chains/.test(h));
  check('the card carries a validation-chains column', chainColumn > 0, headings.join(' | '));
  const chainRows = ((w.pgRepoRows || {}).chains || []).filter((r) => r.perturbation_type === 'drug');
  const chainsByName = new Map();
  chainRows.forEach((r) => { const n = String(r.perturbation).trim().toLowerCase(); chainsByName.set(n, (chainsByName.get(n) || 0) + 1); });
  const allRows = [...p.$('#card-drugs').querySelectorAll('tbody tr')].map((tr) => [...tr.querySelectorAll('td')].map((td) => td.textContent.trim()));
  const shown = allRows.filter((r) => chainColumn > 0 && r[chainColumn] !== '');
  const wrongCounts = shown.filter((r) => +String(r[chainColumn]).replace(/,/g, '') !== (chainsByName.get(r[0].toLowerCase()) || 0));
  check('every chain count matches the chains table', shown.length > 0 && wrongCounts.length === 0, shown.length + ' drugs carry a chain, ' + wrongCounts.length + ' wrong');
  check('a drug with no chain leaves the cell empty', allRows.some((r) => chainColumn > 0 && r[chainColumn] === ''), allRows.filter((r) => chainColumn > 0 && r[chainColumn] === '').length + ' empty cells');

  // With the drug-target file gone the card says so rather than standing empty.
  const q = await load({ failed: ['drug_targets'] });
  await q.tick(1700);
  check('a missing drug-target file is explained', /could not load/.test(q.text('#card-drugs') || ''), (q.text('#card-drugs') || '').replace(/\s+/g, ' ').slice(0, 120));

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0 && q.errors.length === 0 && q.stray.length === 0, p.errors.slice(0, 2).join(' | ') || q.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
