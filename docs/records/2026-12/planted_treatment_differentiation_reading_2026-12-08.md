# Fable pass: reading the 7 December 2026 build of test 1 of decision 9.162

8 December 2026. Model: Fable (claude-fable-5-2). Worktree `fable-queue-1208` at commit `2961b5a5` (which holds the
build commit `17a27242`). This record follows the reading of 5 December 2026
(`docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-05.md`, "the 5 December reading" below) and
is read against it. The check's code, its page and its JSON are not changed by this pass. Unregistered record; the
session that asked for it checks, registers and commits it. This pass proposes and does not rule.

**Corrected on 8 December 2026 after the independent check**
(`planted_treatment_differentiation_reading_2026-12-08.check.md`; the fix pass ran on Fable, claude-fable-5-2). The
record had been read only by that check and is unregistered, so the corrections are made in place; section 10 lists
each one. **Corrected again on 8 December 2026 after the recheck**
(`planted_treatment_differentiation_reading_2026-12-08.recheck.md`; second fix pass, Fable, claude-fable-5-2): one
blocking finding and three minor ones, listed under "Round 2" in section 10.

**What every number here is measured on.** Synthetic worlds built by
`experiments/run_planted_treatment_differentiation.py` (World 2 of the growth check, a 600-node signed ring with
shortcuts, with symptoms and compounds added). Nothing here is measured on v5 or on any release of the project's
graph or labels: as the owner put it, test 1 "will only validate the method not the model". Four sources of numbers,
each named where it is used:

- **"the page"**: `docs/generated/planted_treatment_differentiation.md` and its JSON, "Generated ... on 2026-12-07 at
  commit f44c5045", world seeds 0 to 4, coupling kappa 1 and 4, ten worlds, 1,000 training and 1,000 test
  perturbations, 600 nodes, 179 s with four workers.
- **"seeds 5 to 9"**: this pass's run of the unchanged script through its own command line on 8 December 2026 at
  commit `2961b5a5`, ten worlds, 51 s with four workers, written into this record's folder (`seeds_5_to_9.json`,
  `seeds_5_to_9_page.md`, `seeds_5_to_9_run.log`). "Seeds 0 to 9" is the page's ten worlds and these ten together.
- **"the dose probe"**: `fix_probe.py` in this record's folder, run on 8 December 2026 at commit `2961b5a5`, which
  rebuilds the compounds of the twenty worlds of seeds 0 to 9 with the script's functions (no head fitted).
- **"seeds 10 to 14"**: the fix pass's run of the unchanged script through its own command line on 8 December 2026 at
  commit `2961b5a5`, ten worlds, 80 s with four workers (`seeds_10_to_14.json`, `seeds_10_to_14_page.md`,
  `seeds_10_to_14_run.log`), added after the independent check, which had run the same seeds itself. Neither the build
  nor the 5 December probe saw these seeds. "Seeds 0 to 14" is all thirty worlds.

The scripts and outputs are in `docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-08/`:
`json_tables.py` (outputs `json_tables_page_seeds_0_to_4.txt`, `json_tables_probe_seeds_5_to_9.txt`,
`json_tables_seeds_0_to_9.txt`), `extra_tables.py` (`extra_tables.txt`), `fix_probe.py` (`fix_probe.txt`,
`fix_probe.json`), and the fix pass's `fix_check.py` (`fix_check.txt`). No paper or web page was read; no licence is
relied on. A sentence that goes beyond a number is marked as inference. Cells are written "kappa 1 / kappa 4". Chance
for the mean own rank is 4.5 of 8; lower is better.

The owner's rulings this reading keeps to (row 9.162): "5.3: yes"; "a module-free prediction does as well as grown?!
or you're just suggesting that as a control? that's a good control"; "2 yes"; "1 yes"; "5.5: yes to both fixes";
"5.6 correct"; and the row's narrowing, that test 1 shows "that if relief works by opposing what induces, a model
fitted to `induces` alone carries what is needed to tell which class a compound is for, in synthetic worlds built on
that premise, with given classes; not that relief works that way, that the method finds the classes or that the
modules are what makes it work". Not ruled: "The construct weighting (`joint` or `mean_link`) and the opposition unit
(`activation_fall` or `logit`) stay open."

## 0. Short answers

1. **The build does what was ruled, and the page's numbers are borne out by its JSON.** All 680 stored cells were
   recomputed from the stored relief matrices and all 2,464 printed cells checked against the recomputation: none
   differs (section 5). No fault changes a number.
2. **Direction is now on the page.** Reversed-sign compounds are ranked last where the relievers are ranked first
   (planted model 8.00 / 8.00, true modules 8.00 / 7.97, grown 6.95 / 7.03), and the deliberately sign-blind
   derivation ranks a reliever and its reversed twin the same (grown 1.80 and 1.80 / 1.85 and 1.85). On grown modules
   the sign-blind derivation still has the better own rank on the relievers (1.80 / 1.85 against 2.05 / 1.98).
   What that supports is narrow. The sign-blind derivation's whole advantage comes from the grown arm's worst misses:
   18 of 160 classes over seeds 0 to 9 ranked fifth or worse, each with an own relief of at most 0.002. Of the other 24
   misses (ranks 2 to 4, own relief positive) it ranks the own compound first in 3, leaves 20 where they were and
   worsens 1; on seeds 10 to 14 it is ahead at kappa 1 only.
   Inference, as in the 5 December reading: that the cause of the worst misses is a wrong relative sign in the grown
   modules. No probe of the grown modules' signs has been run (section 1.1, point 4).
3. **The result survives a potency varied by 0.1 to 10.** Grown 2.20 / 2.10 (matched dose 2.05 / 1.98); planted model
   and true modules 1.02 to 1.10, where the planted truth itself gives 1.12 / 1.02. The range is mild: the truth still
   ranks the own compound first in 74 of 80 classes, so this arm tests little that the matched dose did not.
4. **The module-free comparator is ahead of the grown arm on the mean own rank at both couplings** (1.75 / 1.68
   against 2.05 / 1.98 on the page; 1.54 / 1.55 against 1.93 / 1.84 on seeds 0 to 9; the 5 December probe gave 1.56 /
   1.55 against 1.93 / 1.84, so the two agree). It is behind the true modules in 5 of 5 worlds at each coupling. On
   the number ranked first, the top-compound agreement and the regret of the first choice, the grown arm is level or
   slightly ahead at the matched dose. With potency varied these three are mixed: the module-free reading ranks more
   own compounds first at kappa 1 (25 against 24 of 40 on the page, 57 against 52 of 80 on seeds 0 to 9), the grown
   arm has the lower regret, and top agreement is split once seeds 10 to 14 are added.
   On the mean own rank the difference is not separable from zero at the matched dose with five or ten worlds a
   coupling (seeds 0 to 9: paired t p 0.064 / 0.113). On the potency-varied set it is, on the same twenty worlds (+0.54
   / +0.35, p 0.016 / 0.037, the module-free reading worse in no world), and over seeds 0 to 14 it is at the matched
   dose at kappa 1 (+0.46, p 0.004) and not at kappa 4 (+0.20, p 0.15). The p values are uncorrected and the mean own
   rank is one of five statistics. On the first-choice statistics no paired difference is separable in either
   direction (seeds 0 to 9: every paired t p above 0.19 for top agreement and regret; for the number ranked first the
   smallest is 0.18, potency varied at kappa 1, in the module-free reading's favour). The comparator licenses "the
   grown row is not evidence that the modules do the work", which "5.6 correct" already says; it does not license
   "modules do not help" (true modules do better) or "module-free is better than grown" (the first-choice statistics
   are mixed and none is separable either way, and the comparator cannot see dose; section 1.3).
5. **Both fixes work.** Seeds 5 and 8 now run; every one of 1,440 patterns in twenty worlds gets a dose, which is the
   first crossing; the page's description of the negative control matches what the control does.
6. **The two open choices.** The new rows separate the weightings more than the matched dose did, in `joint`'s
   favour (planted model, potency varied: 1.10 / 1.02 against 1.88 / 1.80), still only in worlds where one module
   makes one class. They separate the opposition units a little, in `activation_fall`'s favour on every statistic,
   by margins that are small and mixed between worlds. The reversed-sign rows cannot separate any reading from any
   other. One new caution about `joint`, from a single class on seed 8 (section 3.1).
7. **The session's choices** do not lean towards the method in any way this pass could find. Two things are unsaid on
   the page (the same potency factors are used at both couplings of a seed; the module-free reading cannot see
   dose). One choice is worth the owner's eye: the agreement statistic is shown for the primary reading only, so the
   page cannot be used to compare the readings on it (section 4).
8. **For the nosology plan**: test 1 now supports the row's narrowed sentence with direction and a potency check on
   the page, and with a comparator that keeps the claim from being read as a claim about modules. It still cannot
   show the premise, the finding of classes, or anything on v5 (section 7).

## 1. The added rows, one by one

Primary reading (`joint`/`activation_fall`) unless said. Cells are from the page (seeds 0 to 4), kappa 1 / kappa 4,
mean own rank over five worlds; "seeds 0 to 9" adds this pass's run.

### 1.1 Reversed-sign compounds and the sign-blind derivation ("2 yes")

**Added to show:** direction as well as targeting. The 5 December reading found that the relievers alone show only
that the fitted links connect the right modules to the right constructs, because a derivation that ignores the sign
of a compound's effect ranks them first just as well.

| row | relievers | reversed-sign | negative control |
|---|---|---|---|
| planted truth | 1.00 / 1.00 | 8.00 / 8.00 | 4.65 / 4.85 |
| planted model, as built | 1.00 / 1.00 | 8.00 / 8.00 | 4.62 / 4.72 |
| planted model, sign-blind | 1.00 / 1.02 | 1.00 / 1.02 | 4.62 / 4.70 |
| true modules, as built | 1.00 / 1.02 | 8.00 / 7.97 | 4.55 / 4.45 |
| true modules, sign-blind | 1.00 / 1.05 | 1.00 / 1.05 | 4.55 / 4.47 |
| grown, as built | 2.05 / 1.98 | 6.95 / 7.03 | 4.70 / 5.03 |
| grown, sign-blind | 1.80 / 1.85 | 1.80 / 1.85 | 4.72 / 5.05 |
| module-free | 1.75 / 1.68 | 7.25 / 7.33 | 4.70 / 4.72 |

What the cells show:

1. **The derivation as built reads direction; the broken one does not.** As built, the reversed-sign compounds are
   last or near last in every arm; sign-blind, they are ranked exactly as the relievers are. So the pair of sets now
   distinguishes a method that reads "opposes" from one that reads "touches", which the page of 5 December could not.
2. **The reversed set is the relievers' mirror and adds no second test of the fit.** In every derived row and in the
   module-free reading the stored relief of a reversed compound is minus the reliever's to rounding (largest
   difference 3e-16), and the own rank is 9 minus the reliever's in 80 of 80 classes of every row
   (`json_tables_page_seeds_0_to_4.txt`, section 2; 160 of 160 on seeds 0 to 9). The 5 December reading said this
   would be so (the field is linear in the sources, the scaled response and both opposition units are odd). What
   the pair adds is the contrast between the two derivations, not new information about the head.
