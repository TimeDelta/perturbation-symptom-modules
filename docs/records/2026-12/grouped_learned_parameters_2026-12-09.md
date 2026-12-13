# Grouped learned parameters for the operator table: synthesis for the owner

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> **What this is.** The synthesis of the session's answer to the owner's message of 9 December 2026 (07:15 UTC), "The
> edges could be grouped or something with learned params", after "I meant no learned per edge" (07:13 UTC), on the
> operator table of `non_sum_aggregators_2026-12-09.md`. Four passes, all filed here: a design
> (`grouped_learned_parameters_2026-12-09_design.md`), an identifiability pass
> (`grouped_learned_parameters_2026-12-09_identifiability.md`), a refutation of both
> (`grouped_learned_parameters_2026-12-09.check.md`) and this synthesis.
>
> **Model.** Opus 5.5, not Fable. It calls itself a reading of the repository with mathematics derived in it, not
> research: no literature or web page was read, nothing physiological is asserted from memory, and what would need the
> literature is marked "needs a Fable pass". It is flagged here as work done on Opus, under CLAUDE.md ("Models"): a
> physiological claim in it, or a reading of it for a decision, is rechecked by a Fable pass before it is relied on.
>
> **Finished.** Yes (its log, step 17).
>
> **Checks.** The refutation (Opus 5.5) reproduced the arithmetic of both passes and found 116 of 117 quotations at
> their lines, but found three table rows (T1, T2 and T7) learn a value edge by edge without saying so, and several
> identifiability claims hold only for a depth-1 graph and a head the project does not have as built. This synthesis
> keeps what survived and lists what did not in its section 6. It re-ran the passes' scripts
> (`grouped_learned_parameters_2026-12-09/synth_rerun/`) and rechecked its numbers
> (`grouped_learned_parameters_2026-12-09/synth_checks.py`) and citations
> (`grouped_learned_parameters_2026-12-09/synth_cites.py`, 88 of 88). No pass checked this synthesis itself. Every
> number in it is a test value on a synthetic design, not physiology, as its header says.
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
> **Paths.** Names of the session's scratch directory, including the absolute path, name its working copy, which is not
> kept. `aggregators_1209/report.md` and `aggregators_1209/math.md` are filed as `non_sum_aggregators_2026-12-09.md` and
> `non_sum_aggregators_2026-12-09_math.md`, and `refute_math.md` there as
> `non_sum_aggregators_2026-12-09.check_math.md`. In `grouped_params_1209/`: `report.md` is filed as
> `grouped_learned_parameters_2026-12-09.md` and `report.progress.md` as
> `grouped_learned_parameters_2026-12-09.progress.md`; `design.md` and `identifiability.md` as
> `grouped_learned_parameters_2026-12-09_design.md` and `grouped_learned_parameters_2026-12-09_identifiability.md`;
> `refute.md` as `grouped_learned_parameters_2026-12-09.check.md`; each other `*.progress.md` beside its report; and the
> scripts, outputs, reruns (`synth_rerun/`) and two drafts of a section 0 (`_section0.md`, `_synth_section0.md`) under
> `grouped_learned_parameters_2026-12-09/` with their names unchanged. The repository read is the session's worktree
> `.claude/worktrees/record-answers-1208` at `666599cc` (on `main`). One scratch name is not a working copy:
> `agent_ad1bb_graph_full_2026-12-04` is a scratch build of the base graph made on 4 December 2026 (not v5), whose
> relation types and group sizes are counted here as an illustration only; it is not filed, being a graph build and not
> part of this work. Several of its scripts name the session's worktree or scratch folder by absolute path; to run one
> again, point those paths at a checkout of the commit read and at the work folder.

Opus 5.5, 9 December 2026. **Not research** under CLAUDE.md "Models": no literature and no web page was read, and
nothing physiological is asserted from memory. Every statement is (a) a reading of the repository, cited path:line with
a short exact quotation, (b) mathematics derived in one of this workflow's passes or here, with the check that holds it,
or (c) marked **needs a Fable pass**. **Every number is a test value on a synthetic design, not physiology**, unless the
line says it reads the repository or a build. No number here was measured on the v5 graph or the as-decided graph,
neither of which is on disk.

