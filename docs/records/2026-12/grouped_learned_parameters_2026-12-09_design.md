# Grouped learned parameters for the operator table: a design

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> **What this is.** A design of grouped learned parameters for the operator table (checks G1 to G12). One of four passes
> of the session's answer of 9 December 2026 on grouped learned parameters; the filing note of
> `grouped_learned_parameters_2026-12-09.md` (the synthesis) says what the four are, what the owner said, and where each
> scratch name is filed.
>
> **Model.** Opus 5.5, not Fable. It calls itself a reading of the repository with mathematics derived in it, not
> research: no literature or web page was read, nothing physiological is asserted from memory, and what would need the
> literature is marked "needs a Fable pass". It is flagged here as work done on Opus, under CLAUDE.md ("Models"): a
> physiological claim in it, or a reading of it for a decision, is rechecked by a Fable pass before it is relied on.
>
> **Finished.** Yes (its log, step 28).
>
> **Independent check.** `grouped_learned_parameters_2026-12-09.check.md` (Opus 5.5) reproduced every G-check (G1 (c)'s
> spread at x = -0.9 is 0.22, not 0.21) but found three of its table rows (T1, T2 and T7) learn a value edge by edge
> without saying so. The body is not corrected for it; the synthesis keeps what survived.
>
> **Since.** Later the same day the owner wrote: "Right. I wasn't suggesting to LEARN the aggregation operator. Just
> specifying it by type" (14:05 UTC); "also, for the future, i'm not going to be suggesting learning that many extra
> things in an already data-sparse setting" (14:25 UTC; made a rule in CLAUDE.md by commit `8b0bd2ed`); "but i mean the
> exact constants in the saturation function would be different per edge, physiologically" (15:03 UTC); and "yes please"
> (15:15 UTC) to the plan in which each edge's saturation constant is sourced and none is learned. That plan is recorded
> in `docs/open_decisions.md` separately from this filing (drafted as row 9.167); the draft of that row leaves to the
> owner whether an edge with no sourced resting concentration takes a value for a group or stays linear. The learned
> group values designed here answer the question as put at 07:15 UTC.
>
> **Paths.** Names of the session's scratch directory in it (`grouped_params_1209/`, `aggregators_1209/`, absolute
> `/tmp/...` paths) name its working copy, which is not kept; the filing note of
> `grouped_learned_parameters_2026-12-09.md` gives the filed name of each, and its scripts and outputs are under
> `grouped_learned_parameters_2026-12-09/` with their names unchanged. The repository read is the session's worktree
> `.claude/worktrees/record-answers-1208` at `666599cc` (on `main`). Several of its scripts name the session's worktree
> or scratch folder by absolute path; to run one again, point those paths at a checkout of the commit read and at the
> work folder.

Opus 5.5, 9 December 2026. Not research under CLAUDE.md "Models": no literature and no web page was read, and nothing
physiological is asserted from memory. Every statement is (a) a reading of the repository, cited path:line with a short
exact quotation, (b) mathematics derived here, marked "derived here" and checked in `design_checks.py` (output
`design_checks_output.txt`, check ids G1 to G12), or (c) marked **needs a Fable pass**. Every number is a test value,
not physiology, except where a line says it reads the repository or a build.

**Read.** The worktree `record-answers-1208` at `666599cc` (= origin/main), read only and unchanged. The previous
workflow's `aggregators_1209/report.md` (sections 0, 1.1 to 1.3, 2.1, 3, 6 to 9) and `aggregators_1209/math.md`
(section 1 and section 2.6, candidate G), and `refute_math.md` F8/Q31. The parallel pass's
`identifiability.progress.md` (its report was not on disk when this was written; see section 4).

**Abbreviations.** PR `docs/preregistration.md`; OD `docs/open_decisions.md` (cited by line; each decision row is one
line); SS `docs/study_sheet.md`; LRE `mechanistic_pathway_learning/models/linear_response_encoder.py`; ED
`.../evaluation/experiment_data.py`; BPG `.../graph/build_physiology_graph.py`; RI `.../graph/reactome_import.py`; MP
`.../graph/membrane_potential.py`; CM `.../graph/curated_mechanisms.py`; NI `docs/nonlinearity_inventory.md`; DEN `.../graph/drug_entry_nodes.py`; MDT
`.../perturbation/map_drug_targets_to_graph_nodes.py`; BEW `.../graph/brain_expression_weights.py`; RMM
`experiments/run_main_model.py`. "Row n" is a row of the operator table in `aggregators_1209/report.md` 1.1. "[compound]"
stands in quotations for the word the owner asked not to be used.

**The owner's words of 9 December 2026** (from the task text; not yet in the repository). Of the non-sum aggregators:
"It can't be a separate param per edge though obviously"; then "I meant no learned per edge"; then "The edges could be
grouped or something with learned params". Read here as: a sourced per-edge constant is allowed; a learned parameter
is not set edge by edge but may be shared by a group of edges.

## 0. The answer in brief

