# Status-cell sweep of the open decisions: working log (5 December 2026)

Engineering pass on Opus 5.5 (not research: only the repository and its git history are read; no source is read and
nothing the owner said is interpreted here). Branch `status-cell-sweep-2026-12-05` from `origin/main` at `f7daf230`.
Committed locally, not pushed. The report is `docs/drafts/status_cell_sweep_2026-12-05.md`.

Scope: every unstruck row of `docs/open_decisions.md` whose entry in `configs/decision_status.json` has class
`session` (40 rows) or `owner` (61 rows), 101 rows in all, read at `f7daf230`. For each, every claim in the status cell
(the last cell) and the stored reason that something is or is not built, run, measured, fetched, registered or read,
checked against `git log origin/main`, the files on `main` and `docs/generated/`. No row of `docs/open_decisions.md` or
`configs/decision_status.json` is edited.

Method: the rows are split into cells on unescaped pipes (all 101 rows have three cells); the status cells and
reasons are read in full, the decision cell where the status cell refers to it. Helper scripts in the session
scratchpad (`rows.py`, `cells.py`), not committed.

## Log

- Step 0. `git fetch`; `origin/main` at `f7daf230` (not shallow). `docs/status.md` generated at `79ca91c5-dirty`; the
  one commit after it (`f7daf230`) changes only 9.162's reason. Counts there: 61 owner, 40 session, 1 external, 28
  record. Status cells total 115,757 characters over the 101 rows. Next: the two leads (9.159, then 4.12b and 8.3).
- Row 9.159 (lead 1). Status cell: "... the rerun not built; its planted worlds, its price comparison and two of its
  arms are set by 9.160 (11) to (13) and (16)"; reason: "the planted-checks rerun, whose worlds and arms 9.160 (11) to
  (13) and (16) set; then the two questions it settles". The wording entered at `50e06713` (2 Dec 16:13), before any
  rerun code. Row (17) says the rerun "is built after the Fable pass on whether some real links are lost at any price
  (9.160)": that pass is `docs/records/2026-12/weak_links_2026-12-02.md`, filed `5c1029ef` (2 Dec 17:52), and the rerun
  script `experiments/run_planted_head_checks_rerun.py` came after it (`805aca1f`, 2 Dec 19:02). So the cell means this
  rerun, and there is one rerun, not two. Run: `71b482f6` (347 fits, 2 Dec), full grid of 776 fits `0e9b7b83` (3 Dec),
  page `docs/generated/planted_head_checks_rerun.md` (stamped 2026-12-03 at `384dbcf`); Fable reading
  `docs/records/2026-12/planted_head_checks_rerun_reading_2026-12-03.md` (`76b0470e`), faults fixed `392ad24b`,
  layer-1 rerun `24cd4679`/`bcb61b72`, dated addition `08344812`. The 4 Dec edits (`84a9e320`, `36dbf01a`) kept "the
  rerun not built". STALE (factual). Whether the reading settles (16) and (17), i.e. whether the row now waits on the
  owner, is for the owner (the reading: the two values give the same open set in 310 of 324 fits; the form is not
  settled by it). Next: lead 2 (4.12b, 8.3).
