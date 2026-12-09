# What a rule-chosen non-sum operator would rest on: a map of the repository

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> **What this is.** A map of what a rule-chosen non-sum operator would rest on in the repository. One of the passes of
> the session's answer of 9 December 2026 on non-sum aggregators; the filing note of `non_sum_aggregators_2026-12-09.md`
> (the synthesis) says what the passes are, what the owner said, and where each scratch name is filed.
>
> **Model.** Opus 5.5, not Fable. It calls itself a reading of the repository with mathematics derived in it, not
> research: no literature or web page was read, nothing physiological is asserted from memory, and what would need the
> literature is marked "needs a Fable pass". It is flagged here as work done on Opus, under CLAUDE.md ("Models"): a
> physiological claim in it, or a reading of it for a decision, is rechecked by a Fable pass before it is relied on.
>
> **Finished.** Yes (its log, step 16).
>
> **Independent checks.** Its quotations were checked at their lines by its own
> `non_sum_aggregators_2026-12-09/cite_check.py` (its section 7). The refutation of the design
> (`non_sum_aggregators_2026-12-09.check_design.md`) and the completeness check
> (`non_sum_aggregators_2026-12-09.check_completeness.md`) read it in full; no pass checked it alone.
>
> **The draft rows.** The two rows the session drafted from this work (headed 9.167 and 9.168 in the drafts) are
> recorded in `docs/open_decisions.md` separately from this filing, on 9 December 2026; the rows there, not the drafts
> in the work folder nor the draft in any report here, are the record of what the owner accepted and proposed. The ids
> 9.167 and 9.168 are the drafts' headings (another draft of 8 December 2026 was also headed 9.167); where the log gives
> a row another id, the log's id is the one that stands.
>
> **Paths.** Names of the session's scratch directory in it (`aggregators_1209/`, `settle_point_decided_1208/`, absolute
> `/tmp/...` paths) name its working copy, which is not kept; the filing note of `non_sum_aggregators_2026-12-09.md`
> gives the filed name of each, and its scripts and outputs are under `non_sum_aggregators_2026-12-09/` with their names
> unchanged. The repository read is the session's worktree `.claude/worktrees/record-answers-1208` at the commit its
> header names (`666599cc` or `8b0bd2ed`, both on `main`). Several of its scripts name the session's worktree or scratch
> folder by absolute path; to run one again, point those paths at a checkout of the commit read and at the work folder.

Repository map for the aggregators question. Opus 5.5, 9 December 2026. This is not research: no literature or web
page was read, and nothing physiological is asserted from memory. Every statement is one of:

- a reading of the repository, cited as path:line with a short exact quotation (checked at its line by
  `cite_check.py` in this folder, output `cite_check_output.txt`; see section 7);
- arithmetic or algebra derived here, marked "derived here";
- an item marked "needs a Fable pass".

Facts, not proposals. Where something could not be established, it says so and what was tried.

**Abbreviations.** PR `docs/preregistration.md`; OD `docs/open_decisions.md`; SS `docs/study_sheet.md`; NI
`docs/nonlinearity_inventory.md`; RR `configs/registered_rules.json`; LRE
`mechanistic_pathway_learning/models/linear_response_encoder.py`; RF `mechanistic_pathway_learning/models/root_finder.py`;
ER `mechanistic_pathway_learning/models/exposure_ramp.py`; BPG `mechanistic_pathway_learning/graph/build_physiology_graph.py`;
RI `mechanistic_pathway_learning/graph/reactome_import.py`; MP `mechanistic_pathway_learning/graph/membrane_potential.py`;
DEN `mechanistic_pathway_learning/graph/drug_entry_nodes.py`; GPS `mechanistic_pathway_learning/graph/gene_protein_split.py`;
NVB `experiments/build_neuronal_graph_variant.py`; ED `mechanistic_pathway_learning/evaluation/experiment_data.py`;
RMM `experiments/run_main_model.py`; GS `docs/graph_summary.md`. Quotations keep the repository's text, except that the
word the owner asked not to be used is written "[compound]" where it is prose (identifiers keep it).

## 0. Which graph and which code each reading is from

