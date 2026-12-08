# P4 progress log (cyclase edges, decision 9.97)

- 2026-12-08, step 0. Model stated by the system prompt: Fable 5.2 (claude-fable-5-2). Fable: proceed.
  Read the brief, README (both State sections), owner_answers_1208.md (D2 "Option a" bears on 9.97: description only).
  No predecessor log or record existed for P4. Next: read B.md B8/B10, B.verify.md, partD_drafts/cyclase.md, saved pages.
- Step 1. Read B.md B8/B10, B.verify.md (corrections 1-6, M1-M4), B_pages abstracts, the 8 Nov record's beta-gamma
  tables and both 28 Nov additions, bib entries steiner2006adenylyl and khanppnavar2024regulatory. Re-read the pinned
  OmniPath download (main checkout data/raw/omnipath/omnipath_interactions.tsv, 23 Nov 2026; a download, not a graph):
  8 rows GNB*/GNG* > ADCY*, as B.verify says; GNB5>ADCY5 and GNB5>ADCY1 both SIGNOR:21303898, stim True, inh True,
  consensus inhibition. The owner's Dessauer PDF (data/raw/supplied_papers) is NOT on this disk.
- Step 2. PubMed connector (search + metadata + id conversion). Saved excerpts:
  docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08_pages/pubmed_connector_abstracts_2026-12-08.md (worktree
  fable-queue-1208). Found: Gao 2007 = PMID 17110384; Thomas & Hoffman 1996 = PMID 8622641 (abstract: betagamma "do not
  seem to directly activate type VI", INDIRECT; AC I, II, VI tested, not V; HEK293 transfected); Diel 2006 = PMID
  16275644; Ehrlich 2013 = PMID 23842570; TWO Bayewitch 1998 papers (9707174 FASEB J AC V/VI; 9442071 JBC AC I/II);
  Xie 2012 PMID 22932702 PMC3580943 = RGS9-2/Gbeta5 suppresses basal AC5, striatum, RGS9 knockout (primary Gbeta5-AC5
  test, native tissue); Posner 1999 PMID 10521509: RGS6/b5, RGS7/b5 did not alter AC I, II, V (purified); Gao & Gilman
  1991 PMID 1946437 PMC52891 (AC4, Sf9); AC7: Jiang 2008 PMC2516994, Jiang 2013 PMC3583495 (BMDM from AC7-deficient
  mice, Gbetagamma regulation restored by AC7 or AC2). Dessauer 2017 = PMC5394921 (reference list readable there).
  Connector legal notice seen (text addressed to an AI; reported, not acted on).
  Next: full texts: Dessauer 2017 refs (which Bayewitch), Xie 2012, Jiang 2008/2013, Gao&Gilman 1991, then JBC papers
  (Gao 2007, Diel 2006, Bayewitch JBC), Beaulieu 2011 + SIGNOR sentence, FASEB J Bayewitch.
- Step 3. Europe PMC fullTextXML via reader for PMC5394921, PMC3580943, PMC2516994, PMC3583495: HTTP 500 x3, one
  timeout (02:15-02:17 UTC), transient, to be retried. Not refusals.
- Step 4. Xie 2012 full text READ via PubMed connector full-text tool (PMC3580943). Saved excerpts:
  .../cyclase_gnb5_and_ac3478_2026-12-08_pages/xie2012_PMC3580943_fulltext_excerpts_2026-12-08.md. Shows: Gbeta5
  knockout mice (lack all R7 RGS) have HIGHER striatal cAMP and basal cyclase activity; purified RGS9-2/Gbeta5 inhibits
  basal cyclase in striatal membranes and in Sf9 membranes expressing AC5, GAP-independent (N364H); binding is through
  RGS9-2's C-terminus, NOT the Gbeta5-GGL core; Gbeta1gamma2 sensitises (EC50 Gas 164 -> 27 nM). So in native striatum
  Gbeta5 acts on AC5 as part of RGS9-2/Gbeta5, net inhibitory; no Gbeta5-gamma dimer tested. Intro: "All R7 RGS proteins
  exist as obligate complexes with ... Gbeta5".
  Next: Dessauer 2017 reference list (which Bayewitch), then Jiang 2008/2013 (AC7), Gao & Gilman 1991 (AC4).
- Step 5. Europe PMC references API for MED/28255005 (Dessauer 2017) READ via reader, 02:18:39Z, 550 references, saved
  .../cyclase_gnb5_and_ac3478_2026-12-08_pages/cad13dcf6e14b15b.txt (SHA-256 cad13dcf...189f). SETTLED (brief item 4):
  the list holds Bayewitch 1998 = PMID 9707174 (FASEB J 12:1019, AC V/VI) and NOT PMID 9442071 (JBC, AC I/II). The list
  also holds Xie 2012 (22932702), Thomas & Hoffman 1996 (8622641), Gao 2007 (17110384), Diel 2006 (16275644), Ehrlich
  2013, Gao & Gilman 1991, Brand 2015 (26206488), Duan 2010 and Jiang 2012 (AC7, macrophages); NOT Steiner 2006.
  Europe PMC fullTextXML still 500/503/timeout at 02:19-02:20Z; background retry loop started (log
  fable_queue_1208/P4_epmc_retry.log).
  Next: non-PMC full texts (Gao 2007, Diel 2006, Bayewitch x2, Beaulieu 2011) by Consensus / publisher via reader; SIGNOR's
  own sentence for GNB5>ADCY5.
- Step 6. SIGNOR getData.php?id=O14775 (GNB5) READ via reader 02:22:22Z, saved pages/9ca6a0909966a5aa.txt (SHA
  9ca6a090...99f0). KEY: SIGNOR-264998 GNB5 > ADCY5 "down-regulates activity", mechanism binding, tissue BTO:0004032,
  PMID 21303898, curator sentence: "The D2-class dopamine receptors (D2, D3, and D4) couple to the Gi/o family of G
  proteins and thus induce inhibition of AC". Same sentence for GNB5>ADCY1 (SIGNOR-264996), GNB5>Adenylate_cyclase
  family (SIGNOR-267850), and DRD2/3/4 > GNB5 "up-regulates". The sentence names neither G beta 5 nor AC5: the row
  stands GNB5 in for "Gi/o" and ADCY5/ADCY1 in for "AC". OmniPath evidences file (main checkout, 23 Nov download):
  GNB5>ADCY5 negative = SIGNOR (21303898) + KEGG (pathwayextra, no reference); positive = KEGG (no reference). So the
  stimulation flag is KEGG's, unreferenced.
  SIGNOR licence re-verified: signor.uniroma2.it/documentation/ read 02:23:14Z (pages/c36883dd9ee6f933.html): "SIGNOR
  4.0 is licensed under Creative Commons Attribution 4.0 International".
  Beaulieu 2011 full text: no PMC id; doi.org -> linkinghub.elsevier (pages/ef8692f1446b45ad.html, redirect stub only);
  www.sciencedirect.com 403 (REFUSAL, respected); pharmrev.aspetjournals.org robots disallow (REFUSAL, respected);
  Consensus lists it without "full text available". Next: web search for the sentence to confirm it is the review's.
- Step 7. Web search for SIGNOR's sentence: did not return the review's text; the sentence is confirmed only as
  SIGNOR's "sentence" field for PMID 21303898, the review's body NOT read (routes tried listed in step 6).
- Step 8. Diel 2006 FULL TEXT READ via Consensus get_full_text (DOI 10.1074/jbc.M511045200). Saved excerpts
  pages/diel2006_jbc_fulltext_excerpts_2026-12-08.md. AC3: Sf9 membranes expressing ACIII + purified recombinant bovine
  Gbeta1gamma2 (baculovirus Gbeta1 M13236, Ggamma2 K02199): "ACIII was not neutral but was inhibited by Gβγ",
  prestimulated by calmodulin (Fig. 5B) and by forskolin (not shown). Cell-free reconstitution, NOT transfected cells;
  genes named (GNB1, GNG2). AC3 species not stated. Intro: Gbetagamma "activates (ACII, -IV, and -VII)" citing Tang &
  Gilman 1991, Gao & Gilman 1991, Yoshimura/Ikeda/Tabakoff 1996 (Mol Pharmacol 50:43) -> AC7's primary source to find.
  Next: Gao 2007 full text (Consensus), Yoshimura 1996 abstract, Bayewitch FASEB full text attempt, Jiang 2008/2013.
- Step 9. Bayewitch 1998 FASEB J full text: NOT OPEN. Tried: PubMed id converter (no PMC id); Consensus get_full_text
  ("blocked: not open access ... or no open-access copy held"); OpenAlex (pages/eb0c8d067bc0a432.txt: oa_status closed,
  no repository copy); Crossref (pages/57a9370b1c074ca7.txt: Wiley terms only); faseb.onlinelibrary.wiley.com 403
  (REFUSAL, respected). Abstract only. Crossref for Diel 2006 (pages/18437f41c4a54d5d.txt): licence
  creativecommons.org/licenses/by/4.0/, vor, from 2020-10-02. Crossref for Gao 2007: robots file 429, transient, retry.
  Crossref Xie 2012: no licence field.
- Step 10. Gao 2007 FULL TEXT READ via Consensus (DOI 10.1074/jbc.M607522200), saved excerpts
  pages/gao2007_jbc_fulltext_excerpts_2026-12-08.md. Only Gbeta1gamma2 tested on activity (Sf9 membranes, human/rat/
  canine AC5 and AC6; conditional on Gas or forskolin; EC50 ~10 nM); Gbeta2 and Gbeta1 bind the N terminus (two-hybrid).
  Gbeta5 NOT tested. Discussion calls Bayewitch's inhibition "some indirect effect"; Bayewitch used rabbit AC V/VI.
  Next: AC7 (Yoshimura 1996 abstract; Jiang 2008/2013 full text), AC4 (Gao & Gilman 1991), AC5-Gbetagamma structure
  (search), Gbeta5 dimer/RGS statements (search), Steiner 2005 (PMC1134799), Khanppnavar species of Gbeta1gamma2.
- Step 11. PubMed second batch (saved, appended to pages/pubmed_connector_abstracts_2026-12-08.md). AC7's primary
  behind Diel's "ACII, -IV, and -VII": Yoshimura/Ikeda/Tabakoff 1996 PMID 8700117 = transfected HEK293 only (Gbeta1 +
  Ggamma2 cDNAs). AC4: Warner 1995 PMID 8600828 (cell-free synthesised AC4; "G beta gamma only enhanced stimulation in
  the presence of ... GS alpha"), Zimmermann & Taussig 1996 PMID 8900209 (Sf9 membranes type IV, "betagamma-potentiated
  activity"), both abstracts, no subunit named. Yen 2024 PMID 38589608 PMC11329361 (AC5-Gbetagamma cryo-EM, purified +
  cells, "conditional activation"). Chen 2003 PMID 12738888: Gbeta5 knockout loses R7 RGS proteins in retina and
  striatum, Ggamma2 normal.
  Next: Jiang 2008 / 2013 full text for AC7 in native macrophages; Gao & Gilman 1991 full text; Yen 2024 for the dimer
  used; Khanppnavar's Gbeta1gamma2 species; Crossref retry for Gao 2007 licence; licences of PMC papers.
