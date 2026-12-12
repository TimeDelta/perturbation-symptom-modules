# Progress log: mechanical check, round 1, of saturation_km_class_and_binding_steps_2026-12-12.md

Opus pass under CLAUDE.md "Models", item (3). Checks only: (a) cited works exist; (b) quotations word for word in their
saved source or a second rendering; (c) line, section, page, table and file references point where they say. Support
is not judged. Quotations are compared by script (whitespace normalised); no source text is printed.

## Log

- 2026-12-12: started. Record is 52,783 bytes; siblings: progress log, three scripts with outputs
  (`_collectri_mutual_repression`, `_derivation_checks`, `_e_error`). Next: read the record.
- Read the record (489 lines; sections 1-9; 27 works in section 8: 9 full text, 18 abstract or excerpt) and the
  pass's progress log (29 steps). Saved pages are in the scratchpad's `fable_queue_1212/SAT-C_pages/` (11 saved pages
  with sidecars, the Bennett excerpt, the Park and Sulzer connector outputs, the excerpts file) with plain-text
  renderings in `SAT-C_text/`. Plan: (a) identifiers via the PubMed connector's converter and one Europe PMC core
  search; (b) extract every quoted fragment by script, map to its source, compare whitespace-normalised; (c) file,
  symbol, decision row, line, section and table pointers. Tools go in the scratchpad's `satc_mech_tools/`.
- (a) PubMed connector, identifier converter, three calls (20 PMIDs; 11 PMCIDs; 7 DOIs without a PMID in the record).
  All 20 PMIDs return the PMCID and DOI the record gives, where the converter holds one (Bar-Even, Borger, Black,
  Hoppe and Wu have no PMCID; the converter gives no DOI for them). PMCIDs cited without a work row: PMC2094104 ->
  PMID 17579656 (doi 10.1038/sj.jcbfm.9600521); PMC4214216 -> 25240485, PMC4254632 -> 25456048, PMC4435807 ->
  25440716 (all TIBS 2014); PMC6138284 -> 30019335 (doi 10.1113/JP276187). DOIs: Arriza -> PMID 7521911
  (PMC6577102); Veitia -> PMID 42631548 (PMC13499265); Blazey -> PMID 40590838 (PMC12213540); Verdoorn, Domingo,
  Kapoor, Purich: no PubMed record by DOI. Next: Europe PMC core records for all PMIDs, then the four DOIs.
- (a) Europe PMC core search, two requests through `experiments/read_public_page.py` (18:50Z), saved as
  `satc_mech_pages/bf1366bf5673b5f8.txt` (28 PMIDs, 28 hits) and `satc_mech_pages/76f09053c187af89.txt` (four DOIs and
  titles, 5 hits). Every work of section 8 exists. Fields agree with the record (authors, journal, year, volume,
  pages, PMID, PMCID, DOI), with these notes: Mortensen 2012 carries journal year 2011 in Europe PMC (e-publication
  2012-01-20; volume 6); Arriza 1994 has PMID 7521911 and PMC6577102, not given in the record; Veitia 2026 is PMID
  42631548, PMC13499265, FASEB J 40(16):e72232; Blazey 2025 is PMID 40590838, PMC12213540, JCBFM 45(12):2342-2359;
  Domingo 2026 is PMID 41532405, PMC12803512, eLife 13:RP100555, whose Europe PMC DOI is 10.7554/elife.100555 (the
  record's 10.7554/elife.100555.3 is the version-3 DOI; neither index lists it as such); the four "from memory"
  citations are confirmed: Schneider JBC 2014;289(3):1815-24 (e-pub 2013-12-04), Verdoorn Mol Pharmacol
  1994;45(3):475-80 (PMID 8145733), Kapoor J Neurochem 1989;53(1):37-44 (PMID 2723662), Purich JBC
  1971;246(11):3456-63 (PMID 5578903; no abstract in Europe PMC). The PubMed converter found no PMID for the last
  three DOIs; Europe PMC's MEDLINE records hold them. Works cited only by PMCID: Simpson IA, Carruthers A, Vannucci
  SJ 2007 (PMC2094104), Ferrell JE and Ha SH's three TIBS 2014 reviews, Lagrange AH, Hu N, Macdonald RL 2018 (J
  Physiol 596:4475-95; Europe PMC's MEDLINE record lists no PMCID, PubMed's converter gives PMC6138284).
  Next: (b) quotations.
