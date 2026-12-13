# Mechanical check, round 1, of the method-comparison half-widths record (12 December 2026)

Record checked: `method_comparison_half_widths_2026-12-12.md` (pass P25, Fable 5.2), with its progress log and the
pass folder `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/P25_pages/`.
The record has no table file of its own beside it. Its inventory (`..._inventory.md`, `..._inventory.csv`) is a separate
Opus record, so only the record's references into it were checked here.

This check ran on Opus 5.5 (`claude-opus-5-5`) under CLAUDE.md, "Models", item (3): (a) that each cited work exists,
(b) that each quotation is word for word in its saved source or a second rendering, and (c) that each line, section,
table and file reference points where it says. It does not judge whether a source supports what it is cited for. Its
log is `method_comparison_half_widths_2026-12-12.mech.progress.md`. Its scripts and the pages it read are in
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/mech_P25/`
(`quotes.py`, `where2.py`, `second.py`, `targeted.py`, `quote_results.json`, `pages/`). No source text was printed while
the quotations were compared. The identifiers were resolved through PubMed (the PubMed connector) and Europe PMC; the
DOIs are as listed below.

## Verdict

**Two blocking findings, both in references and neither in a quotation or a citation.** Every cited work exists, and
every identifier pairs with the work it is given for. Every quotation is word for word in a saved source, apart from
sentence-initial case or markup. The blocking findings are the "inventory section" numbers of the section 2 table and
four wrong entries in the "Held" column of section 7.

## Blocking

**B1. Section 2, the table's column "Quantity (inventory section)" (lines 54-69): from the fourth row on, the numbers
are this record's own section 3 numbers, not the inventory's.** The inventory's sections are: 3.1 plasma unbound
fraction; 3.2 mouse unbound fractions and Kp,brain (`configs/kalvass2007_table2.csv`); 3.3 Kp,uu,brain; 3.4 therapeutic
plasma concentration and half-life; 3.5 clearance, fraction excreted and blood-to-plasma ratio; 3.6 affinities; 3.7
membrane constants; 3.8 resting pH; 3.9 evidence-model rates; 3.10 expression. It has no 3.11 or 3.12. The table gives
the following:

| Table row | Given | Inventory section that holds it |
| --- | --- | --- |
| Total Kp,brain, mouse | 3.4 | 3.2 |
| Half-life; fraction excreted | 3.5 | 3.4 (half-life), 3.5 (fraction excreted) |
| Blood-to-plasma ratio | 3.6 | 3.5 |
| Therapeutic plasma concentration | 3.7 | 3.4 |
| Affinities | 3.8 | 3.6 |
| Resting ion concentrations, leak conductances, resting potential, calcium conductance | 3.9 | 3.7 |
| Permeability ratios | 3.9 | 3.7 |
| Resting pH | 3.10 | 3.8 |
| Expression | 3.11 | 3.10 |
| Evidence-model rates | 3.12 | 3.9 |

The first three rows (3.1 to 3.3) are right, and so is "(inventory 3.9)" at lines 69 and 299. Row 69 therefore gives
"(3.12)" in its first cell and "(inventory 3.9)" in its last for the same section. The fix is mechanical: either rename
the column to "this record's section", or give the inventory's numbers.

**B2. Section 7, the "Held" column (lines 391-429): four works marked "no" are already in `docs/references.bib`.** Each
entry was found by its PMID and DOI, and each was committed before 12 December 2026:

| Work | Entry | Added in |
| --- | --- | --- |
| Temme et al. 2025 (PMID 40924145, DOI 10.1007/s00228-025-03918-3), line 400 | `temme2025influence` | commit `1651efea`, 2 December 2026 |
| Ryu et al. 2018 (PMID 30362129, DOI 10.1002/bdd.2160), line 403 | `ryu2018impact` | commit `1651efea`, 2 December 2026 |
| Longhi et al. 2011 (DOI 10.1124/dmd.110.036095, PMID 21071520), line 413 | `longhi2011transil` | commit `8ad304c9`, 27 October 2026 |
| Uchimura et al. 2010 (PMID 20549836, DOI 10.1002/bdd.711), line 420 | `uchimura2010prediction` | commit `9e52c5a8`, 11 October 2026 |

This matters because section 9 (lines 466-467) hands "the works marked "no" in section 7" to the Opus bibliography
step, which would then build duplicate entries. Every other row of the column agrees with the file, including
Fridén et al. 2007, which is correctly marked as not held.

## Non-blocking

**N1. One quotation is in only one of the abstract's two renderings (line 97, Dimitrijevic et al. 2023, PMID
36812744).** The quotation is "Compared to RED or UF, UC resulted in a generally higher fu of lipophilic substances".
It is word for word in the Consensus rendering of the abstract (`consensus_01_ppb_methods.txt`, `_07_`, `_10_`, in the
abstract paragraph of the record with DOI 10.1016/j.bbrc.2023.02.021). It is in no sentence of the Europe PMC (PubMed)
abstract that the pass itself saved (`reader/d014c1cb27c946c4.txt`): the best sentence similarity is 0.47. The
Consensus abstract has 14 sentences and the Europe PMC abstract 13. The other Dimitrijevic quotation (line 96) is in
both renderings. Section 7 gives this work's copy as "abstract", without the "(Consensus)" that the other
Consensus-read rows carry. The record should say which rendering the line-97 sentence comes from and record that the
two renderings disagree, rather than leaving the disagreement silent.

**N2. Section 8, line 450 ("no PMCID and `isOpenAccess` N for each (the saved search result)") cites a saved search
that covers only some of the papers.** That search (`reader/d014c1cb27c946c4.txt`) holds 7 of the 13 closed papers
in DMD, J Pharm Sci (JPS) and BBRC that section 7 lists: Fridén 2011, Fridén 2007, Liu 2009,
Abduljalil 2014, Enlo-Scott 2026, Waters 2008 and Dimitrijevic 2023. Kazmi 2026, Lombardo 2018, Longhi 2011, Noh 2020,
Ryu 2019 and Wang 2014 are not in it. This check's Europe PMC reads (`mech_P25/pages/4d100dedf8456c3f.txt` and
`24c4d83a405810a4.txt`) show no PMCID and `isOpenAccess` N for five of those six. The PubMed connector shows no PMCID
for Wang 2014 (PMID 25116691). So the statement holds, but the file cited for it does not cover every paper.

**N3. Line 9 calls `MANIFEST.txt` the list of "the connector results", but it lists only some of them.** It holds the
13 Consensus searches and one PubMed full text (PMC9246790). Line 442-443 says the pass also used these PubMed
connector results, none of which are saved in the pass folder: three searches, the identifier converter, the metadata
for PMID 38394344 and the connector full text of PMC3602653. No quotation depends on an unsaved page, because the
Landrum abstract and the Loryan 2013 full text both have saved Europe PMC copies (`reader/d217411f3eeeb962.txt`,
`reader/85e649577f1fa824.txt`).

**N4. Citation years follow the online date for four works, and Gijsen et al. is written two ways.**

| Work | Cited as | Issue year | Online since |
| --- | --- | --- | --- |
| Li et al., PMID 40956361 | 2025 (lines 273 and 424) | 2026 | 12 September 2025 |
| Noh et al., PMID 33262223 | 2020 | 2021 | 1 December 2020 |
| Wang and Williams, PMID 23312388 | 2012 | 2013 | 21 November 2012 |
| Freeman, Grinstein and Orlowski, PMID 35981302 | 2022 | 2023 | 18 August 2022 |

Gijsen et al. is cited as "2024/2025". None of these years is wrong, but the convention is not uniform. The
bibliography step takes the year from PubMed.

**N5. Line 402 spells the first author "Van herteryck".** Europe PMC gives "Van Herteryck" (PMID 41803066).

**N6. Line 145 ("a stated plus-minus on 67 of 68 rows") counts both kinds of unbound fraction.** The count is right,
but the sentence is about the brain values. In `configs/kalvass2007_table2.csv` the 68 unbound-fraction rows are 34 rows
in plasma, 33 of them with a plus-minus, and 34 in brain, all 34 with one. The table's other 68 rows are total
Kp,brain, none with a plus-minus. No code file refers to the table (`git grep`).

**N7. Lines 188-189 say "That pass's record is not in the repository (only the bib notes cite it)".** No record of the
26 October 2026 assay-comparability pass is in `docs/records/2026-10`. However, row 9.100 (`docs/open_decisions.md`
line 221) also names that pass, though not its 2.96-fold figure.

**N8. Line 3 ("queue item 15") could not be matched to a file.** The queue of 8 December
(`fable_queue_order_1208/queue.md`, lines 143 and 315 in the scratchpad) lists this pass as B7. No file found by this
check numbers it 15.

**N9. Line 197 ("other animal 130, human 15, non-human primate 10") leaves out one group the inventory gives.** The
inventory's line 111 also has "not stated 3".

**N10. Lines 298-299 cite "(inventory 3.9)" correctly; one count there is passed to the substance round without a
verdict.** Inventory 3.9 counts 3 of the 9 rates with a printed range and 5 as single values. The substance round can
set that beside "Each already carries the range its own source prints".

**N11. Case and markup differences only, listed for completeness.** Line 125 has "Generally within 2-fold" and line 231
"in some rare cases": each differs from its source only in sentence-initial case. The line-25 quotation of row 9.154
drops the row's bold markers. Line 251 writes the source's subscript as "K_i_". All four are otherwise word for word.

## (a) Existence of each cited work

All 29 PMIDs resolve, 15 through `get_article_metadata` and 14 through `convert_article_ids` plus Europe PMC. So do the
8 PMCIDs and all 32 DOIs, Neher 1992's included (DOI 10.1016/0076-6879(92)07008-c, PMID 1528115). In every pairing the
record makes (PMID with DOI, PMID with PMCID), the identifiers name the same work, with the first author, year and
journal the record gives (subject to N4 and N5). The works cited without an identifier exist too:

| Work | Identifiers |
| --- | --- |
| Kurz, Trunk and Weitz 1977, Arzneimittelforschung | PMID 578456; no DOI, as the record says |
| Barry and Lynch 1991, J Membr Biol | PMID 1715403, DOI 10.1007/bf01870526 |
| Düsterwald et al. 2018, eLife | PMID 30260315, DOI 10.7554/eLife.39575 |
| Bowman and Benet 2019, Pharm Res | PMID 31152241, PMC7191673 |

The Fagerholm 2022 preprint is held as `fagerholm2022human` (DOI 10.1101/2022.11.14.516429) and is marked excluded
under 9.100. The code cites BioNumbers entry 115761 (`mechanistic_pathway_learning/graph/compartment_resting_ph.py`).

## (b) Quotations

The record holds 95 double-quoted strings (190 quotation marks; none skipped). Each was matched by script,
whitespace-normalised, against these sources:

- the 13 Consensus files;
- the PubMed full text of PMC9246790;
- the Europe PMC XML of PMC3602653;
- the two saved Europe PMC searches and this check's four Europe PMC reads;
- `docs/references.bib`, `docs/open_decisions.md` (row 9.154, line 264) and `docs/preregistration.md` (item 36, lines
  2691-2832; item 37g, lines 3172-3210);
- CLAUDE.md;
- the inventory.

Each quotation attributed to a paper was also located inside the record of that paper. For the abstracts, each was
also checked against Europe PMC as a second rendering.

Results:

- **Matched.** Every quotation attributed to a source matches in the source named, subject to N1 and N11:
  - the 13 quotations from row 9.154 match on row 9.154;
  - the two from item 36 match in item 36, once the blockquote markers are removed;
  - the bib-note quotations match in `kazmi2026iqconsortium` and `hammarlundudenaes2008rateextent`;
  - the three CLAUDE.md quotations match in CLAUDE.md;
  - the Loryan 2013 and 2022 quotations match in their saved full texts;
  - every abstract quotation also matches the Europe PMC rendering, except the one in N1.
- **Not quotations.** The strings that did not match are the record's own labels: "Copy read", plus "Compound",
  "candidate", "Sourced", "Candidates", "None found", "Held" and "no", which matched only by accident.
- **Table 6.** For Loryan et al. 2013 Table 6 (lines 154-158), the caption phrase is in Table 6 and in no other table.
  The table has nine compounds, with rat before mouse, and the two example pairs are present. Recomputed from the
  printed pairs, the standard deviation is 3.1 to 27.9 percent of the mean in rat and 5.9 to 22.2 percent in mouse,
  as the record says. The SHA-256 at line 411 is that of the saved file.

## (c) References checked and found to point where they say

- **Row 9.154 (`docs/open_decisions.md` line 264):** `[P 25]` and the second of the two things it owes; condition (1)
  and condition 3 (numbered "(1)", "2.", "3." in the row); "one bounded offset per shared error source" in condition 2;
  `[R 9]` as the grouping rule, waiting on the owner.
- **The registration:** `[P 16]` (`docs/preregistration.md` line 3446, item 37l, the per-gene terms and per-tissue
  constants); item 36 and its 27 October 2026 addition; the owner's reason quoted at line 326.
- **Other decision rows:** 9.100's exclusion of the Fagerholm 2022 preprint; 9.123's finding that some values are not
  brain-to-plasma ratios.
- **CLAUDE.md:** the owner's rule of 9 December 2026; the uniform-method rule.
- **Bib entries, and what their notes say:**
  - `friden2011phpartition`, `liu2009unbound`, `loryan2022kpuu` and `lombardo2018trend` exist;
  - `friden2010residualblood` holds PMID 19756019;
  - the Ryu 2019 entry (`ryu2019orthogonalppb`) records the ScienceDirect 403 of 27 October 2026;
  - `kazmi2026iqconsortium` records the full text read on 27 October 2026.
- **The inventory:**
  - 71 stated spreads, 4 of them in tables the code reads;
  - engineering fact (b), that only one stated spread names its kind;
  - 125 Lombardo values and 123 label rows;
  - Düsterwald et al. 2018 and the "typical rest" review, both also cited in
    `mechanistic_pathway_learning/graph/membrane_potential.py`.
- **The pass folder:**
  - all 14 MANIFEST hashes recompute equal;
  - each of the four reader pages matches the SHA-256 in its sidecar;
  - the three Europe PMC requests answered 200 and hold 1, 19 and 5 records as line 445 says;
  - `https://doi.org/10.1124/dmd.114.058099` redirected (302) to the Elsevier linking page;
  - the 13 Consensus files are in the order of the 13 topics at lines 438-441.
- **Open access (line 21):** Loryan et al. 2013 and 2022 are `isOpenAccess` Y in Europe PMC.