**What this synthesises.** Three passes of this workflow, all in
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/grouped_params_1209/`:
`design.md` (checks G1 to G12), `identifiability.md` (checks I1 to I9) and `refute.md` (checks R1 to R22 and 117
quotations). Only what survived the refutation is kept, with its corrections; what did not is in section 6.

**How every kept number was re-checked** (files in the same directory):

- `design_checks.py`, `refute_checks.py` and `identifiability_checks.py` were re-run unchanged into `synth_rerun/`.
  All three exited 0, and their outputs are identical to the passes' outputs apart from timings and one path string.
- The three citation checks were re-run from the worktree root: 58 of 58 (design), 21 of 21 (identifiability) and
  116 of 117 (refutation; the one miss is identifiability's "PR:3167" for words that run on to line 3168).
- `synth_checks.py` (output `synth_checks_output.txt`, checks S1 to S12) re-derives the refutation's own new numbers
  and the closed forms with independent code. It confirms each, and adds one condition (S6, section 2.3).
- The worktree `record-answers-1208` at `666599cc` (= origin/main) was read only and is unchanged.

**Abbreviations.** PR `docs/preregistration.md`; OD `docs/open_decisions.md` (cited by line; a decision row is one
line); SS `docs/study_sheet.md`; NI `docs/nonlinearity_inventory.md`; REC
`docs/records/2026-12/item37a_pore_reactions_2026-12-06.md`; under `mechanistic_pathway_learning/`: LRE
`models/linear_response_encoder.py`, NOH `models/noisy_or_pathway_module_model.py`, ED `evaluation/experiment_data.py`,
RI `graph/reactome_import.py`, MP `graph/membrane_potential.py`, BPG `graph/build_physiology_graph.py`; RMM
`experiments/run_main_model.py`. "Row n" is a row of the operator table in the previous workflow's
`aggregators_1209/report.md` 1.1. "[compound]" stands in quotations for the word the owner asked not to be used. SE is a
standard error; e is an edge's elasticity at rest, e = K/(K + S0) (OD:201); the per-edge map is f_e(x) = e x / (1 + (1 -
e) x) (OD:201).

**The owner's words of 9 December 2026** (from the task text; not yet in the repository). Of the non-sum aggregators:
"It can't be a separate param per edge though obviously"; then "I meant no learned per edge"; then "The edges could be
grouped or something with learned params". All three passes read this the same way, and the refutation found the
reading sound: **a sourced per-edge constant is allowed; a learned parameter is not set edge by edge; one learned value
may be shared by a group of edges.** "Could be ... or something" is a suggestion, not a ruling on any particular
grouping, so each grouping is still "decided one by one" (CLAUDE.md, Modelling) and 37g still decides whether a group
value with no evidence bound may be learned.

## 0. The answer in brief

**Every quantity the operator table uses can meet "no learned per edge"**: each is sourced per edge and fixed, or one
learned value shared by a group, or fixed by the table. Three of the design's rows had to change for that to hold
(section 6). Binary labels locate a group value well only where sourced edges pin the scale, roughly where seeds enter
at several depths or large perturbations trace the curvature, and never the spread of true values within the group.

**Sourced per edge and fixed, with no learned value on top:**

- an edge's elasticity e = K/(K + S0) where Km and S0 are sourced. 9.81 (4) already treats a sourced e as adding no
  learned parameter: its first level puts e on the edge "as a fixed weight with no nonlinearity ... adding no learned
  parameter" (OD:201). None is held yet;
- the stoichiometric exponent (held on Human-GEM edges, BPG:227);
- a compound's occupancy, from 37h's sourced affinities and item 29;
- each pore's weight at `VM_c` (held, MP:233) and the Nernst map;
- a Hill coefficient, where sourced (37e);
- an isozyme's share, if taken from expression within a cell class (question 5).

Whether a sourced per-edge range is instead learned inside its bounds, as 37g already does for affinities, is question
1.

**Learned, one value per group:**

- **e at positive-sign factor edges**: the relation's existing gain, read as the map's e, per relation type (37f (4)'s
  grain) or per relation x cell class with one channel per class;
- **the weight w at sum edges**: the existing gain per relation x channel, as it is today;
- **the cyclase's stimulated share**: per relation x channel, as ruled under 9.97 (OD:217);
- **a pool's outside-sink share (lambda) and a reversible reaction's reverse-to-forward ratio (rho)**: per node kind x
  compartment and per group of reactions, each replacing two gains that are then fixed (question 5). As built, rho
  reaches Human-GEM reactions only, since every Reactome reaction is imported as not reversible (RI:590);
- **shares**, only between groups that meet at nodes (a group value can never separate members of one group); an
  endogenous ligand's site affinity per group only if question 6 allows.

Any of these whose only bound is its definition stays fixed until 37g's reach is ruled (question 2). Each grouping is
its own decision, and a group needs a minimum size, since a group of one edge is a learned value per edge (question 4).

**Fixed by the table:**

- e = 1 at sum edges, and on the relations 9.81 (3) keeps linear;
- isozyme shares equal unless sourced, pore shares equal within each ion, independent sites, Hill n = 1 where
  unsourced;
- the relation gain at 1 at site, `VM_c`, catalyst, balance, reversible and substrate-exponent edges, and the entry
  gain at 1 where occupancy is sourced;
- a factor of negative sign is not built on 1 - f_e(x), which falls below zero for e > 1/2 (a Fable question).

**The operator itself should not be learned per group.** It is fixed by the table, each row after its Fable question.
A perturbation that moves one input of a node carries exactly no information on a blend of sum and product; minimum and
product differ only when two inputs move; and a blend of two laws has no physiological reading unless a Fable pass
finds one, which CLAUDE.md's rule that "the closest version to physiology is used" would require. If the owner wants
the data heard on it, the place is a separately reported robustness reading on combined perturbations (question 7).

**What the existing per-relation gain already covers.** It is one learned value per relation and channel that
multiplies every message of its relation (LRE:1302-1307, 1719), below 0.9 in this build (PR:4126).

- At sum edges it already is the group-learned weight.
- It is already ruled to learn the cyclase's stimulated share (9.97, option C).
- Read as e at factor edges, it is also 37f (4)'s learned fallback (under the edge reading, which is open) and 9.81
  (3)'s "relation's shared linear gain" (OD:201).
- Elsewhere it only duplicates a held or group value.
- It does not cover the curvature at sum edges, shares within one group, competition at a site or any spread within
  its relation. The study sheet already names the last as the "one global ratio" problem (SS:160).

**What binary labels can identify** (section 2; test values on synthetic designs, nothing on the project's graph):

- **A per-edge e: no.** With 10 perturbations on the edge its SE is 1.14 at moderate sizes and 0.252 at large ones,
  and on a graph with loops 92 to 97% of edges are unidentified when every edge is learned.
- **A group e: relative to a pinned scale.** SE falls as 1/sqrt(edge-perturbation pairs) while sourced edges pin the
  scale (0.281 at 20 edges, moderate sizes). With nothing sourced, the groups' common level is weakly located at
  moderate sizes (SE 0.36 to 75, by graph depth, grouping and head) and roughly at large ones (0.15 to 1.8).
  Contrasts between groups are identified.
- **A group e beside the same relation's gain: one number near rest** (SE 26 to 51 times larger). Reading the gain as
  e removes the pair.
- **A group value carries an error set by the spread within the group**, which more data do not remove. A sourced
  value beats it only where that spread exceeds the source's own error.

**For the owner** (section 4): eight questions, the first whether "no learned per edge" reaches 37h's per-pair offset
and four other per-edge learned values ruled or built before 9 December.

## 1. The table

One line per quantity the operator table uses. "Learned per X" means one learned value shared by every edge or node of
X, never set edge by edge. Where the only bound is the quantity's definition (an elasticity in (0, 1], a share in
[0, 1]), whether it may be learned waits on question 2 of section 4; until then it is fixed at the value named. The
check ids in brackets are where the arithmetic is (section 2 lists them). Operator rows are those of the previous
report's table.

| # | Quantity (operator rows) | Sourced per edge? | If unsourced: grouping, or fixed | Constraint and bound | Fable question |
| --- | --- | --- | --- | --- | --- |
| 1 | e at a positive-sign FACTOR edge (rows 1, 2, 5's `cofactor_of`, 8, 13) | e = K/(K + S0) per edge, 9.81 (3). **Not held**: Km is "one extraction away" in the held BRENDA release, and "S0 for brain tissue is not held" (OD:201) | **The relation's existing gain, read as the map's e**: one learned value per relation type, or per relation x cell class with one channel per class. As e it is one parameter; as a separate multiplier or exponent beside e it is a second one, confounded at rest (G1, I6 B) | e in (0, 1] by a sigmoid. e = 1, the linear edge, is a category of the table, not a learned limit (G1). The only bound is definitional, so fixed at 1 until question 2 is ruled, as 9.81 (3) already keeps "the relation's shared linear gain" (OD:201). Learning e inside a sourced K and S0 range on one edge would be learning per edge (question 1) | Which relations' edges saturate; Km and S0 per edge; whether S0 differs by cell class; how far e spreads within each candidate group |
| 2 | A FACTOR of negative sign | No law chosen | **Not built on 1 - f_e(x)**: it equals (1 + (1 - 2e) x)/(1 + (1 - e) x) and falls below 0 for x > 1/(2e - 1) once e > 1/2; at e 0.8 it is -0.50 at x = 3 (R2, S1). The rows of row 1 are all positive-sign edges, so the table is not broken as written | Must keep the factor at or above 0 | Whether any negative-sign factor remains once the rows are settled, and with which law |
| 3 | The weight W at a SUM edge, a flux share times an elasticity (SS:345) (rows 4, 5's activity group, 9, 10) | **Not held**: the held `weight` is "1 for every edge but the driving-force edges" (RI:506-507) | **The existing gain per relation x channel, as a multiplier** (LRE:1719). It is already a group-learned weight: "each shared by every edge of their relation" (SS:160). A second learned W beside it is never identified (G2: a zero singular value at every perturbation size) | Sign from the edge; magnitude below `maximum_gain`, 0.9 in this build (PR:4126). After 37f (5) removes the clamp, nothing registered bounds it (question 2) | Flux shares and elasticities per edge |
| 4 | e at a SUM edge (its curvature; rows 4, 5, 9) | K and S0 per edge (9.81 (3)). **Not held** | **Fixed at 1** (linear). Learned beside the learned w it is two learned values on one slope: correlation -0.98 to -1.00 and SE(e) 26 to 51 times larger near rest (I6 B, R22, S11). Also fixed at 1 on the relations 9.81 (3) names: "`encodes`, `regulates_transcription_of`, `member_of`, `product_of` and the electrical `driving_force` ... stay linear" (OD:201) | none | As row 1 |
| 5 | Site shares at a SITE for endogenous ligands (rows 5, 12, 14) | Resting occupancy **not held** | **Fixed**, or one log-affinity per group (relation x target kind) normalised per site, theta = a/(1 + sum of a), if question 6 allows. The site's gain is **fixed at 1**: as an exponent or a multiplier it leaves rank 2 of 3 at rest, and as a multiplier a lost ligand reads 1 - g = -0.20 at g 1.2 (G3, R3) | The normalised form keeps the free share above 0 at every node (G3, R3); a per-group share used directly reaches -0.20 with three members (G3) | Endogenous ligands' resting occupancy; which compound-target pairs compete with them at one site |
| 6 | Site shares for compounds | Occupancy from 37h's affinities and item 29's concentrations. 37h's fallback carries "a per-pair offset shrunk toward the class value" (PR:3219), a learned value per `targets` edge; and "The fallback is not used for receptor ligands at all" (PR:3226) | **Not a group default.** A receptor ligand with no affinity goes to sourcing ("no value for receptor ligands: send to sourcing", PR:3227). Elsewhere 37h stands as ruled, subject to question 1 | 37h's soft clamp to the class's sourced range (PR:3219-3220) | 37h's own (class definition) |
| 7 | Which pairs share a site (rows 5, 14) | A same-site mark per pair; **not held** | **Fixed: independent sites.** A learned mark per pair is learned per pair of edges | none | Which pairs share a site; whether the held action type settles it |
| 8 | Isozyme route shares (row 1) | Flux share per isozyme, **not held**. Expression within a cell class is a per-node sourced candidate; the as-built class weight is relative within a gene and cannot be compared across isozymes (G4: 0.539/0.461 against 0.889/0.111) | **Fixed equal**, as decided ("losing one of k catalysts removes 1/k of the input", LRE:56), **or per node from expression** (sourced, not learned). Group logits cannot separate them: the `catalyzed_by` edges into one reaction share every held key, so the logit's gradient is exactly 0 (G4, refutation 1.11). The catalyst group's gain is fixed at 1 | Shares sum to 1 per node | Whether flux share follows expression, protein level and turnover |
| 9 | Conductance share per pore at `VM_c` (row 11) | "the project holds no conductance for an individual channel" (MP:492). **Not held** | **Fixed: an equal split of the ion's conductance.** A logit per pore population is a logit per pore for at least 48 of 52 populations (REC:116-117; S2). The gain on `driving_force` is fixed at 1: it duplicates the held weight (MP:233) and moves a one-pore block from +24.60 mV to +15.14 or +42.17 mV at gains 0.8 or 1.2 with the gain inside the law, or +19.68 or +29.52 mV as a plain multiplier (G6b, R3) | Shares per ion sum to 1, so blocking any of one ion's pores leaves the denominator at or above 1 - s_ion (0.3635 for K+, against -0.273 as built; G6, R3) | Each pore's conductance; the same-pore table of 17 November, which "is held nowhere" (REC:117) |
| 10 | The Nernst map on pool edges into `VM_c` (row 11) | A fixed function of held values: "E_i already carries the valence through its 1/z" (MP:226) | **Fixed** (no parameter) | none | Whether pool messages should carry it |
| 11 | rho, a reversible reaction's resting reverse-to-forward ratio (row 3) | **Not held** | One value per group keyed by `reversible` and subsystem (ED:717-718, 738), or **fixed**. As built every Reactome reaction has `reversible=False, subsystem="Reactome"` (RI:590), so rho reaches Human-GEM reactions only. **Learn rho or the two relation gains, never both**: (rho, theta_S, theta_P) set two slopes, rank 2 of 3 (G7) | [0, 1) by a sigmoid; definitional only (question 2) | The law and rho per reversible reaction; which Reactome reactions are reversible |
| 12 | lambda, a pool's outside-sink share (row 10) | **Not held** | lambda = 0, a balance, is a **table category** (a sigmoid at -30 gives a weight of 1.07e13; G5). For lambda > 0: one value per node kind x compartment (both loaded, ED:715, ED:742), or fixed. **Both relation gains fixed**: the weights 1/lambda and (1 - lambda)/lambda differ by exactly 1 (G5) | [0, 1]; definitional only (question 2) | Which pools have an outside sink |
| 13 | pi_s, the cyclase's stimulated share (row 6) | None found (9.97) | **Learned per relation x channel, ruled**: "whose existing per-channel relation gain learns the weight from the data (the owner: "Option c")" (OD:217). The Gs edge's gain follows it (G8). If the stimulating edges also saturate, (pi_s, e_Gs, e_bg) has rank 2 of 3 at rest (R3), so their e stays fixed at 1 or is sourced | [0, 1]; no evidence bound; ruled on 8 November, before 37g (question 2) | pi_s |
| 14 | Hill coefficient n (rows 4, 5, 8) | Per population, "sourced and not assumed to be 1" (PR:3094-3095) | **Fixed at 1** where unsourced: "a population whose coefficient cannot be sourced keeps 1 with that stated in its row" (PR:3095-3096). A gain exponent and n give one slope at rest (G9) | n > 0 | Which regulators are cooperative, with which n |
| 15 | Stoichiometric exponent (row 2) | **Held** on Human-GEM edges (BPG:227, ED:724-725); dropped by the Reactome import (RI:591), recoverable by re-import (engineering) | **Fixed** (sourced). The gain at substrate edges is fixed at 1, since an exponent g multiplies it | > 0 | Whether kinetic order equals the coefficient |
| 16 | The seed's entry gain (row 13) | The seed is item 29's occupancy, or -1 for a loss; the gain is per entry relation x channel (LRE:1708) | **Fixed at 1 where occupancy is sourced**: at rest the gain is one common scale on every occupancy (G10). Or 9.154's offsets per error source (question 3) | 9.154 applies only where a source states a spread: "A value whose source states no spread stays fixed" (OD:264) | none beyond item 29 |
| 17 | Headroom, 37f (3) and (4) | "(3) a sourced upward headroom per node wherever one can be sourced" (PR:3134) | "(4) a learned headroom per relation type as the fallback where no value is sourced" (PR:3135). **Read on the edge it is row 1's e** (e = H/(1 + H)), and the two cannot both be learned; kept on the node it is a second ceiling (question 3) | Per node | How a node's maximum relates to its inputs' ceilings |
| 18 | The operator: each row's form, AND or OR, minimum or product, one site or independent sites, maximum or sum, balance or not | The gene rule is held per node but not loaded (BPG:14-15); the rest is **not held** | **Fixed by the table**, each row after its Fable question. Not learned per group (section 2.5, question 7) | none | Each row's law; whether any physiology blends a sum and a product |
| 19 | The size of a group | none | A group of one edge is a learned value per edge, and of two nearly so. On the scratch build of 4 December (not v5) the smallest groups hold 2 and 4 edges (R16). A floor is needed: below it, merge into the parent key or fix (question 4) | none | none |

## 2. Identifiability results

Every result below is on a synthetic design with planted test values (e 0.5 on (0, 1], gain 0.5, perturbation sizes
small U(-0.1, 0.1), moderate U(-0.5, 0.5), large U(-0.95, 3), losses x = -1 and halves of these). Unless a line says
otherwise, the readout is identifiability.md's noisy-OR head on two modules with readout slope 5, and the design is of
depth 1 (each perturbation moves one edge's source, and a module reads that edge's target). The ids name the checks:
G (design), I (identifiability), R (refutation), S (this synthesis). Every G, I and R number was reproduced by
re-running its script; S checks are independent code.

### 2.1 Four facts that decide most of it (derived; I1, I6 A, R1, R9, S1, S4, S10)

1. **A complete loss passes every edge map as -1, whatever e**: f(-1, e) = -1 (OD:201 states "f(-1) = -1"; I1, R1,
   S1). A gene loss says nothing about the e of its own out-edges. With the gain as a multiplier, the loss's message is
   exactly -g w, so it reads the gain alone (I6 B: SE(g) 0.0293 from losses only).
2. **Near rest, e is seen only through the slope.** df/de = x (1 + x)/(1 + (1 - e) x)^2, about x near rest. With the
   scale known and two observations at plus and minus x (continuous readout, unit noise), SE(e) times |x| is 0.707
   (I1; S10: 7.089 at x = 0.1).
3. **Anything else that scales the response takes the slope away and leaves the curvature**, e x^2/(1 + (1 - e) x)^2,
   whose information grows like x^4: SE(e) times x^2 is 1.414, so 141.2 at x = 0.1 against 7.09 with the scale known.
   One complete loss pins the scale and brings it back to 7.107 (I1, R1, S10).
4. **At rest the gains and the e's enter only through each edge's slope g_r w e_G**, so the changes that keep every
   slope are invisible to small perturbations. Their number equals the number of connected components of the graph
   whose vertices are relation types and e-groups, joined where an edge has both (I6 A on four layouts; R9 200 of 200
   and S4 300 of 300 random layouts). Groups equal to relation types leave one invisible direction per relation; a
   grouping that crosses relation types leaves one per component.

### 2.2 A per-edge learned e (the reference the owner excluded; I2, I9, R14, R20)

- One edge learned, every other edge known, head learned, 10 perturbations on the edge: SE 5.32 (small), 1.14
  (moderate), 0.252 (large); no information from losses alone. With 50 perturbations: 2.45, 0.501, 0.113 (I2).
- Every edge learned one by one with the head: median SE 115 (moderate) and 2.76 (large) (I2).
- On a random graph with loops (80 nodes, 197 edges, 4 relation types, 400 single-seed perturbations of which 71 are
  held out whole; I9): with every edge learned, 97% (moderate) and 92% (half losses, half large) of edges are not
  identified. 23 of 197 edges carry no information at all: 12 whose target reaches no module node and 11 whose source
  no training perturbation moves. 8 to 10 edges are moved only by held-out perturbations, so per-edge learning leaves
  them at their starting value.
- Per-edge learning matches a group value only at about 100 large or 1,000 moderate perturbations per edge (R14: RMS
  error 0.0205 and 0.0267 against the group's 0.0274, spread sigma 0.5 on logit e, head known). The owner's exclusion
  and what binary labels can carry agree at these test values.

### 2.3 A group-learned e (I3, I4, I9, R10, R11, S6)

- **With the scale pinned by sourced edges**, SE(e_G) = s / sqrt(the edge-perturbation pairs in the group): SE times
  sqrt(k n) is 3.65 to 3.97 (moderate), 1.40 to 1.67 (half losses, half large) and 15.6 to 18.5 (small) (I3, R10). At
  k = 20 edges and 10 perturbations each: 1.29, 0.281 and 0.0796 (small, moderate, large) at head slope 5, and 0.435,
  0.111 and 0.0823 at slope 15 (I3; R10 re-derived 1.315, 0.2805, 0.0767 and 0.4409, 0.1098, 0.0807).
- **Losses alone tell nothing** about the e of the seed's own out-edges, at any k (fact 1).
- **With every edge in a learned group and nothing sourced, a group's level is located roughly at best, and how
  roughly depends on the graph's depth, the grouping and the head** (corrected; section 6):
  - depth 1, noisy-OR at slope 5: one group's SE about 75 at moderate sizes for any k of 5 or more, and 1.75 to 1.82
    at large sizes; at slope 15, 4.03 and 0.472 (I3, R10);
  - the same head with seeds entering at two depths: 0.69 (moderate) and 0.23 (large), against 75.3 and 1.80 at depth 1
    (R11);
  - one logistic module instead (S6, independent): depth 1 gives 30.1, 1.16 and 0.20 (small, moderate, large); two
    depths give 4.5, 0.73 and 0.25. So two depths helped at small and moderate sizes under both heads, and not at large
    sizes under the logistic one;
  - the random graph with loops (I9; 197 edges, seeds at many depths, gains known): e grouped by relation type (44 to
    53 edges a group) has SE 0.45 to 0.78 (moderate) and 0.19 to 0.23 (half losses, half large); grouped by target
    kind across relations (63 to 70 edges), 0.36 to 0.48 and 0.15 to 0.19.
  - So across the designs tested, with nothing sourced, a group's SE was 0.36 to 75 at moderate sizes and 0.15 to 1.8
    at large ones (or half losses and half large), on a planted 0.5 in (0, 1]. Replicate fits agree in kind: with every
    edge in one group at depth 1, half losses and half large, 5 to 95% of fitted values fall between 0.167 and 1.0 (I4).
- **Contrasts between groups are identified**: the log-ratio of two groups' e has SE 1.47, 0.711 and 0.441 at k = 5, 20
  and 50 (moderate), and 0.397, 0.198 and 0.124 (large) (I3).

### 2.4 A group e beside the same relation's gain (I6, I9, R22, G1, S11)

- **Near rest they are one number** (fact 4). Depth 1, head known, one group of 100 edges, 10 perturbations each (I6 B,
  re-derived R22): with the gain as a multiplier, learning it moves SE(e) from 0.525 to 13.7 (small, correlation
  -0.999), from 0.111 to 0.523 (moderate, -0.977) and from 0.031 to 0.091 (large, -0.937). Near rest the factor is 26
  to 51 across the three placements and the depth-2 design (S11). With a continuous readout, design's G1 gives
  correlations -0.9998, -0.994 and -0.984; the binary analogue is I6 B's exponent column, -1.000, -0.994 and -0.986.
- **Large perturbations separate them** through the curvature, at a cost of a factor 1.4 to 6 on SE(e) (I6 B, C).
- **Complete losses separate them with the gain as a multiplier** (half losses, half small: 0.746 to 0.747, correlation
  -0.056), **not with the gain as an exponent** (a loss gives 0^g = 0), and **weakly with the gain inside the map**
  (1.46 with half losses and half small; 0.0621 with half losses and half large) (I6 B; refutation 5.10). With the head
  learned in depth-2 chains, losses plus small perturbations leave the pair unidentified, and losses plus large ones
  separate it (0.140 to 0.142) (I6 C).
- On the random graph, learning the four gains costs a factor 3 to 5 at moderate sizes (2.2 to 3.8 against 0.45 to
  0.78) and little with half losses and half large (0.23 to 0.29 against 0.19 to 0.23); a grouping across relations
  costs less (1.26 to 1.37 with the gains learned) (I9).
- **The design's answer removes the pair at factor edges**: read the gain as the map's e, so there is one parameter
  (G1: the single-substrate law equals 1 + f_e(x) with e = 1 - theta to 2.2e-16, and any exponent other than 1 at the
  same slope misreads it by 0.090 to 0.173). At sum edges e stays fixed at 1 (table row 4).

### 2.5 An operator learned per group (I5, G11, R12, R21, S9)

- **A blend of sum and product gets exactly no information from a perturbation that moves one input of a node** (I5:
  0; R12 1.8e-16; S9 1.75e-16). It acts only through the cross term.
- With both inputs moving together (one node, 500 perturbations, logistic head with bias -1 known): SE(lambda) 1.229,
  0.504 and 0.252 at head slopes 1, 3 and 10 (I5; R12 1.223, 0.502, 0.251; S9 1.237, 0.506, 0.251). At slope 3 the
  labels cannot tell the sum (0) from the product (1).
- Shared by k nodes with combined perturbations: SE times sqrt(k n) 12.3 to 12.6 (slope 3, head learned; I5).
- From one seed reaching both inputs through two paths (gain 0.5, e 0.5), at k = 100 and 10 perturbations a node: 128
  (small), 4.79 (moderate), 0.896 (large) and 0.514 (half losses, half large) with the logistic head; 106, 5.66 and
  5.79 with the noisy-OR head (I5). So single-seed perturbations do not identify a shared blend, except at large sizes
  with a steep head.
- Minimum against product differ only when two members move (G11: -0.40 for both at one member; -0.40 against -0.64 at
  two); one site against independent sites only with two ligands present (0.9286 against 0.9800); AND against OR at one
  member (-1 against -0.333).
- A generalised mean's exponent p is informed by one moving input, weakly: SE 2.5 (moderate) and 0.42 (large) at
  k = 100, one input; 0.13 with both inputs, large (I5).
- The encoder's existing learned exponent, `power_mean`, is per node type and channel (`torch.zeros(num_node_types,
  propagation_channels)`, LRE:614) and "is not in the registered model" (NI:78). With one moving message its value
  depends on p only through a 1e-30 clamp, within about 0.1 of p = 1 (I5, R21).
- 9.122 records the owner's plan to "harvest more labels for localized perturbations of any two properties with a path
  between on this graph so that things are better constrained" (OD:242). That is the kind of data a blend would need.

### 2.6 Shares from group logits (I7, G4, R13, S5)

- Routes of one group get equal shares and a gradient of exactly 0 (G4; I7: 5.6e-11, finite-difference noise). A
  common shift of every logit is invisible, so one group is the reference.
- Only contrasts between groups that meet at a node are identified, within each connected set of such groups (I7:
  0.381 and 0.364 for meeting groups; groups that never meet the reference, not identified).
- Contrast of two groups (planted 0.5), nodes of two A and two B routes, 5 perturbations a route, head learned: 3.52,
  1.65, 0.858 and 0.399 at k = 1, 5, 20 and 100 nodes (moderate); 1.15, 0.521, 0.283 and 0.135 (half losses, half
  large). From losses alone not identified with the head learned (with it known, 0.104 at k = 100) (I7).
- **This holds only while each route's e is known** (corrected). If the routes' e is learned in the same groups,
  nodes of one composition give rank 2 of 3 at rest (R13, S5); a second composition or single-group nodes restore rank
  3. With the head known, SE of the contrast rises from 0.60 to 2.82 at moderate sizes (1.25 with 20 single-group
  nodes beside) and from 3.15 to 81.8 at small sizes (R13).

### 2.7 A group value standing in for values that differ edge by edge (I8, R14, S8, S12)

- **The spread within a group sets an error that more data do not remove.** With the true logit e spread by sigma 0.5,
  the group's RMS error for a held-out perturbation is 0.031 at x = +0.5 (the target's RMS is 0.106) and 0.102 at
  x = +2 (target 0.281); with sigma 1, 0.046 (0.127) and 0.168 (0.368) (I8).
- A complete loss at the edge is predicted exactly by every method (fact 1); the error enters one hop on.
- **A sourced value beats the group only when the spread exceeds the source's error.** A sourced value within a
  factor 1.4 (tau 0.35 on logit e) beats the group at sigma 0.5 and 1 (I8), and loses to it at sigma 0.25: 0.0145
  against 0.0203 at x = +0.5 (R14; S8 0.0144 against 0.0204).
- Shrinkage toward the group, 37h's shape, gives the group's own error at these test values: the weight on an edge's
  own data, sigma^2/(sigma^2 + SE^2) in logit units, is 0.013 to 0.049 at sigma 0.5 and 0.048 to 0.17 at sigma 1 (S12;
  identifiability.md gave 0.16 for the last).

### 2.8 The head (R15, S7) and what "inf" means (R20)

- **The as-built head has "One learnable [0, 1] gate per (pathway module, graph node)"** (NOH:44), which the synthetic
  head lacks. With those gates learned, a group e's SE rises from 0.56 to 2.93 (moderate), 0.142 to 0.435 (large) and
  0.19 to 0.24 (half losses, half large) (R15); an independent design with one logistic module gives 0.52 to 2.46 and
  0.115 to 0.39 (S7). Losses suffer least because a loss pins its own node's gate.
- As decided, 9.158 removes the supports ("Under 9.158 (adopted 30 November 2026, not built) the supports go", SS:160),
  and "Each module's readout weight of D entries becomes a scale and a bias" (OD:268), which matches the synthetic
  head's slope and bias; its reduce is "an attention over the members" (OD:268), which a sum does not match. That head
  was not modelled.
- In identifiability.md "inf" is a threshold verdict (an eigenvalue below 1e-10 of the largest). Without the threshold
  the SEs are of order 1e4 to 1e5 (k = 100, small: 5.18e4; every edge learned, small: median 8.1e4; R20). They are
  truly infinite only where an edge carries no information.

### 2.9 Not established

- **Any number on the project's graph.** Which perturbations move each candidate group, the head's fitted slopes and
  the mix of losses and partial perturbations decide the real SEs; none was measured, and CLAUDE.md asks that a number
  carry its graph.
- **Channels.** The gain is per relation and channel (LRE:1101, 1302-1307) and every design here has one channel.
  More channels add gains and head weights and so, by fact 4, more invisible directions at rest, unless e is shared
  across channels.
- The 9.158 head, several stable states (PR:3144-3145) and the hard floor's kink (0.6% of node values in I9). I4's
  replicate fits and I9's random graph were re-run but not re-derived with independent code.

## 3. Registration

### 3.1 37f (4), generalised

- **What is registered**: "(4) a learned headroom per relation type as the fallback where no value is sourced, and none
  where no ceiling exists" (PR:3135-3136), with the owner's narrowing "per-relation-type. and only for the unsourced
  values is good for that per-relation learned fallback" (PR:3137). The design keeps both halves: learned only where
  nothing is sourced, and one value per group.
- **What would change, each an amendment:**
  - *The quantity*: from a node's headroom to whichever quantity is unsourced at each operator edge (table rows 1, 5,
    11, 12 and 13), with the relation gain's role set per row (section 0).
  - *The group*: per relation type stays the default. Every other key is its own decision, taken one by one: relation x
    target kind, relation x cell class, node kind x compartment for pools, 9.154's error source. Keys the loader does
    not read (the gene rule, the Reactome entity class, the pore population, 37h's class) need a build change first.
    And a floor on the size of a group (table row 19).
- **37f (4)'s headroom is row 1's e only under the edge reading, which is open.** 37f (3) is "a sourced upward headroom
  per node" (PR:3134), and the previous report left open whether it becomes a constraint on a node's saturable
  in-edges. Under the edge reading (e = H/(1 + H)) the fallback headroom and the gain read as e are one parameter and
  cannot both be learned. If e is grouped by relation type, the fallback headroom and that relation's gain are one
  number at rest in any case (fact 4).
- **9.81 (3) and 37f (4) then say one thing at factor edges.** 9.81 (3): "unannotated edges keep the relation's shared
  linear gain" (OD:201). With the gain read as e, that shared gain is the per-relation fallback e. At sum edges they
  still differ (e linear under 9.81 (3), learned under 37f (4)); the table keeps 9.81 (3) there (row 4).
- **Item 42 (1)**: its round is "h = P(sum_r gain_r S_r h + u)" (PR:4123). Under the table gain_r is w at sum edges,
  e at factor edges and 1 elsewhere, which amends item 42 (1) beside the operator amendment of 37f (1).

### 3.2 37g

- **The rule**: "A learned parameter is clamped to whatever bound its own evidence supplies, and one with no bound of
  any kind stays fixed" (PR:3167-3168). The bounds it names are evidential: "the published range where only a range
  exists, a depletion null where one exists, and a measured occupancy where one exists" (PR:3172-3173). The form is "a
  bounded transform rather than by projection after each step" (PR:3175), which every parameterisation in the table
  meets (sigmoids, normalised shares, normalised log-affinities).
- **A bound that comes only from a definition** (an elasticity in (0, 1], a share in [0, 1]) is not named. It meets
  the owner's reason that "leaving it unbounded leaves the amount of error it absorbs unbounded" (PR:3170-3171), but not
  "there's no data on its bounds" (PR:3170). Whether it counts decides whether table rows 1, 5, 11, 12 and 13 are
  learned or fixed (question 2).
- **The relation gains after the clamp.** In this build the gains are "all below the contraction bound" (LRE:1303) and
  the clamp stays "In this build only" (PR:4126); 37f (5) removes it (PR:3139). Nothing registered bounds the gains
  afterwards, so 37g read literally would fix every relation gain, 37f (4)'s learned fallback and 9.97's pi_s. Under
  the table the question narrows: at factor edges the gain is e, bounded by definition; at sum edges it is w, with no
  bound of any kind; elsewhere it is fixed at 1.
- **9.97 option C** ("Ruled later on 8 November 2026", OD:217) learns pi_s through a gain ten days before 37g ("The
  owner, 18 November 2026", PR:3168). Whether 37g reaches back is the owner's.
- **37g itself learns sourced values per pair.** "The affinities are learned from the first build, inside their
  clamps" (PR:3187-3188), "elsewhere a learned affinity is clamped to its own published range" (PR:3195), and D2 "is
  learned inside its measured occupancy range the same way" (PR:3197). That is a learned value per edge inside its
  evidence, registered before 9 December. So the design's first rule, "a sourced value carries no learned parameter on
  top of it", contradicted a registered item as written; the form that survives is **no second learned value beside a
  sourced or group-learned one**. Whether a sourced per-edge K and S0 range is likewise learned inside its bounds, or
  fixed at a point under "no learned per edge", is question 1.

### 3.3 37h's per-pair offset, and the other per-edge learned values already ruled

- **37h**: "a pair with no sourced value starts at the median of the sourced pairs of its class in log space, with a
  per-pair offset shrunk toward the class value" (PR:3218-3219), Class being "the GtoPdb family of the protein, pinned
  release, crossed with the pair's mode of action" (PR:3220-3221), ruled with "1-4. go with recommendations"
  (PR:3218). A pair is one `targets` edge, so this is a learned value per edge, shrunk toward a group value. **Whether
  "no learned per edge" bears on it is flagged here, not answered** (question 1).
- What the arithmetic can add, without ruling (S12, I8, R14; test values): with the per-edge information of these
  designs, the weight shrinkage gives an edge's own data is 0.013 to 0.17, so the per-pair offset moves little beyond
  the class value unless an edge is moved by many large perturbations. 37h's own per-pair information was not
  measured.
- **The same scope question reaches four other learned values ruled or built before 9 December**, which the design and
  identifiability passes did not all list:
  - 37g's per-pair affinities learned inside their clamps (PR:3187-3188, 3195) and D2's occupancy (PR:3197);
  - 9.122's "one categorical gate per contested pair" (OD:242), which learns a choice among competing edges;
  - 9.57's soft edge gates, "already a learned per-edge multiplier of this kind (one logit per gated edge, pulled to its
    evidence prior), but they are not registered" (OD:200);
  - 37j's carrier shares, "learned from the class median in log space with a per-[compound] offset and a soft clamp, as
    37h has it" (PR:3306-3307): one value per compound, which is one per edge for a compound with one carrier.
- The owner on 7 December, withdrawing the rule against per-node parameters: "there are already per-edge parameters
  for certain relationships per the physiology so that also breaks it" (OD:256; the withdrawal itself is stated at
  SS:160, "was withdrawn on 7 December 2026 (9.135)").
- **The closest registered precedent for grouping is 37i.** The owner was asked "whether one gate per [compound] shared
  across the central isoforms should replace the per-isoform gates" and answered "Yes" (PR:3267-3268); "So the
  registered form is one binary gate per [compound]" (PR:3269), shared over three isoforms. It also carries an
  identifiability rule: the gates "stay subject to its identifiability screen after the held-out draw" (PR:3274-3275).
  A grouped value in the operator table could take the same screen.
- **9.80 (a)** is the ruled form of a tie between two group values: "the secondary coupling gain constrained to at
  most the primary" (OD:200), as "`couples_primary` gain times sigmoid(theta)" (OD:200). The same row offered "(c)
  per-edge strengths (668, or 668 C)", which was not chosen. That fits grouping but is not a ruling on it. The table
  adds three ties of the same kind (rows 11, 12 and 13).

### 3.4 9.154, the owner's grouping by provenance

- 9.154: "one bounded offset per shared error source applied across every edge that source supplied" (OD:264), from
  the owner's "apply each single param as a half width across applicable edges"; the owner answered "Yes please" to the
  recommendation on 27 November. It is not registered, and the row was "Recorded 27 November 2026 without the owner
  having read the row" (OD:264).
- It applies only where a source states a spread ("A value whose source states no spread stays fixed", OD:264), so it
  does not reach every sourced per-edge constant in the table.
- Its grouping `[R 9]` is open: "what counts as one source (a publication, a method within a publication, a laboratory
  across publications, or a method across laboratories) is the owner's to rule" (OD:264). With `[R 9]` set at a
  publication, a publication that supplies one value gets one learned offset for one edge (derived). So `[R 9]` also
  decides a group size (question 4).

### 3.5 What a ruling would touch (for the build; not ruled here)

- **Code**: the gain tensor of shape (relations or 1, channels) (LRE:1101) read by row role; new tensors per group
  (route and site logits, lambda, rho), each keyed by a column the loader holds. LRE:1303's docstring ("all below the
  contraction bound") goes stale when the clamp goes. A sourced or group e must enter after the in-degree share: 9.81
  (4) records that `edge_weight` "enters as a share", so that "only e relative to the node's other inputs would
  survive, not its absolute size" (OD:201). The gain already multiplies after the share (LRE:1719).
- **The study sheet**: "The operator's 476 gains (28 relations × 17 channels) are each shared by every edge of their
  relation" (SS:160) and the parameter charts change once group values and gains fixed at 1 are ruled, so the diagrams
  rule applies in that turn.

## 4. Questions only the owner can answer

1. **What "no learned per edge" covers.** On 9 December you said, of the new aggregator quantities, "I meant no learned
   per edge". Several values learned per edge or per pair were ruled or built before that: 37h's per-pair affinity
   offset shrunk toward its class value (PR:3219); 37g's affinities learned inside their published ranges
   (PR:3187-3188); 9.122's categorical gate per contested pair (OD:242); 9.57's per-edge gate logits (built, not
   registered; OD:200); and 37j's per-compound offset, which is one per edge for a compound with one carrier.
   (a) Does the 9 December rule reach any of these, or only the new aggregator quantities? (b) For the new quantities,
   where one edge's K and S0 range is sourced, is its elasticity learned inside that range (as 37g does for affinities)
   or fixed at a point? (c) Is 37h's shape, a group value plus a per-edge offset shrunk toward it, allowed for them? At
   this workflow's test values the offset moved little beyond the group value (weight on an edge's own data 0.013 to
   0.17).
2. **A value whose only bound is its definition.** 37g fixes a learned value "with no bound of any kind" and names only
   evidential bounds (a published range, a depletion null, a measured occupancy). Several unsourced group values have
   only a bound from their definition: an elasticity in (0, 1], a share in [0, 1], a reverse-to-forward ratio in
   [0, 1). Does such a bound count, so these may be learned per group, or do they stay fixed (elasticity at 1; the
   ratio and shares at values you set)? And once 37f (5) removes the 0.9 gain clamp, nothing registered bounds the
   relation gains: does 37g then fix them, and does it reach 9.97's learned stimulated share of the cyclase, ruled on 8
   November, ten days before 37g?
3. **What the existing relation gain stands for.** Today one gain per relation and channel multiplies every message
   of its relation. The proposal gives it a role per operator row: (a) at positive-sign factor edges it *is* the edge's
   elasticity e, one parameter, so it cannot be confounded with a separate e; (b) at sum edges it is the weight w, and
   e there stays fixed at 1, since an e learned beside w is poorly identified (its standard error 26 to 51 times larger
   near rest); (c) at site, membrane-potential, catalyst, balance, reversible and substrate-exponent edges it is fixed
   at 1, where it would only duplicate a held or group value. This amends item 42 (1). Do you accept it? Two choices go
   with it: is 37f (4)'s learned headroom per relation type that same edge elasticity (so it is not learned a second
   time on the node) or a second ceiling on the node; and does the seed's learned entry gain stay beside item 29's
   sourced occupancy, become fixed at 1 or give way to 9.154's offsets per error source?
4. **Which grouping, and how small a group may be.** The default group for an unsourced quantity is the relation type
   (37f (4)'s grain). Alternatives: relation x target kind; relation x cell class (an elasticity per cell class, which
   reads physiologically only with one channel per cell class, since with several channels one edge in one cell class
   would carry several elasticities); node kind x compartment for pools; 9.154's error source. Each is its own decision.
   (a) Which grouping for each quantity? (b) What is the smallest group a learned value may have? A group of one edge is
   a learned value per edge: at least 48 of the 52 pore populations hold one pore each (REC:116-117), and with 9.154's
   `[R 9]` set at a publication one source can supply one value. Below the floor, is the group merged into its parent
   key, or is its value fixed? (c) Should the training perturbations that move each candidate group, and its Fisher
   information, be measured on a build of the current graph before (a) is ruled? Running it is engineering; reading it
   for a decision is a Fable pass.
5. **Shares among routes, and values tied together.** (a) Isozyme shares: equal, as decided ("losing one of k
   catalysts removes 1/k of the input"), or per node from expression within a cell class, which is sourced and not
   learned? A group value cannot separate the isozymes of one reaction, because they share every held key. (b) Where a
   share is learned (the cyclase's stimulated share under 9.97), the stimulating edges' own elasticity and the share are
   one value at rest; the proposal fixes those edges' e at 1 and learns the share. (c) Where two relation gains meet one
   physiological value (a pool's production and depletion gains and its outside-sink share; a reversible reaction's two
   gains and its reverse-to-forward ratio), the proposal learns the one value and fixes both gains, in the form of 9.80
   (a). Do you accept (b) and (c)?
6. **Endogenous ligands at a receptor site.** For compounds you ruled "no uniform fallback. it's too non-physiological"
   (PR:3215-3216) and that the fallback is "not used for receptor ligands at all" (PR:3226; both 37h). An endogenous
   ligand's resting occupancy at its receptor is not held either. It could take one learned log-affinity per group
   (relation x target kind), normalised at each site so the free share stays positive, or be fixed until sourced. Does
   the 37h ruling bear on endogenous ligands too (a related decision, taken on its own case), or may a group value be
   learned for them?
7. **Learning the operator itself.** Should each node's aggregator (sum or product, minimum or product, AND or OR, one
   site or independent sites, maximum or sum, balance or not) be fixed by the operator table from the physiology, each
   row after a Fable pass (the recommendation), learned per group as a blend of laws or fitted only as a separately
   reported robustness reading? Labels barely tell the laws apart: a perturbation that moves one input of a node carries
   exactly no information on a sum-product blend; minimum and product differ only when two inputs move; and a blend of
   two laws has no physiological reading unless a Fable pass finds one. Your planned harvest of localized pair
   perturbations (9.122) is the kind of data a robustness reading would need.
8. **What to source first.** In every design tested with nothing sourced, binary labels located a group's level only
   roughly: a standard error of 0.36 or more at moderate sizes and 0.15 or more at large ones, on a planted 0.5. Sourced
   values on part of the graph pin the scale: with 80 of 100 edges sourced, a group of 20 edges reached 0.28 and 0.08.
   A group value also carries an error set by how much the true values spread within the group, which more data do not
   remove, and only a Fable pass can estimate that spread. Should the Fable pass that 9.81 (3) already assigns
   ("Compiling the list is research and goes to a Fable pass", OD:201), on Km and S0 per edge and on the spread of e
   within the candidate groups, be queued before the groupings are ruled?

## 5. Needs a Fable pass

1. Which relations' edges saturate (9.81 (3)'s list), with Km and S0 per edge; whether S0, and so e, differs by cell
   class; and how far e spreads within each candidate grouping (relation type, target family, node kind). The spread
   sets a group's error floor, and a sourced value beats the group only where the spread exceeds the source's error.
2. Whether a factor of negative sign remains once each operator row is settled, and with which law (1 - f_e(x) falls
   below 0 for e > 1/2).
3. Endogenous ligands' resting occupancy at their receptors; which compound-target pairs compete with them at one
   site; which pairs of compounds share a site, and whether the held action type settles it.
4. Whether flux share among isozymes follows expression (and protein level and turnover), whether a reaction's rate is
   proportional to its catalyst amount and whether routes that would share a group value have similar shares.
5. Each pore's conductance (or each pore population's, 37a (iv)) and the same-pore table of 17 November, which "is
   held nowhere" (REC:117).
6. rho per reversible reaction, and which Reactome reactions are reversible (the import sets every one to
   `reversible=False`, RI:590; reading reversibility from the source is then a build change); lambda per pool, and
   which pools have an outside sink; the cyclase's stimulated share.
7. Hill coefficients per regulator, and whether two regulators of one node differ.
8. Whether any physiology has a blend of a sum and a product of factors, and which law each node kind takes (the
   previous report's 7.1 to 7.7).
9. Whether kinetic order equals the held stoichiometric coefficient.
10. For any class key proposed for elasticities or endogenous affinities in 37h's manner, whether the class predicts
    the value, with the "strict definition" 37h's own class needed (PR:3217).

## 6. Dropped after refutation

Each item was claimed by one of the three passes and does not survive as written. The ids name the refutation's rows
and the checks.

**Recommendations that learned per edge without saying so**

- *Conductance shares "learned per pore population"* (design T7). The same-pore table gave "52 populations over the 56
  pore reactions" (REC:116-117), so at least 48 populations hold one pore (S2): a logit per population is a logit per
  pore. Replaced by an equal split per ion (table row 9).
- *"37h's class fallback already applies" to compounds at sites* (design T2). It carries a per-pair learned offset
  (PR:3219) and "is not used for receptor ligands at all" (PR:3226). Replaced by table row 6.
- *An elasticity learned inside a sourced K and S0 range as the default* (design T1's "evidence bound"). That is a
  learned value per edge, as 37g's affinities are (PR:3187-3188); moved to question 1.
- *"A sourced value carries no learned parameter on top of it (9.154's error offsets aside)"* (design 1.1). It
  contradicted 37g's registered learning of sourced values inside their bounds. Kept as "no second learned value
  beside a sourced or group-learned one" (section 3.2).
- *9.154 "fits every sourced per-edge constant"* (design 5.4). It applies only where the source states a spread, and
  under `[R 9]` set at a publication it can be one offset per edge (section 3.4).
- *The lists of per-edge learned values already in the design* (design Q1, identifiability Q1). They missed 37g's
  per-pair affinities and 9.122's gate per contested pair, and neither pass cited 37i, the closest grouping precedent
  (section 3.3).
- *No floor on group size* (both passes). Added as table row 19 and question 4.

**Claims about the gain and the shares**

- *The gain read as e "keeps the floor at every value"* (design 0, 1.2). True for positive-sign factors only (R2, S1);
  table row 2.
- *"Inside ROUTES ... the gain as e still covers e, and pi comes from T6"* (design 3.1), and *"Shares are slopes at
  rest ... no curvature is needed"* (identifiability 7). Both hold only while each route's e is known; with shares
  learned, the routes' e and the share are one value at rest (R13, S5; section 2.6).
- *pi_s tied to the Gs edge's gain, as derived* (design T11, G8). Derived with linear stimulating edges; with saturation
  on them, (pi_s, e_Gs, e_bg) has rank 2 of 3 (R3). Table row 13 fixes those edges' e.
- *e at sum edges "learned per relation type" beside the learned w* (design T5). Two learned values on one slope, which
  the design's own rule forbids (refutation 3.6). Table row 4 fixes it at 1.
- *"A learned group gain and a learned or sourced w are one parameter"* (design G2 wording). Only when both are
  learned; with w sourced, g silently rescales a sourced value, which is a question for 37g or 9.154 (refutation 3.7).
- *rho grouped by `reversible` and subsystem* (design T9). Both are constant on every Reactome reaction (RI:590), so
  the keys separate Human-GEM reactions only (table row 11).

**Identifiability claims stated without their conditions**

- *"the groups' common level is not identified at small or moderate sizes: one group's SE stays about 75 whatever k"*
  (identifiability 0, 10). A depth-1 result at head slope 5 with the noisy-OR head: 4.03 at slope 15 (I3), 0.69 with
  seeds at two depths (R11), 1.16 with a single logistic module (S6) and 0.36 to 0.78 on the pass's own random graph
  (I9). Restated in section 2.3.
- *The section 0 standard errors* (1.14, 0.25; 1.29, 0.28, 0.08; 0.71, 0.44; 0.40, 0.135) and *"Sharing helps as 12.5 /
  sqrt(k n)"* (identifiability 0). Each holds for its stated head (noisy-OR at slope 5; logistic at slope 3), which
  section 0 did not state (R10, R12).
- *"A sourced value within a factor 1.4 beats it everywhere tested"* and *"Per-edge learning is worse than the
  group"* (identifiability 0 (f)). The first reverses at a spread of 0.25 (R14, S8); the second at about 100 large or
  1,000 moderate perturbations per edge (R14).
- *"Learning g multiplies SE(e) by 14 to 50"* (identifiability 6). By its own table it is 26 to 51 (S11).
- *"Complete losses separate them in the multiplier form, and only there"* (identifiability 6). Inside the map a loss
  also separates them, weakly (refutation 5.10).
- *"inf"* as a standard error (identifiability 3, 4, 9). A threshold verdict; without it the values are of order 1e4
  to 1e5, and only edges with no information are truly infinite (R20).
- *The synthetic head as the project's head* (identifiability, unstated). The as-built head learns a gate per module
  and node (NOH:44), which raises a group e's SE about five-fold at moderate sizes (R15, S7); the as-decided head of
  9.158 was not modelled.
- *corr(g, e) -0.9998, -0.994, -0.984 as the labels' confounding* (design 0). Those are for a continuous readout; the
  binary analogue is -1.000, -0.994, -0.986 (I6 B).
- *math 2.6 (d)'s SE of 0.529 to 0.591 for a blend* (design 4). It depends on a head slope math.md never stated (already
  dropped in the previous report).

**Registration readings**

- *37f (4)'s headroom "is" a group e by relation type* (identifiability 1.1). Only under the open edge reading; 37f (3)
  is per node (PR:3134).
- *`power_mean` as a registered precedent* (identifiability 1.1). "The mixture is not in the registered model" (NI:78),
  and its exponent is per node type and channel (LRE:614).
- *A group parameter "is allowed"* (identifiability 1.1). "Could be ... or something" is a suggestion, not a ruling on
  any grouping.
- *OD:256 as "withdrawing the rule against per-node parameters"* (design 5.3). OD:256 says the rule "does not bar a
  per-protein parameter"; the withdrawal is stated at SS:160.

**Small corrections**

- G1 (c)'s spread at x = -0.9 is 0.22, not 0.21 (R2; S3: 0.22155).
- identifiability's "PR:3167" for a quotation that runs on to line 3168.
- identifiability 8's shrinkage weight at sigma 1 reaches 0.17, not 0.16 (S12).

