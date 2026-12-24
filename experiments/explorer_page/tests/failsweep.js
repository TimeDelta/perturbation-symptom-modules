// Fail one dataset at a time and see whether the page says so where a reader would look, rather than going quiet.
const load = require('/home/user/x/h/harness');
(async () => {
  const sets = ['nodes', 'edges', 'edge_codes', 'evidence', 'drug_targets', 'node_classes', 'constants', 'graph_info', 'population_splits', 'edge_priors', 'descriptors', 'cell_classes', 'cell_class_key'];
  for (const set of sets) {
    const p = await load({ failed: [set] });
    await p.tick(1500);
    p.w.pgSelectNode('GENE:DRD2');
    await p.tick(1200);
    const visible = p.$$('[data-draw]').filter((el) => !el.hasAttribute('hidden') && !el.closest('[hidden]'));
    const saying = visible.filter((el) => /could not load|did not load|failed to load/i.test(el.textContent || '')).map((el) => el.getAttribute('data-draw'));
    const emDash = visible.filter((el) => (el.textContent || '').trim() === '—').map((el) => el.getAttribute('data-draw'));
    const status = (p.text('[data-draw="graph-status"]') || '').slice(0, 70);
    console.log(`  ${set.padEnd(18)} says-so:${String(saying.length).padStart(2)} ${saying.slice(0, 3).join(',').padEnd(42)} em-dash:${String(emDash.length).padStart(2)} ${emDash.slice(0, 2).join(',').padEnd(24)} faults:${p.errors.length}` + (p.errors.length ? ' | ' + p.errors[0].slice(0, 90) : ''));
    p.close && p.close();
  }
  process.exit(0);
})();
