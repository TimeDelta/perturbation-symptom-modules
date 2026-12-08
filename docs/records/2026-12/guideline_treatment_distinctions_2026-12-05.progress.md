# Progress log: guideline treatment distinctions (test 2 of decision 9.162), 5 December 2026

Pass on Fable (claude-fable-5-2), worktree `agent-a73345b3e4eebce00`, branch `worktree-agent-a73345b3e4eebce00`.
Report: `docs/records/2026-12/guideline_treatment_distinctions_2026-12-05.md`.
Saved pages: `docs/records/2026-12/guideline_treatment_distinctions_2026-12-05/`.

## Step 0 (start)

- Read row 9.162 and the 5 December addition to 9.131 in `docs/open_decisions.md`. Test 2: "whether the modules
  separate presentations that current guidelines treat differently, a known-answer check against knowledge outside the
  training labels".
- Construct list read from `docs/symptom_crosswalk.csv` (24 rows): depressed_mood, anhedonia, anxiety,
  irritability_or_aggression, insomnia, somnolence_or_hypersomnia, fatigue, psychomotor_agitation,
  psychomotor_retardation, psychosis, cognitive_impairment, elevated_mood_or_mania, apathy, suicidality, self_injury,
  compulsive_behavior, disinhibition_or_impulsivity, hyperactivity, emotional_lability, increased_appetite,
  abnormal_dreams, decreased_libido, catatonia, parkinsonism. `docs/preregistration.md` (line 120): psychomotor
  retardation and catatonia are not scored, anhedonia has no pair.
- Engineering branch `treatment-diff-tests-2-3-2026-12-05` at start: no commits beyond `main` (f7daf230), no schema.
- Candidate distinctions to look for (from memory, each to be confirmed on the guideline's own text before it is
  written as a row): psychotic vs non-psychotic depression; bipolar vs unipolar depression; mania; catatonia vs
  psychosis; insomnia; acute agitation; ADHD; idiopathic vs medication-induced parkinsonism; psychosis in Parkinson's
  disease; dementia cognition; suicidality (clozapine, lithium); self-harm; emotional lability (borderline personality
  disorder); hypersomnolence; fatigue; nightmares; low libido; binge eating; OCD; CANMAT's specifier table.
- Next: NICE NG222 (depression) recommendations.

## Step 1: NICE pages read with `experiments/read_public_page.py` (5 December 2026, about 15:07-15:12 UTC)

All read (status 200, robots allowed). Saved under the pass directory by SHA-256 prefix:

| Guideline | Address | Saved as |
|---|---|---|
| NG222 depression in adults (published 29 June 2022) | https://www.nice.org.uk/guidance/ng222/chapter/Recommendations | `8fb54d455ce9ebee.html` |
| CG185 bipolar disorder (24 Sept 2014, last updated 2 Sept 2025) | https://www.nice.org.uk/guidance/cg185/chapter/Recommendations | `495748760cd2d3b4.html` |
| CG178 psychosis and schizophrenia in adults | https://www.nice.org.uk/guidance/cg178/chapter/Recommendations | `f0f4ef97e671c427.html` |
| NG71 Parkinson's disease in adults | https://www.nice.org.uk/guidance/ng71/chapter/Recommendations | `8e7e03ced3c32ded.html` |
| NG97 dementia | https://www.nice.org.uk/guidance/ng97/chapter/Recommendations | `70b01e299b7e7b3e.html` |
| NG87 ADHD | https://www.nice.org.uk/guidance/ng87/chapter/Recommendations | `0aaba8a99c0e640e.html` |
| NG225 self-harm | https://www.nice.org.uk/guidance/ng225/chapter/Recommendations | `93185a0fc3095eba.html` |
| CG78 borderline personality disorder | https://www.nice.org.uk/guidance/cg78/chapter/Recommendations | `0d10fa37d87f8fff.html` |
| CG113 GAD and panic disorder | https://www.nice.org.uk/guidance/cg113/chapter/Recommendations | `09147007cb96a223.html` |
| CG31 OCD and BDD | https://www.nice.org.uk/guidance/cg31/chapter/Recommendations | `252172c4a23b2c7e.html` |
| NG10 violence and aggression | https://www.nice.org.uk/guidance/ng10/chapter/Recommendations | `39522187909a9457.html` |
| NG69 eating disorders | https://www.nice.org.uk/guidance/ng69/chapter/Recommendations | `c4c8edc9695f4696.html` |
| NG206 ME/CFS | https://www.nice.org.uk/guidance/ng206/chapter/Recommendations | `8ac1ed80ec5b0689.html` |
| NG116 PTSD | https://www.nice.org.uk/guidance/ng116/chapter/Recommendations | `1a05c9b592683b11.html` |
| NICE terms and conditions | https://www.nice.org.uk/terms-and-conditions | `6295e78012a43979.html` |