- Step 12. Witherow 2000 PMID 10840031 abstract read (PubMed connector): native brain Gbeta5 always with RGS7, "neither
  RGS-free Gbeta(5) nor Gbeta(5)-free RGS could be detected". Pinned OmniPath download has NO RGS9>ADCY5 row; 23 rows
  with source GNB5.
- Step 13. RECORD STARTED: docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08.md (worktree fable-queue-1208) holds
  sections 0 and 1 (Pass 1 complete: source row, primary tests table, Bayewitch identity, dimer statements, reading,
  options i-v, the related GNB5>ADCY1). STILL TO WRITE: section 2 (Pass 2: AC3, AC4, AC7, AC8 rows), section 3
  (rebuild question), section 4 (licences), section 5 (refusals, AI-addressed text, not verified), bib drafts file.
  Pass 2 state so far: AC3 = Diel 2006 full text (Sf9 membranes + purified bovine Gb1g2, inhibition) -> sourced, genes
  named. AC8 = Khanppnavar 2024 purified (28 Nov record) + Steiner 2006 transfected -> sourced, Gb1g2. AC4 = Gao &
  Gilman 1991 (abstract), Warner 1995 (abstract), Zimmermann & Taussig 1996 (abstract): cell-free/Sf9 membranes, subunit
  not named yet -> need full text for the dimer. AC7 = Yoshimura 1996 + Ehrlich 2013 transfected; Jiang 2008/2013
  macrophages (native, AC7 knockout) to read.
