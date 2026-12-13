# Research gaps, lens "genetic": monogenic and rare-variant perturbations and psychiatric symptoms

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). The genetic lens of the research-gaps pass of 6 December 2026. Model:
> Fable 5.2 (`claude-fable-5-2`) throughout, as its transcript shows; finished. Checked independently on Fable (log
> `research_gaps_2026-12-06_lens_genetic.check.progress.md`, verdicts in
> `research_gaps_2026-12-06/verify_verdicts_from_workflow_result.json`): 6 of its 7 gaps upheld, G2 not upheld as
> worded. The synthesis (`research_gaps_2026-12-06.md`) carries the verifier's corrections; this file is the lens as
> written. The filing note of `research_gaps_2026-12-06.md` gives the models of the whole pass, its checks and where
> each scratch path named here is filed.

Fable pass of 6 December 2026 (model claude-fable-5-2 throughout; no fallback notice). Request: the owner, 6 December
2026, "identify the exact ideal clinical and technical research gaps for me to target with this project". Project
profile: `gaps/profile.md` (repository at commit e7dfc488). Nothing in the repository was edited.

## How this was done

- Searches: Consensus (12 searches, peer-reviewed only) and the PubMed connector; raw results are in the session's
  tool-results directory and are named in `lens_genetic.progress.md`.
- Reading: where PubMed Central holds the article, the full text was fetched with the PubMed connector's full-text
  tool and saved as `gaps/pages_genetic/<PMCID>.txt`. Those texts were read by sentence search for the passages on
  open problems, limits and results, not cover to cover. Each source below says "full text" (with its saved copy) or
  "abstract only".
- A gap is called **stated** only where a peer-reviewed source says it is open, with the sentence quoted. What I add
  myself is marked **my inference**.
- "Still open" was checked against 2024 to 2026 papers found by the same searches. A search that finds no paper is
  not proof that none exists; where the claim rests on that, it says so.
- Saved copies are under
  `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/gaps/pages_genetic/`.

## Ranking in one table

| Rank | Gap | Stated or inferred | Fit to the project as registered |
| --- | --- | --- | --- |
| 1 | G1 Which metabolic deficit gives which psychiatric symptom, and by what mechanism | stated | high |
| 2 | G2 Whether a genetic diagnosis or its pathway can guide the choice of psychotropic medication | stated | high for decision 9.162, small known-answer set |
| 3 | G3 Direction of effect (loss against gain, dosage) is missing from gene-to-phenotype data and predictors | stated | medium to high, needs labels the registration does not hold |
| 4 | G4 Why different genes give the same symptoms, and whether molecular convergence predicts behaviour | stated | medium to high (the module readout) |
| 5 | G5 Psychiatric features of rare genetic conditions are under-recorded, and predictors read missing as absent | first half stated, second half my inference | high on method, cannot be verified on real negatives |
| 6 | G6 Gene-to-phenotype benchmarks reward node degree and memorised associations | stated | high (H1 strata, H2, leakage groups) |
| 7 | G7 Symptom-level effects of most rare variants are unmeasured | stated | low to medium: the project inherits this gap, it cannot fill it |
| low | L1 to L4 Modifiers of expressivity and penetrance, ascertainment, development and cell type | stated | low by design |

## G1. Which metabolic deficit gives which psychiatric symptom, and by what mechanism

**Gap, in one sentence.** For inborn errors of metabolism, which are single-gene losses of an enzyme or transporter,
it is not known how a given metabolic deficit leads to a given psychiatric symptom, and no model predicts the
psychiatric symptoms of these conditions from the metabolic network.

**Stated by.**
- Saxena and Marin-Valencia 2025, Biol Psychiatry Glob Open Sci, PMID 39935824, DOI 10.1016/j.bpsgos.2024.100443
  (review; full text, `PMC11810702.txt`): "the precise mechanisms by which specific metabolic deficits contribute to
  distinct psychiatric phenotypes remain largely unknown. This challenge is further complicated by the general
  underreporting and limited characterization of psychiatric symptoms in individuals with metabolic diseases."
  The same review counts the size of the problem from IEMBase: "424 IEMs were associated with psychiatric deficits,
  representing 26.2% of all conditions surveyed", out of 1,620.
- Horvath et al. 2020, Mol Genet Metab, PMID 32122747, DOI 10.1016/j.ymgme.2020.02.007 (review; full text,
  `PMC11752161.txt`): "Neuropsychiatric symptoms can be seen at presentation of almost all IEMs that affect the central
  nervous system (CNS)."
- van de Burgt et al. 2023, Neurosci Biobehav Rev, PMID 36436739, DOI 10.1016/j.neubiorev.2022.104970 (systematic
  review, 88 studies; abstract only): adolescent and adult onset forms "may be accompanied by less somatic and more
  psychiatric manifestations, which often hampers recognition by psychiatrists". This states the clinical problem, not
  the mechanistic gap.
- The second half of the sentence (no model predicts the symptoms) is **my inference** from one Consensus search on
  metabolic models of these conditions, see below.

