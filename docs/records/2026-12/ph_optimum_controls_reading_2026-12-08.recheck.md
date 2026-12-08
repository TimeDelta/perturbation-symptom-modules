# Recheck of `ph_optimum_controls_reading_2026-12-08.md` after its correction

## Round 1, 8 December 2026

Independent verification on Fable 5.2 (`claude-fable-5-2`) of the record as corrected by the Fable fixer after the
check (`ph_optimum_controls_reading_2026-12-08.check.md`). It changes nothing in the record; it reports. Every number
below is from the planted worlds of `experiments/ph_optimum_planted_controls.py` on the local, unpushed branch
`ph-controls-1207` (control 2 from `185088ff`, control 3 from `185088ff` and `4b3b3806`, run 7 December 2026); nothing
here is measured on v5 or on any release of the project's graph.

**Verdict: sound.** Nothing blocking remains. Every finding of the check is resolved and resolved correctly, the new
text holds against its sources, and the record rules nothing. Four minor points of wording are listed in section 3.

### 1. The check's findings, one by one

| finding | resolved | how it was confirmed |
|---|---|---|
| 1 (blocking): short answers 2 and 5 and section 3.6 "Together" unconditional, and choosing a reading | yes | Short answer 2 no longer calls the tolerance "the wrong instrument" and leaves the standard error's place to the owner (Q1, Q3). Short answer 5 is conditional line by line and names what passes control 2 as written. Section 3.6 "Together" covers the nine arms that can move a centre and gives both readings. Q1 and Q7 follow. Each new figure was recounted (section 2). |
| 2: "can only lower the multi-value share further" | yes | Section 5.1 now says expected, not measured, and that the point rests on the Human-GEM count alone. |
| 3: 0.78 for 0.775 | yes | Section 3.2 reads 0.77 with "251 of 324 and 241 of 270"; `control3_recompute.log` lines 250-251 give 251/324 = 0.775 and 241/270 = 0.893. The other 0.78 in the record (253/324, the side of rest) is a different quantity and is right. |
| 4: the 20 rising fits need the threshold | yes | Sections 0, 1, 3.5, 6 and 7 carry "by more than 1e-6". The fixer's `fix_check.py` run again on `control3.json`: 29 without a threshold, 20 above 1e-6 (15 edge, 5 node), the other nine in the three normalised inert arms, world A, expected labels, head gate free, 9.4e-14 to 7.9e-13. Same output as the fixer's. |
| 5: "below the planted model in training" not on the page | yes | Section 3.3 now gives the page's lines 1110-1113. My own count from `control3.json` (`bgates.py`): world B, Bernoulli, gates on against off, 36 pairs: training loss lower in 36, held-out higher in 34, held-out above the planted model's in 35 with the gates on (24 with them off). As the record and the page say. |
| 6a: pooled "median" was the upper middle value | yes | My own recomputation (`med.py`): 247.087, 809.072, 820.297 for the planted head's six live arms, 279.458 for the untrained head with the width held. The table, the note under it and every use in the text (short answer 2, section 2.5, section 3.5) read 247, 809, 820 and 279. (809 / 0.5)^2 is 2.62 million, as written. No 248, 810, 821 or 280 is left except in the note that explains the script's `.txt` and one unrelated per-arm cell (248, line 294). |
| 6b: rerun agreement for standard errors of 1e12 or more | yes | Section 1 matches `rerun_one_configuration.py` lines 38-39. |
| 6c: two sentences given as what "the owner ruled" | yes | Both are now given as row 9.135's sentences with the owner's words beside them; all four strings are in the row on `origin/main` (section 4). |
| 6d: "not computed" cell | yes | 27 of 27, recounted from the 27 rows of the first table of section 3.3 (smallest ratio 0.53). |
| 6e: "hold on any graph" said of the gates' absorption | yes | Sections 2.5 and 5.4 now limit it to the one-value algebra and quote the verification's caveat, found word for word at line 151 of `E_identifiability_control.verify.md`. The remaining "hold on any graph" (section 4, point 4) is said of the rank-one and second-solution algebra only. |
| 7: inputs only in scratch (for the session) | noted | Section 9 says so. It stays the session's to act on (section 5 below). |

No finding was disputed by the fixer, and no line was added under the check report.

### 2. The text added or changed by the fix

Found by `diff` of the record against `fable_queue_1208/S2_fix_work/record_before_fix.md`. Every changed passage
was read; the claims in them were checked as follows.

| new claim | checked against | result |
|---|---|---|
| Control 2 as written at 1e-7, by group: share 1.00 for the one-value group in the six inert arms and for every group in the normalised inert arms; 0.00 for every group in the six live arms "one protein excepted", and for the two larger groups in the three raw inert arms | `table_control2_criterion.md` (written from `control2.json`, reproduced byte for byte by the check) | holds; the one exception is `inside/normalised/live/edge`, one value, c = r_p + 1 (0.01, both heads) |
| Whole world at 1e-7: raw inert 0.53, live arms pass | `table_control2_whole_world.md` | holds (live arms 0.00 to 0.02) |
| "Under the standard error with the gates free ... no arm has a protein located to within 1 pH" | `med.py` on `control2.json` | 0 of 10,152 readings below 1 pH, all arms and both heads |
| Control 3 second clause: 22 of 27 at one half, 12 at full size, no group of `inside/normalised/live/node` | the first table of section 3.3 | holds: the five cells below one half are 0.20, 0.47, 0.29, 0.22, 0.38 |
| Section 3.6: 15 of the larger groups' 18 cells at one half, exceptions 0.47, 0.22 and 0.38; 10 of 18 at full size | the same table | holds (six two-value and four three-or-more cells at 1.00 or more) |
| "27 of 27 cells with the edge gates off" on expected labels | the second table of section 3.3 | holds (smallest ratio 0.69) |
| One-value group per slot "0.44 to 0.56 in every arm" | the side-of-rest table, nine moving arms | holds |
| Nine further fits rising by 9e-14 to 8e-13 | `fix_check.py` run again | holds |
| The owner's words "starting value: mean pH across compartments in which it appears" (7 December 2026) and "sourced localization is fine" | row 9.135 on `origin/main` | both word for word, the first dated 7 December 2026 in the row |
| "rests on a docstring and a parameter shape, not on a traced forward pass" | `E_identifiability_control.verify.md` line 151 | word for word |
| The script's copy is on one channel; the package runs several | `results.md` lines 303-308 | holds |
| `control2.json` 13 MB, `control3.json` 17 MB | the files | 13.5 MB and 16.8 MB |
| Section 10's list of corrections | the diff | complete: every changed passage is listed, and nothing is listed that was not changed |

