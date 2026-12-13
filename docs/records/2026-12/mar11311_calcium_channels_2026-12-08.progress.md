# P1 progress log (MAR11311 calcium channels; question 27)

- 2026-12-08T01:47:58Z Step 0. Model check: system prompt states "Fable 5.2" (claude-fable-5-2). Fable: proceed.
  Read the brief, the README (both State sections) and owner_answers_1208.md in full. No predecessor log or record
  found for P1. Record will be /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/mar11311_calcium_channels_2026-12-08.md ; saved pages in
  /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/mar11311_calcium_channels_pages/ . Next: git state of worktree, upstream clone diffs.

- 2026-12-08T01:49:11Z Step 1. Upstream clone /home/user/sysbiochalmers/human-gem (git reads, no network).
  - v2.0.1 (5ac93b6e): MAR11311 "via Diffusion", lb -1000, ub 1000, GPR "", refs PMID:21749716.
  - 73e24a02 (PR 1033, 2026-09-25): renamed "via Ion Channels", GPR = 13 genes (CACNA1A-I, CACNA1S, ORAI1-3), refs unchanged
    (still PMID:21749716 only). Parent 4dde3be2 had no GPR.
  - 76e27b99 (PR 1105, 2026-09-28 17:33): GPR gains ENSG00000127412 (TRPV5) and ENSG00000165125 (TRPV6); references become the
    seven PMIDs. Parent ca86002b had 13 genes and one reference. SETTLED: TRPV5/TRPV6 and the six added references came in
    with PR 1105, not 1106.
  - 6ce747e6 (PR 1106, 2026-09-28 21:34): parent is 76e27b99, MAR11311 identical before and after. Its squash message repeats
    1105's message body including "TRPV5 and TRPV6 added to MAR11311 (UniProt RHEA:29671, PMIDs 11097838, 19261737)" (line 110
    of both messages), which is the likely origin of the "1106" attribution in E.md / E.verify.md.
  - v2.1.1 tag: same 15 genes, bounds -1000/1000, seven refs. genes.tsv at v2.1.1 maps the 15 Ensembl ids to symbols (checked).
  - LICENSE.md at v2.1.1: "Creative Commons Attribution 4.0 International Public License".
  - Digest of issue 1173 (/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/../item21_work/out/open_issues_digest.md line 572): upstream's develop makes MAR11311 one-way,
    citing Hallam 1984 (doi 10.1042/bj2210897), human platelets, abstract only, "direction inferred from the gradient".
  Next: develop branch state; then GitHub search API for PR 1033 / issue 1001 bodies via read_public_page.py.

- 2026-12-08T01:50:13Z Step 2. Upstream develop (origin/develop 3c5fe86d, git read): MAR11311 lb 0.0, ub 1000, same 15 genes,
  same seven refs; commit 92bb191e (2026-10-19) "MAR07139 and MAR11311 are one-way". In no release.
