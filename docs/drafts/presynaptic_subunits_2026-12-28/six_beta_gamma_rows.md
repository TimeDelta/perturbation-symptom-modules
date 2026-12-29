# The six beta and gamma rows: the third Fable pass, which finished

Class: draft. Written 29 December 2026.

**This pass ran on Fable throughout and reported no model change**, unlike the two before it, which both fell back
mid-run and stopped themselves. The only deliberate difference was the brief: the six rows were given inline with
the one rule they needed, and the pass was pointed at no project file, where the earlier briefs opened by loading
`CLAUDE.md` and carried the previous passes' findings. That is one trial, not a demonstration, but it is the
difference worth noting if a fourth is ever briefed.

**Nothing is applied.** No row is edited, no gene added or removed, no licence verified. The findings here are
findings; the ruling is the owner's.

## The result, in one line

Of the six rows, **two have a source naming the gene for that population**: row 73 (GABRG2, primary afferents) and
row 79 (GABRG2, raphe GABAergic neurons). **No source names beta2 for any of the three populations at the step the
row describes.**

## What that makes of GABRB2 across the whole table

`docs/curated_presynaptic_receptors.csv` carries GABRB2 on four rows, and all four have now been examined across
three passes. **Not one is supported, and in the two places where a beta subtype is named at all, it is beta3.**

| row | population | what the sources say |
| --- | --- | --- |
| 26 | serotonergic | no source found naming any beta for identified 5-HT neurons |
| 56 | histaminergic | beta3: "Histaminergic neurons principally express alpha1beta3gamma2 and alpha2beta3gamma2 GABA_A receptors" (Uygun 2016); Zecharia 2012 lists beta1 and beta3 and no beta2 |
| 72 | glutamatergic terminal | beta3: Lorenzo 2014 found "GABA(A)R beta3 subunits in small afferent terminals", and Chen 2014 made "conditional nociceptor-specific beta3-GABAAR knockout mice" with a functional loss of presynaptic receptors. Beta2 is named for ganglion cell bodies only, and Ma 1993 reports beta2 in embryo but "only alpha 2, beta 3, and gamma 2 subunit mRNAs were reliably detected in the adult" |
| 78 | GABAergic raphe | no source found; Templin 2012's beta2 is regional, and the paper itself says "Additional studies are required to determine how these genes distribute to 5-HT and non-5-HT cell populations" |

So this reads as one assignment repeated across four populations rather than four separate curation errors, which is
what a reader of any single row would conclude. **GABRB3 is the gene the sources name wherever they name one.**

## The two rows that do have a source, with their limits

- **Row 73 (GABRG2, primary afferents).** Gamma2 mRNA is named in ganglion neurons by Persohn 1991 and Ma 1993,
  persisting in the adult, and Bohlhalter 1996 reports staining in laminae I-III "presumably localized on primary
  afferent terminals". **The terminal localisation is the authors' inference**, not an ultrastructural
  demonstration, and the pass says so.
- **Row 79 (GABRG2, raphe GABAergic).** Corteen 2015: "immunoreactivity for the GABAAR gamma2 subunit was enriched
  on GABAergic rather than serotonergic neurons." **One source, abstract only**, the full text being unreachable.

## And the same sentence rules against row 27

Corteen's clause places gamma2 preferentially on the GABAergic population **rather than** the serotonergic one. That
is evidence against row 27's GABRG2 on serotonergic neurons at the same time as it supports row 79. Whether 5-HT
neurons carry a lower level or none is in the full text, which was not reached.

## A correction to what the earlier passes assumed about Europe PMC

The first two passes treated Europe PMC's HTTP 500s as transient and retried them. This pass observed the pattern:
**every open-access record answered 200 and every non-open-access one answered 500**, which "looks systematic, not
transient". If that holds, retrying those addresses is wasted effort and the 500 is an access boundary wearing a
server error's clothes. Worth confirming before the next pass spends tries on it. PMC's own article pages, which
worked for the second pass, answered with a check that the visitor is human this time and were respected as a
refusal.

