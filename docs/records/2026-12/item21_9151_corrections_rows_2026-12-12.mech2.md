# Mechanical check, round 2: the R9151-ROWS record after the fix of B1 and B2

**Written 12 December 2026 on Opus 5.5 (`claude-opus-5-5`)**, as CLAUDE.md "Models" item (3) allows: the mechanical
part of a check after a Fable pass. Checked: `item21_9151_corrections_rows_2026-12-12.md` (the record as it now stands,
564 lines), its rows file `item21_9151_corrections_rows_2026-12-12_rows.csv`, its log
`item21_9151_corrections_rows_2026-12-12.progress.md`, and the quotations of the fix log
`item21_9151_corrections_rows_2026-12-12.fix.progress.md`. Three questions only: (a) does each cited work exist, (b) is
each quotation word for word in the saved source it is cited from, or in a second rendering of it, (c) does each line,
section, file, table or hash reference point where it says. **Whether a source supports what it is cited for was not
judged**; that is the substance check, on Fable. Round 1 (`item21_9151_corrections_rows_2026-12-12.mech.md`) checked
the record at 401 lines; this round checks the whole record again, with weight on what the fix added. Nothing was edited
but this report and its log, `item21_9151_corrections_rows_2026-12-12.mech2.progress.md`. Scripts and saved pages of
this round are in the scratch folder
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/mech2_r9151/`
(not in git).

**Verdict: two blocking findings, each a one-place slip in a reference; nothing else blocks.** Every PMID, DOI and PMCID
resolves to the work named. Every quotation the fix added (the six abstracts of section 4, the Kempson sentence on the
mouse clone, the answers' phrases in section 4.1, the first draft's wording in sections 4, 4.1 and 13) is word for word
in the pass's saved copy **and** in Europe PMC's rendering, so the "mechanical word-for-word round" that section 11 and
the fix log say is owed has now been made and found nothing. The dry run of section 5 was re-run on the rows file as it
now stands, on both paths, and reproduces.

## Findings

**Blocking** (each "a reference that points elsewhere"; the file or work itself is the right one):

- **B1. Section 2, line 70: the hash of `metabolites.tsv` is written `0b7509a3...1a96`; the file's SHA-256 ends `2a96`.**
  The held file (`data/raw/_held_copies_2026-12-04/Human-GEM_worktree_copy/model/metabolites.tsv` in the main checkout)
  is `0b7509a37fe4e92bea3d1cbf2d0e7f87183ecf7bda81173770fa4a1a1ee32a96`, equal in full to
  `PINNED_HUMAN_GEM_SHA256["metabolites.tsv"]` on `humangem-v211-ready` (module line 189). So the file read is the pinned
  one; the abbreviation has one wrong character and matches no file as written. Fix: `0b7509a3...2a96`. Round 1 passed
  this hash; it compared the prefix only. (The log, step 4, gives the prefix alone and is right.)
- **B2. Section 11, line 509: Borden et al. 1995 is "relied on for row 2, `source_1`; row 3, `source_2`", but row 3
  does not cite it in `source_2`.** Row 3 names it in its `note` ("Rasola 1995 and Borden et al. 1995, PMID 7861179,
  give betaine only as an inhibitor of GABA transport"); its `source_2` cites López-Corcuera 1992, Kempson 2014, Forlani
  2001, Moeckel 1997, Rasola 1995, UniProt P48065 and Reactome 352029. Fix: "row 2, `source_1`; row 3, note". Every
  other entry of section 11's "relied on for" column agrees with the rows file (table in (c)).

**Non-blocking:**

- **N1. "The introduction" of Völkl and Lang 2001 (section 4, line 222).** The quoted sentence ("Cl- may be transported
  ...") is in the abstract, its fourth sentence (offset 317 of 1,589 characters, the same in the pass's saved copy and in
  Europe PMC). The paper's introduction was not read (section 4 says the full texts are unread). "The abstract's opening"
  is exact. The recheck's point 2 says the same.
- **N2. López-Corcuera et al. 1992 has a DOI outside PubMed.** The record says "the PubMed record holds no DOI" (lines
  201 and 505). That holds: the pass's saved connector copy has none, the PubMed connector's search for the DOI returns
  no record and `convert_article_ids` returns none. Europe PMC's record for PMID 1517200 gives
  `10.1016/s0021-9258(19)37067-x` (J Biol Chem 267(25):17491-17493). For the bibliography entry owed (section 11), that
  DOI is there to be confirmed against Crossref.
- **N3. Round 1's N1 stands: four quotations match only after typographic normalisation.** Kempson 2014's body sentence
  (record lines 188-190, row 3 `note`, log line 82) is in the saved full text with superscript markup on the ions;
  Eskandari 2017's first sentence (record line 344, row 2 `note`, log lines 86-88) matches the connector copy and Europe
  PMC once the markup and a space before each comma are set aside. No word differs.
- **N4. Round 1's N2 stands: the connector's reply "PMC sent no full text for PMC125871" (record line 528, log line 63)
  and the three HTTP 500 answers from Europe PMC (record lines 529-531) left no saved record**, so they could not be
  checked against a copy. The three times agree between the record and the log (steps 8 and 16).
- **N5. Round 1's N3, N4 and N5 stand unchanged**: section 9 question 4's "four separate points" against the answer's
  three numbered points (the record's wording there is as it was); the log's step 3 quoting "PROPOSED, not ruled" where
  the cell reads "PROPOSED 2026-12-08, not ruled"; pull request 1177 not resolved (GitHub access to the upstream
  repository is not enabled for this session, `gh api` answered 403 again; no local clone holds it). The record's
  statements about 1177 rest on the 8 December record, whose line 1748 names it and whose line 1759 (cited by section
  4.1) lists the merges.
- **N6. Section 10 point 6 says the cobra path "was not run again" after the fix.** It has now been run, by this round,
  on the rows file as it stands: the result is section 5's cobra row, unchanged (see (c)). A statement of what the pass
  did, not a defect; the session may want to know the gap is closed.
- **N7. A detail carried from round 1:** section 8's "status cell 1,733" counts the space on each side of the cell; its
  text is 1,731 characters. The arithmetic of section 8 holds either way.

## (a) Cited works

Resolved through Europe PMC's REST service (`experiments/read_public_page.py`, one request at 2026-12-12T16:38:15Z for
all 29 PMIDs the record, log, rows and fix log name, `resultType=core`; saved `mech2_r9151/epmc/f5e704b3d772a6ec.txt`,
sha256 `f5e704b3...fcca`; hitCount 29). Printed by `tools/epmc_meta.py`, which prints identifiers and bibliographic
fields and no abstract. The two searches whose counts the record states were run again through the PubMed connector.

| work | PMID | DOI | PMCID | journal, volume, pages, year as Europe PMC holds them | result |
|---|---|---|---|---|---|
| Gomes and Soares-da-Silva 1999 | 10350540 | 10.1016/s0006-8993(99)01387-6 | none | Brain Res 829:143-150, 1999 | pass |
| Neels et al. 2008 | 18757434 | 10.1158/0008-5472.CAN-08-0095 | none | Cancer Res 68:7183-7190, 2008 | pass |
| Meier et al. 2002 | 11847106 | 10.1093/emboj/21.4.580 | PMC125871 | EMBO J 21:580-589, 2002 | pass |
| Simmons-Willis et al. 2002 | 12117417 | 10.1042/BJ20020841 | PMC1222880 | Biochem J 367:239-246, 2002 | pass |
| Babu et al. 2003 | 12930836 | 10.1074/jbc.M305221200 | none | J Biol Chem 278:43838-43845, 2003 | pass |
| Yamamoto and Newsholme 2000 | 10779700 | 10.1016/s0361-9230(99)00276-2 | none | Brain Res Bull 52:35-38, 2000 | pass |
| Rasola et al. 1995 | 7589472 | 10.1016/0014-5793(95)01052-g | none | FEBS Lett 373:229-233, 1995 | pass |
| Matskevitch et al. 1999 | 10358010 | 10.1074/jbc.274.24.16709 | none | J Biol Chem 274:16709-16716, 1999; 11 authors | pass |
| Kempson, Zhou and Danbolt 2014 | 24795654 | 10.3389/fphys.2014.00159 | PMC4006062 | Front Physiol 5:159, 2014; review | pass |
| López-Corcuera et al. 1992 (new) | 1517200 | none in the PubMed record (N2) | none | J Biol Chem 267:17491-17493, 1992 | pass |
| Forlani et al. 2001 (new) | 11336788 | 10.1016/s0167-4889(00)00144-0 | none | Biochim Biophys Acta 1538:172-180, 2001 | pass |
| Moeckel et al. 1997 (new) | 9039055 | 10.1152/ajprenal.1997.272.1.F100 | none | Am J Physiol 272:F100-6, 1997 | pass |
| Völkl and Lang 2001 (new) | 11374061 | 10.1007/s004240000503 | none | Pflugers Arch 442:136-140, 2001; erratum Pflugers Arch 442(1):141 in the record, as section 4 says | pass |
| Borden et al. 1995 (new) | 7861179 | 10.1046/j.1471-4159.1995.64030977.x | none | J Neurochem 64:977-984, 1995 | pass |
| Ruiz-Tachiquín et al. 2002 (new) | 12111824 | 10.1002/jnr.10258 | none | J Neurosci Res 69:125-132, 2002 | pass |
| Eskandari, Willford and Anderson 2017 | 28828607 | 10.1007/978-3-319-55769-4_5 | none | Adv Neurobiol 16:85-116, 2017; review | pass |
| Willford, Anderson, Spencer and Eskandari 2015 | 25824654 | 10.1007/s00232-015-9797-6 | none | J Membr Biol 248:795-810, 2015 | pass |
| Gadea and López-Colomé 2001 | 11241581 | 10.1002/jnr.1040 | none | J Neurosci Res 63:461-468, 2001; review | pass |
| the three further PMIDs inside the quoted UniProt sentence | 11557028, 12225859, 17896864 | - | - | each a record | pass |
| the eight abstracts read in section 12 (not relied on) | 27873492, 26182429, 15464040, 22071246, 9575900, 9186874, 8057281, 15452713 | - | - | each a record | pass |

Authors and affiliations stated in section 4, by token checks on Europe PMC's author lists (`tools/authors_affil.py`,
pass or fail only):

| statement | result |
|---|---|
| López-Corcuera 1992 at the Roche Institute of Molecular Biology, Nutley | pass |
| Forlani 2001 at the University of Insubria, Varese | pass |
| Matskevitch 1999 at the University of Tübingen, with H. M. Kwon, J. S. Handler and F. Lang | pass |
| H. M. Kwon an author of Moeckel 1997; F. Lang of Völkl and Lang 2001 | pass |
| López-Corcuera 1992 and Forlani 2001 share no author with Matskevitch 1999 (row 3 `source_2` says the same) | pass |

Searches, through the PubMed connector on 12 December 2026:

| search as the record gives it | record says | now | result |
|---|---|---|---|
| `(BGT-1 OR BGT1 OR "betaine/GABA transporter" OR SLC6A12) AND (stoichiometry OR "coupling ratio" OR "charge flux")` (section 6.1) | four records, PMIDs 28828607, 10358010, 11241581, 7589472 | 4, the same four | pass |
| `(BGT-1 OR BGT1 OR "betaine/GABA transporter" OR SLC6A12) AND betaine AND (uptake OR transport) AND human` (sections 4 and 12) | 85 records, 40 listed, 8 read | 85; the saved file lists 40 and the 8 read are among them | pass |

Other identifiers (UniProt entry versions, RHEA and ECO identifiers, Reactome 352029, P27799) were checked in round 1
and were not changed by the fix; the UniProt versions (Q01650 233, P48065 197, Q05940 213, P54219 203) were read again
from the saved files and agree. Pull request 1177: not resolved (N5).

## (b) Quotations

Compared by `tools/quotes2.py` (203 double-quoted strings from the record, the log, the fix log and the rows file,
each looked for in every saved source) and `tools/pieces.py` (the elided quotations piece by piece, and the ones whose
pairing a nested quotation mark shifted). Whitespace normalised first (strict); for what strict missed, superscript
markup, typographic quotes and dashes, and a space before a comma or bracket set aside (loose). The scripts print
places and source labels, never source text; results in `mech2_r9151/quote_results.tsv`.

Source labels: *conn8*, *conn6*, *connS* the pass's saved PubMed-connector copies in `R9151-ROWS_pages/` (8-PMID file,
6-PMID fix file, stoichiometry search file; sha256 recomputed, equal to the record's); *EPMC* this round's Europe PMC
rendering; *UniProt* the saved TSVs `7c25bffaffd62ca4.txt` and `7edc2e0966f4bdda.txt`; *Kempson* the saved full text
(sha256 `ebce2232...d0da`); *Reactome* the held export (sha256 `9f6c17cf...b66e`); *before* the fix pass's copies of the
first draft (`R9151_fix/record_before.md`, `rows_before.csv`); *answers* `answers_item21_sheet_10_to_23_2026-12-08.md`.

The record:

| place (line) | quoted from | cited copy | second rendering | result |
|---|---|---|---|---|
| 21 | the owner, as row 9.151 quotes them | row 9.151 | owner question sheet | pass |
| 62 | the reader's refusal message | branch module line 340 | - | pass |
| 99-102 (three) | Gomes 1999 | conn8 | EPMC | pass |
| 104 | Neels 2008 | conn8 | EPMC | pass |
| 108-110 (two) | Meier 2002 | conn8 | EPMC | pass |
| 112-113 | Simmons-Willis 2002 | conn8 | EPMC | pass |
| 116-118 | UniProt Q01650 | UniProt `7c25...` | - | pass |
| 129-131 (two) | Babu 2003 | conn8 | EPMC | pass |
| 137-139 (three) | Yamamoto 2000 | conn8 | EPMC | pass |
| 142 | CLAUDE.md | CLAUDE.md | - | pass |
| 164-166 | Rasola 1995 | conn8 | EPMC | pass |
| 171-175 (four) | Matskevitch 1999 | conn8 | EPMC | pass |
| 177-180 (GABA line, betaine line, PhysiologicalDirection twice, ECO) | UniProt P48065 | UniProt `7edc...` | - | pass |
| 182-184 (`false`, "ligands of SLC6A12 (BGT-1)", the note) | Reactome 352029 | Reactome | - | pass |
| 188 | Kempson 2014, abstract | Kempson | EPMC | pass |
| 188-190 | Kempson 2014, body | Kempson, loose | none held | pass, loose (N3) |
| 190-192 (new) | Kempson 2014, the mouse isoform | Kempson, strict | none held | pass |
| 195 | the three search terms | the saved search | - | pass |
| 203-206 (four; new) | López-Corcuera 1992 | conn6 | EPMC | pass |
| 209-210 (two; new) | Forlani 2001 | conn6 | EPMC | pass |
| 213-215 (two; new) | Moeckel 1997 | conn6 | EPMC | pass |
| 218-220 (two; new) | Völkl and Lang 2001 | conn6 | EPMC | pass |
| 222-223 (new) | Völkl and Lang 2001 | conn6 | EPMC | pass; place named "introduction" (N1) |
| 225-227 (three; new) | Borden 1995 | conn6 | EPMC | pass |
| 229-230 (two; new) | Ruiz-Tachiquín 2002 | conn6 | EPMC | pass |
| 242 (new) | the first draft, section 4 | before | - | pass |
| 273 (new) | Völkl and Lang 2001 | conn6 | EPMC | pass |
| 278 (new) | the first draft, section 4 | before | - | pass |
| 291 (new) | the accepted answers | answers line 514 (No. 16) | - | pass |
| 295 (new) | the answer to No. 17 | answers line 587 (No. 17) | - | pass |
| 304 (new) | CLAUDE.md | CLAUDE.md | - | pass |
| 336 | the answer to No. 15 | answers line 464 (No. 15) | - | pass |
| 337-338 | the search query | the saved search's first query, its four PMIDs in order | PubMed connector, re-run | pass |
| 344 | Eskandari 2017, first | conn, loose | EPMC, loose | pass, loose (N3) |
| 345-346 | Eskandari 2017, second | conn, loose | EPMC, strict | pass |
| 348-349 (two) | Willford 2015 | connS | EPMC | pass |
| 355 | the answer to No. 15 | answers line 494 (No. 15) | - | pass |
| 359 | CLAUDE.md | CLAUDE.md | - | pass |
| 368, 388 | Reactome, the GAT1-3 reaction | Reactome | answers line 585 (No. 17) | pass |
| 377 | the answer to No. 14 | answers lines 361 and 367 (No. 14) | - | pass |
| 378 | Simmons-Willis 2002 | connF (`..._12117417_further_sentence.json`) | EPMC | pass |
| 382 (new) | Borden 1995 | conn6 | EPMC | pass |
| 412, 414, 421, 429, 436, 454 | row 9.151 | row 9.151 | - | pass |
| 419 (the proposed status cell) | row 9.151 after the three replacements | equal, character for character | - | pass |
| 449, 452 | Human-GEM's name for MAR07634 | pinned yml | - | pass |
| 474 | CLAUDE.md "Pushing" | CLAUDE.md | - | pass |
| 476 | the branch docstring | branch module line 69 | - | pass |
| 517, 520 | answers ("Sources and licences", line 65); round 3 ("not checked here") | each | - | pass |
| 528 | the connector's reply | not saved | - | not checkable (N4) |
| 538-539 (new) | the search query | the 6-PMID file's saved search | PubMed connector, re-run | pass |
| 556-558 (four; new) | the first draft's withdrawn wording | before: section 4 ("One measurement of betaine transport (Matskevitch 1999, dog)", "no measurement on BGT1 beyond these two"), row 3 `source_1` ("The one measurement ... on the human protein"), section 4 and row 2 `source_1` ("The only measurement read on the human protein") | - | pass, each where section 13 places it |
| 561 | "coupling ratio" | the record's own wording | - | pass |

Not quotations of a source and left out: the words "equation", "inward", "no gene", "human", "open", "name", "OPEN";
the placeholder "DD December 2026" (line 406); the proposed name at line 451.

Each withdrawn phrase of section 13 now occurs in the record only inside quotation marks (sections 4 and 13). The
phrase "already writes 3 Na+ : 2 Cl- : 1 for both", which 4.1 quotes from the first draft, also stands unquoted in
section 4 (line 154); section 13 does not list it as withdrawn, and whether it should stand is not a mechanical matter.

The rows file: 47 quoted strings in the three rows, every one in the copy the row cites. 45 match strictly; two match
only loosely, row 2 `note` (Eskandari 2017) and row 3 `note` (Kempson 2014, body), both N3. Every abstract quotation
in the rows is also in Europe PMC, the six new works' included (row 2 `source_1`: Borden, Ruiz-Tachiquín; row 3
`source_2`: López-Corcuera, Forlani, Moeckel). Row 3 `source_2`'s quotation of Kempson on the mouse isoform is strict
in the saved full text. The three ruling cells' quotation of the owner is in row 9.151 and in the owner question
sheet.

The log: every quotation is in its source. The elided ones (lines 47, 49, 60, 75) match piece by piece; step 13's
quotations (lines 84-92), which the automatic pairing could not separate because the query holds its own quotation
marks, were checked by hand: the query equals the saved search's, Willford's two sentences and the answer's sentence
are strict, Eskandari's is loose (N3). "PROPOSED, not ruled" (line 21) is round 1's N4; "PMC sent no full text" (line
63) is N4 here.

The fix log: its 17 quoted strings are each in the source it names (conn6 and EPMC for the abstracts, Kempson, the
answers, the substance check).

## (c) References

| reference | checked | result |
|---|---|---|
| `humangem-v211-ready` at `68ef14da` | `git rev-parse` | pass: 68ef14dad21b |
| the table's nine columns and 54 rows; no row for MAR07634, MAR09886, MAR09873 | `git show` of the branch's table | pass |
| no row for MAR08889 or MAR04691 (section 4.1) | the same | pass |
| the seven ids of section 1 in no `*.py`, `*.csv`, `*.json` on the branch | `git grep` | pass: none |
| `parse_corrections`, `_correct_sbml_reaction`, `_correct_cobra_reaction`, `corrections_without_their_row`; `cobra_0_bound`, `cobra_default_lb`; `lower_bound = 0.0`; "either ... not both"; the refusal message; the docstring line | branch module lines 315, 575, 728, 831, 211, 758, 137-138, 340, 69 | pass |
| `tests/test_human_gem_identifier_guards.py::test_the_corrected_reactions_are_what_the_rulings_say` | branch, line 510 | pass |
| yml `daee00ca...a904` | sha256 | pass |
| `metabolites.tsv` `0b7509a3...1a96` (line 70) | sha256 | **fail: the file is `...2a96` (B1)** |
| main checkout's yml another hash | sha256 3b944902... | pass |
| UniProt `7c25bffa...2611`, `7edc2e09...6fbf`; Kempson `ebce2232...d0da`; Reactome `9f6c17cf...b66e` | sha256 | pass |
| saved pages `79bb8396...eda3`, `bf3da82f...923c`, `b9266447...64d5`, `b7ee7c64...` | sha256; the meta files' read times (15:21:19Z, 15:24:42Z, 16:23:56Z, 15:31:26Z) | pass |
| the `data/raw/...` paths | the main checkout (this worktree holds no `data/raw/`; round 1's N6) | pass |
| section 2's table: four reactions | the pinned yml, read by text (`tools/yml_reactions.py`); symbols by `genes.tsv` | pass: names, equations, bounds, rules, rxnFrom |
| section 4.1's table: MAR08889 and MAR04691 | the same | pass: every cell |
| MAM01107e only in MAR07634 and MAR09094 | the same | pass |
| MAR09613: GABA with 2 Na+ : 1 Cl-, SLC6A1, SLC6A11 or SLC6A13, one-way inward, named "(cytosol to extracellular)" | the same | pass |
| `item21_9151_transmitter_calcium_changes_2026-12-08.md`, line 1759 (section 4.1) | the file | pass: names MAR08889 and MAR04691 merged into MAR09873 and MAR09613, inside finding F5 on pull request 1177 (line 1748) |
| the answers to Nos. 14 to 17 as cited in sections 4.1, 6.1, 6.2 and 7 | the answers file | pass (lines in (b)) |
| section 5's dry run, SBML path | `R9151_dryrun/tools/dry_run.py`, re-run read-only on the current rows file; module and table byte-equal to the branch | pass: 54 + 3 accepted; the three corrected reactions as the table gives them; balanced, charge 0; `corrections_without_their_row` empty; only MAR07634, MAR09873, MAR09886 differ, 12,749 reactions either way; the stale row refused; ATP, ADP, Pi, H+, H2O in 856, 687, 699, 2,661 and 1,971 species references after |
| section 5's dry run, cobra path | `dry_run_cobra.py`, re-run read-only on the current rows file, cobra 0.32.1 | pass: bounds (-1000, 1000), (0, 1000), (0, 1000); rules none, ENSG00000111181, ENSG00000111181; each mass-balanced (N6) |
| row 9.151: 18,992 characters, 8 under the ceiling | `docs/open_decisions.md` line 261; `LINE_LENGTH_CEILING = 19_000`, `tests/test_decision_log_integrity.py` line 28 | pass |
| section 8: each fragment once; 18,992 after the replacements with a 16-character date; the item closed is in the cell | computed | pass |
| internal references: sections 1 to 13, 4.1, 6.1, 6.2; section 9 questions 1, 2, 3 and 5; section 10 point 3; section 13's list of places changed (summary, 4.1, 7, 8, 9 question 5, the two OPEN clauses, 6.1's caveat, 6.2's sentence, six rows of 11, a note in 12) | the record and the rows file | pass |
| section 11's "relied on for" column against the rows file | each work's PMID or name searched in each cell | pass, except Borden 1995 (**B2**) |
| section 11: Babu, Eskandari, Willford and the six new works hold no licence finding or bibliography entry | `docs/references.bib` and `answers_item21_sheet_10_to_23_2026-12-08_bib_drafts.bib`, by PMID and name | pass: none is in either; the drafts hold Gomes, Neels, Yamamoto, Meier and Simmons-Willis, as said |
| the check's B1, B2, N1 to N10; the mechanical round's six points (section 13) | `.check.md` headings; `.mech.md` | pass |
| the answers' three check rounds (line 20) | the records folder | pass: `check_round1.md` to `check_round3.md` |
| the word CLAUDE.md asks replies and briefs to avoid (line 545) | the record, rows file, log and fix log | pass: absent |

## Not done here

- No source was judged for whether it supports what it is cited for, and no licence was read.
- No request the pass owes was made again (Meier 2002 in full, PMC125871). Pull request 1177 was not resolved (N5).
- The PubMed connector was used only for the two searches and the DOI lookups of (a), whose answers carry no abstract
  text; the abstracts were compared from the pass's saved copies and from Europe PMC's saved rendering, so that no
  abstract text passed through the transcript.
