# Nax's routes into VM_c under pores_and_clamped_pools: an engineering trace (8 December 2026)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also").
>
> What is true of it, read from its own logs and the workflow journal (`nax-edge-challenge-1208`, `wf_034ee2c3-a03`,
> started 8 December 2026 at 19:11:48 UTC): an engineering trace on Opus 5.5 (`claude-opus-5-5`), as it says of itself;
> it read and interpreted no source. It finished (its log's step 34: "Done; handing back."). Its log is filed beside
> it as `nax_edge_trace_2026-12-08.progress.md`.
>
> An independent check, also engineering on Opus 5.5, is filed beside it as `nax_edge_trace_2026-12-08.check.md`, with its
> log. It recomputed every number and sign on its own export and rebuild and found them to hold, with one item of T1
> wrong: the sixteen four-edge sodium pores include three AMPA and one kainate, not "four AMPA and two kainate". It refines
> T3 and T4 (among them, EDNRB has nine `couples_primary` edges, not eight) and adds that there are 191 six-edge paths,
> which do not change the sign.
>
> Known since, dated: on 8 December 2026 the owner reversed option (c), which this trace describes ("that's insane. can't
> have a sodium channel with no membrane potential conductance"; "Option (b) now"). `main` records the reversal in
> `docs/preregistration.md`, item 37a, "Amended 8 December 2026, later". The check's last section rebuilt the branch at
> `03cc9190` (option (b)), where an SCN7A gain moves `VM_c` up. The commits this trace and its check read (`4c764622`,
> `03cc9190`) are on the local branch `worktree-agent-abd4b2171043eaba3` and, since 9 December 2026 at 17:23 UTC, on
> origin as `backup/2026-12-09/worktree-agent-abd4b2171043eaba3` (head `2605bdda`). The earlier backup
> `backup/2026-12-08/worktree-agent-abd4b2171043eaba3` stops at `b78a239d` and holds neither.
>
> The Fable sources pass of the same workflow stopped after step 9 of its log, before its bibliography drafts and its
> report, and the workflow's Fable check of it and its settling step did not run. Its log is filed as `nax_edge_sources_2026-12-08.progress.md`.
>
> "This directory" and the bare file names in it (scripts, outputs, `hybrid_build/`, `hybrid_build.log`) name the
> session's scratch folder `nax_edge_challenge_1208/`. Each is filed under the same name in
> `docs/records/2026-12/nax_edge_trace_2026-12-08/`, with two exceptions. `head_src/`, a `git archive` export of
> `4c764622`, is not filed. The graph files `nodes.parquet` and `edges.parquet` of `hybrid_build/graph_full_neuronal_pores_head/`
> are not filed either, because the repository's `.gitignore` keeps built graphs out except versioned releases; the
> folder's `SHA256SUMS` pins them, and the build's summary files beside them are filed. Graph H is a scratch hybrid build,
> neither v5 nor committed, as the body says.

Asked by the session after the owner's question of 8 December 2026 ("so we now have a sodium channel with no
conductance edge into the membrane potential node?"). Engineering only, on Opus: code read, builds on test fixtures and
one scratch build, numbers computed. No source was read or interpreted; claims (3) and (4) of the side conversation are
about sources and are not assessed here, only what the graph holds that bears on them. Nothing in any worktree was
edited or committed.

**The graphs these numbers carry.** No v5 graph exists yet, and no built graph is on disk under `data/processed` in the
held worktree or the main checkout. Two graphs are used:

- **F, the fixture**: `sodium_leak_import()` of `tests/test_item37a_structure.py:99-104` at the held branch's head
  `4c764622` (worktree `/home/user/perturbation-symptom-modules/.claude/worktrees/agent-abd4b2171043eaba3`): the
  `base_graph()` and `REACTOME_SBML` of `tests/test_reactome_import.py:29-146` (one Reactome reaction, `RCT_500`, Na+
  extracellular to cytosol, catalysed by an entity holding SCN1A; Human-GEM's Na+/K+-ATPase `MAR05429` and NKCC1
  `MAR04956`), the build script's own curated `MAR_SODIUM_LEAK` and its split row, `pore_genes` {NALCN, SCN7A, SCN1A}.
  The same fixture with the split row of `b78a239d` (`NAX_ROW_OF_4_DECEMBER`, NALCN class) and of option (b)
  (`NAX_ROW_OF_OPTION_B`) is built through the test file's own `sodium_leak_splits_with`.
- **H, a hybrid scratch build** made for this trace on 8 December 2026, 19:17:08Z to 19:17:27Z, exit 0: the base and
  manganese graphs of the scratch build of 6 December 2026 (code `4fc91c9c`, `main` of that day, which is NOT an
  ancestor of `4c764622`; its graph code differs, `git diff --stat 4fc91c9c 4c764622` lists
  `build_physiology_graph.py`, `reactome_import.py`, `build_neuronal_graph_variant.py` and others), with the neuronal
  step run at `4c764622` under `--membrane-potential pores_and_clamped_pools` on the same inputs as that build (Reactome
  release-98 exports of 4 December 2026, ChEBI, UniProt 2026_04, GO, GTEx v10, Human-GEM 2.0.1). 36,896 nodes, 261,059
  edges. It is neither v5 nor a committed graph; its numbers are a scratch check on graph-sized in-degrees and are not
  evidence about the v5 graph. Files: `hybrid_build/graph_full_neuronal_pores_head/`, log `hybrid_build.log`.

The encoder's derived relations are added as `models/linear_response_encoder.py:1054-1064` adds them: every
`substrate_of` edge (metabolite -> reaction) gets a `depletes_substrate` edge reaction -> metabolite, sign -1, same
weight; `product_opposes` only for products of reversible reactions (`:1065-1085`), and curated reactions are written
`reversible=False` (`graph/reactome_import.py:869`). Currency nodes send nothing. "Normalised" below is the
`total_in_degree` value, sign x weight / sum of weights entering the destination (`linear_response_encoder.py:1119-1123`).
Scripts and outputs: `trace_paths.py` / `trace_paths.out` (F), `fixed_point.py` / `fixed_point.out` (F),
`hybrid_analysis.py` / `hybrid_analysis.out` (H), all in this directory.

## T1. Every directed path from SCN7A (and from MAR_NAX_SODIUM) to VM_c

How the node is built at head: `experiments/build_neuronal_graph_variant.py:399-400` writes `MAR_SODIUM_LEAK`
(`MAM02519e` -> `NEURON_MAM02519c`, catalysts NALCN and SCN7A); `:216-232` splits it, `MAR_NAX_SODIUM` taking SCN7A with
`no_conductance_edge=NAX_TAKES_NO_CONDUCTANCE_EDGE`. Under this build the extracellular sodium is a pool
(`reactome_import.py:176`, `POOLS_ADDED_BY_THE_COMPUTED_BUILD`), so `on_a_pool` (`:792-804`) moves the substrate to
`NEURON_MAM02519e`. The population node keeps `substrate_of` and `product_of` (`:870-873`), its catalysis
(`:874-876`), and is passed over by the conductance step (`:1064-1066`) before any class is read.

Command (F): `cd <worktree> && PYTHONPATH=. python -B trace_paths.py` (output `trace_paths.out`).

**F at head (option (c))**: 5 simple directed paths GENE:SCN7A -> VM_c (MAR_NAX_SODIUM -> VM_c: the same 5 without the
first edge).

| Path | Edges (relation, sign, weight) | Product of sign x weight | Product of normalised values |
|---|---|---|---|
| 1 | GENE:SCN7A -catalyzed_by(+1, 1)-> MAR_NAX_SODIUM -product_of(+1, 1)-> NEURON_MAM02519c -driving_force(-1, 1.3062)-> VM_c | -1.3062 | -0.002952 |
| 2 | GENE:SCN7A -catalyzed_by-> MAR_NAX_SODIUM -depletes_substrate(-1, 1)-> NEURON_MAM02519e -substrate_of(+1, 1)-> RCT_500 (Nav class) -driving_force(+1, 22.7667)-> VM_c | -22.7667 | -0.017148 |
| 3 | ... -depletes_substrate(-1)-> NEURON_MAM02519e -substrate_of(+1)-> MAR_SODIUM_LEAK (NALCN class) -driving_force(+1, 19.1936)-> VM_c | -19.1936 | -0.021685 |
| 4 | ... NEURON_MAM02519e -substrate_of-> RCT_500 -product_of(+1)-> NEURON_MAM02519c -driving_force(-1, 1.3062)-> VM_c | +1.3062 | +0.000197 |
| 5 | ... NEURON_MAM02519e -substrate_of-> MAR_SODIUM_LEAK -product_of(+1)-> NEURON_MAM02519c -driving_force(-1, 1.3062)-> VM_c | +1.3062 | +0.000295 |

VM_c's entering edges in F: the three cytosolic pools (Na+ -1 x 1.3062, K+ -1 x 0.0938, Cl- +1 x 0.8959), RCT_500
(+22.7667) and MAR_SODIUM_LEAK (+19.1936); divisor 44.2563. `NEURON_MAM02519e` has no edge into VM_c (weight 0, so no
edge is made: `reactome_import.py:717-718`, `membrane_potential.py:286`).

**F with the row of `b78a239d` (NALCN class)** and **with option (b)**: the same 5 paths plus one direct edge,
MAR_NAX_SODIUM -driving_force-> VM_c, +1 x 19.1936 (NALCN) or +1 x 24.5597 (sodium only); VM_c divisor 63.4499 and
68.8160. The test `test_the_ruling_changes_the_graph_by_exactly_nax_conductance_edge`
(`tests/test_item37a_structure.py:169-194`) asserts this one-edge difference.

**H at head (hybrid scratch build)**: GENE:SCN7A has one out-edge (catalyzed_by -> MAR_NAX_SODIUM); MAR_NAX_SODIUM has
two (product_of -> NEURON_MAM02519c, depletes_substrate -> NEURON_MAM02519e) and no edge into VM_c. VM_c has 60
entering edges, all `driving_force`, summing to 701.9798; the cytosolic sodium pool's edge is -1 x 1.3062 (normalised
-0.001861). `NEURON_MAM02519c` has 369 entering edges (338 changes_ion_pool, 28 product_of, 3 depletes_substrate), so
MAR_NAX_SODIUM's product edge arrives at 1/369 (0.002710). Paths GENE:SCN7A -> VM_c of up to 5 edges:

- 3 edges: 1 path, the cytosolic pool route, raw -1.3062, normalised -2.52e-6.
- 4 edges: 16 paths, all negative: MAR_NAX_SODIUM depletes `NEURON_MAM02519e` (-1), which is a substrate of 16
  sodium-carrying pores, each with a positive conductance edge (MAR_SODIUM_LEAK 19.19, RCT_2730664 NALCN 19.19,
  RCT_3295580 TRPM4/5 19.09, four AMPA and two kainate 18.91, RCT_622325 nicotinic 18.80, two 5-HT3 18.95, ASIC
  RCT_2671885, SCNN RCT_2672334 and MAR_ENAC_SODIUM 24.56, MAR_NAV_SODIUM 22.77, MAR_HCN_CURRENT 17.06,
  MAR_P2X_CATION_ENTRY 19.09). Sum of normalised products -2.08e-4.
- 5 edges: 40 paths (30 positive, 10 negative), sum of normalised products -2.0e-8.

So SCN7A still reaches VM_c without a conductance edge, as claim (1) says, through the cytosolic sodium pool, and also,
in the encoder's reading, through the depletion of the extracellular sodium pool and the other sodium pores' conductance
edges. On both F and H the depletion route is the larger of the two by normalised product (F: -0.0388 against -0.0030;
H: -2.08e-4 against -2.5e-6), and every path of up to four edges is negative.

On a graph that has run the gene/protein split (`graph/gene_protein_split.py:7-11`), catalyzed_by leaves the protein
node, so each path above gains one first edge, GENE:SCN7A -encodes-> PROTEIN:SCN7A. Neither F nor H is split.

## T2. The signs and weights, and which way SCN7A moves VM_c

The cytosolic Na+ pool's edge into VM_c (`membrane_potential.py:247-287`, `clamped_pool_edge_weights`):
sign = sign of item 35's coefficient c_Na,c, which is negative for a cation's cytosolic side (`:135-146`), weight =
|c_Na,c x S_Na| x I_Na, with S_Na = `PUMP_CLAMPED_POOL_SENSITIVITY["Na+"]` = 0.0995 (`:88`) and I_Na the leak current
(`:237-244`). The edge from MAR_NAX_SODIUM to the pool is `product_of`, +1, weight 1 (`reactome_import.py:872-873`).

Command: `cd <worktree> && PYTHONPATH=. python -B -c "from mechanistic_pathway_learning.graph import membrane_potential as m; ..."` (full text in the progress log, step 9). Output:

```
PUMP_CLAMPED_POOL_SENSITIVITY {'Na+': 0.0995, 'K+': 0.0035, 'Cl-': 0.833}
item35 coeff Na c -4.8593911426742284
leak current Na uA/cm2 2.7015652460307074
c*S Na mV per uA/cm2 -0.48350941869608577
clamped_pool_edge_weights {('Na+', 'c'): (-1.0, 1.3062322416778553), ('Na+', 'e'): (0.0, 0.0), ('K+', 'c'): (-1.0, 0.09379619855305621), ('K+', 'e'): (0.0, 0.0), ('Cl-', 'c'): (1.0, 0.8959434498136967), ('Cl-', 'e'): (0.0, 0.0)}
Na-only pore conductance_edge_for_a_pore("Na+", None) (1.0, 24.55968405482461, ...E +62.5 mV...)
NALCN conductance_edge_for_a_pore(None, "NALCN") (1.0, 19.19362754145447, ...E_rev +4.0 mV...)
E_Na 62.47826230153537 V_rest -72.6 g_total 110.0
ratio Na-only/pool 18.801927613789182
ratio NALCN/pool 14.693885917867298
```

So the pool edge is **-1 x 1.3062 mV** (-4.8594 x 0.0995 = -0.4835 mV per uA/cm2, times 2.7016 uA/cm2), and the
route SCN7A -> MAR_NAX_SODIUM -> Na+ c -> VM_c has the product **(+1)(+1)(-1.3062) = -1.3062**. The session's point is
confirmed: under the build as it stands an increase at the SCN7A node moves VM_c **down** through the pool route, the
opposite sign to a sodium current's conductance edge. The comment at `membrane_potential.py:276-278` states the sign:
"more cytosolic sodium or potassium lowers the pool's contribution to the potential".

The comparison, per unit at the reaction node:

| Build of the Nax node | Direct edge into VM_c | Pool route | Net sign of the first-order routes |
|---|---|---|---|
| head `4c764622`, option (c) | none | -1.3062 | down |
| option (b), `conductance_edge_for_a_pore("Na+", None)` | +1 x 24.5597 mV (E_Na +62.5 mV) | -1.3062 | up (direct edge 18.8 times the pool route) |
| `b78a239d`, NALCN class | +1 x 19.1936 mV (E_rev +4.0 mV) | -1.3062 | up (direct edge 14.7 times the pool route) |

The fixed point on F (`fixed_point.py`, `PYTHONPATH=.:<this dir> python -B fixed_point.py`), h = g S h + u with +1 at
GENE:SCN7A and one uniform gain g for every relation (a stand-in: the encoder learns per-relation gains below the
contraction 0.9, `linear_response_encoder.py:635`, `:904`), h(VM_c):

| F | g = 0.1 | g = 0.5 | g = 0.9 |
|---|---|---|---|
| option (c), total_in_degree | -0.000007 | -0.002734 | -0.025930 |
| option (c), forward-cone divisor (entering edges whose source the seed reaches) | -0.000017 | -0.007278 | -0.062616 |
| `b78a239d` NALCN class, total_in_degree | +0.001508 | +0.036112 | +0.107171 |
| `b78a239d`, forward cone | +0.001525 | +0.033622 | +0.085732 |
| option (b), total_in_degree | +0.001780 | +0.042987 | +0.129796 |
| option (b), forward cone | +0.001800 | +0.040742 | +0.110126 |

On H (`hybrid_analysis.py`, total_in_degree, the direct edge added in memory for the two alternatives), h(VM_c):

| H | g = 0.1 | g = 0.5 | g = 0.9 |
|---|---|---|---|
| as built (option (c)) | -2.330e-08 | -1.314e-05 | -1.326e-04 |
| plus a NALCN-class edge, +19.1936 | +1.330e-04 | +3.302e-03 | +1.053e-02 |
| plus a sodium-only edge, +24.5597 | +1.690e-04 | +4.198e-03 | +1.341e-02 |

In every case the ruling reverses the sign at VM_c for an SCN7A gain: up with any direct sodium edge, down without one.
The pool values h(Na+ c) and h(Na+ e) barely change between the three rows (H, g = 0.9: +1.072e-3 against +1.071e-3
and +1.070e-3), so the change at VM_c is the direct edge and nothing else.

What the graph holds that bears on claim (4), stated as structure only. On H the cytosolic sodium pool has five
out-edges: its edge into VM_c, `activates` RCT_432162 ("Unblocking of GRIN1:GRIN2 NMDA receptors", a Reactome
regulator), and `substrate_of` three Reactome reactions: RCT_936897 ("ATP1A:ATP1B:FXYD exchanges 3Na+ for 2K+"),
RCT_8949703 (NCX3) and RCT_2872498 (SLC17A3). So a rise in cytosolic sodium drives the Reactome Na+/K+-ATPase reaction by
mass action, which produces cytosolic K+ (pool edge -1 x 0.0938) and extracellular Na+ (no edge into VM_c). The
Human-GEM pump `MAR05429` takes no input from the pool: Human-GEM's ions are currency nodes, and the reaction reaches
the pools only through its outgoing `changes_ion_pool` edges (`reactome_import.py:1108-1120`). RCT_936897 takes no
conductance edge (it is one of the 9 `pores_without_a_conductance_edge`, moving two ions with no named class), so no
electrogenic pump current enters VM_c as an edge; the pump enters the pool weight through S_i (`membrane_potential.py:81-88`).
No lactate node is on any SCN7A path of up to five edges in H. Whether any of this is the physiology claim (4) describes
is a source question and is not assessed here.

## T3. How the build treats the pores the amendment calls closed at rest (Nav, NMDA, nicotinic)

The amendment's sentence (`docs/preregistration.md:2956-2958` in the worktree `record-answers-1208`): under option (b)
"Nax would have been treated as item 37's build as coded (`pores_and_clamped_pools`, which no graph carries yet) treats
its other gated pores closed at rest (the Nav, NMDA and nicotinic classes) and would have carried the sodium-only unit".

**Each takes a full conductance edge, one unit of its class, with no term for being closed at rest.** The class is read
from the catalysts (`membrane_potential.py:460-469`, `:487-508`) and the edge is `conductance_edge_for_a_pore(None,
class)` (`:526-539`), weight g_pore |E_rev - V_rest| / g_total, where g_pore apportions the registered LEAK
conductances by the pore's GHK chord shares (`:358-376`). Every pore node takes one unit (`reactome_import.py:1053-1057`).
A search of `mechanistic_pathway_learning/` and `experiments/` for "open probability", "closed at rest" and "open at
rest" finds no factor of that kind in the graph code (only `models/edge_gates.py`, the learned edge gates, which are a
different thing, and the Nax comments of `build_neuronal_graph_variant.py:209` and `:350`).

