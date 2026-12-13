# Progress log: adversarial check of the Crossref licence verdicts (8 December 2026)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). The working log (scratch `check_verdicts.progress.md`) of the adversarial
> verdict check of the Crossref licence re-check of 8 December 2026 (`licence_recheck_crossref_2026-12-08.md`), on
> Opus 5.5 (`claude-opus-5-5`) at the owner's word; finished. The filing note of
> `licence_recheck_crossref_2026-12-08.md` says what is applied (nothing), which questions to the owner are open, and
> where each scratch path named here is filed.

Pass on Opus by the owner's instruction of 8 December 2026. Read-only in the repository; writes only under the scratch folder.

## Step 1 (start)
- Created check_tools/ and this log. Listed crossref_pages/: 1252 files (pairs of .txt and .txt.json, so about 626 records).
- Next: inspect a saved record pair, crossref_licences.json structure, draft record structure, and the fetch stage's script (only to learn file formats, not to reuse its logic).

## Step 2 (formats read)
- crossref_pages/: 626 records, each `<16 hex>.txt` (Crossref JSON) with `.txt.json` sidecar (address, status_code, sha256, saved_as). Sample 0067fab6b005a3ea.txt = 10.1038/nmeth.3885, tdm only.
- crossref_licences.json: keys generated_at, today, rule, reader, address_encoding, counts {no_licence_entry 128, other_versions_only 7, tdm_only 131, verified_by_crossref 360}, total 626, dois[] (doi, crossref_record_address, saved_file, sha256, crossref_doi, licences[], verdict, entry_used, ...). Its rule: vor preferred over unspecified; among one kind the latest start already passed; partial start dates compared at the last day they name.
- Draft record licence_recheck_crossref_2026-12-08.md: 3901 lines. Sections: 1 summary (counts), 2 table of 1525 places (# | Place | Work | DOI | says now | Crossref | New state | Second source), 2.1 collective passages, 3 disagreements, 4 no DOI, 5 proposed text (5.1 dated records, 5.2 references.bib, 5.3 bib drafts, 5.4 living docs, 5.5 decision rows), 6 not settled, 7 saved records by DOI (DOI | record | file | sha | verdict).
- I did not read the fetch stage's scripts (tools/, draft_tools/), to keep this check independent.
- Next: write check_tools/check_crossref_verdicts.py: parse each saved record, verify sidecar/sha/DOI identity, apply the rule, compare with crossref_licences.json.

## Step 3 (my verdicts from the saved records)
- Wrote check_tools/check_crossref_verdicts.py (independent; conservative on partial dates; vor preferred over unspecified; flags two in-force entries of one kind naming different licences; checks sha256, sidecar, file name prefix, address-to-record DOI identity, aliases, start date-parts vs date-time vs timestamp). Output check_tools/my_verdicts.json.
- Result: 626 records; verified 360 (vor 336, unspecified 24); tdm_only 131; no_licence_entry 128; other_versions_only 7; not yet in force 0; am-only 0; partial start dates 0; start-date inconsistencies 0; sidecar/sha problems 0; record DOI == requested DOI for all 626 (no redirect, no alias relation, no case difference).
- Kinds: vor 173, tdm+vor 155, tdm 131, none 128, unspecified 24, stm-asf 6, stm-asf+tdm+vor 5, am+tdm+vor 3, stm-asf+tdm 1.
- One record with two in-force vor entries naming different licences: 10.1085/jgp.201812297 (rupress terms from 2020-01-17; CC BY-NC-SA 4.0 from 2020-08-03). Draft discloses it (row 1119, section 3.1.9).
- Wrote check_tools/compare_with_fetch_json.py: compared per DOI with crossref_licences.json (address encoding, saved file, sha, record DOI, type, licence list, start dates, kinds, verdict, entry used, counts). Mismatches: 0.
- Next: parse the draft record (sections 7, 2, 2.1, 5, 1) and compare with my verdicts; then check Work column against each record's authors/year/title.

## Step 4 (draft record against my verdicts)
- Wrote check_tools/check_draft.py; output check_tools/draft_check.json. Parser artefacts fixed (collective rows, DOIs with parentheses, trailing colon after an address).
- Section 7 (626 rows): 0 mismatches (file, sha, address, verdict).
- Section 2 (1525 rows): 0 mismatches between Crossref cell / New state and my verdict. Verdict x state table: every VERIFIED row (580 vor, 40 unspecified) is on a verified record of the right kind; every tdm/no-entry/stm-asf row is "unchanged". Verified-but-unchanged: dataset 9, already verified 19, supplement 9, accepted manuscript 10, disputed paper 1 (to review by hand).
- Section 2.1: 0 mismatches.
- Section 5: 579 units with a Crossref address; every (URL, kind, start, saved file) agrees where stated. 5.4 and 5.5 blocks name no saved file (form only). Line 3231 (9.91) and 3235 (9.97) and 9.123's key list need a hand check.
- Work-cell heuristic (family name, year): 9 flags, all typographic (U+2010 hyphen, curly apostrophe, Crossref OCR "Kjäixquist", group author CTT, Karger online year 2008 for a 1978 paper). Heuristic is weak; next: check each row's DOI against the repository line it cites (read-only) and the bib key's title word against the record's title.

## Step 5 (rows against the repository lines they cite)
- Wrote check_tools/check_places.py (reads the repository only by `git show 666599cc:<path>`; worktree HEAD is 666599cc, status clean). Output check_tools/places_check.json.
- 1228 rows with one DOI checked: DOI found within 3 lines (or in the bib entry) of the cited line for 719; elsewhere in the file for 247; not in the file at all for 262 (the place names the work without its DOI; the sort passes resolved it). 66 bib-key/title-word misses, all reviewed by eye: abbreviations (iuphar, gof, ref, lof, ret, kgdh...), none a wrong work.
- Next: for the rows whose DOI is not beside the place, check the record's author family names against the place's own text.
- check_tools/check_place_names.py: 93 rows whose cited line (+-3) holds neither the DOI nor an author family name of the record. Spot-checked 6 at 666599cc (exploration_queue.md:273 "PNAS 1981"; label_source_review.md:1069 "the article"; :4769 "The article"; preregistration.md:2938 "The article itself"; item_level_trial_effects progress:177 by PMID 23569381; research_summary.md:381 long table row): each names the work by PMID, journal-year or context; no wrong work found. These are the sort passes' mappings, not verdicts.
- Next: VERIFIED rows whose place or Work mentions a supplement/appendix/accepted manuscript/preprint/PMC copy/data file; posted-content and monograph records; then the hand checks of 5.5 (9.91, 9.97, 9.123) and the summary counts.
- Version-sensitive rows reviewed (rows 6, 127, 156, 220, 538, 746, 755, 901, 911-957, 961-976, 1005, 1100, 1120, 1371, 1441): verdicts right; three handling points to report (row 6 web appendix counted VERIFIED while 9 supplement places are unchanged; row 1371 monograph read as a prepublication copy counted VERIFIED while the 10 Gado accepted-manuscript places are unchanged; row 538 Yen 2024 read as PMC author manuscript, VERIFIED on a Springer Nature TDM page, beside Gado's unchanged rows).
- Hand checks of 5.5: 9.91 (nar/gkt1079 CC BY 3.0 vor 2016-10-04), 9.97 (three JBC CC BY 4.0 vor 2020-10-02, 2020-09-21, 2020-11-05), 9.123 (ten verified keys with kind and date, four tdm-only, two no-entry): all agree with my records.
- Next: recompute section 1's breakdown of verifying entries (242 CC / 118 publisher pages; 18 TDM-page entries; 33 starts before CC version) and check the second-source agreement column.
- Section 1 breakdown recomputed: 242 CC / 118 publisher pages; Wiley 62, Elsevier 22, Springer/Springer Nature 18, OUP 7, ACS 3, PNAS 2, one each Cambridge, ACM, Karger, Company of Biologists; 18 entries naming a TDM page; 33 starts before the CC version (21 J Neurosci, 9 PLOS, 3 others; my CC publication dates 4.0 2013-11-25, 3.0 2007-02-23, 2.0 2004-05-25). All match the draft.
- check_tools/check_second_source.py: no VERIFIED row whose place or second source names a different CC variant without pointing to section 3 (the three "not comparable"/"another version" rows are Zenodo/HuRI/arXiv licences, reasonably not counted). But 20 VERIFIED rows label an earlier reading of Crossref's own record as "second source: agrees" (rows 101-103, 546, 732-734, 739, 740, 752, 761, 768, 774, 780, 787, 793, 798, 866, 876, 887): same source, not an independent second source. To report.
- Next: the 9 verified-record rows left unchanged as dataset places; the 19 "already verified (Crossref: verified)" rows; then write the report.
- check_tools/check_doi_transcription.py: 108 rows whose repository text writes the DOI in capitals (draft lowercases; Crossref returns lowercase; DOIs are case-insensitive, record identity confirmed) - not a mismatch. 29 rows whose cited line names other DOIs but not the row's: 3 are SICI DOIs cut by my regex at "<" (artefact); the rest checked by author name on the line (cyclase check_round1.progress:22 Xie; item21 sheet md:74 and :75; predictors progress:80): each line names the work the row assigns. One gap: row 37 (development_sessions.md:495) names two works, Zou 2025 and its correction doi:10.1208/s12248-026-01256-5; the row carries only the article's DOI and the proposed 5.1 addition for that file names only the article.
- Latest verifying start: 10.1038/s41598-026-62819-2, vor CC BY 4.0 from 2026-12-07 (delay 139 days; deposited 2026-12-07), in force one day; correctly counted.
- Next: section 3 URLs against records; then section 6 counts (58 not-fetched DOIs); then write the report.
- Section 3: every DOI, saved file, licence URL and start date in 3.1.1-3.2.6 matches the records (3.2.4's six dates in order; 3.1.5 Huhn d6f30c8e6b931ed6.txt holds two Elsevier tdm entries and the CC BY 4.0 vor).
- Section 2.1 collective counts (rows 633, 635, 650, 656, 669, 692, 749, 784) recomputed from my verdicts: all match; 50 + 8 = 58 not fetched, as section 6 says.
- Next: coverage of section 5 (every VERIFIED/PARTLY row has proposed text; no text for an unchanged row), then write the report.
- Section 5 coverage: all 628 changed rows have proposed text; the 15 unchanged rows named inside 5.4/5.5 blocks are named as staying unverified (Paixao 2012, the paywalled review, Negatome data files, the 9.123 tdm/no-entry papers, yamamoto2017, the kern2026 supplement). 285 5.1 bullets: each DOI is a VERIFIED row or 2.1 work of its file block, lines match; each collective's verified works (64 mentions, 37 distinct) all appear.
- fetch_records.jsonl: 638 requests, 626 HTTP 200 and 12 HTTP 429 (transient), matching requests_made (614 x1, 12 x2).
- Next: write the remaining sections of check_verdicts.md and hand back.
- Report written (sections 3-6). Done.
- Corrected the report: 6 (not 12) of the 93 rows read by eye; research_summary.md:381 confirmed through label_source_review.md L954-955.
