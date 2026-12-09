# S2: round 1 outcome (workflow wvob1d9vk, 8 December 2026)

Record: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/ph_optimum_controls_reading_2026-12-08.md
Model: Fable 5.2 (claude-fable-5-2); complete: True

## The pass's summary
Both controls are read against their criteria at 1e-7, 1e-4 and 1e-2, a sample is recomputed, and the questions are written. On the labels the brief named, both criteria come out against the learned (centre, width) pair on these planted worlds. Every number is from three planted worlds (53 proteins, 240 perturbations, 8 symptoms; code `185088ff` / `4b3b3806`, run 7 December 2026); nothing is measured on v5.

**What reproduced**
- Control 2: all 4,104 printed cells of the page's twelve second tables agree with my recomputation from the per-protein records.
- The page's "36 of 216 cells move by 0.25 or more" is exact.
- Control 3: 144 of 144 side-of-rest cells and all 48 M4 cells agree; so do the 20 fits ending above their start and the unsettled counts.
- Two control 2 configurations rerun at the branch head match `control2.json` to 1e-11 relative, apart from rounding-level singular values that change no count.

**Control 2**
- **At 1e-7, the criterion's own column:** with the deviation inert, proteins at one resting value fail in every arm (share 1.00), and under the normalised form every group does, by construction. With the deviation live, nothing fails. Under the raw inert form the two-value and three-or-more groups read 0.00.
- **Whole world:** the raw inert arms read 25/47 = 0.53 in every configuration. That bare majority is the worlds' own group mix (53/26/21%, against 74/20/7% in Human-GEM 2.0.1).
- **The tolerance:** it measures only the angle between the two effects and is blind to their size. The standard error of the centre, which needs no tolerance, says more.
- **Standard error:** with the head's gates free, no protein in any arm, world, seed or head is located to within 1 pH unit.
  - Raw inert arms: the error is at rounding level for 1,269 of 1,269 readings under each head. The gates reproduce the centre's effect exactly, so the sharing across compartments pins nothing there, for multi-value proteins as much as one-value.
  - Live arms, planted head: median 810 pH units, smallest 2.0.
- **What the criterion's column misses:** the gates, and the second solution that 23 of 36 two-value proteins have (output-blind in every inert arm).

