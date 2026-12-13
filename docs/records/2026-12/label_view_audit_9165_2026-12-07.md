# Which recorded choices were made with real symptom labels or their scores in view? (decision 9.165, point 6; Fable pass, 7 December 2026)

Status: a research record, written and verified on Fable (Fable 5.2, `claude-fable-5-2`, no fallback) on 7 December
2026: an audit pass, a check of it by a second Fable pass the same day (verdict: "Holds with corrections"), and this
record, which applies every correction of the check in place (section 0.3) and adds every item the check found
missing where it belongs (section 0.4), each marked "(added by the check of 7 December 2026)". Nothing here is built or ruled:
`docs/open_decisions.md`, the registration, the configurations and the code are not edited, and sections 0.1 and 7
put questions and options to the owner, not rulings. In particular this record does not say which choices "stand"
and does not reopen point (6) of decision 9.165, which the owner closed on 7 December 2026 (section 0.1).

Commit read at: the audit read `main` at `ebd7f8a2`; the check read it at `f79c98c4` (`origin/main`, 1,948 commits,
not shallow), two commits later; this record's quotations and line numbers were confirmed again at `f79c98c4`, each
file read with `git show f79c98c4:<path>`. Line numbers below are those of `f79c98c4`. Read again on 8 December 2026
at `5a6cd996` (`origin/main`, 65 commits after `f79c98c4`) by the check of this record and by the pass that applied
its corrections: row 9.165 is unchanged, point (6) included, and the searches of section 6 for a later scored run
find none among those 65 commits (section 8). "Prereg" is
`docs/preregistration.md`, "research summary" is `docs/research_summary.md`, "runbook" is
`docs/confirmatory_runbook.md`, and "row" is a row of `docs/open_decisions.md`. Working log:
`label_view_audit_9165_2026-12-07.progress.md` beside this file (the audit's log, the check's log and the log of
this step). In sections 1 to 6, which keep the audit's text, "this pass" means the audit pass and "the check"
means the second pass.

No outside source was read by either pass: every quotation is from a file or a commit message of the repository,
word for word as the check confirmed it (about 110 quotations of the audit by exact substring, with whitespace,
backticks and bold markers normalised; the check's own quotations confirmed the same way in this step; the check of
8 December 2026 found 126 of the 140 quoted passages of 20 characters or more, in the record as it stood before
section 8 was added, in the repository at `f79c98c4` by its own search, the other 14 being the passes' own phrases,
one search pattern and the marker of the added entries). So no page
was saved, no source refused the reader, and no page text addressed to an AI assistant was met. One published work
is named, because the registration quotes it: Field and Welsh (2007), held in `docs/references.bib` as
`field2007bootstrapping`; neither pass read the paper, and nothing here rests on it. No bibliography entry is added.

No number here was measured by these passes. Every score, count and rate quoted was measured by the run named beside
it, on the graph and label table named beside it and on the date given; none is on the current (v5) graph with a
trained model, and under decisions 9.82 and 9.103 the early scores are history and not evidence about the current
graph or encoders. They are quoted only to show what was in view when a choice was made.

## 0. Summary

### 0.1 The statements this record is checked against, and how the row reads now

- Row 9.165 (line 275), point (6): "which choices already made with the training side's labels in view stand, since
  under cross-validation six of every seven scored rows were visible to them". At `ebd7f8a2`, where the audit read
  it, the row named no such choice and the point was open.
- At `f79c98c4` the row goes on, after point (6): "(**closed 7 December 2026: none**; the owner: "i didn't think
  there were any such choices", and "for point (6) just close as none")" (commit `e52b25a8`, 7 December 2026 15:01
  UTC, "Close 9.165 point (6): no choices were made with labels in view"; `f79c98c4` regenerates the pages). No
  other file the audit quotes changed between the two commits (the check: `git diff --stat ebd7f8a2..HEAD`, nine
  files, all row 9.165 and generated pages).

So the decision log now records the point as closed with "none", and this record, in list 1 (section 2), shows
choices that the repository links in its own words to real-label scores or to diagnostics of real-label training.
The two texts sit side by side. Which of them the owner means is the owner's to say (section 7, question 1); this
record only reports what the repository says.

Note, 8 December 2026: on `origin/main` at `5a6cd996` row 9.165 (line 275) is character for character the row of
`f79c98c4`. Point (6) still reads "(**closed 7 December 2026: none**; the owner: "i didn't think there were any such
choices", and "for point (6) just close as none")", and the row's status cell lists as open "the cross-validation
design, (1) to (5) and (7)". The row names neither this record nor any choice.

### 0.2 Short answer from the record

Runs that scored a model or a baseline against real symptom labels exist, all between 3 and 14 October 2026, none
on the current (v5) graph, none on the registered encoder as now ruled, and the owner retired every number from
them as evidence on 21 and 27 October 2026 (decisions 9.82, 9.103). After the first-family pilots (read on 8 October
2026; their stored predictions read again on 9 and 10 October) no trained model was scored on real symptom labels,
and no training diagnostic was read for a choice, as far as the repository records; the last baseline-kind scoring
is the leakage-only adversary of 14 October 2026 (section 6 gives the searches of both passes). Training steps were
taken on real tables after that, on about 10 October and on 17 October 2026, for timing only, with no validation
and no score (section 1c). But the record does link a number of choices to the early runs in its own words, and
several of them are still in the registered model or the registered scoring (section 2). Whether the owner counts
those as "choices made with the labels in view" was the question of 9.165 (6); the repository alone does not show
that the list is empty.

### 0.3 The check's corrections and where each is applied

| | Correction | Applied in |
|---|---|---|
| C1 | "No model was trained on real symptom labels after 9 October 2026" was too strong: training steps were taken on real tables after that date, for timing only. What the searches support is that no trained model was scored and no training diagnostic was read for a choice after the first-family pilots | section 0.2; section 1c, the timing bullet; section 5; section 6 |
| C2 | The v5 timing run was misdated: commit `c2650fae` is of 17 October 2026, so its tables are those of 17 October, not "the 20 October-era" build | section 1c, the timing bullet |
| C3 | The timing runs are the likeliest referent of the review sentence the audit left "not corroborated"; this is a reading, not a finding | section 6, second bullet |
| C4 | "No held-out set exists on the v4 or v5 tables" needed a qualifier: right in the registered sense, but a membership file on v4 existed by 12 October 2026 01:27 UTC (11 October in the commit's own time zone) | section 1, second paragraph; section 5 |
| C5 | "Neither [lockbox] was ever scored" is right for scores and is not "no lockbox label was read": label counts of lockbox rows are on the record | section 1, second paragraph; list 3, entries 11 and 13 |
| C6 | List 2 entry 9: "the ruling quotes no score" was narrower than row 9.35, whose proposal is anchored on measured real-label half-widths | list 2, entry 9 |
| C7 | Section 6 understated what was not read: the decision table of the research summary runs to line 473 and the audit read to line 360 | section 6, the paragraph after the reading list |
| C8 | One quotation was run together: the half-width sentence of list 1 entry 10 is a lead-in and two bullets in the registration (lines 645-647); the words are right | list 1, entry 10 |
| C9 | Six line numbers were off: prereg 163-165 is line 170; 96-99 is line 103; 121-123 is line 120; 1929-1933 is line 1953 for the second quotation; "neither rule pick is applied" is at line 368, not 364; the list "Numbers retired on 27 October 2026" has its heading at research summary line 173 | list 1, entries 3 and 13; list 3, entries 2 and 4; section 1, first paragraph |
| C10 | Section 0's "The row names no such choice" is true of `ebd7f8a2` and out of date at `f79c98c4`, where point (6) is closed as "none" | section 0.1 |

Everything else the check tested it confirmed: the decision-row line numbers (4.6 at 60, 9.35b at 153, 9.59 at 179,
9.82 at 202, 9.90 at 210, 9.92 at 212, 9.104 at 224, 9.130 at 250, 9.150 at 252, 9.160 at 270, 9.165 at 275), the
review's lines 62-76 and 353-354, runbook lines 38 and 147, the pilots record's lines 58-59, the commit dates
(`d0b51894` and `f6985fc7` 6 October, `1687e091` 7 October 00:12 UTC, `9f574c91` 7 October 23:43 UTC, `c2650fae`
17 October, `5c211d7e` 22 November 2026) and the `drawn_at` field of `configs/lockbox_v2.json`. What the check did
not recheck is in section 6.

### 0.4 Items the check found missing and where each is added

| | Item | Added as |
|---|---|---|
| A | The strength of the rewiring control, 50 swaps per edge, set after slice random-walk scores on real labels | list 1, entry 14 |
| B | The free fraction as a reported stratum, argued from kept-positive counts that include a lockbox member's | list 3, entry 13 |
| C | Flux sampling dropped from the confirmation, with a share of kept pairs as part of the reason | list 3, entry 14 |
| D | Four choices in the part of the research summary the audit did not read (lines 363-473), found by keyword only | list 3, entries 15 to 18 |
| E | Source choices measured against the labels: rows 9.93, 9.73 and 9.48 | list 3, entries 19 to 21 |

### 0.5 What this step found while applying them

Three small things, none of which changes a finding:

- The check's item D quotes the research summary's line 377 with the bracket closed early. The line reads "on v4 a
  drug's total input and its number of kept positive pairs have a rank correlation of 0.06 (222 drugs, p = 0.41;
  means 4.7, 5.1 and 5.6 at an input of 1, 2 and 3)". List 3 entry 16 quotes it as it stands.
