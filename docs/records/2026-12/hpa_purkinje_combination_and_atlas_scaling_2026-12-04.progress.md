# Progress log: combining for `purkinje_neuron`, and the scaling of the atlas-derived classes (4 December 2026)

Fable pass (model `claude-fable-5-2`) for decision 9.155 (amendment item 37b). Report:
`docs/records/2026-12/hpa_purkinje_combination_and_atlas_scaling_2026-12-04.md`. Appended after every source read
or measurement. Nothing here is ruled or built.

## Step 1 (4 December 2026): start

- Worktree branch `worktree-agent-ac5d454e7e8a82bf7`, at `1442d68`.
- Next: read `docs/records/2026-12/hpa_cluster_type_classes_2026-12-03.md` and
  `docs/records/2026-12/hpa_siletti_monotone_2026-12-04.md` with its progress log, in full.

## Step 2 (4 December 2026): the two earlier records read in full

- Read `docs/records/2026-12/hpa_cluster_type_classes_2026-12-03.md` (sections 0 to 10),
  `docs/records/2026-12/hpa_siletti_monotone_2026-12-04.md` (sections 0 to 8) and its progress log (steps 1 to 11), and
  `mechanistic_pathway_learning/graph/siletti_cluster_classes.py`.
- Showed, for this pass: H = cerebellum c-16 (11 nuclei, 565,070 reads); cluster 314 = 42 nuclei, 1,285,455 reads on
  HPA's genes; R = 314 minus H (31 nuclei, 720,385 reads), found by subtraction. The monotone record's claim to check:
  "under counting noise the minimum-variance estimate of a shared rate is the pooled count", beside its own z variance
  of 3.67 between H and R. The claim is conditional on counting noise only; with a between-set spread the optimum
  weighting need not be the pooled count. To be measured.
- The 3 December record's section 6 chose the mean over the HPA brain classes as the trimmed-mean reference on the
  ground that one reference for all atlas-derived classes keeps a difference of reference from reading as a
  difference between populations. It did not compare that reference with HPA's own (the gene-wise median of the 832
  clusters); the per-cluster file was then "not proposed as an input".
- Next: read `peripheral_cell_classes.py` (`scaled_to_ncpm`, `trimmed_mean_scale_factor`, `hpa_brain_pseudobulk`),
  the 4 December scripts, and decision 9.155 and item 37b for which classes stay atlas-derived.

## Step 3 (4 December 2026): the code, the earlier scripts, the registration and the authors' tables read

- Read `mechanistic_pathway_learning/graph/peripheral_cell_classes.py` (`hpa_brain_pseudobulk`, `scaled_to_ncpm`),
  `brain_expression_descriptors.py` (`hpa_cell_class_table`: a class is the largest nCPM over its types;
  `trimmed_mean_scale_factor`: trims 0.30 of log ratios and 0.05 of abundance, genes at 1 or more in both, no
  weights), `brain_expression_weights.relative_expression_weights` (x / (max + 1)), and the 4 December scripts
  `common.py`, `03_purkinje_split.py`, `05_purkinje_options.py`, `06_other_classes.py` with their outputs.
- Read item 37b of `docs/preregistration.md` (lines 2874 to 2895): the atlas-cluster classes it rules are serotonergic
  (397), Purkinje (314), medial habenula (334), histaminergic (432) and the forebrain cholinergic class split in
  three (subclusters of cluster 400). Decision 9.76 added noradrenergic (398); the dopaminergic class was cluster 395.
  Row 9.155 of `docs/open_decisions.md` does not yet carry the class rulings; `grep` for "37b.2" finds only the
  4 December record. So "the rulings so far" are item 37b, 9.76, and the 3 December record's decisions on the
  owner's delegation, none of the last recorded as a ruling in the decision log.
- Read the authors' `cluster_annotation.xlsx`, `subcluster_annotation.xlsx` and `dissections.xlsx` (saved 28 November
  2026, `data/raw/public_pages/fable_2026-11-28/siletti_reread/pages/linnarsson_adult_human_brain_2b5aa12/`):
  cluster 314 is one subcluster (21); donors H19.30.001 29 nuclei, H19.30.002 9, H18.30.002 4, H18.30.001 0; top
  dissections CBV (cerebellar vermis) 23.8%, PnAN 21.4%, MoAN 16.7%; DoubletFinder score 0.081; fraction unspliced
  0.691; fraction mitochondrial 0.0030. The table gives donors per cluster, not per dissection, so which donors gave
  HPA's 11 nuclei cannot be read from it.
