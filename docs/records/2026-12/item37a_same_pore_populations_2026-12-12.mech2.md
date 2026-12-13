# Mechanical check, round 2, of `item37a_same_pore_populations_2026-12-12.md` and its CSV (12 December 2026)

This round ran on Opus 5.5, under CLAUDE.md "Models", item (3). It made three checks only:

- (a) each cited work exists;
- (b) each quotation is word for word in its saved source or in a second rendering;
- (c) each line, section, page, table or file reference points where it says.

Whether a source supports what it is cited for was not judged.

**What was checked.** The record as it stands after the fix pass of 21:08 UTC: 569 lines, SHA-256 `d08faa02...`. It
was unchanged at the end of this check (21:35 UTC). The CSV (`7e75a90f...`) and the build script (`576ba0c5...`) are
unchanged since round 1 (`git diff HEAD`). Every quotation and reference was rechecked, with the most attention on the
text the fix pass added.

**Tools and pages.** Quotations were compared by script, which printed verdicts only. The tools and their outputs are
in `.../scratchpad/fable_queue_1212/MECH2-SAMEPORE_tools/`: `qcheck2.py`, `csvcheck2.py`, `csvcheck2b.py`,
`counts2.py` and `rebuild/`. The progress log is `item37a_same_pore_populations_2026-12-12.mech2.progress.md`. Two
pages were read with `experiments/read_public_page.py` and saved in `.../scratchpad/fable_queue_1212/MECH2-SAMEPORE_pages/`:

- jbc.org's robots file (`1efefe44...`);
- Crossref's record for 10.1073/pnas.011370498 (`08a8aaf3...`), with the redirect chain in its sidecar.

Nothing else was edited.

## Verdict

There are two blocking findings, both one-line text fixes. Round 1's four blocking findings are fixed in the record.
Every quotation the fix pass added is word for word in the source it is attributed to. Every number of the new range
table recounts from the CSV. The CSV is still reproduced byte for byte by its script.

## Blocking

