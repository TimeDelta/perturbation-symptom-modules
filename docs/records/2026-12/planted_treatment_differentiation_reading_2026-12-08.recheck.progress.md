# Progress log: recheck of planted_treatment_differentiation_reading_2026-12-08.md (S3, verification round 1)

- Model stated by the system prompt: Fable 5.2 (claude-fable-5-2). Proceeding.
- Step 1 (8 Dec 2026): reading brief, round-1 outcome, check report, record, pre-fix copy. Next: diff record against pre-fix copy.
- Read: brief, round-1 outcome, check report (3 blocking, 6 minor), record in full (755 lines), fix_check.py/.txt,
  word-diff of the record against S3_fix_work/record_before_fix.md (the changed passages: header; 0 points 2, 4; 1.1
  points 3, 4; 1.3 bullets and license points; 3.1; 3.2 row and sentence; 4 choice 3; 5 points 5, 6; 6.2; 7; 8 q4, q6;
  9; new 10). Started own rerun of seeds 10 to 14 (unchanged script, commit 2961b5a5) into scratch S3_recheck_work/.
  First suspicion to test: "does not license" point 1 says the three first-choice statistics are "level or go the
  other way in every set of seeds"; fix_check.txt A2 shows ranked-first 52 vs 57 (seeds 0-9, varied, kappa 1) and
  78 vs 83 / 82 vs 84 (seeds 0-14, varied) with module-free ahead; and no paired p was computed for ranked-first.
  Next: own recomputation script (S3_recheck_work/recheck.py).
- Own recomputation done (scratch S3_recheck_work/recheck.py, recheck2.py, cmpjson.py; outputs recheck.txt), from the
  page JSON (seeds 0-4, commit f44c5045, 7 Dec 2026), seeds_5_to_9.json and seeds_10_to_14.json (commit 2961b5a5, 8 Dec
  2026). Synthetic worlds only. Shows:
  * fix_check.py rerun from the worktree root: output byte-identical to fix_check.txt.
  * seeds_10_to_14.json equals the check's chk_seeds_10_to_14.json and my own rerun (rk_seeds_10_to_14.json, unchanged
    script, 2961b5a5): 60,120 run numbers and 816 pooled numbers, largest difference 0.
  * All figures of the new B1 text match (matched 0-9: t 0.064/0.113; varied +0.54/+0.35, t 0.016/0.037, W 0.031/0.016,
    6/7 better 4/3 equal; 0-14 matched +0.46 t 0.004, +0.20 t 0.15; varied t 0.002/0.017; page alone 0.17/0.20).
  * All counts of the new B2 text match (42 not first; 18 fifth or worse, own relief max 0.00143; 24 at ranks 2-4 all
    positive; 9 last, sb ranks 1,1,2,2,4,4,5,5,5; sb first in 5 of 42, loses 7 of 118; net +41 = +45 - 4; 36.5%/21.5%).
    BUT of the 24 at ranks 2-4 the sign-blind derivation ranks 3 first, leaves 20, worsens 1 (net +3): "the other 24
    misses it does not mend" (section 0 pt 2, question 6) is loose. Minor.
  * FINDING: ranked-first with potency varied favours module-free: seeds 0-9 52 vs 57 (k1; paired t p 0.177, mf better in
    5 worlds, worse in 2), 55 vs 54 (k4); seeds 0-14 78 vs 83, 82 vs 84; seeds 10-14 k4 varied: first 27 vs 30, top 0.70
    vs 0.78 (t p 0.070), regret 0.053 vs 0.049, all module-free ahead. So "The three first-choice statistics are level
    or go the other way in every set of seeds" (1.3, does-not-license 1) is false on fix_check.txt's own lines; section
    0 pt 4 "(seeds 0 to 9: every p above 0.19)" for "the first-choice statistics" fails for ranked-first (0.177), a
    test fix_check.py never ran; 1.3's "None of these differences..." gives ranked-first at the matched dose only.
  * Wilcoxon 0.010 vs the check's 0.007 traced: 0.0107 is scipy's normal approximation (zeros dropped, used
    automatically when zeros are present); the exact test with zeros dropped gives 0.0081. Not zero handling as such.
  * Upper tail (0.011 grown seed 0 kappa 1; 0.0004 module-free; sb rows >= 0.992), section D/E/F figures, 2 of 170: match.
  * kappa 4 share closed is 0.175 of 0.8125; record writes 0.18, fix_check.txt prints 0.17. Trivial.
- Next: quotations of the page, the 5 December reading and row 9.162 on origin/main in the changed passages.
- Quotations in the changed passages checked: the page's left-out list (lines 34-43, eight items, = `left_out` in the
  JSON; none on one module per class), "3 sources on members of one module" (line 63), "reported beside the own rank"
  (lines 25, 49), "the constructs are the planted symptom sets, not sets the method finds" (line 43); the 5 December
  reading lines 545 ("as extreme as this design can show") and 568-569 (recommendation 3). All verbatim.
- Row 9.162 read from origin/main (5a6cd996): every owner quotation in the record is verbatim in the row; "will only
  validate the method not the model" also in row 9.131. The page, its JSON and the script do not differ between the
  worktree and origin/main. Wording rule: no occurrence in the record, fix_check.py or fix_check.txt.
- Wilcoxon trace confirmed: with the two zero differences removed before the call scipy 1.18.1 gives 0.0071 (the
  check); with them passed in it uses the normal approximation, 0.010 (the record). Section 10's guess is right.
- Verdict: fix (one blocking, three minor). Writing the report.
- Report written (planted_treatment_differentiation_reading_2026-12-08.recheck.md). DONE.

## Round 2 (verification round 2), 8 December 2026
- Model stated by system prompt: Fable 5.2 (claude-fable-5-2). Proceeding.
- Read round-1 progress log tail. Next: read round-1 recheck report, diff record against pre-fix copy.
- Read round-1 report; diffed record against S3_round2_prefix copy (15 hunks; only fix2_check.py/.txt new in the folder). Read fix2_check.py and .txt and both run logs. All new figures in the diff match fix2_check.txt on reading. Next: rerun fix2_check.py byte-compare; independent recomputation with my own code; timings 179 s; git state.
- fix2_check.py rerun from worktree root: output byte-identical to fix2_check.txt. Own script (scratch S3_recheck2_work/indep.py, indep.txt; own rank/top/regret code, scipy ttest_rel) on the page JSON (f44c5045, 7 Dec), seeds_5_to_9.json and seeds_10_to_14.json (2961b5a5, 8 Dec): every first/top/regret cell and p in the changed passages matches (0.177, W 0.25, 0.81, 0.35/0.65, 0.070, 0.80, 0.095; 24 -> 3 first/20 same/1 worse; +45/+3/-7). origin/main = 5a6cd996; page, JSON, script same as worktree HEAD 2961b5a5. JSON seconds: page 179.0, seeds 5-9 50.8, seeds 10-14 75.5 (wall 56 s and 80 s in run logs). Next: read changed passages in context, grep for stale wording, check owner quotes and brief.
- Changed passages read in context. Owner quotations (8) verbatim in row 9.162 on origin/main 5a6cd996 (scratch od.md). No avoided word in record or fix2 files. Page 'why orderings differ' recount: 3/2 last, 5/5 fifth or worse; mf 0/0, 2/1.
- Findings: nothing blocking. Minor: (1) section 7 'at least as well' vs its own 'level or behind' and section 10's 'about as well'; (2) 51 s (script) vs 80 s (wall) mixed basis; (3) section 0 pt 4 regret unqualified for seeds 10-14 kappa 4.
- Verdict: sound. Round 2 section appended to the recheck report. DONE.
