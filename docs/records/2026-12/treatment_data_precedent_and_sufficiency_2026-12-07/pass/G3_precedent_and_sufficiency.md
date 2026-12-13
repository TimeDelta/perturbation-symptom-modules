# Pass G3: precedent and sufficiency for the treatment-differentiation case (7 December 2026)

Scratch report, not a repository document. Research pass on Fable (`claude-fable-5-2`, no fallback). Repository read-only
at worktree `land-1204`, commit `f79c98c4`; the test 2 record and CSV at `0d9e8533`; the harness at branch
`treatment-diff-tests-2-3-2026-12-05`, head `8834e2c1`. Progress log: `G3_precedent_and_sufficiency.progress.md` beside
this file. Scripts and their output: `work_G3/` beside this file. "Compound", "medication" and "treatment" are used
throughout (CLAUDE.md, wording rule of 5 December 2026); file names are left as they are.

The owner (7 December 2026): "i'm just worried i don't have the data needed for the treatment differentiation case".

No number in this report was measured on any graph or model. The counts in section 3 are of the 5 December input
files and of binomial and permutation arithmetic; nothing here says how the model will score.

According to PubMed: every literature record below was read through the PubMed connector on 7 December 2026, as an
abstract unless a row says otherwise, and each is given with its DOI.

## 1. The answer in short

1. **The worry is half right, and the half matters.** The data in hand are enough for tests 2 and 3 to be reported
   as known-answer checks. They are not enough, at their present size and form, for either test to carry a
   confirmatory claim by itself, and no amount of guideline text or published item tables would make the claim the
   literature means by "differentiates treatment", which has always been tested on participant-level randomised data.
