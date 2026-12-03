# Progress log: is there a clean medullary noradrenergic or adrenergic cluster in HPA's per-cluster file? (3 December 2026)

A follow-up to the Fable pass on decision 9.155 (`hpa_cluster_type_classes_2026-12-03.md`). On Fable (Fable 5.2,
`claude-fable-5-2`, no fallback). The finding is written as a dated addition at the end of that record. Worktree
`.claude/worktrees/noradrenergic-check`, branch `noradrenergic-check`, from `origin/hpa-9155-wip` at `183dba2`.

## Log

1. Read the 9.155 record (sections 1, 2, 5, 8, 9) and its B3 paragraph. The per-cluster file is source C:
   `rna_single_nuclei_brain_cluster.tsv.zip`, saved in the main checkout at
   `data/raw/public_pages/fable_2026-12-03/hpa_cluster_type_classes/pages/6bf4803512ab8cd3.txt` (SHA-256
   `6bf48035...bbc1d6`, re-verified now with sha256sum), with the predecessor's parquet copy beside its scripts
   (`scripts/brain_cluster.parquet`; 16,290,560 rows; columns Gene, Gene name, Brain region, Cluster, Cell type,
   Read count, nCPM; 22 regions). Its licence was not verified by the predecessor (record section 9). Next: list the
   medulla and pons clusters and read the catecholaminergic markers in each.
