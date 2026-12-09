# sort_batch1 progress log (licence re-check, 8 December 2026, Opus)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). The working log (scratch `sort_batch1.progress.md`) of sort pass 1 (of
> five) of the Crossref licence re-check of 8 December 2026 (`licence_recheck_crossref_2026-12-08.md`), on Opus 5.5
> (`claude-opus-5-5`) at the owner's word; finished. The filing note of `licence_recheck_crossref_2026-12-08.md` says
> what is applied (nothing), which questions to the owner are open, and where each scratch path named here is filed.

Task: in 15 files of the worktree record-answers-1208, find every passage stating or implying a published work's licence is unverified / owed / TDM-only / "Crossref's record holds no licence", or relying on later verification. Read-only in the repository.

## Step 1 (start)
- Created scratch dir; counted lines in the 15 files (16,725 lines in all).
- Next: grep each file for licence-related wording (licen[cs]e, unverified, tdm, Crossref, owed, verify) and read the hits in context.

## Step 2: docs/data_sources.md lines 1-40 read
- Rows 8-40 are datasets/databases/agency pages (Human-GEM, HPO, ChEMBL, OLIDA, GPCRdb, BRENDA, EMA, AEMPS, Health Canada, HPRA/MHRA/TGA, ANSM, PMDA, OmniPath, GTEx, HPA, GEO, CELLxGENE, Orphadata).
- Candidate hits: line 22 (Health Canada monographs: "a saved copy of the page is still owed"; web page) ; line 23 (TGA "Still unread", partly verified; web page); line 27 OmniPath "per-resource check is owed" (dataset); line 15 ChEMBL MCP "release is unverified" (not licence -> not_about); line 37 Siletti aggregate loom "states no licence of its own" (dataset); line 35 Kang 2023 paper licence verified via Europe PMC (verified_already; dataset row GSE217837).
- Next: read lines 41-137.

## Step 3: docs/data_sources.md lines 41-90 read
- Line 47: Cholesterol Treatment Trialists' Collaboration, Lancet 2026, doi 10.1016/S0140-6736(25)01578-8, PMID 41655587: licence cell "quotes and figures only, with the citation; nothing redistributed" - no licence named (implied unknown) -> candidate published_work, unverified.
- Line 57: Fenckova 2019 (doi 10.1016/j.biopsych.2019.04.029, PMID 31272685): CC BY-NC-ND 4.0 verified, Crossref vor licence from 14 May 2019 recorded -> verified_already.
- Line 52 RGD (registry only, own page unread; dataset). Line 43 ClinicalTrials terms page not read (dataset/web).
- Line 63 Al-Qassabi figshare dataset "CC BY 4.0" bare (dataset; not flagged unverified).
- Next: read lines 91-137.

## Step 4: docs/data_sources.md lines 91-137 read (file done)
- Published-work candidates: 95 Lombardo 2018 (TDM-only Crossref; permission required); 96 Benet 2011 + Hosey 2016 ("not re-examined ... probably applies"); 98 Paixao 2012 + Uchimura 2010 (not open access, not checked); 101 Casey 2010 (+Theillet 2014) via BioNumbers "unverified"; 107 Hodgkin & Katz 1949 "licence unverified"; 112 Fagerholm 2022 preprint (API field only, "Not read as prose"); 117 Lynn 2025 (article: Crossref only TDM; PubMed record "Published by Elsevier Ltd."); 118 PET occupancy sources "the rest abstract-only and unverified"; 119 de Greef 2011 "licence unverified"; 126 Grimwood & Hartig 2009 "licence unverified"; 129 Blohm 2014 Negatome article (self-contradicting JATS sentence) + Negatome data "licence unverified"; 134 papers cited by Open Targets statements ("whose own terms were not read").
- Verified_already hits: 57 Fenckova 2019, 113 Langthaler 2023, 114 Kazmi 2026, 115 Wang 2014 (Crossref TDM only, copyright line verified), 116 Ryu 2019 (same).
- Datasets/web: 22 Health Canada terms page copy owed; 23 TGA pages unread; 27 OmniPath per-resource check owed; 37 Siletti loom no licence; 43 ClinicalTrials terms page unread; 52 RGD own page unread; 94 CPIC data usage policy unread; 128 SABIO-RK unverified.
- Next: look up DOIs for Lombardo 2018, Benet 2011, Hosey 2016, Paixao 2012, Uchimura 2010 in the repo (references.bib, exposure_sources records), then grep label_source_review.md.

