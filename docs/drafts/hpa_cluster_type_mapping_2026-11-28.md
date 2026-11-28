# The 48 cluster types of HPA's single-nucleus brain release: what each is, and a proposed cell class (draft for the owner, 28 November 2026)

Status: a draft for the owner's rulings. Nothing here is decided and nothing is ruled. Read and written on Fable for
decision 9.155 (1); the pass edited no tracked file. Its saved pages, scripts and progress log are in
`data/raw/public_pages/fable_2026-11-28/hpa_cluster_types/` (`pages/`, `progress.md`), which git does not track.

Committed on 28 November 2026 after an independent quote check of 229 quotations against the saved pages, which found
one punctuation slip, one claim the saved sources contradict and one nit; all three are corrected below and marked
"(corrected on commit)". The check could not verify, and this draft therefore does not rest on: the Siletti quotations
beyond the pass's own excerpts file (a transcription of the Consensus connector's full-text reply, which was not saved
whole), two Siletti phrases in section 2b that are not in that file (the MGE row's first clause and the MSN row), and the
all-gene Spearman column of section 4, the TMM scale factors and section 6's counts of differing values, which were
printed and not saved. A Fable re-read of Siletti et al. 2023 would close the first two. (Closed on 28 November 2026 by that re-read: the whole reply is saved under `data/raw/public_pages/fable_2026-11-28/siletti_reread/pages/`, and all 34 quotations of Siletti in this draft are verbatim in it, in the results, the two phrases of section 2b among them, one of them with the paper's inner double quotation marks written as single ones; see `data/raw/public_pages/fable_2026-11-28/siletti_reread/report.md`. Rows 124, 125, 135 and 138 of section 2 quote one sentence as being about splatter; its grammatical subject is "The dataset", in the paragraph on the splatter supercluster, which the re-read calls a reasonable reading; row 124 now says so.)

## 0. What the owner needs to know first

1. **The 48 types are not the atlas's superclusters any more.** The 34 keys of `CELL_CLASS_OF_CLUSTER_TYPE` were HPA's
   types of the earlier release, which HPA "based ... on the 31 superclusters, as well as the provided assigned cell
   types" of Siletti et al. 2023 (ciliated and immune pages): 26 of the 34 are supercluster names, and the other 8 are the
   atlas's cell-type names (oligodendrocyte precursor cell, central nervous system macrophage, leukocyte, endothelial
   cell, pericyte, vascular associated smooth muscle cell, ependymal cell and choroid plexus epithelial cell) (corrected
   on commit: the pass had written that the 34 keys were the superclusters, which the saved pages contradict). For this release HPA re-clustered the atlas's nuclei itself and named the
   clusters itself: "Data overview for the regional single nuclei data, based on Siletti K et al. (2023), representing 11
   brain regions, divided by neuronal and non-neuronal cell types, clustered and named independently"
   (proteinatlas.org/humanproteome/brain/cell+type/data, section "Brain regions"), and "Cell types were manually annotated
   using established canonical marker genes and neuronal neuropeptide expression profiles" (.../cell+type/method, section
   "Cell Type Annotation and Hierarchical Organisation"). There are 832 HPA clusters in 22 datasets (11 regions, neurons
   and non-neuronal cells apart), each given one of 48 cell types, each type one of 19 "cell type groups". So "the atlas the
   clusters come from" (the phrase of the pass's brief) can say what population a type corresponds to, but it does not define the type; HPA's pages do.
2. **HPA and the atlas are two analyses of one set of nuclei.** Every HPA type is made of Siletti's nuclei. Where this
   draft sets an HPA type beside an atlas cluster, that is a consistency check, not a second independent source in the
   sense of the 8 November 2026 rule. The second source for what a type *is* is the atlas paper's own description of the
   population, where it has one; where it has none, the row says one source.
3. **29 types fall into one class without question, 8 more do so by their transmitter but change what a class holds
   (question A, one ruling), and 11 are for the owner one by one (B1 to B9)** (section 3).
4. **A type's profile is the plain mean of its per-region profiles**, whatever the nuclei counts: "The same cell types in
   different datasets were averaged across datasets to obtain a final transcript profile per cell type" (method page,
   "Data Integration"). That matters for three types whose regions hold different populations: cholinergic, serotonergic
   and monoaminergic (section 3).
5. **The class value is the largest value over a class's types** (`hpa_cell_class_table`, `aggfunc="max"`). So putting a
   specialised type (dopaminergic, noradrenergic, serotonergic, neurosecretory, the HDC type) into a pooled class makes
   that pooled class carry the specialised type's marker genes at full height. This is the main reason the specialised
   types are not proposed for `other_neuron` here.
6. **The file the repository pins is not the file HPA's data page now documents** (section 6). Same 48 types and 19,580
   genes; values equal to within rounding except for "lymphocytes".

Every number below that was measured by this pass was measured on 28 November 2026 on the pinned table
(`data/raw/hpa/rna_single_nuclei_cluster_type/rna_single_nuclei_cluster_type.tsv.zip`, SHA-256 `b24e46d4...`, HPA version
26.0, zip member dated 25 October 2026), and, where an atlas cluster is named, on the authors' aggregate
`data/raw/siletti_cluster_aggregate/adult_human_20221007_Pool_Clean.agg.loom`. No graph is involved; none of these
numbers is a measurement on a graph build.

## 1. Sources read

| Short name | What | Read | Saved copy (under `pages/`) |
|---|---|---|---|
| HPA-data | proteinatlas.org/humanproteome/brain/cell+type/data (reached by 301 from /humanproteome/single+cell/single+nuclei+brain/data): the 48 cell types with HPA's "cell type class", the 19 groups, the 34 neuronal types, and the 832-row cluster table | whole page | `d6cf801a98c28b0c.html`; the cluster table parsed to `hpa_v26_brain_clusters_table_parsed_from_d6cf801a98c28b0c.tsv`; HPA's own `rna_single_nuclei_brain_clusters.tsv.zip` in `1df48fc7a65e50c4.txt` |
| HPA-method | .../brain/cell+type/method | whole page | `a23caf9768c12232.html` |
| HPA-neuron | .../brain/cell+type/neuronal+cells: HPA's paragraph on each of the 34 neuronal types | whole page | `9fd919f2131a6d53.html` |
| HPA-glia, HPA-ciliated, HPA-vascular, HPA-mesenchymal, HPA-immune | .../brain/cell+type/glial+cells, ciliated+cells, endothelial+and+mural+cells, mesenchymal+cells, blood+and+immune+cells | whole pages | `6c7594ea0f19ff26.html`, `5874e8944967103c.html`, `83e8852eee9c1e18.html`, `2b67722ff3af88d5.html`, `51da7b30527e9f5c.html` |
| HPA-overview | .../brain/cell+type (overview) and proteinatlas.org/about/download | whole pages | `ed69078233df2848.html`, `20a08bcbfe8bbe0c.html` |
| HPA-detail | HPA's "detailed cluster annotation" of each cluster, read from the cluster tooltips of one gene's 11 region pages (proteinatlas.org/ENSG00000070748-CHAT/brain/<region>) | the tooltips; 589 of the 832 clusters carry one on these pages (483 neuronal) | 11 `.html` files listed in `progress.md` step 11; parsed to `hpa_v26_detailed_cluster_annotations_parsed_from_CHAT_region_pages.tsv` |
| Siletti | Siletti et al. 2023, Science 382:eadd7046, PMID 37824663, doi:10.1126/science.add7046 (`siletti2023transcriptomic` in `docs/references.bib`) | **main text and methods** (from the first results paragraph through the discussion, the data availability statement and the methods; the reply holds no abstract, introduction, figure legends, references or supplement), by the Consensus connector's full-text tool. The supplement's cluster annotation table was read from the authors' repository (github.com/linnarsson-lab/adult-human-brain, `tables/cluster_annotation.xlsx`, commit 2b5aa12). PubMed has no PMC copy and Europe PMC answers "Subscription required" (`d6684a8179b1f5c9.txt`) | the whole reply, re-keyed from the tool result, in `data/raw/public_pages/fable_2026-11-28/siletti_reread/pages/siletti2023_10.1126_science.add7046_consensus_fulltext_part1of2.txt` and `..._part2of2.txt`; the first pass's excerpts in `siletti2023_10.1126_science.add7046_consensus_fulltext_excerpts.txt` |
| Atlas labels | the atlas's own per-nucleus `supercluster_term` and `cell_type` in the CELLxGENE files on disk (`data/raw/siletti_cellxgene/*.h5ad`) | the label sets | on disk already |
| M (measurement) | marker genes per type on the pinned table; Spearman correlation of atlas clusters with each type | this pass, 28 November 2026 | `markers.py`, `corr.py`, `measured_atlas_clusters_vs_hpa_v26_types_spearman_2026-11-28.tsv` |

