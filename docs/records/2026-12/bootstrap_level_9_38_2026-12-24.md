# How many levels the deciding bootstrap resamples (closed decision 9.38), 24 December 2026

Read at `origin/main` commit `e39de99`. Every figure below is this session's own and unchecked by the owner.

## What is in contradiction

Three statements about the deciding bootstrap of the confirmatory test, all of them current:

1. **`docs/preregistration.md` line 221**, and the same line of the frozen baseline: "the seeds are averaged, not
   resampled, so seed variance is not in it". This is what `experiments/score_confirmatory.py` does. Its
   `bootstrap_rows` (lines 192 to 202 before this change) returns row indices only, and `differences()` averages over
   every one of `arguments.seeds` inside each resample.
2. **`docs/preregistration.md` lines 806 to 807**, and **closed decision 9.38**: "The free correction taken with it:
   the two-level bootstrap resamples the five composite seeds **and** the leakage groups in each replicate, reusing
   per-seed predictions with **no retraining**, which closes the registration's own caveat that 'the seeds are
   averaged, not resampled, so seed variance is not in it'". Line 806 names line 221 and says it supersedes it; line
   221 was never corrected.
3. **`configs/registered_rules.json`, `bootstrap_unit`**, as amended on 24 December 2026 by amendment item 52
   (decision 9.165): a cluster bootstrap over the leakage groups of the whole labelled set, each group in exactly one
   fold. The entry says what is resampled and is silent on how many levels, so it leaves 1 and 2 standing against each
   other while rewriting the unit underneath both.

`tests/test_registration_matches_the_code.py` asserts only `bootstrap_unit == "group"` and the parser default, which
is true under every one of the three, so the suite passes while the documents disagree. This is the defect
`configs/registered_rules.json` exists to stop, in the direction the file's own note does not cover: not a code change
with no amendment, but an amendment with no code.

## What is new here, and why it has a deadline

The 28 November 2026 code review found this (`docs/drafts/code_review_findings_for_the_owner_2026-11-28.md`,
section 4) and left it to the owner, giving as its reason that "fixing it changes the measurement the scorer writes".
The 24 December status reconciliation confirmed it and called it the most consequential finding of its batch.

