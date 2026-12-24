// The page's own headline figures against the files they come from: the totals in the lede, the count per node
// type, the version label, and the two charts whose bars should add up to those totals.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 200)); } else console.log('ok  ', what, '|', String(saw).slice(0, 120)); };
  const number = (s) => +String(s).replace(/[^0-9.]/g, '');

  const p = await load({ width: 1200 }), w = p.w;
  await p.tick(1200);
  const idx = w.pgIndex();

  // The lede's two totals.
  check('the lede counts every node in the file', number(p.text('[data-draw="total-nodes"]')) === idx.nodes.length, p.text('[data-draw="total-nodes"]') + ' against ' + idx.nodes.length);
  check('and every edge', number(p.text('[data-draw="total-edges"]')) === idx.rel.length, p.text('[data-draw="total-edges"]') + ' against ' + idx.rel.length);

  // One tile per node type, each against a count of the file.
  const counted = {};
  for (const node of idx.nodes) counted[node.type] = (counted[node.type] || 0) + 1;
  const tiles = { 'count-metabolite': 'm', 'count-reaction': 'r', 'count-gene': 'g', 'count-protein': 'p', 'count-complex': 'e' };
  for (const [drawing, type] of Object.entries(tiles)) {
    const shown = number(p.text(`[data-draw="${drawing}"]`));
    check(`the ${drawing.replace('count-', '')} tile matches the file`, shown === counted[type], shown + ' against ' + counted[type]);
  }

  // The version label and the graph's own name, from the graph_info file.
  const info = w.dash.data('graph_info');
  const byKey = new Map((info.status === 'ok' ? info.data : []).map((r) => [r.key, r.value]));
  const versionText = p.$$('[data-draw="graph-version"]').map((el) => el.textContent).join(' ');
  check('the version label comes from the file', versionText.indexOf(String(byKey.get('version'))) >= 0 && versionText.indexOf(String(byKey.get('graph'))) >= 0, versionText.slice(0, 90));
  check('and the build note with it', versionText.indexOf('rebuild') >= 0 || versionText.indexOf(String(byKey.get('note')).slice(0, 24)) >= 0, String(byKey.get('note')).slice(0, 70));
  // The file's own node-type counts, which the tiles above should agree with.
  const fileCounts = Object.fromEntries(String(byKey.get('node_types') || '').split(/;\s*/).filter(Boolean).map((part) => { const bits = part.trim().split(/\s+/); return [bits[0], +bits[1]]; }));
  const byName = { metabolite: 'm', reaction: 'r', gene: 'g', protein: 'p', protein_entity: 'e', membrane_potential: 'v' };
  const wrong = Object.entries(fileCounts).filter(([name, n]) => counted[byName[name]] !== n);
  check('the file\u2019s own node-type counts match the graph it ships', wrong.length === 0, wrong.length ? wrong.map(([n, v]) => n + ' ' + v + ' against ' + counted[byName[n]]).join(', ') : Object.keys(fileCounts).join(', '));

  // The relation chart's bars add up to every edge; the compartment chart's to every metabolite node.
  const sumOf = (calc, field) => { const res = w.dash.calc ? null : null; return null; };
  const relationRows = p.$$('[data-draw="relation-chart"] svg g').map((g) => (g.textContent.match(/[\d,]+$/) || [''])[0]).map(number).filter((n) => n > 0);
  check('the relation chart draws a bar per relation', relationRows.length > 10, relationRows.length + ' bars');
  const relationTotal = relationRows.reduce((s, n) => s + n, 0);
  check('its bars add up to every edge in the graph', relationTotal === idx.rel.length, relationTotal + ' against ' + idx.rel.length);
  const compRows = p.$$('[data-draw="compartment-chart"] svg g').map((g) => (g.textContent.match(/[\d,]+$/) || [''])[0]).map(number).filter((n) => n > 0);
  check('the compartment chart draws a bar per compartment', compRows.length >= 9, compRows.length + ' bars');
  const compTotal = compRows.reduce((s, n) => s + n, 0);
  check('its bars add up to every metabolite node', compTotal === counted.m, compTotal + ' against ' + counted.m);

  // The evidence chart's own total, against the records the file holds once they are deduped as the page says.
  const evidence = w.dash.data('evidence_by_symptom');
  const chartTotal = (evidence.data || []).reduce((s, r) => s + (+r.count || 0), 0);
  const rows = w.dash.data('evidence').data || [];
  const distinct = new Set(rows.map((r) => [r.perturbation, r.ptype, r.symptom, r.relation].join('|'))).size;
  check('the evidence chart counts every distinct record', chartTotal === distinct, chartTotal + ' against ' + distinct);
  const licence = w.document.getElementById('dash-root').textContent;
  check('and the page states that same number in its own words', licence.indexOf(chartTotal.toLocaleString('en-US')) >= 0, chartTotal.toLocaleString('en-US') + ' found in the page text');

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