- The per-nucleus file of the Miscellaneous supercluster is not on disk (only `supercluster_splatter.h5ad` and 15
  dissection files, none cerebellar, pontine or medullary). Its CELLxGENE version id is not recorded anywhere on
  disk, and the listing that would give it is on `api.cellxgene.cziscience.com`, which the owner ruled a requested
  block on 16 November 2026 (`experiments/read_public_page.py`, `REQUESTED_BLOCK_HOSTS`). Not requested. So donor
  and per-nucleus measurements are not possible in this pass; said in the record.
- SHA-256 verified today: type table `b24e46d48e12a8c2944cfe3c48191d62b1c93f207cd8f78d6a942d5ed7870edf`; aggregate
  loom `98e60952faecbdefd9d3461fef9930b1f158be2c8dc3dd0d8887243d213ae129`; HPA per-cluster zip
  `6bf4803512ab8cd39d851b11e938ff2d9bc16ca2f1e9b9934968b6dba4bbc1d6`; its parquet copy `a01e50fd...148b94b`.
- A folder `data/raw/public_pages/fable_2026-12-04/hpa_per_cluster_file_licence/` exists in the main checkout with
  pages saved today by another pass. No record of it is on this branch; not read as a finding here.
- Next: script 01, the ways of combining H and R as one family (weight on the 11 nuclei), with counting variance,
  between-set spread by depth, and the optimum weight.

## Step 4 (4 December 2026): the linear combinations are one line, and the earlier "minimum variance" sentence checked

- Script `hpa_purkinje_combination_and_atlas_scaling_2026-12-04/01_combination_family.py`, output
  `01_combination_family.txt` beside it; tables `01_spread_by_depth.tsv`, `01_profiles.tsv` under
  `data/raw/public_pages/fable_2026-12-04/hpa_purkinje_combination_and_atlas_scaling/outputs/` (main checkout,
  untracked). Inputs: HPA per-cluster file (`6bf48035...bbc1d6`), aggregate loom (`98e60952...3ae129`), type table
  (`b24e46d4...870edf`). Measured 4 December 2026, on no graph.
- Showed: B is exactly 0.4389 x nCPM(H) + 0.5790 x nCPM(R) (to 1e-11). So every linear combination is a weight a on
  H's 11 nuclei: H 1, the mean of H and B 0.72, the mean of H and R 0.5, B 0.44, three region datasets 0.33,
  nuclei-weighted 0.26.
- Counting variance relative to B's: H 2.275, mean of H and B 1.318, mean of H and R 1.015, three datasets 1.046,
  nuclei-weighted 1.128.
- Spread between H and R beyond counting (sd of the log ratio, natural log): 0.13 to 0.41 depending on depth bin and
  estimator (robust 0.13 to 0.35, plain 0.16 to 0.41); z variance rises from 1.93 (20 to 50 pooled reads) to 73.6
  (5,000 or more). So at 200 reads or more the between-set spread exceeds the counting spread.
- The earlier record's sentence "under counting noise the minimum-variance estimate of a shared rate is the pooled
  count" holds only for counting noise. With the measured spread and a symmetric effect per set, the best weight on H
  is 0.47 to 0.50, not 0.44. The cost of B against that optimum is 0.4 to 1.5 per cent of variance (summed over
  genes with 20 reads or more: B 1.004 to 1.006, E 1.002 to 1.004, H 2.10 to 2.13, M 1.24 to 1.25). So the sentence
  was incomplete and the conclusion it supported moves by almost nothing.
- E against B gene by gene: within 0.864 to 1.139 for every gene; 1.3 per cent of well-measured genes beyond
  1.1-fold, none beyond 1.25-fold. M against B: 0.5 to 1.64; 7.5 per cent beyond 1.25-fold.
- Y-linked genes are read in both H and R at like rates (UTY 166 and 192 per million, USP9Y 320 and 350), so donor
  sex does not separate the sets.
- Next: script 02, ambient RNA: how much of each set is the surrounding tissue's RNA, and what each combination does
  with it, including the non-linear ones (geometric mean, minimum).

## Step 5 (4 December 2026): ambient RNA and every option as the class column

- Script `02_ambient_and_estimators.py`, output `02_ambient_and_estimators.txt`; tables `02_estimators.tsv`,
  `02_estimators_per_gene.tsv` under the outputs folder. Same three files, measured 4 December 2026, on no graph; the
  class table is the 18-class stand-in of the 3 December mapping.
