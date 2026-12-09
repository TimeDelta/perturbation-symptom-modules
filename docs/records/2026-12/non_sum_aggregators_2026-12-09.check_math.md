# Refutation pass on the mathematics of the non-sum aggregators (math.md and design.md)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> **What this is.** The refutation of the mathematics of `non_sum_aggregators_2026-12-09_math.md` and
> `non_sum_aggregators_2026-12-09_design.md`, with its own scripts written fresh, one of the passes of the session's
> answer of 9 December 2026 on non-sum aggregators; the filing note of `non_sum_aggregators_2026-12-09.md` (the
> synthesis) says what the passes are, what the owner said, and where each scratch name is filed.
>
> **Model.** Opus 5.5, not Fable. It calls itself a reading of the repository with mathematics derived in it, not
> research: no literature or web page was read, nothing physiological is asserted from memory, and what would need the
> literature is marked "needs a Fable pass". It is flagged here as work done on Opus, under CLAUDE.md ("Models"): a
> physiological claim in it, or a reading of it for a decision, is rechecked by a Fable pass before it is relied on.
>
> **Finished.** Yes (its log, step 17).
>
> **Checked in turn.** No pass checked this check; the synthesis kept what it found and re-ran its scripts.
>
> **Paths.** Names of the session's scratch directory in it (`aggregators_1209/`, `settle_point_decided_1208/`, absolute
> `/tmp/...` paths) name its working copy, which is not kept; the filing note of `non_sum_aggregators_2026-12-09.md`
> gives the filed name of each, and its scripts and outputs are under `non_sum_aggregators_2026-12-09/` with their names
> unchanged. The repository read is the session's worktree `.claude/worktrees/record-answers-1208` at the commit its
> header names (`666599cc` or `8b0bd2ed`, both on `main`). Several of its scripts name the session's worktree or scratch
> folder by absolute path; to run one again, point those paths at a checkout of the commit read and at the work folder.

Opus 5.5, 9 December 2026. **Not research**: no literature and no web page was read, and nothing physiological is
asserted from memory. Every statement is one of:

- a reading of the repository at `666599cc` (worktree `record-answers-1208`, read only and unchanged), cited as
  path:line with a short exact quotation;
- mathematics derived here, marked "derived here" and checked in `refute_math_checks.py` of this folder (ids Q1 to
  Q34, output `refute_math_checks_output.txt`, run with `python -I`, exit 0) or in `refute_math_checks_q26b.py`
  (output `refute_math_checks_q26b_output.txt`). Both scripts were written fresh and import no sibling script. Q28
  reads the build's constants through `mechanistic_pathway_learning/graph/membrane_potential.py`. I read the two
  passes' scripts only to see which test setup lay behind each stated number;
- an item marked **needs a Fable pass**.

**Abbreviations.** PR `docs/preregistration.md`; OD `docs/open_decisions.md`; LRE
`mechanistic_pathway_learning/models/linear_response_encoder.py`; BPG
`mechanistic_pathway_learning/graph/build_physiology_graph.py`; MP `mechanistic_pathway_learning/graph/membrane_potential.py`.
"math" is `math.md` and "design" is `design.md` of this folder; M and Z ids are theirs.

**Verdict key.**

- **holds**: re-derived independently and reproduced;
- **corrected**: true only with a qualification, or with a different number, which is given;
- **refuted**: false as stated, or not supported by any derivation or check.

Every number is a test value, not physiology.

## 0. Summary

**Most of the arithmetic holds.** Independent code (Q1 to Q34) reproduced to the printed digits every number in M1 to
M19 and Z1 to Z12 that it re-ran, with three exceptions named below:

- M15's 0.0623 is a node map, not an edge map;
- M16's binary standard errors need a head that math.md does not state;
- M19's 0.63 rests on a false bound.

Design's shunt rows in Z2 were not re-run. The exact-law identities hold to rounding:

- P1 is the independent-binding rate law (Q2, 3.6e-15);
- R1 is one-site competition and competitive inhibition (Q7, 1.8e-15 and 3.6e-15);
- R2 is the parallel-conductance potential (Q6, 1.8e-13 mV);
- the sequesters weight is a site share (Q23, 7.1e-15);
- with a first-order sink outside the graph, the decided pool sum is the exact balance (Q25, 3.2e-15).

The single-cycle theorem of math 3.3 holds: 0 contradictions over 400 random cycles (Q11).

**Seven claims of substance are refuted or need correction.**

1. **"Every form has the decided sum's slope at rest, so nothing changes to first order"** (math 0, design 0 and 1.1)
   is **refuted** for three of the proposed forms (Q3):
   - the ALL-OF minimum has no Jacobian at rest: D(1,0) + D(0,1) = 0 but D(1,1) = 1;
   - a SITE with a [compound] at an endogenous ligand's site has first-order slope (1 - theta0) times the decided
     input's;
   - the R3 balance differs from the decided pool at first order. math's own M9 shows this (0.004 against 0.00133 at
     y_p = 0.002), yet math's table says "same at rest".
2. **The answer to 9.81's review (ii)** is **corrected**. In log coordinates each factor is 1-Lipschitz, but a node
   with k factors has a log-row sum up to k (Q21: 1.98 for two factors near complete loss). Uniqueness does fail
   (M10, Q10). So the review's conclusion stands, and the log coordinates replace an unbounded constant by k, not by 1.
   The "overtaken" half quotes 37f's noisy-OR (PR:3144) as current, but item 40 (5) "replaces 37f's noisy-OR"
   (PR:4045-4046) (design C2 holds).
3. **"Products bring one class of stable state that the sum lacks: collapse"** (math 3.4) is **corrected**. math's
   comparison sum has shares 0.5, so its Jacobian at rest is not the product's (eigenvalues ±0.5 against ±0.7071).
   The like-for-like decided sum (w = 1) with the floor as a hard clip also has collapse as a stable state, and
   reaches it from -0.7, where the product returns to rest. With an asymptotic floor it has no collapse (Q10). So the
   collapse class depends on how 37f (2)'s floor is enforced (open choice O10), not only on the product.
4. **The list of where existence fails** (math 3.6, design 4.1 and 2.2 B7) is **incomplete**, and so refuted as a
   list. A positive loop with gain 0.8 at rest, through a product node's e = 1 factor (a catalyst), loses its fixed
   point when an activator factor of that node rises: at u_A = 1.0 the loop gain becomes 1.067. The decided sum of the
   same maps settles at +1.667 there (Q13). Products modulate the gain of every loop through the node.
