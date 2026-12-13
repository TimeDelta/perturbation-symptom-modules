# Recheck log: the fix to blocking findings B1 and B2 of pass R9151-ROWS

**Started 12 December 2026 on Fable 5.2 (`claude-fable-5-2`).** Verifies the fix recorded in
`item21_9151_corrections_rows_2026-12-12.fix.progress.md` against the two blocking findings of
`item21_9151_corrections_rows_2026-12-12.check.md`. Writes `item21_9151_corrections_rows_2026-12-12.recheck.md` and
this log; edits nothing else.

- Step 1. Read the fix log (whole) and the rows file cell by cell (4 lines of 9 columns: header and three rows). Next:
  read the record's sections 4, 4.1, 6, 7, 8, 9, 11, 12, 13, then the pinned yml for B1 and the six abstracts for B2.
- Step 2. Read the record's top, sections 4, 4.1, 6 to 9 and 11 to 13. B1's paragraph (4.1), clauses (rows 2 and 3,
  OPEN) and question (section 9, question 5) are all present. B2's rewritten bullet, six source bullets and row cells
  are present. Next: check 4.1 against the pinned yml.
- Step 3. Pinned v2.1.1 yml, held copy `data/raw/_held_copies_2026-12-04/Human-GEM_worktree_copy/model/Human-GEM.yml`
  (sha256 recomputed `daee00ca...a904`, as the record gives it), read 12 December 2026; no graph built. MAR08889 (line
  210458): MAM01393e -1, MAM01393c +1, MAM02519e -2, MAM02519c +2, bounds 0.0 and 1000.0, rule ENSG00000111181,
  rxnFrom HMRdatabase, name "transport of betaine (cytosol to extracellular)". MAR04691 (line 142237): MAM00970e -1,
  MAM00970c +1, MAM02519e -2, MAM02519c +2, bounds 0.0 and 1000.0, rule "ENSG00000010379 or ENSG00000111181 or
  ENSG00000132164 or ENSG00000157103", HMRdatabase. genes.tsv: SLC6A13, SLC6A12, SLC6A11, SLC6A1 in that order. Every
  cell of 4.1's table agrees. `git show humangem-v211-ready:configs/human_gem_corrections.csv` (branch at `68ef14da`)
  searched for both ids: 0 lines. Next: the six abstracts through the PubMed connector.
- Step 4. PubMed connector, `get_article_metadata` for PMIDs 1517200, 11336788, 9039055, 11374061, 7861179, 12111824
  and 10358010, 12 December 2026: all seven returned with abstracts. Compared with the record's section 4 and with
  rows 2 and 3: every quotation the fix added is in the abstract as returned, word for word (Lopez-Corcuera: "is highly
  homologous to the betaine transporter (BGT1) cloned from canine kidney", Km 79 microM for GABA, "GAT2 transports
  betaine with a Km of about 200 microM"; Forlani: both sentences, and the abstract gives no sign for the current;
  Moeckel: the 86% and 82% sentence, "transporter(s)", the 3.0 kb band; Voelkl and Lang: the depolarization sentence,
  the conclusion, the "not an obligatory substrate" sentence, and the correction notice; Borden: three sentences;
  Ruiz-Tachiquin: two sentences; Matskevitch: all four). Author lists: Kwon HM is on Moeckel 1997 and Matskevitch 1999;
  Lang F is on Voelkl and Lang 2001 and Matskevitch 1999; Lopez-Corcuera 1992 (Nutley) and Forlani 2001 (Varese) share
  no author with Matskevitch 1999 (Tuebingen). None of the six gives a coupling ratio. One small point: the record
  says the "not an obligatory substrate" sentence is in "the introduction"; it is in the abstract's opening lines.
- Step 5. Other checks on the files. (a) Rows file against the fix pass's before-copy
  (`<scratchpad>/fable_queue_1212/R9151_fix/rows_before.csv`), cell by cell: row 1 unchanged; row 2 differs in
  `source_1` and `note` only; row 3 in `source_1`, `source_2` and `note` only. No equation, pinned value or ruling
  cell changed. (b) Saved abstracts file sha256 recomputed `b9266447...64d5`, as the record gives it. (c) Kempson
  2014, saved full text (sha256 `ebce2232...d0da`, two identical copies): holds the "originally called mouse GAT2 or
  mGAT2" sentence as quoted. (d) The earlier records: line 514 of the answers file holds "the step is carried at 3
  Na+ : 2 Cl- : 1", line 587 "SLC6A12 among its genes", line 1759 of the changes record the merge of MAR08889 and
  MAR04691; all as 4.1 cites them. (e) The record, rows file and fix log do not hold the word CLAUDE.md asks to avoid.
  (f) Leftover wording: section 6.1 (line 358) still says Rasola 1995 is "the one measurement on the human protein"
  and section 9 question 1 (line 442) "the one human measurement (Rasola 1995)"; both are about the ratio, and section
  4 now names two other measurements on the human protein (Borden 1995, Ruiz-Tachiquin 2002), so "coupling ratio" is
  the exact word there too. Not blocking: the statement B2 found wrong (betaine's sources, row 3's cells, section 4)
  is corrected everywhere it was made. (g) Every reaction of the pinned yml whose rule holds ENSG00000111181: MAR04691,
  MAR08889, MAR09873, MAR09886 and MAR09602 (beta-alanine[e] + 2 Cl-[e] + 3 Na+[e] -> cytosol, bounds 0 and 1000,
  SLC6A12 alone, HMRdatabase). So 4.1's two reactions are the whole of the second statement for betaine and GABA;
  MAR09602 is another substrate at the accepted ratio and is not part of B1.
- Step 6. One search of my own on the record's bounded statement about the human protein, PubMed connector, 12
  December 2026: `(BGT1 OR "BGT-1" OR SLC6A12) AND human AND ("betaine uptake" OR "betaine transport" OR
  "[14C]betaine" OR "[3H]betaine")`: 4 records (PMIDs 15452713, 24429813, 26348906, 10400634), all four abstracts
  read. Two are reviews (Kempson and Montrose 2004; Kempson et al. 2013), one is on gene regulation (Nadkarni 1999),
  and Schweikhard et al. 2015, Biochem J 470:169, PMID 26348906, PMC5070602, doi 10.1042/BJ20131031, measured "uptake
  of radiolabelled substrate into MDCK (Madin-Darby canine kidney) and HEK293 (human embryonic kidney) cells" without
  the abstract naming the species of the clone or the substrate. None reports betaine uptake on the human protein in
  its abstract, so the record's statement ("no abstract read reports ...; not shown that there is none") stands as
  written. Schweikhard 2015 has a PMC copy and is a lead for a later reading, not relied on. (An earlier form of the
  query was mangled by PubMed's term mapping, 85 records, and was not used.) The connector answers of steps 4 and 6
  were not saved as files by this pass; the fix pass's saved file holds the six abstracts.
- Step 7. Wrote `item21_9151_corrections_rows_2026-12-12.recheck.md`. Result: B1 met, B2 met, nothing still blocking;
  four non-blocking points. Done 12 December 2026. No file but the report and this log was written.
