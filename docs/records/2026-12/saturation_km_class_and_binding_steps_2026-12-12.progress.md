# Progress log: pass SAT-C (saturation: Km class median, single binding steps, Q17 rest), 12 December 2026

Record: `docs/records/2026-12/saturation_km_class_and_binding_steps_2026-12-12.md`. Pages: the pass folder
`.../scratchpad/fable_queue_1212/SAT-C_pages/` (outside the worktree). Model: Fable 5.2 (checked in the system prompt).

- Step 1 (done). Read row 9.167 of `docs/open_decisions.md` in full (7,819 characters). It leaves open: the class for a
  median Km; which edges are single binding steps. Plan: e = K / (K + S0), K per pair (Km, Ka, Ki), S0 per node.
  Next: 9.81 notes (2), (3); settle-point record Q17; relation types in code.
- Step 2 (done). Read 9.81 notes (2) and (3) (row 9.81, 18,961 characters; awk on the row): f(x) = e x / (1 + (1 - e) x),
  e = K / (K + S0); note (3)'s candidate relations with a binding step: `substrate_of` (Km), `cofactor_of` (Km or Ka),
  metabolite `activates` / `inhibits` (Ka, Ki), transport reactions; `targets` and `binds` saturate at the input
  (item 29); linear: `encodes`, `regulates_transcription_of`, `member_of`, `product_of`, `driving_force`.
- Step 3 (done). Read Q17's context: `settle_point_as_decided_2026-12-08.md` lines 370-400 and 741-743;
  `..._open_choices.md` 181-199 (consumer balance: y_S = (1+y)(1-rho)/(1-rho(1+y)) - 1, rho = v_in0/V, slope 1/(1-rho));
  `...check.md` section 7 items 1-2 (single-site channels; mutually repressing pairs near the floor, R16).
- Step 4 (done). Relation types read from code, read-only (no v5 graph on this machine): by grep of
  `mechanistic_pathway_learning/graph/*.py` and `models/linear_response_encoder.py:125-163`:
  substrate_of, product_of, catalyzed_by, catalyzes_reverse_transport, depletes_substrate (derived), product_opposes
  (derived), cosubstrate_of, coproduct_of, cofactor_of, activates, inhibits, binds, targets, sequesters, clears,
  encodes, regulates_transcription_of, member_of, couples_primary, couples_secondary, g_alpha_regulates_effector,
  regulates_release, voltage_gates, changes_ion_pool, changes_membrane_potential, driving_force, oxidatively_modifies,
  produces_oxidant, changes_redox_pool, redox_capacity. v0.4 (history) holds 8 relation types only.
  Next: literature for (c1): Bar-Even 2011, Park 2016, Bennett 2009, Borger 2006, Kroll 2021, ENKIE (Gollub 2024).
- Step 5 (done). PubMed connector searches gave PMIDs: Bar-Even 2011 21506553 (no PMCID); Park 2016 27159581
  (PMC4912430); Kroll 2021 34665809 (PMC8525774); ENKIE, Gollub 2024 39495107 (PMC11588206); Borger 2006 17503358
  (no PMCID); Bennett 2009 19561621 (PMC2754216); Dourado 2021 34699521 (PMC8547704).
- Step 6 (done). Europe PMC REST fullTextXML via `experiments/read_public_page.py` into the pass folder:
  PMC11588206 read (saved cc6053a14a4d6f1b.txt, sha256 cc6053a1...); PMC8547704 read (d24cb34eb9700092.txt);
  PMC8525774 timed out once, read on retry (65a1dbc2674b09b9.txt). PMC4912430 and PMC2754216 answered HTTP 500 four
  and four times (17:52-17:59 UTC; transient by rule, not a refusal). Second route for those two: the PubMed
  connector's full-text tool (permitted route). Plain-text renderings in `SAT-C_text/` (script `SAT-C_scripts/xml2txt.py`).
- Step 7 (done). ENKIE (Gollub et al. 2024, Bioinformatics 40:btae652) main text read: Bayesian multilevel model, Km
  grouping order substrate > EC-reaction pair > protein family > protein; "The strongest determinants ... for K M and
  k cat were the substrate and reaction identifier respectively"; R2 0.46 for Km on Kroll's test set against Kroll's
  0.53; protein effects explain 13.2% of Km variance. The per-level standard deviations are in Supplementary Table S1,
  not in the main text (owed: try the supplement).
