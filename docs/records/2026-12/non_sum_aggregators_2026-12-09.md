# Non-sum aggregators with no parameter per edge

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> **What this is.** The synthesis of the session's answer to the owner's question of 9 December 2026 (01:44 UTC), "So
> what about letting those errant aggregators be non-sum-based (multiply, divide, etc)?", under the owner's constraint
> "It can't be a separate param per edge though obviously" (01:48 UTC). Seven passes, all filed here: a map of the
> repository (`non_sum_aggregators_2026-12-09_repo_map.md`), the mathematics (`non_sum_aggregators_2026-12-09_math.md`),
> a design (`non_sum_aggregators_2026-12-09_design.md`), two refutations
> (`non_sum_aggregators_2026-12-09.check_math.md`, `non_sum_aggregators_2026-12-09.check_design.md`), a completeness
> check (`non_sum_aggregators_2026-12-09.check_completeness.md`) and this synthesis. Two later checks of the draft
> decision row (`non_sum_aggregators_2026-12-09.check_draft_row_quotes.md`,
> `non_sum_aggregators_2026-12-09.check_draft_row_reading.md`) are filed beside them.
>
> **How this file was made.** The synthesis pass was refused writing it ("Subagents should return findings as text, not
> write report files", its summary, point 1). It returned its text, and the session saved that text as it came. The
> title line above was added at filing; the pass's own title follows its summary.
>
> **Model.** Opus 5.5, not Fable. It calls itself a reading of the repository with mathematics derived in it, not
> research: no literature or web page was read, nothing physiological is asserted from memory, and what would need the
> literature is marked "needs a Fable pass". It is flagged here as work done on Opus, under CLAUDE.md ("Models"): a
> physiological claim in it, or a reading of it for a decision, is rechecked by a Fable pass before it is relied on.
>
> **Finished.** Yes (its log ends "Done").
>
> **Checks.** It keeps only what survived the two refutations and the completeness check, all on Opus 5.5 the same
> morning; its section 8 lists what they refuted. It re-ran the seven check scripts, which reproduced their saved
> outputs apart from timing lines (`non_sum_aggregators_2026-12-09/synthesis_reruns/`), and recomputed every number it
> keeps (`non_sum_aggregators_2026-12-09/synthesis_checks.py`, Y1 to Y32 and Y12b). No pass checked this synthesis
> itself.
>
> **Since.** Section 5's draft row was revised after this synthesis (v2 at 07:16 UTC, v3 at 15:15 UTC and v4 at 15:31
> UTC on 9 December 2026, after the two checks of v3 filed beside this), and a second row on the owner's proposal was
> drafted (14:08 UTC; v2 at 15:31 UTC). In between the owner wrote, on 9 December 2026: "I meant no learned per edge"
> (07:13 UTC); "The edges could be grouped or something with learned params" (07:15 UTC, taken up in
> `grouped_learned_parameters_2026-12-09.md`); "Right. I wasn't suggesting to LEARN the aggregation operator. Just
> specifying it by type" (14:05 UTC); "i'm worried though about the extra params needed to learn per-edge saturation"
> (14:41 UTC); "but i mean the exact constants in the saturation function would be different per edge, physiologically"
> (15:03 UTC); and "yes please" (15:15 UTC) to the plan in which each edge's saturation constant is sourced and none is
> learned. The two rows the session drafted from this work (headed 9.167 and 9.168 in the drafts) are recorded in
> `docs/open_decisions.md` separately from this filing, on 9 December 2026; the rows there, not the drafts in the work
> folder nor the draft in any report here, are the record of what the owner accepted and proposed. The ids 9.167 and
> 9.168 are the drafts' headings (another draft of 8 December 2026 was also headed 9.167); where the log gives a row
> another id, the log's id is the one that stands.
>
> **Paths and words.** Names of the session's scratch directory, including the absolute paths, name its working copy,
> which is not kept. `settle_point_decided_1208/report.md` is filed as `settle_point_as_decided_2026-12-08.md` (its
> other files as `settle_point_as_decided_2026-12-08*`). In `aggregators_1209/`: `report.md` is filed as
> `non_sum_aggregators_2026-12-09.md` and `report.progress.md` as `non_sum_aggregators_2026-12-09.progress.md`;
> `repo_map.md`, `math.md` and `design.md` as `non_sum_aggregators_2026-12-09_repo_map.md`,
> `non_sum_aggregators_2026-12-09_math.md` and `non_sum_aggregators_2026-12-09_design.md`; `refute_math.md` and
> `refute_design.md` as `non_sum_aggregators_2026-12-09.check_math.md` and
> `non_sum_aggregators_2026-12-09.check_design.md`; `completeness.md` as
> `non_sum_aggregators_2026-12-09.check_completeness.md`; `verify_967_quotes.md` and `verify_967_reading.md` as
> `non_sum_aggregators_2026-12-09.check_draft_row_quotes.md` and
> `non_sum_aggregators_2026-12-09.check_draft_row_reading.md`; each other `*.progress.md` beside its report; and every
> script, output, rerun (`synthesis_reruns/`), draft row (`draft_row_9_167*.txt`, `draft_row_9_168*.txt`) and other work
> file (`section0.txt`, `verify_967_report_head.md`, `verify_967_report_edits.md`, `verify_967_*.txt`,
> `verify_967_edits.json`) under `non_sum_aggregators_2026-12-09/` with its name unchanged. The repository read is the
> session's worktree `.claude/worktrees/record-answers-1208` at `666599cc`, then on `main` (the two checks of the draft
> row read `8b0bd2ed`, also on `main`). One scratch name is not a working copy: `agent_ad1bb_graph_full_2026-12-04` is a
> scratch build of the base graph made on 4 December 2026 (not v5), whose relation types and group sizes are counted
> here as an illustration only; it is not filed, being a graph build and not part of this work. Several of its scripts
> name the session's worktree or scratch folder by absolute path; to run one again, point those paths at a checkout of
> the commit read and at the work folder. Where a quotation reads "[compound]", the source has the word the owner asked
> replies not to use; the report says so.

SUMMARY (40 lines or fewer)

