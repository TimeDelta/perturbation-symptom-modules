// Every drug named in the Study drugs card, pressed in turn, its own card read back and compared with the row.
const load = require('./harness');
(async () => {
  const p = await load(), w = p.w;
  await p.tick(1800);
  const card = p.$('#card-drugs');
  card.querySelector('details').open = true;
  await p.tick(200);
  const more = [...card.querySelectorAll('button')].find((b) => /Show all/.test(b.textContent));
  if (more) { more.dispatchEvent(new w.MouseEvent('click', { bubbles: true })); await p.tick(700); }
  const rows = [...card.querySelectorAll('tbody tr')].map((tr) => [...tr.querySelectorAll('td')].map((td) => td.textContent.trim()));
  console.log('rows on the card:', rows.length);

  const targets = w.dash.data('drug_targets').data;
  const byDrug = new Map();
  targets.forEach((t) => { const d = String(t.drug).trim(); if (!byDrug.has(d)) byDrug.set(d, new Set()); byDrug.get(d).add(String(t.i)); });

  let mismatched = 0, missingCard = 0, checked = 0;
  for (const row of rows) {
    const name = row[0];
    const fileNodes = byDrug.has(name) ? byDrug.get(name).size : null;
    if (fileNodes === null) { console.log('NOT IN THE FILE', name); mismatched++; continue; }
    if (+String(row[1]).replace(/,/g, '') !== fileNodes) { console.log('NODES DIFFER', name, row[1], 'card vs', fileNodes, 'file'); mismatched++; }
    const found = w.pgEntityFind('drug', name);
    const records = found && found.records ? found.records.length : 0;
    if (+String(row[2]).replace(/,/g, '') !== records) { console.log('RECORDS DIFFER', name, row[2], 'card vs', records, 'index'); mismatched++; }
    checked++;
  }

  // A sample of ten pressed through to their own card, to see the card really opens on the right drug.
  const sample = rows.filter((_, n) => n % 26 === 0).slice(0, 10);
  for (const row of sample) {
    const button = [...card.querySelectorAll('tbody tr button, tbody tr a')].find((b) => b.textContent.trim() === row[0]);
    if (!button) { console.log('NO BUTTON FOR', row[0]); missingCard++; continue; }
    button.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    await p.tick(700);
    const text = (p.text('#card-entity') || '').replace(/\s+/g, ' ');
    if (!text.includes(row[0])) { console.log('CARD DID NOT OPEN ON', row[0], '|', text.slice(0, 90)); missingCard++; }
  }

  console.log('checked', checked, 'drugs |', mismatched, 'mismatched |', missingCard, 'cards wrong | faults', p.errors.length + p.stray.length);
  console.log(mismatched + missingCard + p.errors.length + p.stray.length ? 'fails ' + (mismatched + missingCard) + ' ' + p.errors.slice(0, 2) : 'all passed');
  process.exit(0);
})();