Not found: a publication by HPA describing this re-annotation (the method page cites none besides Siletti), and Table S2
of Siletti as a supplement file (science.org's robots file disallows the article page; the authors' repository holds the supplementary cluster annotation table, which gives each cluster's supercluster by name and no description of a supercluster: `data/raw/public_pages/fable_2026-11-28/siletti_reread/report.md`). Pages that failed: proteinatlas.org/about/assays+annotation (404, the page has moved)
and one guessed address (404). No robots refusal and no human check was met; four requests met a connection reset on the
robots file and were read on repeating.

HPA's pages are partly stale, which the owner should know when reading the quotations: the ciliated and immune pages still
say "We based the cell type clusters on the 31 superclusters ... shown as 34 different "supercluster cell types"" (inner
quotation corrected on commit), the text of the
earlier release, and the glial and immune pages still name "committed oligodendrocyte progenitor", "central nervous
system macrophage", "leukocytes", "the miscellaneous and cerebellar inhibitory cluster", none of which is a type of this
release. The glial, vascular and mesenchymal pages carry the new text: "we imported the expression profiles re-processed
the data by reclustering, naming and grouping cell clusters into main cell types ... Some of the supercluster names were
kept thanks to good correlation and overlap with the new cell cluster annotation."

## 2. The 48 types

Columns: the type as the file spells it; clusters and nuclei (from the 832-row cluster table, all clusters with that
label, with the main regions); what it is, in HPA's words; the proposed class or "for the owner" with the question's
label; the second source. "S:" is a quotation from Siletti's main text (results section unless marked). "M:" is a
measurement of this pass in nCPM on the pinned table, a check and not an independent source. Classes are the ten of
`CELL_CLASS_OF_CLUSTER_TYPE`.

### 2a. Neuronal types, HPA group "excitatory" (16)

| Type | Clusters, nuclei, regions | What it is (HPA-neuron unless marked) | Proposed class | Second source |
|---|---|---|---|---|
| forebrain projection neurons | 55; 315,621; cortex 245,061, amygdala 42,051, hippocampal formation 21,884 | "Excitatory projection neurons primarily associated with the cerebral cortex and other forebrain structures, including populations with distinct laminar identities and projection patterns. This group includes upper- and deep-layer intratelencephalic neurons, as well as deep-layer corticothalamic and layer 6b neurons." | excitatory_neuron (the four cortical supercluster keys of the old mapping were this class) | S: "layer-specific excitatory neurons: intratelencephalic (upper-layer and deep-layer IT), near-projecting (deeplayer NP), and corticothalamic (deep-layer CT/6b)". M: SLC17A7 162.5, GAD1 3.9 |
| forebrain excitatory | 28; 122,893; cortex 65,533, amygdala 41,261, hippocampal formation 10,977 | "A heterogeneous group of glutamatergic neurons distributed across forebrain structures, characterized by excitatory neurotransmitter markers such as SLC17A7 and region-specific molecular expression profiles." | excitatory_neuron (holds what "amygdala excitatory" held) | S: "the amygdala contained cortical superclusters ... and its own excitatory supercluster". M: SLC17A7 138.9, GAD1 3.0 |
| ca1-3 excitatory | 13; 70,127; hippocampal formation | "Hippocampal pyramidal neurons located in the CA1, CA2, and CA3 subfields" | excitatory_neuron (old key "hippocampal CA1-3") | S: "three superclusters related to its anatomical subdivisions: dentate gyrus (DG) and cornu ammonis subfields 1-4 (CA1-3, CA4)" |
| ca4 excitatory | 5; 10,534; hippocampal formation | "Excitatory neurons associated with the CA4 region of the hippocampus" | excitatory_neuron (old key "hippocampal CA4") | S: as above |
| dentate gyrus excitatory | 11; 66,759; hippocampal formation | "Excitatory granule neurons of the hippocampal dentate gyrus, characterized by markers such as PROX1" | excitatory_neuron (old key "hippocampal dentate gyrus") | S: as above. M: SLC17A7 206.0 |
| thalamic projection neurons | 24; 85,164; thalamus 83,009 | "Excitatory neurons of the thalamus, primarily expressing SLC17A6, that transmit and integrate information between subcortical structures and the cerebral cortex." | excitatory_neuron (old key "thalamic excitatory") | S: "a region-specific thalamic excitatory supercluster". M: SLC17A6 337.8 |
| cerebellar granular cells | 6; 88,248; cerebellum | "Small, highly abundant excitatory neurons of the cerebellar granular layer that receive mossy fiber input and transmit signals to Purkinje cells through their parallel fibers." | excitatory_neuron (the atlas's "upper rhombic lip" supercluster, an old key of this class, was these cells) | S: "One of these superclusters contained cerebellar granule neurons that derive from the upper rhombic lip." |
| upper rhombic lip-derived neurons | 12 (1 excluded); 47,174; pons 18,590, medulla 18,258, midbrain 9,232 | "Excitatory neurons originating from the upper rhombic lip during development, including cerebellar-associated populations with specialized molecular and anatomical identities." HPA-detail: every large cluster is "Excitatory (VGLUT1) ETV1+ ZIC1+" | excitatory_neuron (old key "upper rhombic lip"). Note: in this release the cerebellum's own granule cells are the type above; this type is the VGLUT1 clusters HPA found in pons, medulla and midbrain dissections | S: as above, and "our samples were dominated by the highly abundant upper rhombic lip granule neurons". M: SLC17A7 129.1. One source for what the brainstem clusters are |
| lower rhombic lip-derived neurons | 13; 48,190; pons 44,824 | "Excitatory neurons originating from the lower rhombic lip, primarily associated with hindbrain structures and characterized by developmental markers such as ETV1 and ZIC1 in selected populations." | excitatory_neuron (old key "lower rhombic lip") | S: "The second contained neurons from the pontine nucleus that derive from the lower rhombic lip." M: SLC17A6 214.8, SLC17A7 71.0 |
| hypothalamic vglut2+ neurons | 5; 15,742; hypothalamus | "Excitatory hypothalamic neurons characterized by expression of SLC17A6 (VGLUT2), contributing to neuronal circuits regulating homeostasis, endocrine function, and behavior." HPA-detail: "Excitatory (VGLUT2)" and "Excitatory (VGLUT2) TAC1+" | excitatory_neuron (the old key "mammillary body" was this class; whether these five clusters are the mammillary neurons HPA does not say) | S: "the hypothalamus, midbrain, and other hindbrain regions contained some abundant, relatively homogeneous neurons-mammillary neurons ..." M: SLC17A6 155.3, SLC17A7 0.0, PVALB 59.7. One source for the identity |
| subcortical vglut2+ excitatory | 28 (1 excluded); 54,373; hypothalamus 25,462, midbrain 17,653, pons 5,191, amygdala 4,077 | "Excitatory neurons distributed across subcortical structures, characterized by SLC17A6 expression and diverse region-specific functions." | excitatory_neuron proposed; **question A** | S (on splatter, where such neurons were): "39.3% of cells expressed the predominant glutamatergic transporter SLC17A6". M: SLC17A6 232.9; Spearman with the pooled Splatter supercluster 0.975 |
| brainstem vglut2+ excitatory | 28; 38,168; midbrain 22,988, pons 8,763, medulla 5,652, spinal cord 765 | "Excitatory neuronal populations of the brainstem characterized by SLC17A6 expression, contributing to diverse sensory, motor, and autonomic circuits." HPA-detail: "Tectum Excitatory (VGLUT2)", "Excitatory (VGLUT2) TFAP2B+" among them | excitatory_neuron proposed; **question A** | S: as the row above. M: SLC17A6 210.0; also PHOX2B 17.9, TH 9.3, DBH 4.1, GAD2 28.2 (not pure); Spearman with pooled Splatter 0.981, the highest of the 48 |
| pvalb+ excitatory neurons | 7; 4,078; midbrain 2,218, cerebellum 983, medulla 331, pons 328, thalamus 218 | "A distinct population of excitatory neurons characterized by expression of PVALB ... found in the cerebellum, medulla oblongata, midbrain, pons, and thalamus." HPA-detail: "DCN Excitatory (VGLUT2)" in the cerebellum, "Tegmentum Excitatory (VGLUT2) GAL+ SST+" and "Excitatory (VGLUT2) LMX1A+" in the midbrain | excitatory_neuron proposed; **question A** | S: "Glutamatergic PVALB+ cells, molecularly distinct from the GABAergic PVALB+ neurons scattered throughout the VTA, occupied the red and pontine nuclei". M: SLC17A6 175.5, PVALB 336.7 |
| spinal peptidergic excitatory neurons | 15; 3,338; spinal cord 2,452, medulla 886 | "Excitatory neurons of the spinal cord characterized by glutamatergic signaling and expression of neuropeptides involved in sensory processing and local spinal circuitry." | excitatory_neuron proposed; **question A** (and it is spinal cord and caudal medulla, the one neuronal type outside the brain proper) | None in Siletti's main text on spinal neurons (it mentions the spinal cord twice, for an astrocyte cluster "dominated by medulla and spinal cord" and for "PAX3+ spinal-cord populations" of oligodendrocyte precursors). M: SLC17A6 160.3, SST 1,327.3, PENK 130.8. One source |
| other excitatory neurons | 13 (1 excluded); 6,660; medulla 2,671, midbrain 1,929, cerebellum 778 | "A heterogeneous group of glutamatergic neurons characterized by SLC17A7, SLC17A6, or SLC17A8 expression that do not fit into the more anatomically or developmentally defined excitatory populations." HPA-detail: "UBC Excitatory (VGLUT1) LMX1A+ ZIC1+" (cerebellum), "Excitatory (VGLUT1) SATB2+" (midbrain) | excitatory_neuron proposed; **question A** | None for the type as such. M: SLC17A7 141.1, SLC17A6 48.5. One source |

HPA's page is inconsistent with its own cluster annotations on one point: it gives ETV1 and ZIC1 as markers of the *lower*
rhombic lip type, while its detailed annotations put "ETV1+ ZIC1+" on the *upper* rhombic lip clusters and "Excitatory
(VGLUT1/2)" on the lower ones. Both types are proposed for the same class, so nothing here turns on it.

### 2b. Neuronal types, HPA group "inhibitory" (10)

| Type | Clusters, nuclei, regions | What it is (HPA-neuron) | Proposed class | Second source |
|---|---|---|---|---|
| mge derived interneuron | 26; 145,016; cortex 88,491, hippocampal formation 26,235, amygdala 18,409, basal ganglia 9,820 | "Inhibitory interneurons originating from the medial ganglionic eminence (MGE), commonly characterized by expression of GAD1, GAD2, LHX6, and subtype-specific markers such as PVALB, NPY and SST." HPA-detail includes "LAMP5+ LHX6+ NOS1+ KIT+" clusters, so the atlas's "LAMP5-LHX6 and Chandelier" supercluster is in here | cortical_interneuron (old keys "MGE interneuron", "LAMP5-LHX6 and Chandelier") | S: "cortical interneurons migrate from the medial and caudal ganglionic eminences ... MGE and CGE interneurons distributed across the telencephalon". M: LHX6 154.5, SST 518.8 |
| cge derived interneurons | 20; 142,796; cortex 82,800, hippocampal formation 27,217, amygdala 21,086 | "Inhibitory interneurons originating from the caudal ganglionic eminence (CGE), comprising diverse populations characterized by markers such as VIP, RELN, LAMP5, and ADARB2." | cortical_interneuron (old key "CGE interneuron") | S: as above. M: VIP 354.3, LAMP5 100.2 |
| medium spiny neurons (msn) | 27; 140,929; basal ganglia 127,844, cortex 7,793, amygdala 4,798 | "Medium spiny neurons (MSNs) are the principal inhibitory projection neurons of the striatum, characterized by expression of PPP1R1B and distinct populations expressing dopamine receptors DRD1 or DRD2, often associated with TAC1, PDYN, or PENK." | medium_spiny_neuron (old key "medium spiny neuron") | S: "the basal ganglia-caudate, putamen, nucleus accumbens, and the external and internal segments of the globus pallidus ...-contained mostly medium spiny neurons". M: PPP1R1B 230.9, DRD1 79.3, DRD2 169.4, PENK 418.0 |
| msn-like neurons | 18 (2 excluded); 53,505; amygdala 14,664, basal ganglia 13,810, hypothalamus 11,219, cortex 8,491, thalamus 4,274 | "Inhibitory neurons sharing molecular characteristics with striatal medium spiny neurons, including expression of DRD1, DRD2, PENK, or TAC1, but distributed across additional forebrain regions." | **for the owner, B1** | S, on part of it: "one of which we putatively annotated as the recently described CASZ1+ 'eccentric' MSNs ... eccentric MSNs were more evenly distributed throughout the cerebral nuclei". HPA-detail names one basal ganglia cluster "Eccentric MSN Inhibitory (GAD1/2) DRD1+ RXFP1+ TSHZ1+" (5,706 nuclei) |
| midbrain derived inhibitory neurons | 24; 126,464; thalamus 90,750, midbrain 29,362 | "Inhibitory neuronal populations associated with midbrain developmental programs, characterized by GAD1 and GAD2 expression ... Prolactin (PRL) is highly enriched in this cluster, and so is the transcription factor SOX14." | other_inhibitory_neuron (old key "midbrain-derived inhibitory") | S: "a supercluster of inhibitory neurons was distributed mainly in the thalamus and midbrain, likely corresponding to the SOX14+ neurons that migrate from the embryonic midbrain to populate the thalamus". M: SOX14 59.9, GATA3 101.9 |
| tfap2b+ inhibitory | 12 (1 excluded); 14,229; cerebellum 11,673, pons 1,455, medulla 739 | "A molecularly distinct population of inhibitory neurons characterized by expression of the transcription factor TFAP2B. These neurons are found in the cerebellum, medulla oblongata, midbrain, and pons, with a particularly characteristic population represented by the molecular layer interneurons of the cerebellar cortex, including stellate and basket cells." | other_inhibitory_neuron (old key "cerebellar inhibitory") | S: "we observed some granular-, molecular-, and purkinjelayer interneurons". HPA-detail: "MLI1 ...", "MLI2 ...", "DCN Inhibitory". M: TFAP2B 227.8, PVALB 412.0, SLC6A5 71.8 |
| midbrain–hindbrain inhibitory neurons | 23; 42,239; midbrain 30,869, pons 8,153 | "Inhibitory neuronal populations distributed across the midbrain and hindbrain, characterized by GAD1 and GAD2 expression and molecular identities associated with their regional developmental origin." | other_inhibitory_neuron proposed; **question A** | S (on splatter): "22.1% of cells expressed the GABA transporter SLC32A1". M: GAD1 337.4, SLC32A1 42.4, PAX7 14.3; Spearman with pooled Splatter 0.964 |
| lamp5+ glycinergic inhibitory | 26; 18,337; medulla 9,543, pons 7,345, spinal cord 1,449 | "A specialized population of inhibitory neurons present in medulla oblongata, pons, spinal cord, characterized by expression of LAMP5 and the glycine transporter SLC6A5, indicating glycinergic neurotransmission." | other_inhibitory_neuron proposed; **question A** | S: "The dataset moreover included cholinergic (SLC5A7+) and glycinergic (SLC6A5+) neurons" (the sentence's subject is "The dataset"; it stands in the paragraph on the splatter supercluster and cites Fig. 3C). M: SLC6A5 111.2, GAD1 237.8 |
| other inhibitory | 24 (1 excluded); 60,525; hypothalamus 24,543, basal ganglia 23,008, thalamus 8,620, amygdala 4,330 | "A heterogeneous group of inhibitory neurons expressing GAD1 and GAD2 that do not clearly belong to the more specialized developmental or molecular categories." HPA-detail: hypothalamic "Inhibitory (GAD1/2) ESR1+", "GAL+", "SST+ NPY+" clusters and unnamed basal ganglia ones | other_inhibitory_neuron proposed; **question A** | S: splatter held "more than half of all hypothalamic neurons". M: GAD1 246.5, SLC32A1 31.2; Spearman with pooled Splatter 0.979 |
| cerebellar purkinje cells | 1; **11 nuclei**; cerebellum | "Large inhibitory projection neurons of the cerebellar cortex that integrate synaptic input and provide the principal output of the cerebellar cortex, characterized by markers such as CALB1 and PCP2." | **for the owner, B2** | S: only "purkinjelayer interneurons". M: PCP2 558.3, CALB1 1,312.3; Spearman with atlas cluster 314 (42 nuclei) 0.957; 6,898 of 19,574 gene values are exactly 0 |

### 2c. Neuronal types, HPA groups "specialized neurotransmitter neurons" (6), "neurosecretory" (1) and "other neuron" (2)

| Type | Clusters, nuclei, regions | What it is (HPA-neuron; HPA-detail in brackets) | Proposed class | Second source |
|---|---|---|---|---|
| dopaminergic | 1; 1,457; midbrain | "Neurons characterized by dopamine synthesis machinery, including TH, and involved in motor control, reward processing, motivation, and neuroendocrine regulation." [midbrain c-31 "Dopaminergic TH+ LMX1A+ SLC18A2+"] | **for the owner, B3** | S: "splatter cluster 395 that was enriched in dopaminergic markers TH, SLC6A3, and DDC and comprised eight subclusters containing mostly midbrain-substantia nigra, red nucleus, and periaqueductal grey-and a few hypothalamic neurons". M: TH 303.5, SLC6A3 216.8, SLC18A2 514.0, KCNJ6 1,542.0, SLC17A6 64.1; Spearman with atlas cluster 395 0.991 |
| noradrenergic | 1; 142; pons | "Neurons characterized by expression of DBH, TH, and SLC6A2, particularly associated with the locus coeruleus and involved in arousal, attention, and stress responses." [pons c-36 "LC Noradrenergic SLC6A2+ SLC18A2+ TH+"] | **for the owner, B3** | S: "noradrenergic cells marked the locus coeruleus" (the spatial data; the main text names no noradrenergic cluster, and the authors' cluster table has no noradrenergic tag: cluster 398 is tagged VGLUT2, with PHOX2B, SLC6A2, TH and PHOX2A among its enriched genes). M: DBH 171.5, SLC6A2 476.4, PHOX2A 85.5, PHOX2B 98.7, TH 309.6; Spearman with atlas cluster 398 0.904 (398's best match is brainstem vglut2+ excitatory, 0.951) |
| serotonergic | 3; 1,593; pons 1,136, amygdala 270, medulla 187 | "Neurons characterized by expression of TPH2 and SLC6A4, primarily associated with brainstem raphe nuclei and involved in mood, sleep, and behavioral regulation." [pons c-25 "Serotonergic SLC6A4+ SLC18A2+ TPH2+"; medulla c-37 "Serotonergic TPH2+ SLC6A4+"; amygdala c-47 "Serotonergic Inhibitory (GAD1/2) SLC22A3+ TAC3+"] | **for the owner, B3** | S: "FEV and SLC6A4 were highly expressed in cluster 397, which comprised 14 subclusters that derived primarily from the pons, midbrain, medulla, and hypothalamus". M: TPH2 1,978.8, SLC6A4 434.3, FEV 67.7, but also GAD1 101.6, LHX6 44.9, TAC3 119.7; Spearman with atlas cluster 397 0.948 |
| cholinergic | 3; 2,452; thalamus 1,813, basal ganglia 514, medulla 125 | "Neurons characterized by expression of CHAT and SLC5A7, responsible for acetylcholine synthesis and transport and involved in attention, motor control, and autonomic regulation." [thalamus c-36 "Cholinergic Excitatory (VGLUT2) SLC5A7+"; basal ganglia c-45 "Cholinergic Inhibitory (GAD1)"; medulla c-39 "Cholinergic CHAT+ SLC5A7+ TAC1+"] | **for the owner, B4** | S: only that splatter "included cholinergic (SLC5A7+) ... neurons". M: CHAT 112.7, SLC5A7 503.6, SLC17A6 65.7, GAD1 95.7, PHOX2B 24.7, ISL1 45.6, POU4F1 33.8; Spearman with atlas cluster 334 (37b's medial habenula) 0.894 and with cluster 400 (forebrain cholinergic) 0.905 |
| monoaminergic | 2; 2,131; hypothalamus 1,632, midbrain 499 | "A group of neurons sharing molecular characteristics associated with monoamine synthesis and signaling, representing populations that cannot be clearly assigned to one specific monoaminergic subtype." [hypothalamus c-34 "Monoaminergic Inhibitory (GAD1) DRD2+ SLC18A2+"; midbrain c-44 "SN Monoaminergic Inhibitory (GAD1) SLC18A2+ HDC+"] | **for the owner, B5** | None in Siletti's main text (histaminergic neurons are not discussed). The authors' cluster table tags cluster 432 "HDC" alone (2,555 cells; hypothalamus 79.8%, midbrain 19.6%; HDC its first enriched gene). M: **HDC 3,163.6**, SLC18A2 517.3, GAD1 346.3, TH 0.7, DBH 0.1, TPH2 2.5; Spearman with atlas cluster 432 (37b's histaminergic class) 0.986 |
| orexinergic | 1; 100; hypothalamus | "Specialized hypothalamic neurons characterized by expression of HCRT, encoding orexin/hypocretin, which plays an essential role in maintaining wakefulness and regulating arousal and energy balance." [hypothalamus c-57 "HCRT+ RXF4+"] | **for the owner, B6** | None in Siletti's main text. M: HCRT 581.7 (next highest type 14.2), SLC17A6 96.0, HDC 54.2, AVP 100.5; 5,297 gene values exactly 0. One source |
| neurosecretory | 4; 1,647; hypothalamus 1,443, thalamus 204 | "Neurosecretory neurons are specialized neurons that produce and release neurohormones ... primarily associated with the hypothalamus, where populations producing hormones such as oxytocin (OXT), vasopressin (AVP), and corticotropin-releasing hormone (CRH) contribute to the regulation of water balance, stress responses, reproduction, and other physiological processes" (list's end restored on commit). [hypothalamus c-49 "Magnocellular TH+ AVP+ OXT+", c-48 and c-51 "Parvocellular ..."; thalamus c-50 "Parvocellular CRH+ AVP+ OXT+"] | **for the owner, B7** | S: splatter held "more than half of all hypothalamic neurons, many of which expressed low levels of the hormone vasopressin". M: AVP 12,171.2, OXT 4,646.7, CRH 1,354.7, TRH 652.2, TH 127.9; Spearman with atlas cluster 410 0.985 |
| vglut3 neuron | 1; 999; pons | "A distinct neuronal population characterized by expression of SLC17A8 (VGLUT3), often associated with PENK expression, exhibiting molecular characteristics that distinguish them from conventional excitatory and inhibitory populations." [pons c-28 "(VGLUT3) PENK+"] | **for the owner, B8** | S, on cluster 397: "combinatorial expression of glutamatergic and GABAergic genes SLC17A8, GAD1, and GAD2 in addition to neuropeptides like PENK and TRH ... We also similarly observed FEV+ cells with little SLC6A4 expression". M: SLC17A8 145.9, TPH2 145.5, FEV 37.8, SLC6A4 18.0, GATA3 125.3, SST 1,007.0, PENK 254.4; Spearman with atlas cluster 397 0.928 |
| other neuron | 4 (2 excluded); 3,213; hippocampal formation 2,360 (included), pons 716 and spinal cord 137 (excluded) | "A heterogeneous group of neuronal populations with distinct molecular identities that cannot be confidently assigned to the main excitatory, inhibitory, or specialized neurotransmitter categories." [the two included clusters: hippocampal "Atypical neuron SOX11+" 1,554 and "Atypical neuron PLCB4+ CDH4+" 806] | other_neuron (the residual class; see B8 for what the class then holds) | None. M: SLC17A6 107.5, SLC17A7 35.2, GAD1 41.9, CHAT 10.9. One source |

### 2d. Non-neuronal types (14)

| Type | HPA's class | Clusters, nuclei | What it is | Proposed class | Second source |
|---|---|---|---|---|---|
| astrocytes | glial cells | 52 (2 excluded); 154,770; all 11 regions | HPA-glia: "Astrocytes are specialized in transportation and enzymatic activity due to the important job of cleaning up and recycling several of the neurotransmitters at the synaptic cleft, as well as boarder control at the blood brain barrier" | astrocyte | S: "We identified 13 astrocyte subpopulations that organized into a telencephalic and non-telencephalic type". Atlas label "Astrocyte". M: GFAP 1,795.6, AQP4 963.2 |
| bergmann glia | glial cells | 6 (3 excluded); 8,027; cerebellum 7,704 | HPA-glia: "Bergmann glia, a type of radial glia ... located in the Purkinje cell layer and molecular layer of the cerebellar cortex"; "specialized radial glial cells, closely related to astrocytes" | astrocyte (old key "Bergmann glia") | None in Siletti's main text, which does not name Bergmann glia. Its sentence on cerebellar astrocytes ("Hindbrain astrocytes were largely distributed across two clusters, one dominated by medulla and spinal cord, and the other containing cerebellar astrocytes.") is about two of the 13 clusters of the Astrocyte supercluster (in the authors' cluster table, cluster 59: pons 36.2%, cerebellum 36.1%, top dissection CbDN), not about this population. Atlas supercluster "Bergmann glia", cell type "Bergmann glial cell"; in the authors' cluster table it is one cluster (51) of 8,041 cells with the class tag ASTRO, 95.8% from cerebellum. M: AQP4 140.8, GFAP 89.4 |
| oligodendrocytes | glial cells | 92 (2 excluded); 494,447; all regions | HPA-glia: "Oligodendrocytes are the cells responsible for producing myelin, a protective sheath that surrounds axonal nerve fibers" | oligodendrocyte_lineage | S: "Three superclusters corresponded to the oligodendrocyte lineage: eight oligodendrocyte clusters, six committed oligodendrocyte precursors (COPs), and three oligodendrocyte precursor cells (OPCs)." The authors' cluster table has 8, 7 and 5 clusters in the three superclusters, and the paper goes on to exclude "four COP, and one OPC cluster" and to speak of "the three COP clusters" and "the four OPC clusters", so the sentence's "six" and "three" do not match its own table. |
| oligodendrocyte progenitor cells | glial cells | 35 (3 excluded); 105,707; all regions | HPA-glia: "Oligodendrocyte progenitor cells (OPC) persist as a subset of glial cells in the adult brain ... They are found in both gray and white matter and differentiate into oligodendrocytes". The release has no separate committed-precursor type | oligodendrocyte_lineage (old keys "oligodendrocyte precursor cell", "committed oligodendrocyte precursor") | S: as above |
| schwann cells | glial cells | 2 (1 excluded); 55; medulla 50 (included), spinal cord 5 | HPA-glia: "Schwann cells are the principal glial cells of the peripheral nervous system, responsible for myelinating peripheral axons ... Although primarily found outside the central nervous system, Schwann cells are also detected in the medulla oblongata samples, potentially reflecting their presence along cranial nerve roots and at the transition between central and peripheral nervous tissue." | **for the owner, B9** | None in Siletti's main text. M: MPZ 4,297.4; 9,367 of 19,574 gene values exactly 0, smallest non-zero value 8.9 nCPM (a profile from 50 nuclei); Spearman with every atlas cluster tried under 0.12. One source |
| microglia | glial cells (HPA-data); HPA-immune: "microglia belong to the macrophage lineage and function as the primary immune surveillance cells of the brain" | 22; 88,202; all regions | HPA-glia: "microglia are the local immune cells of the brain (not sharing the glial developmental origin)" | immune (the old immune key "central nervous system macrophage" held the atlas's "Microglia" supercluster) | Atlas labels: supercluster "Microglia", cell types "microglial cell", "central nervous system macrophage". M: P2RY12 1,860.7, PTPRC 1,151.6 |
| macrophages & monocytes | blood and immune cells | 19 (4 excluded); 3,763; all regions | HPA-immune: "macrophages & monocytes represent additional immune population. These cells can be found within the brain vasculature and ... in the meninges, perivascular spaces, or brain parenchyma"; "Markers for perivascular macrophages, such as CD163 and LYVE1" | immune | Atlas labels "monocyte", "central nervous system macrophage". M: CD163 592.0, PTPRC 857.1 |
| lymphocytes | blood and immune cells | 15 (2 excluded); 3,317; all regions | HPA-immune: "Lymphocytes include T cells, B cells, and plasma cells" | immune (old key "leukocyte") | S: the miscellaneous supercluster "contained lymphocytes that were distinct from other cell types in the brain". Atlas labels "T cell", "B cell", "natural killer cell". M: PTPRC 3,015.7 |
| vascular endothelial cells | endothelial and mural cells | 11; 4,946 | HPA-vascular: "The inner surface of all blood and lymphatic vessels is lined by a single layer of endothelial cells, forming a selective barrier" | vascular | S: non-neuronal cells "included vasculature". Atlas supercluster "Vascular", cell type "endothelial cell". M: CLDN5 1,598.9 |
| pericytes | endothelial and mural cells | 13 (2 excluded); 3,719 | HPA-vascular: "pericytes, which are closely associated with the endothelial cells of capillaries and small vessels" | vascular | Atlas cell type "pericyte". M: PDGFRB 1,295.3 |
| vascular smooth muscle cells | endothelial and mural cells | 10; 1,040 | HPA-vascular: "vascular smooth muscle cells (vSMCs), which form layers around arteries, arterioles, veins, and venules" | vascular | Atlas cell type "vascular associated smooth muscle cell". M: PDGFRB 567.4 |
| fibroblasts | mesenchymal cells | 21 (3 excluded); 9,162 | HPA-mesenchymal: "Fibroblasts are found through out all the brain regions, and found surrounding larger blood vessels on both arterial and venule side of the blood circuitry"; "molecular heterogeneity of brain fibroblasts related to meninges, perivascular space, and choroid plexus" | vascular (old key "fibroblast" was this class; HPA files it as mesenchymal, and the model has no mesenchymal class) | Atlas supercluster "Fibroblast". M: COL1A1 118.8, PDGFRB 255.3 |
| ependymal cells | ciliated cells | 11; 5,794 | HPA-ciliated: "Ependymal cells create a thin, ciliated layer of neuroepithelial tissue that lines the ventricles of the brain and the central canal of the spinal cord." | ependymal_choroid | Atlas supercluster "Ependymal". M: FOXJ1 193.0 |
| choroid plexus epithelial cells | ciliated cells | 6 (1 excluded); 7,618; basal ganglia 6,038, medulla 1,403 | HPA-ciliated: "Choroid plexus epithelial cells are a specialized type of ependymal cell ... responsible for generating cerebral spinal fluid (CSF)" | ependymal_choroid (old key "choroid plexus epithelial cell") | None in Siletti's main text; the old key was a type of HPA's earlier table. Atlas supercluster "Choroid plexus", cell type "choroid plexus epithelial cell" (7 clusters, 7,689 cells in the authors' cluster table). M: TTR 31,507.8 (TTR is also 100 to 1,100 nCPM in many other types, which looks like ambient RNA) |

Five labels of the cluster table never reach the file, their clusters being excluded from aggregation: "unassigned" (19
clusters, 48,839 nuclei), "mixed cells" (8; 241), "leukocytes" (3; 187), "mural cells" (2; 31), "mural cells & vecs" (1;
207). That is why the cluster table has 53 labels and the file 48 types.

## 3. For the owner: the types that do not fall into one class

### Question A (one ruling for eight types): do the subcortical glutamatergic and GABAergic types join the transmitter classes?

The types: subcortical vglut2+ excitatory, brainstem vglut2+ excitatory, pvalb+ excitatory neurons, spinal peptidergic
excitatory neurons, other excitatory neurons; midbrain–hindbrain inhibitory neurons, lamp5+ glycinergic inhibitory, other
inhibitory.

Why it is a question. In the earlier release these neurons sat in the atlas's "splatter" supercluster, which the code
mapped to `other_neuron`, because the atlas could not separate them: "The splatter supercluster uniquely comprised both
inhibitory and excitatory cells: 22.1% of cells expressed the GABA transporter SLC32A1, 39.3% of cells expressed the
predominant glutamatergic transporter SLC17A6" (Siletti, results). HPA's re-clustering now separates them by transmitter
and files them under its "excitatory" and "inhibitory" groups. So `excitatory_neuron` until now meant telencephalic,
thalamic, rhombic-lip and mammillary glutamatergic neurons, and `other_inhibitory_neuron` meant the cerebellar and
midbrain-derived (SOX14) inhibitory neurons; the eight types would widen both.

- **Option 1: by transmitter.** The five go to `excitatory_neuron`, the three to `other_inhibitory_neuron`. Follows
  HPA's own grouping and each type's markers (SLC17A6 160 to 233 nCPM in the four VGLUT2 types; GAD1 238 to 337 in the
  three inhibitory ones). `other_neuron` is then left with HPA's residual types only (B8).
- **Option 2: keep them where splatter was.** All eight to `other_neuron`. Keeps the old classes' content, but puts
  glutamatergic and GABAergic neurons in one class again, which the new release no longer forces.
- **Option 3: new classes** for the subcortical glutamatergic and the subcortical GABAergic neurons, kept apart from the
  telencephalic ones as medium spiny neurons are kept apart from other inhibitory neurons. Two more class columns.

Each option's cost under the largest-value pooling: in option 1, `excitatory_neuron` takes the largest of 15 types, so
a gene specific to brainstem or hypothalamic glutamatergic neurons reads as "excitatory". "brainstem vglut2+ excitatory"
is not pure (PHOX2B 17.9, TH 9.3, DBH 4.1, GAD2 28.2 nCPM), so some catecholaminergic medullary nuclei are probably
inside it (an inference from the markers; HPA does not say so).

### B1. msn-like neurons: medium_spiny_neuron or other_inhibitory_neuron?

HPA: "Inhibitory neurons sharing molecular characteristics with striatal medium spiny neurons ... but distributed across
additional forebrain regions." Only 13,810 of its 53,505 nuclei are from the basal ganglia; the rest are amygdala
(14,664), hypothalamus dissections (11,219), cortex (8,491), thalamus (4,274) and midbrain (1,047). One basal ganglia
cluster is HPA's "Eccentric MSN" (5,706 nuclei), and the old mapping put the atlas's "eccentric medium spiny neuron"
supercluster in `medium_spiny_neuron`. The module's stated reason for the class is "striatal medium spiny neurons kept
apart from other inhibitory neurons because of their place in reward and motor circuits". M: PPP1R1B 83.7, DRD1 78.7,
DRD2 42.8, PENK 106.9 (the msn type: 230.9, 79.3, 169.4, 418.0).

- Option 1: `medium_spiny_neuron` (precedent of the eccentric MSNs; shares the dopamine-receptor and PPP1R1B profile).
- Option 2: `other_inhibitory_neuron` (most of its nuclei are not striatal: amygdala, hypothalamus-dissection and
  thalamus-dissection clusters, which HPA annotates only as "Inhibitory (GAD1/2)" with RXFP1, TSHZ1, DRD1, LAMP5).
- Option 3: its own class. The type spans two classes; it cannot be split below the type in this file.

### B2. cerebellar purkinje cells: 11 nuclei

Amendment item 37b rules a Purkinje class from atlas cluster 314 "on one source". HPA now has a Purkinje type, but it is
one cluster of **11 nuclei** (the method page excludes "cell types within a tissue that comprised less than 10 cells",
so this one is just above the line), 6,898 of its 19,574 gene values are exactly 0, and it is the same nuclei as the
atlas's (cluster 314 has 42; the authors' cluster table files it in the Miscellaneous supercluster with the subtype tag CB-PURK, PCP2 its first enriched gene, and gives its cells as 35.7% medulla, 33.3% pons and 26.2% cerebellum dissections), so it is not the independent second source 37b lacked. Spearman with cluster 314: 0.957.

- Option 1: `other_inhibitory_neuron` (it is a GABAergic cerebellar neuron; GAD1 427.1). Under largest-value pooling its
  Purkinje-specific values (PCP2 558.3, CALB1 1,312.3) then become the class's.
- Option 2: it becomes the HPA half of 37b's Purkinje class, beside or in place of cluster 314.
- Option 3: left out of the pooled classes (the mapping would need a way to name a type as deliberately unused, which
  `hpa_cell_class_table` does not have today; that is a code change, not chosen here).

### B3. dopaminergic, noradrenergic, serotonergic: the model already has these classes from atlas clusters

The model's dopaminergic class is atlas cluster 395, its noradrenergic class cluster 398, and 37b's serotonergic class
cluster 397. HPA's three types are HPA's own clusters of the same nuclei:

| HPA type | HPA clusters | Atlas cluster of the model's class | Spearman | Difference in content |
|---|---|---|---|---|
| dopaminergic | midbrain c-31, 1,457 nuclei | 395, 998 nuclei | 0.991 | HPA: midbrain dissections only. Atlas: "mostly midbrain ... and a few hypothalamic neurons" |
| noradrenergic | pons c-36 "LC Noradrenergic", 142 nuclei | 398, 2,093 nuclei, 86.6 per cent medulla (`siletti_cluster_classes.py`) | 0.904 | HPA's type is the locus coeruleus cluster alone. Cluster 398 is, in the module's words, "the brainstem noradrenergic and adrenergic neurons together ... not the locus coeruleus alone", and as a whole it resembles "brainstem vglut2+ excitatory" (0.951) more than HPA's noradrenergic type |
| serotonergic | pons c-25 1,136, medulla c-37 187, amygdala c-47 270 nuclei | 397, 1,316 nuclei | 0.948 | A third of HPA's profile is an amygdala GABAergic cluster HPA labelled "Serotonergic Inhibitory (GAD1/2) SLC22A3+ TAC3+" (equal weight per region), which is why the type carries GAD1 101.6, LHX6 44.9 and TAC3 119.7 nCPM. HPA's own definition places the type in the "brainstem raphe nuclei" |

Options, for each of the three separately (related decisions are decided one by one):

- Option 1: the HPA type is mapped to the model's existing class name, and the class is then built from HPA's type
  instead of the atlas cluster (no scaling step is needed for an HPA type; see section 4 for dopamine).
- Option 2: the atlas-cluster class stays as built and the HPA type is left out of the pooled classes (needs the "unused
  type" code path of B2 option 3).
- Option 3: the HPA type is pooled into `other_neuron`. Under largest-value pooling this would make `other_neuron` read
  TH 309.6, SLC6A3 216.8, DBH 171.5, TPH2 1,978.8 nCPM, three transmitter identities at once.
- Option 4: both are kept, the class taking the larger of the HPA type and the scaled atlas cluster.

What the sources say that bears on the choice: for dopamine the two are the same population on every check made. For
noradrenaline they are not the same thing: HPA's is the locus coeruleus alone, on 142 nuclei (PHOX2A 85.5 nCPM; PHOX2A
under the detection threshold in every class was the reason decision 9.76 added the class), and the atlas cluster is the
wider brainstem group. For serotonin HPA's type carries the amygdala cluster and the atlas cluster does not.

### B4. cholinergic: three different populations averaged with equal weight

HPA's type is the plain mean of three regional clusters: thalamus c-36 "Cholinergic Excitatory (VGLUT2) SLC5A7+" (1,813
nuclei), basal ganglia c-45 "Cholinergic Inhibitory (GAD1)" (514) and medulla c-39 "Cholinergic CHAT+ SLC5A7+ TAC1+"
(125). The thalamus-dissection cluster is glutamatergic, and the type as a whole correlates with atlas cluster 334, which
37b rules as the medial habenula class (Spearman 0.894; POU4F1 33.8 nCPM); HPA does not name the cluster a habenula
cluster, so that reading is this pass's inference from the atlas correlation and the markers. The basal ganglia cluster
would be the striatal cholinergic interneurons that 37b makes a class of their own (Spearman of the type with atlas
cluster 400: 0.905). The medulla cluster brings PHOX2B (24.7 nCPM in the mean) and ISL1 (45.6), markers of cranial motor
neurons; again HPA does not name it, and this is an inference.

So the type spans two classes ruled under 37b (medial habenula; striatal cholinergic) and a third population the model
has no class for (brainstem cholinergic neurons), and holds none of 37b's two basal forebrain cholinergic classes.

- Option 1: `other_neuron`.
- Option 2: a pooled "cholinergic" class of its own (one column mixing a glutamatergic, a striatal and a medullary
  population).
- Option 3: left out of the pooled classes, the cholinergic classes staying those 37b rules from atlas subclusters.
- A fourth route exists outside this file: HPA publishes the 832 clusters separately
  (`rna_single_nuclei_brain_cluster.tsv.zip`, not fetched), in which the three clusters are three rows. Using it would be
  a new input and its own decision.

### B5. monoaminergic: by its markers this is the histaminergic neurons

HPA calls it "populations that cannot be clearly assigned to one specific monoaminergic subtype". The measured profile is
not ambiguous: HDC 3,163.6 nCPM, with TH 0.7, DBH 0.1, TPH2 2.5, SLC6A3 0.1, and SLC18A2 517.3 and GAD1 346.3; HPA's own
annotation of the smaller cluster is "SN Monoaminergic Inhibitory (GAD1) SLC18A2+ HDC+". Spearman with atlas cluster 432,
which 37b rules as the histaminergic class: 0.986. Siletti's main text does not discuss histaminergic neurons, so the
identification rests on HPA's table and the atlas aggregate, which are one dataset. HDC is the histamine-synthesising
enzyme; that the cells are the tuberomammillary neurons is this pass's reading, not HPA's statement.

- Option 1: it becomes the HPA half (or the whole) of 37b's histaminergic class.
- Option 2: `other_neuron` (which would then carry HDC at 3,163.6).
- Option 3: left out, the class staying atlas cluster 432.

### B6. orexinergic: 37b says the orexin neurons are not a class at cluster resolution

37b: "The orexin neurons are not a class at cluster resolution, being about 9 per cent of one cluster". That was a
statement about the atlas's clusters. HPA's re-clustering has an orexin type: one hypothalamic cluster, "HCRT+ RXF4+",
100 nuclei, HCRT 581.7 nCPM against at most 14.2 in any other type. It is thin: 5,297 of 19,574 gene values are exactly
0, and it carries HDC 54.2 and AVP 100.5. One source; Siletti's main text does not mention orexin.

- Option 1: a class of its own (reopens that sentence of 37b; as the rulings draft records, the drugs acting on orexin
  receptors act on the neurons orexin projects to, so the class would describe the source neurons, not the targets).
- Option 2: `other_neuron` or `excitatory_neuron` (SLC17A6 96.0).
- Option 3: left out.

### B7. neurosecretory: no class in the model

Magnocellular and parvocellular AVP, OXT, CRH and TRH neurons (three hypothalamic clusters, 1,443 nuclei, and one
thalamus-dissection cluster, 204). Spearman with atlas cluster 410 (the cluster the rulings draft names as holding the
vasopressin, oxytocin and orexin neurons): 0.985.

- Option 1: a class of its own.
- Option 2: `other_neuron` (which would then carry AVP at 12,171 and OXT at 4,647 nCPM).
- Option 3: `excitatory_neuron` (SLC17A6 75.2; HPA does not file it there).
- Option 4: left out.

### B8. vglut3 neuron, and what `other_neuron` would hold

"vglut3 neuron" is one pons cluster of 999 nuclei that HPA files under "other neuron". Its profile carries serotonergic
markers: SLC17A8 145.9, TPH2 145.5, FEV 37.8, SLC6A4 18.0, GATA3 125.3; Spearman with the atlas's serotonergic cluster 397
is 0.928, second only to HPA's serotonergic type (0.948). Siletti describes such cells inside cluster 397
("combinatorial expression of ... SLC17A8, GAD1, and GAD2 ... FEV+ cells with little SLC6A4 expression"). The authors' cluster table holds a second such cluster, which this draft did not compare: 396 (1,608 cells; pons 66.2%, midbrain 31.2%; transmitter tag VGLUT3; enriched genes LMX1B, FEV, TPH2, SLC17A8, RLN3, GATA3), beside 397 (tags SER and VGLUT3).

- Option 1: `other_neuron`, as HPA groups it.
- Option 2: with the serotonergic class (B3), as part of the raphe population.
- Option 3: `excitatory_neuron` (a vesicular glutamate transporter, but HPA says it is distinct "from conventional
  excitatory and inhibitory populations").

If question A is answered by transmitter and the specialised types get their own classes, `other_neuron` holds only
"other neuron" (two hippocampal "atypical neuron" clusters, 2,360 nuclei) and, under option 1 here, "vglut3 neuron". It
would no longer be the large subcortical class it was while it held splatter (291,883 cells in the paper's count).
Whether a class of that content is wanted is the owner's.

### B9. schwann cells: a peripheral glial cell, 50 nuclei

HPA: "the principal glial cells of the peripheral nervous system ... also detected in the medulla oblongata samples,
potentially reflecting their presence along cranial nerve roots". The model has no class for peripheral glia, and the
owner's rule of 18 November 2026 is that a pore is added when it sits on a *central* cell class. The profile comes from
50 nuclei (MPZ 4,297.4; 9,367 gene values exactly 0; the smallest non-zero value is 8.9 nCPM).

- Option 1: `oligodendrocyte_lineage` (the myelinating glia; but then MPZ and other peripheral myelin genes read as
  expressed in a central class, at the height of a 50-nucleus profile).
- Option 2: left out of every class, as not a central cell (needs the "unused type" code path).
- Option 3: a peripheral class of its own, which would not count as central.

## 4. The reference cluster type of the dopaminergic step (for the owner's choice; nothing chosen)

`experiments/build_dopaminergic_expression.py` puts atlas cluster 395 on HPA's nCPM scale by a trimmed mean of M values
against HPA's "splatter" type, "the supercluster cluster 395 belongs to". This release has no such type and no type that
is splatter: the atlas's splatter was 92 clusters ("291,883 cells were distributed over 92 clusters", Siletti; 291,833
nuclei and 92 cluster ids counted in `supercluster_splatter.h5ad`) of mixed transmitter, which HPA has distributed over
many types. The trimmed mean assumes "most genes are not differentially expressed between the two profiles, so the
reference should be a related cell population" (`trimmed_mean_scale_factor`).

Measured for each candidate (28 November 2026, pinned table, atlas aggregate): the Spearman correlation of cluster 395
with the type over all 19,580 shared genes, the Spearman of the pooled Splatter supercluster with the type over the 2,000
genes most variable across HPA's types, and the scale factor the script's function computes (cluster-395 counts per
million per nCPM).

| Candidate | What it would mean | 395 vs type | Splatter vs type | Factor |
|---|---|---|---|---|
| dopaminergic | Scaling the atlas's dopaminergic cluster against HPA's own dopaminergic cluster (midbrain c-31, 1,457 nuclei): the same population, so the trimmed mean's assumption holds best. It also makes the atlas column close to a copy of an HPA type, which is question B3: with this type in the file the class could be HPA's type directly, with no scaling step at all | 0.997 | 0.924 | 1.060 |
| brainstem vglut2+ excitatory | The type that most resembles the old reference: the highest correlation with pooled Splatter of the 48, and mostly midbrain (22,988 of 38,168 nuclei). The script's docstring gives cluster 395's atlas name as "DA VGLUT2", so this is the glutamatergic midbrain and hindbrain company 395 kept in the atlas | 0.973 | 0.981 | 1.032 |
| subcortical vglut2+ excitatory | As above but weighted to hypothalamus (25,462) and midbrain (17,653) | 0.974 | 0.975 | 1.016 |
| other inhibitory | The GABAergic share of the old splatter, mostly hypothalamus and basal ganglia; not midbrain | 0.968 | 0.979 | 1.021 |
| midbrain–hindbrain inhibitory neurons | Midbrain neighbours of 395 by region (30,869 midbrain nuclei), of the other transmitter | 0.974 | 0.964 | 1.019 |
| monoaminergic | Shares the vesicular monoamine transporter (SLC18A2 517.3) but is the HDC population of B5, mostly hypothalamic | 0.942 | 0.794 | 1.031 |
| other neuron | The nearest in *name* to a residual type, but its content is two hippocampal "atypical neuron" clusters; not midbrain and not what splatter was | 0.941 | 0.884 | 1.075 |
| (not one of the 48) the mean over the HPA brain classes | The reference `siletti_cluster_classes.py` already uses for cluster 398, "so that every added class is scaled against the same reference". Measured here against the mean over the 48 types as a stand-in, since the classes do not exist until the mapping is ruled | not measured | not measured | 0.924 |

What the numbers say without choosing: among single types the factor ranges from 1.016 to 1.075, so the choice among
them moves every value of the dopaminergic column by at most about 6 per cent; the brain-mean route differs from them by
10 to 16 per cent. The factor against the old "splatter" type cannot be given: the earlier release is not held (decision
9.155). A composite reference rebuilt to resemble splatter (pooling several types) is possible but would be a new
construction, not one of the 48.

## 5. Where the sources contradict or outdate the repository's text

1. `brain_expression_descriptors.py` (module docstring) describes the cluster types as the atlas's ("34 cluster types
   from the adult human brain atlas of Siletti et al. 2023") and says "the grouping follows the atlas's own
   superclusters"; `siletti_cluster_classes.py` says "its 34 cluster types were the atlas's superclusters". Both are
   framed as the earlier release and are true of it only. (On commit: the second was not exact even of the earlier
   release, section 0 item 1; it is corrected in `siletti_cluster_classes.py` in the commit that adds this draft.) For the release decision 9.155 took, HPA says the clusters
   were "clustered and named independently" and only "Some of the supercluster names were kept". Decision 9.155 (1)
   itself speaks of "the 48 cluster types" needing "a cell class each" without saying they are a different kind of
   object from the 34; they are.
2. The same two modules give "SLC6A3 peaked at 0.6 nCPM" and "DBH at most 0.7 nCPM, PHOX2A 0.4" as the reason the
   dopaminergic and noradrenergic classes were added from the atlas, again framed as the earlier release. On this
   release SLC6A3 peaks at 216.8, DBH at 171.5 and PHOX2A at 85.5 nCPM, so that reason no longer holds for this table.
3. Amendment item 37b: "The orexin neurons are not a class at cluster resolution". HPA's release has an "orexinergic"
   type (B6). 37b's sentence is about the atlas's clusters and stays true of them.
4. Amendment item 37b keeps the Purkinje class "on one source". HPA's Purkinje type is not an independent second source
   (same nuclei, 11 of them).
5. `docs/data_sources.md` row 25: "what that type [dopaminergic] means for the dopaminergic class built from the atlas's
   cluster 395 ... is owed". From this pass: it is HPA's own cluster of the same population (Spearman 0.991 over the
   2,000 most variable genes, 0.997 over all genes).
6. `experiments/build_dopaminergic_expression.py`: "Which reference the class is scaled against on that release is not
   chosen, and decision 9.155 does not list it among what it owes." Still so; section 4 gives the options.
7. The pinned address serves a file HPA's data page does not list (section 6).
8. HPA's own pages contradict each other in places (stale supercluster text on two pages; the ETV1 and ZIC1 marker
   attribution of the rhombic lip types; microglia listed as glial cells in the data table and described as macrophage
   lineage on the immune page).

## 6. The pinned file and the file HPA documents

HPA's data page documents the per-type download as `rna_single_nuclei_cell_type.tsv.zip` with a column "Cell type". The
repository pins `rna_single_nuclei_cluster_type.tsv.zip` with a column "Cluster type". Both addresses answered on
28 November 2026:

| Address (proteinatlas.org/download/tsv/) | Bytes | SHA-256 | Zip member dated | On HPA's data page |
|---|---|---|---|---|
| rna_single_nuclei_cluster_type.tsv.zip | 5,254,086 | b24e46d48e12a8c2944cfe3c48191d62b1c93f207cd8f78d6a942d5ed7870edf (the pin, unchanged) | 25 October 2026 | not listed |
| rna_single_nuclei_cell_type.tsv.zip | 5,246,206 | e3b09b5d8feab271eb4e82489f6d20d91ef515295bdbdd6ebb33983a4784be1c | 10 November 2026 | listed |

Same 48 types, same 19,580 genes, 939,840 rows each. 409,812 values differ, nearly all by 0.1 nCPM; only "lymphocytes"
differs in substance (263 values by more than 1 nCPM and more than 10 per cent, e.g. TTR 543.6 against 396.5). Per-type
Spearman between the two files is at least 0.9985. The cluster table and the cluster counts in this draft are from HPA's
page and its `rna_single_nuclei_brain_clusters.tsv` (dated 10 November 2026), so for lymphocytes they may describe the
later build and not the pinned one. Which file the project pins is the owner's; the mapping proposed here is the same
for both, the type names being identical. The later file is saved as `pages/e3b09b5d8feab271.txt`.

## 7. What was not done

- Siletti's methods and supplement (Table S2, the supercluster annotations; the cluster annotation table) were not read by this pass; the re-read of 28 November 2026 read the methods and the authors' cluster annotation table (`data/raw/public_pages/fable_2026-11-28/siletti_reread/report.md`), not the supplement PDF;
  the main text was.
- HPA's per-cluster file (`rna_single_nuclei_brain_cluster.tsv.zip`, 832 clusters) was not fetched; it would let the
  regional clusters of a mixed type (cholinergic, serotonergic, monoaminergic) be read apart.
- The detailed annotations of 243 of the 832 clusters (most non-neuronal ones) are not on the pages read.
- No dataset independent of Siletti's nuclei was consulted for any type. For the types marked "one source", the type's
  definition is HPA's and only HPA states it; a second source on the underlying population (spinal dorsal horn
  neurons, orexin neurons, tuberomammillary neurons, Schwann cells at cranial nerve roots) would be the literature on
  that population, which this pass did not search.
- Whether HPA's licence statement reads the same for this release is another pass's.

## Added 28 November 2026: what the re-read of Siletti et al. 2023 adds for the owner's rulings

A second Fable pass of 28 November 2026 re-read the paper through the Consensus connector, saving the whole reply,
and read the authors' supplementary cluster annotation table in their repository (github.com/linnarsson-lab/
adult-human-brain, `tables/cluster_annotation.xlsx`, commit 2b5aa12; that this file is the paper's Table S2 is the
pass's inference). Its report and saved pages are in `data/raw/public_pages/fable_2026-11-28/siletti_reread/`
(git-ignored). An independent quote check confirmed its quotations and recomputed its counts from the saved table,
and found slips in four of the points below, corrected here and marked "(corrected on commit)". The corrections
the re-read proposed for the text above are made in place. Nothing below is ruled, and no proposed class changes.

- **A second source for what a type is.** The authors' table gives each cluster a supercluster name and
  auto-annotation tags only; there is no description of a supercluster beyond its name. It is the same authors'
  analysis of the same nuclei, so it is a consistency check and not an independent source. The supplement PDF was not
  read, because science.org's robots file disallows the article page; to see Table S2 as the publisher numbers it,
  open https://www.science.org/doi/10.1126/science.add7046 (Supplementary Materials).
- **Question A.** The atlas separated transmitter at cluster level though not at supercluster level. Of the 92
  splatter clusters, 40 carry inhibitory tags only (116,384 cells), 47 a vesicular glutamate transporter tag only
  (113,446), 4 both (59,448) and 1 neither (432). (The table's splatter row also holds cluster 395, tagged "DA VGLUT2";
  corrected on commit.)
- **B1 (msn-like).** The atlas's own eccentric MSN supercluster is mostly outside the striatum by the table (40,144
  cells: amygdala 44.2%, striatal and pallidal region 32.8%); all 14 clusters are tagged GABA and MSN-D1, six also
  MSN-ECC, and CASZ1 is enriched in four of them, clusters 222 to 224 led by basal forebrain and 225 by amygdala
  (corrected on commit: the pass had called the four "mostly striatal").
- **B2 (Purkinje).** The authors' table files cluster 314 in the Miscellaneous supercluster with the tag CB-PURK, 42
  cells, "Medulla: 35.7%, Pons: 33.3%, Cerebellum: 26.2%". About two thirds of the atlas's Purkinje-tagged nuclei (29
  of 42) came from dissections labelled medulla or pons (corrected on commit: the pass had written "three quarters").
  This also bears on item 37b's Purkinje class.
- **B3 (noradrenergic).** The table has no noradrenergic tag; cluster 398 is tagged VGLUT2 (medulla 86.6%). A
  neighbouring cluster, 399 (1,007 cells, medulla 99.3%), has DBH among its enriched genes and is not mentioned
  above. No cluster in the table is a pons cluster with DBH or SLC6A2 enriched, so the table shows no locus coeruleus
  cluster.
- **B4 (cholinergic).** Only clusters 334 (tags CHOL VGLUT1 VGLUT2; thalamus 91.7%; top dissection ETH 62.8%; GNG8,
  GPR151, CHRNB3, POU4F1, SLC5A7) and 400 (CHOL VGLUT3; basal forebrain 54.0%; SLC5A7, LHX8, CHAT, NTRK1, ISL1) carry
  the tag CHOL. The dissection table's notes on ETH say "Dissection likely overlaps adjacent midline thalamic nuclei
  and midbrain (PAG, PTR)", and no row names the habenula, so the table does not itself say "habenula" (corrected on
  commit: the pass had written that the table gives no description for ETH). No medullary cluster carries the tag.
