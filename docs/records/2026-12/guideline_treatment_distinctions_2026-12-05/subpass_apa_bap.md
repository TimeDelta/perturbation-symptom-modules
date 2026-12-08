# Sub-pass: APA schizophrenia guideline and BAP bipolar guideline, verbatim quotations

Date: 5 December 2026. Model: Fable 5.2 (claude-fable-5-2). Route: the PubMed connector's full-text tool
(`mcp__PubMed__get_full_text_article`), one article per call. Not read from pmc.ncbi.nlm.nih.gov or
psychiatryonline.org pages (both refused automated reading today; the refusal is respected).

## Progress log

- Step 1 (started): file created before any source was read. Next: request PMC7725162 through the connector.
- Step 2 (done): PMC7725162 requested through the connector, one call. **The connector could not serve it**: the
  full text came back empty. Stopped on this article as briefed; no other route tried. Details in "Article 1" below.
  Next: request PMC4922419 through the connector.

## Article 1: PMC7725162 (Keepers et al. 2020) - NOT SERVED, nothing extracted

- Identifiers returned by the connector: PMCID PMC7725162, PMID 33343262, DOI 10.1176/appi.focus.18402
  (https://doi.org/10.1176/appi.focus.18402). Source: PubMed / PubMed Central, via the connector.
- Title returned: "The American Psychiatric Association Practice Guideline for the Treatment of Patients With
  Schizophrenia".
- `full_text` returned: empty string.
- Connector's message, verbatim: "PMC sent no full text for PMC7725162, so full_text is empty in each case. Some
  publishers do not let PMC give out their full text as XML. Titles are still returned, and abstracts where PMC has
  them."
- The only article text received is the abstract field, verbatim: "(Reprinted with permission from The American
  Journal of Psychiatry 2020; 177:868–872)". This is the one sentence bearing on item (g); it is a reprint-permission
  line, not a licence statement, and no copyright or licence sentence was received.
- Items (a) to (f): **not found** - no guideline text was received, so no statement, number or rating is quoted here.
  Nothing was reconstructed from memory.
- Item (g): only the reprint line above; copyright/licence sentence **not found** (not received).
- No text addressed to an AI assistant in the article fields. (The connector's own response carries an attribution
  notice asking that PubMed be named and the DOI linked; that is done above.)

## Article 2: PMC4922419 (Goodwin et al. 2016) - SERVED, full text received

- Step 3 (done): PMC4922419 requested through the connector, one call. Served. Source: PubMed / PubMed Central.
- Identifiers returned: PMCID PMC4922419, PMID 26979387, DOI 10.1177/0269881116636545
  (https://doi.org/10.1177/0269881116636545).
- Title returned: "Evidence-based guidelines for treating bipolar disorder: revised third edition Recommendations
  from the British Association for Psychopharmacology".
- What was received: `full_text` of 290,182 characters (1,700 lines) plus an abstract of 1,298 characters. The
  response has only the fields abstract, doi, full_text, identifiers, title: **no front-matter fields (authors,
  copyright, licence, permissions) and no reference list were served**.
- Saved copies (session scratch, not in the repository; a restarted pass may need to request the article again):
  - connector response (JSON):
    `/root/.claude/projects/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/tool-results/mcp-PubMed-get_full_text_article-1796484028910-kvvf8m.txt`,
    SHA-256 `030ad2cc4facd80af50c7da8478f9ee104982d8935b428c7c14c3c174c621e00`
  - `full_text` field written out as lines:
    `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/bap_full.txt`,
    SHA-256 `fe6afcc848600de2f218341790c80464dec2582dad14002a80974acd0ec9f25e`
- **How much was read.** Not every line. Read in full: lines 1-56 (Introduction to Nomenclature), 117-130, 167-178,
  243-472 (the whole of Part 1 "Treatment of Different Phases of Bipolar Illness", sections 1 to 6), 647-653, 791-795,
  963-990, 1003, 1053-1060, 1071-1104, 1147-1162, 1215-1226, 1245-1294, 1393-1398, 1581-1700 (tables). The rest was
  searched by pattern (every sentence containing "psychotic"/"psychosis"; every sentence joining "lithium" and
  "suicid"; "copyright", "creative commons", "open access", "permission", "licen"). A statement elsewhere in the text
  that these searches did not match is not captured here.
- Line numbers below are lines of `bap_full.txt`. "Part 1" is the guideline's recommendations ("Part 1. Guidelines",
  line 117); "Part 2" is its consensus points and evidence review. Characters are as served (curly quotes, "‥").
