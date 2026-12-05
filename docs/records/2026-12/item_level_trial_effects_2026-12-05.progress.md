# Progress log: item-level trial effects for test 3 of decision 9.162 (5 December 2026)

Fable pass (model reported by the session: Fable 5.2). Report: `item_level_trial_effects_2026-12-05.md` beside this
file. Saved pages: `docs/records/2026-12/item_level_trial_effects_2026-12-05/` where a page was read from the shell;
full texts read through the PubMed connector are named by PMCID here.

## Step 0 (repository reading)

- Read row 9.162 and the 5 December addition to 9.131 (`docs/open_decisions.md`), and
  `mechanistic_pathway_learning/models/derived_relief.py`: relief(construct, compound) = sum over modules of
  (how much the module induces the construct) x (how much the compound opposes the module); signed, per construct,
  per compound; no relief label trained.
- The constructs: the 24 rows of `docs/symptom_crosswalk.csv` (depressed_mood, anhedonia, anxiety,
  irritability_or_aggression, insomnia, somnolence_or_hypersomnia, fatigue, psychomotor_agitation,
  psychomotor_retardation, psychosis, cognitive_impairment, elevated_mood_or_mania, apathy, suicidality, self_injury,
  compulsive_behavior, disinhibition_or_impulsivity, hyperactivity, emotional_lability, increased_appetite,
  abnormal_dreams, decreased_libido, catatonia, parkinsonism). 20 are scored (preregistration line 607).
- Branch `treatment-diff-tests-2-3-2026-12-05` holds no commit beyond `main` at this step (head f7daf230): no schema yet.
- Next: PubMed searches for item-level analyses, by scale (HAM-D, MADRS, PANSS, YMRS, HAM-A).

## Step 1 (PubMed connector, two title/abstract searches, 5 December 2026)

Query A: (individual items OR single items OR item-level OR individual symptoms OR item-based) AND (Hamilton OR HDRS OR
MADRS) AND (patient-level OR pooled OR meta-analysis) AND placebo: 24 records. Query B: the same with PANSS / YMRS /
Young Mania / HAM-A / Hamilton Anxiety: 10 records. Abstracts read (PubMed records). Candidates found, each still to
be opened for where the item data sit:

- PMID 31521062, Lisinski et al. 2020 Neuropsychopharmacology (PMC6969189): duloxetine, 13 placebo-controlled trials,
  patient level, every HDRS-17 item; compared with 28 SSRI trials.
- PMID 39568633, 2024 eClinicalMedicine (PMC11576391): mirtazapine vs placebo / SSRIs / amitriptyline / other TCAs /
  venlafaxine, 32+5 Merck trials, n = 5974, MMRM on every HDRS-17 item.
- PMID 31303567, Hieronymus et al. 2019 Lancet Psychiatry: citalopram, paroxetine, sertraline (fluoxetine as active
  control), 28 trials, n = 8262; item-based by severity.
- PMID 34124858 (PMC8413740) lamotrigine, acute bipolar depression, 5 trials, n = 1072, HDRS and MADRS items.
- PMID 32677051 (PMC10072788) ketamine, 3 crossover studies, n = 68, MADRS items exploratory.
- PMID 32498707 (PMC7273646) Kappelmann et al. 2020: antidepressant medication vs psychotherapy, HAM-D item-level
  meta-analysis (9 trials) - the comparator is psychotherapy, medications pooled; not per compound.
- Sponsor post hoc item analyses (abstract only so far): levomilnacipran (27292817), desvenlafaxine (19752839),
  selegiline transdermal (18007565), vilazodone (24127687), adjunctive brexpiprazole (29055257), adjunctive
  aripiprazole (19656577), AXS-05 (43010217), duloxetine time course (16035056), escitalopram onset (17076970).
- Query B PMIDs 41369302, 23569381, 30470662, 25562205, 20166794, 23044285, 25056368: abstracts to read next.
Next: read query B abstracts; search by scale for PANSS, YMRS, HAM-A; then open full texts.

## Step 2 (PubMed connector, per-scale and per-group searches; titles read for ~150 records)

Searches: PANSS + item wording + pooled (15 records); YMRS + item wording (29); HAM-A + item wording (12); MADRS +
item wording + placebo (43); authors Hieronymus F / Lisinski A / Ostergaard SD + item wording (51). The connector's
metadata call returns at most 20 records a call; fetched in batches of 20.

