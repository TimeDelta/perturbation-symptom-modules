# Research gaps, lens "nosology": psychiatric classification and what a mechanism-anchored, symptom-level scheme would need

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). The nosology lens of the research-gaps pass of 6 December 2026. Model:
> Fable 5.2 (`claude-fable-5-2`) throughout, as its transcript shows; finished. Checked independently on Fable (log
> `research_gaps_2026-12-06_lens_nosology.check.progress.md`, verdicts in
> `research_gaps_2026-12-06/verify_verdicts_from_workflow_result.json`): 8 of its 9 gaps upheld, gap 2 not upheld as
> worded. The synthesis (`research_gaps_2026-12-06.md`) carries the verifier's corrections; this file is the lens as
> written. The filing note of `research_gaps_2026-12-06.md` gives the models of the whole pass, its checks and where
> each scratch path named here is filed.

Fable research pass of 6 December 2026 (model claude-fable-5-2). Written section by section; see lens_nosology.progress.md beside this file.

## 0. How to read this report

- Sources were found through the PubMed connector and the Consensus search tool, and read through the PubMed connector's full-text tool (PMC) where PMC serves the text. Saved copies are in `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/gaps/pages_nosology/`. A file named `PMC<number>.txt` is a full text; `inline_fulltext_quotes.txt` holds the quotes of four full texts the tool returned without saving; `pubmed_meta_batch1.json` to `batch10.json` hold PubMed records with abstracts; `consensus_*.txt` hold Consensus result lists.
- Each source is marked [full text], [passages] (full text retrieved and saved, the sections named were read, not every page) or [abstract].
- "Stated" means a peer-reviewed source says in its own words that the point is open; the quote is given. "Inference" marks my own reading.
- Two sources are editorials or short forum pieces whose peer review I could not determine (Maj 2018, Epskamp and Isvoranu 2022, both World Psychiatry). Under the rule for sources of undetermined review they are never cited alone here.
- Not read in full, though wanted: Kotov et al. 2022 (Psychol Med; not in PMC), Stein et al. 2022 and Fusar-Poli et al. 2019 (World Psychiatry; PMC sends no text for them and Europe PMC answered 500, 503 and a timeout on 6 December 2026, which are transient answers and not refusals). Their abstracts are used and marked.
- Decision 9.162's own passes on guideline distinctions and item-level trial effects were not repeated; gaps 3 and 4 touch them only to say what the nosology literature states is open.

## 1. Summary: the gaps in order of fit to this project

| # | Gap in one line | Kind | Stated or inferred | Filled 2024 to 2026? | Fit |
|---|---|---|---|---|---|
| 1 | No classification puts the molecular action of compounds and their symptom-level clinical effects in one shared representation | clinical and technical | stated | no; partial work on the pharmacology side only | high |
| 3 | No alternative nosology has been shown to separate patients by which treatment helps them | clinical | stated | one imaging study in part; otherwise no | high in topic, indirect in evidence |
| 4 | Which compound or mechanism acts on which individual symptom is known for few classes, and nobody predicts it from mechanism | clinical and technical | stated (first half), inference (second half) | first half in part | high, limited by the published data |
| 7 | Data-defined classes are seldom checked for both reproducibility and usefulness, and almost never against a known answer | technical | stated | criteria proposed in 2026, practice unchanged | high as a methods contribution |
| 2 | The dimensional systems group symptoms by co-occurrence and say nothing about mechanism | clinical | stated | at the level of broad spectra and disorders, not symptoms | medium to high |
| 5 | One syndrome from many mechanisms and one mechanism giving many syndromes are named as the obstacle, and no classification represents them | clinical and technical | stated | common-variant level only | medium |
| 6 | For rare genetic disorders the effect on symptom-level traits, and the path from gene to presentation, are unclear | clinical | stated | not found filled (searched lightly) | medium |
| 8 | Symptom networks lack an account of what underlies the links between symptoms | clinical | stated | one disorder-specific model | low |
| 9 | A new classification must be assignable from the presenting picture and tied to clinical action thresholds | clinical | stated | no | low by this project's design |

## 2. The gaps

### Gap 1. Molecular action and symptom-level effect are not classified in one space

**Gap, in one sentence.** No published classification represents what a psychotropic compound does at its molecular targets and what it does to individual symptoms in one shared representation; existing schemes sit at one end (targets) or the other (disorders).