Found so far:
- NG222 1.12.2: "Consider combination treatment for people with depression with psychotic symptoms with antidepressant
  medication and antipsychotic medication (for example, olanzapine or quetiapine). [2022]" ("consider" = weaker NICE
  wording).
- CG185 1.5.3: "If a person develops mania or hypomania and is not taking an antipsychotic or mood stabiliser, offer
  haloperidol, olanzapine, quetiapine or risperidone [...] [2014]".
- CG185 1.6.3: "If a person develops moderate or severe bipolar depression and is not taking a drug to treat their
  bipolar disorder, offer fluoxetine combined with olanzapine, or quetiapine on its own [...] If the person prefers,
  consider either olanzapine (without fluoxetine) or lamotrigine on its own. [...] [2014]".
- **NICE terms (for the owner).** Clause 18.1: content "is made available for reuse [...] in the United Kingdom only
  under the NICE UK Open Content Licence". 18.2: "Except for personal use, study or personal research, copyright
  content owned by [NICE] may not be used, reproduced, translated, distributed or transmitted in any form [...]
  without the prior written agreement of NICE" (outside the UK). 18.3: content "may be made available [...] for
  artificial intelligence (AI) purposes. All requests, without exception, are subject to an approval process,
  licensing arrangement and a fee (for international use)." This pass quotes short extracts for research; whether a
  committed table of NICE quotations used as a test input falls under 18.2/18.3 is the owner's to decide.

Next: extract the remaining NICE passages (NG222 first-line antidepressant, CG178, NG71, NG97, NG87, NG225, CG78,
CG113, CG31, NG10, NG69, NG206, NG116), then CANMAT 2023 depression, CANMAT/ISBD 2018 bipolar, BAP, APA, WFSBP, AASM.

## Step 2: NICE passages extracted from the saved pages (quotes verbatim from the saved copies)

- NG222 table 2, antidepressant medication row: "SSRIs are generally well tolerated, have a good safety profile and
  should be considered as the first choice for most people."
- CG178 (12 Feb 2014, last updated 4 Sept 2026) 1.4.3.1: "For people with an acute exacerbation or recurrence of
  psychosis or schizophrenia, offer oral antipsychotic medication or review existing medication." 1.5.7.2: "Offer
  clozapine to people with schizophrenia whose illness has not responded adequately to treatment despite the
  sequential use of adequate doses of at least 2 different antipsychotic drugs." (further-line, not first-line).
- NG71 (19 July 2017) 1.3.5: "Offer levodopa to people in the early stages of Parkinson's disease whose motor symptoms
  impact on their quality of life. [2017]". 1.5.16: "Consider quetiapine to treat hallucinations and delusions in
  people with Parkinson's disease who have no cognitive impairment. [2017]". 1.5.17: "If standard treatment is not
  effective, offer clozapine to treat hallucinations and delusions in people with Parkinson's disease." 1.5.20:
  "Recognise that other antipsychotic medicines (such as phenothiazines and butyrophenones) can worsen the motor
  features of Parkinson's disease. [2017]". 1.5.2: "Consider modafinil to treat excessive daytime sleepiness in people
  with Parkinson's disease, only if a detailed sleep history has excluded reversible pharmacological and physical
  causes. [2017]". 1.4.8: "When managing impulse control disorders, modify dopaminergic therapy by first gradually
  reducing any dopamine agonist." 1.5.22: "Offer a cholinesterase inhibitor for people with mild or moderate
  Parkinson's disease dementia. [2017]". 1.5.5 begins "Consider clonazepam or melatoni[n]" for REM sleep behaviour
  disorder (not fully extracted).
