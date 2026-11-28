# Item 37n, [P 18]: the projection table and the region-by-class weights

Status: a record of the Fable pass of 27 November 2026 for amendment item 37n ([P 18]), stopped that day and continued
on 28 November 2026 from its log, saved pages and work files. Nothing in it is ruled; its questions are the owner's.
Its saved pages, work files (the scripts and the region-by-class CSVs), bibliography file and progress log are in
`data/raw/public_pages/fable_passes_2026-11-27/item37n/`, which git does not track; the relative paths below
(`pages/`, `work/`) are relative to that folder. The text is the pass's `report.md` as it wrote it, apart from the
model's version name and the corrections marked "(corrected on commit)". An independent quote check of 28 November
2026 (`data/raw/public_pages/fable_2026-11-28/quote_check_item37n.md`, with its progress log beside it) compared the
pass's 120 quotations and 26 bibliography entries with the saved copies: every source quotation is verbatim in the
saved record of the paper named, every bibliography field agrees with the saved Europe PMC records and the pass's
PubMed transcription, and every saved copy matches its SHA-256. It found three mismatches, none overturning a row of
the projection table, all corrected on commit: Varnäs et al. 2004 is in issue 3, not 4, and its surname keeps its
diacritic (section 6, row S2 and section 5); the saved full text of Lin et al. 2023 does name the nucleus accumbens
(row H3 and section 5); and finding 1 of section 2 holds for three of the four terminal regions, the hypothalamus
holding nuclei of all four projecting classes. Its nits are left as the pass wrote them in this text: the Williams and
Goldman-Rakic 1998 quotation ends inside the source's bracket and the Gaspar et al. 1989 one stops mid-list without an
ellipsis (both completed in their `docs/references.bib` notes); section 4, item 5 cites "Lynd-Balta and Haber 1994"
without saying which of the two (it is PMID 7516506, the sensorimotor paper); section 4, item 1's quotation is 37n's
wording only (9.136 and the rulings draft say "Siletti per-dissection files"); and section 6 writes "Cortes" for
Cortés. Not verifiable from the saved copies: the PubMed side of the bibliography's authors and titles (the saved
transcription holds none), Varnäs et al. 2004's PubMed record, the atlas counts not re-derived from the loom file, the
two passes of 18 November 2026, and the laboratory of Parent et al. 1983.

