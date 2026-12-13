# Adversarial check of the settle-point inventory and definition

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> **What this is.** The adversarial check of the inventory (`settle_point_as_built_2026-12-08.md`) and the definition
> (`settle_point_as_built_2026-12-08_definition.md`), one of five passes of the session's answer to the owner's
> settle-point worry of 8 December 2026; the filing note of `settle_point_as_built_2026-12-08.md` says what the five
> are, what the owner answered, and where each scratch name is filed.
>
> **Model.** Opus 5.5, not Fable. It calls itself a reading of the repository with mathematics derived in it, not
> research: no literature or web page was read, nothing physiological is asserted from memory, and what would need the
> literature is marked "needs a Fable pass". It is flagged here as work done on Opus, under CLAUDE.md ("Models"): a
> physiological claim in it, or a reading of it for a decision, is rechecked by a Fable pass before it is relied on.
>
> **Finished.** Yes (its log, step 15).
>
> **Checked in turn.** No pass checked this check. The as-decided analysis of the same night reused what it withdrew
> (`settle_point_as_decided_2026-12-08.check_completeness.md`, its scope), and the session's comment corrections
> (`settle_point_as_built_2026-12-08/apply/contraction_comments.py`) act on its section 3.2 and 3.4.
>
> **The worktree.** Its section 6 records uncommitted edits another process made in the worktree while it ran (21:35 to
> 21:36 UTC); its line numbers are those of `b2e857f7`.
>
> **Paths.** Names of the session's scratch directory in it (`settle_point_1208/`, "this scratch folder", `/tmp/...`)
> name its working copy, which is not kept; the filing note of `settle_point_as_built_2026-12-08.md` gives the filed
> name of each. The repository read is the session's worktree `.claude/worktrees/record-answers-1208` at the commits its
> header names (`b2e857f7` and `a40bc539` are on `main`; `7aa58713` is on no origin branch).

Written 8 December 2026 on Opus 5.5, not Fable. This is a reading of the repository plus mathematics derived here, not
research: no literature was searched or read, and nothing physiological is asserted. Worktree `record-answers-1208` at
HEAD `b2e857f7`; `git status` empty at the start, and this pass edited nothing (section 6 names edits another process made meanwhile). Verdicts are holds / partly / refuted, defaulting to refuted
where the evidence does not hold. Numbers marked "checked" were recomputed with numpy/scipy here.

Abbreviations as in the inventory (`OD`, `PR`, `SS`, `NI`, `EQ`, `LRE`, `CE`, `RP`, `FP`), plus `RF`
(`mechanistic_pathway_learning/models/root_finder.py`) and `ER` (`mechanistic_pathway_learning/models/exposure_ramp.py`).

## 1. Citations

About 230 quoted path:line citations were checked by script (`tools/qcheck.py` with the spec files in
`tools/`, all in this scratch folder) and by reading. **Every quotation exists and says what it is cited for.** The
only defects are small line drifts and paraphrases. None changes a claim:

- LRE:352-353 is 353-354; LRE:354-356 is 355-356; LRE:347-348 is 346-347.
- PR:1339 is 1338-1339; PR:4004 is 4003-4004; PR:3146 is 3146-3147.
- "labels not being dose-resolved" is PR:3367-3369 only, not also PR:4014-4016.
- PR:2216 reads "(5 - 1) / 6".
- PR:1337-1338 says "steady state", not "equilibrium".
- "Count 5" is the inventory's label. PR:3153-3154 reads "Decision 9.81's four counts, a count of positive-feedback
  cycles".
- EQ "2 h" sets are at 389-393. The quote "a first-order (linear) response cannot show it" is at EQ:270-271.
- EQ:424 reads "none of which has a decision id yet".
- The PAM quotation is SS:368. NI:24 states the same case in other words.
- FP:37 reads "nothing in the repository tests it".
- OD:271 (9.161) says the planted generator gives "every edge ... the same gain". The inventory's "one gain per edge"
  is ambiguous wording of that.

## 2. Inventory: verdicts