**Stated by.**
- McCutcheon, Cowen, et al. 2025, Biol Psychiatry, PMID 39709070, DOI 10.1016/j.biopsych.2024.12.004 [full text, PMC7617853 author manuscript; quotes in `inline_fulltext_quotes.txt`]: "We propose that to enable a fundamental advance in psychotropic classification it is necessary to evaluate both molecular effects of psychotropics and clinical effects in patients in the same “representational space”." And: "The classification schemes discussed above mostly focus on the poles of this multilevel approach, namely molecular level targets at one end and clinical disorders at the other." And, on what has been done: "Initial work here has remained connected to existing diagnostic categories".
- Kas, Penninx, et al. 2025, Mol Psychiatry, PMID 40533548, DOI 10.1038/s41380-025-03070-5 [full text, PMC12240818]: "An important component of the development of a biology-informed framework may require a ‘bottom-up’ rebuilding of syndromes and symptoms, starting from biological processes and behavioral functions." And: "The roadblock for developing more effective treatments can, in part, be attributed to the disconnect between symptoms (e.g., feeling sad) and quantitative measures from biology".
- Seifert, Schirmer and Seifert 2025, Naunyn-Schmiedeberg's Arch Pharmacol, PMID 39230588, DOI 10.1007/s00210-024-03413-z [full text, PMC11825625]: "if we identify highly effective drugs, this will tell us that a specific symptom is mediated by a specific neuronal signaling pathway modulated by a given drug", with the warning "Most of the literature has been assembled according to traditional pharmacology. Thus, it will be very difficult to use previous literature to develop the concept of reverse pharmacology".
- Kotov et al. 2024, Mol Psychiatry, PMID 38351173, DOI 10.1038/s41380-024-02410-1 [passages: treatment, utility and limitations sections, PMC11731826.txt]: "traditional diagnoses align poorly with psychotropic drug action and optimal prescribing practices".

**Still open? What 2024 to 2026 did.**
- Martins et al. 2026, Biol Psychiatry Glob Open Sci, PMID 42699289, DOI 10.1016/j.bpsgos.2026.100796 [abstract]: affinity "fingerprints" for 25 antidepressants, clustered "without reference to conventional therapeutic class labels". Pharmacology side only; no symptom or clinical outcome enters.
- Elmore et al. 2025, PLoS Genet, PMID 40720497, DOI 10.1371/journal.pgen.1011793 [abstract]: "36 side-effects are likely caused by drug action through 30 receptors", for six antipsychotics, by Mendelian randomization and colocalization. Adverse effects of one class, not a classification of symptoms.
- Cheng et al. 2026, Mol Psychiatry, PMID 42218337, DOI 10.1038/s41380-026-03668-3 [abstract]: symptoms to circuits to transcripts inside schizophrenia; concludes "while symptoms may group clinically, their treatment requires targeting separable molecular pathways". One diagnosis, patient imaging, no compounds.
- The roadmap of Kas et al. 2025 sets up the work and reports none of it done: "A procedure for incorporating novel science on a continuous basis into an adaptive diagnostic framework has yet to be established".
- My reading: open. Nothing found places compounds of several classes, and genes, against individual symptoms in one learned space and tests it.

**Closest prior work.** McCutcheon et al. 2023, Biol Psychiatry, PMID 37061079, DOI 10.1016/j.biopsych.2023.04.004 [abstract]: 27 antipsychotics by 42 receptors, four clusters, and "The classification was shown to predict out-of-sample clinical effects of individual drugs." It is one class, clusters compounds and not symptoms, uses binding affinity with no propagation through physiology, and its authors later named its limit: "equal weighting is given to all aspects of the receptor profile" (McCutcheon et al. 2025).

**Fit to this project.** High. The model's modules are exactly a shared space: a perturbation (a compound's signed targets or a gene allele) is propagated through the graph and read by eight modules that link to 24 symptoms (profile, "Model and readout"). It adds what the receptor-clustering work lacks: propagation from target to downstream physiology, genes and compounds in one model, and symptoms as the unit. What the registered design cannot give: McCutcheon et al. ask for "clinical effects in patients"; the project's clinical side is product-label adverse events and HPO annotations, present or absent, with no patient-level data (profile, "cannot show"); every compound enters at magnitude 1 "whatever their dose or occupancy"; relief is derived and not trained. So the claim available is "one tested space linking molecular perturbation to recorded symptom associations", not "a classification of clinical response".

**Kind.** Clinical and technical.

### Gap 2. The dimensional systems are built from co-occurrence and are silent on mechanism

**Gap, in one sentence.** HiTOP groups symptoms by how they co-vary and specifies no etiology or mechanism, RDoC specifies mechanisms but does not cover most presenting symptoms, and no symptom-level grouping anchored in mechanism has been tested against the co-occurrence grouping.

