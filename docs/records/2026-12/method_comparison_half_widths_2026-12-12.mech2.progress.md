# Mechanical check round 2: progress log

Record: `docs/records/2026-12/method_comparison_half_widths_2026-12-12.md` (58,724 bytes at start, mtime 21:45).
Run on Opus (CLAUDE.md, "Models", item (3)), 12 December 2026. Checks (a) existence, (b) quotations word for word,
(c) line, section, page, table and file references. Support is not judged.

## Steps

1. Started. Listed the record and files beside it: `.check.md`, `.check.progress.md`, `.fix.progress.md`, `.mech.md`,
   `.mech.progress.md`, `.progress.md`, `.recheck.md`, `.recheck.progress.md`, `_inventory.csv`, `_inventory.md`,
   `_inventory.progress.md`. Next: read the record.
2. Read the record (579 lines), the round-1 check (`.mech.md`), the fix log (`.fix.progress.md`) and the recheck
   (`.recheck.md`). Snapshot of the record taken for this check:
   `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/mech2_P25/record_snapshot.md`,
   SHA-256 de6a59562564ec29f5e022aaef784cc2650d212c84b8fe728657b0bd9c20951d. Identifiers in it: 31 PMIDs, 9 PMCIDs,
   35 DOIs. Next: resolve them through Europe PMC (shell reader) and the PubMed connector.
3. Identifiers resolved, 12 December 2026 (shell reader to Europe PMC REST, all answered 200; saved in
   `.../scratchpad/mech2_P25/pages/`): `f0d9a2bea6905895.txt` (31 PMIDs, core; all 31 found), `75826d54b3eaeb2d.txt`
   (9 PMCIDs; 8 found, PMC2269376 not returned), `d152cb2b6a0fc6a6.txt` (35 DOIs; all 35 found, each to the work the
   record names), `b041bf28d2a9b545.txt` (works cited without identifiers: Kurz 1977 PMID 578456, Barry and Lynch 1991
   PMID 1715403, Düsterwald 2018 PMID 30260315, Neher 1992 PMID 1528115, Kyrozis and Reichling 1995 PMID 7540702, Barré
   1985 PMID 3917383). PubMed connector `convert_article_ids`: PMC2269376 -> PMID 10358119, DOI
   10.1111/j.1469-7793.1999.0791s.x (so the Fricker PMCID resolves through NCBI; Europe PMC's record of PMID 10358119
   carries no PMCID); PMC7378073 -> 32703975; PMC3602653 -> 23336814. Every PMID-DOI and PMID-PMCID pair in the record
   names one work. Years: the four online-date years of round 1's N4 are unchanged (Li 2025/2026, Noh 2020/2021, Wang
   and Williams 2012/2013, Freeman 2022/2023), Gijsen still "2024/2025"; "Van herteryck" (line 503) still lower-case h.
   Next: fetch Europe PMC renderings for the new quotations (Metsu full text XML; abstracts of the Consensus-read works).
4. Second renderings saved (shell reader, Europe PMC, 200): Metsu et al. 2020 full-text XML
   `mech2_P25/pages/0a40f3120012fa63.txt` (SHA-256 0a40f312...cae60, 99,408 bytes); core records with abstracts for
   PMIDs 36034500, 7540702, 1528115, 3917383, 578456, 23312388, 33262223, 39039053, 37592774, 30115648, 35981302
   (`mech2_P25/pages/c6fe864f226fafb3.txt`).
5. Quotations compared by script (`mech2_P25/scripts/sources.py`, `check_quotes.py`, `diffkind.py`; results in
   `quote_results.json`; no source text printed). 116 double-quoted strings (232 marks); 11 are the record's own
   labels (Q002, Q007, Q009-Q012, Q047, Q111-Q113, Q116). Each of the 105 quotations was compared with the source the
   record attributes it to, in every saved rendering of that source. All 105 are word for word in the attributed
   source: 98 exactly (whitespace normalised) in at least one primary rendering, and 7 up to markup or case only: Q003
   (row 9.154, bold markers), Q024 (item 36, bold markers), Q030 (Metsu XML, an entity or tag), Q032 (Metsu formula,
   subscript written `_UF/ED_`; exact in the fix pass's hand excerpt), Q046 and Q081 (sentence-initial capital), Q088
   (`K_i_` subscript). Q028 (Dimitrijevic) is exact in Consensus and in Europe PMC once `<sub>` tags are removed. The
   new quotations of the fix (Metsu full text and abstract, Fricker abstract, Vazetdinova, Kyrozis and Reichling,
   Loryan 2022 context sentence, row 9.154 fragments) all match. Two corrections to earlier rounds: round 1's N1 does not stand (the Dimitrijevic sentence is in the
   Europe PMC abstract once its `<sub>` tags are removed); the recheck's N2 does not stand as worded (the Vazetdinova
   abstract has "~10-20%" with a hyphen in both renderings; the en dash is in another section of the Consensus record).
   Next: (c), line, section, table and file references.