| # | claim | verdict |
| --- | --- | --- |
| I1 | (a) linearisation can flip sign and ranking, and survives perfect parameters | **holds**, but only after the argument is strengthened (2.1) |
| I2 | (b1) one gain per relation; "No OD justification found"; "the only reason found is a parameter budget" | **partly**: no general OD justification, but OD 9.80 and 9.135 bear on it and were missed (2.2) |
| I3 | (b2) the built model cannot have a path gain above 0.9 or a downstream node larger than its seed | **partly**: true only in a fixed common unit, which the built model lacks; the loop-gain and seed bounds hold (2.3) |
| I4 | (b3) "Sign: yes" via "5/10 - 1/2, exactly zero" against (5 - 1)/6 | **refuted as evidenced**: that pair is the `in_degree` arm against `total_in_degree`, not the built share against a sum (2.4) |
| I5 | (b4), (b5), (b6), (c1) to (c5) as recorded | **hold** (quotes found; the c^T J = 0 argument is correct) |
| I6 | (d1) the equal-rate test can misclassify, in both directions | **holds** (checked); but "no OD row" for equal rates is **refuted**, since OD:263 holds it (2.5) |
| I7 | (d2) to (d4), (e), (i), (l) as recorded | **hold** |
| I8 | (f) an integrator "makes I - J_Phi singular, and the steady states are not isolated" | **refuted** for integral feedback in a loop; true only for an open-loop integrator (2.6) |
| I9 | (g1) and (h): the 0.5 / 0.9 split "survives perfect parameters" | **partly**: the scalar example does not survive a best-fit gain; a network or saturating version does (2.7) |
| I10 | (j) numbers 0.673, 0.739 and 0.840; the linear mean is exact | **holds** (checked) |
| I11 | (k) "Not recorded as a family" | **holds** narrowly: FP:332 and SS:188 record pieces of it |
| I12 | Section 2: four choices without OD justification | **partly**: two of four need qualifying (2.2, 2.8) |
| I13 | Section 3: "No existing or planned check compares the settle point with a physiological steady state" | **partly**: a sign check against measured directions exists as code (2.9) |
| I14 | Section 3: the planted checks use the model's own linear class | **holds**: all five planted scripts import `truncated_linear_response` |
| I15 | Section 3: count 2 is the only measure of leaving [-1, H] | **holds** |
| I16 | Section 6 item 1: row 9.108's bottleneck sentence, and "the row's three-place argument loses one place" if it was wrong | **partly**: the sentence was wrong on 31 October, but the argument keeps its place (2.10) |
| I17 | Section 6 items 2 and 3 (EQ:402 against EQ:454; SS:191 against SS:228 and SS:371) | **hold** |
| I18 | "Rates do not move where a steady state lies" | **holds**: D(h)(Phi(h) - h) = 0 has the same roots for any invertible D(h) |

### 2.1 (a) Linearisation: holds, with a stronger argument (derived here, checked)

The inventory's examples set the slope at rest (e x) against the true map. "Perfect parameters" means the best gain
within the form, which need not be the slope at rest, so the examples alone do not show survival. The argument closes
like this:

- **Sign.** Route A runs through an MM edge with e = 0.2 at gain 1; route B is linear at -0.5. The true total is
  +0.083 at x = -0.5 and -0.5 at x = -1 (checked). Any linear model gives c x, which has one sign for every x < 0. So
  no gain gets both losses right once two loss sizes go through the same edges. In the built model sizes differ: an
  allele's magnitude is in (0, 1] (`allele_mechanisms.py:306-308`), and a compound's magnitude is 1 / (nodes under a
  target) (`map_drug_targets_to_graph_nodes.py:819`).
- **Ranking.** A runs through MM with e = 0.1; B is linear with gain b = 0.3.
  - The truth: on a loss (x = -1), A = -1 and B = -0.3, so A is more extreme. On a rise (x = +1), A = 0.0526 and
    B = 0.3, so B is larger.
  - A linear gain g_A makes A more extreme on the loss if and only if g_A > 0.3, and makes A larger on the rise under
    the same condition.
  - So the linear order is the same in both directions while the true order is opposite. One of the two orders is
    reversed for every g_A (checked).

  The inventory's two ranking examples use different B's, so taken alone they do not show this.
