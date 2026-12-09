# Progress log: verify_967_quotes.md (check of draft row 9.167 v3)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> The working log of the Opus 5.5 pass (not Fable) that wrote
> `docs/records/2026-12/non_sum_aggregators_2026-12-09.check_draft_row_quotes.md`; the filing note of that file says
> whether the pass finished, what checked it, and where each scratch name it uses is filed. Paths in it to the session's
> scratch directory name its working copy, which is not kept.

Worktree: /home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208 at 8b0bd2ed (read only).
Record under check: draft_row_9_167_v3.txt line 1 (6333 bytes file, 4 lines; line 1 is the row).
Started 9 December 2026.

## Step 1: read the draft row and companion 9.168
- Read both drafts. Next: extract every double-quoted phrase from row 9.167 v3 and write verify_967_quotes.py.

## Step 2: quoted phrases extracted (17)
- 9 attributed to the owner (messages 1-10), 8 others. Next: read the repository sources.

## Step 3: 9.81 row (docs/open_decisions.md line 201, 18,650 chars; ceiling 19,000 in tests/test_decision_log_integrity.py:28)
- Option (a): "a saturating map inside the loop at the nodes whose mechanism saturates" -> quote 4 verbatim.
- Note (3) of 6 Nov: "**(3) Saturation belongs to the edge, not the node**, so option (a)'s "at the nodes whose mechanism saturates" would read "on the edges whose binding step saturates"" -> quotes 3, 4, 5 verbatim.
- Note (2): e = K / (K + S0); f(x) = e x / (1 + (1 - e) x); f'(0) = e -> holds.
- Note (3): linear list `encodes`, `regulates_transcription_of`, `member_of`, `product_of`, electrical `driving_force`; "Drug `targets` and `binds` already saturate through occupancy at the input (amendment item 29)"; "so it is one extraction away"; "S0 for brain tissue is not held."; "Coverage will be partial, so unannotated edges keep the relation's shared linear gain, and the mixed model is disclosed." -> all present.
- Count 2 (review of 4 Nov): "per candidate operator, the (perturbation, node) pairs at which it fires".

## Step 4: preregistration 37f (lines 3125-3164), 37h (3206-), item 40 (3989-4071)
- 37f (1) "saturation inside the fixed-point loop, soft\n(Michaelis-Menten or Hill), so that a chain of saturated steps keeps a nonzero gradient" -> quote 2 verbatim (line-wrapped).
- 37f (2) floor at -1 for every node; (3) sourced upward headroom per node by 37e [P 13]; (4) learned headroom per relation type as fallback, "none where no ceiling exists" (quote 16 verbatim, line-wrapped).
- 37h: class median in log space, per-pair offset shrunk toward class value, soft clamp; learned fallback (title). -> draft's "37h's pattern without its learned per-pair offset" holds.
- Item 40 (6): "37f (1) to (6) stand: saturation, the floor, the headroom and its fallback, the clamp removed, and the bottleneck and pH ceiling inside the loop." -> "restates 37f (1) to (6)" holds.

## Step 5: 9.118 (line 238) and study sheet
- 9.118: "a slow adaptive state per receptor node driven by its integrated occupancy" in the session's (Opus) points for passes -> quote 15 verbatim (not the owner's words; the draft does not say they are).
- docs/study_sheet.md:345 "a steady-state gain is an elasticity times a flux share." -> quote 14 verbatim.

## Step 6: experiments/measure_saturation_counts.py
- Count 2 counts (perturbation, node) pairs: floor at -1 per node, headroom per node (--ceiling table node_id,headroom). Nothing per edge. Draft's citation reads as if the script counted on edges -> correction.

## Step 7: BRENDA ("one extraction away")
- experiments/extract_brenda_kinetics.py exists since commit 9166c568 (20 Nov 2026), reads km_value from the release.
- Commit message 9166c568: "The release is not on this machine: decision 9.88 records that data/raw died with the earlier container" ... "the extraction waits on the owner's copy, or on the owner accepting the licence again."
- 9.88 row: BRENDA JSON "is not on this machine", download requires the owner accepting the licence.
- Only data/brenda/brenda_2026_1_human_regulation_subset.json.gz committed; tests/test_brenda_human_subset.py:47 asserts km_value not in subset.
- find / for the full release: none (only pytest fixtures).
- So the quote is verbatim but the claim is history: correction needed to "comes from the BRENDA release the project holds" and to "Owed: the Km extraction (engineering)".

## Step 8: verify_967_quotes.py written and run (output verify_967_quotes_output.txt)
- All 17 quotations hold: 8 owner quotes exact (messages 1, 2, 3, 4, 8, 9, 10/7), 9 repository quotes verbatim (with line wrapping normalised).
- Row integrity: 6,079 chars, 18 emphasis markers (paired), 3 cells, no "drug", no gendered pronoun.
- Highest id on local refs 9.166 (no fetch, read only): 9.167 and 9.168 free.
- "integrator" appears in no code or config; in docs only in docs/records/2026-10/steady_state_readout_alternatives.md (1.1: "a self-edge of weight 1 at the integrating node (the integrator)") and docs/records/2026-12/chronic_exposure_design_2026-12-05.md:251. The pool reading is in scratch design.md only -> "the repository's words fit three kinds" needs correcting.

## Step 9: the row against the session's messages 8 and 9
- Session settle-point analysis 8 Dec (settle_point_decided_1208/report.md:76-79): "no saturation at integrator nodes with gains allowed to reach one" -> "the analysis's summary joined to it" holds; S15 two-node device holds (report.md:341); report.md:349 leaves "Whether an integrator must cross the floor at -1" to a Fable pass.
- Plan matches message 9 point by point, except: (more) the "factor edge ... physiological weight" sentence with the study-sheet quote is not in the plan; (less) message 8's proposal described as B only, A omitted; the BRENDA status repeated from the stale note.
- Next: write corrections, apply them to a copy, and re-run integrity checks.

## Step 10: corrections C1-C9 applied to a copy (verify_967_corrected_row.txt)
- Each old fragment occurs once; corrected copy 6,9xx chars, markers paired, 3 cells, every quotation still found.
- 9.88 confirmed: "`data/raw` is gitignored, so both died with that container and this one holds neither"; open_decisions.md is class record (registry), so C1 dates the machine state (9 December 2026).
- Next: write the report verify_967_quotes.md and hand back.

## Step 11: report written (verify_967_quotes.md), all sections; line references rechecked
- Done. Corrections C1-C6 required, C7-C9 suggested. Handing back.