## What would change these verdicts

Corteen 2015's full text (Brain Struct Funct 220:2739) settles whether 5-HT neurons carry gamma2 at all and whether
any beta was stained on either population; Springer answered 503 on its robots file five times. Lorenzo 2014's full
text may say whether beta2 was tested at terminals rather than in the ganglion. Both are candidates for the owner's
own library access.

# Named GABA-A beta and gamma subtypes for rows 26, 27, 72, 73, 78, 79

Pass run 29 December 2026 (UTC) on Fable 5.2. Working log: `report.progress.md`; saved pages in `pages/` (each with address, time, SHA-256).
Rule applied: a subtype counts only where a source names that subtype for that population; a sibling (beta1, beta3) or a
pan-antibody ("beta2,3") does not support beta2. Quotations are verbatim from the rendering named; PubMed-abstract quotes
keep PubMed's spelling ("alpha 2", "beta 2").

## Summary

| population | beta: is one named? | gamma: is one named? |
|---|---|---|
| serotonergic (raphe 5-HT neurons) | No source found naming a beta for identified 5-HT neurons. Regional hint is beta1, not beta2. | gamma2 only weakly: Corteen 2015 (abstract) names gamma2 but as enriched on GABAergic "rather than" serotonergic neurons; regional Gabrg2/Gabrg3 mRNA in the 5-HT zone. Full text not obtained. |
| glutamatergic (primary afferent terminals) | beta3 is the beta named at the terminals (Lorenzo 2014; Chen 2014). beta2 is named only for DRG cell bodies (Persohn 1991; Maddox 2004; Wang 2021), contradicted for adult rat by Ma 1993. No source shows beta2 at the terminal. | gamma2: named. DRG neuron mRNA (Persohn 1991; Ma 1993) and, by inference, at the terminals (Bohlhalter 1996). |
| GABAergic (raphe GABA neurons) | No source found naming a beta for identified raphe GABA neurons. Regional hint: Gabrb2 mRNA in the paramedial (GABA-neuron) zone. | gamma2: named (Corteen 2015, abstract). |

## 1. Serotonergic (rows 26, 27)

**Beta: no source found.**
- Corteen 2015 (PMID 24973971, doi 10.1007/s00429-014-0824-7), the one cell-identified study of mouse DRN, names
  alpha1, alpha2, alpha3 and gamma2 in its abstract and no beta. Its full text was not obtained (routes below), so
  whether the paper stained a beta is not known.
- Templin 2012 (PMID 22534482, doi 10.1016/j.brainres.2012.03.066; full text read through the PubMed connector) is
  regional, not cell-identified, and the beta it puts in the 5-HT (midline) zone is beta1, with beta2 in the other zone:
  "GABA-A subunits that displayed enriched midline expression include Gabrb1, Gabrg2, and Gabrg3 genes while those
  associated with lateral expressions are Gabra1, Gabrb2, and Gabrq genes." The authors decline the cell-level reading:
  "Additional studies are required to determine how these genes distribute to 5-HT and non-5-HT cell populations in the DR".
- Okaty 2020 (PMID 32568072, doi 10.7554/eLife.55523; open access, full text read), single-cell RNA-seq of Pet1
  neurons: the text names Gabrq, Gabre, Gabrg3, Gabra2 and Gabra1 and no beta subunit.
- Gao 1993 (doi 10.1016/0306-4522(93)90582-z) and Rodriguez-Pallares 2001 (PMID 11918349): abstracts name alpha
  subunits only. Full texts not read.

**Gamma: gamma2 is named, but the one cell-identified statement says it is the lesser site.**
- Corteen 2015, abstract (PubMed): "Intriguingly, immunoreactivity for the GABAAR gamma2 subunit was enriched on
  GABAergic rather than serotonergic neurons." This names gamma2 in the DRN and places it preferentially on the other
  population; whether 5-HT neurons carry a lower level or none is in the full text, which was not obtained.
- Templin 2012 (regional): "Garb1 and Gabrg2 were enriched on the midline throughout the rostro-caudal axis of the DR,
  whereas Gabrg3 was enriched in the ventral DR at mid-rostro-caudal levels." [sic "Garb1"]