- **Caveat.** At x = -1 every MM edge gives exactly -1 whatever its e. A knockout entering one MM edge is therefore
  reproduced exactly by a shared secant gain of 1. The departure needs mixed sizes or directions, or propagation past
  the first edge.

### 2.2 (b1) One gain per relation: two OD rows and a design passage were missed

- **OD:200 (9.80).** It was ruled on 7 December 2026 as option (a). It weighs "per-edge strengths (668, or 668 C)"
  against a constrained shared gain for the coupling relations. Its stated cost is "which is little gradient for E
  parameters", and it records "Recorded exceptions the one shared gain per relation cannot represent".
- **OD:256 (9.135).** "The rule against per-node parameters does not bar a per-protein parameter, because its reason no
  longer holds (the owner: '... (also, there are already per-edge parameters for certain relationships per the
  physiology so that also breaks it)')".
- **`docs/experiment_design.md:174`.** Parameters are set "per edge type for propagation", and "Until 7 December 2026
  this sentence ruled out every per-node parameter as 'memorisation that cannot transfer to a held-out gene'. The
  owner withdrew that reason".
- **`docs/label_source_review.md` 21.2-21.3 (2141-2212).** This is a rank budget for the message-passing encoder's
  relation matrices from 2,468 pairs. It names the linear encoder's one gain per relation as "the floor"; it was not
  written as a reason for the linear encoder.

**Verdict.** The conclusion "no OD justification under the rule" stands, because 9.80 covers only the coupling
relations and 9.135 removed a reason rather than giving one. "The only reason found is a parameter budget" is
refuted. The per-edge parameters the owner mentions are:

- fixed data weights (decision 4.11, LRE:1183-1191);
- the edge gates of 9.57, which are built but not registered: "Without it (the registered model) nothing below
  changes" (LRE:774-776). Under `forward_cone` they are refused (LRE:948-949).

### 2.3 (b2) Amplification bounds depend on the unit (derived here)

In node units L, W_ij = l_i G_ij / l_j. From this:

1. A path gain s -> ... -> i is multiplied by l_i / l_s, so a unit choice absorbs it. For example, J = [[-1, 0], [k,
   -1]] with L = diag(1, 0.4 / k) gives W_21 = 0.4 (checked).
2. The product around a cycle does not depend on L.
3. A seed's own response x_s / v_s does not depend on L.

The built model's units are arbitrary: "The model's deviations are in arbitrary units set by the input magnitudes and
the gains" (LRE:1433-1434; SS:176). Definition 3.0 step 2 and 3.1 themselves allow a free L.

So the amplification row of definition 3.2 (d), and the inventory's "a path gain above 0.9; a downstream node larger
than its seed", are not departures of the built model. They become constraints only once the units are fixed: by row
9.110's fractional reading (OD:230, not ruled), or by the decided floor and headroom, which assume that reading
(definition 2.2).

These unit-free limits stand:

- every cycle's product is below 0.9^length, so a two-node loop is below 0.81;
- the seed's response lies in [|v| / 1.9, 10 |v|], so there is no perfect adaptation;
- there is one fixed point.

Separately, the head multiplies each node by its own gate, sigmoid(Linear(node features)) (LRE:1113-1117,
LRE:1968-1980). In the field the head reads, a downstream node can therefore exceed the seed. Definition 3.2 (b)'s
"The head cannot restore one" is refuted for the read field. It is right only in that a gate cannot exceed 1.

### 2.4 (b3) The sign evidence is about a retired normalisation

The two halves of the cited pair are about different normalisations:

- PR:2200-2202 describes `in_degree`: it "divides by the destination's in-degree **under each relation** and again by
  the number of relations feeding it ... 5/10 - 1/2, exactly zero".
