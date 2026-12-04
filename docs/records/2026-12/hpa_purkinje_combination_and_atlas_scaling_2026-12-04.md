# Combining the two sources for `purkinje_neuron`, and how the atlas-derived classes are scaled: a Fable pass on decision 9.155 (4 December 2026)

Status: a record of a research pass, on Fable (Fable 5.2, `claude-fable-5-2`, no fallback). It answers two things the
owner put to Fable on 4 December 2026 after the record `hpa_siletti_monotone_2026-12-04.md` ("the monotone record"
below): their view on `purkinje_neuron`, "i'm still not convinced that the better option is not combining the 2. i
know it's different methods, etc. but it would mitigate errors from both sources", and the scaling of the classes that
stay atlas-derived ("ask Fable"). It is a recommendation; the owner rules. Nothing here is built or ruled: no decision
row, registered rule, preregistration text or mapping code was edited. Working log:
`hpa_purkinje_combination_and_atlas_scaling_2026-12-04.progress.md` beside this file. Scripts and their text outputs:
the folder of the same name beside this file; the larger tables are in
`data/raw/public_pages/fable_2026-12-04/hpa_purkinje_combination_and_atlas_scaling/outputs/` in the main checkout,
which git does not track.

Every number marked measured was measured on 4 December 2026, on no graph, on three files: HPA's pinned type table
(`data/raw/hpa/rna_single_nuclei_cluster_type/rna_single_nuclei_cluster_type.tsv.zip`, SHA-256
`b24e46d48e12a8c2944cfe3c48191d62b1c93f207cd8f78d6a942d5ed7870edf`, HPA version 26.0); HPA's per-cluster file
(`rna_single_nuclei_brain_cluster.tsv.zip`, SHA-256
`6bf4803512ab8cd39d851b11e938ff2d9bc16ca2f1e9b9934968b6dba4bbc1d6`, as saved on 3 December 2026, read through that
pass's parquet copy); and the authors' aggregate (`data/raw/siletti_cluster_aggregate/adult_human_20221007_Pool_Clean.agg.loom`,
SHA-256 `98e60952faecbdefd9d3461fef9930b1f158be2c8dc3dd0d8887243d213ae129`). Donor and doublet figures are from the
authors' `cluster_annotation.xlsx` as saved on 28 November 2026. Where class weights are computed, the class table is
the 18-class mapping the pass of 3 December 2026 decided (`final_mapping.py` of that pass), a stand-in: the classes are
not built. The repository code read and imported is this branch at `1442d68`.

Names used throughout. **H**: HPA's Purkinje cluster, cerebellum c-16, 11 nuclei, 565,070 reads. **R**: the other 31
nuclei of atlas cluster 314, 720,385 reads, obtained by subtracting H's reads from the cluster's. **B**: all 42 nuclei
pooled by reads and put through HPA's normalisation (the monotone record's recommendation). **HPA's method**: counts
per million over HPA's 19,580 genes times a factor that the monotone record reproduced for all 832 clusters.

## 0. Short answers

**Question 1. Is combining better?** Yes, and the owner's reasoning is right: on the measured spread between the two
sets of nuclei, HPA's 11 nuclei alone carry about twice the error variance of the best combination. But B already is
the combination. HPA's 11 nuclei are a subset of the atlas's 42, so "the two sources" are not two measurements of
the same nuclei; the only two independent things are H and R, and every way of combining them linearly is a single
number: the weight given to H's 11 nuclei.

| Option | Weight on H's 11 nuclei | Error variance, relative to the best weight | What it is |
|---|---|---|---|
| H | 1 | 2.10 to 2.13 | HPA's cluster alone |
| M | 0.72 | 1.24 to 1.25 | the plain mean of profile H and profile B; H's reads are counted twice |
| **E** | 0.50 | 1.002 to 1.004 | the plain mean of H's and R's profiles: each source's own nuclei get an equal say |
| **B** | 0.44 | 1.004 to 1.006 | the 42 nuclei pooled by reads |

(Measured; section 3. "Best weight" is 0.47 to 0.50 on the measured between-set spread.) E and B give the same class
weights: no gene's weight in any class differs by more than 0.2 between them. So there are three real choices, H, M
and "B or E", and the measurements favour the last.

**Does some combination mitigate errors that neither H nor B does?** Stated plainly: one does on paper and none does
in the weights.

- E weights the two dissection groups equally, which is the better weighting once the spread between dissections is
  counted, and it is HPA's own rule for a type found in two region datasets. Its gain over B is under 1 per cent of
  variance and it changes no weight.
- Two non-linear rules use H and R as replicates ("keep what both sets support": the geometric mean G and the lower
  value MIN). They do remove RNA that only one dissection contributes, which neither H nor B does. But that RNA moves
  no weight by 0.2 under any option, because each contaminating cell type is a class in the table and holds the
  maximum for its own genes. The rules cost 2,239 detected genes, and MIN reads the whole class 14 per cent low.
  They are not recommended.
- M mitigates nothing that B does not; it sits between H and B on every measure.

**What was found against the monotone record.** Its sentence "under counting noise the minimum-variance estimate of a
shared rate is the pooled count" is true only of counting noise, and the record's own figure (a spread between the
sets of 3.67 times the counting variance) says counting noise is not all there is. Corrected: with that spread the
best weight on H is 0.47 to 0.50, not the pooled 0.44. The correction moves the conclusion by under 1 per cent. Its
picture of H as the clean set and R as the one bringing ambient RNA is the wrong way round by the amounts: the
largest contaminant measured is cerebellar granule-cell RNA in H (3.4 per cent of H's reads, 0.4 per cent of R's);
choroid plexus RNA is about 1.1 per cent of R's reads.

