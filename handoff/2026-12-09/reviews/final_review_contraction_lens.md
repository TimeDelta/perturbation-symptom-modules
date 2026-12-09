VERDICT: FIX

I reviewed `prep1209/contraction-coupling` read-only at ab28cb3b, in /home/user/perturbation-symptom-modules/.claude/worktrees/wf_2a312b9b-f26-2.
- `git log` confirms 11 commits above origin/main 8b0bd2ed, and the tree is clean.
- I made no edits, commits, pushes or stashes.
- The scripts and their saved outputs are in /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/branches_1209/prep/final_review_contraction/:
  - scope_matrix.py, output in scope_matrix.output.txt
  - fallback_and_cone.py, output in fallback_and_cone.output.txt
- Both run from the worktree root with PYTHONPATH=. and use the branch's own LinearResponseEncoder and settled_by_node.

The earlier rounds' defects are fixed. What remains is mostly one boundary that no comment scopes: **damping**. The encoder accepts damping in (0, 1] together with the root-finder (constructor lines 923-924; CLI `--propagation-damping`, run_main_model.py line 2095). The help text says 0.5 was the default before 7 December 2026, and the root-finder has run since 2 December. propagation_round applies the damping (line 1845), and solve_to_the_fixed_point hands that round to both the settle test and the fallback (lines 1955-1964).

Quoted text below has its line breaks and the leading `#     ` folded. "Replacement" is the text to put in place; reflow freely.

## Defects

**1. The damping scope is missing from the settle test, the guarantee, the fallback cap and the contraction-by-0.9 sentences.**
- Counterexamples (two nodes activating each other, total_in_degree, every gain logit 10):
  - **S2 (guarantee):** at d = 0.5 a state passes the encoder's own test at rtol = atol = 1e-12 and lies **2.00×** (rtol·M+atol)/(1−q) from the fixed point. Undamped it is 1.00×. The residual the test reads is exactly 0.500 of the undamped round's.
  - **F1 (fallback):** this is the plain fallback from rest, cap 300. Undamped it settles after 247 evaluations. At d = 0.5 the column is **unsettled after 300**; (1−0.05)^k reaches 1e-11 only at k ≈ 494.
  - **S1 / S5 (contraction factor):** at d = 0.5 one round contracts by **0.95** (spectral radius of the linear part 0.9500). After one round from rest the entry node is at **0.5** of its input.
- Locations and fixes:
  - a. linear_response_encoder.py lines 287-288.
    - Current: "has |F(h) - h| <= rtol * |h| + atol, F the undamped round, so with no damping F(h) - h is the steady-state residual itself"
    - Replacement: "has |F(h) - h| <= rtol * |h| + atol, F the round the solve iterates (undamped by default; with a damping d set it is the damped round, whose residual is d times the undamped round's), so with no damping F(h) - h is the steady-state residual itself"
  - b. Lines 295-296.
    - Current: "The guarantee, for a perturbation solved as one column (every perturbation outside forward_cone, and one with a single seed under it) under the mean aggregator"
    - Replacement: "The guarantee, for a perturbation solved as one column (every perturbation outside forward_cone, and one with a single seed under it) by the undamped round (damping 1, the default) under the mean aggregator"
    - Also append after line 319's "from the fixed point).": "With a damping d set the test reads the damped round, whose residual is d times the undamped round's, and F no longer sets an entry node to its fixed value, so each bound above is divided by d (found 9 December 2026: at d = 0.5, on two nodes activating each other, a state that passes the test lies 2.0 times (rtol * M + atol) / (1 - q) from the fixed point)."
  - c. Line 338.
    - Current ends: "at G = 1 that reaches 1e-11 at about 248 rounds, still within the cap."
    - Append: "With a damping d set a round contracts by 1 - 0.1 d instead of 0.9, so at d = 0.5 the bound from rest reaches 1e-11 only at about 494 rounds, beyond the cap (found 9 December 2026: on two nodes activating each other the fallback from rest left the column unsettled after 300 evaluations at d = 0.5, and settled it after 247 undamped)."
  - d. response() docstring, lines 1771-1773.
    - Current: "on a graph without entry nodes the update is a contraction by 0.9 in the max norm, and on one whose entry nodes receive no edge the first round sets the entry nodes to their inputs and the other nodes contract by 0.9 from there."
    - Replacement: "on a graph without entry nodes the undamped update is a contraction by 0.9 in the max norm, and on one whose entry nodes receive no edge the first undamped round sets the entry nodes to their inputs and the other nodes contract by 0.9 from there (with a damping d set the factor is 1 - 0.1 d and the entry nodes approach their inputs by a factor 1 - d a round)."
  - e. root_finder.py lines 44 and 46-47.
    - Current: "on a graph without entry nodes the map is a contraction by 0.9 in the max norm" and "but the first round sets the entry nodes to their inputs and the other nodes contract by 0.9 from there"
    - Replacement: "on a graph without entry nodes the undamped map is a contraction by 0.9 in the max norm" and "but the first undamped round sets the entry nodes to their inputs and the other nodes contract by 0.9 from there (with a damping d set the factor is 1 - 0.1 d and the entry nodes approach their inputs by a factor 1 - d a round)"
  - f. solve_to_the_fixed_point docstring, lines 1907-1908.
    - Current: "is run by the plain relaxation (the undamped round repeated) from rest"
    - Replacement: "is run by the plain relaxation (the round repeated, undamped by default) from rest"
  - g. Module docstring line 41.
    - Current: "so the other nodes contract by at most 0.9 a round, and the fixed point is again unique"
    - Replacement: "so the other nodes contract by at most 0.9 a round (1 - 0.1 d with a damping d set), and the fixed point is again unique"
    - S5: with the entry node held equal, the other nodes' ratio is 0.9499 at d = 0.5.

