# Progress log: pass SETTLE-LOOPS (queue item 11), 12 December 2026

Record: `docs/records/2026-12/settle_loops_reversal_and_sign_2026-12-12.md`. Pass folder for saved third-party
pages (outside every worktree): `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/SETTLE-LOOPS_pages/`.
Model check: the system prompt names Fable 5.2 (`claude-fable-5-2`). Research pass, Fable only.

Questions: Q2 (complete losses in loops, A1), Q21 (rates, C1 to C3), Q6 (reversal, A3), Q5 (sign changes with
state, A2) of section 4 of `settle_point_as_decided_2026-12-08.md`.

## Log

1. 12 Dec 2026. Started. No predecessor log, record or saved pages for this pass were found (the pass folder was
   empty and no `settle_loops*` file existed). Next: read section 0, 1, 2, 4 of the settle-point analysis.
2. Read `settle_point_as_decided_2026-12-08.md` sections 0, 1a (A1 to A6), 1c (C1 to C7), 2 (table O1 to O16 and
   the additions list), 4 (Q1 to Q28) and 5; `_departures.md` D2, D7, D8, D12, D13, D14; `_open_choices.md` C4 and
   C13. Noted: the analysis is Opus work with no physiology asserted; A1's loop instance gives y_v = -1/(1 + e d);
   A3 turns on whether "reversal" means the net flux changes sign; C1 to C3 are about equal rates, folds and the
   midrange read. Next: decision rows 9.157, 9.167, 9.168, 9.170, 9.81, 9.118 and amendment item 37f.
3. Read `docs/open_decisions.md` rows 9.118 (line 238), 9.157 (267), 9.167 (277), 9.168 (278), 9.170 (280) and 9.81
   (201) in full. Noted for the questions: 9.167 rules saturation on the edge with sourced constants (K, S0), none at
   integrator nodes; 9.81 note (2) gives the Michaelis-Menten edge map f(x) = e x/(1 + (1 - e) x), f(-1) = -1; 9.168
   (unruled) lists "the reversible law" among the Fable questions for the operator table; 9.157 the root-finder;
   9.170 the learning criterion. Next: amendment item 37f, item 27, item 40 in `docs/preregistration.md`.
4. Read `docs/preregistration.md` item 27 (lines 2144-2191: `product_opposes`, the linearised v = k_f S - k_r P,
   "5,713 reversible Human-GEM reactions", resting direction "Human-GEM's nominal one", decision 4.10), 37f
   (3130-3165) and item 40 (4) to (6) (4030-4061). Noted: item 27's own text reads reversal as "the reaction runs
   backwards against its baseline", i.e. a negative rate deviation; whether the *net* flux changes sign is the
   A3 question. Next: the code (`linear_response_encoder.py` relations, graph build) and the pinned Human-GEM files.
5. Read the header docstring of `mechanistic_pathway_learning/models/linear_response_encoder.py` (lines 25-140):
   `substrate_of` (+1), `depletes_substrate` (derived, reaction -> substrate, -1), `product_of` (+1), `catalyzed_by`
   (+1), `product_opposes` (derived for reversible reactions, product -> reaction, -1); currency metabolites receive
   but do not send; carriers get no depletion edge.
6. Human-GEM pin. On this worktree (`551e61aa`) and on `origin/main` (`7b93828f`) `scripts/fetch_raw_sources.sh`
   still pins tag v2.0.1 (line 127), and `/home/user/perturbation-symptom-modules/data/raw/Human-GEM/model/` holds
   2.0.1 (yml metaData version 2.0.1). The v2.1.1 pin is on the held local branch `humangem-v211-ready` (its
   fetch script lines 138-145, five SHA-256). The copy at
   `/home/user/perturbation-symptom-modules/data/raw/_held_copies_2026-12-04/Human-GEM_worktree_copy/model/`
   is 2.1.1 and all five files match that branch's pinned SHA-256 (checked with sha256sum, 12 Dec 2026):
   xml dc0efd80..., yml daee00ca..., genes 3d56ce63..., metabolites 0b7509a3..., reactions fc24110e....
   So Q2 and Q6 read that copy, read-only. Next: `build_physiology_graph.py` (how reactions, reversibility,
   currency and carriers are read).