| Class | Weight (mV) and sign | Permeability entry | Node(s) on H | Gating edges reaching the node on H |
|---|---|---|---|---|
| Nav | +22.7667 (E_rev +47.9 mV) | `membrane_potential.py:316`, P_K/P_Na 1/12 | `MAR_NAV_SODIUM` (curated, SCN1A-5A, 8A-11A) | `voltage_gates` VM_c -> node, +1 (`reactome_import.py:97`, `:1121-1123`); `substrate_of` from Na+ e; no ligand route |
| NMDA | +19.0854 (E_rev +2.2 mV) | `:310`, P_K = P_Na assumed | `RCT_432164` "Ca2+ influx into the post-synaptic cell" | `voltage_gates` +1 (GRIN1, GRIN2A-D in the pattern of `:97`); its catalyst entity `RCTE_9614253` is the product of `RCT_432162` "Unblocking of GRIN1:GRIN2 NMDA receptors", whose substrate entity is formed by `RCT_432172` "Glycine and glutamate ligands bind GRIN1:GRIN2 NMDA receptor"; `RCT_432162` is also `activates`-fed by the cytosolic Na+ pool (a Reactome regulator); one `inhibits` edge from `RCTSM9635195e` |
| nicotinic, neuronal | +18.7961 (E_rev -2.7 mV) | `:306`, P_K/P_Na 1.23 | `RCT_622325`, `RCT_622326`, `RCT_629595` | no `voltage_gates` (CHRN is not in the pattern of `:97`); each catalyst entity is the product of an acetylcholine-binding reaction (`RCT_629588`, `RCT_629599`, `RCT_629596`, substrate `MAM01260e` acetylcholine, not a currency node) |
| nicotinic, muscle | +18.9544 (E_rev -0.1 mV) | `:307` | none on H (37a (iii) removals) | - |

