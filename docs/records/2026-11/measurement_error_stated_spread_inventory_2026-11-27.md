# Stated-spread inventory of the measured values the graph uses

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `measurement_error_pass/stated_spread_inventory.md`. Row
> 9.154 of `docs/open_decisions.md` on `main` (8b0bd2ed, read 9 December 2026) still lists the two passes it owes
> before the build (the stated-spread inventory and the method-comparison pass, `[P 25]`) as owed; this record is one
> of them as done on 27 November 2026, and nothing has been ruled on it.
>
> Model: Fable 5.2 (`claude-fable-5-2`), by its header and its progress log; no fallback is logged, and the session's
> transcript of the workflow that ran the measurement-error passes holds Fable 5.2 messages only. Finished: the log's
> step 11 reads "Pass complete". It read the repository only, at `main` `bb76d50` of 27 November 2026, and fetched
> nothing; its file names, line numbers and counts describe that commit and are history, not a description of the
> current graph or configs.
>
> Independent check: `measurement_error_stated_spread_inventory_2026-11-27.check.md` beside this record (Fable 5.2,
> repository only, finished). It confirmed every class (a) and (b) row (125, five with a caveat) and the 14 count
> rows; it found one file the inventory missed (`configs/drug_target_additions.csv`, three class (a) rows for cocaine)
> and corrected seven statements, three summary statements that file makes wrong and four "read by" cells of section
> 2; one statement was not found. The corrections are in the check and are not applied to the text below.
>
> Paths: the progress log named in the text
> (`/tmp/claude-0/.../measurement_error_pass/stated_spread_inventory.progress.md`) names the session's working copy;
> it is filed as `measurement_error_stated_spread_inventory_2026-11-27.progress.md`, and the check and its log as
> `measurement_error_stated_spread_inventory_2026-11-27.check.md` and
> `measurement_error_stated_spread_inventory_2026-11-27.check.progress.md`.

Research pass of 27 November 2026 (model claude-fable-5-2), on the repository at `main` commit `bb76d50`. It reads the
repository only; nothing was fetched. Every quotation below was read in the repository file named beside it, on
27 November 2026; none was checked against the original publication or label in this pass. A classification is of
what the recorded text states, not of what the original source may hold.

Progress log: `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/measurement_error_pass/stated_spread_inventory.progress.md`.

## 1. Classes, and one point the brief did not name

- **(a) a measurement spread**: a standard deviation, standard error, confidence interval, a value given as plus or
  minus, or a range across subjects. A coefficient of variation is counted here too (one row, nalmefene); the brief's
  list did not name it, so it is flagged.
- **(b) a range that is not a measurement spread**, with sub-kinds: b1 across concentrations (or another stated
  condition); b2 across studies; b3 two methods, matrices or preparations; b4 a range printed beside a concentration
  range without saying what it spans; b5 a range with its kind not said. b4 and b5 are ranges whose kind the recorded
  text leaves open: some may be ranges across subjects, which would move them to (a), but the text does not say so.
- **(c) a single value with no spread.** A one-sided limit ("greater than 99%") is counted separately as (c-limit).
- **(d) no source text held in the repository** for the value (a database name only, a stated assumption, or a table
  kept outside the repository).

## 2. Which files hold measured values, and whether a graph reads them

Found by listing `configs/` and `git grep` over `mechanistic_pathway_learning/`, `experiments/`, `scripts/` and `tests/`.

| file | what it holds | read by | enters a built graph today |
|---|---|---|---|
| `configs/drug_label_protein_binding.csv` | 123 label protein-binding values | `experiments/build_drug_exposure_table.py`, `experiments/read_label_protein_binding.py`; no file under `mechanistic_pathway_learning/` | No. The exposure table's own docstring: "Nothing here changes a label, a graph or a model input". It is the source 37j's unbound fraction would take, which is not built |
| `configs/kalvass2007_table2.csv` | 136 mouse brain and plasma values | no code (no reference outside the document registry) | No |
| `configs/occupancy_calibration.json` | 5 fitted calibration numbers | `mechanistic_pathway_learning/perturbation/occupancy_calibration.py` | Yes, as the imputed concentration of drugs with none measured (items 5c and 29) |
| `configs/binding_sites.csv` | 332 rows of drug, gene, site name, source | `evidence/assemble_evidence_table.py`, `perturbation/gtopdb_drug_targets.py` | Yes, but it holds no measured number: site names only |
| `configs/curated_drug_targets.csv` | 95 curated target rows, 17 with a `p_affinity` | `evidence/curated_drug_wiring.py`, `perturbation/map_drug_targets_to_graph_nodes.py` and three others | Yes |
| `configs/psychiatric_drug_additions_v4_draft.csv` | 126 rows, 66 with a `p_affinity` | `evidence/assemble_evidence_table.py`, `evidence/curated_drug_wiring.py` | Yes (v4 additions) |
| `configs/edge_negative_likelihood_ratios.csv` | 8 likelihood-ratio rows from 9 published rates | `graph/edge_negative_evidence.py` and five loaders | Yes, as edge priors (not as an edge weight or clamp) |
| `configs/drug_plasma_carriers_v4.csv`, `configs/drug_plasma_carriers.csv` | carrier identity per drug, with the label sentence | `experiments/` only | Carrier identity only; no number is taken from the sentence |
| `mechanistic_pathway_learning/graph/membrane_potential.py` | resting concentrations, leak conductances, resting potential, calcium conductance, 11 mixed-pore permeability ratios, 3 pool sensitivities | `graph/reactome_import.py` | Sodium, potassium and chloride constants: yes (item 35). Calcium and the pore terms: item 37 build only, and the file says "no graph carries item 37 yet" |
| `mechanistic_pathway_learning/graph/compartment_resting_ph.py` | 10 resting pH values | `graph/compartment_ph.py` route | Yes |
| `mechanistic_pathway_learning/models/linear_response_encoder.py` | `PH_ACTIVITY_WIDTH_BOUNDS` (0.7, 2.8), seed 1.5 | the encoder | Yes |
| `docs/item37_rulings_draft_2026-11-13.md`, `docs/preregistration.md` 37a to 37o | ruled values and ranges in prose | no code | No: these are the values the item 37 build will take; most are still placeholders `[P 1]` to `[P 19]` whose tables sit in earlier sessions' scratchpads, not in the repository |

