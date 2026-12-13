Model self-report: claude-opus-5-5 (Opus 5.5)

# Mechanical check, round 1: `clearance_narrowing_dispersion_2026-12-12.md` (12 December 2026)

Opus work under CLAUDE.md, "Models", item (3). This round checked three things and nothing else:

- (a) each cited work exists;
- (b) each quotation is word for word in the saved source it is cited from, or in a second rendering of it;
- (c) each line, section, page, table or file reference points where it says. That covers references into this
  worktree (`fable-queue-1212`, HEAD `4a0b3c72`, and the commit `f586855e` the record names), the pass's saved pages
  in `<scratchpad>/fable_queue_1212/DISP_pages/`, and the script beside the record together with its saved output.

Whether a source supports what it is cited for is the substance check. That check runs on Fable and is not judged
here.

**Files written.** This report and its progress log (`clearance_narrowing_dispersion_2026-12-12.mech.progress.md`)
are the only files written in the repository. The scratch scripts and the rerun of the pass's script are in
`<scratchpad>/mechcheck_disp/`. Quotations were compared by script, and no source text was printed to the transcript,
only match results.

**Result: nothing blocking, and eleven non-blocking findings.**
- (a) All 26 PMIDs exist, as does Calvier et al. 2017, which the record cites without an identifier. Every DOI and
  PMCID the record pairs with a PMID is the one PubMed holds, and the pass's saved Europe PMC records agree.
- (b) All 29 quotations of third-party sources match, 30 comparisons in all. Of the 22 quotations of repository
  files, 20 are word for word in the file they come from. One is a paraphrase inside quotation marks (N1). One quotes
  the session's brief, which is saved nowhere (N4).
- (c) Every reference points where it says, apart from the locator and date slips listed below.

## 1. Summary

**Blocking (0).**

**Non-blocking (11).**

- **N1. Line 321: "most permissive label route" is in quotation marks, but no file has those words.**
  - The rule's own words, in the docstring of `experiments/tabulate_drug_routes.py` at line 146, are "most
    permissive route any of its labels names". No file checked holds the quoted words.
  - Fix: quote the file's words, or drop the quotation marks.
- **N2. Lines 237-238: the date given for `docs/generated/drug_exposure_table.md` is the date of a rename, not of the
  numbers.** The record says the table was "committed 27 November 2026".
  - That commit, `12b05b04`, is a rename into `docs/generated/` with no change to the content.
  - The content was committed on 11 October 2026 (`351f2351`) and last changed on 12 October 2026 (`b87313c0`).
  - Every count the record takes from the table matches it: 222 medications of v4, 62 with a known carrier, 45 of those
    with an E, the route-by-class cells and the 6 "high extraction and a route past the first pass". Under "A
    measurement carries the graph it was taken on", the date of the numbers is 12 October 2026.
  - Fix: write "committed 12 October 2026, moved to `docs/generated/` on 27 November 2026".
- **N3. Line 38: the quotation "of high hepatic extraction given past the first pass" is in a file the sentence does
  not name.**
  - The sentence names the docstring of `experiments/tabulate_drug_routes.py` and `docs/records/2026-10/drug_entry_nodes.md`.
    The quotation is in neither.
  - It is word for word in the docstring of `experiments/build_drug_exposure_table.py`, lines 5-6.
  - Fix: name that file.
- **N4. Lines 46-47: the quotation of the brief cannot be checked.** The quotation begins "on the narrowing and 37k's
  dispersion form".
  - The brief is saved in no file in this worktree or in the scratchpad. The only copies of those words are in the
    record and in its progress log.
  - The finding the quotation supports does hold. At `f586855e`, and unchanged at HEAD, the P5 record
    (`docs/records/2026-12/clearing_enzyme_coverage_2026-12-08.md`) returns no case-insensitive hit for
    "dispersion", "narrow", "stirred" or "extraction ratio", and only its title holds "37k".
