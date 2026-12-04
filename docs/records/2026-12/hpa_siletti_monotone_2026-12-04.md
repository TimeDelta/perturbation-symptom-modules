# Is the relationship between HPA's nCPM and the Siletti atlas cluster values monotone? The Fable pass on point 37b.2 of decision 9.155 (4 December 2026)

Status: a record of a research pass, on Fable (Fable 5.2, `claude-fable-5-2`, no fallback). It answers the condition
the owner put on the session's proposal on 4 December 2026: "monotone transform accepted as long as Fable thinks the
relationship between them is monotone. i don't know enough to say it is and i would expect there is something
preventing monotonicity assumption". It is a recommendation for the owner. Nothing here is built or ruled: no decision
row, registered rule, preregistration text or mapping code was edited. Working log:
`hpa_siletti_monotone_2026-12-04.progress.md` beside this file. Scripts, outputs and transcribed sentences:
`data/raw/public_pages/fable_2026-12-04/hpa_siletti_monotone/` in the main checkout (`scripts/`, `outputs/`,
`pages/`), which git does not track; the scripts and their text outputs are copied to
`docs/records/2026-12/hpa_siletti_monotone_2026-12-04/`.

Every number marked "measured" was measured on 4 December 2026 on three files and on no graph: HPA's pinned type
table (`data/raw/hpa/rna_single_nuclei_cluster_type/rna_single_nuclei_cluster_type.tsv.zip`, SHA-256
`b24e46d4...870edf`, HPA version 26.0); HPA's per-cluster file (`rna_single_nuclei_brain_cluster.tsv.zip`, SHA-256
`6bf48035...bbc1d6`, as the pass of 3 December 2026 saved it; 832 clusters with read counts and nCPM); and the
authors' aggregate `data/raw/siletti_cluster_aggregate/adult_human_20221007_Pool_Clean.agg.loom`. The class table used
where weights are computed is the mapping the pass of 3 December decided (`final_mapping.py` of that pass), a stand-in
for classes that are not built. The earlier pass is
`docs/records/2026-12/hpa_cluster_type_classes_2026-12-03.md` on branch `noradrenergic-check`; "the earlier record"
below.

## 0. Short answers

**1. Is the relationship monotone?** Within a matched pair, yes, and in a stronger sense than monotone: it is
proportional. The two are not two measurements. HPA's values and the atlas aggregate are the same UMI counts of the
same nuclei, and HPA's nCPM is one scalar per cluster times the read count (measured for all 832 clusters, to the
rounding of the published decimal). There is no curve, no offset and no gene-specific term to fit. As one transform
shared across pairs, no: the scalar is a property of each cluster (its TMM factor and the share of its counts on
protein-coding genes), it runs from 1.01 to 1.69 over the ten pairs, and the pair it is wanted for, Purkinje, is the
outlier. A scalar fitted on the other nine pairs puts atlas cluster 314 at 0.65 of HPA's Purkinje scale. So the owner's
expectation is right about the shared transform, and what prevents it is named: the normalisation depends on the
composition of each cluster's RNA.

What departs from proportionality within a pair is not noise around the line. It is the nuclei that only one side
holds, and it has structure (the dissection a nucleus came from: ambient RNA of the neighbouring tissue,
mitochondrial transcripts, gene span). No transform of expression level, monotone or otherwise, corrects it, because
it is not a function of level.

