# Build log: the structural parts of amendment item 37a (4 December 2026)

The working log of the engineering session that builds the structural parts of amendment item 37a
(`docs/preregistration.md`, item 37a) into the `pores_and_clamped_pools` path of the membrane-potential build. Kept
under the owner's rule of 18 November 2026 that a pass keeps its work on disk; appended after every read, build step
and test run. Engineering only: interpreting a source is research and is not done here. The population weights wait on
value `[P 1]` (the same-pore table and the population list), which is not filled, so no weight that needs it is
changed. Where 37a leaves a structural choice open, or a piece depends on an `[R n]` or `[P n]`, the piece is stopped
and listed, not built.

Worktree `.claude/worktrees/agent-abd4b2171043eaba3`, branch `worktree-agent-abd4b2171043eaba3`, started from `main`
at `5461e1d`. Not pushed. Another agent is switching the registered `membrane_potential_build` to
`pores_and_clamped_pools` (decision 9.112) in `configs/registered_rules.json` and `scripts/rebuild_data_layer.sh`;
this session does not edit those two files, nor `docs/open_decisions.md`, `docs/preregistration.md` or the study
sheet.

## Log

- 2026-12-04, step 1. Read item 37a of `docs/preregistration.md` (lines 2835 to 2873) and the 37a section of
  `docs/drafts/item37_pass_checks_for_the_owner_2026-11-28.md` (lines 24 to 110): [P 1] is not filled; the checks
  leave open ANO1/ANO2 (three populations or two), the kainate editing direction's reaction, TRPV5/TRPV6, Kir6.1's
  reason, K_ATP co-assembly, and 47 against 52 populations. Next: read the code the inventory names
  (`mechanistic_pathway_learning/graph/membrane_potential.py`, `experiments/build_neuronal_graph_variant.py`,
  `mechanistic_pathway_learning/graph/reactome_import.py`).
- 2026-12-04, step 2. Read the code: `mechanistic_pathway_learning/graph/membrane_potential.py` (the class table,
  `MIXED_PORE_GENE_PREFIXES`, and the comment at lines 410-446 on the first-catalyst choice and SCN7A),
  `mechanistic_pathway_learning/graph/reactome_import.py` (`import_reactome_layer`; the class choice is at lines
  694-696, `next(... for gene in sorted(catalyst_genes) ...)`), `experiments/build_neuronal_graph_variant.py`
  (`REACTOME_ENTITY_MEMBERS_REMOVED`, its "Owed and not here" comment at lines 127-129, `CURATED_REACTIONS`),
  `tests/test_reactome_import.py` and `tests/test_mixed_pore_weights.py`; the rulings draft
  `docs/item37_rulings_draft_2026-11-13.md` sections 1 to 12; the 37a check record
  `docs/records/2026-11/item37a_pass_check_2026-11-28.md` sections 1 to 3. Found: no Reactome export and no built
  graph are on this machine (`data/raw` holds no `reactome` directory; no `graph_*` directory exists), and the check
  record says Reactome's content service refused the reader by its robots file on 28 November 2026, with the owner's
  word on a build-time fetch still asked for. So no Reactome entity id that the repository does not already record can
  be read here, and nothing can be measured on v5. Human-GEM is on disk: `MAR06534` is catalysed by SLC26A2, SLC26A7,
  SLC26A8 and SLC26A9 (1 Cl- in, 2 HCO3- out), and `MAR05433` (K+ out) by (ABCC8 and KCNJ8) or (ABCC9 and KCNJ8) or
  (ABCC8 and KCNJ11) or (ABCC9 and KCNJ11), both read from `data/raw/Human-GEM/model/Human-GEM.xml` and `genes.tsv`
  and matching the record's section 2.2. Next: write the plan below and start on the class rule.

### Plan, 4 December 2026 (step 2)

Against 37a as registered (the registration governs over the inventory):

