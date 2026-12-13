# Mechanical check of the block "Added 12 December 2026 (rounds 14 and 15, on Fable 5.2)" of `clearing_enzyme_coverage_2026-12-08.md`

**Class: check record. Opus 5.5 (`claude-opus-5-5`), 12 December 2026.** Mechanical work under CLAUDE.md, "Models",
item (3): whether each cited work exists, whether each quotation is word for word in its saved source, and whether each
line, section, page, table or file reference points where it says. **Support is not judged** (whether a source bears
out what it is cited for stays with a Fable pass). Target: lines 571 to 1106 of the record in the worktree
`fable-queue-1212` (HEAD `c0821458` plus the working-tree change). Progress log:
`clearing_enzyme_coverage_2026-12-08.mech.progress.md`. Scripts and saved Europe PMC responses: scratchpad
`mech_p5_1212/`. Quotations were compared by script after whitespace normalisation; only match flags were printed.

## 1. Result

**No blocking finding.** All 84 PubMed ids cited in the block resolve; every quotation is found in its saved source
(two with a difference of case or punctuation, items 5 and 6 below); every section, file, decision, sheet and
progress-log reference resolves. Eleven non-blocking findings follow, four of them statements about the folder's own
files that the files do not bear out (items 1 to 4). The record is append-only, so each would be corrected by a dated
addition.

## 2. Non-blocking findings

1. **O1 (b) gives the wrong number of source kinds.** It says vortioxetine's CYP2D6 edge is already in the rows as
   "(`main`, three kinds of source)". In `proposed_clears_rows.csv` the row (medication "Lu", CID109966051) is `main`
   with `n_sources` 5: FDA label, FDA Table of Pharmacogenetic Associations, EMA product information, ChEMBL
   (literature-referenced) and CPIC level A.
2. **O5 says the deprenyl row rests on one paper, and the CSV row carries two.** O5 says deprenyl with CYP2C19 "is in
   the CSV as `contributing` on that paper alone". The row is `contributing` with one kind of source (primary
   literature) and two papers: PMIDs 11602525 (Hidestrand et al. 2001) and 12920164 (Salonen et al. 2003).
   Section 7's table lists both works on that row.
3. **12.2 item 11 is not borne out by the CSV.** It says "Lumateperone" is capitalised "where every other name is
   lower case". The medication column holds two names that are not lower case: "Lumateperone" (9 rows) and "Lu"
   (7 rows, CID109966051). "Lu" is the v4 medication table's own name for it, as O1 and section 4 say.