**2. What to do for Purkinje.** Not a fitted monotone transform. HPA's 11 Purkinje nuclei are inside atlas cluster
314's 42 (measured: HPA's read count exceeds the cluster's total for 0 of 19,580 genes, where an independent sample
would for about 690), so the two cannot be combined as two estimates, and a precision weighting of them is not
defined. The cluster's other 31 nuclei are Purkinje cells by their markers. The combination that is defined is the
pooled counts of the 11 and the 31, which is cluster 314 itself, put through HPA's own normalisation: counts per
million over HPA's genes times HPA's factor, which this pass reproduces for every HPA cluster and computes for cluster
314 as 1.346 (HPA's own Purkinje cluster: 1.348). That is one method across classes, with 2.3 times the reads. Against
HPA's type alone: one read is 1.05 nCPM instead of 2.39; 1,402 more genes reach 1 nCPM; the genes where adding the
class moves another class's weight by more than 0.2 on 3 reads or fewer fall from 60 to 7; and the profile takes on
the ambient RNA of the pons and medulla dissections (TTR 0 to 319 nCPM, MT-CO2 2.4-fold up) while the cerebellar
granule-cell ambient halves. Section 5 gives the specification and the alternative of staying with HPA's 11 nuclei,
with what each costs. The histaminergic class needs neither: HPA's type rests on 68.6 million reads and cluster 432
adds nothing but a different weighting of the two dissections.

**3. Serotonergic.** A transform does not change the reasoning; the measurement confirms it. HPA's serotonergic type
differs from cluster 397 by a mixture (a third of it is the amygdala cluster), and the best monotone map of 397 onto
the type leaves LHX6 at 0.2 against the type's 44.9 and 1,439 genes 2-fold or more off. The class stays cluster 397.
What does change is how well that can be defended as uniform: cluster 397 put through HPA's own normalisation agrees
with HPA's pontine raphe cluster to a median 2.3 per cent per gene, so the class from 397 is HPA's raphe population
by HPA's method in all but name.

**How sure.** That nCPM is a per-cluster scalar times counts, that the factor is the TMM factor, that the two sources
share counts, that HPA's Purkinje nuclei are inside cluster 314, and that a shared scalar misplaces Purkinje: sure;
each is an exact or near-exact property of the files, measured over all genes. That the other 31 nuclei of cluster 314
are Purkinje cells: confident from the pooled markers, not checked nucleus by nucleus. That their differences from
HPA's 11 are ambient RNA and nuclear share: an inference from which genes differ. That pooling is the better choice
for the model: a judgement, argued in section 5, for the owner.

**Not checked.** The nuclei of cluster 314 one by one (no per-nucleus file of the Miscellaneous supercluster is on
disk; the split below is by subtraction of pooled counts). GC content (no table on disk; section 4 says why it cannot
enter for shared nuclei). The constant 1.0756 in HPA's factor is measured and not explained. HPA's licence for the
per-cluster file was not verified in this pass. Nothing was measured on a graph, so what either choice does to
propagation is not known.

**One finding outside the question** that the session should see: the repository's present route for putting an
atlas cluster on the nCPM scale (`siletti_cluster_classes.py`, a trimmed mean against the mean over the HPA brain
classes) reads 26 to 31 per cent above HPA's own method for all ten clusters on the stand-in class table (11 to 15
per cent against the mean over the 48 types). Section 6.

## 1. Sources

| Short name | What | Read | Where |
|---|---|---|---|
| H | HPA's method page, `.../humanproteome/brain/cell+type/method`, as saved on 3 December 2026 (SHA-256 `a23caf97...`); not fetched again | sections Data Overview, Nuclei Filtering, Data Normalisation, Data Integration | `data/raw/public_pages/fable_2026-12-03/hpa_cluster_type_classes/pages/a23caf9768c12232.html` |
| C | HPA's per-cluster file, read counts and nCPM for 832 clusters by 19,580 genes | whole file, through the earlier pass's parquet | `.../fable_2026-12-03/hpa_cluster_type_classes/scripts/brain_cluster.parquet` |
| T | HPA's pinned type table, 48 types | whole file, with the earlier pass's `load.py` | `data/raw/hpa/rna_single_nuclei_cluster_type/` |
| A | The authors' aggregate loom: mean UMI per nucleus for 461 clusters by 59,480 gene rows, nuclei per cluster | whole file | `data/raw/siletti_cluster_aggregate/` |
| N | The authors' `cluster_annotation.xlsx` (regions, dissections, donors per cluster), saved 28 November 2026 | rows of the ten clusters | `data/raw/public_pages/fable_2026-11-28/siletti_reread/pages/linnarsson_adult_human_brain_2b5aa12/` |
| V | The gene table (start, end, transcript length) of `data/raw/siletti_cellxgene/supercluster_splatter.h5ad` | gene span and length only | the file |
| L | `robinson2010scaling` (full text, PMC2864565) and `bakken2018single` (abstract), through the PubMed connector; both already in `docs/references.bib` | the sentences quoted | `pages/pubmed_connector_fulltext_sentences_2026-12-04.txt` |