- 37a (i), build: the class choice by the first catalyst in sorted order is replaced by the set of classes the
  catalysts assemble, read from the existing gene-to-class table (`MIXED_PORE_GENE_PREFIXES`, checked by a Fable pass
  on 9 November 2026). One class: the reaction takes it, which is what the sorted choice gave whenever one class was
  present. Two or more with no split row: no conductance edge, and the reaction is listed in the summary (the
  existing pattern for a pore the build cannot classify), never one class picked by order. Recorded as a limit: a
  class "assembles" here when one of its subunits is a catalyst; an obligate-partner test (GluN1 with a GluN2) is not
  in 37a and no table of defining subunits exists, so it is listed as open, not built.
- 37a (ii), build the mechanism: a split table (`reaction_splits`) whose rows name each population node and the
  catalysts that assemble it, applied under `pores_and_clamped_pools` alone. Built for reactions catalysed by gene
  nodes directly (curated and Human-GEM). Stopped for Reactome reactions, whose catalysis runs through an entity node
  that binding reactions form: 37a does not say whether a split node takes child entities, direct gene catalysis or
  the parent entity, nor what happens to the binding route, and the entity structure is on the export this machine
  does not hold.
- 37a (v), rows built: SCN7A out of `MAR_SODIUM_LEAK` (curated); `MAR06534` into a chloride pore node and the carrier
  node; `MAR05433`'s Kir6.1 and Kir6.2 populations (Human-GEM). The anoctamin removal from `RCT_2684901` by a
  reaction-keyed table resolved to the catalyst entity at import time, refusing when that entity is used by any other
  reaction. Stopped: the alpha-7 split of `RCT_629595`, the TRP split of `RCT_3295579`, ANO1, ANO2 and ANO6 as three
  populations, the two Reactome K_ATP reactions (Reactome entity splits, above; the TRP populations are the
  population list, `[P 1]`; CHRNA7's override is a curated value, research); the six Kir2, Kir4 and Kir5 genes
  (neither the genes nor the GIRK entity is recorded in the repository).
- 37a (vi), build: SLC26A8 and SLC26A2 excluded from the pore test as carriers by functional description, under
  `pores_and_clamped_pools`.
- Weights: every node keeps the build's per-node rule (one unit of its class or ion); a node a split adds takes that
  rule too, and the merging of units across the reactions of one population (the same-pore table, 37a (iv) and
  (vii)) waits on `[P 1]`, marked in code. Nothing applies under the other three builds.
- 2026-12-04, step 3. Built, with tests (`tests/test_item37a_structure.py`, 30 tests; the four importer and report
  test files pass, 153 and 2 skipped):
  - `graph/membrane_potential.mixed_pore_classes_assembled` (37a (i)); `graph/reactome_import.import_reactome_layer`
    reads it in place of the sorted first-catalyst choice. A reaction assembling two or more classes with no split row
    takes no conductance edge and is listed (`pores_assembling_several_classes`); one class beside pore catalysts of
    no class keeps that class and is listed (`classes_assembled_beside_unclassed_pore_catalysts`). A deleted
    reaction (one the curated set replaces) is no longer read in the electrical pass, which would otherwise have
    listed MAR01527 as assembling three classes; its edges were refused before as now, so no graph changes.
  - `PopulationNode`, `ReactionSplit`, `validate_reaction_splits` and the `reaction_splits` argument (37a (ii), (v)),
    for curated and Human-GEM reactions; a Reactome row is refused with the reason. A Human-GEM population node takes a
    copy of the reaction's edges less the catalysis of genes that do not assemble it and, with `ions_kept`, less the
    participants it does not carry; its gene rule is restricted to the alternatives its catalysts carry out
    (`restrict_gene_rule`), because the cell-class weights and brain descriptors of a reaction are evaluated from
    that rule (`graph/brain_expression_weights.node_cell_class_weights`), and its brain expression is the largest
    over its catalysts, the rule `propagate_brain_expression_to_reactions` states for a reaction (that function
    gives no reaction a value, decision 9.169; see step 11). CHOICE: a population with no
    class of its own (Nax) is given a class by its row (`pore_class`) so that its weight stays as it was.
  - `pore_test_carriers` (37a (vi)) and `reaction_catalysts_removed` (37a (v), resolved to the catalyst entity at
    import, refused when the entity takes part in another reaction).
  - Rows in `experiments/build_neuronal_graph_variant.py`: `POPULATION_SPLITS` (MAR_SODIUM_LEAK, MAR06534,
    MAR05433), `PORE_TEST_CARRIERS` (SLC26A8, SLC26A2), `REACTOME_REACTION_CATALYSTS_REMOVED` (ANO3, ANO4, ANO5, ANO7,
    ANO8, ANO9, ANO10 from RCT_2684901), each with the ruling and record it rests on. All read under
    `pores_and_clamped_pools` alone. `experiments/report_build_exclusions.py` reads the two new summary keys that
    are exclusions. Comments updated in the four files and the two older test files.
  Next: commit, then run the full suite.
- 2026-12-04, step 4. Committed as `8a4d2fc`. The full suite is running. What is stopped, and why:
  1. The alpha-7 split of `RCT_629595`: a Reactome reaction, catalysed through `RCTE_629592`, which binding forms
     from `RCTE_629581`; 37a does not say whether a population node takes a child entity, direct gene catalysis or
     the parent entity, nor what becomes of that binding route. CHRNA7's override against GTEx is a curated value
     naming two sources (research). Alpha-7's own Pf is `[P 3]`; the heteromer node's shared nicotinic unit is 37a
     (iv), `[P 1]`.
  2. The TRP split of `RCT_3295579`: a Reactome split, as in 1, and its populations beyond TRPC1/4 and TRPC1/5 are the
     population list, `[P 1]`; the set's members are on the export.
  3. ANO1, ANO2 and ANO6 as three populations of `RCT_2684901`: a Reactome split; the check of 28 November 2026 also
     asks the owner whether they are two.
  4. K_ATP's two Reactome reactions: their ids are not recorded, a Reactome split is not built, and grouping the
     three reactions into two populations is the same-pore table, `[P 1]`.
  5. The six Kir2, Kir4 and Kir5 genes out of Reactome's GIRK entity: neither the genes nor the entity or reaction id
     is recorded, and the export is not on this machine.
  6. An obligate-partner test in 37a (i) ("defining subunits can assemble"): 37a gives no table of defining
     subunits; built as one subunit of the class present.
  7. 37a (iv) and (vii), one weight per population over the same-pore reactions, and the nicotinic reactions' shared
     unit with its calcium share: `[P 1]` and `[P 3]`.
  8. Kir6.1 "weighted by class expression": its node's gene rule is restricted to its own alternatives, so the
     existing cell-class weights read Kir6.1's expression; whether that is the whole of the weighting 37a means is
     population weighting, `[P 1]`.
  Outside 37a and not built: 37d's split of `RCT_432164` per GluN2 class (a Reactome split; per-class constants are
  `[P 6]`). Not checkable here: whether `RCT_2684901`'s catalyst entity takes part in another reaction (if it does,
  the pores build stops and asks for entity rows), and whether the base graph's catalysts of `MAR06534` and
  `MAR05433` are Human-GEM's four genes each (if not, the build stops). Weight count changes at `VM_c` under
  `pores_and_clamped_pools`: Nax adds one NALCN-class unit; `MAR05433`'s one potassium unit becomes two;
  `MAR06534`'s one chloride unit moves to its pore node and the carrier node takes none.