- Okaty 2020: Gabrg3 named in Pet1 neurons, cluster-dependent ("significantly enriched in cluster nine").
- So: no source read states plainly that identified 5-HT neurons carry gamma2. Row 27 rests on a regional pattern and
  an abstract that points the other way.

## 2. Glutamatergic, presynaptic terminal (rows 72, 73)

Row source Betelli 2015 (PMID 26463733; full text read, `pages/da59c8508e29f29d.txt`) names no subunit: its only
sentence is "GABAA receptor subunits are expressed on the Aβ and Aδ fiber terminals in this region [29]".
Paul 2012 (PMID 22522945): abstract names alpha1-3 and alpha5 in primary afferent terminals, no beta or gamma; full
text refused (Wiley 403).

**Beta: the beta named at the terminal is beta3. beta2 is named for the cell body only.**
- At the terminal, beta3: Lorenzo 2014 (PMID 24920633, doi 10.1523/JNEUROSCI.0159-14.2014), abstract: "the GABA(A)R
  α2/α3/α5 and β3 subunits were significantly expressed in both terminal types" and "Ultrastructural
  immunocytochemistry confirmed the presence of GABA(A)R β3 subunits in small afferent terminals." (rat, CGRP+ and IB4+
  terminals). Full text not obtained, so whether beta2 was tested there is not known.
- Functional, beta3: Chen 2014 (PMID 25354791, doi 10.1038/ncomms6331; open access, full text read): "we generated
  conditional nociceptor-specific β3-GABAAR knockout mice (sns- β3−/−) by crossing mice carrying the floxed Gabrb3
  allele" and "The amplitude of GABAAR current is significantly reduced in sns- β3−/− mice compared with WT mice,
  demonstrating a functional loss of presynaptic GABAARs." The paper does not mention beta2. Liu 2022
  (PMID 35954234, doi 10.3390/cells11152390) uses the same Gabrb3 deletion.
- beta2 in DRG cell bodies (not terminals):
  - Persohn 1991 (PMID 1654537, doi 10.1016/0306-4522(91)90392-2), abstract, rat in situ hybridisation: "gamma 2
    transcripts were confined to a subpopulation of large and small neurons. Furthermore, beta 2 and alpha 1
    transcripts were even more restricted in their distribution."
  - Maddox 2004 (PMID 15063094, doi 10.1016/j.devbrainres.2004.01.001), abstract, human DRG cultures: "alpha2 and
    beta3 mRNA were expressed in all embryonic and adult cultures, while beta2 mRNA was present in all adult cultures
    but none of the embryonic cultures."
  - Wang 2021 (PMID 34385921, doi 10.3389/fphar.2021.702218; open access, full text read), rat DRG
    immunohistochemistry: "The GABAA receptor subunits α1, α4, α5, and β2 ([ref]) were strongly expressed in the
    majority of DRG neurons" (the bracket is a figure reference removed by my text extraction).
  - Against, adult rat: Ma 1993 (PMID 7509352, doi 10.1002/cne.903380303), abstract: "DRG cells expressed alpha 2,
    alpha 3, alpha 5, beta 2, beta 3, and gamma 2 subunit mRNAs during embryogenesis but only alpha 2, beta 3, and
    gamma 2 subunit mRNAs were reliably detected in the adult."
- Bohlhalter 1996 used an antibody to "beta 2,3", which does not separate the two.
- Verdict for row 72: beta2 is named in primary sensory neurons' somata by three sources and disputed by one; no
  source names beta2 at the central terminal, where the named beta is beta3. Under the rule this does not put GABRB2
  on a presynaptic-terminal edge; GABRB3 is the sourced gene for that step.

