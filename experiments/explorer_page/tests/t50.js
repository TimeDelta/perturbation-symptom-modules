// A chart row's breakdown, against the row itself: clicking a relation opens its edges by source and by the node
// types they join, and those sub-counts have to add up to the row.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 220)); } else console.log('ok  ', what, '|', String(saw).slice(0, 140)); };
  const numbers = (text) => (String(text).match(/[\d][\d,]*/g) || []).map((n) => +n.replace(/,/g, ''));

  const p = await load({ width: 1200 }), w = p.w;
  await p.tick(1300);

  // The relation chart's largest row.
  const counts = w.dash.data('relation_counts').data || [];
  const largest = counts.slice().sort((a, b) => b.count - a.count)[0];
  check('the relation chart has a largest row', !!largest && largest.count > 1000, largest && largest.relation + ' ' + largest.count);

  const rows = p.$$('#card-relations svg > g[role="button"]');
  const row = rows.find((g) => (g.textContent || '').indexOf(largest.relation) === 0) || rows[0];
  row.dispatchEvent(new w.KeyboardEvent('keydown', { key: 'Enter', bubbles: true }));
  await p.tick(800);
  const title = p.text('[data-draw="breakdown-title"]');
  check('its breakdown opens with that row named', title.length > 2, title.slice(0, 90));
  const body = p.text('[data-draw="breakdown"]');
  check('and holds a table', body.length > 40, body.slice(0, 120));

  // The breakdown's own rows, read from the table, must add up to the chart row.
  const cells = p.$$('[data-draw="breakdown"] tbody tr').map((tr) => [...tr.querySelectorAll('td')].map((td) => td.textContent.trim()));
  // The count is the first cell that is a plain number, so a percentage or a name is passed over.
  const plainNumber = (cell) => { const bare = cell.split(',').join(''); return bare.length > 0 && bare === String(+bare) ? +bare : NaN; };
  const tableNumbers = cells.map((row) => { for (const cell of row) { const n = plainNumber(cell); if (Number.isFinite(n)) return n; } return NaN; }).filter((n) => Number.isFinite(n));
  check('the breakdown lists its parts', tableNumbers.length > 1, tableNumbers.slice(0, 6).join(', '));
  const rowCount = +String(largest.count);
  // The breakdown holds a table per question it answers (by evidence source, and by the node types the edges join),
  // and each one should account for the whole row on its own.
  const tables = p.$$('[data-draw="breakdown"] table').map((table) => [...table.querySelectorAll('tbody tr')]
    .map((tr) => { for (const td of tr.querySelectorAll('td')) { const n = plainNumber(td.textContent.trim()); if (Number.isFinite(n)) return n; } return NaN; })
    .filter((n) => Number.isFinite(n)));
  check('the breakdown answers more than one question about the row', tables.length >= 2, tables.length + ' tables, of ' + tables.map((t) => t.length).join(' and ') + ' rows');
  const sums = tables.map((rows) => rows.reduce((s, n) => s + n, 0));
  const short = sums.filter((s) => s !== rowCount);
  check('and each table accounts for the whole row', short.length === 0 || /more|other|first/i.test(body), sums.join(' and ') + ' against ' + rowCount);

  // Escape closes it again.
  w.document.dispatchEvent(new w.KeyboardEvent('keydown', { key: 'Escape', bubbles: true }));
  await p.tick(400);
  check('Escape closes the breakdown', p.text('[data-draw="breakdown-title"]').length < 3 || p.$$('#pg-breakdown').every((el) => el.hidden), 'closed');

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  // Every row of the chart, not only the largest: each breakdown must account for its own row, twice over, once by
  // evidence source and once by the node types the edges join.
  const chartRows = () => [...p.$('[data-draw="relation-chart"]').querySelectorAll('[role="button"]')];
  const unaccounted = [];
  const howManyRows = chartRows().length;
  for (let n = 0; n < howManyRows; n++) {
    const row = chartRows()[n];
    if (!row) continue;
    const text = (row.textContent || '').trim();
    const count = +(text.match(/[0-9][0-9,]*$/) || ['0'])[0].split(',').join('');
    const label = text.replace(/[0-9][0-9,]*$/, '').trim().slice(0, 28);
    row.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    await p.tick(420);
    const tables = p.$$('[data-draw="breakdown"] table');
    const sums = tables.map((table) => [...table.querySelectorAll('tbody tr')].map((tr) => { for (const td of tr.querySelectorAll('td')) { const v = td.textContent.trim().split(',').join(''); if (v.length && v === String(+v)) return +v; } return 0; }).reduce((a, b) => a + b, 0));
    if (!(tables.length >= 1 && sums.every((s) => s === count))) unaccounted.push(label + ' (' + count + '): tables ' + tables.length + ', sums ' + sums.join('/'));
  }
  check('every relation row accounts for itself', unaccounted.length === 0, unaccounted.slice(0, 4).join(' | ') || howManyRows + ' rows, each one accounted for in each of its tables');

  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
