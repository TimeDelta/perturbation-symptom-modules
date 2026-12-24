// The cards' tables sort by any heading, as the cards say they do, and sorting lives alongside the fold and the
// filter rather than fighting them. Before this the headings were plain text while the captions promised sorting.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 260)); } else console.log('ok  ', what, '|', String(saw).slice(0, 150)); };
  const p = await load(), w = p.w;
  await p.tick(2200);

  const card = p.$('#card-drugs');
  card.querySelector('details').open = true;
  await p.tick(400);
  const headings = [...card.querySelectorAll('thead th')];
  check('every heading of the drugs card sorts', headings.length > 3 && headings.every((th) => th.querySelector('button')), headings.map((th) => th.textContent.trim()).join(' | '));

  const body = card.querySelector('tbody');
  const visible = () => [...body.children].filter((tr) => !tr.hidden);
  const column = (at) => visible().map((tr) => +String(tr.querySelectorAll('td')[at].textContent).replace(/,/g, ''));
  const press = async (at) => { headings[at].querySelector('button').dispatchEvent(new w.MouseEvent('click', { bubbles: true })); await p.tick(600); };

  await press(2);
  let values = column(2);
  check('one press sorts by that column, largest first', values.length > 3 && values.every((v, i, a) => i === 0 || a[i - 1] >= v), values.slice(0, 6).join(', '));
  check('and the heading says so', headings[2].getAttribute('aria-sort') === 'descending', headings[2].getAttribute('aria-sort'));
  await press(2);
  values = column(2);
  check('a second press turns it round', values.every((v, i, a) => i === 0 || a[i - 1] <= v), values.slice(0, 6).join(', '));
  check('and only that heading is marked', headings.filter((th) => th.getAttribute('aria-sort') !== 'none').length === 1, headings.map((th) => th.getAttribute('aria-sort')).join(','));

  // The fold: sorting with every row shown keeps every row shown.
  const more = [...card.querySelectorAll('button')].find((b) => /Show all/.test(b.textContent));
  const before = visible().length;
  more.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
  await p.tick(700);
  const opened = visible().length;
  await press(3);
  check('sorting keeps every row that was shown', visible().length === opened && opened > before, before + ' then ' + opened + ' then ' + visible().length);

  // The filter: sorting leaves it in force.
  const filter = card.querySelector('input[type=search]');
  filter.value = 'quetiapine';
  filter.dispatchEvent(new w.Event('input', { bubbles: true }));
  await p.tick(500);
  const filtered = visible().length;
  await press(2);
  check('sorting leaves the filter in force', visible().length === filtered && filtered < opened, filtered + ' rows, still ' + visible().length);
  filter.value = '';
  filter.dispatchEvent(new w.Event('input', { bubbles: true }));
  await p.tick(500);
  check('clearing the filter brings the rows back', visible().length === opened, visible().length + ' of ' + opened);

  // A text column sorts by name, not by chance.
  await press(0);
  const names = visible().map((tr) => tr.querySelectorAll('td')[0].textContent.trim().toLowerCase());
  check('a name column sorts by name', names.every((v, i, a) => i === 0 || a[i - 1] >= v) || names.every((v, i, a) => i === 0 || a[i - 1] <= v), names.slice(0, 4).join(', '));

  // An entity card's table sorts the same way.
  w.pgSelectEntity('symptom', 'parkinsonism');
  await p.tick(1700);
  const entity = p.$('#card-entity').querySelector('table');
  const entityHeads = [...entity.querySelectorAll('thead th')];
  check('the symptom card sorts too', entityHeads.every((th) => th.querySelector('button')), entityHeads.map((th) => th.textContent.trim()).join(' | '));
  const reports = entityHeads.findIndex((th) => /Reports/.test(th.textContent));
  entityHeads[reports].querySelector('button').dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
  await p.tick(600);
  const entityValues = [...entity.querySelectorAll('tbody tr')].filter((tr) => !tr.hidden).map((tr) => +tr.querySelectorAll('td')[reports].textContent.trim());
  check('and sorts its reports numerically', entityValues.every((v, i, a) => i === 0 || a[i - 1] >= v), entityValues.slice(0, 6).join(', '));

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
