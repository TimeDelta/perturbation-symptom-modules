# Progress log: mechanical check, round 1, of `adcy3_type_iii_gbg_reading_2026-12-12.md` (12 December 2026)

Opus 5.5 (claude-opus-5-5), CLAUDE.md "Models", item (3): existence of cited works, quotations word for word in the
saved source, and references pointing where they say. Substance is not judged here (Fable).

- Step 0. Read the record (307 lines) and its progress log (93 lines). Next: locate the pass folder
  `fable_queue_1212/N59_pages/` in the session scratchpad.
- Step 1. Pass folder found: scratchpad `fable_queue_1212/N59_pages/`. Every `.json` sidecar's SHA-256 matches its file.
  Sunahara PDF in `fable-queue-1208/data/raw/supplied_papers/` hashes to the record's a11ceaf5...3368b4c, which the
  8 December `MANIFEST.md` beside it also gives (line 17; 20 pages) (pass). The main checkout has no
  `data/raw/supplied_papers/` (the record's section 0 claim holds). `tang_gilman_1991_pubmed_abstract.txt` hashes to
  757ea365...528fedc (pass). `sunahara_png_sha256.txt`: all eight PNGs OK. The reader names a file by the first 16 hex
  of its content hash, so `478f38e0765ee9c4.html`'s sidecar holds the last address that returned those bytes
  (PMC1783842), not PMC1993906 (non-blocking). Three saved files are not listed in section 7 (`a9ff1634cf5da803.txt`
  PMC10996109 fullTextXML, `d6a850ea7fe80aa3.txt` PMC11021717 fullTextXML, `db66dcd3e93184e4.txt` PMC11854058
  fullTextXML) (non-blocking).
- Step 2. Repository references: `docs/records/2026-11/dessauer2017_cyclase_edges_2026-11-08.md` exists; row 9.97 is
  `docs/open_decisions.md` line 217; the cyclase record is `docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08.md`
  (section 2.1 at line 253); the answer to No. 59 is lines 297 to 426 of
  `docs/records/2026-12/answers_cyclase_sheet_2_58_to_65_2026-12-08.md` (pass, as the log's step 1 says); bib keys
  `sunahara1996complexity` (6443), `sadana2009physiological` (16984), `tang1991type` (20888) exist; CLAUDE.md holds
  "No gene is chosen by analogy" (line 56). Sunahara PDF: 20 pages, PDF page + 460 = printed page on every page whose
  number the text layer holds (pages 1, 4 and 11 lack it in the text layer; to be checked on an image). The cyclase
  record's saved excerpts are in the `fable-queue-1208` worktree only. Next: build the quotation list and checker.
- Step 3. Quotation checker written (scratchpad `n59mech/check_quotes.py`, list `n59mech/quotes.py`, 52 entries, each
  self-checked against the record's own text first; all present). Normalises Unicode (NFKC), dashes, quote marks and
  whitespace, rejoins words hyphenated at a line break; prints id, record line, source and EXACT / LOOSE / FUZZY.
  Run 1 results in `n59mech/round1_results.tsv`. Text layers of the Sunahara PDF (pdftotext, 20 pages) used for the
  first pass; its OCR garbles Greek letters, superscripts and "III", so every non-EXACT Sunahara item is confirmed on
  the page image. Boran et al. 2011 (PMC3115457) fetched through the NCBI BioC service with the project reader (429,
  retried after 20 s and 40 s waits, then 200; saved `n59mech/pages/7b387dee039ebf59.txt`): the line-121 sentence's
  words match EXACT with the bracketed citation numbers removed; BioC carries no "[6-12]" or "[12-15]". Europe PMC
  fullTextXML for PMC3115457 answered 500 (transient); retrying in the background.
- Step 4. Page images read (pass folder PNGs): p. 468 (PDF 8): Table 2 title and all 13 quoted cells match, and the
  "reconstitution of membranes" sentence; p. 469 (PDF 9): heading "Regulation by βγ" and quotations at record lines
  55, 57, 93 match; p. 470 (PDF 10): line-72 quotation matches, and the βγ section ends on p. 470 before "Inhibition
  by Giα/Goα"; p. 471 (PDF 11): quotations at lines 61, 75, 182 match, printed number 471 on the image. Next: pp.
  473-475, the reference list (refs 53, 57, 66) and p. 461 (copyright line).
- Step 5. Page images, continued: p. 473 (PDF 13): line-86 quotation matches; p. 474 (PDF 14): Figure 3 panel label
  "ACI, ACIII, ACVIII", the "αi/o" label and the legend match; p. 475 (PDF 15): line-62 quotation and "and perhaps
  VIII" match. Rendered by this check at 150 dpi (scratchpad `n59mech/img/`): p. 461 (PDF 1) carries "Copyright © 1996
  by Annual Reviews Inc. All rights reserved" and "36:461-80" (line 242 matches; also EXACT in `N62_licence.md`);
  p. 478 (PDF 18): ref. 53 matches the line-59 citation word for word, ref. 57 is Iñiguez-Lluhi, Simon, Robishaw and
  Gilman 1992, ref. 34 is Tang and Gilman 1992 Cell 70:869-72, ref. 35 Iyengar 1993 FASEB J, ref. 54 Taussig et al.
  1994; p. 479 (PDF 19): ref. 66 is Choi, Xia and Storm 1992, Biochemistry 31:6492-98. Text-layer search of PDF pages
  1 to 16: ref. 53 appears only in "(31, 51-54)" and "(53, 56)", both on p. 469 (the record's claim holds).
  All Sunahara quotations pass on the image. Next: identifiers through Europe PMC.
- Step 6. Saved searches: Europe PMC (i) hitCount 2 at 15:21:59 and 15:22:23 (PMIDs 17258171 and 11014802), (ii) 36
  at 15:22:37, (iii) 13 at 15:22:52; index queries on Birnbaumer 2007 (two, hitCount 1 each, 15:35:39 and 15:36:26)
  and on Halls and Cooper 2011 (hitCount 1, 15:35:57); every count and time agrees with section 2 and the log. Every
  candidate the record names from "the three lists" is in (ii) or (iii). OpenAlex: is_oa false, oa_status closed,
  two locations (Science; PubMed, typed "repository" by OpenAlex but not open and with no PDF), no best OA location.
  Consensus files hold 30 and 29 numbered results (the record's counts). Boran et al. 2011 Europe PMC fullTextXML:
  500 at 15:52, 15:56:42, 15:57:29, 15:58:58; not served, so the citation markers "[6-12]" and "[12-15]" are checked
  only against the BioC rendering, which drops them.
- Step 7. Identifiers through Europe PMC REST (documented API, project reader, paced over 1 s; saved
  `n59mech/pages/b545e42e0c2053cf.txt` PMIDs, `e6c4ea6ec24bd530.txt` PMCIDs, `9ff2d15f9132cf70.txt` DOIs, and seven
  citation searches; results in `n59mech/ids_results.txt`): all 18 PMIDs, 17 PMCIDs and 8 DOIs of the record and its
  log resolve, and every PMID-PMCID-DOI triple the record gives agrees. Works cited without identifiers resolve:
  Taussig and Gilman 1995 (PMID 7814360, JBC 270:1-4), Tang and Gilman 1992 (1525824, Cell 70:869-872), Iyengar 1993
  (8330684, FASEB J 7), Taussig et al. 1994 (8119955), Choi, Xia and Storm 1992 (1633161, Biochemistry 31:6492-6498),
  Iñiguez-Lluhi et al. 1992 (1429682), Zimmermann and Taussig 1996 (8900209). Author surnames of every "X and Y" or
  "X, Y and Z" citation match. One Iyengar request timed out and was retried (not a refusal). Next: repository
  references (row 9.97 anchors, cyclase record, Dessauer 2017 record, No. 59/61/63/64, B13, 9.57) and Sadana Table 1.
- Step 8. Repository anchors: row 9.97 holds No. 59 option (b) with the line-10 wording (EXACT), No. 61, No. 63 (cell-free
  test with purified, named protein; transfected intact cells alone do not), No. 64 (GNB5 into ADCY1 contradicted, low
  prior in the evidence family), B13 ("a description only", ruled 8 December), "evidence family" of 9.57, Taussig,
  and the tier name "cell-free on membranes" (pass). Cyclase record: 2.1 holds Gao and Gilman 1991's "unaffected
  (type III)" with "discussion" nearby; Khanppnavar licence "Creative Commons Attribution 4.0 International" (= CC BY
  4.0); Fig. 5B near forskolin and calmodulin; the Diel quotations at lines 170, 172, 196 EXACT in the cyclase record
  and in `diel2006_jbc_fulltext_excerpts_2026-12-08.md` (fable-queue-1208 worktree). Dessauer 2017 record line 195:
  Table 3 (p. 112) "AC1, AC3, AC8" under Gβγ inhibition citing Taussig 1993b and Diel 2006 (pass). Answer to No. 59
  names Li et al. 2013 and GNG13 (pass). Sadana and Dessauer 2009 BioC Table 1 (id T1): header "G protein Regulators"
  spans "Stimulatory" and "Inhibitory"; "AC Isoform" covers the body's group and isoform columns; in the AC3 row (and
  the AC1 row) "Gβγ" is in the Inhibitory G-protein column (pass). Khanppnavar line-122 fragment: the source has
  "(AC1, AC3, AC8) being inhibited by Gβγ"; the record drops the ")" after "AC8" (non-blocking, punctuation).
  BioC passage counts: Smrcka 112 non-reference passages (record 112, pass); Sadana 93 non-reference, 292 in all
  (record 92, non-blocking). `n59_ft_run1.log` holds one PMC1993906 record (15:24:30, 500); `n59_ft.py` on disk was
  modified at 15:28, after the run, and now makes one attempt, so the "three requests" count is not checkable from
  saved files. Science 254(5037):1500-1503 per Europe PMC (pass). Next: write the report.
- Step 9. Report written: `adcy3_type_iii_gbg_reading_2026-12-12.mech.md`. Blocking: none. Non-blocking: nine (line-122
  dropped ")"; line-121 citation markers unchecked against a saved rendering; Sadana "92 passages" vs 93; the shared
  BioC "no result" file's sidecar address; the three-request 500 count not in a saved log; OCR files saved for 4 of
  20 pages; three saved files missing from section 7; OpenAlex "repository" wording; cited copies outside git and
  outside this worktree, the excerpt folder not on origin/main at 7b93828f). The record (29,629 bytes, 15:39) and its
  log were unchanged during the check. Nothing edited outside this report and this log. Check finished.
