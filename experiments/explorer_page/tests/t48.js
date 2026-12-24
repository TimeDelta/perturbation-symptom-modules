// The shortest routes between two nodes, against the edge file: every route the page lists has to be a real chain
// of edges of the stated length, and no shorter chain may exist.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 250)); } else console.log('ok  ', what, '|', String(saw).slice(0, 140)); };

  const p = await load({ width: 1200 }), w = p.w;
  await p.tick(1100);
  const idx = w.pgIndex();

  // Breadth-first over the whole graph, ignoring direction, as the page's own routes do by default.
  const distance = (from, to) => {
    const seen = new Int32Array(idx.nodes.length).fill(-1);
    seen[from] = 0;
    let frontier = [from];
    while (frontier.length) {
      const next = [];
      for (const node of frontier) {
        if (node === to) return seen[node];
        for (let q = idx.start[node]; q < idx.start[node + 1]; q++) {
          const k = idx.incident[q];
          const other = idx.src[k] === node ? idx.tgt[k] : idx.src[k];
          if (seen[other] === -1) { seen[other] = seen[node] + 1; next.push(other); }
        }
      }
      frontier = next;
    }
    return seen[to];
  };

  const from = 'GENE:DRD2';
  w.pgSelectNode(from);
  await p.tick(700);
  const fromI = idx.byId.get(from);

  // Ask the page for the routes.
  const box = p.$('#pg-path-search');
  box.value = 'SLC6A4';
  box.dispatchEvent(new w.Event('input', { bubbles: true }));
  await p.tick(900);
  const pick = p.$$('.pg-path button').find((b) => /SLC6A4/.test(b.textContent));
  check('the path box offers the nodes of that name, each with its type', !!pick, p.$$('.pg-path button').map((b) => b.textContent.trim()).slice(0, 4).join(' | '));
  if (pick) { pick.click(); await p.tick(1200); }
  // The page picks one of them, so the check is against that node and not the one I had in mind.
  const toI = idx.byId.get(w.pgState.pathTo);
  const shortest = distance(fromI, toI);
  check('the node it took is joined to the seed in the file', shortest > 0, w.pgState.pathTo + ', ' + shortest + ' edges apart by my own search');
  const status = p.text('[data-draw="graph-status"]');
  const note = p.text('[data-draw="path-status"]') || p.text('.pg-path');
  check('the page draws the routes', /shortest path/i.test(status) || /route/i.test(note), (status + ' | ' + note).slice(0, 160));
  const stated = /(\d+)\s*(?:edges|hops|steps)/i.exec(note) || /(\d+)\s*(?:edges|hops|steps)/i.exec(status);
  check('and says how long they are', !!stated, stated ? stated[0] : note.slice(0, 120));
  if (stated) check('the length it states is the shortest there is', +stated[1] === shortest, stated[1] + ' against ' + shortest);

  // Every node it drew for the route must lie on some shortest path, so its distances from both ends add up.
  const drawn = (w.pgGraphMade.lastNodes || []).filter((d) => d.row).map((d) => idx.byId.get(d.row.id));
  const offPath = drawn.filter((n) => distance(fromI, n) + distance(n, toI) !== shortest);
  check('every node it drew lies on a shortest route', offPath.length === 0, offPath.length + ' of ' + drawn.length + ' off it' + (offPath.length ? ': ' + offPath.slice(0, 3).map((n) => idx.nodes[n].name).join(', ') : ''));

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