- 2026-12-04, step 5. Step 4 committed as `f7c79ba`. The first full suite, at `f7c79ba`, failed 9: the five study-sheet
  diagram and passage stamps, and four index checks because the log matched no topic in
  `experiments/generate_docs_index.py`. Fixed in `3085ac4`, which files the log under "The physiology graph" and corrects
  `docs/membrane_potential_constants.md`, which said the NALCN class reaches `MAR_SODIUM_LEAK` "until 37a's split of
  SCN7A out of it is built". The pages were regenerated in `e789337`. The second full suite, at `e789337`:
  `5 failed, 2724 passed, 51 skipped, 4 warnings in 1308.56s (0:21:48)`. The five failures are the stamps of
  7d950678-d77c, 88631e83-33d4, 236f9823-56fb and a7538790-dcbd, and of passage mtp7zsmsxgy.37074, which
  `graph/membrane_potential.py` and `graph/reactome_import.py` changed. They are left to the session that started
  this build. Nothing is pushed.
- 2026-12-08, step 6. Built option (c) of No. 69 of the owner's question sheet of 8 December 2026, which the owner
  chose that day ("69 accepted suggestion of option c"), registered on `main` as the paragraph "Amended 8 December 2026:
  Nax takes no conductance edge" of item 37a, on the record `docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md`
  (both on `main` and not on this branch, which predates them). `MAR_NAX_SODIUM` keeps its own population and takes no
  conductance edge, so neither a weight nor a counted unit, flagged as sourced, with no current at resting sodium
  shown in any source read. The mechanism is `PopulationNode.no_conductance_edge` in
  `mechanistic_pathway_learning/graph/reactome_import.py`: a row that sets it, with its reason and source, takes no
  `driving_force` edge into `VM_c` and is listed under `population_nodes_without_a_conductance_edge` in the summary,
  which `experiments/report_build_exclusions.py` reads; dropping the class alone would have built option (b), the
  sodium-only unit wherever SCN7A passes the ion-matched test. The Nax row (`NAX_TAKES_NO_CONDUCTANCE_EDGE`) is the one row
  that sets it. So the CHOICE of step 3 (Nax given the NALCN class by its row so that its weight stays as it was) and
  step 4's "Nax adds one NALCN-class unit" stand above as what was built from 4 to 8 December 2026; the weight count
  changes at `VM_c` under `pores_and_clamped_pools` are now: `MAR05433`'s one potassium unit becomes two,
  `MAR06534`'s one chloride unit moves to its pore node and the carrier node takes none, and Nax adds none
  (`MAR_SODIUM_LEAK` keeps its one NALCN-class unit). The node keeps its reaction's sodium chemistry (its substrate and
  product edges to the sodium pools). Its display name is unchanged, No. 176 of the same sheet being unanswered.
  Comments corrected under section 9 of the record: the split's row and the comments above it, the MAR01527 family
  comment, the `MAR_SODIUM_LEAK` comment, the Nax comment of `graph/membrane_potential.py` and the Nax paragraph of
  `docs/membrane_potential_constants.md`. The test that asserted the NALCN class is replaced
  (`tests/test_item37a_structure.py`).
