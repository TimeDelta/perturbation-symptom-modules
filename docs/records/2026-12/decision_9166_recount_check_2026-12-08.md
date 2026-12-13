# Decision 9.166: the Fable check of the justification's recounted figures (8 December 2026)

A research pass on Fable (model stated by the session: Fable 5.2, `claude-fable-5-2`), 8 December 2026. Row 9.166's
status on `origin/main` (`5a6cd996`) says its justification's counts, "reworded on 8 December 2026 (recounted on
Opus) are owed a Fable check before they are relied on". This record is that check. It proposes; it rules nothing,
and the owner's ruling ("20 option a"; "record a with the infeasibility justification", 7 December 2026) is not
reopened. No file but this record and its folder was written; nothing was committed.

**Every number here is a count or a correlation on the two files of section 2 (their hashes are there; the fetch
script pins HPA's and not GTEx's), taken on 8 December 2026. None is a measurement on a built graph, and none says
what a graph built from them holds.**

The counting scripts and their outputs are in `decision_9166_recount_check_2026-12-08/`: `recount.py` with
`recount_output.txt` (the figures, the examples, the rank correlations), `recount_supplement.py` with
`recount_supplement_output.txt` (the unmatched genes, the shift of scale), `recount_renamed.py` with
`recount_renamed_output.txt` (genes found by Ensembl id and not by symbol, over the whole file), and, added after the
check, `recount_pairs.py` with `recount_pairs_output.txt` (the rank correlation over every pair of regions, section
5.3).

## 1. Result in short

- **Every figure in the row's passage is reproduced** under the matching rule the Opus recount used: 2,833, 1,283,
  1,051, 232, 51, BLTP2 at 50.9, 20,162, and the four example pairs.
- **The parenthesis "one gene matching differently" is not exact.** 2,833 and 2,834 differ by the unit HPA's genes
  are counted in, not by a match: TMSB15B is on two Ensembl ids in HPA's file, so it is one gene by symbol and two by
  Ensembl id.
- **The 232 are not fully accounted for in the row.** 51 agree (as the row says), 15 more are found under their
  Ensembl id and are under 1 in all 13 GTEx brain tissues, and 166 have no GTEx row under either key. So of the 1,283:
  **1,066 are disagreements, 51 agree, 166 are undetermined.** Applying the Ensembl match to the 1,051 side changes
  nothing: all 1,051 have a GTEx row under their HPA Ensembl id as well, and all are under 1 there.
- **The sentence "so the bias is not plainly a common monotone transform" holds, but the threshold counts alone are
  not what shows it.** Part of the 1,066 is a shift of scale (HPA's TPM reads higher than GTEx's), which a common
  monotone transform would produce. The ranking is the better evidence, and it supports the sentence: Spearman's rho
  between the two sources is 0.83, and 0.82 to 0.86 for the same region in both, lower than between two different
  regions inside either source (0.92 and 0.94 for cortex against cerebellum; over every pair, at least 0.87 inside
  GTEx and 0.93 inside HPA, against at most 0.86 across the two). Wording is proposed in section 6 and put to the
  owner in section 7.

## 2. The files

| file | bytes | SHA-256 | date on disk | compared with |
| --- | --- | --- | --- | --- |
| `data/raw/hpa/rna_brain_region_hpa/rna_brain_region_hpa.tsv.zip` | 2,096,025 | `a6cd5e1423085c56f673ee4771f5dbca9a0ef4ecb257d7efa3f06b7887b4340d` | 23 November 2026 | equal to the pin in `scripts/fetch_raw_sources.sh` (line 169) and to `a6cd5e14` in `docs/data_layer_rebuild.md` and decision 9.155 |
| `data/raw/gtex/GTEx_Analysis_v10_RNASeQCv2.4.2_gene_median_tpm.gct.gz` | 8,846,936 | `b951fd32aae5cad48435026e07225860596a411a75efd0519e00f330b7a98294` | 23 November 2026 | the size equals the one recorded in `docs/alternative_sources.md`, `docs/data_layer_rebuild.md` and the comment at line 154 of `scripts/fetch_raw_sources.sh`; the SHA-256 equals the one recorded for this file in `docs/records/2026-12/item37a_pore_reactions_2026-12-06_build.md` (line 39, on `main`), so the file counted today is the one the build of 6 December 2026 read. The fetch at line 155 of `scripts/fetch_raw_sources.sh` carries no pin for it |

