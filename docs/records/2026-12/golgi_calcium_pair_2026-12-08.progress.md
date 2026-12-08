# P6 progress log: the Golgi calcium pair MAR20213 and MAR20216 (started 8 December 2026)

Record: `docs/records/2026-12/golgi_calcium_pair_2026-12-08.md` in worktree `fable-queue-1208`.
Saved pages: `docs/records/2026-12/golgi_calcium_pair_2026-12-08_pages/`.

- Step 0 (8 Dec 2026). Model stated by the system prompt: Fable 5.2 (claude-fable-5-2). A Fable model, so the pass
  proceeds. No predecessor log or record existed. Read the brief, the queue README (both State sections), the owner's
  answers of 8 December (D3: three shared steps merged, Golgi pair open under P6), and section 2 of
  `human_gem_v2_1_1_adjudication_2026-12-04.md`. Next: resolve PMC ids for PMIDs 20439740, 9736609, 15590060 and
  fetch full texts via the PubMed connector; then neuronal searches.
- Step 1. PubMed connector id conversion: 20439740 = PMC2889052 (doi 10.1073/pnas.1004702107); 9736609 = PMC1170857
  (doi 10.1093/emboj/17.18.5298); 15590060 has no PMC id (doi 10.1016/j.bbamcr.2004.08.018). PubMed metadata read for
  all three.
- Step 2. Full-text routes. PubMed connector full-text tool for PMC2889052: "PMC sent no full text" (empty). Europe PMC
  REST `/PMC2889052/fullTextXML` and `/PMC1170857/fullTextXML`: HTTP 500 both, 02:37 UTC (transient, not a refusal; to
  retry). pnas.org: HTTP 403 (refusal, respected). europepmc.org `/api/fulltextRepo`: robots disallows (respected).
  **Read**: `https://pmc.ncbi.nlm.nih.gov/articles/PMC2889052/` (saved `..._pages/3fe4c1cbd38355d2.html`, sha256
  3fe4c1cb...) and `https://pmc.ncbi.nlm.nih.gov/articles/PMC1170857/` (saved `a5c8da35608473d5.html`) with
  `read_public_page.py` under the robots rule. Text renderings in scratch `P6_txt/`.
