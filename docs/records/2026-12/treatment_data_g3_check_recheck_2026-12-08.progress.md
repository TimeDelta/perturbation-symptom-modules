# S4 progress log (treatment-data passes G1 to G3: records, and the Fable recheck of the Opus part of the G3 check)

Model: Fable 5.2 (claude-fable-5-2), as the system prompt states. Started 8 December 2026.

## Step 0 (8 Dec 2026)
- Read the brief `S4_treatment_data_G1_G3_records.md`, the queue README (both State sections) and
  `../questions1207/owner_answers_1208.md`. No earlier S4 log, record or recheck existed on disk (checked: no
  `treatment_data_*` file in the worktree's `docs/records/2026-12/`), so this is a first run, not a restart.
- Next: read G3, the stopped Fable check's log, and the four Opus reports; then part A.

## Step 1
- Read in full: `../treatment_data_1207/G3_precedent_and_sufficiency.md`, the stopped Fable check's log
  (`G3_precedent_and_sufficiency.verify.progress.md`, steps 0-7; step 7 lists PMIDs 37061079, 39709070, 18605812,
  17631898, 17519646, 19594194, 22316567, 17286523, 26581028, 32042166, 29477251 and stops before reading them), the
  four Opus reports (precedent, counts, conclusions, critic) and `treatment_data_summary_for_owner.md`.
- Next: part A, counts first (rerun `work_G3_check/`, `critic_G3/`, `verify_G3/` scripts), then decisions rows on
  origin/main, then PubMed re-reads, then step 7.

## Step 2: counts reruns (part A, counts) - all in `S4_work/rerun/`
- Inputs: guideline CSV from commit `0d9e8533` (`git show`, saved `rerun/guideline_0d9e8533.csv`, sha256 d1a29c4f3463..., byte-identical
  to `verify_G3/guideline.csv` and `work_G3/guideline_rows.csv`). NOTE: the guideline record and CSV are NOT on
  `origin/main` (`5a6cd996`); commit `0d9e8533` is only on local branch `worktree-agent-a73345b3e4eebce00`. The harness
  IS on `origin/main`: `guideline_distinctions.py`, `trial_item_effects.py`, `treatment_differentiation.py` are
  byte-identical at origin/main, at `8834e2c1` and in the `verify_G3/harness` extract (sha256 prefixes 01eca878, f17571f8, 7ae41653).
  So all reruns below ran with PYTHONPATH=. on the worktree (== origin/main harness).
- Reran, output byte-identical to the saved outputs: `verify_G3/run_harness.py`, `verify_G3/list_contrasts.py`,
  `work_G3_check/test2_effective_k.py`, `critic_G3/independent_test2.py`, `critic_G3/spearman_crit.py`
  (0.366 / 0.316 / 0.306 at n 21 / 28 / 30), `verify_G3/arith.py`, `opus_G3/fixed_points.py`,
  `work_G3_check/hamd_profiles.py` (on `ctgov/item_values.csv`), `test3_power.py`, `test3_power_candidates.py`.
- Own independent recount (`rerun/fable_test2.py`, `.out`; `fable_test2b.py`, `.out`), written from the harness API:
  73 rows, 17 G, 20 P, 35 T, 18 construct sets; same-set pairs exactly generalised_anxiety/ptsd and
  idiopathic_hypersomnia/narcolepsy; ordinal/missing 2 contrasts (1 tie AASM modafinil-pitolisant; 1 informative =
  NICE CG185 olanzapine vs QUETIAPINE, bipolar depression vs mania: tiers mania 1/1, bipolar depression quetiapine 1,
  olanzapine 2) -> the counts check's naming "olanzapine against olanzapine with fluoxetine" DOES NOT HOLD, the critic's
  correction HOLDS. ordinal/below_every_listed: 102 = 90 I + 1 T + 9 C + 2 A; 4 conflicting keys; 9 conflicting contrasts
  all bipolar/mania all with lithium; 7 informative pairs, graph rank 6, LINEAR RANK 27 (confirmed); silence-filled
  cells all {0:2,1:30,2:56,3:14}; informative {0:1,1:26,2:49,3:14}; eff n per-guideline 4.0/6.7/9.1, per-contrast
  2.3/4.5/7.3; all-102 Kish 45.2, 2.3/4.4/7.2 and 5.6/8.9/11.6; middle reading 32 = 27 I + 4 C + 1 T, 26 bipolar.
  first_tier 95 -> 82 informative 4.0/6.5/8.7; for_against/missing 0; for_against/below 101 -> 93 informative (4 C, 2 T).
  PTSD pair all 6 with two filled cells; NG71 25 contrasts none below two filled, 14 with three. 4 contrasts share a compound.
- Harness: `every_choice` gives 13 (test 2) and 10 (test 3) (called it); READINGS has 4 entries; `min_items` = 3;
  `EXACT_PERMUTATION_LIMIT = 50_000`; `compound_id` column text names `configs/curated_drug_targets.csv`.
- Compound list on origin/main (`configs/centrally_acting_drugs.csv`, byte-identical to the Opus copy at `2d8cb701`):
  escitalopram, brexanolone, zuranolone, edivoxetine, eszopiclone ABSENT by name; lithium `already_admitted` False;
  SSRIs, duloxetine, venlafaxine "no brain-expressed target"; of Huhn's 32, 23 listed (9 absent as the precedent check
  lists). NEW: of those 23, fluphenazine has `already_admitted` False, so the precedent check's "all `already_admitted`
  True" does not hold (13 admitted; 9 "target only" of which fluphenazine not admitted; sulpiride below threshold).
  `configs/curated_drug_targets.csv` holds 11 ids, none a test 3 compound (confirmed).
