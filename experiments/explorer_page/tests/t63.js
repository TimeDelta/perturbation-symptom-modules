// The six sentences about the data, as B asked for them on 24 December: each now says what the files show at the
// edges as well as in the main case. A later change that drops one of these qualifications fails here.
const load = require('./harness');
(async () => {
  let fails = 0;
  const check = (what, ok, saw) => { if (!ok) { fails++; console.log('FAIL', what, '|', String(saw).slice(0, 260)); } else console.log('ok  ', what, '|', String(saw).slice(0, 150)); };
  const p = await load(), w = p.w;
  await p.tick(1900);
  const all = (p.text('#dash-root') || '').replace(/\s+/g, ' ');
  const paragraph = (re) => {
    let found = '';
    p.$('#dash-root').querySelectorAll('p, label').forEach((el) => { if (!found && re.test(el.textContent)) found = el.textContent.replace(/\s+/g, ' ').trim(); });
    return found;
  };

  // 1. Brain-expressed: the mark holds one way only.
  const brain = paragraph(/marked brain-expressed/);
  check('the brain chart says the mark holds one way only', /Every gene at 1 TPM or more is marked brain-expressed/.test(brain) && /1,264 more are marked without reaching it/.test(brain), brain);
  check('and it names the evidence those 1,264 carry', /HPA brain region or cell-class evidence/.test(brain), brain.slice(-90));
  check('no checkbox credits the mark to GTEx alone', !/brain-expressed genes only \(GTEx\)/i.test(all), (/[^.]*Brain-expressed genes only[^.]*/.exec(all) || [''])[0].slice(0, 80));

  // 2. The tenth compartment, and the reactions that leave it out.
  const sources = paragraph(/Metabolites, reactions and the genes/);
  check('the compartment letters include v', /and v, which this build does not name/.test(sources), (/\(c cytosol[^)]*\)/.exec(sources) || [''])[0].slice(-120));
  check('and say how many nodes sit in it', /50 nodes sit in v alone and 27 more span v and another/.test(sources), (/50 nodes[^.]*/.exec(sources) || [''])[0]);
  check('the reaction-compartment claim carries its exceptions', /for 13,190 of the 13,198 reactions that have one/.test(sources) && /the eight others, seven of them transmitter release, leave out v/.test(sources), (/A reaction's compartment[^.]*\./.exec(sources) || [''])[0]);

  // 3. Catalysis, in both places that state it.
  check('the sources paragraph counts the catalysis edges', /not from a gene, for 23,897 of 23,919; the other 22 start at a gene, LRTOMT or USP41/.test(sources), (/in it a catalysis edge[^.]*\./.exec(sources) || [''])[0]);
  const flags = (p.text('#card-reaction-flags') || '').replace(/\s+/g, ' ');
  check('the reaction card counts them too', /for 23,897 of its 23,919 catalysis edges/.test(flags) && /LRTOMT or USP41/.test(flags), flags.slice(0, 180));

  // 4. Signalling: OmniPath and the rest.
  check('signalling names what OmniPath covers', /come from OmniPath, 117,816 of 120,092/.test(sources), (/Signalling edges[^.]*\./.exec(sources) || [''])[0].slice(0, 200));
  check('and where the other edges come from', /the other 2,276 from 60 sources, mostly BRENDA/.test(sources) && /167 Reactome regulators and 36 curated presynaptic receptors/.test(sources), (/the other 2,276[^;]*/.exec(sources) || [''])[0]);

  // 5. Share, on a node card with records.
  w.pgSelectNode('GENE:DRD2');
  await p.tick(1300);
  const share = paragraph(/share is the node/);
  check('the share note says a part can pass the whole', /for 93 of the 261 study drugs those shares add up to more than 1/.test(share) && /a part here can be larger than the whole/.test(share), share.slice(-150));

  // 6. The loading line's size.
  const q = await load({ loading: true });
  await q.tick(700);
  const loading = (q.text('#dash-root') || '').replace(/\s+/g, ' ');
  check('the loading line gives the real size', /Loading the graph files \(about 11 MB\)/.test(loading), (/Loading the graph files[^…]*/.exec(loading) || [''])[0]);
  check('and the old figure is gone', !/about 5 MB/.test(loading) && !/about 5 MB/.test(all), 'no "about 5 MB" anywhere');

  check('nothing faulted', p.errors.length === 0 && p.stray.length === 0 && q.errors.length === 0 && q.stray.length === 0, p.errors.slice(0, 2).join(' | ') || q.errors.slice(0, 2).join(' | ') || 'no faults');
  console.log(fails ? fails + ' failed' : 'all passed');
  process.exit(fails ? 1 : 0);
})();
