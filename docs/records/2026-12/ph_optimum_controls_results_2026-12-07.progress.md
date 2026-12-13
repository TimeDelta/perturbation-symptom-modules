# Build progress: pH-optimum planted controls 2 and 3 (7 December 2026)

Engineering pass. Worktree: /home/user/perturbation-symptom-modules/.claude/worktrees/wf_3b89a48a-18f-1
Script: experiments/ph_optimum_planted_controls.py; tests in tests/.

## Step 0 (start)
- Created this log. Worktree on branch worktree-wf_3b89a48a-18f-1 at f79c98c4; next: create branch
  ph-controls-1207 from origin/main, read the Fable report E_identifiability_control.md (sections 2, 3, 5, 6) and
  its verify file (K7, M1 to M4), the template experiments/simulate_edge_gate_recovery.py, and the encoder code.

## Step 1 (reading), 7 December 2026
- Branch ph-controls-1207 created from origin/main at f79c98c4 in the worktree.
- Read E_identifiability_control.md (sections 0-8) and its verify (K1-K7, M1-M6). Note: the report numbers the controls
  C1 (Jacobian and mirror) and C2 (planted recovery with null); the brief calls these Control 2 and Control 3. I follow
  the brief's names and state the mapping in results.md.
- Read experiments/simulate_edge_gate_recovery.py (template) and tests/test_edge_gate_simulation.py.
- Read linear_response_encoder.py: constants 270-330 (pH width 1.5, bounds 0.7-2.8 by low+(high-low)*sigmoid),
  compartment_ph_weight 1233-1256 (fraction = exp(log_sens)*deviation; dpH = -log10(clamp(1+fraction)); w = exp(-(dpH/s)^2)),
  calibrate_ph_sensitivity 1258-1283 (never called by a trainer), response 1469-1574 (damped loop h <- (1-d)h + d(sum gain S h + u),
  total_in_degree divisor sign*w/sum w at target, pH weight applied to settled state after the loop), relation_gain
  (contraction*sigmoid(logit)), expanded_adjacency_entries (derived depletes_substrate = reverse of substrate_of, sign -1;
  edges leaving non-propagating nodes dropped).
- Read edge_gates.py docstring (9.57: gate in (0,1) multiplies the edge weight, which enters as a share at its target in the
  linear-response encoder; Human-GEM metabolic edges are ungated in the built layout) and noisy_or_pathway_module_model.py
  (per-module per-node hard-concrete gate log_alpha [K, N]; activation = sigmoid(sum_n gate*field . readout + bias); noisy-OR).
- Read compartment_resting_ph.py (c 7.2, n 7.2, r 7.2, m 8.0, x 7.0, l 4.7, g 6.4, e 7.4, i 7.2, v 4.7) and
  gene_protein_split.py (relation names encodes, regulates_transcription_of, catalyzed_by, activates, inhibits).
- Design decided (to be written into the script docstring): a compact float64 planted model in the script (not the package
  encoder, whose loop would need copying to put the weight inside the solve), mirroring the encoder's total_in_degree
  normalisation, damping 0.5, gains contraction*sigmoid, derived depletes_substrate, non-propagating proton nodes; a test
  checks it against LinearResponseEncoder.response with the weight off. Next: write the criteria into results.md and the
  script skeleton with the criteria in its docstring; commit before any run.

## Step 2 (criteria committed before any run)
- results.md started with "Criteria stated before the run" (word for word, marked proposed, not ruled by the owner) and the
  naming note (brief's Control 2 = report's C1; Control 3 = report's C2).
- Skeleton experiments/ph_optimum_planted_controls.py with the criteria in its docstring committed as eb838355 on
  ph-controls-1207. Nothing run yet. Next: implement the world, the model, control 2, control 3, and tests.

## Step 3 (implementation, development checks; not results)
- Implemented make_world, layout, settle (exact solve where linear; damped iteration inside the solve with a live
  deviation), the one-channel noisy-OR head, control 2 (jacfwd Jacobians, gate columns in closed form, mirror), control 3
  (fits on worlds A, B, B_clean), summarise.
- World seed 0: 244 nodes (53 genes, 53 proteins, 93 reactions, 40 metabolites, 5 protons), 460 stated edges, 595
  propagating entries; 47 pH-weighted proteins: 25 one-compartment (5 pumps + 16 enzymes + 4 isozyme partners), 12 two,
  10 three-or-more; 85 catalysis slots; 4 isozyme reactions; 240 perturbations (106 single-gene, 134 two-gene). Under the
  live sensitivity every perturbation moves every compartment's protons by a nonzero amount on the dense solve (so the
  bins were changed to "below 1e-9" as numerically none); most moves are below 0.01 pH.
- Development finding: inside the solve, normalised, live, at seed c = r_p + 1: 16 of 240 perturbations do not settle
  in 3000 damped iterations; the relative change stays near 0.41 with a bounded field (a sustained oscillation, not a
  divergence). The raw live inside arms settle in about 80 iterations at 1e-13. Changed settle to an active-set
  iteration with per-column convergence, and control 2 to leave unsettled perturbations out and count them.
