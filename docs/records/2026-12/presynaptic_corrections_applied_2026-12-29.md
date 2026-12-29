# The first three certified presynaptic row corrections, applied to the table

29 December 2026. This record says what was written into `docs/curated_presynaptic_receptors.csv` and what was not,
for condition (1) of decision 9.122. It is a record and is appended to, not rewritten.

## Why the corrections had not reached the table

The Fable pass of 21 December 2026 and the rechecks of 29 December 2026 each state that no CSV row was touched:
`docs/records/2026-12/presynaptic_row_corrections_2026-12-21.md`,
`docs/records/2026-12/presynaptic_row_corrections_recheck_group_c_2026-12-29.md` and
`..._recheck_group_d_2026-12-29.md`. Until the rows are corrected, the three source kinds keep "other" in
`mechanistic_pathway_learning/graph/edge_evidence.py` and the 125 edges stay out of the curated family. The owner
asked on 29 December 2026 what remained unaddressed from the review, which is how this was found.

## What was applied, and by whom

Three rows whose correction the 21 December record specifies field by field, in a table of `now` and `proposed`
values. Writing those values is transcription, so it was done by the session on Opus 5; no judgement of this
session's own went into any cell. The rows whose correction is specified in prose rather than as cell values
(rows 8 to 11, the nicotinic subunits) were **not** applied: composing their evidence and limits cells from the
paper is research, and under CLAUDE.md it goes to a pass on Fable.

Row numbers are the table's current ones, after the four GABRB2 removals of decision 9.201 and the three ADRA1A
removals decision 9.208 made the same day, which took the table from 95 rows to 88. Rows 1 to 20 did not move, so
row 18 is the 21 December record's row 18; its rows 28 and 89 are now rows 26 and 83. The corrections were written
while the table still held 91 rows and were carried onto the 88-row table by merge, which touched no cell of them.

| row | gene, population | field | from | to |
|---|---|---|---|---|
| 18 | HTR1A, serotonergic | pmid | 11821026 | 15009637 |
| 18 | | doi | 10.1016/s0014-2999(01)01607-7 | 10.1046/j.1471-4159.2003.02267.x |
| 18 | | supporting_quote | the knockout paper's "did not alter 5-HT ... release" sentence | the 8-OH-DPAT sentence of PMID 15009637 |
| 26 | HRH3, serotonergic | species_evidence | both | rodent |
| 26 | | pmid | 35447544 | 1965326 |
| 26 | | doi | 10.1016/j.biopha.2022.112947 | 10.1007/BF00169038 |
| 26 | | supporting_quote | the review's "modulate" sentence | the H3 sentence of PMID 1965326 |
| 83 | HRH3, GABAergic | species_evidence | both | rodent |
| 83 | | pmid | 35447544 | 11483709 |
| 83 | | doi | 10.1016/j.biopha.2022.112947 | 10.1111/j.1469-7793.2001.00791.x |
| 83 | | mechanism | Gi/o, Cav2 inhibition | G protein, P/Q-type (Cav2.1) channel inhibition (ventromedial hypothalamus); cAMP/PKA at striato-pallidal terminals |
| 83 | | supporting_quote | the review's "modulate" sentence | the conclusion sentence of PMID 11483709 |

No sign changed. Every sign the rows carried is the sign the replacement source supports, which is what the
21 December record found: the defect was the citation and the quote, not the direction.

## The quotation check, by the session on Opus 5

The three replacement quotations were checked word for word against the PubMed records of PMID 15009637, 1965326 and
11483709, read through the PubMed connector on 29 December 2026 (DOIs 10.1046/j.1471-4159.2003.02267.x,
10.1007/BF00169038 and 10.1111/j.1469-7793.2001.00791.x). Each is verbatim in its abstract, and each DOI in the
record matches the DOI PubMed holds. This is the mechanical check CLAUDE.md puts on Opus; whether each quotation
supports what the row is cited for was settled by the Fable pass of 21 December 2026 and is not revisited here.

## What is still not in the table

- The mechanism cell of rows 18 and 27 rests on no source read by any pass. The 21 December record offers two ways
  for row 27 ("either leave it marked unsourced or shorten it to what a source states") and the table has no column
  for a marker, so both cells were left as they are rather than have this session choose.
- The restrictions and second sources the 21 December record asks to be recorded beside each row have nowhere to go:
  the table's eleven columns are gene, ligand, population, role, site, effect, mechanism, species, pmid, doi and
  quote. They stay in that record. Whether the table gains columns for them is not decided anywhere.
- Rows 8 to 11, the nicotinic subunits: certified, not applied, for the reason above.
- The ADRA1A rows are no longer in the table: decision 9.208 of 29 December 2026 removed all three on the owner's
  ruling "No, the lamina has to match", which arrived while these three corrections were being written. What stays
  open beside it is in that row: whether the loader may carry a receptor class without a gene, whether ADRA1B may
  stand on the serotonergic row, and whether a somatodendritic row for the GABAergic population is added on the
  conditional knockout.
- The GABA-A grid rows: waiting on the owner's rulings, which the thread of 29 December 2026 lists.

A fixture in `tests/test_neuronal_regulation.py` carried PMID 11821026 as row 18's identifier, copied from the table
before this correction. It is synthetic data and nothing asserts on the value, so it was set to 15009637 in the same
commit to keep it from reading as the row's citation.
