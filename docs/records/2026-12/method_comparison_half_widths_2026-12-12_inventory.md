# The measured values decision 9.154 would let move: an inventory of where they live and which state a spread (12 December 2026)

Engineering inventory owed under `[P 25]` of decision 9.154 ("an inventory of the measured values the graph uses whose
source states a spread"). It proposes nothing and rules nothing. It was read, read-only, from the code and configs of
the worktree `fable-queue-1212` at head `4a0b3c72`, on Opus 5.5 (`claude-opus-5-5`). No literature was read and no
source was judged: a spread is reported as the config row, its source column or the code comment records it, and its
kind is the kind written there. Only three files were written: this record, the table beside it
(`method_comparison_half_widths_2026-12-12_inventory.csv`, one row per value where the value is in this worktree and
one group row per table that is not) and the progress log (`method_comparison_half_widths_2026-12-12_inventory.progress.md`).
Nothing was committed.

**Which graph.** No v5 graph exists. The values below are constants and config rows read by the code of this worktree,
not values read off a built graph. The counts for the tables kept outside git (`data/raw/exposure`,
`data/raw/label_review/effect_site_tables/kpuu`) are not re-taken here: they are the ones
`docs/generated/drug_exposure_table.md` printed for the v4 build of 222 compounds (the page as committed in `12b05b04`,
27 November 2026), and they are history, to be re-taken on v5.

**Wording.** "Compound" is used throughout; a file, column or identifier that carries the other word is named as it is.

## 1. What decision 9.154 reaches, as its row and item 37g say

- **The values.** "A measured value that is now fixed may move within its own stated measurement error" (row 9.154),
  through one bounded offset per shared error source.
- **Condition (1).** "A half-width only where the source states a spread, or where a sourced method-comparison study
  [...] supplies one"; "A value whose source states no spread stays fixed."
- **Condition (3), on the kind of spread.** "For a stated 95% interval the scale is the half-width divided by 1.96; a
  stated standard deviation is used as it is; a range of observations (lowest to highest) is not an interval and is
  recorded as what it is." The kind therefore matters, and it is a column of the table.
- **What it leaves out.** "A value already learned inside a 37g clamp takes no offset in addition." Item 37g learns the
  affinities inside their published ranges (HTR1A widened to 0.2 to 9 nM) and the D2 headroom inside 3.8 to 11.5, all
  `[P 9]`; the pH activity width of `models/linear_response_encoder.py` is already learned inside 0.7 to 2.8 by a
  bounded transform. These are listed below and marked excluded.
- **Not measured.** A ratio the code marks "assumed", a compartment pH the code marks "reasoned" (carried over from
  another compartment or a reconstruction's convention) and a count are listed and marked "not measured".

## 2. The inventory, by quantity

"Stated" is a spread of the value itself (a plus-minus, a coefficient of variation, an interval). "Range" is a lowest
to highest of some kind, which condition (3) records as what it is; its kind is in the next section. "Limit" is a
one-sided bound ("at least", ">="). The first group is in a config or a code constant of this worktree; the second is in
a table outside git and is counted from the generated page.

| Quantity | File and column (or symbol) | Values | Stated | Range | Limit | None stated | Not measured | Read by, today |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Unbound fraction in plasma, human | `configs/drug_label_protein_binding.csv`: `percent_bound_low`, `percent_bound_high` -> `fraction_unbound` | 123 | 3 | 27 | 21 | 72 | 0 | `experiments/build_drug_exposure_table.py`, only where Lombardo 2018 has no value (38 compounds on v4); the exposure table enters no model input |
| Unbound fraction in plasma, mouse | `configs/kalvass2007_table2.csv`: `value_as_printed` | 34 | 33 | 0 | 1 | 0 | 0 | no code reads this config |
| Unbound fraction in brain, mouse | `configs/kalvass2007_table2.csv`: `value_as_printed` | 34 | 34 | 0 | 0 | 0 | 0 | no code reads this config |
| Total brain-to-plasma ratio Kp,brain, mouse (two genotypes) | `configs/kalvass2007_table2.csv`: `value_as_printed` | 68 | 0 | 0 | 1 | 67 | 0 | no code reads this config |
| Kp,uu,brain | `configs/centrally_acting_drugs.csv`: `kpuu_brain` (median), `kpuu_brain_values` (n), `kpuu_brain_min`, `kpuu_brain_max` | 158 | 0 | 62 | 0 | 96 | 0 | written by `experiments/apply_central_action_rule.py` (threshold 0.1); no step of the build reads it (`experiments/report_build_exclusions.py`); stale by decision 9.123 |
| Affinity (pKi, pIC50, pEC50, Kd, Ki in uM) | `configs/curated_drug_targets.csv` and `configs/psychiatric_drug_additions_v4_draft.csv`: `p_affinity`, `p_affinity_type`; `configs/drug_target_additions.csv`: `affinity_um` | 17 + 66 + 3 = 86 | 0 | 0 | 0 | 86 | 0 | "recorded for the occupancy weighting of amendment item 37, which is not built"; **excluded** (37g) |
| Resting ion concentration | `graph/membrane_potential.py`: `RESTING_CONCENTRATION_MILLIMOLAR` | 8 | 0 | 2 | 0 | 6 | 0 | the `pores_and_clamped_pools` build only |
| Resting leak conductance | `graph/membrane_potential.py`: `LEAK_CONDUCTANCE_MICROSIEMENS_PER_SQUARE_CENTIMETRE` | 3 | 0 | 0 | 0 | 3 | 0 | the registered `computed_from_the_pools` build (as conductance shares) and `pores_and_clamped_pools` |
| Resting membrane potential | `graph/membrane_potential.py`: `REPORTED_RESTING_POTENTIAL_MILLIVOLTS` | 1 | 0 | 0 | 0 | 1 | 0 | `pores_and_clamped_pools` only |
| Resting calcium conductance | `graph/membrane_potential.py`: `CALCIUM_RESTING_CONDUCTANCE_MICROSIEMENS_PER_SQUARE_CENTIMETRE` | 1 | 0 | 1 | 0 | 0 | 0 | `pores_and_clamped_pools` only |
| Permeability ratio of a mixed pore | `graph/membrane_potential.py`: `MIXED_PORE_PERMEABILITIES` | 11 | 1 | 0 | 0 | 7 | 3 | `pores_and_clamped_pools` only |
| Resting pH of a compartment | `graph/compartment_resting_ph.py`: `RESTING_PH_BY_COMPARTMENT` | 10 | 0 | 1 | 0 | 6 | 3 | no code reads them yet (the module's docstring, checked 27 November 2026) |
| Evidence-model rate (not physiological) | `graph/edge_negative_evidence.py`: `PUBLISHED`, behind `configs/edge_negative_likelihood_ratios.csv` | 9 | 0 | 3 | 0 | 5 | 1 | the edge-negative likelihood ratios, which move edge priors |
| Unbound fraction in plasma, human | `data/raw/exposure/lombardo2018/lombardo2018.csv` (not in git): `fraction_unbound_plasma` | 125 on v4 | 0 | 0 | not counted | all | 0 | the exposure table (preferred over the label) |
| Half-life | the same table: `half_life_h` | 135 on v4 | 0 | 0 | not counted | all | 0 | the exposure table carries it; nothing computes with it |
| Half-life | `data/raw/exposure/schulz2020/schulz2020.csv` (not in git): `half_life` | not counted | kept as printed text, never parsed | | | | | the exposure table, as text |
| Plasma clearance; volume of distribution; mean residence time | the Lombardo table: `clearance_ml_per_min_per_kg`, `vdss_l_per_kg`, `mrt_h` | 137 (clearance) on v4 | 0 | 0 | not counted | all | 0 | clearance enters the computed extraction ratio (101 compounds); registered for 37k `[P 15]` |
| Fraction excreted unchanged in urine | `data/raw/exposure/benet2011_bddcs/benet2011_bddcs.csv` (not in git) | 134 on v4 | 0 | 0 | not counted | all | 0 | the extraction ratio |
| Blood-to-plasma ratio | `data/raw/exposure/blood_to_plasma/*.csv` (not in git) | 64 on v4 | 0 | 0 | not counted | all | 0 | the extraction ratio (48 compounds take 1 for want of one) |
| Therapeutic total plasma concentration | the Schulz table: `therapeutic_low_mg_per_l`, `therapeutic_high_mg_per_l` | 161 on v4 | 0 | the printed therapeutic range | | | 0 | the unbound plasma concentration (128 compounds) and the measured concentration behind the occupancy calibration (115 compounds) |
| Kp,uu,brain, per-table values | `data/raw/label_review/effect_site_tables/kpuu/*.csv` (not in git): `value_as_printed` | 94 compounds on v4 | not read (section 4 (a)) | | | | | summarised into `configs/centrally_acting_drugs.csv` |
| Brain and peripheral expression | HPA, Siletti, GTEx and GEO tables under `data/raw` (not in git) | about 12,660 mapped gene nodes times the classes | 0 | 0 | 0 | all | 0 | the cell-class weights of the encoder |

**Values with a stated spread, in all: 71.** 67 are the mouse unbound fractions of `configs/kalvass2007_table2.csv`,
which no code reads. The other 4 are in tables the code reads: 3 human plasma unbound fractions from labels and the
HCN permeability ratio. Every other quantity has no value with a stated spread of its own.

## 3. Each quantity, with what its rows record

### 3.1 Unbound fraction in plasma (human)

- **The label table** (`configs/drug_label_protein_binding.csv`, last changed `351f2351`, 11 October 2026), one row per
  compound. `fraction_unbound` is 1 minus the midpoint of the printed range
  (`experiments/read_label_protein_binding.py`, line 206).
  - **Stated (3)**: nalmefene, "45% (CV 4.1%)", a coefficient of variation; zaleplon, "approximately 60%±15%"; zolpidem,
    "92.5 ± 0.1%". Neither of the last two sentences says what the plus-minus is (a standard deviation, a standard
    error or another kind). Riluzole's sentence holds "CV=35%", but that is of its half-life, not its binding.
  - **Range (27)**, lowest to highest, sorted by what the sentence says beside it (the CSV gives each): 7 name a
    concentration range of the compound over which the range holds (amisulpride, naratriptan, perampanel, rasagiline,
    sumatriptan, topiramate, trazodone); 2 give one value at each of two concentrations (paroxetine, valproate);
    lasmiditan's names a concentration range and says the binding is "independent of concentration"; felbamate's says
    the binding "was dependent on the albumin concentration"; lemborexant's names two conditions (88% in vitro, 94% in
    clinical samples); 15 name no concentration or condition. Row 9.154 already reads paroxetine's "95% and 93% ... at
    100 ng/mL and 400 ng/mL" as "a dependence on concentration, not an error bar". Whether each of the other 26 is a
    dependence, a spread or a range of observations is a reading of the source, which this inventory does not make.
  - **Limit (21)**: 14 "at least" (the fraction unbound is an upper limit), 7 "at most".
  - **None stated (72).**
- **The Lombardo table** (not in git; 125 study compounds on v4) is preferred over the label wherever it has a value.
  Its transcription keeps one value per compound and has no spread column
  (`experiments/exposure_sources/make_lombardo2018_csv.py`), and the exposure table takes the first matching row only.
- **A registered method-comparison figure exists, not a per-value spread.** The addition to item 36 records Kazmi et
  al. 2026: within-company coefficient of variation under 30 percent and cross-company about 70 percent, for
  equilibrium dialysis, on twenty compounds all below 1 percent unbound. Whether it supplies a borrowed half-width for
  the values above, and on which ones, is the Fable pass `[P 25]` also asks for; nothing here decides it.

### 3.2 Unbound fractions and Kp,brain in mouse (`configs/kalvass2007_table2.csv`)

136 rows from Kalvass, Maurer and Pollack 2007, Table 2, on 34 compounds, all mouse. The two unbound fractions are
printed with "+/-" on 67 of 68 rows (vinblastine's plasma value is ">= 0.09"); the config does not say what the
plus-minus is. The 68 Kp,brain rows carry no spread (one is "<1.0"). Each row's note says the values were "TRANSCRIBED
FROM A RENDERED PAGE IMAGE AND NOT YET SPOT-CHECKED" and that the paper prints no Kp,uu. No Python file in the
worktree reads this config.

### 3.3 Kp,uu,brain (`configs/centrally_acting_drugs.csv`)

158 compounds carry a value, the median of the values retrieved for the best species class available (other animal
130, human 15, non-human primate 10, not stated 3). 90 rest on one retrieved value, and the config holds no spread for
them. 68 rest on 2 to 10 values; for 62 of those the lowest and highest differ, which is a range of observations across
tables (condition (3): recorded as what it is, not an interval); for 6 they are equal. The table is an admission
rule's output, and no step of the build reads it or its verdicts (`experiments/report_build_exclusions.py`); the
exposure table computes its own Kp,uu from the same per-table files. **The committed table is stale
by decision 9.123**: the values taken from Fridén et al. 2011 through ChEMBL are not brain-to-plasma ratios; 26
compounds cite that file and 6 rest on it alone. The per-table values it summarises are outside git (section 4 (a)).

### 3.4 Therapeutic plasma concentration and half-life (Schulz et al. 2020; Lombardo et al. 2018)

The Schulz table prints a therapeutic range per compound; the code carries its low and high ends as two bounds
(`unbracketed_range` drops the bracketed wider ranges). It is a range of concentrations, not a measurement error, and
the table has no column for one. Schulz's half-life is kept as printed text and never parsed. Lombardo's terminal
half-life is one number per compound with no spread column; nothing in the exposure table computes with it.

### 3.5 Clearance, fraction excreted, blood-to-plasma ratio

One value per compound in each source as transcribed, no spread column. They enter only the computed hepatic
extraction ratio of the exposure table; clearance is registered for 37k's dispersion model, `[P 15]`, not built.

### 3.6 Affinities (excluded)

86 values across three configs, none with a spread in any column or note. The ChEMBL activities behind the mechanism
rows are in the pinned release, outside git. All are recorded for item 37's occupancy weighting, which is not built,
and item 37g learns them inside clamps (`[P 9]`, `[P 10]`), so row 9.154's own sentence leaves them out.

### 3.7 The membrane constants (`graph/membrane_potential.py`)

- **Resting ion concentrations (8).** Sodium, potassium and chloride on each side (6) are from Düsterwald et al. 2018,
  Table 1, a pump-leak model's parameter table, with no spread. Calcium on each side (2) is from Raimondo, Richards and
  Woodin 2015, "typical rest"; the comment records a second source's range beside it (Silver and Erecinska: [Ca2+]e
  1.49 to 1.56 mM, [Ca2+]i 69 to 74 nM), which is not a spread of the value used.
- **Leak conductances (3) and the reported resting potential (1)**: the same table, no spread. The leak conductances
  are the only membrane constants the registered build reads (`computed_from_the_pools`, as conductance shares).
- **Calcium resting conductance (1)**: Wu et al. 2018, 6.3e-3 uS/cm2, with the alternative route (Hay et al. 2011's
  fitted model, 4.0e-3) recorded beside it; "two independent routes agree only within a factor of 1.6". No spread of
  the value itself.
- **Permeability ratios (11 pores)**, with the spreads `docs/membrane_potential_constants.md` section 2 records: HCN
  is stated, Macri et al. 2012, "0.35 +/- 0.02 (n = 12 cells)", the kind of plus-minus not stated in the quotation
  recorded; NALCN's Lu et al. 2007 ratios carry n (12 and 5) and no spread; the nicotinic (neuronal and muscle), AMPA,
  5-HT3, P2X and Nav ratios are single numbers; NMDA and TRPM4/5 are "P_K = P_Na assumed", and kainate has no source of
  its own, being "treated as the edited AMPA case": 3 not measured.
- The temperature (310.15 K) is a set condition and the gas and Faraday constants are physical constants; neither is
  listed. `PUMP_CLAMPED_POOL_SENSITIVITY` is derived from the table, not measured.

### 3.8 Resting pH (`graph/compartment_resting_ph.py`)

10 compartments. 6 are read from BioNumbers entry 115761 (primary: Casey, Grinstein and Orlowski 2010) with no spread.
The Golgi value is the midpoint of the cis-Golgi 6.7 and the trans-Golgi network 6.0, a range across sub-compartments.
3 (extracellular, intermembrane space, vacuole) are marked "reasoned" in the code and are not measurements. HeLa imaged
values are kept beside four of them. No code reads these values yet.

### 3.9 Evidence-model rates (`graph/edge_negative_evidence.PUBLISHED`)

These are not physiological quantities, and row 9.154 does not say whether it reaches them; they are listed because
they are measured, fixed and moved across every edge a source supplied, which is the shape the row describes. Of 9:
the Negatome contradiction rate 0.08 is quoted with a range of observations ("oscillating between 6.5% and 8%"; "8%,
5% and 6%"); HuRI's interactome fraction 0.02 is the lower end of an estimated "2-11%"; the bound fraction 0.854 is a
median whose range over experiments (16.2% to 95.3%) is quoted; 5 are single values ("approximately", "~", a median or
a mean, or one value of a table); the number of HuRI screens is a count.

### 3.10 Expression

The cell-class weights read one aggregate per gene and cluster type or tissue (HPA nCPM, Siletti clusters, GTEx TPM,
the pineal GEO series) and no spread. The tables are outside git, so nothing is counted here beyond the size of the
mapped gene set item 37l states.

## 4. Engineering facts the build will meet (not rulings)

(a) **A Kp,uu cell printed with a spread is skipped, and a one-sided limit is read as a value.**
`experiments/build_drug_exposure_table.brain_exposure_summary` reads `value_as_printed` through `number_or_none`,
which strips "<", ">", "~" and commas and returns None for any other text. A cell holding "0.5 ± 0.1" does not parse,
so a spread printed in those tables never reaches `configs/centrally_acting_drugs.csv`, and the value beside it is lost
too. How many cells this drops cannot be counted in this worktree, the tables being outside git.

(b) **The plus-minus of every stated spread but one has no kind recorded.** Of the 71 values with a stated spread,
only nalmefene's names its kind (a coefficient of variation). Condition (3) scales a standard deviation and a 95%
interval differently, so the kind of each plus-minus is owed before a half-width can be set; finding it means reading
each source, which is a step for a Fable pass under CLAUDE.md's Models section.

(c) **The source of each value is on its row**, the form `[R 9]`'s grouping (a publication, a method within a
publication, a laboratory across publications, or a method across laboratories) would group by. Which grouping is the
owner's ruling, and nothing here groups.

(d) **Two tables named here are not read by any code** (`configs/kalvass2007_table2.csv`) **or are stale**
(`configs/centrally_acting_drugs.csv`, decision 9.123), and the exposure table that holds the plasma values enters no
model input today. Which of these values a build would let move depends on the items that read them (37h's occupancy,
37j's sequestration weight, 37k's clearance), all registered and not built.

## 5. Values registered but not yet in code or configs

These are measured values the registered model will read, held as `[P n]` in `docs/preregistration.md` and not yet in
any config of this worktree, so nothing can be counted:

- `[P 3]` each population's fractional calcium current; `[P 4]` the P_Ca/P_Na values; `[P 5]` the ionised share and
  the quantities beside it; `[P 6]` the per-class block constants and permeability values; `[P 7]` the Hill
  coefficients; `[P 8]` the non-inactivated and agonist-independent shares; `[P 13]` the headroom of each node;
  `[P 14]` every carrier identity, share, free fraction and acid dissociation constant; `[P 15]` the clearance
  quantities; `[P 16]` the per-gene nuclei-to-bulk terms and per-tissue constants; `[P 17]` the enantiomer values and
  metabolite exposures; `[P 18]` the region-by-class weights.
- The reference protein concentrations of item 37j: albumin 42.5 g/L with the range 42 to 47 g/L, and
  alpha-1-acid glycoprotein 0.75 g/L with the range 0.4 to 1.2 g/L, both in the preregistration's text only.
- Two registered rules already bound or propagate a spread: item 37j makes a disagreement among sourced acid
  dissociation constants "bounds on a learned charged fraction" or propagates it, and the ruling on `[R 4]` carries a
  sourced free-fraction range as bounds where a physiological swing has been measured (valproate, diazepam and the
  few alpha-1-acid glycoprotein ligands). Whether row 9.154's "no offset in addition" covers those bounds as it covers
  37g's clamps is not stated in either text.
- Left out as not measured physiological values: `[P 1]`, `[P 2]`, `[P 11]` (class statistics computed from `[P 10]`),
  `[P 19]` to `[P 24]`. Left out by 9.154's own sentence: `[P 9]`, `[P 10]`, and `[P 12]`'s within-family affinity
  spread, which sets a reduced weight rather than a value.

**Records that already hold sourced values for unbuilt items** (not code or configs, and still being worked on by
other passes of the Fable queue today, so their counts may change):

- `docs/records/2026-12/saturation_resting_concentrations_2026-12-12.tsv` (resting concentrations for saturation):
  62 rows; the `value` cell carries "±" in 24 (one of them naming SEM), a range in 5, "about" in 3, a single number in
  9, and is empty in 21.
- `docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_rows.csv` (pH optima of decision 9.135): 43 rows, 18
  with `optimum_low` different from `optimum_high`, 5 with a width.

## 6. The quantities whose values carry no stated spread

Every value of these quantities has no spread of its own recorded: Kp,uu,brain (158; 62 carry only a range across
retrieved values), Kp,brain in mouse (68), the affinities (86, excluded anyway), therapeutic plasma concentration (a
therapeutic range only), half-life, clearance, fraction excreted, blood-to-plasma ratio, the resting ion concentrations
(8; calcium has a second source's range), the leak conductances (3), the resting potential, the calcium conductance
(an alternative route only), resting pH (10), expression, and the evidence-model rates (ranges of observation only).
Two quantities have some values with a stated spread: the human plasma unbound fraction (3 of 123 label rows; none of
the 125 Lombardo values) and the permeability ratios (HCN alone, of 11). The mouse unbound fractions (67 of 68 stated)
are the one set where a stated spread is the rule, and no code reads them.
