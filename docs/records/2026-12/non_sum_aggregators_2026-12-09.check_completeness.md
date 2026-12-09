# Completeness critique of the non-sum aggregator analysis (aggregators_1209)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> **What this is.** The completeness check of the four earlier passes on non-sum aggregators
> (`non_sum_aggregators_2026-12-09_repo_map.md`, `non_sum_aggregators_2026-12-09_math.md`,
> `non_sum_aggregators_2026-12-09_design.md` and the two refutations), one of the passes of the session's answer of 9
> December 2026; the filing note of `non_sum_aggregators_2026-12-09.md` (the synthesis) says what the passes are, what
> the owner said, and where each scratch name is filed.
>
> **Model.** Opus 5.5, not Fable. It calls itself a reading of the repository with mathematics derived in it, not
> research: no literature or web page was read, nothing physiological is asserted from memory, and what would need the
> literature is marked "needs a Fable pass". It is flagged here as work done on Opus, under CLAUDE.md ("Models"): a
> physiological claim in it, or a reading of it for a decision, is rechecked by a Fable pass before it is relied on.
>
> **Finished.** Yes (its log, step 22).
>
> **Checked in turn.** No pass checked this check; the synthesis kept what it found and re-ran its script.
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

Completeness pass, Opus 5.5, 9 December 2026. **Not research**: no literature and no web page was read, and nothing
physiological is asserted from memory. Every statement is one of:

- a reading of the repository at `666599cc` (worktree `record-answers-1208`, read only and unchanged: no fetch, no
  edit; Python was run with `-B` so that no bytecode was written into it), cited as path:line with a short exact
  quotation;
- mathematics derived here, marked "derived here" and checked in `completeness_checks.py` of this folder (ids X1 to
  X14, output `completeness_checks_output.txt`, run with `python -I -B`, exit 0);
- an item marked **needs a Fable pass**.

**What was read.** The prior analysis `settle_point_decided_1208/report.md` sections 0, 1a (A1 to A13), 1b (B1 to B7),
1c, 1d and 2; every report in this folder in full (`repo_map.md`, `math.md`, `design.md`, `refute_design.md`,
`refute_math.md`, with `section0.txt` and `draft_row_9_167.txt`); and, in the worktree, every line cited below.

**Abbreviations** are the folder's: PR `docs/preregistration.md`; OD `docs/open_decisions.md`; SS `docs/study_sheet.md`;
NI `docs/nonlinearity_inventory.md`; RR `configs/registered_rules.json`; LRE
`mechanistic_pathway_learning/models/linear_response_encoder.py`; RF `mechanistic_pathway_learning/models/root_finder.py`;
ER `mechanistic_pathway_learning/models/exposure_ramp.py`; BPG `mechanistic_pathway_learning/graph/build_physiology_graph.py`;
RI `mechanistic_pathway_learning/graph/reactome_import.py`; NTR `mechanistic_pathway_learning/graph/neurotransmission_regulation.py`;
DEN `mechanistic_pathway_learning/graph/drug_entry_nodes.py`; CM `mechanistic_pathway_learning/graph/curated_mechanisms.py`;
MP `mechanistic_pathway_learning/graph/membrane_potential.py`. Prior ids: A, B, C, O and S are the 8 December report's;
M are math.md's, Z design.md's, F (design) and R refute_design's, F (math) and Q refute_math's. To keep them apart,
refute_design's findings are written FD1 to FD29 and refute_math's FM1 to FM8 below. The word the owner asked not to
be used is written "[compound]" in prose; file names keep it. Every number is a test value, not physiology.

**The constraint, read two ways** (as in the task): (i) no new *learned* parameter per edge; (ii) no new per-edge
quantity of any kind beyond what the as-decided design already holds per edge.

## 0. Findings in brief

The four passes cover the operators the owner named (multiply, divide) and the main node kinds well, and the two
refutations corrected most of what they overclaimed. What is missing falls in five groups. Each row gives its key in
this report and its check or citation.