Candidates to open (PMCID where PMC holds the full text):
- HAM-D, patient-level, academic re-analyses of sponsor data (Gothenburg group): PMID 25917369 Hieronymus 2016 Mol
  Psychiatry (PMC4804177); 27271860 dose mega-analysis (PMC4931602); 29155804 side effects, citalopram/paroxetine;
  29436321 suicidality item; 28859218 anxiety items; 33907188 side effects pooled (PMC8079707, with correction
  33963172); 36681669 network (PMC9867733); 35422023 cutoff; 32940342 variability.
- MADRS: 36073711 Hieronymus 2022 World Psychiatry (PMC9453909), SSRIs on MADRS items; 35441931 esketamine PHQ-9
  and MADRS items (PMC9166828); 24247740 vilazodone (PMC3901802); 24172160 levomilnacipran (PMC4235391);
  42344568 adjunctive lumateperone (PMC13289650); 41948533 adjunctive cariprazine (PMC13051242); 36640735
  lumateperone bipolar depression; 32942346 cariprazine bipolar depression; 23485111 olanzapine bipolar depression;
  22027845 quetiapine XR MDD pooled; 27139079 vortioxetine meta-analysis; 20581790 trazodone; 42550483 silexan.
- PANSS: 34453057 Hieronymus 2021 npj Schizophrenia (PMC8397783); 37286548 (PMC10247743); 41369302 lurasidone five
  domains and individual items (PMC13015809); 28981857 Hopkins 2018 transformed factors (PMC5890480); 30470662
  cariprazine domains; 18790605 aripiprazole domains; 21700430 iloperidone five-factor; 42728979 protocol
  (Open Research Europe).
- YMRS: 23569381 asenapine individual items (PMC3616130); 26419293 cariprazine pooled; 17391773 and 17376537
  quetiapine; 21823911 and 23044285 aripiprazole paediatric line items; 38657773 cariprazine irritability/hostility.
- HAM-A: thin under this wording (escitalopram 18084791; paroxetine 11411817; venlafaxine 11577788); a second
  search with "psychic" / "somatic" wording is next.
Next: searches for the analyses not found by item wording (symptom clusters; individual-participant data from
regulators); then full texts.

## Step 3 (more PubMed searches; first full texts through the PubMed connector's full-text tool)

Searches added: HAM-A + psychic + somatic + pooled (13 records: venlafaxine XR pooled 15022148; duloxetine 18478624,
29558528 (PMC5860757); quetiapine XR 22143997; vilazodone 27486544 (PMC4956429); pregabalin 27583543; benzodiazepines
vs antidepressants meta-analysis 38564872; silexan 36717399); symptom-specific + individual participant data (de Vries
2019 29952277 PMC7557872; Boschloo 2019 31059603 PMC6502416; 32247194); PANSS + participant-level (42456706 Lancet
Psychiatry 2026, six antipsychotic trials, symptom domains over time; 40023172 clozapine IPD; 25280429 lurasidone five
dimensions; 22161738 iloperidone pooled; 27842941 insight item, 14 trials). Also 32939019 Komulainen 2021 (paroxetine,
fluoxetine, imipramine, 8 GSK trials, HDRS-17 network; treatment dichotomised) and 32199509 TADS clusters (fluoxetine,
adolescents, CDRS-R, not one of the five scales).

Full texts read (PMC, via the connector):
- PMC11576391 (PMID 39568633; Hieronymus, Lisinski, Eriksson 2024, eClinicalMedicine 10.1016/j.eclinm.2024.102904).
  37 MSD mirtazapine trials, n = 5974. Comparisons, each on all 17 HDRS items at week 1 and week 6 by MMRM:
  mirtazapine vs placebo (n = 1578, 968 on mirtazapine); vs SSRIs pooled (fluoxetine, fluvoxamine, paroxetine,
  sertraline; n = 2731); vs venlafaxine (n = 391); vs amitriptyline (n = 1228); vs other TCAs (clomipramine, doxepin,
  imipramine; n = 427); indirect amitriptyline vs SSRIs / venlafaxine. ITEM DATA: figures 2 to 4 are radial bar charts
  of the item mean difference (axis to +/-0.4 points) with significance stars; no table of item values in the main
  text (supplement to check). Prose: mirtazapine beats placebo at week 6 on all items except suicidality, psychomotor
  retardation, sexual dysfunction (genital symptoms), weight loss, insight; SSRIs beat mirtazapine on depressed mood;
  mirtazapine beats SSRIs on the three insomnia items, somatic anxiety, gastrointestinal symptoms, weight loss.
  Data sharing statement, quoted: "Researchers can apply to obtain the data used in this publication by submitting a
  request through the EngageZone portal (Merck Sharp & Dohme)." Limitation stated: doses not considered.