3. **The page's p for the reversed set is one-sided towards low ranks and reads 1 by design.** Direction is read from
   the rank. The upper tail, which this pass computed, is at or below 0.05 in every world of every row as built, of the
   planted truth and of the module-free reading (largest exact p 0.011, the grown arm at kappa 1; 0.0004 for the
   module-free reading). For the three sign-blind rows it is 1, or within 0.01 of 1, by construction: they rank the
   reversed compounds as they rank the relievers (`extra_tables.txt`, section 3; `fix_check.txt`, section C).
4. **On grown modules the sign-blind derivation ranks the relievers better than the derivation as built**: 1.80 / 1.85
   against 2.05 / 1.98 on the page, 1.59 / 1.66 against 1.93 / 1.84 on seeds 0 to 9 (the 5 December probe: the same
   four figures). Per world over seeds 0 to 9 the built derivation is worse in 6, equal in 3 and better in 1 of 10 at
   kappa 1, and worse in 5, equal in 2, better in 3 at kappa 4. On seeds 0 to 9 the built derivation ranks the own
   reliever last in 9 of 160 classes, each with an own relief at or below zero, and fifth or worse in 18, each with
   an own relief of at most 0.002 where the largest in the same worlds is about 0.3 (computed from the two JSONs;
   on the page alone 5 last and 10 fifth or worse, of 80).
   What these counts support, and what they do not (`fix_check.txt`, section B; seeds 0 to 9, 160 classes). The
   sign-blind derivation's whole net gain (41 rank units) comes from the 18 classes ranked fifth or worse (+45; over
   the other 142 it loses 4). The nine ranked last get sign-blind ranks 1, 1, 2, 2, 4, 4, 5, 5, 5. Of the 42 classes
   the built derivation does not rank first, 24 are at ranks 2 to 4 with a positive own relief; the sign-blind
   derivation ranks the own compound first in 5 of the 42 and loses 7 of the 118 the built one had first. Against the
   true modules (1.00 / 1.02) it closes 0.34 of the grown arm's shortfall of 0.93 at kappa 1 and 0.17 of 0.81 at kappa
   4 (0.3375 of 0.9250 and 0.1750 of 0.8125), 36% and 22%. On seeds 10 to 14 it is ahead at kappa 1 (1.62 against 2.15)
   and behind at kappa 4 (1.50 against
   1.43). So the grown arm's worst misses, about one class in nine, are sign misses in this sense: reading the sign
   turns the own compound's relief to zero or below. Most of its misses are not of that kind.
   Inference, as on 5 December, and shown by no number here: that in those classes the grown modules carry the
   reliever's sources with the wrong relative sign, or with no link to the construct. No probe of the grown modules'
   member signs was run; question 6 (a) proposes it.
5. **New in this pass: the agreement statistic separates the two derivations even on the relievers alone, where the
   modules are right.** The sign-blind derivation's Spearman correlation with the planted truth is 0.56 / 0.67 on the
   planted model and 0.58 / 0.64 on true modules, against 0.88 / 0.91 and 0.84 / 0.83 as built, lower in every world
   of ten; on grown modules the gap nearly closes (0.49 / 0.57 against 0.53 / 0.66, lower in 3 of 5 worlds at each
   coupling; `extra_tables.txt`, section 4). The page does not print this cell (its agreement table has no sign-blind
   row); it is in the JSON.

What the pair does not show: that the *grown* arm reads direction reliably. Its reversed-sign rank (6.95 / 7.03) is
the mirror of its reliever rank, misses included: in the classes it misses, it calls the reversed compound a
reliever.

### 1.2 The potency-varied set ("5.3: yes")

**Added to show:** that the result does not rest on every reliever being given at the dose matched to its module,
and to let the readings separate; agreement with the planted truth is reported because at unequal doses the own
compound need not be the truth's first.

| row | matched: own rank | matched: Spearman | matched: top is the truth's | varied: own rank | varied: Spearman | varied: top is the truth's |
|---|---|---|---|---|---|---|
| planted truth | 1.00 / 1.00 | 1 | 1 | 1.12 / 1.02 | 1 | 1 |
| planted model | 1.00 / 1.00 | 0.88 / 0.91 | 1.00 / 1.00 | 1.10 / 1.02 | 0.87 / 0.90 | 0.97 / 1.00 |
| true modules | 1.00 / 1.02 | 0.84 / 0.83 | 1.00 / 0.97 | 1.10 / 1.05 | 0.85 / 0.80 | 0.97 / 0.97 |
| grown | 2.05 / 1.98 | 0.53 / 0.66 | 0.68 / 0.70 | 2.20 / 2.10 | 0.51 / 0.66 | 0.68 / 0.65 |
| module-free | 1.75 / 1.68 | 0.72 / 0.69 | 0.62 / 0.62 | 1.73 / 1.68 | 0.65 / 0.64 | 0.55 / 0.62 |

What the cells show:

1. **The differentiation survives.** Every arm keeps its own rank within 0.15 of the matched dose's, every world
   stays below its 5% point (5 of 5 in every row at both couplings), and the top-compound agreement and the Spearman
   correlation barely move.
2. **Own rank against agreement.** On the planted model and the true modules the two tell the same story: where the
   own rank rises above 1 (1.10) it is because the truth's does too (1.12), and the top compound is the truth's in
   0.97 to 1.00 of classes. On the grown arm the own rank (2.20 / 2.10) and the top-compound share (0.68 / 0.65) say
   the same thing as at the matched dose: about two thirds of classes right. The own rank is therefore still a fair
   summary at this range, and the agreement columns confirm rather than correct it.
