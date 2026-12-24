// Four more reader tasks, end to end.
const load = require('./harness');
(async () => {
  const p = await load(), w = p.w;
  await p.tick(700);
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 200)); } else console.log('ok  ', what, '|', String(saw).slice(0, 110)); };

  // 5. Is this gene expressed in brain, and in which cell classes?
  w.pgSelectNode('GENE:DRD2'); await p.tick(700);
  const detail = p.text('[data-draw="detail"]').replace(/\s+/g, ' ');
  check('the node card says brain-expressed', /[Bb]rain-expressed/.test(detail), detail.slice(detail.search(/[Bb]rain-expressed/) - 20, detail.search(/[Bb]rain-expressed/) + 40));
  const cells = p.text('[data-draw="node-cells"]').replace(/\s+/g, ' ');
  check('the cell-class card answers for it', cells.length > 10, cells.slice(0, 110));

  // 6. A route between two nodes.
  const pathBox = p.$('#pg-path-search');
  check('the path search is there once a node is picked', !!pathBox && !p.$('#pg-path').hidden, pathBox && 'shown');
  p.type('#pg-path-search', 'dopamine'); await p.tick(300);
  const hit = p.$('[data-draw="path-matches"] button');
  check('it finds a second node', !!hit, hit && hit.textContent);
  if (hit) {
    hit.click(); await p.tick(1200);
    const status = p.text('[data-draw="graph-status"]');
    check('the drawing says it is showing routes', /shortest path/i.test(status), status.slice(0, 120));
    const routeItems = p.$$('#pg-path .pg-path-list li').map((li) => li.textContent.replace(/\s+/g, ' '));
    check('each route is written out', routeItems.length > 0 && /→/.test(routeItems[0]), routeItems.length + ' routes, first: ' + (routeItems[0] || ''));
    const showButton = p.$$('#pg-path button').find((b) => /^Show/.test(b.textContent.trim()));
    check('a route can be brought forward', !!showButton, showButton && showButton.textContent);
    if (showButton) {
      showButton.click(); await p.tick(500);
      const made = w.pgGraphMade, mark = made && made.markOf && made.markOf();
      check('bringing it forward marks the drawing', !!(mark && mark.nodes.size), mark ? 'nodes ' + mark.nodes.size : 'no mark');
    }
  }

  // 7. Which symptoms does this node have evidence for?
  w.pgSelectNode('GENE:HTR2A'); await p.tick(700);
  const ev = p.text('[data-draw="node-evidence"]').replace(/\s+/g, ' ');
  check('the evidence card answers for a gene', /record|symptom/i.test(ev), ev.slice(0, 110));

  // 8. Saving a table as a file.
  const saves = [];
  w.claude = { use: async () => ({ save: async (f) => { saves.push(f); } }) };
  const symptomSave = p.$$('[data-draw="symptom-view"] button').find((b) => /CSV/.test(b.textContent));
  check('the symptoms table offers a file', !!symptomSave, symptomSave && symptomSave.textContent);
  if (symptomSave) {
    symptomSave.click(); await p.tick(200);
    const file = saves[0];
    check('the file has rows and a name', !!file && /symptom/.test(file.filename) && file.data.split('\n').length > 5, file && file.filename + ', ' + file.data.split('\n').length + ' lines');
  }

  console.log('fails', fails, p.errors.slice(0, 2), p.stray.filter((s) => !/Loading times/.test(s)));
  process.exit(fails ? 1 : 0);
})();