**Stated by.**
- DeYoung et al. 2024, J Psychopathol Clin Sci, PMID 39480338, DOI 10.1037/abn0000903 [passages: integration with NIH frameworks, future directions; PMC11529694.txt]: "HiTOP is a descriptive system that classifies clinical phenomena without specifying their etiology or mechanisms." And: "Merely identifying neural correlates of HiTOP dimensions does not reveal whether those correlates are causes or consequences of dysfunction".
- Michelini et al. 2021, Clin Psychol Rev, PMID 33798996, DOI 10.1016/j.cpr.2021.102025 [passages: "Current gaps and limitations"; PMC8165014.txt]: HiTOP "remains agnostic with regard to the etiology of psychopathology, even though clarifying the underpinnings of clinical problems included in HiTOP is important for aiding diagnostic and treatment decisions"; RDoC's behaviour and self-report units "do not intend to include the majority of signs, symptoms, and behaviors requiring clinical attention".
- Kotov et al. 2024 (as above) [passages]: "Sixth, the superspectrum does not include any biomarkers currently."
- McGorry et al. 2025, Psychol Med, PMID 39911018, DOI 10.1017/S003329172400223X [passages: critique, lumping and splitting, comparison of models; PMC12017357.txt]: HiTOP's "form of lumping and splitting is mathematically based, according to the degree of statistical coherence and stability of symptom clusters, which may or may not map on to treatment response or prognosis."
- Cuthbert 2022, Curr Dir Psychol Sci, PMID 35692384, DOI 10.1177/09637214211051363 [full text, quotes in `PMC9187047_quotes.txt`]: "The appropriate level of granularity for understanding real-world dysfunction or treatment interventions is not obvious".

**Still open? What 2024 to 2026 did.**
- Davis et al. 2025, Psychol Med, PMID 40340892, DOI 10.1017/S0033291725000819 [abstract]: maps the externalizing and internalizing spectra onto RDoC units "genes, molecules, cells, circuits, and physiology" with genome-wide data. Two broad spectra, not symptoms.
- Grotzinger et al. 2026, Nature, PMID 41372416, DOI 10.1038/s41586-025-09820-3 [passages: introduction, discussion, limitations; PMC12779569.txt]: five genomic factors across 14 disorders; "These observations may inform a more neurobiologically valid psychiatric nosology"; "While much remains to be done". Disorder level, common variants.
- Lett et al. 2025, JAMA Psychiatry, PMID 40531512, DOI 10.1001/jamapsychiatry.2025.1246 [abstract, as far as Consensus returned it]: groups symptoms "according to their covariation and shared brain mechanisms" from imaging in about 1,000 young adults; it states the same gap: "Psychiatric diagnoses are not defined by neurobiological measures hindering the development of therapies targeting mechanisms". Imaging level, not molecular.
- Szarpak et al. 2026, J Clin Med, PMID 42355997, DOI 10.3390/jcm15124830 [abstract]: calls the question "a central unresolved problem" and lists "mechanistic constraint" among criteria a dimension must meet.
- My reading: partly addressed at the level of spectra, disorders and imaging; open at the level of individual symptoms grouped by molecular mechanism.

**Closest prior work.** Mallard et al. 2022, Cell Genomics, PMID 35812988, DOI 10.1016/j.xgen.2022.100140 [abstract], a multivariate genome-wide study of "eight psychiatric symptoms and disorders"; and Lett et al. 2025 above.

**Fit to this project.** Medium to high. The registered nosology readout clusters each symptom's module-link column and compares the result with a label co-occurrence control; "that difference is the readout's only positive claim" (profile, docs/preregistration.md:2102-2104). That is a direct test of whether a mechanism-anchored grouping differs from a co-occurrence grouping, which is the comparison the sources above say is missing. Limits by design: the registration makes "no claim that the grouping predicts anything held out ... no claim that it would recur in another cohort"; 24 symptoms from five instruments; co-occurrence here is co-occurrence of labels across perturbations, not of symptoms across patients, so it is not the covariance HiTOP is built on (my inference, and a point to state in the exam).

**Kind.** Clinical.

### Gap 3. Treatment differentiation has not been shown for any alternative nosology

**Gap, in one sentence.** No alternative to DSM and ICD has been shown to guide the choice of treatment better than current diagnosis, and data-driven classes are almost never tested against differential treatment response.

