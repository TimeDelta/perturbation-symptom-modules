// The four cards drawn from the repository's curated tables, against what the page says each holds: validation
// chains, corrected edge signs, the symptom crosswalk and the curated drug targets.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 220)); } else console.log('ok  ', what, '|', String(saw).slice(0, 130)); };

  const p = await load(), w = p.w;
  await p.tick(1000);
  const rows = (name) => p.$$(`[data-draw="${name}"] tbody tr`).length;

  // The folds' own counts, which the page states in their summaries.
  p.$$('details').forEach((d) => { d.open = true; });
  await p.tick(700);
  check('the chains fold holds the 60 chains it names', rows('all-chains') === 60, rows('all-chains') + ' rows against "All 60 chains"');
  check('the corrected signs fold holds the 33 it names', rows('all-signs') === 33, rows('all-signs') + ' rows against "All 33 corrected edges"');
  check('the symptom table holds the 24 constructs it names', rows('symptom-view') === 24, rows('symptom-view') + ' rows against "The 24 target symptoms"');

  // A node on a chain: the card names the chain, its tier and the quoted source.
  w.pgSelectNode('GENE:DRD2');
  await p.tick(800);
  const chains = p.text('[data-draw="node-chains"]');
  check('a node on a chain lists it', /haloperidol/.test(chains) && /parkinsonism/.test(chains), chains.slice(0, 140));
  const tierCells = p.$$('[data-draw="node-chains"] tbody td').map((td) => td.textContent.trim()).filter((v) => /^[A-D]$/.test(v));
  check('with its tier and the quote behind it', tierCells.length > 0 && /occupancy above 80%/.test(chains), 'tiers ' + tierCells.slice(0, 4).join(',') + ' | quote found');

  // The drug targets card, for the same node.
  const drugs = p.text('[data-draw="node-drugs"]');
  check('the curated drug rows reach the same node', /Curated drug targets/.test(drugs) && /DRD2/.test(drugs) && /antagonist/.test(drugs), drugs.slice(0, 130));

  // Corrected signs: a node that carries one.
  const signTable = p.text('[data-draw="all-signs"]');
  const firstSign = /ARRB1/.test(signTable);
  check('the corrected-sign table names the pair and the reason', firstSign && /uncouples it from its G protein/.test(signTable), signTable.slice(signTable.search(/ARRB1/), signTable.search(/ARRB1/) + 120));

  // "Validation chain targets" in the subsystem list draws every target in the graph.
  const select = p.$('#pg-subsystem');
  const option = [...select.options].find((o) => /Validation chain targets/i.test(o.textContent));
  check('the subsystem list offers the chain targets', !!option, option ? option.textContent : 'not offered');
  if (option) {
    select.value = option.value;
    select.dispatchEvent(new w.Event('change', { bubbles: true }));
    await p.tick(1000);
    const status = p.text('[data-draw="graph-status"]');
    check('picking it draws those targets', /target|chain/i.test(status) && /\d/.test(status), status.slice(0, 120));
  }

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
