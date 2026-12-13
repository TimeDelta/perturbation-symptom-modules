# v5 blockers progress log (8 Dec 2026)

Read-only task: what must happen before scripts/rebuild_v5_job.sh starts.

## 1. scripts/rebuild_v5_job.sh header (record-answers-1208 worktree)
Read lines 1-200. Header lines ~101-104: "The owner's go-ahead of 6 December 2026 ("1 go ahead") lets a session register it with scripts/resume_jobs.sh and start it once the held branches of docs/drafts/v5_blockers_for_the_owner_2026-12-06.md (section 1, item 2) have landed". Also "It is not registered yet." and the rm -f list for a disk holding an earlier build (lines ~77-90). Also: Commit the code it runs before starting it.
Next: read 7 Dec question sheet.

## 2. questions1207/owner_question_sheet_2026-12-07.md (713 lines, read in full)
Part A (Q1 rebuild vs dry run; Q2 deadline replacing "before the draw"), Part B (Q3-7 wording of 6 Dec answers), Part C "Before any held branch lands" Q8-16, Part D "Before the rebuild starts" Q17-38 (each "changes the v5 graph"), Part E Q39-58 (no graph change), Part F engineering to-dos (land-1207 rewrite, port fixes, merge main into 37b, 9.155 three unbuilt changes, HPA single-cell-type pin, 9.155 wording, MAR20093 re-anchor, 37b paragraph).
Q15 landing order: E(v2.1.1), A(switch), B, C, 9.155 three changes, 37a gate, D5 fix if 14a, before build, D(37b), job. (sheet line 246-256)
Next: read the _with_status version header.

## 3. owner_question_sheet_2026-12-07_with_status.md (status header lines 1-8)
"Answered and recorded: questions 3, 4 and 5 (... on main at ebd7f8a2). Answered, recording held: question 2 ('before the confirmatory test') ... Set aside by you for later: question 1 and Part E (39 to 58). Open: question 6 and 7 (Part B), 8 to 16 (Part C ...), 17 to 38 (Part D ...). Part F item 4 (9.155's unbuilt changes) is being built now (workflow wlllcwh39)." Body identical to the sheet.
Next: owner_answers_1208.md.

