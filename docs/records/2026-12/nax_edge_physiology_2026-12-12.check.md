# Independent check of the substance of `sources.md` (pass NAX)

12 December 2026. Research, on Fable (the system prompt names Fable 5.2, `claude-fable-5-2`); no model change and no
stopped reply. Progress log: `sources.check.progress.md` beside this file. Pages this check saved:
`check_pages/` beside this file (four full texts, each with a sidecar of address, time and SHA-256, and a
`*_plain.txt`). Nothing else was edited and nothing was committed. The mechanical round (quotations, identifiers) is
the Opus pass's (`sources.mech.progress.md`); this check judges substance only, and re-read each source a
conclusion rests on.

Sources named here were found or confirmed through PubMed (its connector) and are given with their DOIs, as the
connector's standing notice asks. That notice is the only text addressed to an AI assistant this check met; it is
reported here and was not otherwise acted on.

## Verdict in short

The record's main reading survives: where a neuron carries Nax, the measured effect of raised sodium is an inward
current and depolarisation, option (c) gave the opposite sign, and the three flags on the option (b) edge are
accurate as far as they go. But the record cannot be filed as it stands. Six things are blocking: two statements
that are wrong against a source the record itself relies on (Matsumoto et al. 2015), one count of evidence that is
overstated and carried into the draft justification, one omission that changes the sodium-only argument, and two
breaches of the source rules (a route that reads four of the "unreadable" full texts was not tried; "no second human
source was found" was reported without a search, and one query finds one).

## Blocking findings

### B1. A permitted route reads four of the five J Neurosci full texts; "no permitted route" is wrong

Section 7 and question 5 say the five J Neurosci papers "could not be read by any permitted route" and ask the owner
to supply them. The PMC website was not tried. With the reader,
`PYTHONPATH=. python experiments/read_public_page.py https://pmc.ncbi.nlm.nih.gov/articles/<PMCID>/`, the robots file
allows the address and the page is the full text (16:03Z, 12 December):

| Work | PMCID | Result | Saved in `check_pages/` |
|---|---|---|---|
| Berret et al. 2013 ([doi](https://doi.org/10.1523/JNEUROSCI.4801-12.2013)) | PMC6619214 | read | `cb7f3e5f38433cb9.html` |
| Grob et al. 2004 ([doi](https://doi.org/10.1523/JNEUROSCI.3720-03.2004)) | PMC6729411 | read | `c44d69fd5fa68eae.html` |
| Hiyama et al. 2004 ([doi](https://doi.org/10.1523/JNEUROSCI.2795-04.2004)) | PMC6730094 | read | `375107df995ccd99.html` |
| Kinsman et al. 2020 ([doi](https://doi.org/10.1523/JNEUROSCI.2208-19.2020)) | PMC7055145 | read | `6f3cc6dbc1fbb953.html` |
| Watanabe et al. 2000 ([doi](https://doi.org/10.1523/JNEUROSCI.20-20-07743.2000)) | PMC6772860 | a check that the visitor is human (16:03:30Z): a refusal, respected, not retried | none |

`europepmc.org/articles/<PMCID>?pdf=render` is disallowed by robots (respected). This is the rule "a failed source
is not a finished search": the record stopped at two routes. What the four full texts change is in B2, B4 and N3.
Their licences were not verified by this check (Opus work); the pages show "Copyright © 2013 the authors", "© 2020
the authors" and "© 2004 Society for Neuroscience".

### B2. Matsumoto et al. 2015 is misread twice (a source in the filed record that the record relies on)

Re-read in the earlier pass's saved copy
(`../fable_queue_1208/P3_round2_prefix/nax_scn7a_pore_class_2026-12-08_pages/51afbe5f26349de8.txt`;
[doi](https://doi.org/10.1371/journal.pone.0126109)).

**(a) The Noda laboratory reports Nax in mouse neurons, with a knockout control.** "We herein verified that Na x was
expressed in neurons in the lateral amygdala of mice using an antibody that was newly generated against mouse Na x";
"Immunohistochemical brown staining was observed in the cortex (a) and lateral amygdala (b) in WT mice, but not in
Na x -KO mice"; co-localised with beta-tubulin III in primary culture; and the discussion: "The opening of Na x
channels by ET signaling may depolarize the postsynaptic membrane in neurons through the influx of Na +". Noda and
Hiyama 2015 adds, in the sentence after the one the record quotes, "This expression was confirmed by
immunohistochemistry using our antibody (our unpublished data)". So:

- Section 1.1 ("It does not give the cell class at each of those loci") and 1.4 ("Open: ... the cell class at the
  mouse loci outside them") are wrong: at two of them the class is given, and it is neurons.
- The short answer S1 ("In rat it is also in neurons") and the heading "Rat: neurons as well" put neurons on the rat
  side of a species line that the sources do not draw. Nehmé et al. 2012's own Table 4 has Nax with NeuN in
  magnocellular neurons of the supraoptic and paraventricular nuclei and in area postrema neurons of **mouse and
  rat**; the species difference it reports is confined to the lamina terminalis (subfornical organ, organum
  vasculosum, median preoptic nucleus). Section 1.2 says "rat and mouse" once and then drops it.
- "A species difference is the simplest reading" (1.4) should be narrowed to the lamina terminalis. Across the brain
  the pattern the sources give is by region: glia in the sensory circumventricular organs, neurons elsewhere, in
  both rodents.

This strengthens the record's S4 reading (neurons carry the channel in mouse too, by the laboratory that argues for
glia), but the statements above are wrong as written and one of them is a listed open item.

**(b) Matsumoto et al. 2015 addresses Berret et al. 2014 directly, and tested differentiated cells.** Section 3.2
says of the Neuro-2a disagreement "The two used different culture conditions (Laval differentiated the cells);
neither paper addresses the other's result." Both halves are wrong. Matsumoto's Figure 2A tests parental cells in
serum, serum-free, with dbcAMP and with retinoic acid, and the discussion reads: Nax "was not detected in Neuro-2a
cells not only by RT-PCR ( Fig 2A ), but also by immunocytochemistry using our anti-mouse Na x antibody ...
irrespective of their differentiation state"; "However, a very recent study reported that the immunocytochemical
signals of Na x were detected in Neuro-2a cells [ 22 ]" (22 is Berret et al. 2014); "We did not detect any Na x
signals in the MnPO in the rat or mouse brain"; "Collectively, these results indicated that the signals and currents
that they described were not derived from Na x". So the Berret 2014 knockdown result, which the record presents as
"the only knockdown-backed measurement of that kind" and uses in 4.2 to weaken option (c)'s ground, is disputed by
name by a laboratory with knockout-validated antibodies, under the same differentiation. The record's caution (iii)
must say that, and open item 6 and question 6 with it. This check does not say which laboratory is right: Berret's
knockdown abolished the current (19.33 to "0.00 ± 0", n = 9) with the protein signal down by under half, which is
its own oddity; the Noda antibody's negative in cells is not proof of absence either.

### B3. "Three neuronal preparations from three laboratories" is one central preparation with loss of function

The count appears in the S2 short answer, the close of 2.3 ("in three neuronal preparations from three laboratories
the Nax-dependent response is a depolarisation"), the 4.2 table ("Sign measured in neurons (three preparations,
three laboratories)") and the draft justification 4.4 (1). Read in context:

- **Rat median preoptic neurons (Laval).** No loss of function ties the current to Nax; Grob et al. 2004 in full:
  "This permeability is likely identified to the Na X channel, as strongly suggested by the expression". The Noda
  laboratory denies both the expression and the attribution (B2b). The record says "by labelling" at one place and
  then counts it as Nax-dependent.
- **Rat stellate ganglion neurons (Oxford).** Peripheral, and primary cultures (48 hours, siRNA for 2 to 3 days),
  not acutely native cells. "Prevented" is the abstract's word; the figure legend reads "Knockdown of SCN7A
  significantly reduced the depolarization induced by an additional 30 mM NaCl" (about 3 mV of a 4 mV response) and
  the firing effect against one of two controls is "non-significant" (p = 0.06)
  ([doi](https://doi.org/10.3389/fphys.2022.931094)).
- **Rat supraoptic neurons (McGill).** The one central, knockdown-backed case. The knockdown is in Salgado-Mozo et
  al. 2023, held as an abstract, and described by the same laboratory's 2025 review. By the record's own grading
  that is "measured, held at second hand" exactly as Hiyama et al. 2013 is through the Noda reviews; the record
  grades it "Measured" (1.2, 3.3). "Significantly reduced", not abolished.

The sign conclusion stands (it also follows from the physics of any open sodium pore), but the support is: one
central preparation by knockdown at second hand, one peripheral cultured preparation by partial knockdown, one
central preparation unconfirmed and contested. The counts and the draft justification should say so. Section 3.3's
"native cells ... rat stellate neurons" should say cultured.

### B4. The sodium-only argument omits that the wild-type mouse channel carries Rb+ and Cs+

Flag 1's support quotes Matsumoto's sequence "Na+ ≈ Li+ > Rb+ > Cs+" with "potassium not tested", and the draft
justification 4.4 (2) says "every wild-type description is of a sodium current and the only non-selective result is
of an engineered mutant". Matsumoto et al. 2015 says more: "Na x passed certain amounts of Rb + and Cs + ( Fig 4B ),
while the permeability of Na v for Rb + and Cs + was nearly negligible"; "the relatively larger permeability to
Rb + and Cs + in Na x"; "we could not measure precise reversal potentials because the currents were very small".
Rubidium is the usual stand-in for potassium. So a wild-type result does stand against a strictly sodium-only pore,
and 4.4 (2) is wrong as drafted. Two further points belong beside flag 1:

- The Laval selectivity evidence (reversal at the sodium equilibrium potential, lithium over guanidinium) is of a
  current the Noda laboratory says is not Nax (B2b), and "G Na" in the McGill texts is a name, not a selectivity
  measurement. "Three laboratories describe the wild-type current as a sodium current" leans on both.
- The record names a reversal potential of 17.5 mV in the author-site copy and declines to rely on it (sheet No.
  70). That is right, but the record should say that the figure, if it is confirmed by a permitted copy, bears on
  flag 1 (it is far from a sodium equilibrium potential), so that the open sheet is tied to the flag.

The flag's own wording ("a choice and not a measurement") stays accurate; the supporting text and the draft
justification need the correction. The choice of sodium-only over a mixed cation class is then a choice against the
one wild-type permeation result, and the first Modelling rule asks for its reason to be stated.

### B5. "No second human source was found" was reported without a search; one query finds one

Section 1.3 and open item 5. The progress log records no search for a human source on either day. CLAUDE.md: absence
is reported only after a second source is tried, and the report says which were tried. One PubMed query by this check
returned Gorter et al. 2010, Epilepsia 51(9):1791-800, PMID 20738386
([doi](https://doi.org/10.1111/j.1528-1167.2010.02678.x); Amsterdam; **abstract only read here**): SCN7A mRNA and
protein "in normal and epileptic rat and human hippocampus" by PCR, immunocytochemistry and western blot; "In both
epileptic rat and human hippocampus, increased Na(x) expression was observed in neurons and reactive astrocytes
compared to control tissue". It is protein-level, human, from an independent laboratory, and it bears on S1 in both
directions (neurons and astrocytes). Its full text and its antibody's validation need reading before it is used.
Also human and not in the record: the anti-Nax autoantibody cases of adipsic hypernatremia (for example
Nakamura-Utsunomiya et al. 2022, [doi](https://doi.org/10.1111/cen.14737); review
[doi](https://doi.org/10.1507/endocrj.EJ24-0058)), which are indirect (sera tested on mouse subfornical organ) but
are the only human functional evidence on the circumventricular organs. Not tried by either pass: HPA's tissue
immunohistochemistry for SCN7A; a human hypothalamus single-cell atlas (the median eminence is a circumventricular
organ, and tanycytes are where the mouse transcript studies put the gene).

### B6. The human dataset: what is "not known to this pass" is in the repository

Section 1.3: "Whether the atlas sampled a circumventricular organ is not known to this pass, and the Siletti
aggregate's 113 dissections name none". The repository's records say HPA's single-nucleus file is the Siletti atlas
re-annotated (`docs/drafts/hpa_cluster_type_mapping_2026-11-28.md`: "HPA and the atlas are two analyses of one set
of nuclei"; `docs/records/2026-12/hpa_siletti_monotone_2026-12-04.md`: "the same UMI counts"). So the 113
dissections are the sampling of the HPA values, the answer is that no circumventricular organ is named among them,
and the Siletti aggregate can never serve as the second human source. A wrong statement of what is known; small,
but it sits under the inferred line "the human brain is better described by the neuronal pattern" in 4.3 and under
question 1's wording "by the human transcript data".

## Non-blocking findings

- **N1. Contrary datum on the supraoptic nucleus, not in the record.** Grob et al. 2004 (full text): "neuroendocrine
  cells of the SON did not express detectable levels of the atypical Na + channel mRNA" (data not shown); Nehmé et
  al. 2012 notes it ("failed to reveal the presence of Na X mRNA in the rat SON") and answers with RT-PCR on
  punches. The McGill review's sentence "MNCs but not astrocytes in the SON" cites its own 2023 paper and the Laval
  anatomy; whether McGill's staining used an independent antibody is not in what was read. So "two laboratories"
  for supraoptic protein is right only if the McGill antibody is its own, and one of the two laboratories has a
  negative in situ result. Record it beside 1.2.
- **N2. Uniform method across the laboratories compared.** The cell-class disagreement is between antibodies: the
  Noda antibodies are validated on knockout tissue, the Laval antibody by peptide block only, and the Noda
  laboratory reports no median preoptic signal in rat with its own rat antibody. Nehmé's rat-against-mouse
  comparison is one method and can be read as a difference; the Laval-against-Noda comparison is not, and by the
  uniform-method rule it should be marked method-dependent and not read as physiology. The record gives the
  validation facts but not this marking.
- **N3. An independent criticism of the proton route.** Kinsman et al. 2020 (full text) does not test Nax, as the
  record says from the abstract, but it does appraise Nomura et al. 2019: "Oddly, none of the NaCl-sensitive OVLT
  neurons were excited by mannitol, the magnitude of the NaCl stimulus exceeds any physiological range, and the
  injection volumes into OVLT (or SFO) of the mouse were far greater". This belongs beside 2.3 and question 3: the
  glial chemical route is not only unreproduced outside the Noda laboratory, one of its three arms is criticised.
- **N4. Grob et al. 2004 in full adds a native-cell response to lowered sodium.** In slices at 145 mM NaCl,
  iso-osmotic 100 mM "triggered an outward current in 7 of the 10 cells", and the authors conclude "a background
  Na + permeability active at the resting membrane potential". That is native tissue, both directions, with no loss
  of function and a contested identity. Section 3.2's row can carry it from the full text instead of abstracts.
  S3's bold sentence still holds: no source read compares baseline current or resting potential with and without
  the channel in native tissue.
- **N5. Berret et al. 2014: "open at 140 mM" is an inference.** Section 3.3 lists it under "Measured, but not in
  native cells". What is measured is an outward shift at 100 mM that the knockdown removes; the open conductance at
  140 mM is the reading of it (3.2 words it correctly). The knockdown is quantified in the text for the raised-sodium
  current only; the lowered-sodium abolition is in the Figure 4B legend.
- **N6. "Opposite sign to every measured effect" (S4 short answer).** True of cells that carry the channel, as the
  4.2 table says. At the level of the mouse's output neurons the knockout raises activity ("a hyperactive state",
  Watanabe et al. 2000; "GABAergic neurons thus stimulated by the Na x signal inhibit salt neurons", Noda and
  Matsuda 2022), which is the sign option (c) happened to give. The short answer should carry the table's
  qualifier.
- **N7. Substrate-following is the driving-force term, not the gating.** 4.3 says the node's mass-action dependence
  on the extracellular pool is "close to what the rat neurons show". The McGill review's point is that the response
  exceeds what a change of driving force gives (at most about −0.53 pA of −2 pA) and needs a rise in conductance.
  In a response linearised around rest both are linear in the sodium step, so the form is the same and the size is
  not; the suggested flag wording ("as its substrate and not as a gate") is right, and the sentence should not
  claim closeness of mechanism.
- **N8. The human channel under the first Modelling rule.** The edge's sign rests on rat cells; for the human
  channel "no opening condition is known at all" (Noland et al. 2022, the record's own words). The record says this
  in 3.3 and 4.3 but the draft justification 4.4 does not. Since the graph is about people, the justification should
  state that the sign is carried from rat neurons to human ones and that no human recording exists.
- **N9. No gene by analogy: no breach found.** The record puts no gene on an edge. Its question 2 names the ETB
  receptor and endothelin-3 as the source does (BQ788; ET-3), and it does not carry the Schwann-cell endothelin-1
  finding over. If a gate is ever curated, the receptor-to-channel step must come from Hiyama et al. 2013 in full,
  as the record says.
- **N10. Works not checked for independence.** Unezaki et al. 2014 is, from this check's memory, also from the Noda
  laboratory; to confirm from its record when the entry is built. Not relied on by any conclusion.
- **N11. Routes still closed after this check.** Shimizu et al. 2007, Hiyama et al. 2002 and 2013, Watanabe et al.
  2006, Tremblay et al. 2011 and now Watanabe et al. 2000: no PMC copy or a refusal. Question 5 stands for these and
  should drop the four in B1.
- **N12. Things checked and found sound.** The absence claim of 2.2 (in Noda and Matsuda 2022, "depolari" occurs
  only of the GABAergic neurons); the McGill arithmetic and the 700 MΩ figure in context; Berret et al. 2013 (no
  knockdown, raised sodium only, cells held near rest); Hiyama et al. 2004 (rescue at the subfornical organ only);
  Kinsman's baseline sum of 152.2 mM; the flag text at `experiments/build_neuronal_graph_variant.py:227-235` on the
  held branch (`2605bdda`); the build numbers are dated and named as scratch graphs F and H, not v5, as "a
  measurement carries the graph" asks. Refusals and the robots rule were respected by the pass, licences were left
  to Opus and marked as seen-not-verified, and the fetch tool was not used.

## What the corrections do to the record's proposals

- **S4's reading (option (b) closest for a neuron):** stands, with B3's honest count and N8. B2a adds support the
  record missed.
- **The proposed fourth flag on cells (question 1):** stands, reworded by region and not by species: glia in the
  sensory circumventricular organs of the mouse; neurons in rodent hypothalamic nuclei, amygdala and cortex (the
  median preoptic nucleus contested); human by one transcript dataset that sampled no circumventricular organ, with
  Gorter et al. 2010 to be read.
- **The draft justification (question 4):** point (1) needs B3, point (2) is wrong as drafted (B4), and N8 should be
  added. It should not go to the owner as it is.
- **Question 6 (a dated addition naming Berret et al. 2014):** must carry Matsumoto's direct rebuttal (B2b), not
  "the Noda laboratory's contrary report on the same cell line" under different conditions.
- **Question 5:** four papers come off the list (B1), and the sections resting on their abstracts (1.2, 2.3, 3.2)
  should be re-read against the full texts by a Fable pass.