**Recommendation for `purkinje_neuron`: B, as the monotone record recommended, for corrected reasons; E is the same in
every measured effect and is the form that most literally is "combining the two".** Section 5.

**Question 2. Scaling of the classes that stay atlas-derived.** By HPA's own method, not by the repository's current
trimmed mean. The current route's offset is confirmed and its cause shown: applied to HPA's own 832 clusters, which
are on the nCPM scale by definition, it would multiply them by a median 1.29. The same nuclei read 1.00 times HPA's
value by HPA's method (cluster 397 against HPA's pons c-25: 1.004; 334 against thalamus c-36: 1.003; 400 against
basal ganglia c-45: 0.997) and 1.26 to 1.29 times by the current route. The current route's result also changes
when the class table changes (by 12 per cent between an 18-column and a 10-column table). HPA's method needs the
per-cluster file as a build input. If that is not wanted, the repository's trimmed mean against the gene-wise
**median** of the 48 types of the pinned table, instead of the mean over classes, agrees with HPA's method to within
1.7 per cent for all ten clusters and needs no new input. Sections 6 to 8.

**How sure.** That the linear combinations are one weight, the variance ratios given the model, the ambient shares
to within a factor of about two, that E and B give the same weights, the offsets of the scaling routes and the
origin of HPA's constant: sure; each is a property of the files. That the spread between H and R is symmetric (no
set is the better one): a modelling assumption that the measurements support and cannot prove. Which donors gave
H's nuclei, and whether any of the 42 nuclei is a doublet: not measurable on this disk. Everything about weights is
on a stand-in table and on no graph.

## 1. Sources

| Short name | What | Read | Where |
|---|---|---|---|
| C | HPA's per-cluster file, reads and nCPM for 832 clusters by 19,580 genes | whole file | `data/raw/public_pages/fable_2026-12-03/hpa_cluster_type_classes/scripts/brain_cluster.parquet` |
| T | HPA's pinned type table, 48 types | whole file | `data/raw/hpa/rna_single_nuclei_cluster_type/` |
| A | The authors' aggregate loom | whole file | `data/raw/siletti_cluster_aggregate/` |
| N | The authors' `cluster_annotation.xlsx`, `subcluster_annotation.xlsx`, `dissections.xlsx` | cluster 314's rows; the cerebellum, pons and medulla dissections | `data/raw/public_pages/fable_2026-11-28/siletti_reread/pages/linnarsson_adult_human_brain_2b5aa12/` |
| H | HPA's method page as saved on 3 December 2026 (SHA-256 `a23caf97...`), through the monotone record's quotations; not fetched again | "Data Normalisation", "Data Integration" | `data/raw/public_pages/fable_2026-12-03/hpa_cluster_type_classes/pages/a23caf9768c12232.html` |
| Code | `siletti_cluster_classes.py`, `peripheral_cell_classes.py`, `brain_expression_descriptors.py`, `brain_expression_weights.py` | the functions named in section 6 | `mechanistic_pathway_learning/graph/` at `1442d68` |
| Earlier records | `hpa_cluster_type_classes_2026-12-03.md`, `hpa_siletti_monotone_2026-12-04.md` and its log, scripts and outputs | in full | `docs/records/2026-12/` |

No page was fetched from the web, no connector was called, no permission request was made and none was left
unanswered. No new literature was read and no bibliography entry was added or changed. No text addressed to an AI
assistant was met.

## 2. What can be combined

**The two sources are not two measurements.** The monotone record measured that H's read count exceeds cluster 314's
total for 0 of 19,580 genes: H's 11 nuclei are 11 of the cluster's 42. So an average of "HPA's value" and "the
atlas's value" is not an average of two independent estimates. The independent pieces are H (11 nuclei, cerebellar
dissections) and R (31 nuclei, pons and medulla dissections).

**Every linear combination is one weight.** Measured (`01_combination_family.py`): B = 0.4389 x nCPM(H) + 0.5790 x
nCPM(R), exact to 1e-11 (the two weights sum to 1.018 because H's and R's factors differ, 1.3483 and 1.3031). So:

| Option | Defined as | Weight on H |
|---|---|---|
| H | HPA's type as published | 1 |
| M | (H + B) / 2, the literal "average the two sources" | 0.72 |
| E | (H + R) / 2: HPA's rule, "The same cell types in different datasets were averaged across datasets", with cerebellum and brainstem as two datasets | 0.50 |
| B | reads pooled over the 42 nuclei, one factor | 0.44 |
| E3 | HPA's rule with cerebellum, pons and medulla as three datasets | 0.33 (needs R split by dissection, which is not on disk) |
| N | nuclei-weighted | 0.26 |

B lies between E and E3, the two forms HPA's own integration rule could take here. E is what the owner's sentence
describes when "the two" are read as HPA's nuclei and the nuclei only the atlas has: disjoint, so nothing is counted
twice. M is what it describes when "the two" are read as the two published profiles; it is defined, and it amounts
to giving H's 11 nuclei 2.6 times the weight of R's 31.

**Combinations that are not linear**, all defined because H and R are disjoint:

