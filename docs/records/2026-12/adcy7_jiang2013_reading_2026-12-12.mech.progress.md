# Progress log: mechanical check, round 1, of `adcy7_jiang2013_reading_2026-12-12.md`

Opus 5.5 (`claude-opus-5-5`), 12 December 2026. CLAUDE.md, "Models", item (3): existence of each cited work,
quotations word for word in their saved source or a second rendering, and each reference pointing where it says.
Substance is not judged here. Report beside this log: `adcy7_jiang2013_reading_2026-12-12.mech.md`.

- Step 1. Read the record (252 lines) and its progress log (64 lines) in full. Next: locate the saved copies the
  record names (`scratchpad/fable_queue_1212/N62_pages/`, `scratchpad/supplied_papers_1208/`, the licence note).
- Step 2. Located the saved copies. The record's `scratchpad/` is the session scratchpad
  `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/`.
  Supplied PDF at `scratchpad/supplied_papers_1208/pmid23229509_jiang2013.pdf`: SHA-256 57e01b78...e7e2, matches the
  record; 7 pages (pdfinfo). Same hash in `.claude/worktrees/fable-queue-1208/data/raw/supplied_papers/` and
  `.claude/worktrees/record-answers-1208/data/raw/supplied_papers/`, as the record says. The main checkout's
  `data/raw/supplied_papers/` does not exist, as the record says. Saved pages in `N62_pages/`: `jiang2013_raw.txt`
  2cf386ef...b45013, `jiang2013_layout.txt` 842c37a2...ed291, `pubmed_searches_2026-12-12.md` 6181b446...a086: all three
  match the record's table. Both text files hold 7 form feeds (7 pages). Licence note `N62_licence.md` present.
  Next: quotation check by script against the PDF text, page by page.