**Still open (2024 to 2026).** The 2025 review above is itself the newest statement of the gap. Modelling work has
predicted biochemical markers, not symptoms: Thiele et al. 2020, Mol Syst Biol, PMID 32463598 (abstract only),
whole-body models that "can predict known biomarkers of inherited metabolic diseases"; Heinken et al. 2024,
Metabolism, PMID 37981189 (review; abstract only), which outlines personalised models "for the prediction of biomarkers
and tailored therapeutic or dietary interventions". One paper explains a brain phenotype for one condition: Liu and
Westerhoff 2023, J Inherit Metab Dis, PMID 36880400 (abstract only), a three-compartment flux model of phenylketonuria
that includes "dopamine and serotonin synthesis" and explains why "the disease is brain specific". I found no paper
that predicts psychiatric symptoms across many inborn errors. Open, on that search.

**Closest prior work.** Liu and Westerhoff 2023 (one condition, mechanistic, brain function as an objective); Saxena
and Marin-Valencia 2025 (a catalogue of 424 conditions by symptom, age and metabolic group, with no model);
Sriretnakumar et al. 2019, Am J Med Genet B, PMID 30556376 (abstract only), carriers of variants for four inborn
errors enriched among 2,046 psychiatric patients.

**Fit.**
- What the project could show: its graph holds Human-GEM metabolism joined to signalling and a neuronal layer
  (profile, "INPUTS", README.md:37-41), a gene loss is a seed of -1 at full magnitude, and gene labels are HPO
  annotations mapped to questionnaire items. So the registered held-out test, read on the subset of enzyme and
  transporter genes, is a direct test of whether metabolic mechanism predicts which psychiatric symptoms a metabolic
  gene is recorded with, beyond degree and proximity (H1, H2, docs/preregistration.md:3434-3441). The profile's own
  list of fitting gaps names "psychiatric presentations of inborn errors of metabolism" (profile section 10), and the
  study sheet's claim that "a monogenic disorder and a medication acting on the same chemistry meet in one module"
  (docs/study_sheet.md:141) is strongest here, because several of these conditions have a metabolic treatment.
- What it would need beyond the registered design: (a) a subset reading by gene class, which is not a registered
  analysis; (b) enough metabolic genes with psychiatric HPO labels at frequency 0.30 or more, a count that does not
  exist until the graph and labels are rebuilt; (c) possibly IEMBase as a second label source, whose licence I did
  not read and which is unverified; (d) finding 17 fixed first (376 of 382 electrogenic reactions with the wrong
  electrical sign, profile section 8), since nothing measured on the current graph exists.
- Limit: the steady state has no accumulation over time and no development, and many of these conditions act through
  slow toxic build-up or in early brain development (docs/study_sheet.md:187, 199, 360). A linear-response encoder is
  also not a flux model. The claim would be prediction of recorded symptoms, not mechanism proven.

**Clinical or technical.** Clinical question with a technical route. The clinical value is recognition: psychiatric
symptoms can precede diagnosis by years (Horvath 2020: in one disorder psychosis and mood episodes "preceded
diagnosis by 8–10 years in 85% of cases").

## G2. Whether a genetic diagnosis or its pathway can guide the choice of psychotropic medication

**Gap, in one sentence.** For nearly all rare genetic causes of psychiatric symptoms it is unknown whether the gene or
the pathway it sits in should change which psychotropic medication is chosen, and a mechanism-matched treatment has
been described for one gene only.

**Stated by.**
- Lenz et al. 2025, J Neurodev Disord, PMID 40275179, DOI 10.1186/s11689-025-09605-9 (cohort of 331 children, nine
  with epigenetic or chromatin variants; full text, `PMC12023381.txt`): "the relevance of a rare genetic diagnosis,
  and/or the molecular pathway affected by a rare variant, with respect to psychotropic medication management for most
  children with NDDs is unknown, and is a recognized clinical and research priority for this community". Also: "the
  potential to subgroup rare NDD variants by function or molecular pathway to help guide clinical care is appealing,
  as is beginning to emerge in epilepsy".
- Lemke et al. 2026, Mol Psychiatry, PMID 41087560, DOI 10.1038/s41380-025-03279-4 (full text, `PMC12700805.txt`):
  "Rare genetic factors have been shown to substantially contribute to mental illness, but so far, no precision
  treatments for mental disorders have been described."
- Sanders et al. 2019, Nat Med, PMID 31548702, DOI 10.1038/s41591-019-0581-5 (consensus framework; full text,
  `PMC8656349.txt`): "potential therapies have yet to modify cognitive or behavioral symptoms in humans in fragile X
  syndrome, tuberous sclerosis or Rett syndrome, despite promising results in mice" and "Gene dosage is important in
  many such disorders, with too much or too little causing symptoms, presenting challenges in titrating therapy."
  (reference numbers removed from both quotations).

**Still open (2024 to 2026).** Partly moved, not filled. Lemke 2026 reports the first case: null variants of GRIN2A
and L-serine, an NMDA receptor co-agonist precursor: "four individuals with GRIN2A_null_-related mental disorders
were treated open label" and "all four individuals experienced phenotypic improvements" (retrospective observation of
four people, not a trial). Lenz 2025 describes
prescribing in nine children and draws no rule. In epilepsy the principle is established and depends on direction:
Brunklaus et al. 2022, Brain, PMID 35037686, DOI 10.1093/brain/awac006 (systematic review; full text,
`PMC9897196.txt`): epilepsies "caused by GoF variants, tend to respond to sodium channel blockers (SCBs), whereas
those with LoF variants do not", and Dravet syndrome from loss of SCN1A function worsens on them. No comparable map
exists for psychiatric symptoms. Open.

