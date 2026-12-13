# Nax (SCN7A) and the membrane potential node: where the channel sits, how it acts, and what the option (b) edge rests on

Pass NAX, 12 December 2026, resuming the sources pass of workflow `nax-edge-challenge-1208` begun on 8 December 2026.
Research on Fable (the model the system prompt states: Fable 5.2, `claude-fable-5-2`), both days. Progress log:
`sources.progress.md` beside this file. Saved pages: `sources_pages/` (8 December),
`../fable_queue_1212/NAX_pages/` (12 December), `check_pages/` (the substance check's four full texts, 12 December)
and `fix_pages/` (the correction's pages, 12 December). Nothing in any worktree was edited and nothing was committed.
This record proposes; it rules nothing.

**Corrected 12 December 2026 after its two checks** (`sources.check.md`, substance, on Fable; `sources.mech.md`,
mechanical, on Opus). Ten blocking findings were applied in place by a correction pass on Fable 5.2; what changed
and why is logged in `sources.fix.progress.md`, and the record as it stood before is `sources.md.before_fix_1212`.
The corrections that change a reading: the Noda laboratory itself reports Nax in mouse neurons (1.1, 1.2); the
neuronal pattern is by region and not by species (1.4); the Noda laboratory disputes the Laval Neuro-2a and median
preoptic results by name (3.2); the count of neuronal preparations with a Nax-dependent depolarisation is one central
preparation with loss of function, not three (2.3, 4.2, 4.4); the wild-type mouse channel passes rubidium and caesium
(4.3, flag 1); four of the five J Neurosci papers were readable after all and are now read in full (section 7), and
so, by the same route, is Salgado-Mozo et al. 2023, which the record had held as an abstract; a second human source
exists (1.3).

**What changed while the pass was stopped.** The pass was briefed to weigh option (c) of sheet No. 69 (no conductance
edge) against its alternatives. The owner reversed option (c) on 8 December 2026 ("that's insane. can't have a sodium
channel with no membrane potential conductance"; "Option (b) now"), and item 37a of `docs/preregistration.md` now
carries "Amended 8 December 2026, later: Nax takes the sodium-only conductance unit, option (b)". Option (b) is built on
the held branch (worktree `agent-abd4b2171043eaba3`, head `2605bdda`, not on `origin/main` as this checkout last fetched
it). S4 below is therefore answered for option (b) as built.

**How to read the evidence grades.** "Measured" means a source read in full text reports the measurement. "Measured,
held at second hand" means the measurement is in a work this pass could not read in full and is taken from its
abstract or from a later paper of the same laboratory that describes it. "Inferred" is this pass's reasoning from what
was measured. "Open" means no source read settles it.

**A limit of the pass that the correction removed.** Salgado-Mozo et al. 2023 (PMID 37783507) was read by the
earlier pass only as posted on its corresponding author's site; whether that copy may be read is sheet No. 70, the
owner's, and neither this pass nor its correction read it. The pass therefore used the PubMed abstract and the same
laboratory's open review of 2025 (Salgado-Mozo et al. 2025, PMC12678020, read from Europe PMC). On 12 December 2026
the correction read the 2023 paper in full from PubMed Central's own site (PMC10711705, through the reader, robots
allowing it; `fix_pages/6831f84c32cf2a87.html`; section 7). So its knockdown numbers, its reversal potential (17.5
mV) and its slope (1.86 pA/mM) are now cited from that copy, and sheet No. 70 no longer holds anything this record
needs. The 147 mM baseline the earlier pass took from the author-site copy was not looked for and is not used.

## Short answers

- **S1.** "Mainly in glia" holds for the sensory circumventricular organs of the mouse and not as a general
  statement. In mouse subfornical organ, organum vasculosum and median eminence the protein is in ependymal cells,
  tanycytes and astrocyte processes (one laboratory with a knockout mouse, a second laboratory's antibody, and three
  single-cell transcript studies for tanycytes and pituicytes). Outside those organs it is in neurons in both
  rodents: magnocellular neurons of the supraoptic and paraventricular nuclei in rat and in mouse (the Laval
  antibody), and neurons of the mouse lateral amygdala and cortex (the Noda laboratory itself, with a knockout
  control). The species difference the sources report is confined to the lamina terminalis, where the Laval antibody
  finds neurons positive in rat and not in mouse, and the Noda laboratory denies the rat median preoptic finding. In
  human, one single-nucleus dataset, which sampled no circumventricular organ, puts the transcript in brainstem and
  subcortical neuron types and near absent from astrocytes and ependymal cells; a second, independent human source
  (hippocampus, abstract only read) reports the protein in neurons and reactive astrocytes of epileptic tissue. The
  neuronal sources do change the picture, and one of them is the laboratory behind the glial line.
- **S2.** Shimizu et al. 2007 is confirmed as cited (PMID 17408578). Its full text could not be read by any permitted
  route. Its abstract and two open reviews from its laboratory give the mechanism as sodium entry through Nax, a
  direct coupling to the Na+/K+-ATPase, glial glycolysis and lactate release onto GABAergic neurons. No source read
  describes a change in the glial cell's own membrane potential as the signal, so the side conversation's claim (4)
  holds for mouse glia, on one laboratory's line. It does not hold for the neurons that carry Nax: there the
  channel's own inward current depolarises the cell. That rests on one central preparation with loss of function
  (rat supraoptic neurons, a knockdown that cuts the current by about three quarters, read in full) and one
  peripheral preparation in culture (rat stellate
  ganglion neurons, a knockdown that reduces the depolarisation); rat median preoptic neurons show the same sign
  with no loss of function, and their tie to Nax is denied by the Noda laboratory.
- **S3.** One laboratory reports a Nax current in native cells at physiological sodium with endothelin-3 (mouse
  subfornical glia, knockout as control, held at second hand). Without endothelin-3 the sources split three ways: a
  threshold near 150 to 160 mM (mouse glia), a response graded from the baseline upward (rat supraoptic neurons,
  knockdown), and a standing leak open at baseline (rat median preoptic neurons, with no loss
  of function; and a neuroblastoma line in which a knockdown abolishes the response to lowered as well as raised
  sodium, a finding the earlier record did not hold). The Noda laboratory disputes both of the last two by name: it
  finds no Nax in that cell line under the same differentiation and none in the median preoptic nucleus.
  **No source read compares a baseline current or resting potential between cells with and without Nax in native
  tissue.**
- **S4.** Of the representations on the list, option (b) as built is the closest to the physiology of a neuron that
  carries Nax: its sign is measured in such neurons (one central preparation by knockdown, one peripheral cultured
  preparation; section 2.3), and option (c) gave an SCN7A gain the opposite sign at `VM_c` to
  every effect measured in a cell that carries the channel. Its sodium-only form is a choice: the rat supraoptic
  current reverses at the sodium equilibrium potential, a test too weak to exclude a moderate caesium or potassium
  permeability, and the one permeation experiment on the mouse channel has it also passing rubidium and caesium
  (4.3, flag 1). Three things on the option (b) edge are not physiology and are
  rightly flagged: its weight (a convention, sized by no source), the absence of a gate, and (not yet among the
  flags) the cells: in the sensory circumventricular organs of the mouse the channel is in glia, whose route to
  neurons is chemical and is not in the graph. Details and what each flag rests on are in section 4.

## 1. S1: where Nax is expressed in the brain, by cell class

Saved copies are named by the first eight characters of their file in `sources_pages/`.

### 1.1 Mouse: glia of the sensory circumventricular organs

- **The Noda laboratory (Okazaki, then Tokyo), protein and reporter.** Its first report, from the lacZ knock-in mouse,
  placed the gene in neurons as well as ependymal cells: "Na_v_2 was expressed in neurons and ependymal cells in
  restricted areas of the CNS, particularly in the circumventricular organs" (Watanabe et al. 2000, abstract, PubMed
  connector). Its later reports moved it to glia: "Na(x) is exclusively localized to perineuronal lamellate processes
  extended from ependymal cells and astrocytes" (Watanabe et al. 2006, abstract, Europe PMC core record `0cc63a78`).
  Its open review states the settled position: "the Na x -immunoreactive cells in these loci were revealed to be
  glial fibrillary acidic protein (GFAP)-positive glial cells (astrocytes and ependymal cells)"; "glial cells, not
  neurons, are the primary site of [Na + ] sensing" (Noda and Hiyama 2015, Pflugers Arch, PMC4325189, `1cf03d17`).
  The same review lists reporter expression outside the circumventricular organs: "medial preoptic area, the anterior
  and dorsomedial part of the hypothalamic area, dorsomedial part of the interpeduncular nucleus, medial part of the
  median raphe (so-called rhabdoid nucleus), mesencephalic nucleus of the fifth cranial nerve, medial habenular
  nucleus, median eminence, and neurohypophysis", and "relatively weak lacZ expression was detected in the cerebral
  cortex in layer IV of the lateral area ... and the basolateral amygdala", adding of the last two: "This expression
  was confirmed by immunohistochemistry using our antibody (our unpublished data)". The review does not give the
  cell class at the other loci; for the amygdala and cortex the laboratory's own paper of the same year does, and it
  is neurons (next bullet).
- **The Noda laboratory reports Nax in mouse neurons outside the circumventricular organs, with a knockout control
  (Matsumoto et al. 2015, PLoS One, PMC4427406, full text, the copy saved by the earlier pass).** "We herein verified
  that Na x was expressed in neurons in the lateral amygdala of mice using an antibody that was newly generated
  against mouse Na x"; Figure 1: "Immunohistochemical brown staining was observed in the cortex (a) and lateral
  amygdala (b) in WT mice, but not in Na x -KO mice"; in primary culture of the lateral amygdala the staining
  "co-localized with the neuronal marker, β-tubulin III". Its discussion expects a neuronal, electrical action: "The
  opening of Na x channels by ET signaling may depolarize the postsynaptic membrane in neurons through the influx of
  Na +" (the authors' expectation, not a recording from a neuron). An earlier version of this record said the cell
  class at the mouse loci outside the circumventricular organs was not given; that was wrong against this paper.
- **A second laboratory, protein (Nehmé, Henry, Mouginot, Drolet 2012, Front Neuroanat 6:26, PMC3400090, `f7c0b3c0`;
  Laval; its own antibody, validated by peptide block and not on a knockout).** In mouse the staining is in
  vimentin-positive cells (ependymal cells and tanycytes) and in neither neurons nor astrocytes: "Na X was only
  colocalized with vimentin positive cells in the mouse circumventricular organs"; "Na X immunostaining was not
  colocalized with NeuN or GFAP immunostaining" (mouse organum vasculosum). So this laboratory agrees with the Noda
  line that the mouse cells are not neurons, and disagrees on astrocytes.
- **Three single-cell transcript studies, each from another laboratory.** Scn7a is a tanycyte subtype marker in mouse
  hypothalamus (Sullivan, Potthoff, Flippo 2022, Cells, PMC9104898, `ef926e88`); "Col25a1, Scn7a, and Srebf1 were
  selected as pituicyte panel of markers" and "Scn7a, Col25a1, and Adm were reported as b2 tanycyte markers" (Chen et
  al. 2020, eNeuro, PMC6984808, `0349f911`); "In tanycytes, leptin infusion significantly reduces expressions of the
  voltage-gated sodium channel Scn7a" (Yoo et al. 2019, Front Neurosci, PMC6433882, `31ea9d1c`). These are transcript
  abundances in the specialised ependymoglia of the median eminence and neurohypophysis. They were not searched for
  what they show of neurons.