- Rows 4.12b and 8.3 (lead 2). Status cells: 4.12b "decided: option (a). Not yet built - I failed it three times ...
  the remaining work is a careful implementation pass with the cache cost measured, not a change of plan"; 8.3 "not
  blocked on a conflict; decided and unbuilt ... What is left is the implementation pass 4.12b describes". Reasons:
  "option (a) decided; the implementation pass" and "decided; the implementation pass of 4.12b". Checked:
  `class_bottleneck` on main (`mechanistic_pathway_learning/models/linear_response_encoder.py` l.1317) is still the
  unsigned max-min, applied after the loop (l.~438 of the forward); `docs/study_sheet.md` l.225 says the same ("on the
  unsigned structure, applied after the loop ... as built; item 37f (not built) moves it inside the loop"). So "not
  built" holds. 9.157: builds the root-finder "on the linear-response encoder as it stands"; on the held branch
  `origin/root-finder-9157-wip` (head `7497271c`, 3 Dec, not on main) `class_bottleneck` stays after the solve and
  unsigned (diff l.438-443). `bae899ea` (2 Dec) moves only the withdrawal of the `normalisation` (forward_cone) rule
  to the saturation commit; it does not touch the limiting-step rule. What does bear on 4.12b: amendment item 37f (6)
  "the bottleneck and the pH ceiling inside the loop" (preregistration l.3009), kept by item 40 (6) ("37f (1) to (6)
  stand", l.3883), registered direction, not built. 4.12b's design is argued from the after-loop placement ("the
  bottleneck is applied after the loop, so the iteration count is unaffected"; 4.12 "the settled sign at the target is
  known ... No nonlinearity enters the loop"). Verdict: not moot by 9.157 or `bae899ea`; the limiting-step rule
  itself is still wanted (37f (6) keeps it); but the design 4.12b would build is tied to the placement 37f (6)
  retires, and no row or amendment says whether the signed-route selection of 4.12 carries into the in-loop
  bottleneck, or whether 4.12b is still to be built on the interim encoder. Not a stale fact; an omission for the
  owner. Next: the systematic sweep, row by row in id order.
- Row 1.1. "owed by a session: its amendment item, the rebuild and the draw". No amendment item for 9.35's ceiling in
  `docs/preregistration.md` (no "one-standard-error" text); only release `data/releases/v0.4`; no draw. Holds. But see
  9.35: the ceiling, calibration and draw code are on main as an unreviewed draft (`2a288514`); 1.1 does not say so,
  which is a 9.35 matter.
- Row 1.2. "the build change is made, 24 October 2026; the rebuild and the redraw are owed". `--max-drug-targets 0` on
  the v4 and v5 steps of `scripts/rebuild_data_layer.sh` (l.187, 191, 329, 341, 354); no rebuilt release. Holds.
- Row 4.1. "amendment item 37d (registered 23 November 2026, not built) changes the pool edges". 37d's own text
  (preregistration l.2931ff.) says the pool edges "are coded in the `pores_and_clamped_pools` build alone" (decision
  9.129, `membrane_potential.py` l.241-254), and its two ratios were set on 27 Nov (`2c3696d1`); the magnesium block
  has no code. "Not built" is imprecise (partly coded, not in the registered build until 9.112's switch); the owed
  re-measurement stands. Minor factual precision.
- Row 4.3. "to be quantified after the rebuild ... by `experiments/measure_limiting_step_rule.py` item 4". Script on
  main; no rebuild. Holds.
- Rows 5.2 and 8.8. "power statement outstanding" / "outstanding". No power simulation in `git log` (only `d7e65343`
  naming it). Holds.
- Row 6.1. "not sent"; `docs/ctd_notice_draft.md` exists. Sending is outside the repository; nothing records it sent.
  Holds as far as the repository shows.
- Row 8.1. "calibration built 13 October, input path unbuilt". No model, training or run script imports
  `occupancy_calibration` or reads `has_measured_occupancy` (only label_review scripts and tests). Holds.
- Row 8.10. "built, waiting on runs". No trained checkpoints in the repository; nothing records a nosology run.
  Holds.
- Row 9.35. "ruled 24 November 2026, not built: the one-standard-error adversary". STALE: `2a288514` (27 Nov) put the
  ceiling (`mechanistic_pathway_learning/evaluation/leakage_ceiling.py`), the calibration
  (`experiments/calibrate_leakage_ceiling.py`) and the draw (`experiments/draw_held_out_set.py`) on main as an
  unreviewed draft ("Pushed unreviewed at the owner's request of 27 November 2026"), with nine definitions left to the
  caller and two known defects; `91c7f0e7` (28 Nov) added M1/M2 draw options and a diagnostic. Not run on real data;
  the amendment item not drafted. The row does not mention the draft. Factual part for the session; whether the
  draft's readings stand is the owner's review.
- Row 9.36. "ruled 24 November 2026, not built: the k=2 reached-node channel enters the adversary". STALE: `daef080a`
  (27 Nov) built the channel into `evaluation/leakage_only_adversary.py` and `--reached-node-hops` into
  `experiments/measure_leakage_only_adversary.py`, off by default, with the covered type pairs and edges left as
  required arguments. Not measured on any graph.
- Row 8.5. "built ... wired into the rebuild on 24 November 2026 (commit `51ed9d1`)"; `configs/open_targets_fine_constructs.csv`
  and the flags are in `scripts/rebuild_data_layer.sh`; `evidence_weighting` recorded in `run_main_model.py`. Holds;
  enters at the rebuild, none made.
- Row 9.14. "Owed: the orphan layer re-counted on that graph". No re-count in `git log` (the "orphan" commits are
  other matters). Holds.
- Row 9.17. "built with the pin's move to v2.1.1". `scripts/fetch_raw_sources.sh` l.127 still pins `v2.0.1`; the
  MAM02144 entry still in `experiments/build_neuronal_graph_variant.py`. Holds.
- Row 9.20. "this row holds no read of it for this provenance yet". No GtoPdb read of overexpression provenance after
  28 Oct (`cd90cf78`, 2 Nov, is the HRH2 ranking of 9.79). Holds.
- Row 9.22. "The zero-coupling count was owed ... and was not taken ... no record holds how many annotated receptors
  were left with no G-alpha edge". STALE: `docs/records/2026-11/zero_coupling_receptors_2026-11-27.md` (`44c1d32d`,
  27 Nov, script `experiments/measure_zero_coupling_receptors.py`) counts 10 of 253 annotated receptors with a signed
  G-alpha edge before 9.23's filter and none after (8 with no G-alpha edge, 2 with binds edges only), on the filter's
  inputs and not on a graph; to be retaken on the v5 rebuild and after 9.99's pass. Factual.
- Row 9.28. "What remains is work ...: read the EPARs ... and report the excluded-but-plausible drugs as a named
  stratum". STALE in part: the EPARs were read on Fable on 27-28 Nov,
  `docs/records/2026-11/decision_9_28_epar_reading_2026-11-28.md` (`264ff284`), 23 drugs, with seven questions for
  the owner (dextromethorphan under 31(a); PET occupancy or brain-to-plasma ratio against part (c); a proposed dated
  addition to 9.28 awaiting confirmation; ...). No stratum in code (no "excluded_but_plausible" outside
  `decision_status.json`). Factual part: the reading is done. Whether the row now waits on the owner: B.
- (Resumed after the usage-limit stop, from this log; `origin/main` still `f7daf230`.)
- Row 9.31. "Built 24 November 2026 ... Prazosin enters it as substance C02CA01"; `configs/admitted_atc_prefixes.csv`
  l.8 holds C02CA01; both records exist. "enters the tables at the next fine rebuild": no rebuild since. Holds.
- Row 9.39. No claim of a build; owner's question. Holds.
- Row 9.40. "there is no fu,brain column"; no logBB code on main. Holds.
- Row 9.41. "the transcription ... is not spot-checked against the PDF text layer"; no Kalvass commit after `585e4001`
  (15 Oct). Holds.
- Row 9.42. No build claim. Holds.
- Row 9.44. "rebuilding the evidence table, which has not been rebuilt since the ruling - `drug_exposure_v4.csv` is
  dated 12 October and the rebuild of 15 October was the graphs stage". STALE: `docs/data_layer_rebuild.md` records
  the evidence tables rebuilt on 16 October 2026 (v4 hashes, "The rebuild of 16 October 2026") and every v5 table on
  12 November 2026 ("The rebuild of 12 November 2026", l.320ff.; "every perturbation of `atc_code_supplements.csv` (15)
  and `curated_drug_targets.csv` (11) ... reach the table"). No record gives how many of the 11 label-carrying drugs of
  `psychiatric_drug_additions_v4_draft.csv` the rebuilt tables admit. Factual.
- Row 9.47. "the pins should be rechecked against the rebuilt table". `d829e13d` (16 Oct) rebuilt `drug_names.csv`
  from the registered v4 set (222 drugs) and made the dronabinol and etonogestrel pins apply only when the table holds
  them; the vortioxetine pin ran on that table. Partly done on 16 Oct; not on the 12 Nov v5 tables. Minor; the cell's
  "may already be fixed in the rebuilt data" is answered for vortioxetine on v4 only.
- Row 9.48. "built: the statistic carried into the calibrated reliability". Not rechecked in code beyond the cell;
  no contrary evidence. Holds.
- Rows 9.50, 9.52. No build claim that git contradicts (`scripts/soft_prior_grid.sh` exists; development folds not
  finalised). Hold.
- Row 9.51. Status "the rebuild"; the row's own open item is "The audits run on the rebuilt v4 tables once the rebuild
  finishes". They ran: `a7e46dfd` (16 Oct, "Record the rebuild of 16 October: ... what the audits found");
  `docs/generated/physiology_audit.md` stamped 2026-10-17 at `4642a07` on `graph_full_neuronal_split_binders_drugs_v4`
  and `evidence_full_v4`; `docs/generated/technology_audit.md` 2026-10-16. STALE against the row's own open item; if
  a rerun on a later build is meant, the cell does not say so. Factual part A; what (if anything) is still owed, B.
- Row 9.53. "no v0.5 release exists yet": only `data/releases/v0.4`. Holds.
- Rows 9.54, 9.55, 9.59, 9.61, 9.62, 9.64, 9.65. Built parts named in the cells have their commits (9.54 (d)
  `8502cfc2`; 9.62 trainer option `b9c792cf`); the open parts are the owner's questions; no commit answers them.
  Hold.
- Row 9.58. "owed by a session before v0.5: the amendment of the registered symptom list (no item of
  `docs/preregistration.md` registers the fine list yet), and the literature cache rebuilt per construct". The
  preregistration still registers no fine list: holds. But the amendment is drafted: `docs/drafts/amendment_fine_symptom_list_draft.md`
  ("Draft amendment item 41 ... not registered"), added 27 Nov in `44629815`, pushed before the owner read it, and
  "registering it waits for the owner to confirm those readings". The cell does not say so. Factual part A (the draft
  exists); who it now waits on, B. No commit rebuilds the literature cache per construct (only `e9037887`, 16 Oct,
  re-keys the table to namesake constructs). Holds.
- Row 9.63. "(b) and (c) built; ... to be built: (d)": `8383a9ea` builds (b) and (c); no commit names (d). Holds.
- Row 9.68. "The checks ... are parked as item 8 of `docs/exploration_queue.md`": section "## 8. A measured
  per-cell-type VAMP1 share" (l.587). The isozyme reading "to be decided apart ... after its effect is measured on a
  current build": no measurement in git. Holds.
- Row 9.69. Gabapentin still on CACNA1A to CACNA1S in `configs/binding_sites.csv` (l.112ff.); no re-derivation. Holds.
- Rows 9.70, 9.72, 9.73. Owner's questions; no build claims. Hold.
- Row 9.75. "`calibrate_ph_sensitivity` still has no caller on 24 November 2026": still only the encoder and tests
  call it. "whether `--calcium-stores` earns its parameters, which needs a training run": none recorded. Holds.
- Rows 9.76, 9.80, 9.85. No build claim git contradicts. Hold.
- Row 9.81. "ruled and registered, not built ... owed before the build, on the v5 rebuild: this row's four counts and
  the positive-feedback cycle count". `experiments/measure_saturation_counts.py` built (`398f5005`, 20 Nov;
  `acbaf1b1`, 21 Nov), no result on any graph committed. Item 37f not built (no saturation in the loop on main).
  Holds.
- Row 9.88. "(c) rebuilding `edge_evidence.parquet` ... and regenerating `docs/physiology_audit.md` and
  `docs/graph_summary.md`": the audit page is stamped 2026-10-17, `docs/graph_summary.md` 2026-10-16 (`cebe88da`).
  Holds. Last sentence, "the rebuild of 4 and 5 November 2026 then built `..._v5` on the regenerated table (9.106),
  and no other variant's rerun is recorded here": `docs/data_layer_rebuild.md` "The rebuild of 12 November 2026"
  rebuilt `graph_full_neuronal` "and every variant below it" on commit `452cadb0`, after the regenerated table was
  committed (`41598f41`, 4 Nov). Not false as worded ("recorded here"), but the rerun it implies is owed was made.
  Minor factual addition.
- Rows 9.90, 9.91, 9.93, 9.94. Owner's questions; 9.90's "`positive_unlabelled` is the registered default" matches
  `configs/registered_rules.json`. Hold.
- Row 9.92. "(a) to (d) ruled 4 December 2026, not built": no change to `scripts/rebuild_data_layer.sh` or the
  statin configs after `6e980a7b`/`eada4151` (4 Dec, records only). Holds.
- Row 9.96. "Not started: this row is the record only": nothing in git. Holds.
- Row 9.97. "the edge changes and the evidence family wait for the batched rebuild, then the sign sweep": the 9.97
  commits of 8 Nov (`7a662a98`, `b5c6ec76`) touch only `docs/open_decisions.md`; the triage of 24 Nov reads "not yet
  in code". "The batched rebuild" is the item-37 rebuild (triage l.77, l.278), not the rebuild of 12 November. Holds.
- Row 9.98. No build claim. Holds.
- Row 9.99. "106 receptors are owed a pass ... no row has been removed under this rule yet": no 9.99 pass commit
  after 4 Nov; `docs/removed_receptor_g_alpha_rows.md` absent; the coupling table last changed `4b5cf673` (4 Nov).
  Holds.
- Row 9.100. "each has since been corrected, and the paper now has its own row ... and the bibliography entry
  `langthaler2023minipig`": both present; the "not reached" sentence is gone from `docs/label_source_review.md`.
  Holds.
- Row 9.102. "(0) The interspecies pass ... is owed": no such pass in git after 28 Oct; (c) "Fixed 28 October 2026"
  matches `606ce6b7`. Holds.
- Row 9.104. No build claim. Holds.
- Row 9.106. Addition of 5 Nov: the 4 Nov rebuild "built `graph_full_neuronal_split_binders_drugs_v5` ... 49,834
  nodes and 275,006 edges ... It still carries the membrane-potential layer that 9.112 ruled on and has not built, so
  it is rebuilt from `graph_full_neuronal` when 9.112 is built". Superseded: `docs/data_layer_rebuild.md` "The rebuild
  of 12 November 2026" rebuilt it (49,864 / 275,194, on `452cadb0`), still `computed_from_the_pools`. The dated
  addition is true of its date; the cell gives no later build. Minor factual addition.
- Row 9.107. "the rebuild of 4 November 2026 has since built a v5 graph, and these counts have not been read on it":
  same supersession by the 12 Nov rebuild; counts still not read on it. Minor.
- Row 9.108. No build claim; nothing built. Holds.
- Row 9.110. No build claim ("where the floor fires is one of the counts ... on the v5 rebuild"): not measured.
  Holds.
- Row 9.111. "the pin is owed at the lockbox draw"; `c6ea5a0b` and `a70f311d` (28 Nov) exist as cited. Holds.
- Row 9.112. "open: switching the registered `membrane_potential_build` to `pores_and_clamped_pools`":
  `configs/registered_rules.json` still `computed_from_the_pools`. Holds.
- Row 9.113. "coded 9 Nov ... (commit `1a0e891`)": `1a0e8919` exists; no switch. Holds.
- Row 9.114. Status "open"; reason "the literature reading of constants and buffering (Fable) may go ahead; the graph
  counts wait for the signalling layer". No such Fable pass in git (the 7 Nov extracellular-pool pass is 9.112's).
  Holds.
- Row 9.117. "group (i) wired 8 Nov and group (ii) built 9 Nov, both entering at the batched rebuild". "The batched
  rebuild" is 1.2's rebuild from scratch, still owed (triage of 24 Nov l.44-45). But the wiring already reached the
  v5 tables at the rebuild of 12 November 2026 (`docs/data_layer_rebuild.md` l.337, l.399-407: every perturbation of
  `atc_code_supplements.csv` (15) and `curated_drug_targets.csv` (11) and all three identity splits reach the table;
  six of the seven curated-label drugs arrive, tianeptine's rows dropped, which the row's own dry run foresaw). True
  as worded; omits the 12 Nov build. Minor addition.
- Row 9.118. "the two Fable design passes (exploration items 11 and 12) are queued and not run": items 11 and 12 of
  `docs/exploration_queue.md` (l.768, l.817) tagged, no record of either pass. Holds.
- Row 9.119. No build claim git contradicts. Holds.
- Row 9.121. "A1 to A5, C3, C4 and C5 wired 8 Nov, enter at the batched rebuild": as 9.117, reached the v5 tables on
  12 Nov. "C2 waits on the own-indication pass": no such pass in git. Minor addition.
- Row 9.122. "20 Nov: to become part of the registered model by an amendment of its own (drafted, not registered)";
  the decision cell: "The amendment is drafted for the owner to read". No such draft found on main: not in
  `docs/drafts/`, not in `docs/item37_rulings_draft_2026-11-13.md` (one mention of 9.122, l.1246, a reference), not
  in `docs/preregistration.md` (l.3145 refers to it), and no commit on any ref names it (`fd650197` says it "is
  drafted" and adds only the row and the study-sheet registry). "The build" open: no build commit. The draft's
  location is unrecorded. Factual (A), as an absence after these searches.
- Rows 9.123, 9.124, 9.125, 9.127, 9.128. Owner's questions; 9.123's `sadiq2011`/`orozco2020` are uncorrected
  (`docs/label_source_review.md` l.4622, l.4631), Maurer 2005 not in `docs/references.bib`. Hold.
- Row 9.131. "open: that separate experiment; STAR*D and CATIE access ...; 5 Dec: ... treatment differentiation the
  claim (9.162)": matches `92f0b37f`/`b510c83b` (5 Dec). Holds.
- Row 9.132. Status: "open: `[R 8]` ..., the nineteen `[P n]` values, and the records and rebuild listed here, except
  the ChEMBL identifier-cache repair". Spot checks of the listed records: `CLAUDE.md` has no line for the reading
  rules of 17-20 Nov (429/503/500/timeout not refusals); `docs/data_sources.md` has no GENCODE row of its own; the
  single-cell-type row still reads "154 cell types" (l.32); no item-37 dry-run rebuild. Holds. Outside the status
  cell, noticed: the decision cell's "**Nothing of it is built.**" (23 Nov) is contradicted by `2c3696d1` (27 Nov:
  37d's two ratios and 37a's ruled member removals built). Noted, not counted.
- Row 9.134. "the rule binds from the draw of 1.1 and is owed a place in the sourcing scripts". STALE in part:
  `f96d985e` (28 Nov) put an unreviewed draft on main, `mechanistic_pathway_learning/evaluation/sourcing_sample.py`
  and `experiments/draw_sourcing_sample.py` with `tests/test_sourcing_sample.py`, drawing item 38 (g)'s read sample
  from development perturbations only after the held-out set is fixed, with its open definitions as required flags;
  "The owner has not reviewed it". It covers item 38 (g)'s sample, not every sampling pass. Factual part A; the
  review, B.
- Row 9.135. "the per-enzyme optima are owed before it can be built": `7429e692` (28 Nov) is a comment only. Holds.
- Row 9.136. "after item 37n is built; nothing of it is built": the 37n commits are records and checks (`08e2413d`
  etc.), no build. Holds.
- Rows 9.137, 9.139. No build claim git contradicts. Hold.
- Row 9.150. "registered and switched on 24 November 2026 as amendment item 39": `module_support_minimum_reach` in
  `configs/registered_rules.json`. "open: what share of dominated support nodes would justify tightening it": no
  measurement of that share in git. Holds.
- Row 9.151. "ruled, not built; ... chloride ... built with the move to v2.1.1": pin still `v2.0.1`. Holds.
- Row 9.152. "the fine rebuild is outstanding": none since 24 Nov. Holds.
- Row 9.153. "not built ...; owed before the build: the pilot of item 40 (7), which proposes the tolerance and the
  time budget". Incomplete: the planted-network half of the pilot ran on 27 Nov
  (`docs/records/2026-11/exposure_ramp_pilot_2026-11-27.md`, `d6375726`; `experiments/run_exposure_ramp_pilot.py` at
  `f5bf64f`), with six findings "Not as written, recorded and not decided" (Anderson mixing missed the fold jump and
  converged on the unstable equilibrium; onset depends on the relaxation step; ...); "No tolerance or time budget is
  proposed, no confirmatory-graph timing is taken". Factual addition A.
- Row 9.154. "Owed before the build ... (`[P 25]`): an inventory ... and a Fable pass": no commit after `44629815`.
  Holds.
- Row 9.155. Claims of 4-5 Dec match `8ab3ba3c`, `67407d17`; "not built: the five pituitary lineages, whose HPA table
  no script pins": `scripts/fetch_raw_sources.sh` pins only the cluster-type table (l.168-170). Holds.
- Row 9.156. "**Owed**: the Fable recheck named in the row, and entries in `docs/references.bib` for the papers the
  owner keeps, built on Fable". STALE: the recheck was done on Fable on 28 Nov and is recorded in the row's own
  decision cell ("**Fable recheck (28 November 2026)**", corrections `ca855f79`); the 19 entries were built on Fable
  the same day and are held as `docs/drafts/pineal_9_156_bib_entries_2026-11-28.md` (`0710d866`) until the owner names
  the papers kept. Factual part A; which papers are kept was already the owner's.
- Row 9.157. "not built; owed with the build: the amendment of item 7 and the settle tolerance, proposed to the
  owner". True of main (no `root_finder.py`, no `tests/test_linear_response_root_finder.py`). The build, with a draft
  of item 7's amendment and the settle tolerance (`b0a7d963`, `docs/drafts/root_finder_registration_draft.md`) and
  review fixes F1 to F9 (`2133660a`, `669cd276`, `7497271c`, 3 Dec), is on the unmerged branch
  `origin/root-finder-9157-wip`; nothing on main records the branch or why it is held. Omission, A (incomplete).
- Row 9.158. "open: ... the planted checks of (16) and (18), rerun under 9.159". The rerun ran (see 9.159); listed as
  open without saying so. Factual part A; whether its reading closes the item, B (with 9.159).
- Row 9.160. Open items are the owner's questions; "(18) waits on the rebuilt graph; not built": no head built, no
  rebuild. Holds. (The Fable readings `76b0470e`, `d84d05ef` are not claimed owed by the cell.)
- Row 9.161. "open: (g)'s follow-up ...; not built": no commit after `2fbc69ec` (4 Dec) builds the near-copy rule.
  Holds.
- Row 9.162. "test 1 built and run ... its reading owed on Fable ...; tests 2 and 3 being sourced": page and script
  exist (`b510c83b`); no Fable reading or sourcing record after it. Holds.
- All 101 rows checked. Next: the report's parts A and B, the registry entry, the docs-index topic, the generators.
- Report written: parts A1 (11 contradicted claims), A2 (10 true as worded, leaving out a later build, run or
  draft), B (7 questions for the owner), the two leads, and the 80 rows that hold. Counts checked by script: 80 + 21 =
  101, no row missing or doubled. Registered both files in `configs/documentation_registry.json` as drafts; topic
  `docs/status_cell_sweep_*.md` under "Design, registration and decisions" in `experiments/generate_docs_index.py`.
  Next: commit, run the generators, `tests/test_documentation_process.py`, then the full suite.
- Committed `597df3ef` (the report, this log, the registry entries, the docs-index topic) and `4e1753ee` (the
  regenerated `docs/status.md`, `docs/decision_history.md`, `docs/amendment_history.md`, `docs/registered_core.md`,
  `docs/file_index.md`, `docs/README.md`). `tests/test_documentation_process.py`: 65 passed. Full suite at
  `4e1753ee`: 3234 passed, 51 skipped, 4 warnings (34 min). Then two wording fixes in the report (the count of rows
  with an owner's question, eight in six questions; a line range) and this entry, committed on their own. Not pushed.
  End of the pass.