- NG97 (20 June 2018) 1.5.2: "The three acetylcholinesterase (AChE) inhibitors donepezil, galantamine and rivastigmine
  as monotherapies are recommended as options for managing mild to moderate Alzheimer's disease". 1.5.10: "Offer
  donepezil or rivastigmine to people with mild to moderate dementia with Lewy bodies." 1.7.3: "Only offer
  antipsychotics for people living with dementia who are either: at risk of harming themselves or others or
  experiencing agitation, hallucinations or delusions that are causing them severe distress." 1.7.10: "Do not offer
  valproate to manage agitation or aggression in people living with dementia". 1.7.12 begins "Do not routinely offer
  antidepressants to manage mild to moderate depre[ssion]".
- NG87 (14 March 2018, last updated 24 Nov 2026) 1.7.7: "Offer methylphenidate (either short or long acting) as the
  first line pharmacological treatment for children aged 5 years and over and young people with ADHD." 1.7.11: "Offer
  lisdexamfetamine or methylphenidate as first-line pharmacological treatment for adults with ADHD." 1.7.19: for
  people "with ADHD experiencing an acute psychotic or manic episode: stop any medication for ADHD".
- NG225 (7 Sept 2022) 1.11.10: "Do not offer drug treatment as a specific intervention to reduce self-harm."
- CG78 (28 Jan 2009) 1.3.5.1: "Drug treatment should not be used specifically for borderline personality disorder or
  for the individual symptoms or behaviour associated with the disorder (for example, repeated self-harm, marked
  emotional instability, risk-taking behaviour and transient psychotic symptoms)."
- CG113 (26 Jan 2011, last updated 15 June 2020) 1.2.23: "If a person with GAD chooses drug treatment, offer a
  selective serotonin reuptake inhibitor (SSRI). Consider offering sertraline first".
- NG10 (28 May 2015) 1.4.37: "Use either intramuscular lorazepam on its own or intramuscular haloperidol combined with
  intramuscular promethazine for rapid tranquillisation in adults."
- NG69 (23 May 2017, last updated 16 Dec 2020) 1.4.9: "Do not offer medication as the sole treatment for binge eating
  disorder."
- NG206 (29 Oct 2021) 1.12.15: "Do not offer any medicines or supplements to cure ME/CFS."
- NG116 (5 Dec 2018) 1.6.25: "Consider venlafaxine or a selective serotonin reuptake inhibitor (SSRI), such as
  sertraline, for adults with a diagnosis of PTSD if the person has a preference for drug treatment."
- CG31 (29 Nov 2005): SSRI first-line wording still to extract.

Next: second sources through the PubMed connector (CANMAT 2023 MDD, CANMAT/ISBD 2018, BAP catatonia 2023, BAP bipolar
2016, BAP schizophrenia 2020, AASM), then APA and VA/DoD pages.

## Step 3: Europe PMC (REST, `www.ebi.ac.uk`, through `experiments/read_public_page.py`)