- **Code**: the worktree `record-answers-1208` at `666599cc` (= origin/main on 9 December 2026), read only.
- **The v5 graph is defined but not on disk.** "the v5 graph the registration names is
  `graph_full_neuronal_split_binders_drugs_v5`: a graph of that name was built on 5 November 2026 (49,834 nodes and
  275,006 edges ... and rebuilt on 12 November 2026 ... both times with the registered `--membrane-potential
  computed_from_the_pools`; decision 9.112's change to that layer is not yet built" (README.md:37-41). A search of the
  whole filesystem for a directory of that name found only pytest fixtures, and the worktree's `data/` holds only
  `data/releases/v0.4` (created 6 October 2026). So **no relation count below is a measurement of the v5 graph**: the
  vocabulary is read from the builders at `666599cc` (which is what the v5 rebuild, `scripts/rebuild_v5_job.sh`, will
  run), and the only per-relation counts in the repository are history:
  - `docs/graph_summary.md`, "Generated ... on 2026-10-16 at commit 32ca1e5 from
    data/processed/graph_full_neuronal_split_binders_drugs_v4" (GS:1): 22 relations, 7 node types (GS:7).
  - `data/releases/v0.4/graph_full/relation_types.json` (6 October 2026): 8 relations.
  - A scratch build of the base graph alone on 4 December 2026 (this session's scratchpad,
    `agent_ad1bb_graph_full_2026-12-04/relation_types.json`) holds 12 relations, one of them
    `g_beta_gamma_conditionally_stimulates_effector`, which is on a held branch and not on `main` (below).
  - The study sheet counts "476 gains (28 relations × 17 channels)" (SS:160), on "the v5 graph of 5 Nov 2026" for its
    effective-parameter chart (SS:167); the 28 includes the encoder's derived relations (section 1c).
- **As built against as decided.** The encoder as built is the linear round with the 0.9 clamp and the divisor
  ("In this build only, the 0.9 gain clamp and the `normalisation` divisor stay (9.157 (b))", PR:4126). The decided
  design is 37f (PR:3125-3165) with items 40 and 42. Every reading below says which of the two it is.

## 1. The relation vocabulary

### 1a. Where relations are written, in build order (code at `666599cc`)

The v5 confirmatory graph is built in this order (`scripts/rebuild_data_layer.sh:114-129, 403-406`): base graph
(BPG) -> manganese variant -> neuronal and oxidative variant (NVB, which calls RI, the release, oxidative, redox, BRENDA
and curated-mechanism modules) -> gene and protein split (GPS) -> plasma binder variant -> entry nodes for the v5 table
(`experiments/build_drug_entry_node_variant.py`, DEN). The base graph's own list:

> `RELATION_TYPES: list[str] = [ "substrate_of", "product_of", "catalyzed_by", "binds", "activates", "inhibits",
> "regulates_transcription_of", "targets", # decision 9.86, appended ... "couples_primary", "couples_secondary",
> "g_alpha_regulates_effector", ]` (BPG:79-91; reflowed from one item per line)

Later builders append theirs ("the new relation types go after the old ones", DEN:46-47; RI:913-918 appends
`substrate_of, product_of, catalyzed_by, activates, inhibits, member_of, ... voltage_gates, changes_ion_pool,
driving_force`).

### 1b. Every relation a graph edge can carry

Ends are given after the gene/protein split, which moves every relation that touches a gene to its protein except
transcription's target: "regulates_transcription_of runs from the regulator's protein to the target's gene; every
other relation that touches a gene node (activates, inhibits, binds, catalyzed_by, member_of, cofactor_of,
oxidatively_modifies, produces_oxidant and the rest) touches its protein instead" (GPS:8-11). "Sign" is the stored
`sign` column. "Weight" is the per-edge `weight` column where one is written (section 3).

| Relation | Source -> target | Sign | The repository's definition (path:line) |
| --- | --- | --- | --- |
| `substrate_of` | metabolite -> reaction | +1 | "edges substrate_of (metabolite -> reaction), product_of (reaction -> metabolite)" (BPG:13); Reactome "inputs substrate_of (consumed, so the linear-response encoder derives depletion)" (RI:19); "substrate_of (metabolite -> reaction, +1, mass action)" (LRE:54) |
| `product_of` | reaction -> metabolite | +1 | BPG:13; "outputs product_of" (RI:20); "product_of (reaction -> metabolite, +1)" (LRE:54) |
| `catalyzed_by` | gene (protein after split) or entity -> reaction | +1 | "catalyzed_by (gene -> reaction, from the gene-protein-reaction rule; the AND/OR structure of the rule is kept as a reaction attribute, not expanded, in version 1)" (BPG:14-15); Reactome "catalysts catalyzed_by" (RI:20) |
| `catalyzes_reverse_transport` | protein -> curated reverse-transport reaction | +1 | three curated reactions, "Reverse transport through the plasma-membrane transporter, the other half of the amphetamine mechanism" (NVB:258), `catalysis_relation="catalyzes_reverse_transport"` (NVB:264, 267, 270); GS: 3 edges on v4 |
| `activates` | protein -> protein; metabolite -> protein; regulator (protein, entity, metabolite, Ca2+ pool) -> reaction; reaction -> node (curated) | +1 | "activates or inhibits by the consensus sign" (BPG:21); Reactome "positive regulators activates (+1)" (RI:20-21); "cytosolic Ca2+ pool -> release, activates +1" (RI:62-63); ligand -> receptor activation node, "activates, +1; the linearisation of occupancy x expression around baseline is the sum of the two" (`mechanistic_pathway_learning/graph/neurotransmission_regulation.py:8-10`) |
| `inhibits` | as `activates` | -1 | Reactome "negative regulators inhibits (-1)" (RI:21); "a fuller ER store inhibits STIM1 and STIM2 (-1)" (RI:41-42) |
| `binds` | protein <-> protein (both directions); metabolite -> protein; carriage metabolite -> binder | 0 stored; the encoder reads it with a learned gain of either sign | "binds when the sign is unknown (binds edges are added in both directions)" (BPG:21-22); "every edge, binds included, runs metabolite -> gene only" (BPG:29); plasma carriage "binds edges, sign 0, from each extracellular cargo metabolite to the binder's gene node" (`mechanistic_pathway_learning/graph/plasma_binding.py:1-2`); "relations without a sign (binds) get a gain of either sign" (LRE:26); in code the stored sign is overwritten: "the learned gain carries the sign" (LRE:1264) |
| `regulates_transcription_of` | protein -> gene | CollecTRI consensus, ±1 | "CollecTRI regulons: regulates_transcription_of with the consensus sign" (BPG:30) |
| `encodes` | gene -> protein | +1 | "joined to it by an encodes edge (gene -> protein)" (GPS:7) |
| `member_of` | gene (protein after split) -> Reactome entity; gene -> receptor activation node | +1 | "A protein, complex or set becomes an entity node RCTE_<id> of its own ... and every member gene feeds it (member_of, +1)" (RI:15-17); receptor activation node: "the gene feeds it (member_of, +1)" (`neurotransmission_regulation.py:8-9`) |
| `cofactor_of` | metabolite -> protein | +1 | `SIGN_OF_RELATION = {... "cofactor_of": 1.0 ...}` and ends `("metabolite", "gene")` (`mechanistic_pathway_learning/graph/curated_mechanisms.py:32-34`); BRENDA and Mn(2+) sources (GS, cofactor_of row) |
| `targets` | entry node (compound or neomorphic allele) -> its targets | -1, -0.5, 0, 0.5, 1 | "one mechanism edge, relation targets, from the [compound] node to each node the [compound] would otherwise be seeded on, with the sign the mechanism table assigns (-1, -0.5, 0, 0.5 or 1) in the sign column and the seed's magnitude ... in the entry table" (DEN:6-8); alleles: "one targets edge per cited mechanism of the mutant product" (DEN:59) |
| `sequesters` | plasma carrier protein -> compound node | -1 | "one sequestration edge, relation sequesters, sign -1, from the carrier's node to the [compound] node" (DEN:13-14) |
| `clears` | clearing enzyme -> compound node | -1 | "one clearance edge, relation clears, sign -1, from the enzyme's node to the [compound] node ... It is the carrier's edge with another relation name: more enzyme, less [compound]" (DEN:18-21); in a registered graph only from the v5 rebuild on (PR:3381-3389, ruled 7 December 2026) |
| `couples_primary`, `couples_secondary` | receptor protein -> G alpha protein | +1 | "an annotated receptor's admitted, positively signed edge into a G alpha of a family GtoPdb lists as its primary or its secondary transducer" (BPG:308-309) |
| `g_alpha_regulates_effector` | G alpha protein -> transmembrane adenylyl cyclase | +1 Gs, -1 Gi/o | "a signed edge from any G alpha into a transmembrane adenylyl cyclase, with its sign (+1 Gs, -1 Gi/o)" (BPG:311-312) |
| `regulates_release` | receptor activation node `RCPT_<gene>` -> release reaction | the table's sign | "The activation node regulates the release reaction of each population the table names (regulates_release, with the table's sign)" (`neurotransmission_regulation.py:10-11`) |
| `changes_ion_pool` | Human-GEM (or aliased Reactome) reaction -> neuronal ion pool | +1 into, -1 out of | "reaches the pool through changes_ion_pool (+1 into the pool, -1 out of it, in the written direction except for a pore under pores_and_clamped_pools" (RI:28-29) |
| `driving_force` | ion pool -> `VM_c`; under item 37 also conductive pore reaction -> `VM_c` | sign of the pool's or pore's effect on the potential | pools: "Each pool feeds VM_c with the sign of its effect on the ion's Nernst potential" (RI:52); pores: "a conductive pore reaches VM_c directly, under driving_force, with the sign of E - V_rest" (RI:789-790) |
| `changes_membrane_potential` | charge-moving reaction -> `VM_c` | sign of the charge moved | "receives from every reaction that moves net charge across the plasma membrane (changes_membrane_potential)" (RI:44-45); **not made** under the registered build: "the changes_membrane_potential edges from the charge-moving reactions are not made" (RR:81) |
| `voltage_gates` | `VM_c` -> voltage-gated pore reaction | +1 (depolarisation-activated), -1 (HCN) | "VM_c -> each reaction that moves ions across a membrane and is catalysed by a voltage-gated pore" (RI:56) |
| `oxidatively_modifies` | oxidant metabolite -> protein | signed by the modification's effect | "oxidatively_modifies edges, oxidant metabolite -> gene, signed by the effect of the modification on the protein's activity" (`mechanistic_pathway_learning/graph/oxidative_regulation.py:7-8`) |
| `produces_oxidant` | protein -> oxidant metabolite | +1 | "produces_oxidant edges, gene -> oxidant metabolite, +1" (`oxidative_regulation.py:10`) |
| `changes_redox_pool` | reaction -> glutathione or NADPH pool node | ±1 | "lowers the pool, changes_redox_pool -1; every reaction that produces it ... raises it, +1" (`mechanistic_pathway_learning/graph/redox_pools.py:14-17`) |
| `redox_capacity` | redox pool node -> dependent reaction | +1 | "Each pool then feeds back, redox_capacity +1, to the reactions that depend on it for oxidant handling only" (`redox_pools.py:24-25`) |
| `g_beta_gamma_conditionally_stimulates_effector` | G beta gamma -> cyclase | +1 | **held branch `d15faa79`, not on main**: "a new relation `g_beta_gamma_conditionally_stimulates_effector` (GNG2>ADCY5 re-signed to +1 by the ruling; GNB2>ADCY2 typed in by class)" (`docs/records/2026-12/cyclase_edges_9_97_questions_2026-12-07.md:23-24`); a `git grep` of `mechanistic_pathway_learning`, `experiments`, `tests` and `configs` at `666599cc` finds no occurrence |

The v4 graph of 16 October 2026 held 22 of these (GS:24-47, history; it predates `clears` in a registered graph,
item 9.86's three coupling relations and the item 37 pore edges). On it `binds` edges were "31,177 ... sign 0"
(GS:28).

### 1c. Relations the encoder derives (not stored in the graph)

| Relation | Source -> target | Sign | Definition |
| --- | --- | --- | --- |
| `depletes_substrate` | reaction -> metabolite (reverse of each `substrate_of`) | -1 | "every substrate_of edge (metabolite -> reaction) gets a reverse edge reaction -> metabolite with sign -1 under its own relation, depletes_substrate" (LRE:51-53); built at LRE:1226-1236, inheriting the parent's weight ("`depletes_substrate` takes the substrate edge's", LRE:1190) |
| `product_opposes` | product metabolite -> reversible reaction | -1 | "it needs one derived edge per product of a reversible reaction, product -> reaction at sign -1 ... An irreversible reaction gets none" (LRE:132-134); built at LRE:1237-1256 |
| `cosubstrate_of` | carrier metabolite -> reaction | +1 | "cosubstrate_of (carrier -> reaction, supply) and coproduct_of (reaction -> carrier), whose gains are learned apart ... and carriers get no depletion edge" (LRE:39-41); the carrier rule is per edge: "glutamate is a carrier in a transamination and a main substrate elsewhere" (`mechanistic_pathway_learning/graph/cofactor_edges.py:21`) |
| `coproduct_of` | reaction -> carrier metabolite | +1 | as above |

The entry relation (`targets`) is taken out of the normalised adjacency: "The edges of entry_relation_names (a
[compound]'s mechanism edges) are kept out of the normalised adjacency and added on their own, message into target =
sign * weight * gain_entry * h_source" (LRE:94-97).

### 1d. Sign conventions, stated once

- A stored sign is the sign of the steady-state effect of the source's rise on the target (activation +1, inhibition
  -1). The encoder's state is "a unitless deviation from rest" (MP:14); "the field is a difference field by
  construction" (LRE:84-85).
