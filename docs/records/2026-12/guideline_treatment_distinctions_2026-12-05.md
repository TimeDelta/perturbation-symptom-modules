# Guideline treatment distinctions for test 2 of decision 9.162 (5 December 2026)

A research pass on Fable (claude-fable-5-2, no fallback), with two Fable sub-passes for full texts read through the
PubMed connector. Not registered in `configs/documentation_registry.json`, committed locally and not pushed, as briefed.
Progress log: `guideline_treatment_distinctions_2026-12-05.progress.md`. Saved pages:
`guideline_treatment_distinctions_2026-12-05/`. Rows in the engineering pass's input format:
`guideline_treatment_distinctions_2026-12-05.csv` (section 6).

**Question.** In current clinical practice guidelines, for which presentations within the project's symptom constructs
does the recommended first-line treatment differ between presentations? Test 2 of decision 9.162 asks "whether the
modules separate presentations that current guidelines treat differently, a known-answer check against knowledge
outside the training labels".

**What this record is and is not.** It is a table of what guidelines say, quoted. It makes no claim about the graph,
the modules or any measurement; no number here was measured on any graph version. Every mapping from a presentation to
constructs is this pass's judgement unless a cell says otherwise, and the owner has ruled on none of them.

## 1. Summary

- **22 distinctions** were found (section 3). **10 rest on two independent sources for both sides** of the distinction,
  **3 rest on two sources for one side only**, and **9 rest on one source**.
- Of the 10 with two sources, 3 have a second source read only as an abstract (rows 8, 9, 15 in part), and one has a
  society's evidence review, not a guideline, as its second source (row 5).