- PMC8397783 (PMID 34453057; Hieronymus, Kolbaek, Correll, Ostergaard 2021, npj Schizophrenia
  10.1038/s41537-021-00168-x). 18 placebo-controlled trials through YODA, n = 6685 (4890 antipsychotic, 1795
  placebo): paliperidone ER (9 trials), paliperidone palmitate (5), risperidone (3), risperidone depot (1); active
  controls olanzapine, quetiapine, haloperidol. Table 4: ALL 30 PANSS ITEMS, pooled antipsychotic vs placebo, effect
  size with 95% CI, baseline and endpoint means. Range 0.11 (G7 motor retardation) to 0.40 (P2, P6). The item table is
  pooled over compounds, NOT per compound; per-compound numbers are PANSS-30 and PANSS-6 totals only (Table 2).
  "We requested patient-level data ... via the Yale Open Data Access (YODA) project".
- PMC9453909 (Hieronymus 2022 World Psychiatry, MADRS) and PMC6502416 (Boschloo 2019 World Psychiatry): PMC sends no
  full text through the connector; another route needed (Europe PMC, the publisher).
Next: Hieronymus 2016 and Lisinski 2020 (saved), Boschloo 2023 and de Vries 2019 (saved).

## Step 4 (full texts through the PubMed connector; working copies in the session scratchpad, to be copied to
`data/raw/public_pages/item_level_trial_effects_2026-12-05/` with SHA-256)

- PMC4804177 (PMID 25917369, Hieronymus et al. 2016 Mol Psychiatry 10.1038/mp.2015.53). Patient-level data requested
  from Lundbeck (citalopram), GSK (paroxetine), Pfizer (sertraline); Lilly could not supply fluoxetine; fluoxetine
  enters as active control in 3 comparisons. 32 comparisons. TABLE 3 (in the paper): pooled SSRI vs placebo effect
  size and p for each of the 17 HDRS items (no CI): depressed mood 0.40, guilt 0.26, suicide 0.22, insomnia
  early/middle/late 0.08/0.07/0.13, work 0.23, retardation 0.21, agitation 0.08, psychic anxiety 0.30, somatic
  anxiety 0.06, GI -0.02, general somatic 0.16, genital -0.01, hypochondriasis 0.12, weight loss -0.06, insight 0.07.
  Per compound and dose (Table 2): HDRS-17 sum and the depressed mood item only. So the item profile is for the SSRI
  class pooled, not per compound.
- PMC6969189 (PMID 31521062, Lisinski et al. 2020 Neuropsychopharmacology 10.1038/s41386-019-0523-4). Duloxetine, 13
  trials from Clinical Study Data Request (CSDR), remote SAS environment. TABLE 1 (in the paper): effect size and p
  for each of 17 HDRS items at weeks 1, 6, 8 (no CI). Week 6: depressed mood 0.46, suicide 0.22, insomnia
  0.06/0.03/0.18, work 0.30, retardation 0.29, agitation 0.11, GI 0.08, general somatic 0.25, genital 0.05,
  hypochondriasis 0.22, weight -0.03, insight 0.04 (guilt, psychic and somatic anxiety rows to copy from the table).
  Fig. 4 compares duloxetine with SSRIs item by item: no item differs (p for depressed mood 0.63). SECOND SOURCE for
  the SSRI sample: this paper's Fig. 4 legend gives citalopram 744, fluoxetine 754, paroxetine 2981, sertraline 1202,
  placebo 2581, the same counts as the abstract of Hieronymus 2019 (PMID 31303567) and Boschloo 2023 (PMC9867733).
