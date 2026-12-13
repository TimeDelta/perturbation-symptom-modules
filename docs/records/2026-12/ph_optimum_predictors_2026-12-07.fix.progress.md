# Progress log: applying the check of 8 December 2026 to `ph_optimum_predictors_2026-12-07.md`

Pass S5-C fix, 8 December 2026. Model stated by the system prompt: Fable 5.2 (`claude-fable-5-2`). Research may proceed.

- Step 1. Read the check report `ph_optimum_predictors_2026-12-07.check.md` whole (nine corrections C-1 to C-9).
  Copied the record, its `.bib`, its `.progress.md` and the check report as they stood to
  `fable_queue_1208/S5-C_round2_prefix/` in the session's scratch directory before any edit. No earlier
  `.fix.progress.md` existed, so this is a first run, not a restart. Next: read the record whole.
- Step 2. Read the record whole (650 lines). Next: the decision log on `origin/main`.
- Step 3. `git fetch origin`; `origin/main` is `5a6cd996`. Saved `docs/open_decisions.md` at that commit to
  `fable_queue_1208/S5-C_fix_work/open_decisions_main.md`, rows 9.135 and 9.165 to `row9135.txt` and `row9165.txt`
  there. Row 9.135: holds the 7 December rulings (other species first, then a learned per-protein pair; "curate per
  protein"; "starting value: mean pH across compartments in which it appears"; "sourced localization is fine", "3 yes";
  "4 wait for the curation pass", the S3a start 1.5 and bounds 0.7 to 2.8 "was not taken"). The word "predictor" does
  not occur in the row; a search of the whole log for EpHod, OphPred, pHoptNN, "predicted optimum" finds nothing. Row
  9.165 is the removal of the single held-out draw and does not touch this record's questions. So C-1 is right: none of
  the record's six questions is ruled; what changed bears on question 1 (the ruled starting value and its
  compartments), on question 3 and section 4.1 (the width's bounds are no longer the ruled S3a ones) and on question 5
  (curation is per protein). `compartment_ph.py` on `origin/main` still holds the weight's form. Next: C-2 and C-3, the
  check's clones and saved pages.
- Step 4 (C-3). Read the check's saved copy `fable_queue_1208/S5_work/pages_C/bd8cdae697b748b7.txt` (Europe PMC
  full-text XML of PMC13619333, requested 2026-12-08T05:21:26Z, SHA-256 bd8cdae6...6aee, which I recomputed and it
  matches the `.json` beside it). It holds: `article-type="letter"`, subject "Letter to Editor"; "To the Editor,"; "the
  28 entries with extreme pHopt values (≥ 11.5 or ≤ 2.5) from the EpHod pHopt dataset were cross-checked for
  experimental evidence from published literature. The pHopt annotations of six entries were found notably
  inconsistent with experimentally determined results (Table 1), spanning the training, validation and test subsets.";
  "the vast majority of entries in the full dataset remain unverified"; Table 1 with two rows marked "Testing"
  (A0A2Z5VGN0 and Q97VS7), so "two are in the test subset" is now confirmed on a saved file; the CC BY sentence as the
  check quotes it. C-3 is right. Note: the record's quotation ends "experimentally determined results" where the
  source goes on "(Table 1), spanning ..."; that is a quotation stopped mid-sentence, not a misquotation.
