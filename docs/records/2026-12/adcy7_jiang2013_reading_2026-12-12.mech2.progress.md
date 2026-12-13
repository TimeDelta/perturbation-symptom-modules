# Progress log: mechanical check, round 2, of `adcy7_jiang2013_reading_2026-12-12.md`

On Opus 5.5 (`claude-opus-5-5`), 12 December 2026, under CLAUDE.md, "Models", item (3). Report beside this log:
`adcy7_jiang2013_reading_2026-12-12.mech2.md`. Work folder (outside git): `scratchpad/mech2_n62/` (the session
scratchpad, `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/`).
Checks (a) works exist, (b) quotations word for word, (c) references point where they say. No substance judged; no
source text printed to the transcript.

- Step 1. Read the record as it now stands (256 lines, 21189 bytes, modified 16:05 by the fix pass), its progress
  log, the round-1 mechanical check (`.mech.md`), the fix log (`.fix.progress.md`) and the recheck (`.recheck.md`).
  The fix replaced the last sentence of section 7's proposal paragraph (now lines 192-197). Round 2 rechecks the whole
  record, not only the changed lines. Next: confirm the saved copies by hash, extract the PDF afresh per page.
- Step 2. Hashes (SHA-256) of the saved copies match the record: the supplied PDF `57e01b78...e7e2`
  (`scratchpad/supplied_papers_1208/`), `jiang2013_raw.txt` `2cf386ef...5013`, `jiang2013_layout.txt` `842c37a2...d291`,
  `pubmed_searches_2026-12-12.md` `6181b446...fa086`. Fresh per-page `pdftotext` (default and `-raw`) of the PDF into
  `mech2_n62/text/p587.txt` to `p593.txt`; `pdfinfo`: 7 pages, title as the record gives it.
- Step 3. Quotation spans extracted by script (`mech2_n62/scripts/extract_quotes.py`, output `mech2_n62/quotes.json`):
  50 double-quoted spans, numbered Q1 to Q50 in the record's order. Q1 to Q48 are round 1's Q1 to Q48 in the same
  places; Q49 (line 196) is new, from the fix; Q50 (line 211) is round 1's Q49.
