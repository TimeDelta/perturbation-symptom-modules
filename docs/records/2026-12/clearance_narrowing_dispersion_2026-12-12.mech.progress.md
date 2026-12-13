# Mechanical check, round 1: progress log

Record: `docs/records/2026-12/clearance_narrowing_dispersion_2026-12-12.md`, checked 12 December 2026 on Opus
(CLAUDE.md, "Models", item (3)). Scope: (a) each cited work exists; (b) each quotation is word for word in its saved
source or a second rendering; (c) each line, section, page, table or file reference points where it says. Support is
not judged. Quotations are compared by a whitespace-normalising script that prints match or not, never source text.

## Log

- Step 1: started. Next: read the record and the files beside it.
- Step 2: read the record (397 lines), the pass's progress log and the folder of saved pages
  (`<scratchpad>/fable_queue_1212/DISP_pages/`, 27 page files each with a `.json` sidecar, plus
  `consensus_search_1_2026-12-12.txt` and `elasticities_output.txt`). Next: list every PMID, DOI and PMCID cited and
  resolve them through the PubMed connector.
- Step 3: the record cites 26 PMIDs, 23 DOIs and 5 PMCIDs. All 26 PMIDs resolved through the PubMed connector
  (get_article_metadata, two batches of 13, 12 December 2026). Every DOI and PMCID the record pairs with a PMID is the
  one PubMed holds for it; 6716274 and 7902258 have no DOI in PubMed, as the record says; 39564109 is typed "Review";
  40245582 is the erratum to 39013583; 599411 has no abstract; Jones et al. 1984 is J Pharmacol Exp Ther 229(2):522-6.
  First authors and years match the record's labels. Calvier et al. 2017 is cited without an identifier (through the
  check of 28 November). Next: second index (Europe PMC) for the DOIs and PMCIDs; then quotations.
- Step 4: every page file in the folder has a sidecar whose `sha256` matches the file (recomputed); each sidecar holds
  address, time and status. `consensus_search_1_2026-12-12.txt` has no sidecar. Each Europe PMC record file holds the
  PMID the record's section 8 assigns to it (25 of 25 mapped; the full-text XML 715912df0dbaa1de.txt carries PMID
  39564109, PMC11574206 and the DOI, with a CC BY 4.0 licence address in its licence element). Europe PMC holds a DOI
  for 6716274 (10.1016/s0022-3565(25)21990-5) and for 7902258 (10.1016/s0090-9556(25)08184-x), which PubMed does not.
  Two saved files are not cited by the record (afc1f9860fb7efc1.txt, PMID 38522769; 71e7da3e657e937d.txt, a search).
  Next: compare the 67 quoted strings of the record with their sources by script (match or not only).
- Step 5: quotations of third-party sources (29 quoted strings, one of them against two renderings): script
  `<scratchpad>/mechcheck_disp/compare_quotes.py` (whitespace-normalised; then markup, underscore and quote-mark
  normalised). All 30 comparisons MATCH. 24 match on whitespace alone; Q17 and Q46 differ only in the inner quote
  marks (single in the record, double in the source); Q20 only in inline tags; Q35 (D_N) and Q37 (E_H) only in
  subscript markup rendered as an underscore. The elided word of Q38 is "differences", as the record says; the elision
  of Q43 removes one word. Next: quotations of repository files.
- Step 6: quotations of repository files (script `<scratchpad>/mechcheck_disp/repo_quotes.py`): the Benet rows (Q01-03,
  Q07-09, Q18-19, Q21, Q26, Q66) are in `docs/records/2026-10/drug_entry_nodes.md` L256-257 and in the docstring of
  `experiments/tabulate_drug_routes.py` L5-6; the fourth row (Q29) in drug_entry_nodes.md L256; the section title
  (Q05) at drug_entry_nodes.md L242; Q10 at `docs/preregistration.md` L3369; Q60 at drug_entry_nodes.md L277; Q61 at
  `docs/generated/drug_exposure_table.md` L43; Q62 at CLAUDE.md L25; Q16 in the P5 record's title. Q06 is found only in
  `experiments/build_drug_exposure_table.py` L5-6, a file the sentence does not name. Q56 matches the table's L58 apart
  from the capital of its first word. Q63 ("most permissive label route") is not word for word anywhere checked; the
  nearest is "most permissive route any of its labels names" (`experiments/tabulate_drug_routes.py` L146). Q11 (the
  brief) is in no saved file; not checkable. Next: references to sections, tables, lines, files and the script output.