The matched pairs are the earlier pass's: 314 with "cerebellar purkinje cells", 395 "dopaminergic", 396 "vglut3
neuron", 397 "serotonergic", 398 "noradrenergic", 432 "monoaminergic", 410 "neurosecretory", 334 and 400 with
"cholinergic", 399 with "brainstem vglut2+ excitatory". The HPA clusters behind each type are in `scripts/common.py`.

Text addressed to an AI assistant: each reply of the PubMed connector ended with a notice headed "Important Legal
Requirement" ("Everytime one uses this tool, they MUST ALWAYS do the following two things ..."). It is reported here
and was not acted on as an instruction; the papers are cited under the repository's convention. No page was fetched
from the web in this pass, no permission request was made, and none was left unanswered.

## 2. What each side is

**HPA** (source H). "The entire filtered snRNA-seq dataset (~3 million nuclei) was downloaded from the CellxGene
browsing tool", that is, the atlas's own nuclei and counts. HPA removed droplets "with over 1% of hemoglobin-related
genes counts ... or over 10% of mitochondrial genes", split the nuclei into 11 regions, and clustered each region
again. Then: "raw counts per gene were averaged across all cells within a cluster, generating 832
pseudobulk-profiles. We filtered the data for protein-coding genes only (n= 20162), which were then further scaled to
counts per million (CPM) ... The pCPM values were then TMM normalized ... by applying the TMM implemented in NOISeq
(v2.46.0), specifying refColumn = "median", logratioTrim = 0.3, sumTrim = 0.3, and doWeighting = FALSE." A type's
value is the cell-count weighted mean of its clusters' nCPM inside one region, and then "The same cell types in
different datasets were averaged across datasets", an unweighted mean over regions.

**The atlas aggregate** (source A; `siletti_cluster_classes.py`). The mean UMI count per nucleus per cluster, over
59,480 gene rows that include long non-coding RNA, pseudogenes and MALAT1. The repository forms counts per million
over all rows.

So there is no difference of platform, chemistry, library or counting between the two. Three things can differ: which
nuclei are in the cluster, which genes are in the denominator, and one scalar.

## 3. Measured: nCPM is a scalar times counts, and the scalar is the TMM factor

Script `01_normalisation.py`, output `01_normalisation.txt` (source C).

- In each of the 832 clusters, nCPM = factor x (read count / the cluster's total reads over the 19,580 genes x 1e6)
  for every gene, to within the 0.05 that rounding to one decimal allows; the largest relative departure beyond
  rounding is 0.00038. No gene has zero reads and a non-zero nCPM. An HPA value is linear in the counts through zero.
- The factor runs from 0.075 to 1.701 (5th to 95th percentile 0.773 to 1.345, median 1.002). Purkinje (cerebellum
  c-16) 1.348; dopaminergic (midbrain c-31) 0.919; the two histaminergic clusters 1.095 and 0.801.
- The factor is reproduced for all 832 clusters as 1.0756 / TMM, where TMM is the trimmed mean of M values of the
  cluster's counts per million against the gene-wise median over the 832 clusters, with HPA's stated trims and no
  weighting. The product factor x TMM lies between 1.07518 and 1.07597 over all 832 clusters. So the factor HPA's
  method would give any other count profile can be computed from the per-cluster file. The constant is measured, not
  explained (HPA normalises 20,162 genes and publishes 19,580).

What the factor is, from its authors: "the proportion of reads attributed to a given gene in a library depends on the
expression properties of the whole sample rather than just the expression level of that gene", and the method
"equates the overall expression levels of genes between samples under the assumption that the majority of them are
not DE"; "only one relative scaling factor ... is required" per sample, and "Because the data themselves are not
modified, it can be used in further applications such as comparing expression between genes" (`robinson2010scaling`,
full text). A Purkinje cluster is the case the factor exists for: GRID2 alone is 6.1 per cent of its reads (34,502 of
565,070, `03_purkinje_split.txt`), so every other gene's share is pushed down and the factor lifts them by 1.35.

## 4. Measured: what could break the relationship, one by one

Scripts `02_counts.py`, `04_pairs.py`; outputs `02_counts.txt`, `04_pairs.txt`.