7. Read `mechanistic_pathway_learning/graph/build_physiology_graph.py` lines 95-108 and 167-238 and the header of
   `tag_currency_metabolites.py`: reactions come from cobra's reading of `Human-GEM.xml`; a reaction node carries
   `reversible = reaction.reversibility` (lower bound < 0 < upper bound), `is_transport` (more than one
   compartment), `gene_reaction_rule`; substrate/product edges follow the nominal stoichiometric direction;
   currency by a name list (charge-stripped) plus a degree rule, transmitters never currency. cobra 0.32.1 is
   installed. Next: the repository's own earlier records on these questions (nonlinearity inventory, timescale
   ordering, decision 4.10, 9.112), then the structural computation on Human-GEM v2.1.1.
8. Read the repository's earlier records: `docs/nonlinearity_inventory.md` (cases 1 to 10; case 2 partial agonism,
   case 8 multistability and oscillation: "The clock genes' CollecTRI edges are in the graph");
   `docs/records/2026-10/relation_timescale_ordering_2026-10-26.md` (Fable, head and limits);
   `docs/records/2026-10/fixed_point_against_pharmacological_steady_state.md` section 1.2 (rate table), whose status
   is "not evidence" by the owner's ruling of 27 October 2026, so it is not cited as evidence here.
9. Computation 1 (scripts and outputs copied beside the record in
   `docs/records/2026-12/settle_loops_reversal_and_sign_2026-12-12/`: `load_gem.py`, `loops.py`, `loops_output.txt`).
   Pinned Human-GEM v2.1.1 SBML (sha256 dc0efd80..., read with cobra 0.32.1, no corrections file applied): 8,374
   metabolites, 12,748 reactions, 2,870 genes. Currency by the repository's rule on Human-GEM alone: 257 metabolite
   nodes (49 names); carrier edges (rule "all") 1,781 of 54,325. Reactions: 5,668 flagged reversible, 4,646
   transport (2,694 reversible), 7,746 with a gene rule (3,360 single gene, 584 complex only, 3,673 isozymes, 129
   mixed). Gene-ruled reactions with at least one main substrate (so in at least one reaction-substrate loop):
   7,395 (3,774 of them lost with one gene); 9,092 loops on them, 15,592 on all reactions. Consumers of the
   substrate per loop: median 3, quartiles 2 and 13, maximum 79; 2,246 loops where the reaction is the substrate's
   only main consumer (1,276 of those lost with one gene). Reaction-product loops on reversible reactions: 4,961 on
   3,746 reactions. Named: PAH MAR08539; TH MAR06728, MAR08537; TPH MAR02119, MAR04537; DDC MAR06731, MAR04545; DBH
   MAR06741; GAD MAR04690; ABAT MAR04693 (reversible); ALDH5A1 MAR04285.
   Side finding: under the degree rule on Human-GEM v2.1.1 alone, cytosolic tryptophan MAM03089c sits exactly at
   the 0.995 cutoff (degree 143) and is tagged currency (also arginine, L-carnitine), so the tryptophan
   hydroxylase reactions have no main substrate in this reproduction. In the v0.4 release graph (history, Human-GEM
   2.0.1 plus other layers) MAM03089c is not currency (degree 162). Whether the v5 build tags it must be checked
   on the build; tryptophan is not on NEVER_CURRENCY_NAMES.
