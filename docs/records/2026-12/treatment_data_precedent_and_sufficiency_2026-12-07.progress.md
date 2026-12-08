# Progress logs behind the record `treatment_data_precedent_and_sufficiency_2026-12-07.md`

Four logs in order: the pass (Fable 5.2, 7 December 2026); its first check, stopped at step 7 (Fable 5.2); the four Opus logs (Opus 5.5, under the owner's waiver; flagged); and the step that rechecked the Opus part and wrote the record (Fable 5.2, 8 December 2026), which is the scratch log copied as `treatment_data_g3_check_recheck_2026-12-08.progress.md` and continued at the end of this file.

## 1. The pass's log (Fable 5.2)

### G3 progress log (precedent and sufficiency), 7 December 2026

Pass on claude-fable-5-2. Report: G3_precedent_and_sufficiency.md (same directory). Repository read-only at f79c98c4.

- Step 0 (15:45 UTC): directory exists with G1 and G2 files from sibling passes; not touched. Read decision rows 9.131, 9.162, 9.165.
  Next: read the test 3 record, the test 2 record (0d9e8533) and the planted-world reading.
- Step 1: read docs/records/2026-12/item_level_trial_effects_2026-12-05.md (main, f79c98c4) whole; read
  guideline_treatment_distinctions_2026-12-05.md at 0d9e8533, sections 1 to 4 (22 rows; construct sets differ outright only in
  rows 1, 3, 4, 8, 11, 12, 14, 15; row 4 rests on catatonia, not scored; rows 2, 9, 13 same construct set).
- Step 2: read the harness docstrings on branch treatment-diff-tests-2-3-2026-12-05 (head 8834e2c1):
  guideline_distinctions.py (unit = interaction contrast P1,P2 x Ta,Tb within one guideline; score = share agreeing, chance
  0.5; null = permutation of treatment columns) and trial_item_effects.py (per-analysis Spearman over items; statistic = mean
  own-compound correlation or mean rank; null = permutation of arm compounds over analyses; "an arm of several is not scored").
  Consequence to work out in (b): a permutation null over k compounds has at most k! assignments, so the smallest
  attainable p is 1/k!; pooled-class rows are not scorable as one compound.
  Next: part (a) literature through the PubMed connector.
- Step 3 (PubMed connector, records with abstracts; abstracts only unless said; all journal articles, peer reviewed):
  - Chekroud 2017 JAMA Psychiatry PMID 28241180 PMC5863470 doi 10.1001/jamapsychiatry.2017.0025. Data: STAR*D n=4039 (clusters),
    CO-MED n=640 (replication), ITT both n=4706, plus "7 additional placebo and active-comparator phase 3 trials of duloxetine
    (n = 2515)". 9 treatments. Quote: "Antidepressants in general (8 of 9 treatments) were more effective for core emotional
    symptoms than for sleep or atypical symptoms." "Three symptom clusters". Claim: "These clusters differ in their
    responsiveness to treatment both within and across different antidepressant medications."
  - Bondar 2020 Lancet Psychiatry PMID 32199509 doi 10.1016/S2215-0366(20)30060-2. TADS, 439 adolescents, fluoxetine, CBT, both,
    placebo; two clusters; cluster 1 -5.8 (2.8-8.9) combo, -4.1 (1.1-7.1) fluoxetine vs placebo; cluster 2 "no significant
    differences". One trial.
  - Uher 2012 Psychol Med PMID 21929846 PMC3787526 doi 10.1017/S0033291711001905. GENDEP n=811 (escitalopram, nortriptyline),
    replication STAR*D level 1 n=3637 (citalopram). Interest-activity dimension "strongly predicted poor treatment outcome in
    GENDEP, irrespective of overall depression severity, antidepressant type and outcome measure used" => prognostic, NOT
    differential between compounds.
  - Arnow 2015 Am J Psychiatry PMID 25815419 doi 10.1176/appi.ajp.2015.14020181. iSPOT-D N=1008 randomised to escitalopram,
    sertraline, venlafaxine XR. "depression subtype was not a moderator of treatment effect"; "subtypes may be of minimal value in
    antidepressant selection". NULL for melancholic/atypical/anxious subtypes.
  - Drysdale 2017 Nat Med PMID 27918562 PMC5624035 doi 10.1038/nm.4246. n=1188 fMRI, four biotypes; "They also predict
    responsiveness to transcranial magnetic stimulation therapy (n = 154)". Own multisite data.
  - Dinga 2019 Neuroimage Clin PMID 30935858 PMC6543446 doi 10.1016/j.nicl.2019.101796. n=187; "neither canonical correlations
    nor clusters were statistically significant"; evidence "should be interpreted with caution".
  - Chekroud 2024 Science PMID 38207039 doi 10.1126/science.adg8538. Antipsychotic trials in schizophrenia; "Models predicted
    patient outcomes with high accuracy within the trial in which the model was developed but performed no better than chance
    when applied out-of-sample." (number of trials and source not in abstract; to check.)
  Next: EMBARC/CRP moderators, Tozzi 2024 biotypes, variance-ratio meta-analyses (Maslej, Winkelbeiner), schizophrenia and
  bipolar precedents, STAR*D anxious depression (Fava 2008), CATIE-based subtype work.
- Step 4 (PubMed connector, abstracts):
  - Tozzi 2024 Nat Med PMID 38886626 PMC11271415 doi 10.1038/s41591-024-03057-9. fMRI "when treatment free (n = 801) and after
    randomization to pharmacotherapy or behavioral therapy (n = 250)"; six biotypes "distinguished by symptoms, behavioral
    performance [...] and response to pharmacotherapy as well as behavioral therapy". Own multi-study data.
  - Uher 2014 Am J Psychiatry PMID 25017001 doi 10.1176/appi.ajp.2014.14010094. GENDEP, n=241 (escitalopram 115, nortriptyline
    126). "CRP level at baseline differentially predicted treatment outcome with the two antidepressants (CRP-drug interaction:
    β=3.27, 95% CI=1.65, 4.89)"; 3 MADRS points either way; ">10% of individual-level variance". One trial, two compounds.
  - Jha 2017 Psychoneuroendocrinology PMID 28187400 PMC6080717 doi 10.1016/j.psyneuen.2017.01.023. CO-MED subset n=106
    (escitalopram+placebo 51, bupropion+escitalopram 55). "Baseline CRP levels relate differentially to antidepressant treatment
    outcomes"; estimated remission 53.1% vs 41.5% with CRP-based assignment, NNT 8.6. One trial, two arms.
  - Winkelbeiner 2019 JAMA Psychiatry PMID 31158853 PMC6547253 doi 10.1001/jamapsychiatry.2019.1530. 52 RCTs, 15 360 patients;
    variability ratio 0.97 (0.95-0.99); "although the study cannot rule out that subsets of patients respond differently to
    treatment, it suggests that the average treatment effect is a reasonable assumption for the individual patient".
  - Maslej 2021 JAMA Psychiatry PMID 33595620 PMC7890446 doi 10.1001/jamapsychiatry.2020.4564. 91 trials, 18 965 participants;
    1.02 (0.99-1.05); "it does not provide empirical support for personalizing antidepressant treatment based solely on total
    depression scores. Future studies should explore whether individual symptom scores or biomarkers are associated with
    variability in response".
  Next: Wu 2020 (EMBARC EEG), Fava 2008, Swann 1997, B-SNIP results, a schizophrenia subtype-by-treatment precedent, bipolar.