Searches saved under `epmc_search/`. Identifiers found: CANMAT 2023 MDD (Lam et al. 2024, PMID 38711351, PMC11351064,
doi 10.1177/07067437241245384); CANMAT/ISBD 2018 bipolar (Yatham et al. 2018, PMID 29536616, PMC5947163,
doi 10.1111/bdi.12609); BAP catatonia (Rogers et al. 2023, PMID 37039129, PMC10101189, doi 10.1177/02698811231158232);
BAP bipolar 3rd ed. (Goodwin et al. 2016, PMID 26979387, PMC4922419, doi 10.1177/0269881116636545); BAP schizophrenia
(Barnes et al. 2020, PMID 31829775, no PMC, doi 10.1177/0269881119889296); APA schizophrenia 3rd ed. (Keepers et al.
2020, AJP PMID 32867516 doi 10.1176/appi.ajp.2020.177901; Focus reprint PMID 33343262 PMC7725162); AASM
hypersomnolence (Maski et al. 2021, PMID 34743789, PMC8636351, doi 10.5664/jcsm.9328); AASM nightmare position paper
(Morgenthaler et al. 2018, PMID 29852917, PMC5991964, doi 10.5664/jcsm.7178); AASM insomnia pharmacologic (Sateia et
al. 2017, PMID 27998379, PMC5263087, doi 10.5664/jcsm.6470); WFSBP unipolar part 1 (Bauer et al. 2013, PMID 23879318,
no PMC, doi 10.3109/15622975.2013.804195); BAP anxiety (Baldwin et al. 2014, PMID 24713617, no PMC,
doi 10.1177/0269881114525674).

Full text XML read and saved (open-access subset only):
- CANMAT 2023: `afa6c2b46f459c0f.txt`. Licence in the file: "distributed under the terms of the Creative Commons
  Attribution 4.0 License". Table 3.6 ("Summary Medication Recommendations for DSM-5-TR Episode Specifiers and Symptom
  Dimensions") is an image in the XML and was NOT read; the body text of Q.3.g onwards was. Quotes:
  - "For severe MDE with psychotic symptoms, the combination of an antidepressant and an atypical antipsychotic
    (serotonin-dopamine activity modulator) is recommended".
  - "In the CANMAT 2016 guidelines, the DSM-5-TR episode specifiers, melancholic features and atypical features, were
    not associated with specific treatment recommendations. Other specifiers had limited evidence for specific
    treatments, such as recommendations for benzodiazepines or ECT for catatonic features, and combination
    antidepressant and antipsychotic treatment, or ECT, for psychotic features. There is no new evidence available to
    change these recommendations (Table 3.6)."
  - anxious distress: "there is no evidence for better responses with any specific medication, hence all first-line
    antidepressants are recommended for anxious distress."
  - mixed features: "first-line antidepressants are still recommended for MDE with mixed features (Table 3.6)."
  - "Cognitive symptoms (problems with concentration, memory, and executive functioning) are common in MDD and
    medications such as vortioxetine, bupropion, and SNRIs may have superior efficacy for cognitive dysfunction
    compared to SSRIs." "Energy, fatigue, and motivation symptoms may preferentially respond to SNRIs compared to
    SSRIs."
  - anhedonia: "there is, as yet, no evidence that any specific agent has superior anti-anhedonia properties compared
    to other medications".
  - Specifiers "generally have limited value for selecting treatment (except for psychotic features and seasonal
    pattern, see Q.3.g and Q.3.m)".
  - Line criteria (Table B): "First line: Level 1 or Level 2 evidence, plus clinical support".