4. **12.4's column "Rows it is used on" leaves out rows for six round-4 works.** Every listed row exists and carries
   its PMID, but the CSV also cites these six on rows the table does not list (section 7's table lists them):
   - 15483195 on clobazam/CYP2C19;
   - 11602525 on deprenyl/CYP2B6 and deprenyl/CYP2C19;
   - 9023308 on citalopram/CYP2C19;
   - 23503455 on donepezil/CYP2D6 and galantamine/CYP2D6;
   - 8948091 on diazepam/CYP2C19;
   - 15319333 on meperidine/CYP2B6.

   The column lists the rows of the round-4 specification tuple only.
5. **Section 3: the openFDA licence page does not hold "the same sentence".** On `5ceb7c418afde982.html` (terms) the
   quoted sentence is exact. On `c55d7c77694ba4c4.html` (license) its words match only case-insensitively. There they
   are the tail of a longer sentence: other words come before it, and "unless" is lower case.
6. **Section 3: the two FDA page titles use a different separator.** The record quotes them with ": " ("For Healthcare
   Professionals: ..." and "... Interactions: Table of Substrates, ..."). Both saved pages read " | " at that point.
   The words are otherwise exact.
7. **12.3 and the head's round-14/15 bullet do not name every change the rounds made.**
   - Neither names the change to the head's opening paragraph (the progress-log copy named beside the record). The
     progress log records that change in R14 step 5, and the block's own introduction lists it.
   - The bullet (record lines 598-603) does not name round 15's correction of the pointer in section 3's last row.
     12.3 and the cell itself do.
8. **O3 (c) and 12.4 disagree on PMC copies.** O3 (c), written in round 14, says "the batch-10 and batch-F papers were
   not checked for a PMC copy". 12.4, written in round 15, gives PMCIDs for five round-6 (batch-10) works: 20570945,
   40925219, 9431830, 36200172 and 12721102.
9. **Sheet Nos. 166 and 167 are cited without the sheet's path.** They are Nos. 166 and 167 of
   `docs/records/2026-12/owner_question_sheet_2026-12-08.md` (the same numbers in the scratch copy). Both come from
   the G3 record and ask the general waiver questions: whether waived work needs a Fable recheck, and whether a waiver
   covers a turn or a session. Neither names this record. The reference points where the block says, but a reader
   has to find the sheet.
10. **9.1 names only two of the rounds a classifier stopped.** It says the re-reading attempts of "rounds 8 and 13"
    were stopped by a safety classifier. The progress log also records a stop in round 14 (round 14's stop note), as
    12.2 item 1 says. 9.1 defers to section 12, so nothing is contradicted, but the two passages list different rounds.
11. **Not checked, outside this pass's scope:**
    - Section 3's count "33 rows name a study medication as a substrate", a count on a saved FDA page and not a
      reference;
    - whether each paper supports what it is cited for;
    - whether the 30 "no abstract" and 15 "no member named" readings of 9.2 are right; only their hit counts were
      checked.

## 3. What was checked and held

**Block integrity.** Each of the seven parts the introduction names is a verbatim, contiguous slice of the in-place
copy (scratchpad `fable_queue_1212/P5_pages/record_inplace_r15.md`).

| Part | Record lines | In-place copy lines |
|---|---|---|
| Head's opening paragraph | 582-587 | 3-8 |
| Waiver bullet and dated note | 589-603 | 27-41 |
| Section 0 | 605-638 | 46-79 |
| Section 3 | 640-656 | 100-116 |
| Section 9 | 658-784 | 459-585 |
| Section 11 | 786-935 | 621-770 |
| Section 12 | 937-1106 | 772-941 |

No non-blank line of the block is absent from the copy.

**Works.** All 84 distinct PMIDs resolve in Europe PMC (SRC:MED):

- the 13 of 9.1;
- the 6 of 9.2 and the 2 of 9.3;
- 42392224 in O4, with DOI 10.1055/a-2860-7861 and no PMCID, as stated;
- 23333322 (Zanger and Schwab, two authors);
- the seven of 12.2 item 10, where 17242628 is Michelson et al. 2007, the work O7 names;
- the 54 of 12.4.

For all 54 rows of 12.4, first author, "et al." form, year, journal abbreviation, DOI and PMCID agree with the live
Europe PMC record and with the saved copy named in the row. Each saved copy exists in `pages/`, is named by its SHA-256
prefix and holds the PMID's record with its abstract. The same records bear out 12.4's other claims:

- the five without a DOI;
- the nine with a PMCID;
- the three typed as reviews (12826984, 22014129, 9825084);
- the three from 2025 or 2026;
- all 54 in MEDLINE.

**The 54 works against the folder's files.**

- The round-4 PMIDs equal the SPEC tuples of `add_second_sources_round4.py` (27).
- The round-6 PMIDs equal the PMID field of `curation_batch10_spec.txt` (27 over 48 rows). Two further PMIDs,
  16832679 and 17256449, are in that file's note field only.
- All 54 are cited in the CSV.
- Round 4's 27 are in `literature_read.tsv` with the same DOIs. That file has 68 works, 12 with a PMCID, 60 primary and
  8 reviews, and a licence-field column.
- Round 6's 27 are not in `literature_read.tsv`, and none of the 54 is in `references_draft.bib`, which holds exactly
  the seven PMIDs 12.2 names.
- 17242628 and the 13 batch-F PMIDs are in neither file. They are also absent from 12.4, the spec,
  `curation_batch10.txt` and the CSV.

**Quotations (exact unless items 5 and 6 above say otherwise).**

Licence sentences and page details of section 3:

- the openFDA sentence on the terms page, under "Data Rights and Usage";
- the ChEMBL sentence, under "Data Licensing";
- the FDA website-policy sentence;
- "Content current as of" with 05/29/2026, 06/05/2023 and 09/10/2026 on the three FDA pages;
- the CPIC sentence, and the ClinPGx policy address in the same file.

In sections 9 and 11:

- the eMC terms in 9.2: both parts around the ellipsis, in order, on `a466b32d730ab876.html`; the manifest gives the
  stated address and an 8 December read;
- O4's fragment of the same terms;
- the abstract phrases for PMID 8880082 (moclobemide) and PMID 9447478 (thiothixene), in their saved sweep responses;
- "CYP2C9/19" in agomelatine's EMA sentences (O5);
- "Sleep disorder" and "Feeling jittery" in the atomoxetine label extract (O8);
- "central nervous system toxicity" on the saved pharmacogenetic page (O8);
- "Lu" as the v4 table's name for CID109966051 (O1).

Owner and rule quotations:

- "16 ok" and "Q4 source the symptoms" are in the P5 brief's quotation of the owner's answers, and "16 ok" also in the
  owner-answer wording file of 7 December;
- answer 14 is quoted there too;
- the old section-9 marker "Written on Opus 5.5 under the waiver (round 13)" is at record line 466;
- the old pointer "each paper's licence is on its row in section 10" is at record line 121;
- the replaced draft's EMA statement is at line 502.

**Counts the block takes from the CSV** (`proposed_clears_rows.csv`, MD5 `43716bfcacdccc8b2856ab41d8619230`, as
stated). All agree with the CSV:

- 420 rows and 336 edges, over 150 medications and 38 enzymes;
- roles 141 main, 126 contributing, 69 minor;
- edges by kinds of source: 188 on one, 114 on two, 34 on three or more;
- 17 medications with role `none` and 55 with neither an edge nor `none`;
- single-source edges by kind: 103 label, 58 literature, 14 ChEMBL, 7 EMA, 5 CPIC, 1 earlier label;
- 35 single-source main edges, 18 of them with no paper;
- 47 of batch 10's 48 edges on one kind of source, and 8 of its main edges on one paper;
- 185 non-empty `fraction_or_size` cells among the edges;
- O2's five CPIC-only rows (levels A, B, B, A, B, all `contributing`);
- clobazam/CYP3A4 present as `main`, and the roles O9 gives for clobazam, pimozide and brivaracetam.

**The medication lists of 9.1 to 9.3 against the files.**

- The 8 of 9.1 and the 47 of 9.2 make up the CSV's 55.
- The four label groups of 9.2 (9, 3, 23, 12) divide the 47. The twelve with no US label answered got a 404 in round
  1 and in both retries.
- The sweep groups (30 and 15) make up the 47 less hydroxybutyrate and rivastigmine, which are not in the sweep's
  list. The sweep covers 53 of the 55.
- The 30 have hitCount 0 in their saved responses. Pyridostigmine, apomorphine and cabergoline each have one hit,
  with the stated PMID.
- Each PMID 9.2 and 9.3 name is in that medication's saved response. The 13 batch-F PMIDs are in their medications'
  saved responses.
- The 17 `none` names equal the CSV's. The EMA documents in `ema_extract.jsonl` are exactly the five named among the
  55 and the ten named among the 17.
- The family words and roles of the nine family rows match the CSV.

**Other references.**

Sections:

- Sections 2, 4 to 8 and 10 hold what the block points to them for: the medication set and the 38 v5 medications;
  vortioxetine; the uniform method; the round-13 counts marked "(round 13, waiver)"; the ten level-C CPIC pairs; the
  68 works with 12 PMC copies; AGNP and Zanger; the 23 subgroup rows and Michelson; the six framings and the thirteen
  False rows.
- The "Waived pass" paragraph at the head quotes the waiver (12.3).

The committed clearing-enzyme table in `configs/`:

- 44 rows, 23 edges, 22 medications with an edge, 4 edge enzymes;
- O10's thirteen are among its False rows by FDA gene, and bupropion/CYP2D6 is the one other False CYP row;
- O9's six are committed edges.

Files:

- The v4 medication table holds 222 medications.
- The named code and documents exist: the graph entry-node module of O6 mentions `clears`; `scripts/rebuild_v5_job.sh`
  has a fine stage; `docs/data_sources.md` has the openFDA-label and DailyMed rows.
- `build_rows.py` carries the round-8 comments on its glob and its author pattern. `add_rows_round6.py` states that it
  refuses a quotation not literally in the saved abstract.
- Pages folder: 161 saved pages plus 161 `.json` sidecars, every page named by its SHA-256 prefix.
- `pages_index.tsv` indexes the external label and ChEMBL responses with time, status and SHA-256, and all those files
  are on disk.
- The manifest holds three eMC pages: the terms page and the two round-1 pages.

Decisions and the sheet:

- 9.34 names the Health Canada monographs.
- 9.107 has a (c) on metaboliser status, and pass P7 has only a filed progress log, no record.
- 9.117 enters deutetrabenazine as tetrabenazine.
- Sheet Nos. 166 and 167 exist (item 9).

Progress log:

- The filed log begins with the scratch log byte for byte.
- R7 step 3 holds the 13 batch-F PMIDs and the gene and role determinations of 9.1.
- The R6 and R7 lines hold the 9.2 PMIDs. Round 14's lines hold 8209384, 11021358 and 31183987.
- Rounds 8 to 13 each stopped on a switch to Opus 4.8. Classifier stops are logged in R7 step 3, R8 step 3, R13
  step 4 and round 14's stop.
- Round 13's stop note lists sections 0, 9, 11 and 12 and the bibliography entries as unwritten.
- Scratch `p5r15/works.py` exists.

## 4. Note on this check

One reply of this check was stopped by a safety classifier after its last inspection had returned (model unchanged,
Opus 5.5). Nothing was lost and nothing was repeated. No source text, abstract or label text was printed; nothing
outside this report and its progress log was written.