- Step 3. Quotation spans extracted from the record by script (`scratchpad/mech_n62/scripts/extract_quotes.py`): 49
  double-quoted spans, numbered Q1 to Q49 by order of appearance (line numbers in the report). Sources assigned by
  line: the paper (Q1, Q2, Q10, Q14-Q31 less Q24's heading role, Q33-Q40, Q42, Q43, Q45), row 9.97 (Q4, Q5, Q8, Q49),
  CLAUDE.md (Q6, Q7, Q46), the filed answer to No. 62 (Q3, Q9), the cyclase record (Q32), the licence note (Q13),
  text-layer strings (Q11, Q12, Q44), abstracts (Q41 Asboth, Q47 Jung, Q48 Fan).
- Step 4. Paper quotations: fresh `pdftotext` of the supplied PDF, page by page (default and `-raw`), into
  `scratchpad/mech_n62/text/` (PDF page 1 = p. 587 ... page 7 = p. 593). Script `check_paper_quotes.py` (Greek folded
  to the text layer's Latin letters, whitespace collapsed, line-end hyphen joined or kept): 31 of 32 found on the page
  the record cites. Q14 (line 64, p. 588) failed at first: the diagnosis script found every character on p. 588 save
  one space after an en dash; the en dash is at a line end in the text layer, and with a line-end en dash joined Q14 is
  found on p. 588. PASS, a line-break artefact. Text layer holds no Greek and no ligatures, as the record says.
  Next: quotations from repository files (row 9.97, CLAUDE.md, filed answer, cyclase record, licence note).
- Step 5. Repository quotations (`check_repo_quotes.py`): Q3, Q9 in the filed answer at lines 672 and 670, inside
  No. 62 section "4. Confidence, and what would change the answer" (lines 668-673; No. 62 spans 619-686, as the log
  says): PASS. Q4, Q5, Q49 in row 9.97: PASS (Q49 in the row's third cell, the status cell). Q8 in row 9.97: PASS once the
  row's `**` emphasis markers are dropped (markup only). Q6, Q7, Q46 in CLAUDE.md (lines 56, 57, 126): PASS. Q32 in the
  cyclase record line 265 (an AC7 line naming 2007, PMID 17283075, RAW 264.7): PASS. Q13 in the licence note (lines 44,
  76): PASS. Dates: D25 and the transfected-only answer sit under "Ruled 7 December 2026" in row 9.97; No. 62's ruling
  under "Added 8 December 2026, later": both as the record says. Note: Q4 and Q5 are the row's wording of the ruling
  (the owner's own words, "D25 only if they can be sourced" and the transfected-only answer, are nested in the row),
  while the record's parenthesis reads "(the owner, 7 December 2026)". Non-blocking.
- Step 6. Cyclase record pointers: Grk2/PH-domain with "transfect" on line 264; Yoshimura 1996 (PMID 8700117) with HEK
  and Gbeta1 on line 267; Diel with Yoshimura on line 324; Jiang 2008 knockout on line 264; 2007 RAW 264.7 on line
  265; AC7 searches lines 319-321 (one PubMed search, Dessauer 2017 reference list, Consensus, Jiang 2008 reference
  list) plus the filed answer's "searched PubMed again" (line 643) = "PubMed twice". Progress-log references (table
  rows near 264, bullets 318-350, options 415-436) all fall on AC7 lines. All as the record says.
  Next: counting claims about the paper's text layer (reference list, subunit names, figure legends, page break).
- Step 7. Text-layer counts (raw order): 26 "(year)" tokens in the reference list (record: 26 entries); Grk2 once, PH
  domain once, both p. 587 after the Introduction heading; no numbered G beta or G gamma subunit; "beta-subunit" once,
  in Chen 1997's reference entry; Ga12, Gq present; Fig. 1 (p. 588) and Fig. 2 (p. 589) legends hold 10 nM, 120 s,
  50 nM, 4 nM; Fig. 3 legend (p. 590) chimeras; Fig. 4 legend (p. 591) C1b; "six" for the scan on p. 591; "20%" on
  p. 589 only; Supplemental Figs. 1-5 cited; Q24 and Q30 before the Introduction heading (the abstract); "(Diel" ends
  p. 587 and "et al., 2006)" opens p. 588 (record: "over the page break", right; log step 10: "falling on p. 588",
  loose). Pertussis named on pp. 588 and 589, in neither figure legend. Q13 also matches p. 587 with the text layer's
  "ª" for "©". "From there on" (record line 104) cites p. 588, which precedes the p. 589 sentence: noted.
- Step 8. Saved search file `pubmed_searches_2026-12-12.md`: 13 PMIDs for search 1 (lines 5-6), 4 for search 2
  (line 9), eight abstract entries (lines 13-27), "15:31" in the heading. Q41 and Q48 found as written; Q47 found once
  the file's subscript markup (`_i_`) is dropped.
- Step 9. Europe PMC REST, by `experiments/read_public_page.py` into `scratchpad/mech_n62/epmc1..5/` (no text
  printed): 15:45:17 UTC, 11 PMIDs (the table's ten and Dessauer 2017, 28255005), HTTP 200, all 11 found, first
  author, journal, volume, pages, year, DOI and PMCID all match the record. Q41, Q47 (subscript tags dropped), Q48 PASS
  against Europe PMC's abstracts (second rendering). 15:46:18 UTC, the nine DOIs: no answer (read false, no status;
  transient, not a refusal); repeated 15:48:31 UTC, HTTP 200, all nine resolve to the record's PMIDs. 15:47:22 UTC,
  the five PMCIDs: HTTP 200, all resolve to the record's PMIDs. 15:49:30 and 15:50:15 UTC, the paper's cited works
  named in the record without identifiers: Sunahara and Taussig 2002 (14993377), Diel 2006 (16275644), Duan 2010
  (20505140), Boran 2011 (21596131), Chen 1997 (9122261), Jiang 2012 as cited (Mol Immunol 54:14-22, Europe PMC year
  2013, 23178822): all exist. Jiang 2007 has PMC2526465, not in the record's table.
- Step 10. Repository pointers: MANIFEST.md with the PDF hash at
  `.claude/worktrees/fable-queue-1208/data/raw/supplied_papers/MANIFEST.md`; row 9.97's status cell holds Q49 (owed on
  Fable) and "From the owner: ... Jiang et al. 2013 (PMC3583495)" (the copies owed), as section 7 says. Licence note
  names Opus, 12 December 2026, PMID 23229509, no open licence. All section cross-references in the record point to
  sections that hold what is named. Next: write the report.
- Step 11. Report written (`adcy7_jiang2013_reading_2026-12-12.mech.md`). Finished about 15:53 UTC. Blocking: none.
  Non-blocking: six notes (report section 5) and four observations for the substance check (section 6). Nothing
  edited outside this report and this log; scratch files under `scratchpad/mech_n62/`; no commit.
