# Recheck progress log, method_comparison_half_widths_2026-12-12

Model: Fable 5.2 (claude-fable-5-2), 12 December 2026. Recheck of the fix against seven blocking findings.

- Step 1: started; reading the record, the two checks and the fix log. Next: verify each finding against the record text.
- Step 2: read the record as fixed (579 lines), the fix log, the inventory's headings. Findings 1 and 2 checked:
  the column is renamed and the inventory's numbering paragraph matches the inventory's headings (3.1 to 3.10);
  `docs/references.bib` holds PMIDs 40924145, 30362129, 21071520, 20549836 (keys at lines 18120, 18100, 6800, 3158).
- Step 3: saved sources re-read: `P25_pages/reader/d014c1cb27c946c4.txt` (PMID 39661123: medians 108.6 and 14.5 mg/L,
  bias 43.3%, limits -21% to 108%: confirmed); `P25_pages/pmc_PMC9246790_loryan2022.json` (the "where the variability
  comes from" sentence follows the three-rats sentence; "(42)" confirmed); `consensus_08` result [5] and `consensus_13`
  result [3] (Vazetdinova, Kyrozis and Reichling: confirmed); `P25_fix_pages` excerpt file (SHA-256 matches the log).
  Open point: the record says Metsu's authors explain the temperature effect by calcium chelation; the saved excerpts
  do not hold that sentence. Next: re-read Metsu 2020 full text through the PubMed connector.
- Step 4: PubMed connector, Metsu et al. 2020 full text (PMC7378073, https://doi.org/10.1038/s41598-020-69102-y; tool
  result, not saved as a page): Table 1, the temperature sentence, accuracy/precision definitions and values, patient
  figures confirmed; the calcium-chelation explanation is in Methods, Results and Discussion ("ionised Ca was
  significantly increased at 25 °C"). Finding 5 met.
- Step 5: PubMed connector, Fricker, Verheugen and Miles 1999 abstract (PMID 10358119,
  https://doi.org/10.1111/j.1469-7793.1999.0791s.x): quotations confirmed. Finding 6 met.
- Step 6: arithmetic rechecked (0.294, 0.631, 0.559, 32.9, 0.134, 2.44); residual wording searched ("no sourced
  figure", "says so", "supported in direction", "may hold above", "figure exists"): none left outside the dated
  withdrawal and a labelled quotation of the registration. Findings 3, 4, 7 met.
- Step 7: report written, `method_comparison_half_widths_2026-12-12.recheck.md`. All seven met; four non-blocking
  points (40924145 reading; Vazetdinova dash and Figure 2; section 5 wording; Metsu's "contrary to previous
  observations"). Nothing else edited. Finished.
