// Where a node can be looked up, by node type: the page builds these links from the ids the node file holds, so each
// type should get the right one, and nothing should get a link it cannot honour.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 220)); } else console.log('ok  ', what, '|', String(saw).slice(0, 140)); };

  const p = await load(), w = p.w;
  await p.tick(1100);
  const idx = w.pgIndex();
  const linksFor = (id) => { const i = idx.byId.get(id); return i === undefined ? null : (w.pgNodeLinks(idx.nodes[i]) || []); };
  const describe = (links) => links.map((a) => a.textContent + ' ' + a.getAttribute('href')).join(' ; ');

  // A gene from the metabolic layer carries an Ensembl id.
  const withEnsembl = idx.nodes.find((n) => n.type === 'g' && /^ENSG\d+$/.test(String(n.ensembl || '').trim()));
  const ensemblLinks = linksFor(withEnsembl.id);
  check('a gene with an Ensembl id is looked up at Ensembl', ensemblLinks.some((a) => /ensembl\.org\/id\/ENSG/.test(a.getAttribute('href'))), withEnsembl.name + ': ' + describe(ensemblLinks));

  // A gene from the signalling or transcription layer carries only a symbol.
  const symbolOnly = idx.nodes.find((n) => n.type === 'g' && !String(n.ensembl || '').trim() && /^[A-Z][A-Z0-9-]{1,9}$/.test(String(n.symbol || n.name)) && !/^[A-Z][0-9]/.test(String(n.symbol || n.name)));
  const symbolLinks = linksFor(symbolOnly.id);
  check('a gene with only a symbol is looked up at HGNC', symbolLinks.some((a) => /genenames\.org/.test(a.getAttribute('href')) && a.getAttribute('href').endsWith(encodeURIComponent(String(symbolOnly.symbol || symbolOnly.name)))), symbolOnly.name + ': ' + describe(symbolLinks));
  check('and the link says what it searches', symbolLinks.every((a) => !/genenames/.test(a.getAttribute('href')) || /Search HGNC for/.test(a.title || '')), symbolLinks.map((a) => a.title).join(' | '));

  // A protein carries a UniProt accession.
  const protein = idx.nodes.find((n) => n.type === 'p' && /^[A-Z0-9]{6,10}$/.test(String(n.uniprot || '').trim()));
  check('a protein is looked up at UniProt', linksFor(protein.id).some((a) => /uniprot\.org\/uniprotkb\//.test(a.getAttribute('href'))), protein.name + ': ' + describe(linksFor(protein.id)));

  // A Reactome reaction keeps its Reactome link.
  const reactome = idx.nodes.find((n) => /^RCT_\d+$/.test(n.id));
  if (reactome) check('a Reactome reaction is looked up at Reactome', linksFor(reactome.id).some((a) => /reactome\.org\/content\/detail\/R-HSA-/.test(a.getAttribute('href'))), reactome.name + ': ' + describe(linksFor(reactome.id)));

  // A metabolite has no id to look up, so it gets no link rather than a guess.
  const metabolite = idx.nodes.find((n) => n.type === 'm');
  check('a metabolite gets no link it cannot honour', linksFor(metabolite.id).length === 0, metabolite.name + ': ' + (describe(linksFor(metabolite.id)) || 'none'));

  // Every link the page builds opens safely.
  const everyLink = [withEnsembl, symbolOnly, protein, reactome, metabolite].filter(Boolean).flatMap((n) => linksFor(n.id));
  const unsafe = everyLink.filter((a) => !/^https:\/\//.test(a.getAttribute('href')) || a.target !== '_blank' || !/noopener/.test(a.getAttribute('rel') || ''));
  check('each one is https and opens in a new tab with noopener', unsafe.length === 0, unsafe.map((a) => a.getAttribute('href')).join(', ') || everyLink.length + ' links, all safe');

  // A gene named by an accession rather than a symbol: HGNC holds nothing under it, so it gets no link.
  const accessionNamed = idx.nodes.find((n) => n.type === 'g' && !String(n.ensembl || '').trim() && /^[A-Z][0-9][A-Z0-9]{3,8}$/.test(String(n.symbol || n.name)));
  if (accessionNamed) check('a gene named by an accession is not sent to an empty search', linksFor(accessionNamed.id).length === 0, accessionNamed.name + ': ' + (describe(linksFor(accessionNamed.id)) || 'none'));

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
