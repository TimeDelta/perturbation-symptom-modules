# Progress log: mechanical check, round 1, of saturation_resting_concentrations_2026-12-12.md (pass SAT-B), 12 December 2026

Model: Opus 5.5 (claude-opus-5-5). CLAUDE.md "Models", item (3): existence of cited works, quotations in their saved
sources, line/section/page/table/file references. Substance not judged. Report:
`saturation_resting_concentrations_2026-12-12.mech.md` beside this file. Nothing else is edited. Source text is not
printed to the transcript; quotations are reported by place and pass/fail. Tools in the scratchpad:
`satb_mech_tools/`; pages fetched by this check: `satb_mech_pages/`.

- Step 1 (done). Read the record (246 lines, 22,193 bytes), the table beside it (`.tsv`) and the pass's progress log
  (13 steps) in full. Listed `SAT-B_pages/` (82 entries: saved copies, `.json` sidecars, `.passages.txt` plain copies,
  `connector_excerpts.md` with its `.sha256`). Next: sidecar SHA-256 check; inventory of quotations, identifiers and
  file/section/table references.
- Step 2 (done). Sidecars: SHA-256 and byte count of all 34 saved copies in `SAT-B_pages/` recomputed, every one
  equal to its sidecar; `connector_excerpts.md` equal to its `.sha256`. Each of the 16 file names the record cites maps
  by its sidecar address to the PMID or PMCID the record gives it. One saved copy (`9b37f7b019e81810.txt`, PMID
  3725192) is named neither in the record nor in the pass's log. Quotations extracted (`satb_mech_tools/quotes.json`,
  18 in the record, 1 in the table plus "assessed" by hand; the regex's "s" on tsv line 45 is a false hit).
- Step 3 (done, 18:28Z). Europe PMC core search for the 25 PMIDs the record, table and log name, one request through
  `experiments/read_public_page.py`, saved `satb_mech_pages/39bbb95fc08b6f86.txt` (hitCount 25). PubMed connector
  `convert_article_ids` for the same 25: every PMID resolves; every PMCID and DOI given matches both indexes; volumes,
  first pages and years match. Differences: PMID 7698493 has four authors (Erecińska, Nelson, Yudkoff, Silver), not
  "Erecińska and Silver"; five works carry a PMCID the record does not name (van de Bank PMC4339538, Hutchinson
  PMC4550654, Ding PMC5441687, Ronowska PMC6052899, Koschinski PMC5658382; Düsterwald PMC6200395 in the table).
- Step 4 (done). Human-GEM v2.1.1 checkout: `git describe` v2.1.1, HEAD 6812be2a, `model/Human-GEM.yml` SHA-256
  daee00ca...c5a904 as the log says; compartments c, e, g, i, l, m, n, r, x. All 52 ids of the table's first column
  exist in v2.1.1 with the name and compartment the row gives (`satb_mech_tools/check_ids.py`). Table: 62 data rows,
  12 columns each; 41 with a value, 21 without; 20 of the 21 carry "NOT SOURCED", the 21st (taurine e, tsv line 30)
  does not. `scripts/fetch_raw_sources.sh` pins `v2.0.1` (line 127). Code: `NEVER_CURRENCY_NAMES` 27 names, 16
  molecules; `IONS_WITH_A_CONDUCTANCE_TERM` as quoted (membrane_potential.py:79); `RESTING_CONCENTRATION_MILLIMOLAR`
  eight values as stated (:50-59); reactome_import.py:11 holds the quoted parenthesis; `NEURON_` pools at :28, :390.
  Next: quotation comparison by script.
- Step 5 (done). Quotations compared by `satb_mech_tools/check_quotes.py` (whitespace normalised; then typographic
  normalisation; then case; then ellipsis segments in order), texts built by `build_texts.py` into
  `satb_mech_tools/texts/`. 20 quotations (18 in the record, Q1-Q18; 2 in the table, Q19 and "assessed", here Q21; Q8 checked against Human-GEM by `check_ids.py`): 18 exact in the source
  named (decision rows 9.167 and 9.81 of the worktree's `docs/open_decisions.md`, the two code files, the saved
  BioC/XML/HTML copies, `connector_excerpts.md`), and where an abstract was quoted, also exact in Europe PMC's MEDLINE
  abstract of this check. Q16 (line 139, Emir) matches only with the source's initial capital. Q15 (line 120, Herman
  and Jahr) is not in the saved connector excerpt; it is in Europe PMC's abstract with its ellipsis standing for 7
  words inside one sentence. Q14 lies inside note (3) of 9.81's 6 November note (between its "(3)" and "(4)"); Q1 and
  Q2 lie in row 9.167, whose title dates the plan to the owner, 9 December 2026. "4-aminobutyrate" is MAM00970's name.
- Step 6 (done). Table and figure pointers, by counts and booleans only: Ronowska Table 1 holds 58 in the aspartate
  N-acetyltransferase row and 4.8 in the citrate synthase row; Table 2 holds every regional and cell-line value the
  record and table give (cerebrum 7.0, thalamus 11.8, hippocampus 9.2, striatum 9.0, cerebellum 7.8; mitochondria 7.5
  and 17.6; cytoplasm 6.3 and 13.5; N9 15.9; C6 4.5; SN56 10.9 and 7.2). Table 2 holds no "about 10" mitochondrial
  value (that is the text summary, Q12); its mitochondrial rows run 7.5 to 28.5, not 7.5 to 17.6. van de Bank Table 3:
  14/14 grey means, 14/14 white means, 11/11 SDs each equal the record's values. Tkáč Fig. 4 caption: occipital
  profile with SD error bars. Zhu 2021 Figure 4 caption names Mg; licence element CC BY 4.0. Ren excerpt names Fig. 2,
  2b and Mg. Ding: Fig. 3 caption names [Ca, Fig. 4 [Mg, text names "table S1" twice; copy is author manuscript
  NIHMS857315. Licence infons: Guo CC BY, Ronowska CC BY, Koschinski CC BY 4.0. Emir and Terpstra tables name no
  metabolite. Reinstrup's glutamate printed with mmol/L in both renderings. Record section 10 lists 9 abstract-only
  works, not 8. Internal section references (1, 6, 7, 8, 4.3 point 3) all point where they say. 9.112 holds the
  per-class chloride question. raimondo2015ion and dusterwald2018chloride exist in `docs/references.bib`; PMID
  26539081 resolves (PubMed converter). Pass log `SAT-B_ft1.log` holds eight transient HTTP 500 answers (17:58:53Z,
  18:02:12Z) without the address; no saved trace of the GitHub 403.
  Next: write the report.
- Step 7 (done). Confirmed by keyword booleans that van de Bank Table 3's grey row is labelled posterior cingulate and
  its white row corona radiata, and that Ding's Fig. 3 and Fig. 4 captions name [Ca2+]e and [Mg2+]e. Wrote the report
  `saturation_resting_concentrations_2026-12-12.mech.md`: blocking none; non-blocking N1-N11. CHECK ENDS HERE.
