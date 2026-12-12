# Mechanical check of the block "Added 12 December 2026 (rounds 14 and 15, on Fable 5.2)": progress log

Opus 5.5 (`claude-opus-5-5`), 12 December 2026. Mechanical check under CLAUDE.md, "Models", item (3): works exist,
quotations are word for word in their saved source, references point where they say. Support is not judged.
Target: `clearing_enzyme_coverage_2026-12-08.md`, lines 571 to 1106 (the block's heading to the end of the file, as
read at worktree HEAD `c0821458` plus the working-tree change). Report: `clearing_enzyme_coverage_2026-12-08.mech.md`.

## Log

- Step 1. Read the block (lines 571-1106). Listed the items to check: works (PMIDs in 9.1, 9.2, 9.3, O4, 12.2, and
  the 54 rows of 12.4, with DOI and PMCID), quotations (section 3 licence sentences and "Content current as of"
  dates, the eMC terms in 9.2 and O4, two abstract phrases in 9.2, owner and rule quotations), and references (files,
  sections, decision ids, progress-log steps). Next: inventory files and saved pages.
- Step 2. Block integrity: each of the seven parts (record lines 582-587, 589-603, 605-638, 640-656, 658-784,
  786-935, 937-1106) is a verbatim slice of the in-place copy `scratchpad/fable_queue_1212/P5_pages/record_inplace_r15.md`
  (lines 3-8, 27-41, 46-79, 100-116, 459-585, 621-770, 772-941): all True (script `scratchpad/mech_p5_1212/a_slices.py`).