- First timing attempt of control 2 was too slow (8.6 s for the post-loop arm, mostly first-call overhead and Python
  input building); cached the input matrix and the adjacency (prepare). Next: retime all arms (job b08i2fk4h), make
  control 3 mask unsettled perturbations, write tests.

## Step 4 (tests, speed)
- tests/test_ph_optimum_planted_controls.py written: 19 tests, all pass (41.6 s) on a small world (seed 3), including
  the agreement of the unweighted field with LinearResponseEncoder.response (float32 tolerance) and the algebra:
  one-compartment inert proteins are mirror-blind with rank <= 1, two resting values give rank 2, normalised inert has
  no gradient, the post-loop static discount lies in the head-gate span while a live deviation leaves it.
- Development finding (untrained head): with one channel and equal gates the head reads only the sum of the field over
  nodes, so inside-inert two-compartment pairs came out rank 1 (both compartments' discounts scale the same protein
  column h_p). Changed untrained_head to the package's HardConcreteNodeGate as constructed (log-alpha -1 plus its default
  noise 0.01), and stated the one-channel limitation in its docstring. The planted head (sparse supports) is run beside it.
- Speed: the machine is shared (load 5-7 on 4 cores); 4 torch threads made a 244x244 by 244x240 matmul 23 times slower
  (9.5 ms against 0.4 ms on one thread). Added --threads (default 1). Ten fit steps: post-loop 1.2 s, inside inert 0.2 s,
  inside raw live edge 2.0 s (51 iterations), inside normalised live node 2.7 s (6 planted perturbations unsettled).
- Control 3 now drops perturbations whose planted steady state does not settle (no label) and masks perturbations
  that do not settle within 400 iterations during a fit, with counts reported. Next: finish timing control 2
  (job bq815vbtz), a trial fit of 300 steps to see the loss plateau, then commit and run.

## Step 5 (code committed, runs launched), 7 December 2026
- Trial fits (world seed 0, development, not results): with expected labels the post-loop raw live fit reached the
  planted model's held-out loss (0.63068 both) while centre errors stayed 0.4-0.9 pH; full-batch Adam at a fixed rate
  let the training loss rise between 300 and 1000 steps, so fits now use a cosine schedule to 1% of the rate.
- Control 2 caps its iteration at CONTROL2_MAX_ITERATIONS = 1000; timing (seed 0, untrained head): inside normalised
  live edge at c = r_p + 1 took 221 s (16 perturbations unsettled and left out, 477 fixed steps for the Jacobian), at
  c = r_p 55 s; raw live inside 47 s; every other arm 3-5 s.
- ruff check passes (the repository's E4, E7, E9, F rules); 19 tests pass (16.9 s).
- Committed 81543e45 "Build the planted pH-optimum controls 2 and 3 (9.135) and their tests".
- Launched (nohup, from the worktree at 81543e45, clean tree):
  control3 --world-seeds 0 1 2 --jobs 3 -> scratchpad/ph_controls_1207/control3.json (log control3.log), 216 fits;
  control2 --world-seeds 0 1 2 --jobs 3 -> scratchpad/ph_controls_1207/control2.json (log control2.log).
  Next: wait, then summarise into results.md with the commit hash and date.

## Step 6 (control 2 run stopped and to be rebuilt), 7 December 2026
- The machine's load rose to about 18 (other sessions' pytest and generators plus my six processes). Control 2's
  live-inside configurations took 150-290 s each (raw) and longer (normalised), about 3 h in all, and the run saved
  nothing until its end. Stopped it after 52 of 216 configurations (nothing saved; killed its three orphaned workers).
  Control 3 (pid 22062, three workers) left running: 40 of 216 fits done at that point.
- Plan: for the inside-the-solve live arms, take the Jacobian at the fixed point by the implicit function theorem
  (dh/dtheta = (I - dG/dh)^-1 dG/dtheta per perturbation, G the undamped map, which has the same fixed point), by
  autograd, instead of forward-mode through every damped step; test it against the fixed-step jacfwd on the small
  world; save each (world seed, head) part to disk as it finishes; restart control 2.

## Step 7 (implicit Jacobian committed, control 2 relaunched), 7 December 2026
- Committed 9835b068: control 2 takes the Jacobian of the inside-the-solve live arms at the fixed point by the implicit
  function theorem (implicit_output_jacobian); a new test checks it against forward-mode differentiation through enough
  damped steps to settle (agreement to 1e-8 of the largest entry); each (world seed, head) part is saved to
  control2.parts/ as it finishes. 20 tests pass (221 s on the loaded machine); ruff passes.
- Timing at 9835b068 (seed 0, untrained head, c = r_p + 1, development): inside raw live edge 19.7 s (0 unsettled),
  inside normalised live node 32.7 s (16 unsettled, left out).