- **A third laboratory's review** restates the Noda data and adds none: "The expression of the Na x channel occurs
  specifically at astrocytes and tanycytes in the CVOs such as the OVLT, SFO, ME, and NH (Watanabe et al., 2000,
  2006)" (Miyata 2022, Front Neurosci, PMC9583022, `ea53c216`). It is not counted as a source.

**Grade.** Measured, by two independent laboratories for ependymal cells and tanycytes and by one for astrocyte
processes; and measured by the Noda laboratory, with a knockout control, for neurons of the mouse lateral amygdala
and cortex. The functional recordings behind the Noda line use the knockout as control ("Glial cells isolated from the
SFO of Na x -KO mice did not show any current by ET-3 or [Na + ] o", Noda and Matsuda 2022, PMC9363595, `6b403d59`).

### 1.2 Neurons, in rat and in mouse

- **Supraoptic and paraventricular nuclei: rat and mouse by the Laval antibody; rat supraoptic also by a second
  laboratory's antibody and a knockdown.** Nehmé et al.
  2012: "Na X immunostaining in the SON and the PVN was comparable between the two species, and it was primarily
  observed in the magnocellular neurons"; its Table 4 has Nax with NeuN, and with neither GFAP nor vimentin, in the
  magnocellular cells of both nuclei in rat and in mouse. Salgado-Mozo et al. 2023 (McGill; J Neurosci
  43(49):8306-8316, PMC10711705, full text read 12 December, `fix_pages/6831f84c`) report in rat supraoptic neurons
  "a cell-autonomous increase in Na+ conductance" that was "significantly reduced by shRNA-mediated knockdown of
  Scn7A expression" (abstract). In the full text the staining is by a commercial antibody ("anti-SCN7A polyclonal
  antibody (1:200; catalog #bs-12127R, Bioss Antibodies)"), not the Laval one, and "Na X did not colocalize with
  GFAP"; the signal was "36% lower" in cells carrying the shRNA than in cells carrying the scrambled control. The same laboratory's open review: "In
  contrast to OVLT and SFO, where Na X is prominently expressed in glial cells, previous work has shown that Na X is
  expressed in MNCs but not astrocytes in the SON" (Salgado-Mozo et al. 2025, J Neuroendocrinol, PMC12678020,
  `bd07e762`; its Figure 8 legend: "Note absence of colocalization between Na X and GFAP staining"), and "knockdown of
  Scn7a expression in MNCs significantly lowers the fraction of these cells that express the activity dependent
  immediate early gene c-Fos following acute NaCl injection in vivo". So the rat supraoptic protein is reported by
  two laboratories with two antibodies; neither antibody is validated on a knockout, and the McGill signal falls
  with the knockdown.
- **A contrary datum on the rat supraoptic nucleus, from the Laval laboratory's own earlier paper.** By in situ
  hybridisation, "neuroendocrine cells of the SON did not express detectable levels of the atypical Na + channel
  mRNA" (Grob et al. 2004, full text, data not shown). Nehmé et al. 2012 name the conflict ("in situ hybridization
  carried out with a Na X riboprobe failed to reveal the presence of Na X mRNA in the rat SON") and answer it with a
  positive RT-PCR on micropunched tissue.
- **Area postrema, rat and mouse: neurons by inference.** Nehmé et al. 2012 report staining there in both species,
  but "Na X immunostaining was associated with none of the cell markers in the AP" (its Table 3: NeuN, GFAP and
  vimentin all negative); the authors argue from the absence of the glial markers that this "strongly suggests that
  Na X is expressed by neurons in the AP". An earlier version of this record gave that as a finding in neurons.
- **Lateral amygdala and cortex, mouse.** Neurons, by the Noda laboratory's antibody with a knockout control
  (Matsumoto et al. 2015; section 1.1).
- **Median preoptic nucleus, rat, one laboratory, disputed.** "a substantial population of MnPO neurons expressed the
  Na_X_ channel" by in situ hybridisation with NeuN (Grob et al. 2004, abstract; the full text agrees); Nehmé et al.
  2012 find the rat nucleus's neurons positive and the mouse's negative; Tremblay et al. 2011 (abstract, in the filed
  record's section 4) report "The absence of Na(X) labeling and of a specific current ... in mouse MnPO neurons". The
  Noda laboratory disputes the rat finding: "we could not detect any signals in rat MnPO immunohistochemically (our
  unpublished data)" (Noda and Hiyama 2015), and in a paper, "We did not detect any Na x signals in the MnPO in the
  rat or mouse brain" (Matsumoto et al. 2015, its supplementary Figure 4).
- **Subfornical organ and organum vasculosum, rat.** "Na X was present in both NeuN and vimentin positive cells in the
  subfornical organ and the vascular organ of the lamina terminalis of the rat" (Nehmé et al. 2012).

**Grade.** Measured: neuronal protein in the supraoptic and paraventricular nuclei of rat and mouse (one
laboratory's antibody, validated by peptide block and not on a knockout, with that laboratory's own negative in situ
result in rat; in rat supraoptic nucleus also a second laboratory's commercial antibody) and in mouse lateral
amygdala and cortex (the Noda laboratory, knockout control). Measured, read in full: a knockdown of the
sodium-evoked current in rat supraoptic neurons (McGill; section 2.3). An earlier state of this correction graded
that "held at second hand", as the substance check asked while the paper was held as an abstract; the full text
was then read. The median preoptic finding and the rat lamina terminalis neurons are one laboratory's and the first is
contested. Inferred by its authors: neurons in the area postrema.

### 1.3 Human: transcript in neuron types; one dataset, and a second source of another kind

The Human Protein Atlas single-nucleus file the repository pins (SHA-256 `b24e46d4...0edf`; values re-read by the
engineering trace and its check, T5) gives SCN7A nCPM of 930.4 in Schwann cells, 215.7 in brainstem vglut2+
excitatory neurons, 209.7 in serotonergic, 151.6 in dopaminergic and 66.9 in neurosecretory neurons, against 4.9 in
astrocytes and 3.6 in ependymal cells. This is transcript in nuclei, not protein and not a current.

**What that dataset sampled is known.** The repository's records state that the Atlas's single-nucleus file is the
Siletti et al. 2023 nuclei re-annotated: "HPA and the atlas are two analyses of one set of nuclei"
(`docs/drafts/hpa_cluster_type_mapping_2026-11-28.md`), "HPA's values and the atlas aggregate are the same UMI
counts" (`docs/records/2026-12/hpa_siletti_monotone_2026-12-04.md`). So the 113 dissections of the Siletti
aggregate are the sampling behind the values above, and none of them is a circumventricular organ (trace T5). Two
things follow: the human data cannot say whether human circumventricular glia carry the channel, and the Siletti
aggregate is the same data and can never serve as a second human source. An earlier version of this record said the
sampling was not known to this pass.

**A second human source: searched for on 12 December 2026 by the correction pass** (the earlier version reported
that none was found without having searched). Sources tried, through the PubMed connector and the reader:

- *Gorter et al. 2010* (Epilepsia 51(9):1791-800, PMID 20738386, doi 10.1111/j.1528-1167.2010.02678.x; Amsterdam,
  independent of every laboratory above; **abstract only read**, saved in `fix_pages/`). SCN7A mRNA and protein were
  examined "in normal and epileptic rat and human hippocampus" by PCR, immunocytochemistry and western blot: "In both
  epileptic rat and human hippocampus, increased Na(x) expression was observed in neurons and reactive astrocytes
  compared to control tissue". It is human, at protein level, and it bears on S1 in both directions (neurons and
  astrocytes). The abstract does not say which cells carry the protein in control human tissue, nor how the antibody
  was validated; the full text is needed before the work is used for more than its existence. Its publisher's page
  refused the reader (HTTP 403, 16:30:32Z, respected) and PubMed holds no PMCID. Nehmé et al. 2012 cite the same
  paper for its human transcript result, so a paper this pass had read pointed to it.
- *The Atlas's tissue immunohistochemistry for SCN7A* (`www.proteinatlas.org/ENSG00000136546-SCN7A/tissue` and
  `/brain`, read 12 December, saved in `fix_pages/`). One antibody; the page's own reliability note is "Low
  consistency between antibody staining and RNA expression data. Pending external verification.", and for the human
  brain it offers no curated protein location ("Non curated brain data available in the Tissue Atlas"). It gives no
  cell class in human brain that could be relied on.
- *The anti-Nax autoantibody cases of adipsic hypernatremia* (Nakamura-Utsunomiya et al. 2022, Clin Endocrinol,
  PMID 35419873, doi 10.1111/cen.14737; a case report, PMID 34420198, doi 10.1007/s13730-021-00638-2; a review, PMID
  38972727, doi 10.1507/endocrj.EJ24-0058; abstracts only read). These are the only human functional evidence
  touching the circumventricular organs, and they are indirect: the patients' sera were tested on mouse tissue
  ("Antibody response to the mouse subfornical organ was detected in the sera of 16 patients"). They do not show
  which human cells carry the channel.