**Closest prior work.** Brunklaus 2022 (direction of a channel variant predicts response, across nine genes, for
seizures); Lemke 2026 (one gene, one compound, psychiatric outcome); Fernandez Garcia et al. 2026, Nat Neurosci,
PMID 42032432 (full text, `PMC13156037.txt`), who used shared downstream genes of knockouts to pick compounds and
report "10 out of 11 drugs tested found to ameliorate at least one mutant behavioral phenotype in vivo" in zebrafish.

**Fit.**
- This is the genetic face of decision 9.162, "the mechanism-driven nosology differentiates treatment"
  (docs/open_decisions.md:272). The project puts gene perturbations and medications on one signed graph and reads both
  through the same modules, so it can ask, for a gene with a known mechanism-matched treatment, whether the gene's
  modules and the compound's derived relief profile meet with opposite sign. Known answers exist to check against:
  GRIN2A null with NMDA co-agonism, sodium-channel gain of function with channel blockers, phenylketonuria with
  phenylalanine restriction, and the treatable inborn errors of G1.
- What it cannot show: benefit in patients. There is no patient data (profile, "cannot_show"), relief "is not trained
  and nothing is claimed for it" in the registration (docs/preregistration.md:3540-3542) and is derived under 9.162,
  and the known-answer set is a handful of gene and compound pairs, so any result is a sanity check with wide
  uncertainty and not an estimate of accuracy.
- Beyond the registered design: a curated list of gene and treatment pairs with sources (two sources per row, CLAUDE.md
  "Reading sources"), the hypermorph seed for gain-of-function cases, and a rule fixed in advance for what counts as
  agreement. The passes on guideline distinctions and item-level trial effects scheduled on 5 December 2026 (profile
  notes, point 2) cover the medication side; this would be the gene side of the same test.

**Clinical or technical.** Clinical.

## G3. Direction of effect is missing from gene-to-phenotype data and from the predictors built on them

**Gap, in one sentence.** Loss and gain of function in the same gene often cause different phenotypes that need
opposite treatment, yet gene-to-phenotype resources and the methods trained on them mostly treat a gene as one
undirected perturbation, and direction at the level of a gene and a phenotype is predicted little better than chance.

**Stated by.**
- Badonyi and Marsh 2025, Nat Commun, PMID 40998763, DOI 10.1038/s41467-025-63234-3 (full text, `PMC12462468.txt`):
  "Despite the clear clinical need, predicting molecular disease mechanisms remains difficult." Their estimate:
  "dominant-negative and gain-of-function mechanisms account for 48% of phenotypes in dominant genes" and "43% of
  dominant and 49% of mixed-inheritance genes harbouring both loss-of-function and non-loss-of-function mechanisms",
  with the consequence that "different disease phenotypes of the same gene may require distinct treatment strategies
  tailored to the underlying mechanism".
- Gerasimavicius et al. 2022, Nat Commun, PMID 35794153, DOI 10.1038/s41467-022-31686-6 (full text,
  `PMC9259657.txt`): "nearly all the VEPs we tested perform worse on DN and GOF mutations, which shows that there are
  systematic limitations in the ability of current computational predictors to identify disease mutations associated
  with non-LOF mechanisms."
- Stein et al. 2023, Genome Med, PMID 38037155, DOI 10.1186/s13073-023-01261-9 (full text, `PMC10688473.txt`): "To
  date, effective, practical methods for distinguishing GOF and LOF variants are lacking."
- Collins et al. 2022, Cell, PMID 35917817, DOI 10.1016/j.cell.2022.06.036 (full text, `PMC9742861.txt`): "it remains
  mostly unknown whether the deletion- and duplication-associated phenotypes for reciprocal GDs are driven by the same
  bidirectionally dosage sensitive gene or by two (or more) independent haploinsufficient and triplosensitive genes."
- Minikel and Nelson 2025, PLoS Genet, PMID 40163513, DOI 10.1371/journal.pgen.1011638 (SIDER adverse effects
  against Mendelian and other genetic evidence; full text, `PMC11977994.txt`): "our analysis does not account for
  direction of effect, either of the drug (agonist vs. antagonist) or of the genetic association. This is primarily
  due to a lack of annotations in the source databases we used."
