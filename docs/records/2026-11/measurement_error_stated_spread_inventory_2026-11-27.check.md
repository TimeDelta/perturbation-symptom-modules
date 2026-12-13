# Check of `stated_spread_inventory.md` against the repository

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `measurement_error_pass/stated_spread_inventory_check.md`,
> the independent check of `measurement_error_stated_spread_inventory_2026-11-27.md`. Model: Fable 5.2, by its header
> and log; finished (log step 12, "Pass complete"); repository only at `bb76d50`, nothing fetched. Its progress log,
> named in the text by its scratch path, is filed as
> `measurement_error_stated_spread_inventory_2026-11-27.check.progress.md`.

Check pass of 27 November 2026 (model claude-fable-5-2), repository at `main` commit `bb76d50`, working tree clean.
Repository only; nothing was fetched, so no page text addressed to an AI assistant was met. Every quotation below was
read on 27 November 2026 in the repository file named beside it. The inventory was not edited.

Progress log: `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/measurement_error_pass/stated_spread_inventory_check.progress.md`.

## 1. Result

| what was checked | claims | confirmed | corrected | not found |
|---|---|---|---|---|
| Section 3, the count row of each file or location | 14 | 14 | 0 | 0 |
| Class (a) and (b) rows, sections 4.1 to 4.8 (classification and recorded text) | 125 | 125 (5 with a caveat, section 3 below) | 0 | 0 |
| Section 2, "read by" and "enters a built graph" per file | 12 | 7 | 4 | 1 |
| Sections 6 and 7, summary statements | 6 | 3 | 3 | 0 |
| A configs file of measured values the code reads, missed | - | - | 1 file (3 rows) | - |

No (a) or (b) row changes class. The corrections are one missed file, three summary statements that the missed file
makes wrong, and four "read by" cells.

## 2. Corrections

**C1. Missed file: `configs/drug_target_additions.csv`** (3 rows: cocaine at SLC6A3, SLC6A4, SLC6A2; `affinity_um`
0.23, 0.74, 0.48; `affinity_measure` Ki). Read by graph code:
`mechanistic_pathway_learning/perturbation/map_drug_targets_to_graph_nodes.py` (`DRUG_TARGET_ADDITIONS_PATH`, line 98;
`read_drug_target_additions`, line 384), and named in `graph/drug_entry_nodes.py` line 96 and
`perturbation/gtopdb_drug_targets.py` line 42. All three rows are **class (a)**, and they record the kind of spread and
n. The `sources` column (the file's own wording of Han and Gu 2006, Table 1, not a verbatim quotation of the paper):

- SLC6A3: "human DAT KI 0.23 +/- 0.03 uM (mean +/- SEM, n = 4 to 7; human DAT, NET and SERT cDNAs transiently
  expressed in monkey Intestine 407 cells, [3H]-substrate uptake inhibition, KI from IC50 by Cheng-Prusoff)"
- SLC6A4: "human SERT KI 0.74 +/- 0.03 uM (mean +/- SEM, n = 4 to 7; ..."
- SLC6A2: "human NET KI 0.48 +/- 0.05 uM (mean +/- SEM, n = 4 to 7; ..."

The same cells also hold class (b) ranges across database records: "Ki rows of 32 to 1270 nM over 32 rows, the human
recombinant rows (HEK293, COS-7) at about 200 to 760 nM" (SLC6A3), "Ki rows of 155 to 601 nM over 29 rows" (SLC6A4),
"Ki rows of 108 to 1940 nM over 28 rows, the human HEK rows at 645 to 1940 nM" (SLC6A2); and for SLC6A3 a second
measurement with a spread, "wild-type DAT cocaine IC50 79 +/- 8.2 nM" (Miller et al. 2001, abstract only). Whether the
number is used today, from the `note` column: "The affinity is recorded for the occupancy weighting of amendment item
37 (37h, 37i), which is not built; until it is, the target takes magnitude 1 like every mechanism target."

