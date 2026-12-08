# Independent check: the reading of the 7 December 2026 build of test 1 (decision 9.162)

8 December 2026. Model: Fable (claude-fable-5-2), as the system prompt states it; no fallback noticed. Checked:
`docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-08.md` ("the record") with its folder, its
progress log and its brief. Worktree `fable-queue-1208` at commit `2961b5a5`. This check changes nothing but this
report and its progress log; it proposes and does not rule.

**Verdict: fix.** Every number in the record that I recomputed is right, every saved script reproduces its saved
output byte for byte, and every section the brief asks for is there. Three statements of reading go further than the
record's own numbers, or say of the page what the page does not say; each can be mended in the record by a sentence
or two. Six smaller points follow.

Every number here is from synthetic planted worlds built by `experiments/run_planted_treatment_differentiation.py`
at commit `2961b5a5` on 8 December 2026 (my reruns and my fresh seeds) or from the registered page ("Generated ... on
2026-12-07 at commit f44c5045"). Nothing is measured on v5 or any release of the graph.

My working files: `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/S3_check_work/`
(`recompute.py` and `recompute.txt`, my own recomputation; `rerun/`, the record's scripts run from a copy;
`chk_seeds_10_to_14.json`, `chk_seeds_10_to_14_page.md`, `chk_seeds_10_to_14_run.log`, fresh seeds).

## 1. What was checked and how

| what | how | result |
|---|---|---|
| The owner's words in the record's header | Row 9.162 read from `origin/main` (identical to the worktree's row), each quotation searched verbatim | All found verbatim: "5.3: yes", the module-free control sentence, "2 yes", "1 yes", "5.5: yes to both fixes", "5.6 correct", "will only validate the method not the model", the narrowing sentence, the "stay open" sentence. One phrase in section 4 is attributed to the owner and is the page's (minor 1). |
| Quotations of the page | Searched in `docs/generated/planted_treatment_differentiation.md` | The control's two descriptions, "cannot fail for a faulty derivation", "the method's ceiling", "(sd over worlds)", the stamp: all there. The page's "Choices the session made" has nine items, as the record says. The old wordings survive only as dated history, as the record says. |
| Quotations of the 5 December reading | Searched in that record | Recommendations 1 and 2, "where the truth is still own-first", "the case it cannot lose", "a half-active module under a sigmoid": all there. One is a word off (minor 2). |
| Figures attributed to the 5 December reading and probe | Read in that record; module-free rank lists compared with its `world_probe.json` | 1.56 / 1.55, 1.93 / 1.84, 1.59 / 1.66, 7.08 / 7.16, 2.02 / 1.82, 1.04 / 1.04, 1.77 / 1.86, 0.82 to 0.88 against 0.65 to 0.73, the 0.01 to 100 set, the drive extremes: all there. Rank lists identical in 18 of 20 worlds; the two that differ are seed 5 kappa 1 (1.25 against 1.50) and seed 8 kappa 4 (control, 3.62 against 4.25), as the record says. |
| Every cell of the tables in sections 1.1, 1.2, 1.3, 2.2, 3.1, 3.2 | My own code (`recompute.py`: ranks, Spearman, top agreement, regret, paired tests), from the stored relief matrices of the page's JSON and the record's `seeds_5_to_9.json` | All match to rounding. |
| The record's counts | Same | All match: truth own-first in 35 + 39 = 74 of 80; six exceptions, each rank 2, factor 0.53 or less; the planted model follows in 5 of 6 and the module-free reading ranks own first in 3; grown last in 3 / 2 and fifth or worse in 5 / 5 of 40; over seeds 0 to 9 last in 9 (all with own relief below zero), fifth or worse in 18 (largest own relief 0.0014), own relief at or below zero in 12; 79 and 55 of 80 first; mirror in 80 of 80 and 160 of 160; factors 0.114 to 8.55, median 0.53, 20 below 0.2, 14 above 5, 40 distinct; control 2 of 170 and 7 of 340; per-world better, equal, worse; paired t and Wilcoxon p values; the upper tail of the reversed set (largest 0.011). |
| The record's saved scripts | `json_tables.py` (three invocations) and `extra_tables.py` run from a copy | Four outputs byte-identical to the saved ones. |
| The run of seeds 5 to 9 | The unchanged script rerun, 55 s | All 60,968 numbers equal the record's JSON (largest difference 0). Seeds 5 and 8 run. |
| The dose probe | `fix_probe.py` rerun from a copy, about 9 minutes | `fix_probe.txt` and `fix_probe.json` byte-identical. The record's figures from it (160 and 1,280 patterns dosed, the two old refusals, 61 / 59 and 515 / 482, 5.3e-15, the drives, the seed 8 class) are what it prints. |
| The seed 8 class | The world built by me | Planted modules 0 and 1 share one node (362); classes 0 and 1 share symptoms 4 and 7. The 5.5% is 0.0408 / 0.7411 by my arithmetic, and 18 is its inverse. |
| The tests | `tests/test_derived_relief.py`, `tests/test_planted_treatment_differentiation.py` | 47 passed. |
| Sources, licences, peer review | Read the record for any | It cites no paper, page or dataset and relies on no licence; nothing hand-curated. Nothing to verify. No permission request was made by the pass or by this check; no page addressed text to an assistant. |
| The wording rule | Searched the record and its folder's scripts and outputs | No occurrence. |
| The brief's six points and the record's required contents | Read against the brief | All present: short answers (0), rows with cells (1), fixes (2), the two open choices with options (3), the session's choices with lean and whether a ruling is wanted (4), faults with a recomputed sample (5), against 5 December recommendation by recommendation (6), the nosology plan (7), questions (8). |
| Does the record rule anything | Read sections 3, 4 and 8 | No. The two open choices are put as options; "stands" answers the brief's question about the 5 December recommendations; additions to the page and new sets are questions. |
| The record's folder | Checksums before and after | Unchanged by this check. No tracked file changed. |

## 2. Blocking findings (each fixable in the record)

### B1. "No difference between grown and module-free is separable from zero" does not hold on the record's own potency-varied numbers

Where: section 0, point 4 ("No difference between grown and module-free is separable from zero at this number of
worlds"); section 1.3, "What it does not license", point 1 ("on none is it separable from zero with five or ten
worlds").

The record gives p values for the matched dose only (seeds 0 to 9: paired t 0.064 / 0.113, Wilcoxon 0.10 / 0.07;
confirmed). For the potency-varied set it gives "+0.54 / +0.35, never worse in twenty worlds" and no p. On those same
twenty worlds, by my computation from the two JSONs: paired t p 0.016 / 0.037, Wilcoxon p 0.031 / 0.016 (the
module-free reading better in 6 and 7 worlds, equal in 4 and 3, worse in none). So on the mean own rank of the
potency-varied set the difference is separable at ten worlds per coupling by the record's own tests (uncorrected,
and one of several statistics).

Fresh seeds, run by this check (seeds 10 to 14, the unchanged script, commit `2961b5a5`, 8 December 2026, 65 s;
neither the build nor the 5 December probe saw them): grown 2.15 / 1.43, module-free 1.55 / 1.40 at the matched dose;
2.17 / 1.62 against 1.62 / 1.40 with potency varied. Over seeds 0 to 14 (fifteen worlds a coupling), grown minus
module-free at the matched dose: +0.46 (paired t p 0.004, Wilcoxon 0.007; module-free better in 10, equal in 2,
worse in 3) at kappa 1 and +0.20 (p 0.15, 0.11) at kappa 4; with potency varied +0.54 (p 0.002) and +0.31 (p
0.017). The first-choice statistics stay level or with the grown arm ahead (top compound is the truth's, matched,
seeds 0 to 14: grown 0.72 / 0.78, module-free 0.71 / 0.70).

What needs changing: the sentence is true of the matched dose at five and ten worlds and should say so; the
potency-varied p values belong beside "+0.54 / +0.35". The conclusion that the comparator does not license
"module-free is better than grown" can still be argued, but from the first-choice statistics going the other way
and from the reading being blind to dose, not from non-separability. Whether the fresh seeds go into the record is
the session's and the owner's; I report them because they bear on the sentence.

### B2. "The grown arm's misses are sign errors" and "the sign-blind reading recovers most of the gap" go beyond the numbers

Where: section 0, point 2 ("the grown arm's misses are sign errors of the grown modules"); section 7 ("the place to
improve is the growth of the modules (their signs)"); question 6 ("the sign-blind reading recovers most of the
gap").

What the JSONs give (grown arm, matched dose, seeds 0 to 9, 160 classes; my count):

- 42 classes are not ranked first by the derivation as built. The sign-blind derivation ranks the own compound
  first in 5 of those 42, and it loses 7 of the 118 the built derivation had first.
- The 9 classes ranked last (each with an own relief below zero) get sign-blind ranks 1, 1, 2, 2, 4, 4, 5, 5, 5.
- The sign-blind derivation's whole net gain (41 rank units over 160 classes) comes from the 18 classes ranked
  fifth or worse (+45); over the other 142 classes it loses 4.
- Against the true-module arm (1.00 / 1.02) the grown arm's shortfall is 0.93 / 0.81; the sign-blind derivation
  (1.59 / 1.66) closes 0.34 / 0.18 of it, 37% and 22%. Against the module-free reading it closes 0.34 of 0.39 and
  0.18 of 0.29. "The gap" in question 6 is not defined, and on the natural reading (the gap to correct modules) "most"
  is wrong.

So the numbers support the narrower statement of section 1.1, point 4: the grown arm's *worst* misses (about one
class in nine) are ones where reading the sign turns the own compound's relief to zero or below, and those classes
carry the whole sign-blind advantage. They do not support "the misses are sign errors" (most misses are ranks 2 to
4 with positive relief, which the sign-blind derivation does not mend), nor "most of the gap". And no probe of the
grown modules' member signs was run: that the cause is a wrong relative sign in the grown modules, rather than, say,
a missing link, is an inference (the record's own question 6 (a) proposes the probe that would show it). The header
promises "A sentence that goes beyond a number is marked as inference"; sections 0 and 7 and question 6 state it
unmarked.

What needs changing: sections 0 and 7 say what section 1.1 supports and mark the mechanism as inference; question
6 gives the share with its reference (37% / 22% of the shortfall against true modules, or the comparison it means).

### B3. The page is said to list the missing two-module world under what the run leaves out; it does not

Where: section 3.1 ("No world that could favour `mean_link` has been built. The page lists this under what the run
leaves out.").

The page's list "What the run leaves out, so that no cap is silent" has eight items (the same eight are `left_out`
in the JSON). None says that every class is made by one module, that every construct is one module's whole symptom
set, or that no world run could favour `mean_link`. The nearest is "the constructs are the planted symptom sets, not
sets the method finds", which is a different cap. The words "two-module", "one module" and "favour" do not occur on
the page.

What needs changing: the sentence goes, and the omission joins section 5's list of what the page does not say (it
is a cap the page's own list is meant to hold, and it bears on question 1); question 4 (iii) could carry the
sentence for the page.

## 3. Minor findings

1. Section 4, choice 3: "the owner ruled that agreement be "reported beside the own rank"". The quoted words are
   the page's (and close to recommendation 3 of 5 December: "Report agreement ... beside the own rank"); row 9.162
   has "reporting agreement with the planted truth ... beside the own rank ("5.3: yes")". The owner's words are "5.3:
   yes". The sense is right; the quotation marks should name the page or the recommendation.
2. Section 5, point 5 quotes the 5 December reading as "as extreme as the design can show"; it has "as extreme as
   this design can show".
3. Section 1.1, point 3: the upper tail "is at or below 0.05 in every world of every row" holds for the rows as
   built, the planted truth and the module-free reading. The sign-blind rows of the same table have an upper tail
   of 1 by construction; "every row as built" would be exact.
4. Section 7, "Replication ... five seeds no build step saw", and section 6.2 on 2.8. Seeds 5 to 9 were in the 5
   December probe (seeds 0 to 9), whose figures for them the record itself cites as equal (1.80 / 1.70), and the
   forms of the added rows and the rulings came from that probe. So the built script reproduces the probe there;
   it is out of sample for the choice of the primary reading (made on seeds 0 to 2), not for the rest. Seeds 10 to
   14 (this check) are fresh: planted truth, planted model and true modules 1.00 / 1.00; grown 2.15 / 1.43;
   sign-blind grown 1.62 / 1.50; module-free 1.55 / 1.40; reversed grown 6.85 / 7.58; potency-varied grown 2.17 /
   1.62; control 2 of 170 cells at p <= 0.05. The picture is the record's, with the grown arm's kappa 4 better and
   the sign-blind derivation not ahead there.
5. Section 4, choice 3 says the own compound's planted-truth relief "is about 0.4"; section 1.3 gives the truth's
   best as 0.35 (my figure 0.353). The same quantity, rounded two ways.
6. Section 3.2's table leaves out the row "true modules, matched" that section 3.1's has (`activation_fall` 1.00 /
   1.02, `logit` 1.00 / 1.05; Spearman 0.84 / 0.83 against 0.84 / 0.84). On the planted model at the matched dose
   `logit` has the higher Spearman in 4 and 5 of 5 worlds (by 0.006 and 0.012); "indistinguishable" is fair, and
   the direction there is the other way.

## 4. What stands

The six short answers other than the sentences named above; every table; both fixes (verified by rerun); the
options under questions 1 to 5; the faults section's "no number on the page is unsupported by its JSON" (680 stored
and 2,464 printed cells, reproduced by the record's script and sampled by mine); the seed 8 class and what it shows
about `joint` and the half-active convention; the statement that nothing here is measured on v5.

## 5. Unanswered requests

None. No web page, paper or permission request was involved.
