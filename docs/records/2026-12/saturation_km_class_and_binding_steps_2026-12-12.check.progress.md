# Progress log: substance check of pass SAT-C, 12 December 2026

Record checked: `saturation_km_class_and_binding_steps_2026-12-12.md`. Report: `...check.md` beside it.
Model: Fable 5.2 (named in the system prompt). Nothing but the report and this log is edited.

- Step 1 (done). Read the record (488 lines) and its progress log (29 steps) in full. Next: the mechanical check's
  log, the saved pages in the pass folder, the three scripts' outputs, then re-read sources where a conclusion rests.
- Step 2 (done). Read the mechanical check's log (identifiers and existence confirmed there; not repeated), the three
  scripts and outputs. Internal comparisons found so far: short answer 4 puts `g_alpha_regulates_effector` under
  "several steps" and `product_opposes` under "no binding", while the table of 4.2 classes both as **one**; row label
  "biosynthetic pathways in general" in 5.1 carries the all-sites figures; row "resting concentration ... within
  about tenfold for most pairs" in 3.2 against Bennett's 59% above tenfold.
- Step 3 (done). Re-read Kroll et al. 2021 in the saved text (SAT-C_text/65a1dbc2674b09b9.plain.txt, lines 16, 31,
  38, 52, 57, 61, 73, 78, 82). Findings: (i) the 3.4-fold is a MEAN RELATIVE deviation, the same metric as the
  model's MRPE 4.1 (which goes with MSE 0.65, root 0.81 = 6.4-fold). The record turns 3.4-fold into an sd of 0.53
  and sets it against roots of squared error (0.81, 0.89): two different metrics. On one metric the full model is at
  4.1 against 3.4. (ii) "substrate only" is a gradient boosting model on a learned fingerprint of the substrate's
  structure, not a median over the substrate's other Km values; the nearer analogue of option (A) is Borger's
  per-substrate linear model, which Kroll reports as MSE 1.02. (iii) Kroll's S1 Data holds predicted Km for a Homo
  sapiens genome-scale model; not mentioned in the record. Next: ENKIE, Bennett, Park, Dourado.
- Step 4 (done). Re-read ENKIE (SAT-C_text/cc6053a14a4d6f1b.plain.txt, lines 27-31): quotations support what they are
  cited for; both ENKIE and Kroll draw on BRENDA, so "two independent analyses" are two methods on largely one
  database. Bennett excerpt (SAT-C_pages/PMC2754216_excerpt_bennett2009.txt): central carbon pairs are "enriched" in
  the within-tenfold band, not all within it; ATP and NAD+ "typically ... more than 10-fold" supports 3.4's first row.
  Park (PMC4912430.plain.txt, lines 55, 159): supports the quotations; Km for the mammalian line is from mouse, else
  human, BRENDA entries, geometric mean. Dourado (d24cb34eb9700092.plain.txt, lines 48, 52, 61, 83): the "2 times"
  is computed on the metabolite concentrations of its reference [12], glucose minimal medium, 43 metabolites, which
  its reference list shows to be Bennett et al. 2009; so it is not a second E. coli sample.
- Step 5 (done). Read the excerpts file whole. Kapoor 1989's abstract says "normal brain tissue", not purified
  enzyme; Schneider's excerpt does not give the holding potential the record states (-120 mV); Verdoorn's HEK value
  for a1b2g2 (17.4 uM) is 2.6 times Mortensen's HEK value (6.6 uM), the size of the oocyte offset; Arriza's
  mammalian-cell uptake Km for EAAT2 (97 uM) is ten times Schneider's mammalian-cell patch-clamp Km for GLT-1c (9.6).
  Sulzer (PMC4850498.plain.txt, line 255): the 10-20 nM is given for microdialysis and voltammetry together, in a
  review. Mortensen and Keramidas: no Hill coefficient printed in the text (confirmed by search).
- Step 6 (done). Read rows 9.167 and 9.81 notes (2), (3) in `docs/open_decisions.md`, and Q17
  (`settle_point_as_decided_2026-12-08.md` lines 741-743). Note (2)'s map is for a rate that RISES with its ligand.
  Derived and checked numerically (10,000 draws, largest difference 6e-14; scratch only): for a rate proportional to
  Ki / (Ki + I), the fractional map is g(x) = -(1 - e) x / (1 + (1 - e) x) with e = Ki / (Ki + I0): gain at rest
  -(1 - e), not -e. With a competitive inhibitor and substrate present the gain is -(I/Ki) / (1 + I/Ki + S/Km),
  smaller still. So an inhibitor below its Ki (Park's finding) has a gain near zero, where note (2)'s map with the
  sign turned would give a gain near one.
- Step 7 (done). Read the code for the relations the finding touches (read-only): `build_physiology_graph.py:220`
  (product_opposes is "linearised mass action"), the entry-node module lines 80-87 (`sequesters`, `clears` run from
  carrier or enzyme to the compound at sign -1), `redox_pools.py:24`, `neurotransmission_regulation.py:8` and
  `docs/curated_presynaptic_receptors.csv` (activation nodes are per receptor GENE; 36 genes, 13 of them subunits of
  ligand-gated channels, so a per-isoform EC50 has no node of its own). `data/raw` does not exist in this worktree,
  so the CollecTRI count was not re-run here; its listed pairs were compared with the record's two groups by eye
  (all 18 named pairs are in the list).
- Step 8 (done). Report written: 4 blocking findings, 14 non-blocking. The word the owner asked not to be used
  does not occur in the report or this log. Nothing else edited. Model unchanged (Fable 5.2); no reply was stopped.