| Key | What is missing | Check or citation | (i) / (ii) |
| --- | --- | --- | --- |
| **Relations and node kinds** | | | |
| N1 | `cofactor_of` sits in an additive activity group, though the repository calls it required | `brenda_enzyme_regulation.py:43-44` | a FACTOR per type: meets both |
| N2 | A competitive SITE is possible at the receptor protein, where FD1 looked only at `RCPT_`; it is impossible for BRENDA's regulators, which land on the enzyme while substrates enter the reaction; `RCPT_` reads the ligand twice under rows 5 and 8 | BPG:25-29; `brenda_enzyme_regulation.py:119-120`; X7 (a): -0.750 and +3.000 against -0.500 and +1.000 | site annotation fails (ii) |
| N3 | Inventory case 4 (receptor adaptation, "a product of states") has no row | SS:370; OD:238 | - |
| N4 | Any-member sets: SS:369 says maximum, row 7b keeps the sum; a maximum has no first-order response to one member's loss | SS:369 against MCS:7-8; X9 | meets both |
| N5 | A complex target's magnitude spread over k subunits reads -0.672 at k = 5 under an ALL-OF product, -0.200 under min | MDT:29; X10 | held per pair |
| N6 | Store content would be a factor of release twice (row 2 and 9.75's multiplier) | OD:195; X11 (0.500 against 0.250) | - |
| N7, N8 | A group can go below zero (a linear mV gating message, inhibitors at fallback e), and two negative groups read as a partial loss (-0.395) that the node floor cannot see | X1 (a), (c) | group floor: meets both |
| N9, N10 | Negative `targets` seeds on metabolite pools, and absent nodes in a product, have no rule | MDT:3-4, 13-14 | - |
| **Operators** | | | |
| P1, P2 | Hill factors: log-slope up to n (2.0 at n = 2), slopes above 1 that no Michaelis-Menten factor reaches (error 0.551), and one per-node n cannot serve two regulators (errors 0.415 and 2.546); inhibitors steeper than -1 put a pole in the domain | X2; PR:3094-3096 | per-edge n fails (ii) |
| P4 | The pH gate as a factor in a loop gives two fixed points, or none above the floor, and a rest the undamped round refuses | X13b | - |
| P7 | Where a relation's gain sits in a factor: as a multiplier or inside the map a gain of 1.5 makes a lost factor negative; only an exponent keeps the floor | X1 (b), (b') | meets both |
| P8 | 37f (1)'s and 37g's gradient reasons bear on a hard minimum | PR:3132-3133, 3171-3172 | - |
| **Acceptances** | | | |
| I1 | "Integrator nodes" has a third referent: 9.118's adaptive receptor state ("integral feedback", "integrated occupancy") | SS:370; EQ:833-834; OD:238 | owner's question |
| I2, I7 | Ion pools may already carry their pumps' response (pump-clamped S_i), so typing them as integrator balances could count the pumps twice; a shared extracellular pool cannot be balanced per class | MP:265-266; X8 | - |
| I3 | Per-edge saturation puts a pole below the floor, and the root-finder returns a root beyond it as settled (-12.112486 against -0.887514), with any Anderson memory | X6b; RF:184-246 | engineering, and O10 |
| I4 | The bottleneck inside the loop undoes S2's exact -1 under every placement tested (-0.400, -0.336, -0.275) | X3; PR:3139-3140 | O5 |
| I5 | Under strict (ii) the physiological weights are themselves new per-edge values; with the held weights a factor's slope is its relation's e | X14; FD8 against FM8 | - |
| I6 | A pool or loop with no steady state makes the repository's ramp refuse the whole perturbation | ER:80-81; X5 (a) | owner's rule |
| **Numerical risks** | | | |
| R1 | A rising factor pushes a negative ring into oscillation where the factor edge is linear (loop slope -8.009, real part +0.0004), not with a Michaelis-Menten factor in the range tested | X4, X4b | - |
| R3 | Collapse is reached from rest at about 40 per cent loss of one input, and for a gene with no fold flag | X5 (b), X5c | - |
| R4 | Every `binds` pair is a positive two-cycle whose gain grows with the partners' amounts: +12 per cent on both removes the fixed point with linear edges | X7 (b); BPG:21-22 | - |
| **Registration** | | | |
| - | A test asserts summed seeds ("cancelling" gives 0, the factor form -1); four more stale comments | `tests/test_combined_perturbations.py:102-113`; X12 | - |
| - | 37f's owed "count of positive-feedback cycles" changes meaning under products | PR:3153-3155; R4 | - |

**On the owner's constraint.** Reading (i) is not forced to give way by anything found here. Reading (ii) is, in four
places the passes did not name: cooperativity that differs between regulators of one node, inhibition steeper than -1,
substrate inhibition, and (unless prior O4 is ruled on its own) the elasticities themselves (section 6).

## 1. Node kinds and relation types the rule leaves without an operator, or gives the wrong one

design.md 1.2 assigns an operator to rows 1 to 15, and FD1 to FD7 correct six of them. Read against every relation of
`repo_map.md` 1b and 1c, and against the inventory's ten cases, these remain.

**N1. `cofactor_of` is required by the repository's own wording, and row 5 puts it in an additive group.**
- Row 5 lists `cofactor_of` among the protein's in-edges that form one "activity group (SUM over the rest)". So losing
  a cofactor is a partial loss of the enzyme's activity, diluted by its other regulators.
- The module that writes most of these edges says why the sign is positive: "cofactor_of is positive because an enzyme
  without its cofactor does not turn over" (`mechanistic_pathway_learning/graph/brenda_enzyme_regulation.py:43-44`).
  That is the required-factor reading (a FACTOR, or a member of an ALL-OF), stated in the repository, of the kind
  design.md calls "Where the repository fixes the operator".
- The count is history, from the module's docstring: "2,109 `cofactor_of`" of BRENDA's 4,143 pairs
  (`brenda_enzyme_regulation.py:4-5`; the graph it was measured on is not named there).
- Readings: a FACTOR per `cofactor_of` edge is chosen by relation type, so it meets (i) and (ii). Whether every
  `cofactor_of` edge is obligatory, or some are activating only, **needs a Fable pass**.

**N2. A competitive SITE needs the competitor and the ligand at one node, and the graph puts them at different nodes in
two more places than FD1 found.** FD1 refuted row 8 at `RCPT_` nodes. Three further placements were not examined.
- *The receptor protein holds both in-edges.* OmniPath's small-molecule edges run "from a metabolite node ... to the
  receptor or enzyme node, so dopamine reaches DRD1-5 and so on" and "every edge, binds included, runs metabolite ->
  gene only" (BPG:25-29), which the split moves to the protein. A [compound]'s `targets` edge lands on the same
  protein (DEN:6-7). So a SITE group can sit at the receptor protein, where row 5 now puts the ligand in the activity
  SUM and the `targets` edge in its own FACTOR. The value is FD1's R6 / Z6 algebra unchanged (-0.818 against -0.900,
  test values). FD1's "refuted" should read "not at `RCPT_`; possible at the receptor protein where an OmniPath ligand
  edge exists". Whether a given receptor has that edge is a graph count (v5 is not on disk). The site annotation is
  per pair, so it meets (i) if sourced and fails (ii) strictly, as design.md 1.3 says. And the ligand edge may be
  `binds`, sign 0 with a learned sign (`repo_map.md` 1b), so the SITE's ligand weight would carry a learned sign.
- *Metabolite regulators of enzymes land on the protein, substrates on the reaction.* BRENDA's 1,552 `inhibits` and
  482 `activates` pairs (`brenda_enzyme_regulation.py:4-5`, history) are metabolite-to-enzyme edges; the target is
  the enzyme's gene node (`enzyme_of_accession`, `brenda_enzyme_regulation.py:119-120`), its protein after the split.
  Substrates enter the reaction node (`substrate_of`). So design.md row 4's question, "Whether a metabolite inhibitor
  competes with a substrate (then a SITE with it)", has no node at which the SITE can be formed for BRENDA's
  regulators: the inhibitor is an in-edge of the protein, the substrate of the reaction. An enzyme that catalyses
  several reactions also shares one protein state among them, so a substrate-specific competitive inhibitor cannot be
  placed on the protein either. The inhibition type is not held: the extractor's pattern for "competitive",
  "uncompetitive", "noncompetitive" and "mixed-type" only decides that a record states inhibition
  (`STATES_INHIBITION`, `experiments/extract_brenda_enzyme_regulation.py:91-93`). So design.md's Fable question 4
  ("Does BRENDA's held data say which?") is answered for the graph as built: not on the edge.
