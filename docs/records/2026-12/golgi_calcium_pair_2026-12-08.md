# The Golgi calcium pair MAR20213 and MAR20216: the full-text read for neurons (8 December 2026)

Research pass P6 of the Fable queue of 8 December 2026, for decision 9.151 step (3) and sheet question 29 (the Golgi
pair only). Model: Fable 5.2 (`claude-fable-5-2`) throughout. Brief: scratch
`fable_queue_1208/P6_golgi_calcium_pair.md`; progress log beside it (`P6_golgi_calcium_pair.progress.md`). Saved
pages: `golgi_calcium_pair_2026-12-08_pages/`. Drafted bibliography entries:
`golgi_calcium_pair_2026-12-08_bib_drafts.bib`.

**Corrected in place on 8 December 2026 after the independent check** (`golgi_calcium_pair_2026-12-08.check.md`: one
blocking finding, B1, and twelve minor ones, M1 to M12), by a fix pass on Fable 5.2. The record had not been filed or
committed, so the corrections are made in the text and listed in section 13, each against the finding it answers.
The one that touches the answer: a paper with "rat primary neurons" and a Golgi-targeted probe in one abstract
(Zatti et al. 2006) was not named in the first version; it is now section 4.8, its full text could not be reached,
and section 5's "no" is stated with that paper standing unread.

**Corrected in place a second time on 8 December 2026 after the recheck** (`golgi_calcium_pair_2026-12-08.recheck.md`:
one blocking finding, R1, and eight minor ones, m1 to m8), by a second fix pass on Fable 5.2. Every finding held when
checked again against its source, and each correction is listed at the end of section 13. The one that matters: the
first two versions said the three shared steps "were ruled on 8 December 2026". `main` does not hold such a ruling,
and the paragraph below now gives the owner's words and where they stand. Nothing in the reading of the Golgi pair
changed.

**This record proposes nothing for the graph and rules nothing.** It is the read the record of 4 December asked for
(`human_gem_v2_1_1_adjudication_2026-12-04.md`, section 2: the Golgi pair "wants a full-text read before it is believed
for neurons"). Question 29's Golgi-pair options (i) a new Golgi store pool, (ii) the currency node as the branch
builds it, (iii) out until a neuronal source is read, stay the owner's. The three shared steps (MAR20212, MAR20214,
MAR20215) are pass P2's and are not read here.

**What the owner has said of the three shared steps, and where it stands.** The owner, 8 December 2026: "I don't mean
have two nodes in the graph. I meant have one node based on the two sources obviously." Those words are in the
session's notes (scratch `questions1207/owner_answers_1208.md`, D3) and are **not yet in `docs/open_decisions.md` on
`main`** at `5a6cd996` (committed 8 December 2026, 04:07 UTC), where row 9.151 still reads "The record's other step
(3) items are not ruled: the five calcium-store reactions MAR20212 to MAR20216". "One merged reaction node per shared
step", with the merge curated by P2, is **the session's reading of those words** (that file's own "Recorded as"), and
stays a reading, not a recorded ruling, until the row is recorded. Where this record writes "the merged SPCA node" it
means the node that reading would make of MAR20214 and Reactome's `RCT_936883`; nothing in the read of the Golgi pair
depends on it. Of the Golgi pair the same notes quote the owner as "idk what to do about the golgi pair" (the brief
dates those words 7 December 2026); they too are in the session's files only.

No graph measurement was taken in this pass. The one count it repeats (the five reactions "move no store" on held
branch E) is the branch's own build log, as the brief reports it, not a measurement of this pass.

## 1. What was asked, in one table

| reaction (Human-GEM v2.1.1) | what it states | genes |
|---|---|---|
| MAR20213 | SERCA moves 2 Ca2+ from the cytosol into the Golgi per ATP | ATP2A1, ATP2A2, ATP2A3 |
| MAR20216 | Ca2+ is released from the Golgi to the cytosol | ITPR1, ITPR2, ITPR3, RYR1, RYR2, RYR3 |

The question the owner's ruling needs: **is there a neuronal source for a Golgi calcium store with both an uptake
step and a release step?** The answer is in section 5; the sources behind it are in sections 2 to 4.

## 2. How each full text was reached, and what could not be

| source | route that answered | routes that did not |
|---|---|---|
| Lissandron et al. 2010 (PMID 20439740, PMC2889052) | PMC article page, read with `experiments/read_public_page.py` under the robots rule, 8 December 2026 02:38 UTC; saved `3fe4c1cbd38355d2.html` (SHA-256 `3fe4c1cbd38355d22bf047a01d98b36fc42d54cf5b9bb86d5a197dc488c6e07a`). **Full text read.** | PubMed connector full-text tool ("PMC sent no full text"); Europe PMC REST `fullTextXML` (HTTP 500, transient); pnas.org (HTTP 403, a refusal, respected); europepmc.org `fulltextRepo` (robots disallows) |
| Pinton et al. 1998 (PMID 9736609, PMC1170857) | PMC article page, same reader, 02:38 UTC; saved `a5c8da35608473d5.html`. The page holds the abstract, the reference list and "The Full Text of this article is available as a PDF" (a scan). **Abstract only.** | the PMC PDF (a check that the visitor is human: a refusal, respected); PubMed connector full-text tool (empty); europepmc.org render addresses (robots disallows); embopress.org, which redirects to link.springer.com (robots disallows); Consensus full text ("open access, but Consensus holds no text for it"). **Not closed, a retry owed:** Europe PMC REST `fullTextXML` for PMC1170857 answered HTTP 500 seven times on 8 December 2026 (02:37 UTC and once more at a time the first pass did not log; 03:38 by the check; 03:58 and 04:00 by the first fix pass; 06:54 by the recheck; 07:15 by the second fix pass, after a time-out at 07:13); a 500 is a transient answer and not a refusal, and the service has not said whether it holds any text for this scan. The failures look specific to the article and not to a busy service, so a later retry should not be expected to answer (section 9) |
| Van Baelen et al. 2004 (PMID 15590060; no PMC id) | see section 3.3 | see section 3.3 |
| Sepulveda et al. 2009 (PMID 19793975, PMC6666140) | Consensus full-text tool by DOI (38,336 characters, the whole paper). **Full text read**, in Consensus's rendering; no saved page. | PMC article page (a check that the visitor is human at 02:40 UTC: a refusal, respected) |
| Wong et al. 2013 (PMID 23918284) | Consensus full-text tool (48,119 characters, the whole paper less its supplement). **Full text read**, in Consensus's rendering; no saved page. | not tried further |
| Cifuentes et al. 2001 (PMID 11369517; no PMC id) | PubMed record through the PubMed connector. **Abstract only.** | see section 4.3 |
| Zatti et al. 2006 (PMID 16620965; no PMC id), added by the fix pass | PubMed record through the PubMed connector; Europe PMC's record (saved `fbc080c1e78e56f9.txt` by the check). **Abstract only.** | Consensus full-text tool by DOI ("blocked: not open access, retracted, or no open-access copy held"); OpenAlex's record (saved `2dfab9c0b7c703aa.txt`: "oa_status": "closed", no repository copy with full text); doi.org, which resolves only to Elsevier's linkinghub redirect stub (saved `ae83611a89df4ac6.html`, no article text); sciencedirect.com (HTTP 403, a refusal, respected); hal.science record `hal-04441414` (robots disallows); the Padua and Florence repository records OpenAlex lists are `http` handle addresses, which the reader does not request, and OpenAlex reports no full text at either. See section 4.8 |
| Brunello et al. 2009 (PMID 19382908, PMC4516491), added by the fix pass | Consensus full-text tool by DOI (55,856 characters in two parts: the whole paper, with its reference list from the tail of reference 6 to reference 46; references 1 to 5 are absent from the rendering, and reference 18, the one used, is there). **Full text read**, in Consensus's rendering, and **first-hand** as Europe PMC's REST `fullTextXML` for PMC4516491: `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4516491/fullTextXML`, HTTP 200 for the recheck at 06:55 UTC and for the second fix pass at 07:14 UTC on 8 December 2026, 109,710 bytes both times, SHA-256 `eaa5ed463fe02fbf9da39c103dc21c1c7619d88f4c610a6248c1d3750ecee775`; the XML holds all 46 references. That copy is in scratch (`fable_queue_1208/P6_recheck_pages/eaa5ed463fe02fbf.txt` and `fable_queue_1208/P6_fix2_pages/eaa5ed463fe02fbf.txt`) and **not in the pages folder**: the article's terms are unverified (section 8), so whether a copy of the whole text goes in the repository is left to the session, and the address and hash let a script fetch it again and check it. Read only for what it says of Zatti 2006 (section 4.8) | none needed |

Two of the three papers the brief names were therefore not read in full: Pinton 1998 (every route to the scan but
one closed by a robots rule or a human check; the one left, Europe PMC's REST service, answered HTTP 500 each of the
seven times it was asked, which is a transient answer and not a closed route, so that retry is still owed, though the
pattern of the failures suggests it will not answer for this article: section 9)
and Van Baelen 2004 (section 3.3). What the record says of Pinton 1998 beyond its abstract is what
Lissandron 2010 and Wong 2013, from the same laboratory, say of it in their full texts, and is marked so.

## 3. The three papers the brief names

### 3.1 Lissandron, Podini, Pizzo and Pozzan 2010 (full text read)

*Unique characteristics of Ca2+ homeostasis of the trans-Golgi compartment.* Proc Natl Acad Sci U S A 107(20):
9198-9203. PMID 20439740, PMC2889052, doi 10.1073/pnas.1004702107. The PMC page says "This article has been corrected.
See Proc Natl Acad Sci U S A. 2011 Feb 24;108(11):4512"; the correction notice was not read (a gap, section 9).