Fable research pass. Started 27 November 2026 (stopped at Fable's limit), continued and finished 28 November 2026 on
Fable. Repository HEAD at the continuation: 9a16108. Nothing in the repository was edited.
Log: `report.progress.md` (same folder). Bibliography: `bib_entries.bib` (26 entries). Saved pages: `pages/`.
Work files: `work/`.

Literature in this report was found through PubMed (the PubMed connector) and read from the Europe PMC records saved
under `pages/`; according to PubMed and Europe PMC, the fields of each paper agree (section 6). Every DOI is linked in
section 6.

## 1. The rule, and what the repository holds

- Sub-item 37n (`docs/preregistration.md`, lines 3327-3345): the regions are "dorsal striatum for the motor axis;
  ventral striatum and nucleus accumbens for the impulse and psychotic axes; prefrontal cortex for cognition and the
  psychotic axis; hypothalamus for sleep and appetite; the brainstem and midbrain source nuclei; and the histaminergic
  projection for somnolence". "Costs recorded with it: region-by-class weights from the atlas's per-dissection files, a
  curated projection table with two sources per row, and a map from the primate parcellation onto these regions."
  "The projection table and the region-by-class weights are `[P 18]`."
- Decision 9.136: "The owner preferred a primate connectome to the Allen mouse one for the projections".
- 37n states no method, preparation, species, temperature or formula for either quantity. It does not say what a
  "weight" is (a share of nuclei, an expression-weighted share, something else), which dissections make up each
  region, or which region the histaminergic projection ends in.
- **Both quantities are missing from the repository** (checked 27 November 2026 at HEAD cdd1a49; the continuation at
  9a16108 did not repeat the search): no file under `configs/` holds a projection table or region-by-class weights;
  `[P 18]` appears only in `docs/preregistration.md` and one study-sheet audit caption.
- The two Fable passes of 18 November 2026 that the rulings draft cites (`anatomical_connectivity_2026-11-18.md`,
  `primate_connectome_2026-11-18.md`) are not on this machine and not in the repository, so their candidate rows could
  not be reused or checked.

## 2. The region-by-class weights: what can be measured now

**Source.** The Siletti et al. 2023 genes-by-clusters aggregate already pinned in the repository
(`data/raw/siletti_cluster_aggregate/adult_human_20221007_Pool_Clean.agg.loom`) holds, for each of the 461 clusters,
one `Tissue_<dissection>` vector: the number of that cluster's nuclei from each dissection. The authors' README
(`pages/36dc7ffdcd7fe0c7.txt`): "Column attribute 'Tissue' corresponds to dissections in the paper, and
'ROIGroupCoarse' to the 10 regions in Fig 1C." The vectors sum to 3,369,219 nuclei, equal to the sum of `NCells`
(asserted in `work/region_class_counts.py`). There are 113 dissection labels, 112 after merging a duplicated A35-A36
label that differs by a non-breaking space.

**So the nuclei counts per (dissection, cluster) need no per-dissection download.** This differs from the cost as
37n words it ("from the atlas's per-dissection files"): the 15 per-dissection count files on disk under
`data/raw/siletti_cellxgene` hold no prefrontal dissection, 1 of the 9 hypothalamic ones and no pontine or medullary
one, while the aggregate covers all 112. The per-dissection files would be needed only for a weight that uses
per-nucleus expression inside a dissection.

**Measurement.** `work/region_class_counts.py` then `work/region_weights.py`; outputs
`work/dissection_by_class_nuclei.csv` (112 dissections by 17 classes), `work/dissection_by_class_long.csv`,
`work/region_by_class_nuclei.csv`. Measured 27 November 2026 and re-run byte-identical on 28 November 2026, on the atlas
aggregate. No graph version is involved: this is a count of the atlas's nuclei, not a measurement on v5 or any build.
Classes are the repository's `CELL_CLASS_OF_CLUSTER_TYPE` applied to each cluster's supercluster (authors' table
`cluster_annotation.xlsx`, `pages/63fd51db48c36d1d.txt`), overridden by the cluster-defined classes of 37b (395
dopaminergic, 398 noradrenergic, 397 serotonergic, 432 histaminergic, 334 medial habenula, 314 Purkinje, 400 forebrain
cholinergic).

**The dissection sets are this pass's candidate reading of 37n's region names, not a ruling.**

| Region (candidate dissections) | Nuclei | Largest classes, share of the region's sampled nuclei |
|---|---|---|
| Dorsal striatum (CaB, Pu) | 67,094 | medium spiny 81.7%; oligodendrocyte lineage 6.1%; other neuron 5.9%; astrocyte 2.4%; cortical interneuron 1.4%; excitatory 1.2% |
| Ventral striatum and nucleus accumbens (NAC only) | 30,132 | medium spiny 81.5%; other neuron 8.6%; oligodendrocyte lineage 5.7%; astrocyte 2.3% |
| Prefrontal cortex (A46, A44-A45, A32, A25, A14, A13) | 181,170 | excitatory 59.0%; cortical interneuron 32.4%; oligodendrocyte lineage 4.2%; astrocyte 2.5% |
| Prefrontal cortex, wider (+ ACC, + FI) | 248,276 | excitatory 58.4%; cortical interneuron 32.3% |
| Hypothalamus (all 9 HTH dissections) | 134,471 | other neuron 51.4%; excitatory 16.4%; oligodendrocyte lineage 10.7%; medium spiny 7.7%; astrocyte 4.0%; histaminergic 1.5% (2,038 nuclei) |
| Midbrain sources (SN, SN-RN twice, PAG, PAG-DR) | 156,503 | oligodendrocyte lineage 53.5%; other neuron 18.9%; dopaminergic 0.56% (872); histaminergic 0.32% (502) |
| Pons sources (PnRF, PnEN, DTg, PB) | 147,178 | oligodendrocyte lineage 38.5%; excitatory 25.8%; other neuron 21.1%; serotonergic 0.71% (1,050); noradrenergic 0.17% (253) |
| Medulla sources (MoRF-MoEN, MoAN, MoSR) | 63,953 | other neuron 35.7%; oligodendrocyte lineage 27.1%; excitatory 18.0%; noradrenergic 2.8% (1,813) |

The full table (every class, every region and every dissection) is in the CSV files, so any other assignment of
dissections to regions can be summed without re-reading the atlas.

**Four things the counts show that bear on 37n.**

1. **Three of the four terminal regions hold none of the four projecting classes' nuclei** (dorsal striatum, NAC and
   prefrontal cortex: 0 nuclei of clusters 395, 398, 397 and 432). The fourth, the hypothalamus, holds 2,038 nuclei of
   cluster 432, 65 of 395, 44 of 397 and 3 of 398 (`work/region_by_class_nuclei.csv`; corrected on commit: the pass
   wrote that the four terminal regions hold none). So a region-by-class weight built from nuclei gives
   the monoamine classes weight zero in those three regions, where they release, which is the fact 9.136 names ("a projection
   neuron's mRNA sits at its somata and its release at its terminals"). The weights cannot replace the projection
   table; the table has to carry the terminal side entirely.
2. **Cluster 398, the noradrenergic class, is mostly medullary in this atlas**: of its 2,093 nuclei, 1,813 (86.6%)
   come from the four medulla dissections and 267 from the pons. No dissection is named for the locus coeruleus (the
   pontine dissections are PN, PB, PnRF, PnAN, PnEN and DTg). The cortical projection the literature below traces
   arises from the locus coeruleus (Porrino and Goldman-Rakic 1982). So the class 37b defines by cluster 398 is not, by
   where its nuclei were dissected, a locus coeruleus class.
3. **Cluster 432, the histaminergic class, has 502 of its 2,555 nuclei (19.6%) from the dissection "Midbrain (M) -
   Substantia Nigra - SN"**, 2,038 from hypothalamus and 15 from thalamus. This contradicts the human anatomy read
   here, abstract only in each case: Airaksinen et al. 1991, "Histamine-immunoreactive cell bodies were confined to
   the tuberal and posterior hypothalamus"; Anichtchik et al. 2000 (PMID 10785440, saved, not in the bibliography),
   "In both normal and PD brains HDC mRNA was found only in posterior hypothalamus and not in SN". Either that one
   dissection took in posterior hypothalamic tissue, or cluster 432 is not purely histaminergic. This pass did not
   settle which; it needs the cluster's marker expression split by dissection.
4. **The counts are what was sampled, not tissue composition.** The non-neuronal share of nuclei runs from 0.030 to
   0.997 across the 112 dissections (median 0.158), and is about 0.09 to 0.11 in CaB, Pu, NAC and A46. Whether nuclei
   were sorted to a set neuron share could not be verified: science.org refused by its robots file, Europe PMC holds
   no full text of the paper (PMID 37824663) or of its preprint (PPR558309), the CELLxGENE API host is a requested
   block under the owner's ruling of 16 November 2026, and the authors' README says nothing on sorting. Until the
   methods are read, a neuron-to-glia weight taken from these counts is not a physiological quantity; shares among
   neuronal classes inside one dissection are less exposed to this but are not verified either.

Also: the dopaminergic class is one cluster (395; 887 of 998 nuclei from the midbrain (M) dissections, 65 from
hypothalamus), and no dissection separates the ventral tegmental area from the substantia nigra. The separation of
the nigrostriatal from the mesolimbic projection therefore exists only at the target end.

## 3. The projection table: candidate rows

Rows are source class to terminal region, for the four regions 37n names. "Independent" means a different laboratory
(the manual curation rule of 8 November 2026). **Every paper is held as abstract only** (PubMed and Europe PMC), except
Lin et al. 2023, whose full text was read (Europe PMC, PMC10083611) and which is mouse. No tracer study's figures or
tables were read. Quotations are from the abstracts.

### Dopamine (cluster 395; midbrain A8-A10)

| Row | Evidence | Status |
|---|---|---|
| D1. Midbrain dopamine cells to dorsal striatum | Parent et al. 1983, squirrel monkey, retrograde tracers in caudate and putamen: labelled cells "occur in large number in intralaminar nuclei, substantia nigra pars compacta, midbrain raphe nuclei". Lynd-Balta and Haber 1994 (sensorimotor), macaque: "Neurons projecting to the sensorimotor-related striatum are derived almost exclusively from the ventral tier". | Two independent primate tracing sources. |
| D2. Midbrain dopamine cells to ventral striatum and nucleus accumbens | Lynd-Balta and Haber 1994 (ventral), macaque: "Both dorsal and ventral tier neurons innervate the ventral striatum. Not only do neurons of the ventral tegmental area project to the ventral striatum, but also many of the pars compacta"; shell-projecting neurons "limited to the dorsal tier". Kashem et al. 2016, human post-mortem tissue: "There were no differences in the levels of dopamine (DA) [...] between the DS (CN and P) and VS (NAc) in control brains." Haber et al. 2000 is the first laboratory again. | One primate tracing source; the independent second is a human tissue-content measure, not a tracing. |
| D3. Midbrain dopamine cells to prefrontal cortex | Porrino and Goldman-Rakic 1982, rhesus, HRP in dorsolateral prefrontal and cingulate cortex: labelled neurons in "the anterior ventral tegmental area, the medial one-third of the substantia nigra pars compacta, and the retrorubral nucleus". Williams and Goldman-Rakic 1998 (same laboratory), with TH: afferents "originate from an unexpectedly widespread continuum of neurons distributed in the dorsal aspects of all three of the mesencephalic DA cell groups [A9, A10 and A8". Gaspar et al. 1989, human post-mortem: "A DA-like innervation was present in all cortical areas"; "density was lower in the granular cortices, areas 9 (prefrontal cortex)". | Two independent sources, one primate tracing and one human fibre study. |
| D4. Midbrain dopamine cells to hypothalamus | Nothing read supports it, and no search was made for it. | No row proposed. The tuberoinfundibular projection is excluded by 37n. |

Within-source detail the table may need: with orbital prefrontal injections "labeled neurons were not found in any
portion of the substantia nigra" (Porrino and Goldman-Rakic 1982); and Haber et al. 2000 report that "the ventromedial
striatum [...] receives a relatively small dopamine input" while "the dorsolateral striatum (DLS) receives input from a
broad expanse of dopamine cells". That is a statement about how many cells project, and it sits beside Kashem et al.'s
equal tissue dopamine in the two; they measure different things and neither gives an edge weight.

### Noradrenaline (cluster 398)

| Row | Evidence | Status |
|---|---|---|
| N1. Locus coeruleus to prefrontal cortex | Porrino and Goldman-Rakic 1982, rhesus: labelled neurons in "the locus coeruleus and adjacent medial parabrachial nucleus". Morrison et al. 1982, monkey (PubMed MeSH: Saimiri), DBH: in dorsolateral prefrontal cortex "fibers are present in all six layers" but "the density of innervation in dorsolateral prefrontal cortex is low relative to the postcentral gyrus and most other neocortical areas". Gaspar et al. 1989, human: "NA axons were present in all cortical layers". | Two independent primate sources and a human one. The projection is present and sparse. |
| N2. Noradrenergic fibres in hypothalamus | Ginsberg et al. 1993, rhesus, DBH: "Extremely high densities of dopamine-beta-hydroxylase-immunoreactive processes were observed in the paraventricular and supraoptic nuclei"; "Very few immunoreactive processes were found in the ventromedial nucleus or in the mammillary complex". Farley and Hornykiewicz 1977, human post-mortem: "The NA-rich areas of the forebrain were determined to be the hypothalamus, the central amygdaloid nucleus, the nucleus accumbens septi". Smith et al. 2006, macaque, [3H]nisoxetine: "moderate binding density in the hypothalamus". | Three independent sources for the terminal field. **None names the nucleus of origin**, so the source end of this row is unsourced. |
| N3. Noradrenergic fibres in ventral striatum and nucleus accumbens | Farley and Hornykiewicz 1977 (quoted above): nucleus accumbens among the "NA-rich areas of the forebrain". Kashem et al. 2016, human: "norepinephrine (NE) lower, in the VS" than in dorsal striatum. Smith et al. 2006: "Low levels of binding to the norepinephrine transporter were measured in basolateral amygdala and cortical, hippocampal, and striatal regions". | Two independent human tissue sources agree noradrenaline is present and **disagree on its rank** (rich among forebrain areas, against lower than dorsal striatum). Origin unsourced. |
| N4. Noradrenergic fibres in dorsal striatum | Parent et al. 1983, squirrel monkey: "some caudate and putamen-labeled cells are scattered in ventral tegmental area and locus coeruleus". Kashem et al. 2016: noradrenaline measured in human caudate and putamen, higher than in accumbens. Smith et al. 2006: low transporter binding in striatal regions. | Two independent sources; sparse. |

### Serotonin (cluster 397; dorsal and median raphe)

| Row | Evidence | Status |
|---|---|---|
| S1. Raphe to dorsal striatum | Parent et al. 1983, squirrel monkey: caudate- and putamen-labelled cells "in large number in [...] midbrain raphe nuclei"; "In dorsal raphe nucleus, putamen labeled cells tend to occupy a more lateral position". Lavoie and Parent 1990 (same laboratory): zones "rather devoid of 5-HT immunoreactivity were visualized, particularly in the caudate nucleus and the dorsal putamen". Kashem et al. 2016, human: serotonin measured in caudate and putamen, no different from accumbens. | One primate laboratory for the tracing; the independent second is human tissue content. |
| S2. Raphe to ventral striatum and nucleus accumbens | Lavoie and Parent 1990, squirrel monkey: "the 5-HT terminals were particularly abundant in the ventral striatum, including the nucleus accumbens and deep layers of the olfactory tubercle". Parent et al. 2011 (same laboratory, monkey and human): "the striatum the most heterogeneous one". Kashem et al. 2016, human (above). Varnäs et al. 2004 (the diacritic restored on commit), human autoradiography: "a trend toward higher levels in ventral striatal (5-HT(1B) receptors) and pallidal (5-HT transporters and 5-HT(1B) receptors) regions". | One primate laboratory for fibres; independent human tissue content. Lavoie and Parent's ventral-over-dorsal gradient is not seen in Kashem's tissue levels. |
| S3. Dorsal and median raphe to prefrontal cortex | Porrino and Goldman-Rakic 1982, rhesus: labelled neurons in "the central superior nucleus and the dorsal raphe nucleus, primarily in its caudal subdivision". Wilson and Molliver 1991 (retrograde), macaque: neurons projecting to dorsolateral prefrontal cortex "are found throughout the dorsal and median raphe nuclei". Wilson and Molliver 1991 (terminals): "Serotonergic axons are present in all areas of cortex examined, and all cortical layers receive serotonergic afferents." | Two independent primate tracing sources. |
| S4. Serotonergic fibres in hypothalamus | Kawata et al. 1984, Macaca fuscata: "The highest concentrations of serotonin-immunoreactive varicose fibers were found in the nucleus praeopticus medialis, nucleus ventromedialis hypothalami, and the complex of mammillary nuclei"; the suprachiasmatic nucleus "appeared to be almost devoid of these fibers". Emiliano et al. 2007, macaque: "Overlap of OT-labeled neurons and 5-HTT-IR fibers occurs in the parvicellular, magnocellular, dorsal, and posterior subdivisions of the PVN". Cortes et al. 1988, human autoradiography: high binding in "mammillary bodies and other parts of the hypothalamus". | **The gap the stopped pass logged is closed**: three independent sources, two primate and one human, for the terminal field. The nucleus of origin is not named in these abstracts (Lavoie and Parent 1990 see dorsal raphe axons ascending "within the lateral hypothalamic area", which is passage, not termination). |

### Histamine (cluster 432; tuberomammillary nucleus)

Source nucleus: Airaksinen et al. 1991, human, "Histamine-immunoreactive cell bodies were confined to the tuberal and
posterior hypothalamus, forming the tuberomammillary nuclear complex. Most of the about 64,000 histamine neurons were
large and multipolar"; Manning et al. 1996, macaque, the hypothalamic cells "appear to provide the sole neural source
of histamine in the macaque brain".

| Row | Evidence | Status |
|---|---|---|
| H1. Tuberomammillary nucleus to prefrontal cortex | Panula et al. 1990, human: "A well-organized network of varicose fibers was revealed throughout the frontal and temporal cortex of adult humans with specific antisera against histamine." Schneider et al. 1997, human post-mortem (a different laboratory): "we measured the concentration of histamine, its precursor histidine as well as the activity of histidine decarboxylase (HDC) and histamine-N-methyl-transferase (HMT) in frontal cortex". Lin et al. 2023, mouse, full text: "All parts of the cerebral cortex show Few to Moderate fiber networks, including the isocortex". | **Second source found**: two independent human sources. Both abstracts say frontal cortex, not prefrontal; which frontal area was sampled is in the full texts, not read. |
| H2. Tuberomammillary nucleus to dorsal striatum | Rinne et al. 2002, human post-mortem, 27 controls: histamine measured in "the putamen", substantia nigra and both pallidal segments. Kashem et al. 2016, human (Sydney): histamine measured in caudate and putamen. Lin et al. 2023, mouse, full text: "the caudoputamen [...] which has the largest volume but the fewest fiber density within"; "a low-grade fiber network (0.07%)". | **Second source found**: two independent human tissue sources. Both are tissue histamine, not fibre counts; the one fibre-density source is mouse and says sparse. |
| H3. Tuberomammillary nucleus to ventral striatum and nucleus accumbens | Kashem et al. 2016, human: histamine among the transmitters with "no differences [...] between the DS (CN and P) and VS (NAc) in control brains". Lin et al. 2023, mouse: "the striatum, has Moderate fiber networks in most of its nuclei"; its Discussion names the accumbens: "...including globus pallidus (64), medial septal nucleus (39), nucleus accumbens (65), and substantia nigra (66). All of them have at least moderate histaminergic fiber density." (Corrected on commit: the pass wrote that the accumbens is not named in the sentences read.) | **One human source.** Second sources tried: Rinne 2002 and Panula 1998 (putamen only in the abstracts); Lin 2023 (mouse; its full text names the accumbens among regions with "at least moderate histaminergic fiber density", a qualitative mouse statement; corrected on commit from "accumbens density is in its supplement, not read"). Rests on one source for primate or human evidence. |
| H4. Tuberomammillary nucleus within hypothalamus | Panula et al. 1998, human post-mortem: histamine content measured in hypothalamus (reduced to 42% of control in Alzheimer brains); "Histamine in the human temporal lobe is stored in nerve fibers originating from the posterior hypothalamus, and not in mast cells." Lin et al. 2023, mouse, full text: "the densest area of histaminergic fibers in the whole brain was still the hypothalamus". | One human laboratory (content of a region that also holds the cell bodies); the independent second is mouse fibre density. No primate or human fibre study of the hypothalamus was found. |

37n names "the histaminergic projection for somnolence" without a terminal region. The only primate fibre study read
(Manning et al. 1996, visual areas only) reports that "the histaminergic projection exhibited great homogeneity"
against the other aminergic systems; in mouse, Lin et al. 2023 report that "histaminergic fiber density varied
significantly among brain regions".

## 4. Where the sources contradict or qualify the repository's text

1. **"region-by-class weights from the atlas's per-dissection files"** (37n; 9.136; rulings draft, "their route under
   the CELLxGENE block to be checked"). The nuclei counts per dissection and cluster are already in the pinned
   aggregate; the per-dissection files on disk cover 15 of 112 dissections and none of the prefrontal ones. The cost
   is smaller than recorded if a weight is a share of nuclei, and the CELLxGENE route is not needed for it.
2. **The noradrenergic class is not a locus coeruleus class by where its nuclei come from** (86.6% medulla; no locus
   coeruleus dissection), while 37n speaks of "the brainstem and midbrain source nuclei" and the projection the
   primate literature gives to prefrontal cortex is from the locus coeruleus.
3. **A fifth of the histaminergic class's nuclei come from a substantia nigra dissection**, against human anatomy that
   confines histamine cell bodies and HDC mRNA to the posterior hypothalamus.
4. **Nuclei shares are not tissue composition** (non-neuronal share 0.03 to 0.997 by dissection), and the sorting
   protocol is unverified.
5. **The dorsal and ventral dopamine projections are "mostly separate" at the source, not separate**: Lynd-Balta and
   Haber 1994, "although midbrain neurons projecting to the ventral and dorsolateral striatum are mostly separate,
   there are neurons projecting to these different striatal territories that overlap in the medial substantia nigra".
   With one dopaminergic cluster and no ventral tegmental dissection, the atlas cannot separate the two source
   populations at all.
6. **The owner's preference for primate over mouse evidence cannot be met on every histamine row**: H3 and H4 have one
   human source each, and the only quantitative fibre map is mouse.
7. Two candidate rows are sparse where they exist: noradrenaline in dorsolateral prefrontal cortex ("low relative to
   [...] most other neocortical areas") and in striatum (low transporter binding), and serotonin is "almost devoid" in
   the macaque suprachiasmatic nucleus, where the same abstract says numerous fibres are reported in the rat.

## 5. What remains

- Full texts: none of the primate tracing papers was read past its abstract. Varnäs et al. 2004 (PMC6872082) and
  Haber et al. 2000 (PMC6772499) returned no full text through the PubMed connector, and Europe PMC answered HTTP 500
  on 28 November 2026 (Varnäs twice, Haber once; a busy service, not a refusal): to repeat. The others are
  subscription journals with no PMC copy.
- Siletti et al. 2023 methods (how nuclei were sorted and how dissections were sampled): not read; routes tried are
  in section 2.
- The origin nuclei of rows N2, N3, N4 and S4 (which noradrenergic and raphe groups supply hypothalamus and striatum
  in primates): not sourced.
- A second primate or human source for H3 (histamine in nucleus accumbens; the mouse full text of Lin et al. 2023,
  already read, names the accumbens among regions with "at least moderate histaminergic fiber density", corrected
  on commit) and a primate or human fibre study for H4.
- Row D4 was not searched.
- "a map from the primate parcellation onto these regions" (37n's third cost): not attempted. The tracing papers name
  their injection sites in their own terms (areas 46, 9, 10, 24; "sensorimotor-related striatum"; "ventral striatum"),
  and the map from those to the Siletti dissections is a curation step of its own.
- No edge weight or density is proposed for any row: nothing read gives a number that could be one, apart from Lin et
  al.'s mouse fibre densities.

## 6. Sources read (according to PubMed and Europe PMC; all abstract only unless marked)

Fields of the 26 bibliography entries were read from the PubMed record and agree with the Europe PMC record on year,
volume, issue, first page and DOI (`work/make_bib.py`, 0 differences; `pages/pubmed_metadata_2026-11-28.txt`).

- Parent, Mackey, De Bellefeuille 1983. Neuroscience 10(4):1137-1150. PMID 6664490. [DOI](https://doi.org/10.1016/0306-4522(83)90104-5)
- Lynd-Balta, Haber 1994. Neuroscience 59(3):609-623. PMID 7516505. [DOI](https://doi.org/10.1016/0306-4522(94)90181-3)
- Lynd-Balta, Haber 1994. Neuroscience 59(3):625-640. PMID 7516506. [DOI](https://doi.org/10.1016/0306-4522(94)90182-1)
- Haber, Fudge, McFarland 2000. J Neurosci 20(6):2369-2382. PMID 10704511. [DOI](https://doi.org/10.1523/JNEUROSCI.20-06-02369.2000)
- Porrino, Goldman-Rakic 1982. J Comp Neurol 205(1):63-76. PMID 6121826. [DOI](https://doi.org/10.1002/cne.902050107)
- Williams, Goldman-Rakic 1998. Cereb Cortex 8(4):321-345. PMID 9651129. [DOI](https://doi.org/10.1093/cercor/8.4.321)
- Gaspar, Berger, Febvret, Vigny, Henry 1989. J Comp Neurol 279(2):249-271. PMID 2563268. [DOI](https://doi.org/10.1002/cne.902790208)
- Morrison, Foote, O'Connor, Bloom 1982. Brain Res Bull 9(1-6):309-319. PMID 6756551. [DOI](https://doi.org/10.1016/0361-9230(82)90144-7)
- Ginsberg, Hof, Young, Morrison 1993. J Comp Neurol 327(4):597-611. PMID 8440783. [DOI](https://doi.org/10.1002/cne.903270410)
- Farley, Hornykiewicz 1977. Brain Res 126(1):53-62. PMID 851895. [DOI](https://doi.org/10.1016/0006-8993(77)90214-1)
- Smith, Beveridge, Porrino 2006. Neuroscience 138(2):703-714. PMID 16427744. [DOI](https://doi.org/10.1016/j.neuroscience.2005.11.033)
- Kashem et al. 2016. Neurochem Res 41(1-2):385-397. PMID 26801172. [DOI](https://doi.org/10.1007/s11064-016-1830-3)
- Lavoie, Parent 1990. J Comp Neurol 299(1):1-16. PMID 2212111. [DOI](https://doi.org/10.1002/cne.902990102)
- Parent, Wallman, Gagnon, Parent 2011. J Chem Neuroanat 41(4):256-265. PMID 21664455. [DOI](https://doi.org/10.1016/j.jchemneu.2011.04.005)
- Wilson, Molliver 1991. Neuroscience 44(3):555-570. PMID 1721683. [DOI](https://doi.org/10.1016/0306-4522(91)90077-2)
- Wilson, Molliver 1991. Neuroscience 44(3):537-553. PMID 1754051. [DOI](https://doi.org/10.1016/0306-4522(91)90076-z)
- Kawata, Takeuchi, Ueda, Matsuura, Sano 1984. Cell Tissue Res 236(3):495-503. PMID 6432329. [DOI](https://doi.org/10.1007/BF00217216)
- Emiliano, Cruz, Pannoni, Fudge 2007. Neuropsychopharmacology 32(5):977-988. PMID 17035935. [DOI](https://doi.org/10.1038/sj.npp.1301206)
- Cortes, Soriano, Pazos, Probst, Palacios 1988. Neuroscience 27(2):473-496. PMID 2975361. [DOI](https://doi.org/10.1016/0306-4522(88)90282-5)
- Panula, Airaksinen, Pirvola, Kotilainen 1990. Neuroscience 34(1):127-132. PMID 2325846. [DOI](https://doi.org/10.1016/0306-4522(90)90307-p)
- Schneider et al. 1997. Neurosci Lett 222(3):183-186. PMID 9148245. [DOI](https://doi.org/10.1016/s0304-3940(97)13379-1)
- Rinne et al. 2002. J Neurochem 81(5):954-960. PMID 12065607. [DOI](https://doi.org/10.1046/j.1471-4159.2002.00871.x)
- Panula et al. 1998. Neuroscience 82(4):993-997. PMID 9466423. [DOI](https://doi.org/10.1016/s0306-4522(97)00353-9)
- Lin et al. 2023. Proc Natl Acad Sci U S A 120(14):e2216231120. PMID 36976764. **Full text read**, mouse. [DOI](https://doi.org/10.1073/pnas.2216231120)
- Airaksinen et al. 1991. Neuroscience 44(2):465-481. PMID 1719449. [DOI](https://doi.org/10.1016/0306-4522(91)90070-5)
- Manning, Wilson, Uhlrich 1996. J Comp Neurol 373(2):271-282. PMID 8889927. [DOI](https://doi.org/10.1002/(SICI)1096-9861(19960916)373:2<271::AID-CNE9>3.0.CO;2-0)
- Varnäs, Halldin, Hall 2004. Hum Brain Mapp 22(3):246-260 (corrected on commit: the pass gave issue 4 and dropped the
  diacritic; the saved Europe PMC record gives issue 3). PMID 15195291. Quoted once in row S2 from its Europe PMC record only (its PubMed record was not read field by field); no bibliography entry written, since no row rests on it. [DOI](https://doi.org/10.1002/hbm.20035)
- Siletti et al. 2023. Science 382:eadd7046. PMID 37824663. Already `siletti2023transcriptomic` in `docs/references.bib`. Abstract, the authors' README and annotation tables read; the paper's text not read. [DOI](https://doi.org/10.1126/science.add7046)

Saved and read but relied on for no row: Hedreen and DeLong 1991 (2013650), Gaspar et al. 1992 (1362430), Hornung 2003
(14729135), Haas et al. 2008 (18626069), Azmitia and Gannon 1986 (2418648), Kish et al. 2005 (15721757), Jin and
Panula 2005 (15780473), Hsu and Price 2009 (19085970), Anichtchik et al. 2000 (10785440, quoted once in section 2),
Beliveau et al. 2017 (28053035), Savli et al. 2012 (22789740), Carboni and Silvagni 2004 (15581407), Airaksinen et al.
1991 Agents Actions (1897426). No preprint is cited.