- The check cites the catatonia sentence at prereg lines 602-603; at `f79c98c4` it is at lines 604-605.
- The audit's list 2 entry 3 cited "Which means don't drop proteins" at prereg lines 364-366; at `f79c98c4` the
  passage runs over lines 366-368. This is not in the check's table and is corrected in place.

The worktree `land-1204` that both passes read had, when this record was written, two local commits past
`f79c98c4` (`6c70cdfa` and `12b44b32`, recording rulings of decision 9.135 and regenerating the pages). They touch
row 9.135 and one line of `docs/experiment_design.md` that this record does not quote, and nothing here is read
from them.

Note, 8 December 2026: both commits are on `origin/main` now (ancestors of `5a6cd996`), and row 9.135 (line 256)
carries further rulings of 7 December 2026, which begin "**Ruled 7 December 2026, the fallback for an enzyme with no
measured human optimum, which replaces the compartment's resting pH as its centre**". They concern the pH optimum
of an enzyme and none of the choices listed here; this record still quotes nothing from that row.

## 1. Runs that trained on or scored against the real symptom labels

"Slice" is `data/processed/graph`, the metabolic slice (24,185 nodes, 94,786 edges in release v0.4; 451 gene
perturbations, 10 symptoms, 861 pairs). "v0.4 full" is `graph_full` of release v0.4 (33,964 nodes, 255,367 edges).
These identifications are the repository's own (`docs/research_summary.md`, the list "Numbers retired
on 27 October 2026", whose heading is at line 173). Dates are the generated page's first and last commit (`git log --follow`).

No lockbox existed before 7 October 2026 23:43 UTC (commit `9f574c91`, `configs/lockbox_v1.json`), and the lockbox
that the registration ended with, `configs/lockbox_v2.json`, was drawn 8 October 2026 07:38 UTC on
`evidence_full_v2` (its own `drawn_at` field; commit `6af9eb11`). Neither was ever scored
(`docs/records/2026-11/design_review_2026-11-20.md` lines 353-354: "lockbox_v2 was drawn on 8 October on
evidence_full_v2 and has never been scored"; `docs/confirmatory_runbook.md` line 38: "no lockbox run has been made
on either"). "Never scored" is a statement about scores; it does not mean that no lockbox label was read: label
counts of lockbox rows are on the record (list 3, entries 11 and 13). No held-out set in the registered sense exists
on the v4 or v5 tables (runbook line 28: "The held-out set is not drawn"). A membership file on v4 did exist by 12
October 2026 01:27 UTC: `docs/generated/comparative_checks.md` line 22, "Sides are read from
`data/processed/label_review/held_out_perturbations_v4.csv` (membership only)" (commit `6d7d7d61`, whose date is 11
October 2026 in the commit's own time zone; the page was `docs/comparative_checks.md` then, with the sentence at its
line 16). The check did
not trace how that file was drawn or what else read it, and it stays untraced here. So "development side only" below means "the rows that
were development rows of lockbox_v1 or lockbox_v2 at the time"; for every run before the draw, and for every run on
v4 or v5, the run saw all rows.

### 1a. Trained models scored on real labels

