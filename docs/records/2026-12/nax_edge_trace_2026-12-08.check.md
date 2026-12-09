# Independent check of trace.md (Nax's routes into VM_c), 8 December 2026

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also").
>
> It is the independent check of `nax_edge_trace_2026-12-08.md`: engineering on Opus 5.5 (`claude-opus-5-5`), as it
> says of itself, in the workflow `nax-edge-challenge-1208` (journal `wf_034ee2c3-a03`). It finished (its log's step 34).
> Its log `trace.check.progress.md` is filed as `nax_edge_trace_2026-12-08.check.progress.md`.
>
> Its log's step 33 records an incident it repaired. A shell append ran text of the report as commands in the worktree
> `nax-reversal-1208` and created two empty files there, which it removed. The report was not changed by it.
>
> "This directory" names the session's scratch folder `nax_edge_challenge_1208/`. The `chk_` scripts and outputs and the
> summary files of the rebuilt graphs `chk_H/` and `chk_H_b/` are filed under the same names in
> `docs/records/2026-12/nax_edge_trace_2026-12-08/`. Their `*.parquet` graph files are not, as the repository's
> `.gitignore` keeps built graphs out; that folder's `SHA256SUMS` pins them.
>
> Not filed: its `git archive` exports `chk_src/` (of `4c764622`) and `chk_src_b/` (of `03cc9190`), and
> `chk_37b_descriptors.py`. That file is a byte copy of `mechanistic_pathway_learning/graph/brain_expression_descriptors.py`
> on `main`.
>
> Known since, dated: `main` records the owner's reversal of option (c) to option (b) of 8 December 2026 in
> `docs/preregistration.md`, item 37a, "Amended 8 December 2026, later".

Engineering check on Opus: code read, the fixture and the hybrid build rebuilt from my own export, numbers recomputed
with my own scripts. No source was read or interpreted. Nothing in any worktree was edited or committed. Progress log:
`trace.check.progress.md`; every script and output named below is in this directory, prefixed `chk_`.

**What was checked against.** My own `git archive 4c764622` export, `chk_src/` (not the trace's `head_src/`), with
`data/raw` symlinked into the export so the build step can find its default inputs. The fixture F was rebuilt from
`chk_src`'s tests (`chk_F.py`). H was rebuilt from `chk_src` on the same inputs the trace used (`chk_H/`, 19:35:22Z to
19:35:36Z, exit 0, log `chk_H.log`): it is identical to the trace's `hybrid_build/graph_full_neuronal_pores_head/`
(36,896 nodes, 261,059 edges, every edge's sign and weight equal, summaries equal apart from the base-graph path).
The graph numbers below carry those two graphs: F (test fixture at 4c764622) and H (scratch hybrid build, base graph of
6 December 2026 at `4fc91c9c`, neuronal step at `4c764622`), neither v5 nor committed.

**The branch has moved since the trace.** The held worktree's branch is now at `03cc9190`, not `4c764622`. Two commits
landed at 19:29:25Z and 19:30:47Z: `e2c66679` "Build option (b) of sheet No. 69: Nax's population node takes the
sodium-only unit, flagged" and the docs-index regeneration `03cc9190`. Its message records that the owner reversed
option (c) on 8 December 2026 ("that's insane. can't have a sodium channel with no membrane potential conductance";
"Option (b) now"), and it removes `PopulationNode.no_conductance_edge`. So the trace describes `4c764622` (option (c))
correctly, but **"the build as it stands" on that branch is now option (b)**, whose sign the trace gives in its
option-(b) rows: MAR_NAX_SODIUM -> VM_c, driving_force +1 x 24.560 mV. The worktree was clean when I looked at the start
of this check. Rebuilt at `03cc9190` (section "As the branch stands now", below), the graph confirms it.

## T1. Paths from SCN7A to VM_c

| Claim | Verdict | Evidence |
|---|---|---|
| How the node is built at `4c764622`: `MAR_SODIUM_LEAK` split, `MAR_NAX_SODIUM` takes SCN7A with `no_conductance_edge`; the extracellular Na+ is a pool (`POOLS_ADDED_BY_THE_COMPUTED_BUILD`, `reactome_import.py:176`), `on_a_pool` moves the substrate; the node keeps `substrate_of`, `product_of` and catalysis and is passed over by the conductance loop (`:1064-1066`) before any class is read | **Holds** | Read in `chk_src`: `reactome_import.py:176`, `:792-804`, `:832-861`, `:866-876`, `:1064-1066`. |
| The encoder's derived relations: `depletes_substrate` (reaction -> metabolite, -1, the substrate edge's weight) for every substrate edge; `product_opposes` only for reversible reactions; curated reactions `reversible=False` (`:869`); currency nodes send nothing; "normalised" = sign x weight / sum of weights entering the destination | **Holds**, with one addition | `linear_response_encoder.py:1054-1064`, `:1065-1085`, `:1119-1123`; Reactome reactions are also written `reversible=False` (`reactome_import.py:776`). My pure-python derivation equals the encoder's own `expanded_adjacency_entries` on F to float32 rounding (max difference 4e-8; `chk_F_entries_compare.out`). Addition: the main model runs with the carrier mask (`run_main_model.py:747-749`, `--carrier-rule all`), which neither F nor H analysis applied. Its pair clause counts only substrate-product pairs of **different** base metabolites (`cofactor_edges.py`), so the Na+ e -> Na+ c transport edges of every sodium pore are never carrier edges and the depletion route survives it. |
| F at head: 5 simple paths SCN7A -> VM_c, with the raw and normalised products of the table (-1.3062 / -0.002952; -22.7667 / -0.017148; -19.1936 / -0.021685; +1.3062 / +0.000197; +1.3062 / +0.000295) | **Holds** | `chk_F.out`: the same 5 paths (no others up to 8 edges), every product equal to 6 decimals. |
| F: VM_c's entering edges (Na+ c -1 x 1.3062, K+ c -1 x 0.0938, Cl- c +1 x 0.8959, RCT_500 +22.7667, MAR_SODIUM_LEAK +19.1936), divisor 44.2563; no edge from Na+ e | **Holds** | `chk_F.out`. |
| F with the NALCN row of `b78a239d` and with option (b): the same 5 paths plus one direct edge, +19.1936 and +24.5597; divisors 63.4499 and 68.8160 | **Holds** | `chk_F.out` (6 paths each; divisors 63.4499 and 68.816). |
| H: SCN7A one out-edge; MAR_NAX_SODIUM two out-entries (product_of -> Na+ c, depletes_substrate -> Na+ e), none into VM_c; VM_c 60 entering, all driving_force, sum 701.9798; Na+ c edge -1 x 1.3062, normalised -0.001861; Na+ c 369 entering (338 changes_ion_pool, 28 product_of, 3 depletes_substrate), so Nax's product edge 1/369 = 0.002710 | **Holds** | `chk_H.out`, on my own rebuild of H. |
| H: paths of up to 5 edges: 1 of 3 edges (raw -1.3062, normalised -2.52e-6); 16 of 4 edges, all negative, sum -2.08e-4; 40 of 5 edges (30 positive, 10 negative), sum -2.0e-8 | **Holds** | `chk_H.out`: 1 (-2.521e-6); 16, all negative, -2.079e-4; 40 (30+, 10-), -2.023e-8. |
| H: the list of the 16 sodium pores behind the 4-edge paths ("MAR_SODIUM_LEAK 19.19, RCT_2730664 NALCN 19.19, RCT_3295580 TRPM4/5 19.09, **four AMPA and two kainate** 18.91, RCT_622325 nicotinic 18.80, two 5-HT3 18.95, ASIC RCT_2671885, SCNN RCT_2672334 and MAR_ENAC_SODIUM 24.56, MAR_NAV_SODIUM 22.77, MAR_HCN_CURRENT 17.06, MAR_P2X_CATION_ENTRY 19.09") | **Wrong in one item; the count and the sum hold** | That list names 18 pores for 16 paths. Of the build's 4 AMPA and 2 kainate conductance edges, only **three AMPA (RCT_399711, RCT_420980, RCT_438037) and one kainate (RCT_451310)** take Na+ e as a substrate; RCT_399712 (AMPA) and RCT_451311 (kainate) do not (`chk_H_ampa.out`). Corrected: "three AMPA and one kainate 18.91". |
| "On both F and H the depletion route is the larger of the two by normalised product (F: -0.0388 against -0.0030; H: -2.08e-4 against -2.5e-6), and every path of up to four edges is negative" | **Holds** | F: -0.017148 - 0.021685 = -0.038833 against -0.002952. H as above. |
| No lactate node on any SCN7A path of up to five edges in H | **Holds**, and to six edges | `chk_H.out`: no node named with "lactate" on any path of up to 6 edges. |
| On a split graph each path gains GENE -encodes-> PROTEIN; neither F nor H is split | **Not rechecked** | Not needed for any sign; I did not reread `gene_protein_split.py`. |

**Added by this check (paths of 6 edges on H).** 191 paths, 126 positive and 65 negative, summing to +2.77e-6 in
normalised product, against -2.08e-4 for the 4-edge paths. The largest single one is positive and goes through the
cytosolic pool: GENE:SCN7A -> MAR_NAX_SODIUM -product_of-> Na+ c -activates-> RCT_432162 ("Unblocking of GRIN1:GRIN2
NMDA receptors") -product_of-> RCTE_9614253 -catalyzed_by-> RCT_432164 (NMDA, +19.0854) -> VM_c, +2.15e-7. It is
smaller than the 3-edge pool route by a factor of about 12 before gains, so it does not change the sign (see T2).

## T2. Signs, weights, and which way SCN7A moves VM_c at `4c764622`

| Claim | Verdict | Evidence |
|---|---|---|
| `PUMP_CLAMPED_POOL_SENSITIVITY` {Na+ 0.0995, K+ 0.0035, Cl- 0.833} (`membrane_potential.py:88`); c_Na,c = -4.8594 mV; I_Na = 2.7016 uA/cm2; c x S = -0.4835 mV per uA/cm2 | **Holds** | `chk_module.out`, and by hand: c_Na,c = -(20/110) x 26.72665 = -4.85939; I_Na = 20 x (62.4783 + 72.6) x 1e-3 = 2.70157; -4.85939 x 0.0995 = -0.48351. |
| The cytosolic Na+ pool's edge into VM_c is **-1 x 1.3062 mV** (sign from item 35's negative coefficient for a cation's cytosolic side, `:135-146`; weight |c x S| x I, `:247-287`) | **Holds** | 0.48351 x 2.70157 = 1.30623; `clamped_pool_edge_weights()` gives (-1.0, 1.3062322) for Na+ c, (0, 0) for every extracellular pool, K+ c (-1, 0.0938), Cl- c (+1, 0.8959). |
| Option (b)'s edge `conductance_edge_for_a_pore("Na+", None)` = +1 x 24.5597 mV (E_Na +62.5 mV); the NALCN class +1 x 19.1936 mV (E_rev +4.0 mV); E_Na 62.478, V_rest -72.6, g_total 110; ratios 18.80 and 14.69 to the pool edge | **Holds** | `chk_module.out`; 24.5597 = 20 x 135.078 / 110 by hand. |
| The route SCN7A -> MAR_NAX_SODIUM -> Na+ c -> VM_c has product (+1)(+1)(-1.3062) = -1.3062, so under option (c) an increase at SCN7A moves VM_c **down** through the pool route | **Holds** | The `product_of` edge is +1, weight 1 (`reactome_import.py:872-873`); the catalysis edge +1, weight 1. |
| Fixed point on F, uniform gain g, both normalisations, all six rows of the trace's table (e.g. option (c) total_in_degree -0.000007 / -0.002734 / -0.025930; option (b) +0.001780 / +0.042987 / +0.129796) | **Holds** | `chk_F.out`: every entry equal to 6 decimals, with my own dense solve and my own forward-cone divisor. |
| Fixed point on H, uniform gain, the three rows (as built -2.330e-08 / -1.314e-05 / -1.326e-04; +NALCN edge +1.330e-04 / +3.302e-03 / +1.053e-02; +Na-only edge +1.690e-04 / +4.198e-03 / +1.341e-02) | **Holds** | `chk_H.out`, every entry equal; the forward-cone version (not in the trace) has the same signs (as built -2.82e-8 / -1.62e-5 / -1.64e-4). |
| "The pool values h(Na+ c) and h(Na+ e) barely change between the three rows (H, g = 0.9: +1.072e-3 against +1.071e-3 and +1.070e-3)" | **Holds** | `chk_H.out`: h(Na+ c) +1.0719e-3, +1.0706e-3, +1.0703e-3. |
| **The sign: at HEAD an SCN7A gain moves VM_c DOWN on every route of up to four edges and at the fixed point (F and H, every gain tried); a direct sodium edge moves it UP** | **Holds, and more robustly than the trace shows** | The trace tried one uniform gain for every relation (0.1, 0.5, 0.9). The encoder learns one positive gain per relation (`relation_gain`, `linear_response_encoder.py`; `binds` alone takes either sign, `UNSIGNED_RELATIONS` `:132`). I drew the gains at random: on F, 20,000 draws in (0, 0.9) per relation: option (c) negative in all 20,000, the NALCN row and option (b) positive in all 20,000 (`chk_F.out`). On H, 200 draws per variant with `binds` in (-0.9, 0.9), each also run with random per-node weights in [0, 1] on gene, reaction and entity nodes (the cell-class product rule's form): see the sweep results below. No setting tried reverses either sign. |
| (added) H, random per-relation gains: 200 draws per variant, gains in (1e-4, 0.9), `binds` in (-0.9, 0.9), by fixed-point iteration (500 sweeps; it reproduces the direct solve at uniform 0.5 and 0.9) | **Option (c) negative in 200 of 200; option (b) and the NALCN row positive in 200 of 200; the same with random node weights** | `chk_H_gains2.nocarriers.out`. (c): min -9.66e-5, max -7.2e-11; (b): min +1.96e-6, max +1.20e-2; NALCN: min +5.7e-7, max +9.8e-3. With random weights in [0, 1] on every gene, reaction and entity node as well: the same counts. Corners for (c), other gains 0.9: depletion off -2.26e-6; depletion and substrate off -1.71e-6; product off -1.33e-4; depletion off with only catalysis, product, activates and driving_force high (0.9) and the rest 0.05 -1.73e-6 (that corner favours the positive NMDA-unblock route; it stays negative). |
| (added) The carrier mask the main model applies (`--carrier-rule all`) | **Changes nothing on these routes** | `chk_H.carriers.out`: 281,110 entries against 282,199, and every path count, normalised sum and uniform-gain fixed point of H identical. |

## T3. The pores closed at rest, and pores without a conductance edge

| Claim | Verdict | Evidence |
|---|---|---|
| The amendment's sentence (option (b) would treat Nax as the build treats "its other gated pores closed at rest (the Nav, NMDA and nicotinic classes)"), `docs/preregistration.md:2956-2958` in `record-answers-1208` | **Holds** | At :2956-2958 in every version since `07100428`. That branch has since moved to `1c2a6aee`, and `3735c701` (19:31:52Z) added "Amended 8 December 2026, later: Nax takes the sodium-only conductance unit, option (b), reversing the amendment" at :2961. |
| Each of Nav, NMDA and nicotinic takes a full one-unit conductance edge of its class, with no term for being closed at rest; class from the catalysts (`membrane_potential.py:460-469`, `:487-508`), edge `conductance_edge_for_a_pore(None, class)` (`:526-539`), weight g_pore |E_rev - V_rest| / g_total | **Holds** | Read in `chk_src`; the conductance loop (`reactome_import.py:1067-1104`) has no factor beyond sign and weight. A grep of `mechanistic_pathway_learning/` and `experiments/` for "open probability", "closed at rest" and "open at rest" finds only `models/edge_gates.py`, `models/edge_gate_passes.py` (the learned edge gates) and the two Nax comments of `build_neuronal_graph_variant.py:209` and `:350`. The trace names `edge_gates.py` and not `edge_gate_passes.py`; same thing. |
| Weights and reversal potentials: Nav +22.7667 (E_rev +47.9), NMDA +19.0854 (+2.2), nicotinic neuronal +18.7961 (-2.7), nicotinic muscle +18.9544 (-0.1); permeability entries at `:316`, `:310`, `:306`, `:307` | **Holds** | `chk_module.out` (E_rev +47.86, +2.17, -2.70, -0.06); line numbers checked. |
| Nodes and gates on H: `MAR_NAV_SODIUM` (SCN1A-5A, 8A-11A), `voltage_gates` +1, `substrate_of` from Na+ e, no ligand route; NMDA `RCT_432164`, `voltage_gates` +1, catalyst `RCTE_9614253` made by `RCT_432162` (unblocking; also `activates`-fed by Na+ c), its substrate made by `RCT_432172` (ligands bind), one `inhibits` from `RCTSM9635195e`; nicotinic `RCT_622325`, `RCT_622326`, `RCT_629595`, no `voltage_gates`, catalyst entities made by ACh-binding `RCT_629588`, `RCT_629599`, `RCT_629596` (substrate `MAM01260e`, not currency); no muscle-type node | **Holds** | `chk_T3.out`. One detail the trace leaves out: `RCT_432162` is also activated by `RCTE_420974`. |
| The nine `voltage_gates` edges on H and their signs; SCN7A not in `DEPOLARISATION_ACTIVATED_PATTERN` (`reactome_import.py:97`), so neither MAR_SODIUM_LEAK nor MAR_NAX_SODIUM takes a gate; the Nax node's only entering edges are catalysis from SCN7A and `substrate_of` from Na+ e | **Holds** | `chk_T3.out`; the pattern read at `:97`. |
| `population_nodes_without_a_conductance_edge` = MAR_NAX_SODIUM alone, the one by-name rule (`PopulationNode.no_conductance_edge`, `:260-268`) | **Holds** | `chk_H/neuronal_variant_summary.json`. |
| 9 `pores_without_a_conductance_edge` (MAR01529, MAR04932, MAR05447, MAR07631, MAR07632, MAR07639, RCT_210404, RCT_444008, RCT_936897), "each a GO:0005216 pore by a catalyst that moves more than one tracked ion with no named mixed class" | **Holds on H; the rule as stated is narrower than the code** | All nine move two or three ions on H. In code the same list also takes a GO pore that moves a single ion with no conductance term (`single_ion` not in `IONS_WITH_A_CONDUCTANCE_TERM`); none such on H. |
| 21 `excluded_by_the_ion_matched_test`; none `pores_assembling_several_classes`; carriers SLC26A2 and SLC26A8 out of the pore test, `MAR06534`'s carrier node takes none; `MAR01527` deleted; Human-GEM reactions with no brain-expressed catalyst; channels moving no ion across the plasma membrane | **Holds** | `chk_T3.out`: 21; []; `MAR06534` no edge, `MAR06534_CHLORIDE_PORE` -1 x 2.0122; `MAR01527` absent. |
| "Is any pore other than MAR_NAX_SODIUM without a conductance edge? Yes, by structural rules, and none by name" | **Holds for the build's own pore test; misleading if read as "other channels lack an edge"** | Every one of the 30 (9 + 21) is catalysed by SLC genes (29) or ATP1/FXYD (RCT_936897, the Na+/K+-ATPase): transporters and a pump that GO:0005216 on a catalyst lets into the test (`chk_T3_channels.out`). A search of H for reactions that move Na+, K+, Cl- or Ca2+ between e and c, are catalysed by a channel-family gene (SCN, KCN, CACNA1, CLCN, GABR, GLR, GRIA/K/N, CHRN, HTR3, P2RX, TRP, PIEZO, ASIC, ANO, BEST, HCN, CNG, NALCN, TTYH, LRRC8, CFTR, PKD2, ORAI, HVCN, CALHM, ZACN, SCNN1, OTOP, TPCN, MCOLN, CATSPER, TMEM175/38) and have no driving_force edge finds **one: MAR_NAX_SODIUM**. So at `4c764622`, on H, Nax is the only ion channel reaction of the plasma membrane kept off VM_c, by any rule. |
| "None of these rules reads whether a pore is open or closed at rest" | **Holds** | As above. |

## T4. What VM_c represents, and what could gate a Nax edge

| Claim | Verdict | Evidence |
|---|---|---|
| `VM_c` is built with `display_name="neuronal membrane potential"` (`reactome_import.py:704`); module docstring "the neuronal membrane potential, linearised around rest" (`:37`); `membrane_potential.py:1` "The neuronal membrane potential, computed from the ion pools" | **Holds** | Lines read in `chk_src`. |
| Constants from Düsterwald et al. 2018, a pump-leak model of a rodent central neuron at 37 °C (`:44-46`), concentrations `:50-60`, leak conductances `:61`, V_rest -72.6 `:63`, calcium from Raimondo et al. 2015 (`:54-59`); one VM_c node; thalamic T-type exception stated and not built (`:101-105`) | **Holds** | Lines read in `chk_src`; H has one VM_c. (That these are what the sources say is a source question, not checked.) |
| `docs/membrane_potential_constants.md`: asked for a mammalian central neuron (`:3-6`); Set A (`:28`); Set B (`:49`); Set C Um et al. 2021, mouse SNc dopaminergic neuron (`:85-91`); per-class chloride not feasible, astrocytes "the one documented class exception", "Noted for a later decision" (`:687-697`); extracellular pools weight 0, ruled 7 November 2026, kept as inputs (`:625-638`) | **Holds** | Lines read in `chk_src`. "Used as a check" for Set C was not checked. |
| Cell classes enter as channels over the same adjacency, each node's state times w_k (`linear_response_encoder.py:68-76`); "Nodes that carry no expression get weight 1 in every class ... the membrane potential ... reactions whose rule names no known gene" (`brain_expression_weights.py:37-40`); MAR_NAX_SODIUM has no gene rule on H, `evaluate_gene_rule("")` is NaN, filled with 1.0 (`:153-157`) | **Holds** | Own calls: `evaluate_gene_rule('', ...)` returns nan; `node_cell_class_weights` on a toy table gives VM_c, MAR_NAX_SODIUM and NEURON_MAM02519e weight 1 in every class and GENE:SCN7A a class-specific weight; `gene_reaction_rule` of MAR_NAX_SODIUM on H is None. One gloss: with `member_edges` the Reactome complexes take their limiting member's expression (decision 4.2, `:147-151`, read), so "the Reactome protein entities" are weight 1 only without it; no entity lies on an SCN7A route of up to five edges. |
| Extracellular sodium is a node, `NEURON_MAM02519e` "Na+ (neuronal pool, extracellular)", not currency (the currency copy `MAM02519e` stays); weight 0 into VM_c, so no edge; on H VM_c's 60 entering edges are the three cytosolic pools and 57 conductance edges; the Na+ e pool is MAR_NAX_SODIUM's substrate and its only entering edge besides catalysis | **Holds** | `chk_H.out`, `chk_T3.out`; 57 matches the units count of `e2c66679`'s message for `4c764622`. |
| Endothelin: GENE:EDN1/2/3, EDNRA, EDNRB are nodes on H with signalling edges (EDN3 -activates-> EDNRB; EDNRB -couples_primary-> eight G alphas listed); none has an edge to MAR_NAX_SODIUM or GENE:SCN7A; no code names endothelin; two configs do; no gating edge reaches the Nax node | **Holds** | Own grep of `chk_src` and query of `chk_H`. EDNRB has **nine** couples_primary edges (GNAI2 as well as the eight listed, which the trace gives "for example"). GENE:SCN7A has no entering edge of any kind on H. |
| The worktree became dirty during the trace with another session's option (b) edits; every number is HEAD `4c764622` | **Holds, and the branch has since moved** | Those edits were committed as `e2c66679` at 19:29:25Z. My numbers come from my own `git archive 4c764622` and my own rebuild of H, which matches the trace's H edge for edge. |

## T5. Expression data that place SCN7A by brain cell class

| Claim | Verdict | Evidence |
|---|---|---|
| The Nax record's section 5 (`docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md:341-366`, `record-answers-1208`): HPA cluster-type nCPM for SCN7A from the pinned file, Gautron et al. 2001 (PMID 11241741, abstract), the Noda laboratory's line (its 2.3), the rat supraoptic study (its 3); licence not verified by that pass; "the atlas's sampling of the circumventricular organs is not known to this pass" | **Holds** | Section 5 heading at :341 at `07100428` and at the branch's current head; text read. |
| `item37a_pass_check_2026-11-28.md` rows 44, 76, 77, 88, 89 at `:144`, `:176-177`, `:188-189`: Nax rows citing UniProt Q01118, PMIDs 16223844, 17408578, 11241741 | **Holds** | Read at `07100428`. |
| `item37_rulings_draft_2026-11-13.md:783-789`: "A pore is added when it sits on any central cell class", glial classes count, "Nax is kept as its own population, split from NALCN, its conductance flagged" | **Holds** | Read at `07100428`; the last phrase runs to :790. |
| SCN7A in `configs/` only as a compound target (`centrally_acting_drugs.csv`, `drug_target_exclusions.csv:2` CHEMBL2331043, two `_v4_draft.csv` files); no expression values | **Holds** | Own grep of `chk_src/configs`. |
| Item 37b at `docs/preregistration.md:2970-2990` (`record-answers-1208`), ruled 3 and 4 December 2026 under 9.155, each of the 48 HPA types taking a class | **Held when read; the line numbers are stale now** | At `07100428` (current when the trace read it) the 37b heading is at :2970; since `3735c701` (19:31:52Z) it is at :2988. |
| On `item37b-ready` (`9aa2b72`): `CELL_CLASS_OF_CLUSTER_TYPE` at `:59-95`, 46 types, with the examples given; `CLUSTER_TYPES_IN_NO_CLASS` at `:98-102`, serotonergic (9.155 (10)) and schwann cells (9.155 (12)) | **Holds** | `git show 9aa2b72:...brain_expression_descriptors.py`, parsed: 46 and 2 entries, every example mapped as stated. |
| At HEAD `4c764622`: `CELL_CLASS_OF_CLUSTER_TYPE` (`:53`) has 34 keys, none of the pinned file's 48 types among them, so `hpa_cell_class_table` (`:106`) refuses it; `docs/data_sources.md:30` says "cannot be read yet" | **Holds** | Own call in `chk_src`: overlap 0 of 48; `hpa_cell_class_table` raises ValueError "cluster types with no cell class". |
| HPA cluster-type file, SHA-256 `b24e46d4...0edf`: 48 SCN7A rows, schwann cells 930.4, brainstem vglut2+ excitatory 215.7, serotonergic 209.7 ... fibroblasts 110.3, OPCs 74.6, neurosecretory 66.9, forebrain excitatory 15.0, astrocytes 4.9, ependymal cells 3.6, oligodendrocytes 1.6, bergmann glia 0.3, cerebellar purkinje cells 0.0 | **Holds** | `sha256sum` matches the pin; own parse, `chk_T5_hpa.out` (48 rows over 48 types; "OPCs" is HPA's "oligodendrocyte progenitor cells"). |
| HPA regional file: 11 SCN7A rows, nTPM hypothalamus 27.5, midbrain 22.6, pons 19.4 ... cerebellum 7.1 | **Holds** | `chk_T5_hpa.out`. |
| Siletti aggregate loom: SCN7A row index 847 over 461 clusters, 455 non-zero, maximum 9.08; 113 `Tissue_` attributes, none whose name contains subfornical, organum vasculosum, lamina terminalis, median eminence, area postrema or circumventricular | **Holds** | `chk_T5_siletti.out` (h5py): row 847, matrix 59,480 x 461, 455 non-zero, max 9.0845; 113 `Tissue_` attributes. A wider pattern matches only "Bed nucleus of stria terminalis" and the thalamic "intralaminar" nuclei, neither a circumventricular organ. |
| The per-cluster HPA file of `data_sources.md:31` is not on disk; the Siletti per-dissection `.h5ad` files were not read | **Holds** | `data/raw/hpa/` holds only `rna_brain_region_hpa/` and `rna_single_nuclei_cluster_type/`. |

**What the sweeps say about the side conversation's wording.** Under option (c) the sign at VM_c is negative under
every gain setting tried, so "SCN7A still reaches VM_c, but only indirectly ... through the cytosolic sodium pool"
holds as far as reach goes, and the trace is right that the effect is **downward**, the opposite of a sodium current.
Most of it (F: 93 per cent of the first-order paths' normalised product; H: 99 per cent) does not come through the
cytosolic pool. It comes from the encoder's mass-action reading of the extracellular pool: more Nax flux depletes
`NEURON_MAM02519e`, which lowers the flux of the 16 other sodium pores that take it as a substrate, and with it their
depolarising edges. With depletion switched off, the pool route alone is still negative.

## As the branch stands now (`03cc9190`, option (b))

Rebuilt from my own export of `03cc9190` on the same inputs (`chk_H_b/`, 20:07:57Z to 20:08:15Z, exit 0;
`chk_H_b.out`): the graph differs from H at `4c764622` by exactly one edge, MAR_NAX_SODIUM to VM_c, driving_force,
+1 x 24.559684 mV, its evidence flagged ("the sodium-only unit, as the build treats its other gated pores closed at
rest ... with the wild-type potassium permeability unsourced; the weight is the counted unit of 37a (vii), unsourced
and waiting on [P 1]; and no edge gates it"). No other edge changes sign or weight. Conductance units at VM_c: 58
(Na+ 4). The summary key `population_nodes_without_a_conductance_edge` is gone. h(VM_c) for +1 at GENE:SCN7A at
uniform gain 0.1, 0.5 and 0.9 is **+1.690e-4, +4.198e-3 and +1.341e-2**, exactly the trace's in-memory "+Na-only"
row. So on the branch as it stands, an SCN7A gain moves VM_c **up**. Nax still takes no gating edge: SCN7A matches no
voltage-gating pattern, and neither endothelin nor extracellular sodium has a gating edge to it. The trace's caveat
for H applies here too: this is a hybrid scratch build on the 6 December base, not v5.

## Summary of verdicts

- **T1** holds. The 5 paths on F, the H counts (1, 16 and 40 paths of 3, 4 and 5 edges) and every product and sum
  recompute exactly on my own rebuilds. One item is wrong: the 16 four-edge sodium pores include **three AMPA and one
  kainate**, not "four AMPA and two kainate" (the trace's list names 18 pores for 16 paths). Added: there are 191
  six-edge paths, net +2.8e-6. The largest is the positive NMDA-unblock route through Na+ c, which activates
  RCT_432162. It does not change the sign.
- **T2** holds: the pool edge is -1 x 1.3062 mV = |(-4.8594 x 0.0995)| x 2.7016, option (b) +24.5597, NALCN
  +19.1936, ratios 18.80 and 14.69, and every fixed point on F and H agrees. **Under option (c) the sign is down**, and
  this holds beyond the trace's uniform gains. It is negative under every random per-relation gain draw (20,000 on F,
  200 on H), with signed `binds`, with random node weights and with the carrier mask. Option (b) and the NALCN row are
  positive in every draw.
- **T3** holds. MAR_NAX_SODIUM is the only pore kept off VM_c by name. Another 9 + 21 lack an edge under structural
  rules, and none of the rules reads whether a pore is open or closed at rest. Two refinements. In code, the
  "unclassified" rule also takes a single-ion pore whose ion has no conductance term (there are none on H). And all 30
  are catalysed by SLC genes or by the Na+/K+-ATPase, so **by gene family, Nax is the only ion channel on H that moves
  an ion across the plasma membrane and has no conductance edge**.
- **T4** holds. VM_c is one node, named and built as a neuron's potential on Düsterwald et al. 2018's constants. It
  has weight 1 in every cell class, as does MAR_NAX_SODIUM. Na+ e is a pool with weight 0 into VM_c that feeds Nax by
  mass action. The endothelin genes are present and have no edge to Nax. Minor: EDNRB has nine `couples_primary`
  edges, not eight.
- **T5** holds: every file, hash, row count and value recomputes. The 37b line numbers (:2970-2990) were right when
  the trace read them and have been at :2988 onward since `3735c701`.
- **Not checkable here**: whether any of this matches the physiology is a source question for a Fable pass. That
  covers claims (3) and (4) of the side conversation and which cell VM_c should represent. The remark about the
  gene/protein split was not rechecked.
