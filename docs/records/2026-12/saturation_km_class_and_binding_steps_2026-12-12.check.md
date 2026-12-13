# Check of substance: pass SAT-C (Km class median, single binding steps, Q17's remainder)

12 December 2026. Research, done on Fable 5.2. Record checked:
`docs/records/2026-12/saturation_km_class_and_binding_steps_2026-12-12.md` with its progress log, its three scripts
and the saved pages of the pass folder (`.../scratchpad/fable_queue_1212/SAT-C_pages/` and `SAT-C_text/`). Progress
log of this check: `saturation_km_class_and_binding_steps_2026-12-12.check.progress.md`. This check edits nothing but
its own two files, rules nothing, and leaves existence of works, word-for-word quotation and pointers to the
mechanical round (`...mech.progress.md`).

**Verdict.** The record's reading of its sources is mostly faithful, its derivations D1 to D3 are right, and its
separation of measured, inferred and open is better than usual. Four things have to be corrected before its options
go to the owner, because each changes a number or a proposal the owner is asked to rule on (section 1). Fourteen
smaller points follow (section 2).

What was re-read for this check: Kroll et al. 2021, ENKIE, Dourado et al. 2021 and Park et al. 2016 in the saved
full texts; the Bennett excerpt; the whole excerpts file; Sulzer et al. 2016 at the passages cited; rows 9.167 and
9.81 notes (2) and (3); Q17; and the code defining the relations of section 4.2. Not re-read: Buchwald beyond the
two quoted passages, Keramidas beyond its abstract, Mortensen beyond its method and the quoted values.

## 1. Blocking findings

### B1. The "measurement floor" of 0.53 mixes two error metrics

The record sets the scatter between repeat measurements of one pair at an sd of 0.53 in log10 Km (3.4-fold) and
compares it with 0.81 (best predictor) and 0.89 (substrate only). The 3.4 is not an sd. Kroll (saved text, line 82):
"we consider the mean relative prediction error MRPE = 4.1, meaning that our predictions deviate from experimental
estimates on average by 4.1-fold. This compares to a mean relative deviation of 3.4-fold between a single KM
measurement and the geometric mean of all other measurements". The 4.1 and the 3.4 are one metric, a mean fold
deviation. The same model's root squared error is 0.81, which is 6.4-fold. So the record compares a mean deviation
(3.4) with roots of squared error (6.4, 7.8).

On one metric (measured): the full model 4.1-fold against repeat measurement 3.4-fold. Carried to the root-squared
scale by the model's own ratio (my arithmetic, inferred: 0.81 x log10 3.4 / log10 4.1), the floor is about 0.70,
that is 5-fold, not 0.53.

What this changes in the record:

- Short answer 1 ("two measurements of the same pair differ by about 0.5 (3.4-fold)"), the last measured row of
  3.2, and the first row of the table in 3.3 (computed at 0.53; at 0.70 a true e of 0.5 spans about 0.17 to 0.83).
- "No class comes close to the measurement floor ... the best published predictor sits at 6-fold" (3.2). On one
  metric the best predictor is at 4.1 against 3.4: it is close to the floor.
- "it is about 1.7 times tighter than a substrate median on the log scale (0.53 against 0.89)". With 0.70 it is
  about 1.3 times.
- Question 4 to the owner, and the weight of option (D) against (A) and (B): a sourced single value is only
  modestly better than a stand-in, which is a stronger statement than the record makes and bears on the choice.

ENKIE's main text points the same way (line 28: "multiple measurements with the same protein span several orders of
magnitude" for some parameters); its residual sd per level, in the unread Supplementary Table S1, is the direct
measurement of this floor and should be read before a number is given to the owner.

### B2. "Substrate median, residual 8-fold" is labelled measured and is not a measurement of a median

