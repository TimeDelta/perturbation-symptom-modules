// The three remaining charts, against the files: the brain-expression histogram, the degree histogram and the
// reaction-properties bars. A histogram whose bins do not add up misleads a reader about the whole graph.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 220)); } else console.log('ok  ', what, '|', String(saw).slice(0, 140)); };

  const p = await load({ width: 1200 }), w = p.w;
  await p.tick(1300);
  const idx = w.pgIndex();

  // 1. Genes by largest brain median TPM.
  const tpm = w.dash.data('brain_tpm_bins');
  check('the brain-expression histogram has its bins', tpm && tpm.status === 'ok' && tpm.data.length > 3, tpm && tpm.status + ', ' + (tpm.data || []).length + ' bins');
  const binned = (tpm.data || []).reduce((s, r) => s + (+r.count || 0), 0);
  const genesWithTpm = idx.nodes.filter((n) => n.type === 'g' && String(n.brain_tpm || '').trim() !== '').length;
  check('its bins add up to the genes that have a value', binned === genesWithTpm, binned + ' against ' + genesWithTpm);
  check('and it draws', p.$$('[data-draw="tpm-hist"] svg rect').length > 3, p.$$('[data-draw="tpm-hist"] svg rect').length + ' bars');

  // 2. Degree by node type.
  const degree = w.dash.data('degree_bins');
  check('the degree histogram has its bins', degree && degree.status === 'ok' && degree.data.length > 3, degree && degree.status + ', ' + (degree.data || []).length + ' bins');
  const degreeTotal = (degree.data || []).reduce((s, r) => s + (+r.count || 0), 0);
  const noEdge = idx.nodes.filter((row) => String(row.degree || '').trim() === '' || +row.degree === 0).length;
  check('its bins hold every node that has an edge', degreeTotal === idx.nodes.length - noEdge, degreeTotal + ' binned, ' + noEdge + ' with no edge, ' + idx.nodes.length + ' nodes in all');
  check('and the chart says what it left out', new RegExp(`${noEdge} metabolite nodes? in the graph have no edge`).test(p.text('[data-draw="degree-hist"]')), p.text('[data-draw="degree-hist"]').slice(-90));
  check('and it draws', p.$$('[data-draw="degree-hist"] svg rect, [data-draw="degree-hist"] svg path').length > 2, p.$$('[data-draw="degree-hist"] svg rect, [data-draw="degree-hist"] svg path').length + ' marks');

  // 3. Reaction properties, counted against the node file.
  const flags = w.dash.data('reaction_flags');
  check('the reaction-properties chart has its rows', flags && flags.status === 'ok' && flags.data.length > 1, flags && flags.status + ', ' + (flags.data || []).length + ' rows');
  const reactions = idx.nodes.filter((n) => n.type === 'r');
  const transport = reactions.filter((n) => n.transport === '1').length;
  const stated = (flags.data || []).find((r) => /transport/i.test(r.property));
  check('its transport row matches the node file', !stated || +stated.count === transport, stated ? stated.count + ' against ' + transport : 'no transport row');
  const shares = (flags.data || []).every((r) => +r.count >= 0 && +r.count <= reactions.length);
  check('no row claims more reactions than the graph holds', shares, reactions.length + ' reactions in the graph');
  check('and it draws', p.$$('[data-draw="reaction-flags"] svg g').length > 1, p.$$('[data-draw="reaction-flags"] svg g').length + ' rows drawn');

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