2. Measurement, 3 December 2026, on source C (HPA version 26.0 per-cluster file, no graph involved). Script
   `data/raw/public_pages/fable_2026-12-03/noradrenergic_medullary_check/scripts/markers.py` (main checkout,
   untracked), table `scripts/markers_by_cluster.csv` (832 clusters, 25 marker genes, read totals). Of the 832
   clusters, five read DBH at 5 nCPM or more or SLC6A2 at 20 or more: pons c-36 (HPA's noradrenergic type, the LC)
   and four medulla clusters all labelled "brainstem vglut2+ excitatory":
   - medulla c-29: DBH 116.1, SLC6A2 44.0, TH 127.0, PNMT 61.3, PHOX2B 79.5, PHOX2A 1.7, DDC 1.1, SLC18A2 49.8,
     SLC17A6 200.5, GAD1 1.7, SLC6A5 0.7; 6,814,368 reads.
   - medulla c-30: DBH 66.3, SLC6A2 47.4, TH 174.0, PNMT 45.0, PHOX2B 87.2, PHOX2A 37.2, DDC 10.1, SLC18A2 125.1,
     SLC17A6 192.5, GAD1 1.6; 10,403,882 reads.
   - medulla c-45: DBH 18.1, TH 90.7, PNMT 0.0, SLC6A2 0.0, PHOX2B 96.7, SLC17A6 177.3; 459,880 reads (thin).
   - medulla c-24: DBH 5.6, SLC6A2 23.0, TH 7.9, PNMT 8.9, PHOX2B 65.7, SLC17A6 206.8.
   - for comparison pons c-36: DBH 171.5, SLC6A2 476.4, TH 309.6, PNMT 17.5, PHOX2B 98.7, PHOX2A 85.5, DDC 31.6,
     SLC18A2 694.4, SLC17A6 15.3.
   No pons cluster other than c-36 and no spinal cord or midbrain cluster reads DBH at 5 or more. PNMT is highest of
   all 832 clusters in medulla c-29 (61.3) and third in c-30 (45.0); astrocyte clusters read 20 to 47.
   So no medullary cluster has the catecholaminergic markers with SLC17A6 low: the two candidates carry SLC17A6 near
   200. Open question before calling them "not clean": whether SLC17A6 in medullary catecholaminergic neurons is
   physiology (C1 and A2 neurons are reported to carry VGLUT2) rather than admixture. Next: nuclei counts, the genes
   most specific to c-29 and c-30, and literature for A1/A2/C1/C2 identity and VGLUT2 coexpression.
3. Measurement on source C, the genes most specific to each candidate (ratio to the highest of the other 831
   clusters, genes at 20 nCPM or more): medulla c-29 GFRAL 179/18, NPFF 654/111, PNMT 61/47; DBH rank 2 of 832, PNMT
   rank 1, SLC6A2 rank 3, SLC17A6 rank 60. Medulla c-30: PRLH 58/4, NPY 379.0 (rank 12); DBH rank 3, PNMT rank 3,
   SLC6A2 rank 2, SLC18A2 rank 7, SLC17A6 rank 68. Spearman (2,000 most variable genes, log) of c-29 and c-30 with
   pons c-36: 0.843 and 0.880; their nearest clusters are other medulla vglut2 clusters (c-12 0.929, 0.932).
   Nuclei counts, from HPA's data page saved by the predecessor (`pages/d6cf801a98c28b0c.html`, its cluster table):
   medulla c-29 478, c-30 427, c-24 608, c-45 25; pons c-36 142.
4. Measurement, 3 December 2026, per nucleus, on the authors' own data: `data/raw/siletti_cellxgene/supercluster_splatter.h5ad`
   (CELLxGENE, pinned in `scripts/fetch_raw_sources.sh`; 291,833 nuclei, raw UMI counts), cluster 398 = 2,093 nuclei,
   17 subclusters. Scripts `scripts/splatter_398.py`, `scripts/splatter_398_tab.py`; tables
   `scripts/cluster398_nuclei.parquet`, `scripts/cluster398_subclusters.csv`. The same nuclei as HPA's, so a check of
   what the pseudo-bulk hides, not an independent source.
   - Subcluster 872 (122 nuclei, 105 from the parabrachial dissection) IS the locus coeruleus: DBH in 95% of nuclei,
     SLC6A2 98%, SLC17A6 12% (2.5% at 2 UMI or more); DBH 177.3, SLC6A2 472.8, SLC17A6 3.5 counts per million, which is
     HPA's pons c-36 (171.5, 476.4, 15.3). So cluster 398 contains the LC as one subcluster.
   - Medullary catecholaminergic subclusters: 1533 (152 nuclei: DBH 41%, TH 63%, PNMT 32%, SLC6A2 53%, SLC18A2 93%,
     NPY 53%, SLC17A6 84%; CPM DBH 58.3, PNMT 88.7, SLC6A2 105.3, SLC18A2 267.3, SLC17A6 98.7), 1536 (208: DBH 33%,
     TH 55%, PNMT 20%, SLC6A2 0%, SLC18A2 2%, PRLH 15%, GAD2 37%, SLC17A6 91%; CPM DBH 73.4, SLC17A6 258.6), 1534
     (87: DBH 21%, SLC6A2 30%, SLC18A2 61%, SLC17A6 86%). The other 13 subclusters read DBH in 2% of nuclei or fewer
     (1542 is TH without DBH; 1532 is CHAT in 72%).
   - Coexpression: of the 161 DBH-positive nuclei outside subcluster 872, 89.4% carry SLC17A6 (78.3% at 2 UMI or
     more); of 111 SLC6A2-positive, 82.9%; of 66 with PNMT at 2 UMI or more, 87.9%. So in these human nuclei the
     medullary catecholaminergic neurons themselves carry VGLUT2: SLC17A6 there is not admixture alone.
   - The pool of 1533 + 1534 + 1536 (447 nuclei) reads DBH 59.2, TH 159.2, PNMT 47.1, SLC6A2 57.2, SLC18A2 138.2,
     NPY 336.8, PRLH 50.4, SLC17A6 171.2 CPM, against HPA medulla c-30 (427 nuclei): 66.3, 174.0, 45.0, 47.4, 125.1,
     379.0, 58.2, 192.5 nCPM. So c-30 is, to a close reading, those three subclusters. Inference from the match; HPA
     publishes no nucleus-to-cluster table that was read.
   Next: where c-29 (GFRAL, NPFF, DBH 116) sits in the atlas: scan the whole Splatter file for DBH by cluster.
5. Measurement, same day, whole Splatter file scanned for 15 genes (`scripts/splatter_scan.py`,
   `scripts/splatter_markers.parquet`). DBH at 2 UMI or more: cluster 398 220 nuclei, cluster 399 124, no other cluster
   above 6. So the medullary DBH nuclei are in atlas clusters 398 AND 399 (399: 1,007 nuclei). Cluster 399 subclusters:
   874 (138 nuclei, all medulla: DBH 300.1 CPM in 71% of nuclei, GFRAL 517.0, NPFF 536.4, SLC6A2 112.9, SLC18A2 1.3,
   SLC17A6 316.6 in 97%), 873 (160: PNMT 136.5, NPFF 1,375.0, DBH 0.0), 881 (138: DBH 40.7, SLC6A2 118.5, SLC18A2 2.9,
   SLC17A6 268.9), 871 (105: DBH 55.8, TH 207.5, SLC18A2 220.9, GAD2 509.9, SLC17A6 36.8).
   - The pool 874 + 873 + 881 + 871 (541 nuclei) reads DBH 105.1, TH 112.9, PNMT 53.9, SLC6A2 57.1, SLC18A2 49.5,
     SLC17A6 199.5, GFRAL 150.8, NPFF 567.8, GAD2 110.7, DDC 1.1 CPM against HPA medulla c-29 (478 nuclei): 116.1,
     127.0, 61.3, 44.0, 49.8, 200.5, 179.1, 653.9, 109.9, 1.1 nCPM. So c-29 is, to a close reading, four subclusters
     of atlas cluster 399 (inference from the match).
   - Share of nuclei with DBH or SLC6A2 detected: c-30-like pool (1533+1534+1536) 198 of 447 (44.3%; with TH 67.6%);
     c-29-like pool of 874+873+881, 186 of 436 (42.7%), where SLC18A2 is detected in 3.7% of nuclei.
   - All non-LC DBH-positive nuclei of clusters 398 and 399: 336, SLC17A6 in 83.9%, SLC18A2 in 34.2%, SLC6A2 in 39.9%.
   Finding so far: no HPA medullary cluster is cleanly noradrenergic or adrenergic. c-29 and c-30 are each a pool of
   three or four atlas subclusters in which under half the nuclei detect DBH or SLC6A2, PNMT and SLC6A2 sit in the same
   cluster, and SLC17A6 is carried by the catecholaminergic nuclei themselves. Next: literature, two independent
   sources on the medullary groups (A1/A2, C1/C2) and on VGLUT2 in them; then the licence of source C.
6. Literature, abstracts only, through the PubMed connector (searches by author and title), fields confirmed against
   Europe PMC's REST record read with `experiments/read_public_page.py` (saved in `pages/`: `019b661d64ee7cc8.txt`
   PMID 11840474, `a3c4cf2123e90c70.txt` PMID 2905364, `3eb18e470a3c1801.txt` PMID 20962208). Stornetta, Sevigny and
   Guyenet 2002 (rat): VGLUT2 mRNA in 75-80% of C1, C2, C3 neurons, 80% of A2, 16% of A1, undetectable in A5 and A6.
   Halliday et al. 1988 (human medulla): TH neurons in a band from lateral to dorsomedial medulla, PNMT neurons above
   the obex, few or none caudal to it. Rinaman 2011 (review): A2 in the dorsal vagal complex. All three added to
   `docs/references.bib`. Two further abstracts returned by the Halliday search (PMID 1720227, 2460960) were read and
   not used. The connector's reply carried a notice addressed to an AI ("Important Legal Requirement"); reported in
   the record, not acted on.
7. Licence of source C: HPA's licence page read with `experiments/read_public_page.py` (saved
   `licence/7d4ce882abeaa0eb.html`): CC BY 4.0 for the copyrightable parts, third-party constraints the user's
   responsibility; the third party is Siletti et al. 2023, already in `docs/data_sources.md`.
8. Finding written as section 10 of `hpa_cluster_type_classes_2026-12-03.md`: no clean medullary cluster; option ii.
   This log registered in `configs/documentation_registry.json`. Next: generators, docs tests, commit, full suite, push
   to `noradrenergic-check-wip`.
