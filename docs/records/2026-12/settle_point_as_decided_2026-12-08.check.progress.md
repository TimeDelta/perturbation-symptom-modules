# refute progress log (Opus 5.5, 8 December 2026; not research)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> The working log of the Opus 5.5 pass (not Fable) that wrote
> `docs/records/2026-12/settle_point_as_decided_2026-12-08.check.md`; the filing note of that file says whether the pass
> finished, what checked it, and where each scratch name it uses is filed. Paths in it to the session's scratch
> directory name its working copy, which is not kept.

Worktree: /home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208 at HEAD 666599cc (read only).
Abbreviations: PR docs/preregistration.md, OD docs/open_decisions.md, SS docs/study_sheet.md,
LRE mechanistic_pathway_learning/models/linear_response_encoder.py, ER mechanistic_pathway_learning/models/exposure_ramp.py.

## Step 1 - setup
- Worktree HEAD 666599cc, git status clean. Inputs: departures.md (D1-D26), open_choices.md (19 choices), held_out.md (16 items).
- Next: read the three reports, then check each cited path:line.

## Step 2 - read departures.md (D1-D26) in full; read PR 37f (3125-3165), item 40 (3989-4073), item 42 (4113-4165)
- Line checks so far: 37f (1)-(6) at PR:3132-3140 exact; item 40 (1) at PR:4004-4012; gene "lifelong" at PR:4007-4008;
  item 40 (4) stable/fold/oscillation PR:4029-4044; item 42 (1) PR:4123-4124; guarantee PR:4146-4149; "holds until" PR:4160.
- Item 38 (a) claim starts PR:3587 ("For perturbations held out of training whole"), not PR:3591 as departures section 2 says
  (3591-3594 hold the rest of the sentence: "The claim is about labels" at 3591? to check).
- Next: read open_choices.md and held_out.md.

## Step 3 - read open_choices.md in full (C1-C19, sections 3-6)
- Key claims to check: K1 (MM slope tie), K3/K3b (product vs additive), K5/K5b, K6/E3 (in-degree), K7, K8, K9, K11-K13,
  E1 (stand-in = Hill in ln(1+x)), E4/E5, consumer inverse (checks4), D1 (no MM positive root).
- Next: read held_out.md.

## Step 4 - read held_out.md in full (sections 0-7)
- Next: citation checker script (refute_cites.py) over the quotations of all three reports; then refute_checks.py numerics.

## Step 5 - citation check (refute_cites.py, refute_cites.txt -> refute_cites_output.txt)
- 160 quoted fragments checked against path:line: 156 found at the cited lines. 4 flagged:
  - OD:232 'g_i |E_i - V_rest| / g_total' is there with escaped pipes ('g_i \|E_i - V_rest\| / g_total'): holds.
  - ER:432-435 is a code citation (the 'if anderson_growth < 1.0' test at ER:432), no word 'contract' there: holds.
  - PR:3366-3367 'The seed split is the occupancy split of 37h' is at PR:3364-3365 (off by two lines).
  - PUL:9-12 'the probability that the link is real' is at PUL:24-26 (off by ~14 lines).
- Read figures 05b and 04b (PNG): 05b says 'Edge signs and weights as in the built encoder', 'Seed sign x magnitude x a
  positive weight per channel, as built', 'A learned parameter is clamped only by its own evidence (37g), or stays fixed
  if it has none', 'Stable: every eigenvalue of the map's Jacobian has real part below 1'. 04b: 'shares renormalised to
  1 per drug', clears edges E -> D on v5, 'once (4) is built the clears edges are removed'.
- Next: read sibling scripts for planted systems; then refute_checks.py.

## Step 6 - repository readings for the adversarial checks
- 9.81 option (a), ruled as 37f: "at the nodes whose mechanism saturates, chosen by mechanism annotation rather than
  learned" (OD:201). So a node whose mechanism does not saturate takes no saturation map (bears on D6, D1, C1).
- 9.158 (8): "a member's profile is flipped where needed to agree in sign with the module's centroid before the
  centroid is formed"; "A member's value is multiplied by the sign (8) gives it against the module's centroid"
  (OD:268). The held_out toys flip by the sign of each member's mean over training rows (held_out_toys.py docstring and
  member_signs): not the registered rule.
