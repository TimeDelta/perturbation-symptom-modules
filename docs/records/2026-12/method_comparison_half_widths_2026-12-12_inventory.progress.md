# Progress log: inventory of the measured values decision 9.154 would let move (12 December 2026)

Engineering inventory on Opus, read-only from the code and configs of the worktree `fable-queue-1212`
(no literature reading, no judgement of sources). Report:
`docs/records/2026-12/method_comparison_half_widths_2026-12-12_inventory.md`, table beside it (`.csv`).

## Log

1. Read row 9.154 of `docs/open_decisions.md` in full (5,288 characters; `awk` on the row). Owed item `[P 25]`: "an
   inventory of the measured values the graph uses whose source states a spread". Condition (1): a half-width only
   where the source states a spread or a sourced method-comparison study supplies one; a value with no stated spread
   stays fixed. A value already learned inside a 37g clamp takes no offset in addition. Next: item 37g.
2. Read item 37g of `docs/preregistration.md` (line 3172 onward). Learned inside clamps already: the affinities
   (published range, HTR1A widened to 0.2 to 9 nM), D2 headroom 8.1 (3.8 to 11.5). These are excluded from 9.154's
   scope by its own sentence. Next: find the code and configs holding measured values now fixed.
3. Read `mechanistic_pathway_learning/graph/plasma_binding.py` (topology only: carriage edges, sign 0, no measured
   number), `drug_entry_nodes.py` (mechanism magnitude is a share, not a measurement; sequesters/clears edges carry
   sign -1 and no number), `models/exposure_ramp.py` (no measured value; levels are fractions of a full input).
   `models/linear_response_encoder.py`: pH activity width seeded 1.5, bounded 0.7 to 2.8 (BRENDA percentiles), learned
   inside a bounded transform, so already a 37g-style clamp, excluded by 9.154's own sentence.
4. Read `graph/compartment_resting_ph.py`: `RESTING_PH_BY_COMPARTMENT`, 10 compartments (7 "review", 3 "reasoned"),
   no spread stated; Golgi is the midpoint of two sub-compartment values (6.7 and 6.0), a range across
   sub-compartments, not an error; HeLa imaged values kept beside. The docstring says no code reads them yet
   (checked 27 November 2026).
5. Read `graph/membrane_potential.py`: `RESTING_CONCENTRATION_MILLIMOLAR` 8 values (6 from Duesterwald et al. 2018
   Table 1, a model's parameter table; Ca2+ 2 from Raimondo et al. 2015 "typical rest", second source Silver and
   Erecinska a range 1.49-1.56 mM and 69-74 nM recorded in the comment); `LEAK_CONDUCTANCE...` 3 values;
   `REPORTED_RESTING_POTENTIAL_MILLIVOLTS` -72.6; `CALCIUM_RESTING_CONDUCTANCE...` 6.3e-3 (Wu et al. 2018, with Hay
   et al. 2011's 4.0e-3 as the alternative, "agree only within a factor of 1.6"); `MIXED_PORE_PERMEABILITIES` 11 pores
   (2 assumed P_K = P_Na, 1 "treated as AMPA"). `PUMP_CLAMPED_POOL_SENSITIVITY` is derived, not measured.
6. Read `docs/membrane_potential_constants.md` section 2 (reconciliation table): only HCN's ratio is recorded with a
   spread (Macri et al. 2012, "0.35 +/- 0.02 (n = 12 cells)", kind of +/- not stated in the quote); NALCN's Lu et al.
   2007 ratios carry n (12 and 5) and no spread; the others are single numbers. Next: exposure quantities.
7. Read `experiments/build_drug_exposure_table.py` docstring and `docs/generated/drug_exposure_table.md` (v4 build,
   222 compounds): fu (163), half-life (135), CL (137), fe urine (134), B:P (64), Schulz therapeutic total concentration
   (161), Kp,uu,brain (94). Source tables live under `data/raw/exposure` (not in git, not in this worktree). The
   transcription scripts show Lombardo 2018 Table S1 has one value per compound per column (no spread column), Benet 2011
   single values, B:P single values, Schulz 2020 a printed range (therapeutic reference range) and half-life as
   printed. Next: configs with measured values (protein binding, Kp,uu, affinities).
8. Read `perturbation/occupancy_calibration.py` and `configs/occupancy_calibration.json`: slope and bias are fitted,
   not measured; the 0.9 placeholder is an assertion. Not in scope. Affinities are "recorded for the occupancy
   weighting of amendment item 37, which is not built" (`map_drug_targets_to_graph_nodes.py`), and 37g learns them
   inside clamps, so they are out of 9.154's scope by its own sentence; listed with that note.
9. Read prereg 37j (fu an attribute of the compound's node; reference albumin 42.5 g/L range 42-47, AGP 0.75 g/L range 0.4-1.2;
   pKa spreads become bounds or are propagated), R4's ruling (fu constant; a sourced range carried as bounds only
   where a physiological swing is measured: valproate, diazepam, a few AGP ligands), 37k, 37l, and the [P n] list.
