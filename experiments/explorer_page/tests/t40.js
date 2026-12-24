// Every example the page offers a reader, tried: the four in the search box's placeholder, the three in the path
// box's, and the three in the neighbour filter's. An example that finds nothing teaches a reader the wrong thing.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 200)); } else console.log('ok  ', what, '|', String(saw).slice(0, 120)); };

  const p = await load(), w = p.w;
  await p.tick(900);
  const search = p.$('#pg-search') || p.$$('input[type="search"], input[type="text"]')[0];

  // 1. The search box's own examples.
  const examples = (search.getAttribute('placeholder') || '').split(/,\s*/).filter(Boolean);
  check('the search box offers examples', examples.length >= 3, examples.join(' / '));
  for (const example of examples) {
    search.value = example;
    search.dispatchEvent(new w.Event('input', { bubbles: true }));
    await p.tick(500);
    const line = p.text('[data-draw="match-count"]');
    check(`"${example}" finds something`, !/No drug, symptom or node matches/.test(line) && line.trim().length > 0, line.slice(0, 110));
  }
  search.value = '';
  search.dispatchEvent(new w.Event('input', { bubbles: true }));
  await p.tick(400);

  // 2. The path box's examples, each of which has to name a node the page can reach.
  const pathBox = p.$('#pg-path-search');
  const pathExamples = pathBox ? (pathBox.getAttribute('placeholder') || '').replace(/^another node:\s*/, '').split(/,\s*/).filter(Boolean) : [];
  check('the path box offers examples', pathExamples.length >= 2, pathExamples.join(' / '));
  const idx = w.pgIndex();
  for (const example of pathExamples) {
    const found = w.pgFindMatches(idx, example, 5);
    check(`the path example "${example}" names a node`, found.total > 0 && found.hits.length > 0, found.total + ' matches, first ' + (found.hits[0] ? idx.nodes[found.hits[0].i !== undefined ? found.hits[0].i : found.hits[0]].name : 'none'));
  }

  // 3. The neighbour filter's examples, against a node whose rows they should match.
  w.pgSelectNode('GENE:DRD2');
  await p.tick(800);
  const filter = p.$('#pg-neighbour-filter');
  const filterExamples = (filter.getAttribute('placeholder') || '').split(/,\s*/).filter(Boolean);
  check('the filter offers examples', filterExamples.length >= 2, filterExamples.join(' / '));
  let matchedSomewhere = 0;
  for (const example of filterExamples) {
    filter.value = example;
    filter.dispatchEvent(new w.Event('input', { bubbles: true }));
    await p.tick(500);
    const rows = p.$$('[data-draw="neighbour-rows"] tr').filter((tr) => tr.getAttribute('data-key') !== 'pg-table-note').length;
    if (rows > 0) matchedSomewhere++;
    console.log('     filter', JSON.stringify(example), '→', rows, 'rows');
  }
  check('each filter example is the kind of word the table holds', matchedSomewhere > 0, matchedSomewhere + ' of ' + filterExamples.length + ' match on this node');

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
