# Non-sum aggregators chosen by the graph's types: a rule, what it leaves, and the record of the two acceptances

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> **What this is.** A design: non-sum operators chosen by the graph's types, what the rule leaves, and the first draft
> of the record of the owner's two acceptances. One of the passes of the session's answer of 9 December 2026 on non-sum
> aggregators; the filing note of `non_sum_aggregators_2026-12-09.md` (the synthesis) says what the passes are, what the
> owner said, and where each scratch name is filed.
>
> **Model.** Opus 5.5, not Fable. It calls itself a reading of the repository with mathematics derived in it, not
> research: no literature or web page was read, nothing physiological is asserted from memory, and what would need the
> literature is marked "needs a Fable pass". It is flagged here as work done on Opus, under CLAUDE.md ("Models"): a
> physiological claim in it, or a reading of it for a decision, is rechecked by a Fable pass before it is relied on.
>
> **Finished.** Yes (its log, step 26).
>
> **Independent checks.** `non_sum_aggregators_2026-12-09.check_design.md` (Opus 5.5) refuted F1 (row 8 closing N5 at
> `RCPT_` nodes), F22 (the draft fixing the map's form) and Z10's example, and corrected many others (F2 to F5, F8, F9,
> F12 to F18, F23 to F27, F29); `non_sum_aggregators_2026-12-09.check_math.md` refuted its "log-coordinate update ... is
> engineering" and corrected its row 3 and its R2 pool routes; `non_sum_aggregators_2026-12-09.check_completeness.md`
> adds what is missing. The body is not corrected for them; the synthesis keeps what survived.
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

Design pass, Opus 5.5, 9 December 2026. **Not research**: no literature and no web page was read, and nothing
physiological is asserted from memory. Every statement is one of:

- a reading of the repository, cited as path:line with a short exact quotation (checked by `cite_check.py` of this
  folder, section 9);
- mathematics derived here, marked "derived here" and checked numerically: Z1 to Z12 are in `design_checks.py`
  (output `design_checks_output.txt`, run with `python -I`, exit 0); M1 to M19 are the math pass's `math_checks.py`
  (re-run for this pass, output identical bar timings, `math_checks_rerun_design.txt`); D1 to D5 the repo map's
  `derived_checks.py` (re-run, identical); S ids the prior synthesis's `synthesis_checks.py`;
- an item marked **needs a Fable pass** (a physiological question for a later research pass).

**What was read.** The worktree `record-answers-1208` at `666599cc`, read only and unchanged (no fetch, no edit). The
prior analysis `settle_point_decided_1208/report.md` sections 0 to 2; this workflow's `repo_map.md` and `math.md` in
full, and every repository line this report relies on, re-read at its line. The owner's words of 9 December 2026 are
quoted from the task, since they are not in the repository (`git grep "Per edge saturation"` finds nothing).

**Abbreviations.** PR `docs/preregistration.md`; OD `docs/open_decisions.md`; SS `docs/study_sheet.md`; NI
`docs/nonlinearity_inventory.md`; RR `configs/registered_rules.json`; LRE
`mechanistic_pathway_learning/models/linear_response_encoder.py`; RF `mechanistic_pathway_learning/models/root_finder.py`;
BPG `mechanistic_pathway_learning/graph/build_physiology_graph.py`; MP `mechanistic_pathway_learning/graph/membrane_potential.py`;
DEN `mechanistic_pathway_learning/graph/drug_entry_nodes.py`; ED `mechanistic_pathway_learning/evaluation/experiment_data.py`;
NTR `mechanistic_pathway_learning/graph/neurotransmission_regulation.py`; MCS
`experiments/measure_complex_conjunction_semantics.py`; MDT `mechanistic_pathway_learning/perturbation/map_drug_targets_to_graph_nodes.py`;
EQ `docs/exploration_queue.md`; CED `docs/records/2026-12/chronic_exposure_design_2026-12-05.md`. Quotations keep the
repository's text, except that the word the owner asked not to be used is written "[compound]" in prose.

**The constraint, read two ways throughout.** The owner: "It can't be a separate param per edge though obviously".

- **(i)** no new *learned* parameter per edge: the operator, and whatever sets it, is not fitted edge by edge;
- **(ii)** no new per-edge quantity *of any kind*, sourced constants included, beyond what the as-decided design
  already holds per edge (repo map 3f: sign, the `weight` column, the stoichiometric coefficient, the relation type and
  the two endpoint types; and, since the owner's acceptance, each saturable edge's own map).

**Every number is a test value, not physiology**, except Z2c, which reads the build's own constants through
`membrane_potential.py`'s functions. No graph is measured: the v5 graph is not on disk (repo map section 0), so nothing
here is a count of it.

## 0. The answer in brief

**The rule (section 1).** Every node takes 1 + y = (1 + u) x prod_g A_g over groups of its in-edges. Each group is a
SUM, a FACTOR, ROUTES, a SITE or ALL-OF, and two node laws stand beside them: R2 at `VM_c` and a balance at pools
with no sink outside the graph. The form is chosen from a fixed table by node kind and in-edge relation type (and
stored sign), rows 1 to 15 of 1.2. Nothing is fitted and nothing is set edge by edge, so every row meets reading (i).
A node the table does not name keeps the decided sum. Every form has the decided sum's slope at rest (M3), so nothing
changes to first order.

- **Where the repository fixes the operator**: reactions by mass action and the gene rule ("substrate_of
  (metabolite -> reaction, +1, mass action)", LRE:54; BPG:14-15; M2, M4, Z8); case 9's cyclase ("requires
  costimulation by alpha s-GTP", OD:217; Z5); `sequesters`, whose registered weight is exactly a site share
  (PR:3300-3301; Z1, 1.4e-14); `VM_c` by its own law (MP:12; M6, Z2); `RCPT_` nodes as expression x occupancy
  (NTR:9-10; Z6); pools as signed flux balances (Z4).
- **Where physiology must decide (needs a Fable pass)**: min or product for 'and' rules and complexes (rows 1, 7;
  Z7); the substrate exponent (row 2); a protein's amount x activity split (row 5); shared sites (rows 8, 14); which
  pools have a sink outside the graph (row 10); a cyclase's basal share (row 6); total-held or dosing for a medication
  node (row 12). Section 6 lists 13 questions.
- **Where the typed structure cannot decide** (1.3 (a) to (i)): the fallback is the decided sum, or non-competitive
  factors for sites. The justification the modelling rule asks for: the graph does not record the operator, and the
  fallback is exact to first order (M3). It is still to be recorded row by row.

**Is an annotation a per-edge parameter? (1.3.)** One set per node kind or relation type is not, under either
reading. One category per node is not either. A partition of a node's in-edges, or a per-pair site category, is
per-edge structure: it meets (i) if sourced and fixed, and fails (ii) unless it is already held. The gene rule is held
(BPG:14-15). The action type is held upstream (MDT:99, 108-135) but not on the edge (DEN:94). Under (ii) taken
strictly, a sourced K and S0 per edge (9.81 note (3), OD:201) is itself a new per-edge quantity. A node's headroom
moved onto its one saturable edge, e = H/(1 + H), plus 37f (4)'s per-relation-type fallback avoids it (1.4; Z10).
Row 11 fails as built: each single-ion pore carries its ion's whole conductance (MP:494-496), so R2's denominator
reaches -0.273 with two K+ pores blocked (Z2c). It needs a conductance split per pore (1.3 (h)).

**What it leaves (section 2).** It closes these:

- of A1: S1 (M4), S2 at the reaction (Z8, -1 against -0.5916), S18 and N5 where sites are annotated (M7; Z6), and S3
  in form only (Z2c);
- B1, by the per-edge acceptance;
- B3 at typed integrator pools, short of O3;
- B4's pH part (row 15);
- inventory cases 2, 3 and 9, case 7 along factor chains, and case 10 at the target;
- the shunt (OD:232);
- A7's binding part, if the [compound] node becomes a state.

It leaves A2, A4 to A6, A8's remainder, A9 to A13 and C1 to C7. A3 becomes representable (Z3) but the floor still
forbids it. It makes three things new or more urgent:

- S2's loss becomes a pool with no steady state at lambda = 0 (M9), and item 40 (4) has no reading rule for it (4.1);
- B5: 37k's renormalised share gives a complete loss at any occupancy (Z9);
- B6: physiological weights become a prerequisite.

**Registration (section 3).** 37f (1) (PR:3132-3133) and item 42 (1) (PR:4123-4124) are amended by the operators,
which neither names. 37f (2) to (4) and (6), item 42 (3) and (4), and item 40 (4) stand. The loss of uniqueness was
already given up (PR:4129-4130), and `forward_cone` already leaves at the saturation commit (PR:3160-3162). The rule
is a frame plus 12 separate decisions, each decided one by one (3.6). Section 1.5 corrects seven statements of the two
inputs (C1 to C7). Among them: the stoichiometric coefficient is on the edge (BPG:227), the noisy-OR was replaced
by the branch from rest (PR:4045-4046), and case 9 is NI:31.

**Numerics (section 4).**

- The round needs a per-entry message path in place of `index_add` (LRE:1722).
- Products are formed in float64, never as exp(sum log) (M12).
- Balance nodes are updated in log coordinates. The sum form's loop slope of -29.97 sends a damped iteration to
  -12.11, outside the domain, while the log update reaches -0.887514 (Z4).
- Collapse states appear (M10).
- A minimum passes a gradient to one member only (Z12).

**The draft record (section 5; not applied).** Both acceptances fall within 37f's text, as open choices ruled. So the
record needs no amendment item, and no `Amends:` trailer, since RR has no key for 37f. It becomes an amendment only if
an edge's constant is sourced per edge.

- 37f (3)'s headroom per node becomes a constraint on the node's saturable in-edges. The split among several such
  edges is open (Z10).
- 37f (4)'s fallback attaches to edges.
- "Integrator node" is read as a metabolite-kind pool whose every sink is in the graph. It is identified by node kind,
  in-edge relation types and stored signs, with no saturating map on its flux edges (Z4: +0.2308 against +0.6). This
  is the session's reading, for the owner to confirm.
- O3 is noted and not read in.
- Row 9.81 is 18,650 characters against a ceiling of 19,000. So the record is a new row, 9.167 (3,443 characters,
  `draft_row_9_167.txt`), plus a 119-character pointer in 9.81. It is shown to the owner before any commit.

## 1. The rule

### 1.1 The template (derived here)

Every node v takes one of three forms. The operator is chosen by the node's kind and the relation types (and stored
signs) of its in-edges, from a fixed table (1.2). Nothing in the choice is fitted, and nothing is set edge by edge.

1. **Product of groups.** 1 + y_v = (1 + u_v) x prod_g A_g. Each in-edge belongs to exactly one group g of its target,
   and each group's value A_g is one of five forms:
   - **SUM**: A = 1 + sum_{e in g} m_e, with m_e = w_e f_{e_e}(x_source). This is the edge's own message under the
     accepted per-edge saturation, with e = 1 (the identity) on an edge with no binding step. A node whose in-edges all
     sit in one SUM group, with the seed entered additively, is exactly the decided node of item 42 (1).
   - **FACTOR**: one edge, A = 1 + m_e, or (1 + f_e(x))^n with an exponent n (1.2, row 2).
   - **ROUTES**: A = sum_r pi_r prod_{e in r} (1 + m_e), with sum_r pi_r = 1. The route shares may be signed, and
     pi_r = W/e is read from the weights (M8; Z3).
   - **SITE** (the shared denominator): A = 1 + sum_j W_j x_j / (1 + sum_j s_j x_j), with s_j = 1 - e_j (math R1; M7).
   - **ALL-OF**: A = min_k (1 + m_k) or prod_k (1 + m_k), the choice needing a Fable pass (Z7).
2. **Conductance-weighted average** (VM_c only): R2 with the pool routes in its numerator (row 11; Z2).
3. **Balance** (a pool with no sink outside the graph): R3, updated in log coordinates (row 10; Z4; M9).

**The default is the decided node.** A node the table does not name keeps one SUM group, and its seed enters as
decided. Every group form has the same slope at rest as the decided sum of the same edge maps (M3). So the rule
changes nothing to first order, and S0's near-rest result (prior report section 0) is unchanged. The forms differ by
the cross terms only: + e_i e_j x_i x_j within a product, and - (W_i s_j + W_j s_i) x_i x_j within a site (M3).

**Why a product of groups and not one operator per node.** A reaction's rate is a catalyst term times substrate terms
times regulation. A receptor's activation is expression times occupancy. A cyclase's activity under case 9 is a
stimulated term times a conditional one. Each of these is a product of factors that are themselves sums or single
edges. The repository says this of one node kind itself: "the linearisation of occupancy x expression around baseline
is the sum of the two" (NTR:9-10). The decided round is the case in which every node holds one group.

### 1.2 The table

"Held" means already in the as-decided design, at the cited line. "e" is the accepted per-edge saturation constant:
for each saturable edge, sourced or the per-relation-type fallback (section 5). Readings (i) and (ii) are judged
relative to the design with per-edge saturation; section 1.4 says what changes if (ii) is applied to the saturation
constants as well.

| # | Node kind and in-edge pattern | Operator | Quantities used, and where each is held | What fixes the operator | Closes | (i) | (ii) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `reaction` <- `catalyzed_by`, `catalyzes_reverse_transport` | One catalyst group, evaluated by the reaction's gene rule. 'or' terms form ROUTES (isozymes, shares from the weights). 'and' terms form ALL-OF (subunits). An empty rule gives SUM. | The rule string, a reaction attribute: "the AND/OR structure of the rule is kept as a reaction attribute, not expanded" (BPG:14-15), written as `"gene_reaction_rule"` (BPG:209). Its parse is held: "minimum over 'and', maximum over 'or'" (`mechanistic_pathway_learning/graph/brain_expression_descriptors.py:194`). The weights `w` (ED:686-703). e = 1: no binding constant (9.81 (3)'s list, OD:201) | The repository: isozymes are "partial redundancy (losing one of k catalysts removes 1/k of the input)" (LRE:56), which is the 'or' case. The 'and' case is held and unused: "For an obligate complex it understates the loss" (MCS:9). ALL-OF's min or product **needs a Fable pass** | S1 (A1), with row 2; S2's reaction value (A1), with row 13; the subunit understatement measured by MCS | yes | yes (the rule is held per node) |
| 2 | `reaction` <- `substrate_of`, `cosubstrate_of` | One FACTOR per edge, exponent 1. A stoichiometric exponent is the alternative (**needs a Fable pass**) | e per edge. The coefficient is held per edge: `"stoichiometric_coefficient": abs(float(coefficient))` (BPG:227; ED:724; PR:2234-2237) | The repository's own reading of the edge: "substrate_of (metabolite -> reaction, +1, mass action)" (LRE:54), and "Linearised mass action gives dv = k_f dS - k_r dP" (LRE:128-129). The decided sum is the linearisation of this product. The exponent-1 product is exactly the normalised rate law (M2, 1.8e-14) | S1 (M4: -0.25 for both cases); S2 with row 1 (Z8: R = -1 against the decided -0.5916) | yes | yes; the exponent too (correction C1, section 1.5) |
| 3 | `reaction` flagged `reversible` (BPG:208) <- `product_opposes` (derived) | ROUTES with signed shares: a forward route over the substrate factors and a reverse route over the product factors, pi_f = 1/(1 - rho), pi_r = -rho/(1 - rho) | pi = W/e from the weights (Z3, 1.6e-14). rho is recoverable only if the weights are physiological (prior O4, open). Otherwise rho is a per-**node** quantity to source | "dv = k_f dS - k_r dP: the product drives the net rate backwards" (LRE:129); "An irreversible reaction gets none" (LRE:132-134) | A3 becomes representable: the net flux reaches -1.0000 and can pass it (Z3). The floor then forbids it, which is the owner's call (A3) | yes | yes (rho per node) |
| 4 | `reaction` <- `activates`, `inhibits`, `regulates_release`, `redox_capacity`, `voltage_gates` | One regulation group, SUM among the regulators, which multiplies rows 1 to 3 | w, e (an inhibitor with w = -theta/(1 - theta) and e = 1 - theta gives 1/(1 + theta x), M13). `voltage_gates` keeps its decided linear message (VM_c is in mV) | Nothing typed. Whether a metabolite inhibitor competes with a substrate (then a SITE with it), and whether a regulator is required (then its own FACTOR), **needs a Fable pass**. Fallback: one SUM group, i.e. non-competitive | The product of regulation and catalysis (an A1 cross term); store content times opening, if the store is a `substrate_of` participant of its release reaction (not established here; LRE:405-406) | yes | yes |
| 5 | `protein` <- `encodes`; <- `targets`; <- all others (`activates`, `inhibits`, `binds`, `cofactor_of`, `oxidatively_modifies`, `couples_*`, `g_alpha_regulates_effector`) | Amount group (SUM over `encodes`) x one FACTOR per `targets` edge x activity group (SUM over the rest) | w, e; the sign of each `targets` edge and its magnitude (DEN:94) | Several genes on one protein are "redundancy and not a conjunction, so the split's additive reading is right there" (MCS:17-19). Amount x activity has the repository's precedent at NTR:9-10, but is not stated for proteins in general, so it **needs a Fable pass**. Fallback: one SUM group | A complete-occupancy blocker gives exactly -1 at its target. Case 10 at the target: an allele's amount times a [compound]'s factor (NI:32). Part of case 7: losses saturate at -1, gains do not | yes | yes |
| 6 | a cyclase `protein` <- `g_beta_gamma_conditionally_stimulates_effector` (held branch `d15faa79`) | ROUTES over the activity: a basal route pi_b (1 + other) plus a stimulated route pi_s (1 + m_Gs)(1 + m_bg). With pi_s = 1 this is a FACTOR on the stimulatory group | The relation and the `g_alpha_regulates_effector` signs, "+1 Gs, -1 Gi/o" (BPG:311-312). pi_s is the resting-Gs share 9.97 could not source ("no sourced resting-Gs weight was found after four sources", OD:217). Option C's learned gain, "a relation type of their own whose existing per-channel relation gain learns the weight from the data" (OD:217), can carry it per relation | The relation's own definition fixes the product: "This effect of beta gamma requires costimulation by alpha s-GTP" (OD:217, quoting its source's abstract); "with no effect alone" (NI:31) | Case 9 (Z5: with Gs lost the product gives -1.000, option C's plain edges -0.200) | yes | yes (pi_s per relation, or per node if sourced) |
| 7 | `protein_entity` of Reactome class Complex <- `member_of` | ALL-OF over member availabilities (min or product) | The class: parsed from the source (`experiments/build_complex_descriptors.py:33-39`), not on the graph node ("nothing in the graph tells them apart", NI:25). One categorical per node. e = 1 on `member_of` (OD:201 note (3)) | SS:369: "An all-members complex is a minimum and an any-member one a maximum; a weighted sum is neither". Min or product **needs a Fable pass** (Z7: (-0.5, -0.5) gives -0.500 or -0.750) | Case 3 (NI:25); MCS's understatement at entities | yes | yes (per node, not per edge) |
| 7b | `protein_entity` of class DefinedSet, CandidateSet or OpenSet <- `member_of` | SUM, as decided | As decided | "For a set that is close to right" (MCS:7) | - | yes | yes |
| 8 | `protein_entity` `RCPT_<gene>` <- `member_of` and `activates` (the endogenous ligand) | FACTOR (expression) x FACTOR (occupancy, e = 1 - theta0). A competitor at the ligand's site enters a SITE group with the ligand | e of the ligand edge; a competitor's occupancy (item 29). Whether a `targets` edge competes at the ligand's site: the action type is held upstream per [compound]-target pair (MDT:99, 108-135) but collapsed to the edge's sign (DEN:94) | The repository: "the linearisation of occupancy x expression around baseline is the sum of the two" (NTR:9-10). Same site or not **needs a Fable pass** | N5/S19 where annotated (Z6: -0.818 against -0.900). Case 2's "does nothing without its orthosteric ligand" (SS:368): ligand -1 gives -1 whatever the expression (Z6) | yes | yes for the product. A site annotation per pair is per edge (1.3) |
| 9 | `gene` <- `regulates_transcription_of` | SUM (fallback) | As decided | Nothing typed: combinatorial logic of several regulators is not in the graph | - (the seed, row 13) | yes | yes |
| 10 | `metabolite`-kind pool (ion pools, stores and redox pools are stored as `metabolite`) <- `product_of`, `coproduct_of`, `depletes_substrate`, `changes_ion_pool`, `changes_redox_pool`, `produces_oxidant` | SUM with weights pi/lambda where the pool has a first-order sink outside the graph of resting share lambda > 0. This is exact (Z4) and is the decided form. **Balance** (R3) where lambda = 0: the integrator node. No saturating map on these flux edges | The shares from the weights. lambda per **node** (1/sum of production weights if the weights are physiological). A derived depletion edge "takes the substrate edge's" weight (LRE:1190) but not its saturation: the consumer's dependence on the pool sits on the `substrate_of` edge into the consumer | Derived here: a pool's steady state is a signed sum of fluxes, linear in the fluxes (Z4). That 9.81 note (3) lists `product_of` among relations that "have no binding constant and stay linear" (OD:201) agrees. Which pools have a sink outside the graph **needs a Fable pass** | The accepted integrator half of B3, at lambda = 0. math.md 2.5's "no finite depletion weight" applies only at lambda = 0 (correction C4) | yes | yes (lambda per node) |
| 11 | `membrane_potential` `VM_c` <- `driving_force` (pool routes, and pore conductance edges under `pores_and_clamped_pools`) | R2: V - V0 = [sum_k W_k x_k + sum_i m_i + sum_k s_k x_k m_ion(k)/S_ion(k)] / (1 + sum_k s_k x_k) | W_k held: "g_i \|E_i - V_rest\| / g_total in millivolts" (MP:232-233). s_k = W_k/\|E_k - V_rest\| (Z2c reads it back). S_ion is held per ion (MP:119-124). Each pore's ion comes from its participants | The repository's law: "V_m = sum_ion ( g_ion / g_total ) * E_ion" (MP:12), used "in its linearised form" (MP:14-15) | S3 (A1; M6, 60.57 mV exact). The shunt, "a change in the gain of `VM_c`'s other inputs" (OD:232); Z2's shunt rows. **But** as built each single-ion pore carries its ion's whole conductance, so R2's denominator goes negative (Z2c; correction C5) | yes | yes for the formula. The conductance split it needs: section 1.3 (h) |
| 12 | `drug` entry node as a state (prior O12; today it "holds its own input at every step", LRE:102-103) <- `sequesters`; <- `clears` | `sequesters`: SITE, the free fraction 1/(1 + sum_c s_c x_c), where s_c is the registered weight. `clears`: a balance against dosing | "the weight is (1 - fu) times the carrier's share of the binding" (PR:3300-3301) is exactly s_c (Z1, 1.4e-14) | Derived here (Z1), with the total held fixed. Whether the total-held or the constant-dosing reading applies to a medication **needs a Fable pass** (prior A7) | A7's binding part (Z1: +0.818 exact and R1, against the linear edge's +0.450); its clearance part if the dosing balance is adopted | yes | yes |
| 13 | every node whose state is an amount or an activity (`gene`, `protein`, `protein_entity`, `reaction`) with a seed | The seed as a FACTOR (1 + u). A seed on a metabolite (exogenous supply) enters as a production flux | The seed's u, as now (SS:56 "−1 for a loss") | Derived here (M5, Z11). It needs absolute occupancy at [compound] targets (Z9) | S2's complete loss inside a loop (Z8; M5); part of case 7 | yes | yes |
| 14 | `targets` from two entry nodes into one node (combined perturbations) | Two FACTORs (independent sites, 0.98) or one SITE (one site, 0.929) | As row 8 | Built today: "the node then carries the sum of their signed magnitudes" (`experiments/build_combined_perturbations.py:99-100`). Which law **needs a Fable pass** | Case 1 / S18 where annotated (M7) | yes | yes for the operator; a same-site annotation is per pair (1.3) |
| 15 | the pH gate of 37f (6) | A FACTOR w(pH)/w(pH0) on the gated node's activity, not a multiplier of its deviation | As decided, per compartment (LRE:904, 910-911) | As built, `state = state * self.compartment_ph_weight(settled)` (LRE:1769) scales the deviation, so a pH shift alone moves nothing (prior B4) | B4's pH part | yes | yes |
| - | currency metabolites; carrier pools (`cosubstrate_of`/`coproduct_of`, "carriers get no depletion edge", LRE:40); the extracellular pool mean | As decided | As decided | Currency nodes pass nothing (LRE:34-35). A carrier pool has no consumption in-edge, so row 10's typed test leaves it a SUM. The pool mean is prior O13 | - | - | - |

