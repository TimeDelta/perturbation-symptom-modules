# Progress log: mechanical check round 1 of the R9151-ROWS record, 12 December 2026

Opus 5.5 (`claude-opus-5-5`), CLAUDE.md "Models", item (3): existence of cited works, quotations word for word in the
saved source, and references (line, section, file) pointing where they say. Substance is not judged here.
Record: `item21_9151_corrections_rows_2026-12-12.md` (401 lines), its log `.progress.md` (123 lines) and the rows
file `_rows.csv` it names. Report: `item21_9151_corrections_rows_2026-12-12.mech.md`.

1. Read the record and its progress log in full. Next: the rows CSV, the saved pages folder, the repository files named.
2. Saved pages and held files: the three connector files in the scratch `R9151-ROWS_pages/` hash as the record says
   (79bb8396...eda3, bf3da82f...923c, b7ee7c64...); the held Human-GEM files at
   `data/raw/_held_copies_2026-12-04/Human-GEM_worktree_copy/model/` (main checkout; `data/raw` is not in the worktree)
   equal all five `PINNED_HUMAN_GEM_SHA256` values on `humangem-v211-ready` (tip 68ef14da); main's
   `data/raw/Human-GEM/model/Human-GEM.yml` is 3b944902... as the log says; Reactome 9f6c17cf...b66e, UniProt
   7c25bffa...2611 and 7edc2e09...6fbf, Kempson ebce2232...d0da all match. Branch table: 54 rows, the nine columns,
   no row for the three reactions; `parse_corrections`, `_correct_sbml_reaction`, `_correct_cobra_reaction`,
   `corrections_without_their_row`, the refusal message, `cobra_0_bound`/`cobra_default_lb`, the docstring phrase and
   the test name all found; git grep of the seven MAR ids on the branch empty. Next: the yml (section 2).
3. Section 2 against the pinned yml (parsed in full): the four equations, bounds, gene rules, rxnFrom and names agree;
   MAM01107e is held by MAR07634 and MAR09094 only; BiGG ids 5htrp, leu__L, 4abut, cl, na1 in metabolites.tsv; the
   Ensembl ids map to SLC6A12, SLC7A5, SLC3A2 (and SLC6A1, SLC6A11, SLC6A13 for MAR09613) in genes.tsv; MAR09613 is
   named "(cytosol to extracellular)" and runs inward; 12,748 reactions in the yml (+1 added by the branch's three
   reaction_added rows = 12,749, as section 5 says).
4. Dry run re-run read-only from the pass's scratch folder (module and table byte-equal to the branch): `dry_run.py`
   reproduces every line of section 5's table; `dry_run_cobra.py` (cobra 0.32.1) reproduces the cobra bounds, gene
   rules and balance. Nothing written.
5. Europe PMC REST (`read_public_page.py`, one request, 15:48:42Z, saved in scratch `mech_r9151_epmc/fe267259b13fa84e.txt`,
   sha256 fe267259...): all 15 PMIDs resolve (the 12 works of the record plus the three UniProt-quoted PMIDs
   11557028, 12225859, 17896864); DOIs, PMCIDs (PMC125871, PMC1222880, PMC4006062; none for Rasola), journals,
   volumes, pages, years and first authors agree with section 11. Next: quotations.
6. Quotation checker written (scratch `mech_r9151_tools/quote_check.py`; whitespace-normalised, then loose
   typographic normalisation; prints places and source labels only). First run over 144 quoted strings in the record,
   the log and the rows file: 123 found word for word; 21 not found, most of them the record's own text (a placeholder,
   a proposed name), elisions marked "..." in the log, or nested quotes the regex paired wrongly. To examine one by one:
   Kempson's second quotation (record 180-182, rows 3 note, log 82), Eskandari 2017's first quotation (record 241-243,
   rows 2 note, log 86-88), the connector reply "PMC sent no full text ..." (record 391, log 63, not saved).
   Also: the earlier proposed rows CSV holds MAR09886 in the 3:1 form with "R9 (iii)" and MAR03848's empty rule; its
   ruling cell reads "PROPOSED 2026-12-08, not ruled", which the log (step 3) quotes as "PROPOSED, not ruled". The
   final.json the log cites is `scratchpad/record_answers_1208/final.json`; its line 103 (inside 80-135) holds both items.