- PR:2214-2216 describes `total_in_degree`, of which `forward_cone` is the per-seed form: "(5 - 1) / 6 and its sign
  comes from its own stoichiometry".

At one node the built rule divides every entering edge by one positive divisor, so it keeps the sign of the signed
sum. The cited pair therefore shows the retired arm cancelling. It does not show the built share flipping a sign.

Derived here: in a network the built rule can still flip a sign. Different nodes take different divisors, so two
routes converging with opposite signs are reweighted by different products of 1/d. This is possible in principle,
but no example is built here and none is in the repository. The 2tanh(1) = 1.523 against tanh(2) = 0.964 point
holds (checked).

### 2.5 (d1) The equal-rate criterion has an OD row

Row 9.153 (OD:263) records the criterion among the owner's confirmed points: "'Other three draft points confirmed':
gene and allele perturbations have no ramp, stable means the relaxation settles under equal response rates, and fold
jumps are kept and flagged".

The inventory's "**no OD row**" (section 2 table) is therefore refuted. "No OD row weighs sourced rates against the
convention" holds, since the row gives no reason against sourced rates.

The rate derivations hold (checked):

- The ring bounds are 8 at equal rates and 24.2 at rates (1, 1, 10). At rates (1, 1, 10), k = 24.0 has max Re -0.006
  and k = 24.4 has +0.006.
- In the two-node example, D(J - I) has eigenvalues -0.25 +- 0.66i at D = I and +0.25 +- 0.97i at D = diag(2, 1).

The example holds only when J is read as J_Phi, the round's Jacobian. As a physiological Jacobian, [[2, -1], [2,
-0.5]] has trace 1.5 and is unstable at any rates. Its diagonal 2 (a self-edge) is also outside definition 3.0's G,
which has G_ii = 0.

### 2.6 (f) An integrator in a loop does not make the roots non-isolated (derived here, checked)

Write integral feedback, x1' = -x1 - z + u and z' = x1, in the decided form dh/dt = Phi(h) - h:

- Phi_x1 = u - z;
- Phi_z = z + x1, which is the self-edge of gain 1.

Then J_Phi = [[0, -1], [1, 1]] and I - J_Phi = [[1, 1], [-1, 0]], whose determinant is 1. The unique root is x1 = 0,
z = u, and it is isolated (checked). At equal unit rates I - J_Phi = -J_true, and integral feedback closed through a
loop has a nonsingular J_true (definition 3.2 (d): real parts -1/2). Singular roots arise only for an integrator that
nothing feeds back. So the inventory's "I - J_Phi is singular, and the steady states are not isolated, which is the
same obstacle EQ item 6 meets" is refuted for the case that matters, perfect adaptation. Moieties (c^T J = 0) are a
different case.

What does exclude integral feedback:

- **As built,** the seed bound |x_s| >= |v_s| / 1.9.
- **As decided,** row z of |W| sums to at least 1 + |g|, which exceeds what |g| < 1 with row sums of 1 allows.
- **The tests disagree on it.** J_Phi has eigenvalues 0.5 +- 0.866i, with |lambda| = 1 and Re lambda = 0.5 (checked).
  The registered continuous-time test (PR:4040-4044) accepts the state. The undamped relaxation, and the prototype's
  stepped test at s = 1, never settle on it.

For the same reason, definition 3.1 item 9's "The model's I - W is always invertible ... so it cannot express either
case" is right for conserved totals but not for integrators, whose true J is invertible. Their obstacle is the seed
bound and the G formalism (J_zz = 0).

### 2.7 (g1) and (h): the scalar example does not survive a best-fit gain (derived here)

In the scalar linear case each cell gives x_c = u / (1 - g_c), so the class mean is u E[1 / (1 - g)] = 6.0 u. A lane
with g_eff = 1 - 1/6 = 0.833 gives 6.0 u for every u (checked). The 6.0 against 3.33 shows only that the best lane
parameter is not the mean cell parameter, which is a statement about interpreting parameters and not a settle-point
error.