- No text addressed to an AI assistant was seen in what was read.

### Notation the guideline uses (needed to read the grades below) - item (e)

The guideline attaches three different marks, and they are not one scale:

1. **Evidence categories I-IV, for statements** (Table 1, lines 1587-1593). Caption, verbatim: "Table 1 Traditional
   evidence categories. Randomized Controlled Trials (RCTs) must have an appropriate control treatment arm; for
   primary efficacy this should include a placebo condition although for psychological treatments this may not be
   met. BAP: British Association for Psychopharmacology." Rows, verbatim (columns: Evidence categories | Treatment
   studies | Observational studies):
   - "I" | "Meta-analysis of RCTs, at least one large, good quality, RCT or replicated, smaller RCTs" | "Large
     representative population samples"
   - "II" | "Small, non-replicated RCTs, at least one controlled study without randomization or evidence from at
     least one other type of quasi-experimental study" | "Small, well designed but not necessarily representative
     samples"
   - "III" | "Non-experimental descriptive studies, such as uncontrolled, comparative, correlation and case-control
     studies" | "Non-representative surveys, case reports"
   - "IV" | "Expert committee reports or opinions and/or clinical experience of BAP expert group." | (empty)

   Where it applies (line 121, Part 1): "Along with grading of specific recommendations for a strategy or individual
   treatment, the guideline includes statements, the implications of which should also influence practice. The
   strength of the evidence is rated as in Table 1 (and may relate to RCTs or observational findings)."
   Background (line 15): "Evidence categories (I to IV) traditionally imply a hierarchy from the best evidence, based
   on high quality randomized trials, to the weakest, based on opinion/clinical impression (Shekelle et al., 1999).
   This approach explicitly downgrades non-experimental descriptive studies of treatment effects in favour of any RCT;
   in so doing, it confounds design with quality."

2. **Grades of recommendation, shown as stars** (Table 2, lines 1595-1601). Caption, verbatim: "Table 2 Grades of
   recommendation and their relationship with supporting levels of evidence". Rows, verbatim (columns: Grade of
   recommendation | Underlying methodology | Symbol):
   - "High" | "RCTs or double upgraded observational studies" | "****"
   - "Moderate" | "Downgraded RCTs or upgraded observational studies" | "***"
   - "Low" | "Double downgraded RCTs or observational studies" | "**"
   - "Very low" | "Triple downgraded RCTs or downgraded observational studies or case series/reports" | "*"

   Section "Strengths of Recommendation" (line 37), verbatim: "Grade of recommendations are shown in Table 2. This
   approach allows for judgement to be made that downgrades some evidence (e.g. results, even if consistent, from
   small clinical trials, where bias is highly likely), and upgrades other findings (e.g. from observational studies
   in large samples with strong quasi-experimental designs). Where evidence is sparse, it has been necessary to
   extrapolate from relevant evidence where it is available. Weaker levels of recommendation may cover key areas of
   practice. Recommendations will be starred as in Table 2."
   On GRADE (line 19): "Even though we could not adopt the detailed methodology recommended for its full
   implementation, as a bottom up procedure, we followed the spirit of the GRADE approach, top down, to justify the
   quality standard of recommendations in our different treatment sections."

3. **Standards of care, marked (S)** (line 21), verbatim: "Finally we have made many recommendations for standards of
   care. Standards are intended to apply rigidly. Many standards are driven by ethical or clinical consensus rather
   than formal evidence. Where standards are evidence-based, confidence and consensus must be very high, requiring
   that standards be adhered to most of the time. We have phrased such recommendations without qualification and
   marked (S), so ‘Clinicians should …… (S)’."
   First use of the abbreviations (line 129): "Clinicians should make accurate diagnoses of hypomania, mania and
   depression (Standard of Care, (S)). Individual episodes may display mixed features of the opposite pole (Category
   I evidence, (I))."

Also on the wording "consider" (line 5): "Such recommendations may be expected to apply about 70% of the time so we
have used expressions like “Clinicians should consider…‥” in the text."