- Step 8 (done). Kroll et al. 2021 (PLoS Biol 19:e3001402) read: 11,675 pairs (BRENDA, wild type, natural substrates,
  mostly bacterial); naive mean MSE 1.38 log10^2 (R2 0); substrate only MSE 0.80-0.83, R2 0.40-0.42; enzyme only MSE
  1.01, R2 0.27; both MSE 0.65, R2 0.53; unseen substrate-EC combination MSE 0.79; MRPE 4.1-fold against 3.4-fold
  between one measurement and the geometric mean of the others for the same pair; "on the order of 10% of the values in
  the database do not correspond to values in the original papers"; Borger 2006's substrate-specific models MSE 1.02.
  Next: Dourado 2021; Park 2016 and Bennett 2009 by the PubMed tool; Bar-Even 2011 (abstract; full text route).
- Step 9 (done). Dourado et al. 2021 (PLoS Biol 19:e3001416; saved d24cb34eb9700092.txt): E. coli, "Typical Km values
  for cellular reactions are in the range of 10 uM to 1 mM (median 98 uM ...)", concentrations "typically 2 times larger
  than the corresponding Km", "the enzyme saturation factor [S]/([S]+Km) is typically around two-thirds".
- Step 10 (done). Park et al. 2016 (Nat Chem Biol 12:482) by the PubMed connector's full-text tool (PMC4912430; tool
  output saved as SAT-C_pages/PMC4912430_7f2f178eee276f09.json): "metabolite concentration exceeding K_m for roughly
  two-thirds of sites in each case" (E. coli, yeast, iBMK mouse kidney line); ATP, NAD+, NADPH "almost always
  saturating"; central carbon "often near K_m"; degradative substrates "typically below K_m"; "inhibitor concentrations
  tended to be near or below K_i". Growing cells in rich medium, not brain.
- Step 11 (done). Bar-Even et al. 2011 (Biochemistry 50:4402, PMID 21506553): no PMCID; ACS, not open. Held: the
  PubMed abstract (low molecular mass and hydrophobicity "appear to limit K(M) optimization"; phosphate, CoA or other
  large modifiers lower Km) and the BioNumbers entry BNID 111413 quoting p. 4403 (saved 967d89ae70eaa120.html): "The
  median KM is ~100uM (Figure 1C), where ~60% of all KM values are in the range of 10-1000uM ... (>99%) do not exhibit
  KM values below 0.1uM". Full text not read; the Km-by-class panels of the paper are owed (owner's PDF or library).
- Step 12 (done). Borger, Liebermeister, Klipp 2006 (Genome Inform 17:80, PMID 17503358; abstract only, no PMCID):
  linear model with substrate, enzyme-substrate and organism-substrate effects, leave-one-out: "standard prediction
  error of 1.01 ... while the standard deviation of the experimental values is 1.16" (log10 Km, 8 metabolites).
- Step 13 (done). ENKIE supplement: Europe PMC supplementaryFiles for PMC11588206 read (743e7ea053601601.txt, a zip);
  it holds one figure and a LaTeX .aux with captions only, no table values. So Supplementary Table S1 (the standard
  deviation of each grouping level) is NOT read. Second route not tried yet: the publisher's supplement address.
- Step 14 (done). Bennett et al. 2009 (Nat Chem Biol 5:593) by the PubMed tool (PMC2754216; returned inline; passages
  relied on saved word for word in SAT-C_pages/PMC2754216_excerpt_bennett2009.txt): 377 pairs, 83% with concentration
  above Km, 59% more than 10-fold above; ATP and NAD+ 26% of sites, saturating; 19 of 26 degradation reactions below
  Km; central carbon within 10-fold of Km; competitive inhibition raises the half-maximal concentration to
  Km(1 + [I]/Ki).
  Next: compute what a log10 error in K does to e; then (c2) sources.