- Step 3. GitHub search API through experiments/read_public_page.py (robots: none served; all 200 except one 422 for a query
  without is:pr/is:issue, a malformed query and not a refusal). Saved in
  docs/records/2026-12/mar11311_calcium_channels_pages/github/ :
  - 733be66fa5c4fd0f.txt (q=is:pr MAR11311): PR 1033 body (4 comments, unread: search API gives bodies only). Says 13 genes,
    "Scope was discussed in the issue: STIM1/2, TRP, and ligand-gated channels are intentionally excluded." PR 1177 body: row
    "MAR04771, MAR07139, MAR11311, ... | reversible | one-way | #1173". PR 1123 (release 2.1.0 notes).
  - 7beeecbb24324f0b.txt (q=is:issue MAR11311): issue 1001 body ("L-type Ca channels", 30 June 2025, asks for CACNA1S/C/D/F
    only; source doi 10.1146/annurev.cellbio.16.1.521; 4 comments unread). Issue 1173 body (open, "fixed in develop"; MAR11311
    row cites Hallam 1984 doi 10.1042/bj2210897, "moderate: human platelets, abstract only; direction inferred from the gradient").
  - 1bf4b78eeaf0b6cd.txt (q=is:pr TRPV5): PR 1105 body: "Ca2+ entry also by TRPV5/TRPV6"; "Two new genes each for ... Ca2+
    (TRPV5, TRPV6) transport"; evidence said to be in comments on #1001 (unread). Release notes 1123 list "Add GPRs where the
    gene is known (... MAR11311 ...); add genes AQP11, CYP26C1, IPO4, TRPV5, TRPV6" under "Fix (PR #1105)".
  So three routes agree on 1105: the diff, 1105's body, the 2.1.0 release notes. NOTE the tension: 1033 excluded TRP
  "intentionally"; 1105 added two TRP channels three days after merge.
  Unread: comment threads of #1001, #1033, #1105 (search API returns bodies only).
  Next: the seven references through PubMed connector (metadata, full text where available) + Hallam 1984 + Catterall 2000.

- 2026-12-08T01:53:16Z Step 4. The seven references, PubMed connector get_article_metadata (abstracts), saved as
  docs/records/2026-12/mar11311_calcium_channels_pages/pubmed/mar11311_references_pubmed_connector_2026-12-08.md .
  21749716 Bordbar 2011 = erythrocyte reconstruction (Recon3D's inherited reference; no channel/gene in abstract);
  21746798 Catterall 2011 review, ten CaV; 16921383 Prakriya 2006, ORAI1 pore, immune cells/cell line;
  17442569 Lis 2007, ORAI1-3 in HEK293; 11097838 Peng 2000 hCaT1=TRPV6, tissues list has no brain, oocyte uptake;
  19261737 Na 2009 TRPV5 kidney, oocytes; 29258289 McGoldrick 2018 TRPV6 cryo-EM, "epithelial tissues".
  Connector full text for PMC3140680 (Catterall 2011): PMC sent none. Europe PMC REST fullTextXML through read_public_page.py:
  PMC3158119 timed out (transient), PMC3140680 HTTP 500 (transient); a background loop is still trying the other three; retry owed.
  Hallam 1984: PMID not yet found (6477502 is a different paper); doi 10.1042/bj2210897.
- Step 5. Internal state read: pore list rows RCT_210420 (CACNA1A/B/E + auxiliaries), MAR_CAV1_CALCIUM, MAR_CAV3_CALCIUM,
  MAR_ORAI_CALCIUM, all Ca2+[e] -> Ca2+[c], single ion, sign +1. C.md C2 (TRPV5/6 evidence so far), 28 Nov check rows 25, 90-92,
  new10, new11. docs/references.bib already holds catterall2011voltagegated, prakriya2015store, silver1990intracellular,
  raimondo2015ion, alexander2023conciseguideionchannels, dong2012expression, jeong2024transient.
  Next: new searches for TRPV5/TRPV6 on a central cell class (PubMed connector), then direction, then UniProt.

- 2026-12-08T01:54:25Z Step 6. Question 27 search. PubMed connector search
  '(TRPV5 OR TRPV6) AND (brain OR neuron OR astrocyte OR oligodendrocyte OR "choroid plexus" OR hippocampus)': 75 hits; 65
  distinct PMIDs' records fetched and screened by title/abstract (saved pages/pubmed/trpv_search_batch1-3.json; three PMIDs,
  30299658, 21204492, 21204506, came back with no record from the connector and are unscreened). New since 28 Nov check:
  - PMID 40708193 Park S, Kim SH, Kim CH, Jeong KH, Kim WJ. Glia 2025;73(11):2289-2304. doi 10.1002/glia.70068. FULL TEXT
    PMC12436994 read through connector (saved pages/pubmed/fulltext_PMC12436994_PMC1557673.json). TRPV5 PROTEIN
    (immunofluorescence + western, Abcam ab137028), MOUSE hippocampus and HUMAN resected hippocampus (TLE, n=4 no-HS, n=5 HS).
    "In the hippocampus of sham-manipulated mice, TRPV5 was slightly expressed in the pyramidal neurons of the CA1 and CA3
    areas, as well as in dentate granule neurons"; after status epilepticus "strong colocalization between TRPV5 expression and
    Iba1-labeled microglia (r = 0.77287 ...)", GFAP r = -0.018. Human: "In histologically normal hippocampi (no HS), Iba1-positive
    microglia appeared to be in a resting state and did not co-localize with TRPV5 expression"; "TRPV5 expression was increased
    in activated microglia in the hippocampal tissues from TLE patients with HS". No patch clamp, no calcium imaging (searched
    full text for patch/Fura/Fluo: none). Inhibitor econazole (not selective; the paper itself calls it "an imidazole antifungal").
    SAME LABORATORY as Jeong 2024 (Jeong KH, Kim WJ), so not an independent lab from that TRPV6 paper; first HUMAN tissue for TRPV5.
  - PMID 32061997 Park SY, Yoo YM, Jung EM, Jeung EB. J Chem Neuroanat 2020;105:101767. doi 10.1016/j.jchemneu.2020.101767.
    ABSTRACT only. Immature female RAT brain; "TRPV5 and TRPV6 proteins were highly expressed in the cerebral cortex (CT),
    hypothalamus (HY), and brain stem (BS) compared to that in the olfactory bulb (OB) and cerebellum (CB)". Protein, tissue
    level (cell class not stated in abstract). A third laboratory (Jeung, Chungbuk) for both.
  - PMID 23139135 Jang Y ... Oh U. Arch Pharm Res 2012;35(10):1823-30. ABSTRACT. Mouse organs qPCR: "TRPV3, TRPV5, TRPV6, TRPC7,
    TRPM1, and TRPM5 elicited very low message profiles throughout the major organs". Partly against (mRNA, tissue level).
  - PMID 16787531 Kunert-Keil C ... Brinkmeier H. BMC Genomics 2006;7:159. FULL TEXT PMC1557673 (same saved file). Mouse TaqMan:
    "In brain TRPM3 and TRPM7 dominated and 19 other isoforms were detected"; "TRPV2 was the dominating isoform in all tested
    brain areas. Among the TRPVs only TRPV4 reached similar levels"; "strong signals were found for TRPV5 in kidney and TRPV6 in
    lung". Brain values for TRPV5/6 are in a figure, not in text: tissue-level mRNA, low. 
  - Not central: 40845591 (rat cochlear hair cells TRPV5), 17299139 (cochlea).
  - Hallam 1984 identified: PMID 6433890, Biochem J 221(3):897-901, doi 10.1042/bj2210897, PMC1144121. Human PLATELETS, quin2:
    "basal level near 100nM"; external Ca 1 mM. Upstream's source for one-way; not a central cell.
  Next: licences (copyright tool), direction sources in neurons/glia, UniProt entries, then write record sections 1-4.