5. **"The log-coordinate update of a balance node ... is the same fixed point, so it is engineering"** (design 4.6;
   math's "step size 1 is a solver constant") is **refuted**.
   - Derived here: at a root, the log form's row of J - I equals the sum form's row times delta = lambda (1 + y_M)/(1
     + y_p), the sink's share of the outflow (Q26: ratio 0.33333 against 0.33333 predicted).
   - A per-node row scaling changes the registered continuous-time verdict in both directions (Q26b: sum stable
     -0.032 and log unstable +0.043; sum unstable +0.033 and log stable -0.062).
   - Uniform damping cannot do this (Q32), so the analogy with "never moves the fixed point" fails.
6. **Row 3 (reversible reactions as signed ROUTES)** is **corrected**.
   - Once edges saturate, the repository's mass-action reading (LRE:128-129) no longer fixes the operator.
   - The one-site reversible Michaelis-Menten law is exactly a SITE group with general W (Q24, 5.3e-15).
   - Signed ROUTES with admissible edges cannot match that law's product slope: they would need e_P >= 1.003 > 1.
   - Which law holds **needs a Fable pass**.
7. **R2 with the pool routes "closed in form" and exact (Z2, 4.6e-14 mV)** is **corrected**. It is exact only if each
   pool route carries the exact Nernst change, a log map. With the decided linearised message the error is 4.55 mV at
   a +100 per cent ion change, and 5.34 mV with a Michaelis-Menten message (Q22). Neither the decided edge nor the
   accepted per-edge map is that log map.

**Smaller corrections.**

- M19's certificate: rho(B) = 0.63 rests on "|psi'| <= 0.5 everywhere", which is false; the log-slope reaches 0.995 at
  x = 200. A correct bound on an invariant box gives rho = 0.559, so the conclusion survives (Q21).
- M15's 0.0623 is saturation of node z's whole sum, not of the edges. Per-edge maps on the integrator's path give
  0.0553 (Q17).
- M16's "labels cannot tell sum from product" depends on a head slope (beta1 = 3) that math does not state. At beta1 =
  10 the standard error at moderate sizes is 0.253 (Q18).
- Z10's example (0.875, 0.0) uses e = 0, outside (0, 1]. An admissible pair is (0.6, 0.6875) (Q16).
- The R3 log update is not a uniform contraction: its slope tends to 1 as consumers saturate. It needs 36,833 rounds
  at production 0.999 of capacity (Q9).
- "In the sum the loop keeps its gain whatever y_E does" holds only for linear edges. With a Michaelis-Menten edge it
  moves -1.405, -1.315, -1.248 (Q12).
- BPG:409-410 and 437-438 skip self-loops in the OmniPath interaction import only. Nothing found in LRE excludes a
  diagonal from the round.

**One finding in favour of the "no new per-edge quantity" claims (Q31, derived here).** At FACTOR, SITE and R2 edges
the saturation constant is a function of the edge's own physiological weight W:

- a FACTOR has e = W;
- a SITE agonist has s = 1 - W, and a competitor s = -W;
- an R2 edge has s = W/(E - V0).

So under reading (ii) these operators need no sourced K or S0 per edge, provided the weights are physiological (prior
O4). This corrects design 1.4's statement that a per-edge e is new under strict (ii) for those edge classes. It stays
new at SUM edges with w ≠ 1.

## 1. math.md, claim by claim

"Reproduced" means my own code printed the same value to the digits math.md prints.

### 1.1 Notation, sections 1 and 2.1 (P1)

| Claim (math.md) | Verdict | Evidence or correction |
| --- | --- | --- |
| w f_e(x) = W x/(1 + s x) with W = w e, s = 1 - e | holds | algebra; used throughout Q3 to Q7 |
| An untouched input contributes factor 1 (product) or 0 to both sides (shared denominator), so no sign bias | holds | derived: the factor is (1 + 0) and the site adds W·0 and s·0. None of the forms is odd (Q4: P1 gives -0.25 for both mirror cases) |
| M2: P1 is the normalised rate law for independent saturable inputs, e_i = K_i/(K_i + S_i0) | holds, for independent binding only | Q2: 3.6e-15 over 3000 cases. math says "independent", but design row 2 calls the operator fixed by mass action. See 2.1 (row 2) |
| M5: seed as a factor gives -1.00 against -0.70 additive with regulators +0.3 | holds | Q5 |
| Exponent: (1 + x)^2 at x = 2 gives +8 | holds | Q19 |
| Exponent "fails (ii)": "No graph edge attribute carrying it was found" | refuted (design C1 holds) | `"stoichiometric_coefficient": abs(float(coefficient))` on every Human-GEM `substrate_of`/`product_of` row (BPG:227). The exponent meets (ii). Whether kinetic order equals the coefficient **needs a Fable pass** |
| Shared gain as an exponent keeps -1 at complete loss; as a multiplier it gives -1.5 at g = 1.5 and -0.5 at g = 0.5 | holds | Q19 |
| M3: P1's Jacobian at rest equals the sum of the same maps (w = 1); the Hessian differs by e_i e_j off the diagonal | holds | Q3: Jacobian difference 5.7e-13; off-diagonal (0.4, 0.24, 0.15); diagonal 1.8e-9 |
| M4: S1 values -0.25/-0.25 (e_S = 1); 0.0000/-0.4000 (e_S = 0.5); sum +0.1667/-0.3000; shared denominator +0.3333/-0.2000 | holds | Q4 |
| M5: S2, decided -0.5525/-0.9174/-0.7874; per-edge MM -0.5647/-0.9300/-0.7913; product -1 | holds | Q5 |
| S18: P1 over free fractions gives 0.98 | holds | Q7 |
| Case 9: the product's first-order term is the linearisation at rest; "no effect alone" when y_Gs = -1 | holds | algebra; Q29 (-1.000 against option C's -0.200) |

### 1.2 Sections 2.2 to 2.6 (P2, R1, R2, R3, G)