- Step 4. (a) PubMed connector, ID converter, 11:08 (connector's clock): every PMID, DOI and PMCID in the record's
  section 8 table converts to the same triple the table gives, for the seven works PMC holds (Jiang 2013, Jiang 2008,
  Jiang 2007, Fan 2009, Jung 2019, Qualls-Creekmore 2017; DOI and PMCID inputs both resolve back to the PMID). For
  Jiang 2007 the converter also returns PMC2526465, which the table omits (as round 1 noted). The converter holds
  only PMC-indexed works, so for Yoshimura 1996, Asbóth 2001, Ostrom 2003 and Yan 2001 it returns the input alone.
  Next: Europe PMC (lite, no abstracts) for those four and for journal, volume, pages and year of all ten.
- Step 5. (a) Europe PMC REST, `resultType=lite` (no abstracts), saved by `experiments/read_public_page.py`:
  `mech2_n62/epmc/a/14f22db76d03d7c0.txt` (16:09:00 UTC, HTTP 200, 17 PMIDs: the ten of section 8 and the seven
  works named without identifiers, PMIDs as round 1 found them in the paper's reference list and `docs/references.bib`)
  and `mech2_n62/epmc/b/b99bb1e1a11a39a4.txt` (16:09:28 UTC, HTTP 200, DOI query for Asbóth 2001, Ostrom 2003,
  Yan 2001 and Jiang 2007: each resolves to the record's PMID). All 17 found; first author, journal, volume, pages and
  year match the record's table for the ten. Jiang 2013: authors "Jiang LI, Wang JE, Sternweis PC", title equals Q10
  (case and punctuation folded), 83(3):587-593; the PDF header gives March 2013 and the DOI. Europe PMC also gives
  Yoshimura 1996 a DOI (10.1016/s0026-895x(25)09152-7); the record gives none, which omits but does not misstate.
  Reference list of the 2013 paper by script on fresh pages 592-593: 26 entries with a year in parentheses, as the
  record says; Sunahara 2002, Diel 2006, Duan 2010, Boran 2011, Chen 1997, Jiang 2012, 2008 and 2007 all present.
- Step 6. (b) Quotation script `mech2_n62/scripts/check_quotes.py`, results `mech2_n62/quote_results.json`.
  49 of 50 PASS against the saved source at the cited place. Q8 needs the row's `**` markers dropped (markup);
  Q14 needs the en dash folded (line-end artefact, as round 1 found). **Q47 (line 171, Jung et al. 2019) FAILS against
  the saved search file** (round 1: the file writes the subscript as `_i_`). Next: second rendering of the three
  abstracts (Europe PMC, `resultType=core`), compared by script.
- Step 7. (b) Second rendering of three abstracts: Europe PMC `resultType=core`, `mech2_n62/epmc/c/fb6d3af0c538ec72.txt`
  (16:11:03 UTC, HTTP 200), compared by `mech2_n62/scripts/check_abstracts.py`. Q41 (Asbóth 2001) and Q48 (Fan 2009)
  match as served. Q47 (Jung 2019) matches once Europe PMC's `<sub>` tags are dropped (the subscript i of G alpha i);
  the saved search file holds the same words with the subscript written `_i_`. Q47: PASS on the second rendering, the
  difference being markup only. Q13 also matches PDF p. 587 once the text layer's U+00AA is read as the copyright sign.
- Step 8. (c) Into the paper, by script on the fresh pages: Fig. 1 legend (p. 588) and Fig. 2 legend (p. 589) hold
  10 nM, 50 nM, 4 nM, 120 s, ISO, C5a and S1P; Fig. 3 legend (p. 590) concerns chimeras; Fig. 4 legend (p. 591)
  concerns C1b and replacement mutants; "six" residues on p. 591. "20%" on p. 589 only. Grk2 and "PH domain" once
  each, p. 587, after the Introduction heading. Pertussis named on pp. 588 and 589. Supplemental Figs. 1 to 5 all
  cited (1 on p. 588; 2 on pp. 589 and 591; 3 on p. 590; 4 on pp. 591-592; 5 on p. 592), and the topic words near
  each fit the record's list (Gα13 protein, expression, chimeras, mutants, C1a). The citation after Q36: p. 587's
  sentence ends "(Diel" and p. 588's text opens "et al., 2006)". No numbered G beta or G gamma subunit in the text
  layer; "beta-subunit" once, p. 592, after the References heading, inside the Chen 1997 entry (raw text line 517,
  heading at 513). Gq, Gs, Gi, G13, Gα13, Gα12 all present.
- Step 9. (c) Into the repository: row 9.97 is line 217 of `docs/open_decisions.md` (four pipes: id, text, status).
  Q4 and Q5 in the text cell under "Ruled 7 December 2026", inside the session's statement of the ruling, the owner's
  own words being "D25 only if they can be sourced" and "i lean toward transfected-only not counting as sourced here"
  (round 1's note 1, still there). Q8 in the text cell under "Added 8 December 2026, later". Q49: three hits in the
  text cell, the third inside "AC4 is the one member of the class ... left with no edge". Q50 in the status cell
  (third cell), in its "On Fable:" list; the same cell's "From the owner:" list names Jiang et al. 2013 (PMC3583495).
  No. 63's ruling (cell-free test, purified named protein; transfected intact cells alone not) is in the row.
  Filed answer: No. 62 spans lines 619-686, its "### 4. Confidence, and what would change the answer" lines 668-673
  holds Q9 (670) and Q3 (672). Cyclase record: line 264 (AC7, Jiang 2008, PH domain, transfected), 265 (Jiang 2007,
  RAW 264.7), 267 (Yoshimura 1996, PMID 8700117, HEK 293, Gβ1 and Gγ2 cotransfected), 319-321 (PubMed, Dessauer 2017's
  list, Consensus, Jiang 2008's list), 324 (Diel's citation traced to Yoshimura 1996); the log's 318-350 and 415-436
  open on AC7 bullets and the AC7 options. CLAUDE.md (worktree copy identical to the main checkout's): Q6 line 56, Q7
  line 57 (with "8 December 2026" and "No. 61"), Q46 line 126. Licence note: Opus 5.5, 12 December 2026, "No open
  licence", ASPET. The main checkout's `data/raw/supplied_papers/` does not exist; the `fable-queue-1208` and
  `record-answers-1208` copies have the record's hash, as does the `fable-queue-1208` MANIFEST. Saved search file: one
  heading, "about 15:31 UTC"; search 1 lists 13 PMIDs (lines 5-6), search 2 lists 4 (line 9); eight abstract entries,
  none of their PMIDs in the two filed records; the six works the record cites from it are among them. The pass's
  `check_quotes2.py` holds 23 quotations, as log step 10 says.
  Next: the record's internal section pointers and section 8's "used for" column.
- Step 10. (c) Within the record: every "section N" pointer (lines 5, 23, 194, 213, 219-230, 249) and "progress log"
  pointer (lines 4, 244, 254) lands on the section or step that holds what it names. Section 8's "used for" column is
  incomplete for Yoshimura 1996 (also sections 4, line 124, and 7, lines 187-188 and 195-196) and Jiang 2008 (also
  section 6, lines 159 and 177); not wrong. Line 243 says "One transient failure" where the log has two HTTP 500
  answers to one address. Abstract/introduction placement (reading order): Q24 and Q30 before the Introduction
  heading, Q31, Q33, Q35, Q36 after. Changes since round 1, by comparing round 1's `mech_n62/quotes.json` with this
  round's: only Q49 inserted at line 196; everything after line 197 shifted by 4 lines; no other quotation or line
  changed.
- Step 11. Report written: `adcy7_jiang2013_reading_2026-12-12.mech2.md`. Result: no blocking finding; eight
  non-blocking notes (four carried from round 1 and not in the fix's brief). Nothing edited but the report and this
  log; no commit. Finished 12 December 2026.
