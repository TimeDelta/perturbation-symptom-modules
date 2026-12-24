// The population splits of amendment 37a: a reaction split into populations shows where it came from, its pore, its
// catalysts and its sibling, and the sibling is now a node to press rather than a bare id. Until the split file was
// filled in here no test reached this card at all.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 260)); } else console.log('ok  ', what, '|', String(saw).slice(0, 150)); };
  const p = await load(), w = p.w;
  await p.tick(2200);
  const idx = w.pgIndex();
  const splits = w.dash.data('population_splits');
  check('the split file is there to read', splits.status === 'ok' && splits.data.length > 0, splits.status + ', ' + (splits.data || []).length + ' rows');

  const fieldsOf = () => {
    const card = p.$('#card-selected');
    const dts = [...card.querySelectorAll('dt')], dds = [...card.querySelectorAll('dd')];
    const out = new Map();
    dts.forEach((dt, at) => out.set(dt.textContent.trim(), dds[at]));
    return out;
  };

  for (const row of splits.data) {
    const id = String(row.id).trim();
    if (idx.byId.get(id) === undefined) { check('every split row names a node', false, id + ' is not a node'); continue; }
    w.pgSelectNode(id);
    await p.tick(1200);
    const fields = fieldsOf();
    const names = [...fields.keys()].join(' | ');
    check(id + ' shows where it was split from', fields.has('Split from (amendment 37a)') && fields.get('Split from (amendment 37a)').textContent.includes(String(row.split_from).trim()), names.slice(0, 90));
    check(id + ' shows its pore and catalysts', fields.has('Pore type') && fields.has('Population catalysts') && fields.get('Population catalysts').textContent.trim() !== '', (fields.get('Pore type') || {}).textContent);
    check(id + ' shows its source', fields.has('Split source') && /amendment item 37a/.test(fields.get('Split source').textContent), (fields.get('Split source') || {}).textContent.slice(0, 60));

    // The sibling: a button where it is a node of this graph, the bare id where it is not.
    const siblings = String(row.other_nodes || '').split(/;\s*/).map((v) => v.trim()).filter(Boolean);
    const field = fields.get('Other node of the split');
    if (siblings.length && field) {
      const asNodes = siblings.filter((other) => idx.byId.get(other) !== undefined);
      check(id + ' offers its sibling to press', field.querySelectorAll('button').length === asNodes.length, asNodes.length + ' of ' + siblings.length + ' are nodes, ' + field.querySelectorAll('button').length + ' buttons');
      if (asNodes.length) {
        const name = idx.nodes[idx.byId.get(asNodes[0])].name;
        check(id + ' names the sibling rather than its id', field.textContent.includes(name), field.textContent.trim().slice(0, 70));
      }
    }
  }

  // Pressing a sibling picks it.
  const first = splits.data.find((r) => String(r.other_nodes || '').trim() && idx.byId.get(String(r.id).trim()) !== undefined);
  w.pgSelectNode(String(first.id).trim());
  await p.tick(1200);
  const button = fieldsOf().get('Other node of the split').querySelector('button');
  button.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
  await p.tick(1400);
  check('pressing the sibling picks it', w.pgState.seedId === String(first.other_nodes).split(/;\s*/)[0].trim(), w.pgState.seedId);

  // A node with no split keeps the card free of split fields.
  w.pgSelectNode('GENE:DRD2');
  await p.tick(1300);
  check('a node with no split shows no split fields', ![...fieldsOf().keys()].some((k) => /^Split |^Pore type|^Population catalysts|^Other node/.test(k)), [...fieldsOf().keys()].slice(0, 6).join(' | '));

  // With the split file gone the rest of the card still stands.
  const q = await load({ failed: ['population_splits'] });
  await q.tick(2000);
  q.w.pgSelectNode('MAR_SODIUM_LEAK');
  await q.tick(1400);
  const text = (q.text('#card-selected') || '').replace(/\s+/g, ' ');
  check('a failed split file leaves the node card standing', /sodium leak into the cytosol/.test(text) && !/Pore type/.test(text), text.slice(0, 90));

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0 && q.errors.length === 0 && q.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || q.errors.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