The `voltage_gates` edges on H are nine, to `RCT_432164` (+1), `RCT_1296043` HCN (-1), `RCT_1296127` Kv (+1),
`RCT_1296037` BK (+1), `RCT_210420` CaV2 (+1), `MAR_NAV_SODIUM` (+1), `MAR_CAV1_CALCIUM` (+1), `MAR_CAV3_CALCIUM` (+1)
and `MAR_HCN_CURRENT` (-1). SCN7A is not in `DEPOLARISATION_ACTIVATED_PATTERN` (`SCN(1|2|3|4|5|8|9|10|11)A`,
`reactome_import.py:97`), so neither `MAR_SODIUM_LEAK` nor `MAR_NAX_SODIUM` takes a gating edge; on H the Nax node's
only entering edges are `catalyzed_by` from GENE:SCN7A and `substrate_of` from Na+ e. The same three classes on the
scratch build of 6 December 2026 (code `4fc91c9c`, history: `docs/records/2026-12/item37a_pore_reactions_2026-12-06.md`
rows 12, 16-18 and 51 in `record-answers-1208`) carried the same weights and gates.

**Is any pore other than MAR_NAX_SODIUM without a conductance edge, and on what rule?** Yes, by structural rules, and
none by name. On H (the build's summary, `hybrid_build/graph_full_neuronal_pores_head/neuronal_variant_summary.json`):

- `population_nodes_without_a_conductance_edge`: `MAR_NAX_SODIUM` alone. This is the only rule that keeps a pore node
  off VM_c by name (`PopulationNode.no_conductance_edge`, `reactome_import.py:260-268`: "this field is the one way a pore
  node goes without an edge by name"); `tests/test_item37a_structure.py:471-473` asserts Nax is the only row that sets it.
- `pores_without_a_conductance_edge`: 9, each a GO:0005216 pore by a catalyst that moves more than one tracked ion with
  no named mixed class (`reactome_import.py:1105-1107`): `MAR01529`, `MAR04932`, `MAR05447`, `MAR07631`, `MAR07632`,
  `MAR07639`, `RCT_210404`, `RCT_444008` and `RCT_936897` (the Reactome Na+/K+-ATPase).
- `excluded_by_the_ion_matched_test`: 21 single-ion reactions whose catalysts lack the moved ion's channel term
  (decision 9.129 (2), `:1088-1096`).
- `pores_assembling_several_classes` (two or more classes and no split row, `:1090-1093`): none on H.
- Carriers taken out of the pore test by 37a (vi) (`PORE_TEST_CARRIERS`, SLC26A2 and SLC26A8, `:638-642`), so the carrier
  node `MAR06534` takes none; reactions the curated set replaces (`MAR01527`, deleted, `:664`); Human-GEM reactions with
  no brain-expressed catalyst (`:999-1002`); and channels that move no ion across the plasma membrane (the `moved` test
  of `:1067` reads e <-> c only, `:388-402`).

None of these rules reads whether a pore is open or closed at rest.

## T4. What VM_c represents, and what could gate a Nax edge

**In code (HEAD `4c764622`).** `VM_c` is built with `display_name="neuronal membrane potential"`
(`graph/reactome_import.py:704`); the module docstring calls it "the neuronal membrane potential, linearised around
rest" (`:37`), and `graph/membrane_potential.py:1` opens "The neuronal membrane potential, computed from the ion pools".
Its constants are Düsterwald et al. 2018, "A pump-leak model of a rodent central neuron at 37 degrees Celsius"
(`membrane_potential.py:44-46`, concentrations `:50-60`, leak conductances `:61`, V_rest -72.6 mV `:63`), with calcium
from Raimondo et al. 2015 (`:54-59`). There is one `VM_c` node; no per-cell-class potential is built. The code states
two per-class items as stated and not built: the thalamic T-type calcium exception (`:101-105`) and per-class chloride
(decision 9.112).

**In `docs/membrane_potential_constants.md` (HEAD).** The pass was asked for "a neuronal resting membrane potential ...
for a mammalian central neuron" (`:3-6`); Set A is "mammalian (rodent) central neuron, pump-leak model at 37 °C:
Düsterwald et al. 2018" (`:28`); Set B, Raimondo et al. 2015, "typical rest" for a mammalian central neuron (`:49`);
Set C, Um et al. 2021, a mouse substantia nigra pars compacta dopaminergic neuron (`:85-91`), used as a check. On cell
classes it records that per-class chloride was not feasible and that astrocytes are "the one documented class
exception" (a depolarising anion driving force), "Noted for a later decision" (`:687-697`).

**How cell classes reach VM_c in the encoder.** The encoder runs one channel group per cell class over the same
adjacency, each node's state multiplied by its class weight w_k at every step (`models/linear_response_encoder.py:68-76`).
`graph/brain_expression_weights.py:37-40`: "Nodes that carry no expression get weight 1 in every class ... the
membrane potential ... and reactions whose rule names no known gene". So `VM_c` has weight 1 in every class, glial
classes included. `MAR_NAX_SODIUM` is a curated reaction with no gene rule (`gene_reaction_rule` is None on H), and an
empty rule evaluates to NaN (`brain_expression_descriptors.evaluate_gene_rule("", ...)` returns `nan`), which
`node_cell_class_weights` fills with 1.0 (`brain_expression_weights.py:153-157`): the Nax reaction node also carries
weight 1 in every class. The only class-specific weight on the SCN7A routes is GENE:SCN7A's own, from the HPA class table
(`:142-145`). Which cell VM_c ought to stand for is not settled by the code beyond its being a neuron's constants.

**Extracellular sodium.** The graph holds a node for it under this build: `NEURON_MAM02519e`, "Na+ (neuronal pool,
extracellular)", not a currency node (added by `POOLS_ADDED_BY_THE_COMPUTED_BUILD`, `reactome_import.py:176`; the
currency copy `MAM02519e` stays). It takes **weight 0 into VM_c** under `pores_and_clamped_pools`, as do the other two
extracellular pools (`membrane_potential.py:272-274`, `:286`; the importer makes no edge for a zero weight,
`reactome_import.py:714-718`); ruled 7 November 2026, the pools kept as inputs (`docs/membrane_potential_constants.md:625-638`).
On H, `VM_c`'s 60 entering edges are the three cytosolic pools and 57 conductance edges; no extracellular pool is among
them. The extracellular sodium pool does reach `MAR_NAX_SODIUM`: it is the node's substrate (`substrate_of`, +1, mass
action), and on H it is the node's only entering edge besides `catalyzed_by` from GENE:SCN7A. With no Nax conductance
edge, that input moves Nax's sodium chemistry and nothing reaches VM_c from it directly.

