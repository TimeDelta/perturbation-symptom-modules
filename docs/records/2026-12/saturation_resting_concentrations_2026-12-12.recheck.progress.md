# Progress log: recheck of the fix to saturation_resting_concentrations_2026-12-12.md

Pass on Fable 5.2 (claude-fable-5-2), 12 December 2026. Brief: verify findings B1 to B4 of the substance check
against the fixed record; write the .recheck.md report; edit nothing else.

- Step 0: log started. Next: read the fix log, the two checks, then the record and table as they now stand.
- Step 1: read fix log, substance check (B1-B4, N1-N11 seen), record lines 1-262 as it stands. Sections 4.1, 4.2, 4.3, 5, 6, 9 carry the dated corrections. Next: section 10, the table rows, residual wording by grep, then sources.
- Step 2: read section 10 and the table (63 lines, 12 columns each, 41 rows with a value: header counts hold). Rows
  MAM02751e/c, MAM01371c, MAM02482c, MAM01280e, the four Reinstrup rows and the receptor-current glutamate row carry
  the corrections the fix log names.
- Step 3: Ballarin 1991 saved abstract (SAT-B_pages/7d49765df00dca8c.txt): "40, 110 and 580 nM, respectively" by in
  vitro calibration and the closing sentence "in the range 40-460 nM" both present. B3 wording in the record matches.
- Step 4: Granerud 2025 saved BioC (SAT-B_check_pages/bd9b2b4e6da3c837.txt), Table 3 parsed row by row. Header
  "Glutamate (µmol/L):"; Reinstrup N 9; glutamate 17 ± 12 / 7 ± 5 / 16 ± 16; Kanthan 20.22 ± 3.39 (SEM), ND / 2,
  temporal lobe; Lindvall 1.66 ± 0.70, N 4, 20 / 1, awake; Buchanan 2.33 ± 1.97 and 2.84 ± 2.43, ND / 5, awake.
  Text: "Glutamate levels were measured in four patients"; "four of glutamate"; "This heterogeneity makes it
  difficult to compare the reported values." All as the record states. Next: Ren 2015 (excerpts, then the full text
  through the PubMed connector).
- Step 5: Ren, Sherry, Malloy 2015 re-read in full through the PubMed connector (PMC4772768, doi 10.1002/nbm.3384),
  this pass's own call. Found as the record states: Eq. 1 (peak area scaled to gamma-ATP, C = 3 mM); "non-localized
  block-shaped excitation pulse"; "two distinct pools of Pi with an intensity ratio of ~ 1 : 3"; "They correspond to
  a concentration of 0.85 mM (Pi in) and 0.30 (Pi ex)"; Eq. 10 with kd = 0.05 mM, 10.82 and 8.32 ppm; Eq. 11 with
  [ATP]t = 3 mM; Table 1 alpha-ATP -7.56 ± 0.02, beta-ATP -16.15 ± 0.05, Pi ex 0.30 ± 0.09, Pi in 0.85 ± 0.11. No
  volume share of either pool in the text. The fix pass's excerpt file agrees with the text returned.
- Step 6: arithmetic recomputed: delta 8.59 -> Mg2+ 0.413 mM, share 0.892; 8.54 -> 0.518, 0.912; 8.64 -> 0.341,
  0.872 (record: 0.34 to 0.52, 87 to 91%: holds). With both SDs at their extremes (8.52, 8.66): 0.32 to 0.58 mM,
  share 0.86 to 0.92. 2.82 x 0.892 = 2.52; 2.82 x 0.108 = 0.30; 1/0.892 = 1.12; 1/0.108 = 9.3; 20.22/1.66 = 12.2.
- Step 7: residual wording searched in record and table ("2.8-fold", "40 nM", "human available", "bedside",
  "linear", "bound", "n = 9"). Only dated history quotes of the old wording remain. Left over, not blocking: section
  1 still lists Pi "outside cells" under "reached with a number" with no pointer to section 5.
- Step 8: verdict B1 met, B2 met, B3 met, B4 met; the log's four answers hold. Writing the report. No file but the
  report and this log was edited.
- Step 9: report written (saturation_resting_concentrations_2026-12-12.recheck.md). Finished; not stopped.
