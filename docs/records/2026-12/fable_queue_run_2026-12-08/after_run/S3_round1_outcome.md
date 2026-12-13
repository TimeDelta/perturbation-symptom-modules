# S3: round 1 outcome (workflow wvob1d9vk, 8 December 2026)

Record: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-08.md
Model: claude-fable-5-2 (Fable 5.2); complete: True

## The pass's summary
The reading of the 7 December test-1 build (decision 9.162) is written, with all six points and the owner's questions. Every number is from synthetic planted worlds, not v5 or any graph release: the page is seeds 0 to 4 at commit f44c5045 (7 December 2026), and this pass ran the unchanged script on seeds 5 to 9 at commit 2961b5a5 (8 December 2026). Cells below are kappa 1 / kappa 4, mean own rank of 8, chance 4.5, lower is better.

**Faults.** None changes a number. All 680 stored cells were recomputed from the JSON's relief matrices and 2,464 printed cells checked against them; none differs. The 136 pooled means match, and pooled p values are within 0.011 of an independent draw. The check's 47 tests pass. Five label gaps are listed in section 5; the main one is that the agreement statistics are printed for the primary reading only, so the readings can be compared on them only from the JSON.

**Added rows.**
- **Direction:** reversed-sign compounds rank last (true modules 8.00 / 7.97, grown 6.95 / 7.03), and the sign-blind derivation ranks a reliever and its reversed twin the same. The reversed set is the exact mirror of the relievers, so it adds the contrast between derivations, not a second test of the fit. On grown modules the sign-blind derivation still ranks relievers better (1.80 / 1.85 against 2.05 / 1.98): the grown arm's misses are sign errors.
- **Potency:** the result survives a factor of 0.1 to 10 (grown 2.20 / 2.10; planted model and true modules 1.02 to 1.10; the truth itself 1.12 / 1.02). The range is mild: the truth still ranks the own compound first in 74 of 80 classes.
- **Module-free comparator:** 1.75 / 1.68 against grown 2.05 / 1.98 on the page; 1.54 / 1.55 against 1.93 / 1.84 on seeds 0 to 9, agreeing with the 5 December probe (1.56 / 1.55 against 1.93 / 1.84). It is ahead of grown on mean rank and Spearman, level or behind on ranked-first, top-compound agreement and regret, and not separable from grown at five or ten worlds. True modules beat it in 5 of 5 worlds at each coupling. It licenses "the grown row is not evidence that modules do the work" (already in "5.6 correct"), not "modules do not help". It cannot see dose, because it reads a scale-free cosine.

**Fixes.** Seeds 5 and 8 now run (ten worlds in 51 s). All 1,440 reliever and control patterns over seeds 0 to 9 get a dose, and it is the first crossing. The old calibration would have refused exactly the two patterns the 5 December reading named. The negative control's description now matches what it does.

**Open choices (not ruled).**
- **Weighting:** the potency row separates `joint` from `mean_link` on the planted model itself (1.10 / 1.02 against 1.88 / 1.80). Recommendation 1 of 5 December stands, strengthened only within one-module-per-class worlds; the two-module world is still unbuilt.
- **New caution on `joint`:** in one class of 160 (seed 8, kappa 4, not on the page) a compound shuts its own module and turns on an overlapping one. The planted truth ranks it last, a worsening, and every reading scores it as a reliever. `joint` discounts harm through an overlapping module as it discounts relief.
- **Opposition unit:** `activation_fall` is level or ahead of `logit` in every cell with potency varied, by small margins that are mixed between worlds. Recommendation 2 stands, mildly strengthened.

**Session's choices.** No lean towards the method was found. Two things are unsaid on the page: the same potency factors are used at both couplings of a seed, and the module-free reading is blind to dose. The Spearman statistic is blunt, because most compounds have a near-zero truth relief.

**Sources.** No web page or paper was read, no licence is relied on, and no text addressed to an AI assistant was met.

**For the session.** Nothing was committed, pushed or edited outside the record, its folder and the progress log. The record and folder are unregistered. The folder holds a 2.1 MB `seeds_5_to_9.json` and a `seeds_5_to_9_page.md` that carries the generator's "do not edit by hand" stamp; it is a probe output, not a registered page.

## The pass's next step
Nothing remains for this pass. The session's next steps are its independent check of the record, then registering and committing it with its folder, and putting the six questions to the owner. None gates the rebuild.