## Step 5: data_sources.md section written
- 31 locations in work/ds.json, merged into sort_batch1.json (partial).
- DOIs from docs/references.bib: lombardo2018trend 10.1124/dmd.118.082966 (PMID 30115648); benet2011bddcs 10.1208/s12248-011-9290-9 (21818695); hosey2016bddcs 10.1208/s12248-015-9845-2 (26589308); uchimura2010prediction 10.1002/bdd.711 (20549836); paixao2012prediction 10.1016/j.ijpharm.2012.03.019 (22449410).
- Next: docs/label_source_review.md (448 KB) - read around licence lines in chunks.

## Step 6: label_source_review.md lines 151, 228, 550-606 (section 11), 693, 870-885 (13.4 table), 945-972 (13.5/13.6), 1058-1100 (13.9) read
- 151 TWOSIDES "data files carry no licence" (dataset). 11.2 table: CTD legal notice not read (dataset); OffSIDES/TWOSIDES none stated (dataset).
- 881 KLIFS "no licence sentence found" (dataset); 882 DrugBank, PDSP Ki, Drug Target Commons "unverified" (databases); 880 ASD all rights reserved (database).
- 955: "tables of Lombardo et al. and Benet et al. are not licensed for redistribution" ... "now negative rather than unknown" (13.9) - Lombardo and Benet published works.
- 13.9: Lombardo 2018 - "The only licence Crossref records for the article is a text-and-data-mining licence"; OpenAlex bronze license null. -> tdm_only_recorded.
- Next: lines 1480-1500, 1720-1790, 2484-2495, 2755-2770.

## Step 7: label_source_review.md lines 1405-1500 (15.3, 15.5), 1720-1790, 2476-2500, 2750-2790, 3354-3377 (30.8), 3479-3692 (32-36), 3693-3767 (37) read
- 1413 (15.3) Lombardo permission refusal discussion (relies on permission still owed). 1497 CPIC vs "which the Lombardo table is not" (permissive).
- 2486 HMDB licence to be verified before redistribution (database). 2496 eQuilibrator licence unverified (software).
- 2778 dmd.aspetjournals.org and marketplace.copyright.com (Lombardo permission routes) refused/unread, for the owner.
- 3365 Zou et al. 2025 AAPS J doi 10.1208/s12248-025-01035-8 PMID 40021548: "not open ... no licence recorded"; erratum doi 10.1208/s12248-026-01256-5 PMID 42209871 "PubMed holds no copyright metadata".
- 3617 AZ PheWAS portal licence not read (dataset).
- 3632 CTT Lancet 2026 read via PubMed (PMC7619005) - no licence recorded (second-source note for data_sources line 47).
- 3686 Fenckova licence (Crossref etc.) verified_already.
- 37: unverified Kuhn 1996 (3722, doi 10.1210/mend.10.12.8961278), Leopoldt 1997 (3723, 10.1007/pl00005044), Hill 1997 (3724, 10.1016/s0031-6997(24)01328-0), Fukami 2018 (3729, 10.1111/cen.13496), Parma 1995 (3730, 10.1210/mend.9.6.8592518); summary 3732.
- Next: label_source_review.md lines 3768-4914 (38, 38a, 39-49).

