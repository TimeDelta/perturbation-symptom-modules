# Progress log: mechanical check, round 2, of the R9151-ROWS record (12 December 2026)

**Started 12 December 2026 on Opus 5.5 (`claude-opus-5-5`)**, under CLAUDE.md "Models", item (3): the mechanical part
of a check after a Fable pass. Checks (a) that each cited work exists, (b) that each quotation is word for word in the
saved source it is cited from or in a second rendering, (c) that each reference points where it says. Does not judge
substance. Edits nothing but this log and `item21_9151_corrections_rows_2026-12-12.mech2.md`.

Scratch folder for this round (not in git):
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/mech2_r9151/`.

1. Read the record (565 lines as it now stands, after the fix of B1 and B2), the pass's log, the fix log, the round 1
   mechanical report and the head of the recheck. Round 1 covered the record at 401 lines; this round checks the whole
   record again, with weight on what the fix added (section 4's six abstracts, section 4.1, sections 6.2, 7, 8, 9 question
   5, 10 point 6, 11, 12, 13). Next: list the saved sources and extract every quoted string.
2. Saved sources listed; sha256 recomputed and equal to the record's: `pubmed_connector_abstracts_8_pmids.json`
   79bb8396...eda3, `pubmed_connector_bgt1_stoichiometry_search.json` bf3da82f...923c,
   `pubmed_connector_abstracts_6_pmids_betaine_fix.json` b9266447...64d5, `..._12117417_further_sentence.json`
   b7ee7c64.... The 6-PMID file holds López-Corcuera, Forlani and Völkl whole and Moeckel, Borden and Ruiz-Tachiquín as
   the sentences relied on (4, 3, 3), as its meta note says; doi None for 1517200.
3. (a) Europe PMC REST, one request through `experiments/read_public_page.py` at 2026-12-12T16:38:15Z, all 29 PMIDs the
   record, log, rows and fix log name, `resultType=core` (saved `mech2_r9151/epmc/f5e704b3d772a6ec.txt`, sha256
   f5e704b3...fcca, 197,613 bytes). hitCount 29: every PMID resolves. Printed by `tools/epmc_meta.py` (identifiers,
   journal, volume, issue, pages, year, authors; no abstract). Every DOI and PMCID the record gives agrees with Europe
   PMC (case aside). Europe PMC gives López-Corcuera 1992 the DOI 10.1016/s0021-9258(19)37067-x; the record says "the
   PubMed record holds no DOI". PubMed connector: search for that DOI (tagged and quoted) returns 0 records;
   `convert_article_ids` for 1517200 returns no DOI. So the record's statement about the PubMed record holds; the DOI
   exists elsewhere (non-blocking note).
4. PubMed connector re-ran the two searches the record states counts for: the betaine/human query, total 85 (record:
   85); the stoichiometry query, total 4, PMIDs 11241581, 28828607, 10358010, 7589472 (record: the same four, in the
   saved file's order). The 8 PMIDs "read" are all within the 40 listed in the saved file. Next: authors and
   affiliations named in section 4; then the quotations.
5. Authors and affiliations named in section 4, by token checks on the Europe PMC record (`tools/authors_affil.py`,
   prints pass/fail only): López-Corcuera 1992 Roche Institute of Molecular Biology, Nutley; Forlani 2001 Insubria,
   Varese; Matskevitch 1999 Tübingen, with Kwon HM, Handler JS and Lang F; Moeckel 1997 has Kwon HM; Völkl and Lang 2001
   has Lang F; López-Corcuera 1992 and Forlani 2001 share no author with Matskevitch 1999. All pass.
6. Quotations: `tools/quotes2.py` extracted 203 double-quoted strings from the record, the log, the fix log and the rows
   file and looked for each in the saved sources (connector copies, the new Europe PMC rendering, UniProt TSVs, Kempson
   full text, Reactome export, CLAUDE.md, row 9.151, answers, round 3, the 8 December record and rows, the substance
   check, the branch module and test, the pinned yml, the owner question sheet, final.json). Results in
   `mech2_r9151/quote_results.tsv` (place, length, source labels; no text). Strictly found nowhere or loose only: record
   188 and row 3 note (Kempson body sentence, superscript markup: round 1 N1), record 344 and row 2 note (Eskandari,
   markup and comma spacing: N1), record 406 and 451 (placeholder and proposed name, not quotations), record 528 (the
   connector's unsaved reply: round 1 N2), log 21 (round 1 N4), log 47, 49, 60, 75 (elided; to check piece by piece),
   log 84-102 (a nested quotation in the query of step 13 shifts the pairing; to check by hand). Every abstract quote
   new since round 1 (section 4's six papers, rows 2 and 3) is in the pass's connector copy and in Europe PMC, strict.
   Next: the first-draft quotations of sections 4, 4.1 and 13 against the fix pass's before-copies; the hand checks.
7. First-draft wording quoted in sections 4, 4.1 and 13, checked against the fix pass's before-copies
   (`fable_queue_1212/R9151_fix/record_before.md`, `rows_before.csv`): "no measurement on BGT1 beyond these two", "already
   writes 3 Na+ : 2 Cl- : 1 for both" and "One measurement of betaine transport (Matskevitch 1999, dog)" are in the
   first draft's section 4; "The one measurement of betaine transport by BGT1 read; there is none on the human protein"
   is in the first draft's row 3 `source_1`; "The only measurement read on the human protein" is in its section 4 and
   row 2 `source_1`. All as section 13 places them. Each withdrawn phrase now occurs in the record only as a quotation
   (sections 4 and 13); "already writes ... for both" also stands unquoted at line 154 (not listed as withdrawn).
   The first draft named MAR04691 once, in the GAT1-3 bullet of section 7 (before-copy line 285), not as a statement
   of BGT1's step, consistent with 4.1's sentence.
8. Hand checks of the quotations the pairing missed or elided (`tools/pieces.py`): log 47, 49, 60, 75 piece by piece,
   log step 13's query, Eskandari, Willford and the answer's sentence, and the record's two search queries (lines 337
   and 538) against the saved searches: all strict, except Eskandari's first sentence, loose (round 1 N1).
   Völkl and Lang 2001 sentence cited as "the introduction" (record line 222): in the abstract, its fourth sentence
   (offset 317 of 1,589, both renderings); the paper's introduction was not read (the recheck's point 2 says the same).
9. Hashes: yml daee00ca...a904, UniProt 7c25bffa...2611 and 7edc2e09...6fbf, Kempson ebce2232...d0da, Reactome
   9f6c17cf...b66e all equal. **metabolites.tsv is 0b7509a3...2a96; the record (line 70) writes 0b7509a3...1a96.** The
   held file equals the branch's `PINNED_HUMAN_GEM_SHA256["metabolites.tsv"]` in full, so the file is the right one and
   the record's abbreviation has one wrong character (round 1 passed it). Main checkout yml 3b944902...: differs, as
   said.
10. Dry run, SBML path, re-run read-only from the pass's folder on the current rows file (exported module and table
   byte-equal to the branch at 68ef14da): every line of section 5's SBML rows reproduced (54 + 3 accepted; the three
   corrected equations, bounds, genes, names; balanced, charge 0; corrections_without_their_row empty; only MAR07634,
   MAR09873, MAR09886 differ, 12,749 reactions both ways; stale row refused; ATP 856, ADP 687, Pi 699, H+ 2661, H2O
   1971 species references after). Next: the cobra path.
11. Dry run, cobra path (cobra 0.32.1), re-run read-only on the current rows file: MAR07634 (-1000, 1000) no gene,
   MAR09886 and MAR09873 (0, 1000) ENSG00000111181, each mass-balanced. Section 5's cobra row holds for the rows as they
   now stand (section 10 point 6 said the cobra path had not been re-run after the fix; it now has been, here).
12. Pinned yml read by text (`tools/yml_reactions.py`): section 2's four rows and section 4.1's two rows agree in name,
   equation, bounds, gene rule (symbols by `genes.tsv`) and rxnFrom; MAM01107e only in MAR07634 and MAR09094; MAR09613
   as section 6.1 says. ENSG00000111181 is in the rules of MAR04691, MAR08889, MAR09602, MAR09873, MAR09886.
13. Branch (68ef14da): 54 table rows, nine columns as section 1 lists; no row for MAR08889 or MAR04691; the seven ids of
   section 1 in no `*.py`, `*.csv` or `*.json` (git grep: 0); symbols at module lines 315, 575, 728, 831, 211, 758, 340,
   137-138, 69 and the test at line 510, as round 1 found.
14. Line references: `item21_9151_transmitter_calcium_changes_2026-12-08.md` line 1759 names MAR08889 and MAR04691 as
   merged into MAR09873 and MAR09613, within finding F5 on pull request 1177 (line 1748). Answers: "the step is carried
   ..." at line 514 (No. 16), "SLC6A12 among its genes" at 587 (No. 17), "A PubMed search ..." at 464 (No. 15), "if a
   later measurement gave 3:1" at 494 (No. 15), the GAT1-3 reaction at 585 (No. 17), MAR09094 at 355 (No. 14).
15. Section 8 re-done: row 9.151 at `docs/open_decisions.md` line 261, 18,992 characters; LINE_LENGTH_CEILING 19_000 at
   `tests/test_decision_log_integrity.py` line 28; each of the three fragments once; after the replacements 18,992 with
   a 16-character date; the proposed status text equals the replaced cell character for character; status cell 1,733
   with its two spaces, 1,731 without (as round 1 noted).
16. Internal references (sections 1 to 13, 4.1, 6.1, 6.2; questions 1, 2, 3, 5; section 10 point 3; section 13's list of
   places changed) each point where they say. Section 11's "relied on for" column against the rows file: **Borden 1995
   is given as "row 2, `source_1`; row 3, `source_2`", but row 3 cites it in its `note`, not in `source_2`.** Every
   other entry agrees. The six works added after the check, and Babu, Eskandari and Willford, are in neither
   `docs/references.bib` nor the bib drafts, as section 11 says. Völkl and Lang's published correction (Pflugers Arch
   442(1):141) is in Europe PMC's record. UniProt entry versions 233, 197, 213, 203 as stated.
17. The word CLAUDE.md asks replies and briefs to avoid: absent from the record, rows file, both logs and this log.
   Next: write the report.
18. Pull request 1177: `gh api` answered 403 (access not enabled for this session); no local clone of upstream holds
   it. Not resolved, as in round 1.
19. Report written: `item21_9151_corrections_rows_2026-12-12.mech2.md`. Counts confirmed from `quote_results.tsv`:
   record 100 strings (2 loose, 3 not quotations of a saved source), rows 47 (2 loose), log 39, fix log 17. Blocking:
   B1 (line 70, metabolites.tsv hash written ...1a96, file ...2a96), B2 (section 11, Borden 1995 given for row 3
   `source_2`, cited in row 3 `note`). Non-blocking N1 to N7. The avoided word is absent from the report.
   DONE, 12 December 2026. Nothing edited but this log and the report; no commit.
