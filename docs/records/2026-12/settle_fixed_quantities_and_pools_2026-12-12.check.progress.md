# Progress log: substance check of settle_fixed_quantities_and_pools_2026-12-12 (passes SETTLE-FIXED and SETTLE-FIXED-REST)

Model: Fable 5.2 (claude-fable-5-2), named in the system prompt, checked at step 0. 12 December 2026.
Report: `settle_fixed_quantities_and_pools_2026-12-12.check.md`. Nothing else is edited.
Saved pages of the passes: `<scratchpad>/fable_queue_1212/SETTLE-FIXED_pages/` (A) and `SETTLE-FIXED-REST_pages/` (B).

## Log

- Step 0. Model checked (Fable 5.2). Read the record's header and section 0, the pass's progress log outline and the
  mechanical check's log (Opus; existence, quotations, pointers; support not judged). Next: read sections 1 to 8 in full.
- Step 1. Record read in full (sections 0 to 8, 1,131 lines). Arithmetic re-done by hand for F1 (0.719, 0.742, -0.556),
  F2 (0.182, 0.293 at h 0.19, 0.36), F3 (Boltzmann shares), F4 (243, 169), F5 sums (7.02, 10.73, shares 9%), F6 (1.818;
  0.84, 0.90), F7 (0.169, 0.67; C 0.28; tau 24.3, shifts 2.5/4.9/10.5), F8 (TSH slope 4.4 to 6.8 from the regression and
  the normal TSH range; ln5/ln300 = 0.28). All reproduce. One misreading found: Abi-Dargham's 9% and 19% are rises in
  availability, which equal l itself (availability is proportional to 1/(1+l)), so occupancy is 0.083 and 0.16, not 0.09
  and 0.19 with l 0.10 and 0.23. Next: re-read the sources conclusions rest on.
- Step 2. Re-read from the passes' saved pages (no new request): Spencer 1990 (A/B ce03997563dcb8dc), Leniger 2002
  (0791c0b4faf6702d), Leniger 2004 (6c49d396fed31f4f), Huang and Ferrell 1996 (2a066b2cda4dab5c), Gowans 2013
  (0b91c839695ba391), Avesar and Gulledge 2012 (6648e95f0510a168), Abi-Dargham 2000 (bcdc500e1b21efff), Petr 2015
  (da059a3e109725d6), Meller 1987 (fc880f1c983dbf17), Wilson and Kawaguchi 1996 and Tripathy 2015
  (pubmed_connector_metadata_batch1.json). Shown: Huang and Ferrell's 4-5 is the response of the third kinase of "a
  highly conserved series of three protein kinases" to the first's stimulus, a cascade of several edges; Leniger 2002's
  sulthiame and acetazolamide were at 1.0-1.5 mM and 0.5-1.0 mM; Wilson and Kawaguchi's -61 to -94 mV "varied among
  neurons" of one class (neostriatal spiny cells, in vivo); Tripathy's superclasses are clusters on biophysical
  properties after normalising for recording conditions, which the abstract says "can explain a substantial degree of
  the literature-reported biophysical variability observed within a neuron type".
- Step 3. Code read: `brain_expression_descriptors.CELL_CLASS_OF_CLUSTER_TYPE` (17 classes; `cortical_interneuron` is a
  class apart from `excitatory_neuron`; dopaminergic, noradrenergic, histaminergic classes exist);
  `brain_expression_weights.py` (a class weight is a gene's nCPM, the largest over the class's cluster types, divided by
  that gene's own top class plus a half-saturation: a per-gene scale); `tag_currency_metabolites.py` and
  `run_main_model.py:787` (`non_propagating_nodes` = currency flags: every outgoing edge, regulator edges included).
- Step 4. MEASUREMENT (read-only) on scratch graph H (`<scratchpad>/nax_edge_challenge_1208/chk_H`, build of 8 Dec 2026,
  not a release, not v5; measured 12 Dec 2026): 271 currency nodes; their out-edges 11,017 substrate_of, 1,688
  cofactor_of, 432 inhibits, 131 activates, 22 binds (the record's counts reproduce); tryptophan, arginine, carnitine
  cytosolic copies tagged, tyrosine not (reproduces). New: O2 `MAM02630c` activates `GENE:EGLN2` and `GENE:EGLN3` only,
  no edge to `GENE:EGLN1`; AMP `MAM01334c` activates PRKAA1/2, PRKAB1/2, PRKAG1, PRKAG3, none to `GENE:PRKAG2`; ADP
  `MAM01285c` has no edge to `RCT_1296024` or the K_ATP genes.
- Step 5. Repository: `grep -rli` over `configs/` finds no sulthiame/sultiame and no acetazolamide; topiramate and
  zonisamide are there. So of the three compounds of 1.4's cytosol bullet only topiramate is a study compound by this
  grep (configs only; not checked against a v5 compound list).
- Step 6. New reads, Europe PMC REST through `experiments/read_public_page.py`, 1 request a second, saved in
  `<scratchpad>/fable_queue_1212/CHECK-SETTLE-FIXED_pages/`: Ferezou et al. 2002, PMID 12196560, PMC6757992 (abstract;
  66fd265cf0cef8f7, 20:40:46Z): 5-HT3A "expressed selectively in a subset of GABAergic interneurons coexpressing
  cholecystokinin (CCK) and vasoactive intestinal peptide (VIP)", where "serotonin induced fast membrane potential
  depolarizations". Puig and Gulledge 2011, PMID 22076606, PMC3282112 (review, abstract; 5be5cd300454d27f, 20:41:12Z):
  5-HT1A, 5-HT2A and 5-HT3A receptors "are selectively expressed in distinct populations of pyramidal neurons and
  inhibitory interneurons". A search for sulthiame's therapeutic serum range (286acb31bca45f31, 20:41:30Z) returned no
  abstract that states it; the range is left unsourced in the report and said so.
- Step 7. Report written: `settle_fixed_quantities_and_pools_2026-12-12.check.md`. Five blocking, fourteen non-blocking.
- DONE, 12 December 2026. No stop: model stayed Fable 5.2; no reply was stopped.
