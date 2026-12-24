// Four more reader tasks, against the newest paths: a source's own edges, a paper reached from a node,
// a subsystem found by name, and the search while the evidence files are broken.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 180)); } else console.log('ok  ', what, '|', String(saw).slice(0, 120)); };

  const p = await load(), w = p.w;
  await p.tick(700);

  // 1. Which edges does one of the curated sources contribute, and where are they?
  const drawButtons = p.$$('#card-sources table tbody button').filter((b) => b.textContent === 'Draw them');
  check('a source can be drawn from the sources card', drawButtons.length > 0, drawButtons.length + ' sources small enough to draw');
  drawButtons[0].click(); await p.tick(900);
  const sourceStatus = p.text('[data-draw="graph-status"]');
  check('the drawing says whose edges it holds', /whose source is/.test(sourceStatus), sourceStatus.slice(0, 120));
  const sourceMark = w.pgGraphMade && w.pgGraphMade.markOf ? w.pgGraphMade.markOf() : null;
  check('that source\u2019s own edges are marked', !!sourceMark && sourceMark.nodes.size > 0, sourceMark ? sourceMark.nodes.size + ' nodes kept clear' : 'no mark');
  check('the select names the source too', p.$('#pg-subsystem').value.indexOf('source:') === 0, p.$('#pg-subsystem').value);

  // 2. From a node to a paper behind one of its edges.
  const all = w.pgPaperOf, idx = w.pgIndex();
  let nodeWithPaper = null;
  for (let i = 0; i < idx.nodes.length && !nodeWithPaper; i++) if (w.pgNodePapers(idx.nodes[i]).length) nodeWithPaper = idx.nodes[i];
  check('some node lists the papers its edges name', !!nodeWithPaper, nodeWithPaper && nodeWithPaper.name);
  w.pgSelectNode(nodeWithPaper.id); await p.tick(800);
  const detail = p.text('[data-draw="detail"]');
  check('its card carries the papers row', /Papers its edges name/.test(detail), detail.slice(detail.search(/Papers its edges name/), detail.search(/Papers its edges name/) + 70));
  const paperButton = p.$$('[data-draw="detail"] button').find((b) => /^PMID /.test(b.textContent));
  paperButton.click(); await p.tick(900);
  const paperBody = p.text('[data-draw="paper-body"]').replace(/\s+/g, ' ');
  check('the paper\u2019s own edges are listed', /edge/.test(paperBody) && /stands behind it|What stands behind/i.test(paperBody), paperBody.slice(0, 120));

  // 3. A subsystem found by name and drawn whole.
  const name = Array.from(idx.subsystems.keys()).find((k) => idx.subsystems.get(k).length > 5);
  p.type('#pg-search', name); await p.tick(400);
  const hit = p.$$('[data-draw="matches"] li button')[0];
  check('the subsystem itself is the first hit', /subsystem|node group/.test(hit ? hit.textContent : ''), hit && hit.textContent.slice(0, 90));
  hit.click(); await p.tick(900);
  check('the drawing holds that subsystem', p.text('[data-draw="graph-status"]').includes(name), p.text('[data-draw="graph-status"]').slice(0, 110));

  // 4. The search still answers when the evidence files are broken.
  const q = await load({ failed: ['evidence', 'drug_targets'] });
  await q.tick(700);
  q.type('#pg-search', 'DRD2'); await q.tick(400);
  const line = q.text('[data-draw="match-count"]');
  check('a gene is still found', /node/.test(line), line.slice(0, 110));
  check('and the missing files are named', /could not be searched|did not load/.test(line), line.slice(0, 140));
  check('no error anywhere', q.errors.length === 0 && p.errors.length === 0, [...p.errors, ...q.errors].slice(0, 1));

  console.log('fails', fails, p.errors.slice(0, 1), p.stray.slice(0, 1));
  process.exit(fails ? 1 : 0);
})();