Not in the repository, so not classifiable row by row here: the ChEMBL, DrugCentral and GtoPdb affinities
(`data/raw/chembl_37`, `data/raw/gtopdb_2026` are on this disk but outside git), and the exposure tables
(Lombardo et al. 2018 unbound fractions, Schulz et al. 2020 therapeutic ranges, the Kp,uu tables), which
`experiments/build_drug_exposure_table.py` reads from `data/raw/exposure`, a directory that is neither in git nor on
this disk. What the repository records about them: `docs/exposure_sources/schulz2020.md` describes the therapeutic
cells as ranges ("Forms of the therapeutic cell: range 504, range_with_bracketed_extension 201, approx_range 68, up_to
48, ..."), which are reference ranges, class (b), not measurement spreads. No claim is made here about spreads in the
other tables.

## 3. Counts per file

| file or location | values | (a) spread | (b) range, not a spread | (c) single value | (c-limit) one-sided | (d) no source text |
|---|---|---|---|---|---|---|
| `configs/drug_label_protein_binding.csv` | 123 | 3 | 27 | 72 | 21 | 0 |
| `configs/kalvass2007_table2.csv` | 136 | 67 | 0 | 67 | 2 | 0 |
| `configs/occupancy_calibration.json` | 5 | 0 | 0 | 0 | 0 | 5 (fitted in this project; see 4.3) |
| `configs/binding_sites.csv` | 0 numeric | - | - | - | - | - |
| `configs/curated_drug_targets.csv` (`p_affinity`) | 17 | 0 | 0 | 6 | 0 | 11 |
| `configs/psychiatric_drug_additions_v4_draft.csv` (`p_affinity`) | 66 | 0 | 0 | 0 | 0 | 66 |
| `configs/edge_negative_likelihood_ratios.csv` (the 9 published rates behind 7 valued rows; the eighth row, go_not, is blank) | 9 | 0 | 3 | 6 | 0 | 0 |
| `graph/membrane_potential.py`, monovalent constants (6 concentrations, 3 leak conductances, V_m) | 10 | 0 | 0 | 10 | 0 | 0 |
| `graph/membrane_potential.py`, calcium (2 concentrations, 1 conductance) | 3 | 0 | 3 | 0 | 0 | 0 |
| `graph/membrane_potential.py`, `MIXED_PORE_PERMEABILITIES` (11 classes) | 11 | 1 | 2 | 5 | 0 | 3 (stated assumptions) |
| `graph/membrane_potential.py`, `PUMP_CLAMPED_POOL_SENSITIVITY` | 3 | 0 | 0 | 0 | 0 | 3 (derived in this project) |
| `graph/compartment_resting_ph.py` | 10 | 0 | 1 | 6 | 0 | 3 ("reasoned") |
| `models/linear_response_encoder.py`, pH activity width | 1 | 0 | 1 (already a bound) | 0 | 0 | 0 |
| item 37 draft and preregistration 37a to 37o, values quoted in prose (section 4.8; not exhaustive of the placeholders) | 20 listed | 4 | 13 | 3 | 0 | - |

The kalvass (c-limit) rows are vinblastine's fu,plasma ">= 0.09" and desloratadine's Kp,brain "<1.0".

## 4. The rows, file by file

### 4.1 `configs/drug_label_protein_binding.csv` (123 rows; quotations are the `label_sentence` column)

**(a) A measurement spread: 3 rows.**

| line | drug | recorded bound % (low-high) | fraction_unbound in file | kind | label_sentence (verbatim from the file) |
|---|---|---|---|---|---|
| 73 | nalmefene | 45.0-45.0 | 0.55 | coefficient of variation ("CV 4.1%"); the sentence does not say across what (replicates, subjects or concentrations) | "Ultrafiltration studies of nalmefene have demonstrated that 45% (CV 4.1%) is bound to plasma proteins over a concentration range of 0.1 to 2 mcg/mL." |
| 119 | zaleplon | 60.0-60.0 | 0.4 | plus or minus ("60%±15%"); not said whether SD, SE or range, nor n. 15 points on 60% bound is 25 to 55% unbound | "The in vitro plasma protein binding is approximately 60%±15% and is independent of zaleplon concentration over the range of 10 ng/mL to 1000 ng/mL." |
| 123 | zolpidem | 92.5-92.5 | 0.075 | plus or minus ("92.5 ± 0.1%"); not said whether SD or SE, nor n | "Distribution Total protein binding was found to be 92.5 ± 0.1% and remained constant, independent of concentration between 40 and 790 ng/mL." |

None of the three says what the spread is a spread of (SD or SE, across replicates or subjects), nor n. Zaleplon's is
the only wide one.

**(b) A range that is not a measurement spread: 27 rows** (3 b1, 1 b2, 1 b3, 6 b4, 16 b5). For each, the file's
`fraction_unbound` is one minus the midpoint of the two bound percentages.

| line | drug | recorded bound % (low-high) | fraction_unbound in file | kind of range | label_sentence (verbatim from the file) |
|---|---|---|---|---|---|
| 4 | amisulpride | 25.0-30.0 | 0.725 | b4 range given with a concentration range; what the range spans is not said | "Plasma protein binding is 25% to 30% in the concentration range from 37 to 1850 ng/mL." |
| 11 | bromocriptine | 90.0-96.0 | 0.07 | b5 kind not said | "Distribution In vitro experiments showed that bromocriptine was 90% -96% bound to serum albumin." |
| 16 | cabergoline | 40.0-42.0 | 0.59 | b5 kind not said | "Distribution Protein binding of cabergoline was 40% to 42%." |
| 21 | cinacalcet | 93.0-97.0 | 0.05 | b5 kind not said | "Cinacalcet is approximately 93% to 97% bound to plasma protein(s)." |
| 22 | clobazam | 80.0-90.0 | 0.15 | b5 kind not said | "The in vitro plasma protein binding of clobazam and N-desmethylclobazam is approximately 80% to 90% and 70%, respectively." |
| 26 | cocaine | 84.0-92.0 | 0.12 | b2 across studies ("described in literature") | "Distribution Cocaine has been described in literature as approximately 84-92% bound to human plasma proteins." |
| 27 | codeine | 7.0-25.0 | 0.84 | b5 kind not said | "Codeine is about 7 to 25% bound to plasma proteins and does not accumulate in body tissues." |
| 40 | felbamate | 22.0-25.0 | 0.765 | b1 across albumin concentrations ("dependent on the albumin concentration") | "Binding ranged from 22% to 25%, mostly to albumin, and was dependent on the albumin concentration." |
| 44 | fosphenytoin | 95.0-99.0 | 0.03 | b5 kind not said | "Distribution Fosphenytoin is extensively bound (95% to 99%) to human plasma proteins, primarily albumin." |
| 48 | hydromorphone | 8.0-19.0 | 0.865 | b5 kind not said | "12.3 Pharmacokinetics Distribution At therapeutic plasma levels, hydromorphone is approximately 8 to 19% bound to plasma proteins." |
| 53 | lasmiditan | 55.0-60.0 | 0.425 | b5 kind not said (the sentence says binding is independent of concentration, so not across concentrations) | "Distribution The human plasma protein binding of lasmiditan is approximately 55% to 60% and independent of concentration between 15 and 500 ng/mL." |
| 54 | lemborexant | 88.0-94.0 | 0.09 | b3 two matrices: 88% in vitro, 94% in clinical samples | "Plasma protein binding of lemborexant is approximately 88% in vitro and 94% in clinical samples." |
| 56 | levonorgestrel | 97.5-99.0 | 0.0175 | b5 kind not said | "Levonorgestrel is about 97.5 to 99% protein-bound, principally to sex hormone binding globulin (SHBG) and, to a lesser extent, serum albumin." |
| 62 | methadone | 85.0-90.0 | 0.125 | b5 kind not said | "In plasma, methadone is predominantly bound to α 1 -acid glycoprotein (85% to 90%)." |
| 63 | methocarbamol | 46.0-50.0 | 0.52 | b5 "ranges between ... in healthy volunteers"; may be a range across subjects or studies, the sentence does not say | "Pharmacokinetics In healthy volunteers, the plasma clearance of methocarbamol ranges between 0.20 and 0.80 L/h/kg, the mean plasma elimination half-life ranges between 1 and 2 hours, and the plasma protein binding ranges between 46% and 50%." |
| 64 | methylphenidate | 10.0-33.0 | 0.785 | b5 kind not said | "Distribution Plasma protein binding is 10% to 33%." |
| 71 | morphine | 30.0-35.0 | 0.675 | b5 kind not said | "The volume of distribution (Vd) for morphine is approximately 3 to 4 liters per kilogram and morphine is 30 to 35% reversibly bound to plasma proteins." |
| 75 | naratriptan | 28.0-31.0 | 0.705 | b4 range given with a concentration range; what the range spans is not said | "Plasma protein binding is 28% to 31% over the concentration range of 50 to 1,000 ng/mL." |
| 77 | neostigmine | 15.0-25.0 | 0.8 | b5 kind not said | "Protein binding of neostigmine methylsulfate to human serum albumin ranges from 15 to 25%." |
| 84 | paroxetine | 93.0-95.0 | 0.06 | b1 across concentrations (two stated concentrations) | "Approximately 95% and 93% of paroxetine is bound to plasma protein at 100 ng/mL and 400 ng/mL, respectively." |
| 85 | perampanel | 95.0-96.0 | 0.045 | b4 range given with a concentration range; what the range spans is not said | "Distribution Data from in vitro studies indicate that, in the concentration range of 20 to 2000 ng/mL, perampanel is approximately 95 to 96% bound to plasma proteins, mainly bound to albumin and α1-acid glycoprotein." |
| 86 | pitolisant | 91.0-96.0 | 0.065 | b5 kind not said | "Serum protein binding is approximately 91% to 96%." |
| 93 | rasagiline | 88.0-94.0 | 0.09 | b4 "ranges from" with a concentration range; what the range spans is not said | "Plasma protein binding ranges from 88 to 94% with mean extent of binding of 61 to 63% to human albumin over the concentration range of 1 to 100 ng/mL." |
| 105 | sumatriptan | 14.0-21.0 | 0.825 | b4 range given with a concentration range; what the range spans is not said | "Distribution Protein binding, determined by equilibrium dialysis over the concentration range of 10 to 1,000 ng/mL is low, approximately 14% to 21%." |
| 113 | topiramate | 15.0-41.0 | 0.72 | b4 range given with a concentration range; what the range spans is not said | "Topiramate is 15% to 41% bound to human plasma proteins over the blood concentration range of 0.5 to 250 mcg/mL." |
| 114 | trazodone | 89.0-95.0 | 0.08 | b5 kind not said | "Protein Binding Trazodone is 89 to 95% protein bound in vitro at concentrations attained with therapeutic doses in humans." |
| 116 | valproate | 81.5-90.0 | 0.1425 | b1 across concentrations ("concentration dependent"); the label gives the free fraction | "For example, because the plasma protein binding of valproate is concentration dependent, the free fraction increases from approximately 10% at 40 mcg/mL to 18.5% at 130 mcg/mL." |

Notes recorded in the file's `note` column that bear on these: morphine, "one other label gives 20% to 35%"; valproate,
"the label gives the free fraction, 10 to 18.5 percent, which rises with concentration; the bound percentages are 100
minus those"; clobazam, "the first range is clobazam's".

**(c-limit) One-sided limits: 21 rows** (14 "at least", which the file records as an upper limit on the unbound
fraction; 7 "at most", a lower limit). None states a spread.

| line | drug | qualifier | bound % | 
|---|---|---|---|
| 5 | aprepitant | at least | 95.0 |
| 6 | aripiprazole | at least | 99.0 |
| 9 | brexpiprazole | at least | 99.0 |
| 10 | brivaracetam | at most | 20.0 |
| 17 | cannabidiol | at least | 94.0 |
| 20 | cevimeline | at most | 20.0 |
| 32 | diflunisal | at least | 99.0 |
| 35 | duloxetine | at least | 90.0 |
| 45 | gabapentin | at most | 3.0 |
| 51 | lacosamide | at most | 15.0 |
| 55 | levetiracetam | at most | 10.0 |
| 76 | nefazodone | at least | 99.0 |
| 79 | opicapone | at least | 99.0 |
| 83 | paricalcitol | at least | 99.8 |
| 89 | quazepam | at least | 95.0 |
| 95 | remimazolam | at least | 91.0 |
| 99 | ropinirole | at most | 40.0 |
| 112 | tolcapone | at least | 99.9 |
| 115 | ulipristal | at least | 94.0 |
| 117 | varenicline | at most | 20.0 |
| 121 | ziprasidone | at least | 99.0 |

**(c) A single value with no spread: 72 rows** (the remaining rows). Of these, three carry a recorded second figure
that is not a spread: doxepin (line 34; `note`: "one other label gives 76%", a difference between labels), sufentanil
(line 104; "approximately 93% in healthy males, 91% in mothers and 79% in neonates", three populations) and Lumateperone
(line 59; measured "at 5 µM (about 70-fold higher than therapeutic concentrations)"). Nafarelin (line 72) is "at 4°C".

**(d): 0 rows.** Every row holds its label sentence, set id and effective time.

Beside the file, the item 37 draft (ruling C9, lines 1414 to 1440) holds second readings for two drugs. Sertraline:
the label's "(98%)" is a single value; Warrington 1991 and Ronfeld et al. 1997 give "1.39 to 1.53% unbound", which the
draft records as "Table 1's four group means ... mean 1.46%", "11 volunteers per group", dialysis "at ambient
temperature". That is a range of group means, class (b), not a stated spread; the ruled 0.015 is not yet in any
configs file. Paroxetine: Kaye et al. 1989, "has been estimated by ultrafiltration to be about 95%", and the FDA, EMA
and Health Canada sentences the draft quotes, all single values with no spread.

### 4.2 `configs/kalvass2007_table2.csv` (136 rows; 34 compounds, mouse; quotations are `value_as_printed`)

The file's `table_or_file` column: "Table 2, p. 663 (Kalvass, Maurer & Pollack, Drug Metab Dispos 2007;35(4):660-666,
doi 10.1124/dmd.106.012294)". Its `note` column says the rows were "TRANSCRIBED FROM A RENDERED PAGE IMAGE AND NOT YET
SPOT-CHECKED against the PDF text layer". The file does not record whether "+/-" is a standard deviation or a standard
error, nor n. No code reads the file.