**Endothelin.** On H the graph holds gene nodes GENE:EDN1, GENE:EDN2, GENE:EDN3, GENE:EDNRA and GENE:EDNRB, with
signalling edges (for example EDN3 -activates-> EDNRB; EDNRB -couples_primary-> GNAI1, GNAQ, GNAO1, GNAZ, GNAI3, GNAL,
GNAS, GNA14). None has an edge to `MAR_NAX_SODIUM` or GENE:SCN7A. No code at HEAD names endothelin (a grep of
`mechanistic_pathway_learning/` and `experiments/` at the HEAD export finds none; `configs/centrally_acting_drugs.csv`
and `configs/admitted_receptor_g_alpha_coupling.csv` name it in their own tables). No gating edge of any relation
reaches the Nax node at HEAD (`voltage_gating_sign` does not match SCN7A, `reactome_import.py:97`, `:415-422`).

**Note on the worktree.** During this trace the held worktree became dirty: HEAD is still `4c764622`, but another
session has uncommitted edits to `graph/membrane_potential.py`, `graph/reactome_import.py`,
`experiments/build_neuronal_graph_variant.py`, `experiments/report_build_exclusions.py` and
`docs/membrane_potential_constants.md`, whose new text speaks of Nax "gated by extracellular sodium (and, in the Noda
laboratory's line, by endothelin-3), carrying the sodium-only unit" (option (b)). Everything above is HEAD: the worktree
was clean at the start and right after the hybrid build (19:17:27Z), and both fixture scripts were re-run on a
`git archive 4c764622` export (`head_src/`) with identical output (`trace_paths.head_export.out`,
`fixed_point.head_export.out`); every line number cited was checked on that export. Nothing was touched in the worktree.

