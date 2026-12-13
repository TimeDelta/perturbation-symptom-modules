# Progress log: mechanical check, round 1, of settle_loops_reversal_and_sign_2026-12-12.md

Pass: Opus 5.5 (CLAUDE.md, "Models", item (3)), 12 December 2026. Checks only (a) cited works exist, (b) quotations
are word for word in their saved source or a second rendering, (c) line, section, page, table and file references
point where they say. Support is not judged. Scratch tools and outputs go in the scratchpad under
`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1212/MECH-SETTLE-LOOPS/`.

## Log

- Step 0. Started. Record on disk is 878 lines, SHA-256 `a35e5e50...6552`, identical to the copy committed in
  `cef1675e` (the earlier snapshot `3139d1aa` differs: 232 lines added since). Beside it: its progress log and the
  folder `settle_loops_reversal_and_sign_2026-12-12/` (ten tracked files and an untracked `check_quotations.py`).
  Commits named by the record, `551e61aa` and `7b93828f`, exist; `origin/main` is `7b93828f`. Pass folder
  `fable_queue_1212/SETTLE-LOOPS_pages/` and `SETTLE-LOOPS_work/` exist. Next: read the record's progress log and
  list the pass folder.
- Step 1. Read the record (878 lines) and its progress log (steps 1 to 24, "Finished"). Pass folder
  `SETTLE-LOOPS_pages/` holds 44 saves (40 Europe PMC REST answers, 2 PubMed connector full texts), each with a
  `.json` sidecar; `MECH-SETTLE-LOOPS/tools/inventory.py` checked every sidecar's SHA-256 against its file: 44 of
  44 match; it listed the records each save holds (metadata only, `MECH-SETTLE-LOOPS/inventory.json`). Saves not
  named in the record: `1be70ec2486d0e3c` (Griffith 1968, no abstract), `3675dc3f2a11352e` (Walker 2010 abstract),
  `b62b08ae43b70489` (secant search, 0 hits), `c42c9b2b7a224cd5` (Fornasiero abstract), `e6ab9fd52db03f8c`
  (0 hits), `ef5d49f32f7a0eb4` (Wallimann 1992, no abstract), `ff04dc8efb94dd65` (GABA-transaminase deficiency
  search). Next: resolve identifiers.