| Claim (math.md) | Verdict | Evidence or correction |
| --- | --- | --- |
| M8: P2 with one factor per route is the decided sum | holds | Q8: 4.4e-16 |
| M8: -0.5091, -0.6049, -0.5424 | holds | Q8 |
| "the route shares are the existing edge weights: pi = W/e" | corrected | An identity at rest (W_i = pi_r e_i). With several factors per route it is a consistency constraint: every edge i in route r must give the same W_i/e_i. Independently sourced weights need not satisfy it, and nothing says which edge's ratio is read |
| R1: one-site competition and competitive inhibition are y = sum W x/(1 + sum s x) | holds | Q7: 1.8e-15 and 3.6e-15 over 3000 cases each |
| Joint slope 0.75, slope alone 0.50 at S0 = K, I0 = 2 Ki | holds | Q7 |
| A [compound] absent at rest: 1 + y_L = (1 + x_L)/(1 + theta_L0 x_L + (1 - theta_L0) sum a_c) | holds | derived; Q7 (-0.8667, -0.9123). It needs absolute occupancy, which 37k's renormalisation removes (Z9; Q29) |
| Three edges at fallback e = 0.5 give sum s = 1.5, and two at -1 give denominator 0 | holds | Q7 |
| R1 "meets (i) and (ii)" | holds, and more strongly than stated | Q31: s is recovered from the weights alone (s_A = 1 - W_A, s_j = -W_j; 1.8e-15). So no per-edge e is needed once the weights are physiological (prior O4) |
| M6/S3: V0 -58.571, W (-22.449, 23.265, -0.816), 60.57/65.54/10.82 mV; random largest error 1.6e-13 | holds | Q6: 1.8e-13 mV. My largest sum-of-maps error, 55.38 mV, differs from math's 60.39 only because the random draws differ |
| A conductance outside the graph drops out: 61.6149 mV, edge share sum 0.929 | holds | Q6 |
| R2 "needs no V0 and no E_k apart from those two numbers" | corrected (condition derived here) | Exact with W_k = s_k (E_k - V0) where V0 is the actual resting potential. The gap between it and the in-graph conductances' passive potential must be a constant current. The build: V_rest -72.6 mV against a passive -64.38 mV (Q28), a gap MP:172-174 attributes to the pump "as a current of its own". With a constant current R2 stays exact (Q6: 2.8e-13 mV). If that current moves with the state, the remainder is 9.112's missing "pump's own current" (math says so) |
| R3 (a): "No finite depletion weight gives it" | corrected (design C4 holds) | True at lambda = 0 only. With a first-order sink of share lambda outside the graph, weights 1/lambda and (1 - lambda)/lambda are exact (Q25: residual 3.2e-15) |
| M9: 0.5000/0.4000 and 0.1333/0.3333/0.3922; +1.5000/0.6000/0.2000 | holds | Q9 |
| Closed form f_e^-1(t) = t/(e - (1 - e) t) | holds | Q9 |
| Log-integrator slope 1 - eps_bar lies in [0, 1): "the update contracts in the pool's own coordinate wherever the state is" | corrected | Pointwise below 1, but its supremum is 1: 0.6667, 0.9167, 0.9902, 0.9990 at y = 1, 10, 100, 1000 (one consumer, e 0.5). Rounds to 1e-8 grow from 65 to 36,833 as production approaches capacity (Q9). It is not a uniform contraction. It also computes C(z_M) from the pool's own state, which needs the consumers' other factors, two edges away (math says so). The graph-supported version reads the consumer nodes; its joint round has moduli sqrt(eps) < 1 (Q25: 0.6325, 0.8062) |
| M9: 37, 49 and 50 rounds at rates 0.47 and 0.56; 14 rounds where the additive update leaves the domain at round 2; slopes -3.73 and 0.146 at y = -0.99 | holds | Q9, Q34 (rates 0.4696 and 0.5553). The slopes use the script's second consumer (share 0.4, e 0.8, y_E (-0.5, 0)), which math.md does not state |
| Capacity cases: none, none, +8.0000, none, none; decided 0.3333, 0.3846 | holds | Q9 |
| "the round has no self-loops (BPG:437-438)" | corrected (citation scope) | BPG:409-410 says the count covers "a complex member paired with itself, or an interaction of a gene with itself" in the OmniPath import. Nothing found in LRE excludes a diagonal. The conclusion (no node reads its own state with weight 1 today) stands |
| "Either [the node-level operator or the two-node device] is an amendment to the round's form" | corrected | The additive two-node device of S15 runs inside the decided round with sum nodes (Q17), so it changes the graph, not the round's form. The log balance does change the form |
| M18: conserved pair 1 + y_A = (1 + y_r)/(1 + a y_r + b y_f); +4.0000 | holds | Q20: 3.6e-15 (a = A0/T, the share of the pair held as A) |
| G: second order (p - 1)/2 x share-weighted variance; remainder ~ t^3 | holds | Q20: ratios 0.1250 and 0.0156 at t/2 and t/4 |
| G: geometric mean 0.1026 against product 0.1760 | holds, with shares (0.5, 0.3, 0.2), which math.md does not state | Q20. Equal shares give 0.0555. That the family excludes P1 holds for any shares summing to 1 (homogeneous of degree 1 against degree k) |
| M16: continuous standard errors 0.647/0.028/0.0023 | holds | Q18: medians 0.668/0.0268/0.00222 over 50 draws |
| M16: binary 9.77/0.529/0.109 (head known) and 10/0.591/0.140 (learned); "labels cannot tell sum from product" at moderate sizes | corrected | Reproduced only for a head beta0 = -1, beta1 = 3, which math.md does not state (Q18: 10.1/0.506/0.105 and 10.2/0.563/0.138). At moderate sizes: 1.24 at beta1 = 1, 0.253 at beta1 = 10. N = 500 is arbitrary and SE scales as N^-1/2. The claim is conditional on both |
| M16: one moving input gives no information; reordering 3.6 and 0.8 per cent | holds | Q18: infinite SE; 3.40 and 0.65 per cent (medians) |
| Table, G's S1 entry -0.125 at lambda = 0.5 | holds | algebra |

### 1.3 Sections 3 to 6 (existence, uniqueness, contraction, gradients, floor, headroom, integrators, table)