- Step 5 (PubMed connector, abstracts):
  - Rolle 2020 JAMA Psychiatry PMID 31895437 PMC6990859 doi 10.1001/jamapsychiatry.2019.3867. EMBARC, n=221, sertraline vs placebo;
    "nonprespecified secondary analysis"; EEG connectivity moderates sertraline vs placebo. (The search for Wu 2020 Nat Biotechnol
    returned this instead; Wu 2020 not read.)
  - Rush 2008 Arch Gen Psychiatry PMID 18678792 doi 10.1001/archpsyc.65.8.870. STAR*D step 2, N=727, bupropion SR / sertraline /
    venlafaxine XR. "Clinical, demographic, and treatment history were of little value in recommending 1 medication vs another as
    a second-step treatment". NULL for differential prediction (incl. anxious, melancholic features).
  - Swann 1997 Arch Gen Psychiatry PMID 9006398 doi 10.1001/archpsyc.1997.01830130041008. One RCT, 179 patients, divalproex /
    lithium / placebo 2:1:2. "Depressive symptoms were associated with poor antimanic response to lithium and with better
    response to divalproex." "lithium and divalproex may be most effective in clinically and biologically distinct groups".
  - Clementz 2025 Biomark Neuropsychiatry PMID 40353045 PMC12061035 doi 10.1016/j.bionps.2024.100117: B-SNIP biotypes, n=1907,
    classifier only; "can support Biotype-specific etiological and treatment investigations" = treatment not yet tested.
  - Clementz 2024 Adv Neurobiol PMID 39562461 PMC12054367 doi 10.1007/978-3-031-69491-2_23 (book-series review; peer review
    undetermined, not cited alone): "preliminary cross-sectional B-SNIP data suggest that Biotype-1 cases may have physiological
    features that predict a more favorable response to clozapine".
  Next: Huhn 2019 (per-compound symptom domains), negative-symptom differential (Krause 2018, Nemeth 2017), bipolar lithium vs
  carbamazepine classical features, Chekroud 2017 full text for data access.
- Step 6 (PubMed connector, abstracts):
  - Huhn 2019 Lancet PMID 31303314 PMC6891890 doi 10.1016/S0140-6736(19)31135-3. 402 studies, 53 463 participants, 32
    antipsychotics. Per-compound SMD vs placebo by symptom domain: positive (31 179 participants) "from -0.69 [...] for
    amisulpride to -0.17 [...] for brexpiprazole", negative (32 015) "from -0.62 [...] clozapine to -0.10 [...] flupentixol",
    depressive (19 683) "from -0.90 [...] sulpiride to 0.04 [...] flupentixol". "There are some efficacy differences between
    antipsychotics, but most of them are gradual rather than discrete. Differences in side-effects are more marked."
    => a PUBLIC domain-level (3 domains) per-compound source for test 3 not in the 5 Dec record; open in PMC.
  - Krause 2018 Eur Arch Psychiatry Clin Neurosci PMID 29368205 doi 10.1007/s00406-018-0869-3. 21 RCTs, 3451 participants;
    predominant negative symptoms: amisulpride > placebo (N=4, n=590, SMD 0.47), cariprazine > risperidone (N=1, n=456,
    SMD -0.29). Presentation-defined trials, aggregate data.
  - Greil & Kleindienst 1999 Int Clin Psychopharmacol PMID 10529070 (bipolar I, n=114: "Lithium was superior to carbamazepine")
    and PMID 10529071 (bipolar II/NOS, n=57: "no significant differences"). MAP study, one RCT, subgroup analyses. No DOI in
    the PubMed records.
  Next: Chekroud 2017 full text for the data-access route of the duloxetine trials; then the arithmetic for (b).
- Step 7: Chekroud 2017 full text. Connector: "PMC sent no full text for PMC5863470"; its Key Points give "Individual patient
  data from 9 clinical trials of major depression in 7221 patients". Second route, PMC page via read_public_page.py: refused
  (human check, HTTP 200, 15:47:07Z), respected. Third route, Europe PMC REST fullTextXML: HTTP 500 transient (15:47:13Z); to
  retry once. So the access route for its 7 duloxetine trials is not read here (the 5 Dec record shows the same Lilly trials
  were obtained through CSDR by de Vries 2019 and Lisinski 2020).
- Step 8 (measurement on the 5 Dec input, no model involved): saved the CSV of 0d9e8533 to work_G3/guideline_rows.csv and
  re-implemented the harness's contrast rule (coded_preferences + guideline_contrasts of guideline_distinctions.py at 8834e2c1)
  in work_G3/count_contrasts.py. Result: 73 rows, 17 guidelines, 20 presentations (18 distinct construct sets), 35 treatments.
  DEFAULT unit/coding/unlisted (interaction / ordinal / missing): **2 contrasts** (mania vs bipolar depression in NICE CG185;
  narcolepsy vs idiopathic hypersomnia in AASM 2021, the latter between identical construct sets, so a guaranteed tie).
  With unlisted = below_every_listed: 102 contrasts in 9 guidelines over 9 presentation pairs; 66 of the 102 are mania vs
  bipolar depression (CANMAT/ISBD 30, NICE CG185 22, VA/DoD 14), 25 are three Parkinson's pairs of NICE NG71.
  within_presentation / ordinal / missing: 41 contrasts, 11 guidelines.
  This is my re-implementation, to be confirmed by running the harness itself.
  Next: arithmetic script (binomial sign test, fixed-point permutation test, Spearman critical values, design effect).
- Step 9: arithmetic run: work_G3/arithmetic.py -> work_G3/arithmetic_output.txt (sign test table, smallest k per agreement
  rate, design effect, fixed-point permutation test, Spearman critical values, SSRI vs duloxetine HDRS profile Spearman 0.913,
  chance sign agreement under skewed marginals). Europe PMC retry at 15:49:19Z: HTTP 500 again (transient); left.
- Step 10 (PubMed connector, abstracts):
  - Demjaha 2012 Am J Psychiatry PMID 23034655 doi 10.1176/appi.ajp.2012.12010144: 12 treatment-resistant, 12 responders, 12
    controls, [18F]-DOPA PET; responders higher than resistant (effect size 1.11); cross-sectional, own data.
  - Hou 2016 Lancet PMID 26806518 PMC4814312 doi 10.1016/S0140-6736(16)00143-4: ConLiGen GWAS, 2563 patients, 22 sites; one
    locus; prospective 73 patients, HR 3.8 (1.1-13.0); "Further studies are needed". One compound (lithium), not differential.
  - PMID 19213202 (Hungarian review of CATIE-AD): not relevant, not used.
  - Not found by the searches run: a CATIE-based symptom-subtype by antipsychotic analysis (two long queries returned 0;
    not refined). Wu 2020 Nat Biotechnol not read. Chekroud 2024 Science: abstract only.
- Sibling passes' results seen in this directory (not verified by me): G1 = ClinicalTrials.gov posted per-item results, 21
  whole-scale trials, 8 compounds, PANSS none, "Test 3 rows: 7 -> 13 tabulated, 13 -> 19 with figures"; G2 = participant-level
  routes.
- Next: write the report (sections 1 to 6).
- Step 11: report sections 1 and 2 written.
- Step 12: report section 3 written (3.1 sign test, 3.2 test 2 incl. contrast counts, 3.3 test 3).
- Step 13: report sections 4 (claims table), 5 (options A to F) and 6 (limits) written. Report complete at
  G3_precedent_and_sufficiency.md. Not done: full texts; harness run to confirm the contrast count; power simulation of the
  harness's real statistic; bibliography entries.
- Step 14: three small corrections to the report (Krause 2018 as the aggregate exception; note on the quoted word).

## 2. The Fable check's log, steps 0 to 7 (Fable 5.2; stopped by the usage limit)