- **Cells and species.** HeLa cells (human) for every uptake and IP3 experiment; "Primary cultures of cardiac
  ventricular myocytes from 1- to 3-day-old Sprague-Dawley rats" for the ryanodine-receptor experiments. No neuron.
- **Sub-compartment.** The trans-Golgi only. The probe (Go-D1cpv, a cameleon carrying the first 69 residues of
  sialyl-transferase) overlaps TGN46 and mismatches the cis marker GM130 (gold-particle colocalisation with TGN46 in
  93% of images, with GM130 in 34%).
- **Uptake.** "The rise in [Ca2+]g by CPA addition strongly suggests that the TG is devoid of a SERCA-dependent
  mechanism for Ca2+ uptake." Refilling was faster with the SERCA blocker cyclopiazonic acid than without (1.07 +/-
  0.23 against 0.42 +/- 0.07 per second, n = 9), and RNA interference against SPCA1 halved the uptake rate (0.21 +/-
  0.03 against 0.42 +/- 0.07 per second) and cut the refilling plateau by rather more than half (19 +/- 3.7 against
  42 +/- 2.8, as a percentage change of the probe's ratio). Conclusion in their words: "Ca2+ uptake is solely dependent on the expression of SPCA1 whereas the SERCA
  is excluded from this GA subcompartment."
- **Release.** Histamine (which makes IP3) "resulted in a small, but reproducible transient increase", not a fall:
  the trans-Golgi "is insensitive to IP3; ... in cells devoid of RyR, it functions as a Ca2+ sink and ... it behaves
  as a mobilizable Ca2+ store when the RyRs are strongly expressed". In the cardiac myocytes caffeine gave "a fast,
  reversible drop of [Ca2+]g (~65% of the [Ca2+]g reduction obtained by ionomycin and EGTA addition; Fig.4A)". The
  channel is
  RyR type 2 ("express high levels of the other major intracellular Ca2+ channel, the RyR (type 2)").
- **Numbers.** Trans-Golgi free Ca2+ 130 uM at luminal pH 6.74; the trans-Golgi and SPCA1-bearing vesicles were
  estimated to hold "~30% of total releasable Ca2+ in HeLa cells".
- **Genes, read against the pair.** Uptake here is ATP2C1 (the SPCA step, MAR20214 and Reactome's `RCT_936883`), not
  ATP2A1-3 (MAR20213). Release here is RYR2 only and only in cardiac myocytes; ITPR1-3 do not release from this
  sub-compartment. So in the trans-Golgi MAR20213 is contradicted and MAR20216 holds for its ryanodine-receptor genes
  in a cell that is not a neuron.
- **What it says of neurons.** One sentence: "Notably, the presence of RyRs on the GA of neurons has been previously
  suggested, on the basis of staining with a fluorescent ryanodine derivative (34)", reference 34 being Cifuentes et
  al. 2001 (section 4.3). Its reference 39 is Sepulveda et al. 2009 (section 4.1), cited for SPCA1 and "neuronal
  differentiation".
- **How it reconciles Pinton 1998.** The same laboratory's own account: "probably because of its much higher level of
  expression, Go-Aeq is localized in all GA compartments and in some cells substantially retained also in the ER ...
  the overall Aeq signal is intrinsically dominated by the compartments with highest [Ca2+] and largest changes in
  [Ca2+] (35) and thus by the signal coming from the cis- and intermediate-Golgi regions." So the 1998 result is
  re-read by its authors' laboratory as a cis and intermediate Golgi signal, with some of the probe in the ER.

### 3.2 Pinton, Pozzan and Rizzuto 1998 (abstract only; the full text is a scan no permitted route reached)

*The Golgi apparatus is an inositol 1,4,5-trisphosphate-sensitive Ca2+ store, with functional properties distinct from
those of the endoplasmic reticulum.* EMBO J 17(18): 5298-5308. PMID 9736609, PMC1170857, doi
10.1093/emboj/17.18.5298.

- **Cells and species.** "living HeLa cells" (human), by the abstract. No neuron.
- **Sub-compartment.** Not resolved: an aequorin chimera on the sialyl-transferase targeting sequence, reporting the
  Golgi "as a whole" (Wong 2013's words for it). See the last bullet of 3.1.
- **Uptake.** Abstract: "Ca2+ accumulation by the Golgi has properties distinct from those of the endoplasmic
  reticulum (as inferred by the sensitivity to specific inhibitors)". What the full text shows is reported here only
  at second hand, from Lissandron 2010's introduction: the Golgi was found "to take up Ca2+ primarily via the
  sarco-endoplasmic reticulum Ca2+ ATPase (SERCA), but also, in part, via the secretory pathway Ca2+ ATPase1 (SPCA1)
  (2, 3, 5)" (references to Pinton 1998, Missiaen 2004 and Vanoevelen 2005 together).
- **Release.** Abstract: "Upon stimulation with histamine, an agonist coupled to the generation of inositol
  1,4,5-trisphosphate (IP3), a large, rapid decrease in [Ca2+]Golgi is observed. The Golgi apparatus can thus be
  regarded as a bona fide IP3-sensitive intracellular Ca2+ store".
- **Numbers.** Resting Golgi Ca2+ "approximately 0.3 mM".
- **Genes.** None named in the abstract. A thapsigargin-sensitive part of uptake means a SERCA (ATP2A2 in a HeLa
  cell is the likely isoform, which is my inference, not the paper's statement); the release is by IP3 receptors of
  unstated isoform.

### 3.3 Van Baelen et al. 2004 (abstract only)

*The Ca2+/Mn2+ pumps in the Golgi apparatus.* Biochim Biophys Acta 1742(1-3): 103-112. PMID 15590060, doi
10.1016/j.bbamcr.2004.08.018. A review from the Leuven laboratory.

Routes tried for the full text, none of which answered: no PMC id; Consensus ("open access, but Consensus holds no
text for it"); sciencedirect.com (HTTP 403, a refusal, respected); doi.org, which resolves only to Elsevier's
linkinghub redirect stub (saved `1784a967507d29cc.html`; it holds no article text); the KU Leuven repository
(`lirias.kuleuven.be`: its robots file could not be requested, connection reset, so the page was not read); a web
search for an open copy (none). So the brief's question for this paper, "which primary sources it rests on and whether
any is neuronal", is **not answered from the review itself**.

What stands in for it, with its limits stated:

- The abstract: "the Golgi complex contains Ca(2+)-uptake mechanisms consisting of the well-known
  sarco/endoplasmic reticulum Ca(2+)-transport ATPases (SERCA) and the much less characterized secretory-pathway
  Ca(2+)-transport ATPases (SPCA)"; "an agonist-sensitive intracellular Ca(2+) store". Its MeSH terms carry no cell
  type and no "Neurons".
- The primary work of the same laboratory that the two Padua full texts cite for the whole-Golgi picture: Van Baelen
  et al. 2003 (Biochem Biophys Res Commun 306(2):430-436, PMID 12804581, doi 10.1016/s0006-291x(03)00977-x, "the
  SPCA1 Ca2+ pump ... in the Golgi apparatus of HeLa cells assessed via RNA-mediated interference"), Missiaen et al.
  2004 (Cell Calcium 36(6):479-487, PMID 15488597, doi 10.1016/j.ceca.2004.04.007, "HeLa cells stably expressing
  targeted aequorin"), Vanoevelen et al. 2005 (Cell Calcium 38(5):489-495, PMID 16122795, doi
  10.1016/j.ceca.2005.07.003, "in HeLa cells") and Vanoevelen et al. 2004 (Cell Calcium 35(2):115-121, PMID 14706285,
  doi 10.1016/j.ceca.2003.08.003). The first three are HeLa by their titles. Vanoevelen 2004 is not HeLa alone: its
  abstract reads "cells of different origin (HeLa, keratinocytes, 16HBE14o-, COS-1, A7r5)". None of those five is a
  neuronal cell (the abstract does not describe the lines; that 16HBE14o-, COS-1 and A7r5 are epithelial, kidney and
  smooth-muscle lines is general knowledge and not from a source read here). The four abstracts were read through
  the PubMed connector; none of the papers was read in full.
- A later review, Li et al. 2013 (section 4.5), whose body text was read: it gives the SERCA share of Golgi uptake
  as "50-85% ... in the GA of HeLa cells" (Pinton 1998; Van Baelen 2003), "about 70%" in HeLa and CHO cells (Lin et
  al. 1999, J Cell Biol 145(2):279-289, PMID 10209024, PMC2133108, doi 10.1083/jcb.145.2.279, whose abstract was read
  through the PubMed connector and agrees: "Approximately 70% of the 45Ca2+ taken up by HeLa and CHO cells
  overexpressing CALNUC was released by treatment with thapsigargin"), 0 to 50% thapsigargin-insensitive in rat liver
  fractions, and 67% SPCA1 in human keratinocytes. No neuronal figure.

So far as this pass could see, the review literature behind MAR20213 rests on HeLa, CHO, rat liver and keratinocyte
work, with the three further non-neuronal lines of Vanoevelen 2004. That is a reading of what cites what, not of Van Baelen 2004's own reference list.

## 4. Neuronal and neuronal-lineage sources

### 4.1 Sepulveda, Vanoevelen, Raeymaekers, Mata and Wuytack 2009 (full text read): primary neurons, uptake by SPCA1

*Silencing the SPCA1 (secretory pathway Ca2+-ATPase isoform 1) impairs Ca2+ homeostasis in the Golgi and disturbs
neural polarity.* J Neurosci 29(39): 12174-12182. PMID 19793975, PMC6666140, doi 10.1523/JNEUROSCI.2014-09.2009.

- **Cells and species.** Mouse N2a neuroblastoma cells; **primary hippocampal neurons** from "embryonic day 17 mouse
  embryos"; sections of adult (3-month) mouse hippocampus. A central neuron.
- **Where the pump is.** SPCA1 "always colocalized with the Golgi marker GM130"; in adult CA3 "SPCA1 is expressed in
  Golgi stacks of the soma and primary dendritic trunks ... of the pyramidal neurons. However, axons ... are SPCA1
  negative"; and "We could not immunodetect SPCA1 in these Golgi outposts of dendrites."
- **Uptake (functional).** Cytosolic Fura-2 in Ca2+-free medium, thapsigargin first, then ionomycin. In hippocampal
  neurons the ionomycin peak fell "from 0.082 +/- 0.011 in control cells to 0.022 +/- 0.003 in SPCA1-interfered
  neurons": "a significant reduction (76%) in this SERCA-independent, presumably mainly Golgi-derived Ca2+ release".
  In N2a cells the reduction was 65%.
- **What the method can and cannot show.** The Golgi is not measured directly: the store is defined as what
  thapsigargin leaves and ionomycin frees, and the authors write "presumably mainly Golgi-derived". The release agent
  is an ionophore, so **no release channel is shown**. A SERCA contribution to the Golgi is invisible in this design,
  because whatever thapsigargin empties is counted as endoplasmic reticulum.
- **A neuron-specific detail.** "the addition of 100 nM thapsigargin did not evoke a significant transient Ca2+
  release. This is consistent with previous reports showing that baseline endoplasmic reticulum Ca2+ content in
  hippocampal neurons is very low in these assay conditions".
- **Genes.** ATP2C1 (SPCA1), by knock-down. SERCA appears only as an antibody stain in N2a cells: "the SERCA2b
  antibody, directed against the major SERCA isoform in neural cells" (so ATP2A2 is the neural SERCA gene, located by
  the authors in the endoplasmic reticulum).
- **Read against the pair.** This is a neuronal source for Golgi uptake by SPCA, the step MAR20214 and Reactome's
  `RCT_936883` state. It is not a source for MAR20213 and not a source for MAR20216.

### 4.2 Wong, Capitanio, Lissandron, Bortolozzi, Pozzan and Pizzo 2013 (full text read): a human neuroblastoma line, SERCA uptake and IP3 release in the medial-Golgi

*Heterogeneity of Ca2+ handling among and within Golgi compartments.* J Mol Cell Biol 5(4): 266-276. PMID 23918284,
doi 10.1093/jmcb/mjt024. No PMC id. The supplement (which holds the SPCA1 knock-down, the NAADP and the calibration figures) was
not read; the main text reports their numbers.

- **Cells and species.** "the human neuroblastoma cell line SH-SY5Y" for almost every experiment; HeLa and BHK "data
  not shown" or in the supplement; "a stable cardiac cell line, HL1" (elsewhere "a cardiomyocyte cell line"; the main
  text gives neither its species nor its chamber of origin, and the supplement was not read) for the ryanodine-receptor experiments. The SH-SY5Y
  cells were grown in "DMEM containing 10% FCS" with no differentiation step. **This is a tumour line of neural-crest
  origin, not a neuron**, and it is the nearest thing to a neuronal source for the pair that the pass found.
- **Sub-compartment.** The medial-Golgi: a cameleon on the first 32 residues of C2gnT, with "an excellent overlap ...
  with that of the endogenous (cis)medial-Golgi marker giantin", "almost completely excluded from the compartment
  containing GM130", and only partly separable from TGN46 by microscopy.
- **Uptake.** Cyclopiazonic acid lowered the signal "approximately halfway" (-40 +/- 3.4%, n = 21); after
  thapsigargin "a substantial reuptake of Ca2+ was observed in the medial-Golgi ... no Ca2+ refilling was observed in
  cells expressing the ER Ca2+ sensor"; the SPCA1 inhibitor bis-phenol blocked that remainder, and SPCA1 siRNA lowered
  the resting level. Their conclusion: "the medial compartment appears to accumulate Ca2+ within its lumen taking
  advantage of both SPCA1 and SERCA."
- **Release by IP3.** Bradykinin "typically results in small decreases (a drop of 10% +/- 0.4%; n = 14)", which on
  their calibration is large in concentration: "the IP3-generating stimulus BK reduced the luminal medial-Golgi [Ca2+]
  from ~230 to 70 uM". "In a low percentage of cells (25%), no change ... was observed upon BK stimulation."
- **Release by ryanodine receptors.** Not in these cells: "Given that SH-SY5Y cells do not express significant amounts
  of RyRs, we expressed the medial-Golgi Ca2+ probe in a stable cardiac cell line, HL1", where caffeine gave -10 to
  -12% and potassium depolarisation -7%. NAADP had "no appreciable effect".
- **Numbers.** Resting medial-Golgi Ca2+ 235 +/- 30 uM (n = 24) at pH 7.05, "a value higher than that of the
  trans-Golgi (Lissandron et al., 2010), but lower than those measured in the ER of the same cells", the latter 425 uM
  with an ER-targeted cameleon (their unpublished data). Wong 2013 gives no number for the trans-Golgi: the 130 uM of
  section 3.1 is Lissandron 2010's value in HeLa cells, not a measurement in SH-SY5Y.
- **The gradient across the organelle, in their summary.** "SERCA pumps and IP3Rs predominate in the compartment
  closer to the ER; in an intermediate region, SERCA and SPCA1 co-exist as Ca2+ uptake mechanisms, and IP3Rs are still
  expressed, while in the most trans-part of the organelle, both SERCA and IP3Rs are excluded, and Ca2+ uptake is
  totally controlled by SPCA1; finally, the RyRs, in cells that express them, appears to be present ... at similar
  levels in both the medial- and the trans-compartments."
- **Genes.** The pumps and channels are not told apart from the reticulum's: "the pump and the Ca2+ release channels
  of these Golgi regions appear to be indistinguishable from those of the ER". No isoform is named; ATP2C1 is the
  SPCA1 knocked down.
- **Read against the pair.** In a human neuronal-lineage line, the medial-Golgi takes Ca2+ up by a SERCA (MAR20213's
  step) and gives it up to IP3 (the ITPR half of MAR20216). The ryanodine-receptor half is shown only in a cardiac
  line.

### 4.3 Cifuentes et al. 2001 (abstract only): peripheral neurons, ryanodine receptors at the Golgi, no release found

*A ryanodine fluorescent derivative reveals the presence of high-affinity ryanodine binding sites in the Golgi complex
of rat sympathetic neurons, with possible functional roles in intracellular Ca(2+) signaling.* Cell Signal 13(5):
353-362. PMID 11369517, doi 10.1016/s0898-6568(01)00132-2. No PMC id; an Elsevier journal; the full text was not
sought beyond the PubMed record once sciencedirect.com had refused the reader for Van Baelen 2004.

- **Cells and species.** "cultured rat sympathetic neurons" (superior cervical ganglion, by the MeSH terms). A
  neuron, peripheral and not central.
- **Finding.** The fluorescent ryanodine "showed conspicuous labeling of crescent-shaped structures pertaining to the
  Golgi complex"; "The presence of RyRs to the Golgi could be confirmed with specific anti-RyR(2) antibodies, **but
  evidence of caffeine-induced Ca(2+) release from this organelle could not be obtained** using fast confocal
  microscopy. Rather, an apparent decrease of the cytosolic Ca(2+) signal was detected close to this organelle." A
  short brefeldin A treatment "suppressed the fast component of caffeine-induced Ca(2+) release".
- **Read against the pair.** A localisation of RYR2 at a neuronal Golgi, and a failed attempt to see release from it.
  It is the paper both Lissandron 2010 and Li 2013 cite for ryanodine receptors on the neuronal Golgi, and it does not
  show the release MAR20216 states.

### 4.4 Greotti et al. 2019 (abstract only): the same line and laboratory as 4.2

*Familial Alzheimer's disease-linked presenilin mutants and intracellular Ca2+ handling: a single-organelle, FRET-based
analysis.* Cell Calcium 79: 44-56. PMID 30822648, doi 10.1016/j.ceca.2019.02.005.

"In SH-SY5Y human neuroblastoma cells and in patient-derived fibroblasts", mutant presenilin 2 "is able to alter Ca2+
handling of ER and medial-GA, but not trans-GA, reducing ... the Ca2+ content within these organelles by partially
blocking SERCA". This agrees with 4.2 on a SERCA-filled medial-Golgi and a SERCA-free trans-Golgi in SH-SY5Y cells. It
is the same laboratory and the same probes, so it is **not an independent second source**.

### 4.5 Li et al. 2013 (review; body text read), and what it shows about the neuronal literature

*The Golgi apparatus: panel point of cytosolic Ca2+ regulation.* Neurosignals 21(3-4): 272-284. PMID 23796968, doi
10.1159/000350471. Read through Consensus's full-text tool (the first 39,505 of 87,372 characters, which is the whole
body; the rest is the reference list and was not read, so its numbered references are cited here by the names the
text gives).

It was read as a check on the search: a review in a neuroscience journal that sets out to "review neurological
diseases related to GA calcium remodeling". The neuronal work it names is Cifuentes 2001 (4.3), Sepulveda 2009 (4.1),
a report that immunoglobulin from patients with amyotrophic lateral sclerosis raises Ca2+ "in the GA, ER and
presynaptic boutons of mouse motoneurons", SPCA expression after cerebral ischaemia, and the authors' own unpublished
data. In its section on neurodegenerative disease it also cites, as its reference 100, a Golgi-targeted probe under
presenilin mutants: "Using aequorins, either targeted to the ER or the GA, the familial AD-linked PS mutants were
found to lower the Ca2+ content of intracellular stores, and the phenomenon was most prominent in cells expressing
PS2 mutants". Li 2013 does not say in which cells; the sentence follows the abstract of Zatti et al. 2006, which the
first version of this record did not name and which is now section 4.8. **Li 2013 names no measurement of SERCA
uptake into, or IP3-evoked release from, the Golgi of a neuron.** Its statement that the medial-Golgi has "SERCA and
SPCA1 but not ... IP3Rs" (which it gives to "Pizzo et al. [78]", "In 2010"; the reference list was not read, so
which paper its reference 78 is was not checked) is contradicted by Wong 2013's bradykinin result; the disagreement
is recorded here and not settled.

Li 2013 also holds the one statement of a SERCA isoform at a Golgi that this pass saw, and it is not neuronal:
"Evaluation on separated GA vesicles from epidermal keratinocytes indicated SERCAs located on the cis-Golgi
compartment close to the ER, and SERCA2b is the principal isoform in this organelle [17]". Of brain it says only
that "SERCA2b is expressed at relatively high levels in neurons in the brain [92]", with no organelle named. Both
are a review's sentences resting on references that were not read (section 5 uses them only as marked there).

### 4.6 An independent laboratory on the sub-compartments (abstract only, not neuronal)

Aulestia, Alonso and Garcia-Sancho 2015, *Differential calcium handling by the cis and trans regions of the Golgi
apparatus*, Biochem J 466(3): 455-465, PMID 25511127, doi 10.1042/BJ20141358 (Valladolid; HeLa by its MeSH terms):
"the cGo accumulates Ca2+ to high concentrations (150-300 uM) through the ... SERCA"; the trans-Golgi splits into
"tGo1", filled "via the secretory pathway Ca2+-ATPase 1 (SPCA-1)", and "tGo2", where "Ca2+ uptake happens through
SERCA"; "Inositol trisphosphate mobilizes Ca2+ from the cGo and tGo2, but not from tGo1, whereas caffeine releases Ca2+
from all the Golgi regions". This is the second laboratory for the sub-compartment split itself (SERCA and IP3
together near the cis side, SPCA1 alone and IP3-insensitive at the far trans side), by another probe (aequorin). It
disagrees with Lissandron 2010 on one point, recorded and not settled: caffeine-evoked release in HeLa cells, which
Lissandron 2010 treats as cells without enough ryanodine receptor to show it.

### 4.7 Other neuronal work on SPCA1, seen as titles or abstracts only

These corroborate that SPCA1 is the Golgi pump studied in brain cells; none was read beyond what is stated, and
nothing in this record rests on them. Abstract read: Martin-Oliva et al. 2024 (PMID 37884226, mouse retina; "the two
main isoforms of intracellular Ca2+-ATPases in the central nervous system, the ... SERCA2b and the ... SPCA1", with
"the ER and Golgi, the Ca2+ stores where the two pumps are localised"); Pavlikova et al. 2009 (PMID 19288187, doi
10.1007/s10571-009-9374-6, rat hippocampus after ischaemia: "IRI-induced depression of SPCA activity and lipo- and
protein oxidation in rat hippocampal membranes"); Duman, Chen and Hille 2008 (PMID 18347082, PC12
cells: "a small component of Ca2+ clearance possessing pharmacological characteristics consistent with secretory
pathway Ca2+ ATPase (SPCA), potentially residing on Golgi and/or secretory granules"). Titles only: Wootton et al.
2004 (PMID 15328051), Murin et al. 2006 (PMID 16758324, "neuronal and glial cell cultures"), Sepulveda et al. 2007
(PMID 17680983, cerebellum) and 2008 (PMID 18599310, mouse brain during postnatal development), Sepulveda et al. 2012
(PMID 22845487, "neurons and glia"). Of the three abstracts, Martin-Oliva 2024 places both pumps (the sentence
quoted above); Duman 2008 places SPCA tentatively ("potentially residing on Golgi and/or secretory granules"); and
Pavlikova 2009 places SPCA1 at the Golgi in a sentence of background, not as something it measured ("The Golgi
apparatus, which is a part of secretory pathways (SP), represents the Ca(2+) store and regulates secretion of
proteins for growth/reorganization of neuronal circuit by secretory Ca(2+)ATPases (SPCA1)"), and names no SERCA. The
five titles do not say where either pump sits, and a title could not carry that. None of the eight, as far as it was read, is a source for the pair.

### 4.8 Zatti et al. 2006 (abstract only; added by the fix pass): a Golgi-targeted probe and primary neurons in one abstract, the cell of the Golgi measurement not stated

*Presenilin mutations linked to familial Alzheimer's disease reduce endoplasmic reticulum and Golgi apparatus calcium
levels.* Cell Calcium 39(6): 539-550. PMID 16620965, doi 10.1016/j.ceca.2006.03.002. No PMC id. From Padua (Fasolato
and Pizzo), so the same group of laboratories as sections 3.1, 4.2 and 4.4. A journal article. The full text was not
reached by any permitted route (section 2), so everything below is the abstract or is second-hand and marked so.

- **Why it is here.** Two texts this pass read in full cite it, Wong 2013 in its discussion and Li 2013 in its
  section on neurodegenerative disease (4.5), and the first version of this record named it nowhere. The independent
  check found it (finding B1).
- **Cells and species, by the abstract.** "we have used different cell models: human fibroblasts from controls and
  FAD patients, cell lines (SH-SY5Y, HeLa, HEK293, MEFs) and rat primary neurons expressing a number of PS mutations".
  Its MeSH terms include "Neurons", "Golgi Apparatus", "HeLa Cells", "Rats" and "Mice".
- **Probes, by the abstract.** Cytosolic Ca2+ "either by using fura-2 or recombinant cytosolic aequorin", with the
  result "Independently of the cell model or the employed probe"; and then "Using aequorins, targeted to the
  endoplasmic reticulum or the Golgi apparatus, we here show that FAD-linked PS mutants lower the Ca(2+) content of
  intracellular stores."
- **What the abstract does not say.** In which of the cell models the Golgi-targeted aequorin was used. So the
  abstract neither supplies nor rules out a luminal Golgi Ca2+ measurement in a primary neuron.
- **What it measures.** The steady-state Ca2+ content of the stores under presenilin mutants. The abstract names no
  uptake pump and no release channel at the Golgi. So even if the Golgi probe was used in neurons, the abstract would
  give a measured Golgi store in a neuron, which is more than anything else in this record gives, and still not by
  itself the SERCA uptake MAR20213 states or the receptor-evoked release MAR20216 states.
- **Three second-hand accounts, none of which settles it.** (a) Brunello et al. 2009, the same laboratory's next
  paper (J Cell Mol Med 13(9B): 3358-3369, PMID 19382908, PMC4516491, doi 10.1111/j.1582-4934.2009.00755.x; read in
  full through Consensus's full-text tool and first-hand in Europe PMC's XML, section 2; its reference 18 is Zatti et
  al. 2006):
  "Using cytosolic and organelle-targeted Aeq, we have previously demonstrated that expression of various PSs,
  especially the PS2 variants, reduces the steady-state free Ca2+ concentration of the endoplasmic reticulum
  ([Ca2+]ER) and Golgi apparatus ([Ca2+]GA), the major intracellular Ca2+ stores of mammalian cells [18]. For those
  experiments, we used primarily HeLa cells". Its discussion names neurons for the reticulum and not for the Golgi:
  mutants "reduce the ER Ca2+ content in different model cells, including fibroblasts from FAD patients and rat
  primary neurons"; and again, of reticulum Ca2+ depletion by presenilin-1 mutants, "PS1-A246E was effective in HeLa
  cells and wt MEFs but not in SH-SY5Y cells and primary rat neurons (this work and [18])". Both times the neurons
  of Zatti 2006 are named for the reticulum or for store depletion, and neither time for the Golgi probe. Brunello
  2009 itself uses reticulum-targeted and cytosolic aequorin in HeLa, SH-SY5Y and mouse
  embryonic fibroblasts, with no Golgi probe and no neuron. (b) Wong 2013: "Similar results have been obtained by
  other groups using the same probe in different cell lines (Missiaen et al., 2001, 2004; Callewaert et al., 2003;
  Vanoevelen et al., 2004, 2005; Zatti et al., 2006)", which says "cell lines". (c) Li 2013, quoted in 4.5, which
  names no cell. "Primarily HeLa" and "cell lines" point away from a neuronal Golgi measurement, and "primarily" does
  not exclude one. That is a reading of what later papers say of this one, not of the paper.
- **Read against the pair.** Unexamined. It is the one lead for a luminal Golgi measurement in a neuron that this
  pass and its check know of and could not read. It is carried under Q4 (section 10) with its address.

## 5. The answer to the one question

**Is there a neuronal source for a Golgi calcium store with both an uptake step and a release step?**

- **For a neuron or any other central cell: no.** After two indexes were searched (PubMed and Consensus, section 9)
  the pass found no paper that measures, in a neuron, astrocyte or other brain cell, either SERCA-dependent uptake
  into the Golgi or IP3- or ryanodine-evoked release from it. **One named lead is unread and qualifies this "no":**
  Zatti et al. 2006 (section 4.8), whose abstract has a Golgi-targeted aequorin and "rat primary neurons" among its
  cell models without saying which cells carried the Golgi probe. The same laboratory's next paper says of those
  experiments "we used primarily HeLa cells", and the abstract concerns store content under presenilin mutants, not
  an uptake pump or a release channel, so it is unlikely to turn the "no" into "yes"; the full text was not reached,
  and the "no" is filed with that stated and not as a closed search. What neurons do have is **the uptake step by SPCA1**
  (Sepulveda 2009, mouse hippocampal neurons, section 4.1), and ryanodine receptors seen at the Golgi of rat
  sympathetic neurons with caffeine-evoked release looked for and not found (Cifuentes 2001, abstract, section 4.3).
- **For a human neuronal-lineage cell line: yes, from one laboratory.** In undifferentiated SH-SY5Y neuroblastoma
  cells the medial-Golgi fills by a SERCA and by SPCA1 and releases to an IP3-generating agonist (Wong 2013, full
  text, section 4.2; Greotti 2019, abstract, agrees and is the same laboratory). Ryanodine-evoked release was not
  shown there, because those cells "do not express significant amounts of RyRs".

Whether an undifferentiated neuroblastoma line counts as "a neuronal source" for question 29 (iii) is the owner's to
say (question Q1, section 10). The record does not decide it.

**The pair, gene by gene, for neurons:**

| reaction | genes | what the read supports | where it fails |
|---|---|---|---|
| MAR20213, SERCA into the Golgi | ATP2A2 | **an inference of this record across two papers, not the statement of any source read:** SERCA-dependent filling of the medial-Golgi in SH-SY5Y (Wong 2013), where no isoform is named ("the pump and the Ca2+ release channels of these Golgi regions appear to be indistinguishable from those of the ER"), joined to SERCA2b as "the major SERCA isoform in neural cells" (Sepulveda 2009, said of the antibody used on mouse N2a cells, where the stain was placed in the reticulum). Beside it, and not neuronal: SERCA2b "the principal isoform" at the cis-Golgi of keratinocytes (Li 2013, a review's sentence whose reference was not read, section 4.5); SERCA-dependent filling of the cis-Golgi and part of the trans-Golgi in HeLa (Aulestia 2015, abstract, no isoform named) | no source read names a SERCA isoform at the Golgi of a neuron or of a neuronal-lineage cell; no primary neuron; excluded from the trans-Golgi (Lissandron 2010) |
| | ATP2A1, ATP2A3 | nothing read names either at a Golgi; the Golgi pump is "indistinguishable" from the reticulum's (Wong 2013) | no source for either isoform at the Golgi in any cell |
| MAR20216, release from the Golgi | ITPR1, ITPR2, ITPR3 | IP3-evoked release from the medial-Golgi of SH-SY5Y (Wong 2013) and from the whole-Golgi probe in HeLa (Pinton 1998, abstract); the isoform is not named in anything read in full (Lin et al. 1999, J Cell Biol 145(2):279-289, PMID 10209024, doi 10.1083/jcb.145.2.279, abstract read through the PubMed connector, a paper on NRK, HeLa and CHO cells: "the IP3 receptor type 1 (IP3R-1) was distributed over the endoplasmic reticulum and codistributed with CALNUC in the Golgi") | no primary neuron; absent from the trans-Golgi, where IP3 causes uptake (Lissandron 2010) |
| | RYR2 | release from the trans- and medial-Golgi of cardiac cells (Lissandron 2010; Wong 2013); the protein at the Golgi of sympathetic neurons (Cifuentes 2001, abstract) | in those neurons release "could not be obtained"; absent in SH-SY5Y |
| | RYR1, RYR3 | nothing read | no source in any cell |

## 6. What the read supplies toward each outcome of question 29's Golgi part

The record does not choose among these.

**(iii) Leave the pair out until a neuronal source is read.** The read is done, as far as the permitted routes went.
It found **no source in a neuron or central cell** for either reaction (with one candidate, Zatti 2006, named and
unread: section 4.8), and **one laboratory's source in a human neuroblastoma line** for MAR20213 and for the IP3 half of MAR20216. So (iii) stands as written if "neuronal" means a
neuron or brain cell, and the condition in (iii) is met, thinly, if SH-SY5Y counts. What (iii) needs from the owner is
that reading (Q1). Two papers the brief names were not read in full (Pinton 1998, Van Baelen 2004); neither is
neuronal by its abstract or MeSH terms, so reading them would not change this answer, though it would let the HeLa
numbers be quoted at first hand. Zatti 2006 is the exception among the unread papers: its abstract names primary
neurons, so it is the one whose full text could change the answer for a neuron, unlikely as the later accounts of it
make that (section 4.8).

**(i) A new Golgi store pool.** What it needs is a store with a way in and a way out in the cells the graph models.
- A way in, in neurons: supplied, **by SPCA1** (section 4.1), which is the SPCA step (MAR20214 and Reactome's
  `RCT_936883`; one merged node curated by P2 on the session's reading of the owner's words of 8 December, which is
  not yet a recorded ruling: see the head of this record) and not MAR20213. A way in by SERCA: supplied only for SH-SY5Y, HeLa and other non-neuronal cells.
- A way out, in neurons: **not supplied**. The only release seen in a neuronal-lineage cell is IP3-evoked, from the
  medial-Golgi of SH-SY5Y.
- The decision 9.75 test ("a Golgi pool would be a sink with one edge"): **on neuronal evidence alone the pool is
  still a sink**, now with a sourced filling edge (SPCA1) and no sourced emptying edge. On the SH-SY5Y evidence it has
  both. Decision 9.75 is not precedent here ("Related decisions are decided one by one"); the relation is that this
  read gives the sentence 9.75 rested on a sourced answer either way.
- The sub-compartment problem (section 7) bears on (i) most: one pool fed by SPCA and SERCA and emptied by the IP3
  and ryanodine receptors is the **medial-Golgi** of Wong 2013, and misdescribes the trans-Golgi, which is the
  compartment the direct neuronal evidence (SPCA1) most securely concerns.
- A consequence for the genes: the SERCA and release-channel genes would each catalyse an endoplasmic-reticulum
  reaction and a Golgi reaction, since no source tells the Golgi proteins from the reticulum's.

**(ii) Leave them on the currency node, as the branch builds them.** By the branch's build log, as the brief reports
it (held branch E, the v2.1.1 move; no measurement was taken in this pass), the five reactions move no store, because
their participants are on the currency name list. So under (ii) the pair exists in the graph as two reaction nodes
with catalysis edges from ATP2A1-3, ITPR1-3 and RYR1-3 and with no calcium store behind them. What the read says of
that: the catalysis edges of MAR20213 would assert SERCA uptake into the Golgi for ATP2A1 and ATP2A3, for which
nothing was found in any cell, and those of MAR20216 would assert Golgi release for RYR1 and RYR3, likewise unsourced,
and for RYR2 in neurons, where the one study that looked did not see it. (ii) asserts no store, so it makes no claim
about a Golgi pool; it does carry those gene-to-reaction claims.

## 7. Can one Golgi node carry what the sources state?

Not faithfully. Three sources that resolve the organelle (Lissandron 2010 and Wong 2013 in full; Aulestia 2015 by its
abstract, from another laboratory and another probe) agree that the Golgi is not one calcium compartment:

| sub-compartment | way in | way out | resting free Ca2+ | cells |
|---|---|---|---|---|
| cis side | SERCA | IP3 receptors (Wong 2013: after brefeldin A let the medial probe move back toward the cis side, "the response to IP3 generation increased and approached that of the ER") | 150-300 uM (Aulestia 2015) | HeLa; SH-SY5Y by inference |
| medial | SERCA and SPCA1 | IP3 receptors; ryanodine receptors where the cell has them | 235 uM (SH-SY5Y) | SH-SY5Y, HeLa, BHK; the cardiac line HL1 for the ryanodine receptors |
| trans | SPCA1 alone | none to IP3 (IP3 causes uptake); ryanodine receptors where the cell has them | 130 uM (HeLa, Lissandron 2010) | HeLa; neonatal rat cardiac myocytes |

A single Golgi node with all four routes (SERCA in, SPCA in, IP3 receptors out, ryanodine receptors out), which is
what the five upstream reactions make together, matches the **medial** row. It is wrong for the trans row in two
ways that matter for a model of signalling: it lets IP3 empty a compartment that IP3 in fact fills, and it lets a SERCA
blocker empty a compartment that a SERCA blocker in fact fills faster. It is also nearly redundant for the cis row,
which behaves like the reticulum the graph already has.

**What this implies for the SPCA step (MAR20214 and `RCT_936883`; P2's, not touched here; "the merged SPCA node" only
on the session's reading of the owner's words of 8 December 2026, which `main` does not yet hold).** The neuronal evidence for Golgi uptake is
SPCA1: ATP2C1 knock-down removes about three quarters of the thapsigargin-insensitive store of hippocampal neurons,
SPCA1 sits in the somatic Golgi and proximal dendritic trunks, and it was not detected in dendritic Golgi outposts.
If the owner chooses a Golgi pool, the SPCA node is the one filling edge with direct neuronal support, and the
compartment it fills (SPCA1-only, at the trans side) is the one the sources say IP3 does not empty. So a pool filled
by the SPCA node and emptied by MAR20216's IP3 receptors would join a filling step and an emptying step that the
sources put in different sub-compartments. ATP2C2 (SPCA2) was not read; Sepulveda 2009 calls SPCA1 "the major isoform"
in neural tissue.

**Stated plainly, as the brief asks under "closest to physiology":** the read did not find "a functional Golgi calcium
store with both an uptake and a release step" in neurons. It found (a) a neuronal SPCA1-filled store with no release
shown, and (b) in a neuroblastoma line, a medial-Golgi store with SERCA and SPCA1 uptake and IP3 release. Whether (b)
is enough to make a single Golgi pool the more physiological choice, or whether a single pool asserts for the whole
organelle what holds for one part of it, is for the owner to weigh.

## 8. Licences

Each was looked for on the page the text was read from. Short quotations are used here for scholarship; no table,
figure or dataset of any of these papers enters the repository.

| source | licence or rights sentence | where read |
|---|---|---|
| Lissandron 2010 | "Freely available online through the PNAS open access option." No Creative Commons licence is named on the page | PMC page, saved `3fe4c1cbd38355d2.html`; the PubMed connector's copyright tool returns "not_available". The terms of that option in 2010 were not read (pnas.org refused the reader), so the licence beyond free availability is **unverified** |
| Pinton 1998 | none stated on the PMC page (it carries only the link "PMC Copyright notice") | PMC page, saved `a5c8da35608473d5.html`; copyright tool "not_available". **Unverified**; routes tried: PMC page, PubMed connector, the publisher's page (robots) |
| Sepulveda 2009 | "Copyright © 2009 Society for Neuroscience 0270-6474/09/2912174-09$15.00/0"; Europe PMC's record carries the licence field "cc by-nc-sa" | the article's own first page in Consensus's rendering, and the PubMed connector's copyright tool (source "pmc"); Europe PMC's record, saved `cbc58d361b008d0e.txt`. The two disagree as read (a rights line with no licence, against a licence field); the journal's own licence page was not read, so which holds for this 2009 article is **unverified** |
| Wong 2013 | "© The Author (2013). Published by Oxford University Press on behalf of Journal of Molecular Cell Biology, IBCB, SIBS, CAS. All rights reserved." | the article's first page in Consensus's rendering |
| Van Baelen 2004, Cifuentes 2001, Aulestia 2015 | none in the PubMed record or in Europe PMC's record (licence field empty); only abstracts were read | PubMed connector; copyright tool "not_available" for the two asked; Europe PMC records saved. **Unverified** |
| Greotti 2019 | Europe PMC's record carries the licence field "cc by-nc-nd"; only the abstract was read | Europe PMC's record, saved `b56f0f6f0873f8e1.txt`. The article page was not read, so the field is reported and not verified on the article |
| Li 2013 | none seen in the body text as rendered; Europe PMC's record carries the licence field "cc by-nc" | Consensus's rendering; Europe PMC's record, saved `8604863214af3672.txt`. Reported from the record, not verified on the article page |
| Zatti 2006 (added by the fix pass) | none in the PubMed record or in Europe PMC's record (licence field empty, "isOpenAccess": "N"); OpenAlex gives "oa_status": "closed"; only the abstract was read | PubMed connector, copyright tool "not_available"; Europe PMC's record, saved `fbc080c1e78e56f9.txt`; OpenAlex's record, saved `2dfab9c0b7c703aa.txt`. **Unverified** |
| Brunello 2009 (added by the fix pass) | "© 2009 The Authors Journal compilation © 2009 Foundation for Cellular and Molecular Medicine/Blackwell Publishing Ltd"; no licence type. Europe PMC's record has an empty licence field and "isOpenAccess": "Y" | PubMed connector's copyright tool (source "pmc"); Europe PMC's record, saved `eba62b9a0fa783a8.txt`; Europe PMC's XML of the article (section 2), whose `<permissions>` element holds that copyright statement and no licence element. The article page was not read, so the terms beyond the rights line are **unverified** |

**Addresses for the owner to open**, for each licence named unverified above (the routes tried are in the table; the
publisher's page is the one place left where the terms would be stated, and each of these resolves to it). No
licence here is relied on for anything entering the repository.

| source | address |
|---|---|
| Lissandron 2010 | `https://doi.org/10.1073/pnas.1004702107` (the terms of the PNAS open access option in 2010) |
| Pinton 1998 | `https://doi.org/10.1093/emboj/17.18.5298`; the PMC page is `https://pmc.ncbi.nlm.nih.gov/articles/PMC1170857/` |
| Sepulveda 2009 | `https://doi.org/10.1523/JNEUROSCI.2014-09.2009` (which of the rights line and the "cc by-nc-sa" field holds) |
| Van Baelen 2004 | `https://doi.org/10.1016/j.bbamcr.2004.08.018` |
| Cifuentes 2001 | `https://doi.org/10.1016/s0898-6568(01)00132-2` |
| Aulestia 2015 | `https://doi.org/10.1042/BJ20141358` |
| Greotti 2019 | `https://doi.org/10.1016/j.ceca.2019.02.005` (the "cc by-nc-nd" field, to be seen on the article) |
| Li 2013 | `https://doi.org/10.1159/000350471` (the "cc by-nc" field, to be seen on the article) |
| Zatti 2006 | `https://doi.org/10.1016/j.ceca.2006.03.002` |
| Brunello 2009 | `https://doi.org/10.1111/j.1582-4934.2009.00755.x` |

## 9. Searches, refusals and gaps

**Searches (8 December 2026).** PubMed, through the connector: (1) `Golgi calcium store neurons (SPCA1 OR SERCA OR
ryanodine OR "inositol trisphosphate")`, 7 results; (2) `(SPCA1 OR ATP2C1 OR "secretory pathway Ca2+-ATPase") AND
(neuron OR neurons OR neuronal OR brain)`, 43 results (see the paragraph below); (3)
`Golgi[Title/Abstract] AND (Ca2+[Title] OR calcium[Title]) AND (neurons[Title/Abstract] OR neuronal[Title/Abstract])
AND (release OR uptake) AND (dendrite OR outpost OR thapsigargin OR SERCA OR "IP3")`, 9; (4) `Golgi[Title/Abstract]
AND ryanodine[Title/Abstract] AND (neuron OR neurons OR neuronal)`, 12; (5) `(cis-Golgi OR trans-Golgi OR
medial-Golgi) AND (Ca2+[Title] OR calcium[Title]) AND (SERCA OR SPCA1) AND (IP3 OR ryanodine OR release)`, 6; (6)
`Golgi[Title] AND (Ca2+ OR calcium)[Title/Abstract] AND (hippocampal neurons OR cortical neurons OR Purkinje OR
astrocytes) AND (store OR release OR uptake OR SPCA1 OR thapsigargin)`, 4; (7) the same idea with "Golgi Ca2+",
"Golgi outposts", "Golgi satellites" or "Golgi lumen" and a neuronal word in the title, 0. Consensus, as the second
index: "Golgi apparatus calcium store in neurons: luminal Golgi Ca2+ measurement, SERCA or SPCA1 uptake, IP3 receptor
or ryanodine receptor release" (40 results) and "Golgi-targeted calcium indicator in primary neurons or astrocytes:
Golgi luminal Ca2+ release by IP3 receptor or ryanodine receptor, thapsigargin-sensitive Golgi uptake" (20 results).
Neither index returned a luminal Golgi measurement in a neuron or glial cell. Neither brought Zatti et al. 2006 to
the pass's notice either (it is not in the one Consensus listing that was saved, `P6_txt/consensus_search1.txt` in
scratch; the second Consensus listing and the PubMed listings other than search (2) were not saved): the check
found it in the texts of Wong 2013 and Li 2013, which is a measure of what these searches miss. The check ran two
further PubMed searches (its section 5: a Golgi probe word with a neuronal word, 7 results; a Golgi store or release
phrase with a neuronal word and a pump or channel word, 10 results) and read one candidate in full, Rodriguez-Garcia
et al. 2014 (Proc Natl Acad Sci U S A 111(7):2584-2589, PMID 24501126, doi 10.1073/pnas.1316539111), whose Golgi probe
was used "in a stably expressing HeLa cell line" only; that is the check's reading, repeated here and not re-read by
the fix pass. The 43 results of search (2) were
listed by title from Europe PMC's REST search (one request for the 43 PMIDs, saved in the pages folder as the
`resultType=lite` record): all 43 were read as titles, 4 of them also as abstracts or in full (Sepulveda 2009 in full; Martin-Oliva 2024,
Pavlikova 2009 and Duman 2008 as abstracts; the first version of this record said 6, and its log names only these
four). Every one that concerns the Golgi
concerns SPCA1 (its distribution in brain, its knock-down, manganese, ischaemia); none by its title concerns SERCA
uptake into, or IP3- or ryanodine-evoked release from, the Golgi of a neuron. A title is not a full text, which is the
limit on the word "no" in section 5.

**Refusals, respected.** pnas.org (HTTP 403); sciencedirect.com (HTTP 403, for Van Baelen 2004 and again at 03:57 UTC
for Zatti 2006); hal.science, for its record of Zatti 2006 (robots); link.springer.com, reached from
embopress.org (robots); europepmc.org article and render addresses (robots), and its page documenting the REST
service, `https://europepmc.org/RestfulWebService` (robots, 07:16 UTC, asked by the second fix pass); PMC's PDF for PMC1170857 and its article
pages for PMC6666140 and PMC3038049 (a check that the visitor is human; PMC had served two article pages two minutes
earlier). None was read through a cache or mirror.

**Transient answers, retried, not refusals.** Europe PMC's REST service on `www.ebi.ac.uk`. Its search endpoint
timed out for some of the record look-ups; each was requested again on the same host after a wait, and all nine
record look-ups of the first version answered in the end (section 11), as did the two the check and the fix pass
added. Its `fullTextXML` endpoint did **not** answer: HTTP 500 for PMC2889052 (02:37 UTC; not needed further, since
Lissandron 2010 was read on its PMC page) and for PMC1170857 seven times (02:37 with PMC2889052, and once more at a time the first pass did
not log; 03:38 by the check; 03:58 and 04:00 by the first fix pass; 06:54:36 by the recheck; 07:15:38 by the second
fix pass, whose request at 07:13:33 had timed out). The first two versions of this record gave the first two as
"02:39 twice", which the first pass's log does not bear out. Under the owner's ruling of 6 December 2026 a 500 is
not a refusal, so **that retry stays owed**: the same address on the same host,
`https://www.ebi.ac.uk/europepmc/webservices/rest/PMC1170857/fullTextXML`, and until it answers Pinton 1998's full
text is not a closed search.

**But a later retry should not be expected to answer** (recheck finding m2). The failures look specific to the
article and not to a busy service. The same endpoint answered HTTP 200 for PMC4516491 (Brunello 2009) at 06:55:19
UTC, forty seconds after a 500 for PMC1170857, and again at 07:14:39 UTC, between the time-out and the 500 just
listed; the recheck also met a 500 for a third article, PMC3932923, at 06:56:05. In Europe PMC's saved records the
two articles of this record that answered 500 (PMC1170857 and PMC2889052) have "isOpenAccess": "N", and PMC4516491
has "Y". So the service was up each time, and the pattern fits an endpoint that serves full-text XML for the
open-access subset and fails for the rest. That is an inference from three articles (the open-access status of
PMC3932923 was not recorded), not the service's own statement: its documentation page is closed to the reader by
the site's robots file (above). The PMC page also offers Pinton 1998 only as a scanned PDF, so the service may hold
no text for it at all; it has not said so. Whether to go on retrying, or to treat this route as one that will not
answer, is the owner's to say (Q4).

**Not read, named so that nothing rests on them unseen.** Pinton 1998 beyond its abstract; Van Baelen 2004 beyond
its abstract; the correction to Lissandron 2010 (PNAS 108(11):4512); Wong 2013's supplement; Cifuentes 2001, Greotti
2019 and Aulestia 2015 beyond their abstracts; the Leuven primary papers (Van Baelen 2003, Missiaen 2004, Vanoevelen
2004 and 2005; identifiers in section 3.3); Vandecaetsbeek et al. 2011 (the Leuven group's later review); the Pizzo
et al. paper Li 2013 cites as its reference 78 and dates 2010, and the Pizzo et al. 2011 that Wong 2013 cites; **Zatti
et al. 2006 beyond its abstract** (section 4.8; the one item on this list whose abstract names neurons); Lin et al.
1999 (PMID 10209024, doi 10.1083/jcb.145.2.279) and Surroca and Wolff 2000 (J Membr Biol 177(3):243-249, PMID
11014862, doi 10.1007/s002320010008) beyond their abstracts, which the fix pass read through the PubMed connector
(the first version had seen them in a Consensus listing that was not saved): in Surroca and Wolff's rat-liver Golgi
vesicles IP3 released Ca2+ and "none of the ryanodine receptor agonists tested (cyclic ADP-ribose, caffeine and
ryanodine) significantly induced Ca(2+) release from GA fraction vesicles in the presence of thapsigargin"; the
supplement of Brunello 2009, if it has one; the reference list of Li 2013.

**Text addressed to an AI assistant.** The Consensus and PubMed connectors append instructions to their results (how
to cite, a notice to attribute PubMed and give DOIs). They are the connectors' terms, are followed for attribution,
and changed nothing in the reading. No article page carried such text.

## 10. Questions for the owner

- **Q1. Does an undifferentiated human neuroblastoma line (SH-SY5Y) count as the "neuronal source" of option (iii)?**
  If yes, the condition of (iii) is met for MAR20213 and for the IP3-receptor genes of MAR20216, on one laboratory's
  work (Wong 2013; Greotti 2019). If no, the read found no neuronal source and (iii) keeps the pair out.
- **Q2. If the pair is kept in any form, are its gene lists to be narrowed to what a source supports?** No source
  read names a SERCA isoform at the Golgi of a neuron or neuronal-lineage cell. **ATP2A2 for MAR20213 is this
  record's inference** (SERCA-dependent filling in SH-SY5Y, isoform unnamed, joined to SERCA2b being the major neural
  isoform; section 5's table), so options (b) and (c) below rest on that inference for the SERCA side, and the owner
  may not accept it. For MAR20216 the read supports ITPR (isoform unnamed) plus, in cardiac cells only, RYR2. It
  found nothing for ATP2A1, ATP2A3, RYR1 or RYR3 at a Golgi. Options: (a) upstream's lists as they come; (b) ATP2A2 alone
  for MAR20213 and ITPR1-3 alone for MAR20216; (c) as (b) with RYR2 kept on MAR20216. Each is a corrections-table row
  for the owner to rule, and none is proposed here as the choice.
- **Q3. If a Golgi pool is chosen (option i), which sub-compartment does the one node stand for?** The sources
  support a medial-like node (SERCA and SPCA in, IP3 receptors out) or a trans-like node (SPCA in, nothing out in
  cells without abundant ryanodine receptors, which is 9.75's one-edge sink with its edge now sourced in neurons).
  They do not support one node that is both.
- **Q4. Is the unread material wanted before the ruling?** Three papers need the owner to open them, or a library
  copy. **Zatti et al. 2006** (`https://doi.org/10.1016/j.ceca.2006.03.002`; Cell Calcium 39(6):539-550) is the one
  that bears on section 5's answer: what to look for in it is which cells carried the Golgi-targeted aequorin (its
  methods and the Golgi figure), and whether any was a rat primary neuron. If none was, section 5's "no" stands with
  nothing named and unread against it; if one was, the record needs a further section before the ruling. Pinton
  1998 and Van Baelen 2004 (`https://pmc.ncbi.nlm.nih.gov/articles/PMC1170857/pdf/005298.pdf` and
  `https://doi.org/10.1016/j.bbamcr.2004.08.018`) are not neuronal by their abstracts, so they bear on the HeLa
  numbers and not on the answer in section 5; for Pinton 1998 a retry of Europe PMC's service is also owed
  (section 9). **That retry may never answer**: the service failed seven times for this article on 8 December while
  serving an open-access article in between, which fits an endpoint that serves only open-access full texts (an
  inference; its documentation could not be read). Under the ruling of 6 December 2026 a 500 is still not a refusal,
  so the record carries the retry as owed; whether sessions go on retrying it, or the owner opens the scanned PDF
  instead, is the owner's choice.

## 11. Bibliography entries and what confirms them

Eleven entries are drafted in `golgi_calcium_pair_2026-12-08_bib_drafts.bib`, by the convention of commit `8ad304c`:
`lissandron2010unique`, `pinton1998golgi`, `vanbaelen2004pumps`, `sepulveda2009silencing`, `wong2013heterogeneity`,
`cifuentes2001ryanodine`, `greotti2019familial`, `aulestia2015differential`, `li2013golgi`, and two added by the fix
pass, `zatti2006presenilin` and `brunello2009presenilin`. The other papers this record names with identifiers (the
four Leuven papers of 3.3, Lin 1999, Surroca and Wolff 2000, Rodriguez-Garcia 2014) have no drafted entry: nothing
here rests on them, and an entry is for the session to ask for if one is wanted. None is in
`docs/references.bib` yet (searched for each first author on 8 December 2026 in the worktree: no entry). The session
files them after its check.

Every field was read from the paper's PubMed record through the PubMed connector and agrees with Europe PMC's record
(author list, journal, year, volume, issue, pages), read on 8 December 2026 from the REST search service on
`www.ebi.ac.uk` with `experiments/read_public_page.py` and saved in the pages folder:

| entry | PMID | Europe PMC record saved as | held as |
|---|---|---|---|
| `lissandron2010unique` | 20439740 | `b57226357585fe09.txt` | full text (PMC page saved) |
| `pinton1998golgi` | 9736609 | `e0b65cdaff536aad.txt` | abstract only |
| `vanbaelen2004pumps` | 15590060 | `f8028fc39aa680ec.txt` | abstract only |
| `sepulveda2009silencing` | 19793975 | `cbc58d361b008d0e.txt` | full text, Consensus's rendering, no saved page |
| `wong2013heterogeneity` | 23918284 | `ea365c3cb2fcf294.txt` | full text less the supplement, Consensus's rendering, no saved page |
| `cifuentes2001ryanodine` | 11369517 | `c811c4fafded1092.txt` | abstract only |
| `greotti2019familial` | 30822648 | `b56f0f6f0873f8e1.txt` | abstract only |
| `aulestia2015differential` | 25511127 | `5d4a6214b9097640.txt` | abstract only |
| `li2013golgi` | 23796968 | `8604863214af3672.txt` | body text, Consensus's rendering, no saved page |
| `zatti2006presenilin` | 16620965 | `fbc080c1e78e56f9.txt` (saved by the check) | abstract only |
| `brunello2009presenilin` | 19382908 | `eba62b9a0fa783a8.txt` | full text: Consensus's rendering, and Europe PMC's XML first-hand (address and SHA-256 in section 2; the copy is in scratch, not in the pages folder) |

All eleven are journal articles in peer-reviewed journals; none is a preprint, so the preprint rule does not arise.

**A note on the quotations.** Quotations from Lissandron 2010 are from the saved PMC page. Quotations from Sepulveda
2009, Wong 2013 and Li 2013 are from Consensus's renderings, which break superscripts and run some words together
("Ca 2 +", "thecytosoltotheGolgilumen"); the spacing is normalised here and nothing else is changed. Because those
three have no saved page, the session's check of them has to go back to the same tool or to the journals. Ion
charges are written without superscripts throughout ("Ca2+").

**What stands behind the unsaved texts (check finding M12; a limit that remains).** The independent check re-read
Sepulveda 2009, Wong 2013 and Li 2013 through the same tool, by DOI, and found every quotation (38,336; 48,119; the
first 39,505 of 87,372 characters). The fix pass re-read Wong 2013 and Li 2013 the same way for the corrections of
sections 4.2, 4.5, 5 and 7, and read Brunello 2009 (55,856 characters) for section 4.8; it did not re-read Sepulveda
2009, about which no claim was changed. The second fix pass re-read Wong 2013 and Brunello 2009 through the tool
again (48,119 and 55,856 characters) for the corrections of sections 2, 4.2 and 4.8. None of the four Consensus
renderings is saved: Wong 2013 is "All rights reserved" and the others' terms are unverified (section 8), so a copy
of the whole text was not put in the repository.

**For Brunello 2009 the limit is lifted** (recheck finding m3). Its full text is available first-hand from Europe
PMC's REST service, at the address and SHA-256 given in section 2, so its quotations no longer rest on a Consensus
rendering: the three sentences quoted in section 4.8 (a) and reference 18 (Zatti et al. 2006, PMID 16620965) are in
that XML, where the word "Golgi" occurs twice only, in the first quoted sentence and in reference 18's title. The
copy itself is in scratch and not in the pages folder, for the reason section 2 gives; that choice is the
session's. **For Sepulveda 2009, Wong 2013 and Li 2013 the limit remains**: a later reader cannot open their
quotations from the repository and has to go to the tool by DOI or to the journal. Sepulveda 2009 (PMC6666140) has
"isOpenAccess": "N" in its saved Europe PMC record, so the route that served Brunello 2009 is unlikely to serve it;
it was not asked.

## 12. Relation to other decisions (recorded so they read together; none is re-ruled)

- **Decision 9.75** left the Golgi out of `ORGANELLE_CALCIUM_STORES` because "a Golgi pool would be a sink with one
  edge". This read gives that sentence its sources: in neurons the one edge (SPCA1 uptake) is now sourced and a second
  edge is not; in a neuroblastoma line both are. It is not precedent for the pair.
- **The three shared steps (P2's; not ruled on `main`).** The owner, 8 December 2026: "I don't mean have two nodes in
  the graph. I meant have one node based on the two sources obviously." The words are in the session's notes (scratch
  `questions1207/owner_answers_1208.md`, D3) and not yet in `docs/open_decisions.md` on `main` at `5a6cd996`, where
  row 9.151 lists the five calcium-store reactions as not ruled. The session reads them as one merged reaction node
  per shared step, curated by P2; that is the session's reading until the row is recorded. If it is recorded so, the
  merged SPCA node is the neuronal filling edge of any Golgi pool (section 7), and the merged SERCA and release nodes
  concern the endoplasmic reticulum; this read adds only that the sources do not tell the Golgi's SERCA and release
  channels from the reticulum's.
- **The record of 4 December 2026** said the papers behind the pair were "HeLa and cardiac-myocyte work read as
  abstracts, with a sub-compartment split ... one Golgi node cannot carry, and nothing neuron-specific was read". After
  this read: the split is confirmed in full text and by a second laboratory's abstract; the SERCA uptake and IP3
  release sit on the cis and medial side and the SPCA1-only, IP3-insensitive behaviour on the trans side; one
  neuronal-lineage line and one primary-neuron study have been read, and they support, respectively, the medial
  picture and SPCA1 uptake.

## 13. Corrections made after the independent check (8 December 2026)

The check is `golgi_calcium_pair_2026-12-08.check.md`. Each of its findings was checked again against the source by
a fix pass on Fable 5.2, and every one held; none was shown wrong, so the check report is unchanged. The record had
not been filed, so the text was corrected in place. The first version is kept in scratch as
`fable_queue_1208/P6_check_work/record_before_fix.md`.

| finding | what was wrong | what was done | source re-read |
|---|---|---|---|
| B1 (blocking) | Zatti et al. 2006, cited by Wong 2013 and Li 2013, has a Golgi-targeted aequorin and "rat primary neurons" in one abstract and was named nowhere | New section 4.8 with the abstract, what it does not say, and three second-hand accounts; added to sections 2, 4.5, 5, 6, 8, 9, 10 (Q4, with its address) and 11. Full text sought by six routes and not reached; it is carried as unread, and section 5's "no" says so | PubMed record; Europe PMC and OpenAlex records (saved); Wong 2013 and Li 2013 (Consensus); Brunello 2009 in full (Consensus), which says of those experiments "we used primarily HeLa cells" |
| M1 | "Every one is HeLa" (3.3) was wrong for Vanoevelen 2004 | Its five cell types named from the abstract; conclusion unchanged | PubMed records of the four Leuven papers |
| M2 | ATP2A2 for MAR20213 was not marked as an inference | Marked in section 5's table and in Q2; Li 2013's keratinocyte SERCA2b sentence recorded in 4.5 | Wong 2013 and Li 2013 (Consensus); Sepulveda 2009 not re-read, no claim about it changed |
| M3, M4 | "by more than half" for the uptake rate; the caffeine quotation closed early | The numbers given (rate halved; plateau 19 against 42); the quotation completed | saved `3fe4c1cbd38355d2.html` |
| M5 | "HL-1 (a mouse atrial cell line)"; 130 uM "of the same cells" | The paper's own words for HL1; the 130 uM attributed to Lissandron 2010's HeLa cells (4.2 and the table of section 7) | Wong 2013 (Consensus) |
| M6 | "approached that of the ER" placed under "way in" | Moved to the "way out" column with its context (section 7) | Wong 2013 (Consensus) |
| M7 | "(after Pizzo et al. 2011)" | Given as Li's text has it: "In 2010, Pizzo et al. [78]", reference list unread (4.5, 9) | Li 2013 (Consensus) |
| M8 | A claim about eight papers of which five were titles; "6 of them" where four are named | 4.7 says what each abstract says and that titles carry nothing; "6" corrected to 4 (the four are among the 43 saved results; the log names no others) | saved `9204f588636f4f48.txt`; the progress log |
| M9 | Lin 1999, Surroca and Wolff 2000 and the Leuven papers without identifiers | Identifiers added (3.3, 5, 9); the two abstracts read and quoted | PubMed records |
| M10 | No address for the owner beside licences named unverified | A table of addresses under section 8 | none (form) |
| M11 | Europe PMC's HTTP 500 listed as a route that did not answer; "all nine answered" ambiguous | Carried as a retry owed, with the five times asked and the address (2, 9, Q4); the sentence about the nine record look-ups made exact | two further requests with the reader (03:58 and 04:00 UTC), both HTTP 500 |
| M12 | Three full texts have no saved copy | Stated in section 11 with what was re-read and why no copy is kept. **Not resolved**: the quotations still cannot be opened from the repository | Wong 2013 and Li 2013 re-read (Consensus) |

### Corrections after the check (8 December 2026): second round, after the recheck

The recheck is `golgi_calcium_pair_2026-12-08.recheck.md` (round 1: one blocking finding, R1, and eight minor ones,
m1 to m8). Each was checked again against its source by a second fix pass on Fable 5.2 (log:
`golgi_calcium_pair_2026-12-08.fix.progress.md`), and every one held; none is disputed, so the recheck report is
unchanged. The record was still unfiled, so the text was corrected in place. The version before this round is kept
in scratch as `fable_queue_1208/P6_round2_prefix/`.

| finding | what was wrong | what was done | source re-read |
|---|---|---|---|
| R1 (blocking) | The record said the three shared steps "were ruled on 8 December 2026" and called the SPCA node "merged" as if ruled, without the owner's words, where they are recorded, or that `main` does not hold them | The owner's words quoted with their date; stated that they are in the session's notes and not in `docs/open_decisions.md` on `main` at `5a6cd996`, where 9.151 lists the five reactions as not ruled; "one merged node per step, curated by P2" marked as the session's reading until the row is recorded. Done at the head of the record, in section 6 (i), in section 7 and in section 12 | `origin/main` fetched (`5a6cd9966d91f3fb202720da7bab503c4a5a81ef`, committed 2026-12-08T04:07:33Z): row 9.151 as quoted, and neither of the owner's two sentences anywhere in the file; scratch `questions1207/owner_answers_1208.md`, D3; the brief's box |
| m1 | 4.7 said Pavlikova 2009's abstract does not say where either pump sits, hedged "as quoted here" with no quotation | The abstract's Golgi sentence quoted and described as background, not a measurement; its measured result quoted; DOI added | PubMed record 19288187 (PubMed connector) |
| m2 | The Europe PMC HTTP 500 for PMC1170857 carried as a retry owed "on a later day", with nothing to say it looks specific to the article | The observation added to sections 2, 9 and Q4, with the control request and the open-access flags; the retry stays owed; whether to go on retrying put to the owner in Q4 | Reader requests at 07:13:33Z (time-out) and 07:15:38Z (HTTP 500) for PMC1170857 and at 07:14:39Z (HTTP 200) for PMC4516491; the saved Europe PMC records; `https://europepmc.org/RestfulWebService` asked at 07:16:52Z and closed by robots, respected |
| m3 | Brunello 2009's quotations rested on an unsaved Consensus rendering though a first-hand copy can be had | The Europe PMC XML named with its address, size and SHA-256 in sections 2, 4.8, 8 and 11; M12 closed for this paper. The copy is left in scratch and not put in the pages folder (terms unverified); that choice is the session's | The XML, fetched again (same 109,710 bytes and SHA-256 as the recheck's copy): the three quoted sentences, reference 18, "Golgi" twice, `<permissions>` |
| m4 | "the whole paper with its reference list" for Consensus's rendering of Brunello 2009 | Section 2 says the rendering's list runs from the tail of reference 6 to reference 46; the XML holds all 46 | Brunello 2009 through Consensus (both parts); the XML (46 `<ref>` elements) |
| m5 | Brunello's second mention of neurons not carried | Quoted in 4.8 (a), with what it is said of | Brunello 2009, Consensus and the XML |
| m6 | "02:39 twice" for the first two HTTP 500 answers | Given as the first pass's log has them: 02:37 (with PMC2889052), and once more with no time logged (sections 2 and 9) | `P6_golgi_calcium_pair.progress.md`, steps 2 and 4; the first fix pass's log, where "02:39" first appears |
| m7 | "the paper gives neither its species nor its chamber of origin" (HL1) | "the main text gives neither ..., and the supplement was not read" (4.2) | Wong 2013 through Consensus (both parts, 48,119 characters): "a stable cardiac cell line, HL1", "HL1 cells were grown in Claycomb medium", no species or chamber |
| m8 | Journal names abbreviated in the eleven drafted entries | Full titles written in the drafts, in the form `docs/references.bib` on `origin/main` already uses for the same journals; "HL-1" in the draft note of `wong2013heterogeneity` made "HL1", the paper's spelling; the draft note of `brunello2009presenilin` names the XML | PubMed records of the eleven (PubMed connector) and the saved Europe PMC records, which agree on every full title; `docs/references.bib` on `origin/main` |

**Still open after both fixes:** the owner's words of 8 December on the three shared steps are not yet recorded in
`docs/open_decisions.md` (the session's to do, after the owner confirms the reading); Zatti 2006 in full (Q4); the
Europe PMC retry for Pinton 1998, which is owed and may never answer (section 9, Q4); the licences named unverified
(section 8); the unsaved renderings of Sepulveda 2009, Wong 2013 and Li 2013 (M12); whether the first-hand XML of
Brunello 2009 is copied into the pages folder (the session's).