- 2026-12-08T01:56:01Z Step 7. More sources read.
  - Connector full texts (saved pages/pubmed/fulltext_five_2026-12-08.json): PMC3158119 Bordbar 2011 FULL TEXT 39,117 chars:
    zero matches for calcium / Ca2 / Ca^ in the body text, so MAR11311's original reference (Recon3D's erythrocyte model paper)
    says nothing about calcium entry in its main text (supplementary reaction tables not read). PMC5854407 McGoldrick 2018 full
    text: structural; "constitutively active"; no brain/neuron. PMC5663639 (Lis 2007) and PMC2681372 (Na 2009): "PMC sent no
    full text" -> abstracts only. Catterall 2011: abstract only (same message earlier).
  - PMC4622934 Zheng et al. 2015 Neuron 88(2):277-88, doi 10.1016/j.neuron.2015.09.043, PMID 26494277, FULL TEXT: rat, FLIM of
    OGB-1; "in CA1 pyramidal neurons [Ca2+] dropped to 57 +/- 8 nM almost immediately outside the pipette tip"; "resting [Ca2+]
    in principal neurons was substantially lower than in neighboring astroglia"; astroglia groups "centered around 70-75 nM" and
    "120-130 nM" in slices, "a similar dichotomy in vivo". Gives the glial side of the gradient: astrocyte cytosolic Ca ~1e-7 M.
  - Europe PMC REST fullTextXML through read_public_page.py: all five timed out or 500 (transient, not refusals); the DOI search
    for Hallam answered 200 (saved pages/europepmc/fe6c3d3a97f1c7e8.txt). Not retried further since the connector supplied
    what PMC releases; the three without full text (Catterall 2011, Lis 2007, Na 2009) remain abstract-only.
  - UniProt flat files via read_public_page.py (rest.uniprot.org, 200): Q9NQA5 TRPV5 (saved pages/uniprot/d9f4b1c56ab3973b.txt),
    Q9H1D0 TRPV6 (a504a856b9fc7742.txt). Both: "Reaction=Ca(2+)(in) = Ca(2+)(out); Xref=Rhea:RHEA:29671"; TRPV5 "Homotetramer
    and probably heterotetramer with TRPV6"; "the current exhibits an inward rectification"; TRPV5 tissue: "at lower levels in
    testis, prostate, placenta, brain, colon and rectum" (PubMed:10945469, 11549322); TRPV6 tissue list has no brain. Licence in
    file: "Distributed under the Creative Commons Attribution (CC BY 4.0) License".
  - Copyright tool: Kunert-Keil 2006 and Bordbar 2011 CC BY 2.0 (PMC); Park 2025 "(c) 2025 The Author(s). GLIA published by
    Wiley" no licence type returned (unverified); Catterall 2011 "all rights reserved"; Na 2009 (c) APS; others not available.
  - Code read (worktree at 2961b5a5): curated pores MAR_CAV1/CAV3/ORAI write Ca2+ into NEURON_MAM01413c, MAR11311 writes into
    MAM01413c (generic cytosol) -> they are parallel routes, not the same node pair; pore_flux_inward_signs refuses "is
    reversible". human_gem_corrections.py: reaction_gene_rule may be corrected to empty; a "->" equation sets lower bound 0.
  - origin/main now 14dab53d; docs/open_decisions.md there has 0 mentions of MAR11311 (Part C/Part D not landed yet).
  Next: write the record (all sections), bib drafts, proposed rows CSV.