- *`RCPT_` reads the ligand twice under rows 5 and 8 together* (X7 (a)). `RCPT_<gene>` takes `member_of` from the
  receptor's protein and `activates` from the extracellular ligand (NTR:8-10). Row 8 calls the `member_of` factor
  "expression", but row 5 makes the protein's state amount x activity, and the protein's activity group already holds
  the same ligand through the OmniPath edge above. So the ligand enters `RCPT_` squared: a ligand change of -0.5 gives
  -0.750 and +1.0 gives +3.000, against -0.500 and +1.000 read once (X7 (a), e = 1). The decided sum adds the two paths
  instead, which is the same double reading at first order. The fix is structural (row 8's expression factor read from
  the amount group only, or `RCPT_` fed by `encodes`'s amount), and it needs no per-edge quantity.

**N3. Inventory case 4, receptor adaptation, has no row.** Design.md 2.3 lists cases 2, 3, 7, 9 and 10 as closed, and
the table has rows for 1, 5 and 6. Case 4 is "a product of states" by the study sheet's own line, "Desensitisation
scales a receptor's gain by its own occupancy, a product of states" (SS:370). It is the case that 9.118 keeps open
with "a slow adaptive state per receptor node driven by its integrated occupancy, read twice, once acute and once
adapted" (OD:238), and the case through which the owner's "integrator nodes" may have been meant (section 3.1). Under
the rule its natural form is a FACTOR on the receptor's activation set by a slow state, the multiplicative integrator
of math.md 5.3, which "At u = -1 ... has no fixed point" (math.md 5.3; FM's table holds it, Q17): a complete block of the receptor cannot be
adapted away in that form, while the additive form adapts it "with z = -1, exactly at the floor" (math.md 5.3). Which
form, and whether exact adaptation is wanted at all at a steady-state readout (prior C5), is open; no check here.

**N4. Any-member sets: the study sheet says maximum, design.md row 7b keeps the sum.**
- SS:369: "An all-members complex is a minimum and an any-member one a maximum; a weighted sum is neither".
- `experiments/measure_complex_conjunction_semantics.py:7-8`: "For a set that is close to right: k interchangeable
  members, one gone, a fraction of the pool gone".
- Row 7b follows the second without naming the first. The two repository texts disagree, and which is physiological
  **needs a Fable pass**. The maximum was not among the candidates of math.md or design.md. It has the minimum's defect
  at rest (FM1): one member lost gives no first-order change at all, D(-1, 0) = 0, against the decided share sum's -0.5
  (X9). So it is not first-order neutral, and S0's near-rest result does not hold at a max node.
- CM:133-134's alternative pair is already a maximum on expression ("the two count as one member whose raw expression
  is the larger of theirs"). FD2's OR group inside an ALL-OF is that maximum on the state, if the max is chosen.

**N5. A complex target's input convention was made for the sum** (X10). "A complex target's magnitude 1 is spread over
its subunits' nodes" (`mechanistic_pathway_learning/perturbation/map_drug_targets_to_graph_nodes.py:29`). Seeded as
factors (row 13) and read by row 7's ALL-OF at the complex, a blocker of magnitude 1 spread over k subunits gives
-1/k under the minimum (as under the decided share sum) and (1 - 1/k)^k - 1 under the product: -0.750, -0.704, -0.672
and -0.656 at k = 2, 3, 5 and 8. A single subunit seeded at -1 gives -1.000 under either. So the reading of a
complex-targeting [compound] under row 7 depends on a seeding rule no row states. Where the seed should go (one subunit,
every subunit at the full magnitude, or the entity) **needs a Fable pass** per target class, and is chosen per
[compound]-target pair as now, so it adds no new per-edge quantity beyond what the mechanism table holds.

**N6. Calcium store content would be a factor of release twice.** Row 4 left open "store content times opening, if
the store is a `substrate_of` participant of its release reaction (not established here)" (design.md 1.2 and 8). Row
9.75 establishes it: the ruling made store pools and routed "the luminal side of the nine reactions above" to them
(OD:195). So row 2 makes the store a substrate FACTOR of release. The same row added "a store driving-force multiplier
... w = max(0, 1 + s x store deviation) on the reactions that draw on the store", "off until registered" (OD:195;
LRE:400-406). If both were on, the store change would be read twice: a store at -0.5 gives a release factor of 0.500
from row 2 and 0.250 with the multiplier as well, and at +0.5 gives 1.500 and 2.250 (X11, e = 1, s = 1). The building
commit has to retire the multiplier or exclude the store from row 2. LRE:405-406's "which a linear propagation cannot
carry" becomes stale under row 2.

**N7. Voltage gating enters a factor group as a linear message in millivolts.** Row 4 keeps "`voltage_gates` ... its
decided linear message (VM_c is in mV)". The edge's weight is 1 (`add_edge(..., weight: float = 1.0, ...)`,
RI:502; the gating edge at RI:871). In a regulation group 1 + g dV, a hyperpolarisation large enough against the shared
gain makes the group negative: at 0.05 per mV, -0.250 at -25 mV; at 0.02 per mV, -0.200 at -60 mV (X1 (c)). With a
node-level floor only, a negative group times another negative group reads as a partial loss (N8). A bounded gating
map would need a half-activation voltage and a slope per pore class, which would be per-node constants if sourced per
pore reaction (it meets (i); under (ii) it is per node, not per edge, since a pore reaction has one `voltage_gates`
in-edge). Which map **needs a Fable pass**.