**Every quantity the operator table uses can meet "no learned per edge".** Each is either sourced per edge and fixed,
or one learned value shared by a group, or fixed by the table. The design rests on one rule, derived here: **a sourced
value carries no learned parameter on top of it** (9.154's error offsets aside), **and an unsourced one carries
exactly one, shared by its group.** Two learned parameters on one slope are confounded: a multiplier on a multiplier
at every perturbation size (G2), an exponent beside an e to corr -0.98 even at large perturbations (G1).

1. **The gain and e (item 4).** At a FACTOR edge, where the flux share is 1, the physiological weight is e (FM8). The
   relation's gain **placed as the map's e** is then the group's e: one parameter, read as the elasticity. That is a
   fourth placement, beside the previous report's three, and it keeps the floor at every value, since f_e(-1) = -1. It
   needs e in (0, 1] (G1 (b)). **Placed as an exponent** beside a separate e, the gain is a second parameter,
   confounded with e at rest (corr(g, e) -0.9998, -0.994 and -0.984; G1 (e)). Its slot belongs to the kinetic order:
   the single-substrate law is exact only with exponent 1 (2.2e-16; errors 0.090 and 0.173 otherwise).
   - **At SITE edges** the gain is confounded with the shares (rank 2 of 3, G3), and **at `VM_c`** it duplicates
     held weights (blocking one pore: +15.14 or +42.17 mV against +24.60; G6b). So it is fixed at 1 at both.
   - **At SUM edges** the gain is the weight w (G2).
2. **Shares.** Per-group logits normalised at each node always sum to 1. But members of one group get equal shares,
   with zero gradient (G4). So isozymes (all `catalyzed_by`) and the pores of one population stay equal, unless a
   per-node sourced value is used, such as expression within a cell class, or a key that differs between them. A site
   takes a per-group log-affinity normalised per site, whose free share is always positive. A direct per-group share
   reaches -0.20, and per-relation gains read as shares reach -0.15 at three competitors (G3, G3b).
3. **Ties between values.** Three single values each sit where two gains are learned today, so one is learned and the
   other follows, in 9.80 (a)'s form:
   - lambda ties the production and depletion gains (their difference is exactly 1; G5);
   - pi_s is the slope of both stimulating edges (G8);
   - rho is one value where two gains sit (rank 2 of 3; G7).
4. **Fixed.**
   - Hill n at 1 where unsourced (37e's registered precedent, PR:3095-3096);
   - the stoichiometric exponent (held on Human-GEM edges);
   - the Nernst map;
   - the same-site mark (independent sites);
   - the seed's entry gain at 1 where occupancy is sourced, or 9.154's offsets.
5. **Grouping keys.**
   - Held: relation, sign, node kind, reversible flag, subsystem, stoichiometric coefficient, and the channel (one per
     cell class by default).
   - Not held: the gene rule (on the node but not loaded), the Reactome class, the pore population, 37h's class and a
     value's source.
   - On a scratch build (not v5), target kind adds no group to relation type (G12).
6. **The operator stays fixed by the table, row by row after Fable, and is not learned per group.** Min against product
   and one site against independent sites are separated only when inputs move together (G11, math M16). A learned
   blend would be "a blend of two laws" that CLAUDE.md's physiology rule would have to justify.
7. **Registration.**
   - 37f (4) is generalised in its quantity and in its group.
   - Read on the edge, 37f (4)'s headroom is T1's e, so the two cannot both be learned.
   - Item 42 (1)'s gain_r takes a role per row.
   - 37g must say whether a definitional bound counts, and whether it reaches the gains once the clamp goes.
   - 37h's per-pair offset and 9.57's per-edge gates may conflict with "no learned per edge". That is flagged, not
     answered (Q1).
   - 9.154's offset per error source is the owner's own grouping, and fits every sourced per-edge constant.

The table is section 2. Section 6 has 13 questions for the owner, and section 7 has 9 items for a Fable pass.

## 1. Five rules that decide every row (derived here unless cited)

### 1.1 One physiological quantity, one free parameter

At each operator edge the slope at rest is a product of physiological quantities ("a steady-state gain is an
elasticity times a flux share", SS:345). A learned
group parameter is admissible where it stands in for one of those quantities that is not sourced. Where two learned
parameters act on the same slope, they are confounded:

- **a multiplier on a multiplier is never identified** (G2): the message g w f_e(x) has a zero singular value in
  (g, w) at every perturbation size (smallest/largest 1.05e-11 over 500 perturbations up to +2);
- **an exponent on a map is identified only away from rest, and poorly** (G1 (e)): F = (1 + f_e(x))^g has slope g e at
  rest; with a continuous readout (noise 0.05, 500 perturbations, planted g 1, e 0.5) corr(g, e) is -0.9998, -0.994
  and -0.984 at small, moderate and large perturbations, SE(g) 3.95, 0.145 and 0.036, while SE(g e) is 0.039, 0.008
  and 0.004. The parallel pass finds the same shape for a group e with the head learned (its log, step 5: "the head's
  readout slope absorbs a common scale of every slope").

So the design rule proposed here: **a sourced value carries no learned parameter on top of it** (except an error
offset under 9.154, OD:264, which is the owner's own grouping: "apply each single param as a half width across
applicable edges"), **and an unsourced value carries exactly one, shared by its group.**

### 1.2 Where a group's gain sits: a fourth placement

The previous report (1.2) compared three placements of a relation's gain at a complete loss (gain 1.5, e 0.5):
multiplier -0.5, inside the map -2.0, exponent 0 (re-run in G1 (b)). **A fourth, the gain as the map's e**, keeps the
floor too: f_e(-1) = -1 for every e > 0 (G1 (b): factor 0 at e = 0.6; the parallel pass's I1 has the same identity).
It needs e in (0, 1]: at e = 1.5 the map has a pole at x = 1/(e - 1) = 2 on the rising side (G1 (b)).

**At a FACTOR edge the gain as e is the physiological quantity itself** (derived here; G1 (d)). The single-substrate
law v/v0 = (1 + x)/(1 + theta x) equals 1 + f_e(x) with e = 1 - theta to 2.2e-16 over [-1, 3], with exponent 1.
Keeping the slope g e = 0.5 but moving the exponent off 1 gives errors of 0.090 (g 2, e 0.25) and 0.173 (g 0.625,
e 0.8) against the same law. So at a FACTOR edge:

- the **exponent slot is the kinetic order**: 1, or the held stoichiometric coefficient (report row 2), or a sourced
  Hill coefficient (G9: a gain exponent g and a Hill n have the same slope at rest, g n (1 - theta0), and differ away
  from it, 0.444 against 0.400 at x = -0.5). A learned gain there multiplies a sourced kinetic order and has no
  physiological reading;
- the **elasticity slot is e**, and a learned group e is the gain.

**At a SUM edge** (rows 4, 5's activity group, 9) the edge has two numbers, the weight w and e (refute_math F8: "SUM
edges with w ≠ 1, whose (w, e) are two numbers"). The gain there is w (a multiplier, whose negative excursions the
group floor of report 1.2 covers), and e is a second, separate quantity. The gain as e would tie a regulator's ceiling
e/(1 - e) to its slope e, so a weak regulator would also saturate early; that is a physiological claim, not a
convention, and is not proposed.

The as-built gain is `self.maximum_gain * torch.where(self.relation_is_unsigned[:, None], either_sign, positive)`
(LRE:1307), with `self.maximum_gain = contraction` (LRE:1064). As e the range must be (0, 1], not (0, 0.9): the 0.9
clamp is what 37f (5) removes ("(5) the 0.9 gain clamp removed", PR:3139), and a sigmoid reaches e = 1, the linear
edge 9.81 (3) keeps for unannotated edges ("unannotated edges keep the relation's shared linear gain", OD:201), only in
the limit. So a linear edge is a category of the table (e fixed at 1), not a learned limit.

### 1.3 Shares at a node from group values

A group value cannot give per-node shares directly. Three parameterisations, each checked:

- **Routes (isozymes, parallel routes, pores of one ion):** pi_k = exp(l_grp(k)) / sum over the node's routes. The
  shares sum to 1 at every node (G4: 1.000000000000). **Members of one group get equal shares and the logit's gradient
  is exactly 0** (G4: groups [0 0 0] give 1/3 each and d shares/d logit 0). So a per-group logit can only separate
  routes of different groups. For isozymes, which are all `catalyzed_by`, it reproduces the decided equal shares; losing
  route A then gives -0.333 where shares (0.6, 0.3, 0.1) give -0.600 (G4; the report's R7).
- **A site:** theta_e = a_e / (1 + sum over the site of a), a_e = exp(l_grp(e)), the unbound state being a fixed slot
  of weight 1. The free share stays positive (smallest 1.5e-6 over 20,000 random sites of 1 to 10 members in 4 groups;
  G3). A direct per-group theta does not: t = 0.4 shared by k = 3 members gives a free share of -0.20, and the site's
  denominator crosses its pole when all three fall to -1 (G3). l is a log of concentration over affinity, so its group
  value is a geometric-mean ([L]/K) for the group.
- **Pores at `VM_c`:** shares of the ion's sourced conductance, normalised per ion. One group logit per ion gives the
  equal split; blocking any set of K+ pores then leaves the denominator at or above 1 - s_K = 0.3635, against -0.273
  for two blocked pores as built, where each carries the ion's whole conductance (G6; MP:494: "every single-ion pore of
  one ion carries the same weight").

### 1.4 Which grouping keys the repository holds

| Key | Held where | Loaded by `ExperimentData`? |
| --- | --- | --- |
| relation type | edge, `edge_relation=edges.relation_type.map(relation_index)` (ED:722) | yes |
| sign | edge (ED:723) | yes |
| stoichiometric coefficient | edge, Human-GEM only: `"stoichiometric_coefficient": abs(float(coefficient))` (BPG:227); Reactome discards it, `for species_id, _ in reaction.reactants` (RI:591) | yes (ED:724-725) |
| weight | edge, "Absent column, or an absent value in it, means weight 1" (ED:688-689) | yes |
| node kind | node, `node_types=nodes.node_type.to_numpy()` (ED:715) | yes |
| reversible | node (ED:717-718) | yes |
| subsystem | node (ED:738) | yes |
| gene rule (AND/OR) | node: "the AND/OR structure of the rule is kept as a reaction attribute, not expanded" (BPG:14-15) | no (report row 1, FD6) |
| propagation channel | model: one per cell class by default, `"--channels-per-cell-class", type=int, default=1` (RMM:1988); 4 latent channels without classes (RMM:2031) | n/a |
| Reactome entity class (Complex or set) | not on the node (report row 7) | no |
| pore population | a curated table registered, "One weight per pore population, with a curated, sourced table of which reactions are the same pore" (PR:2864); no code found | no |
| 37h class (GtoPdb family x mode) | not built: "occupancy weighting of amendment item 37 (37h, 37i), which is not built and which nothing reads yet" (MDT:69); the `targets` edge carries `("perturbation_id", "drug_node_id", "target_node_id", "sign", "magnitude")` (DEN:94) | no |
| a value's source (9.154's group) | named on curated rows (CLAUDE.md: "Each curated row names its sources"); not on the edge | no |

**On a scratch build** (G12; illustration only, not evidence about v5: `scratchpad/agent_ad1bb_graph_full_2026-12-04`,
built 4 December 2026, node types gene, metabolite and reaction only, no protein or `protein_entity` nodes): 11
relation types; (relation, target kind) gives the same 11 groups; (source kind, relation, target kind) gives 13, `binds`
and `inhibits` splitting by source kind. 56.7 per cent of the targets of `catalyzed_by` have two or more catalysts (at
most 175), and 8.5 per cent of the 78,956 stoichiometric coefficients are not 1. Target kind will separate more on the
as-decided graph, where `RCPT_` nodes and protein nodes are distinct kinds; that graph is not on disk.

### 1.5 Bounds under 37g

Three kinds of bound arise: **definitional** (e in (0, 1]; shares in a simplex; a site's free share at least 0;
lambda in [0, 1]; rho in [0, 1); pi_s in [0, 1]); **evidential** (a sourced range: K and S0, an occupancy, an
expression level); and **none**. 37g fixes "one with no bound of any kind" (PR:3167-3168), for the owner's reason "there's
no data on its bounds and leaving it unbounded leaves the amount of error it absorbs unbounded" (PR:3170-3171). A
definitional bound meets the second half of that reason and not the first. Whether it counts as "a bound of any kind"
decides whether most of the group values below are learned or fixed, and is the owner's (section 6, question 3). The
existing relation gains are the sharpest case: once the clamp goes, nothing registered bounds them (section 5.2).

## 2. The table

"Held" means the repository holds the value at the cited line. "Learned per X" means one learned value per X,
shared by every edge or node of X; it is never set edge by edge. "37g?" marks a value whose only bound is
definitional, so whether it may be learned waits on section 6, question 3; until then it is fixed, at the value named
or at one the owner sets.
Notes (n) follow the table.

| # | Quantity (operator rows) | Sourced from (held?) | If unsourced: learned per, or fixed | Constraint and bound | Redundancy | Fable question |
| --- | --- | --- | --- | --- | --- | --- |
| T1 | e at a FACTOR edge (rows 1, 2, 5's `cofactor_of`, 8, 13) | K/(K + S0) per edge, 9.81 (3) (OD:201): Km "one extraction away" in the held BRENDA release; "S0 for brain tissue is not held". Or e := W at a factor (F8) once W is held (O4). **Not held** | Learned per relation type as the **gain placed as e** (37f (4)'s grain; n1). Candidate refinements: relation x target kind (held, ED:715, 722); relation x cell class (the gain's channel; n2). Group value plus shrunk per-edge offset: excluded by "no learned per edge" unless the owner says otherwise (Q2) | e in (0, 1] by sigmoid (definitional; G1 (b)); e = 1, the linear edge, is a table category, fixed. Evidence bound where a K and S0 range is sourced; otherwise 37g? (fixed at 1 meanwhile, as 9.81 (3)) | The gain as e **is** the group's e: one parameter. The gain as an exponent beside a separate e: confounded at rest, corr -0.984 even at large perturbations (G1 (e)), and the exponent is the kinetic order (n3). With 37f (4)'s headroom read on the edge (e = H/(1 + H)), that headroom is this same parameter (Q5) | Which relations' edges saturate; Km and S0 per edge; whether e differs by cell class |
| T2 | Site shares theta at a SITE (rows 5, 12, 14; and S19's endogenous ligand) | For compounds, occupancy from 37h's affinities and item 29's concentration ("computed where its inputs exist, calibrated where they do not", PR:2474); for plasma binding, the registered weight "(1 - fu) times the carrier's share" (37j, PR:3300). Endogenous ligands' resting occupancy: **not held** | Compounds: 37h's class fallback already applies (PR:3218-3223). Endogenous ligands: learned per group as a **log-affinity normalised per site** (1.3), grouped by relation x target kind; or fixed. A one-member site is T1's factor (G3b) | Free share >= 0 by the normalisation (G3: always > 0; the direct per-group theta reaches -0.20). Evidence bound: 37h's soft clamp to the class range (PR:3219-3220) | s_A = 1 - W_A, s_j = -W_j (F8): with W held, nothing more. A gain as an exponent on the site leaves one direction unidentified at rest (G3: rank 2 of 3), so the gain is fixed at 1 at site edges | Endogenous ligands' resting occupancy; which compound-target pairs compete with them (report 7.8) |
| T3 | Which pairs share a site (rows 5, 14) | A same-site mark per pair; the action type is held upstream but not on the edge (DEN:94). **Not held** | **Fixed**: independent sites (the FACTOR fallback, report row 14). A categorical learned per pair is learned per edge pair: excluded. A rule over a held key (for example "two members of one 37h mode at one target share a site") would be a group rule, but the key is not held (MDT:69) | none | none | Which pairs share a site; whether the held action type settles it |
| T4 | Physiological weight W at a SUM edge (rows 4, 5's activity group, 9, 10): flux share x elasticity (SS:345) | **Not held**: `weight` "is 1 for every edge but the driving-force edges" (RI:506-507); O4 open | Learned per relation x channel: **this is the existing gain** as a multiplier (LRE:1719) | Sign from the edge; magnitude bounded by `maximum_gain` (0.9 in this build, PR:4126); after 37f (5), nothing registered (n4). Group floor at 0 (report 1.2) | A learned W per group and the gain per relation x channel are one parameter at every perturbation size (G2): keep one | Flux shares and elasticities per edge (O4) |
| T5 | e at a SUM edge (curvature; rows 4, 5, 9) | K, S0 per edge (9.81 (3)). **Not held** | Learned per relation type (37f (4)); **e = 1 fixed** for the relations 9.81 (3) lists as linear ("`encodes`, `regulates_transcription_of`, `member_of`, `product_of` and the electrical `driving_force` ... stay linear", OD:201) | (0, 1]; 37g? (fixed at 1 meanwhile) | With the gain as w, (w, e) separate only away from rest (G1 (e)'s pattern) | As T1 |
| T6 | Route shares among isozymes (row 1, 'or' terms) | Flux share per isozyme. A per-node candidate: expression within a cell class (nCPM, held upstream of BEW). The as-built class weight is relative within a gene (BEW:12-16), so not comparable across isozymes (G4: 0.539/0.461 against 0.889/0.111). **Not held as a share** | Per-group logits cannot separate isozymes, all `catalyzed_by` (G4: equal shares, zero gradient). **Fixed equal** (the decided "losing one of k catalysts removes 1/k", LRE:56), or **per node from expression** (sourced, not learned; n5) | Simplex per node (per cell class if from expression) | A gain on the catalyst group: as a multiplier on its deviation, losing every catalyst reads 1 - g, not 0 (a reaction running without catalyst for g < 1, below the floor for g > 1); as an exponent it is a control coefficient the settle point already computes. **Fixed at 1** (n6) | Whether flux share follows expression (and protein level, kcat) |
| T7 | Conductance share per pore at `VM_c` (row 11) | "the project holds no conductance for an individual channel" (MP:492); registered: "One weight per pore population, with a curated, sourced table" (PR:2864), not in code. **Not held** | Share of the ion's conductance, normalised per ion; **learned per pore population** (37a (iv)'s key) only between populations; within one population, equal. Or **fixed equal split** | Shares per ion sum to 1 (softmax): any block leaves the denominator >= 1 - s_ion (G6: 0.3635 against -0.273 as built) | W is held (MP's weights); a gain scaling every pore breaks the resting normalisation (G6: gain 1.2 gives -0.20). **Gain fixed at 1** at `driving_force` | Each pore's conductance (report 7.11) |
| T8 | The Nernst map on pool edges into `VM_c` (row 11) | A fixed function of the ion's E and valence, which MP already holds ("E_i already carries the valence through its 1/z", MP:226) | **Fixed** (no parameter) | n/a | none | Whether pool messages should carry it (report 7.11) |
| T9 | rho, resting reverse-to-forward ratio (row 3) | Per reversible reaction. **Not held** | Learned per group or fixed. Keys held: `reversible` (ED:717-718), subsystem (ED:738), node kind | [0, 1) by sigmoid; near 1 the weights 1/(1 - rho) diverge. 37g? | The `substrate_of` and `product_opposes` gains fix two slopes; (rho, theta_S, theta_P) are three (G7: rank 2 of 3; an admissible second set at rho 0.35 matches at rest, differs away: -0.815 against -0.761). Learn rho per group **or** the two gains, not both | The law and rho per reversible reaction (report 7.5) |
| T10 | lambda, a pool's outside-sink share (row 10) | Per pool. **Not held** | lambda = 0 (a balance) is a **table category**, not a learned limit (G5: sigmoid(-30) gives weight 1.1e13). For lambda > 0: learned per group (node kind x compartment, held) or fixed | [0, 1]; tied weights 1/lambda and (1 - lambda)/lambda differ by exactly 1 (G5). 37g? | The `product_of` and depletion gains are two numbers where the balance has one; untied they break it (G5: 2.000 against 1.800). Learn lambda per group and **fix both gains**. While the 0.9 clamp stands no gain reaches 1/lambda >= 1 | Which pools have an outside sink; which sinks never saturate (report 7.10) |
| T11 | pi_s, the cyclase's stimulated share (row 6) | None: 9.97's four sources gave none (report row 6). **Not held** | **Learned per relation x channel**, ruled: "whose existing per-channel relation gain learns the weight from the data (the owner: "Option c")" (OD:217) | [0, 1]; pi_b = 1 - pi_s. No evidence bound: 37g's "no bound of any kind" postdates 9.97's ruling (Q4) | pi_s is the slope of **both** stimulating edges at rest (G8: 0.300 and 0.300): the Gs edge's gain must be tied to it, or two gains learn one share | pi_s (report 7.9) |
| T12 | Hill coefficient n (rows 4, 5, 8; 37e's ligand-gated populations) | Per population: "sourced and not assumed to be 1" (PR:3094-3095). Per regulator: **not held** | **Fixed at 1**: "a population whose coefficient cannot be sourced keeps 1 with that stated in its row" (PR:3095-3096). Not learned (n7) | n > 0; slope n(1 - theta0) may exceed 1 | A gain as exponent and n have one slope at rest (G9: both 1.000; 0.444 against 0.400 at x = -0.5) | Which regulators are cooperative, with which n (report 7.16) |
| T13 | Stoichiometric exponent (row 2) | **Held** on Human-GEM edges (BPG:227; ED:724-725); discarded on Reactome edges (RI:591), recoverable by re-import (engineering) | **Fixed** (sourced) | > 0 | A gain as exponent multiplies it (exponent g c): **gain fixed at 1** at substrate edges | Whether kinetic order equals the coefficient (report 7.4) |
| T14 | The relation gain itself, and where it sits | n/a (a model parameter): `[R, C]` per relation and channel (LRE:1101, 1302-1307), a multiplier on the row sum (LRE:1719) | Stays **learned per relation x channel** where it is the group's only free quantity: w at SUM edges (T4), e at FACTOR edges (T1), pi_s (T11). **Fixed at 1** where a sourced or group-learned value already sets the slope: T2, T6, T7, T13, and T9 and T10 when rho and lambda are the learned values | As built (0, 0.9). Exponent and "as e" keep the floor; multiplier and "inside the map" do not (G1 (b)) | This row is the redundancy column of every other row | none (fitted values are read by research) |
| T15 | The seed's entry gain (row 13) | The seed is item 29's occupancy, or -1 for a loss (SS:56). The gain is per entry relation x channel: `torch.sigmoid(self.entry_gain_logit)[self.entry_edge_relation]` (LRE:1708) | **Fixed at 1** where occupancy is sourced; a shared correction belongs to 9.154's offsets per error source, not to a gain per relation (n8) | As exponent: keeps the floor ((1 - 0.9)^1.3 = 0.050; multiplier -0.170; G10) | At rest the gain is a common scale on every occupancy (G10: slope = g), confounded with item 29's calibration | none beyond item 29 |
| T16 | The operator: each row's form, AND/OR, min or product, one site or independent, set max or sum, amount x activity, required regulators, the reversible law, balance or not | Gene rule held per node (BPG:14-15, not loaded); curated alternative pairs held per pair (CM:143); the rest **not held** | **Fixed by the table**, each row after its Fable question (section 4). Not learned per group | n/a | The code's learned power-mean exponent per node type (LRE:196, 614) is an existing learned blend, for the mixture across relations, which "is not in the registered model" (NI:78) | report 7.1 to 7.7, 7.17 |
| T17 | Headroom per node, 37f (3) and (4) | Sourced per node where possible, `[P 13]` (PR:3135) | "a learned headroom per relation type as the fallback where no value is sourced" (PR:3135) | Per FD9, e = H/(1 + H) bounds a node only under three conditions; a product node's ceiling is the product of its factors' ceilings, split unidentified (report 3.8) | If read on the edge, it is T1's parameter (Q5); if kept on the node beside the edge maps, it is a second ceiling | How a node's maximum relates to its inputs' ceilings (report 7.15) |

**Notes.**

- **(n1) The gain as e at a factor.** One learned value per relation type (or per relation x cell class) at the
  relation's FACTOR edges, read as their elasticity. It is what 9.81 (3) calls "the relation's shared linear gain"
  generalised from linear to saturating, and what 37f (4) learns per relation type, read on the edge.
- **(n2) The channel.** By default a channel is one cell class (RMM:1988), so a gain per relation x channel is a value
  per relation x cell class. As an e, that reads "the same edge saturates differently in different cell classes", whose
  physiological reading is an S0 per class (needs a Fable pass). With more than one channel per class (or the 4 latent
  channels without classes, RMM:2031), one edge in one cell class would carry several e's, which has no physiological
  reading; the study sheet's own reading of a channel is "a marker for processes of different speed" (SS:232), a time
  scale, not a concentration. So for e the derived recommendation is per relation type, or per relation x cell class
  with one channel per class; not per latent channel.
- **(n3) Exponent slot.** Every factor already has an exponent that is sourced or fixed: 1, the stoichiometric
  coefficient (T13), or a sourced Hill n (T12). A learned gain there multiplies it (G9, T13).
- **(n4) The gain's bound.** In this build "the 0.9 gain clamp and the `normalisation` divisor stay" (PR:4126); 37f (5)
  removes the clamp (PR:3139). Nothing registered bounds the gain afterwards. Read literally, 37g would then fix it
  (section 5.2, Q3).
- **(n5) Expression as a share.** A per-node, per-class sourced quantity, so it meets even the strict reading of
  "per edge". It is the uniform-method rule's case: one method across the isozymes compared (CLAUDE.md, Modelling).
  Whether flux share follows mRNA level needs a Fable pass.
- **(n6) The catalyst group's exponent.** In the table the catalyst group is one factor of the reaction (report row 1),
  so its exponent is that of the rate law in the catalyst. A learned exponent there would double what the settle point
  computes across the network; fixed at 1 here, with the physiology (proportionality to catalyst amount) a Fable
  question.
- **(n7) Hill n is fixed, not learned, by a registered precedent.** 37e is the one registered ruling on an unsourced
  per-population constant of this kind, and it fixes it. Learning n per group would be decided on its own case.
- **(n8) The entry gain.** With occupancy sourced, a learned entry gain is a single correction on every occupancy at
  rest. 9.154 already proposes the owner's structure for that, "one offset per error source" (OD:264), whose grouping
  rule `[R 9]` waits on the owner.

## 3. Is the relation's gain the group's e, or a second parameter? (derived here)

**The question.** refute_math F8 (FM8) found that at a FACTOR edge "W = e, so e := W", at a SITE "s_A = 1 - W_A ... s_j
= -W_j", and at `VM_c` "s_k = W_k/(E_k - V0)". If so, a learned gain per relation and channel either is the group's
e or duplicates it.

### 3.1 At a FACTOR edge: the gain is e, or it is redundant

- **e = W holds where the factor's flux share is 1**, which is what makes it a factor rather than a route (report
  1.1, rows 1 and 2). The single-substrate law equals 1 + f_e(x) with e = 1 - theta to 2.2e-16 (G1 (d)), so the
  physiological slope at rest is e and nothing else. Inside ROUTES the slope is pi e, and "ROUTES, where pi = W/e needs
  e" (refute_math F8): there the gain as e still covers e, and pi comes from T6.
- **Placed as the map's e**, the gain is one parameter, read as the elasticity, and adds nothing beyond the group's e.
  It keeps the floor at every value (f_e(-1) = -1; G1 (b)) and needs the range (0, 1].
- **Placed as an exponent g beside a separate e**, the factor's slope is g e: two parameters confounded at rest
  (only g e is identified to first order), separable only through the log-curvature -g e (2 - e) and the ceiling
  (1 - e)^-g (G1 (a): checked at four pairs). Pairs with g e = 0.5 agree to 1e-5 at x = 0.01 and differ by up to 0.21
  at x = -0.9 and 0.49 at x = +3 (G1 (c)). With a continuous readout, corr(g, e) is -0.9998, -0.994 and -0.984 at
  small, moderate and large perturbations (G1 (e)). Where e is sourced, the physiological law needs g = 1 exactly; any
  other g with g e held at W misreads it by 0.090 to 0.173 (G1 (d)).
- **Placed as a multiplier** (as built, LRE:1719), the slope is again g e and the complete loss reads 1 - g (report
  1.2): confounded with e at rest and breaking the floor for g > 1.

**So at a factor: one learned value, the gain read as e, per relation type (or relation x cell class, n2); or the gain
fixed at 1 where e is sourced.** Either way it is one parameter, never two.

### 3.2 At a SITE: the gain adds a parameter confounded with the shares

- The site form is exact for one-site occupancy (G3: 6.7e-16), with W_A = 1 - theta_A and W_j = -theta_j. **Once W is
  held, the site has no free quantity**; a one-member site is exactly a factor with e = 1 - theta_A (G3b: 2.6e-16).
- **A gain as an exponent on the site** gives slopes g(1 - theta_A) and -g theta_j: three parameters for two slopes,
  rank 2 of 3 at rest (G3), so a one-dimensional family of (g, theta_A, theta_j) has the same response to first order.
- **Per-relation gains read as site shares** (theta_A = 1 - g_A for the ligand's relation, theta_j = g_j for each
  competitor's) do not keep the free share non-negative: agonist gain 0.6 with competitors of gain 0.25 gives a free
  share of +0.35, +0.10 and -0.15 at one, two and three competitors (G3b), the last crossing the site's pole. A group
  value cannot guarantee the constraint at every node, because the number of members varies by node. 9.80 (a)'s ruled
  ordering, "the secondary coupling gain constrained to at most the primary" (OD:200), is a constraint between two
  group values; a site's constraint also involves the number of members at each node, which no ordering between group
  values enforces.
- **So at a site: the gain is fixed at 1, and the group-learned quantity, where one is needed, is a log-affinity
  normalised per site** (1.3, T2), which keeps the free share positive at every k.

### 3.3 At `VM_c`: the gain is redundant with held weights

- The parallel-conductance law equals the exact conductance-weighted mean to 3.5e-14 mV over 2,000 random pore
  changes (G6b, test conductances), with s_k = W_k/(E_k - V0) = g_k/g_total. The weights are held: "g_i |E_i - V_rest|
  / g_total in millivolts: what one pore of this ion and this conductance weighs at VM_c" (MP:233). So s is held, and
  **no saturation constant is left to learn**.
- **A gain on the `driving_force` relation** scales every pore's conductance against a fixed resting total: blocking
  pore 0 reads +15.14 mV at gain 0.8 and +42.17 mV at gain 1.2, against +24.60 at gain 1 (G6b); with every pore blocked
  and the pores holding the whole resting conductance, the denominator is 1 - g, negative at 1.2 (G6). At rest it is
  confounded with W (slope g W).
- **So at `VM_c` the gain is fixed at 1.** The unsourced quantity is the split of an ion's conductance among its
  pores (T7), learned only between pore populations.

### 3.4 Elsewhere (same pattern)

| Where | What the gain would duplicate | Check |
| --- | --- | --- |
| SUM edge | w, exactly, at every perturbation size | G2 |
| Pool balance | lambda: two gains where the balance has one value, with g_prod - g_dep = 1 | G5 |
| Reversible reaction | (rho, theta_S, theta_P): three values, two slopes | G7 |
| Cyclase ROUTES | pi_s, which is the slope of both stimulating edges | G8 |
| Hill factor | n: g n (1 - theta0) at rest | G9 |
| Substrate exponent | the stoichiometric coefficient c: exponent g c | T13 |
| Seed | a common scale on every occupancy | G10 |

## 4. Should the operator itself be learned per group?

**Candidates.** (a) A learned blend per relation type or node kind: math 2.6's mixture y = (1 - lambda) sum m +
lambda (prod (1 + m) - 1), or a generalised mean with a learned p. (b) A learned category per group: a soft gate per
node kind between min and product, AND and OR, one site and independent sites. (c) The form fixed by the table, row by
row. All three meet "no learned per edge"; (a) and (b) add learned parameters per group.

**What the data can tell apart** (derived here and in the earlier passes):

| Choice | Perturbations that separate the alternatives | Evidence |
| --- | --- | --- |
| AND against OR (ALL-OF against ROUTES) | one moving member: -1 against -1/k at a complete loss | G11: -1.000 against -0.333 |
| min against product (ALL-OF) | two or more members moving together; at one moving member both equal the member's change | G11: -0.4 and -0.4 at one member; -0.40 against -0.64 at two |
| sum against product (candidate G's lambda) | two inputs of one node moving together; "With only one input moving, the Fisher information is 0" | math 2.6 (d), M16 |
| one site against independent sites | two ligands at one node (combined perturbations) | G11: 0.9286 against 0.9800; one ligand alone 0.9 both |
| set max against sum | one moving member: a maximum "has no first-order response to one member's loss" | report row 7b, X9 |
| e itself (not an operator, for scale) | partial losses and gains; "f(-1,e) = -1 at every e", so a complete loss carries none | the parallel pass's log, step 5 (I1) |

With binary present/absent labels, math 2.6 (d) gives a standard error of 0.529 to 0.591 for lambda at moderate
perturbations (it "cannot tell the sum (0) from the product (1)"), and 9.77 to 10 at small ones; moving lambda from 0
to 1 reorders 3.6 per cent of pairs of perturbations at moderate sizes, which is all H1 reads. The parallel pass adds
that with every edge in one group and the head learned, "the head's readout slope absorbs a common scale of every
slope" (its log, step 5: SE 75.6 at moderate sizes); in its step 8, 30 label draws with every edge in one group put the
fitted group e at 5 to 95 per cent [0.167, 1.0] at losses and large perturbations. So a group value learned from
binary labels may be weakly identified even where it is admissible, which bears on question 3. **Caveat:** these are per node, with one moving input; in the
graph one perturbation moves many nodes, so two inputs of one node can co-move downstream. How much that recovers is
not established here (the parallel pass plans it as its I9).

**What CLAUDE.md asks.** "The version closest to physiology is used" and a choice made for a numerical reason needs "a
stated justification of why the physiological version is not used". A blend with lambda strictly between 0 and 1 is a
mixture of two rate laws (math 2.6 (b): whether any physiology has such a blend **needs a Fable pass**). A learned
category per group would be chosen by data that, for min against product and for sites, mostly cannot separate them
(the table above), so the choice would rest on the initialisation and the prior: a numerical choice in substance.

**Derived recommendation (a proposal, the owner's to rule): (c).** The operator and its categories are fixed by the
table, each row after its Fable question (report 7.1 to 7.7); where Fable cannot settle a row, its fixed fallback (the
decided SUM for a node the table does not name, independent sites for T3, equal shares for T6) is recorded with the
justification report 1.2 asks for, naming the true laws it is exact for to first order. Nothing in the registered model
learns an operator today: the code's learned power-mean exponent per node type (LRE:196, 614) serves the mixture across
relations, which "is not in the registered model" (NI:78). If the owner wants the data to speak on a choice, the place
is a reported robustness reading on the readouts that identify it (continuous, combined perturbations), not the tested
model; the laboratory readout is "built, off" (math 2.6 (d)).

## 5. Registration consequences

### 5.1 37f (4), generalised from "per relation type" to a grouping

- 37f (4) registers "a learned headroom per relation type as the fallback where no value is sourced" (PR:3135), with
  the owner's narrowing "per-relation-type. and only for the unsourced values is good for that per-relation learned
  fallback" (PR:3137). The design keeps both halves (learned only where unsourced; one value per group) and changes
  two things, each an amendment:
  - **the quantity**: from a node's headroom to whichever physiological quantity is unsourced at each operator edge
    (T1, T2, T5, T7, T9, T10), with the gain's role per row (T14);
  - **the group**: per relation type stays the default; other keys (relation x target kind, relation x cell class,
    pore population, 37h's class, 9.154's error source) are each a related decision, decided one by one, and a key the
    loader does not read (gene rule, Reactome class, pore population, 37h's class: section 1.4) needs a build change
    first.
- **37f (4)'s headroom and T1's e are one parameter if the headroom is read on the edge** (e = H/(1 + H), under FD9's
  conditions). The previous report left "constraint on the node's saturable in-edges ... or stay a ceiling on the node"
  open (its question 5). Under the first reading, learning both a headroom per relation type and a gain-as-e per
  relation would learn one quantity twice.
- **9.81 (3)'s fallback and 37f (4)'s now say one thing at factor edges.** 9.81 (3): "unannotated edges keep the
  relation's shared linear gain" (OD:201). With the gain read as e, "the relation's shared gain" is the per-relation
  fallback e. At SUM edges they still differ: the gain is w, and e is linear under 9.81 (3) but learned under 37f (4).
- **Item 42 (1)'s round reads "h = P(sum_r gain_r S_r h + u)"** (PR:4123). Under this design gain_r is no longer one
  multiplier per relation: it is w at SUM groups, e at FACTOR edges and 1 elsewhere. That is an amendment of item 42 (1)
  beside the 37f (1) amendment the previous report named for the operators.

### 5.2 37g

- **Definitional bounds** (section 1.5) decide whether T1, T5, T9, T10 and T11 are learned or fixed; 37g's text does
  not say (Q3).
- **The relation gains after the clamp.** In this build the gain is `maximum_gain` times a sigmoid or tanh, all "below
  the contraction bound" (LRE:1303), the clamp staying "In this build only" (PR:4126). 37f (5) removes it. Nothing
  registered bounds the gains afterwards, and 37g's "one with no bound of any kind stays fixed" (PR:3167-3168), read
  literally, would then fix every relation gain, 37f (4)'s learned headroom and 9.97's pi_s alike (Q4). Under this
  design the question narrows: at FACTOR edges the gain is e, bounded (0, 1] by definition; at SUM edges it is w,
  with no bound of any kind; elsewhere it is fixed at 1.
- **9.97 option C** (OD:217, ruled 8 November 2026) learns pi_s through a gain with no evidence bound, ten days before
  37g (18 November 2026). Whether 37g reaches back is the owner's.
- **Form.** Every parameterisation proposed here (a sigmoid for e, rho, lambda, pi_s; a softmax for shares; a
  normalised log-affinity for sites) is a bounded transform, as 37g requires: "enforced by a bounded transform rather
  than by projection after each step" (PR:3175).

### 5.3 37h's per-pair offset, and the other per-edge learned parameters already in the design

- **37h learns one value per pair**: "a pair with no sourced value starts at the median of the sourced pairs of its
  class in log space, with a per-pair offset shrunk toward the class value" (PR:3218-3219). A pair is one `targets`
  edge ("one mechanism edge, relation targets, from the [compound] node to each node the [compound] would otherwise be
  seeded on", DEN:7). So it is a learned parameter per edge, shrunk toward a group value, ruled by the owner
  ("1-4. go with recommendations", PR:3218).
- **37j** learns an unsourced carrier share "from the class median in log space with a per-[compound] offset and a
  soft clamp, as 37h has it" (PR:3306-3307): one offset per compound, shared by that compound's edges, so a group value
  rather than a per-edge one.
- **9.57's soft edge gates** are "already a learned per-edge multiplier of this kind (one logit per gated edge, pulled
  to its evidence prior), but they are not registered" (OD:200); 9.57 reads "built" (OD:177).
- **The owner, 7 December 2026**: "there are already per-edge parameters for certain relationships per the physiology
  so that also breaks it" (OD:256), withdrawing the rule against per-node parameters.
- **So it is open whether "no learned per edge" (9 December) was said of the new aggregator quantities alone** (the
  task text gives it "Of the non-sum aggregators"), or also reaches 37h's per-pair offsets and 9.57's gates. This
  report does not answer it (Q1). The table uses group values only, and lists 37h's pattern for the aggregator
  quantities as excluded unless the owner allows it (Q2).

### 5.4 9.154: the owner's own grouping

9.154 proposes "one bounded offset per shared error source applied across every edge that source supplied" (OD:264),
from the owner's "apply each single param as a half width across applicable edges"; the owner answered "Yes please" to
the recommendation, and the grouping rule `[R 9]` and the registration wait on them. It is a row, not yet registered, and the one
precedent whose group is not a relation or a family but a provenance, and it fits every sourced per-edge constant here
(K and S0 for e, W, conductances, occupancies): fixed at its value, moved together with every value of its source
within the stated spread. With it, T15's learned entry gain has an alternative the owner has accepted in principle.

### 5.5 Constraints between group values

9.80 (a) is the ruled precedent: "the secondary coupling gain constrained to at most the primary", as "`couples_primary`
gain times sigmoid(theta)" (OD:200). The design produces three more ties of this kind, each derived here: pi_s and the
Gs edge's gain (T11, G8); the product and depletion gains at a pool, g_prod - g_dep = 1 (T10, G5); and the substrate and
product-opposes gains against (rho, theta_S, theta_P) (T9, G7). In each, one value is learned and the others follow.

### 5.6 What else would change (for the build, not ruled here)

- **Code.** The gain tensor `[R, C]` (LRE:1101) stays, read by row role; new tensors per group (route logits, site
  log-affinities, lambda, rho), each keyed by a column the loader holds; keys not loaded today are loaded first.
  LRE:1303's docstring ("all below the contraction bound") goes stale with the clamp.
- **The study sheet.** The parameter charts (SS:156, SS:162) count "476 gains (28 relations × 17 channels)" (SS:160);
  group values and the gains fixed at 1 change those counts, so the diagrams rule applies when this is ruled.

## 6. Questions only the owner can answer

1. Does "no learned per edge" (9 December) reach the learned per-edge parameters the design already has: 37h's
   per-pair affinity offset (PR:3219), 9.57's per-edge gate logits (built, not registered, OD:200), and, if it counts
   as per edge, 37j's per-[compound] offset? Or was it said of the new aggregator quantities alone? (On 7 December:
   "there are already per-edge parameters for certain relationships per the physiology", OD:256.)
2. For the aggregator quantities, is 37h's pattern allowed (a group value plus a per-edge offset shrunk toward it), or
   only pure group values?
3. Under 37g, does a definitional bound (a share in [0, 1], an elasticity in (0, 1]) count as "a bound of any kind", so
   that a group value with no evidence bound may be learned? If not, the group values of T1, T5, T9, T10 and T11 stay
   fixed (e at 1, and rho, lambda and pi_s at values the owner would set).
4. Does 37g reach the relation gains once 37f (5) removes the clamp, and 9.97 option C's learned pi_s, ruled before 37g?
5. Should the relation's gain take a role per row: read as the map's e at FACTOR edges (one parameter, the elasticity),
   fixed at 1 at SITE, `VM_c`, catalyst-group, balance, reversible and substrate-exponent edges, and a multiplier (the
   weight w) at SUM edges? This amends item 42 (1)'s "gain_r" (PR:4123).
6. With saturation on the edge, is 37f (4)'s learned headroom per relation type the factor edges' e (e = H/(1 + H)), or
   a second ceiling on the node? Under the first reading the two cannot both be learned.
7. Which grouping for each unsourced quantity: per relation type (37f (4)'s grain, the default here), relation x target
   kind, relation x cell class, pore population (37a (iv)), 37h's class, or 9.154's error source? Each is its own
   decision.
8. May an edge's e differ by cell class (a gain per relation and channel read as e, one channel per class), and what
   should happen with more than one channel per class, where one edge in one cell class would carry several e's?
9. Should the operator and its categorical choices (AND/OR, min or product, one site or independent, max or sum,
   balance or not) be fixed by the table (recommended here), learned per group, or fitted only as a reported robustness
   reading?
10. Isozyme shares: equal as decided, or from expression within a cell class (a per-node sourced value; the as-built
    class weight is relative within a gene and cannot be compared across isozymes)?
11. Should the learned entry gain stay beside item 29's sourced occupancy, be fixed at 1, or give way to 9.154's
    offsets per error source?
12. 9.154's `[R 9]` (what counts as one error source) now also decides a grouping for sourced per-edge constants (K, S0,
    conductances). Should it apply to them?
13. Where a constraint ties two relations' gains (pi_s and the Gs edge, T11; production and depletion at a pool, T10;
    the two reversible gains, T9), which one is learned and which follows, given 9.80 (a)'s form of one gain as a
    fraction of the other?

## 7. Needs a Fable pass

1. Which relations' edges saturate (9.81 (3)'s list), with Km and S0 per edge; whether S0, and so e, differs by cell
   class.
2. Endogenous ligands' resting occupancy at their receptors; which compound-target pairs compete with them at one site;
   which pairs of compounds share a site, and whether the held action type settles it.
3. Whether flux share among isozymes follows expression (and protein level and turnover number), and whether a
   reaction's rate is proportional to its catalyst amount for the reactions in the graph (T6, n6).
4. Each pore's conductance, or each pore population's (37a (iv)).
5. rho per reversible reaction; lambda per pool, and which pools have an outside sink; pi_s.
6. Hill coefficients per regulator, and whether two regulators of one node differ.
7. Whether any physiology has a blend of a sum and a product (math 2.6 (b)), which a learned operator blend would need.
8. Whether kinetic order equals the held stoichiometric coefficient.
9. For any 37h-style class key proposed for e's or for endogenous affinities: whether the class predicts the value,
   with the "strict definition" 37h's own class needed ("needs a strict definition that should be addressed by a fable
   pass", PR:3217-3218).

## 8. Checks run, and what could not be established

**Checks.** `design_checks.py`, run from /tmp with `python -I -B` and the scratch build's directory as its argument,
exit 0, output `design_checks_output.txt`. It imports nothing from the repository. `cite_check.py` checks the 58
quotations cited here against their path:line in the worktree (output `cite_check_output.txt`: 58 of 58 found).

| Id | What it checks |
| --- | --- |
| G1 | a factor's slope, log-curvature, ceiling and floor under a gain exponent; the four placements; the single-substrate law; Fisher information of (g, e) |
| G2 | a gain and a weight as one parameter at a SUM edge |
| G3, G3b | the site form against exact occupancy; rank at rest; per-group shares, direct and normalised; per-relation gains as site shares |
| G4 | route shares from per-group logits; zero gradient within a group; expression shares against the as-built weights |
| G5 | the balance weights and their tie; a sigmoid lambda |
| G6, G6b | per-ion pore shares; the conductance law against the exact mean; a gain on the pores |
| G7 | the reversible law's slopes; rank at rest; a second admissible set |
| G8 | the cyclase's two slopes |
| G9 | Hill n against a gain exponent |
| G10 | the entry gain's placements |
| G11 | which perturbations separate min, product, OR, sum and one site from independent sites |
| G12 | group sizes on a scratch build (illustration only) |

**Not established.**
- Every count on the v5 graph or the as-decided graph (protein, `protein_entity` and `RCPT_` kinds), which are not on
  disk. G12's scratch build (4 December 2026, node types gene, metabolite and reaction) is an illustration, not
  evidence about either.
- How much co-movement of a node's inputs inside the graph identifies an operator or a group value; the parallel pass
  plans this (its I9). Its report was not on disk when section 4 was written; section 4 cites its progress log,
  step 5, only.
- Whether 9.57's gate logits are per edge alone or per edge and channel (not read).
- The number of new group parameters: it depends on the groupings ruled (Q7) and on which gains are fixed (Q5).