10. `configs/drug_label_protein_binding.csv` (123 rows, one per compound, last changed 351f2351, 11 October 2026):
    3 sentences state a spread of the binding value (nalmefene "45% (CV 4.1%)", zaleplon "60%±15%", zolpidem
    "92.5 ± 0.1%"; the kind of +/- is not stated in either sentence); riluzole's "CV=35%" is of its half-life, not its
    binding. 27 rows print a range (low != high); 21 rows are one-sided (14 "at least", 7 "at most").
    `fraction_unbound` = 1 - midpoint of the printed range (`experiments/read_label_protein_binding.py` line 206).
11. `configs/centrally_acting_drugs.csv` (924 rows; 158 with a Kp,uu,brain, last changed bb9895cd, 12 October 2026):
    the value is the median of the retrieved values of the best species class; 90 rest on one value, 68 on 2 to 10,
    of which 62 have min != max (a range of observations across tables, not an interval). Stale by decision 9.123
    (Friden 2011 via ChEMBL is not a brain-to-plasma ratio; 26 compounds cite that file, 6 rest on it alone). The
    reader (`build_drug_exposure_table.brain_exposure_summary`) takes `value_as_printed` through `number_or_none`,
    which strips <, >, ~ and commas and returns None for anything else, so a cell printed with a spread is skipped
    and a one-sided limit is read as a value; no spread column is read.
12. `configs/kalvass2007_table2.csv` (136 rows, mouse, 15 October 2026): fu,plasma 34 (33 printed "+/-", 1 ">= 0.09"),
    fu,brain 34 (all "+/-"), Kp,brain total 68 (two genotypes, no spread). No code reads it (grep over *.py).
13. Affinity configs: `curated_drug_targets.csv` 17 of 95 rows carry p_affinity; `psychiatric_drug_additions_v4_draft.csv`
    66 of 126; `drug_target_additions.csv` 3 (cocaine's transporters, Ki in uM). No row names a spread. All are
    "recorded for the occupancy weighting of amendment item 37, which is not built" and 37g learns affinities
    inside clamps: excluded from 9.154 by its own sentence.
14. Evidence-model rates: `graph/edge_negative_evidence.PUBLISHED` (9 numbers) behind
    `configs/edge_negative_likelihood_ratios.csv` (8 rows). Recorded spreads: Negatome 0.08 "oscillating between
    6.5% and 8%" (range of observations); HuRI 0.02 is the lower end of "2-11%"; 0.854 is a median whose range
    16.2%-95.3% is quoted; the rest single. `edge_prior_tiers.csv` and `soft_prior_tiers.csv` are chosen values, not
    measured: out.
15. Records with sourced values for unbuilt items (not code or configs; listed only):
    `saturation_resting_concentrations_2026-12-12.tsv` 62 rows, 24 with "±" in the value cell (in progress by other
    passes today); `ph_optimum_curation_9135_2026-12-08_rows.csv` 43 rows, 18 with optimum_low != optimum_high, 5
    with a width. The [P n] list of the preregistration names the rest (P3-P8, P13-P18; P9-P12 excluded).
Next: write the CSV (per value where the value is in the worktree, per group otherwise) and the report.
16. Checked which build reads the membrane constants: the registered `computed_from_the_pools` build reads the leak
    conductances only, as conductance shares (`driving_force_edge_weights`); the resting concentrations, V_rest, the
    calcium conductance and the permeability ratios are read by the `pores_and_clamped_pools` build alone.
17. Wrote the CSV with a script kept in the scratchpad
    (`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/inventory_9154/build_csv.py`):
    556 rows (546 per value, 10 group rows for tables not in this worktree). Counts by spread class match the
    config summaries above (label fu: 3 stated, 27 ranges, 21 limits, 72 none; Kp,uu: 62 ranges, 96 none).
    `saturation_resting_concentrations_2026-12-12.tsv`: 62 rows, 24 with "±" (one names SEM), 5 ranges, 3 "about",
    9 single, 21 empty.
Next: write the report.
18. Wrote the report. Refined the 27 label ranges by what each sentence says beside the range, per compound, after a
    regex had put felbamate (albumin concentration) with the concentration ranges: 7 name a concentration range of
    the compound, 2 give values at two concentrations, lasmiditan says "independent of concentration", felbamate
    names the albumin concentration, lemborexant two conditions, 15 nothing. CSV rebuilt; 71 values with a stated
    spread in all (3 label fu, 67 Kalvass mouse fu with no reader, 1 HCN ratio). Done; nothing committed.
