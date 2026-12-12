# Check progress log: SETTLE-LOOPS substance check (Fable 5.2), 12 December 2026

- Step 0: model named in system prompt is Fable 5.2; proceeding. Read record in full next.
- Step 1: Read the record (878 lines), its progress log (steps 1-24), `derivation_checks.py` and its output,
  `genes_transport.txt`, `genes_enzymes.txt` (creatine kinase, lactate rows), `label_genes_output.txt`. Recomputed by
  hand: the C table of 2.2, K2, K3's loop gain, the K5 table (rho, slopes, fold rises), K8's four bounds, the 27 ratio.
  All agree with the record (one rounding: rho at -25 kJ/mol is 0.00006, written 0.0001).
- Step 2: Re-read in the saved copies (pass folder `SETTLE-LOOPS_pages/`): Park 2016 full text (six quotations in
  context); Novak and Tyson 2008 full text (two-component statement, three-component statement, Table 1, and the
  sentence the pass logged at step 14 but did not use: "the time scale for protein degradation must be < 10 min");
  Fornasiero 2018 (lifetime is defined there as half-life, so 8.12 d against 7.1 h is like against like); Savtchenko
  2015 full text; Wallimann 2011 full text; abstracts of Fernstrom 2007, Quinsey 1998, Badawy 1982, Reed 2010, Wu 2001,
  Wu 2007. Findings so far:
  (a) Savtchenko's full text, which the pass read, says "astroglial release of GABA through GAT-3 has been suggested"
      (their refs 18-20: Kersante 2013, Heja 2009, Heja 2012) and "GABA transporters in neurons and astrocytes operate
      close to their equilibrium potential". The record's "None read names GAT-3 (SLC6A11) for it" is contradicted by a
      source it read. Bears on owner question 3 and V2.
  (b) Wu 2001's abstract does not name GAT-1; it says "the GABA transporter" and names the antagonist SKF-89976a. GAT-1
      is named by Wu 2007 and Savtchenko. Also in that abstract and not in the record: the leak current "increased
      slowly over 4 d of treatment with 100 microm vigabatrin"; untreated cells showed no spontaneous efflux.
  (c) Fernstrom 2007 abstract: the tyrosine effect is "exclusive to actively firing neurons" - omitted in 2.2, and it
      sits against 5.4's "flat top" reading of the same enzyme.
  (d) K7's "exact substrate-inhibition law" is S/(K+S) x Ki/(Ki+S), i.e. the product of the two factors by definition;
      the classical (Haldane, uncompetitive) law S/(K + S + S^2/Ki) differs by the term S K/Ki in the denominator.
  (e) Novak and Tyson's "<10 min" protein degradation for an oscillating loop against 3.2's use of the brain median
      lifetime of 8.12 days for "a transcriptional loop".
  Next: repository checks (encoder header on how loop weights are set; 9.112's 11.3 mV; bicarbonate at GABA_A;
  ACTION_TYPE_SIGN), then numerical tests of 3.1's scope, then second sources for (a).
- Step 3: Repository checks. Encoder header (`linear_response_encoder.py` lines 25-140): loop weights are relation gains
  divided by in-degree, so the built loop's d is an equal-share value, not a flux share. `membrane_potential.py`: rest
  -72.6, E_Cl reported -83.8 and computed -83.67 (margin 11.2 or 11.1 mV; 9.112's text says 11.3); the module holds no
  bicarbonate term for GABA_A. The action-type sign table gives PARTIAL AGONIST 0.5 (line 123), as the record says.
- Step 4: Numerical tests of the scope of 3.1, in the scratchpad
  (`/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/CHECK-SETTLE-LOOPS/scope_checks.py`,
  output `scope_checks_output.txt` beside it; test values, not physiology). T1: in the record's own random three-node
  test the verdict changes split 527 (stable at equal rates, unstable at random rates) against 166 (the reverse). T2: two
  pools that are both substrates of two reactions, wired only with reaction-substrate loops, have a real unstable mode
  once edge weights pass about 2 (a positive four-node cycle made of the two-node loops). T3: several three-node
  negative rings through shared nodes are unstable with every ring below 8 (two rings at 5; ten at 1). T4: a ring of
  three reactions sharing substrates, again only two-node loops as edges, shows oscillatory instability and a verdict
  that changes with rates. So result 1 does not carry from an isolated loop to the graph, and R1's per-cycle bound is
  not a sufficient test.
- Step 5: Second sources read through the PubMed connector (abstracts; notes saved in the scratchpad as
  `CHECK-SETTLE-LOOPS/pubmed_second_sources.md`): Heja 2009 (PMID 19777062), Heja 2012 (PMID 22420899: reverse action of
  "GAT-2 or GAT-3"), Kersante 2013 (PMID 23381899), Walker 2012 (PMID 22679394: constant CRH produces ultradian
  oscillations in the rat, measured; "becomes disrupted for higher levels of CRH").
- Step 6: Re-read Park 2016 around the free energies: the 0.3 kJ/mol "10 to 9" figure is the textbook value the paper
  argues against ("the actual situation in cells is different"), not a measurement; measured drops are larger, "only
  the triose phosphate isomerase step having a drop less than 2 kJ/mol in all organisms"; pyruvate kinase is "far enough
  from equilibrium ... to exert flux control". Walker 2010: the constant-CRH statement is about the paper's simulations,
  and the 47.2 to 54.6 min interval is cited there from Windle et al. 1998.
- Step 7: Writing the check file. Next: return findings.
- Step 8: Check file written. Finished, 12 December 2026: four blocking (B1-B4), ten non-blocking (N1-N10).