- Ambient, estimated from the 100 strongest marker genes of a neighbouring cell type that the less contaminated set
  shows Purkinje cells do not carry: cerebellar granule-cell RNA is 3.4 per cent of H's reads and 0.4 per cent of
  R's (1,042 against 145 marker reads). Brainstem sources differ little between the sets by this estimate
  (oligodendrocytes 0.54 and 0.68 per cent, choroid plexus 0.53 and 0.61, astrocytes 1.04 and 0.98), which means the
  marker sets hold genes Purkinje cells express a little of; from TTR alone (step 6) choroid plexus RNA is about 1.1
  per cent of R's reads and none of H's. Mitochondrial genes are 0.16 per cent of H's reads and 0.50 of R's. So the
  largest measured contaminant is the granule-cell RNA in HPA's own 11 nuclei, not the brainstem RNA in the other 31.
- No option has a gene where modelled ambient RNA (granule in H, oligodendrocyte and choroid plexus in R) is half
  the value or more and the Purkinje weight reaches 0.2 or another class's weight falls by 0.2: 285 such genes by
  value in H, 221 in M, 159 in E, 172 in B, and 0 of them matter in the weights, because each contaminating cell type
  is a class in the table and holds the maximum.
- E and B give the same weights: no gene differs by more than 0.2 in the Purkinje weight or any other class's.
  M against B: 282 genes (Purkinje) and 35 (another class). H against B: 1,430 and 187 (as the earlier record).
- Non-linear combinations that use H and R as two replicate sets: G (geometric mean) and MIN (the lower). Both set
  to zero every gene with no read in one set: 7,739 zeros against B's 5,500 and H's 6,902; genes at 1 nCPM or more
  11,841 against B's 14,080. MIN reads 0.864 of B at the median of well-measured genes (0.899 from counting noise
  alone), G 0.980 (0.976). They do remove one-sided ambient (TTR 0, FAT2 0; RELN 10.0 and 1.8 against 25.1 in B)
  and cut the genes where Purkinje is the top class on 3 reads or fewer from 159 (B) to 31 (G) and 25 (MIN).
- Next: boundary, donor, thin genes, depth dependence of the factor.

## Step 6 (4 December 2026): boundary, donor, the genes a two-set rule removes, depth dependence of HPA's factor

- Script `03_boundary_donor_thin.py`, output `03_boundary_donor_thin.txt`. Same files plus the authors'
  `cluster_annotation.xlsx` (saved 28 November 2026). Measured 4 December 2026, on no graph.
- Boundary: one tfap2b+ inhibitory nucleus of R's mean depth would bring about 8.9 reads of TFAP2B, SLC6A5 and PAX2
  together (rates from HPA's cerebellar clusters of that type); R has 0 (Poisson probability 0.0001). So the 31 hold
  not even one nucleus of the type HPA's regional clustering put them with.
- Choroid plexus RNA from TTR alone: TTR is 3.9 per cent of the pons and medulla choroid plexus clusters' reads and
  423 per million of R's, so about 1.1 per cent of R's reads; 0 reads in H.
- The authors' cluster table: cluster 314's DoubletFinder score 0.081 is above 89.8 per cent of the 461 clusters
  (median 0.036); its top-donor fraction 0.690 above 86.8 per cent (median 0.456); mitochondrial fraction 0.0030,
  below 88 per cent of clusters. H's 11 nuclei hold between 0 and 11 nuclei of the donor who gave 29; R's 31 between
  18 and 29. Nothing on disk narrows that.
- The 2,239 genes non-zero in B and zero under a rule needing reads in both sets: 1,308 have 1 read in B, 464 two,
  192 three, 257 four to ten, 18 more than ten (TTR 0/305, ZNF521 32/0, FAT2 14/0 ...). A random split of one
  profile at these depths gives 1,976 one-sided genes; so about 260 of the 2,239 are more than chance.
- HPA's factor falls as a profile gets thinner: cluster 314 thinned to 1,000,000 reads 0.991 of its full-depth
  factor, to H's 565,070 0.971, to 250,000 0.927, to 100,000 0.821, to 76,849 (the Schwann type's depth) 0.761. So
  HPA's method under-scales a thin cluster, by about 3 per cent at H's depth; a finding about every thin HPA type,
  outside the two questions and recorded for the session.
- Next: question 2, script 04: the scaling routes for the atlas-derived classes.

## Step 7 (4 December 2026): question 2, the scaling routes measured

- Script `04_atlas_scaling_routes.py`, output `04_atlas_scaling_routes.txt`; table `04_routes.tsv` under the outputs
  folder. Same three files; the repository's `trimmed_mean_scale_factor` imported from this worktree at `1442d68`.
  Measured 4 December 2026, on no graph; class table = the 18-class stand-in.