**Gene identifiers.** All 19,580 HPA genes are in the aggregate by Ensembl id; 98.1 per cent carry the same symbol
(the rest are renamed genes). Identifiers break nothing. The denominators differ: the share of a cluster's UMI that
falls on HPA's genes is 0.799 for cluster 314 and 0.832 to 0.889 for the other nine, and MALAT1 alone is 12.2 per
cent of cluster 314's UMI against 2.6 to 6.5 per cent elsewhere. This is a second cluster-specific scalar.

**The same counts, and which nuclei.** The aggregate's mean times its nucleus count is a whole number for every gene
and cluster. Compared gene by gene with HPA's read counts:

| Atlas cluster | HPA cluster(s) | HPA reads | Atlas UMI on HPA's genes | Genes where HPA exceeds the atlas | Reads in excess |
|---|---|---|---|---|---|
| 314 | cerebellum c-16 | 565,070 | 1,285,455 | 0 | 0 |
| 398 | pons c-36 | 5,927,642 | 44,310,880 | 1 | 1 |
| 432 | hypothalamus c-34 + midbrain c-44 | 68,565,036 | 77,544,727 | 18 | 20 |
| 399 | medulla c-29 | 6,814,368 | 12,885,359 | 12 | 17 |
| 400 | basal ganglia c-45 | 23,351,719 | 32,778,946 | 46 | 78 |
| 334 | thalamus c-36 | 28,853,838 | 31,419,674 | 249 | 586 |
| 396 | pons c-28 | 18,089,121 | 35,200,925 | 218 | 9,381 |
| 397 | pons c-25 + medulla c-37 + amygdala c-47 | 42,599,115 | 42,167,028 | 8,401 | 1,305,524 |
| 395 | midbrain c-31 | 34,130,482 | 27,454,343 | 16,366 | 6,679,662 |

An HPA cluster whose counts never exceed the atlas cluster's is a subset of its nuclei. Seven of the nine are subsets
to within a few reads or a fraction of a per cent; HPA's dopaminergic cluster is larger than cluster 395 (it holds
other nuclei as well), and the serotonergic type holds the amygdala cluster. For the nuclei the two sides share, the
counts are identical, so nothing technical (length, GC content, capture) can differ between them: every departure
from proportionality comes from nuclei that only one side holds, and from how a type weights its clusters.

