const load = require('./harness');
(async () => {
  const p = await load({ width: 1200 }), w = p.w;
  // Before any drawing has run, time each index's first build.
  const cold = (what, fn) => { const s = Date.now(); const out = fn(); console.log(what, Math.round(Date.now() - s) + ' ms'); return out; };
  console.log('--- before the first draw');
  const idx = cold('graph index (49,392 nodes, 273,126 edges)', () => w.pgIndex());
  cold('evidence index', () => w.pgEvidenceIndex());
  cold('paper index (first look-up)', () => (w.pgPaperOf ? w.pgPaperOf('24944211') : null));
  cold('source counts (first look-up)', () => (w.pgSourceEdgeCount ? w.pgSourceEdgeCount('O') : null));
  cold('subsystem members, all nodes', () => w.pgSubsystemMembers(idx, 'all:nodes'));
  cold('drugs on a node (first look-up)', () => (w.pgDrugsOnNode ? w.pgDrugsOnNode(idx.byId.get('GENE:DRD2')) : null));
  console.log('nodes', idx.nodes.length, 'edges', idx.rel.length);
  process.exit(0);
})();