7. Unmatched quotations examined (scratch `mech_r9151_tools/loose2_check.py`, which also drops superscript markup
   `^...^`, spaces before a comma and the minus sign's code point): Kempson's body sentence (record 180-182, rows 3
   note, log 82-83) is in the saved full text once the copy's `Na^+^`/`Cl^-^` markup is dropped; Eskandari 2017's
   first quotation (record 241-243, rows 2 note, log 87-88) is in both renderings once the connector copy's `^+^`
   markup and Europe PMC's space before commas are dropped; the second is word for word in Europe PMC. The log's
   elided quotations (UniProt lines, Gomes, row 9.151) each match piece by piece. The search query and its four PMIDs
   equal the saved search; the author search returned 28828607 and 25824654. Not checkable against a saved copy: the
   connector reply "PMC sent no full text for PMC125871" (record 391-392, log 63; not saved). Not word for word: the
   log's "PROPOSED, not ruled" (the cell reads "PROPOSED 2026-12-08, not ruled").
8. UniProt (saved TSVs): entry versions Q01650 233, P48065 197, Q05940 213, P54219 203; P48065's GABA block has one
   chloride, RHEA:70731 and :70732 (70732 after the PhysiologicalDirection token), evidence ECO:0000269|PubMed:7589472;
   its betaine block RHEA:71175, ECO:0000250|UniProtKB:P27799; no 5-hydroxytryptophan in Q01650, Q05940 or P54219;
   Q01650's 32 activity lines are all exchanges and name L-tryptophan and L-leucine. Reactome reaction_352029 in the
   held export: reversible="false", ligands 1 / Cl- 2 / Na+ 3 from extracellular region to cytosol, modifier SLC6A12,
   cites PubMed 10358010 and 7589472 only; "GAT1-3 mediate Na+/Cl- dependent GABA transport" is in the same export.
   Next: row 9.151 arithmetic and the section 8 status cell.
9. Row 9.151 (worktree `docs/open_decisions.md` line 261): 18,992 characters (ceiling `LINE_LENGTH_CEILING = 19_000`
   in `tests/test_decision_log_integrity.py`), status cell 1,731 characters of text (1,733 with the spaces around it,
   as an awk field count gives); each of the three fragments of section 8 occurs once in the row; after the three
   replacements the row is 18,992 characters with the 16-character date; section 8's quoted status cell equals the
   status cell so produced, character for character. The pass's saved `R9151_row.txt` equals the current row.
10. References into the 8 December records: No. 14 part 6 (points (1) to (5)), No. 15 part 6 point (2) (brain flag,
   item 37b), the arithmetic of No. 15 (lines 473-475), "inference" in No. 16 (line 527), Rasola's full text in No. 15
   (line 493), GAT1-3 beside MAR09613 and MAR04691 in No. 17 (lines 585-587), MAR09094 in No. 14 (line 355); check
   round 3 minor points 1 and 2 and its Gomes remark (line 70); the bib drafts hold Gomes, Neels, Yamamoto, Meier,
   Simmons-Willis; Babu 2003, Eskandari 2017 and Willford 2015 are in no bib file; the owner's words are in the sheet
   (lines 3719-3720) and row 9.151; sheet Nos. 14 to 17 exist. One mismatch: section 9 question 4 says the answer
   put the four matters as "four separate points", but No. 14 part 6 numbers them (1), (2) and (4), leucine and the
   arrow together in (2).
11. UniProt P27799 resolved through `read_public_page.py` (15:58:00Z, scratch `mech_r9151_uniprot/`): dog SLC6A12,
   as the record's "by similarity to the dog protein" says. Pull request 1177 could not be resolved here (GitHub
   access to the upstream repository is not enabled for this session); it is named in the 8 December record
   (`item21_9151_transmitter_calcium_changes_2026-12-08.md` line 1748). Gomes's abstract holds "118" and clones;
   Meier's abstract names no species in either rendering; Babu's names the four substrates. The record, rows and log
   do not contain the word the owner asked not to be used. Next: write the report.
12. Report written: `item21_9151_corrections_rows_2026-12-12.mech.md`. No blocking finding. Non-blocking N1 to N6:
   two quotations matching only past superscript markup or comma spacing (Kempson body sentence; Eskandari 2017);
   the connector reply of section 12 not saved; section 9 question 4's "four separate points" against No. 14 part 6's
   (1), (2), (4); the log's "PROPOSED, not ruled"; pull request 1177 not resolvable here; `data/raw` paths resolve in
   the main checkout, not the worktree. Rows file: 40 quoted strings, 38 strict and 2 loose (the log's count of 38
   agrees). DONE, 12 December 2026; nothing else edited.
