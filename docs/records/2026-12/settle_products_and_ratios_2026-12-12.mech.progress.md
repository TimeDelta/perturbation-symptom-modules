# Progress log: mechanical check, round 1, of settle_products_and_ratios_2026-12-12.md

Model: Opus 5.5 (CLAUDE.md, "Models", item (3)). Started 12 December 2026.
Scope: (a) each cited work exists; (b) each quotation word for word in its saved source or a second rendering;
(c) each line, section, page, table or file reference points where it says. Support is not judged.

## Steps

1. Log opened. Next: read the record and the files beside it (`_checks.py`, `_checks.txt`, `.progress.md`).
2. Read the record (718 lines), its progress log and the list of files beside it (`_checks.py`, `_checks.txt`). Pass
   folder: scratchpad `fable_queue_1212/SETTLE-PRODUCTS_pages/` (pages/, tools/). Section 8 lists 20 works.
3. Saved copies of the 20 works of section 8: each `<name>.txt` exists with `.txt.json` and `.txt.plain` beside it
   (the record says "a `.json` beside each"; the file is `<name>.txt.json`, a naming detail). SHA-256 of every file
   matches its 16-hex name and the sha256 in its .json; status 200 for all. Identifiers inside the 19 core records
   (pmid, pmcid, doi, journal, volume, first page, year) match section 8's table in every field; the one full text is
   the fullTextXML address of PMC1781438. Script: scratchpad `mech_products/saved_meta.py`, `saved_ids.py`.
   Next: resolve every PMID, PMCID and DOI independently through the PubMed connector.
4. (a) Existence. Europe PMC REST (lite records, read through `experiments/read_public_page.py`, saved under scratchpad
   `mech_products/epmc/`): two PMID queries (17 + 17 identifiers) and three DOI queries (10 + 10 + 13). All 20 works of
   section 8 and the 14 identifiers of the progress log for the works section 8 names as read-not-relied-on or found
   (Fell 1992, Hodgkin and Huxley 1952, Green 1977, Leach 2007, Schwanhaeusser 2011 and its corrigendum 23407496,
   Thiele and Palsson 2010, Robinson 2020, Scholes 2017, Wu 2001, Machado and Herrgard 2014, Veitia 2002, Papp 2003,
   Bar-Even 2011) resolve: PMID found, PMCID as given (or none where none is given), DOI as given, and each DOI query
   returns the same PMID. Second route: PubMed connector `convert_article_ids` on the 12 PMCIDs of section 8 (each maps
   to the PMID and DOI given) and `get_article_metadata` on 10 PMIDs (17173669, 20385728, 23892083, 27789812, 27159581,
   7297851, 6141562, 12037145, 17245371, 27720452): all match, journal, volume and first page as in section 8.
   Author overlaps claimed in section 8 (Bintu 2005 with Buchler 2003; Liebermeister in 2006, 2010, Noor 2013) are in
   the author lists. Script: scratchpad `mech_products/resolve.py`. Next: (b) quotations.
5. (b) Quotations. 72 double-quoted fragments extracted from the record (scratchpad `mech_products/extract_quotes.py`,
   `quotes.json`); 60 are quotations of a source or a repository file and were compared by
   `mech_products/check_quotes_mech.py` (whitespace normalised; ellipses split into ordered segments; printed only
   line, match level and file). 58 match at level 0. Q01 (line 4, question 1 of the analysis) matches only with the
   analysis's bold markers removed. Q15 (line 198, Liebermeister and Klipp) matches only with case folded: the
   source's sentence opens with a capital T, the record writes "the" inside the quotation marks. The 12 others are
   terms or the record's own headings (Models, What was not done, Compound, abstract, full text) or the connector's
   message "PMC sent no full text" (line 704), which has no saved copy; the pass's progress log (step 17) is its only
   record. Next: (c) references.
6. (c) so far: A7 quotation (line 189) is at analysis line 272, inside A7 (262-282). A6 quotation (line 549) is at
   docs/preregistration.md:1749 and the analysis line 252 (A6). Section 4 of the analysis is "Needs a Fable pass"
   (line 708); its Q1 is the question quoted; Q3 (tone, pH), Q6 (reversal), Q9 (held nodes), Q10 (binding and
   clearance), Q11 (membrane potential), Q16 (conserved pools), Q18 (adaptation) are as the record points. O6 at
   analysis line 581. non_sum_aggregators section 1.1 table at lines 216-236, rows 1-15 and 7b; row 2's "one SITE
   over the substrates" (223), row 4's question (225), BRENDA note (226), pole (225), row 7 non-limiting note (229).
   grouped_learned_parameters table row 2 (183, "No law chosen") and section 5 item 4 (546, isozyme flux share).
   Decision rows 9.81, 9.97, 9.112, 9.118, 9.157, 9.167, 9.168, 9.170, 9.171 exist; 37f at preregistration 3130.
