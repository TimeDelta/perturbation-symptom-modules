// Learned parameters of the registered (tested) model, confirmatory_v2_linear_response_noisy_or, as the code at
// repository commit a09cfe2f defines them. No trained run has saved its values yet, so every value reads
// "not trained yet"; a column for values is kept so trained numbers can be added later.
window.pgLearnedParams = [
  { name: 'gain_logit', part: 'Linear-response encoder', shape: 'relations x channels', what: 'Gain of each relation in each propagation channel (one channel per cell class). Carrier relations start weak.', where: 'Every edge, by its relation', file: 'linear_response_encoder.py' },
  { name: 'log_input_weight', part: 'Linear-response encoder', shape: 'channels', what: 'Weight of the perturbation input in each channel (kept positive).', where: 'Every channel', file: 'linear_response_encoder.py' },
  { name: 'channel_expansion', part: 'Linear-response encoder', shape: 'channels x 32', what: 'Maps the propagated channel responses into the 32-wide node state.', where: 'Every node', file: 'linear_response_encoder.py' },
  { name: 'output_gate', part: 'Linear-response encoder', shape: 'node feature columns -> 32 (weights and bias)', what: 'Gates the node state by the node\'s own features and descriptors; descriptors are masked for the perturbed node.', where: 'Every node, by its features', file: 'linear_response_encoder.py' },
  { name: 'log_ph_sensitivity', part: 'Linear-response encoder (compartment pH)', shape: 'one per compartment with a proton node', what: 'How strongly the compartment\'s proton level scales responses there.', where: 'Nodes in a single compartment that has a proton node', file: 'linear_response_encoder.py' },
  { name: 'ph_activity_width_logit', part: 'Linear-response encoder (compartment pH)', shape: 'one per compartment with a proton node', what: 'Width of the pH activity curve, learned inside fixed bounds.', where: 'Nodes in a single compartment that has a proton node', file: 'linear_response_encoder.py' },
  { name: 'log_alpha (module support gate)', part: 'Noisy-OR module model', shape: '8 modules x graph nodes', what: 'Hard-concrete gate: whether each node belongs to each module.', where: 'Every node except drug and allele entry nodes and nodes below the minimum reach', file: 'noisy_or_pathway_module_model.py' },
  { name: 'module_readout_weight', part: 'Noisy-OR module model', shape: '8 x 32', what: 'Reads each module\'s activity from its gated node states.', where: 'Every module', file: 'noisy_or_pathway_module_model.py' },
  { name: 'module_readout_bias', part: 'Noisy-OR module model', shape: '8', what: 'Baseline of each module (starts at -3).', where: 'Every module', file: 'noisy_or_pathway_module_model.py' },
  { name: 'module_symptom_link_logit', part: 'Noisy-OR module model', shape: 'perturbation relation types x 8 x symptoms', what: 'Strength of each module-to-symptom link.', where: 'Every module and symptom', file: 'noisy_or_pathway_module_model.py' },
  { name: 'symptom_leak_logit', part: 'Noisy-OR module model', shape: 'relation types x symptoms', what: 'Chance of a symptom with no module active (starts from the base rate).', where: 'Every symptom', file: 'noisy_or_pathway_module_model.py' },
];
window.pgLearnedNotIn = 'Not in the tested model: response scale (signed-log response only), mixture and power-mean exponent (softmax-mixture aggregator only), calcium-store sensitivity (calcium stores are off until registered), signed input weights, leak covariate slope (degree offset only), and edge gates (edge-prior arms only, edge_gates.py).';

dash.draw('learned-global', (el) => {
  const rows = window.pgLearnedParams.map((p) => '<tr><td><code>' + p.name + '</code></td><td>' + p.part + '</td><td>' + p.shape + '</td><td>' + p.what + '</td><td>' + p.where + '</td><td class="pg-muted">not trained yet</td></tr>').join('');
  el.innerHTML = '<div class="pg-tablewrap"><table class="pg-table"><thead><tr><th>Parameter</th><th>Part</th><th>Shape</th><th>What it does</th><th>Applies to</th><th>Value</th></tr></thead><tbody>' + rows + '</tbody></table></div>'
    + '<p class="pg-muted">' + window.pgLearnedNotIn + ' Source: repository commit a09cfe2f.</p>';
});

// The compartments that hold a proton node (Human-GEM names it H+), worked out once per node file.
window.pgProtonComps = function (idx) {
  if (idx.protonComps) return idx.protonComps;
  const comps = new Set();
  for (const row of idx.nodes) if (row.type === 'm' && /^(H\+|proton)$/i.test(String(row.name).trim()) && row.comp && !String(row.comp).includes(';')) comps.add(row.comp);
  idx.protonComps = comps;
  return comps;
};

dash.draw('learned-node', (el) => {
  const idx = window.pgIndex(), st = window.pgState;
  if (!idx) { el.innerHTML = '<p class="pg-muted">Loading the graph.</p>'; return; }
  const i = st.seedMode === 'node' ? idx.byId.get(st.seedId) : undefined;
  if (i === undefined) { el.innerHTML = '<p class="pg-muted">Pick a node to see which learned parameters touch it.</p>'; return; }
  const node = idx.nodes[i];
  const rels = new Map();
  for (let p = idx.start[i]; p < idx.start[i + 1]; p++) { const r = idx.rel[idx.incident[p]]; rels.set(r, (rels.get(r) || 0) + 1); }
  const relText = rels.size ? Array.from(rels.entries()).sort((a, b) => b[1] - a[1]).map(([r, n]) => window.pgRelLabel(r) + ' (' + n + ')').join(', ') : 'none';
  const cls = dash.data('cell_class_key');
  const channels = cls && cls.status === 'ok' && cls.data.length ? cls.data.length + ' cell-class channels' : 'one channel per cell class';
  const entry = node.type === 'd' || node.type === 'a';
  const comp = String(node.comp || '');
  const single = comp && !comp.includes(';');
  const hasPh = single && window.pgProtonComps(idx).has(comp);
  const phText = hasPh ? 'Yes: the ' + window.pgCompLabel(comp) + ' pH sensitivity and activity width'
    : (comp.includes(';') ? 'No: it spans several compartments' : (single ? 'No: ' + window.pgCompLabel(comp) + ' has no proton node' : 'No: no compartment'));
  const rows = [
    ['Module support gates (log_alpha)', entry ? 'None: ' + typeName[node.type] + ' entry nodes are left out of modules' : '8 entries, one per module (none if the node falls below the minimum reach)'],
    ['Relation gains (gain_logit)', 'The gains of its edges\' relations in every channel: ' + relText],
    ['Channels', channels + ': input weights and the channel-to-state expansion'],
    ['Output gate', 'The gate weights act on this node\'s features and descriptors (descriptors masked when it is the perturbed node)'],
    ['Compartment pH', phText],
  ];
  el.innerHTML = '<p><strong>' + String(node.name || node.id).replace(/[&<>]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' })[c]) + '</strong> <span class="pg-muted">(' + typeName[node.type] + ')</span></p><dl class="pg-detail">'
    + rows.map(([k, v]) => '<dt>' + k + '</dt><dd>' + v + ' <span class="pg-muted">· not trained yet</span></dd>').join('') + '</dl>';
});

// Redraw the node part whenever the picked node changes.
(function () {
  const before = window.pgRedraw;
  window.pgRedraw = function () { if (before) before.apply(this, arguments); dash.draw('learned-node'); };
})();