1. **Section 11, line 538: the refused jbc.org address is not Seharaseyon et al. 2000's.**
   - **What the record says.** The address is `www.jbc.org/article/S0021-9258(19)83275-0/fulltext`. The pass's
     progress log (line 100) has the same address.
   - **The paper's identifier.** PubMed's record for PMID 10837494 gives the publisher identifier
     S0021-9258(19)83278-7 (PubMed connector, 21:28 UTC, [DOI](https://doi.org/10.1074/jbc.275.23.17561)). The pass's
     own saved Europe PMC record (`5f25b06a...`) links `www.jbc.org/article/S0021925819832787/pdf`. So the request of
     19:50 went to another article.
   - **The outcome holds.** jbc.org's robots file was read at 21:29 UTC and evaluated with the reader's own
     `robots_file_allows`. It disallows the paper's own address too. "Not read" in section 6 (line 385) therefore
     stands.
   - **Fix.** Give the paper's address, and say that the request of 19:50 went to the wrong identifier and that the
     robots file read on 12 December 2026 disallows the paper's own address as well.
2. **Section 4, lines 302-303: "the five crossing rows ... the count carries them as the difference between 98 and
   89".**
   - **What the rows give.** The five rows that cross two reactions (three K2P, Kir4.1/5.1 with Kir2, GABA_A-rho with
     GABA_A) take 98 to 93.
   - **Where 89 comes from.** It is reached only with the other three unruled rows as well (TRPV1 with TRPV3; Kv2 with
     Kv10 and Kv11; Kv2 with Kv3), which section 3's own sequence counts (95, 94, 91, 90, 89). `counts2.py` reproduces
     that sequence from the CSV.
   - **Fix.** Either "the eight unruled crossing rows ... between 98 and 89", or "the five ... between 98 and 93".

## Non-blocking

3. **Line 152: "the Kv set would hold 20 genes".** This holds for the 89 and 85 rows: Kv2 12, Kv3 3, Kv10 2 and Kv11 3.
   The sentence comes right after the 82 variant, where Kv3.4 and Kv4 join and the set holds 24.
4. **Line 146: the range table states ruling 1's standard as co-assembly "in native tissue".** Ruling 1's words
   (rulings draft, line 346) and the record's own lines 43, 105 and 186 say "in neurons". This is a paraphrase, not a
   quotation, and the row is not counted.
5. **Lines 153-155: the search behind the crossings is not on disk.** The record says the crossings "come from a
   search of the saved UniProt subunit comments of all 197 pore genes". The fix log (step 6) says that script was not
   kept, so the search cannot be re-run from the record. The Fable recheck's log (step 2) reports its own scan finding
   the same crossings. This check only confirmed that each quoted crossing is in the entry named.
6. **Line 376: "the mechanical check's saved page" gives no path.** The page is
   `.../scratchpad/fable_queue_1212/MECH-SAMEPORE_pages/08a8aaf3...`, outside the repository.
   - **What that page holds.** It is the Cui record (DOI 10.1073/pnas.98.2.729, four authors, volume 98, pages
     729-734). Its sidecar names only the final address, so the 301 the record cites is not recorded beside it.
   - **The redirect.** This round's request of `works/10.1073/pnas.011370498` (21:33 UTC) got the 301 to
     `works/10.1073/pnas.98.2.729` and the same bytes (`MECH2-SAMEPORE_pages/08a8aaf3....json` holds the chain).
   - **Fix.** Either path closes the reference.
7. **Round 1's non-blocking findings are unchanged in the record.** The fix pass applied none of them, as its log says.
   They are listed here with their present line numbers:
   - Round 1's 5: line 237, "potassium transport channels" in quotation marks, where Reactome's name has a capital P.
   - Round 1's 6: line 424, "mural cells first" in quotation marks, which is the record's own phrase.
   - Round 1's 7: CSV line 99, where the Nax quotation matches only once β is spelled "beta".
   - Round 1's 8: lines 398 and 543, "PMC sent no full text", where the connector's reply was not saved.
   - Round 1's 9: line 21, "`data/processed` is empty". The directory does not exist in the main checkout or in this
     worktree.
   - Round 1's 10: references outside the repository with no path: the 7 December sheet, the 27 November report and
     copies, and the 28 November `values.checked.csv`.
   - Round 1's 11: the published correction to Tien et al. 2013 (PMID 27621452), which PubMed still shows and the
     record does not mention.
   - Round 1's 12: section 12 item 6 (lines 568-569) does not name the committed file that holds PMC5599801
     (`docs/records/2026-11/item37a_pass_check_2026-11-28.md`, line 349).
   - Round 1's 13: the works named with no identifier.
   - Round 1's 14: CSV line 58, the GABA_A note's quotation, which is in GABRR1's entry and does not say so. The
     record's new line 286 attributes the same quotation to GABRR1 correctly.
8. **The PubMed connector's notice.** Its results carry a notice addressed to the tool's user, asking that PubMed be
   named and each DOI linked. It was not acted on beyond doing that here.

## What was checked and held

### (a) Works

- **PMIDs.** The PubMed connector (`get_article_metadata`, 21:28 UTC) resolved all 21 PMIDs of the record, the CSV's
  15591059 and 23576756, and 38123150. Each resolves to the work named, with the authors, journal, year, volume and
  pages that section 10 gives.
- **Cui et al. 2001.** PMID 11136227: PubMed gives doi 10.1073/pnas.98.2.729 and pii 011370498. The PMC ID converter
  gives 10.1073/pnas.011370498, and the saved PMC page `22781e01...` prints only that form. So section 5 item 11 and the
  section 10 row now state the three renderings correctly. Line 378 says the CSV carries the PMC form, which it does.
- **PMCIDs.** All 12 PMCIDs were run through `convert_article_ids` (21:30 UTC). Each is the work named. PMC5599801 is
  PMID 28784597, as item 11 says.
- **DOIs.** Every DOI of the record and the CSV is the DOI PubMed or the converter gives for its PMID. Kim et al.
  2005's differs in case only.

### (b) Quotations

- **The record.** 96 quotations were checked. One was not found: line 491, which is proposed wording in option E (b)
  and not a quotation.
- **UniProt strings the fix pass added.** Each is in the entry of the gene named: KCNQ4, KCNH2, KCNK9, HCN3, CHRNA7,
  TRPC4, KCNV1, P2RX4, KCNQ5, SCNN1D, KCNK1, KCNK18, KCNJ16, GABRR1, TRPV1, KCNB1, KCNC1, KCNV2, KCNK6, KCNK7 and
  KCNC4.
- **The fixed sentence of lines 86-90.** "Homotetramer" is in KCNA3 and KCNA10 and in none of KCNH3, KCNH4, KCNH8 or
  KCNJ14. "homo- or heterotetrameric complex of pore-forming alpha subunits" is in KCNH3, KCNH4 and KCNH8. KCNJ14's
  subunit field is empty in `fecc18d2...` and in the 27 November `0391c2e1...`.
- **Papers.** Cui's sentence is in the PMC page. Tien's is in the 28 November PMC copy (`760f7037...`) and the
  `values.checked.csv` cells.
- **Repository documents.**
  - 37a (v)'s words are in `docs/preregistration.md`, inside part (v). The fix of round 1's finding 2 holds.
  - "2 to 4 of 47 populations" is at preregistration line 2983.
  - "unless sources show the two co-assemble in neurons" and "three populations by the same rule" are in the
    rulings-draft section 11 (lines 344-347).
  - "Nav, Cav1, ... AMPA" is in section 12 (line 711).
- **TCDB quotations.** All are on the saved family pages. The ANO6 ones match the rendering in which inline tags
  become spaces.
- **The CSV.** All 144 distinct (label, quotation) pairs of the evidence column are in the source the label names.
  This includes 101 UniProt pairs, each found in the labelled gene's entry with the accession matching. The 26
  quotations of the other columns are all found.

### (c) References

- **Counts.** `counts2.py` recounted them from the CSV:
  - 98 strict populations, 14 of them on more than one reaction. These are exactly the 14 the same-pore rows cover,
    so "complete for the populations of the strict column" holds.
  - 56 at the reaction grain and 53 with the splits undone.
  - The seven partnerless genes are singletons, and the subfamily grain gives 92.
  - The range sequence is 95, 94, 91, 90, 89, 88, 87, 86, 85, then 84, 83, 82.
  - The units are Kv 13, Nav 9, Cav1 4, the TRP reaction 12, `RCT_1299304` 3, and the 17 G beta and gamma genes. The
    fix of round 1's finding 4 holds.
- **Section 4.** Every gene-to-reaction cell of the crossing table matches the CSV. Three unruled crossings lie inside
  one reaction, as tie-break 3 says. Each crossing is recorded in the CSV from at least one side, in a partner, note or
  evidence cell.
- **GTEx.** The values were recomputed from the pinned file (`b951fd32...`, 13 brain tissues): SCN4A 0.27, SCN5A 0.80,
  SCN10A 0.01, SCN11A 0.41, CACNA1S 0.50 and KCNA10 0.00. The values of section 5, items 3, 9 and 10 hold as well.
- **Cross-references.**
  - `.check.md` has B1, B2 and, in its section 2, point 4 on the 92 variant, so "the check's point 2.4" holds.
  - `.mech.md` findings 1 to 4 are its blocking list, and `.fix.progress.md` exists.
  - In the rulings draft, ruling 1 is K_ATP, ruling 2 the anoctamins and ruling 3 Nax.
  - 37a (v) names alpha-7, TRPC1/4, TRPC1/5, K_ATP, the anoctamins and Nax, so "apart by ruling (37a (v))" holds.
  - The internal section and item references hold.
- **Saved pages.** All 25 saved pages of the pass hash to their sidecars, and section 10's hash prefixes name the
  right pages. Section 11's counts match the folder: 8 PMC pages, 3 TCDB pages, 8 UniProt requests, 5 Europe PMC
  records and 1 `fullTextXML`. Round 1 counted 26; the folder holds 25.
- **The build script.** Run again in scratch with its output paths redirected, it reproduces the CSV byte for byte.