- CANMAT/ISBD 2018: `fe605fbf6dc221cc.txt`. Licence in the file: CC BY-NC-ND 4.0 ("permits use and distribution in any
  medium, provided the original work is properly cited, the use is non-commercial and no modifications or adaptations
  are made"). Quotes:
  - abstract: "Lithium, quetiapine, divalproex, asenapine, aripiprazole, paliperidone, risperidone, and cariprazine
    alone or in combination are recommended as first-line treatments for acute mania. First-line options for bipolar I
    depression include quetiapine, lurasidone plus lithium or divalproex, lithium, lamotrigine, lurasidone, or
    adjunctive lamotrigine."
  - "Antidepressant monotherapy should NOT be used for the treatment of BDI depression."
  - section 3.2 agitation in mania: "a loading dose of divalproex, oral formulations of atypical antipsychotics,
    conventional antipsychotics such as haloperidol or loxapine, and/or benzodiazepines such as lorazepam may be
    appropriate."
  - lithium "and, to a lesser extent, anticonvulsants may contribute to preventing suicide attempts and deaths;
    although more data are needed".
- BAP catatonia 2023: `f9f39729226bfa45.txt`. Licence in the file: CC BY 4.0. Quotes:
  - "First-line treatment for catatonia should usually consist of a trial of benzodiazepines and/or ECT, (C)".
  - antipsychotics "be avoided where there is no underlying psychotic disorder. (C) Where catatonia exists in the
    context of an underlying psychotic disorder, if antipsychotic medications are used, they should be prescribed with
    caution after an evaluation of the potential benefits and risks, including the risk of NMS." (start of the first
    sentence still to extract).
  - grades: A-D by evidence category, "S: Derived from a consensus view in the absence of systematic evidence".
- Europe PMC answered HTTP 500 for the full text XML of PMC4922419, PMC7725162 and PMC8636351 (not in its open-access
  subset; the reader calls it transient, the cause is more likely that the XML is not served). To read by another
  route: the PubMed connector's full-text tool, or the publisher.

Next: APA schizophrenia (clozapine for suicide risk and for aggression), AASM hypersomnolence and nightmares, BAP
bipolar; abstracts of second-source guidelines for parkinsonism, ADHD, dementia, rapid tranquillisation, self-harm,
borderline personality disorder, Parkinson's disease psychosis; VA/DoD.

## Step 4: refusals, and VA/DoD guidelines (`www.healthquality.va.gov`, read with the reader)

- **Refused, respected:** `https://pmc.ncbi.nlm.nih.gov/articles/PMC7725162/` (HTTP 200 with a check that the visitor is
  human) and `https://psychiatryonline.org/doi/full/10.1176/appi.ajp.2020.177901` (HTTP 403). So the APA guideline is
  not read from the publisher or from PMC's web pages; the PubMed connector's full-text tool is the permitted route
  (CLAUDE.md, 24 November 2026) and is tried next for PMC7725162.
- VA/DoD index pages saved (`58772c673221b1eb.html` suicide, `d70195c91aa00c30.html` MDD, `930d305a9504a10d.html`
  bipolar, `3d30f4043f7e36d4.html` schizophrenia, `c8738f7d74af41f3.html` insomnia, `43a7ab7ed3899267.html` PTSD).