- **Consumption is a derived negative edge, not a stored one.** "a reaction's flux change depletes its substrates, so
  every substrate_of edge ... gets a reverse edge" (LRE:50-53). So a substrate pool is lowered by its consuming
  reaction through `depletes_substrate` (reaction -> metabolite, -1) and raises that reaction's flux through
  `substrate_of` (+1, "mass action").
- **Product inhibition of a reversible reaction** is `product_opposes`: "Linearised mass action gives dv = k_f dS - k_r
  dP: the product drives the net rate backwards" (LRE:129-130).
- `binds` and stored sign 0 are contested: "a measured no-effect and an unestablished sign are one symbol on binds"
  (`plasma_binding.py:19-20`), open decision 9.98.

## 2. Node kinds, and how each multi-input quantity is wired

### 2a. The node kinds

The v4 graph of 16 October 2026 (history, GS:11-19) had seven node types: `reaction` 13,793, `gene` 12,810,
`protein` 12,709, `metabolite` 8,580, `protein_entity` 1,681, `drug` 222, `membrane_potential` 1. The code at
`666599cc` writes these kinds:

| Kind (stored `node_type`) | What it stands for | Where written |
| --- | --- | --- |
| `gene` | the gene; after the split it keeps only `encodes` out and transcription in | BPG; GPS:7-11 |
| `protein` | one reviewed UniProt entry (or a group of entries the data cannot tell apart) | GPS:6-7, 15-20 |
| `protein_entity` | a Reactome complex or set, `RCTE_<id>`; also a receptor activation node `RCPT_<gene>` ("<gene> activated by <ligand>") | RI:15-17; `neurotransmission_regulation.py:65` |
| `reaction` | a Human-GEM reaction, a Reactome reaction `RCT_<id>`, or a curated reaction `MAR_<name>` | BPG:12; RI:18-20; NVB:240-270 |
| `metabolite` | a compartment-specific metabolite; also the neuronal ion pools `NEURON_<base><compartment>`, the organelle calcium stores and the redox pools `REDOX_GSH_<c>`, `REDOX_NADPH_<c>`, all stored with type `metabolite` | RI:24-27, 35-36, 522-523; `redox_pools.py:101` |
| `membrane_potential` | `VM_c`, one node, "the neuronal membrane potential, linearised around rest" | RI:43-44, 517 |
| `drug`, `allele` | entry nodes: "exist only in the perturbation seeded on them" | DEN:4-5, 53-56, 87-88; LRE:92-93 |

Not node kinds:

- **Currency metabolites** are metabolites that "receive the response but do not pass it on" (LRE:34-35); their
  outgoing edges are dropped from the adjacency (`non_propagating_nodes`, LRE:1259-1261).
- **The clearance node** of 37k is registered and not built: "This item's own form, the universal clearance node,
  stays registered and not built (`[P 15]`)" (PR:3389-3390).
- **Cell-class lanes** are channel groups, not nodes: "with them the response propagates on K groups of
  channels_per_cell_class channels over the same adjacency" (LRE:72-74).
- **The extracellular pool** is an operation on chosen metabolite nodes, not a node: "extracellular_pool_nodes makes
  chosen nodes (extracellular metabolites) one pool shared by the classes in shared_pool_classes: after each step their
  state is the mean over those classes" (LRE:78-80); code `share_extracellular_pool`, `.mean(dim=2` (LRE:1881-1887).

### 2b. Reactions are nodes; how a reaction's participants attach

Yes, every reaction is a node, and every participant reaches it or leaves it by an edge (BPG:12-15; RI:18-21). As
read from the builders and the encoder at `666599cc`, the row of a reaction node R (what enters R) and the edges R
sends are:

| Participant | Edge | Into R or out of R | Sign | Source |
| --- | --- | --- | --- | --- |
| each substrate S | `substrate_of` S -> R | into R | +1 | BPG:13; LRE:54 |
| each substrate S, consumption | `depletes_substrate` R -> S (derived) | out of R | -1 | LRE:51-53, 1226-1236 |
| each product P | `product_of` R -> P | out of R | +1 | BPG:13; LRE:54 |
| each product P of a reversible R | `product_opposes` P -> R (derived) | into R | -1 | LRE:132-134, 1237-1256 |
| each catalyst (protein or entity) | `catalyzed_by` E -> R | into R | +1 | BPG:14; RI:20 |
| each Reactome positive or negative regulator | `activates` / `inhibits` -> R | into R | +1 / -1 | RI:20-21, 597-600 |
| a carrier cosubstrate or coproduct | `cosubstrate_of` C -> R; `coproduct_of` R -> C (derived from the stored edge, no depletion edge) | into / out of R | +1 | LRE:36-41, 1214-1218 |
| a cofactor | `cofactor_of` metabolite -> **protein**, not -> reaction | into the catalyst | +1 | `curated_mechanisms.py:32-34` |
| the redox pool a reaction depends on | `redox_capacity` pool -> R | into R | +1 | `redox_pools.py:24-25` |
| the potential, for a voltage-gated pore | `voltage_gates` VM_c -> R | into R | ±1 | RI:56-58, 871 |
| the cytosolic Ca2+ pool, for a release reaction | `activates` pool -> R | into R | +1 | RI:62-63, 897 |
| a receptor activation node, for a release reaction | `regulates_release` -> R | into R | table's sign | `neurotransmission_regulation.py:10-11` |

