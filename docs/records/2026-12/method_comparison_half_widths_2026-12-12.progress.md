# Progress log: pass P25, method-comparison half-widths for decision 9.154 (12 December 2026)

Pass on Fable 5.2 (`claude-fable-5-2`, named in the system prompt; checked first). Record:
`method_comparison_half_widths_2026-12-12.md`. Pass folder for saved pages:
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/P25_pages/`.

1. Read row 9.154 of `docs/open_decisions.md` (line 264) in full. Conditions: (1) half-width only where the source
   states a spread or a sourced method-comparison study supplies one, a borrowed half-width "bounds the method's error
   and not the drug's"; (2) one offset per shared error source, grouping `[R 9]` unruled; (3) soft bound scaled by
   reliability; log scale for the unbound fraction. Next: item 37g, the inventory.
2. Read item 37g of `docs/preregistration.md` (line 3172): bound = published range, depletion null or measured
   occupancy; no bound of any kind stays fixed; bounded transform.
3. Read the Opus inventory (`..._inventory.md`) in full: section 6 lists the quantities with no stated spread:
   Kp,uu,brain; Kp,brain (mouse); affinities (excluded by 37g); therapeutic plasma concentration; half-life; clearance;
   fraction excreted; blood-to-plasma ratio; resting ion concentrations; leak conductances; resting potential; calcium
   conductance; resting pH; expression; evidence-model rates; plus human plasma fu (3 of 123 label rows stated, none of
   Lombardo's) and the permeability ratios (HCN alone).
4. Read `docs/references.bib` for what is already held on plasma fu: `kazmi2026iqconsortium` (within-lab CV < 30%,
   between-lab about 70%, 20 compounds fu < 1%, equilibrium dialysis), `fagerholm2021labvariability` (2.0-fold median
   max/min, 117 compounds, conflict recorded), the Pfizer two-method paper (PMID 31419399, within 2-fold),
   `wang2014ppbvariability`. Next: grep the bib for the other quantities, then literature search per quantity.
5. Read amendment item 36 and its 27 October addition in `docs/preregistration.md` (lines 2691-2790): the registered
   noise floor for plasma fu (Kazmi 2026; Wang 2014; Ryu 2019, PMID 31419399; Lynn 2025; Fagerholm 2021 with conflict).
   Read bib notes of kramer2012experimental (pKi mean error 0.44, SD 0.54, median 0.34), kalliokoski2013comparability
   (between-lab sigma Table 3; within-lab 0.17-0.22), landrum2024combining, kramer2020crosssite, liu2009unbound
   (homogenate and CSF within 3-fold of microdialysis for 8 of 9), friden2010residualblood, hammarlundudenaes2008.
6. Consensus search 1 (saved `consensus_01_ppb_methods.txt`): plasma binding method comparisons. Candidates:
   Dimitrijevic 2023 (DOI 10.1016/j.bbrc.2023.02.021; RED/UF/UC, 12 substances, abstract qualitative), Enlo-Scott 2026
   (DOI 10.1016/j.xphs.2026.104367; ED/UF/UC, 26 molecules, R2 = 0.95, ED vs literature R2 = 0.97), Barre 1985
   (DOI 10.1093/clinchem/31.1.60; one carboxylic-acid anticonvulsant; ED and UF "agreed reasonably well", UC differed),
   Kurz 1977 (bovine plasma; qualitative). No abstract gives a fold or CV for ED against UF.
7. Consensus search 2 (saved `consensus_02_kpuu_methods.txt`): Kp,uu / microdialysis against homogenate/slice.
   Liu 2009 (PMID 19116265; 9 compounds, rat: homogenate Cub within 3-fold of microdialysis for 8 of 9, one 4-fold);
   Friden 2007 (DOI 10.1124/dmd.107.015222; 15 compounds: slice Vu,brain within 3-fold of microdialysis for all but one;
   homogenate "successful in 10 of 15").
8. Consensus search 3 (saved `consensus_03_fubrain_methods.txt`): Friden 2011 (DOI 10.1124/dmd.110.035998; 56 compounds:
   homogenate fu,brain predicts slice Vu,brain within 4.5-fold for 95%, 2.2-fold with the pH-partition model);
   Longhi 2011 (TRANSIL vs ED, 65 compounds, r2 > 0.93). No inter-laboratory study of fu,brain found in this search.
   Next: the repository's own 2.96-fold figure; PK parameters; blood-to-plasma; membrane; pH; expression.
9. Consensus searches 4-6 (saved `consensus_04_pk_interstudy.txt`, `_05_bp_ratio.txt`, `_06_kpuu_variability.txt`).
   Clearance/Vss: Abduljalil et al. 2014 (DOI 10.1124/dmd.114.058099): CL and Vss "from over 200 clinical studies" on
   17 compounds after iv dosing, "significant interstudy variability"; the abstract gives no number. Blood-to-plasma:
   no inter-laboratory or method-comparison study with a spread; Novak 2021 (DOI 10.1002/bdd.2265; 4 C against 37 C
   "comparable ... for most compounds", qualitative), Uchimura 2010 (DOI 10.1002/bdd.711; human Rb of 96 compounds
   0.52 to 2.00, mean 0.89; a prediction paper, not a measurement comparison), Zhang 2023 (R2 0.84 against literature,
   11 compounds). Kp,uu across studies: nothing peer reviewed measuring between-study spread found; the only hit on that
   exact question is the excluded Fagerholm 2022 preprint (decision 9.100), not used.
10. Reader: `https://doi.org/10.1124/dmd.114.058099` -> linkinghub.elsevier.com (200, a script redirect page to
   ScienceDirect, saved `reader/408a33ddf9b9b867.html`); ScienceDirect answered 403 to the reader on 27 October 2026
   (bib note of the Ryu 2019 entry), respected as a refusal. PubMed ID converter: no PMCID for Abduljalil 2014,
   Dimitrijevic 2023, Friden 2011, Friden 2007, Enlo-Scott 2026, Novak 2021, Lombardo 2018. So these are ABSTRACT ONLY.
   PMCIDs exist for Loryan 2013 (PMC3602653), Loryan 2022 (PMC9246790), Bowman and Benet 2019 (PMC7191673),
   Metsu 2020 (PMC7378073), Gulave 2025 (PMC11880073).