- Step 3. Lissandron 2010 full text READ (PMC page). HeLa (human) and neonatal rat ventricular cardiac myocytes; probe
  Go-D1cpv on trans-Golgi (TGN46 colocalised, GM130 mismatch). Trans-Golgi: uptake only SPCA1 (CPA does not lower it;
  RNAi of SPCA1 halves refilling), "does not express SERCA and IP3 receptors"; histamine/IP3 gives small rise, not
  release; caffeine (RyR2) drops [Ca2+]g ~65% of ionomycin drop in cardiac myocytes; KCl small decrease. Explains the
  aequorin results (Pinton 1998) as the probe sitting in all Golgi compartments, signal dominated by cis/intermediate
  Golgi. Free trans-Golgi Ca2+ 130 uM, pH 6.74. Neuron leads in its text: ref 34 Cifuentes et al. 2001 Cell Signal
  13:353 (ryanodine binding sites in Golgi of rat sympathetic neurons; "presence of RyRs on the GA of neurons has been
  previously suggested"), ref 39 Sepulveda et al. 2009 J Neurosci 29:12174 (SPCA1 silencing, neural polarity).
  Licence line on PMC page: "Freely available online through the PNAS open access option." Correction noted: PNAS
  2011;108(11):4512 (to check what it corrects).
  Next: read Pinton 1998 text; then Sepulveda 2009, Cifuentes 2001, Van Baelen 2004 routes; neuronal searches.
- Step 4. Pinton 1998 full text: PMC page (saved a5c8da35...) holds only the abstract and "The Full Text of this
  article is available as a PDF" (scanned). Routes tried for the full text, all closed: PMC PDF
  `.../PMC1170857/pdf/005298.pdf` = check that the visitor is human (refusal, respected); PubMed connector full-text
  tool = "PMC sent no full text"; Europe PMC REST fullTextXML = HTTP 500 twice (transient; retry later);
  europepmc.org render addresses = robots disallow; embopress.org redirects to link.springer.com = robots disallow;
  Consensus get_full_text by DOI = "open access, but Consensus holds no text for it". So Pinton 1998 is held as the
  abstract only, plus what Lissandron 2010 (same laboratory) says of it in full text.
- Step 5. Sepulveda et al. 2009 J Neurosci 29:12174 (PMID 19793975, PMC6666140, doi 10.1523/JNEUROSCI.2014-09.2009)
  full text READ via Consensus get_full_text (38,336 chars), and PMC page saved (see next line). NEURONAL: mouse N2a
  neuroblastoma and primary mouse E17 hippocampal neurons; adult mouse hippocampus sections. SPCA1 colocalises with
  GM130 in Golgi; SPCA1 RNAi cuts the thapsigargin-insensitive, ionomycin-released Ca2+ pool by 65% (N2a) and 76%
  (hippocampal neurons: peak ratio 0.082 -> 0.022). "We could not immunodetect SPCA1 in these Golgi outposts of
  dendrites." Uptake = SPCA1 (ATP2C1), supports MAR20214 in neurons, not MAR20213. Release measured only with
  ionomycin (an ionophore), so no physiological release channel is shown. Van Baelen 2004 via Consensus: no text held.
- Step 5b. PMC page for PMC6666140 (Sepulveda 2009) answered a check that the visitor is human at 02:40 UTC (refusal,
  respected; PMC had served the two earlier article pages minutes before). So Sepulveda 2009's full text is held from
  Consensus's rendering only; no saved page. Europe PMC fullTextXML to try when the 500s stop.
- Step 6. Searches so far. PubMed: "Golgi calcium store neurons (SPCA1 OR SERCA OR ryanodine OR "inositol
  trisphosphate")" 7 hits; "(SPCA1 OR ATP2C1 OR "secretory pathway Ca2+-ATPase") AND (neuron OR neurons OR neuronal
  OR brain)" 43 hits; "Golgi[tiab] AND (Ca2+[ti] OR calcium[ti]) AND (neurons[tiab] OR neuronal[tiab]) AND (release
  OR uptake) AND (dendrite OR outpost OR thapsigargin OR SERCA OR IP3)" 9 hits; "Golgi[tiab] AND ryanodine[tiab] AND
  (neuron...)" 12 hits; "(cis-Golgi OR trans-Golgi OR medial-Golgi) AND (Ca2+[ti] OR calcium[ti]) AND (SERCA OR
  SPCA1) AND (IP3 OR ryanodine OR release)" 6 hits (23918284, 27138253, 25511127, 17124506, 20604898, 20439740).
  Consensus (second index): "Golgi apparatus calcium store in neurons: luminal Golgi Ca2+ measurement, SERCA or SPCA1
  uptake, IP3 receptor or ryanodine receptor release", 40 results, saved scratch `P6_txt/consensus_search1.txt`.
- Step 7. Wong et al. 2013 J Mol Cell Biol 5:266 (doi 10.1093/jmcb/mjt024; PMID to confirm, likely 23918284) full text
  READ via Consensus (first 39,483 of 48,119 chars). **Neuronal-lineage cell line: human neuroblastoma SH-SY5Y**
  (undifferentiated tumour line, not neurons), also HeLa, BHK, HL-1 (mouse atrial). Probe medialGo-D1cpv (C2gnT 32 aa),
  colocalises with giantin. In SH-SY5Y medial-Golgi: CPA (SERCA block) -40% dR/R0 = partial; SPCA1 inhibitor
  bis-phenol and SPCA1 siRNA account for the rest => uptake by SERCA AND SPCA1. Bradykinin (IP3) -10% dR/R0,
  calibrated ~230 -> 70 uM; 25% of cells no response. NAADP no effect. "SH-SY5Y cells do not express significant
  amounts of RyRs"; RyR release shown in HL-1 only (caffeine -10 to -12%, KCl -7%). Resting medial-Golgi Ca 235 uM, pH
  7.05. BFA => response approaches ER. Licence line in text: "(c) The Author (2013). Published by Oxford University
  Press on behalf of Journal of Molecular Cell Biology, IBCB, SIBS, CAS. All rights reserved."
  So: MAR20213-type uptake (SERCA into Golgi) and MAR20216-type IP3 release ARE shown in a human neuronal-lineage
  line, in the medial-Golgi, not the trans-Golgi. Not primary neurons.
  Next: rest of Wong 2013 (methods), Cifuentes 2001 (PMID 11369517) abstract, Aulestia 2015, Li 2013 review, Greotti
  2019 (SH-SY5Y, presenilin), primary-neuron sources; Van Baelen 2004 routes.
