# Mechanical check round 3: progress log

Record: `docs/records/2026-12/saturation_km_class_and_binding_steps_2026-12-12.md` (73,731 bytes, mtime 2026-12-12 19:59).
Pass: Opus 5.5, mechanical check (CLAUDE.md "Models", item (3)). Started 2026-12-12.
Scope: (a) cited works exist; (b) quotations word for word in saved source or second rendering; (c) line, section, page,
table and file references point where they say. Support is not judged.

## Log

1. Started. Listed the record's directory: the record, its progress log, `.check`, `.recheck`, `.mech`, `.mech2`,
   `.fix.progress`, `.fix2.progress`, and three scripts with outputs (`_collectri_mutual_repression`,
   `_derivation_checks`, `_e_error`). Next: read the record, mech2 report and fix2 progress.
2. Read the record (667 lines, 73,731 bytes, sha256 f21c4c0a...), round 2 (`...mech2.md`), its log, and the second
   correction's log (`...fix2.progress.md`). The first 65,174 bytes of the record are byte-identical to the copy the
   second correction took before it changed anything (`scratchpad/satc_record_before_fix2.md`, 65,174 bytes, the size
   round 2 checked). So lines 1-570 are what round 2 checked; the change is section 10 (lines 572-667), appended.
   Next: re-confirm saved sources and rerun round 2's quotation comparer on lines 1-570; then section 10.
3. Saved sources, re-confirmed (tools in `scratchpad/satc_mech3_tools/`): in `SAT-C_pages/` the nine with sidecars
   hash to sidecar and name; the three without sidecars hash as in rounds 1 and 2 (excerpts file f5ecb3c720bd5b0f...,
   Bennett excerpt 7543e80d5bf4f684..., Sulzer connector output 93a9a42f4e4fcc64...). In `SAT-C_fix2_pages/` all 11
   pages hash to their sidecars and names. Round 1's second-rendering pages (`satc_mech_pages/`) hash to sidecars.
   Texts rebuilt with round 1's `build_texts.py`: the 148 files byte-identical to round 2's; the BioC, OpenAlex and
   Veitia renderings reproduce (BioC as passage texts joined by newline, no tag stripping).
4. Quotations 1-51 (lines 1-570): `extract_quotes.py` on the current record gives 73 fragments, all closed; the
   first 51 are identical to round 2's. Round 2's comparer rerun: the 46 source quotations all in their saved source,
   42 exact and Q6, Q8, Q12, Q36 typographic only, as round 2 found; second renderings as round 2 found. Next: Q47
   and Q48 against the repository; then the 22 new fragments of section 10 (Q52-Q73).
