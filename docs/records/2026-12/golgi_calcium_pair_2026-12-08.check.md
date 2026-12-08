# Independent check of `golgi_calcium_pair_2026-12-08.md` (8 December 2026)

Checker: a separate pass on Fable 5.2 (`claude-fable-5-2`, the model the system prompt states; no fallback during the
work). Checked: the record, its bibliography drafts (`golgi_calcium_pair_2026-12-08_bib_drafts.bib`), its saved pages
(`golgi_calcium_pair_2026-12-08_pages/`), its progress log and its brief (scratch `fable_queue_1208/`). Progress log of
this check: scratch `fable_queue_1208/P6_golgi_calcium_pair.check.progress.md`; the two pages this check saved are in
scratch `fable_queue_1208/P6_check_pages/`. Nothing but this report and that log was written; the record was not
edited.

**Verdict: fix.** The record's readings are faithful: every quotation was found where the record says it is, the
identifiers and bibliography fields are right, the owner's rulings are carried correctly, nothing is ruled, and every
section the brief asks for is there. One finding is blocking and can be fixed in the record with a paragraph (B1); the
rest are minor corrections of wording or fact.

## 1. Blocking

**B1. A candidate neuronal source is visible in two texts the pass read in full and is not named in the record.**
Zatti et al. 2006, *Presenilin mutations linked to familial Alzheimer's disease reduce endoplasmic reticulum and Golgi
apparatus calcium levels*, Cell Calcium 39(6):539-550, PMID 16620965, doi 10.1016/j.ceca.2006.03.002 (Padua; a journal
article). Its abstract (PubMed connector, and Europe PMC's record saved by this check as
`P6_check_pages/fbc080c1e78e56f9.txt`): "we have used different cell models: human fibroblasts from controls and FAD
patients, cell lines (SH-SY5Y, HeLa, HEK293, MEFs) and rat primary neurons", and "Using aequorins, targeted to the
endoplasmic reticulum or the Golgi apparatus, we here show that FAD-linked PS mutants lower the Ca(2+) content of
intracellular stores." Its MeSH terms include "Neurons" and "Golgi Apparatus". The abstract does not say in which of
the cell models the Golgi-targeted aequorin was used, so it neither supplies nor rules out a luminal Golgi measurement
in a neuron.

- Wong 2013 cites it in the discussion the record read ("Similar results have been obtained by other groups using the
  same probe in different cell lines (... Zatti et al., 2006)").
- Li 2013 cites it in the body the record read, in its section on neurodegenerative disease: "Using aequorins, either
  targeted to the ER or the GA, the familial AD-linked PS mutants were found to lower the Ca2+ content of intracellular
  stores" [its reference 100]. The record's list of "the neuronal work it names" (section 4.5) omits this item.
- The record's section 5 answers "no" for a neuron, section 9 says "Neither index returned a luminal Golgi measurement
  in a neuron or glial cell", and section 9's list of what was not read is offered "so that nothing rests on them
  unseen". This paper is on neither list.

The full text was not reached by this check (Consensus: not open access, no text held; no PMC id). What the fix needs:
name the paper in sections 4 and 9 with its abstract's two sentences, say that the cell model of its Golgi measurement
is not stated in the abstract, and either read the full text or carry it as unread under Q4 with its address
(`https://doi.org/10.1016/j.ceca.2006.03.002`). It measures store content under presenilin mutants, not SERCA uptake
or receptor-evoked release as such, so it is unlikely to turn section 5's "no" into "yes"; but the "no" should not be
filed while a paper with "rat primary neurons" and a Golgi-targeted probe in one abstract stands unexamined.

Two further searches of this check found nothing else (section 5 below).

## 2. Minor findings

- **M1. Section 3.3, "Every one is HeLa by its title or abstract" is wrong for Vanoevelen et al. 2004** (Cell Calcium
  35(2):115-121, PMID 14706285). Its abstract: "cells of different origin (HeLa, keratinocytes, 16HBE14o-, COS-1,
  A7r5)". None is neuronal, so the paragraph's conclusion stands; the sentence should name the cells.