**(a): 67 rows**, every unbound fraction but one (33 of 34 fu,plasma and all 34 fu,brain, equilibrium dialysis):

| compound_as_printed | fu,plasma value_as_printed | fu,brain value_as_printed |
|---|---|---|
| Alfentanil (Al) | 0.26 +/- 0.04 | 0.32 +/- 0.11 |
| Amprenavir (A) | 0.075 +/- 0.008 | 0.091 +/- 0.005 |
| Cetirizine (C) | 0.160 +/- 0.009 | 0.072 +/- 0.007 |
| Cimetidine (Ci) | 0.81 +/- 0.07 | 0.53 +/- 0.10 |
| Desloratadine (Dl) | 0.055 +/- 0.002 | 0.0071 +/- 0.0008 |
| Dexamethasone (Dex) | 0.272 +/- 0.014 | 0.098 +/- 0.010 (n=5) |
| Digoxin (Dg) | 0.33 +/- 0.02 | 0.0156 +/- 0.0011 |
| Diphenhydramine (D) | 0.33 +/- 0.02 | 0.058 +/- 0.003 |
| Doxorubicin (Dox) | 0.22 +/- 0.03 | 0.0014 +/- 0.0005 |
| Eletriptan (Ele) | 0.28 +/- 0.03 | 0.055 +/- 0.004 |
| Fentanyl (F) | 0.17 +/- 0.04 | 0.07 +/- 0.005 |
| Fexofenadine (Fex) | 0.35 +/- 0.03 | 0.077 +/- 0.014 |
| Hydroxyzine (H) | 0.062 +/- 0.008 | 0.014 +/- 0.002 |
| Indinavir (I) | 0.058 +/- 0.007 | 0.100 +/- 0.008 |
| Ivermectin (Iv) | 0.024 +/- 0.008 (n=5) | 0.0009 +/- 0.00007 (n=4) |
| Loperamide (Lop) | 0.023 +/- 0.008 (n=5) | 0.0046 +/- 0.0005 (n=4) |
| Loratadine (L) | 0.0045 +/- 0.00017 | 0.00178 +/- 0.00015 |
| Meperidine (Me) | 0.38 +/- 0.03 | 0.13 +/- 0.019 |
| Methadone (M) | 0.147 +/- 0.007 | 0.029 +/- 0.002 |
| Morphine (Mor) | 0.50 +/- 0.04 | 0.41 +/- 0.11 |
| Naratriptan (N) | 0.58 +/- 0.03 | 0.23 +/- 0.02 |
| Nelfinavir (Nel) | 0.0010 +/- 0.0004 | 0.00053 +/- 0.00004 |
| Paclitaxel (Pax) | 0.021 +/- 0.002 | 0.0028 +/- 0.0004 |
| Quinidine (Q) | 0.16 +/- 0.03 | 0.037 +/- 0.003 |
| Ranitidine (Ra) | 0.96 +/- 0.05 | 0.69 +/- 0.13 |
| Ritonavir (Rit) | 0.0027 +/- 0.0005 | 0.0106 +/- 0.0016 |
| Rizatriptan (Riz) | 0.62 +/- 0.02 | 0.348 +/- 0.014 |
| Saquinavir (Sq) | 0.00043 +/- 0.00007 | 0.00190 +/- 0.00016 |
| Sufentanil (Su) | 0.054 +/- 0.014 | 0.034 +/- 0.010 |
| Sumatriptan (Sum) | 0.63 +/- 0.03 | 0.36 +/- 0.03 |
| Triprolidine (T) | 0.31 +/- 0.02 | 0.092 +/- 0.002 |
| Verapamil (V) | 0.11 +/- 0.03 | 0.033 +/- 0.02 |
| Vinblastine (Vi) | >= 0.09 | 0.0046 +/- 0.0004 |
| Zolmitriptan (Z) | 0.98 +/- 0.11 (n=5) | 0.54 +/- 0.08 |