3. **The range is mild, which is what was ruled and what the 5 December reading intended** ("where the truth is
   still own-first"). The planted truth does not rank the own compound first in 5 of 40 classes at kappa 1 and 1 of
   40 at kappa 4, each time second, each time a compound at a factor of 0.53 or less
   (`json_tables_page_seeds_0_to_4.txt`, section 4). In five of those six classes the derivation on the planted
   model follows the truth (ranks the own compound second). So the potency arm tests the method on six cells where
   "own first" and "the truth" part, and on 74 where they do not.
4. **The factor is a potency in the plain sense within this range.** The planted value of a module is not monotone
   in the dose (section 2.1), so a larger dose could in principle be a weaker compound. The dose probe finds it is
   not so here: over seeds 0 to 9, no compound at a factor above 1 has a weaker planted drive on its own module than
   at the matched dose, none raises its own module, and the own drive runs from -0.34 to -24 logits where the matched
   dose gives -2.94 (`fix_probe.txt`, section C).
5. **The module-free reading does not see dose.** Its own rank is unchanged (1.75 to 1.73, 1.68 to 1.68; the
   per-class rank lists are identical in all five worlds at kappa 4) because it reads the cosine of fields, which is
   free of scale: the module-free relief of a compound for its own class changes by a factor of 0.95 to 1.17 while
   its dose changes by 0.11 to 8.6 (`json_tables_page_seeds_0_to_4.txt`, section 3). Its Spearman correlation falls
   (0.72 to 0.65, 0.69 to 0.64) because the truth moved and it did not. In the six classes where the truth puts the
   own compound second, it ranks the own compound first in three. Inference: at a range where potency decided more
   classes, the module-free reading would fall behind any reading that sees dose; the ruled range does not reach
   there.
6. **Outside the page (seed 8, kappa 4): one class where the truth ranks the own compound last and every derived arm
   ranks it first.** Section 3.1 reads it, because it bears on the weighting.

### 1.3 The module-free reading ("that's a good control")

**Added to show:** whether the differentiation needs modules at all; the comparator test 1 lacked.

| row | own rank, matched | ranked first of 8 | Spearman | top is the truth's | own rank, varied |
|---|---|---|---|---|---|
| planted model | 1.00 / 1.00 | 8.0 / 8.0 | 0.88 / 0.91 | 1.00 / 1.00 | 1.10 / 1.02 |
| true modules | 1.00 / 1.02 | 8.0 / 7.8 | 0.84 / 0.83 | 1.00 / 0.97 | 1.10 / 1.05 |
| grown | 2.05 / 1.98 | 5.4 / 5.6 | 0.53 / 0.66 | 0.68 / 0.70 | 2.20 / 2.10 |
| module-free | 1.75 / 1.68 | 5.0 / 5.0 | 0.72 / 0.69 | 0.62 / 0.62 | 1.73 / 1.68 |

Do the page and the 5 December probe agree? Yes. The probe gave the module-free reading 1.56 / 1.55 and the grown
arm 1.93 / 1.84 on seeds 0 to 9. The built page gives 1.75 / 1.68 and 2.05 / 1.98 on seeds 0 to 4; this pass's run
of the built script on seeds 5 to 9 gives 1.32 / 1.43 and 1.80 / 1.70; together, seeds 0 to 9, 1.54 / 1.55 and 1.93
/ 1.84. World by world, the built script's module-free rank lists are the probe's in 18 of the 20 worlds
(compared against `world_probe.json` of the 5 December folder); the two that differ are the two where the probe had
to redraw a refused pattern and the built script now doses the original pattern at its first crossing (seed 5,
kappa 1, the relievers: 1.25 now, 1.50 in the probe, which is the 0.02; seed 8, kappa 4, the control only; section
2.1). The gap, grown minus module-free, is +0.30 / +0.30 on the page and +0.39 / +0.29 on seeds 0 to 9.

What the cells show, per statistic (`extra_tables.txt`, sections 1 and 2):

- **Mean own rank: module-free ahead of grown; separably with potency varied, not at the matched dose on seeds 0 to
  9.** At the matched dose, per world on the page it is better in 2, equal in 2, worse in 1 at kappa 1 and better in 2,
  equal in 1, worse in 2 at kappa 4 (paired t, p 0.32 and 0.40). On seeds 0 to 9: better in 5 / 6, equal in 2 / 1,
  worse in 3 / 3 of ten (paired t p 0.064 / 0.113; Wilcoxon 0.10 / 0.07). On the potency-varied set it is never worse
  in the twenty worlds of seeds 0 to 9: +0.54 / +0.35, better in 6 / 7, equal in 4 / 3, paired t p 0.016 / 0.037,
  Wilcoxon 0.031 / 0.016 (on the page's five worlds alone, p 0.17 / 0.20). With seeds 10 to 14 added (grown 2.15 / 1.43
  and module-free 1.55 / 1.40 at the matched dose; 2.17 / 1.62 and 1.62 / 1.40 with potency varied), over fifteen
  worlds a coupling: matched dose +0.46 (paired t p 0.004, Wilcoxon 0.010; better in 10, equal in 2, worse in 3) at
  kappa 1 and +0.20 (p 0.15, 0.11) at kappa 4; potency varied +0.54 (p 0.002) and +0.31 (p 0.017). Every p is
  uncorrected, and this is one of five statistics (`fix_check.txt`, section A).
- **Spearman with the truth: module-free ahead** (0.72 / 0.69 against 0.53 / 0.66).
- **Ranked first, top-compound agreement, regret of the first choice: grown level or ahead at the matched dose; mixed
  with potency varied.** On the page, ranked first 27 / 28 of 40 against 25 / 25 (potency varied 24 / 25 against 25 /
  25, the module-free reading one ahead at kappa 1); top compound is the truth's 0.68 / 0.70 against 0.62 / 0.62;
  regret (the truth's best
  relief of a class minus the truth's relief by the row's first choice, mean over classes; the truth's best averages
  0.35) 0.101 / 0.097 against 0.124 / 0.127 at the matched dose and 0.050 / 0.067 against 0.089 / 0.085 with potency
  varied. Regret is this pass's statistic, not the page's.
  None of these differences is near separable over more worlds, in either direction. Seeds 0 to 9, grown against
  module-free: ranked first 58 / 60 against 57 / 54 of 80 (potency varied 52 / 55 against 57 / 54: at kappa 1 the
  module-free reading is ahead, better in 5 worlds, equal in 3, worse in 2, paired t p 0.177, Wilcoxon 0.25; at kappa
  4 p 0.81); top compound is the truth's 0.72 / 0.75 against 0.71 / 0.68 (potency varied 0.70 /
  0.69 against 0.66 / 0.68); regret 0.087 / 0.089 against 0.096 / 0.108 (potency varied 0.053 / 0.072 against 0.063 /
  0.076); every paired t p for top agreement and regret is above 0.19. Seeds 0 to 14: ranked first 86 / 93 against 85
  / 84 of 120 (potency varied 78 / 82 against 83 / 84, the module-free reading ahead at both couplings, p 0.35 / 0.65);
  top
  compound 0.72 / 0.78 against 0.71 / 0.70 (potency varied 0.69 / 0.69 against 0.66 / 0.71); regret 0.092 / 0.076
  against 0.098 / 0.098 (potency varied 0.062 / 0.066 against 0.076 / 0.067); every p above 0.09 for all three. On
  seeds 10 to 14 alone, with potency varied at kappa 4, all three favour the module-free reading: ranked first 27
  against 30 of 40 and top compound 0.70 against 0.78 (paired t p 0.070 for each, five worlds), regret 0.053 against
  0.049 (p 0.80). At the matched dose the number ranked first and the top-compound agreement coincide world by world;
  with potency varied they do not. The one paired difference below
  0.05 is on the page's five worlds, in the grown arm's favour: regret with potency varied at kappa 1, lower in 5 of 5
  (p 0.041), which over seeds 0 to 9 is 0.053 against 0.063 (p 0.47) (`fix_check.txt`, section A2; the paired
  tests for the number ranked first are in `fix2_check.txt`, section A).
- **Why the two orderings differ.** On the page at the matched dose the grown arm is first more often and is badly
  wrong more often: its own
  compound is ranked last in 3 / 2 classes of 40 and fifth or worse in 5 / 5, the module-free reading's never last
  and fifth or worse in 2 / 1. The mean rank punishes a last place; the first-choice statistics do not. The grown
  arm's last places are the sign misses of section 1.1, point 4.
- **True modules beat the module-free reading in every world on the page** (own rank lower in 5 of 5 at each
  coupling, by 0.75 / 0.65) and in 9 of 10 at each coupling on seeds 0 to 9 (paired t p 0.009 / 0.003).

**What the comparator licenses.**

1. That the grown row's differentiation can be had from the same fields and labels with no modules and no head. So
   the grown row is not evidence that the modules are what tells treatments apart. This is the clause "5.6 correct"
   already holds ("not ... that the modules are what makes it work"); the page now carries the number behind it.
2. That correct modules would add something: with the planted members and signs, the same derivation is ahead of
   the comparator in every world on the page. Inference: in these worlds the shortfall of the grown arm lies in the
   growth, not in the derivation and not in a ceiling set by the data. What in the growth is not probed: the sign
   misses of section 1.1, point 4, are the worst classes and account for 36% / 22% of the shortfall in mean own rank
   against the true modules over seeds 0 to 9, not for most of it.

**What it does not license.**