**Not found:** a category called "strength of recommendation A/B/C/D" as in the earlier editions; this edition prints
stars (Table 2), I-IV (Table 1) and (S). One statement in Part 2 carries "Ib" (line 793, quoted under (d)); Table 1
as served defines no "Ib".

### Summary table of the guideline (Table 3, lines 1603-1616) - bears on (a), (b), (d)

Caption, verbatim: "Table 3 Treatment of different phases of bipolar illness: summary and grade. NMA: Network
meta-analysis". Rows for medication, verbatim (columns: Phase of illness | Modality and Format | Underlying
methodology | Recommended Treatments | GRADE; the table was served as tab-separated text, continuation rows have empty
leading cells):
- "Manic episode" | "Medication: hierarchy of effective treatments" | "Coherent plausible NMA; RCTs" | "Dopamine
  antagonists, valproate, lithium" | "****"
- "Depressive episode" | "Medication: choice of alternative treatments (NMA not likely to be stable)" | "Downgraded
  RCTs (risk of unblinding)" | "Quetiapine" | "***"
- (continuation) | "Downgraded RCTs (small size)" | "Olanzapine, Olanzapine plus fluoxetine Antidepressants" | "***"
- (continuation) | "RCTs" | "Lurasidone Lamotrigine as combination" | "****"
- "Long term" | "Medication: hierarchy of effective treatments (NMA supportive not decisive)" | "RCTs; double
  upgraded observational studies" | "Lithium (Mania, depression, suicide)" | "****"
- (continuation) | "Downgraded RCTs; double upgraded observational studies" | "Dopamine antagonists and partial
  agonists,, valproate (mainly mania)" | "****"
- (continuation) | "RCTs; double upgraded observational studies" | "Lamotrigine (depression)" | "****"

Note on the served text: in the third and fourth rows the cell contents run together without punctuation
("fluoxetine Antidepressants", "Lurasidone Lamotrigine as combination"); copied as served, line breaks inside the
cell were evidently lost.

### (a) First-line medication of an acute manic episode

Part 1, "Treatment of Different Phases of Bipolar Illness", "1 Acute Manic Episodes", "Choice of an initial
treatment" (lines 251-305).

- Line 255: "Most patients with mania will require short-term treatment with medicine(s) in an appropriate clinical
  setting (I). The evidence from network meta-analysis of many RCTs is coherent and supports efficacy of a range of
  different medicines (I)."
- Heading (line 259): "a) For patients not already taking long-term treatment for bipolar disorder". Line 261,
  whole paragraph: "For severe manic episodes, consider oral administration of a dopamine antagonist when seeking
  rapid anti-manic effect (****). Systematic comparison of data from clinical trials suggests that haloperidol,
  olanzapine, risperidone and quetiapine are particularly effective in short-term reduction of symptoms. Valproate is
  an alternative treatment with less risk of adverse motor reactions but should not be used for women of child
  bearing potential because of its unacceptable risk to the foetus of teratogenesis and impaired intellectual
  development. Aripiprazole, other dopamine antagonists and partial agonists, carbamazepine and lithium are also
  options."
  (Only the first sentence carries a grade; valproate and lithium are named in the ungraded sentences that follow.
  The grade for "Dopamine antagonists, valproate, lithium" together is the Table 3 row above, "****".)
- Line 265: "For less ill, non-psychotic manic patients or for hypomania, treatment can be extrapolated from practice
  in mania (IV)."
- Line 267: "To promote sleep for agitated overactive patients in the short term, consider adjunctive treatment with
  GABA modulating drugs (***)."
- Line 271: "Antidepressant drugs (i.e. drugs approved for the treatment of unipolar depression) should usually be
  tapered and discontinued in a manic episode (**)."
- Heading (line 275): "b) For patients who suffer a manic episode while taking long-term treatment". Line 281: "If
  the patient is taking lithium, consider adding a dopamine antagonist or partial agonist, or valproate, as in a)
  above (****)."
- Heading (line 285): "c) If symptoms are inadequately controlled with optimized doses of the first-line medicine
  and/or mania is very severe, add another medicine". Line 287: "Consider the combination of lithium or valproate
  with a dopamine antagonist/partial agonist (****)." Line 289: "Consider clozapine in more refractory illness (**)."
  Line 291: "Electroconvulsive therapy (ECT) may be considered for patients whose mania is particularly severe or
  treatment-resistant, those who express a preference for ECT and patients with severe mania during pregnancy (***)."