- Step 2. (a) Identifiers. `MECH-SETTLE-LOOPS/tools/extract_ids.py` took every PMID, PMCID and DOI in the record
  (36 PMIDs with Griffith's, split over lines 859-860; 15 PMCIDs; 30 DOIs). Three Europe PMC REST searches through
  `experiments/read_public_page.py` (18:59-19:00 UTC, saved in `MECH-SETTLE-LOOPS/pages/` `209bf7a2a3f0fc84`,
  `39f4a886c37f28d4`, `1e3712f9292b1957`; metadata only printed). `tools/resolve_ids.py`: 36 of 36 PMIDs, 15 of 15
  PMCIDs and 30 of 30 DOIs resolve (two DOIs with parentheses were cut by the extracting regex and checked by their
  row instead); every section-8 row's PMCID ("none" included), DOI, first author, year, volume, page range,
  journal abbreviation and review flag agree with Europe PMC (30 of 30). The other named works agree: 23407496 is a
  published erratum, Nature 495:126-127 (2013); 5727239 and 1731757 hold no abstract; 30260315 is Düsterwald et al.
  2018, eLife 7:e39575. Second route: PubMed connector `convert_article_ids` on the 15 PMCIDs (each maps to the
  same PMID and DOI) and on the 15 "none" PMIDs (PubMed lists no PMCID for any). (a) is clean. Next: quotations.
- Step 3. (b) Quotations. `tools/list_quotes.py`: 107 double-quoted fragments (no typographic quotation marks in
  the record). Classified: 70 from literature, 31 from repository files or the pass's brief, 6 the record's own
  terms ("substrate", "product", "Backwards", "EPMC record", "EPMC XML", "PubMed connector").
  `tools/check_quotes.py` (prints quote number, record line, the record's fragment head, level, file; no source
  text) compared each literature quotation with the saved copy of the work it is attributed to, per record inside
  multi-record saves: 68 word for word after whitespace normalisation (L1), 2 with an ellipsis whose parts are word
  for word and in order (L1e: Sharova line 293, Wallimann line 498); none at L2, none not found. Output
  `MECH-SETTLE-LOOPS/quote_check_output.txt`. `tools/check_quotes_by_file.py` then asked which of the files
  section 8 names hold each one (`quote_check_by_file.txt`): all in a named file except line 323's Walker quotation,
  which is word for word only in the abstract save `3675dc3f2a11352e.txt` (not named in section 8, named in the
  pass's log step 13); in the named full text `ae32b4ca08627b2d.txt` it matches only after folding an en dash to a
  hyphen. Line 322's Walker quotation is in the full text only (with the en dash), as the record writes it.
- Step 4. (b) Repository quotations. `tools/check_repo_quotes.py` (comment markers and whitespace normalised):
  29 of 29 checked are word for word at the place the record points to or names: CLAUDE.md "Models" (line 271),
  "A measurement carries..." (45), the three wording words (527); the analysis's section-4 heading (708), A2's
  "cannot be represented" (201), C1's "misclassifies in both directions" (451), "not open" (554, inside "not open
  choices"), "drive a reversible reaction backwards" (774, the owner list's item 5, and prereg 2144); prereg item 27
  (2144-2177: 2150, 2145, 2177 twice), 37f (2) (3138-3139), item 40 (4) (4037, case differs: "A level"; 4048);
  row 4.10 (open_decisions line 61), row 9.168 "reversible law" (278); encoder header (59, 140);
  `build_physiology_graph.py` (216-217); `membrane_potential.py` (27, 32-33); `ACTION_TYPE_SIGN` "PARTIAL AGONIST"
  0.5 (123). "not evidence" (record line 97) is the status heading of
  `docs/records/2026-10/fixed_point_against_pharmacological_steady_state.md` (line 15), which attributes it to the
  owner's ruling; the owner's own words there are "should not be counted as evidence of anything". Line 797's
  sentence from the pass's brief is on no file found (worktree, the queue folder `fable_queue_1212/`): unverifiable,
  as the record itself says (section 9). Next: (c) references.
- Step 5. (c) References into saved sources (`tools/check_source_refs.py`, booleans only,
  `source_refs_output.txt`): Novak and Tyson's Table 1 is in the connector copy (end of the text) and holds 2 min
  (the phosphofructokinase row), > 1 s (Ca and IP), 2 h (NF-κB), 5 h (p53, Mdm2); Park's equation 2 with ln(J...),
  "−3.8" near pyruvate kinase, and "5 kJ/mol" within 200 characters of "substantially forward driven" are in the
  connector copy; Walker's 9.4, 15 min, 47.2, 54.6 in the full text; Fornasiero's ~3,500 and "cortex" beside "3 and
  13 days"; Sharova's 19 977 and embryonic stem cells, Petroff's 18 and occipital, Bezprozvanny's canine,
  cerebellar and bilayer in their abstracts; Savtchenko's full text cites the vigabatrin paper by its title.
  Not in the copy named: Schwanhausser 2011's abstract (the only copy read) says "mammalian cells" and names neither
  mouse nor fibroblasts, which the record's table row (line 295) gives as where it was measured.
- Step 6. (c) Repository and file references, first part. `551e61aa` is an ancestor of HEAD (4 commits back).
  `scripts/fetch_raw_sources.sh` line 127 is `human_gem_tag="v2.0.1"` on `551e61aa`, `7b93828f` and HEAD; branch
  `humangem-v211-ready` pins v2.1.1 with five SHA-256 (lines 138-145); the held copy's five files match those five
  hashes (Human-GEM.xml `dc0efd80...` as the record gives). cobra is 0.32.1. `data/processed` does not exist in the
  worktree or the main checkout (the record says it "is empty"). Code: all six files the record names exist under
  `mechanistic_pathway_learning/`; `expanded_adjacency_entries` (encoder line 1243), `build_metabolic_layer`
  (build_physiology_graph line 167), `ACTION_TYPE_SIGN` (its module in `mechanistic_pathway_learning/perturbation/`, line 108, "PARTIAL
  AGONIST": 0.5 at 123), `NEVER_CURRENCY_NAMES` (tag_currency_metabolites line 68, no tryptophan), carrier rule
  default "all" (cofactor_edges line 101), currency "receive ... but do not" send (encoder header line 38). The
  folder beside the record: all ten files listed at lines 47-49 exist and are tracked; `loops.py`, `load_gem.py` and
  `loops_output.txt` are byte-identical to the copies in `SETTLE-LOOPS_work/`. Every count of 2.1, 4.3 (d) and the
  label-set paragraphs is in `loops_output.txt` or `label_genes_output.txt` except four that no saved output holds:
  2,870 genes, the 0.995 cutoff of 143, "49 names", and section 7.1's degrees (143, 133, 134) with arginine and
  L-carnitine tagged. `tools/recount.py` (cobra on the held v2.1.1 SBML, read only; `recount_output.txt`)
  reproduces all of them. It also counts 5,714 reversible reactions in the 2.0.1 copy at
  `data/raw/Human-GEM/model/` (yml version 2.0.1), and release v0.4's `graph_summary.json` gives 5,714: item 27's
  5,713 is one fewer than the 2.0.1 count, against the record's "is the 2.0.1 count" (lines 481, 796). v0.4
  history checked on `data/releases/v0.4/graph_full`: 33,964 nodes, created 2026-10-06, MAM03089c degree 162 and
  not currency; BMAL1 activates PER1, PER2, CRY1, CRY2, NR1D1 (OmniPath, with CollecTRI beside) and each inhibits
  BMAL1; NR3C1 to CRH and POMC at -1 (regulates_transcription_of), CRH to POMC to MC2R activates; TP53-MDM2 and
  NFKBIA with RELA and NFKB1 two-node loops. Next: decision rows, preregistration items, the analysis's labels,
  derivation outputs, internal cross-references.
- Step 7. (c) Derivation outputs. Every K1 to K8 number the record quotes is in `derivation_checks_output.txt`
  (200 chains, 2.11e-06; the four-row table of 2.2; 2,000 two-node cases; 8, 4, 2.885, 1.884; 24.2; 0 of 2,000
  rings; 701 of 20,000 with parity 0; the six-row table of 4.2 within rounding, 16,307.6 written "16,000"; +0.22 and
  -0.32 at eps 0.25; 1e-15 order (largest 1.6e-15); 171.2 against 141.4 at S0 = 100, K = 50, Ki = 400; 122.2;
  1.04e4).
- Step 8. (c) Decisions, registration and the analysis. Rows at the lines the record's log gives (9.81 at 201, 9.112
  232, 9.113 233, 9.118 238, 9.127 247, 9.153 263, 9.157 267, 9.167 277, 9.168 278, 9.170 280, 4.10 61, 9.53 173)
  hold what is cited: 9.81 note (2) e = K / (K + S0) and f(x) = e x / (1 + (1 - e) x); 9.112's sign(E_i - V_rest),
  g_total, 11.3, 22.5, 135.1 mV; 9.113's 70 nM; 9.127's three efflux reactions, `catalyzes_reverse_transport`,
  `MAR07630`, Fable 8 and 9 November, no GABA; 9.167 (2)'s pools "whose every sink is in the graph"; 9.168's
  "reversible law", shared denominator, `VM_c` conductance law; 9.170's "First case" is 9.168's conductance law at
  `VM_c`; 9.53's 15,853. Row 9.168 has no table of its own: it says "Each row of the operator table", and the table is
  `docs/records/2026-12/non_sum_aggregators_2026-12-09.md` section 1.1, whose row 1 is the catalyst group alone
  (substrate factors are row 2; row 4 multiplies rows 1 to 3): the record's "first row of 9.168's operator table"
  (lines 241, 674) is imprecise. Preregistration: item 27 at 2144, 37f at 3130 ((1) saturation, (2) the floor at
  3138), item 40 (4) at 4030 (equal rates, continuous-time condition), item 42 (1) at 4165 with the additive "+ u",
  the plain undamped fallback at 4180. Analysis: section 4 heading (708) and its questions 2, 5, 6, 8, 21 as the
  record describes them; A1 to A6, C1 to C7, refute R1 (165) and R7 (459), N5 (160, 186), O3 (578), O9 (584), 24.2 at
  456, e = d = 0.9 and -0.5525 at 183, "not open" at 554, section 5 item 5 at 774; departures D2, D7, D8, D12, D13,
  D14 and open choices C4, C13 exist. `docs/nonlinearity_inventory.md` case 2 (357 rows at +0.5, on a v4 build) and
  case 8 (clock genes' CollecTRI edges); the timescale record's limits (seven Consensus-only sources; v4 counts); the
  October record's section 1.2 and its "not evidence" status.
- Step 9. (c) **The BRENDA table holds the row the record says it lacks.**
  `configs/brenda_metabolite_enzyme_regulation.csv` line 3972 is `MAM03101,P07101,inhibits,-1.0,3,1.14.16.2,3,...,
  L-tyrosine` (three BRENDA records), present at `551e61aa`, HEAD and `7b93828f`, added in `39af2986` (14 October
  2026). The record's lines 611-613 say the table holds `inhibits` rows on P07101 "for dopamine, adrenaline,
  dihydrobiopterin and others, and none for tyrosine, so the inhibiting half is absent". The same table also holds
  L-phenylalanine `inhibits` P07101 (line 3754). By `brenda_enzyme_regulation.py`'s docstring these rows become
  metabolite-to-enzyme edges. Blocking for the mechanical round. Next: internal cross-references, then the report.
- Step 10. (c) Remaining references. Internal cross-references (sections 2.1 to 7.1, "result 1" to "result 3", K1 to
  K8, options L, R, V, S) all point to the section that holds what is cited; "a quarter" (2,246 of 9,092) and "a
  fifth" (1,931 of 9,092) agree with `loops_output.txt`. Section 8: 24 abstract and 6 full-text rows (line 100);
  Europe PMC flags both connector copies as author manuscripts (NIHMS767915, NIHMS161063), which the saved JSON does
  not itself say; the lines 101-104 route sentence names four failed PMCIDs and accounts for three (PMC1214416's
  second source is not stated). Park's "(2) ΔG=-RT ln (J^+^/J^-^)" is in the connector copy. 9.170's "First case"
  and 9.168's `VM_c` row (row 11 of the table in `non_sum_aggregators_2026-12-09.md` 1.1) as cited. v0.4 label set
  (history): 1,513 genes including PAH, TH, TPH2, DDC, DBH, GCH1, ABAT, ALDH5A1, PER2, PER3, CRY1, NR3C1, SLC12A5;
  142 compounds including vigabatrin, tiagabine, buspirone, varenicline, not aripiprazole (as line 563 says). The
  record is registered (`configs/documentation_registry.json` line 5408), so section 9's "owed before the record is
  committed" is overtaken; `check_quotations.py` (named in section 9) is untracked and not in the list at lines
  47-49. The avoided word occurs in the record only inside file names. Correction to step 2: this check's three
  Europe PMC requests were at 18:58:43, 18:59:03 and 18:59:07 UTC. Next: write the report.
- Step 11. Report written: `settle_loops_reversal_and_sign_2026-12-12.mech.md` (1 blocking, 10 non-blocking). Finished, 12 December 2026.
