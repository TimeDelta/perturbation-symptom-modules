VERDICT: FIX

I reviewed `prep1209/contraction-coupling` read-only at ab28cb3b, in /home/user/perturbation-symptom-modules/.claude/worktrees/wf_2a312b9b-f26-2. `git log` confirms 11 commits above origin/main 8b0bd2ed, and the tree is clean. I made no edits, commits, pushes or stashes. My lens was everything except the contraction statements. Two defects remain, both small.

**Defects**

1. **A measurement taken on v0.4 is called "the current graph".** This is mechanistic_pathway_learning/models/linear_response_encoder.py, lines 310-313 ("Running to a fixed point", the guarantee). It breaks the CLAUDE.md rule "A measurement carries the graph it was taken on".
   - Current text (lines 311-313):
     ```
     #     the current graph (data/releases/v0.4/graph_full, the graph on this machine, which has no entry nodes, 7 December
     #     2026: M = 0.50 at the untrained gains, experiments/measure_root_finder.py --largest-node; re-checked on the v5
     #     graph when built, CLAUDE.md "A measurement carries the graph it was taken on"), so rtol * M + atol is 1.5e-12,
     ```
     Line 310 ends "M is measured on".
   - Why it is false:
     - experiments/measure_root_finder.py lines 33-35 say "The current graph is the v5 rebuild, which is not on this machine (data/releases holds v0.4 alone, of 6 October 2026, which predates the decisions that changed the graph's structure)". Its largest_node record note (line 180) says the same.
     - The same comment block, at line 326, uses "the current graph's size (50,000 nodes, 270,000 edges…)". My script finds v0.4 graph_full has 33,964 nodes and 255,367 edges, so the block uses "the current graph" for two different graphs.
     - The phrase dates from origin/main, but 123fee11 rewrote this sentence (adding "which has no entry nodes"), so it is now on this branch's lines.
   - Replace lines 311-313 with:
     ```
     #     v0.4, not the current graph (data/releases/v0.4/graph_full, the graph on this machine, which has no entry nodes,
     #     7 December 2026: M = 0.50 at the untrained gains, experiments/measure_root_finder.py --largest-node; re-checked
     #     on the v5 graph when built, CLAUDE.md "A measurement carries the graph it was taken on"), so rtol * M + atol is 1.5e-12,
     ```
     The new lines are 118, 117 and 126 characters; the region already has a 126-character line.

2. **The `--secondary-coupling-gain` help text states the cap without the cases where it does nothing.** This is experiments/run_main_model.py, lines 2078-2083.
   - Current text: "capped_by_primary makes the couples_secondary gain the couples_primary gain times sigmoid(theta) in each channel, so the secondary gain never exceeds the primary gain (each edge's in-degree share is unchanged), with no added parameter (decision 9.80, option (a), ruled 7 December 2026); free learns the two apart."
   - Why it is false:
     - Under `--relation-gains shared`, capped_by_primary is accepted, `capped_coupling_rows` is None (linear_response_encoder.py line 1196), and the secondary gain equals the primary gain. It is not the primary gain times sigmoid(theta).
     - It also does nothing on a graph without couples_secondary.
     - Either way the run's results.json and fingerprint record capped_by_primary while nothing is capped. That is the "recorded and ignored" case the branch refuses for other encoders.
     - My check (per_relation, then shared): per_relation gives `capped_coupling_rows=(1, 2)` and secondary below primary; shared gives `capped_coupling_rows=None` and "secondary == primary: True".
     - The SECONDARY_COUPLING_GAINS comment (lines 193-195) states this exception; the help text, the only place a user reads, does not.
   - Replace "…(decision 9.80, option (a), ruled 7 December 2026); free learns the two apart." with "…(decision 9.80, option (a), ruled 7 December 2026); under --relation-gains shared, which gives the two one gain, or on a graph without couples_secondary, it changes nothing. free learns the two apart."
   - Optional, for consistency: the module docstring (lines 27-29) and relation_gain()'s docstring (lines 1398-1399) state the same formula without the exception. Adding "(where it applies: SECONDARY_COUPLING_GAINS)" after "capped_by_primary" in each would cover it.

