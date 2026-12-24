// "Clicking a node in the drawing" set to "Shows its details, drawing stays": the note under the drawing names the
// node, its degree and its relations, and offers to recentre on it or to find the shortest routes from the picked
// node. This is the one page file no test named before.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 260)); } else console.log('ok  ', what, '|', String(saw).slice(0, 160)); };

  const p = await load(), w = p.w;
  await p.tick(1700);
  w.pgSelectNode('GENE:DRD2');
  await p.tick(1200);

  const mode = p.$('#pg-click-does');
  check('the page offers what a click should do', Boolean(mode) && [...mode.options].some((o) => o.value === 'details'), mode ? [...mode.options].map((o) => o.value).join(', ') : 'no control');

  // With "recentre" (the default), clicking a node picks it and the note stays empty.
  const idx = w.pgIndex();
  // Whichever end of its first edge is not the node itself, so the click really lands somewhere else.
  const seed = idx.byId.get('GENE:DRD2');
  const firstEdge = idx.incident[idx.start[seed]];
  const other = idx.src[firstEdge] === seed ? idx.tgt[firstEdge] : idx.src[firstEdge];
  const neighbour = idx.nodes[other];
  check('the node clicked is not the node picked', neighbour && neighbour.id !== 'GENE:DRD2', neighbour ? neighbour.id + ' ' + neighbour.name : 'none');
  w.pgNodeClicked(neighbour.id);
  await p.tick(1100);
  check('clicking recentres by default', w.pgState.seedId === neighbour.id && (p.text('[data-draw="inspect-note"]') || '').trim() === '', 'picked ' + w.pgState.seedId + ', note "' + (p.text('[data-draw="inspect-note"]') || '').trim().slice(0, 40) + '"');

  // With "details", clicking leaves the drawing where it is and writes the note.
  w.pgSelectNode('GENE:DRD2');
  await p.tick(1100);
  mode.value = 'details';
  mode.dispatchEvent(new w.Event('change', { bubbles: true }));
  await p.tick(300);
  w.pgNodeClicked(neighbour.id);
  await p.tick(900);
  const note = p.text('[data-draw="inspect-note"]') || '';
  check('clicking with details on writes the note', new RegExp('Clicked: ' + neighbour.name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).test(note), note.slice(0, 150));
  check('and the picked node stays as it was', w.pgState.seedId === 'GENE:DRD2', w.pgState.seedId);
  check('the note carries the degree', new RegExp('Degree ' + (+neighbour.degree).toLocaleString('en-US')).test(note), (/Degree [\d,]+/.exec(note) || ['(none)'])[0]);

  const buttons = p.$$('[data-draw="inspect-note"] button').map((b) => b.textContent.trim());
  check('it offers to recentre on the clicked node', buttons.some((b) => /Recentre on it/.test(b)), buttons.join(' | ') || 'no buttons');

  // Recentring from the note moves the drawing and clears the note.
  const recentre = p.$$('[data-draw="inspect-note"] button').find((b) => /Recentre on it/.test(b.textContent));
  recentre.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
  await p.tick(1200);
  check('pressing it picks that node and clears the note', w.pgState.seedId === neighbour.id && (p.text('[data-draw="inspect-note"]') || '').trim() === '', 'picked ' + w.pgState.seedId);

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
