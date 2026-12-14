# Progress log: planted head checks build (decision 9.158 rulings (16) to (19))

Working log of the engineering pass that builds `experiments/run_planted_head_checks.py`. Not committed.

(Added 14 December 2026: committed at the owner's request, as found in the pass's worktree. "Not committed" describes
the log as it stood on 1 December 2026. The build it records landed on `main` as commits `305aec0d` and `57af14be`; the
hashes `312bc3d` and `442d05a` below are the same two commits in the pass's worktree, before they were landed.)

## 2026-12-01

- Step 1: oriented in the worktree (branch `worktree-agent-af8ceb1483ca1c18f`, head 3ae9c1e). Row 9.158 is line 268
  of `docs/open_decisions.md`. Next: read row 9.158, the existing planted test, its test file, the encoder's node
  state and `HardConcreteNodeGate`.
- Step 2: read row 9.158 (rulings (13) to (19)), `experiments/run_planted_module_readout_test.py` (627 lines),
  `tests/test_planted_module_readouts.py`, the encoder's node state (`(response @ self.channel_expansion) * gate`,
  line 1665) and `HardConcreteNodeGate` (`mechanistic_pathway_learning/models/noisy_or_pathway_module_model.py`):
  training sample is stretched-and-clamped per forward; eval mode returns `expected_gate()` (quadrature mean, exact
  0 only when log alpha < about -6.4); `louizos_test_time_gate()` = clamp(sigmoid(log alpha) * 1.2 - 0.1) gives exact
  0 below log alpha -2.40 and exact 1 above +2.40; `expected_active_node_count()` is the L0 sum per row. Registry entry
  for the existing page is at the end of `configs/documentation_registry.json`; docs index topic rule
  `docs/planted_module_*.md` in `experiments/generate_docs_index.py` line 162. 4 CPUs.
  Design choices so far: check A reuses `HardConcreteNodeGate(K, S)` as the link gate (S standing in for graph
  nodes), test-time value = `louizos_test_time_gate()` (exact 0/1), L0 = `expected_active_node_count().sum()`; cost
  (1/2) ln P nats per expected open link added to the summed BCE, the whole divided by P*S. Seed-to-seed Jaccard needs
  one world across restarts, so check A runs worlds 0-2 x restarts 0-2. Check A readout: planted function of each
  module's kind on its churned members, through a learned scale and bias. Next: write the script.
- Step 3: tabulated the hard-concrete gate by log alpha (expected gate / P(nonzero) / Louizos value): -3.0 gives
  0.0605 / 0.198 / 0; -3.2 gives 0.0506 / 0.168 / 0; 0 gives 0.5 / 0.832 / 0.5. The start matched to sigmoid(-3) =
  0.0474 is near -3.26; the script finds it by bisection. Decided: a third, sensitivity link arm started at log alpha 0
  (expected gate 0.5), marked as not in the brief, because the start is a free choice the rulings do not set. The file
  index lists docs/ only, so commit 1 (script + test) needs no regeneration; commit 2 (outputs, registry entry,
  docs-index rule) does. Next: write `experiments/run_planted_head_checks.py`.
- Step 4: wrote `experiments/run_planted_head_checks.py` (checks A and B, report, CLI). Next: time one fit of each
  check single-threaded, then write the tests.
- Step 5: timed single fits (1 thread): link fit about 7 s at 1200 rows and 600 epochs; attention fit about 32 s at
  1200 rows and 300 epochs. Full grid estimated about 10 min on 4 workers, so the full grid runs. First numbers
  (world 0, churn 0.2, 1200 rows): sigmoid links 34 open of 34 planted, precision and recall 0.94, AUROC 0.673 vs
  ceiling 0.78; hard_concrete_links (matched start, log alpha about -3.26) closed every link (0 open, L0 8.1);
  hard_concrete_links_from_half_open 176 open, all 176 fractional, precision 0.19. Attention at churn 0: unflipped
  recovers mean 0.95-1.00, signed max 0.97-0.99; as ruled lower (the planted functions are on unflipped x; 0 to 9 of
  12 members flipped per module). Code looks correct; the flip/planted-convention point goes into the docstring as a
  description. Next: diagnose the gate dynamics of check A with longer runs before fixing the epoch count.