- 2026-12-08, step 7. A review of step 6 (commit `7a6ea038`) found nothing blocking and four minor points, applied
  here. The comment above `NAX_TAKES_NO_CONDUCTANCE_EDGE` gave the sodium-only pore of the record's section 7.2 as the
  form the wild-type measurements support if an edge is ever built for Nax; the amendment follows the record's recheck
  instead (Matsumoto et al.'s sequence, in which rubidium and caesium also pass and potassium was not tested, with the
  mutant's non-selectivity standing against a sodium-only reading), and the comment now says that. A test now covers the ruling on a
  Human-GEM population (set on `MAR05433_KIR6_1` by the test alone, no Human-GEM row setting it): the node loses its
  `driving_force` edge into `VM_c` and nothing else, its `changes_ion_pool` edges kept. The registry's description of
  this log no longer says that no weight waiting on `[P 1]` changed without naming step 6. Nothing built changes.
- 2026-12-08, step 8. The owner reversed step 6 later the same day ("that's insane. can't have a sodium channel with no
  membrane potential conductance"; and, to No. 69 put again, "Option (b) now"), registered on `main` as the paragraph
  "Amended 8 December 2026, later: Nax takes the sodium-only conductance unit (option (b))" of item 37a. Built here:
  `MAR_NAX_SODIUM`'s row states no class, so the build's rule gives the node the conductance edge of a pore permeable
  to Na+ alone, `conductance_edge_for_a_pore("Na+", None)`: sign +1, weight 24.560 mV, one counted Na+ unit under 37a
  (vii). That is the convention by which the build's other gated pores closed at rest (the Nav, NMDA and nicotinic
  classes) carry edges (the record's section 7.3: "Nax would be a sodium pore gated by extracellular sodium (and, in
  the Noda laboratory's line, by endothelin-3), carrying the sodium-only unit"). SCN7A matches no pattern of
  `voltage_gating_sign`, so the node takes no `voltage_gates` edge. The edge's evidence and the summary
  (`population_nodes_with_a_flagged_conductance`) carry the row's flag (`NAX_CONDUCTANCE_FLAG`, by the new field
  `PopulationNode.conductance_flag`): the wild-type potassium permeability unsourced, the weight the counted unit of
  37a (vii) waiting on `[P 1]`, and no edge gating the node, its gate (extracellular sodium; endothelin-3 in one
  laboratory's line) not being in the graph. The option (c) mechanism of step 6 is removed, no population using it
  after the reversal: `PopulationNode.no_conductance_edge`, its checks, its summary key and the key
  `experiments/report_build_exclusions.py` read (that file is again as it was at step 5), and the tests that existed
  only for it, step 7's Human-GEM test among them, which a test of the flag on a Human-GEM population replaces. The
  comments step 6 wrote and step 7 corrected are rewritten, with what steps 6 and 7 built kept as dated history. The
  weight count changes at `VM_c` under `pores_and_clamped_pools` are now: `MAR05433`'s one potassium unit becomes two,
  `MAR06534`'s one chloride unit moves to its pore node and the carrier node takes none, and Nax adds one Na+ unit
  beside `MAR_SODIUM_LEAK`'s one NALCN-class unit. Measured on scratch neuronal builds made on 8 December 2026 from the
  scratch base graph of 6 December 2026 (commit `4fc91c9c`, Reactome release 98 exports of 4 December 2026), one per
  code version: the units at `VM_c` number 58 (NALCN 3, Na+ 3) under `b78a239d`, 57 (NALCN 2, Na+ 3) under
  `4c764622`, 58 (NALCN 2, Na+ 4) under this step, and 56 (NALCN 2, Na+ 3) with no split. Against `b78a239d` every node
  is equal and every edge has the same ends and relation; the values change only on Nax's `driving_force` edge (sign +1
  both, weight 19.194 to 24.560 mV, evidence) and on the evidence of Nax's substrate, product and catalysis edges,
  which carry the row's why. The display name is unchanged (No. 176 unanswered). Engineering only, no source
  interpreted.
- 2026-12-08, step 9. A review of step 8 (commits `e2c66679` and `03cc9190`) found seven points, applied here; nothing
  built changes but the evidence text of Nax's edges. Two corrections to step 8, which stands above as written: its
  "its gate (extracellular sodium; endothelin-3 in one laboratory's line) not being in the graph" was wrong, since
  extracellular sodium is a node of the graph, Nax's own substrate (`NEURON_MAM02519e`); what holds, in the amendment's
  words, is that "nothing in the graph gates the edge, its gate (extracellular sodium, and endothelin-3 in one
  laboratory's line) taking no gating edge to the node". And the heading step 8 quotes is the form this branch was
  given; the paragraph as written (branch `nax-reversal-1208`, commit `3735c701`, read on 8 December 2026; on
  `main`, committed that day) is headed "Amended 8 December 2026, later: Nax takes the sodium-only conductance unit, option (b),
  reversing the amendment above", so the code, the tests, the constants page and this log's registry description cite
  it by its first words, "Amended 8 December 2026, later", as the comment of `graph/membrane_potential.py` on that
  branch does. The flag (`NAX_CONDUCTANCE_FLAG`) now gives the amendment's three flags in its words where it has them:
  "the sodium-only form is a choice and not a measurement, since no source read gives the potassium permeability of a
  wild-type channel and the mutant's non-selectivity stands against a sodium-only reading"; the weight the counted
  unit of 37a (vii), waiting on `[P 1]`; and the gate as above. Its opening says the unit is given "by the convention
  under which the build's other gated pores closed at rest (the Nav, NMDA and nicotinic classes) carry conductance
  edges", since "as the build treats its other gated pores closed at rest" could be read as those classes taking the
  sodium-only unit, which they do not (Nav is a mixed class). The importer now stops a build in which a population
  node whose row flags its conductance is among the build's reactions and takes no conductance edge: the review found
  that with SCN7A out of GO's sodium set the build completed with Nax listed only as turned away by the ion-matched
  test, and with SCN7A out of the pore set with Nax listed nowhere, option (c)'s outcome either way. Tests: both cases
  stop the build, the same inputs with the row unflagged complete, the other builds refuse nothing; Nax's weight is
  pinned to the constants page's 24.56 mV; and the edge of a pore of one ion is held to that ion's leak-conductance
  term for Na+, K+ and Cl- (the review's mutation scaling `single_ion_pore_conductance_microsiemens_per_square_centimetre`'s
  Na+ value by 1.1 had passed every test; it now fails two). A scratch build of this step on the inputs of step 8
  completes: against step 8's build the nodes are equal, the 261,060 edges have the same ends, relations, signs and
  weights, and only the evidence of Nax's four edges changes; the units at `VM_c` stay 58 (NALCN 2, Na+ 4). Not a
  release graph. The comments that carried the old wording are corrected in the same commit. Engineering only, no
  source interpreted.
- 2026-12-12, step 10. Landed on `main` on 12 December 2026, by cherry-pick onto the landing branch `land-1212` (the
  owner's "Yes, land them" of 9 December 2026, decision 9.171 (4)): `e1399dd6`, `8a4d2fc8`, `f7c79bad`, `3085ac47` and
  `b78a239d` one by one, and the four Nax commits `7a6ea038`, `bcaed594`, `e2c66679` and `b6c235c8` as one, since
  `main` already records the owner's reversal of option (c) (`3735c701`); the four commits that only regenerated pages
  (`e789337`, `4c764622`, `03cc9190`, `2605bdda`) are not ported. The hashes in the steps above are the branch's, kept
  on origin under `backup/2026-12-09/worktree-agent-abd4b2171043eaba3`. Step 9 said `3735c701` was "not yet on
  `main`"; it is on `main`, committed 8 December 2026, and step 9 now says so. `main` had meanwhile coded construction
  (c) of decision 9.112 in `mechanistic_pathway_learning/graph/reactome_import.py` (under `pores_and_clamped_pools`
  each pore's ions are turned to the direction they flow at rest); the port keeps both. Where they meet: a population
  node of a split Human-GEM reaction that is reversible is refused as its reaction is (no ruled split is of a
  reversible reaction), and the copies of the reaction's edges a population node takes under a new id are turned in
  place, keeping their stoichiometric coefficient, and not counted as turned input rows (tests in
  `tests/test_reactome_import.py`). The comments are dated by the landing, the branch's earlier states kept as
  history, and `docs/preregistration.md` item 37a gains a dated note of what of it is built. No graph was built for
  the landing. Engineering only, no source interpreted.
- 2026-12-12, step 11. A review of the landing found that step 3 and the comment above the Human-GEM split in
  `mechanistic_pathway_learning/graph/reactome_import.py` said a population node's brain expression is the largest
  over its catalysts "as `propagate_brain_expression_to_reactions` gives a reaction". That function reads each
  `catalyzed_by` edge the wrong way round and gives no reaction a value (decision 9.169), so in the graph
  `import_reactome_layer` writes over a base graph of `build_physiology_graph`, until 9.169's fix lands (the branch
  `d5-brain-flag-1208`, whose landing 9.171 (4) rules), the population nodes of a split Human-GEM reaction are the
  only reaction nodes that carry one. Step 3 and the comment now say so, and the comment also says that a population
  node's other columns, `brain_expressed` among them, are the reaction's: besides the `node_id` and `display_name` of
  a node under a new id and the `degree` every node is given again at the end, only `gene_reaction_rule` (where the
  reaction has one), `brain_median_tpm_max` and `brain_expression_known` are its own. No code changed. Engineering
  only, no source interpreted.
- 2026-12-12, step 12. A second review found that step 11 and the comment placed the population nodes in a graph
  `build_physiology_graph` builds. They are added by `import_reactome_layer`, which
  `experiments/build_neuronal_graph_variant.py` runs on the manganese variant of that graph
  (the chain of `scripts/rebuild_data_layer.sh`, "graphs"), and only under `--membrane-potential
  pores_and_clamped_pools`: that stage passes `computed_from_the_pools`, under which the split table is not read and
  no population node is added. Step 11 and the comment now name the graph `import_reactome_layer`
  writes, and both now say that a node under a new id has its own `node_id` beside its `display_name`, that every
  node's `degree` is counted again at the end and that the gene rule is written only where the reaction has one. No
  code changed. Engineering only, no source interpreted.
- 2026-12-12, step 13. A third review found that step 12 cited the "graphs" stage of `scripts/rebuild_data_layer.sh` as
  the place population nodes are added. That stage runs `experiments/build_neuronal_graph_variant.py` with
  `--membrane-potential computed_from_the_pools` (lines 121-123 and 254), under which the split table is not read; no
  script passes `pores_and_clamped_pools`. Step 12 now says the nodes are added only under
  `--membrane-potential pores_and_clamped_pools`. No code changed. Engineering only, no source interpreted.
- 2026-12-12, step 14. Decision 9.169's fix and flag reached `main` the same day (the branch `d5-brain-flag-1208`,
  landed under 9.171 (4)): `propagate_brain_expression_to_reactions` now gives each reaction of the base graph the
  largest brain value over the genes that catalyse it, and `brain_expressed` when any of them carries it. Steps 3 and
  11 describe that function as it was before then. A review of the landing found that a population node copied
  `brain_expressed` from the reaction it splits, so it took the flag of the whole reaction's catalysts while its value
  was its own catalysts'. `import_reactome_layer` now gives a population node `brain_expressed` when any of its own
  catalysts carries it, the rule `propagate_brain_expression_to_reactions` applies to a reaction (test
  `test_each_population_takes_brain_expressed_from_its_own_catalysts` in `tests/test_item37a_structure.py`). The
  comment above the Human-GEM split in `mechanistic_pathway_learning/graph/reactome_import.py` now says so, and that
  only on a base graph built before 12 December 2026 are the population nodes the only reaction nodes with a value or
  the flag True. Engineering only, no source interpreted.
- 2026-12-12, step 15. Item 37b reached `main` the same day (`9cf0bce2`), and with it the neuronal variant attaches the
  expression values again to its finished table when its base graph carries them, ending in
  `propagate_brain_expression_to_reactions`, which then writes every reaction's value and flag, a population node's
  included, from the catalysis edges of that table (`a90e5bd0` for the manganese variant's own table). So step 14's
  "only on a base graph built before 12 December 2026 are the population nodes the only reaction nodes with a value or
  the flag True" holds of graphs this import wrote before then and not of a neuronal variant built since, and the
  comment above the Human-GEM split now says so. Engineering only, no source interpreted.
