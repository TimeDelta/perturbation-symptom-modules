# Fix log: blocking findings B1 and B2 applied to the record of pass R9151-ROWS

**Started 12 December 2026 on Fable 5.2 (`claude-fable-5-2`).** Applies the two blocking findings of
`item21_9151_corrections_rows_2026-12-12.check.md` to `item21_9151_corrections_rows_2026-12-12.md` and its rows file.
Edits only those two files and this log. No commit.

- Step 1. Read the record (401 lines), the substance check and the rows file. Next: re-read the six abstracts B2 names
  and the two reactions B1 names in the pinned yml.
- Step 2. PubMed connector, `get_article_metadata` for PMIDs 1517200, 11336788, 9039055, 11374061, 7861179, 12111824:
  all six returned with abstracts, 12 December 2026. Every sentence the check quotes from them is in the abstract as
  returned (compared by eye; saved copy and a string check follow). Next: save the abstracts, read the yml.
- Step 3. Saved the six abstracts (three whole, three as the sentences relied on) as
  `<scratchpad>/fable_queue_1212/R9151-ROWS_pages/pubmed_connector_abstracts_6_pmids_betaine_fix.json`, sha256
  `b9266447111f3d502f97121ca4e9b292d0c702f88cba87b0c717f32bff5b64d5`, 9,034 bytes, copied from the connector's answer by
  this pass (16:23 UTC). What they show, according to PubMed: López-Corcuera 1992 (PMID 1517200; mouse clone named
  GAT2, oocytes, Roche Institute): "GAT2 transports betaine with a Km of about 200 microM"; Forlani 2001 (PMID 11336788;
  dog clone, oocytes, Varese): "a transport-associated current, seen upon addition of betaine or GABA", "strictly
  dependent on the presence of Na(+)" (the abstract does not give the current's sign); Moeckel 1997 (PMID 9039055; rat
  medullary tubules): "The removal of Na+ and Cl- reduced betaine uptake in the outer medullary tubules by 86% and 82%,
  respectively", carrier identified by function and a 3.0 kb mRNA band, not isolated; Völkl and Lang 2001 (PMID
  11374061; mouse proximal tubule): its own conclusion is that the transport is like BGT's "in terms of Na+ and Cl-
  sensitivity but not the apparent affinity for GABA", so the carrier measured is not shown to be BGT1; Borden 1995
  (PMID 7861179; human clone, mammalian cells): GABA "IC50 of 30 microM", betaine "an IC50 of approximately 1 mM",
  inhibition only for betaine; Ruiz-Tachiquín 2002 (PMID 12111824; human astrocytoma cells): "[(3)H]GABA uptake was
  also inhibited by betaine", GABA uptake only. None of the six gives a coupling ratio. The check's quotations from
  them are in the abstracts as returned.
- Step 4. Search of my own, PubMed connector: `(BGT-1 OR BGT1 OR "betaine/GABA transporter" OR SLC6A12) AND betaine AND
  (uptake OR transport) AND human`: 85 records, 40 returned, 8 abstracts read (PMIDs 27873492, 26182429, 15464040,
  22071246, 9575900, 9186874, 8057281, 15452713); none reports betaine uptake measured on the human protein; the other
  77 not read. Recorded in the same saved file. So "none on the human protein" is neither shown nor refuted; the record
  is to say what was searched and read.
- Step 5. Matskevitch 1999 re-read through the connector for its authors (Tübingen; Kwon HM, Handler JS and Lang F among
  them). So Moeckel 1997 (Kwon HM) and Völkl and Lang 2001 share an author with it and are not counted as independent
  laboratories; López-Corcuera 1992 and Forlani 2001 share none. The record's quotations from Matskevitch 1999 are in
  the abstract as returned.
- Step 6. Kempson 2014, saved full text (sha256 `ebce2232...d0da`, recomputed): holds "the mouse isoform was originally
  called mouse GAT2 or mGAT2 (López-Corcuera et al., 1992) and that BGT1 therefore should not be confused with rat/human
  GAT2 (slc6a13) which does not transport betaine", which ties the 1992 clone to BGT1 (string check: present).