- Chen et al. 2025, npj Drug Discov, PMID 41050905, DOI 10.1038/s44386-025-00027-0 (full text, `PMC12488494.txt`):
  "efforts to predict gene-disease-specific DOE also remain limited"; their own model reaches "a macro-averaged AUROC
  of 0.59" for 47,822 gene and disease pairs.
- On the phenotype predictors: Kulmanov and Hoehndorf 2020, PLoS Comput Biol, PMID 33206638,
  DOI 10.1371/journal.pcbi.1008453 (DeepPheno; full text, `PMC7710064.txt`) predicts "single gene loss-of-function
  phenotypes" only, by its title and design.

**Still open (2024 to 2026).** Progress at the level of the variant and the gene, not at the level of gene, direction
and symptom. Zhong et al. 2025, Nat Commun, PMID 40764308 (PreMode; full text, `PMC12325985.txt`) predicts mode of
action per missense variant, limited by data: "only a few of the genes having more than 15 GoF and 12 LoF variants".
Badonyi 2025 gives mechanism calls per phenotype for 2,837 phenotypes. Duffy et al. 2025, Nat Commun, PMID 41027901
(abstract only) adds "the direction of genetic effect into a directional version of the score" for adverse effects.
Chen 2025 is at 0.59 for gene and disease pairs. Dosage is not simply mirrored: Auwerx et al. 2024, Am J Hum Genet,
PMID 39332410 (review; full text, `PMC11568765.txt`) describe mirror, U-shaped, deletion-only and duplication-only
patterns at 16p11.2, where "22% of the associations exhibited a mirror effect"; Milind et al. 2026, Cell Genomics,
PMID 42102804 (full text, `PMC13347943.txt`) report that "average LoF and duplication effects are in the
same direction, as we observe for many traits". Open for psychiatric symptoms.

**Closest prior work.** Badonyi and Marsh 2025 (structure-based mechanism per phenotype); Brunklaus 2022 (direction
map for sodium channels); Chen 2025 and Duffy 2025 (direction from human genetics for targets). The project's own
searches of 7 October and 28 November 2026 found no published case of signed mechanistic propagation compared with
unsigned diffusion for this kind of prediction (docs/research_summary.md:254); my search on signed networks found
Signorini et al. 2026, Bioinformatics, PMID 41429577 (full text, `PMC12781092.txt`), who state the premise: "One
crucial limit to the predictive power of these networks is the lack of information on the logic of the interactions,
namely the direction of signal flow and its activation/repression effect (sign)."

**Fit.**
- What the project has that the field lacks: signed seeds (-1 loss, +1 hypermorph) carried over signed, typed edges
  (docs/study_sheet.md:61-67). A medication that inhibits a target and a loss of that target enter with related signs,
  which is the annotation Minikel and Nelson say their sources lack.
- What the registration does not hold: direction-resolved labels. HPO annotations are per disease, and the profile
  says every gene enters as "a full knockout at magnitude 1". So as registered the project cannot test direction on
  held-out data. It would need a small labelled set of genes with distinct loss and gain phenotypes (candidates:
  the phenotype-level mechanism calls of Badonyi 2025, the channel maps of Brunklaus 2022), used as a known-answer
  check, plus the signed-against-unsigned comparison as a registered contrast.
- **My inference, a design point to check:** a linear-response encoder returns exactly opposite states for seeds of
  opposite sign. Mirror phenotypes then come out naturally, but the U-shaped pattern, where loss and gain give the
  same symptom (Auwerx 2024; Milind 2026), can only arise in the head, and only if a module can fire on either sign.
  Whether the registered noisy-OR head allows that is a question for the owner's documents, which I did not read at
  that level. If it does not, the model cannot represent a pattern the dosage literature reports as common.
- Dose is out of scope as built ("most medications enter at magnitude 1", docs/study_sheet.md:187), so partial loss
  against full loss cannot be told apart.

**Clinical or technical.** Both. Technical in what is missing (signed labels, signed propagation tested against
unsigned); clinical in consequence (opposite treatment by direction).

## G4. Why different genes give the same symptoms, and whether molecular convergence predicts behaviour

**Gap, in one sentence.** Many genes with unrelated molecular functions lead to the same psychiatric and
neurodevelopmental symptoms, and it is not known through which shared mechanisms, nor has measured molecular
convergence yet predicted which behavioural phenotype a gene gives.

**Stated by.**
- Fernandez Garcia et al. 2026, Nat Neurosci, PMID 42032432, DOI 10.1038/s41593-026-02247-7 (full text,
  `PMC13156037.txt`): "how these genes converge on similar biological pathways in neurons, and thus give rise to
  similar phenotypes, is unclear" and "It remains unclear how disrupting NDD genes with distinct functions yields
  similar outcomes."
- Kopal et al. 2023, Nat Hum Behav, PMID 36864136, DOI 10.1038/s41562-023-01541-9 (full text, `PMC7615290.txt`):
  "it remains unexplained why many different CNVs escalate vulnerability for the same developmental and psychiatric
  disorders".
