# Check of substance: fixed quantities, the membrane-potential row, held nodes, shared pools, class routing and slopes (12 December 2026)

Checked: `settle_fixed_quantities_and_pools_2026-12-12.md` (passes SETTLE-FIXED and SETTLE-FIXED-REST), with its
progress log, its two arithmetic scripts and outputs, and the saved pages of both passes. This check edits nothing but
itself and its log (`settle_fixed_quantities_and_pools_2026-12-12.check.progress.md`).

**Model.** Fable 5.2 (`claude-fable-5-2`), named in the system prompt, checked at the first step; no fallback and no
stopped reply.

**What was done.** The record was read in full. Each conclusion was tried against its source read in context, against
the code it describes and, where it counts on a graph, against the same scratch graph. Arithmetic blocks F1 to F8 were
re-done by hand at the figures the text relies on. Thirteen saved abstracts were re-read; two new abstracts were read
(saved in `<scratchpad>/fable_queue_1212/CHECK-SETTLE-FIXED_pages/`). Existence of works, word-for-word quotation and
pointers are the mechanical check's (Opus) and are not repeated here.

**Graph.** No v5 graph exists. Counts below are from scratch graph H (`<scratchpad>/nax_edge_challenge_1208/chk_H`,
build of 8 December 2026, not a release, not v5), measured 12 December 2026, and are history for any later graph.

**Verdict in one paragraph.** The record is careful about its graph, its abstracts and its test values, its arithmetic
reproduces, and most of its conclusions stand: A1 for occupancy, state-dependent binding and openable shares; B1 at
`VM_c`; the three-way split of A6 (the counts reproduce on H); A5's direction and the region dependence; the
hyperbolic form for chain enzymes; O3's finding that a bound below one is not the physiology. Five conclusions do not
stand as written and should be corrected before the owner is asked to choose among the options that rest on them.
Fourteen smaller points follow.

## 1. Blocking findings

### B1. The cascade figure "4 to 5" is a three-kinase cascade's slope, entered as one edge's (6.1, 6.3 items 1 and 5, O-20b, section 0)

The record separates an edge's slope from a system's slope (6, "What a slope is here") and then places Huang and
Ferrell 1996 in the table of edge slopes, on `activates` and `inhibits` edges "between signalling proteins", and
proposes "5 for regulatory edges through cascades" as a per-relation bound (O-20b (ii); (iii) gives (0, 5) to every
such type). Re-read (saved page A `2a066b2cda4dab5c`): the cascade is "a highly conserved series of three protein
kinases", the finding is that "the cascade arrangement has unexpected consequences", and the 4 to 5 is "The
stimulus/response curve of the MAPK", the third kinase, against the stimulus to the first. It is the product of
several steps' slopes, each step being an edge (or more) in the graph, so by the record's own definition it is a
system figure. The abstract gives no per-step slope. Consequences: (a) 6.3 item 1's list of "Sourced edge slopes above
one" loses this entry (the ligand-gated Hill coefficients remain, and they suffice for O3's finding); (b) 6.3 item 5's
"upper figure of about 5" for regulatory edges is unsourced as a per-edge figure; (c) a per-edge bound of 5 would admit
5 x 5 x 5 across the three tiers the source measured at 4 to 5 in all. What a single covalent-modification step can do
is Goldbeter and Koshland 1981 (theory, one cycle, no upper limit near saturation), which the record cites correctly.
To be tried: the full text of Huang and Ferrell 1996 for the per-tier Hill coefficients, and Ferrell's later account
of how steepness accumulates down a cascade. O-20e's "second source owed" does not cover this: the fault is the level
the figure is assigned to, not the number of sources.

### B2. "The sign part of A4 falls to A12 on the present classes" rests on two cases and no search (5.1 items 2 and 3, 5.3, O-7e, section 0)

