# departures progress log (Opus 5.5, 8 December 2026)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> The working log of the Opus 5.5 pass (not Fable) that wrote
> `docs/records/2026-12/settle_point_as_decided_2026-12-08_departures.md`; the filing note of that file says whether the
> pass finished, what checked it, and where each scratch name it uses is filed. Paths in it to the session's scratch
> directory name its working copy, which is not kept.

Task: list departures of the as-decided settle point from the physiological steady state surviving perfect graph and
parameters, excluding one-gain-per-relation and any parameter-count argument. Read-only on the worktree
/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208. Not research (Opus): repository readings,
derivations here, or "needs a Fable pass".

## Log
- step 0: created output dir; prior reports in ../settle_point_1208/: definition.md (780 lines), inventory.md (1083),
  refute_counter.md (664), refute_evidence.md (377), history.md (472). Next: read definition.md sections 2, 3.3-3.5.
- step 1: read ../settle_point_1208/definition.md lines 1-654. As-decided: sec 2 (37f (1)-(7), 40 (1)-(7), 42), sec 3.3
  table, 3.4(a) stepped vs registered test. Five open choices (2.1): node/edge saturation, form & slope, gain
  parameterisation without clamp, replacement scaling, place of b and pH inside loop. Next: rest of definition, then
  refute_counter sec 7 (M1-M8), refute_evidence.
- step 2: read definition.md 654-781 (3.4 (b) three-node ring 8 vs 24.2; 3.4 (c) settle guarantee; 3.5 form, history,
  time, dosing) and refute_counter.md whole. M1-M8 in sec 7. Withdrawn-claim watch list: unit-dependent amplification,
  integrator non-isolated roots, scalar averaging examples (1.8x). Note: refute_counter's sec 1-2 argue the score is
  rank-only; owner (3) now says better fit to true physiology is what the task needs, so the rank-only absorption
  argument is not the criterion; but item 38 (a) absorption is still asked for each departure. Next: refute_evidence.
- step 3: read refute_evidence.md whole. Withdrawn/restated: chain amplification and downstream>seed (unit-dependent;
  only fixed units matter, and decided floor/headroom fix units only under 9.110 reading); head cannot restore;
  scalar averaging (1.8x, 6.0 vs 3.33); integrator non-isolated roots (integral feedback in loop is isolated, J_Phi
  [[0,-1],[1,1]], eig 0.5+-0.866i); (b3) sign evidence; "no OD row" for equal rates (9.153 holds it). Stand: entry-edge
  exemption breaks max-norm contraction on drug-entry graphs; stale comments LRE:1794-1795, ER:289-290. Next: inventory
  (c),(f),(g),(k) and then the repository text of 37f/g/h/k, 40, 42 and rows.
- step 4: read PR 3125-3165 (37f), 3167-3204 (37g), 3206-3239 (37h), 3355-3392 (37k), 3575-3610 (38 heading, (a)-(c)),
  3989-4073 (40), 4113-4165 (42). Key quotes: 37f (1)-(7); 40 (1) genes "read at its full level alone, the steady state
  of 37f reached from rest"; 40 (4) stability and fold and oscillation; 40 (5) branch from rest; 42 (3) q=0.9 guarantee
  "while the gain clamp stands"; 42 (1) "from the saturation commit on the solver does not assume uniqueness"; 38 (a)
  "held out of training whole". 37k: dispersion clearance model, universal clearance node, "Dose enters through
  concentration". Next: OD rows 9.81, 9.112, 9.118, 9.138, 9.153, 9.157, 9.158.
- step 5: read OD:201 (9.81) whole. Key: review (ii) "a product of two states has no 1-Lipschitz bound" (cases 2,4,6,9,10);
  (iii) multistability excluded by contraction as built; session reasoning 6 Nov (2) MM edge f(x)=e x/(1+(1-e)x),
  f(-1)=-1, falling branch slope 1/e; (3) "Saturation belongs to the edge, not the node" - not ruled. Status: ruled and
  registered not built; count 3 definition open. Next: rows 9.112, 9.118, 9.138, 9.153, 9.157, 9.158.