**The gene rule's AND/OR is not in the propagation.** "the AND/OR structure of the rule is kept as a reaction
attribute, not expanded, in version 1" (BPG:14-15); every gene of the rule gets its own `catalyzed_by` edge. The rule
is evaluated, "minimum over 'and', maximum over 'or'" (`mechanistic_pathway_learning/graph/brain_expression_descriptors.py:194`),
only for expression (a reaction's cell-class weight), not for the state.

**How the inputs of R combine, as built.** Every edge into R (entry edges apart) is one entry of the stacked
adjacency, valued `sign * weight / total_in_degree[target]` (LRE:1293-1294), the divisor being "the sum of the
weights feeding the destination rather than a count" (LRE:1285-1286), counted per seed over the forward cone under the
registered rule (RR:62-63). In the round the rows' messages are multiplied by their relation's gain and **added into
the target**: `relation_messages = torch.zeros_like(state).index_add(0, self.row_target_index, row_messages)`
(LRE:1717-1723), then `state = ... (relation_messages + node_major_input)` (LRE:1730). So R's state is a share-weighted
**sum** of its substrates', catalysts', regulators' and (for a reversible reaction) negated products' states. The
encoder's docstring states the reading: "a loss of function at an enzyme lowers its reactions' flux and its products
and raises its substrates" and "The in-degree normalisation reads isozymes as partial redundancy (losing one of k
catalysts removes 1/k of the input)" (LRE:55-58). The prior report's S1 (a rate as enzyme times a substrate term)
is the product this sum linearises.

**Consumption is represented**, by the derived `depletes_substrate` edge (reaction -> substrate, -1), for every
`substrate_of` edge except carrier edges ("carriers get no depletion edge", LRE:41; LRE:1226) and except where the
substrate is a currency node (its incoming edges stay; it is the substrate's outgoing edges that are dropped, LRE:34-35).
The reaction-substrate loop S -> R -> S (substrate_of +1, depletes_substrate -1) is the loop of the prior report's S2.

### 2c. The membrane-potential row (9.112; `membrane_potential.py`)

- **Registered build** (`membrane_potential_build` = `computed_from_the_pools`, RR:79-82): "VM_c is computed from the
  six ion pools with the weights of the linearised parallel-conductance (Millman) equation, and the
  changes_membrane_potential edges from the charge-moving reactions are not made, so the divisor at VM_c is 1"
  (RR:81). The law and its linearisation: "V_m = sum_ion ( g_ion / g_total ) * E_ion" and "the law is used in its
  linearised form, which is exact to first order around the resting state" (MP:14-15); "each ion pool feeds `VM_c`
  one edge whose weight is that ion's conductance share times RT/z F" (MP:19-20), rescaled to sum to 1
  (`driving_force_edge_weights`, MP:149-160).
- **Ruled, coded, not in any built graph** (9.112 options (1) and (3), amendment item 37; the build
  `pores_and_clamped_pools`): "Ruled 4 November 2026 (the owner), after the review: options (1) and (3)" (OD:232). Two
  routes into `VM_c`, both under the one relation `driving_force`: (1) a conductance edge from each conductive pore
  **reaction node**, weight "g_i |E_i - V_rest| / g_total in millivolts" (MP:233), sign `sign(E_i - V_rest)`
  (MP:209-213), mixed-cation pores at their own reversal potential (MP:503-516); (3) the cytosolic pool edges weighted
  by the pump-clamped sensitivities, "in magnitude Na+ 1.306, K+ 0.094 and Cl- 0.896 mV", the "three extracellular
  pools take weight 0" (MP:260-283). "No committed graph carries it: the registered membrane_potential_build is still
  item 35's computed_from_the_pools" (MP:258-259). The review's construction (g): "the conductance edges join
  `driving_force`, one relation for `VM_c`'s row, since a relation of their own would add a gain per channel that lets
  training rescale the ratio between the routes" (OD:232).
- **So `VM_c`'s row is a fixed-weight sum**, in both builds: a sum of pool states and (item 37) of pore-reaction
  states, each times a sourced constant, times the one `driving_force` gain. The pore reaction's state stands for
  its conductance change: "(b) its source is the reaction node, a knockout or blocker reaching it through
  `catalyzed_by`, so no new node" (OD:232).
- **What the row cannot carry, as the repository states it**: "the shunt is a change in the gain of `VM_c`'s other
  inputs and no edge into a scalar `VM_c` represents it, under any option below" (OD:232); "What every option still
  misses: the shunt; the pump's own current ...; the cross-ion chloride shift ...; volume ...; calcium" (OD:232); and
  the diagonal-only pool sensitivities: "These are the DIAGONAL of a 3x3 response matrix whose cross-terms are not
  zero ... item 37 registers the diagonal alone" (MP:84-86).

### 2d. Binding, occupancy and compound entry (item 29, 37h, 37j, 37k; `drug_entry_nodes.py`)

- **As built**, a compound is an entry node with one `targets` edge per target, the edge's weight being "the seed's
  magnitude (a share of the [compound]'s one mechanism target among that target's components)" (DEN:8-9), set per
  edge from the entry table (ED:691-699). The message is "sign * weight * gain_entry * h_source" with "one positive
  gain per channel for each entry relation" (LRE:97-99); the entry node "holds its own input at every step" (LRE:102-103).
  **Occupancy is not computed in the model path**: `grep occupancy` finds no line in `experiments/run_main_model.py` or
  in LRE; the study sheet's equation table lists "Occupancy (not a model input) | θ = C / (C + K)" (SS:228).
- **Registered, not built**: item 29, "occupancy is the magnitude" (PR:2546) with "`occupancy = C / (C + Kd)`"
  (PR:2488); 37h's occupancy split over Ki, Kd, IC50 and EC50, with a learned class fallback (PR:3206-3249); 37k, "The
  seed split is the occupancy split of 37h ..., the sourced-ratio version renormalised to 1 per [compound]" and "Dose
  enters through concentration ... and a concentration sweep gives the multiple readouts" (PR:3365-3369).
- **Where occupancy sits relative to the loop**: computed before it, as an input weight. The study sheet's case 5:
  "occupancy can be a per-[compound] input weight computed before the loop" (SS:371); 9.81's review: "Drug `targets`
  and `binds` already saturate through occupancy at the input (amendment item 29)" (OD:201).
- **Endogenous ligand occupancy inside the graph is linearised as a sum.** A receptor's activation node is fed by the
  gene (`member_of`, +1) "and so does its endogenous ligand outside the cell (activates, +1; the linearisation of
  occupancy x expression around baseline is the sum of the two)" (`neurotransmission_regulation.py:8-10`).
- **Competition at one site**: "the node then carries the sum of their signed magnitudes"
  (`experiments/build_combined_perturbations.py:99-100`, per the prior report); the inventory's case 1, "Registered
  limit: 'competition is saturable and so cannot be a relation inside a linear propagation'" (NI:23).
- **Plasma binding**: `sequesters` carrier -> compound, sign -1 (DEN:13-14), weight registered as "(1 - fu) times the
  carrier's share of the binding, with fu an attribute of the [compound] node" (PR:3300-3301); not built (no `fu`
  term in DEN or `experiments/build_drug_entry_node_variant.py`, by `grep`).

### 2e. Complexes and their members (decision 4.2 / item 30; 9.97; the inventory's case 3)

- **Wiring**: "A complex is a `protein_entity` node that its members reach by `member_of` and that reaches reactions by
  `catalyzed_by`, `activates`, `inhibits` and `substrate_of`, so a response travels gene -> complex -> reaction"
  (PR:2426-2428). In the linear round the complex's state is the share-weighted sum of its members' states through
  `member_of` (section 2b's combination). OmniPath complexes are not nodes: "Protein complexes written as A_B_C are
  expanded to their member genes" (BPG:22-23).
- **Conjunction against disjunction is not marked in the graph**: "542 entities need all members, 238 need any one ...
  'nothing in the graph tells them apart'" (NI:25). Sets (DefinedSet, CandidateSet) are entities of the same type:
  "a DefinedSet or a CandidateSet, which is a disjunction ('one of these') rather than a machine"
  (`mechanistic_pathway_learning/graph/complex_descriptors.py:17-18`).
- **Decision 4.2's complex gate is on expression, not on the state**: "a complex takes its limiting member's
  expression, per class, at the complex node itself" (OD:52), the minimum taken "on the raw nCPM with the relative
  weight formed afterwards" (OD:52). Under the limiting-step rule the class weights leave the loop and enter as the
  bottleneck b, "b(t) = max over routes to t of min over nodes n on the route of w(n)" (LRE:318-321), which
  "multiplies the settled state once" (LRE:346-348); 37f (6) moves "the bottleneck and the pH ceiling inside the loop"
  (PR:3139-3140).
- **The signed minimum was ruled out**: "the conjunction minimum of the message-passing encoder, taken over a signed
  field (a 'signed AND'), is 'better handled by a different control'" (OD:201). The message-passing encoder (a
  robustness model) keeps it: `DEFAULT_CONJUNCTION_RELATIONS = ("member_of",)`
  (`mechanistic_pathway_learning/models/relational_message_passing_encoder.py:85`), `conjunction_aggregation: str =
  "minimum"` (same file :164).
- **9.97's conjunction (case 9) was ruled linearised, per edge**: "Q2, the G beta gamma conjunction, 'fourth option
  accepted' ...: plain positive edges weighted by resting Gs activity, the linearisation of the conjunction at rest,
  the weight to be sourced" (OD:217). The 8 November pass: "no sourced resting-Gs weight was found after four sources"
  (OD:217). The held branch `d15faa79` types the edges as a relation of their own (section 1b).
- **The alternative member (VAMP1 beside VAMP2)** splits one membership weight by expression:
  "weight(alternative -> entity) = s * w, weight(primary -> entity) = (1 - s) * w, s = a / (a + p)"
  (`curated_mechanisms.py:125`).

## 3. Parameter granularity: what is learned, sourced or fixed, and at what grain

"Per edge" below means one value for each graph edge (or each compound-target pair, which is one `targets` edge).

### 3a. Learned, as built (the encoder at `666599cc`)

| Parameter | Shape (grain) | Code |
| --- | --- | --- |
| relation gain | `gain_logit` [R, C]: **per relation and channel**, every edge of a relation sharing it; `relation_gain` = `maximum_gain * sigmoid` (signed relations) or `* tanh` (`binds`) | LRE:1101-1105, 1302-1307; SS:160: "The operator's 476 gains (28 relations × 17 channels) are each shared by every edge of their relation" |
| entry gain | `entry_gain_logit` [entry relations, C]: per entry relation (`targets`) and channel; "Shared across [compounds], so it is not any one [compound]'s potency or affinity" | LRE:1135, 1706-1708; SS:193 |
| input weight | `log_input_weight` [C]: per channel | LRE:1106-1107 |
| pH sensitivity and width | `log_ph_sensitivity`, `ph_activity_width_logit`: per compartment | LRE:904, 910-911 |
| store sensitivity | `log_store_sensitivity`: per calcium store | LRE:930 |
| readout | `channel_expansion` [C, D], `output_gate`, `descriptor_gate`: per channel and per node feature column | LRE:1110-1118 |
| cross-relation mixture | per node type and channel; off in the registered model ("`CrossRelationAggregator` | in the loop | off (`mean`)", NI:58) | LRE:614, 620 |
| edge gates | "One logit per gated edge" (`mechanistic_pathway_learning/models/edge_gates.py:108`): **per edge**, but not in the registered model: "Without it (the registered model) nothing below changes" (LRE:776-777); "they are not registered and the cone divisor of 9.16 refuses them" (OD:200) | edge_gates.py:107-121 |