| Claim (math.md) | Verdict | Evidence or correction |
| --- | --- | --- |
| M1: log-slope e/(1 + (1 - e) x) lies in (0, 1]; phi is concave; phi(z) - z tends to -log e (2.2996 against 2.3026); f'(-1) = 1/e (14.925, 2) | holds | Q1: largest finite-difference error 1.7e-10; slopes in [0.0004, 1.000000]; second difference at most 3.6e-15; 1/e^2 = 222.8 at e = 0.067 (9.81's "about 225") |
| Inhibitory factor log-slope -theta (1 + x)/(1 + theta x) lies in (-1, 0] | holds | Q21 |
| Shares summing to 1 with no input: log-row sum at most 1; an additive loss input breaks the bound | holds | Q21: 0.9996 over 20000 states; 6.667 with u = -0.6 |
| 3.2: "Per factor, yes ... So the bound per factor returns" as an answer to 9.81 review (ii) | corrected | Section 3 F2. The review's concern is the node, not the factor. A k-factor node's log-row sum reaches k (Q21: 1.98 for two factors at x = -0.999, e 0.1), and M10 shows the lost uniqueness. Linear coordinates give an unbounded constant through e = 1 factors; log coordinates give k, not 1. The review's conclusion, "uniqueness is no longer guaranteed" (OD:201), stands |
| 3.2: sufficient condition with a weighted max norm | holds, for a convex invariant region | standard argument. The region must be convex in z, and a box in y is |
| 3.2/M19 example: "rho(B) = 0.63" | corrected | The script's B uses "|psi'| <= 0.5 everywhere" for theta 0.5. The slope is 0.6667, 0.9167 and 0.995 at x = 1, 10 and 200 (Q21), and globally rho(B) = 1. On the box reached after two rounds the bounds are (0.517, 0.667, 0.508), so rho = 0.559 (Q21). The certificate and the unique point (-0.2020, +0.3255, +0.1124) survive |
| 3.2: "Only stable roots enter a prediction, and several stable states combine by noisy-OR" (PR:3144) as the current rule | refuted (design C2 holds) | Item 40 (5): "It replaces 37f's noisy-OR over every stable state found" (PR:4045-4046) |
| 3.3: a single cycle has at most one interior root; it exists iff prod(1 + u)/prod e > 1; collapse is stable iff it does not | holds | Q11: 0 contradictions over 400 random cycles of length 2 to 4. Table rows -0.4 and 4.00/2.80/0.64 by algebra |
| 3.4/M10: rest stable (±0.7071, 0), collapse stable (all 0), third root -0.8889, the flows and the ramp end at collapse | holds | Q10 (third root from 9a^2 - 10a + 1 = 0, a = 1/9) |
| 3.4: "The same network with node 1 a share-weighted sum (0.5, 0.5) ... returns to rest" and "products bring one class of stable state that the sum lacks" | corrected | Section 3 F3. The (0.5, 0.5) sum's rest Jacobian has eigenvalues ±0.5, not ±0.7071. With w = 1 (same rest Jacobian) and the floor as a clip, the sum also has a stable collapse and reaches it from -0.7, where the product returns to rest (Q10). With an asymptotic floor it does not. So collapse depends on O10's floor enforcement, not on the product alone |
| 3.5/M11: root unique; loop gains -0.41, -1.405, -0.634, -0.108; rounds 59, none, 119, 26; eigenvalues -1 ± 1.185i | holds | Q12 |
| 3.5: "In the sum the loop keeps its gain whatever y_E does" | corrected | Linear edges only. With a Michaelis-Menten substrate edge the sum's gain is -1.405, -1.315, -1.248 at y_E = 0, -0.5, -0.9 (Q12): it moves through the root, but not by the factor (1 + y_E) |
| 3.6: where existence fails (B7, R3's capacity); "the only new non-settling case" is the balance (section 0: "one new non-settling case") | refuted (incomplete) | Section 3 F4. A positive loop with gain 0.8 at rest, through an e = 1 catalyst factor, has no fixed point once an activator factor of the same node rises (Q13: loop gain 1.067 at u_A = 1, none in [-1, inf)). The decided sum settles at +1.667. This is a second new case |
| 4/M12: gradients (0.52, 0, 0); (1.2, 0); exp(sum log) gives nan; torch.prod leave-one-out and zeros with two zeros | holds | Q14, torch 2.15.0 |
| 4: "For P1 and R nodes J is finite at every admissible state" | holds | f'(-1) = 1/e finite; denominators positive under the occupancy-consistent shares (Q15) |
| 5.1/M13: P1 keeps y >= -1; R1 too; inhibitor 0.0385; reversal -2.00 | holds, with a condition | Q15. The condition, derived here: every factor's weight w <= 1. A factor 1 + w f_e with w = 1.5 is -0.5 at x = -1, and two such factors at -1 give +0.25 - 1 = -0.75, a smaller loss than either alone (-1.5) (Q15). math's factors have w = 1, so the claim holds for them |
| 5.2/M14: e = H/(1 + H); ceilings 7.00 against 4.00; R1 ceiling 4.00 | holds | Q16 |
| 5.3/M15: additive S15 x = 0 at gain 1; 0.0059 and -0.0098 at 0.98 | holds | Q17, with the closed form x = (1 - g) u/(2 - g) |
| 5.3/M15: "A Michaelis-Menten map on the integrator's own path (z and w), e = 0.9, leaves x = 0.0623" | corrected | The script applies the map to node z's whole sum, f(w + x), which is node saturation and also bends the sensor input. With per-edge maps on the path edges w -> z and z -> w only (the accepted placement), x = 0.0553 (Q17). The conclusion (a map on the gain-1 path breaks exactness) holds |
| 5.3: a map on the sensor edge only keeps x = 0; the multiplicative integrator is exact with y_z = u, and has no fixed point at u = -1 | holds | Q17 |
| 6: R3's row "same at rest; differs where consumers saturate" | refuted | math's own M9: at y_p = 0.002 the balance gives 0.004008 and the decided pool (a = d = 1) 0.001333, ratio 0.333 (Q3). The decided pool cannot reproduce the balance's first-order response with finite weights (math 2.5 (a)). The R3 round also has a self-read the decided round lacks, so its Jacobian at rest differs. See F1 |
| 0/6: "Every candidate has the same Jacobian at rest as the decided sum" and "the stability test at rest [is] untouched" | refuted for R3 | F1 (first order) and F5 (stability verdict) |

## 2. design.md, its mathematical claims

The design pass's readings of the repository were checked by its own `cite_check_design.py` (113 quoted fragments).
This pass re-read only the lines its verdicts rest on (section 4).

| Claim (design.md) | Verdict | Evidence or correction |
| --- | --- | --- |
| 0 and 1.1: "Every form has the decided sum's slope at rest (M3), so nothing changes to first order", and "S0's near-rest result ... is unchanged" | refuted | F1. It fails for ALL-OF min (rows 1 and 7), for a SITE that holds a [compound] at an endogenous ligand's site (row 8), and for the balance at lambda = 0 (row 10) (Q3) |
| 1.3: the SUM fallback is justified because "the fallback is exact to first order whatever the true logic (M3)" | corrected | It holds where the true law is a product or a site over the same edges. Where the true law is a minimum there is no first-order agreement at rest (one input up gives 0, Q3). Where it is a balance, the first-order response differs (Q3). The justification must name which true laws it covers |
| 1.1 ROUTES: signed shares pi = W/e; Z3 "exact" (1.6e-14) | corrected | Exact against an independent-saturation law that saturates forward and reverse separately (Q24 reproduces -1.0000). The one-site reversible law is the SITE form with general W and s = (theta_S, theta_P) exactly (Q24: 5.3e-15). Signed ROUTES cannot match its product slope: they would need e_P >= 1.003 > 1 in every case drawn. F6 |
| Row 2: "What fixes the operator: the repository's own reading ... 'mass action' (LRE:54) ... The exponent-1 product is exactly the normalised rate law (M2)" | corrected | Under mass action (e = 1) the product is exact and the forms agree. Once the substrate edges saturate (e < 1), independent binding (P1) and a shared denominator (one site, SITE) are different laws, as F6 shows for the reversible case. The repository's mass-action reading does not choose between them. Which law holds **needs a Fable pass** (design's own Fable list omits this for row 2) |
| Row 3: rho per node; A3 representable, net flux -1.0000 (Z3) | holds as arithmetic | Q24, first line. The operator itself is corrected above |
| Row 4: an inhibitor with w = -theta/(1 - theta), e = 1 - theta gives 1/(1 + theta x) | holds | Q15: 0.0385 both ways |
| Row 6: with Gs lost the product gives -1.000 and option C -0.200 | holds | Q29 |
| Row 7 / Z7: min -0.500 and product -0.750 at (-0.5, -0.5) | holds | Q27. The minimum's lack of a Jacobian at rest is F1 |
| Row 8 / Z6: -0.818 against -0.900; ligand -1 gives -1 whatever the expression | holds | Q29. But the SITE changes the first-order slope by (1 - theta0) (Q3), so row 8 is not first-order-neutral: F1 |
| Row 10 / Z4 / C4: with a first-order sink of share lambda the sum with weights 1/lambda, (1 - lambda)/lambda is exact; loop slope -29.97; second root -12.11; log update -0.887514 | holds | Q25: residual 3.2e-15; -29.97; -12.112 (beyond f's pole at -1.25); -0.887514 |
| Row 10 / 5.3: a map on the production edge alone gives +0.2308 against +0.6 | holds | Q33 |
| Row 11 / C5 / Z2c: each K+ pore s = 0.636; two blocked give a denominator of -0.273 | holds | Q28, from MP's constants (`{"Na+": 20.0, "K+": 70.0, "Cl-": 20.0}`, MP:61) |
| Row 11 / Z2: R2 with the pool routes and the cross term is exact (4.6e-14 mV); "S3 ... Closed in form ... including the pool routes" | corrected | Exact only if each pool route's message is S_ion times the exact Nernst change of E (`m_pool = S_ion * dE` in the design script). The decided message is the linearised one (MP:14-15: "the law is used in its linearised form"). With it R2 errs by 0.08, 2.87, 1.40 and 4.55 mV at ion changes of -10, -50, +50 and +100 per cent. With a Michaelis-Menten message (e 0.5) the errors are 0.78, 5.34, 3.05 and 5.34 mV (Q22). Exactness needs a log map on `driving_force` pool edges: a fixed form per relation, so no new per-edge quantity, but not the accepted Michaelis-Menten map. F7 |
| Row 12 / Z1: the sequesters weight is the site share; +0.818 against +0.450 | holds | Q23: 7.1e-15 |
| Row 13 / Z11 / Z9: seed as a factor; renormalised shares make every single-target blocker complete | holds | Q29; algebra |
| 1.3 grain table: per node kind or relation type meets both readings; a partition of in-edges is per-edge structure | holds | logic |
| 1.4: under strict (ii), "a sourced e per edge (9.81 note (3)'s K and S0) is a new per-edge quantity"; the way round it is headroom plus fallback | corrected | F8. At FACTOR, SITE and R2 edges e is a function of the edge's physiological weight W, which the design already holds per edge (`edge_weight`). No K or S0 is needed there (Q31: 1.3e-15, 1.8e-15, 60.57 mV). Strict (ii) bites only at SUM and ROUTES edges with w ≠ 1, and only once the weights are physiological (prior O4) |
| 1.4 and 5.2 / Z10: e = H/(1 + H); a node's ceiling fixes only the product of its factors' ceilings, "e.g. (0.75, 0.5) or (0.875, 0.0)" | corrected (example) | e = 0 is outside 9.81's e in (0, 1] and makes a dead edge (f_0 = 0). An admissible second pair is (0.6, 0.6875), also 7.00 (Q16). The non-identifiability holds |
| C1: the stoichiometric coefficient is on the edge | holds | BPG:227 |
| C2: item 40 (5) replaced 37f's noisy-OR | holds | PR:4045-4046 |
| C7: row 9.81 is 18,650 characters, ceiling 19,000 | holds | Python `len` of OD line 201 = 18650; `LINE_LENGTH_CEILING = 19_000` (`tests/test_decision_log_integrity.py:28`). Draft row 3,443 characters, 14 markers |
| 2.1 / Z8: with the gene knocked out the rule gives R = -1 and the decided sum -0.5916; S = +2.3333 at lambda 0.3 | holds | Q30 |
| 2.2 B7: "A loop through SUM groups of e = 1 edges can still diverge" | refuted (incomplete) | F4: a loop through a FACTOR group's e = 1 factor diverges too, starting from a loop gain below 1 at rest (Q13) |
| 2.2 C2/C4 and 4.2: "Products add collapse states (M10)"; "With the decided sum the same network returns to rest" | corrected | F3 (Q10) |
| 4.1: where existence fails | refuted (incomplete) | F4 |
| 4.3: "This is a representation for the solver, not a different model: the fixed point is the same (Z4)"; 4.6: "Not needed for: the log-coordinate update ... it is the same fixed point, so it is engineering" | refuted | F5: the same fixed point, but a different verdict from the registered stability test, in both directions (Q26, Q26b). Which state a relaxation settles on, and whether the relaxation settles there, are model properties under item 40 (4) (PR:4029: "**Stable** means the relaxation settles on the state") |
| 4.3: the lambda = 0 joint round has moduli 0.63 to 0.81 | holds | Q25: sqrt(eps) = 0.6325, 0.8062 |
| 4.4: continuous-time eigenvalues -0.5 ± 0.39i, ± 0.63i, ± 0.59i | holds | Q33 |
| 4.4: collapse eigenvalues 0 | holds | Q10 |
| 4.5: "J is finite at every admissible state of rows 1 to 15" | corrected | Not at ALL-OF min ties, where the minimum has no derivative and only one-sided slopes (Q3). A tie occurs whenever the members move alike, including at rest. Not at a SITE or R2 denominator that reaches 0 under fallbacks (Q7, Q28) |
| 4.5 / Z12: the minimum's gradient picks one member; soft minimum (0.45, 0.55, 0) and shortfall tau log 3 = 0.055 | holds | Q27 |

## 3. The findings in detail

### F1. First-order agreement at rest fails for three of the proposed forms (derived here; Q3)

The claim holds for P1, P2, SITE over endogenous ligands, R2, the seed factor and the generalised blend: each has the
Jacobian at rest of the decided sum of the same edge maps (Q3: 5.7e-13 and 0.0). It fails for three forms.

1. **ALL-OF minimum (rows 1 and 7).**
   - At rest every member's availability is 1, so the minimum sits at a tie. Its directional derivative is
     D(d) = min_k(W_k d_k), which is not linear in d.
   - Q3: D(1,0) = 0, D(0,1) = 0 and D(1,1) = 1. So one member rising gives no first-order change, and both rising give
     one.
   - No linear map, the decided sum included, agrees with it to first order. This also bears on 4.5's "J is finite at
     every admissible state": at a tie the minimum has no J.
2. **A SITE that holds a [compound] at an endogenous ligand's site (row 8).**
   - The decided input is "occupancy is the magnitude" (PR:2546): y = -theta_c to first order.
   - The SITE gives 1 + y = 1/(1 + (1 - theta0) a_c), so y = -(1 - theta0) theta_c + O(theta_c^2).
   - So the slope changes by the factor 1 - theta0 (Q3: 0.80, 0.50, 0.20 at theta0 = 0.2, 0.5, 0.8).
   - This is the physiology N5 asks for. But it is a first-order change, so row 8 changes S0's near-rest result for
     every [compound] at such a site.
3. **The balance at lambda = 0 (row 10, R3).**
   - Linearised, the balance gives y_M = (y_p - y_E)/e. The decided pool gives (a y_p - d y_E)/(1 + d e). No finite
     weight makes them agree (math 2.5 (a)).
   - At y_p = 0.002 the balance gives 0.004008 and the decided pool at a = d = 1 gives 0.001333 (Q3). The decided
     pool's first-order response is a third of the balance's.
   - So math's table entry "same at rest" for R3 contradicts math's own M9. The R3 round also reads the node's own
     state, which the decided round does not, so its Jacobian at rest is different too.

**Consequence.** "The rule changes nothing to first order" is true only of the rows whose node law is a product or a
site of the same edges: rows 2 to 6, row 10 at lambda > 0, rows 11 to 13, row 14 where no endogenous ligand shares
the site, and row 8's expression factor. It is false for rows 1 and 7 where the
minimum is chosen, for row 8's competitor term, and for row 10 at lambda = 0. 1.3's justification for the SUM
fallbacks inherits the same limit.

### F2. Log coordinates and 9.81's review (ii) (derived here; Q1, Q21; reading OD:201)

The review: "The 1-Lipschitz claim holds for pointwise maps and for a minimum over members and fails for a gain that
depends on another state ... a product of two states has no 1-Lipschitz bound, so uniqueness is no longer guaranteed"
(OD:201).

- **What holds.** In z = log(1 + y) each Michaelis-Menten factor is a pointwise map with slope in (0, 1] (Q1), and each
  inhibitory factor one with slope in (-1, 0] (Q21).
- **What does not follow.**
  - The 1-Lipschitz claim the review tests is about the node's update. A node of k factors is a sum of k such maps in z,
    with no normalisation, so its log-row sum reaches k. Two factors near complete loss give 1.98 (Q21).
  - A normalisation that brought the row sum to 1 (exponents that sum to 1) would turn the product into a geometric
    mean, which is a different law (Q20).
  - So log coordinates replace "no bound" (an e = 1 factor multiplies an unbounded state) by "bound k". They do not
    give 1, and M10 shows that uniqueness is indeed lost.
- **Verdict.** The review's conclusion stands. "Answered in part" is fair only as "a bound of k per node, 1 per
  factor".
- **The registration has already given up uniqueness.** That reading holds: "from the saturation commit on the solver
  does not assume uniqueness" (PR:4129-4130). But the state read is the branch from rest (PR:4045-4046), not 37f's
  noisy-OR (PR:3144) that math quotes.

### F3. The collapse state is not specific to products (derived here; Q10)

math compares the product network of M10 with a sum whose shares are (0.5, 0.5). That sum's Jacobian at rest has
eigenvalues ±0.5; the product's has ±0.7071 (Q10). The decided linearisation of "node 1 requires nodes 2 and 3" has
w = 1 on each edge (W = e), which gives the product's eigenvalues. Q10 runs that sum under the three floor
enforcements the prior report lists as open (O10: "asymptote, the exact value of an edge map or a hard clip"; prior
report line 533).

| Node 1 | Rest eigenvalues | Collapse a fixed point | From -0.5 / -0.7 / -0.95 | After the ramp of u2 to -0.95 and back |
| --- | --- | --- | --- | --- |
| Product | ±0.7071, 0 | yes | rest / rest / collapse | collapse |
| Sum, w = 1, floor as a clip | ±0.7071, 0 | yes | rest / **collapse** / collapse | collapse |
| Sum, w = 1, asymptotic floor s/(1 - s) | ±0.7071, 0 | no | rest / rest / rest | rest |
| Sum, shares 0.5 (math's comparator) | ±0.5, 0 | yes, but unstable | rest / rest / rest | rest |

So the like-for-like decided sum with a clip has the same stable collapse, and a larger basin. Whether products
"bring" collapse depends on how 37f (2)'s floor is enforced. What products do bring is a collapse that holds without
any clip, through the factor 0. design's 4.2 and 2.2 (C2, C4) inherit this.

### F4. Products can remove the fixed point of a loop that is stable at rest (derived here; Q13)

Take a reaction v = (1 + y_E)(1 + f(y_A)) - 1, catalyst E times activator A (rows 1 and 4). Its product goes to a pool
P = v whose sink lies outside the graph (row 10, lambda = 1). P induces E with gain g = 0.8 (rows 9 and 5, SUM). The
activator is held at u_A.

- **Decided sum of the same maps**: v = g v + f(u_A), so v = f(u_A)/(1 - g). It is finite for every u_A, since the
  loop gain is 0.8 everywhere.
- **Product**: v = (1 + g v)(1 + F) - 1, with F = f(u_A). The loop gain is g (1 + F).
  - While g (1 + F) < 1, v = F/(1 - g(1 + F)): 0.7143 and 5.0000 at u_A = 0.2 and 0.5, against the sum's 0.4545 and
    1.0000.
  - At u_A = 1.0 the loop gain is 1.067. The only root is F/(1 - g(1 + F)) = 0.333/(-0.0667) = -5.0, below the floor.
    With the floor as a clip there is no fixed point in [-1, inf), and the round passes 1e8 at round 261. At u_A = 3.0
    it does so at round 72 (Q13).
  - The decided sum settles at +1.667 and +3.000 in those two cases.

The mechanism: a product multiplies the slope of every loop through the node by the node's other factors, and an
e = 1 factor (a catalyst, an `encodes` amount) has no ceiling. This is not math 3.6's B7 case, a loop whose slope
exceeds 1 already. design's version of the list ("a positive loop through SUM groups of e = 1 edges", 4.1) excludes it
by wording. It is a second new non-settling case beside the balance's capacity case. Whether the graph holds positive
loops through a catalyst factor whose node has a rising activator factor **needs a Fable pass**.

The same multiplication acts on negative loops. Q12 shows a falling factor weakening one. A rising factor strengthens
it, which for a loop of three or more nodes can cross the oscillation threshold (not checked here).

### F5. The log form of a pool is not neutral: it changes the registered stability verdict (derived here; Q26, Q26b, Q32)

- **The two forms of the same pool.** Sum form: dy_M/dt = F_M - y_M = (P - C)/lambda, with P = 1 + y_p and C = lambda
  (1 + y_M) + (1 - lambda)(1 + y_v). Log form: dz_M/dt = log P - log C, which in y is dy_M/dt = (1 + y_M)(log P -
  log C).
- **At a root (P = C).** The log form's row of J - I is the sum form's row times delta = lambda (1 + y_M)/(1 + y_p),
  the sink's share of the outflow. Q26 checks this: the ratio is 0.33333 in every entry, against 0.33333 predicted.
- **So the log form gives the pool node a rate delta in (0, 1).** Item 40 (4) judges stability "under equal response
  rates" (PR:4029-4030), so a per-node rate changes the model being judged, not just the solver.
- **Q26b**, networks whose M row is the pool's own and whose consumer row has +e on M:
  - at lambda 0.5, the sum form is stable (largest real part -0.032) and the log form unstable (+0.043);
  - at lambda 0.1, the sum form is unstable (+0.033) and the log form stable (-0.062).
- **Q32**: uniform damping scales every row and never changes the verdict (-0.0317, -0.0158, -0.0032). A rate on one
  node does (+0.0431 at 0.5). So the analogy with the damping that "never moves the fixed point" (PR:4125-4126) does
  not carry over.

At lambda = 0 there is no sum form. The log-integrator's step size there is the node's rate, and the verdict depends
on it in the same way. So the step size is a modelling choice, which the prior report's C1 (rates are unsourced)
covers, and 4.6's "Not needed for" list is wrong to include it. The same reasoning applies to any per-node change of
the round's form that keeps the fixed point.

### F6. Reversible reactions: one-site law or independent routes (derived here; Q24)

Normalise the one-site reversible Michaelis-Menten rate, v = (S' - rho P')/(1 + sigma S' + pi P'), with S' = 1 + x_S,
P' = 1 + x_P and rho the resting reverse-to-forward ratio. Then

    v/v0 - 1 = (W_S x_S + W_P x_P)/(1 + theta_S x_S + theta_P x_P),
    W_S = 1/(1 - rho) - theta_S,   W_P = -rho/(1 - rho) - theta_P,

with theta_S and theta_P the enzyme's resting fractions bound to S and to P. This is exactly design's SITE group with
general W and s = theta (Q24: 5.3e-15).

Signed ROUTES fix pi_f = 1/(1 - rho) and pi_r = -rho/(1 - rho). To match the product's slope at rest they need
e_P = 1 + theta_P (1 - rho)/rho > 1, which no Michaelis-Menten edge has (Q24: the minimum over 2000 cases is 1.003).

So row 3's operator is not fixed by the repository once edges saturate:

- LRE:128-129's "Linearised mass action gives dv = k_f dS - k_r dP" is the e = 1 case, where both forms agree;
- with saturation, ROUTES is exact for a law that saturates forward and reverse independently, and SITE for the
  one-site law.

Which law holds per reaction **needs a Fable pass**. The same question arises for row 2's multi-substrate reactions:
independent binding (P1) or a shared denominator.

### F7. R2 with the pool routes needs a log map on the pool edges (derived here; Q22)

With conductance changes x_k and ion potentials moved by dE_ion, the potential is

    V - V0 = [sum_k W_k x_k + sum_k s_k dE_ion(k) + sum_k s_k x_k dE_ion(k)] / (1 + sum_k s_k x_k).

This is design's formula with m_ion = S_ion dE_ion, and it is exact (Q22 reproduces the design's exactness). But dE is
(RT/zF) ln(c_out'/c_in'), a log of the pools' fractional changes. The decided pool edge carries the linearised
message (MP:14-15), and an accepted Michaelis-Menten map cannot equal ln(1 + x), which diverges at x = -1.

Errors with ion 0's inside concentration changed and channel 0 half blocked (test values, RT/F = 26.7 mV):

| Change inside | Exact (mV) | Linearised message | Michaelis-Menten message (e 0.5) |
| --- | --- | --- | --- |
| -10% | 19.023 | 18.944 | 18.241 |
| -50% | 27.742 | 24.877 | 22.405 |
| +50% | 11.446 | 10.044 | 14.494 |
| +100% | 7.179 | 2.627 | 12.516 |

So "closed in form" holds only with a log map on `driving_force` pool edges. That map is a fixed form per relation
type, so it meets both readings. But it is a third edge map beside the linear and Michaelis-Menten ones, and it is not
in 9.81's or the owner's accepted list.

### F8. Under strict reading (ii), FACTOR, SITE and R2 edges need no sourced constant (derived here; Q31)

Each operator ties the edge's saturation constant to its slope at rest, which is the edge's physiological weight W
("a steady-state gain is an elasticity times a flux share", the prior report's O4 quoting the study sheet):

- **FACTOR** (route share 1, w = 1): W = e, so e := W. Q31 checks it against the single-substrate law: 1.3e-15.
- **SITE**: an agonist (w = 1) has W_A = 1 - theta_A, so s_A = 1 - W_A; a competitor has W_j = -theta_j, so
  s_j = -W_j. Q31: 1.8e-15.
- **R2**: s_k = W_k/(E_k - V0), with E_k per ion. Q31 gives 60.57 mV, as design's Z2c also reads.

So, given the weights the as-decided design already holds per edge (`edge_weight`), at their physiological values,
these operators add no per-edge quantity even under reading (ii). No K or S0 per edge is needed there.

Where (ii) still bites:

- SUM edges with w ≠ 1, whose (w, e) are two numbers;
- ROUTES, where pi = W/e needs e;
- the choice of which in-edges form which group, where relation types do not fix it (design 1.3).

All of this rests on prior O4 (physiological weights), which design rightly calls a prerequisite (B6).

## 4. The two readings of "It can't be a separate param per edge", option by option

(i): no new learned parameter per edge. (ii): no new per-edge quantity of any kind, beyond what the as-decided design
holds per edge. This section re-assesses math 6 and design 1.2 and 1.4 with F1 to F8. "Held" includes `edge_weight`
at its physiological value (prior O4), which design makes a prerequisite.

| Option | (i) | (ii) | What the verdict rests on, and any hidden per-edge quantity |
| --- | --- | --- | --- |
| P1 / FACTOR, exponent 1 | meets | meets, given O4's weights | e := W at a factor edge (F8, Q31). Without physiological weights, (ii) needs a per-edge e. Node headroom fixes only the product of the factor ceilings (Q16), so the rest falls to the per-relation-type fallback |
| P1 with the stoichiometric exponent | meets | meets | the coefficient is held on the edge (BPG:227); math's "fails (ii)" is refuted. That the kinetic order equals it **needs a Fable pass** |
| P2 / ROUTES over relation-type groups (isoforms, e = 1) | meets | meets | pi = W when e = 1 |
| ROUTES with signed shares (row 3) | meets | meets with rho per node, but corrected (F6) | Signed ROUTES fit only an independent-saturation law. The one-site law is SITE with W_S, W_P and s = theta. With rho per node, theta_S = 1/(1 - rho) - W_S and theta_P = -rho/(1 - rho) - W_P, so it too needs nothing per edge |
| ROUTES needing route membership or isoform-specific e | meets if sourced | fails | as math and design say |
| R1 / SITE | meets | meets for s (s from W, F8); fails for the site annotation unless held | which edges share a site is per-pair structure (design 1.3). The first-order change of row 8 (F1) is physiology, not a parameter |
| R2 at `VM_c` | meets | meets for s (s = W/(E - V0)); the pool edges need a log map (F7) | the log map is a form per relation, not a quantity. The per-pore conductance split (design 1.3 (h)) is a per-edge quantity unless an equal split is ruled |
| R3 / balance | meets | meets (lambda per node; consumer shares from W) | It needs a self-read: a change to the round's form, not a parameter. Its log form sets a node rate that changes the stability verdict (F5). A second unsettling case beside it: F4 |
| ALL-OF (min or product) | meets | meets (class per node) | The minimum breaks first-order agreement (F1). A minimum at a tie has no derivative |
| Seed as a factor | meets | meets | it needs absolute occupancy (Z9), against 37k's renormalisation |
| G (learned blend per relation type) | meets | meets | identifiability depends on the head slope and N (Q18) |
| e from a node's headroom (design 1.4) | meets | meets | one saturable in-edge only. With several, the split is a rule (Q16) |

**On a "no new parameter" claim that hides a per-edge constant.** None of the claims of section 6 of math or 1.2 of
design hides one, with two exceptions:

- math's "exponent fails (ii)" errs the other way (the coefficient is held);
- design's "closed in form" for R2's pool routes needs a new edge map. That map is not a per-edge quantity, but it is
  not the accepted Michaelis-Menten map (F7).

The quantities that would be new per edge under (ii) are the ones both reports name:

- route membership beyond relation types;
- isoform-specific constants;
- a site annotation per pair;
- a conductance split per pore;
- K and S0 at SUM edges with w ≠ 1, where F8's recovery from W does not apply.

## 5. Needs a Fable pass, and what was not established here

**New Fable questions raised by this pass** (none answered here):

1. Which reactions follow a one-site reversible law (SITE) and which saturate forward and reverse independently
   (ROUTES) (F6). The same question for multi-substrate reactions: independent binding (P1) or a shared denominator.
2. Whether the graph holds positive loops through a catalyst (e = 1) factor whose reaction also has a rising activator
   or substrate factor. There, products remove the fixed point (F4).
3. Whether the ion pools' messages to `VM_c` should carry the Nernst log form (F7).

**Not established here.**

- No count on the v5 graph: it is not on disk (design section 8), so how often F1's three forms, F4's loops or F5's
  verdict flips would occur is unknown.
- Q26b's networks are Jacobians at rest with the pool's and the consumer's rows set from the forms and the other rows
  random. They show the verdict can flip for a structure the rule allows. No full nonlinear typed network was built.
- Design's shunt rows (Z2) and its 113 citation checks were not re-run. The citations this pass relies on were re-read
  at their lines: OD:201; PR:3144, 4029, 4045-4046, 4125-4126, 4129-4130; BPG:227, 409-410, 437-438; MP:14-15, 61,
  172-174, 494-495; LRE:128-129; `tests/test_decision_log_integrity.py:28`.
- F4's oscillation counterpart (a rising factor pushing a negative loop of three or more nodes past the threshold) was
  argued, not computed.

## 6. Checks run

- `refute_math_checks.py` (Q1 to Q34), `python -I`, exit 0, output `refute_math_checks_output.txt`. Imports no sibling
  script. Q28 reads `membrane_potential.py` through its functions. Q14 uses torch 2.15.0.
- `refute_math_checks_q26b.py`, `python -I`, exit 0, output `refute_math_checks_q26b_output.txt`: the structured
  search for stability-verdict flips (found in 16 draws).
- Line checks with `grep -n`, `sed -n` and Python `len` on the worktree at `666599cc`. Nothing in the worktree was
  edited.

| Id | What it checks |
| --- | --- |
| Q1 | M1 log-slope, concavity, limit, 1/e |
| Q2 | M2 rate law |
| Q3 | M3, plus F1's three failures |
| Q4 | M4 |
| Q5 | M5 |
| Q6 | M6 and R2 with a constant current |
| Q7 | M7 |
| Q8 | M8 |
| Q9 | M9, plus the log update's slope tending to 1 |
| Q10 | M10 and F3 |
| Q11 | math 3.3 |
| Q12 | M11 and the sum's gain |
| Q13 | F4 |
| Q14 | M12 |
| Q15 | M13 and w > 1 |
| Q16 | M14, Z10 |
| Q17 | M15, node against edge |
| Q18 | M16 and the head |
| Q19 | M17 |
| Q20 | M18 |
| Q21 | M19 and F2 |
| Q22 | F7 |
| Q23 | Z1 |
| Q24 | Z3, F6 |
| Q25 | Z4, C4 |
| Q26 | F5 identity and an unstructured flip |
| Q27 | Z7, Z12 |
| Q28 | Z2c and the passive potential |
| Q29 | Z5, Z6, Z9, Z11 |
| Q30 | Z8 |
| Q31 | F8 |
| Q32 | uniform damping against a node rate |
| Q33 | design 4.4 eigenvalues, 5.3's +0.2308 |
| Q34 | M9's rates and the third case |