- Step 8. Wong 2013 remainder read (chars 39,483-48,119): discussion summary "SERCA pumps and IP3Rs predominate in
  the compartment closer to the ER; in an intermediate region, SERCA and SPCA1 co-exist ..., and IP3Rs are still
  expressed, while in the most trans-part ... both SERCA and IP3Rs are excluded, and Ca2+ uptake is totally controlled
  by SPCA1; finally, the RyRs, in cells that express them, ... at similar levels in both the medial- and the
  trans-compartments"; "the pump and the Ca2+ release channels of these Golgi regions appear to be indistinguishable
  from those of the ER". Methods: SH-SY5Y, HeLa, BHK in DMEM 10% FCS (undifferentiated); HL1.
- Step 9. Cifuentes et al. 2001 Cell Signal 13:353 (PMID 11369517, doi 10.1016/s0898-6568(01)00132-2), PubMed ABSTRACT
  read (no PMC id). Cultured rat sympathetic (superior cervical ganglion) neurons: fluorescent ryanodine labels Golgi;
  "The presence of RyRs to the Golgi could be confirmed with specific anti-RyR(2) antibodies, but evidence of
  caffeine-induced Ca(2+) release from this organelle could not be obtained using fast confocal microscopy. Rather,
  an apparent decrease of the cytosolic Ca(2+) signal was detected close to this organelle." So: localisation of RyR2
  at neuronal Golgi, NO functional release shown; peripheral neurons, not central.
- Step 10. Record file started: sections 1-2 written (`docs/records/2026-12/golgi_calcium_pair_2026-12-08.md`).
- Step 11. More searches. PubMed "(Greotti OR Pizzo) presenilin Golgi FRET" -> 30822648. PubMed "Golgi[ti] AND
  (Ca2+ OR calcium)[tiab] AND (hippocampal neurons OR cortical neurons OR Purkinje OR astrocytes) AND (store OR
  release OR uptake OR SPCA1 OR thapsigargin)" -> 4 hits (37601281, 24174665, 19793975, 9712651). PubMed with "Golgi
  Ca2+"/"Golgi outposts"/"Golgi satellites"/"Golgi lumen" and neuron in title -> 0 hits. Consensus second search
  "Golgi-targeted calcium indicator in primary neurons or astrocytes: ..." 20 results: no paper measuring Golgi
  luminal Ca2+ in primary neurons or astrocytes; the luminal-Golgi papers are HeLa, SH-SY5Y, BHK, HL-1,
  cardiomyocytes, rat liver vesicles (Surroca & Wolff 2000: IP3 releases, RyR agonists do not), NRK/CHO (Lin 1999).
  Next: metadata for 30822648, 37601281, 24174665, 9712651; Aulestia 2015; Van Baelen 2004 routes; licences; bib.
- Step 12. PubMed metadata read: Greotti et al. 2019 Cell Calcium 79:44 (PMID 30822648, doi
  10.1016/j.ceca.2019.02.005), ABSTRACT only: SH-SY5Y and patient fibroblasts; FAD-PS2 lowers Ca2+ of ER and medial-GA
  "but not trans-GA ... by partially blocking SERCA" => second paper (same Padua laboratory, so not independent) for
  SERCA-dependent medial-Golgi filling in SH-SY5Y. PMIDs 37601281, 24174665, 9712651: not about a Golgi Ca store
  (CaMKIgamma lipidation; CAPS1 knockout; dendritic exocytosis). Aulestia 2015 Biochem J 466:455 (PMID 25511127),
  ABSTRACT only, HeLa by MeSH: independent laboratory (Valladolid), aequorin probes: cis-Golgi fills by SERCA;
  trans-Golgi split into tGo1 (SPCA1, no IP3 response) and tGo2 (SERCA, IP3-sensitive); caffeine releases from all.
- Step 13. PubMed connector copyright tool for 20439740, 9736609, 15590060, 23918284, 11369517: "not_available"; for
  19793975: "Copyright (c) 2009 Society for Neuroscience 0270-6474/09/2912174-09$15.00/0" (source pmc).
