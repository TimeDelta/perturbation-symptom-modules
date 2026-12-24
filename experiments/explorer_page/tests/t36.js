// Three more claims from "How to use the explorer": a node found by its UniProt accession, grouping alike nodes
// and opening a group, and picking a kind in the shape legend. Plus the four measures the box-rank select offers,
// which the help text has to name in full.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 220)); } else console.log('ok  ', what, '|', String(saw).slice(0, 130)); };

  const p = await load(), w = p.w;
  await p.tick(900);
  const idx = w.pgIndex();

  // 1. A node found by its UniProt accession.
  const withUniprot = idx.nodes.find((n) => n.uniprot && /^[A-Z0-9]{6,10}$/.test(String(n.uniprot)));
  const search = p.$('#pg-search') || p.$$('input[type="text"]')[0];
  search.value = String(withUniprot.uniprot);
  search.dispatchEvent(new w.Event('input', { bubbles: true }));
  await p.tick(600);
  const line = p.text('[data-draw="match-count"]');
  check('a UniProt accession finds its node', !/No drug, symptom or node matches/.test(line), withUniprot.uniprot + ' → ' + line.slice(0, 80));
  const hit = p.$$('[data-draw="matches"] button, [data-draw="matches"] li, [data-draw="match-count"] button').map((b) => b.textContent).join(' ') + ' ' + p.text("[data-draw=\"matches\"]");
  check('and the node it names is the one that carries it', hit.indexOf(withUniprot.name) >= 0, withUniprot.name + ' | ' + hit.slice(0, 100));

  // 2. Group alike nodes, then open a group.
  search.value = ''; search.dispatchEvent(new w.Event('input', { bubbles: true }));
  w.pgSelectNode('GENE:DRD2');
  w.pgState.hops = 2;
  if (w.pgRedraw) w.pgRedraw();
  await p.tick(900);
  const group = p.$('#pg-group-by');
  if (group) { group.value = group.querySelector('option[value="1"]') ? '1' : group.options[1].value; group.dispatchEvent(new w.Event('change', { bubbles: true })); }
  await p.tick(1000);
  const status = p.text('[data-draw="graph-status"]');
  check('grouping says how many groups stand for how many nodes', /group/i.test(status), status.slice(status.search(/group/i) - 40, status.search(/group/i) + 80));
  const groupNode = (w.pgGraphMade.lastNodes || []).find((d) => d.group);
  check('the drawing holds a group node', !!groupNode, groupNode ? groupNode.members.length + ' members' : 'none');
  if (groupNode) {
    w.pgOpenGroups(w.pgState).add(groupNode.group);
    w.dash.draw('graph'); w.dash.draw('graph-status');
    await p.tick(900);
    const opened = (w.pgGraphMade.lastNodes || []).filter((d) => !d.group).length;
    check('opening a group shows its members', opened > 0 && /opened/i.test(p.text('[data-draw="graph-status"]')), opened + ' single nodes drawn');
  }

  // 3. The shape legend picks out a kind, and picking again lets go.
  const legendButtons = p.$$('[data-draw="shape-legend"] button, #pg-shape-legend button');
  check('the shape legend offers kinds to pick', legendButtons.length > 0, legendButtons.length + ' kinds');
  if (legendButtons.length) {
    legendButtons[0].click();
    await p.tick(700);
    const picked = p.text('[data-draw="graph-status"]');
    check('picking a kind says how many nodes it keeps', /Picked in the legend|None of the nodes here is of a kind picked/.test(picked), picked.slice(picked.search(/Picked in the legend|None of the nodes/), picked.search(/Picked in the legend|None of the nodes/) + 110));
    legendButtons[0].click();
    await p.tick(700);
    check('picking it again lets go', !/Picked in the legend|None of the nodes here is of a kind/.test(p.text('[data-draw="graph-status"]')), 'the line drops that clause');
  }

  // 4. The help text names every measure the box-rank select offers.
  const measures = p.$$('#pg-box-rank option').map((o) => o.textContent.toLowerCase());
  const help = p.text('.pg-howto');
  const named = measures.filter((m) => help.toLowerCase().indexOf(m.replace('degree in the whole graph', 'degree in the whole graph')) >= 0);
  check('the help text names every box measure', named.length === measures.length, measures.length + ' measures, ' + named.length + ' named: ' + measures.join(' / '));

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