- Step 5 (C-2). Check's clones under `fable_queue_1208/S5_work/clones/`. `Seq2Topt`: HEAD
  47536787aebbe52dc3361612d83cc0bde3aaa9d9 (committed 2025-03-13), remote `https://github.com/SizheQiu/Seq2Topt`,
  `LICENSE` opens "GNU GENERAL PUBLIC LICENSE / Version 3, 29 June 2007". `Venus-DREAM`: HEAD
  6ca05cf38d6e7a3da24323aaa50518b20b845e34 (2025-03-10), remote `https://github.com/zhangliang-sys/Venus-DREAM`,
  README lines 114-116 "## License / This project is licensed under the MIT License - see the LICENSE file for
  details."; no LICENSE file at the top level; the only licence file in the tree is `baseline/EpHod/LICENSE`, the
  bundled EpHod baseline's own. Zenodo page `pages_C/1cf9aeb231b79ff6.html` (https://zenodo.org/records/18405148,
  requested 2026-12-08T05:24:34Z, SHA-256 1cf9aeb2...c290, matches): under "Rights": "Creative Commons Attribution 4.0
  International", "Apache License 2.0", "MIT License"; its schema.org block gives `"license":
  "https://creativecommons.org/licenses/by/4.0/legalcode"`. FOUND BEYOND THE CHECK: the page's description has a
  "Licensing" passage the check did not report: "This dataset integrates data from multiple sources. Please adhere to
  the respective licenses: UniProt Data: [CC BY 4.0](https://www.uniprot.org/help/license) PDB Structures: [CC0 1.0
  Universal](https://rcsb.org) AlphaFold2 Models: [CC BY 4.0](https://alphafold.ebi.ac.uk/) AlphaFold3 Models: [CC
  BY-NC-SA 4.0](https://github.com/google-deepmind/alphafold3) (Non-Commercial, ShareAlike)". So the page does say
  something about which licence covers which part, by source, and one part is non-commercial. C-2 is right as far as
  it goes; its clause "without saying on that page which file each covers" is disputed in part (line added to the
  report).
- Step 6 (C-6, C-7). Own script `fable_queue_1208/S5-C_fix_work/recompute.py` on the CatOpt clone
  (`ph_optimum_1207/pages/C_repos/CatOpt`, HEAD b1484efa944369e23f8f62f9e0e7b67d397efff3), output
  `recompute_output.txt` beside it. 1,971 test and 7,884 training rows. `pred_catopt.csv` and `pred_seq2pHopt.csv`
  match `test_pH.csv` by sequence on all 1,971 rows in order; `ephod_pred.csv` carries the UniProt accession (not a
  sequence) and matches `test_pH.csv` by accession on all 1,971 rows in order (the check said the EpHod file "carries
  no sequence", which is true, but it does carry the accession, so its row order is confirmed too);
  `sequences_scored_new_xgboost.csv` (OphPred) carries a row index only. Measured < 6 (n = 218): EpHod 1.340, OphPred
  1.332, Seq2pHopt 1.407, CatOpt 1.320; > 8 (n = 285): 1.180, 1.393, 1.375, 1.189. Training mean 7.2148; constant
  RMSE 1.1550 (1.1552 for 7.21). By predicted value, per cell: below 5 0.91-1.31, 5 to 6 0.89-1.06, 7 to 8 0.75-0.80,
  8 to 9 0.88-0.96, 9 and above 0.92-1.39 on n = 36, 9, 12 and (OphPred) 1; every cell of the record's table of
  section 3.4 reproduces. So C-6 and C-7 are right. Also computed, not in the record's table: predictions of 6 to 7
  (n = 330, 315, 378, 265) have RMSE 0.98, 1.08, 1.05, 1.03.
- Step 7 (C-8). Keys of the four sibling bibliography drafts compared with this one's 27: seven shared with
  `ph_optimum_compartment_tracking_2026-12-07.bib` (as the record says); six with
  `ph_optimum_isozymes_and_brenda_2026-12-07.bib` (butor1995colocalization, chan2009evidence, gado2025machine,
  sinharoy2026predicting, talley2010ph, zaretckii2024approaching), five of them among the seven; none with the
  identifiability or the curation drafts; none in `docs/references.bib` at `origin/main`. The two
  `sinharoy2026predicting` entries differ in form (journal capitalisation, braces, pmcid, note). C-8 is right.
  Next: C-5, requesting the publisher's page and the Europe PMC preprint text again.
- Step 8 (C-5). Requested with `experiments/read_public_page.py` on 8 December 2026 (07:05-07:06 UTC), output
  directory `fable_queue_1208/S5-C_fix_pages/`: (a) `https://www.nature.com/articles/s42256-025-01026-6`: "the site's
  robots file disallows this address for automated readers", a refusal, respected; (b)
  `https://www.ebi.ac.uk/europepmc/webservices/rest/PPR679815/fullTextXML`: HTTP 500 twice (07:05:16 and 07:06:24),
  transient by the rule; (c) Europe PMC search for DOI 10.1038/s42256-025-01026-6: `hitCount` 0 (saved
  `34724d9badf4a8f1.txt`), so Europe PMC holds no record of the version of record; the check's saved search for the
  preprint's DOI (`61cc5fbbf1b16853.txt`) shows PPR679815 with `"inEPMC":"N"`, `"hasPDF":"N"`, `"isOpenAccess":"N"`,
  which means Europe PMC does not hold the preprint's full text, and the preprint is not the typeset article in any
  case. So C-5 stands: the typeset wording is unconfirmed, and the owner's address is the DOI. (b) is retried once
  more at the end of this pass.