- Full guideline PDFs read (text by `pdftotext -layout`); the PDFs are large (about 17 MB together) and are NOT
  committed, being refetchable from the address; full SHA-256 below:
  - Suicide risk, 2024: `.../guidelines/MH/srb/VADOD-CPG-Suicide-Risk-Full-CPG-2024_Final_508.pdf`,
    sha256 3fdd289a235399016d6576452d1cbfc7766bbd758c604de430007dddbe9ac20b. "Recommendation 11. We suggest clozapine
    to reduce the risk of suicide attempts for patients with schizophrenia or schizoaffective disorder and either
    suicidal ideation or a history of suicide attempt(s). (Weak for | Reviewed, Amended)". "We suggest offering lithium
    alone (among patients with bipolar disorder) or in combination with another psychotropic agent (among patients with
    unipolar depression or bipolar disorder) to decrease the risk of death by suicide in patients with mood disorders."
    (Weak for). "we suggest offering ketamine infusion as an adjunctive treatment for short-term reduction in suicidal
    ideation" (Weak for; the opening of the sentence, naming suicidal ideation and major depressive disorder, is split
    across table cells in the extracted text).
  - MDD, version 4.0, 2022: `.../guidelines/MH/mdd/VADODMDDCPGFinal508.pdf`,
    sha256 543033b6ddbd284d9d6c7695757e754207906b6bf6b3fe8a7de73ecb0270679d. Initial pharmacotherapy: "we suggest
    offering one of the following (not rank ordered): Bupropion; Mirtazapine; A serotonin-norepinephrine reuptake
    inhibitor; Trazodone, vilazodone, or vortioxetine; A selective serotonin reuptake inhibitor (Weak for | Reviewed,
    New-replaced)". No pharmacological recommendation specific to psychotic depression found (it appears under ECT).
  - Bipolar disorder, version 2.0, 2023: `.../guidelines/MH/bd/VA-DOD-CPG-BD-Full-CPGFinal508.pdf`,
    sha256 a5b260df12d9fa94bd3ee2f20ecfa3d490c0aad9293ac6c5005223865cf83dc3. "Recommendation 5. We suggest lithium or
    quetiapine as monotherapy for acute mania. (Weak for | Reviewed, New-added)". "Recommendation 12. We recommend
    quetiapine as monotherapy for acute bipolar depression. (Strong for | Reviewed, New-added)". Recommendation 14:
    "There is insufficient evidence to recommend for or against antidepressants or lamotrigine as monotherapy for acute
    bipolar depression. (Neither for nor against | Reviewed, New-added)" - a DISAGREEMENT in strength with CANMAT/ISBD
    2018 ("should NOT be used") and with NICE CG185 1.6.3 (lamotrigine "consider").
  - First-episode psychosis and schizophrenia, version 2.0, 2023:
    `.../guidelines/MH/scz/VA-DOD-CPG-Schizophrenia-CPG_Finalv231924.pdf`,
    sha256 82d376ed17bdf6f7d9b59ff160e7ee976a05a43a2e2eb5b263aacaf79561dcc4. "We recommend the use of an antipsychotic
    medication other than clozapine for the treatment of an acute episode in individuals with schizophrenia or
    first-episode psychosis who have previously responded to antipsychotic medications." (Strong for). "We recommend
    the use of clozapine for individuals with treatment-resistant schizophrenia." (Strong for). Clozapine indications
    listed: "treatment-resistant schizophrenia; schizophrenia or schizoaffective disorder with suicidality; or,
    possibly, schizophrenia with persistent aggressive behavior". No medication recommendation specific to negative
    symptoms found (cognitive training and yoga only).
  - Chronic insomnia disorder and OSA, version 3.0, 2025:
    `.../guidelines/CD/insomnia/I-OSA-CPG_2025-Guideline_final_20250915.pdf`,
    sha256 6eae309ec81fc8297c70863a9b1035de75faecfe6ca9b8b8e27681faec61f4d2. "5. For treatment of chronic insomnia
    disorder, we recommend treatment with CBT-I. (Strong for | Not reviewed, Amended)". "8. For treatment of chronic
    insomnia disorder, we suggest CBT-I over pharmacotherapy as first-line treatment. (Weak for | Reviewed, Amended)".
    Its medication recommendations are still to extract.
  - PTSD, version 4.0, 2023: `.../guidelines/MH/ptsd/VA-DoD-CPG-PTSD-Full-CPG-Edited-111624-V5-81825.pdf`,
    sha256 dee4846f80f105b497cad73c6f2361f1583193082b153e4f52ccaa4b74ddff92. "Recommendation 15. We recommend
    paroxetine, sertraline, or venlafaxine for the treatment of PTSD. (Strong for | Reviewed, New-replaced)". "32. We
    suggest prazosin for the treatment of nightmares associated with PTSD." (Weak for; Reviewed, Amended).
    "Recommendation 19. We recommend against benzodiazepines for the treatment of PTSD. (Strong against)".
- VA/DoD terms of reuse: no statement found yet in the PDFs (searched "public domain", "copyright"); to check.

## Step 5: AASM sub-pass (Fable subagent), more NICE pages, abstracts from Europe PMC

