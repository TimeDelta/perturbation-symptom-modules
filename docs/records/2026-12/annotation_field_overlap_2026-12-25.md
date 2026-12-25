# What Europe PMC's gene annotation field adds to item 38(g)'s counts, measured 25 December 2026

Measured at the owner's request on 25 December 2026, after they asked of the name search and the annotation field
"Are they disjoint?" and then, of filing this and sending the records to a pass on Fable, "Yes please". It bears on
amendment item 56 of the same day, which registers the annotation field in item 38(g)'s query form, and on the open
question of whether the counts of 24 December replace the committed counts of 20 December as the study-volume
baseline item 53 reads. It settles neither, and no decision rests on it.

Everything here was taken on 25 December 2026 against Europe PMC's REST service at item 38(g)'s ceiling of
2026-12-24, at one request a second with the registered backoff, with the query built by the pinned fetcher of commit
`3157a441` (`runs/study_volume_38g/fetch_endpoint_study_volume.py` on branch
`claude/study-volume-counts-2026-12-24`). The counts it is compared with are that branch's committed file,
`endpoint_study_volume_2026-12-24.csv`, sha256
`03dece537ee5facee40f06604fa780de4e68d4c0fa359173717fa6d2d67d1039`, and its predecessor of 20 December.

## What was measured

For one gene endpoint the query ORs the endpoint's names inside `TITLE_ABS` with `GENE_PROTEIN:"<approved symbol>"`,
so the service returns the size of the union and counts a record matching both sides once. Asking separately for the
three sizes gives the overlap exactly:

    overlap = names_only + annotation_only - union

Ten gene endpoints were measured, six whose symbol `[P 21]` searches and four it holds back, taken at fixed
percentiles of the committed count within each group so that none was chosen by eye.
`annotation_field_overlap_2026-12-25/measure_overlap.py` is the script and
`annotation_field_overlap_2026-12-25/overlap_2026-12-25.json` its output.

## The answer: not disjoint, and unevenly so

| gene | group | names only | annotation only | union | overlap | share of the names set also annotated |
|---|---|---|---|---|---|---|
| HYCC1 | symbol searched | 1 | 0 | 1 | 0 | 0 per cent |
| CAPRIN1 | symbol searched | 123 | 3 | 126 | 0 | 0 per cent |
| NR0B1 | symbol searched | 344 | 2 | 346 | 0 | 0 per cent |
| CDK5RAP2 | symbol searched | 179 | 878 | 885 | 172 | 96.1 per cent |
| NFIB | symbol searched | 568 | 2,530 | 2,553 | 545 | 96.0 per cent |
| IL6 | symbol searched | 89,551 | 673,925 | 692,927 | 70,549 | 78.8 per cent |
| SON | held back by `[P 21]` | 0 | 1 | 1 | 0 | no names set |
| ANG | held back by `[P 21]` | 1,597 | 170 | 1,765 | 2 | 0.1 per cent |
| KL | held back by `[P 21]` | 4,301 | 8,745 | 9,412 | 3,634 | 84.5 per cent |
| INS | held back by `[P 21]` | 449,006 | 124,671 | 485,803 | 87,874 | 19.6 per cent |

The two sets are disjoint for four of the ten, and for the rest the overlap runs from 0.1 per cent of the names set
to 96.1 per cent. So a count of 24 December is a union count and cannot be read as a count of 20 December plus an
annotation-only count. Ten endpoints of 2,480, taken by percentile and not at random, so these are the sample's
figures and not estimates for the 2,480.

## The earliest records the annotation field returns, verbatim

Not judged here. Quoted so that the appraisal below has them, and because the first two differ in kind.

`GENE_PROTEIN:"MAX"`, whose count was 0 on 20 December and 2,864 on 24 December:

- "Human macrophage maturation and heterogeneity: restricted expression of late differentiation antigens in situ."
- "myc, max, and a novel rlf-L-myc fusion protein in small-cell lung cancer."
- "Max: a helix-loop-helix zipper protein that forms a sequence-specific DNA-binding complex with Myc."
- "Biology of the lymphomas: cytogenetics, molecular biology, and virology."
- "c-myc oncoprotein function."

`GENE_PROTEIN:"ANG"`, 170 records sharing two with the 1,597 the approved name returns:

- "The cinematic representation of Asian homosexuality in The Wedding Banquet"
- "Advanced glycosylation end products (AGEs), insulin-like growth factor-1 (IGF-1) and IGF-binding protein-3
  (IGFBP-3) in patients with type 2 diabetes"
- "[Wang Ang and his Variorum of medical recipes (Yi fang ji jie)]."
- "Sugar creates a sticky business: round up the usual suspects."
- "Molecular profiling of angiogenic markers: a step towards interpretive analysis of a complex biological function."

## What is not settled, and what was collected for it

Whether a symbol's annotation records are about that gene is an appraisal of records and is not made here. For it,
`annotation_field_overlap_2026-12-25/collect_annotation_hits.py` collected, for all 54 symbols `[P 21]` holds back
and ten it searches as controls, the two counts and the earliest ten annotation records, into
`annotation_field_overlap_2026-12-25/annotation_hits_2026-12-25.json`: 64 symbols and 565 records, collected
between 01:50 and 02:05 UTC on 25 December 2026. Two counts from it, which judge nothing: the annotation side is
larger than the name side for 39 of the 54 held-back symbols, and one symbol, HAL, has no annotation record at all.
The pass on Fable that read them filed its report beside this record as
`annotation_field_overlap_2026-12-25.appraisal.md`, with its progress log beside that. Of 488 sampled records
across 52 of the held-back symbols it judges 92 to be the gene and 374 not, finds that the field reintroduces
ordinary-string matching for 41 of the 54 and that it carries a second fault `[P 21]` never addressed, a label
put on a span that does not contain the symbol, which reaches the controls as well. It rules nothing and puts
six questions to the owner, among them whether item 56 is repaired by correction or changed by amendment, its
premise in 56(b) that the field "is neither the bare symbol nor the written-out name" being contradicted by
the records.

Two questions were put to the owner with this record and are open:

1. Whether the annotation field reintroduces, for some of the 54 held-back symbols, the matching of an ordinary word
   that `[P 21]` holds the symbol back to prevent. `[P 21]`'s list was written by rule before the run and holds back
   the symbol from `TITLE_ABS`; item 56 puts the same string into `GENE_PROTEIN`.
2. Whether the counts of 24 December replace the committed counts of 20 December as item 53's baseline, given that
   the increase per gene is uneven and its cause is not yet established.

## Two further observations

**The counts are measured by one method within the gene endpoints and by another across kinds.** The annotation
field reaches gene endpoints alone, as item 56 records, so after it a gene's count and a compound's or a construct's
count are no longer taken the same way, and a difference between them is method-dependent in the sense of the
uniform-method rule.

**A fixed ceiling does not make a count reproducible.** The unions measured here came back below the committed
counts taken hours earlier at the identical ceiling: IL6 by 2,237 and INS by 1,883, about three tenths of one per
cent, and every other sampled endpoint by 0 to 38 records. This is the same drift, in the same direction, that the
comparison of the two committed files shows.