**Control 3**
- **Side of rest, Bernoulli labels:** per protein 0.50 / 0.58 / 0.61 (one / two / three or more values), against 0.45 / 0.58 / 0.67 for a start that never moves.
- **Per-slot column:** it reads 0.66 and 0.71 for the two larger groups, but a centre left at r_p scores 0.71 and 0.73 there. The level that means "no information" is not one half.
- **Distance to the truth:** the fitted centre is nearer the planted one than r_p is for only 39% of proteins; pooled correlation +0.02.
- **Expected labels (infinite data):** the side is right for 0.60 / 0.78 / 0.90. One-value proteins recover it only in the normalised live arms (0.75 to 0.81 against 0.45 to 0.57 raw).
- **Null world:** B's drift is at least half of world A's fitted offset in 22 of 27 cells on Bernoulli labels and 27 of 27 on expected labels. For one-value proteins on expected labels it is 0.39 to 0.67 pH with no noise at all: the centre is absorbing the planted gain differences.
- **M4:** setting centres to r_p raises held-out loss in 11 of 27 Bernoulli fits (median change −0.0009).
- **Head gate free, Bernoulli:** overfits (held-out 0.7015 to 0.764 against the planted model's 0.617 to 0.632).

**Fairness**
The worlds lean towards identifiability: the group mix, the planted head, gains and sensitivity handed to the fit, large planted offsets, and a live deviation the build does not have. So the failures transfer better than the successes. They lean against it in label count and in unpenalised gates.

**Faults reported, not fixed (nine)**
- The per-slot accuracy has no stated chance level.
- No B clean fit on expected labels.
- The control 2 criterion has no gate clause, though the verification's M1 asked for one.
- The fitted centre is unbounded (up to 11.6 pH from r_p).
- A rounding slip on the page (0.702 for 0.7015).
- The rest are in section 6 of the record.

No source was fetched and no literature newly read; Rothenberg 1971 is cited only through report E. No page addressed text to an AI assistant. Nothing was committed, pushed or edited outside the record, its folder and the progress log. A read-only copy of the script from the branch head sits beside the log as `S2_script_ph-controls-1207.py`.

## The pass's next step
The pass is complete. For the session: run the independent check of the record, then file it, and put the ten questions of its section 8 to the owner.

## Owner questions it raised
1. Q1. Are the two criteria adopted as written (they were proposed by the session's brief, not ruled)? Options: (a) as written, with the numbers of Q2 to Q5; (b) control 2's replaced or supplemented by the standard error of the centre with the head's gates free; (c) control 3's first clause restated per protein about r_p and against an unmoved start. Under (a) at 1e-7 the live arms pass control 2 and every arm fails control 3 on Bernoulli labels; under (b) no arm passes control 2.
2. Q2. What does 'most proteins of a world' mean? (a) a majority of all 47 weighted proteins: met in the raw inert arms (0.53, the worlds' group mix) and the normalised inert arms; (b) a larger stated share (two thirds, three quarters): met in the normalised inert arms at every tolerance, in the raw inert arms only at looser tolerances in some configurations; (c) judged per group: one-value proteins fail whenever the deviation is inert; (d) judged per protein.
3. Q3. Which reading does the control 2 criterion take: 1e-7 (exact collinearity), 1e-4, 1e-2 (36 of 216 cells move by 0.25 or more), or the standard error of the centre? If the standard error: which parameters are free, which head, and what threshold in pH units. Planted offsets are 0.5 to 1.5; at 1 pH with the gates free no protein passes in any arm.
4. Q4. What does 'near one half' mean in numbers, and on which accuracy and labels: per slot or per protein; against one half or against the unmoved start (0.45 / 0.58 / 0.67 per protein); Bernoulli labels (every group at baseline) or expected labels (0.60 / 0.78 / 0.90)? Three worlds give about +/- 0.16 per group and arm.
5. Q5. What does 'as large as' mean in control 3's second clause: equal or one half; against world A's fitted or planted offsets; world B or B clean; edge gates off or on; which labels? Met at one half in at least 13 of 27 cells under every combination, and at full size in 4 to 12.
6. Q6. What follows for a protein or group that fails, given your objection to the resting pH as an optimum? Options the tables support: (a) freeze the centre at r_p, the mean resting pH across the protein's compartments; (b) normalise the weight to 1 at rest for those proteins, so no optimum is asserted; (c) keep the learned pair only for proteins at two, or three or more, resting values a stated distance apart; (d) keep learning it everywhere and not read it as an optimum; (e) give such a protein no pH weight until an optimum is sourced. A predicted-optimum prior and the other-species fallback were not tested by these controls.
7. Q7. The row's two open questions. Rescaled to 1 at rest: yes (the centre says nothing while the deviation is inert, then acts as a slope) or no (it acts as a static discount the gates reproduce)? Deviation made live: yes (needs a calibrated sensitivity the build lacks; brought unsettled perturbations inside the solve) or no? Normalised with an inert deviation learns nothing by construction; the other three combinations each failed control 3 on Bernoulli labels. Normalising did not remove the null drift once the deviation was live.
8. Q8. Is the learned centre bounded? The width is (0.7 to 2.8); the centre is not, and fits reached 11.6 pH units from r_p. Options: no bound, a bound in pH units about r_p, or a bound to the physiological range of the protein's compartments.
9. Q9. Is more wanted before ruling? Options: the same controls at the real group mix (about 74/20/7) with more perturbations and symptoms; several label draws and starts with the best step reported; B clean on expected labels; the gain-only twin (report E's C3); control 2 on the v5 graph's fallback set once curation names it (label-blind, no fit, the only one that would be a measurement on the current graph).
10. Q10. The ruled start, r_p, is a zero-gradient point for a one-value protein under the raw inert form; the build's fits start at r_p +/- 0.05. Is a start off r_p part of the ruling? This matters only if the raw inert form is kept and the centre is learned.

## Refusals
[]

## Independent check: verdict fix, blocking 1
Report: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/ph_optimum_controls_reading_2026-12-08.check.md

Verdict: fix. The record's numbers stand; one blocking finding is a matter of wording, and six are minor. Ran on Fable 5.2 throughout.

What was checked and held:
- **Record's scripts:** rerunning the four recompute scripts gave all 13 outputs byte-identical to the record folder. Rerunning the two control 2 configurations at branch head 4b3b3806 gave the same differences as the record's log.
- **Own recomputation:** my own code, from the per-protein and per-slot records, agrees with every table in sections 2.2 to 2.5 and 3.2 to 3.4 to the printed figures, and with the pooled counts and the 36 of 216 cells that move with the tolerance.
- **Quotations:** all eight quotations of row 9.135 are in the row on origin/main 5a6cd996. Those from the results page, report E and its verification were found. Commit eb838355 (15:25:18 UTC) holds both criteria word for word.
- **Sources:** no source was fetched, no licence is relied on, no value is hand-curated and no preprint is cited. Rothenberg 1971 is cited through report E; its entry with DOI is in the 7 December bib.
- **Brief:** every section the brief asks for is present, including the five required owner questions. The barred word does not occur.

The blocking finding: short answers 2 and 5 and the "Together" bullet of section 3.6 state an unconditional conclusion and pick a reading. Sections 2.7, 3.6 and Q1 to Q3 of the same record leave those readings to the owner, and as written at 1e-7 the live arms pass control 2. Rewording them as conditional fixes it.

The minor findings: an unsourced "can only lower" in section 5.1; 0.78 where the log gives 0.775; the count of 20 rising fits needs its 1e-6 threshold (29 without it); one clause about world B's training loss is not on the page; five small wording points; and a note for the session that the record's inputs live only in scratch and on an unpushed branch.

No permission request was made, so there are no unanswered requests. No text addressed to an AI assistant was met. Nothing was committed, pushed or edited beyond the check report and its progress log (ph_optimum_controls_reading_2026-12-08.check.progress.md, beside the report). My scripts and outputs are in /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/S2_check_work/.

## Fix after the check (fixed: True, model Fable 5.2 (claude-fable-5-2))
All seven findings of the check were re-checked against their sources and found real; none was refuted, so the check report is unchanged. The record was corrected in place (it is untracked and had been read only by the checker), and a dated section 10 lists every correction.

Record: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/ph_optimum_controls_reading_2026-12-08.md
Progress log: /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/S2_9135_controls_2_3_reading.progress.md
Working files (record before the fix, replacement script, recounts): /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/S2_fix_work/

**Blocking finding (resolved).** Short answers 2 and 5, section 3.6 "Together", and the matching lines of Q1 and Q7 are now conditional on the reading each rests on, and no reading is picked.
- Short answer 2 no longer calls the tolerance "the wrong instrument"; it says the tolerance measures an angle and not a size, and that whether the standard error is read in the criterion's place is the owner's (Q1, Q3).
- Short answer 5 names what passes control 2 as written at 1e-7: every group in the six live arms (one protein excepted) and the two larger groups in the three raw inert arms. It goes against the pair for the one-value group with the deviation inert, and for the normalised inert arms by construction.
- Section 3.6 now covers only the nine arms whose centres can move and gives both readings of "near one half". On the literal per-slot reading the first clause is met for the one-value group only, and the larger groups rest on the second clause: met in 15 of their 18 cells at half of world A's fitted offset, 10 of 18 at full size. Those two counts are new, read from the record's own table in section 3.3.

**Minor findings (all corrected).**
- Section 5.1: "can only lower" now reads as expected and not measured.
- Section 3.2: 0.78 corrected to 0.77 (251 of 324).
- The 20 fits ending above their start now carry the page's threshold of 1e-6; my recount from control3.json gives 29 without it, the other nine being the three normalised inert arms, world A, expected labels, head gate free (9.4e-14 to 7.9e-13).
- Section 3.3: the unsupported clause about training loss below the planted model is replaced by what results.md lines 1110-1113 say.
- Pooled medians 248, 810 and 821 are now the usual medians 247, 809 and 820, in the table and wherever used.
- The rerun wording on standard errors of 1e12 or more, the two "owner ruled" quotations (now marked as the row's sentences with the owner's words beside them), the "not computed" cell (27 of 27) and "hold on any graph" (now the one-value algebra only, with the verification's caveat on M1) are fixed.
- Section 9 now says the scripts cannot be rerun once the scratch inputs are gone.

One further slip found in this pass: the untrained head's pooled median with the width held was printed as 280 and is 279 (279.46).

No source was fetched, no permission request was made, no text addressed to an AI assistant was met, and nothing was committed, pushed or edited outside the record and the progress log.

Remaining: Nothing blocking is open. Three items are left for the session or the owner:
- Finding 7 is the session's: the record's inputs (results.md, control2.json at 13 MB, control3.json at 17 MB) are only in the scratch folder ph_controls_1207/, and the code is on the unpushed local branch ph-controls-1207 at 4b3b3806. The record's scripts cannot be rerun once the scratch folder or container is gone; this pass could only note that in section 9.
- The script control2_standard_errors.py and its .txt in the record folder still print the upper middle value as "median". The record notes the difference under its table; the script was left unchanged.
- The readings of the criteria ("most", the tolerance or the standard error, "near one half", "as large as", and what follows for a failing protein) remain the owner's, in section 8, Q1 to Q10.