**What checks out**

- **The 9.80 (a) build:**
  - `relation_gain()` caps only the couples_secondary row, per channel, at gain[primary] × sigmoid(own logit). It is the only gain path: line 1801, and both the `mean` and `softmax_mixture` aggregators go through it.
  - No other reader of `gain_logit` rebuilds a trained model.
  - The checks after the parameter draw add no random draws, so the "logits drawn as before" claim and the state dict hold.
  - Refusals: an unknown value, and couples_secondary without couples_primary.
  - `build_models` refuses only a value other than free with another encoder, before building. The print line appears only when the cap applies.
  - `resolve_registered_defaults` fills free. `RESOLVED_DEFAULTS_RECORDED_ONLY_WHEN_CHANGED` keeps free out of the fingerprint.
  - experiments/evaluate_on_rewired_graph.py `stored_arguments` lets recorded values override the defaults, so the comment "a later change of this default cannot rebuild such a run under the other setting" is true for runs that record the value.
- **Comments and help texts:**
  - The SECONDARY_COUPLING_GAINS comment matches row 9.80: the physiological version, GtoPdb's definition, most measured pairs agreeing, the beta2 and PTGER4 exceptions in Inoue's NanoBiT-G set, and the couples relations built by 9.86.
  - The build_physiology_graph.py comment and the commit dates (a05bc992 and 20920866 authored 7 December 2026) match the comment and the row.
- **Row 9.80 and its stamp** (script check_row_980.py):
  - Line 200 is the only changed line, a pure insertion at character 3456 before the final "|".
  - `**` goes from 8 to 10 (paired), backticks from 10 to 28, and unescaped pipes stay at 4.
  - `check_decision_status.py` exits 0. `row_fingerprint('9.80')` = 62f74b31…, matching configs/decision_status.json (checked 2026-12-09, class session).
- **Item 40 (4):** the encoder (lines 1910-1912) and root_finder.py (lines 39-40) match docs/preregistration.md lines 4033-4043. That covers "Stable means the relaxation settles on the state", "(added with item 42, 7 December 2026)", "(4)'s stability test, once built, reads the continuous-time condition", every eigenvalue's real part below one, and the strong negative feedback loop.
- **Names:** every name the added lines cite exists (check_cited_names.py; the only unmatched tokens are test locals and math symbols). This includes `relaxation_growth_rate` (exposure_ramp.py), `settled_by_node`, `settle_ratio`, `attach_implicit_gradient`, `cone_row_ratio`, `cone_columns`, `adjoint_settings`, `propagation_solve_record`, `spectral_radius_of_unsigned_aggregate`, `COUPLES_PRIMARY_RELATION` and `COUPLES_SECONDARY_RELATION` in the graph builder, the `sequesters` and `clears` relations, and the record file.
- **No new owner quotations** were added on the branch.
- **The measure_root_finder.py docstring** is right that each single-gene loss is one column: forward_cone, one seed, the mean aggregator, and no entry nodes on v0.4, whose relation types hold no entry relation.

**Tests** (worktree, PYTHONPATH=., -p no:cacheprovider)
- The 57 test files that import or name the changed files, plus tests/test_decision_log_integrity.py and tests/test_decision_status_current.py: **1379 passed, 6 skipped**.
- tests/test_study_sheet_diagrams_current.py plus tests/test_documentation_process.py: 30 failed, 97 passed. These are the 29 unstamped study-sheet entries (11 diagrams, 18 passages) and test_the_decision_history_is_current, the known failures owed at landing.

**Outside this branch, not defects of it:** docs/study_sheet.md line 315 ("After the sweep, 9.80 has four options") has been behind the ruling of 7 December 2026 since then. No study-sheet entry declares 9.80.

Everything is in /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/branches_1209/prep/final_review_contraction/:
- check_row_980.py, output in check_row_980.out
- check_cited_names.py, output in check_cited_names.out
- check_shared_and_graph.py, output in check_shared_and_graph.out
- test logs: pytest_main_counts.log and pytest_docs.log