# sort_batch2 progress log (licence re-check, batch 2), 8 December 2026

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). The working log (scratch `sort_batch2.progress.md`) of sort pass 2 (of
> five) of the Crossref licence re-check of 8 December 2026 (`licence_recheck_crossref_2026-12-08.md`), on Opus 5.5
> (`claude-opus-5-5`) at the owner's word; finished. The filing note of `licence_recheck_crossref_2026-12-08.md` says
> what is applied (nothing), which questions to the owner are open, and where each scratch path named here is filed.

Pass on Opus by the owner's instruction of 8 December 2026. Read-only in the worktree
/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208.

## Step 1: setup
- Created output directory; counted lines of the 30 target files (about 8,500 lines in total).
- Next: grep each file for licence wordings (licen[cs]e, Crossref, tdm, text and data mining, unverified, CC BY, copyright, open access), then read context around each hit.

## Step 2: four November records read (grep hits + context)
- exploration_item7_design_2026-11-20.md: lines 210, 305 "The BioNumbers licence stays unverified" / "licence unverified" -> BioNumbers database (dataset_or_database), state unverified. Line 3 is a model flag, not licence.
- item931_second_agency_2026-11-24.md: lines 55-57 and 122: HPRA, MHRA, TGA reuse terms "unverified" (agency web pages, web_page_or_other); Health Canada terms quoted in row 9.31; line 87 "licence withdrawn in 1997" is a marketing licence (not_about_this_work).
- literature_bias_2026-11-20.md: line 276 "No licence was verified for any paper" (all 38 cited works; published works, unverified, no DOI in the passage); lines 58 and 274 NCBI gene-to-PubMed table licence unverified/unchecked (dataset). Lines 17/23 Crossref = bibliographic records only (no licence statement). Fable verification addendum (line 285ff) says nothing on licences.
- prazosin_atc_2026-11-24.md: line 26 licences of WHO ATC index and RxNorm/RxNav not verified (databases).
- Next: open_decision_triage_2026-11-24.md and phosphosite_opposite_effects_2026-11-07.md.

## Step 3: open_decision_triage_2026-11-24.md and phosphosite_opposite_effects_2026-11-07.md read
- triage: line 155 and 253 IntAct licence "unverified" in row 9.88 now false (data_sources.md line 72 CC BY 4.0) -> dataset, verified_already; line 197 GPCRdb CC BY 4.0 (dataset, verified_already); line 255 Negatome "files and licence" owed, moot (dataset, pending_or_owed); line 258 RGD licence owed / unverified (dataset); line 268 "unverified ICLR entries" = peer review (not_about_this_work); line 293 9.130 "the source search and licences (a Fable pass)" owed on resumption (sources not yet chosen; pending_or_owed); line 314 GENCODE and GTEx licence rows owed (datasets).
- phosphosite: table lines 19-22: SIGNOR verified (dataset), OmniPath per-resource (dataset, verified_already per listing), PhosphoSitePlus "Not read on the provider's site ... licence known only at second hand" (dataset, unverified), iPTMnet "Contradictory, so unverified" (dataset); line 151 same iPTMnet. Embedded bib: losurdo2026signor (10.1093/nar/gkaf1237, PMID 41243950) note says only "Open access; Europe PMC isOpenAccess Y" (no licence named); hornbeck2015phosphositeplus (10.1093/nar/gku1267, PMID 25514926) note "The full text carries no licence sentence" -> paper licence unverified.
- Next: December files, starting with answers_cyclase_sheet_2_58_to_65 main record (108 hits).