**Gamma: gamma2 is named.**
- Persohn 1991 and Ma 1993 (quotes above): gamma2 mRNA in DRG neurons, persisting in the adult.
- Bohlhalter 1996 (PMID 8613794, doi 10.1523/JNEUROSCI.16-01-00283.1996), abstract: "an intense diffuse staining was
  observed in laminae I--III for the subunits alpha 2, alpha 3, beta 2,3, and gamma 2, presumably localized on primary
  afferent terminals." The localisation is the authors' inference ("presumably"), drawn from diffuse staining plus DRG
  mRNA; it is not an ultrastructural demonstration.
- Maddox 2004: "gamma2S" in at least half of human DRG cultures, and no gamma2L.
- Du 2017 (PMID 28375159, doi 10.1172/JCI86812; full text read), whole-ganglion RT-PCR: "particularly strong
  expression of α1–2 and γ1–2 subunits". Tissue level.
- No source read demonstrates gamma2 protein on an identified afferent terminal directly; the support is DRG mRNA plus
  Bohlhalter's inferred localisation.

## 3. GABAergic, raphe (rows 78, 79)

**Beta: no source found.**
- Corteen 2015 abstract names alpha1 and gamma2 for DRN GABAergic neurons and no beta. Full text not obtained.
- Gao 1993 abstract: alpha1 and alpha3 in glutamate decarboxylase-positive raphe neurons; no beta.
- Templin 2012 (regional only): "Three other subunits, Gabra1 (GABA-A receptor alpha1), Gabrb2 (GABA-A receptor,
  beta-2) ad Gabrq (GABA-A receptor, theta) appeared enriched in a paramedial distribution (Fig. 9)." [sic "ad"] The
  paramedial zone is where the paper's VGAT reference pattern lies, and Gabrb2 co-varies there with Gabra1, which
  Corteen puts on all DRN GABAergic neurons. That is a hint consistent with beta2, not a source naming beta2 for
  raphe GABA neurons; the authors say the cell-level assignment is not made.
- Araki 2016 (PMID 26365570), abstract: dorsal raphe tissue mRNA for "GABA(A) receptor α1, β2 and γ2 subunits" was
  measured (unchanged by isolation rearing). Tissue level; shows beta2 mRNA is present in the nucleus, not in which cell.

**Gamma: gamma2 is named.**
- Corteen 2015 (PMID 24973971, doi 10.1007/s00429-014-0824-7), abstract: "Intriguingly, immunoreactivity for the
  GABAAR gamma2 subunit was enriched on GABAergic rather than serotonergic neurons." Mouse DRN, immunohistochemistry
  with confocal microscopy. Abstract only; one source. A second cell-identified source was looked for and not found.

## Sources tried and how each ended

Read in full: Betelli 2015, Chen 2014, Comitato & Bardoni 2021, Du 2017, Wang 2021, Liu 2022, Huang 2019, Okaty 2020
(all Europe PMC `fullTextXML`, open access); Templin 2012 (PubMed connector full text). Passages only: Bohlhalter 1996
(Consensus full-text tool, licence CC BY-NC-SA 4.0 by Crossref's version-of-record entry; the text is OCR and was not
quoted, the PubMed abstract was).
Abstract only: Bagdy 2000, Corteen 2015, Lorenzo 2014, Paul 2012, Gao 1993, Rodriguez-Pallares 2001, Persohn 1991,
Ma 1993, Maddox 2004, Araki 2016, Tyndale 1999, Waldvogel 2010, Moragues 2000, Sergeeva 2002 (histaminergic neurons,
not one of the three populations).
Refusals, respected: pmc.ncbi.nlm.nih.gov (human check, both articles tried); jneurosci.org 403; onlinelibrary.wiley.com
403; researchportal.port.ac.uk 403; core.ac.uk 403; discovery.dundee.ac.uk 403.
Transient, never read: link.springer.com robots file 503 on four tries (Corteen); Europe PMC `fullTextXML` 500 on every
try for Lorenzo (10 tries), Witschi 2011, Zimmerman 2019, Zeilhofer 2012, Orefice 2016, Okaty 2015, Li 2024,
Spaethling 2014. Every open-access record answered 200 and every non-open-access one 500, so this looks systematic.
Not permitted: Consensus full text for Corteen (Crossref holds a text-mining entry only), Paul (Wiley terms) and
Lorenzo (Crossref licence field empty).
Searches: PubMed (3), Consensus (4), Europe PMC full-text search (3), web search (1).

