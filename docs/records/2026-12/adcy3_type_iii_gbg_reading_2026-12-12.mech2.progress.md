# Progress log: mechanical check, round 2, of `adcy3_type_iii_gbg_reading_2026-12-12.md` (12 December 2026)

Opus 5.5 (claude-opus-5-5), CLAUDE.md "Models", item (3): (a) each cited work exists, (b) each quotation is word for
word in the saved source or a second rendering of it, (c) each line, section, page, table or file reference points
where it says. Substance is not judged here (Fable). Writes only this log and
`adcy3_type_iii_gbg_reading_2026-12-12.mech2.md`. Working files in the session scratchpad, `n59mech2/` (not in git).
No source text is printed to the transcript; quotations are compared by script and reported by place and pass/fail.

- Step 0 (16:17 UTC). Read the record as it now stands (410 lines, 45,390 bytes, SHA-256 526d2e07...a0ef52fa), its
  progress log, the fix log (B1 and B2 of the substance check), round 1 of the mechanical check (`.mech.md`, no
  blocking finding, nine non-blocking) and its log, and the recheck log (Fable, in progress). The record grew from
  307 to 410 lines after round 1, so every line number is re-mapped and every quotation is checked again, old and
  new. Pass folders found in the scratchpad: `fable_queue_1212/N59_pages/`, `N59_check_pages/`, `N59_fix_pages/`;
  round 1's tools in `n59mech/`. Next: build the round-2 quotation list from the record's current text.
- Step 1 (16:20 UTC). Extracted every double-quoted string of the record with its line (script
  `n59mech2/extract_quotes.py`; 190 strings). Located the sources: Taussig et al. 1994 is lines 1 to 60 of
  `N59_check_pages/consensus_full_text_taussig1994_and_taussig1995.txt` (header "chars 0 to 39,225 of 48,461"), the
  1995 rendering follows from line 61 and is also `N59_check_pages/taussig1995_consensus.txt` (header "chars 0 to
  25,999 of 25,999"). SHA-256 of the three files section 7 hashes: 7b9d29fb...53d96430, 100f0d5e...8b486a78,
  cfb71c00...c2d49fbd, each as the record gives (pass). The fix's `n59fix/apply1.py` holds the record's first
  wording as its old strings (used for the two dated-history quotations at lines 125 and 160). Slip of this check:
  a header-finding command printed five short lines (each cut at 140 characters) of the 1994 and 1995 renderings
  to the transcript; the later commands print only ids, line numbers and results.
- Step 2 (16:24 UTC). Sunahara page images: all eight PNGs match `sunahara_png_sha256.txt`. Row 9.97 (`docs/open_decisions.md`
  line 217 of this worktree) is byte-identical to round 1's copy (`n59mech/src/row997.txt`); CLAUDE.md, the cyclase
  record, the No. 59 answer, the Dessauer 2017 record and `docs/references.bib` are unmodified in the worktree. PubMed
  connector ID converter: the eight PMIDs asked give no DOI or PMCID (pre-PMC works), so identifiers resolved through
  Europe PMC REST (project reader, paced; one 503 retried after 15 s; saved `n59mech2/pages/e48911c906c10ce9.txt`
  PMIDs, `a6f259b7ff9cfa87.txt` PMCIDs; results `n59mech2/ids_results.txt`). All 26 PMIDs and 17 PMCIDs resolve, and
  all 13 DOIs of the record are the DOIs Europe PMC gives on those PMID records (the DOI-only search answered 502 and
  was not repeated). New in this round and passing: Taussig, Tang, Hepler and Gilman 1994, J Biol Chem 269(8):6093-6100
  (8119955, doi 10.1016/s0021-9258(17)37574-9); Taussig and Gilman 1995, 270(1):1-4 (7814360, doi 10.1074/jbc.270.1.1,
  Europe PMC licence "cc by"); Taussig, Quarmby and Gilman 1993, 268(1):9-12 (8416978, doi 10.1016/s0021-9258(18)54106-5);
  Iñiguez-Lluhi, Simon, Robishaw and Gilman 1992, 267(32):23409-23417 (1429682, doi 10.1016/s0021-9258(18)50106-x); Tang
  and Gilman 1992, Cell 70(6):869-872 (1525824, doi 10.1016/0092-8674(92)90236-6); Iyengar 1993, FASEB J 7(9):768-775.
  Europe PMC's inEPMC flag is N for 8119955 and 7814360 (the record's "Europe PMC holds no full text of either").
  Next: Europe PMC reference list of 8119955 (second rendering for reference numbers 9, 19, 21) and a retry of the
  Boran et al. 2011 fullTextXML.