Option (A) is the median Km of the same substrate at other enzymes. The 0.89 to 0.91 the record gives it is the
error of Kroll's substrate-only model, which is gradient boosting on a learned fingerprint of the substrate's
structure (saved text, lines 31, 38, 52), trained on 9,340 pairs. That is a different estimator: it borrows across
substrates of similar structure, and it is not what the build would compute. The only source read that fits
something like option (A), a model per substrate from that substrate's other Km values, is Borger et al. 2006, and
it leaves 1.01 against 1.16 (10-fold; Kroll, line 78, gives it as "MSE = 1.02" for "substrate-specific statistical
models"). The record lists Borger's row and then takes the 8-fold for the headline, for short answers 1 and 2, for
the third row of 3.3 and for question 1.

So the supported statement is: a per-substrate stand-in leaves between about 8-fold (a structure model, measured)
and 10-fold (a per-substrate linear model on 8 metabolites, measured, one source of undetermined review; see N9),
and the residual of a plain median has not been measured by any source read (not settled). The row's kind should
read "inferred from a structure model", not "measured".

It can be measured without new sources: Kroll's training and test tables are public (the paper names its
repository), and a leave-one-out median per substrate over them is a few lines of engineering. ENKIE's Table S1
gives the same thing as a variance component. Either should replace the proxy before the owner chooses between (A),
(B) and (D).

### B3. Four of the "one binding step" relations do not take note (2)'s map, and the record proposes it for them

Short answer 4 says of the one-step relations that "a Michaelis-Menten or Hill map is the physiology", and question
5 (i) proposes for ruling that they take the edge map, naming metabolite `inhibits`, `clears` and
`product_opposes`; the table adds `sequesters`. Note (2) of 9.81 defines its map for a rate that rises with its
ligand: f(x) = e x / (1 + (1 - e) x), gain e at rest. For these four the physiology is another form.