| run | dates | graph and labels | rows seen | what was scored | page |
|---|---|---|---|---|---|
| Slice sweeps B3 (sigmoid head) and B6 (noisy-OR), 18 configurations, five disease-cluster folds | 3 to 8 Oct 2026 | slice; slice evidence table | all 451 slice genes, out-of-fold (85 of them were later members of lockbox_v1 and stayed in lockbox_v2: prereg line 761, "85 perturbations of lockbox_v1 that stay are slice perturbations") | macro and micro AUPRC, per fold, pooled, within degree strata | `docs/generated/phase3_main_model.md`, `b6_*_modules.md`, `b6_module_diagnosis.md`, `twin_comparisons.md`, `neuronal_variant_comparison.md`, `score_by_pathway_split.md`, `score_by_module_coverage.md`, `score_by_layer_contact_neuronal.md` |
| Slice descriptor arms and treatments (plain, seed_masked, zero_init_slow, three block drops), graph reliance | 8 Oct 2026 | slice | all 451, out-of-fold | AUPRC twins; AUPRC lost on a test-time rewired graph | `descriptor_rule.md`, `descriptor_treatments.md`, `graph_reliance.md` |
| Slice module-fix arms (weighted leak start; fast leak) | 8 Oct 2026 | slice | all 451, out-of-fold | module-health readings and AUPRC | `module_health_results.md`, `module_health_fast_leak_results.md`; rule `docs/module_health.md` |
| Slice gene-and-protein split arms | 8 Oct 2026 | slice, split graph | all 451 | AUPRC | `docs/records/2026-10/gene_protein_split_results.md` (cited at prereg line 925; the record itself was not opened in this pass) |
| Slice auxiliary laboratory-loss arms | 7 Oct 2026 | slice | all 451 | symptom AUPRC with and without the loss; held-out laboratory sign AUROC | `docs/experiment_design.md` section 5.4 |
| Two full-graph message-passing pilots, interrupted after one epoch | 3 and 6 Oct 2026 | "the full graph and evidence of that date" (3 Oct); `graph_full` with `evidence_full` (6 Oct) | validation rows, before any lockbox | printed validation macro AUPRC 0.366 and 0.310 | prereg lines 144-148 |
| First-family development pilots, four configurations, fold 0, seed 0 | 8 Oct 2026 | `graph_full_neuronal`, `evidence_full_v2`, better_v1 selection | development side of lockbox_v1: 837 training, 140 validation, 245 test | macro and micro AUPRC against the development baselines; validation losses | `docs/records/2026-10/confirmatory_pilots_development.md`, `docs/records/2026-10/best_epoch_zero.md`, `set_aside_pair_sensitivity.md` (9 to 10 Oct, same pilots' stored predictions) |

About the two interrupted pilots the registration says (prereg lines 146-148): they "printed validation macro
AUPRC 0.366 and 0.310 on perturbations some of which are now in the lockbox ... No full-graph model has scored a
test set."

The second confirmatory family never trained: prereg line 1072, "No lockbox run and no second-family development
run has started"; runbook line 147, "v2_development (second family; registered 8 October 2026, stopped before it
trained anything and paused". The owner then held all reruns (research summary line 312: "don't rerun the same
pilots until we've completely nailed down the design options", 9 October 2026).

### 1b. Baselines and label-only predictors scored on real labels (no trained encoder)

| run | dates | graph and labels | rows seen | page |
|---|---|---|---|---|
| Slice baselines, gene-wise and disease-cluster grouping, permuted labels, time split, subsystem hold-out | 3 Oct 2026 | slice | all 451 | `phase2_baselines.md`, `phase2_baselines_disease_cluster.md` |
| Full-data baselines | 3 to 6 Oct 2026 | v0.4 full; 1,417 perturbations, 11 symptoms | all rows, before any lockbox | `phase2_baselines_full_gene.md`, `phase2_baselines_full_disease_cluster.md` |
| Full-data baselines on the expanded labels | 7 Oct 2026 | `evidence_full_v2`; 1,539 perturbations, 22 symptoms | all 1,539, "run before the lockbox was drawn" (commit `9f574c91`), so the 317 later lockbox rows were scored out-of-fold | `phase2_baselines_full_v2.md` |
| Precision folds (`experiments/estimate_holdout_precision.py`): baseline-minus-baseline half-widths on five 20 percent folds | 7 to 8 Oct 2026 | `evidence_full_v2` | "drawn over all 1,539 perturbations, as were lockbox_v1's members" (prereg line 760) | prereg lines 214-220 |
| Development baselines | 8 Oct 2026 | `evidence_full_v2` | 1,222 development rows of lockbox_v1 | `phase2_baselines_full_v2_development.md` |
| Pseudo-lockbox checks: group bootstrap (10 draws); perturbation-type offset (200 draws) | 8 Oct 2026 | `evidence_full_v2` | development rows of lockbox_v1 only | prereg lines 640-686; `perturbation_type_offset.md` |
| Random-walk rewiring nulls, directed walks, trained readout on walk distributions | 7 to 8 Oct 2026 | slice | all 451 | `rewiring_null_distribution*.md`, `directed_random_walk.md`, `trained_diffusion_readout.md` |
| Leakage-only adversary, 20 pseudo-draws of the item 25 rule | 14 Oct 2026 | `graph_full_neuronal_split_binders_drugs_v4_enzymes`, `evidence_full_v4`, better_v2_full_v4 | all rows of the v4 table (no held-out set exists on v4) | `leakage_only_adversary.md`; decision 9.35b |

The check did not recount the cells of tables 1a and 1b beyond the pilots record, the lockbox files and the dates of
the generated pages: fold counts, "18 configurations" and "30 five-fold slice runs" are the audit's reading and
were not confirmed a second time.

### 1c. What the brief named as leads and what the record shows for each

- **B6 module runs, phase 2 baselines, module health:** real labels, slice or v0.4/v2 tables, 3 to 8 October 2026
  (above).
- **Slice pilots (9.82):** real labels; retired as evidence. Row 9.82 (line 202): "Findings 5, 13 and 14 of
  `docs/research_summary.md` were measured on the slice pilot between 6 and 8 October 2026 ... They stay in the
  research summary as the record of that pilot and are not cited as evidence about the current graph or encoders."
- **Layer-1 refits:** synthetic. Row 9.160 (line 270): "synthetic worlds only, on the layer-1 refit with the
  activation price".
- **Evidenced-negatives arm (9.92):** counts of sources, no trained run found. Row 9.92 (line 212): "built behind
  label-selection flags that are off by default"; `label_negative_sources_measured.md` line 5: "Nothing here is
  registered: each source enters a label selection only under its own flag."
  Note, 8 December 2026: at `5a6cd996` the row has the same heading and goes on "**Ruled 7 December 2026: a
  perturbation with no label-grade positive enters the perturbation set with its evidenced negatives alone**"; its
  status cell calls that ruling "registered as amendment item 41, not built". A ruling on which rows are labels, not
  a run: the searches of 8 December 2026 find no trained or scored run behind it (section 8).
- **`configs/lockbox_v2.json` in 9.130:** membership only. Row 9.130 (line 250): "membership read from
  `configs/lockbox_v2.json`, no outcome read".
- **November and December work:** planted or untrained. `exposure_ramp_pilot_2026-11-27.md` line 3: "on planted
  networks only. **No graph build was read.**"; commit `5c211d7e` (22 November 2026): "No finished run is on disk
  on 22 November 2026, so nothing has been diagnosed yet"; row 9.119 (7 November 2026): "It needs a fitted model,
  so it waits on the first v5 training runs"; the `planted_*` and `*_synthetic` pages of `docs/generated/` each
  carry "from synthetic worlds built by the script (no data file)" in their stamp.
- **Training steps taken for timing only (about 10 October and 17 October 2026):** gradient steps were run on real
  tables twice after the first-family pilots, to time them, and nothing was scored. The first:
  `docs/data_layer_rebuild.md` lines 179-181, "`run_main_model.py --timing-batches 6` on the drug entry variant with
  the rebuilt tables ... It runs six training steps and exits: no split directory, no validation, no score" (the
  section the research summary's row of 10 October 2026 cites; the passage entered the file in commit `7bb18fd5` of
  10 October 2026). The second: the same file, lines 288-292, "Addition, 17 October 2026 ... `run_main_model.py
  --timing-batches 4` on `graph_full_neuronal_split_binders_drugs_v5` with the v5 tables ... fold 0 and batch 16",
  and commit `c2650fae` (17 October 2026 04:27 UTC: "31 to 34 s a training step"), which records no score. Those
  tables are the v5 tables of 17 October 2026, three days before the build that row 9.106 calls "the build of 20
  October 2026".

## 2. List 1: choices the record states to follow from real-label scores or from diagnostics of real-label training

Each entry: the choice, the passage linking it, which rows the run saw, and what the record says of its status
today. "Diagnostics of training" (gate travel, leak values, validation loss) are kept in this list and marked,
because they are outputs of a model fitted to the real labels even where no test score is quoted.

1. **The disease-cluster grouping of the gene side.** `docs/experiment_design.md` section 6.1 (line 230): "The
   disease-cluster grouping is the default from version 0.4: HPO annotations are made per disease, genes of one
   disease inherit identical symptom profiles and often share reactions, and under gene-wise grouping the
   random-walk baseline reached a per-fold macro AUPRC of 0.347 against 0.234 for popularity, while under
   disease-cluster grouping it reached 0.293 against its own label-permutation control of 0.284
   (docs/generated/phase2_baselines_disease_cluster.md). The gene-wise number was mostly leakage." Research summary
   line 266: "gene-wise grouping leaked through shared diseases (finding 1)". Run: slice baselines, 3 October 2026,
   all 451 genes. Status: in force; `held_out_fraction` in `configs/registered_rules.json` reads "the genes by the
   registered disease-cluster grouping". The passage gives a label-free reason as well (annotations are made per
   disease). The effect of this choice is to remove leakage, which lowers scores.

2. **The slice is a pilot and does not trigger the failure criterion; no component is dropped on it.** Prereg lines
   46-56: "Amendment of 7 October 2026, written after the monogenic-slice results were seen. Nothing here was
   posted before those results, so the amendment is disclosed as made after them ... Its result, that no trained
   configuration beats the random walk, does not trigger the failure criterion above, and no component (the
   linear-response encoder, the pathway modules, the node descriptors) is dropped on its strength. This is the
   user's decision of 7 October". Run: slice sweeps. Status: in force, and reinforced by 9.82 and 9.103.

3. **Separate learning rates for the noisy-OR links, leaks and module biases (links 0.02, leaks 0.0002).** Commit
   `d0b51894` (6 October 2026): "With one faster rate for links, leaks and biases together, the leaks grew past the
   symptom base rates within six epochs and absorbed the signal before the links could (fold 0 of
   b6_mechanistic_expected_gate_fast_scalars: test macro AUPRC 0.223, largest link 0.26, best epoch 6). Each of the
   three now has its own rate". Commit `f6985fc7` (6 October 2026) gives the diagnosis behind the faster link rate
   and the expected-gate evaluation ("On the slice, every B6 fold's links moved as far as Adam allows"). Run: slice
   B6, a test score of one fold is quoted. Status: the values appear in the confirmatory specification (prereg
   line 170: "with link, leak and gate learning rates 0.02, 0.0002 and 0.05") and item 23 (lines 1772-1777)
   lists "the noisy-OR initialisation and learning rates" among the registered defaults.

4. **The support gates' own learning rate, 0.05.** `docs/experiment_design.md` section 5.5 (line 210): "in all 30
   five-fold slice runs of the noisy-OR head (six configurations), the median gate log-alpha had moved 92 to 100
   percent of the distance Adam allows by the best epoch ... so supports were still shrinking when early stopping
   ended training ... The gates therefore get their own time scale". Research summary line 274: "with the shared
   rate, supports were still shrinking at early stopping (finding 6)". Run: slice B6; a training diagnostic, not a
   test score (the "best epoch" is set by validation loss on real labels). Status: as entry 3. Decision 9.119
   (ruled 7 November 2026) and 9.158 replace the gate parameterisation with grown and re-formed supports, ruled and
   not built; whether a gate learning rate survives in that design was not traced in this pass.

5. **The leak starts at each symptom's loss-optimal constant (`--start-at-weighted-optimum`).** Prereg lines
   842-845: "on the first family's pilots the noisy-OR leaks stayed at the raw base rate, 0.061, against a
   loss-optimal constant of 0.204, and the modules supplied the difference; the sigmoid head reached the constant
   within the first epoch; no pilot's best validation loss fell below that of a constant per-symptom prediction".
   Lines 869-870: "Leak start (the user, the same day: "Ya. Start at the optimum."). The second family's noisy-OR
   configurations and their no-descriptor ablations carry --start-at-weighted-optimum". Run: first-family
   development pilots, 8 October 2026, development rows of lockbox_v1 on `evidence_full_v2` (training and
   validation diagnostics; `best_epoch_zero.md` line 6: "No lockbox output and no score of the second family was
   read"). The slice test of it then failed its own rule: `docs/module_health.md` (added 27 November 2026), "By
   their own readings of that day neither passes the rule for either encoder ... since amendment item 23 (13
   October 2026) `--start-at-weighted-optimum` is the trainer's default and part of the registered model". Status:
   in force. The constant itself is computed from the fit rows' label rates at fit time (see list 3, entry 3).

6. **The early-stopping validation set: oversized groups stay in training, the fold rotates with the seed, and the
   stopping metric stays the validation loss.** Prereg lines 408-409: "the early-stopping validation set (a defect
   found by diagnostics of the development pilots; the user allowed a change of the stopping rule the same day, if
   needed and if differences in fold prevalence could be shown not to interfere)". Lines 432-435, on keeping the
   loss: "Not needed: the message-passing sigmoid pilot, which the loss stopped at epoch 0, scores macro 0.142 and
   micro 0.233 on its development test at its last state (epoch 8), against 0.131 and 0.257 at the selected state.
   (ii) Too noisy to choose an epoch". The rotation (lines 633-639, 696-706) is argued from group sizes and
   positive counts per validation set, not from scores. Run: first-family development pilots (a development-fold
   test score is quoted). Status: `validation_fold_rule` is registered; prereg line 2542 keeps "validation loss
   with patience 8 and at most 60 epochs"; 9.165 (3) already reopens where early stopping sits.

7. **Popularity and degree-scaled popularity join the confirmatory baselines.** Prereg lines 189-191: "popularity
   and degree_popularity are added because they score highest on the full graph
   (docs/generated/phase2_baselines_full_v2.md)". Run: full-data baselines of 7 October 2026 on all 1,539
   perturbations of `evidence_full_v2`, before the lockbox was drawn, so the rows later in both lockboxes were
   scored. Status: in force (the "closed registered baseline set", prereg line 798). The effect is a harder
   comparator.

8. **Degree is handled in scoring (within-degree-strata readings), not by a learned degree term.** Commit
   `1687e091` (7 October 2026): "a model-side degree term learns nothing there: learned per-symptom slopes reached
   0.239 per fold, a shared slope 0.246, against 0.259 for degree-scaled popularity. The learned-slope runs are
   retired." Run: slice. Status: the two within-strata readings are among H1's four direction conditions (prereg
   lines 786-787).

9. **A confirmatory baseline per perturbation type.** Prereg lines 659-677: "Over labelled development pairs the
   base rate is 0.159 for drugs and 0.063 for genes ... draws 200 pseudo-lockboxes of 39 drugs and 154 genes from
   the development set, fits the predictors on the rest and scores the four H1 readings as the scorer does ... The
   fold-0 development pilots show the effect in reverse ... the message-passing sigmoid pilot's macro AUROC is
   0.343 over all test perturbations against 0.409 and 0.457 inside genes and drugs". Decision 4.6 (line 60):
   "Closed 13 October (the owner: "4.6: sure, more comparator baselines is better")". Run: development rows of
   lockbox_v1; a label rate, baseline scores and one pilot's AUROC. Status: built (item 32a, prereg line 2210). The
   effect is a harder comparator.

10. **The deciding bootstrap resamples leakage groups.** Prereg lines 640-647: "A check on development rows only
    drew 10 pseudo-lockboxes ... fitted the baselines on the rest, and bootstrapped the three
    baseline-minus-baseline differences"; then, at lines 645-647, a lead-in and two bullets: "Median 95 percent
    half-widths:", "resampling perturbations: 0.030 (macro) and 0.028 (micro)" and "resampling whole groups: 0.037
    and 0.047". Line 640: "Decided by the user on 8 October 2026
    (amendment below, the group bootstrap decides)". Run: baselines only, development rows of lockbox_v1. The
    stated reason is dependence within a group (Field and Welsh 2007, `field2007bootstrapping`, quoted in
    the registration at lines 657-658; neither pass read the paper); the measured widths accompany
    it. Status: `bootstrap_unit` = group is registered. The effect is a wider interval. (The `means` text of
    `bootstrap_unit` in `configs/registered_rules.json` gives a different origin, the leakage-grouping passage of 7
    October; the two are not reconciled here.)

11. **The auxiliary laboratory-label loss stays an ablation arm.** `docs/experiment_design.md` section 5.4 (line
    206): "symptom accuracy is 0.264 per fold with the loss against 0.266 without it ... The auxiliary labels are a
    tenfold increase in supervision that adds no information, so they stay an ablation arm". Run: slice. Status:
    not in the registered model.

12. **The floors of H1 (history; removed).** The 0.041 and 0.028, then 0.032 and 0.043, were read off
    baseline-minus-baseline half-widths on real labels (prereg lines 214-220, 773-831). Line 830: "The scores of the
    first family's fold-0 development pilots were visible when the floors moved. The floors follow from the measured
    widths by a fixed rule (plus 0.005), not from those scores". Status: removed 15 October 2026 (`floor_rule` =
    none). Listed because the registration itself discloses the visibility.

13. **Choices conditioned on real-label scores that were registered and then not applied or not run** (history):
    the descriptor drop rule (prereg lines 234-251; its drop branch "is withdrawn", line 267); the descriptor
    treatment rule (lines 302-312; "neither rule pick is applied", line 368); the head choice on development folds
    (lines 723-734; "No head is chosen on the development runs: experiments/choose_heads.py stays as a record and
    is not run", line 858); graph paring "only if the development pilots do not beat the development baselines"
    (lines 404-406; "nothing has been started on it", `confirmatory_pilots_development.md` lines 58-59); rank 4 of
    item 8 "if the development runs show the nine underfitting" (line 1353; no development run followed); the clamp
    check of item 19 (lines 1650-1658; same).

14. **The strength of the rewiring control: 50 swaps per edge** (added by the check of 7 December 2026).
    `docs/records/2026-10/graph_content_null_results.md` lines 19-40 (7 October 2026; slice, 451 perturbations,
    random walk, one run and one seed): the real graph scores 0.293 macro AUPRC per fold; "rewired, 2 swaps per edge
    | 0.272"; "rewired, 50 swaps per edge | **0.250 ± 0.033**"; "At two swaps per edge the rewiring barely moved the
    score ... At fifty swaps the real graph beats the rewired one by 0.043 per fold"; line 217,
    "experiments/run_baselines.py now defaults to 50 swaps per edge". Research summary line 275: "Rewiring control at
    50 swaps per edge with a null of 20 draws on the slice | 2 swaps per edge left the graph under-mixed (finding
    8)". The value entered the confirmatory specification the next day: prereg line 181, "the graph rewired within
    each relation with 50 attempted swaps per edge", and line 520, where the scorer refuses a rewired run that "used
    another number of swaps per edge than 50". Run: slice random walk, 7 October 2026, all 451 genes. The record
    gives a label-free reason as well (line 37: two swaps is "below the rewiring function's own default of ten and
    far below what the configuration-model literature treats as mixed"; the passage names no work). Direction: a
    better-mixed null makes the real-minus-rewired difference of H2 larger, so unlike entries 1, 7, 9 and 10 this
    one does not make the test harder. Status: not traced. The check did not establish whether 50 is still the
    registered value after items 20 to 40, and this record does not either.

## 3. List 2: choices made after real-label runs, where the record states no link to the scores or states another reason

1. **The sigmoid head is dropped; the noisy-OR head is the tested head** (8 October 2026). Made the day the
   first-family pilots were read. Stated reason, prereg lines 861-862: "only the noisy-OR head has modules that can
   be read as pathways". The scores pointed the other way on the one fold read: linear-response sigmoid 0.241 macro
   AUPRC after refit against 0.152 for linear-response noisy-OR (`confirmatory_pilots_development.md`, table "Fold
   0 development scores").
2. **`seed_masked` in both encoders** (item 21, 13 October 2026). The option was built for, and scored in, the
   slice treatment arms of 8 October; the restricted rule had picked it for message passing only. Stated reason,
   prereg line 1701: "it HAS to use seed_masked to be physiological and to avoid signal leakage"; "This replaces
   the reading of the treatment rule of 8 October".
3. **The node descriptors stay; no arm drops the protein block** (8 October 2026). Made after the slice descriptor
   scores, against the rule's picks. Stated reason, prereg lines 366-368: "Which means don't drop proteins" and
   "It's to be able to use the graph to determine what the pathways for symptoms are".
4. **The confirmatory family moves to the gene-and-protein split graph** (9 October 2026), after the slice results
   of the split were recorded on 8 October (commit `0adbf5a5`). Stated reason, prereg lines 894-895: "everything
   that physiologically makes sense"; line 925: "The slice reading ... is not evidence against this change".
5. **Refit on training plus validation after early stopping** (8 October 2026). Stated reason, prereg lines
   448-450: the owner's objection that "the baselines fit on every development perturbation while the models leave
   out their early-stopping validation set". No score is cited.
6. **Micro AUPRC beside macro, both required** (7 October 2026, after the slice results). Stated reason, research
   summary line 278: "symptoms below five positives in a test set still count".
7. **Patience 8, at most 60 epochs, five seeds, 4,000 resamples, the 8 modules and the noisy-OR initial values
   (module bias -3, gate noise 0.5)** in the confirmatory specification of 8 October 2026 (prereg lines 163-171).
   Written after the slice sweeps; this pass found no passage giving their origin. `num_bootstrap` is traced in
   `configs/registered_rules.json` to the specification itself ("No decision row carries the resample count").
8. **The linear-response encoder as the one tested model** (decision 9.77, item 34b, 22 October 2026). Stated
   reason in `tested_models`: "only the linear-response encoder has a closed-form steady state". Row 9.82 records
   that a session's argument from the slice scores about "which encoder to keep" was "Withdrawn".
9. **The 9.35 leakage ceiling (one standard error of the adversary's reading)**, ruled 24 November 2026 after the
   adversary was scored on the v4 labels (9.35b, 14 October 2026). The rule was proposed in row 9.35 before 9.35b
   was measured. The ruling quotes no score of the adversary, but the row's proposal is anchored on real-label
   readings (row 9.35, line 151): "(iii) the **measured** paired-bootstrap precision of the readings, half-widths
   0.019 to 0.063 macro (median 0.041) and 0.018 to 0.041 micro (median 0.028)". Those are the
   baseline-minus-baseline half-widths of the precision folds (all 1,539 rows of `evidence_full_v2`; table 1b). The
   rule adopted ("one standard error of that reading") is not one of those numbers, which is why the entry stays in
   this list. Its calibration, by design, scores the adversary on real labels of
   "development-set pseudo-draws"; with no draw under 9.165 its place is point (2) of that row.
10. **Every modelling ruling from 13 October 2026 onward** (items 20 to 40; decisions 9.16, 9.81, 9.112, 9.119,
    9.150, 9.153, 9.157 to 9.161 and the rest). They follow the early runs in time. In the rows and items read for
    this pass (section 6) none cites a real-label score, and the ones read state a physiological reason, a graph
    count, or a planted-world reading. This is a statement about what was read, not a proof for all 208 rows.

## 4. List 3: choices set from label statistics, without predictions

Rates, counts and overlaps of the labels themselves. All were computed over every row of the table in force at the
time unless the entry says otherwise, so under cross-validation every scored row contributed to them.

1. **Which pairs are labels at all (the "better" selection).** Prereg lines 68-87: gene pairs at HPO frequency 0.30
   or more, medication pairs at label frequency 1 percent or more or in both SIDER and OnSIDES; "from evidence
   properties only (grade, frequency qualifier, provenance, layer contact), never from any model's predictions"
   (lines 60-62). Fixed 7 October 2026 with the kept counts in view ("keeps 1,735 of 3,260 positive pairs").
2. **The symptom list and its crosswalk exclusions.** Prereg line 103: "Two were found by looking at which genes
   a term supplies: Eye poking ... and Inappropriate laughter". Parkinsonism as the 24th symptom, research summary
   line 327: "it brings 273 evidence rows, 256 selection rows and 138 kept positives ... which clears the macro
   average's" threshold. The finer constructs of 9.58 and 9.61 were not read in this pass.
3. **The leak's starting value and the labelling propensity.** The leak starts at "its symptom's loss-optimal
   constant" (prereg line 870), a function of the fit rows' label rates. Decision 9.90 (line 210): "**pi_0 = 0.2,
   the registered negative weight read as the small-f limit, was tried first and fails on the data**: on v5 the
   labelled share is 0.68 for intellectual disability among the genes and 0.87 for somnolence among the drugs, and
   a toy run froze its edge gates at the saturated start ... The default ... is `pi_0(t, s) = w + (1 - w) r(t, s)`,
   w = 0.2 and r(t, s) the labelled share of type t's counted pairs of symptom s on the fit rows". Two exposures of
   different kinds: the value is recomputed on each fit's own rows (inside the fold), while the form of the rule
   was chosen with the whole v5 table's label shares in view (22 to 24 October 2026; that table is the 20
   October-era build, decision 9.106).
4. **Which symptoms are scored.** `minimum_positives_to_score` = 5; prereg line 120: "every symptom with at
   least five kept positive pairs in the whole data". Item 25 b2 (line 1929, and line 1953 for the count): "A symptom is scored only when
   both sides of the split support it ... Over 100 draws ... a mean of 0.12 symptoms lose every training positive".
5. **Leakage grouping that joins a medication to its target genes.** Prereg lines 134-141: "69 of the 73 drugs that
   target a labelled gene had such a gene in another fold, and 66 of the 418 kept drug positives were also kept
   positives of such a gene. Where a labelled target gene is positive for a symptom the drug is positive in 67 of
   242 pairs (0.28), against 0.17 over all labelled drug pairs. Every full-graph run therefore uses the grouping
   disease_cluster_and_targets". A label co-occurrence statistic over all rows; the effect is to remove leakage.
6. **The per-type popularity baseline's motive** (list 1, entry 9): base rates 0.159 and 0.063 on development rows.
7. **Item 8, which relations get a rank-2 factorisation.** Prereg lines 1346-1352: "the nine relations that 2,100
   or more development training pairs reach ... The rank follows the number of training examples that reach a
   relation ... they are measured on development perturbations only". A count of labelled pairs, not their values.
8. **Equal shares per medication in the loss, and the placebo negative weights.** Item 3 (prereg lines 1150-1160):
   "`n_effective / (n_effective + 214.39)` ... 214.39 the median effective size over the **25 drugs** that state
   both arm sizes". A property of the trials behind the labels, not of label values.
9. **The Open Targets class weight 0.45** (fallback arm only). Prereg lines 1484-1490: "as grade B's 0.6 times the
   class's measured agreement with the study's own labels, 54 of 71 testable ... The agreement does not reproduce.
   On the capped table it is 0.6418, 43 of 67".
10. **Reliability of sources (9.55, 9.56, 9.59).** Fitted on report matrices of the label table; 9.59 (line 179):
    "fitted on the training-fold perturbations only against the label table, never on the lockbox". Inside the fold
    by construction; the grouping of items was chosen on the whole table (commit `7f386a40`).
11. **The lockbox strata and lockbox_v2** (moot under 9.165): drawn by "groups holding a drug with a kept
    positive"; prereg lines 755-757, "the label counts the file records ... which the user saw with the precision
    estimate before deciding. No model output on a perturbation that enters the lockbox entered any decision".
    Label counts of lockbox rows were read, though no lockbox score was: `configs/lockbox_v2.json` itself holds
    `kept_positive_pairs` 397 and `kept_positives_by_symptom`; prereg lines 604-605, "Catatonia is a column only
    because one lockbox perturbation has a set-aside catatonia pair"; and entry 13 below, where one lockbox member's
    kept-positive count is printed.
12. **Module reach rule (item 39, decision 9.150).** Counts perturbation sources over training rows; it reads which
    perturbations are in the table, not their labels (row 9.150: "The rows counted are the training rows only").
    Listed so it is not mistaken for a label statistic.
13. **The free fraction is a reported stratum, not a feature of each compound** (added by the check of 7 December 2026). Research
    summary line 325 (9 October 2026): "the free fraction becomes a reported stratum, not a per-drug feature, and
    the carriage edges stay as they are | the 11 orosomucoid-carried drugs hold 23 of the study's 2,211 kept
    positives, 1.0 percent, and 7 of the 11 hold none, the lockbox one among them, while fentanyl alone holds 12 ...
    exactly where labels are denser (273, 374, 417 kept positives across the coverage terciles)".
    `docs/generated/orosomucoid_label_stake.md` (first committed 9 October 2026, commit `821cef5a`) prints the table
    per compound with an "in lockbox" column; the row for diphenhydramine reads "yes | 4 | 0 | none". So the
    kept-positive count of one lockbox member was read and a design choice cites it. It is a count, not a score.
    Whether the choice survives the later carrier design was not traced.
14. **Flux sampling dropped from the confirmation** (added by the check of 7 December 2026). Research summary line 280 (8 October
    2026): "user's rule if flux sampling is not viable: 14 percent of kept pairs reachable by a Human-GEM knockout,
    about 0.9 core-hours per knockout, no brain medium"; prereg line 232, "hold 14 percent of the kept pairs (235
    genes, 15 drugs)". A share of kept label pairs, over all rows. This row is inside the range the audit read.
15. **The target limit lifted and orphenadrine set aside** (added by the check of 7 December 2026); found by keyword in research
    summary lines 363-473, which the audit did not read). Line 426 (12 October 2026): "viable and better on every
    number measured. Against the three-target rule's 222 drugs and 5,732 kept positive pairs ... gives 229 drugs
    and 5,799 kept positive pairs".
16. **The input of a multi-target compound stays 1 per target** (added by the check of 7 December 2026); found by keyword, as entry
    15). Research summary lines 377 and 385 (11 and 12 October 2026). The finding of 11 October: "on v4 a drug's
    total input and its number of kept positive pairs have a rank correlation of 0.06 (222 drugs, p = 0.41; means
    4.7, 5.1 and 5.6 at an input of 1, 2 and 3)". The choice row of 12 October does not itself cite the correlation,
    so the check classes it as made after the finding, with the link not stated; by that description it could as
    well sit in list 2.
17. **Occupancy registered as an input and not required** (added by the check of 7 December 2026); found by keyword, as entry 15).
    Research summary line 468 (13 October 2026): "requiring it would drop 101 of 222 drugs and 24.7 percent of kept
    positive drug pairs".
18. **Strata by measurement coverage** (added by the check of 7 December 2026); found by keyword, as entry 15, though the row is
    inside the range the audit read). Research summary line 306 (9 October 2026): "all three drug terciles are
    scoreable (14 to 17 symptoms with 5 or more positives)".

    Of entries 15 to 18 the check read only the first 340 characters of each row. They are leads with quotations,
    not a census of that range of the research summary.
19. **Three mouse sources beyond IMPC (row 9.93, 24 October 2026)** (added by the check of 7 December 2026). Row 9.93 (line 213):
    "The research pass of 24 October 2026 (v5 tables) found IMPC's absences at the label base rate, MGI literature
    calls raising the label rate more than IMPC calls, SFARI's test-level "No change" rows lowering it", followed
    by "What was built". `docs/generated/mouse_sources_measured_v5.md` gives the table ("Label-positive rate among
    label genes, given a call and given an absence") on "the v5 data layer rebuilt on 22 October 2026", and its
    reliability fit ran "on the 2,141 perturbations outside `configs/lockbox_v2.json` of 2,447 loaded". The row
    gives a structural reason for the build (species and source were one column of the regression) and states the
    label rates beside it, so the check classes it "label statistics in view, link partly stated". These sources
    are report classes, "never a label", and off by default. They are agreement rates with the labels, not model
    scores.
20. **Genebass against the monogenic labels (row 9.73, 17 October 2026)** (added by the check of 7 December 2026). Row 9.73 (line
    193): Genebass "agrees with the monogenic labels at about the chance rate"; the row gives 122 nominal
    associations in the symptom direction against 109.6 expected, on the v5 evidence. The check read the row to
    2,600 characters; what was decided from the measurement was not traced.
21. **The development-label check of decision 9.48** (added by the check of 7 December 2026). Row 9.48 (line 168) and
    `docs/generated/label_negative_sources_measured.md` line 78: "Decision 9.48's development-label check (drugs
    outside both lockboxes". The check did not read beyond that line, and this record did not either. The audit's
    keyword scan also matched rows 9.91 and 9.94; neither pass says what they hold, so they are named here as
    unread leads and not as entries.

A further kind of exposure, outside the three lists and not audited here: curation of the graph and of targets
prompted by a known perturbation-symptom chain. The review of 20 November 2026 lists it
(`docs/records/2026-11/design_review_2026-11-20.md` lines 62-76, finding C3: "those decisions were taken with every
label in view ... 9.124 began with the owner's levodopa and parkinsonism challenge, and the audit checks chains
against the graph"). That review is marked "Run on Opus at the owner's request; unconfirmed; needs verification on
Fable", so it is cited here only as a pointer, and one sentence of it is not corroborated (section 6).

## 5. How far the rows of a future cross-validation were visible

- Slice rows (451 genes): scored out-of-fold by every slice run, 3 to 8 October 2026.
- All 1,539 rows of `evidence_full_v2`: scored out-of-fold by the baselines of 7 October 2026 and the precision
  folds, before any lockbox.
- Development rows of lockbox_v1: fold-0 pilots (245 test, 140 validation rows scored or used for stopping).
- All rows of `evidence_full_v4`: the leakage-only adversary of 14 October 2026. A membership file,
  `data/processed/label_review/held_out_perturbations_v4.csv`, existed on v4 by 12 October 2026 01:27 UTC and was read for
  membership only (section 1); how it was drawn is untraced.
- Rows of the v5 tables (2,447 to 2,490 perturbations): no scored run found; training steps were taken on fold 0
  of the v5 tables of 17 October 2026 for timing, with no validation and no score (section 1c); label counts,
  shares and agreement rates read (9.90, 9.61, 9.150, 9.73, 9.93 and the label-source measurements).
- The rows of today's table that were in no table before 12 October 2026 (the v4 additions and later) were seen by
  no trained model on the record.

Every one of these was on a graph earlier than v4 or on the fixed-step propagation of before 12 October 2026,
except the adversary (v4, no encoder). Under the owner's rulings of 21 and 27 October 2026 the numbers are history;
those rulings retire the numbers as evidence and say nothing about choices that had already been taken from them
(9.104 (c) raises the same question for one registered rule: "Whether a registered rule that cited a retired number
needs the number remeasured before it is relied on").

## 6. What was searched, and where the evidence is thin

Read in full or in the stated ranges: `docs/open_decisions.md` rows 4.6, 9.35, 9.35b, 9.36 (head), 9.59 (head),
9.82, 9.90, 9.92 (excerpts), 9.104, 9.106, 9.119 (excerpts), 9.130, 9.134 (head), 9.150, 9.160 (excerpt), 9.162
(excerpt), 9.165; `docs/preregistration.md` lines 14-470, 632-930, 1150-1170, 1296-1357, 1650-1659, 1700-1714,
1772-1786, 1844-1856, 1929-1940, 2175-2201, 2540-2546, 3760-3770, 3826-3835; `docs/research_summary.md` lines 1-27,
71-80, 117-222, 257-360; `docs/experiment_design.md` lines 184-235; `configs/registered_rules.json` (all 13
rules); `configs/lockbox_v2.json` (metadata fields only, no outcome); `docs/module_health.md`;
`docs/records/2026-10/confirmatory_pilots_development.md`; `docs/records/2026-10/best_epoch_zero.md` lines 1-40;
the header of every page in `docs/generated/`; headers of eight November records.

The decision table of the research summary (its section 6) runs to line 473, so the audit, which read to line 360,
left lines 363-473 unread. The check read lines 263-362 in full and lines 363-473 by keyword only: list 3 entries
15 to 17 come from the unread part, and entries 13, 14 and 18 and list 1 entry 14 from rows inside the part the
audit did read. The check also read prereg lines 472-632 in full, which the audit had only searched, and found no
further score-linked choice there.

Searches: a scan of every row of `docs/open_decisions.md` for AUPRC, AUROC, pilot, module health, validation loss,
best epoch and base rate (12 rows matched: 4.6, 9.28, 9.35, 9.82, 9.91, 9.93, 9.94, 9.103, 9.104, 9.153, 9.159,
9.161) and for development run or fold, trained, validation set or loss, five-fold, test fold; `grep` of
`docs/preregistration.md` from line 1122 to the end for AUPRC, AUROC, pilot, validation loss, best epoch, module
health, twin, "after seeing"; `git log --since=2026-10-09` subjects for AUPRC, AUROC, pilot, development run,
trained, epoch, score, fold 0, real label; `git log --until=2026-10-10` subjects in order; `git grep` over `docs`
for "pilots (were|have been) rerun", "rerun pilots", "second-family development run", "v2_development";
`git log --follow` on `configs/lockbox_v1.json` and `configs/lockbox_v2.json`.

The check's own searches for a later scored run: commit subjects since 9 October 2026 12:00 UTC for auprc, auroc,
pilot, trained, training run, development run, fold 0, epoch, score and baseline (16 matches read; none is such a
run; `4cacdc12` is a code fix to the flux-sampling features); every file under `docs/generated`,
`docs/records/2026-11` and `docs/records/2026-12` that mentions AUPRC or AUROC and was first committed after 10
October 2026 (the adversary page, two reviews, and planted-world or design records); `docs/data_layer_rebuild.md`
and the decision log for training step, epoch, smoke and loss. Not found by either pass: any run after 9 October
2026 in which a model trained on real labels was scored, or a baseline scored on real labels after the adversary of
14 October 2026.

Thin or unresolved:

- **Absence of later scored real-label runs rests on the repository's own statements**, not on run directories:
  `runs/` is git-ignored and holds nothing in this checkout, and the containers that made the early runs were not
  read. A run made and never recorded would not be found by either pass. Training steps without a score were taken
  after 9 October 2026 (section 1c), so the absence claimed is of scored runs and of diagnostics read for a choice,
  not of training.
- **One sentence of the 20 November review is not corroborated**: "Development models were also run on the 20
  October build (9.106), on folds that contain perturbations that will enter the new held-out set." The commits of
  17 to 24 October 2026 record timings of training steps on v5 (`c2650fae`), untrained measurements (`e03347f9`)
  and "a toy run" in 9.90; no scored development run on that build was found. The review is an unverified Opus
  pass. Either the sentence is wrong or a run exists that the repository does not describe.
  The check adds a third reading: the timing runs of section 1c are the likeliest referent, since fold 0 of the v5
  tables was loaded and stepped and nothing was scored. That is a reading, not a finding: the review names no run.
- **`docs/label_source_review.md`, `docs/development_sessions.md` and the 2026-10 records other than the two named
  were not read through.** The label review holds many curation choices made with the label tables open; list 3
  therefore under-counts label-statistic choices in curation. `docs/development_sessions.md` was searched for run
  statements only. The check opened neither file. List 3 entries 19 to 21 are specific instances of such choices
  that have generated pages; the remainder is unnamed.
- **List 2, entry 10 is a sample, not a census.** About 20 of 208 decision rows and about 1,000 of 3,900 lines of
  the registration were read closely; the rest were covered by keyword search, which finds a stated link and
  cannot find an unstated one.
- **Origins not found**: the number of modules, module bias -3, gate noise 0.5, patience 8 and 60 epochs (list 2,
  entry 7). The slice sweeps of 3 to 6 October 2026 are the likely place; the commit bodies of that period were
  read for four commits only.
- **Whether list 1 entries 3 to 5 survive the ruled-but-unbuilt module design** (9.119, 9.158) was not traced.
- **Items of list 1 differ in direction.** Entries 1, 7, 9 and 10 make the test harder or the interval wider;
  entries 3, 4, 5 and 6 are settings of the tested model or its training; entry 2 keeps the architecture after a
  negative pilot; entry 14 strengthens the null of H2, which makes the real-minus-rewired difference larger. The record does not say whether the owner's "such choices" was meant to cover all of these
  kinds, and this pass does not decide it.
- **What the check did not recheck.** The cells of tables 1a and 1b beyond the pilots record, the lockbox files and
  the generated-page dates; rows of `docs/open_decisions.md` outside 4.6, 9.28, 9.35, 9.35b, 9.48, 9.73, 9.90,
  9.91, 9.93, 9.94, 9.103, 9.106, 9.162 and 9.165, each of those read only to the first 2,500 to 3,800 characters;
  and whether each list 1 choice is still in force after items 20 to 40. The audit's status notes were not derived
  a second time, except that `--start-at-weighted-optimum` being the trainer's default is quoted correctly from
  `docs/module_health.md`. So the "Status" line of every list 1 entry other than entry 5 rests on the audit alone.
- **Not traced by either pass**: how `held_out_perturbations_v4.csv` was drawn and what else read it; whether 50
  swaps per edge is still the registered value; whether the free-fraction choice survives the later carrier design;
  what was decided from the Genebass measurement of row 9.73; rows 9.91 and 9.94; the finer constructs of 9.58 and
  9.61.
- **A page neither pass named, found by the check of 8 December 2026:**
  `docs/generated/special_population_carrier_signal.md` (first committed 9 October 2026, commit `bd5e0725`;
  regenerated 22 October 2026 from the plasma-binding database of Al-Qassabi and colleagues and
  `evidence_full_v3/evidence_records.parquet`). It reports an AUROC, which is of the binding protein the database
  names (albumin against orosomucoid: "AUROC for orosomucoid"), not of a symptom prediction, so it is no scoring of
  a model or a baseline on symptom labels. The check proposed to list it as "a measurement made with the label table
  open"; re-read on 8 December 2026, its script (`experiments/measure_special_population_carrier_signal.py` lines
  145-147) takes two columns of the evidence table, `perturbation_type` and `perturbation_label`, the second being
  the perturbation's name, and uses them to count which of the study's compounds the database holds ("**27 of this
  study's 154 drug perturbations have one**"). It reads no symptom, no polarity and no count of positives, and its
  docstring says "Reads no lockbox outcome". So it reads which perturbations are in the table and not their labels,
  as list 3 entry 12 does, and it is named here so that its AUROC is not mistaken for a score on labels. The choice
  it supports is on the record: research summary line 333 (9 October 2026), "The special-population fraction
  unbound is a flag for which drugs to look up, not a source of carriage edges".

## 7. For the owner: questions and options

Nothing in this section is a ruling or a recommendation to reopen anything. Point (6) of decision 9.165 is closed
as "none" by the owner's own words (section 0.1). The questions are the ones the two passes leave with the owner.

Note, 8 December 2026: read against `docs/open_decisions.md` on `origin/main` at `5a6cd996`, none of the five
questions below has a ruling beyond the closing of point (6) that section 0.1 quotes, and none is re-answered here.
Row 9.165 is unchanged since `f79c98c4`; row 9.104, whose (c) question 4 quotes, is unchanged too; and no row names
this record, the 50 swaps per edge or `held_out_perturbations_v4.csv` (rows searched: section 8).

1. **Row 9.165 says "none" and list 1 holds 14 entries the repository links to real-label scores or diagnostics**
   (two of them, 12 and 13, are history: removed, or registered and never applied).
   Options, as the passes see them:
   (a) the closure stands as written, the entries of list 1 not being what "such choices" meant (for instance
   because every run behind them is on the slice or an early table, on a graph before v4, and retired as evidence
   under 9.82 and 9.103);
   (b) the closure stands and the row gains a pointer to this record, so that a reader of "none" can see what was
   looked at;
   (c) the owner names particular entries to look at again. The entries that are settings of the tested model or
   its training and are still in force by the audit's reading are 3, 4 and 5 (the noisy-OR learning rates, the gate
   learning rate, the leak start) and 6 (the early-stopping validation set, which 9.165 (3) already reopens);
   entry 14 (50 swaps per edge) bears on H2's null.
2. **Does "in view" cover label statistics as well as scores?** List 3 holds choices set from rates, counts and
   agreement with the labels, computed over every row of the table of the time, with no prediction involved. The
   row's wording ("with the training side's labels in view") could cover them or not.
3. **Does it cover choices that make the test harder?** List 1 entries 1, 7, 9 and 10 remove leakage, add a
   stronger comparator or widen the interval.
4. **Decision 9.104 (c) asks a neighbouring question** for one registered rule ("Whether a registered rule that
   cited a retired number needs the number remeasured before it is relied on"). Whether the answer there is meant
   to carry to the entries of list 1 is not stated anywhere the passes read; under "Related decisions are decided
   one by one" it would not carry by itself.
5. **The untraced items of section 6** (the v4 membership file, the status of 50 swaps, the review sentence about
   development models on the 20 October build) can each be settled by a further reading of the repository if the
   owner wants them settled; none needs an outside source.

## 8. Corrections after the check (8 December 2026)

Applied on Fable (Fable 5.2, `claude-fable-5-2`, no fallback) on 8 December 2026, from the check
`label_view_audit_9165_2026-12-07.check.md` beside this file (verdict: "Holds with corrections"; four corrections, D1
to D4, none of them touching a finding). Each was checked again against its source before it was applied. Sections 0
to 7 are otherwise the text of 7 December 2026; the notes dated 8 December 2026 in sections 0.1, 0.5, 1c and 7 are
additions beside that text. The record as it stood before these edits is kept in the session's scratch directory
(`fable_queue_1208/S5-D_round2_prefix/`), and the log of this step is `label_view_audit_9165_2026-12-07.fix.progress.md`.
Nothing else was edited: not the decision log, the registration, the configurations, the code or the bibliography.

| | Finding of the check | What was read again | What was done |
|---|---|---|---|
| D1 | The v4 membership file is dated "11 October 2026" where the record gives its other commit times in UTC | `git log -1 6d7d7d61`: author and committer date 2026-10-11T21:27:43-04:00, which is 12 October 2026 01:27 UTC; `git show 6d7d7d61:docs/comparative_checks.md`, whose line 16 holds the sentence quoted (the page moved to `docs/generated/` later, where the sentence is at line 22) | Corrected in section 1, second paragraph, in section 5, fourth bullet, and in row C4 of the table of section 0.3, to "by 12 October 2026 01:27 UTC", with the commit's own date and the page's path of the time given in section 1 |
| D2 | The Status paragraph should say that the row and the searches were read again | `docs/open_decisions.md` at `5a6cd996`: row 9.165 is identical to the row of `f79c98c4`. The 65 commits of `f79c98c4..5a6cd996`: their full messages searched for auprc, auroc, pilot, trained, training run, development run, fold 0, epoch, score and baseline; six match by this pass's search (`6afe38c1`, `df72484b`, `146583f2`, `2eacd2c6`, `2e11eb57`, `42f5312d`), and each was read: regenerated pages, the root-finder's measurements at untrained gains, and test 1 of decision 9.162, which the row defines as "method validity on planted worlds". Of the 18 files added under `docs` and `experiments` in those commits, none mentions AUPRC or AUROC | The sentence is added to the second paragraph of the Status, in this pass's words and with its counts |
| D3 | Section 6 should name `docs/generated/special_population_carrier_signal.md` as "a measurement made with the label table open", with what was decided from it "not traced" | The page at `5a6cd996`, its history (`git log --follow`: first commit `bd5e0725`, 9 October 2026; last regeneration 22 October 2026), its script at `5a6cd996` and at `bd5e0725`, and research summary line 333 | Applied in a corrected form, as the last bullet of section 6. The page is real and neither pass had named it, and its AUROC is of the binding protein, as the check says. But the script takes only the perturbations' types and names from the evidence table and reads no symptom label, so it is not a measurement with the labels open; and the choice it supports is recorded at research summary line 333. A line saying so is added under the check's report |
| D4 | The first paragraph's "about 110 quotations" should carry the check's own count, 126 of 140 | The check's script (`qsearch.py` in the session's scratch directory, `fable_queue_1208/S5_work/`) run again on the record as it stood, against the export of `f79c98c4`: "140 distinct quotations of 20+ characters; 14 not found". The 14 are phrases of the passes or of the brief (for instance "No model was trained on real symptom labels after 9 October 2026", which C1 quotes to withdraw it), one search pattern and the marker of the added entries | The count is added to the third paragraph. It describes the record before this section and the notes of 8 December 2026 were added, which quote further passages; those are quoted from `origin/main` at `5a6cd996` and from the files named beside them |

**Where a question this record leaves open has since been ruled.** The record was written against `f79c98c4`, before
the rulings of 7 December 2026 in row 9.135 reached `main`. Read on 8 December 2026 at `5a6cd996`:

- Row 9.165 has not changed since `f79c98c4`. Its point (6) was closed on 7 December 2026 in commit `e52b25a8`, which
  `f79c98c4` already holds and which section 0.1 quotes. No later ruling on point (6) or on any question of section 7
  is in the decision log.
- Row 9.135 changed (1,867 to 5,172 characters). Its rulings are about the pH optimum of an enzyme. This record puts
  no question about that row; the note in section 0.5 says where its commits now are.
- The other rows that changed between the two commits are 9.76, 9.81, 9.92, 9.97, 9.107, 9.112, 9.133, 9.151, 9.154,
  9.155, 9.157 and 9.162, and row 9.166 is new. Of these the record quotes 9.92 (section 1c, where a note gives the
  ruling added to it) and cites 9.81, 9.112, 9.157 and 9.162 by number only. A search of every row at `5a6cd996` for
  "label_view_audit", "labels in view", "swaps per edge", "held_out_perturbations_v4" and "close as none" matches row
  9.165 alone.
- The registration gained 194 lines between the two commits (amendment items 41 and 42, an amendment of item 14
  (b), and additions to earlier items). The added lines hold no match for swap, in view, AUPRC, AUROC, early stop or
  pilot; their matches for lockbox, held-out, validation and score are statements that nothing has been drawn or run
  (for instance "It is outcome-blind: no held-out set has been drawn") and item 41's account of how an added
  perturbation would be scored. None bears on a question of section 7. The first changed line is line 1568, so the
  prereg line numbers above that which this record cites are those of `f79c98c4`, as the Status says, and sit
  further down the file at `5a6cd996`; they were not mapped to the new file.

So no question of section 7 and no item under "Not traced by either pass" is re-answered here, because none has been
ruled. They stay with the owner as section 7 puts them.

**What stays unconfirmed** is what the check lists and section 6 already names: the classing of each choice into its
list, the cells of tables 1a and 1b, the status line of every list 1 entry other than entry 5, the line numbers inside
the lists other than those the two checks tested, and the untraced items of section 6.