- Step 7 (B1; pinned v2.1.1 yml, held copy, sha256 `daee00ca...a904`, read 12 December 2026; no graph built). Every
  reaction holding betaine[e] (MAM01393e) or GABA[e] (MAM00970e): MAR09873, MAR09886, MAR08889, MAR04691, MAR09613,
  MAR07738 (ATP-driven GABA export, ENSG00000101438), MAR08354 (GABA with H+, ENSG00000123643) and the exchanges
  MAR09341 and MAR09091. MAR08889: `MAM01393e + 2 MAM02519e -> MAM01393c + 2 MAM02519c`, bounds 0, 1000, rule
  ENSG00000111181, HMRdatabase. MAR04691: `MAM00970e + 2 MAM02519e -> MAM00970c + 2 MAM02519c`, bounds 0, 1000, rule
  `ENSG00000010379 or ENSG00000111181 or ENSG00000132164 or ENSG00000157103` (SLC6A13, SLC6A12, SLC6A11, SLC6A1 by the
  model's genes.tsv), HMRdatabase. Neither id is in `humangem-v211-ready:configs/human_gem_corrections.csv` (grep: 0).
  The finding holds. The 8 December answer to No. 17 (line 587) does say MAR04691 has "SLC6A12 among its genes"; the
  record did not carry that over. Next: edit the record and the rows file.
- Step 8. Record edited by anchored replacements (each anchor checked to occur once; script and the before-copy in <scratchpad>/fable_queue_1212/R9151_fix/): top list, summary, Rasola bullet, Kempson bullet, six new source bullets, betaine two-source bullet, disagreement paragraph, new section 4.1, sections 6.1, 6.2, 7, 8, 9 (question 5), 10 (point 6), 11 (six rows), 12, new section 13. Next: the rows file.
- Step 9. Rows file edited through the csv module (writer settings first checked to reproduce the file byte for byte;
  before-copy in the scratch folder). Row 1: unchanged. Row 2 (MAR09886): `source_1` (the closing sentence bounded to
  "coupling ratio"; Borden 1995 and Ruiz-Tachiquín 2002 named for GABA transport by the human protein) and `note` (an
  OPEN clause for MAR04691). Row 3 (MAR09873): `source_1` (closing sentence), `source_2` (betaine transport on
  López-Corcuera 1992 and Forlani 2001, Moeckel 1997 named and not counted, then the earlier text for the ratio) and
  `note` (the "thinner" sentence bounded; an OPEN clause for MAR08889). kind, row_id, column, pinned_value,
  corrected_value and ruling of all three rows are identical to the before-copy (compared cell by cell).
- Step 10. Checks after the edit. (a) Every quotation new to the record was searched as a string in the saved copy it
  is cited from: all in `pubmed_connector_abstracts_6_pmids_betaine_fix.json` or in the saved Kempson 2014 full text;
  the phrases quoted from the earlier records ("the step is carried at 3 Na+ : 2 Cl- : 1", answers file line 514;
  "SLC6A12 among its genes", line 587) were read there. One phrase I had put in quotation marks as the dry run's was not
  the record's wording and was rewritten without the marks. Since the saved abstracts are this pass's own copy of the
  connector's answer, a mechanical word-for-word round against PubMed is still owed for the new quotations. (b) The SBML
  dry run (`R9151_dryrun/tools/dry_run.py`, branch reader as exported from `68ef14da`, pinned v2.1.1 files, 12 December
  2026; no graph built) on the edited rows file: 54 + 3 rows accepted, MAR07634, MAR09873, MAR09886 differ and no other,
  12,749 reactions either way, the stale-value row still refused. The cobra path was not re-run. (c) The record, the
  rows file and this log do not hold the word CLAUDE.md asks to avoid (grep).
- Answered instead of changed: nothing. Both findings hold on re-reading. Two points where the fix differs from the
  check's wording, with the reason: (1) the check counts Moeckel 1997 and Völkl and Lang 2001 toward "two or three
  laboratories"; on the author lists (Kwon HM; Lang F, both on Matskevitch 1999) I did not count either as an
  independent laboratory, and Völkl and Lang's own conclusion leaves the carrier's identity open, so row 3's transport
  rests on Matskevitch 1999, López-Corcuera 1992 and Forlani 2001. (2) Forlani's abstract does not give the sign of the
  current; the record says so. Not taken up (non-blocking, outside this task): N1 to N10 of the substance check and
  the mechanical round's six points.
- Done 12 December 2026. No commit made. Files changed: the record, its rows file, this log. Saved outside git: the
  abstracts file and its meta file in `R9151-ROWS_pages/`, scripts and before-copies in `R9151_fix/`.

- 12 December 2026, the session (Opus 5.5, mechanical): the two blocking findings of the second mechanical check fixed. B1: section 2 gives metabolites.tsv's hash as 0b7509a3...2a96 (the file read, 0b7509a37fe4...ee32a96, equal to PINNED_HUMAN_GEM_SHA256 on humangem-v211-ready), where it gave ...1a96. B2: section 11 says Borden et al. 1995 is relied on for "row 2, source_1; row 3, note", as the rows file has it, where it said "row 3, source_2".
