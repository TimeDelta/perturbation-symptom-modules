const load = require('./harness');
(async () => { const p = await load(), w = p.w, idx = w.pgIndex(); let fails = 0; const ok = (c, m) => { if (!c) { fails++; console.log('FAIL', m); } };
 const edgeOf = (f) => { for (let k = 0; k < idx.src.length; k++) if (f(k)) return k; };
 const L = (k) => w.pgSourceLabel(idx.esrc[k]);
 for (const f of [(k) => L(k) === 'OmniPath' && idx.nodes[idx.src[k]].name === 'DRD2', (k) => /PMID/.test(L(k)), (k) => L(k) === 'CollecTRI', (k) => L(k) === 'Reactome', (k) => L(k) === 'Human-GEM', (k) => /BRENDA/.test(L(k)), (k) => idx.nodes[idx.src[k]].name === 'ARRB1' && idx.nodes[idx.tgt[k]].name === 'AGTR1']) {
  const d = w.pgEdgeDetails(idx, edgeOf(f)); console.log(d.textContent); d.querySelectorAll('a').forEach((a) => console.log('   ', a.href)); }
 w.pgSelectNode('PROTEIN:DRD2'); await p.tick(400); const btn = p.$('[data-draw="neighbour-rows"] tr td:nth-child(4) button'); p.click(btn); console.log('ROW', p.$('.pg-edge-row').textContent.slice(0, 200)); p.click(btn); ok(!p.$('.pg-edge-row'), 'row closes');
 const made = w.pgGraphMade, l = made.lastLinks[3], box = p.$('#pg-graph-box'); console.log('canvas', made.usesCanvas, 'links', made.lastLinks.length);
 // spread nodes so an edge is alone
 made.sim.stop(); made.lastNodes.forEach((n, j) => { n.x = 40 * j; n.y = (j * j * 37) % 700; });
 const t = w.d3.zoomTransform(made.svg.node()); let hit = 0;
 for (const m of made.lastLinks.slice(0, 40)) { const x = (m.source.x + m.target.x) / 2 * t.k + t.x, y = (m.source.y + m.target.y) / 2 * t.k + t.y; const ev = new w.MouseEvent('pointermove', { bubbles: true, clientX: x, clientY: y }); made.svg.node().dispatchEvent(ev); if (!made.tip.hidden) { hit++; if (hit === 1) { console.log('TIP', made.tip.textContent); made.svg.node().dispatchEvent(new w.MouseEvent('click', { bubbles: true, clientX: x, clientY: y })); console.log('NOTE', p.text('[data-draw="edge-note"]').slice(0, 160)); ok(p.text('[data-draw="edge-note"]').length > 20, 'note'); ok(made.svg.classed('pg-hovering'), 'fades'); } } }
 console.log('named', hit, 'of 40'); w.pgSelectNode('GENE:DRD2'); await p.tick(); ok(p.text('[data-draw="edge-note"]') === '', 'note cleared');
 console.log('fails', fails, p.errors.slice(0, 3), p.stray.filter((s) => !/Loading times/.test(s))); process.exit(); })();