- Step 14. Pass 2 reads, saved in pages/zimmermann1996_jiang2008_khanppnavar2024_excerpts_2026-12-08.md:
  AC4: Zimmermann & Taussig 1996 FULL TEXT via Consensus (DOI 10.1074/jbc.271.43.27161): Sf9 membranes type IV + betagamma
  "purified from bovine brain" + rGsalpha: +Gsa 0.4, +bg 0.03 (= basal), +Gsa+bg 1.3 nmol/min/mg; "no stimulation ... in
  the absence of rGsα". NO subunit named -> AC4 effect sourced (cell-free), genes NOT named -> report separately.
  AC7: PubMed connector returned NO full text for PMC2516994, PMC3583495, PMC52891 ("PMC sent no full text"); Europe PMC
  still 500/503/timeout. Held: Jiang 2008 Consensus excerpts (AC7-/- BMDM lose non-Gs second-peak responses), Jiang 2013
  abstract ("both enzymes could fully restore regulation of cAMP by Gβγ" in AC7-devoid BMDM), Yoshimura 1996 abstract
  (transfected HEK293, Gb1+Gg2 cDNAs), Ehrlich 2013 abstract (transfected HEK293T). No purified/cell-free AC7 test found.
  -> AC7: native mouse macrophage + knockout, subunits unnamed; genes named only in transfected cells -> report separately.
  AC8: Khanppnavar re-read from the 28 Nov saved XML (purified bovine AC8, Gb1g2, IC50 0.4 uM; CC BY 4.0 sentence).
  PROPOSED ROWS (to write): GNB1,GNG2 -| ADCY3 (Diel 2006, one source); GNB1,GNG2 -| ADCY8 (Khanppnavar 2024 + Steiner
  2006 abstract). NOT proposed: GNB2 -| ADCY8 (transfected only). Separately: Gbg -> ADCY4 and Gbg -> ADCY7 (no genes).
  Next: AC3 second-source search; licences (Crossref for Gao 2007, Zimmermann, Jiang 2008; PubMed copyright status);
  then write sections 2-5 and the bib drafts.