Sources, licences, identifiers, peer review: the fix fetched no page, relies on no licence, adds no identifier
(PMID, DOI, PMC, Ensembl, MAR, Reactome) and cites no new work. Rothenberg 1971 is still cited only through report
E, and nothing rests on it alone. The barred word does not occur in the record.

### 3. Minor points (none blocking)

1. **"The first clause is met in every group of those nine arms"** (section 3.6, first sub-bullet of "Together", and
   short answer 5), under the reading "no better than an unmoved centre". This holds pooled over the nine arms (0.50 /
   0.58 / 0.61 per protein against 0.45 / 0.58 / 0.67) and is what section 3.2 states as "No arm is clearly above its
   baseline in any group". Arm by arm it is not literally so: `inside/raw/live/edge`, two values, reads 25 of 36
   against the unmoved start's 21 of 36 (per slot 0.74 against 0.71), `inside/raw/live/node`, two values, 24 of 36,
   and `post_loop/raw/inert`, one value, 42 of 75 against 34 of 75. Each is inside the record's own interval of
   about +/- 0.16 (and about +/- 0.11 for 75). Suggested wording: "pooled, and in no single arm clearly above it
   (largest excess 25 of 36 against 21 of 36)".
2. **"the script's one-channel linear copy of the encoder and head"** (section 5.4) and **"one-channel copy of the
   head"** (section 2.5). The page says the propagation is the one-channel copy; the head is "the noisy-OR head's
   form with a deterministic gate" in place of a sampled hard-concrete gate, which is neither linear nor
   per-channel. In the same sentence "the package's encoder, with several channels and hard-concrete gates" puts
   the head's gates on the encoder. The caveat itself is right; the description of what was copied can be made
   exact from `results.md` lines 303-311.
3. **Section 10, item 1** says control 2 as written "is passed by every group of the six live arms"; short answer
   5 has "one protein excepted". Section 10, item 10 names "Sections 2.5 and 5.4", which is where the change was
   made; the check had named sections 4 and 5.4, and section 4's remaining "hold on any graph" is correct as it
   stands.
4. **`control2_standard_errors.py` and its `.txt`** in the record's folder still print the upper middle value as
   "median" (248, 810, 821, 280). The record says so under its table, so nothing is misstated; a reader of the
   `.txt` alone meets the older figures.

### 4. Rulings and the owner's words

- `origin/main` was fetched and is at `5a6cd996`; row 9.135 is unchanged since the check.
- All ten quotations of the row in the record (the eight the check found and the two the fix added) are in the
  row word for word. The header now says which words are the row's and which the owner's, and that is how the
  row has them.
- The record rules nothing. The criteria are stated as "proposed by the session's brief of 7 December 2026 and
  are not ruled by the owner". Sections 2.7 and 3.6 and short answer 5 give each outcome under a named reading,
  section 8 says "None is recommended", and no option of Q1 to Q10 is picked. The fix removed the two places where
  a reading was chosen.
- The record edits no decision row, config, code, bibliography or diagram.

### 5. The brief's questions

All still answered after the fix: control 2 per world, arm and group at 1e-7, 1e-4 and 1e-2 with the
second-solution, standard-error and no-mirror columns (sections 2.2 to 2.7); where the answer turns on the
tolerance and what "most" comes to under each reading (2.3, 2.6, Q2); control 3 with side of rest, B and B clean
drift, M4, Bernoulli against expected labels, the head gate free, the rising fits and the unsettled counts (3.2
to 3.6); what is by construction (4); fairness (5); the sample recomputed (1); faults (6); the row's two open
questions in the arms (7); the questions for the owner, the five the brief requires among them (8).

### 6. For the session

- The check's finding 7 stands as a matter for the session: `results.md`, `control2.json` and `control3.json` are
  only in the scratch folder `ph_controls_1207/`, and the code is on the unpushed local branch `ph-controls-1207`
  at `4b3b3806`. Once either is gone none of the record's scripts, the check's or this recheck's can be run again.
- The four minor points above can be applied by uniquely-anchored replacement; none changes a number or a
  question for the owner.

### 7. Files

- This report and its log: `docs/records/2026-12/ph_optimum_controls_reading_2026-12-08.recheck.md`,
  `.recheck.progress.md`.
- My scripts and outputs, in the session's scratch folder `fable_queue_1208/S2_recheck_work/`: `med.py`, `med.out`,
  `bgates.py`, `bgates.out`, `fix_check.rerun.out`, `fix_check2.rerun.out`; the row as read,
  `fable_queue_1208/S2_recheck_row9135.txt`.
- No page was fetched and no permission request was made, so there are no unanswered requests. No text addressed
  to an AI assistant was met. Nothing was committed, pushed or edited beyond this report and its log.