- 2026-12-08T01:57:23Z Step 8. UniProt flat files for the 13 CaV/ORAI genes read via read_public_page.py (all 200; saved in
  pages/uniprot/, one file per accession: O00555 CACNA1A 3f398e6e..., Q00975 CACNA1B ea25afd0..., Q13936 CACNA1C 2ef93b0a...,
  Q01668 CACNA1D f85f150d..., Q15878 CACNA1E 85c48d9b..., O60840 CACNA1F e49999e0..., O43497 CACNA1G 0840db80..., O95180 CACNA1H
  118b7ae8..., Q9P0X4 CACNA1I b9a5b803..., Q13698 CACNA1S 5547ae82..., Q96D31 ORAI1 8dee3a62..., Q96SN7 ORAI2 8d728926..., Q9BRQ5
  ORAI3 3e2710c2...). Every one of the 15 carries "Reaction=Ca(2+)(in) = Ca(2+)(out); Xref=Rhea:RHEA:29671" (Rhea's undirected
  form, the id upstream cites for TRPV5/6). CaV entries: "mediate the entry of calcium ions into excitable cells"; ORAI: "inward
  rectifying"; "Native CRAC channels most likely consist of hexameric ORAI heteromers". Tissue: CACNA1S "Skeletal muscle
  specific"; CACNA1F "skeletal muscle and retina"; CACNA1A, CACNA1I "Brain specific".
  Next: WRITE THE RECORD docs/records/2026-12/mar11311_calcium_channels_2026-12-08.md section by section.

- 2026-12-08T01:59:23Z Step 9. Record written through section 5 (0 findings, 1 sources/licences, 2 upstream, 3 references,
  4 genes vs 37a, 5 direction): docs/records/2026-12/mar11311_calcium_channels_2026-12-08.md. Next: section 6 (question 27
  table), 7 (owner options), 8 (refusals), 9 (relation to q29), bib drafts file, proposed rows CSV.

- 2026-12-08T02:01:40Z Step 10. Kumar 2017a/2017b/2018 abstracts read via connector (28235149 rat TRPV5; 28039038 mouse TRPV6;
  30194920 mouse Trpv1-6 qRT-PCR); none of the three is in docs/references.bib. Europe PMC REST search for 16 PMIDs answered
  200 (saved pages/europepmc/c75ece025069f2ee.txt): all 16 match PubMed fields. Record sections 6-11 written (question 27
  tables, owner options Q-A/Q-B/Q-C, refusals, relation to q29, corrections owed, bibliography). Next: write bib drafts file
  and proposed rows CSV, validate the CSV with parse_corrections, final read-through for the forbidden word.

- 2026-12-08T02:03:57Z Step 11. DONE. Written and checked:
  - record: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/mar11311_calcium_channels_2026-12-08.md (sections 0-11)
  - proposed rows: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/mar11311_calcium_channels_2026-12-08_proposed_rows.csv (3 rows, ruling cell
    "PROPOSED 8 December 2026, not ruled"; rows 1 and 2 are alternatives; parsed with parse_corrections: row 1 alone, rows 2+3)
  - bib drafts: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/mar11311_calcium_channels_2026-12-08_bib_drafts.bib (16 entries; author forenames
    checked against the saved PubMed records; all 16 confirmed against Europe PMC)
  - saved pages: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/mar11311_calcium_channels_pages/ (github/, pubmed/, europepmc/, uniprot/)
  Checks: every UniProt quotation found in the unwrapped flat files; one quotation corrected (Park 2025 correlation, "; Figure
  2b" restored); Kumar abstracts saved to pages/pubmed/kumar_abstracts_pubmed_connector_2026-12-08.md; the word that names a
  therapeutic compound does not occur in the record, the bib drafts, the rows or this log.
  Nothing committed, nothing outside the record, its pages and this log was written. No refusal; no unanswered permission
  request. Transient Europe PMC fullTextXML failures listed in the record's section 8 (Catterall 2011, Lis 2007, Na 2009 remain
  abstract-only). The record awaits the session's independent check; questions Q-A, Q-B, Q-C are the owner's.