- Step 15. AC3 second source search (PubMed, 4 records): Rhee 1998 PMID 9751186 (transfected COS, receptor level:
  "inhibition of adenylyl cyclase type III by cannabinoids was observed only when forskolin was used as stimulant";
  II, IV, VII stimulated, I, V, VI, VIII inhibited) -> not a subunit-level second source; AC3 row rests on Diel alone.
  Licences: Crossref (saved pages 31971d2a2b2f06ce, 5296787be223e8a6, abc67d00d0589ef0, 18437f41c4a54d5d): Gao 2007,
  Zimmermann 1996, Jiang 2008, Diel 2006 all CC BY 4.0 vor from late 2020; Yen 2024 Springer TDM only. PubMed copyright
  status: no licence for Xie 2012, Chen 2003, Jiang 2013, Jiang 2008 (ASBMB copyright), Yen 2024 exclusive licence.
  www.jbc.org robots DISALLOW (refusal, respected). Europe PMC search by PMID: 20 of 20 bib records confirmed (saved).
- Step 16. BIB DRAFTS WRITTEN: docs/records/2026-12/cyclase_gnb5_and_ac3478_2026-12-08_bib_drafts.bib (20 entries),
  generator fable_queue_1208/P4_make_bib.py. Next: write record sections 2-5.
- Step 17. RECORD SECTIONS 2-6 WRITTEN (Pass 2 evidence table, sourced-or-not table, four proposed rows GNB1/GNG2 -|
  ADCY3 and ADCY8, ADCY4 and ADCY7 put to the owner without genes, expression statements, the rebuild question,
  licences, refusals/failures/AI-addressed text/not verified, eight questions for the owner). Remaining: a final check
  of the record against the saved excerpts; one more try of Europe PMC for Jiang 2008/2013.