## What would change these verdicts

- Corteen 2015 full text (Brain Struct Funct 220:2739): settles whether 5-HT neurons carry gamma2 at all, and whether
  any beta was stained on either cell type. It is the only cell-identified DRN source, and both raphe gamma verdicts
  rest on its abstract.
- Lorenzo 2014 full text: its qRT-PCR may report beta2 and gamma2 in DRG, and whether beta2 was tested at terminals.
- Not searched, because the rule excludes them: beta2/gamma2 in GABAergic or glutamatergic neurons of other regions.

---

## Corteen 2015: every route this container has, tried and closed (29 December 2026)

Corteen et al. 2015, *Brain Struct Funct* 220:2739, PMID 24973971, doi 10.1007/s00429-014-0824-7, is the one paper
that would settle both row 27 and row 79: whether identified 5-HT neurons carry gamma2 at all, and whether the
gamma2 enrichment on GABAergic neurons rests on more than the abstract's clause. **It was not read. The paper's
content is not quoted or relied on anywhere above beyond its abstract.**

The routes, so that no later session spends them again:

| route | result |
| --- | --- |
| `link.springer.com/article/10.1007/s00429-014-0824-7` | robots file answered **HTTP 503** on six tries across several hours. Under the owner's ruling a 503 is not a refusal and is retried, which is why it was tried again; but the rules cannot be read, so the page is not fetched |
| PubMed Central | **no copy exists**: Europe PMC's record gives `pmcid: none`, `isOpenAccess: N`, `inEPMC: N` |
| Europe PMC `fullTextXML` | not held, for the same reason |
| CORE repository PDF, `core.ac.uk/download/29587382.pdf` | **HTTP 403**, a refusal, respected |
| `researchportal.port.ac.uk`, `discovery.dundee.ac.uk` | **HTTP 403** each, refusals, respected |
| Consensus full-text tool | **not permitted**: Crossref holds a text-mining entry only, and the article carries no open licence |
| Wiley's gateway | **wrong publisher.** This is Springer. Wiley reaches *J Comp Neurol*, which is Waldvogel 2010 and Paul 2012 |

**For the owner to open**, if their library reaches it: `https://doi.org/10.1007/s00429-014-0824-7`. Two questions
would close on it — whether 5-HT neurons carry gamma2 at any level, and whether any beta subunit was stained on
either cell population, which no source read names for the raphe at all.

**Added 29 December 2026: the 503 is Springer's, not this container's.** The owner reports the same 503 from their own network, last night and this morning, so a later session should not spend time on this container's networking or its proxy. **And a second full-text link exists, which the owner believed did not**: the CORE repository copy at `core.ac.uk/download/29587382.pdf`. It refused this reader with HTTP 403, which was respected as a refusal and must be. But a 403 to an automated reader is frequently a check for a human rather than a licence boundary, so a browser may be served where this reader was not, and the same holds for the two institutional portals. Worth one try before the paper is called unreachable.

**A caution about what a search engine returned.** A web search summarising this paper also described a related
Corteen thesis as reporting alpha1 in non-principal putative interneurons and alpha2 and alpha3 in principal
monoaminergic cells. That is a search engine's paraphrase of a work nobody here has opened, not a quotation from a
source, and it is recorded only so that a later session recognises it as such rather than mistaking it for evidence.

---

## A correction to this draft, and two findings upstream of it (29 December 2026)

A fourth Fable pass was asked to adjudicate a drafted ruling on the GABRB2 rows. **It fell back from Fable and
stopped, as the first two did**, so it adjudicated nothing. What it found first stands on its own, and one item
corrects this draft.

### 1. The beta3 re-sourcing for row 72 does not hold as this draft states it

