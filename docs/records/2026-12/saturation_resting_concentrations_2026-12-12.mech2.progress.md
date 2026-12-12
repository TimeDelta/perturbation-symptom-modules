# Progress log: mechanical check round 2 of saturation_resting_concentrations_2026-12-12.md

Pass on Opus 5.5 (claude-opus-5-5), 12 December 2026, under CLAUDE.md "Models", item (3). Brief: check only that
each cited work exists, each quotation is word for word in its saved source or a second rendering, and each line,
section, page, table or file reference points where it says. Support is not judged. Quotations are compared by a
script that normalises whitespace and prints match or not, never the source text. Writes only
`saturation_resting_concentrations_2026-12-12.mech2.md` and this log.

- Step 0: log started. Read the record as it stands (299 lines, 28,940 bytes, modified 19:03 by the fix pass) and the
  recheck log. Next: round-1 mech report, fix log, the table, then the saved pages directory.
- Step 1: read round 1 (`.mech.md`, N1-N11, no blocking), the fix log (B1-B4 applied, non-blocking findings not
  applied) and the recheck log. Tools of this round in the scratchpad, `satb_mech2_tools/`. Recomputed SHA-256 and
  byte count of all 36 saved copies with sidecars (34 in `SAT-B_pages/`, 2 in `SAT-B_check_pages/`): all equal;
  `connector_excerpts.md` equals its `.sha256`; `SAT-B_fix_pages/ren2015_excerpts.md` equals its `.sha256`.
  Next: the table, then extract quotations.
- Step 2: (a) identifiers. 24 PMIDs, 10 PMCIDs and 17 DOIs extracted from record and table (`ids.py`, `ids.json`),
  plus PMID 26539081 for `raimondo2015ion`. PubMed connector `convert_article_ids` on the 25 PMIDs (answer copied to
  `satb_mech2_tools/converter.json`); Europe PMC core search for the same 25 through `experiments/read_public_page.py`
  (`satb_mech2_pages/ab90b78662bf79ff.txt`, 19:23:54Z, hitCount 25). Every PMCID and DOI the record gives agrees in
  both (DOIs compared without case). New since round 1: Granerud et al. 2025, PMID 40055196 = PMC11889025 = doi
  10.1007/s00701-025-06424-8, Acta Neurochir (Wien) 167:62, both indexes. Still as in round 1: PMID 7698493 is
  Erecinska, Nelson, Yudkoff and Silver 1994, Biochem Soc Trans (N3); five works in section 10 have a PMCID not given
  (N8). Next: build texts and compare quotations.
- Step 3: (b) quotations. 36 quoted strings extracted (30 in the record, 6 in the table; `quotes.json`); Q29
  ("Linear", line 244) is the record's own term, not a quotation. Texts built (`build_texts.py`, `texts/`), compared
  by `check_quotes.py` (whitespace, then typography, then case, then ellipsis segments). Second rendering of Ren 2015
  fetched: BioC PMC4772768 (`satb_mech2_pages/37bbfd96b9d39ee3.txt`, 19:24:39Z). Result: every quotation found in
  its source except as round 1 left them: Q22 (Herman and Jahr, line 145) is not in `connector_excerpts.md` but is in
  Europe PMC's abstract with the ellipsis (round-1 N4, still standing); Q25 (Emir, line 176) matches but for the
  source's capital letter (round-1 N5, still standing). The six history quotations of the record's own earlier wording
  (Q11, Q17, Q21, Q23, Q28, Q30) are each in the pre-fix record at HEAD (436cf068). The new source quotations (Q12-Q14,
  Q16, Q24, Q31-Q34) are exact in their saved copies; Q24/Q31 also in the BioC second rendering.