1. "Module-free is better than grown". The lead is on two statistics of five, the mean own rank and the rank
   correlation. On the mean own rank it is separable from zero with potency varied (seeds 0 to 9) and, at the matched
   dose, at kappa 1 once fifteen worlds are run; at the matched dose at kappa 4 it is not, at five, ten or fifteen
   worlds. What stands against the sentence is not a lack of separation but two other things. The three first-choice
   statistics are mixed. At the matched dose the grown arm is level or ahead on all three in every set of seeds. With
   potency varied the module-free reading is ahead on the number ranked first (57 against 52 of 80 at kappa 1 over
   seeds 0 to 9, with 54 against 55 at kappa 4; 83 / 84 against 78 / 82 of 120 over seeds 0 to 14), the grown arm has
   the lower regret over seeds 0 to 9 and 0 to 14, and top agreement is split (the grown arm ahead over seeds 0 to 9;
   over seeds 0 to 14 ahead at kappa 1 and behind at kappa 4, 0.69 against 0.71); on seeds 10 to 14 with potency
   varied at kappa 4 all three favour the module-free reading. No first-choice difference is separable in either
   direction over seeds 0 to 9 or 0 to 14 (smallest paired t p 0.177 and 0.095, uncorrected). So on the first choice
   neither reading is shown to be the better, and which is "better" overall depends on whether a last place or a first
   choice is counted, and at which dose. And
   the comparator cannot see dose (section 1.2, point 5). Inference: its lead is clearest on the potency-varied set
   because the grown arm moves there (1.93 / 1.84 to 2.06 / 1.91 over seeds 0 to 9) and the comparator barely does
   (1.54 / 1.55 to 1.52 / 1.56), at a range too mild for dose to decide many classes; at a wider range that blindness
   would count against it. What can be said: on the mean own rank the module-free reading is ahead of this growth arm
   in these worlds.
2. "Modules do not help" or "modules cannot help": one untuned comparator against one growth arm run without
   pruning, in worlds where every compound's field is exact and every reliever is close to the mirror of a field
   the training set could contain. The comparator also keeps every training perturbation at hand when it reads a
   compound and yields no classes, so it is a control on the relief reading, not an alternative nosology.
3. Anything about the real graph. A module-free reading there would rest on predicted fields with errors and on
   compounds whose doses differ by orders of magnitude, which this form cannot see (section 1.2, point 5).

**The negative control beside the comparator.** One module-free control world on the page is below its 5% point
(kappa 1, seed 0, mean own rank 3.12, exact p 0.0045), which is why the page's primary table reads "1 of 5" in that
row. The planted truth on the same control compounds gives 3.50 (p 0.12) and the grown arm 3.25 (p 0.066): it is
that world's draw of control compounds, shared by every row. Over every row and reading, 2 of 170 control cells on
the page and 7 of 340 on seeds 0 to 9 are at p <= 0.05 (`json_tables_seeds_0_to_9.txt`, section 5; the cells of a
world are not independent), and 2 of 170 on seeds 10 to 14 (`fix_check.txt`, section F). The control is at chance, as
before.

## 2. The two fixes ("1 yes"; "5.5: yes to both fixes")

### 2.1 The dose search from zero

**Seeds 5 and 8 run.** `PYTHONPATH=. python experiments/run_planted_treatment_differentiation.py --seeds 5 6 7 8 9
--workers 4`, with the two outputs redirected into this record's folder, finished all ten worlds in 51 s
(`seeds_5_to_9_run.log`). Before 7 December the run stopped at seed 5, kappa 1 and at seed 8, kappa 4.

**What the dose probe adds** (`fix_probe.txt`, sections A and B; seeds 0 to 9, both couplings):

- All 160 reliever patterns and all 1,280 control patterns are given a dose. The calibration of before 7 December
  would have refused exactly two of them: the reliever of module 0 at seed 5, kappa 1, and one control pattern on
  module 0 at seed 8, kappa 4. These are the two the 5 December reading named.
- The dose returned is the first crossing: it equals the first crossing found on a grid ten times finer than the
  script's (relative gap 0 for all 1,440 patterns), and no pattern crosses the target downwards more than once on
  the grid. The limit the function's docstring states (a dip below the target and back between two grid points
  would not be seen) was not met in these worlds.
- At the matched dose every reliever's planted drive on its own module is beta = -2.944 to within 5.3e-15, as the
  5 December reading found for the worlds it could run.
- A planted value that rises somewhere along the dose axis is the rule, not the exception: 61 / 59 of 80 reliever
  patterns and 515 / 482 of 640 control patterns. The 5 December reading had measured it on one pattern.
- On seeds 0 to 4 the fix changes nothing (the probe of 5 December reproduced those worlds with the old search, and
  the page's grown, true-module and planted cells of the matched dose are the 5 December page's: 2.05 / 1.98,
  1.00 / 1.02, 1.00 / 1.00).

### 2.2 The negative control's description

The page now says of `every_module_equally` that "every compound is built the same way on every module and none for
a class, so no compound belongs to one class more than another", that "the planted drive each gives a module is not
equal, since each module's sources reach the others", and, under "What the rows establish", that it "cannot fail for
a faulty derivation". The sentence "in which no differentiation exists" is gone. The section "The negative control's
planted drive" prints what the control does:

| kappa | smallest planted drive | largest | sd across the modules within a compound | each module's sources alone |
|---|---|---|---|---|
| 1 | -9.1 | -1.3 | 0.534 | -2.944 |
| 4 | -5.35 | 3.19 | 0.375 | -2.944 |

These are the page's cells and they are what its JSON holds (recomputed; section 5). The extremes are the ones the 5
December reading measured over seeds 0 to 9 (-9.1 to -1.3; -5.35 to +3.19): they fall in seeds 0 to 4, and seeds 5
to 9 alone give -4.68 to -1.99 and -4.83 to +1.99. The description matches the control. The control still cannot
catch a faulty method, which the page now says in so many words; the pair of section 1.1 is the control that can.

## 3. The two open choices, on the new page

Neither is ruled. The page's "Every reading" table gives the own rank of each reading; the agreement statistics of
the readings other than the primary are in the JSON and not on the page, and are quoted here from
`json_tables_page_seeds_0_to_4.txt`, section 4 (regret from `extra_tables.txt`, section 1). Cells: kappa 1 / kappa 4,
page seeds.

### 3.1 The construct weighting: `joint` or `mean_link` (both with `activation_fall`)

| arm, compound set | own rank: `joint` | `mean_link` | top is the truth's: `joint` | `mean_link` | Spearman: `joint` | `mean_link` |
|---|---|---|---|---|---|---|
| planted model, matched | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 0.88 / 0.91 | 0.84 / 0.88 |
| planted model, potency varied | 1.10 / 1.02 | 1.88 / 1.80 | 0.97 / 1.00 | 0.70 / 0.70 | 0.87 / 0.90 | 0.81 / 0.83 |
| true modules, matched | 1.00 / 1.02 | 1.15 / 1.62 | 1.00 / 0.97 | 0.90 / 0.72 | 0.84 / 0.83 | 0.80 / 0.70 |
| true modules, potency varied | 1.10 / 1.05 | 1.93 / 2.60 | 0.97 / 0.97 | 0.75 / 0.40 | 0.85 / 0.80 | 0.79 / 0.61 |
| grown, matched | 2.05 / 1.98 | 3.00 / 2.80 | 0.68 / 0.70 | 0.40 / 0.45 | 0.53 / 0.66 | 0.43 / 0.51 |
| grown, potency varied | 2.20 / 2.10 | 3.17 / 3.25 | 0.68 / 0.65 | 0.35 / 0.30 | 0.51 / 0.66 | 0.49 / 0.47 |
| grown, reversed-sign | 6.95 / 7.03 | 6.00 / 6.20 | | | | |

**Do the new rows read differently under the two?** Yes, and more than the matched dose did.

- **The potency-varied row separates them on the planted model itself.** At the matched dose both give 1.00 there;
  with potency varied `mean_link` gives 1.88 / 1.80 where the planted truth gives 1.12 / 1.02 and `joint` 1.10 /
  1.02, and its first choice is the truth's in 0.70 of classes against 0.97 / 1.00. That is the method's ceiling
  arm, with the planted links and drives, so it is the weighting and nothing else. `joint` has the better own rank
  in 5 of 5 worlds in every arm of the potency-varied set and on the grown arm at the matched dose, and is worse in
  no world of any arm (on true modules at the matched dose it is better in 3 and 4 of 5 and equal in the rest). The 5
  December probe found the same on its own draw (1.77 / 1.86 against 1.04 / 1.04); the page now carries it.
- **The reversed-sign row cannot separate them, or any two readings.** It is the relievers' mirror under every
  reading (section 1.1), so its cells are 9 minus the relievers'.
- **On the grown arm at kappa 1 the two weightings agree with the truth about equally in rank correlation** (0.51
  against 0.49, `joint` higher in 2 of 5 worlds), while `joint` is far ahead on the own rank and the first choice.
  The Spearman statistic is the weakest of the three for this purpose (section 4, choice 7).