### 3b. Learned, as decided (registered or ruled, not built)

| Parameter | Grain | Registration |
| --- | --- | --- |
| headroom fallback | **per relation type**, only where no headroom is sourced | "(4) a learned headroom per relation type as the fallback where no value is sourced, and none where no ceiling exists" (PR:3135-3136) |
| affinities | **per compound-target pair** (one `targets` edge), learned inside clamps | "The affinities are learned from the first build, inside their clamps ... each initialised at the midpoint of its range" (PR:3187-3192); "The affinities and the pairs that have none are `[P 10]`" (PR:3247) |
| unsourced affinity | per pair: "a pair with no sourced value starts at the median of the sourced pairs of its class in log space, with a per-pair offset shrunk toward the class value and a soft clamp" | PR:3218-3220; class statistics `[P 11]` |
| D2 headroom | per node, learned inside a measured range | "D2 is learned inside its measured occupancy range the same way" (PR:3197) |
| carrier share, unsourced | per compound offset on a class median | "an unsourced share is learned from the class median in log space with a per-[compound] offset and a soft clamp" (PR:3306-3308) |
| albumin form shifts | shared: "at most three shared parameters carry how albumin's affinity differs between forms" | PR:3328-3329 |
| pH optimum and width per protein | **per node** (protein), where no optimum is sourced | "an optimum and a width learned per protein and shared across every compartment the protein acts in" (OD:256) |
| secondary coupling | shared: "the secondary coupling gain constrained to at most the primary", "as `couples_primary` gain times sigmoid(theta), which adds no parameter" | OD:200 |
| family-level mechanism gate (37i) | **per compound**, one binary gate shared over that compound's `targets` edges to the adult central sodium-channel isoforms | "**So the registered form is one binary gate per [compound]**, a hard yes-or-no gate of the kind decisions 9.57 and 9.62 (e) build" (PR:3269); registered |
| contested-pair gate (9.122) | **per contested pair**, one categorical choice among the pair's per-source edges, "chosen once for all cell classes" | "one categorical gate per contested pair, at most one asserted claim open, chosen once for all cell classes" (OD:242); ruled, "to become part of the registered model by an amendment of its own (drafted, not registered)" (OD:242). Whether its edges lie inside the loop or only on entry edges was not established here (the row was read for its grain only) |

The rule on bounds: "A learned parameter is clamped to whatever bound its own evidence supplies, and one with no bound
of any kind stays fixed" (PR:3167-3168), "enforced by a bounded transform rather than by projection" (PR:3174-3175).
The rule against per-node parameters was withdrawn: "The design rule that once ruled out every per-node parameter was
withdrawn on 7 December 2026 (9.135)" (SS:160).

### 3c. Sourced or fixed constants

| Constant | Grain | Where |
| --- | --- | --- |
| edge sign | per edge | the `sign` column (BPG output; ED:719) |
| edge weight | **per edge**, the `weight` column, 1 where absent: today "the driving-force edges of the computed membrane-potential build, whose weights come from the linearised voltage equation" (ED:687-689), and the `targets` magnitudes, "a mechanism edge replaces one seed, so it carries that seed's magnitude" (ED:692) | ED:686-703; enters the adjacency "as a **share**, weighting the edge and its destination's divisor together" (LRE:1184) |
| conductance and pool weights of `VM_c`'s row | per edge, from cited constants: "The weights are fixed numbers from a cited source and are not fitted" (MP:20-21) | MP:149-160, 216-283, 503-522 |
| alternative-member split | per edge, from expression: `s = a / (a + p)` | `curated_mechanisms.py:125` |
| stoichiometric coefficient | **per edge** (reaction edges), read only by the bottleneck's demand: "Item 20's per-edge stoichiometric demand. The graph build writes `stoichiometric_coefficient` on its reaction edges" | PR:2236-2237; LRE:1590-1600; ED:724 |
| resting-Gs weight on G beta gamma -> cyclase edges | per edge, ruled, "the weight to be sourced"; none found | OD:217 |
| `(1 - fu)` times carrier share on `sequesters` | per edge, registered, not built | PR:3300-3301 |
| headroom | **per node**, sourced: "(3) a sourced upward headroom per node wherever one can be sourced, by 37e, which is `[P 13]`"; "Headroom stays one value per node" | PR:3134-3135; PR:3102 |
| Hill coefficient of a ligand-gated population | per node (population), sourced, else 1 | "A ligand-gated population's Hill coefficient is sourced and not assumed to be 1" (PR:3093-3094); `[P 7]` (PR:3120) |
| floor | every node: "(2) a floor at -1 for every node" | PR:3133-3134 |
| fraction unbound `fu` | per compound node, a constant: "`fu` stays a constant in the confirmatory model" | PR:3353 |
| cell-class weights w [N, Q] | per node and class, from expression; enter as the bottleneck b | LRE:68-70, 318-321 |

### 3d. Per-edge quantities proposed and not ruled

Decision 9.81's 6 November note, "the session's reasoning on Opus ... not research" (OD:201), proposed per-edge
saturation constants: "**The specification would list, per edge**: relation, source and target; K; the source's resting
concentration S0 with its compartment; where each was read; e; and whether the nonlinear map is applied or only e"
(OD:201), with "Level 1 puts e on each annotated edge as a fixed weight with no nonlinearity ... adding no learned
parameter" and "Level 2 is a per-edge nonlinear map" (OD:201). "Nothing here is ruled, and the per-edge list waits on a
Fable pass the owner has not yet asked for" (OD:201). On 9 December 2026 the owner accepted per-edge saturation (the
task text; not yet recorded in the repository at `666599cc`, by `git grep "Per edge saturation"`, which finds nothing).

### 3e. The owner's earlier statements on per-edge parameters

- 9.80, 24 October 2026: "I don't need full per edge coupling strengths though, just on certain relation types,
  right?" (SS:315); ruled 7 December 2026 to option (a), which "adds no parameter" (OD:200), over (b) "per
  receptor-family strengths (257 parameters ...)" and (c) "per-edge strengths (668, or 668 C)" (OD:200).
- 9.112's review on its conductance edges: "a relation of their own would add a gain per channel that lets training
  rescale the ratio between the routes" (OD:232), and "neither option adds one per edge, since the membrane-potential
  and ion-pool layers carry no edge gate ... and edge weights are fixed by the build" (OD:232).

### 3f. Reading the owner's constraint against what is already held (derived here from the tables above)

- Reading (i), no new **learned** parameter per edge: the as-decided design already learns per-edge values on one
  relation, `targets` (affinities, PR:3187-3192, and the per-pair offset, PR:3218-3220), all entering before the loop
  as the input's size. Inside the loop every learned parameter is per relation type (gains, headroom fallback), per
  channel, per compartment or store, per node (9.135's pH optimum and width, D2's headroom), or shared. Two gates
  have a grain finer than a relation and coarser than an edge: 37i's binary gate is per compound over a set of
  `targets` edges (PR:3269), and 9.122's categorical gate is per contested pair over that pair's per-source edges
  (OD:242, drafted amendment, not registered).
- Reading (ii), no new per-edge quantity of any kind: the as-decided design already holds, per edge, the sign, the
  `weight` column (driving-force and conductance weights, `targets` magnitudes, the alternative-member split), the
  stoichiometric coefficient, the relation type and its two endpoints' node types; ruled and to be sourced, the
  resting-Gs weight (OD:217); registered, the `sequesters` weight (PR:3300-3301). It holds no per-edge K, S0 or
  elasticity: those are 9.81's unruled proposal (section 3d).

## 4. `docs/nonlinearity_inventory.md`: each case, its shape, and how it stands

The inventory's counts are history: "taken on `data/processed/graph_full_neuronal_split_binders_drugs_v4_enzymes`
... on 21 October 2026" and "this document's counts are restated on neither build" (NI:6-15). "Shape" is the
repository's own word where it gives one (quoted); otherwise it is marked derived here.