- AASM sub-pass finished: `guideline_treatment_distinctions_2026-12-05/subpass_aasm.md`. The PubMed connector returned
  ABSTRACTS ONLY for PMC8636351, PMC5991964 and PMC5263087 ("PMC sent no full text [...] Some publishers do not let PMC
  give out their full text as XML"), so every AASM quotation is from an abstract. Licences of the three: not found,
  unverified. Hypersomnolence 2021: narcolepsy in adults modafinil, pitolisant, sodium oxybate, solriamfetol STRONG;
  idiopathic hypersomnia modafinil STRONG; Parkinson's disease modafinil, sodium oxybate CONDITIONAL. Nightmares 2018:
  image rehearsal therapy "recommended"; prazosin among "may be used"; clonazepam and venlafaxine "not recommended".
  Insomnia 2017: all 14 recommendations WEAK; onset vs maintenance lists in the sub-pass file.
- NICE, more pages (all read, 200): NG23 menopause `4feb361bb4bb3e37.html` (12 Nov 2015, last updated 15 April 2026),
  1.5.25: "Consider testosterone supplementation for people with low sexual desire associated with menopause if HRT
  alone is not effective. [2015]". NG42 motor neurone disease `710fa8ffa8a4ad1a.html`: emotional lability appears only
  as a feature to recognise (1.1.3), no treatment recommendation found. CG103 delirium `e464022b99f41f52.html` (28 July
  2010, last updated 18 Jan 2023): "consider giving short-term haloperidol (usually for 1 week or less)" when
  de-escalation is ineffective. CG170 autism under 19s `c34361e91cceb93b.html` (28 Aug 2013, last updated 14 June
  2021) 1.4.10: "Consider antipsychotic medication for managing behaviour that challenges in autistic children and
  young people when psychosocial or other interventions are insufficient"; 1.3.2: "Do not use the following
  interventions for the management of core features of autism in children and young people: antipsychotics
  antidepressants anticonvulsants exclusion diets".
- CG31 1.5.1.3: "Adults with OCD with moderate functional impairment should be offered the choice of either a course of
  an SSRI or more intensive CBT (including ERP)". 1.5.4.4: "Clomipramine should be considered in the treatment of
  adults with OCD or BDD after an adequate trial of at least 1 SSRI has been ineffective or poorly tolerated".
- NG71 1.5.5: "Consider clonazepam or melatonin to treat rapid eye movement sleep behaviour disorder if a medicines
  review has addressed possible pharmacological causes. [2017]". 1.5.19: "Do not offer olanzapine to treat
  hallucinations and delusions in people with Parkinson's disease. [2017]".
- CG113 1.2.26: "Do not offer a benzodiazepine for the treatment of GAD in primary or secondary care except as a
  short-term measure during crises." 1.2.27: "Do not offer an antipsychotic for the treatment of GAD in primary care."
- BAP catatonia: "Antipsychotic medications should be avoided where there is no underlying psychotic disorder. (C)".
- VA/DoD terms of reuse: no copyright or reuse statement found in the suicide-risk PDF or its index page. Unverified.
- Europe PMC abstracts (core search results saved under `epmc_search/`):
  - WFSBP anxiety/OCD/PTSD version 3, Part I (Bandelow et al. 2023, PMID 35900161,
    doi 10.1080/15622975.2022.2086295), abstract: "Selective serotonin reuptake inhibitors (SSRI) and
    serotonin-norepinephrine reuptake inhibitors (SNRIs) are first-line medications." Part II (PMID 35900217,
    doi 10.1080/15622975.2022.2086296), abstract: "For OCD, first-line treatments are selective serotonin reuptake
    inhibitors (SSRIs) and cognitive behavioural therapy (CBT). [...] Several second-line medications are available,
    including clomipramine." "For PTSD, SSRIs and the SNRI venlafaxine are first-line treatments."
  - BAP dementia 3rd consensus (O'Brien et al. 2017, PMID 28103749, doi 10.1177/0269881116680924), abstract:
    "Cholinesterase inhibitors (donepezil, rivastigmine, and galantamine) are effective for cognition in mild to
    moderate Alzheimer's disease (A), memantine for moderate to severe Alzheimer's disease (A)"; "Neither
    cholinesterase inhibitors nor memantine are effective in those with mild cognitive impairment (A). Cholinesterase
    inhibitors are not effective in frontotemporal dementia and may cause agitation (A)"; "Cholinesterase inhibitors
    should be used for the treatment of people with Lewy body dementias (both Parkinson's disease dementia and dementia
    with Lewy bodies), and memantine may be helpful (A). No drugs are clearly effective in vascular dementia".
  - AAN early Parkinson disease (Pringsheim et al. 2021, PMID 34782410, PMC8672433,
    doi 10.1212/wnl.0000000000012868), abstract: "Initial treatment with levodopa provides superior motor benefit
    compared to treatment with dopamine agonists, whereas levodopa is more likely than dopamine agonists to cause
    dyskinesia." "There is a higher risk of impulse control disorders associated with the use of dopamine agonists than
    levodopa." (The recommendation itself is in the body, not read yet.)
  - BAP/NAPICU acute disturbance (Patel et al. 2018, PMID 29882463, doi 10.1177/0269881118776738), abstract: "the
    variety of options available for the management of acute disturbance goes beyond the standard choices of lorazepam,
    haloperidol and promethazine".
  - AAP ADHD 2019 (Wolraich, PMID 31570648, PMC7067282) and RANZCP deliberate self-harm 2016 (Carter, PMID 27650687):
    abstracts state no medication recommendation; body not read yet.

## Step 6: APA/BAP sub-pass, MDS review, the schema, the report and the CSV

- APA/BAP sub-pass finished: `guideline_treatment_distinctions_2026-12-05/subpass_apa_bap.md`. APA schizophrenia
  (PMC7725162) NOT served by the PubMed connector (abstract field only: "(Reprinted with permission from The American
  Journal of Psychiatry 2020; 177:868–872)"). So the APA guideline is unread by every permitted route. BAP bipolar 2016
  (PMC4922419) served in full; quotations and grades in the sub-pass file.
- Europe PMC full text: PMC7067282 (AAP ADHD) and PMC8672433 (AAN PD) answered 500; PMC6916382 (MDS review, Seppi 2019,
  CC BY 4.0) read, `936651ea8fd2a1d5.txt`: quetiapine "possibly useful", olanzapine "non-efficacious" and "not useful",
  pimavanserin "clinically useful", modafinil "possibly useful".
- ACP insomnia 2016 abstract (PMID 27136449): "ACP recommends that all adult patients receive cognitive behavioral
  therapy for insomnia (CBT-I) as the initial treatment for chronic insomnia disorder. (Grade: strong recommendation,
  moderate-quality evidence)."
- NG97 1.5.14: "Only consider AChE inhibitors or memantine for people with vascular dementia if they have suspected
  comorbid Alzheimer's disease, Parkinson's disease dementia or dementia with Lewy bodies."; 1.5.15 begins "Do not
  offer AChE inhibitors or memantine to people with" (rest not extracted).
- The engineering branch `treatment-diff-tests-2-3-2026-12-05` now holds a schema (commit 6b020a51,
  `mechanistic_pathway_learning/evaluation/guideline_distinctions.py`, GUIDELINE_COLUMNS). CSV written beside the
  record (73 rows); the branch's `load_guideline_rows` keeps 73 and rejects 0 without a readout or bibliography.
  Compound identifiers taken from `configs/centrally_acting_drugs.csv`.
- Report written: 22 distinctions; 10 with two sources on both sides, 3 on one side, 9 on one source.
- Done. Nothing further planned in this pass; what is not completed is section 7 of the report.

(The step 4 plan, kept:) two Fable subagents read non-open-access full texts through the PubMed connector (APA schizophrenia
PMC7725162; BAP bipolar PMC4922419; AASM hypersomnolence PMC8636351; AASM nightmares PMC5991964; AASM insomnia
PMC5263087) and write their quotes to `guideline_treatment_distinctions_2026-12-05/subpass_*.md`. Meanwhile: abstracts
of second-source guidelines from Europe PMC.