The record reads two reversals, finds both inside one model class, and concludes that on the present class list the
live part of A4 is the size error. It says "Between the model's 19 classes no reversal was read" and "It is not
excluded", but 5.3 and section 0 then state the re-sizing as the answer. No search for a between-class case is logged.
One exists for the transmitter the record already uses. Read for this check: Férézou et al. 2002 (PMID 12196560,
abstract, `66fd265cf0cef8f7`): the 5-HT3A subunit "was expressed selectively in a subset of GABAergic interneurons
coexpressing cholecystokinin (CCK) and vasoactive intestinal peptide (VIP)", in which "serotonin induced fast membrane
potential depolarizations by activating an inward current"; and Puig and Gulledge 2011 (PMID 22076606, review,
abstract, `5be5cd300454d27f`): 5-HT1A, 5-HT2A and 5-HT3A receptors "are selectively expressed in distinct populations
of pyramidal neurons and inhibitory interneurons". Against the record's own Avesar and Gulledge 2012 (84% of layer 5
pyramidal neurons inhibited through 5-HT1A), serotonin moves the membrane potential in opposite directions in
populations that sit in two different model classes: `cortical_interneuron` and `excitatory_neuron` are separate in
`CELL_CLASS_OF_CLUSTER_TYPE`. In graph terms the two routes (serotonin `binds` HTR3A, a pore into `VM_c`; serotonin
`binds` HTR1A, Gi/o, a potassium conductance into `VM_c`) converge on one node with opposite signs and class weights
that cross between the two classes. Limits of this refutation, stated: the 5-HT3A population is a subset of one class
(rat, slices), both sources are abstracts, and whether the built routes do converge on `VM_c` with those signs is the
count O-7f asks for. But it is enough that 5.3's "the sign part waits on a count on v5 or on a finer class list" and
section 0's "the sign part falls to A12 on the present classes" should read: live between classes for at least one
sourced case, and not searched further. Other candidates not tried by the pass: acetylcholine (muscarinic and
nicotinic receptors across pyramidal neurons and interneurons), dopamine at striatal cholinergic interneurons against
spiny neurons, noradrenaline's alpha-2 and alpha-1 receptors across classes.

### B3. The pH conclusion claims more than its sources give at therapeutic exposure (1.4, "What it implies", section 0)

The question asks which compartments' pH "the perturbations" move. Section 0 answers "two groups of the study's
compounds move a compartment's pH by about 0.2", and 1.4 says "The perturbations that move pH by a measured amount are
the carbonic anhydrase inhibitors among the study's medications (cytosol about -0.18 ...)". Re-read (saved page A
`0791c0b4faf6702d`): sulthiame at 1.0 to 1.5 mM and acetazolamide at 0.5 to 1.0 mM, bath concentrations in slices. The
record quotes these concentrations and does not compare them with exposure. Both are far above what is reached in
patients' plasma (tens of micromolar total, by this checker's knowledge; a search for a source for sulthiame's range,
`286acb31bca45f31`, returned no abstract that states it, so this comparison is unsourced here and is owed from the
repository's exposure rows or a label). Further, neither sulthiame nor acetazolamide appears anywhere in `configs/` of
this worktree (grep, 12 December 2026); topiramate and zonisamide do. So the measured -0.18 that bears on a study
compound at a concentration within its therapeutic range is topiramate's alone (25 to 50 uM; Leniger et al. 2004,
`6c49d396fed31f4f`): one paper, one laboratory, somata of CA3 neurons in the 4-aminopyridine slice model. For the
second group (lipophilic amines, lysosome) the record itself says the size "was not read"; section 0's "by about 0.2"
therefore covers one group, not two, and section 0 adds to its section against its own note that it "adds nothing".
The direction of the conclusion (37j's fixed pH is a departure for carbonic anhydrase inhibitors and lysosomotropic
amines) stands; the size and reach should be restated as: measured for one study compound in one preparation; class
effect shown only at millimolar concentrations; lysosome unsized; zonisamide not read. To be tried: brain pH under
acetazolamide or topiramate in people (magnetic resonance spectroscopy), lysosomal pH under therapeutic
concentrations of a lipophilic amine in neurons.

### B4. A "share" computed from class weights across a node's in-edges is not a share (O-7a (ii), 5.2 item 5, cross-cutting finding 1)