- *A human hypothalamus single-cell atlas* (the median eminence is a circumventricular organ, and tanycytes are where
  the mouse transcript studies put the gene). Two PubMed queries found none to open (0 hits and 1 hit, a review); no
  such atlas was read and SCN7A was looked up in none. **Not done, and not reported as absent.**
- A PubMed query for SCN7A in human brain (9 hits, all screened by abstract) returned no other human brain source.

Gautron et al. 2001 (rat, abstract, in the filed record) is the only other broad statement: "only in selected
subpopulations of neuronal and glia-like cells of the central nervous system".

### 1.4 What follows for "mainly in glia"

- It **holds** for the sensory circumventricular organs and median eminence of the mouse (measured; two laboratories
  and three transcript studies agree the cells are ependymoglial).
- It **does not hold** as a statement about the brain, in either rodent: neurons carry the protein in the supraoptic
  and paraventricular nuclei of rat and mouse and in mouse lateral amygdala and cortex (measured, two laboratories,
  the second with a knockout control), rat supraoptic neurons carry the current (measured, by knockdown), and
  the one human single-nucleus dataset puts the transcript in neurons (measured, one dataset, transcript only).
- **The pattern the sources give is by region, not by species**: glia in the sensory circumventricular organs,
  neurons elsewhere, in both rodents. The species difference Nehmé et al. 2012 report with one antibody is confined
  to the lamina terminalis (subfornical organ, organum vasculosum, median preoptic nucleus: neurons positive in rat,
  not in mouse); no source read explains it, the Noda laboratory's rat antibody does not find the median preoptic
  signal, and the Noda laboratory's own first report had neurons in the mouse.
- **Open:** the cell class in the human circumventricular organs; the cell class at the mouse reporter loci other
  than amygdala and cortex (the Noda review lists them without one); the cell class of the protein in control human
  tissue (Gorter et al. 2010 in full; a human hypothalamus atlas).

## 2. S2: Shimizu et al. 2007 and how Nax activation acts

### 2.1 The citation, and what could be read

Shimizu H, Watanabe E, Hiyama TY, Nagakura A, Fujikawa A, Okado H, Yanagawa Y, Obata K, Noda M. Glial Nax channels
control lactate signaling to neurons for brain [Na+] sensing. Neuron 2007;54(1):59-72. PMID 17408578, doi
10.1016/j.neuron.2007.03.014. Confirmed by the PubMed connector's citation lookup on 8 December 2026 (this pass
re-read title, journal, volume, pages and DOI); the author list is as Europe PMC's record for PMID 17408578 holds it
(saved core record `sources_pages/642565d9f6b23d93.txt`, 8 December). The filed record has no bibliography row for
this work and `docs/references.bib` no entry. PubMed holds no PMCID for it.

**Full text not read.** Routes tried: PubMed's identifier converter (no PMCID); Europe PMC's core record
(`isOpenAccess` N); the publisher's page on `cell.com`, which the reader's robots check refused on 8 December
(19:21:42Z, respected); the DOI, which lands on a publisher stub and not the article. The Consensus full-text tool was
not tried: it is permitted only where the article's own licence is open, and no open licence is shown for this work.
So what follows rests on the abstract and on two open reviews **from the same laboratory**, which restate the paper
and are not independent of it.

### 2.2 What it shows (abstract, and the laboratory's reviews)

- Abstract (PubMed): "direct interaction between Na(x) channels and alpha subunits of Na(+)/K(+)-ATPase, which brings
  about Na-dependent activation of the metabolic state of the glial cells"; "lactate, as well as Na, stimulated the
  activity of GABAergic neurons in the SFO".
- Noda and Hiyama 2015 (PMC4325189): "Na x channels stably interact with a1 and a2 subunits of Na + /K + -ATPase via
  its carboxyl-terminus region"; "[Na + ] o -dependent activation of Na x leads to stimulation of Na + /K + -ATPase
  activity"; "lactate release from the SFO tissue of WT, but not of Na x -KO mice, was upregulated by incubation with
  hypertonic Na + solution"; the neurons' response is "depolarization of GABAergic neurons, due, in part, to the
  inactivation of the ATP-sensitive K channel"; in sum, "Na x channels open, and the [Na + ] i is increased. This
  leads to activation of Na + /K + -ATPase". The review also reports that glucose uptake rose in wild-type and not
  knockout tissue and was abolished by ouabain, and that a monocarboxylate transporter inhibitor blocked the neurons'
  response (this pass's paraphrase of the review).
- Noda and Matsuda 2022 (PMC9363595): "Na x in glial cells is activated by increases in [Na + ], which stimulates
  anaerobic glycolysis in glial cells and ultimately induces the release of lactate, the endproduct of anaerobic
  glycolysis"; "Lactate is taken up and metabolized to generate ATP in GABAergic neurons, which leads to increases of
  the firing activity by depolarization through a K ATP channel-dependent mechanism."

**On the four things the question names.** Sodium influx: yes, it is the first step. Na+/K+-ATPase: yes, by direct
binding and by the rise in cytosolic sodium. Lactate: yes, the signal to the neurons. **The channel's own potential
change: not named.** A search of both reviews' saved texts for "depolari", "hyperpolari" and "membrane potential"
finds them only of the neurons, never of the glial cell. That is an absence in two reviews and an abstract, not a
statement by the paper that the glial potential does not change; the paper's full text could say more.

### 2.3 Later work: what confirms it, what does not

- **Same laboratory, extending it (abstracts, Europe PMC core records `0cc63a78`).** Nomura et al. 2019, Neuron 101:60:
  "OVLT neurons projecting to the paraventricular nucleus (PVN) are activated via acid-sensing ion channel 1a
  (ASIC1a) by H+ ions exported from Nax-positive glial cells". Sakuta et al. 2016 and 2020: epoxyeicosatrienoic acids as the glial signal to TRPV4
  neurons (this pass's paraphrase). Unezaki et al. 2014: in Schwann cells, lactate release lower without Nax
  (paraphrase; this pass did not check whether its laboratory is independent). All keep the scheme: glial sodium
  entry, then a released chemical. The knockout phenotype fits a chemical, inhibitory net effect on the output
  neurons: "c-fos expression was markedly elevated in neurons in the subfornical organ and organum vasculosum laminae
  terminalis compared with wild-type animals, suggesting a hyperactive state in the Na_v_2-null mice" (Watanabe et
  al. 2000, abstract), and salt aversion is restored only by returning the gene to the subfornical organ (Hiyama et
  al. 2004, abstract).
- **Another laboratory, confirming the partner and changing its role (Laval).** Berret et al. 2013 (rat median
  preoptic neurons; abstract quoted, and the full text now read, PMC6619214, `check_pages/cb7f3e5f`): "Na+ current
  evoked with hypernatriuric solution was diminished in the absence of ATP/GTP"; with the pump's alpha-1 isoform
  blocked, "the conductance and the permeability of the Na_X_ channel decreased significantly". The full text has no
  knockdown and no lowered-sodium step; the current is called a Nax current on the strength of the laboratory's
  earlier labelling. Berret et al. 2014 (PMC4255601, full text, `fd64b40b`): "The mechanism underlying Na +
  -sensing involves Na + -flow through the Na X channel, directly regulated by the Na + /K + -ATPase α1-isoform which
  controls Na + -influx by modulating channel permeability." So the Nax and Na+/K+-ATPase pairing is reported by two
  laboratories. In the Laval line it is in neurons and the pump regulates the channel; in the Noda line it is in glia
  and the channel drives the pump.
- **Nothing read from outside the Noda laboratory reproduces the lactate step.** Nehmé et al. 2012 and Guyenet 2017
  cite it as that laboratory's finding ("reported in the mouse SFO (Shimizu et al., 2007)"; "Lactate and
  5,6-epoxyeicosatrienoic acid are among the gliotransmitters that may mediate the excitatory effect").
- **One arm of the glial route is criticised by an independent laboratory.** Kinsman et al. 2020 (full text,
  PMC7055145, `check_pages/6f3cc6db`; Pittsburgh and Penn State) do not test Nax, and say of Nomura et al. 2019: "Oddly, none of the
  NaCl-sensitive OVLT neurons were excited by mannitol, the magnitude of the NaCl stimulus exceeds any physiological
  range, and the injection volumes into OVLT (or SFO) of the mouse were far greater (5- to 10-fold)" than their own.
  So the proton route is unreproduced outside the Noda laboratory and is questioned on its stimulus.
- **Where Nax is in a neuron, the electrical effect is the signal. How well each case is tied to Nax differs, and
  only the first is a central preparation with loss of function.**
  - *Rat supraoptic neurons (McGill): knockdown in acute slices, read in full.* "under constant osmotic conditions,
    an increase in [Na + ] o of +4 mM causes an average inward current of −2 pA at a holding voltage of −50 mV.
    Under current clamp, the same stimulus causes membrane depolarization and excitation" (Salgado-Mozo et al. 2025).
    The knockdown is in the 2023 paper (full text, PMC10711705): two to three weeks after viral injection, the peak
    current for a +15 mM ramp "was significantly smaller in cells infected with shRNA NaX (−4.30 ± 1.92 pA, n = 12
    from 3 rats) compared with cells infected with scRNA (−18.38 ± 2.70 pA, n = 13 from 4 rats)"; the authors give
    it as "a 76.6% reduction in peak Na + -induced current" against a protein signal lower by about a third. Reduced,
    not abolished; one laboratory.
  - *Rat median preoptic neurons (Laval): no loss of function, and the attribution is denied.* "Local application of
    hypotonic and hypertonic artificial CSF hyperpolarized and depolarized the neurons, respectively" (Grob et al.
    2004, abstract). The full text (PMC6729411, `check_pages/c44d69fd`) ties the permeability to Nax by expression
    alone: "This permeability is likely identified to the Na X channel, as strongly suggested by the expression of
    this atypical Na + channel by MnPO neuronal population". The Noda laboratory finds no Nax there and says the
    currents "were not derived from Na x" (Matsumoto et al. 2015; section 3.2).
  - *Rat stellate ganglion neurons (Oxford): peripheral, cultured, a partial effect.* "a significant dose-dependent
    membrane depolarization following a change in [NaCl] o from 140 mM to 150–200 mM", which the abstract calls
    "prevented by siRNA-mediated knockdown of Na x" (Davis, Paterson, Herring 2022, Front Physiol, PMC9247455,
    `97148354`). These are primary cultures, not native cells, and the figure legend is more guarded than the
    abstract: "Knockdown of SCN7A significantly reduced the depolarization induced by an additional 30 mM NaCl" (by
    about 3 mV against either control, this pass's reading of the legend's numbers), while against one of the two
    controls "Knockdown of SCN7A caused a non-significant decrease in the increase in firing rate following 170 mM
    [NaCl] o" (p = 0.06; p = 0.04 against the other).

