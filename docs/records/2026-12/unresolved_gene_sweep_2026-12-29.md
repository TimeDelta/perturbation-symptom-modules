# Every row that names a gene its own mechanism says was not resolved

Class: record. Recorded 29 December 2026. Append only.

**Why.** Decision 9.201 took GABRB2 off four rows of `docs/curated_presynaptic_receptors.csv` because a complete
grid of twelve rows named genes by convention rather than from a source. Checking a numbering correction afterwards
turned up a row outside that grid doing something similar, so the owner asked for the whole table to be swept. This
is that sweep. **Nothing is applied**: no row is edited, no gene added or removed. Read on `main` at 40cf499b, on
the table as it stands after 9.201, 91 rows.

## Method, and what it can and cannot find

Every one of the 91 rows' `mechanism` cells was read, not a guessed pattern matched, and any wording admitting that
the cited study did not pin the gene down was collected: "not resolved", "not determined", "not specified",
"presumed", "putative", "principal", "predominant", "subtype", "isoform", "composition", "homomeric".

**What this finds**: rows whose own text admits the gene is not resolved. **What it cannot find**: a row that names
a gene with no hedge at all and is unsourced anyway. That needs each cited study read against its row, which is
research and a much larger job than a text sweep. So this sweep's 12 rows are a floor, not a ceiling.

## The result: 12 rows, and 4 of them are outside the grid 9.201 ruled on

| rows | gene | wording | what is picked |
| --- | --- | --- | --- |
| 25, 54, 69, 74 | GABRA1 | "GABA-A; principal alpha subunit, composition not resolved in cited study" | one of six alpha subunits |
| 26, 55, 70, 75 | GABRG2 | "GABA-A; principal gamma subunit, composition not resolved in cited study" | one of three gamma subunits |
| **21, 82, 91** | **ADRA1A** | "Gq (alpha1; **subtype not resolved in cited study**)" | one of three alpha-1 adrenoceptors |
| **71** | **GLRA1** | "alpha-homomeric GlyR; **subunit not resolved in cited study**" | one of three alpha subunits |

The eight GABA-A rows are the grid 9.201 covers, now stripped of its four GABRB2 rows. The other four are new.

## The adrenoceptor rows are the same defect in another receptor family

Rows 21 (serotonergic, somatodendritic, PMID 25547714), 82 (GABAergic, presynaptic terminal, PMID 10691235) and 91
(glycinergic, presynaptic terminal, PMID 10691235) each name **ADRA1A** while saying the subtype was not resolved.
"Alpha1" in those mechanisms is the **receptor class**, alpha-1 adrenoceptors, of which there are three subtypes:
alpha-1A, alpha-1B and alpha-1D, that is ADRA1A, ADRA1B and ADRA1D.

Three things make this a stronger case than a single row:

1. **Neither sibling appears anywhere in the table.** ADRA1B and ADRA1D are absent from all 91 rows, so nothing
   suggests the curation weighed the three subtypes and chose.
2. **Two different cited studies.** 25547714 and 10691235 are separate papers, so this is not one study's wording
   carried through; it is a habit applied across sources.
3. **The other adrenoceptor rows carry no hedge.** Rows 6, 22, 32 and 33 name ADRA2A, and row 34 ADRB2, with
   mechanisms that state a transduction route and admit nothing unresolved. Whatever stands behind those rows, these
   three are marked by their own text as different.

## The glycine row

Row 71 (glutamatergic, presynaptic terminal, PMID 25339867) names **GLRA1** while saying the subunit was not
resolved. GLRA2 and GLRA3 appear nowhere in the table. Its wording is more careful than the GABA-A grid's, since
"alpha-homomeric" is a structural claim a study can support, but the gene in the gene column is still one alpha
subunit chosen from three.

## What this leaves for the owner

**Nothing here is applied, and these four rows are outside 9.201.** The questions, in the order a pass would take
them:

1. Do the three cited studies name an alpha-1 subtype anywhere in their full texts, or only the class? If only the
   class, the four rows fall under the same rule the twelve did.
2. Does PMID 25339867 name a glycine receptor alpha subunit, or only an alpha-homomeric receptor?
3. If none of them names a subtype, does the ruling that applied to GABRB2 apply here too, or does the owner want
   these weighed one at a time, as the standing rule for related decisions asks?

A pass on these four needs Fable and would read four full texts: 25547714, 10691235 (two rows), and 25339867.