- Step 14. Van Baelen 2004 full text routes: no PMC id; Consensus "open access, but Consensus holds no text";
  sciencedirect.com pii S0167488904002137 = HTTP 403 (refusal, respected); doi.org resolves only to Elsevier's
  linkinghub redirect stub (saved 1784a967..., no content); lirias.kuleuven.be = robots file could not be requested
  (connection reset) so not read; WebSearch found no open copy. Held as ABSTRACT only. PMC3038049 (Vandecaetsbeek
  2011, same Leuven group's later review) = human check on PMC (refusal); not read.
- Step 15. Li et al. 2013 Neurosignals 21:272 (doi 10.1159/000350471) review, read via Consensus (first 39,505 of
  87,372 chars = whole body text; the remainder is the reference list, not read). Neuronal items it names: Cifuentes
  2001 (RyR, rat sympathetic neurons), Sepulveda 2009 (SPCA1 knockdown), ALS IgG raising Ca2+ in Golgi of mouse
  motoneurons (its ref 110), the authors' unpublished ischaemia data. It names NO primary measurement of Golgi SERCA
  uptake or IP3-evoked Golgi release in neurons. It also says the medial-Golgi has SERCA and SPCA1 "but not ...
  IP3Rs" (after Pizzo 2011), which Wong 2013 contradicts (bradykinin releases from medial-Golgi) - a disagreement to
  record. Europe PMC search records for the bib entries: fetch running in background (timeouts), log scratch
  `P6_epmc.log`.
  Next: write record sections 3-9, bib drafts; check Europe PMC results.
- Step 16. Record sections 3 (three named papers) and 4 (neuronal and neuronal-lineage sources) written. Next: sections 5-10, bib drafts, Europe PMC confirmations.
- Step 17. Record sections 5-10 written (answer, per-outcome, one-node question, licences, searches/gaps, owner questions Q1-Q4). Remaining: section 11 (bib and record confirmations), bib drafts file, fix the Li 2013 issue number (unverified '(3-4)' written in 4.5), Europe PMC confirmations.
- Step 18. Europe PMC records read and saved in the pages folder (search by PMID, fields agree with PubMed) for
  20439740 (b57226357585fe09.txt), 9736609 (e0b65cda...), 19793975 (cbc58d36..., licence field "cc by-nc-sa"),
  23918284 (ea365c3c...), 11369517 (c811c4fa...), 30822648 (b56f0f6f..., licence field "cc by-nc-nd"), 25511127
  (5d4a6214...). Timed out so far: 15590060 (Van Baelen 2004) and the Li 2013 look-up; a background retry is running
  (log `P6_epmc.log`). Li 2013 = PMID 23796968, Neurosignals 21(3-4):272-284 by its PubMed record (read).
- Step 19. Bib drafts written: `docs/records/2026-12/golgi_calcium_pair_2026-12-08_bib_drafts.bib` (9 entries).
  Remaining: record section 11; update licence table with the two Europe PMC licence fields; final check of the
  record for the banned word and for quotes; Europe PMC retries.
- Step 20. Europe PMC records for 15590060 (f8028fc3...) and Li 2013 = PMID 23796968 (86048632..., licence field
  "cc by-nc") read; all nine bib entries now confirmed against Europe PMC. PubMed record for 19793975 read through
  the connector (J Neurosci 29(39):12174-82). Bib notes and the licence table updated; record sections 11 (bib
  confirmations, note on quotations) and 12 (relation to 9.75, the merged steps, the 4 December record) written.
- Step 21. The 43 results of the SPCA1-and-neuron PubMed search listed by title from Europe PMC (one lite request,
  saved in the pages folder): all SPCA1-related, none on Golgi SERCA uptake or IP3/RyR release in neurons. Section 9
  corrected to say so; section 4.7 added (other neuronal SPCA1 work, titles or abstracts only).
- DONE (8 December 2026). Record complete with sections 1-12; bib drafts (9 entries); saved pages folder. Nothing
  committed, no config, code, decision log or study sheet touched. A stray copy of one Europe PMC record written by
  the reader's default to data/raw/public_pages/ was removed after it was copied into the pages folder.
  Open for the session's check: Sepulveda 2009, Wong 2013 and Li 2013 were read in Consensus's renderings (no saved
  pages); Pinton 1998 and Van Baelen 2004 are abstracts only (routes closed, listed in the record, sections 2, 3.3, 9).
  Owner questions: Q1-Q4, record section 10.

## Fix pass after the independent check (8 December 2026, model: Fable 5.2, claude-fable-5-2)
- 2026-12-08T03:56:40Z Fix pass started. Model stated by system prompt: Fable 5.2. Reading record, check report and this log first.
- Fix step 1. Record is untracked (never committed), read only by the checker: corrections go in place, with a dated
  correction note at the head of the record listing them. Check report's findings re-checked one by one:
  - M3/M4 confirmed on saved `3fe4c1cbd38355d2.html`: rate 0.42 +/- 0.07 control vs 0.21 +/- 0.03 SPCA1-interfered
    (half); plateau 42 +/- 2.8 vs 19 +/- 3.7; caffeine sentence reads "(~65% of the [Ca2+]g reduction obtained by
    ionomycin and EGTA addition; Fig.4A)".
  - PubMed connector metadata read for 16620965 (Zatti 2006: abstract as the check quotes; MeSH Neurons, Golgi
    Apparatus, HeLa Cells, Rats, Mice; no PMC id), 14706285 (Vanoevelen 2004, doi 10.1016/j.ceca.2003.08.003: "cells
    of different origin (HeLa, keratinocytes, 16HBE14o-, COS-1, A7r5)" - M1 confirmed), 10209024 (Lin 1999, PMC2133108,
    doi 10.1083/jcb.145.2.279: NRK, HeLa, EcR-CHO; "IP3R-1 ... codistributed with CALNUC in the Golgi"; "Approximately
    70% of the 45Ca2+ taken up by HeLa and CHO cells overexpressing CALNUC was released by treatment with
    thapsigargin"), 11014862 (Surroca and Wolff 2000, doi 10.1007/s002320010008: rat liver Golgi vesicles) - M9 confirmed.
  - PubMed search for the Leuven papers' PMIDs: 12804581, 16122795, 15488597 (metadata next).
  - Zatti 2006 full text: Consensus get_full_text by DOI = "blocked: not open access, retracted, or no open-access
    copy held". Next: OpenAlex record for an open copy; doi.org with the reader; web search.
- Fix step 2. PubMed metadata for the Leuven papers: Van Baelen 2003 = PMID 12804581, doi 10.1016/s0006-291x(03)00977-x
  (BBRC 306(2):430-436, HeLa); Missiaen 2004 = PMID 15488597, doi 10.1016/j.ceca.2004.04.007 (Cell Calcium
  36(6):479-487, HeLa); Vanoevelen 2005 = PMID 16122795, doi 10.1016/j.ceca.2005.07.003 (Cell Calcium 38(5):489-495,
  HeLa); Vanoevelen 2004 = PMID 14706285 (HeLa, keratinocytes, 16HBE14o-, COS-1, A7r5).
- Fix step 3. Zatti 2006 full text, routes tried (8 Dec 2026, ~03:57 UTC), saved pages in scratch
  `fable_queue_1208/P6_fix_pages/` (to be copied into the record's pages folder):
  - OpenAlex record `https://api.openalex.org/works/doi:10.1016/j.ceca.2006.03.002` read (saved 2dfab9c0b7c703aa.txt):
    oa_status "closed", any_repository_has_fulltext false; locations: doi.org, PubMed, HAL hal-04441414, Florence
    hdl 2158/27320, Padua hdl 11577/2472610, none with a PDF.
  - doi.org -> linkinghub.elsevier.com stub (saved ae83611a89df4ac6.html, 2,740 bytes, no article text).
  - sciencedirect.com pii S0143416006000352: HTTP 403 (refusal, respected).
  - hal.science/hal-04441414: robots disallows (refusal, respected). The two hdl.handle.net addresses are http only;
    the reader reads https only; not read.
  - Consensus full text: blocked (not open access). No PMC id, so the PubMed full-text tool has nothing to ask for.
  So Zatti 2006 is held as ABSTRACT only; goes to Q4 with its address.
- Fix step 4. A second-hand account of Zatti 2006 from the same laboratory, read in full through Consensus (55,856
  characters, two parts, reference list included): Brunello, Zampese, Florean, Pozzan, Pizzo, Fasolato 2009, J Cell
  Mol Med, doi 10.1111/j.1582-4934.2009.00755.x, PMID 19382908 (metadata next). Its results section: "Using
  cytosolic and organelle-targeted Aeq, we have previously demonstrated that expression of various PSs, especially
  the PS2 variants, reduces the steady-state free Ca2+ concentration of the endoplasmic reticulum ([Ca2+]ER) and
  Golgi apparatus ([Ca2+]GA), the major intracellular Ca2+ stores of mammalian cells [18]. For those experiments, we
  used primarily HeLa cells"; its reference 18 is Zatti et al. 2006, Cell Calcium 39:539-50 (reference list read).
  Its discussion: "reduce the ER Ca2+ content in different model cells, including fibroblasts from FAD patients and
  rat primary neurons" (ER, not Golgi). Brunello 2009 itself uses ER-targeted and cytosolic aequorin only (HeLa,
  SH-SY5Y, MEFs); no Golgi probe, no neuron. So: at second hand, the Golgi aequorin of Zatti 2006 was "primarily
  HeLa"; "primarily" does not exclude a neuron, so the full text is still wanted. Next: re-read Wong 2013, Li 2013,
  Sepulveda 2009 through Consensus for M2, M5, M6, M7 and the Zatti citations.
- Fix step 5. Brunello 2009 = PMID 19382908, PMC4516491, J Cell Mol Med 13(9B):3358-3369 (PubMed connector).
- Fix step 6. Wong 2013 re-read in full through Consensus (48,119 characters, two parts). Confirmed: "a stable
  cardiac cell line, HL1" and "a cardiomyocyte cell line" (no species, no chamber: M5 real); "a value higher than
  that of the trans-Golgi (Lissandron et al., 2010), but lower than those measured in the ER of the same cells ...
  i.e. 425 uM" (no 130 uM: M5 real); "upon treatment with BFA ... the response to IP3 generation increased and
  approached that of the ER" (IP3 response, not uptake: M6 real); "the pump and the Ca2+ release channels of these
  Golgi regions appear to be indistinguishable from those of the ER (Zampese and Pizzo, 2012)", no SERCA isoform
  named anywhere (M2 real); Zatti citation in the discussion: "Similar results have been obtained by other groups
  using the same probe in different cell lines (Missiaen et al., 2001, 2004; Callewaert et al., 2003; Vanoevelen et
  al., 2004, 2005; Zatti et al., 2006)" - "cell lines". Western blot antibody "anti-ATP2C1".
- Fix step 7. Li 2013 re-read through Consensus (first 39,505 of 87,372 characters). Confirmed: "In 2010, Pizzo et
  al. [78] raised that the trans-Golgi compartment is a new distinct intracellular Ca2+ store" and "(ii) the
  medial-Golgi with SERCA and SPCA1 but not with IP3Rs" (M7 real: the text's year is 2010); "Evaluation on separated
  GA vesicles from epidermal keratinocytes indicated SERCAs located on the cis-Golgi compartment close to the ER, and
  SERCA2b is the principal isoform in this organelle [17]" (the one isoform statement, keratinocytes); "SERCA2b is
  expressed at relatively high levels in neurons in the brain [92]"; the Zatti sentence: "Using aequorins, either
  targeted to the ER or the GA, the familial AD-linked PS mutants were found to lower the Ca2+ content of
  intracellular stores, and the phenomenon was most prominent in cells expressing PS2 mutants [100]" (reference list
  not read, so [100] = Zatti 2006 is by the match of this sentence to Zatti's abstract; B1 real: the record's list of
  neuronal work Li names omitted it). Sepulveda 2009 not re-read: no claim about what it says is changed (the
  checker found its SERCA2b sentence); only the record's inference from it is now marked as one.
