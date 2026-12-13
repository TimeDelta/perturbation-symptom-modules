# Progress log: verify_967_reading (check of draft row 9.167 v3)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and research
> passes to the remote main also").
>
> The working log of the Opus 5.5 pass (not Fable) that wrote
> `docs/records/2026-12/non_sum_aggregators_2026-12-09.check_draft_row_reading.md`; the filing note of that file says
> whether the pass finished, what checked it, and where each scratch name it uses is filed. Paths in it to the session's
> scratch directory name its working copy, which is not kept.

Started 9 December 2026. Repository read only: worktree record-answers-1208 at 8b0bd2ed (= origin/main), HEAD confirmed.
Check of a record, not research: no literature or web page read.

## Step 1. Read the drafts
- draft_row_9_167_v3.txt: 4 lines; line 1 the row (6333 bytes total file), line 3-4 the pointer for 9.81.
- draft_row_9_168.txt: 1 line, the row.
Next: read the test file, rows 9.160-9.166, and the repository sentences the row quotes (37f, 9.81 notes, 37h, 9.118, study sheet).

## Step 2. Test file and rows 9.160-9.166 read
- tests/test_decision_log_integrity.py: markers counted after code spans -> "x" and " ** " -> " "; cells split on unescaped |, after strip + strip("|"); ceiling 19,000 chars per line. ROW regex ^\|\s*(~~)?(\d+\.\d+[a-z]?)(~~)?\s*\|.
- Rows 9.160-9.166 (lines 270-276 of docs/open_decisions.md): headline bold, ends "(the owner, <date>)." or "(the owner, <date>: "quote")."; owner quoted verbatim in double quotes with the question asked given as "Asked whether ..., the owner answered ..."; status cell begins "ruled <date>" / "decided" / "open:" / "closed"; "open:" lists for the owner. Lengths 983-13,357.
Next: read the repository sentences the row quotes or relies on.

## Step 3. Repository sentences read
- Row 9.81 (line 201, 18,650 chars): note (2) f(x) = e x / (1 + (1 - e) x), ceiling K/S0, e = K/(K+S0); note (3) "Saturation belongs to the edge, not the node", "one extraction away", "S0 for brain tissue is not held", "unannotated edges keep the relation's shared linear gain"; count 2 = "per candidate operator, the (perturbation, node) pairs at which it fires". Row 9.81 also says (6 Nov) "the per-edge list waits on a Fable pass the owner has not yet asked for".
- 37f (preregistration line 3125): (3) sourced upward headroom per node; (4) learned headroom per relation type where unsourced, "none where no ceiling exists".
- Study sheet line 345: "a steady-state gain is an elasticity times a flux share" (two factors; the draft's sentence names one).
- Finding so far: H = K/S0 = e/(1-e), so e = H/(1+H) is arithmetically right.
Next: item 40 (6), 37h, 9.118, measure_saturation_counts.py, consumption/currency words, CLAUDE.md at 8b0bd2ed, scratch analysis summary on the gain range.

## Step 4. Further repository reads
- item 40 (6) (prereg ~4053): "37f (1) to (6) stand: saturation, the floor, the headroom and its fallback, ...". So 37f (4)'s fallback is restated as standing in registered text.
- 37h (prereg 3206): class median in log space + per-pair offset shrunk + soft clamp; "37h's pattern without its learned per-pair offset" is accurate.
- `[P 13]` (prereg 3121, 3135): "the headroom of each node". 37f registers no per-edge constant.
- Scratch design.md 5.1 (the session's own analysis): "It becomes an amendment (registered text changes) only if an edge's constant is sourced per edge". The accepted plan does source K per pair and S0 per node -> the row's "read without changing a registered sentence" needs qualifying.
- experiments/measure_saturation_counts.py: count 2 counts the floor and the per-node headroom ceiling on (perturbation, node) pairs; a soft edge map has no firing threshold defined there.
- 9.118 quote "slow adaptive state per receptor node driven by its integrated occupancy" found in docs/open_decisions.md.
- CLAUDE.md at 8b0bd2ed: new Modelling bullet "The owner's suggestions are read as specifying, not learning".
Next: write and run verify_967_tests.py (markers, cells, length, ROW regex, word check, verbatim owner quotes, quoted repository fragments, 9.81 anchor).

## Step 5. verify_967_tests.py run (output verify_967_tests_output.txt)
- 9.167 v3: 6,079 chars, 18 markers (paired), 3 cells: passes. 9.168: 4,084 chars, 12 markers, 3 cells: passes.
- 9.81 anchor "moves the withdrawal ... inside the loop. |" occurs once in the log, at the row's end; 9.81 with pointer 18,769 chars (231 under the ceiling), 68 markers, 3 cells: passes.
- The word the owner asked not to be used: absent from both rows and the pointer.
- Every owner quotation matches messages 1-5, 8-10 verbatim; every repository quotation found (9.81, prereg 37f, study sheet, 9.118).
- Highest id on this checkout 9.166 (other branches not read: read-only brief, no fetch).
- "factor edge" is not defined in 9.167 or anywhere in the log; O4/O6 (9.168) are scratch labels, not in the log.

## Step 6. Findings recorded (for the report)
- v2 -> v3 diff: v2's "where none is sourced it is learned for a group of edges" was removed; 9.168 (14:08) still carries it ("an unsourced one is learned once for a group of edges"; status "group-learned values are allowed") -> cross-row inconsistency.
- 9.168's "Read as each factor edge's elasticity, the existing gain per relation and channel needs no second parameter there" is the session's option B, which message 9 answered.
- 9.167's factor-edge sentence is not in the plan as relayed; uses an undefined term; quote names two factors.
- (2)'s "it narrows 37f (4)" vs Related's "read without changing a registered sentence"; scratch design.md 5.1 said per-edge sourced constants make it an amendment.
- "For a pool, no saturating map sits on the flux edges into it" and "The floor at -1 still applies" stated as fact; scratch design.md 5.3 calls the first the session's reading.
- Status cell: omits the owed passes (the session's message said the plan goes into the open item), omits the S0 group value, has "(the owner)" and sentence form unlike 9.160-9.166.
Next: write proposed edits as exact old/new pairs, apply them to scratch copies, re-run the three checks.

## Step 7. Proposed edits applied to scratch copies (verify_967_edits.py; output verify_967_edits_output.txt)
- 15 edits to 9.167 (E1a-E15, no E3/E11 tags: E3 is in 9.168, E11 folded into E10), 7 to 9.168 (F1a-F6), one to the 9.81 pointer.
- Every old fragment occurs exactly once. Applied 9.167: 18 markers, 3 cells, under ceiling; applied 9.168: 12 markers, 3 cells.
- 9.81 with the longer pointer stays under 19,000 (see output). The word appears in row 9.81 already ("Drug `targets`"), not in the pointer; committed text keeps it.
- Applied copies: verify_967_applied_9_167.txt, verify_967_applied_9_168.txt, verify_967_applied_9_81_pointer.txt.
Next: write the report verify_967_reading.md.

## Step 8. Report written: verify_967_reading.md (head + generated edits section from verify_967_edits.json, ranked).
- Added F7 (plain word for "bends" in 9.168) and re-ran: 24 old fragments each found once; applied 9.167 7,291 chars, 9.168 4,726, 9.81 with longer pointer 18,869; all pass.
Done; handing back.