- **Metabolite `inhibits` (derived here; checked numerically, largest difference 6e-14 over 10,000 draws).** A rate
  proportional to Ki / (Ki + I) changes by g(x) = -(1 - e) x / (1 + (1 - e) x) for a fractional change x of the
  inhibitor, with e = Ki / (Ki + I0). The gain at rest is -(1 - e), the floor is -1 as the inhibitor rises, and the
  ceiling I0 / Ki is reached as it falls. With substrate competing (Bennett's Km(1 + [I]/Ki), already in the record)
  the gain is -(I/Ki) / (1 + I/Ki + S/Km), smaller again. The consequence reverses the record's reading in 3.4 and
  4.2. Park finds inhibitors "near or below K_i"; the record writes "so e is near 0.5 or above". Under the right
  form that means a gain of magnitude 0.5 **or below**, near zero for an inhibitor well under its Ki. Note (2)'s
  map with the sign turned would give such an edge a gain near one.
- **`sequesters`** runs from the carrier to the compound at sign -1 (the entry-node module, lines 80 to 87). With
  the compound well below the carrier's concentration the free fraction is Kd / (Kd + C), the same form in the
  carrier: gain -(1 - e) with e = Kd / (Kd + C0). A tightly bound compound (C0 far above Kd) has gain near -1; note
  (2)'s map with that e would give it a gain near zero.
- **`clears`** runs from the enzyme to the compound. Rate is proportional to enzyme amount, so the edge's source
  has no binding constant; the constant the record names (the enzyme's Km for the compound) belongs to the edge's
  **target**. It enters as the consumer law of section 5.1, not as a map on this edge.
- **`product_opposes`** is built as "linearised mass action" (`build_physiology_graph.py:220`). For a reversible
  Michaelis-Menten step the elasticity to the product has a thermodynamic term, -r / (1 - r) with r the
  mass-action ratio over the equilibrium constant, and a binding term, -(P/Kp) / (1 + S/Ks + P/Kp) (standard
  reversible rate law; derivation not sourced in this check). Near equilibrium the first term dominates and grows
  without bound, so "otherwise linear near equilibrium" and "the reverse Km" both miss the governing term. The
  record cites no source for this row.

None of this disputes that these are single binding steps (except `clears`, whose step is on the other node). It
disputes that the question "one step?" settles the map. The table needs a column for the form (rising, gain e;
falling, gain 1 - e; target-side consumer; thermodynamic), and question 5 (i) should not offer the four for the
note (2) map as worded. The same form governs repression (N11).

### B4. The short answers contradict the table they summarise

- `g_alpha_regulates_effector`: short answer 4 lists it under "several steps in series"; the table of 4.2 classes
  it "**one** binding step in principle". Question 5 (iii) ("the multi-step signalling ... relations left linear")
  then leaves its fate unclear.
- `product_opposes`: short answer 4 lists it under "no binding at all"; the table classes it "**one**", the
  readings call it "a binding step", and question 5 (i) proposes it for the map.
- `redox_capacity`: the table classes it "**one**"; short answer 4 does not list it among the one-step relations
  and puts "the redox pool relations" under no binding, which reads as including it.
- `oxidatively_modifies` and protein-protein `binds` appear in the table and in no group of short answer 4.

The owner rules from the short answers and the questions, so they have to match the table.

## 2. Non-blocking findings

- **N1. Dourado is not a second E. coli sample.** The record sets Dourado's "typically 2 times" against Bennett's
  "59% ... more than 10-fold" as two samples that disagree (3.4). Dourado computes its ratio on the concentrations
  of its reference [12], glucose minimal medium, 43 assayed metabolites (saved text, lines 48, 61), which its
  reference list shows to be Bennett et al. 2009, restricted to substrates with a dominant consuming enzyme (66
  pairs, S/Km about 2.3). Park's E. coli figure also rests on that laboratory's measurements. So the three E. coli
  figures (two-thirds, 83%, twofold) are one body of concentrations under three selections of pairs and Km values,
  and their spread shows how much the selection matters, not biological disagreement.
- **N2. A row of 3.2 contradicts a source it cites.** "The substrate's resting concentration: Km tracks it within
  about tenfold for most pairs ... Bennett, Park, Dourado". Bennett reports 59% of pairs more than tenfold above
  Km. The row holds for Dourado's selection only.
- **N3. Central carbon is overstated.** Bennett: such pairs "were enriched in the region ... within 10-fold of K_m"
  (p < 0.0002); Park: "often near K_m". The record's "Central carbon pairs lie within tenfold of Km" and 3.4's
  "centred near 0.5" are stronger than either. Enrichment is measured; the centre is inferred.
- **N4. Option (C) carries no residual, so it cannot be weighed against (A) and (B).** Within a class the ratio
  spreads over two decades by the record's own rows (central carbon e "0.1 to 0.9"), which is the same
  near-ignorance at e = 0.5 that 3.3 charges to the Km median. Park's Supplementary Data Sets 2 and 3 hold the
  per-site concentrations and constants for the mouse kidney line; the sd of log10(S/K) per class, computed from
  them, is the number option (C) needs. Not tried by the pass. Without it short answer 3 should not read as if (C)
  were the better-supported stand-in.
- **N5. Option (D) is not neutral, and the modelling rule asks that this be said.** A linear edge is the map at
  e = 1, substrate far below K. The sources put two-thirds of sites above Km and cofactor sites more than tenfold
  above. Leaving `cosubstrate_of` edges linear for want of a sourced K is therefore contradicted by the one thing
  the sources agree on. The record's sentence that all four options "fall short ... for want of data, not for a
  numerical reason" is fair for (A) to (C); for (D) the departure from the measured typical case should be stated
  beside the option, as the rule's justification.
- **N6. Section 5.1 keeps a label the progress log says was corrected, and short answer 6 outruns its row.** The
  row "Metabolites of biosynthetic pathways in general" carries the all-sites two-thirds (the same label was
  corrected in 3.4 at step 27). Short answer 6 says brain glucose against hexokinase 1 "is" such a node; the row
  says the brain glucose concentration "was **not read**" and the load is inferred, with a quotation from a
  simulation. The short answer should say inferred.
- **N7. Two descriptions are not in the saved text.** Kapoor et al. 1989: the abstract gives the Km "in normal
  brain tissue"; the record's "purified from rat brain" is not supported by what was read. Schneider et al. 2013:
  the saved excerpt does not give the holding potential the record states (-120 mV).
- **N8. The preparation rule as applied misses the larger effect.** Within mammalian cells the assay moves the
  constant more than the cell does: EAAT2 by uptake of label 97 µM (Arriza) against GLT-1c by patch clamp 9.6 µM
  (Schneider), tenfold; GABA-A α1β2γ2 in HEK cells 6.6 µM (Mortensen) against 17.4 µM (Verdoorn), 2.6-fold, the
  size of the oocyte offset the record reports. So "HEK or mammalian-cell values" does not yet make one method;
  the uniform-method rule needs the assay named too (uptake or current, the holding potential), and the range "10
  to 97 µM" used in 5.1 is a range across methods. The conclusion drawn there (glutamate far below Km) survives it.
- **N9. Borger et al. 2006 is cited against the rule for a work of undetermined review.** The record says each
  claim cited to it "is also carried by Kroll et al. 2021". For the 1.16 that holds (Kroll's own 1.38 squared).
  For the 1.01 it does not: Kroll only reports Borger's figure, and CLAUDE.md says a source citing the work is not
  the second source. After B2 the 1.01 matters more, so its status has to be settled (the volume's front matter)
  or the number re-measured as B2 proposes.
- **N10. Activation nodes are per receptor gene; the proposal asks for a constant per isoform.** Question 5 (ii)
  proposes "a per-isoform EC50 and coefficient". The graph's activation nodes are `RCPT_<gene>`
  (`neurotransmission_regulation.py:8`), one per subunit gene; `docs/curated_presynaptic_receptors.csv` lists 36
  genes, 13 of them subunits of ligand-gated channels (GABRA1, GABRB2, GABRG2, GLRA1, GRIA1, GRIK2, GRIK3, GRIN1,
  CHRNA3 to CHRNA7, CHRNB2, CHRNB3 among them). An EC50 that varies 80-fold by assembly has no node to sit on, and
  choosing one assembly for a subunit's node is a curation choice that needs its own source per node. The record
  does not raise it.
- **N11. Section 5.2.** (a) "So the textbook case does not rest at a co-expressed balance point ... in a committed
  cell one partner is already low" stands under "What sources say" but is the record's inference from Hoppe's
  abstract, which is about progenitors making the choice; it should be marked inferred. (b) The extension to the
  other lineage pairs is argument by resemblance between gene pairs. The record marks it inferred and puts no gene
  on an edge by it, so the analogy rule is not broken, but nothing should be built on it; the tabulation of
  question 8 is the right route. (c) The 65 include pairs that are not plausibly each a repressor of the other's
  gene (CREBBP and EP300, PARP14 and PARP9, and the receptor pairs the record already doubts), so the count is a
  count of curation rows, as the record says of the glucocorticoid receptor pairs only. (d) Repression follows the
  falling form of B3: a target under a repressor at R0 against K has gain -(1 - e) and ceiling R0 / K when
  released. Whether the settle-point example R16 used that form or note (2)'s is for that analysis to state; it
  decides where "near the floor" lies.
- **N12. Single-source values carry the "No" rows of 5.1.** Resting dopamine (one review, giving 10 to 20 nM for
  microdialysis and voltammetry together), the transporter's Km (one abstract), ambient glutamate (one abstract).
  CLAUDE.md treats quantitative microdialysis as method-dependent. Higher resting estimates by other voltammetric
  methods exist in the literature as I recall it (not read; to be checked), and at 100 nM the load would be about
  0.3, still under 0.5, so the reading is probably robust; the row should carry a second source and the method.
- **N13. "Two independent analyses" (3.2).** Kroll and ENKIE are two methods on largely one database (BRENDA; ENKIE
  adds SABIO-RK and scores itself on Kroll's test set). Independent in method, not in data.
- **N14. Sources that should have been tried.**
  - Kroll's S1 Data: predicted Km for 47 genome-scale models including Homo sapiens (saved text, line 21). It is a
    ready form of option (B) and is not mentioned.
  - ENKIE's Supplementary Tables S1 and S5 at the publisher (named as not tried). The article's own licence
    statement, CC BY 4.0, is in the saved text (line 7) for the Opus pass to verify; the package's licence is
    separate.
  - Park's Supplementary Data Sets 2 and 3 (N4).
  - Naqvi et al., the primary paper behind the SOX9 statement, which is held only through a search excerpt of a
    review that is not the version of record.
  - The parameter-balancing papers of Liebermeister and co-workers, which publish prior distributions for Km by
    kind of constant (from memory; to be searched), for the class question.
  - For Hill coefficients and EC50 of ligand-gated channels: GtoPdb through the owner's API key (a permitted
    route), and the tables of the receptor papers themselves.
  - For a Kd of a G alpha subunit at adenylyl cyclase, and for brain glucose, no source was sought; both are named
    as open, which is accurate.
  - Review status: Domingo et al. is cited by the DOI of a reviewed preprint's third version; the mechanical round
    found a PubMed record. Whether a version of record exists should be written beside it. The Veitia and Birchler
    article is used only as a pointer, correctly.

## 3. What was tested and held

- **Derivations.** D1 (two hyperbolas in series are one, K = K1 K2 / (1 + K2)), D2 (load 1 - e, slope 1 / e), D3
  (Hill elasticity n K^n / (K^n + S0^n), above one below K (n - 1)^(1/n)): re-derived by hand, agree with the
  scripts' outputs. The arithmetic of 3.2 (square roots, fold values, the ENKIE 0.86) and of 3.3 (logit shift, the
  7% and 25%, the 1/e² ratio against note (2)) is right given its inputs; B1 and B2 are about the inputs.
- **Quotations in context.** Kroll's squared errors and R² values, the unseen-combination 0.79, the domain split
  (0.64 for Eukarya is the full model's, as the record says), the 10% of entries; ENKIE's nesting, 13.2%, 0.46
  against 0.53, calibration; Bennett's 83%, 59%, 26%, 19 and 14 of 26, the caveat and the swings passage; Park's
  two-thirds, cofactors, NADP+, degradative substrates and inhibitors; Dourado's wording; Sulzer's three passages;
  Buchwald's two; the abstracts in the excerpts file. Each says what it is cited for, with the exceptions in N2,
  N3, N7 and N11 (a).
- **The claim that few relations are one step**, the reading of `regulates_transcription_of` as several steps, and
  the reading that a cascade's K and n are properties of the cascade: supported by D1 and by the sources cited,
  with the preparation of the 4 to 5 stated. The correction to note (3) (the factor does bind; the edge is longer
  than the binding) is sound.
- **Rules.** No gene is put on an edge. No learned parameter is proposed; option (C) is by rule. The physiology
  rule is addressed in 3.5 (see N5 for (D)). Licences and bibliography entries are left to Opus and said to be.
  Transient failures of Europe PMC are reported as transient. The word the owner asked not to be used does not
  occur in the record.
- **Not re-run.** The CollecTRI count (`data/raw` is not in this worktree); the 18 pairs the record names were
  found in the saved list. The statement that currency pairs have no depletion edge was not re-read in the code.

## 4. Corrections the record would need (for the session; this check edits nothing)

1. Replace 0.53 by the floor on one metric, give both metrics, and redo the first row of 3.3, the "1.7 times", the
   "no class comes close" reading and question 4 (B1).
2. Mark the substrate-median residual as inferred from a structure model, give the 8 to 10-fold range, and measure
   the median's own residual from Kroll's public tables or read ENKIE's Table S1 (B2).
3. Add the form of the map to the table of 4.2 and take metabolite `inhibits`, `sequesters`, `clears` and
   `product_opposes` out of question 5 (i) as worded; correct "so e is near 0.5 or above" for inhibitor sites to
   the gain it implies (B3).
4. Make short answer 4 agree with the table (B4).
5. The smaller wording points of N1 to N3, N6, N7 and N11 (a).