| # | Case (NI:20-31) | Shape | How it stands |
| --- | --- | --- | --- |
| 1 | Competition between [compounds] at a shared site | **shared denominator (a ratio)**: "Occupancy by two ligands at one site is a ratio, so one [compound]'s effect is divided by the other's concentration over its affinity" (SS:367) | left: "Registered limit: 'competition is saturable and so cannot be a relation inside a linear propagation'" (NI:23); as built, two parts on one node carry "the sum of their signed magnitudes" (`experiments/build_combined_perturbations.py:99-100`) |
| 2 | Partial agonism, PAMs and NAMs | **product**: "scaling the endogenous ligand's state rather than adding to it", which "is not linear" (NI:24); "A pure PAM does nothing without its orthosteric ligand: a product, not a sum" (SS:368) | not ruled; 9.81's review: cases 2, 4, 6, 9 and 10 are "the shape of ... a gain that depends on another state" (OD:201); as built, 357 entry rows at +0.5 and 19 at -0.5 (NI:24, history) |
| 3 | Conjunction of complex members in propagation | **minimum** (all members) or **maximum** (any member): "An all-members complex is a minimum and an any-member one a maximum; a weighted sum is neither" (SS:369) | open: "nothing in the graph tells them apart" (NI:25); the signed minimum ruled out, "better handled by a different control" (OD:201); 4.2 gates expression, not state (NI:79-85) |
| 4 | Receptor adaptation | **product**: "A state-dependent gain, so a product of two states" (NI:26) | not represented; adaptation design open under 9.118 ("the design is open", per the prior report, OD:238) |
| 5 | Knockout against inhibitor; occupancy | **saturating ratio of one variable**, C / (C + K) (PR:2488); computed before the loop: "occupancy can be a per-[compound] input weight computed before the loop" (SS:371) | registered as an input (item 29), not built (section 2d) |
| 6 | Compartment pH ceiling | **product** (a gate multiplying a node's state by a function of the proton node's state): `state = state * self.compartment_ph_weight(settled)` (LRE:1769) | ruled inside the loop, 37f (6) (PR:3139-3140); as built after the loop and "never calibrated" (NI:56) |
| 7 | Dosage asymmetry | **other** (a non-odd, non-homogeneous pointwise map): "the response is positively homogeneous of degree one" (NI:29) | 37f (2)'s floor at -1 registered; 9.110 open, its option (2) "a pointwise map on each node's own state inside the loop, with one slope for a rise and another for a fall" (OD:230) |
| 8 | Multistability, hysteresis, oscillation | **other** (a property of the loop, not an aggregator) | 37f removes the clamp; item 40 reads the branch from rest; 9.138's search deferred (PR:4053-4057) |
| 9 | G beta gamma raising a cyclase's Gs-stimulated activity | **product (conjunction of two states)**: "dependent on coincidental activation by Gs alpha" (NI:30) | **ruled linearised**: "plain positive edges weighted by resting Gs activity, the linearisation of the conjunction at rest, the weight to be sourced" (OD:217, 8 November 2026); the inventory's own row (written 2 November) still reads "the device is an open design question" (NI:30), which predates that ruling |
| 10 | A [compound]'s effect depending on the genome | **product**: "Nothing scales one perturbation's action by another's state, which is the same shape as cases 2 and 4" (NI:31) | open, 9.108 (OD:228) |

**Other non-sum relations the repository names that the inventory does not list** (each a reading of the cited line):

- **The membrane potential** is a conductance-weighted average, "V_m = sum_ion ( g_ion / g_total ) * E_ion" (MP:12):
  a **ratio** (shared denominator g_total), used linearised (MP:14-15); its shunt, "a change in the gain of `VM_c`'s
  other inputs", has no edge (OD:232).
- **Endogenous ligand at a receptor**: "occupancy x expression", a **product**, linearised as "the sum of the two"
  (`neurotransmission_regulation.py:9-10`).
- **Store content on release**: "the interaction of channel opening with store content, which a linear propagation
  cannot carry" (LRE:405-406), a **product** applied after the loop (`calcium_store_weight`, LRE:1453-1466).
- **The limiting-step bottleneck**: a **max-min**, "b(t) = max over routes to t of min over nodes n on the route of
  w(n)" (LRE:321), on expression, after the loop as built, inside it per 37f (6).
- **The gene rule**: "minimum over 'and', maximum over 'or'" (`brain_expression_descriptors.py:194`), on expression only.
- **A rate as enzyme times a substrate term**: the encoder's own reading is linearised mass action, "substrate_of
  (metabolite -> reaction, +1, mass action)" (LRE:54); the product is the prior report's S1.

**Derived here** (`derived_checks.py`, D1-D5): in fractional units a product of factors, prod(1 + x_i) - 1, gives 0
at rest and leaves an untouched input neutral (D1), is not odd (D2: 0.56 against 0.44), has a slope in one factor of
1 plus the other factor's change, above 1 whenever the other rises (D4), and does not equal the sum of its one-input
responses (D5: 0 against -0.25 for +0.5 and -0.5, the prior report's S1). A minimum is not odd either (D3).

## 5. Registered sentences a non-sum operator inside the loop would contradict or need amended

Each entry quotes the sentence, says whether it is registered (PR, RR), ruled (OD), or a code comment, and what in it
an operator other than a sum inside the loop touches. "Touches" is a reading, not a proposal.

### 5a. Amendment item 37f (registered 23 November 2026, not built)

- "(1) saturation inside the fixed-point loop, soft (Michaelis-Menten or Hill), so that a chain of saturated steps keeps
  a nonzero gradient" (PR:3132-3133). Names saturation of a sum and no other operator. The prior report lists "a sum
  over parallel routes of products of required edge factors" and "the parallel-conductance law as the node function of
  the membrane potential" among the "additions that would need an amendment" (its section 2).
- "(2) a floor at -1 for every node" (PR:3133-3134) and "(3) a sourced upward headroom per node ... (4) a learned
  headroom per relation type as the fallback" (PR:3134-3136). The owner's ruling of 9 December 2026 (saturation per
  edge) is not yet in the repository (section 3d); (3) and (4) as written are per node.
- "(6) the bottleneck and the pH ceiling inside the loop" (PR:3139-3140): the pH ceiling is a product of two states
  (section 4, case 6), so 37f already registers one product inside the loop.
- "(7) the damped iteration replaced by a root-finder with implicit differentiation, started from rest" and, replaced
  by item 40, "Only stable roots enter a prediction" (PR:3141-3146).
- "What this leaves owed": "Decision 9.81's four counts, a count of positive-feedback cycles and the scoping of which
  node kinds can take a sourced headroom come before the build" (PR:3153-3155).
- The divisor: the `normalisation` rule "and its test leave in the commit that puts saturation inside the loop, since a
  linear map without the divisor can have no stable state" (PR:3160-3162). What replaces the divisor's per-edge share
  is not registered (the prior report's open choice O4).

### 5b. 37g, 37h, 37j, 37k, item 29: bounds and occupancy

- 37g: "A learned parameter is clamped to whatever bound its own evidence supplies, and one with no bound of any kind
  stays fixed" (PR:3167-3168), "enforced by a bounded transform rather than by projection" (PR:3174-3175). Any
  learned parameter of an operator falls under it.
- Item 29: "occupancy is the magnitude" (PR:2546), "`occupancy = C / (C + Kd)`" (PR:2488); 37k: "the sourced-ratio
  version renormalised to 1 per [compound]" and "Dose enters through concentration ... and a concentration sweep gives
  the multiple readouts" (PR:3367-3369). These place occupancy at the input, before the loop.
- 37i: "The state dependence of the binding is a stated limit of a steady-state response" (PR:3278).
- 37j: "the weight is (1 - fu) times the carrier's share of the binding, with fu an attribute of the [compound] node"
  (PR:3300-3301); `[R 4]` ruled "`fu` stays a constant in the confirmatory model" (PR:3353).

### 5c. Items 40 and 42 (registered 7 December 2026)

- Item 40 (4): "**Stable** means the relaxation settles on the state; that is stability under equal response rates,
  which is the criterion registered" (PR:4028-4030), and "**Stability and the iteration** ...: the undamped iteration
  settles on a state only where every eigenvalue of the map's Jacobian has magnitude below one; while the gain clamp
  stands every eigenvalue is at most 0.9, so it always does. When the clamp is removed (37f (5)) ... (4)'s stability
  test, once built, reads the continuous-time condition. (The session's reasoning from linear stability theory, not a
  source reading.)" (PR:4038-4044).
- Item 40 (1): levels "evenly spaced in the input's own units" (PR:4004-4005); "The full exposure is the [compound]'s
  therapeutic input under items 37h and 37k once they are built" (PR:4005-4006).
- Item 40 (6): "37f (1) to (6) stand: saturation, the floor, the headroom and its fallback, the clamp removed, and the
  bottleneck and pH ceiling inside the loop" (PR:4053-4055).
- Item 42 (1): "A fixed point of the encoder's round, h = P(sum_r gain_r S_r h + u), P being the extracellular pool's
  mean and the presence mask" (PR:4123-4124); "**In this build only**, the 0.9 gain clamp and the `normalisation`
  divisor stay (9.157 (b)), because a linear map without them can have no stable state; with them the map is a
  contraction with one fixed point" (PR:4125-4128); "from the saturation commit on the solver does not assume
  uniqueness" (PR:4130).
- Item 42 (2): "with coefficients per perturbation (per seed column under the registered `forward_cone`
  normalisation)" (PR:4134-4135).