## Fix pass after the independent check (started 2026-12-08T03:41:00Z)

- 2026-12-08T03:41:00Z Fix step 0. Model stated by the session's system prompt: Fable 5.2 (claude-fable-5-2); research may proceed.
  Read the record (471 lines), the check report (208 lines, 1 blocking + 11 minor), the proposed rows and this log. Plan:
  re-check each finding against its source, correct the record in place (it has been read only by the checker, not filed),
  add a section 12 listing the corrections. Next: git checks (tag commit, merge messages, RCTE id), then PubMed rerun.
- 2026-12-08T03:41:36Z Fix step 1. Git and repository checks, each confirming the check: v2.1.1^{commit} = 6812be2a5c15 (annotated tag;
  d7473020 "chore: version 2.1.1" is its ancestor) [minor 1 real]. RCTE_3295582 at build_neuronal_graph_variant.py lines 102, 146-163;
  RCT_3295579 is the reaction [minor 2 real]. "uncoupled Ca2+ entry is channel-mediated" and "antiporters and ATPases" are lines 6-8 of
  the message of 73e24a02; the saved PR 1033 body has "uncoupled Ca2+ influx is channel-mediated"; "UniProt RHEA:29671, PMIDs 11097838,
  19261737" is line 111 of the messages of 76e27b99 and 6ce747e6 [minor 5 real]. UniProt saved files: 44 lines
  "Reaction=Ca(2+)(in) = Ca(2+)(out); Xref=Rhea:RHEA:29671"; PhysiologicalDirection lines exist (4 in all) - to check they belong to other reactions.
- 2026-12-08T03:41:36Z Fix step 2. PubMed connector search_articles rerun of the record's query, max 100: total_count 75, 75 distinct PMIDs
  [blocking: "duplicates" is wrong, confirmed]. Saved batches hold 56 records (16+20+20), three not hits (4091795, 6426464, 6433890), so 53
  of 75; 22 hits not in batches = 3 with no connector record (30299658, 21204492, 21204506) + 5 known (28039038, 28235149, 30194920 saved in
  the Kumar file; 37940780, 22820212 read 28 November) + 14 with no saved screen [confirmed].