**N8. A group can go below zero, and the node floor cannot see it** (X1 (a)). Every product row assumes non-negative
groups (math.md 5.1: "Products of non-negative factors keep y >= -1 automatically"). But SUM groups with negative
weights can fall below zero: an inhibitory message at w = -1, fallback e = 0.8 and source +4 gives a group of -0.778.
- One such group: y = -1.778, clipped to -1 by 37f (2).
- Two such groups in one product: y = -0.395, a partial loss, which the node floor does not touch.
- Three: -1.470, clipped.
So the parity of the number of negative groups decides the reading. A floor on each group, max(0, A_g), gives -1 in
every case. FM's Q15 found the single-factor version (w <= 1); this is the group version, and it applies to rows 4 and
5's regulation and activity groups, row 7b's sets and row 9's genes, wherever the decided negative weights sit inside a
group that is then multiplied. The group floor is an operator choice per group, not a quantity, so it meets (i) and
(ii). It is the same physiological claim as 37f (2), "activity not being able to fall below zero" (PR:3134), applied
to each factor that is an activity.

**N9. `targets` edges into metabolites with a negative sign have no row.** Targets that are "metals, small molecules,
lipids and oligosaccharides" are placed on "the Human-GEM metabolites ..., every compartment of each" (MDT:13-14), and
"an inhibitor, antagonist or blocker is a negative sign on the target nodes" (MDT:3-4). Row 13 covers only a positive
seed on a metabolite ("exogenous supply ... as a production flux"). A negative seed on a pool is neither a production
flux nor a factor. If row 10 makes the pool a balance, its form (a consumption flux, or a SITE like `sequesters`
taking a free fraction) is unassigned. Not checked; **needs a Fable pass** for which applies.

**N10. Nodes absent in a class.** In the decided round the presence mask zeroes a node's deviation (item 42 (1)'s P).
Under a product an absent input's factor is then 1, "unchanged", not 0, "absent". A fractional deviation is undefined
where the resting level is zero, and the rule needs a statement of what an absent input contributes to a product or an
ALL-OF. Not checked.

## 2. Candidate operators and operator details not considered

**P1. Hill factors (cooperativity).** 37f (1) registers "soft (Michaelis-Menten or Hill)" (PR:3132-3133), and 37e
registers that "A ligand-gated population's Hill coefficient is sourced and not assumed to be 1" (PR:3094-3096). The
passes treated Hill only as the map's form (O2, FD9's R4, FD22). As a factor it breaks three of their results
(derived here, X2; normalised Hill factor with resting occupancy theta):
- *The log-coordinate bound.* math.md 3.2 and FM2 rest on each factor having log-slope in (0, 1]. A Hill factor's
  log-slope reaches n: 2.0000 at n = 2 and 3.0000 at n = 3, against 0.9997 at n = 1 (X2). So "1 per factor" holds for
  Michaelis-Menten factors only, and a node's log-row sum can reach the sum of its factors' n.
- *FM8's recovery of the constant from W.* A Michaelis-Menten factor has W = e in (0, 1]. A Hill factor's slope at
  rest is n(1 - theta): 1.6 at n = 2, theta = 0.2. No Michaelis-Menten factor reaches it; the best over e in (0, 1] is
  e = 1.000 with a largest error of 0.551 on [-1, 3] (X2). So e := W fails wherever a sourced elasticity exceeds 1.