**Does recommendation 1 of 5 December stand?** ("`joint` as the working choice, not yet a ruling", to be confirmed
"on a world that could favour `mean_link`: classes made by two modules, and constructs that are not one module's
whole symptom set".) It stands, and both halves are untouched by the build:

- *Strengthened within these worlds.* The evidence that was in the probe is on the registered page, and includes
  the ceiling arm.
- *Not strengthened where it was weak.* Every world on the page still has one module per class and a construct that
  is that module's whole symptom set, "the case it cannot lose" in the 5 December reading's words. No world that
  could favour `mean_link` has been built. The page does not say so: its list of what the run leaves out has eight
  items, and none is that every class is one module and every construct one module's whole symptom set (section 5,
  point 6).
- *One new caution, from one class.* On seed 8 at kappa 4 (this pass's run; not on the page), class 0's compound in
  the potency-varied set has a factor of 3.4. At that dose it drives its own module by -9.8 logits and also drives
  module 1, which shares a node with module 0, by +8.4 (`fix_probe.txt`, section D). Class 1's construct shares
  two of class 0's three symptoms. In the planted truth the compound makes a class-0 patient worse (relief -0.113,
  ranked last of eight): it shuts the half-active module and turns a resting one fully on, which induces two of the
  same three symptoms. The derivation on the planted model gives it +0.35 under `joint`/`activation_fall` (ranked
  first), +6.9 under `joint`/`logit` (first), +0.15 under `mean_link`/`activation_fall` (below two other compounds)
  and +3.8 under `mean_link`/`logit`. No reading gets the sign. Two things combine. `joint` discounts a module that
  induces two of three symptoms to 5.5% of the own module's weight, and it discounts the *harm* done through that
  module by the same factor as its relief. And the derivation treats every module as half active, so a module can
  rise by at most one half, where in the truth a resting module rises from 0.05 to nearly 1. Inference: the
  tolerance that makes `joint` win (a neighbour's reliever must be 18 times stronger to overtake) is the same
  property that makes it nearly blind to worsening through a partly overlapping module; `mean_link` sees more of
  it and still not enough. This is one class of 160 and no claim about frequency follows; it is a kind of error the
  matched dose could not show, and it does not need a two-module world to appear.

**Physiology** (CLAUDE.md, "The version closest to physiology is used"). As the 5 December reading said, neither
weighting is a physiological quantity; the physiological object is which modules are active in the patient, the
unbuilt inverse step of 9.131 (c). Whichever is chosen is a stand-in, and the record of the choice would say why
the patient's state is not modelled.

**Options for the owner** (question 1):

- (a) Rule `joint` as the working weighting now, recorded with its three limits: the lead is established only where
  one module makes one class; it stands in for the unbuilt inverse step; it discounts harm through overlapping
  modules. For single-symptom constructs (test 3) the two rank identically, so test 3 is untouched either way.
- (b) Keep it open until a planted world with two-module classes, and constructs that are not one module's whole
  symptom set, is built and read (an engineering build and a Fable reading). `joint` stays the page's primary
  reading meanwhile, as now.
- (c) Keep it open and carry both weightings through test 2, where multi-symptom constructs occur on real data. The
  cost: if the weighting is then chosen on test 2's outcome, test 2 no longer tests it; the primary would have to be
  named before test 2 is scored.

### 3.2 The opposition unit: `activation_fall` or `logit` (both with `joint`)

| arm, compound set | own rank: `activation_fall` | `logit` | top is the truth's: `activation_fall` | `logit` | Spearman: `activation_fall` | `logit` | regret: `activation_fall` | `logit` |
|---|---|---|---|---|---|---|---|---|
| planted model, matched | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 0.88 / 0.91 | 0.88 / 0.92 | 0 / 0 | 0 / 0 |
| planted model, potency varied | 1.10 / 1.02 | 1.23 / 1.18 | 0.97 / 1.00 | 0.93 / 0.93 | 0.87 / 0.90 | 0.85 / 0.87 | 0 / 0 | 0.006 / 0.009 |
| true modules, matched | 1.00 / 1.02 | 1.00 / 1.05 | 1.00 / 0.97 | 1.00 / 0.97 | 0.84 / 0.83 | 0.84 / 0.84 | 0 / 0.009 | 0 / 0.009 |
| true modules, potency varied | 1.10 / 1.05 | 1.23 / 1.10 | 0.97 / 0.97 | 0.90 / 0.93 | 0.85 / 0.80 | 0.83 / 0.78 | 0 / 0.010 | 0.011 / 0.022 |
| grown, matched | 2.05 / 1.98 | 2.15 / 1.98 | 0.68 / 0.70 | 0.65 / 0.70 | 0.53 / 0.66 | 0.51 / 0.65 | 0.101 / 0.097 | 0.110 / 0.097 |
| grown, potency varied | 2.20 / 2.10 | 2.40 / 2.10 | 0.68 / 0.65 | 0.50 / 0.65 | 0.51 / 0.66 | 0.46 / 0.64 | 0.050 / 0.067 | 0.101 / 0.067 |

**Do the new rows read differently under the two?** A little, in one direction.

- At the matched dose they are still indistinguishable, as on 5 December. The small differences go both ways: on the
  planted model `logit` has the higher Spearman correlation, by 0.006 / 0.012 (0.879 / 0.908 against 0.885 / 0.920); on
  true modules `activation_fall` has the better own rank at kappa 4 (1.02 against 1.05) and the two Spearman
  correlations are 0.842 / 0.832 against 0.836 / 0.837; on grown modules `activation_fall` is level or ahead
  (`fix_check.txt`, section D).
- With potency varied, `activation_fall` is level with or ahead of `logit` in every cell of the table. On the
  planted model its own rank (1.10 / 1.02) is the truth's (1.12 / 1.02) and `logit`'s (1.23 / 1.18) is not: `logit`
  lets a strong compound win a class it only touches.
- The margins are small and not uniform across worlds: the Spearman difference is +0.01 to +0.05 and
  `activation_fall` has the higher one in 2 to 4 of 5 worlds depending on the arm; its own rank is better or equal
  in every world of every arm except one world of the grown arm at kappa 4. On seeds 0 to 9 the direction is the
  same and the sizes smaller (own rank lower by 0.03 to 0.14; Spearman difference -0.001 to +0.018).
- With `mean_link` the gap is wider (planted model, potency varied: 1.88 / 1.80 against 2.50 / 2.40).
- The reversed-sign rows cannot separate them (the mirror again).

**Does recommendation 2 of 5 December stand?** ("`activation_fall`, with `logit` kept as a reported second
reading.") It stands, mildly strengthened: the page now shows the direction the probe showed. It is not strongly
strengthened, for two reasons that are both in the 5 December reading. The stronger evidence was at doses the page
does not run (every dose times 100, and a training source's size, where the Spearman correlations were 0.82 to 0.88
against 0.65 to 0.73); within 0.1 to 10 the own drives run from -0.3 to -24 logits and only the compounds above the
matched dose reach the range where the two units part. And the planted truth is itself "a half-active module under
a sigmoid", so agreement with it favours `activation_fall` by construction; the worlds cannot test the half-active
convention. The seed 8 class of section 3.1 shows the convention also has a cost on the harm side under either unit.

**Physiology.** A bounded effect is nearer physiology than an unbounded linear one; the half-active starting point
is a convention, not a measurement (the 5 December reading, section 3.2; nothing here changes it).

**Options for the owner** (question 2):

- (a) Rule `activation_fall` as the opposition unit, `logit` reported beside it, recorded with the convention it
  rests on and the fact that the planted truth shares it.
- (b) Keep it open; the page keeps `activation_fall` as its primary reading and reports both, as now.
- (c) Before ruling, widen what the page runs so that the page itself carries the evidence the 5 December probe had:
  a second potency set (the probe used a factor of 0.01 to 100) or a set at a training source's size, with the
  agreement statistics printed for every reading. This needs the owner's word because the range of 0.1 to 10 was
  ruled ("5.3: yes").

## 4. The session's own choices ("Choices the session made")

The page lists nine. The three the brief names first, then the rest.

1. **The potency factor is drawn log-uniformly from [0.1, 10], on a stream of the script's own.** Lean: none found.
   The draw is symmetric in the logarithm about the matched dose (on the page: 80 factors, 0.114 to 8.55, median
   0.53, 20 below 0.2 and 14 above 5), and the dose probe shows a larger factor is always a stronger compound on its
   own module here. The page's numbers are close to the probe's different draw (grown, seeds 0 to 9: 2.06 / 1.91
   now, 2.02 / 1.82 in the probe). One thing the page does not say: the stream is seeded by the world's seed alone,
   so the two couplings of a seed get the same eight factors (40 distinct factors on the page, not 80), as they get
   the same symptom placement and reliever patterns. The two couplings are paired worlds, not independent ones; the
   page pools within a coupling only, so no number is wrong. Wants a ruling: no. A sentence on the page would do
   (question 4).
2. **The form of the module-free reading** (the 5 December probe's: minus the sum over training perturbations of
   the cosine of the compound's scaled field with the perturbation's, times the perturbation's centred mean label
   over the construct). Lean: a comparator leans towards the method when it is weak, and this one is ahead of the
   grown arm on the mean own rank, so it is not a straw man. It reproduces the probe's rank lists in 18 of 20 worlds
   (section 1.3). Two properties the page does not state: it is free of scale, so it cannot see dose (section 1.2),
   and it needs the training perturbations at hand whenever it reads a compound. Being untuned cuts both ways: it
   was not tuned to beat the method, nor weakened to lose to it. Wants a ruling: its form does not, but whether it is
   frozen as it is and run beside tests 2 and 3 is the owner's (question 3).
3. **The agreement statistics** (the Spearman correlation over the eight compounds between a class's relief and the
   truth's, averaged over classes; the share of classes whose top compound is among the truth's top). Lean: none
   towards the method; the Spearman statistic is harsh on every row and blunt between rows. For a class, about five
   of the eight compounds have a planted-truth relief below 0.01 in size where the own compound's averages 0.35 (the
   median over the other seven is 0.007 at the matched dose; computed from the JSON), so most of the rank
   correlation is the ordering of near-zero spill, and even the derivation on the planted model reaches only 0.88 /
   0.91. The top-compound share is the more readable of the two. A statistic in the truth's own units (the regret
   of section 1.3) is not on the page. The page prints both statistics for the primary reading only. Wants a ruling:
   the owner's words are "5.3: yes", to the 5 December recommendation to "Report agreement with the planted truth (the
   Spearman correlation, or whether the top compound is the truth's) beside the own rank" (the page's wording of the
   ruling is "reported beside the own rank"). That names both statistics and chooses neither; adding every reading's
   agreement and a regret column is put as question 4.