## T5. Expression data in the repository that place SCN7A by brain cell class

Reported as found, not interpreted.

**Records.**
- `docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md`, section 5 "Localisation, beside the functional read (it
  does not decide the conductance)" (`:341-366`, in the worktree `record-answers-1208`): the HPA single-nucleus
  cluster-type nCPM values for SCN7A, read on 8 December 2026 from the pinned file, and localisation statements from
  rat and mouse sources (Gautron et al. 2001, PMID 11241741, abstract; the Noda laboratory's line, its section 2.3; the
  rat supraoptic study, its section 3). It says it did not verify the file's licence and that "the atlas's sampling of
  the circumventricular organs is not known to this pass".
- `docs/records/2026-11/item37a_pass_check_2026-11-28.md`, rows 44, 76, 77, 88 and 89 (`:144`, `:176-177`, `:188-189`):
  quotation checks of Nax rows citing UniProt Q01118 and PMIDs 16223844, 17408578 and 11241741.
- `docs/item37_rulings_draft_2026-11-13.md:783-789`: the rule "A pore is added when it sits on any central cell class"
  (the owner, 18 November 2026; "Glial classes count", ependymal-choroid and central vasculature included), under which
  "Nax is kept as its own population, split from NALCN, its conductance flagged".
- `configs/`: SCN7A appears only as a compound target (`centrally_acting_drugs.csv` target lists;
  `drug_target_exclusions.csv:2`, the CHEMBL2331043 SCN7A edge removed; two `_v4_draft.csv` files). No config holds
  expression values for it.