**So, for the side conversation's claim (4):** it describes the mouse glial line correctly as far as the sources read
go, on one laboratory's work held at second hand. It is not a property of the channel: where a neuron carries Nax
the measured Nax-dependent response is a depolarisation of that cell. The support for that is one central
preparation by knockdown, read in full (rat supraoptic neurons), and one peripheral cultured preparation by a
knockdown that reduces the response (rat stellate neurons); a third preparation (rat median preoptic neurons) shows
the same sign without loss of function and with its identity contested. An earlier version of this record counted
these as "three neuronal preparations from three laboratories"; the sign stands (an open sodium pore depolarises),
the count did not.

## 3. S3: is a Nax current measured in native cells at physiological extracellular sodium?

The filed record (sections 1 to 4 and 7.1) holds Noland et al. 2022, Matsumoto et al. 2015, the abstract of
Salgado-Mozo et al. 2023 and the abstracts of Grob et al. 2004 and Tremblay et al. 2011. What this pass adds:

### 3.1 With endothelin-3: mouse subfornical glia (Hiyama et al. 2013, held at second hand)

Hiyama et al. 2013 (Cell Metab, PMID 23541371) has no PMCID and its publisher's page refused the reader on 8 December
(19:21:49Z), so it is still not read. The laboratory's two open reviews describe its recordings:

- "Our electrophysiological study using a Na x -positive subset of SFO cells from WT mice showed that the influx of
  Na + through Na x was dose-dependently induced by endothelin-3 (ET-3) at concentrations of 0.1-10 nM in a 145 mM
  [Na + ] solution (Fig. 2 A)"; "the [ET-3] that elicited C 1/2 was 0.52 nM"; "BQ788 completely suppressed the
  ET-3-induced current response"; "Glial cells isolated from the SFO of Na x -KO mice did not show any current by ET-3
  or [Na + ] o" (Noda and Matsuda 2022; the next sentence of the review and its figure legend give 140 mM where this
  one gives 145 mM, recorded as printed).
- Sodium dependence: without endothelin-3 the half-maximal concentration "was 161 mM" (Noda and Hiyama 2015; "157 mM"
  in Noda and Matsuda 2022), and with 1 nM "the C 1/2 value shifted to 133 mM"; "ET-3 at 50 pM did not affect Na x
  gating"; plasma and cerebrospinal fluid levels are given as 13 to 32 pM, with the argument that "Even under hydrated
  (normal) conditions, ET-3 level expressed in the SFO could modulate the [Na + ] o dependency" (Noda and Hiyama 2015).
- "An increase, but not a decrease, in [Na + ] o from physiological levels induced a response by Na-sensitive cells"
  (Noda and Matsuda 2022, of the earlier sodium-imaging work, Hiyama et al. 2002, which has no abstract in PubMed and
  was not read).

**Grade.** Measured, held at second hand, one laboratory: a Nax-dependent current in native glia at 140 to 145 mM
sodium when endothelin-3 is at 0.1 nM or more. **Inferred by that laboratory, not measured:** that the endothelin-3
made inside the subfornical organ reaches such a level in the hydrated animal; the circulating level it quotes (13 to
32 pM) is below the 50 pM it found without effect. Guyenet 2017 restates the claim ("Na_x_ is regulated by endothelin
which shifts its operating range from supraphysiological to physiological levels") from the same paper. No second
laboratory's measurement of the endothelin effect was found.

### 3.2 Without endothelin: three patterns, by laboratory and preparation

| Pattern | Preparation | What was measured | Tie to Nax | Held as |
|---|---|---|---|---|
| Closed below a threshold near 150 to 160 mM | mouse subfornical glia; mouse channel in Neuro-2a and C6 (Noda laboratory) | half-maximal at 157 to 161 mM; "An increase, but not a decrease ... induced a response" | knockout glia silent; parental lines silent | reviews (full); Matsumoto et al. 2015 (full, filed record) |
| Graded from the baseline upward | rat supraoptic neurons (McGill) | "+4 mM causes an average inward current of −2 pA"; "the current induced by an isoosmotic increase in [Na + ] o is accompanied by a significant increase of G Na" | shRNA knockdown reduces it (−4.30 against −18.38 pA at +15 mM) | 2025 review (full); 2023 paper (full, `fix_pages/`) |
| A standing leak, open at baseline | rat median preoptic neurons (Laval) | "a sustained background Na+ permeability controlled the membrane potential"; hypotonic solution hyperpolarises, hypertonic depolarises; in slices perfused with 145 mM NaCl by the Methods (150 mM by the paper's Results and its Fig. 3 legend; see the note on Grob et al. 2004 below), lowering sodium to 100 mM iso-osmotically "triggered an outward current in 7 of the 10 cells tested (70%)" | in situ hybridisation and antibody labelling; no knockdown in the neurons ("likely identified to the Na X channel"); **denied by the Noda laboratory**, which finds no Nax in the nucleus | Grob 2004 and Berret 2013 (full, `check_pages/`); Tremblay 2011 (abstract) |
| The same, with a knockdown, in a cell line | differentiated Neuro2a cells (Laval) | from a control solution of 140 mM NaCl, 170 mM gives an inward and 100 mM an outward current | "Transfection with Na X siRNA abolished the response to both hypo- and hypernatremic aCSF"; **disputed by name by the Noda laboratory**, which finds no Nax in these cells under the same differentiation (note below) | Berret et al. 2014 (full) |
| No current at all | human channel in HEK293T, oocytes, Neuro-2a | no sodium-evoked current | wild-type construct | Noland et al. 2022 (full, filed record) |
| Evoked inward current, channel unidentified | rat organum vasculosum neurons (Penn State, Pittsburgh) | +5 and +10 mM NaCl give sustained inward currents at −50 mV under synaptic block; +2.5 mM depolarises | none: "the undiscovered mechanism(s) of NaCl-sensing by OVLT neurons" | Kinsman et al. 2017 (full, PubMed connector) |
| Depolarisation on raised NaCl | rat stellate ganglion neurons (Oxford; peripheral; primary culture) | 140 to 150–200 mM depolarises | siRNA knockdown reduces it (figure legend: "significantly reduced"; the abstract says prevented) | Davis et al. 2022 (full) |

Notes on the rows.

- **Berret et al. 2014 is new to the record and bears directly on conduction at rest.** "Transient application of
  hyper- or hyponatremic aCSF evoked respectively inward and outward Na + currents (Figure 3C ) similar to those
  observed in dissociated MnPO neurons", and "current induced by hypernatremic and hyponatremic aCSF was completely
  abolished by Na X siRNA treatment". An outward shift when sodium is lowered from the baseline, removed by knocking
  the channel down, is what a Nax-dependent sodium conductance already open at 140 mM would give. It is the only
  knockdown-backed measurement of that kind in any source read. Three cautions. (i) It is a mouse neuroblastoma line,
  not a native cell. (ii) The authors note the knockdown lowered the transcript by only about half ("~50%") while
  the current was abolished. (iii) **The Noda laboratory reports the opposite of the same cell line, under the same
  differentiation, and disputes this paper by name**: "Neuro-2a, which is endogenously devoid of the expression of
  Na x" and "Their parental N2a and C6 cells, which were Na x -negative, did not show [Na + ] o -sensitive responses"
  (Matsumoto et al. 2015, the copy saved by the earlier pass). Matsumoto et al. tested the parental cells
  differentiated three ways: "The expression of Na x was not detected in Neuro-2a cells even when they were cultured
  in serum-depleted (differentiation-inducing) medium or in medium containing dbcAMP or retinoic acid" (RT-PCR), and
  not by their antibody either, "irrespective of their differentiation state". Their discussion then turns to the
  Laval work: "However, a very recent study reported that the immunocytochemical signals of Na x were detected in
  Neuro-2a cells [ 22 ]" (reference 22 is Berret et al. 2014; 23 is Nehmé et al. 2012; 25 is Tremblay et al. 2011);
  "We did not detect any Na x signals in the MnPO in the rat or mouse brain"; and "Collectively, these results
  indicated that the signals and currents that they described were not derived from Na x". So the one
  knockdown-backed measurement of a conductance open at baseline is disputed, by a laboratory whose antibodies are
  validated on knockout tissue, for the cell line and for the median preoptic neurons the cell line was compared
  with. This pass does not say which laboratory is right: a knockdown that abolishes a current is hard to explain if
  the channel is absent, and an antibody's negative in cells is not proof of absence. An earlier version of this
  record said the two laboratories used different culture conditions and that neither addressed the other; both
  statements were wrong. Recorded as a disagreement, not resolved.
- **Grob et al. 2004 in full adds a native-cell response to lowered sodium.** In slices, the hyponatriuric solution
  "triggered an outward current in 7 of the 10 cells tested (70%)", and the authors conclude there is "a background
  Na + permeability active at the resting membrane potential". Its steps are graded, from a control the paper gives
  as 150 mM: iso-osmotic solutions of "142, 130, and 100 mM NaCl" hyperpolarised the neurons by 3.2, 4.1 and 6 mV
  (n = 5, 4 and 20), which the legend of Fig. 3 calls "a reduction of 8, 20, and 50 m m in the [Na + ] out compared
  with regular aCSF (150 m m )". The Results have the same control ("Decreasing [Na + ] out from 150 to 100 mM";
  "[Na + ] out at 150 mM, the standard concentration found in the extracellular environment of central neurons"),
  and the Discussion states the smallest step as "a physiological reduction of ∼5% in aCSF [Na + ] (150-142 mM
  NaCl)". So the smallest step tested is 8 mM below the control, about 5%, and not a step close to the baseline.
  **The Methods and the legend differ:** the Methods list the perfusing solution as "145 NaCl" with "pH 7.4 with 10
  NaOH", not 150 mM NaCl. The paper does not reconcile the two in so many words; the note under its Table 1 says
  that "final aCSF [Na + ] took into account Na + ions added for pH adjustment (~5 m m )", which would make 145 mM
  NaCl a solution of 150 mM sodium (this pass's reading of the note, not the paper's statement; it leaves the
  Methods' 10 mM of NaOH against the note's 5 unexplained). An earlier version of this note gave the control as
  145 mM and the steps as reaching close to the baseline; both were wrong (corrected 12 December 2026 from the full
  text, `check_pages/c44d69fd5fa68eae_plain.txt`). The result is native tissue and both directions, with no loss of
  function and a contested identity (above).