**2. "No node crosses the reach threshold" is overclaimed.**
- Where:
  - linear_response_encoder.py lines 302-303: "With rtol * M + atol at most 1e-11 = 1e-10 * (1 - q) no node crosses the 1e-10 reach threshold."
  - experiments/measure_root_finder.py lines 148-149: "for no node to cross decision 9.158 (3)'s 1e-10 reach threshold"
- Why it is false: the guarantee bounds each node's distance from its fixed-point value. A node near the threshold can still land on the other side of it.
- S4 (undamped, two-cycle, rtol = atol = 1e-12, M = 1.06e-10): a state passes settled_by_node with node 1 at **1.0499e-10**, while that node's fixed-point value is 9.50e-11.
- Replacement (encoder): "With rtol * M + atol at most 1e-11 = 1e-10 * (1 - q) every node is within 1e-10 of its fixed-point value, so a node whose fixed-point value is zero is not pushed past the 1e-10 reach threshold (one within that distance of the threshold can fall on either side of it: found 9 December 2026, a node of fixed-point value 0.95e-10 accepted at 1.05e-10)."
- Replacement (measure_root_finder): "for no node whose fixed-point value is zero to be pushed past decision 9.158 (3)'s 1e-10 reach threshold"

**3. The guarantee and the fallback state the max-norm contraction without the cone scope, and the fallback omits spectral.** This is the same gap 863ba4b8 and ab28cb3b closed in root_finder.py and in "Running to a fixed point".
- Counterexamples:
  - **F3:** under forward_cone and forward_cone_union, with one seed and no entry nodes, one undamped round maps two states 1 apart to **1.7999** apart. It maps 0.9000 on states the solve visits.
  - **F2:** under spectral with edge weights 2, the plain fallback from rest reaches **3.0e76** after its cap. So "the plain relaxation from rest is the solver here with a convergence bound" (lines 331-332) is false there.
- Locations and fixes:
  - Lines 298-300.
    - Current: "(under every normalisation but spectral, whose rows can sum to more), so every node settles within"
    - Replacement: "(under every normalisation but spectral, whose rows can sum to more; under a cone normalisation on the states the solve visits, which are zero outside the column's cone, as h and h* are, not on every state: response()), so every node settles within"
  - Lines 332-334.
    - Current: "Under the mean aggregator, with every row of sum_r |S_r| at most one and the gains under the 0.9 clamp, on a graph without entry nodes an undamped round contracts by at most q = 0.9 in the max norm, so after k rounds"
    - Replacement: "Under the mean aggregator, with every row of sum_r |S_r| at most one (every normalisation but spectral) and the gains under the 0.9 clamp, on a graph without entry nodes an undamped round contracts by at most q = 0.9 in the max norm (under a cone normalisation on the states the solve visits, as every state from rest is), so after k rounds"
  - Line 339.
    - Current: "Under the softmax_mixture aggregator neither bound follows (CrossRelationAggregator)."
    - Replacement: "Under the softmax_mixture aggregator neither bound follows (CrossRelationAggregator), nor under spectral, where the relaxation from rest can diverge (response(): two nodes activating each other with edge weights 2)."