- Step 9. Checked that the two repositories cloned by the check are the ones the papers name: the saved Europe PMC
  texts of the pass (`ph_optimum_1207/pages/C/`) hold `github.com/SizheQiu/Seq2Topt` (10 times) and
  `zhangliang-sys` (Venus-DREAM's text). Venus-DREAM's tree has 42 tracked files; one matches "licen":
  `baseline/EpHod/LICENSE`.
- Step 10. Made `ph_optimum_predictors_2026-12-07_pages/` beside the record with the pages the corrections rest on:
  the letter's Europe PMC text and the Zenodo page (each with its `.json`), Seq2Topt's LICENSE, Venus-DREAM's README
  and file list, the Europe PMC search of step 8, and this pass's script and its output. C-9's quotation "to be moved
  with this record" is not in the record (searched); the record says only that the pages "are in the session's
  scratch directory and not in the repository". The clause C-9 proposes is added all the same. Next: apply the edits
  by uniquely-anchored replacement (`fable_queue_1208/S5-C_fix_work/apply.py`).
- Step 11. Applied 34 uniquely-anchored replacements to the record with `fable_queue_1208/S5-C_fix_work/apply.py`
  (each anchor checked to occur exactly once before anything was written): Status paragraph (note of 8 December,
  clones not kept, three unsaved texts instead of four, inequality signs, eight shared keys), section 0.1 (dated note
  quoting row 9.135 at `5a6cd996`), 0.2 (1.155), 1.1 (four licence cells), 2 (the letter's saved text; two test rows),
  3.1 (C-6), 3.3 (1.155; C-4 rewording), 4.1 (dated note on the width's bounds), 5 (points 1, 4, 5), 6 (question 1 and
  2 wording; dated marks after the six questions), 7 (licences, letter, publisher's page, four not-confirmed lines),
  8 (keys, the letter's row, the two further repositories). STILL TO DO: wrap lines over 120 characters introduced by
  the edits; write section 9 "Corrections after the check (8 December 2026)"; add the dispute lines under the report;
  retry Europe PMC PPR679815 once more.
- Step 12. Wrapped the eleven lines over 120 characters that the edits had made (words unchanged, asserted by
  comparing the text with whitespace collapsed before and after). Requested Europe PMC PPR679815 full text a third
  time (07:10:13 UTC): timed out (transient). Wrote section 9 of the record, "Corrections after the check (8 December
  2026)": a table of C-1 to C-9 (finding, what was re-read, what changed and where), the 6-to-7 row measured in step
  6 (stated there, not added to the table of section 3.4), and what is still open. Corrected its wording on PPR679815
  (500 to the check and twice to this pass, then a timeout).
- Step 13. Added a section at the end of the check report, "Lines added by the pass that applied this check (8
  December 2026)": the C-2 clause disputed in part (the Zenodo description's "Licensing" passage, with CC BY-NC-SA 4.0
  for the AlphaFold3 models), the C-9 quotation that is not in the record, the EpHod file's accession column (C-6),
  and the further answers for PPR679815 (C-5). The report's own text is unchanged. Next: read the diff once against
  the prefix copy and close.
- Step 14. Read the diff against the prefix copy: every removed line is one of the 34 anchored replacements; the
  bibliography draft and the earlier progress log are byte-identical to the prefix copies. DONE. Files written by
  this pass: the record (edited in place, section 9 added), the lines under the check report, this log, and the
  folder `ph_optimum_predictors_2026-12-07_pages/`. Nothing committed; nothing else in the repository touched.
  Unanswered permission requests: none (no fetch-tool request was made). Text addressed to an AI assistant on a page
  read: none met. Still open: the owner's two questions from the check (the "six in 28" count; a predictor's place),
  whether a README statement without a licence file counts as a verified licence (Venus-DREAM), OpHReda's licence,
  the typeset wording of `gado2025machine`, Europe PMC PPR679815 (500, 500, timeout; transient, to be requested
  again), and the 6-to-7 row of step 6, which a second pass has not reproduced.

## Round 2 fix, after the recheck's round 1 (8 December 2026)

Model stated by this pass's system prompt: Fable 5.2 (`claude-fable-5-2`). Acting on
`ph_optimum_predictors_2026-12-07.recheck.md` (B1 to B3, minor 1 to 6).