- The stopped run's log is kept as control2_stopped_81543e45.log. Relaunching control 2 from 9835b068 (clean tree):
  control2 --world-seeds 0 1 2 --jobs 3 -> control2.json. Control 3 (pid 22062, from 81543e45) still running.
- Committed 28e9d131 (reporting only): control 2's summary table now prints the median largest mirror change, the
  count moved above 1e-4 and the unsettled perturbations left out; the summary test checks every row has the header's
  columns (passes). The runs' code is unchanged by it.
- results.md "Code and runs" updated: control 3 from 81543e45, control 2 from 9835b068, the stopped first run named.

## Step 8 (control 2 stopped again to add the protein node's gates), 7 December 2026
- The 9835b068 run saved 3 of 6 parts (seed 0 untrained and planted, seed 1 untrained); kept aside as
  control2_stopped_9835b068.parts/ and .log, not reported.
- Reading the parts (development): "pair inside gate span" was 1.0 for the node-attached inside inert arm and 0.0 for
  the edge-attached one in groups two and three. Algebra: inside the solve with the deviation inert, d field / d theta =
  c (I - A)^-1 e_r x (the field the weight multiplies): for the node arm that is the reaction's own field h_r(b), so the
  pair is sum_k alpha_k x (module k's gate column on node r), inside the span of the reaction's gates; for the edge arm
  it is the protein's field h_p(b), so the pair is inside the span of the gates on the protein's own node, which the
  build did not include (it took the gates of the catalysed reaction nodes only). Adding a second reading: the pair's
  rank beyond the gates of the reaction nodes and the protein's own node. Restarting control 2 after a commit.
- Committed d54b86c6: each protein carries pair_rank_beyond_gates (its reactions' gates) and
  pair_rank_beyond_gates_with_protein_node; the summary prints both; new test
  test_control2_a_static_weight_inside_the_solve_lies_in_the_gates_of_the_field_it_multiplies passes (node arm in the
  reactions' span; edge arm in the span once the protein node's gates are added, and not with the reactions' alone).
  6 control 2 tests pass (17 s). Relaunched control 2 from d54b86c6 (clean tree) -> control2.json, parts in control2.parts/.

## Step 9 (memory, and control 3 fits kept on disk), 7 December 2026
- 17:18: the container killed another session's 4.7 GB python process for lack of memory (16 GB, no swap). My control 3
  workers hold 2.0-2.4 GB each (graphs kept through up to 400 iterations per fit step); control 2 workers 0.5 GB. Mine
  survived. A killed pool worker would hang the 81543e45 run, which keeps every fit in memory until its end.
- Committed 0f4d6be9: control 3 writes each fit to <output>.parts/ with its code version and reads saved fits back;
  new test passes. The running control 3 (81543e45) is left running and watched (worker pids 22121, 22122, 22124);
  if a worker dies, restart from 0f4d6be9 with the same arguments (the fits are the same computation).

## Step 10 (control 2 finished and written up), 7 December 2026
- control2.json written (code d54b86c6, started 17:08:30 UTC, 5,886 s, 216 configurations, six parts in control2.parts/).
- Summary tables (control2_summary.md) copied into results.md with a column key and measured facts: the 0.10
  mirror-blind share of the three-or-more group at c = r_p is proteins in c, m, g (mean 7.2 = cytosol's rest) in world
  seeds 1 and 2 (inspect_control2.py); unsettled counts by arm, offset and seed; wall time per arm.
- Control 3 still running (pid 22062, 81543e45), 139 of 216 fits at 18:46. Next: wait, summarise, write control 3.

## Step 11 (control 3 finished and written up), 7 December 2026
- control3.json written 19:25 (code 81543e45, started 16:11:43 UTC, 11,603 s, 216 fits). No worker died.
- 14 of 15 Bernoulli-label fits of inside/normalised/live/node ended non-finite (inspect_control3.py); the summary had
  read their side-of-rest accuracy as 0.00 (sign of NaN). Committed 3fc599ea (amended from 21dfd503 to correct a count
  in its message; never pushed): accuracy over finite offsets only, non-finite fits counted, by-group readings
  recomputed in the summary. Test extended; 22 tests pass.
- Control 3 tables (control3_summary.md, at 3fc599ea) and the M4 table (inspect_m4.py -> control3_m4.md) copied into
  results.md with a column key and measured facts (non-finite fits; normalised inert rows are an unmoved start;
  normalised live Bernoulli fits moved centres 2-5 pH from rest; head gate free raised held-out loss; unlabelled
  perturbations; wall time per arm). Control 2's summary regenerated at 3fc599ea is byte-identical.
- results.md does not set the numbers against the criteria (interpretation is research; left to Fable or the owner).

## Step 12 (close), 7 December 2026
- Committed 5adfec55 (module docstring: parts on disk, non-finite fits counted). 22 tests pass (4 s); ruff passes.
- Branch ph-controls-1207 at 5adfec55, not pushed, not merged. Deviations are items 1-18 of results.md.