- Fiksinski et al. 2023, Mol Psychiatry, PMID 36192458, DOI 10.1038/s41380-022-01783-5 (review; full text,
  `PMC9812786.txt`): "Understanding where and how convergence arises between genetic variation and neurodevelopmental
  processes, and how this relates to the distinct psychiatric manifestations associated with certain pathogenic risk
  variants, remains a challenge for the field."
- Litman et al. 2025, Nat Genet, PMID 40634707, DOI 10.1038/s41588-025-02224-z (full text, `PMC12283356.txt`):
  "we lack a coherent mapping of genetic variation to phenotypes."

**Still open (2024 to 2026).** Worked on directly, and the result sharpens the gap. Fernandez Garcia 2026 knocked out
risk genes in four human cell types and found convergence that "was highly cell-type-specific", but "convergent
networks did not predict behavioral stratification of zebrafish mutants". At the level of patients, Ali et al. 2025,
EBioMedicine, PMID 39891993, DOI 10.1016/j.ebiom.2024.105521 (30 genotypes; full text, `PMC11835590.txt`) found
"genotype explained limited variation in these scores (η² between 11.8 and 21.4%), indicating more convergence than
divergence in autism phenotype across rare variant genotypes", in line with Chawner et al. 2021, Am J Psychiatry,
PMID 33384013 (full text, `PMC8022239.txt`): "variability between groups was low (1% to 21% depending on trait)".
Litman 2025 links four phenotype classes to distinct genetic programmes, using patient-level data. So: convergence is
measured, its mechanism and its link to symptoms are not. Open.

**Closest prior work.** Fernandez Garcia 2026, which also has an in silico perturbation model (knockouts only);
Parenti et al. 2020, Trends Neurosci, PMID 32507511 (review; abstract only): the proteins "appear to converge on common
pathways, such as synaptic plasticity/function, chromatin remodelers and the mammalian target of rapamycin (mTOR)
pathway"; Aarts et al. 2026, Genome Biol, PMID 41715205 (full text, `PMC13020049.txt`), network propagation for
phenotypic diversity in ciliopathies, who ask the same question in another field: "It remains unclear to what extent
this phenotypic diversity can be attributed to the disease-causing genes".

**Fit.**
- What the project could show: the noisy-OR head is a formal statement of equifinality, "any one sufficient module can
  produce a symptom" (docs/research_summary.md:37-38), and the registered nosology readout asks whether symptoms group
  by shared module beyond what label co-occurrence returns, "the readout's only positive claim"
  (docs/preregistration.md:2102-2104). That is a model-based answer to "why the same symptoms": a named module, on
  curated physiology, shared by genes that share a symptom. The sufficiency test of modules is the check that a module
  is doing the work.
- What it would need: nothing new for the readout itself. To speak to this literature it would need the modules
  compared with the convergent pathways these papers name (synaptic, chromatin, mTOR, mitochondrial), which is a
  known-answer comparison not yet registered.
- What it cannot show: that the module is the real mechanism (no causal claim, docs/preregistration.md:3431-3432);
  cell-type-specific convergence as measured in cells; or anything within a genotype. The patient-level finding that
  genotype explains 1 to 21 percent of trait variance is a ceiling on what any gene-level model can say about an
  individual, and it should be stated beside any result.
- Record to keep in view: on the earlier metabolic slice "0 of 62 module rows passed the sufficiency test" (profile
  section 8; history, not the current graph).

**Clinical or technical.** Mainly scientific and technical; the clinical link is through G2.

## G5. Psychiatric features of rare genetic conditions are under-recorded, and predictors read missing as absent

**Gap, in one sentence.** Psychiatric and behavioural features are recorded thinly and unevenly in the reports and
ontologies that gene-to-phenotype labels come from, and methods that predict gene phenotypes treat an unrecorded
feature as a true negative, with no model of how likely a psychiatric feature was to be recorded.

**Stated by (the recording problem).**
- AlMail et al. 2024, npj Genom Med, PMID 38582909, DOI 10.1038/s41525-024-00408-w (review of 200 reports of new
  genetic conditions and a Delphi consensus; full text, `PMC10998895.txt`): "less than 10% of publications provided
  details regarding neuropsychiatric diagnoses and “behavioural issues”", and "Follow-up reports (n = 95) rarely
  contributed this additional phenotype data."
- Sanders et al. 2019 (full text, `PMC8656349.txt`): "our knowledge of individuals with RGDs is biased toward those who
  are clinically identified and thus likely more severely affected, with milder cases ... and atypical presentations
  under-represented"; "This reporting bias, which is likely to be present for most RGDs, complicates comparisons
  across neuropsychiatric domains and between RGDs."
- Gargano et al. 2024, Nucleic Acids Res, PMID 37953324, DOI 10.1093/nar/gkad1005 (the HPO's own report; full text,
  `PMC10767975.txt`): "the subjective and contextual nature of behavioral abnormalities creates challenges for
  representation as ontology terms".
