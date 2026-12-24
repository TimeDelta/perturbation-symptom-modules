// The edge-prior tiers chart, which until now ran on a stub in the test bed: the real file has ten tiers over
// four families, each with a prior probability, a unit strength and a note that carries the reason.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 200)); } else console.log('ok  ', what, '|', String(saw).slice(0, 120)); };

  const p = await load();
  await p.tick(900);
  const el = p.$('[data-draw="edge-priors"]');
  const rows = el.querySelectorAll('g.pg-row');
  check('every tier is drawn', rows.length === 10, rows.length + ' rows');
  const text = p.text('[data-draw="edge-priors"]');
  check('the two series are named', /prior probability p/.test(text) && /unit strength w/.test(text), text.slice(0, 60));
  for (const family of ['signalling', 'transcription', 'enzyme regulation', 'curated']) {
    check('the ' + family + ' family is there', text.indexOf(family) >= 0, family);
  }
  const labels = [...el.querySelectorAll('g.pg-row text')].map((n) => n.textContent).filter((s) => /·|signalling|transcription|curated|enzyme/.test(s));
  check('no row label keeps an underscore', labels.length > 0 && labels.every((s) => s.indexOf('_') < 0), labels.slice(0, 3).join(' | '));

  // The pointer's note is cut at 160 characters, so the whole note has to be readable somewhere.
  const panel = el.querySelector('details');
  check('the notes are there in full under the chart', !!panel && panel.querySelectorAll('p').length === 10, panel ? panel.querySelector('summary').textContent : 'no panel');
  const longest = Math.max(...[...(panel ? panel.querySelectorAll('p') : [])].map((n) => n.textContent.length));
  check('and none of them is cut', longest > 300 && !/…/.test(panel.textContent), longest + ' characters in the longest');
  const titles = [...el.querySelectorAll('g.pg-row title')].map((t) => t.textContent);
  check('each row carries its own note as a title', titles.length === 10 && titles.every((t) => /p = /.test(t)), titles[0] ? titles[0].slice(0, 80) : 'none');

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