**Stated by.**
- McGorry et al. 2025 (as above) [abstract and passages], on RDoC, HiTOP and clinical staging: "None is yet fit for purpose." And: "Ultimately, defining subcategories through precision or personalized medicine and therefore therapeutic utility would be the most useful form of splitting."
- Kotov et al. 2024 (as above) [passages]: "further research is needed in populations with frank psychosis, individual features of HiTOP rather than the whole model, and the impact of alternative diagnostic systems on objective criteria such as treatment outcomes."
- Argyriou et al. 2025, Front Psychiatry, PMID 41234426, DOI 10.3389/fpsyt.2025.1597879 [passages: abstract, discussion, limitations, recommendations; PMC12605141.txt]: "exactly which factors, and how to leverage them, and for which disorders and treatments, cannot yet be determined by the existing literature"; "the field is still in its infancy". The review covers cognitive-behavioural therapy for internalizing problems only; it reviews no medication moderators.
- Brucar et al. 2023, Biol Psychiatry, PMID 36841702, DOI 10.1016/j.biopsych.2022.12.020 [passages: validation strategies, results, discussion; PMC10038896.txt]: across brain-based subtyping studies 2019 to March 2022, approaches assessing "differential clinical/behavioral trajectories, any treatment efficacy, or differential treatment responses over time" were used in "5%, 3% and 0% respectively", and "no studies used their identified subtypes for predictive validation".
- Ruggero et al. 2019, J Consult Clin Psychol, PMID 31724426, DOI 10.1037/ccp0000452 [passages: conclusion; PMC6859953.txt]: "more work is needed to prove its utility for improving patient care."
- Maj 2018, World Psychiatry, PMID 29856539, DOI 10.1002/wps.20512 [editorial; text as returned by Consensus for this open-access record, `consensus_1_validators.txt`; peer review not determined, cited only beside the sources above]: the alternatives "will have to prove ... to be actually more clinically useful than current diagnostic practices, i.e., more efficient in guiding the choice of treatment and the prediction of outcomes. This evidence is not available at the moment."
- Against expecting a paradigm change: Stein et al. 2022, World Psychiatry, PMID 36073709, DOI 10.1002/wps.20998 [abstract]: "any promise of a paradigm shift for the field is not well grounded"; Fusar-Poli et al. 2019, World Psychiatry, PMID 31059629, DOI 10.1002/wps.20631 [abstract]: "transdiagnostic approaches have not delivered a credible paradigm shift that can impact classification and clinical care."

**Still open? What 2024 to 2026 did.**
- Tozzi et al. 2024, Nat Med, PMID 38886626, DOI 10.1038/s41591-024-03057-9 [abstract]: six imaging-defined biotypes in depression and anxiety "were distinguished by symptoms, behavioral performance ... and response to pharmacotherapy as well as behavioral therapy" (250 randomized participants). This is the one case found where data-defined classes were tested on treatment response. It needs a scanner and is confined to depression and anxiety.
- Argyriou et al. 2025 and McGorry et al. 2025, both after it, still describe the question as open.
- My reading: open, with one partial exception.

**Closest prior work.** Tozzi et al. 2024; and for a symptom-based route, Boschloo et al. 2019, World Psychiatry, PMID 31059603, DOI 10.1002/wps.20630 [abstract]: symptom-specific efficacy "could help in identifying those patients who ... are likely to benefit more from antidepressant medication than from CBT (effect size of .30)".

**Fit to this project.** High in topic: decision 9.162 claims "the mechanism-driven nosology differentiates treatment", which is the validator these sources say is missing. Indirect in evidence, and the exam should say so: with no patient-level data the project can show that module-derived classes separate presentations that guidelines treat differently (test 2) and that derived relief agrees with published item-level effects (test 3). It cannot show better outcomes, which is what Maj and Kotov et al. ask for. One caution from the literature itself: "existing practice guidelines are tied to traditional disorders and will require translation to dimensional diagnosis" (Kotov et al. 2024), so a guideline known-answer check inherits the diagnostic categories the nosology is meant to replace, and agreement with guidelines can only show consistency with current practice (my inference). STAR*D and CATIE, which would test differentiation directly, are gated (profile).

**Kind.** Clinical.

### Gap 4. Symptom-level effects of compounds: sparsely measured, never predicted from mechanism

**Gap, in one sentence.** Which compound acts on which individual symptom has been measured at item level for only a few classes, pooled by class and with disputed robustness, and no study predicts a compound's item-level profile from its mechanism (the second half is my inference from the searches below).

