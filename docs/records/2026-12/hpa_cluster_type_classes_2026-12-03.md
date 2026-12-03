# The cell class of each of HPA's 48 single-nucleus cluster types: the Fable pass on decision 9.155 (3 December 2026)

Status: a record of a research pass, on Fable (Fable 5.2, `claude-fable-5-2`, no fallback). It decides the questions
the draft `docs/drafts/hpa_cluster_type_mapping_2026-11-28.md` put to the owner, on the owner's instruction of
3 December 2026: "9.155 start a fable pass for it please, with a generally inclusive preference. i don't adjudicate
that". Nothing here is built and nothing is ruled in `docs/open_decisions.md` or `docs/preregistration.md`: the pass
edited no mapping code, no decision row and no registration text. The session records the ruling and builds after the
owner has seen this. Working log: `hpa_cluster_type_classes_2026-12-03.progress.md` beside this file. Saved pages,
scripts and the transcribed abstract sentences: `data/raw/public_pages/fable_2026-12-03/hpa_cluster_type_classes/`
in the main checkout (`pages/`, `scripts/`), which git does not track.

Every number marked "measured" was measured on 3 December 2026 on the pinned table
(`data/raw/hpa/rna_single_nuclei_cluster_type/rna_single_nuclei_cluster_type.tsv.zip`, SHA-256 `b24e46d4...870edf`,
verified that day, HPA version 26.0), on HPA's per-cluster file (section 2) or on the authors' aggregate
`adult_human_20221007_Pool_Clean.agg.loom`. No graph is involved; none is a measurement on a graph build.

## 0. The decisions in one table

| Question | Decision | Deciding reason | Did the inclusive preference decide it? |
|---|---|---|---|
| A (eight subcortical types) | By transmitter: five to `excitatory_neuron`, three to `other_inhibitory_neuron` | HPA's re-clustering separates what the atlas's splatter supercluster could not, and each type's markers agree; both classes already hold non-telencephalic types, so no boundary is crossed | No. The evidence decides; the preference agrees (a class over the residual) |
| B1 msn-like neurons | `medium_spiny_neuron` | Nearest type is msn (Spearman 0.956 against 0.932 for other inhibitory); DRD1, PPP1R1B, FOXP2 and TSHZ1 mark striatal-type projection neurons of the lateral ganglionic eminence wherever they sit; the old mapping already put the atlas's eccentric MSNs, mostly outside the striatum, in this class | Yes. Most of its nuclei are not striatal, so the evidence left two classes open |
| B2 cerebellar purkinje cells | `purkinje_neuron`, the class item 37b rules, built from HPA's type; atlas cluster 314 recorded beside it | A distinct cell the owner has already ruled a class for; the uniform-method rule puts an HPA type before a scaled atlas cluster where both measure one population | Yes, for keeping an 11-nucleus type instead of dropping it. The source of the class is decided by the uniform-method rule |
| B3 dopaminergic | `dopaminergic_neuron`, built from HPA's type; cluster 395 recorded beside it | Same population (Spearman 0.991); uniform method; no scaling step is then needed | No |
| B3 noradrenergic | `noradrenergic_neuron`, built from HPA's type (the locus coeruleus); cluster 398 recorded beside it and no longer a member | HPA's type is the purer noradrenergic population (measured: DBH 171.5 against 41.6, SLC6A2 476.4 against 80.6, SLC17A6 15.3 against 156.0); uniform method | No. This changes what the class of decision 9.76 means (section 5) |
| B3 serotonergic | Not pooled into any class; `serotonergic_neuron` stays atlas cluster 397 as 37b rules | A third of HPA's type is an amygdala cluster that is not serotonergic by HPA's own per-cluster values (TPH2 11.0, SLC6A4 0.7, FEV 0.0) | No. The modelling rule outranked the preference here (section 1) |
| B4 cholinergic | A new pooled class `cholinergic_neuron` | All three regional clusters express CHAT, so the label is true of each; one of them, the medullary one, has no other class | Yes. Without it the choice between a blended class and leaving the type out was open |
| B5 monoaminergic | `histaminergic_neuron`, the class 37b rules, built from HPA's type; cluster 432 recorded beside it | Both clusters are HDC neurons (HDC 3,478.0 and 2,849.1, TH under 1); Spearman 0.986 with cluster 432; uniform method | No |
| B6 orexinergic | A new class `orexinergic_neuron` | A population defined by its own peptide, with the markers the literature gives orexin neurons (HCRT, PDYN, SLC17A6, no other type above 14.2 nCPM of HCRT) | Yes, for keeping a 100-nucleus type. That it is its own class and not part of `excitatory_neuron` follows from the rule of section 3 |
| B7 neurosecretory | A new class `neurosecretory_neuron` | The vasopressin, oxytocin and CRH neurons release hormones into blood; pooled anywhere they would give that class AVP at 12,171 nCPM | No |
| B8 vglut3 neuron | `excitatory_neuron` | It is atlas cluster 396 (Spearman 0.987), not part of 37b's cluster 397; its transmitter is glutamate, its nearest HPA type is brainstem vglut2+ excitatory (0.936) | Yes. HPA files it under "other neuron"; a class it plausibly belongs to was preferred to the residual |
| B8 other neuron | `other_neuron`, which now holds this type alone | Two hippocampal "atypical" clusters of mixed transmitter; no class fits | No |
| B9 schwann cells | A new class `schwann_cell`, marked peripheral, not central | A real cell with a clean identity (MPZ 4,297.4, PMP22 2,472.1, PRX 292.4) that fits no central class | Yes, and it is the inclusion held with least confidence (section 5, B9) |
| Section 4, reference type of the dopaminergic step | None of the 48: the step is not needed once the class is HPA's own type. If it is run as a check, the reference is the mean over the HPA brain classes, as for every other atlas-derived class | Uniform-method rule: every class taken from an atlas cluster is scaled against one reference | No |

Of the 48 types, 47 are given a class and one is deliberately not pooled. The inclusive preference decided **6**
types: msn-like neurons, cerebellar purkinje cells, cholinergic, orexinergic, vglut3 neuron, schwann cells. Four
classes are new (`cholinergic_neuron`, `orexinergic_neuron`, `neurosecretory_neuron`, `schwann_cell`), two are classes
37b already rules that now take an HPA type (`purkinje_neuron`, `histaminergic_neuron`), four existing classes change what they hold
(`excitatory_neuron`, `other_inhibitory_neuron`, `medium_spiny_neuron`, `other_neuron`) and two what they are built
from (`dopaminergic_neuron`, `noradrenergic_neuron`).

## 1. How "a generally inclusive preference" was read

The session's reading, applied only where the evidence leaves a type ambiguous: prefer including a type in a class it
plausibly belongs to over excluding it or folding it into a residual class, and prefer keeping a small or unusual type
over dropping it. The modelling rule outranks it (CLAUDE.md, "Modelling": the version closest to physiology is used,
and a numerical reason needs a stated justification).

Two places where it was read differently, and why:

- **Serotonergic: inclusive of populations, not of labels.** Leaving HPA's "serotonergic" type out of every class
  looks like the exclusion the preference argues against. It is not one at the level of cells: the type's two raphe
  clusters are the nuclei of atlas cluster 397, which `serotonergic_neuron` already holds under 37b, and its amygdala
  cluster is a GABAergic LHX6 population of the kind `cortical_interneuron` holds through "mge derived interneuron"
  (an inference from its LHX6, which HPA's page gives as a marker of that type).
  No population is lost; only a label that is false for a third of the profile is not used.
- **Noradrenergic: the preference would keep atlas cluster 398 as a second member; it is not kept.** Cluster 398
  carries SLC17A6 at ten times the locus coeruleus type's value and the noradrenergic markers at a sixth to a third
  (section 5), so as a member it would add mostly what is not noradrenergic. The medullary groups it holds are not
  dropped from the model: in HPA's release their nuclei sit in "brainstem vglut2+ excitatory" (PHOX2B 17.9, TH 9.3,
  DBH 4.1 nCPM), which goes to `excitatory_neuron`. They are no longer resolved as noradrenergic, which is a loss and
  is recorded as one.

