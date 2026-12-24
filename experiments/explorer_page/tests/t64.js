// The four terms a reader meets on every evidence table: grade, weight, reports and reliability. The glossary says
// what each means and what it ranges over in the file the page serves, and the shared note points at it.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 260)); } else console.log('ok  ', what, '|', String(saw).slice(0, 140)); };
  const p = await load(), w = p.w;
  await p.tick(2000);

  const glossary = (p.text('[data-draw="evidence-glossary"]') || '').replace(/\s+/g, ' ');
  check('the glossary is on the evidence card', glossary.length > 200 && /What the columns of a record mean/.test(glossary), glossary.slice(0, 120));
  const explanations = [
    ['grade', 'The evidence grade of the pair'],
    ['weight', 'How much the record counts when the model is fitted'],
    ['reports', 'How many separate statements in the sources stand behind the pair'],
    ['reliability', 'The fitted probability that the claim holds'],
    ['class', 'Which kind of perturbation the record is about'],
    ['sign', 'Which way the perturbation moves the node'],
    ['diseases', 'The disease entries a gene record rests on'],
  ];
  // What the project's own decisions say about that column, so a reader does not over-trust it.
  const caveats = ['keep it as a diagnostic that sets no weight', 'weakly identified while no pair is covered by three sources'];
  for (const [term, opening] of explanations) {
    check('it explains ' + term, glossary.includes(opening), opening);
  }

  // The figures in the last column are the file's own, so they must match a count made here.
  const rows = w.dash.data('evidence').data;
  const text = (v) => String(v == null ? '' : v).trim();
  const grades = {};
  rows.forEach((r) => { const g = text(r.grade); grades[g] = (grades[g] || 0) + 1; });
  const asWritten = Object.entries(grades).sort((a, b) => b[1] - a[1]).map(([g, n]) => g + ' ' + n.toLocaleString('en-US')).join(', ');
  check('the grade counts are the file\u2019s own', glossary.includes(asWritten), asWritten);
  const reports = rows.map((r) => +text(r.reports)).filter(Number.isFinite);
  check('the report range is the file\u2019s own', glossary.includes(Math.min(...reports).toLocaleString('en-US') + ' to ' + Math.max(...reports).toLocaleString('en-US')), Math.min(...reports) + ' to ' + Math.max(...reports));
  const zero = rows.filter((r) => +text(r.weight) === 0);
  const zeroGrades = Array.from(new Set(zero.map((r) => text(r.grade))));
  check('it says what the zero weights are', zero.length === 0 || glossary.includes(zero.length.toLocaleString('en-US') + ' at 0'), zero.length + ' at 0, grades ' + zeroGrades.join('/'));
  check('and names their grade when they share one', zeroGrades.length !== 1 || glossary.includes('every one of them grade ' + zeroGrades[0]), zeroGrades.join('/'));
  for (const caveat of caveats) check('it carries the caveat: ' + caveat.slice(0, 28), glossary.includes(caveat), caveat);
  // The sign column: the glossary covers both the file's blank and what the tables show once the drug targets are
  // joined, since the node evidence card shows 0 there and never a blank.
  check('the sign row says the tables fill a drug record\u2019s sign', /the tables on this page fill it from that file/.test(glossary) && /show 0 where a drug has no direction/.test(glossary), (/Sign[^]{0,200}/.exec(glossary) || [''])[0].slice(0, 120));
  w.pgSelectNode('GENE:CACNA1A');
  await p.tick(1600);
  const evidenceCard = p.$('#card-node-evidence');
  const heads = [...evidenceCard.querySelectorAll('thead th')].map((th) => th.textContent.trim());
  const signAt = heads.findIndex((h) => /^Sign/.test(h));
  const signCells = [...evidenceCard.querySelectorAll('tbody tr')].map((tr) => (tr.querySelectorAll('td')[signAt] || {}).textContent || '');
  check('and the card really shows 0 rather than a blank', signCells.some((v) => v.trim() === '0') && !signCells.some((v) => v.trim() === ''), signCells.slice(0, 8).map((v) => v.trim() || '(blank)').join(', '));

  // A column empty on every row of one class says which class, rather than leaving a reader with a blank.
  const empty = rows.filter((r) => text(r.sign) === '');
  const classes = new Set(empty.map((r) => text(r.class)));
  check('an empty column names the class it is empty on', empty.length === 0 || classes.size !== 1 || glossary.includes('every one of the ' + Array.from(classes)[0] + ' records'), empty.length + ' empty, classes ' + Array.from(classes).join('/'));
  const diseaseRows = rows.filter((r) => text(r.diseases) !== '').length;
  check('the disease column count is the file\u2019s own', glossary.includes(diseaseRows.toLocaleString('en-US') + ' rows carry at least one'), diseaseRows + ' rows');
  const reliability = rows.map((r) => +text(r.reliability)).filter(Number.isFinite);
  check('it gives the reliability range', glossary.includes(String(+Math.min(...reliability).toFixed(4))), 'from ' + Math.min(...reliability));

  // A relation whose rows all carry one value is called out, because the column separates nothing there.
  const relieves = rows.filter((r) => text(r.relation) === 'relieves');
  const oneValue = ['grade', 'weight', 'reliability'].every((c) => new Set(relieves.map((r) => text(r[c]))).size === 1);
  check('a relation that carries one value is named', !oneValue || /relieves records carries grade .*so on those rows these three columns separate nothing/.test(glossary), oneValue ? 'relieves is flat, and the page says so' : 'relieves varies, nothing to say');
  // Rows and records are not the same number, and the page says both: one row per graph node a record acts on.
  const distinct = new Set(rows.map((r) => text(r.perturbation) + '|' + text(r.symptom) + '|' + text(r.relation))).size;
  check('the row count is the file\u2019s own', glossary.includes(rows.length.toLocaleString('en-US') + ' rows this page loads'), rows.length + ' rows');
  check('and it says how many records those rows are', glossary.includes(distinct.toLocaleString('en-US') + ' records'), distinct + ' records');
  check('which is the count the sources paragraph gives', (p.text('#dash-root') || '').includes(distinct.toLocaleString('en-US') + ' records'), distinct + ' records in the page text too');

  // The tables that use the four columns point at the glossary.
  w.pgSelectNode('GENE:DRD2');
  await p.tick(1300);
  let pointer = '';
  p.$('#dash-root').querySelectorAll('p').forEach((el) => { if (!pointer && /share is the node/.test(el.textContent)) pointer = el.textContent.replace(/\s+/g, ' '); });
  check('the record tables point at it', /Grade, weight, reports and reliability are explained under "Symptom evidence records"/.test(pointer), pointer.slice(-120));

  // The entity cards use the same four columns, so each of them says where the terms are explained, once.
  for (const [kind, name] of [['symptom', 'parkinsonism'], ['drug', 'aripiprazole']]) {
    w.pgSelectEntity(kind, name);
    await p.tick(1500);
    const card = (p.text('#card-entity') || '').replace(/\s+/g, ' ');
    const times = (card.match(/explained under "Symptom evidence records"/g) || []).length;
    check('the ' + kind + ' card points at the glossary once', times === 1, times + ' times');
  }

  // With the evidence file gone the card says so rather than standing empty.
  const q = await load({ failed: ['evidence'] });
  await q.tick(1800);
  check('a missing evidence file is explained', /could not load/.test(q.text('[data-draw="evidence-glossary"]') || ''), (q.text('[data-draw="evidence-glossary"]') || '').slice(0, 110));

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0 && q.errors.length === 0 && q.stray.length === 0, p.errors.slice(0, 2).join(' | ') || q.errors.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