- *A per-node n cannot serve two regulators of different cooperativity.* With n read per node (37e's grain), theta is
  recovered from W as 1 - W/n. A node with one n = 1 and one n = 2 input (resting theta 0.3) has errors 0.415 and 2.546
  at a shared n = 1.5; at n = 1 the n = 2 edge has no admissible theta (X2). So where regulators of one node differ in
  cooperativity, n is a per-edge quantity: it meets (i) if sourced, and fails (ii). This is the clearest case in which
  the rule needs a per-edge quantity after all (section 6).

**P2. Inhibitors steeper than -1.** Row 4's inhibitory factor 1/(1 + theta x) has slope -theta at rest, and FM8 reads
s_j = -W_j. For a sourced W = -1.5 the pole lies at x = -0.667, inside the domain: the factor is +10.000 at x = -0.6
(X2). So the recovery needs |W| < 1, and a steeper inhibition needs a Hill exponent (P1) or another form.

**P3. A maximum for any-member sets** (N4; X9). Not a candidate in math.md or design.md, though SS:369 names it.

**P4. Non-monotone factors.**
- *The pH gate as a factor in a loop* (row 15; X13b, test values: Gaussian width 0.5, the proton node moving one for
  one with the gated reaction's flux). The factor's slope changes sign with the state, so the loop's sign does too:
  - with the resting pH at the optimum, an input of +0.4 gives two fixed points, -0.7988 (round slope 2.42, unstable)
    and +0.3206 (round slope -0.42);
  - an input of -0.4 gives no interior fixed point: moving away from the optimum lowers activity, which moves pH
    further away, down to the floor;
  - with the resting pH 0.3 units off the optimum, rest itself has round slope -1.04, so the undamped round (step 1)
    does not settle at rest. The repository's ramp prototype refuses it ("does not settle on the rest state at exposure
    0 (growth rate 1.04231)"), while the flow at rest is stable and a ramp at step 0.05 settles on every level.
  So the one non-monotone factor already registered (37f (6)) brings folds, a collapse to the floor and a step-dependent
  reading, as products do. Whether any gated reaction's own protons move its compartment's pH this much **needs a Fable
  pass**.
- *Substrate inhibition*, the prior A2's shape (y = x - x^2). Not a candidate anywhere. A factor of that shape needs an
  inhibition constant per substrate edge: it meets (i) if sourced and fails (ii). A2 stays open.

**P5. Division by a state.** The rule divides through the inhibitory factor and the SITE denominator. A pure ratio of
two states, 1/(1 + x), is the theta = 1 limit of the inhibitory factor, excluded by e in (0, 1] (it is singular at a
complete loss of the divisor). Whether any relation is a ratio of two node states (for example whether `redox_capacity`
reads a pool's level or the ratio of its reduced to its oxidised form, `redox_pools.py:24-25`) **needs a Fable pass**;
none of the passes asked it.

**P6. A floor per group** (N8). An operator detail every product row needs, and none states.

**P7. Where the shared gain sits in a factor** (X1 (b)). The decided round multiplies messages by the relation's gain,
"h = P(sum_r gain_r S_r h + u)" (PR:4123-4124). In a factor that placement fails once a gain passes 1, which 37f (5)
allows by removing the 0.9 clamp and O3 leaves open:
- at g = 1.5 and a complete loss of the source, the factor is -0.500 with g as a multiplier, -2.000 with g inside a
  Michaelis-Menten map of e = 0.5, and 0.000 with g as an exponent (math.md's M17);
- two such factors give y = -0.750 with g as a multiplier, a partial loss, and three give -1.125, clipped.
- The seed is the same: occupancy 0.9 times an entry gain of 1.3 gives a factor of -0.170 (X1 (b')). The entry gain
  is "one positive gain per channel for each entry relation" (LRE:97-99), and the input weight is learned per channel
  (LRE:1106-1107).
So every factor row must say where its relation's gain and the entry gain sit; only the exponent keeps the floor. A
placement per relation form meets (i) and (ii). FD9's R2 raised the same question for the headroom; it bears on every
factor.

**P8. A soft minimum has registered reasons in the owner's words.** design.md 4.6 lists a soft minimum as "a numerical
choice" needing "its own reason". Two registered sentences give the reason the owner already accepted for neighbouring
choices: 37f (1)'s saturation is soft "so that a chain of saturated steps keeps a nonzero gradient" (PR:3132-3133), and
37g's bounded transform is preferred because "vanishing better than dead gradients" (PR:3171-3172). A hard minimum gives
the non-limiting members dead gradients (Z12). Whether those reasons extend to row 7's minimum is the owner's to say;
design.md did not cite them.

## 3. Interactions with the two acceptances

**I1. "Integrator nodes" has a third referent in the repository, which the passes did not find.** `repo_map.md` 7 (3)
searched for "integrator" and found two records. A search for "integral" and "integrated" finds the study sheet's case
4 and the exploration queue:
- "integral feedback gives perfect adaptation" (SS:370), in the row on receptor adaptation;
- "a slow per-node gain driven by integrated occupancy and read in a second, adapted pass" (EQ:833-834);
- 9.118's "slow adaptive state per receptor node driven by its integrated occupancy" (OD:238).
So the owner's "no saturation at integrator nodes" can be read three ways: the prior S15 device (a loop of gain one,
design.md 5.3 (a)), a pool with every sink in the graph (design.md's reading (b)), or the adaptive state of 9.118 at
receptor nodes (not considered). They differ in which nodes lose saturation: none of the second kind is a receptor, and
none of the third is a metabolite. The draft row's definition (FD27) should not be recorded before the owner says which
they meant. This is a question for the owner, not a Fable pass.

**I2. Ion pools under the ruled item 37 construction may already carry their pumps' restoring response.** Design.md's
reading (b) types integrator candidates as metabolite-kind nodes, "which includes the ion pools". The ruled 9.129 (1)
weight on a cytosolic pool's edge into `VM_c` uses "S_i ... the pump-clamped pool sensitivity, d ln[ion]_i per uA/cm2
of sustained current" (MP:265-266). If those pools were made row 10 balances with every sink in the graph, the pumps'
response would act once through the pump reactions' `changes_ion_pool` edges and once through S_i. Whether pump
reactions reach these pools in the built graph was not traced here (v5 is not on disk). The pools' typing under row 10
should wait on that, and on whether the pool node's state is a concentration change or a sustained current under
9.129 (1), which FM7's Nernst log map also assumes.

**I3. Per-edge saturation gives the round a pole below the floor, and the root-finder reports a root beyond it as
settled** (X6b). A Michaelis-Menten edge map has its pole at x = -1/(1 - e), below -1. On Z4's sum-form pool (lambda
0.1, e 0.2, production -0.5, enzyme +0.4), the repository's `anderson_by_column` (RF:184-246) converges to the
spurious root -12.112486 with memory 0, 3, 5 and 10, and reports every column settled; the root in the domain is
-0.887514. Its iterates pass the pole (-1.25), reaching -25.763. RF's solve has no domain test (RF:184-246 mixes the
map's values with least-squares coefficients and projects nothing). With 37f (2)'s floor applied as a clip inside the
round, the plain iteration does not settle in 500 evaluations (it ends at (+4.000, -1.000)), and memory 5 reaches
-0.887514. So:
- this needs only the accepted per-edge saturation, not the operators: any node a negative-weight SUM can push below
  -1 is exposed;
- "settled" is not enough. The solve needs a domain test on what it returns (every state at least -1), or the floor
  inside the round, which is O10 (the owner's: asymptote, exact edge value, or clip);
- design.md's log-coordinate balance avoids it at pools, but SUM groups elsewhere keep the risk.
In X6 (S2 near a complete loss, seeds -0.9 to -0.995) Anderson's iterates stayed in the domain; the risk is the steep
negative loop, not the loss itself.

**I4. The bottleneck inside the loop undoes S2's closure** (X3). 37f (6) registers "the bottleneck and the pH ceiling
inside the loop" (PR:3139-3140), with b's place open (prior O5). design.md 2.1 says S2 is "Closed at the reaction"
(-1 exactly), and 2.2 says b's place "is not an operator of this rule". On the S2 toy (lambda 0.3, e 0.9, catalyst
seeded -1 as a factor), the reaction reads:
- -1.0000 with no bottleneck;
- -0.4000 with b = 0.4 times the node's deviation, or b on the activity ((1 + y) = b prod + (1 - b));
- -0.3356 with b on every message;
- -0.2745 with b on the seed only.
So every closure that rests on a factor of 0 (S2, row 7's complexes, row 13's seeds, case 9's "no effect alone") holds
only for a placement of b that none of the four tested is. design.md and the draft row should state the dependency on
O5. Which placement is physiological **needs a Fable pass** (prior section 4 already lists O5).

**I5. Reading (ii) with the weights as they are held** (X14). FD8 and FM8 disagree in framing. The as-decided design
holds the `weight` column, but its value is 1 "for every edge but the driving-force edges" and the `targets`
magnitudes (RI:506-507; ED:688-692, per FD8). FM8's recovery, e := W at a FACTOR, needs "the weights the as-decided
design already holds per edge (`edge_weight`), at their physiological values". Those values are not held: they are
prior O4, open. So:
- under strict (ii), with O4 unruled, W = w e = e, and every factor edge of a relation has its relation's fallback e as
  its slope at rest (X14). The operators run, but no per-edge elasticity enters;
- under (i), with sourced per-edge weights (O4), FM8 holds and the slopes are per edge.
FD8's correction ("physiological shares are per-edge values (O4)") is the right reading under (ii); FM8's "no new
per-edge quantity" holds only after O4 is ruled, and then O4 is what adds the per-edge numbers, not the operators.

**I6. With the accepted saturation, a pool with no steady state, or a loop with none, has no prediction in the
repository's ramp.** design.md 4.1 says a rule is owed. The prototype already decides it by refusal: "a level that
neither settles nor shows a cycle within the caps (UNRESOLVED) has no reading, so read_symptom_peaks refuses a ramp
that holds one" (ER:80-81). X5 (a) runs FM4's loop through it: the product round settles on levels 0.1 to 0.6 (up to
+15.0) and is unresolved from 0.7 on (its states pass 1e20, then nan), so the whole ramp is refused; the decided sum
settles on every level (+0.238 to +1.667). A refused ramp means the perturbation has no prediction at all, which in a
training run either drops the row or stops the run. That is the default the owed rule replaces; it is the owner's.

**I7. A balance cannot be applied to the class copies of a shared pool** (X8). The extracellular pool is one state per
class, averaged with equal weights after each step (`.mean(dim=2`, LRE:1881-1887; prior A5). If row 10 at lambda = 0
is applied to each class's copy, a copy whose class produces but does not consume has no rest state: with production
shares 0.9 and 0.1 and consumption shares 0.1 and 0.9 in classes A and B, the copies are out of balance at rest by
+0.80 and -0.80. One pooled balance gives -0.4500 when class A's production halves. So an integrator pool shared
between classes needs one pooled node, which is prior A5's addition (turnover weights) in another form, and the typed
test of design.md 5.3 (b) should leave shared extracellular pools out until it is settled.

## 4. Numerical risks, tested here

**R1. A rising factor can push a negative loop into oscillation, but only where the loop's factor edges are linear**
(X4, X4b; FM4's "oscillation counterpart ... argued, not computed"). A three-node negative ring, loop slope -6.0 at
rest (below the equal-rate threshold of 8), through a product node whose other factor rises with an activator u_A:
- with the inhibitory edge a Michaelis-Menten factor 1/(1 + 0.75 y3), the ring stays stable up to u_A = 2.0 (largest
  real part of J - I from -0.0911 to -0.1707): the rise lifts y3, and the factor's slope falls faster than (1 + F)
  rises;
- with the inhibitory edge linear (e = 1, group floor at 0), the product crosses the threshold at u_A = 1.0 (factor
  1.333, loop slope -8.009, largest real part +0.0004), while the decided sum of the same edges stays at -0.0911.
So FM4's counterpart holds for loops whose edges carry no binding step (9.81 note (3)'s linear list), and an
oscillating level is then read at its midrange (prior C3).

**R2. The undamped round refuses rests that the flow calls stable, more often under products** (X4b, X13b). The ramp
prototype at step 1, the undamped round the owner ruled, refuses the ring's rest ("growth rate 1.89853") and the pH
loop's rest at a 0.3 offset ("1.04231"), both continuous-time stable. The ring's relaxation moduli are 1.82 at step 1;
at step 0.05 they are 0.9986 at rest and 1.0023 at u_A = 0.6, where the flow is still stable (real part -0.026). So
the reading depends on the step, which is prior C3 and O9 and item 40 (4)'s "(4)'s stability test, once built, reads
the continuous-time condition" (PR:4042-4044). Products raise loop slopes (R1, FM4), so this becomes more frequent.
At step 0.05 the prototype left every level of the ring's ramp unresolved, which was not explained here (section 7).

**R3. Collapse is reached on the branch from rest at moderate losses, and for a gene with no fold flag** (X5 (b), X5c).
On M10's network (node 1 requires nodes 2 and 3, both require node 1, e = 0.5), with the repository's ramp prototype:
- a [compound] ramp to -0.6 on node 2's input: the product settles to level 0.5 (node 1 at -0.444) and jumps to the
  all -1 collapse at level 0.6 (input -0.36), with the fold flagged; at a full input of -0.95 it jumps at level 0.4
  (input -0.38). The decided sum of the same maps with the floor as a clip jumps earlier, at levels 0.3 and 0.2 (FM3);
- as a gene loss, solved at the full level from rest (item 40's "no ramp"): the product settles in the interior at
  -0.30 (-0.444, -0.500, -0.286) and in collapse at -0.40, -0.60 and -0.95; the clipped sum collapses already at -0.30.
  No fold test runs for a gene, since it has one level.
design.md 4.2 reads collapse as entering "only through a fold on the ramp". In this loop a loss of about 40 per cent of
one input is enough, and a gene reaches it with no flag. Whether the graph holds such loops is design.md's Fable
question 12.

**R4. Every `binds` pair becomes a positive two-cycle whose gain grows with both partners' amounts** (X7 (b)).
`binds` edges "are added in both directions" (BPG:21-22), and the v4 graph held "31,177" of them (history, quoted in
`repo_map.md` 1b from GS:28). Under row 5's amount x activity, the pair's loop gain at the fixed point is
(1 + a)^2 (g e)^2. With g = 0.9, the largest value the current `binds` transform allows (`maximum_gain` times tanh,
LRE:1302-1307, while the clamp stands), and e = 1:
- both amounts +0.10: loop gain 0.980, settles at +10.0 each;
- both amounts +0.12: loop gain 1.016, no fixed point (the round passes 1e8 at round 1,971).
With e = 0.5 both settle (+0.183, +0.220). The decided sum adds amount and activity, so its loop gain does not depend
on the amounts. 37f owes "a count of positive-feedback cycles" before the build (PR:3153-3155); under the product rule
that count has to include binds pairs and every cycle through an amount x activity node, with the amount factors'
range, not only cycles whose sign is positive at rest. Whether protein-protein `binds` edges take a saturation
constant (9.81 note (3) speaks of a [compound]'s `binds`) is open.

**R5. Spurious roots beyond the pole** (X6b), in section 3 as I3.

**What was not tested.** Randomly typed networks of realistic size; the count of fixed points on any built graph;
training-time gradients at collapse or at a minimum's tie; Anderson mixing on product networks of more than three
nodes.

## 5. Registered sentences, code and tests the passes did not read

**Sentences that bear on the rule** (each read at its line here):

| Where | What it says | Bears on |
| --- | --- | --- |
| SS:369 | "An all-members complex is a minimum and an any-member one a maximum; a weighted sum is neither" | row 7b (N4, P3) |
| SS:370 | "Desensitisation scales a receptor's gain by its own occupancy, a product of states"; "integral feedback gives perfect adaptation" | case 4 has no row (N3); the integrator referent (I1) |
| EQ:833-834; OD:238 | "a slow per-node gain driven by integrated occupancy"; "slow adaptive state per receptor node driven by its integrated occupancy" | I1 |
| OD:195 (9.75) | "the luminal side of the nine reactions above routed to them"; "w = max(0, 1 + s x store deviation)"; "off until registered" | N6 |
| `brenda_enzyme_regulation.py:43-44` | "cofactor_of is positive because an enzyme without its cofactor does not turn over" | N1 |
| `extract_brenda_enzyme_regulation.py:91-93` | inhibition types matched only to detect a statement of inhibition | N2 |
| MDT:3-4, 13-14, 29 | negative signs for inhibitors; targets on metabolites in every compartment; "A complex target's magnitude 1 is spread over its subunits' nodes" | N9, N5 |
| BPG:25-29 | metabolite edges "to the receptor or enzyme node, so dopamine reaches DRD1-5"; "every edge, binds included, runs metabolite -> gene only" | N2 |
| PR:3132-3133; PR:3171-3172 | 37f (1)'s soft form "so that a chain of saturated steps keeps a nonzero gradient"; 37g's "vanishing better than dead gradients" | P8 |
| PR:3094-3096 | "A ligand-gated population's Hill coefficient is sourced and not assumed to be 1" | P1 (read by FD9 for the headroom only) |
| PR:3153-3155 | "a count of positive-feedback cycles ... come before the build" | its meaning changes under products (R4) |
| MP:265-266 | "S_i is the pump-clamped pool sensitivity" | I2 |
| ER:80-81 | an UNRESOLVED level "has no reading, so read_symptom_peaks refuses a ramp that holds one" | I6 |
| RF:184-246 | Anderson mixing with no domain test | I3 |

**A test that encodes the sum, not listed by design.md 3.** `tests/test_combined_perturbations.py:102-113`,
`test_a_node_two_parts_seed_carries_the_sum_of_their_signed_magnitudes`, asserts the built rule of
`experiments/build_combined_perturbations.py:99-100`. Under rows 13 and 14 its cases change (X12):
- "opposite", (+1.0, -0.25): 0.750 summed, 0.500 as factors;
- "cancelling", (+1.0, -1.0): 0.000 summed, "an input of nothing" (line 112), and -1.000 as factors, the gene loss
  removing the target the activator acts on;
- "both inhibit", (-0.5, -0.25): -0.750 summed, -0.625 as factors.
`tests/test_linear_response_root_finder.py:320` ("the response is their sum") leaves with `forward_cone`.

**Comments that would go stale, to add to design.md 3.5:**
- `experiments/build_combined_perturbations.py:99-100` ("the node then carries the sum of their signed magnitudes");
- LRE:405-406 ("the interaction of channel opening with store content, which a linear propagation cannot carry"),
  and the reasoning in `mechanistic_pathway_learning/graph/calcium_stores.py` (not read here);
- `experiments/measure_complex_conjunction_semantics.py:5-8` ("both encoders aggregate a node's incoming edges
  additively");
- SS:369's "a live difference between the two registered encoders": if row 7's minimum enters the tested model, the
  robustness model (`robustness_models`, RR, the message-passing encoder with `conjunction_aggregation = "minimum"`)
  stops differing on complexes. That is a relation to record with row 7, for the owner.

## 6. What would make the rule need a per-edge quantity after all

The passes found none hidden in their own claims except FM's two (FM, section 4). These are the further cases.

| Item | What it needs | Grain | (i) no new learned per-edge parameter | (ii) no new per-edge quantity of any kind |
| --- | --- | --- | --- | --- |
| Regulators of one node with different cooperativity (P1) | a Hill coefficient per regulator edge | per edge | meets if sourced and fixed; fails if learned per edge | **fails** |
| An inhibition steeper than -1 at rest (P2) | a Hill coefficient, or another form, per edge | per edge | meets if sourced | **fails** |
| Substrate inhibition (P4) | an inhibition constant per substrate edge | per edge | meets if sourced | **fails** |
| A competitive SITE (N2, FD1) | a same-site annotation per pair, and both in-edges at one node (possible at a receptor protein, not for BRENDA's regulators) | per pair | meets if sourced | **fails** strictly |
| Physiological elasticities at factor edges (I5) | the `weight` column's values (prior O4) | per edge | meets (sourced) | **fails** unless O4 is ruled; with weights at 1 a factor's slope is its relation's e (X14) |
| A gating map for `voltage_gates` (N7) | a half-activation voltage and slope per pore reaction | per node (one `voltage_gates` in-edge per pore) | meets | meets |
| A complex target's seeding rule (N5) | where a [compound]'s magnitude goes among the subunits | per [compound]-target pair, held in the mechanism table | meets | meets (held) |
| A group floor, the gain's placement, a maximum for sets, `cofactor_of` as a FACTOR (N8, P7, P3, N1) | a form per relation type or node kind | per type | meets | meets |
| The integrator referent (I1) | a node kind or flag | per node | meets | meets |

So under reading (i) nothing found here forces a learned per-edge parameter, unless someone proposes to learn a Hill
coefficient, an inhibition constant or a site annotation edge by edge; none of the passes did. Under reading (ii), the
rule as designed already needs per-edge values in three places the passes named (route membership, a site annotation,
a pore's conductance split) and the four above that they did not: per-edge cooperativity, steep inhibitors, substrate
inhibition and, unless O4 is ruled separately, the elasticities themselves.

## 7. Open: not run, not established, and for whom

**Not established here.**
- Why the ramp prototype at step 0.05 left every level of X4b's ring unresolved, including levels at which the flow
  is stable and the step's modulus is below 1 (0.9986 at rest). Not explained; the levels' kinds are recorded in the
  output. The finding R1 rests on the eigenvalues, not on that ramp.
- Every count on the v5 graph, which is not on disk: `cofactor_of` edges, receptors with an OmniPath ligand edge,
  `binds` pairs, nodes with regulators of different cooperativity, complex targets by subunit count, and pump
  reactions on the cytosolic ion pools.
- `mechanistic_pathway_learning/graph/calcium_stores.py` was not read (N6 rests on OD:195 and LRE:400-406).
- What the presence mask should contribute to a product (N10).
- The oscillation counterpart with Michaelis-Menten factors beyond u_A = 2 and on other loops (R1 found no crossing in
  the one tested).

**Needs a Fable pass** (none answered here):
1. Whether every `cofactor_of` edge is obligatory for its enzyme (N1).
2. Which receptors' endogenous ligands reach the receptor protein, and whether a [compound] competes there (N2).
3. Whether a BRENDA inhibitor competes with a substrate of a given reaction, and how that could be placed (N2).
4. For any-member sets: maximum or sum (N4).
5. For complex targets: whether a [compound]'s effect is on one subunit, every subunit or the assembly (N5).
6. Which map voltage gating follows at a pore reaction (N7).
7. Which regulators act cooperatively, with which coefficients, and whether two regulators of one node differ (P1, P2).
8. Whether any gated reaction's own protons move its compartment's pH enough to close a loop through the gate (P4).
9. Whether `redox_capacity` reads a pool's level or a ratio (P5).
10. Whether a negative `targets` seed on a metabolite pool is a consumption flux or a free fraction (N9).
11. Receptor adaptation (case 4): multiplicative or additive, and exact or partial (N3; 9.118's passes).

**For the owner** (none ruled here):
1. Which nodes "integrator nodes" meant: the gain-one loop, a pool with every sink in the graph, or 9.118's adaptive
   receptor state (I1). The draft row's definition waits on this.
2. Whether 37f (2)'s floor applies to each factor group as well as to the node (N8), and where a relation's gain and
   the entry gain sit in a factor (P7).
3. Where the bottleneck sits inside the loop (O5), now that the closures of S2, complexes and seeds depend on it (I4).
4. How the floor is enforced (O10), now that the root-finder returns roots beyond the edge maps' poles as settled (I3).
5. Whether 37f (1)'s and 37g's gradient reasons extend to a minimum (P8).
6. Whether the 9.75 store multiplier is retired if row 2 is built (N6).
7. What a refused ramp means for a perturbation's row in training (I6), as the rule design.md 4.1 says is owed.
8. Whether row 7's minimum should enter the tested model given that the robustness model already uses one (section 5).

## 8. Checks run

`completeness_checks.py`, run with `python -I -B` (so no bytecode was written into the worktree), exit 0, output
`completeness_checks_output.txt`. X5, X5c and X4b call the repository's `run_exposure_ramp`
(`mechanistic_pathway_learning/models/exposure_ramp.py`), and X6 and X6b its `anderson_by_column` and `settled_by_node`
(`mechanistic_pathway_learning/models/root_finder.py`), imported from the worktree at `666599cc` with torch 2.15.0 in
float64. `git status --short` in the worktree is empty after every run.

| Id | What it checks |
| --- | --- |
| X1 | (a) negative SUM groups in a product, node floor against group floor; (b) a gain of 1.5 as multiplier, inside the map, as exponent; (b') the seed with an entry gain; (c) `voltage_gates` in mV in a group |
| X2 | Hill factors: slope at rest, largest log-slope, best Michaelis-Menten fit, one per-node n for two regulators, inhibitor poles |
| X3 | S2 under the rule with the bottleneck b = 0.4 in four places |
| X4, X4b | three-node negative ring through a product node: Michaelis-Menten and linear inhibitory factor; eigenvalues; relaxation moduli at steps 1, 0.05 and 0.01; the ramp prototype |
| X5 | the ramp prototype on FM4's loop (product and sum) and on M10's network (product and clipped sum) |
| X5c | M10 as a gene loss, solved from rest |
| X6, X6b | the root-finder on S2 near a complete loss, on a log balance, and on Z4's sum-form pool at lambda 0.1, with and without the floor as a clip |
| X7 | the ligand read twice at `RCPT_`; `binds` pairs under amount x activity |
| X8 | a shared pool as one balance against per-class copies |
| X9 | a maximum's first-order response at rest |
| X10 | a complex target's magnitude spread over k subunits under ALL-OF |
| X11 | store content read by row 2 and by 9.75's multiplier |
| X12 | the combined-perturbation test's cases as factors |
| X13, X13b | the pH factor in a loop: fixed points, slopes, the ramp prototype |
| X14 | factor slopes at rest under strict (ii) with the held weights |

Citation check: `completeness_cites.py` (run with `python -I -B`, output `completeness_cites_output.txt`) looks for
each of the 47 repository quotations new in this report at its cited lines exactly: 47 of 47 are there. Quotations
taken over from the other reports were checked by their own passes (FD29, FM section 6). Repository reads are logged
step by step in `completeness.progress.md`.