- McInnis et al. 2025, Biol Psychiatry, PMID 40414449, DOI 10.1016/j.biopsych.2025.05.014 (review; full text,
  `PMC12820783.txt`): "ontologies remain largely absent in mental health research and clinical care".
- Peall et al. 2024, Nat Rev Neurol, PMID 38001363, DOI 10.1038/s41582-023-00896-x (review; abstract only): genetic
  brain disorders "for which in-depth, cross-spectrum clinical phenotyping is rarely undertaken".
- Neuhaus et al. 2024, J Neurodev Disord, PMID 38622540, DOI 10.1186/s11689-024-09532-1 (full text,
  `PMC11017562.txt`): "We currently know little about the psychiatric phenotypes of rare genetic variants associated
  with ASD".
- Degenhardt et al. 2021, Eur Child Adolesc Psychiatry, PMID 33772393 (editorial, peer review not determined, so
  cited only beside the sources above; full text, `PMC8019420.txt`): "the majority of published case reports/series
  pertaining to specific genetic diagnoses do not include detailed information on the patients' mental status and
  history".

**Stated by (the method problem).**
- Kulmanov and Hoehndorf 2020 (full text, `PMC7710064.txt`): "we consider the absence of knowledge about an
  association as a negative association ... However, current gene–phenotype associations in databases are not complete
  and some of the false positive predictions generated by our method may actually be a correct association."
- Liu and Zhu 2021, Phenomics, PMID 36939789, DOI 10.1007/s43657-021-00019-w (review of HPO prediction methods;
  abstract only, PubMed Central returned no full text): "we point out several potential topics to be worthy of
  exploration including the selection of negative HPO annotations and detecting HPO misannotations."
- That no published method models the chance of a psychiatric feature being recorded is **my inference**: none of the
  HPO predictors found in the search (DeepPheno 2020, the methods reviewed by Liu and Zhu 2021, PhenoLinker 2025,
  INDIGENA 2026) describes one in the text I read, and I did not read every method paper.

**Still open (2024 to 2026).** On recording, there is movement: the HPO held "two workshops in 2023 to create new
behavioral terms and improve the structure of the behavioral portion of the HPO" (Gargano 2024), and AlMail 2024
issued reporting recommendations. Neither changes the annotations already in use, and the 2025 and 2026 sources above
still describe the gap. On method, the two newest predictors I read keep the link-prediction setting (Mellina Andreu
et al. 2025, Artif Intell Med, PMID 40446589, abstract only; Zhapa-Camacho and Hoehndorf 2026, Bioinformatics, PMID
42166723, full text `PMC13242216.txt`). Open.

**Closest prior work.** DeepPheno 2020, which checked its false positives against later HPO releases; the review by
Liu and Zhu 2021. Positive-unlabelled learning for these labels is on the profile's own list of fitting gaps and is
presumably covered by the technical lens.

**Fit.**
- What the project could show: its likelihood is positive-unlabelled with "a labelling propensity tied to literature
  popularity" and unobserved pairs "are unlabelled" (profile, "DISTINCTIVE CHOICES"). It could show, on planted worlds
  and on the held-out set, whether modelling the propensity changes which gene and symptom pairs are ranked high
  compared with treating missing as absent, and report this for psychiatric HPO terms, the labels the sources above
  say are the worst recorded.
- What it would need: the propensity as registered follows literature popularity of the gene. The sources above
  describe a second kind of missingness, by kind of phenotype (psychiatric features are skipped even in well-studied
  genes) and by the specialty of the reporting clinician. A propensity that differs by symptom is not in the
  registration as the profile describes it; whether to add one is the owner's decision.
- What it cannot show: which unlabelled pairs are true. The evidenced negatives are medications only (profile note 5:
  about 70), there are none for genes, and discovery is not claimed (docs/preregistration.md:3432-3433). A release-date
  check in the manner of DeepPheno (do high-ranked unlabelled pairs appear in a later HPO release) would be a time
  split, which the owner set aside on 23 November 2026.
- A consequence for every other gap here: with the frequency filter at 0.30 and under-recording, the gene labels for
  psychiatric symptoms may be few. That count should be read off the rebuilt labels before any gap is chosen.

**Clinical or technical.** Technical, with a clinical cause.

## G6. Gene-to-phenotype benchmarks reward node degree and memorised associations

**Gap, in one sentence.** Network-based predictions of gene and phenotype links are scored on benchmarks where node
degree and study bias alone do as well as the methods, and where a gene's phenotypes can leak through its disease, so
published accuracy does not show that mechanism was learned.

**Stated by.**
- Yilmaz et al. 2025, Proc Natl Acad Sci USA, PMID 40493194, DOI 10.1073/pnas.2416646122 (full text,
  `PMC12184500.txt`): "benchmarking data used for validation are severely biased to the extent that a simple
  predictive model that uses bias as the only feature outperforms sophisticated models", and "this bias persists even
  when different network snapshots are used for evaluation".
- Zietz et al. 2024, GigaScience, PMID 38323677, DOI 10.1093/gigascience/giae001 (full text, `PMC10848215.txt`): "We
  discover that performance attributable to factors other than degree is often only a small portion of overall
  performance."