Both were read in the main checkout, as the brief names them. What the files hold: HPA, 221,782 rows, 20,162 Ensembl
ids under 20,151 symbols, 11 regions, every id with all 11 regions and no missing TPM, so the question of a gene with
fewer than 11 regions does not arise on this release. GTEx, 59,033 rows, 13 brain tissues among 68, 58,988 Ensembl ids
once the version suffix is removed (45 ids on two rows, the `_PAR_Y` copies), 57,853 symbols (96 on more than one
row). The rows of `docs/data_sources.md` for the two sources (lines 28 and 29) agree with these: "59,033 genes, 13
brain tissues", and 11 regions on the release pinned since 27 November 2026. No licence is newly relied on and no new
source was read.

## 3. The figures, one by one

The matching rule of the row's counts, which is the Opus recount's (`scratchpad/verify_1283/count.py`, read and not
rerun): HPA's genes are counted **by symbol**, the regions of ids that share a symbol pooled; a gene is looked up in
GTEx **by symbol**; a symbol with several GTEx rows takes the largest of their brain maxima; a symbol with no GTEx row
counts as not brain-expressed on GTEx; the threshold is 1 TPM on HPA's TPM column and on GTEx's median TPM. The count
of 7 December (`questions1207/Dv_tools/recount.py`, behind item 37b's 2,834) differs in one thing: it counts HPA's
genes **by Ensembl id**, as the build's reader does (`load_hpa_brain_region_expression` on `item37b-ready`, one row
per Ensembl id).

| figure in row 9.166 | found | matching rule | verdict |
| --- | --- | --- | --- |
| 20,162 genes in HPA's regional file | 20,162 Ensembl ids; 20,151 symbols | none | reproduced, as a count of Ensembl ids |
| 2,833 turned brain-expressed under TPM, matched by symbol | 2,833 | HPA by symbol, GTEx by symbol | reproduced |
| 2,834 in item 37b's count | 2,834 | HPA by Ensembl id, GTEx by symbol | reproduced |
| "one gene matching differently" | the gene is **TMSB15B** (ENSG00000158427 and ENSG00000269226 in HPA, both at 1 or more in all 11 regions; GTEx brain maximum 0.73 under the symbol) | | the difference is the counting unit, not a match; wording proposed in section 6 |
| 1,283 at 1 or more in all 11 HPA regions | 1,283 (1,284 by Ensembl id, TMSB15B again) | as the 2,833 | reproduced |
| 1,051 of these under 1 in all 13 GTEx brain tissues | 1,051 (1,052 by Ensembl id); 3 of them on a symbol with several GTEx rows | GTEx by symbol, several rows take the largest | reproduced |
| 232 with no GTEx row under their HPA symbol | 232 | GTEx by symbol | reproduced |
| 51 of those at 1 or more in a GTEx brain tissue under their Ensembl id | 51 | GTEx by Ensembl id, version suffix removed | reproduced |
| (not in the row) the other 181 of the 232 | 15 have a GTEx row under their Ensembl id and are under 1 in all 13 tissues; 166 have no GTEx row under either key | GTEx by Ensembl id | new; see section 5 |
| (not in the row) the Ensembl match on the 1,051 | all 1,051 have a GTEx row under their HPA Ensembl id; none reaches 1 there | GTEx by Ensembl id | new; nothing changes |

The same split under other matching rules, for the record (HPA counted by Ensembl id): matched by Ensembl id alone,
2,785 turned on and 1,240 in all 11 regions (1,068 under 1 in GTEx, 172 with no GTEx row); by Ensembl id and then by
symbol, the order the build uses for a node that has an Ensembl id, 2,778 and 1,234 (1,068 and 166). The row states
its rule ("when the two files are matched by symbol for this split"), so its figures are right as worded; a count on
a built graph will give other numbers again, since the graph holds only some of these genes.

## 4. The examples