- Part 2, "1 Acute Manic Episodes and DSM-IV mixed states" (line 973): "Treatment choice should be dictated by the
  clinical context and, whenever possible, by patient preference and experience (S). However, systematic comparison
  of the performance of drugs for mania suggests that haloperidol, olanzapine, risperidone and quetiapine have the
  highest efficacy." Line 977: "When combined with lithium or valproate, a number of dopamine antagonists/partial
  agonists have been shown to be superior to lithium or valproate alone (I)."

### (b) Acute bipolar depression; antidepressants

Part 1, "2 Acute Depressive episode" (lines 307-355).

- Line 309: "The evidence from network meta-analysis of available RCTs supports the efficacy of a limited range of
  individual medicines with different pharmacology and different weights of evidence. In particular, there is
  uncertainty (and difference of opinion) over the option of choosing antidepressants (i.e. drugs shown to be
  effective in major depressive episodes with a unipolar course) (IV)."
- Line 311: "Most of the evidence concerns patients with a bipolar I illness course; however, extrapolation to
  bipolar II disorder appears logical (IV)."
- Heading (line 313): "a) For patients not already taking long-term treatment for bipolar disorder".
  - Line 315: "Consider quetiapine, lurasidone or olanzapine (***). Dopamine antagonists have the inherent advantage
    of being anti-manic treatments (I)."
  - Line 317, whole paragraph: "Antidepressants (meaning drugs for a major depressive episode in a unipolar illness
    course) have not been adequately studied in bipolar disorder. Only the combination of fluoxetine with olanzapine
    has support as a specific treatment (***). The common use of other antidepressants in patients with bipolar
    disorder is an extrapolation from effects established in a unipolar illness course. When considered, they should
    be co-prescribed with a drug for mania (e.g. dopamine antagonists, lithium, valproate) in patients with a history
    of mania (S)."
  - Line 319: "Consider initial treatment with lamotrigine, with the necessary incremental dosing schedule, usually
    as an addition to agents preventing recurrence of mania (****)."
  - Line 323: "When depressive symptoms are less severe, and despite limited evidence, lithium may be considered,
    especially as a prelude to long-term treatment (**)."
- Heading (line 333): "c) Choice of drug for a depressive episode".
  - Line 335: "Treatment preference cannot be securely based on the current database of RCTs (IV)."
  - Line 337: "There is a risk of a switch to mania or mood instability during treatment for depression (I). While
    this will often reflect the natural history of the disorder, it may be increased by monotherapy with
    antidepressants. The dual action monoamine re-uptake inhibitors (venlafaxine, duloxetine, amitriptyline and
    imipramine)(II)) carry a greater risk of precipitating a switch to mania than single action drugs (especially
    selective serotonin reuptake inhibitors) (II)."
  - Line 339: "Antidepressant drugs appear unlikely to induce mania when used in combination with a drug for mania
    (I)."
  - Line 341: "In bipolar II disorder, if an antidepressant is prescribed as monotherapy, any increase in dose should
    be gradual and there should be vigilance for and early management of any adverse reactions such as hypomania,
    mixed states or agitation (IV)."
- Heading (line 353): "e) Treatment of resistant depression". Line 355 (part): "Adequate anti-manic cover with
  lithium, valproate or a dopamine antagonist/partial agonist will be necessary (S)."
- Part 2, "2 Short-term treatment of Depressive episodes" (lines 1077-1085):
  - "Quetiapine has the most convincing short-term efficacy and relapse prevention profile for bipolar depression
    (I). Olanzapine (in combination with fluoxetine and to a lesser extent as monotherapy) and lurasidone also have
    data supporting acute efficacy."
  - "Antidepressant drugs approved for unipolar depression may be effective for treating depression in bipolar
    disorder but the evidence base is very poor. The case is based primarily on extrapolation. They require
    co-prescription of another agent that will reduce the risk of mania (lithium, valproate or dopamine
    antagonist/partial agonist drug) in bipolar I disorder (I)."
  - "Lamotrigine has evidence for acute efficacy and relapse prevention (I)."
  - "The risk of a switch to mania is greater for tricyclic antidepressants or other dual action medications, such as
    venlafaxine, than with SSRIs (II)."
  - "While they are unlikely to provoke a manic switch, lithium, valproate, and carbamazepine have poor evidence for
    acute efficacy in bipolar depression."