- **M2. ATP2A2 for MAR20213 is an inference across two papers and is not marked as one.** Section 5's table and Q2
  ("The read supports ATP2A2 for MAR20213") join Sepulveda 2009's "the major SERCA isoform in neural cells" (mouse N2a
  cells, the antibody stain placed in the reticulum) to Wong 2013's SERCA-dependent filling in SH-SY5Y, where no
  isoform is named ("indistinguishable from those of the ER"). No source read names a SERCA isoform at the Golgi of a
  neuronal-lineage cell. The record marks the like inference for HeLa in 3.2 ("my inference") and should do the same
  here, since Q2's options (b) and (c) rest on it. Li 2013's body, which the record read, has the one isoform
  statement seen: SERCAs "located on the cis-Golgi compartment close to the ER, and SERCA2b is the principal isoform in
  this organelle [17]" (keratinocytes; its reference list was not read).
- **M3. Section 3.1, "RNA interference against SPCA1 cut uptake rate and plateau by more than half".** The page gives
  the rate as 0.42 against 0.21 per second (exactly half) and the plateau as 42 against 19 (55%).
- **M4. Section 3.1, the caffeine quotation is closed early.** The page reads "(~65% of the [Ca2+]g reduction obtained
  by ionomycin and EGTA addition; Fig.4A)"; the record closes the bracket after "addition" inside the quotation marks.
- **M5. Section 4.2, two details not in Wong 2013.** "HL-1 (a mouse atrial cell line)": the paper says "a stable
  cardiac cell line, HL1" and "a cardiomyocyte cell line"; the species and chamber are the record's addition. And
  "against 130 uM in the trans-Golgi and 425 uM in the endoplasmic reticulum of the same cells": the 425 uM is SH-SY5Y,
  the 130 uM is Lissandron 2010's HeLa value, which Wong cites without the number.
- **M6. Section 7 table, cis row.** Wong's words "approached that of the ER" describe the response to IP3 generation
  after brefeldin A; the table puts them in the "way in" column beside SERCA.
- **M7. Section 4.5, "(after Pizzo et al. 2011)".** Li 2013's text reads "In 2010, Pizzo et al. [78]"; the record says
  it did not read the reference list, so the year is not from the source.
- **M8. Section 4.7, "Each puts SERCA in the reticulum and SPCA1 in the Golgi where it says anything".** Five of the
  eight were seen as titles only; a title does not carry that. And section 9's "6 of them also as abstracts or in
  full" names only four (Sepulveda 2009 in full; Martin-Oliva 2024, Pavlikova 2009 and Duman 2008 as abstracts); the
  log does not say which the other two were.
