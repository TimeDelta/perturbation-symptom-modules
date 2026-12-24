// The population-split fields of amendment 37a, which no test had reached: the release the test bed is built
// from carries no split rows, so these rows are fixtures of this test, named after the columns the page reads.
const load = require('./harness');

const splitRow = (extra) => Object.assign({
  id: 'MAR00001',
  split_from: 'MAR00001',
  split_from_name: 'test reaction, split in two',
  population: 'carrier',
  pore_type: 'carrier, not a pore',
  catalysts: 'AAAA; BBBB',
  other_nodes: 'MAR00001_PORE',
  note: 'fixture row of the test bed, not release data',
  source: 'fixture, amendment item 37a (v)',
}, extra || {});

const table = (rows, columns) => { const out = rows.slice(); out.columns = columns; return out; };
const everyColumn = ['id', 'split_from', 'split_from_name', 'population', 'pore_type', 'catalysts', 'other_nodes', 'note', 'source'];

(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 200)); } else console.log('ok  ', what, '|', String(saw).slice(0, 120)); };

  // 1. A node the file splits: every split field should reach its card.
  const whole = await load({ data: { population_splits: table([splitRow()], everyColumn) } });
  await whole.tick(700);
  whole.w.pgSelectNode('MAR00001');
  await whole.tick(700);
  const card = whole.text('[data-draw="detail"]');
  check('the card says what the node was split from', /Split from \(amendment 37a\)/.test(card) && /this node keeps the reaction/.test(card), card.slice(card.search(/Split from/), card.search(/Split from/) + 130));
  check('the card names the population and its pore', /carrier: carrier, not a pore/.test(card), card.slice(card.search(/Pore type/), card.search(/Pore type/) + 70));
  check('the catalysts read as a list', /AAAA, BBBB/.test(card), card.slice(card.search(/Population catalysts/), card.search(/Population catalysts/) + 60));
  check('the other node of the split is named', /MAR00001_PORE/.test(card), card.slice(card.search(/Other node/), card.search(/Other node/) + 60));
  check('the note and the source are both there', /fixture row of the test bed/.test(card) && /amendment item 37a/.test(card), card.slice(card.search(/Split note/), card.search(/Split note/) + 120));
  check('nothing faulted while the split was drawn', whole.errors.length === 0, whole.errors.slice(0, 2).join(' | ') || 'no faults');

  // 2. A node the file does not split: none of those rows should appear.
  whole.w.pgSelectNode('MAR00002');
  await whole.tick(600);
  const plain = whole.text('[data-draw="detail"]');
  check('a node outside the split carries no split rows', !/Split from|Pore type|Split note/.test(plain), plain.slice(0, 80));

  // 3. A split file that has lost a column, as a renamed column in a later build would leave it.
  const short = everyColumn.filter((c) => c !== 'catalysts' && c !== 'other_nodes');
  const thinRow = splitRow(); delete thinRow.catalysts; delete thinRow.other_nodes;
  const thin = await load({ data: { population_splits: table([thinRow], short) } });
  await thin.tick(700);
  thin.w.pgSelectNode('MAR00001');
  await thin.tick(700);
  const thinCard = thin.text('[data-draw="detail"]');
  check('a split file missing a column does not throw', thin.errors.length === 0, thin.errors.slice(0, 2).join(' | ') || 'no faults');
  check('the fields it still has are shown', /Pore type/.test(thinCard) && /Split note/.test(thinCard), thinCard.slice(thinCard.search(/Pore type/), thinCard.search(/Pore type/) + 80));

  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