**C2. Section 6, first bullet** ("Among values a graph reads today, one has a stated measurement spread ...: the HCN
permeability ratio"). Corrected to four: HCN and the three cocaine affinities of C1. None of the four acts in a built
graph (HCN is an item 37 pore term; the cocaine affinities wait on 37h and 37i).

**C3. Section 6, last bullet** ("No affinity row held in the repository states a spread"). Wrong: the three rows of
C1 do.

**C4. Section 7, second bullet** ("the repository does not record whether the figure is a standard deviation or a
standard error, and records n for some only (Macri n = 12; Monteilh-Zoller n = 39)"). Corrected: the rows of C1 record
"mean +/- SEM, n = 4 to 7"; and `configs/kalvass2007_table2.csv` prints n in 6 cells (dexamethasone fu,brain "(n=5)";
ivermectin "(n=5)" and "(n=4)"; loperamide "(n=5)" and "(n=4)"; zolmitriptan fu,plasma "(n=5)"), which the inventory's
own table 4.2 shows. It holds for the label rows, Kalvass's other cells, Macri, Magee, Chiu and Jahr.

**C5. Section 2, `graph/compartment_resting_ph.py`** ("read by `graph/compartment_ph.py` route"; "enters a built
graph today: Yes"). Not so. `git grep` for `compartment_resting_ph`, `RESTING_PH_BY_COMPARTMENT` and `resting_ph(`
finds one importer, `tests/test_linear_response_encoder.py` (line 994); no file under `mechanistic_pathway_learning/`
or `experiments/` reads the values. `graph/compartment_ph.py`'s docstring: "The weight is then a function of the
deviation from rest alone, the resting value cancels out of the form, and no compartment pH constant enters." The ten
values are recorded, not used by any graph or encoder at `bb76d50`. The counts of the row (10 values: 6, 1, 3) stand.

**C6. Section 2, `configs/curated_drug_targets.csv` and `configs/psychiatric_drug_additions_v4_draft.csv`** ("enters a
built graph today: Yes"). True of the target rows, not of the affinities: no file under
`mechanistic_pathway_learning/` names the `p_affinity` column (`git grep p_affinity` finds it under `experiments/`
only, apart from `fitted_p_affinity` in the occupancy calibration). The 17 and 66 affinity values are read by
measurement scripts, not by graph code.

**C7. Section 2, `configs/drug_plasma_carriers_v4.csv`** ("read by `experiments/` only"). Also passed by
`scripts/rebuild_data_layer.sh` (lines 179 and 183, `--carrier-table configs/drug_plasma_carriers_v4.csv`) to the
graph-variant builds. The rest of the cell (carrier identity only, no number taken from the sentence) is confirmed.

**Not found. Section 2, `configs/kalvass2007_table2.csv`** ("no reference outside the document registry"). There is
no reference at all: `git grep -i kalvass2007_table2` over the tree returns nothing, and
`configs/documentation_registry.json` does not name the file. "No code reads it" is confirmed. (The inventory's
progress log says 64 configs files were listed; `git ls-files configs` gives 75.)

## 3. Classes (a) and (b), row by row

**4.1 `configs/drug_label_protein_binding.csv`.** Recounted from the file (123 records, one per physical line):
`percent_bound_low` differs from `percent_bound_high` in 27 rows; `qualifier` is "at least" in 14 and "at most" in 7;
a plus-or-minus or a CV stands in 3; 72 remain. **3 / 27 / 72 / 21 / 0 confirmed.** The inventory's line number, drug,
low-high, `fraction_unbound` and quoted `label_sentence` were compared with the file by script for all 30 (a) and (b)
rows: 30 of 30 identical. Each `fraction_unbound` is one minus the midpoint, as stated. Sub-kinds recounted: b1 3,
b2 1, b3 1, b4 6, b5 16.

- (a), 3 rows, hold: nalmefene (line 73), zaleplon (119), zolpidem (123). Caveat, one for the three: each sentence
  gives its figure "over a concentration range" or "independent of ... concentration over the range", so the statistic
  may summarise the concentrations tested and not replicates or subjects; the text does not say. They are dispersion
  statistics (CV, plus or minus), not ranges, so the brief's rule (a range across concentrations is not a measurement
  spread) does not move them, and the inventory states the same doubt.
- (b), 27 rows, hold. None states a standard deviation, standard error, interval or plus-or-minus. The six b4 rows
  (amisulpride 4, naratriptan 75, perampanel 85, rasagiline 93, sumatriptan 105, topiramate 113) give a range with a
  concentration range; under the brief's rule they are (b) whether read as b1 or b4. Methocarbamol (63) is the one row
  that could be a range across subjects ("In healthy volunteers ... ranges between 46% and 50%"); the sentence does not
  say, as the inventory notes.
- Checked for a missed spread among the (c) rows: riluzole (line 96) holds "(CV=35%)", but of the elimination
  half-life, not of binding. No other row holds a dispersion statistic.

**4.2 `configs/kalvass2007_table2.csv`.** 136 records, 34 compounds by 4 quantities. "+/-" in 67 cells (33 fu,plasma,
34 fu,brain); 2 limits (vinblastine fu,plasma ">= 0.09"; desloratadine Kp,brain mdr1a(+/+) "<1.0"); 67 single.
**67 / 0 / 67 / 2 / 0 confirmed**; the 68 cells of the inventory's table compared by script, all identical. The `note`
column holds no statement of SD or SE.

**4.6 `configs/edge_negative_likelihood_ratios.csv` and `PUBLISHED`.** 8 rows, go_not blank; 9 numbers in
`graph/edge_negative_evidence.py` lines 108 to 118. **0 / 3 / 6 confirmed**, every quotation found. Caveat: the
Cusanovich range ("ranged between 16.2% and 95.3% with a median of 85.4%") is across that study's knockdown
experiments, so it is the (b) row nearest the inventory's own "(a) range across subjects"; it is lowest-to-highest
with no dispersion statistic, and (b) is kept.

**4.7 Constants in code.** Confirmed: monovalent 10 single values (`docs/membrane_potential_constants.md` lines 35
to 45, one number per row); calcium 3 (b); `MIXED_PORE_PERMEABILITIES` 11 classes at lines 296 to 308 as 1 (a) /
2 (b) / 5 (c) / 3 (d); pool sensitivities 3 (d); resting pH 6 / 1 / 3; pH width bounds (0.7, 2.8), seed 1.5.

- (a) HCN holds: "Permeability ratios (P Na /P K ) ... were 0.35 +/- 0.02 (n = 12 cells)"
  (`docs/membrane_potential_constants.md` line 524).
- (b) rows hold: calcium concentrations, calcium conductance (6.3e-3 against 4.0e-3, two routes), neuronal nicotinic,
  AMPA ("P Na /P Cs = 0.88 and 0.84", line 517), Golgi midpoint, pH width.
- Omitted detail, no class change: row 9.113 of `docs/open_decisions.md` also records "Table II: [Ca2+]i 69 to 74 nM
  against [Ca2+]e 1.49 to 1.56 mM in cortex, hippocampus and thalamus" (regional means; the code comment at
  `membrane_potential.py` lines 55 to 56 cites these). The quotation "Ca2+ | 70 nM | 2 mM | +137 mV" is in that code
  comment, not in the constants document.
- Omitted detail, with a consistency point: `compartment_resting_ph.py` line 60 holds `HELA_IMAGED_PH` ("cytoplasm 7.4,
  mitochondria 8.0, endoplasmic reticulum 7.5, Golgi 6.6"), a second method's values. By the rule the inventory applied
  to calcium (a single value with a differing second source is b3), cytosol and endoplasmic reticulum would be (b),
  giving 4 (c) / 3 (b) / 3 (d). The inventory's 6 / 1 / 3 is a correct count of the values carried.
- Not listed: `THALAMIC_RELAY_CALCIUM_CONDUCTANCE_MICROSIEMENS_PER_SQUARE_CENTIMETRE = 1.7` (line 108, "stated, not
  built").

**4.8 Item 37 draft and preregistration.** **4 (a) / 13 (b) / 3 (c) confirmed**; each quotation found at the line
given (draft 127, 386, 422, 1362; 468 to 477, 493 to 496, 582, 637 to 650, 696 to 698, 936 to 939, 957 to 958, 1063,
1067, 1090, 1433; preregistration 3199, 3202). D2's "3.8 (soft) and 11.5" is confirmed at preregistration 37g ("the
lower bound soft because the depletion behind it was incomplete"); the draft's line 699 still says "hard bounds" and is
superseded by its lines 944 to 956. Two locations differ from where the inventory puts them: "`[R 2]`" is in
`docs/preregistration.md` line 3211, not in the draft; Lu et al. 2007 "P_Na (1.3, n = 12) > P_K (1.2, n = 5)" is in
`docs/membrane_potential_constants.md` lines 566 to 567. `[P 1]` to `[P 19]` are item 37's placeholders (`[P 20]` to
`[P 24]` exist and are item 38's).

**4.3 to 4.5 (no (a) or (b) rows).** Confirmed: `occupancy_calibration.json`'s five numbers and the docstring's "[0.42,
0.64]"; `binding_sites.csv` 332 rows with no numeric column; `curated_drug_targets.csv` 95 rows, 17 with `p_affinity`,
6 (c) at lines 44, 63, 64, 84, 95, 96 and 11 (d) at 79, 81 to 83, 86, 87, 90 to 94; the v4 draft 126 rows, 66 with
`p_affinity` (46 Ki, 10 EC50, 8 IC50, 1 Kd, 1 AC50). Omitted detail: the solriamfetol rows' `note` records a second
agency's value, "The EU SmPC says the same and gives a DAT Ki of 6.3 uM", against the US label's 14.2 uM that is
carried: two sources that differ, not a spread.

## 4. Other configs files holding measured values, outside the inventory's scope

Found by reading the header of every csv under `configs/` (61 of the 75 tracked files) and `git grep` for each
file's readers. None is read into a graph; they are label evidence, admission or training-weight inputs.

| file | what it holds | spread recorded | read by |
|---|---|---|---|
| `configs/statin_trial_negatives.csv` | 21 rows, 3 distinct rate ratios | yes, 95% intervals in `rate_ratio_lower_95` and `rate_ratio_upper_95` (e.g. `result_row`: "0.96 (0.86 − 1.07)") | `experiments/build_label_selection.py`, `experiments/measure_label_negative_sources.py` |
| `configs/centrally_acting_drugs.csv` | 158 of 924 rows with `kpuu_brain` | `kpuu_brain_min` and `kpuu_brain_max` differ in 62 rows: a range across source files, class (b) | `experiments/apply_central_action_rule.py`, `experiments/read_label_central_action.py` |
| `configs/placebo_negative_weights.csv` | 61 rows, 41 with arm sizes | counts, no spread | `experiments/run_main_model.py`, `experiments/run_main_model_batch.py` |
| `configs/curated_label_events.csv` | 105 rows, 84 with a label frequency | percentages and counts, no spread | `mechanistic_pathway_learning/evidence/curated_label_events.py` (evidence table) |

## 5. Limits

Repository text only; no original label or paper was opened, so a classification is of the recorded text. The
`+/-` values of `drug_target_additions.csv` are the file's summary of Han and Gu 2006, Table 1, and were not checked
against the paper here.
