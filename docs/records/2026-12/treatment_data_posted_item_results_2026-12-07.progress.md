# Progress logs behind the record `treatment_data_posted_item_results_2026-12-07.md`

## 1. The pass's log (Fable 5.2, 7 December 2026)

### Progress log: pass G1, ClinicalTrials.gov posted per-item results (7 December 2026)

Research pass on Fable (model reported by the session: Fable 5.2). Report: `G1_posted_item_results.md` beside this file.
Repository read-only at `.claude/worktrees/land-1204`, commit f79c98c4. Nothing of the owner's goes into a request.

#### Step 0 (start)
- Read `experiments/fetch_clinicaltrials_outcomes.py` and `request_json` in `experiments/fetch_clinicaltrials_adverse_events.py`:
  API = https://clinicaltrials.gov/api/v2/studies; request_json retries on 429/500/502/503/504 (10 s x attempt) and on
  connection errors. The script's `fetch_studies` queries per compound (`query.intr`), which does not fit a census by
  outcome title, so a driver importing `request_json` and `API` is written at `g1_driver.py`.
- Read sections 0 and 8 of `docs/records/2026-12/item_level_trial_effects_2026-12-05.md` (7 tabulated rows, 6 in figures,
  about 10 abstract-only; ClinicalTrials.gov route unread; one query returned 28 trials).
- Next: stage 1, light query per scale (NCT id and outcome titles only) for studies with results; classify locally;
  stage 2, fetch full outcome modules for candidates.

#### Step 1: the driver was refused; route changed
- `g1_driver.py` (imports `request_json`, queries `/api/v2/studies` by outcome title) was written but **its run was refused
  by the session's permission classifier ("Unauthorized Access")** before any request was sent. CLAUDE.md's ruling of
  6 December covers "those three scripts' requests to those paths and nothing else", so a new driver is outside its
  letter. Not worked around. No request left this machine from the driver.
- Route now: (a) census of candidates through the owner's Clinical Trials connector (a connector, not a page read);
  (b) posted values through `experiments/fetch_clinicaltrials_outcomes.py` itself, unmodified, per compound
  (`query.intr`), cache in `ctgov/`, then a local scan of the cached outcome modules.

#### Step 2: connector phrase queries (study level; Essie AREA[OutcomeMeasureTitle], AREA[HasResults]true)
- MADRS AND (item OR items) NOT "10-item": total 123 (study-level match across titles, so many false positives; first 5 read).
- MADRS phrases ("MADRS item", "MADRS items", "MADRS individual", ...): 10: NCT01185340, NCT01173601, NCT01187407
  (edivoxetine/LY2216684 adjunct, Lilly), NCT00320372 (VNS registry, observational), NCT01507181 (ketamine vs midazolam),
  NCT01138007 (bupropion SR, GSK), NCT00420641 (GSK372475, paroxetine, placebo), NCT00384033 (desvenlafaxine, duloxetine
  reference, Pfizer), NCT00388973 (quetiapine XR elderly MDD), NCT00789854 (quetiapine XR vs lithium augmentation).
- HAM-D phrases: 9: NCT02942004, NCT02942017, NCT02614547 (brexanolone/SAGE-547), NCT03672175, NCT02978326, NCT03000530
  (zuranolone/SAGE-217), NCT00296517 (bupropion SR), NCT05323994 (agomelatine, observational), NCT03737474
  (brexpiprazole adjunct, open label).
- PANSS phrases: 0. YMRS/HAM-A/QIDS phrases: 2: NCT00931723 (lithium add-on to quetiapine XR, mania), NCT00672490
  (quetiapine +/- lithium, mania, open label).
- Phrase queries are narrow (exact phrases only). The census proper is the local scan of step 3.
- Checked NCT00296517 through the connector's endpoint tool: registered secondary outcome "Change From Baseline in Each
  Item of the Hamilton Depression Scale (HAM-D 17 Items) Score at Weeks 8 and 12" (protocol text; no values returned).
- Next: build the compound list, run the sanctioned script with its cache in `ctgov/outcomes_cache/`.