That reason has lapsed. There is no confirmatory measurement to change. Decision 1.1 is open and the held-out draw is
still owed on it ("Drawn only on the owner's go-ahead ... Every confirmatory run hangs on 1.1 and nothing downstream
can start"), so there is no lockbox to score; `docs/status.md` at commit `94162bc0` lists 1.1 among the rows owed by a
session. No `lockbox_scores.json` is in the repository and none appears in the fetched history. (`runs/` is
gitignored, so this is an argument from 1.1 and not a statement about any machine's disk.)

So the choice is free today and stops being free the moment the draw is made. Decision 9.165 is assembling the
blockers for exactly that build. Two consequences:

- settling the level costs nothing now, and after the draw it means either changing a published measurement or
  registering a contradiction into the confirmatory result;
- none of the cross-validation code is written yet, so whichever level is chosen can be written in once rather than
  retrofitted. If the rewrite is written with the seeds averaged again, the contradiction is baked in a second time.

## What resampling the seeds does to the interval

Write `S` for the number of composite seeds (five), `sigma_seed` for the plug-in standard deviation of the `S`
per-seed readings inside a resample, `SE_row` for the standard error the scorer reports today, and
`t = sigma_seed / SE_row` for the seed spread in units of that standard error.

Drawing `S` seed positions with replacement, independently of the rows, gives by the law of total variance

    Var_both = Var_row + E[sigma_seed^2] / S
    SE_both  = SE_row * sqrt(1 + rho),      rho = (sigma_seed^2 / S) / SE_row^2 = t^2 / S
    z_both   = z_row / sqrt(1 + rho)

so the effect needed to confirm at a given level scales by `sqrt(1 + rho)`. The identity is exact and does not need
the reading to be a mean over rows; it was confirmed numerically on a nonlinear reading as well as a linear one, to
within the Monte Carlo error of 4,000 resamples (1.3 to 2.7 per cent). The simulation uses the scorer's own
`bootstrap_rows` and `one_sided_p`, copied out so the measurement does not need the scorer's imports;
`check_verbatim.py` compares their syntax trees against `origin/main` and reports them identical, docstrings
aside.

At `S = 5`:

| `t = sigma_seed / SE_row` | `rho = t^2 / S` | `SE_both / SE_row` |
| --- | --- | --- |
| 0.5 | 0.05 | 1.03 |
| 1.0 | 0.20 | 1.10 |
| 2.0 | 0.80 | 1.34 |
| 3.0 | 1.80 | 1.67 |
| 5.0 | 5.00 | 2.45 |

Inverted: the widening stays under 10 per cent only while `sigma_seed <= 1.02 * SE_row`, and under 25 per cent only
while `sigma_seed <= 1.68 * SE_row`. The seed-to-seed spread has to be no larger than the row-bootstrap standard
error for the fix to be a rounding change. On a simulated lockbox of 40 leakage groups with seeds in close agreement
(across-seed standard deviation 0.004 on a point difference of 0.084) `rho` came to 1.58 and the standard error
widened by 61 per cent, because the cluster bootstrap over 40 groups is already precise enough that `sigma_seed^2 / S`
dominates it. On this evidence the fix is not a corner case: it will widen the confirmatory interval materially in
most scenarios, which is a change to the study's power and not only to an edge case.

The 28 November review's demonstration reproduces. With per-seed macro differences of -0.048, -0.046, -0.046, -0.048
and +0.803, the review reported 32.6 per cent of resamples at or below zero; this session's independent simulation
gave 33.9 per cent.

## A caveat on the registered design that neither document records

With `S = 5` the second level is a bootstrap of a mean of five items, and that has two consequences an examiner can
reasonably raise.

- **A floor on the p-value.** If one seed carries the effect and the other four sit at or below zero, every replicate
  that misses that seed gives a statistic at or below zero, so `p >= (1 - 1/S)^S`, which is 0.3277 at `S = 5` and
  rises towards `1/e` as `S` grows. The 32.6 and 33.9 per cent figures above are this floor, not a coincidence. This
  is the registered design working as intended: it refuses to confirm an effect resting on one seed of five. It is
  worth stating that way rather than discovering it on the run.
- **Coarseness.** The resample mean takes at most `C(2S-1, S) = 126` values at `S = 5`, so the attainable tail masses
  are chunky and cannot be refined by raising the number of resamples. The registered 4,000 resamples buy nothing
  against the seed level that 126 would not.

Decision 9.38 registers a second instrument for the same quantity that does not have either problem: effect sizes in
standard errors of the available precision, under a shared divisor and a per-model divisor. The scorer computed
neither (the 28 November review's side observation, confirmed here: no divisor was computed anywhere under
`experiments/`), although its own markdown said "the effect sizes below carry the question of size". So there are
three live readings of 9.38, not two: fold the seed variance into the deciding interval, report it beside the
interval through the two divisors, or both.

## The two divisors, built

This half of 9.38 is registered without contradiction and was simply missing, so it was built on the same branch
rather than left for a ruling. Second commit:

- the per-model divisor, taken as **that reading's own standard error**, not the model's median over readings,
  because 9.38 says it is what "lets a reader see how well that particular effect is resolved" and the particular
  effect is the reading's. The median enters only the shared maximum;
- the shared divisor, "the largest median standard error over the closed registered baseline set and the tested
  models". Each baseline's resampled seed-mean score is now kept so a baseline has a standard error at all;
- both are written into `lockbox_scores.json` and into a new section of the markdown, and neither enters any decision.

**Two readings in it are this session's, not the registration's**, and are open to the owner. The registration fixes
neither:

1. *What the median is over.* Taken here over the four base readings, following the projected-floors bullet, which
   takes its medians over readings.
2. *What a baseline's standard error is.* A baseline has no paired difference, so it is taken here as that of the
   baseline's own seed-mean score under the same resamples. 9.38's body supports the spirit of this reading, since the
   objection that produced the two-version answer was that "the noisiest-anywhere divisor can make a confirmed result
   read as a failure", which only makes sense if the maximum ranges over everything measured.

A third, smaller choice: 9.38 registers the unit as "a standard error, not the 95 percent half-width, since a bare
ratio against a half-width reads as sigma when it is nearer 2 sigma", and the standard errors here are the standard
deviations of the bootstrap distributions. The projected-floors bullet instead writes a standard error as a half-width
over 1.96. The two agree when the resample distribution is symmetric and not otherwise; the output carries the
standard error on every reading so the difference is visible.

What the shared divisor costs, this session's own illustration and not a measurement: with four baselines at a
standard error of about 0.012 to 0.016 and one noisier at 0.052, the shared divisor is 3.7 times the model's own, so a
difference has to be about 3.7 times larger to read as resolved against it. That is the stress test 9.38 intends and
also the reading that can make a confirmed result look like a failure, which is why 9.38 reports both and lets neither
decide.

## Ruled

**24 December 2026, 20:34Z, the owner: "Do both: resample them and add the divisors".** The two-level bootstrap is the
rule and the two divisors are reported beside it. Registered the same day as amendment item 55, with `bootstrap_level`
added as a fifteenth entry of `configs/registered_rules.json`, value `seed_and_row`, on the precedent of
`stoichiometric_demand_yield_relations` of the same day; `tests/test_registration_matches_the_code.py` now asserts the
level beside the unit, and the caveat at line 221 is withdrawn in place.

**How it arose, read at source rather than taken from the November review.** Commit `d3e3fbdd`, 15 October 2026
16:59Z, "Remove the magnitude floor: the paired interval carries the decision", touched three files: 31 lines added to
`docs/preregistration.md`, 23 to `experiments/score_confirmatory.py`, one to `configs/head_choice.json`. It built the
floor half of the ruling (`--floor-rule none` became the default, `model_floors` returns minus infinity), added the
floors bullet carrying the two-level bootstrap and the two divisors as prose, and added the markdown sentence "the
effect sizes below carry the question of size". It changed neither the scorer's bootstrap nor its effect sizes, and it
did not edit line 221. So one commit took the ruling, built a third of it, wrote the rest down and left the old caveat
standing. Nothing caught it for six weeks because `registered_rules.json` had no entry for the level: `bootstrap_unit`
names what is resampled and not how many levels, so the suite passed either way. That is the gap item 55 (b) closes.

## What was built

First on branch `bootstrap-level-9-38` while the ruling was pending, with the default held at `row` so that no
registered value moved; the default is `seed_and_row` from item 55. **Landed on `main` at `2e30d5ce` on
24 December 2026 at 21:56Z**, read back off GitHub, the owner having waived his green-suite rule for the four
study-sheet stamps below ("Push it, you will fix the sheet after"). Main took five pushes during the testing, decision
9.189's carrier demand among them, which changes a registered rule of its own; the branch was rebased three times and
every conflict was in a generated page, resolved by regenerating rather than by hand.

- `experiments/score_confirmatory.py` takes `--bootstrap-level {row,seed_and_row}`. `row` is the default and is what
  the scorer does today; `seed_and_row` draws as many seed positions as there are seeds, with replacement, in each
  replicate, reusing the per-seed predictions with no retraining, as 9.38 registers.
- The seed draw is taken **only** under `seed_and_row`, so under the default the generator's stream is untouched and
  every number the scorer writes today is unchanged. Checked away from the scorer's imports: under `row` no seed draw
  is taken at all, and under `seed_and_row` the drawn positions index into `arguments.seeds` (checked with seeds 11,
  22, 33, 44, 55, so an index-as-seed mistake would show).
- The level is written into `lockbox_scores.json` and stated in the markdown, in both directions, because it decides
  the interval.
- The module docstring records the contradiction and that the default is held at `row` pending the ruling.
- Three tests in `tests/test_mutants_score_confirmatory.py`: that the default averages the seeds and collapses every
  interval on the one-group synthetic lockbox; that `seed_and_row` reproduces draw by draw, with the order of the two
  draws inside a replicate checked and the point estimate still the plain mean over the five seeds; and that the level,
  not the unit, is what gives the interval width when the seeds disagree.

**The suite was not run.** This session has no install ruling, and `tests/test_mutants_score_confirmatory.py` imports
scikit-learn, which is not in the container. The three new tests are unexecuted.

## What is owed

- **Four lines of the study sheet, which are the owner's to write.** The suite was run on 24 December 2026 with the
  owner's install ruling: **3,741 passed, 58 skipped, 4 failed** before the last rebase and 3,739 passed, 58 skipped
  after it, the four failures being
  `tests/test_study_sheet_diagrams_current.py`. They are the stamp mechanism working: three diagrams and one passage
  depict the bootstrap or the registered rules and were checked before this change. Each needs a line about the seeds
  before it can honestly be stamped:
  - `2d0e94ac-2bbc`, "How the model is fit and tested", panel `score-b`: "Paired bootstrap over leakage groups, 4,000
    resamples, the same rows for every model; one-sided p".
  - `64d7b2e6-81e2`, "Seven stages, as decided", panel `score-b`: "Mean over folds; bootstrap over groups, 0.05, no
    floor, 4,000".
  - `d282955a-f81a`, "From perturbation to symptom score in seven stages", panels `score-a` and `score-b`: "1/7 held
    out; paired bootstrap over leakage groups", "One-sided 0.05, no floor, 4,000 resamples".
  - `mtp7zsmsxgy.1602`, "the registered model (lead and table .1944)": the table needs a `bootstrap_level` row beside
    `bootstrap_unit` / `num_bootstrap`.
  Four others were checked one by one and stamped again, because none of them depicts the level or the rule count: the
  two robustness-and-exploratory-arms diagrams, "arms cannot change the verdict" and "lockbox touched once" (the
  SCORED marker and decision 1.1, neither touched here).
- **A staleness that predates this change:** the study sheet's lead at line 659 reads "Thirteen rules ... sixteen
  amendments", while `origin/main` carried fourteen and seventeen before this change and fifteen and eighteen after.
  The count was already wrong; this makes it wrong by two.
- The diagram sources carrying those panels are in the repository and are a session's to write
  (`docs/study_sheet_figures/sources/`), but a source edit needs the PNG rendered again
  (`tests/test_study_sheet_copy_current.py` checks the figure against its source) and the document exported at a new
  revision, and the document is the owner's.
- A decision row, if the owner wants one. It is no longer needed to make the finding visible, since item 55 and the
  registered rule now carry it, but the draft is in `/mnt/project-files/bootstrap-level-9-38-2026-12-24/`.
- The owner's word on the two readings inside the shared divisor above, which are this session's. They change what the
  divisor is, not what any decision is, since neither version enters a decision.
- Nothing here touches amendment item 52 or decision 9.165, which settle the bootstrap's **unit** and are silent on its
  level. Item 52's `num_bootstrap` entry says "the same 4,000 resamples, the same groups for every model, seed and
  baseline", which presupposes every seed present in every resample, so it reads as having assumed the one-level form
  without recording that 9.38 says otherwise.

## CORRECTION, 25 December 2026: the four study-sheet lines were this session's, not the owner's

The section above says the four failing entries needed a change "in the owner's document" and left them for him,
and the push of 24 December went out on his waiver ("Push it, you will fix the sheet after"). **That was wrong, and
the waiver should never have been asked for.** `CLAUDE.md`, Documents, records his own words of 7 to 8 December 2026:
"You always redraw and restamp" — a study-sheet diagram is **always** redrawn and re-stamped to the built or ruled
fact, "never flagged for the owner, never left failing", and a correction that states only the built or registered
fact goes in directly, shown to him first "only if it's unclear". The three bootstrap panels and the
`bootstrap_level` table row each state a registered fact and were clear-cut, so they were this session's to write in
the same commit that landed the change, and the suite should never have been left red.

What this session relied on instead was the channel's note that the study sheet document is the owner's and a thread
writes only the diagram sources. That note is about adding or rewording what a diagram *says*, which the same
`CLAUDE.md` bullet still reserves to him; it does not reach a correction to the built fact, which that bullet
requires. The two were read as one rule and they are not.

The owner's own Claude Code session did the work at `b57f8d44` on 24 December 2026 at 22:37Z: the three sources
corrected to "over groups and seeds", the PNGs rendered again, the document exported at revision 302 and copied into
`docs/study_sheet.md`, the lead corrected to fifteen rules and nineteen amendments, the `bootstrap_level` row added to
the table, and the four entries stamped. It also recorded that the lead's rule count had been re-stamped three times
by commits that were themselves making it untrue.

Checked on `main` at `980bdd82` on 25 December 2026: the full suite is **3,747 passed, 58 skipped, nothing failed**,
and nothing on the study sheet is owed.