- PMC9867733 (PMID 36681669, Boschloo et al. 2023 Transl Psychiatry). Same 28 SSRI trials, n = 8262 (7909 analysed);
  network of treatment and 17 HDRS items at weeks 1, 2, 3, 4, 6; SSRIs pooled; edge weights in figures (e.g. week 6
  depressed mood -0.17, psychic anxiety -0.12, genital problems +0.11 after trial adjustment). Not per compound.
- PMC7557872 (PMID 29952277, de Vries et al. 2019 BJPsych). CSDR data, 30 trials (duloxetine 15, paroxetine 13, two new
  entities; escitalopram, fluoxetine, venlafaxine as comparators), n = 10 365. Predicts response from early item
  improvement; reports no item-level treatment effects. Not usable for test 3 as published; shows the data exist.
- PMC8413740 (PMID 34124858, lamotrigine, acute bipolar depression, 5 GSK trials via clinicalstudydatarequest.com, n =
  1072). TABLES 2 and 3 (in the paper): every HAMD-17 and MADRS item, mean (SD) change for lamotrigine and placebo, z.
- PMC3901802 (PMID 24247740, vilazodone, 2 phase III trials pooled): 10 MADRS items, LS mean change in Fig. 1 (bar
  chart, significance stars); all 10 significant.
- PMC4235391 (PMID 24172160, levomilnacipran ER, one trial): MADRS and HAMD-17 single items as forest plots (Figs 1,
  2, LSMD with CI in the figure); prose: all MADRS items significant; HAMD items all but suicide, somatic anxiety,
  agitation, weight loss, insight.
- PMC3616130 (PMID 23569381, asenapine and olanzapine vs placebo, 2 trials, n = 960). TABLE 2 (in the paper): all 11
  YMRS items, baseline mean (SD), LS mean change (SE), p vs placebo, p asenapine vs olanzapine. Two compounds.
- PMC13289650 (PMID 42344568, adjunctive lumateperone 42 mg, one phase 3 trial, n = 481). TABLE 3 (in the paper): all
  10 MADRS items, LSMD with 95% CI, p and effect size.
- PMC13051242 (PMID 41948533, adjunctive cariprazine, one phase III trial): 10 MADRS items in Fig. 3 (bar chart).
- PMC13015809 (PMID 41369302, lurasidone, phase 3): Marder five factors in Table 2; the 30 PANSS items only as a
  significance heat map (Fig. 3).
- PMC5890480 (PMID 28981857, Hopkins et al. 2018): 5 lurasidone trials, n = 1710; transformed PANSS factors; effect
  sizes by factor in Fig. 3, not by item.
- PMC9166828 (PMID 35441931, esketamine nasal spray + oral antidepressant, TRANSFORM-2): MADRS and PHQ-9 items as odds
  ratios of improvement with CI, forest plots (Figs 2, 4).
- PMC10072788 (PMID 32677051, ketamine, 3 crossover studies, n = 68): MADRS item effect sizes at days 1 and 3 in Fig. 2.
- PMC4956429 (vilazodone GAD post hoc), PMC8079707 and PMC4931602 (Gothenburg side-effect and dose analyses): no
  item-by-compound table of treatment effects (figures by side-effect group; depressed mood by dose).
Next: abstracts for YMRS (cariprazine, quetiapine, aripiprazole), PANSS (cariprazine, aripiprazole, iloperidone,
Lancet Psychiatry 2026), HAM-A (venlafaxine, pregabalin, quetiapine, duloxetine, the 2024 meta-analysis), MADRS
(Hieronymus 2022, vortioxetine, quetiapine XR, brexpiprazole, aripiprazole).

## Step 5 (abstracts of sponsor post hoc analyses; licences; Hieronymus 2022 on the MADRS)

Abstracts read in the PubMed records (full texts not open in PMC, not read): quetiapine in mania, 4 trials, each of
11 YMRS items (17391773); aripiprazole in schizophrenia, 5 trials pooled, "all 30 individual PANSS items", 26 of 30
significant (18790605); cariprazine in mania, 3 trials, placebo 429 / cariprazine 608, all 11 YMRS items by MMRM
(26419293); cariprazine in schizophrenia, 3 trials, PANSS factors and single items (30470662); aripiprazole
paediatric mania line items, one trial, n = 296, effect size per item (21823911); lurasidone five PANSS factors, 5
trials, placebo 496 / lurasidone 1029, effect sizes 0.31 to 0.43 by factor (25280429); adjunctive aripiprazole, 2
trials, 373 vs 368, HAM-D items (19656577); adjunctive brexpiprazole, 2 trials, n = 1056, six MADRS items
(29055257); vortioxetine, 11 trials, placebo 1824 / vortioxetine 3304, MADRS single items a secondary outcome
(27139079); quetiapine XR in MDD, 2 trials (22027845) and in GAD, 3 trials, HAM-A psychic and somatic subscales
(22143997); venlafaxine XR in GAD, 5 trials, n = 1841, HAM-A psychic and somatic factors (15022148); meta-analysis
of 24 RCTs of benzodiazepines and antidepressants on HAM-A psychic vs somatic subscales (38564872); Lancet Psychiatry
2026 (42456706), six antipsychotic trials, n = 2079, five PANSS domains over time, "an existing repository".

