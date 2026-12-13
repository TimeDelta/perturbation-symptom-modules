# Check of `ph_optimum_controls_reading_2026-12-08.md` (decision 9.135, controls 2 and 3 read against their criteria)

Independent check, 8 December 2026, on Fable 5.2 (`claude-fable-5-2`). It changes nothing in the record; it reports.
Every number below is from the planted worlds of `experiments/ph_optimum_planted_controls.py` on the local branch
`ph-controls-1207` (control 2 from `185088ff`, control 3 from `185088ff` and `4b3b3806`, run 7 December 2026); nothing
here is measured on v5 or on any release of the project's graph.

**Verdict: fix.** The numbers stand: every table and count I recomputed agrees. One finding is blocking and is a
matter of wording in the short answers and in section 3.6; six are minor.

## 1. What was checked, and how

| what | how | result |
|---|---|---|
| The record's four scripts | run again into scratch (`fable_queue_1208/S2_check_work/out/`) from `control2.json`, `control3.json` and `results.md` | all 13 outputs byte-identical to the record folder |
| `rerun_one_configuration.py` | run again in the worktree `wf_3b89a48a-18f-1` at `4b3b3806` | same differences as the record's log, to the last digit |
| Control 2, with my own code (`S2_check_work/mine/chk2.py`, `chk2.out`), from the per-protein records | criterion's share per cell at 1e-7 / 1e-4 / 1e-2 (648 values), whole-world table (72 cells), second-solution table (36), standard-error table (297 values), pooled standard errors, no-mirror counts, ranks of the one-value group, unsettled perturbations | all agree with the record to its printed figures; 36 cells move by 0.25 or more at 1e-2 and 3 at 1e-4; 25 of 47 in every raw inert configuration at 1e-7; second solutions 23 of 36 (8 / 7 / 8), all output-blind in the inert arms and none in the live arms |
| Control 3, with my own code (`S2_check_work/mine/chk3.py`, `chk3.out`), from the per-protein and per-slot records | side of rest per slot and per protein (144 cells), pooled counts, a centre at r_p per slot (51/72, 77/105), both drift tables (351 values), the counts table, M4 (48 cells; 11 of 27 and 27 of 27), head gate free losses, rising fits, unsettled counts, correlations, errors | all agree to rounding, with the two exceptions in findings 3 and 4 |
| Quotations of row 9.135 | `git show 5a6cd996:docs/open_decisions.md` (saved as `fable_queue_1208/S2chk_open_decisions_5a6cd996.md`); `origin/main` is at `5a6cd996` | all eight found in the row, word for word |
| Quotations of the results page, report E and its verification | searched in `ph_controls_1207/results.md`, `label_audit_ph_control_1207/E_identifiability_control.md` and `.verify.md` | found: the page's sentence about itself; both criteria; "not ruled by the owner"; "36 of the 216"; "0.702-0.764"; "35 with the gates on" (line 1112); the unmoved start 0.45 / 0.71 / 0.76; median of 11 against 5; report E's "under the normalised form nothing can be", "removes the gain leak", the "(0, 1]" property, questions 7.1 and 7.3, C3; the verification's M1 sentence (the bold markers aside), M2, M6 |
| The criteria commit | `git show eb838355:experiments/ph_optimum_planted_controls.py` | both criteria in the docstring, word for word; committed 15:25:18 UTC, before `81543e45` (16:07) |
| Counts cited from report E | read in report E | 1,688 / 452 / 150 of 2,290 (73.7 / 19.7 / 6.6%), 483 and 190 of 602: as the record gives them |
| Arithmetic | by hand | angles for 1e-2 and 1e-4 (0.81 and 0.0081 of a degree, from sigma2^2 = 1 - abs(cos)); (810 / 0.5)^2 = 2.6 million and (2.0 / 0.5)^2 = 16; sqrt(240 / 180) = 1.15; 1,920 / 47 = 41 and 1,440 / 47 = 31; 25 / 47 = 0.532 |
| Sources, licences, curated values | read the record and the pass's log | no source was fetched, no licence is relied on, no value is curated by hand, no preprint is cited. Rothenberg 1971 is cited through report E; its entry with the DOI is in `ph_optimum_identifiability_controls_2026-12-07.bib` |
| The brief's questions | section by section | all present: short answers; control 2 and control 3 at the three tolerances; by construction; fairness; faults; the row's two open questions; ten questions for the owner, the five the brief requires among them |
| The barred word | `grep -ri` over the record and its folder | 0 occurrences |

## 2. Findings

### Blocking