## Step 8: label_source_review.md finished (sections 38-49 read around every licence/Crossref/unverified line)
- 39 locations in work/lsr.json; merged.
- Key new published-work hits: Zou 2025 + erratum (3365); Kuhn/Leopoldt/Hill/Fukami/Parma (3722-3735); Mondillo 2005 (4052, 4094); Zhu 1994 (4054, verified later at 4056); Liao 1990 (4055); Panula 2015 (4240); Concise Guide 2021/22 (4296); GRAC editions (4325); Yamamoto 2017 (4675, stated without route); Yao 2021 (4769, PubMed record only). Verified_already: Sunahara 1996 (4115, "Crossref registers no licence"), Dessauer 2017 (4487), Langthaler (3811), Fenckova (3686).
- Next: docs/membrane_potential_constants.md.

## Step 9: docs/membrane_potential_constants.md read at every licence/copyright/verify line (236-300, 340-356, 90-100)
- One hit: line 262 Hodgkin & Katz 1949 "licence not verified ... stays unverified". Dusterwald 2018, Um 2021, Raimondo 2015, Alvarez & Latorre 2017 verified from JATS (not recorded as hits).
- Next: docs/preregistration.md.

## Step 10: docs/preregistration.md grepped (licen/unverif/verif/Crossref/TDM/owed/copyright/CC BY) and hits read in context
- 2938 Salgado-Mozo 2023 "licence not verified on a licence sentence" (bib note records Crossref vor CC BY-NC-SA 4.0 from 6 June 2024).
- 3424 Kang 2023 islet nuclei "of unverified licence" (dataset; verified 28 Nov in data_sources line 35).
- 3568 GENCODE licence row and GTEx "recorded as unverified" owed (datasets).
- Next: docs/open_decisions.md.

## Step 11: docs/open_decisions.md (960 KB) - every 'licen' occurrence extracted with +-350 chars (work/od_licence_windows.txt, 64 windows) and every unverif/Crossref/TDM/rights-reserved occurrence away from them (work/od_other_windows.txt, 13, none about licences) read
- Hits: 9.54 G2P (corrected, verified); 9.76 Siletti loom; 9.79 Mondillo; 9.88 IntAct (verified later); 9.91 Negatome + Blohm article; 9.94 RGD; 9.97 Diel/Gao/Zimmermann licences owed (bib notes record Crossref vor CC BY 4.0) + all Consensus-read articles owed; 9.99 Karnik (verified); 9.100 Fagerholm (no verification needed) + Langthaler (verified); 9.113 Silver & Erecinska (PMC record); 9.117 new label route licence owed; 9.123 17 corpus papers (licences from Europe PMC field), Kern 2026 supplement and Umemori 2022 supplements unverified; 9.132 GENCODE/GTEx; 9.155 HPA; 9.164 OmniPath.
- DOIs from references.bib for Diel/Gao/Zimmermann, Karnik, Silver, Friden 2009/2011, Culot, Sato.
- Next: docs/exploration_queue.md.

## Step 12: docs/exploration_queue.md grepped and hits read (240-280, 320-352, 498-510, 575-584, 1460-1468, 1616-1660)
- Hits: 244 iPTMnet (dataset, contradictory licence pages); 273 Goldbeter & Koshland 1981 "licence unverified on PubMed, PMC, Crossref and OpenAlex" (bib note: Crossref carries none); 327 item 5 four papers "None of the four is open access" (Kapur 2000, Meyer 2004, Ludden 1991, Ghabrial 1994); 506 Gilfillan 2008 licence from PMC copyright record only; 581 Casey 2010 via BioNumbers "licence unverified"; 1465 CPIC policy unread (dataset); 1653 licence sentences owed for the rat regional papers.
- Next: docs/development_sessions.md.

## Step 13: docs/development_sessions.md grepped (licen/Crossref/TDM/unverif/copyright/open access) and hits read
- Hits: 89 Siletti loom; 145 RGD; 146 Opus licence readings need recheck; 272 Panula 2015 licence unverified; 487 Fenckova (verified); 495 Zou 2025 not open access. 624-628 Goldbeter/Needham "Unverified" = citations, not licences (skipped).
- Next: docs/item37_rulings_draft_2026-11-13.md.