**Stated by.**
- Seifert et al. 2025 (as above) [full text]: trials grouped by symptom and not diagnosis "have rarely performed so far"; "retrospective analysis of the scientific literature to match a given symptom with a drug is not trivial because traditionally, research papers and clinical papers alike were written based on diagnoses".
- Kappelmann et al. 2020, BMC Med, PMID 32498707, DOI 10.1186/s12916-020-01623-9 [passages: background, results summary, discussion, limitations; PMC7273646.txt], a registered report comparing psychotherapy and antidepressant medication item by item: the nominally significant differences found "do not align with prior research findings [36, 38, 96]. Hence, it remains unclear whether true symptom-specific treatment differences exist or whether reports from our study and previous literature reflect false positive findings", and "inferences from symptom-specific analyses are limited by the low reliability of individual symptoms."
- Boschloo et al. 2023, Transl Psychiatry, PMID 36681669, DOI 10.1038/s41398-022-02285-2 [full text, PMC9867733]: "more research is needed on the reliability and validity of assessing individual symptoms with separate items of existing depression scales."
- Fried and Nesse 2015, BMC Med, PMID 25879936, DOI 10.1186/s12916-015-0325-4 [abstract], the foundational statement: sum-scores have "contributed to the lack of progress in key research areas such as identifying biomarkers and more efficacious antidepressants."
- Kotov et al. 2024 [passages]: "Much less is known about treatment for lower-order dimensions".
- Second half, inference: PubMed and Consensus searches of 6 December 2026 for item-level or symptom-specific effects predicted from targets, receptor profiles or pathways returned receptor-profile work on adverse effects and overall efficacy (McCutcheon et al. 2023; Elmore et al. 2025) and no study that predicts item-level relief from mechanism. One network-pharmacology paper compared three antidepressants' "mechanisms and side effects" (Zhuo et al. 2026, Depress Anxiety, DOI 10.1155/da/6981320, title only, not read). Absence is reported after two indexes, not more.

**Still open? What 2024 to 2026 did.** Measurement has advanced for single classes: Hieronymus et al. 2024, EClinicalMedicine, PMID 39568633, DOI 10.1016/j.eclinm.2024.102904 [abstract], patient-level data on 5,974 participants, shows mirtazapine's advantage over SSRIs "was due to differences regarding items reflecting sleep, appetite, and gastrointestinal dysfunction" and names "Lack of information regarding dosing" as a limit. Consensus also returned Piazza et al. 2025 (sertraline, Nat Ment Health, DOI 10.1038/s44220-025-00528-x) and Leucht et al. 2026 (antipsychotic symptom domains, Lancet Psychiatry, DOI 10.1016/s2215-0366(26)00174-4), titles only, not read; decision 9.162's item-level pass is the place for them. The map across classes and the prediction from mechanism remain open.

**Closest prior work.** Hieronymus et al. 2024 and Boschloo et al. 2023 for the measured side; McCutcheon et al. 2023 for prediction from receptor profile (class-level clinical effects, not items).

