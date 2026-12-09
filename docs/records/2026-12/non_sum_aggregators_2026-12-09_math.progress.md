# math.progress.md (aggregators_1209, Opus 5.5, 9 December 2026)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> The working log of the Opus 5.5 pass (not Fable) that wrote
> `docs/records/2026-12/non_sum_aggregators_2026-12-09_math.md`; the filing note of that file says whether the pass
> finished, what checked it, and where each scratch name it uses is filed. Paths in it to the session's scratch
> directory name its working copy, which is not kept.

Task: mathematics of non-sum aggregators (P1, P2, R1, R2, R3, G) under the owner's 9 Dec rulings (per-edge saturation;
no saturation at integrator nodes) and the constraint "It can't be a separate param per edge". Not research: no
literature, no web. Worktree record-answers-1208 @ 666599cc, read only.

## Log

1. Read prior report settle_point_decided_1208/report.md sections 0, 1a (A1), 1b (B1-B7), 1c, 2, 4, 5 (lines 1-759).
   Showed: A1 S1 (-0.25 both cases; decided node gives 0), S2 y=-1/(1+e d) (-0.5525 at e=d=0.9; -0.917 at 0.3;
   -0.787 at e=0.9,d=0.3), S3 (60.57 exact, 65.54 sum of edge maps, 10.82 linearised; conductances 1,0.3,0.1),
   S18 (1.70 summed vs 0.929 joint, affinity ratios 9 and 4), S15 (integrator, gain 1 gives x=0). B1: edge MM with
   e = 1 - share reproduces single-channel blocks exactly. Next: read prior check scripts for S1,S2,S3,S15,S18 setups.
2. Read prior synthesis_checks.py (S0-S24 setups): S1 exact (1+x)(1+y)-1; S2 loop y_v = u + e y_S, y_S = -d y_v;
   S3 g=(1,0.3,0.1), E=(-90,50,-70) mV, edgeMM(k,x)= w e x/(1+(1-e)x) with e=1-s_k, w e = s_k (E_k-V0);
   S15 x=u-z, z=g w + x, w=z; S18 a=9, b=4. departures.md D2 (lines 224-246): reaction = enzyme x substrate term.
3. Read PR:3080-3180 (37e, 37f, 37g) and PR:4110-4170 (item 42). Key: PR:4129-4131 "from the saturation commit on
   the solver does not assume uniqueness"; 37f (1)-(7) PR:3131-3141.
4. Read OD:201 (row 9.81) folded: review (ii) "a product of two states has no 1-Lipschitz bound"; two-pass gate;
   6 Nov (2) f(x)= e x/(1+(1-e)x), f'(-1)=1/e; (3) per-edge spec "K; S0; e"; (4) level 1/level 2; "a statistic taken
   across the messages into a node must be odd" (MIXTURE_STATISTICS).
5. Read build_physiology_graph.py:430-442 (self-loops skipped at 437-438), LRE:170-199 (MIXTURE_STATISTICS comment;
   power_mean with learned exponent per node type), docs/nonlinearity_inventory.md:17-80 (cases 1-10; case 2 "scaling the
   endogenous ligand's state rather than adding to it"), LRE:25-140 (relations: catalyzed_by, substrate_of,
   depletes_substrate, product_opposes; "in-degree normalisation reads isozymes as partial redundancy").
   Next: grep for per-edge attributes held (edge_weight, stoichiometry), SS:56, SS:345, SS:368-371, BCP:99-100, OD:217,
   OD:232; then write math_checks.py.
