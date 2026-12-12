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
   222 drugs): fu (163), half-life (135), CL (137), fe urine (134), B:P (64), Schulz therapeutic total concentration
   (161), Kp,uu,brain (94). Source tables live under `data/raw/exposure` (not in git, not in this worktree). The
   transcription scripts show Lombardo 2018 Table S1 has one value per drug per column (no spread column), Benet 2011
   single values, B:P single values, Schulz 2020 a printed range (therapeutic reference range) and half-life as
   printed. Next: configs with measured values (protein binding, Kp,uu, affinities).
8. Read `perturbation/occupancy_calibration.py` and `configs/occupancy_calibration.json`: slope and bias are fitted,
   not measured; the 0.9 placeholder is an assertion. Not in scope. Affinities are "recorded for the occupancy
   weighting of amendment item 37, which is not built" (`map_drug_targets_to_graph_nodes.py`), and 37g learns them
   inside clamps, so they are out of 9.154's scope by its own sentence; listed with that note.
9. Read prereg 37j (fu a drug-node attribute; reference albumin 42.5 g/L range 42-47, AGP 0.75 g/L range 0.4-1.2;
   pKa spreads become bounds or are propagated), R4's ruling (fu constant; a sourced range carried as bounds only
   where a physiological swing is measured: valproate, diazepam, a few AGP ligands), 37k, 37l, and the [P n] list.