- **N5. Lines 224 and 383-384: "already beside 37k since 28 November" overstates where the Sodhi, Wang and Benet
  abstract sits.**
  - It is in the 28 November check (`docs/records/2026-11/item37k_pass_check_2026-11-28.md`, question 5). The check
    recommends there that it "belongs beside it".
  - It is also in the note of its `docs/references.bib` entry.
  - It is not in item 37k of `docs/preregistration.md` (lines 3360-3402) or in decision 9.133.
  - Fix: name the 28 November check as where it is, or reword.
- **N6. Lines 60-61: "closed boundaries" is not in what the record cites for it.** The record cites "the form of item
  37k as the check of 28 November 2026 verified it in Calvier et al. 2017, Eqs. 1-6".
  - The check's row 1 verifies Eqs. 1-6. Neither the check nor its saved Calvier copy contains "closed" or "boundary".
  - The label is the pass's own, as is the same label in the script's docstring.
  - This round also did not compare the record's equation with Calvier's LaTeX symbol by symbol. One equation of the
    saved copy, `.../item37k/check_2026-11-28/pages/1502c4905e329afa.txt`, holds its tokens: 4a, (1+a)^2, (1-a)^2 and
    exp.
  - The script's limits reproduce the well-stirred and parallel-tube values, as line 65 says.
- **N7. Lines 207-211: the Jones inference has no saved computation.** The figures are R near 1.1 and falls of
  7.4-fold, 4.0-fold and 1.3-fold.
  - They are not in the script or in `elasticities_output.txt`.
  - This check reproduced them with the script's own functions, the record's oral formula, and f_u from 0.1 to 0.65:
    R = 1.105, and falls of 7.42-, 3.97- and 1.33-fold, with none in the well-stirred form.
  - Fix: add the computation to the script so that the numbers have a saved source.
- **N8. Lines 7-8: one third-party page has no sidecar.** The record says each saved page has its address, time and
  SHA-256.
  - `consensus_search_1_2026-12-12.txt` has no sidecar.
  - Every other page file has one, and every `sha256` matches its file when recomputed (27 of 27).
- **N9. Lines 372-373: the Consensus search found four works, but only two are in the works table.** The record says
  the search was "used to find four of the works".
  - The progress log names the four: Berezhkovskiy 2010, Mehvar 2018, Dong and Park 2018, and Nagar 2024. All four are
    in the saved search.
  - Dong and Park 2018 and Nagar 2024 are not among the works of section 8.
  - The progress log's step 4 also says that Berezhkovskiy 2010 was "found by PubMed search".
  - Fix: name the two works, or the count, as they are.
- **N10. Lines 287-289: Mehvar 2018's robots refusal is not saved.** The pages folder holds no copy of the refusal of
  the publisher's page (journals.library.ualberta.ca). Only the progress log states it.
- **N11. Lines 351 and 359: Europe PMC holds DOIs that PubMed does not.** "PubMed gives no DOI" is true for PMIDs
  6716274 and 7902258. Europe PMC holds one for each:
  - 6716274: `10.1016/s0022-3565(25)21990-5`;
  - 7902258: `10.1016/s0090-9556(25)08184-x`.

  Both are in the pass's saved records, `15e138f8dfd16b36.txt` and `7d0e97e2ccb7287e.txt`. The session's
  bibliography entries should record this disagreement between the two indexes.

**Noted, not findings.**
- Line 240 quotes the table's "High extraction and a route past the first pass" with a lower-case first letter.
- Two saved files are not cited by the record: `afc1f9860fb7efc1.txt` (PMID 38522769, Benet and Sodhi 2024, Eur J
  Pharm Sci) and `71e7da3e657e937d.txt` (a Europe PMC search).
- Outside this record: `docs/generated/drug_exposure_table.md` line 49 still points to `docs/drug_entry_nodes.md`.
  That file has moved to `docs/records/2026-10/`.

## 2. (a) Cited works