| example in the row | in the files | verdict |
| --- | --- | --- |
| NANOG 6.3 TPM against 0.02 | HPA ENSG00000111704: 2.2 to 6.3 over the 11 regions, largest in cerebellum; GTEx brain maximum 0.021, the same row by symbol and by Ensembl id | reproduced |
| SHOX 18.9 against 0.05 | HPA ENSG00000185960: 3.2 to 18.9, largest in midbrain; GTEx has two rows under the symbol and the id (the X copy and the `_PAR_Y` copy), brain maxima 0.045 and 0.0 | reproduced (0.045 rounds to 0.05) |
| BLTP2, formerly KIAA0100, at 50.9 TPM | HPA BLTP2 is ENSG00000007202 (43.2 to 65.6); GTEx holds ENSG00000007202.15 as KIAA0100, brain maximum 50.904; GTEx has no row named BLTP2 | reproduced |
| SLC6A4 log1p(0.45), against 450 TPM in HPA | GTEx brain maximum 0.454 (log1p = 0.374); HPA 450.4 in midbrain, at 1 or more in 4 of 11 regions | reproduced |
| SLC6A2 log1p(0.02), against 169 TPM in HPA | GTEx brain maximum 0.021 (log1p = 0.021); HPA 169.3 in pons, at 1 or more in 2 of 11 regions | reproduced |

## 5. The reading of "so the bias is not plainly a common monotone transform"

### 5.1 What the 1,283 are