1. The report is given in full below. I did not write report.md: the harness refused it ("Subagents should return findings as text, not write report files"). On disk in /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/aggregators_1209/ are: report.progress.md (the log), synthesis_checks.py and synthesis_checks_output.txt (independent checks Y1 to Y32 and Y12b), and synthesis_reruns/ (all seven of the workflow's check scripts re-run, each identical to its saved output apart from timing lines). The worktree is unchanged (666599cc, git status empty).
2. Answer: yes under reading (i). The operator comes from a fixed table, keyed by node kind (plus two facts held per node: a reaction's gene rule and an entity's class) and by each in-edge's relation type and sign. Nothing is learned per edge and nothing is set per edge.
3. Reading (ii): the operators add no number per edge. At a FACTOR, SITE or VM_c edge, the saturation constant follows from the edge's weight (FM8). But physiological weights are themselves per-edge values that are not held yet (O4). With the held weights of 1, every factor's slope is its relation's fallback constant. Seven closures need per-edge values that are not held: a same-site mark per pair, a conductance per pore, Reactome stoichiometric counts, a Hill coefficient per regulator, inhibition steeper than -1, substrate inhibition, and route membership beyond relation types.
4. The rule: 1 + y = (1 + u) x prod over groups. Each group is a SUM, a FACTOR, ROUTES, a SITE or ALL-OF (min or product, with curated alternative pairs counted as one OR member), and each group has a floor at 0. Beside these sit two node laws: the conductance law at VM_c and a balance at pools whose every sink is in the graph. The table has 15 rows plus a row 7b.
5. What it fixes: S1 exactly (-0.25 in both cases). S2 gives -1 at the reaction, but only if the bottleneck's placement keeps a factor of 0; every placement tested undoes it (-0.400, -0.336, -0.275). S18: 0.929 where the pair is marked as one site, 0.98 as the fallback, against 1.70 as built. S3 (60.57 mV) is exact in form but needs a conductance per pore and a Nernst log map on the pool edges. Also fixed: case 9 (-1.000 against -0.200), plasma binding (+0.818 against +0.450) and the shunt. Refuted: competition at RCPT_ nodes (FD1).
6. Numerics:
   - There is no contraction and no unique fixed point; the registration already gives up uniqueness at PR:4129-4130.
   - 9.81's review (ii) stands: a node with k factors has a log-coordinate slope of up to k.
   - New ways for a level to have no steady state: a pool past its consumers' capacity, a loop whose gain rises from 0.8 to 1.067, and binds pairs under amount x activity.
   - Collapse states are reached from rest at about a 40 per cent loss of one input.
   - The registered root-finder reports a root beyond an edge map's pole as settled (-12.112486, where the root in the domain is -0.887514), so the solver needs a domain test.
   - Solving a balance node in log coordinates changes the stability verdict (at lambda 0.2: -0.35 in the sum form, +0.05 in the log form).
7. Registration:
   - Amend 37f (1) for the operators, and item 42 (1) where the seed becomes a factor (FD14: treat item 42 (1) the same way for edge saturation and for the operators). Add Amends: membrane_potential_build if VM_c takes the conductance law.
   - Reopen 9.97 Q2.
   - Item 40 (4) needs a rule for a level that does not settle.
   - 9.81's "must be odd" sentence is contradicted by every product, site and minimum.
   - Prerequisites: 9.110's fractional reading with input weight 1, O4 and O6.
   - The rule is a frame plus 20 related decisions, to be taken one by one.
8. The record of the two acceptances: a new row 9.167, corrected after the refutation passes (4,261 characters, 14 emphasis markers, 3 cells), plus a 119-character pointer in 9.81, which takes it to 18,769 against the 19,000 ceiling. It must be shown to the owner before any commit.
9. Dropped after refutation (section 8):
   - "nothing changes to first order";
   - "log coordinates answer review (ii)";
   - "collapse is specific to products";
   - "the log update is only engineering";
   - "SITE at RCPT_ closes N5";
   - the draft's fixed Michaelis-Menten form;
   - the draft's "37f (3) stands as written";
   - the draft's single reading of "integrator node";
   - several numbers (M15's 0.0623 becomes 0.0553; M19's 0.63 becomes 0.559; Z10's example).
10. Section 6 has 19 questions for the owner and section 7 has 20 items that need a Fable pass. The first question: which nodes "integrator nodes" meant. There are three candidates: a node on a gain-one loop, a pool whose every sink is in the graph, or 9.118's adaptive receptor state.

=====================================================================================================================

# Non-sum aggregators with no parameter per edge

Synthesis for the owner. Opus 5.5, 9 December 2026. This is not research. No literature or web page was read, and nothing physiological is asserted from memory. Every statement is one of three kinds:
- a reading of the repository, cited as path:line with a short quotation;
- mathematics derived here or by a pass of this workflow, marked "derived" and checked numerically (section 9);
- an item marked **needs a Fable pass**.

**What was read.**
- The worktree `record-answers-1208` at `666599cc` (= origin/main), read only and unchanged.
- The prior analysis `settle_point_decided_1208/report.md`: sections 0, 1a, 1b and 2.
- The six reports of this workflow, in full: `repo_map.md`, `math.md`, `design.md`, `refute_math.md`, `refute_design.md` and `completeness.md`, with their check scripts and outputs, `section0.txt` and `draft_row_9_167.txt`.

**What was kept.** Only what survived the two refutation passes and the completeness pass, with their corrections applied. Section 8 lists what they refuted.
- All seven check scripts were re-run and reproduce their saved outputs exactly, apart from timing lines.
- `synthesis_checks.py` recomputes every number kept here with independent code.
- Every repository line quoted here was re-read at its line.

**Abbreviations.**
- PR `docs/preregistration.md`; OD `docs/open_decisions.md`, cited by row id (each row is one line); SS `docs/study_sheet.md`; NI `docs/nonlinearity_inventory.md`; RR `configs/registered_rules.json`; EQ `docs/exploration_queue.md`.
- LRE `mechanistic_pathway_learning/models/linear_response_encoder.py`; RF `.../models/root_finder.py`; ER `.../models/exposure_ramp.py`.
- BPG `.../graph/build_physiology_graph.py`; RI `.../graph/reactome_import.py`; MP `.../graph/membrane_potential.py`; DEN `.../graph/drug_entry_nodes.py`; NTR `.../graph/neurotransmission_regulation.py`; CM `.../graph/curated_mechanisms.py`.
- ED `.../evaluation/experiment_data.py`; MDT `.../perturbation/map_drug_targets_to_graph_nodes.py`; MCS `experiments/measure_complex_conjunction_semantics.py`.
- "[compound]" stands in quotations for the word the owner asked not to be used.

Keys of the earlier passes are kept so that each point can be traced:
- S, A, B, C and O: the prior analysis;
- M: math.md; Z: design.md;
- Q and FM1 to FM8: refute_math.md;
- R and FD1 to FD29: refute_design.md;
- X, N, P, I and R1 to R5: completeness.md.

**Every number is a test value, not physiology**, except Z2c and Q28, which read the build's own constants.

**The two readings of "It can't be a separate param per edge though obviously"**, used throughout:
- **(i)** No new *learned* parameter per edge. The operator and everything that sets it are not fitted edge by edge. Learned parameters stay shared, as the gains already are (one per relation and channel).
- **(ii)** No new per-edge quantity *of any kind*, sourced constants included, beyond what the as-decided design already holds per edge. It holds:
  - the relation type and its two endpoint types;
  - the sign;
  - the `weight` column, which is "1 for every edge but the driving-force edges of the computed membrane-potential build" (RI:506-507), and the `targets` magnitudes (ED:691-692);
  - the stoichiometric coefficient on Human-GEM reaction edges (BPG:227);
  - the registered `sequesters` weight (PR:3300-3301).

The owner's words of 9 December come from the task text. The repository does not hold them yet: `git grep "Per edge saturation"` finds nothing.

## 0. The answer in brief

**Can the errant aggregators be non-sum without a parameter per edge? Yes under reading (i). Under reading (ii), the operators themselves add nothing per edge, but several of the cases they would fix need per-edge values the design does not hold yet.**

**The rule.** Each node takes 1 + y = (1 + u) x prod_g A_g, a product over groups of its in-edges. Each group takes one of five forms:
- a sum (SUM);
- one factor (FACTOR);
- parallel routes of factors (ROUTES);
- a shared denominator (SITE);
- all-of (ALL-OF: a minimum or a product, with each curated alternative pair counted as one member).

Each group is floored at 0. Two node laws stand beside the groups: the parallel-conductance law at `VM_c`, and a balance at pools whose every sink is in the graph. The form is read from a fixed table by:
- node kind, plus two facts per node: a reaction's gene rule and a Reactome entity's class;
- each in-edge's relation type and stored sign.

Nothing in the choice is learned, and nothing is set edge by edge. A node the table does not name keeps the decided sum.

**Reading (i)** holds in every row. Every learned quantity the rows use is per relation and channel, per relation type, or already registered (FD10).

**Reading (ii).**
- The operators add no per-edge number. At a FACTOR, SITE or `VM_c` edge, the saturation constant follows from the edge's weight W (FM8, Q31):
  - e = W at a factor;
  - s = 1 - W for the ligand, or -W for a competitor, at a site;
  - s = W/(E - V0) at `VM_c`.
- **But the physiological weights are themselves per-edge values that are not held** (prior O4, open). With the held weights of 1, every factor's slope at rest is its relation's fallback constant (I5, X14).
- Seven closures need per-edge values that are not held (section 1.3).

**What it fixes (section 2).**
- **S1:** -0.25 in both cases at a reaction node, where the decided node gives 0.
- **S2:** exactly -1 at the reaction, against the decided -0.5525, **provided the bottleneck's placement keeps a factor of 0**. Every placement tested undoes it: -0.400, -0.336 or -0.275 (I4).
- **S18:** 0.929 where the pair is marked as one site, 0.98 with the independent-site fallback, against 1.70 as built.
- **S3:** exact in form (60.57 mV), but not usable as built.
- Also fixed: case 9's "no effect alone", required complex members, plasma binding as a site, and the shunt.
- **Not fixed:** a blocker competing with the endogenous ligand at an `RCPT_` node (FD1).

**What it costs numerically (section 3).**
- No contraction and no uniqueness. The registration gives these up from the saturation commit on anyway (PR:4129-4130).
- 9.81's review (ii) stands. In log coordinates each Michaelis-Menten factor is 1-Lipschitz, but a node of k factors reaches k (FM2).
- New ways to have no steady state:
  - a pool past its consumers' capacity;
  - a loop whose gain a rising factor lifts past one (0.8 at rest, 1.067 at an activator of +1);
  - `binds` pairs under amount x activity.
- Collapse is reached from rest at about a 40 per cent loss of one input.
- The registered root-finder reports a root beyond an edge map's pole as settled (-12.112486, where the root in the domain is -0.887514), so the solver needs a domain test.
- A balance node solved in log coordinates gets a rate of its own, which changes the registered stability verdict. That rate is therefore a modelling choice, not engineering.

**What it needs registered (section 4).**
- An amendment of 37f (1), which names saturation and no other operator.
- Item 42 (1)'s "+ u" changes where the seed becomes a factor.
- `Amends: membrane_potential_build` if `VM_c` takes the conductance law.
- Reopening 9.97 Q2 (case 9).
- A rule for a level with no steady state. Item 40 (4) has none, and the ramp prototype answers by refusing the perturbation.
- 9.81's "must be odd" sentence is contradicted by every product, site and minimum.
- Three prerequisites come first:
  - 9.110's fractional reading with the input weight fixed at 1;
  - physiological weights (O4);
  - item 29's absolute occupancy over 37k's renormalised share (O6).
- The rule is a frame plus 20 related decisions, each decided on its own (4.5).

**The two acceptances (section 5).** Both fall within 37f's text as open choices that the owner has now ruled. The draft is a new row 9.167 plus a pointer in 9.81. The refutation passes corrected the first draft:
- the map's form, Michaelis-Menten or Hill, is not ruled;
- the change in what 37f (3)'s headroom does is the session's reading, and waits on the owner;
- so does the meaning of "integrator node", which has three referents;
- the gain range that exact adaptation needs is neither read in nor read out.

## 1. The operator rule

### 1.1 The table

"Held" means the as-decided design holds the quantity at the cited line. e is an edge's saturation constant: sourced, or 37f (4)'s per-relation-type fallback. (i) and (ii) are the two readings.

| # | Node and in-edges | Operator | Quantities, and where they are held | (i) | (ii) | Needs a Fable pass |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `reaction` <- `catalyzed_by`, `catalyzes_reverse_transport` (Human-GEM reactions) | One catalyst group read by the gene rule: 'or' terms form ROUTES (isozymes), 'and' terms form ALL-OF (subunits); no rule gives SUM | The rule is a node attribute ("the AND/OR structure of the rule is kept as a reaction attribute, not expanded", BPG:14-15; written at BPG:209). `ExperimentData` does not load it (ED:712-730), so a loader change is needed (engineering, FD6). Route shares come from the weights. As held (1) these are equal, which is the decided "losing one of k catalysts removes 1/k" (LRE:56). Reactome reactions carry no rule; their catalysts are entities (row 7) | yes | yes with equal shares. Physiological shares are one value per `catalyzed_by` edge (O4; FD8, R7: losing A gives -0.60 at shares (0.6, 0.3, 0.1), against -0.333) | min or product for 'and' |
| 2 | `reaction` <- `substrate_of`, `cosubstrate_of` | One FACTOR per substrate edge (independent binding), or one SITE over the substrates (one site). Exponent 1 or the stoichiometric coefficient | Each edge's e: from W at a factor once the weights are physiological, otherwise the relation's fallback. The coefficient is held on Human-GEM edges (`"stoichiometric_coefficient": abs(float(coefficient))`, BPG:227). It is discarded for Reactome edges (`for species_id, _ in reaction.reactants`, RI:591) | yes | yes, except an exponent on Reactome edges (FD4) | which law per reaction. Once edges saturate, "mass action" (LRE:54) no longer chooses between the two; they agree only at e = 1 (FM6). Whether kinetic order equals the coefficient |
| 3 | reversible `reaction` <- `product_opposes` (derived) | Either the one-site reversible law, a SITE over substrates and products with W_S = 1/(1 - rho) - theta_S, W_P = -rho/(1 - rho) - theta_P and s = theta (Q24: 5.3e-15), or signed ROUTES (forward and reverse saturating independently) | rho per node. theta follows from W given rho | yes | yes (rho per node) | which law, and rho. Either way, the floor at -1 forbids reversal (A3); keeping it is the owner's call |
| 4 | `reaction` <- `activates`, `inhibits`, `regulates_release`, `redox_capacity`, `voltage_gates` | One regulation group, SUM among the regulators (the non-competitive fallback), multiplying rows 1 to 3, floored at 0 | w and e. An inhibitor factor 1/(1 + theta x) needs \|W\| < 1: theta 1.5 puts a pole inside the domain at x = -0.667 (P2). `voltage_gates` carries a linear message in mV with weight 1 (RI:502). At a gain of 0.05 per mV, a -25 mV change takes the group to -0.250 (X1 (c)), so it needs the group floor or a gating map per pore (per node). A calcium store that 9.75 routed as a participant of its release reaction would be read twice if 9.75's multiplier is also on (N6) | yes | yes | which regulators are required (own FACTOR); the gating map |
| 5 | `protein` <- `encodes` (amount); `targets` (one FACTOR each); `cofactor_of` (one FACTOR each); the rest (`activates`, `inhibits`, `binds`, `oxidatively_modifies`, `couples_*`, `g_alpha_regulates_effector`) as one activity SUM | amount x factors x activity | w and e; each `targets` edge's sign and magnitude. `cofactor_of` counts as required: "an enzyme without its cofactor does not turn over" (`brenda_enzyme_regulation.py:43-44`; N1). A SITE over an OmniPath ligand edge and a `targets` edge at a receptor protein is possible: the ligand edge lands there (BPG:25-29), and so does the `targets` edge (DEN:6-7) (N2). BRENDA's metabolite regulators land on the enzyme's protein while substrates enter the reaction, so they cannot share a SITE (N2) | yes | yes for the operator. A same-site mark per pair fails (ii) | amount x activity; obligatory cofactors; same site; whether protein-protein `binds` edges saturate. Every `binds` pair becomes a positive two-cycle whose gain grows with both amounts (R4) |
| 6 | cyclase `protein` <- `g_beta_gamma_conditionally_stimulates_effector` (a relation on held branch `d15faa79`, not on main) | ROUTES over the activity: basal pi_b (1 + other) plus stimulated pi_s (1 + m_Gs)(1 + m_bg) | pi_s via option C's existing per-relation gain: "a relation type of their own whose existing per-channel relation gain learns the weight from the data" (OD 9.97) | yes | yes | pi_s. 9.97's four sources gave none |
| 7 | `protein_entity` of Reactome class Complex <- `member_of` | ALL-OF (min or product) over members. Each curated alternative pair counts as one OR member (CM:122-123, 133-134; FD2) | The class is parsed from the source but is not on the node ("nothing in the graph tells them apart", NI:25), so it needs a build change; it is per node. The pairs are held per pair in `docs/curated_alternative_members.csv` | yes | yes | min or product; whether every alternative is a disjunction in every entity of its primary; for an entity that is also a reaction species (RI:563-571, 591-596), whether its level is availability, a balance, or both (FD3); where a complex target's seed goes (N5; MDT:29) |
| 7b | set entities (DefinedSet, CandidateSet, OpenSet) <- `member_of` | SUM as decided, or a maximum | "an any-member one a maximum" (SS:369), against "For a set that is close to right" for the sum (MCS:7) | yes | yes | maximum or sum. A maximum has no first-order response to one member's loss (X9) |
| 8 | `RCPT_<gene>` (node type `protein_entity`, chosen by id prefix: NTR:65, FD7) <- `member_of` (expression), `activates` (endogenous ligand) | FACTOR x FACTOR ("occupancy x expression", NTR:9-10) | The expression factor must read the protein's amount group only. Otherwise the ligand is read twice wherever the protein's activity group also holds its OmniPath edge (X7a: -0.750 for a ligand change of -0.5, against -0.500 read once). As built, no competitor can sit here: a blocker lands on the receptor protein and reaches `RCPT_` only through `member_of` (FD1) | yes | yes | none beyond row 5 |
| 9 | `gene` <- `regulates_transcription_of` | SUM (fallback); the seed by row 13 | as decided | yes | yes | combinatorial logic of several regulators (not in the graph) |
| 10 | metabolite-kind pool <- `product_of`, `coproduct_of`, `depletes_substrate`, `changes_ion_pool`, `changes_redox_pool`, `produces_oxidant` | With a first-order sink outside the graph of resting share lambda > 0, the decided SUM with weights 1/lambda and (1 - lambda)/lambda is the exact balance (Q25: 3.2e-15). With lambda = 0 the node is a balance (one reading of "integrator"). No saturating map on the flux edges into the pool | lambda per node; shares from the weights (O4). A map on the production edge alone breaks the balance: consumer flux +0.2308 against production +0.6 (Q33). Left out until settled: currency nodes; the shared extracellular pool, whose class copies cannot each balance (I7); ion pools whose pump response is already in S_i (MP:265-266; I2); entity pools (FD3) | yes | yes (lambda per node) | lambda; which sinks never saturate |
| 11 | `VM_c` <- `driving_force` | The parallel-conductance law: V - V0 = [sum_k W_k x_k + sum m_pool + sum_k s_k x_k m_ion(k)/S_ion(k)] / (1 + sum_k s_k x_k), with s_k = W_k/(E_k - V0) | W is held (MP:232-233). Not held as needed: a conductance per pore. As built, "every single-ion pore of one ion carries the same weight" (MP:494-495), its ion's whole conductance, so blocking two K+ pores gives a denominator of -0.273 (Z2c, Q28). The pool edges need the Nernst log map (FM7). Also needed: which factors of a pore reaction the law reads (FD5) | yes | the per-pore split is a per-edge value unless an equal split is ruled (a convention) | per-pore conductances; which pore factors; the Nernst map |
| 12 | entry node `drug` made a state (prior O12; today it "holds its own input at every step", LRE:102-103) <- `sequesters`, `clears` | `sequesters`: SITE, free fraction 1/(1 + sum_c s_c x_c). `clears`: a balance against dosing | s_c is the registered weight, "(1 - fu) times the carrier's share of the binding" (PR:3300-3301), exactly (Z1, Q23: 7.1e-15). An unsourced share may be learned per [compound] under 37j, which is already registered | yes | yes | total-held or dosing reading, per medication |
| 13 | every amount or activity node with a seed | Seed as a FACTOR (1 + u). A positive seed on a metabolite enters as a production flux. A negative seed on a metabolite has no rule yet (N9) | u as now ("−1 for a loss", SS:56). Needs item 29's absolute occupancy (Z9) and 9.110's fractional reading. The entry gain must sit as an exponent (P7) | yes | yes | N9; seeding of complex targets (row 7) |
| 14 | two `targets` edges from two entry nodes into one node (combined perturbations) | two FACTORs (independent sites: 0.98) or one SITE (one site: 0.929). As built they are summed: "the node then carries the sum of their signed magnitudes" (`experiments/build_combined_perturbations.py:99-100`), giving 1.70 | a same-site mark per pair | yes | the mark fails (ii) strictly; the FACTOR fallback meets both readings | which pairs share a site |
| 15 | the pH gate of 37f (6) | A FACTOR w(pH)/w(pH0) on the gated node's activity, not a multiplier of its deviation (as built: `state = state * self.compartment_ph_weight(settled)`, LRE:1769) | as decided, per compartment | yes | yes | whether any reaction's own protons move its compartment's pH enough to close a loop through the gate (in a loop it gives two fixed points or none above the floor, X13b) |

Not in the table, and open:
- receptor adaptation, inventory case 4, "a product of states" (SS:370; 9.118 open; N3);
- what an absent node contributes to a product (N10);
- a ratio of two states, for example whether `redox_capacity` reads a level or a reduced-to-oxidised ratio (P5).

### 1.2 Rules every row needs (each meets both readings: a form per relation or node kind, not a quantity)

- **A floor per group.** A SUM group with a negative weight can fall below zero. With w = -1, e = 0.8 and a source of +4, the group is -0.778 (X1, Y22):
  - one such group: -1.778, which the node floor clips to -1;
  - two such groups: -0.395, a partial loss that the node floor does not see;
  - three: clipped again.
  - max(0, A_g) on each group gives -1 in every case. This is 37f (2)'s "activity not being able to fall below zero" (PR:3134), applied to each factor that is an activity.
- **Where a relation's gain sits.** At a complete loss with a shared gain of 1.5 (e 0.5), the factor is:
  - -0.5 with the gain as a multiplier;
  - -2.0 with the gain inside the map;
  - 0 with the gain as an exponent.

  Only the exponent keeps the floor (X1 (b), Y23). The entry gain behaves the same way: at occupancy 0.9 with an entry gain of 1.3, a multiplier gives a factor of -0.17.
- **Hill factors** (37e: "A ligand-gated population's Hill coefficient is sourced and not assumed to be 1", PR:3094-3095).
  - A Hill factor's log-slope reaches n: 2 at n = 2 and 3 at n = 3 (X2, Y24).
  - Its slope at rest, n(1 - theta), can exceed 1, which no Michaelis-Menten edge reaches (largest error 0.551).
  - One n per node cannot serve two regulators of different cooperativity (errors 0.415 and 2.546).
- **The SUM fallback and the modelling rule.** CLAUDE.md requires "a stated justification" for a less physiological choice. For the SUM fallback the justification is that the graph does not record the operator. The sum is exact to first order where the true law is a product or a site over the same edges. It is **not** exact to first order where the true law is a minimum, a maximum or a balance at lambda = 0 (FM1, N4). The justification must name which true laws it covers, and be recorded row by row.

### 1.3 Per-edge quantities: what each reading allows

| What | Grain | (i) | (ii) |
| --- | --- | --- | --- |
| The table: node kind x relation type (and sign) -> operator | per node kind and relation type | meets | meets |
| One category per node: Complex or set (row 7), lambda (row 10), rho (row 3), pi_s (row 6), a gating map per pore (row 4) | per node | meets | meets |
| The gene rule's partition of a reaction's catalysts | per node, held (BPG:14-15) | meets | meets |
| Curated alternative pairs | per pair, held (CM:137) | meets | meets |
| e at FACTOR, SITE and `VM_c` edges | follows from W (FM8) | meets | meets **once physiological weights are held**. With the held weights of 1, each factor's slope is its relation's fallback e (I5) |
| Physiological weights (flux shares x elasticities, SS:345) | per edge | meets if sourced | **fails** unless O4 is ruled on its own |
| A same-site mark per pair (rows 5 and 14), and both in-edges at one node | per pair | meets if sourced | **fails** strictly. The action type is held upstream (MDT) but not on the edge (DEN:94) |
| A conductance per pore (row 11) | per edge | meets if sourced | **fails**, unless an equal split is ruled |
| Reactome stoichiometric counts (row 2 exponent) | per edge | meets (from the source) | **fails** |
| A Hill coefficient per regulator where cooperativity differs; inhibition steeper than -1; substrate inhibition | per edge | meets if sourced | **fails** |
| Route membership beyond relation types; isoform-specific constants | per edge | meets if sourced | **fails** |
| K and S0 per edge (9.81 note (3)) at SUM edges with w != 1 | per edge | meets if sourced | **fails** |

No row needs a learned parameter per edge. None of the passes proposed learning a Hill coefficient, a site mark or a constant edge by edge.

## 2. What it closes, with the worked examples, and what stays open

### 2.1 The examples

All values are test values; each was recomputed in `synthesis_checks.py`.

| Example | Exact | Decided node | Per-edge saturation alone | The rule | Condition |
| --- | --- | --- | --- | --- | --- |
| S1: enzyme +50% with substrate -50%, and the mirror (substrate edge linear) | -0.25, -0.25 | 0, 0 | 0, 0 | -0.25, -0.25 (rows 1, 2) | none at reaction nodes. With a saturable substrate (e 0.5): exact 0.000 and -0.400; sum of edge maps +0.167 and -0.300; the rule is exact (Y1) |
| S2: complete loss of the enzyme inside its reaction-substrate loop, e = d = 0.9 | -1 at the reaction | -0.5525 (-0.9174 and -0.7874 at (0.3, 0.3) and (0.9, 0.3)) | -0.5647 (-0.9300, -0.7913) | -1.0000 (rows 1, 13) | Needs the bottleneck placed so that it keeps a factor of 0. With b = 0.4 the reaction reads -0.400 (b on the deviation or on the activity), -0.336 (b on every message) or -0.275 (b on the seed only) (X3, Y15). The substrate pool then rises (+2.33 at lambda 0.3, Z8), and at lambda = 0 it has no steady state |
| S3: channel 0 fully blocked and channel 1 half blocked (conductances 1, 0.3, 0.1) | 60.57 mV | 10.82 (linearised) | 65.54 (sum of exact single-channel maps) | 60.57 (row 11) | needs a conductance per pore and the Nernst log map on the pool edges. With the linearised pool message the error reaches 4.55 mV at a +100% ion change; with a Michaelis-Menten message, 5.34 mV (Q22) |
| Shunt: an input channel doubled while a channel at the resting potential's side rises +100% or +300% (Y7) | +6.000, 0.000 mV | +9.600, 0.000 | +6.286, +1.286 | exact (row 11) | as S3 |
| S18: two compounds at occupancies 0.9 and 0.8 | 0.929 (one site) or 0.98 (independent sites) | 1.70 (built) | - | 0.929 where marked; 0.98 fallback (row 14) | the same-site mark |
| S19/N5: blocker at occupancy 0.9 against an endogenous agonist at resting occupancy 0.5 | -0.818 | -0.900 | - | -0.818 only where the blocker and the ligand edge enter one node with a same-site mark | **Not at `RCPT_`** (FD1). Possible at the receptor protein where an OmniPath ligand edge exists (N2). It changes the first-order slope by a factor of (1 - theta0) (Y6), so the near-rest result S0 changes too |
| Case 9: Gs group -1 with G beta gamma +0.8 | "no effect alone": -1.000 | option C's plain edges -0.200 | - | -1.000 (row 6) | the relation is on held branch `d15faa79` |
| Plasma binding: fu 0.1, carrier halved, total held | +0.818 | +0.450 (registered weight as a linear edge) | - | +0.818 (row 12) | the entry node made a state (O12) |
| Complex with a curated alternative (A 0.5, B 0.4, B' 0.1), B' lost | -0.200 if the pair is a disjunction | -0.100 | - | -0.200 (row 7 with the OR group). ALL-OF without it gives -1.000 | FD2 |
| Combined test "cancelling": activator +1 and gene loss -1 at one node | - | 0.000 (summed; asserted by `tests/test_combined_perturbations.py:102-113`) | - | -1.000 (factors) | the test changes with row 13 (X12) |

### 2.2 Inventory cases

- **Closed by the rule:**
  - case 9 (row 6);
  - case 3, complexes (row 7, with the OR groups and the class mark);
  - case 2's "does nothing without its orthosteric ligand" in form at `RCPT_` (a ligand at -1 gives -1 whatever the expression);
  - case 7's asymmetry along factor chains and at seeds (a loss saturates at -1, a gain does not);
  - case 10 at the target (an allele's amount x a [compound]'s factor).
- **B1** is closed by the per-edge acceptance alone.
- **B3** is closed at typed balance pools if the integrator reading is (b), short of the gain range (O3).
- **B4's pH part** is closed by row 15.

### 2.3 What stays open

- A2: a dependence whose sign changes with the state. Every form is monotone in each input, and substrate inhibition would need a constant per edge.
- A3: reversal, which the floor forbids.
- A4, A5 (the equal-weight pool mean), A6, A7's occupancy split before the loop, A8's remainder (pump current, cross-ion shift, volume, calcium), A9 to A13, and C1 to C7.
- Case 4: receptor adaptation.
- Competitive inhibition by BRENDA's metabolite regulators: no node holds both the inhibitor and the substrate.
- Competition at `RCPT_` nodes.
- S2's substrate pool at lambda = 0, which has no steady state.
- B5 becomes more urgent. As a factor, 37k's share "renormalised to 1 per [compound]" (PR:3367) makes every single-target blocker a complete loss at any occupancy: -1.00 at occupancy 0.09 (Z9).
- B6 becomes a prerequisite: rows 1, 3 and 10 read shares from the weights.

## 3. Numerics

### 3.1 Uniqueness

The registration already gave it up: "from the saturation commit on the solver does not assume uniqueness" (PR:4129-4130). The state read is the branch from rest, which "replaces 37f's noisy-OR over every stable state found" (PR:4045-4046).

**M10's example.** Node 1 requires nodes 2 and 3, each of which requires node 1 (e = 0.5).
- Rest is stable: eigenvalues ±0.7071 and 0.
- Collapse to -1 is stable: eigenvalues 0.
- A third, unstable state lies at -0.8889 (Q10, Y10).

**Collapse is not specific to products (FM3).** The like-for-like decided sum (unit weights, the same Jacobian at rest) with the floor as a clip also collapses, from a start of -0.7, where the product returns to rest. With an asymptotic floor it does not collapse. What products add is a collapse that holds without a clip.

**It is reached on the branch from rest** (X5, X5c):
- a ramp to -0.6 jumps to collapse at level 0.6, with the fold flagged;
- a gene loss of -0.40 solved from rest lands in collapse with no flag, since a gene has one level.

A single cycle of factors has exactly one stable state (math 3.3; Q11: no contradiction over 400 cycles).

### 3.2 Contraction

None.
- In log coordinates a Michaelis-Menten factor's slope is e/(1 + (1 - e) x), in (0, 1] (Q1, Y9). So 9.81 note (2)'s falling-branch slope 1/e (14.925 at e = 0.067) becomes 1.
- But a node of k factors has a log-row sum up to k (1.98 for two factors near loss), and a Hill factor reaches n. So review (ii)'s "uniqueness is no longer guaranteed" (OD 9.81) stands (FM2).
- A weighted max-norm certificate can still prove one fixed point on a region: rho = 0.559 on the box reached after two rounds (Q21; corrected from 0.63).

### 3.3 Existence, and levels with no steady state

A sufficient condition for existence (math 3.6): every cycle passes a node whose messages are bounded. A box then maps into itself, and Brouwer's theorem applies.

Failures:
- **Prior B7.** A loop of unbounded nodes with slope above 1.
- **A pool at lambda = 0 past its consumers' capacity**, sum_c pi_c (1 + y_E_c)/(1 - e_c). A lost sole consumer leaves no steady state (M9).
- **A loop whose gain a rising factor lifts (FM4).** Gain 0.8 at rest through a catalyst factor (e = 1):
  - 0.873 and 0.960 at activator +0.2 and +0.5 (states 0.714 and 5.000, against the sum's 0.455 and 1.000);
  - 1.067 at +1.0, with no fixed point (the round passes 1e8 at round 261); the decided sum settles at 1.667 (Q13, Y11).
- **`binds` pairs under amount x activity (R4).** At gain 0.9 and e = 1, the loop gain is 0.980 with both amounts at +0.10 and 1.016 at +0.12 (no fixed point). With e = 0.5 both settle.
- **Oscillation.** A rising factor pushes a negative ring past the threshold when the factor's edge is linear (loop slope -8.009, real part +0.0004), but not with a Michaelis-Menten factor up to an activator of 2 (X4, X4b).
- **The pH gate as a factor in a loop:** two fixed points, or none above the floor (X13b).

**A rule is owed.**
- Item 40 (4) reads a level that does not settle "at the centre of the oscillation" (PR:4033-4034), which a level growing without bound lacks.
- The prototype refuses: "a level that neither settles nor shows a cycle within the caps (UNRESOLVED) has no reading, so read_symptom_peaks refuses a ramp that holds one" (ER:80-81). The whole perturbation is then dropped (X5 (a)).

### 3.4 Solver (item 42; RF)

- **A per-entry message path.** Today the rows are summed into each target with `index_add(0, self.row_target_index, row_messages)` (LRE:1722), which mixes the groups. The build needs a path that gathers each source, applies w f_e, reduces per (target, group) by the group's form, and combines the groups. Its cost is linear in the edges. Per-edge saturation needs the same path anyway (9.81 note (4)).
- **Float64 products** with leave-one-out gradients. Never exp(sum log), which gives nan at a complete loss (M12, Q14).
- **A domain test.** A Michaelis-Menten edge map has a pole at -1/(1 - e), below -1. RF's `anderson_by_column` converged to -12.112486 with memory 0, 3, 5 and 10 and reported every column settled; the root in the domain is -0.887514 (X6b, Y14). The solve needs a domain test on what it returns, or the floor inside the round (O10).
- **Balance nodes.** The log update reaches the root where the sum form fails. But its slope tends to 1 as the consumers saturate (36,833 rounds at 0.999 of capacity, Q9), and it sets the node's rate (3.5).
- **The undamped round** refuses rests that the flow calls stable, more often under products (growth rates 1.89853 and 1.04231; X4b, X13b).

### 3.5 Stability test (item 40 (4); not built, RF:38-43)

It reads the continuous-time condition.
- Product rows follow the product rule and site rows the quotient rule.
- An ALL-OF minimum has no Jacobian at a tie, and rest is a tie (FM1).
- **A balance node in log coordinates is not neutral (FM5).** Its row of J - I is the sum form's row times delta = lambda (1 + y_M)/(1 + y_p): ratio 0.33333 against 0.33333 predicted (Q26, Y12). So the node gets a rate of its own, and the verdict flips in both directions:
  - Q26b: sum -0.032 against log +0.043; sum +0.033 against log -0.062;
  - Y12b, a reduced pool-consumer pair: at lambda 0.2, sum -0.35 and log +0.05;
  - uniform damping never flips (Q32).
- So the balance node's rate is a modelling choice under prior C1 (rates unsourced), and needs the justification CLAUDE.md asks for.

### 3.6 Gradients

- A complete loss zeros the other factors' gradients at that node, for that perturbation: (0.52, 0, 0) for factors (0, 1.3, 0.4). This is the rate law's statement, not a clamp's.
- A minimum passes the gradient to one member only.
- A soft minimum (tau 0.05) spreads it, (0.45, 0.55, 0), but falls below the true minimum by up to tau log k = 0.055 (Z12). That is a numerical choice. The owner's registered reasons for soft forms may extend to it: "so that a chain of saturated steps keeps a nonzero gradient" (PR:3132-3133) and "vanishing better than dead gradients" (PR:3171-3172) (P8).
- The adjoint needs J at the fixed point. J is finite for products and sites with admissible constants, but not at minimum ties or a site denominator at 0.

### 3.7 Integrators

- The additive S15 device is exact at gain 1. At gain g, x/u = (1 - g)/(2 - g), which is 0.0196 at 0.98.
- A Michaelis-Menten map on the sensor edge keeps x = 0.
- Maps on the integrator's own path edges give x = 0.0553. math's 0.0623 was saturation of the node's whole sum (Q17, Y13).
- A multiplicative (log) integrator is exact for u > -1 but has no fixed point at u = -1. A complete loss of a multiplicative input cannot be adapted away.
- Exactness needs gains that reach 1 (O3). As built, gains are `maximum_gain` times sigmoid or tanh (LRE:1302-1307).
- The repository's words give three referents for "integrator node" (I1, section 5).

### 3.8 Floor and headroom

**Floor.**
- A product of non-negative factors with w <= 1 keeps y >= -1 (Q15: minimum -1.0000 over 100,000 states). With w = 1.5, two factors at -1 give -0.75.
- The floor binds only in SUM groups with negative weights and on reversible net flux (A3). Hence the floor per group (1.2).

**Headroom.**
- One Michaelis-Menten edge with e = H/(1 + H) has edge ceiling H (Y19).
- This bounds the node only under three conditions (FD9):
  - no other input rises: with H = 1 and a linear input at +0.5 the node reaches 1.5 as a SUM and 2.0 as a product;
  - the gain sits inside the map;
  - the form is Michaelis-Menten: a Hill edge with n = 2 has slope 1.0, against 0.5.
- A product node's ceiling is the product of its factors' ceilings. The split cannot be identified: (0.5, 0.75) and (0.6, 0.6875) both give 7.00. "The others stay linear" leaves the node unbounded (7,999,951 at inputs of 1e6).

## 4. Registration

### 4.1 Amended (registered text changes)

- **37f (1):** "(1) saturation inside the fixed-point loop, soft (Michaelis-Menten or Hill), so that a chain of saturated steps keeps a nonzero gradient" (PR:3132-3133). It names saturation and no other operator, so the operators amend it. Per-edge placement stays within it (section 5).
- **Item 42 (1):** "h = P(sum_r gain_r S_r h + u), P being the extracellular pool's mean and the presence mask" (PR:4123-4124). It must be read one way for both changes (FD14).
  - Either the formula is the round "In this build only" (PR:4125), and the operators amend only 37f (1).
  - Or it is the decided round, and per-edge saturation changes it as well.
  - Either way, the seed as a factor replaces "+ u", and that is item 42's.
- **`membrane_potential_build`** (RR:79-82, "the linearised parallel-conductance (Millman) equation", RR:81): `Amends: membrane_potential_build` if row 11 is adopted.
- **`tested_models`** (RR:28, "only the linear-response encoder has a closed-form steady state"): the amendment is owed by 37f in any case, and should name the operators if they are adopted.

### 4.2 Reopened (a ruled row no longer describes the design)

- **9.97 Q2:** "the linearisation of the conjunction at rest", later option C (OD 9.97). Row 6 makes it the product itself.
- **9.112:** "no edge into a scalar `VM_c` represents it" (OD 9.112). Row 11 represents the shunt as a node law. Exploration item 10 was opened for "potentially non-architectural options" (EQ:735-736).
- **9.81's constraint:** "a statistic taken across the messages into a node must be odd" (OD 9.81). It is contradicted by every product, site and minimum. Its stated reason, "The sign bias needs a set of messages in which an untouched neighbour contributes exactly zero" (LRE:180-181), does not arise: an untouched input contributes the factor 1, or 0 to both parts of a site. The owner rules.

### 4.3 Stands, with what changes

- **37f (2) floor:** stands. It binds only in SUM groups with negative weights and on reversible flux. A floor per group, and how the floor is enforced (O10), are the owner's.
- **37f (3)** "a sourced upward headroom per node": its role changes, though none of its words do (FD13; 3.8).
- **37f (4)** "none where no ceiling exists ... so the nine populations sourced as unbounded get no ceiling" (PR:3135-3138): it attaches to edges. Acceptance 2 narrows its default (FD12).
- **37f (6)** "the bottleneck and the pH ceiling inside the loop" (PR:3139-3140): the bottleneck's place decides whether the factor closures hold (I4). Row 15 sets the gate's form.
- **37f "What this leaves owed"**, "Decision 9.81's four counts, a count of positive-feedback cycles ..." (PR:3153-3155):
  - count 2 changes grain: the ceiling fires per edge (`experiments/measure_saturation_counts.py:20-25`; FD15);
  - the cycle count must include `binds` pairs, cycles through amount x activity nodes, and loops whose gain a rising factor lifts (R4, FM4).
- **Item 40 (4):** a rule is owed for a level with no steady state, and the balance node's rate decides its verdict (3.5).
- **Item 40 (6):** "37f (1) to (6) stand" (PR:4054-4055) restates 37f, so any note to 37f bears on it (FD17).
- **Item 42 (2):** per-seed columns end with `forward_cone`, which already "leave[s] in the commit that puts saturation inside the loop" (PR:3160-3162).
- **Items 29 and 37k:** the factor form needs "occupancy is the magnitude" (PR:2546), against "the sourced-ratio version renormalised to 1 per [compound]" (PR:3367) (prior O6).
- **37i:** "The state dependence of the binding is a stated limit of a steady-state response" (PR:3278). It is lifted in part where a SITE holds a compound and a ligand at one node.
- **37j:** its weight is exactly the SITE share (Z1).
- **9.110 (open):** "the input weight fixed at 1" (OD 9.110) is a precondition of every factor row.
- **9.75:** the store multiplier, "off until registered" (OD 9.75), would double-count with row 2 (N6).
- **9.118 (open):** case 4 has no row, and 9.118 holds the third referent of "integrator".

### 4.4 Code, tests and comments that would go stale

- **Comments:**
  - LRE:30-31 ("the fixed point is unique");
  - LRE:583-590 ("The contraction survives");
  - LRE:1667-1668;
  - LRE:1754 ("the sum of its seeds' columns");
  - LRE:405-406 ("which a linear propagation cannot carry");
  - RF:13 and RF:20;
  - RF:38-43;
  - NTR:9-10 ("the linearisation of occupancy x expression around baseline is the sum of the two");
  - MP:14-15;
  - `experiments/build_combined_perturbations.py:99-100`;
  - MCS:5-8 ("both encoders aggregate a node's incoming edges additively").
- **Tests:**
  - `tests/test_combined_perturbations.py:102-113` asserts summed seeds;
  - `tests/test_linear_response_root_finder.py:320`.
- **The study sheet:**
  - SS:363 ("the in-loop aggregators stay safe only because each statistic is odd");
  - SS:369's "a live difference between the two registered encoders", which ends if row 7's minimum enters the tested model.

### 4.5 Related decisions, each decided on its own

CLAUDE.md requires that related decisions "each be evaluated on an individual basis", and "the relation is recorded so the two can be read together".

1. The frame: amend 37f (1) and item 42 (1).
2. Row 1: catalysts, min or product for 'and'.
3. Row 2: independent factors or one site; the exponent.
4. Row 3: the reversible law, with the floor on reversible nodes (A3, item 27).
5. Row 4: the regulation group and the gating map.
6. Row 5: amount x activity, `cofactor_of`, `binds` pairs.
7. Row 6: reopens 9.97 Q2; relates to 9.81's option A.
8. Rows 7 and 7b: complexes and sets. Relates to 4.2, to 9.81's signed-AND ruling, and to 9.68 (VAMP1's alternative membership, "Related to 9.81, and decided apart from it", OD 9.68).
9. Rows 5, 8 and 14: sites and their per-pair mark (items 29, 37i).
10. Row 10: balance pools, and the rule for a pool with no steady state (item 40 (4), acceptance 2).
11. Row 11: `VM_c` (9.112, `membrane_potential_build`, exploration item 10).
12. Row 12: the entry node as a state (O12, 37j, 37k).
13. Row 13: the seed as a factor (item 42 (1), 9.110, O6).
14. Row 15: the pH gate as a factor (37f (6)).
15. 9.81's oddness sentence.
16. The bottleneck's place (O5).
17. The floor's enforcement and the floor per group (O10).
18. O3, gains reaching one.
19. 9.75's store multiplier.
20. Case 4, receptor adaptation (9.118).

## 5. Draft decision record of the two acceptances (corrected; not applied)

**Within the text.**
- Both acceptances fall within 37f as open choices now ruled:
  - (1) does not say where the map acts;
  - (1) does not ask for saturation at every node.
- Acceptance 2 does narrow (4)'s default (FD12).
- No `Amends:` trailer: RR has no key for 37f, and items 40 and 42 were committed without one (`d2e746db`, `8e3c6b27`).
- It becomes an amendment only if constants are sourced per edge. 37f's placeholder is per node: "the headroom of each node `[P 13]`" (PR:3121).

**Where.**
- A new row, 9.167. Row 9.81 is 18,650 characters against `LINE_LENGTH_CEILING = 19_000` (`tests/test_decision_log_integrity.py:28`).
- The highest id on every local ref is 9.166. The committing session runs CLAUDE.md's command (which fetches) again, just before committing.

**The row.** Checked here with the test's regular expressions: 4,261 characters, 14 emphasis markers (paired), 3 cells, id 9.167. Every quotation was found in OD or PR, and the row does not use the word the owner asked not to be used.

```
| 9.167 | **Saturation acts on the edge, and the nodes that integrate take none: two choices that 37f's saturation left open (the owner, 9 December 2026).** This row continues 9.81, whose row is close to the line-length ceiling of `tests/test_decision_log_integrity.py`. The owner, on the open choices of the session's settle-point analysis of 8 December 2026: "Per edge saturation and no saturation at integrator nodes makes sense. Those are accepted." Recorded on Opus as a reading of the repository, not research. **(1) Saturation on the edge.** Amendment item 37f (1) registers "saturation inside the fixed-point loop, soft (Michaelis-Menten or Hill)" without saying where it acts. The ruling places it on the edge, as 9.81's note of 6 November 2026 reasoned ("Saturation belongs to the edge, not the node"), so that 9.81 option (a)'s "at the nodes whose mechanism saturates" reads "on the edges whose binding step saturates". Not ruled with it: the map's form, which stays as 37f (1) registers it (for a Michaelis-Menten edge, note (2)'s f(x) = e x / (1 + (1 - e) x)); and which relations' edges saturate, since note (3)'s list is the session's reasoning of 6 November (linear: `encodes`, `regulates_transcription_of`, `member_of`, `product_of`, `driving_force`; `targets` and `binds` already saturated through occupancy at the input), and its line that unannotated edges keep a shared linear gain is superseded by 37f (4). **The session's readings, which the owner has not yet confirmed:** 37f (3)'s sourced headroom per node no longer bends the node's sum, so either it constrains the constants of the node's saturable in-edges (exactly, e = H / (1 + H), only for a node whose one rising input is a Michaelis-Menten edge with the gain inside the map) or it is kept as a ceiling on the node beside the edge maps; 37f (4)'s learned fallback per relation type attaches to edges, an edge having one relation type; and 9.81's owed count 2 (the pairs at which each operator fires) then counts the ceiling on edges, not on nodes (`experiments/measure_saturation_counts.py`). **Open for the owner within (1):** whether an edge's constant may be sourced per edge (note (3)'s K and S0) or comes only from a node's headroom and the fallback. The owner's "It can't be a separate param per edge though obviously" was said of the non-sum aggregators; the session reads it as bearing on this too, a sourced constant being a per-edge quantity though not a learned parameter. **(2) No saturation at integrator nodes.** The graph has no node kind called an integrator, and the repository's words fit three kinds of node: a node on a loop of gain one (the analysis's two-node device); a pool whose every sink is in the graph (typed candidates: metabolite-kind nodes with a consumption in-edge, currency nodes excluded; which of them have no sink outside the graph needs a Fable pass); and 9.118's "slow adaptive state per receptor node driven by its integrated occupancy". Which the owner meant is asked. For a pool, no saturating map sits on the flux edges into it, while its edges into its consumers keep theirs. 37f (1) does not ask for saturation at every node, so this is within it, but it narrows 37f (4), whose "none where no ceiling exists" is for nodes whose measurements show none: a node with nothing sourced would otherwise take the learned fallback. The floor at -1 still applies at these nodes. **Not read in either way:** exact adaptation also needs the loop's gains to reach one; the owner's words name the integrator half and not that gain range, which the analysis's summary joined to it, and whether the acceptance covers it is asked. **Related, each decided apart:** 9.81, whose option (a) this places; 37f and item 40 (6), which restates 37f (1) to (6), read without changing a registered sentence; and the owner's question in the same exchange, "So what about letting those errant aggregators be non-sum-based (multiply, divide, etc)?", which is not ruled. Neither ruling is built. | ruled 9 December 2026 (the owner), not built: (1) saturation on the edge; (2) none at integrator nodes. Open for the owner: (1)'s source of an edge's constant and what a node's headroom does; (2)'s meaning of an integrator node, and whether it covers the gain range |
```

**Pointer in 9.81**, by uniquely anchored replacement. The anchor `moves the withdrawal to the commit that puts saturation inside the loop. |` occurs once. It becomes:

```
moves the withdrawal to the commit that puts saturation inside the loop. **Added 9 December 2026:** saturation on the edge and none at integrator nodes, ruled by the owner; recorded as 9.167. |
```

This adds 119 characters, taking 9.81 to 18,769. The form "**Added <date>:**" is the log's majority form: 10 uses against 4 (FD28).

**An optional dated note in 37f**, only if the owner wants it. If added, it is part of the record (FD12). It changes 37f's fingerprint, so 10 diagrams and 19 passages of the study sheet are flagged (FD18).

```
(Added 9 December 2026, decision 9.167: the owner ruled that saturation acts on the edge, on the edges whose binding step saturates, and that the nodes that integrate take none; no registered sentence changes.)
```

**What changed from the first draft** (`draft_row_9_167.txt`):
- The Michaelis-Menten form is no longer fixed (FD22).
- "37f (2) to (4) stand as written" became the session's readings, with the node-ceiling alternative (FD13).
- (4)'s narrowing is stated (FD12).
- Count 2 is named (FD15).
- `targets` and `binds` are named, and note (3)'s superseded line is marked (FD16).
- Item 40 (6) is added (FD17).
- "The owner did not accept" O3 became "asked" (FD23).
- The headline no longer says "two of 9.81's choices" (FD24).
- Readings are marked as readings, and the owner's question is quoted (FD25).
- The keys of an analysis that is not in the repository are dropped. If the owner wants it cited by path, it is committed as a record first (FD26).
- The typed integrator definition became three referents (FD27, I1).

**The recording commit must also:**
1. Show the owner the wording first (CLAUDE.md, Pushing).
2. Use two commits: the log first, then the regenerated pages after deepening a shallow clone.
3. Handle the study sheet. 10 diagrams and 17 passages declare 9.81, so the pointer flags them (`configs/study_sheet_diagrams.json`, counted here). The diagram "The encoder, as decided" (`20cf5467-e80b`) must show saturation on the edges and none at integrator nodes, and 9.167 goes into its registry entry. Each entry is re-stamped and `docs/study_sheet.md` is exported in the same turn.
4. Correct `experiments/measure_saturation_counts.py:20-25`, or name it as stale in the commit message.
5. Pass the full suite before the push.

## 6. Questions only the owner can answer

1. Does "It can't be a separate param per edge" mean no learned parameter per edge (reading (i)), or no per-edge quantity of any kind, sourced values included (reading (ii))? Under (ii) it excludes physiological edge weights, a same-site mark per pair, a conductance per pore and per-edge saturation constants, and per-edge saturation then uses one constant per relation type.
2. Should item 42 (1)'s round and amendment item 37f (1) be amended to allow non-sum node operators, chosen from a fixed table by node kind and relation type and not learned? If yes, each row of the table is its own decision, taken after its Fable question.
3. Which nodes did "no saturation at integrator nodes" mean: a node on a loop of gain one, a metabolite pool whose every sink is in the graph, or the slow adaptive state per receptor node that decision 9.118 describes?
4. Does that acceptance also let the learned gains reach one, which exact adaptation needs? The analysis's summary joined the two; the words accepted name only the first.
5. With saturation on the edge, does 37f (3)'s sourced headroom per node become a constraint on the node's saturable in-edges (the node's own maximum then no longer enforced), or stay a ceiling on the node beside the edge maps?
6. May an edge's saturation constant be sourced per edge (decision 9.81 note (3)'s K and S0), or only derived from a node's headroom and the per-relation-type fallback?
7. Should the record of the two acceptances also add a dated note in amendment item 37f? That flags 10 diagrams and 19 study-sheet passages.
8. Does decision 9.81's "a statistic taken across the messages into a node must be odd" bind products, shared denominators and minima? None of these is odd, but none has the sign bias that the sentence gives as its reason.
9. Where does the limiting-step bottleneck sit inside the loop (open choice O5)? Every placement tested turns a complete loss at a reaction from -1 into -0.40, -0.34 or -0.27.
10. How is the floor at -1 enforced (asymptote, exact edge value or clip), and does it also apply to each group of a product? Without a group floor, two negative groups read as a partial loss (-0.395).
11. Should the floor at -1 stay on reversible reaction nodes, given item 27's "I don't want to accept a perturbation not being able to reverse the reaction" (LRE:127-128)?
12. What is a perturbation's prediction when a level has no steady state, as for a pool past its consumers' capacity or a loop whose gain rises past one? Item 40 (4) reads only oscillations, and the ramp prototype refuses the whole perturbation.
13. In what order are three prerequisites settled: 9.110's fractional reading with the input weight fixed at 1, physiological edge weights (O4), and item 29's absolute occupancy over 37k's renormalised share (O6)?
14. Should `VM_c` take the parallel-conductance law (`Amends: membrane_potential_build`), given that exploration item 10 was opened to find "potentially non-architectural options" for the shunt?
15. Do the registered reasons for soft forms ("so that a chain of saturated steps keeps a nonzero gradient"; "vanishing better than dead gradients") extend to a minimum over complex members, so that a soft minimum is preferred?
16. If decision 9.75's store multiplier and a store's substrate factor would both read store content, which one goes?
17. Should a minimum over complex members enter the tested model, given that the robustness model already uses one and the study sheet calls the difference "a live difference between the two registered encoders"?
18. Should the settle-point analysis of 8 December 2026 be committed as a record so that row 9.167 can cite it by path, or should the row keep to words, as drafted?
19. Under reading (ii), does a column held upstream of the edge (the mechanism table's action type) count as held per edge?

## 7. Needs a Fable pass

1. For an obligate complex, and for a gene rule's 'and': is availability the members' minimum or their product?
2. For an any-member set: maximum or sum?
3. Is every curated alternative member a disjunction inside every entity of its primary? Is a Reactome complex's level its members' availability, a balance of its formation and consumption, or both? For a complex target, does a compound act on one subunit, every subunit or the assembly?
4. Per reaction: do substrates bind independently (a product) or at one site (a shared denominator)? Does kinetic order equal the held stoichiometric coefficient?
5. Per reversible reaction: the one-site law or independent forward and reverse saturation, and the resting reverse-to-forward ratio.
6. Which regulators of a reaction are required and which modulate; which map voltage gating follows at a pore.
7. Is a protein node's state its amount, its activity or their product? Does a given regulator act on amount or on activity? Is every `cofactor_of` edge obligatory? Do protein-protein `binds` edges saturate?
8. Which receptors' endogenous ligands reach the receptor protein, which compound-target pairs compete with them at one site, and which pairs of compounds share a site? Does the held action type settle it?
9. A cyclase's resting share of Gs-stimulated activity.
10. Which pools have a sink outside the graph and which are pure balances, and which sinks never saturate.
11. Each pore's conductance; which factors of a pore reaction are its conductance; whether ion pools' messages to `VM_c` should carry the Nernst log form.
12. Per medication: at steady state, does the total-held reading apply or the constant-dosing one?
13. Is a negative seed on a metabolite pool a consumption flux or a free fraction?
14. Does any gated reaction's own proton output move its compartment's pH enough to close a loop through the gate?
15. Which relations' edges saturate (confirming 9.81 note (3)'s list), and how does a node's measured maximum relate to its inputs' ceilings?
16. Which regulators act cooperatively, with which coefficients, and do two regulators of one node differ? Which inhibitions are steeper than -1 at rest? Which substrates inhibit?
17. Does the graph hold loops in which a node requires two loop members, positive loops through a catalyst factor whose reaction has a rising activator, or `binds` pairs under amount x activity?
18. Receptor adaptation: multiplicative or additive, exact or partial (that is, whether a complete loss can be adapted away).
19. Does `redox_capacity` read a pool's level, or its reduced-to-oxidised ratio?
20. For a Fable pass to read, not read here: metabolic control analysis and biochemical systems theory (power-law and generalised mass-action forms); general rate laws with shared denominators, the reversible one-site law included; combinatorial transcriptional logic; Reactome's semantics for Complex and set entities.

## 8. Dropped after the refutation passes

- **"Every form has the decided sum's slope at rest, so nothing changes to first order"** (math 0, design 0 and 1.1). False for:
  - the minimum: D(1,0) = D(0,1) = 0 but D(1,1) = 1;
  - a maximum;
  - a site that holds a compound at an endogenous ligand's site: slope times (1 - theta0);
  - the balance at lambda = 0: in the test, the decided pool gives a third of the balance (FM1, N4).
- **"Log coordinates answer review (ii)."** The bound is k per node, not 1 (FM2).
- **"Products bring a stable state the sum lacks."** The like-for-like sum with a clipped floor has the same collapse (FM3).
- **The list of existence failures.** It was incomplete: loops whose gain a factor lifts, and `binds` pairs (FM4, R4).
- **"The log update of a balance node is the same fixed point, so it is engineering."** It changes the stability verdict (FM5).
- **Signed ROUTES as the law the repository fixes for reversible reactions.** Corrected: the one-site law is a SITE (FM6).
- **R2 "closed in form" with exact pool routes.** It needs a Nernst log map (FM7).
- **"Closed at `RCPT_` nodes where the site is annotated."** No competitor reaches `RCPT_` (FD1).
- **On the stoichiometric exponent:**
  - math's "the coefficient is on no edge": wrong, it is held on Human-GEM edges (design C1);
  - design's "meets (ii)": true for Human-GEM only (FD4).
- **math's noisy-OR as the current rule.** Replaced by the branch from rest (design C2).
- **"No finite depletion weight gives the balance."** True only at lambda = 0 (design C4).
- **math's reading of BPG:437-438 as "the round has no self-loops".** The skip is in the OmniPath import only, though the conclusion stands. The additive two-node device changes the graph, not the round.
- **Three numbers:**
  - M15's 0.0623 was node saturation; per-edge maps give 0.0553;
  - M19's 0.63 rested on a false bound; the correct value is 0.559;
  - M16's "labels cannot tell sum from product" depends on an unstated head slope: the standard error is 0.506 at beta1 = 3 and 0.253 at beta1 = 10.
- **Z10's (0.875, 0.0) and "the others stay linear".** e = 0 makes a dead edge, and a linear factor leaves the node unbounded. e = H/(1 + H) holds only under three conditions (FD9).
- **"J is finite at every admissible state"** (design 4.5). Not at minimum ties, or at a site denominator of 0.
- **"In the sum the loop keeps its gain whatever y_E does."** True for linear edges only (Q12).
- **design 3.1's different treatment of item 42 (1)** for edge saturation and for the operators (FD14).
- **"Passages: 13".** The count is 17 (FD18).
- **design's open Fable question on BRENDA.** Answered for the graph as built: the inhibition type is not on the edge (N2).
- **design's "store ... not established".** Established by 9.75 (N6).
- **Five citations in design.md a line off:** MCS:8, MCS:19-20, PR:2235-2236, PR:3144-3145 and LRE:35-36 (FD29).
- **The first draft row's points:** FD12, FD13, FD15, FD16, FD17, FD22 to FD27 and I1 (section 5).

## 9. Checks run, and what could not be established

**Re-runs.** All seven of the workflow's scripts were re-run from /tmp with `python -I -B`: `derived_checks`, `math_checks`, `design_checks`, `refute_math_checks`, `refute_math_checks_q26b`, `refute_checks` and `completeness_checks`.
- All exit 0.
- Each output is identical to its saved output, timing lines aside (`synthesis_reruns/`).
- The worktree stayed unchanged: `git status` is empty, HEAD is 666599cc.

**Independent checks.** `synthesis_checks.py`, output `synthesis_checks_output.txt` (exit 0), imports no sibling script and nothing from the repository. What each check covers:

| Id | Check |
| --- | --- |
| Y1 | S1 |
| Y2 | S2 |
| Y3 | S3; the R2 identity (7.1e-14 mV); s from W |
| Y4 | S18 |
| Y5 | P1, R1 and competitive-inhibition identities (1.8e-14, 1.8e-15, 1.1e-14) |
| Y6 | S19, and the slope factor (1 - theta0) |
| Y7 | the shunt rows, which refute_math did not re-run, with the per-edge-map comparison (new) |
| Y8 | the minimum, the R3 ratio 0.3327 and the maximum |
| Y9 | log-slopes; 1.9822 |
| Y10 | M10, and the clipped-sum flows |
| Y11 | FM4 |
| Y12 | the row-scaling identity |
| Y12b | a new verdict flip |
| Y13 | integrators: 0.0553, 0.0623, 0 |
| Y14 | the pool's two roots, and slope -29.97 |
| Y15 | bottleneck placements |
| Y16 to Y32 | case 9, Z1, Z9, headroom, R5, X7a, X1, P7, Hill, R4, X10, X11, X12, Q24, Z2c, the Nernst log and FD1 |

**Repository lines.** Re-read at `666599cc`: every line quoted above. The draft row and pointer were checked with the test's regular expressions.

**Not established:**
- Every count on the v5 graph, which is not on disk: how many reactions have an 'and' rule, `cofactor_of` edges, `binds` pairs, receptors with an OmniPath ligand edge, pores per ion, and pump reactions on the cytosolic ion pools.
- Why the ramp prototype at step 0.05 left every level of X4b's ring unresolved.
- `mechanistic_pathway_learning/graph/calcium_stores.py`, which was not read.
- What the presence mask contributes to a product.
- Whether 9.122's gated edges lie inside the loop.
- Q26b's flips were shown on partial Jacobians, not on a full typed network.