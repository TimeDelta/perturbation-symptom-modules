# Item-level trial effects for test 3 of decision 9.162: what is published, for which compounds, and how it is reached (5 December 2026)

A dated record. Research pass on Fable (model reported by the session: Fable 5.2; no fallback occurred). The progress
log is `item_level_trial_effects_2026-12-05.progress.md` beside this file. Not registered in
`configs/documentation_registry.json` and not pushed, as the brief asked.

**The question.** Test 3 of decision 9.162 compares each compound's derived relief profile
(`mechanistic_pathway_learning/models/derived_relief.py`: a signed number per symptom construct per compound, from an
induces-trained model, no relief label fitted) with "published trial analyses that report effects per symptom item".
This pass asks whether such analyses exist for the HAM-D (HDRS), MADRS, PANSS, YMRS and HAM-A, for how many compounds,
where the item numbers sit, and how they are reached.

**The answer in brief.** They exist, and they are of three kinds that differ in what test 3 can take from them:

1. *Academic re-analyses of participant-level data from sponsors* (the Gothenburg group and collaborators; Aarhus for
   the PANSS). Large, every item of the scale, but mostly **pooled over a class** (SSRIs; risperidone with
   paliperidone), with one compound-specific exception each for duloxetine and mirtazapine.
2. *Sponsor post hoc analyses of one compound*, one to five trials, usually every item, but the item numbers are often
   only in a figure.
3. *Posted results on ClinicalTrials.gov* where a sponsor registered per-item outcomes: public, per arm, not yet read.

Read in open full text with the item numbers **in a table**: 7 comparator rows (SSRIs as a class, duloxetine,
lamotrigine, adjunctive lumateperone, asenapine, olanzapine, risperidone with paliperidone pooled). With figures that
would need digitising, 6 more (mirtazapine, vilazodone, levomilnacipran, adjunctive cariprazine, esketamine,
ketamine). From abstracts alone, roughly 10 further compounds have an item-level or factor-level analysis whose full
text this pass could not open. Section 8 gives the verdict and what it rests on.

## 1. How the search was done, and its limits

- PubMed, through the connector, 5 December 2026: title and abstract searches for item wording ("individual items",
  "single items", "item-level", "item-based", "individual symptoms") crossed with each scale's name and with
  "pooled", "meta-analysis", "patient-level", "placebo"; an author search for the Gothenburg and Aarhus groups; a
  search for HAM-A psychic and somatic factors; a search for symptom-specific analyses of individual participant
  data. About 190 records' titles were read, 35 abstracts, and 19 full texts (17 through the connector's full-text
  tool, which is a permitted route since 24 November 2026; one from PMC's page with
  `experiments/read_public_page.py`; two more through the connector whose text came back inline and was not saved).
- **Limits.** The search is by title and abstract wording, so an analysis that reports items without saying so in its
  abstract is missed; a primary trial report with an item table in its supplement is certainly missed. Full texts
  outside PMC were not read (no publisher page was fetched except one that refused). Supplements were not opened.
  The count of compounds in section 8 is therefore a floor for what is published and an honest count of what this
  pass verified.
- "Compound", "medication" and "treatment" are used throughout, as CLAUDE.md's wording rule of 5 December 2026 asks.

## 2. HAM-D (HDRS-17)

"Where" says where the item numbers are: T = a table in the paper, F = a figure only, S = a supplement, A = known from
the abstract only (full text not read).