- held_out_toys.py: each symptom is planted from ONE module and the head is one logistic regression on one feature per
  symptom, so any increasing per-module map keeps the ranking exactly (A1/A4'/A5 zeros are guaranteed by construction).
- Node gate LRE:1113-1117 (output_gate = Linear(node_features)); figure 05b "field = (h W) . sigmoid(node features G + g)",
  "not changed by item 37": a per-node, feature-driven factor the A2 toy omits.
- Item 27 (PR:2143-2146): "A perturbation can drive a reversible reaction backwards: product_opposes" (owner: "I don't
  want to accept a perturbation not being able to reverse the reaction"); LRE:125-139. Bears on D8.
- PR:3390-3395: clears edges silent "Until the combined perturbations enter the confirmatory loss by default, as
  decision 9.107 (a) rules (7 December 2026; not yet built ...)". So as decided they are NOT silent in combined
  perturbations. Bears on D23 and C19.
- drug_entry_nodes.py:80-87: sequesters and clears edges "end on a drug's node", sign -1, silent when carrier/enzyme at rest.
- class_weight_rule "limiting_step" is the code default (LRE:731), not in configs/registered_rules.json (grep empty).
- 37g (PR:3167-3204): learned affinities are receptor parameters (HTR1A clamp 0.2-9 nM; D2 headroom 3.8-11.5), shared.
  "a parameter with no bound of any kind stays fixed" also reaches 37f (4)'s learned headroom fallback if it has no bound.
- refute_evidence 2.7: scalar linear averaging withdrawn because one effective gain reproduces the mean for every u.
- SS:356 is the "Label class | Equilibrium it reads" table, not tagged as-decided; SS:371 case 5 is the built input fault.
- Next: refute_checks.py.

## Step 7 - refute_checks.py (output refute_checks_output.txt) and refute_checks2.py (refute_checks2_output.txt)
- Reproduced: D1 ceilings; D2 -0.5525/0.4972, tanh both nodes -0.5351/0.4475; D3 factors 3.5/1.2727/1.0769, 0.8791 vs 0.8381;
  D5 exact 4.0; D6 x=0.0155/0.1768, x/u 0.1597/0.0195; D9-D10 arithmetic; D12 bounds 8 and 24.2 (Hurwitz closed form);
  D13 landings; D14 (0.0805,0.1597), eig +-1.968i, undamped midrange (0.036,0.006); D17 20 -> 20; D19 -0.4621/-0.2815;
  D20 1.665/1.176/1.000; D21 all; D22 Hill-mixture 0.0492 (n=2), tails 0.0228/0.2119; D23-D24 all; C1 K1, E1, K5, K7;
  C2 K3; K3b -0.3453 (stand-in H=1,n=1 on the reaction); K4, K5b, K6, K12, K13 (1.4558); held-out loss factors.
- New findings:
  - R3: an edge MM map with e_k = 1 - g_k/g_tot, weight g_k(E_k-V0)/(g_tot-g_k) reproduces every single-channel block or
    opening exactly (err 1e-14) with slope at rest = 9.112's weight. Two channels at once: exact 60.57, edge sum 65.54,
    linear 10.82. D3/C17 partly depend on O1.
  - R4: asymmetric leak (1-eps*a, 1-eps*b) gives -b*y1 (0.8 at a=0.2) and conserves a*yA+b*yB to 1e-7 with |eig|<1. The
    4.0 vs 0.5 of D5 mixes D1's product (0.8 -> 4.0) with the symmetric-leak choice (0.5 -> 0.8). Exact gain-1 cycle:
    undamped round 2-cycles (1,-1)/(0,0), midrange (0.5,-0.5).
  - R5: MM with e=1 (no ceiling) is the identity: x=0 exactly. D6 removable within the decided form if gains can be 1.
  - R10: D16's planted system: a 20-level ramp relaxed at step 0.05, or by the continuous flow, ends at the full-input
    flow's state (-0.995,-0.031,0.235); only step 0.5 reaches (10,8.556,-1). D16's example is a step artefact.
  - R12: D20's scalar example is reproduced exactly for every u by one effective rate (k_eff 0.6005, 0.8502, 1.0):
    the withdrawn scalar-averaging kind. D21: C_eff=0.833 reproduces the mean occupancy; second-step gap 0.7206 vs 0.6830.
  - R15: fold conditioning in the saddle-node normal form 5/50/500 (same 1/sqrt scaling as D25's 10.7/104/1035).
  - R16: double-negative MM loop with the floor is bistable with rest stable: hard floor e=0.5 gains (2.06,1.9) loop
    slope 0.979 -> (0,0) and (-1,1.9); softplus floor k=8, e=0.2, gains (12.35,2): rest eig +-0.997, second state
    (-1.0,2.0) eig +-0.05. Refutes C1's "MM loops cannot give a switch above a stable rest" beyond activating loops.
  - R18: saturating loop: h(0.3u)/h(u) ranges -0.23 to 0.43 over nodes and perturbations (linear: exactly 0.3). An input
    weight error is not a uniform scale in the decided design.
  - R18b: centroid flip rule (9.158 (8)) also changes signs under sign|x|^0.5: 28 of 800 (mean rule 23 of 800).
- Ground truth on disk: data/processed absent; v5 graph only under /tmp/pytest-of-root; hpo has no hp-base.owl; IMPC
  564,423,904 bytes; Replogle 374,587,922 bytes. Coverage page 19 lines, first added 7b778077 (7 Oct 2026, as
  docs/laboratory_label_coverage.md); c68573cd is a same-day modification.
- Next: write refute.md sections.
- Wrote refute.md sections 1-2 (summary table corrected to 11/12/3, 15/4+main, 8/8).
- Wrote refute.md section 3 (D1-D26).
- Wrote refute.md section 4 (open choices, main finding).
- Wrote refute.md sections 5-8. Next: StructuredOutput.
- Corrected RMM line to 1970-1971; worktree status clean.
