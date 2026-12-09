# v5 blockers pass, 8 December 2026
Worktree: /home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208, HEAD 7aa58713 (2 commits ahead of origin/main 1c2a6aee). Read-only; no reset done.
## 1. scripts/rebuild_v5_job.sh (196 lines)
- Header L97-102: "It is not registered yet. The owner's go-ahead of 6 December 2026 ("1 go ahead") lets a session register it ... and start it once the held branches of docs/drafts/v5_blockers_for_the_owner_2026-12-06.md (section 1, item 2) have landed".
- L75-83: on a disk holding an earlier build, delete label_selection better_v2_full_v5*, phenopacket_store_v5, clinical_trial_outcomes before starting.
- L105-106: register with resume_jobs.sh, enable check-in routines; "Commit the code it runs before starting it".
- Next: read docs/drafts/v5_blockers_for_the_owner_2026-12-06.md, then check_rebuild_inputs.py.
## 2. docs/drafts/v5_blockers_for_the_owner_2026-12-06.md (112 lines)
- S1 item 1 (L16-29): starting answered 6 Dec "1 go ahead"; "The job is registered and started once the held branches of item 2 have landed."
- S1 item 2 (L30-36): held branches: 9.112 switch with 37k clearance edge (worktree-agent-a2e095203a58a21f3), 9.97 cyclase edges, 37a pore splits, 37b (item37b-ready), Human-GEM v2.1.1 (humangem-v211-ready: 9.151 step 3), 9.155 per-type file and point (15), pitavastatin correction under rule 14(a). humangem-v211-ready needs main merged in.
- S1 item 3 (L37-44): 9.151(3) questions (labelled nodes, route, scratch build; GitHub pages).
- S1 item 4 (L45-49): dry run of item 37 [P 2] "before" graph; does dry run wait.
- S1 item 5 (L50-51): BRENDA regenerated on v2.1.1 or also v2.0.1.
- S2.3: compartment v pH gap (Fable). S2.4: v5 carrier rows owe Fable check under [P 14] "before it is relied on" (after build).
- S3: "not gating the rebuild itself" (9.99, 37 values, 9.58, PR1-3, R8, 9.28, timeout/JAPIC, OmniPath).
- Next: check_rebuild_inputs.py, then check status of each held branch on main/origin.
## 3. experiments/check_rebuild_inputs.py (419 lines)
- Refuses (SystemExit 1, ~L391-397) only when an existing output is older than an input listed in INPUTS_OF_OUTPUT (disk state); committed-table-behind-script check reports, not refuses (~L413). Not a pre-start owner item; a disk-state precondition.
- Next: docs/status.md.
## 4. docs/status.md (78 lines), generated at d2305ff5
- 132 open, 77 closed. Owner-waiting 59 incl 9.88, 9.92, 9.151, 9.165; session-owed 44 incl 9.97, 9.111, 9.112, 9.132, 9.155, 9.166. Most recent 9.165 (12-07), 9.166 (12-08).
- Next: git log since 6 Dec; branch list for the held branches.
## 5. git log since 5 Dec on record-answers-1208
- Many recordings on 7-8 Dec (Part C/D answers, 9.157 landing, 37a Nax reversal, sheet rulings 9.151/9.97). No commit subject says a held branch (37b, v2.1.1, 9.112 switch) landed.
- Next: list branches, check whether held branch tips are ancestors of HEAD.
## 6. Branch check (git merge-base / git cherry against HEAD 7aa58713)
- NOT landed: worktree-agent-a2e095203a58a21f3 (9 commits incl d5ba757f "Register pores_and_clamped_pools as the membrane-potential build", a4414199 "Apply the clearing-enzyme table to the v5 drug graph (37k)"); registered_rules.json L79-80 membrane_potential_build still "computed_from_the_pools".
- NOT landed: item37b-ready (9aa2b720), humangem-v211-ready (68ef14da, 8 Dec "Empty MAR11311's gene rule"), hpa-scaling-9155 (b1073f94, 9.155 (15)), r8-choice.
- Landed with new hashes: v5-pore-flux-9112c (08779e7d etc), v5-proton-merge-37o (d2f49c97), v5-small-fixes, v5-rebuild-wiring (ancestor), nax-reversal-1208 (ancestor).
- Next: find branches for 9.97 cyclase edges, 37a pore splits, pitavastatin 14(a); then read decision rows.
## 7. docs/open_decisions.md status cells (open rows parsed to open_rows.json in this dir; 132 open)
- 9.112 L232: "open: switching the registered `membrane_potential_build` to `pores_and_clamped_pools` (an `Amends:` trailer), then the rebuild" -> pre-start, NOT done (registered_rules.json L80 still computed_from_the_pools).
- 9.113 L233: reaches a graph only when switched (9.112).
- 9.92 L212: (a)-(c) wiring on main; "pitavastatin's wiring as a perturbation is not built"; item 41 "registered as amendment item 41, not built"; owner's: extrapolated statin relabel; whether pitavastatin enters (put 7 Dec).
- 9.152 L262: "the fine rebuild is outstanding" (the job itself).
- 9.153 L263: pilot timing "waits on the v5 rebuild" -> after.
- 9.132 L253: open: [P n] values and "the records and rebuild listed here".
- 1.1, 1.2, 4.1, 4.3, 9.11, 9.14, 9.51, 9.53: after-rebuild measurements/draws.
- 9.117/9.121: entering at batched rebuild; open questions not stated as gating.
- Next: long status cells 9.97, 9.151, 9.155, 9.88, 9.81, 9.107, 9.110, 9.106, 9.135, 9.154, 9.157, 9.80 etc.
- 9.97 L217: 8 Dec ruled "the v5 rebuild does not wait for them" (Fable answers); "Owed from these rulings, none of it before the rebuild"; but "Owed besides: the three edges on the branch" (7 Dec rulings: GNB2->ADCY2 etc.), "The edge changes and the evidence family wait for the batched rebuild".
- 9.151 L261: "owed before the rebuild, by a session, on the held branch `humangem-v211-ready`: methylcobalamin's restoration; the corrections rows for MAR07634 ... MAR09886 and MAR09873 ...; the merged SERCA, SPCA and release nodes and the TMCO1 leak node ...; a way to leave Reactome reaction 352029 out ...; the test fixture that uses MAR00334; a test that applies MAR11311's emptied rule"; "of the removed reactions the rebuild waits on group 1 only"; 7 Dec "the transmitter and calcium changes read before the rebuild"; MAR11311 built on branch (68ef14da).
- 9.155 L265: (15) scaling + per-cluster pin "not built"; v26.0 per-type pin "not built"; pituitary lineages not built. Branch hpa-scaling-9155 (b1073f94, 7 Dec) not landed. Status cell does not itself say "before the rebuild".
- Next: rest of long status cells.
- 9.88 L208: owed (c) rebuild edge_evidence with new reader (done by the rebuild); owner sign-offs "do not block". Not pre-start.
- 9.107 L227: "(c) ... queued for a Fable pass before it is ruled"; "Nothing is built on (c) until it answers"; "under (b) the v5 rebuild puts the `clears` edges into the registered graph once item 24's Fable pass has expanded the table (amendment item 37k, 7 December 2026)" -> need 37k to see if pre-start.
- 9.135 L256: "owed before the build: the curation pass on Fable ... a first tranche of 29 proteins from which the build cannot start yet" -> which build? check.
- 9.154 L264: "Owed before the build, filling no ruling ([P 25])... it is built with 37g" -> 37g build, likely encoder; check.
- 9.157 L267: built on main 8 Dec; still owed 37f saturation commit, re-measuring M on v5 (after).
- Next: 9.81, 9.110, 9.106, 9.80, 9.22, 9.26, 9.31, 9.39, 9.44, 9.47, 8.5.
- 9.110 L230, 9.106 L226, 9.22 L138, 9.26 L142: after-rebuild counts or owner rulings not stated as gating.
- 9.80 L200: "Ruled 7 December 2026: option (a)" ... "The row stays open until (a) is built in the rebuild." -> check if graph-level code and on main.
- Next: 9.81, 9.31, 9.39, 9.44, 9.47, 8.5.
- 9.31 L147: prazosin "enters the tables at the next fine rebuild" (built in config). Not pre-start.
- 9.39 L159: "Needs the owner's call on whether to commit the rule before the rebuild or defer the whole tier question" -> owner-open, ambiguous whether gating.
- 9.44, 9.47: post-rebuild checks.
- Next: 9.81, 8.5 (long), then decision_status.json.
- 8.5 L102: built; nothing pre-start.
- 9.81 L201: "owed before the build, on the v5 rebuild: this row's four counts and the positive-feedback cycle count" -> counts on the rebuilt graph (after), before the 37f encoder build.
- Next: configs/decision_status.json.
## 8. configs/decision_status.json (reasons mentioning rebuild)
- 9.80 session 12-07: "the constraint is owed to the rebuild".
- 9.97 session 12-08: "owed by a session: the branch's landing with three more G beta gamma edges re-signed and, where it takes them without new code, the changes of sheet Nos. 58, 60 and 64 (else the next build); the batched rebuild, then the sign sweep"; Fable sweep "does not hold the v5 rebuild".
- 9.112 session 12-08: "the Amends: switch of membrane_potential_build, then the rebuild".
- 9.151 owner 12-08: "the builds and checks they call for are owed by a session before the rebuild; waiting on the owner, not holding the rebuild: the Golgi pair ..."
- 9.166 session 12-08: "built on item37b-ready, on main when that branch lands"; open for owner: wording, GTEx older symbols.
- 9.135 session 12-08: "the rest of the pass is owed before the build" (which build?).
- 9.39 owner: "whether to commit the tier rule's form before the rebuild or defer".
- Next: 9.166 and 9.135 row text; 9.80 (a) code location.
- 9.166 L276 status: "built on `item37b-ready` ...; on `main` once that branch lands"; owner's: wording, GTEx older symbols. Not stated as holding rebuild.
- Next: 9.135 decision text (what build), 9.80 (a) code.
- 9.135: compartment_ph used by linear_response_encoder.py, run_main_model.py (not by rebuild_data_layer.sh) -> its "build" is the encoder's; not a data-layer pre-start item (uncertain wording).
- 9.80 (a): built on branch coupling-cap-980 (e5e4e6ef, cb996aa0, 7 Dec), not on main; encoder switch (linear_response_encoder.py, run_main_model.py) + comment in build_physiology_graph.py; default "free" until registered. Graph unaffected -> does not change the job's outputs; decision_status says "owed to the rebuild" (ambiguous).
- Next: docs/preregistration.md item 37 and 37k.
## 9. docs/preregistration.md 37k (L3355-3398)
- "before the rebuild's fine stage builds `graph_full_neuronal_split_binders_drugs_v5`, a Fable pass under item 24 sources which enzymes clear each study medication ... the rebuild waits for the pass (the owner: "the rebuild waits til then")" (7 Dec). Strictly before stage 6; but the clears wiring (branch worktree-agent-a2e...: a4414199) must be in rebuild_data_layer.sh, which cannot be edited while the job runs.
- Next: exploration queue item 24; then rest of item 37 notes (37a, 37b, 37j, 37o, preamble ~L3550).
- prereg L3565-3567: item 37 "What it owes ...: the rebuild of the dry run and the measured sensitivity rank, which the owner put after this registration"; records list held by 9.132.
- Next: 37b section L2988-3026 ([P 2] dry run "before" graph); search [P 2].
- prereg 37b L2988-3026: "Not yet built on `main`; the prepared 37b build reads TPM by default" (L3025-3026); [P 2] counts "come only from that build" (after).
- grep "[P 2]": only prereg L3009 and blockers draft L45 -> dry-run "before" graph question (draft 1.4) has no recorded answer found.
- 9.132 decision text: owes dry-run rebuild + sensitivity rank (owner put after registration), records list; none stated as before the v5 job.
- Next: commit messages of 7-8 Dec answer recordings (5fb9f9cd, e3eec057, b4167733, 0025a912).
## 10. Commit messages e3eec057, 5fb9f9cd, b4167733, 0025a912 (7-8 Dec recordings)
- e3eec057: 9.151 "of the 155 removed reactions the rebuild waits for the owner's rulings on group 1 only and on the changed reactions"; "asked whether Nos. 10 to 12 and 24 to 27 still hold the rebuild: "Yes, as you read it"".
- 5fb9f9cd: 37k "before the rebuild, which waits for it"; 9.151 transmitter/calcium changes read on Fable before the rebuild; item 41 registered.
- b4167733: 9.112 switch text confirmed; 9.151 MAR11311 read on Fable before ruling, rebuild waits.
- 0025a912: "The rebuild now waits only on the builds and checks the status names" (9.151).
- Next: item 41 text, exploration queue item 24 and its opening/priority entry 14.
- item 41 prereg L4075-4111: "(4) When. Not built. It is built before the perturbation set is fixed for the scored runs" (evaluation side, load_experiment_data) -> not pre-start.
- Branches: 37a pore splits = worktree-agent-abd4b2171043eaba3 (13 commits not on main, last 2605bdda 8 Dec, Nax option (b)); 9.97 cyclase = worktree-agent-ad1bb3625b6b60fc4 (5 commits, d46a1d1c 4 Dec, not on main); pitavastatin records branch a8761775 patch-equivalent on main (records only).
- Next: find the pitavastatin correction under rule 14 (a); exploration queue.
- 9.92 decision text: (c) "pitavastatin is wired in as a perturbation, as 9.117 wired named drugs"; "Until it is, the flags enter nothing on v5"; status: wiring not built; 7 Dec new owner question whether pitavastatin enters at all. No text found that says the rebuild waits for pitavastatin, except the 6 Dec draft's held-branch list ("the pitavastatin correction under rule 14 (a)").
- Next: docs/exploration_queue.md.
## 11. docs/exploration_queue.md
- L3-5: "item 24's sourcing pass runs before the v5 rebuild, by the dated note of amendment item 37k".
- L74-77 (priority 14): "since 7 December 2026 the v5 rebuild waits for its sourcing pass (amendment item 37k)".
- L1453-1458 item 24: "Wanted before the v5 rebuild (7 December 2026)... the sourcing above runs on Fable before the v5 rebuild builds the medication graph, the rebuild waiting for it"; CPIC data-usage policy "Unread and the owner's to open"; "it is read before a CPIC row enters a build".
- L1471: "**Not started.** The sourcing is research and runs on Fable."
- L667: some item "Parked. Not on the critical path of the v5 rebuild".
- Next: study sheet Start-here checklist.
## 12. docs/study_sheet.md Start here (L7-24), revision 271
- L11: "these gate the most work, judged from what each row says must come before the rebuild, the head build or the lockbox draw".
- L13 "Rebuild · 9.81, the definition of count 3"; L14 "Rebuild · 9.154, the grouping rule `[R 9]`"; L15 "Rebuild · 9.156, how the pineal class is read"; L23 GSE100472 copy (owner action).
- L323 table: GSE100472 "Blocks: pineal class of 9.76 on every rebuild".
- Next: rows 9.156, 9.76, 9.154 decision text.
- 9.156 L266 status: "Nothing is built or changed by this row" (sheet lists it under "Rebuild": discrepancy).
- 9.154 L264: [P 25] "Owed before the build ... it is built with 37g" (sheet lists under "Rebuild").
- 9.76 L196: pineal class from GSE100472 on main; build_cell_class_weights.py L77 "an absent path builds without it" -> copy on job's disk is a disk precondition (owner action to keep a copy).
- Next: CLAUDE.md bullets (line numbers), job_harness.md, resume_jobs registration state.
## 13. CLAUDE.md (worktree)
- L56-63 analogy rule: sweep "does not hold the v5 rebuild".
- L183-186 robots exception: "register and start `scripts/rebuild_v5_job.sh` once the held branches have landed".
- L480-487 Jobs: never edit a running script; "Commit code before starting a job that depends on it."
- Next: search for recorded answer on dry-run "before" graph (blockers 1.4) and BRENDA (1.5).
## 14. docs/records/2026-12/owner_question_sheet_2026-12-08.md (3757 lines)
- Section 2 "Placed with the v5 rebuild". 8 Dec addition: Nos. 5-36, 58-65, 2 ruled; "Two conditions still point at numbers of this sheet that are not answered: No. 25 follows No. 72; No. 30 is read with No. 71." "Nos. 37 to 57 and 66 to 210 are not answered yet, except Nos. 69 and 78".
- Next: check humangem-v211-ready content for 9.151's pre-rebuild list.
- humangem-v211-ready: has MAR11311 emptied + test (tests/test_human_gem_corrections.py L301-343); no MAR07634/MAR09886/MAR09873 rows, no MAR03138 restore, no 352029 exclusion found; TMCO1 only in a comment. So 9.151's pre-rebuild builds mostly NOT done.
- Next: 37a text for build state / branch; item37 pass checks TRPV5/6.
- prereg 37a L2886-2987: 37a (iii) extension, Nax option (b) (reversal 8 Dec) each "Not built"; option (b) built on held branch worktree-agent-abd4b2171043eaba3 (e2c66679, b6c235c8), not landed.
- Next: hpa-scaling-9155 commit messages.
- hpa-scaling-9155 (e0d3a12e, b1073f94, 7 Dec): 9.155 (15) scaling + per-cluster pin built, not landed; per-type pin to 26.0 NOT built because hpa_type_reads refuses 26.0's "cerebellar purkinje cells" type (b1073f94 message); "The GEO pineal files are not on disk" (that container).
- Next: docs/job_harness.md registration requirements.
- docs/job_harness.md L18-24, L61-92: register with one simple command; enable/create four check-in routines bound to the registering session. Procedural part of starting.
- Next: other session-owed/owner rows not yet read: 9.111, 9.114, 9.164, 9.58, 9.99, 9.165, 9.150, 4.12b, 9.28.
- 9.155 decision_status: "the scaling change, the pins and the licence row are owed to a build; the five pituitary lineages' HPA table is still unpinned".
- 9.164: per-resource OmniPath licence check owed; ruled resource stays in graph -> not gating.
- 9.58: "before v0.5" (after rebuild). 9.111: pin at lockbox draw (after). 9.114: graph counts wait for signalling layer (after).
- No recorded answer found for blockers draft 1.4 (dry-run "before" graph) or 1.5 (BRENDA on v2.1.1 vs v2.0.1).
- Next: CPIC row in data_sources.md; then compile.
## 15. Disk state (main checkout /home/user/perturbation-symptom-modules, read-only ls)
- runs/jobs: no rebuild_v5 job registered (carriers_v5_bridge.done, fetch_raw_sources.* present). data/processed has no graph_full_neuronal*. data/raw present; data/raw/geo/GSE100472 absent.
- fetch_raw_sources.sh L178-187: GSE100472 NOT fetched (GEO refuses); "A container without them builds the classes without the pineal". Not on this disk -> owner action; the job would not fail.
- data/processed absent on main checkout -> the header's pre-start deletions (L75-83) do not apply on this disk.
- Next: compile StructuredOutput.
- 9.112 decision L232: switch text and construction (c) confirmed 7 Dec ("those are fine"; "i don't care"); so the switch branch's questions are answered; landing (with Amends: trailer, rebase 280 behind) owed.
## 16. Compiling (done reading). Items: go-ahead (done); land switch branch; 37k clears wiring; item-24 Fable pass (not started); 9.151 builds on v2.1.1 branch; v2.1.1 landing; 37b landing (+9.166); 37a branch; 9.97 branch re-sign; 9.155 (15) branch + per-type pin blocked; pitavastatin (owner open); 1.4 dry-run (unanswered); 1.5 BRENDA (unanswered); 9.80(a) (encoder, unclear); registration/routines; GSE100472 copy; 9.39; sheet "Rebuild" lines 9.81/9.154/9.156; CPIC policy; 9.151 rulings (done).
## 17. Restarted pass (8 Dec 2026, second pass): read predecessor log sections 1-16 above.
- HEAD now b2e857f7 (3 commits ahead of origin/main 1c2a6aee: f0ad2325 CLAUDE.md rules, a6720a51 regen, b2e857f7 study sheet Nax line). Predecessor logged HEAD 7aa58713.
- Next: check diff origin/main..HEAD for changes that move line numbers; re-verify key quotes with exact line numbers; then StructuredOutput.
- Diff origin/main..HEAD: only CLAUDE.md, 9.97 row/status (Crossref licence; "the sweep of rows curated before the analogy rule, which does not hold the v5 rebuild"), sheet record addition, regen pages, study-sheet Nax figure. Nothing changes the rebuild items.
- git ls-remote origin main = 1c2a6aee (unchanged). Held branches re-checked: none ancestor of HEAD (a2e0952 9 unmerged; item37b-ready 7; humangem-v211-ready 8; hpa-scaling-9155 2; abd4b217 13; ad1bb362 5 (tip now d15faa79); coupling-cap-980 2).
- Re-verified: rebuild_v5_job.sh L97-103 header (go-ahead, held branches, registration, routines, commit code). Blockers draft L26-36 (item1 answered; item2 held branches), L45-51 (1.4, 1.5 unanswered), L87 section 3 "not gating".
- 9.112 L232 status: "open: switching the registered `membrane_potential_build` to `pores_and_clamped_pools` (an `Amends:` trailer), then the rebuild".
- 9.151 L261 status: "owed before the rebuild, by a session, on the held branch `humangem-v211-ready`: ..." (six items) and "open: the Golgi pair ... nine proposed rows".
- 9.97 L217 status: "the v5 rebuild does not wait for them"; "Owed from these rulings, none of it before the rebuild"; "Owed besides: the three edges on the branch".
- prereg L3384-3387 (37k): "before the rebuild's fine stage builds ... a Fable pass under item 24 ... the rebuild waits for the pass".
- exploration_queue L3-4, L74-76, L1453, L1471 "**Not started.**"; data_sources.md L94 CPIC policy "Unread and the owner's to open".
- Dry run (1.4): item37_rulings_draft L781 + prereg L3565-3566 put "the rebuild of the dry run and the measured sensitivity rank" after item 37 pushed; no recorded answer to 1.4 found.
- Next: re-verify status cells 9.92, 9.80, 9.39, 9.155, 9.166, 9.135, 9.154, 9.81, 9.156, 9.107, 9.133.
- Re-verified status cells: 9.92 L212, 9.80 L200 ("stays open until (a) is built in the rebuild"), 9.39 L159, 9.155 L265, 9.166 L276, 9.107 L227, 9.133 L254 (struck), 9.81 L201, 9.132 L253, 9.135 L256, 9.152 L262, 9.154 L264, 9.156 L266.
- decision_status.json lines: 9.80 L414, 9.112 L564, 9.151 L714 (Golgi pair etc "waiting on the owner, not holding the rebuild"), 9.155 L738, 9.107 L540, 9.39 L204.
- study_sheet.md L13-15 Rebuild lines (9.81, 9.154, 9.156); L20 GSE100472; L323.
- owner_question_sheet L3735: "No. 25 follows No. 72; No. 30 is read with No. 71" (unanswered conditions). No. 71 (L1207) C6b: PXMP2 40 reversible peroxisomal transports "the 9.112 switch will meet"; blockers draft L64-67: build stops with error on a reversible pore -> uncertain.
- 0025a912 msg: "The rebuild now waits only on the builds and checks the status names."
- 9.155 branch b1073f94: per-type pin to 26.0 not built, hpa_type_reads refuses 26.0 type; scaling and per-cluster pin built on branch; touches rebuild_data_layer.sh, fetch_raw_sources.sh.
- 9.80 branch coupling-cap-980: encoder + run_main_model + comment in build_physiology_graph.py only.
- Next: check CLAUDE.md line numbers (robots bullet, Jobs), registered_rules L79-80, job_harness lines, GSE100472 on disk; then compile.
- 37k clears wiring: main's rebuild_data_layer.sh L215-219 passes --clearing-enzymes to the v4 _enzymes graph only; a4414199 (branch a2e0952) adds it for v5. Not on main.
- BRENDA human subset is committed (data/brenda/..., git ls-files) -> not an owner action; question 1.5 still unanswered.
- 5fb9f9cd msg: 37b questions (HPA column TPM "17 option a", 14 (b) "D21 option a") answered 7 Dec and recorded on main; so 37b branch's questions are answered; landing owed.
- humangem-v211-ready: no MAR07634/MAR09886/MAR09873 rows, no 352029 exclusion, TMCO1 only in a comment, no methylcobalamin restore; MAR11311 row + table test done (68ef14da 16:41, before status 19:48 which still lists "a test that applies MAR11311's emptied rule").
- Scan of all open rows' status cells for gating phrasings: hits 9.31, 9.39, 9.80, 9.81, 9.97, 9.107, 9.113, 9.117, 9.121, 9.135, 9.151, 9.153, 9.154 (+ body 9.47, 9.164). No new pre-start items beyond the list in section 16.
- fetch_raw_sources.sh L178-187 GSE100472 not fetched; data/raw/geo on main checkout holds only GSE217837.
- Next: StructuredOutput.
## 18. Compiled and returned (second pass, 8 Dec 2026). Items as in section 16 plus: 9.155 per-type pin blocked by hpa_type_reads; 9.151 sheet conditions Nos. 25/72 and 30/71; PXMP2 reversible pores vs 9.112 (c) refusal (uncertain).
