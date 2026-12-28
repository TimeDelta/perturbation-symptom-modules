# Which prior tier the receptor-to-G-alpha coupling edges take, derived from the source on 28 December 2026

Class: record. Recorded 28 December 2026. Append only.

What this is: an answer to a question asked for decision 9.99's amendment, which registers the `evidence_system`
column of `configs/admitted_receptor_g_alpha_coupling.csv` and the tier that feeds the edge gate prior. **It is
derived from the pinned OmniPath download and the v0.5 release's edge list, not read off the built edge evidence
table**, and the difference matters enough to be the first thing this record says. No decision row is touched and
nothing here is registered.

## 1. Why it is derived rather than read

The question was put with the expectation that this container holds the processed build, and asked for the answer
"from the built table rather than by reading the source, since the owner's standing rule is that the code is not the
most up-to-date thing". **This container has no processed build.** `data/processed` holds one file,
`hpo_term_audit.json`, written by this session on 28 December when it ran the HPO term audit. The v0.5 release ships
`graph`, `graph_full`, `evidence_full`, `clinical_trials`, `literature`, `onsides` and `MANIFEST.json`, and its
`graph_full/edges.parquet` carries only `source_id`, `target_id`, `relation_type`, `sign`, `evidence_source`,
`stoichiometric_coefficient` and `weight`. There is no kind, tier or reference column, so the tier cannot be read
off the release either. That part of the question's reasoning was right.

So this is the second-best answer, and it is labelled as such: a derivation that stands until a rebuild contradicts
it.

## 2. The counts

Of the 666 coupling edges in `data/releases/v0.5/graph_full/edges.parquet` with `relation_type` `couples_primary`
(580) or `couples_secondary` (86), every one joined to an OmniPath row; none was unmatched. **They split across two
kinds of `configs/edge_prior_tiers.csv`, not one:**

| family, kind | prior | edges | `couples_primary` | `couples_secondary` |
| --- | --- | --- | --- | --- |
| `signalling,curated` | 0.9 | 536 | 470 | 66 |
| `signalling,text_mined_only` | 0.6 | 0 | 0 | 0 |
| `signalling,unreferenced` | 0.7 | 130 | 110 | 20 |

## 3. The zero was checked, not assumed

A nil count is the kind of result that is often a wrong search string rather than a fact, so the reference prefixes
on the matching OmniPath rows were listed instead of being taken on trust. 677 rows matching a coupling pair carry
references, and every prefix on them is a curated resource: SIGNOR 667, HINT 439, HPRD 117, CA1 83, SignaLink3 42,
Lit-BM-17 40, BioGRID 24, SPIKE_LC 21, SPIKE 6, NetPath 5, IntAct 3, Cellinker 2, MPPI 1, InnateDB 1. **No prefix
containing "prot", "mapper", "reach" or "sparser" appears at all.** So the 0.6 tier, whose note reads "references
only from ProtMapper, which assembles statements read by the REACH and Sparser text-mining readers", is genuinely
unused by the coupling edges rather than missed by the classifier.

## 4. The method, so it can be re-run or contradicted

Edge ids are `PROTEIN:<symbol>`, so the join was on `(source_genesymbol, target_genesymbol)` of
`data/raw/omnipath/omnipath_interactions.tsv`. References were taken from that file's `references` column, whose
entries are `RESOURCE:PMID`. A pair's references were **unioned across all its OmniPath rows**, and then: no
reference at all is `unreferenced`; references whose resource prefixes are all ProtMapper is `text_mined_only`;
anything else is `curated`.

## 5. Four things that could move these numbers

- **It is the source, not the built table.** Whatever the builder does differently governs, and this does not.
- **The join is on gene symbols.** If the build joins on UniProt accessions, any symbol ambiguity moves edges
  between kinds.
- **References were unioned per pair.** 677 rows carry references against 536 edges classed curated, so that choice
  is doing real work: classifying per row rather than per pair would give a different split.
- **The OmniPath file is the download of 28 December 2026**, pinned by SHA-256 that day, while the release was built
  on 15 December. It holds 126,125 lines, which is the 126,124 data rows the fetcher's own comment records plus a
  header, and that is weak evidence the data has not moved, not proof.

## 6. What this does not do

It settles no decision, registers nothing, and is not the measurement 9.99's amendment should finally rest on if a
rebuild can be run. It was produced because the built table is not on any machine this session can reach, and the
alternative was no answer at all.