**Fit to this project.** High, bounded by the data. Test 3 of decision 9.162 compares each compound's derived relief profile with published item-level effects; the project's symptoms are scale items (PHQ-9, GAD-7, HAM-D item 14 and others), so the unit matches. What the literature warns: (a) the comparison set is small, a few classes, mostly pooled SSRIs; (b) item reliability is low, so a null result is weak evidence; (c) "the HDRS captures common side effects of SSRIs" (Boschloo et al. 2023), so an item-level trial effect mixes relief and adverse effect, the two things the project keeps apart (labels are adverse events, relief is derived); (d) dose is absent on both sides (magnitude 1 in the model; Hieronymus et al.'s stated limit). Kappelmann et al. 2020 is the evidence that item-level differences between treatments may be too small to find.

**Kind.** Clinical and technical.

### Gap 5. Many mechanisms to one syndrome, one mechanism to many syndromes

**Gap, in one sentence.** The literature names heterogeneity (several mechanisms behind one syndrome) and pleiotropy (one mechanism behind several syndromes) as the standing obstacle to a mechanism-based diagnosis, and no classification in use represents either.

**Stated by.**
- McGorry et al. 2025 [passages]: "we are no closer to a precision medicine, in which specific mechanisms and therapeutic targets play a meaningful role ... One obstacle, often minimized, derives from the reality of heterogeneity and pleiotropism ... Syndromes in medicine, as final common pathways, are underpinned by a range of underlying pathophysiological mechanisms. Pleiotropism reflects the converse, namely that any single pathophysiological process gives rise to a range of syndromes."
- Kas et al. 2025 [full text]: "We are now learning that, in many cases, symptoms may be driven by different and even opposing biological processes".
- Lee et al. (Cross-Disorder Group of the Psychiatric Genomics Consortium) 2019, Cell, PMID 31835028, DOI 10.1016/j.cell.2019.11.020 [abstract]: "the nature and mechanisms of these pleiotropic effects remain unclear."
- DeYoung et al. 2024 [passages]: manipulations "(e.g., stress or gene knock-outs) often affect a range of behaviors".

**Still open? What 2024 to 2026 did.** Grotzinger et al. 2026 [passages] set out to address that "the full scope of shared and disorder-specific genetic influences remains poorly defined" and report 238 pleiotropic loci and five factors; this describes pleiotropy at the level of common variants and diagnoses and does not turn it into a classification of presentations. Cheng et al. 2026 [abstract] show, inside schizophrenia, symptoms that group clinically and separate biologically. Open as a property a nosology must carry.

**Closest prior work.** Grotzinger et al. 2026; Mallard et al. 2022.

**Fit to this project.** Medium. The output form encodes both properties on purpose: with a noisy-OR head "any one sufficient module can produce a symptom" (profile, section 9), which is many-to-one, and one perturbation may activate several modules, which is one-to-many. The planted worlds can show whether such structure is recoverable when it is there. What is missing for a claim on real data: evidence that the learned modules are identifiable mechanisms. The only measurement so far is history on an earlier graph (metabolic slice of 3 to 8 October 2026: 0 of 62 module rows passed the sufficiency test) and says nothing about the current graph (profile, section 8).

**Kind.** Clinical and technical.

### Gap 6. Rare genetic disorders: symptom-level effects and the path from gene to presentation

**Gap, in one sentence.** For rare high-penetrance genetic disorders the effects on dimensional, symptom-level traits are unclear for most, the biology linking the gene to the psychiatric presentation is unclear even where the cause is known, and reviews call for one consistent approach across such disorders.

**Stated by.**
- Jacquemont et al. 2022, Am J Psychiatry, PMID 35236119, DOI 10.1176/appi.ajp.2021.21040432 [abstract]: "beyond associations with categorical diagnoses, the effects on dimensional traits remain unclear for many RGDs. The nature and specificity of RGD effects on cognitive and behavioral traits is an area of intense investigation".
- Sanders et al. 2019, Nat Med, PMID 31548702, DOI 10.1038/s41591-019-0581-5 [abstract]: "future research will require consistent approaches across multiple RGDs and developmental stages, involving both the characterization of shared neuropsychiatric dimensions in humans and the identification of neurobiological commonalities in model systems."
- Kas et al. 2025 [full text], on syndromes of known genetic etiology: "Even in these rare cases, the biological processes that link the genetic etiology to the clinical manifestations are still unclear."
- Fiksinski et al. 2023, Mol Psychiatry, PMID 36192458, DOI 10.1038/s41380-022-01783-5 [abstract]: "how can we unify the exclusively descriptive basis of our current psychiatric diagnostic classification system with the recognition of an identifiable, highly penetrant genetic risk factor".
- Smoller et al. 2019, Mol Psychiatry, PMID 29317742, DOI 10.1038/s41380-017-0010-4 [abstract], as a question: "Is it possible to envision a nosology based on genetically informed disease mechanisms?"

**Still open? What 2024 to 2026 did.** I did not find a 2024 to 2026 source reporting this resolved; Kas et al. 2025 restate it. This check was light (one Consensus search and one PubMed search), and none of these sources concerns inborn errors of metabolism, which is where the project's gene labels are densest. A separate pass on the psychiatric presentations of inborn errors of metabolism would be needed before leaning on this gap.

**Closest prior work.** The Genes to Mental Health network described by Jacquemont et al. 2022 (genomics with dimensional measures in patients).

**Fit to this project.** Medium. The gene arm is this gap in miniature: single-gene alleles with HPO symptom annotations, propagated through the same graph as compounds, so that "a monogenic disorder and a medication acting on the same chemistry meet in one module" (profile, docs/study_sheet.md:141). Limits: Sanders et al. ask for "developmental stages" and the model has no development (a germline variant's "developmental residue" is missing); every gene enters as a full knockout; HPO labels are kept at frequency 0.30 or more and are present or absent; penetrance and background are not modelled.

**Kind.** Clinical.

### Gap 7. Data-defined classes are seldom validated, and almost never against a known answer

**Gap, in one sentence.** Studies that derive psychiatric classes from data rarely test both that the classes reproduce and that they are useful, clustering returns groups from almost any data, and reproducible structure is often read as disease structure without further test.

**Stated by.**
- Brucar et al. 2023 [passages]: "Since clustering algorithms present partitions in almost any case (8,16), clusters should be confirmed and extensively reproduced"; "few studies used stringent external validation approaches (13% independent classification, 18% independent replication, 0% subtype prediction)"; studies "often either focused on achieving a high degree of reproducibility, or a high degree of clinical utility, but rarely both."
- Beijers et al. 2019, Mol Psychiatry, PMID 30824865, DOI 10.1038/s41380-019-0385-5 [abstract]: "the methodological differences across studies and lack of replication preclude definitive conclusions about the existence of clinically useful and generalizable biological subtypes."
- Fusar-Poli et al. 2019 [abstract]: "The quality of the studies was generally low and only a few findings were externally replicated."
- Forbes et al. 2017, J Abnorm Psychol, PMID 29106281, DOI 10.1037/abn0000276 [abstract]: across symptom networks "only 13-21% of the edges were consistently estimated".
- Szarpak et al. 2026 [abstract]: "a recurrent inferential error in which reproducible factors, clusters, or classifiers are prematurely treated as evidence of disease architecture."

**Still open? What 2024 to 2026 did.** Szarpak et al. 2026 propose eight criteria, among them "explicit falsifiability/boundary conditions"; Tozzi et al. 2024 is an example of fuller validation. I found no review after 2023 reporting that practice has changed. None of the sources mentions preregistering a classification readout or testing the method on synthetic data with a planted answer; that absence is my observation from the passages read, not a statement in them.

**Closest prior work.** Brucar et al. 2023 for the audit of practice; Szarpak et al. 2026 for criteria.

**Fit to this project.** High as a methods contribution, and it holds even if the model fails. The project already has what these reviews find missing: a registered readout with a co-occurrence control, a stability criterion that can return no structure, permuted-label, permuted-target and rewired-graph controls, leakage-controlled splits, and planted synthetic worlds (profile, sections 6 and 9). What it cannot supply is the item the reviews rank highest, replication in an independent cohort: there is no cohort, and the registration disclaims recurrence. The planted worlds validate the method and not the model (profile, section 8).

**Kind.** Technical.

### Gap 8. Symptom networks lack an account of what underlies the links

**Gap, in one sentence.** The network approach treats disorders as symptoms that cause one another, and its own reviews say the causal nature and substrate of those links, and formal theories that would explain them, are missing.

**Stated by.**
- Fried and Cramer 2017, Perspect Psychol Sci, PMID 28873325, DOI 10.1177/1745691617705892 [abstract], third challenge: "how can we gain a better understanding of the causal nature and real-life underpinnings of associations among symptoms?"
- Robinaugh et al. 2020, Psychol Med, PMID 31875792, DOI 10.1017/S0033291719003404 [abstract]: the programme needs "(a) the identification of robust empirical phenomena and (b) the development of formal theories that can explain those phenomena."
- Schumacher et al. 2024, Multivariate Behav Res, PMID 38733300, DOI 10.1080/00273171.2024.2335401 [abstract]: "current methodological practices limit the information that can be gained through network analyses in intervention research."
- Epskamp and Isvoranu 2022, World Psychiatry, PMID 36073689, DOI 10.1002/wps.21017 [short piece, text as returned by Consensus; peer review not determined, cited only beside the three above]: understanding may require "an interplay not only of symptoms but also of numerous other factors, ranging from biological to sociological factors".

**Still open? What 2024 to 2026 did.** Robinaugh et al. 2024 (Psychol Rev, PMID 39715409, DOI 10.1037/rev0000515, abstract) formalised one disorder, panic disorder, as a computational model; Cheng et al. 2026 tied symptom-network centrality to circuits and transcripts in schizophrenia. Open in general.

**Closest prior work.** Boschloo et al. 2023 (direct and indirect effects of SSRIs on HDRS items, a network that includes the treatment as a node).

**Fit to this project.** Low. The model has no symptom-to-symptom links; it explains co-occurrence by shared upstream modules, which is the common-cause reading the network approach was set against. It could say whether labelled co-occurrence is accounted for by shared mechanism, but testing symptom dynamics needs repeated measures in patients, which is outside the design.

**Kind.** Clinical.

### Gap 9. Assignment at presentation and thresholds for action

**Gap, in one sentence.** A classification meant for the clinic must be assignable from what a patient presents with and tied to thresholds at which a treatment is indicated, and the dimensional systems do not yet provide either.

**Stated by.**
- Kotov et al. 2024 [passages]: "Ninth, clinical ranges are currently based on statistical deviance, and ranges tailored to a specific clinical action should be developed. It is especially important to determine the minimal elevation on a relevant dimension where a given therapeutic approach is indicated"; and "Eighth, existing practice guidelines are tied to traditional disorders and will require translation to dimensional diagnosis."
- McGorry et al. 2025 [passages]: "dimensionality must be channeled into new categories if clinical utility is to be achieved."
- Maj 2018 [editorial, as above, not alone]: the alternatives must prove "to be reasonably applicable in ordinary clinical practice".

**Still open? What 2024 to 2026 did.** Open; both 2024 and 2025 sources list it as future work.

**Fit to this project.** Low by design. The owner's ruling that a class "must be assignable at presentation" is recorded with the note that assigning a class from presenting symptoms is "an inverse step no test covers yet" (profile, docs/open_decisions.md:272). The model maps perturbation to symptoms; going from a symptom profile back to a class needs patient data. This is a limit to state, not a gap to target.

**Kind.** Clinical.

## 3. What I would put to the owner

1. The best-supported pairing of one clinical and one technical gap is gap 1 with gap 7. Clinical: no classification holds molecular action and symptom-level effect in one space (McCutcheon et al. 2025, stated in so many words). Technical: data-defined classes are rarely tested against a registered null or a known answer (Brucar et al. 2023). Both can be addressed with the data the project has, and gap 7 stands even if the model does not beat its baselines.
2. Gap 3 is the gap decision 9.162 already names, and the literature backs it as open. Its evidence here is indirect: guideline agreement and item-level agreement, not outcomes. The guideline check is tied to the diagnostic categories by the guidelines themselves (Kotov et al. 2024, eighth limitation).
3. Gap 4 gives test 3 its footing, with two warnings from the sources: item-level differences may be too small or unreliable to find (Kappelmann et al. 2020), and item-level trial effects mix relief with adverse effects (Boschloo et al. 2023).
4. Gaps 8 and 9 are real and rank low: both need patient-level data.
5. A sober note the exam committee may raise: two World Psychiatry papers conclude that the promise of a new paradigm "is not well grounded" (Stein et al. 2022) and that transdiagnostic approaches "have not delivered a credible paradigm shift" (Fusar-Poli et al. 2019). A modest framing, one tested link between mechanism and symptoms, is easier to defend than "a new nosology".

## 4. Record of the search

- Bibliographic records and abstracts are from PubMed, read through the PubMed connector; full texts are from PubMed Central through the connector's full-text tool. Every source above carries its DOI.
- PubMed queries (6 December 2026), in the order run: HiTOP utility and limits; RDoC progress and critique; nosology validators and clinical utility; network approach challenges; biotypes and replication; symptom-specific effects of antidepressants and antipsychotics (two wordings); cross-disorder genetics and nosology; heterogeneity and comorbidity; transdiagnostic reviews; HiTOP or RDoC with pharmacotherapy; World Psychiatry papers on diagnosis; symptom-level genome-wide studies; mechanism-based classification; nomenclature and targets; receptor-profile taxonomies; rare variants and nosology; knowledge graphs and targets with symptoms. 174 records' metadata saved in `pubmed_meta_batch1.json` to `batch11.json`.
- Consensus searches (6 December 2026): validators and clinical utility; symptom-specific effects of compounds; classification from pharmacology or molecular pathways; targets or receptor profiles to symptoms, 2022 on; rare variants and nosology; network approach agenda.
- Preprints: three medRxiv records came up in PubMed results (PMID 40061314, 39399010, 40568675). None is cited. PMID 40568675 is the preprint of Grotzinger et al.; the Nature version of record (PMID 41372416) is cited instead.
- Seen and not used: Eaton et al. 2023, Nat Rev Psychol, DOI 10.1038/s44159-023-00218-4 (Consensus record with excerpts; no PubMed record, not read in full; nothing rests on it). Reed 2018, World Psychiatry, DOI 10.1002/wps.20560: the excerpt Consensus attached to it reads as text from a different commentary in the same issue, so I quote nothing from it. Kim et al. 2024, Sci Rep, PMID 38402308 (symptom clusters and prescription frequencies in UK Biobank): a decision-support tool built on what was prescribed, not a test of a nosology.
- Refusals and failures: no robots refusal and no check that the visitor is human was met. Europe PMC's REST service on www.ebi.ac.uk answered 500, 503 and timeouts for several requests (transient, repeated with backoff; see `pages_nosology/epmc/log.txt`). PMC serves no XML full text for World Psychiatry papers PMC9453916 and PMC6502428.
- No page read carried text addressed to an AI assistant. The PubMed and Consensus tools attach their own citation notices to results; they are followed here (PubMed is named as the source and DOIs are given).
- Model: claude-fable-5-2 throughout; no fallback notice was received.