**Is it a curve?** No. Type nCPM against atlas counts per million over the ten pairs: Spearman over all 19,580 genes
0.971 to 0.997 (the earlier pass's 0.957 for 314 and 0.986 for 432 were over the 2,000 most variable genes). The
median log2 residual from a single scalar, by fifths of expression level among genes at 20 or more on both sides,
stays within 0.08 of zero in every pair. An isotonic (free monotone) fit, tested out of sample, improves on the
scalar only at the low-count end (root mean square log2 error 0.52 against 0.59 for 314, 0.30 against 0.38 for 395),
and the fifths above show the gain is not among well-measured genes.

**Is the scalar the known one?** Yes. Where the HPA type is one cluster, the scalar fitted as a median ratio and the
scalar predicted from section 3's factor and the share above agree: 314, 1.694 fitted and 1.688 predicted; 395, 1.082
and 1.065; 396, 1.101 and 1.091; 398, 1.094 and 1.075; 334, 1.083 and 1.092; 400, 1.182 and 1.191; 399, 1.063 and
1.058.

**Is it shared across pairs?** No. The scalars are 1.694 (314), 1.082, 1.101, 1.109, 1.094, 1.156 (432), 1.013
(410), 1.083, 1.182, 1.063: a range of 1.67-fold. Leaving one pair out and fitting on the other nine, the error is
within 0.97 to 1.15 for nine pairs and 0.647 for cluster 314. Purkinje is the one class whose scalar the other pairs
cannot supply, because both of its cluster-specific parts are extreme: the TMM factor (1.35, at the 95th percentile
of the 832) and the MALAT1 share.

**Is the scatter noise or structure?** Structure, by four tests.

1. *It is far above counting noise where it can be tested.* Section 5 splits cluster 314 into two sets of nuclei: the
   variance of the binomial z statistic over 6,986 genes is 3.67, where 1 is expected of two draws from one profile.
2. *It follows gene classes, differently in each pair.* Spearman of the residual with gene span: -0.585 (432), -0.518
   (410), +0.405 (399), +0.319 (334), -0.252 (395), +0.085 (314). Mitochondrial genes: median log2 residual -1.22
   (314), -1.05 (396), 0.0 (395). TTR, the choroid plexus transcript: +6.35 (334), +3.49 (397), -8.5 (398). Nuclear
   RNA is a varying share of a cell's RNA ("the nuclear proportion of total cellular mRNA varies from 20% to over 50%
   for large and small pyramidal neurons", `bakken2018single`, abstract; mouse cortex), which is one reason sets of
   nuclei of one cell type can differ along gene span; that reading is this pass's inference.
3. *It is explained by the nuclei that differ.* For the histaminergic pair the type's residual has Spearman 0.936 with
   log2(midbrain c-44 / hypothalamus c-34): HPA weights the two dissections equally, the atlas pools by nucleus
   (hypothalamus 79.8 per cent, midbrain 19.6 per cent in the atlas's table). For the serotonergic pair it has
   Spearman 0.921 with log2(amygdala c-47 / 397) (`06_other_classes.txt`).
4. *It is not a property of the gene.* Residuals of different pairs do not share a sign or a size gene by gene (Spearman
   between pairs from -0.39, 334 with 400, to +0.38, 432 with 410; 38 of the 45 within 0.2 of zero), so there is no
   per-gene correction factor to learn from the pairs either.

**Low counts.** With 565,070 reads HPA's Purkinje cluster reads zero for 6,902 genes; 1,402 genes that cluster 314
puts at 1 nCPM or more are zero in it. This is noise, and it is the reason the question was asked.

**Not checked: GC content.** No GC table is on disk. For shared nuclei the counts are identical, so GC can enter only
through the composition differences already measured.

## 5. Purkinje

Scripts `03_purkinje_split.py`, `05_purkinje_options.py`, `06_other_classes.py`, `07_split_span.py`.

**HPA's 11 nuclei are 11 of cluster 314's 42.** HPA's cluster reads no gene higher than cluster 314's total. Were it
an independent sample of 565,070 reads from the same profile, a median of 689 genes (at least 632 in 200 simulated
draws) would read higher. With the atlas's table giving the cluster 26.2 per cent cerebellum (11.0 of 42), the
earlier record's inference is confirmed at the level of counts. The two are not independent, so "a precision
weighting of HPA and the atlas" has no meaning: the atlas value already contains HPA's reads.

**The other 31 nuclei, by subtraction.** Cluster 314 minus HPA's cluster is the pooled count of the other 31 nuclei
(R; 720,385 reads, 23,238 per nucleus, against 51,370 per nucleus in HPA's 11, H). In counts per million, H and R:
PCP2 414 and 548, CALB1 973 and 1,474, CA8 3,085 and 3,516, ITPR1 12,147 and 12,173, GRID2 61,058 and 70,301, GRM1
2,308 and 2,243. R has no brainstem identity: SLC17A6, SLC6A5, TFAP2B, PHOX2B and HOXA5 read 0, HOXB3 2 reads. So R is
Purkinje cells; the atlas's table places 29 of the cluster's 42 nuclei in dissections it labels pons and medulla. Why
Purkinje nuclei are in those dissections this pass did not establish.

**How they differ.** 818 of 6,986 genes (11.7 per cent) are 2-fold apart. Higher in R: mitochondrial transcripts
(median 3.4-fold), TTR (0 reads in H, 305 in R), MBP (1 and 18), GAPDH, HSP90AB1. Higher in H: granule-cell
transcripts (RELN 23 reads and 1, CADPS2 72 and 6, RBFOX3 47 and 4, FAT2 14 and 0). The trend with gene span is weak
(Spearman 0.10). Read as the ambient RNA of each dissection's neighbours (granule cells in the cerebellum; choroid
plexus and white matter at the brainstem) and more non-nuclear RNA in R, an inference from which genes differ.
Ambient RNA in single-nucleus brain data is documented (`caglayan2022neuronal`, quoted in
`brain_expression_weights.py`).

**How large that is, against what HPA already pools.** At the same read depths (binomial thinning), HPA's two
histaminergic clusters, which HPA averages into one type, differ more: z variance 6.68 and 20.2 per cent of genes
2-fold apart, against 3.67 and 11.7 per cent for H and R. Two different populations (dopaminergic against
histaminergic) give 19.89 and 25.7 per cent. So the 11 and the 31 are closer to each other than the two halves of a
type HPA treats as one.

**Where the 31 are in HPA's release.** HPA clustered the pons and the medulla separately, and there the Purkinje
nuclei did not form a type: R's reads fit inside pons c-38 plus medulla c-21 (R exceeds their sum for 53 genes by 512
of 720,385 reads), both typed "tfap2b+ inhibitory". Pons c-38 reads PCP2 at 201.4 nCPM, second of the 832 clusters.
The type's twelve clusters dilute it to PCP2 11.7, CALB1 39.6, CA8 87.3 nCPM, and the earlier mapping sends the type
to `other_inhibitory_neuron`, where PCP2's weight is 0.021. So in HPA's table three quarters of the atlas's Purkinje
nuclei are a small part of another class whichever way `purkinje_neuron` is built.

### The options

| | H: HPA's type alone | B: cluster 314 by HPA's own normalisation | S: cluster 314 by a scalar shared across pairs |
|---|---|---|---|
| Nuclei, reads | 11; 565,070 | 42 (the 11 and 31 more); 1,285,455 | as B |
| Scale against H (median ratio, genes at 20 or more) | 1 | 0.980 | 0.647 |
| One read, nCPM | 2.39 | 1.05 | |
| Genes at zero; at 1 nCPM or more | 6,902; 12,678 | 5,500; 14,080 | |
| Genes where adding the class lowers another class's weight by more than 0.2; of them on 3 reads or fewer | 720; 60 | 618; 7 | |
| Uniform method | yes, by construction | the same counts and the same formula; the nuclei are the atlas's cluster, not an HPA cluster | no |

B is: v(g) = A(g) / sum of A x 1e6 x f, with A(g) cluster 314's total UMI for gene g over HPA's 19,580 genes (the
aggregate's mean times 42) and f = 1.0756 / TMM = 1.3463. The factor is stable: 1.3483 for HPA's own cluster, 1.3031
for the remainder, 1.302 to 1.322 for cluster 314 thinned to HPA's depth. The script reproduces HPA's published
Purkinje values from the cluster's reads to 0.05 nCPM, which is the check that the formula is HPA's.

B against H, gene by gene: the Purkinje weight moves by more than 0.2 for 1,430 genes (934 up, 496 down); 796 of them
have 3 reads or fewer in H, which is H's noise being replaced, and 260 have more than 10 reads in H, which is the
dissection difference above. Another class's weight moves by more than 0.2 for 187 genes. Markers barely move (PCP2
558 to 659 nCPM, CALB1 1,312 to 1,688, CA8 4,159 to 4,478, GRM1 3,111 to 3,058; weights 0.998 to 1.000 both ways).
What comes in with the 31: TTR 0 to 319 nCPM (weight 0.010, since choroid plexus is far above), MBP 2.4 to 19.9,
MT-CO2 451 to 1,079 (weight 0.115 to 0.275), GAPDH 98 to 251. What is diluted: RELN 54.9 to 25.1, RBFOX3 112 to 53.

S is what a transform fitted on the classes that have both sources would do if it were shared: 35 per cent low
across the board, moving the Purkinje weight by more than 0.1 for 6,904 genes. It is not defensible.

### Recommendation

**B, stated as what it is: not a monotone transform fitted across classes, but the atlas cluster's counts put through
HPA's own formula, with a factor computed for that cluster.** Reasons:

- It answers the owner's condition honestly. The relationship is monotone only in the trivial sense that the same
  counts are multiplied by a number, and that number is known, not estimated from other classes.
- It is the only meaningful way to "combine the two". The 11 nuclei and the other 31 are disjoint sets of the same
  cell type; under counting noise the minimum-variance estimate of a shared rate is the pooled count, which is
  cluster 314. A gene-by-gene switch (HPA where it has reads, the atlas where it is coarse) would join two sets of
  nuclei that differ by dissection at a threshold, and put a step into the profile that neither source has.
- It meets the uniform-method rule in the sense the rule is written for (one normalisation across the classes
  compared). What is not uniform is who drew the cluster's boundary: the atlas for this class, HPA for the others.
  That is recorded as method-dependent, and it is the smaller difference: the atlas's cluster is the purer statement
  of the population (all 42 Purkinje nuclei), where HPA's release splits them between a type of their own and
  "tfap2b+ inhibitory".
- The uncertainty is carried by the counts, not by the transform. The factor moves by under 4 per cent between
  subsets and depths. Per gene, the value rests on A(g) reads: a counting standard deviation of the square root of
  A(g) reads, 1.05 nCPM each, and a between-dissection spread measured at 3.67 times the counting variance. The
  session should store A(g) beside the value, so that "on 3 reads or fewer" stays checkable as the earlier record's
  rule 5 does it.

**What it costs, and the alternative.** B needs HPA's per-cluster file as an input to compute the factor (a pin, and
its licence verified; the earlier record names that as not done), or else the factor is taken from the class's own
pair without that file: the median ratio of HPA's type to the atlas value over genes at 20 or more on both sides,
1.694 on counts per million over all rows, against 1.6855 computed exactly, half a per cent apart. The second needs
no new input and is what this pass would use; the first is the check. B also brings the brainstem dissections'
ambient RNA into the class and counts the 31 nuclei twice across classes (in `purkinje_neuron` and, diluted, in
`other_inhibitory_neuron`). The alternative is H as the earlier record decided: strictly HPA's own cluster, at the
cost in the table (1,402 genes undetected, 60 genes whose effect on other classes rests on 3 reads or fewer, a
profile carrying cerebellar granule-cell ambient RNA from 11 nuclei). Under either, the class rests on three donors
of whom one gave 29 of the cluster's 42 nuclei (the atlas's table). Either is defensible; S and the gene-by-gene
switch are not.

