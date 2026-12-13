# Progress log: pass DEPL (depletes_substrate and the extracellular sodium pool), 12 December 2026

Model named by the system prompt: Fable 5.2 (claude-fable-5-2). Checked before anything else.
Record: `docs/records/2026-12/depletes_substrate_extracellular_sodium_2026-12-12.md`. Saved pages: the pass folder
`<scratchpad>/fable_queue_1212/DEPL_pages/` (outside git).

1. Read `<scratchpad>/nax_edge_challenge_1208/trace.md` lines 36-160 (T1, T2) and `trace.check.md` lines 24-60, 107,
   125-140. Showed: MAR_NAX_SODIUM -depletes_substrate(-1, weight 1)-> NEURON_MAM02519e -substrate_of(+1)-> 16 sodium
   pores on H (corrected list: three AMPA and one kainate), each with a positive conductance edge into VM_c; the
   depletion route is 93% (F) / 99% (H) of the first-order normalised product; NEURON_MAM02519e has no edge into VM_c
   itself (weight 0). Carrier mask does not remove the route. Next: preregistration near line 2240 and the code.
2. Read `docs/preregistration.md` lines 2215-2260 (item 32b: a derived relation keeps demand 1; item 32c: "A derived
   relation inherits its parent edge's weight, each being the same physical edge read in the other direction").
3. Read `mechanistic_pathway_learning/models/linear_response_encoder.py` lines 25-75 (module docstring: why the
   depletion edge exists, why carriers get none: "A carrier pool is recycled ... so one consumer slowing down barely
   moves the pool"), 180-195, 1210-1300 (`expanded_adjacency_entries`: for every non-carrier `substrate_of` edge
   metabolite -> reaction, an entry reaction -> metabolite, sign -1, weight = the substrate edge's weight; edges leaving
   a non-propagating (currency) node are dropped, edges entering one are kept).
4. Read `mechanistic_pathway_learning/graph/reactome_import.py` lines 107-192, 515-535, 800-830: pools are
   Na+ c/e, K+ c/e, Cl- c/e, Ca2+ c and four organelle Ca2+ stores; the extracellular Na+ and Cl- pools are added by the
   computed builds (`POOLS_ADDED_BY_THE_COMPUTED_BUILD`); the three extracellular pools take weight 0 into VM_c under
   `pores_and_clamped_pools`.
5. Measurement (read-only, python -I on the Opus pass's scratch graph H:
   `<scratchpad>/nax_edge_challenge_1208/chk_H/{edges,nodes}.parquet`, hybrid scratch build at head `4c764622`, built
   8 December 2026, option (c), not a release; 36,896 nodes, 261,059 stored edges). NEURON_MAM02519e: entering stored
   edges 338 changes_ion_pool (321 of sign -1, 17 of +1) + 1 product_of; leaving 28 substrate_of (16 of the 28 targets
   have a conductance edge into VM_c; MAR_NAX_SODIUM is one of the 12 without, at option (c)). So 28 derived depletion
   entries enter it, each sign -1 weight 1; divisor under total_in_degree 339 + 28 = 367. NEURON_MAM02200e (K+ e):
   entering 18 product_of + 10 changes_ion_pool, leaving 7 substrate_of + 1 inhibits (RCT_210420), so 7 depletion
   entries. NEURON_MAM01442e (Cl- e): no substrate_of out, so no depletion entry. Non-pool extracellular metabolites
   (compartment e): 1,686, of them 1,644 non-currency, 1,637 with at least one substrate_of edge (3,854 edges); 42
   currency ones (1,110 substrate_of edges) receive depletion entries and pass nothing on.
   Next: registered normalisation, option (b) worktree, decision 9.157, item 37a.
6. Read `configs/registered_rules.json` (`normalisation` = `forward_cone`), decision 9.157 (the steady state is solved
   by a root-finder from rest; contraction 0.9), preregistration items 7 ("It goes to a fixed point to simulate steady
   state"; perturbation held on), 40 (a gene perturbation is lifelong, read at the steady state; a medication's exposure
   ramp is taken as slow against settling), 37a's Nax amendments (option (b), 8 December 2026).
7. Read option (b) worktree `agent-abd4b2171043eaba3` (HEAD `2605bdda`): `experiments/build_neuronal_graph_variant.py`
   lines 194-249 (MAR_NAX_SODIUM takes the sodium-only unit, flagged); the encoder's depletion block is the same code
   (its line 1054). So under (b) every one of the 17 sodium pores on NEURON_MAM02519e that has a conductance edge is
   both a source and a target of the depletion route.
8. Read `mechanistic_pathway_learning/graph/membrane_potential.py` lines 40-100 and
   `docs/records/2026-11/extracellular_pool_sensitivities_2026-11-07.md` (sections 1, 5, 6, 7): the project already set
   the three extracellular pools' edges into VM_c to 0 on the reservoir argument (decision 9.112 / item 37), with the
   stated gap (ii): "for Na+_o and Cl-_o the 0 rests on the blood-brain-barrier route that the models omit and the
   anchors document only for K+". This pass's D1/D2 bear on that gap. Next: literature (PubMed connector first).
9. PubMed connector, abstracts read 12 December 2026 (saved copies to follow from Europe PMC in step 10):
   - Dietzel, Heinemann, Hofmeier, Lux 1982, Exp Brain Res 46:73, PMID 6279427, doi 10.1007/BF00238100 (cat sensorimotor
     cortex, ion-selective microelectrodes): "In all cortical layers [Na+]o initially decreased by 4-7 mM", later rises
     of 2-6 mM below 600 um, during repetitive stimulation and self-sustained afterdischarges.
   - Dietzel and Heinemann 1986, Ann N Y Acad Sci 481:72, PMID 3468867: "[K+] to a ceiling value of 10 mM ... concomitant
     with decreases in the Na+ concentration of similar magnitude"; ECS shrinks about 30%.
   - Lux, Heinemann, Dietzel 1986, Adv Neurol 44:619, PMID 3518349 (review; no DOI in PubMed): the current loop in the
     ECS "is predominantly carried by Na and Cl, the majority ions".
   - Hansen and Zeuthen 1981, Acta Physiol Scand 113:437, PMID 7348028 (rat cortex): spreading depression and ischaemia,
     "[K+]e ... to 55 mM, whereas [Na+]e rapidly decreased to 60 mM"; before that "[K+]e from 3 to approximately 10 mM
     ... but only small changes of the other ion concentrations".
   - Somjen 2002, Neuroscientist 8:254, PMID 12061505 (review): "In normally functioning brain tissue, the fluctuations
     in ion levels are limited, but intense neuronal excitation causes [K+]o to rise and [Na+]o, [Ca2+]o to fall."
   - Rasmussen, O'Donnell, Ding, Nedergaard 2020, Prog Neurobiol 193:101802, PMID 32413398, PMC7331944 (review): state-
     dependent interstitial K+, Ca2+, Mg2+; abstract does not name Na+.
   - Hladky and Barrand 2016, Fluids Barriers CNS 13:19, PMID 27799072, PMC5508927 (review): "At the blood-brain barrier
     Na+ tracer influx into the brain substantially exceeds any possible net flux."; the BBB "is the most important
     interface for maintaining interstitial fluid (ISF) K+ concentration within tight limits".
   Next: save Europe PMC copies; read the full texts of PMC5508927 and PMC7331944 for Na+ in ISF/CSF.
10. Europe PMC REST records saved with `experiments/read_public_page.py` into the pass folder (address, time, SHA-256 in
    the `.json` beside each): PMID 6279427 -> `24cdb34fb7b07153.txt`; 3468867 -> `0327f9f029d40878.txt`; 3518349 ->
    `858e7c99e636f48a.txt`; 7348028 -> `04e59b33cea64d15.txt`; 12061505 -> `d6e9fbac52d2bd8e.txt`; the rest and the two
    full-text XMLs still fetching (the reader paces the host).
11. Consensus search (three queries, 12 December 2026), found: Attwell and Iles 1979 Proc R Soc B (doi
    10.1098/rspb.1979.0095; predicted cleft Na+ depletion at the frog endplate and the cat Ia synapse); Jaeger and
    Tveito 2026 PLoS Comput Biol (doi 10.1371/journal.pcbi.1014341; PNP model of the cleft, "local Na+ depletion",
    difference in AMPA current "modest"); Raimondo et al. 2015 Front Cell Neurosci (doi 10.3389/fncel.2015.00419, in the
    project's bib as `raimondo2015ion`; "peak reduction in [Na+]e of approximately 4-7 mM ... (Dietzel et al., 1982)",
    without volume correction); Reiffurth et al. 2023 Anesthesiology (doi 10.1097/aln.0000000000004553; rat cortical
    slices, ion-selective microelectrodes, 3% isoflurane: [Na+]o 153.4 -> 145.2 mM, [K+]o 3.0 -> 3.9 mM); Lyckenvik et
    al. 2025 Brain Commun (doi 10.1093/braincomms/fcaf201; human paired CSF and serum, n = 42: CSF Na+ +5% over serum,
    "Na+ and Ca2+ displayed moderate associations with serum levels"); Haack et al. 2015 JoVE (Na+-selective
    microelectrodes in slices). Quotations from the Consensus result text are to be checked against a second rendering
    before they are relied on. Section 1 of the record written. Next: full texts (Hladky and Barrand; Raimondo; Jaeger
    and Tveito; Lyckenvik), then D1.
12. Saved (Europe PMC, `read_public_page.py`): PMID 32413398 record -> `00f25e55...txt` (see its `.json`); 27799072 record
    -> `4417dd25271294a6.txt`; full text XML of PMC7331944 (Rasmussen 2020) -> `853eefc76e82a1c5.txt` (derived plain text
    `rasmussen2020_PMC7331944_text_derived.txt`); full text XML of PMC5508927 (Hladky and Barrand 2016) ->
    `1948074646df0dd6.txt` after one timeout (transient, same address retried after 40 s), derived text
    `hladky2016_PMC5508927_text_derived.txt`; DOI lookup -> `49bad13f76dccf97.txt` (PMCIDs: Jaeger and Tveito
    PMC13235942, PMID 42207852; Lyckenvik PMC12129886, PMID 40462862; Raimondo PMC4612498, PMID 26539081; Haack
    PMC4692589, PMID 26381747; Reiffurth PMID 36893015, not open access; Attwell and Iles PMID 42066, not open access).
    What they showed. Rasmussen 2020 full text: no sentence gives a state-dependent change of interstitial Na+ (its
    dynamic ions are K+, Ca2+, Mg2+, H+). Hladky and Barrand 2016 full text: "Cserr et al. measured the rate of Na+
    efflux after injecting 22Na+ into the parenchyma of rats, and found a rate constant of 0.43 h-1"; Davson and Welch's
    PS product for Na+ influx 0.074 cm3 h-1 g-1; Smith and Rapoport's transfer constant k_BBB = 2e-5 s-1; "The
    blood-brain barrier also plays the principal role in long-term regulation of the ionic composition of ISF".
13. PubMed connector abstracts: Smith and Rapoport 1986, J Neurochem 46:1732, PMID 3084708 (rat; cerebrovascular
    permeability 1.4e-7 cm/s for 22Na, 13.5e-7 for 42K); Verbalis and Gullans 1991, Brain Res 567:274, PMID 1817731
    (rat, 2-14 d hyponatraemia: "Brain Na+, K+ and Cl- ... decreased markedly by 2 d of hyponatremia, and ... remained
    at these reduced levels"). Next: full texts of Jaeger and Tveito, Lyckenvik, Raimondo (fetching); then write D1-D4.
14. Saved (Europe PMC): full text XML PMC13235942 (Jaeger and Tveito 2026) -> `855ba4e88a98a5a5.txt`; PMC12129886
    (Lyckenvik 2025) -> `4e23540de586963c.txt`; PMC4612498 (Raimondo 2015) -> `b30c0c5932dbc705.txt` after one timeout
    (transient; same address retried); abstract records PMID 42066 -> `3fba5fe3b75549bc.txt`, 36893015 ->
    `d39887c415688e0b.txt`, 3084708 -> `2253a6b726b44774.txt`, 1817731 -> `c5a67c638c700132.txt`, 40462862 ->
    `242baeef27c42461.txt`. Derived plain texts `*_text_derived.txt` beside them (tags stripped by this pass; quotations
    are to be checked against the XML, where "Na +" is "Na+").
    What they showed. Jaeger and Tveito: "this results in a local Na+ depletion in the center of the synaptic cleft";
    "the peak current computed using the PNP model is approximately 5% more negative than in the D model"; their bath
    Na+ is 100 mM; the size of the depletion is in figures only, not read. Lyckenvik: CSF Na+ 147 (146-149) mmol/l
    against serum 140 (138-141); CSF:serum 1.05; Na+ "moderate correlations" with serum, "significant only before
    adjusting for multiple comparisons". Raimondo: "peak reduction in [Na+]e of approximately 4-7 mM ... Dietzel et
    al." (so not independent of Dietzel 1982), "Without this volume contraction ... the reduction in [Na+]e would be
    expected to be greater". Attwell and Iles abstract: "At the cat Ia synapse, the synaptic current is predicted to
    deplete a significant fraction of the available extracellular sodium ions" (a prediction, not a measurement).
    Reiffurth abstract: "lowered extracellular sodium (153.4 +- 0.8 vs. 145.2 +- 6.0 mM; P < 0.001; n = 28)" with
    Na+/K+-ATPase activity "markedly reduced ... (greater than 25%)".
15. Measurement for D4 (H, read-only): Human-GEM extracellular currency ions receive depletion entries and pass nothing
    on (MAM02519e Na+ 510 substrate edges, MAM02039e H+ 337, MAM01413e Ca2+ 18, MAM02144e Cl- 10, MAM02046e HCO3- 7,
    MAM02200e K+ 6, MAM01371e ATP 4, MAM02482e Mg2+ 3); `MAM01442e` "chloride" is NOT flagged currency on H and has 72
    substrate edges; extracellular transmitters are ordinary propagating metabolites (glycine 33, glutamate 16,
    serotonin 14, acetylcholine 12, dopamine 12, histamine 10, noradrenaline 9, adenosine 7). Cytosolic pools: Na+ c 3,
    K+ c 22, Ca2+ c 11, Cl- c 0 substrate edges; stores r 3, m 2, i 2, l 2.
    Next: write D1-D4, the works list and the owner questions.
16. Record written: sections 1 (code), 2 (D1), 3 (D2), 4 (D3), 5 (D4), 6 (works, copies, failures), 7 (owner questions).
    Remaining: a read-through for the wording rule and for numbers.
17. Read-through done: line references corrected (prereg 2256-2257; docstring 54-56), the Lyckenvik values labelled as
    Table 1, all 42 participants. Status: done. Not done by this pass, by its brief: licence verification, bib entries,
    the mechanical quotation check, any decision row. Owed next (the session): show the owner section 7's questions.
