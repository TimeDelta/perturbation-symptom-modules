# What must happen before the v5 rebuild job starts: checked and merged (8 December 2026)

Full report: `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/v5_blockers_1208/check.md`
Progress log: `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/v5_blockers_1208/check.progress.md`
This was a read-only check; nothing in any worktree was edited. State read: `main` = `origin/main` = `b2e857f7` (from `git ls-remote`).

**Bottom line.** The job cannot start before Fable is back on 12 December 2026 at 15:00 UTC. Two pieces of work in the chain must be done on Fable:
- the item 24 / 37k clearing-enzyme pass (P5), which is parked;
- the drafting of the 9.151 corrections rows for MAR07634, MAR09886 and MAR09873.

Every landing waits on the second, because `humangem-v211-ready` lands first in the session's order. Until then a session can do the engineering in (B) and put the questions in (A) to the owner.

## 1. Dropped or corrected

**Dropped as blockers of the job:**
- **9.39 "before the rebuild".** The clause dates from 15 October 2026 (`c2e475f3`) and refers to an earlier rebuild.
- **The study sheet's "Rebuild ·" lines (9.81 count 3, 9.154, 9.156).** The rows themselves place these after the job or build nothing.
- **9.80 (a), the coupling cap.** It changes the encoder, which no job stage runs.
- **Blockers 1.4 and 1.5 listed as "no recorded answer".** The owner answered both on 6 December ("isolate 37b", "only on 2.1.1"); only the recording is open (A1). The guard of 1.5 is not needed if v2.1.1 lands first.
- **The step that takes a contradicted FDA row to Fable and then the owner.** P5's section 10 finds no FDA row contradicted, so the step is empty.
- **Already done and recorded:** the go-ahead "1 go ahead"; MAR11311; No. 1; Nos. 5-36; No. 78; B2; Q10, Q11, Q16, Q17, Q18, Q20, Q21, Q23.
- **After the job, by their own text:** the step (3) count, the chloride arithmetic, the checks of Nos. 6 and 17, the 37b [P 2] counts, item 41, P8, the [P 14] check, and the 9.86 sweep.
- **Not the rebuild, by recorded text:** Q27; the Golgi pair; Nos. 37-57; the nine GPX rows; the GitHub pages; cyclase Nos. 58-65; and the 9.76 prior, which is deferred.

**Corrected from the sweeps:**
- **P5 is not "being finished on Opus 5.5".** By `fable_queue_1208/README.md` ("afternoon: P5, P9 and P7 parked") the owner chose "Minimal briefs on Fable". Still owed: sections 0, 11 and 12, the bibliography, and the eight batch-F rows, which the classifier blocked on both models.
- **Disk.** 16 GB is free now, not the 24 GB the 7 December sheet gives.
- **Exploration queue item 24.** On main it still reads "Not started." In scratch, P5 holds 420 rows and 336 candidate edges.

## 2. Contradictions

1. **The 9.97 branch.** The recorded go-ahead names "9.97's cyclase edges" among the branches that must land first (draft L26-31). Row 9.97 on main says the edges "wait for the batched rebuild ... Owed besides: the three edges on the branch". The scratch draft `record_answers_1208/final.md` §6 says "Row 9.97 does not hold the rebuild". Main's "none of it before the rebuild" covers only the 8 December rulings.
2. **Pitavastatin.** The go-ahead list names "the pitavastatin correction under rule 14 (a)" (draft L33).
   - On main, row 9.31 excludes it and row 9.92 (c) says it is wired in.
   - The owner's last word is "leave to fable".
   - The P9 brief says it "Does not gate the rebuild".
   - The 7 December sheet puts Q34 "Before the rebuild starts", and says a later answer "reruns the label stages and probably the compound graph".