- Step 3 (16:29 UTC). Europe PMC reference lists fetched (documented API, project reader): MED/8119955/references
  (`n59mech2/pages/a174acd8fd4ad763.txt`, 50 references) and MED/7814360/references (`0bbc1e912ab054d7.txt`, 54). For
  Taussig et al. 1994: position 9 Gao and Gilman 1991 (PNAS 88:10178), 19 Tang, Krupinski and Gilman 1991 (J Biol Chem
  266:8595), 21 Tang and Gilman 1991 (Science 254:1500), 23 Taussig, Iñiguez-Lluhi and Gilman 1993 (Science 261:218),
  31 Sternweis and Robishaw 1984. Crossref's deposit in the fix's saved record (`N59_fix_pages/5b3fd312fa73eda1.txt`,
  50 references, keys `_bib9`, `_bib19`, `_bib21`, `_bib23`, `_bib31`) gives the same five, so the record's reading of
  (9, 19, 21), (19,21,23) and (31) is confirmed by two renderings other than the fix's typed excerpt (pass). For
  Taussig and Gilman 1995, Europe PMC's list puts Tang and Gilman 1991 at 25 and Gao and Gilman 1991 at 10 (consistent
  with the record's "(25)" as Tang and Gilman). Licence entries in the saved Crossref records, all as the record gives
  them: 10.1074/jbc.270.1.1 vor CC BY 4.0 start 2020-11-10; 10.1016/s0021-9258(17)37574-9 2020-10-24 (in both
  `5b3fd312fa73eda1.txt` and the search `433ba311c3ec2f6c.txt`); 10.1016/s0021-9258(18)54106-5 2020-10-14
  (`863e33cdeb41324b.txt`); 10.1016/s0021-9258(18)50106-x 2020-11-04 (`36dcaeeac8f7f65c.txt`); Tang and Gilman 1992
  (Cell) a tdm entry only (`433ba311c3ec2f6c.txt`). OpenAlex for 10.1074/jbc.270.1.1 (`8c85bf84f80fb840.txt`): is_oa
  true, licence cc-by; Europe PMC (`fc8b323ed3a07ab3.txt`): "cc by" (pass). Boran et al. 2011 fullTextXML
  (PMC3115457) retried: 500 at 16:24:32, 16:25:14, 16:26:34, 16:27:53 (transient; still not served). Next: the
  quotation checker.