1. **The short answers and section 3.6 state a conclusion the record's own readings do not carry, and choose where
   the brief says not to.**
   - Short answer 5: "on these worlds both criteria, read on the labels the brief named, come out against the learned
     pair". Control 2 reads no labels. As written, at 1e-7, section 2.7 and Q1 of the same record say the opposite for
     part of it: "Under (a) at 1e-7 the live arms pass control 2", and the two larger groups read 0.00 under the raw
     inert form. Control 2 comes out against the pair only for the one-value group with the deviation inert, for the
     normalised inert arms (by construction), or under the standard-error reading, which is not the criterion and
     which Q3 leaves to the owner.
   - Short answer 2's heading, "the tolerance is the wrong instrument", and "says more than any of the three", pick
     the standard error over the tolerances. The brief asks for the options without a pick, and section 8 says "None
     is recommended". What the tolerance measures (the angle, not the size) is a finding and can stay; the verdict on
     it is the owner's.
   - Section 3.6, "Together": the learned centre "is not recovering an optimum" "in every arm and group". Three of
     the twelve arms cannot move a centre and by section 4 count neither way, and the first clause is "met" only on
     one of the two readings of "near one half" the paragraph above it gives (the per-slot column reads 0.66 and 0.71
     for the larger groups).
   - Fix: make each of the three conditional on the reading it rests on, as sections 2.7 and 3.6's bullets already
     are, and say for control 2 which arms and groups pass as written.

### Minor

2. **"can only lower the multi-value share further" (section 5.1) has no source.** Taking compartments from sourced
   localisation removes Human-GEM's copies, but a source can also place a protein in a compartment Human-GEM does
   not. Neither report E nor the design pass on compartments measures the direction. Say "is expected to" and that
   it is not measured. The section's conclusion does not need it: it holds on the Human-GEM count alone.
3. **One figure is off by a hundredth.** Section 3.2: on expected labels the fitted centre is nearer the truth than
   r_p for "0.78" of the two-value proteins. The record's own log gives 251 of 324 = 0.775, which is 0.77.
4. **The count of 20 fits ending above their start needs its threshold.** The page counts a rise "by more than 1e-6".
   Without a threshold 29 fits end above their start: the other nine are the normalised inert arms on expected labels
   with the head gate free, by 1e-13 to 8e-13. Short answer 5's "the only family in which fits ended above their
   start" holds with the threshold stated.
5. **One clause is not on the page.** Section 3.3: with the edge gates on in world B "the same fits run below the
   planted model in training". The page says the gates lowered the training loss in all 36 against the gates off; no
   training loss of the planted model is in the page or in `control3.json` for world B. The held-out half (35 of 36)
   is on the page and reproduces.
6. **Small points of wording.**
   - The pooled standard-error table's "median" is the upper of the two middle values (`values[count // 2]`); the
     usual median is 247, 809 and 820 where the table prints 248, 810 and 821.
   - Section 1 says every standard error in the rerun "agrees to a relative 1e-11 or better"; values of 1e12 or more
     are compared only as both being that large.
   - Two sentences quote row 9.135's summary as what "the owner ruled" ("starts at the mean resting pH of the
     compartments the protein appears in"; "the protein's sourced localisation, and Human-GEM's placements..."). The
     words are the row's; the owner's are "starting value: mean pH across compartments in which it appears" and
     "sourced localization is fine".
   - The counts table's "not computed" cell (B clean at least half of world A's fitted offset) is 27 of 27.
   - "hold on any graph" (sections 4 and 5.4) is said of the absorption by the gates. It was measured on the script's
     one-channel linear copy; the record does not write out why it carries to the package's encoder with several
     channels, and report E's verification says its M1 "rests on a docstring and a parameter shape".
7. **For the session, not the record.** The record's inputs (`results.md`, `control2.json`, `control3.json`) are in
   the scratch folder and the code is on a local branch that is not pushed, as section 9 says. None of the record's
   scripts can be run again once that folder or the container is gone.

## 3. Rulings and the owner's words

The record rules nothing in its sections 2 to 8 and edits no decision row, config, code or diagram. It carries the
brief's quotations of the owner correctly, states that the criteria are "not ruled by the owner", and puts every
open choice to the owner in section 8. The exception is the wording under finding 1.

## 4. Files

- This report and its log: `docs/records/2026-12/ph_optimum_controls_reading_2026-12-08.check.md`, `.check.progress.md`.
- My scripts and outputs: `fable_queue_1208/S2_check_work/mine/` (`chk2.py`, `chk2.out`, `chk3.py`, `chk3.out`) and
  `S2_check_work/out/` (the record's scripts run again), in the session's scratch folder.
- No page was fetched and no permission request was made. No text addressed to an AI assistant was met.