### Verify progress log for G3 (started 2026-12-07)
- step 0: listing directory, reading G3 report and progress log. Next: read report.
- step 1: read G3 report in full (456 lines). Reran sign-test, fixed-point, design-effect arithmetic with own script verify_G3/arith.py: all table cells reproduce. Notes: k=50 attained alpha is 0.0325 (report 0.033, rounding); "smallest k for 80% power" is first-crossing, power is non-monotone (k=9,10 at rate .9 are 0.77, 0.74 <0.8; k=38,39,41 at .7 below .8). Next: Spearman criticals, count_contrasts vs harness at 8834e2c1, 0.91 correlation, quotations via PubMed.
- step 2: extracted harness package at 8834e2c1 (git archive) to verify_G3/harness and ran its own load_guideline_rows / coded_preferences / guideline_contrasts on the CSV at 0d9e8533 (verify_G3/run_harness.py). 73 kept, 0 rejected; 17 guidelines, 20 presentations, 35 treatments, 18 distinct construct sets. Contrast counts CONFIRMED by harness: 2 / 102 / 95 / 101 / 41 / 176; guidelines 2/9/9/9/11/13; pairs 2/9/9/9; mania-vs-bipolar-depression 30+22+14=66; NICE NG71 25; other five pairs 11. READINGS has 4 entries so 1,152 holds. NOT in G3: for_against/missing gives 0 contrasts; below_every_listed yields 4 conflicting contrasts (guidelines in opposite directions); 18 distinct construct sets over 20 presentations.
  Next: item-level record (0.91 Spearman, row counts), guideline record (13 of 22 scorable), then quotations.
- step 3: item-level record (f79c98c4) read: sections 7, 8, appendix. Spearman 0.913 / Pearson 0.944 CONFIRMED (scipy); 14/17 and 16/17 positive CONFIRMED; all 30 PANSS positive CONFIRMED. Spearman criticals confirmed (exact n<=7; standard tables otherwise). Mapping counts: MADRS 8 on 7 OK, YMRS 7 on 6 OK, PANSS 22 on 11 OK; HDRS: I count 12 mapped items (1,3,4,5,6,7,8,9,10,11,13,14) on 9 distinct values, report says 13 -> small error. At construct level (9 values) SSRI vs duloxetine Spearman is 0.88 (my computation; G3 did not compute it on the scale the harness scores).
  Next: guideline record 0d9e8533 table for 13-of-22 scorable.
- step 4: guideline record (0d9e8533) section 3 and CSV read. Two-source count among G3's 13 "scorable" = 7 CONFIRMED against the record's own counts line. FOUND: (a) the CSV maps bipolar_depression to depressed_mood;anhedonia;elevated_mood_or_mania, NOT the same set as unipolar_depression (depressed_mood;anhedonia): G3's "row 2 ties by construction" follows the record's table, not the CSV the harness reads; and mania's construct (elevated_mood_or_mania) is inside bipolar_depression's set, which dilutes the pair supplying 66 of 102 contrasts. (b) the only same-set pairs in the CSV are generalised_anxiety/ptsd and narcolepsy/idiopathic_hypersomnia. (c) under below_every_listed, 100 of 102 contrasts have at least one silence-filled cell (30 one, 56 two, 14 three); verify_G3/list_contrasts.py. (d) the nice_ng97 alzheimers/lewy-body "pair" (2 contrasts) is an artefact: treatment `cholinesterase_inhibitor` (group incl. donepezil, rivastigmine) vs its own members, both cells silence-filled; 4 of 102 contrasts pit a treatment against one sharing a compound. So informative pairs are at most 7 of the 9, three of them inside one guideline (NG71) over 3 presentations. (e) only 20 presentations in CSV; rows 12,13,16-22 of the record have no CSV rows or one side, so the "13 one-sign" count is not something the built harness can score.
  Next: quotations via PubMed connector for the 23 works.
- step 5: all 23 PubMed records re-read through the connector (saved verify_G3/pubmed/batch1.json, batch2.json); verify_G3/check_quotes.py matched every quotation against title+abstract. All DOIs match. All quotations found word for word except: (i) Chekroud 2017 "Individual patient data from 9 clinical trials of major depression in 7221 patients" is NOT in the PubMed abstract; it is in the Key Points block that the connector's full-text tool returns for PMC5863470 (confirmed by my own call) - so quotation is genuine but its stated source ("PubMed's records", "abstract") is imprecise; (ii) Krause 2018 two quotes close a parenthesis early, dropping the CI without "[...]"; (iii) Huhn 2019 negative/depressive quotes reorder "(-0.84 to -0.39; clozapine)" as "[...] clozapine" - elision alters punctuation; numbers right. All sample sizes, CIs, effect sizes in section 2 tables found in the abstracts (439; 811/3637; 1008; 727; 179 2:1:2; 114/57; 21/3451; 1188/154; 187; 801/250; 241,115,126, 3.27; 106,51,55, 53.1/41.5; 221; 12, 1.11; 1907; 2563,22,73,3.8; 91/18 965/1.02; 52/15 360/0.97; 402/53 463/32).
- step 6: decisions 9.131, 9.162, 9.165 read at f79c98c4. EMBARC overlap quote confirmed in 9.131. FOUND: option F calls hypothesis mining "the fallback ... in reserve" without saying that 9.131 records the owner on 23 Nov 2026: "Not claimed for now ... the exam claims neither hypothesis mining nor the recovery of causal links", "requires a much higher burden of proof than current data can show", and that the single lockbox draw it would need was removed by 9.165.
- step 7: PubMed searches for what G3 missed: McCutcheon data-driven taxonomy (PMIDs 37061079, 39709070), Papakostas pooled bupropion/SSRI anxious depression (18605812, 17631898, 17519646), CATIE moderators (19594194, 22316567, 17286523, 26581028), Wu 2020 EMBARC (32042166?), Cipriani 2018 (29477251). Next: read those abstracts.

## 3. The Opus check's logs (Opus 5.5, under the owner's waiver of 7 December 2026: "finish the G3 check yourself"; not Fable)

### 3.precedent

Done on Opus 5.5 under the owner's waiver of 7 December 2026 ("finish the G3 check yourself"), not on Fable; whether a Fable recheck follows is the owner's to say.

#### Progress log: Opus check of G3, lens = section 2 (precedent) and claims resting on it (started 2026-12-07)

Continues the stopped Fable check, whose log is G3_precedent_and_sufficiency.verify.progress.md (steps 1 to 6 done,
step 7 had listed PMIDs to read). Nothing measured on any graph or model.