- Fix step 8. M8: of the four papers of 4.7 read beyond the title (19793975, 37884226, 19288187, 18347082), all four
  are among the 43 PMIDs of saved `9204f588636f4f48.txt`; Li 2013, Lissandron 2010, Wong 2013, Greotti 2019 are not.
  The log names no fifth or sixth, so "6" cannot be supported: corrected to 4.
- Fix step 9. M11: Europe PMC `fullTextXML` for PMC1170857 requested again with the reader at 03:58:31Z: HTTP 500,
  transient (fourth 500 for this address: 02:39 twice, 03:38 by the check, 03:58). One more retry after the edits.
- Fix step 10. Fix-pass pages copied into the record's pages folder: 2dfab9c0b7c703aa.txt (OpenAlex record of Zatti
  2006), ae83611a89df4ac6.html (linkinghub stub), fbc080c1e78e56f9.txt (the check's Europe PMC record of Zatti 2006).
  Next: edit the record in place, section by section.
- Fix step 11. Europe PMC record for Brunello 2009 (PMID 19382908) read with the reader, saved in the pages folder as
  eba62b9a0fa783a8.txt. `fullTextXML` for PMC1170857 asked again at 04:00:22Z: HTTP 500, transient (fifth 500:
  02:39 twice, 03:38, 03:58, 04:00). Carried in the record as a retry owed, not a closed route. PubMed copyright
  tool: 19382908 = "(c) 2009 The Authors Journal compilation (c) 2009 Foundation for Cellular and Molecular
  Medicine/Blackwell Publishing Ltd" (source pmc, no licence type); 16620965 = not_available. Lissandron 2010 page:
  rates "n = 9" in the text, "n > 9" in the figure legend. Next: the edits.
- Fix step 12. Record edited in place (batch 1): head note, section 2 (Pinton row: 500 carried as retry owed; rows for Zatti 2006 and Brunello 2009), 3.1 (M3, M4), 3.3 (M1, identifiers for the Leuven papers and Lin 1999). Copy of the record before the fix: scratch fable_queue_1208/P6_check_work/record_before_fix.md. Next: section 4.
- Fix step 13. Record batch 2 applied: 4.2 (M5: HL1 wording, the 130 uM attributed to Lissandron's HeLa cells), 4.5 (B1: Li's reference-100 sentence added to the neuronal work it names; M7: year as Li's text gives it; Li's two SERCA2b sentences for M2), 4.7 (M8), new section 4.8 (Zatti 2006: abstract, what it does not say, the three second-hand accounts incl. Brunello 2009 'primarily HeLa cells'). Next: sections 5-13 and bib drafts.
- Fix step 14. Record batch 3 applied: section 5 (the 'no' now stated with Zatti 2006 unread; ATP2A2 marked as the record's inference, M2; Lin 1999 identifiers), 6 (iii), 7 (M6 cis row; cells beside the numbers), 8 (rows for Zatti and Brunello; addresses for the owner, M10), 9 (searches: Zatti missed; the check's two searches; 6 -> 4, M8; transient paragraph and the retry owed, M11; not-read list with identifiers, M9), 10 (Q2 inference; Q4 with Zatti), 11 (eleven entries; M12 note). Next: section 13 (list of corrections), bib drafts, check report addendum, final read-through.
- Fix step 15. Section 13 (table of corrections, finding by finding) appended to the record. Bib drafts: header count nine -> eleven, li2013golgi note amended, entries zatti2006presenilin and brunello2009presenilin added (fields PubMed, confirmed against Europe PMC records fbc080c1e78e56f9.txt and eba62b9a0fa783a8.txt). No finding of the check was shown wrong, so the check report is unchanged. Next: final checks (banned word, emphasis pairs, table rows, stale statements).
- Fix step 16. Final checks on the record: the barred word does not occur in the record or the bib drafts; bold
  markers pair (the odd-count lines are spans wrapped over two adjacent lines of prose); every table row is closed.
  Nothing committed; no config, code, decision log or study sheet touched; the check report is unchanged (no finding
  shown wrong).
- FIX PASS DONE (8 December 2026, Fable 5.2 throughout, no fallback). B1 resolved as the check allowed: Zatti 2006
  named in sections 2, 4.5, 4.8, 5, 6, 8, 9, 10 and 11 with its abstract and carried as unread under Q4 with its
  address, after six routes to the full text failed (Consensus blocked; OpenAlex closed; doi.org stub;
  sciencedirect.com 403; hal.science robots; repository handles http only). M1-M11 corrected in place; M12 stated
  and left open. Still open: Zatti 2006 full text (owner or library); Europe PMC fullTextXML retry for PMC1170857
  (five 500s); licences named unverified (addresses now in section 8); unsaved Consensus renderings.
  No permission request was made, so none went unanswered. Text addressed to an AI assistant: only the PubMed and
  Consensus connectors' citation notices (followed for attribution, nothing else).