**This draft says row 72's GABRB2 should be re-sourced to GABRB3, naming Lorenzo 2014 and Chen 2014. The afferent
class does not match, and this draft did not notice.** Row 72's own cited study is Betelli, MacDermott and Bardoni
2015, titled, verbatim from its saved copy, "Transient, activity dependent inhibition of transmitter release from
**low threshold** afferents mediated by GABAA receptors in spinal cord lamina III/IV". Its subject is A-fibre
low-threshold afferents. Both beta3 sources are about **nociceptive, small-diameter** terminals: Lorenzo's are CGRP+
and IB4+, and Chen's knockout is driven by the nociceptor-specific Nav1.8 promoter, as its own text says —
"conditional nociceptor-specific beta3-GABA_A_R knockout mice (sns-beta3-/-) by crossing mice carrying the floxed
Gabrb3 allele (Gabrb3 fl/fl) to a mouse line expressing Cre recombinase under the control of the
nociceptor-specific sodium channel Na_v_1.8 promotor".

So **beta3 is named for a different afferent class than row 72's step**, and proposing it there is the same move the
rule bars, one step further out. Row 72 takes no gene on this evidence, and the beta3 proposal for it is withdrawn
from this draft. Row 56's beta3 is untouched by this: its sources are about the histaminergic neurons the row names.

### 2. The rows may not be presynaptic at all, which is upstream of every subunit question

The table is of presynaptic receptors. Bagdy, Kiraly and Harsing 2000, the cited study for rows 25-27 and 77-79,
concludes verbatim: "These findings indicate the presence of **postsynaptic** GABA(A) and GABA(B) receptors located
on serotonergic neurons." And Sun et al. 2016, the cited study for rows 55-57, records sIPSCs and mIPSCs **in**
histaminergic neurons, where the receptor measured is on the recorded cell. If that holds, the subunit question is
being asked of rows whose own sources may not place the receptor presynaptically, and no choice of subunit fixes
that. This is **not settled here** and is the owner's to weigh; it extends the autoreceptor defect recorded earlier
from rows 77-79 to a wider set.

### 3. Two quotations this draft relies on: checked, and verified

The pass could not reach Uygun 2016 or Chen 2014 today, Europe PMC answering 500, and marked both quotations
unverified. **Checked against the pages earlier passes saved, both are verbatim**: Uygun's "Histaminergic neurons
principally express alpha1beta3gamma2 and alpha2beta3gamma2 GABA_A_ receptors" and Chen's three sentences, in
PMC4220496. They are verified by an earlier reading, not unsupported.

A fault of this session's own, recorded because it nearly produced a false correction: the first check of Chen's
sentences reported them absent, because the comparison collapsed whitespace but did not strip XML tags from the
saved page. With the markup stripped, all three are present. The check was wrong, not the quotation.

### Correction to section 2 above, made the same day

**Section 2 overstated the finding, and this session passed it on without the check that deflates it.** The claim
was that these rows "may not be presynaptic at all", resting on the file being named
`curated_presynaptic_receptors.csv` while its cited studies describe postsynaptic or somatodendritic receptors.

**The file has a `site` column, and it already draws that distinction.** Across its 95 rows: 66 are
`presynaptic_terminal` and 29 are `somatodendritic`. And **every row citing the two studies in question is already
marked `somatodendritic`** — rows 23 to 27 and 84 for the serotonergic and GABAergic raphe, 55 to 57 for the
histaminergic, 77 to 79 for the GABAergic autoreceptor.

So the two quotations do not contradict the rows. A somatodendritic receptor on a serotonergic neuron **is**
postsynaptic in the classical sense, which is what Bagdy's "postsynaptic GABA(A) and GABA(B) receptors located on
serotonergic neurons" says; and a receptor carrying sIPSCs recorded **in** a histaminergic neuron is a receptor on
that neuron's soma or dendrites, which is what `somatodendritic` records. The conflict was with the file's name,
not with its data.

**What survives the correction, and it is narrower:**

- **The file's name is misleading**, since it holds 29 somatodendritic rows. That is a naming matter for the owner,
  not a defect in a row.
