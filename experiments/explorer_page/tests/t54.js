// Every card about the picked node, swept together. The page carries ten of them below the drawing, and a critique
// that reads only the first card can call something missing that is one link further down (which is what happened in
// cycle 142). This checks that each one fills in for a rich gene, a bare metabolite and a reaction, says something
// about the node rather than only its own heading, and leaves no raw value on the screen.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 240)); } else console.log('ok  ', what, '|', String(saw).slice(0, 150)); };

  const cards = ['card-node-cells', 'card-node-evidence', 'card-node-constants', 'card-node-features', 'card-node-descriptors', 'card-node-drugs', 'card-node-chains', 'card-node-signs', 'card-neighbours'];
  const p = await load(), w = p.w;
  await p.tick(1300);
  const idx = w.pgIndex(), evidence = w.pgEvidenceIndex();

  // The jump list under the Selected node card should name each of those cards, since that is how a reader finds them.
  const jumpTargets = p.$$('#pg-node-jump a').map((a) => a.getAttribute('href').replace('#', ''));
  const unlisted = cards.filter((id) => id !== 'card-neighbours' && !jumpTargets.includes(id));
  check('the jump list names every card about the node', unlisted.length === 0, unlisted.join(', ') || jumpTargets.join(', '));

  const geneWithRecords = idx.nodes[[...evidence.byNode.keys()].find((k) => idx.nodes[k] && idx.nodes[k].type === 'g' && (evidence.byNode.get(k) || []).length > 2)];
  const bareMetabolite = idx.nodes.find((n, i) => n.type === 'm' && idx.start[i + 1] - idx.start[i] === 0);
  const reaction = idx.nodes.find((n) => n.type === 'r');

  for (const row of [geneWithRecords, bareMetabolite, reaction]) {
    w.pgSelectNode(row.id);
    await p.tick(1300);
    const thin = [], raw = [];
    for (const id of cards) {
      const el = p.$('#' + id);
      if (!el) { thin.push(id + ' (missing)'); continue; }
      const text = el.textContent.replace(/\s+/g, ' ').trim();
      const heading = (el.querySelector('h2, h3') || { textContent: '' }).textContent.trim();
      if (text.replace(heading, '').trim().length < 20) thin.push(id);
      if (/undefined|NaN|\[object|Infinity/.test(text)) raw.push(id + ': ' + (/.{0,30}(undefined|NaN|\[object|Infinity).{0,30}/.exec(text) || [''])[0]);
    }
    check(`${row.type === 'g' ? 'a gene with records' : row.type === 'm' ? 'a metabolite with no edge' : 'a reaction'} fills in every card`, thin.length === 0, row.id + ': ' + (thin.join(', ') || cards.length + ' cards, all with text'));
    check('  and none of them shows a raw value', raw.length === 0, raw.join(' | ') || 'none');
  }

  check('nothing faulted across the sweep', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
