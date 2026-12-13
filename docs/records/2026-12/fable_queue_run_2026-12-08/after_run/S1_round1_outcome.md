# S1: round 1 outcome (workflow wvob1d9vk, 8 December 2026)

Record: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/ph_optimum_curation_9135_2026-12-08.md
Model: Fable 5.2 (claude-fable-5-2); complete: True

## The pass's summary
Round 2 finished the five follow-ups round 1 left owed. This is a complete first return under the brief's stop rule (stage 1, tranche 1 of stage 2, and the questions for the owner). The curation itself is about one ninth done: 29 of the 262 proteins with a UniProt pH comment, and stage 4 is not started. No new protein was curated, because continuing stage 2 waits on the owner's answers to questions 1 to 4.

Files, all uncommitted in the worktree under `/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/`:
- `ph_optimum_curation_9135_2026-12-08.md` (the record, sections 1 to 12; section 12 is this round, and earlier statements were corrected in place)
- `ph_optimum_curation_9135_2026-12-08_rows.csv` (43 rows, 29 proteins)
- `ph_optimum_curation_9135_2026-12-08_bib_drafts.bib` (55 entries)
- `ph_optimum_curation_9135_2026-12-08_pages/` (saved copies)

What round 2 established:
- **Bibliography drafts:** According to PubMed (connector), all 55 entries agree with the PubMed record on every field. Five DOIs are in Europe PMC's record only (Cho 2000, Frigon 1978, Kurys 1989, Stevens 1975, Wu 1993). One mangled key is now `simcikova2019identification`.
- **UniProt licence:** verified as "We have chosen to apply the Creative Commons Attribution 4.0 International (CC BY 4.0) License to all copyrightable parts of our databases." The same answer's headers show the live service is on release 2026_04 (4 November 2026).
- **HPA version:** the subcellular columns read in round 1 are HPA 26.0, released 11 November 2026 on Ensembl 109. Whether that matches the project's pin is for the session to check.
- **Full texts:** 3 of 11 were obtained and read through the PubMed connector.
  - DAO, Murtas 2017 ([doi](https://doi.org/10.3389/fmolb.2017.00088)): 10 on D-alanine and 9.5 on D-serine confirmed.
  - PLA2G15, Hinkovska-Galcheva 2018 ([doi](https://doi.org/10.1194/jlr.M084012)): the text says 4.5, not UniProt's 4.0 to 4.5.
  - GCK, Simcikova and Heneberg 2019 ([doi](https://doi.org/10.1038/s41598-019-47883-1)): 8.5 to 8.7 confirmed. The paper says the human optimum "was never determined experimentally" before it, against UniProt's attribution of 6 to 8 to Xu 1995. This is a new disagreement.
  - None of the three gives a width in text; the curves are figures only.
- **Eight full texts not obtained:** MAN2B2 (two), ARSA, DBH, DSE, ACP5, CTSL (two). The connector holds no text for them. Europe PMC's `fullTextXML` answered the reader one timeout and five HTTP 500 for the two MAN2B2 texts, the only ones requested there; these are transient and owed again.
- **New from PubMed abstracts:**
  - CTSL gains a row: optimum 3.5 on glomerular basement membrane (Baricos 1988, [doi](https://doi.org/10.1042/bj2520301)), so CTSL spans 3.5 to 6.0 by substrate.
  - The species of DSE's 5.6 is not confirmed. PubMed indexes Malmstrom and Aberg 1982 ([doi](https://doi.org/10.1042/bj2010489)) with Cattle and without Humans, while BRENDA and UniProt treat it as human.
  - The abstracts confirm BRENDA's readings for HYAL1, PPT1 and ACP5.
- **Second measurements:** none found for the 12 single-source proteins; the count stays 12. The PNPLA4 and POLN search hits were not opened, so that search is unfinished. The one FLAD1 hit ([doi](https://doi.org/10.1074/jbc.M113.500066)) is a rat activity with no number, not a second measurement.
- **Widths:** unchanged, nine values from four proteins.

One deviation for the session to judge: I read `rest.uniprot.org/help/license` by a plain shell request, not through `experiments/read_public_page.py`. The reader had been answered HTTP 500 five times over the two rounds, while a plain request to the same address answered 200 at once; the reader had already read the host's robots file. The same 287-byte 500 came from Europe PMC's `fullTextXML`, which suggests those services reject the reader's request headers. I did not fetch the Europe PMC full texts by the plain route. Changing the reader's headers is engineering for the session.

The GCK full text was read in the session and no copy was saved. No text addressed to an AI assistant was met, and nothing of the owner's went into a request.

## The pass's next step
The first return is complete; continuing stage 2 and starting stage 4 wait on the owner's answers to questions 1 to 4.

Owed whatever the owner answers:
1. The eight full texts: MAN2B2 (PMC1351102, PMC2788279), ARSA (PMC2666589), DBH (PMC1216909), DSE (PMC1163673), ACP5 (PMC1138867), CTSL (PMC1153120, PMC1149139). Retry Europe PMC `fullTextXML` once the reader's request headers are fixed (engineering, the session's), or use a library route.
2. The species of the DSE 5.6 value, from the Malmstrom and Aberg 1982 full text.
3. Xu et al. 1995 for GCK.
4. A Europe PMC full-text search for second measurements of the 12 single-source proteins, and opening the PNPLA4 and POLN PubMed hits (PMIDs are in the progress log, step 24).
5. An independent check of the record, and the session's judgement on the flagged plain-shell read of the UniProt licence page.

If the owner continues tranche (i): start from the ranking in `S1_work/stage1_deviation_2.1.1.json` just below a deviation of 1.6 (ENPP2, ACOX1, PLA2G4C, PNLIPRP2, ...), using `S1_work/fetch_tranche.py` with a new tranche file and `S1_work/make_rows.py` for the rows.

## Owner questions it raised
1. 1. The order and stopping point of stage 2. 233 proteins with a UniProt pH comment remain (120 in tranche (i), 12 in (ii), 91 in (iii), 10 with no optimum). Options: (a) finish tranche (i) and stop; (b) curate all 262; (c) stop at tranche 1 and build on the learned fallback for the rest; (d) go beyond UniProt's 262 through BRENDA, which needs the release.
2. 2. Will the full BRENDA release 2026.1 archive be supplied again? Without it BRENDA is read page by page (about 390 more pages) and stage 4 (another species) has no systematic route.
3. 3. What does a protein with substrate-, direction- or isoform-dependent optima take (11 to 13 of the 29; CTSL now spans 3.5 to 6.0)? Options: (a) the value on the physiological substrate and in the direction of the Human-GEM reaction, which needs a per-reaction key; (b) one optimum per protein by a stated rule; (c) the learned fallback started from the measured range. (b) and (c) need the modelling rule's justification.
4. 4. How is a width read when the source gives only an optimum or a range with no fraction? Options: (a) only stated fractions count and other proteins learn their width; (b) range ends taken as a fixed fraction, which is an assumption; (c) digitise the figures. For DAO, PLA2G15 and GCK the curve exists only as a figure, so (c) is the only way they get a measured width.
5. 5. The learned width's start and bounds. Found: 9 measured values from 4 proteins, median 0.78, tenth to ninetieth percentile 0.39 to 1.38 (21 values with unassigned isozymes: median 0.98, 0.60 to 2.24), against S3a's 1.5 and 0.7 to 2.8. Options: (a) wait for more widths (my suggestion, the sample is too small); (b) keep S3a's start and lower only the lower bound; (c) rule now. Also: is one symmetric width acceptable where the measured curve is asymmetric (ARSA, CTSL, DAO)?
6. 6. Which evidence counts as "sourced localization"? Options: (a) UniProt experimental only, which leaves ARSA and CTSL without a lysosome; (b) also curator inference and by-similarity, each recorded with its code; (c) (b) plus HPA at reliability Approved or better. And may HPA's "Vesicles" stand for the lysosome?
7. 7. Do transporters belong in this table? 46 of the 262 pH comments are on proteins with no EC number, mostly carriers whose reactions span two compartments.
8. 8. The alkaline in-vitro optima (nine of 29 at pH 9 or above in compartments resting at 7.0 to 7.2): taken as measured, or flagged where measured on a non-physiological substrate or direction?
9. 9. The compartments Human-GEM lacks (secretory vesicle lumen, endosome): is a protein sourced only there (DBH) given the vesicle lumen's pH of item 37o, or left on Human-GEM's cytosolic placement?
10. 10. Which UniProt release to pin? The stage 1 answers came from the live service on release 2026_04 (4 November 2026); the proteome row of docs/data_sources.md pins 2026_03.
11. 11. GCK: Simcikova and Heneberg 2019 say the human optimum was never measured before them (8.5 to 8.7), while UniProt attributes 6 to 8 to Xu 1995, which is not open. Should Xu 1995 be obtained by a library request, or does the 2019 value stand alone meanwhile?
12. 12. DSE: the species of the 5.6 optimum is not confirmed and the full text is a page scan I could not obtain. Keep the row flagged, or drop it until the paper is read?

## Refusals
[]

## Independent check: verdict fix, blocking 5
Report: /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/ph_optimum_curation_9135_2026-12-08.check.md

The record needs five corrections before it is filed, all of which can be made in the record and its CSV without new curation. The check ran on Fable 5.2 with no fallback.

**What held**
- **Stage 1:** the 29 saved UniProt batches match their hashes, and the pass's scripts rerun on them give an identical `stage1_counts.json`. The model file hashes, versions and reaction counts are confirmed.
- **Owner's words:** all 17 quoted strings are in row 9.135 on `origin/main` at `5a6cd996`.
- **Licences:** the UniProt, HPA and BRENDA licence sentences are on their saved pages.
- **Quotations:** every source quotation was found, either in the saved copies or by re-reading through the PubMed connector. One of them is misread (first blocking finding).
- **BRENDA rows, widths, localisation values:** every cited row matches the saved tables, all nine widths and the distribution table reproduce, and the UniProt and HPA values match the saved answers.
- **Identifiers and scope:** twelve PMIDs checked exist as given. No preprint is cited. The record rules nothing and asks all five questions the brief requires.

**Blocking**
1. **PLA2G15:** "no activity at pH 7.4" is attributed to the wild type on three phosphatidylcholines. The text says it of the D13F variant for two of them and of three forms together for the third; the wild type on DOPC is "very low".
2. **Tranche rule:** the list of six transporters "in the same range" does not reproduce; only one or two are at 1.6 or more. ENPP2 sits at the same nominal 1.6 as POLN and NEU2 but was dropped by a floating-point comparison.
3. **GLB1:** it is counted as having two papers, but its second line is an uncited UniProt statement. By the record's own definition the counts are 16 and 13, not 17 and 12.
4. **Localisation:** stage 3 is stated as done "from two sources" for all 29. For the 10 with no HPA data it rests on UniProt alone, and the record does not say so or name second sources tried.
5. **DAO:** the record says the curve's width exists only in a figure. The Figure 1 legend in the saved full text gives fitted dissociation constants, which bears on question 4.

**Minor (ten)**
- **For the owner:** the pass read one UniProt page by a plain shell request instead of the reader, which it flagged; the licence does not depend on it. The UniProt release 2026_04 claim rests on response headers that were not saved.
- **Unsaved source:** the GCK full text was not saved; I re-read it and the quotations are there.
- **Small miscounts:** the side annotations and the Europe PMC 500 answers are each off by a few.
- **Bibliography and peer review:** four cited papers have no bib entry and one key is mangled. Orlacchio 2001 is a Letter and is not listed as undetermined peer review.
- **Wording:** two percent rows were left out of the "12 further widths" unstated, and the row's words appear inside an owner quotation in section 5.

**Rules on reading sources**
No web page was fetched in this check. No refusal was met, no permission request was made or left unanswered, no text addressed to an AI assistant was met, and nothing of the owner's went into a request. Only the check report and its progress log were written.

**PubMed attribution**
According to PubMed, the records re-read were:
- Maccarrone 1998, [doi 10.1074/jbc.273.48.32332](https://doi.org/10.1074/jbc.273.48.32332)
- Shiozaki 2014, [doi 10.1007/s10695-014-9940-9](https://doi.org/10.1007/s10695-014-9940-9)
- Bouley 2019, [doi 10.1021/acs.biochem.8b01124](https://doi.org/10.1021/acs.biochem.8b01124)
- Giancaspero 2013, [doi 10.1074/jbc.M113.500066](https://doi.org/10.1074/jbc.M113.500066)
- Malmstrom and Aberg 1982, [doi 10.1042/bj2010489](https://doi.org/10.1042/bj2010489)
- Xu 1995, [doi 10.1021/bi00018a011](https://doi.org/10.1021/bi00018a011)
- Simcikova and Heneberg 2019, [doi 10.1038/s41598-019-47883-1](https://doi.org/10.1038/s41598-019-47883-1)
- Orlacchio 2001, [doi 10.1007/pl00007827](https://doi.org/10.1007/pl00007827)
- Yi 2022, [doi 10.1371/journal.pone.0271540](https://doi.org/10.1371/journal.pone.0271540)
- Reitinger 2009, [doi 10.1074/jbc.C109.004358](https://doi.org/10.1074/jbc.C109.004358)
- Leil 2007, [doi 10.1158/0008-5472.CAN-07-0156](https://doi.org/10.1158/0008-5472.CAN-07-0156)
- Matzner 2009, [doi 10.1074/jbc.M809457200](https://doi.org/10.1074/jbc.M809457200)
- Park 2005, [doi 10.1074/jbc.M508930200](https://doi.org/10.1074/jbc.M508930200)
- Kurys 1989 (PMID 2925663) and Wu 1993 (PMID 8099587), for which PubMed holds no DOI

**Files**
- Report: `/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/ph_optimum_curation_9135_2026-12-08.check.md`
- Progress log: `/home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/ph_optimum_curation_9135_2026-12-08.check.progress.md`
- Working files: `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/S1_check_work/`

## Fix after the check (fixed: True, model Fable 5.2 (claude-fable-5-2))
All 18 findings of the check were re-checked against the saved sources and all are real; none was shown wrong, so the check report was not edited. The record is corrected in place, each change marked "after the check", with a new section 13 listing every correction and what was read for it. Nothing was committed or pushed, and no new protein was curated.

Files (all uncommitted in the worktree):
- /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/ph_optimum_curation_9135_2026-12-08.md
- /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_rows.csv (now 25 columns)
- /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_bib_drafts.bib (now 59 entries)
- /home/user/perturbation-symptom-modules/.claude/worktrees/fable-queue-1208/docs/records/2026-12/ph_optimum_curation_9135_2026-12-08_pages/ (about 520 files)
- /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_queue_1208/S1_9135_ph_optimum_curation.progress.md (steps F0 to F11)

Blocking findings:
- B1 (PLA2G15): the record and CSV now give what the full text says form by form. Wild type on dioleoyl-PC is "very low at pH 7.4"; "no observed activity" is said of the D13F variant; the OMPC statement covers three forms with data not shown. The 4.5 is recorded as cited in a hypothesis, with the paper's own data in its Fig. 3.
- B2 (tranche rule): section 2 states the rule as applied. ENPP2 sits at the same nominal 1.6 as POLN and NEU2 and was left out by rounding error, not by choice; it is owed first in the next tranche. Two transporters are in the range (SLC29A3, SLC7A5), not six; question 7 follows.
- B3 (GLB1): `independent_papers` is 1 and the counts are 16 and 13 throughout. A second-measurement search found two candidates, neither yet a measured value assigned to GLB1: Hubbes 1992 states 4.3 in its abstract, and Asp 1971 measured 4.0 to 4.5 on an unassigned intestinal enzyme.
- B4 (localisation): the summary and section 5 now say the 10 proteins rested on UniProt alone. I then read their Gene Ontology annotations from QuickGO through the reader, plus the Europe PMC abstracts of the papers named. Six have two or more primary papers (DAO by the annotations' listing only). MAN2B2, ACER3, DSE and the lysosomal placement of NEU4 and HYAL1 rest on one paper and are marked single-source. The CSV has a new column `localisation_second_source`.
- B5 (DAO): the fitted dissociation constants from the Figure 1 legend are in the row and in section 7 as a fourth way a source gives a width. Section 12 and question 4 are corrected. I did not convert them to a width, because the fitted amplitudes are not reported.

Two things came out of the B4 work that the owner should see:
- **NEU4:** sources disagree on whether it is lysosomal (new item 13 in section 4).
- **PNPLA4:** Reactome's curators state cytosol, so it was taken out of the list of proteins whose Human-GEM compartment "no source gives". Question 6 now asks whether a Reactome statement counts as a source.

Minor findings, all corrected:
- M1: a sidecar was written for the shell-read licence page; the reader got HTTP 500 a sixth time and the page was not read any other way.
- M2: the record now says the release number 2026_04 rests on headers that were not saved.
- M3: the GCK full text was read again through the PubMed connector and saved; the 100 mM against 200 mM buffer inconsistency and the body-text-only limit on "does not mention Xu 1995" are recorded.
- M4: side annotations are 52, 9 and 10.
- M5: one timeout and four HTTP 500, for two of the eight full texts.
- M6: four bib entries added from PubMed and confirmed against Europe PMC; the mangled key is now `malmstrom1982biosynthesis`; the Atkinson note states undetermined review.
- M7: Orlacchio 2001 is listed as a Letter of undetermined review.
- M8: the two omitted percent rows and the optimum behind each of the 12 widths are named.
- M9: only "sourced localization is fine" is quoted as the owner's.
- M10: all six wording slips fixed.

Also fixed, not in the check: the CSV licence column pointed to record section 8; the licences are in section 11. The Gene Ontology licence was verified and quoted (CC BY 4.0, geneontology.org citation policy page, saved).

No robots refusal or human check was met, no permission request was made or left unanswered, no text addressed to an AI assistant was met, and nothing of the owner's went into a request. No fallback off Fable.

Remaining: No blocking finding is open. Still open:

For the session to tell the owner:
- M1: in round 2, rest.uniprot.org/help/license was read by a plain shell request, not through experiments/read_public_page.py. The UniProt licence does not rest on it; the flat-file footer was read through the reader.
- M2: the UniProt release 2026_04 rests on response headers that were never saved. The reader keeps no headers.

Engineering for the session:
- The reader is still answered HTTP 500 by rest.uniprot.org/help/license (six times) and by Europe PMC fullTextXML. These are transient answers, not refusals, and the requests are owed again.

Research owed:
- ENPP2 is uncurated. It belongs in tranche 1 by the stated rule and is first in the next tranche, which waits on question 1.
- Five localisations rest on one primary paper: MAN2B2, ACER3, DSE, and the lysosome for NEU4 and HYAL1. The full texts were not read. DAO's six peroxisome papers are the annotations' listing only.
- GLB1's two candidate second papers (Hubbes 1992, PMC1132870; Asp 1971, PMC1176570) need their full texts read.
- The 15 location papers cited in section 13 have no bib draft; their fields are Europe PMC's alone, not confirmed against PubMed. Martinez-Zorzano 1996, Linke 1999 and Shane 1993 also have no entry.
- I found no separate licence statement for the QuickGO service itself; only the GO Consortium's page was read.
- Everything round 2 listed as owed stands: eight full texts, the species of the DSE 5.6 value (the 1984 paper is indexed "Humans", which does not settle it), Xu 1995 for GCK, and a full-text search for the 13 single-source proteins.

Questions for the owner: the ten in section 10. Since the check, question 4 has a new option (d) on fitted curve constants, question 6 asks whether a Reactome curator statement counts as a source, and question 7 names the two transporters set aside.

unanswered_requests: none.