A departure that survives needs one of two things:

- **A network.** The operator E[(I - G_c)^-1] equals (I - G_eff)^-1 only for G_eff = I - (E[(I - G_c)^-1])^-1. That
  G_eff in general has entries off the graph's support, and it must also fit the shared-gain form.
- **Saturation.** The mean of tanh(a u) and tanh(b u) is not tanh(c u) for any c at all u: (a^3 + b^3)/2 = 0.427
  against ((a + b)/2)^3 = 0.343 at a = 0.5, b = 0.9.

Both are derived here, and no network example is built. The sentence "the sign of the mean depends on the curvature"
is asserted, not shown. The same holds for (h)'s "6.0 against 3.33 again".

### 2.8 Section 2 table, remaining rows

| choice | verdict |
| --- | --- |
| Currency rule | **Holds** for OD. Its stated basis is `docs/experiment_design.md:66` (A9: "Hub nodes are a nuisance to be handled later"), a design assumption and not an OD row. |
| Stoichiometry read for sign | **Holds.** OD:185 (9.65, "the owner's") concerns the bottleneck's demand coefficients of item 32b, which stay 1 ("every demand is 1", LRE:1033), not the propagation's reading for sign. |
| Unweighted pool mean | **Holds.** PR:164-168 registers "one pool shared by the classes". PR:1738-1744 explains the positive input weight by cancellation at the pool. No reason for equal weights was found. |

### 2.9 Checks: a sign check against measured directions exists as code

