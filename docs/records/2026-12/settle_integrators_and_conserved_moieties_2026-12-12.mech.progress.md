# Progress log: mechanical check, round 1, of settle_integrators_and_conserved_moieties_2026-12-12.md

Pass: Opus (CLAUDE.md, "Models", item (3)), 12 December 2026. Checks only (a) cited works exist, (b) quotations are
word for word in their saved source or a second rendering, (c) line, section, page, table and file references point
where they say. Support is not judged.

## Log

- Step 0. Started. Record is 70,941 bytes; beside it: its own progress log and the directory
  `settle_integrators_and_conserved_moieties_2026-12-12/` (derivation_checks.py, derivation_checks_output.txt,
  moiety_presence.py, moiety_presence_v2.1.1_output.txt). Next: read the record in full.
- Step 1. Read the record (712 lines) and its progress log (steps 0 to 17, "Finished"). Pass folder
  `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/SETTLE-INTEGRATORS_pages/`
  holds 37 Europe PMC saves (each with a `.json` of address and SHA-256), `pubmed_connector_abstracts_2026-12-12.md`,
  four connector full texts with `.meta.json`, and `pubmed_connector_fulltext_PMC8778810_extract.md`.
  `SETTLE-INTEGRATORS_tools/` holds every file section 8 names. Next: resolve identifiers.
- Step 2. (a) Identifiers. Script `MECH-SETTLE-INTEGRATORS/tools/resolve_ids.py` (scratch, beside the pass folder) took
  every `PMID n`, `PMCn` and `doi 10.x` in the record and queried Europe PMC REST through
  `experiments/read_public_page.py` (three requests, 18:34-18:35 UTC, saved in `MECH-SETTLE-INTEGRATORS/pages/`
  7a20e39945738897.txt, bac1fc62eb1f489b.txt, 77a944fed140c572.txt; metadata only printed). Result: 41 of 41 PMIDs,
  18 of 18 PMCIDs and 29 of 29 DOIs resolve; every PMCID and DOI maps back to the PMID the record pairs it with;
  authors, year, journal, volume and first page in section 7 agree with Europe PMC for all 30 rows and for the
  works named in the "Read and not used" paragraph. Next: second route (PubMed connector ID converter).
  Second route: PubMed connector `convert_article_ids` on the 18 PMCIDs (13:35 UTC-5 response date): every PMCID maps
  to the same PMID and DOI as Europe PMC gave. (a) is clean.
- Step 3. (b) Quotations, first run. Script `MECH-SETTLE-INTEGRATORS/tools/check_quotes.py` (prints record line,
  fragment head, level, file name; no source text): 129 double-quoted fragments; 111 match after whitespace
  normalisation, 7 only after folding case, markup, typographic characters or the micro sign, 11 not found. Output
  saved as `MECH-SETTLE-INTEGRATORS/quote_check_output.txt`. Issues to follow up: several saved pages are Europe PMC
  searches holding more than one record, so a match must be checked against the right record (PMID); the Hengen,
  Slomowitz and Sharma abstracts and the Dominiak extract are hand copies and need a second rendering; the 11 not
  found need sorting into the record's own terms and true misses (Ma's saturation condition, Liu's "t1/2" range).
  Next: per-record matching.
- Step 4. (b) Per-record run, `check_quotes_v2.py` (output `MECH-SETTLE-INTEGRATORS/quote_check_v2_output.txt`):
  every source quotation is in the record (by PMID) or full text the record names. Second renderings fetched through
  the reader: Europe PMC core records for PMIDs 24139038, 25556699, 1059094 (`pages/860a27844c5bae15.txt`, 18:37
  UTC) match every Hengen, Slomowitz and Sharma quotation that the hand copy holds; Europe PMC full text of PMC8778810
  (`pages/60b64cdf19537e26.txt`, 18:39 UTC, one transient failure first) matches the three Dominiak quotations of the
  hand-copied extract. Remaining differences are typographic only: Ma 2009's saturation condition (source has U+226B
  and U+2032 where the record writes ">>" and "'"), Liu 2018's "t1/2" (the connector rendering flattens the
  subscript), Harrison and May's micro sign written "u", and two fragments whose first letter is capitalised in the
  source ("at no time", "one structure serves every perturbation"). Attribution: "a desensitization of the 5-HT1A
  receptor" (line 204) is in Czachura and Rasmussen 2000's abstract, not Le Poul 1995's, though the cell's only
  citation is Le Poul. Karin 2020's "the total functional mass..." is in the abstract save d2630e08e15333e1.txt,
  which section 7 does not name. Section 7's saved-as cells: every file exists and holds the row's PMID or PMCID.
  The no-abstract claims (6304261, 6036340, 3880896, 7356152) agree with the saves. Next: repository references.