| Option | Defined as | Idea |
|---|---|---|
| G | geometric mean of nCPM(H) and nCPM(R) | damps what only one set shows |
| MIN | the lower of nCPM(H) and nCPM(R) | "only what both sets support" |
| X | the larger of H and B | H and cluster 314 as two members of one class, pooled by the repository's own rule for a class (`hpa_cell_class_table`: the largest value over a class's members) |
| SW | H where H has more than 3 reads, B elsewhere | the gene-by-gene switch the monotone record rejected |

A model-based route also exists and was not built: subtract each dissection's estimated ambient RNA before pooling.
Section 3 measures the ambient shares it would use, and section 5 says why it is not recommended.

## 3. The error sources, one by one

Scripts `01_combination_family.py`, `02_ambient_and_estimators.py`, `03_boundary_donor_thin.py`,
`05_two_members_and_switch.py`, each with its `.txt` output.

**Counting noise.** For a gene with one true rate in both sets the variance of a combination with weight a on H is
proportional to a^2 / 565,070 + (1 - a)^2 / 720,385. Relative to B: H 2.275, M 1.318, E 1.015, E3 1.046, N 1.128.
Pooling by reads is the best weight for this error alone, and E costs 1.5 per cent against it.

**The spread between the two sets beyond counting** (dissection, donor, which nuclei: they cannot be separated on
these files). The standard deviation of log(rate in H / rate in R), after the counting variance is taken off:

| Pooled reads of the gene | Genes | Variance of the binomial z | Counting sd of the log ratio | Between-set sd, plain | Between-set sd, robust |
|---|---|---|---|---|---|
| 20 to 50 | 3,180 | 1.93 | 0.391 | 0.412 | 0.354 |
| 50 to 100 | 1,850 | 2.68 | 0.253 | 0.353 | 0.264 |
| 100 to 200 | 1,042 | 3.50 | 0.177 | 0.291 | 0.215 |
| 200 to 500 | 572 | 6.46 | 0.121 | 0.270 | 0.228 |
| 500 to 1,000 | 176 | 11.80 | 0.079 | 0.274 | 0.186 |
| 1,000 to 5,000 | 145 | 24.54 | 0.051 | 0.275 | 0.131 |
| 5,000 or more | 21 | 73.55 | 0.023 | 0.162 | 0.223 |

(Natural log; "robust" is from the median absolute deviation, which keeps the ambient genes out.) So the two sets
differ by roughly 15 to 30 per cent per gene beyond counting, and from about 100 pooled reads up that spread is the
larger error. The overall z variance is 3.67, the monotone record's figure.

If each set's departure from the truth is its own draw of equal size (a symmetric model: neither set is the better
one), the variance-minimising weight on H is 0.469 to 0.500 depending on the gene's depth, and summed over the 6,986
genes with 20 pooled reads or more the modelled variance relative to the per-gene optimum is:

| | H | M | E | B | E3 | N |
|---|---|---|---|---|---|---|
| counting noise only | 2.275 | 1.318 | 1.015 | 1.000 | 1.046 | 1.128 |
| with the robust between-set spread | 2.126 | 1.249 | 1.004 | 1.004 | 1.076 | 1.175 |
| with the plain between-set spread | 2.099 | 1.237 | 1.002 | 1.006 | 1.082 | 1.185 |

This is the measured form of the owner's argument. Combining halves the error of H alone. Among the combinations, E
and B are within 0.6 per cent of the optimum and of each other; M pays 24 per cent for weighting H's nuclei more.

**Is there a measured reason to weight H more (the case for M)?** No.