6. Read LRE:1178-1192 (edge_weight "is a per-edge magnitude, item 13's conductances among them"; enters as a share
   sign*w/sum(w at target); depletes_substrate inherits the substrate edge's weight), SS:56 (seed -1 for a loss),
   SS:345 ("a steady-state gain is an elasticity times a flux share"), SS:368-371 (PAM product; occupancy before loop),
   BCP:99-100 (two parts on one node: sum of signed magnitudes), OD:232 line-fold 41 ("the conductance edge's weight is
   g_i |E_i - V_rest| / g_total"), OD:217 (9.97: "the linearisation of the conjunction at rest"), OD:230 (9.110
   fractional reading, input weight fixed at 1, floor at -1 with no base state). Stoichiometry: parsed in
   human_gem_corrections.py:188-196 from the source model; no graph edge attribute found by grep in graph/*.py.
   torch 2.15 available (for a prod-backward check). Next: write report skeleton, then math_checks.py M1-M17.
7. Wrote math_checks.py (M1-M17) and ran it (python -I; output math_checks_output.txt, exit 0). Results:
   M1 log-elasticity closed form matches (7.9e-5 FD error), range (0,1]; linear slope up to 1/e; phi concave.
   M2 P1 = normalised rate law (1.8e-14). M3 same Jacobian at rest; P1-sum cross term e_i e_j; R - edge maps
   -(W_i s_j + W_j s_i); G lambda e_i e_j. M4 S1: P1 exact (-0.25 both at e=1; 0 and -0.40 at e=0.5); sum 0;
   R 0. M5 S2: P1 -1 exactly; decided per-edge MM sum -0.5647/-0.9300/-0.7913. M6 R-form exact to 1.6e-13 mV;
   S3 60.57/60.57/65.54/10.82. M7 S18: R 0.9286, summed 1.70, independent sites 0.98; agonist change -0.8667 exact
   both; competitive inhibition R-form exact 8.9e-15; joint e 0.75 vs alone 0.5. M8 P2 isoforms; shares = weights.
   M9 R3: decided pool can't match balance for finite d; log update rate 1-eps_bar in [0,1); additive update left the
   domain in the low-production case; no steady state when capacity exceeded. M10: 2-node product loop: interior root
   unique, collapse stable iff no interior root; 3-node autocatalytic: rest and collapse both stable, saddle at
   y1=-0.8889, ramp hysteresis ends in collapse. M11 negative loop unique; undamped round fails at loop gain -1.405;
   factor (1+y_E) shrinks the loop. M12 torch.prod backward correct with one zero; exp(sum log) gives nan.
   M13 floor automatic for P1/R1; net-flux group goes below -1; R-form fallback sum s = 1.5 gives denominator 0.
   M14 ceilings. M15 integrators: MM on sensor edge keeps x=0; on own path 0.0623; multiplicative integrator exact.
   M16 SE(lambda) binary moderate 0.53-0.59, large 0.11-0.14, one input inf; 3.6% pairs reordered.
   M17 exponent vs multiplier. Added decided-sum comparison to M10. Next: write report math.md section by section.
8. Added M18 (generalised mean second order (p-1)/2 Var_pi(m); conserved pair as a shared denominator, exact).
   Report math.md: header and section 1 (setting, notation W = w e, s = 1 - e, per-edge holdings, oddness) written.
   Next: section 2 (candidates P1, P2, R1, R2, R3, G).
9. Wrote section 2.1 (P1) and 2.2 (P2) of math.md. Next: 2.3 R1, 2.4 R2, 2.5 R3, 2.6 G.
10. Wrote sections 2.3 R1, 2.4 R2, 2.5 R3 (incl. A13 side result), 2.6 G. Next: verify PR:4161-4162 and LRE:51-53
    citations; then sections 3 (existence/uniqueness/log coordinates), 4 (gradients), 5 (floor/headroom/integrators).
11. Corrected PR:4161-4162 to PR:4160-4161 (item 40 (4) reading). Located PR:3144 (only stable roots, noisy-OR),
    PR:3148 (generous search), PR:4129-4130 (no uniqueness from the saturation commit). Added M19 (inhibitory factor
    log-slope in (-1,0]; weighted-norm certificate rho(B) < 1 with convergence from 30 starts). Next: section 3.
12. Wrote section 3 (log coords, review (ii), cycles, counterexample, negative loops, existence), 4 (gradients),
    5 (floor, headroom, integrators). Next: verify citations PR:4140-4141, PR:4146-4147, PR:3149-3151, LRE:120-126,
    PR:3136; then sections 6 (table), 7 (Fable), 8 (owner), 0 (brief).
13. Fixed citations: PR:4135 (float64), PR:4140 (adjoint), PR:3151-3152 (two-sided bound), LRE:127-139 (reversal comment).
14. Wrote sections 6 (table), 7 (Fable list), 8 (owner list). Next: section 0 (brief), replace placeholder; final check of output file and handback.
15. Wrote section 0 (brief) in place of the placeholder. Next: final consistency read of numbers against math_checks_output.txt, then handback.