- Step 6: traced log alpha over 3000 epochs on world 0, churn 0, 1200 rows, lr 0.02. Matched start: planted and
  unplanted both fall at first (-3.29 to -3.72 by epoch 100; the readout's scale and bias are uncalibrated and a
  closed gate passes them little gradient); 1 planted open at 600, 4 at 1000, 2000 and 2999, 0 unplanted.
  Half-open start: 34 planted + 158 unplanted open at 0, 33 + 142 at 600 (mostly fractional), 19 + 73 at 1000,
  13 + 1 at 2000 and 2999. Sigmoid: 31 + 2 by 300, 32 + 1 to 2 thereafter. So 600 epochs leaves the hard-concrete
  arms unsettled; changed check A to 2000 epochs, burn-in 500, curve kept every 20th epoch. Learning rate kept at
  0.02 for every parameter, which is the built trainer's --link-learning-rate default (its --gate-learning-rate for
  support gates is 0.05; noted in the docstring, not run). Next: apply, then write the tests.
- Step 7: wrote `tests/test_planted_head_checks.py` (21 tests: attention at q = 0 equals the masked mean of the flipped
  values; large +/- q1 reads the most / least moved member; unreached module reads 0 with finite gradients; flip;
  zero value and key2 at zero response; hard-concrete exact 0/1 and L0 formula; matched start; planted activation
  reproduces build_world; least_moved; world extension; symptoms; trimming; stability; Jaccard; short fits render).
  45 pass with the existing planted tests; ruff clean; `tests/test_documentation_process.py` passes. Smoke run of
  `main` on a tiny grid rendered both checks (fixed: stability None when epochs < burn-in; n/a for nan; dynamic
  counts). Next: full suite before commit 1, then the full grid.
- Step 8: full suite before commit: 2565 passed, 51 skipped (3 min 29 s). Commit 1 `312bc3d` (script + test) on
  `worktree-agent-af8ceb1483ca1c18f`. Starting the full grid from the clean tree (check A 162 fits at 2000 epochs,
  check B 72 fits at 300 epochs, 4 workers); log in the scratchpad `full_grid.log`. Next: wait, then register the page.
- Step 9: full grid finished, exit 0, 234 fits (162 check A, 72 check B) in about 1115 s on 4 workers. Outputs at
  `docs/generated/planted_head_checks.md` and `.json` (untracked until commit 2). Next: check the stamp, read the
  tables, register the page, add the docs-index rule, regenerate, run the suite, commit 2.
- Step 10: page stamped `312bc3d`, clean. JSON is 2.6 MB (the existing planted JSON is 0.89 MB; no size test exists),
  kept as written. Headline (1200 rows, churn 0, check A): sigmoid open 32.7 of 32.3 planted, precision 0.97,
  recall 0.98, AUROC 0.727 vs 0.783; hard_concrete_links (matched start) open 5.7, precision 0.98, recall 0.17,
  AUROC 0.572; half-open start open 19.4, precision 0.90, recall 0.54, AUROC 0.659. At 300 rows the matched start
  closed every gate in 4, 6 and 7 of 9 fits at churn 0, 0.2 and 0.4. Check B (1200, churn 0) Spearman, as ruled vs
  unflipped: mean 0.53 vs 0.98, signed max 0.50 vs 0.98, median 0.30 vs 0.73, signed sd 0.35 vs 0.93, power mean
  0.42 vs 0.98, type_weighted 0.39 vs 0.65, type_contrast 0.35 vs 0.24, type_conjunction 0.20 vs 0.33, least_moved
  0.19 vs 0.35. Next: registry entry, docs-index rule, generators, suite, commit 2.
- Step 11: registered `docs/generated/planted_head_checks.md` beside the existing page (text edit), added
  `docs/planted_head_checks.md` to the "Models, pilots and results" rule of `experiments/generate_docs_index.py`, staged
  the outputs, regenerated docs/README.md, docs/status.md, docs/file_index.md (the decision history, amendment history
  and registered core changed only in their stamp and were restored). Documentation, study-sheet and new tests: 144
  passed. Next: full suite, commit 2.
- Step 12: full suite 2565 passed, 51 skipped. Commit 2 `442d05a` (outputs, registry, docs-index rule, regenerated
  README, status, file index). No model name in the script, test or page. Not pushed. Done; reporting back.