- Item 42 (3): "The guarantee: while the gain clamp stands one round contracts by at most q = 0.9 in the max norm, so
  every node settles within (rtol M + atol)/(1 - q) of the fixed point" (PR:4147-4148). The rtol of 1e-12 rests on
  this guarantee ("1e-12 keeps the reach-threshold guarantee below and 1e-10 does not", PR:4145-4146).
- Item 42 (4): "This holds until the saturation commit, after which item 40 (4) replaces it" (PR:4159-4160).
- Item 42 (5): "The claim item 7 supports, the subthreshold steady state, stands" (PR:4165-4166).

### 5d. Decision 9.81 (OD:201): the review and the 6 November note

- Review (i): "An operator belongs on the target side, on the compressed rows after the product, which keeps the
  registered `forward_cone` path; a source-side operator needs the stacked layout the cone normalisation refuses
  (`:765-769`)" (OD:201). The cited lines are of `main` 285c6ae; at `666599cc` the refusals are at LRE:941-949.
- Review (ii): "**The 1-Lipschitz claim holds for pointwise maps and for a minimum over members and fails for a gain
  that depends on another state** ... a product of two states has no 1-Lipschitz bound, so uniqueness is no longer
  guaranteed. Those cases enter either as a two-pass gate (the gate read from a settled first pass and held fixed in a
  second, each pass a contraction) or as a gate reading a quantity constant within a perturbation, such as an entry
  node's state, which is held at its input" (OD:201). Derived here, D4: the product form's slope is 1 + y.
- Review (iii): "Multistability (case 8) is excluded by the contraction, by design" (OD:201); 37f and item 40 have
  since admitted several states (PR:3141-3146, 4045-4050).
- Review (iv): "The closed form named in `tested_models` is used in practice as `encoder.response()` at fixed gains
  ..., which a contracting nonlinear loop also gives; what is lost is independence of the seed magnitude, and
  per-seed exactness only for perturbations with more than one seed" (OD:201).
- "**The constraint that stays**: a statistic taken across the messages into a node must be odd, because a non-odd one
  is sign-biased and silences the falling branch (the `MIXTURE_STATISTICS` comment); that binds aggregation and does
  not by itself forbid a map applied pointwise" (OD:201). The comment it cites: "Every statistic offered here is odd,
  f(-x) = -f(x). The reason is the sign bias of the alternatives, not a symmetry requirement on the response"
  (LRE:170-171), and "The sign bias needs a set of messages in which an untouched neighbour contributes exactly zero, so
  it constrains a statistic taken across the messages into a node" (LRE:180-181). Derived here: a product or a
  minimum across inputs is a statistic across messages and is not odd (D2, D3); in the product form an untouched input
  contributes the factor 1 (D1).
- 6 November note (2): "**The physiological map is not 1-Lipschitz on the falling branch.** ... f(x) = e x / (1 + (1 -
  e) x) ... f'(-1) = 1/e ... Keeping the contraction then needs a gain at most 0.9 e on that edge, or the slope capped at
  1 on the falling branch, which is a numerical choice that departs from the physiology" (OD:201).
- 6 November note (3): "**Saturation belongs to the edge, not the node** ... A saturation constant belongs to one
  ligand acting on one protein ... `encodes`, `regulates_transcription_of`, `member_of`, `product_of` and the electrical
  `driving_force` have no binding constant and stay linear" (OD:201).
