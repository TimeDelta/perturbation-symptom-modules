# What must happen before the v5 rebuild job starts: checked and merged (8 December 2026)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also").
>
> What is true of it, read from its own logs and the workflow journal (`v5-rebuild-blockers`, `wf_2379da60-1f0`): it is
> the checker's merge of three read-only sweeps of what must happen before `scripts/rebuild_v5_job.sh` starts (main's
> documents, the scratch question sheets and answers, the held branches), written on 8 December 2026 and finished at
> 21:04 UTC (its log's step 3: "Done. Handing back."). The checker and the three sweeps ran on Opus 5.5
> (`claude-opus-5-5`); none ran on Fable. They read the repository, its branches and the session's own drafts and no
> outside source. Where it says what an owner's answer means, that is the session's reading, not a ruling. No independent
> check of it exists: it is itself the check of the three sweeps.
>
> The workflow ran twice. It was launched at about 20:31 UTC and resumed at 20:44:32 UTC. The scratch sweep finished in
> the first run and its result was kept. The main and branches sweeps of the first run did not finish and were started
> again: the main sweep's log records it under its section 17 ("Restarted pass"), continuing from sections 1 to 16 of the
> first. The check started at 20:55 UTC. Its log stamps steps 2 and 3 "~21:15" and "~21:40", later than `check.md`'s own
> time (21:04:41 UTC) and the end of its run (21:05 UTC), so those stamps are the pass's estimates.
>
> Paths in it to the session's scratch directory (`/tmp/claude-0/...`, and folders such as `v5ans/`, `questions1207/`,
> `fable_queue_1208/` and `record_answers_1208/`) name the session's working copy on 8 December 2026. Filed from its own
> folder `v5_blockers_1208/`: `check.progress.md` as `v5_rebuild_blockers_2026-12-08.progress.md`; the sweeps' logs
> `main.progress.md`, `scratch.progress.md` and `branches.progress.md` as `v5_rebuild_blockers_2026-12-08.sweep_main.progress.md`,
> `.sweep_scratch.progress.md` and `.sweep_branches.progress.md`; and in the folder `v5_rebuild_blockers_2026-12-08/` the
> helper `cells.py`, with the items the three sweeps returned (`sweeps_returned_items.json`) and the summary this check
> returned (`check_returned_summary.md`), both taken from the workflow journal, where alone they were kept. Not filed: the
> main sweep's `open_rows.json`, a parse of the open rows of `docs/open_decisions.md` at the commit it read. The other
> scratch folders it names are not part of this filing.
>
> No correction to it is known to this filing. The state it reads (branch tips, what `main` holds, the disk, Fable's
> limit) is that of 8 December 2026 about 21:00 UTC and has moved since.