2. **Precedent (section 2).** Twenty-three published works were read. Every one that tested subtypes against treatment
   response in patients used participant-level data: its own trial, or trials obtained from the NIMH archive or by
   request to sponsors (one meta-analysis apart, which pooled trials that enrolled a presentation by design). The clinical-subtype tests are mostly null (iSPOT-D, N = 1,008: "depression subtype was not a
   moderator of treatment effect"; STAR\*D step 2, N = 727: clinical features "of little value in recommending 1
   medication vs another"). The positive ones are one or two trials and two or three compounds each, and the
   best-known biology-based one did not replicate. So the bar the field sets is high, and the field's own results
   under it are modest. That cuts both ways for the owner: tests 2 and 3 do not meet that bar, and a direct test on
   STAR\*D or CATIE, if access comes, should be expected to give a small or null result on precedent.
3. **A fault in the test 2 input as it stands (section 3.2).** Under the harness's proposed defaults the 73 guideline
   rows yield **2 contrasts**, not 22, and one of the two is between presentations with the same construct set. With
   the alternative reading of a guideline's silence they yield 102 contrasts, but 66 of those are one distinction
   (mania against bipolar depression) repeated across three guidelines, over 9 presentation pairs in all. The
   effective number of independent known answers in test 2 is between 4 and 9.
4. **Arithmetic (section 3.1).** A one-sided sign test against chance needs k of at least 5 to reach 0.05 at all, and
   then only with every item agreeing. At k = 7 it needs 7 of 7; at k = 10, 9 of 10; at k = 13, 10 of 13; at k = 22,
   16 of 22. For 80 per cent power when the true agreement rate is 0.8, k must be 18; at a true rate of 0.7, k must
   be 37.
5. **Test 3 (section 3.3).** Of the 7 tabulated rows, 2 are pooled classes the harness does not score as one
   compound, and the tabulated SSRI and duloxetine profiles are nearly the same profile (Spearman 0.91 over the 17
   HDRS items, computed here from the values in the 5 December record). So the 7 rows hold about 4 distinguishable
   profiles; with 4, a label-permutation test reaches 0.05 only if all 4 are matched exactly (p = 1/24). With 13 rows
   it would need at least 4 exact matches; that is attainable only if the rows are single compounds with profiles
   that differ.
6. **What the data support (section 4), as options and not a ruling:** descriptive for both tests now; supporting
   for either after specific, bounded work (section 5); confirmatory only for test 1 as method validity, and for the
   claim in patients only through participant-level data.
7. **One public source not in the 5 December record** could change test 3's size without any data request: Huhn et
   al. 2019 report an effect against placebo for each of 32 antipsychotics on positive, negative and depressive
   symptoms separately (section 5, option D). It was read here as an abstract only.

## 2. Precedent: what was used to validate subtypes against differential treatment response

How the search was done: PubMed through the connector, 7 December 2026, by known author and topic (about 25 queries;
several long queries returned nothing and were shortened). It is a targeted reading of the works a reviewer would
name, not a systematic review. All rows are abstracts; one full text was attempted and not obtained (below the table).
"Data" says whose data: *own* (the authors' trial or cohort), *NIMH* (trials held at the NIMH Data Archive),
*request* (sponsor trials obtained by application), *aggregate* (published trial-level summaries).

### 2.1 Symptom-based subtypes or clusters

| Work | Data | Trials, participants, compounds | What it claimed | What it could not claim | Review |
|---|---|---|---|---|---|
| Chekroud et al. 2017, JAMA Psychiatry, PMID 28241180, [10.1001/jamapsychiatry.2017.0025](https://doi.org/10.1001/jamapsychiatry.2017.0025) | NIMH (STAR\*D, CO-MED) and sponsor trials of duloxetine (route not read here) | "Individual patient data from 9 clinical trials of major depression in 7221 patients"; STAR\*D n = 4039 for the clusters, CO-MED n = 640 to replicate, "7 additional placebo and active-comparator phase 3 trials of duloxetine (n = 2515)"; 9 treatments | Three symptom clusters; "These clusters differ in their responsiveness to treatment both within and across different antidepressant medications"; "Antidepressants in general (8 of 9 treatments) were more effective for core emotional symptoms than for sleep or atypical symptoms" | Clusters are of symptoms, not of patients: it shows which symptoms a treatment moves, not which patients should get which treatment. No prospective assignment. Its strongest contrast (high-dose duloxetine against escitalopram on core emotional symptoms, 2.3 HAM-D points) is not what the Gothenburg re-analysis of the same sponsor's trials found item by item (Lisinski et al. 2020, in the 5 December record: no item separates duloxetine from SSRIs) | journal article, peer reviewed |
| Bondar et al. 2020, Lancet Psychiatry, PMID 32199509, [10.1016/S2215-0366(20)30060-2](https://doi.org/10.1016/S2215-0366(20)30060-2) | NIMH-funded trial (TADS), secondary analysis | 1 trial, 439 adolescents; fluoxetine, CBT, both, placebo | Two symptom clusters; cluster 1 improved more than placebo on fluoxetine (4.1 points, 95% CI 1.1 to 7.1) and on the combination (5.8, 2.8 to 8.9); for cluster 2 "no significant differences" | One trial, one compound; again symptom clusters, not patient classes | journal article, peer reviewed |
| Uher et al. 2012, Psychol Med, PMID 21929846, [10.1017/S0033291711001905](https://doi.org/10.1017/S0033291711001905) | own (GENDEP) and NIMH (STAR\*D) | GENDEP n = 811 (escitalopram, nortriptyline); replication in STAR\*D level 1, n = 3637 (citalopram) | The interest-activity dimension "strongly predicted poor treatment outcome in GENDEP, irrespective of overall depression severity, antidepressant type and outcome measure used", replicated in STAR\*D | **Prognostic, not differential**: the dimension predicted poor outcome whatever the compound, so it does not differentiate treatment | journal article, peer reviewed |
| Arnow et al. 2015, Am J Psychiatry, PMID 25815419, [10.1176/appi.ajp.2015.14020181](https://doi.org/10.1176/appi.ajp.2015.14020181) | own (iSPOT-D) | 1 trial, N = 1,008 randomised to escitalopram, sertraline or venlafaxine XR | **Null**: "depression subtype was not a moderator of treatment effect"; "subtypes may be of minimal value in antidepressant selection" (melancholic, atypical, anxious) | - | journal article, peer reviewed |
| Rush et al. 2008, Arch Gen Psychiatry, PMID 18678792, [10.1001/archpsyc.65.8.870](https://doi.org/10.1001/archpsyc.65.8.870) | own (STAR\*D step 2) | N = 727 randomised to bupropion SR, sertraline or venlafaxine XR after citalopram | **Null for differentiation**: "Clinical, demographic, and treatment history were of little value in recommending 1 medication vs another as a second-step treatment" | Anxious and melancholic features predicted lower remission overall, not a difference between compounds | journal article, peer reviewed |
| Swann et al. 1997, Arch Gen Psychiatry, PMID 9006398, [10.1001/archpsyc.1997.01830130041008](https://doi.org/10.1001/archpsyc.1997.01830130041008) | own | 1 trial, 179 inpatients with mania; divalproex, lithium, placebo (2:1:2) | "Depressive symptoms were associated with poor antimanic response to lithium and with better response to divalproex"; the two "may be most effective in clinically and biologically distinct groups of patients" | One trial, a secondary analysis, lithium arm about 36 patients by the ratio | journal article, peer reviewed |
| Greil and Kleindienst 1999, Int Clin Psychopharmacol, PMID 10529070 and PMID 10529071 (no DOI in the PubMed records) | own (MAP study) | 1 trial; bipolar I n = 114, bipolar II or not otherwise specified n = 57; lithium, carbamazepine | "Lithium was superior to carbamazepine in bipolar I patients"; in bipolar II and NOS "no significant differences" | Subgroup analyses of one trial; the subgroups are diagnostic subtypes | journal articles, peer reviewed |
| Krause et al. 2018, Eur Arch Psychiatry Clin Neurosci, PMID 29368205, [10.1007/s00406-018-0869-3](https://doi.org/10.1007/s00406-018-0869-3) | aggregate | 21 trials, 3451 participants with predominant or prominent negative symptoms | In predominant negative symptoms "amisulpride was superior to placebo (N = 4; n = 590, SMD 0.47)" and "cariprazine outperformed risperidone (N = 1, n = 456, SMD - 0.29)" | Trials that enrolled a presentation, so the presentation is fixed by design; one trial carries the head-to-head result | journal article (meta-analysis), peer reviewed |

### 2.2 Biology-based subtypes

| Work | Data | Trials, participants, compounds | What it claimed | What it could not claim | Review |
|---|---|---|---|---|---|
| Drysdale et al. 2017, Nat Med, PMID 27918562, [10.1038/nm.4246](https://doi.org/10.1038/nm.4246) | own, multisite | fMRI n = 1,188; treatment sub-sample n = 154 (transcranial magnetic stimulation, not a medication) | Four connectivity "biotypes" that "predict responsiveness to transcranial magnetic stimulation therapy (n = 154)" | Not randomised by biotype; one treatment | journal article, peer reviewed |
| Dinga et al. 2019, Neuroimage Clin, PMID 30935858, [10.1016/j.nicl.2019.101796](https://doi.org/10.1016/j.nicl.2019.101796) | own (independent sample) | n = 187 | Replication attempt of Drysdale: "neither canonical correlations nor clusters were statistically significant"; the evidence "should be interpreted with caution" | Different population and sample size, as its own abstract says | journal article, peer reviewed |
| Tozzi et al. 2024, Nat Med, PMID 38886626, [10.1038/s41591-024-03057-9](https://doi.org/10.1038/s41591-024-03057-9) | own, several studies | n = 801 scanned untreated; n = 250 "after randomization to pharmacotherapy or behavioral therapy" | Six biotypes "distinguished by symptoms, behavioral performance [...] and response to pharmacotherapy as well as behavioral therapy" | 250 participants over six biotypes and several treatment arms; no independent replication read | journal article, peer reviewed |
| Uher et al. 2014, Am J Psychiatry, PMID 25017001, [10.1176/appi.ajp.2014.14010094](https://doi.org/10.1176/appi.ajp.2014.14010094) | own (GENDEP) | 1 trial, n = 241 (escitalopram 115, nortriptyline 126) | "CRP level at baseline differentially predicted treatment outcome with the two antidepressants (CRP-drug interaction: β=3.27, 95% CI=1.65, 4.89)"; 3 MADRS points either way | One trial, two compounds, one marker | journal article, peer reviewed |
| Jha et al. 2017, Psychoneuroendocrinology, PMID 28187400, [10.1016/j.psyneuen.2017.01.023](https://doi.org/10.1016/j.psyneuen.2017.01.023) | NIMH trial (CO-MED), authors' own samples | n = 106 (escitalopram with placebo 51, bupropion with escitalopram 55) | "Baseline CRP levels relate differentially to antidepressant treatment outcomes"; an estimated remission of 53.1% under marker-based assignment against 41.5% overall | A second, small sample pointing the same way as Uher 2014, with a different contrast; the gain is estimated, not tested prospectively | journal article, peer reviewed |
| Rolle et al. 2020, JAMA Psychiatry, PMID 31895437, [10.1001/jamapsychiatry.2019.3867](https://doi.org/10.1001/jamapsychiatry.2019.3867) | NIMH trial (EMBARC) | 1 trial, n = 221; sertraline, placebo | EEG connectivity moderates sertraline against placebo | "nonprespecified secondary analysis" (its own words); a compound against placebo, not against another compound. EMBARC overlaps the model's data (decision 9.131) | journal article, peer reviewed |
| Demjaha et al. 2012, Am J Psychiatry, PMID 23034655, [10.1176/appi.ajp.2012.12010144](https://doi.org/10.1176/appi.ajp.2012.12010144) | own | 12 treatment-resistant patients, 12 responders, 12 controls | Responders had higher striatal dopamine synthesis capacity than resistant patients (effect size 1.11): "antipsychotic treatment may be ineffective because they do not exhibit the elevation in dopamine synthesis capacity" | Cross-sectional, 36 people, response defined by history | journal article, peer reviewed |
| Clementz et al. 2025, Biomark Neuropsychiatry, PMID 40353045, [10.1016/j.bionps.2024.100117](https://doi.org/10.1016/j.bionps.2024.100117) | own (B-SNIP) | n = 1907 | A classifier for three psychosis biotypes that "can support Biotype-specific etiological and treatment investigations" | Treatment response is still to be tested: the companion review (Clementz et al. 2024, Adv Neurobiol, PMID 39562461, [10.1007/978-3-031-69491-2_23](https://doi.org/10.1007/978-3-031-69491-2_23)) says only that "preliminary cross-sectional B-SNIP data suggest that Biotype-1 cases may have physiological features that predict a more favorable response to clozapine" | 2025: journal article. 2024: a review in a book series, **peer review undetermined**, cited here only beside the 2025 article |
| Hou et al. 2016, Lancet, PMID 26806518, [10.1016/S0140-6736(16)00143-4](https://doi.org/10.1016/S0140-6736(16)00143-4) | own consortium (ConLiGen) | 2563 patients, 22 sites; prospective check in 73 | One locus associated with lithium response; relapse hazard ratio 3.8 (95% CI 1.1 to 13.0) in the 73 | One compound, so response and not differentiation; "Further studies are needed" | journal article, peer reviewed |

### 2.3 How much differential response there is to find, and whether such findings travel

| Work | Data | Size | Finding | Review |
|---|---|---|---|---|
| Maslej et al. 2021, JAMA Psychiatry, PMID 33595620, [10.1001/jamapsychiatry.2020.4564](https://doi.org/10.1001/jamapsychiatry.2020.4564) | aggregate | 91 placebo-controlled trials, 18 965 participants | Outcome variability did not differ between antidepressant and placebo (1.02; 95% CI 0.99 to 1.05): "it does not provide empirical support for personalizing antidepressant treatment based solely on total depression scores. Future studies should explore whether individual symptom scores or biomarkers are associated with variability in response" | journal article, peer reviewed |
| Winkelbeiner et al. 2019, JAMA Psychiatry, PMID 31158853, [10.1001/jamapsychiatry.2019.1530](https://doi.org/10.1001/jamapsychiatry.2019.1530) | aggregate | 52 trials, 15 360 patients | Variability ratio 0.97 (0.95 to 0.99): "although the study cannot rule out that subsets of patients respond differently to treatment, it suggests that the average treatment effect is a reasonable assumption for the individual patient" | journal article, peer reviewed |
| Chekroud et al. 2024, Science, PMID 38207039, [10.1126/science.adg8538](https://doi.org/10.1126/science.adg8538) | participant-level antipsychotic trials (number and route not in the abstract) | "several independent clinical trials" | "Models predicted patient outcomes with high accuracy within the trial in which the model was developed but performed no better than chance when applied out-of-sample. Pooling data across trials to predict outcomes in the trial left out did not improve predictions." | journal article, peer reviewed |
| Huhn et al. 2019, Lancet, PMID 31303314, [10.1016/S0140-6736(19)31135-3](https://doi.org/10.1016/S0140-6736(19)31135-3) | aggregate | 402 trials, 53 463 participants, 32 antipsychotics | Per-compound effects against placebo by symptom domain: positive symptoms "from -0·69 [...] for amisulpride to -0·17 [...] for brexpiprazole", negative "from -0·62 [...] clozapine to -0·10 [...] flupentixol", depressive "from -0·90 [...] sulpiride to 0·04 [...] flupentixol". "There are some efficacy differences between antipsychotics, but most of them are gradual rather than discrete. Differences in side-effects are more marked." | journal article, peer reviewed |

Not obtained: the full text of Chekroud et al. 2017. The connector answered "PMC sent no full text for PMC5863470";
PMC's own page refused `experiments/read_public_page.py` with a check that the visitor is human (15:47 UTC, respected);
Europe PMC's REST service answered HTTP 500 twice (transient, not a refusal). So how its seven duloxetine trials were
obtained is not stated here; the 5 December record shows the same sponsor's trials reached other groups through Clinical
Study Data Request.

Not found, and not to be read as absent: a CATIE-based analysis of symptom subtypes against the antipsychotic
assigned (two queries returned nothing and were not refined), and Wu et al. 2020 on EMBARC (the query returned Rolle et
al. instead). A work that validated a *mechanism-derived* classification against guideline text or against published
item tables, as tests 2 and 3 do, was not searched for systematically and none was met.

### 2.4 What the precedent says

1. **Whose data.** Every test of subtypes against treatment response in patients rested on participant-level data.
   The one aggregate analysis that bears on a presentation (Krause 2018) pooled trials that had enrolled that
   presentation by design. Otherwise aggregate data were used for a different kind of claim: what a compound
   or class does to a symptom domain on average (Huhn 2019; Krause 2018; the Gothenburg item analyses of the
   5 December record), and how much room there is for individual differences at all (Maslej 2021; Winkelbeiner 2019).
   Tests 2 and 3 are of that second kind.
2. **Size.** The positive findings come from one or two trials, two or three compounds and 100 to 250 patients per
   contrast (Swann, Uher 2014, Jha, Tozzi). The largest single analysis (Chekroud 2017: 9 trials, 7,221 patients,
   9 treatments) made a symptom-level claim. So a known-answer check over 7 to 25 compounds is not small beside the
   number of compounds the precedent covers; it is weaker in kind, not in breadth.
3. **Outcome.** For clinical subtypes within depression the two largest randomised tests are null (Arnow 2015;
   Rush 2008), and current guidance agrees: the 5 December guideline record quotes CANMAT 2023 that melancholic and
   atypical features "were not associated with specific treatment recommendations". Where presentations are treated
   differently (mania and bipolar depression, psychotic depression, catatonia, Parkinson's disease psychosis) the
   distinction is old and coarse. This is what test 2 can check and it is also its ceiling: the known answers are
   between syndromes, not within them.
4. **Travel.** Dinga 2019 and Chekroud 2024 are the standing cautions: a subtype or model that works in the sample
   it was built on has failed elsewhere. For the project this favours test 1's design (a planted truth and a
   negative control) and argues for one pre-specified statistic per test, fixed before any model output is seen.
5. **What nobody could claim.** None of these works showed prospectively that assigning treatment by subtype
   improves outcome. Jha 2017's 53.1% against 41.5% is an estimate from one small sample. A claim worded as
   "differentiates treatment" is read by this literature as a claim about patients; tests 2 and 3 support the
   narrower statement that the classification is consistent with known treatment distinctions and with published
   symptom-level profiles.

## 3. What a known-answer check of this size can detect

All figures in this section come from `work_G3/arithmetic.py` (output in `work_G3/arithmetic_output.txt`) and
`work_G3/count_contrasts.py`, both written in this pass. Each derivation is written out so it can be checked by hand.

### 3.1 The sign test, written out

Take k known answers, each scored agree or disagree, and a null in which each agrees with probability 1/2
independently. The number agreeing, X, is Binomial(k, 1/2). The one-sided p-value of seeing c or more agree is
P(X >= c) = sum over i from c to k of C(k, i) / 2^k. The test rejects at alpha 0.05 when c reaches the smallest count
whose tail is at most 0.05. Power at a true agreement rate p is the same tail computed with p in place of 1/2.

- k = 4: even 4 of 4 has p = 1/16 = 0.0625. **No result at k of 4 or fewer can reach 0.05.**
- k = 5: 5 of 5 has p = 1/32 = 0.031. The smallest k at which anything is detectable, and only perfect agreement.

| k | agreeing needed | as a rate | attained alpha | power if the true rate is 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|---|---|
| 5 | 5 | 1.00 | 0.031 | 0.08 | 0.17 | 0.33 | 0.59 |
| 7 | 7 | 1.00 | 0.008 | 0.03 | 0.08 | 0.21 | 0.48 |
| 8 | 7 | 0.88 | 0.035 | 0.11 | 0.26 | 0.50 | 0.81 |
| 9 | 8 | 0.89 | 0.020 | 0.07 | 0.20 | 0.44 | 0.77 |
| 10 | 9 | 0.90 | 0.011 | 0.05 | 0.15 | 0.38 | 0.74 |
| 13 | 10 | 0.77 | 0.046 | 0.17 | 0.42 | 0.75 | 0.97 |
| 15 | 12 | 0.80 | 0.018 | 0.09 | 0.30 | 0.65 | 0.94 |
| 20 | 15 | 0.75 | 0.021 | 0.13 | 0.42 | 0.80 | 0.99 |
| 22 | 16 | 0.73 | 0.026 | 0.16 | 0.49 | 0.87 | 1.00 |
| 25 | 18 | 0.72 | 0.022 | 0.15 | 0.51 | 0.89 | 1.00 |
| 30 | 20 | 0.67 | 0.049 | 0.29 | 0.73 | 0.97 | 1.00 |
| 50 | 32 | 0.64 | 0.033 | 0.34 | 0.86 | 1.00 | 1.00 |
| 100 | 59 | 0.59 | 0.044 | 0.62 | 0.99 | 1.00 | 1.00 |

Read the other way, the smallest k at which a given observed agreement rate is distinguishable from chance, and the
smallest k that gives 80 per cent power when that rate is the truth:

| agreement rate | smallest k at which it is significant | smallest k for 80% power |
|---|---|---|
| 1.00 | 5 (5 of 5) | 5 |
| 0.90 | 8 (7 of 8) | 8 |
| 0.80 | 13 (10 of 13) | 18 |
| 0.75 | 16 (12 of 16) | 23 |
| 0.70 | 23 (16 of 23) | 37 |
| 0.65 | 37 (24 of 37) | 69 |
| 0.60 | 80 (48 of 80) | 158 |

So with about 20 independent known answers a true agreement rate of 0.8 or better is detectable with good power, a
rate of 0.7 is a coin toss, and 0.6 is invisible. With about 10, only 0.9 or better is detectable. With 7, only a
clean sweep counts.

**Non-independence.** If the k answers fall into clusters of mean size m whose members agree or disagree together
with correlation rho, the variance of the count is that of k / (1 + (m - 1) rho) independent answers (the design
effect). That quotient is the effective k to read the tables with. rho is not known for either test; the figures
below bracket it. At rho = 1 the effective k is the number of clusters.

**Many scoring choices.** The harness for test 2 exposes eight choices (reading, unit, coding, unlisted, ties,
aggregate, null, group relief). By its own list of alternatives (four readings as its description gives them, then
2, 3, 2, 3, 2, 2, 2) that is 4 x 2 x 3 x 2 x 3 x 2 x 2 x 2 = 1,152 scorings of one input. The tables above hold for
one scoring fixed in advance. If, say, the four readings were all reported and the best taken, a Bonferroni level of
0.05 / 4 = 0.0125 applies and k = 22 needs 17 of 22 instead of 16 (the tail at 16 is 0.026; at 17 it is 0.0085).

### 3.2 Test 2: 22 distinctions, 10 with two sources

**One sign per distinction.** Reading each distinction as one known answer, not all 22 can be scored:

- rows 2, 9 and 13 separate presentations mapped to the same constructs (unipolar and bipolar depression; dementia
  types; sleep-onset and sleep-maintenance insomnia), so the model's two sides are identical and the answer is a tie
  by construction;
- row 4 rests on catatonia, which the 5 December record says is not scored;
- rows 16, 18, 19, 20 and 22 have no pair of treatments ordered differently between two presentations (no medication
  on either side, or a single presentation).

That leaves **13** (rows 1, 3, 5, 6, 7, 8, 10, 11, 12, 14, 15, 17, 21), of which **7** have two sources on both sides
(rows 1, 3, 5, 7, 8, 12, 15). Which rows are scorable is a reading of the 5 December table by this pass, not a
ruling.

- k = 13: needs 10 of 13; power 0.75 at a true rate of 0.8, 0.42 at 0.7.
- k = 7 (two sources): needs 7 of 7; power 0.21 at 0.8, 0.48 at 0.9.

These 13 are not independent. They share a side: rows 5, 6, 7 and 8 all turn on an antipsychotic for psychosis; rows
1 and 21 on an SSRI for depression; rows 3 and 11 on the treatment of mania; rows 12 and 15 on an SSRI for anxiety.
A model that places antipsychotics on psychosis gets four answers from one fact. By that grouping (a judgement) the 13
fall into about 7 clusters and the two-source 7 into 4 ({1}, {3}, {5, 7, 8}, {12, 15}). At rho = 1 the effective k is 7
and 4; at rho = 0.5, about 9 and 5. **At an effective k of 4 nothing reaches 0.05; at 7 only a clean sweep does.**

**What the harness would count from the input as it stands.** The harness does not score one sign per distinction. Its
unit is a contrast inside one guideline: two presentations and two treatments, all four cells coded by that guideline,
whose order differs between the presentations. I re-implemented its contrast rule (`coded_preferences` and
`guideline_contrasts` at `8834e2c1`) and applied it to the 73 rows of the 5 December CSV (17 guidelines, 20
presentations, 35 treatments). No model is involved in this count. It is my re-implementation and should be confirmed
by running the harness itself.

| unit / coding / unlisted | contrasts | guidelines contributing | presentation pairs |
|---|---|---|---|
| interaction / ordinal / missing (**the proposed defaults**) | **2** | 2 | 2 |
| interaction / ordinal / below_every_listed | 102 | 9 | 9 |
| interaction / first_tier / below_every_listed | 95 | 9 | 9 |
| interaction / for_against / below_every_listed | 101 | 9 | 9 |
| within_presentation / ordinal / missing | 41 | 11 | (10 presentations) |
| within_presentation / ordinal / below_every_listed | 176 | 13 | (18 presentations) |

- **Under the defaults there are 2 contrasts**: mania against bipolar depression in NICE CG185, and narcolepsy
  against idiopathic hypersomnia in the AASM guideline, the second between identical construct sets and so a tie.
  The cause is that most distinctions in the record pair statements from different guidelines, or pair treatments a
  guideline names in one presentation only, and the default treats an unnamed treatment as missing.
- **Reading a guideline's silence as "not preferred here"** gives 102 contrasts, but they are 9 presentation pairs:
  mania against bipolar depression supplies 66 of the 102 (CANMAT/ISBD 30, NICE CG185 22, VA/DoD 14) and three
  pairs within NICE's Parkinson's guideline supply 25. The other five pairs supply 11 between them.
- So the 102 are far from 102 independent answers. With 9 clusters of mean size 11.3, the effective k is 9 at
  rho = 1, 17 at rho = 0.5 and 25 at rho = 0.3. Since the contrasts inside a pair share both presentations and
  overlap in treatments, rho is nearer the top of that range. Under per-guideline averaging there are 9 guideline
  shares, three of them the same presentation pair and four resting on one or two contrasts.
- The harness's null permutes the treatments' relief columns, which is valid under this dependence: its p-value does
  not assume the contrasts are independent. What dependence costs is power and meaning. A small p under that null
  would say, mostly, that the model orders antimanic and depressive-pole treatments correctly between the two poles
  of bipolar disorder. That is one known answer, well replicated across guidelines.
- The secondary unit (two treatments ordered within one presentation: 41 contrasts) has more items, but the harness's
  own note says it "reads overall potency, which the readout's single exposure per compound may not carry", and it
  does not test whether presentations are separated, which is test 2's question.

**Reading for test 2.** As the input stands, the number of independent known answers is between 4 and 9. That
supports a clean-sweep-or-nothing result at best. Getting to an effective 13 to 20 needs more distinctions with
construct sets that differ (section 5, option B), not more quotations for the ones in hand.

### 3.3 Test 3: 7, 13 or 20 to 25 compound rows

The harness scores test 3 in two steps: within each analysis, a Spearman correlation over that analysis's items
between the published effect and the compound's derived relief; then across analyses, the mean correlation of each
analysis with its own compound, against a null that permutes compounds over analyses.

**Step one: one analysis.** Items mapped to the same construct take the same model value, so the number of distinct
values is the number of constructs the scale reaches, not its number of items. By the mapping in section 7 of the
5 December record: HDRS-17, 13 mapped items on 9 constructs; MADRS, 8 items on 7 constructs; YMRS, 7 items on about
6; PANSS, 22 items on 11. The one-sided 5 per cent critical value of a Spearman correlation over n distinct values
(exact for n up to 8, simulated above):

| n | 6 | 7 | 9 | 10 | 11 | 17 | 30 |
|---|---|---|---|---|---|---|---|
| critical value | 0.83 | 0.71 | 0.60 | 0.56 | 0.54 | 0.42 | 0.31 |

So a single analysis is significant alone only at a correlation of 0.6 (HDRS), 0.7 (MADRS), 0.8 (YMRS) or 0.54
(PANSS), and fewer constructs are scored than mapped (the record notes psychomotor retardation and catatonia are not
scored and anhedonia has no kept pair), which raises each threshold.

**A sign test over items does not work here.** Nearly every item improves on an effective compound: 14 of 17 HDRS
items for SSRIs and 16 of 17 for duloxetine in the record's appendix, and all 30 PANSS items. If a share a of items
improve in the trial and the model predicts relief on a share b, agreement by chance is ab + (1 - a)(1 - b). With
a = 14/17 and a model that predicts relief everywhere (b = 1), chance agreement is 0.82, not 0.5; a model can score
82 per cent by saying "it helps". Items of one analysis also share patients: with 17 items and a correlation of 0.3
between their outcomes, the effective number is 17 / (1 + 16 x 0.3) = 2.9. This is why the harness uses rank within
an analysis, and why the informative question is the next one.

**Step two: does the profile belong to its own compound?** With k analyses of k different compounds there are k!
ways to assign compounds to analyses, so the smallest attainable p is 1 / k!: 1/6 = 0.17 at k = 3 (nothing can be
significant), 1/24 = 0.042 at k = 4 (only the single best assignment), 1/120 at k = 5. To see what is needed, take
the simplest version of the statistic: the number of analyses whose own compound fits best. Under the null that is
the number of fixed points of a random permutation. P(at least j fixed points) = sum over i from j to k of
C(k, i) D(k - i) / k!, with D(n) the number of derangements (D(0) = 1, D(1) = 0, D(2) = 1, D(3) = 2, D(4) = 9).
For k = 7: P(at least 4) = (35 x 2 + 21 x 1 + 0 + 1) / 5040 = 92 / 5040 = 0.018, and P(at least 3) = (92 + 35 x 9) /
5040 = 0.081.

| k compounds | exact matches needed for p at most 0.05 | its p | power if each analysis finds its own compound with probability 0.3 | 0.5 | 0.7 |
|---|---|---|---|---|---|
| 3 | not attainable | - | - | - | - |
| 4 | 4 of 4 | 0.042 | 0.01 | 0.06 | 0.24 |
| 5 | 5 of 5 | 0.008 | 0.00 | 0.03 | 0.17 |
| 7 | 4 | 0.018 | 0.13 | 0.50 | 0.87 |
| 10 | 4 | 0.019 | 0.35 | 0.83 | 0.99 |
| 13 | 4 | 0.019 | 0.58 | 0.95 | 1.00 |
| 20 | 4 | 0.019 | 0.89 | 1.00 | 1.00 |
| 25 | 4 | 0.019 | 0.97 | 1.00 | 1.00 |

(At k = 4 and 5, three or four fixed points force all to be fixed, so the requirement is a clean sweep; the power
columns there are 0.3^k, 0.5^k and 0.7^k. For k of 7 or more the power columns treat the analyses as independent,
which is an approximation. The harness's statistic, a mean correlation, uses more of the data than a count of exact
matches and will do somewhat better; the table gives the order of magnitude.)

The rule of thumb: **about four correct identifications are needed whatever k is, so k has to be large enough that
four are likely.** At a per-analysis hit probability of one half that means k of 10 or more.

**What reduces the effective k of the rows in hand.**

1. *Pooling over a class.* Two of the 7 tabulated rows are pooled (SSRIs as a class; risperidone with paliperidone).
   The harness's input takes "one compound, since an arm of several is not scored". Scoring each member of a class
   against the one class profile would add rows without adding information: four SSRIs against one profile are one
   known answer. That leaves 5 single-compound rows (duloxetine, lamotrigine, adjunctive lumateperone, asenapine,
   olanzapine), unless the owner rules that a class row is scored against the class's mean relief.
2. *Profiles that do not differ.* The label-permutation test can only tell compounds apart whose published profiles
   differ. The two HDRS-17 profiles tabulated in the 5 December record, SSRIs pooled and duloxetine at week 6,
   correlate at 0.91 (Spearman; Pearson 0.94), and their source reports that no item separates them. For this test
   they are one profile. Asenapine and olanzapine come from the same two trials on the same scale and may be as
   close; their values are not in the record, so this was not computed.
3. *Scale and population.* The 7 rows sit on four scales in four populations. A permutation that swaps an
   antidepressant analysed on the HDRS with an antipsychotic analysed on the PANSS is told apart by any model that
   knows the two classes. So part of what a significant result would show is class identity, which is a coarser
   known answer than a compound's own profile. Counting distinguishable profiles among the 7: serotonergic
   antidepressants (2 rows, 1 profile), lamotrigine, adjunctive lumateperone, and the dopamine-blocking compounds on
   the YMRS and PANSS (3 rows, perhaps 1 or 2 profiles). **About 4, at most 5.** At 4 or 5 the test needs every
   one matched.
4. *Mixed effect measures.* Rank within an analysis does not read units, so mixing an ANCOVA effect size, a
   mixed-model difference in points and per-arm changes across analyses does not harm the default statistic. It
   does three other things: it forbids pooling items across analyses into one longer profile; it makes magnitudes
   incomparable between compounds (the uniform-method rule of CLAUDE.md applies, as the 5 December record says); and
   rows on a different kind of measure rank items differently for reasons that are not pharmacology (an odds ratio of
   categorical improvement for esketamine; a day-1 effect for ketamine; items low at baseline showing a floor). Those
   rows are better kept out of a pooled test or reported apart, which takes 2 of the 6 figure rows.
5. *Head-to-head contrasts are the part that speaks to differentiation, and they are few.* Mirtazapine against
   SSRIs, venlafaxine and amitriptyline (figures only), asenapine against olanzapine (table), and duloxetine against
   SSRIs (a published null, usable as a negative control). Three to five contrasts: enough to describe, not to test.

**Reading the three sizes.**

- **7 rows**: 5 single compounds, about 4 distinguishable profiles. Nothing short of a clean sweep can reach 0.05, and
  a clean sweep across four classes on four scales would mostly show class identity. Descriptive.
- **13 rows** (with digitised figures; the sibling pass G1 reports that posted registry results would also bring the
  tabulated rows to 13, which I have not verified): if 10 or more are single compounds on shared scales with
  profiles that differ, four correct identifications are within reach (power about 0.8 at a hit rate of one half).
  If they are mostly antidepressants with the SSRI-like profile, the effective k stays near 5.
- **20 to 25 rows**: adequate in number for a pre-specified permutation test, on the same condition. Many of the
  further rows are abstract-only today, and several are factor-level (lurasidone, iloperidone, HAM-A), with 2 to 5
  values per analysis, too few for a within-analysis correlation (n of 5 needs a correlation of 0.9).

## 4. Which claims the data in hand support

Three grades, as used below. *Confirmatory*: one statistic and threshold fixed before any model output is seen, with
enough independent items that a true effect of plausible size would be detected (power near 0.8). *Supporting*: one
statistic fixed in advance and reported with its permutation p-value and its effective k, read beside other evidence
and not as the proof. *Descriptive*: the agreements and disagreements shown row by row, with no headline p-value.

| Claim | Data in hand | Grade it can bear now | What stands in the way of the next grade |
|---|---|---|---|
| The method recovers classes that differentiate treatment when such classes exist, and does not when they do not (test 1) | Planted worlds, built and run; reading of 5 December on `main` | Confirmatory **for the method**, subject to that reading's own findings, which this pass did not re-examine. Not evidence about the model or about patients (the owner, 23 November 2026: "will only validate the method not the model") | Nothing in data; the open design choices are the owner's |
| The modules separate presentations that guidelines treat differently (test 2) | 22 distinctions; 13 scorable one sign each, 7 of them two-source; under the harness, 2 contrasts by default or 102 over 9 presentation pairs | **Descriptive.** Supporting if a clean sweep of the 7 to 9 independent answers is what is pre-specified and the result is reported with that effective k | An effective k of 13 or more needs more distinctions between presentations with different construct sets; the default handling of unnamed treatments needs a ruling because it decides between 2 and 102 contrasts |
| Each compound's derived relief profile matches its published item-level effects (test 3), profile shape | 7 tabulated rows; 9 to 11 constructs per scale at most | **Descriptive** per analysis; a single analysis is significant only at a correlation of 0.6 to 0.8 | More constructs per analysis are not available (the scales fix them) |
| The profiles are specific to their compounds (test 3), the differentiation reading | About 4 distinguishable profiles among the 7 rows | **Descriptive.** | 10 or more single-compound rows with profiles that differ, on few scales, for a supporting or confirmatory permutation test |
| Compounds a published analysis found indistinguishable are not separated by the model (duloxetine and SSRIs) | One published null | Descriptive, as a negative control | - |
| The nosology differentiates treatment **in patients** | None in hand; STAR\*D and CATIE named in 9.131 | None | Participant-level data (the sibling pass G2). On precedent (section 2) a direct test there is as likely to be null as positive, so its analysis would need to be fixed in advance with that in view |

Two things follow for the wording of decision 9.162, put as observations and not as rulings:

- Tests 2 and 3 as they stand support "consistent with known treatment distinctions and with published
  symptom-level profiles". They do not by themselves support "differentiates treatment" in the sense the cited
  literature uses, which is a statement about patients.
- Row 9.162 calls test 2 "a known-answer check". A known-answer check with 4 to 9 independent answers is a
  legitimate thing to report; what the arithmetic rules out is presenting its p-value as the confirmation of the
  project's claim.

## 5. Options for the owner

None of these is recommended over the others here; they are not exclusive.

**A. Report tests 2 and 3 as descriptive known-answer checks, with no further data.** Each distinction and each
compound row shown with the model's side, agreement counted, the effective k stated, no headline p-value. Honest at
the present size and needs nothing the owner lacks. The confirmatory weight then rests on test 1 for the method and on
whatever model-validity test decision 9.165 settles; the claim about treatment is worded as consistency.

**B. Make test 2 a supporting test by widening its known answers.** What it takes: (1) a ruling on how a guideline's
silence is read, since that decides between 2 and 102 contrasts; (2) recoding the present rows so that each guideline
codes both treatments in both presentations wherever the guideline does say so (several "against" statements are
in the quotations already); (3) more distinctions whose construct sets differ. The 5 December record lists what it
did not look for: alcohol withdrawal, Tourette's syndrome, antipsychotic-induced movement disorders, premenstrual and
perinatal presentations, fatigue outside two conditions, guidelines not read (APA schizophrenia, BAP schizophrenia
and anxiety, WFSBP depression). Reaching 13 to 20 independent answers looks possible from that list but is not
assured, because guidelines mostly differ between syndromes and the constructs number 24. One fixed scoring, chosen
before the model is run on it.

**C. Make test 3 a supporting test by adding single-compound rows on shared scales.** The routes are in the 5 December
record and the sibling pass G1: registry-posted per-item results (HAM-D and MADRS; G1 reports none for the PANSS),
digitised figures (a licence question for no-derivatives articles, already with the owner), and subscription full
texts. The aim is not a count of rows but 10 or more compounds whose profiles differ, on one or two scales, with
placebo contrasts on one effect measure. Antidepressants with an SSRI-like profile add little; mirtazapine, bupropion,
quetiapine, lamotrigine, esketamine and the adjunctive antipsychotics add more because their profiles depart from it.

**D. Add a domain-level, many-compound check from a public network meta-analysis.** Huhn et al. 2019
([10.1016/S0140-6736(19)31135-3](https://doi.org/10.1016/S0140-6736(19)31135-3), in PMC as PMC6891890) estimates, for
each of 32 antipsychotics against placebo, effects on positive, negative and depressive symptoms, with sedation and
use of antiparkinson medication as further outcomes. That is one method across many compounds, which is what the
uniform-method rule asks for, and a rank correlation across about 30 compounds within a domain is significant at
0.31. It asks a different question from test 3 as registered (does the model order compounds within a symptom domain,
not items within a compound), three domains are too few for a per-compound profile, and the paper's own reading is
that efficacy differences are "gradual rather than discrete" with confidence "often low or very low", so the known
answer is itself soft. Read here as an abstract only: whether all 32 compounds have an estimate in each domain, where
the numbers sit, the licence, and any overlap with the model's training labels (sedation and parkinsonism are
adverse-effect constructs the model is trained on; the efficacy domains are not) all need a reading of the full text
before this is relied on.

**E. Pursue participant-level data for the claim in patients** (the sibling pass G2 covers the routes). On the
precedent of section 2 this is the only kind of evidence the field accepts for "differentiates treatment", and its
usual result within depression is prognostic rather than differential. If taken, the analysis and the reading of a
null would be fixed before access.

**F. Keep the fallback the owner named in decision 9.131** (hypothesis mining, tested by recovery of a held-out true
hypothesis) in reserve. It is recorded there; nothing in this pass bears on it.

Whichever is taken, two things hold across options: one scoring per test fixed before the model's output on that
input is seen (1,152 scorings exist for test 2 alone), and the effective k reported beside any p-value.

## 6. Limits of this pass

- **Literature.** Abstracts only; 23 works, chosen by name and topic, not a systematic review. The counts and
  quotations are from PubMed's records. Three items were looked for and not read: the full text of Chekroud et al.
  2017 (refusal by PMC's page respected; Europe PMC transient twice), Wu et al. 2020, and any CATIE-based
  subtype-by-treatment analysis. Schizophrenia and bipolar disorder are thinner here than depression for that reason.
- **Wording.** The word the wording rule avoids appears once, inside a verbatim quotation from Uher et al. 2014
  ("CRP-drug interaction"), kept because quotations are word for word.
- **Peer review.** Every work cited is a journal article in a MEDLINE-indexed journal and is taken as peer reviewed
  on that basis; no journal's review policy was read. The one exception is Clementz et al. 2024 (a review in the
  book series Advances in Neurobiology), whose review status is undetermined; it is cited only beside the 2025
  journal article and nothing rests on it. No preprint is cited.
- **The contrast count** in section 3.2 comes from my re-implementation of the harness's rule, not from the harness.
  The count of four readings is taken from the harness's description of its choices, not from its code.
- **Which distinctions are scorable** (13 of 22) and **how they cluster** (about 7 clusters) are judgements made from
  the 5 December table.
- **rho is unknown** for both tests; the effective k is given as a range for that reason.
- **The permutation table of section 3.3** uses a count of exact matches in place of the harness's mean correlation
  and treats analyses as independent for power; it gives the order of magnitude only. A simulation with the
  harness and a synthetic readout would give the power of the real statistic; that is engineering and was not done.
- **Sibling passes.** G1's figures (13 tabulated rows with registry results) and G2's findings are quoted from their
  files in this directory and were not verified here.
- **Nothing was measured on any graph or model**, and the 5 December planted-world reading was not re-read for this
  pass beyond its place in decision 9.162.
- No bibliography entry was written (the repository is read-only for this pass). Works to add if this report is
  relied on: the 23 above, each with fields from its PubMed record confirmed against Europe PMC, as commit `8ad304c`'s
  convention asks.