- Step 4: (c) Granerud Table 3 (`granerud_t3.py`, booleans and counts only): header "Glutamate (umol/L)" is in Tab3;
  Reinstrup N 9, its awake 0.3 row holds 16 ± 16, 1.7 ± 0.9, 2.9 ± 0.9, 166 ± 47; Kanthan row holds 20.22 ± 3.39,
  SEM, temporal, flow 2; Lindvall 1.66 ± 0.70, flow 1, awake; Buchanan 2.33 ± 1.97 (amygdala row) and 2.84 ± 2.43
  (hippocampus row), flow 5. Ren 2015 (`ren_checks.py`): BioC Table 1 holds -7.56 ± 0.02, -16.15 ± 0.05, 0.30 ± 0.09,
  0.85 ± 0.11, 4.37 ± 0.39, 0.28 ± 0.13; text holds 0.05 mM, 10.82, 8.32, n = 12, 43 ± 15, pH 6.99 and 7.38; Fig. 2
  caption has panel (b) and names Mg. Equation numbers are not carried by BioC (no formula passages); "Eq. 10" and
  "Eq. 11" are in the fix pass's `ren2015_excerpts.md` only. Europe PMC fullTextXML for PMC4772768 answered 500 four
  times (19:26:35Z to 19:28:27Z), retried on the same host; to retry once more at the end.
- Step 5: other pointers. Reinstrup abstract (both renderings) prints 16 +/- 16 mmol/L and the glucose, lactate,
  pyruvate, LPR values the record gives; Granerud Table 3's Reinstrup row holds the same. Ballarin (both renderings):
  "40, 110 and 580 nM", in vitro calibration, 40-460 nM present. Granerud: the four-patients sentence and the
  heterogeneity sentence are each in a paragraph naming Reinstrup; Table 3 has 7 glutamate values in 4 study blocks
  and the text's "four of glutamate"; licence infon names CC BY-NC-ND with the 4.0 address; infons PMC11889025, doi as
  the record. History pointers: HEAD table row 26 had "n = 9", row 32's value was "40"; HEAD section 6 has one
  sentence naming ATP and NADH together. Quote of 9.81 still inside its note (3). check.md holds B1-B4 on the four
  topics line 8 names, and the Mg2+ derivation constants. Table: 62 rows, 41 with a value, 21 without, 20 of them
  marked NOT SOURCED (taurine e, tsv line 30, not marked: round-1 N2 stands). Table ids, names and compartments
  unchanged since round 1 (only unit, value, second-source and note cells changed, on 10 rows); Human-GEM still
  v2.1.1 at 6812be2a. Code symbols unchanged (27 names; 4 ions; 8 values). Ronowska Tables 1 and 2 as round 1 (N6, N7
  stand). PMC article page for Ren refused with a human check (19:31:00Z), respected; Europe PMC fullTextXML 500 again
  (19:30:36Z). Terpstra 2016 and Zhu 2015 resolve by the converter as round 1 gave them.
- Step 6: the header's "Each corrected place carries the date" (line 9): of 17 record blocks the fix changed
  (`dated_changes.py`, block diff against HEAD), 12 carry "12 December 2026" and 5 do not (lines 25, 61, 79, 153,
  286). Next: table rows' dates, then write the report.
- Step 7: table rows changed by the fix without the date: tsv lines 2, 4, 23, 24, 25, 27 (5 of 10 changed rows carry
  "12 December 2026": lines 5, 10, 26, 32 and ... recount: lines 5, 10, 26, 32 carry it; 2, 4, 23, 24, 25, 27 do not,
  so 4 of 10 dated). The record's Eq. 10 and Eq. 11 transcriptions (lines 126-130) compared with the excerpt file by
  `eq_cmp.py` (record side printed only): every letter and digit matches; the excerpt adds bracketing symbols and an
  equation label, and the record adds an explicit multiplication sign. Next: write the report.
- Step 8: report written, `saturation_resting_concentrations_2026-12-12.mech2.md`. Blocking: none. Non-blocking: 15
  (M1-M11 = round-1 N1-N11, all still standing; M12 undated corrections, 5 record blocks and 6 table rows; M13 three
  saved-copy folders, header names one; M14 Eq. 10 and 11 numbering on one saved rendering; M15 section 1 against
  section 5 on Pi outside cells, as the recheck noted). Nothing else edited; nothing committed. Finished.