#### Step 3: the sanctioned script fetched the outcome modules; local scan
- Ran `experiments/fetch_clinicaltrials_outcomes.py` unmodified from the worktree with `--evidence-dir ctgov/evidence_stub`
  (a stub table of 141 compound names and sponsor codes I listed: antidepressants, antipsychotics, mood stabilisers,
  anxiolytics, hypnotics, adjuncts, and the codes met in step 2), `--cache-dir ctgov/outcomes_cache`, `--pause 1.5`,
  outputs to `ctgov/script_output/` (nothing written in the repository; `git status` clean). 233 requests to
  `/api/v2/studies`, 15:33 to 15:40 UTC 7 December 2026, no failed request, no 429/503. Cache: 141 files, 239 MB,
  7,035 study records, 5,148 distinct trials with posted results. 9 names returned no study (amoxapine, basimglurant,
  CP-101,606, encenicline, gepirone, opipramol, RO4917523, tandospirone, ulotaront, zotepine: 10).
- `g1_scan.py` (no request): outcome title names the scale AND (>= 3 item names among the row labels, or an "item" word
  in the title). 107 candidate outcomes in 54 trials -> `ctgov/scan_candidates.csv`. A second, wider rule (scale in the
  description, item-like row labels, an item name in the title) added 50 outcomes, all PANSS Marder factor scores or
  suicide-item counts: **no PANSS per-item table in any of the 5,148 trials**; PANSS is posted at factor level only.
- Read values (g1_show.py): NCT02942004 (brexanolone, HAM-D 17 items x 13 times, LS mean + SE per arm, 442 MMRM contrasts
  with LS mean difference, SE, 95% CI, p); NCT00296517 (bupropion SR vs placebo, 17 items x weeks 8 and 12, mean change +
  SD per arm, no analysis; e.g. Depressed Mood week 8: placebo -0.5 (1.07), bupropion -0.5 (1.20)); NCT00406848
  (duloxetine vs placebo, elderly, 17 items x weeks 13 and 25, LS mean + SE, 13 analyses with p only).
- Next: read the remaining full-scale trials, build the per-trial table, match compounds to centrally_acting_drugs.csv.