- **The autoreceptor question on rows 77 to 79 stands**, unchanged by this. Bagdy places receptors on
  *serotonergic* neurons; those rows assert a GABA-A **autoreceptor on GABAergic** neurons. That is a question of
  which cell carries the receptor, not of pre- against postsynaptic, and the correction here does not touch it.
- **Rows 72 and 73 are untouched**: they are `presynaptic_terminal`, and Betelli is about presynaptic inhibition of
  transmitter release, so they sit correctly on this axis.

Recorded as a fault of this session's reporting: an alarm was relayed from a stopped pass and written into this
draft before the file's own `site` column was read, which took one command and would have scoped it correctly the
first time.

### What the two cited abstracts actually say, read in full (29 December 2026)

Both abstracts were read through the PubMed connector today. According to PubMed, both quotations are verbatim, and
reading the whole abstract rather than its conclusion changes the answer on both sides of the earlier exchange.

**Bagdy, Kiraly and Harsing 2000**, doi 10.1023/a:1007672008297, rows 23-27 and 77-79.

- The quotation is exact: "These findings indicate the presence of postsynaptic GABA(A) and GABA(B) receptors
  located on serotonergic neurons." **It is about the serotonergic side**, and it rests on a specific experiment:
  "Muscimol (10 microM) and baclofen (100 microM) also inhibited [3H]serotonin release after depletion of GABAergic
  neurons by isoniazid pretreatment." The effect survives removal of the GABAergic neurons, so the receptor is on
  the serotonergic cell. That is a reasonable basis and it is consistent with rows 23 to 27.
- **The GABAergic rows are not baseless, against the alarm as relayed.** The paper's first result is that muscimol
  "inhibited [3H]serotonin **and [3H]GABA release**". A GABA-A agonist reducing GABA release is what rows 77 to 79
  assert, so the cited study does support a GABA-A receptor acting on the GABAergic population.
- **But the paper does not resolve where that receptor sits, and says so.** Its conclusion is "reciprocal influence
  exists between serotonergic projection neurons and the GABAergic **interneurons or afferents** in the raphe
  nuclei". Interneurons or afferents is the unresolved alternative: a receptor on a local interneuron's soma and
  dendrites, or one on an incoming afferent terminal. **So `site=somatodendritic` on rows 77 to 79 is not what this
  source resolves**, and that, not pre- against postsynaptic, is the defect in them. The role of autoreceptor is
  supported; the site is the row's own choice between two possibilities the authors left open.

**Sun et al. 2016**, doi 10.1038/aps.2016.66, rows 55-57.

- **The somatodendritic marking is right.** The receptor carrying the recorded currents is on the histaminergic
  neuron: the currents are "spontaneous and miniature inhibitory postsynaptic currents (sIPSCs and mIPSCs), which
  were abolished in the presence of the GABA_A_ receptor antagonist bicuculline". Ethanol raised their **amplitude**
  as well as their frequency, and an amplitude change is a postsynaptic reading.
- **And the presynaptic element in this paper is GABA_B, not GABA-A**: "ethanol-mediated enhancement of sIPSCs and
  mIPSCs was significantly attenuated when the slices were pretreated with the GABA_B_ agonist baclofen". So the
  title's "at both pre- and postsynaptic sites" does not put a GABA-A receptor presynaptically, and rows 55 to 57
  are correctly placed.

**Where this leaves the question.** Of the twelve rows, the site marking is sound for the serotonergic and
histaminergic sets on the evidence of their own cited studies, and **unresolved for rows 77 to 79**, where the
source names two possible locations and the row picks one. That is a narrower and more precise finding than either
"the rows may not be presynaptic" or "the site column settles it", and both of those were written in this draft
earlier today.

---

## Corteen 2015 was read after all, and this draft's "every route closed" was wrong (29 December 2026)

