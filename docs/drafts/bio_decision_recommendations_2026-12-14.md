# Recommendations on five open biology-heavy decisions (14 December 2026)

A claude.ai session on Fable (`claude-fable-5-2`), at the owner's request to "do a pass over a small batch of the most
consequential bio-heavy ones that you choose please". The working log is
`bio_decision_recommendations_2026-12-14.progress.md`.

**What this is.** A recommendation for each of five open rows, with the sources behind it, what it would cost and what
would change it. **Nothing is ruled, built, registered or changed by this draft**, and no decision row is edited. Each
recommendation is the session's reading, not the owner's; where a recommendation rests on one source, or on a source
read only as an abstract, it says so.

**Why these five.** Of the 143 open decisions, 63 wait on the owner and about 29 of those turn on biology. These five
each ask one question that a source or the graph's own counts can settle, each decides what the graph can represent
rather than how it is trained, and none needs a measurement on a graph this session cannot reach. Left for later
passes: 9.127 (transporter reversal), 9.110 (the loss-gain asymmetry, a model question), the crosswalk rows 9.85, 9.96
and 9.125, which are one question across three rows, and the compound-target sweeps 9.117, 9.121 and 9.123.

**Where the numbers come from.** Counts of the built graph are from the slice of
`data/processed/graph_full_neuronal_split_binders`, the v5 build of 14 December 2026, that the build session exported
and the owner attached that day (`docs/records/2026-12/v5_slice_physiology_audit_2026-12-14.md`, section 1, gives the
files and their digests). Counts attributed to a row are that row's own, taken on the graph the row names and reported
here as history (CLAUDE.md, "A measurement carries the graph it was taken on").

---

## 1. Decision 9.54 — the untyped default for pairs whose disease is never recessive

**Open**: "the untyped default for never-recessive pairs, and the neomorph candidates". The allele design the owner
accepted on 16 October 2026 is built; 2,763 untyped pairs keep a seed of -1, and 549 of them come from diseases that
are never recessive. The row's three options are to keep -1, to set those pairs aside, or to admit a predicted
mechanism as a lower-tier third source.

