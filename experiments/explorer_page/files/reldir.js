// Which way each edge type is written in the edge file: for every relation, the node types its edges run from and
// to, counted from the loaded files. "Outward only", "Inward only" and "Follow edge direction" follow edges as they
// are written, so whether outward means downstream depends on this, relation by relation. Nothing here is assumed:
// the sentences above the table are written only when the counts show them (one pair of node types carrying at
// least nine in ten of a relation's edges).
(function () {
  const DOMINANT_SHARE = 0.9;
  const PAIRS_LISTED_PER_RELATION = 3;
  let kept = null;

  // Per relation: edge count and the count for each (from type, to type) pair, largest first.
  const countRelationEnds = (nodeRows, edgeRows) => {
    const byRelation = new Map();
    for (const edgeRow of edgeRows) {
      const fromRow = nodeRows[+edgeRow.s], toRow = nodeRows[+edgeRow.t];
      if (!fromRow || !toRow) continue;
      let entry = byRelation.get(edgeRow.r);
      if (!entry) { entry = { code: edgeRow.r, total: 0, pairs: new Map() }; byRelation.set(edgeRow.r, entry); }
      entry.total++;
      const pairKey = fromRow.type + '>' + toRow.type;
      entry.pairs.set(pairKey, (entry.pairs.get(pairKey) || 0) + 1);
    }
    return Array.from(byRelation.values()).map((entry) => {
      const pairs = Array.from(entry.pairs.entries()).map(([pairKey, count]) => {
        const [fromType, toType] = pairKey.split('>');
        return { fromType, toType, count };
      }).sort((a, b) => b.count - a.count);
      const top = pairs[0];
      const dominant = top && top.count >= DOMINANT_SHARE * entry.total ? top : null;
      return { code: entry.code, total: entry.total, pairs, dominant };
    }).sort((a, b) => b.total - a.total);
  };

  const share = (part, whole) => Math.round((100 * part) / whole) + '%';
  const runs = (relation) => relation && relation.dominant ? relation.dominant.fromType + '>' + relation.dominant.toType : null;
  const quoted = (code) => '"' + window.pgRelLabel(code) + '"';

  // Plain statements that follow from the counts, for the relations whose direction decides what the direction
  // settings do in metabolism and catalysis.
  const findings = (relations) => {
    const byCode = new Map(relations.map((relation) => [relation.code, relation]));
    const said = [];
    const substrate = runs(byCode.get('S')), product = runs(byCode.get('P')), catalysis = runs(byCode.get('C'));
    if (substrate === 'm>r' && product === 'm>r') {
      // Every edge of any type written from a reaction to a metabolite, which is all an outward step from a reaction to a
      // metabolite could use.
      const reactionToMetabolite = relations.map((relation) => ({ code: relation.code, count: relation.pairs.filter((pair) => pair.fromType === 'r' && pair.toType === 'm').reduce((sum, pair) => sum + pair.count, 0) })).filter((entry) => entry.count);
      const others = reactionToMetabolite.reduce((sum, entry) => sum + entry.count, 0);
      said.push(`${quoted('S')} and ${quoted('P')} both run from the metabolite to the reaction, so neither is followed outward from a reaction to a metabolite. ` +
        (others
          ? `${others === 1 ? 'One edge of another type runs' : pgFmt(others) + ' edges of other types run'} from a reaction to a metabolite (${reactionToMetabolite.map((entry) => quoted(entry.code) + ' ' + pgFmt(entry.count)).join(', ')}), and an outward step from a reaction to a metabolite can use only ${others === 1 ? 'that one' : 'those'}. In metabolism "Both ways" is the setting that follows the chain from substrate to product.`
          : 'No edge of any type runs from a reaction to a metabolite, so "Outward only" from a reaction reaches no metabolite, and a path along edge directions cannot pass through a reaction. In metabolism only "Both ways" follows the chain from substrate to product.'));
    } else if (substrate === 'm>r' && product === 'r>m') {
      said.push(`${quoted('S')} runs from metabolite to reaction and ${quoted('P')} from reaction to metabolite, so outward hops and paths along edge directions follow the chain from substrate to product.`);
    } else if (substrate || product) {
      said.push(`${quoted('S')} runs ${substrate ? 'from ' + typeName[substrate[0]] + ' to ' + typeName[substrate[2]] : 'both ways'} and ${quoted('P')} ${product ? 'from ' + typeName[product[0]] + ' to ' + typeName[product[2]] : 'both ways'}.`);
    }
    if (catalysis && catalysis[2] === 'r' && catalysis[0] !== 'r') {
      said.push(`${quoted('C')} runs from the catalyst to the reaction, so an outward step from a protein reaches the reactions it catalyses.`);
    } else if (catalysis && catalysis[0] === 'r') {
      said.push(`${quoted('C')} runs from the reaction to its catalyst, so its catalysis edges do not take an outward step from a protein to the reactions it catalyses; an inward step does.`);
    }
    const mixed = relations.filter((relation) => !relation.dominant).map((relation) => quoted(relation.code));
    if (mixed.length) said.push(`No single pair of node types carries nine in ten of the edges of ${mixed.join(', ')}; the table gives the split.`);
    return said;
  };

  dash.draw('relation-ends', (el) => {
    const nodes = dash.data('nodes'), edges = dash.data('edges');
    el.replaceChildren();
    if (nodes.status !== 'ok' || edges.status !== 'ok') {
      const wait = document.createElement('p'); wait.textContent = nodes.status === 'error' || edges.status === 'error' ? 'The graph files could not load.' : 'Counting once the graph files have loaded…';
      el.append(wait);
      return;
    }
    if (!kept || kept.nodesRef !== nodes.data || kept.edgesRef !== edges.data) kept = { nodesRef: nodes.data, edgesRef: edges.data, relations: countRelationEnds(nodes.data, edges.data) };
    const relations = kept.relations;
    for (const sentence of findings(relations)) { const p = document.createElement('p'); p.textContent = sentence; el.append(p); }
    const wrap = document.createElement('div'); wrap.className = 'pg-tablewrap';
    const table = document.createElement('table'); table.className = 'pg-table';
    const head = document.createElement('tr');
    ['Edge type', 'Written from', 'To', 'Edges', 'Share of the type'].forEach((title) => { const th = document.createElement('th'); th.textContent = title; head.append(th); });
    const thead = document.createElement('thead'); thead.append(head);
    const tbody = document.createElement('tbody');
    for (const relation of relations) {
      const listed = relation.pairs.slice(0, PAIRS_LISTED_PER_RELATION);
      listed.forEach((pair, position) => {
        const row = document.createElement('tr');
        const cells = [position ? '' : window.pgRelLabel(relation.code), typeName[pair.fromType], typeName[pair.toType], pgFmt(pair.count), share(pair.count, relation.total)];
        cells.forEach((text) => { const td = document.createElement('td'); td.textContent = text; row.append(td); });
        tbody.append(row);
      });
      if (relation.pairs.length > listed.length) {
        const rest = relation.pairs.slice(listed.length), restCount = rest.reduce((sum, pair) => sum + pair.count, 0);
        const row = document.createElement('tr');
        ['', `${rest.length} other pair${rest.length === 1 ? '' : 's'} of node types`, '', pgFmt(restCount), share(restCount, relation.total)].forEach((text) => { const td = document.createElement('td'); td.textContent = text; row.append(td); });
        tbody.append(row);
      }
    }
    table.append(thead, tbody); wrap.append(table); el.append(wrap);
  });
})();