- Part 2, evidence text (line 1245): "The group noted that quetiapine has an unusual weight of evidence to support its
  use in adults with bipolar depression and may have a unique combination of pharmacological actions which account for
  this. It therefore merits first line status. Olanzapine, and lurasidone, may also be considered as options, though
  neither is currently licensed in Europe to treat bipolar depression."
- Part 2 (line 1251): "Dopamine antagonists should not be regarded as potential options for the treatment of bipolar
  depression in the absence of appropriate trials."
- Table 6, "Comparison with NICE guidelines: bipolar depression", BAP column (lines 1686-1688): "Consider quetiapine,
  lurasidone or olanzapine monotherapy"; "Consider initial treatment with lamotrigine, … usually as an addition to
  agents preventing recurrence of mania"; "Consider the use of an antidepressant with an antimanic drug in bipolar I
  patients".

### (c) Psychotic symptoms in mania or bipolar depression; mixed features

**Psychotic symptoms - no medication recommendation specific to psychotic mania or psychotic bipolar depression was
found.** Every sentence containing "psychotic" or "psychosis" was listed; those that bear on treatment are:
- Part 1, mania (line 265): "For less ill, non-psychotic manic patients or for hypomania, treatment can be
  extrapolated from practice in mania (IV)."
- Part 1, depression (line 321): "Consider ECT for patients with high suicidal risk, treatment resistance, psychosis,
  severe depression during pregnancy or life-threatening inanition (***)."
- Part 1, key uncertainties (line 549): "Severity of mania, presence of psychotic features and mixed features may all
  influence outcome but are poorly characterised in relation to treatment response."
- Part 2, diagnosis (line 605, three sentences that are not adjacent in the paragraph): "Psychotic mania is usually
  regarded as reflecting severity rather than a subtype." [...] "Thus, psychotic symptoms wax and wane within
  individual subjects and are not invariably present from one episode to another." [...] "As a rule, psychotic
  symptoms in mania are mood congruent and represent an extension of grandiose interpretations, paranoid ideation or
  heightened awareness."
- Part 2, mania evidence (line 991, one sentence): "In its more severe form, mania is almost invariably treated with
  dopamine receptor antagonists/partial agonists and patients with psychotic mania were among the first patients
  treated successfully with chlorpromazine."
- Part 2, long-term treatment (line 1355, one sentence; long term, not acute): "Dopamine antagonists/partial agonists
  may be appropriate for the long-term management of bipolar patients especially where non-mood congruent psychotic
  features are prominent."
- Part 2, mania evidence (line 1003, whole line): "Clozapine may also be considered by extrapolation from its likely
  superiority in treating psychosis (Leucht et al., 2013) and limited observational data in treatment resistant mania
  (Green et al., 2000; Li et al., 2015)."

**Mixed features:**
- Part 1, mania, heading (line 293): "d) The presence of mixed features in a manic or hypomanic episode". Line 295,
  whole paragraph: "DSM-5 encourages the identification of mixed features rather than a ‘mixed episode’ (as in
  DSM-IV). The implications for treatment are uncertain. Existing data from secondary analysis of trials for mixed
  episodes, suggest that treatment as for mania is appropriate (I)."
- Part 2, "Short-term treatments of mixed states" (lines 1055-1059): "Most treatment recommendations for mixed states
  (DSM-IV-TR) have resulted from sub-group or secondary analysis of data from trials in mania. Pooled data from acute
  efficacy trials of dopamine antagonists/partial agonists have not suggested important differences in sub-group
  effects (Baldessarini et al., 2003). With the accumulation of new data fom acute (3–6 week) studies of dopamine
  antagonists (asenapine, olanzapine, paliperidone-ER, risperidone, and ziprasidone) and aripiprazole, either as
  monotherapy or as adjunctive therapy, versus placebo, meta-analysis has confirmed efficacy in treating acute mixed
  episodes with predominant manic symptoms (Muralidharan et al., 2013). Their efficacy in treating depressed episodes
  with mixed features remains unclear." ("fom" is as served.) Then: "The demise of the mixed state diagnosis in
  favour of the extended specifier description will have implications for future trials, but as yet little has emerged
  that is of relevance to choice of treatment." Then: "There is no indication to either start or continue treatment
  with an antidepressant in a mixed state (IV)."
