# Check pass: v5 rebuild blockers (8 December 2026) - progress log

Read-only. Worktree record-answers-1208 at HEAD b2e857f7 (= origin/main as fetched locally).

## Step 0 (start)
- Inputs: the three sweeps (main, scratch, branches) in the brief. Predecessor logs: main.progress.md, scratch.progress.md, branches.progress.md in this folder.
- Next: check ls-remote for origin/main, then verify each yes/unclear item's evidence.

## Step 1: state (8 Dec ~21:00)
- git ls-remote origin main = b2e857f7 = worktree HEAD. Local main checkout is at 2961b5a5 (behind).
- Branch tips/ahead/behind vs origin/main: land-1207 98e0d264 (2 ahead); a2e0952 48d2e478 (9; only a4414199 37k wiring + switch d5ba757f + doc fixes not on main by content); abd4b2 2605bdda (13); ad1bb3 d15faa79 (5); humangem-v211-ready 68ef14da (10); item37b-ready 9aa2b720 (9); hpa-scaling-9155 b1073f94 (2); d5-brain-flag-1208 e2c68efd (3); job-37b-counts-1207 30c9fa9b (3); coupling-cap-980 cb996aa0 (2). git cherry: all their listed commits are "+" (not on main by patch).
- 8 Dec sheet end sections read (L3682-3757): answers to Nos. 1,2,3,4,5-36,58-65,69(reversed to b),78, B1-B5, Crossref. "Two conditions still point at numbers not answered: No. 25 follows No. 72; No. 30 is read with No. 71." No answer on Nos. 37-57, 66-68, 70-77, 79-210.
- decision_status.json + open_decisions status cells read for 9.39, 9.76, 9.80, 9.92, 9.97, 9.107, 9.112, 9.113, 9.117, 9.133, 9.135, 9.151, 9.155, 9.166. Quotes in the sweeps match.
- prereg 37k dated note (L3375-3398) confirmed: "the rebuild waits for the pass"; "before the rebuild's fine stage builds graph_full_neuronal_split_binders_drugs_v5".
- exploration_queue item 24: "**Not started.**" on main (L1471); the scratch P5 pass is in fact well along but PARKED (fable_queue_1208/README.md "State, 8 December 2026, afternoon: P5, P9 and P7 parked"; owner chose "Minimal briefs on Fable"; owed: P5 sections 0, 11, 12, bib, eight batch-F rows classifier-blocked). So the scratch sweep's note "being finished on Opus 5.5" is out of date.
- P5 record (fable-queue-1208 worktree, untracked) L218-225: "Five edges rest on CPIC alone" ... "Every CPIC-derived statement rests on the data-usage policy this pass did not open. Question O2." => CPIC policy page is a real gate for those 5 edges.
- Next: Q15 / job-37b-counts, Part B Q6 / blockers 1.4 / 1.5, 9.97 conflict, pitavastatin conflict.

## Step 2: evidence checks (8 Dec ~21:15)
- Part C words "c14 option a / c15 option a" are on main only in commit message b4167733 ("14 and 15 are not recorded here"); no document records them.
- 6 Dec words "isolate 37b", "only on 2.1.1" exist only in scratch v5ans/ proposed trees (not on main). Part B Q6 (i)-(iii)+guard and Q7 open (owner_answers_1208.md:85). Q6 (iv): draft_partC_answers_1207.md:60-61 "still open"; owner_answers_1208.md:85 omits it from the open list; no answer found -> treat as open, report inconsistency.
- 7 Dec sheet L246-256 landing order is "as the session reads 'isolate 37b' (not your words)".
- 9.97 branch: G_BETA_GAMMA_STIMULATION_RULED_EDGES on ad1bb3 holds only (GNG2, ADCY5); GNB2>ADCY2 in new relation built; three re-signed edges of 7 Dec NOT built. Contradiction: draft L26-31 (go-ahead, held branches incl. 9.97) vs scratch record_answers_1208/final.md:97,105 ("none of it holding the v5 rebuild"; "Row 9.97 does not hold the rebuild"); main 9.97 status "Owed from these rulings, none of it before the rebuild" refers to the 8 Dec rulings only.
- humangem-v211-ready: 68ef14da = MAR11311 row + table-parse test only; no MAR07634/MAR09886/MAR09873/352029/MAR03138 anywhere; TMCO1 only in a comment; MAR00334 fixture still in tests/test_reactome_import.py.
- land-1207 means text still ends "The parts of item 37 registered and not built (...) are not in this build" and dates the switch 7 December; 98e0d264 quotes "Go ahead with the held branches and rebuild" (withdrawn per scratch 7 Dec sheet Part F 1).
- job-37b-counts-1207 header: v5 compound-graph third count "left to the owner"; count skip does not stop the job; needs before-dir argument at registration.
- reactome_import.py L873-876: an unsettled pore raises ValueError (stops the build). PXMP2 (40 reversible peroxisomal transports in v2.1.1) not shown to reach it or not.
- Pituitary lineage classes: registered in 37b (prereg L2999 "separate classes"; owner "it needs to make sure to create those new cell types"); not built on item37b-ready or main (build_cell_class_weights.py:16 "not built yet").
- Disk: df shows 16 GB available (sheet of 7 Dec said 24 GB).
- 9.39's "before the rebuild" clause dates from c2e475f3 (15 Oct 2026): stale referent.
- P5 parked (README "afternoon" state); P5 record L218-225: five edges on CPIC alone (O2), policy unread.
- Next: write check.md.

## Step 3: report written (8 Dec ~21:40)
- check.md written in four sections: dropped/corrected, contradictions (10), grouped blockers A1-A11 / B1-B12 / C1-C5 / D order 1-12 / E1-E6, unsettled (13).
- Line refs re-verified: 7 Dec sheet Q6 (iv) L109, Q7 L117; draft L67 (Reactome pores not checked); job_harness L61; job-37b-counts header L67-70; prereg L2999.
- Done. Handing back.