## 4. questions1207/owner_answers_1208.md (94 lines)
Second+third batch of 8 Dec answers (numbered D1-D6 of the session's list, not the sheet). Q14: (a) + gene-OR brain_expressed rule (line 10-18). D1 = 9.76 lowered prior (Q19): run with (b) for first 37b build, tier after count+Fable, "does not gate the rebuild" (line 20-30). D3 = Q29 one merged node per shared step, Fable curation in P2 (line 32-39); Golgi pair open under P6. D4 = Q32 option b GPX1/2/4; third batch "hold out" MAR01389 (line 41-46, 70-72). D5 = Q33(ii) all 155 adjudicated by Fable (line 48-52). D6 = Q34 pitavastatin keep, then "leave to fable" (BBB pass P9) (54-66, 73-76). D2 = Q26 option a, description only (77-78). "Still open": 27 (P1), GNB5->ADCY5 (P4), 9.107(c) (P7), Golgi pair (P6), 9.76 tier, pitavastatin (34); Part B Q6 (i-iii, guard), Q7 (line 80-85). Waiver for P5, P9, P7 on Opus 5.5 (line 87-94). Header: "Nothing here is on main; landing waits until workflow wcnn07lba ..."
Next: batch3_drafts_1208.md.

## 5. questions1207/batch3_drafts_1208.md (92 lines)
Drafts for: new row 9.167 (Q14, D5 code branch d5-brain-flag-1208 commits ae92ac28, 71f4fe69, e2c68efd); 9.76 status deferred; 9.97 B13 ruled description-only; 9.151 dated addition (calcium-store merge curation owed Fable; nine GPX rows, MAR01389 held out, six rows Fable curation; 155 removed adjudicated by Fable); 9.92 pitavastatin "leave to fable"; 9.81 status. Notes 9.166 = continuous feature stays GTEx (Q20). "Applied after records-partD-1207 lands".
Next: draft_partC_answers_1207.md.

## 6. questions1207/draft_partC_answers_1207.md (61 lines)
Owner's message line 3-4: "c8 yes / c9 yes / c10 i don't care / c11 a. 2 populations / c12 option c / c13 after / c14 option a / c15 option a / c16 those are fine". Drafts: CLAUDE.md rule (Q8, Q9), 9.112 addition (Q10, Q16), 9.151 addition (Q12 c: "MAR11311 is read before it is ruled, and the rebuild waits for it"; Q13 after), 37a(v) note (Q11), new row for Q14 (then numbered 9.166), Q15 recorded with Q6 (Q6 iv still open then).
## 7. questions1207/sheet_answers_1208_drafts.md (58 lines)
8 Dec answers to the 8 Dec sheet (owner_questions_1208.md): "1 group 1 and the changed reactions only / 2 have Fable answer the cyclase questions / 3 accept suggestions / 4 confirm / 5-36 ask Fable", "Back to me first". MAR11311 takes no genes (option i); rebuild does not stop on MAR11311. 9.151 status draft: "owed before the rebuild: Fable's answers to the transmitter and calcium record's questions on group 1, the changed reactions, the label, beta-alanine and the calcium-store steps (sheet Nos. 10 to 36), then the owner's rulings". [ask] Nos 10-12 and 24-27 still hold the rebuild. Build: MAR11311 correction row into configs/human_gem_corrections.csv on humangem-v211-ready.
Next: partD_drafts.

## 8. questions1207/partD_drafts/final_wording.md (627 lines; Part D records committed on branch records-partD-1207)
Table of 18 answers (lines 11-30). Key before-rebuild items:
- Q17 TPM (answer "17 option a accepted"), E1 into 37b amendment; CHRNA9 out, ruling B stands.
- Q18 option a (gate stays; regulon dropped) and keep regulon for factor kept on other grounds; open lowered prior (9.76) -> later deferred (owner_answers_1208 D1).
- Q20 option a -> new row 9.166 (continuous feature stays GTEx; infeasibility justification).
- Q21 option a -> item 14(b) amended to follow 37b.
- Q22 option a, i yes, ii yes; "the first interpretation": Fable pass under exploration item 24 sources clearing enzymes BEFORE the fine stage builds the v5 drug graph; "the rebuild waits til then" (A1 line 179-204).
- Q23 a; Q24 as recommended (three changed; GNB5->ADCY5 not ruled, Fable read first); Q25 only if sourced, Fable curation pass (C2 line 328). Status: "Owed besides: the three edges on the branch and two Fable passes (GNB5 into ADCY5; the four cyclases)".
- Q28 option d: Fable reads Noland 2022 + second source for Nax; built directly (P1).
- Q30 option c with flag (methylcobalamin restore MAM03322+MAR03138); Q31 confirm ceramide rows; Q33 option a: "A Fable pass reads each ... before the v5 rebuild ... the rebuild waits for the pass and for the owner's rulings" (P2 line 360). Status P3: "owed before the rebuild: a Fable pass on the transmitter and calcium changes, MAR11311 among them, then the owner's rulings".
- Q36 option b -> amendment item 41 ("built before the perturbation set is fixed for the scored runs").
- Left out: 9.76 lowered prior, 9.107, Q26,27,29,32,33(ii), GNB5, Q34/35, all of Part C.
Next: verify these are on main (grep open_decisions / preregistration), then _blockers.md, _owed.md, final.json/md, 8 Dec sheet.

## 9. git log of main (record-answers-1208)
Part D recorded 5fb9f9cd (12-08 01:46) "items 37b, 14 (b), 37a, 37k and new item 41; rows 9.76, 9.155, 9.97, 9.151, 9.92, 9.133 and new 9.166". Part C recorded b4167733 (12-08 01:58) "rows 9.112 and 9.151, item 37a (v)". CLAUDE.md rule from Q8/9: 9f38386f. 9.107 (a) ruled e0ecef61; c8d8fde3 "i) yes" recorded as ruling on 9.107(b). 8 Dec sheet Nos 1-4: e3eec057; Nos 2,5-36,58-65,78: 0025a912; Nax reversal 3735c701. Highest row on main 9.166; no 9.167 (Q14 row) on main.
Next: _blockers.md.

## 10. questions1207/_blockers.md (copy of docs/drafts/v5_blockers_for_the_owner_2026-12-06.md, 112 lines)
Section 1 item 1: "Answered 6 December 2026: '1 go ahead' ... The job is registered and started once the held branches of item 2 have landed." Item 2 held branches: 9.112 switch with 37k's clearance edge (worktree-agent-a2e095203a58a21f3), 9.97's cyclase edges, 37a's pore splits, 37b (item37b-ready), Human-GEM v2.1.1 (humangem-v211-ready), 9.155's per-type file and point (15), pitavastatin correction under rule 14(a). Item 3 9.151(3) route/labelled/GitHub pages; item 4 dry run of 37 / [P 2] before; item 5 BRENDA only on v2.1.1? Section 2: 9.112 full (answered), 9.112(c) as coded, 37o as coded (vesicle pH gap), v5 carrier table [P 14], study sheet (answered). Section 3: not gating.
Next: _owed.md.

## 11. questions1207/_owed.md (1200 lines; "Owed Fable rechecks: owner texts and questions (28 November 2026)")
Grep for rebuild/v5: only line 550 ("the latest build the repository records is the rebuild of 12 November 2026 of graph_full_neuronal_split_binders_drugs_v5"). Its "What stays owed" (line 1120+) lists papers the owner may supply (Steiner 2006, Nielsen 1996 Table I, etc.), grade rechecks; none stated as gating the rebuild.
Next: record_answers_1208/final.json and final.md.

## 12. record_answers_1208/final.json (keys edits, decision_status, owner_readings, owed, filing_fixes, resolutions)
owed list (17 entries). Before-rebuild items: FROM THE OWNER: No. 78 reading confirmation (Nos 24-27 rest on it), "adopt" on MAR08441 (and MAR06793?). BUILD on humangem-v211-ready (68ef14da): MAM03322+MAR03138 restored (new correction kind). RESEARCH on Fable then BUILD: MAR07634 exchange row (No. 14), MAR09886/MAR09873 one-way rows (Nos 15,16). BUILD once No. 78 confirmed: merged calcium-store nodes (Nos 24-27). BUILD same branch: Reactome 352029 omission switch (conditional), test fixture MAR00334, MAR11311 tests, five (gene, MAR07629) pairs, notes, stale comments, diagrams. "WHAT THE REBUILD WAITS ON NOW, row 9.151: the owner's two answers (No. 78 reading; 'adopt' on MAR08441); the builds above on humangem-v211-ready, two corrections rows drafted on Fable first, then the branch landing on main with the full suite passing; then the checks on the rebuild's graph. Outside this row: item37b-ready and registering scripts/rebuild_v5_job.sh. Row 9.97 does not hold the rebuild."
9.97 branch (worktree-agent-ad1bb3625b6b60fc4, d15faa79) builds: "none of it holding the v5 rebuild". Not before rebuild: beta-alanine onto NEVER_CURRENCY_NAMES; various Fable reads; licences.
Next: final.md.

## 13. record_answers_1208/final.md (115 lines)
Same as final.json, in prose. Section 6 "Owed" line 88: "FROM THE OWNER, before the rebuild (row 9.151): confirmation of the reading at sheet No. 78 (Nos. 24 to 27 rest on it); 'adopt' on MAR08441 (and whether MAR06793 is wanted)." Line 104: "WHAT THE REBUILD WAITS ON NOW, row 9.151: ...; the builds above on humangem-v211-ready, two corrections rows drafted on Fable first, then the branch landing on main with the full suite passing; then the checks on the rebuild's graph. Outside this row: item37b-ready and registering scripts/rebuild_v5_job.sh. Row 9.97 does not hold the rebuild."
Next: 8 Dec sheet on main (section 2 and Added 8 December sections); then check what main row 9.151 says now about No. 78 and MAR08441.

## 14. docs/records/2026-12/owner_question_sheet_2026-12-08.md on main (3753 lines)
Headings read. Section 2 "Placed with the v5 rebuild" Nos 1-65 (2.1 Nos 1-2 what rebuild waits for; 2.2 MAR11311 Nos 3-9; 2.3 step (3) Nos 10-36; 2.4 Nos 37-57 only if No 1 = all 155; 2.5 Nos 58-65 only if No 2 = waits). Section 6.26 "What the rebuild waits for" (line 3682). "Added 8 December 2026" sections start line 3689 (five).
Read lines 1-82 (header, No. 1, No. 2).
Next: read 6.13, 6.14, 6.26 and the Added sections (3577-3753), and No 78 (1323).

## 15. 8 Dec sheet: 6.13, 6.26 and the five "Added 8 December 2026" sections (lines 3577-3600, 3682-3753)
Added (line 3689): "1 group 1 and the changed reactions only", "2 have Fable answer...", "3 accept suggestions" (= Q-A option (i)), "4 confirm", "5-36 ask Fable"; "Yes, as you read it" (rebuild still waits for rulings on Nos 10-12 and 24-27, not on 5-9). Added end of day (line 3716): 41 recommendations accepted except No. 61 -> option (a); "B1 yes" (No. 78 merged node reading confirmed), "B2 both" (MAR08441 and MAR06793 adopted), "B3 general", "B4 licence", "B5 ok". "Two conditions still point at numbers ... not answered: No. 25 follows No. 72; No. 30 is read with No. 71." Nos 37-57 and 66-210 not answered (except 69, 78). Crossref (line 3741) recorded.
So final.json's two owner items before rebuild (No. 78, MAR08441) ARE answered and (check) recorded.
Next: extract row 9.151 and status cell on main.

## 16. docs/open_decisions.md:261 row 9.151 on main (17,903 chars)
Status cell: "owed before the rebuild, by a session, on the held branch `humangem-v211-ready`: methylcobalamin's restoration; the corrections rows for MAR07634 (the exchange) and for MAR09886 and MAR09873 (inward only), drafted on Fable; the merged SERCA, SPCA and release nodes and the TMCO1 leak node, with Human-GEM's Ca2+[r] sent to the 9.75 store pool; a way to leave Reactome reaction 352029 out of the import, used if the importer brings it in as a reaction; the test fixture that uses MAR00334; a test that applies MAR11311's emptied rule; owed on the rebuild's graph: step (3)'s count, the chloride arithmetic of 9.4 and the checks of Nos. 6 and 17; owed, not before the rebuild: beta-alanine..., open: the Golgi pair (Nos 72-77), GitHub pages, how removed reactions counted, group 2 and 3 removals, nine proposed rows". Addition: "So the rebuild no longer waits for the owner's rulings on sheet Nos. 10 to 36; it waits for the builds and checks in the status cell." No. 78 confirmed and MAR08441/MAR06793 adopted recorded in row.
Next: rows 9.97, 9.76, 9.92, 9.107, 9.133, 9.112, 9.166, 9.155 status cells on main.

## 17. Status cells on main (docs/open_decisions.md)
- 9.76 (line 196): "open: whether such a factor keeps the lowered prior" -> D1 "defer accepted" NOT on main.
- 9.92 (line 212): "pitavastatin's wiring as a perturbation is not built ... the owner's: ... whether pitavastatin enters at all, and on what ground (put to the owner 7 December 2026)" -> D6 "leave to fable" NOT on main.
- 9.97 (line 217): "the v5 rebuild does not wait for them ... Owed from these rulings, none of it before the rebuild." "whether the sweep is still rerun is open". "Owed besides: the three edges on the branch."
- 9.107 (line 227): (a),(b) ruled 7 Dec; (c) "queued for a Fable pass before it is ruled"; "under (b) the v5 rebuild puts the clears edges into the registered graph once item 24's Fable pass has expanded the table".
- 9.111 (line 231): "the pin is owed at the lockbox draw (decision 1.1)".
- 9.112 (line 232): "open: switching the registered membrane_potential_build to pores_and_clamped_pools (an Amends: trailer), then the rebuild".
- 9.133 (line 254): "the enzyme table's application (since 7 December 2026, to the v5 graph once item 24's Fable pass has expanded the table ...) ... owed".
- 9.155 (line 265): (15) scaling and per-cluster pin "not built"; per-type pin to 26.0 "not built"; "not built: the five pituitary lineages, whose HPA table no script pins".
- 9.165 (line 275): cross-validation design open.
- 9.166 (line 276): "built on item37b-ready ...; on main once that branch lands"; owner's: wording, older-symbol gene nodes.
Next: preregistration items 37k, 41, 37b, 14(b), 37a on main; records on main for P1/P4/P5/P7/P9.

## 18. docs/preregistration.md 37k note on main (lines 3375-3400)
Line 3384-3387: "before the rebuild's fine stage builds graph_full_neuronal_split_binders_drugs_v5, a Fable pass under item 24 sources which enzymes clear each study medication ... the rebuild waits for the pass (the owner: 'the rebuild waits til then')". Also "that answer is also their ruling on decision 9.107 (b)" (on main now). 9.107 (a) "not yet built: experiments/run_main_model.py reads them only under --combined-perturbations, whose default is None".
docs/records/2026-12 on main: no record for P5 (clearing enzymes), P7 (9.107 c), P9 (pitavastatin BBB); Nax, Golgi, GPX, item21, cyclase records present.
Next: locate P5/P7/P9 in scratch (fable_queue_1208?).

## 19. fable_queue_1208/README.md, after_run/queue_result_overview.md, P5/P7/P9 progress logs (outside the named sources, read to judge done/not done)
README: P1-P5 "gate the v5 rebuild or feed the graph it builds"; P6 "does not hold the landing; best before the rebuild"; P7, P8, P9 "Does not gate the rebuild". P8 runs after first 37b build.
P5 (clearing-enzyme coverage, item 24/37k): progress log (mtime 12-08 13:29) ends STOPPED on Opus 4.8 fallback; sections 9, 11, 0, 12 unwritten; batch F (eight medications) owed; proposed_clears_rows.csv 420 rows/336 edges. Not on main. -> gating pass NOT done.
P9 (pitavastatin BBB): unfinished (steps 2-4 owed); no record on main.
P7 (9.107 c): stopped, no research done.
Next: grep preregistration for items 41, 37b TPM, 14(b), 37a Nax/K_ATP; CLAUDE.md rule; 9.112 addition; Q15 [P 2]; Q6 iv/guard.

## 20. main greps (preregistration, CLAUDE.md)
- Q8/Q9: CLAUDE.md:369 "A text a landing makes untrue is corrected in the commit that lands it (the owner, 7–8 December 2026)". Recorded.
- Q11: preregistration.md:2876 "added 7 December 2026: the two K_ATP populations stand ... 'a. 2 populations'". Recorded.
- Q10/Q16: open_decisions.md:232 (9.112) "Construction (c) as coded, confirmed 7 December 2026 (the owner: 'those are fine' ...)". Recorded.
- Q17: preregistration.md:3009-3011 "Amended 7 December 2026: the HPA side of the threshold is the regional file's TPM column ... '17 option a accepted'". Recorded.
- Q21: preregistration.md:1572 "D21 option a". Recorded.
- Q36: preregistration.md:4075 item 41. Recorded; "Not built".
- Q28: preregistration.md:2961 "Amended 8 December 2026, later: Nax takes the sodium-only conductance unit, option (b)" ... "Not built." (line 2978).
- Q14/Q15/"isolate 37b": no hit on main.
Local branches: d5-brain-flag-1208, d5-reaction-expression-1207, hpa-scaling-9155, humangem-v211-adjudicated, humangem-v211-ready, item37b-ready, job-37b-counts-1207, land-1207, nax-reversal-1208, records-partD-1207, v5-pore-flux-9112c, worktree-agent-ad1bb3625b6b60fc4.
Next: which of these branches are not on main (ancestor checks).

## 21. Held branches vs main (git rev-list / merge-base)
NOT on main: land-1207 (switch, 98e0d264, 2 ahead); worktree-agent-abd4b2171043eaba3 (37a structural build + Nax option (b), tip 2605bdda 12-08 20:28, 13 ahead); worktree-agent-ad1bb3625b6b60fc4 (9.97 cyclase, d15faa79); item37b-ready (9aa2b720); humangem-v211-ready (68ef14da, tip "Empty MAR11311's gene rule"; none of the 8 Dec owed builds yet); job-37b-counts-1207 (Q15 job edit: 8289d8fb "Take item 37b's counts in the v5 job after stage 1, before stage 3 deletes the graphs"); d5-brain-flag-1208 (Q14 fix + gene-OR flag, e2c68efd); hpa-scaling-9155 (9.155 (15), b1073f94). records-partD-1207 content is on main under other hashes (5fb9f9cd). nax-reversal-1208 merged.
Next: hpa-scaling-9155 commit body (what 9.155 (15) leaves unbuilt).

## 22. hpa-scaling-9155 commit bodies; docs/drafts/v5_blockers_for_the_owner_2026-12-06.md on main
9.155 (15): scaling + per-cluster pin built on hpa-scaling-9155 (not landed); "the per-type pin stays b24e46d4" - move to 26.0 NOT built (hpa_type_reads refuses 26.0's purkinje type). Owed: decision row, pages, study-sheet stamps.
Blockers draft on main identical to scratch _blockers.md; line 26-28 "Answered 6 December 2026: '1 go ahead' ... registered and started once the held branches of item 2 have landed".
Part B Q6 (i-iv, guard), Q7, "isolate 37b", "only on 2.1.1", "dry run waits" - no hit on main prereg/open_decisions.
Next: grep main for 9.112 "don't care", GPX/hold out, D5 function, 9.76 defer, D2 B13.

## 23. Final greps on main
- 9.112 (open_decisions.md:232) holds Q10 "i don't care" and Q16 "those are fine"; status "open: switching the registered membrane_potential_build to pores_and_clamped_pools (an Amends: trailer), then the rebuild". land-1207's configs/registered_rules.json line 80-81 has value pores_and_clamped_pools.
- Not on main: GPX rule / "hold out" (Q32), D5 function row (Q14, draft 9.167), "defer accepted" (Q19), "description only" (Q26), "leave to fable"/pitavastatin keep (Q34).
- Job header: scripts/rebuild_v5_job.sh:98 "It is not registered yet. The owner's go-ahead ... lets a session register it"; :78 delete earlier-build outputs; :105 check-in routines, commit the code.
## Summary of findings (writing StructuredOutput next)
Part C: 8,9,10,11,13,16 answered+recorded, not holding. 12 answered+recorded, built on v2.1.1 branch (68ef14da), not landed. 14 answered, built on d5-brain-flag-1208, row NOT on main, holds. 15 answered, built on job-37b-counts-1207, NOT recorded on main, holds.
Part D: 17,18,20,21,36 answered+recorded. 19 deferred (not on main), not holding. 22 recorded, holds via P5 (unfinished) + clears-edge build. 23,24,25 recorded in 9.97; 9.97 rebuild does not wait for 8 Dec rulings, but 3 re-signed edges still to build on branch (holds unclear). 26 answered (a) not on main, not holding. 27 unanswered, not holding (8 Dec sheet sec 3). 28 recorded (b), built on 37a branch, not landed. 29,30,31,33 recorded in 9.151; owed builds on humangem-v211-ready. 32 answered (b)+hold out, not on main, listed open not before rebuild. 34 left to Fable (P9 unfinished), not on main, unclear. 35 follows 34. 37,38 unanswered, conditional on 34.
Also open: Part B Q6 (i-iv, guard), Q7; Part A Q1 set aside.