**Histaminergic.** HPA's type is the plain mean of its two clusters (largest difference 0.05 nCPM), 68.6 of cluster
432's 77.5 million reads. One read is 0.018 nCPM in the hypothalamic cluster and 0.121 in the midbrain one; there is
no thin-profile problem to solve. The type differs from 432 only by weighting the midbrain dissection one half
instead of one fifth, and that difference follows gene span (-0.585). Recommendation: the class is HPA's type, as the
earlier record decided, with 432 recorded beside it and no combination.

## 6. The serotonergic exception, and the repository's present scaling

Script `06_other_classes.py`, output `06_other_classes.txt`.

HPA's serotonergic type is the plain mean of three clusters' nCPM (largest difference 0.07). Against cluster 397 put
through HPA's normalisation (genes at 20 or more on both sides):

| | Median absolute log2 deviation | Genes beyond 2-fold | Spearman, all genes |
|---|---|---|---|
| pons c-25 | 0.033 | 0.04% | 0.998 |
| mean of the two raphe clusters (c-25, c-37) | 0.071 | 0.26% | 0.996 |
| HPA's type (with amygdala c-47) | 0.153 | 1.72% | 0.986 |
| amygdala c-47 | 0.362 | 13.0% | 0.935 |

Of the 98 genes where the type is 2-fold or more above 397, 95 are genes the amygdala cluster carries above both
raphe clusters. LHX6 reads 44.9 in the type, 0.0 in 397, 134.6 in c-47; GAD1 101.6, 33.5, 263.6; TPH2 1,978.8,
3,960.5, 11.0. The best monotone map of 397 onto the type (isotonic, fitted on this pair itself, so as favourable as
a transform can be) gives LHX6 0.2 and leaves 1,439 of 16,468 genes 2-fold or more off. A transform maps a level to
a level; it cannot put a gene that one side holds at zero at 45, or halve TPH2 while tripling GAD1. So the earlier
record's reasoning stands unchanged: the type's difference from the cluster is a mixture, the rule's exception
applies, and the class stays cluster 397.

