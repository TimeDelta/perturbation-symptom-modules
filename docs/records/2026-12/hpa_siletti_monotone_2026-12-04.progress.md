# Progress log: is the relationship between HPA's nCPM and the Siletti atlas cluster values monotone (4 December 2026)

Working log of the Fable pass (Fable 5.2, `claude-fable-5-2`) behind `hpa_siletti_monotone_2026-12-04.md`. Appended
after every source read or measurement. Scripts, outputs and saved pages:
`data/raw/public_pages/fable_2026-12-04/hpa_siletti_monotone/` in the main checkout (git does not track it); copies of
the scripts are in `docs/records/2026-12/hpa_siletti_monotone_2026-12-04/`.

## Step 1. Read the earlier pass (4 December 2026)

- Read `git show noradrenergic-check:docs/records/2026-12/hpa_cluster_type_classes_2026-12-03.md` sections 0 to 3 and
  the earlier pass's `scripts/load.py` and `scripts/final_mapping.py` under
  `data/raw/public_pages/fable_2026-12-03/hpa_cluster_type_classes/scripts/`.
- Showed: the pinned HPA table is loaded by `load.load()`; the per-cluster HPA file is saved as
  `pages/6bf4803512ab8cd3.txt` (a zip, 832 clusters with read counts and nCPM); the atlas side is
  `data/raw/siletti_cluster_aggregate/adult_human_20221007_Pool_Clean.agg.loom`.
- Next: read sections 5 and 10 and the earlier progress log for how the loom was read and which HPA type each of the
  ten atlas clusters was matched to.

## Step 2. How each side is normalised, from the providers' own text and the repository's reader (4 December 2026)

- Read HPA's method page as saved by the earlier pass on 3 December 2026
  (`data/raw/public_pages/fable_2026-12-03/hpa_cluster_type_classes/pages/a23caf9768c12232.html`, address
  `https://www.proteinatlas.org/humanproteome/brain/cell+type/method`, SHA-256 `a23caf97...`), section "Data
  Normalisation": "single nuclei counts were aggregated into pseudobulk profiles: raw counts per gene were averaged
  across all cells within a cluster, generating 832 pseudobulk-profiles. We filtered the data for protein-coding genes
  only (n= 20162), which were then further scaled to counts per million (CPM) ... The pCPM values were then TMM
  normalized ... by applying the TMM implemented in NOISeq (v2.46.0), specifying refColumn = "median",
  logratioTrim = 0.3, sumTrim = 0.3, and doWeighting = FALSE. Clusters containing 10 cells or less were excluded
  previous to TMM normalization factor estimation and were assigned a factor of 1." "Data Integration": cell-count
  weighted mean of the clusters of one type inside one region dataset, then "The same cell types in different datasets
  were averaged across datasets". "Data Overview": "The entire filtered snRNA-seq dataset (~3 million nuclei) was
  downloaded from the CellxGene browsing tool"; "Nuclei Filtering": droplets over 1% haemoglobin counts or over 10%
  mitochondrial counts removed; MALAT1 and mitochondrial genes are excluded from the clustering features (not said of
  the pseudobulk).
- Read `mechanistic_pathway_learning/graph/siletti_cluster_classes.py`: the aggregate's matrix is the mean UMI count
  per nucleus per cluster over 59,480 gene rows; column / column sum * 1e6 is the cluster's counts per million.
- Read the authors' `cluster_annotation.xlsx` saved on 28 November 2026
  (`data/raw/public_pages/fable_2026-11-28/siletti_reread/pages/linnarsson_adult_human_brain_2b5aa12/`): cluster 314
  is "Misc_314", supercluster Miscellaneous, subtype CB-PURK, 42 nuclei, regions "Medulla: 35.7%, Pons: 33.3%,
  Cerebellum: 26.2%", dissections "Human CBV: 23.8%, Human PnAN: 21.4%, Human MoAN: 16.7%", donors 9/29/4/0, total
  UMI 38,316.9 per nucleus. The other nine are Splatter clusters.
- Read the per-cluster HPA file through the earlier pass's parquet (`scripts/brain_cluster.parquet`): columns Gene,
  Gene name, Brain region, Cluster, Cell type, Read count, nCPM; 832 clusters, 19,580 genes. Purkinje is one cluster,
  cerebellum c-16, 565,070 reads. So HPA and the atlas aggregate are the same UMI counts of the same experiment:
  the candidate differences are which nuclei, which genes are in the denominator, and one scalar per cluster.