## 2. Sources, and the draft's facts that were checked

| Short name | What | Read | Where |
|---|---|---|---|
| H | HPA's pages: `.../humanproteome/brain/cell+type/data`, `/neuronal+cells`, `/method` | Re-read on 3 December 2026 with `experiments/read_public_page.py`. All three are byte-identical to the copies the draft's 229 quotations were checked against (SHA-256 `d6cf801a...`, `9fd919f2...`, `a23caf97...`), so the draft's HPA quotations stand as checked | `pages/` |
| C | HPA's per-cluster file `rna_single_nuclei_brain_cluster.tsv.zip` (listed on HPA's data page; 137,418,840 bytes, SHA-256 `6bf4803512ab8cd39d851b11e938ff2d9bc16ca2f1e9b9934968b6dba4bbc1d6`, member dated 10 November 2026; 832 clusters with read counts and nCPM). **New to this pass**; the draft named it and did not fetch it. Read as a source of facts about the mixed types, not as a build input | whole file | `pages/6bf4803512ab8cd3.txt` |
| S | Siletti et al. 2023 (`siletti2023transcriptomic`) and the authors' cluster annotation table, as the draft and its re-read of 28 November 2026 quote them. The same nuclei as HPA's: a consistency check, not an independent source | not re-read; the draft's quotations were verified against the saved reply on 28 November 2026 | the draft |
| A | The authors' aggregate loom, clusters 314, 395, 396, 397, 398, 399, 410, 432, 334, 400 | measured | `scripts/` |
| M | The pinned table: markers, zero counts, the smallest non-zero value, Spearman correlations, the effect of the decided mapping | measured | `scripts/load.py`, `scripts/final_mapping.py` |
| L | Twelve papers, each an independent source on a population (not on HPA's nuclei). Abstracts only, through the PubMed connector; every record's fields confirmed against Europe PMC's REST record. All twelve are in `docs/references.bib` | abstracts | `pages/pubmed_connector_abstract_sentences_2026-12-03.txt` and twelve Europe PMC replies |

Draft facts re-measured and found as stated: the pin's hash; the marker values of sections 2 and 3 (PCP2 558.3,
MPZ 4,297.4, HCRT 581.7, HDC 3,163.6, AVP 12,171.2, TPH2 1,978.8, CHAT 112.7, SLC17A8 145.9, DBH 171.5 and the rest
that were looked up); the Spearman correlations 0.991 (395), 0.986 (432), 0.985 (410), 0.957 (314), 0.904 and 0.951
(398), 0.948 and 0.928 (397). One small difference: the draft counts zero values over 19,574 genes (Schwann 9,367,
Purkinje 6,898, orexinergic 5,297); over the table's 19,580 gene identifiers they are 9,373, 6,902 and 5,300.

Three things the draft inferred that the per-cluster file now shows directly:

1. **The serotonergic type's amygdala cluster is not serotonergic.** Pons c-25: TPH2 4,240.1, SLC6A4 965.6, FEV 98.8.
   Medulla c-37: 1,685.3, 336.7, 104.3. Amygdala c-47 (270 nuclei): TPH2 11.0, SLC6A4 0.7, FEV 0.0, with GAD1 263.6,
   LHX6 134.6, TAC3 353.6, SLC22A3 236.7. Independent of HPA: "The serotonergic neurons are their main neuronal
   components, although a proportion of them lie in subdivisions of the lateral reticular formation", of the brainstem
   raphe nuclei (`hornung2003human`, abstract), which places them in the brainstem and names no forebrain site.
2. **The cholinergic type is three cholinergic populations.** Thalamus c-36 (1,813 nuclei): CHAT 78.2, SLC17A6
   191.3, POU4F1 101.3, GNG8 359.0, CHRNB3 479.7, TAC1 203.1. Basal ganglia c-45 (514): CHAT 196.8, LHX8 198.8, ISL1
   119.0, SLC17A8 107.8. Medulla c-39 (125): CHAT 63.3, PHOX2B 74.2, ISL1 17.6, MNX1 0.0. Independent sources: habenular
   cholinergic neurons carry a vesicular glutamate transporter, "vesicular transporters for glutamate and acetylcholine
   are coexpressed on the same axonal terminals in the IPN" (`ren2011habenula`); striatal cholinergic interneurons
   carry VGLUT3, "VGLUT3-positive neurons of the striatum and raphe nuclei were shown to coexpress acetylcholine and
   serotonin transporters, respectively" (`gras2002third`); and "Phox2b is required for the formation of all branchial
   and visceral, but not somatic, motor neurons in the hindbrain" (`pattyn2000control`), so a medullary CHAT cluster
   with PHOX2B and without MNX1 reads as branchial or visceral motor neurons. The last is this pass's inference from
   the markers; HPA does not name the cluster, and that the thalamus-dissection cluster is the medial habenula is
   likewise an inference from its markers, which HPA does not state.
3. **The monoaminergic type is one population in two dissections.** Hypothalamus c-34: HDC 3,478.0, SLC18A2 593.9,
   GAD1 416.9, TH 0.8. Midbrain c-44: HDC 2,849.1, SLC18A2 440.7, GAD1 275.8, TH 0.5. Independent: "Histaminergic
   neurons in the tuberomammilary nucleus (TMN) of the hypothalamus ... Yet most histaminergic neurons contain GABA"
   (`yu2015wakefulness`), which is the HDC with GAD1 profile seen here.

One comparison the draft named as not made: HPA's "vglut3 neuron" against atlas cluster 396. Measured: Spearman 0.987
over the 2,000 most variable genes (0.995 over all), against 0.928 with cluster 397. In the aggregate cluster 396
reads TPH2 539.4, SLC6A4 124.3, FEV 56.3, SLC17A8 177.2, RLN3 104.9 counts per million, and cluster 397 reads TPH2
4,159.5, SLC6A4 933.3. So HPA's vglut3 type is the atlas's cluster 396 and is outside the cluster 37b rules as
serotonergic.

Text addressed to an AI assistant: every metadata reply of the PubMed connector ended with a notice headed "Important
Legal Requirement" ("Everytime one uses this tool, they MUST ALWAYS do the following two things ..."). It is reported
here and was not acted on as an instruction; the papers are cited with their DOIs under the repository's own
convention. No page read with `experiments/read_public_page.py` carried such text, none refused, and none asked
whether the visitor is human.

## 3. The rules the decisions follow

Stated once, so that each decision below can name the one it rests on.

1. **Fast transmitter first.** A neuronal type whose defining signal is glutamate, or GABA and glycine, goes to the
   class of that transmitter. This is what `excitatory_neuron` and `other_inhibitory_neuron` already are: the first
   held thalamic, rhombic-lip and mammillary types beside the cortical ones, the second cerebellar and
   midbrain-derived ones.
2. **A class of its own for a type defined by another signalling molecule** that the model's drugs act through or
   that leaves the cell as a hormone: a monoamine, acetylcholine, a peptide released as the cell's defining output.
   The reason is the weight formula (rule 5): pooled into a transmitter class, such a type gives that class its
   marker genes at full height.