Two things this pass adds. First, the raphe clusters are cluster 397's nuclei (c-25 and c-37 exceed 397 by 0.8 per
cent of their reads), and 397 by HPA's method matches pons c-25 to a median 2.3 per cent per gene. So the
serotonergic class from 397 is not a second method in any sense that matters, provided it is scaled as HPA scales.

Second, it is not scaled that way today. `siletti_cluster_classes.py` divides the cluster's counts per million by a
trimmed mean against the mean over the HPA brain classes. Measured for all ten clusters with the repository's
`trimmed_mean_scale_factor`: against the mean over the 18 class columns of the stand-in class table the result is
1.260 to 1.308 times HPA's own method; against the mean over the 48 types, 1.108 to 1.154 times. (For cluster 395 the
type-mean factor is 0.928 on counts per million over HPA's genes; the draft of 28 November 2026 reported 0.924.) The
cause is the reference: HPA's factor is taken against the gene-wise median of 832 clusters, and a mean of types, and
more so a mean of class maxima, sits above it. The offset is close to common across clusters, so the atlas-derived
classes stay comparable with each other; against HPA-derived classes each reads about a quarter high, which the
weight formula x / (max + 1) passes on wherever the atlas class is not the top class for a gene. This is a
measurement on a stand-in table, not on built classes, and it is outside the question put to this pass; it is
recorded for the session to weigh with section 6 of the earlier record, which chose that reference.