## Owner questions it raised
1. Construct weighting (record section 3.1): (a) rule `joint` as the working weighting now, recorded with its three limits (its lead is shown only where one module makes one class; it stands in for the unbuilt inverse step of 9.131 (c); it discounts harm through an overlapping module); (b) keep it open until a planted world with two-module classes is built and read; (c) keep it open and carry both weightings through test 2, with the primary named before test 2 is scored?
2. Opposition unit (section 3.2): (a) rule `activation_fall` with `logit` reported beside it, recording the half-active convention; (b) keep it open; (c) first widen the page (a second potency set at 0.01 to 100 or a set at a training source's size, with every reading's agreement printed), then rule? Option (c) needs your word because the 0.1 to 10 range was ruled ("5.3: yes").
3. Should the module-free reading be run beside derived relief in tests 2 and 3, so a pass there can be read against a reading with no modules? If yes: (a) in the page's form, frozen before either test is scored, or (b) in a form that can see dose, proposed and shown to you first? If no, tests 2 and 3 are reported with the sentence that a pass does not show the modules are responsible.
4. Additions to the test-1 page (engineering; a yes or no each): (i) agreement statistics for every reading and the sign-blind derivation, plus a regret column; (ii) seeds 0 to 9 on the page now that all ten run; (iii) three sentences: the potency factors are the same at both couplings of a seed, the module-free reading does not see dose, and the p printed for the reversed-sign set is the lower tail (with the upper tail beside it); (iv) the two carried-over notes of 5 December (the floor of the p values and the population standard deviation; how the primary reading and the matched dose were chosen)?
5. Should the planted check gain a compound set built to worsen (relieves its own module and raises an overlapping one), or rank the existing sets together, so the weightings are compared on harm as well as relief? One such class turned up on seed 8, where every reading scored a worsening as relief. It could be built with the two-module world of option (b) of the weighting question.
6. The grown arm's sign errors: in 9 of 160 classes over seeds 0 to 9 it calls a class's own reliever a worsening, and the sign-blind reading recovers most of the gap. Tests 2 and 3 will run on grown modules. (a) Have the grown modules' signs examined before tests 2 and 3 are read (a probe and a reading, belonging with the growth check of 9.161), or (b) record it as a known limit of the grown arm?

## Refusals
[]

## Independent check: verdict fix, blocking 3
Report: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-08.check.md

Verdict: fix. The record's numbers are right, but three statements of reading need mending before it is filed; each is a sentence or two in the record.

**What holds**
- **Owner's words:** every quotation in the header is verbatim in row 9.162 on `origin/main`. The record rules nothing; the two open choices and all additions are put as questions.
- **Cells and counts:** every cell of the tables in sections 1.1, 1.2, 1.3, 2.2, 3.1 and 3.2 and every count matches my own recomputation from the page JSON and `seeds_5_to_9.json`.
- **Saved scripts:** `json_tables.py`, `extra_tables.py` and `fix_probe.py` rerun from a copy give byte-identical outputs.
- **Seeds 5 to 9:** the unchanged script rerun gives the same 60,968 numbers; seeds 5 and 8 run.
- **Other checks:** the two test files pass (47). All six brief points and required sections are present.
- **Sources:** the record cites no paper, page or licence, so there was nothing of that kind to verify.

**Blocking, fixable**
1. **"Not separable from zero" (section 0 point 4, section 1.3).** True at the matched dose only. On the potency-varied set the record's own twenty worlds give paired t p 0.016 / 0.037 for module-free ahead of grown, and the record prints no p there.
2. **"The grown arm's misses are sign errors" and "recovers most of the gap" (sections 0 and 7, question 6).** The sign-blind derivation mends the 18 worst classes of 160, not the misses generally. It closes 37% / 22% of the shortfall against true modules. The cause is an unmarked inference: no probe of the grown modules' signs was run.
3. **"The page lists this under what the run leaves out" (section 3.1).** The page's eight-item list does not mention the missing two-module world.

**Minor (six points in five entries)**
- A phrase of the page's is quoted as the owner's ruling.
- A one-word misquote of the 5 December reading.
- "Every row" for the reversed set's upper tail excludes the sign-blind rows.
- "Replication on unseen seeds" is a reproduction of the 5 December probe's seeds.
- Two small table inconsistencies.

I also ran fresh seeds 10 to 14, which neither the build nor the 5 December probe saw. They give the record's picture (grown 2.15 / 1.43, module-free 1.55 / 1.40). Over seeds 0 to 14 the module-free lead at the matched dose is separable at kappa 1 (p 0.004), which bears on finding 1. Whether those seeds go into the record is for the session and the owner.

No permission request was made and none went unanswered. No text addressed to an assistant was met. Nothing was committed, and the record and its folder are unchanged.

Files are in `/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/`:
- `planted_treatment_differentiation_reading_2026-12-08.check.md`
- `planted_treatment_differentiation_reading_2026-12-08.check.progress.md`