Read-only check of the three sweeps (main's documents, the scratch question sheets and answers, the held branches).
State read: `main` = `origin/main` = `b2e857f7` (git ls-remote, 8 December 2026 about 21:00 UTC); worktree
`/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208`. Branch tips and counts are against
that commit (`git rev-list`, `git cherry`). Progress log:
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/v5_blockers_1208/check.progress.md`.

**Bottom line.** The job cannot start before Fable is back (12 December 2026, 15:00 UTC). Two things in the chain must
be done on Fable: the item 24 / 37k clearing-enzyme pass (P5, parked), and the drafting of the 9.151 corrections rows
for MAR07634, MAR09886 and MAR09873. Every other landing in the session's order waits on the second, because
`humangem-v211-ready` lands first. Until then a session can do the engineering in (B) and put the questions in (A)
to the owner.

## 1. Items dropped or corrected in the check

Dropped as blockers of the job (the evidence does not support "before the job starts"):

- **9.39, the tier rule "before the rebuild".** The clause was written on 15 October 2026 (commit `c2e475f3`), about
  an earlier rebuild. The 6 December gating list does not name it. The row is still open, but not as a gate.
- **The study sheet's "Rebuild ·" lines: 9.81 count 3, 9.154 [R 9], 9.156 pineal reading.** The rows place these
  after the job. 9.81 says "owed before the build, on the v5 rebuild: this row's four counts" (counts on the rebuilt
  graph, before the 37f encoder build). 9.154 says "it is built with 37g". 9.156 says "Nothing is built or changed by
  this row".
- **9.80 (a), the coupling cap (branch `coupling-cap-980`).** It is encoder-side: `linear_response_encoder.py` and
  `run_main_model.py`, which no job stage runs. Its registering amendment is "drafted for the owner" (e5e4e6ef). Its
  "stays open until (a) is built in the rebuild" is listed in section 4 as unsettled wording, not as a gate.
- **Blockers questions 1.4 and 1.5 as "no recorded answer".** The owner answered both on 6 December, in chat:
  "isolate 37b" and "only on 2.1.1". The words are in the scratch drafts `v5ans/` and are not on main. 1.4 was then
  refined by Part C 15 (option a). What is still open is the recording, under Part B question 6 (see A1). 1.5's guard
  is not needed if v2.1.1 lands before the job.
- **"Contradicted FDA rows go to Fable, then the owner".** P5's record finds no FDA row contradicted (section 10, "no
  row is contradicted"). That step is empty unless the rest of the pass finds one.
- **Already done:** the 6 December go-ahead ("1 go ahead", CLAUDE.md "Reading sources"); MAR11311 (Q-A option (i));
  "group 1 and the changed reactions only" (No. 1); Fable's answers to Nos. 5 to 36 accepted; No. 78 "B1 yes";
  MAR08441 and MAR06793 "B2 both"; 9.112 (c) confirmed (Q16); Q10; Q11; Q17; Q18; Q20; Q21; Q23. All are recorded on
  main.
- **After the job, by their own text:** the step (3) count, the chloride arithmetic of 9.4, the checks of Nos. 6 and 17,
  37b's [P 2] counts, item 41, P8 (the 9.76 tier), the [P 14] check of the v5 carrier rows, the sign sweep of 9.86.
- **Not the rebuild, by recorded text:** Q27 (TRPV5 and TRPV6; 8 December sheet section 3); the Golgi pair (Nos. 72
  to 77); the group 2 and 3 removals (Nos. 37 to 57); the nine proposed rows; the GitHub pages (all from 9.151's
  status, "not holding the rebuild"); the 8 December cyclase rulings, Nos. 58 to 65 (9.97, "the v5 rebuild does not
  wait for them"); the 9.76 lowered prior (deferred; "Not a graph input").

Corrected from the sweeps:

- **P5 is not "being finished on Opus 5.5".** `fable_queue_1208/README.md`, "State, 8 December 2026, afternoon: P5,
  P9 and P7 parked": the waived run ended with every agent switched to Opus 4.8. The owner then chose "Minimal briefs
  on Fable", so the passes are parked, unfiled, in worktree `fable-queue-1208`. Still owed for P5: sections 0, 11
  (O1 to O10) and 12, the bibliography drafts, and the eight batch-F rows. The classifier blocked batch F on Fable and
  on Opus 5.5 alike. Section 9 is now written, under the waiver.
- **Disk.** `df` shows 16 GB free on the volume, not the 24 GB the 7 December sheet gives.
- **Main's `docs/exploration_queue.md` item 24 still says "Not started."** In scratch, P5 holds 420 rows and 336
  candidate edges over 150 medications. Main is stale relative to scratch; this is not a contradiction of a ruling.

## 2. Contradictions found

1. **Does the 9.97 cyclase branch hold the job?** The recorded go-ahead starts the job "once the held branches of
   item 2 have landed". That list names "9.97's cyclase edges" (`docs/drafts/v5_blockers_for_the_owner_2026-12-06.md`
   L26-31). 9.97's status on main says "The edge changes and the evidence family wait for the batched rebuild ... Owed
   besides: the three edges on the branch." Against both, the scratch recording draft says "none of it holding the v5
   rebuild: its landing with the three G beta gamma edges re-signed" and "Row 9.97 does not hold the rebuild"
   (`record_answers_1208/final.md`, section 6). Main's "Owed from these rulings, none of it before the rebuild" covers
   only the 8 December rulings (Nos. 58 to 65), not the branch or the 7 December edges. On the recorded texts, the
   branch lands before the job. The scratch reading is the session's own and is not on main.
2. **Pitavastatin.** The same go-ahead list names "the pitavastatin correction under rule 14 (a)" (draft L33). Row
   9.31 keeps pitavastatin excluded under rule 14 (a). Row 9.92 (c) says it "is wired in as a perturbation" and that
   "pitavastatin's wiring ... is not built". The two rows on main disagree; sheet question 34 says so. The owner's last
   word is "leave to fable" (scratch `owner_answers_1208.md`, D6). The session's brief for P9 says it "Does not gate
   the rebuild" (`fable_queue_1208/README.md` L88). The 7 December sheet puts Q34 under Part D, "Before the rebuild
   starts", and says that "an answer after the rebuild reruns the label stages and probably the compound graph". No
   owner text says whether the job waits for P9.
3. **37k timing.** The dated note of item 37k has the Fable pass run "before the rebuild's fine stage builds
   `graph_full_neuronal_split_binders_drugs_v5`" (stage 6) and says that "the rebuild waits for the pass (the owner:
   'the rebuild waits til then')". The exploration queue (L1457-1458) has it run "before the v5 rebuild builds the
   medication graph, the rebuild waiting for it". Whichever reading holds, the wiring (`a4414199`, a change to
   `scripts/rebuild_data_layer.sh`) has to be on main before the job starts (CLAUDE.md, Jobs). So in practice the pass
   and the table come first.
4. **Q15's assumption fails in code.** Q15 option (a) takes the third 37b count, mechanism targets moving from a
   plasma to a brain site, on the job's stage-1 graphs. `job-37b-counts-1207`'s header found that this count reads the
   v5 compound graph, which stage 6 builds after stage 3. So it "cannot be taken on stage-1 outputs, which the option
   chosen assumed it could", and "How the v5 count is taken is left to the owner".
5. **Part B question 6 (iv) open or not?** `draft_partC_answers_1207.md` L60-61 says it is "still open".
   `owner_answers_1208.md` L85 lists only "question 6 (i), (ii), (iii) and the BRENDA-stage guard; question 7" as open
   and leaves out (iv). No answer to (iv) was found, so it is treated as open.
6. **The 37b region rule and the pituitary lineages.** The owner accepted the region rule with a condition: "that's
   fine but it needs to make sure to create those new cell types so their relative gene expression levels can be
   unique". The pituitary was ruled into six classes, one per HPA lineage ("separate classes"; prereg L2990-2999).
   `item37b-ready` lands the rule without them (`experiments/build_cell_class_weights.py:16`, "the pituitary lineage
   classes of item 37b are not built yet"; the same on main). 9.155 also says "five pituitary lineages" where 37b says
   six (7 December sheet, Part F 6).
7. **Q32, the nine GPX rows.** The owner answered in scratch: D4 "option b", then "hold out" for MAR01389. 9.151's
   status on main still lists "the nine proposed rows" as open. The 7 December sheet had Q32 in Part D ("changes the
   v5 graph"). The 8 December sheet (section 3.2) and 9.151 place it "not the rebuild". The answer is unrecorded, but
   it does not gate the job.
8. **Q33 (ii).** Scratch has "yes. All 155" (D5, 8 December), and `fable_queue_1208/README.md` still quotes it. The
   later recorded ruling is No. 1: "group 1 and the changed reactions only" (8 December sheet, "Added" section;
   9.151). The later ruling governs, and the README is stale. So is its line that P1 "gates" the rebuild through
   MAR11311, which was emptied on 8 December.
9. **The 7 December "Go ahead with the held branches and rebuild".** A scratch sheet calls it "withdrawn" (7 December
   sheet, Part F 1). The two `land-1207` commits still quote it (`98e0d264`: "quoted only as why the branch landed"),
   and so does the 9.112 status edit on that branch. The words of the withdrawal were not found in any file.
10. **Stale branch text.** `b6c235c8` and the 37a build log call `3735c701` "not yet on main", but it is on
    `origin/main`. On `item37b-ready`, `build_physiology_graph.py:535-537` still calls TPM the "default of a question
    still open", although Q17 ruled it (prereg L3009).

## 3. Confirmed blockers, grouped

"Holds" gives how firmly the evidence ties an item to the job's start: **yes** means it is stated or follows from a
stated rule; **unclear** is explained on the item.

### (A) Waiting on the owner's ruling or action

- **A1. Part B question 6 (i)-(iv), the BRENDA guard, and the recording of 1.1, 1.4, 1.5 and Part C 14-15.** (iv) asks
  whether a session may start 37b's "before" build and register it as a job. The before build runs for hours and comes
  before the job in the landing order. Holds: yes for (iv); the rest is recording. Evidence: 7 December sheet L109
  ("**iv.** 'isolate 37b' also lets a session start the 'before' build of 37b and register it as a job. '1 go ahead'
  named only `scripts/rebuild_v5_job.sh`"); `draft_partC_answers_1207.md` L60-61; main commit `b4167733` ("14 and 15
  are not recorded here").
- **A2. Confirm the drafted rows before they are pushed** (CLAUDE.md, Pushing: "The session's reading of the owner
  waits for the owner"). These are: row 9.167 for Q14 with "C yes", including its two [ask] consequences
  (`expression_below_detection` False on reactions; the rewiring control recomputes neither value nor flag); the
  rewritten 9.112 status-cell wording of `land-1207` (7 December sheet, Part F 1: "show you the status-cell wording
  before the push"); and the MAR20093 re-anchor on `humangem-v211-ready` (Part F 7: "I will show it to you"). Holds:
  yes, since each belongs to a landing in (D). Evidence: `questions1207/batch3_drafts_1208.md` L10-34; Part F 1 and 7.
  Whether Part F 7 was already shown was not found.
- **A3. How the third 37b count, on the v5 compound graph, is taken.** Holds: unclear. The counts gate nothing ("no
  registered rule makes them a gate"). But if the answer needs a change to the job's stage order, the change has to be
  made before registration, because the script cannot be edited while it runs. Evidence: `job-37b-counts-1207`
  `scripts/rebuild_v5_job.sh` header ("How the v5 count is taken is left to the owner").
- **A4. Does the job wait for P9 (pitavastatin, Q34)?** Holds: unclear (contradiction 2). The go-ahead list names "the
  pitavastatin correction under rule 14 (a)". An answer after the job reruns the label stages and probably the compound
  graph. Evidence: draft L33; 7 December sheet L456-472; 9.31 against 9.92 (c).
- **A5. The questions P5 will put (O1 to O10), at least O2, the five edges resting on CPIC alone, and any question
  that settles which rows become `clears` edges.** Holds: yes for the edges they decide (37k: "the v5 graph takes a
  `clears` edge for each pair the pass sources"). Section 11 is not yet written. Evidence: P5 record (worktree
  `fable-queue-1208`) L218-225, "Five edges rest on CPIC alone ... Question O2"; progress log, round 13 stop note.
- **A6. Open CPIC's data-usage policy page (owner action).** It is needed before any CPIC-derived row enters the
  build. Holds: yes if the five CPIC-only edges, or any CPIC-counted source, go in; otherwise no. Evidence:
  `docs/exploration_queue.md` L1465-1466 ("it is read before a CPIC row enters a build"); `docs/data_sources.md` L94;
  P5 record L225 ("Every CPIC-derived statement rests on the data-usage policy this pass did not open").
- **A7. Whether waived work needs a Fable recheck before it is relied on (sheet Nos. 166-168; CLAUDE.md, "Models").**
  Holds: unclear. It decides whether P5's waived sections (section 9, the section 6 counts, the `build_rows.py` fixes,
  the batch-10 fold-in) are rechecked on Fable before the `clears` edges are built. Evidence: 8 December sheet
  sections 3.8 and 6.1; `owner_answers_1208.md` L92-94.
- **A8. Part B question 7: does the v5 carrier table go into `configs/` or `data/processed/`?** Holds: unclear. Stage 6
  of the job writes `configs/drug_plasma_carriers_v5.csv` today, so option (b) means a code change before the job.
  Evidence: 7 December sheet L117-128; `owner_answers_1208.md` L85.
- **A9. May 37b land without the six pituitary lineage classes?** Holds: unclear (contradiction 6). Evidence: prereg
  L2990-2999; `experiments/build_cell_class_weights.py:16`.
- **A10. Copy the four GEO GSE100472 files onto the job's disk (owner action).** Holds: unclear. The job does not fail
  without them; it "builds the classes without the pineal". But the pineal class of 9.76 is meant to be in "every
  rebuild". Evidence: `scripts/fetch_raw_sources.sh` L180-187; `docs/study_sheet.md` L20 and L323. On this container
  `data/raw/geo` holds only GSE217837.
- **A11. The 26.0 per-type pin for 9.155** (see B6). Holds: yes (go-ahead list: "9.155's per-type file"). The fix may
  need an owner choice, because `hpa_type_reads` refuses 26.0's "cerebellar purkinje cells" type (`b1073f94`), and
  changing how reads are reconstructed is a method choice.

### (B) Engineering a session can do now (no owner, no Fable)

- **B1. The 9.151 builds on `humangem-v211-ready`.** Holds: yes; 9.151's status says "owed before the rebuild, by a
  session". To build: methylcobalamin's MAM03322 and MAR03138 restored (a new correction kind); the merged SERCA, SPCA
  and ER-release nodes and the TMCO1 leak node, with Human-GEM's Ca2+[r] going to the 9.75 store pool (No. 25 takes
  option (a) until No. 72 is ruled); a switch that leaves Reactome 352029 out; replacing the MAR00334 test fixture
  (still in `tests/test_reactome_import.py` L102-291 on the branch); a test that applies MAR11311's emptied rule to a
  built graph (`68ef14da` only tests that the table parses). Also on the branch: the stale comments
  (`build_neuronal_graph_variant.py` L115-116, `human_gem_corrections.py` L29, `reactome_import.py` L180), a check that
  the five (gene, MAR07629) pairs are removed, and a merge of main (37o is `d2f49c97` on main, `16201d7d` on the
  branch). A `git grep` of the branch finds no MAR07634, MAR09886, MAR09873, 352029 or MAR03138. Evidence:
  `docs/open_decisions.md` L261 (9.151 status); `record_answers_1208/final.md` section 6.
- **B2. Rewrite `land-1207`.** Holds: yes. Its `means` text still ends "The parts of item 37 registered and not built
  (...) are not in this build", against Q10 ("leaves the list of what is not built to item 37"). It dates the switch
  "7 December 2026" instead of the landing day, and it quotes the withdrawn go-ahead. It also needs two fixes ported
  from `worktree-agent-a2e095203a58a21f3`: `ec370c4c` (dated test docstrings) and `f8c21d50` (the registered_core sort
  key). Evidence: `git show land-1207:configs/registered_rules.json`; 9.112 L232; 7 December sheet, Part F 1-2.
- **B3. The 9.97 branch: re-sign GNB1→ADCY5, GNB1→ADCY6 and GNG2→ADCY6.** Holds: yes (contradiction 1). On the
  branch, `G_BETA_GAMMA_STIMULATION_RULED_EDGES` holds only `("GNG2", "ADCY5")`. GNB2→ADCY2 already takes the new
  relation. Take Nos. 58, 60 and 64 where no new code is needed, else at the next build, and correct the branch's
  comments on GNB5. Evidence: `worktree-agent-ad1bb3625b6b60fc4:mechanistic_pathway_learning/graph/build_physiology_graph.py:345`;
  9.97 L217.
- **B4. `hpa-scaling-9155`.** Holds: yes. Owed: the decision-row update, the regenerated pages, and five study-sheet
  stamps (`d282955a-f81a`, `64d7b2e6-81e2`, `c642a74c-b09e`, `098c9a09-8f0f`, passage `mtp7zsmsxgy.36327`). No full
  suite is recorded. Evidence: `b1073f94`.
- **B5. `d5-brain-flag-1208` and `job-37b-counts-1207`.** Holds: yes, both precede the before build or registration.
  Neither has a full-suite run (d5 shows "135 passed / 5 skipped", targeted only). Evidence: `ae92ac28` ("Fixed on
  main before the 'before' build"); `8289d8fb`; CLAUDE.md, Jobs ("Commit code before starting a job").
- **B6. 9.155's per-type pin moved to the 26.0 file** (`rna_single_nuclei_cell_type.tsv.zip`, e3b09b5d). Blocked by
  the `hpa_type_reads` refusal (A11). Holds: yes. Evidence: 9.155 L265; `b1073f94`; Part F 4 ("These land before the
  'before' build").
- **B7. `item37b-ready` before landing.** Holds: yes. Merge main (three code-file and three page conflicts by Part F
  3); correct the about ten comments dated "4 December 2026", the TPM comment at `build_physiology_graph.py:535-537`,
  and item 37b's "open under 9.155" paragraph (Part F 8). Evidence: 7 December sheet, Part F 3 and 8; prereg L3026.
- **B8. The 37a branch (`worktree-agent-abd4b2171043eaba3`).** Holds: yes. No full suite since the 8 December Nax
  commits (`7a6ea038`, `e2c66679`, `b6c235c8`). The last run, on 4 December at `e789337`, had 5 failures, all
  study-sheet stamps. Also correct the stale "3735c701 not yet on main".
- **B9. 37a's brain-expression gate for pores from every source** (amended 7 December). Holds: unclear. It is ruled
  and "Not built" on any branch. Under 37b's rule it removes none of the 56 pores by the file count. Step 6 of the
  session's landing order puts it before the before build; that order is the session's, not a ruling. Evidence:
  prereg L2887-2898; `af21b81a`.
- **B10. Disk.** Holds: yes in practice. 16 GB is free; the size of a v5 data layer is unmeasured; the before build
  and the job each write a data layer. Free space only under the deletion rule (CLAUDE.md, Jobs).
- **B11. A dry run of the graph stage on the combined code** (v2.1.1, the switch, 37a). Holds: unclear (prudent). A
  reversible or two-way pore that reaches the electrical pass raises `ValueError` and stops the build
  (`reactome_import.py` L873-876). v2.1.1 puts PXMP2 on 40 reversible peroxisomal transports (No. 71), and the
  Reactome pores were "not checked here" (draft L64-67). The before build would expose such a failure before the job
  does.
- **B12. Fold the expanded table into the build and land the 37k wiring** (carry `a4414199` to main; correct line 1
  of `experiments/build_drug_clearing_enzymes.py`, "Which enzyme clears which study drug, from the FDA Table ...").
  Holds: yes. This waits on C1 and A5. Evidence: main `scripts/rebuild_data_layer.sh` L215-218 passes
  `--clearing-enzymes` only to the v4 `_enzymes` graph; `5fb9f9cd`.

### (C) Waiting on Fable (exhausted until 12 December 2026, 15:00 UTC)

- **C1. P5, the item 24 / 37k pass.** Owed: sections 0, 11 (O1-O10) and 12; the bibliography drafts; the eight
  batch-F rows (pilocarpine, prilocaine, propoxyphene, quazepam, retigabine, rufinamide, trimethadione,
  trifluoperazine), which the classifier blocked on both models; then filing. Holds: yes ("the rebuild waits for the
  pass"). Evidence: prereg item 37k L3384-3387; `fable_queue_1208/README.md`, afternoon state; P5 progress log, round
  13 stop note. Risk: batch F may stay blocked on Fable too; if so, the owner decides whether the pass files without it.
- **C2. The corrections rows for MAR07634** (the 5-HTP/leucine exchange, no gene) **and for MAR09886 and MAR09873**
  (inward only, 3 Na+ : 2 Cl- : 1), "drafted on Fable", carrying the last check's two points. Holds: yes (9.151:
  "owed before the rebuild"). Evidence: 9.151 L261; `record_answers_1208/final.md` section 6.
- **C3. P9, pitavastatin and the blood-brain barrier.** Holds: unclear (A4). Steps 2 to 4 are owed and there is no
  record yet.
- **C4. A Fable recheck of P5's waived parts**, if the owner rules one is owed (A7). Holds: unclear.
- **C5. The licence check of HPA's 26.0 single-cell-type table** for the pituitary lineages (Part F 5). Holds:
  unclear (A9).

### (D) Landings and their order

The order is the session's reading of "isolate 37b" (7 December sheet L246-256, "not your words"), with Q14 (a) and
Q15 (a). Each landing passes the full suite before it is pushed and stamps the study-sheet entries its files name.

1. `humangem-v211-ready` (10 commits not on main; 251 behind), after B1, C2 and the MAR20093 showing (A2). It must be
   on main before the job ("only on 2.1.1"), and before the before build if 37b is to be isolated. **This is why the
   whole chain waits on Fable (C2).**
2. `land-1207`, the 9.112 switch with an `Amends:` trailer, rewritten (B2). It goes before 37a, which reads
   `pores_and_clamped_pools` only, and before the before build ("The pore count means something only if the switch
   is in both builds", Q15). 9.113 reaches a graph only through it.
3. The 9.97 branch, `worktree-agent-ad1bb3625b6b60fc4` (5 commits; 281 behind), with B3.
4. The 37a branch, `worktree-agent-abd4b2171043eaba3` (13 commits; 281 behind): the pore splits, K_ATP as two
   populations, Nax option (b).
5. `hpa-scaling-9155` (2 commits) plus B6, "before the 'before' build" (Part F 4).
6. 37a's every-source gate, if it is built (B9).
7. `d5-brain-flag-1208` (3 commits) with row 9.167 (A2), "before the 'before' build" (Q14 a).
8. `job-37b-counts-1207` (3 commits), at any point before registration.
9. **The 37b "before" build**: the graphs and fine stages of main, written to a `data/processed` that is not the job's.
   It needs A1 (iv).
10. `item37b-ready` (9 commits; 251 behind), with B7.
11. The expanded clearing-enzyme table and the 37k wiring (C1, A5, A6, B12). At the latest before stage 6, but
    `rebuild_data_layer.sh` changes, so before the job starts.
12. The job (E).

Shared files mean each later landing merges main again: `build_physiology_graph.py`, `gene_protein_split.py`,
`reactome_import.py`, `membrane_potential.py`, `build_neuronal_graph_variant.py`, `rebuild_data_layer.sh` and
`fetch_raw_sources.sh` are each touched by several of these branches.

### (E) Starting the job itself

- **E1.** Every landing above is on main, and the code the job runs is committed (CLAUDE.md, Jobs;
  `scripts/rebuild_v5_job.sh` L105-106).
- **E2.** On a disk with an earlier build, delete the v5 label selections, `phenopacket_store_v5` and
  `clinical_trial_outcomes` first (header L73-83). This does not apply on this container, which has no
  `data/processed`.
- **E3.** Register with `scripts/resume_jobs.sh`. If `job-37b-counts-1207` has landed, give the before-build directory
  as an argument (an absolute path with no spaces): "a variable set in the session that registered it is gone at the
  first relaunch".
- **E4.** Create the four check-in routines bound to the registering session (`docs/job_harness.md` L61). Note that
  four routines bound to `session_01RNHwqTkjjENH7yo98idnBU` already exist (`docs/job_harness.md` L46-50); if that
  session registers, it can enable them rather than create new ones.
- **E5.** While it runs, edit neither `rebuild_v5_job.sh` nor `rebuild_data_layer.sh`, and do not pull. When it ends,
  start no next step without the owner's go-ahead in their own message (`docs/job_harness.md` L111).
- **E6.** After it ends, commit what the stages write into the tree (the BRENDA tables, the v5 carrier table, the
  generated pages), with the generators and the suite (header, "What this script does not do").

## 4. What I could not settle

1. **Part A question 1, the rebuild against item 37's dry run.** The owner set it aside ("Set aside by you for later:
   question 1", 7 December sheet header). Under options (b) or (c), the job would also wait for [P 1], 37a's Reactome
   splits, 37c, 37d, the pituitary lineages, and possibly 37f-h. The recorded go-ahead stands meanwhile.
2. **Whether the 37k pass must finish before the job starts or only before stage 6** (contradiction 3). In practice
   it comes first, because the wiring changes `rebuild_data_layer.sh`.
3. **Whether 37a, v2.1.1 and 9.97 must land before the before build.** Isolating 37b implies it, but only the
   session's landing order says so.
4. **Whether any v2.1.1 or Reactome pore stops the electrical pass** (B11). This was not run.
5. **9.135's "owed before the build"** (the pH-optimum curation on Fable). It is read here as the encoder's pH term,
   not a job stage. The row also lists "after the v5 rebuild: the ceiling on the learned pairs", which supports that
   reading, but the row does not name the build.
6. **37o's compartment-v pH gap** ("a value for it needs a source, which is research (Fable)", draft L71-73). Before or
   after the job is not stated.
7. **9.80's "The row stays open until (a) is built in the rebuild"**, when no job stage runs the encoder.
8. **The five HPA pituitary lineages' table** (9.155: "not built: the five pituitary lineages, whose HPA table no
   script pins"). Five or six lineages, and before or after the job: neither is stated (A9, C5).
9. **Whether the MAR20093 re-anchor (Part F 7) was already shown to the owner.** No record was found.
10. **The withdrawal of the 7 December "Go ahead with the held branches and rebuild".** Only a scratch sheet evidences
    it; its words were not found.
11. **Which checkout and disk the job runs on.** E2 and A10 depend on it.
12. **Whether batch F of P5 can be read on Fable at all**, since the classifier has stopped it on both models.
13. **Not verified in this pass:** whether `main`'s full suite passes now; any branch's suite after its last logged
    run; and whether 9.117's open points (dextromethorphan, valbenazine) or 9.76's open clause hold the job. No text
    says they do.