- 2026-12-08T03:41:36Z Fix step 3. Connector get_article_metadata for the 14 (43125269 24878626 22179751 22627147 23284718 20951692 20008516
  19349416 17299139 17234578 17035534 16998181 10945469 9681446) and 11549322 (UniProt's other tissue citation). Screened each abstract
  myself: none reports a TRPV5/TRPV6 current or calcium signal in a central cell; none on choroid plexus/ependyma/central vessels for
  either channel (19349416 names Klotho in choroid plexus and TRPV5 in kidney). 10945469 Mueller et al. 2000 Genomics 67(1):48-53,
  doi 10.1006/geno.2000.6203: "hECaC was highly expressed in kidney, small intestine, and pancreas, and less intense expression was
  detected in testis, prostate, placenta, brain, colon, and rectum" - relevant, human TRPV5 mRNA, brain tissue, method not named in the
  abstract (Nijmegen). 11549322 Peng, Brown, Hediger 2001 Genomics 76:99-109, doi 10.1006/geno.2001.6606: quantitative PCR of CaT1 and
  CaT2 in intestine, kidney, placenta; abstract does not mention brain. Next: save these abstracts to pages/pubmed, then Europe PMC.
- 2026-12-08T03:45:04Z Fix step 4. Europe PMC REST through read_public_page.py into pages/europepmc/ (03:41-03:45 UTC): ext_id lookup of
  30299658, 21204492, 21204506, 10945469, 11549322: 200. Title/abstract search (the check's query): 200. fullTextXML: PMC4622934 200
  (sha 1d6413a3..., same bytes as the check's copy), PMC3158119 200 (3dfcd7c0...), PMC1557673 200 (13b12f7a...), PMC5854407 HTTP 500
  (transient), PMC12436994 timed out (transient). Next: repeat the two transient ones after a wait, then read the saved answers.
- 2026-12-08T03:48:15Z Fix step 5. Saved the search result, the 14 screened abstracts, Peng 2001 and the Dong sentence to
  pages/pubmed/trpv_search_completion_pubmed_connector_2026-12-08.md. Read the Europe PMC answers:
  a23589ccdd202a15.txt (ext_id): 30299658 Kozak and Rychkov 2018 chapter "Electrophysiological Methods for Recording CRAC and TRPV5/6
  Channels" in "Calcium Entry Channels in Non-Excitable Cells"; 21204492 Plant and Strotmann 2007 chapter on TRPV4; 21204506 Earley,
  Reading, Brayden 2007 chapter on TRP channels in vascular function (both in "TRP Ion Channel Function in Sensory Transduction and
  Cellular Signaling Cascades"); none a primary report of TRPV5/6 in a central cell. 10945469 and 11549322 fields match PubMed.
  ce562254eb496135.txt (title/abstract search): hitCount 42, 38 in PubMed's 75, four preprints (PPR1137532 posted 24 Dec 2025, vitamin D
  receptor review; PPR1229533 posted 30 Dec 2025 and PPR246111 2020, C. elegans osm-9; PPR133047 2019, preprint of Park SY 2020). None
  cited. Licence elements (JATS permissions): Zheng 2015 CC BY 4.0; Park 2025 CC BY 4.0 (after one repeat of a timeout); Bordbar 2011 and
  Kunert-Keil 2006 CC BY 2.0 with the BMC sentence. PMC5854407 HTTP 500 at 03:42 and timed out at 03:45 UTC: transient, still unverified.
  Park 2025 XML: nine epilepsy-surgery patients, five TLE with HS, four No HS (Lennox-Gastaut, West, two lateral TLE) [minor 3 real].
  Kunert-Keil XML: "mRNA expression of 22 TRP channels"; "In brain TRPM3 and TRPM7 dominated and 19 other isoforms were detected" [minor 6 real].
  Dong full text (connector, PMC3857022): "Primer pairs were previously found to positively detect the 28 TRP mRNAs in mouse brain tissue
  [37]" [minor 7 real; reference list not returned, ref 37 unidentified]. Kumar 28235149 abstract: "We detected TRPV5 mRNA expression",
  method not named [minor 11 real]. No text addressed to an AI assistant on any page.
  FINDING OF THE CHECK THAT IS PARTLY WRONG (minor 9): the check says none of the 15 UniProt files carries a physiological-direction line
  for RHEA:29671. Four do: ORAI1 Q96D31 (two annotations, lines 415 and 425 of 8dee3a62fddf8a1d.txt), ORAI2 Q96SN7 (line 192 of
  8d72892651124492.txt), ORAI3 Q9BRQ5 (line 135 of 3e2710c228af76bd.txt): "PhysiologicalDirection=right-to-left; Xref=Rhea:RHEA:29673",
  i.e. Ca(2+)(out) to Ca(2+)(in). The ten CaV and two TRPV entries carry none. "Rhea's convention" stays unsourced and is removed;
  the UniProt lines are cited. Next: edit the record (sections 0, header, 1, 2, 4, 5, 6, 7, 8, 11, new 12), the csv row 3, the bib draft.
- 2026-12-08T03:50:53Z Fix step 6. Record corrected in place by anchored replacements (script P1_fix_work/edit1.py; the record as it stood
  before the fix is P1_fix_work/record_before_fix.md): header (tag commit, checked/corrected note), section 0 items 4 and 5, section 1
  (PubMed row, four licence cells, McGoldrick), sections 2-5 (merge-message attributions, RCTE id, ORAI wording, rectification, UniProt
  direction lines in place of "Rhea's convention"), section 6 (search paragraph rewritten; Kumar method cell; Dong sentence; Park
  patients; Kunert-Keil reweighed; Mueller 2000 row added; UniProt row marked not independent; summary paragraph), section 7 (Q-A iii,
  Q-B a, Q-C a and c), section 8, section 11, new section 12 listing every correction. Next: csv row 3, bib draft for Mueller 2000 and
  licence notes, line to the check report, final read-through.
- 2026-12-08T03:51:33Z Fix step 7. Proposed rows csv: row 3 only, cells source_2 and note (ORAI direction lines in place of "inward
  rectifying"; "Rhea's convention" removed); parsed with csv: 4 lines, 9 cells each, rows 1-2 unchanged. Bib drafts: 17 entries
  (muller2000molecular added; licence notes of Zheng, Park 2025, Bordbar, Kunert-Keil, McGoldrick; Park patients; Kunert-Keil reading).
  Check report: section 5 added (minor 9's "none carries a physiological-direction line" is wrong for the three ORAI entries; evidence
  given). Backups of the csv and bib as they stood are in P1_fix_work/. Next: final read-through of the changed passages, the excluded
  word, parse_corrections on the csv.
- 2026-12-08T03:52:38Z Fix step 8. Re-screened the 53 first-pass records in trpv_search_batch1-3.json (titles and the sentences naming brain,
  endothelium, choroid plexus or either channel). FOUND TWO SCREENED HITS THAT BEAR ON QUESTION 27 AND WERE NOT CARRIED INTO THE TABLES
  (neither is in the check's findings):
  - PMID 12765696, Hirnet et al. 2003, Cell Calcium 33(5-6):509-18, doi 10.1016/s0143-4160(03)00066-6 (Homburg; batch2): mouse TRPV6,
    "No transcript expression was detected in poly(A)+RNA isolated from heart, brain, intestine, esophagus or aortic endothelial cells."
    Against TRPV6 in mouse brain tissue and in aortic endothelial cells. Abstract only (no PMCID).
  - PMID 11744752, Hoenderop et al. 2001, J Physiol 537(Pt 3):747-61, doi 10.1111/j.1469-7793.2001.00747.x (Nijmegen; batch3):
    "RT-PCR analysis demonstrated that ... kidney and brain only express ECaC1 and stomach solely ECaC2." For TRPV5, against TRPV6, brain
    tissue; species of the tissue not named in the abstract. Connector full-text tool for PMC2278984: "PMC sent no full text" (abstract only).
  Europe PMC ext_id lookup for both (pages/europepmc/98d6813e4da8f22a.txt, 200, 03:52 UTC). Other first-pass hits looked at again and
  not relevant: 29372030 and 22396165, 18591743 (Klotho in choroid plexus; TRPV5 renal or in dendritic cells), 20530112 (SGK1 review lists
  TRPV5,6 among regulated channels, no localisation), 38211841 (review), 32106372 (no TRPV5/6 in abstract). Next: add the two rows, two
  bib drafts, section 12 addendum.
- 2026-12-08T03:53:25Z Fix step 9. Europe PMC fields for 12765696 and 11744752 match PubMed (Europe PMC lists no PMCID for 11744752, PubMed gives
  PMC2278984; noted in the bib draft). Record: Hoenderop 2001 row in the TRPV5 table; Hirnet 2003 and Hoenderop 2001 rows in the TRPV6
  table; summary paragraph, Q-C (a)(b)(c), sections 0, 8, 11, 12 updated. Bib drafts: 19 entries. Saved-page file and check report each
  have a paragraph on the two. Next: final greps and read-through.
- 2026-12-08T03:53:36Z Fix step 10. DONE. Blocking finding resolved (counts corrected, all 75 hits screened and saved, three chapters read in
  Europe PMC, Europe PMC search run, Mueller 2000 row and draft, UniProt row and section 8 amended); all eleven minor findings corrected;
  minor 9's sub-claim about UniProt direction lines shown wrong in the check report's new section 5. Beyond the findings: Hirnet 2003
  and Hoenderop 2001 rows added. Files written: the record, its proposed rows (row 3), its bib drafts (19 entries), pages/europepmc (7 new
  files with sidecars), pages/pubmed/trpv_search_completion_pubmed_connector_2026-12-08.md, the check report (appended section 5), this
  log. Nothing committed; no code, configs, decisions, preregistration or study sheet touched. No refusal; no unanswered permission
  request; no text addressed to an AI assistant. Still open: McGoldrick 2018 licence (PMC5854407 fullTextXML HTTP 500 at 03:42, timed out
  03:45 UTC; to repeat); full texts of Catterall 2011, Lis 2007, Na 2009, Mueller 2000, Peng 2001, Hirnet 2003, Hoenderop 2001; Dong 2012
  reference 37; the Concise Guide. The excluded word occurs in none of the files written.