- Zhapa-Camacho and Hoehndorf 2026 (full text, `PMC13242216.txt`): a supervised signal "may introduce bias as the model
  can “memorize” known associations rather than learning generalizable patterns from phenotype data alone (Alghamdi et
  al. 2022), or predict entirely based on the number of times a certain disease or gene was seen during training
  (Smaili et al. 2019)".
- Kulmanov and Hoehndorf 2020 (full text, `PMC7710064.txt`), on a baseline that scored 0.98 AUROC: "The reason for this
  nearly perfect prediction is that most of the OMIM diseases are associated with only one gene and share almost same
  phenotype annotations as their associated genes because of how the gene–phenotype associations have been generated".

**Still open (2024 to 2026).** Named and partly answered in general network biology: Yilmaz 2025 propose weighted
evaluation "focusing on low-degree nodes"; Zietz 2024 give a permutation baseline for degree. Both concern
interaction or generic edge prediction. I found no gene-to-HPO or psychiatric phenotype benchmark that reports
performance within degree strata, against a rewired graph and under a split by disease cluster; that this
combination is absent is **my inference** from the searches. Open for this task.

**Closest prior work.** Zietz 2024 (degree-preserving permutation as a baseline, the same idea as the project's H2);
Yilmaz 2025; Aarts 2026, who report that propagation over overlap "resulted in only a modest improvement in
predictions". The technical lens should hold the wider literature; I list this gap here because the leak described
by Kulmanov and Hoehndorf is specific to genes and their diseases.

**Fit.**
- This is the part of the project that stands even if the model fails: "a measured account of how much apparent signal
  in this task is leakage and node degree" (docs/research_summary.md:43, 69). Registered pieces map one to one: genes
  held out by disease cluster against the disease leak, H1 "also within degree strata" against degree, H2 real against
  rewired graph against the degree sequence, and permuted-label and permuted-target controls
  (docs/preregistration.md:3434-3441, 1857-1860).
- What it would need: nothing beyond the registration, other than the confirmatory run, which has not happened ("no
  held-out set drawn", profile section 8).
- Limit: one task, one graph, one held-out seventh. It is a measured case, not a general benchmark, unless the split
  and controls are released for others to use.

**Clinical or technical.** Technical.

## G7. Symptom-level effects of most rare variants are unmeasured

**Gap, in one sentence.** Rare variants have been tied to diagnoses, but their effects on individual symptoms and
dimensions, especially mood and anxiety, have been measured for few genes and loci.

**Stated by.**
- Jacquemont et al. 2022, Am J Psychiatry, PMID 35236119, DOI 10.1176/appi.ajp.2021.21040432 (position paper of the
  Genes to Mental Health network; full text, `PMC9345000.txt`): "genomic associations have largely been established for
  categorical diagnoses but the effects of variants on multiple phenotypes and dimensional traits has not been
  investigated on a large scale"; "very little is known about the mechanisms by which genomic variants increase risk
  for NPDs"; "A barrier to achieving this has been a lack of cohorts providing consistent dimensional assessments
  across a broad spectrum of RGDs irrespective of psychiatric diagnoses."
- Mollon et al. 2023, Mol Psychiatry, PMID 36737482, DOI 10.1038/s41380-023-01978-4 (review; full text,
  `PMC10213133.txt`): for autism cohorts "the dimensions that contribute to this risk remain unclear", and IMAGINE-ID
  "is one of few studies to have examined multiple dimensional phenotypes across a range of CNVs".
- Neuhaus et al. 2024 (full text, `PMC11017562.txt`): "the extent to which psychiatric phenotypes differ across these
  groups remains unclear."

**Still open (2024 to 2026).** Being filled for recurrent copy number variants and for autism domains (Ali 2025, 30
genotypes; Neuhaus 2024, three genes). Two further 2025 and 2026 cohort papers came up by title only and were not
read (Sha et al. 2025, Am J Psychiatry, DOI 10.1176/appi.ajp.20240445; Vaez et al. 2026, JAMA Psychiatry,
DOI 10.1001/jamapsychiatry.2026.1064). For most single genes, and for mood, anxiety and obsessive-compulsive items,
open.

**Closest prior work.** Chawner et al. 2019, Lancet Psychiatry, PMID 31056457 (IMAGINE-ID; abstract only); Chawner
2021; Ali 2025; Glasson et al. 2020, J Am Acad Child Adolesc Psychiatry, PMID 31945412 (meta-analysis of ten
syndromes; abstract only).

**Fit.** Low to medium. The project uses symptoms in place of diagnoses, which is the direction this literature asks
for, but it holds no patient data and cannot measure anything new about carriers. Its gene labels are HPO terms
present or absent, without severity (docs/study_sheet.md:209), drawn from the same thin records. It could offer
ranked predictions for unrecorded gene and symptom pairs, but "Hypothesis mining and causation are not claimed"
(docs/preregistration.md:3413-3415). Filling this gap needs cohorts such as IMAGINE-ID or Simons Searchlight, which is
another project.

**Clinical or technical.** Clinical.

## Gaps that are open but rank low for this project

Each is stated as open in the sources read; each needs data or a design the project does not have (profile,
"cannot_show").

- **L1 Why carriers of the same variant differ (variable expressivity, incomplete penetrance).** Sun et al. 2026, Nat
  Commun, PMID 42062284 (full text, `PMC13338134.txt`): "the biological mechanisms underlying this variability remain
  poorly understood." de Masfrand et al. 2024, Eur J Med Genet, PMID 38453051 (abstract only): "Molecular mechanisms
  underlying this incomplete penetrance still need to be identified." Dvir et al. 2026, Trends Genet, PMID 41986224
  (review; abstract only) attributes it to variant features, modifiers, early environment "and developmental noise".
  Needs patient-level genomes and phenotypes. The project models one gene at a time at full magnitude.
- **L2 Ascertainment.** Kingdom and Wright 2022, Front Genet, PMID 35983412 (review; full text, `PMC9380816.txt`):
  penetrance and expressivity are hard to determine "because it is sensitive to ascertainment context". Needs
  population cohorts. For the project it is a caveat on labels (G5), not a target.
- **L3 Polygenic background acting with rare variants.** Jacquemont 2022: "non-additive effects involving variants at
  different loci remain elusive". Combinations are parked in the project (docs/exploration_queue.md item 25).
- **L4 Development and cell type.** Fernandez Garcia 2026 found convergence specific to cell type and stage. The
  project's steady state has no development (docs/study_sheet.md:360).

## What I would tell the owner, in short (my inference)

1. The strongest match on the genetic side is G1 with G2: inborn errors of metabolism are single-gene perturbations of
   exactly the layer the graph is built on, a 2025 review states that the route from metabolic deficit to psychiatric
   symptom is "largely unknown", several of them have a mechanism-matched treatment, and that pairing is what decision
   9.162 needs a known-answer test for. It is also a bounded topic the owner can follow.
2. G3 (direction) is where the project differs most in kind from published predictors, but the registered labels
   cannot test it; it needs a small direction-labelled set and a check of whether the head can represent U-shaped
   dosage effects.
3. G5 and G6 are method gaps the registered design already answers in part; they hold even if the model does not
   beat its baselines.
4. Before choosing, count the gene and symptom labels in the rebuilt data by gene class. If metabolic genes carry
   few psychiatric labels at frequency 0.30 or more, G1 has to rest on a second label source or a lower threshold,
   and that is a decision for the owner.
5. Any claim about genes and symptoms should carry the patient-level finding beside it: genotype explained 1 to 21
   percent of trait variance in the cohorts above.

## Sources found and not used, and what was not done

- Read as abstract only, for lack of a PubMed Central full text: van de Burgt 2023, Peall 2024, Dvir 2026, de Masfrand
  2024, Parenti 2020, Glasson 2020, Chawner 2019, Sriretnakumar 2019, Liu and Zhu 2021, Mellina Andreu 2025, Liu and
  Westerhoff 2023, Heinken 2024, Thiele 2020, Duffy 2025. The publisher pages were not tried through
  `experiments/read_public_page.py`; that is the next route for any of these the owner wants read in full.
- Seen by title only and not relied on: Baglioni 2024 (J Clin Med), Besterman 2025 (Genet Med), Diaz-Santiago 2024
  (Front Pharmacol, a tripartite network linking compounds to HPO terms through shared targets, abstract seen; likely
  the closest published design to joining gene phenotypes and adverse effects, and worth a full read by the
  medication lens), Nguyen 2019 (Nat Commun, abstract seen).
- No preprint is cited. No source addressed text to an AI assistant, other than the instruction block that the
  Consensus tool appends to its results, which is reported and was not acted on.
- No permission request was made, so none was withdrawn. One Europe PMC request answered 503 and was repeated.
- IEMBase's licence was not read.
- Bibliography: `gaps/lens_genetic.bib` holds 44 proposed entries, fields from the PubMed record confirmed against
  Europe PMC (answers saved under `pages_genetic/epmc/`), and eight more commented out because their PMID is already
  in `docs/references.bib` (van de Burgt 2023 as `ref3_burgt2023`, Gargano 2024 as `ref17_gargano2024`, Minikel 2025 as
  `minikel2025sideeffects`, Signorini 2026 as `signorini2026signing`, Kulmanov 2020 as `kulmanov2020deeppheno`,
  Mellina Andreu 2025 as `mellinaandreu2025phenolinker`, Zietz 2024 as `zietz2024probability`, Nguyen 2019 as
  `nguyen2019phenotypes`). For five articles PubMed holds no page field and the article number is taken from Europe
  PMC, as each note says. Built by `gaps/build_bib_genetic.py` from `gaps/bib_notes_genetic.json`.
- Overlap with the other lenses: G5 and G6 touch the technical lens, G2 and the adverse-effect part of G3 touch the
  medication lens. They are kept here for what is specific to genes.