### 1.3 Where the typed structure cannot decide, the fallback, and whether an annotation is a per-edge parameter

**What cannot be read from the graph** (each **needs a Fable pass**, and each fallback is the decided form or its
nearest factor form):

- (a) the combinatorial logic of several regulators of one gene (AND against OR, or neither). Fallback: SUM (row 9).
- (b) the logic among a protein's regulators, and whether each acts on amount or on activity per molecule. Fallback:
  one SUM group (row 5's split is itself a Fable question).
- (c) whether a reaction's metabolite regulator competes with a substrate (SITE), is required (FACTOR), or modulates
  (the regulation group). Fallback: the regulation group (row 4).
- (d) whether two ligands, or a [compound] and an endogenous ligand, share a site (rows 8 and 14). Fallback: FACTORs.
  This is the non-competitive reading. It reproduces today's single-[compound] number (Z6: -0.900) and changes
  combinations to the independent-site law (0.98 against the built 1.70).
- (e) min or product for an all-members complex and for a gene rule's 'and' (rows 1 and 7). Both keep the floor.
  Both give a complete loss when one member is lost (Z7).
- (f) exponent 1 or the stoichiometric coefficient (row 2).
- (g) whether a pool has a sink outside the graph (lambda > 0) or is an integrator (lambda = 0) (row 10). Fallback:
  lambda > 0 from the weights, which is the decided form.
- (h) at `VM_c`, each pore's share of its ion's conductance (row 11; Z2c). The options are an equal split of the ion's
  conductance over the ion's pores in the graph (derived from held structure, but a convention with no physiological
  basis), or a sourced conductance per pore.