**4. The new settle-test sentence names the wrong condition, cites a paragraph that does not hold the finding, and disagrees with the two other places that make the same point.**
- Module docstring lines 49-52.
  - Current: "...but where these bounds do not hold the solve can settle on a fixed point the relaxation does not settle on and return it as settled (found 9 December 2026; root_finder.py's Stability)."
  - Why it is wrong: in the commit's own example (check E, an entry node that receives an edge) both bounds hold. The gains are under the clamp and every normalised row sums to at most 1; the entry edge lies outside both bounds. Under softmax_mixture both bounds hold too. What fails is that the bounds no longer make the round a contraction.
  - Also, root_finder.py's Stability paragraph does not state this finding. It ends with the bare "A column is still accepted only by its settle test." (line 52), as does CrossRelationAggregator (line 667). Both still read as the reassurance ab28cb3b removed from the module docstring.
  - Replacement: "...but where these bounds do not make the round a contraction the solve can settle on a fixed point the relaxation does not settle on and return it as settled (found 9 December 2026 on an entry node that receives an edge, where both bounds hold, and under spectral with edge weights 2; root_finder.py's Stability)."
- root_finder.py line 52.
  - Current: "A column is still accepted only by its settle test."
  - Replacement: "A column is still accepted only by its settle test, which reads the residual and not stability, so where these bounds do not make the map a contraction a column can be returned as settled on a fixed point the relaxation does not settle on (found 9 December 2026: an entry node that receives an edge, and spectral with edge weights 2)."
  - F2 reproduces the spectral case: the default solve reports settled, with eigenvalues ±1.7999.
- linear_response_encoder.py line 667.
  - Current: "A column is still accepted only by its settle test."
  - Replacement: "A column is still accepted only by its settle test, which reads the residual and not stability (the module docstring)."

**5. "At that M" reads as M = 9** (lines 314-315).
- Current: "which holds while M is at most 9 without entry nodes; with them, at that M, while G stays below about 5.6."
- The nearest antecedent is "at most 9". At M = 9 the budget leaves no room for G (F4: G ≤ 0.000); 5.667 holds only at the measured M = 0.50.
- Replacement: "which holds while M is at most 9 without entry nodes; with them, at the measured M = 0.50, while G stays below about 5.6 (the allowance for G shrinks as M grows, to none at M = 9)."

