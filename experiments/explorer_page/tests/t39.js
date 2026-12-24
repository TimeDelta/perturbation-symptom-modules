// Saving the neighbour table: the button sits under the table, the file carries every row the filter and the sort
// leave (the table itself shows the first 300), and the columns name what a reader would want to keep.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 220)); } else console.log('ok  ', what, '|', String(saw).slice(0, 130)); };

  const p = await load(), w = p.w;
  await p.tick(900);
  const saveButton = () => p.$$('[data-draw="neighbour-save"] button')[0];
  check('with no node picked there is nothing to save', !saveButton(), p.text('[data-draw="neighbour-save"]') || 'empty');

  w.pgSelectNode('GENE:DRD2');
  await p.tick(800);
  check('picking a node offers the save', !!saveButton() && /Save these rows as a CSV file/.test(saveButton().textContent), saveButton() && saveButton().textContent);

  let asked = null;
  w.pgSaveCsv = (name, columns, rows, say) => { asked = { name, columns, rows }; if (say) say(`Saved ${rows.length} rows.`); };
  saveButton().click();
  await p.tick(200);
  check('it saves under the node\u2019s own name', asked && asked.name === 'GENE-DRD2-neighbours.csv', asked && asked.name);
  check('with a column for each thing the table shows', asked && asked.columns.join(',') === 'Name,Id,Type,Compartment,Relation,Source as written,Degree', asked && asked.columns.join(', '));
  check('the direction reads in words rather than an arrow', asked && asked.rows.every((r) => /^(from|into) the picked node, /.test(r[4])), asked && asked.rows[0] && asked.rows[0][4]);
  check('and the note says how many rows went', / Saved \d+ rows\./.test(p.text('[data-draw="neighbour-save"]')), p.text('[data-draw="neighbour-save"]').slice(-30));
  const tableRows = p.$$('[data-draw="neighbour-rows"] tr').filter((tr) => tr.getAttribute('data-key') !== 'pg-table-note').length;
  check('the file matches the table on a short list', asked && asked.rows.length === tableRows, asked && asked.rows.length + ' rows saved, ' + tableRows + ' drawn');

  // A hub, where the table shows the first 300 and the file should carry the rest.
  w.pgState.hops = 1; w.pgState.max = 3000; w.pgState.unlimited = true; w.pgState.drawApproved = null;
  w.pgSelectNode('MAM02039c');
  if (w.pgRedraw) w.pgRedraw();
  await p.tick(2000);
  if (w.pgState.drawApproved === null) { w.pgState.drawApproved = w.pgGroupingKey(w.pgState); if (w.pgRedraw) w.pgRedraw(); await p.tick(2500); }
  const hubShown = p.$$('[data-draw="neighbour-rows"] tr').filter((tr) => tr.getAttribute('data-key') !== 'pg-table-note' && !tr.classList.contains('pg-edge-row')).length;
  asked = null;
  if (saveButton()) { saveButton().click(); await p.tick(300); }
  check('a hub\u2019s table shows no more than 300 rows', hubShown <= 300, hubShown + ' rows drawn');
  check('while the file carries every row', asked && asked.rows.length > hubShown, asked ? asked.rows.length + ' rows saved against ' + hubShown + ' drawn' : 'nothing saved');

  // The filter narrows the file as well as the table.
  const filter = p.$('#pg-neighbour-filter');
  filter.value = 'Human-GEM';
  filter.dispatchEvent(new w.Event('input', { bubbles: true }));
  await p.tick(700);
  const before = asked ? asked.rows.length : 0;
  asked = null;
  if (saveButton()) { saveButton().click(); await p.tick(300); }
  check('the filter narrows the file too', asked && asked.rows.length < before && asked.rows.every((r) => /Human-GEM/i.test(r[5])), asked ? asked.rows.length + ' of ' + before + ' rows, all from Human-GEM' : 'nothing saved');

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
