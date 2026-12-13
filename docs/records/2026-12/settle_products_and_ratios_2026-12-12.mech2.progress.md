# Progress log: mechanical check, round 2, of `settle_products_and_ratios_2026-12-12.md`

Opus 5.5 (`claude-opus-5-5`), 12 December 2026. Mechanical part of a check round (CLAUDE.md, "Models", item (3)):
(a) cited works exist; (b) quotations word for word in saved source or second rendering; (c) references point where
they say. Support is not judged. Tools and outputs in the scratchpad folder `mech2_products/`
(`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/mech2_products/`).
Edits nothing but the report `settle_products_and_ratios_2026-12-12.mech2.md` and this log.

- Step 0. Record as checked: 865 lines (866 with the final newline counted by the reader), copied to
  `mech2_products/record_as_checked.md`. Read in full. Read the round-1 mechanical check (`.mech.md`), the fix log
  (`.fix.progress.md`) and the recheck (`.recheck.md`). Next: extract quotations and map each to its source.
- Step 1. Quotations. 99 double-quoted fragments extracted (`mech2_products/quotes.json`); 13 are terms, headings or
  the connector's message (Q03, Q04, Q06, Q08, Q09, Q93 to Q98). The other 86 compared by `check_quotes2.py` (prints
  match level only) against: the pass folder's saved Europe PMC abstracts and the Liebermeister-Klipp fullTextXML;
  the substance check's three saved full texts (Hackett and Park connector JSON, Ishikawa fullTextXML); repository
  files; and, for the two withdrawn statements of the head note and line 236, the first version
  (`fix_products/record_before_fix.md`). Result (`quotes_results.json`): 83 word for word; Q01 after typography
  (bold markers in the source, as round 1); Q31 (line 254, Liebermeister-Klipp "the stoichiometric coefficients")
  and Q61 (line 491, Christopoulos-Kenakin "Binding and/or signaling") only with case folded. Next: adjacency of
  the split Hackett quotation (line 250), numbers beside quotations, then identifiers.
- Step 2. Extra quotation checks (`extra_checks.py`, counts only): the split Hackett quotation of line 250 has one word
  between its two segments in the source (the record paraphrases it outside the quotes); 0.35, 17 and 29 reactions,
  56 reactions and "isoenzyme" occur in Hackett's full text; Park's five quoted sentences occur in the order given;
  "baby mouse kidney" occurs in Park's full text; Ishikawa's full text holds "33%" and Rbg1-TAP.
- Step 3. Identifiers through the PubMed connector (12 December 2026, about 14:46 by the connector's clock):
  `convert_article_ids` by PMID (20), by DOI (20) and by PMCID (12 plus PMC1667291). Every PMCID section 8 gives maps
  to its PMID and DOI; the 8 works section 8 gives no PMCID have none. `get_article_metadata` on the 8 PMIDs without
  PMCID plus Hackett and Park: each DOI is the one section 8 gives; journals and volumes agree. Noor et al. 2013 again
  carries publication type Review (round-1 N7 stands). PMC1667291 (section 9) is PMID 890205, Green et al. 1977.
  Next: metadata for the remaining 10 PMIDs; Europe PMC as second route.
- Step 4. Second route for identifiers: the Europe PMC lite records saved by round 1 (`mech_products/epmc/`, 19:06 to
  19:15 UTC) re-read by `mech_products/resolve.py`: all 20 works of section 8 and the 14 works of its prose resolve,
  PMID, PMCID and DOI each matching. Saved copies: the 20 named files exist in the pass folder's `pages/`, SHA-256
  prefix = name = sidecar hash, status 200, 12 December 2026; the 19 abstracts are core records of the PMID given with
  an abstractText; the full text is PMC1781438 fullTextXML. The check folder's three full texts carry the identifiers
  section 8 gives (connector JSON: PMC5414049/27789812, PMC4912430/27159581; Ishikawa sidecar: PMC5266272
  fullTextXML, www.ebi.ac.uk, 19:09:33 UTC, status 200). Their hashes in `.check.progress.md` are abbreviated (first 8
  and last 6 hex) and each matches the file.
- Step 5. `_checks.py` rerun (`mech2_products/checks_rerun.txt`): byte-identical to `_checks.txt`; K1 to K9 present;
  every number the record attributes to K1 to K9 is in it. Recomputed row 7's excess-member case (-0.0302, matches
  -0.030) and inline arithmetic (-0.30, +1.7, 0.32, 75, 0.083, 1.07). Substance check log step 7 (ii) holds the
  A = 2, B = 1 derivation the record points to. Next: repository references.