**(c): 67 rows; (c-limit): 2 rows.** The 68 Kp,brain rows (mdr1a(+/+) and mdr1a(-/-), method "literature or
experimental") are printed as single values, one of them a limit (desloratadine, mdr1a(+/+), "<1.0"); vinblastine's
fu,plasma is ">= 0.09".

### 4.3 `configs/occupancy_calibration.json` (5 numbers)

`slope_on_the_placeholder` 0.5321573140314616, `bias_log10` -0.752737242403582, `lowest_fitted_p_affinity` 4.27,
`highest_fitted_p_affinity` 10.4, `fitting_drug_count` 115. These are fitted in this project by least squares, not
read from a source, so the file holds no source text and no spread: class (d). The module docstring
(`perturbation/occupancy_calibration.py`) records a spread for the slope from the project's own measurement: "A
bootstrap over the 115 fitting drugs puts the slope on the placeholder at [0.42, 0.64]"
(`docs/occupancy_coverage_and_shift_transfer.md` is named as its source). No interval is recorded for the bias. The
two affinity limits already act as a clamp on the calibration's input ("The prediction is clamped to the affinity
range it was fitted on").

### 4.4 `configs/binding_sites.csv` (332 rows)

Columns `drug, gene, site, source, evidence, site_id`. It names binding sites and holds no measured number, so no row
has a spread to classify.

### 4.5 `configs/curated_drug_targets.csv` and `configs/psychiatric_drug_additions_v4_draft.csv` (`p_affinity`)

No row in either file records a spread or a range for its affinity.

- `curated_drug_targets.csv`, 17 rows with a value. **(c) 6 rows**, the value stated in recorded text: solriamfetol
  SLC6A3 4.85 and SLC6A2 5.43 (lines 63, 64; `note`: US 12.2: 'binds to the dopamine transporter and norepinephrine
  transporter with low affinity (Ki=14.2 uM and 3.7 uM, respectively)'); periciazine DRD1 8.0 (line 44; "GtoPdb REST
  ligand 9216 human interactions ...: D1 receptor antagonist pKi 8.0"); pizotifen HTR1A 7.4 (line 84; "GtoPdb ligand
  93 ..., 5-HT1A antagonist pKi 7.4"); budipine CHRM1 5.96 (line 95; "Klockgether measured IC50 36 uM against [3H]TCP
  binding and 1.1 uM against [3H]QNB", a paraphrase in the note, not a quotation); valbenazine SLC18A2 6.82 (line 96;
  `p_affinity_source`: "US label 12.2 (human Ki about 150 nM)"). **(d) 11 rows**, a database value with no source
  text: stiripentol SLC6A1 (79), pizotifen HTR2C, HTR2B, CHRM1 (81 to 83), nefopam SLC6A4, SLC6A2 (86, 87), budipine
  GRIN1 and GRIN2A to GRIN2D (90 to 94), each "DrugCentral 2027 ... Ki" or "IC50".
- `psychiatric_drug_additions_v4_draft.csv`, 66 rows with a value (46 Ki, 10 EC50, 8 IC50, 1 Kd, 1 AC50). **(d) 66
  rows**: `p_affinity_source` is a database name or record id only ("GtoPdb", "DrugCentral:CHEMBL",
  "ChEMBL:CHEMBL751379", ...).

### 4.6 `configs/edge_negative_likelihood_ratios.csv` and `graph/edge_negative_evidence.py` (`PUBLISHED`)

These are rates behind edge priors, not edge weights. Quotations are the file's `quote` column.

| published number | value used | class | quotation |
|---|---|---|---|
| negatome_contradiction_rate | 0.08 | (b) b2, range over years and over datasets | "grew substantially from 0% in 1999 to 7% in 2002 where it stabilized, oscillating between 6.5% and 8%" (Smialowski 2010); "8%, 5% and 6% for the manual, structure and merged dataset" (Blohm 2014) |
| huri_interactome_fraction | 0.02 (the lower end) | (b) an estimate's range, kind not said | "HuRI is estimated to represent 2-11% of the binary protein interactome" (Luck 2020) |
| knockdown_bound_fraction | 0.854 | (b) lowest-to-highest range of observations, with a median | "ranged between 16.2% and 95.3% with a median of 85.4%" (Cusanovich 2014) |
| knockdown_bound_response | 0.079 | (c) | "(median = 7.9%; Figure 3C; mean relative enrichment = 1.02)" |
| knockdown_relative_enrichment | 1.02 | (c) | as above |
| y2h_false_reports_per_screen | 8e-6 | (c) | "approximately eight out of every million non-interacting pairs tested falsely report positive in Y2H-CCSB" (Venkatesan 2009) |
| huri_screens | 9 | (c), a count | "We screened this search space a total of nine times" |
| huri_genome_fraction | 0.90 | (c) | "~90% of the protein-coding genome" |
| chembl_kappa_at_10_um | 0.40 | (c) | "Table 2: K i, only activity, kappa 5 = 0.40, MCC 5 = 0.40" (Landrum and Riniker 2024) |

### 4.7 Constants held in code

Quotations for `membrane_potential.py` were read in `docs/membrane_potential_constants.md` and in row 9.113 of
`docs/open_decisions.md`.

| constant | value | class | recorded source text |
|---|---|---|---|
| [Na+]o, [K+]o, [Cl-]o, [Na+]i, [K+]i, [Cl-]i | 145, 3.5, 119, 14.0, 122.9, 5.2 mM | (c) x 6 | Düsterwald et al. 2018, Table 1, one number per row (`docs/membrane_potential_constants.md`, set A). Parameters and steady-state variables of a pump-leak model, so no spread is printed |
| g_Na, g_K, g_Cl leak | 20, 70, 20 µS/cm2 | (c) x 3 | same Table 1; the doc notes g_K and g_Na are attributed there to Kager et al. 2000 and g_Cl has "no citation given in Table 1" |
| V_m | -72.6 mV | (c) | same Table 1, row Vm |
| [Ca2+]o, [Ca2+]i | 2 mM, 70 nM | (b) b2/b3 x 2 | Raimondo et al. 2015 Table 1: "Ca2+ \| 70 nM \| 2 mM \| +137 mV" (single values). Second source in row 9.113, Silver and Erecińska 1990: "Concentrations of external calcium in the three regions of the brain investigated in this work were 1.49-1.56 mM" (range across three regions) and "[Ca2+]i varied between <10^-8 and 10^-7 M from cell to cell" (a range across cells; of the kinds here the nearest to a spread across subjects, but lowest to highest and with an open lower end) |
| calcium resting conductance | 6.3e-3 µS/cm2 | (b) b3 | Wu et al. 2018, single value, no quotation of it held (row 9.113 states it in prose); alternative route Hay et al. 2011's fitted model, 4.0e-3; the code comment: "two independent routes agree only within a factor of 1.6" and the model's "own bounds allow a factor of three either way" |
| HCN P_Na/P_K | 0.35 | **(a)** | Macri et al. 2012: "Permeability ratios (P Na /P K ) ... were 0.35 +/- 0.02 (n = 12 cells)"; also "The measured reversal potentials were -24.6 +/- 1.8 mV for HCN2 (n = 12 cells, squares)" and, low extracellular K+, "-25.5 +/- 2.6 mV and 0.23 +/- 0.02". SD or SE not recorded |
| neuronal nicotinic P_K/P_Na | 1.2 in code (ruled to 1.23, draft section 10) | (b) b3 | Haghighi and Cooper 2000: "P K /P Na was 1.2 (our unpublished observations)"; Nutter and Adams 1995: "permeability ratios of 2.09, 1.27, 1.23, 1.11, 1.00, and 0.75"; Sacchi et al. 2011: "from 1.40 to 0.92" across membrane potential |
| AMPA P_Na/P_Cs | 0.88 | (b) b3 | Jonas and Sakmann 1992: "P Na /P Cs = 0.88 and 0.84" (two cell types; caesium standing in for potassium) |
| muscle nicotinic, 5-HT3, P2X, NALCN, Nav | 1.1, 1.10, 1.0, 1.0 (ruled to 0.92), 1/12 | (c) x 5 | Adams, Dwyer and Hille 1980 "1.4, 1.3, 1.1, 1.0, and 0.9"; Yang 1990 "1.22, 1.10, 1.01, 1.00, and 0.99"; Evans et al. 1996 "2.3, 1.0, 1.0, 0.95"; Ren 2011 "equally permeable to Na+, K+, and Cs+" (Lu et al. 2007, draft section 10: P_Na 1.3 and P_K 1.2, and p. 374 "P_Na (1.3, n = 12) > P_K (1.2, n = 5)", n given, no spread); Hille 1972 "The ratio P(K)/P(Na) is 1/12" |
| NMDA, TRPM4/5, kainate | P_K = P_Na assumed; kainate "treated as the edited AMPA case" | (d) x 3 | stated assumptions; `docs/membrane_potential_constants.md` bounds them: "over P_K/P_Na 0.8 to 1.3 the weight moves under ±2 per cent" |
| `PUMP_CLAMPED_POOL_SENSITIVITY` | 0.0995, 0.0035, 0.833 | (d) x 3 | derived in this project from Düsterwald's Table 1 (`docs/extracellular_pool_sensitivities_2026-11-07.md`); line 127 of that file gives an independent check, "(0.108, 0.0018-0.037, 1.10-1.44)", a range across models |
| resting pH, c, n, r, m, x, l | 7.2, 7.2, 7.2, 8.0, 7.0, 4.7 | (c) x 6 | BioNumbers entry 115761 after Casey et al. 2010, read second-hand; no quotation of the entry is held, values only |
| resting pH, Golgi | 6.4 | (b) b3 | "midpoint: the entry separates cis-Golgi cisterns at 6.7 from the trans-Golgi network at 6.0" (two sub-compartments, not a spread) |
| resting pH, e, i, v | 7.4, 7.2, 4.7 | (d) x 3 | marked "reasoned" in the file, not read from the entry |
| pH activity width | seed 1.5, bounds (0.7, 2.8) | (b), already a bound | code comment: "read 71 BRENDA pH-range rows over 25 EC numbers and found a median w of 1.47 (interquartile range 1.06 to 1.82), and 0.7 and 2.8 are their tenth and ninetieth percentiles" (a spread across enzymes, not a measurement error) |

### 4.8 Values quoted in prose in `docs/item37_rulings_draft_2026-11-13.md` and `docs/preregistration.md` item 37

These are ruled or proposed inputs of the item 37 build, which no graph carries yet. The list covers every value the
draft prints with a spread or a range that a grep for plus-or-minus signs, "N to N", "range", "CI" and "n =" found,
plus the single values beside them; the per-population tables (`[P 1]` to `[P 19]`) are in earlier sessions'
scratchpads and are not in the repository, so they are class (d) as a body and are not counted.

**(a) A measurement spread: 4.**

| value | draft line | quotation (the draft's wording) | note |
|---|---|---|---|
| ambient glutamate, 25 nM | 422 | "Chiu and Jahr 2017 (owner's copy) measure 25.6 ± 3.2 nM in rat accumbens core slices at 32 °C" | SD or SE and n not recorded. The draft also gives "microdialysis values (0.2 to 35 µM)", a range across methods the paper rejects |
| HCN gating, headroom 3.3 | 386 | "V1/2 -80.5 ± 1.3 mV, k 6.7 ± 0.7, open fraction 0.235 and headroom 3.3 at -72.6 mV" (Magee 1998) | the spread is on V1/2 and k, not on the headroom, which is derived; "one laboratory for the slope, so the row stays thin" |
| TRPM7 reversal potential | 127 | "Monteilh-Zoller et al. 2003 (mouse TRPM7, sodium present, -7.2 ± 2.7 mV, n = 39)" | section 12 then finds the form has no solution at this value, so the population falls through to its sodium-free measurement |
| temazepam free-fraction fall | 1362 | "(-27%, 95% CI -3% to -44%)" (van Steveninck et al. 1994) | a within-arm change, open as `[R 2]`; not a graph value today |

**(b) A range that is not a measurement spread: 13.**

| value | where | quotation | kind; 37g |
|---|---|---|---|
| D2 resting occupancy, headroom 8.1 | draft 696-698; prereg 37g | "about 11 per cent of striatal D2 occupied at rest, range 8 to 21 per cent, i.e. a headroom of 8.1 with a range of 3.8 to 11.5" (Caravaggio et al. 2020, pooled human PET and SPECT) | b2 across pooled studies. **37g clamp**: learned inside 3.8 (soft) and 11.5 |
| HTR1A affinity | draft 637-650; prereg 37g | "GtoPdb's range for 5-HT1A (0.2 to 0.794 nM)"; clamp "0.2 nM at the low end and the null bound's 9 nM at the high end" | b2 database range. **37g clamp**, widened |
| the other receptor affinities carrying a GtoPdb range | draft 582, 656 | "45 of those carry a GtoPdb range (35 class A and 9 class C GPCRs and one Cys-loop receptor; 32 are drug targets)" | b2. **37g clamp**, each "clamped to its own published range". The 45 ranges themselves are not in the repository |
| extracellular Mg2+, 0.8 mM | draft 468-477; prereg 37d | "ionised 0.8 mM, range 0.66 to 1.15 mM"; Mercieri et al. 2012 "0.83 mmol/l ionised and 1.19 mmol/l total in the same lumbar CSF of 16 adults"; Ding et al. 2016 "0.69 to 0.70 mM awake and 0.80 to 0.83 mM asleep" | b2/b3 across studies, species and states; no SD is recorded for Mercieri's 16 adults |
| alpha-1-acid glycoprotein | prereg 37j, line 3199 | "0.75 g/L with the range 0.4 to 1.2 g/L (the owner: \"use .75 with range .4-1.2\")" | reference range (across people), the owner's numbers; no source text held |
| albumin | prereg 37j, line 3202 | "42.5 g/L with the range 42 to 47 g/L and the starting point kept at 42.5" | reference range, the owner's numbers |
| sertraline unbound fraction | draft 1433 | "1.39 to 1.53% unbound ... mean 1.46%", "Table 1's four group means" | range of group means |
| buspirone charged fraction | draft 1090 | "The within-group range rides with the fraction (buspirone 0.40 to 0.61)" | range from the temperature-shift group, carried to bounds by 37j |
| tiagabine tautomeric constant | draft 1063 | "log KZ about 4.7, 3.7 to 5.7, from arecaidine against its methyl ester; the pass's estimate" | an estimate's range, not a measurement |
| albumin form-shift parameters | draft 1067; prereg 37j | "started at zero and bounded at plus or minus one log unit on Dargó et al. 2020's measured pKa shifts on binding" | already a bounded learned parameter |
| exported ambient dopamine | draft 936-939 | "7 to 20 nM, Chen 2005; 20 to 30 nM, awake voltammetry" | b3 across methods; ruled to be carried "to the bounds for the learned param" |
| ambient serotonin | draft 957-958 | "1.4 nM by microdialysis against 52 to 77 nM by voltammetry" | b3 across methods; unruled |
| Mg2+-block voltage dependence per GluN2 class | draft 493-496 | "about 1.05 for NR2A and NR2B against 0.73 to 0.75 for NR2C and NR2D" (Kuner and Schoepfer 1996) | range across two subunits |

**(c) Single values with no spread recorded beside them: 3 of note.** 5-HT3A fractional calcium current "3.2 per
cent" (draft 355-359; the 4.1 per cent without ATP is a different condition, and "Unreplicated"); forebrain glycine
"9.25 uM in awake rat mPFC, n = 25" (draft 731; Hashimoto et al. 1995 Table 1; n is recorded, a spread is not);
paroxetine "about 95%" (draft 1433; Kaye et al. 1989).

## 5. Where a bound or range that 37g uses is already recorded

37g (`docs/preregistration.md` line 3034): "the bound is the published range where only a range exists, a depletion
null where one exists, and a measured occupancy where one exists; a parameter with no bound of any kind stays fixed".
Values already learned inside such a clamp, which under the draft row would take no further offset:

| value | bound recorded | where |
|---|---|---|
| D2 headroom | 3.8 (soft) to 11.5, seed 8.1 | prereg 37g; draft 695-699, 944-955 |
| HTR1A affinity | 0.2 nM to 9 nM (soft; GtoPdb's 0.2 to 0.794 nM widened to the depletion-null bound) | prereg 37g; draft 637-652 |
| 43 further receptor affinities with a GtoPdb range | each its own published range, initialised at the midpoint | prereg 37g; draft 582, 656-661. The ranges are `[P 9]` and not in the repository |
| occupancy-split fallback (37h) and carrier-share fallback (37j) | soft clamp to the class's sourced range | prereg 37h, 37j; the class statistics are `[P 11]` and `[P 14]` |
| albumin form-shift parameters (37j) | plus or minus one log unit | prereg 37j; draft 1067 |
| charged fraction where a drug's constants disagree (37j) | "the spread becomes bounds on a learned charged fraction or is propagated through the calculation" | prereg 37j, line 3186 |
| pH activity width | 0.7 to 2.8, seed 1.5 (built) | `models/linear_response_encoder.py` lines 323-324 |
| derived Pf for TRPV3 | "the geometric mean of the Pf derived at each end, the ends kept as its interval, with a sensitivity run" | prereg 37c, line 2924 (an interval for a sensitivity run, not a learned clamp) |

None of the config files of section 4.1 to 4.6 records a 37g bound: `drug_label_protein_binding.csv` holds
`percent_bound_low` and `percent_bound_high`, which are the label's printed range and not a ruled clamp, and
`occupancy_calibration.json` holds the fitted affinity support, a clamp on the calibration's input and not on a
learned parameter.

## 6. What this means for the draft row's first condition (reported, not interpreted for a decision)

- Among values a graph reads today, **one** has a stated measurement spread in the repository's text: the HCN
  permeability ratio (0.35 +/- 0.02), and its pore term is an item 37 quantity that no built graph carries.
- Among the protein-binding values 37j would take, **3 of 123** label rows state a spread (nalmefene, zaleplon,
  zolpidem), none saying what kind; 27 state a range of another kind; 93 state none.
- The 67 spreads of `kalvass2007_table2.csv` are mouse values in a file no code reads, transcribed from a page image
  and not yet spot-checked.
- No affinity row held in the repository states a spread; the affinities with a recorded range are those 37g already
  clamps.

## 7. Limits of this pass

- Repository text only. Whether an original label or paper states a spread that the recorded sentence omits was not
  checked; a (c) here means the recorded text states none.
- For "+/-" values the repository does not record whether the figure is a standard deviation or a standard error, and
  records n for some only (Macri n = 12; Monteilh-Zoller n = 39).
- Section 4.8 lists what the draft's prose prints; the per-population tables behind `[P 1]` to `[P 19]` are not in
  the repository.
- ChEMBL, DrugCentral and GtoPdb affinity rows and the exposure tables are outside git and were not classified.
- The b4 and b5 kinds are the pass's reading of sentences that do not say what their range spans; a reader may
  reasonably class some (methocarbamol's "in healthy volunteers ... ranges between 46% and 50%") as a range across
  subjects.

## 8. Observations outside the question

- `mechanistic_pathway_learning/graph/compartment_resting_ph.py`, docstring line 5, says "He is right" of the owner;
  CLAUDE.md gives the owner's pronouns as they/them. Not edited (this pass edits nothing).
- `mechanistic_pathway_learning/graph/membrane_potential.py` still holds 1.2 for the neuronal nicotinic ratio and 1.0
  for NALCN, where the draft's section 10 rules 1.23 and 0.92; that is consistent with item 37 being unbuilt and is
  noted only so the inventory's values are read with it.
- No page was fetched, so no text addressed to an AI assistant was met.