- **M9. Lin et al. 1999 and Surroca and Wolff 2000 are cited without identifiers and from a listing that was not
  saved.** They are not in the saved Consensus listing (`P6_txt/consensus_search1.txt`, the first search); the second
  Consensus search was not saved. Both check out on PubMed: Lin et al. 1999, J Cell Biol 145(2):279-289, PMID 10209024,
  doi 10.1083/jcb.145.2.279 ("the IP3 receptor type 1 (IP3R-1) was distributed over the endoplasmic reticulum and
  codistributed with CALNUC in the Golgi"; NRK, HeLa and CHO cells); Surroca and Wolff 2000, J Membr Biol
  177(3):243-249, PMID 11014862, doi 10.1007/s002320010008 (rat liver Golgi vesicles; IP3 released, "none of the
  ryanodine receptor agonists tested ... significantly induced Ca(2+) release"). The record should carry the
  identifiers. The Leuven papers of 3.3 likewise have journal, volume and page but no PMID.
- **M10. Licences named unverified carry no address for the owner to open.** CLAUDE.md, "A licence is verified": when
  every route is closed, "give the address for the owner to open". Section 8 lists the routes tried for Lissandron
  2010, Pinton 1998, Sepulveda 2009 and the abstract-only papers and gives no address. No licence is relied on for
  anything entering the repository (short quotations only), so this is a matter of form.
- **M11. Europe PMC's `fullTextXML` for PMC1170857 is still a transient answer, not a closed route.** This check
  requested it again with `experiments/read_public_page.py` at 03:38 UTC: HTTP 500 a third time. Section 2 lists it
  under "routes that did not"; by the 6 December ruling a 500 is retried, so the record should carry it as a retry
  owed rather than as one of the routes that closes Pinton 1998. (A scan may have no XML at all; the service has not
  said so.) Section 9's sentence "each was requested again ... and all nine answered in the end" reads as if the two
  `fullTextXML` requests were among those that answered; they were not.
- **M12. Three full texts have no saved copy.** The record says so (section 11). Sepulveda 2009, Wong 2013 and Li 2013
  were re-read by this check through the same Consensus tool and every quotation was found, but the provenance of
  those quotations is a tool's rendering that a later reader cannot open from the repository.

## 3. Quotations: what was opened and what was found

| source | what this check opened | result |
|---|---|---|
| Lissandron 2010 | saved `3fe4c1cbd38355d2.html` (SHA-256 as the record gives it) | all 17 quoted strings present, the correction notice and the open-access line among them; references 2, 3, 5, 34 and 39 are the papers the record names; numbers (1.07 and 0.42 per second, n = 9; 93% and 34%; pH 6.74; 130 uM; ~30%) present. M3 and M4 above |
| Pinton 1998 | saved `a5c8da35608473d5.html` | the four abstract quotations and "The Full Text of this article is available as a PDF" present; no licence text beyond "PMC Copyright notice" |
| Van Baelen 2004 | saved Europe PMC record `f8028fc39aa680ec.txt` | both abstract quotations present; MeSH has no cell type |
| Sepulveda 2009 | Consensus full-text tool by DOI, 38,336 characters (the length the record gives) | every quotation of 4.1 present, with the numbers 0.082, 0.022, 76% and 65%; the record's limits on the method (ionophore only; "presumably mainly Golgi-derived") are the paper's |
| Wong 2013 | Consensus full-text tool by DOI, 48,119 characters in two parts | every quotation of 4.2 and of the section 7 summary present, with -40 +/- 3.4% (n = 21), -10% (n = 14), ~230 to 70 uM, 25%, 235 +/- 30 uM (n = 24), pH 7.05, 425 uM; the abstract agrees ("activation of IP3 or ryanodine receptors causes Ca(2+) release"). M5 and M6 above |
| Cifuentes 2001 | saved Europe PMC record `c811c4fafded1092.txt` | all four abstract quotations present; MeSH "Superior Cervical Ganglion" |
| Greotti 2019 | saved Europe PMC record `b56f0f6f0873f8e1.txt` | both quotations present |
| Aulestia 2015 | saved Europe PMC record `5d4a6214b9097640.txt` | all quotations present; MeSH "Hela Cells" |
| Li 2013 | Consensus full-text tool by DOI, first 39,505 of 87,372 characters | the quotations of 3.3 and 4.5 present ("the medial-Golgi with SERCA and SPCA1 but not with IP3Rs"; 50-85%; about 70%; 67%; the motoneuron sentence). M7 and B1 above |
| Martin-Oliva 2024, Pavlikova 2009, Duman 2008 | PubMed connector records for PMIDs 37884226, 19288187, 18347082 | the three abstract quotations of 4.7 present |
| the record of 4 December | `human_gem_v2_1_1_adjudication_2026-12-04.md`, lines 141-143 and 152-153 | both quoted sentences present |
| decision 9.75's reason | `mechanistic_pathway_learning/graph/reactome_import.py`, line 189 | "a Golgi pool would be a sink with one edge" present; `ORGANELLE_CALCIUM_STORES` holds r, m, i and l only |
| the owner | scratch `questions1207/owner_answers_1208.md`, D3 | "I don't mean have two nodes in the graph. I meant have one node based on the two sources obviously." and "idk what to do about the golgi pair" present, and carried as the brief carries them |

No quotation in the record was not found.

## 4. Identifiers, bibliography, peer review, licences

- **Identifiers.** PMID, DOI and PMC id of all nine drafted entries were read from the PubMed connector and from the
  saved Europe PMC records; all agree with the record (Wong 2013, Van Baelen 2004, Cifuentes 2001, Greotti 2019,
  Aulestia 2015 and Li 2013 have no PMC id, as the record says).
- **Bibliography drafts.** Nine entries; author lists, journal, year, volume, issue and pages agree with PubMed and
  Europe PMC field by field; Greotti 2019 has no issue number in either. None of the nine is in `docs/references.bib`.
  Each note says what is held, as the convention of commit `8ad304c` asks.
- **Peer review.** All nine are journal articles (PubMed publication types "Journal Article", two of them "Review");
  no preprint is cited, so the 18-month rule does not arise.
- **Licences.** The quoted lines were found: "Freely available online through the PNAS open access option." on the
  saved PMC page; "Copyright (c) 2009 Society for Neuroscience 0270-6474/09/2912174-09$15.00/0" and the Oxford
  University Press line in the Consensus renderings; the Europe PMC licence fields "cc by-nc-sa" (19793975), "cc
  by-nc-nd" (30822648) and "cc by-nc" (23796968) in the saved records, the other six fields empty. The record names
  the unverified ones as unverified. M10 above.
- **Second sources.** The sub-compartment split rests on two laboratories (Padua in full text; Valladolid by
  abstract) and the record says the second is an abstract. SERCA uptake and IP3 release in a neuronal-lineage line
  rest on one laboratory, and the record says so (Greotti 2019 is marked not independent). SPCA1 uptake in neurons
  rests on one full text (Sepulveda 2009) with titles and abstracts beside it, marked so. The Pinton 1998 against
  Lissandron 2010 disagreement, the Li 2013 against Wong 2013 disagreement and the Aulestia 2015 against Lissandron
  2010 disagreement on caffeine in HeLa cells are recorded and not settled.

## 5. Counts and searches rerun

- The record's PubMed search (2) was rerun through the connector: 43 results, the same 43 PMIDs as the saved
  `9204f588636f4f48.txt` (hit count 43, 43 rows). The record's description of them holds: those that concern the
  Golgi concern SPCA1.
- Two searches of this check for a luminal Golgi measurement in a neuron or glial cell, PubMed connector, 8 December
  2026: (a) `Golgi[Title/Abstract] AND (aequorin OR cameleon OR "Go-D1cpv" OR GCaMP OR "Ca2+ indicator" OR "calcium
  indicator") AND (neuron OR neurons OR neuronal OR astrocyte OR astrocytes)`, 7 results; (b) `Golgi[Title/Abstract]
  AND ("Ca2+ store" OR "calcium store" OR "Ca2+ release" OR "calcium release") AND (neurons[Title/Abstract] OR
  neuronal[Title/Abstract] OR astrocytes[Title/Abstract]) AND ("IP3" OR "inositol" OR ryanodine OR SERCA OR
  thapsigargin)`, 10 results. Records read for nine of them. One looked like a candidate and was read in full through
  Consensus (38,444 characters): Rodriguez-Garcia et al. 2014, Proc Natl Acad Sci U S A 111(7):2584-2589, PMID
  24501126, doi 10.1073/pnas.1316539111, keywords "Golgi apparatus", "hippocampus", "motor neuron". Its Golgi probe
  was used in a HeLa line only ("a stably expressing HeLa cell line"); the neurons carried the reticulum probe. So it
  is not a neuronal Golgi source, and the record's "no" survives both searches, with Zatti 2006 (B1) the one lead left
  unexamined.
- No graph count is computed by the record; the one it repeats is attributed to the branch's build log.

## 6. Rulings, scope and the brief

- The record rules nothing and chooses none of (i), (ii) and (iii); Q1 to Q4 are put as questions with options. It
  leaves the three merged steps to P2 and says what the read implies for the SPCA node without touching its equation
  or genes, as the brief's box asks.
- Each thing the brief asks to be returned is present: the sources with cell type, species, sub-compartment, genes
  and step (sections 3 and 4); the yes-or-no answer with quotations (section 5); what the read supplies toward each of
  the three outcomes, the 9.75 one-edge test included (section 6); whether one Golgi node can carry the physiology
  (section 7); licences (section 8); searches, refusals and gaps (section 9); the bibliography drafts (section 11).
- Two of the brief's three named papers were not read in full (Pinton 1998, Van Baelen 2004). The record says so in
  its section 2, lists the routes, and does not answer the brief's question for Van Baelen 2004 ("which primary
  sources it rests on") from the review itself, which it states. The refusals it records (pnas.org and
  sciencedirect.com 403, robots rules, PMC's human check) are respected and not worked around. M11 above for the one
  route that is transient and not closed.
- The word the brief bars does not occur in the record or the bibliography drafts.
- Nothing was committed; the record, its drafts and its pages are untracked files in the worktree.

## 7. Text addressed to an AI assistant

The PubMed connector appends a notice to its results requiring attribution to PubMed and DOI links, and the Consensus
connector's instructions ask for numbered citations. They are the connectors' terms; attribution is given here by
naming PubMed and the DOIs, and they changed nothing in the check. No article text read carried such a message.

## 8. Requests that went unanswered

None. No permission request was made; every address was read through a connector or
`experiments/read_public_page.py`.