4. **The sign-blind derivation** gives `derived_relief` minus the size of each drive under the primary reading. It
   is the probe's form and reproduces the probe's figures to two decimals (1.59 / 1.66 on seeds 0 to 9). No lean.
5. **World 2, the symptoms (3 of 12 per module, link 0.9, leak 0.05), the relievers and the control, the planted
   truth, the statistic and the primary reading** are the choices of the 5 December page. Section 2 of the 5
   December reading says which way each leans (towards the method: the truth is the method's premise, one class is
   one module is one construct, relievers built from the planted members at a dose found on the truth, eight
   candidates, an exact field). The build changes none of them, and none is repeated here. Two remarks the new rows
   add. Each compound set is ranked within itself, eight candidates at a time; the relievers, the potency-varied
   and the reversed-sign compounds are never ranked together, which would be a harder test (not run). And the
   planted truth's patient has the class's module half active and every other at rest, while the derivation treats
   every module as half active; the seed 8 class of section 3.1 is where that difference shows.

## 5. Faults

**No fault found changes a number, and none was found in the code read.** Nothing was fixed by this pass.

What was checked (`json_tables_page_seeds_0_to_4.txt`, sections 0 and 7):

- All 680 cells of the page's JSON (ten worlds; the planted truth, the module-free reading, and three arms under
  four readings and the sign-blind derivation; four compound sets) were recomputed from the stored relief matrices
  by this pass's own code: own ranks, mean rank, number ranked first, the exact p over all 40,320 assignments, the
  Spearman correlation and the top agreement against the stored planted truth. None differs.
- 2,464 printed cells of the page (the primary table, every per-class table, the direction table, the agreement
  table, the every-reading table) were parsed and compared with the recomputation. None is outside rounding.