10. Computation 2 (`show_genes.py`, `genes_transport.txt`, `genes_enzymes.txt`). Reversibility flags in v2.1.1:
   flagged irreversible (bounds [0, 1000]): GABA transporters MAR04691, MAR09613 (SLC6A1, SLC6A11); dopamine and
   noradrenaline transporters MAR06733, MAR09614, MAR06242, MAR09615; serotonin transporter MAR06244; Na+/Ca2+
   exchanger MAR07630; glutamate transporters MAR04932, MAR05330; KCC2 MAR05990; NKCC1 MAR04956; GLS, GLUL, ACHE,
   MAOA reactions. Flagged reversible: LDH MAR04388; creatine kinase MAR04584, MAR08427; malate dehydrogenase
   MAR04139; adenylate kinase MAR04002, MAR04004; carbonic anhydrase MAR03955; MCT lactate MAR05998; GLUT
   MAR05029; ENT adenosine MAR05032; ABAT MAR04693; LAT exchanges MAR05080 and others.
   `configs/human_gem_corrections.csv` (83 lines) names none of the transporter ids above.
   Next: how releasers enter the graph (ChEMBL action types), then literature.
11. Read decision 9.127 (line 247, Fable passes of 8 and 9 November 2026) in full. It already covers transporter
   reversal: three curated efflux reactions `MAR_DOPAMINE_EFFLUX`, `MAR_NORADRENALINE_EFFLUX`,
   `MAR_SEROTONIN_EFFLUX` under `catalyzes_reverse_transport`; NCX `MAR07630` within a few mV of its reversal
   potential at rest; NKCC1, KCC2 and the EAATs do not reverse inside the registered state; VMAT2 does not reverse.
   It does not cover the GABA transporters (MAR04691, MAR09613), the equilibrative carriers, or near-equilibrium
   enzymes. Also read `map_drug_targets_to_graph_nodes.py` ACTION_TYPE_SIGN (RELEASING AGENT +1, PARTIAL AGONIST
   +0.5) and `experiments/audit_physiology.py` lines 38-42. So Q6 here adds the cases 9.127 leaves and does not
   repeat it.
12. History only (label set of release v0.4, `data/releases/v0.4/evidence_full`, not a graph measurement): its 142
   medications include vigabatrin, tiagabine, amphetamine, methamphetamine, buspirone, varenicline, levodopa,
   entacapone, valproate; its 1,513 genes include PAH, TH, TPH2, DDC, DBH, GCH1, ABAT, ALDH5A1, MAOA, COMT, SLC2A1,
   SLC6A8, GAMT, GATM, PER2, PER3, CRY1, NR3C1. The v5 label set may differ. Next: decision 4.10, then literature.
13. Literature, first batch (all through `experiments/read_public_page.py` on Europe PMC's REST service at one
   request a second; saved in the pass folder with address, time, SHA-256 in each `.txt.json`). Search records read
   (abstracts): Kacser and Burns 1981 PMID 7297851 (`ef7188ee4c8e2ca5.txt`); Small and Kacser 1993 PMIDs 8477732,
   8477733 (`00bbd3af4ec55512.txt`); Novak and Tyson 2008 PMID 18971947 (`f4f15279c832f0e2.txt`); Schwanhausser
   2011 PMID 21593866 (`4a1372a314e7efd5.txt`); Fornasiero 2018 PMID 30315172 (`c42c9b2b7a224cd5.txt`); Walker,
   Terry, Lightman 2010 PMID 20129987 (`3675dc3f2a11352e.txt`); Park 2016 PMID 27159581 (`833c59634d531b48.txt`);
   Wu, Wang, Richerson 2001 PMID 11306616 (`5cd5fff40c285407.txt`); Richerson and Wu 2003 PMID 12966170
   (`1a8d4f106f6de613.txt`); Savtchenko 2015 PMID 25798861 (`5223d79c53d9e328.txt`); Reed, Lieb, Nijhout 2010 PMID
   20414900 (`3bb4011ee1cadec0.txt`); Bezprozvanny 1991 PMID 1648178 (`2051d0578ceac509.txt`); Burris 2002 PMID
   12065741 (`d439ef054a6f6385.txt`).
   Full-text XML read: Fornasiero PMC6185916 (`9706a1ae55a0e3c1.txt`), Walker PMC2871854 (`ae32b4ca08627b2d.txt`),
   Savtchenko PMC4374149 (`1f8c1b8867f70933.txt`). Europe PMC's fullTextXML answered 500 (twice, 20 s apart; 502
   once for PMC1214416) for PMC2796343, PMC4912430, PMC6762542, PMC1214416: transient by the rule, and the second
   source tried is the PubMed connector's full-text tool (a permitted route). Kacser and Burns: "The effect of
   making a large change in enzyme activity therefore usually results in only a negligible change in flux. A
   reduction to 50% activity in the heterozygote ... is therefore not expected to be detectable in the phenotype."
   Small and Kacser 1 (abstract): a "deviation index, D" with "a direct relationship between deviation indices and
   flux control coefficients" for an unbranched chain under "simplifying kinetic assumptions". Novak and Tyson
   (abstract): "four general requirements for biochemical oscillations: negative feedback, time delay, sufficient
   'nonlinearity' of the reaction kinetics and proper balancing of the timescales of opposing chemical reactions."
   Next: full texts by the PubMed connector; the rest of the abstracts.