**The item 37b cell-class rule.** `docs/preregistration.md:2970-2990` (worktree `record-answers-1208`): item 37b, the
region rule for brain expression and the classes it adds; ruled on 3 and 4 December 2026 under decision 9.155 so that
each of the 48 HPA cluster types of the release pinned since 27 November 2026 takes a class. In code this is on the held
branch `item37b-ready` (`9aa2b72`), not at `4c764622`: there, `graph/brain_expression_descriptors.py:59-95`
`CELL_CLASS_OF_CLUSTER_TYPE` maps 46 types (among them "astrocytes" -> astrocyte, "ependymal cells" and "choroid plexus
epithelial cells" -> ependymal_choroid, "neurosecretory" -> neurosecretory_neuron, "brainstem vglut2+ excitatory" and
"subcortical vglut2+ excitatory" -> excitatory_neuron, "fibroblasts" -> vascular) and `:98-102`
`CLUSTER_TYPES_IN_NO_CLASS` leaves out "serotonergic" (9.155 (10)) and "schwann cells" (9.155 (12)). At HEAD
`4c764622`, `docs/data_sources.md:30` says the pinned release "cannot be read yet": none of its 48 types is a key of the
34-key `CELL_CLASS_OF_CLUSTER_TYPE` (`brain_expression_descriptors.py:53`), so `hpa_cell_class_table` (`:106`)
refuses it. So no cell-class weight for GENE:SCN7A can be built from the pinned file at HEAD.