The progress log is also beside the brief, with my working files:
- `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/S3_test1_reading_1207_build.check.progress.md`
- `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/S3_check_work/`

## Fix after the check (fixed: True, model claude-fable-5-2 (Fable 5.2))
All three blocking findings and all minor points were re-checked against the sources, confirmed, and corrected in the record. No finding was wrong, so the check report is not edited. No number the record gave was wrong; three statements of reading and five details were.

The record was corrected in place, since only the check had read it and it is unregistered and uncommitted. A dated note in the header and a new section 10 list each correction. Nothing was committed or pushed, and no tracked file changed.

I reran the unchanged script on seeds 10 to 14 myself (commit 2961b5a5, 8 December 2026, 80 s) and recomputed every figure the findings turn on with my own script. All numbers are from synthetic planted worlds, none from v5.

**Blocking**
- **B1 (grown against module-free "not separable from zero"):** confirmed. On the potency-varied set over seeds 0 to 9 the gap is +0.54 / +0.35 with paired t p 0.016 / 0.037 and Wilcoxon 0.031 / 0.016; module-free is worse in no world. The matched-dose p values stand at 0.064 / 0.113. Over seeds 0 to 14 the matched-dose gap is +0.46 (p 0.004) at kappa 1 and +0.20 (p 0.15) at kappa 4. Section 0 point 4 and section 1.3 now restrict the sentence to the matched dose and give the varied-set and fifteen-world p values. "Does not license" point 1 now rests on the first-choice statistics (no paired p below 0.19 over seeds 0 to 9, or below 0.09 over seeds 0 to 14) and on the comparator's blindness to dose.
- **B2 ("misses are sign errors", "recovers most of the gap"):** confirmed. Of 160 grown classes over seeds 0 to 9, 42 are not ranked first; sign-blind ranks 5 of them first and loses 7 of the other 118. Its whole net gain (41 rank units) comes from the 18 classes ranked fifth or worse (+45; the other 142 lose 4). It closes 36% / 22% of the shortfall against true modules. Section 0 point 2, sections 1.1, 1.3, 6.2 and 7, and question 6 now say only that the worst misses (about one class in nine) are sign misses, give the share with its reference, and mark the cause in the grown modules as inference.
- **B3 (page said to list the one-module cap):** confirmed; the page's eight left-out items hold no such item. The sentence in section 3.1 is replaced, the omission is new point 6 of section 5, and question 4 (iii) carries a sentence for the page.

**Minor**
- The phrase "reported beside the own rank" is now attributed to the page, with the owner's words given as "5.3: yes".
- The 5 December quotation is corrected to "as extreme as this design can show".
- The upper-tail statement is restricted to the rows as built, the planted truth and the module-free reading.
- Seeds 5 to 9 are now described as reproducing the 5 December probe; seeds 10 to 14 are cited as the unseen ones (grown 2.15 / 1.43, module-free 1.55 / 1.40, sign-blind grown 1.62 / 1.50).
- The truth's own relief is now 0.35 throughout, and the "true modules, matched" row is added to the section 3.2 table.

Three small differences from the check report are recorded in section 10; none changes a reading:
- The kappa 1 share is 36% from unrounded means, where the check has 37%.
- The Wilcoxon p for the matched dose at kappa 1 over seeds 0 to 14 is 0.010 here and 0.007 in the check; I did not trace the cause.
- The words "one module" do occur once on the page (line 63, the relievers' description), not in the left-out list, so B3 stands.

No web page, paper, licence or permission request was involved, and no page addressed text to an assistant. The wording rule holds in the record and the new files. The pass stayed on Fable throughout.

Files are in /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-08/:
- fix_check.py
- fix_check.txt
- seeds_10_to_14.json
- seeds_10_to_14_page.md
- seeds_10_to_14_run.log

The corrected record is /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-08.md. The pre-fix copy and the edit script are in /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/S3_fix_work/. The progress log, with every step appended, is /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/S3_test1_reading_1207_build.progress.md.

Remaining: No blocking finding is open. For the session:
- The corrected record has not been re-checked independently since the fix.
- The record and its folder are still unregistered and uncommitted. seeds_10_to_14.json is 2.1 MB, and seeds_10_to_14_page.md carries the generator's "do not edit by hand" stamp; it is a probe output, not a registered page.
- The small Wilcoxon difference from the check (0.010 against 0.007, seeds 0 to 14, matched dose, kappa 1) was not traced.
- The six questions of section 8 remain the owner's to rule. Question 4 (iii) gained a sentence about the page's left-out list, and question 6 now states its figures.
- The cause of the grown arm's worst misses (member signs of the grown modules) is still an inference; the probe proposed in question 6 (a) has not been run.
