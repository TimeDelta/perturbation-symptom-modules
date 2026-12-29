# One subunit assignment across a whole grid: GABRB2 comes off four rows

Class: record. Recorded 29 December 2026. Append only.

**The ruling.** The owner ruled on 29 December 2026 that GABRB2 comes off the four rows that carried it and that the
finding covers all twelve rows of the grid. It reached this session relayed from another of the owner's chats, with
their approval to act on it.

## The finding

`docs/curated_presynaptic_receptors.csv` carried a complete grid: three GABA-A subunit genes across four
populations, twelve rows, no gaps.

| population | cited study | GABRA1 | GABRB2 | GABRG2 |
| --- | --- | --- | --- | --- |
| serotonergic | PMID 11071365 | 25 | 26 | 27 |
| histaminergic | PMID 27498778 | 55 | 56 | 57 |
| glutamatergic | PMID 26463733 | 71 | 72 | 73 |
| GABAergic | PMID 11071365 | 77 | 78 | 79 |

**All twelve carried one template, only the subunit word changing**: "ionotropic chloride (GABA-A; principal
*alpha | beta | gamma* subunit, composition not resolved in cited study)". None of the four cited studies addresses
subunit composition; each is a release or current measurement with a non-selective agonist. A complete grid filled
by one template is one assignment made by convention, not twelve separate curation judgements, and under the
owner's rule of 8 December 2026 that no gene is chosen by analogy, a gene goes on a step only where a source names
it for that step.

## What was applied

**Rows 26, 56, 72 and 78 are removed**, leaving 91 rows. Each was asserted to hold GABRB2 before removal.

**Why the rows were removed and not merely stripped of the gene.** There is no precedent in the table for an empty
`receptor_gene`, and `mechanistic_pathway_learning/graph/neurotransmission_regulation.py` builds node ids straight
from the cell: `gene, activation = f"GENE:{row.receptor_gene}", f"RCPT_{row.receptor_gene}"`, with no guard for a
blank. A blank cell would mint `GENE:` and `RCPT_` nodes and give them `member_of` and `activates` edges. The
sourced part of each row, that a GABA-A agonist reduces release in that population, is kept here in the record
rather than in a half-row that would put malformed nodes into the graph.

## What was not done

- **No gene was added anywhere.** GABRB3 is not put on row 56. The ruling was to take GABRB2 off, not to put
  another gene in its place, so that remains the owner's. The GABRB3 proposal for row 72 stays withdrawn
  (`8c36eb02`), the afferent class not matching.
- **No row outside the four was changed.** The ruling's "cover all twelve" is read here as stating the convention
  finding for the whole grid, which this record does, and not as stripping the eight remaining rows.

## A correction to the reading that came with the ruling

The relayed message proposed that rows 27, 72, 26 and 78 take no gene and that rows 25, 55, 71 and 77 are owed a
pass, 25, 71 and 77 having had none. **That reading was written before Corteen 2015's full text was obtained, which
happened the same day**, and the full text changes two of its items:

- **Row 77 (GABRA1, raphe GABAergic) is not unexamined and is not unsourced.** Corteen's abstract states that "all
  GABAergic as well as non-GABAergic, non-serotonergic neurons within the DRN expressed GABAAR alpha1 subunit
  immunoreactivity", and the full text's Figure 8 legend places that immunoreactivity "to the somatic and dendritic
  domains of these GAD67-GFP-immunopositive neurons". Gao et al. 1993 (PMID 8393540) is an independent second
  source in the rat: "both the alpha 1- and alpha 3-subunit-immunoreactivities are present in glutamate
  decarboxylase-positive neurons."
- **Row 79 (GABRG2, raphe GABAergic) has direct compartment evidence**, from the same figure: gamma2
  immunoreactivity "localised to somatic and dendritic compartments on these putative GABAergic neurons".

Two checks are owed on those quotations before they are relied on, both recorded in
`docs/drafts/presynaptic_subunits_2026-12-28/six_beta_gamma_rows.md`: the licence of the repository copy is
unverified, Crossref holding one entry whose `content-version` is `tdm`, and the text is the authors' manuscript
rather than the version of record.

Rows 25, 55 and 71 are, as the message said, unexamined, and are owed a pass.

## Still open, and the owner's

- Whether a sourced gene replaces GABRB2 on any of the four populations, row 56's GABRB3 included.
- Whether rows 25, 55 and 71 survive a pass of their own.
- Whether row 27's GABRG2 stands, Corteen's enrichment clause arguing against it.
- The `role=autoreceptor` on rows 77 and 79: the cited study reports no tetrodotoxin control for muscimol, so that
  role rests on the natural reading of the experiment and not a demonstrated one.

## Correction: removing the four rows renumbered the table (29 December 2026, later the same day)

**Every row number this record and row 9.201 used above, except 25, now points somewhere else.** Removing rows 26,
56, 72 and 78 shifts every row after them up, and nothing in this session's own text accounted for that. The
mapping, from the numbering before the removal to the numbering on `main` now:

| before | now | what it is |
| --- | --- | --- |
| 25 | **25** | GABRA1 on serotonergic |
| 26 | removed | was GABRB2 on serotonergic |
| 27 | **26** | GABRG2 on serotonergic |
| 55 | **54** | GABRA1 on histaminergic |
| 56 | removed | was GABRB2 on histaminergic |
| 57 | **55** | GABRG2 on histaminergic |
| 71 | **69** | GABRA1 on glutamatergic |
| 72 | removed | was GABRB2 on glutamatergic |
| 73 | **70** | GABRG2 on glutamatergic |
| 77 | **74** | GABRA1 on raphe GABAergic |
| 78 | removed | was GABRB2 on raphe GABAergic |
| 79 | **75** | GABRG2 on raphe GABAergic |

So, in the current numbering: the three GABRA1 rows owed a pass of their own are **25, 54 and 69**; the row Corteen's
full text supports on compartment is **74** (GABRA1) with **75** (GABRG2); and the row Corteen's enrichment clause
argues against is **26** (GABRG2 on serotonergic).

**The lesson, worth more than the mapping.** A row index into a table that rows get removed from is not a stable
reference, and this session used one in a decision row, a record, a draft and a decision-status reason within the
same hour. Later text in this record and in row 9.201 names rows by gene and population, with the index given only
as of a stated date. Earlier text above is left as it was written, since this record is append-only, and is read
against the table above.