- (b) Quotations: 49 double-quoted fragments extracted (`satc_mech_tools/extract_quotes.py`, `quotes.json`); 44 are
  quotations of a source, 2 of the repository (Q45, Q46), 1 of the record itself (Q49), 2 are labels (Q30 "MM", Q47).
  Sources rendered by `build_texts.py` (tags removed, and tags as spaces); compared by `check_quotes.py`. Result: all
  44 source quotations are in their saved source. 40 exact after whitespace normalisation; 4 differ in typography
  only (diagnosed by `diag2.py`): Q6 Kroll (a hyphen where the source has a dash), Q34 Mortensen (the same), Q12 Park
  (underscore notation for a subscript), Q8 ENKIE (matches only with subscript tags rendered as spaces, "K M", "k cat").
  Second renderings (Europe PMC abstracts) also hold Q2-Q5, Q26-Q29, Q31, Q33, Q35, Q37-Q39, Q43, Q44, Q48. Not in a
  second rendering yet: Bennett Q9-Q11, Q42 (only the pass's hand-saved excerpt); Veitia Q32 (Consensus excerpt);
  Purich Q40, Q41 (Consensus; Europe PMC's record has no abstract). Next: try second renderings for these.
- (b) cont. Repository quotations: Q45 "a value for a group" is word for word in row 9.167 (open_decisions.md line
  277). Q46 "near the floor" (line 421) is not: the settle-point record (line 743) and its check (line 714) read
  "near their floor". Q49 "from memory" is the record's own phrase (lines 463, 465, 469, 470).
- (c) Decision pointers: 9.81's notes of 6 November 2026 are (1)-(4); note (2) holds f(x) = e x / (1 + (1 - e) x)
  and "1/e^2 times the slope at rest"; note (3) holds the binding-step list and names `regulates_transcription_of`
  among relations with no binding constant that stay linear; note (4) names calcium as the likeliest case. 9.167
  holds the class median as open, "Where S0 is not sourced, the edge stays linear", and an Owed list of one
  engineering task and three Fable passes, the third being this pass's question; it carries no "(c)" label. Item 29
  of the preregistration (line 2474) is target occupancy as a model input. 9.76 drops factors placed nowhere; 9.168
  is non-sum aggregation (the record cites it for the limiting-member question). Settle-point record lines 741-743 are
  item 17 (Q17); R16's state (-1, 1.9) is at line 376 there and line 489 of its check.
- (c) Scripts beside the record rerun (read-only, outputs to the scratchpad): CollecTRI, e_error and derivation checks
  reproduce their saved .txt exactly (CollecTRI apart from the input's path: the file is in the main checkout,
  `/home/user/perturbation-symptom-modules/data/raw/omnipath/`, not in this worktree; sha256 17047c17... matches).
  Table 3.3 matches e_error.txt to the rounding shown; 7% and 25% match P(wrong side) 0.075 and 0.249; "6e-16" is
  D1's 5.57e-16. All 18 pairs named in 5.2 are among the 65 listed.
- (c) Code: every relation name exists. Directions match the code except `driving_force` (code: ion pool -> VM_c and
  pore reaction -> VM_c, reactome_import.py lines 535, 542, 830; record line 235: "pool or potential -> pore
  reaction"). `cofactor_edges.py` defines cosubstrate_of/coproduct_of for carriers (biopterins, quinones,
  cytochromes, thioredoxins, ferredoxins, ascorbate, lipoamide, ACP, B6, folates, plus recurring non-currency pairs)
  and excludes currency metabolites; ATP and NAD+ are currency in `tag_currency_metabolites.py` (name list lines
  50-51). So record lines 214 and 322 attribute ATP and NAD+ to the wrong module. `data/processed` does not exist
  (record: "is empty").
- (c) Saved pages: all 9 pages with sidecars hash to their sidecar's SHA-256 and their names; addresses match the
  identifiers in section 8 (Kroll PMC8525774, ENKIE PMC11588206 text and supplementaryFiles, Dourado PMC8547704,
  Mortensen PMC3262152, Keramidas PMC2806416, Buchwald PMC6580154, BioNumbers id=111413, Park connector output).
  No sidecar: the Sulzer connector output (`PMC4850498_PMC2094104_pubmed_tool.json`, sha256 93a9a42f4e4fcc64...),
  the Bennett excerpt (source and time inline), the excerpts file (now sha256 f5ecb3c720bd5b0f...; its headers say
  "Saved ~18:25 UTC" and "Added ~18:35 UTC" while the file was last modified 18:17 UTC). The ENKIE archive holds
  one figure (jpg, gif) and a nested zip with one .aux file, as the record says. BioNumbers page names BNID 111413,
  p. 4403 and Bar-Even; ENKIE's text cites Table S1 four times. v0.4 edges.parquet: 94,786 edges, three relation
  types, all sign +1 (record right; the log's step 4 "8 relation types" is the vocabulary file's length).
  Next: second renderings for Bennett (Europe PMC full text), Veitia (PMC13499265), Purich (OpenAlex).
- (b) Second renderings fetched: Veitia full text, Europe PMC PMC13499265 (`f21cf7b7c56a46e5.txt`, 18:58:57Z): Q32
  exact. Purich, OpenAlex W1496978645 abstract index (`485de2e856e0d4f9.txt`, 18:59:40Z): Q40, Q41 exact. Bennett:
  Europe PMC PMC2754216 fullTextXML answered 500 at about 18:58Z and at 19:00:48Z (transient, not a refusal; stays on
  the retry list); NCBI BioC rendering of PMC2754216 (`872c781ff3f9f1e6.txt`, 19:01:12Z): Q10, Q11, Q42 exact, Q9
  with subscript notation only. The Bennett excerpt file's 7 passages: 5 match BioC (1 exact, 4 notation only); 2
  differ only by modifier-symbol characters (superscript markers) at 2 and 4 places.
- (c) Section 2 item 4 against section 4.2: item 4 puts `product_opposes` under "no binding" and
  `g_alpha_regulates_effector` under "series", and lists "the redox pool relations" under "no binding"; the 4.2 table
  classes all three (`redox_capacity` among the redox relations) as one step, as do its Readings (line 242-244) and
  Q5 (i) for `product_opposes` and `redox_capacity`. Item 4 also omits `oxidatively_modifies` (none) and
  protein-protein `binds` (one). Line 389 says Lagrange is named in a row above; it is not. 9.168 does hold the
  complex's minimum (limiting member). CollecTRI sha256 matches the CollecTRI input of
  `item37a_pore_reactions_2026-12-06_build.md` line 37.
- Next: write the report (`.mech.md`).
- Report written: `saturation_km_class_and_binding_steps_2026-12-12.mech.md` (sections 1-5). Blocking 2 (B1 ATP and
  NAD+ attributed to `cofactor_edges.py` and `cosubstrate_of`; B2 short answer 4 against section 4.2). Non-blocking
  10 (N1-N10). Nothing else in the repository was edited; nothing committed. Done.