## Step 4: answers_cyclase_sheet_2_58_to_65_2026-12-08.md lines 1-420 read
- line 9: Warner et al. 1995 licence page cited in No. 61 is another paper's Crossref record (check round 2 point) -> Warner 1995, the licence statement relies on a wrong page.
- line 127 and 219: Xie et al. 2012 (Sci Signal, 10.1126/scisignal.2002922, PMID 22932702): "no open licence found"; "Crossref's record has no licence field" -> no_crossref_licence_recorded.
- line 246-248: Posner et al. 1999 (10.1074/jbc.274.43.31087, PMID 10521509): Crossref CC BY 4.0 vor from 3 Oct 2020, "Crossref's record only".
- line 271: SIGNOR CC BY 4.0 verified (dataset).
- line 317-319: Diel et al. 2006 JBC: Crossref CC BY 4.0 vor, "verified on Crossref's record only".
- line 323-325: Tang and Gilman 1991 (PMID 1962211): "Licence: none found ... Crossref's record has no licence field".
- line 329: Taussig, Quarmby, Gilman 1993 (PMID 8416978): "licence under No. 60".
- line 348: Olianas et al. 1998 (PMID 9603229): "Wiley's terms on Crossref's record ... not open".
- line 365-366: Avidor-Reiss 1997 (9030567), Nevo 1998 (9687584), Rhee 1998 (9751186): "PubMed's copyright tool has no statement for any of them; not looked for further".
- line 374-375: Li et al. 2013 (PMID 23637188): Crossref CC BY-NC-SA 4.0 vor, "Crossref's record only".
- line 382: Khanppnavar 2024 "saved copy, CC BY 4.0" (verified).
- line 407-410: Diel 2006 rows stand "under (b) read by the article's licence" (relies on the licence).
- Next: lines 420-700.