Each PMID was resolved through the PubMed connector (`get_article_metadata`, 12 December 2026). Each was confirmed
against the pass's saved Europe PMC record for it, which are the second index. Calvier et al. 2017 was resolved by the
PMID the 28 November check gives for it.

| work (record's label) | PMID | DOI / PMCID in the record | PubMed | Europe PMC copy |
|---|---|---|---|---|
| Benet 2018 | 29663413 | 10.1002/jcph.1105 | agrees; J Clin Pharmacol 58(8):979-989 | not saved (not re-read) |
| Hochman et al. 2015 | 25557998 | 10.1002/jps.24306 | agrees; Hochman J, J Pharm Sci 104(3) | not saved (not re-read) |
| Berezhkovskiy 2010 | 19827100 | 10.1002/jps.21958 | agrees | `9cdee12db3863221.txt`, agrees |
| Roberts and Rowland 1986, part 2 | 3783447 | 10.1007/BF01106707 | agrees | `df7278ac25ed71d9.txt`, agrees |
| Roberts and Rowland 1986, part 1 | 3783446 | 10.1007/BF01106706 | agrees | `8f1753f5e6b20770.txt`, agrees |
| Roberts and Rowland 1986, J Pharm Pharmacol | 2871151 | 10.1111/j.2042-7158.1986.tb04540.x | agrees | `13db650daeaa6249.txt`, agrees |
| Pang and Rowland 1977, part I | 599411 | 10.1007/BF01059688 | agrees; no abstract | `57eeb36c99508f93.txt`, no abstract |
| Jones et al. 1984 | 6716274 | none | no DOI; J Pharmacol Exp Ther 229(2):522-6 | `15e138f8dfd16b36.txt`; holds a DOI (N11) |
| Smallwood et al. 1988 | 3379592 | 10.1002/jps.2600770410 | agrees | `3f07c4721480b6bb.txt`, agrees |
| Rowland et al. 1984 | 6491897 | 10.1007/BF01059274 | agrees | `0081711ad6f7fd61.txt`, agrees |
| Byrne et al. 1985 | 3989694 | 10.1002/jps.2600740221 | agrees | `0e7ec7a2dc96d9ea.txt`, agrees |
| Diaz-Garcia, Evans and Rowland 1992 | 1629795 | 10.1007/BF01071000 | agrees | `179fd7e8e9dbee7b.txt`, agrees |
| Hussein, Evans and Rowland 1993 | 8229684 | 10.1002/jps.2600820904 | agrees | `53406fe0fd4ae424.txt`, agrees |
| Evans, Hussein and Rowland 1991 | 1682446 | 10.1111/j.2042-7158.1991.tb03463.x | agrees | `80b47c37fe102f3b.txt`, agrees |
| Chou and Rowland 1997 | 9383746 | 10.1021/js960481d | agrees | `cc1717c696468b40.txt`, agrees |
| Chou et al. 1993 | 7902258 | none | no DOI | `7d0e97e2ccb7287e.txt`; holds a DOI (N11) |
| Wang and Benet 2019 | 31563869 | PMC7042717, 10.1124/dmd.119.088872 | agrees | `7be1b69fe1c95575.txt`, agrees |
| Sodhi, Wang and Benet 2020 | 32305951 | PMC7289046, 10.1124/dmd.120.090530 | agrees | `86deb022b10243d8.txt`, agrees |
| Schulz Pauly et al. 2023 | 37188529 | 10.1124/dmd.123.001326 | agrees | `f10d8c2f8d415614.txt`, agrees |
| Benet and Sodhi 2024 | 39564109 | PMC11574206, 10.3389/fphar.2024.1456677 | agrees; typed "Journal Article", "Review" | `a9da3f2f6aca57ea.txt` and full-text XML `715912df0dbaa1de.txt`, agree |
| Pang et al. 2019 | 31398312 | 10.1016/j.bcp.2019.07.025 | agrees | `0ddc3f7e150a2d66.txt`, agrees |
| Pang, Lu and Mulder 2024 | 39013583 | 10.1124/dmd.124.001649 | agrees; correction notice names PMID 40245582 | `27b6c1d5322a8b83.txt`, agrees |
| (correction) | 40245582 | - | "Published Erratum" to 39013583 | - |
| Li and Jusko 2022 | 36195337 | PMC12164722, 10.1124/dmd.122.000994 | agrees | `8aeb9da65a6a1dea.txt`, agrees |
| Li and Jusko 2023 | 36732075 | PMC10158499, 10.1124/dmd.122.001190 | agrees | `5b4f8cbaa02e49a5.txt`, agrees |
| Mehvar 2018 | 30041730 | 10.18433/jpps29896 | agrees | `7e9685877f6f9750.txt`, agrees |
| Calvier et al. 2017 (no identifier in the record) | 27510367 | - | exists; Clin Pharmacokinet 56(3):273-285, PMC5315734 | - |

Every first author and year agrees with the record's label. Every work in the table is a journal article.

- **Saved-file mapping.** Each file named in section 8 holds the PMID the record assigns to it, 25 of 25.
- **Licence element.** The full-text XML carries PMID 39564109, PMC11574206 and the DOI. Its licence element holds the
  CC BY 4.0 address, as line 363 says. Whether that licence verifies the work is for the licence check, which is
  Opus work under "A licence is verified". It was not done here.

## 3. (b) Quotations

**Method.** Script `<scratchpad>/mechcheck_disp/compare_quotes.py` extracts every double-quoted string of the record
(67 in all) and compares each source quotation with the `title` + `abstractText` of the saved Europe PMC record, or
with the saved full-text XML. It compares in two steps:

1. Whitespace is normalised, and nothing else.
2. Inline markup (`<sub>`, `<i>` and the like), underscores and the kind of quotation mark are also normalised.

An elision `[...]` is checked as its parts, in order. The script prints only "MATCH" or "no".

**Third-party sources: 29 quotations, 30 comparisons, all match.**

- **On whitespace alone (24).** These are the quotations at lines 135, 146-149, 150, 155, 162, 163, 164, 166, 174
  ("the least efficient liver model"), 175, 192, 194, 195, 203-204 (with an elision), 205-206, 212, 214, 215, 219,
  220, 221, 223, 225-226 and 395. The one at lines 225-226 matches against both the full text and the abstract.
- **Only after the second step (5).**
  - Lines 63-64 (3783447) and 213 (6491897): the inner quotation marks are single in the record and double in the
    source.
  - Line 126 (36195337, the sentence on low ER): inline tags only.
  - Line 171-173 (31398312, "(D_N)") and line 174 (39013583, "predicts a lower E_H"): the source writes the subscript as
    markup, which the record writes as an underscore.
- **Elisions.** The word elided at line 175 is "differences", as the record says. The elision at line 203 removes one
  word.
- **Numbers.** Script `numbers.py` checked the numbers the record attributes to abstracts. All 23 are in the saved
  abstracts:
  - the D_N values and their spreads (1629795, 8229684, 1682446, 9383746, 7902258);
  - n = 8 and n = 21;
  - 0.1 to 0.65, 100-fold and 7-fold (6716274);
  - E = 0.69 (3989694);
  - E 0.01 to 0.995 (2871151);
  - 4 to 24 hours (31563869);
  - 0.93-0.995 (6491897);
  - albumin, where the record says albumin was varied.

**Repository files: 22 quotations.** These were checked by script `repo_quotes.py` against the files the record names.

- **The Benet rows** (lines 15-17, 40, 83, 124, 129, 138, 377): word for word in
  `docs/records/2026-10/drug_entry_nodes.md` lines 256-257 and in the docstring of `experiments/tabulate_drug_routes.py`
  lines 5-6.
- **The fourth row** (line 153): drug_entry_nodes.md line 256.
- **The section title** (line 36): drug_entry_nodes.md line 242. The section was added on 10 October 2026 (`5ec36ef9`).
- **Item 37k's words** (line 43): `docs/preregistration.md` line 3369.
- **The product sentence** (line 250): drug_entry_nodes.md line 277.
- **"missing and taken as 1"** (line 254): `docs/generated/drug_exposure_table.md` line 43.
- **CLAUDE.md's rule** (line 308): CLAUDE.md line 25.
- **"37k"** (line 49): the P5 record's title.
- **Line 240:** matches the table's line 58 apart from the capital of the first word.
- **Line 38:** see N3.
- **Line 321:** see N1.
- **Lines 46-47:** see N4.

The route class "oral or local only" (line 246) is the table's own label, at line 55. The remaining quoted strings
are not quotations of a source: search terms, the record's own terms, and the pass's own statements (lines 33, 48,
130-131, 232-233, 244, 249, 335, 339).

## 4. (c) References

**Repository files.**
- **Item 37k.** It is at `docs/preregistration.md` lines 3360-3402 and was registered on 23 November 2026
  (`a0582b97`). Its dated note of 7 December 2026 gives the `clears` edge as enzyme to medication with sign -1. `[P 15]`,
  the universal clearance node, is "registered and not built".
- **`[R 3]`.** Its ladder with the range carried as bounds is ruled in item 37 (3 December 2026, option (iii)).
- **The 28 November check** (`docs/records/2026-11/item37k_pass_check_2026-11-28.md`) holds the following, as the
  record says:
  - Calvier 2017, Eqs. 1-6 (row 1);
  - 0.17 adopted by citation, most likely a rat fit, single-sourced at best;
  - 0.12 to 0.35 as the range read;
  - no human D_N;
  - part 2 on the list of works needing a library copy;
  - an unlogged robots refusal for part 1's page.

  Exceptions: N5 and N6.
- **The P5 record.**
  - Section 5 (line 142) says what a row means: a role (`main`, `contributing`, `minor`) and no magnitude.
  - The 12 December block is at line 571.
  - `fraction_or_size` and question O6 are there, and the poor-metaboliser or inhibitor fold change is the third of
    the three kinds of fraction (lines 157-163).
  - The negative search holds at both commits (N4).
- **`docs/records/2026-10/drug_entry_nodes.md`, lines 242-277.** It holds the section of 10 October and Hochman et
  al. 2015, Table 2, with the oral cell for nonhepatic clearance. It also holds the inference that routes past the
  first pass read as the intravenous row ("my inference").
- **The other files.**
  - `docs/generated/drug_exposure_table.md`: every count the record takes from it is right; for the date, see N2.
  - `docs/generated/drug_administration_routes.md`, `experiments/build_drug_exposure_table.py` and the note of
    `benet2018predicting` in `docs/references.bib` exist, and each addresses the oral row or the high-extraction
    condition.
  - The cut-offs of 0.3 and 0.7 and the E formula are in the table and in its generator.

**The pass's script and output.**
- **The rerun.** `clearance_narrowing_dispersion_2026-12-12_elasticities.py` (standard library: `import math` only)
  was rerun. Its output is byte-identical to the saved `elasticities_output.txt`.
- **The two tables of section 3** equal the output, cell for cell (2 x 36 cells).
- **The inline numbers** are in the output:
  - the limit check (0.25 and 0.04983);
  - the finite changes (0.87, 0.76, 0.61, 0.37);
  - the thresholds (0.24, 0.47, 0.70, 0.89 at D_N 0.17; 0.30, 0.56, 0.78, 0.93 at 0.35);
  - the CLint elasticities (-0.93 to -0.12 past the first pass; -1.04 to -2.41, -1.50 and -2.04 orally);
  - the values of sections 0 and 6.
- **"Near E 0.83"** (line 133) computes to 0.831.
- **The Jones figures:** see N7.

**Pages and internal references.**
- The saved pages are where line 7 says (sidecars: N8).
- The progress log is beside the record. It holds the hand checks line 85 refers to.
- The record's cross-references to sections 1 to 7 point where they say.
