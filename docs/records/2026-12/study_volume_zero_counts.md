# The three zero counts of item 38(g)'s endpoint search: MAX, SON and XK

Claude Opus 5 (claude-opus-5), 24 December 2026, cited by amendment item 53. It records what the three zero counts are
and what was read to establish it. The reading of those zeros is the owner's; this record states the grounds.

## What the search asked of these three

`[P 21]`, the rule pinned before the run, holds back a gene symbol that is an ordinary English word and searches that
gene by its HGNC approved name alone. MAX, SON and XK are all on that list, so the query sent for each carried the
approved name and not the symbol. From the counts file's own `query_sent` column:

- MAX: `(TITLE_ABS:"MYC associated transcriptional regulator X")`
- SON: `(TITLE_ABS:"SON DNA and RNA binding protein")`
- XK: `(TITLE_ABS:"X-linked Kx blood group antigen, Kell and VPS13A binding protein")`

each with the run's own `AND (SRC:"MED" OR SRC:"PPR") AND PUB_TYPE:"Journal Article"` and the `FIRST_PDATE` ceiling of
2026-12-20.

## What Europe PMC returns

Read on 24 December 2026 against the same endpoint, with the same date ceiling, taking the `hitCount` of each query.

| gene | as the run sent it | symbol or name | `GENE_PROTEIN` field |
|---|---|---|---|
| MAX | 0 | 102,512 | 2,860 |
| SON | 0 | 18,489 | 1 |
| XK | 0 | 535 | 51 |

So the zero is not an absence of literature. It is what the name-alone rule produces: these three approved names are
essentially never written out in a title or abstract, and the search had nothing else to match on. The run executed
the rule correctly; the rule returned nothing.

The other side of it is why `[P 21]` exists. "Symbol or name" for MAX is 102,512 records, nearly all of them the
English word *max*. Neither query measures this gene: one returns almost nothing, the other almost everything. The
`GENE_PROTEIN` field is a third option and not plainly a better one, since it gives SON a single record.

## What it costs the baseline of amendment item 53

The study-volume baseline ranks counts into quantiles within endpoint kind. Three zeros out of 2,480 genes sit at the
bottom of that ranking, tied. For XK that may be about right; for MAX, a gene with thousands of records, it is wrong.
The effect on the fit is small, because three rows in 2,480 carry almost no weight in a six-parameter logistic, and
the direction of the error is to understate how well studied those three are, which lowers rather than raises what the
comparator can explain. It touches the count of no other endpoint.

## The three readings open to the owner

1. **Leave the zeros as they stand.** The rule was pinned before the run and produced them; keeping them is the
   outcome-blind reading, and the error is recorded here. The comparator is slightly weaker than it should be, which
   cannot inflate the model's margin in H1.
2. **Record the three as not searched.** Honest about what happened, but item 38(g)'s own rule is that an endpoint it
   could not search is not a zero, so the baseline would have to raise on them or they would have to leave the fit,
   and both are changes to the registered item.
3. **Re-query the three on another field.** A change to `[P 22]`, the query form fixed and verified before the first
   request, so it needs its own amendment and it puts one field under three endpoints and another under 2,477.

The recommendation in this record is 1, because it is the only one of the three that changes nothing pinned before the
run and the error it leaves is in the conservative direction. The ruling is the owner's and is not made here.