- Showed: no difference of platform or chemistry exists between the two sources. Next: measure whether nCPM is
  exactly a scalar times read count within a cluster (step 3), then compare read counts with the aggregate's totals.

## Step 3. nCPM is one scalar per cluster times the read count, and the scalar is HPA's TMM factor (measured 4 December 2026)

- Script `scripts/01_normalisation.py`, output `outputs/01_normalisation.txt` and
  `outputs/01_ncpm_factor_per_cluster.tsv`. Input: HPA's per-cluster file (version 26.0, SHA-256 `6bf48035...bbc1d6`),
  832 clusters by 19,580 genes. No graph involved.
- Showed: in every cluster nCPM = factor * (read count / cluster's total reads over the 19,580 genes * 1e6), to within
  the 0.05 rounding of the published one decimal (largest relative residual beyond rounding 0.00038; no gene has zero
  reads and a non-zero nCPM). The factor runs 0.075 to 1.701 (5th to 95th percentile 0.773 to 1.345; median 1.002);
  Purkinje (cerebellum c-16) 1.348, dopaminergic 0.919, histaminergic clusters 1.095 and 0.801.
- Showed: the factor is reproduced for all 832 clusters as 1.0756 / TMM, where TMM is the trimmed mean of M values of
  the cluster's CPM against the gene-wise median CPM over the 832 clusters, with HPA's stated trims (0.3, 0.3, no
  weighting). The ratio factor * TMM is 1.07518 to 1.07597 over all 832 (Pearson r of the logs 1.0000). The constant
  1.0756 is measured, not explained (HPA computes on 20,162 protein-coding genes and publishes 19,580).
- So an HPA value is linear in the counts, with no curve, no offset and no gene-specific term, and the factor HPA's
  method would give any other profile can be computed. Next: compare HPA's read counts with the aggregate's totals.

## Step 4. The two sources hold the same UMI counts; HPA's clusters are (near) subsets or supersets of the atlas clusters (measured 4 December 2026)

- Script `scripts/02_counts.py`, output `outputs/02_counts.txt`, `outputs/02_counts_per_pair.tsv`. Inputs: the
  per-cluster file and the aggregate loom (mean UMI per nucleus times NCells, an integer to 1e-10 for every gene).
- Identifiers: all 19,580 HPA genes are in the aggregate by Ensembl id (no version); 98.1% carry the same symbol; the
  aggregate has 59,480 rows (59,436 distinct ids), so 39,900 of its rows (lncRNA, pseudogenes, MALAT1) are in the
  atlas's counts-per-million denominator and not in HPA's. The share of a cluster's UMI on HPA's genes is 0.799 (314)
  to 0.889 (399); MALAT1 alone is 12.2% of cluster 314's UMI and 2.6% to 6.5% of the others.
- Subset test (HPA read count against atlas total UMI, gene by gene): Purkinje c-16 exceeds cluster 314 for 0 of
  19,580 genes (565,070 of 1,285,455 reads; equal for 6,337). Pons c-36 exceeds 398 for 1 gene by 1 read. The two
  histaminergic clusters together exceed 432 for 18 genes by 20 reads (68.6 of 77.5 million). Thalamus c-36 against
  334: 249 genes, 586 reads. Basal ganglia c-45 against 400: 46 genes, 78 reads. Medulla c-29 against 399: 12 genes,
  17 reads. Pons c-28 against 396: 218 genes, 9,381 reads of 18.1 million. Midbrain c-31 against 395: HPA is the
  larger (34.1 against 27.5 million; 16,366 genes exceed). The three serotonergic clusters against 397: 42.6 against
  42.2 million, 1.31 million reads in excess over 8,401 genes.
- Showed: the two "sources" are not two measurements. An HPA cluster and its atlas cluster share nuclei and therefore
  share counts exactly; what differs is the nuclei that only one of them holds. Next: split cluster 314 into HPA's
  11 nuclei and the remainder by subtraction and test whether the remainder is the same population.

## Step 5. Cluster 314 split by subtraction: the 31 nuclei outside HPA's cluster are Purkinje cells too (measured 4 December 2026)

- Script `scripts/03_purkinje_split.py`; outputs `outputs/03_purkinje_split.txt`,
  `outputs/03_purkinje_markers_H_vs_R.tsv`, `outputs/03_purkinje_H_vs_R_genes.tsv`. H = cerebellum c-16 read counts
  (11 nuclei, 565,070 reads, 51,370 per nucleus); R = cluster 314's total minus H (31 nuclei, 720,385 reads, 23,238
  per nucleus), over HPA's 19,580 genes.