- **The McGill laboratory argues against a pure leak in its own neurons.** Its 2025 review works the arithmetic: for
  a rise from 140 to 144 mM, "a simple DF-mediated increase in leak current cannot account for the full I Na induced
  by a 4 mM increase in [Na + ] o . Rather, Ohm's law indicates that G Na must somehow be increased by the stimulus."
  So in rat supraoptic neurons the response is a gating of conductance by sodium that begins at or just above the
  baseline, with no threshold seen. Whether some of that conductance is open at the baseline itself was not measured:
  the knockdown experiments report the evoked current only.
- **Kinsman et al. 2017 and 2020** show that rat organum vasculosum neurons respond intrinsically to +2.5 to +10 mM
  NaCl from a control solution of 126 mM NaCl with 25 mM NaHCO3 and 1.2 mM NaH2PO4 (152.2 mM sodium, this pass's
  sum), but do not test Nax; Guyenet's commentary leaves both readings open ("OVLT neurons detect [NaCl_e_] in a
  cell-autonomous manner or via the surrounding glia"). They are not evidence about Nax. The 2020 paper was held as
  an abstract only by the pass; read in full by the correction (`check_pages/6f3cc6db`), it names Nax only in its
  appraisal of Nomura et al. 2019 (section 2.3).

### 3.3 What is measured, inferred and open

- **Measured, read in full:** a Nax-dependent sodium-evoked current in native neurons, by knockdown in acute slices
  (rat supraoptic neurons, McGill), from steps of +3 mM upward.
- **Measured, held at second hand:** a Nax-dependent sodium-evoked current in native glia, by knockout (mouse
  subfornical glia, through the Noda reviews), over a range that begins near 150 mM. With endothelin-3 at 0.1 nM or
  more, a current at 140 to 145 mM (one laboratory, at second hand).
- **Measured, in full text, in cultured peripheral neurons:** a depolarisation on raised sodium that a knockdown
  reduces (rat stellate ganglion neurons in primary culture).
- **Measured, but not in native cells or not tied to Nax by loss of function:** an outward shift when sodium is
  lowered from the baseline, removed by knockdown in Neuro2a cells (the open conductance at 140 mM is the reading of
  that shift, not a separate measurement; and the Noda laboratory says these cells carry no Nax); and in native rat
  median preoptic neurons, an outward current on lowered sodium in 7 of 10 cells, by labelling only and with the
  attribution to Nax denied by the Noda laboratory.
- **Inferred:** that endothelin-3 inside the subfornical organ keeps the glial channel partly open in the hydrated
  animal (the laboratory's inference); that the rat neuronal channel is partly open at baseline (this pass's reading
  of a response graded from the baseline with no threshold; the McGill authors do not claim it).
- **Open:** a comparison of holding current or resting potential at 135 to 145 mM between cells with and without Nax
  in native brain tissue. None was found in any source read, in any species. For the human channel no opening
  condition is known at all (Noland et al. 2022).

## 4. S4: which representation is closest to physiology for `VM_c`, and what the option (b) edge rests on

### 4.1 The build as it stands (read-only, held branch at `2605bdda`)

`MAR_NAX_SODIUM` is catalysed by `GENE:SCN7A`, takes the extracellular sodium pool as substrate and the cytosolic pool
as product, and has one edge into `VM_c`: `driving_force`, sign +1, weight 24.56 mV, the unit of a pore permeable to
sodium alone (`conductance_edge_for_a_pore("Na+", None)`; `tests/test_item37a_structure.py`,
`test_nax_takes_the_sodium_only_unit_flagged`). Its evidence carries `NAX_CONDUCTANCE_FLAG`
(`experiments/build_neuronal_graph_variant.py`), with three flags: the sodium-only form is a choice; the weight is
the counted unit of 37a (vii), waiting on `[P 1]`; nothing in the graph gates the edge. No `voltage_gates` edge and no
edge from endothelin or its receptors reaches the node.

Numbers from the engineering trace (`trace.md`) and its independent check (`trace.check.md`, made on Opus; T1 to T5
hold). **They were measured on 8 December 2026 on two scratch graphs, neither of them v5 and neither committed**: F,
the fixture of `tests/test_item37a_structure.py`, and H, a hybrid build on the base graph of 6 December 2026 with the
neuronal step of the held branch. No v5 graph exists yet.

- Under option (c) (at `4c764622`) a gain at SCN7A moved `VM_c` **down** on every path of up to four edges and at the
  fixed point, on F and H, under every gain setting tried. Most of that came from depletion of the extracellular
  sodium pool that other sodium pores draw on, and the rest from the cytosolic pool's edge (−1 × 1.3062 mV).
- Under option (b) (rebuilt by the check at `03cc9190`) the graph differs by the one edge, and a gain at SCN7A moves
  `VM_c` **up** (+1.690e-4, +4.198e-3 and +1.341e-2 at uniform gain 0.1, 0.5 and 0.9, on H).
- One item of the trace is wrong and is corrected by the check: the sixteen sodium pores behind the four-edge paths
  on H include three AMPA and one kainate reaction, not "four AMPA and two kainate". The count and the sum stand.
- `VM_c` is built and named as a neuron's potential, on constants for a rodent central neuron; it is one node with
  weight 1 in every cell-class channel. `MAR_NAX_SODIUM` has no gene rule on H and so also has weight 1 in every
  class; the class-specific weight sits on `GENE:SCN7A`.

### 4.2 The candidates, against sections 1 to 3

| Representation | What it asserts | Against the sources |
|---|---|---|
| Option (c), no edge | an SCN7A gain hyperpolarises (through the pools) | Opposite in sign to every measured effect in a cell that carries Nax: depolarisation in rat supraoptic neurons (knockdown) and cultured rat stellate neurons (knockdown), and in rat median preoptic neurons if their current is Nax (section 2.3). Its ground, "no current at resting sodium shown in any source read", is touched by section 3.2's knockdown-backed response in both directions from a 140 mM baseline in a cell line, but that result is disputed by name by the Noda laboratory, so the ground is questioned and not removed. |
| **Option (b) as built**: sodium-only unit, flagged, no gate | an SCN7A gain depolarises a neuron by a sodium current of conventional size | Sign measured in neurons: one central preparation with loss of function (read in full), one peripheral cultured preparation with a partial knockdown effect, and one central preparation without loss of function and contested (section 2.3). Sodium-only form is a choice: the rat supraoptic current reverses at the sodium equilibrium potential in a test that cannot exclude a moderate caesium or potassium permeability, no permeability ratio exists, and the mouse channel also passes rubidium and caesium (4.3, flag 1). Size not sourced. No gate. |
| A conductance edge with its weight flagged as unsourced | the same | This is option (b) as built: the flag already says the weight is the counted unit waiting on `[P 1]`. |
| A gated edge | the edge acts only when its gate is on | Two gates are reported. Extracellular sodium: the node already takes the extracellular sodium pool as its substrate, so the node's flux already rises and falls with that pool; a threshold cannot be written in a response linearised around rest. Endothelin-3 through the ETB receptor: one laboratory, mouse glia, held at second hand (section 3.1). See 4.3, flag 3. |
| No node at all | Nax is not in the cells `VM_c` represents | Not supported: neurons carry the protein in rat and mouse (sections 1.1 and 1.2), rat supraoptic neurons carry its current (knockdown), and the human transcript is in neuron types (one dataset). |

**This pass's reading, offered to the owner and not a ruling:** option (b) as built is the closest of these to the
physiology of the cell `VM_c` represents. The owner's reversal is supported on the sign by measurement (as graded
in section 2.3), which is more than the convention the amendment gives for it (the node is "treated as item 37's
build as coded treats its other gated pores closed at rest", `docs/preregistration.md`, item 37a, the amendment of 8
December 2026, later).

### 4.3 What each flag on the option (b) edge rests on

**Flag 1, the sodium-only form ("a choice and not a measurement").** The flag is accurate. What stands behind the
choice:

- *Measured, for sodium:* the mouse channel expressed in Neuro-2a cells (the inducible N2a-Mf1 line), with each cation
  in turn replacing external sodium at 160 mM, carries sodium and lithium best:
  "Na+ ≈ Li+ > Rb+ > Cs+" by current size, potassium not tested (Matsumoto et al. 2015, filed record).
- *Measured, against a strictly sodium-only pore, in the same wild-type experiment:* "Na x passed certain amounts of
  Rb + and Cs + ( Fig 4B ), while the permeability of Na v for Rb + and Cs + was nearly negligible"; the authors
  speak of "the relatively larger permeability to Rb + and Cs + in Na x" and tie it to the channel's selectivity
  filter differing from that of the voltage-gated channels. No permeability ratio follows: "we could not measure
  precise reversal potentials because the currents were very small". Rubidium is the usual experimental stand-in for
  potassium (this pass's statement of common practice, not the paper's), so this wild-type result stands against a
  pore that passes sodium alone, without sizing a potassium permeability.