- Step 5. Europe PMC full text of PMC5932087 (Liu 2018) answered HTTP 500 five times (18:41-18:44 UTC; transient, not a
  refusal; a retry is owed) so the "t1/2" rendering is settled on the connector copy only (letters and digits match).
- Step 6. (c) Repository references checked: the analysis (A1, A6, A9, A11, A12, A13 at 335, B3 at 390 with S15 numbers,
  B7 at 441, C5 at 503, O3 at 578, the additions list at 590-603, section 4 at 708 with Q16, Q18, Q19); departures D5,
  D6, D26 (312, 335, 678); open choices C5 (319, quote at 342), C6 (352), C16 (673); rows 9.81 (note (2), e = K / (K +
  S0)), 9.118, 9.157, 9.167 (three kinds in (2); "what a node's headroom does" in the status cell; reading (i) belongs to
  part (1)), 9.168, 9.170; item 37f (1)-(4) and item 40 (3), (4); exploration items 6, 11, 12, 19; timescale record
  keys [N3], [N4], [N5], [N10], [N13], [N17], [N20], [N22], [12 of 1.2], section 5, the `product_of` and `clears`
  rows; receptor-plasticity record section 0 item 4, 2.1, open question (vi), 5.6-5.9 days at line 48; chronic-exposure
  record 4.2 plateaux; item-6 design (62 edges, about 50 misfiled, SPR source, pseudo-reaction sinks, C0, C3);
  `scripts/fetch_raw_sources.sh:127`, `cofactor_edges.py:48-63` and its neuronal list, `tag_currency_metabolites.py:48-63`,
  `redox_pools.py`. Held branch humangem-v211-ready exists. `data/processed` is absent (not merely empty).
  Points found: "slopes above one" and "unbounded or evidence-bounded transform" are the analysis's words in B2 (line
  377) and B3 (line 399), not in O3's row; "reading (i)" at record line 283 is 9.167 part (1)'s reading while 1.1 labels
  part (2)'s three kinds (i)-(iii), which the row does not number; the recurring pairs in 3.1 come from
  `cofactor_edges.py:16-31`, not from `moiety_presence.py`.
- Step 7. Files beside the record: the four copies are byte-identical to the scratch tools. Derivation output agrees
  with every K1-K4 number in the record except that K2's line for e = 0.9 at a 90 per cent loss prints a pool of
  x8.1e16 (division by a rounding residue) where the record says no steady state. moiety_presence output agrees with
  3.1's named families. Next: write the report.
- Step 8. Correction to step 1: the pass folder holds 36 Europe PMC saves (not 37); every sidecar SHA-256 matches its
  file (36 of 36), and the four connector `.meta.json` SHA-256 values match (4 of 4). A second retry of Europe PMC's
  full text of PMC5932087 answered HTTP 500 five more times (last 18:53:07 UTC); the retry stays owed.
- Step 9. Report written: `settle_integrators_and_conserved_moieties_2026-12-12.mech.md`. Blocking 1 (B1: line 204, the
  Czachura and Rasmussen 2000 quotation in a cell cited only to Le Poul 1995). Non-blocking 9 (N1 O3 attributions;
  N2 three phrases in quotation marks that are no one's words; N3 "reading (i)" across two lists; N4 K2's boundary
  output; N5 recurring pairs from cofactor_edges.py:16-31; N6 two saves missing from section 7; N7 section 8 omits the
  copies beside the record; N8 typographic only; N9 small pointers). Three line numbers in the report corrected after
  a re-check (Q16 at 740, Q20 at 747, the record's S15 numbers at its lines 276 and 383). Word check: count 0 in the
  record and in the report. Finished, 12 December 2026.
