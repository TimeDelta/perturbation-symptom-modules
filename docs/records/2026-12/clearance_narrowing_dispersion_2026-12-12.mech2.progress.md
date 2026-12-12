# Mechanical check, round 2: progress log

Record: `docs/records/2026-12/clearance_narrowing_dispersion_2026-12-12.md` as corrected by the fix pass (480 lines,
file time 21:23), checked 12 December 2026 on Opus (claude-opus-5-5; CLAUDE.md, "Models", item (3)). Scope: (a) each
cited work exists; (b) each quotation is word for word in its saved source or a second rendering; (c) each line,
section, page, table or file reference points where it says. Support is not judged. Quotations are compared by a
whitespace-normalising script that prints match or not, never source text. Scratch scripts in
`<scratchpad>/mechcheck_disp2/` (`<scratchpad>` = `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad`).

## Log

- Step 1: started. Read the record (480 lines), the round 1 report and log (`.mech.md`, `.mech.progress.md`), the
  fix pass's log and the recheck log. The pages folder `<scratchpad>/fable_queue_1212/DISP_pages/` now holds 31 page
  files with sidecars plus the Consensus search and the script output. Next: list every identifier in the record.
- Step 2: the record cites 32 PMIDs (26 of round 1 plus 6747843, 2328552, 2722116, 1602383, 10702884, 10497145),
  26 DOIs and 5 PMCIDs. PubMed connector `convert_article_ids` (12 December 2026): all 32 PMIDs returned as records,
  with the PMCID and DOI the record gives for the five PMC works. Europe PMC REST, one lite search for the 32 plus
  Calvier 2017 (27510367), saved by `experiments/read_public_page.py` as
  `<scratchpad>/mechcheck_disp2/epmc/2ee47b34c2b3b73e.txt` (hitCount 33). Script `scripts/ids.py`: every row of
  section 8 matches Europe PMC on first author, year, DOI and PMCID (Diaz-Garcia differs only by the accents).
  Next: PubMed's side of the DOI claims for the new works.
- Step 3: PubMed connector `search_articles` by DOI: 10.1038/clpt.1990.56 -> 2328552; 10.1111/j.1472-8206.1989.tb00667.x
  -> 2722116. `get_article_metadata` for 6747843 and 1602383: PubMed holds no DOI for either (as the record says);
  6747843 is J Pharmacol Exp Ther 230(2):474-7, 1602383 is 261(3):1181-6 (as the record says); PubMed's text of
  1602383 ends with its 250-word truncation marker. Europe PMC holds 10.1016/s0022-3565(25)21564-6 and
  10.1016/s0022-3565(25)11136-1 for them, the strings in the record. 10702884 (Bramer 1999, Clin Pharmacokinet) and
  10497145 (Takahashi 1999, Drug Metab Dispos) exist in both indexes. Next: saved-page sidecars and mapping.
- Step 4: the 31 page files of the pages folder each have a sidecar whose `sha256` matches (recomputed), status 200;
  the four added by the fix pass (`58d82a6c62bc186d.txt` 6747843, `a0ed7c8009eb0613.txt` 2328552,
  `4d505b113e796c25.txt` 2722116, `17fc29e00199f866.txt` 1602383) hold the PMID section 8 gives them. Still no sidecar
  for `consensus_search_1_2026-12-12.txt` (round 1 N8). Two saved files still uncited (`afc1f9860fb7efc1.txt`,
  `71e7da3e657e937d.txt`). For the two connector-only works, Europe PMC core records saved by the reader as a second
  rendering: 10702884 -> `<scratchpad>/mechcheck_disp2/epmc/2df6b1c3b3731b0c.txt`, 10497145 -> `57caa1c39dce6f14.txt`.