- Step R2-1. Before any edit, copied the record and its companions as they stand (record, `.bib`, `.check.md`,
  `.recheck.md`, the three logs, the pages folder) to `fable_queue_1208/S5-C_round2_prefix/`. That folder already
  held the copy taken before the first fix (05:25 UTC files); it is kept, moved into its subfolder `before_fix1/`.
  The isozymes draft as found is copied there too (`isozymes_bib_as_found.bib`), since B3 asks for one entry to stay
  identical in both drafts. Next: re-check B1 on the saved OSTI pages.
- Step R2-2 (B1). Requested both OSTI addresses again with `experiments/read_public_page.py` (08:00:10 and 08:00:13
  UTC, both 200; saved in `fable_queue_1208/S5-C_fix2_work/pages/`): `https://www.osti.gov/servlets/purl/2566783`
  (100,740 bytes, SHA-256 9abd6624...2350, the same as the recheck's copy) and
  `https://www.osti.gov/api/v1/records?doi=10.1038/s42256-025-01026-6` (SHA-256 e7161203...8279, the same;
  "journal_type":"AM", OSTI ID 2566783). Own script `S5-C_fix2_work/ephod_quotes.py` (output beside it) on the
  manuscript text: eleven of the record's twelve EpHod quotations are in it word for word (three of them with the
  source's curly quotation marks where the record writes straight ones: 'assay at', 'clean', "Pearson's"); the
  twelfth, "this is largely dominated by the abundant neutral pHopt values in the data", is not, and the text has no
  "largely", "MAE" or "mean absolute". Its sentence on OphPred is "... did not sufficiently address imbalances in the
  pHopt target data, resulting in predictions dominated by neutral pH values with lower accuracy on sparse acidic and
  alkaline pH values, as is evidenced by lower sample-weighted R2 scores compared to EpHod." Every page carries
  "Pursuant to the DOE Public Access Plan, this document represents the authors' peer-reviewed, accepted manuscript."
  The only licence wording is the US Government's retained licence; no reuse licence. The headline is "a root mean
  squared error (RMSE) of 1.25 pH units on the held-out test set" (minor 5 holds). B1 is right. Next: B2 on the
  CatOpt files.
- Step R2-3 (B2, minor 1). Third script, standard library only (`S5-C_fix2_work/by_predicted.py`, output beside it),
  on the CatOpt clone at `b1484efa944369e2...` (`ph_optimum_1207/pages/C_repos/CatOpt`): every cell of the table of
  section 3.4 reproduces; predictions of 6 to 7: EpHod n = 330, mean measured 6.85 (predicted 6.66), RMSE 0.98;
  OphPred 315, 6.56 (6.60), 1.08; Seq2pHopt 378, 6.67 (6.60), 1.05; CatOpt 265, 6.57 (6.56), 1.03. Predictions of 7
  to 8: 0.76, 0.78, 0.80, 0.75. Predictions below 6 (the two rows pooled): 1.16, 0.90, 1.01, 0.95. 9 and above: 1.39
  (36), one enzyme off by 1.58 (OphPred), 0.92 (9), 1.19 (12). Within 1.0 of the prediction: 66 to 70% for 6 to 7,
  83 to 85% for 7 to 8. The five bins plus the new one sum to 1,971 for each model. B2 and minor 1 are right. Not
  measured on a graph build. Next: read sections 0.2, 3.4, 4.1 for the phrases to change.
- Step R2-4 (B3, minors 2, 4, 5). Compared the bibliography draft with the copy taken before the first fix: it was
  rewritten at 07:16 UTC by the fix of the isozymes record (head comment dated 8 December 2026; settled entries),
  so B3 is right. The four notes B3 names read as it quotes them. `sinharoy2026predicting` and `gado2025machine`
  are shared with other drafts (isozymes; isozymes and compartment tracking) and identical there. Minor 4: according
  to PubMed (connector, PMID 40418030, https://doi.org/10.1021/acs.jcim.5c00526) the OpHReda abstract names no
  repository and reports "OpHReda achieves a 55% improvement in F1-score compared to that of state-of-the-art
  methods"; no saved copy (connector). Minor 2: copied `61cc5fbbf1b16853.txt` and its `.json` (the Europe PMC search
  with PPR679815, `"inEPMC":"N"`) from `fable_queue_1208/S5_work/pages_C/` into the record's pages folder. Copied
  into the pages folder also this pass's two OSTI pages with their `.json` (same SHA-256 as the recheck's) and its
  two scripts with outputs (`fix2_by_predicted.py`, `fix2_ephod_quotes.py`). Next: apply the edits to the record by
  uniquely-anchored replacement (`S5-C_fix2_work/apply2.py`).