5. Section 10's 22 fragments (Q52-Q73) and Q47/Q48, compared by `check_quotes3.py` (verdicts only). All 22 are
   word for word where the record cites them: Q53 (Borger's abstract) exact in the excerpts file, round 1's Europe PMC
   abstract, the new Europe PMC core record `d6e8e946` and the J-STAGE article page `648ffaea`; Q54 and Q73 (Kroll)
   exact on line 78 of `SAT-C_text/65a1dbc2674b09b9.plain.txt` and in the saved XML; Q58-Q60, Q62-Q68 exact in the
   J-STAGE, jsbi.org and Europe PMC pages named; Q61 "Program Committee" is on the Preface page `57353d83` (three
   times) and not on the contents page `52bded21`, which carries the three names only; Q52, Q55-Q57, Q69-Q72 are the
   record's own phrases and are at the lines named (534, 98, 102, and above line 571). Q59 "PEER REVIEWED" is absent
   from Borger's article page, as 10.2 says. Q47 exact in row 9.167 (line 277); Q48 still not word for word (C4).
6. Identifiers. PubMed converter (15:03 response time): 20 PMIDs and 20 PMCIDs resolve as in round 2, PMID, PMCID and
   DOI agreeing with section 8. PubMed metadata for 10 PMIDs (the tool returned abstracts with them). Europe PMC lite
   search through `experiments/read_public_page.py` (`satc_mech3_pages/e2c6969cce995506.txt` 20:03:43 UTC, 20 of 20
   PMIDs; `d5927bb5845d0bff.txt` 20:04:03 UTC, 7 records for 10 DOIs): titles, years, volumes and first pages agree
   with section 8, apart from Mortensen's year (C7) and the fields section 8 does not give. The two new DOIs
   (10.11234/gi1990.17.80, .v) are in neither PubMed's converter nor Europe PMC (whose Borger record carries no DOI),
   and Crossref answered 404 for both (20:04:52, 20:04:55 UTC). Second route: doi.org's handle service resolves both
   to the J-STAGE article pages (`19a63a36477e224f.txt`, `e05f8f7e2a87e274.txt`); the registration agency is JaLC
   (`27d58bba8bc1dcbe.txt`), whose records (`43d41b529e6cd011.txt`, `d37dbef59005c4ae.txt`) give Borger, Liebermeister,
   Klipp, Genome Informatics 17(1):80-87, 2006, and the Preface, 17(1):v, by De Lisi, Kanehisa, Heinrich. Europe PMC's
   Borger record lists four publication types, not three: it also gives "Research Support, Non-U.S. Gov't".
   Next: the factual pointers of 10.2 on the saved pages; line references of section 10.
7. Pointers of 10.2 on the saved pages (`check_10_2.py`, counts and booleans only): print ISSN 0919-9454 and the
   society's name on the J-STAGE home and "About" pages; "PEER REVIEWED" once on each, within 100 characters of the
   title, and not on Borger's article page; the volume 25 preface (2011) on the issue list page; the 17(1) contents
   page holds 24 distinct article DOIs and paths, the first 17_1_3 and the last 17_1_v (the Preface), Borger's at
   80-87, De Lisi, Kanehisa and Heinrich named, "IBSB2006" once; the GIW page's "vol.17-01 / -02" follows "GIW 2006";
   Crossref's search file holds 3 rows, none Borger's. On the three jsbi.org pages the Japanese word for peer review
   occurs once, in a passage identical on all three, 25 characters after "Bioinformatics Review" (the society's other
   title); nothing found that contradicts "say nothing on the series' refereeing" (substance not judged).
8. Line references of section 10, by script: every line the 10.1 table names (28, 102-103, 118, 124, 145, 155, 197,
   466, 476; 82 and 98 for the 1.16) carries the figure; 534 is Borger's section 8 row; 102 holds "review status not
   determined"; item 10 of section 6 is line 449. Not named in the 10.1 table though they use the 1.01 or its
   10-fold: lines 33, 37, 123, 158, 161-162 (all inside sections 10.3 names). Nothing in sections 4-5 uses it, as 10.3
   says. Arithmetic: 1.01^2 = 1.0201; 0.89/0.70 = 1.27, 1.01/0.70 = 1.44; sqrt(1.38) = 1.17.
9. Repository and scripts: no file the record cites changed since 19:00 UTC (git log, git diff HEAD, mtimes), so round
   2's code, decision-row and data references for lines 1-570 stand. Reran `_e_error`, `_derivation_checks` and, with
   the main checkout's pinned CollecTRI file, `_collectri_mutual_repression`: all three byte-identical to their saved
   `.txt`. Round 2's N1-N4 and C1-C9 are all still in lines 1-570 (grep). The record as checked (sha256 f21c4c0a...)
   is the blob in HEAD f586855e (the session's snapshot of 20:01 UTC). A `...recheck2.md` pass is running beside it.
   Next: write the report.
10. Report written: `saturation_km_class_and_binding_steps_2026-12-12.mech3.md`. Round 2's B1 answered by section 10;
    no blocking finding; six new non-blocking (N5-N10: the 10.1 table's missing lines; Crossref does not hold the
    J-STAGE DOIs, JaLC does; a fourth Europe PMC publication type; three files beside the record listed nowhere;
    "Program Committee" on one of the two pages cited; superseded lines unmarked in place); round 2's N1-N4 and
    C1-C9 still present. Done; nothing else edited, no commit.
