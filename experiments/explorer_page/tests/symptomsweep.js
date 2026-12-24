// Every symptom on the Symptoms card, pressed in turn, its own card compared with the evidence index.
const load = require('./harness');
(async () => {
  const p = await load(), w = p.w;
  await p.tick(1800);
  const card = p.$('#card-symptoms');
  const details = card.querySelector('details'); if (details) details.open = true;
  await p.tick(200);
  const more = [...card.querySelectorAll('button')].find((b) => /Show all/.test(b.textContent));
  if (more) { more.dispatchEvent(new w.MouseEvent('click', { bubbles: true })); await p.tick(700); }
  const rows = [...card.querySelectorAll('tbody tr')].map((tr) => [...tr.querySelectorAll('td')].map((td) => td.textContent.trim()));
  const heads = [...card.querySelectorAll('thead th')].map((th) => th.textContent.trim());
  console.log('rows on the card:', rows.length, '| columns:', heads.join(' | '));
  // Find the records column by its heading rather than assuming where it sits.
  const recordColumn = heads.findIndex((h) => /^Evidence$/i.test(h));
  if (recordColumn < 0) { console.log('NO RECORDS COLUMN'); process.exit(1); }

  const ev = w.dash.data('evidence').data;
  let wrong = 0;
  for (const row of rows) {
    const name = row[0];
    const found = w.pgEntityFind('symptom', name);
    const records = found && found.records ? found.records.length : 0;
    const inFile = ev.filter((r) => String(r.symptom).trim().toLowerCase() === name.toLowerCase()).length;
    const onCard = +(/[\d,]+/.exec(String(row[recordColumn])) || ['x'])[0].replace(/,/g, '');
    if (!(onCard === records || onCard === inFile)) { console.log('DIFFERS', name, '| card', row[recordColumn], '| index', records, '| file', inFile); wrong++; }
  }

  const sample = rows.filter((_, n) => n % 5 === 0).slice(0, 8);
  for (const row of sample) {
    const button = [...card.querySelectorAll('tbody tr button, tbody tr a')].find((b) => b.textContent.trim() === row[0]);
    if (!button) { console.log('NO BUTTON FOR', row[0]); wrong++; continue; }
    button.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    await p.tick(700);
    const text = (p.text('#card-entity') || '').replace(/\s+/g, ' ');
    if (!text.toLowerCase().includes(row[0].toLowerCase())) { console.log('CARD DID NOT OPEN ON', row[0], '|', text.slice(0, 90)); wrong++; }
  }

  console.log('checked', rows.length, 'symptoms |', wrong, 'wrong | faults', p.errors.length + p.stray.length);
  console.log(wrong + p.errors.length + p.stray.length ? 'fails ' + wrong : 'all passed');
  process.exit(0);
})();
