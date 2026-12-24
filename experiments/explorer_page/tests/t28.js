// The claims under "What the page cannot tell you", as the page behaves: a brand name, the learned parameters,
// and whether an evidence record carries a source. The data behind them is left exactly as it stands.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 200)); } else console.log('ok  ', what, '|', String(saw).slice(0, 120)); };

  const p = await load(), w = p.w;
  await p.tick(800);
  const search = p.$('#pg-search') || p.$$('input[type="text"]')[0];
  const type = async (q) => { search.value = q; search.dispatchEvent(new w.Event('input', { bubbles: true })); await p.tick(500); return p.text('[data-draw="match-count"]'); };

  // 1. A brand name finds nothing, and the page says why rather than going quiet.
  for (const brand of ['Prozac', 'Seroquel']) {
    const line = await type(brand);
    check(brand + ' finds no drug', /No drug, symptom or node matches/.test(line), line.slice(0, 110));
    check('and the line says drugs go by their generic names', /generic name/.test(line), line.slice(0, 110));
  }
  // The generic name of the first of those does find the drug, so the claim is about brand names and not about search.
  const generic = await type('fluoxetine');
  check('its generic name finds the drug', !/No drug, symptom or node matches/.test(generic) && /drug/i.test(generic), generic.slice(0, 110));

  // 2. Every learned parameter reads "not trained yet".
  const learned = p.text('#card-learned') || p.text('[data-draw="learned-params"]');
  check('the learned parameters say no trained run has saved values', /not trained yet/.test(learned), learned.slice(0, 120));
  const valueCells = (learned.match(/not trained yet/g) || []).length;
  check('no parameter carries a number instead', valueCells > 3 && !/\b0\.\d{3}\b/.test(learned), valueCells + ' rows read not trained yet');

  // 3. An evidence record names its perturbation, its symptom and its grade, and no source.
  const rows = w.dash.data('evidence');
  check('the evidence file loaded', rows.status === 'ok' && rows.data.length > 0, rows.status + ', ' + (rows.data || []).length + ' rows');
  const columns = Object.keys(rows.data[0]);
  check('a record carries no source column', !columns.some((c) => /source|pmid|reference|citation|doi/i.test(c)), columns.join(' '));
  check('and it does carry what the cards show', ['perturbation', 'symptom', 'grade', 'weight', 'reports'].every((c) => columns.includes(c)), columns.join(' '));

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