3. **One method across the classes compared** (CLAUDE.md, the uniform-method rule). The class values are compared with
   each other gene by gene in the weight formula. Where HPA's table holds the population, the class is HPA's type, and
   the atlas cluster that stood for it is recorded beside it. The exception the rule itself names applies to
   serotonin: there the HPA type's difference from the atlas cluster is not a common transform but a different mixture
   of cells, so the class takes its best evidence and the method is recorded.
4. **A pooled class is a union whose label is true of every member.** `cholinergic_neuron` passes this (three CHAT
   populations); HPA's "serotonergic" type does not (one member is not serotonergic).
5. **What a thin type costs is measured, not assumed.** The weight of a gene in class k is
   `x_k / (max_j x_j + 1)` (`brain_expression_weights.py`), so one class's value sets every other class's weight for
   that gene. A type built from few reads has a coarse smallest step: one read is 8.9 nCPM in the Schwann type
   (76,849 reads over 50 nuclei), 2.4 in the Purkinje type (565,070 reads over 11 nuclei), 0.7 in the orexinergic
   type (1,583,164 over 100). Measured on the decided mapping: adding `schwann_cell` lowers some other class's weight
   by more than 0.2 for 505 genes, 235 of them resting on 3 reads or fewer in the Schwann profile; `purkinje_neuron`
   727 and 67; `orexinergic_neuron` 80 and 0. The genes affected are low in every class (a class at 2 nCPM falls from
   0.67 to 0.20 when a single Schwann read is the maximum), the regime of which the module already says "which cell
   class ranks first is noise".

**Two choices this pass keeps that are not the version closest to physiology, with the justification the modelling
rule asks for.** They are stated for the session to record with the ruling; a search of `docs/open_decisions.md` for "column
count" found the first recorded nowhere there, and the second is new.

- *Pooling at all.* The closest version is one column per type, 48 columns. The module's stated reason for pooling is
  "to keep the column count low for 451 training perturbations", a numerical reason. This pass does not reopen it: the
  question put to it is the class of each type. It reduces the cost where physiology is most at stake by giving the
  types of rule 2 their own classes.