**The table above, "every route this container has, tried and closed", is wrong, and so is the commit that landed
it.** A Fable pass of 29 December 2026 reached the full text. The route this session did not try: the authors'
accepted manuscript, served openly by the University of Portsmouth's PURE repository at
`pure.port.ac.uk/ws/files/1437025/Corteen_et_al_2014._Localisation_and_stress_induced_plasticity_of_GABAA_receptor_subunits_within_the_cellular_networks_of_the_mouse_dorsal_raphe_nucleus._Brain_Structure_Function.pdf`,
read with `experiments/read_public_page.py`, **robots file serving no rules, HTTP 200**, saved with SHA-256
`8feffdd1be64d163f7d03462c41fdd3df6fbb1af5cb7fd813d6453733bb6f2ae`.

**This is not a refusal routed around.** The 403 recorded above was `researchportal.port.ac.uk`, the portal's web
pages, which refused again today. `pure.port.ac.uk` is a different host, it is the repository's own file service,
and it served the file without a robots rule or a check for a human. The lesson for later sessions is narrow and
worth keeping: **a repository's portal pages and its file service can be different hosts, and a 403 from one says
nothing about the other.**

### What the full text settles

For the site question of rows 77 and 79, it is decisive where Bagdy was not:

- "Within the DRN, GAD67-GFP immunopositive neurons exhibited the highest levels of GABAAR gamma2 subunit
  immunoreactivity (Fig. 8a2) with the signal being localised to **somatic and dendritic compartments** on these
  putative GABAergic neurons (Fig. 8a1)."
- Figure 8's legend: "(a3) GABAAR alpha1 subunit immunoreactivity patterns closely followed that of the GABAAR
  gamma2 subunit being localised to the somatic and dendritic domains of these GAD67-GFP-immunopositive neurons."

So `site=somatodendritic` on rows 77 (GABRA1) and 79 (GABRG2) **has direct evidence**, on Corteen rather than on
Bagdy. Gao et al. 1993 (PMID 8393540, doi 10.1016/0306-4522(93)90582-z) is an independent second source for the cell
type in the rat, abstract only: "both the alpha 1- and alpha 3-subunit-immunoreactivities are present in glutamate
decarboxylase-positive neurons."

### And it settles row 78 against GABRB2

Corteen states plainly: "the expression of all other subunits (**beta**; gamma1, 3; epsilon; pi) was not
investigated." So the one cell-identified study of this population did not look for a beta at all, which leaves
GABRB2 on row 78 with no source naming it, as the three earlier passes also found.

### Two checks are owed before any of this is relied on, and both are this session's to make

1. **The licence of the repository copy is unverified.** Crossref holds exactly one licence entry for the version of
   record and its `content-version` is **`tdm`**, `http://www.springer.com/tdm`, start 29 June 2014. CLAUDE.md is
   explicit that "an entry for text and data mining does not verify it". The repository's own landing page for the
   item answered **403**. Routes tried: Crossref (tdm only), `researchportal.port.ac.uk` (403), the file service
   itself (serves the file, states no terms on it). **For the owner to open**, if they wish to settle it:
   `https://researchportal.port.ac.uk/en/publications/localisation-and-stress-induced-plasticity-of-gabaa-receptor-subu`.
2. **The quotations are from the authors' manuscript, not the version of record**, so they need a word-for-word
   check against the published text, which Springer's 503 still blocks.

### A new caution on the autoreceptor role, from the same pass

Bagdy's abstract reports **no tetrodotoxin control for muscimol**, so it does not show that the effect on
[3H]GABA release is direct rather than network-mediated. The `role=autoreceptor` on rows 77 to 79 therefore rests on
the natural reading of the experiment and not on a demonstrated one. Muscimol is also not subunit-selective, so that
study names none of the three genes. This is the pass's finding and is recorded, not applied.

---

## Note on every row number above (29 December 2026, after the GABRB2 removal)

**The row numbers throughout this draft are the numbering before decision 9.201 removed four rows, and most of them
now point somewhere else.** This draft is left as written, as a record of what each pass examined, and is read
against the mapping in `docs/records/2026-12/gabrb2_convention_2026-12-29.md`: in short, old 27 is now 26, 55 is 54,
57 is 55, 71 is 69, 73 is 70, 77 is 74 and 79 is 75; old 26, 56, 72 and 78 are gone; old 25 is unchanged.