`experiments/check_linear_response_signs.py` (docstring lines 1-10: "Does the untrained linear response predict the
direction of the metabolite changes measured in monogenic disease?") compares the settled response's sign at
labelled metabolites with measured directions. Its output is `docs/generated/linear_response_sign_check.md`: 1,067
directed pairs on the slice graph, retired as evidence on 27 October 2026 (FP:14-17), with "no sign check exists on
the current graph" (FP:320).

So it is a check against physiology, in sign only and with untrained gains, and it has never been run on the current
graph. The inventory's "No existing or planned check compares the settle point with a physiological steady state" is
**partly** refuted. FP's R1 and R5 would reuse it; both are unruled proposals.

### 2.10 Row 9.108's bottleneck sentence

Row 9.108 says it was "read at `main` `7386978` on 31 October 2026" and that "The limiting-step bottleneck is a
product rule inside the propagation". At that commit the encoder already read "the bottleneck is factored out of the
loop and multiplies the settled state once" (`git show 7386978:.../linear_response_encoder.py`, line 251). So the
phrase was wrong when written.

The row's point, that seeds do not add, survives. b "does not depend on the input's magnitude, only on the graph, the
class weights and which nodes are perturbed" (LRE:364-366). A two-seed perturbation therefore takes a different b
from each of its parts, and its response is not their sum. The three-place argument keeps all three places; only the
words "inside the propagation" are wrong.

## 3. Definition: verdicts

| # | claim | verdict |
| --- | --- | --- |
| D1 | Section 1, all citations and the formula for F; F is affine; h* = (I - P W)^-1 P u; the head reads b x w_pH x h* | **holds** |
| D2 | Summary (1): the fixed point equals -J^-1 B u "only if all of these hold" | **partly**: necessity is proved only when every node is a seed, as 3.1 itself says (3.1 below) |
| D3 | 3.1: the dimension count (about n + R against \|E\|) and measure zero | **holds** for the all-seeds case; for the project's S seeds it holds once S times the reached nodes exceeds n + R (derived) |
| D4 | Summary (2) and 3.2 (b), (d): no path gain above 0.9, no downstream node above the seed, amplification row | **partly**: only in a fixed common unit (2.3); the head's per-node gate is missed |
| D5 | 3.2 (c), the loop rows of (d), (e) Metzler and Perron arguments | **hold** (derived again here) |
| D6 | 1.4 item 8, 1.6, 3.1 item 3, 3.2 (e): rows of \|W\| below 0.9, so "impossible in exact arithmetic" to lack a fixed point, and the q = 0.9 guarantee | **partly**: false on graphs with drug entry nodes (3.2 below) |
| D7 | 2.1 point 4: the scaling after `forward_cone` is not stated | **partly**: the owner's words admit the reading "no divisor at all" (3.3 below) |
| D8 | 2.2: the fractional reading is not guaranteed | **holds** |
| D9 | 3.3 table, 3.4 (a) to (c), 3.5 (1) to (5) | **hold** (checked where numeric) |
| D10 | 3.1 item 9: "I - W is always invertible ... so it cannot express either case" | **partly**: right for conserved totals; for integral feedback the true J is invertible too (2.6) |
| D11 | 5.1: the prototype's test is not the registered one | **holds**, and LRE:1794-1795 has the same problem (3.4 below) |
| D12 | 5.8: "None of the comments I checked was stale" | **holds** for the three it checked; it did not check LRE:1794-1795 |

### 3.1 Necessity and the count (derived here)

3.1 proves necessity only when "one operator must serve every seed and every node can be a seed". With S seeds the
model has to match only S columns.

- **One seed.** A free L absorbs magnitudes, so only the sign pattern constrains the match.
- **Many seeds.** The model's column responses form a set of dimension at most R + (n - 1), plus the per-channel input
  weights. A generic physiology's S columns span up to sum_m (nodes reached by m). Once that exceeds R + n, which two
  seeds with large overlapping cones already do, the generic physiology is unmatched.

So the conclusion stands, but the summary's "only if all of these hold" should read "only if, when every node can be a
seed".

### 3.2 The max-norm contraction does not hold on graphs with drug entry nodes (derived here, toy checked)

Entry edges are added "on their own: no in-degree divisor, and no part in the mean or the mixture across relations"
(LRE:1727-1728). Their gain is `torch.sigmoid(self.entry_gain_logit)`, in (0, 1) and not times 0.9 (LRE:1708). A
target row with an entry edge therefore has an |W| row sum of up to 0.9 + sigma w_e. So "sum_j |W_ij| < 0.9 for every
row" (3.1 item 3) and "rho(W) <= ||W||_inf < 0.9" (3.2 (e)) fail on those rows.

If the drug node has no in-edge, W is block triangular and rho(W) < 0.9 still holds. LRE:102-104 states exactly that
case: "An entry node with no incoming edge holds its own input at every step".

But drug entry nodes do get in-edges:

- `docs/generated/drug_entry_nodes_measured.md:11`: "sequestration edges (`sequesters`, sign -1): **71** for 49
  drugs", from ALB, ORM1 and ORM2. Line 53 says the linear response "reaches a carrier ... and follows the
  sequestration edge" into drug nodes, on `graph_full_neuronal_split_binders_drugs`.
- PR:3376-3387: v5 is ruled to carry `clears` edges, "each from an enzyme to a medication it clears with sign -1",
  into `graph_full_neuronal_split_binders_drugs_v5`.

The toy loop is d -> T (entry edge, weight 1, gain sigma), T <-> A (0.9 each), T -> E (0.9), E -> d (-0.9). It gives
rho(W) = 1.087, 1.192 and 1.213 at sigma = 0.5, 0.9 and 0.99, with max Re lambda 0.54 to 0.61. The fixed point exists,
and the continuous-time test would accept it, but the undamped round does not converge.

Several statements then do not follow from the clamp and the divisor alone:

- "the transition is a contraction in the max norm" (LRE:30-31);
- the q = 0.9 guarantee (LRE:249-250; PR:4147-4148);
- RF:38-43's "so its fixed point is unique and the relaxation settles on it from anywhere";
- the definition's 1.6, "impossible in exact arithmetic".

On the graph the v2 run names (`graph_full_neuronal_split_binders`, `run_main_model_batch.py:49-50`), there are no
drug nodes and the claims hold. Whether loops through drug nodes on v5 have such gain is unmeasured. That is an
engineering count on the v5 graph, not a Fable question, and 9.157 already owes "re-measuring M on v5" (OD:267).

### 3.3 The scaling once `forward_cone` leaves

The owner's words are "R7 I'm just saying it's no longer needed so unregister it" (PR:3156). The sentences beside
them say why the divisor stays until then: "the damped iteration in use needs the divisor to converge" (PR:3157-3158);
"a linear map without the divisor can have no stable state" (PR:3162).

One reading is that no divisor replaces it, so the decided adjacency is the signed sum PR:2196-2198 calls the
physiology. The other is that the rule only stops being registered. Which reading holds is the owner's to say. "Not
stated" is fair; "no text names it" understates how directly the first reading follows.

### 3.4 Two code comments state the stability criterion as it stood before 7 December

Commit `8e3c6b27` (7 December 2026) added item 40 (4)'s note that the built test "reads the continuous-time
condition", and the iteration's magnitude test "does not match" it (PR:4040-4044). The same commit edited
`exposure_ramp.py` and `linear_response_encoder.py` but left two comments unchanged:

- LRE:1794-1795: "the plain relaxation settling is what item 40 (4) means by stable" (from `8e5c17e6`, 2 December);
- ER:289-290: "stable in item 40 (4)'s sense", for the stepped test.

Its message records neither. RF:38-39 quotes only the original sentence.

The integral-feedback case of 2.6 shows that the two criteria really differ:

- J_Phi has |lambda| = 1 and Re lambda = 0.5;
- the registered test accepts the state;
- the plain undamped relaxation that LRE:1794-1795 equates with "stable" never settles there.

## 4. What both reports missed

1. **The entry-edge exemption.** On drug-entry graphs, edges into drug nodes break the max-norm contraction before
   37f (3.2).
2. **Stale stability comments.** LRE:1794-1795 and ER:289-290 state the pre-7-December stability criterion (3.4).
3. **Rows that bear on (b1).** OD 9.80 and 9.135, and `docs/experiment_design.md:174`, bear on one gain per relation
   (2.2).
4. **The equal-rate criterion.** OD 9.153 holds it as owner-confirmed (2.5).
5. **The sign check.** `experiments/check_linear_response_signs.py` is an existing, retired check against measured
   directions (2.9).
6. **Integral feedback separates the two stability criteria.** The registered continuous-time test accepts the state
   while the undamped relaxation does not settle (2.6, 3.4).

## 5. What stands

**Unit-free structure.** The owner's statement holds for the built model on unit-free grounds:

- the shared-gain dimension count (3.1, once there are at least two seeds with large cones);
- the cycle-product bound below 0.9^length;
- the seed bound [|v| / 1.9, 10 |v|];
- one fixed point;
- first-order truncation, (a) as strengthened in 2.1;
- conserved totals (c^T J = 0);
- the four time and readout families (e), (i), (j) and (l).

**Overstated sub-claims**, which should be withdrawn or restated:

- chain amplification and "downstream larger than the seed" (unit-dependent);
- the head "cannot restore" a downstream node above the seed;
- the scalar averaging examples of (g1) and (h);
- the integrator's "non-isolated roots";
- (b3)'s "Sign: yes" evidence;
- "no OD row" for equal rates;
- "the only reason found is a parameter budget";
- "no existing check" against physiology.

**Needs a Fable pass.** Nothing new beyond the inventory's section 5. The v5 loop count of 3.2 is engineering.

**The owner's.**

- Whether the reading "no divisor" is meant (3.3).
- Whether LRE:1794-1795 and ER:289-290 are corrected now or with 37f's build (3.4).

## 6. Note on the worktree

This pass edited nothing in the repository. At 21:35-21:36 UTC, while it ran, another process left uncommitted
edits in `CLAUDE.md`, `docs/exploration_queue.md` (one hunk at line 1653, which moves later lines by one) and
`docs/open_decisions.md` (rows 9.97, 9.155, 9.156 and 9.164, edited in place). HEAD is still `b2e857f7`. The
line numbers above are HEAD's. The OD:217 quotation used here is unchanged in the edited row.