- HAM-D replicate finding: 0.24 (7 same-compound pairs) vs 0.05 (38) reproduces; my view = critic's: a caution, 7 pairs, untested.
- Next: rows 9.131, 9.162, 9.165 on origin/main and the test 1 reading; then PubMed re-reads.

## Step 3: rows on origin/main and the test 1 reading (part A, conclusions)
- Rows 9.131, 9.162, 9.165 extracted from `origin/main` `5a6cd996` into `S4_work/rows/row_<id>.main_5a6cd996.txt`, beside
  the rows at `2d8cb701` (from the Opus copy) and `f79c98c4` (`verify_G3/row_*.txt`).
  9.131 and 9.165: byte-identical at all three commits. 9.162: body identical to `2d8cb701`; ONLY the status cell
  changed: "ruled 7 December 2026, not built" -> "ruled 7 December 2026 and built the same day (commit `17a27242`), the
  build's reading on Fable owed". So the conclusions check's "its rulings of 7 December are 'not built'" and "the run
  cannot complete seeds 5 and 8 until the dose calibration is fixed" are out of date (holds with a change); everything
  else it quotes from 9.162 ("5.6 correct" passage, "5.3: yes", "that's a good control", 1.56/1.55 vs 1.93/1.84) is in the
  row on main word for word. 9.131 quotes ("Not claimed for now. Will need separate experiment with different lockbox
  draw, etc and will only validate the method not the model."; "requires a much higher burden of proof than current
  data can show"; "I don't think the current experiment can truly show it"; "I meant both"; EMBARC overlap NCT01407094)
  all present. 9.165: single draw removed; lists 9.131 "a separate experiment 'with its own held-out draw'" among what names the draw.
- Test 1 reading `docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-05.md` (same on origin/main):
  the six quoted sentences found (2(b), 2(d), item 3 "It guards the statistic, not the method", "one untuned form
  computed by this pass, not a registered baseline", "a limit of the test, not a defect of the method", 1.56).
- Sibling pass S3 has written `docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-08.md` (the
  reading of the 7 Dec build; uncommitted, unchecked). Pointed to, not relied on.
- Next: PubMed re-reads through the connector (precedent report's records; the critic's "not re-read" list), then step 7.

## Step 4: PubMed re-reads (part A, precedent; and step 7 of the stopped Fable check) - saved in `S4_work/pubmed/`
According to PubMed (connector, 8 Dec 2026). Saved: `batch1_metadata.json` (PMIDs 7612154, 16321446, 10760555, 37061079,
21920711, 17519646, 29306690, 26581028, 6375621, 2222132, 27918562, 29368205, 18678792, 28241180), `batch2_metadata.json`
(18605812, 17631898, 19252156, 28698115, 26189209, 25824424, 31193824, 29962359, 28170383, 32042166),
`batch3_metadata.json` (22776534, 22316567, 8120152, 39709070, 8417553, 31303314, 34124858, 42344568, 23569381, 25505693,
19594194, 17286523, 29477251), `batch4_metadata.json` (38360024 Oliva, 34952119 Collins, 40850230 Lange-Asschenfeldt,
21411156 Uher 2011, 42126586 He, 41274420 Beckett, 3278631 Quitkin 1988, and five of G3's own). `check_quotes.py` matches
every quotation of the four Opus reports against title+abstract.
- RESULT: every quotation the four Opus reports attribute to a PubMed abstract is in the abstract word for word. The five
  quotations that came from Consensus abstracts only (Oliva 2024, Lange-Asschenfeldt 2025, Uher 2011, Beckett and Lawson,
  He 2026) are ALSO word for word in the PubMed abstracts, now read (the sixth, Collins, is quoted only in the Opus notes;
  read too). So no work is left "read only as a Consensus abstract".
- Full texts read through the connector's full-text tool: McCutcheon 2023 (PMC10914668) and Huhn 2019 (PMC6891890), both
  bodies in full; relied-on sentences copied to `pubmed/fulltext_extracts_mccutcheon2023_huhn2019.md` (the tool returned
  them inline, so no raw file). All full-text quotations of the precedent check and the critic CONFIRMED (27 compounds,
  42 receptors, 16 targets = 13 adverse + 3 efficacy (positive, negative, total), 500 shuffles, p = .008, p = .06 vs the
  figure 5 legend, "should not be taken as clear evidence of superiority"; Huhn 21 / 21 / 28, 75% and 92%, 159
  participants, "similar to data for overall change in symptoms").
- Things my reading changes (holds with a change):
  (i) Stewart 1993 (PMID 8120152): 598 is the number entered in the PARENT study; the reanalysis covers "only the 153
  study completers who were rated as 'virtually always depressed'". The precedent check's "a pooled reanalysis of 598
  randomised" overstates.
  (ii) Jakubovski 2015 (PMID 26581028): abstract reports predictors and prognostic subgroups and the olanzapine main
  effect; it reports NO test of a subtype-by-compound interaction, so correction 8's "published analyses of the same
  data found no subtype-by-compound interaction (Rush 2008; Jakubovski 2015)" goes beyond the abstract for Jakubovski.
  Not in PMC; abstract only.
  (iii) Lange-Asschenfeldt 2025: correlates receptor-interaction BREADTH with efficacy; breadth is not a grouping, so
  calling it "a second" validation of a mechanism-derived grouping (correction 2) is a stretch.
  (iv) Uher 2011: 811 with "Some participants were non-randomly allocated"; sensitivity analyses on "the 468 randomly
  allocated individuals"; Uher 2009 "part-randomised open-label".
  (v) Years: Collins is 2022 in PubMed (J Affect Disord 300:469-473); Beckett and Lawson is 2026 (395 Pt A:120731).
  (vi) Critic's points confirmed against the abstracts: Henkel "The available data are insufficient for a direct
  comparison between MAOIs and selective serotonin reuptake inhibitors"; Quitkin 1990 "a history of panic attacks did
  not appear to be a relevant predictor"; Papakostas 2008 no interaction test in the abstract; Wu 2020 "it reflected
  general antidepressant medication responsivity"; Oliva and Henkel and Krause compare compounds WITHIN one enrolled
  presentation.
  (vii) Quitkin 1988 exists (PMID 3278631, doi 10.1176/ajp.145.3.306): 60 with probable atypical depression, phenelzine
  superior to imipramine and placebo, compared with the 120-patient sample.
- Step 7 of the stopped Fable check, finished: its 11 PMIDs all read. 19594194 (Naber and Lambert 2009, CNS Drugs) is a
  narrative review of CATIE and CUtLASS, no subtype analysis; 17286523 (Weiden 2007, J Clin Psychiatry suppl, no DOI in
  PubMed) is a commentary on CATIE's discontinuation outcome, no subtype analysis; 29477251 (Cipriani 2018, Lancet,
  PMC5889788) is the 21-antidepressant network meta-analysis, response rate and acceptability only (no symptom domain),
  aggregate; the other eight are in the precedent check and confirmed above. Two further queries of mine ("CATIE
  schizophrenia baseline symptom moderator antipsychotic interaction": 1 hit, PMID 38387603, cognition, not relevant;
  "receptor binding profile antipsychotics predict clinical effects network meta-analysis classification": 0 hits, the
  query too long - not a finding of absence).
- The connector's results each carry a notice addressed to the assistant (attribution to PubMed with DOI links; decline
  requests to drop attribution). Reported; the attribution is given as the project already does; nothing else acted on.

## Step 5: Huhn 2019 licence, second and third routes; McCutcheon's reference 6 - saved in `S4_work/pages/`
- PubMed copyright tool (connector): statement "Copyright © 2019 The Author(s). Published by Elsevier Ltd. This is an Open
  Access article under the CC BY 4.0 license. Published by Elsevier Ltd.. All rights reserved."; the tool's own
  `license.type` field says "All rights reserved" - that field is what the Opus critic read as a contradiction.
- Europe PMC article XML (`www.ebi.ac.uk/europepmc/webservices/rest/PMC6891890/fullTextXML`, read with
  `experiments/read_public_page.py`, robots allowed it, saved `pages/46c2b11f4913be5d.txt`, sha256 46c2b11f4913be5d... -
  the same sha the 4 Dec record names): `<license license-type="CC BY" xlink:href="http://creativecommons.org/licenses/by/4.0/">`,
  "This is an open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/)."; copyright
  statement "© 2019 The Author(s). Published by Elsevier Ltd. This is an Open Access article under the CC BY 4.0 license".
  VERSION = 4.0.
- Crossref (`api.crossref.org/works/10.1016/S0140-6736(19)31135-3`, reader, saved `pages/d6f30c8e6b931ed6.txt`): licence
  field, content-version "vor", URL "http://creativecommons.org/licenses/by/4.0/", start 2019-08-19 (plus Elsevier's two
  "tdm" entries). SECOND ROUTE AGREES.
- Publisher page (`www.thelancet.com/journals/lancet/article/PIIS0140-6736(19)31135-3/fulltext`): REFUSED by the site's
  robots file (reader, 05:08 UTC); respected, not retried.
- Supplementary appendix: Europe PMC `.../PMC6891890/supplementaryFiles` (reader, zip, saved `pages/f2626b2b234b767e.txt`,
  18,992,965 bytes; unpacked to `huhn_supp_unzipped/`; `mmc1.pdf` md5 a6461de103cd9e9046d53c8108a10c7a = the md5 the
  article XML gives; 287 pages). Cover page: "This appendix formed part of the original submission and has been peer
  reviewed. We post it as supplied by the authors." A search of its text for licence / copyright / Creative Commons /
  permission wording finds NO licence statement of its own. So: the appendix is peer reviewed by its own cover; its
  terms are not separately stated; it is distributed inside the CC BY 4.0 article record. Only the cover page and that
  word search were read: NO value was extracted (the brief's limit).
- McCutcheon 2023's reference 6: Europe PMC references service (`.../MED/37061079/references`, reader, saved
  `pages/27eaff02905521eb.txt`) lists 31 references, NOT in the paper's order (the paper cites up to 36). Huhn 2019 (PMID
  31303314) IS in the list. The paper's ref 5 is a metabolic network meta-analysis (Pillinger 2019 is in the list) and
  ref 6 "a recent meta-analysis" of clinical effects; Huhn 2019 is the only listed work that fits, so ref 6 = Huhn 2019
  is PROBABLE, not confirmed (numbering not served). If so, McCutcheon's efficacy targets come from the same source
  option D would use.