Licences. PubMed connector's copyright tool (18 PMIDs) and, as second source, Europe PMC's REST search
(`www.ebi.ac.uk/europepmc/webservices/rest/search`, core records; saved 83725fdf82cd262d.txt, SHA-256
83725fdf82cd262d457bed05872501a275ee89419f33cd279153c2aba1c63205):
- 25917369 Hieronymus 2016: CC BY-NC-ND 4.0 (connector, from PMC). One source.
- 31521062 Lisinski 2020: CC BY 4.0 (connector, from PMC). One source.
- 39568633 eClinicalMedicine 2024: CC BY (Europe PMC); connector had none. One source.
- 34453057 npj Schizophrenia 2021: CC BY (Europe PMC). 36681669 Boschloo 2023: CC BY (Europe PMC).
- 34124858 lamotrigine: CC BY-NC-ND (Europe PMC). 23569381 asenapine: CC BY-NC (Europe PMC).
- 42344568 lumateperone and 41948533 cariprazine (Neuropsychiatr Dis Treat 2026): CC BY-NC (Europe PMC).
- 41369302 lurasidone: CC BY-NC-ND (Europe PMC). 35441931 esketamine: CC BY-NC (Europe PMC).
- 24247740 vilazodone and 24172160 levomilnacipran: CC BY-NC-ND 3.0 (connector). 28981857 Hopkins: CC BY-NC 4.0.
- 36073711 (World Psychiatry 2022) and 31059603 (World Psychiatry 2019): no licence in either source; "(c) World
  Psychiatric Association"; free to read in PMC. 32677051 ketamine: "a U.S. Government work ... in the public domain
  in the USA" (connector). 31303567 Lancet Psychiatry 2019: all rights reserved, Elsevier.
Each licence above is from one index's field, not read on the article page: to verify on the page before a table is
copied into the repository.