6. (c) begun. Row 9.154 (`docs/open_decisions.md` line 264): `[P 25]` owes two things, an inventory and "a Fable pass
   for method-comparison studies ..." (the second), as line 3 says; condition "(1)" holds the line-35 quotation and
   condition "3." holds the line-37 one; the row cites ruling C9 and "at ambient temperature" (line 183). Line 3's
   "queue item 15": the owner's Claude Docs "Fable research queue" (https://claude.ai/artifact/9TFWcigzyTeBUqqHqG9fq1,
   Queue tab, rev 24, read through the Docs connector, search "P25") has a row numbered 15, P25, "9.154's search for
   method-comparison studies that would give a half-width, owed before the 37g build". So round 1's N8 is resolved:
   the reference points where it says. Next: section cross-references, then file, table and repository references.
7. (c) repository and file references. Inventory headings 3.1-3.10 match the mapping at record lines 64-68 (no 3.11 or
   3.12); inventory line 68-70 (71 values, 4 in tables the code reads), line 110 (species counts: also "not stated 3",
   round 1's N9, unchanged), section 4 (b) (one kind named), line 186, 238-239 (123 label rows, 125 Lombardo values).
   `configs/kalvass2007_table2.csv`: 136 rows; fu,plasma 34 (33 with a plus-minus), fu,brain 34 (34), Kp,brain 68 (0);
   no code names it (round 1's N6, unchanged). Section 7 "Held" column: all 40 rows agree with `docs/references.bib`
   (identical to origin/main dfa740dc); every identifier of every "no" row, PMIDs resolved here included, is absent from
   the file. Bib notes: Kazmi (eleven, 20, 14, full text 27 October 2026, the device figure), Ryu 2019 (10 compounds,
   ScienceDirect 403, 27 October 2026), Wang 2014 (two sites), Fagerholm (2.0-fold, 185-fold, 117, conflict),
   Hammarlund-Udenaes (2.96-fold, assay-comparability pass, 26 October 2026), Fridén 2010 (PMID 19756019), Kramer (0.44,
   0.54, 0.34): all present. Item 36 holds the 27 October 2026 addition and the six/14/20 device counts. Row 9.100
   (line 220) excludes the Fagerholm 2022 preprint and also names the assay-comparability pass (round 1's N7, unchanged).
   Row 9.123 (line 243) holds the brain-to-plasma finding. `[P 16]` is `docs/preregistration.md` line 3446 (per-gene
   terms, per-tissue constants, the nuclei-to-bulk conversion). BioNumbers 115761 is in
   `graph/compartment_resting_ph.py` line 39; Düsterwald et al. 2018 and "typical rest" in `graph/membrane_potential.py`.
   New: record line 437-438 attributes to "the inventory's finding that the transcriptions carry no method column"; the
   inventory says "no spread column" (line 93) and nothing about a method column. The transcription's header
   (`experiments/exposure_sources/make_lombardo2018_csv.py` lines 21-24) indeed has no method column but has
   `reference`, `source_comments` and `source_notes`.
8. (c) source-internal references. Metsu et al. 2020 Table 1 (XML) holds 1.56, 4.96, 0.64, 6.61 and "n = 5"; the
   ultrafiltration medians are in the quoted Results sentence, not in Table 1, as the record has it; patient figures
   0.44 ± 0.06 and 0.47 ± 0.22, "chelat" and "ionised Ca" present. Loryan 2013 Table 6 (saved XML, SHA-256 as line 512
   gives): the only table with the caption phrase, nine rows, rat before mouse, 46.6 (1.8) and 777 (217) present, SD
   over mean 3.1-27.9 percent and 5.9-22.2 percent; the protocol sentence is in the text. Loryan 2022: the citation after
   "considering experimental variability" is (42); "In this context" follows the "three rats" sentence directly.
   Fricker 1999: the "(mean +/- s.d.; n = 17)" label follows the abstract's first plus-minus value directly; rat,
   hippocampal slices, n = 8 present. Vazetdinova 2022 is PMC9405422, open access (Y). Gijsen abstract holds 32, 28,
   37, 108.6, 14.5, 43.3%, -21%, 108%. Arithmetic recomputed: 0.134, 32.9, 0.294, 0.631, 0.559, 0.767, 0.402, 0.354,
   2.44, 3.85, 0.69 (8 of 9 as coverage); all as the record states. Pass folder: 14 MANIFEST hashes recompute; 4 reader
   sidecars match; the doi.org request for 10.1124/dmd.114.058099 ended at linkinghub.elsevier.com; Europe PMC
   requests hold 1 (XML), 19 and 5 records; `d217411f3eeeb962.txt` holds PMID 38394344's abstract; consensus_08 result 5
   is Vazetdinova, result 1 Neher, result 2 Barry and Lynch; consensus_13 result 3 is Kyrozis and Reichling. Section
   cross-references (lines 20, 26-31, 73, 224, 244, 381, 459, 465, 556, 562, 568, 575) all point to sections that hold
   what they say. Round 1's N2, N3, N4, N5 still apply to unchanged text. Next: write the report.
9. Report written: `method_comparison_half_widths_2026-12-12.mech2.md`. Nothing blocking. Non-blocking: N1 (lines
   437-438 attribute "no method column" to the inventory, which says "no spread column"); N2 (round 1's N1 and the
   recheck's N2 do not stand; round 1's N8 resolved); N3 (round 1's N2-N7 and N9 still apply to unchanged text); N4
   (PMC2269376 indexed by NCBI, not by Europe PMC); N5 (seven quotations match up to markup or case). No other file
   edited. Done.