- Part 2, mania consensus points (line 981): "ECT is an important treatment option in cases of delirious mania, since
  this may be a medical emergency, and in treatment of resistant mixed states."
- Part 2, "The mixed features specifier" (line 653): "For the moment, we do not know whether a more precise
  categorization of episodes in this way will influence indications for treatment."
- Part 2, switch risk (line 1225, one sentence): "The International Society for Bipolar Disorders (ISBD) consensus on
  the use of antidepressants in bipolar patients highlighted the clinical consensus discouraging their use in patients
  with rapid cycling, depressive episodes with mixed features and as monotherapy (Pacchiarotti et al., 2013)."
- Part 1, long-term (line 393, first sentence): "Lithium monotherapy is effective against both manic, depressive and
  mixed relapse (I), has better evidence for prevention of new episodes than other agents (I) and a more substantial
  evidence base documenting the risks of prolonged exposure (I)."

### (d) Lithium and suicide risk

- Part 1, "3 Long-term treatment", "c) Choice of long-term medicines" (line 391): "Consider lithium as initial
  monotherapy (****)." Line 393, second sentence: "Lithium is associated with a reduced risk of suicide in patients
  with bipolar disorder in RCTs and in both self harm and suicide in observational studies (I)."
- Part 2, "3 Long-term treatment", consensus point (line 1263): "Lithium reduces the risk of suicide (I)."
- Table 3, long-term row (line 1612): "Lithium (Mania, depression, suicide)" with GRADE "****" (full row above).
- Part 2, "The potential for the prevention of suicide and violent offending" (line 793), consecutive sentences:
  "Furthermore lithium may have particular efficacy. This conclusion is again based largely on naturalistic comparison
  of patient cohorts on and off lithium, but the findings from different centres are consistent and the treatment
  effect is very large (I, (Tondo et al., 2001; Toffol et al., 2015)). One short-term RCT also found suicides and
  attempted suicides to be associated with carbamazepine and not lithium treatment (Ib, (Thies-Flechtner et al.,
  1996)). Indeed, meta-analysis of all the randomized controlled data for lithium suggests an important effect on
  suicide in studies which are individually inconclusive because of inadequate power (I, (Cipriani et al., 2013a)). An
  emerging study of a large Swedish data base which allows within subject comparisons on and off treatment in a
  so-called quasi-experimental design, has confirmed lithium’s effect in reducing suicide attempts by 30%; the same
  effect was not seen with valproate (Song et al.). Both lithium and valproate treatment were associated with 90%
  reduction in completed suicide."
- Part 2 (line 1291, one sentence): "To underline this point, about 40% of bipolar patients who commit suicide are not
  receiving long-term lithium or valproate (Clements et al., 2013)."
- For contrast, on suicide in acute depression the Part 1 recommendation names ECT, not lithium (line 321, quoted
  under (c)); and Part 2 "Suicide" (line 1395) says: "As a rule, suicide is associated with depression, and risk
  assessment should always be emphasized during acute episodes of depression in bipolar patients."

### (f) Copyright / licence sentence - NOT FOUND

**Not found.** The text served holds no copyright line, no licence statement and no permissions sentence: a search
of the full text for "copyright", "creative commons", "open access", "reprints", "©", "CC BY" and "permission"
matched nothing, and the connector returned no front-matter field. The only matches for "licen" are about marketing
authorizations of medicines (for example line 245: "Prescribers should be aware of the limitations imposed by
licences for different medicines and potential safety concerns documented in product descriptions (S)."), which is
not a licence of the article. So the article's licence is **unverified by this pass**; routes tried: the connector's
full text and abstract only (the PMC and publisher pages were excluded by the brief). Not tried here:
`mcp__PubMed__get_copyright_status`, Crossref, Europe PMC, OpenAlex - outside this sub-pass's brief.

## Summary of what was not found

- Article 1 (PMC7725162): everything, items (a)-(g); the connector served no full text. Only the reprint line in the
  abstract field was received.
- Article 2 (PMC4922419): (f) no copyright/licence sentence in the served text; (c) no medication recommendation
  specific to psychotic mania or psychotic bipolar depression (only the sentences listed); (e) no A-D "strength of
  recommendation" scale - the edition prints stars, I-IV and (S); "Ib" is used once and is not defined in Table 1 as
  served.
- Step 4 (done): this record completed. Nothing further pending in this sub-pass.