11. Consensus searches 7-10 (saved `_07_uf_vs_ed_bias.txt`, `_08_ljp_rmp.txt`, `_09_ppb_temperature.txt`,
   `_10_red_validation.txt`). Plasma fu, UF against ED, single-compound clinical studies with numbers: Gijsen 2024
   (DOI 10.1097/ftd.0000000000001294; one cephalosporin, 32 samples: UF over ED mean relative bias 43.3%, limits of
   agreement -21% to 108%); Temme 2025 (DOI 10.1007/s00228-025-03918-3; UF at 37 C against 20 C raises fu by 14.8-26.3%
   and 5.7-16.0% for two anticonvulsants); Metsu 2020 (one integrase inhibitor; temperature significant for ED and UF);
   Van herteryck 2026 (two laboratories, harmonised UF: >90% of samples within +/-25%). Temperature, many compounds:
   Ryu 2018 (DOI 10.1002/bdd.2160; 4 C against 37 C "equivalent, on average"; no spread in the abstract).
   Waters 2008 (DOI 10.1002/jps.21317; RED against standard ED, 18 compounds; qualitative abstract).
   LJP: Neher 1992 (DOI 10.1016/0076-6879(92)07008-c) and Barry and Lynch 1991 are method chapters, not comparisons.
   Next: full texts of the open-access brain papers; then pH, ions, expression.
12. PubMed connector full text PMC9246790 (Loryan et al. 2022, saved `pmc_PMC9246790_loryan2022.json`): a 14-company
   survey; no between-laboratory figure for Kp,uu,brain; "a better understanding of where the variability comes from in
   the assessment of K_p,uu,brain_ is a key question needing further attention"; "Only 4 out of 14 responders performed
   validation of K_p,uu,brain_ via cerebral microdialysis". So the survey itself says the variability is unquantified.
13. PubMed connector full text PMC3602653 (Loryan et al. 2013), then the same article through Europe PMC's REST service
   with the reader (saved `reader/85e649577f1fa824.txt`, SHA-256 85e64957...): Table 6, Vu,brain by the slice method for
   nine compounds in rat and mouse, "means (standard deviations)"; within-laboratory SD/mean from 3% to 28% (computed
   in the record). A within-laboratory repeatability, one laboratory.
14. Consensus searches 11-13 (saved `_11_ph_methods.txt`, `_12_rnaseq_consistency.txt`, `_13_chloride_methods.txt`).
   pH: no method-comparison study with a spread; one single-probe map in one cell line gives per-organelle spreads
   (PMID 40956361; a population spread, not a method error). Expression: Yu 2015 (PMID 26117540; RNA-seq against CAGE,
   22 tissues, R > 0.8), Danielsson 2015 (PMID 25829468; qualitative), SEQC 2014 (PMID 25150838; relative expression
   reproducible across sites, absolute not accurate), Wang 2024 (DOI 10.1038/s41467-024-50420-y; 45 laboratories).
   Chloride and other resting ion concentrations: no method-comparison study with a spread found.
15. PubMed connector metadata for PMID 38394344 (Landrum and Riniker 2024): minimal curation "almost 65% of the points
   differ by more than 0.3 log units, 27% differ by more than one log unit"; maximal curation 48% and 13%.
16. Europe PMC REST search through the reader for 19 PMIDs (saved `reader/d014c1cb27c946c4.txt`, SHA-256 d014c1cb...):
   abstracts and open-access flags of every work used; isOpenAccess N for all the binding and brain papers except
   Kalliokoski 2013; Y for Yu 2015, Danielsson 2015, SEQC 2014.
17. Computed the log-scale equivalents (lognormal assumption, stated in the record as inference): CV 30% -> sigma_ln
   0.294; CV 70% -> sigma_ln 0.631; 4.5-fold for 95% -> sigma_ln 0.767; 2.2-fold for 95% -> 0.402.
   Next: write the record.
18. Record written, sections 1 to 9. Quotation check run by script against the saved pages, the bib, the registration
   and the row: every quoted sentence found except the Landrum abstract (read inline from the PubMed connector), which
   was then saved through Europe PMC (`reader/d217411f3eeeb962.txt`, SHA-256 d217411f...) and matched; four of the
   session's own phrases that stood in quotation marks were taken out of them. Checked `docs/references.bib` for
   Friden 2007 (DOI 10.1124/dmd.107.015222): not held.
19. DONE (12 December 2026). Nothing committed; no file outside the record, this log and the pass folder was written.
   Owed next, by others: Opus quotation recheck, bib entries and licences for the works in section 7; the kinds of the
   71 stated plus-minus values (a Fable step, inventory fact (b)); the closed full texts of option C if the owner
   supplies them; `[R 9]`.