- Step 6. Repository references. Commit `551e61aa` exists and is an ancestor of the worktree's HEAD. Every file the
  record names exists in the worktree, except `data/processed` (absent here and in the main checkout; round-1 N6) and
  the Human-GEM held copy, which is under the main checkout (round-1 N5): its `model/Human-GEM.yml` has SHA-256
  `daee00ca...c5a904` and version 2.1.1; the fetch script pins v2.0.1 (lines 124-127). `tools/humangem_counts.py`
  rerun on both model files: output identical to `tools/humangem_counts.txt`; every count in the record matches.
  As-decided analysis: section 4 at line 708, questions 1, 3, 6, 9, 10, 16, 18 as cited; question 11 names per-class
  constants and the cross-ion matrix, not per-pore conductance shares (row 11's pointer). A1 to A13, A6, A7, A8,
  S0 (line 101), O6 (line 581), the -0.818/-0.900 example (lines 187-188). Departures D1 to D4 (223-300); open
  choices C2, C15, C17 (111, 124, 126). Aggregators record: section 1.1 table rows 1 to 15 and 7b (lines 221-236),
  row 4's SUM, pole note and Fable question, row 7's "min or product", row 10's lambda weights, BRENDA note in row 5;
  the minimum's missing first-order response is noted at line 381 and in the `_design` file (line 599), not in the
  table. Grouped-parameters record: table row 2 (line 183), section 5 item 4 (line 546). Decision rows 9.81 (second
  count), 9.97, 9.112, 9.118, 9.157, 9.167, 9.168 (not ruled), 9.170, 9.171 exist. `curated_drug_targets.csv`: 95
  rows, 70 POSITIVE ALLOSTERIC MODULATOR, all on 14 GABR genes. Study sheet line 368 cites Christopoulos and Kenakin
  2002; line 367 Cheng and Prusoff 1973. Bib keys exist; benet2002changes' note says not retrieved.
  `membrane_potential.py` docstring (lines 24-28) and constants as K6 uses. Validation set rows 2-3 (Farde 1992) and 4
  (PMC7722687). Inventory counts on the v4 build of 21 October 2026.
- Step 7. Internal pointers. All "(section N)", "(row N)", "(4.N)", "option N" and K-id pointers listed by grep and
  checked against the record's headings. One misdirected: line 421 (row 9) "(section 6, option 4)" points to the
  modulator option; row 9's alternatives are in option 1. The same pointer is in the first version (line 332), so round
  1 missed it. The phrase quoted at line 236 ("at least half saturated at rest") is the first version's own wording
  (found there and in `.check.md`; in no saved source). Round-1 non-blocking N1 to N8 still present (as the head
  note says). The record's status lines (104-105, 863-865) say no check has read the corrected version; the recheck
  (`.recheck.md`, 19:43 UTC) has since read this same version (record mtime 19:34 UTC). Next: write the report.
- Step 8. Correction to step 1's counts, from `quotes_results.json`: 10 fragments are terms, headings or the
  connector's message (Q03, Q04, Q06, Q08, Q09, Q93, Q94, Q95, Q97, Q98; Q96 is a Hackett quotation), so 89 were
  compared: 42 abstract (41 word for word), 8 Liebermeister-Klipp full text (7), 7 Hackett, 7 Park, 2 Ishikawa,
  21 repository (20; Q01 after typography), 2 first version. 86 word for word in all, three exceptions as in step 1.
- Step 9. Report written: `settle_products_and_ratios_2026-12-12.mech2.md`. Blocking: none. Non-blocking new: N1 (line
  421 option pointer), N2 (status lines overtaken by the recheck), N3 (line 236 quotes the first version's wording
  unmarked), N4 (line 491 capital), N5 (row 11's question-11 pointer). Round-1 N1 to N8 still present; N4 (scratchpad
  provenance) now also covers the check folder. Done.