- *Ambient RNA.* Estimated from the 100 strongest marker genes of a neighbouring cell type that the less
  contaminated set shows Purkinje cells do not carry: cerebellar granule-cell RNA is 3.4 per cent of H's reads (1,042
  marker reads) and 0.4 per cent of R's (145). From TTR alone, choroid plexus RNA is about 1.1 per cent of R's reads
  (305 TTR reads; TTR is 3.9 per cent of the pons and medulla choroid plexus clusters' reads) and none of H's (0
  reads). Oligodendrocyte RNA differs little (0.54 per cent of H, 0.68 of R by the marker estimate, which holds genes
  Purkinje cells express a little of and so overstates both). Mitochondrial genes are 0.16 per cent of H's reads and
  0.50 of R's, both under the atlas's median cluster (0.70 per cent, the authors' table). So H is the more
  contaminated set by the largest measured contaminant. In B the granule share is about 1.7 per cent and the choroid
  plexus share about 0.6.
- *Identity.* R carries the Purkinje markers at H's level or above (the monotone record), and holds no trace of the
  type HPA's regional clustering put those nuclei with: one tfap2b+ inhibitory nucleus of R's mean depth would bring
  about 8.9 reads of TFAP2B, SLC6A5 and PAX2 together, and R has 0 (Poisson probability 0.0001).
- *Depth.* R's nuclei are shallower (23,238 reads a nucleus against 51,370), which is counting noise and is already
  in the variance above.

What could justify M and cannot be measured here: why 29 Purkinje nuclei are in pons and medulla dissections at all,
and the two items below.

**Donor.** One donor (H19.30.001) gave 29 of the 42 nuclei, the others 9 and 4 (the authors' table); the top-donor
fraction, 0.69, is above 86.8 per cent of the atlas's 461 clusters (median 0.456). The table gives donors per cluster
and not per dissection, so H's 11 nuclei hold anywhere from 0 to 11 nuclei of that donor and R's 31 between 18 and
29. Y-linked genes are read in both sets at like rates (UTY 166 and 192 per million), so sex does not separate them.
What can be said: under H the class rests on at most 3 donors and possibly 1; under any combination it rests on 3,
with one donor at 69 per cent of nuclei. No option removes the donor error. Whether E balances donors better than B
depends on the split that is not on disk.

**Cluster boundary.** For the 11 cerebellar nuclei, two clusterings (the atlas's and HPA's re-clustering of the
cerebellum) drew the same boundary. For the 31, the atlas says Purkinje and HPA's regional clustering left them in
"tfap2b+ inhibitory"; the marker test above says the atlas is right. Not checkable here: the cluster's mean
DoubletFinder score, 0.081, is above 89.8 per cent of the 461 clusters (median 0.036). Large nuclei with many reads
score high on such measures, so this is not evidence of doublets, but which nuclei carry the score cannot be seen
without per-nucleus data.

**Normalisation.** HPA's factor is 1.3483 for H, 1.3031 for R, 1.3463 for the pool: 3.4 per cent apart at most. One
effect was not in the monotone record: the factor falls as a profile gets thinner (cluster 314 thinned to 1,000,000
reads: 0.991 of its full-depth factor; to H's 565,070: 0.971; to 250,000: 0.927; to 100,000: 0.821). HPA's method
drops genes with no reads before trimming, and in a thin profile the low genes that remain are the ones that drew a
read by chance (as the monotone record's reproduction of the factor implements it). So H is under-scaled by about 3
per cent against the pool by its thinness alone, and the pool by less against a deeper profile. This favours depth,
slightly.

**Thin genes and other classes' weights** (each option as the `purkinje_neuron` column of the 18-class stand-in):

| Option | Genes at zero | At 1 nCPM or more | Genes where adding the class lowers another class's weight by more than 0.2 | Of them on 3 reads or fewer | Genes where Purkinje is the top class | Of them on 3 reads or fewer |
|---|---|---|---|---|---|---|
| H | 6,902 | 12,678 | 720 | 60 | 1,213 | 165 |
| M | 5,500 | 13,312 | 648 | 12 | 1,140 | 147 |
| E | 5,500 | 13,312 | 606 | 10 | 1,069 | 154 |
| B | 5,500 | 14,080 | 618 | 7 | 1,098 | 159 |
| G | 7,739 | 11,841 | 556 | 5 | 886 | 31 |
| MIN | 7,739 | 11,841 | 410 | 1 | 661 | 25 |
| X | 5,500 | 14,080 | 810 | 42 | 1,442 | not computed |
| SW | 5,500 | 14,080 | 705 | 7 | 1,282 | not computed |

(E's and M's lower count at 1 nCPM or more is the threshold: a gene with one read in R alone is 0.9 nCPM in E and 1.05
in B.) Genes whose Purkinje weight differs by more than 0.2 between two options, and after the slash genes where
some other class's weight does:

| | H | M | E | B |
|---|---|---|---|---|
| M | 303 / 20 | | | |
| E | 1,098 / 156 | 74 / 12 | | |
| B | 1,430 / 187 | 282 / 35 | 0 / 0 | |
| G | 952 / 184 | 547 / 41 | 563 / 18 | 626 / 22 |
| MIN | 1,642 / 296 | 1,401 / 190 | 1,342 / 123 | 1,450 / 131 |

Gene by gene E is within 0.864 to 1.139 of B for every gene, and beyond 1.1-fold for 1.3 per cent of the genes at 20
nCPM or more.

**Ambient RNA in the weights.** Marker and ambient genes, nCPM and (weight in `purkinje_neuron`):

| Gene | Reads H / R | H | M | E | B | G | MIN |
|---|---|---|---|---|---|---|---|
| PCP2 | 234 / 395 | 558.3 (0.998) | 608.5 (0.998) | 636.4 (0.998) | 658.8 (0.998) | 631.6 (0.998) | 558.3 (0.998) |
| CALB1 | 550 / 1,062 | 1,312.3 (0.999) | 1,500.3 (0.999) | 1,616.7 (0.999) | 1,688.3 (0.999) | 1,587.8 (0.999) | 1,312.3 (0.999) |
| RELN | 23 / 1 | 54.9 (0.027) | 40.0 (0.020) | 28.3 (0.014) | 25.1 (0.013) | 10.0 (0.005) | 1.8 (0.001) |
| CADPS2 | 72 / 6 | 171.8 (0.035) | 126.7 (0.026) | 91.3 (0.019) | 81.7 (0.017) | 43.2 (0.009) | 10.9 (0.002) |
| FAT2 | 14 / 0 | 33.4 (0.076) | 24.0 (0.055) | 16.7 (0.038) | 14.7 (0.033) | 0.0 (0.000) | 0.0 (0.000) |
| TTR | 0 / 305 | 0.0 (0.000) | 159.7 (0.005) | 275.9 (0.009) | 319.4 (0.010) | 0.0 (0.000) | 0.0 (0.000) |
| MBP | 1 / 18 | 2.4 (0.000) | 11.1 (0.002) | 17.5 (0.003) | 19.9 (0.004) | 8.8 (0.002) | 2.4 (0.000) |
| MT-CO2 | 189 / 841 | 451.0 (0.115) | 764.8 (0.195) | 986.1 (0.252) | 1,078.7 (0.275) | 828.3 (0.212) | 451.0 (0.115) |
| GAPDH | 41 / 199 | 97.8 (0.099) | 174.6 (0.177) | 228.9 (0.232) | 251.4 (0.255) | 187.7 (0.190) | 97.8 (0.099) |

The ambient genes of a neighbouring cell type take weights of 0.00 to 0.08 under every option, because that cell
type is a class in the table and holds the maximum. Modelling the ambient contribution per gene (granule RNA in H,
oligodendrocyte and choroid plexus RNA in R), the genes where it is half the value or more number 285 (H), 221 (M),
159 (E) and 172 (B); **none of them, under any option, has a Purkinje weight of 0.2 or lowers another class's weight
by 0.2**. The genes that do move between H and B are the mitochondrial and cytoplasmic ones (MT-CO2 0.115 to 0.275,
GAPDH 0.099 to 0.255), which is a difference in how much non-nuclear RNA the nuclei carried and not a neighbour's RNA.
Which of 0.115 and 0.275 is nearer a Purkinje cell's true standing among the classes this pass cannot say; no
combination settles it, and a linear one lands between.

**The non-linear rules.** G and MIN set to zero every gene that one set does not read: 2,239 genes that B detects.
Of those, 1,308 have one read in B, 464 two, 192 three, 257 four to ten and 18 more than ten (TTR 0/305, ZNF521
32/0, FAT2 14/0 among them); a random split of one profile at these depths makes 1,976 genes one-sided, so about 260
of the 2,239 are more than chance. Over well-measured genes MIN reads 0.864 of B at the median (0.899 from counting
noise alone, so most of the shortfall is the arithmetic of taking a minimum), G 0.980 (0.976). X, the repository's
own rule for pooling members, is the worst option for the other classes (810 genes lowered against B's 618) because
a maximum keeps each set's upward noise. SW moves 634 Purkinje weights against B and puts the treatment boundary at
an arbitrary read count.

## 4. The monotone record's claims, checked

| Claim | Check | Result |
|---|---|---|
| "under counting noise the minimum-variance estimate of a shared rate is the pooled count" | section 3 | True as worded and incomplete: with the between-set spread the record itself measured, the best weight on H is 0.47 to 0.50. B is within 0.6 per cent of the optimum, so the recommendation it supported stands; the sentence should not be cited as the reason |
| B "takes on the ambient RNA of the pons and medulla dissections ... while the cerebellar granule-cell ambient halves" | section 3 | Right in direction; the sizes change the reading. Granule RNA in H 3.4 per cent of reads, choroid plexus RNA in R about 1.1 per cent. Pooling removes more ambient RNA than it adds |
| B's cost includes ambient RNA | section 3 | In values, yes. In weights, no gene under any option |
| "A gene-by-gene switch ... would put a step into the profile" | `05_two_members_and_switch.txt` | The step in level is small (H / B is 0.976 at 3 reads and 1.013 at 4); the objection that holds is that it joins two sets of nuclei at an arbitrary count and moves 634 weights against B for no error it removes |
| "The factor moves by under 4 per cent between subsets and depths" | section 3 | Holds for these depths; the factor does depend on depth (0.971 at H's depth, 0.821 at 100,000 reads), which the record did not say |
| The constant 1.0756 "is measured and not explained" | section 7 | Explained: it is the geometric mean of the 832 clusters' TMM values |
| The repository's route reads 26 to 31 per cent above HPA's method | section 7 | Confirmed, 1.260 to 1.308, and the cause shown |
| H and R differ less than HPA's two histaminergic clusters | not re-measured | Inherited |

## 5. Recommendation for `purkinje_neuron`

**Combine, as the owner says; the combination is B, or E, which is the same in effect.**

1. *The owner's argument holds.* H alone has about 2.1 times the error variance of the best combination, 1,402
   fewer genes at 1 nCPM, 60 genes against 7 where a class's effect on another rests on 3 reads or fewer, and the
   larger ambient contamination. Nothing measured favours H over a combination except strict identity with HPA's own
   cluster.
2. *B is that combination.* It is HPA's 11 nuclei and the atlas's other 31, each counted once.
3. *E is the form with the better pedigree and no different result.* It gives each source's own nuclei an equal say,
   it is the weighting the between-set spread favours, and it is HPA's rule for a type in two datasets, the rule
   that builds HPA's histaminergic type from its hypothalamic and midbrain clusters. Against that, HPA would treat
   pons and medulla as two datasets (weight 0.33 on H), which cannot be computed here, and B's 0.44 lies between the
   two. E needs H's reads apart from the cluster's; they are recoverable from the pinned type table alone (dividing
   the published values by the one-read step, 2.386 nCPM, returns HPA's read count for every gene but one, which is
   off by one read), so E needs no new input either. B is one object and one formula. This pass recommends B for
   that simplicity and would not argue against E.
4. *M is defensible only on a belief the measurements do not support.* It halves the say of the 31 nuclei. That is
   the right hedge if the 31 are doubted for a reason not measured here (their dissections, a doublet). It costs 24
   per cent more variance than E and moves 282 Purkinje weights against B.
5. *The replicate rules (G, MIN) and an ambient subtraction are not recommended, and the reason is the
   uniform-method rule.* Each would treat one class in a way no other class is treated: every HPA type carries its
   dissection's ambient RNA uncorrected, and none is filtered for agreement between its dissections. A Purkinje
   column that alone is filtered or corrected would read low against the others for a reason that is method, which
   the rule calls a false difference between two nodes. And what they would remove does not reach the weights. If
   thin genes are to be guarded (the 159 genes where Purkinje is the top class on 3 reads or fewer, and the 235 the
   pass of 3 December counted for the Schwann type), the guard belongs in the weight formula for every class; that
   pass named it and left it undecided.

**Under the two rules.**

- *Physiology first.* The population is the Purkinje cell. B and E use all 42 nuclei the atlas assigns to it, from
  three dissection groups; H uses the 11 from the cerebellar dissections. The fuller sample of the population is the
  more physiological version, and choosing it is not a numerical convenience. The physiological unknown is recorded,
  not resolved: why 29 Purkinje nuclei came from dissections labelled pons and medulla. The authors' dissection
  notes for the two named ones (PnAN, MoAN) list overlaps with adjacent pons and medulla structures and do not
  mention the cerebellum; that those dissections took in adjoining cerebellar tissue is this pass's inference and
  no source read states it.
- *Uniform method.* The normalisation is HPA's own formula in every option here. What is not uniform under B or E
  is who drew the boundary (the atlas for 31 nuclei), and that those 31 nuclei also sit, diluted, in HPA's "tfap2b+
  inhibitory" type and so in `other_inhibitory_neuron`. Both are recorded as method-dependent. The rule's own
  sentence, "where a better-sourced value exists for only a few populations, both are recorded and the uniform one
  is used", points to H if H is read as the uniform one and B as the better-sourced; this pass reads the rule's
  purpose (no false difference between nodes from mixed methods) as met by B, because the method that differs is
  cluster membership and not measurement or scaling, and says so for the owner to overrule.

**If B or E is ruled, what is stored.** The per-gene read counts behind the value (H's and R's separately), so that
"on 3 reads or fewer" stays checkable; H's published profile beside the class; the donor counts 9, 29, 4; and the
factor used.

## 6. Question 2: which classes stay atlas-derived, and what the code does

**Which classes.** As registered, item 37b of `docs/preregistration.md` rules four classes "each a cluster of the
Siletti et al. 2023 atlas", serotonergic (397), Purkinje (314), medial habenula (334) and histaminergic (432), and
the forebrain cholinergic class as three (striatal, NGFR-negative and NGFR-positive basal forebrain, subclusters of
cluster 400); decision 9.76 added noradrenergic (398), and the dopaminergic class was cluster 395. Under the decisions
of the pass of 3 December 2026, made on the owner's delegation ("i don't adjudicate that"), dopaminergic,
noradrenergic and histaminergic become HPA types. Row 9.155 of `docs/open_decisions.md` does not yet record those
decisions as rulings, so this list is the reading of the two records and not of the log. On that reading the classes
that stay atlas-derived are:

- `serotonergic_neuron`, cluster 397;
- the medial habenula class, cluster 334;
- the three forebrain cholinergic classes, subclusters of cluster 400, whose counts come per nucleus from
  `supercluster_splatter.h5ad` and not from the aggregate (no code builds them yet);
- `purkinje_neuron`, cluster 314, if B, E or M is ruled.

**What the code does** (`siletti_cluster_classes.add_atlas_cluster_classes`, read directly). A cluster's mean UMI per
nucleus is turned into counts per million over all 59,480 rows of the aggregate. The reference is
`hpa_brain_pseudobulk`: per gene, the mean over the brain class columns of the class table. Each class column is the
**largest** nCPM over the class's types (`hpa_cell_class_table`). The profile is divided by
`trimmed_mean_scale_factor(profile, reference)`: the mean log ratio over genes at 1 or more in both, after trimming
30 per cent of the log ratios and 5 per cent of the abundances at each end, with no weights.

**The reasoning of 3 December, section 6, read directly.** It chose "the mean over the HPA brain classes" because
"one reference for all of them keeps a difference of reference from reading as a difference between populations".
That is sound as far as it goes, and it is confirmed: the offset is nearly common across clusters (1.260 to 1.308).
What the reasoning did not ask is whether that reference puts an atlas class on the same scale as the HPA classes it
is compared with in the weight formula. That pass did not have HPA's own reference to compare with (the per-cluster
file was read "as a source of facts ... not as a build input"), and it flagged that the factors "have to be measured
again on the classes once they exist".

Two statements in the code do not hold on these measurements, named for the session and not edited:
`siletti_cluster_classes.py` says "For a brain cluster against a brain pseudobulk the assumption behind the trimmed
mean, that most genes do not differ, is the one it was made for"; and `hpa_brain_pseudobulk` is named and described
as a pseudobulk. The reference is a mean of class maxima, which sits above a single cluster for most genes, so the
assumption fails in one direction.

## 7. Question 2: the routes, measured

Script `04_atlas_scaling_routes.py`, output `04_atlas_scaling_routes.txt`.

**HPA's method, completed.** The monotone record reproduced HPA's factor as 1.0756 / TMM and left the constant
unexplained. Measured: the geometric mean of the 832 clusters' TMM values is 1.07560. So HPA's nCPM is counts per
million divided by a TMM value that has been rescaled to a geometric mean of 1 over the release's clusters. The
method's inputs are therefore two things from the per-cluster file: the gene-wise median of the 832 clusters' counts
per million (19,580 numbers) and that geometric mean.

**The routes.**

| Route | What it is | Inputs |
|---|---|---|
| B | HPA's own method applied to the cluster's counts over HPA's genes | the cluster's counts; the median profile and the constant, from HPA's per-cluster file (a new pin, and a licence row) |
| C | the repository's present route | the cluster's counts per million; the class table (so the mapping) |
| C-median | the repository's trimmed mean against the gene-wise median of the 48 types | the cluster's counts per million; the pinned type table |
| D | no scaling: take HPA's own cluster of the same nuclei | the per-cluster file; cluster identifiers that are positions in one release |

**The scalar from atlas counts per million to nCPM, each route over B:**

| Atlas cluster | B | C (mean of 18 classes) | mean of 48 types | median of 18 classes | C-median (median of 48 types) |
|---|---|---|---|---|---|
| 397 | 1.1172 | 1.270 | 1.117 | 1.076 | 0.990 |
| 334 | 1.0903 | 1.297 | 1.139 | 1.098 | 0.999 |
| 400 | 1.2055 | 1.260 | 1.108 | 1.073 | 0.985 |
| 314 | 1.6855 | 1.308 | 1.155 | 1.103 | 1.011 |
| 395 | 1.1074 | 1.284 | 1.127 | 1.086 | 1.002 |
| 398 | 1.0603 | 1.295 | 1.135 | 1.099 | 1.007 |
| 432 | 1.2409 | 1.276 | 1.122 | 1.076 | 0.990 |
| 396 | 1.0868 | 1.268 | 1.109 | 1.077 | 0.983 |
| 410 | 1.0264 | 1.284 | 1.128 | 1.085 | 0.996 |
| 399 | 1.0285 | 1.307 | 1.148 | 1.105 | 1.011 |

**The offset is the reference's, not the atlas's.** Route C applied to HPA's own 832 clusters, which are nCPM
already and should come back unchanged, would multiply them by a median 1.292 (5th to 95th percentile 1.171 to
1.390), and HPA's 48 types by 1.145 to 1.472 (dopaminergic 1.312, noradrenergic 1.289, Purkinje 1.339). Against the
median of the 48 types the same function returns the clusters at a median 0.998 (0.916 to 1.052).

**The same nuclei must read the same.** Where HPA's cluster and the atlas cluster are the same nuclei:

| Atlas cluster by a route, against HPA's own cluster | Median ratio by B | Median absolute log2 deviation by B | Median ratio by C |
|---|---|---|---|
| 397 against pons c-25 | 1.004 | 0.033 | 1.264 |
| 334 against thalamus c-36 | 1.003 | 0.014 | 1.292 |
| 400 against basal ganglia c-45 | 0.997 | 0.034 | 1.264 |

(HPA's cluster over the atlas cluster is 0.791, 0.774 and 0.791 by C; the table gives the inverse.) So if
`dopaminergic_neuron` is HPA's type and `serotonergic_neuron` is cluster 397 by route C, the serotonergic class reads
26 per cent above what the identical nuclei read in HPA's file.

**Route C moves with the class table.** For cluster 397 the scalar is 1.4192 on the 18 classes, 1.4412 without
`schwann_cell`, 1.4903 without the four new classes, 1.5956 on ten columns, and 1.2350 if a class were the mean and
not the largest over its types. Every change to the mapping would rescale every atlas-derived class.

**What it does to the weights.** With 397, 334 and 400 (standing in for its three subcluster classes) added to the
18-class table, C against B:

| | Own weight higher by more than 0.1 | By more than 0.2 | Median ratio of the own weight where it is not the top class |
|---|---|---|---|
| serotonergic (397) | 5,101 genes | 127 | 1.270 |
| medial habenula (334) | 5,667 | 486 | 1.297 |
| forebrain cholinergic (400) | 4,687 | 46 | 1.260 |

Some HPA class's weight falls by more than 0.05 for 1,339 genes, by more than 0.1 for 894 and by more than 0.2 for
116 (largest fall 0.226). The top class changes for 1,308 of 18,568 genes, each time to an atlas class. Marker genes
do not move (TPH2 1.000 both ways, GNG8 0.997 and 0.998); the genes that move are the broadly expressed ones, where
an atlas class takes the maximum only because of its scale (GAPDH in the habenula class 0.603 by B, 0.782 by C; MAOA
0.525 and 0.680).

**A mixture.** All 832 clusters' reads pooled, as a stand-in for a bulk brain sample, read 1.390 times HPA's method
by route C. So the offset is not special to single clusters. The peripheral classes
(`peripheral_cell_classes.py`) are scaled against the same reference from their sources' bulk brain samples. They
were not measured here (GTEx was not read), and the stand-in suggests they carry an offset of the same kind.

## 8. Recommendation for the scaling

**Scale the atlas-derived classes by HPA's own method (route B).**

- *Closer to physiology.* The physiological content of a scale is that equal expression reads equal. The test is the
  same nuclei through both sources: B returns HPA's value (1.00), C returns 1.26 to 1.29 times it. C's excess has no
  biological meaning; it is the arithmetic of a reference built as a mean of maxima. Under the weight formula it
  makes an atlas-derived class look more expressing than an HPA class for some 5,000 genes each.
- *Uniform method.* With B every class from single-nucleus data, HPA's or the atlas's, is counts per million over the
  same genes times a factor against the same reference. That is the uniform-method rule met in full for those
  classes, and it meets the aim of the 3 December reasoning (one reference for all atlas classes) better than the
  reference that pass chose, since it is also the HPA classes' own reference. With C the atlas classes are uniform
  among themselves and offset against the rest, and the offset would have to be recorded as method-dependent on every
  comparison between an atlas class and an HPA class, which is nearly every comparison they enter.
- *Stable.* B does not change when the class mapping changes.
- *Cost.* HPA's per-cluster file becomes a build input: a pin and fetch in `scripts/fetch_raw_sources.sh`, a row in
  `docs/data_sources.md` with its licence (the addition to the 3 December record quotes HPA's licence page, CC BY 4.0
  with a third-party clause; a folder of pages saved today by another pass,
  `fable_2026-12-04/hpa_per_cluster_file_licence/`, was not read by this pass), and code that names the release and
  refuses another, since the median profile and the constant belong to one release. Only two things are taken from
  the file, the median profile and the constant; no cluster identifier is used.

**If the per-cluster file is not to become an input: C-median**, the repository's own function against the gene-wise
median of the 48 types of the pinned table. It is within 1.7 per cent of B for all ten clusters and within 1.5 per
cent for the four that matter (0.990, 0.999, 0.985, 1.011). Its agreement is empirical where B's is by construction,
it does not change with the class mapping, and it is a small change to `add_atlas_cluster_classes` (the reference
passed to `scaled_to_ncpm`). It is the smaller step and nearly the same result.

**Not recommended.** Keeping C (the reasons above). Route D (HPA's own clusters in place of the atlas clusters): it
gives the same values to within a few per cent, but it changes which nuclei a class is (item 37b rules atlas
clusters, and for the cholinergic classes atlas subclusters that HPA does not resolve) and rests on cluster
identifiers that are positions in one release. A scalar from each class's own matched pair, which the monotone record
offered for Purkinje: it is not available for 397, 334 or 400, whose HPA types are mixtures.

**For the three cholinergic classes** the counts are summed per subcluster from the per-nucleus file over HPA's
genes, and B or C-median applies to that sum as to a cluster. Not measured here: the three subcluster profiles were
not built in this pass, and cluster 400 stood in for them.

**For `purkinje_neuron`** under B or E the same route applies, and the two questions share one hinge: whether the
per-cluster file becomes an input. With it, the Purkinje factor is 1.3463 (B). Without it, the Purkinje class can
take its factor from its own pair (the monotone record: 1.694 on counts per million over all rows, against 1.6855
exactly) or from C-median (1.011 of B).

## 9. What the owner needs to decide

1. **`purkinje_neuron`**: a combination or HPA's 11 nuclei alone; and if a combination, which. This pass recommends
   B (all 42 nuclei pooled by reads), and E (the plain mean of HPA's 11 and the atlas's other 31) gives the same
   weights. M (the mean of the two published profiles) is the hedge if the 31 nuclei are doubted.
2. **The scaling of the atlas-derived classes**: HPA's own method (recommended), the median-of-types variant of the
   present function (no new input, within 1.7 per cent), or the present route.
3. **Whether HPA's per-cluster file becomes a build input.** It decides between the two forms of 2 and supplies the
   exact factor for 1.
4. Whether the list in section 6 is the owner's understanding of which classes stay atlas-derived, since the decision
   log does not yet carry the 3 December decisions.

## 10. Findings outside the two questions, for the session

- **HPA's factor under-scales thin clusters.** At 76,849 reads, the depth of HPA's Schwann type, cluster 314's factor
  is 0.761 of its full-depth value. If the Schwann profile behaves alike, its published values are about a quarter
  low against a deep cluster, on top of the thinness the pass of 3 December measured. Not measured on the Schwann
  cluster itself, which cannot be made deeper.
- **The peripheral classes share route C's reference** (section 7, "A mixture"). Whether they read high against the
  HPA classes was not measured.
- **Two code comments** named in section 6 describe the reference as something it is not.
- **The monotone record's sentence on minimum variance** (section 4) should carry a dated correction if that record
  is cited for it.

## 11. What was not done, and why

- **No per-nucleus measurement of cluster 314.** The file of the Miscellaneous supercluster is not on disk. Its
  version identifier is recorded nowhere on disk, and the listing that gives it is on
  `api.cellxgene.cziscience.com`, which the owner ruled a requested block on 16 November 2026
  (`experiments/read_public_page.py`, `REQUESTED_BLOCK_HOSTS`); it was not requested. So the donors of H's nuclei,
  a leave-one-donor-out comparison, the doublet score per nucleus, the split of R into pons and medulla (option E3)
  and the spread between nuclei inside a set are all unmeasured. If the owner opens that file's address, each is a
  short measurement, and the donor split is the one that could change the choice between B and E.
- **The between-set spread is not decomposed** into dissection, donor and nucleus, for the same reason.
- **No ground truth.** No independent Purkinje expression profile was sought, so options are compared by modelled
  variance, by marker and ambient genes, and by what they do in the weights, not against a reference.
- **The ambient shares are estimates** from marker genes, good to about a factor of two; the oligodendrocyte and
  astrocyte estimates are upper bounds.
- **The three cholinergic subcluster classes were not built**; cluster 400 stood in for them.
- **GTEx and the peripheral classes were not measured.**
- **No literature was read.** The statistical statements in section 3 (the variance of a weighted mean, the
  variance-minimising weight for two estimates with a common between-set variance) are derivations and are written
  out in `01_combination_family.py`; no source is cited for them.
- **Nothing was measured on a graph.** The class table is a stand-in; what any option does to propagation is not
  known.