- Step 7: references checked so far. Item 37k is at `docs/preregistration.md` L3360-3402 (dated note of 7 December:
  enzyme to medication, sign -1; `[P 15]` registered and not built). `[R 3]`'s ladder with range as bounds is in item 37
  (ruled 3 December 2026). The 28 November check (`docs/records/2026-11/item37k_pass_check_2026-11-28.md`) holds
  Calvier 2017 Eqs. 1-6 (row 1), 0.17 adopted by citation, 0.12-0.35 as the range read, part 2 on its library list;
  it does not say "closed boundaries" (nor does its saved Calvier copy contain "closed" or "boundary"). The Sodhi
  2020 abstract is in that check (its question 5, "belongs beside it") and in `docs/references.bib`; it is not in item
  37k or decision 9.133. The P5 record at f586855e and at HEAD 4a0b3c72 (unchanged between them): no hit for
  "dispersion", "narrow", "stirred", "extraction ratio"; one "37k" (title); section 5 "How the rows were made, and
  what a row means" (L142); the 12 December block (L571); `fraction_or_size` and question O6 with the three kinds.
  `docs/records/2026-10/drug_entry_nodes.md` L242-277 holds the section (added 10 October 2026, commit 5ec36ef9),
  the four Benet rows, Hochman Table 2 with its oral nonhepatic cell, the "my inference" sentence and the product
  sentence. `docs/generated/drug_exposure_table.md`: 222 medications of v4; 62 carriers, 45 with E; route x class
  table gives IV 8/4/4, other past first pass 3/4/2, oral or local 8/7/2; 6 high past the first pass; 48 B:P missing,
  15 above 1: all as the record says. But the table was committed with this content on 12 October 2026 (b87313c0;
  first 11 October, 351f2351); 27 November 2026 (12b05b04) is a pure rename into docs/generated/. Numbers attributed
  to abstracts in section 4 (23 items) all found in the saved abstracts. Rerun of the pass's script: output identical
  to the saved `elasticities_output.txt`. Next: compare the record's tables and inline numbers with the output.
- Step 8: the record's two elasticity tables (6 x 6 cells each) equal the script output cell for cell; the inline
  numbers of sections 0, 2, 3, 4, 5 and 6 are in the output (limit check, finite change, thresholds, CLint
  elasticities) or follow from it by the script's own functions (E 0.831 where the intravenous elasticity reaches
  0.70 at D_N 0.17: "near E 0.83" holds). The Jones inference of section 4 (R near 1.1; 7.4-, 4.0- and 1.3-fold) is
  not in the script or its output; reproduced here with the script's functions as R 1.105 and 7.42, 3.97 and 1.33.
  Calvier et al. 2017 resolved (PMID 27510367, PMC5315734, Clin Pharmacokinet 56:273). The record's dispersion
  equation was not compared symbol by symbol with Calvier's LaTeX (one equation of the saved copy holds its tokens).
  The Consensus search file lists all four works the progress log says it found, two of which are not in the record's
  works table. No saved refusal for Mehvar's publisher page is in the pages folder. Internal section references
  (sections 1-7) all point where they say. Next: write the report.
- Step 9: report written, `clearance_narrowing_dispersion_2026-12-12.mech.md`: nothing blocking, eleven non-blocking
  findings (N1-N11). Check finished, 12 December 2026.