- Showed: R carries the Purkinje markers at H's level or above, in counts per million H / R: PCP2 414 / 548, CALB1
  973 / 1,474, CA8 3,085 / 3,516, ITPR1 12,147 / 12,173, GRID2 61,058 / 70,301, GRM1 2,308 / 2,243; and no brainstem
  identity (SLC17A6, SLC6A5, TFAP2B, PHOX2B, HOXA5 0 reads; HOXB3 2).
- Showed: the two parts differ by more than counting noise, and the difference has structure. Variance of the
  binomial z over 6,986 genes with 20 reads or more: 3.67 (1 if one profile and Poisson); 818 genes (11.7%) 2-fold
  apart. Higher in R: mitochondrial transcripts (MT-CO2 335 / 1,167), TTR (0 reads / 305 reads), GAPDH, HSP90AB1,
  HSPA8, MBP (1 / 18 reads). Higher in H: granule-cell genes (RELN 23 / 1 reads, CADPS2 72 / 6, RBFOX3 47 / 4, FAT2
  14 / 0). Read as dissection-specific ambient RNA and a different nuclear to cytoplasmic share (an inference).
- Calibration at the same depths (binomial thinning): HPA's two histaminergic clusters, hypothalamus c-34 against
  midbrain c-44, which HPA averages into one type: z variance 6.68, 20.2% of genes 2-fold apart. Two different
  populations (dopaminergic c-31 against histaminergic c-44): 19.89, 25.7%. So H and R are closer to each other than
  the two halves of a type HPA already treats as one.
- Next: the ten pairs at type level, as the earlier pass compared them.

## Step 6. The ten matched pairs: a scalar within a pair, a different scalar per pair (measured 4 December 2026)

- Script `scripts/04_pairs.py`; outputs `outputs/04_pairs.txt`, `outputs/04_pairs.tsv`, `outputs/04_residuals.parquet`.
  HPA type nCPM (pinned type table, SHA-256 `b24e46d4...870edf`) against atlas counts per million over all 59,480
  rows. Gene span and transcript length from the var table of `data/raw/siletti_cellxgene/supercluster_splatter.h5ad`.