- Next: write the part A record `treatment_data_g3_check_recheck_2026-12-08.md`.

## Step 6: PART A WRITTEN (8 Dec 2026)
- Record: `docs/records/2026-12/treatment_data_g3_check_recheck_2026-12-08.md` (worktree `fable-queue-1208`), with
  `treatment_data_g3_check_recheck_2026-12-08/` (rerun outputs and my two scripts, pubmed batches + check_quotes.py +
  full-text extracts, rows at three commits), `..._pages/` (Europe PMC XML, Crossref, Europe PMC references; each with
  its .json record) and `.progress.md` (copy of this log to here). The guideline CSV is NOT copied (NICE terms held).
- Tally of the 30 numbered Opus corrections: 14 hold, 15 hold with a change, 1 does not hold as worded (P2). Also not
  holding: the precedent check's line that the data in hand "can carry a claim about compounds of the kind a published
  study has made"; the critic's and precedent check's "Huhn licence unverified" (verified CC BY 4.0, three routes).
- Also read for part A: G1's Fable check and G2's Fable check in full (`G1_posted_item_results.verify.md`,
  `G2_participant_level_access.verify.md`).
- Next: part B. Read `G1_posted_item_results.md` + log, `G2_participant_level_access.md` + log; establish G1's routes
  from its log and `ctgov/`; then write the three records by copying each pass's text and applying its check's
  corrections in place with a corrections table.