**What the source says.** Badonyi and Marsh 2025, read in full, estimate the mechanisms of 2,837 phenotypes in 1,979
Mendelian disease genes from a structure-based missense loss-of-function score. In genes with one dominant phenotype
the split is loss of function 54.6%, gain of function 23.8% and dominant negative 21.6%; in genes with several
dominant phenotypes it is 48.1%, 32.5% and 19.3% ([Badonyi and Marsh 2025](https://doi.org/10.1038/s41467-025-63234-3)).
The same paper finds widespread heterogeneity inside a gene: both loss-of-function and non-loss-of-function mechanisms
in 50 of 116 multi-phenotype dominant genes and 55 of 112 mixed-inheritance genes, which is the observation the
project's own allele-level perturbation already answers.

**The reading that follows.** The row frames the risk as the gain-of-function share, 23.8 to 32.5 percent, and that
framing is right for this project rather than conservative, because of the third class. A dominant-negative allele
still makes a product that takes part in its normal process - assembling into a complex, binding a partner, being
trafficked with it - but the product does not work and it stops the normal copy from working too, so a heterozygote
loses more output than deleting one copy would cost. The mechanism is not always assembly into a complex: the source's
own worked example is a CLCN7 variant that disrupts the channel's trafficking in a dominant-negative manner. The
direction of the effect on a pathway's output is therefore a fall, which is the sign the untyped default already gives
it, and the project's own reading of Gene2Phenotype, where "dominant negative" is read as a loss of function
([Yates et al. 2024](https://doi.org/10.1186/s13073-024-01398-1), not read in full), is right for a sign-only seed and
wrong only in magnitude. So of a dominant phenotype's roughly 45 to 52 percent of non-loss
mechanisms, about 20 points are correctly signed anyway, and the genuinely mis-signed fraction is the quarter to third
the row names.

**Recommendation: keep the -1 default, write the dominant-negative reading into the row, and flag the 549 pairs for a
sensitivity ablation rather than a different seed.** Three reasons. (1) Loss of function is still the plurality, and a
quarter-to-a-third error rate on a seed's sign is a disclosed limitation of a sparse-label study rather than a reason
to discard labels, which setting the pairs aside would do in the setting the owner called "already data-sparse" (9
December 2026). (2) Admitting a predicted mechanism as a source of a seed's sign would let a model, not a source, set
a sign; the project's rule is that a source names the gene for the step (CLAUDE.md, "No gene is chosen by analogy"),
and a structure-based predictor names none. (3) An ablation answers the question the seed cannot: the 549 pairs are
already identifiable, so the model can be fitted with and without them and the difference reported, which turns a
guess about a sign into a measurement.

**What it costs**: one flag column on the pair table, and one ablation arm in the confirmatory run's plan. No change to
the graph, the seeds or the registered model.

**What would change it**: a count showing that the 549 pairs carry a large share of the labels for some construct,
which would make the error concentrated rather than diffuse; or the owner preferring a disclosed exclusion to a
disclosed error.

**The neomorph candidates** (TTR, TUBB4A, the FMR1 premutation, SNCA) are a separate question of curation volume, not
of rule, and are not recommended on here.

---

## 2. Decision 9.65 — the stoichiometric demand on a `product_of` edge

**Open**: options (a) to (c). Amendment item 32b registered a per-edge demand for "a step consuming two copies of its
source", and the encoder applies the coefficient to every stated reaction edge, `product_of` included, dividing by it.
On a `product_of` edge the source is the reaction, which the step does not consume, and the coefficient is how many
copies of the product one event makes.

**Recommendation: (a), demand 1 on every `product_of` edge, as an erratum to item 32b.** This needs no source. The
registered wording is about a step that consumes copies of its source; a `product_of` edge has none, so (a) is what the
registration already says and the present behaviour is a reading of it that its own words do not support. Under the
project's first rule, the version closest to physiology is used, (a) is also the physiological reading: a reaction that
makes many copies of a product does not thereby make the product harder to reach. Option (c) is unregistered and
inverts the error, letting a trace of a high-yield reaction supply a pool at full class weight. Option (b) keeps a term
with no physical reading, which a reviewer will ask about.

**What it costs**: an `Amends:` trailer and a rebuild of the encoder's demand table. Because the correction changes a
registered rule, it goes in with its amendment item, not as a quiet fix.

**One number to retake first**: the row's "2,463 `product_of` edges carry a coefficient above 1" is of an earlier graph.
The 14 December build has 28,513 `product_of` edges in all, against 28,804 on the v4 audit page, so the distribution
behind that 2,463 has moved and the count belongs in the amendment as measured on the graph the change lands on.

**What would change it**: a registered passage this session has not read that states the `product_of` reading on
purpose.

---

## 3. Decision 9.69 — the rest of the calcium-channel families, and the auxiliary subunit's edges

**Open**: "re-deriving gabapentin's and pregabalin's targets to CACNA2D1 and CACNA2D2 with a sign, the rest of (a), a
drug-table change before `draw_lockbox.py`". Option (a)'s curated CaV1 and CaV3 reactions were merged on 20 October
2026, with the auxiliary subunits as activators of the CaV1 reaction; the auxiliary subunit on the CaV2 reaction and
the compound targets were left out.

**What the sources say.** Hoppa et al. 2012, read in full, put the auxiliary subunit at the centre of presynaptic
calcium entry, which is the CaV2 reaction's own job: overexpressing α2δ-1 raised the synaptic abundance of the
pore-forming α1A subunit about threefold and raised release probability from 0.33 to 0.52, while a short hairpin RNA
against α2δ-1 depleted α1A at nerve terminals and left the somatic concentration unaltered
([Hoppa et al. 2012](https://doi.org/10.1038/nature11033)). The same experiments separate the two auxiliary families:
the β4 subunit raised α1A abundance at the terminal and did not change exocytosis, so abundance and release are not
the same quantity. That α2δ-1 is the subunit the analgesics act through is Field et al. 2006, from a mouse carrying a
single-point mutation in the subunit, which lost the analgesic response
([Field et al. 2006](https://doi.org/10.1073/pnas.0409066103), not read in full: PubMed Central holds no full text).

**Recommendation, in three parts.**

**(i) Give α2δ-1 an activator edge on the CaV2 reaction as well as the CaV1 reaction.** This is the gap the merge left,
and it is the better-sourced of the two: the evidence that the subunit sets channel number and release probability is
presynaptic and is measured on the P/Q-type channel the CaV2 reaction already carries. Without it, a perturbation of
CACNA2D1 reaches the CaV1 reaction the project added and not the presynaptic entry that the rest of the graph's release
machinery hangs on.

**(ii) Do not give the β subunits an activator edge on the CaV2 reaction.** Hoppa's β4 result is a stated negative on
exactly that step: abundance rose, release did not. The β subunits on the CaV1 reaction are a separate matter and this
draft does not propose touching them.

**(iii) Re-derive the two compounds to CACNA2D1 and CACNA2D2 at -1, with "chronic" on the row and a recorded
disagreement.** Here the sources do not agree, and the disagreement is this pass's main finding on 9.69. Hendrich et
al. 2008, which the row already quotes, reports that acute inhibition of calcium currents is "very minor or absent"
and that the compounds inhibit the currents only when applied chronically
([Hendrich et al. 2008](https://doi.org/10.1073/pnas.0708930105), not read in full). Hoppa et al. 2012, read in full,
found no effect of gabapentin on release probability at 30 minutes or beyond 72 hours, and none on channel trafficking
to nerve terminals over seven days, in cultured hippocampal neurons. Bauer et al. 2009 found the chronic treatment
reduced the subunit at presynaptic terminals in a nerve-ligation model while leaving its messenger RNA and protein in
the ganglion unchanged ([Bauer et al. 2009](https://doi.org/10.1523/JNEUROSCI.0356-09.2009), not read in full).
The reading this draft takes is that -1 is the right sign, because the one experiment that asks whether the analgesic
effect runs through the subunit answers yes and the two that measure the current or the terminal under chronic
treatment both find a reduction, while the negative is on a different readout in uninjured cultured neurons; and that
the disagreement is recorded beside the row rather than settled, as the project's curation rule asks. If the owner
would rather not carry a disputed sign into the drug table before the draw, the fallback is sign 0 at both genes with
the same disagreement recorded, which keeps the targets right and asserts nothing about direction.

**What it costs**: (i) and (ii) are a graph change, so they land before `draw_lockbox.py`; (iii) is a drug-table change,
likewise. All three are small: (i) adds edges from one protein to one reaction.

**What would change it**: a native-tissue measurement of presynaptic calcium entry under chronic treatment, which none
of the four sources provides; or a decision that a disputed sign may not enter the drug table at all, which would pick
the fallback in (iii).

---

## 4. Decision 9.98 — the two meanings of sign 0

**Open**: (a) split the relation, (b) a column beside `sign` recording whether the sign is known, or (c) leave it and
correct the two docstrings. The row recommends (b).

**Recommendation: (b), and agreed with the row's reasoning rather than added to it.** A carrier that moves a substrate
without acting on it and an association whose direction nobody has established are different facts, and the project
already holds both in quantity: the curated carriage edges are the first, and the 3,795 regulation edges whose two
CollecTRI releases disagree (9.72) are the second. Splitting the relation reaches the carriage edges and not those
regulation edges, which is the reason the row gives and this pass finds no answer to.

**One addition, on how the column is filled.** Write it in the loader from the source of each edge, not by hand: the
curated carriage rows and a BRENDA note of no inhibition are a known null, an OmniPath row whose sign no resource
states and a regulation whose releases disagree are unknown. That way (b) adds no curation queue, which is the main
cost a reviewer would put against it.

**A correction the row needs, found in this pass.** The row names three stale counts of `binds` edges and gives 31,177
as the current one, citing "`docs/physiology_audit.md`, v5". That page is stamped 17 October 2026 at commit `4642a07`
on `data/processed/graph_full_neuronal_split_binders_drugs_v4`, so 31,177 is the **v4** count. The build of 14 December
2026 has **31,190**, and all of its `binds` edges still carry sign 0. So the repository now holds four numbers for one
quantity: 31,118 in `evaluation/negative_controls.py` and `graph/plasma_binding.py`, 31,177 in the row, 31,190 in the
build. That is itself the argument for the column being generated and reported by the audit rather than described in
prose, and the three code comments are corrected with the rebuild that lands (b), as the row already says.

**What it costs**: one column in the edge table, one line in each loader that writes it, and a line in the audit. No
change to topology, counts or propagation, since every such edge keeps sign 0.

**What would change it**: a decision that the disputed regulation signs of 9.72 will be resolved rather than recorded,
which would leave (a) enough to cover what is left.

---

## 5. Decision 9.128 — the two potassium-channel blockers, and the myelin layer

**Open**: "whether dalfampridine and amifampridine are excluded or admitted with their indications rejected"; the
myelin layer itself is deferred, not refused.

**Recommendation: admit both compounds and reject the indications, by the route
`configs/rejected_sider_indications.csv` already provides.** The two entries of
`configs/excluded_drug_perturbations.csv` are both about a compound not reaching the brain, and neither compound is
that case: their targets are in the graph as proteins, and the gate for exclusion would have to fire on something else.
What is absent is the pathology the indication rests on, which is a property of the indication and not of the
perturbation. An adverse-event label for either compound does not depend on demyelination or on the neuromuscular
junction, and those labels are what the study learns from, so excluding the compounds would discard usable label rows
to express a fact about two indications.

**One measurable check this raises, not a reason to exclude.** Amifampridine penetrates the cerebrospinal fluid less
well than dalfampridine, which is the reported explanation for its lower central nervous system toxicity
([Lemeignan et al. 1984](https://doi.org/10.1016/0006-8993%2884%2990875-8), not read in full, in anaesthetised rats).
So if the exposure gate is to catch either compound it is amifampridine, and that is a Kp,uu question to be measured
on the gate rather than settled here.

**On the myelin layer: keep it deferred and record the limitation rather than build the narrow version now.** The row's
own argument is the right one and this pass found nothing against it: a conduction block is spatial and suprathreshold,
and item 37's registered claim is about the subthreshold steady state, so writing a conduction block as a shift in
resting membrane potential would put a different quantity under the compound's name. The narrow version, a myelination
state scaling the potassium conductance term, is feasible, but it buys a resting-potential effect that is not what
either compound is for, and it has a sourcing problem of its own: the juxtaparanodal sequestration of Kv1.1 and Kv1.2
is real, and the same study places both channels at synaptic terminals, somata, proximal dendrites and unmyelinated
axons as well ([Wang et al. 1994](https://doi.org/10.1523/JNEUROSCI.14-08-04588.1994), not read in full), so a state
that scales the whole potassium conductance would overstate the sequestered share. The honest form before the lockbox
draw is a registered limitation: the graph holds the myelin molecules as nodes and no axonal geometry, so conduction
block is outside what it represents.

**What it costs**: two rows in the rejected-indications table, and one limitation sentence in the registration.

**What would change it**: a decision to model excitability at all, which would reopen far more than this row; or a
source placing the two compounds' symptom labels downstream of the missing biology, which would make the labels
unusable rather than the indications wrong.

---

## What this pass did not check

- Nothing was measured on a graph: this session cannot reach the build's disk, and the slice covers 2,138 of 273,126
  edges. Every count above is either from the slice, from `counts.txt`, or quoted from a row with its own graph named.
- Of the eight papers behind these recommendations, two were read in full (Badonyi and Marsh 2025, Hoppa et al. 2012)
  and six as abstracts, each marked where it is cited.
- The rows themselves were read in full and their internal counts were not reproduced, except the `binds` and
  `product_of` counts above.
- The five rows' relations to other rows (9.68, 9.70, 9.72, 9.112, 9.113) were read but not followed into those rows.

## The questions, in one place

1. **9.54** — keep the -1 untyped default with the dominant-negative reading written down and the 549 never-recessive
   pairs flagged for an ablation; or set them aside; or admit a predicted mechanism as a third source.
2. **9.65** — demand 1 on `product_of` edges, as an erratum to item 32b.
3. **9.69** — α2δ-1 as an activator of the CaV2 reaction; no β subunit edge there; the two compounds at -1 on CACNA2D1
   and CACNA2D2 with the source disagreement recorded, or at sign 0 with the same record.
4. **9.98** — the known-or-unknown column beside `sign`, filled in the loader from each edge's source.
5. **9.128** — admit both compounds and reject their indications; keep the myelin layer deferred and register the
   limitation.

## Sources

Read in full: [Badonyi and Marsh 2025](https://doi.org/10.1038/s41467-025-63234-3),
[Hoppa et al. 2012](https://doi.org/10.1038/nature11033).
Read as abstracts: [Field et al. 2006](https://doi.org/10.1073/pnas.0409066103),
[Bauer et al. 2009](https://doi.org/10.1523/JNEUROSCI.0356-09.2009),
[Hendrich et al. 2008](https://doi.org/10.1073/pnas.0708930105),
[Wang et al. 1994](https://doi.org/10.1523/JNEUROSCI.14-08-04588.1994),
[Lemeignan et al. 1984](https://doi.org/10.1016/0006-8993%2884%2990875-8),
[Yates et al. 2024](https://doi.org/10.1186/s13073-024-01398-1).
Also consulted and not cited for a claim: [Badonyi and Marsh 2024](https://doi.org/10.1371/journal.pone.0307312) and
[Collins et al. 2022](https://doi.org/10.1016/j.cell.2022.06.036), either of which could serve as the predicted-mechanism
source of 9.54 option (c) if the owner takes that route;
[Catterall 2011](https://doi.org/10.1101/cshperspect.a003947) and
[Dolphin 2012](https://doi.org/10.1038/nrn3311), both quoted already in row 9.69, the second carrying an erratum
(`10.1038/nrn3317`) that this pass did not open, nothing here resting on its numbers.

Every DOI above was resolved on 14 December 2026; none of the twelve is marked retracted. Entries for the papers not
already in `docs/references.bib` are owed, on Opus, before any of these recommendations is relied on in a registered
document (CLAUDE.md, "Models").