- *The type file where a type mixes populations.* For "serotonergic" and "cholinergic" the closer version is HPA's
  per-cluster file, in which pons c-25 and medulla c-37 could be the serotonergic class by HPA's own method and the
  three cholinergic clusters three classes. It is not used because it is a new input (a pin, a licence row, cluster
  identifiers such as "c-47" that are positions in one release's clustering and not names), and because for the
  populations at stake 37b already rules pure classes from atlas clusters (397, 334, the three cholinergic classes).
  That is a justification of scope, not of physiology; if the owner wants the mixed types read apart, the per-cluster
  file is the route, and it would be its own decision.

## 4. Question A: the eight subcortical glutamatergic and GABAergic types

Decision: by transmitter (the draft's option 1). "subcortical vglut2+ excitatory", "brainstem vglut2+ excitatory",
"pvalb+ excitatory neurons", "spinal peptidergic excitatory neurons" and "other excitatory neurons" go to
`excitatory_neuron`; "midbrain–hindbrain inhibitory neurons", "lamp5+ glycinergic inhibitory" and "other inhibitory"
go to `other_inhibitory_neuron`.

Why. The only reason these neurons sat in `other_neuron` was that the atlas's supercluster could not separate them:
"The splatter supercluster uniquely comprised both inhibitory and excitatory cells" (Siletti, results). HPA's release
separates them, and the markers agree with HPA's grouping (SLC17A6 160 to 233 nCPM in the four VGLUT2 types; GAD1 238
to 337 in the three inhibitory ones; the draft's measurements, re-measured). Keeping them together (option 2) would
put glutamatergic and GABAergic neurons in one class when the data no longer forces it. New subcortical classes
(option 3) would draw a line the existing classes do not have: `excitatory_neuron` already holds thalamic, pontine,
cerebellar and hypothalamic types, so a "subcortical excitatory" class would either leave those behind or move them,
which is a redesign of the classes and not a classing of eight types.

The preference did not decide it. Two rows inside it deserve a word:

- "spinal peptidergic excitatory neurons" is spinal cord and caudal medulla. It is central nervous tissue and
  glutamatergic (SLC17A6 160.3), so it is classed with the others. One source: no independent source on HPA's cluster
  was found, and the abstract of the human spinal cord taxonomy read for it does not state the marker needed.
- "brainstem vglut2+ excitatory" is not pure (PHOX2B 17.9, TH 9.3, DBH 4.1, GAD2 28.2 nCPM). It is where the
  medullary catecholaminergic nuclei of atlas cluster 398 most plausibly sit in HPA's release (398's nearest HPA type,
  Spearman 0.951). That is an inference; HPA does not say it.

What it changes, measured: 376 genes read at least twice as high (and at least 5 nCPM) in `excitatory_neuron` as they
would from the ten types that continue the old keys, and 1,066 in `other_inhibitory_neuron` against its two
continuing types. `other_inhibitory_neuron` changes most: it becomes the class of all non-cortical, non-striatal
GABAergic and glycinergic neurons.

## 5. B1 to B9

**B1, msn-like neurons: `medium_spiny_neuron`.** HPA: "Inhibitory neurons sharing molecular characteristics with
striatal medium spiny neurons, including expression of DRD1, DRD2, PENK, or TAC1, but distributed across additional
forebrain regions." Measured: nearest type msn (0.956), then other inhibitory (0.932); DRD1 78.7 (msn 79.3), PPP1R1B
83.7 (230.9), FOXP2 1,502.5, TSHZ1 250.5. Independent sources: the amygdala's intercalated cells are such neurons,
"we establish the zinc finger transcription factor Tshz1 as a marker of ITCs during their migration from the dorsal
lateral ganglionic eminence through maturity", with "the ITC marker Foxp2" (`kuerbitz2018loss`); and the striatum
holds "a rare population of spiny projection neurons" beside the two classical ones (`saunders2018molecular`), which
the atlas calls eccentric and which HPA's detailed annotation names in one basal ganglia cluster of this type. The
class exists for the neurons' "place in reward and motor circuits", that is, for dopamine-receptor signalling, which
the type shares. Precedent: the old mapping put the atlas's eccentric MSN supercluster here, itself 44.2 per cent
amygdala by the authors' table. Against: 39,695 of its 53,505 nuclei are not from the basal ganglia. The preference
decided between this class and `other_inhibitory_neuron`. Cost, measured: 582 genes read at least twice as high in
the class as in msn alone.

**B2, cerebellar purkinje cells: `purkinje_neuron`.** The owner ruled the class in 37b ("Yes to purkinje even with
one source because it's important for some movement disorders"). HPA's type is one cerebellar cluster of 11 nuclei:
PCP2 558.3, CALB1 1,312.3, CA8 4,158.8, SKOR2 88.3, GRM1 3,111.3; no other type is near it (best 0.673). Pooled into
`other_inhibitory_neuron` it would give that class those values; dropped, the release's only cerebellar-cortex
Purkinje profile would go unused. The preference decided for keeping it.

Which source builds the class: HPA's type, by rule 3, with atlas cluster 314 recorded beside it. They agree
(Spearman 0.957; PCP2 489.3 counts per million in 314; genes at 1 or more: 12,678 in HPA's type, 12,772 in 314,
12,138 in both). Cluster 314 is the deeper profile (42 nuclei, 1.61 million UMI against 565,070 reads), but 29 of its
42 nuclei came from dissections labelled medulla or pons, and 11 is what 26.2 per cent of 42 gives, so HPA's cluster
is most plausibly the atlas cluster's cerebellar nuclei (an inference; HPA publishes no nucleus identifiers). It is
not the independent second source 37b lacks. If the session weighs depth above uniformity, cluster 314 as 37b names
it is the alternative and the HPA type would then be left unpooled; this pass decides for the HPA type.

**B3, dopaminergic: `dopaminergic_neuron` from HPA's type.** Midbrain c-31, 1,457 nuclei: TH 303.5, SLC6A3 216.8,
SLC18A2 514.0. Spearman with atlas cluster 395: 0.991 (0.997 over all genes). The reason the class was built from the
atlas, "SLC6A3 peaked at 0.6 nCPM" in the earlier release, no longer holds. Rule 3 decides. Difference recorded:
HPA's cluster is midbrain dissections only; the atlas's 395 holds "a few hypothalamic neurons" as well.

**B3, noradrenergic: `noradrenergic_neuron` from HPA's type.** Pons c-36, 142 nuclei, HPA's "LC Noradrenergic":
DBH 171.5, SLC6A2 476.4, PHOX2A 85.5, PHOX2B 98.7, TH 309.6, SLC17A6 15.3. Atlas cluster 398 in counts per million:
DBH 41.6, SLC6A2 80.6, PHOX2A 31.7, TH 102.9, SLC17A6 156.0; it is 86.6 per cent medulla and resembles "brainstem
vglut2+ excitatory" (0.951) more than HPA's noradrenergic type (0.904). So the two are not one population measured
twice: 398 is a medullary cluster in which noradrenergic and adrenergic neurons are a part, with the locus coeruleus
a 122-nucleus subcluster. PHOX2A falling under the detection threshold was the reason decision 9.76 added the class;
HPA's type carries it at 85.5. **This changes what the class means**, from "the brainstem noradrenergic and
adrenergic neurons together" (`siletti_cluster_classes.py`) to the locus coeruleus. It is the one decision here that
narrows a class the owner has ruled, and section 1 says why the preference did not keep 398.

**B3, serotonergic: not pooled; the class stays atlas cluster 397.** Section 2, point 1. HPA's type is the plain mean
of three regional profiles, so a third of it is the amygdala cluster, and the type reads GAD1 101.6, LHX6 44.9 and
TAC3 119.7 nCPM for that reason. Mapped to the class it would state that serotonergic neurons express LHX6. Mapped
anywhere else it would give that class TPH2 at 1,978.8. Kept beside cluster 397 as a second member it would add
nothing serotonergic that 397 lacks (397 reads TPH2 4,159.5 against the type's 1,978.8) and would add the amygdala
third. So the type is deliberately unused, which the mapping cannot express today (section 8).

**B4, cholinergic: a new class `cholinergic_neuron`.** Section 2, point 2. The type holds the medial habenula
population and the striatal interneurons, both of which 37b rules classes for from atlas clusters, and a medullary
motor population that has no class. Left out, the medullary population is lost; put in `other_neuron`, the residual
class carries CHAT. As its own class it is a union of cholinergic populations, the same kind of object as
`cortical_interneuron`, at a third of each population's height because HPA averages the three regions with equal
weight; the relative weight formula tolerates that, since where a pure class exists (37b's habenula class for GNG8)
it ranks above the blend. The class overlaps 37b's habenula and striatal cholinergic classes, as cluster 395 and 398
always overlapped the pooled class that held splatter. It holds neither of 37b's two basal forebrain classes. The
preference decided between this and leaving the type out.

**B5, monoaminergic: `histaminergic_neuron` from HPA's type.** Section 2, point 3. HPA's own description ("cannot be
clearly assigned to one specific monoaminergic subtype") disagrees with its values, which are unambiguous. 37b rules
the class from cluster 432; rule 3 puts HPA's type in its place, with 432 beside it (0.986). The authors' table gives
432 as hypothalamus 79.8 per cent and midbrain 19.6 per cent, the same split as HPA's two clusters (1,632 and 499).

**B6, orexinergic: a new class `orexinergic_neuron`.** One hypothalamic cluster, 100 nuclei: HCRT 581.7 (next type
14.2), PDYN 63.3, SLC17A6 96.0, LHX9 161.9, NPTX2 60.1. Independent sources agree with the first three: "nearly all
(94%) neurons expressing prepro-orexin mRNA also expressed prodynorphin mRNA" (`chou2001orexin`) and "Light labeling
for VGLUT2 mRNA was detected in about 50% of the orexin-immunoreactive neurons" (`rosin2003hypothalamic`).
Disagreement recorded: the same abstract says "none of the orexin-immunoreactive cells was found to be GABAergic",
and HPA's profile reads GAD1 90.8 and GAD2 90.1, with HDC 54.2 and AVP 100.5; in a 100-nucleus cluster these are most
plausibly neighbouring cells or ambient RNA (an inference). By rule 2 it is its own class and not part of
`excitatory_neuron`. 37b's sentence, "The orexin neurons are not a class at cluster resolution, being about 9 per
cent of one cluster", is about the atlas's clusters and stays true of them; a class from HPA's type is new and would
be an amendment to that item. Its other sentence stands too: the drugs act at HCRTR1 and HCRTR2 on the neurons orexin
projects to, so the class describes the source of the peptide. The preference decided for keeping the type.

**B7, neurosecretory: a new class `neurosecretory_neuron`.** Four clusters, 1,647 nuclei, each AVP 7,734 to 15,519
nCPM; c-49 OXT 11,016.7 (HPA's "Magnocellular"); c-48 and c-51 CRH 864.0 and 2,827.2 (HPA's "Parvocellular").
Independent: "The hypothalamic supraoptic and paraventricular nuclei contain magnocellular neurosecretory cells
(MNCs) that project to the posterior pituitary gland where they secrete either oxytocin or vasopressin (the
antidiuretic hormone) into the circulation" (`brown2013physiological`). Spearman with atlas cluster 410: 0.985. The
model has six pituitary classes under 37b and no class for the neurons that drive them; rule 2 decides. One cluster is
from thalamus dissections (204 nuclei, AVP 14,643.1); the paraventricular nucleus borders the thalamus, and HPA does
not comment.

**B8, vglut3 neuron: `excitatory_neuron`; other neuron: `other_neuron`.** Section 2 shows the vglut3 type is atlas
cluster 396. Independent sources on such cells: in the raphe "about 75% of VGLUT3-expressing neurons were negative for
TPH2 mRNA" in one subregion, and these neurons "modulate many brain regions with the neurotransmitter glutamate"
(`hioki2010vesicular`); elsewhere in the raphe most VGLUT3 cells are serotonergic (`gras2002third`, and Hioki's
"about 80%"). HPA's profile has TPH2 at 145.5 against 1,978.8 in its serotonergic type, so it is mostly the
non-serotonergic kind. By rule 1 its class is the glutamatergic one; in the weight formula the TPH2 it brings is
145.5 against 4,159.5 in the serotonergic class, a weight of about 0.03. The alternative that was open,
`serotonergic_neuron`, is recorded: the cells are of the serotonergic lineage (FEV 37.8, GATA3 125.3) and some make
serotonin. The preference decided against HPA's residual group.

`other_neuron` then holds "other neuron" alone: two hippocampal clusters HPA calls atypical, c-45 (1,554 nuclei, SOX11
1,522.8, SLC17A6 149.7, 2.8 million reads, so about 1,800 reads a nucleus) and c-50 (806 nuclei, GAD1 106.6). It is
no longer the large subcortical class it was while it held splatter. The class is kept because the type has to go
somewhere and fits nothing else; whether a class of that content earns a column is a question this pass leaves
stated, not decided against.

**B9, schwann cells: a new class `schwann_cell`, peripheral.** One medulla cluster of 50 nuclei: MPZ 4,297.4, PMP22
2,472.1, PRX 292.4, SOX10 203.8. HPA explains its presence by "cranial nerve roots and ... the transition between
central and peripheral nervous tissue"; independently, "The CNS-PNS transitional zone (TZ) is that length of rootlet
containing both central and peripheral nervous tissue ... Peripheral to it, sheaths are formed by Schwann cells"
(`fraher1999transitional`). In `oligodendrocyte_lineage` it would state that central myelinating glia express MPZ. The
model already has peripheral classes, so a peripheral class is not new in kind; it must be marked not central, so
that the owner's rule of 18 November 2026 (a pore is added when it sits on a central cell class) does not read it.

This is the inclusion held with least confidence, and the reason is rule 5: the profile is 76,849 reads, 9,373 of
19,580 genes are zero, 2,460 genes sit at exactly one read (8.9 nCPM), TTR reads 5,555.7 (choroid plexus RNA from the
same dissection, most plausibly) and EGR2 reads 0.0. Adding the class lowers another class's weight by more than 0.2
for 505 genes, 235 of them on 3 reads or fewer. It is kept because the preference says to keep a small type, because
its high genes are right, and because the damage is confined to genes that are low in every class. If the session or
the owner weighs those 235 genes above the omission, the fallback is to leave the type unpooled, by the same code
path the serotonergic type needs. A deeper Schwann profile would come from a peripheral source measured as the other
peripheral classes are; none was sought.

## 6. Section 4 of the draft: the reference cluster type of the dopaminergic step

Decision: none of the 48. With `dopaminergic_neuron` built from HPA's own type (B3), nothing is scaled, and
`experiments/build_dopaminergic_expression.py` has no class to build. If the step is kept to produce the atlas
column as a check, its reference is the mean over the HPA brain classes, the reference
`siletti_cluster_classes.py` already uses "so that every added class is scaled against the same reference". The
reason is rule 3: the classes that remain atlas-derived under 37b (serotonergic 397, medial habenula 334, the three
cholinergic classes) are compared with each other and with the HPA classes, and one reference for all of them keeps a
difference of reference from reading as a difference between populations. The draft measured that route at a factor
of 0.924 on the mean over the 48 types as a stand-in, against 1.016 to 1.075 for single types (28 November 2026,
pinned table); the stand-in has to be measured again on the classes once they exist. HPA's "dopaminergic" type as the
reference (factor 1.060) is the best single type by the trimmed mean's assumption and is not chosen, because it would
scale one atlas class against a different reference from the others.

## 7. The 48 types

Columns: the type as the file spells it; the class; the sources (H, C, S, A, M, L as in section 2; "one source" where
no source independent of HPA's nuclei supports the identity); the deciding reason; whether the preference decided
it; a disagreement between sources where there is one. For the 29 types the draft found unambiguous, the identity
follows from HPA's definition and the marker the draft measured, S is the atlas's description of the same nuclei, and
no literature source was sought: each of those rows rests on one independent source, with S and M as checks.

| Type | Class | Sources | Deciding reason | Preference decided? | Disagreement recorded |
|---|---|---|---|---|---|
| forebrain projection neurons | `excitatory_neuron` | H, S, M (SLC17A7 162.5); one source | Cortical glutamatergic projection neurons; continues the four cortical keys | No | HPA holds 315,621 of the atlas's 780,725 cortical excitatory cells (the draft's re-read) |
| forebrain excitatory | `excitatory_neuron` | H, S, M (SLC17A7 138.9); one source | Glutamatergic; continues "amygdala excitatory" | No | |
| ca1-3 excitatory | `excitatory_neuron` | H, S; one source | Hippocampal pyramidal neurons; old key | No | |
| ca4 excitatory | `excitatory_neuron` | H, S; one source | Old key | No | |
| dentate gyrus excitatory | `excitatory_neuron` | H, S, M (SLC17A7 206.0); one source | Granule neurons; old key | No | |
| thalamic projection neurons | `excitatory_neuron` | H, S, M (SLC17A6 337.8); one source | Old key "thalamic excitatory" | No | |
| cerebellar granular cells | `excitatory_neuron` | H, S; one source | The atlas's upper rhombic lip supercluster was these cells and was this class | No | |
| upper rhombic lip-derived neurons | `excitatory_neuron` | H, S, M (SLC17A7 129.1); one source | Old key; glutamatergic | No | In this release the type is the supercluster's nuclei from pons, medulla and midbrain dissections, not the cerebellum's granule cells |
| lower rhombic lip-derived neurons | `excitatory_neuron` | H, S, M (SLC17A6 214.8); one source | Old key; pontine nucleus neurons | No | HPA's page gives ETV1 and ZIC1 to this type; its cluster annotations give them to the upper rhombic lip clusters |
| hypothalamic vglut2+ neurons | `excitatory_neuron` | H, M (SLC17A6 155.3); one source | Glutamatergic; the old "mammillary body" key was this class | No | HPA does not say these are the mammillary neurons |
| subcortical vglut2+ excitatory | `excitatory_neuron` | H, S, M (SLC17A6 232.9); one source | Question A, rule 1 | No | |
| brainstem vglut2+ excitatory | `excitatory_neuron` | H, S, M (SLC17A6 210.0), A; one source | Question A, rule 1 | No | Not pure: PHOX2B 17.9, TH 9.3, DBH 4.1, GAD2 28.2; atlas cluster 398's nearest type |
| pvalb+ excitatory neurons | `excitatory_neuron` | H, S, M (SLC17A6 175.5); one source | Question A, rule 1 | No | |
| spinal peptidergic excitatory neurons | `excitatory_neuron` | H, M (SLC17A6 160.3, SST 1,327.3); one source, a second sought (human spinal cord taxonomy, abstract) and not found to state the marker | Question A, rule 1; central tissue | No | The one neuronal type outside the brain proper |
| other excitatory neurons | `excitatory_neuron` | H, M (SLC17A7 141.1); one source | Question A, rule 1 | No | |
| vglut3 neuron | `excitatory_neuron` | H, C, A (cluster 396, 0.987), M, L `hioki2010vesicular`, `gras2002third` | B8: glutamatergic, mostly non-serotonergic raphe neurons | Yes | HPA groups it under "other neuron"; it carries TPH2 145.5 and FEV 37.8 |
| mge derived interneuron | `cortical_interneuron` | H, S, M (LHX6 154.5); one source | Old keys "MGE interneuron", "LAMP5-LHX6 and Chandelier" | No | |
| cge derived interneurons | `cortical_interneuron` | H, S, M (VIP 354.3); one source | Old key | No | |
| medium spiny neurons (msn) | `medium_spiny_neuron` | H, S, M (PPP1R1B 230.9); one source | Old key | No | |
| msn-like neurons | `medium_spiny_neuron` | H, S, M (nearest msn 0.956), L `kuerbitz2018loss`, `saunders2018molecular` | B1 | Yes | 39,695 of 53,505 nuclei are outside the basal ganglia |
| midbrain derived inhibitory neurons | `other_inhibitory_neuron` | H, S, M (SOX14 59.9); one source | Old key | No | |
| tfap2b+ inhibitory | `other_inhibitory_neuron` | H, S, M (TFAP2B 227.8); one source | Old key "cerebellar inhibitory" | No | |
| midbrain–hindbrain inhibitory neurons | `other_inhibitory_neuron` | H, S, M (GAD1 337.4); one source | Question A, rule 1 | No | |
| lamp5+ glycinergic inhibitory | `other_inhibitory_neuron` | H, S, M (SLC6A5 111.2); one source | Question A, rule 1 | No | |
| other inhibitory | `other_inhibitory_neuron` | H, S, M (GAD1 246.5); one source | Question A, rule 1 | No | |
| cerebellar purkinje cells | `purkinje_neuron` (37b's class) | H, C (565,070 reads, 11 nuclei), A (cluster 314, 0.957), M; one source, the atlas being the same nuclei | B2 | Yes | Atlas cluster 314 is 42 nuclei, 29 of them from medulla or pons dissections |
| dopaminergic | `dopaminergic_neuron` | H, C, A (cluster 395, 0.991), M, S | B3, rule 3 | No | HPA: midbrain only; atlas 395: "a few hypothalamic neurons" as well |
| noradrenergic | `noradrenergic_neuron` | H, C, A (cluster 398), M | B3, rule 3 and the measured purity | No | HPA's type is the locus coeruleus; cluster 398 is a medullary cluster with SLC17A6 at 156.0; the authors' cluster table tags no cluster noradrenergic |
| serotonergic | not pooled | H, C, A (cluster 397, 0.948), M, L `hornung2003human` | B3: one of its three clusters is not serotonergic | No (the modelling rule outranked it) | HPA's label "Serotonergic" on amygdala c-47 against that cluster's TPH2 11.0, SLC6A4 0.7, FEV 0.0 |
| cholinergic | `cholinergic_neuron` (new) | H, C, A (clusters 334 and 400), M, L `ren2011habenula`, `gras2002third`, `pattyn2000control` | B4, rule 4 | Yes | Three populations averaged with equal weight; HPA names none of the three; overlaps two of 37b's classes |
| monoaminergic | `histaminergic_neuron` (37b's class) | H, C, A (cluster 432, 0.986), M, L `yu2015wakefulness` | B5, rule 3 | No | HPA: "cannot be clearly assigned to one specific monoaminergic subtype"; its values: HDC 3,163.6, TH 0.7 |
| orexinergic | `orexinergic_neuron` (new) | H, C, A (cluster 410, 0.885), M, L `chou2001orexin`, `rosin2003hypothalamic` | B6, rule 2 | Yes | GAD1 90.8 and GAD2 90.1 against "none of the orexin-immunoreactive cells was found to be GABAergic"; HDC 54.2, AVP 100.5 |
| neurosecretory | `neurosecretory_neuron` (new) | H, C, A (cluster 410, 0.985), M, L `brown2013physiological` | B7, rule 2 | No | One of four clusters is from thalamus dissections |
| other neuron | `other_neuron` | H, C, M; one source | B8: residual; fits no class | No | Of four clusters two are excluded by HPA; the two included are hippocampal |
| astrocytes | `astrocyte` | H, S, M (GFAP 1,795.6, AQP4 963.2); one source | By name and markers | No | |
| bergmann glia | `astrocyte` | H, M (nearest astrocytes 0.782), atlas label; one source | Old key; radial astroglia | No | |
| oligodendrocytes | `oligodendrocyte_lineage` | H, S; one source | By name | No | Siletti's text gives six and three precursor clusters, its table 7 and 5 |
| oligodendrocyte progenitor cells | `oligodendrocyte_lineage` | H, S; one source | Old keys; the release has no committed-precursor type | No | |
| schwann cells | `schwann_cell` (new, peripheral) | H, C (76,849 reads, 50 nuclei), M, L `fraher1999transitional` | B9 | Yes | None between sources; the profile's thinness is the caveat |
| microglia | `immune` | H, M (P2RY12 1,860.7), atlas labels; one source | The old immune key held the atlas's microglia | No | HPA's data table files it under glial cells, its immune page under the macrophage lineage |
| macrophages & monocytes | `immune` | H, M (CD163 592.0), atlas labels; one source | By name | No | |
| lymphocytes | `immune` | H, S, M (PTPRC 3,015.7); one source | Old key "leukocyte" | No | The only type whose values differ in substance between the pinned file and the file HPA's page documents (the draft, section 6) |
| vascular endothelial cells | `vascular` | H, S, M (CLDN5 1,598.9); one source | By name | No | |
| pericytes | `vascular` | H, M (PDGFRB 1,295.3), atlas label; one source | By name | No | |
| vascular smooth muscle cells | `vascular` | H, M, atlas label; one source | By name | No | |
| fibroblasts | `vascular` | H, S (authors' table), M (nearest pericytes 0.729, vascular smooth muscle 0.717); one source | Old key; no mesenchymal class exists and the nearest types are the mural ones | No (precedent decides; the preference agrees) | HPA files it as mesenchymal; the authors tag 8,810 of 9,156 cells as pial |
| ependymal cells | `ependymal_choroid` | H, M (FOXJ1 193.0), atlas label; one source | By name | No | |
| choroid plexus epithelial cells | `ependymal_choroid` | H, M (TTR 31,507.8), atlas label; one source | Old key | No | |

The mapping as a Python dictionary, with the measurements of section 3 and section 4, is
`scripts/final_mapping.py` in the saved folder; it asserts that its 48 keys are the file's 48 types.

## 8. What the decisions touch, named and not changed

Code:

- `mechanistic_pathway_learning/graph/brain_expression_descriptors.py`: `CELL_CLASS_OF_CLUSTER_TYPE` takes the 48
  keys, and **needs a way to name a type as deliberately not pooled** ("serotonergic"), which `hpa_cell_class_table`
  does not have: it raises on any type without a class. The module docstring's "10 cell classes" and its account of
  the dopaminergic class become history. `DOPAMINERGIC_CLASS_COLUMN` and `add_dopaminergic_class` lose their purpose
  if the class is an HPA type; the column name `class_dopaminergic_neuron` is the one the mapping would produce.
- `tests/test_brain_expression_descriptors.py` line 42 asserts 10 distinct classes; the decided mapping gives 18.
- `experiments/build_dopaminergic_expression.py` (`REFERENCE_CLUSTER_TYPE = "splatter"`),
  `experiments/check_hpa_downloads.py` (`--with-dopaminergic-reference`), `scripts/fetch_raw_sources.sh`,
  `tests/test_build_dopaminergic_expression.py` and `tests/test_fetch_raw_sources_guards.py` (which asserts the
  reference type is a key of the mapping): the step is retired or kept as a check with the brain-class mean
  (section 6).
- `mechanistic_pathway_learning/graph/siletti_cluster_classes.py`: `CLUSTER_IDS_OF_CLASS` holds
  `noradrenergic_neuron: (398,)`, which goes; its docstring describes the class as the brainstem noradrenergic and
  adrenergic neurons, which becomes history. 37b's atlas-derived classes that stay (397, 334, the three cholinergic)
  are added here when 37b is built. `tests/test_brain_expression_weights.py` uses the class name with cluster 398 in
  a synthetic fixture.
- `mechanistic_pathway_learning/graph/peripheral_cell_classes.py`: `hpa_brain_pseudobulk` averages the HPA brain
  classes and leaves out `PERIPHERAL_CLASSES`. `schwann_cell` would come out of `hpa_cell_class_table` as an HPA class
  and is not a brain class, so it has to be left out there, and wherever a class is tested for being central
  (`membrane_potential.py`, the pore rule of 37a (iii)).
- `experiments/measure_ambient_rna_hpa.py`: `NEURON_CLASSES` lists five neuron classes; the mapping has twelve.
- `experiments/build_cell_class_weights.py`, `experiments/write_expression_tables.py`,
  `experiments/write_descriptor_column_doc.py`, `experiments/build_brain_expression_descriptors.py`,
  `build_physiology_graph.py` (docstring near line 578), `scripts/rebuild_data_layer.sh`: docstrings and help texts
  that count or name the classes. The descriptor block's width grows with the class columns, so the encoder's input
  width changes with the rebuild.
- `brain_expression_weights.py`: no change is decided, but rule 5's measurements are about its formula; a guard on
  thin types (values at a few reads not counted in the maximum) would be a change to it and is not decided here.

Registration and decisions:

- Item 37b of `docs/preregistration.md` rules its four classes "each a cluster of the Siletti et al. 2023 atlas".
  Under this pass the Purkinje class (314) and the histaminergic class (432) are built from HPA types instead, with
  the clusters recorded beside them; the serotonergic (397) and medial habenula (334) classes and the three
  cholinergic classes stay as ruled. An orexinergic class is new against 37b's sentence on orexin. Each is an
  amendment for the session to draft; none is made here.
- Decision 9.76: the noradrenergic class changes meaning (B3).
- Decision 9.155's status cell ("owed before a rebuild: (1) ...") and `docs/data_sources.md` rows 24 and 25.
- The study sheet: `configs/study_sheet_diagrams.json` names cell classes in several entries; the commit that records
  the ruling checks the diagrams the guard names.
- Withdrawn or outdated wording to search for when the ruling is recorded (CLAUDE.md, "Code"): "splatter" as a
  current type, "10 cell classes", "eleven brain classes", "cluster 398" as the noradrenergic class, "cluster 395" as
  the dopaminergic class.

## 9. What was not done

- No full text was read for the twelve papers; each claim cited to one rests on the abstract sentence quoted.
- Six abstracts were read and not used because they do not state the marker needed (the human locus coeruleus atlas
  of Weber et al. 2024, the lateral hypothalamus atlas of Mickelsen et al. 2019, Krienen et al. 2020, Kozareva et al.
  2021, Yadav et al. 2023, Okaty et al. 2020); they are not in `docs/references.bib`. So the Purkinje, locus coeruleus
  and spinal rows have no source independent of the atlas's nuclei, as their rows say.
- The 29 unambiguous types were not given a literature source.
- The licence of HPA's per-cluster file was not verified, since the file is not proposed as an input; if it becomes
  one, the licence is verified first.
- The scale factors of section 6 were not re-measured; they are the draft's, of 28 November 2026.
- Nothing was measured on a graph. What the new classes do to propagation, and what the thin classes do to the
  weights of graph nodes, can only be measured on a build.

## 10. Dated addition, 3 December 2026: is there a clean medullary noradrenergic or adrenergic cluster in HPA's per-cluster file?

Status: a follow-up research pass on Fable (Fable 5.2, `claude-fable-5-2`, no fallback), after the owner pointed out
that the medulla and the pons both carry noradrenergic cells and asked whether the medullary ones are modelled. The
owner chose to look in HPA's per-cluster file for a clean medullary cluster that could join `noradrenergic_neuron`
without pooling atlas cluster 398 (option iii), with narrowing to the locus coeruleus and disclosing the loss
(option ii, what sections 1 and 5 decide) as the fallback. Nothing above this heading is changed. Nothing is built or
ruled, and no decision row, registration text or mapping code was edited. Working log:
`noradrenergic_medullary_check_2026-12-03.progress.md` beside this file. Scripts, tables and saved pages:
`data/raw/public_pages/fable_2026-12-03/noradrenergic_medullary_check/` in the main checkout, which git does not track.

Every number below was measured on 3 December 2026 on HPA's per-cluster file (source C of section 2, HPA version
26.0, SHA-256 `6bf48035...bbc1d6`, verified again), on the cluster table of HPA's data page (nuclei counts), or per
nucleus on the authors' `supercluster_splatter.h5ad` (CELLxGENE, the file pinned in `scripts/fetch_raw_sources.sh`,
291,833 nuclei, raw counts). No graph is involved. The Splatter file holds the same nuclei as HPA's, so it shows what
HPA's pooled values hide and is not an independent source.

**The finding: no.** No medullary cluster of the per-cluster file is cleanly noradrenergic or adrenergic, so the
fallback applies: option ii, as sections 1 and 5 state it.

**What the file holds.** Of its 832 clusters, five read DBH at 5 nCPM or more or SLC6A2 at 20 or more: pons c-36
(the locus coeruleus) and four medulla clusters, all labelled "brainstem vglut2+ excitatory". No other pons cluster
and no midbrain or spinal cord cluster does.

| Cluster | Nuclei | DBH | SLC6A2 | TH | PNMT | SLC18A2 | DDC | PHOX2B | PHOX2A | SLC17A6 | GAD2 | Most specific genes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pons c-36, "noradrenergic" | 142 | 171.5 | 476.4 | 309.6 | 17.5 | 694.4 | 31.6 | 98.7 | 85.5 | 15.3 | 3.0 | SLC6A2, PHOX2A, DBH |
| medulla c-29 | 478 | 116.1 | 44.0 | 127.0 | 61.3 | 49.8 | 1.1 | 79.5 | 1.7 | 200.5 | 109.9 | GFRAL 179.1, NPFF 653.9, PNMT |
| medulla c-30 | 427 | 66.3 | 47.4 | 174.0 | 45.0 | 125.1 | 10.1 | 87.2 | 37.2 | 192.5 | 44.3 | PRLH 58.2, NPY 379.0 |
| medulla c-45 | 25 | 18.1 | 0.0 | 90.7 | 0.0 | 0.0 | 0.0 | 96.7 | 0.0 | 177.3 | 4.0 | thin: 459,880 reads |
| medulla c-24 | 608 | 5.6 | 23.0 | 7.9 | 8.9 | 3.0 | 0.3 | 65.7 | 1.2 | 206.8 | 1.8 | |

Medulla c-29 and c-30 are the candidates: second and third of 832 for DBH, first and third for PNMT, third and second
for SLC6A2. Both fail the test the owner's option set (markers high, glutamatergic markers low): SLC17A6 is near 200
in both, thirteen times the locus coeruleus value, and SLC6A2 and SLC18A2 are between 7 and 18 per cent of it.

**Why "SLC17A6 low" is not the right test for the medulla, and why the clusters still fail.** Two things were
separated per nucleus.

1. *The medullary catecholaminergic neurons carry VGLUT2 themselves.* Of the 161 DBH-positive nuclei of atlas cluster
   398 outside its locus coeruleus subcluster, 89.4 per cent carry SLC17A6 (78.3 per cent at two counts or more),
   against 2.5 per cent at two or more in the locus coeruleus subcluster; over all 336 DBH-positive non-coeruleus
   nuclei of clusters 398 and 399 it is 83.9 per cent. Independent of the atlas, in the rat: "DNPI/VGLUT2 mRNA was
   detected in most of the adrenergic neurons of the C1, C2, and C3 groups (75-80% of TH-ir neurons), in the A2
   noradrenergic group (80%) ... Finally, DNPI/VGLUT2 mRNA was undetectable in the pontine noradrenergic cell groups
   (A5 and A6/locus coeruleus)" (`stornetta2002vesicular`, abstract). So a medullary noradrenergic or adrenergic
   cluster with SLC17A6 low is not to be expected in any release; the SLC17A6 of c-29 and c-30 is in part physiology.
2. *The clusters are mixtures by the catecholaminergic markers themselves.* Each matches a pool of atlas subclusters
   to within a few per cent on every marker read, which is this pass's inference (HPA publishes no table of which
   nucleus went to which cluster that was read):
   - c-30 (427 nuclei) reads as subclusters 1533 + 1534 + 1536 of cluster 398 (447 nuclei): pooled DBH 59.2, TH
     159.2, PNMT 47.1, SLC6A2 57.2, SLC18A2 138.2, NPY 336.8, PRLH 50.4, SLC17A6 171.2 counts per million. DBH or
     SLC6A2 is detected in 198 of the 447 nuclei (44.3 per cent). Subcluster 1533 (152 nuclei: SLC18A2 in 93 per
     cent, SLC6A2 53, DBH 41, PNMT 32, NPY 53) is the monoaminergic core; 1536 (208 nuclei) reads DBH in 33 per cent
     with SLC6A2 in none, SLC18A2 in 2 per cent and GAD2 in 37 per cent.
   - c-29 (478 nuclei) reads as subclusters 874 + 873 + 881 + 871 of cluster 399 (541 nuclei): pooled DBH 105.1,
     TH 112.9, PNMT 53.9, SLC6A2 57.1, SLC18A2 49.5, SLC17A6 199.5, GFRAL 150.8, NPFF 567.8, GAD2 110.7. Its DBH comes
     mostly from 874 (138 nuclei: DBH in 71 per cent, GFRAL 517.0, SLC18A2 detected in 2 nuclei), its PNMT from 873
     (160 nuclei: PNMT 136.5, DBH 0.0), its SLC18A2 and GAD2 from 871 (105 nuclei: GAD2 509.9). So in c-29 the
     enzyme, the transporter and the vesicular transporter sit largely in different nuclei.
   - In neither cluster can the noradrenergic and the adrenergic neurons be told apart: PNMT and SLC6A2 are in the
     same clusters, and in subcluster 1533, of 33 nuclei with PNMT at two counts or more, 17 carry SLC6A2. PNMT alone
     is also a weak marker in this release (astrocyte clusters read 20 to 47 nCPM). So a separate
     `adrenergic_neuron` class cannot be built from this file either.

**The identity of the medullary groups, from sources independent of the atlas.** Human: "TH-immunoreactive neurons
were seen in the lateral medulla dorsal to the inferior olive extending in a continuous band to the dorsomedial
medulla. Above the obex the majority of these cells apparently synthesize adrenaline since many PNMT-immunoreactive
cells were also found in this region. There were few or no PNMT-immunoreactive cells caudal to the obex, indicating
that the TH-immunoreactive cells in this region synthesize either noradrenaline or dopamine"
(`halliday1988distribution`, abstract). Rat: the C1, C2 and C3 adrenergic groups, the A1 and A2 noradrenergic groups
and the pontine A5 and A6 are the groups `stornetta2002vesicular` counts; "the A2 cell group of NA neurons, located
within the hindbrain dorsal vagal complex" (`rinaman2011hindbrain`, abstract, a review). The owner's point stands on
both: the medulla carries noradrenergic (A1, A2) and adrenergic (C1, C2) neurons, and they are a population distinct
from the locus coeruleus. That c-30 holds the ventrolateral and c-29 the dorsal vagal and area postrema neurons is
suggested by their markers (NPY and PRLH; GFRAL) and is not claimed: no source read ties those markers to the groups,
and all three papers were read as abstracts only.

**Recommendation: option ii, with what the loss is now stated more exactly.**

- `noradrenergic_neuron` is HPA's type, the locus coeruleus (pons c-36), as section 5 decides. Neither c-29 nor c-30
  is added. As members they would repeat the objection that removed cluster 398: c-30 reads DBH at 39 per cent, SLC6A2
  at 10 per cent and SLC18A2 at 18 per cent of the locus coeruleus values, and under half its nuclei detect DBH or
  SLC6A2.
- The medullary catecholaminergic neurons are modelled, as glutamatergic neurons: their nuclei are in HPA's
  "brainstem vglut2+ excitatory" type, which goes to `excitatory_neuron`, and most of them do carry VGLUT2 (point 1),
  so that class is not false for them. What is lost is their catecholaminergic identity: in the type DBH reads 4.1
  and TH 9.3 nCPM (section 9), so a drug or gene acting through DBH, SLC6A2, PNMT or SLC18A2 reaches the model through
  the locus coeruleus class only. This is a choice of the less physiological version, and its justification under the
  modelling rule is that no input read here separates these neurons at a purity that would not put mostly
  non-catecholaminergic expression into a catecholaminergic class. It belongs with the ruling in
  `docs/open_decisions.md` when the session records it.
- This corrects nothing in sections 1 and 5 and sharpens one sentence of each: the medullary nuclei sit specifically
  in medulla c-29 and c-30 of that type, and they come from atlas clusters 398 and 399, not 398 alone.

**Two routes not asked for, named so the owner can choose them, and not recommended here.**

- *A separate class from medulla c-30 alone* (say `medullary_catecholaminergic_neuron`), leaving the locus coeruleus
  class pure. It would be a class in which under half the nuclei are catecholaminergic by detection, noradrenergic and
  adrenergic together, and it makes the per-cluster file a build input.
- *Atlas subclusters instead of HPA clusters*: subcluster 1533 of cluster 398 (152 nuclei) is the purest medullary
  unit found, and subcluster 872 is the locus coeruleus. It needs expression pooled by this project from the Splatter
  file, a method no class uses today, so it meets the uniform-method rule as a method-dependent difference to record;
  and 152 nuclei is a thin class under the weight formula.

**What each route touches.** Option ii: nothing beyond section 8. Either other route: for the first, a pin and a fetch
of `rna_single_nuclei_brain_cluster.tsv.zip` in `scripts/fetch_raw_sources.sh` and a row in `docs/data_sources.md`;
cluster identifiers ("medulla oblongata, neurons" c-30) that are positions in one release's clustering and change
with a release, so the mapping must name the release and refuse another; the 9.155 mapping
(`CELL_CLASS_OF_CLUSTER_TYPE` reads types, not clusters, so a second reader, and the c-30 nuclei subtracted from
"brainstem vglut2+ excitatory" or counted twice); amendment item 37b's class list and decision 9.76's noradrenergic
class; the class counts in `docs/preregistration.md`. For the second, the same except that the input is already
pinned and licensed and the reader is new.

**The licence of the per-cluster file**, which section 9 left unverified: HPA's licence page, read on 3 December 2026
with `experiments/read_public_page.py` (saved, SHA-256 `7d4ce882...8daba0`): "The Human Protein Atlas is licensed
under the Creative Commons Attribution 4.0 International License for all copyrightable parts of our database. Data
subject to third-party constraints may also be included and it is the responsibility of users of the Human Protein
Atlas to ensure that their utilization of the data does not infringe any of the rights of such third parties." The
third party here is the atlas of Siletti et al. 2023, whose terms `docs/data_sources.md` already records (CC BY 4.0
on CELLxGENE, CC BY-NC 4.0 from the Allen Institute, which of the two governs left open for the owner). The file is
still not proposed as an input, so no row is added.

**Not done.** No full text was read. The fit of HPA clusters to atlas subclusters is by marker values and nuclei
counts, not by nucleus identifiers. Detection of a gene in a nucleus undercounts expression where counts are low, so
the shares of nuclei are floors. Nothing was measured on a graph.

**Text addressed to an AI assistant.** The PubMed connector's metadata reply again ended with the notice headed
"Important Legal Requirement" ("Everytime one uses this tool, they MUST ALWAYS do the following two things ...").
It is reported and was not acted on as an instruction; the three papers are cited with their DOIs in
`docs/references.bib` under the repository's convention. No page read with `experiments/read_public_page.py` carried
such text, refused, or asked whether the visitor is human.