Finding 1 says a class's expression belongs on "the share an edge carries at its target in that class ... computed from
expression and class abundance, with no learned parameter", and O-7a (ii) defines it: "the shared weight times the
source's class weight, normalised over the target's in-edges of that relation in that class", "computed from the
expression table already used". Read in `mechanistic_pathway_learning/graph/brain_expression_weights.py`: a class
weight is a gene's nCPM (the largest over the class's cluster types) divided by that gene's own highest class plus a
half-saturation. It is a per-gene scale. Two source genes each at their top class both carry about 1 whatever their
abundances, so normalising over a target's in-edges, which come from different genes, compares numbers that are not on
one scale. That is the uniform-method rule's case (a quantity compared across populations, here across genes, by one
method), and the record does not raise it. The form holds for the pool case of section 4, where one gene's reaction is
compared across classes and abundance is the missing factor (O-8a (ii)); it does not carry over to a convergence node
or to conductance shares at `VM_c`, where in addition conductance per channel and open probability differ between
genes by orders of magnitude and the record's own 5.2 table (Schwanhäusser; Petr) says RNA share is neither protein
share nor functional share. So "Sections 2, 4 and 5 arrive at the same form" is true of the algebra and not of what
can be computed: the three cases need three different inputs (conductances; one gene across classes times abundance;
absolute expression across genes plus a transduction weight). S23's "+0.60 and -0.60" is a test example with assumed
weights, not a computed share. O-7a (ii) should say which expression quantity (absolute, one scale across genes) it
needs and that the present table does not hold it in that form; as written it would be ruled on a false "already
used".

### B5. The class spread of resting potential is a within-class figure, and the superclass count is stretched (1.3, 2.3, O-11c (ii), section 0)

Section 0: "classes span at least -61 to -94 mV at rest". 1.3: "What physiology gives is the spread between classes at
rest ... striatal spiny neurons' Down state 'varied among neurons from -61 to -94 mV'". Re-read (saved in
`pubmed_connector_metadata_batch1.json`): "In vivo intracellular recordings of spontaneous activity of neostriatal
spiny cells", in which the Down state "varied among neurons". It is the spread among neurons of one class, taken with
intracellular electrodes in vivo, and it is the more polarised of two states, not a resting potential of the kind
-72.6 mV stands for. No between-class figure was read. Tripathy et al. 2015 is then read as saying "six to nine sets of
constants would cover the measured diversity"; the abstract says neuron types "cluster by biophysical properties into
six to nine superclasses" on a normalised multi-property dataset, and also that experimental conditions "can explain a
substantial degree of the literature-reported biophysical variability observed within a neuron type", which cuts
against reading a raw spread as physiology. The conclusion that classes differ (2.3) is safe on other grounds the
record gives (the thalamic window current, KCC2 and E_Cl), but its size ("of the order of the row's own terms") rests on
the misattributed range. To be tried: the per-type resting potentials of the database Tripathy et al. describe, under
one recording convention, which is the uniform-method sourcing 2.3 itself asks for. O-11c (ii) should not promise six
to nine sets on this abstract.

## 2. Non-blocking findings

- **N1. Abi-Dargham et al. 2000: the 9% and 19% are rises in availability, not occupancies.** The abstract (saved page
  `bcdc500e1b21efff`) gives "increase in D(2) receptor availability". Availability is proportional to 1/(1 + l), so the
  rise equals l: l is 0.09 and 0.19, and occupancy is 0.083 and 0.16. The record takes occupancy as 0.09 and 0.19 and l
  as 0.10 and 0.23. F1's "3% to 6%" becomes about 2.5% to 5%; nothing turns on it. Two things to add beside the row:
  depletion was "pharmacologically induced" and acute, so the figures are lower bounds; and 19% is the patients'
  value, which the record says, while section 0's "9% to 19%" drops that.
- **N2. "About doubles per 5 mV" (1.2, section 0) is isoform-dependent.** From the record's own numbers the occupancy
  goes from 0.182 to 0.293 for Nav1.6 (1.6 times); it about doubles for Nav1.1 (0.088 to 0.177, computed here). The
  twofold difference between isoforms at rest rests on one source's midpoints 5 mV apart in heterologous expression,
  combined with a K_I from native rat neurons: two methods in one product. Under the uniform-method rule the isoform
  difference should be marked method-dependent until an inactivation curve and a K_I from one preparation exist. The
  three constants are from one laboratory, which the record says; a second laboratory is owed before O-3c (ii).