- Step R2-5. Applied 23 uniquely-anchored replacements to the record (`S5-C_fix2_work/apply2.py`; each anchor
  asserted to occur once before anything was written) and rewrapped four paragraphs to 120 columns
  (`S5-C_fix2_work/rewrap.py`, words asserted unchanged): Status (the OSTI copy; the shared keys, B3); 0.2 point 3
  (6 to 7); 1.1 (EpHod row: headline wording, pointer to the manuscript; OpHReda row: the abstract's F1 sentence and
  that it names no repository; a dated paragraph under the note on the EpHod text); 2 (the twelfth quotation replaced
  by the manuscript's sentence, the old one kept as marked history); 3.4 (intro, the 6-to-7 row, OphPred's single
  enzyme in the last row, the bullet reworded); 5 point 4 (7 to 8, 6 to 7, the counts, pointer to 4.1); 6 question 1
  (6 to 7, pointer to 4.1, the long line wrapped); 7 (the saved search named; the OSTI route; two "Not confirmed"
  lines); 8 (EpHod row); 9 (C-8 row, the 6-to-7 paragraph, item 5 of still open). The only line over 120 characters
  outside tables is now the title, a heading, which cannot be wrapped. STILL TO DO: the bibliography draft's notes
  (four of B3, `gado2025machine`), the same text in the twin drafts for the two shared keys, the new part of
  section 9, a final diff.
- Step R2-6 (B3, minor 5). Checked what the note additions say against the saved files (Zenodo page: the three
  licences under Rights and the "Licensing" passage; Seq2Topt LICENSE head; Venus-DREAM README line 116 and file
  list; the letter's XML: six rows in Table 1, two "Testing", the sentence's continuation; the OSTI manuscript: the
  isozymes record's two quotations in the gado note are in it, with reference numbers after "2022." and "entries.").
  Applied `S5-C_fix2_work/apply_bib.py` (anchors asserted unique; each file's modification time checked unchanged
  just before writing): in `ph_optimum_predictors_2026-12-07.bib` a dated head-comment paragraph and "ADDED 8
  December 2026" additions to the notes of `qiu2025seq2topt`, `zhang2025deep`, `zhou2026caution`,
  `sinharoy2026predicting`, `gado2025machine` (and the headline quotation of the last corrected); the same text for
  the two shared entries in `ph_optimum_isozymes_and_brenda_2026-12-07.bib` (both) and
  `ph_optimum_compartment_tracking_2026-12-07.bib` (gado). Copies of those two drafts as found are in
  `S5-C_round2_prefix/` (`isozymes_bib_as_found.bib`, `compartment_tracking_bib_as_found.bib`). After the edit:
  27, 42 and 30 entries as before; braces balance; the six settled shared entries are identical by SHA-256 in every
  draft that holds them; `qiu2026response` and `golyshina2006ph` still differ from their twins.
- Step R2-7. Added to section 9 of the record the part "Corrections after the recheck (8 December 2026, later the
  same day)": a table of B1 to B3 and m1 to m6 (finding, what was re-read, what changed and where) and the list of
  what is still open; added one sentence to the Status note. No finding is disputed, so nothing is added under the
  recheck report. Final checks: the only line over 120 characters outside tables is the title; the word the brief
  forbids does not occur; the diff against the prefix copy shows only the anchored replacements, four rewrapped
  paragraphs and the new part of section 9. DONE.
  Files written by this pass: the record; `ph_optimum_predictors_2026-12-07.bib`; two notes in the isozymes draft and
  one in the compartment-tracking draft; six pages and four script files added to
  `ph_optimum_predictors_2026-12-07_pages/`; this log. Nothing committed; nothing else in the repository touched.
  Unanswered permission requests: none (no fetch-tool request was made). Text addressed to an AI assistant on a page
  read: none met. Still open: the owner's question from B1 (may a quotation found only in the Consensus text stay
  when marked); whether the OSTI manuscript text, which states no reuse licence, is committed with the pages folder;
  the three earlier owner questions; the typeset wording of `gado2025machine`; OpHReda's licence; three unescaped
  percent signs in the isozymes draft's notes (not this record's file, not changed).