7. (c) continued. docs/membrane_potential_constants.md:161 holds the Duesterwald quotation. Bib keys
   dusterwald2018chloride (3286), benet2002changes (2562; its note says the text was not retrieved), smith2010effect
   (1799) exist. docs/study_sheet.md cites Cheng and Prusoff 1973 (line 367) and holds both quoted phrases (56, 368).
   docs/nonlinearity_inventory.md section 1 (line 17) holds the three quoted counts (lines 23-24 and the site row), on
   the build of 21 October 2026 (`v4_enzymes`). configs/physiology_validation_set.csv: the 65-80 per cent phrase is in
   row 4 (citation "Review of PET occupancy, PMC7722687"), the above-80 phrase in rows 2-3 (Farde 1992): as the record
   says. data/processed does not exist in the worktree or the main checkout (the record says "empty"). Human-GEM:
   the held copy is under the MAIN checkout (`/home/user/perturbation-symptom-modules/data/raw/_held_copies_2026-12-04/
   Human-GEM_worktree_copy/model/Human-GEM.yml`), not the worktree; its SHA-256 is daee00ca...c5a904 and its version
   field 2.1.1, as the record says; scripts/fetch_raw_sources.sh:124-127 pins v2.0.1 and its comment gives 12,748 for
   2.1.1. Re-ran the pass's humangem_counts.py on the held v2.1.1 file: output identical to humangem_counts.txt; every
   count in the record (12,748; 5,002; 3,360; 3,673; 584; 129; 713; 3,802; 932; 5,668; 7,746; 7,054; v2.0.1 12,877;
   5,101; 3,366; 3,713; 577; 120) matches. Re-ran `_checks.py`: output byte-identical to `_checks.txt`; every number the
   record attributes to K1-K9 matches it. The record's header says "check ids K1 to K8"; K9 exists and is cited four
   times. Liebermeister and Klipp full text: display equations (3), (4), (5) and (11) exist where the record and the
   script point (structure checked, not content).
8. Correction to step 5's counts (tallied from `quotes_results.json`): 63 fragments were compared, not 60 (37 against
   saved abstracts, 8 against the saved full text, 18 against repository files); 61 match at level 0, Q01 after removing
   bold markers, Q15 with case folded only. The 9 not compared are terms, the record's own headings and the connector's
   message. K9 is cited on three lines (63, 541, 581), not four as step 7 says.
9. (c) continued. The analysis's example (-0.900 against -0.818) is at its lines 187-188, inside A1; its S0 at line 101.
   9.81's quoted count is the second of its four counts. membrane_potential.py's docstring names the conductance
   (parallel-conductance) law and Goldman; the constants K6 uses (20, 70, -72.6, -95.1, -83.8, 145, 14.0) are in the
   file. Departures D1-D4 (departures file 223-300) and open choices C2, C15, C17 (open-choices file 203, 635, 703)
   exist. CLAUDE.md "Models" (271) and the specifying-not-learning rule (64) exist.
   Saves of the works read and not relied on: Fell, Hodgkin and Huxley, Green have 0 characters of abstract (as section
   8 and 9 say); Leach, Schwanhaeusser (1,108 chars), Thiele and Palsson (1,153), Robinson (1,006), Scholes, Wu have
   abstracts. So lines 153 ("run but not read", Thiele and Palsson, Robinson) and 390-391 (Schwanhaeusser, "record not
   read") contradict section 8 (line 684-685, "Read and not relied on") and the pass's log step 20; section 9, which
   both point to, says nothing of either. Line 341-342 points to section 4 for "the degree of monoamine oxidase
   inhibition needed before function changes"; section 4 holds no such case, and section 9 (709-712) says the
   threshold is asserted nowhere. PubMed holds no abstract for Green 1977 (890205), as section 9 says.
   tools/ft1.log: one 500 line for PMC5414049 (18:24:22, last of ft.py's up to four attempts); no log line for
   PMC4912430's 500; ft2.log and ft3.log empty. Section 8 PMCIDs other than PMC1781438 = the 11 listed for retry.
   Repository-held works resolve in Europe PMC: Duesterwald 2018 (30260315), Benet 2002 (11907485), Smith 2010
   (21119731), Cheng and Prusoff 1973 (4202581, the DOI the study sheet links), Farde 1992 (1352677, Arch Gen Psychiatry
   49:538-544 as the csv cites), PMC7722687 (32463584). Publication types: Noor 2013 is indexed as a Review by PubMed and
   Europe PMC and is not in section 8's list of reviews.
   Next: write the report `.mech.md`.
10. Report written: `settle_products_and_ratios_2026-12-12.mech.md`. Blocking 2 (B1 row 10's pointer to a section-4 case
    that is not there; B2 lines 153 and 390-391 say records were not read that section 8, the saves and the pass's log
    show were read). Non-blocking 8 (N1 Q15 capital; N2 K1-K8 range; N3 sidecar name; N4 pass folder not located and
    only in the scratchpad; N5 Human-GEM path is the main checkout's; N6 data/processed absent, not empty; N7 Noor 2013
    indexed as a review; N8 service answers without saved trace). CHECK ENDED. Nothing else edited; nothing committed.