- Step 3. Works: 84 distinct PMIDs in the block; all 84 resolve in Europe PMC (lite records, SRC:MED; saved
  `scratchpad/mech_p5_1212/epmc/`, digest `epmc_lite.json`). Table 12.4: 54 rows (27 round 4, 27 round 6); first
  author, year, journal abbreviation, DOI and PMCID match the live Europe PMC record on all 54 (`c_table.py`). Against
  the saved copies named in the table: every file exists in `pages/`, its name is the first 16 hex of its SHA-256,
  holds the PMID's record with an abstract field, and DOI and PMCID match; the five without DOI, nine with PMCID,
  three reviews by pubType, three from 2025/2026 and all-MED claims of 12.4 match the saved records (`d_saved.py`).
  The 54 pages are pinned in the manifest, not in `pages_index.tsv` (which the block does not claim for them).
  Others: 17242628 is Michelson D 2007 (O7's "Michelson et al. 2007"); 23333322 is Zanger UM 2013, two authors;
  42392224 carries DOI 10.1055/a-2860-7861, 2026, no PMCID; 31183987 is a review. Next: the sweep responses for
  sections 9.2 and 9.3 and the batch-F PMIDs of 9.1.
- Step 4. CSV (`proposed_clears_rows.csv`, MD5 43716bfc...19230, matches section 0 and 12): 420 rows, 336 edges, 150
  medications with an edge, 38 enzymes, roles 141/126/69, n_sources 188/114/34, 17 `none`, 55 neither; single-source
  kinds 103/58/14/7/5 (3 B + 2 A)/1; single-source main 35, of which 18 with no paper; batch-10 edges 48, 47
  single-source, 8 main on one paper; 185 non-empty `fraction_or_size` cells among edges (`e_counts.py`). Medication
  column: two names not lower case, "Lumateperone" (9 rows) and "Lu" (7 rows, CID109966051, the v4 table's name).
  The v4 table holds 222 medications and names CID109966051 "Lu".
- Step 5. Lists of 9.1-9.3 (`f_lists.py`): 8 batch-F + 47 = the 55; the four label groups (9+3+23+12) partition the
  47; the sweep groups (30+15) are the 47 less hydroxybutyrate and rivastigmine, which are not in the sweep's MEDS; the
  sweep covers 53 of the 55; the 17 `none` names equal the CSV's; EMA documents: exactly the five named among the 55
  and the ten named among the 17. Family group: named family word and role match the CSV for all nine (naratriptan's
  cell reads "CYP ... isoform ... not named"). The twelve "no US label answered" are 404 in round 1 and both retries;
  the other 35 of the label groups had an openFDA answer.
- Step 6. Sweep responses (`g_sweep.py`): the 30 have hitCount 0 in each saved response; the 15 have hits; PMIDs
  8880082 and 11531003 (moclobemide), 28853295, 42855170, 9447478, 8209384, 11021358 (apomorphine, 1 hit) and
  31183987 (cabergoline, 1 hit) are in the named medication's saved response; the 13 batch-F PMIDs are in their
  medications' saved responses.
- Step 7. Quotations against saved pages (`h_quotes.py`, `h2.py`, `h3.py`; match flags only): openFDA terms sentence
  exact on 5ceb7c418afde982.html; on c55d7c77694ba4c4.html (the license page) the words match only case-insensitively,
  as the tail of a longer sentence (1 word of the quotation replaced by 8, "Unless" lower-case there). ChEMBL, FDA
  website policy, the three "Content current as of" dates, the PGx table title, CPIC licence sentence and the CPIC
  policy address: exact. The two FDA page titles: the pages read "... | ..." where the record has ": " (words
  otherwise exact). eMC terms: both parts around the ellipsis exact and in order; O4's fragment exact. Abstract
  phrases for PMIDs 8880082 and 9447478: exact. Next: owner and rule quotations; section and file references.
- Step 8. References, files: `literature_read.tsv` 68 works (12 with PMCID, 60 primary, 8 reviews, licence column
  present); round 4's 27 in it with the same DOIs; round 6's 27 not; 17242628 not; batch-F PMIDs not.
  `references_draft.bib` 7 entries = the seven PMIDs of 12.2 item 10; none of the 54 and none of batch F in it. Round-4
  SPEC tuples of `add_second_sources_round4.py` = the 27; PMID field of `curation_batch10_spec.txt` (48 rows) = the 27
  (two further PMIDs, 16832679 and 17256449, are in the spec's note field only). No batch-F medication or PMID in the
  spec, `curation_batch10.txt` or the CSV. 12.4 "Rows it is used on": every listed row exists and carries its PMID,
  but six round-4 works are cited on further CSV rows that 12.4 does not list (15483195, 11602525, 9023308, 23503455,
  8948091, 15319333; section 7's table lists those rows). `subgroup_symptoms_q4.csv` 23 rows. Committed table: 44 rows,
  23 edges, 22 medications with an edge, 4 edge enzymes; O10's thirteen are among its 21 False rows (by FDA gene);
  O9's six are committed edges. O1(b): the "Lu"/CYP2D6 row is `main` with n_sources 5 (label, FDA PGx table, EMA,
  ChEMBL, CPIC), not three. O5: the deprenyl/CYP2C19 row carries two papers (11602525, 12920164), not one. O2's five
  rows: CPIC-only, levels A, B, B, A, B, `contributing`. Clobazam/CYP3A4 row exists (main). O8 terms "Sleep
  disorder", "Feeling jittery" in the atomoxetine label extract; "central nervous system toxicity" on the PGx page;
  O5 "CYP2C9/19" in agomelatine's EMA sentences. Section 3 page files exist and are named by SHA-256 prefix; manifest
  addresses and 8 December read dates match for the licence pages and the eMC terms page; three eMC pages in the
  manifest (terms + two). Code and docs named exist (the graph entry-node module O6 names mentions `clears`; rebuild job has a fine
  stage; `docs/data_sources.md` rows openFDA labels and DailyMed). Decisions 9.34 (Health Canada monographs), 9.107
  (has a (c)), 9.117 (deutetrabenazine/tetrabenazine) found. Sheet Nos. 166 and 167: in
  `docs/records/2026-12/owner_question_sheet_2026-12-08.md` (G3 record questions 1 and 2, the waiver rule in general).
- Step 9. Progress log: filed copy begins with the scratch log byte for byte and continues with rounds 14 and 15.
  R7 step 3 holds the 13 batch-F PMIDs and the gene/role determinations of 9.1; R6-R7 lines hold 8880082, 11531003,
  28853295, 42855170, 9447478; R14 lines hold 8209384, 11021358, 31183987; rounds 8-13 each stopped on a switch to
  Opus 4.8; classifier stops logged in R7 step 3, R8 step 3, R13 step 4 and round 14's stop. Round 13's stop note
  lists sections 0, 9, 11, 12 and the bib entries as unwritten. R14 step 5 records the change to the head's opening
  paragraph, which neither 12.3 nor the head's round-14/15 bullet names. Next: CLAUDE.md references, then write the
  report.
- Step 10. Pages folder: 322 files = 161 saved pages + 161 `.json` sidecars; all 161 pages are named by the first 16
  hex of their SHA-256. `pages_index.tsv`: 677 rows for the external folder, each with time, status and SHA-256, all
  files present; 233 openFDA label addresses (222 plus retries). `build_rows.py` carries the round-8 comments on its
  glob and its author pattern; `add_rows_round6.py` states that it refuses a quotation not literally in the saved
  abstract. A reply of this check was then stopped by a safety classifier (model unchanged, Opus 5.5); the results
  above had already returned, nothing was lost, and no check was repeated. Next: write the report.
- Step 11. Report written: `clearing_enzyme_coverage_2026-12-08.mech.md` (no blocking finding; eleven non-blocking). Done.
