# Corteen et al. full text and the raphe GABA-A rows

Class: record. Written 29 December 2026 by a research pass on Fable 5.2 (model checked at the start; see the last
section for whether it held). **Proposals only: no CSV row, no existing file is edited.**

**Source read.** Corteen NL, Carter JA, Rudolph U, Belelli D, Lambert JJ, Swinny JD, "Localisation and
stress-induced plasticity of GABAA receptor subunits within the cellular networks of the mouse dorsal raphe
nucleus", Brain Struct Funct, doi 10.1007/s00429-014-0824-7, PMID 24973971 (cited in the repository as Corteen
2015). The owner's copy, `data/raw/owner_supplied/corteen_2015_dorsal_raphe_gabaa_subunits.pdf`, sha256
`8feffdd1be64d163f7d03462c41fdd3df6fbb1af5cb7fd813d6453733bb6f2ae` (confirmed), 60 pages, the authors' manuscript
and not the typeset version of record. Read from the file and its text extraction `/tmp/corteen_text.txt`; nothing
was fetched. Page numbers below are the manuscript's own. Quotations are from this manuscript; their word-for-word
check and the licence are not this pass's.

**Row numbers.** The records number rows as the grid stood before rows 26, 56, 72 and 78 were removed. In
`docs/curated_presynaptic_receptors.csv` as it stands (91 data rows) they are: row 25 = GABRA1, serotonergic (file
line 26); row 27 = GABRG2, serotonergic (file line 27); row 55 = GABRA1, histaminergic (file line 55); row 71 =
GABRA1, glutamatergic terminal (file line 70); row 77 = GABRA1, GABAergic (file line 75); row 79 = GABRG2,
GABAergic (file line 76).

**What the study is, in one paragraph.** Mouse dorsal raphe nucleus (DRN) only. Immunohistochemistry and confocal
microscopy for alpha1, alpha2, alpha3 and gamma2, with tryptophan hydroxylase (TPH) marking serotonergic neurons and
GAD67-GFP marking GABAergic ones; qPCR on DRN tissue punches for Gabra1, Gabra2, Gabra3 and Gabrg2. Alpha4, alpha5
and delta were looked for and not found; "all other subunits (beta; gamma1, 3; epsilon; pi) was not investigated"
(p. 16). The alpha1, alpha2 and alpha3 antibodies were checked on tissue from the matching gene-deleted mice; no
such control is reported for gamma2 in this study. It contains no functional measurement of release and nothing on
terminals of DRN neurons.

## Row 27: GABRG2 on serotonergic neurons, somatodendritic

**What the paper supports. The full text names gamma2 on identified serotonergic neurons.** The gamma2 paragraph of
the results (p. 22) has two sentences. The first puts the highest gamma2 signal on GAD67-GFP neurons. The second
reports co-localisation of alpha1 and gamma2 on GAD67-GFP neurons "as well as on TPH-immunopositive profiles which
co-localised with GABAAR alpha2 and alpha3 subunit signals (Fig. 8b, c)". So gamma2 immunoreactivity is on
TPH-immunopositive profiles. Two further passages say so independently of that sentence:

- Figure 8 legend, panels b and c (p. 46-47): "a proportion of GABAAR gamma2 subunit immunopositive puncta
  co-localised with GABAAR alpha2 subunit and GABAAR alpha3 subunit clusters on TPH immunopositive profiles", and
  (b1, c1) gamma2 clusters "on the somatic and dendritic compartments, but enriched on the dendritic domains of TPH
  immunopositive and TPH immunonegative profiles".
- Discussion (p. 29): "noticeably lower levels of GABAAR gamma2 signal associated with GABAAR alpha2/3 subunit
  immunoreactivity on serotonergic neurons".

Figure 8 itself (PDF page 58, looked at as an image) shows what the legend says: gamma2 puncta scattered over
TPH-labelled somata and dendrites in panels b1 and c1, against a strong continuous gamma2 outline on the GAD67-GFP
neuron of panel a2.

**A tension inside the paper, recorded and not settled.** The results sentence reads as "widespread
co-localisation" extending to TPH profiles; the legend of the same figure says gamma2 clusters "displayed minimal
co-localisation with GABAAR alpha2 and alpha3 subunit immunoreactive clusters" and calls it "sparse". The legend is
the more specific statement. So what stands is: gamma2 puncta are on serotonergic profiles, mostly dendritic, and
only some of them overlap the alpha2 or alpha3 clusters.