- Step 15 (done). Computed what a normal error of sd sigma in log10 K does to e (script and output beside the record:
  `..._e_error.py`, `..._e_error.txt`). At a true e of 0.5 the one-sd range of the estimate is 0.228-0.772 at sigma
  0.53 (measurement scatter), 0.114-0.886 at 0.89 (substrate-only prediction), 0.063-0.937 at 1.17 (one global median).
  The error in logit(e) is sigma ln 10, whatever e is; the fold error in the ceiling K/S0 is 10^sigma (3.4, 7.8, 14.8).
  (A first version also inferred a spread of S0/K by mixing Dourado's median with Park's and Bennett's shares; removed,
  since Bennett's 59% above 10-fold contradicts a median of 2 and the three are different samples.)
  Next: (c2) sources.
- Step 16 (done). (c2) fetches from Europe PMC: PMC3262152 read (Mortensen, Patel, Smart 2012, Front Cell Neurosci 6:1;
  saved 17587f3fa49abe01.txt). PMC4214216, PMC4254632, PMC4435807, PMC4930556, PMC2094104, PMC4850498, PMC2670936,
  PMC6793325 answered 500/502/503 or timed out twice each (18:05-18:16 UTC): transient by rule; these are author
  manuscripts or older articles Europe PMC's XML service seems not to serve. Second route: PubMed connector (abstracts
  by get_article_metadata; full text by get_full_text_article for the three brain sources).
- Step 17 (done). Mortensen 2012 (HEK293, one method across isoforms): GABA EC50 0.17 uM (a6b3g2, a6b3d) to 12.5-13.4
  uM (a3b3g2, a2b3g2); a1b2g2 6.6 uM; "EC50 values, noted in this review obtained from HEK293 cells were consistently
  lower than those reported from oocyte studies"; oocyte values "higher overall by ~2-3-fold (Hadingham et al., 1993)";
  extrasynaptic GABA "~20-500 nM"; cleft ">1 mM". The paper fits the Hill equation but prints NO Hill coefficients.
- Step 18 (done). Consensus searches (3) and PubMed abstracts (8): saved word for word in
  SAT-C_pages/abstracts_and_search_excerpts_2026-12-12.txt. Keramidas & Harrison 2009 (HEK293 single channel): "two
  sequential binding steps, followed by three conducting and three nonconducting configurations". Arriza 1994: EAAT
  Km for glutamate "48 to 97 microM in the mammalian cell assay and from 18 to 28 microM in oocytes" (the two also
  differ in method: uptake of label against voltage clamp). Schneider 2013 (mammalian cells, patch clamp): GLT-1c Km
  9.6 uM, Hill 1.2. Levy 1998 (CHO): 3 Na+, 1 H+ in, 1 K+ out per glutamate. Huang & Ferrell 1996: MAPK cascade Hill
  4-5 without any cooperative enzyme. Goldbeter & Koshland 1981: zero-order ultrasensitivity. Black & Leff 1983:
  hyperbolic occupancy then hyperbolic transduction (tau). Estrada 2016: at equilibrium n sites bound the Hill
  coefficient by n. Hoppe 2016: PU.1/GATA1 not a stochastic switch. PMID 20008115 was a wrong guess of mine for
  Keramidas (an unrelated ENaC paper); not used.
  Next: Sulzer 2016, Herman & Jahr 2007, Simpson 2007 full texts by the PubMed tool (Q17); then write the record.
- Step 19 (done). Q17 sources: Sulzer, Cragg, Rice 2016 full text by the PubMed tool (saved
  PMC4850498_PMC2094104_pubmed_tool.json): resting [DA]o "low (10-20 nM)", single-pulse overflow 100-400 nM, D2 high
  affinity 10 nM, D1 low affinity 1 uM; no Km number printed. Wu et al. 2001 abstract: DA uptake Km "approximately 0.2
  microM" in intact striatum. Herman & Jahr 2007 abstract: ambient glutamate "near 25 nM" in slice. Simpson 2007: the
  tool returned an EMPTY full text; abstract only. Consensus search (1): Blazey 2025 abstract ("unlike hexokinase 1,
  HK2 is not saturated at euglycemia"), Kapoor 1989 abstract (rat brain hexokinase Km for glucose 0.067 mM), Purich &
  Fromm 1971 abstract (inhibited hexokinase "responds to changes in glucose concentration"). All appended to the
  excerpts file.
- Step 20 (done). v0.4 release graph (history only; data/releases/v0.4/graph/edges.parquet): 94,786 edges of three
  relation types (product_of, substrate_of, catalyzed_by), no negative edge, so no mutually repressing pair; it says
  nothing about v5.
- Step 21 (done). Counted the pinned CollecTRI input with the build's own sign rule (script and output beside the
  record, `..._collectri_mutual_repression.py/.txt`; file sha256 17047c17...): 47,640 directed gene pairs, 8,003 only
  negative, 914 pairs regulated both ways, 65 mutually negative pairs (listed). An input count, not a graph count.
  Next: read the docstrings of the less obvious relations, then write the record section by section.
