# Sourced bounds for the per-pore conductances at `VM_c`: the Fable pass of 28 December 2026 and its check

Class: record. Recorded 28 December 2026. Append only.

What this is: a Fable pass's search for sourced bounds on the fifteen conductance targets of `VM_c`, run after the
owner ruled on 28 December 2026 that the per-pore conductances are "learned within the bounds" (decision 9.191),
and the Opus check of its quotations that the owner asked for before filing ("Recheck the bounds pass's quotations
word for word, then file it"). The pass's report, progress log and 45 provenance-stamped pages are in this
session's scratchpad, which does not survive the container; what is load-bearing is copied here. No row is closed
and no registered value changes.

## 1. What the pass found

Of the fifteen targets, the four ions carrying a conductance term and the eleven mixed-pore classes:

- **0 of 15** have a source stating a resting conductance per membrane area with a range, which is the quantity and
  the unit the build holds.
- **1 of 15** has a source-stated resting conductance with a spread in whole-cell units: Cl-, from a tonic GABA-A
  conductance in mouse CA1 interneurons.
- **5 of 15** have measured values with a spread from which a resting conductance per area could only be derived,
  the source not having done that arithmetic and nor did the pass: Na+, Ca2+, Nav, NALCN, TRPM4.
- **9 of 15** have nothing in what was read: K+, nicotinic (neuronal), nicotinic (muscle), AMPA, kainate, NMDA,
  5-HT3, P2X, HCN.

What follows from that for 9.170's test (1), which admits a parameter only where a source bounds it, is **not
decided here**: it is the owner's.

## 2. The check of the quotations, on Opus

Every quotation of 20 characters or more in the pass's report was compared, after normalising whitespace and the
minus, micro and plus-or-minus signs, against the 62 saved documents and then against the repository's own records.

**34 of 34 substantive quotations are verbatim somewhere, and none is fabricated.** 27 are verbatim in a page the
pass fetched and saved today. **7 are verbatim in the project's own records rather than in anything read today**:
the three Düsterwald Table 1 rows in `docs/membrane_potential_constants.md`, the Wu 2018 T-type amplitude and the
Lu 2007 NALCN current and its temperature sentence in `docs/references.bib`, and the Dreyfus `ITwindow` sentence in
row 9.113 of `docs/open_decisions.md`. The pass said as much for some of them. Two further strings its report
carries in quotation marks are its own prose about a failed fetch, not quotations from a source.

So nothing is invented, and seven figures are second-hand within the project: they rest on earlier readings, not on
a source read on 28 December.

## 3. The two load-bearing claims

**The leak values.** That Düsterwald et al. 2018's Table 1 attributes g_K (70) and g_Na (20) to Kager et al. 2000
and gives no citation for g_Cl (20) is already the repository's own record, in
`docs/membrane_potential_constants.md`, and the check confirms the pass quoted it word for word. The new claim,
that **Kager et al. 2000 is itself a simulation**, was checked by a second Fable pass and **holds, with one
qualification that matters.** Its identity was confirmed from Düsterwald's own reference list, entry `bib34`, the
only Kager entry there, and in Düsterwald's body "Kager" appears only in the Table 1 rows for gNa and gK. The
paper is Kager, Wadman and Somjen 2000, *J Neurophysiol* 84:495-512, PMID 10899222, and its abstract reads "We
have now used the NEURON simulating environment of Hines, Moore, and Carnevale to model seizure discharges and
SD" and "Parameters were chosen to resemble experimental data"; its MeSH terms include "Models, Neurological".
So the two values Düsterwald attributes to Kager are a model's parameters and not measurements made in that paper.
**The qualification, which the pass raised against the framing it was given:** "the build's leak conductances rest
on no measurement" is more than the evidence carries, because "chosen to resemble experimental data" allows a
measurement at one more remove. **And this is not settled:** whether Kager cites a source for the leak
conductances, and whether 70 and 20 µS/cm2 appear in Kager at all, since the abstract gives no conductance value
and the full text could not be read. The journal's robots file disallows the article for automated readers, which
was respected; there is no PMC copy, Europe PMC and OpenAlex both report it closed, and no author copy was found.
For the owner to open: `https://journals.physiology.org/doi/full/10.1152/jn.2000.84.1.495`. With the PDF the check
left is the Methods and parameter table: the leak conductances, their units and any citation beside them.

**The calcium figure.** Row 9.113, closed, reads that Wu et al. 2018 "gives 6.3e-3 µS/cm2". The pass says that
figure is an earlier session's derivation rather than a value the paper prints. The row's own parenthesis, "measured
window, capacitance stated", describes the ingredients of exactly such a derivation, and the same row elsewhere
labels a different figure "the pass's inference", so the row distinguishes the two where it means to. The same pass read Wu et al. 2018 in full, as the Europe PMC JATS of
PMC6199353 including tables and captions, and the answer is plain: **the paper states no conductance per area and
no conductance value of any kind.** "µS", "S/cm", "/cm", "pS" and "nS" each occur zero times; "conductance"
occurs once, about something else ("Other ionic conductance involved in tonic firing might include voltage-gated
Na + and K + currents"); and the one "pA/pF" is another paper's value. So **6.3e-3 µS/cm2 is not a number Wu et
al. 2018 prints, and row 9.113 recorded a derivation as a reading.** The row is closed and is not amended here.

Three further things the pass established about that derivation, which bear on how much it can be relied on.
**"Measured window" overstates what the paper gives**: there is no window-current amplitude in it, only the
observation that "the window current [...] was small in SG neurons, indicating that these channels are relatively
inactive at rest", so a window figure has to be computed from the two Boltzmann fits and the peak amplitude.
**The amplitude and the capacitance come from different cells**: the mean 84.8 ± 5.3 pA is over 178 cells in 60
rats in transverse slices, while Table 1's 55.92 ± 6.98 pF is from the 17 cells recorded in parasagittal slices
with a potassium-based pipette solution for the morphology experiments. **The area and the driving force are not
the paper's**: picofarads become square centimetres only under an assumed specific capacitance, and a current
becomes a conductance only under an assumed driving force, and the paper states neither. The pass did not
reproduce the earlier arithmetic, so whether 6.3e-3 follows from those inputs is not established either way.

## 4. How far this reaches, which is less far than it was put to this session

It was put to this session that, if the leak values are unsourced, this "reaches past 9.191 to the registered
constants that item 37d and the whole `VM_c` row rest on". That is not right, and the correction matters for how
much weight the finding carries. **The leak conductances are not registered values.** They are not in
`configs/registered_rules.json` under any of the names searched; they are constants in
`mechanistic_pathway_learning/graph/membrane_potential.py` with their sourcing recorded in
`docs/membrane_potential_constants.md`, and amendment item 37d registers a conductance edge, not a conductance
value. So no registered rule turns on this. What does turn on it is what the constants page states about where
those three numbers come from.

## 5. The gaps, as the pass named them

- **Seven papers would not open** by any of three routes (the PubMed full-text tool, Europe PMC `fullTextXML`, NCBI
  BioC): Kole 2006, Rinke 2010, Stuart and Spruston 1998, Brickley 2007, Millar 2000, Povysheva and Johnson 2012,
  Harnett 2015. None was a refusal, and a 429 from BioC for two of them was not retried a third time. The pass
  names these as the likeliest holders of a bound for HCN, K+, NMDA and chloride through ClC-2, so four targets
  could move if they are read. Four more were abstract-only.
- **Four searches were narrow**: 5-HT3, P2X, both nicotinic classes and kainate returned zero hits on
  over-constrained queries, so absence there is weak evidence.
- **The licences are not verified.** Two licence lines the pass met are recorded for an Opus check: CC0 for
  Philippart and Khaliq 2018, CC BY-NC-SA 4.0 for French 1990.
- **No quotation had been rechecked when the pass reported**; section 2 is that recheck.

A target with nothing read is recorded here as not read, not as having no bound.

## 6. Two further things the pass recorded

The two Nav sources disagree on the activation midpoint by about 12 mV, and the two NALCN sources differ in
preparation and temperature; the pass marks both as method-dependent rather than pooling them, as the standing rule
on one method across a comparison asks. And nothing read divides a measured resting conductance among Na+, K+ and
Cl-: the one total offered, Eyal et al. 2016's "R m = 38,907 Ωcm 2", is a model-fitted value for a single human
layer 2/3 neuron.