- The 136 pooled cells: every pooled mean rank equals the recomputation; every pooled p is within 0.011 of an
  independent draw of 20,000 assignments by this pass (the script's own streams were not replayed).
- The negative-control drive table and the fit table match the JSON.
- The same checks on this pass's run of seeds 5 to 9: 680 cells and 2,464 printed cells, none differing.
- The check's tests pass at the worktree's commit (`tests/test_derived_relief.py` and
  `tests/test_planted_treatment_differentiation.py`, 47 passed).
- The wording the ruled fixes replaced ("opposes every module equally", "no differentiation exists", "recovers
  classes") survives in the script and the page only as dated history.

Not checked: the pooled p values to the digit (a different random stream); the script's tests line by line.

**What the page does not say, or says less than a reader needs.** None is a wrong number.

1. *The agreement of the readings other than the primary is not on the page.* The agreement table has the primary
   reading only and the every-reading table has the own rank only, so the question the potency arm was partly added
   for (do the readings separate, measured against the truth) can be answered only from the JSON, as section 3 does.
   The sign-blind derivation's agreement, the one cell that separates it from the built derivation without the
   reversed set (section 1.1, point 5), is likewise only in the JSON.
2. *The reversed-sign rows carry "pooled p 1" and "0 of 5 worlds with p <= 0.05".* The p is the lower tail, right
   for the relievers and uninformative for a set that should rank last; the caption says the truth ranks these
   compounds last but not that the p is not the test for them. A reader could take "p 1" as "no result".
3. *The same potency factors at both couplings of a seed* (section 4, choice 1) and *the module-free reading's
   blindness to dose* (choice 2) are not stated.
4. *"The method's ceiling"* (the page's description of the `planted` arm) holds for the own rank at the matched
   dose. With potency varied, a lower own rank than the truth's is a disagreement with the truth and not a better
   result: on seeds 5 to 9 at kappa 4 the `planted` arm gives 1.00 where the truth gives 1.18, the difference being
   the one class of section 3.1.
5. *Carried over from 5 December, not among the ruled fixes and unchanged:* the p values at their floor (5e-05 is
   1 / 20,001 and 2.5e-05 is 1 / 40,320: "as extreme as this design can show") and the "(sd over worlds)" that is a
   population standard deviation of five worlds (fault 4 of that reading); and the page's choices not saying that
   the readings were compared on seeds 0 to 2 at kappa 4 before the primary was named (fault 5). The matched dose's
   history (adopted after a fixed size gave drives from about -100 to -60,000 logits) is now in the script's
   docstring and not on the page.
6. *That every class is one module and every construct that module's whole symptom set is not in the page's list "What
   the run leaves out, so that no cap is silent".* The list has eight items (the same eight are `left_out` in the
   JSON). The nearest is "the constructs are the planted symptom sets, not sets the method finds", which is a different
   cap. So the page does not tell a reader that no world it runs could favour `mean_link`, the limit question 1 turns
   on (section 3.1). Added by the fix pass of 8 December 2026: the record first said the page lists this; it does not.

## 6. Against the 5 December reading

### 6.1 Its recommendations, one by one

| 5 December recommendation | the owner | state after the build, on this reading |
|---|---|---|
| 1. `joint` as the working weighting, to be confirmed on a two-module world | not ruled | Stands. Strengthened within one-module worlds (the potency row, on the planted model itself). The two-module world is not built. One new caution: `joint` discounts harm through an overlapping module (section 3.1). |
| 2. `activation_fall`, `logit` reported beside it | not ruled | Stands, mildly strengthened: level or ahead in every cell with potency varied, by small margins mixed between worlds. The stronger evidence of the probe is at doses the page does not run. The truth still shares the half-active convention. |
| 3. Matched dose primary, a potency-varied arm, agreement with the truth beside the own rank | "5.3: yes" | Built as ruled. The result survives; the range is mild (the truth still own-first in 74 of 80 classes). Agreement is printed for the primary reading only (section 5, point 1). |
| 4. The page says what its rows establish; reversed-sign set, sign-blind derivation and module-free reading added | "2 yes"; "that's a good control" | Built. The section "What the rows establish" states each by design, and the numbers bear each out (sections 1.1 to 1.3). |
| 5. Fix fault 1 before a rerun; correct the control's description | "1 yes"; "5.5: yes to both fixes" | Both built and verified (section 2). Seeds 5 and 8 run. |
| 6. What test 1 is said to show in the exam | "5.6 correct" | On the page and in the script's docstring, in the row's words. |

### 6.2 Its section 2 (are the worlds a fair test)

The judgement stands: fair for "does a fit to `induces` alone hold the links and signs derived relief needs, with
given and with grown modules"; generous in everything about the compounds, the classes and the truth. Point by point:

- 2.1 (the truth is the method's premise), 2.4 (one class, one module, one construct), 2.6 (the compound's field is
  exact): unchanged by the build.
- 2.2 (relievers built from the truth): unchanged; the potency-varied doses are multiples of a dose found on the
  planted model.
- 2.3 (the matched dose is far below anything in training): unchanged for the primary set; the potency-varied set
  reaches at most ten times the matched dose, still 9.0e-02 or less where a training source has median size 1
  (matched doses 1.5e-06 to 9.0e-03 over seeds 0 to 9; `fix_probe.txt`, section A).
- 2.5 (eight candidates, each built for a class): unchanged, and each new set is again ranked within itself.
- 2.7 (the negative control cannot fail): now said on the page; the control that can fail, the pair, is on the page.
- 2.8 (the reading was chosen on three of the final worlds): the built script on seeds 5 to 9 gives grown 1.80 / 1.70
  and true modules 1.00 / 1.02. These are the 5 December probe's figures for the same seeds, so the built script
  reproduces the probe there. Seeds 5 to 9 are out of sample for the choice of the primary reading (made on seeds 0 to
  2) and not for the added rows, whose forms and rulings came from the probe on seeds 0 to 9. Seeds 10 to 14, which
  neither the build nor the probe saw: true modules 1.00 / 1.00, grown 2.15 / 1.43.
- 2.9 (what leans against the method): unchanged; that the grown arm's worst misses are sign misses (section 1.1, point
  4) is now visible on the page through the sign-blind row. Their cause in the grown modules stays an inference.

### 6.3 Its section 3 (the three design choices) and section 4 (faults)

- 3.1 and 3.2: section 3 above. 3.3 (the dose): built. 3.4 (is a varied run needed): for the unit and the dose the
  variation is now on the registered page in its mild form; for the weighting the answer is still "not yet": no
  world run can favour `mean_link`.
- Fault 1 (the calibration refuses valid patterns): fixed and verified. Fault 2 (the control's description): fixed
  and verified. Fault 3 (the row's "recovers classes"): met by "5.6 correct" and the docstring. Faults 4 and 5:
  unchanged (section 5, point 5).

## 7. For the nosology plan: what test 1 now contributes beside tests 2 and 3

Every number below is from planted worlds: the page's, generated on 7 December 2026 at commit `f44c5045`, or this
pass's runs of 8 December 2026 at commit `2961b5a5` where "seeds 0 to 9", "seeds 5 to 9" or "seeds 10 to 14" is
written. Nothing is measured on v5 or any release of the graph.

**What it contributes, in the row's narrowed terms.** The sentence is: if relief works by opposing what induces, a
model fitted to `induces` alone carries what is needed to tell which class a compound is for, in synthetic worlds
built on that premise, with given classes. After the build the page supports it on four counts where the page of 5
December supported it on one:

1. *Targeting.* Given the true modules, the fitted head ranks a class's own reliever first in 79 of 80 classes; on
   grown modules in 55 of 80, mean rank 2.05 / 1.98 of 8 against a chance of 4.5, every world below its 5% point.
2. *Direction.* The same compounds with the sign reversed are ranked last or near last (8.00 / 7.97 on true
   modules, 6.95 / 7.03 on grown), and a derivation that ignores direction is shown to fail this pair.
3. *Potency.* The result holds when each compound's dose is varied tenfold either way (grown 2.20 / 2.10).
4. *Replication.* On seeds 5 to 9 the built script gives grown 1.80 / 1.70, which reproduces the 5 December probe on
   those seeds and is out of sample only for the choice of the primary reading. On seeds 10 to 14, which neither the
   build nor the probe saw, the picture is the same: planted truth, planted model and true modules 1.00 / 1.00, grown
   2.15 / 1.43, module-free 1.55 / 1.40, reversed-sign grown 6.85 / 7.58, potency-varied grown 2.17 / 1.62, 2 of 170
   control cells at p <= 0.05. One difference: there the sign-blind derivation on grown modules (1.62 / 1.50) is not
   ahead at kappa 4.

**What the comparator adds to the plan.** A reading with no modules does at least as well as the grown arm: ahead on
the mean rank (separably with potency varied over seeds 0 to 9, and at the matched dose at kappa 1 over seeds 0 to 14),
and on the first choice level or behind at the matched dose and mixed with potency varied (ahead there on the number
ranked first, behind on regret; nothing separable either way). So a pass of the derivation, in test 1 or in tests 2
and 3, cannot by itself be
credited to the modules; the row already excludes that reading of test 1. And with the true modules the derivation is
ahead of the comparator in every world on the page. Inference: in these worlds the place to improve is the growth of
the modules, not the derivation. What in the growth is not shown. The grown arm's worst misses, about one class in
nine, are sign misses (section 1.1, point 4), and the sign-blind derivation, whose net gain is all on them, closes 36% /
22% of its shortfall in mean own rank against the true modules over seeds 0 to 9; whether the grown modules' member signs are the cause has not been probed
(question 6).

**What test 1 still cannot show.**

- That relief works by opposing what induces. The worlds' only relief is that rule applied to the planted model;
  nothing in them could contradict it. Tests 2 and 3 and the patient data of 9.131 carry that.
- That the method finds the classes. The classes and constructs are handed in.
- That the modules are what makes it work (the comparator).
- Potency beyond a factor of ten, compounds that act on several modules, worsening through a neighbouring module
  (one case seen, section 3.1), errors in a compound's predicted field, more than eight candidates at a time.
- Anything about the registered head: the derivation is read off the growth check's head, not the registered
  NoisyOrPathwayModuleHead, the attention readout of 9.158 (18) or the hard-concrete links of (16).
- Anything about v5 or real labels.

**Beside tests 2 and 3.** Test 1 is the only one of the three in which the truth is known, so it is the only one
that can check the derivation's arithmetic, its direction and its behaviour under a known potency; it is also the
only one that touches no real compound. It bounds how tests 2 and 3 may be read (a pass there shows agreement of
derived relief with guidelines or item effects, not that modules produce it, unless the comparator is run beside
them) and it cannot stand in for either.

## 8. Questions for the owner

Each is the owner's to rule; the options are the ones the readings above support. None gates the rebuild.

1. **The construct weighting** (section 3.1). (a) Rule `joint` as the working weighting now, with its three limits
   recorded. (b) Keep it open until a planted world with two-module classes is built and read. (c) Keep it open and
   carry both through test 2, with the primary named before test 2 is scored.
2. **The opposition unit** (section 3.2). (a) Rule `activation_fall`, `logit` reported beside it, with the
   half-active convention recorded. (b) Keep it open. (c) First widen the page (a second potency set at 0.01 to 100
   or a set at a training source's size, with every reading's agreement printed), then rule.
3. **The module-free reading beyond test 1.** Should it be run beside derived relief in tests 2 and 3, so that a
   pass there can be read against a reading with no modules? If yes: (a) in the form on the page, frozen as it is
   before either test is scored; (b) in a form that can see dose (the page's form cannot), to be proposed and shown
   first. If no, tests 2 and 3 are reported with the sentence that a pass does not show the modules are responsible.
4. **Additions to the page** (engineering; each a yes or no). (i) The agreement statistics for every reading and for
   the sign-blind derivation, and a regret column. (ii) Seeds 0 to 9, or 0 to 14, on the page now that all run (ten
   more worlds for the first, twenty for the second; with four workers ten worlds took 179 s for the page on 7
   December and 51 s and 80 s in this record's runs on 8 December, so about one to three minutes more for seeds 0 to 9
   and two to six for seeds 0 to 14). (iii) Four sentences: the potency factors are the same at both couplings of a
   seed; the
   module-free reading does not see dose; the p printed for the reversed-sign set is the lower tail, with the upper
   tail beside it; and, in the list of what the run leaves out, that every class is one module and every construct that
   module's whole symptom set, so no world run could favour `mean_link`. (iv) The two carried-over notes of 5 December
   (the floor of the p values and the population standard deviation; the history of how the primary reading and the
   matched dose were chosen).
5. **A compound set that can worsen.** The seed 8 class (section 3.1) is a compound that relieves its own module and
   raises an overlapping one, and every reading scores it as a reliever. Should the planted check gain a set built
   to do that on purpose (or rank the existing sets together), so that the weightings are compared on harm as well
   as relief? It bears on question 1 and could be built with the two-module world of option 1 (b).
6. **The grown arm's sign misses.** Test 1 now says where the grown arm loses worst: in 9 of 160 classes over seeds 0
   to 9 it calls the class's own reliever a worsening, and in 18 it ranks it fifth or worse. The sign-blind derivation
   closes 0.34 of the 0.93 (kappa 1) and 0.17 of the 0.81 (kappa 4; 0.175 of 0.8125) by which the grown arm's mean own
   rank falls short
   of the true modules', 36% and 22% (of the 0.39 and 0.29 by which it falls short of the module-free reading, the same
   0.34 and 0.17), the net gain all in those 18 classes; of the other 24 misses it ranks the own compound first in 3,
   leaves 20 where they were and worsens 1. That the cause is the grown
   modules' member signs is an inference. Tests 2 and 3 will run on grown modules. (a) Have the signs of the grown
   modules looked at before tests 2 and 3 are read (a probe of which grown modules carry a reliever's sources with the
   wrong relative sign, then a reading; it belongs with the growth check of 9.161). (b) Leave it and record it as a
   known limit of the grown arm.

## 9. Files of this pass

In `docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-08/`:

- `json_tables.py`; `json_tables_page_seeds_0_to_4.txt` (the page's JSON and the page),
  `json_tables_probe_seeds_5_to_9.txt`, `json_tables_seeds_0_to_9.txt`.
- `extra_tables.py`; `extra_tables.txt` (regret, paired comparisons, the reversed set's upper tail, the sign-blind
  derivation's agreement).
- `fix_probe.py`; `fix_probe.txt`, `fix_probe.json`, `fix_probe.stderr` (the dose calibration and the
  potency-varied drives on seeds 0 to 9; 9 min 25 s).
- `seeds_5_to_9.json`, `seeds_5_to_9_page.md`, `seeds_5_to_9_run.log`: the unchanged script on seeds 5 to 9. The
  page copy carries the script's own "Generated ... do not edit by hand" stamp (8 December 2026, commit `2961b5a5`);
  it is a probe output kept as evidence, not a registered page.
- Added by the fix pass of 8 December 2026: `seeds_10_to_14.json`, `seeds_10_to_14_page.md`, `seeds_10_to_14_run.log`
  (the unchanged script on seeds 10 to 14, commit `2961b5a5`; the page copy carries the same stamp and is likewise a
  probe output); `fix_check.py`, `fix_check.txt` (the figures the check's findings turn on, recomputed from the three
  JSONs).
- Added by the second fix pass of 8 December 2026: `fix2_check.py`, `fix2_check.txt` (the first-choice statistics
  with the paired test for the number ranked first, the 24 classes at ranks 2 to 4 under the sign-blind derivation,
  and the unrounded shares, from the same three JSONs).

The progress log is `S3_test1_reading_1207_build.progress.md` beside the brief (the session's scratch folder
`fable_queue_1208`).

## 10. Corrections after the independent check (8 December 2026)

The independent check (`planted_treatment_differentiation_reading_2026-12-08.check.md`, Fable) returned three blocking
findings and six minor points, handed to this pass as eight (the last two minor points as one). The fix pass (Fable, claude-fable-5-2) recomputed each from the stored relief matrices with
its own script (`fix_check.py`, output `fix_check.txt`), reran seeds 10 to 14 itself, and re-read the page, row 9.162
on `origin/main` and the 5 December reading where a quotation was in question. All hold. No number the record
gave was wrong; three statements of reading and five details were. Corrected in place:

1. *Blocking: "no difference between grown and module-free is separable from zero"* (section 0, point 4; section 1.3).
   True of the matched dose at five and ten worlds only. The potency-varied p values (0.016 / 0.037; Wilcoxon 0.031 /
   0.016) and the fifteen-world figures are now given, and "does not license" point 1 rests on the first-choice
   statistics and the comparator's blindness to dose (what it says of the first-choice statistics was itself corrected
   in round 2, below). Section 7's "about as well" follows.
2. *Blocking: "the grown arm's misses are sign errors" and "recovers most of the gap"* (section 0, point 2; sections
   1.1, 1.3, 6.2 and 7; question 6). The numbers support that the worst misses, 18 of 160 classes, are sign misses and
   carry the whole sign-blind advantage, which is 36% / 22% of the shortfall against true modules; the other 24 misses
   are mostly not mended (3 of them are; round 2, below). The cause in the grown modules is now marked as inference
   wherever it is stated.
3. *Blocking: "The page lists this under what the run leaves out"* (section 3.1). It does not. The sentence is
   replaced, the omission is point 6 of section 5, and question 4 (iii) carries the sentence for the page.
4. *Minor:* the phrase "reported beside the own rank" was quoted as the owner's; it is the page's, and the owner's
   words are "5.3: yes" (section 4, choice 3).
5. *Minor:* the 5 December reading's "as extreme as this design can show" was quoted a word off (section 5, point 5).
6. *Minor:* the reversed set's upper tail is at or below 0.05 for the rows as built, the planted truth and the
   module-free reading, not for the sign-blind rows (section 1.1, point 3).
7. *Minor:* seeds 5 to 9 were in the 5 December probe, so the built script reproduces the probe there and does not
   replicate on unseen seeds; seeds 10 to 14 are the unseen ones and are now cited (sections 6.2 and 7).
8. *Minor:* the truth's own relief is 0.35 on average, not "about 0.4" (section 4, choice 3); the row "true modules,
   matched" is added to the table of section 3.2, with the small differences at the matched dose stated.

Two figures differ slightly from the check report's and are this pass's own: the share of the shortfall closed at kappa
1 is 36% from the unrounded means (the check's 37% is 0.34 / 0.93 from the rounded ones), and the Wilcoxon p of the
matched-dose difference at kappa 1 over seeds 0 to 14 is 0.010 here and 0.007 in the check, probably a difference in
how the two worlds with no difference are handled (not traced). Neither changes a reading. One detail of the check's
evidence for finding 3 is off and does not touch the finding: the words "one module" occur once on the page, in the
description of the relievers ("3 sources on members of one module"), not in the list of what the run leaves out.

The questions of section 8 are unchanged in what they ask; question 4 (iii) gains a sentence and question 6 states its
figures. The record still rules nothing.

### Round 2: corrections after the recheck (8 December 2026)

The recheck (`planted_treatment_differentiation_reading_2026-12-08.recheck.md`, Fable) returned one blocking finding
and three minor ones. The second fix pass (Fable, claude-fable-5-2) recomputed each from the stored relief matrices of
the page's JSON (seeds 0 to 4, commit `f44c5045`, 7 December 2026), `seeds_5_to_9.json` and `seeds_10_to_14.json`
(commit `2961b5a5`, 8 December 2026) with its own script (`fix2_check.py`, output `fix2_check.txt`), and re-read
`fix_check.txt` (sections A2 and B) and the two run logs. All four hold; none is disputed. Synthetic planted worlds
only. Corrected in place:

1. *Blocking (N1): "The three first-choice statistics are level or go the other way in every set of seeds"* (section
   1.3, "What it does not license", point 1; section 0, point 4; section 1.3, the bullet on the first-choice
   statistics; section 7). True at the matched dose only. With potency varied the number ranked first favours the
   module-free reading (seeds 0 to 9: 52 / 55 against 57 / 54 of 80; seeds 0 to 14: 78 / 82 against 83 / 84 of 120),
   and on seeds 10 to 14 at kappa 4 all three statistics do. The paired test for the number ranked first had not been
   run: seeds 0 to 9, potency varied, kappa 1, the module-free reading better in 5 worlds, equal in 3, worse in 2,
   paired t p 0.177 (Wilcoxon 0.25), which is below the "every p above 0.19" that section 0 gave for all the
   first-choice statistics. Now: the statistics are called mixed; the potency-varied cells of the number ranked first
   and their p values stand beside the others in section 1.3, with the fifteen-world and seeds 10 to 14 cells;
   section 0's bracket is worded as section 1.3's, with the 0.18 for ranked first beside it; section 7's "level or
   behind on the first choice" is limited to the matched dose; the bullet's heading and "Why the two orderings differ"
   say which dose they describe. What "does not license" point 1 now rests on: no first-choice difference is
   separable in either direction over seeds 0 to 9 or 0 to 14, and the comparator cannot see dose. Whether that still
   persuades is the owner's to judge.
2. *Minor: "the other 24 misses it does not mend"* (section 0, point 2; question 6; item 2 above). Of the 24 classes
   at ranks 2 to 4 the sign-blind derivation ranks the own compound first in 3, leaves 20 unchanged and worsens 1 (net
   +3 rank units); the 5 it ranks first of the 42 are 2 of the 18 and 3 of the 24. The net gain of 41 is +45 on the
   18, +3 on the 24 and -7 on the 118 first as built, so "the whole net gain comes from the 18" stands and section 7's
   "gains on them alone" now reads "whose net gain is all on them".
3. *Minor: "0.18 of 0.81" at kappa 4* (section 1.1, point 4; question 6). The value is 0.1750 of 0.8125, which
   `fix_check.txt` prints as 0.17; now 0.17, with the unrounded figures beside it. The 22% was right.
4. *Minor: "about three to six minutes more"* (question 4 (ii)). Not derived anywhere. Replaced by the timings in hand
   (179 s for the page's ten worlds on 7 December; 51 s and 80 s per ten worlds on 8 December, four workers) and the
   range they give for ten and for twenty more worlds.

The questions of section 8 still ask what they asked; question 4 (ii) and question 6 changed in their figures only.
The record still rules nothing.
