// A search that finds nothing: the page offers the closest names, and a phrase that is nothing's name offers the
// closest name for its longest word rather than leaving the reader with an empty list.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 240)); } else console.log('ok  ', what, '|', String(saw).slice(0, 150)); };

  const p = await load(), w = p.w;
  await p.tick(1400);
  const box = p.$('#pg-search');
  const search = async (query) => { box.value = query; box.dispatchEvent(new w.Event('input', { bubbles: true })); await p.tick(600); return { line: p.text('[data-draw="match-count"]') || '', rows: p.$$('[data-draw="matches"] button').map((b) => b.textContent.trim()) }; };

  const typo = await search('halperidol');
  check('a misspelt drug offers the drug', typo.rows.some((r) => /^haloperidol/.test(r)), typo.rows.slice(0, 3).join(' / '));
  check('and the line says they are the closest names', /closest names/.test(typo.line), typo.line.slice(0, 130));

  const phrase = await search('serotonin reuptake');
  check('a phrase that is nothing\'s name offers its longest word', phrase.rows.some((r) => /^serotonin/.test(r)), phrase.rows.slice(0, 3).join(' / ') || '(no rows)');
  const another = await search('dopamine receptor blockade');
  check('and so does a longer phrase', another.rows.some((r) => /^dopamine/.test(r)), another.rows.slice(0, 3).join(' / ') || '(no rows)');

  const nothing = await search('no such thing here');
  check('a phrase close to nothing offers nothing', nothing.rows.length === 0 && !/closest names/.test(nothing.line), nothing.line.slice(0, 130));

  const real = await search('haloperidol');
  check('a name that exists still matches outright', real.rows.some((r) => /^haloperidol/.test(r)) && !/closest names/.test(real.line), real.line.slice(0, 90) + ' | ' + real.rows[0]);

  // A reader with an HPO id in hand, as the crosswalk writes it.
  const hpo = await search('HP:0100785');
  check('an HPO id finds its symptom', hpo.rows.some((r) => /^insomnia/.test(r)), hpo.rows[0] || '(no rows)');
  check('and the row says how it matched', /its HPO id HP:0100785/.test(hpo.rows[0] || ''), hpo.rows[0] || '(no rows)');
  const lower = await search('hp:0000716');
  check('the case of the id does not matter', lower.rows.some((r) => /^depressed mood/.test(r)), lower.rows[0] || '(no rows)');
  const unknown = await search('HP:9999999');
  check('an id in no crosswalk row finds nothing', unknown.rows.length === 0, unknown.line.slice(0, 110));

  // The questionnaire item and the RDoC domain are on the symptoms card, so a reader may search those too.
  const phq = await search('PHQ-9');
  check('a questionnaire name finds the symptoms carrying it', phq.rows.length >= 3 && phq.rows.every((r) => /questionnaire item/.test(r)), phq.rows.slice(0, 2).join(' / ') || '(no rows)');
  const domain = await search('negative valence');
  check('an RDoC domain finds the symptoms in it', domain.rows.length >= 3 && domain.rows.every((r) => /RDoC domain/.test(r)), domain.rows.slice(0, 2).join(' / ') || '(no rows)');
  const written = await search('negative_valence');
  check('and the domain is found as the file writes it too', written.rows.length === domain.rows.length, written.rows.length + ' rows against ' + domain.rows.length);
  const own = await search('insomnia');
  check('a symptom found by its own name says nothing of items or domains', /^insomnia/.test(own.rows[0] || '') && !/questionnaire item|RDoC domain/.test(own.rows[0] || ''), own.rows[0] || '(no rows)');

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