- **N3. The glutamate "bound" (2.1, section 0) is an estimate, not a bound.** It multiplies a ratio from one model
  (Attwell and Laughlin's budget, at that budget's firing rate, for neurons and glia together) by an absolute current
  from another (Düsterwald et al.'s generic neuron), then by a protein share (10% of EAAT2 in terminals) used as a flux
  share. The record's own Petr et al. 2015 shows that share understates neuronal uptake in synaptosomes (40% of Vmax),
  and EAAT3, the neuronal carrier, is left out. "Tenths of a millivolt" may well be right; "on the one bound available"
  should read "on one order-of-magnitude estimate". Measured carrier currents were not tried (synaptically evoked
  transporter currents in neurons and astrocytes; GAT1 and DAT current densities).
- **N4. The pump paragraph (2.1 item 2, A8 (iii)) mixes a conservation argument with one model's law.** That pump
  current at steady state is a third of sodium influx whatever the pump's amount is conservation and stands. The
  -1.1 mV at half the pumps comes from the one source's cubic law and predicts a small hyperpolarisation; no
  measurement of resting potential under partial loss of the pump was tried, and the routes by which partial loss is
  known to matter (extracellular potassium after activity, which the row holds at weight 0; the alpha-3 isoform's low
  sodium affinity) are outside the argument. "not for pump perturbations" should be marked inferred from one model.
- **N5. Sensor edges on H are not the sensors the sources name, gene by gene (3.1 table, O-9a (iii)).** Measured on H
  for this check: O2 `MAM02630c` `activates` `GENE:EGLN2` and `GENE:EGLN3` and has no edge to `GENE:EGLN1`, though
  Hirsilä et al. 2003 characterise all three hydroxylases; AMP `MAM01334c` `activates` PRKAA1/2, PRKAB1/2, PRKAG1 and
  PRKAG3 and has no edge to `GENE:PRKAG2`, while AMP binds the gamma subunit; ADP has no edge to the K_ATP reaction.
  The record says most of these rows are BRENDA rows. Before O-9a (iii) lists "the sensors of the table above", each
  gene on each edge has to be one a source names for that step (the analogy rule), and the missing ones (EGLN1,
  PRKAG2) are a gap lifting the rule would not fill. The record states the rule and does not apply it to its own table.
- **N6. "The pool that carries the energy signal is AMP (and ADP), not ATP" (3.1) overreads Gowans et al. 2013.** The
  abstract shows AMP activates "even at concentrations 1-2 orders of magnitude lower than ATP"; AMPK reads AMP and ADP
  against ATP. For K_ATP the record's own source (Nichols 2006) says "cytoplasmic nucleotide levels"; the ATP
  `inhibits` edge alone, at millimolar ATP, would sit near saturation, and the ADP edge is absent on H. Worth a line
  in O-9a.
- **N7. O-9b is proposed on no source.** The purinergic rows are marked "not read here". The option to exempt
  extracellular nucleotides should carry that mark, and the 22 OmniPath `binds` edges need their own check (an edge
  from extracellular ATP to `TRPM4` is among them and is not a purinergic receptor).
- **N8. O-8a (iii) contradicts the rule it cites.** It says sourced shares would be "overriding the computed ones" and,
  in the same sentence, that "the computed share is the uniform one, the sourced one sits beside it". CLAUDE.md's rule
  is that both are recorded and the uniform one is used, where the method's bias is plausibly a common monotone
  transform; where it is not, each population takes its best evidence and the comparison is marked method-dependent.
  The record should say which limb it takes for RNA-derived shares (B4 suggests the bias is not common across genes)
  and word the option accordingly.
- **N9. The "+82% against +2.6%" contrast (4.1 item 2, section 0) is not the model's output.** The 2.6% assumes one of
  19 copies moves by 50% and the other 18 not at all. A compound or a gene loss acts on the carrier in every class,
  scaled by each class's weight, so the model's figure is the mean of the class weights times the response, which was
  not computed (H carries no class weights). The direction of A5 is not in doubt; the size "larger than the analysis's
  example" is a test case and should be marked so in section 0.
- **N10. "Series steps do not multiply" (5.2 item 2, section 0) holds for a flux chain only.** It is derived for mass
  flowing through steps in series. In a signalling cascade each step's output is the next step's catalyst and
  sensitivities do multiply, which is what 6.1's cascade row reports (B1). Section 0 and 5.3 should say "along a chain
  that carries one flux". O-7b's "keep the minimum along a series chain" should carry the same limit.
- **N11. The receptor rows rest on one experiment in one tissue, and it is a within-population loss.** Meller et al.
  1987 inactivated receptors irreversibly in one population; O-7d's "is what receptor number does" is that, and 5.2
  item 5 rightly says a between-class difference in expression is not the same operation. O-7d supports N(b x) only
  against b N(x), which the record says; section 0's "O5: N(b x), not b N(x)" should keep "if a multiplier stays".
- **N12. The endocrine slope is inferred, not measured as an edge slope.** -4.4 to -6.8 is computed here from a
  regression across patients (Spencer et al. 1990, `ce03997563dcb8dc`), the normal TSH range, and an assumed base of
  the logarithm. The same abstract has a within-person check the record does not use (TSH fell "in parallel to the
  slope of the steady state relationship" in 5 subjects), which supports reading the regression as a response curve.
  6.3 item 1 lists it among "Sourced edge slopes"; it belongs under inferred, with the assumption.
- **N13. 6.2 attributes the dopamine figure to feedback under "Measured".** The log-log slope 0.28 is arithmetic on two
  measured numbers; "by feedback" is an attribution, and the pass's own script output says of the same numbers "the
  two measures are not one first-order pool: stated, not resolved" (a saturable carrier measured at evoked against
  basal levels is another reading). Move the attribution to inferred.
- **N14. Curated-edge options need the second source named.** O-11a (iii) would add a conductance edge for DAT on one
  abstract (cultured rat midbrain neurons) and for EAAT4 and EAAT5 on one review; O-9d says "each on its two sources"
  and O-11a does not. The analogy rule is applied correctly there (DAT, EAAT4, EAAT5 only; not SERT or NET).

## 3. What stands, tried and not refuted

- **F1 to F8 reproduce** at every figure the text uses (list in the log, step 1), apart from N1's inputs.
- **A1, occupancy (1.1).** The identity that an in vivo occupancy already includes resting tone is correct for a
  shared site; the reversal of the additive node's sign under a moved agonist is arithmetic on test values and is
  marked so. Fritze et al., Jones et al. and Moghaddam and Bunney are read for what their abstracts say, and
  microdialysis is compared within one transmitter only.
- **Openable shares (1.3).** The Boltzmann values follow from the repository's rows; the Cav3.1 slope is marked
  assumed.
- **B1 at `VM_c` and the three edge classes where single-site fails (2.4).** Sound; the receptor-reserve point for
  9.167's "Km, Ka or Ki" is a real consequence.
- **A6's split (3.1).** The code does drop every outgoing edge of a currency node (`run_main_model.py`,
  `non_propagating_nodes`); the counts 271, 11,017, 1,688, 432, 131 and 22 reproduce on H; tryptophan, arginine and
  carnitine are tagged and tyrosine is not. Tryptophan's two sources support "must pass on".
