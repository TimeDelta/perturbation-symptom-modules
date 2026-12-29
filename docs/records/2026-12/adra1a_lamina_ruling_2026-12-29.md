# ADRA1A comes off three rows: the lamina has to match

Class: record. Recorded 29 December 2026. Append only.

**The ruling.** The Group D recheck of 29 December 2026 put one question to the owner for both spinal ADRA1A rows:
whether a source in lamina X can name the gene for a lamina II row. The owner's answer, word for word as relayed
with their approval from another of their chats: **"No, the lamina has to match"**. The instruction relayed with it,
also with their approval: all three ADRA1A rows take no gene and are removed as decision 9.201's four were, no gene
is added anywhere, and the eight rows of the GABA-A grid are left alone.

## The three rows

Named by gene and population. **Row numbers are as of commit df4af7d2**, when `docs/curated_presynaptic_receptors.csv`
had 91 rows; the Group D records use the numbering before decision 9.201, given in the last column.

| population | site | cited study | row at df4af7d2 | row in the Group D records |
| --- | --- | --- | --- | --- |
| serotonergic | somatodendritic | PMID 25547714, Weber et al. 2015 | 21 | 21 |
| GABAergic | presynaptic terminal | PMID 10691235, Baba et al. 2000 part 1 | 82 | 86 |
| glycinergic | presynaptic terminal | PMID 10691235, Baba et al. 2000 part 1 | 91 | 95 |

Each row's mechanism cell read "Gq (alpha1; subtype not resolved in cited study)".

## Why each takes no gene

This is read from `docs/records/2026-12/presynaptic_row_corrections_recheck_group_d_2026-12-29.md`, whose three
verdicts were each written on Fable. It is not re-derived here.

- **Serotonergic.** The recheck: "ADRA1A comes off row 21: that part stands without qualification." Weber et al.
  2015 "names no subtype, tests no subtype-selective agent, and is not a study of this receptor".
- **GABAergic and glycinergic terminals.** The cited paper carries the terminal site, both transmitters and the
  sign, and its compounds are of the class: "an alpha-1 class agonist and two class antagonists (phenylephrine;
  prazosin and WB-4101), none of which separates alpha-1A from alpha-1B or alpha-1D". Two other sources name the
  subtype, and **each fails on a different ground**:
  - **Ohashi et al. 2019** (PMID 30981866) "used miniature currents and subtype antagonists and concluded for
    presynaptic terminals of GABAergic and glycinergic interneurons - in lamina X". It matches the rows in
    population, site and method and differs in lamina. **It fails on the lamina, by the owner's ruling recorded
    here.**
  - **Uchiyama et al. 2022** (PMID 34980215), the conditional knockout, is in the substantia gelatinosa, so its
    lamina matches. But it records spontaneous currents without tetrodotoxin and its authors attribute the effect to
    the inhibitory neurons themselves, so "the gene it names is therefore named for a somatodendritic step". **It
    fails on the site, by the recheck's verdict under the rule of 8 December 2026**, and it separates neither
    transmitter from the other.

**A correction to the wording relayed with the ruling.** The message called the two terminal rows' only gene-naming
source "the lamina X knockout". That joins two sources into one: the lamina X source is Ohashi et al. 2019 and is
pharmacology, and the knockout is Uchiyama et al. 2022 and is in lamina II. The outcome is the same under either
description. It is recorded because which source failed on which ground decides what would reopen a row: a lamina II
study with miniature currents and a subtype-selective compound would, and another lamina X one would not.

## What was applied

**The three rows are removed**, 91 rows to 88, each asserted to hold ADRA1A with the population and the PMID above
before it went. They are removed and not left with an empty gene cell for the reason
`docs/records/2026-12/gabrb2_convention_2026-12-29.md` states for decision 9.201:
`mechanistic_pathway_learning/graph/neurotransmission_regulation.py` builds node ids straight from the cell with no
guard for a blank, so an empty gene would mint `GENE:` and `RCPT_` nodes with edges.

**The removal renumbers the table again.** Every row after the serotonergic ADRA1A row moves up by one and every row
after the GABAergic one by two. The eight rows of the GABA-A grid, 25, 26, 54, 55, 69, 70, 74 and 75 at df4af7d2,
are 24, 25, 53, 54, 68, 69, 73 and 74 after this removal, and the GLRA1 row on the glutamatergic terminal, 71 at
df4af7d2, is 70.

## What leaves the graph, and when

**Measured on the v0.5 release** (v5 rebuild of 14 December 2026): the receptor activation node `RCPT_ADRA1A` has
exactly three `regulates_release` edges, one per row, onto `RCT_380901` ("heteroreceptor, somatodendritic (PMID
25547714)"), `RCT_888589` and `MAR_GLYCINE_RELEASE` (both "heteroreceptor, presynaptic_terminal (PMID 10691235)").
`GENE:ADRA1A` and `PROTEIN:ADRA1A` rest on other sources, the protein node holding 16 in-edges and 21 out-edges, and
are untouched. **No committed graph changes with this commit**: v0.5 still holds the three edges, and they go at the
next rebuild.

**The cost, stated because the project's first rule asks for it.** With these rows the graph loses three effects
whose cited studies do support them for the receptor class: the alpha-1 excitation of serotonergic neurons by
noradrenaline, and the alpha-1 enhancement of GABA and of glycine release in the substantia gelatinosa. The class is
sourced in each case and only the subtype is not. The 21 December record names the alternative, a change to the
loader so that a row can carry a receptor class without a gene ("the row is removed unless the loader changes"). It
is not taken here and is the owner's.

## Not done, and still open

- **No gene is added anywhere.** For the serotonergic row the recheck found that "one source on disk names alpha-1b
  for this step in words", so whether ADRA1B may stand there "is a reading of the owner's rule to be put to the
  owner". This ruling does not settle it.
- **No row is added.** The recheck notes that for the GABAergic population "the nearest sourced alternative for row
  86 is not a terminal row at all": the knockout with the cited paper's companion supports a somatodendritic row.
- **The loader is unchanged.**
- **The eight GABA-A grid rows are untouched**, as decision 9.201 left them.
- This session's own pass on these three rows earlier the same day
  (`docs/records/2026-12/unresolved_gene_sweep_2026-12-29.md`) read abstracts only and called them unsettled. The
  Group D recheck read further, and for these rows it is the record to rely on.

## Related, each decided on its own

Decision 9.201 (the GABA-A grid; these three rows sit outside it); the Group D section of
`docs/records/2026-12/presynaptic_row_corrections_2026-12-21.md` (written 24 December 2026) and its recheck named
above; decision 9.122.
