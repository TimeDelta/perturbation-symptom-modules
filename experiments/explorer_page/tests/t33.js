// The descriptor-values card, which the test bed had never fed: the real file is 14.6 MB, so these values are a
// fixture in its shape, with the bx_ and px_ columns the rebuild's own tables carry.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 220)); } else console.log('ok  ', what, '|', String(saw).slice(0, 130)); };

  const p = await load(), w = p.w;
  await p.tick(900);
  const card = () => p.text('[data-draw="node-descriptors"]').replace(/\s+/g, ' ');
  const pick = async (id) => { w.pgSelectNode(id); await p.tick(600); return card(); };

  const metabolite = await pick('MAM00001c');
  check('a metabolite gets the physicochemical block', /block metabolite/.test(metabolite) && /Molecular weight\s*342.3/.test(metabolite), metabolite.slice(0, 120));
  check('its model column is the transformed one', /log_molecular_weight/.test(metabolite), 'log_molecular_weight named');

  const gene = await pick('GENE:DRD2');
  check('a gene gets the brain block with its GTEx values', /block gene_brain/.test(gene) && /14.62/.test(gene), gene.slice(gene.search(/Largest GTEx/), gene.search(/Largest GTEx/) + 90));
  check('the HPA rows carry their own node columns', /hpa_brain_region_max/.test(gene) && /cell_class_ncpm_max/.test(gene), 'both HPA node columns named');
  check('the standardised bx_ rows are listed', /region hippocampus/.test(gene) && /class medium spiny neuron/.test(gene), gene.slice(gene.search(/region hippocampus/), gene.search(/region hippocampus/) + 60));
  check('so the "not attached yet" row is gone', !/not attached yet/.test(gene), 'no placeholder row');

  const reaction = await pick('MAR00001');
  check('a reaction names its EC classes in words', /1 oxidoreductase, 3 hydrolase/.test(reaction), reaction.slice(reaction.search(/EC top-level/), reaction.search(/EC top-level/) + 70));
  check('and reads its expression through the gene rule', /through the gene rule/.test(reaction), 'gene rule named');

  const protein = await pick('PROTEIN:DRD2');
  check('a protein gets the px_ components', /block protein/.test(protein) && /component 1/.test(protein), protein.slice(protein.search(/component 1/), protein.search(/component 1/) + 60));

  // A node the file skips: the caption has to say so rather than leave a table of blanks.
  const idx = w.pgIndex();
  const missing = idx.nodes.find((n) => n.type === 'g' && n.id !== 'GENE:DRD2');
  const skipped = await pick(missing.id);
  check('a node the file skips is told so', /The descriptor file has no row for this gene/.test(skipped), skipped.slice(0, 200));
  check('and the table still names the descriptors it would hold', /Largest GTEx median expression/.test(skipped) && /not available for this node/.test(skipped), 'rows kept, values missing');

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0, p.errors.slice(0, 2).join(' | ') || p.stray.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