- The constant of HPA's factor is explained: 1.07560 is the geometric mean of the 832 clusters' TMM values. So HPA's
  nCPM is counts per million divided by (TMM / geometric mean of TMM over the release's clusters). The earlier
  record left the constant unexplained.
- Route C (the repository's) applied to HPA's own 832 clusters, which are nCPM already, would multiply them by a
  median 1.292 (5th to 95th percentile 1.171 to 1.390) against the mean of the 18 classes, and HPA's 48 types by
  1.145 to 1.472. Against the mean of the 48 types: clusters 1.130, types 1.018 to 1.268. So the offset is a property
  of the reference, not of the atlas clusters.
- Against the gene-wise MEDIAN of the 48 types the repository's trimmed mean gives the ten atlas clusters 0.983 to
  1.011 of HPA's own method (397 0.990, 334 0.999, 400 0.985, 314 1.011), and HPA's own clusters a median 0.998
  (0.916 to 1.052). Against the median of the 18 classes: 1.073 to 1.105.
- Route C's scalar depends on the class table: for cluster 397, 1.4192 with 18 classes, 1.4412 without schwann_cell,
  1.4903 without the four new classes, 1.5956 with ten columns, 1.2350 if a class were the mean over its types.
- A mixture (all 832 clusters' reads pooled) by route C reads 1.390 times HPA's method against the 18-class mean. So
  the offset is not specific to single clusters; the peripheral classes, scaled against the same reference from bulk
  brain samples, were not measured here and may carry a like offset.
- Weights, with 397, 334 and 400 added to the 18 classes: under C against B the atlas class's own weight is higher by
  more than 0.1 for 5,101, 5,667 and 4,687 genes and by more than 0.2 for 127, 486 and 46; some HPA class's weight
  falls by more than 0.1 for 894 genes and by more than 0.2 for 116; the top class changes for 1,308 of 18,568
  genes, every one of them to an atlas class.
- The same nuclei by the two routes: cluster 397 by HPA's method against HPA's pons c-25, median ratio 1.004; 334
  against thalamus c-36 1.003 (median absolute log2 deviation 0.014); 400 against basal ganglia c-45 0.997. By route
  C the atlas cluster reads 1 / 0.791, 1 / 0.774 and 1 / 0.791 of HPA's own cluster of the same nuclei.
- Next: one more combination for question 1, the repository's own pooling rule (a class is the largest value over
  its members), with H and cluster 314 as two members; then write the record.

## Step 8 (4 December 2026): two more combinations, and the record written

- Script `05_two_members_and_switch.py`, output `05_two_members_and_switch.txt`. Same files, measured 4 December
  2026, on no graph.
- X (H and cluster 314 as two members of a class, the larger value taken, the repository's rule for a class): 810
  genes where another class's weight falls by more than 0.2 (B 618, H 720); Purkinje top class for 1,442 genes; X is
  above B by more than 1.25-fold for 2,956 genes. SW (H above 3 reads, else B): 705 and 1,282; 634 Purkinje weights
  differ from B by more than 0.2.
- Dropping R from B moves 1,430 Purkinje weights by more than 0.2 (183 among genes with more than 10 reads in both
  sets); dropping H from B moves 818 (107).
- A check for the record: HPA's Purkinje read counts are recoverable from the pinned type table alone (published
  value / 2.386, rounded) for every gene but one, which is off by one read.
- The record is written: sections 0 to 11. Both documents registered in `configs/documentation_registry.json`; the
  pattern `docs/hpa_purkinje_combination_and_atlas_scaling_*.md` added to the physiology-graph topic of
  `experiments/generate_docs_index.py`, beside the monotone record's.
- Next: the generators, the full suite, the commit. Not pushed.

## Step 9 (4 December 2026): generators, suite, commit

- Ran, with `PYTHONPATH=.`, `generate_status.py`, `generate_decision_history.py`, `generate_amendment_history.py`,
  `generate_registered_core.py`, `generate_file_index.py` and `generate_docs_index.py`. Kept `docs/status.md`,
  `docs/file_index.md` and `docs/README.md`, which list the two new documents; restored
  `docs/decision_history.md`, `docs/amendment_history.md` and `docs/registered_core.md`, which changed in their
  "Generated by" line only.
- Full suite (`set -o pipefail; PYTHONPATH=. python -m pytest -q -p no:cacheprovider -x`): passed.
- Committed on the worktree branch `worktree-agent-ac5d454e7e8a82bf7`. Not pushed. `docs/open_decisions.md`,
  `docs/preregistration.md`, the registered rules and the mapping code are untouched.
- The model stayed on Fable 5.2 throughout; no fallback.
- For the owner: section 9 of the record.