- 6 November note (4): Level 2's per-edge map "depends on the source's state and differs edge by edge, the source-side
  shape the registered `forward_cone` normalisation refuses ... The edge gates already have a per-edge values path,
  and it refuses `forward_cone` as well (`linear_response_encoder.py:772`: a cone divisor for per-edge values 'is not
  built')" (OD:201); at `666599cc` that refusal is LRE:946-949.

### 5e. 9.112, 9.97, 9.110, 4.2 and the inventory

- 9.112, ruled (1) and (3) (OD:232): the conductance edges under `driving_force` with fixed weights and "(g) ... one
  relation for `VM_c`'s row"; the shunt "no edge into a scalar `VM_c` represents it, under any option below".
  Registered value: `membrane_potential_build` = `computed_from_the_pools` (RR:79-82), item 35, "The membrane potential
  is computed from the ion pools and the reaction edges are not made" (PR:2677). The pores_and_clamped_pools build "is
  still item 35's computed_from_the_pools ... and no graph carries item 37 yet" (MP:76-77). A conductance-weighted-average
  node function at `VM_c` would replace the ruled linearised row.
- 9.97 Q2 (OD:217): "the linearisation of the conjunction at rest", ruled 8 November 2026.
- 9.110 (OD:230), open: option (2) "gives up linearity: the closed form that `tested_models` names as the reason the
  linear-response encoder is the tested model, and the exactness of summing per-seed columns under `forward_cone`".
- 4.2 / item 30 (OD:52; PR:2422-2470): the complex gate is the limiting member's expression at the complex node; the
  signed minimum ruled out (OD:201).
- NI:25 (case 3) and NI:30 (case 9): see section 4.

### 5f. Registered rules (`configs/registered_rules.json`)

- `tested_models`: "The registered reason is that only the linear-response encoder has a closed-form steady state, so
  only there can the sensitivity of a label to a sign-disputed edge, and hence whether a disputed sign is identifiable
  at all, be read without a training run" (RR:28). 37f's saturation already ends the linear closed form; 9.81's review
  (iv) reads the closed form as `encoder.response()` at fixed gains (section 5d).
- `normalisation` = `forward_cone`: "Each edge is divided by the destination's in-degree summed over every relation,
  counting only the edges whose source the seed can reach, per seed" (RR:62-63); leaves in the saturation commit (5a).
- `membrane_potential_build` = `computed_from_the_pools` (RR:79-82).

### 5g. Code comments that state properties a non-sum operator would end

- LRE:30-31 (the docstring's linear round and its contraction: "gains are bounded by contraction < 1, so the
  transition is a contraction in the max norm, the fixed point is unique").
- LRE:363-367 (the limiting-step rule keeps "zero input still gives exactly zero output" and "the response stays
  positively homogeneous of degree one").
- LRE:583-590 (the aggregator: "The contraction survives"; "it loses additivity, which linearity had supplied").
- LRE:1667-1668 and LRE:1754 (`response`: "The update is a contraction by construction ... so it has one fixed point"; "a
  perturbation's response is the sum of its seeds' columns").
- RF:13-23 ("nothing in it couples two columns"; "under forward_cone a perturbation's columns are its seeds and its
  response is their sum") and RF:38-43 ("Nothing here checks it, because on the encoder this is built for the map is a
  contraction ... The check belongs with saturation inside the loop (37f (1))").
- `neurotransmission_regulation.py:9-10` ("the linearisation of occupancy x expression around baseline is the sum of
  the two").
- MP:14-15 and MP:33 ("the law is used in its linearised form"; "A model run to a fixed point under a contraction
  bound cannot show excitability").

### 5h. The operators the repository itself names, against the two readings of the constraint

Readings: (i) no new **learned** parameter per edge; (ii) no new per-edge quantity **of any kind** beyond what the
design already holds (section 3f lists what it holds). "Meets" is read off the grain the cited text gives; where the
text gives none, the cell says so. None of these is proposed here.

| Operator, as the repository names it | Where | Per-edge quantity it needs | (i) | (ii) |
| --- | --- | --- | --- | --- |
| a pointwise map on each node's own state (one slope up, one down) | 9.110 option (2), OD:230; 9.81 review: "does not by itself forbid a map applied pointwise", OD:201 | none named; its slopes are per node or shared as written | meets | meets |
| soft saturation with a headroom per node, learned fallback per relation type | 37f (1)-(4), PR:3132-3136 | none | meets | meets |
| saturation per edge with K, S0 and e | 9.81 note (3): "The specification would list, per edge: relation, source and target; K; the source's resting concentration S0 ...; e" (OD:201); unruled, and the owner's acceptance of 9 December is not in the repository | K, S0, e per edge, sourced | meets if sourced, as the note writes it | does not meet: K, S0 and e are not held now |
| minimum over a complex's members | case 3 (NI:25; SS:369); `member_of` minimum in the robustness encoder (`relational_message_passing_encoder.py:36-46`) | none for the minimum itself; telling an all-members complex from an any-member one is "nothing in the graph" (NI:25), so a marker per complex node would be new | meets | meets for the minimum; a conjunction/disjunction marker would be per node, not per edge |
| two-pass gate, or a gate reading a quantity constant within a perturbation | 9.81 review (ii), OD:201 | none named | meets as written | meets as written |
| linearisation of a conjunction at rest, weighted by a resting activity | 9.97 Q2, OD:217 ("the weight to be sourced") | one sourced weight per edge, in the existing `weight` column | meets (sourced) | ruled already, so held by the as-decided design |
| conductance-weighted average at `VM_c` | the law at MP:12; used linearised (MP:14-15); 9.112 (g) one relation for the row (OD:232) | g_i per pore edge; the held weight is g_i |E_i - V_rest| / g_total (MP:233). Derived here: g_i / g_total = weight_i / |E_i - V_rest|, with E_i and V_rest per ion constants in MP, so the ratio is recoverable from what is held | meets | meets by that derivation (needs no new per-edge number) |
| occupancy C / (C + Kd) at the input | items 29, 37h, 37k (PR:2488, 2546, 3367-3369) | Kd per compound-target pair: registered and learned in clamps | already registered (per pair, before the loop) | already registered |
| a product of factors, prod(1 + x_i) - 1, with no parameter | derived here (D1-D5); the repository names the shape for cases 2, 4, 6, 9, 10 ("a gain that depends on another state", OD:201) | none | meets | meets; but not odd (D2), not superposable over seed columns (D5), slope 1 + y unbounded by 1 (D4), against 9.81 review (ii) and the oddness constraint (5d) |
| a categorical choice among a contested pair's per-source edges | 9.122, OD:242 (drafted amendment) | one choice per contested pair | per pair, not per edge | per pair, not per edge |

## 6. Where in the code an operator would live (as built at `666599cc`)

- **The round**: `propagation_round`, defined inside the encoder's `response` method (LRE:1711-1736). Its parts in order:
  (a) the compressed product, `adjacency_product("compressed", ...)`, times `row_gain` and, under `forward_cone`,
  `cone_row_ratio`, then **`index_add(0, self.row_target_index, row_messages)`** (LRE:1717-1722), the sum into each
  target; (b) the alternative stacked path giving per-relation messages [R, N, B, C] to `CrossRelationAggregator` as `self.cross_relation_mixture`
  (LRE:1723-1726), off in the registered model and refused under `forward_cone` (LRE:943-945); (c) the entry edges
  `index_add`ed apart (LRE:1727-1728); (d) the product rule's node weight (LRE:1729-1730, off under `limiting_step`);
  (e) `state = (1.0 - self.damping) * state + self.damping * (relation_messages + node_major_input)` (LRE:1731); (f) the
  pool mean (LRE:1732-1733) and (g) the presence mask (LRE:1734-1735).
- **The compressed rows**: built at LRE:993-1001; "the stacked rows that hold an edge, as their own matrix [K, N] with
  the relation and target of each row" (LRE:993-994). A row is one (relation, target) pair; one row's message is
  already a sum over that relation's edges into that target.
- **The per-entry table**: `expanded_adjacency_entries` (LRE:1205-1273) returns per entry "row (relation * N +
  target), source, target, relation, sign, weight, and origin, the index of the graph edge the entry was read from"
  (LRE:1209-1211); `normalised_adjacency_values` (LRE:1276-1300) turns them into values.
- **The per-edge values path**: `gated_slot_values` (LRE:1889-1897) recomputes every entry's value from "every entry's
  weight times its edge's gate" (LRE:1890) each forward; it exists only with edge gates and "is not built" for a cone divisor
  (LRE:946-949).
- **The `forward_cone` refusals**: LRE:941-949 (the task's ":765-772" is the same code at `285c6ae`, checked with
  `git show 285c6ae:...`).
- **Per-seed columns**: `cone_columns` (LRE:1319-1342), "forward_cone makes one column per seed" (LRE:1323); summed after
  the solve (LRE:1754-1756).
- **After the loop as built**: the bottleneck (LRE:1757-1766), `compartment_ph_weight` (LRE:1404-1427, applied at
  LRE:1768-1769), `calcium_store_weight` (from LRE:1453, applied at LRE:1770-1771). 37f (6) moves the first two
  inside.
- **The gains**: `relation_gain` (LRE:1302-1307), entry gain at LRE:1706-1708.
- **The root-finder**: `solve_to_the_fixed_point` (LRE:1776 on) calls `anderson_by_column`, `attach_implicit_gradient`,
  `settled_by_node` (RF; imported at LRE:115). It takes the round as a map and needs no change of interface for a
  different round; what it assumes is stated in 5g (columns independent; no stability check).
- **The exposure ramp prototype**: "This module implements rules (1) to (5) of item 40 on any update map F(h, u)"
  (ER:7-8); "nothing in ... linear_response_encoder.py or in the trainer ... calls it" (ER:9-10); stability by
  `relaxation_growth_rate` (ER:38-41; defined at ER:283).
- **The message-passing encoder's conjunction** (robustness model only): `conjunction_aggregation` "minimum",
  "soft_minimum" or "mean" over `member_of` (`relational_message_passing_encoder.py:36-46, 84-85, 164`).

## 7. Checks run, and what could not be established

**Citation check** (`cite_check.py`, output `cite_check_output.txt`, run on the worktree at `666599cc`): 385
citations parsed in sections 0 to 6; 229 have a quotation written right before them; their 258 fragments (split on "...") were searched
for at the cited lines plus or minus two. 257 are there. The one left, BPG:79-91, is the checker's own artefact: it
strips a line's leading "#" as layout, so the code's comment "# decision 9.86, appended ..." no longer matches the
quotation's "#"; the lines were read by eye and hold. The first runs found wrong line numbers, corrected in this
report: PR:4126 (was 4120-4121), BPG:79-91 (65-77), DEN:59 (55-56), RI:789-790 (798-799), MP:12, 14-15, 33, 76-77,
84-86, 233, 258-259 (each a few lines off), PR:3353 (3347), LRE:30-31, 54, 115, 321, 1323, 1667-1668, 1717-1735,
1754-1771, 1890, RF:38-43 (41-46), ER:38-41 and 283 (43-46). One quotation was wrong and is replaced: the per-edge
values path's docstring reads "every entry's weight times its edge's gate" (LRE:1890). The 156 citations with no
quotation right before them are locations; those of section 6 and the parameter locations of section 3a (LRE:776,
904, 910, 930, 1101-1107, 1110, 1135, 1184, 1237-1256, 1293-1294, 1302-1307, 1590-1600, 346-348) were read by eye.
The remaining location-only citations of sections 1 and 2 were not each re-read in this pass.

**Derived checks** (`derived_checks.py`, output `derived_checks_output.txt`): D1 a product of factors is 0 at rest
and an untouched input is neutral; D2 it is not odd (0.56 against 0.44); D3 a minimum is not odd (0.2 against 0.3); D4
its slope in one factor is 1 plus the other's change (0.5, 1, 1.5, 2); D5 it does not equal the sum of its one-input
responses (0 against -0.25, 0.6 against 0.69).

**Not established, and what was tried:**

1. **The v5 graph** is not on disk, so no relation, node or edge count here is of it (section 0). Tried: a search of
   the whole filesystem for its directory (only pytest fixtures) and a listing of `data/` (only `data/releases/v0.4`).
2. **The owner's rulings of 9 December 2026** (per-edge saturation, no saturation at integrator nodes, and "It can't
   be a separate param per edge though obviously") are not in the repository: `git grep "Per edge saturation"` finds
   nothing at `666599cc`. Section 5 therefore quotes 37f as registered, with its headroom per node.
3. **"Integrator nodes"**: the repository uses "integrator" only in two records, for a loop with a self-edge of weight 1
   (`docs/records/2026-10/steady_state_readout_alternatives.md:45`) and for damage without decay
   (`docs/records/2026-12/chronic_exposure_design_2026-12-05.md:251`). No node kind, flag or list called an integrator
   node was found in the code or the registered documents (`git grep -i integrator` over `docs`, `configs`,
   `mechanistic_pathway_learning`). Which nodes the owner's ruling means is not established here.
4. **9.122's gated edges**: whether they lie inside the loop or only on entry edges was not read (the row was read
   for its grain only).
5. **Which combinations are physiologically products, ratios or minima** at a given node kind is research and is not
   asserted here: the shapes in section 4 are the repository's own words (NI, SS, OD). Whether a rule by relation type
   and node kind would pick the physiological operator for each case **needs a Fable pass**; so does whether the
   pore conductances g_i the 9.112 build uses are the right inputs for a conductance-weighted average (they are
   sourced values in MP, read here only as numbers the code holds).
6. **Whether conjunction and disjunction can be told apart from the graph**: the inventory says "nothing in the graph
   tells them apart" (NI:25); no later change to that was found (`complex_descriptors.py:17-18` treats sets as
   entities; the gene rule's and/or is used for expression only, `brain_expression_descriptors.py:194`).