## Step 5: answers_cyclase_sheet_2_58_to_65_2026-12-08.md lines 420-1110 read
- No. 60: Khanppnavar 2024 CC BY 4.0 read in article (verified); Steiner 2006 (PMID 15925485) "no open licence found ... Elsevier's text-mining licence only" (tdm_only); Taussig 1993 (10.1016/S0021-9258(18)54106-5) Crossref CC BY 4.0 vor from 14 Oct 2020 "Crossref's record only".
- No. 61: Gao and Gilman 1991 "no licence found" (and No. 65: Crossref no licence field; OpenAlex none); Zimmermann and Taussig 1996 Crossref CC BY 4.0 vor "Crossref's record only"; Warner 1995 Elsevier tdm only (page cited is another paper's, per check round 2); Olianas 2013 (PMID 22456324, 10.1159/000335208) Crossref CC BY-NC 3.0 vor vs PubMed "Copyright 2012 S. Karger AG" and Europe PMC not OA: "Not settled"; Belevych 2001 (PMID 11691864) PubMed "The Physiological Society 2001"; Iniguez-Lluhi 1992 (PMID 1429682) and Ueda 1994 (PMID 8308009) Crossref CC BY 4.0 vor "Crossref's record only".
- No. 62: Jiang 2013 (PMID 23229509, 10.1124/mol.112.082446) "Copyright 2013 ASPET, no licence"; Mons 1998 (PMID 9555042) PubMed "Copyright 1998 Elsevier".
- No. 64: Posner 1999 again (Crossref only); Wang 2017 (PMID 28687610) "(c) FASEB", Stewart 2014 (PMID 24421401) "(c) FASEB".
- No. 65 (lines 865-1007): Jiang 2007, Jiang 2008, Diel 2006, Gao 2007, Zimmermann and Taussig 1996 "verified on Crossref's record only", "not verified to the standard of a quoted licence sentence"; Europe PMC isOpenAccess N and PubMed copyright ASBMB for Jiang 2008 disagree; outcome under reading 2 "if Crossref's field is accepted as verifying the licence"; Gao and Gilman 1991 no licence.
- Closing lines 1053-1059: summary of licences (Baker 1999 "Copyright 1999 Society for Neuroscience"); line 1080 and 1094-1095 summary and fix table.
- Next: find DOIs for these works (references.bib, bib drafts), then the check rounds and progress logs of this record.

## Step 6: DOIs looked up, entries written
- DOIs found in docs/references.bib and docs/records/2026-12/*_bib_drafts.bib by PMID (helper tools/bibidx.py). Taussig 1993, Iniguez-Lluhi 1992 and Ueda 1994 have no doi field; their DOIs come from the bib draft notes (Crossref/Europe PMC): 10.1016/s0021-9258(18)54106-5, 10.1016/s0021-9258(18)50106-x, 10.1016/s0021-9258(17)41792-3.
- Entries appended to sort_batch2.entries.jsonl: November records (25) and the cyclase answers record (58). Line 9 (Warner 1995 page) held until check round 2 is read.
- Next: answers_cyclase_sheet check_round1, check_round1.progress, check_round2, fix_round1.progress.

## Step 7: cyclase check_round1.md and check_round1.progress.md read
- check_round1: line 26 Khanppnavar licence sentence (verified); line 33 Crossref fields "as stated"; lines 52-81 B1 (Diel, Gao 2007, Zimmermann, Jiang 2008 CC BY 4.0 vor "verified on Crossref's record only"); lines 92-102 six sources "Licence not verified" + PubMed copyright statements; Steiner/Warner/Posner/Tang keep "not verified"; line 181 table.
- check_round1.progress: lines 10, 19, 22 (Taussig 1993 Crossref vor CC BY 4.0; Xie 2012 none; others as stated, incl. Boran 2011 whose bib entry has Elsevier tdm only), 27.
- 23 entries appended.
- Next: check_round2.md and fix_round1.progress.md of the cyclase answers.

## Step 8: cyclase check_round2.md and fix_round1.progress.md read
- check_round2: lines 33-49 (PubMed copyright statements; five JBC Crossref CC BY 4.0 vor beside Elsevier tdm; Posner vor; Tang no field; Steiner tdm; OpenAlex), 68, 83-93 (Warner 1995's right Crossref record: two Elsevier tdm entries, no open licence), 120-123 (Avidor-Reiss/Nevo/Rhee short of routes), table 138-146.
- fix_round1.progress: lines 6, 8, 11, 15, 16, 18, 19, 22. Note: Baker 1999 is given PMID 10407040 here, 9870949 in its bib entry.
- Entries appended (16 + 13). Added main-record line 9 (Warner page) entry.
- Next: answers_item21_sheet_10_to_23 (.md, check_round1, check_round2).

## Step 9: answers_item21_sheet_10_to_23_2026-12-08.md read; triage re-scan
- item21 10-23: header licence table lines 69-75 (Human-GEM, UniProt verified datasets; Reactome export unverified; Kempson 2014 and Gong 2018 CC BY verified in full text; Zhou 2012, Lehre 2011, Tiedje 2010, Gomes 1999, Larsen 1978, Meier 2002 "no open licence stated"; Neels 2008 and Simmons-Willis 2002 Crossref no licence field; Yamamoto 2000 Crossref tdm only; four JBC papers Wang 1999, Grishin 1998, Eskandari 1997, Matskevitch 1999 Crossref CC BY 4.0 vor + Europe PMC "cc by", article page not read, route left for the owner); lines 136, 231, 412, 480, 593, 605, 754, 888, 920. 28 entries.
- Broader re-scan (not verified / rights / owed) of processed files: triage line 187 (Lombardo permission request, pending) and 276 (Reactome exports "CC0") added.
- Next: item21 10-23 check_round1 and check_round2.

## Step 10: item21 10-23 check rounds; answers_item21_sheet_24_to_36_2026-12-08.md read
- item21 10-23 check_round1: line 31 Reactome unverified (dataset), 51-53 Kempson/Gong/Human-GEM/UniProt verified, 133-136 three JBC abstracts "not verified", Crossref for Wang 1999, "same check is owed for the other two" (Grishin, Eskandari). check_round2: line 25 four JBC Crossref vor CC BY 4.0 confirmed; line 60 Neels/Yamamoto "the fix pass owes the check". 10 entries.
- item21 24-36: head licence section lines 72-143 (method statement line 82-84: Crossref "never as the verification by itself"; route-a verified works; rights-line table 109-114; "not verified by a sentence" 121-126; "unverified" 133-143 with Crossref no field / tdm only); in-text "licence: head table" tags (164 ... 828) and verified sentences; correction B2 line 928. 73 entries. DOIs from references.bib; no DOI in the repository for Peng and Petersen 2019, Alanay 2014, Sharkia 2019, Dode 2005.
- Next: item21 24-36 check_round1 and check_round2.

## Step 11: item21 24-36 check_round1 and check_round2 read
- check_round1: line 8 and B2 (114-136): copyright-tool answers per PMID; Timney "no licence type"; fix asks routes and DOI for those still without a licence; line 159 Paine 1975 "to be asked with B2"; line 209 table. Line 33 gives DOIs for Peng and Petersen 2019 (10.1016/j.tins.2019.09.003), Alanay 2014 (10.1002/ajmg.a.36248), Sharkia 2019 (10.1002/ajmg.a.61168), Dode 2005 (10.1074/jbc.m506181200); filled into earlier entries.
- check_round2: line 17 tables agree; 68-77 six stay "not verified by a sentence" (Yu, Levy, Dode, Antonenkov, Hanna, Collins); 78-83 four full texts owed again; 84-88 McGilvray CC BY, Lissandron 2010 unverified beyond the PNAS open access line.
- 24 entries appended.
- Next: mar11311 sheet 5-9 (.md, check_round2, check_round3, fix_round1.progress).

## Step 12: mar11311 sheet 5-9 (.md, check_round2, check_round3, fix_round1.progress) read
- Main: UniProt and Human-GEM verified (datasets); Catterall 2011 (10.1101/cshperspect.a003947) "Copyright 2011 CSHL Press; all rights reserved" (PubMed tool only); Zeng 1997 (10.1006/exer.1996.0186) and Jilka 1977 (10.1016/0005-2736(77)90208-5) "Unverified after four routes", Crossref tdm only; lines 335, 508, 532, 533.
- check_round2: 49, 72, 86, 89; check_round3: 78, 86-88; fix_round1.progress: 3, 5.
- 20 entries appended.
- Next: chronic_exposure_design_2026-12-05.md.

## Step 13: chronic_exposure_design_2026-12-05.md read (licence hits + every embedded BibTeX note)
- Line 430 FAERS quarterly files "licence to verify" (dataset); 795 "No licence question arose" (papers' licences not recorded); 796 openFDA licence not re-verified (dataset); embedded entries (lines 845-1082): no note names a licence; Takeuchi 2022, Ward 2018, Qing 2025 say only "open access (Europe PMC isOpenAccess Y)". 7 entries.
- Next: cyclase_gnb5_and_ac3478_2026-12-08 (.md, .check.md, .progress.md, .recheck.md).

## Step 14: cyclase_gnb5_and_ac3478_2026-12-08.md read
- Section 4 licence table (lines 474-492): SIGNOR, Khanppnavar verified; Diel/Gao 2007/Zimmermann/Jiang 2008 (480) and Jiang 2007 (484) "Verified on Crossref's record only" with Europe PMC isOpenAccess N and PubMed ASBMB copyright for Jiang 2008; Xie 2012 and Gao and Gilman 1991 no Crossref licence field; Bayewitch 1998 FASEB Wiley's terms #vor (also line 150); Yen 2024, Chen 2003, Jiang 2013 PubMed copyright lines; line 487 fourteen abstracts + Duan 2010 "Licence not verified for any of them" (one entry each); Europe PMC terms not read; OmniPath per data_sources.
- Line 500 jbc.org refused (Diel licence sentence); line 697-699 three JBC full texts "stand once each article's licence is verified" (pending).
- Access-only hits (142, 311, 413, 435) entered as not_about_this_work. 40 entries.
- Next: cyclase_gnb5 .check.md, .progress.md, .recheck.md.

## Step 15: cyclase_gnb5 .check.md, .recheck.md, .progress.md read
- check: 129/143 Khanppnavar verified; 140-144 four JBC Crossref vor CC BY 4.0, disagreement recorded; "The record names every other licence as not verified".
- recheck: 85 Jiang 2007 Crossref vor CC BY 4.0 (beside Elsevier tdm); 87 Gao and Gilman 1991 no field; Yen 2024 PubMed line no licence; 182 Tang and Gilman stays "licence not verified".
- progress: 50 SIGNOR; 66-69 Bayewitch Wiley terms, Diel vor, Gao 2007 retry owed, Xie no field; 84/109/179 owed look-ups; 114-116 four JBC vor; NEW: "Yen 2024 Springer TDM only" (Crossref) at line 115, not stated in the record's table; 185 Jiang 2007 vor, Gao and Gilman none.
- 29 entries appended.
- Next: decision_9166_recount_check_2026-12-08.check.md, then golgi_calcium_pair (.check.md, .check.progress.md, .md).

## Step 16: decision_9166_recount_check (1 not_about entry) and golgi_calcium_pair_2026-12-08.md read
- golgi: section 8 licence table (486-494): Lissandron 2010, Pinton 1998, Van Baelen 2004, Cifuentes 2001, Aulestia 2015, Zatti 2006 unverified; Sepulveda 2009 rights line vs Europe PMC "cc by-nc-sa" (unverified; item21 24-36 record holds Crossref CC BY-NC-SA 4.0); Greotti 2019 and Li 2013 Europe PMC field only; Brunello 2009 rights line only; Wong 2013 "All rights reserved" read in the article (verified). Addresses table 502-511; lines 64, 667, 718, 735, 744. No Crossref licence look-up is recorded for any of them. 27 entries.
- Next: golgi check.md and check.progress.md.

## Step 17: golgi check.md and check.progress.md read
- check: 37 Zatti access (not_about); 83-86 M10 unverified licences lack addresses; 102 Pinton "PMC Copyright notice" only; 127-131 licence lines found, unverified ones named unverified.
- check.progress: 5 Lissandron PNAS line; 6 Europe PMC fields; 10 Zatti access; 12 Step 9 licences.
- 8 entries. All 30 files of the batch have been read for licence passages.
- Next: completeness re-scan of the December files for wordings my patterns may miss ("terms", "PMC Copyright", "rights reserved", "licence:" tags), then the second-source search in docs/label_source_review.md and docs/data_sources.md by DOI and PMID.

## Step 18: completeness re-scan
- Scripted scan of all 30 files for licence wordings (licen[cs]e, Crossref field/record, tdm, text-mining, unverified, not verified, CC BY, copyright, all rights, rights line, terms, open access) not within 3 lines of an entry. Remaining hits are headings, access-only statements (Consensus "blocked", isOpenAccess as access), route lists and file lists. Added 7: phosphosite 196 (PhosphoSitePlus licence page sign-in), cyclase answers 901, 918, 928, 953, 966, 1005 (No. 65 arguments resting on the Crossref-recorded licence).
- Next: second-source search of docs/label_source_review.md and docs/data_sources.md for every DOI and PMID in the entries.

Step 19 (8 December 2026): second-source search finished. Every DOI (109) and PMID (108) of the 411 entries was searched in docs/label_source_review.md and docs/data_sources.md. The only hit is PMID 1312225 (Federman 1992) in docs/label_source_review.md line 4554, which is about the paper's content, not its licence, so no published work in this batch has a second licence source recorded in those two files. The dataset and web-page entries were matched to their docs/data_sources.md rows by name (BioNumbers 101, HPRA/MHRA/TGA 23, RxNav 75, GPCRdb 17, Negatome 129, RGD 52, GTEx 28, SIGNOR 93, OmniPath 27, Human-GEM 8, UniProt 59, Reactome 69, Lombardo 95, openFDA 45 and 88) and the field filled. No rows exist for gene2pubmed, PhosphoSitePlus, iPTMnet, GENCODE, the WHO ATC/DDD index or the Europe PMC REST service. Disagreements found: Reactome is "CC0" in data_sources.md line 69 (no sentence quoted) against "unverified" in the item21 records; HPRA/MHRA/TGA terms are read and HPRA's quoted as verified in data_sources.md line 23 (28 November 2026) against "unverified" in item931_second_agency (24 November 2026, an earlier date). Next: write sort_batch2.json and return the structured output.

Step 20 (8 December 2026): wrote sort_batch2.json (411 locations and the notes). Next: return the structured output.
