# P6: round 1 outcome (workflow wvob1d9vk, 8 December 2026)

Record: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/golgi_calcium_pair_2026-12-08.md
Model: Fable 5.2 (claude-fable-5-2); complete: True

## The pass's summary
P6 is done on Fable 5.2: the record holds the readings, the neuronal-source answer, the per-outcome statement, licences, searches and nine bibliography drafts. Two of the three papers the brief names could only be read as abstracts. Nothing was committed, and no config, code, decision log or study sheet was touched.

**The answer (record section 5).** Is there a neuronal source for a Golgi calcium store with both uptake and release?
- **Neuron or other central cell: no.** PubMed and Consensus returned no measurement, in a neuron or glial cell, of SERCA uptake into the Golgi or of IP3- or ryanodine-evoked release from it.
- **What neurons do have:** uptake by SPCA1 (ATP2C1). In primary mouse hippocampal neurons, SPCA1 knock-down cut the thapsigargin-insensitive, ionomycin-released store by 76% (Sepulveda 2009, full text, https://doi.org/10.1523/JNEUROSCI.2014-09.2009). That is MAR20214's step, not MAR20213's, and no release channel is shown.
- **Ryanodine receptors in neurons:** RyR2 was seen at the Golgi of rat sympathetic neurons, but caffeine-evoked release "could not be obtained" (Cifuentes 2001, abstract, https://doi.org/10.1016/s0898-6568(01)00132-2).
- **Human neuroblastoma line: yes, from one laboratory.** In undifferentiated SH-SY5Y cells the medial-Golgi fills by SERCA and SPCA1 and releases to bradykinin/IP3, about 230 to 70 uM (Wong 2013, full text, https://doi.org/10.1093/jmcb/mjt024). Greotti 2019 (abstract, same laboratory, https://doi.org/10.1016/j.ceca.2019.02.005) agrees. Those cells lack ryanodine receptors.

**Sub-compartments (sections 3 and 7).** One Golgi node cannot carry what the sources state.
- **Trans-Golgi:** SPCA1 only; SERCA "is excluded"; IP3 causes uptake, not release; RyR2 releases in cardiac myocytes (Lissandron 2010, full text, HeLa and neonatal rat cardiac myocytes, https://doi.org/10.1073/pnas.1004702107).
- **Medial:** SERCA and SPCA1 in, IP3 receptors out.
- **Cis:** behaves like the endoplasmic reticulum.
- Aulestia 2015 (abstract, independent laboratory, HeLa, https://doi.org/10.1042/BJ20141358) supports the split.
- The node the five upstream reactions make matches the medial row and misdescribes the trans row, which is where the direct neuronal evidence (SPCA1) sits.
- For P2's merged SPCA node: it is the only Golgi filling edge with direct neuronal support.

**Genes.** Support was found for ATP2A2 (MAR20213), and for ITPR (isoform unnamed) and RYR2 in cardiac cells only (MAR20216). Nothing was found for ATP2A1, ATP2A3, RYR1 or RYR3 at a Golgi in any cell.

**Per outcome (section 6; no choice made).**
- **(iii):** stands if "neuronal" means a neuron; its condition is thinly met if SH-SY5Y counts.
- **(i):** on neuronal evidence the pool is still decision 9.75's one-edge sink, its edge now sourced; on SH-SY5Y evidence it has both edges, in the medial-Golgi.
- **(ii):** asserts no store, but carries gene-to-reaction claims that are unsourced for four of the nine genes.

**Not read in full.**
- **Pinton 1998** (https://doi.org/10.1093/emboj/17.18.5298): abstract only. The scan is behind a human check on PMC and robots rules at the publisher and europepmc.org; the PubMed connector and Consensus hold no text.
- **Van Baelen 2004** (https://doi.org/10.1016/j.bbamcr.2004.08.018): abstract only. ScienceDirect answered 403, there is no PMC id, and the KU Leuven repository was unreachable. Which primary sources it rests on was therefore not read from it.
- Neither is neuronal by its abstract.

**For the session's check.**
- Sepulveda 2009, Wong 2013 and Li 2013 (review, https://doi.org/10.1159/000350471) were read in Consensus's renderings and have no saved pages.
- Licences are quoted where stated; several are named unverified. For Sepulveda 2009 the article's rights line and Europe PMC's "cc by-nc-sa" field disagree.
- All nine bibliography entries take their fields from PubMed, confirmed against Europe PMC.
- Text addressed to an AI assistant: only the PubMed and Consensus connectors' own attribution instructions, followed for citation and not otherwise acted on.

According to PubMed and Europe PMC records read on 8 December 2026.

Files are in /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/:
- golgi_calcium_pair_2026-12-08.md
- golgi_calcium_pair_2026-12-08_bib_drafts.bib
- golgi_calcium_pair_2026-12-08_pages/

## The pass's next step
None for this pass. For the session: check the record independently (Sepulveda 2009, Wong 2013 and Li 2013 were read in Consensus's renderings and have no saved pages), file the nine bibliography drafts, and bring Q1 to Q4 of record section 10 to the owner with question 29's Golgi-pair options (i), (ii), (iii).

## Owner questions it raised
1. Q1. Does an undifferentiated human neuroblastoma line (SH-SY5Y) count as the 'neuronal source' of option (iii)? If yes, the condition is met for MAR20213 and for the IP3-receptor genes of MAR20216 on one laboratory's work (Wong 2013; Greotti 2019); if no, the read found no neuronal source and (iii) keeps the pair out.
2. Q2. If the pair is kept in any form, are its gene lists narrowed to what a source supports? Options: (a) upstream's lists as they come; (b) ATP2A2 alone for MAR20213 and ITPR1-3 alone for MAR20216; (c) as (b) with RYR2 kept on MAR20216. Nothing was found for ATP2A1, ATP2A3, RYR1 or RYR3 at a Golgi.
3. Q3. If a Golgi store pool is chosen (option i), which sub-compartment does the one node stand for: a medial-like node (SERCA and SPCA in, IP3 receptors out; SH-SY5Y evidence) or a trans-like node (SPCA in, no sourced way out in neurons; decision 9.75's one-edge sink with its edge now sourced)? The sources do not support one node that is both.
4. Q4. Are Pinton 1998 and Van Baelen 2004 wanted in full before the ruling? They need the owner to open them (https://pmc.ncbi.nlm.nih.gov/articles/PMC1170857/pdf/005298.pdf and https://doi.org/10.1016/j.bbamcr.2004.08.018) or a library copy; neither is neuronal by its abstract, so they bear on the HeLa numbers, not on the neuronal answer.

## Refusals
[
 "pnas.org article page for Lissandron 2010: HTTP 403 (respected; the PMC page was read instead)",
 "pmc.ncbi.nlm.nih.gov PDF for PMC1170857 (Pinton 1998): check that the visitor is human",
 "pmc.ncbi.nlm.nih.gov article pages for PMC6666140 (Sepulveda 2009) and PMC3038049 (Vandecaetsbeek 2011): check that the visitor is human",
 "europepmc.org render and fulltextRepo addresses for PMC1170857 and PMC2889052: robots file disallows",
 "embopress.org redirecting to link.springer.com for Pinton 1998 (article and PDF addresses): robots file disallows",
 "sciencedirect.com page for Van Baelen 2004 (pii S0167488904002137): HTTP 403",
 "lirias.kuleuven.be search for Van Baelen 2004: robots file could not be requested (connection reset), so the page was not read",
 "Europe PMC REST fullTextXML for PMC2889052 and PMC1170857: HTTP 500 (transient, not a refusal; retried once for PMC1170857, still 500; not needed for PMC2889052 once the PMC page was read)"
]

## Independent check: verdict fix, blocking 1
Report: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/golgi_calcium_pair_2026-12-08.check.md

Verdict: fix. Ran on Fable 5.2 (claude-fable-5-2) throughout, no fallback.

The record's readings are faithful. Every quotation was found where the record says it is, and none is missing:
- Lissandron 2010 and Pinton 1998 against the saved PMC pages.
- Van Baelen 2004, Cifuentes 2001, Greotti 2019 and Aulestia 2015 against the saved Europe PMC records.
- Sepulveda 2009, Wong 2013 and Li 2013 re-read in full through the Consensus tool, since they have no saved page.
- The three abstracts of section 4.7 through the PubMed connector.
- The 4 December record, the 9.75 code comment and the owner's two quotations in their files.

Identifiers and bibliography fields for all nine drafted entries agree with PubMed and Europe PMC, and none is in `docs/references.bib` yet. All nine are journal articles, so the preprint rule does not arise. The quoted licence and rights lines were found, and the unverified ones are named as unverified. The record rules nothing, carries the owner's rulings as the brief does, has every section the brief asks for, and does not use the barred word. Nothing was committed.

One blocking finding, fixable with a paragraph: Zatti et al. 2006 (PMID 16620965) is not named in the record. Its abstract lists "rat primary neurons" among its cell models and uses Golgi-targeted aequorin, without saying in which model the Golgi probe was used. Both Wong 2013 and Li 2013, which the pass read in full, cite it. I could not reach its full text. It is unlikely to change the "no" for a neuron in section 5, but the "no" should not be filed with it unexamined.

The record's search (2) reran to the same 43 PMIDs. Two further PubMed searches of my own found no luminal Golgi measurement in a neuron or glial cell. The one other candidate, Rodriguez-Garcia 2014 (PMID 24501126), read in full, used its Golgi probe in HeLa cells only.

The minor findings are in the report:
- One wrong statement: Vanoevelen 2004 is not HeLa-only.
- ATP2A2 for MAR20213 is an inference across two papers and is not marked as one, though Q2's options rest on it.
- Several small imprecisions in sections 3.1, 4.2, 4.5, 4.7, 7 and 9.
- Lin 1999 and Surroca and Wolff 2000 are cited without identifiers; both check out on PubMed.
- Unverified licences carry no address for the owner to open.
- The Europe PMC full-text request for Pinton 1998 is treated as a closed route, but it answered HTTP 500 again at 03:38 UTC and is still owed a retry.

Text addressed to an AI assistant: the PubMed connector's attribution notice and the Consensus connector's citation instructions, which are connector terms; attribution is given by naming PubMed and the DOIs, and nothing else was acted on. No article text carried such a message.

Unanswered permission requests: none.

Files are in `/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/` and `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/`:
- Report: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/golgi_calcium_pair_2026-12-08.check.md
- Progress log: /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/P6_golgi_calcium_pair.check.progress.md
- Zatti 2006 Europe PMC record saved by this check: /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/P6_check_pages/fbc080c1e78e56f9.txt

## Fix after the check (fixed: True, model Fable 5.2 (claude-fable-5-2))
Ran on Fable 5.2 throughout, no fallback. Every finding of the check (B1, M1 to M12) held when re-checked against its source, so the check report is unchanged. The record was untracked and unfiled, so it was corrected in place; a head note and a new section 13 list each correction against its finding.

Files:
- Record: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/golgi_calcium_pair_2026-12-08.md
- Bib drafts (now eleven entries; `zatti2006presenilin` and `brunello2009presenilin` added, `li2013golgi` note amended): /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/golgi_calcium_pair_2026-12-08_bib_drafts.bib
- Saved pages (four added: OpenAlex and Europe PMC records of Zatti 2006, the linkinghub stub, Europe PMC record of Brunello 2009): /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/golgi_calcium_pair_2026-12-08_pages/
- Progress log (fix steps 1 to 16): /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/P6_golgi_calcium_pair.progress.md
- First version of the record: /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/P6_check_work/record_before_fix.md

B1 (blocking), resolved by the check's second option: Zatti et al. 2006 (PMID 16620965, doi 10.1016/j.ceca.2006.03.002) is carried as unread under Q4 with its address.
- It is now section 4.8 and is named in sections 2, 4.5, 5, 6, 8, 9, 10 and 11, with its abstract and the statement that the abstract does not say which cells carried the Golgi-targeted aequorin.
- The full text was not reached. Consensus is blocked (not open access), OpenAlex reports it closed with no repository copy, doi.org gives only a redirect stub, sciencedirect.com answered 403 and hal.science is closed by robots (both respected), and the two repository handles are http only, which the reader does not request.
- One new second-hand source was read in full through Consensus: Brunello et al. 2009 (PMID 19382908, PMC4516491, doi 10.1111/j.1582-4934.2009.00755.x), the same laboratory's next paper. Of the organelle-targeted aequorin experiments of Zatti 2006 (its reference 18) it says "For those experiments, we used primarily HeLa cells", and it names neurons only for reticulum content. Wong 2013 says "cell lines" of the same work.
- These point away from a neuronal Golgi measurement but do not exclude one. Section 5's "no" for a neuron now says it is filed with this one named lead unread.

Minor findings corrected in place:
- M1: Vanoevelen 2004's five cell types are named from its abstract; the paragraph's conclusion is unchanged.
- M2: ATP2A2 for MAR20213 is marked as the record's inference in section 5's table and in Q2. Li 2013's keratinocyte SERCA2b sentence is recorded in 4.5.
- M3, M4: the Lissandron numbers are given (rate halved, plateau 19 against 42) and the caffeine quotation is completed, from the saved page.
- M5, M6, M7: HL1 is given in the paper's own words, the 130 uM is attributed to Lissandron's HeLa cells, the brefeldin A quotation is moved to the release column, and the Pizzo year is given as Li's text has it. Wong 2013 and Li 2013 were re-read through Consensus for these.
- M8: section 4.7 now says what each abstract says and that titles carry nothing; "6" is corrected to 4.
- M9: PMIDs and DOIs are added for Lin 1999, Surroca and Wolff 2000 and the four Leuven papers, and their abstracts were read through the PubMed connector.
- M10: a table of DOI addresses for the owner sits under section 8 for every licence named unverified.
- M11: Europe PMC's `fullTextXML` for PMC1170857 is carried as a retry owed, not a closed route. Two more requests at 03:58 and 04:00 UTC both answered HTTP 500, five in all.
- M12: section 11 states what was re-read and why no copy is kept; the limit itself remains.

Nothing was committed or pushed, and no config, code, decision log or study sheet was touched. No permission request was made, so none went unanswered. The only text addressed to an AI assistant was the PubMed and Consensus connectors' attribution notices, followed for attribution only. Papers read through PubMed are named with their DOIs in the record.

Remaining: 1. Zatti et al. 2006 in full (https://doi.org/10.1016/j.ceca.2006.03.002, Cell Calcium 39(6):539-550) needs the owner or a library copy. The thing to look for is which cells carried the Golgi-targeted aequorin and whether any was a rat primary neuron. If one was, the record needs a further section before the ruling. This is Q4.
2. The Europe PMC retry for Pinton 1998 is still owed: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC1170857/fullTextXML answered HTTP 500 five times on 8 December (transient, not a refusal). Ask the same address on the same host again on a later day.
3. M12 is not resolved. The quotations from Sepulveda 2009, Wong 2013, Li 2013 and now Brunello 2009 rest on Consensus renderings with no saved copy; I did not save whole texts because Wong 2013 is "All rights reserved" and the others' terms are unverified. Sepulveda 2009 was not re-read by the fix pass, since no claim about it changed.
4. The licences named unverified in section 8 stay unverified; the addresses for the owner are now listed there. None is relied on for anything entering the repository.
5. The fix pass repeats, without re-reading, the check's reading of Rodriguez-Garcia et al. 2014 (PMID 24501126) as a HeLa-only Golgi probe; the record marks it as the check's reading.
6. Owner questions Q1 to Q4 in section 10 stand. Q2 now says that options (b) and (c) rest on the ATP2A2 inference.
7. The two new bib drafts and the amended `li2013golgi` note have not had an independent check.