- **B5 (monoaminergic).** Cluster 432 is tagged HDC alone: 2,555 cells, hypothalamus 79.8% and midbrain 19.6% (the
  SN dissection 19.6%), HDC its first enriched gene. The HDC tag itself is not specific: it sits on eight other
  clusters, including PMCH and GHRH ones.
- **B6 and B7.** Cluster 410 (2,511 cells, hypothalamus 82.0%) has AVP, OXT, HCRT, SIM1, OTP and TRH as its first
  enriched genes and is the only cluster with the neuropeptide tag HCRT, which agrees with 37b's sentence that the
  orexin neurons are part of one atlas cluster.
- **B8 (vglut3 neuron).** The atlas has a cluster that the measurements above did not compare: 396 (1,608 cells; tag
  VGLUT3; pons 66.2%, midbrain 31.2%; enriched genes LMX1B, FEV, TPH2, SLC17A8, RLN3, GATA3, SLC6A4). Only 397 was
  measured.
- **B9 (Schwann cells).** No cluster in the table has MPZ enriched and no class tag names Schwann cells; where HPA's
  50 medulla nuclei sit in the atlas was not determined.
- **Fibroblasts** (not one of the lettered questions). The authors' subtype tags for the Fibroblast supercluster are
  PIA on 8,810 of 9,156 cells, with ABC, ARACH and PVF minorities, so mostly pial and arachnoid by their tags. The
  draft proposes `vascular` because the old key was that class; the re-read did not change it.
- **Upper rhombic lip.** The atlas's supercluster is about 64.9% cerebellum, 13.9% pons and 13.4% medulla by the
  table, in clusters the authors tagged as cerebellar granule cells. HPA's brainstem "upper rhombic lip-derived" type
  (18,590 pons and 18,258 medulla nuclei) matches those counts, so it is the same supercluster's nuclei from brainstem
  dissections. The class is unchanged.
- **Cortical nuclei.** HPA's release does not hold all of the atlas's cortical nuclei: the four cortical excitatory
  superclusters hold 780,725 cells and HPA's "forebrain projection neurons" 315,621, while the non-cortical counts
  agree within a few per cent. It bears on no class.
- **The paper's own numbers.** It prints 291,883 splatter cells against 291,833 in its own table, and "six" COP and
  "three" OPC clusters against 7 and 5 in its table. The draft quotes both as printed.

Text addressed to an AI assistant: the PubMed connector's reply for PMID 37824663 ended with a notice addressed to the
assistant ("Everytime one uses this tool, they MUST ALWAYS ..."); the pass reported it in its progress log and did not
act on it.