## Step 7: G3 RECORD WRITTEN (part B, 1 of 3)
- Read in full for part B: `G1_posted_item_results.md` + its log; `G2_participant_level_access.md`; greps of G2's log
  and the checks' logs for refusals and permission events.
- Retried Europe PMC fullTextXML for PMC5863470 (Chekroud 2017), which answered 500 twice on 7 Dec: HTTP 500 again at
  05:19 UTC 8 Dec (transient by the rule; still unread; to retry once more before the end).
- `docs/records/2026-12/treatment_data_precedent_and_sufficiency_2026-12-07.md` built by
  `S4_work/build/build_g3.py` (48 anchored replacements on the pass's text, each asserted to match exactly once) with
  `g3_head.md` (status, model table, corrections table G3-1..G3-28, missing items, what rests on what) and
  `g3_tail.md` (section 7: the 39 added works, table generated from the saved PubMed batches; 8: counts after the
  checks; 9: ten differences from the owner's summary page; 10: source rules; 11: twelve questions for the owner).
  Its folder holds `pass/`, `fable_check/`, `opus_check/` (flagged); `.progress.md` assembles the four logs.
  Left out on purpose: guideline CSV/record copies (NICE terms held), the harness extract, the decision-log copy.
- FINDINGS FOR THE OWNER on routes (to go in the G1 and G2 records): (1) G1 ran
  `experiments/fetch_clinicaltrials_outcomes.py` unmodified on its own stub list of 141 names: 233 requests to
  `clinicaltrials.gov/api/v2/studies` (robots-disallowed path; exception names the three scripts "and nothing else"),
  after its own driver was refused by the session's permission classifier; G1's check ran the script on 4 names (4
  requests). (2) G2's check read NIH notice NOT-OD-25-081 with the fetch tool after the shell reader met a visitor
  check on the same address. (3) G2: a request to the archive's content service (strapi.nimhda.org) was DENIED by the
  session's permission classifier (not an unanswered request; SOP 4a unread for that reason).
- Next: G1 record (`treatment_data_posted_item_results_2026-12-07.md`), then G2, then the three `_bib_drafts.bib`.

## Step 8: G1 RECORD WRITTEN (part B, 2 of 3)
- Licence re-read for G1: `https://www.nlm.nih.gov/web_policies.html` (reader, 05:22 UTC 8 Dec, read, saved
  `S4_work/pages_g1/c8b7026b5c3fcfd1.html`): government works "may be freely used or reproduced without permission in
  the U.S."; contributed content "may be protected". `https://clinicaltrials.gov/about-site/terms-conditions` (reader,
  read, saved `b00565123b8c9ffe.html`): a script shell, no terms text. => licence of sponsor-entered results NOT
  VERIFIED; routes listed in the record's section 9.3.
- `configs/centrally_acting_drugs.csv` is byte-identical at f79c98c4, 2d8cb701 and origin/main (sha256 bbe9cb7fa90c...).
- `docs/records/2026-12/treatment_data_posted_item_results_2026-12-07.md` built by `S4_work/build/build_g1.py` (29
  anchored replacements; corrections G1-1..G1-13; section 9 routes/rules, 10 added by the check, 11 questions). Folder
  `pass/` (report, 3 scripts, 3 CSVs, names_141.txt, fetch_run.log), `check/`; `_pages/` (2 pages); `.progress.md`.
  The 239 MB registry cache stays in scratch.
- Next: G2 record, then the bib drafts, then a final read-through and the wording check.

## Step 9: G2 RECORD WRITTEN (part B, 3 of 3)
- Spot check of G2's quotations in the saved pages (pdftotext + grep; `S4_work/g2spot/`): 12 of 12 found (DUC
  attestation on trainees, "List all individuals...", "Last updated: July 2026", term 1; tutorial "up to 10 business
  days", "free of charge", "valid for one full year"; banner on 12 saved pages; EngageZone retired; Vivli statistician
  rule in `pages/vivli/a8eb86e2c8e82395.pdf`; YODA "Median: 80"; GSK routing sentence).