- step 0: read the stopped check's log (steps 1-6 done; step 7 listed McCutcheon 37061079, 39709070; Papakostas
  18605812, 17631898, 17519646; CATIE 19594194, 22316567, 17286523, 26581028; Wu 2020 32042166; Cipriani 2018
  29477251) and the G3 report in full (456 lines). Lens claims: s1 point 2 ("Every one that tested subtypes against
  treatment response in patients used participant-level data", "mostly null", "best-known biology-based one did not
  replicate"), s1 point 7 (Huhn 2019), s2.4 points 1-5, s4 last row, s5 options D, E. Next: read G1 verify for 3.3,
  then fetch the step-7 abstracts.
- step 1: read G1 verify (G1_posted_item_results.verify.md): 20 whole-scale trials; 6 new compound rows of which 3
  from trials that separated (brexanolone, zuranolone, lithium add-on); only lithium in the compound list
  (already_admitted False); bupropion, edivoxetine, eszopiclone usable only as nulls. Next: PubMed step-7 PMIDs.
- step 2: PubMed get_article_metadata 37061079, 39709070, 18605812, 17631898, 17519646, 19594194, 22316567; key
  sentences saved verbatim in opus_G3/pubmed/batch_a_quotes.md. Showed: (a) McCutcheon 2023 is a receptor-affinity
  (mechanism) grouping of 27 antipsychotics validated against clinical effects "quantified according to an umbrella
  review of clinical trial and treatment guideline data" -- aggregate data and guideline data, the same kind of known
  answer as tests 2 and 3, and G3 said none was met; it groups compounds, not patients. (b) Papakostas 2008 (18605812):
  pooled 10 sponsor RCTs (participant-level, 17631898 says "individual patient data"), modest SSRI > bupropion in
  anxious depression, p=.03, 6% -- a positive symptom-subtype moderator not in G3; its sister analyses (17631898,
  17519646) find no anxiolytic difference -> fragile. (c) Naber 2009 review, no moderator test. (d) Levine 2012 CATIE
  trajectory classes (outcome-defined) differ by compound -- not baseline subtypes. Next: 17286523, 26581028,
  32042166, 29477251.
- step 3: PubMed get_article_metadata 17286523, 26581028, 32042166, 29477251, 31303314; verbatim in
  opus_G3/pubmed/batch_b_quotes.md. Showed: Weiden 2007 methodological only; Jakubovski 2015 CATIE moderators are
  prognostic (only treatment effect = olanzapine main effect), so it supports G3's "prognostic not differential"
  pattern; Wu 2020 (EMBARC, n=309) sertraline-vs-placebo EEG signature generalized across sites and to two samples --
  a biology-based finding that DID travel, which G3 neither read nor weighed against its Drysdale/Dinga point; Cipriani
  2018 group-level NMA, response/acceptability only, no domain outcomes; Huhn 2019 abstract: per-domain participant
  counts smaller than overall (19 683 depressive vs 40 815 overall), so not every compound has every domain -- full
  text needed. Next: Huhn full text via connector (PMC6891890).
- step 4: Huhn 2019 full text through connector (PMC6891890; body only, no figures/appendix). Saved quotes in
  opus_G3/pubmed/huhn2019_fulltext_quotes.md. Showed: NOT 32 compounds per domain: positive 21, negative 21,
  depressive 28 antipsychotics; per-domain numbers are in figure 2B-D and appendix pp 200-21, not served; the authors
  say positive/negative "were similar to data for overall change in symptoms", negative effects may be secondary,
  depressive effects may reflect reduced distress; SMDs pooled across scales (one method across compounds, good for
  the uniform-method rule). So G3 point 7 / option D "for each of 32 antipsychotics on positive, negative and
  depressive symptoms" is wrong in count (21/21/28). Usable as test 3 rows? Not as test 3 is registered (items within
  one compound's analysis): three domain values per compound -> Spearman over n=3 cannot reach 0.05 (min p = 1/6).
  Usable only as G3 says, a within-domain across-compound ranking (n=21 or 28). Next: check copyright status for
  licence; then searches for missed precedent.
- step 5: copyright status (connector) for 31303314: statement reads both "Open Access article under the CC BY 4.0
  license" and "All rights reserved", licence field "All rights reserved" -> contradictory, one source, licence of
  Huhn 2019 UNVERIFIED here (G3 also left it open). 37061079: "All rights reserved".
  McCutcheon 2023 full text (PMC10914668) read; quotes in opus_G3/pubmed/mccutcheon2023_fulltext_quotes.md. Showed:
  mechanism-derived (receptor-affinity) grouping of 27 compounds, validated against AGGREGATE clinical effects (13
  adverse effects + positive/negative/total efficacy from an umbrella review of NMAs and guidelines; ref 6 is "a recent
  meta-analysis"), leave-one-compound-out prediction, permutation null of 500 shuffles, p = .008; authors' caution on
  small n. This is the closest published analogue of tests 2/3 (mechanism grouping vs published/guideline clinical
  effects, permutation over compounds). G3 said "none was met"; G3 missed it. Note 13 of 16 targets are side effects.
  Next: searches for symptom-subtype differential response with aggregate data (atypical depression MAOI vs TCA,
  melancholia TCA vs SSRI), then by dataset.
- step 6: PubMed searches on atypical depression MAOI vs TCA (3 queries, listed in opus_G3/pubmed/batch_c_atypical_quotes.md)
  and metadata for 6375621, 3278631, 2222132, 8417553, 8120152, 7612154, 16321446. Showed: the Columbia
  phenelzine>imipramine finding in atypical depression is positive, was replicated in an independent sample of 90
  (2222132, "A replication."), and was pooled from published trials in two meta-analyses (Thase 1995 aggregate;
  Henkel 2006: MAOI vs TCA ES 0.27, 0.16-0.42; MAOI vs SSRI 0.02). Thase 1995 also contrasts inpatients (TCA better)
  with atypical outpatients (MAOI better) from aggregate trial data -- a two-subgroup differential reading from
  published data. G3 omitted the best-known positive, replicated clinical-subtype finding; "mostly null" and
  "positive ones are one or two trials" need qualifying. Next: melancholia TCA vs SSRI.
- step 7: metadata 10446735, 11719915, 8471919, 10760555, 18700212 (appended to batch_c file). Showed: Anderson 2000
  aggregate meta-analysis of 102 RCTs: TCA > SSRI in inpatients (ES -0.23) but not overall; an aggregate-data
  subgroup-by-treatment finding, flagged by its author as possibly chance; Anderson 2001 grades it "lower level of
  confidence". Next: dataset searches (CO-MED, EMBARC, PReDICT, STAR*D, GENDEP) and Consensus.
- step 8: dataset searches CO-MED (3), EMBARC (31, 15 listed), PReDICT (9); metadata 29998114, 21920711, 28698115,
  22776534, 28335624, 29306690, 36651624 -> opus_G3/pubmed/batch_d_datasets_quotes.md. Showed: CO-MED severity null
  (Friedman 2012); CO-MED IL-17 x bupropion-SSRI positive in n=166 (Jha 2017, a second CO-MED marker beside G3's Jha
  CRP); PReDICT replication of GENDEP symptom factors: factor structure replicated, but no between-compound difference
  (escitalopram vs duloxetine) -> supports G3's "mostly null" for within-depression symptom subtypes; PReDICT protocol
  itself says putative predictors "very few have been replicated". All participant-level. Next: EMBARC abstracts, GENDEP
  dimension paper (Uher 2009), STAR*D symptom-level, Consensus.
- step 9: EMBARC abstracts 32658822, 33213541, 31193824, 29962359, 36179972 appended to batch_d. Showed: EMBARC has
  many positive compound-vs-placebo moderator reports (perfusion, PAI, brain age, EEG, cognition), each exploratory,
  single-sample; none compound-vs-compound except the bupropion crossover (exploratory). So "mostly null" is wrong for
  biology-based moderators against placebo (mostly positive, mostly unreplicated); right for clinical subtypes between
  SSRI/SNRI compounds. Next: GENDEP dimensions (Uher 2009), STAR*D, Consensus searches for aggregate-data validation.
- step 10: PubMed: "Uher differential efficacy escitalopram nortriptyline dimensional" -> 19252156 (Uher 2009 BJP,
  GENDEP n=811: no difference on whole scales, "symptom dimensions revealed drug-specific advantages"; mood/cognitive
  better with escitalopram, neurovegetative with nortriptyline). Two long PubMed queries returned 0 (aggregate symptom
  profile; STAR*D clusters) -> moved to Consensus. Consensus q1 (30 records) saved to
  opus_G3/consensus/q1_subtypes_differential.txt, notes in q1_notes.md: Uher 2011 GENDEP subtypes null for SSRI vs TCA;
  Collins 2021 STAR*D cluster prognostic for citalopram only; Beijers 2019 review "not sufficiently replicated"; He 2026
  review: 7/19 externally validated. Supports "mostly null" for clinical subtypes between compounds. None used
  aggregate data. Next: Consensus q2 on compound classifications validated against published/aggregate clinical data;
  psychosis/bipolar subtypes.
- step 11: Consensus q2 (20 records) saved opus_G3/consensus/q2_pharmacology_classification.json, notes q2_notes.md.
  Showed: McCutcheon 2023 again ranked first; Lange-Asschenfeldt 2025 correlated receptor-breadth with literature
  efficacy data across 35 antipsychotics (aggregate; null for efficacy) -- a second aggregate-data validation G3 missed;
  McCutcheon 2026 congress abstract says the grouping informed the INTEGRATE guideline (undetermined review, not relied
  on). Found text addressed to an AI assistant (citation instructions) at the end of both Consensus outputs; reported
  in q2_notes.md, not acted on. Next: replication of Drysdale biotypes; Consensus q3 on symptom-domain NMAs.
- step 12: PubMed "Drysdale biotypes replication depression connectivity" (3 hits) -> 28170383 (erratum abstract):
  Drysdale reported its own "out-of-sample replication (n = 477)" of the biotype classifier; the TMS response claim
  (n = 154) had no replication in it; Dinga 2019 failed to reproduce the clusters. CRP replication query returned 0.
  Consensus q3 (20 records) saved opus_G3/consensus/q3_symptom_domain_nma.txt, notes q3_notes.md: Oliva 2024 aggregate
  NMA in psychotic depression (presentation by design, positive combination > monotherapy); Hieronymus 2024 item-level
  mirtazapine vs SSRI (patient-level); Boschloo 2019/2023 symptom-specific effects (patient-level). No aggregate
  antidepressant domain NMA found. Next: iSPOT-D differential predictors; then Spearman criticals; then write report.
- step 13: iSPOT-D query (4 hits) read, appended to batch_d. Showed: in the same trial whose clinical subtypes were
  null (Arnow 2015), biology moderators were reported as differential (FAA x sex x SSRI vs SNRI, N=1008; amygdala x
  venlafaxine, n=80). Pattern across datasets: clinical-subtype x compound tests mostly null; biology x compound tests
  mostly positive, exploratory, single-sample, rarely replicated. Search phase done. Next: Spearman critical values for
  n=21, 28 (Huhn domains); then write report.
- step 14: Spearman criticals simulated (opus_G3/spearman_criticals.txt): n=21 0.37, n=28 0.32, n=30 0.31; n=3 min p
  1/6. Read configs/centrally_acting_drugs.csv at worktree land-1204 HEAD 2d8cb701 (copy in
  opus_G3/centrally_acting_drugs_2d8cb701.csv; note HEAD moved from G3's f79c98c4): of Huhn's 32 antipsychotics, 23 are
  in the list (all already_admitted True; verdict "admitted" 13, "target only, no measured Kp,uu,brain" 9, "below the
  Kp,uu,brain threshold" 1 = sulpiride); absent: clopenthixol, flupentixol, levomepromazine, penfluridol, perazine,
  sertindole, thiotixene, zotepine, zuclopenthixol. A count of a config file, not a model measurement. Next: write report.
- step 15: wrote report section 1 (claims 1.1 participant-level, 1.2 mostly null, 1.3 replication). Next: section 2
  (rest of 2.4, s4 last row, option E), section 3 (Huhn/option D), section 4 (G1 and 3.3).
- step 16: wrote report section 2 (2.4 points 1-3, 5; section 4 last row; option E). Next: section 3 (Huhn/option D).
- step 17: wrote report section 3 (Huhn: 21/21/28 not 32; not test 3 rows; criticals 0.37/0.32; licence unverified;
  23/32 in compound list; McCutcheon link). Next: section 4 (G1 and G3 3.3), then verdict/corrections/missed/answer.
- step 18: wrote report sections 4 (G1 and 3.3), 5 (verdict), 6 (corrections 1-11). Next: sections 7 (missed),
  8 (answer to the owner), 9 (limits), then StructuredOutput.
- step 19: wrote report sections 7 (missed), 8 (answer change), 9 (limits), Files. Report complete. Next: wording check
  and StructuredOutput.
- step 20: wording check done (avoided word only in quotations and file names); fixed one limits line. Returning structured result.

### 3.counts

Done on Opus 5.5 under the owner's waiver of 7 December 2026 ("finish the G3 check yourself"), not on Fable; whether a Fable recheck follows is the owner's to say.

#### Progress log: check of G3 on its counts (section 3, section 1 points 3 to 5), 7 December 2026

Continues G3_precedent_and_sufficiency.verify.progress.md (Fable check stopped at step 7). Lens: counts. Scripts and output in work_G3_check/.

- step 0: read the stopped check's log (steps 1 to 7) and G3 report in full. Next: read G1 report and its verify, the verify_G3 scripts, rerun run_harness.py and list_contrasts.py.
- step 1: read G1 report and G1 verify. Reran verify_G3/run_harness.py and verify_G3/list_contrasts.py on verify_G3/guideline.csv (byte-identical to work_G3/guideline_rows.csv) with the harness extracted at 8834e2c1; outputs work_G3_check/run_harness.out, list_contrasts.out. Every count of the stopped check's steps 2 and 4(c)(d) reproduces: 73 kept, 17/20/35, 18 construct sets; 2/102/95/101/41/176; for_against/missing 0; conflicting 4 under ordinal/below_every_listed; silent-cell split {0:2, 1:30, 2:56, 3:14}; 4 of 102 share a compound. Read harness code: guideline_contrasts `conflicting` counts keys (p1,p2,ta,tb) drawn in both directions by different guidelines; every_choice runs default plus one-at-a-time alternatives (12 scorings), not 1,152. Test 3 harness (trial_item_effects.py): units are distinct arm compounds, null permutes compounds, exact when k! <= 50,000 (k <= 8), per_compound aggregate, min_items 3. Next: compound list names, item record rows.
- step 2: configs/centrally_acting_drugs.csv read at land-1204 HEAD 2d8cb701 (worktree moved from f79c98c4 since G3; the file's rows for these names were read now). Output work_G3_check/compound_list_names.out. Absent by name: escitalopram, brexanolone, zuranolone, edivoxetine, eszopiclone (zopiclone present). Lithium present, already_admitted False. SSRIs, duloxetine, venlafaxine: verdict "no brain-expressed target". Next: item record section 7, 8, appendix.
- step 3: item record (verify_G3/item_record.md, the 5 Dec record at f79c98c4) sections 1 to 8 and appendix read. HDRS mapping: items 1,3,4,5,6,7,8,9,10,11,13,14 mapped = 12 items on 9 construct values (confirms stopped check's step 3; G3's "13" is wrong). The 7 tabulated rows: SSRIs pooled (HDRS, Hieronymus 2016; MADRS letter 7 items), duloxetine (HDRS, Lisinski 2020), lamotrigine (HDRS+MADRS, Peters 2021, pooled 5 GSK trials, bipolar depression), adjunctive lumateperone (MADRS, Thase 2026), asenapine and olanzapine (YMRS, Cazorla 2013, same two trials), risperidone+paliperidone pooled (PANSS, Hieronymus 2021). Record does not state for lamotrigine, lumateperone, asenapine/olanzapine whether the total separated. Next: PubMed abstracts for those three sources and the lithium add-on trial, only to fill the "separated" column.
- step 4: PubMed connector, abstracts of PMIDs 34124858 (lamotrigine: "inconsistent evidence", totals of the original trials did not consistently separate), 42344568 (lumateperone adjunct: 9 of 10 MADRS items separate), 23569381 (asenapine and olanzapine: all 11 YMRS items separate; "no subset of symptoms predominating"), 25505693 (lithium add-on to quetiapine XR, NCT00931723: total -2.69, p < 0.001, so lithium row DID separate; G1 verify had left it open). Saved work_G3_check/pubmed_separation.md. Next: compute HAM-D item profiles from ctgov/item_values.csv for the registry rows and their Spearman correlations with the SSRI and duloxetine profiles; then test 2 effective-k script; then the permutation power script.
- step 5: work_G3_check/hamd_profiles.py on ctgov/item_values.csv (output hamd_profiles.out). HAM-D-17 SMD profiles for 8 registry analyses (brexanolone x3 at hour 60, zuranolone x3 at day 15, bupropion week 8, duloxetine NCT00406848 week 13) beside the record's SSRI and duloxetine rows. SSRI~duloxetine reproduces: 0.91 (17 items), 0.94 (12 mapped), 0.88 (9 constructs). New: same-compound replicate profiles barely agree: brexanolone trials -0.37, 0.62, -0.20; zuranolone 0.66, 0.42, 0.08; duloxetine registry vs Lisinski 0.50; mean same-compound rho 0.24 (7 pairs) vs different-compound 0.05 (38 pairs), over 12 mapped items. Reliability arithmetic: item SMD SE sqrt(1/n1+1/n2) = 0.11 to 0.22 against a between-item SD of the pooled profiles of 0.12 to 0.14 -> profile reliability 0.26 to 0.58 per trial. So single-trial item profiles are mostly noise; G3 did not consider this. Caveat: SD from SE*sqrt(n) approximate; one-decimal rounding gives many zero differences (zuranolone NCT03672175, bupropion). Next: test 2 effective-k script.
- step 6: work_G3_check/test2_effective_k.py (harness functions at 8834e2c1; output test2_effective_k.out). Flags: T (same construct set) 1, C (drawn in opposite directions by two guidelines; 4 keys, 9 contrasts, all bipolar depression vs mania, all with lithium) 9, A (ng97 class-vs-member artefact) 2. Under `missing` (the proposed default): 2 contrasts, 1 informative (NICE CG185, olanzapine vs olanzapine+fluoxetine, bipolar depression vs mania) -> effective k = 1. Under `below_every_listed`: 102 -> 90 informative, 7 presentation pairs, graph rank 6, 7 guidelines; effective n of the harness's per_guideline mean 4.0 / 6.7 / 9.1 at rho 1 / 0.5 / 0.3 (per_contrast 2.3 / 4.5 / 7.3). G3's 9 / 17 / 25 used the equal-cluster formula on 9 unequal clusters (sizes 66,9,9,7,6,2,1,1,1; Kish mean size 45.2) including the tie and the artefact: overstated. Middle reading (at most one silence-filled cell): 27 informative, 26 of them bipolar depression vs mania; effective 1.6 to 4.0. PTSD's 6 contrasts all rest on two silence-filled cells. CSV construct sets confirm stopped check's step 4(a): bipolar_depression = anhedonia; depressed_mood; elevated_mood_or_mania. Next: test 3 permutation arithmetic and simulation.
- step 7: work_G3_check/test3_power.py (output test3_power.out). Fixed-point formula and G3's table reproduced exactly (k=7: 92/5040 = 0.0183; P(>=3) = 407/5040 = 0.081; limit 0.019); simulation of 200,000 permutations agrees (0.0181 at k=7, 0.0189 at k=13). G3's table omits k = 6 (needs 4, p 0.022) and 8, 9. Power column: G3's q^k at k=4,5 is right as a clean-sweep reading; the Bernoulli-hit model is an approximation that treats "own compound fits best" as independent across analyses. Simulation of the harness's actual statistic (mean Spearman, permutation over compounds, 9 constructs): power is governed by s (between-compound true-profile similarity) and trial reliability, far more than by k: s 0.2, r 0.9, f 1 -> 0.99 at k=4; s 0.2, r 0.35, f 0.5 -> 0.34 / 0.62 / 0.73 / 0.89 at k = 4 / 6 / 8 / 11; s 0.9, r 0.35, f 0.5 -> 0.04 to 0.16 at any k up to 20.
- step 8: work_G3_check/test3_power_candidates.py (output test3_power_candidates.out): candidate sets shaped like the rows after G1 (reliabilities from arm sizes; asenapine-olanzapine similarity 0.9 with shared-placebo noise 0.5; nulls r = 0). At s 0.2 / 0.5 / 0.8 and f 0.5: set B (5: duloxetine, lumateperone, asenapine, olanzapine, lithium) 0.78 / 0.54 / 0.25; B+ with lamotrigine (6) 0.90 / 0.70 / 0.32; adding bupropion (null) lowers it (A, 7: 0.85 / 0.60 / 0.25); all 11 single rows (3 nulls) 0.90 / 0.65 / 0.22 vs 8 without nulls 0.96 / 0.79 / 0.32. Also checked configs/curated_drug_targets.csv (named by the harness's compound_id column): 95 rows, 11 perturbation ids (amobarbital, budipine, lormetazepam, ...), none of the test 3 compounds; brexanolone/zuranolone appear only inside notes; output curated_targets_names.out. Next: write the report.
- step 9: report section 1 written (steps 2 to 4 confirmed/corrected). Also every_choice counted (work_G3_check/every_choice.out: 13 test 2 scorings, 10 test 3). Next: report section 2 (test 2).
- step 10: report section 2 (test 2) written from test2_effective_k.out and arith_rerun.out. Next: report section 3 (test 3 after G1).
- step 11: report sections 3.1 (candidate rows table, counts 13 / 11 single / 7 in list / 5 or 6 separated and in list) and 3.2 (distinguishable profiles, replicability) written. Next: section 3.3 power and independence caveats.
- step 12: report section 3.3 written (formula and table confirmed; proxy vs harness statistic; power table from test3_power_candidates.out; independence caveats). Next: section 4 (G3 section 1 points 3 to 5), verdict, corrections, missed, answer.
- step 13: report sections 4 to 8 and Files written. Report complete. Not done (outside this lens): stopped check's step 7 literature (McCutcheon, Papakostas, CATIE moderators, Wu 2020, Cipriani 2018).

### 3.conclusions

Done on Opus 5.5 under the owner's waiver of 7 December 2026 ("finish the G3 check yourself"), not on Fable; whether a Fable recheck follows is the owner's to say.

#### Progress log: check of G3, conclusions lens (sections 1, 4, 5, 6), started 2026-12-07

- step 0: read the stopped Fable check's log G3_precedent_and_sufficiency.verify.progress.md (steps 1-6 done; step 7 had found PMIDs but not read them). Noted parallel Opus checks already in the folder: G3_check_opus_counts.progress.md, G3_check_opus_precedent.md (other lenses). Next: read G3 report in full.
- step 1: read G3 report in full (sections 1-6). Next: read decision rows 9.131, 9.162, 9.165 from the repository HEAD and compare with verify_G3 copies.
- step 2: repository HEAD is now 2d8cb701 (not f79c98c4, which G3 and the stopped check read). Saved HEAD's decision log as opus_conclusions_open_decisions_HEAD.md. Rows 9.131 and 9.165 read in full at HEAD. Row 9.162 CHANGED after G3 was written: commit 65da9464 (2026-12-07 16:07 UTC, G3 finished 15:54) records the owner's 7 Dec rulings on test 1: "5.6 correct" -> test 1 shows only that "if relief works by opposing what induces, a model fitted to `induces` alone carries what is needed to tell which class a compound is for, in synthetic worlds built on that premise, with given classes; not that relief works that way, that the method finds the classes or that the modules are what makes it work"; "the built test hands the classes in"; a module-free reading gave mean own rank 1.56 and 1.55 against the grown arm's 1.93 and 1.84 (seeds 0-9); dose calibration fault stopped the run at seeds 5 and 8; negative control's description wrong; status "ruled 7 December 2026, not built". This contradicts G3 section 4 row 1 ("The method recovers classes that differentiate treatment when such classes exist ... Confirmatory for the method") and option A's "confirmatory weight then rests on test 1 for the method". 9.131: 23 Nov "Not claimed for now ... requires a much higher burden of proof than current data can show ... Will need separate experiment with different lockbox draw, etc and will only validate the method not the model"; the 23 Nov quote G3 uses for test 1 was said of that separate experiment. 9.131 status: access terms for STAR*D/CATIE through faculty lead recipient open; banner "under review for potential modification". 9.165: single draw removed; (5) whether CV reading is confirmatory or supporting beside the three tests is open. Next: G1 and G1 verify; G2 verify.
- step 3: read G1_posted_item_results.verify.md in full and G1 section 7-8. Findings for my lens: (i) of G1's six new rows only brexanolone and zuranolone have posted separation; the verify's own table gives lithium add-on (NCT00931723) as "YMRS total LS mean change -22.8 against -20.1; no analysis posted for it; the publication was not read", so lithium's separation is NOT established by the verify, although its summary line lists lithium among rows that separated (the computed brief repeats that). (ii) brexanolone and zuranolone are outside configs/centrally_acting_drugs.csv by name; lithium is in it with already_admitted False; so rows usable by the model with a demonstrated effect added by G1: zero established, one possible (lithium). (iii) G1 section 8 point 4: whether registry results tables fall under the no-peer-review rule is the owner's question - G3 option C names registry results as a route without flagging it. (iv) endpoints range 60 hours to 25 weeks (time axis for uniform-method rule). Next: check lithium add-on trial publication via PubMed; then G2 verify.
- step 4: read G2_participant_level_access.verify.md in full and grepped G2 for lead times. For my lens: faculty lead recipient required (graduate student may be Other Recipient only); signing official; EMBARC in a separate permission group ("NIMH Data Archive") from STAR*D/CATIE/CO-MED/STEP-BD ("NDA-GRU"), so two requests; banner "This repository is under review for potential modification in compliance with Administration directives." present 7 Dec 15:53 UTC; archive review "up to 10 business days" (2021-2024 tutorials), G2's own estimate "about three to eight weeks"; Vivli "On average it takes a few months" and needs a qualified statistician; YODA median 80 days (n=531); CSDR 139 days (2019); NIH NOT-OD-25-081 on generative AI tools (read only through the fetch tool's rendering): sharing controlled-access data with public generative AI tools violates non-transferability -> record-level files cannot go into an assistant session; STAR*D item scores "at each visit" unsupported; lead recipient moving institutions ends access. G3 section 4/5 E states none of these. Also saw the two parallel Opus checks' logs (precedent lens, finished; counts lens, in progress) and their saved material in opus_G3/ and work_G3_check/. Next: read their key outputs that bear on my lens and spot-check the sources they rest on.
- step 5: read the counts check's work_G3_check/pubmed_separation.md and test2_effective_k.out. Under the proposed default (ordinal/missing) 2 contrasts, 1 informative (the other a same-construct tie) -> effective k 1; under below_every_listed 102 contrasts, 90 informative after removing ties (1), conflicting (9, all bipolar depression vs mania with lithium) and class-vs-member artefacts (2); 7 informative presentation pairs, 6 independent presentation differences; only 2 contrasts have no silence-filled cell. Spot-checked through the PubMed connector PMIDs 25505693 (lithium add-on separated: -2.69, p < 0.001) and 37061079 (McCutcheon 2023, receptor-affinity grouping validated against "clinical trial and treatment guideline data"); saved check_conclusions/pubmed_spotcheck.md. Connector result carries text addressed to an AI assistant (attribution notice); reported there, not acted on. Next: hamd_profiles.out (replicate agreement), the test 1 reading record at HEAD.
- step 6: reran work_G3_check/hamd_profiles.py on ctgov/item_values.csv (output check_conclusions/hamd_profiles_rerun.out): byte-identical to the counts check's output. Showed: two published profiles of the same compound agree poorly (12 mapped HAM-D items: brexanolone -0.37, 0.62, -0.20; zuranolone 0.66, 0.42, 0.08; duloxetine record vs registry 0.50; mean same-compound 0.24 against different-compound 0.05); estimated reliability of one trial's item profile 0.26 to 0.58, so even a perfect model would correlate about 0.5 to 0.76 with one such trial's profile, at or below the 0.60 HDRS threshold G3 gives for a single analysis. G3 does not weigh the noise of the known answer itself. Next: test 1 reading record at HEAD.
- step 7: test 1 reading record (docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-05.md) read at HEAD; it was ALREADY on main at f79c98c4 (added c7324f51, 5 Dec 15:55). Its section 0 item 2 says test 1 does not show "(b) That the method recovers classes: the classes and constructs are handed in" and "(d) That the modules matter: a reading with no modules ... gives 1.56 and 1.55 where the grown arm gives 1.93 and 1.84" (chance 4.5 of 8, lower is better); the negative control "guards the statistic, not the method"; seeds 5 and 8 cannot be run. G3's own progress log lists the reading as "Next" at step 0 and never logs reading it. So G3's test-1 grade "Confirmatory for the method" contradicted a record on main when G3 was written, not only the owner's later ruling. Also: test 1's weighting and opposition unit are still open after outputs were seen, so by G3's own definition of confirmatory ("fixed before any model output is seen") test 1 cannot now be confirmatory for those choices.
  Also read configs/centrally_acting_drugs.csv at HEAD for test 3 compounds: SSRIs, duloxetine, venlafaxine verdict "no brain-expressed target" (empty brain_expressed_targets); escitalopram absent; lithium already_admitted False; docs/generated/build_exclusions.md says the build does not apply verdicts and the table is stale (9.123). Whether each test 3 compound has a field the model can derive relief from was examined by neither G1 (its section 8 point 6) nor G3. Next: check Huhn domain counts in the precedent check's saved full-text quotes; then write the report.
- step 8: read the precedent check's saved Huhn 2019 full-text quotes (opus_G3/pubmed/huhn2019_fulltext_quotes.md): usable results for positive symptoms "21 antipsychotics", negative "21 antipsychotics", depressive "28 antipsychotics" (not 32 per domain). Not re-read through the connector (the precedent check read the full text; cited as theirs). Next: write the report, section 1 (scope and what was read).
- step 9: wrote report section 1 (what was read). Next: section 2 (test 1 grade and the owner's 7 Dec rulings).
- step 10: wrote report section 2 (section 4 of G3 row by row: test 1, test 2, test 3, others). Next: section 3 (options A-F against the owner's rulings and G2's conditions).
- step 11: wrote report section 3 (options A-F against 9.131/9.162/9.165; option E conditions from G2's check). Next: section 4 (section 1 of G3 point by point), section 5 (limits), then verdict, corrections, missed, answer.
- step 12: wrote report sections 4 (G3 section 1 point by point) and 5 (G3 section 6 limits). Next: verdict, corrections, missed, answer change; then wording check and structured result.
- step 13: wrote sections 6-10 (verdict, corrections, missed, answer change, limits). Next: wording check (avoided word), then structured result.
- step 14: wording check: the avoided word appears only inside one verbatim quotation in check_conclusions/pubmed_spotcheck.md (noted there). Report complete. Returning structured result.

### 3.critic

Done on Opus 5.5 under the owner's waiver of 7 December 2026 ("finish the G3 check yourself"), not on Fable; whether a Fable recheck follows is the owner's to say.

#### Progress log: adversarial reading of the three Opus checks of G3 (precedent, counts, conclusions)

Started 7 December 2026. Report: G3_check_opus_critic.md (same folder). Saved material: critic_G3/.

##### Step 0. Setup
- Listed the folder. Three checker reports exist: G3_check_opus_precedent.md, G3_check_opus_counts.md, G3_check_opus_conclusions.md (the task text was cut off after the counts lens; the conclusions lens is read from its file).
- Next: read G3_precedent_and_sufficiency.verify.progress.md (stopped Fable check), then the three reports.

##### Step 1. Read the stopped check's log and the three Opus checks (7 Dec 2026)
- Read G3_precedent_and_sufficiency.verify.progress.md (steps 0-7), G3_check_opus_conclusions.md, G3_check_opus_counts.md, G3_check_opus_precedent.md in full, and G3_precedent_and_sufficiency.md in full.
- First attack points noted:
  (a) precedent check uses the fixed-point proxy (its section 4 table, "4 of 6, p 0.022") that the counts check says is not the harness's statistic; and it argues Huhn "cannot form test 3 rows (smallest one-sided p 1/6)", a per-row significance argument that the counts check's reading of the harness (permutation over compounds of a mean Spearman) would undercut. Needs the harness code.
  (b) precedent check: Papakostas 2008 given as N = 2122 in its section 1.2 and "1275 with anxious depression" in section 2 / correction 5; check the abstract.
  (c) precedent check counts Krause 2018 and Oliva 2024 among "aggregate meta-analyses [that] tested subtype-by-treatment differences": both compare treatments within one presentation; check whether any is an interaction.
  (d) McCutcheon 2023: "side effects carrying most of the signal" and "p = .008"; check against the full text.
  (e) conclusions check: test 1 narrowing rests on 9.162 at 2d8cb701 ("5.6 correct") and the test 1 reading's numbers 1.56/1.55 vs 1.93/1.84; re-read in the repository.
  (f) counts check: "1 known answer under the proposed default" depends on what the harness's default is at the current head; check whether the harness changed after 8834e2c1.
  (g) G3 itself already hedged several points the checkers call errors (fixed-point proxy flagged as order-of-magnitude in 3.3 and section 6; Huhn flagged "abstract only ... need a reading of the full text"; G1's 13 "which I have not verified"). Weigh each correction against what G3 already said.
- Next: read the precedent progress log for what was read in step 7 (Cipriani 2018, CATIE 19594194, 17286523).

##### Step 2. Harness code and repository state (7 Dec 2026)
- Read verify_G3/harness/.../trial_item_effects.py (TrialItemScoring, CHOICE_PROPOSALS, score_trial_item_effects) and treatment_differentiation.py assignment_null. Showed: test 3 default statistic is the per-compound mean Spearman with a null permuting arm compounds over analyses (exact when k! <= 50,000); **min_items = 3** by default. So an analysis with three items is admitted and contributes to the mean; the counts check's description is right, and the precedent check's argument that Huhn's three domain values "cannot form test 3 rows (smallest one-sided p is 1/6)" applies a per-row significance test the harness does not use. Its conclusion may still hold on the registration ground (one scale, one trial analysis), not on that arithmetic.
- guideline_distinctions.py GuidelineScoring defaults: unit interaction, coding ordinal, unlisted `missing`, aggregate per_guideline. Confirms "proposed default" = `missing`.
- Repository (worktree land-1204): HEAD 2d8cb701. Blobs of guideline_distinctions.py, trial_item_effects.py, treatment_differentiation.py at HEAD equal those at 8834e2c1 (harness landed on main as 240616c4). So the counts checks are on the current harness, not a stale one.
- Decision-log commits since f79c98c4: 6c70cdfa (15:48, 9.135), 65da9464 (16:07, 9.135 and test 1 of 9.162), 90c7d099. 65da9464 adds to 9.162: "5.6 correct" narrowing, and "A module-free reading is added as a control" (owner ruled). Conclusions check's quotes confirmed in git show HEAD:docs/open_decisions.md.
- Test 1 reading (docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-05.md, c7324f51): section 0 items 2(b), 2(d), 3 quoted correctly by the conclusions check; section (f) adds "It is one untuned form computed by this pass, not a registered baseline" and "What it shows is a limit of the test, not a defect of the method" - the conclusions check's "obstacle" wording should carry that.
- 9.131: "Not claimed for now. Will need separate experiment with different lockbox draw, etc and will only validate the method not the model." confirmed; 9.165 removes the single draw and lists 9.131's separate draw among what names it. Option F correction stands.
- Next: PubMed re-reads: Papakostas 2008 (N 2122 vs 1275), McCutcheon 2023 full text (p = .008, outcomes, ref 6), Henkel 2006, Krause/Oliva kind.

##### Step 3. PubMed re-reads and an independent test 2 recount (7 Dec 2026)
- PubMed get_article_metadata 18605812 (Papakostas 2008), 16321446 (Henkel 2006), 2222132 (Quitkin 1990), 29368205 (Krause 2018). Showed: Papakostas N = 2122 pooled, 1275 anxious (the precedent check's two figures are total and subgroup, both right); 65.4 vs 59.4, p = .03 confirmed; the abstract reports a within-subgroup difference and "no statistically significant difference ... among patients with moderate/low levels of anxiety", but no subgroup-by-treatment interaction test, and the pool is participant-level sponsor data (so it is not an aggregate precedent). Henkel: 0.27 (0.16-0.42) and 0.02 confirmed, but Henkel also says "The available data are insufficient for a direct comparison between MAOIs and selective serotonin reuptake inhibitors" - the precedent check's "no advantage over SSRIs (0.02)" overstates. Henkel and Krause compare compounds within one enrolled presentation; neither is a subtype-by-treatment test across presentations. Quitkin 1990 replication (n = 90) confirmed; its panic-attack moderator did not replicate.
- PubMed get_full_text_article PMC10914668 (McCutcheon 2023), re-read to check. Confirmed: p = .008, 500 shuffles, 27 compounds, 16 targets (13 adverse effects + positive, negative, total), leave-one-out PLS predicting the "overall clinical profile"; the typical/atypical p = .06 vs figure 5 legend inconsistency. Reference 6 not resolvable (reference list not served). The paper does not decompose the prediction by target, so "side effects carrying most of the signal" (precedent check) is not shown; what is shown is that 13 of 16 targets are side effects. The known answer is a per-compound vector of effect sizes (the shape of option D), not presentation distinctions (test 2) or within-trial item profiles (test 3).
- Wrote critic_G3/independent_test2.py (own code, harness functions at 8834e2c1 = HEAD), output critic_G3/independent_test2.out. Showed: `missing`: 2 contrasts, 1 tie, 1 informative - but the informative one is NICE CG185 **olanzapine against quetiapine** (both tier 1 in mania; quetiapine tier 1, olanzapine tier 2 in bipolar depression), not "olanzapine against olanzapine with fluoxetine" as the counts check names it (OFC is not coded in mania, so under `missing` it cannot enter). `below_every_listed`: 102 contrasts, 1 tie, 9 conflicting over 4 keys, 92 informative over 8 pairs, graph rank 7; minus the 2 ng97 artefacts, 90 over 7 pairs, rank 6 - reproduces the counts check. Only 1 informative contrast has no silence-filled cell - reproduces.
- New: the 90 informative contrasts, as vectors over the relief table R[p, t], have **linear rank 27**. So "at most 6 independent presentation differences" is a ceiling only if every contrast inside a presentation pair stands or falls with every other (rho = 1 within pair), which is the assumption, not a bound. Neither 6 nor 27 is shown to be the effective number.
- Next: check add-on encoding in trial_item_effects (comparator rule) for lithium and lumateperone rows; reliability arithmetic; compound list names.

##### Step 4. Remaining checks (7 Dec 2026)
- trial_item_effects.py docstring: "The arm is one compound of the readout; the comparator is placebo, no treatment, or another compound". An add-on contrast (lithium added to quetiapine XR; lumateperone added to an antidepressant) can enter only as arm = the added compound against a zero-drive comparator (assumes the background adds nothing to the relief difference) or against the background compound (which scores R[added] - R[background], the wrong quantity). None of the three checks says this; 2 of the counts check's 5 "scorable" separated rows are add-ons.
- Compound list at HEAD (opus_G3 copy is byte-identical to git show HEAD:configs/centrally_acting_drugs.csv): lithium already_admitted False; duloxetine and the SSRIs "no brain-expressed target"; escitalopram and eszopiclone absent (citalopram, zopiclone present, by name). Matches the checks.
- critic_G3/spearman_crit.py (200,000 permutations): one-sided 5% critical Spearman 0.366 (n 21), 0.316 (n 28), 0.306 (n 30). Precedent check's 0.37 / 0.32 stand; G3's 0.31 at "about 30" was right for 30.
- G3 progress log: names the planted-world reading as a next step at step 0 and never records reading it (conclusions check right).
- PubMed get_article_metadata 27918562 (Drysdale 2017), 32042166 (Wu 2020): Drysdale's own abstract states "out-of-sample replication (n = 477)" for the diagnostic classifier (precedent check right; its citation of the erratum record is an odd route but the original says the same). Wu 2020: the signature "generalized to two depression samples, wherein it reflected general antidepressant medication responsivity" - so in the further samples it was prognostic of antidepressant response in general, not sertraline-specific or between compounds; the precedent check's correction 6 should say so. Wu 2020 is EMBARC, which overlaps the model's data (9.131).
- Next: write the report.

##### Step 5. Report written (7 Dec 2026)
- G3_check_opus_critic.md written in full: sections 1-7 and Files. Verdicts per correction for all three checks, what all three missed (add-on encoding; Huhn under the real statistic; checker contradiction on the proxy; misnamed default contrast and linear rank 27; McCutcheon outcome circular for this project; Henkel/Papakostas qualifiers), combined verdict. Done.

## 4. This step (Fable 5.2, 8 December 2026)

The whole log of this step (steps 0 to 6, the recheck; steps 7 to 10, the filing of the three records and the bibliography drafts) is `treatment_data_g3_check_recheck_2026-12-08.progress.md`.

## Fix pass after the independent check of this record (copied from the scratch log, 8 December 2026)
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