Europe PMC also types 36073711 as a "Letter": Hieronymus et al. 2022 World Psychiatry is a letter, so its peer review
is undetermined (the journal's letters; not stated on the page read). Under the rule of 2 December 2026 it is kept
and never cited alone.

PMC9453909 read from the shell (`pmc.ncbi.nlm.nih.gov/articles/PMC9453909/`, robots permitted, saved
1e8d5db6ac001e2b.html, SHA-256 1e8d5db6ac001e2b5320b695d6b86e1ffc9ffeef4cb494b5d2171f7f9833e0ab) after the connector
sent no text and Europe PMC's fullTextXML answered 500 twice (transient, not a refusal). The publisher's page
(onlinelibrary.wiley.com) answered 403: a refusal, respected. Content: 12 placebo-controlled SSRI trials, n = 4243,
SSRIs pooled, every MADRS item by mixed model, week 6 endpoint. In the text: apparent sadness 0.38, reported sadness
0.38, inability to feel 0.32, inner tension within 0.35-0.38 as written ("similar to those noted for inner tension
and the two sadness items (0.35-0.38)"), concentration 0.23, reduced sleep 0.09 (week 1: -0.05), reduced appetite
0.08; MADRS total 0.37, MADRS-6 0.40. The full item table is in the supplement at OSF
(https://osf.io/9527c/?view_only=2167a99597cd4bdc965ffeadda63bc47), not read. Its references name two older
item-level sources: Faries et al. 2000 J Psychiatr Res 34:3-10 and Mallinckrodt et al. 2007 Psychopharmacol Bull
40:101-14 (to look up).
Next: the data platforms (Vivli, YODA, CSDR, NIMH Data Archive, MSD) and ClinicalTrials.gov's posted results.

## Step 6 (platforms, registry, older sources; the record written)

- clinicalstudydatarequest.com/Help/News.aspx read from the shell (saved 11b265da71614a14.html, SHA-256
  11b265da71614a14bf2eec9f858a8e95fa364412fbad3532c447a871e7c599e6): CSDR "at no cost", "17 sponsors and study
  funders", secure workspace (item dated 16 March 2020). vivli.org/about/overview/ read (saved b3fdc2fea89a497a.html,
  SHA-256 b3fdc2fea89a497ad02ca1496794e0a0f9716dbd9eec7860d54bcf9ca93379ce). yoda.yale.edu/how-to-request-data/
  answered 404 (a guessed address; YODA's procedure page not read). Web search (two queries) did not settle whether
  GSK and Lilly studies are now requested through Vivli or CSDR.
- ClinicalTrials.gov through the connector: Essie query on secondary outcome measures for per-item wording crossed
  with the scale names, results posted, interventional: 28 trials. NCT00296517 (bupropion SR, GSK) checked: registers
  "Change From Baseline in Each Item of the Hamilton Depression Scale (HAM-D 17 Items) Score at Weeks 8 and 12", has
  results. Result values not read (the connector returns the protocol record only).
- PubMed records read for Faries et al. 2000 (PMID 10696827: fluoxetine, 8 studies, over 1600 patients; tricyclics, 4
  studies, over 1200; "Effect sizes from each individual HAMD item will also be presented"), Mallinckrodt et al. 2007
  (PMID 17514189: 11 trials, 22 arms, HAMD subscales; no item table by the abstract), Stone et al. 2022 BMJ (PMID
  35918097: FDA participant-level data, 232 trials, 73 388 participants, HAMD-17 equivalents, totals), Chekroud et al.
  2017 (PMID 28241180: symptom clusters, STAR*D, CO-MED, 7 duloxetine trials).
- Author lists of the 20 main sources confirmed against their PubMed records before naming them in the record.
- `configs/centrally_acting_drugs.csv`: 33 of 37 compound names checked occur by name (not escitalopram,
  levomilnacipran, vortioxetine, selegiline). A name match only.
- Branch treatment-diff-tests-2-3-2026-12-05 re-read before writing the tables: head f7daf230, no schema. No CSV.
- Saved copies: `data/raw/public_pages/item_level_trial_effects_2026-12-05/` in this worktree (ignored by the
  repository's ignore rule for data/raw/): the three shell pages and their sidecars, the Europe PMC licence response
  (83725fdf82cd262d.txt), and `pubmed_connector_full_texts/` with 17 full texts as the connector returned them
  (first 16 hex digits of each SHA-256: PMC10072788 b051509f1c1b6f69, PMC13015809 5cc0cd6ca753631f, PMC13051242
  c9a599c5f50a6af5, PMC13289650 03fc337eedbb0a56, PMC3616130 3b372934c5dcb7e2, PMC3901802 8a8ad6f258bd5aa0,
  PMC4235391 2dfcd4ec80c65bff, PMC4804177 21221d16686a9285, PMC4931602 475b127af0939203, PMC4956429
  a2c30eb761bc9ab7, PMC5890480 9e460a4e94231801, PMC6969189 ce42b30683b1a36c, PMC7557872 a723f5653ba7e17e,
  PMC8079707 aeb6917572dc6cd8, PMC8413740 fd9fa07372b9b69b, PMC9166828 67943da9424cbb63, PMC9867733
  a1005cc86fafe8b7). PMC11576391 and PMC8397783 came back inline and are not saved; fetch again by PMCID.
- The record `item_level_trial_effects_2026-12-05.md` is complete: tables per scale (sections 2 to 6), the item to
  construct mapping (7), the feasibility verdict (8), peer review, licences and second sources (9), what was not
  completed (10), an appendix of the item values read.

## State at the end of the pass

Done. Open for a later pass, in the order of expected yield: (1) read ClinicalTrials.gov's posted per-item results
for the 28 trials; (2) open the OSF supplement of Hieronymus 2022 and the supplement of the 2024 mirtazapine paper;
(3) the subscription full texts (aripiprazole, cariprazine, quetiapine, vortioxetine, Faries 2000); (4) read each
licence sentence on its article page; (5) read the HAM-A item list in a source.