- Step 5: quotations, script `scripts/quotes.py` (86 double-quoted strings; each searched in every saved page, the two
  new Europe PMC records and 14 repository files; level 1 = whitespace only, 2 = also markup, quote marks,
  underscores, dashes, 3 = also case) and `scripts/diag.py` (which single normalisation suffices; elided word counts).
  Output `<scratchpad>/mechcheck_disp2/quotes_out.txt` (ids and levels only). Third-party quotations: all match in
  the saved source the record names; new since round 1: Q20, Q21 (36195337, tags only), Q39 (36732075, now quoted in
  full, tags only), Q45-Q47 (6747843), Q48-Q51 (3379592; Q48's elision removes one word), Q52-Q53 (2328552), Q77
  (1602383), Q78 (10702884: in the Europe PMC rendering, the record's copy being the connector's), Q79-Q80 (2722116).
  Repository quotations: as round 1, Q06 only in `experiments/build_drug_exposure_table.py` (N3 stands), Q82 "most
  permissive label route" in no file (N1 stands), Q11 the brief (N4 stands), Q65 case only. Q83 (L408) "carry the range
  as bounds" is in no file; the ruling's words are "carried with its range as bounds" (`docs/preregistration.md` L3354).
  Next: rerun the script and check every number and reference.
- Step 6: numbers. The pass's script (now six models, D_N 3.03 added, and a limit check; standard library) rerun:
  output byte-identical to the saved `elasticities_output.txt` (`<scratchpad>/mechcheck_disp2/rerun_output.txt`).
  Script `scripts/tables.py`: both tables of section 3 equal the output, 72 of 72 cells. Inline numbers of sections 0,
  2, 3, 4, 5, 6, 7 and 9 are in the output (0.55/0.70; 0.25 and 0.04983; 0.87, 0.76, 0.61, 0.37; thresholds 0.24,
  0.47, 0.70, 0.89 and 0.30, 0.56, 0.78, 0.93; -0.10 against -0.50; +0.21 to +0.55; -0.13 to -0.50; -0.93 to -0.12;
  -1.04 to -2.41; -1.50, -2.04). Script `scripts/inline.py`: "near E 0.83" = 0.831; the Jones inference reproduces
  only with the record's oral formula of section 2 (R 1.105; 7.42, 3.97, 1.33-fold; none well-stirred); with the
  single-pass outflow f_u x C_in x F it would read R 1.178 and 5.41, 2.70, 0.82-fold, so which quantity was used is
  not written in the record or the script (round 1 N7 stands). The Lalonde caution: 1.2^-0.498 = 0.913 and
  1.2^-1.042 = 0.827, "about 9%" and "about 17%" as the record says (the exact finite changes are 0.905 and 0.813).
  Script `scripts/numbers.py`: every number and term the record attributes to the saved abstracts is in them,
  including the fix pass's (9 to 14 ml/min, 13 of 14, eight livers, 16 and 32, 10 young and 10 older, 6 days,
  20-fold, 4-fold). Next: repository and internal references.
- Step 7: references. The check (.check.md) holds B1 (L52), B2 (L68), B3 (L88) and its B3 query returning Belpaire
  1989 (L94-107), with the Lalonde caution at L104. The pass log holds the hand checks (L40), the planned human
  search with none logged (L86-88), the HTTP 500 twice and the connector "no full text" (L122-124), the Mehvar robots
  refusal with no saved copy (L124-125; round 1 N10 stands) and the four Consensus finds, two not in section 8
  (L127-128; N9 stands). Item 37k is at docs/preregistration.md L3360-3402, registered 23 November 2026 (a0582b97);
  its 7 December note gives the clears edge as enzyme to medication with sign -1 and the universal clearance node as
  registered and not built; the record's wording matches. [R 3]'s ladder is ruled in item 37 (L3354), option (iii),
  "carried with its range as bounds" (the record's L408 quotes it as "carry the range as bounds", not in any file:
  N-R3 below). The 28 November check holds Calvier Eqs. 1-6, 0.17 adopted by citation and most likely a rat fit,
  0.12-0.35 the range read, no human D_N, part 2 on the library list. Sodhi 2020 is in that check and in
  references.bib, not in item 37k or decision 9.133 (round 1 N5 stands). The P5 record is unchanged since f586855e;
  no hit for dispersion/narrow/stirred/extraction ratio, one "37k" (title); section 5 at L142, the 12 December block
  at L571, fraction_or_size and O6 present (round 1 N4 stands). drug_entry_nodes.md L242-277 holds the section, the
  four Benet rows, Hochman Table 2 with its oral nonhepatic cell, the inference and the product sentence.
  drug_exposure_table.md: 222, 62 carriers, 45 with E; route x class 8/4/4, 2/1/0, 8/7/2, 3/4/2; 6 high past the
  first pass; 48 B:P missing, 15 above 1; the content was committed 11-12 October 2026 and renamed on 27 November
  (round 1 N2 stands). The four human queries of section 6 repeated on the PubMed connector: query 1 -> 2328552,
  1602383; queries 2, 3 -> 0; query 4 -> 10702884, 10497145, the counts and PMIDs the record reports. Done; report
  written. Nothing blocking; non-blocking findings carry round 1's open ones forward and add one (the [R 3] quote).
- Step 8: wrote `clearance_narrowing_dispersion_2026-12-12.mech2.md`. Nothing blocking; twelve non-blocking findings
  (N1-N11 carried from round 1 and re-verified, line numbers moved by the fix; N12 new: "carry the range as bounds",
  line 408, quoted but the ruling reads "carried with its range as bounds"). The fix pass's B1-B3 additions all check
  out: every new quotation word for word in its saved abstract, the four human queries return the record's counts and
  PMIDs, the Lalonde arithmetic reproduces, and the connector-only Bramer quotation (PMID 10702884) is confirmed
  against a second rendering fetched here. Check finished. Nothing edited but the mech2 report and this log.