**6. Breaks the CLAUDE.md "Code" rule: a stale statement of the spectral claim is neither fixed nor recorded.**
- 863ba4b8 corrected the spectral claim and recorded two stale comments (the NORMALISATIONS comment and spectral_radius_of_unsigned_aggregate's docstring).
- It missed tests/test_linear_response_encoder.py lines 139-141: "the spectral arm bounds the radius directly while leaving rows above one". This is false with edge weights above one (F2: the radius is 1.8).
- Replacement: "the spectral arm bounds the radius directly while every edge weight is at most one (decision 4.11's weights enter its entries while its divisor counts edges), leaving rows above one". Alternatively, record it in the fixing commit's message.
- The same message should add spectral to the stale reason already recorded (in 58f646d4) for run_main_model.py's `--normalisation` help, "so the iteration contracts".

**7. Minor: "under every normalisation"** (CrossRelationAggregator, line 663).
- Current: "so where either carries weight the round can jump, under every normalisation, and neither"
- The cone normalisations refuse the mixture (constructor lines 1026-1030).
- Replacement: "so where either carries weight the round can jump, under every normalisation that accepts the mixture (in_degree, total_in_degree and spectral), and neither"

## Statement table
The second column gives the scope each statement names for itself.

| Statement (location) | Stated scope | Code path that decides it | Holds on every case in scope? |
|---|---|---|---|
| Rows ≤1; contraction; unique; converges from any start (module lines 29-33) | total_in_degree / in_degree, mean, no entry nodes | normalised_adjacency_values (weights as shares); relation_gain (0.9 clamp) | Yes. S1 ratio 0.9000; 0.95 under damping, still below 1 |
| Entry row up to 0.9 + gain_entry·\|sw\|, below 1.9 (33-36) | entry edges | entry_edge_gain (sigmoid, outside the clamp) | Yes. S1 ratio 1.0000 |
| Entry node set by the first round; other nodes contract by ≤0.9 (37-42) | entry nodes with no in-edge | propagation_round, presence | Undamped yes (S5 0.9000). Damped no (0.9499): defect 1g |
| Entry node with an in-edge: does not follow; mean only (42-49) | — | — | Yes (stated as non-implication) |
| Settle test reads the residual (49-52) | where the bounds "do not hold" | settled_by_node | Wrong condition and citation: defect 4 |
| One fixed point, relaxation from any start; cone on visited states ("Running", 268-275) | mean, not spectral, no entry node receiving an edge | propagation_round, cone_row_ratio | Yes. S1: every such row converges from a far start |
| "F the undamped round" (287) | all | propagation_round with self.damping | No under damping: defect 1a |
| Guarantee eps/(1−q) (295-302) | one column, mean | settled_by_node, propagation_round | Undamped yes (S2 1.00×). Damped no (2.00×): defect 1b. Cone premise: defect 3 |
| "No node crosses 1e-10" (302-303; measure lines 148-149) | — | 9.158 (3) threshold | No (S4): defect 2 |
| (1+G) bound (303-310) | entry nodes with no in-edge, one column | presence, entry_edge_gain | Undamped yes. "F sets an entry node to its fixed value" fails under damping: defect 1b |
| M ≤ 9; G < 5.6 (313-315) | — | arithmetic | M ≤ 9 yes. "At that M": defect 5 |
| Several seed columns: bound does not follow (315-319) | forward_cone | summed, column_settled | Yes (round 2 checks) |
| Fallback 0.9^k: 241 rounds, 248 at G = 1, within 300 (330-339) | mean, rows ≤1, undamped | anderson_by_column with memory 0, cap 300 | Undamped yes (F1, 247). Damped no (F1). Spectral diverges (F2). Defects 1c and 3 |
| Mixture: size bound under in_degree/total_in_degree, not spectral; SD ≤ half the width (652-660) | softmax_mixture | CrossRelationAggregator.forward | Yes |
| Mixture round can jump (660-667) | "every normalisation" | constructor refusal for the cone normalisations | Jump yes. Scope: defect 7. Closing sentence: defect 4 |
| response(): unique fixed point, contraction by 0.9, first round sets entry nodes (1768-1773) | mean, not spectral, no entry node receiving an edge | propagation_round | Undamped yes. Damped no: defect 1d |
| response(): spectral examples (1774-1779) | spectral | the spectral branch of normalised_adjacency_values | Yes (F2: ±1.7999) |
| response(): cone, zero outside the cone, bound on visited states (1784-1793) | cone normalisations | cone_columns, walk_forward_cones, cone_row_ratio | Yes (F3: 0.9000 on visited states) |
| solve_to_the_fixed_point: "the undamped round repeated"; item 40 (4) wording (1907-1911) | — | propagation_round | Damping: defect 1f. Item 40 (4) wording matches docs/preregistration.md lines 4037-4043 |
| root_finder.py Stability (38-53) | mean, not spectral | as above | Damping: defect 1e. Closing sentence: defect 4. The rest holds |

The S1 matrix covers five normalisations × two aggregators × three entry variants × damping 1 and 0.5, with Anderson's verdict in every case. Apart from the defects above, no row contradicts a stated claim. Under spectral the one-round ratio reaches 2.17 even with unit weights, while the spectral radius stays 0.9000; that is consistent with "does not follow from these bounds".

Not defects:
- Every cited name exists (relaxation_growth_rate, cone_row_ratio, settled_by_node, CrossRelationAggregator, LinearResponseEncoder.response, 37f (1), 9.157 (b)), and so does every cited file.
- No owner quotation was added on the changed lines.
- The 9.80 comments make no contraction claim beyond "below the same bound", which holds.
- The known owed-at-landing failures (test_the_decision_history_is_current and the unstamped study-sheet entries) are not counted.