## Step 14: docs/item37_rulings_draft_2026-11-13.md grepped and hits read (872-880, 915-926, 1106-1137, 1908-1916, 2017-2027)
- Hits (all datasets): 877 GENCODE no licence; 920 GTEx unverified; 1112 PubChem depositor licences to verify; 1135 Kang nuclei "licence is unverified" (verified 28 Nov elsewhere); 2025 GENCODE/GTEx owed. 1913 and 2021 "unverified" are about values/identifiers, not licences.
- Next: the eight docs/records files.

## Step 15: allele_perturbations.md, pathway_test_options.md, steady_state_readout_alternatives.md grepped and hits read
- allele 132 G2P "not yet verified" corrected (dataset, verified_already); pathway 155 Pan-UKB, 158 gnomAD/Genebass/nSIDES licence not verified (datasets); steady 175 DrugBank licence to verify first (dataset); steady 414 "Not verified and therefore not cited" is about citations (skipped).
- Next: blood_to_plasma.md, hiemke2018_agnp.md.

## Step 16: blood_to_plasma.md (whole file) and hiemke2018_agnp.md (whole file) read
- blood_to_plasma: 9 "behind subscriptions"; 74 "licences of the articles themselves were not verified" (Uchimura 2010, Paixao 2012; Paixao 2009 named as source of Rb).
- hiemke: 7 "Licence: not verified"; 34 Crossref "No license field"; 35 OpenAlex cc-by label not verified; 48 Update 2026 not open access; 61 Licence section (Crossref none).
- Next: relation_timescale_ordering_2026-10-26.md.

## Step 17: relation_timescale_ordering_2026-10-26.md source list (lines 258-438) read in full
- 26 locations: [N1]-[N4], [N10], [N17], [N22] "no open licence (Europe PMC field empty; no statement in PubMed)"; [N8], [N13], [N16], [N23] "not verified; publisher copyright presumed"; [N7], [N9], [N14], [N21] "not verified"; [N12], [N15], [N18], [N19] licence = PubMed copyright statement only; addition of 6 Nov 2026 (line 423) restates [N7] [N21] [N14] [N13] [N8] [N16] [N23]. Verified [N5], [N6], [N11], [N20], [N24] not recorded.
- Next: endosomal_nhe_literature_2026-11-07.md.

## Step 18: endosomal_nhe_literature_2026-11-07.md read: licence summary (286-300), all 16 embedded BibTeX notes (lines 403-606, licence clauses extracted), closing list (612-620)
- 20 locations: summary lines 290 and 294; 16 entries (Nakamura 2005, Ohgaki 2008, Morrow 2008, Garbern 2010, Deane 2013, Ouyang 2013, Kondapalli 2013, Kucharava 2020, Lizarraga 2021, Pescosolido 2021, Lee 2022, Ilie 2019, Gao 2025, Lasky-Su 2008, Markunas 2010, Zhang-James 2019), every one with licence from metadata only (unverified); UniProt and Reactome unverified here (datasets).
- All 15 files now covered. Next: fill second sources by searching label_source_review.md and data_sources.md for every DOI/PMID; then final JSON.

## Step 19 (8 December 2026)
- Patched second_source_recorded for 24 locations from the DOI/PMID cross-search: CTT, Lombardo, Benet, Hosey, Paixao, Uchimura, Casey, Hodgkin & Katz, Fagerholm, Lynn, Blohm, Zou, Panula, Concise Guide, Yamamoto (both sides), Umemori.
- Added label_source_review line 3977, Lynn 2025 ('NOT open access'). Total is now 194 locations.
- Wrote the final notes, re-ran merge.py and wrote the final sort_batch1.json.
- Next: return via StructuredOutput. The pass is done.