- Step 22 (done). Three more Europe PMC fetches: PMC2806416 read (Keramidas & Harrison 2009, saved 50ee5f39f0e341b5.txt;
  fits a Hill equation, no coefficient found in the text searched); PMC6138284 (Lagrange 2018) and PMC3894357
  (Schneider 2013) answered 500 once each (transient; not retried, so the sodium Hill coefficient of GLT-1c and
  Lagrange's Hill slopes are NOT read). PMC6580154 (Buchwald 2019, Front Pharmacol 10:605) had been read by the
  backgrounded loop (dbcf1c957341b884.txt): a cascade of hyperbolic functions "can be represented by a single
  hyperbolic-type response function"; receptor reserve examples.
- Step 23 (done). Derivations D1-D3 checked numerically (`..._derivation_checks.py/.txt`): two hyperbolas in series
  are one (K = K1 K2/(1+K2)); consumer load rho = 1 - e and slope 1/e; Hill elasticity n K^n/(K^n + S0^n).
  Next: write the record (sections 1-9).
- Step 24 (done). Record sections 1-3 written ((c1): measured table, classes with residual error, what it means for
  e, the S0/K alternative, options A-D). Next: section 4 ((c2)).
- Step 25 (done). Corrected two slips in section 3 (the substrate class removes two-fifths of the variance, not a
  third; a measured K is 1.7 times tighter than a substrate median, not 2.3). Section 4 written ((c2): derivations,
  the relation table, representative kinetics). Next: section 5 (Q17), then 6-9.
- Step 26 (done). Fixed two table rows (the reverse-transport relation is a parameter name seen only in a test; the
  isoform count was my own and is removed). Section 5 written (Q17: criterion rho = 1 - e, table of pools, the 65
  CollecTRI pairs and Hoppe 2016). Next: sections 6-9 (not settled, owner questions, works, files), then a final
  read-through for the forbidden word and for unsourced numbers.
- Step 27 (done). Sections 6-9 written (what is not settled, nine owner questions, works with the copy read, files).
  Corrected the fetch tally in section 6 (12 of 18 articles not served by Europe PMC; three then read in full by the
  PubMed tool) and a row label in 3.4 (the two-thirds and 83% are for all sites, not for biosynthetic reactions).
  Checked: the word the owner asked not to be used does not occur in the record or this log; no line over 1,500
  characters.
- Step 28 (done). Read-through of the record against the saved texts for each quoted passage (see the final entry).
- Step 29 (done, final). Mechanical quotation check (`SAT-C_scripts/quote_check.py` in the pass folder): every quoted
  fragment in the record (45, of 15 characters or more) is word for word in a saved text of the pass folder or in
  the repository's own decision log or settle-point record. Two phrases of my own that had stood in quotation marks
  in section 5.1 were unquoted. Whether each quotation supports what it is cited for is Fable's reading above and is
  owed a check round like any pass.
  State at return: record complete (sections 1-9). Owed, none of it by this pass: licence verification and
  bibliography entries (Opus); registration of the record in `configs/documentation_registry.json` before any commit
  (the session); a check round; the nine owner questions of section 7. Not obtained and named in section 6: ENKIE's
  Supplementary Table S1; Bar-Even 2011's full text; Schneider 2013 and Lagrange 2018 full texts (Europe PMC 500 once
  each; PubMed Central holds both, PMC3894357 and PMC6138284).