- step 6: read OD:238 (9.118 chronic exposure, design open), OD:259 (9.138 deferred), OD:263 (9.153; "stable means the
  relaxation settles under equal response rates" owner-confirmed), OD:267 (9.157; (b) clamp & divisor move to the
  saturation commit), OD:232 (9.112 VM_c: ruled (1)+(3): conductance edges weight g_i|E_i-V_rest|/g_total under
  driving_force, pool edges pump-clamped sensitivities; stated limits: carrier gap, shunt ("no edge into a scalar VM_c
  represents it"), pump current, cross-ion Cl shift, volume, calcium; extracellular pools weight 0 at the registered
  steady-state readout). Next: 9.158 and study sheet as-decided passages.
- step 7: read SS:9, 26, 56, 62, 72-76 and figure docs/study_sheet_figures/05b_encoder_as_decided.png. Figure: "Sustained
  input u: Seed sign x magnitude x a positive weight per channel, as built"; "Signed normalised adjacency S: Edge signs
  and weights as in the built encoder"; headroom "(maximum - rest) / rest, each gating curve read at -72.6 mV";
  "Stable: every eigenvalue of the map's Jacobian has real part below 1 (40 (4))"; "Channel expansion and node gate ...
  not changed by item 37". 9.158 scanned (head; reach threshold 1e-10; attention with |v| key). Next: SS 160-260, 337-380.
- step 8: read SS:176-200 (data-flow table; u "A chronic exposure ... steady drug occupancy at a maintenance dose";
  h "contains no receptor adaptation"), SS:240-256 (lanes; "One lane's response reaches another only through the shared
  extracellular pool"; 9.112 decided pool shares pump-clamped, in mV, not rescaled; outside pools weight 0), SS:337-380
  (concept 2 "D cancels at steady state"; label-class table "full fixed point of the mean dose"; concept 3 cases 1-8).
  Next: 37e headroom text, item 29 occupancy, 37m.
- step 9: read PR 3090-3124 (37e: headroom "(maximum - rest)/rest", one value per node not per region, at -72.6 mV) and
  PR 2474-2500 (29: occupancy C/(C+Kd) a model input). Next: inventory (c), (f), (g), (k) for conservation, integral
  control, pool and boundary content (re-derive, not copy).
- step 10: read inventory (c), (f), (g), (k) (lines 324-420, 559-660, 798-860). Re-derive rather than copy; note
  inventory's (f) "non-isolated" claim is withdrawn (refute_evidence 2.6) and the g1 scalar 6.0 vs 3.33 example is
  withdrawn. Next: grep PR/SS/LRE for entry edges and currency rule as decided; then start computations.
- step 11: read PR 37j (3298-3330), 37m (3443-3470), figure 04b_drug_exposure_as_decided.png. Figure: "seed split by
  theta", theta=0.80/0.33/0.05 -> seed 0.68/0.28/0.04, "shares renormalised to 1 per drug"; (1) "Labels are not
  dose-resolved, so a sweep of concentration gives the readouts (the ramp, (6))"; (6) "Levels k/N of the full exposure".
  37k: "the sourced-ratio version renormalised to 1 per drug"; "a concentration sweep gives the multiple readouts".
  Candidate new departure: renormalisation to 1 per drug + ramp in input units vs concentration. Next: PR 2540-2550.
- step 12: PR 2536-2552 (29: "Off-targets all enter the input at their occupancy ... occupancy is the magnitude") vs
  PR:3367 (37k: "the sourced-ratio version renormalised to 1 per drug"): two registered texts on the input magnitude.
  Plan drafted: 22 departures (D1-D22). New candidates found: floor at -1 on reversible-reaction net flux; pH weight /
  bottleneck multiplying the deviation; drug-level change distributed by theta not theta(1-theta); ramp direction fixed
  in input units vs concentration sweep. Next: check LRE for pH weight on the deviation, currency rule, self-edges.
- step 13: code read. LRE ~1766 `state = state * bottleneck...` and ~1768 `state = state * self.compartment_ph_weight(settled)`:
  both multiply the deviation. LRE:35-37 currency metabolites "receive the response but do not pass it on".
  build_physiology_graph.py:437-438 and the interaction loop skip self-loops ("if source == target: continue").
  Next: numeric checks script (checks.py) for C1-C17.
- step 14: read ER:1-86 (prototype docstring), 209-252 (anderson_fixed_point type II), 420-505 (_settle: Anderson kept
  only if relaxation_growth_rate < 1, else plain relaxation from same warm start; fold test only where still bistable at
  earlier level; oscillation read by find_cycle on the plain relaxation). Written report header (scope section).
  Next: checks.py.
- step 15: ran checks.py (C1-C7) -> checks_output.txt. Results: ridge test fails for product and ratio; M1 e=d=0.9 linear
  h_v=-0.5525, through stand-in S -0.5351 (exact -1); stand-in S(-1)=-0.7616 (soft floor). M5 test values: full-block
  exact/linear = g_tot/(g_tot-g_k) = 3.5, 1.27, 1.08; same linear value 0.8163 gives exact 0.8791 vs 0.8381 (no node map).
  Moiety: exact cycle G has eigenvalue 1 (refused by Re<1); leaky symmetric limit conserves the unweighted sum, wrong
  unless a=b; a=0.2,y1=-1 exact yA=+4 vs 0.5. Integral: z<->w loop of gain exactly 1 accepted (eig 0) and adapts
  linearly; saturating loop nodes lose adaptation (x=0.0155 at u=0.3, 0.177 at u=0.8); loop gain 0.81 gives x/u=0.16.
  Pool: mean of S over lanes 0.482 vs S(mean) 0.762. Ring bounds 8 and 24.2 confirmed; reverse example found (stable
  equal rates, unstable at rates (7.9, 13.9, 0.057)); equal-rate cycle midrange vs (1,1,10) steady state differ.
  2-node loop c=2: J_Phi eig +-1.968i; undamped round cycles (midrange 0.036, 0.006 vs fp 0.0805, 0.1597); step 0.5
  cycles, <=0.2 settles; prototype Anderson converges to fp in 17 evals (but prototype rejects it: stepped growth>1).
  Next: checks_b.py for C8-C17 and M2.
- step 16: ran checks_b.py -> checks_b_output.txt. C8 landing from the same start differs between rates (1,1) and
  (10,1); undamped round shows its own in-phase state. C9: cooperative loop: every solver (round, flow at 3 rate sets,
  ramp, prototype Anderson m=5,2) lands on the low root (consistent with monotone-systems derivation) -> M6 needs a
  mixed-sign example; searching. C10 periodic rest: mean x 1.666 (slow), 1.176 (w=1), 0.999 (fast) vs u/<k>=1.
  C11: mean occupancy 0.4545 vs at mean 0.5, peak 0.643. C12a G_eff off-support entries -0.074, 0.050, -0.050 plus
  diagonal; C12b Hill mixture max error 0.049; C12c tail order reversal 0.023 vs 0.212. C13: exact occupancy change
  relative (0.386, 0.508, 0.106) vs decided (0.678, 0.28, 0.042); ramp level 0.1 direction (0.846, 0.139, 0.015) vs
  (0.678, 0.28, 0.042). C14 net-flux reversal -2.0. C15 pH/deviation: -0.5 vs 0. C17: 1/(1-J)=104 at 1e-4 from fold,
  residual 2e-12 allows 2.1e-10 > 1e-10 reach threshold. M2: push -0.5 from baseline -0.5 gives -0.28 vs -0.46.
- step 17: M6 example found (m6_search.py, m6_verify.py, outputs saved): 3-node mixed-sign planted system (H=10,n=2,
  u=(-3,0,0)): flow from rest at 4 rate sets and prototype Anderson -> state (-0.995,-0.031,0.235), Re max 0.0019
  (registered-stable) but |eig| 4.56; undamped round, steps 1/0.5/0.2, and a 20-level ramp at step 0.5 -> (10, 8.556,
  -1), also registered-stable. Rest itself: Re 0.37 but |eig| 4.03 (prototype's stepped test would refuse rest).
  c8_extra.py: toggle start near saddle: prototype Anderson converges to the saddle (eig +-2.5, unstable, rejected);
  undamped round 2-cycle with midrange exactly the saddle (0,0): item 40 (4)'s centre read would be the saddle.
  Next: collect line numbers, then write report sections 1-3.
- step 18: wrote report section 1 (decided settle point, O1-O9 open choices; O6 magnitude 29 vs 37k; O7 ramp axis 40 (1)
  vs 37k; O8 which concentration; O9 solver step/test). Next: section 2 (absorption criterion) and section 3 departures.
- step 19: wrote report sections 2 (absorption criterion, derived) and 3 D1-D6 (sum through saturation & ridge test;
  M1; M5; converging saturation O1; moiety; integral control). Next: D7-D14.
- step 20: wrote D7-D14 (fixed signs; floor on signed nodes incl. reversible net flux; deviation multipliers & max-min;
  equal-weight pool; boundary; equal-rate stability both directions; fold landing; oscillation reading incl. saddle).
  Next: verify ER:447-455 and ER:48-50 citations, then D15-D26.
- step 21: fixed ER citations (ER:45-47, ER:477-490, ER:47-50). m7_check.py: C9 loop ramped to u=0.5 jumps to x=20 at
  u=0.175 and stays at 20 all the way back to u=0 (rest is 0) -> hysteresis persists to zero exposure. Lines: PR:3204
  receptor reserve; SS:356 mean dose; PR:4022 chronic adaptation. Next: write D15-D26.
- step 22: wrote D15-D26 (branch from rest; M6 gene root; M7 falling ramp; M4 rest unstable; M2 baseline; M3 periodic
  rest; mean dose; heterogeneity; entry edges & split; ramp direction & magnitude; settle guarantee; timescale).
  Next: verify a few citations (PR:3593, PR:4127, PR:3376-3380, PR:4046-4047, PR:2546, PR:3203-3204), then sections
  0 (summary table), 4, 5, 6.
- step 23: replaced the word in quotations by "[compound]" (11 places; file names kept); inserted Summary section with
  table D1-D26. Next: sections 4 (not departures), 5 (Fable), 6 (discrepancies); final re-read.
- step 24: wrote sections 4, 5, 6. Next: verify PR:3997-4002, final read-through for "drug" and withdrawn claims, then
  StructuredOutput.
- step 25: fixed D6 (iii) wording (floor and ceiling bound the integrator). Report complete: Scope, Summary (table),
  sections 1-6. Worktree checked unchanged. Next: StructuredOutput.
