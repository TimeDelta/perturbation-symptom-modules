# MAR11311, the plasma-membrane calcium entry reaction of Human-GEM v2.1.1 (sheet question 12), with TRPV5 and TRPV6 against item 37a (question 27)

Fable research pass P1 of the queue of 8 December 2026 (model stated by the session: Fable 5.2). Written 8 December
2026 as the pass went; progress log beside the brief
(`fable_queue_1208/P1_mar11311_calcium_channels.progress.md` in the session's scratch). Saved pages:
`docs/records/2026-12/mar11311_calcium_channels_pages/`. Proposed rows:
`docs/records/2026-12/mar11311_calcium_channels_2026-12-08_proposed_rows.csv`. Bibliography drafts:
`docs/records/2026-12/mar11311_calcium_channels_2026-12-08_bib_drafts.bib`.

**This record proposes and does not rule.** Sheet question 12 (MAR11311's genes, direction and form) and question 27
(TRPV5 and TRPV6 under item 37a (v)) are the owner's. Nothing in `configs/`, code, `docs/open_decisions.md`,
`docs/preregistration.md` or the study sheet was changed. The record was checked independently on 8 December 2026
(`mar11311_calcium_channels_2026-12-08.check.md`) and corrected the same day, in place; section 12 lists every
correction. The corrected record was checked again the same day (`mar11311_calcium_channels_2026-12-08.recheck.md`:
one blocking finding, on question 27's tissue evidence, and minor ones) and corrected again in place; section 13
lists those corrections.

**The owner's words quoted here, and where each is recorded.** "c16 those are fine" (sections 5 and 7) and "D27 i
think i already answered this with 12" (section 7) are the owner's answers of 7 December 2026 to the question sheet;
the answer of 8 December on question 29 (section 9) is the owner's D3 answer. None of the three is on `origin/main`
yet (checked at `5a6cd996`, 8 December 2026, `git grep -F` of each: no file). They are quoted from the session's
scratch files, where they are recorded until the session files them: the Part C message in
`questions1207/draft_partC_answers_1207.md`, the D27 answer as the brief of this pass and
`questions1207/partD_drafts/pores_humangem.md` give it, and the 8 December answer in
`questions1207/owner_answers_1208.md` (D3). Item 37a (v) and step (2) of 9.151 are quoted from
`docs/preregistration.md` and `docs/open_decisions.md` on `origin/main`.

**Graph versions.** Nothing here was measured on a built graph. Statements about the model files are about
Human-GEM v2.0.1 (the pin, tag commit `93e8d292a0cb`) and v2.1.1 (the tag resolves to the merge commit
`6812be2a5c15` of 7 October 2026; `d7473020`, "chore: version 2.1.1", is its ancestor), read by git in
the read-only upstream clone `/home/user/sysbiochalmers/human-gem`. Statements about pores are from the 6 December
2026 list (`docs/records/2026-12/item37a_pore_reactions_2026-12-06.md`: a scratch build on Human-GEM v2.0.1 and
Reactome release 98), which is not a v2.1.1 list. Statements about code are about the worktree at `2961b5a5`.

## 0. Findings in brief

1. **Which merge added TRPV5 and TRPV6: pull request 1105, not 1106.** Pull request 1033 (`73e24a02`, 25 September
   2026) put 13 genes on MAR11311 and renamed it; pull request 1105 (`76e27b99`, 28 September 2026) added TRPV5 and
   TRPV6 and six of the seven references; pull request 1106 (`6ce747e6`) did not touch the reaction. Three routes
   agree (the diffs, 1105's own description, the 2.1.0 release notes). `E.md` U1 and `E.verify.md` C1 ("1106") are
   wrong on this point; the sweep's working list ("#1033;#1105") is right (section 2).
2. **None of the seven references is about a central cell.** One is the erythrocyte reconstruction the reaction was
   inherited with, whose text does not mention calcium; one is a review of the ten voltage-gated channels; two are
   ORAI papers in immune cells and HEK293 cells; three are TRPV5 or TRPV6 papers in oocytes, kidney, intestine or a
   solved structure. Each of the 15 genes is supported as a plasma-membrane calcium channel by at least one reference
   and by its UniProt entry; none of the references says anything about brain for TRPV5 or TRPV6 (section 3).
3. **All 13 non-TRPV genes already catalyse a calcium pore on the 6 December list**, in four populations that 37a
   keeps apart (CaV2, CaV1, CaV3, ORAI). MAR11311 puts those four populations, and TRPV5 and TRPV6, on one node, which
   is the opposite of 37a (i) and (ii). Kept with its genes it would be a fifth calcium-entry pore drawing on the
   same 13 genes (section 4).
4. **Direction: the sources show net inward movement at rest, in neurons and in astroglia.** Three sources measured
   or tabulate a cytosolic concentration near 10^-7 M against 1.5 to 2 mM outside in central cells; with the
   registered concentrations the calcium equilibrium potential is +137 mV, far above any potential a central cell
   reaches. So a one-way inward form is the physiological one for these channels and not a numerical convenience.
   The reversible bounds are a flux-balance convention inherited from Recon3D, and the undirected
   "Ca(2+)(in) = Ca(2+)(out)" of RHEA:29671 is how UniProt writes the reaction on all 15 entries, the three ORAI
   entries adding that its physiological direction is from outside to inside; it is not a statement of reversal
   (section 5).
5. **Question 27: new evidence since the 28 November check, none of it a recorded current.** One paper adds human
   tissue for TRPV5 (protein in activated microglia of sclerotic hippocampus, absent from resting microglia of
   non-sclerotic hippocampus; from the laboratory of the 2024 TRPV6 paper), and one adds a third laboratory for both
   proteins in rat brain regions. One mouse tissue survey reports very low message for both, and another detected 21 of the
   22 isoforms it measured in brain without naming the one it did not. One older paper, a hit of the search that
   the first screen missed (Müller et al. 2000), reports human TRPV5 message in brain tissue at low intensity; it is
   the paper behind UniProt's tissue sentence. **The older tissue-level reports of message in brain, all hits of the
   search, are split for each channel.** TRPV6: brain tested and negative in two (Hirnet et al. 2003, mouse;
   Hoenderop et al. 2001), message reported in three (Peng et al. 1999, rat, as a transcript larger than the
   intestinal one; Barley et al. 2001, human, "a different, faint transcript"; Nijenhuis et al. 2003, a quantitative
   survey with brain in the second rank of twelve tissues). Nijenhuis et al. 2003 is from the laboratory of Hoenderop
   et al. 2001, so that laboratory disagrees with itself. TRPV5: message reported in two papers of one laboratory
   (Müller et al. 2000; Hoenderop et al. 2001) and, with protein, in a mouse disease-model study (Wang et al. 2021);
   brain tested and negative by two methods in rat (Peng et al. 2000). The evidence remains
   mRNA or immunoreactivity, with one indirect pharmacological result (section 6).
6. **The questions for the owner** are in section 7, with options and the row each needs; proposed rows are drafted
   with the ruling cell "PROPOSED 8 December 2026, not ruled".

## 1. Sources, licences, and how each was read

| Source | What was read | How | Licence, quoted, and where read |
| --- | --- | --- | --- |
| Human-GEM (SysBioChalmers), v2.0.1, v2.1.1 and `develop` | `model/Human-GEM.yml`, `model/reactions.tsv`, `model/genes.tsv`, commit messages and diffs | git, in the read-only clone `/home/user/sysbiochalmers/human-gem` (no network) | **CC BY 4.0, verified.** `LICENSE.md` at the tag `v2.1.1` (git read, 8 December 2026) is headed "## creative commons" / "# Attribution 4.0 International" and its operative heading reads "Creative Commons Attribution 4.0 International Public License". `docs/data_sources.md` gives this row's licence as "open" with no sentence quoted; this is the sentence. |
| GitHub issues and pull requests of SysBioChalmers/Human-GEM | bodies of pull requests 1033, 1105, 1123 (the 2.1.0 release notes) and 1177 and of issues 1001 and 1173 | GitHub's search API through `experiments/read_public_page.py` (robots: "none served, which the protocol treats as no restriction"; three requests answered 200; one request without `is:pr`/`is:issue` answered 422, a malformed query and not a refusal). Saved: `pages/github/733be66fa5c4fd0f.txt`, `7beeecbb24324f0b.txt`, `1bf4b78eeaf0b6cd.txt` | Not peer-reviewed sources; leads to the papers they cite. The repository's content is under the licence above. **Comment threads were not read**: the search API returns bodies only. Pull request 1105 says its evidence is "documented ... [in] comments on ... #1001"; those comments (4 on issue 1001, 4 on pull request 1033, 5 on 1105) are unread. |
| PubMed records of the nine papers of sections 3 and 5 and of the 75 search hits of section 6 (72 through the connector; the three it holds no record for through Europe PMC) | abstracts and bibliographic fields | PubMed connector (`get_article_metadata`); saved `pages/pubmed/mar11311_references_pubmed_connector_2026-12-08.md` `pages/pubmed/trpv_search_batch1.json` to `batch3.json`, `pages/pubmed/kumar_abstracts_pubmed_connector_2026-12-08.md` and, from the correction of 8 December, `pages/pubmed/trpv_search_completion_pubmed_connector_2026-12-08.md` (the list of 75 and the fourteen hits the first screen had not saved) | PubMed abstracts; quoted in short extracts with attribution |
| Bordbar et al. 2011 (PMC3158119) | full text | PubMed connector full-text tool; saved `pages/pubmed/fulltext_five_2026-12-08.json` | **CC BY 2.0**, as PubMed Central records it: "Copyright ©2011 Bordbar et al; licensee BioMed Central Ltd.", licence URL `https://creativecommons.org/licenses/by/2.0/` (connector copyright tool, source "pmc", 8 December 2026). Second source, with the licence sentence: the article's own `permissions` element in Europe PMC's full-text XML (`pages/europepmc/3dfcd7c0784624b5.txt`, read 8 December 2026 through `experiments/read_public_page.py`): "This is an Open Access article distributed under the terms of the Creative Commons Attribution License (http://creativecommons.org/licenses/by/2.0), which permits unrestricted use, distribution, and reproduction in any medium, provided the original work is properly cited." **Verified.** |
| Kunert-Keil et al. 2006 (PMC1557673) | full text | as above; saved `pages/pubmed/fulltext_PMC12436994_PMC1557673.json` | **CC BY 2.0**, as PubMed Central records it: "Copyright © 2006 Kunert-Keil et al; licensee BioMed Central Ltd.", `https://creativecommons.org/licenses/by/2.0/` (same tool). Second source, with the licence sentence: the article's own `permissions` element in Europe PMC's full-text XML (`pages/europepmc/13b12f7a1ae95ecb.txt`, read 8 December 2026): "This is an Open Access article distributed under the terms of the Creative Commons Attribution License (http://creativecommons.org/licenses/by/2.0), which permits unrestricted use, distribution, and reproduction in any medium, provided the original work is properly cited." **Verified.** |
| Park et al. 2025, *Glia* (PMC12436994) | full text | as above, same file | **CC BY 4.0, verified** (corrected 8 December 2026 after the check; the first pass had left it unverified because the connector's copyright tool returns "© 2025 The Author(s). GLIA published by Wiley Periodicals LLC." and no licence type). The article's `permissions` element in Europe PMC's full-text XML (`pages/europepmc/ae6e76cec49abc65.txt`, read 8 December 2026, 200 after one repeat of a timeout): "This is an open access article under the terms of the http://creativecommons.org/licenses/by/4.0/ License, which permits use, distribution and reproduction in any medium, provided the original work is properly cited." One source for the sentence (the publisher's page was not opened); the copyright line agrees with the connector's. |
| Zheng et al. 2015, *Neuron* (PMC4622934) | full text | as above, `fulltext_five_2026-12-08.json` | **CC BY 4.0, verified** (corrected 8 December 2026 after the check; the first pass had left it unverified because the connector's copyright tool returns PubMed's "Copyright © 2015 The Authors. Published by Elsevier Inc. All rights reserved." and did not consult PubMed Central). The article's `permissions` element in Europe PMC's full-text XML (`pages/europepmc/1d6413a364a1e661.txt`, read 8 December 2026): "© 2015 The Authors" and "This is an open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/)." The two sources disagree on their face (PubMed's record says all rights reserved, the article's own licence paragraph says CC BY); the article's paragraph is the one relied on, and the disagreement is recorded here rather than settled silently. |
| McGoldrick et al. 2018 (PMC5854407) | full text (author manuscript) | as above | Licence not returned ("not_available"); an author manuscript in PubMed Central. **Unverified**; short quotations only. Second route tried: Europe PMC's `fullTextXML` for PMC5854407, which answered HTTP 500 or timed out at each of four requests on 8 December 2026 (section 8), transient answers and not refusals; to repeat. Address for the owner: `doi.org/10.1038/nature25182`. |
| Catterall 2011; Lis et al. 2007; Na et al. 2009 | **abstract only** | PubMed connector; for each the full-text tool answered "PMC sent no full text ... Some publishers do not let PMC give out their full text as XML". Second route tried: Europe PMC's REST `fullTextXML` through `experiments/read_public_page.py`, which timed out or answered HTTP 500 for all five identifiers requested (transient answers, not refusals; section 8) | Catterall 2011: "Copyright © 2011 Cold Spring Harbor Laboratory Press; all rights reserved". Na 2009: "Copyright © 2009, American Physiological Society". Lis 2007: not available. |
| Prakriya et al. 2006; Peng et al. 2000; Hallam et al. 1984; Park et al. 2020; Jang et al. 2012 | **abstract only** (no PubMed Central full text was requested for Hallam 1984, PMC1144121; the others have no PubMed Central id) | PubMed connector | Park 2020: "Copyright © 2020 Elsevier B.V. All rights reserved." Others: not available from the tool. |
| UniProt reviewed human entries of the 15 genes | flat files | `experiments/read_public_page.py` on `rest.uniprot.org/uniprotkb/<accession>.txt` (all 200); saved `pages/uniprot/` | **CC BY 4.0, verified**, from the footer of each file: "Copyrighted by the UniProt Consortium, see https://www.uniprot.org/terms" / "Distributed under the Creative Commons Attribution (CC BY 4.0) License". |
| Raimondo et al. 2015; Silver and Erecinska 1990 | not re-read; the quotations are those already held in the notes of `raimondo2015ion` and `silver1990intracellular` in `docs/references.bib`, each read on Fable (5 and 6 November 2026) | repository | as those notes record: CC BY; and CC BY-NC-SA 4.0 by the publisher's retrospective licence |

No page read carried text addressed to an AI assistant. Nothing of the owner's went into any request.

## 2. Upstream's record of MAR11311: which merge did what

Read by git in the upstream clone on 8 December 2026; every line below is the state of `model/Human-GEM.yml` at the
commit named.

| Commit | Pull request | Date | Name | Bounds | Gene rule | References |
| --- | --- | --- | --- | --- | --- | --- |
| tag `v2.0.1` | (pin) | 7 September 2026 | "Calcium (Ca+2) Transport via Diffusion (Extracellular to Cytosol)" | -1000 to 1000 | empty | PMID:21749716 |
| `4dde3be2` (parent of 1033) | | | as v2.0.1 | -1000 to 1000 | empty | PMID:21749716 |
| `73e24a02` | **1033** | 25 September 2026 | "Calcium (Ca+2) Transport via Ion Channels (Extracellular to Cytosol)" | -1000 to 1000 | **13 genes**: CACNA1A, CACNA1B, CACNA1C, CACNA1D, CACNA1E, CACNA1F, CACNA1G, CACNA1H, CACNA1I, CACNA1S, ORAI1, ORAI2, ORAI3 | PMID:21749716 (unchanged) |
| `ca86002b` (parent of 1105) | | | as 1033 left it | -1000 to 1000 | 13 genes | PMID:21749716 |
| `76e27b99` | **1105** | 28 September 2026, 17:33 | unchanged | -1000 to 1000 | **15 genes**: the 13 and ENSG00000127412 (TRPV5), ENSG00000165125 (TRPV6) | **seven**: PMID 21749716, 21746798, 16921383, 17442569, 11097838, 19261737, 29258289 |
| `6ce747e6` | 1106 | 28 September 2026, 21:34 | unchanged | unchanged | **unchanged** (parent is `76e27b99`; the reaction's block is identical) | unchanged |
| tag `v2.1.1` | | 7 October 2026 | "... via Ion Channels ..." | -1000 to 1000 | 15 genes | seven |
| `origin/develop` (`3c5fe86d`; commit `92bb191e`, 19 October 2026) | 1177 | in no release | unchanged | **0 to 1000** | 15 genes | seven |

The 15 Ensembl ids were matched to symbols in `model/genes.tsv` at the tag `v2.1.1`.

**The disagreement among the project's records, settled.** TRPV5 and TRPV6 came in with pull request 1105. Three
routes agree, and they are not three renderings of one text: (1) the diffs above; (2) pull request 1105's own
description (search API): "Ca2+ entry also by TRPV5/TRPV6" and "Two new genes each for H2O2/histone (AQP11, IPO4) and
Ca2+ (TRPV5, TRPV6) transport"; (3) the 2.1.0 release notes (pull request 1123), which list "Add GPRs where the gene
is known (MAR03946, MAR04049, MAR04873, MAR06346, MAR08024, MAR08034, MAR08408, MAR11311, MAR13002); add genes AQP11,
CYP26C1, IPO4, TRPV5, TRPV6" under "Fix (PR #1105)". The likely origin of "1106" in `E.md` U1 and `E.verify.md` C1:
the squash message of `6ce747e6` (1106) repeats the whole of 1105's message, including its line "TRPV5 and TRPV6
added to MAR11311 (UniProt RHEA:29671, PMIDs 11097838, 19261737)", because 1106's branch was stacked on 1105's. The
sweep record's sentence "#1033 put 15 voltage-gated and store-operated channel genes on MAR11311"
(`docs/records/2026-11/item21_human_gem_sweep_2026-11-24.md`, lines 166-167) is also imprecise: 1033 put 13, and TRPV5
and TRPV6 are neither voltage-gated nor store-operated. These are corrections for the session to make where those
records live; this pass edited none of them.

**What upstream said about scope, in its own words.**

- Issue 1001 (30 June 2025, "L-type Ca channels") asked for the four L-type genes only (CACNA1S, CACNA1C, CACNA1D,
  CACNA1F): "This diffusion is not passive and needs to be facilitated by L-type Ca channels", citing Catterall 2000
  (doi 10.1146/annurev.cellbio.16.1.521).
- Pull request 1033 widened it to 13 and gave its reason: "It is the only uncoupled Ca2+ influx reaction in the
  model, and every plasma-membrane Ca2+ influx channel catalyses this identical reaction, so separate per-channel
  reactions would be duplicates and they share this GPR." It also states: "Scope was discussed in the issue: STIM1/2,
  TRP, and ligand-gated channels are intentionally excluded."
- Pull request 1105, three days after 1033 was merged, added two TRP channels all the same ("Ca2+ entry also by
  TRPV5/TRPV6"), citing "UniProt RHEA:29671, PMIDs 11097838, 19261737" (these words are
  line 111 of the merge commit messages of `76e27b99` and `6ce747e6`, not the pull request's description). Its
  stated reasoning is in the unread comments
  on issue 1001. So upstream's own two pull requests disagree on whether TRP channels belong on this reaction.
- Issue 1173 (open, labelled "fixed in develop") and pull request 1177 make the reaction one-way on `develop`. The
  issue's row: "`MAR11311` (plasma-membrane Ca2+ channels) | one-way | The free cytosolic Ca2+ concentration is about
  100 nM against about 1 mM outside (Hallam 1984); the direction follows from this gradient | older | moderate: human
  platelets, abstract only; direction inferred from the gradient". This is upstream's reading and a lead only.

Upstream's design reason is a flux-balance one: in a stoichiometric model two reactions with the same equation are
duplicates whatever catalyses them, so all channels share one gene rule joined by "or". That is correct for flux
balance and says nothing about whether the channels are one physiological population.

## 3. The seven references: what each supports

Read 8 December 2026 through the PubMed connector; "full text" or "abstract" says which was read (section 1).

| PMID | Paper | Read as | Channel | Cell or preparation | Direction it states | Genes it stands behind |
| --- | --- | --- | --- | --- | --- | --- |
| 21749716 | Bordbar, Jamshidi and Palsson 2011, *BMC Syst Biol* 5:110 (iAB-RBC-283) | **full text** (39,117 characters) | none | the mature human erythrocyte | none: the body text does not contain "calcium", "Ca2" or "Ca^" at all (searched). The reaction came with Recon3D's import of this erythrocyte reconstruction; its supplementary reaction tables were not read | **none** |
| 21746798 | Catterall 2011, *Cold Spring Harb Perspect Biol* 3:a003947 (review) | abstract | the ten voltage-gated calcium channels | mammals in general; neurons, muscle, sensory cells | into the cell: "key transducers of membrane potential changes into intracellular Ca(2+) transients" | the ten CACNA1 genes as a family: "There are ten members of the voltage-gated Ca(2+) channel family in mammals", grouped as "The Ca(V)1 subfamily ...", "The Ca(V)2 subfamily ...", "The Ca(V)3 subfamily ..."; the abstract names no gene symbol |
| 16921383 | Prakriya et al. 2006, *Nature* 443:230-233 | abstract | ORAI1 (CRAC) | immune cells; human cell line (MeSH) | into the cell: "sustained Ca2+ entry through store-operated Ca2+ release-activated Ca2+ (CRAC) channels"; mutations "diminish Ca2+ influx" | **ORAI1**: "strong evidence that Orai1 is a pore subunit of the CRAC channel" |
| 17442569 | Lis et al. 2007, *Curr Biol* 17:794-800 | abstract | ORAI1, ORAI2, ORAI3 (CRACM1 to CRACM3) | HEK293 cells overexpressing STIM1 | store-operated entry (I_CRAC) | **ORAI1, ORAI2, ORAI3**, and their co-assembly: "A nonconducting mutation of CRACM1 (E106Q) acts as a dominant negative for all three CRACM homologs, suggesting that they can form heteromultimeric channel complexes" |
| 11097838 | Peng et al. 2000, *Biochem Biophys Res Commun* 278:326-332 | abstract | TRPV6 (hCaT1) | *Xenopus* oocytes; human tissue mRNA | into the cell: "hCaT1 promotes saturable Ca(2+) uptake with a Michaelis constant of 0.25 mM" | **TRPV6**. Its tissue list (gastrointestinal tract, pancreas, placenta, prostate, salivary gland, liver, kidney, testis) does not include brain |
| 19261737 | Na et al. 2009, *Am J Physiol Renal Physiol* 296:F1042-F1051 | abstract | TRPV5 | *Xenopus* oocytes; kidney | into the cell: "(45)Ca(2+) influx assay" | **TRPV5**: "the Ca(2+) channel in the apical membrane of distal convoluted tubule and connecting tubule of the kidney" |
| 29258289 | McGoldrick et al. 2018, *Nature* 553:233-237 | **full text** (author manuscript) | TRPV6 | purified human TRPV6, cryo-electron microscopy; HEK cells | uptake: "Calcium-selective ... TRPV6 channels play a critical role in calcium uptake in epithelial tissues" | **TRPV6**. No mention of brain or neurons in the text |

**Gene by gene, which reference stands behind it, and the second source.** A reaction-level reference supports a
gene only where it names it. The second source for each gene is its reviewed human UniProt entry (flat files read
8 December 2026, `pages/uniprot/`), which is a curated reading and independent of upstream's choice of references,
though for some genes UniProt cites the same papers.

| Gene | Named by a MAR11311 reference? | UniProt (accession, entry version): function and tissue, quoted | Catalytic activity in UniProt |
| --- | --- | --- | --- |
| CACNA1A | as one of "ten members" (Catterall 2011), not by symbol | O00555 v235: "Voltage-sensitive calcium channels (VSCC) mediate the entry of calcium ions into excitable cells"; "Brain specific; mainly found in cerebellum, cerebral cortex, thalamus and hypothalamus" | RHEA:29671 |
| CACNA1B | as above | Q00975 v220: same function sentence; "expressed in the central nervous system, but not in skeletal muscle or aorta" | RHEA:29671 |
| CACNA1E | as above | Q15878 v220: same; "Expressed in neuronal tissues and in kidney" | RHEA:29671 |
| CACNA1C | as above | Q13936 v256: "Pore-forming, alpha-1C subunit of the voltage-gated calcium channel that gives rise to L-type calcium currents"; "Detected throughout the brain, including hippocampus, cerebellum and amygdala" | RHEA:29671 |
| CACNA1D | as above | Q01668 v233: "Expressed in pancreatic islets and in brain, where it has been seen in cerebral cortex, hippocampus, basal ganglia, habenula and thalamus" | RHEA:29671 |
| CACNA1F | as above | O60840 v231: "Expression in skeletal muscle and retina" | RHEA:29671 |
| CACNA1S | as above | Q13698 v238: "gives rise to L-type calcium currents in skeletal muscle"; "Skeletal muscle specific" | RHEA:29671 |
| CACNA1G | as above | O43497 v206: "Highly expressed in brain, in particular in the amygdala, subthalamic nuclei, cerebellum and thalamus" | RHEA:29671 |
| CACNA1H | as above | O95180 v219: "gives rise to T-type calcium currents"; "In the brain, most abundant in the amygdala, caudate nucleus, and putamen" | RHEA:29671 |
| CACNA1I | as above | Q9P0X4 v195: "Brain specific" | RHEA:29671 |
| ORAI1 | yes (Prakriya 2006; Lis 2007) | Q96D31 v185: "Pore-forming subunit of two major inward rectifying Ca(2+) channels at the plasma membrane" | RHEA:29671 |
| ORAI2 | yes (Lis 2007) | Q96SN7 v158: "Pore-forming subunit of inward rectifying Ca(2+) release-activated Ca(2+) (CRAC) channels. Assembles with ORAI1 and ORAI3 to form hexameric CRAC channels" | RHEA:29671 |
| ORAI3 | yes (Lis 2007) | Q9BRQ5 v155: as ORAI1; "Native CRAC channels most likely consist of hexameric ORAI heteromers" | RHEA:29671 |
| TRPV5 | yes (Na 2009) | Q9NQA5 v199: "Constitutively active calcium selective cation channel thought to be involved in Ca(2+) reabsorption in kidney and intestine"; "Expressed at high levels in kidney, small intestine and pancreas, and at lower levels in testis, prostate, placenta, brain, colon and rectum"; "Homotetramer and probably heterotetramer with TRPV6" | RHEA:29671 |
| TRPV6 | yes (Peng 2000; McGoldrick 2018) | Q9H1D0 v206: "Calcium selective cation channel that mediates Ca(2+) uptake in various tissues, including the intestine"; tissue list without brain; "Probably also forms heterotetramers with TRPV5" | RHEA:29671 |

Reading: that each of the 15 is a plasma-membrane calcium channel is supported for every gene by two sources (a
reference or the review, and UniProt). That is not the question for this graph. No reference of the seven places any
of the channels in a central cell except the review's general statement about neurons, and for TRPV5 and TRPV6 the
references are epithelial. Upstream cites "UniProt RHEA:29671" for the TRPV genes (in the merge commit message of
`76e27b99`); every one of the 15 UniProt
entries carries that same Rhea reaction, so the citation does not distinguish TRPV5 and TRPV6 from any other calcium
channel.

## 4. Each gene against item 37a and the 6 December pores

Item 37a, as registered (`docs/preregistration.md`, lines 2835-2838): "(i) The classes a reaction can contain are
those whose defining subunits can assemble from its catalysts ... (ii) Where two classes can both assemble, the
reaction is split into one node per class, each taking the catalysts that assemble it"; and (iv): "One weight per
pore population, with a curated, sourced table of which reactions are the same pore, reaching the single-ion pores
too, since overlapping catalysts are not proof of one pore".

| MAR11311 gene | Pore that already carries it (6 December list, v2.0.1 and Reactome 98) | That pore's catalysts there | Co-assembly population |
| --- | --- | --- | --- |
| CACNA1A, CACNA1B, CACNA1E | `RCT_210420`, Reactome, "Ca2+ influx through voltage gated Ca2+ channels" | those three with CACNA2D2, CACNA2D3, CACNB1 to CACNB4, CACNG2, CACNG4 | CaV2 (one alpha-1 per channel, with auxiliary subunits) |
| CACNA1C, CACNA1D, CACNA1F, CACNA1S | `MAR_CAV1_CALCIUM`, curated (decision 9.69) | those four; alpha2delta and beta subunits as activators | CaV1 |
| CACNA1G, CACNA1H, CACNA1I | `MAR_CAV3_CALCIUM`, curated (decision 9.69) | those three | CaV3 |
| ORAI1, ORAI2, ORAI3 | `MAR_ORAI_CALCIUM`, curated (decision 9.71) | those three; STIM1 and STIM2 as activators | ORAI (heteromeric hexamers) |
| TRPV5, TRPV6 | none: removed from Reactome's TRP entity `RCTE_3295582` (the DefinedSet "TRPs", which catalyses the reaction `RCT_3295579`) under 37a (v) (`experiments/build_neuronal_graph_variant.py`, lines 102, 157 and 163) | | TRPV5/TRPV6 (probable heterotetramers), out pending question 27 |

All four existing pores are written "in Ca2+[e] x1; out Ca2+[c] x1", single ion, inward (list columns
`ion_participants_as_written`, `conductance_sign`), which is MAR11311's own equation.

**How MAR11311 sits beside 37a.**

- *It merges what 37a splits.* A CaV1, a CaV2 and a CaV3 alpha-1 subunit do not assemble into one channel (each
  channel has one pore-forming alpha-1: UniProt, "The channel activity is directed by the pore-forming and
  voltage-sensitive alpha-1 subunit"), ORAI subunits assemble with each other (UniProt, ORAI1 to ORAI3: "Oligomerizes in
  homomeric and heteromeric ORAI complexes"; Lis et al. 2007), and TRPV5 probably with TRPV6. Nothing read shows a
  subunit of one of these groups assembling with a subunit of another; nothing read tests it either, so the
  separation of the groups is what the sources describe and not a demonstrated exclusion. So
  MAR11311's 15 genes are five co-assembly groups (or more, were each alpha-1 gene counted as its own population),
  and under 37a (ii) a pore holding them would be split into one node per group. Four of those five nodes would
  repeat, gene for gene, the pore-forming catalysts of the four pores above.
- *Does keeping its genes duplicate pores the graph holds?* On the evidence above, yes, by construction: every one of
  the 13 genes would catalyse two calcium-entry reaction nodes with the same equation. Under 37a (iv)'s "one weight
  per pore population" the two nodes of one population could share a weight if the curated same-pore table listed
  them together; left unlisted, MAR11311 would count as a further pore. **Not measured**: no v2.1.1 graph was built,
  so the size of any double-counted current is not known (`E.md` U1 raises it as a possibility; this pass confirms
  the overlap of genes and equations, not a number).
- *One difference read in the code and not built.* The three curated pores write calcium into the neuronal pool
  `NEURON_MAM01413c`, while MAR11311 writes into Human-GEM's cytosolic `MAM01413c`. So MAR11311 with genes would be
  a parallel calcium entry into a different node, not a second edge onto the same node. Which pool `RCT_210420`
  writes into, and how the two pools are joined in the build, was not checked; it is an engineering reading for the
  session.
- *Which representation is closer to physiology.* For this graph, 37a's: the populations differ in voltage
  dependence, gating (ORAI is store-operated and not voltage-gated), cell distribution (CACNA1S "Skeletal muscle
  specific", CACNA1F retina and muscle, CACNA1I "Brain specific") and auxiliary subunits, and a perturbation of one
  gene should reach its own population's current. Upstream's single reaction is the right form for flux balance, by
  its own stated reason, and loses exactly those distinctions. This is a physiological reading, not a numerical one;
  the owner rules it.
- *What MAR11311 adds that the four pores lack.* Nothing among the 13 genes. Only TRPV5 and TRPV6, which is question
  27. The auxiliary subunits and STIM1/STIM2 are on the existing pores and not on MAR11311.
- *Gene-less MAR11311, as in v2.0.1.* On the pinned release the reaction has no gene and, as the 6 December build log
  puts it, such reactions "are reversible and have no gene, so they never enter the electrical pass". Upstream's own
  reason for adding genes ("uncoupled Ca2+ entry is channel-mediated", in the merge commit message of `73e24a02`; the
  description of pull request 1033 has "uncoupled Ca2+ influx is channel-mediated") is also a reason to doubt a gene-less calcium
  route across the plasma membrane: there is no channel-free diffusion of calcium through a bilayer. Whether a
  gene-less MAR11311 is in the built graph at all, and what it does there, was not checked on a graph.

## 5. Direction at rest

**The gradient in central cells, three sources.**

- Silver and Erecinska 1990 (rat, in vivo, ion-selective microelectrodes; `silver1990intracellular`): "Under normoxic
  conditions neuronal [Ca2+]i varied between <10^-8 and 10^-7 M from cell to cell"; Table II gives [Ca2+]i 6.89 to
  7.44 x 10^-8 M, [Ca2+]e 1.49 to 1.56 mM and membrane potentials of -58 to -68 mV in cortex, hippocampus and
  thalamus. Measured, in neurons, in vivo.
- Raimondo et al. 2015 (review; `raimondo2015ion`, the registered source, decision 9.113): Table 1, typical rest,
  "Ca2+ | 70 nM | 2 mM | +137 mV"; "Under typical baseline conditions the free Ca2+ concentration within neurons is
  below 100 nM".
- Zheng et al. 2015, *Neuron* 88:277-288 (rat, acute slices and in vivo, fluorescence-lifetime imaging; full text
  read 8 December 2026; new to the bibliography): "in CA1 pyramidal neurons [Ca2+] dropped to 57 ± 8 nM almost
  immediately outside the pipette tip"; "resting [Ca2+] in principal neurons was substantially lower than in
  neighboring astroglia"; astroglial basal concentrations fell in two groups, "one centered around 70–75 nM [Ca2+]
  and the other, broader group centered at 120–130 [Ca2+] nM", with "a similar dichotomy in vivo". **This is the glial
  source**: astroglial cytosolic calcium is also near 10^-7 M.

The three agree (two laboratories measuring, one review). Silver and Erecinska measure 1.5 mM outside where the
registered table has 2.0 mM; the difference moves the equilibrium potential by about 4 mV and does not bear on the
sign.

**What follows.** A channel is a passive pore: net calcium movement through it has the sign of the driving force
V - E_Ca. With the registered concentrations (`RESTING_CONCENTRATION_MILLIMOLAR`: 2.0 mM outside, 7.0e-5 mM inside)
E_Ca is +137.1 mV at 310.15 K; with Zheng's astroglial 130 nM it is about +129 mV (26.73/2 x ln(2.0/1.3e-4)). No
central cell's membrane reaches such a potential at rest or during an action potential, so net calcium movement
through any open calcium-selective channel of these cells is inward, at rest and in activity. The channel sources say
the same in their own terms: UniProt, "Voltage-sensitive calcium channels (VSCC) mediate the entry of calcium ions
into excitable cells"; for the three ORAI channels, the reaction's physiological direction given as from outside to inside
(below); Catterall 2000, "Voltage-gated Ca(2+)
channels mediate Ca(2+) entry into cells in response to membrane depolarization". The derivation (sign of V - E_Ca)
is written out here and rests on two sources of known peer review for the concentrations, so no claim in this section
rests on upstream's issue or on Hallam 1984. UniProt also calls the ORAI channels "inward rectifying" and says of
TRPV5 and TRPV6 that "the current exhibits an inward rectification"; rectification describes the current-voltage
relation (the channel passes inward current more readily than outward), which fits inward entry but is not a
statement of net direction, and the derivation does not use it.

**Hallam et al. 1984** (PMID 6433890, *Biochem J* 221:897-901; abstract), upstream's source for the one-way form:
human platelets loaded with quin2, "the basal level near 100nM" with "1 mM external Ca2+". It gives the same order of
gradient in a blood cell. It is not a central cell and is not needed: the sources above are neuronal and astroglial.

**Reversible or one-way: which form is closer to physiology.** One-way inward. The reversible bounds (-1000 to 1000)
are what Recon3D's erythrocyte-derived reaction carried, and a flux-balance model leaves a transport reversible
unless curated otherwise; the 15 UniProt entries write the reaction without a direction,
"Reaction=Ca(2+)(in) = Ca(2+)(out); Xref=Rhea:RHEA:29671" (44 annotations in the saved flat files), and where UniProt
adds a direction it is inward: the three ORAI entries (four annotations: Q96D31 twice, Q96SN7, Q9BRQ5) carry
"PhysiologicalDirection=right-to-left; Xref=Rhea:RHEA:29673", which for this equation is Ca(2+)(out) to Ca(2+)(in).
The ten CaV and the two TRPV entries carry no direction line. So RHEA:29671 is not evidence of reversal. (No Rhea
page was read; the first version of this record said "by Rhea's convention", which was not sourced and is
withdrawn.) Net efflux of calcium through these channels would need the membrane above
about +130 mV. So making MAR11311 one-way is supported by the physiology and is not only a way to satisfy the
importer; the justification CLAUDE.md asks for a numerical choice is not needed for it, and the sources are those
above. The project's own ruled orientation rule (decisions 9.112 (c) and 9.129 (iii), sign of z (V_rest - E)) gives
the same answer for calcium; the importer refuses MAR11311 only because no ruling says how to orient a pore that is
*declared* reversible (`pore_flux_inward_signs`: "Neither decision 9.112 (c) nor 9.129 (iii) says how to orient a
reversible pore"), and the owner confirmed that refusal ("c16 those are fine").

Calcium does leave the cytosol across the plasma membrane, but through the pumps and exchangers (PMCA, NCX), which
are other reactions; the merge commit message of upstream's 1033 (`73e24a02`) says the same of the model ("the
other extracellular/cytosol Ca2+ reactions are antiporters and ATPases").

## 6. Question 27: TRPV5 and TRPV6 on a central cell class

The registered test (item 37a (v)): "TRPV5 and TRPV6 stay out until a pass shows one of them on a central cell class,
a pore with no such evidence not being added". Central cell classes are neurons, glia, ependyma and choroid plexus,
and central vasculature. **This table records what each source reports; whether any of it "shows" the channel on a
class is the owner's call and is not decided here.**

**The search** (corrected 8 December 2026 after the independent check, which found the counts of the first version
wrong and the screen incomplete; what the first version said is in section 12). PubMed connector, `(TRPV5 OR TRPV6)
AND (brain OR neuron OR astrocyte OR oligodendrocyte OR "choroid plexus" OR hippocampus)`: **75 hits, 75 distinct
records, all 75 now screened by title and abstract.** One of the 75 is a preprint and not a paper: PMID 41509450 is
a bioRxiv record (posted 30 December 2025, not peer reviewed; on *C. elegans* osm-9), from which nothing is asserted.
The list of 75 and where each screen is saved are in
`pages/pubmed/trpv_search_completion_pubmed_connector_2026-12-08.md`:

- 53 were screened by the first pass (`pages/pubmed/trpv_search_batch1.json` to `batch3.json`, which also hold three
  records that are not hits of this query: PMIDs 4091795, 6426464, 6433890). **Seven of the 53 state a result about
  brain tissue for one of the two channels and were in neither table of the first version.** The first correction
  carried two (Hirnet et al. 2003; Hoenderop et al. 2001) after re-reading titles and matching sentences only. The
  second check found four more, and the second correction, which read every sentence of all 53 abstracts that names
  a central or neural tissue, found a fifth: Peng et al. 1999, Peng et al. 2000, Barley et al. 2001, Nijenhuis et al.
  2003 and Wang et al. 2021, now rows below (section 13).
- 5 are papers already held: Kumar et al. 2017 (two) and 2018, Jeong et al. 2024, Dong et al. 2012.
- **14 had no saved screen** and were screened in the correction pass (PMIDs 43125269, 24878626, 22179751, 22627147,
  23284718, 20951692, 20008516, 19349416, 17299139, 17234578, 17035534, 16998181, 10945469, 9681446). Thirteen are
  peripheral, about other channels, or indexed under the TRPV heading through an unrelated "CAT1" (the retroviral
  receptor or the amino acid transporter); the table in the saved file gives the deciding sentence of each. **One is
  relevant: PMID 10945469, Müller et al. 2000, human TRPV5 message in brain tissue**, now a row of the TRPV5 table.
- 3 have no record in the connector (PMIDs 30299658, 21204492, 21204506). Second source, Europe PMC's REST search by
  identifier (`pages/europepmc/a23589ccdd202a15.txt`, 200): all three are book chapters and none is a primary report
  of either channel in a central cell (Kozak and Rychkov 2018, "Electrophysiological Methods for Recording CRAC and
  TRPV5/6 Channels", in *Calcium Entry Channels in Non-Excitable Cells*; Plant and Strotmann 2007 on TRPV4, and
  Earley, Reading and Brayden 2007 on TRP channels in vascular function, both in *TRP Ion Channel Function in
  Sensory Transduction and Cellular Signaling Cascades*).

**A second engine, Europe PMC** (run in the correction pass; the first pass had not run it because the service was
timing out). Title-and-abstract search for (TRPV5 or TRPV6) with brain, neuron(s), astrocyte(s), microglia,
oligodendrocyte, "choroid plexus", hippocampus, hippocampal, cerebral or ependymal
(`pages/europepmc/ce562254eb496135.txt`, 200): 42 hits, 38 of them among PubMed's 75. The other four are preprint
records (not peer reviewed), none cited here and none a new primary source: PPR1137532 (posted 24 December 2025; a
review of ion channels as vitamin D receptor targets), PPR1229533 (posted 30 December 2025) and PPR246111 (2020),
both on *C. elegans* osm-9, and PPR133047 (2019), the preprint of Park SY et al. 2020, cited below in its published
form. PPR1229533 is the same work as PMID 41509450 among PubMed's 75 (same title, same posting date), so the four
records add three works to PubMed's, not four.
The 28 November check had also searched Europe PMC.

**On the completed screen:** no hit reports a recorded TRPV5 or TRPV6 current, or calcium imaging attributed to
either, in a central cell. No hit reports either channel in choroid plexus, ependyma or central vessels (PMID
19349416 names the choroid plexus as a site of Klotho, with TRPV5 in kidney).

**Read and not weighed** (hits whose abstracts name one of the channels beside a central tissue without stating a
result for that tissue; abstracts only, both full texts are open in PubMed Central and were not read, so each is a
lead): Ahlström et al. 2021, *Mol Neurobiol* 58:5396-5419, PMID 34331199 (rat, RNA-seq of dorsal root ganglia and
spinal cord after nerve injury; "Sexually dimorphic responses were found in genes related to ... others (bhlhe22,
mcpt1l, trpv6)", without saying in which of the two tissues, and a dorsal root ganglion is not central); Kent-Dennis
and Klotz 2024, *BMC Vet Res* 20:481, PMID 39438841 (cattle, quantitative PCR of TRPV6 in fifteen tissues, brain
among them; the abstract gives no brain value: "thyroid and duodenum had the greatest expression of TRPV6 ...
compared to all other tissues").

### TRPV5

| Source | Evidence kind | Species | Cell class | Method | Read as | Against the others |
| --- | --- | --- | --- | --- | --- | --- |
| Kumar et al. 2017, *J Neuroendocrinol* 29(4), PMID 28235149 (NISER, Bhubaneswar) | mRNA; protein (immunoreactivity) | rat | neurons of hypothalamic nuclei, hippocampus, midbrain, brainstem, cerebellum; astrocytes | mRNA: method not named in the abstract ("We detected TRPV5 mRNA expression in the olfactory bulb, cortex, hypothalamus, hippocampus, midbrain, brainstem and cerebellum of the rat"); protein: immunoreactivity, double immunofluorescence with GFAP and CART | abstract (as on 28 November) | "TRPV5-immunoreactive neurones were conspicuously seen in the hypothalamic paraventricular ... Glial cells also showed TRPV5-immunoreactivity"; "glial fibrillary acidic protein-labelled astrocytes and the majority of CART neurones in the ARC showed TRPV5-immunoreactivity". For: neurons and astrocytes |
| Kumar et al. 2018, *Brain Res* 1701:161-170, PMID 30194920 (same laboratory) | mRNA | mouse | tissue of six regions (no cell class) | qRT-PCR | abstract | "Trpv1-6 mRNA expression was observed in the olfactory bulb, cortex, hypothalamus, hippocampus, brainstem, and cerebellum". For, tissue level; same laboratory as the row above |
| Dong et al. 2012, *Neurosci Lett* 524:49-54, PMID 22820212 (Ennis laboratory) | mRNA, absent | mouse | olfactory bulb tissue and three identified neuron types | RT-PCR; single-cell RT-PCR | full text (28 November) | "TRPV5 was the only TRP channel mRNA not detected". **Disagrees** with Kumar 2018 for mouse olfactory bulb. A finding about the olfactory bulb, not about brain: the methods say "Primer pairs were previously found to positively detect the 28 TRP mRNAs in mouse brain tissue [37]", which includes TRPV5, in the same laboratory's earlier work (full text read again 8 December 2026; reference 37 was not identified in the text returned and is unread, a lead) |
| **new** Park S et al. 2025, *Glia* 73:2289-2304, PMID 40708193 (Yonsei; laboratory of Jeong et al. 2024 below) | protein (immunoreactivity, Western blot); indirect pharmacology | mouse; **human** (hippocampus resected at epilepsy surgery from nine patients: five with temporal lobe epilepsy and hippocampal sclerosis, and four without sclerosis who had other syndromes, one Lennox-Gastaut, one West, two lateral temporal lobe epilepsy) | mouse: pyramidal and dentate granule neurons faintly in controls, activated microglia after status epilepticus, not astrocytes; human: activated microglia in sclerotic hippocampus, **not** resting microglia of non-sclerotic hippocampus | immunofluorescence with Iba1 and GFAP (antibody Abcam ab137028), Western blot, primary microglia with lipopolysaccharide, the inhibitor econazole | **full text** | "In the hippocampus of sham-manipulated mice, TRPV5 was slightly expressed in the pyramidal neurons of the CA1 and CA3 areas, as well as in dentate granule neurons"; "a strong colocalization between TRPV5 expression and Iba1-labeled microglia (r = 0.77287 ± 0.022141; Figure 2b)"; with GFAP "r = −0.01822"; human: "In histologically normal hippocampi (no HS), Iba1-positive microglia appeared to be in a resting state and did not co-localize with TRPV5 expression ... TRPV5 expression was increased in activated microglia in the hippocampal tissues from TLE patients with HS". **Agrees** with Kumar 2017 on neurons (faintly); **disagrees** on astrocytes (none here). First human tissue. No current and no calcium measurement (the full text has no patch-clamp or calcium-imaging experiment); econazole is an imidazole antifungal and not selective for TRPV5, and the paper reports it lowered TRPV5 protein, so its effects do not show a TRPV5 current. The state is disease or stimulation, not rest |
| **new** Park SY et al. 2020, *J Chem Neuroanat* 105:101767, PMID 32061997 (Jeung laboratory, Chungbuk) | protein | rat (immature female) | tissue of five regions; cell class not stated in the abstract | "distribution, localization, and expressions" of protein (methods not named in the abstract) | abstract | "TRPV5 and TRPV6 proteins were highly expressed in the cerebral cortex (CT), hypothalamus (HY), and brain stem (BS) compared to that in the olfactory bulb (OB) and cerebellum (CB)". For, a third laboratory; tissue level |
| **new** Jang et al. 2012, *Arch Pharm Res* 35:1823-1830, PMID 23139135 | mRNA, very low | mouse | organs, brain among them (tissue) | quantitative PCR of 22 TRP genes | abstract | "TRPV3, TRPV5, TRPV6, TRPC7, TRPM1, and TRPM5 elicited very low message profiles throughout the major organs". Partly against (low, not absent) |
| **new** Kunert-Keil et al. 2006, *BMC Genomics* 7:159, PMID 16787531 | mRNA | mouse | brain areas (tissue) | TaqMan RT-PCR; in situ hybridisation for some transcripts | **full text** | "In brain TRPM3 and TRPM7 dominated and 19 other isoforms were detected"; "TRPV2 was the dominating isoform in all tested brain areas. Among the TRPVs only TRPV4 reached similar levels"; "strong signals were found for TRPV5 in kidney and TRPV6 in lung". The brain values for TRPV5 and TRPV6 are in a figure and not in the text. The survey measured 22 isoforms ("We have characterized the mRNA expression of 22 TRP channels"), so "TRPM3 and TRPM7 dominated and 19 other isoforms were detected" means 21 of 22 were detected in brain: at most one of TRPV5 and TRPV6 was not, and the text does not say which isoform was missing. **Weakly for** at least one of the two, tissue level, at a level below TRPV2 and TRPV4 (corrected 8 December 2026; the first version read this row as "Neutral to weakly against") |
| **added after the check** Müller et al. 2000, *Genomics* 67:48-53, PMID 10945469 (Nijmegen; a hit of the search the first screen missed) | mRNA | human | brain tissue (no region, no cell class) | not named in the abstract | abstract (no PMCID) | "hECaC was highly expressed in kidney, small intestine, and pancreas, and less intense expression was detected in testis, prostate, placenta, brain, colon, and rectum" (hECaC, ECAC1, is TRPV5). For, tissue level, low. The one human mRNA report for TRPV5 among the papers read; one laboratory; in line with GTEx's low brain medians (below), which are an independent measurement |
| **added after the check** Hoenderop et al. 2001, *J Physiol* 537:747-761, PMID 11744752 (Nijmegen, the one affiliation PubMed and Europe PMC give; the laboratory of Müller et al. 2000; a hit the first pass screened and did not carry here) | mRNA | not named in the abstract ("mammalian"); PubMed's indexers gave the record the MeSH term "Mice" and no other animal, which is an indexer's term and not the paper's statement | brain tissue | RT-PCR | abstract (PubMed Central sent no full text for PMC2278984) | "RT-PCR analysis demonstrated that the two channels are co-expressed in calbindin-D-containing epithelia, including small intestine, pancreas and placenta, whereas kidney and brain only express ECaC1 and stomach solely ECaC2" (ECaC1 is TRPV5, ECaC2 is TRPV6). For TRPV5 in brain tissue; the same laboratory as the row above, so not independent of it. **Disagrees** with Peng et al. 2000 (next row), if the tissue is rodent |
| **added after the second check** Peng et al. 2000, *J Biol Chem* 275:28186-28194, PMID 10875938 (Brigham and Women's Hospital, Boston; a hit the first pass screened and did not carry here; not the Peng et al. 2000 among MAR11311's references, which is PMID 11097838) | mRNA, absent | rat | brain tissue (no region) | Northern analysis and RT-PCR | abstract (no PMCID) | "Unlike ECaC, CaT2 is kidney-specific in the rat and was not detected in intestine, brain, adrenal gland, heart, skeletal muscle, liver, lung, spleen, thymus, and testis by Northern analysis or reverse transcription polymerase chain reaction" (CaT2 is rat TRPV5: the abstract gives it 84.2% identity to ECaC and 73.4% to CaT1). **Against**, tissue level: rat brain tested and negative by two methods. **Disagrees** with Kumar 2017 (rat, mRNA in seven regions) and with Park SY 2020 (rat, protein); and with Hoenderop 2001 and Müller 2000 if the difference is not one of species |
| **added after the second check** Wang, Shang and Fan 2021, *J Ethnopharmacol* 264:113342, PMID 32890712 (Nanjing University of Chinese Medicine; a hit the first pass screened and did not carry here) | mRNA; protein | mouse (BALB/c, an ovalbumin model of cough variant asthma) | brain tissue (no region, no cell class) | not named in the abstract | abstract (no PMCID) | "examining the mRNA and protein expressions of TRPA1, TRPV1 and TRPV5 in both lung and brain tissues"; the herbal treatment studied was "down regulating the mRNA and protein expressions of TRPA1, TRPV1 and TRPV5 in both lung and brain tissues (P < 0.01)" (the abstract prints a full-width less-than sign). For, tissue level: a fourth laboratory with TRPV5 protein in rodent brain tissue. Weak as evidence of presence: detection is implied by a reported change and not stated as a finding, the assay, antibody and region are not named, and the animals are a disease model |
| UniProt Q9NQA5 (curated) | mRNA | human | brain tissue | cites PubMed 10945469 (Müller et al. 2000, the row above) and 11549322 (Peng, Brown and Hediger 2001, *Genomics* 76:99-109; abstract read 8 December 2026: quantitative PCR in intestine, kidney and placenta, brain not mentioned) | flat file | "at lower levels in testis, prostate, placenta, brain, colon and rectum". **Not an independent source**: the sentence repeats the tissue list of Müller et al. 2000's abstract, so this row and the one above count once |
| GTEx v10 medians and HPA single-nucleus cluster types (measured by pass C, 7 December 2026, on the pinned files; `C.md` C2) | mRNA | human | GTEx: tissue; HPA: 48 cluster types | bulk RNA-seq; single-nucleus RNA-seq | not re-measured by this pass | GTEx largest brain tissue 1.855 TPM (spinal cord), next 0.639; HPA 22.3 nCPM in oligodendrocytes, 1.2 in "other neuron", under 1 elsewhere. One source each; "whether HPA's nuclei are independent of the Siletti atlas was not checked" |

### TRPV6

| Source | Evidence kind | Species | Cell class | Method | Read as | Against the others |
| --- | --- | --- | --- | --- | --- | --- |
| Kumar et al. 2017, *Neuroscience* 344:204-216, PMID 28039038 (NISER) | mRNA; protein | mouse | cells and fibres of many regions; arcuate neurons expressing oestrogen receptor alpha | RT-PCR, Western blot (about 95 kDa band), immunohistochemistry, double immunofluorescence | abstract | "TRPV6-immunoreactive cells/fibers were observed in vascular organ of the lamina terminalis, olfactory bulb, amygdala, hippocampus ..."; "co-expression of TRPV6 and ERα was observed in several ARC neurons". For: neurons |
| Kumar et al. 2018, PMID 30194920 (same laboratory) | mRNA | mouse | tissue of six regions | qRT-PCR | abstract | as in the TRPV5 table. For, tissue level |
| Jeong et al. 2024, *Mol Neurobiol* 61:2839-2853, PMID 37940780 (Yonsei) | protein; expression manipulated | mouse | hippocampal mossy fibres; cultured hippocampal neurons | as recorded on 28 November | abstract (28 November) | "modulation of TRPV6 expression resulted in a change in axonal formation in cultured hippocampal neurons". For: neurons, a second laboratory |
| Dong et al. 2012, PMID 22820212 | mRNA in tissue, absent from identified neurons | mouse | olfactory bulb tissue; mitral, external tufted and granule cells | RT-PCR; single-cell RT-PCR | full text (28 November) | TRPV6 in tissue of "4-5 of 6 OBs"; in granule cells "TRPV subfamily members were not detected". **Agrees** for tissue, **does not find it in neurons**. Olfactory bulb only (see the TRPV5 table for the primers' earlier use on brain tissue) |
| **new** Park SY et al. 2020, PMID 32061997 | protein | rat | tissue of five regions | as in the TRPV5 table | abstract | as quoted there. For, a third laboratory; tissue level |
| **new** Jang et al. 2012, PMID 23139135 | mRNA, very low | mouse | organs (tissue) | quantitative PCR | abstract | as quoted in the TRPV5 table. Partly against |
| **new** Kunert-Keil et al. 2006, PMID 16787531 | mRNA | mouse | tissue | TaqMan RT-PCR | full text | as in the TRPV5 table: strong in lung, detected in muscle, diaphragm, aorta and heart; brain value not stated in text, but 21 of the 22 isoforms were detected in brain, so at most one of TRPV5 and TRPV6 was not. Weakly for at least one of the two |
| **added after the check** Hirnet et al. 2003, *Cell Calcium* 33:509-518, PMID 12765696 (Homburg; a hit the first pass screened and did not carry here) | mRNA, absent | mouse | brain tissue; aortic endothelial cells | poly(A)+ RNA (the abstract does not name the blot or assay) | abstract (no PMCID) | "TRPV6 is abundantly expressed in mouse pancreas and placenta, and to a much lesser extend in mouse stomach and kidney. No transcript expression was detected in poly(A)+RNA isolated from heart, brain, intestine, esophagus or aortic endothelial cells". **Against**, tissue level: brain tested and negative. **Disagrees** with Kumar 2017 and 2018 and with Dong 2012's bulb tissue (RT-PCR there; the methods differ in sensitivity, which the abstracts do not let this pass weigh), and with the three older reports of TRPV6 message in brain tissue below (Peng et al. 1999, rat; Barley et al. 2001, human; Nijenhuis et al. 2003) |
| **added after the check** Hoenderop et al. 2001, PMID 11744752 (Nijmegen) | mRNA, absent | not named in the abstract | brain tissue | RT-PCR | abstract | as quoted in the TRPV5 table: "kidney and brain only express ECaC1". **Against**, tissue level; a second report of brain tested and negative for TRPV6. **Not a settled position of this laboratory**: its own later quantitative survey reports TRPV6 message in brain (Nijenhuis et al. 2003, below) |
| **added after the second check** Peng et al. 1999, *J Biol Chem* 274:22739-22746, PMID 10428857 (Brigham and Women's Hospital, Boston; a hit the first pass screened and did not carry here) | mRNA | rat | brain tissue (no region) | Northern analysis | abstract (no PMCID) | "Based on Northern analysis of rat tissues, a 3-kilobase CaT1 transcript is present in rat duodenum, proximal jejunum, cecum, and colon, and a 6.5-kilobase transcript is present in brain, thymus, and adrenal gland" (CaT1 is rat TRPV6). For, tissue level, with a caution: the brain transcript is about twice the size of the intestinal one, and the abstract does not say what it encodes or whether it is the same gene's product. **Disagrees** with Hirnet 2003 and Hoenderop 2001 |
| **added after the second check** Barley et al. 2001, *Am J Physiol Gastrointest Liver Physiol* 280:G285-G290, PMID 11208552 (Imperial College, London; a hit the first pass screened and did not carry here; found by the second correction, not by either check) | mRNA | human | brain tissue (no region) | a 446-base partial cDNA probe "(ECAC2) having a predicted amino acid similarity of 97% to rat CaT1"; the abstract does not name the blot | abstract (no PMCID) | "Duodenum, but not ileum, colon, or kidney, expressed a 3-kb transcript. A larger transcript was also found in placenta and pancreas, and a different, faint transcript was found in brain". For, tissue level, faint; **the one human report among the older TRPV6 papers**, and like Peng 1999 it describes the brain transcript as unlike the intestinal one, without saying what it is. In line with GTEx's brain medians (below), an independent measurement |
| **added after the second check** Nijenhuis, Hoenderop, van der Kemp and Bindels 2003, *J Am Soc Nephrol* 14:2731-2740, PMID 14569082 (Nijmegen; **the laboratory of Hoenderop et al. 2001**; a hit the first pass screened and did not carry here) | mRNA | the study is in mouse ("In mouse kidney"; MeSH "Mice"); the abstract does not name the species of the tissue set | brain tissue (no region) | "quantified" (the abstract does not name the assay) | abstract (no PMCID) | "TRPV6 mRNA levels were quantified in a large set of tissues, and in the order of decreasing expression level were detected: prostate > stomach, brain > lung > duodenum, kidney, bone, cecum, heart > colon > skeletal muscle > pancreas". For, tissue level: brain in the second rank of twelve tissues, with stomach and above duodenum. **One laboratory disagreeing with itself**: Hoenderop et al. 2001 (above) reported by RT-PCR that brain does not express TRPV6. The later paper is the quantitative one; the abstracts do not say why the two differ (species, primers and sensitivity are candidates, none stated). **Disagrees** with Hirnet 2003 |
| MAR11311's own references (Peng et al. 2000, the human CaT1 paper, PMID 11097838; McGoldrick 2018) and UniProt Q9H1D0 | mRNA, tissue list | human | none central | Northern analysis; curated | abstract; full text; flat file | tissue lists without brain. Silent, not against: brain is not reported as tested and negative in these three (it is in the Hirnet and Hoenderop rows above) |
| GTEx v10 and HPA cluster types (pass C, 7 December 2026; `C.md` C2) | mRNA | human | GTEx: tissue; HPA: cluster types | as above | not re-measured | GTEx 9.597 TPM (spinal cord), 4.919 (cortex); HPA 9.0 nCPM in oligodendrocytes, 0.4 or less elsewhere. One source each |

**What has and has not changed since 28 November.** Still no recorded current for either channel in any central
cell. New: human tissue for TRPV5 (protein, microglia, in disease and not at rest); a third laboratory for both
proteins in rat brain tissue; a mouse survey with very low message for both (Jang) and
one that detected 21 of 22 isoforms in brain (Kunert-Keil). Added by the two corrections of 8 December, all of them
older tissue-level reports that were hits of the search. **For TRPV5:** a human report of message in brain tissue at
low intensity (Müller et al. 2000), which is where UniProt's tissue sentence comes from, and a second paper of the
same laboratory finding it by RT-PCR (Hoenderop et al. 2001); against them, rat brain tested and negative by Northern
analysis and by RT-PCR (Peng et al. 2000); and a mouse disease-model study reporting TRPV5 message and protein in
brain tissue (Wang et al. 2021). **For TRPV6:** two reports of brain tested and negative (Hirnet et al. 2003, mouse;
Hoenderop et al. 2001) against three reports of message in brain tissue (Peng et al. 1999, rat; Barley et al. 2001,
human; Nijenhuis et al. 2003), two of the three describing the brain transcript as unlike the intestinal one, which
their abstracts do not explain. Nijenhuis et al. 2003 and Hoenderop et al. 2001 are one laboratory reporting opposite
results for TRPV6 in brain two years apart. **So the older tissue surveys settle neither channel at tissue level, in
either direction**, and none of them names a cell class. The cell classes named across
sources are not the same ones: for TRPV5, neurons and astrocytes in rat (Kumar), neurons faintly and activated
microglia but not astrocytes in mouse and human (Park), oligodendrocytes in human single-nucleus mRNA (HPA, one
dataset); for TRPV6, hypothalamic and hippocampal neurons in mouse (two laboratories), no identified bulb neuron
(Dong), oligodendrocytes in human mRNA (HPA). Antibody specificity is not established by a knockout control in
anything read (abstracts for most; the Park 2025 full text describes none). The Kumar papers come from one laboratory, and
Park 2025 and Jeong 2024 from another, so the independent laboratories are: NISER, Yonsei and Chungbuk (for both,
protein); Nanjing (for TRPV5 message and protein in mouse brain tissue, in a disease-model study); Nijmegen (for
TRPV5 message in brain tissue, low; on TRPV6 against in 2001 and for in 2003, so counted on neither side); Boston
(Peng et al. 1999 and 2000: for TRPV6 message in rat brain as a larger transcript, against TRPV5 in rat brain);
London (Barley et al. 2001: a faint, different TRPV6 transcript in human brain); Ennis (partly against, olfactory
bulb); Homburg (against TRPV6, mouse brain tissue); and the two mouse surveys (Jang: very low; Kunert-Keil: at least
one of the two detected in brain). Protein in rodent brain tissue is thus reported by four laboratories for TRPV5
(NISER, Yonsei, Chungbuk, Nanjing) and three for TRPV6 (NISER, Yonsei, Chungbuk).

## 7. The questions for the owner, as options

Each option says what it rests on, its effect on the graph, and the row it needs. The drafted rows are in
`mar11311_calcium_channels_2026-12-08_proposed_rows.csv`, anchored to v2.1.1's values (9.151 step (2) re-anchors the
table to the new release), each with the ruling cell "PROPOSED 8 December 2026, not ruled". None is applied.

### Q-A. MAR11311's genes (sheet question 12)

- **(i) No genes, as in v2.0.1.** Rests on section 4: the four pores of the 6 December list already carry all 13
  CaV and ORAI genes, one population per co-assembly as 37a (ii) requires, and TRPV5 and TRPV6 stay out under 37a (v)
  unless question 27 admits them (and then they would enter as their own population, not through MAR11311). Effect:
  MAR11311 stays as it is in the current graph, a gene-less reaction that "never enter[s] the electrical pass"; no
  current is counted twice; the rebuild does not stop on it. Needs one row: `reaction_gene_rule`, MAR11311, corrected
  to empty (row 1 of the proposed file). It rests on a reading the owner must confirm: that the pores are the
  project's representation of these channels and upstream's flux-balance union is not. *Open under this option:*
  whether a gene-less, catalyst-less calcium route across the plasma membrane should stay in the graph at all (see
  (iii)).
- **(ii) Keep upstream's genes without TRPV5 and TRPV6** (13 genes). Rests on upstream's 1033 and on section 3 (each
  gene is a plasma-membrane calcium channel, two sources each). Effect: MAR11311 becomes a pore with four
  co-assembly groups on one node; it enters the electrical pass if any gene passes the brain-expression gate (the
  CaV2, CaV1, CaV3 and ORAI pores are already on the list, so their genes pass). It then needs, in addition, (1) a
  ruling on direction (Q-B), without which the build stops; (2) either a split into four nodes under 37a (ii), each
  duplicating an existing pore, or an entry in the same-pore table of 37a (iv) for each population so that the weight
  is not counted twice; (3) a ruling on which calcium pool it feeds (it writes `MAM01413c`, the curated pores
  `NEURON_MAM01413c`). Needs a `reaction_gene_rule` row dropping the two TRPV genes (row 2), a direction row, and
  same-pore table entries that this pass did not draft because the table's v2.1.1 form does not exist yet.
- **(iii) Take MAR11311 out of the graph.** Rests on upstream's own statement that "uncoupled Ca2+ entry is
  channel-mediated" (merge commit message of 1033, `73e24a02`) and "This diffusion is not passive" (issue 1001): with the channels represented by the
  pores, a gene-less reaction is a calcium route with no physiological carrier. Effect: removes the reaction node and
  its two edges. `configs/human_gem_corrections.csv` has no kind that removes a reaction
  (`CORRECTION_KINDS` in `graph/human_gem_corrections.py`), so this needs a new kind or another mechanism, which is
  engineering to be put to the owner. No row drafted. Not measured: what, if anything, in the current graph depends
  on gene-less MAR11311 (for example as the only route between the two calcium nodes it joins).
- **(iv) Keep all 15 as upstream has them.** Rests on upstream alone. It is contrary to 37a (v) as registered unless
  question 27 is ruled (b) or (c) first, and has every consequence of (ii). No row needed for the genes; listed so
  the set of options is complete.

Whether step (2) of 9.151's order ("a row upstream now agrees with dropped and a row it still differs on kept")
already extends the TRPV ruling of 37a (v) to MAR11311 without a new ruling is a reading of the owner and theirs to
confirm (`E.verify.md` C1); options (i) and (ii) both keep TRPV5 and TRPV6 off MAR11311 and so are consistent with
either answer.

### Q-B. MAR11311's direction

Needed only if MAR11311 keeps genes ((ii) or (iv)); under (i) and (iii) it never reaches the electrical pass.

- **(a) One-way inward, by a corrections row.** Rests on section 5: Silver and Erecinska 1990 and Zheng et al. 2015
  (measured, neurons and astroglia), Raimondo et al. 2015 (registered), E_Ca of +129 to +137 mV. Physiological, not
  only numerical. Effect: the importer accepts it as an inward calcium pore. Needs one `reaction_equation` row,
  "MAM01413e <=> MAM01413c" to "MAM01413e -> MAM01413c" (row 3; a "->" equation sets the lower flux bound to 0). The
  reaction is one-way on `develop` (commit `92bb191e`, which is in no tag), so the row would drop out at a
  re-anchoring to a release that carries develop's bound; whether and when a release will carry it is not known.
- **(b) Left reversible, kept out of the electrical pass.** Rests on nothing physiological; it keeps upstream's
  v2.1.1 bounds as written. Effect: needs a code path that exempts a gene-bearing reversible pore from the pass,
  which contradicts the confirmed choice that "the build stops on a reversible pore" (sheet question 16 (iii), "c16
  those are fine"), so it would need that answer revisited. No row.
- **(c) A general rule instead of a row:** a reversible pore whose every moved ion has a registered charge and
  concentrations is oriented by the ruled rule, sign of z (V_rest - E). Rests on the same physiology, applied to all
  such pores. Effect: a change to the importer's refusal, again against "c16"; and whether any other reversible pore
  exists on v2.1.1 is not known until a v2.1.1 pore list is built. Listed because the sources support the
  orientation; not proposed over (a), which is one row and touches nothing already confirmed.

### Q-C. Question 27 (the sheet's options)

- **(a) Neither yet.** What the sources show for it: no current, no calcium signal attributed to either channel, in
  any central cell of any species; antibody specificity unverified; one mouse survey with very low message for both (Jang); Dong
  et al. finding TRPV5 absent from olfactory bulb tissue and TRPV6 in no identified bulb neuron; among the older
  tissue surveys, two finding no TRPV6 message in brain (Hirnet et al. 2003; Hoenderop et al. 2001) and one finding no
  TRPV5 message in rat brain by two methods (Peng et al. 2000). What the same older surveys show on the other side:
  three report TRPV6 message in brain tissue (Peng et al. 1999; Barley et al. 2001; Nijenhuis et al. 2003) and two,
  from one laboratory, TRPV5 message (Müller et al. 2000; Hoenderop et al. 2001); so they are split for each channel
  and are tissue-level only. Effect: nothing changes; both stay out of
  `RCTE_3295582` and off MAR11311.
- **(b) TRPV6 only.** For it: two laboratories with protein in mouse neurons (Kumar 2017; Jeong 2024), a third with
  protein in rat brain tissue (Park 2020), human mRNA up to 9.6 TPM (GTEx) and in oligodendrocytes (HPA); and, among
  the older tissue surveys, three reports of its message in brain tissue (Peng et al. 1999, rat; Barley et al. 2001,
  human, faint; Nijenhuis et al. 2003, quantitative), two of them as a transcript unlike the intestinal one. Against
  TRPV6: two reports of brain tissue tested and negative for its message (Hirnet et al. 2003, mouse; Hoenderop et al.
  2001), the second from the laboratory of Nijenhuis et al. 2003, which therefore stands on both sides. Against
  choosing TRPV6 alone: since 28 November TRPV5 has gained the only human protein evidence (Park 2025), so the
  earlier asymmetry in TRPV6's favour is smaller. Effect: TRPV6's removal row leaves
  `REACTOME_ENTITY_MEMBERS_REMOVED`; it becomes a population of the TRP split, with a calcium share owed under 37c.
- **(c) Both, as one population.** For it: both have protein reported by three laboratories in rodent brain (TRPV5
  by a fourth, Wang et al. 2021, in a disease-model study); TRPV5 has human protein in microglia (in disease) and
  human message in brain tissue at low intensity (Müller et al. 2000; GTEx), with Hoenderop et al. 2001 from the
  same laboratory. Against TRPV5 at tissue level: rat brain tested and negative for its message by Northern analysis
  and RT-PCR (Peng et al. 2000), and mouse olfactory bulb negative (Dong et al. 2012). UniProt, "Homotetramer and probably heterotetramer with TRPV6" (one
  source, two entries). Against: the cell classes the sources name for the two do not coincide well, and
  co-assembly in a central cell is not shown by anything read. Effect: both removal rows leave; one population.
- A reading the owner may want to rule on separately, raised by Park 2025: whether a channel reported only in an
  **activated** glial state (disease or lipopolysaccharide), and absent from the resting state of the same cell class
  in human tissue, counts as "on a central cell class" for a graph of the resting and medicated brain.

Under every answer to Q-C the channels' place is the TRP entity under 37a, not MAR11311: if either is admitted, 37a
(ii) makes it its own population, and option Q-A (i) or (ii) still applies to MAR11311. So question 27 does not have
to be settled before question 12, and the owner's "D27 i think i already answered this with 12" can stand as
"MAR11311 does not carry them" without ruling 27; that reading is the owner's to confirm.

### What blocks the rebuild

Q-A, and Q-B if Q-A is (ii) or (iv). Q-C does not (it changes removal rows and, later, the population list and a
calcium share).

## 8. Requests that were refused, failed or went unanswered

- **Refused by a site: none.** No robots refusal, no check that the visitor is human, no login.
- **Unanswered permission requests: none.** No request waited on the owner.
- **Transient failures, to repeat** (not refusals; each "timed out" or answered HTTP 500 on 8 December 2026 between
  01:50 and 01:55 UTC, through `experiments/read_public_page.py`):
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3158119/fullTextXML` (timed out; the full text was then read
    through the PubMed connector)
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3140680/fullTextXML` (HTTP 500; Catterall 2011, **still
    abstract only**)
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5663639/fullTextXML` (timed out; Lis 2007, **still abstract
    only**)
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2681372/fullTextXML` (timed out; Na 2009, **still abstract
    only**)
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5854407/fullTextXML` (HTTP 500; read through the connector)
  Two later requests to the same service answered 200 (the search calls saved in `pages/europepmc/`), so the three
  abstract-only papers can be requested again. Nothing in this record depends on their full text.
  **Later the same day** (the check, 03:15 to 03:20 UTC, and the correction pass, 03:41 to 03:46 UTC): the two
  searches of section 6 answered 200; `fullTextXML` answered 200 for PMC3158119, PMC1557673, PMC4622934 and
  PMC12436994 (the last after one repeat of a timeout in each pass, PMC3158119 after one in the check), which is where the four licence sentences of
  section 1 were read; for **PMC5854407** (McGoldrick 2018) it answered HTTP 500 at 03:18 and 03:42 UTC and timed
  out at 03:45 UTC, so that address is **still to repeat**. PMC3140680, PMC5663639 and PMC2681372 were not requested
  again.
- **One malformed query:** `api.github.com/search/issues?q=repo:SysBioChalmers/Human-GEM+TRPV5` answered 422 (the API
  requires `is:issue` or `is:pr`); repeated with `is:pr` and answered.
- **Not read, by the route's nature:** the comment threads of issue 1001 and pull requests 1033 and 1105 (the search
  API returns bodies only), where 1105 says its evidence for TRPV5 and TRPV6 is documented; the supplementary
  reaction tables of Bordbar et al. 2011; the full texts of Hirnet et al. 2003 and Hoenderop et al. 2001 (abstracts only; for the second the
  connector answered "PMC sent no full text" for PMC2278984); the full texts of the five rows added by the second
  correction (Peng et al. 1999 and 2000, Barley et al. 2001, Nijenhuis et al. 2003, Wang et al. 2021: abstracts only,
  none has a PubMed Central id in PubMed or Europe PMC), where the species of Nijenhuis's tissue set, the size and
  identity of the brain transcripts and Wang's assay would be found; the open full texts of Ahlström et al. 2021
  (PMC8497331) and Kent-Dennis and Klotz 2024 (PMC11494806), read as abstracts and not weighed (section 6); the full texts of Müller et al. 2000 and Peng et al. 2001, the two papers UniProt
  cites for TRPV5's tissue sentence (abstracts read in the correction pass; neither has a PubMed Central id);
  reference 37 of Dong et al. 2012 (the earlier use of its primers on mouse brain tissue; the reference list was not
  in the text the connector returned); the Concise Guide to Pharmacology and the sources named on the curated pore
  rows, which the brief lists as candidate sources for the co-assembly groups (section 11). The three search hits
  the connector holds no record for were read in Europe PMC (section 6).
- **Licence left unverified**, with the address for the owner: McGoldrick et al. 2018 (author manuscript, PMC5854407;
  `doi.org/10.1038/nature25182`). Routes tried: the connector's copyright tool ("not_available"); Europe PMC's
  `fullTextXML`, transient failures only (above). Europe PMC's record marks it open access (`isOpenAccess: Y`), which
  is not a licence sentence. Park et al. 2025 and Zheng et al. 2015, unverified in the first version, are verified
  (CC BY 4.0 each; section 1).

## 9. Related, decided apart: sheet question 29

Question 12 "is related to question 29, which asks the same 'one statement per step' question for the calcium
stores". Question 29's three shared store steps were ruled on 8 December 2026 as one merged node per step drawing
on both sources (owner's answers of 8 December, D3: "I don't mean have two nodes in the graph. I meant have one node
based on the two sources obviously"; recorded so far only in the session's scratch file
`questions1207/owner_answers_1208.md`, not yet on `origin/main` at `5a6cd996`), with the merge read by pass P2, and the Golgi pair left with pass P6. By
CLAUDE.md ("Related decisions are decided one by one") that ruling is not precedent for MAR11311: the store steps
are the same step written by two sources, while MAR11311 is one source's union of several different channel
populations that the graph already holds separately. The relation is recorded so the two can be read together; if
the owner wants MAR11311 treated the same way (one node per population drawing on both sources), that is option
Q-A (ii) with the split, and the "both sources" would be Human-GEM's gene list and the existing pore's.

## 10. Corrections owed elsewhere (for the session; nothing edited by this pass)

- `E.md` U1 and `E.verify.md` C1 (scratch): TRPV5 and TRPV6 were added by pull request 1105, not 1106.
- `docs/records/2026-11/item21_human_gem_sweep_2026-11-24.md`, lines 166-167: "#1033 put 15 ... genes" should read
  13, with TRPV5 and TRPV6 from #1105.
- `docs/data_sources.md`, Human-GEM row: the licence cell reads "open"; the sentence is in section 1 above.
- The brief's line "Kumar et al. 2017 (PMIDs 28235149 and 28039038)": these are two papers (TRPV5 in rat, TRPV6 in
  mouse); neither is in `docs/references.bib`, nor is Kumar et al. 2018. Entries are drafted.

## 11. Bibliography

Twenty-four entries are drafted in `mar11311_calcium_channels_2026-12-08_bib_drafts.bib`, by the convention of commit
`8ad304c`: fields from each paper's PubMed record (PubMed connector, 8 December 2026), confirmed against Europe PMC
(one REST search for the sixteen identifiers, saved `pages/europepmc/c75ece025069f2ee.txt`; all sixteen matched on
authors, journal, year, volume, pages and DOI), each `note` saying what is held. The last three, `muller2000molecular`,
`hirnet2003trpv6` and `hoenderop2001function` (added by the correction of 8 December), were confirmed against Europe
PMC by their own lookups (`pages/europepmc/a23589ccdd202a15.txt` and `98d6813e4da8f22a.txt`). Five more,
`peng1999molecular`, `peng2000rat`, `barley2001epithelial`, `nijenhuis2003localization` and `wang2021effect` (added
by the second correction of 8 December), have their fields from PubMed (connector, and the saved search batches) and
were confirmed against Europe PMC (`pages/europepmc/f33035b15ff088a4.txt` and `cafb71129c0f8341.txt`; all five
matched on authors, journal, year, volume, issue, pages and DOI); all five are journal articles held as abstracts.
Already in `docs/references.bib` and cited here: `catterall2011voltagegated`,
`prakriya2015store`, `raimondo2015ion`, `silver1990intracellular`, `dong2012expression`, `jeong2024transient`.
`alexander2023conciseguideionchannels` is in `docs/references.bib` and is **not cited here**: the Concise Guide and
the sources named on the curated pore rows, which the brief names as candidate sources for the co-assembly groups,
were not read by this pass, and the groups of section 4 rest on UniProt and Lis et al. 2007 (with Catterall 2011's
abstract for the three CaV subfamilies). No preprint is cited; the four preprint records the Europe PMC search returned, and
the one among PubMed's 75 (the same work as one of the four), are named in section 6 and nothing is asserted from
them.

## 12. Corrections made after the independent check (8 December 2026)

The check (`mar11311_calcium_channels_2026-12-08.check.md`) returned one blocking and eleven minor findings. The
correction pass ran on Fable (model stated by the session: Fable 5.2), re-read each source named below before
changing a claim about it, and corrected the record in place, since it had been read only by the check and was not
filed. No option of section 7 and no conclusion changed; question 27 gained rows (Müller et al. 2000, and the two
named below). Log: the same progress log,
"Fix pass after the independent check".

**Blocking, the question 27 search (section 6).** The first version read: "75 hits, of which the records of 65
distinct papers were screened by title and abstract (three identifiers, PMIDs 30299658, 21204492 and 21204506, came
back with no record and were not screened; the rest were duplicates across pages)", and "A second search engine
(Europe PMC) was not run". Re-run of the query in the connector: 75 hits, 75 distinct, no duplicates. The saved
batches hold 53 of them; fourteen had no saved screen; the three without a connector record had been left after one
source. All of that is now done and saved (section 6): the fourteen screened, the three read in Europe PMC, the
Europe PMC search run. One of the fourteen, Müller et al. 2000 (PMID 10945469), is relevant and has its row and a
bibliography draft; the UniProt row is marked as not independent of it; section 8 no longer lists it as unread. The
negative statements of section 6 now stand on a complete screen.

**Found by the correction pass, not by the check.** Reading the 53 first-pass screening records again (titles and
the sentences matching brain, endothelium, choroid plexus or either channel, not every abstract) showed two
hits that bear on question 27 and had not been carried into the tables: Hirnet et al. 2003 (PMID 12765696; no TRPV6
transcript in mouse brain or aortic endothelial cells) and Hoenderop et al. 2001 (PMID 11744752; by RT-PCR brain
expresses ECaC1, which is TRPV5, and not ECaC2, which is TRPV6). Both now have rows, and each has a bibliography
draft; they are tissue-level reports against TRPV6 and, from the laboratory of Müller et al. 2000, for TRPV5. **That
re-reading was itself incomplete, and what it added was one side of a split record** (the second check; section 13):
five more of the 53 state a result about brain tissue, three of them for TRPV6 message in brain and one against
TRPV5, so the sentence this paragraph first carried, that the two "add tissue-level evidence against TRPV6 and ...
for TRPV5", described the two papers and not the evidence. The
statement that no hit reports a current or a calcium signal in a central cell is unchanged, and so is the list of
options in Q-C; the evidence listed under options (a), (b) and (c) had a line each added, and those lines were
rewritten by the second correction to state both sides.

**Minor.**

1. Header: the v2.1.1 tag resolves to `6812be2a5c15`; `d7473020` is its ancestor (`git rev-parse v2.1.1^{commit}`).
2. Sections 4 and 7: Reactome's TRP entity is `RCTE_3295582`; the first version's `RCT_3295582` does not exist.
3. Section 6, Park et al. 2025: the nine patients are five with temporal lobe epilepsy and hippocampal sclerosis and
   four without sclerosis with other syndromes (Europe PMC full-text XML, read again).
4. Sections 1 and 8, licences: Zheng et al. 2015 and Park et al. 2025 are CC BY 4.0, and Bordbar et al. 2011 and
   Kunert-Keil et al. 2006 have their CC BY 2.0 sentence and a second source, each read in the article's `permissions`
   element in Europe PMC. McGoldrick et al. 2018 stays unverified (transient failures only).
5. Sections 2, 4, 5 and 7: "uncoupled Ca2+ entry is channel-mediated" and "the other extracellular/cytosol Ca2+
   reactions are antiporters and ATPases" are in the merge commit message of `73e24a02` (the pull request's description
   has "influx"), and "UniProt RHEA:29671, PMIDs 11097838, 19261737" is in the merge commit messages of `76e27b99` and
   `6ce747e6`; each place now says so.
6. Section 6, Kunert-Keil et al. 2006: 21 of 22 isoforms were detected in brain, so the row is weak support for at
   least one of TRPV5 and TRPV6 at a low level, not "Neutral to weakly against".
7. Section 6, Dong et al. 2012: the sentence about the primers' earlier detection of all 28 mRNAs in mouse brain
   tissue is carried; its reference 37 is unread.
8. Section 11: `alexander2023conciseguideionchannels` is not cited here, and the Concise Guide and the curated rows'
   own sources were not read.
9. Sections 0 and 5 and row 3 of the proposed rows: "by Rhea's convention" is withdrawn (no Rhea page was read). In
   its place, what the 15 saved UniProt files show. **The check's wording on this point is itself corrected:** it
   says none of the files carries a physiological-direction line for RHEA:29671, but the three ORAI entries do
   (four annotations, "PhysiologicalDirection=right-to-left; Xref=Rhea:RHEA:29673"), which is a sourced statement
   that the direction is inward for those channels. A line saying so was added to the check report.
10. Section 4: "assemble only with each other" now says what the sources show (assembly within the group; exclusion
    not tested). Section 7 Q-B (a): the prediction "The next upstream release will agree" is replaced by the
    conditional the proposed row already had. Section 5: "inward rectifying" is no longer used as a statement of net
    direction; row 3's second source now cites the ORAI direction lines in its place.
11. Section 6, Kumar et al. 2017 (TRPV5): the abstract does not name the method of the mRNA finding; the cell says
    so.

**Still open after the correction:** the licence of McGoldrick et al. 2018 (Europe PMC `fullTextXML` for PMC5854407
to repeat); the full texts of Catterall 2011, Lis et al. 2007 and Na et al. 2009 (not requested again); the full
texts of Müller et al. 2000, Peng et al. 2001, Hirnet et al. 2003 and Hoenderop et al. 2001; Dong et al. 2012's
reference 37; the Concise Guide. None bears on
an option of section 7.

## 13. Corrections after the check (8 December 2026)

The second check, of the corrected record (`mar11311_calcium_channels_2026-12-08.recheck.md`, round 1), returned one
blocking finding and minor ones. This correction ran on Fable (model stated by the session: Fable 5.2), checked each
finding against its source before acting on it, and corrected the record in place, since it is not filed. Every
finding held; none is disputed. The record as it stood before this correction is kept in the session's scratch
(`fable_queue_1208/P1_round2_prefix/`). Log: `mar11311_calcium_channels_2026-12-08.fix.progress.md`, beside the
record.

**Blocking: screened hits that bear on question 27 were not in the record, and they point the other way from the
rows the first correction added.** Confirmed for all four the check named, and a fifth found.

- *Re-read:* the PubMed records of PMIDs 14569082, 10428857, 10875938 and 32890712 in the PubMed connector (8 December
  2026) and in the saved first-pass batches (`pages/pubmed/trpv_search_batch2.json` and `batch3.json`); each
  quotation in the check is exact. Their fields were confirmed against Europe PMC
  (`pages/europepmc/f33035b15ff088a4.txt`, 200).
- *All 53 first-pass records screened again, this time by every abstract sentence that names a central or neural
  tissue* (brain, neuron, cerebral, hippocampus, cortex, spinal, glia, astrocyte, nervous, cerebellum, hypothalamus,
  choroid, ependyma, retina, ganglion, endothelium), not by title. This found **a fifth omitted hit the check did not
  list: Barley et al. 2001 (PMID 11208552)**, a human TRPV6 probe with "a different, faint transcript ... in brain"
  (saved in `batch3.json`; fields confirmed in `pages/europepmc/cafb71129c0f8341.txt`). It also found the cattle
  survey of Kent-Dennis and Klotz 2024, which measured TRPV6 in brain and states no brain value. No other record of
  the 53 states a result about either channel in a central tissue.
- *Added:* rows for Peng et al. 2000 and Wang et al. 2021 in the TRPV5 table, and for Peng et al. 1999, Barley et al.
  2001 and Nijenhuis et al. 2003 in the TRPV6 table, each read as an abstract; five bibliography drafts.
- *Marked:* Nijenhuis et al. 2003 and Hoenderop et al. 2001 as one laboratory disagreeing with itself on TRPV6 in
  brain; the Hoenderop row no longer reads "a second laboratory with brain tested and negative" without that.
- *Rewritten to state both sides:* section 0 item 5; the reading under the tables and its tally of laboratories; the
  evidence lines of Q-C (a), (b) and (c); section 12's "Found by the correction pass" paragraph. Withdrawn wordings:
  "Two older tissue surveys report brain tested and negative for TRPV6 message" as the whole of the older evidence
  (section 0); "Nijmegen (... against TRPV6)" (the reading); "Against TRPV6: two laboratories report brain tissue
  tested and negative for its message" standing alone (Q-C (b)); "they add tissue-level evidence against TRPV6 and
  ... for TRPV5" (section 12). What the older tissue surveys show is now stated as split: for TRPV6 two negative and
  three positive, for TRPV5 two positive from one laboratory and one mouse disease-model study against one rat report
  negative by two methods.
- *Not changed:* no hit reports a current or a calcium signal attributed to either channel in a central cell; all the
  added rows are tissue-level message or protein. The options of Q-C and what blocks the rebuild are as they were.
  Nothing is ruled.

**Minor.**

1. Section 6, the search: PubMed's 75 are 75 distinct records, one of them a preprint (PMID 41509450, bioRxiv; journal
   field and article type "Preprint" read in the connector), the same work as Europe PMC's PPR1229533, so Europe PMC's
   four preprint records add three works. "75 distinct papers" is replaced. Nothing is asserted from it.
2. Section 6, Hoenderop et al. 2001: the species cell now notes PubMed's MeSH term "Mice" as an indexer's term
   (connector record re-read). "(Nijmegen, with Leuven)" is replaced by the one affiliation PubMed and Europe PMC
   give (`pages/europepmc/98d6813e4da8f22a.txt`); no saved page shows Leuven.
3. Section 6, Hirnet et al. 2003: the disagreement list names Peng et al. 1999, Barley et al. 2001 and Nijenhuis et
   al. 2003. The tally of laboratories has the Boston, London, Nijmegen 2003 and Nanjing entries, and the count of
   laboratories with protein in rodent brain tissue is four for TRPV5 and three for TRPV6.
4. Section 6, after the search: Ahlström et al. 2021 (PMID 34331199) has its line as read and not weighed, with
   Kent-Dennis and Klotz 2024 (PMID 39438841) beside it (fields of both in `pages/europepmc/cafb71129c0f8341.txt`).
5. The Müller row's "The one human mRNA report among the papers read" now says "for TRPV5", since Barley et al. 2001
   is a human report for TRPV6. The row of MAR11311's own references names its Peng et al. 2000 by PMID (11097838),
   since the TRPV5 table now has another Peng et al. 2000 (PMID 10875938).
6. The owner's quotations (header, section 9): the record now says that the sheet answers of 7 December and the D3
   answer of 8 December are not on `origin/main` (`5a6cd996`; `git grep -F` of each, no file) and names the scratch
   file each is recorded in until the session files it. The quotations were compared with those files and are exact.
7. Sections 8 and 11: the unread full texts of the added papers are listed; the bibliography count is twenty-four.

**Still open after this correction:** what section 12 lists, and the full texts of the five added papers (none has a
PubMed Central id), which would say why the brain transcripts of Peng et al. 1999 and Barley et al. 2001 differ from
the intestinal one, which species Nijenhuis et al. 2003 surveyed, and how Wang et al. 2021 measured TRPV5. None bears
on whether a current is recorded, and so none changes an option of section 7; they bear on how much weight the owner
gives tissue-level message under Q-C.