**What it does not support.** It does not quantify gamma2 on serotonergic neurons (no counts, no density, no
proportion of TPH cells), it reports no gene-deleted control for the gamma2 antibody, and the TPH-profile signal is
described as the lesser one. It says nothing about which beta accompanies it.

**The earlier reading.** `six_beta_gamma_rows.md` read the abstract's clause, gamma2 "enriched on GABAergic rather
than serotonergic neurons", as "evidence against row 27's GABRG2", and the record lists "Corteen's enrichment clause
arguing against it" as open. **That reading is wrong as to presence and right only as to relative level.** In
context "enriched ... rather than" is a comparison of intensity between two populations that both carry the signal;
the draft's own caveat ("Whether 5-HT neurons carry a lower level or none is in the full text") is answered: a lower
level, not none.

**Proposal.** Row 27's GABRG2 stands, re-sourced from Bagdy 2000 (which names no subunit) to Corteen for the gene,
with a note that the level is lower than on DRN GABAergic neurons and that the evidence is qualitative
immunofluorescence. `site=somatodendritic` fits: the signal is on TPH profiles with the alpha2/alpha3 clusters,
which the paper places mainly on dendrites. Second source: see "Second sources" below.

## Row 25: GABRA1 on serotonergic neurons, somatodendritic

**What the paper supports.** Alpha1 is named for identified serotonergic neurons, but for a counted minority of
them. The results list as the first alpha1 cell type "a sub-population of TPH-immunopositive neurons which displayed
GABAAR alpha1 subunit signal on their somata (Fig. 3b1)" (p. 16). The counts (p. 17-19, Fig. 4; means of 3 animals):
about 21% of TPH cells at the rostral level (46 of 220), about 7% at the midline level, which holds most TPH cells
(50 of 728), about 5% caudally (11 of 244); summing the reported means, 107 of 1192, about 9% (this pass's
arithmetic, not the paper's figure). The authors' own summary: "alpha1-GABAARs are not widely expressed on serotonin
neurons" (p. 17). The alpha1 antibody was checked on alpha1 gene-deleted tissue in this study.

**What the paper names instead for the population as a whole.** Alpha2 and alpha3: the abstract says "all
serotonergic neurons expressed immunoreactivity for the GABAAR alpha2 and 3 subunits"; the body puts both as
clusters mainly on TPH dendrites, alpha2 with about 45% of neuroligin-2 clusters on TPH profiles and alpha3 with
about 27% (results, p. 20; the discussion, p. 27, gives 36% for alpha3, an inconsistency inside the manuscript). Both
antibodies were checked on the matching gene-deleted tissue. The body gives no count of TPH cells carrying alpha2 or
alpha3, so the abstract's "all" is a qualitative statement.

**The earlier reading.** The record of 29 December calls row 25 unexamined. It is not: the first pass
(`docs/drafts/presynaptic_subunits_2026-12-28/report.md`, "Rows 25-27") found Gao et al. 1993 (PMID 8393540, rat,
abstract) reporting serotonergic neurons "devoid of alpha 1-subunit staining" and called row 25 contradicted.
Corteen's full text **narrows** that: in the mouse alpha1 is not absent from serotonergic neurons, it is on roughly
one in eleven, concentrated rostrally. Corteen's own account of Gao differs between two places in the manuscript
("to a lesser extent by serotonergic neurons", p. 8; "mainly expressed by non-serotonergic, GABAergic neurons", p.
16) and from the wording of Gao's abstract as the earlier pass logged it; Gao's full text has not been read by any
pass, so which is right for the rat is open.

**What follows under the rule.** A source does name GABRA1 for this population and compartment, so the row is not a
gene chosen by analogy in the strict sense. But the row as written (the "principal alpha subunit" of the
serotonergic population) is not what the source says: both sources agree alpha1 is not the principal alpha of
serotonergic neurons, and the row's own cited study (Bagdy 2000) is in the rat, where the one source read says
alpha1 is absent.

**Proposal (the owner's to rule).** One of:
- (a) Row 25's GABRA1 comes off, as the population-level assignment it claims is contradicted by both sources; or
- (b) it stays, re-sourced to Corteen and re-worded as a minority sub-population (mouse, rostral DRN), no longer
  "principal alpha subunit".
And, separately: GABRA3 and GABRA2 are the alpha genes a source names for serotonergic DRN neurons, GABRA3 by two
(Corteen, mouse; Gao, rat, abstract) and GABRA2 by one cell-identified source (Corteen). Adding either would be a
sourced gene, not an analogy, but the ruling of 29 December was to take a gene off and not to put another in, so
this is put as a question, not applied. This pass leans to (a) with GABRA3 offered, because the version closest to
physiology is the alpha the neurons mostly carry.

## Row 55: GABRA1 on histaminergic neurons

**The paper does not name any subunit for this population.** It is a study of the dorsal raphe nucleus only. The
text holds no mention of histaminergic neurons or the tuberomammillary nucleus (searched: "histamin", "tuberomam";
no hit). Under the rule that no gene is chosen by analogy, nothing in Corteen may be carried to row 55: alpha1 on
DRN GABAergic neurons says nothing about alpha1 on histaminergic neurons.

**The earlier reading.** "Unexamined" is not accurate for this row either. `report.md` ("Rows 55-56, second pass")
found alpha1 named for histaminergic neurons by Zecharia 2012 (PMID 22993424) and Uygun 2016 (PMID 27807161), one
laboratory group, both resting on Sergeeva 2002 (PMID 12405960), whose full text and single-cell RT-PCR table no
pass has read. That is where row 55's pass is still owed; this paper does not shorten it.

**Proposal.** No change from this paper. Row 55 stays as the earlier pass left it: alpha1 named (with alpha2) by
two secondary statements from one group; the primary, Sergeeva 2002, still to be read.

## Row 71: GABRA1 on glutamatergic terminals (low-threshold primary afferents)

**The paper does not name any subunit for this population or compartment.** No spinal cord, no primary afferents,
no axon terminal of any neuron is examined (searched: "spinal", "afferent", "presynap", "glutamat"; no hit; "axon
terminals" occurs once, about CRH). All of Corteen's localisation is somatic and dendritic. Under the rule, nothing
carries over.

**The earlier reading.** Again not unexamined: `report.md` ("Rows 71-73") found Paul, Zeilhofer and Fritschy 2012
(PMID 22522945, abstract only, publisher refused) naming alpha1 as one of four alpha subunits in myelinated-afferent
terminals "in roughly equal proportion". Its full text and a second independent source are what is owed.

**Proposal.** No change from this paper. Row 71 keeps its open question (alpha1 named, but as one of four with equal
weight; one source, abstract only).

## Row 77: GABRA1 on raphe GABAergic neurons, somatodendritic

**Confirmed, and strengthened.** The body says what the abstract says, with the cell identification and the
compartment:
- alpha1 on "all GFP-GAD67 immunopositive neurons (Fig. 3B2)" (p. 16-17), and in the discussion "confined to all
  cells which expressed the molecular signature of GABA, namely GAD67" (p. 26);
- compartment: signal "equally enriched on somatic as well as dendritic compartments" with MAP2 (p. 16), continuous
  or clustered along the membrane, and the Figure 8 legend clause the record already quotes;
- it co-localises extensively with gephyrin, and with gamma2 on the same GAD67-GFP neurons (Fig. 8a4);
- the alpha1 antibody was checked on alpha1 gene-deleted tissue (Fig. 2a, b).
So gene, population and `site=somatodendritic` are all named by this source. The record's reading of the abstract
and Figure 8 for row 77 is **confirmed**.

**Qualifications the full text adds.**
1. **GABAergic identity is by GAD67-GFP reporter**, two transgenic animals; the paper calls the cells "putative
   GABAergic neurons" and says they "likely represent local-circuit GABAergic interneurons" (Fig. 8 legend). The
   discussion notes that some DRN GABAergic neurons project out of the nucleus instead.
2. **Alpha1 is not the only alpha there.** Sparse alpha3 clusters sit on alpha1-positive GAD67-GFP profiles (Fig.
   6c; p. 21), and the discussion describes the non-serotonergic cells as ones "which co-expressed the GABAAR alpha1
   and 3 subunits". Gao 1993 says the same for the rat. Alpha1 is the dominant signal; "principal alpha" is a fair
   word here, unlike on row 25.
3. **A third alpha1 population** exists, neither TPH nor GAD67-GFP positive (p. 17), unidentified. Not a row.
4. **The autoreceptor role is not shown by this paper either.** It shows GABA-A subunits on the soma and dendrites
   of GABAergic neurons, with the inhibitory-synapse marker gephyrin, so these are receptors receiving GABAergic
   input onto a GABAergic neuron. Whose GABA reaches them (the same cell, a neighbouring interneuron, an afferent)
   is not examined. The effect on release is a prediction of the authors, not a measurement: activation on these
   cells, "the subsequent dampening of excitability and the consequent reduced quantal release of GABA" (p. 26).
   That agrees in direction with the row's -1 and with Bagdy's muscimol result, and it gives the "interneurons"
   branch of Bagdy's "interneurons or afferents" an anatomical substrate; it does not exclude the afferent branch
   and does not turn `role=autoreceptor` into a demonstrated role.
5. **Species.** Corteen is mouse; the row's cited release study (Bagdy 2000) is rat; Gao 1993 is rat.

**Proposal.** Row 77's GABRA1 stands, with Corteen as the source for gene, population and site and Gao 1993 beside
it. The mechanism cell should stop saying only "composition not resolved in cited study" and name where the subunit
is sourced. The role question stays open as the record has it.

## Row 79: GABRG2 on raphe GABAergic neurons, somatodendritic

**Confirmed.** Body (p. 22) and legend agree: GAD67-GFP neurons "exhibited the highest levels of GABAAR gamma2
subunit immunoreactivity", somatic and dendritic; Fig. 8a legend: "the majority of the GABAAR gamma2 subunit
immunoreactivity in the DRN is contained on GABAAR alpha1 subunit GAD67-GFP-immunopositive neurons"; widespread
co-localisation with alpha1 there. The figure shows a continuous gamma2 outline of the GFP-positive soma and
proximal dendrites. The record's reading for row 79 is **confirmed**.

**Qualifications.** (1) No gene-deleted control for gamma2 in this study: two gamma2 antibodies (guinea pig, from
Fritschy; rabbit, Synaptic Systems 224 003), specificity by earlier publications and matching pattern (Table 1; the
guinea-pig row's antigen cell reads "alpha 3N ... amino acids 1-29", which looks like a copying slip in the
manuscript and is worth checking against the version of record). (2) Enrichment is qualitative: no intensity
measurement or count is reported for gamma2. (3) The same points 1, 4 and 5 as under row 77.

**Proposal.** Row 79's GABRG2 stands, sourced to Corteen for gene, population and site.

## Other things in the full text that bear on the grid

- **No beta, anywhere.** "all other subunits (beta; gamma1, 3; epsilon; pi) was not investigated" (p. 16). Beta
  subunits appear again only in a general passage on phosphorylation and endocytosis (p. 32), naming no subtype and
  no cell. The removal of GABRB2 from rows 26 and 78 is untouched; this paper offers no replacement.
- **Alpha4, alpha5 and delta**: "we found no evidence for the expression" in the DRN (p. 15-16). Stated without
  data shown; relevant only if a later pass proposes one of them.
- **Tissue-level mRNA**: Gabra1, Gabra2, Gabra3 and Gabrg2 were all measured by qPCR in DRN punches (Table 3); stress
  raised Gabra2 by 13% and Gabra3 by 27%, and left Gabra1 and Gabrg2 unchanged. Tissue level, not cell-identified.
- **Synapses on serotonergic neurons are mostly dendritic**: 93% of gephyrin and of neuroligin-2 clusters on TPH
  profiles were on dendrites, 7% on somata (p. 15). This supports `site=somatodendritic` for the serotonergic rows
  and says the dendritic part dominates.
- **A regional pattern that does not match.** Templin 2012 (regional mRNA; quoted in `six_beta_gamma_rows.md`) has
  Gabrg2 enriched on the midline, the serotonergic zone; Corteen has gamma2 protein enriched on GABAergic cells.
  Message and protein, region and cell, are different measurements; recorded, not settled.
- **Not on the grid.** The paper reports nothing about GABA-B subunits, so the GABBR rows citing Bagdy 2000 are not
  touched.

## Second sources: which rows have two, which have one

| row | gene, population | sources naming the gene for identified cells of that population | count |
| --- | --- | --- | --- |
| 25 | GABRA1, serotonergic | Corteen (mouse): a minority, about 9%. Gao 1993 (rat, abstract): against | one for, one against |
| 27 | GABRG2, serotonergic | Corteen (mouse), at a lower level. Templin 2012 agrees in direction but is regional and declines the cell-level reading | **one** |
| 55 | GABRA1, histaminergic | not this paper. Zecharia 2012 and Uygun 2016, one group, secondary; primary unread | two statements, one group |
| 71 | GABRA1, afferent terminal | not this paper. Paul 2012, abstract, one of four alphas | **one** |
| 77 | GABRA1, raphe GABAergic | Corteen (mouse, full text) and Gao 1993 (rat, abstract), independent groups | **two** |
| 79 | GABRG2, raphe GABAergic | Corteen (mouse, full text) | **one** |

Second sources worth trying for rows 27 and 79, not tried by this pass (it was told to read the file and fetch
nothing): single-cell transcript data for DRN Tph2 and Gad neurons (Okaty 2020's data, of which the earlier pass
read only the text), and Gao 1993's full text, which may report a
gamma2 or pan-benzodiazepine-site antibody. These are named as places to look; nothing is asserted from them.

## Where the earlier records stand after the full text

| earlier statement | where | verdict |
| --- | --- | --- |
| Corteen's enrichment clause argues against row 27's GABRG2 | record, "Still open"; draft, "the same sentence rules against row 27" | **wrong as to presence**: gamma2 is on TPH profiles (results, Fig. 8 b-c legend, discussion); right only that the level is lower |
| "Whether 5-HT neurons carry a lower level or none is in the full text" | draft | answered: a lower level |
| Row 77: alpha1 on all DRN GABAergic neurons, somatic and dendritic | record | **confirmed**, with the reporter-identity and co-expressed-alpha3 qualifications |
| Row 79: gamma2 on DRN GABAergic neurons, somatic and dendritic | record | **confirmed**; no gamma2 knockout control, qualitative |
| No beta was examined, so GABRB2 on row 78 has no source | draft | **confirmed**, and it holds for row 26 too |
| Rows 25, 55 and 71 are unexamined | record | **not accurate**: `report.md` examined all three on 28-29 December; what is owed is their unread primaries |
| Row 25: alpha1 absent from serotonergic neurons (Gao, rat) | `report.md` | **narrowed** for the mouse: present on a rostral minority, about 9% overall |
| `role=autoreceptor` on 77 and 79 rests on a natural reading, not a demonstrated one | record | **stands**; Corteen adds an anatomical substrate and a prediction, no measurement |

## Limits of this pass

Read: the whole manuscript text (title to Table 3) and Figure 8 as an image. Figures 3, 4 and 6 were read by legend,
not looked at. Not done, by the brief: the licence, the word-for-word check of quotations, any fetch, any second
source. The text is the authors' manuscript; page numbers are its own and will not match the journal's. The 9%
figure is this pass's sum of the paper's reported means.

## Whether the model held

Fable 5.2 (claude-fable-5-2) at the start and, as far as this pass can tell, throughout; no notice of a fallback
was received before this section was written.

## Numbering, added by the session on 29 December 2026

This report numbers the rows as the records it answers do, which is the numbering `docs/curated_presynaptic_receptors.csv`
had **before** rows 26, 56, 72 and 78 were removed under decision 9.201 earlier the same day. Another session recorded
the shift in `docs/records/2026-12/gabrb2_convention_2026-12-29.md`. In the numbering on `main` now, the rows this
report judges are: **25** GABRA1 on serotonergic (unchanged), **26** GABRG2 on serotonergic (called 27 here), **54**
GABRA1 on histaminergic (55 here), **69** GABRA1 on glutamatergic terminals (71 here), **74** GABRA1 on raphe
GABAergic (77 here) and **75** GABRG2 on raphe GABAergic (79 here). Read every row number in the sections above
against that mapping; each section also names its gene and population, which do not move.