- (i) a cyclase's basal share pi_s (row 6).

**The justification the modelling rule asks for, for every SUM fallback** (CLAUDE.md, Modelling: a choice instead of
the more physiological version is "allowed only with a stated justification"). The physiological operator cannot be
read from the graph, and no annotation of it is held. The sum has the same slope at rest as any of the candidate laws
(M3), so the fallback is exact to first order whatever the true logic, and wrong only at second order. This is not a
numerical choice; it is a gap in what the graph records. It still has to be recorded with the decision, row by row,
and closed by the Fable pass that compiles the annotation.

**Does an annotation count as a per-edge parameter? (The owner's constraint, both readings.)** It depends on the grain
of the annotation, not on what it is called:

| Annotation | Grain | (i) | (ii) |
| --- | --- | --- | --- |
| The table itself (node kind x relation type -> operator) | per node kind and relation type | meets | meets |
| One category per node that applies to all its in-edges of one relation: Complex or set (row 7); lambda of a pool (row 10); a cyclase's pi_s (row 6); rho of a reversible reaction (row 3) | per node | meets (sourced or a shared fallback; not fitted per edge) | meets: it is not per edge |
| A partition of one node's in-edges into groups: which regulators of a gene are AND'd; route membership not given by relation types | per edge in effect, since it says which group each edge is in | meets if read from sources and fixed, not fitted | **fails**, unless already held. The gene rule is the one such partition already held (BPG:14-15), so row 1 meets (ii) |
| A per-pair category: whether a [compound] competes at an endogenous ligand's site (rows 8, 14) | per `targets` edge | meets (sourced) | fails strictly. The action type is in the repository (MDT:99, 108-135) but not on the edge (DEN:94); whether a held upstream column counts as "held" is the owner's to say |

**So, concluded here**: an annotation set per node kind or per relation type is not a per-edge parameter under either
reading. One category per node is not per edge either. An annotation that sorts a node's in-edges into groups is
per-edge structure. It meets reading (i) when it is sourced and fixed, and reading (ii) only where the repository
already holds it.

### 1.4 If reading (ii) is applied to the saturation constants too

The operators in 1.2 use each saturable edge's e. Under reading (ii) taken strictly, a sourced e per edge (9.81 note
(3)'s "per edge: relation, source and target; K; the source's resting concentration S0", OD:201) is a new per-edge
quantity. Per-edge saturation can still be had without one (derived here; Z10, M14):

- a node with one saturable in-edge takes that edge's e from the node's sourced headroom H, e = H/(1 + H). This is
  37f (3)'s per-node value, moved onto the edge;
- every other saturable edge takes 37f (4)'s per-relation-type learned fallback.

The operators work unchanged with such e's. Two of them are then no longer exact. SITE needs the joint slopes at rest
(math 2.3), and a shared fallback can make the shares at one site sum above 1 (M13). ROUTES' shares come from W/e,
so they inherit any error in e. Neither failure adds a per-edge quantity. Each makes a row less exact.

### 1.5 Corrections to this workflow's two inputs, and to the task text

- **C1 (math.md 2.1 (b), finding 2).** "No graph edge attribute carrying it was found" is wrong. The coefficient is on
  every Human-GEM `substrate_of`, `product_of` and `catalyzed_by` edge (BPG:227, 231, 234-235). It is carried to the
  model (ED:724) and read by the bottleneck: "The graph build writes `stoichiometric_coefficient` on its reaction
  edges" (PR:2234-2235). So a stoichiometric exponent meets reading (ii). Whether a rate depends on a power of a
  substrate still **needs a Fable pass**.
- **C2 (math.md 3.2 and 3.4).** "Only stable roots enter a prediction, and several stable states combine by noisy-OR"
  (PR:3144) was replaced: item 40 (5) "replaces 37f's noisy-OR over every stable state found" (PR:4045-4046):
  "the branch from rest is read" (PR:4045), which item 42 (1) words as "reads the branch continued from rest" (PR:4129). So the collapse state of M10 enters a prediction only if the exposure ramp
  reaches it through a fold. A gene is read "at its full level alone, the steady state of 37f reached from rest"
  (PR:4008-4009).
- **C3 (repo map 3c and 3f).** The resting-Gs weight is not a held per-edge quantity. After "the weight to be sourced"
  and "no sourced resting-Gs weight was found after four sources", the owner ruled "the resting-Gs weight is option
  C, the conditional G beta gamma stimulations a relation type of their own whose existing per-channel relation gain
  learns the weight from the data (the owner: "Option c")" (OD:217).
- **C4 (math.md 2.5 (a)).** "No finite depletion weight gives it" holds only for a pool with no sink outside the graph.
  With a first-order sink of resting share lambda, the decided sum with weights 1/lambda and (1 - lambda)/lambda is
  the exact balance. Its residual at the exact root is at most 4.7e-14 over four cases (Z4). The sum form still has
  two defects, both of the solver:
  - at lambda = 0.1 its loop slope at the root is -29.97, so the damped iteration leaves the domain for a second root
    at -12.11, and the floor as a clip cycles;
  - the log-coordinate update reaches the root, -0.887514 (Z4).
- **C5 (math.md 2.4 and repo map 5h on R2).** "Nothing beyond each edge's (W, e)" is true of the algebra, but not of
  the build. "every single-ion pore of one ion carries the same weight" (MP:494-495), namely its ion's leak
  conductance. With g_total 110, each K+ pore has s = 0.636, and two K+ pores blocked give R2 a denominator of -0.273
  (Z2c). math.md's R2 also leaves out the pool routes. With them, a cross term is needed for exactness: 4.6e-14 mV
  with it, 12.69 mV without (Z2).
- **C6 (repo map section 4).** Case 9 is NI:31. NI:30 is case 8.
- **C7 (the task text).** Row 9.81 is **18,650** characters at `666599cc` (Python `len`, equal to its byte count),
  not 18,316. That leaves 350 under the 19,000 ceiling (`LINE_LENGTH_CEILING = 19_000`,
  `tests/test_decision_log_integrity.py:28`).

## 2. What the rule leaves unfixed among the prior report's departures

"Together" below means: per-edge saturation (accepted), no saturation at integrator nodes (accepted), and the rule of
section 1. The departure keys are the prior report's (`settle_point_decided_1208/report.md`, sections 1a to 1c).

### 2.1 A1, instance by instance

| A1 instance (prior report) | Under the rule | What remains |
| --- | --- | --- |
| S1: a rate is enzyme x substrate term (+50/-50 and the mirror give -0.25) | **Closed** by rows 1 and 2: -0.2500 for both (M4). With a saturable substrate edge, too: 0.0000 and -0.4000, exact (M4) | Nothing at a reaction node. The same shape at nodes the rule leaves as SUM (genes, a protein's regulators) stays second-order wrong |
| S2: a complete loss inside a reaction-substrate loop, y = -1/(1 + e d) | **Closed at the reaction**: the catalyst factor 0 gives R = -1 exactly (Z8: -1 against the decided -0.5916; M5). With the seed as a factor (row 13), the enzyme itself is exactly -1 whatever its own inputs do (Z11) | The substrate pool now rises (Z8: S = +2.33 at lambda = 0.3). If the pool has no sink outside the graph (lambda = 0) **it has no steady state** (M9). The attenuation becomes a non-settling case at integrator pools (section 4.1) |
| N5: quantities fixed before the loop (occupancy against an endogenous agonist; ion state at resting pH; gating at -72.6 mV) | **Closed at `RCPT_` nodes where the site is annotated**: -0.818 against -0.900 (Z6; row 8). The pH gate becomes a factor of the loop's own pH state (row 15) | Occupancy is still computed before the loop (item 29), so its dependence on a ligand that moves in the loop stays a stated limit, "The state dependence of the binding is a stated limit of a steady-state response" (PR:3278). Ion state "at the compartment's sourced in vivo pH" and gating at -72.6 mV are unchanged |
| S18: two compounds at one site (summed 1.70; exact 0.929) | **Closed where annotated** (row 14, SITE: 0.929, M7). The fallback FACTORs give 0.98, the independent-site law | The annotation (1.3 (d)) |
| S3: several conductances at once (exact 60.57 mV; sum of edge maps 65.54; linear row 10.82) | **Closed in form** by R2 (row 11; M6), including the pool routes with the cross term (Z2: 4.6e-14 mV) | **Not usable as built**: each pore carries its ion's whole conductance, so the denominator turns negative with two K+ pores blocked (Z2c, -0.273). It needs 1.3 (h) |

### 2.2 Every other departure

| Departure | Status together | What remains, and why |
| --- | --- | --- |
| A2 sign changing with the state | **Not closed** | Every factor, site and balance is monotone in each input. A sign change needs a non-monotone map, which no row has (the pH gate's is not used for a sign) |
| A3 the floor forbids net-flux reversal | **Made representable, still forbidden** | Row 3's signed routes reach and pass -1 (Z3: -1.0000). The floor at -1 "for every node" (PR:3133-3134) clips it. Against it stands the owner's "I don't want to accept a perturbation not being able to reverse the reaction" (LRE:127-128). Lifting the floor on reversible reaction nodes is the owner's |
| A4 classes cannot differ in routing | Not closed | One adjacency for every lane (LRE:349-353); untouched by operators |
| A5 the pool mean has equal weights | Not closed | Prior O13; turnover weights would be an addition |
| A6 feedback through held nodes is cut | Not closed | The currency rule (PR:1749) is untouched |
| A7 binding, clearance and the occupancy split each in one fixed form | **Binding closed** if the [compound] node becomes a state (row 12; Z1: exact with the registered weight). **Clearance** closed in form by a dosing balance | Both need prior O12 (today an entry node "holds its own input", LRE:102-103). Which reading applies to each medication needs a Fable pass. The occupancy split fixed before the loop (37h) remains |
| A8 `VM_c` misses what 9.112 lists | Partly | R2 adds the conductance part exactly. "the pump's own current", the cross-ion shift, volume and calcium (OD:232) are still missing |
| A9 subthreshold only | Not closed | "a fixed-point model cannot represent excitability" (PR:1341-1343) |
| A10 well mixed | Not closed | - |
| A11 one structure for every perturbation | Not closed | - |
| A12 one parameter set per lane | Not closed | - |
| A13 a conserved pool needs loop gain 1 | **Not closed** | Two pools of a moiety, both with lambda = 0, have a line of steady states (the total is set by history), and the balance does not fix it. M18's exact form needs a moiety node, still an addition |
| B1 converging routes that bend differently | **Closed** by per-edge saturation (accepted) | - |
| B2 the map's form; the floor's enforcement | Unchanged | Michaelis-Menten or Hill per edge is prior O2. With per-edge maps and factors, the floor binds only in SUM groups with negative weights and in row 3 (M13) |
| B3 exact adaptation | **Closed where the integrating node is typed** (row 10, lambda = 0), with no saturating map on its flux edges (Z4: a map on the production edge alone moves the consumer flux to +0.2308 against +0.6) | The gain condition: the shared gains on the production and the consumption relations must be equal (1 at the physiological values). For the additive integrator, prior O3's "gain range that includes one". **O3 was not accepted** (section 5.3) |
| B4 the bottleneck's and the pH gate's place | **pH part closed** (row 15) | The bottleneck's place, b N(x) against N(b x) (prior O5), is not an operator of this rule. With node bends gone, b times a node's deviation moves its floor to -b (prior K4), unless b scales the messages |
| B5 the input's size; renormalised shares | **Made more urgent** | Under row 13's factor, 37k's share "renormalised to 1 per [compound]" (PR:3367) makes every single-target blocker a complete loss at any occupancy (Z9: -1.00 at 0.09). The factor form needs item 29's absolute occupancy, "occupancy is the magnitude" (PR:2546), and 9.110's input weight fixed at 1 (OD:230, open) |
| B6 edge weights once the divisor goes | **Becomes a prerequisite** | Rows 1, 3 and 10 read route shares, rho and lambda from the weights. With unit weights those readings are meaningless. Prior O4's physiological weights (SS:345, "a steady-state gain is an elasticity times a flux share") come first |
| B7 positive loops with no ceiling | Partly | A loop of Michaelis-Menten factors has a ceiling per factor (M14). A loop through SUM groups of e = 1 edges can still diverge |
| C1 stability at equal rates | Unchanged | A balance node's relaxation is dz/dt = log P - log C. Its rates are as unsourced as the others |
| C2 fold jumps | Unchanged in kind | Products add collapse states (M10), reached only through a fold on the ramp (C2 in 1.5) |
| C3 the oscillation midrange | Unchanged | - |
| C4 one history | Unchanged in kind | Collapse is one more state that only another history reaches (M10's ramp down and back) |
| C5, C6, C7 | Unchanged | Operators do not touch which time or which reference is read |

### 2.3 What the two acceptances and the rule close together

- **The A1 family where the node's kind says how inputs combine**: S1 and S2's reaction value (rows 1, 2, 13); S3
  once the conductance split is fixed (row 11); S18 and N5 once sites are annotated (rows 8, 14).
- **B1** (per-edge saturation alone).
- **B3** at typed integrator pools, together with the integrator acceptance, short of the gain condition (O3, open).
- **B4's pH part** (row 15).
- **Cases of the inventory**:
  - case 9 (row 6);
  - case 3 (row 7);
  - case 2's "does nothing without its orthosteric ligand" (row 8);
  - case 7's asymmetry along factor chains and at seeds (rows 1 to 8, 13: a loss saturates at -1, a gain does not);
  - case 10 at the target (row 5).
- **The shunt** (row 11), which 9.112 recorded as unrepresentable by any edge.
- **A7's binding part**, if the [compound] node becomes a state (row 12).

What no choice here closes: A2, A4, A5, A6, A8's remainder, A9 to A13, C1 to C7, and A3 unless the floor is lifted on
reversible reactions.

## 3. Registration consequences

Each entry quotes the registered or ruled sentence, says what the rule (or an acceptance) does to it, and says whether
it is **amended** (registered text changes: a dated amendment item in PR, and an `Amends:` trailer only where a key of
RR changes, section 5.1), **reopened** (a ruled row's ruling no longer describes the design), or **stands**.

### 3.1 The registered round and saturation

- **37f (1)**: "saturation inside the fixed-point loop, soft (Michaelis-Menten or Hill), so that a chain of saturated
  steps keeps a nonzero gradient" (PR:3132-3133). It does not say where the map acts or how inputs combine. Per-edge
  saturation is within it (section 5). The operators of section 1 are not, since 37f names saturation and no other
  nonlinearity: **amended** by the rule.
- **37f (2)**: "a floor at -1 for every node, activity not being able to fall below zero" (PR:3133-3134).
  **Stands**. Under the rule it holds automatically at product, site and balance nodes (M13), and binds only in SUM
  groups with negative weights and on row 3's net flux. There it forbids the reversal that item 27 asked for
  (LRE:127-128). Whether it stays on reversible reaction nodes is the owner's.
- **37f (3)**: "a sourced upward headroom per node wherever one can be sourced, by 37e, which is `[P 13]`"
  (PR:3134-3135). **Stands as the sourced quantity, changes what it constrains** (section 5.2): a node's headroom
  becomes a constraint on its saturable in-edges' constants (Z10).
- **37f (4)**: "a learned headroom per relation type as the fallback where no value is sourced, and none where no
  ceiling exists" (PR:3135-3136). **Stands**. Per relation type attaches to an edge without ambiguity.
- **37f (6)**: "the bottleneck and the pH ceiling inside the loop" (PR:3139-3140). **Stands**. Row 15 says how the
  pH gate acts (a factor on activity). The bottleneck's place stays open (prior O5).
- **37f, "What this leaves owed"**: "Decision 9.81's four counts, a count of positive-feedback cycles and the scoping
  of which node kinds can take a sourced headroom come before the build" (PR:3153-3155). **Stands, and grows.** The
  review's count "per candidate operator, the (perturbation, node) pairs at which it fires" (OD:201) now has candidate
  operators to count: rows 1 to 15.
- **Item 42 (1)**: "A fixed point of the encoder's round, h = P(sum_r gain_r S_r h + u), P being the extracellular
  pool's mean and the presence mask" (PR:4123-4124). **Amended** twice over: the sum becomes the product of groups, and
  "+ u" becomes the factor (1 + u) where row 13 applies. The clause's "from the saturation commit on the solver does
  not assume uniqueness" (PR:4129-4130) already covers what products add (M10).
- **Item 42 (2)**: "with coefficients per perturbation (per seed column under the registered `forward_cone`
  normalisation)" (PR:4134-4135). A product couples a perturbation's seeds, so per-seed columns cannot be summed.
  The `forward_cone` rule and its test already "leave in the commit that puts saturation inside the loop" (PR:3160-3162). **Stands** if
  the rule is built in or after that commit.
- **Item 42 (3) and (4)**: "while the gain clamp stands one round contracts by at most q = 0.9" (PR:4147-4148), and
  "This holds until the saturation commit, after which item 40 (4) replaces it" (PR:4159-4160). **Stand**. The
  operators end no guarantee that saturation has not already ended.
- **Item 40 (4)**: "**Stable** means the relaxation settles on the state; that is stability under equal response rates,
  which is the criterion registered" (PR:4028-4030), and "(4)'s stability test, once built, reads the
  continuous-time condition" (PR:4042-4044). **Stands**: it applies to any round (Z4 gives the balance node's
  eigenvalues). But its non-settling rule ("read at the centre of the oscillation", PR:4033-4034) has no centre for a
  pool that grows without bound (section 4.1), so a rule for that case is **owed**.

### 3.2 Decision rows

- **9.81 option (a)**: "a saturating map inside the loop at the nodes whose mechanism saturates, chosen by mechanism
  annotation rather than learned" (OD:201). The rule keeps its principle, "chosen by mechanism annotation rather than
  learned". Its "at the nodes" becomes "on the edges" by the 9 December acceptance (section 5). The session reading of
  4 November, "an operator chosen per relation type, linear by default and nonlinear only where a case of
  `docs/nonlinearity_inventory.md` names the mechanism" (OD:201), is the rule's own shape, extended to node kinds.
  **A dated addition, not a reopening.**
- **9.81 review (ii)**: "a product of two states has no 1-Lipschitz bound, so uniqueness is no longer guaranteed"
  (OD:201). **Answered in part, and overtaken.** In log coordinates each Michaelis-Menten factor's slope lies in
  (0, 1] (M1). The registration gave up uniqueness at the saturation commit (PR:4130). M10's collapse is the extra
  state products bring (correction C2 on how it is read). The review's workaround, "a two-pass gate", is not needed
  by any row.
- **9.81 note (2)**: "**The physiological map is not 1-Lipschitz on the falling branch.**" (OD:201), with
  f'(-1) = 1/e. **Stands for the linear coordinate.** Per-edge saturation brings exactly this map. In log coordinates
  its slope at -1 is 1 (M1). It bears on solvers and stability, not on the fixed point.
- **9.81 note (3)**: "**Saturation belongs to the edge, not the node**" (OD:201). **Ruled** by the acceptance
  (section 5).
- **9.81's constraint**: "a statistic taken across the messages into a node must be odd, because a non-odd one is
  sign-biased and silences the falling branch" (OD:201). The comment it cites: "The sign bias needs a set of messages
  in which an untouched neighbour contributes exactly zero" (LRE:180). No group form has that bias, since an untouched
  input contributes the factor 1 or adds 0 to both sides of a site. None is odd (D2, D3), so the sentence as written is
  **contradicted** by rows 1 to 8, 11, 12 and 14. Whether it binds an operator without the bias is the owner's
  (math 8.3).
- **9.81's earlier ruling on the signed minimum**: "the conjunction minimum ... taken over a signed field (a 'signed
  AND'), is 'better handled by a different control'" (OD:201), with the reading "conjunction belongs on a non-negative
  availability quantity, as decision 4.2's complex gate already is, not on the signed response" (OD:201). Row 7's
  minimum is taken over 1 + m, which is non-negative: **consistent with the ruling's reading**, which the owner should
  confirm.
- **9.97 Q2**: "plain positive edges weighted by resting Gs activity, the linearisation of the conjunction at rest, the
  weight to be sourced", later option C, "a relation type of their own whose existing per-channel relation gain learns
  the weight from the data" (OD:217). **Reopened** by row 6: the product is the conjunction itself, and its
  linearisation at rest is Q2's ruled form (Z5). "Option A, the two-pass row gate, is set out in 9.81; not yet ruled"
  (OD:217) becomes unnecessary for case 9.
- **9.112**: "(g) the conductance edges join `driving_force`, one relation for `VM_c`'s row" stands (row 11 uses one
  relation). "the shunt is a change in the gain of `VM_c`'s other inputs and no edge into a scalar `VM_c` represents it"
  (OD:232) is true of edges. R2 represents the shunt as a node function. The owner sent the shunt to the queue for
  "potentially non-architectural options" (EQ:735-736), and R2 is architectural. RR's `membrane_potential_build` reads
  "the linearised parallel-conductance (Millman) equation" (RR:81), and MP:14-15 "the law is used in its linearised
  form". **R2 would amend that rule's text (`Amends: membrane_potential_build`) and reopen exploration item 10**, after
  1.3 (h) is settled.
- **9.110** (open): its fractional reading, "with the input weight fixed at 1 and the seed given as a fraction of
  activity (a knockout is -1), the field is a fractional deviation" (OD:230), is a **precondition** of every factor
  row. The factor forms mean nothing in a deviation field with no absolute scale (9.81 note (2): "It also needs the
  fractional reading of 9.110 for x to mean anything", OD:201).
- **Case 9 and case 3**:
  - NI:31 still calls case 9's device open; 9.97 ruled it on 8 November. Row 6 would change it again.
  - NI:25's "nothing in the graph tells them apart" stands for the graph; the class is in the source (row 7).

### 3.3 Items 29, 37h, 37i, 37j, 37k

- **Item 29**: "occupancy is the magnitude" (PR:2546), "`occupancy = C / (C + Kd)`" (PR:2488). **Required** by rows
  5, 8, 13 and 14 (Z9).
- **37k**: "the sourced-ratio version renormalised to 1 per drug" (PR:3367). **In conflict with the factor form.**
  As a factor, a renormalised share makes a complete loss of every single-target [compound]'s target, whatever its
  occupancy (Z9). Prior O6 must be settled for absolute occupancy before row 13 is built.
- **37i**: "The state dependence of the binding is a stated limit of a steady-state response" (PR:3278). **Touched**
  by row 8: a SITE group makes a [compound]'s effect depend on the endogenous ligand's state inside the loop, which
  lifts part of that limit.
- **37j**: "the weight is (1 - fu) times the carrier's share of the binding" (PR:3300-3301). **Stands, read anew**:
  it is exactly the site share of row 12 (Z1).
- **37k's clearance node**: "the universal clearance node, stays registered and not built" (PR:3391). Row 12's dosing
  balance is one form for it. Related, not decided here.

### 3.4 Registered rules (`configs/registered_rules.json`)

- **`tested_models`**: "The registered reason is that only the linear-response encoder has a closed-form steady state"
  (RR:28), for the model `confirmatory_v2_linear_response_noisy_or` (RR:26). 37f's saturation already ends the closed
  form, and 9.81 recorded that "As the tested model it replaces the registered reason for the linear-response encoder,
  the closed form, so it needs a registration amendment" (OD:201). The rule adds no new break, but the amendment of
  that reason (`Amends: tested_models`) is **owed** by 37f in any case, and should name the operators if they are
  adopted. The model id keeps its name, since renaming would break references; a dated note says the name is history.
- **`normalisation`** = `forward_cone` (RR:62-63): leaves in the saturation commit (PR:3160-3162), under that commit's
  `Amends: normalisation`. The rule needs it gone (3.1, item 42 (2)).
- **`membrane_potential_build`**: as in 3.2, if R2 is adopted.

### 3.5 Code comments that would go stale (to update in the building commit; CLAUDE.md, Code)

- LRE:30-31: "the transition is a contraction in the max norm, the fixed point is unique".
- LRE:583-590: "The contraction survives" and "it loses additivity, which linearity had supplied".
- LRE:1667-1668: "The update is a contraction by construction".
- LRE:1754: "a perturbation's response is the sum of its seeds' columns".
- RF:13 and RF:20: "nothing in it couples two columns"; "its response is their sum".
- RF:42-43: "The check belongs with saturation inside the loop".
- NTR:9-10: "the linearisation of occupancy x expression around baseline is the sum of the two".
- MP:14-15: "the law is used in its linearised form".

### 3.6 Which of these are related decisions, decided one by one

The CLAUDE.md rule: related decisions "each be evaluated on an individual basis", a ruling on one "is not precedent
for the other", and "the relation is recorded so the two can be read together". The rule of section 1 is not one
decision. It is a frame, plus these separable decisions, each settled by its own physiology:

1. the frame: amend item 42 (1) and 37f to allow group operators chosen by node kind and relation type (3.1);
2. row 1: catalysts by the gene rule, and min or product for 'and';
3. rows 2 and 3: substrate factors with their exponent, and reversible routes; with them the floor on reversible
   reactions (A3, item 27);
4. row 5: the amount x activity split for proteins;
5. row 6: case 9's product (reopens 9.97 Q2; relates to 9.81's Option A);
6. row 7: complexes, min or product (case 3; relates to 4.2 and to 9.81's signed-AND ruling);
7. rows 8 and 14: sites, with their annotation and its grain (relates to items 29 and 37i);
8. row 10: integrator pools at lambda = 0, and a rule for a pool with no steady state (relates to item 40 (4) and to
   the integrator acceptance);
9. row 11: R2 at `VM_c` (relates to 9.112 and exploration item 10), after the conductance split (1.3 (h));
10. row 12: the [compound] node as a state, binding as a site, clearance as a balance (relates to prior O12, 37j and
    37k);
11. row 13: the seed as a factor (relates to item 42 (1), 9.110 and item 29 against 37k, prior O6);
12. the oddness sentence of 9.81;
13. prior O3 (gains reaching 1), which the integrators need and the owner did not accept.

## 4. Numerical consequences (engineering)

### 4.1 Existence

- **A sufficient condition** (math 3.6, derived there): bounded inputs, and on every cycle a node whose messages are
  bounded (Michaelis-Menten factors with e < 1, inhibitory factors, sites). The round then maps a box into itself, and
  Brouwer gives a fixed point.
- **Where it fails**:
  - a positive loop through SUM groups of e = 1 edges with loop slope above 1 (prior B7);
  - a balance node (lambda = 0) whose production exceeds its remaining consumers' capacity, sum_c pi_c (1 + y_E_c) /
    (1 - e_c) (M9). This is new: the decided pool always returns a finite value. It is also what row 13 turns S2's
    attenuation into, when the lost enzyme is its substrate pool's only consumer (2.1). Item 40 (4)'s rule for a level
    that does not settle reads "the centre of the oscillation" (PR:4033-4034), which a pool growing without bound does
    not have. **A rule is owed**, for example "flagged, and read at the level where the growth first exceeds a stated
    bound". That is the owner's to set.
- **Collapse is not a failure**: a loop of required factors always has the all -1 state as a fixed point (math 3.3).

### 4.2 Uniqueness

It fails with products: M10's network has rest and collapse both stable. With the decided sum the same network
returns to rest. The registration gave up uniqueness at the saturation commit, "from the saturation commit on the
solver does not assume uniqueness" (PR:4129-4130). The state read is "the branch continued from rest" (PR:4129;
correction C2), so collapse enters a prediction only through a fold on the ramp. For a gene it enters only if the
full-level solve from rest lands there. A single cycle of factors has exactly one stable state (math 3.3), and a
falling factor weakens every loop through its node (M11).

### 4.3 The solver (item 42; decision 9.157; RF)

- **The root-finder needs no new interface.** It "takes the round as a map" (repo map 6). Its column independence,
  "nothing in it couples two columns" (RF:13), holds per perturbation. It does not hold per seed: "under forward_cone
  a perturbation's columns are its seeds and its response is their sum" (RF:20) ends with `forward_cone`, at the
  saturation commit.
- **The round's inner step changes.** Today the compressed rows are multiplied and summed into each target,
  `index_add(0, self.row_target_index, row_messages)` (LRE:1722). That already mixes all of a target's in-edges, which
  the groups must keep apart. The build needs a per-entry message path:
  - gather each entry's source state;
  - apply its edge map, w f_e;
  - reduce per (target, group) by the group's form (scatter-add for SUM and SITE numerators and denominators;
    scatter-multiply, or a log-sum of factors kept away from zero, for FACTOR and ROUTES; scatter-min for ALL-OF);
  - combine the groups per node.

  The cost is linear in the edges, as the sparse product is. The only per-entry path today is `gated_slot_values`,
  "every entry's weight times its edge's gate" (LRE:1890). It exists for edge gates, and a cone divisor for per-edge
  values "is not built" (repo map 6, LRE:946-949). Per-edge saturation needs this path in any case, operators or not
  (9.81 note (4), OD:201).
- **Float64.** Products are formed in float64, as item 42 (2) already requires: "The solve runs in float64, forward
  and backward" (PR:4135). Factors stay in linear coordinates, with leave-one-out products in the backward pass. Never
  exp(sum log): it gives nan at a complete loss (M12).
- **The balance node is updated in log coordinates**, z <- z + log(1 + P) - log(1 + C). This is a representation for
  the solver, not a different model: the fixed point is the same (Z4). It is needed because the sum form, even where
  it is exact, has loop slope -29.97 at lambda = 0.1. There the damped iteration left the domain for a spurious root
  at -12.11, and the clipped one cycled, while the log update reached -0.887514 (Z4). At lambda = 0 the joint round of
  pool and consumer has eigenvalue moduli 0.63 to 0.81 (Z4). It needs a guard where C tends to 0, which is the
  no-steady-state case of 4.1, to be detected rather than differentiated.
- **Anderson mixing** (PR:4026; item 42 (2)) reaches states the undamped round cannot (M11: loop gain -1.405,
  continuous-time stable, the undamped round fails), as for the decided design.

### 4.4 The stability test (item 40 (4))

"(4)'s stability test, once built, reads the continuous-time condition" (PR:4042-4044): every eigenvalue of the
round's Jacobian with real part below one. It is not built: "Nothing here checks it ... The check belongs with
saturation inside the loop" (RF:38-43). The rule changes only the Jacobian's entries (derived here):

- product rows: dA/dx_i = prod_{j != i} (1 + m_j) m_i';
- site rows: the quotient rule;
- balance rows: a 1 on the diagonal of z, with the coupling through the consumers. Z4's joint system has
  continuous-time eigenvalues -0.5 +- 0.39i, -0.5 +- 0.63i and -0.5 +- 0.59i, all stable.

At collapse, M10's round has eigenvalues 0 (stable). The test reads products, sites and balances as it reads the
decided round. Equal response rates are still assumed (prior C1).

### 4.5 Implicit differentiation and gradients

- The adjoint "w = g + J^T w" (PR:4140) needs J at the fixed point. J is finite at every admissible state of rows 1 to
  15: f'(-1) = 1/e is finite, and a product's other factors are bounded by their ceilings (math 4). Near a fold the
  adjoint is ill-conditioned, as in the decided design.
- **At a complete loss** the other factors of the node get zero gradient from that perturbation. That is the rate
  law's own statement that, with the enzyme gone, the substrate does not matter. It is not a clamp's dead gradient
  (math 4; M12: (0.52, 0, 0) for factors (0, 1.3, 0.4)).
- **At a minimum** (row 7, or a gene rule's 'and' in row 1) only the limiting member gets a gradient (Z12: (0, 1, 0)).
  A soft minimum spreads it, (0.45, 0.55, 0) at tau 0.05, but moves the value below the minimum by up to tau log k =
  0.055 (Z12). A soft minimum would be a numerical choice, and would need the justification below.

### 4.6 Where the modelling rule's justification is needed

The rule asks for "a stated justification of why the physiological version is not used" (CLAUDE.md, Modelling). It is
needed for:

1. every SUM fallback of 1.3 (a), (b), (c) and (g). The justification is given in 1.3: the physiological operator
   cannot be read from the graph, and the sum is exact to first order (M3).
2. the non-competitive FACTOR fallback for undetermined sites (1.3 (d)): the same reason.
3. a soft minimum in place of a minimum (4.5), if chosen. This is a numerical choice and needs its own reason (gradient
   flow to every member).
4. an equal split of an ion's conductance over its pores (1.3 (h)), if chosen. It is a convention with no physiological
   basis.
5. keeping the floor on reversible reaction nodes, against item 27 (2.2, A3).
6. a learned blend between sum and product (math G), if anyone proposed one. Labels barely identify it (M16).

Not needed for:

- the log-coordinate update of a balance node (4.3): it is the same fixed point, so it is engineering;
- float64 and leave-one-out products: the same values.

## 5. Draft decision record of the owner's two acceptances (not applied; the repository is unchanged)

The owner, 9 December 2026: "Per edge saturation and no saturation at integrator nodes makes sense. Those are
accepted." By CLAUDE.md's Pushing rule, "A commit that records or acts on what the session understood the owner to
say ... is written locally and shown to the owner first". So everything below is a draft for the owner to confirm,
including the session's readings marked as such.

### 5.1 Within the registered text, or an amendment?

**37f as registered** (PR:3132-3136): "(1) saturation inside the fixed-point loop, soft (Michaelis-Menten or Hill), so
that a chain of saturated steps keeps a nonzero gradient; (2) a floor at -1 for every node, activity not being able to
fall below zero; (3) a sourced upward headroom per node wherever one can be sourced, by 37e, which is `[P 13]`; (4) a
learned headroom per relation type as the fallback where no value is sourced, and none where no ceiling exists".

**Acceptance 1, saturation on the edge: within the registered text, as an open choice ruled (prior O1).**

- (1) does not say where the map acts. The prior report listed "Where the bend acts" as open choice O1, with "edge
  saturation is 9.81's unruled reasoning (OD:201)".
- The wording "at the nodes" is 9.81 option (a)'s, "a saturating map inside the loop at the nodes whose mechanism
  saturates" (OD:201). That is a decision row, not the registration. 9.81's own note already gives the replacement:
  "option (a)'s 'at the nodes whose mechanism saturates' would read 'on the edges whose binding step saturates'"
  (OD:201).
- (2) stands. With edge maps, f(-1) = -1, and with products of non-negative factors the floor holds by itself except in
  SUM groups with negative weights (M13).
- (3) and (4): section 5.2.
- **It becomes an amendment** (registered text changes) only if an edge's constant is sourced per edge, as 9.81 note
  (3)'s "per edge: relation, source and target; K; the source's resting concentration S0" (OD:201). 37f registers no
  per-edge constant, and its placeholder is "the headroom of each node `[P 13]`" (PR:3121). That is also where the
  owner's "It can't be a separate param per edge though obviously" bites under reading (ii). The draft leaves it open
  for the owner.

**Acceptance 2, no saturation at integrator nodes: within the registered text, as an open choice ruled** (the
integrator half of prior B3). (1) does not ask for saturation at every node; (4) already registers "none where no
ceiling exists"; and 9.81 option (a) places saturation "at the nodes whose mechanism saturates". The prior report:
"Closed by no saturation at integrator nodes, which 37f allows".

**No `Amends:` trailer for either.** A trailer names a key of RR: "Generate docs/amendment_history.md from Amends:
trailers in the git log" (`experiments/generate_amendment_history.py:1`), and the history shows trailers such as
`Amends: normalisation` and `Amends: membrane_potential_build`. RR holds no key for 37f's saturation, floor or headroom
(a search of RR for "saturation", "headroom" and "37f" finds none). Amendment items 40 and 42 were committed with none
(commits `d2e746db` and `8e3c6b27`). So the record is a decision row, and at most a dated note inside 37f. A dated
note has precedent there: "(Moved by decision 9.157, 30 November 2026" (PR:3159-3160).

### 5.2 What happens to 37f (3) and (4) under saturation on the edge

- **(3) "a sourced upward headroom per node"** stays the sourced quantity. 37e's "Headroom stays one value per node"
  (PR:3102) is unchanged. What changes is what it constrains (derived here; Z10, M14):
  - a node fed by one saturable edge gives that edge e = H/(1 + H): 0.3333, 0.6667 and 0.9000 at H = 0.5, 2 and 9,
    each edge ceiling equal to H;
  - a node with several saturable factors fixes only the product of their ceilings, prod 1/(1 - e_i) - 1. With e =
    (0.5, 0.75) the node's ceiling is 7.00, and (0.875, 0.0) gives the same. So the split needs a rule, which is not
    registered. The rule is the owner's; one example is "the ceiling goes to the edge of the binding step, the others
    stay linear".
- **(4) "a learned headroom per relation type as the fallback"** stays per relation type and becomes a fallback e for
  the saturable edges of that relation that have no sourced constant. Because an edge has exactly one relation type,
  the prior O11 question ("which type's fallback" at a node fed by several types) disappears. "none where no ceiling
  exists" becomes e = 1 on those edges.
- **37f's owed scoping** of "which node kinds can take a sourced headroom" (PR:3154-3155) becomes the scoping of which
  relations' edges are saturable. 9.81 note (3) gives a candidate list: `substrate_of`, `cofactor_of`, metabolite
  `activates` and `inhibits`, transport (OD:201). Confirming it **needs a Fable pass**.

### 5.3 What an integrator node is, and how one is identified without a per-edge parameter

- **No such node kind exists.** The repository uses "integrator" only in two records: "a self-edge of weight 1 at the
  integrating node (the integrator)" (`docs/records/2026-10/steady_state_readout_alternatives.md:45`), and "An
  integrator without decay has no steady state under a held input" (CED:251). The prior report's B3 used a two-node
  device, because the graph build skips self-loops in its interaction import (BPG:437-438).
- **Two readings:**
  - (a) A node on a loop whose gain is exactly 1, the prior S15 device. Whether a node is one depends on the weights
    and the learned gains, so it cannot be identified in advance by any typed rule. A "no saturation" choice that
    depends on a fitted gain is circular.
  - (b) A node whose steady state is a balance of in- and out-fluxes with every sink in the graph: row 10 at
    lambda = 0. It is identified from what is held: the node kind (`metabolite`, which includes the ion pools, stores
    and redox pools), the in-edge relation types, and the stored sign of `changes_ion_pool` / `changes_redox_pool`.
    Whether lambda = 0 is a per-node fact (**needs a Fable pass**), not per edge. Under (b) the owner's "no saturation"
    means no saturating map on the flux edges into the node. Z4 shows why: a map on the production edge alone moves
    the consumer flux to +0.2308 against a production of +0.6. M15: a map on the sensor edge keeps exact adaptation,
    0.00000.
- **The session's reading is (b)**, because it is the one a fixed rule can identify. It must be confirmed by the owner
  before it is recorded as the ruling's meaning.
- **O3 is not part of the ruling.** Exact adaptation also needs the loop's gain to reach 1. For the additive device
  that is prior O3's "a gain range that includes one". As built, a signed relation's gain is `self.maximum_gain` times `torch.sigmoid` of its logit
  (LRE:1305-1307), with the 0.9 clamp until 37f (5). For the balance form (b) it means equal gains on the production and consumption
  relations. **The owner did not state they accepted O3, and the draft does not read it in.**

### 5.4 Where the record goes

- Row 9.81 is 18,650 characters at `666599cc`, and the ceiling is 19,000 (`tests/test_decision_log_integrity.py:28`,
  "a ratchet and not a target", :25-27). That leaves 350 characters, not enough for the record (3,443 characters
  below). So: **a new row, 9.167**, plus a pointer of 119 characters in 9.81, which takes 9.81 to 18,769.
- The id: the highest id on any local ref of the worktree is 9.166, read without fetching, since the worktree is read
  only. The task's check of 9 December 2026 also gives 9.167. The committing session takes it again, by CLAUDE.md's
  command (which fetches), just before committing, and again after any `git pull --rebase`.

### 5.5 The drafts

**(a) New row** (one physical line in `docs/open_decisions.md`, after row 9.166. Checked here: 3,443 characters,
14 emphasis markers, which pair, and three cells. The same file is `draft_row_9_167.txt` beside this report.)

```
| 9.167 | **Saturation acts on the edge, and integrator nodes take none: two of 9.81's choices, ruled by the owner on 9 December 2026 and each recorded on its own.** The owner, on the open choices of the settle-point analysis of 8 December 2026: "Per edge saturation and no saturation at integrator nodes makes sense. Those are accepted." Recorded on Opus as a reading of the repository, not research. **(1) Saturation on the edge.** Amendment item 37f (1) registers "saturation inside the fixed-point loop, soft (Michaelis-Menten or Hill)" without saying where it acts. The ruling places it on the edge, as 9.81's note of 6 November 2026 reasoned ("Saturation belongs to the edge, not the node"), so that 9.81 option (a)'s "at the nodes whose mechanism saturates" reads "on the edges whose binding step saturates". A saturable edge carries the map of 9.81 note (2), f(x) = e x / (1 + (1 - e) x). An edge with no binding step stays linear (e = 1), as note (3) lists for `encodes`, `regulates_transcription_of`, `member_of`, `product_of` and `driving_force`. 37f (2) to (4) stand as written: the floor at -1 for every node; a node's sourced headroom, which now constrains the constants of its saturable in-edges (a node with one such edge gives it e = H / (1 + H)); and the learned fallback per relation type, which now attaches to edges, an edge having one relation type. **Open within (1), for the owner**: whether an edge's constant may be sourced per edge (note (3)'s K and S0), or comes only from a node's headroom and the fallback per relation type. The owner's "It can't be a separate param per edge though obviously" bears on this: a sourced constant is not a learned parameter, but it is a per-edge quantity. Also open: how a node's headroom splits among several saturable in-edges. **(2) No saturation at integrator nodes.** The graph has no node kind called an integrator. The session's reading, which the owner has not yet confirmed: an integrator node is a pool whose every sink is in the graph, typed as a metabolite-kind node with a consumption in-edge (`depletes_substrate`, or `changes_ion_pool` or `changes_redox_pool` at -1). No saturating map sits on the flux edges into it (`product_of`, `coproduct_of`, `depletes_substrate`, `changes_ion_pool`, `changes_redox_pool`, `produces_oxidant`), while the edges from it into its consumers keep theirs; a derived `depletes_substrate` edge takes its substrate edge's weight but not its saturation. 37f (1) does not ask for saturation at every node, and (4) already gives none "where no ceiling exists", so this too is within the registered text. **Not ruled with it**: exact adaptation also needs the loop's gains to reach one (open choice O3 of the 8 December analysis). The owner did not accept that, and it stays open. **Related, each decided apart**: 9.81, whose option (a) this places; 37f, which it reads without changing a registered sentence; and the owner's question in the same message, whether the nodes that sum where physiology multiplies or divides may take non-sum operators ("It can't be a separate param per edge though obviously"), which is not ruled. Neither ruling is built. | **ruled 9 December 2026 (the owner), not built**: (1) saturation on the edge; (2) none at integrator nodes. Open for the owner: (1)'s source of an edge's constant and the split of a node's headroom; (2)'s definition of an integrator node (the session's reading above); O3, not ruled. |
```

**(b) Pointer in row 9.81**, by uniquely-anchored replacement (CLAUDE.md, "A long row is edited by uniquely-anchored
replacement"). The anchor `moves the withdrawal to the commit that puts saturation inside the loop. |` occurs once in
OD. It is replaced by:

```
moves the withdrawal to the commit that puts saturation inside the loop. **Added 9 December 2026**: saturation on the edge and none at integrator nodes, ruled by the owner; recorded as 9.167. |
```

**(c) Optional dated note at the end of 37f's item (1) to (7) list** (a registered document. Only if the owner
confirms that both acceptances are within the text, and wants the note there as well as in the row):

```
(Added 9 December 2026, decision 9.167: the owner ruled that saturation acts on the edge, on the edges whose binding step saturates, and that integrator nodes take none; (3)'s headroom per node then constrains the constants of the node's saturable in-edges and (4)'s fallback per relation type attaches to edges. No registered sentence changes.)
```

### 5.6 What the recording commit must also do

1. **Show the owner the wording first**: the row, and especially (2)'s definition of an integrator node and (1)'s
   open question on per-edge constants. The commit follows the owner's confirmation (CLAUDE.md, Pushing).
2. **Two commits**: first `docs/open_decisions.md` (and PR if (c) is wanted). Then the regenerated pages, after
   deepening a shallow clone: `docs/decision_history.md`, `docs/status.md`, `docs/README.md`,
   `docs/registered_core.md`, `docs/file_index.md`.
3. **The study sheet** (CLAUDE.md, Documents). The pointer changes row 9.81's text, so
   `tests/test_study_sheet_diagrams_current.py` flags everything registered as depicting 9.81. Diagrams that are
   decided or both: `20cf5467-e80b` "The encoder, as decided (9.81, item 37f)", `14499161-f021`, `098c9a09-8f0f`,
   `15dbd45a-f218`, `a93e9443-3774`, `64d7b2e6-81e2`, `682dd4a6-8d52`. Built diagrams: `d282955a-f81a`,
   `081c3c6e-6907`, `15448121-6479`. Passages: 13 of them, among them `mtp7zsmsxgy.14955` "nonlinearities after the
   loop as built, inside it with a root-finder as decided" and `mtp7zsmsxgy.13026` (`configs/study_sheet_diagrams.json`).
   - `20cf5467-e80b` must show saturation on the edges and none at integrator pools. 9.167 is added to its registry
     entry, being an architecture decision that no diagram depicts yet.
   - The sheet's "soft saturation, a floor at −1, a headroom per node" (SS:66) is checked against the ruling.
   - Each is re-stamped, and `docs/study_sheet.md` with its figures is exported in the same turn.
4. **Comments that the ruling makes stale** (CLAUDE.md, Code: when a decision closes, "search the code for the old
   version in the same turn"). `experiments/measure_saturation_counts.py:20-25` describes 37f's operators as "the
   sourced upward headroom per node, firing where the state is above the node's headroom". Under 9.167 the ceiling's
   firing is per edge. The comment is corrected in the commit, or named in its message as stale.
5. **The full suite before the push**: `set -o pipefail; PYTHONPATH=. python -m pytest -q -p no:cacheprovider`.

## 6. Needs a Fable pass

None is answered here. Each is a question about physiology that decides a row of the table.

1. **Rows 1 and 7**: for an obligate complex, and for a gene rule's 'and', is the availability the members' minimum
   or their product?
2. **Row 2**: does any reaction's rate in the graph depend on a power of a substrate, so that the held stoichiometric
   coefficient is the exponent? Or is exponent 1 (one binding per substrate) the rule?
3. **Row 3**: the resting reverse-to-forward flux ratio rho of the reversible reactions, if the weights are not
   physiological.
4. **Row 4**: which metabolite regulators of a reaction compete with a substrate (SITE), which are required (own
   FACTOR), and which modulate (the regulation group). Does BRENDA's held data say which?
5. **Row 5**: is a protein node's state its amount, its activity, or their product? Does a given regulator act on amount
   (synthesis, degradation) or on activity per molecule?
6. **Row 6**: a cyclase's resting share of Gs-stimulated activity (pi_s). 9.97's four sources gave none.
7. **Rows 8 and 14**: which [compound]-target pairs compete with the endogenous ligand at one site, and which pairs of
   [compound]s share a site. Does the held action type (MDT:108-135) settle it, or only narrow it?
8. **Row 10**: which pools have a sink outside the graph (lambda > 0), and which are pure balances (lambda = 0,
   integrators)? Which sinks never saturate, so the pool always settles (math 7.5)?
9. **Row 11**: each pore's share of its ion's conductance (1.3 (h)), or a sourced conductance per pore class.
10. **Row 12**: per medication, whether the total-held (binding equilibrium) or the constant-dosing (elimination of the
    free form) reading applies at steady state (prior A7).
11. **5.2**: how a node's measured maximum relates to its inputs' ceilings, for the headroom split. Which relations'
    edges are saturable (confirming 9.81 note (3)'s list).
12. **Loops of required factors** (M10): does the graph hold loops in which a node requires two loop members, where
    collapse becomes stable?
13. **For a Fable pass to read; not read here**: metabolic control analysis and biochemical systems theory
    (power-law and generalised mass-action forms); general rate laws with shared denominators; the logic of
    combinatorial transcriptional regulation; Reactome's semantics for Complex and set entities.

## 7. For the owner

These are decisions only the owner can make. None is ruled here.

1. **Confirm the draft record (section 5)**:
   - that both acceptances are within 37f's text, and so need a row and no amendment item;
   - whether an edge's saturation constant may be sourced per edge (an amendment and a per-edge quantity) or only
     from a node's headroom and the per-relation-type fallback;
   - the reading of "integrator node" (5.3 (b)).
2. **Whether "It can't be a separate param per edge" means reading (i) or reading (ii).** It decides:
   - row 11's conductance split;
   - rows 8 and 14's site annotation;
   - whether a held upstream column (the action type) counts as held per edge.
3. **Whether to amend item 42 (1) and 37f to allow the group operators of section 1**, chosen by node kind and
   relation type. If yes, each row is then its own decision (3.6), taken after its Fable question (section 6).
4. **The order of the prerequisites:**
   - 9.110's fractional reading with the input weight fixed at 1 (OD:230, open);
   - prior O4's physiological weights (B6);
   - prior O6's absolute occupancy against 37k's renormalised shares (Z9).
   The factor rows mean little before these.
5. **What a balance pool that grows without bound is read as** (4.1). Item 40 (4)'s rule has no centre for it.
6. **Whether the floor at -1 stays on reversible reaction nodes** (A3), given item 27's "I don't want to accept a
   perturbation not being able to reverse the reaction" (LRE:127-128).
7. **Whether 9.81's "must be odd" binds operators that have no sign bias** (3.2).
8. **Prior O3**: whether learned gains may reach 1, which exact adaptation needs. Not accepted on 9 December, and not
   read in here.
9. **R2 at `VM_c`** against exploration item 10's request for "potentially non-architectural options" first (3.2).

## 8. What could not be established, and what was tried

- **The v5 graph** is not on disk, so no count of nodes per row of the table could be taken (how many reactions have
  an 'and' rule, how many pools have no consumption in-edge, how many pores of each ion there are). Tried: the repo
  map's filesystem search (section 0).
- **Whether a calcium store is a `substrate_of` participant of its release reaction** (row 4), which would make
  store content a factor of release on its own. Not read in the builders here. It needs a look at the built graph.
- **Whether `targets` edges of receptors land on the receptor protein or on the `RCPT_` node.** Read: the entry edge
  goes "to each node the [compound] would otherwise be seeded on" (DEN:6-7). The `RCPT_` node is fed by the gene's
  protein through `member_of` (NTR:8-9). Which node a receptor-targeting [compound] is seeded on was not traced.
- **What the owner means by "integrator nodes"** (5.3): not in the repository. The session's reading is marked as
  such.
- **9.122's gated edges** (repo map 7.4): whether they lie inside the loop, which would make its per-pair categorical
  a loop-side quantity. Not read.

## 9. Checks run

- `design_checks.py` (Z1 to Z12), run with `python -I`, exit 0, output `design_checks_output.txt`:
  - Z1: the sequesters weight is the site share, 1.4e-14.
  - Z2: R2 with the pool routes and the cross term, 4.6e-14 mV; without the cross term, 12.69 mV; the shunt rows.
  - Z2c: the build's per-pore shares and the negative denominator.
  - Z3: reversible routes with shares W/e, 1.6e-14.
  - Z4: the sum with weights 1/lambda is the balance; the solver's defects; R3's joint round and its eigenvalues;
    saturation on one flux edge breaks the balance.
  - Z5: case 9.
  - Z6: the receptor node and the blocker.
  - Z7: complexes.
  - Z8: the rule end to end on a typed toy.
  - Z9: renormalised shares as factors.
  - Z10: headroom mapped onto edges.
  - Z11: the seed as a factor.
  - Z12: the minimum's gradient and a soft minimum.
- `math_checks.py` (M1 to M19), re-run: output identical to `math_checks_output.txt` except timings
  (`math_checks_rerun_design.txt`).
- `derived_checks.py` (D1 to D5), re-run: identical (`derived_rerun_design.txt`).
- Draft row checks (5.5): length, emphasis markers and cells, with the regular expressions of
  `tests/test_decision_log_integrity.py`.
- Citation check of this report: `cite_check_design.py design.md` (a copy of `cite_check.py` with five more
  abbreviations: CED, EQ, MCS, MDT, NTR), output `cite_check_design_output.txt`: 190 citations parsed, 113 quoted
  fragments checked, all 113 at the cited lines.

