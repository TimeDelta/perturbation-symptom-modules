# Mechanical check, round 2, of the method-comparison half-widths record (12 December 2026)

Record checked: `method_comparison_half_widths_2026-12-12.md` as the fix pass left it (579 lines, SHA-256
de6a59562564ec29f5e022aaef784cc2650d212c84b8fe728657b0bd9c20951d, unchanged from the start of this check to its end).
The record has no table file of its own. Its inventory (`..._inventory.md`) is a separate record; only the record's
references into it were checked.

This check ran on Opus 5.5 (`claude-opus-5-5`) under CLAUDE.md, "Models", item (3). It checks three things:

- (a) that each cited work exists;
- (b) that each quotation is word for word in its saved source or a second rendering;
- (c) that each line, section, page, table and file reference points where it says.

It does not judge whether a source supports what it is cited for. Its log is
`method_comparison_half_widths_2026-12-12.mech2.progress.md`. Its scripts, results and the pages it saved are in
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/mech2_P25/`:

- scripts: `scripts/sources.py`, `check_quotes.py`, `diffkind.py`, `held.py`;
- results: `quote_results.json`;
- saved pages: `pages/`, read through `experiments/read_public_page.py`, each with a sidecar.

No source text was printed while quotations were compared.

## Verdict

**Nothing blocking.** Every cited work exists, and every identifier pair names one work. All 105 quotations are word
for word in the source the record attributes them to: 98 exactly, and 7 up to markup or case only. The fixes of
round 1's B1 and B2 hold. The quotations and citations the fix added all match.

Five non-blocking points follow:

- one reference attributes to the inventory a finding it does not make;
- two findings of earlier rounds do not stand;
- one finding of round 1 is resolved;
- the remaining round-1 points still apply to text that was not changed;
- one identifier is indexed differently by NCBI and Europe PMC.

## Blocking

None.

## Non-blocking

**N1. Lines 437-438 cite "the inventory's finding that the transcriptions carry no method column". The inventory makes
no such finding.** On the Lombardo transcription, the inventory says it "has no spread column" (inventory line 93). Its
engineering fact (c) says the source of each value is on its row. It says nothing about a method column.

The statement itself is true of the transcription. `experiments/exposure_sources/make_lombardo2018_csv.py` lines 21-24
(`OUTPUT_HEADER`) have no method column, but they do carry `reference`, `source_comments` and `source_notes`. Line 173
makes the same statement without the attribution and is consistent with that header.

Either of two edits would make the pointer exact:

- cite the script's header instead of the inventory;
- say "no spread column", as the inventory does.

**N2. Two findings of earlier rounds do not stand, and one is resolved.**

- **Round 1's N1 does not stand.** That finding said the Dimitrijevic et al. 2023 sentence at line 115 ("Compared to RED
  or UF, UC resulted in a generally higher fu of lipophilic substances") is only in the Consensus rendering. It is
  exact in Consensus (`consensus_01`, `_07`, `_10`). It is also word for word in the Europe PMC abstract of PMID
  36812744 once the abstract's `<sub>` tags are removed. This holds in all three saved Europe PMC copies: the pass's
  `reader/d014c1cb27c946c4.txt`, round 1's `mech_P25/pages/24c4d83a405810a4.txt`, and this check's
  `pages/f0d9a2bea6905895.txt`. The two renderings agree, so nothing in the record needs changing.
- **The recheck's N2 does not stand as worded.** The recheck said the saved text has an en dash in "~10–20%" where the
  record has a hyphen. In the Vazetdinova et al. 2022 abstract, the record's form "~10-20%" (line 335, and line 574)
  is exact in both renderings: Consensus `consensus_08`, result 5, its abstract line; and Europe PMC, PMID 36034500.
  The en-dash form is in a different section of the same Consensus record, not in the abstract sentence quoted.
- **Round 1's N8 is resolved.** "queue item 15" (line 3) points where it says. The owner's Claude Docs "Fable research
  queue" (https://claude.ai/artifact/9TFWcigzyTeBUqqHqG9fq1, Queue tab, revision 24) has row 15, P25, "9.154's search
  for method-comparison studies that would give a half-width, owed before the 37g build".

**N3. Round-1 points that still apply to text the fix did not change.**

| Round-1 point | Line | Still applies |
| --- | --- | --- |
| N2 | 554 | "(the saved search result)" covers 7 of the 13 closed papers from the journals line 550 names (DMD, J Pharm Sci, BBRC). This check's Europe PMC reads (`pages/f0d9a2bea6905895.txt`, `c6fe864f226fafb3.txt`) show no PMCID and `isOpenAccess` N for all 13, so the statement holds; the file cited for it does not cover every paper. |
| N3 | 9 | `MANIFEST.txt` is called the list of "the connector results". It lists the 13 Consensus searches and one PubMed full text. The PubMed connector results named at lines 546-547 are not in the pass folder, apart from the Europe PMC copies of two of them. No quotation depends on an unsaved page. |
| N4 | 500, 515, 525, 508, 354 | Years follow the online date for four works: Li 2025 (issue 2026), Noh 2020 (2021), Wang and Williams 2012 (2013), Freeman 2022 (2023). Gijsen is written "2024/2025" (Europe PMC: 2025, online 10 December 2024). |
| N5 | 503 | "Van herteryck"; Europe PMC and PubMed give "Van Herteryck". |
| N6 | 198 | "67 of 68 rows" counts both unbound fractions. `configs/kalvass2007_table2.csv` has 136 rows: fu,plasma 34 (33 with a plus-minus), fu,brain 34 (all 34), total Kp,brain 68 (none). No code names the file. |
| N7 | 249 | "only the bib notes cite it": row 9.100 (`docs/open_decisions.md` line 220) also names the assay-comparability pass of 26 October 2026, though not its 2.96-fold figure. |
| N9 | 257 | The species counts leave out the inventory's "not stated 3" (inventory line 110). |

**N4. PMC2269376 (Fricker, Verheugen and Miles 1999; lines 327 and 530) is indexed differently by the two services.**
NCBI's identifier converter, through the PubMed connector, maps PMC2269376 to PMID 10358119 and DOI
10.1111/j.1469-7793.1999.0791s.x, as the record pairs them. Europe PMC's record of PMID 10358119 carries no PMCID, and a
Europe PMC search for PMC2269376 returns nothing. The identifier is valid; the difference between the indexes is
recorded, not settled.

**N5. Seven quotations match only up to markup or case.** The words are the same in each; only the following differ.

| Quotation | Line | Source | What differs |
| --- | --- | --- | --- |
| Q003 | 35 | row 9.154 | bold markers |
| Q024 | 105 | item 36 | bold markers |
| Q030 | 123 | Metsu full-text XML | an entity or tag; exact in the fix pass's excerpt file |
| Q032 | 127 | Metsu formula | the record writes the subscript `R_UF/ED_`, the XML uses tags |
| Q046 | 162 | Ryu 2019 | sentence-initial capital |
| Q081 | 291 | Novak 2021 | sentence-initial case |
| Q088 | 311 | Landrum and Riniker 2024 | `K_i_` subscript |

## (a) Existence of each cited work

Every identifier in the record resolves to the work the record names:

- **PMIDs.** All 31 resolve through Europe PMC (`pages/f0d9a2bea6905895.txt`, core records). Each gives the first
  author, year and journal the record gives, subject to N4 of round 1 (now N3 above).
- **PMCIDs.** 8 of 9 return in a Europe PMC PMCID search (`pages/75826d54b3eaeb2d.txt`), each paired with the PMID the
  record gives. The ninth, PMC2269376, resolves through the PubMed connector's converter (N4 above). PMC7378073 and
  PMC3602653 were also confirmed there.
- **DOIs.** All 35 resolve through Europe PMC (`pages/d152cb2b6a0fc6a6.txt`), each to the work named. This includes the
  four the fix added: 10.1038/s41598-020-69102-y, 10.1111/j.1469-7793.1999.0791s.x, 10.3389/fnmol.2022.979479 (PMID
  36034500, PMC9405422) and 10.1016/0165-0270(94)00116-x (PMID 7540702).
- **Pairings.** In every pairing the record makes (PMID with DOI, PMID with PMCID, in the text and in section 7), the
  identifiers name one work. This includes Longhi et al. 2011, PMID 21071520, added by the fix.

Works cited without an identifier exist (`pages/b041bf28d2a9b545.txt`):

| Work | Identifiers |
| --- | --- |
| Kurz, Trunk and Weitz 1977 | PMID 578456; no DOI, as line 507 says |
| Barry and Lynch 1991 | PMID 1715403, DOI 10.1007/bf01870526 |
| Düsterwald et al. 2018 | PMID 30260315, DOI 10.7554/eLife.39575 |
| Neher 1992 | PMID 1528115 |
| Kyrozis and Reichling 1995 | PMID 7540702 |
| Barré et al. 1985 | PMID 3917383 |
| Wang and Williams 2012 | PMID 23312388, PMC3545278 (`isOpenAccess` N) |
| Noh et al. 2020 | PMID 33262223 |
| Zhang et al. 2023 | PMID 37592774 |
| Wang et al. 2024 | PMID 39039053 |
| Freeman, Grinstein and Orlowski | PMID 35981302 |
| Lombardo et al. 2018 | PMID 30115648 |
| Bowman and Benet 2019 | PMID 31152241 |

The Fagerholm 2022 preprint is excluded by row 9.100. BioNumbers entry 115761 is the source named at
`mechanistic_pathway_learning/graph/compartment_resting_ph.py` line 39.

## (b) Quotations

The record holds 116 double-quoted strings (232 marks; no curly quotes). Eleven of them are the record's own labels:
Q002, Q007, Q009-Q012, Q047, Q111-Q113 and Q116. The script's result file numbers each string by its line.

Each of the 105 quotations was compared, whitespace normalised, with the source the record attributes it to, in every
saved rendering of that source:

- per-paper Europe PMC abstracts, from the pass's, round 1's and this check's saved searches;
- per-paper records split out of the 13 Consensus files and keyed by DOI;
- the PubMed connector full text of Loryan et al. 2022;
- the Europe PMC XML of Loryan et al. 2013 and of Metsu et al. 2020, the latter saved by this check
  (`pages/0a40f3120012fa63.txt`);
- in the repository: row 9.154, item 36, item 37g, the bib entries, CLAUDE.md, the inventory, the code (for "typical
  rest"), and the fix pass's copy of the record before the fix (for "may hold above", the withdrawn inference).

The checks of quotations with something to say:

- **Matches.** All 105 are word for word in the attributed source: 98 exactly in at least one primary rendering, and 7
  up to markup or case only (N5).
- **No mismatches.** None fails to match.
- **Quotations added by the fix** all match their sources:
  - Metsu et al. 2020, full text: "highly bound to plasma proteins (> 99%)"; "Accuracy and precision of UF method were
    121.5% and 27.2%"; the accuracy formula; "100 + /− 20%"; the 57-word "Temperature variations yielded ..."
    sentence;
  - Metsu et al. 2020, abstract: "Ultrafiltration results greatly depended on analytical conditions";
  - Fricker 1999, abstract: the "13 +/- 6 mV" sentence and "mean +/- s.d.; n = 17";
  - the Vazetdinova and Kyrozis abstracts, each in both Consensus and Europe PMC;
  - Loryan 2022, full text: "In this context", "Some companies (21%) ...", "experimental variability";
  - row 9.154: "a bias shared by everything one method or one laboratory measured" and "which one shared parameter
    cannot represent".
- **Second renderings.**
  - Abstract quotations match both Consensus and Europe PMC wherever both are held (see N2 on Dimitrijevic).
  - Full-text quotations (Metsu, Loryan 2013 and 2022) match the saved full text; they are not expected in the
    abstracts and are not there.
  - The fix pass's hand-made excerpt files (`P25_check_pages/`, `P25_fix_pages/`) were used only as a secondary
    check. Every Metsu full-text quotation matches the Europe PMC XML, which is the primary rendering.
- **Kazmi et al. 2026.** The record quotes it from the bib note and item 36 and says so (line 101). The quotations
  match there. The full text was not checked, as the record states.

## (c) References checked and found to point where they say

**Row 9.154** (`docs/open_decisions.md` line 264):

- `[P 25]` owes two things, the inventory and the method-comparison pass; this pass is the second, as line 3 says;
- condition "(1)" holds the line-35 quotation and condition "3." the line-37 one;
- the row cites ruling C9 and "at ambient temperature" (line 183);
- `[R 9]` is the grouping rule (lines 458, 577).

**The inventory:**

- its headings 3.1-3.10 match the mapping at lines 64-68, and it has no 3.11 or 3.12;
- "(inventory 3.9)" at lines 85 and 381 points to the evidence-model rates;
- engineering fact (b), only one stated spread naming its kind, is the one cited at line 568;
- line 452's counts are there: 71 values with a stated spread, 4 of them in tables the code reads;
- so are the counts of lines 172-173 and 469: 125 Lombardo values (v4) and 123 label rows;
- it was written on Opus, as line 6 says.

**`docs/references.bib`** (identical to `origin/main` at dfa740dc):

- the section 7 "Held" column agrees with the file on all 40 rows, including the four corrected by the fix and the
  four rows the fix added;
- no identifier of any "no" row is in the file, the PMIDs this check resolved included;
- the keys named in the record exist: `friden2011phpartition`, `liu2009unbound`, `loryan2022kpuu`,
  `longhi2011transil`, `temme2025influence`, `ryu2018impact`, `uchimura2010prediction` and `lombardo2018trend`;
- the bib-note facts the record cites are present:
  - Kazmi: eleven companies, 20 compounds, full text read 27 October 2026, the device figure;
  - Ryu 2019: 10 compounds, the ScienceDirect 403 of 27 October 2026;
  - Wang 2014: two sites;
  - Fagerholm 2021: 2.0-fold, 185-fold, 117 compounds, the conflict;
  - Hammarlund-Udenaes 2008: 2.96-fold, the assay-comparability pass of 26 October 2026;
  - Fridén 2010: PMID 19756019;
  - Kramer 2012: 0.44, 0.54 and 0.34.

**The registration and the other rows:**

- item 36 holds its 27 October 2026 addition, the "minor"/six/14/20 device counts and the between-laboratory sentence
  quoted at line 216;
- item 37g holds the owner's reason quoted at line 412;
- `[P 16]` is `docs/preregistration.md` line 3446 (per-gene terms and per-tissue constants of the nuclei-to-bulk
  conversion);
- row 9.100 excludes the Fagerholm 2022 preprint;
- row 9.123 (line 243) holds the finding cited at line 258.

**CLAUDE.md:** the owner's rule of 9 December 2026 (line 54) and the uniform-method rule (lines 385-388).

**Code:**

- BioNumbers 115761 is in `graph/compartment_resting_ph.py`;
- Düsterwald et al. 2018 and "typical rest" are in `graph/membrane_potential.py`;
- `configs/kalvass2007_table2.csv` is named by no code, though see N3, row N6, on the count.

**Tables and other places inside the sources:**

- **Metsu et al. 2020, Table 1** (Europe PMC XML) holds 1.56, 4.96, 0.64, 6.61 and "n = 5". The ultrafiltration
  medians (0.88, 0.61) are in the quoted Results sentence, not in Table 1, which is how the record presents them. The
  patient figures 0.44 ± 0.06 and 0.47 ± 0.22 and the terms behind the authors' explanation (chelation, ionised Ca)
  are in the text.
- **Loryan et al. 2013, Table 6** (saved XML, SHA-256 as line 512 gives) is the only table with the caption phrase. It
  has nine compound rows, rat before mouse, and both example pairs. Recomputed, SD over mean is 3.1-27.9 percent and
  5.9-22.2 percent, which the record gives as 3 to 28 and 6 to 22. The protocol sentence at line 211 is in the text.
- **Loryan et al. 2022.** "In this context" follows the "three rats" sentence directly. The citation after
  "considering experimental variability" is reference 42.
- **Fricker 1999.** The label "(mean +/- s.d.; n = 17)" comes directly after the abstract's first plus-minus value,
  with no other plus-minus between, as line 331 says. "rat", "hippocampal slices" and "n = 8" are in the abstract.
- **Gijsen et al.** The abstract holds 32, 28, 37, 108.6, 14.5, 43.3%, -21% and 108%.
- **Open access.** Vazetdinova et al. 2022 is open access (PMC9405422), as line 334 says. Loryan 2013, Loryan 2022 and
  Metsu 2020 are all `isOpenAccess` Y, as line 21 says.

**The record's own arithmetic, recomputed.** All agree with the record's rounding.

| Record says | Recomputed |
| --- | --- |
| 13 percent unbound | 14.5/108.6 = 0.134 |
| 33 percent | (108 + 21)/(2 x 1.96) = 32.9 |
| 0.29 | sqrt(ln 1.09) = 0.294 |
| 0.63 | sqrt(ln 1.49) = 0.631 |
| 0.56 | sqrt(0.63² - 0.29²) = 0.559 |
| 0.77 | ln 4.5/1.96 = 0.767 |
| 0.40 | ln 2.2/1.96 = 0.402 |
| 0.35 | ln 2/1.96 = 0.354 |
| 2.4-fold | 1.56/0.64 = 2.44 |
| a factor of four | 2.00/0.52 = 3.85 |
| about 0.7 | 8 of 9 read as coverage: 0.69 |
| about 1.2, or 2.2 by the printed formula | 121.5 read either way gives 1.215 or 2.215 |

**The pass folder:**

- all 14 MANIFEST hashes recompute equal, and the four reader sidecars match their files;
- the doi.org request for 10.1124/dmd.114.058099 ended at linkinghub.elsevier.com (line 551);
- the three Europe PMC requests answered 200 and hold 1 (XML), 19 and 5 records (line 548);
- `reader/d217411f3eeeb962.txt` holds PMID 38394344's abstract (line 547);
- `P25_check_pages/` and `P25_fix_pages/` exist beside the pass folder (line 502).

**The saved searches** hold the works the record places there:

| Saved search | Result | Work |
| --- | --- | --- |
| `consensus_08` | 5 | Vazetdinova et al. 2022 ("saved search 8") |
| `consensus_08` | 1 | Neher 1992 |
| `consensus_08` | 2 | Barry and Lynch 1991 |
| `consensus_13` | 3 | Kyrozis and Reichling 1995 ("saved search 13") |

**Section cross-references.** Each points to a section that holds what it says:

| Line | Reference | Target |
| --- | --- | --- |
| 20 | section 8 | the routes tried |
| 26 | sections 3.1 and 6 | the between-laboratory figure for grouping by laboratory |
| 27 | 3.1, 3.2 | within-laboratory replicate scatter |
| 28 | 3.1, 4, 6 | the withdrawn statement and inference |
| 29-30 | 3.1 | Metsu |
| 31 | 3.9 | resting potential and chloride |
| 31 | 2, 3.3, 5 | the Loryan 2022 attributions removed |
| 73 and 224 | section 4 | the microdialysis-exception case |
| 244 | section 9 | reference 42 |
| 459 and 465 | section 3.1 | the figures cited |
| 556 | section 7 | the DOIs |
| 562 | section 3.9 | the method comparisons first unreported |
| 575 | section 7 | the "no" rows |

**Not checkable from what is saved:** the PubMed connector searches and identifier conversion of lines 546-547 (N3
above, round-1 point N3), and Kazmi et al. 2026's full text, which the record itself says was not re-read here.
