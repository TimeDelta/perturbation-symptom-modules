# Recheck after the fix: the reading of the 7 December 2026 build of test 1 (decision 9.162)

## Round 1, 8 December 2026

Model: Fable (claude-fable-5-2), as the system prompt states it; no fallback noticed. Checked: the corrected record
`docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-08.md` against its copy from before the fix
(`S3_fix_work/record_before_fix.md` in the session's scratch folder `fable_queue_1208`), the check report
(`...2026-12-08.check.md`), the brief and row 9.162 on `origin/main` (`5a6cd996`). This recheck changed nothing but
this report and its progress log. It proposes and does not rule.

Every number here is from synthetic planted worlds built by `experiments/run_planted_treatment_differentiation.py`:
the registered page's JSON (seeds 0 to 4, "Generated ... on 2026-12-07 at commit f44c5045"), the record's
`seeds_5_to_9.json` and `seeds_10_to_14.json`, and my own rerun of seeds 10 to 14 (the unchanged script, commit
`2961b5a5`, 8 December 2026). Nothing is measured on v5 or any release of the graph.

My working files are in the scratch folder `fable_queue_1208/S3_recheck_work/` (`recheck.py`, `recheck2.py`,
`cmpjson.py`, `recheck.txt`, `rerun/fix_check.txt`, `rk_seeds_10_to_14.json`, `rk_seeds_10_to_14_page.md`,
`rk_run.log`, `od.md`).

**Verdict: fix.** The three blocking findings and six minor points of the check are resolved, and every figure the
fix added is right by my own recomputation. One sentence the fix added in their place overstates the record's own
numbers again, in the same passage as the check's B1, and two other added sentences lean on it. It is mended by two
or three sentences. Three minor points follow.

### 1. The check's findings, one by one

| finding | in the record now | checked how | result |
|---|---|---|---|
| B1, "not separable from zero" | Section 0 point 4 and section 1.3 restrict it to the matched dose at five and ten worlds and give the potency-varied and fifteen-world p values | My own paired tests from the three JSONs | Resolved; every figure matches: matched, seeds 0 to 9, paired t 0.064 / 0.113; potency varied +0.54 / +0.35, t 0.016 / 0.037, Wilcoxon 0.031 / 0.016, better in 6 / 7, equal in 4 / 3, worse in none; the page alone 0.17 / 0.20; seeds 0 to 14 matched +0.46 (0.004; better 10, equal 2, worse 3) and +0.20 (0.15, 0.11); varied +0.54 (0.002) and +0.31 (0.017). The replacement argument is finding N1 below. |
| B2, "misses are sign errors", "most of the gap" | Sections 0 (point 2), 1.1 (point 4), 1.3, 6.2, 7 and question 6 say "worst misses", give 36% / 22% with its reference, and mark the cause as inference | My own class-by-class count, grown arm, matched dose | Resolved. 42 of 160 not first; 18 fifth or worse (largest own relief 0.0014); 24 at ranks 2 to 4, all with positive own relief; 9 last, sign-blind ranks 1, 1, 2, 2, 4, 4, 5, 5, 5; sign-blind first in 5 of the 42 and loses 7 of the 118; net +41 = +45 - 4; 0.3375 of 0.925 (36.5%) and 0.175 of 0.8125 (21.5%). No "sign errors" or "most of the gap" remains outside section 10's quotations. One loose clause: minor 1. |
| B3, the page said to list the one-module cap | Section 3.1 sentence replaced; section 5 point 6 added; question 4 (iii) carries the sentence | The page's lines 34 to 43 and `left_out` in its JSON | Resolved. Eight items, none on one module per class; the quoted item "the constructs are the planted symptom sets, not sets the method finds" is line 43; "3 sources on members of one module" is line 63, as section 10 says. |
| minor 1, the page's phrase quoted as the owner's | Section 4, choice 3 | Row 9.162 on `origin/main`; the page's lines 25 and 49; the 5 December reading's lines 568 to 569 | Resolved; the owner's words are given as "5.3: yes", the recommendation's sentence and the page's phrase are both verbatim. |
| minor 2, a word off | Section 5, point 5 | The 5 December reading, line 545 | Resolved ("as extreme as this design can show"). |
| minor 3, the upper tail | Section 1.1, point 3 | My own exact tail over 40,320 assignments, seeds 0 to 9 | Resolved: largest 0.011 (grown, seed 0, kappa 1), 0.0004 (module-free); sign-blind rows 0.992 to 1. |
| minor 4, "replication" | Sections 6.2 and 7 | `seeds_10_to_14.json` against the check's file and my rerun | Resolved. The three files hold the same 60,120 run numbers and 816 pooled numbers (largest difference 0). The cells cited (1.00 / 1.00; 2.15 / 1.43; 1.55 / 1.40; 1.62 / 1.50; 6.85 / 7.58; 2.17 / 1.62; 2 of 170) match. |
| minors 5 and 6, 0.35 and the missing row | Section 4, choice 3; section 3.2 | Recomputed | Resolved: 0.353; the added row and the sentence under it match (0.879 / 0.908 against 0.885 / 0.920; 0.842 / 0.832 against 0.836 / 0.837; 1.02 against 1.05). |

The fixer disputed nothing. Its three notes in section 10 hold: 36% is the unrounded share; the Wilcoxon p is 0.010
when the two zero differences are passed to scipy (which then uses the normal approximation) and 0.007 when they are
removed first, as the check did, so the guess there is right; "one module" does occur once on the page.

`fix_check.py` rerun from the worktree root gives a `fix_check.txt` identical byte for byte.

### 2. Blocking (fixable in the record)

**N1. "The three first-choice statistics are level or go the other way in every set of seeds" is not what the
record's own output shows.**

Where: section 1.3, "What it does not license", point 1. Leaning on it: section 0, point 4 ("On the first-choice
statistics no paired difference is near separable (seeds 0 to 9: every p above 0.19)" and "the first-choice statistics
do not follow the mean rank"); section 1.3, the paragraph "None of these differences is near separable over more
worlds"; section 7 ("level or behind on the first choice").

What the JSONs give, grown against module-free (my count; the same counts are in `fix_check.txt`, section A2):

| set | ranked first | top compound is the truth's | regret |
|---|---|---|---|
| seeds 0 to 9, potency varied | 52 / 55 against **57** / 54 of 80 | 0.70 / 0.69 against 0.66 / 0.68 | 0.053 / 0.072 against 0.063 / 0.076 |
| seeds 0 to 14, potency varied | 78 / 82 against **83** / **84** of 120 | 0.69 / 0.69 against 0.66 / **0.71** | 0.062 / 0.066 against 0.076 / 0.067 |
| seeds 10 to 14, potency varied, kappa 4 | 27 against **30** of 40 | 0.70 against **0.78** | 0.053 against **0.049** |

So with potency varied the number ranked first goes with the mean rank, not against it, at kappa 1 over seeds 0 to 9
and at both couplings over seeds 0 to 14, and on seeds 10 to 14 at kappa 4 all three first-choice statistics favour
the module-free reading. At the matched dose the sentence holds in every set.

The paired test for the number ranked first was not run by `fix_check.py` (its section A2 tests top agreement and
regret only). By my computation, seeds 0 to 9, potency varied, kappa 1: module-free better in 5 worlds, equal in 3,
worse in 2, paired t p 0.177 (Wilcoxon 0.25). That is below the "every p above 0.19" that section 0 gives for "the
first-choice statistics"; section 1.3 words the same claim exactly ("for top agreement and regret"). Over seeds 0 to
14 the smallest p for ranked first is 0.095 (matched, kappa 4, the grown arm ahead; at the matched dose ranked first
and top agreement coincide), so "every p above 0.09" holds there. On seeds 10 to 14 alone, potency varied at kappa 4,
ranked first and top agreement have paired t p 0.070 in the module-free reading's favour (five worlds).

Section 1.3's paragraph gives the number ranked first at the matched dose only (58 / 60 against 57 / 54) while
giving the potency-varied figures of the other two statistics; the omitted cell is the one that goes the other way.

What survives: no first-choice difference is separable in either direction over seeds 0 to 9 or 0 to 14, and the
comparator cannot see dose. The refusal to license "module-free is better than grown" can still be argued from those
two. What needs changing: the sentence says the first-choice statistics are mixed (the grown arm level or ahead at the
matched dose; with potency varied the module-free reading ahead on the number ranked first, the grown arm on regret,
top agreement split), the potency-varied ranked-first cells and their p go beside the others, section 0's bracket is
worded as section 1.3's, and section 7's "level or behind on the first choice" is limited to the matched dose.
Whether the argument then still persuades is the owner's to judge; the record should not rest it on a uniformity the
numbers do not have.

### 3. Minor

1. Section 0, point 2 and question 6: "The other 24 misses ... it does not mend". Of those 24 classes (ranks 2 to 4)
   the sign-blind derivation ranks the own compound first in 3, leaves 20 where they were and worsens 1 (net +3 rank
   units). The 5 it ranks first of the 42 are 2 of the 18 and 3 of the 24. Section 1.1, point 4, has the exact counts;
   "mends 3 of" would match them.
2. Sections 1.1 (point 4) and question 6 write "0.18 of 0.81" at kappa 4; the value is 0.175 of 0.8125, which
   `fix_check.txt` prints as 0.17. The 22% is right.
3. Question 4 (ii): "about three to six minutes more". The page's ten worlds took 179 s on 7 December and this
   record's runs 51 s and 80 s per ten worlds on 8 December; the estimate is not derived anywhere. A figure with its
   basis, or none, would be safer.

### 4. The rest of what was asked

- **New text in full.** The header's correction note and fourth source, sections 0 (points 2 and 4), 1.1 (points 3
  and 4), 1.3, 3.1, 3.2, 4 (choice 3), 5 (points 5 and 6), 6.2, 7, 8 (questions 4 and 6), 9 and 10 were found by a
  word-level diff against the copy from before the fix and each figure in them recomputed (`recheck.txt`). Apart from
  N1 and the minors, all match.
- **Owner's words.** Every quotation in the record is verbatim in row 9.162 on `origin/main` (`5a6cd996`); "will only
  validate the method not the model" is also in row 9.131. The page, its JSON and the script are the same in the
  worktree and on `origin/main`.
- **Rules nothing.** The two open choices stay options; questions 4 (iii) and 6 gained text and still ask. The fix
  added no ruling.
- **The brief's six points** and the required contents are all still present.
- **Sources.** The record cites no paper, page, identifier or licence, and nothing hand-curated; there was nothing of
  that kind to verify. No web page was read by this recheck. No permission request was made and none went unanswered.
  No text addressed to an assistant was met.
- **Wording rule.** No occurrence in the record, `fix_check.py` or `fix_check.txt`.
- **Not rerun by me:** `fix_probe.py` (nine minutes; the check reran it byte for byte and the fix did not touch its
  figures) and seeds 5 to 9 (the check reran them).

## Round 2, 8 December 2026

Model: Fable (claude-fable-5-2), as the system prompt states it; no fallback noticed. Checked: the record as corrected
by the second fix pass, against its copy from before that pass (`S3_round2_prefix/` in the session's scratch folder
`fable_queue_1208`; 15 changed hunks, and `fix2_check.py` / `fix2_check.txt` the only new files in the companion
folder), round 1 above, the brief and row 9.162 on `origin/main` (`5a6cd996`, unchanged since round 1). This round
changed nothing but this section and the progress log. It proposes and does not rule.

Every number here is from synthetic planted worlds built by `experiments/run_planted_treatment_differentiation.py`:
the registered page's JSON (seeds 0 to 4, commit `f44c5045`, 7 December 2026) and the record's `seeds_5_to_9.json` and
`seeds_10_to_14.json` (commit `2961b5a5`, 8 December 2026). Nothing is measured on v5 or any release of the graph.

My working files are in the scratch folder `fable_queue_1208/S3_recheck2_work/` (`indep.py`, `indep.txt`,
`fix2_rerun.txt`, `od.md`).

**Verdict: sound.** N1 and the three minor points of round 1 are resolved, and resolved correctly; every figure the
second fix pass added is right by my own recomputation. Nothing blocking remains. Three minor points follow, none of
which changes a number or a question.

### 1. Round 1's findings, one by one

| finding | in the record now | checked how | result |
|---|---|---|---|
| N1 (blocking), "level or go the other way in every set of seeds" | Section 0 point 4, section 1.3 (the first-choice bullet, "Why the two orderings differ", "does not license" point 1) and section 7 limit "level or ahead" to the matched dose, call the potency-varied picture mixed, and give the ranked-first cells and their paired tests | My own script (own rank, top-agreement and regret code; scipy `ttest_rel`, exact Wilcoxon) over the three JSONs, all four seed sets, both doses, both couplings | Resolved. Potency varied, grown against module-free, ranked first: 24 / 25 against 25 / 25 of 40 (page), 52 / 55 against 57 / 54 of 80 (seeds 0 to 9; kappa 1 better in 5, equal in 3, worse in 2 for module-free, paired t p 0.177, Wilcoxon 0.25; kappa 4 p 0.81), 78 / 82 against 83 / 84 of 120 (seeds 0 to 14; p 0.35 / 0.65). Seeds 0 to 14: matched 86 / 93 against 85 / 84; top 0.72 / 0.78 against 0.71 / 0.70 (varied 0.69 / 0.69 against 0.66 / 0.71); regret 0.092 / 0.076 against 0.098 / 0.098 (varied 0.062 / 0.066 against 0.076 / 0.067); smallest p 0.095. Seeds 10 to 14, varied, kappa 4: 27 against 30, 0.70 against 0.78 (p 0.070 each), regret 0.053 against 0.049 (p 0.80). At the matched dose the grown arm is level or ahead on all three in each of the four sets, and ranked first and top agreement coincide world by world there. Smallest p over seeds 0 to 9: 0.177; for top agreement and regret alone 0.193. The only first-choice p below 0.05 in any set is the page's 0.041. All as the record now states. |
| minor 1, "the other 24 misses it does not mend" | Section 0 point 2, question 6, section 7, section 10 | Own class-by-class count, grown arm, matched dose, seeds 0 to 9 | Resolved: 24 at ranks 2 to 4, sign-blind first in 3, unchanged 20, worse 1 (net +3); 18 fifth or worse net +45 (first in 2); 118 first as built, 7 lost (net -7); 41 in all. |
| minor 2, "0.18 of 0.81" | Section 1.1 point 4, question 6 | `fix2_check.txt` section C, rerun | Resolved: 0.1750 of 0.8125 (21.5%), written 0.17 with the unrounded figures; 0.3875 and 0.2875 to the module-free reading match "0.39 and 0.29". |
| minor 3, "about three to six minutes more" | Question 4 (ii) | The `seconds` field of each JSON and the two run logs | Resolved; the ranges follow from the timings given. One detail: minor 2 below. |

The fixer disputed nothing. `fix2_check.py` rerun from the worktree root gives a `fix2_check.txt` identical byte for
byte.

### 2. Blocking

None.

### 3. Minor

1. **Section 7, "A reading with no modules does at least as well as the grown arm"**, followed by "on the first choice
   level or behind at the matched dose". At the matched dose the module-free reading is behind on the number ranked
   first, top agreement and regret in every set of seeds but one cell where it is level (seeds 10 to 14, kappa 1, 28
   against 28), so "at least as well" says more than the clause after it. Section 10, round-1 item 1, still calls the
   wording "about as well" ("Section 7's "about as well" follows"), which is what the record held before the first
   fix pass and is closer to the numbers and to the owner's own "does as well as grown". This sentence was written by
   the first fix pass and not changed by the second; round 1 did not raise it. "About as well" in section 7, or
   section 10 quoting what section 7 says, would close it.
2. **Question 4 (ii) and the header, "51 s and 80 s"**. The two figures are on different bases: 51 s is the script's
   own `seconds` for seeds 5 to 9 (50.8; the run log's wall time is 56 s), 80 s is the wall time for seeds 10 to 14
   (the script's `seconds` is 75.5). The page's 179 s is the script's figure (178.995). The ranges "one to three" and
   "two to six" minutes hold either way.
3. **Section 0 point 4, "the grown arm has the lower regret"** (potency varied) holds on the page, seeds 0 to 9 and
   seeds 0 to 14, and not on seeds 10 to 14 alone at kappa 4 (0.053 against 0.049), which section 1.3 states. The
   summary is read over the pooled sets; a reader of section 0 alone would not see the exception.

Layout only, no change of words needed: the second pass's rewrap left three stub lines in section 1.3 ("top",
"regret (the truth's best", "and behind at kappa 4 (1.50 against" in 1.1).

### 4. The rest of what was asked

- **New text in full.** The header's second correction note, section 0 (points 2 and 4), section 1.1 (point 4),
  section 1.3 (three passages), section 7 (two passages), questions 4 (ii) and 6, section 9's added files, the two
  pointers in section 10's round-1 items and the "Round 2" subsection were read in full against the diff, and every
  figure in them recomputed (`indep.txt`) or read from the rerun `fix2_check.txt`. "Why the two orderings differ" (now
  limited to the page at the matched dose): grown last in 3 / 2 and fifth or worse in 5 / 5 of 40, module-free never
  last and fifth or worse in 2 / 1; recounted, right.
- **Owner's words.** The fix added and changed no quotation of the owner. The eight quotations in the header and
  section headings are verbatim in row 9.162 on `origin/main` (`5a6cd996`). The page, its JSON and the script are the
  same in the worktree (`2961b5a5`) and on `origin/main`.
- **Rules nothing.** Questions 4 (ii) and 6 changed in their figures only and still ask; "does not license" point 1
  now ends on what can be said ("on the mean own rank the module-free reading is ahead of this growth arm in these
  worlds") and leaves the rest to the owner. Whether that argument persuades is the owner's to judge, as round 1 said.
- **The brief's six points** are all still answered (sections 1 to 7), with the questions in section 8.
- **Sources.** The record cites no paper, page, identifier or licence and nothing hand-curated; there was nothing of
  that kind to verify. No web page was read by this round. No permission request was made and none went unanswered. No
  text addressed to an assistant was met.
- **Wording rule.** No occurrence in the record, `fix2_check.py` or `fix2_check.txt`.
- **Not rerun by me:** the world runs themselves (round 1 and the check reran seeds 5 to 9 and 10 to 14 with no
  difference, and the second fix pass touched no JSON) and `fix_probe.py`.