**Data files on disk** (the main checkout's `data/raw/`; the held worktree has no `data/raw`):

| File (`docs/data_sources.md` row) | What it holds for SCN7A (ENSG00000136546) | Saved output |
|---|---|---|
| `data/raw/hpa/rna_single_nuclei_cluster_type/rna_single_nuclei_cluster_type.tsv.zip` (row `:30`), SHA-256 `b24e46d4...0edf` checked | 48 rows, nCPM by cluster type, from schwann cells 930.4, brainstem vglut2+ excitatory 215.7, serotonergic 209.7 ... down to fibroblasts 110.3, OPCs 74.6, neurosecretory 66.9, forebrain excitatory 15.0, astrocytes 4.9, ependymal cells 3.6, oligodendrocytes 1.6, bergmann glia 0.3, cerebellar purkinje cells 0.0; the same values the Nax record's section 5 gives | `hpa_scn7a_rows.out` (all 48) |
| `data/raw/hpa/rna_brain_region_hpa/rna_brain_region_hpa.tsv.zip` (row `:29`) | 11 regional rows (TPM, pTPM, nTPM); nTPM from hypothalamus 27.5, midbrain 22.6, pons 19.4 to cerebellum 7.1 | `hpa_region_scn7a_rows.out` |
| `data/raw/siletti_cluster_aggregate/adult_human_20221007_Pool_Clean.agg.loom` (row `:37`) | a row (index 847) over the 461 clusters, 455 non-zero, maximum 9.08 mean UMI per nucleus; of its 113 `Tissue_` dissection attributes none has a name containing subfornical, organum vasculosum, lamina terminalis, median eminence, area postrema or circumventricular (a string search, not an anatomical reading) | `siletti_scn7a.out`, `siletti_tissues.out` |
| `data/raw/siletti_cellxgene/` (rows `:36`, `:38`): 15 per-dissection `.h5ad` files and `supercluster_splatter.h5ad` | not read for this trace | - |

The per-cluster HPA file of row `:31` (`rna_single_nuclei_brain_cluster.tsv.zip`) is not on disk under `data/raw/hpa/`.

## Summary for the caller

- T1: without the conductance edge SCN7A still reaches VM_c. On F there are 5 paths and on H 57 of up to five edges.
  The shortest is through the cytosolic sodium pool, with product (+1)(+1)(-1.3062). The larger in normalised terms
  runs through the encoder's `depletes_substrate` of the extracellular sodium pool into the other sodium pores'
  positive conductance edges (16 four-edge paths on H, all negative).
- T2: the pool edge is -1 x 1.3062 mV = (-4.8594 mV x 0.0995) x 2.7016 uA/cm2. So at HEAD an SCN7A gain moves VM_c
  DOWN on every route of up to four edges and at the fixed point (F and H, every gain tried). A sodium-only edge
  (+24.5597 mV, option (b)) or the NALCN class of `b78a239d` (+19.1936 mV) would move it UP, the direct edge being 18.8
  and 14.7 times the pool route.
- T3: the Nav, NMDA and nicotinic pores each take a full one-unit conductance edge (22.7667, 19.0854 and 18.7961 mV),
  with no factor for being closed at rest. Nav and NMDA take `voltage_gates` +1; nicotinic takes none and is reached
  through its acetylcholine-binding reaction; NMDA is also reached through its ligand-binding and unblocking reactions.
  MAR_NAX_SODIUM is the only pore kept off VM_c by name. Others lack an edge by structural rules: 9 multi-ion pores with
  no class, 21 by the ion-matched test, the carriers, and deleted reactions.
- T4: VM_c is one node, "neuronal membrane potential", on a rodent central neuron's constants (Düsterwald et al. 2018).
  It has weight 1 in every cell-class channel, glial ones included, as does MAR_NAX_SODIUM. Extracellular sodium is a
  node: it takes weight 0 into VM_c and feeds MAR_NAX_SODIUM by mass action. The endothelin and receptor genes are
  nodes with no edge to Nax, and at HEAD no gate reaches the Nax node.
- T5: HPA cluster-type and regional files and the Siletti aggregate hold SCN7A rows. The 48-type HPA release can be
  mapped to classes only on the `item37b-ready` branch, not at HEAD. The Nax record's section 5 holds the one reading of
  those values.
- The held worktree was being edited by another session during this trace (uncommitted option (b) work). Every number
  here is HEAD `4c764622`, confirmed on a `git archive` export.