- Spearman over all 19,580 genes: 314 0.972, 395 0.997, 396 0.995, 397 0.986, 398 0.972, 432 0.994, 410 0.992,
  334 0.971, 400 0.975, 399 0.980 (the earlier pass's 0.957, 0.991, 0.986 were over the 2,000 most variable genes).
- Scalar (median nCPM / CPM over genes at 20 or more on both sides): 314 1.694, 395 1.082, 396 1.101, 397 1.109,
  398 1.094, 432 1.156, 410 1.013, 334 1.083, 400 1.182, 399 1.063. Where the HPA type is one cluster the scalar
  predicted from step 3's factor and the cluster's share of UMI on HPA's genes is 1.688, 1.065, 1.091, 1.075, 1.092,
  1.191, 1.058: the fitted scalar is the known one.
- No curve: median log2 residual by quintile of level, well-measured genes, stays within 0.08 of zero in every pair.
  Out-of-sample error of an isotonic fit against the scalar (log2, genes non-zero on both sides): 0.52 against 0.59
  (314), 0.30 against 0.38 (395); the gain is at the low-count end.
- Not shared: the scalar of 314 is 1.673 times the smallest; fitted on the other nine pairs it would put cluster 314
  at 0.647 of HPA's Purkinje scale. The other nine are within 0.97 to 1.15 of their leave-one-out value.
- Structure in the residuals: Spearman of residual with gene span -0.585 (432), -0.518 (410), +0.405 (399),
  +0.319 (334), -0.252 (395), +0.085 (314); mitochondrial genes median log2 residual -1.22 (314), -1.05 (396),
  0.0 (395); TTR +6.35 (334), +3.49 (397), -8.5 (398). Residuals are not shared across pairs gene by gene (largest
  pairwise Spearman 0.38, 432 with 410; -0.39, 334 with 400), so no gene-specific correction exists either.
- Next: what each way of building purkinje_neuron gives.

## Step 7. What each way of building purkinje_neuron gives (measured 4 December 2026)

- Script `scripts/05_purkinje_options.py` (run from the worktree root with `PYTHONPATH=.`); outputs
  `outputs/05_purkinje_options.txt`, `outputs/05_purkinje_options_per_gene.tsv`. No graph involved; the class table
  is the mapping the pass of 3 December decided (`final_mapping.py`), a stand-in for classes not yet built.
- Subset null: were c-16 an independent draw of 565,070 reads from cluster 314's profile, a median of 689 genes
  (minimum 632 over 200 draws) would read higher in c-16 than in 314; observed 0. HPA's 11 nuclei are inside
  cluster 314's 42.
- HPA's method applied to cluster 314's own counts (route B): factor 1.3463 (HPA's c-16: 1.3483; the remainder R:
  1.3031; 314 thinned to c-16's depth: 1.302 to 1.322). The script reproduces HPA's published Purkinje values from
  c-16's reads to 0.05 nCPM. One read is 2.39 nCPM in H and 1.05 in B.
- One scalar shared across the other nine pairs (1.097) puts cluster 314 at 0.647 of H and 0.651 of B.
- B against H in the class table: zeros 5,500 against 6,902; genes at 1 nCPM or more 14,080 against 12,678; genes
  where adding the class lowers another class's weight by more than 0.2: 618 against 720, of them resting on 3 reads
  or fewer 7 against 60. Purkinje weight moves by more than 0.2 for 1,430 genes (934 up, 496 down); 796 of them have
  3 reads or fewer in H, 260 more than 10 reads in H. Another class's weight moves by more than 0.2 for 187 genes.
- What B brings with it: TTR 0 -> 319 nCPM (weight 0.010), MBP 2.4 -> 19.9, MT-CO2 451 -> 1,079 (weight 0.115 ->
  0.275), GAPDH 98 -> 251; RELN 54.9 -> 25.1, RBFOX3 112 -> 53. Markers: PCP2 558 -> 659, CALB1 1,312 -> 1,688,
  CA8 4,159 -> 4,478, GRM1 3,111 -> 3,058.
- HPA clusters by PCP2: cerebellum c-16 558.3 nCPM (234 reads), pons c-38 201.4 (199 reads), medulla c-21 38.6
  (186 reads), both of type "tfap2b+ inhibitory"; next 6.4. R holds 395 PCP2 reads.
- Next: the same for the other classes (serotonergic, histaminergic) and the repository's present scaling route.

## Step 8. The other classes, and the repository's present scaling route (measured 4 December 2026)

- Script `scripts/06_other_classes.py` (worktree root, `PYTHONPATH=.`); outputs `outputs/06_other_classes.txt`,
  `outputs/06_scalars_B_vs_C.tsv`.
- Route C (`trimmed_mean_scale_factor`, defaults, as `siletti_cluster_classes.py` scales a cluster) against route B
  (HPA's own method), all ten clusters: with the mean over the 18 class columns of the decided mapping as reference C
  is 1.260 to 1.308 times B; with the mean over the 48 types 1.108 to 1.154 times B. For 395 the type-mean factor on
  counts per million over HPA's genes is 1 / 1.078 = 0.928, the draft's 0.924 of 28 November.
- Serotonergic: the type is the plain mean of its three clusters' nCPM (largest difference 0.07). Against cluster 397
  by HPA's method: pons c-25 MAD of log2 ratio 0.033 and 0.04% of genes beyond 2-fold; mean of the two raphe clusters
  0.071 and 0.26%; the type 0.153 and 1.72%; amygdala c-47 0.362 and 13.0%. The type's residual has Spearman 0.921
  with log2(c-47 / 397); of 98 genes where the type is 2-fold or more above 397, 95 have c-47 above both raphe
  clusters. LHX6: type 44.9, 397 0.0, c-47 134.6; the best monotone map of 397 onto the type gives LHX6 0.2 and
  leaves 1,439 of 16,468 genes 2-fold or more off. c-25 + c-37 exceed 397 for 2,125 genes by 310,968 of 39.8
  million reads (0.8%): the raphe clusters are cluster 397's nuclei with a small exchange.
- Histaminergic: the type is the plain mean of c-34 and c-44 (largest difference 0.05). Against 432 by HPA's method:
  c-34 MAD 0.046, c-44 0.272, the type 0.106; the type's residual has Spearman 0.936 with log2(c-44 / c-34). One read
  is 0.018 nCPM in c-34 and 0.121 in c-44; zeros 2,736 in the type and 1,770 in 432.
- Cluster 314's other 31 nuclei in HPA's release: R exceeds pons c-38 + medulla c-21 reads for 53 genes by 512 of
  720,385 reads, so they sit in those two clusters, both typed "tfap2b+ inhibitory" (twelve clusters, which the
  decided mapping sends to `other_inhibitory_neuron`). The type reads PCP2 11.7, CALB1 39.6, CA8 87.3 nCPM; PCP2's
  weight in `other_inhibitory_neuron` is 0.021.
- HPA's licence page as saved by the noradrenergic check on 3 December 2026
  (`fable_2026-12-03/noradrenergic_medullary_check/licence/7d4ce882abeaa0eb.html`) was looked at, not re-verified.
- Next: literature on what normalisation can and cannot remove; then write the record.

## Step 9. Literature on what a scaling normalisation is (4 December 2026)

- Read through the PubMed connector: the PubMed records of `robinson2010scaling` (PMID 20196867) and
  `bakken2018single` (PMID 30586455), and the full text of the first from PMC (PMC2864565). Sentences transcribed
  to `pages/pubmed_connector_fulltext_sentences_2026-12-04.txt`. Both are already in `docs/references.bib`; no entry
  is added or changed.
- Showed: TMM gives one scaling factor per sample, estimated "under the assumption that the majority of them are not
  DE", and exists because "the proportion of reads attributed to a given gene in a library depends on the expression
  properties of the whole sample". That is why the factor is a property of the cluster (1.35 for Purkinje, whose
  GRID2 alone is 6% of reads) and cannot be shared across clusters.
- Text addressed to an AI assistant: each connector reply carried a notice headed "Important Legal Requirement".
  Reported in the record; not acted on as an instruction.
- No permission request was made and none was left unanswered; no page was fetched from the web in this pass (HPA's
  pages were read from the copies the pass of 3 December saved).
- Next: write the record, copy the scripts, register, commit.

## Step 10. The split of cluster 314 against gene span (measured 4 December 2026)

- Script `scripts/07_split_span.py`, output `outputs/07_split_span.txt`. Over the 6,986 genes with 20 reads or more:
  Spearman of log2(H / R) with gene span 0.101, with transcript length 0.055; mitochondrial genes median log2(H / R)
  -1.75 (11 genes), ribosomal protein genes 0.08 (64 genes). A weak span trend; the mitochondrial difference is large.

## Step 11. Written, registered, committed (4 December 2026)

- The record `hpa_siletti_monotone_2026-12-04.md` is written (sections 0 to 8). Scripts, their text outputs and the
  transcribed sentences are copied to `docs/records/2026-12/hpa_siletti_monotone_2026-12-04/`; the larger tables
  (`01_ncpm_factor_per_cluster.tsv`, `03_purkinje_H_vs_R_genes.tsv`, `05_purkinje_options_per_gene.tsv`,
  `04_residuals.parquet` and the smaller .tsv files) stay under `outputs/` in the main checkout.
- Both documents are registered in `configs/documentation_registry.json`; `experiments/generate_docs_index.py` gives
  them the topic "The physiology graph" by the pattern `docs/hpa_siletti_monotone_*.md`.
- As instructed: not pushed, the page generators not run (so `docs/README.md`, `docs/file_index.md` and
  `docs/status.md` do not list the record yet and the tests that check those pages will fail until the session
  regenerates them), `docs/open_decisions.md` not touched.
- The model stayed on Fable 5.2 throughout; no fallback.
- For the owner: section 0 of the record; the choice between B and H for `purkinje_neuron`; whether the per-cluster
  file becomes an input; the finding of section 6 on the present scaling route.