14. Full texts by the PubMed connector (saved in the pass folder as `pubmed_fulltext_<PMC>_*.json.txt` with a
   `.json` beside each): Novak and Tyson 2008 PMC2796343 (read: "oscillations are impossible in a two-component
   negative feedback loop"; "a negative feedback loop with at least three components, and a combination of short
   positive and negative feedback loops"; "Estimating the time delay for transcription and translation to be about
   20 min, we predict that, in order for the negative feedback loop to oscillate, the time scale for protein
   degradation must be < 10 min"; Table 1 periods: glycolysis 2 min, Ca2+/IP3 > 1 s, NF-kB about 2 h, p53 5 h);
   Park 2016 PMC4912430 (read: near-equilibrium glycolytic steps "during gluconeogenesis, flip their direction of
   net flux"; PFK dG -13 to -25 kJ/mol, back flux < 0.7% of forward; pyruvate kinase 2% to 20%; "metabolite
   concentration exceeding K_m for roughly two-thirds of sites" in E. coli, yeast and the iBMK cell line; a drop
   of 0.3 kJ/mol is "a forward-to-backward flux ratio of roughly 10 to 9"). Wu, Wang, Richerson 2001 PMC6762542:
   PMC sent no full text; the abstract was read (vigabatrin 0.05 to 100 uM gives a leak current blocked by
   bicuculline and by the transporter antagonist SKF-89976a; "the GABA transporter normally operates near its
   equilibrium and can be easily induced to reverse by an increase in cytosolic [GABA] or mild depolarization").
15. Abstracts read, second and third batches (Europe PMC records in the pass folder): Richerson and Wu 2003 PMID
   12966170 (`1a8d4f106f6de613.txt`); Savtchenko 2015 (against sustained GAT-1 efflux during network activity);
   Reed 2010 (substrate inhibition of tyrosine hydroxylase, acetylcholinesterase, PFK); Bezprozvanny 1991 (IP3R
   open probability bell-shaped in Ca2+, maximum at 0.2 uM); Burris 2002 (aripiprazole efficacy 25% to 90% of
   dopamine's with receptor reserve; agonist in hypo-, antagonist in hyperdopaminergic models); Kikuchi 1995 PMID
   7616416 (`d27d19ccee31e786.txt`); Rollema 2007 PMID 17157884 (`25f9e3e75c82e6aa.txt`; varenicline 45% of
   nicotine's efficacy, attenuates nicotine-evoked release to its own level); Machler 2016 PMID 26698914
   (`493b6d9b148f468c.txt`; lactate gradient astrocyte to neuron); Wu 2007 PMID 18054861 (`7f34ba9b6bf52472.txt`;
   GAT-1 reversal potential near rest); Petroff 1996 PMID 8628502 (`d48e9802d3808165.txt`; brain GABA twofold on
   vigabatrin 3 to 4 g/d, no further rise at 6 g/d); Badawy and Williams 1982 PMID 6127072 and Quinsey 1998 PMID
   9798939 (`937b7fd2cebf6b3b.txt`); Vijayraghavan 2007 PMID 17277774 (`57a1c275da189666.txt`); Li 2012 PMID
   22428012 (`af14746086b3382e.txt`; lithium lengthens circadian period); Ferrell 2002 PMID 11891111
   (`c93a8f7d5432f2be.txt`); Urakubo 2014 PMID 24655517 (`96e577a5a9103039.txt`; CaMKII hysteresis in vitro);
   Takahashi 2017 PMID 27990019 (`2e4d9ebc17d381bb.txt`); Kaila 2014 PMID 25234263 (abstract has no numbers).
   No abstract in the record: Griffith 1968 PMID 5727239; Wallimann 1992 PMID 1731757 (not relied on). No record
   found: Thron 1991 on the secant condition (Europe PMC; not relied on, the condition is derived in the record).
   Next: rates sources with numbers (mRNA decay; Fornasiero and Walker full texts), serotonin/catecholamine
   precursor saturation, creatine kinase direction, then the derivation checks.
16. Fourth batch. Abstracts: Fernstrom and Fernstrom 2007 PMID 17513421 (`585b728aa2c68b4a.txt`: serotonin and
   catecholamine synthesis "sensitive to local substrate concentrations, particularly in the ranges normally found
   in vivo"; tyrosine hydroxylase "the rate-limiting step"; "Unlike Tyr, Phe does not demonstrate substrate
   inhibition"); Fernstrom 2013 PMID 22677921 (`738031800893afcc.txt`); Sharova 2009 PMID 19001483
   (`3e3d3c35b6ff6ced.txt`: mRNA "Median estimated half-life was 7.1 h", fewer than 100 genes under 1 h, mouse ES
   cells); Wallimann 2011 PMID 21448658 (`483cfb14b4a5165a.txt`); Lovatt 2012 PMID 22421436
   (`20f4a51b8becc5f9.txt`, not used). Full texts: Sharova PMC2644350 (`3a64cb1cea1bd71c.txt`, not mined further);
   Wallimann 2011 PMC3080659 (`d28f4702ba6e4e4b.txt`: "At these subcellular sites, CK reactions may run in
   different (forward or backward) directions, but on the global cellular or organ level the CK system appears to
   be as if in equilibrium"). Extracted from full texts saved earlier: Fornasiero 2018 (mouse brain proteome
   "median lifetime of 8.12 days and an average of 10.7 days"; cortex lifetimes "from ~1 day to several hundred
   days, albeit most were between 3 and 13 days"); Walker 2010 (ultradian "interpulse interval range between 47.2
   and 54.6 min"; pulses "occur in response to a constant level of CRH drive"; model delays 9.4 to 15 min);
   Savtchenko 2015 (independent laboratory: "under baseline conditions transporters are near equilibrium"; their
   finding is that GAT-1 does not reverse during network activity).
17. Computation 3: `derivation_checks.py` and `derivation_checks_output.txt` beside the record (K1 to K7). K1: for a
   linear unbranched chain the exact flux response to an enzyme change x is C x / (1 + (1 - C) x), C the control
   coefficient: -1 at a complete loss whatever C. K2: the encoder's loop gives C = 1 / (1 + e d). K3: mass balance
   at a pool. K4: a two-node negative loop is stable at any gain and rates; negative ring bounds sec(pi/n)^n (8, 4,
   2.885, 1.884 for 3, 4, 5, 8 nodes); 24.2 at rates 1, 1, 10; positive rings unstable exactly above gain 1 at any
   rates; the parity of unstable directions never changed with rates in 20,000 random cases (701 verdicts did).
   A first version of the last check counted "the leading unstable mode is real" and was wrong as a test of the
   claim (two real unstable modes can follow an oscillatory crossing); replaced by the parity count. K5: rho,
   elasticities and the product rise that reverses a step, at Park 2016's free energies. K6: partial agonist sign
   = sign(eps - tone). K7: two opposing saturating edges from one source give a non-monotone sum; the product of
   the two edge maps is the exact substrate-inhibition law.
   Next: three repository checks (chloride in the membrane-potential build; tyrosine `inhibits` rows; clock and
   HPA loops in the v0.4 graph as history), then write the record.
18. Repository checks. (a) `mechanistic_pathway_learning/graph/membrane_potential.py` header: registered rest
   V_m -72.6 mV, E_K -95.1 mV, E_Cl -83.8 mV (Dusterwald et al. 2018, as the module cites it; not re-read here).
   Decision 9.112 (line 232): conductance edges into `VM_c` take sign sign(E_i - V_rest) and weight
   g_i |E_i - V_rest| / g_total; the GABA_A term's driving force is 11.3 mV. So the sign of a chloride
   conductance's effect is fixed at rest. (b) `configs/brenda_metabolite_enzyme_regulation.csv`: the tyrosine
   hydroxylase rows (P07101) hold `inhibits` for dopamine, adrenaline, dihydrobiopterin and others, none for
   tyrosine (MAM03101). (c) History, release v0.4 `graph_full` (built 6 October 2026, Human-GEM 2.0.1, 33,964
   nodes; not the current graph): clock loop present as two-node loops (BMAL1 activates PER1, PER1 inhibits BMAL1,
   OmniPath) and CollecTRI edges; HPA: NR3C1 -| CRH and POMC, CRH -> POMC -> MC2R; p53/MDM2 and NF-kB/IkB two-node
   loops. (d) `label_genes.py` (history: v0.4 label genes against Human-GEM v2.1.1): 459 of 1,513 label genes have
   a Human-GEM reaction; 229 lose at least one reaction outright (879 reactions, 836 in a reaction-substrate loop,
   227 flagged reversible).
19. Added K8 to `derivation_checks.py`: three-node negative ring threshold (k1+k2)(k2+k3)(k3+k1)/(k1 k2 k3),
   checked by bisection (8; 24.2; 122.2 at 1, 10, 100; 1.04e4 at 1, 27, 1e4).
20. Literature and computation finished for this pass. Not done, and said so in the record: no full text of Small
   and Kacser 1993, Kacser and Burns 1981, Griffith 1968 (abstract or less); no flux shares or resting directions
   per reaction; no count of negative cycles on a v5 graph (none exists). Next: write the record, section by
   section.
21. Record written through section 2 (header, section 0 brief, section 1 what was read, section 2 Q2). Next:
   section 3 (Q21), 4 (Q6), 5 (Q5), 6 (options and owner questions), 7 (found on the way), 8 (works relied on).
22. Record written through section 5 (Q21 in section 3, Q6 in section 4, Q5 in section 5). Re-read every quotation
   against the saved copy as it was written and corrected seven (dash and minus characters, a formula set out of
   quotation marks, a table cell paraphrased rather than quoted, one inference marked as one). Next: section 6
   (options and owner questions), 7 (found on the way), 8 (works relied on), then a mechanical quotation check.
23. Record finished: sections 6 (options L1 to L4, R1 to R6, V1 to V5, S1 to S5; ten owner questions), 7 (seven
   things found on the way), 8 (30 works relied on, with identifiers and the copy read), 9 (status).
   `check_quotations.py` (beside the record) found every quotation of 20 characters or more in a saved page or a
   repository file except the sentence quoted from this pass's own brief; on the way it caught the Wu 2001
   quotation carrying the PubMed connector's symbols, which was changed to Europe PMC's rendering, the copy saved.
   The avoided word occurs only inside two file names. The pass folder holds 44 saved pages, each with a `.json`
   of address, time and SHA-256. Edited nothing outside the record, this log, the folder beside them and the pass
   folder; no commit.
   **Finished, 12 December 2026.** Owed next (not this pass): Opus bib entries and licences for section 8;
   registration of the record in `configs/documentation_registry.json` before any commit; a check pass.
24. Correction to step 23: the pass folder holds 42 saved pages (84 files with their `.json`), not 44. Noted also:
   the session's snapshot commits (`436cf068`, `3139d1aa`) carried this record's files while the pass ran; the
   pass itself made no commit, and the code and decisions it read were at `551e61aa`, as the record's header says.