| Source | Compounds and comparator | Items | Effect measure and uncertainty | Where | Access | Licence | Notes |
|---|---|---|---|---|---|---|---|
| Hieronymus et al. 2016, Mol Psychiatry, PMID 25917369, PMC4804177, 10.1038/mp.2015.53 | SSRIs pooled (citalopram, paroxetine IR and CR, sertraline; fluoxetine as active control in 3 comparisons) vs placebo; 32 comparisons | all 17 | ANCOVA effect size (marginal mean difference / root mean squared error), p; **no interval** | T (Table 3) | free in PMC | CC BY-NC-ND 4.0 (PMC, via the connector) | Per compound and dose only the sum score and the depressed mood item (Table 2). Data requested from Lundbeck, GSK, Pfizer; Lilly could not supply fluoxetine. |
| Lisinski et al. 2020, Neuropsychopharmacology, PMID 31521062, PMC6969189, 10.1038/s41386-019-0523-4 | duloxetine vs placebo, 13 trials; and duloxetine vs SSRIs item by item | all 17, at weeks 1, 6, 8 | effect size, p; no interval | T (Table 1); F (Fig. 4 for duloxetine vs SSRIs) | free in PMC | CC BY 4.0 (PMC, via the connector) | Participant data from Clinical Study Data Request (CSDR), remote SAS environment. No item separates duloxetine from SSRIs (depressed mood p = 0.63). |
| Hieronymus, Lisinski, Eriksson 2024, eClinicalMedicine, PMID 39568633, PMC11576391, 10.1016/j.eclinm.2024.102904 | mirtazapine vs placebo (n = 1578); vs SSRIs pooled (fluoxetine, fluvoxamine, paroxetine, sertraline; n = 2731); vs venlafaxine (n = 391); vs amitriptyline (n = 1228); vs other tricyclics (n = 427); indirect amitriptyline vs SSRIs | all 17, at weeks 1 and 6 | MMRM mean difference in item points, significance stars | F (Figs 2 to 4, radial bars, axis to 0.4 points); S not opened | free in PMC | CC BY (Europe PMC's licence field) | 37 MSD trials, n = 5974. Doses not analysed (stated limitation). Head-to-head contrasts within trials: the cleanest published evidence that two compounds differ by item. |
| Hieronymus et al. 2019, Lancet Psychiatry, PMID 31303567, 10.1016/S2215-0366(19)30216-0 | citalopram, paroxetine, sertraline (fluoxetine active control) vs placebo, 28 trials, n = 8262 | depressed mood, HDRS-6, the other 11 items as a block, by baseline severity | effect sizes | A | subscription | all rights reserved (PubMed record) | The 28-trial extension of the Hieronymus 2016 data; not per item beyond depressed mood, as far as the abstract says. |
| Boschloo et al. 2023, Transl Psychiatry, PMID 36681669, PMC9867733, 10.1038/s41398-022-02285-2 | SSRIs pooled vs placebo, the same 28 trials | all 17, weeks 1, 2, 3, 4, 6 | network edge weights (direct effects), bootstrap quantiles in the supplement | F | free in PMC | CC BY (Europe PMC) | Separates direct from indirect item effects; not per compound. |
| Peters et al. 2021, Brain Behav, PMID 34124858, PMC8413740, 10.1002/brb3.2222 | lamotrigine vs placebo, acute **bipolar** depression, 5 GSK trials, n = 1072 | all 17 (and items 18, 19 of the longer form) | mean (SD) change per arm, z | T (Table 2) | free in PMC | CC BY-NC-ND (Europe PMC) | Data through clinicalstudydatarequest.com. |
| Montgomery et al. 2014, Int Clin Psychopharmacol, PMID 24172160, PMC4235391 | levomilnacipran ER vs placebo, one trial | all 17 | MMRM least squares mean difference, 95% CI | F (Fig. 2, forest plot) | free in PMC | CC BY-NC-ND 3.0 (PMC, via the connector) | Prose: all items separate except suicide, somatic anxiety, agitation, weight loss, insight. |
| Faries et al. 2000, J Psychiatr Res, PMID 10696827, 10.1016/s0022-3956(99)00037-0 | fluoxetine vs placebo (8 studies, over 1600 patients); tricyclics (clomipramine, imipramine by the MeSH terms) vs placebo (4 studies, over 1200) | "each individual HAMD item" | effect sizes | A | subscription | not determined | Lilly authors. The one item-level source for fluoxetine against placebo found. |
| Adjunctive aripiprazole, J Affect Disord 2010, PMID 19656577 | aripiprazole + antidepressant vs placebo + antidepressant, 2 trials, 373 vs 368 | HAM-D items and four subscales | within-group effect size, ANCOVA p | A | subscription | not determined | |
| Desvenlafaxine (PMID 19752839), selegiline transdermal (PMID 18007565), both Psychopharmacol Bull | each vs placebo, pooled short-term trials | HAM-D items by the titles and abstracts | not read | A | not in PMC | not determined | |
| Komulainen et al. 2021, Mol Psychiatry, PMID 32939019 | paroxetine, fluoxetine, imipramine pooled as "active" vs placebo, 8 trials, n = 3559 | all 17 | time-lagged network strengths | A | subscription | not determined | Treatment dichotomised; no per-compound item effect. |
| Boschloo et al. 2019, World Psychiatry, PMID 31059603, PMC6502416 | antidepressant medication (pooled) vs cognitive behavioural therapy, 17 trials | all 17 | effect sizes 0.13 to 0.16 on five items | A | free in PMC (the connector sends no text) | none stated in either index | Comparator is psychotherapy; medications pooled. Kappelmann et al. 2020 (PMID 32498707) is the same question by meta-analysis. |
| de Vries et al. 2019, BJPsych, PMID 29952277, PMC7557872 | duloxetine (15 trials), paroxetine (13), two new entities; escitalopram, fluoxetine, venlafaxine as comparators; n = 10 365 | all 17 as predictors | none per item (prediction study) | none | free in PMC | not checked | Not usable as published. Shows the participant-level data for these compounds were obtainable from CSDR. |
| Chekroud et al. 2017, JAMA Psychiatry, PMID 28241180, PMC5863470 | STAR\*D, CO-MED and 7 duloxetine trials; 9 treatments | three symptom clusters of QIDS-SR and of 14 HAM-D items | HAM-D points with 95% CI per cluster | A | free in PMC (not read) | not checked | Cluster level, not item level; names per-treatment differences (duloxetine vs escitalopram on core emotional symptoms). |

## 3. MADRS

| Source | Compounds and comparator | Items | Effect measure and uncertainty | Where | Access | Licence | Notes |
|---|---|---|---|---|---|---|---|
| Hieronymus et al. 2022, World Psychiatry, PMID 36073711, PMC9453909, 10.1002/wps.21029 | SSRIs pooled vs placebo, 12 trials, n = 4243 | all 10, weekly to week 6 | mixed-model effect size | text for 7 items; S for all (OSF, https://osf.io/9527c/?view_only=2167a99597cd4bdc965ffeadda63bc47, not opened) | free in PMC | none stated ("(c) World Psychiatric Association") | **A letter** (Europe PMC's publication type): peer review undetermined, so kept and never cited alone (rule of 2 December 2026). Its pattern is corroborated by Hieronymus 2016 on the HDRS. |
| Peters et al. 2021 (as in section 2), PMC8413740 | lamotrigine vs placebo, acute bipolar depression | all 10 | mean (SD) change per arm, z | T (Table 3) | free in PMC | CC BY-NC-ND (Europe PMC) | |
| Thase et al. 2026, Neuropsychiatr Dis Treat, PMID 42344568, PMC13289650, 10.2147/NDT.S594893 | lumateperone 42 mg + antidepressant vs placebo + antidepressant, one phase 3 trial, 239 vs 242 | all 10 | MMRM least squares mean difference, 95% CI, p, effect size | T (Table 3) | free in PMC | CC BY-NC (Europe PMC) | The best-reported single table found: point estimate and interval for every item. |
| Khan et al. 2014, Int Clin Psychopharmacol, PMID 24247740, PMC3901802 | vilazodone vs placebo, 2 phase III trials pooled | all 10 | least squares mean change per arm, significance stars | F (Fig. 1) | free in PMC | CC BY-NC-ND 3.0 (connector) | All 10 items significant. |
| Montgomery et al. 2014 (as in section 2), PMC4235391 | levomilnacipran ER vs placebo | all 10 | least squares mean difference, 95% CI | F (Fig. 1) | free in PMC | CC BY-NC-ND 3.0 | |
| Papakostas et al. 2026, Neuropsychiatr Dis Treat, PMID 41948533, PMC13051242 | cariprazine + antidepressant vs placebo + antidepressant, one phase III trial | all 10 | change per arm, significance stars | F (Fig. 3) | free in PMC | CC BY-NC (Europe PMC) | |
| Floden et al. 2022, CNS Drugs, PMID 35441931, PMC9166828 | esketamine + new oral antidepressant vs placebo spray + antidepressant (TRANSFORM-2), treatment-resistant depression | all 10 (and the 9 PHQ-9 items) | odds ratio of improvement, 95% CI | F (Figs 2, 4, forest plots) | free in PMC | CC BY-NC (Europe PMC) | An odds ratio of categorical improvement, not a mean difference: not on the scale of the other rows. |
| Park et al. 2020, Acta Psychiatr Scand, PMID 32677051, PMC10072788 | single intravenous ketamine vs placebo, 3 crossover studies, n = 68 | all 10, days 1 and 3 | Cohen's d | F (Fig. 2) | free in PMC | "a U.S. Government work ... in the public domain in the USA" (PubMed record) | Small; days, not weeks. |
| Vortioxetine meta-analysis, Eur Neuropsychopharmacol 2016, PMID 27139079 | vortioxetine 5 to 20 mg vs placebo, 11 trials, 3304 vs 1824 | "MADRS single-item scores" as a secondary outcome | MMRM difference | A | not in PMC | not determined | |
| Adjunctive brexpiprazole, J Affect Disord 2018, PMID 29055257 | brexpiprazole + antidepressant vs placebo + antidepressant, 2 trials, n = 1056 | 6 core items | within-group Cohen's d per arm | A | subscription | not determined | |
| Lumateperone in bipolar depression (PMID 36640735), cariprazine in bipolar depression (PMID 32942346), olanzapine in bipolar depression (PMID 23485111), quetiapine XR in major depression (PMID 22027845), adjunctive aripiprazole (PMID 20473067), trazodone (PMID 20581790), AXS-05 (PMID 43010217) | each vs placebo or control | MADRS items by title or abstract | not read | A | varies | not determined | PMID 43010217 is a conference abstract in CNS Spectrums: peer review undetermined, not to be cited alone. |

## 4. PANSS

| Source | Compounds and comparator | Items | Effect measure and uncertainty | Where | Access | Licence | Notes |
|---|---|---|---|---|---|---|---|
| Hieronymus, Kolbaek, Correll, Ostergaard 2021, npj Schizophrenia, PMID 34453057, PMC8397783, 10.1038/s41537-021-00168-x | antipsychotics pooled (paliperidone ER 9 trials, paliperidone palmitate 5, risperidone 3, risperidone depot 1; olanzapine, quetiapine, haloperidol as active controls) vs placebo; 18 trials, 4890 vs 1795 | all 30 | ANCOVA effect size with 95% CI; baseline and endpoint means | T (Table 4) | free in PMC | CC BY (Europe PMC) | Item table is pooled over compounds. Per compound and dose only PANSS-30 and PANSS-6 totals (Table 2). Data through YODA. |
| Aripiprazole pooled analysis, Schizophr Res 2008, PMID 18790605 | aripiprazole vs placebo (haloperidol as reference), 5 trials | "all 30 individual PANSS items"; 26 of 30 significant | not read | A | subscription | not determined | |
| Cariprazine, Eur Neuropsychopharmacol 2019, PMID 30470662 | cariprazine 1.5 to 9 mg vs placebo, 3 trials | five factors and "PANSS single items" | change from baseline, unadjusted p | A | subscription | not determined | |
| Miura et al. 2026, Int Clin Psychopharmacol, PMID 41369302, PMC13015809 | lurasidone vs placebo, one phase 3 trial | five Marder factors (T, Table 2); the 30 items as a significance map only (F, Fig. 3) | factor change; item p only | T for factors | free in PMC | CC BY-NC-ND (Europe PMC) | Item effect sizes are not given. |
| Lurasidone pooled, Eur Psychiatry 2015, PMID 25280429 | lurasidone 40 to 160 mg vs placebo, 5 trials, 1029 vs 496 | five factors | MMRM, effect sizes 0.31 to 0.45 | A | subscription | not determined | Factor level. |
| Hopkins et al. 2018, Schizophr Bull, PMID 28981857, PMC5890480 | lurasidone trials, n = 1710 | seven transformed factors | effect size with 95% CI | F (Fig. 3) | free in PMC | CC BY-NC 4.0 (connector) | Factor level; supplies a score matrix from items to decorrelated factors. |
| Iloperidone (PMID 21700430, PMID 22161738) | iloperidone vs placebo and active controls, 4 trials | five factors | not read | A | subscription | not determined | Factor level. |
| Lancet Psychiatry 2026, PMID 42456706 | six antipsychotic trials of 6 to 12 months, n = 2079, "an existing repository" | five domains over time | descriptive trajectories, time to response | A | subscription | not determined | Not placebo contrasts by compound, by the abstract. |
| Insight item, Eur Neuropsychopharmacol 2017, PMID 27842941 | second-generation antipsychotics vs placebo, 14 trials | item G12 | not read | A | subscription | not determined | One item. |

## 5. YMRS

| Source | Compounds and comparator | Items | Effect measure and uncertainty | Where | Access | Licence | Notes |
|---|---|---|---|---|---|---|---|
| Cazorla et al. 2013, Neuropsychiatr Dis Treat, PMID 23569381, PMC3616130, 10.2147/NDT.S38390 | asenapine 10 to 20 mg (n = 372) and olanzapine 5 to 20 mg (n = 391), each vs placebo (n = 197), 2 three-week trials | all 11 | least squares mean change (SE) per arm, p vs placebo, p asenapine vs olanzapine | T (Table 2) | free in PMC | CC BY-NC (Europe PMC) | Two compounds in one table, same trials. |
| Cariprazine, Eur Neuropsychopharmacol 2015, PMID 26419293 | cariprazine 3 to 12 mg vs placebo, 3 trials, 608 vs 429 | all 11 | MMRM mean change; all p < 0.0001 | A | subscription | not determined | |
| Quetiapine, J Affect Disord 2007, PMID 17391773 | quetiapine monotherapy (2 trials) and with lithium or divalproex (2 trials) vs placebo | all 11 | not read | A | subscription | not determined | |
| Aripiprazole, paediatric, J Child Adolesc Psychopharmacol 2011, PMID 21823911 (and PMID 23044285) | aripiprazole 10 and 30 mg vs placebo, one 4-week trial, n = 296, paediatric subjects | all 11 ("line items") | effect size and treatment effect per item | A | subscription | not determined | Paediatric population. |
| Cariprazine irritability and hostility, J Affect Disord 2024, PMID 38657773 | cariprazine vs placebo | selected items | not read | A | subscription | not determined | |

## 6. HAM-A

No analysis of all 14 HAM-A items against placebo was found. What is published is the two-factor split (psychic,
somatic), which is coarser than items.

| Source | Compounds and comparator | Items | Effect measure and uncertainty | Where | Access | Licence | Notes |
|---|---|---|---|---|---|---|---|
| Meta-analysis, Compr Psychiatry 2024, PMID 38564872, 10.1016/j.comppsych.2024.152479 | benzodiazepines and antidepressants vs placebo, 24 trials in generalised anxiety disorder | psychic and somatic subscales | weighted mean difference, 95% CI | A | not read | not determined | The only cross-class synthesis found. |
| Venlafaxine XR pooled, Depress Anxiety 2004, PMID 15022148 | venlafaxine XR vs placebo, 5 trials, n = 1841 | psychic and somatic factors | response rates per factor (58% vs 38%; 56% vs 43% at week 8) | A | subscription | not determined | |
| Quetiapine XR pooled, Hum Psychopharmacol 2011, PMID 22143997 | quetiapine XR 50, 150, 300 mg vs placebo, 3 trials | psychic and somatic subscales | least squares mean change | A | subscription | not determined | |
| Duloxetine (PMID 29558528, PMC5860757; PMID 18478624), vilazodone (PMID 27486544, PMC4956429), pregabalin (PMID 27583543), escitalopram (PMID 18084791) | each vs placebo | subscales, by abstract | not read, except PMC4956429, which holds no item table | A | varies | not determined | |

## 7. Mapping scale items to the project's constructs

The constructs are the 24 rows of `docs/symptom_crosswalk.csv`. "Direct" means the item names the construct; every
other row is a judgement of this pass and is marked J. Item names for the HDRS, MADRS, PANSS and YMRS are as printed
in the tables read (Hieronymus 2016 Table 3; Thase 2026 Table 3; Hieronymus 2021 Table 4; Cazorla 2013
Table 2). **The HAM-A item list below is written from knowledge of the scale and was not read in a source in this
pass.**

| Scale | Item | Construct | Kind |
|---|---|---|---|
| HDRS | 1 depressed mood | depressed_mood | direct |
| HDRS | 3 suicide | suicidality | direct |
| HDRS | 4, 5, 6 insomnia early, middle, late | insomnia | direct (the crosswalk row lists initial, middle and terminal insomnia) |
| HDRS | 7 work and activities | anhedonia; apathy | J: the item mixes loss of interest with reduced output |
| HDRS | 8 retardation | psychomotor_retardation | direct |
| HDRS | 9 agitation | psychomotor_agitation | direct |
| HDRS | 10 anxiety, psychic | anxiety | direct |
| HDRS | 11 anxiety, somatic | anxiety | J: autonomic and gastrointestinal signs; the papers read treat it as contaminated by adverse effects |
| HDRS | 13 somatic symptoms, general | fatigue | J: energy and fatigability with aches |
| HDRS | 14 genital symptoms | decreased_libido | direct (the crosswalk's own questionnaire item is "HAM-D item 14") |
| HDRS | 12 gastrointestinal (appetite), 16 weight loss | none; the opposite pole of increased_appetite | J: no construct for reduced appetite |
| HDRS | 2 guilt, 15 hypochondriasis, 17 insight | none | |
| MADRS | 1 apparent sadness, 2 reported sadness | depressed_mood | direct |
| MADRS | 3 inner tension | anxiety | J |
| MADRS | 4 reduced sleep | insomnia | direct |
| MADRS | 6 concentration difficulties | cognitive_impairment | J: the crosswalk row lists "Disturbance in attention" |
| MADRS | 7 lassitude | fatigue; apathy | J: difficulty starting activity |
| MADRS | 8 inability to feel | anhedonia | J: also read as emotional blunting |
| MADRS | 10 suicidal thoughts | suicidality | direct |
| MADRS | 5 reduced appetite, 9 pessimistic thoughts | none | |
| PANSS | P1 delusions, P3 hallucinatory behaviour, P6 suspiciousness, G9 unusual thought content | psychosis | direct |
| PANSS | P2 conceptual disorganisation | psychosis | J: the crosswalk row names hallucination, delusion and paranoia, not disorganisation |
| PANSS | P4 excitement | psychomotor_agitation; hyperactivity | J |
| PANSS | P5 grandiosity | elevated_mood_or_mania | J: a grandiose delusion is also psychosis |
| PANSS | P7 hostility, G8 uncooperativeness | irritability_or_aggression | direct for P7; J for G8 |
| PANSS | N1 blunted affect, N2 emotional withdrawal, N4 passive or apathetic social withdrawal, G13 disturbance of volition | apathy | J: negative symptoms are wider than apathy |
| PANSS | G2 anxiety, G4 tension | anxiety | direct for G2; J for G4 |
| PANSS | G6 depression | depressed_mood | direct |
| PANSS | G7 motor retardation | psychomotor_retardation | direct; J caveat: the npj paper reads its low effect as adverse effects (parkinsonism) working against improvement |
| PANSS | G10 disorientation, G11 poor attention, N5 difficulty in abstract thinking | cognitive_impairment | direct for G10, G11; J for N5 |
| PANSS | G14 poor impulse control | disinhibition_or_impulsivity | direct |
| PANSS | G5 mannerisms and posturing | catatonia | J |
| PANSS | N3, N6, N7, G1, G3, G12, G15, G16 | none | |
| YMRS | 1 elevated mood | elevated_mood_or_mania | direct |
| YMRS | 2 increased motor activity or energy | hyperactivity; psychomotor_agitation | J |
| YMRS | 3 sexual interest | disinhibition_or_impulsivity | J: the crosswalk row lists hypersexuality |
| YMRS | 4 sleep (reduced need) | insomnia | J: a reduced need for sleep is not insomnia; weak |
| YMRS | 5 irritability, 9 disruptive or aggressive behaviour | irritability_or_aggression | direct |
| YMRS | 8 content | psychosis at its upper anchors; elevated_mood_or_mania below them | J |
| YMRS | 6 speech, 7 language or thought disorder, 10 appearance, 11 insight | none | |
| HAM-A | anxious mood, tension, fears | anxiety | direct, J for tension; item list not read in a source |
| HAM-A | insomnia | insomnia | direct; not read in a source |
| HAM-A | intellectual (concentration, memory) | cognitive_impairment | J; not read in a source |
| HAM-A | depressed mood | depressed_mood | J: the item also holds loss of interest and early waking; not read in a source |
| HAM-A | the seven somatic items | anxiety (somatic) | J; not read in a source |
| HAM-A | behaviour at interview | psychomotor_agitation | J; not read in a source |

**Constructs the five scales reach** (17 of 24): depressed_mood, anhedonia, anxiety, irritability_or_aggression,
insomnia, fatigue, psychomotor_agitation, psychomotor_retardation, psychosis, cognitive_impairment,
elevated_mood_or_mania, apathy, suicidality, disinhibition_or_impulsivity, hyperactivity, decreased_libido, catatonia.
Of these, 12 are reached by at least one direct item with a tabulated placebo contrast: depressed_mood, anxiety,
insomnia, suicidality, psychomotor_agitation, psychomotor_retardation, decreased_libido (HDRS, MADRS), psychosis,
irritability_or_aggression, cognitive_impairment, disinhibition_or_impulsivity (PANSS; irritability also YMRS) and
elevated_mood_or_mania (YMRS).
**Not reached:** somnolence_or_hypersomnia, self_injury, compulsive_behavior (the Y-BOCS, outside the five scales),
emotional_lability, increased_appetite (reached only as its opposite), abnormal_dreams, parkinsonism (rated by
adverse-effect scales). The frozen baseline says psychomotor retardation and catatonia are not scored and anhedonia has
no pair (`docs/preregistration_baseline_2026-10-15.md`, lines 121 to 123, as quoted in
`configs/registered_rules.json`); which constructs are scored now is in `docs/status.md` and was not re-derived here.

## 8. Is test 3 feasible from public data, and with how many compounds?

**Feasible as a descriptive known-answer check; not as a powered test across many compounds.** What that rests on:

1. **Rows with numbers in a table of an open full text, read in this pass: 7.** SSRIs as a class (HDRS, 17 items;
   MADRS, 7 items in the letter's text), duloxetine (HDRS, 17 items at three times), lamotrigine (HDRS and MADRS, in
   bipolar depression), adjunctive lumateperone (MADRS, with intervals), asenapine and olanzapine (YMRS), risperidone
   with paliperidone pooled (PANSS, with intervals). Named compounds behind these rows: 10 or 11 (citalopram,
   paroxetine, sertraline and partly fluoxetine inside the SSRI row; risperidone and paliperidone inside the PANSS
   row), but the pooled rows give **one profile per class**, so they test a class and not its members.
2. **Rows whose item numbers are in a figure of an open full text: 6 more** (mirtazapine against placebo and head to
   head; vilazodone; levomilnacipran; adjunctive cariprazine; esketamine; ketamine). Usable after digitising, or
   after asking the authors for the plotted values; the forest plots (levomilnacipran, esketamine) carry intervals.
3. **Abstract only: about 10 further compounds** (aripiprazole, cariprazine, quetiapine, brexpiprazole,
   vortioxetine, desvenlafaxine, selegiline, fluoxetine and tricyclics from Faries 2000, lurasidone and iloperidone at
   factor level, venlafaxine and pregabalin at HAM-A factor level). Whether their item numbers are in a table is not
   known until the full texts are read; a library route is the owner's.
4. **A public route not yet read: ClinicalTrials.gov posted results.** One Essie query for per-item secondary
   outcomes with results returned 28 interventional trials (edivoxetine, brexpiprazole, duloxetine, bupropion SR,
   quetiapine XR, eszopiclone, esketamine among the first 12). One was checked: NCT00296517 (bupropion SR, GSK)
   registers "Change From Baseline in Each Item of the Hamilton Depression Scale (HAM-D 17 Items) Score at Weeks 8
   and 12" and has results. The posted values were not read (the connector returns the protocol, not the results
   tables). This is the most promising way to add compounds without a data request, and it needs its own pass.

So: **7 rows now, 13 with digitising, perhaps 20 to 25 compounds if the subscription papers and the registry
deliver.** In `configs/centrally_acting_drugs.csv` 33 of the 37 compound names checked occur (a name match only:
escitalopram, levomilnacipran, vortioxetine and selegiline do not; admission verdicts and presence in the trained
graph were not checked).

**What the published data can and cannot test.**

- *The sign and the ordering of a compound's effects across constructs, within one scale and population.* This is the
  natural reading of test 3 and the data support it: the item profiles are far from flat (SSRIs on the HDRS:
  depressed mood 0.40 and psychic anxiety 0.30 against insomnia 0.07 to 0.13, and negative for gastrointestinal
  symptoms, genital symptoms and weight loss), and derived relief is signed, so a predicted worsening can be checked
  against a negative item effect.
- *Differences between compounds.* The strongest material is head to head within trials: mirtazapine better than
  SSRIs and venlafaxine on the three insomnia items, somatic anxiety, appetite and weight, worse on depressed mood;
  amitriptyline better than mirtazapine on depressed mood and retardation; asenapine against olanzapine on each YMRS
  item. **Duloxetine against SSRIs is a published null** (no item differs), which serves as a negative control: a
  model that separates duloxetine's profile from the SSRIs' is contradicted by it.
- *What they cannot test.* (a) Members of a pooled class against each other. (b) Constructs the scales do not rate
  (7 of 24). (c) Anything across scales and populations without a caveat: an effect on HDRS depressed mood in major
  depression and on PANSS G6 depression in schizophrenia are different instruments in different patients, and
  different papers use different effect measures (ANCOVA effect size, MMRM difference in points, odds ratio of
  improvement, Cohen's d at day 1). Under the uniform-method rule of CLAUDE.md, comparisons hold within one scale,
  population and effect measure, and a cross-scale comparison is recorded as method-dependent. (d) Pure relief: an
  item's placebo contrast is the net of relief and adverse effects on the same item (the Gothenburg papers make this
  point for sleep, appetite and sexual items), which matches the derivation's "net effect" reading but should be
  said with the result. (e) Baseline matters: items rated low at baseline show small effects (lamotrigine paper;
  PANSS G7), a floor the derivation does not model.
- *Uncertainty.* Three of the seven tabulated rows give no interval (Hieronymus 2016, Lisinski 2020: effect size and p
  only; lamotrigine: per-arm SD and z). An approximate standard error can be derived from n and the effect size; the
  derivation would have to be written out.

**Participant-level data, for a direct analysis** (none is public; each is by proposal and agreement, analysed in the
provider's remote environment):

| Dataset | Compounds | Scale | How it is accessed | Read where |
|---|---|---|---|---|
| Lundbeck, GSK, Pfizer SSRI trials (28 trials, n = 8262) | citalopram, paroxetine, sertraline, fluoxetine as control | HDRS-17 | requested by the Gothenburg group from each company | Hieronymus 2016; Boschloo 2023 |
| Lilly duloxetine trials (13 to 15 trials) and GSK paroxetine trials | duloxetine, paroxetine; escitalopram, fluoxetine, venlafaxine as comparators | HDRS-17 | Clinical Study Data Request, remote SAS environment; the site states access "at no cost" for "17 sponsors and study funders" (its news page, dated 16 March 2020, read 5 December 2026) | Lisinski 2020; de Vries 2019 |
| MSD mirtazapine trials (37 trials, n = 5974) | mirtazapine, amitriptyline, clomipramine, doxepin, imipramine, fluoxetine, fluvoxamine, paroxetine, sertraline, venlafaxine | HDRS-17 | "submitting a request through the EngageZone portal (Merck Sharp & Dohme)" | the 2024 paper's data sharing statement |
| GSK lamotrigine trials (5 trials, n = 1072) | lamotrigine | HDRS, MADRS | clinicalstudydatarequest.com | the lamotrigine paper |
| Johnson & Johnson risperidone and paliperidone trials (18 trials, n = 6685) | risperidone, paliperidone; olanzapine, quetiapine, haloperidol arms | PANSS-30 | the Yale Open Data Access (YODA) project, remote access | the npj Schizophrenia paper |
| FDA's antidepressant submissions (232 trials, 73 388 participants) | monotherapies submitted 1979 to 2016 | HAMD-17 equivalents (totals) | held by the FDA; analysed by FDA staff; no outside access route stated in the abstract | Stone et al. 2022, BMJ, PMID 35918097 (abstract) |
| STAR\*D, CO-MED, CATIE | as in decision 9.131 | QIDS, HAM-D; PANSS | the NIMH route already open under 9.131 | not re-read here |

Vivli (its overview page, read 5 December 2026) describes the same model: "sharing individual participant-level data
from completed clinical trials" through "a secure research environment". Whether GSK's and Lilly's studies are now
requested through Vivli or still through CSDR was not settled: a web search found one secondary page saying GSK has
directed new requests to Vivli since 2023, and CSDR's own site shows no such notice. YODA's page on how to request
data was not found at the address tried (404); the procedure is known here only from the npj paper and a search
summary.

## 9. Peer review, licences and second sources

- **Peer review.** Every source in sections 2 to 6 is a journal article indexed in MEDLINE, with three exceptions to
  handle under CLAUDE.md's rules: Hieronymus et al. 2022 (World Psychiatry) is a letter, and the AXS-05 item
  (PMID 43010217) is a conference abstract: review undetermined, kept, never cited alone. The protocol in Open
  Research Europe (PMID 42728979, psychometrics of antipsychotic trials) reports no result and is not used; that
  venue publishes before review, so its status would need checking before any use. No preprint is cited.
- **Licences.** Each licence in the tables is one index's field (PMC through the PubMed connector, or Europe PMC's
  `license` field; saved response `83725fdf82cd262d.txt`), not the sentence on the article's own page. That falls
  short of "A licence is verified": before any published table is copied into the repository, the licence sentence is
  to be read on the article and quoted. Several are non-commercial or no-derivatives (CC BY-NC-ND for Hieronymus 2016
  and the lamotrigine paper). The numbers themselves are facts; the tables' arrangement and the figures are what a
  licence governs, and digitising a figure from a no-derivatives article is a question for the owner.
- **Second sources for numbers.** Held: the SSRI sample (citalopram 744, paroxetine 2981, sertraline 1202, fluoxetine
  754, placebo 2581; n = 8262) is stated identically in three papers (Hieronymus 2019 abstract, Lisinski 2020 Fig. 4
  legend, Boschloo 2023 methods); the mirtazapine counts in the abstract and the methods agree (n = 5974; 1362 vs
  1369; 606 vs 622); the SSRI pattern on the HDRS (largest for depressed mood and psychic anxiety, near zero for
  sleep, appetite, sexual items) is repeated on the MADRS in a separate sample of 12 trials. **Not independently
  checked:** every item effect size, each of which rests on its one paper; the asenapine and lamotrigine totals
  against their primary trial reports; the ClinicalTrials.gov count of 28, which is one query's answer.
- **An inconsistency inside a source.** In the npj Schizophrenia paper, Table 1 lists a risperidone 10 mg arm in
  RIS-INT-3 and Table 2 lists "RIS 12 mg" for what is the same arm; one of the two is a misprint. It does not touch
  the item table.

## 10. What was not completed

- **No CSV.** Branch `treatment-diff-tests-2-3-2026-12-05` held no commit beyond `main` (head `f7daf230`) when the
  tables were written, so there is no schema to write to; the tables above are the deliverable.
- Full texts behind subscriptions (the "A" rows) and all supplements, including the OSF supplement of the MADRS
  letter and the supplement of the mirtazapine paper, were not read.
- The ClinicalTrials.gov results tables were not read.
- The HAM-A item list in section 7 was not read in a source.
- Licences are from index fields, not article pages.
- Two full texts (PMC11576391, PMC8397783) were read through the connector inline and are not among the saved
  copies; they can be fetched again by PMCID.

## Appendix: the item values read, for the three participant-level analyses with tables

Effect sizes against placebo; positive favours the treatment. HDRS columns: Hieronymus 2016 Table 3 (SSRIs pooled,
endpoint) and Lisinski 2020 Table 1 (duloxetine, week 6). PANSS: Hieronymus et al. 2021 Table 4 (95% CI in the
paper; each interval is the estimate plus or minus 0.05).

| HDRS-17 item | SSRIs pooled | Duloxetine, week 6 |
|---|---|---|
| 1 depressed mood | 0.40 | 0.46 |
| 2 guilt | 0.26 | 0.27 |
| 3 suicide | 0.22 | 0.22 |
| 4 insomnia, early | 0.08 | 0.06 |
| 5 insomnia, middle | 0.07 | 0.03 |
| 6 insomnia, late | 0.13 | 0.18 |
| 7 work and activities | 0.23 | 0.30 |
| 8 retardation | 0.21 | 0.29 |
| 9 agitation | 0.08 | 0.11 |
| 10 anxiety, psychic | 0.30 | 0.42 |
| 11 anxiety, somatic | 0.06 | 0.09 |
| 12 somatic, gastrointestinal | -0.02 | 0.08 |
| 13 somatic, general | 0.16 | 0.25 |
| 14 genital symptoms | -0.01 | 0.05 |
| 15 hypochondriasis | 0.12 | 0.22 |
| 16 loss of weight | -0.06 | -0.03 |
| 17 insight | 0.07 | 0.04 |
| HDRS-17 sum | 0.27 | 0.37 |

PANSS items, antipsychotics pooled (risperidone and paliperidone trials) against placebo: P1 0.38, P2 0.40, P3 0.36,
P4 0.33, P5 0.21, P6 0.40, P7 0.38; N1 0.21, N2 0.28, N3 0.35, N4 0.27, N5 0.23, N6 0.28, N7 0.26; G1 0.15, G2 0.28,
G3 0.18, G4 0.32, G5 0.22, G6 0.18, G7 0.11, G8 0.32, G9 0.30, G10 0.23, G11 0.31, G12 0.28, G13 0.25, G14 0.31,
G15 0.34, G16 0.31. PANSS-30 total 0.46.

According to PubMed, the records above are as cited; each DOI is given with its row.