3. **37k timing.** The pass is to run "before the rebuild's fine stage" (stage 6), yet "the rebuild waits for the pass". In practice it comes first either way, because `a4414199` changes `rebuild_data_layer.sh`.
4. **Q15 (a) assumes a count the code cannot take.** It took the third 37b count on stage-1 graphs. `job-37b-counts-1207` found that count reads the v5 compound graph, which stage 6 builds, so "How the v5 count is taken is left to the owner".
5. **Part B Q6 (iv).** `draft_partC_answers_1207.md` L60-61 says it is "still open"; `owner_answers_1208.md` L85 leaves it out of the open list. No answer was found, so it is treated as open.
6. **37b and the pituitary lineages.** The owner accepted the region rule only if it creates the new cell types ("it needs to make sure to create those new cell types"), with six pituitary lineage classes (prereg L2990-2999). `item37b-ready` lands the rule without them (`build_cell_class_weights.py:16`). Row 9.155 says five lineages where 37b says six.
7. **Q32, the GPX rows.** The owner answered in scratch, but 9.151 on main still lists the rows as open. The 7 December sheet put Q32 in Part D; 9.151 and the 8 December sheet put it outside the rebuild. It is not a gate.
8. **Q33 (ii).** The scratch "All 155" is superseded by the recorded No. 1, "group 1 and the changed reactions only". The README is stale, including its line that P1 gates the rebuild through MAR11311.
9. **The 7 December "Go ahead with the held branches and rebuild".** A scratch sheet calls it withdrawn, but both `land-1207` commits and that branch's 9.112 status still quote it. The words of the withdrawal were not found.
10. **Stale branch text.**
    - On the 37a branch, `b6c235c8` says `3735c701` is "not yet on main", but it is on `origin/main`.
    - On `item37b-ready`, the TPM comment at `build_physiology_graph.py:535-537` still calls TPM the default of an open question, although Q17 ruled it.

## 3. Confirmed blockers

**(A) Waiting on the owner**
- **A1.** Part B Q6 (i)-(iv) and the guard; the recording of 1.1, 1.4, 1.5 and Part C 14-15. Question (iv), whether a session may start and register the 37b "before" build, holds the job (7 December sheet L109). The owner's "c14/c15 option a" is on main only in the message of commit `b4167733`.
- **A2.** Readings to confirm before they are pushed:
  - draft row 9.167 for Q14 with "C yes", including its two [ask] points;
  - the rewritten 9.112 status wording on `land-1207` (Part F 1);
  - the MAR20093 re-anchor (Part F 7).
- **A3.** How the third 37b count, on the v5 compound graph, is taken. Holds: unclear. If the answer changes the job's stage order, it must come before registration.
- **A4.** Does the job wait for P9 (pitavastatin)? Holds: unclear.
- **A5.** P5's owner questions O1-O10, not yet written, including O2: five edges rest on CPIC alone (P5 record L218-225).
- **A6.** The owner opens CPIC's data-usage policy page before any CPIC-derived row enters the build (`exploration_queue.md` L1465-1466).
- **A7.** Does work done under a waiver need a Fable recheck (Nos. 166-168)? This decides whether P5's waived sections are rechecked before the edges are built. Holds: unclear.
- **A8.** Part B Q7: does the v5 carrier table go in `configs/` or `data/processed/`? Option (b) means a code change before the job. Holds: unclear.
- **A9.** May 37b land without the pituitary lineage classes? Holds: unclear.
- **A10.** The owner copies the four GSE100472 files onto the job's disk. Holds: unclear, since the job runs without them but builds no pineal class.
- **A11.** The 26.0 per-type pin may need a method choice, because `hpa_type_reads` refuses the Purkinje type (`b1073f94`).

**(B) Engineering a session can do now**
- **B1. 9.151 builds on `humangem-v211-ready`.**
  - methylcobalamin MAM03322 and MAR03138 restored;
  - the merged SERCA, SPCA and release nodes, the TMCO1 leak node, and Ca2+[r] sent to the 9.75 pool;
  - a way to leave Reactome 352029 out;
  - the MAR00334 test fixture replaced;
  - a test that applies MAR11311's emptied rule to a built graph (`68ef14da` only tests that the table parses);
  - the stale comments fixed, and main merged in.

  A `git grep` of the branch finds none of MAR07634, MAR09886, MAR09873, 352029 or MAR03138.
- **B2. Rewrite `land-1207`.**
  - Its `means` text still ends with the list of what is not built, against Q10.
  - It dates the switch 7 December and quotes the withdrawn go-ahead.
  - It needs `ec370c4c` and `f8c21d50` ported from the switch branch.