- *Described as a sodium current, but not a selectivity measurement of Nax:* rat median preoptic neurons, "The
  reversal potential of the current matched the equilibrium potential of Na+ ... the channel was highly selective
  for lithium over guanidinium" (Tremblay et al. 2011, abstract, filed record), and block of the pump's alpha-1
  isoform changed conductance and permeability but not "the Na+ reversal potential" (Berret et al. 2013, abstract;
  in the full text the measured reversal is 11.85 mV against a calculated sodium equilibrium potential of 13.6 mV
  for their solutions). These are selectivity data, but for a current the Noda laboratory says is not Nax (section
  3.2), so they support the sodium-only form only if the Laval attribution is right.
- *Measured in native neurons with the knockdown behind it, and of limited power:* rat supraoptic neurons, isolated
  cells, a step of +72 mM sodium: "an E Rev of 17.5 ± 2.5 mV ( n = 9 from 4 rats; Fig. 4 F , G ), a value equivalent
  to E Na under our conditions (19.9 mV; p = 0.3534, one-sample t test)" (Salgado-Mozo et al. 2023, full text).
  Their solutions held caesium and potassium on both sides (internal 60 NaCl, 25 CsCl, 2 KCl; external 132 sodium,
  8.9 CsCl, 2 KCl, this pass's reading of the methods), so the reversal potential is a test of sodium against
  caesium and potassium together. *Inferred, this pass's arithmetic, to be checked before it is relied on:* by the
  Goldman-Hodgkin-Katz voltage equation with RT/F = 25.24 mV (the value their 19.9 mV implies for 132 over 60 mM)
  and one permeability for caesium and potassium relative to sodium, a ratio of 0.3 gives 25.24 × ln(135.27/68.10) =
  17.3 mV, 0.5 gives 25.24 × ln(137.45/73.50) = 15.8 mV, and 1 gives 25.24 × ln(142.9/87.0) = 12.5 mV. So the
  measurement speaks against a non-selective pore (12.5 mV is two standard errors below 17.5) and cannot tell a
  sodium-only pore from one with a caesium and potassium permeability around a third of sodium's. The same
  laboratory's "a significant increase of G Na" (2025 review) names the conductance and adds no selectivity
  measurement.
- *Against, in an engineered channel:* the mutant's non-selectivity (Noland et al. 2022, filed record).
- *Open:* the potassium permeability of a wild-type channel. No source read measures it apart from caesium, and
  none gives a ratio. (The substance check expected the 17.5 mV figure, then unread, to lie far from a sodium
  equilibrium potential; read in its own solutions it lies at it.)
- *What follows:* the flag's words stay accurate: no source measures the pore as sodium-only. The evidence divides:
  the native rat current is sodium-selective as far as a weak test can say, and the expressed mouse channel passes
  rubidium and caesium in amounts its authors could not turn into a ratio. The choice of the sodium-only unit over a
  mixed cation class is made with that division on record; section 4.4 (2) says what the reason for it can and
  cannot be.

**Flag 2, the weight (the counted unit, 24.56 mV).** The unit is the sodium leak term of the whole neuron in the
constants the build uses, given to every single-ion sodium pore alike
(`single_ion_pore_conductance_microsiemens_per_square_centimetre`: "every single-ion pore of one ion carries the same
weight ... That is a limitation of the build and not of the law").

- *Measured:* nothing that sizes a Nax conductance against a neuron's resting conductance. The one figure read by a
  permitted route is the evoked current in rat supraoptic neurons, about −2 pA for +4 mM at −50 mV in a cell of about
  700 MΩ (2025 review): a small current in a high-resistance cell, and a response to a stimulus, not a resting
  conductance.
- *Inferred:* nothing. The weight is a convention, the same for Nax as for the other sodium pores.
- *Open:* the conductance density of Nax in any central neuron or glial cell. This is the general `[P 1]` problem
  (37a (vii): a resting conductance is well sourced for 2 to 4 of 47 populations) and Nax is among the unsourced.
  No source found by this pass would let Nax be sized apart from the convention.

**Flag 3, no gate.** The flag's words are "nothing in the graph gates the edge, its gate (extracellular sodium, and
endothelin-3 in one laboratory's line) taking no gating edge to the node".

- *Extracellular sodium.* Accurate that no gating edge exists. But the node's substrate is the extracellular sodium
  pool, so its flux already follows that pool by the encoder's mass-action reading (trace T1 and T4). That is close
  to what the rat neurons show, a current that grows with added sodium from the baseline upward, and close to the
  Laval leak. It is not the Noda laboratory's threshold near 150 to 160 mM, which a model linearised around rest
  cannot carry: below a threshold the linear response is zero, which was option (c)'s logic, and the build does not
  apply that logic to its other pores closed at rest. **A wording point for the session, not a change this pass
  makes:** the flag could say that extracellular sodium reaches the node as its substrate and not as a gate.
- *Endothelin-3.* The graph holds EDN3 and EDNRB as gene nodes with signalling edges and none to Nax (trace T4). The
  evidence for an edge is one laboratory's recordings in mouse subfornical glia, held at second hand, with the step
  from the receptor to the channel not read by this pass, and with the physiological level of the peptide inferred
  and not measured (section 3.1). It is also evidence about a glial cell. This pass's reading: that is not enough to
  curate a gating edge into a node that feeds a neuron's potential, and it is the owner's to say (question 2).
- *Open:* what opens the human channel; whether the neuronal channel (rat) is modulated by endothelin at all (no
  source read tests it).

**The cells `VM_c` represents: not among the three flags, and this pass proposes it be one.**

- *Measured:* `VM_c` is a neuron's potential. Nax is in neurons of the supraoptic and paraventricular nuclei in rat
  and mouse and of the mouse lateral amygdala and cortex (section 1.2), with a knockdown-sensitive depolarising
  current in rat supraoptic neurons (2.3); the human transcript is in brainstem and subcortical
  neuron types (1.3). For those cells a direct depolarising edge is the right kind of edge.
- *Measured, and not represented:* in the sensory circumventricular organs of the mouse the channel is in ependymoglia
  (1.1), and its effect on neurons there is carried by released chemicals (lactate to GABAergic neurons; protons to
  ASIC1a neurons; epoxyeicosatrienoic acids to TRPV4 neurons; section 2.3), with a net effect on the output neurons
  that the knockout suggests is partly inhibitory (the proton arm is questioned by an independent laboratory, section
  2.3). The graph holds no lactate node on any SCN7A path (trace T1). So
  for that tissue the option (b) edge states a mechanism the sources do not describe, and the mechanism they do
  describe is absent. This is the substance of the side conversation's claim (3), and it stands for mouse glia.
- *Inferred:* that the human brain is better described by the neuronal pattern than by the glial one. It rests on
  one transcript dataset that sampled no circumventricular organ (1.3), so it says nothing about those organs in
  people; elsewhere in the brain it agrees with the rodent pattern by region. Gorter et al. 2010 (human hippocampus,
  protein, abstract only) names both neurons and reactive astrocytes in epileptic tissue and is not yet read in full.
- *Open:* the cell class of Nax in human circumventricular organs; whether the glial, chemical route should be
  represented, and how (question 3). How item 37b's class weights will treat `GENE:SCN7A` once landed was not checked
  by this pass (at the trace's head the pinned atlas file could not yet be read by the class table, T5).

**Conduction at resting extracellular sodium.** The edge does not by itself assert that the channel is open at rest:
it gives the node's activity a depolarising effect on `VM_c`, as the Nav, NMDA and nicotinic edges do. What the
sources say about rest is section 3.3: read as open at 140 mM only from a knockdown-sensitive outward shift in a
cell line (which the Noda laboratory says carries no Nax) and from an outward current on lowered sodium in rat
median preoptic neurons (by labelling, attribution denied by the same laboratory); graded from the baseline in rat
supraoptic neurons with the baseline itself not measured; closed without endothelin-3 in the mouse glial line; unknown for the human channel. **No source read
settles it.** The filed record's sentence "No source read shows Nax conducting at resting extracellular sodium"
(section 7.1, finding 3) should be read with Berret et al. 2014 beside it, and with Matsumoto et al. 2015's
rebuttal of that paper beside both.

### 4.4 The first Modelling rule: was a justification stated, and what one would say

CLAUDE.md's first Modelling rule allows a choice made for a numerical reason over the more physiological version
only with a stated justification recorded with the decision.

- **The option (c) amendment** gave as its ground "no current at resting sodium shown in any source read" and "the
  brief's rule for weak sources". It did not say which version is the more physiological or why the other was not
  used, so it stated no justification in the rule's terms. It is withdrawn, so this is history.
- **The option (b) amendment** gives the owner's words, the build's convention for other gated pores, and three
  flags. The convention is a reason of consistency, not of physiology. It does not need to stand alone for the
  edge and its sign: a physiological reason exists and is in sections 2.3 and 3 of this record, at the strength
  graded there. For the sodium-only form no physiological reason is complete (point 2 below).
- **What a justification would have to say, as a draft for the owner to accept, change or reject** (redrafted 12
  December 2026 after the check; the earlier draft overstated point 1 and was wrong in point 2)**:** (1) An edge
  rather than none, because where Nax is in a neuron its activation depolarises that neuron by an inward current.
  This is measured with loss of function in one central preparation (rat supraoptic neurons, knockdown in acute
  slices, one laboratory) and in one peripheral cultured preparation (rat stellate neurons, a knockdown that reduces the
  response); a third (rat median preoptic neurons) has the same sign without loss of function and is contested. No
  edge gave the opposite sign. (2) Sodium-only rather than a mixed cation class: this is a choice and the evidence
  does not settle it. For it: the mouse channel's current is carried best by sodium and lithium, and
  the knockdown-sensitive current of rat supraoptic neurons reverses at the sodium equilibrium potential, which
  speaks against a non-selective pore but cannot exclude a caesium or potassium permeability around a third of
  sodium's (this pass's arithmetic, 4.3). Against it: the one permeation experiment on the expressed mouse channel
  has it also passing rubidium and caesium, more than voltage-gated sodium channels do, with no reversal potentials
  and so no permeability ratio, and potassium itself untested; the engineered mutant is non-selective. So a mixed class
  could not be given a sourced ratio, and the sodium-only unit is the build's unit for a pore whose other
  permeabilities are unmeasured. That is a reason of coverage and convention, partly numerical, and under the first
  Modelling rule it is to be stated as such and not as a finding that the pore is sodium-only. (3) The counted unit
  rather than a measured size, because no source sizes a Nax conductance; this is the coverage reason of 37a (vii)
  and is not a physiological claim. (4) No endothelin gate and no threshold, because the first rests on one
  laboratory's glial recordings held at second hand and the second cannot be carried by a response linearised around
  rest; this is the place where the build is knowingly less physiological than the mouse glial line, and the reason
  is partly numerical. (5) The glial, chemical route is not represented; that is an omission to be recorded, not a
  choice between versions. (6) The sign is carried from rat neurons to human ones: no recording of the human channel
  in a native cell exists, and for the human channel expressed in cells no opening condition is known (Noland et al.
  2022, section 3.3). The graph is about people, so the justification says this.

## 5. What no source read settles

1. Whether Nax carries a standing current at 135 to 145 mM in a native central cell, tested by removing the channel.
2. The potassium permeability of a wild-type channel.
3. The size of a Nax conductance relative to a cell's resting conductance.
4. Whether endothelin-3 inside the subfornical organ reaches a gating level in the hydrated animal, and whether it
   acts on the neuronal channel at all.
5. The cell class of Nax in the human circumventricular organs, and the cell class of the protein in control human
   brain tissue. A second human source exists and is not yet read in full (Gorter et al. 2010, hippocampus;
   publisher refused the reader); a human hypothalamus single-cell atlas was not looked at (section 1.3).
6. Whether differentiated Neuro2a cells carry Nax, and whether the rat median preoptic current is Nax (Laval: yes
   to both, with a knockdown in the cell line; the Noda laboratory: no to both, tested under the same
   differentiation and stated against the Laval papers by name, Matsumoto et al. 2015).
7. What Shimizu et al. 2007 itself measured of the glial membrane potential, and the full methods of Hiyama et al.
   2002 and 2013: none of the three papers the glial line rests on has been read in full. The routes tried for
   Shimizu et al. 2007 are in section 2.1 and those for Hiyama et al. 2013 in sections 3.1 and 7 (the publisher's
   page refused the reader). For Hiyama et al. 2002 this pass and its correction tried no full-text route of their
   own (their log holds only identifier lookups: no abstract, no PMCID, `isOpenAccess` N); the routes tried are in
   the filed record, `docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md`, section 12 (PubMed's record through
   the connector and Europe PMC's core record, both showing no abstract and no open full text; the publisher's
   subscription page was not requested).

## 6. Works relied on, with identifiers and the copy read

For the session: licence verification and `docs/references.bib` entries are Opus work and were not done by this pass.
No bibliography draft file was written. The same holds for the works the correction of 12 December added (Gorter et
al. 2010, the three autoantibody papers, the Atlas pages) and for the four J Neurosci full texts. Licence sentences this pass happened to read while reading for content are
noted as "licence sentence seen", which is a note of what was read and not a verification. Works already in the filed
record (Noland et al. 2022, PMC8931054; Matsumoto et al. 2015, PMC4427406; Salgado-Mozo et al. 2023, PMID 37783507;
Grob et al. 2004; Tremblay et al. 2011, PMID 21084682; Gautron et al. 2001, PMID 11241741) keep the entries its
section 11 drafts.

**Read in full text.** Europe PMC full-text XML through `experiments/read_public_page.py` unless stated; file names
are in `sources_pages/`, each with a sidecar giving address, time and SHA-256.

| Work | PMID | PMCID | DOI | Copy | Note |
|---|---|---|---|---|---|
| Noda, Hiyama 2015, Pflugers Arch 467:465-474 (review, Noda laboratory) | 25491503 | PMC4325189 | 10.1007/s00424-014-1662-4 | `1cf03d17434316e8.txt` | CC BY sentence seen |
| Noda, Matsuda 2022, Proc Jpn Acad Ser B 98(7):283-324 (review, Noda laboratory) | 35908954 | PMC9363595 | 10.2183/pjab.98.016 | `6b403d59125169a4.txt` | "CC BY-NC" sentence seen |
| Nehmé, Henry, Mouginot, Drolet 2012, Front Neuroanat 6:26 | 22833716 | PMC3400090 | 10.3389/fnana.2012.00026 | `f7c0b3c0d7587ba1.txt` | CC BY sentence seen |
| Berret et al. 2014, Front Cell Neurosci 8:413 | 25538563 | PMC4255601 | 10.3389/fncel.2014.00413 | `fd64b40ba9314d98.txt` | CC BY sentence seen |
| Salgado-Mozo et al. 2025, J Neuroendocrinol (review, McGill) | 40925856 | PMC12678020 | 10.1111/jne.70091 | `bd07e762c9000968.txt` | CC BY-NC-ND sentence seen |
| Miyata 2022, Front Neurosci (review; restates, not counted) | 36278020 | PMC9583022 | 10.3389/fnins.2022.991779 | `ea53c2160ad4f45d.txt` | CC BY sentence seen |
| Sullivan, Potthoff, Flippo 2022, Cells 11:1565 | 35563871 | PMC9104898 | 10.3390/cells11091565 | `ef926e88a61b09e4.txt` | CC BY sentence seen |
| Chen et al. 2020, eNeuro | 31915267 | PMC6984808 | 10.1523/ENEURO.0345-19.2019 | `0349f911c57a3b95.txt` | CC BY sentence seen |
| Yoo et al. 2019, Front Neurosci 13:240 | 30941008 | PMC6433882 | 10.3389/fnins.2019.00240 | `31ea9d1c2caaa60e.txt` | CC BY sentence seen |
| Davis, Paterson, Herring 2022, Front Physiol 13:931094 | 35784866 | PMC9247455 | 10.3389/fphys.2022.931094 | `971483540fd14e1b.txt` | CC BY sentence seen |
| Kinsman et al. 2017, Hypertension 69(1):163-170 | 27895193 | PMC5794027 | 10.1161/HYPERTENSIONAHA.116.08372 | PubMed connector full-text tool (author manuscript), 12 December; excerpts in `../fable_queue_1212/NAX_pages/pubmed_connector_PMC5794027_kinsman2017_excerpts.txt` | licence not seen |
| Guyenet 2017, Hypertension 69(1) (editorial commentary) | 27895191 | PMC5145757 | 10.1161/HYPERTENSIONAHA.116.08470 | PubMed connector full-text tool, 12 December; excerpts in `..._PMC5145757_guyenet2017_excerpts.txt` | **peer review not stated where read**; cited here only beside the papers it comments on, and nothing rests on it alone |
| Grob et al. 2004, J Neurosci 24(16):3974-3984 | 15102913 | PMC6729411 | 10.1523/JNEUROSCI.3720-03.2004 | PMC website through the reader, 12 December 16:03Z (the substance check): `check_pages/c44d69fd5fa68eae.html` | licence not verified; page shows a copyright line only |
| Berret et al. 2013, J Neurosci 33(7):3067-3078 | 23407962 | PMC6619214 | 10.1523/JNEUROSCI.4801-12.2013 | the same route: `check_pages/cb7f3e5f38433cb9.html` | licence not verified |
| Hiyama et al. 2004, J Neurosci | 15496663 | PMC6730094 | 10.1523/JNEUROSCI.2795-04.2004 | the same route: `check_pages/375107df995ccd99.html` | licence not verified |
| Kinsman et al. 2020, J Neurosci 40(10):2069-2079 | 32005766 | PMC7055145 | 10.1523/JNEUROSCI.2208-19.2020 | the same route: `check_pages/6f3cc6dbc1fbb953.html` | licence not verified |
| Salgado-Mozo et al. 2023, J Neurosci 43(49):8306-8316 (in the filed record as an abstract) | 37783507 | PMC10711705 | 10.1523/JNEUROSCI.1203-23.2023 | PMC website through the reader, 12 December 16:37:10Z (the correction): `fix_pages/6831f84c32cf2a87.html`, plain text beside it | licence not verified; page shows "SfN exclusive license" |
| Matsumoto et al. 2015, PLoS One 10(5):e0126109 (in the filed record; re-read here for sections 1.1, 3.2 and 4.3) | 25961826 | PMC4427406 | 10.1371/journal.pone.0126109 | the earlier pass's copy, `../fable_queue_1208/P3_round2_prefix/nax_scn7a_pore_class_2026-12-08_pages/51afbe5f26349de8.txt`; plain text `matsumoto2015_plain_fix.txt` | entry drafted in the filed record's section 11 |

The four J Neurosci rows were read by the substance check and re-read by the correction pass from the check's saved
copies (each with a sidecar of address, time and SHA-256 and a `*_plain.txt`); the pass itself had held them as
abstracts.

The two PubMed connector texts are saved as the passages quoted, with a hash of the excerpt file, because the
connector's return reaches this pass as text in its transcript and not as a file; the full returns are in the
transcript of pass NAX. If the session wants whole copies on disk, the connector call can be repeated.

**Read as abstracts only** (PubMed connector, or Europe PMC core records in `0cc63a78c223c36c.txt` and
`453355d1372678dc.txt`):

| Work | PMID | PMCID | DOI | Why not in full |
|---|---|---|---|---|
| Shimizu et al. 2007, Neuron 54(1):59-72 | 17408578 | none | 10.1016/j.neuron.2007.03.014 | section 2.1 |
| Hiyama et al. 2013, Cell Metab | 23541371 | none | not re-read by this pass | publisher refused (robots) |
| Hiyama et al. 2002, Nat Neurosci | 11992118 | none | in the filed record | no abstract in PubMed; not read at all |
| Watanabe et al. 2000, J Neurosci 20(20):7743-7751 | 11027237 | PMC6772860 | 10.1523/JNEUROSCI.20-20-07743.2000 | section 7: the PMC website answered with a check that the visitor is human (12 December, 16:03:30Z), a refusal |
| Watanabe et al. 2006, Am J Physiol Regul Integr Comp Physiol | 16223844 | none | not re-read | publisher refused (robots) |
| Nomura et al. 2019, Neuron 101:60 | 30503172 | not checked | not re-read | no open full text found |
| Sakuta et al. 2016 | 27252474 | not checked | not re-read | the same |
| Sakuta et al. 2020 (the two records of that year) | 31150667, 32372285 | not checked | not re-read | the same |
| Unezaki et al. 2014 | 24730033 | not checked | not re-read | the same |
| Gorter et al. 2010, Epilepsia 51(9):1791-800 (added by the correction, section 1.3) | 20738386 | none | 10.1111/j.1528-1167.2010.02678.x | publisher refused the reader (HTTP 403, 12 December); abstract as the PubMed connector returned it, `fix_pages/pubmed_connector_gorter2010_abstract.txt` |
| Nakamura-Utsunomiya et al. 2022, Clin Endocrinol (Oxf) 97(1):72-80 (added by the correction) | 35419873 | none | 10.1111/cen.14737 | not sought in full; abstract as the PubMed connector returned it, `fix_pages/pubmed_connector_nakamura_utsunomiya2022_abstract.txt`, one sentence quoted; its last author is of the Noda line (Hiyama), so it is not independent of it |
| Shirai et al. 2022, CEN Case Rep 11(1):110-115 (added by the correction) | 34420198 | PMC8811089 | 10.1007/s13730-021-00638-2 | not sought in full; named, not quoted |
| Nakamura-Utsunomiya 2024, Endocr J 71(11):1023-1029 (review; added by the correction) | 38972727 | PMC11778392 | 10.1507/endocrj.EJ24-0058 | not sought in full; named, not quoted |

**Web pages read by the correction** (not papers): the Human Protein Atlas pages for SCN7A,
`https://www.proteinatlas.org/ENSG00000136546-SCN7A/tissue` (`fix_pages/7c30eb67148e9c3b.html`) and
`https://www.proteinatlas.org/ENSG00000136546-SCN7A/brain` (`fix_pages/ceddef3e56c23776.html`), read 12 December
2026 through the reader, each with its sidecar. Licence not verified by this pass.

The PMIDs of the Nomura, Sakuta and Unezaki rows are taken from the saved Europe PMC core records by title (the
mechanical check confirmed that each exists); which of the two 2020 records is which was not re-read. The four rows
the correction added take their fields from the PubMed connector's records and are not yet confirmed against a
second index.

## 7. Routes, refusals and transient answers

- **The seven full texts owed from 8 December.** Europe PMC's full-text XML service
  (`www.ebi.ac.uk/europepmc/webservices/rest/<PMCID>/fullTextXML`), through `experiments/read_public_page.py`, three
  requests each on 12 December with waits of 10 and 30 seconds between them, far under one a second: HTTP 500 or a
  timeout every time (PMC6619214, PMC6772860, PMC6729411, PMC6730094, PMC5794027, PMC7055145, PMC5145757;
  15:27:08Z to 15:40:20Z; times in the progress log). With 8 December that is four or five such answers per address
  across four days. They are transient answers by the rule and not refusals; Europe PMC's core records give
  `isOpenAccess` N for these works, so the service very likely does not serve their XML at all. **Second route, the
  PubMed connector's full-text tool:** full text returned for PMC5794027 and PMC5145757; "PMC sent no full text" for
  PMC6619214, PMC6730094, PMC6772860, PMC6729411 and PMC7055145 ("Some publishers do not let PMC give out their full
  text as XML"), all five from J Neurosci. **Third routes for those five:** the journal's site answered HTTP 403 to
  the reader on 8 December (respected; no cache or mirror used). **Fourth route, which the pass did not try and the
  substance check did: the PMC website itself**, `https://pmc.ncbi.nlm.nih.gov/articles/<PMCID>/`, through
  `experiments/read_public_page.py` (the robots file allows the address). On 12 December at 16:03Z it returned the
  full text of four: Berret et al. 2013 (PMC6619214), Grob et al. 2004 (PMC6729411), Hiyama et al. 2004 (PMC6730094)
  and Kinsman et al. 2020 (PMC7055145), saved in `check_pages/` with sidecars. For Watanabe et al. 2000 (PMC6772860)
  it answered with a check that the visitor is human (16:03:30Z): a refusal, respected and not retried, so that
  paper is still held as its abstract. `europepmc.org/articles/<PMCID>?pdf=render` is disallowed by robots
  (respected). The pass's earlier statement that the five "could not be read by any permitted route" was wrong for
  four of them: it had stopped at the routes above, against the rule that a failed source is not a finished search.
  Sections 1.2, 2.3 and 3.2 were re-read against the four full texts on 12 December and now cite them. The licences
  of the four are not verified (Opus work). The Consensus full-text tool was not tried for any of these, because it
  is permitted only where the article's own licence is open and verified.
- **Routes of the correction pass, 12 December.** PubMed connector: four searches for a human source (queries and
  counts in `sources.fix.progress.md`, step 3 and 4) and metadata for the hits screened. The reader: the publisher's
  page of Gorter et al. 2010 on `onlinelibrary.wiley.com`, HTTP 403 at 16:30:32Z (a refusal, respected); the two
  Human Protein Atlas pages for SCN7A, read (16:30:37Z and 16:30:44Z); the PMC website for Salgado-Mozo et al. 2023,
  read (16:37:10Z).
- **Refusals on 8 December, respected:** `cell.com` (Neuron, Cell Metab; robots), `journals.physiology.org` (robots),
  `jneurosci.org` (HTTP 403). **On 12 December, respected:** `pmc.ncbi.nlm.nih.gov` for PMC6772860 (a check that the
  visitor is human), `onlinelibrary.wiley.com` (HTTP 403).
- **Not read on purpose:** the author-site copy of Salgado-Mozo et al. 2023 (sheet No. 70). The paper itself was read
  on 12 December from PubMed Central's site (PMC10711705, 16:37:10Z, robots allowing the address), a route the
  mechanical check's note N6 pointed to; the pass had named no PMC route for it.
- **No permission request went unanswered**: the fetch tool was not used on either day, nor by the correction.
- **Text addressed to an AI assistant:** the PubMed connector's standing notice asking for attribution and DOI links
  with every use, met on both days. It is reported here and complied with in the ordinary way (every work above is
  given with its DOI where the connector returned one); nothing else of the kind was met.
- **Where pages were saved.** The brief named two folders for new pages. The 12 December files are in
  `../fable_queue_1212/NAX_pages/`; the 8 December files stay in `sources_pages/`. The substance check's four full
  texts are in `check_pages/` and the correction's pages in `fix_pages/`. All are scratch and outside git.

## 8. Questions for the owner

1. **A fourth flag, on cells.** May the option (b) edge's flag also say that `VM_c` is a neuron's potential; that
   Nax is in neurons of rodent hypothalamic nuclei, amygdala and cortex (the median preoptic nucleus contested);
   that the one human transcript dataset puts it in neuron types but sampled no circumventricular organ; and that in
   the sensory circumventricular organs of the mouse it is glial and acts on neurons through released chemicals the
   graph does not hold? (Sections 1.4 and 4.3. This pass proposes yes. The wording is by region, not by species.)
2. **An endothelin-3 gate.** Should a gating edge from the ETB receptor to the Nax node be considered? This pass
   proposes no for now: the evidence is one laboratory's recordings in mouse glia, held at second hand, with the
   resting level of the peptide inferred (sections 3.1 and 4.3). Hiyama et al. 2013 in full would be needed first.
3. **The glial route.** Is the chemical route from glial Nax to neurons (lactate, protons, epoxyeicosatrienoic acids)
   to be recorded as a known omission, or looked at for representation? It rests on one laboratory, with no
   independent reproduction found (section 2.3).
4. **The justification under the first Modelling rule.** Is the draft in section 4.4 (redrafted 12 December) what
   the owner wants recorded with the option (b) amendment? Three of its points say something the owner may not
   expect: (2), that sodium-only is chosen against the one wild-type permeation result (the mouse channel also passes
   rubidium and caesium) for want of any ratio a mixed class could be given; (4), that the missing gate and threshold
   are where the build is knowingly less physiological than the mouse glial line; and (6), that the sign is carried
   from rat neurons to human ones. Should a mixed cation class for Nax be looked at instead of the sodium-only
   unit?
5. **Papers only the owner can supply.** Shimizu et al. 2007 (Neuron), Hiyama et al. 2013 (Cell Metab), Hiyama et al.
   2002 (Nat Neurosci), Watanabe et al. 2006, Watanabe et al. 2000 (J Neurosci) and Gorter et al. 2010 (Epilepsia)
   could not be read in full by any route tried. The routes are in section 2.1 for Shimizu et al. 2007, in section 7
   for Hiyama et al. 2013, Watanabe et al. 2006, Watanabe et al. 2000 and Gorter et al. 2010, and, for Hiyama et al.
   2002, in the filed record (`docs/records/2026-12/nax_scn7a_pore_class_2026-12-08.md`, section 12: PubMed's record
   and Europe PMC's core record, no abstract and no open full text; this pass tried no route of its own beyond
   identifier lookups). **Tremblay et al. 2011 is a different case: no full-text route was tried for it**, by this
   pass, its correction or any pass of the filed record (whose section 12 says so; the paper has no PMCID and
   `isOpenAccess` N in its Europe PMC core record), so it is held as its abstract and is not shown to need the
   owner; a route is still owed. The first three papers carry the glial line; Gorter et al. 2010 is the second
   human source. The other four J Neurosci papers the earlier version listed here were
   readable on the PMC website and have been read. Sheet No. 70 (the author-site copy of Salgado-Mozo et al. 2023) is still
   open as a question about that copy, but nothing here waits on it now: the paper was read from PubMed Central.
6. **The filed record's finding 3.** Berret et al. 2014 reports a knockdown-sensitive response to lowered sodium from
   a 140 mM baseline in a cell line (section 3.2). Should the filed record and the amendment's sentence that the
   Laval line's abstracts "mention no knockdown" take a dated addition naming it? If so the addition must carry,
   beside it, that Matsumoto et al. 2015 tested the same cell line under the same differentiation, found no Nax,
   cite the Laval papers by name and conclude that "the signals and currents that they described were not derived
   from Na x", for the cell line and for the rat median preoptic neurons alike.
7. **The node's display name** (sheet No. 176, open): of the three laboratories, only the Laval one calls the channel
   a leak; the McGill review argues against a pure leak in its neurons (section 3.2). Offered as evidence for that
   question, not as an answer.
