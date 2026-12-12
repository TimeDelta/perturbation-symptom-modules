# Progress log: mechanical check round 2 of saturation_km_class_and_binding_steps_2026-12-12.md

Opus pass under CLAUDE.md "Models", item (3). Checks: (a) cited works exist; (b) quotations word for word in saved
source or second rendering; (c) line/section/page/table/file references point where they say. Support not judged.
Quotations compared by script with whitespace normalised; no source text printed to the transcript.

- 2026-12-12: started. Record is 65,174 bytes (mtime 19:29, after the fix pass). Prior round files beside it:
  .mech.md, .mech.progress.md, .check.md, .fix.progress.md, .recheck.progress.md. Next: read the record.
- Step 1: read the record as it stands (571 lines, 65,174 bytes, mtime 19:29 UTC), round 1 (`...mech.md`) and the
  fix log (`...fix.progress.md`, 132 lines). Next: hashes of the saved sources.
- Step 2: saved sources in `.../scratchpad/fable_queue_1212/SAT-C_pages/`: the nine with sidecars hash to the
  sidecar and to their names (rerun of round 1's `check_sidecars.py`); the three without sidecars hash as in round 1
  (excerpts file f5ecb3c720bd5b0f..., Bennett excerpt 7543e80d5bf4f684..., Sulzer connector output 93a9a42f4e4fcc64...).
  So the saved sources are unchanged since round 1. Texts rebuilt with round 1's `build_texts.py` into
  `.../scratchpad/satc_mech2_tools/rebuild/texts/`: the 148 files it rebuilt are byte-identical to round 1's `texts/`
  (it stopped on a Europe PMC search page whose JSON is a list; the abstracts it would have built are round 1's, kept).
  `SAT-C_fix_pages/` is empty, as the fix log says (step 4). Next: quotations.
- Step 3: quotations. `extract_quotes.py` (round 1's) on the current record: 51 double-quoted fragments, all closed.
  `check_quotes2.py` (round 1's comparer with a new map; whitespace normalised; prints verdicts only): all 46 source
  quotations are in their saved source. Exact: 42. Typographic only: Q6 Kroll (dash), Q36 Mortensen (dash), Q12 Park
  (underscore subscript "K_m"), Q8 ENKIE (exact only with subscript tags as spaces). New since round 1: Q20, Q21
  (Kroll, line 102) exact; Q24 (Park, line 179, "near or below K_i") exact. Second renderings: Bar-Even, Borger,
  Goldbeter, Huang, Estrada, Domingo, Wu, Herman, Blazey, Hoppe, Keramidas: Europe PMC abstracts exact; Veitia: Europe
  PMC full text exact; Purich: OpenAlex abstract exact; Bennett: BioC exact (Q9 after underscore notation). Q4 is in
  the abstract, not on the BioNumbers page. Next: Q47 and Q48 (repository quotations) and the labels.
- Step 4: repository quotations. Q47 "a value for a group" is in row 9.167 (`docs/open_decisions.md` line 277). Q48
  "near the floor" (record line 500) is still not word for word: the settle-point record holds "near their floor"
  (line 743) and "near the floor" nowhere (round 1 N4, not applied). Q32 "MM", Q49 "Excerpts file" are labels; Q51
  "from memory" is the record's own phrase (lines 543, 545, 549, 550). Next: code and file references.
- Step 5: code and file references, read-only. `cofactor_edges.py` docstring lines 6-8 ("carriers are not currency"),
  carrier list lines 48-62 (matches the record's "By name" list in the `cosubstrate_of` row), pair clause skips
  currency lines 124-128, docstring lines 14-17 name PAPS, 2-oxoglutarate/glutamate, aminoacyl-tRNA. So round 1 B1 is
  fixed. `tag_currency_metabolites.py` lines 48-51 list atp, nad, nadh, nadp, nadph. Encoder docstring line 38
  "receive the response but do not pass it on". `build_physiology_graph.py` line 220 (product_opposes, "linearised
  mass action"), lines 313-314 (g_alpha signed +1 Gs, -1 Gi/o), lines 239 and 244 (`expand_complex`,
  `interaction_sign`). `driving_force` still runs pool -> membrane potential and pore reaction -> membrane potential
  (`reactome_import.py` 535, 542, 830); the record's row still says "pool or potential -> pore reaction" (round 1 N1,
  not applied). `data/processed` absent in worktree and main checkout (record says "empty"; round 1 N5). CollecTRI file
  absent from the worktree, present in the main checkout, sha256 17047c17abffd373... (N5). 9.81 note (3) names
  `substrate_of`, `cofactor_of`, metabolite `activates`/`inhibits`, transport reactions, and compound `targets`/`binds`
  (occupancy, item 29); so the "seven additions" count holds. 9.167 has no lettered parts: "(a)" appears only as 9.81's
  option (a) (round 1 N2, not applied). check.md holds B1-B4 (lines 22, 51, 72, 106). prereg item 29 at line 2474.
  Short answer 4 now lists all 26 rows of the 4.2 table, each in the group its class and form cells give (round 1 B2
  fixed). Next: arithmetic and scripts.
- Step 6: arithmetic and scripts. Table 3.3: all 25 cells reproduce from e = r/(1+r), r = e0/(1-e0) 10^(+-sigma), to
  the rounding shown. Wrong side of 0.5: 0.075/0.103 at e 0.05, 0.249/0.276 at e 0.2 (record: 7 to 10%, 25 to 28%).
  Floor 0.81 log10 3.4 / log10 4.1 = 0.7025 (5.04-fold). ENKIE sqrt(1.38 x 0.54) = 0.863 (7.3-fold). 10^0.81 = 6.46,
  10^sqrt(0.65) = 6.40 (the record's 6.4; the saved `.txt` prints 6.5 for 0.81). The saved `_e_error.txt` holds sigmas
  0.53, 0.81, 0.89, 1.00, 1.17 (record line 150 lists four, not 1.00). D4 (identity, ceiling, competitive case) and D5
  checked symbolically with sympy: residual 0 each. The three scripts rerun read-only (outputs in
  `.../scratchpad/satc_mech2_tools/rerun_*.txt`): `_e_error` and `_derivation_checks` identical to their saved `.txt`;
  `_collectri_mutual_repression` with the main checkout's pinned file identical; all 18 pairs named in 5.2 are in
  its list. Next: identifiers.
- Step 7: identifiers. PubMed connector `convert_article_ids` at 19:39 UTC: the 20 PMIDs, the 20 PMCIDs and 8 DOIs of
  the record all resolve, each to the work named (PMID <-> PMCID <-> DOI agree with section 8; section 6's PMC2094104,
  PMC4214216, PMC4254632, PMC4435807, PMC6138284 resolve to Simpson 2007, Ferrell and Ha I, III, II, Lagrange 2018).
  `get_article_metadata` for the first 12 PMIDs: titles, authors, journal, volume, pages agree. Europe PMC lite search
  (provider's API, two requests, saved by `experiments/read_public_page.py` in
  `.../scratchpad/satc_mech2_pages/`: `156609ffc414015f.txt` 19:40:15 UTC, 32 MEDLINE records for 32 PMIDs;
  `c057b6a3f45b4003.txt` 19:40:24 UTC, 4 records for 5 DOIs): every work of section 8 and section 6 is there. The
  version-3 eLife DOI is indexed by neither; the base DOI maps to PMID 41532405. Verdoorn, Kapoor, Purich have no PMID in
  PubMed's DOI converter, and Europe PMC gives 8145733, 2723662, 5578903 with the volumes and pages the record marks
  "from memory". Identifiers unchanged from the pre-fix record (`SAT-C_fix_tools/record_before_fix.md`): 20 PMIDs, 20
  PMCIDs, 26 DOIs, none added or removed. v0.4 edges.parquet: 94,786 edges, 3 types, all sign +1. Next: Borger.
- Step 8: Borger. Kroll's plain text line 78 names Borger beside "MSE = 1.02" with a bracketed reference (checked by
  script, booleans only), as the record's line 102 says ("repeats Borger and is not a second measurement"). Section 8
  line 534 still says "each claim cited to it here is also carried by Kroll et al. 2021" and "its review status was not
  checked"; line 102 says "review status not determined". The 1.01 figure (short answer 1, 3.2, 3.3, 3.5 (A), questions
  1 and 4) rests on Borger alone. Filed as blocking. Lagrange still named in no table row (lines 459, 503 only). The
  pass log's step 18 (lines 84-86) records no SHA-256 for the excerpts file; 7b8ff9b6 appears nowhere in it. Table
  structure: all nine tables regular (4.2: 26 rows of 5 cells). Next: write the report.
- Step 9: report written, `saturation_km_class_and_binding_steps_2026-12-12.mech2.md`: round 1's B1 and B2 fixed; 1
  blocking (Borger's 1.01 resting on one work of undetermined review while section 8 says Kroll carries it), 4 new
  non-blocking (N1-N4), 9 carried from round 1 (C1-C9). (Step 3's count corrected in this log: 46 source quotations,
  42 exact.) Done; nothing else edited, no commit.