| of the 1,283 genes at 1 or more in all 11 HPA regions and not brain-expressed on GTEx by symbol | count |
| --- | --- |
| under 1 in all 13 GTEx brain tissues, found under the HPA symbol | 1,051 |
| under 1 in all 13 GTEx brain tissues, found only under the Ensembl id (12 renamed: GATD3, GTEx's GATD3A, 49.7 to 102.2 against 0.43; SMIM11, GPRASP3, 9 others; 3 unnamed in GTEx, whose description for them is the Ensembl id: AQP7B, CPHXL2, XNDC1N) | 15 |
| **disagreements** | **1,066** |
| at 1 or more in a GTEx brain tissue under the Ensembl id (47 renamed: BLTP2, MATCAP1, PHB1, SKIC3 and others; 4 unnamed in GTEx in the same way: MSANTD7, PANO1, SYT15B, TUBA3FP) | 51, **agree** |
| no GTEx row under either key | 166, **undetermined** |

The 166 are mostly genes GTEx v10's annotation does not carry at all: 134 have Ensembl ids from ENSG00000250000 up,
many with no symbol in HPA's file (the id stands in the symbol column) or a read-through name (RPL36A-HNRNPH2); a
few are named genes (GDF1, FKBP2, PGAM2, PIGY, PYURF). For these the files give HPA's value and nothing from GTEx,
so they are evidence of neither agreement nor disagreement. The row's sentence counts them with the 232 and says only
of 51 that "they are not disagreements", which leaves the reader to take the other 181 as disagreements; 15 are and
166 are not known to be.

### 5.2 How much of the 1,066 is a shift of scale

A count of genes above a threshold in one source and below it in the other does not by itself separate a common
monotone transform from a gene-by-gene disagreement: if HPA's TPM were simply GTEx's times a constant above 1, every
gene between the two cuts would be "turned on" and the bias would still be common and monotone. HPA's TPM does read
higher. Over the 19,706 genes both files hold by Ensembl id, GTEx's 1 TPM sits at the rank HPA's 4.4 TPM has, and the
single HPA cut that best reproduces GTEx's call is 3.6 TPM. The disagreements are also one-sided at the row's
threshold: 2,489 genes are at 1 or more in HPA only and 136 in GTEx only.

Removing the shift does not remove the disagreement. With HPA's cut at 4.4 TPM, 242 genes are still at or above it in
all 11 HPA regions and under 1 in all 13 GTEx tissues (305 at 3.6); and no single HPA cut brings the two sources' calls
closer than 1,874 disagreements of 19,706 (9.5%, against 2,625 or 13.3% at 1 and 1), then split 1,163 HPA-only and
711 GTEx-only, which one increasing curve cannot produce on both sides at once. Inside the 1,051, GTEx's brain
maximum is exactly 0 for 156 genes and under 0.1 for 339, and HPA's smallest regional value is at least ten times
GTEx's largest for 543 (MIF, 208.5 to 474.8 against 0.0; GABRP, 75.7 to 101.1 against 0.08). At the other end, 334 of
the 1,051 have a GTEx maximum of 0.5 or more, which is what a shift of scale alone would give.

### 5.3 The rank correlation (a measurement on the two files of section 2, 8 December 2026, not on a built graph)

Matched by Ensembl id, one row per id on each side, 19,706 genes in both files:

| comparison | Spearman's rho | Kendall's tau-b |
| --- | --- | --- |
| largest regional value in HPA against largest brain-tissue median in GTEx, all 19,706 | 0.826 | 0.646 |
| mean over HPA's 11 regions against mean over GTEx's 13 tissues | 0.852 | 0.675 |
| the largest values, the 17,423 genes at 1 or more in either source | 0.760 | 0.575 |
| the largest values, the 14,798 genes at 1 or more in both | 0.692 | 0.511 |
| the same region in both: amygdala, hippocampus, hypothalamus, cerebellum (two GTEx tissues), spinal cord | 0.853, 0.859, 0.860, 0.822 and 0.822, 0.854 | |
| inside GTEx: cortex against frontal cortex; cortex against cerebellum | 0.996; 0.921 | |
| inside HPA: cerebral cortex against cerebellum | 0.945 | |
| every pair, inside GTEx: the 78 pairs of its 13 brain tissues | 0.872 to 0.997 | |
| every pair, inside HPA: the 55 pairs of its 11 regions | 0.930 to 0.986 | |
| every pair, across the sources: the 143 pairs of an HPA region with a GTEx tissue | 0.759 to 0.860 | |

Matched by symbol instead (19,604 genes) the first figure is 0.825. A single increasing curve fitted from GTEx's
value to HPA's (isotonic regression on the log1p values) explains 73% of the variance of HPA's value and leaves 269
genes more than ten-fold off the curve; the same fit between two different regions inside one source explains 84% to
90%, and between the two sources' hypothalamus 77%.

The benchmark does not rest on the pair chosen for it (the last three rows of the table, `recount_pairs.py`). The
largest agreement across the two sources (0.860, hypothalamus against hypothalamus) is below the smallest agreement
between any two regions inside either source. The margin is small inside GTEx, 0.012, and larger inside HPA, 0.070:
GTEx's lowest pairs are its two cerebellar tissues against the spinal cord (0.872), all 7 of its pairs under 0.90
have a cerebellar tissue on one side, and its 55 pairs with no cerebellar tissue run from 0.905 to 0.997.

**The reading.** A common monotone transform would leave the ranking of genes unchanged, so rho would be 1 up to
sampling noise. It is 0.83, and the informative comparison is the benchmark: the two sources agree less on the *same*
region (0.82 to 0.86) than either source agrees with itself across two *different* regions as unlike as cortex and
cerebellum (0.92, 0.94), and less than any two regions inside either source agree (at least 0.87 and 0.93). So the
difference between the two sources reorders genes more than a real difference between brain regions does. That is
what "not a common monotone transform" means for this rule, and it is the support the
sentence needs. Two limits. The agreement is far from absent: most of the relation between the two sources is
monotone, and the departure is a gene-specific part on top of a shift of scale, not an unrelated measurement. And the
files hold medians only, so they cannot say how much of the gene-specific part is the method (library, annotation
version, the reads assigned to a gene with close paralogues or pseudogenes) and how much is the donors and the
dissection; no source was read on that, and this record asserts no cause. The row's word "plainly" is therefore
about right: the files show the bias is not a common monotone transform alone; they do not show what the rest is.

The measurement does not weaken the row's argument and bears on nothing in the ruling. The scope clause still points
to "each population takes its best evidence", and the row's ground for not doing that, that no source read says which
of the two is right gene by gene, is untouched by these counts.

## 6. Proposed wording (a draft for the owner; the session files it only on the owner's confirmation)

The passage of row 9.166 from "GTEx and HPA's regional bulk disagree gene by gene:" to "so the bias is not plainly a
common monotone transform." could read:

> GTEx and HPA's regional bulk disagree gene by gene: of the 2,833 genes the region rule turns brain-expressed under
> TPM when the two files are matched by symbol and HPA's genes are counted by symbol (2,834 counted by Ensembl id, as
> item 37b's count does: TMSB15B is on two Ensembl ids in HPA's file), 1,283 are at 1 or more in all 11 HPA regions.
> Of these, 1,066 are under 1 in all 13 GTEx brain tissues (1,051 under their HPA symbol, NANOG 6.3 TPM against
> 0.02, SHOX 18.9 against 0.05; and 15 under their Ensembl id only, genes renamed or unnamed in GTEx such as GATD3,
> GTEx's GATD3A), 51 are genes renamed or unnamed in GTEx at 1 or more in a GTEx brain tissue under their Ensembl id
> (BLTP2, formerly KIAA0100, at 50.9 TPM), so they are not disagreements, and 166 have no GTEx row under either key,
> so they are undetermined. Part of this
> is a shift of scale, which a common monotone transform would also give: GTEx's 1 TPM sits at the rank of 4.4 TPM
> in HPA, and with HPA's cut moved there 242 genes are still at or above it in all 11 regions and under 1 in all 13
> GTEx tissues. The ranking shows the rest: over the 19,706 genes both files hold by Ensembl id, Spearman's rho
> between the two sources' largest values is 0.83, and 0.82 to 0.86 for the same region in both, below the 0.92 and
> 0.94 between cortex and cerebellum inside either source (and below every pair of regions inside either, at least
> 0.87), and no single cut on HPA brings the two calls closer than 1,874 disagreements, 1,163 one way and 711 the
> other (counts and correlations on the two files, hashes in the record, 7 and 8 December 2026, checked on Fable on
> 8 December 2026, `docs/records/2026-12/decision_9166_recount_check_2026-12-08.md`; not on a built graph), so the
> bias is not plainly a common monotone transform.

and the status cell's last clause ("the justification's counts reworded on 8 December 2026 (recounted on Opus) are
owed a Fable check before they are relied on") would become "the justification's counts checked on Fable on 8
December 2026" with this record's path. Later in the row, "not even for the 1,283" stands as it is.

A shorter correction, if the owner prefers to leave the argument as worded, changes two things only: "one gene
matching differently" becomes "TMSB15B, on two Ensembl ids in HPA's file, counted once by symbol", and after the 51
the row adds "15 more are under 1 in GTEx under their Ensembl id and 166 have no GTEx row under either key, so 1,066
of the 1,283 are disagreements and 166 are undetermined". The shorter correction leaves the examples where the row
has them, which is exact there: NANOG and SHOX are among the 1,051. It also leaves the row's "renamed genes" for the
51 (4 of them are unnamed in GTEx, not renamed) and its "the pinned files" (the fetch script pins HPA's file and not
GTEx's); whether either is worth a word in the row is the owner's.

## 7. Questions for the owner

1. **Which wording goes into row 9.166?** (a) the fuller passage of section 6, with the rank correlation as the
   support for the sentence; (b) the shorter correction (the TMSB15B clause and the 15 and 166); (c) the row as it
   stands, with only the status changed to say the figures were reproduced on Fable. Every figure now in the row is
   right as worded under its stated rule, so (c) leaves no wrong number in the row. It does leave two things this
   record found inexact: the parenthesis "one gene matching differently", where the difference is the unit HPA's
   genes are counted in (section 1), and the other 181 of the 232, which the row leaves the reader to take as
   disagreements when 15 are and 166 are undetermined (section 5.1). (a) and (b) correct both, and differ in whether
   the row says that the threshold counts include a shift of scale.
2. **A consequence for the feature the ruling keeps, found while counting and not checked on a graph.** Under 9.166
   the encoders' value is GTEx's. Where a gene node is matched by symbol and GTEx v10 holds the gene under an older
   symbol, the lookup finds no row and the loader's feature becomes log1p(0), although GTEx has a value: BLTP2 would
   read 0 where GTEx's KIAA0100 row says 50.9. Over the whole HPA file 113 Ensembl ids have a GTEx row under the
   Ensembl id and none under the HPA symbol, 59 of them at 1 or more in a GTEx brain tissue (33 at 10 or more). How
   many gene nodes this touches depends on which symbol a node carries and whether it has an Ensembl id, which only a
   built graph shows. Options the files support: (i) the session counts the affected nodes on the first build with
   item 37b and brings the number back; (ii) the build also tries the Ensembl id HPA gives for the symbol before it
   reports a gene as missing from GTEx, which stays one method for the feature; (iii) nothing, the rows staying
   missing. This is not ruled here and (ii) would be a change to the build.

## 8. Notes for the session (not questions)

- `scripts/fetch_raw_sources.sh` pins no SHA-256 for the GTEx file (line 155), unlike the HPA files; the hash read
  today is in section 2, and it equals the one `docs/records/2026-12/item37a_pore_reactions_2026-12-06_build.md`
  (line 39) recorded on 6 December 2026.
- At filing (the check's finding 6): this record and its folder are not yet in
  `configs/documentation_registry.json`, which a pass does not edit. The pass's progress log was copied beside the
  record on 8 December 2026 as `decision_9166_recount_check_2026-12-08.progress.md`, unchanged from the scratchpad's
  `S6_9166_recount_check.progress.md`.
- One HPA id, ENSG00000285053 (TBCE, a symbol on two HPA ids), falls on different sides of 1 TPM in GTEx by the two
  keys (2.43 under the symbol, 0.83 under its own id); it is not in the 1,283.
- `questions1207/partD_drafts/expression.md` (line 276) already asked for the 2,833 against 2,834 difference to be
  resolved at commit; section 3 resolves it.

## Corrections after the check (8 December 2026)

The independent check (`decision_9166_recount_check_2026-12-08.check.md`) found nothing blocking and six minor
points. Each was checked again on the files by a Fable pass (Fable 5.2, `claude-fable-5-2`) on 8 December 2026 and
found real; none is disputed. The record was corrected in place, being unfiled. No count of the record changed. The
record as it stood before these corrections is in the session's scratchpad under
`fable_queue_1208/S6_round2_prefix/`.

| finding | what was re-read | correction |
| --- | --- | --- |
| 1. The GTEx file's hash is recorded elsewhere | `docs/records/2026-12/item37a_pore_reactions_2026-12-06_build.md`, line 39, in the worktree and on `origin/main` (`5a6cd996`); `sha256sum` of the file in the main checkout today (`b951fd32...7a98294`, equal); a search of `docs`, `scripts`, `configs` and `experiments` for the hash (that one file only); `scripts/fetch_raw_sources.sh`, lines 154 and 155 (no pin, as before) | Section 2's cell and section 8's first note now cite the build record and say the file counted is the one the build of 6 December 2026 read; "no SHA-256 of this file is recorded anywhere I found" is removed |
| 2. Option (c) of question 1 said it "records nothing false" | sections 1 and 5.1 of this record; the row's passage on `origin/main` | Option (c) now says it leaves no wrong number in the row and leaves the two things this record found inexact: "one gene matching differently", and the 181 the row leaves to be read as disagreements |
| 3. The benchmark rested on one pair per source; "the difference between the methods" | the two files, by a new script, `recount_pairs.py` (output `recount_pairs_output.txt`): rho inside GTEx 0.872 to 0.997 over 78 pairs, inside HPA 0.930 to 0.986 over 55, across the sources 0.759 to 0.860 over 143, the check's figures reproduced | Section 5.3 has three new rows and a paragraph with the margins (0.012 inside GTEx, 0.070 inside HPA) and where GTEx's low pairs lie (a cerebellar tissue on one side); section 1 and the reading name the every-pair figures; "the difference between the methods" is now "the difference between the two sources" |
| 4. In the proposed passage the examples followed the 166, and "the pinned files" | the GTEx rows of NANOG (one row under the symbol, 0.021) and SHOX (two rows under the symbol, 0.045 and 0.0), in `recount_pairs_output.txt`: both are among the 1,051; `scripts/fetch_raw_sources.sh`, lines 155 and 169 | In section 6 the examples now follow the 1,051, and "the pinned files" is "the two files, hashes in the record". The same phrase in this record's own opening note and in the heading of section 5.3 is now "the two files of section 2". The shorter correction says what it leaves as the row has it |
| 5. "Renamed" for the 15 | the GTEx rows of AQP7B, CPHXL2 and XNDC1N (description equal to the Ensembl id; 0.081, 0.234, 0.583), in `recount_pairs_output.txt` and in `recount_supplement_output.txt`, line 4 | Section 5.1's row for the 15 says 12 renamed and 3 unnamed in GTEx; section 6 says "renamed or unnamed in GTEx". **Beyond the finding:** the same count over the 51 (taken inline under the rule of `recount.py`, the 1,283 and the 232 reproduced; logged in the fix's progress log) finds 4 unnamed in GTEx in the same way, MSANTD7, PANO1, SYT15B and TUBA3FP, so the row for the 51 and the proposed passage say so as well. The row on `origin/main` calls the 51 "renamed genes"; that is exact for 47 of them, and section 6 leaves the word to the owner |
| 6. Registry and progress log, for the session at filing | `configs/documentation_registry.json` is not edited by a pass; the pass's log in the scratchpad | The pass's progress log is copied beside the record as `decision_9166_recount_check_2026-12-08.progress.md` (byte-identical to the scratchpad's); the registration is left to the session and noted in section 8 |

Files added by the corrections: `decision_9166_recount_check_2026-12-08/recount_pairs.py` and
`recount_pairs_output.txt`; `decision_9166_recount_check_2026-12-08.progress.md` (the copy); and the fix's own log,
`decision_9166_recount_check_2026-12-08.fix.progress.md`. No page was fetched, no permission request was made, no
licence is newly relied on, and no text addressed to an AI assistant was met.
