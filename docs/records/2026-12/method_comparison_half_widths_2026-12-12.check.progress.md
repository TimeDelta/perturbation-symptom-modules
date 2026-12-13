# Progress log: independent check of substance, `method_comparison_half_widths_2026-12-12.md` (pass P25), 12 December 2026

Check on Fable 5.2 (`claude-fable-5-2`, named in the system prompt; checked first). Report:
`method_comparison_half_widths_2026-12-12.check.md`. Edits nothing but the report and this log.

1. Read the record (470 lines), the pass's progress log and the mechanical check's log in full; listed the pass folder
   (`.../scratchpad/fable_queue_1212/P25_pages/`: 13 Consensus results, the Loryan 2022 full text, four reader pages).
   Recomputed the record's conversions: CV 30% -> 0.294, CV 70% -> 0.632 (sqrt(ln(1+CV^2))); 4.5-fold/1.96 -> 0.767;
   2.2-fold -> 0.402; 2-fold -> 0.354; 8 of 9 within 3-fold -> ln3/1.593 = 0.69. All agree with the record.
   Next: row 9.154 and item 36 in the worktree, then the saved sources behind each conclusion.
2. Read row 9.154 (`docs/open_decisions.md` line 264) in full: the record's quotations of conditions (1) and (3) and of
   "counted among the run's learned parameters" are in the row. The row fits the offset to systematic error ("a bias
   shared by everything one method or one laboratory measured") and says random error "one shared parameter cannot
   represent". Note for the report: the record's Option B lends the WITHIN-company CV (0.29) as the half-width "if
   [R 9] groups by laboratory"; a within-laboratory CV is replicate scatter, the random kind; the per-laboratory shared
   bias is the between-laboratory component. Also criterion (b) of section 1 is the pass's reading, not the row's words.
3. Read item 36's 27 October addition (prereg lines 2727-2760) and the bib notes of kazmi2026iqconsortium,
   the Ryu 2019 entry, friden2011phpartition, liu2009unbound, hammarlundudenaes2008rateextent. Kazmi's CVs are as the
   record quotes ("CV < 30%" is an upper statement; "average CV about 70%"). The bib note also holds, unused by the
   record: "binding measurements for highly bound compounds do not necessarily show greater variability" (p. 10), and
   by method against consensus "100% within 3-fold; 90% within 2.1-fold". Bib also holds di2017proteinbinding and
   riccardi2015challenging, which section 3.1's "what the repository already holds" does not list.
4. Saved Europe PMC abstracts (`reader/d014c1cb27c946c4.txt`, `reader/d217411f3eeeb962.txt`) re-read for Enlo-Scott
   2026, Dimitrijevic 2023, PMID 39661123, 40924145, 41803066, 32703975, Ryu 2018, Abduljalil 2014, Friden 2011,
   Friden 2007, Liu 2009: each sentence the record quotes is there and means what it is cited for. Found: PMID
   39661123's own abstract gives median total 108.6 and median unbound 14.5 mg/L by dialysis, so that compound is
   about 13% unbound, far above 1%; PMID 32703975 is open access (PMC7378073) and compares dialysis at 25 and 37 C,
   the row's own example, and only its abstract was read.
5. Loryan 2013 Table 6 (saved XML `reader/85e649577f1fa824.txt`): recomputed SD/mean, rat 3.1 to 27.9%, mouse 5.9 to
   22.2%; agrees. The 3.1% is the starred rat value, which the table footnote gives as "Data from Friden et al., 2011".
   Loryan 2022 (saved full text): "where the variability comes from" follows the sentence on "inter-individual
   variability in K_p,uu,brain_ determined across three rats"; it is about variability inside one assessment, not a
   statement that no between-laboratory figure exists. Next: uniform-method rule's wording; read PMC7378073; a few
   searches for sources the pass did not try.
6. Read item 37e's uniform-method rule (prereg lines 3112-3127) beside CLAUDE.md's line: the rule is worded for a
   quantity compared "between populations" ("a false difference between two nodes"); the record applies it across
   compounds without saying that is an extension. Its preparation clause (HEK over oocytes) is the nearer analogue of
   homogenate against slice. Bib entries di2017proteinbinding and riccardi2015challenging read: the second holds "no
   systematic bias in low or high f[u] precision" over 2000 compounds, which bears on lending a figure across the range.
7. PubMed connector, full text of PMC7378073 (PMID 32703975, DOI 10.1038/s41598-020-69102-y), which the record read in
   abstract only though it is open access: Table 1 gives equilibrium dialysis at 25 C 1.56% unbound against 0.64% at
   37 C (n = 5 each), 2.4-fold HIGHER at ambient temperature; ultrafiltration 0.88% at 25 C against 0.61% at 37 C;
   ultrafiltration against dialysis "Accuracy and precision ... 121.5% and 27.2%". So the direction of the
   temperature effect is opposite to PMID 40924145's (higher at 37 C). Excerpts saved in
   `.../scratchpad/fable_queue_1212/P25_check_pages/pubmed_connector_reads_2026-12-12.txt`
   (SHA-256 in the report).
8. PubMed searches for sources the pass did not try. Found PMID 10358119 (Fricker, Verheugen and Miles 1999, J Physiol,
   PMC2269376): cell-attached against whole-cell resting potential in the same neurons, "13 +/- 6 mV more
   hyperpolarized ... (n = 8)" - a method comparison with a mean and SD, for a quantity the record marks "None found".
   Found PMID 18345638 (Kochansky et al. 2008: 55 compounds, dialysis under air against 10% CO2, ratio >= 2.0 for 40%)
   and PMID 21098647 (Curran et al. 2011): pH control inside equilibrium dialysis, a systematic error of the row's
   own method. Abstracts read, saved in the same file.
9. The pass's own saved searches: `consensus_08_ljp_rmp.txt` holds Vazetdinova et al. 2022 (DOI
   10.3389/fnmol.2022.979479; concomitant cell-attached and whole-cell recordings, resting potential "attenuated ...
   by ~10-20% relative to WC values"), marked "full text available"; `consensus_13_chloride_methods.txt` holds Kyrozis
   and Reichling 1995 (gramicidin perforated patch against whole cell). The record's 3.9 says these searches returned
   nothing "comparing methods with a spread"; neither hit is mentioned. Next: write the report.
10. Report written: five blocking findings (B1 Option B's within-company figure; B2 the above-1-percent statement and
   section 4's split; B3 the unread open-access dialysis-at-25-C result; B4 "None found" for the resting potential;
   B5 Loryan 2022 cited for what it does not say) and eleven non-blocking. DONE (12 December 2026). Nothing committed;
   only the report, this log and the excerpt file in the scratchpad were written.