- **B3.** On the 9.97 branch, re-sign GNB1→ADCY5, GNB1→ADCY6 and GNG2→ADCY6. `G_BETA_GAMMA_STIMULATION_RULED_EDGES` holds only GNG2→ADCY5.
- **B4.** `hpa-scaling-9155`: the decision row, the regenerated pages and five study-sheet stamps. No full suite is recorded.
- **B5.** `d5-brain-flag-1208` and `job-37b-counts-1207` have no full-suite run.
- **B6.** Move the 9.155 per-type pin to the 26.0 file. It is blocked by the code's refusal (A11).
- **B7.** `item37b-ready`: merge main, fix about ten comments dated 4 December and the TPM comment, and correct the "open under 9.155" paragraph.
- **B8.** The 37a branch: run the full suite after the 8 December Nax commits.
- **B9.** 37a's gate for pores from every source: ruled, not built anywhere. Holds: unclear.
- **B10.** Disk: 16 GB free; the size of a v5 data layer is unmeasured.
- **B11.** A dry run of the graphs stage on the combined code. A reversible pore stops the build with an error (`reactome_import.py` L873-876), and v2.1.1 puts PXMP2 on 40 reversible peroxisomal transports.
- **B12.** Fold the expanded table into the build, carry `a4414199` to main, and fix line 1 of `build_drug_clearing_enzymes.py`.

**(C) Waiting on Fable**
- **C1.** P5 (item 24 / 37k): sections 0, 11 and 12, the bibliography, the eight batch-F rows, then filing. Risk: the classifier may block batch F on Fable as well.
- **C2.** The MAR07634, MAR09886 and MAR09873 corrections rows (9.151, "drafted on Fable").
- **C3.** P9, pitavastatin. Holds: unclear.
- **C4.** A recheck of P5's waived parts, if the owner rules one is owed (A7).
- **C5.** The licence check of HPA's 26.0 single-cell-type table. Holds: unclear.

**(D) Landing order** (the session's reading of "isolate 37b", 7 December sheet L246-256, plus Q14 a and Q15 a; full suite before each push)
1. `humangem-v211-ready`, after B1, C2 and the MAR20093 showing.
2. `land-1207`, the switch with its `Amends:` trailer. It goes before 37a and before the before build.
3. The 9.97 branch, with B3.
4. The 37a branch.
5. `hpa-scaling-9155` with B6.
6. 37a's every-source gate, if it is built.
7. `d5-brain-flag-1208` with row 9.167.
8. `job-37b-counts-1207`.
9. The 37b "before" build (needs A1 (iv)).
10. `item37b-ready`.
11. The expanded clearing table and the 37k wiring.
12. The job.

**(E) Starting the job**
- **E1.** All the code the job runs is committed on main.
- **E2.** Delete earlier-build outputs first. This does not apply here: this container has no `data/processed`.
- **E3.** Register with `scripts/resume_jobs.sh`, giving the before-build directory as an argument if the counts branch has landed.
- **E4.** Create or enable the four check-in routines. Four routines bound to `session_01RNHwqTkjjENH7yo98idnBU` already exist (`docs/job_harness.md` L46-50).
- **E5.** While the job runs, edit no script and do not pull. When it ends, start no next step without the owner's go-ahead.
- **E6.** Afterwards, commit the files the stages write into the tree.

## 4. Could not settle
1. Part A Q1, the rebuild against item 37's dry run. The owner set it aside; options (b) and (c) would add the rest of item 37.
2. Whether the 37k pass must finish before the job starts or only before stage 6.
3. Whether 37a, v2.1.1 and 9.97 must land before the before build. Only the session's landing order says so.
4. Whether any v2.1.1 or Reactome pore stops the electrical pass. This was not run.
5. Which build 9.135's "before the build" means. It is read here as the encoder's.
6. The 37o compartment-v pH gap: before or after the job is not stated.
7. 9.80's phrase "built in the rebuild", when no job stage runs the encoder.
8. Five or six pituitary lineages, and whether they come before or after the job.
9. Whether Part F 7 (the MAR20093 re-anchor) was already shown to the owner.
10. The words of the 7 December withdrawal.
11. Which checkout and disk the job will run on.
12. Whether batch F can be read on Fable at all.
13. Whether main's full suite passes now (not run), and whether 9.117 or 9.76 hold the job (no text says they do).