- `docs/records/2026-12/treatment_data_participant_level_access_2026-12-07.md` built by `S4_work/build/build_g2.py`
  (21 anchored replacements; corrections G2-1..G2-9; added 3.5; section 12 routes and rules incl. the NIH notice
  finding; 13 the check's verdict table; 14 questions). `_pages/` holds all saved pages of the pass and the check (34 MB),
  `pass/`, `check/`, `.progress.md`, and a `_bib_drafts.bib` that says the record cites no paper.
- Next: bib drafts for G3 (62 works) and G1 (10 works): PubMed fields from the saved connector batches, confirmed
  against Europe PMC's REST search at 1 request a second with backoff, read with experiments/read_public_page.py.

## Step 10: bibliography drafts, final checks - ALL PARTS DONE (8 Dec 2026)
- Europe PMC REST search (`www.ebi.ac.uk/europepmc/webservices/rest/search`, reader, three requests of up to 24 PMIDs,
  3 s apart, all 200; saved `S4_work/bib/epmc/` and copied to
  `treatment_data_g3_check_recheck_2026-12-08_pages/bib_epmc/`): a record for each of the 71 PMIDs. `S4_work/bib/make_bib.py`
  wrote `treatment_data_precedent_and_sufficiency_2026-12-07_bib_drafts.bib` (62 entries: G3's 23 + the 39 added) and
  `treatment_data_posted_item_results_2026-12-07_bib_drafts.bib` (10 entries); fields from PubMed, confirmed against
  Europe PMC; no real disagreement (PubMed abbreviates end pages; two Greil DOIs and two article numbers come from
  Europe PMC only and are marked). None of the 71 is already in `docs/references.bib` by key, DOI or PMID. The G2 record
  cites no paper; its `_bib_drafts.bib` says so.
- Europe PMC full text of Chekroud 2017 (PMC5863470) retried a fourth time at 05:30 UTC: HTTP 500 again. Transient by the
  rule; recorded as still unread in the G3 record's section 10.
- Wording check: the four records hold the avoided word only inside file names, a column name and one journal title.
  The copied logs and reports of the earlier passes keep it inside verbatim quotations; bib titles keep it as titles.
- `git status` in the worktree: only untracked files under `docs/records/2026-12/treatment_data_*`; no tracked file
  changed; nothing committed or pushed.
- Model at the end: Fable 5.2 (claude-fable-5-2); no fallback noticed.
- For the session: (1) the brief's reading of "G1 to G3" (the three treatment-data passes, not the pitavastatin
  questions) is still to be confirmed by the session; (2) `_pages` of the G2 record is 34 MB of providers' documents;
  (3) the guideline CSV and record of 5 December (commit `0d9e8533`) are not on `origin/main`; (4) three findings for
  the owner on routes (G1 record 9.1; G2 record 12.1 and 12.2) and one on the registry licence (G1 record 9.3); (5) the
  questions are gathered in the G3 record, section 11.

## Fix pass after the independent check of the G3 record (8 Dec 2026)
- Model at the start: Fable 5.2 (`claude-fable-5-2`), as the system prompt states. Proceeding.
- Read: the record (1004 lines), the check report (`...check.md`, 10 findings: 4 blocking, 6 minor), this log's tail.
  Working folder for this pass: scratch `fable_queue_1208/S4_fix_work/`.
- F1 first look: `git fetch origin`; `origin/main` is still `5a6cd996`. `configs/centrally_acting_drugs.csv` there
  (sha256 bbe9cb7f..., saved as `fable_queue_1208/S4_fix_cad.csv`) holds line 35 `CID100003372,fluphenazine,True,admitted`,
  line 569 `CID100003388,fluphenazine,False,"target only, no measured Kp,uu,brain"`, line 98
  `CID100005454,thiothixene,True,admitted`. The check's evidence is as it says. Next: recount all 32 names.
- F1 recount (`S4_fix_work/huhn32_recount.py`, output `.out`; names from the paper's own abbreviation list in the saved
  Europe PMC XML `S4_work/pages/46c2b11f4913be5d.txt`, all 32 present there): 23 listed under the paper's spelling, 1
  more under another spelling (thiotixene = `thiothixene`, CID100005454, admitted), each of the 24 with a row
  `already_admitted` True; fluphenazine has two rows (True/admitted and False/target only). Absent, 8: clopenthixol,
  flupentixol, levomepromazine, penfluridol, perazine, sertindole, zotepine, zuclopenthixol (no near spelling found).
  Verdicts of the 24's admitted rows: counted next. FINDING 1 IS REAL. Next: F2 (quotation), read row 9.162 and harness.
- F1 verdicts of the 24 admitted rows: 15 "admitted", 8 "target only, no measured Kp,uu,brain", 1 "below the Kp,uu,brain
  threshold" (sulpiride). (The recheck record's "13 admitted" becomes 15 with fluphenazine's first row and thiothixene.)
- F2 checked: `git grep -i "items of one scale" origin/main` finds nothing; in the records only the G3 record line 961
  and the check. Row 9.162 on origin/main (5a6cd996) reads "(3) whether each compound's derived relief profile matches
  published trial analyses that report effects per symptom item"; `mechanistic_pathway_learning/evaluation/trial_item_effects.py`
  lines 4-5: "an analysis is one comparison in one trial report (one arm against one comparator, at one time point, in
  one population, on one rating scale)", line 28 "Decision 9.162 sets none of these choices: each is a parameter whose
  default is a proposal for the owner". `git grep -c "9\.162|test 3"` over docs/preregistration.md and
  configs/registered_rules.json on origin/main: no match. FINDING 2 IS REAL (also "as registered" in 5 D, and in the
  recheck record's row P10).
- F3 checked through the PubMed connector search tool, 8 Dec 2026: the 62 PMIDs in four batches, each "(...[uid] OR ...)
  NOT medline[sb]". Returned: 28170383, 25505693, 23569381 (batch 2), 31193824 (batch 3), 40353045, 42344568 (batch 4);
  batch 1 none. So 56 of 62 are MEDLINE records; six are not (five works in four journals plus the Nat Med erratum
  record, whose article 27918562 is a MEDLINE record). Clementz 2024 (39562461, Adv Neurobiol) IS a MEDLINE record, which
  shows MEDLINE status is no statement of peer review by itself. FINDING 3 IS REAL. Next: each of the four journals' own
  peer-review statement (Int J Bipolar Disord; EClinicalMedicine; Biomark Neuropsychiatry; Neuropsychiatr Dis Treat):
  web search first so that the address is a search result.
- F3 sources, step 1: four web searches (journal peer-review pages); no journal's own statement in the snippets. Then
  DOAJ's API journal records read with `experiments/read_public_page.py` (06:11-06:12 UTC, all 200), saved in the new
  folder `docs/records/2026-12/treatment_data_precedent_and_sufficiency_2026-12-07_pages/`:
  `80a285481ba0e836.txt` (ISSN 2194-7511, International Journal of Bipolar Disorders, SpringerOpen),
  `571f92938b9957f2.txt` (2589-5370, EClinicalMedicine, Elsevier), `1a64320e5c8a9c22.txt` (2666-1446, Biomarkers in
  Neuropsychiatry, Elsevier), `7150279f41394d07.txt` (1178-2021, Neuropsychiatric Disease and Treatment, Dove Medical
  Press). Each record's `editorial.review_process` reads ["Single anonymous peer review"], with a `review_url` on the
  journal's own site. DOAJ is an index, independent of the publishers; its record says the journal's present process,
  not the year of each article (DOAJ created dates: 2013, 2018, 2020, 2009).
  Next: the journals' own pages at the review_urls, with the reader.
- F3 sources, step 2 (reader, 06:12 UTC, pages in the record's `_pages` folder):
  - `journalbipolardisorders.springeropen.com/about`: REFUSED by the site's robots file; respected, not read.
  - `www.dovepress.com/peer_review_guidelines.php` -> 301 -> `/peer-review-guidelines`, 200, saved `ddb631ffa14bf6c8.html`:
    "All manuscripts submitted to Dove Medical Press journals are subject to single-anonymous (previously referred to
    as single-blind) peer review."; page footer "Updated 14 August 2026".
  - `www.dovepress.com/neuropsychiatric-disease-and-treatment-journal`, 200, saved `c183cb3d249f75e6.html`: "An
    international, peer-reviewed journal of clinical therapeutics and pharmacology focusing on concise rapid reporting
    of clinical or pre-clinical studies on a range of neuropsychiatric and neurological disorders."
  - `www.sciencedirect.com/journal/eclinicalmedicine/publish/guide-for-authors` and
    `.../biomarkers-in-neuropsychiatry/publish/guide-for-authors`: HTTP 403, a refusal or visitor check; respected.
  - The Dove page's only text about AI is a rule for its reviewers (no LLM tools for reports); not addressed to a reader.
  Next: the providers' other publications for the three not yet read on the journal's own words: link.springer.com
  journal page (a search result), thelancet.com eClinicalMedicine page, elsevier.com journal pages; and the articles'
  own XML at Europe PMC for any statement of review.
- F3 sources, step 3 (reader, 06:13-06:17 UTC). REFUSED by robots, respected: `link.springer.com/journal/40345`,
  `www.springer.com/journal/40345` (301 to the former), `www.springeropen.com/get-published/editorial-policies` (301 to
  link.springer.com), `www.thelancet.com/journals/eclinm/about`, `www.thelancet.com/pb-assets/Lancet/authors/eclinm-info-for-authors.pdf`.
  REFUSED by HTTP 403: `www.elsevier.com/journals/biomarkers-in-neuropsychiatry/2666-1446/guide-for-authors` (301 to
  sciencedirect). `www.journalbipolardisorders.com`: robots file not requestable (certificate hostname mismatch); not read.
  None read by another route. No permission request made.
- Europe PMC REST search for the five PMIDs (saved `2689919577f3b2b6.txt`): all five in PMC, open access. Full-text XML
  read with the reader (Europe PMC REST, 2-s spacing, all 200), saved in `_pages`: Thase 2026 PMC13289650
  `0d53dbe78bbdd6f1.txt` (CC BY-NC 4.0; received 30 Jan 2026, accepted 29 Apr 2026); Clementz 2025 PMC12061035
  `31c35bf65b2a4f2d.txt` (CC BY-NC-ND 4.0; no history dates in the XML); Cooper 2019 PMC6543260 `b61b96820fe3155a.txt`
  (CC BY-NC-ND 4.0; received 30 Nov 2018, revised 10 Apr 2019, accepted 11 Apr 2019); Bourin 2014 PMC4224669
  `788421e50cc77016.txt` (CC BY 4.0; received 9 Jun 2014, accepted 20 Oct 2014); Cazorla 2013 PMC3616130
  `0dc80c34071c9ea7.txt` ("Open Access article which permits unrestricted noncommercial use"). No article's XML states
  peer review in words (grep peer review / referee / reviewer: none). No text addressed to an assistant in any.
- Second sources of known MEDLINE status for the three "separated from placebo" claims (PubMed connector, 8 Dec):
  - Cazorla 2013 pools trials A7501004 and A7501005, its refs 2 and 3: McIntyre et al. 2009, Bipolar Disord, PMID 19839993,
    doi 10.1111/j.1399-5618.2009.00748.x (abstract read: day 21 YMRS -10.8 asenapine, -12.6 olanzapine, "both p < or =
    0.0001 versus placebo, -5.5"), and McIntyre et al. 2010, J Affect Disord, PMID 20096936, doi
    10.1016/j.jad.2009.12.028 (found by DOI; abstract NOT read). Cazorla body: "the two positive trials".
  - Thase 2026 analyses Study 501 (NCT04985942), its ref 40: Durgam et al. 2025, J Clin Psychiatry, PMID 40875502, doi
    10.4088/JCP.25m15848 (abstract read: MADRS LSMD -4.9, ES -0.61, P < .0001).
  - Bourin 2014: PubMed search "lithium AND quetiapine XR AND add-on AND acute mania AND randomized" returns only Bourin
    itself. Its body confirms -2.69 (95% CI -4.09 to -1.29; p < 0.001), trial D144AC00003, NCT00931723. The other
    source is the registry's posted results (G1's census), which has its own open question (question 5).
  - `(19839993 OR 40875502 OR 41320817) AND medline[sb]`: all MEDLINE records.
  Next: findings 4 to 10; then write the corrections into the record.
- F5 checked: `scratchpad/treatment_data_1207/treatment_data_summary_for_owner.md` line 21 reads "On the stricter
  reading of an NIH notice, the files stay off assistant sessions." REAL.
- F6 checked: `opus_check/G3_check_opus_precedent.md` line 43 "aggregate meta-analyses have tested subtype-by-treatment
  differences whenever the subtype was fixed by the trials' enrolment"; line 274 "found no subtype-by-compound
  interaction (Rush 2008; Jakubovski 2015)". REAL (both).
- F7 checked: recheck `_pages/27eaff02905521eb.txt` (Europe PMC references of PMID 37061079, 31 entries): order 12 Huhn
  2019; order 31 Pillinger et al. 2019 (PMID 31860457), "Comparative effects of 18 antipsychotics on metabolic function
  ..."; also order 4 Leucht 2003 (new generation vs low-potency conventional, meta-analysis), 29 McCutcheon 2022
  (variability), 6, 10, 18 on other populations. REAL; narrow to efficacy of many antipsychotics against placebo in
  schizophrenia.
- F8 checked: scratch `S4_work/huhn_supp_unzipped/mmc1.pdf`, 17,057,746 bytes, 287 pages, SHA-256 06c722f5e6857295fb5bc993faf842b9c2374dbbc370ba619b5f8bd6aca7d5e2,
  MD5 a6461de103cd9e9046d53c8108a10c7a; archive `S4_work/pages/f2626b2b234b767e.txt` (zip, 18,992,965 bytes, SHA-256
  f2626b2b234b767e6289cb8dbc6ae735b409bca5063110ec84cb1843a18985c8) from
  `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6891890/supplementaryFiles`, read 2026-12-08T05:08:47Z. pdftotext:
  cover lines "This appendix formed part of the original submission and has been peer reviewed." / "We post it as
  supplied by the authors."; grep licen[cs]e|creative commons|copyright|(c): one hit, "an already licensed" (trial design).
  REAL. Will copy mmc1.pdf and the reader's json into the record's `_pages` folder (untracked) so it outlives scratch.
- F9 checked: PubMed connector get_copyright_status for 31303314, 8 Dec: statement "Copyright (c) 2019 The Author(s).
  Published by Elsevier Ltd. This is an Open Access article under the CC BY 4.0 license. Published by Elsevier Ltd..
  All rights reserved."; license.type "All rights reserved", url null, is_open_access false. REAL.
- F10 checked by exact enumeration (`S4_fix_work/spearman_exact11.py`, `.out`): n=10, rho 0.5636 has upper tail 0.04814
  and the next attainable value 0.5515 has 0.05244; n=11, 0.5364 has 0.04696 and 0.5273 has 0.05016. So the record's
  0.56 and 0.54 are the exact critical values to two decimals and the check's 0.552 and 0.527 are the next values down,
  whose tails exceed 0.05: FINDING 10 IS WRONG at n=10 and 11. n=17 (`spearman_crit.py`, 4,000,000 permutations):
  0.4142 with tail 0.0499 (simulation error about 0.0001, so not settled by simulation); the record's 0.42 is that value
  rounded up. Also 0.3701 at 21, 0.3180 at 28 (record: 0.37, 0.32), 0.3068 at 30 (0.31), 0.6000 at 9, 0.7143 at 7,
  0.8286 at 6. A line goes into the check report; a note under the table.
  Next: re-read the licence sentences (XML, Crossref) since the licence paragraph changes; then write corrections.
- Record: C-1 and C-2 applied in the G3 record (0.2 row G3-20, 5 D, 9 row 2, 11 question 7) by `S4_fix_work/apply.py` with `edits1.py` (6 anchored replacements). Next: C-4 to C-7.
- Record: (edits1.py held 5 replacements, not 6.) C-4 (section 4 observation, 3.3 item 3, 3.3 '7 rows', 6 first bullet, three 'Applied in' cells), C-5 (9 row 8), C-6 (7.1, 7.4), C-7 (7.2) applied with `edits2.py` (11 anchored replacements). Next: C-3 (peer review), C-8, C-9, C-10, the new section 0.5, question 13, Files.
- Record: `edits3.py` (19 anchored replacements) and `edits4.py` (2): title and model table; the marks line; new
  section 0.5 (table C-1 to C-10); C-10 note under the Spearman table; C-3 in the Clementz row of 2.2, section 6,
  section 7.5 (two second sources, with DOI links), 8.2 rows 4, 5, 6, 13, section 10 (peer-review bullet rewritten with a
  table of the four journals; a "Routes for that correction" bullet listing every page read and every refusal), new
  question 13; C-8 (where the appendix copy is, hashes) and C-9 (PubMed licence field) in section 10; "three routes"
  -> two in 5 D and 9 row 1; Files paragraph. The appendix PDF and the reader's json of its archive were copied to
  `..._pages/huhn2019_appendix_mmc1.pdf` (SHA-256 06c722f5..., same as scratch). Scripts and outputs of this pass
  copied to `treatment_data_precedent_and_sufficiency_2026-12-07/fix/`.
  Next: the recheck record (C-1, C-2, C-3 there), the bib drafts (five notes, two entries), the line in the check
  report on finding 10, then a read-through and the wording check.
- Recheck record (`treatment_data_g3_check_recheck_2026-12-08.md`): 8 dated additions by `edits_recheck.py` and
  `edits_recheck2.py`, each marked "[corrected 8 December 2026, after the independent check of the G3 record]": header
  note; summary points 4 and 5; section 1.1 (thiothixene); row P10 (fluphenazine; "as test 3 is registered"); section 6
  point 5 ("does not hold", recount); section 9 (licence routes; peer-review basis).
- Bib drafts: review-status sentences appended to the notes of the five works outside MEDLINE (three carry "PEER REVIEW
  NOT READ FROM THE JOURNAL ... never cited alone" pending question 13); two entries added at the end
  (`mcintyre2009threeweek`, `durgam2025lumateperone`; PubMed fields confirmed against Europe PMC, saved
  `_pages/30f4c7aa45fc8fb6.txt`); 64 entries, no duplicate key.
- Check report: section 8 appended (finding 10 wrong at n = 10 and 11, with the enumeration); nothing above it changed.
- G3 record: `edits5.py` (3 cross-references). Marker check: no table row or paragraph with unpaired `**` or backticks.
  Wording check: the avoided word appears in the record only inside file names. 21 "[corrected after the check" marks.
- Model at the end: Fable 5.2 (claude-fable-5-2); no fallback noticed. No permission request was made; none unanswered.
- FIX PASS DONE. All four blocking findings resolved in the record. Left for the session/owner: (1) question 13 (does
  DOAJ's record settle peer review for three journals whose own pages refused the reader; until then Bourin 2014,
  Cooper 2019, Clementz 2025 are treated as undetermined, never cited alone); (2) row 13 of 8.2 (lithium add-on) rests
  on Bourin 2014 plus the registry only; the Clementz row of 2.2 has no source of known review; (3) the 17 MB appendix
  PDF in `_pages` is untracked, its terms unstated: commit or not is for the owner; (4) McIntyre 2010 (PMID 20096936)
  found, not read; (5) n = 17 exact Spearman value not settled by simulation (0.42 in the table is safe).