- **3.2** repeats repository records and marks chloride as unsourced.
- **A5 (4).** Each row of the table is supported by its source as quoted; the caution on the serotonin gene-dose
  reading is the right one; region dependence is sourced (Morón; Yavich; Zhou and Danbolt).
- **Chain enzymes (5.2 item 1).** The hyperbolic form is the standard result for a linear chain and is marked as
  derived here; the tryptophan hydroxylase reading is marked as level for flux.
- **O3 (6.3 items 1 to 4, 6).** With the cascade entry removed, Hill coefficients of 3.0 and 3.4 from the
  repository's checked rows still show a bound below one excludes measured edge slopes; item 3 (gain at 1 where the
  map is sourced) adds no learned parameter and is the reading the owner's rule on specifying prefers.
- **Rules.** The graph and date are stated with every count; no gene is put on an edge by analogy in any option
  (subject to N5); no option adds a learned parameter without saying so (O-11c (iii) and O-20a (ii), (b) (ii) say so);
  the wording rule is kept; licences and bibliography entries are left to Opus with a works table.

## 4. Sources that should have been tried

Between-class opposite responses to one transmitter (B2); per-type resting potentials under one convention (B5); the
per-tier steepness of the kinase cascade (B1); pH under carbonic anhydrase inhibitors at therapeutic exposure and
lysosomal pH under lipophilic amines in neurons (B3); measured carrier currents (N3); resting potential under partial
loss of the sodium pump (N4); a second laboratory for state-dependent sodium-channel block (N2); a second pump-leak
model for the cross-ion matrix (the record names this itself); the settled rise of dopamine under a D2 antagonist in
people (the record names this itself).

## 5. Pages read for this check

`<scratchpad>/fable_queue_1212/CHECK-SETTLE-FIXED_pages/`, each with address, time and SHA-256 beside it:
`66fd265cf0cef8f7` (Europe PMC record of PMID 12196560, DOI 10.1523/jneurosci.22-17-07389.2002, abstract),
`5be5cd300454d27f` (PMID 22076606, DOI 10.1007/s12035-011-8214-0, abstract), `286acb31bca45f31` (a search that
supplied nothing relied on). Licences and `docs/references.bib` entries for the two works are Opus work and are not
done here.