## 7. What the session would record, if the owner agrees

Stated for the session; none of it is done here.

- The condition on the monotone transform is answered: no fitted transform is used. The reason is that the two
  sources are one set of counts; within a class the relation is a known scalar and across classes it is not shared.
- `purkinje_neuron`: either B (cluster 314 through HPA's formula, factor from the class's own pair or from the
  per-cluster file, read counts stored beside the values, the boundary difference and the double use of 31 nuclei
  recorded as method-dependent) or H (the earlier record's decision). This pass recommends B.
- `histaminergic_neuron`: HPA's type, as decided; no combination.
- `serotonergic_neuron`: cluster 397, as decided; the exception's reasoning unchanged.
- Open for the session and the owner: whether the classes that stay atlas-derived are scaled by HPA's own method
  instead of the trimmed mean against the class mean (section 6), which needs the per-cluster file as an input or a
  reference that reproduces it; and whether the Purkinje nuclei inside "tfap2b+ inhibitory" are to be disclosed
  beside `other_inhibitory_neuron`.
- Under the modelling rule: B is the version closer to physiology on the population (all of the atlas's Purkinje
  nuclei) and H on the method (HPA's own cluster boundary). Choosing either is a choice between two physiological
  considerations, not a numerical convenience, and the justification is the table of section 5.

## 8. What was not done

- No per-nucleus check of cluster 314: the 31 nuclei are characterised only as a pooled count by subtraction. A
  doublet or a non-Purkinje nucleus among them would show only if it carried many reads. The Miscellaneous
  supercluster's file on CELLxGENE would settle it and was not fetched.
- Why Purkinje nuclei appear in pons and medulla dissections was not established.
- GC content was not tested. Gene span and transcript length were, from one gene table.
- The constant 1.0756 was not derived, and NOISeq's source was not read; the reproduction of all 832 factors is the
  evidence that the formula is right.
- The licence of HPA's per-cluster file was not verified here.
- No new literature search was run; the two papers quoted were already in `docs/references.bib`, and one was read in
  full text for this pass. No bibliography entry was added or changed.
- The weights were computed on a stand-in class table. Nothing was measured on a graph or a build.

## 9. Dated addition, 4 December 2026: claims of this record checked by a later pass

A later Fable pass of the same day, `docs/records/2026-12/hpa_purkinje_combination_and_atlas_scaling_2026-12-04.md`
(section 4), checked this record's claims. The text above is left as written; read these with it:

- Section 5's "under counting noise the minimum-variance estimate of a shared rate is the pooled count" is true as
  worded and incomplete. With the spread between dissections that section 5 itself measured, the weight on HPA's 11
  nuclei that minimises the variance is 0.47 to 0.50, against B's 0.44. B is within 0.6 per cent of that optimum, so
  the recommendation stands, but the sentence is not to be cited as its reason.
- The ambient RNA that B brings in and the cerebellar ambient that it halves are right in direction, and the sizes
  change the reading: cerebellar granule-cell RNA is 3.4 per cent of the reads of HPA's 11 nuclei, and choroid plexus
  RNA about 1.1 per cent of the other 31 nuclei's reads, so pooling removes more ambient RNA than it adds; and no
  gene's class weight moves by ambient RNA under any option.
- "The factor moves by under 4 per cent between subsets and depths" holds at the depths measured here; the factor does
  depend on depth (0.971 at the depth of HPA's 11 nuclei, 0.821 at 100,000 reads), which this record did not say.
- The constant 1.0756, "measured and not explained" in sections 0 and 8, is the geometric mean of the 832 clusters'
  TMM values.