#### Step 4: registry-wide cross-checks through the connector, extraction, name match
- Connector, registry-wide (not limited to my 141 names), AREA[HasResults]true:
  (a) title has "individual item(s)"/"each item"/"each question"/"single item(s)"/"item score(s)"/"item level" AND a
  title names one of the six scales (study level): 34 trials. Every one not already in my scan was checked in the cache:
  all are Sheehan Disability Scale item outcomes (NCT01070329, NCT01000805, NCT00666757, NCT03538691, NCT01360645,
  NCT01360632, NCT00797966, NCT01727726, NCT02013609, NCT00105196, NCT02418585), a HAM-D "17-item Score" total
  (NCT00620776), or a device trial (NCT03680781, not a compound, not in cache). No new per-item trial.
  (b) row labels (AREA[OutcomeClassTitle]) or titles holding item names ("apparent sadness", "inner tension", "insomnia
  middle", "conceptual disorganization", "blunted affect", "anxious mood", ...): 47 trials; the psychiatric ones not in
  my scan are BPRS/SANS item tables (NCT01354353, NCT01284959, NCT00349973; NCT01012167, NCT00688324, NCT00547118 not in
  cache, University of Maryland schizophrenia trials, same BPRS item names), the rest are unrelated conditions.
  **No PANSS per-item table anywhere in the registry by this query either.**
- Two observational entries found by the connector are not in the cache (no intervention field for `query.intr`) and
  were not read: NCT05323994 (agomelatine after SARS-CoV-2, HAM-D items, Servier Russia), NCT00320372 (VNS registry).
- `g1_extract.py` (no request): 3,462 posted per-item values -> `ctgov/item_values.csv`; 966 between-arm analyses ->
  `ctgov/item_analyses.csv`. Full-scale trials: 21 (HAM-D 10, MADRS 8, HAM-A 1, YMRS 1, QIDS 1; PANSS 0). Trials with
  one to a few items: 18 (+2 suicide-item entries seen in the wide scan: NCT01667926, NCT00844194).
- Values read for 19 trials (g1_show.py output in the transcript; the CSV holds all 39).
- Name match in configs/centrally_acting_drugs.csv (column `drug`, exact lower-case name): present bupropion, duloxetine,
  lithium, esketamine, ketamine, desvenlafaxine, paroxetine, quetiapine, trazodone; absent brexanolone, zuranolone,
  edivoxetine, eszopiclone, escitalopram.
- Next: write the report.

#### Step 5: report written
- `G1_posted_item_results.md` written in eight sections and corrected once against the extraction (counts by form of
  posting 4 / 11 / 6; durations stated only as posted time points; add-on designs limited to edivoxetine and lithium).
- Result: 21 whole-scale trials, 8 compounds (7 with a randomised placebo contrast), PANSS none; 18 partial trials.
  Test 3 rows: 7 -> 13 tabulated, 13 -> 19 with figures; 2 of the 6 new names are in centrally_acting_drugs.csv.
- Open: driver refused (not run); two observational entries unread; no journal second source matched; whether registry
  tables fall under the no-peer-review rule is the owner's question.

## 2. The check's log (Fable 5.2, 7 December 2026)

### G1 verify progress log
- 2026-12-07T15:55:08Z start: listing scratch dir, reading G1 report and progress log.
- 2026-12-07T15:55:40Z cache recount: 141 files, 7035 records, 5148 distinct with results, 10 empty names, values 3462 (39 trials: 21 full, 18 partial), analyses 966, candidates 107 in 54 trials, 816 posted contrasts in the four Sage trials: ALL MATCH G1. g1_driver.py named in Files does not exist on disk. Next: read the fetch script (pagination, caps), names list.
- 2026-12-07T15:56:36Z independent wider re-scan of the cache (verify_G1/v2_scan.py, output v2_scan.out): scale in title OR description, >=3 item names or numbered labels among rows, or >=4 item names across a study's outcome titles. 86 trials beyond G1's 41 hit, on reading titles all are totals/'17-item' wordings/Marder factors except candidates to read: NCT02013622 (brexpiprazole PANSS negative items), NCT03737474, NCT00960986. No new whole-scale table in cache.
- 2026-12-07T15:57:38Z per-trial table rechecked from cache (verify_G1/v3_table.out): arm sizes, posting dates, items x times, param/dispersion, analysis counts match for the 21. Form counts 4/11/6, 17 controlled, six two-dose trials: match. Section 4 examples: bupropion, edivoxetine, lithium, zuranolone values match word for word.
- ERROR FOUND: NCT01138007 row labels are Item 1, 2, 6, 7, 8 (x5 weeks), not "Item 1 to Item 5"; so it is a chosen subset, not a table that "stops at item 5". Next: read its description; check brexanolone Insomnia Middle value; NCT00330616 'elderly'.
- 2026-12-07T15:57:56Z NCT01138007 description read in cache: 'Scores for MADRS items 1, 2, 6, 7, and 8 were evaluated for this endpoint.' Confirms the error. Brexanolone Insomnia - Middle -0.40 (-0.76,-0.03) matches. NCT00330616: nothing in cache says 'elderly' (brief title: 'Patients With Major Depressive Disorder In Japan'); to check. Next: re-fetch through the sanctioned script, 4 names (SAGE-547, SAGE-217, LY2216684, eszopiclone), pause 2 s, cache verify_G1/refetch_cache.
- 2026-12-07T15:58:30Z RE-FETCH through experiments/fetch_clinicaltrials_outcomes.py (unmodified; 4 requests to /api/v2/studies at 15:58 UTC, pause 2 s, no failure; cache verify_G1/refetch_cache; git status clean): the four files' studies are byte-for-byte equal to G1's cache; 14 census trials re-read, 2,425 of 2,425 values of item_values.csv for them found identical (verify_G1/v4_compare.py). Next: registry-wide checks via the Clinical Trials connector for compounds outside the 141 names; earlier record's rows; compound list match; 9.60 and data_sources claims.
- 2026-12-07T15:59:57Z compound list (configs/centrally_acting_drugs.csv, exact lower-case match on 'drug'): G1's matches and verdicts all confirmed (bupropion admitted; lithium 'target only', already_admitted False; brexanolone, zuranolone, edivoxetine, eszopiclone, escitalopram absent; zopiclone present). Not said by G1: duloxetine's verdict is 'no brain-expressed target'. Grade C for the outcomes source confirmed in mechanistic_pathway_learning/evidence/clinical_trial_outcomes.py line 26. data_sources.md row 44 as G1 describes. Earlier record's 7 / 13 / '20 to 25' read; G1 arithmetic 7+6=13, 13+6=19 holds.
- 2026-12-07T15:59:57Z connector registry-wide (AREA[HasResults]true): PANSS phrase query 0; PANSS item names in class/category/measure titles 7 (same BPRS/SANS trials G1 lists + NCT02013622, a 4-item negative sum, single arm); HAM-D item names 62 (psychiatric ones outside G1's list are HAM-A psychic/somatic factor outcomes: NCT00808249, NCT00807937 AZD7325, NCT00759395 AZD2327, NCT00389064, NCT00534599 quetiapine XR; no new item table); MADRS item names (quoted phrases) 10, all G1's except NCT00141518 (levodopa gel, Parkinson's); YMRS/HAM-A/QIDS 10, none new; scale+'item' phrase variants 21, none new. A first MADRS query with unquoted 'lassitude' returned 395 by synonym expansion and is discarded (saved verify_G1/connector_madrs_itemnames.json). NCT00330616 official title has 'Elderly Patients With Depression': G1's 'elderly' confirmed.
- 2026-12-07T16:00:54Z partial-trial table (section 3) rechecked from cache: arm sizes, items and forms match. PubMed connector (search + metadata, abstracts only; saved verify_G1/pubmed_second_sources.json): journal reports exist for the edivoxetine and zuranolone trials. Abstracts read: PMID 27035159 (NCT01173601, NCT01187407, NCT01185340) 'Each trial failed to meet the primary and most of the secondary objectives.'; PMID 24995890 (NCT00840034) 'the treatment groups did not differ significantly on the primary outcome'; PMID 25894953 (NCT01299272) 'Edivoxetine failed to demonstrate superiority vs placebo'; PMID 36811520 (NCT03672175) 'MOUNTAIN did not meet its primary endpoint.' G1 does not say that edivoxetine's trials were all negative. Next: posted primary outcomes in cache for eszopiclone, bupropion x2, lithium, brexanolone.
- 2026-12-07T16:02:24Z posted primary outcomes read in cache: eszopiclone NCT00616655 HAM-A total change placebo -10.0, low -9.3, high -9.5 (no analysis posted); bupropion NCT00296517 -5.1 vs -4.9, p 0.805; bupropion NCT01138007 placebo -13.9, 150 mg -14.4 (p 0.853), 300 mg -12.9; duloxetine NCT00406848 primary (Maier, week 13) p 0.397; lithium add-on NCT00931723 -22.8 vs -20.1 (no analysis posted); brexanolone NCT02942004 p 0.0013 / 0.0252, NCT02942017 p 0.0160, NCT02614547 p 0.008; zuranolone NCT02978326 p 0.0028, NCT03000530 part B p < 0.0001. So three of G1's six new rows (bupropion, edivoxetine, eszopiclone) rest only on trials with no separation from placebo on the total. 233 requests 15:33:20 to 15:40:33 UTC confirmed from cache files.
- 2026-12-07T16:02:24Z writing G1_posted_item_results.verify.md.
- 2026-12-07T16:02:24Z report written: G1_posted_item_results.verify.md. Done.

## 3. This step (Fable 5.2, 8 December 2026)

- Read the pass's report and log, the check's report and log, `ctgov/fetch_run.log`; established the routes (record section 9.1).
- Read https://www.nlm.nih.gov/web_policies.html and https://clinicaltrials.gov/about-site/terms-conditions with experiments/read_public_page.py at 05:22 UTC on 8 December 2026 (both read; the second is a script shell with no terms text); saved in `treatment_data_posted_item_results_2026-12-07_pages/`.
- Built the record by anchored replacement on the pass's text (29 edits, each asserted to match once) with the check's corrections; the full step log is `treatment_data_g3_check_recheck_2026-12-08.progress.md` and its continuation in scratch.