- Step 4 (16:36 UTC). Quotation checker `n59mech2/tools/check2.py`, list `tools/quotes2.py` (140 entries, each
  first found in the record's own text; results `n59mech2/round2_results.tsv`). It adds to round 1's normalisation
  the OCR's "›" line-break mark, and a MARKS result: every word literal except Greek-letter, subscript and roman-numeral
  tokens, each allowed at most five characters, the characters matched printed (they are OCR marks only).
  Results. Taussig et al. 1994 (lines 177-181, 201, 238, 240, 247-248, 264-265): all pass, five EXACT and the rest MARKS
  with marks "P y", "Py", "by", "G,,", "GB,", "I1", "I11", "11", "Ca2+" (the record's list says "among other marks";
  "11" for II is one such). Taussig and Gilman 1995 (lines 103-104, 115, 182-184, 240, 265-266): all pass, J95.3
  EXACT, the rest MARKS with "(31'", "(3y", "{3y". Every OCR mark the record lists at lines 171-172 is in at least one
  rendering. Sunahara 1996: every quotation is identical to, or a substring of, one round 1 confirmed on the page
  image, and the images are unchanged; p. 468 viewed again for the new cell quotations ("All", "not ACII", "not ACII,
  V, VI", "not ACV, VI" twice, "ACII, IV", "ACIII requires Gsα or forskolin"): all as on the page (pass). Row 9.97,
  CLAUDE.md, cyclase record, No. 59 answer, Dessauer 2017 record, Diel excerpts, Gao and Gilman excerpt, Tang and
  Gilman abstract file, OpenAlex, N62 licence record, BioC "no result" page, Europe PMC "cc by", Europe PMC query
  addresses for (i), (iii) and the two index queries: all EXACT. The two dated-history quotations (line 125 "none
  found in any text that could be read"; line 160 "Not tried at all, as closed journals of 1992 to 1995 with no PMC
  copy") are EXACT in the old strings of the fix's `n59fix/apply1.py`.
  Not word for word: (1) line 135, the Consensus query quoted as "βγ had no effect on type III (Tang and Gilman 1991)";
  the saved search (`consensus_search_2_no_effect_type_III.txt`, its Consensus link) holds the query "βγ subunits had
  no effect on type III adenylyl cyclase (Tang and Gilman 1991)" (two omissions, no ellipsis). (2) line 144,
  Khanppnavar et al. 2024: the ")" after "AC8" still dropped (round 1 item 1, not fixed). (3) line 143, Boran et al.
  2011: words EXACT in BioC, "[6-12]" and "[12-15]" still in no saved rendering (round 1 item 2). (4) line 398, "Tang
  and Gilman 1991 read": in no file of `docs/` but this record, and not in row 9.97 (the ruling's words are "until
  the 1991 test of type III is read"). Unsaved replies: line 146 "PMC sent no full text for PMC1993906" (the
  connector's wording "PMC sent no full text for PMC<id>" is in the check's saved connector reply for another
  article) and line 195, the Consensus answer for the two 1992-1993 papers (only in the check report and fix log).
  Next: references of section 0 to 9, then the report.
- Step 5 (16:40 UTC). References. Every file the record names in backticks exists (script over the record; the
  `N59_pages`, `N59_check_pages` and `N59_fix_pages` files, the progress, check and fix files beside the record,
  `experiments/read_public_page.py`, the Dessauer 2017 record, `docs/references.bib`); `data/raw/supplied_papers/` is
  absent from the main checkout, as section 0 says. Sunahara PDF hashes to a11ceaf5...3368b4c. The seven saved
  records of the check and fix folders the record leans on: every `.json` sidecar's SHA-256 matches its file.
  Bibliography: `sunahara1996complexity` (6443), `sadana2009physiological` (16984), `tang1991type` (20888),
  `taussig1994bidirectional` (6528; note: read in full from the owner's PDF, 26 October 2026), `taussig1993regulation`
  (25463; ABSTRACT ONLY, Crossref vor CC BY 4.0 from 14 October 2020), `iniguezlluhi1992g` (25382; ABSTRACT ONLY;
  its note also holds the vor CC BY 4.0 entry, from 4 November 2020); no entry holds 7814360 or 10.1074/jbc.270.1.1
  (pass). Slip of this check: the command that located the licence wording in the two notes printed about 250
  characters before it, which for `iniguezlluhi1992g` included one sentence of the abstract quoted in that note.
  `B1` and `B2` are in the substance check (lines 34 and 62). "Row 9.97's moved text" is
  `docs/records/2026-12/decision_9_97_text_moved_2026-12-08.md`, which row 9.97 names and which names the owner's PDF of
  Taussig et al. 1994. No PDF of Taussig et al. 1994 or 1995 is on this disk (find under /home/user and the
  scratchpad). Renderings: the 1994 text starts mid-sentence with no abstract in its first 3,000 characters; the 1995
  text has no reference-list heading; the III-like tokens with "type" before them number 2 in the 1994 rendering
  (offsets 1088 and 25326, both near "calmodulin") and 4 sentences in the 1995 one, as the record's "two sentences ...
  four" says. Pointer at line 59, "(Taussig et al. 1994 tests types I, II, V and VI; section 2)": section 2 states
  no such list (it gives the type I, II and V baculoviruses only, line 179); the first wording cited "(its abstract)"
  (old string in `n59fix/apply1.py`). Section 7 does not list the check's `8c85bf84f80fb840.txt` (OpenAlex) and
  `fc8b323ed3a07ab3.txt` (Europe PMC "cc by"), the files behind section 6's "by the check" values. Round 1's nine
  non-blocking items: all nine still stand in the record (lines 144, 143, 141, 354, 146/373-377, 76-78/348, section 7,
  217, and the copies outside git). The record (SHA-256 526d2e07...) and its log were unchanged from step 0 to here.
  Next: write the report.
- Step 6 (16:47 UTC). No PDF of Dessauer et al. 2017 on this disk either (find), as line 155 says. Report written:
  `adcy3_type_iii_gbg_reading_2026-12-12.mech2.md`. Blocking: one (line 135, the second Consensus query quoted
  without "subunits" and "adenylyl cyclase"). Non-blocking: six new (N1 line 59-60 pointer to section 2 that states no
  list of types; N2 line 398 "Tang and Gilman 1991 read" in no file but the record; N3 Boran fullTextXML still 500;
  N4 line 195 Consensus answer unsaved and not marked so; N5 section 7 omits the check's OpenAlex and Europe PMC
  records behind section 6's "by the check"; N6 line 336 omits that `iniguezlluhi1992g` also records its entry) and
  round 1's nine, all still standing. Nothing edited outside this report and this log. Check finished.