- 8 of the 22 are graded weakly by the guideline itself (NICE "consider", VA/DoD "Weak for", AASM "WEAK" or "may be
  used", CANMAT "may"); each is marked.
- **Four disagreements between sources** are recorded beside rows 2, 3, 5 and 15.
- **The largest limit for test 2:** several of the best-supported distinctions separate presentations that map to the
  same construct set at one moment (unipolar and bipolar depression; Alzheimer's and frontotemporal cognition;
  sleep-onset and sleep-maintenance insomnia; narcolepsy and fatigue only by a neighbouring construct). A test that
  reads a presentation as a set of constructs cannot separate those unless the distinguishing feature (history of
  mania, dementia type) is itself represented. Section 4 says which rows this touches.
- **Guidelines not read:** the APA schizophrenia guideline (2020) by any permitted route; WFSBP unipolar depression
  (2013), BAP schizophrenia (2020), BAP anxiety (2014) beyond what an abstract search shows. Section 5.
- **For the owner:** NICE's terms restrict reuse outside the United Kingdom and require a licence for "artificial
  intelligence (AI) purposes" (section 5.1). This record quotes short extracts for research; whether a committed test
  input of NICE quotations needs NICE's agreement is not this pass's to decide.

## 2. The constructs, and how grades are written

The 24 constructs are the rows of `docs/symptom_crosswalk.csv` (`target_symptom`): depressed_mood, anhedonia, anxiety,
irritability_or_aggression, insomnia, somnolence_or_hypersomnia, fatigue, psychomotor_agitation,
psychomotor_retardation, psychosis, cognitive_impairment, elevated_mood_or_mania, apathy, suicidality, self_injury,
compulsive_behavior, disinhibition_or_impulsivity, hyperactivity, emotional_lability, increased_appetite,
abnormal_dreams, decreased_libido, catatonia, parkinsonism. `docs/preregistration.md` (the "Scored symptoms" bullet)
says psychomotor retardation and catatonia are not scored and anhedonia has no kept pair, so a distinction resting on
catatonia (row 4) cannot be scored as the registration stands.

Grades are given in each guideline's own words:

- **NICE:** the verb. "Offer" and "do not offer" are its stronger wording and "consider" its weaker; this is NICE's
  convention as I know it, and the page stating it was not read in this pass.
- **VA/DoD:** "Strong for", "Weak for", "Neither for nor against", "Weak against", "Strong against", as printed.
- **CANMAT:** lines of treatment; first line is "Level 1 or Level 2 evidence, plus clinical support" (CANMAT 2023,
  table B). CANMAT/ISBD 2018 prints a level beside each compound.
- **BAP catatonia 2023:** A to D by evidence category, and "S: Derived from a consensus view in the absence of
  systematic evidence".
- **BAP bipolar 2016:** stars, "****" high to "*" very low, with evidence categories I to IV and "(S)" for standards of
  care (sub-pass file).
- **AASM:** STRONG or CONDITIONAL (2021); STRONG or WEAK (2017); "recommended", "may be used", "not recommended" (2018
  position paper).

## 3. The distinctions

Each row: the presentations, the constructs they are mapped to, the first-line treatment class for each, the
guideline's words, the second source, the grade, and notes. Addresses and saved copies are in section 5. "[...]" marks
an elision inside a quotation.

| # | Presentations | Constructs (judgement unless said) | First-line treatment class per presentation | Guideline quote | Second source | Grade | Notes |
|---|---|---|---|---|---|---|---|
| 1 | Depression without psychotic symptoms; depression with psychotic symptoms | depressed_mood, anhedonia; the same with psychosis | Antidepressant, an SSRI the first choice; antidepressant combined with an antipsychotic | NICE NG222 table 2: "SSRIs are generally well tolerated, have a good safety profile and should be considered as the first choice for most people." NG222 1.12.2: "Consider combination treatment for people with depression with psychotic symptoms with antidepressant medication and antipsychotic medication (for example, olanzapine or quetiapine). [2022]" | CANMAT 2023, Q.3.a: "For severe MDE with psychotic symptoms, the combination of an antidepressant and an atypical antipsychotic (serotonin-dopamine activity modulator) is recommended" | NICE "consider" (weak); CANMAT "recommended", line not printed in the sentence | Two sources. VA/DoD MDD 2022 was searched and holds no medication recommendation specific to psychotic depression (it appears under ECT). NICE ranks combined CBT and an antidepressant first for more severe depression; the row is about the medication. |
| 2 | Unipolar depression; bipolar depression | depressed_mood, anhedonia for both; bipolar depression differs by a history of elevated_mood_or_mania, which is not a present symptom | Antidepressant (SSRI first choice); quetiapine, or olanzapine with fluoxetine, lurasidone, lamotrigine, lithium, with antidepressant monotherapy advised against | NICE CG185 1.6.3: "If a person develops moderate or severe bipolar depression and is not taking a drug to treat their bipolar disorder, offer fluoxetine combined with olanzapine, or quetiapine on its own [...] If the person prefers, consider either olanzapine (without fluoxetine) or lamotrigine on its own. [...] [2014]" | CANMAT/ISBD 2018, abstract: "First-line options for bipolar I depression include quetiapine, lurasidone plus lithium or divalproex, lithium, lamotrigine, lurasidone, or adjunctive lamotrigine." and "Antidepressant monotherapy should NOT be used for the treatment of BDI depression." VA/DoD bipolar 2023, recommendation 12: "We recommend quetiapine as monotherapy for acute bipolar depression. (Strong for \| Reviewed, New-added)". BAP 2016: "Consider quetiapine, lurasidone or olanzapine (\*\*\*)." | NICE "offer"; VA/DoD Strong for; CANMAT first line; BAP \*\*\* | Four sources agree on quetiapine. **Disagreement:** VA/DoD recommendation 14 reads "There is insufficient evidence to recommend for or against antidepressants or lamotrigine as monotherapy for acute bipolar depression. (Neither for nor against \| Reviewed, New-added)", against CANMAT's "should NOT" and against NICE's and CANMAT's lamotrigine. BAP: antidepressants "should be co-prescribed with a drug for mania [...] in patients with a history of mania (S)". |
| 3 | Mania; bipolar depression | elevated_mood_or_mania (often with psychomotor_agitation, irritability_or_aggression, insomnia); as row 2 | Antipsychotic, lithium or valproate; as row 2. Lamotrigine and antidepressants are for the depressive pole only, haloperidol and risperidone for the manic pole only | NICE CG185 1.5.3: "If a person develops mania or hypomania and is not taking an antipsychotic or mood stabiliser, offer haloperidol, olanzapine, quetiapine or risperidone [...] [2014]". 1.5.2: "consider stopping the antidepressant" | CANMAT/ISBD 2018, abstract: "Lithium, quetiapine, divalproex, asenapine, aripiprazole, paliperidone, risperidone, and cariprazine alone or in combination are recommended as first-line treatments for acute mania." VA/DoD bipolar 2023, recommendation 5: "We suggest lithium or quetiapine as monotherapy for acute mania. (Weak for \| Reviewed, New-added)". BAP 2016: "For severe manic episodes, consider oral administration of a dopamine antagonist when seeking rapid anti-manic effect (\*\*\*\*)." | NICE "offer"; CANMAT first line; VA/DoD Weak for; BAP \*\*\*\* | Four sources. **Disagreement on order:** NICE offers antipsychotics first and adds lithium only after two ("consider adding lithium", 1.5.5); CANMAT and VA/DoD place lithium first. Haloperidol is first-line in NICE and is absent from CANMAT's first-line sentence. Quetiapine is first-line for both poles in every source, so it does not separate them. |
| 4 | Catatonia; psychosis | catatonia (crosswalk row; not scored); psychosis | Benzodiazepine (lorazepam preferred) and/or ECT; antipsychotic | BAP catatonia 2023: "First-line treatment for catatonia should usually consist of a trial of benzodiazepines and/or ECT, (C)"; "Where benzodiazepines are used for catatonia, lorazepam is generally the preferred agent. (S)"; "Antipsychotic medications should be avoided where there is no underlying psychotic disorder. (C)". NICE CG178 1.4.3.1: "For people with an acute exacerbation or recurrence of psychosis or schizophrenia, offer oral antipsychotic medication or review existing medication." | CANMAT 2023 (catatonic features of a depressive episode): "recommendations for benzodiazepines or ECT for catatonic features". For psychosis, VA/DoD schizophrenia 2023, recommendation 8: "We recommend the use of an antipsychotic medication other than clozapine for the treatment of an acute episode in individuals with schizophrenia or first-episode psychosis who have previously responded to antipsychotic medications." (Strong for) | BAP C and S; NICE "offer"; VA/DoD Strong for | Two sources on each side. The advice against antipsychotics in catatonia rests on BAP alone. Mapping is direct (the construct is named). ECT is not a compound. |
| 5 | Psychosis in schizophrenia; psychosis in Parkinson's disease | psychosis; psychosis with parkinsonism | Any oral antipsychotic; quetiapine, then clozapine, with olanzapine advised against and first-generation antipsychotics warned against | NICE NG71 1.5.16: "Consider quetiapine to treat hallucinations and delusions in people with Parkinson's disease who have no cognitive impairment. [2017]"; 1.5.17: "If standard treatment is not effective, offer clozapine [...]"; 1.5.19: "Do not offer olanzapine to treat hallucinations and delusions in people with Parkinson's disease. [2017]"; 1.5.20: "Recognise that other antipsychotic medicines (such as phenothiazines and butyrophenones) can worsen the motor features of Parkinson's disease. [2017]" | MDS evidence-based medicine review 2019 (Seppi et al., a society's evidence review, not a guideline): "Although there is insufficient evidence for quetiapine to be rated for the treatment of psychosis in PD, the practice implication is “possibly useful.”"; "Olanzapine was evaluated in a low-quality, negative study, as such the conclusions are “non-efficacious” and “not useful.”" | NICE "consider" for quetiapine (weak), "offer" for clozapine, "do not offer" for olanzapine | Two sources, the second a review. **Disagreement:** the MDS review rates pimavanserin "clinically useful"; NICE NG71 (2017) does not name it. The review's clozapine rating was not extracted. |
| 6 | Schizophrenia; schizophrenia with suicidal ideation or a past attempt | psychosis; psychosis with suicidality | Antipsychotic other than clozapine; clozapine | VA/DoD suicide risk 2024, recommendation 11: "We suggest clozapine to reduce the risk of suicide attempts for patients with schizophrenia or schizoaffective disorder and either suicidal ideation or a history of suicide attempt(s). (Weak for \| Reviewed, Amended)" | None independent. VA/DoD schizophrenia 2023 lists the same indication ("schizophrenia or schizoaffective disorder with suicidality"), the same body. | VA/DoD Weak for | **One source.** The APA schizophrenia guideline (2020) was the intended second source and could not be read by any permitted route (section 5.3); nothing is asserted from it. |
| 7 | Suicide risk in schizophrenia; suicide risk in a mood disorder | psychosis with suicidality; depressed_mood (or elevated_mood_or_mania by history) with suicidality | Clozapine; lithium | VA/DoD suicide risk 2024: "We suggest offering lithium alone (among patients with bipolar disorder) or in combination with another psychotropic agent (among patients with unipolar depression or bipolar disorder) to decrease the risk of death by suicide in patients with mood disorders." | BAP bipolar 2016: "Lithium reduces the risk of suicide (I)."; table 3, long term: "Lithium (Mania, depression, suicide)" \*\*\*\*. CANMAT/ISBD 2018, weaker: lithium "and, to a lesser extent, anticonvulsants may contribute to preventing suicide attempts and deaths; although more data are needed" | VA/DoD Weak for; BAP \*\*\*\* and category I | Two sources for the lithium side, one for the clozapine side (row 6). VA/DoD also suggests ketamine infusion "as an adjunctive treatment for short-term reduction in suicidal ideation" (Weak for), one source. |
| 8 | Parkinsonism of Parkinson's disease; psychosis | parkinsonism; psychosis | Levodopa (dopamine precursor); antipsychotic (dopamine antagonist), which NICE warns worsens motor features | NICE NG71 1.3.5: "Offer levodopa to people in the early stages of Parkinson's disease whose motor symptoms impact on their quality of life. [2017]" | AAN 2021 practice guideline summary (Pringsheim et al.), abstract only: "Initial treatment with levodopa provides superior motor benefit compared to treatment with dopamine agonists, whereas levodopa is more likely than dopamine agonists to cause dyskinesia." | NICE "offer" | Two sources, the second read as an abstract; the AAN recommendation itself is in the body, not read. Mapping is direct. Parkinsonism caused by an antipsychotic is a separate presentation whose guideline text (APA) was not readable. |
| 9 | Cognitive impairment by cause: Alzheimer's disease, dementia with Lewy bodies, Parkinson's disease dementia; frontotemporal dementia; mild cognitive impairment | cognitive_impairment for all. Lewy body disease adds psychosis and parkinsonism; frontotemporal dementia adds disinhibition_or_impulsivity and apathy | Cholinesterase inhibitor (memantine in severe Alzheimer's disease); none for frontotemporal dementia or mild cognitive impairment | NICE NG97 1.5.2: "The three acetylcholinesterase (AChE) inhibitors donepezil, galantamine and rivastigmine as monotherapies are recommended as options for managing mild to moderate Alzheimer's disease"; 1.5.10: "Offer donepezil or rivastigmine to people with mild to moderate dementia with Lewy bodies."; NG71 1.5.22: "Offer a cholinesterase inhibitor for people with mild or moderate Parkinson's disease dementia. [2017]"; NG97 1.5.15 begins "Do not offer AChE inhibitors or memantine to people with" (the rest of the sentence was not extracted) | BAP dementia consensus 2017 (O'Brien et al.), abstract: "Cholinesterase inhibitors (donepezil, rivastigmine, and galantamine) are effective for cognition in mild to moderate Alzheimer's disease (A)"; "Neither cholinesterase inhibitors nor memantine are effective in those with mild cognitive impairment (A). Cholinesterase inhibitors are not effective in frontotemporal dementia and may cause agitation (A)"; "Cholinesterase inhibitors should be used for the treatment of people with Lewy body dementias [...] (A)" | NICE "recommended as options" and "offer"; BAP A | Two sources, the second read as an abstract. The presentations share the one construct, so the distinction is by cause (section 4). |
| 10 | Acute agitation or aggression needing rapid tranquillisation; agitation in dementia; agitation in delirium | psychomotor_agitation, irritability_or_aggression; the same with cognitive_impairment | Intramuscular lorazepam, or haloperidol with promethazine; antipsychotic only under conditions, valproate advised against; short-term haloperidol | NICE NG10 1.4.37: "Use either intramuscular lorazepam on its own or intramuscular haloperidol combined with intramuscular promethazine for rapid tranquillisation in adults." NICE NG97 1.7.3: "Only offer antipsychotics for people living with dementia who are either: at risk of harming themselves or others or experiencing agitation, hallucinations or delusions that are causing them severe distress."; 1.7.10: "Do not offer valproate to manage agitation or aggression in people living with dementia". NICE CG103: "consider giving short-term haloperidol (usually for 1 week or less)" | For the acute side: BAP/NAPICU 2018, abstract: "the variety of options available for the management of acute disturbance goes beyond the standard choices of lorazepam, haloperidol and promethazine"; CANMAT/ISBD 2018, agitation in mania: "a loading dose of divalproex, oral formulations of atypical antipsychotics, conventional antipsychotics such as haloperidol or loxapine, and/or benzodiazepines such as lorazepam may be appropriate." | NICE "use", "only offer", "do not offer", "consider" (delirium: weak) | **Two sources for the acute side only**; the dementia and delirium sides rest on NICE. |
| 11 | Hyperactivity and impulsivity of ADHD; overactivity of mania | hyperactivity, disinhibition_or_impulsivity; elevated_mood_or_mania with psychomotor_agitation | Stimulant (methylphenidate, lisdexamfetamine); antipsychotic or lithium, with the stimulant stopped | NICE NG87 1.7.11: "Offer lisdexamfetamine or methylphenidate as first-line pharmacological treatment for adults with ADHD."; 1.7.7: "Offer methylphenidate (either short or long acting) as the first line pharmacological treatment for children aged 5 years and over and young people with ADHD."; 1.7.19: for people "with ADHD experiencing an acute psychotic or manic episode: stop any medication for ADHD" | For mania, row 3. For ADHD none: the AAP 2019 guideline's abstract states no medication and its body could not be read. | NICE "offer" | **Two sources for the mania side only.** |
| 12 | Insomnia; anxiety (generalised anxiety disorder) | insomnia; anxiety | CBT for insomnia first, then a hypnotic (orexin antagonist, benzodiazepine-receptor agonist, low-dose doxepin); SSRI, with benzodiazepines advised against except in crises | ACP 2016, abstract: "ACP recommends that all adult patients receive cognitive behavioral therapy for insomnia (CBT-I) as the initial treatment for chronic insomnia disorder. (Grade: strong recommendation, moderate-quality evidence)." AASM 2017, abstract, for example: "1. We suggest that clinicians use suvorexant as a treatment for sleep maintenance insomnia (versus no treatment) in adults." (WEAK). NICE CG113 1.2.23: "If a person with GAD chooses drug treatment, offer a selective serotonin reuptake inhibitor (SSRI)."; 1.2.26: "Do not offer a benzodiazepine for the treatment of GAD in primary or secondary care except as a short-term measure during crises." | VA/DoD insomnia 2025, recommendation 8: "For treatment of chronic insomnia disorder, we suggest CBT-I over pharmacotherapy as first-line treatment. (Weak for \| Reviewed, Amended)". WFSBP 2023 Part I, abstract: "Selective serotonin reuptake inhibitors (SSRI) and serotonin-norepinephrine reuptake inhibitors (SNRIs) are first-line medications." | ACP strong; VA/DoD Weak for; AASM WEAK (all 14); NICE "offer" | Two sources on each side. The first-line treatment of insomnia is not a compound, which a test on compounds cannot score; the medication lists are weakly graded. AASM also suggests against trazodone for insomnia, which VA/DoD MDD 2022 lists among first choices for depression. |
| 13 | Sleep-onset insomnia; sleep-maintenance insomnia | insomnia for both | Zaleplon, triazolam, ramelteon; suvorexant, doxepin (eszopiclone, zolpidem, temazepam for both) | AASM 2017, abstract: "3. We suggest that clinicians use zaleplon as a treatment for sleep onset insomnia (versus no treatment) in adults." and "8. We suggest that clinicians use doxepin as a treatment for sleep maintenance insomnia (versus no treatment) in adults." | None read | AASM WEAK | **One source, weak, abstract only.** Both presentations are the one construct (section 4). |
| 14 | Excessive sleepiness (narcolepsy, idiopathic hypersomnia, sleepiness in Parkinson's disease); fatigue (ME/CFS; fatigue within depression) | somnolence_or_hypersomnia; fatigue | Wake-promoting compound (modafinil, pitolisant, solriamfetol, sodium oxybate); no medicine for ME/CFS, an SNRI preferred within depression | AASM 2021, abstract: "1. We recommend that clinicians use modafinil for the treatment of narcolepsy in adults. (STRONG)"; "8. We recommend that clinicians use modafinil for the treatment of idiopathic hypersomnia in adults. (STRONG)". NICE NG206 1.12.15: "Do not offer any medicines or supplements to cure ME/CFS." | For sleepiness: NICE NG71 1.5.2: "Consider modafinil to treat excessive daytime sleepiness in people with Parkinson's disease, only if a detailed sleep history has excluded reversible pharmacological and physical causes. [2017]". For fatigue in depression, one source, weak: CANMAT 2023: "Energy, fatigue, and motivation symptoms may preferentially respond to SNRIs compared to SSRIs." | AASM STRONG; NICE "consider"; NICE "do not offer"; CANMAT "may" (weak) | **Two sources for the sleepiness side only.** The mapping of ME/CFS to the fatigue construct is a judgement; NG206 speaks of cure, not of symptom relief. |
| 15 | Nightmares (PTSD-associated); the other symptoms of PTSD | abnormal_dreams; anxiety (with insomnia, irritability_or_aggression) | Image rehearsal therapy and prazosin; SSRI or venlafaxine | VA/DoD PTSD 2023, recommendation 32: "We suggest prazosin for the treatment of nightmares associated with PTSD." (Weak for); recommendation 15: "We recommend paroxetine, sertraline, or venlafaxine for the treatment of PTSD. (Strong for \| Reviewed, New-replaced)" | AASM 2018 position paper, abstract: image rehearsal therapy is "recommended"; prazosin is among the treatments that "may be used" for PTSD-associated nightmares. NICE NG116 1.6.25: "Consider venlafaxine or a selective serotonin reuptake inhibitor (SSRI), such as sertraline, for adults with a diagnosis of PTSD if the person has a preference for drug treatment." WFSBP 2023 Part II, abstract: "For PTSD, SSRIs and the SNRI venlafaxine are first-line treatments." | VA/DoD Weak for (prazosin), Strong for (PTSD); AASM "may be used" (weak); NICE "consider" | Two sources on each side; the prazosin side is weak in both. **Disagreement:** VA/DoD finds "insufficient evidence to recommend for or against" image rehearsal therapy, which AASM recommends. Mapping nightmares to abnormal_dreams is a judgement (the construct's labels come from medication labels). |
| 16 | Self-harm; emotional instability in borderline personality disorder | self_injury; emotional_lability | No medication for either | NICE NG225 1.11.10: "Do not offer drug treatment as a specific intervention to reduce self-harm." NICE CG78 1.3.5.1: "Drug treatment should not be used specifically for borderline personality disorder or for the individual symptoms or behaviour associated with the disorder (for example, repeated self-harm, marked emotional instability, risk-taking behaviour and transient psychotic symptoms)." | None: the RANZCP 2016 self-harm guideline's abstract states no recommendation and its body was not read. | NICE "do not offer", "should not be used" | **One source.** The distinction is against other presentations: these two take no medication where suicidality in schizophrenia or a mood disorder does (rows 6, 7), and CG78 advises against treating "transient psychotic symptoms" in this setting with the antipsychotic that psychosis otherwise takes. |
| 17 | Impulse control disorder in Parkinson's disease; impulsivity of ADHD | disinhibition_or_impulsivity, compulsive_behavior, with parkinsonism; disinhibition_or_impulsivity, hyperactivity | Reduce the dopamine agonist; stimulant | NICE NG71 1.4.8: "When managing impulse control disorders, modify dopaminergic therapy by first gradually reducing any dopamine agonist." | Partial: AAN 2021, abstract, supports the cause and not the management: "There is a higher risk of impulse control disorders associated with the use of dopamine agonists than levodopa." | NICE (instruction, no "offer" or "consider") | **One source.** The first-line step is the withdrawal of a compound, not a compound; for the modules it is a statement that a dopamine agonist induces the construct. |
| 18 | Low sexual desire associated with menopause | decreased_libido | Testosterone, after HRT | NICE NG23 1.5.25: "Consider testosterone supplementation for people with low sexual desire associated with menopause if HRT alone is not effective. [2015]" | None read | NICE "consider" (weak) | **One source, weak.** No second presentation of this construct was found with a different recommendation; listed because it is the only recommendation found for the construct. |
| 19 | Binge eating | increased_appetite (a judgement: the construct's labels are appetite increase on medication labels, not binge eating) | Psychological treatment; medication not as sole treatment | NICE NG69 1.4.9: "Do not offer medication as the sole treatment for binge eating disorder." | None read (the APA 2023 eating disorders guideline is on psychiatryonline.org, which refused) | NICE "do not offer" | **One source.** |
| 20 | Behaviour that challenges in autistic children and young people | irritability_or_aggression, self_injury | Antipsychotic, after psychosocial interventions; no medication for the core features | NICE CG170 1.4.10: "Consider antipsychotic medication for managing behaviour that challenges in autistic children and young people when psychosocial or other interventions are insufficient or could not be delivered because of the severity of the behaviour."; 1.3.2: "Do not use the following interventions for the management of core features of autism in children and young people: antipsychotics antidepressants anticonvulsants exclusion diets" | None read | NICE "consider" (weak) | **One source, weak.** |
| 21 | Cognitive symptoms within depression; depression without them | depressed_mood with cognitive_impairment; depressed_mood | Vortioxetine, bupropion or an SNRI; SSRI | CANMAT 2023: "Cognitive symptoms (problems with concentration, memory, and executive functioning) are common in MDD and medications such as vortioxetine, bupropion, and SNRIs may have superior efficacy for cognitive dysfunction compared to SSRIs." | None read | CANMAT "may" (weak) | **One source, weak.** CANMAT's table 3.6, which summarises these, is an image in the file read and was not read. |
| 22 | REM sleep behaviour disorder in Parkinson's disease | abnormal_dreams with parkinsonism (a judgement: dream enactment, not dream content) | Clonazepam or melatonin | NICE NG71 1.5.5: "Consider clonazepam or melatonin to treat rapid eye movement sleep behaviour disorder if a medicines review has addressed possible pharmacological causes. [2017]" | None read | NICE "consider" (weak) | **One source, weak.** Against row 15, the same construct takes prazosin in PTSD and clonazepam or melatonin here; AASM 2018 lists clonazepam as "not recommended" for nightmare disorder. |

Counts: rows 1, 2, 3, 4, 5, 7, 8, 9, 12 and 15 have two independent sources on both sides (10); rows 10, 11 and 14 on
one side (3); rows 6, 13, 16, 17, 18, 19, 20, 21 and 22 have one source (9). Weakly graded by the guideline: rows 6, 13,
15 (the prazosin side), 18, 20, 21, 22, and row 1 in NICE's wording.

## 4. Looked for, with no differing first-line recommendation found

- **Anxiety, depression, OCD and PTSD share a first-line class.** NICE CG113 (SSRI for generalised anxiety), NICE NG222
  (SSRI first choice), NICE CG31 1.5.1.3 ("Adults with OCD with moderate functional impairment should be offered the
  choice of either a course of an SSRI or more intensive CBT (including ERP)"), NICE NG116 and VA/DoD PTSD 2023, and
  WFSBP 2023 ("For OCD, first-line treatments are selective serotonin reuptake inhibitors (SSRIs) and cognitive
  behavioural therapy (CBT). [...] Several second-line medications are available, including clomipramine."). So
  anxiety, depressed_mood and compulsive_behavior are not separated by first-line class in these guidelines. What
  differs is further down the order (clomipramine for OCD) or dose, which was not extracted.
- **Depression with anxious distress.** CANMAT 2023: "there is no evidence for better responses with any specific
  medication, hence all first-line antidepressants are recommended for anxious distress."
- **Melancholic and atypical features.** CANMAT 2023: they "were not associated with specific treatment
  recommendations".
- **Depression with mixed features.** CANMAT 2023: "first-line antidepressants are still recommended for MDE with mixed
  features". BAP 2016 on mixed features in mania: "treatment as for mania is appropriate (I)".
- **Anhedonia.** CANMAT 2023: "there is, as yet, no evidence that any specific agent has superior anti-anhedonia
  properties compared to other medications".
- **Psychotic symptoms within mania or bipolar depression.** BAP 2016 (sub-pass): no recommendation specific to them.
  CANMAT/ISBD 2018 on bipolar depression: "clinical experience suggests that ECT and antipsychotics are highly
  effective for this population", with no ranked recommendation.
- **Negative symptoms and apathy in schizophrenia.** VA/DoD schizophrenia 2023 recommends no medication for them
  (cognitive training and yoga, Weak for). BAP schizophrenia 2020 was not read. For apathy in Parkinson's disease the
  MDS review calls piribedil "possibly useful" after subthalamic stimulation only; no guideline first-line was found.
- **Emotional lability outside borderline personality disorder.** NICE NG42 (motor neurone disease) names it as a
  feature and recommends no treatment for it. Pseudobulbar affect was not searched further.
- **Psychomotor retardation.** No guideline read gives a recommendation specific to it.
- **Increased appetite** as such, and **decreased libido** outside menopause: nothing found beyond rows 18 and 19.
- **Fatigue outside ME/CFS and depression** (multiple sclerosis, cancer): not searched.

Not looked for, and so not to be read as absent: alcohol withdrawal, Tourette's syndrome, antipsychotic-induced
movement disorders (APA unreadable), premenstrual and perinatal presentations, children's guidelines other than those
quoted, and any guideline not in English.

**Presentations that share a construct set (bears on how test 2 can use the rows).** Rows 2, 9 and 13 distinguish
presentations whose present symptoms map to the same constructs; rows 5, 6, 7, 10, 17 and 21 distinguish a construct
alone from the construct with a second one. Only rows 1, 3, 4, 8, 11, 12, 14 and 15 contrast presentations whose
construct sets differ outright, and row 4 rests on a construct that is not scored.

## 5. Sources, how each was read, and terms of reuse

Read on 5 December 2026. "Reader" is `experiments/read_public_page.py`; the saved copy is in the pass directory under
the name given.

### 5.1 NICE (reader; all answered 200 and robots allowed)

Addresses are `https://www.nice.org.uk/guidance/<id>/chapter/Recommendations`.

| Guideline | Dates on the page | Saved as |
|---|---|---|
| NG222 Depression in adults | published 29 June 2022 | `8fb54d455ce9ebee.html` |
| CG185 Bipolar disorder | 24 September 2014, last updated 2 September 2025 | `495748760cd2d3b4.html` |
| CG178 Psychosis and schizophrenia in adults | 12 February 2014, last updated 4 September 2026 | `f0f4ef97e671c427.html` |
| NG71 Parkinson's disease in adults | 19 July 2017 | `8e7e03ced3c32ded.html` |
| NG97 Dementia | 20 June 2018 | `70b01e299b7e7b3e.html` |
| NG87 ADHD | 14 March 2018, last updated 24 November 2026 | `0aaba8a99c0e640e.html` |
| NG225 Self-harm | 7 September 2022 | `93185a0fc3095eba.html` |
| CG78 Borderline personality disorder | 28 January 2009 | `0d10fa37d87f8fff.html` |
| CG113 Generalised anxiety disorder and panic disorder | 26 January 2011, last updated 15 June 2020 | `09147007cb96a223.html` |
| CG31 OCD and BDD | 29 November 2005 | `252172c4a23b2c7e.html` |
| NG10 Violence and aggression | 28 May 2015 | `39522187909a9457.html` |
| NG69 Eating disorders | 23 May 2017, last updated 16 December 2020 | `c4c8edc9695f4696.html` |
| NG206 ME/CFS | 29 October 2021 | `8ac1ed80ec5b0689.html` |
| NG116 PTSD | 5 December 2018 | `1a05c9b592683b11.html` |
| NG23 Menopause | 12 November 2015, last updated 15 April 2026 | `4feb361bb4bb3e37.html` |
| NG42 Motor neurone disease | 24 February 2016, last updated 23 July 2019 | `710fa8ffa8a4ad1a.html` |
| CG103 Delirium | 28 July 2010, last updated 18 January 2023 | `e464022b99f41f52.html` |
| CG170 Autism in under 19s | 28 August 2013, last updated 14 June 2021 | `c34361e91cceb93b.html` |

**Terms** (`https://www.nice.org.uk/terms-and-conditions`, saved as `6295e78012a43979.html`), quoted:

- 18.1: content "is made available for reuse to individuals and commercial/non-commercial organisations on a
  non-exclusive basis in the United Kingdom only under the NICE UK Open Content Licence."
- 18.2: "Except for personal use, study or personal research, copyright content owned by the National Institute for
  Health and Care Excellence (NICE) may not be used, reproduced, translated, distributed or transmitted in any form,
  in whole or in part, by any means [...] without the prior written agreement of NICE."
- 18.3: content "may be made available to individuals and commercial/non-commercial organisations on a non-exclusive
  basis for artificial intelligence (AI) purposes. All requests, without exception, are subject to an approval process,
  licensing arrangement and a fee (for international use)."

The NICE UK Open Content Licence itself was not read. Whether these quotations, committed as a test input in a public
repository outside the United Kingdom, fall under 18.2 or 18.3 is for the owner.

### 5.2 Read in full text or from the provider's file

| Source | Identifier | How read | Terms as stated in the file |
|---|---|---|---|
| CANMAT 2023 depression update (Lam et al. 2024, Can J Psychiatry) | PMID 38711351, PMC11351064, doi 10.1177/07067437241245384 | Europe PMC REST full text, `afa6c2b46f459c0f.txt` | "distributed under the terms of the Creative Commons Attribution 4.0 License" |
| CANMAT/ISBD 2018 bipolar (Yatham et al. 2018, Bipolar Disord) | PMID 29536616, PMC5947163, doi 10.1111/bdi.12609 | Europe PMC REST full text, `fe605fbf6dc221cc.txt` | CC BY-NC-ND 4.0: "permits use and distribution in any medium, provided the original work is properly cited, the use is non-commercial and no modifications or adaptations are made" |
| BAP catatonia (Rogers et al. 2023, J Psychopharmacol) | PMID 37039129, PMC10101189, doi 10.1177/02698811231158232 | Europe PMC REST full text, `f9f39729226bfa45.txt` | "distributed under the terms of the Creative Commons Attribution 4.0" licence |
| MDS evidence-based review, non-motor symptoms (Seppi et al. 2019, Mov Disord) | PMC6916382 (PMID and doi not recorded in this pass) | Europe PMC REST full text, `936651ea8fd2a1d5.txt` | "an open access article under the terms of the http://creativecommons.org/licenses/by/4.0/ License" |
| BAP bipolar, third edition (Goodwin et al. 2016, J Psychopharmacol) | PMID 26979387, PMC4922419, doi 10.1177/0269881116636545 | PubMed connector full text, by a Fable sub-pass: `subpass_apa_bap.md` | Not found in the served text; unverified |
| VA/DoD suicide risk, 2024 | sha256 3fdd289a235399016d6576452d1cbfc7766bbd758c604de430007dddbe9ac20b | Reader, PDF; `https://www.healthquality.va.gov/HEALTHQUALITY/guidelines/MH/srb/VADOD-CPG-Suicide-Risk-Full-CPG-2024_Final_508.pdf` | No statement found; unverified |
| VA/DoD major depressive disorder, version 4.0, 2022 | sha256 543033b6ddbd284d9d6c7695757e754207906b6bf6b3fe8a7de73ecb0270679d | Reader, PDF; `.../guidelines/MH/mdd/VADODMDDCPGFinal508.pdf` | as above |
| VA/DoD bipolar disorder, version 2.0, 2023 | sha256 a5b260df12d9fa94bd3ee2f20ecfa3d490c0aad9293ac6c5005223865cf83dc3 | Reader, PDF; `.../guidelines/MH/bd/VA-DOD-CPG-BD-Full-CPGFinal508.pdf` | as above |
| VA/DoD first-episode psychosis and schizophrenia, version 2.0, 2023 | sha256 82d376ed17bdf6f7d9b59ff160e7ee976a05a43a2e2eb5b263aacaf79561dcc4 | Reader, PDF; `.../guidelines/MH/scz/VA-DOD-CPG-Schizophrenia-CPG_Finalv231924.pdf` | as above |
| VA/DoD chronic insomnia disorder and OSA, version 3.0, 2025 | sha256 6eae309ec81fc8297c70863a9b1035de75faecfe6ca9b8b8e27681faec61f4d2 | Reader, PDF; `.../guidelines/CD/insomnia/I-OSA-CPG_2025-Guideline_final_20250915.pdf` | as above |
| VA/DoD PTSD, version 4.0, 2023 | sha256 dee4846f80f105b497cad73c6f2361f1583193082b153e4f52ccaa4b74ddff92 | Reader, PDF; `.../guidelines/MH/ptsd/VA-DoD-CPG-PTSD-Full-CPG-Edited-111624-V5-81825.pdf` | as above |

The six VA/DoD PDFs (about 17 MB) are not committed; each is refetchable from its address and is identified by the
hash above. Their text was taken with `pdftotext -layout`, which interleaves table cells: a strength or recommendation
number marked "read from the layout" in the CSV was read across cells and should be checked on the PDF before the row
is relied on. VA/DoD guidelines are works of United States federal agencies, but no reuse statement was found in the
suicide-risk PDF or its index page, and the other five were not searched for one; the terms are unverified. Routes not
tried: the site's general notices page.

### 5.3 Read as abstracts only, and not read

- **AASM, three documents: abstracts only.** The PubMed connector returned no full text ("PMC sent no full text [...]
  Some publishers do not let PMC give out their full text as XML") for Maski et al. 2021 (PMID 34743789, PMC8636351,
  doi 10.5664/jcsm.9328), Morgenthaler et al. 2018 (PMID 29852917, PMC5991964, doi 10.5664/jcsm.7178) and Sateia et
  al. 2017 (PMID 27998379, PMC5263087, doi 10.5664/jcsm.6470). The abstracts carry the numbered recommendations, which
  are quoted in `subpass_aasm.md`. Licences not found; unverified.
- **Abstracts through Europe PMC's REST search** (saved under `epmc_search/`): WFSBP anxiety, OCD and PTSD, version 3
  (Bandelow et al. 2023, PMID 35900161 doi 10.1080/15622975.2022.2086295, and PMID 35900217
  doi 10.1080/15622975.2022.2086296); BAP dementia (O'Brien et al. 2017, PMID 28103749,
  doi 10.1177/0269881116680924); AAN early Parkinson disease (Pringsheim et al. 2021, PMID 34782410, PMC8672433,
  doi 10.1212/wnl.0000000000012868); BAP/NAPICU acute disturbance (Patel et al. 2018, PMID 29882463,
  doi 10.1177/0269881118776738); ACP insomnia (Qaseem et al. 2016, PMID 27136449, doi 10.7326/m15-2175); AAP ADHD
  (Wolraich et al. 2019, PMID 31570648, PMC7067282) and RANZCP self-harm (Carter et al. 2016, PMID 27650687), whose
  abstracts state no medication recommendation. Licences not read.
- **APA schizophrenia guideline, third edition (Keepers et al. 2020): not read.** Three routes were closed:
  `psychiatryonline.org` answered 403 to the reader; `pmc.ncbi.nlm.nih.gov/articles/PMC7725162/` answered with a check
  that the visitor is human; the PubMed connector returned no full text for PMC7725162, only "(Reprinted with
  permission from The American Journal of Psychiatry 2020; 177:868–872)". The refusals were respected. Address for the
  owner to open: `https://psychiatryonline.org/doi/full/10.1176/appi.ajp.2020.177901`. It would be the second source
  for row 6 and the source for antipsychotic-induced parkinsonism.
- **Not read at all:** WFSBP unipolar depression (Bauer et al. 2013, PMID 23879318, no PMC copy); BAP schizophrenia
  (Barnes et al. 2020, PMID 31829775, no PMC copy); BAP anxiety (Baldwin et al. 2014, PMID 24713617, no PMC copy);
  the APA guidelines on depression, bipolar disorder, borderline personality disorder and eating disorders (same
  publisher as above); RANZCP mood disorders; the European insomnia and narcolepsy guidelines.
- Europe PMC answered HTTP 500 to full-text requests for PMC4922419, PMC7725162, PMC8636351, PMC7067282 and
  PMC8672433; the reader classes 500 as transient, and the likelier cause is that these are outside its open-access
  subset. They were not requested again.

## 6. The CSV

`guideline_treatment_distinctions_2026-12-05.csv` holds 73 rows from 17 guideline documents, over 20 presentations and
35 treatments, in `GUIDELINE_COLUMNS` of `mechanistic_pathway_learning/evaluation/guideline_distinctions.py` as
committed on branch `treatment-diff-tests-2-3-2026-12-05` at `6b020a51`. That branch's `load_guideline_rows` keeps all
73 rows and rejects none when run without a readout and without a bibliography. What a user of the file must know:

- **`source` holds proposed keys that are not in `docs/references.bib`.** No bibliography entry was written in this
  pass, so the loader run with the bibliography will reject every row until the entries exist.
- **`compound_ids` were taken from `configs/centrally_acting_drugs.csv`** (`perturbation_id` by name), not from
  `configs/curated_drug_targets.csv`, which the schema names and which holds 11 identifiers. Whether the readout names
  these compounds the same way was not checked.
- **`symptom_ids` are this pass's judgement** for every presentation (section 3's construct column).
- **Tiers are a coding judgement.** NICE "offer" is coded tier 1 and a following "consider" tier 2; VA/DoD's "if X is
  not selected" tier 2; AASM CONDITIONAL below STRONG as tier 2. A class named by a guideline is a group of the
  compounds in that class that the project holds (for example the SSRI group is sertraline, fluoxetine, citalopram and
  paroxetine), which is also a judgement.
- **Combinations** (an antidepressant with an antipsychotic; olanzapine with fluoxetine; haloperidol with
  promethazine) are coded as one treatment whose compounds are the members; the loader reads a group's relief as the
  members' mean, which is not what a combination is.
- **Not in the CSV:** rows whose recommendation is not a compound (CBT for insomnia, ECT, image rehearsal therapy,
  reducing a dopamine agonist, "no medication"), and the single-source rows 13 and 16 to 22. Compounds with no
  identifier found (lumateperone, vortioxetine, solriamfetol, sodium oxybate, eszopiclone) are left out and named in
  the row's note where it matters.
- Quotations from VA/DoD PDFs have the table layout's cell text removed; the list in the MDD row is joined with
  semicolons, as its note says.

## 7. Not completed

- The APA schizophrenia guideline was not read (section 5.3); row 6 stays on one source.
- Second sources were not obtained for rows 13 and 16 to 22, nor for the ADHD side of row 11, the dementia side of row
  10 and the fatigue side of row 14.
- CANMAT 2023's table 3.6 (an image) and the bodies of the AASM, AAN, BAP dementia, BAP/NAPICU, WFSBP 2023, ACP, AAP and
  RANZCP documents were not read.
- NG97 1.5.15 is quoted only up to "people with"; the MDS review's clozapine rating was not extracted.
- No entry was added to `docs/references.bib`, and the licences of BAP 2016, the AASM documents and the VA/DoD
  guidelines are unverified.
- The page stating NICE's "offer" and "consider" convention, and the NICE UK Open Content Licence, were not read.