- Step 18. Section 7 (saved pages index) written; one sentence on AC8's assay stimulus softened. Europe PMC
  fullTextXML for PMC2516994 timed out again at 02:34:40Z; the background retry loop was still running (500s at 02:34).
  DONE: record complete with sections 0-7; bib drafts (20 entries); pages folder (13 reader-saved files + 4 excerpt
  files). OPEN for a later round (not needed for the brief's stop rule): full texts of Jiang 2008 (PMC2516994), Jiang
  2013 (PMC3583495), Gao & Gilman 1991 (PMC52891) and Dessauer 2017 (PMC5394921) once Europe PMC's full-text service
  answers; Beaulieu 2011 and Bayewitch 1998 (FASEB J) need the owner's copies.
- Step 19. Thomas & Hoffman 1996 full text tried through Consensus by Europe PMC's DOI: blocked (not open access). Not in
  PMC. Recorded in section 1.2 of the record. Pass finished; returning complete.

## Fix round after the independent check (8 December 2026)
- Fix step 0. Model per system prompt: Fable 5.2 (claude-fable-5-2). Proceeding. Read progress log tail; next: read record and check report in full.
- Fix step 1. Read the record (47 kB), the check report, the pass's excerpt files and bib drafts. Plan: re-read each
  source a finding names (Gao & Gilman 1991, Jiang 2008, Jiang 2007, Zimmermann 1996, Yen 2024, Witherow metadata),
  then rewrite passages in place (record is unfiled/uncommitted, read only by the checker) with a dated fix note.
- Fix step 2. Gao & Gilman 1991 FULL TEXT via Consensus get_full_text (doi 10.1073/pnas.88.22.10178, whole article
  29,343 chars). Saved excerpts: record pages/fix_round_fulltext_excerpts_2026-12-08.md. Shows: bg alone no effect on
  type IV; ~5-fold with Gs-alpha; bg is "the bovine brain βγ subunit complex" (acknowledgments, Ethan Lee); no isoform
  named; cDNA from rat testis library. Checker's reading CONFIRMED. PubMed metadata (connector) for 10812978 Simonds &
  Zhang 2000, 38182074 El Atiallah 2024, 20505140 Duan 2010, 10840031 Witherow 2000 read: Witherow MeSH has Rats,
  Brain, COS Cells, no retina term -> finding CONFIRMED. Jiang 2007 = PMID 17283075 (PubMed search by DOI).
  Next: Consensus full text of Jiang 2008 and Jiang 2007; PubMed metadata 17283075; Yen 2024 PMC11329361.
- Fix step 3. Jiang 2008 FULL TEXT part 1 via Consensus (doi 10.1074/jbc.M803281200, chars 0-39,146 of 50,518).
  Excerpts appended to pages/fix_round_fulltext_excerpts_2026-12-08.md. Shows: "non-Gs pathways" = S1P/G13, C5a/Gi,
  UDP/Gq, all second peaks lost in AC7-/- BMDM; no Gbg manipulation in BMDM; Grk-PH (bg scavenger) only in transfected
  293T, reduces S1P effect with AC2 not AC7; "In the case of AC7, modulation by S1P is mediated by the α subunit of G13
  rather than its βγ subunits". Checker's reading CONFIRMED so far. Next: continuation (discussion), then Jiang 2007.
- Fix step 4. Jiang 2008 part 2 (chars 39,146-50,518, discussion + refs 31-48) read via Consensus cursor; excerpts
  appended. "sequestration of Gβγ with the Grk-PH domain reduced the effect of S1P only in cells expressing AC2"
  confirmed. Refs 1-30 not served (refs 26, 27 for the "in vitro assays" of Gbg on AC2/AC7 unidentified). WHOLE
  ARTICLE READ. Checker's reading CONFIRMED: no Gbg test on AC7, no subunit named. Next: Jiang 2007 full text.
- Fix step 5. Jiang 2007 FULL TEXT via Consensus (doi 10.1074/jbc.M609695200, chars 0-39,891 of 42,686; rest = figure
  legends, not requested) + PubMed record PMID 17283075 (PMC2526465; J Biol Chem 282(14):10576-84). Excerpts appended.
  BLOCKING FINDING 1 CONFIRMED: whole sentence is "...where AC2 could account for the Gi-dependent effects of C5a via a
  βγ mechanism and AC3 could respond to stimulation via calcium/calmodulin." Said of AC2. Next: Zimmermann 1996
  re-read (Fig. 5 legend) and Yen 2024 full text (PMC11329361).
- Fix step 6. Yen 2024 FULL TEXT via PubMed connector (PMC11329361, 53,522 chars): "Human Gβ1γ2 could also enhance AC5
  activity after incubation with Gαs·GTPγS"; "Geranylgeranylated human Gβ1γ2 protein ... was purified from Sf9 cells";
  purified human AC5. No "β5"/"GNB5"/"RGS" anywhere in the text (pattern search). Excerpts appended. Finding CONFIRMED.
- Fix step 7. Zimmermann & Taussig 1996 FULL TEXT re-read via Consensus (38,078 chars). Methods: bg "purified from
  bovine brain"; Fig. 5 legend: "varying amounts of recombinant βγ"; other legends just "βγ". Finding CONFIRMED
  (internal inconsistency; no isoform named either way). Univ. of Michigan, Ann Arbor. Excerpts appended.
  Next: Warner 1995 affiliation (PubMed), local checks (label_source_review line 4612, rows 9.99/9.109, Khanppnavar
  path, retry log), Jiang 2013 full text retries, Europe PMC records for the new bib entries.
- Fix step 8. Local and metadata checks. (a) Warner 1995 PubMed record: NIH, Bethesda -> ADCY4 tests are from THREE
  groups (UT Southwestern; NIH; Univ. Michigan, using Gao & Gilman's baculovirus); its abstract names no bg source.
  (b) docs/label_source_review.md: "(1) On whether insensitivity shown only in a reconstituted or transfected system may
  remove an edge, the owner: ..." confirmed; rows 9.99 (MAS1 Gq/11, transfected-only positive) and 9.109 (H2 Gq/11
  heterologous observations "which the owner's ruling ... does not admit alone") confirmed in docs/open_decisions.md.
  (c) Khanppnavar copy exists only in the main checkout (ls). (d) retry log runs 02:22:16Z-02:35:14Z.
  (e) Europe PMC search for the 4 new bib PMIDs (10812978, 38182074, 20505140, 17283075): read 03:56:30Z, saved
  pages/f8a64d10ea823356.txt; all four confirmed (journal, year, vol, pages, DOI). (f) Jiang 2013 full text: Consensus
  "no full text: open access, but Consensus holds no text for it"; PubMed connector "PMC sent no full text for
  PMC3583495"; Europe PMC fullTextXML HTTP 500 at 03:56:44Z and 03:57:50Z (transient). Still abstract only.
  All ten findings CONFIRMED; none shown wrong, so no line added to the check report.
  Next: Europe PMC reference list of Jiang 2008 (to identify its refs 26, 27, the "in vitro assays" of Gbg on AC7);
  Crossref licence for Jiang 2007 and Gao & Gilman 1991; then edit the record.
- Fix step 9. Europe PMC reference list of Jiang 2008 (rest/MED/18541530/references, read 03:58:46Z, saved
  pages/37b60642891f0900.txt, 48 references, NOT in the paper's numbering: paper's ref 38 Tang & Gilman is Europe PMC's
  26). Primary papers in it on Gbg and AC2/AC7: Tang & Gilman 1991, Yoshimura 1996 (transfected HEK, AC7), Diel 2006
  (AC2 site, AC3). No purified/membrane test of AC7 with Gbg is among the 48. So the paper's "in vitro assays (26, 27)"
  cannot be a purified AC7 test unless it is one of these; refs 26/27 probably Yoshimura and Diel (inference, marked).
  Crossref: Jiang 2007 licence field CC BY 4.0 vor from 2 Oct 2020 (pages/6532cea1a4790dff.txt); Gao & Gilman 1991 PNAS
  no licence field (pages/eac74808b0fe3d76.txt). Next: EDIT THE RECORD (sections header, 1.4, 1.5, 2.1, 2.2, 2.4, 2.5,
  4, 5, 6, 7), then pages file remark, then bib drafts.
- Fix step 10. Warner 1995 full text: Consensus by DOI 10.1006/abio.1995.9965 'blocked: not open access, retracted, or no open-access copy held'; PubMed record has no PMC id. Abstract only; names no bg source. Next: apply record edits part 1 (header, 1.4, 1.5, 2.1).
- Fix step 11. Record edits part 1 APPLIED (header note, 1.4 Witherow, 1.5 Yen, 2.1 rows for Zimmermann/Gao&Gilman/Jiang 2008/new Jiang 2007 row, 2.1 AC7 bullets). Copy of the record before the fix: P4_fix_work/record_before_fix.md. Next: part 2 (2.2, 2.4, 2.5, 4, 5, 6, 7).
- Fix step 12. Record edits part 2 APPLIED (2.2 ADCY4/ADCY7 lines, 2.4 both paragraphs and option (d), 2.5, licences rows for Yen/Jiang 2007/Gao&Gilman, section 5 transient + route paragraph + not-verified bullets, questions 4-6, section 7 files and Khanppnavar path). Next: verify the record (word check, line lengths, every new quotation against the excerpt file), pages-file remark, bib drafts.
- Fix step 13. Appended the fix round's PubMed records to pages/fix_round_fulltext_excerpts_2026-12-08.md. Checked 31 quotations of the edited record against the saved excerpts / repository documents (script inline). Next: pages-file remark (PMID 16967511), bib drafts.
- Fix step 14. Pages file: unsourced remark on PMID 16967511 removed (replaced by the record's stated reasons, with a dated bracket). BIB DRAFTS REBUILT: 24 entries (generator P4_fix_work/make_bib_fix.py on top of P4_make_bib.py; previous file kept at P4_fix_work/bib_before_fix.bib): notes updated for zimmermann1996protein, gao1991cloning, jiang2008regulation, jiang2013regions, yen2024structure; added jiang2007use, duan2010distinct, simonds2000new, elatiallah2024loss (fields from PubMed records, confirmed against Europe PMC pages/f8a64d10ea823356.txt). Next: final read-through of changed record sections; update record line about '20 papers' in section 7 if needed; check report untouched (no finding shown wrong).
- Fix step 15. Record read through after the edits; three long lines rewrapped. Europe PMC fullTextXML for PMC3583495
  requested once more: HTTP 500 at 04:04:22Z (transient); times added to the record (2.4, section 5).
  FIX ROUND DONE. Both blocking findings resolved (Jiang 2007 quotation given whole, with identifier and bib draft;
  Jiang 2008 and Gao & Gilman 1991 read in full, AC4/AC7 passages rewritten). All eight minor findings corrected. No
  finding was shown wrong, so the check report is unchanged. Files written: the record; bib drafts (24 entries);
  pages/fix_round_fulltext_excerpts_2026-12-08.md; pages/37b60642891f0900.txt, f8a64d10ea823356.txt,
  6532cea1a4790dff.txt, eac74808b0fe3d76.txt (+ .json); pages/pubmed_connector_abstracts_2026-12-08.md (one remark
  removed); P4_fix_work/ (edit scripts, record and bib before the fix). Nothing committed.
  STILL OPEN: (1) Jiang 2013 (PMC3583495) full text: Consensus no text, PubMed connector no text, Europe PMC 500 x5 on
  8 Dec; request again or owner opens it. (2) Warner 1995: abstract only (Consensus blocked, no PMC). (3) Jiang 2008's
  references 26 and 27 not identified by number. (4) For the session/owner: the pass read J Biol Chem articles through
  Consensus's full-text tool while www.jbc.org's robots file disallows the reader; CLAUDE.md names the PubMed
  connector's full-text tool as a permitted route but has no line for Consensus's.
  No permission request was made or left unanswered. Text addressed to an AI: PubMed connector's
  "important_legal_notice" and Consensus's citation instructions (reported, not acted on as instructions).
