# Research gaps, lens "mechanistic" (technical: models from perturbation to phenotype)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). The mechanistic lens of the research-gaps pass of 6 December 2026. Model:
> Fable 5.2 (`claude-fable-5-2`) throughout, as its transcript shows; finished. Checked independently on Fable (log
> `research_gaps_2026-12-06_lens_mechanistic.check.progress.md`, verdicts in
> `research_gaps_2026-12-06/verify_verdicts_from_workflow_result.json`): 7 of its 9 gaps upheld, M6 and M7 not upheld
> as worded. The verification did its work and wrote its log on Fable up to step 8; the verdicts it returned to the
> workflow were written on Opus 4.8 after a safety-classifier stop, and its log holds no verdicts. The synthesis
> (`research_gaps_2026-12-06.md`) carries the verifier's corrections; this file is the lens as written. The filing
> note of `research_gaps_2026-12-06.md` gives the models of the whole pass, its checks and where each scratch path
> named here is filed.

Fable pass, 6 December 2026, model claude-fable-5-2. Written section by section; see lens_mechanistic.progress.md.

## 0. How to read this

- Scope: technical gaps for models that go from a molecular perturbation to a phenotype through a curated, signed graph.
  Clinical gaps on nosology, medications and genetics belong to the sibling lenses.
- Evidence rule used: a gap is "stated" only where a peer-reviewed source says it is open, quoted verbatim with the
  sentence number in my saved copy. Anything else is marked "my inference".
- "Full text" below means read by sentence search in the saved copy, not cover to cover. "Abstract only" is said where
  it applies. Saved copies: `pages_mechanistic/ft/<PMCID>.sent.txt` (numbered sentences), with the raw page beside it.
- The project profile is cited as the orchestrator gave it (`profile.md`, file:line into the repository at commit
  e7dfc488). No result exists on the current graph; findings 1 to 16 are history on earlier graphs and are cited as
  history only (CLAUDE.md, "A measurement carries the graph it was taken on").
- No preprint is cited. Every source below is in PubMed as a journal article; none has undetermined review status.

## 1. Gap M1. Mechanistic propagation against simple baselines on held-out perturbations

**Gap (one sentence).** It is not established that a model which propagates a perturbation through curated signed
prior knowledge predicts the phenotype of a held-out perturbation better than node degree, network proximity or a
mean predictor, because the methods of this family have almost no independent benchmarks and the benchmarks that
exist for neighbouring tasks are mostly negative.

**Stated by.**
- Garrido-Rodriguez et al. 2022, Mol Syst Biol, review (PMID 35880747, doi 10.15252/msb.202211036; full text,
  PMC9316933): "As one of the main challenges yet to overcome, we believe that the field lacks benchmark studies to
  determine the validity of the many assumptions made by each method" [496]; "We could not find an independent study
  that benchmarked the methods described in this Review" [457].
- Svinin and Glaab 2025, Brief Bioinform, systematic review (PMID 41348604, doi 10.1093/bib/bbaf654; full text,
  PMC12703490): "This diversity, combined with the absence of comprehensive ground truth datasets, makes standardized
  benchmarking potentially misleading" [345].
- Hosseini-Gerami et al. 2023, BMC Bioinformatics (PMID 37072707, doi 10.1186/s12859-023-05277-1; full text,
  PMC10111792): "there are few benchmarking studies in this field due to this complexity and lack of ground truth
  data, hence more benchmarking studies are required" [52].
- Kernfeld et al. 2025, Genome Biol (PMID 41250104, doi 10.1186/s13059-025-03840-y; full text, PMC12621394): "most
  evaluations are negative, with very simple baselines often performing at least as well as the benchmarked methods"
  [341]; with prior networks "the mean, median, or empty network always remained among the top performers" [175].
- Ahlmann-Eltze, Huber and Anders 2025, Nat Methods (PMID 40759747, doi 10.1038/s41592-025-02772-6; full text,
  PMC12328236): "prediction of perturbation effects still remains an open challenge, as our present work shows" [111].
- Liu, Zhang and Uhler 2026, PLoS Comput Biol (PMID 41628222, doi 10.1371/journal.pcbi.1013194; full text,
  PMC12885384): "mechanistic models hold greater potential for extrapolation as they capture regulatory information"
  [28], but "their applications have been limited to relatively small studies due to simplistic parametric
  assumptions" [31].

**Still open (2024 to 2026).** Partly worked on, not closed, and not for clinical phenotypes. The benchmarks of 2025
and 2026 all score gene-expression readouts in cell lines: Vinas Torne et al. 2025, Nat Biotechnol (PMID 40854979;
full text, PMC13271886): "predicting responses to unseen perturbations is substantially harder than standard metrics
suggest" [14]; Wei et al. 2025, Nat Methods (PMID 41381899; abstract only): "concerns remain about their true
efficacy"; Li et al. 2026, Sci Adv (PMID 42715312; full text, PMC13557097): "no method consistently generalized across
cell types" [9]. One counterpoint: Miller et al. 2026, Nat Biotechnol (PMID 42823510; abstract only): "Under
well-calibrated metrics, we find that deep-learning-based genetic perturbation models can outperform uninformative
baselines", so the choice of metric is itself part of the open question. I found no 2024 to 2026 benchmark that scores
a signed mechanistic propagation model on recorded clinical phenotypes of held-out genes and medications.

**Closest prior work.** Santolini and Barabasi 2018, PNAS (PMID 29925605, doi 10.1073/pnas.1720589115; abstract only,
the connector returned no full text): "simple dynamically agnostic models are sufficient to recover the strength and
sign of the biochemical perturbation patterns observed in 87 biological models for which the underlying kinetics are
known"; "a simple distance-based model achieves 65% accuracy". This is the nearest published support for a
linear-response encoder without kinetic parameters, on small curated kinetic models and molecular readouts.
Nilsson et al. 2022, Nat Commun (LEMBAS; PMID 35654811; full text, PMC9163072) solves a recurrent network on a signed
prior network to a steady state at genome scale, with expression readouts. Liu et al. 2019 (CARNIVAL, PMID 31728204)
and Dugourd et al. 2021 (COSMOS, PMID 33502086) are the signed causal-reasoning methods the reviews above cover.

**Fit.** Direct. H1 is this comparison: "model minus best of six baselines, paired bootstrap over leakage groups"
on macro and micro AUPRC, also within degree strata (docs/preregistration.md:3434-3441), with baselines that include
popularity, degree, a random walk and TransE (docs/preregistration.md:3424-3427). What the project adds to the
literature is the readout (symptom labels, not expression) and the split (disease clusters and mechanism targets).
What it needs beyond the design to answer the cited papers squarely: a mean-of-training-labels predictor named among
the baselines (Kernfeld's "most influential contribution ... is the mean baseline" [345]; the registered popularity
baseline may already be this, which I did not check in the code), and a statement of the metric's calibration in the
sense of Miller 2026. A negative H1 is itself a reportable answer to this gap (docs/research_summary.md:43, 69).
History only: on the October metabolic slice no trained model beat the random walk (finding 5).

**Kind.** Technical.

## 2. Gap M2. How much of a network model's score is node degree and literature popularity

**Gap (one sentence).** For network-based prediction it is usually unknown how much performance comes from the
specific wiring and how much from node degree, which tracks how well studied a node is, and degree-preserving controls
are still uncommon outside a few recent papers on unsigned graphs.

**Stated by.**
- Zietz et al. 2024, GigaScience (PMID 38323677, doi 10.1093/gigascience/giae001; full text, PMC10848215): "We discover
  that performance attributable to factors other than degree is often only a small portion of overall performance"
  [32]; "Researchers seeking to predict new or missing edges in biological networks should use our permutation
  approach to obtain a baseline" [33].
- Rahimi et al. 2026, Bioinform Adv (PMID 43115712, doi 10.1093/bioadv/vbag344; full text, PMC13817455): "it remains
  unclear whether improvements from graph-based models reflect biologically meaningful interaction structure or
  generic properties of graph topology" [20].
- Lazareva et al. 2021, Brief Bioinform (PMID 33782690, doi 10.1093/bib/bbab066; abstract only): the tested methods
  "do not produce biologically more meaningful candidate disease modules on widely used PPI networks than on random
  networks with the same node degrees"; they "mainly learn from the node degrees and mostly fail to exploit the
  biological knowledge encoded in the edges".
- Yilmaz, Yorgancioglu and Koyuturk 2025, PNAS (PMID 40493194, doi 10.1073/pnas.2416646122; full text, PMC12184500):
  "this bias persists even when different network snapshots are used for evaluation" [23], and it "propagates bias to
  downstream computational tasks (e.g., disease gene prioritization, drug target prediction ...)" [60].
- Garrido-Rodriguez et al. 2022 (as above): "a small proportion of well-studied proteins accounts for the majority of
  interactions" [463]; "It is still unclear whether this is an inherent property of biological networks, or whether it
  is a product of annotation preferences introduced by humans" [464].
- Hosseini-Gerami et al. 2023 (as above): "target recovery heavily depends on target connectivity (number of edges)
  in a given network" [385].

**Still open (2024 to 2026).** Answered case by case, in opposite directions, and only on unsigned graphs. Rahimi 2026
found the real STRING network beat 25 degree-preserving rewirings for gene essentiality (full text [30]). Briere et
al. 2026, Bioinformatics (PMID 42623034, doi 10.1093/bioinformatics/btag608; full text, PMC13520922) permuted
indication triples in a knowledge graph and "find no evidence that predictions are driven by degree alone" [13].
Zietz 2024 and Lazareva 2021 found the opposite in their tasks. So the question has to be asked again for each task
and graph; nobody has asked it for a signed physiology graph with symptom labels (my inference from the searches of
this pass, listed in the progress log).

**Closest prior work.** Zietz 2024 (the XSwap permutation baseline on Hetionet) and Rahimi 2026 (rewired controls for
a graph network).

**Fit.** Direct, and the project is unusually well equipped. H2 compares the real graph with a rewired graph
(docs/preregistration.md:3439-3441); H1 is read within degree strata; the label likelihood ties the labelling
propensity to literature popularity; permuted-label and permuted-target controls are registered
(docs/preregistration.md:1857-1860, 1924-1927). This is the "measured account of how much apparent signal in this
task is leakage and node degree" that the project promises even if the model fails (docs/research_summary.md:43, 69).
Beyond the design: the number of rewirings behind H2 should be large enough to support the claim (Rahimi used 25 per
condition; the project's own withdrawn claim from a 2-swaps control shows the risk), and a rewiring that preserves
signed and typed degree is a different control from one that preserves plain degree, so the report should say which
was run. History only: on the October slice the random walk read wiring beyond degree at p = 0.048 over 20 rewirings
(finding 8).

**Kind.** Technical.

## 3. Gap M3. Whether learned pathway modules carry biology, and whether their reading is stable

**Gap (one sentence).** For models that build pathway knowledge into their structure it is unresolved whether the
knowledge, and not just the sparsity it imposes, drives prediction and interpretation, and the controls that would
show it (structure-matched random versions, repeated training, shuffled labels) are rarely run.

**Stated by.**
- Caranzano et al. 2026, Brief Bioinform (PMID 42561153, doi 10.1093/bib/bbag425; full text, PMC13446513): "This
  raises a fundamental and largely unexplored question: do BINNs exploit biological knowledge beyond the sparsity they
  impose ...?" [32]; "randomized models achieved performance statistically indistinguishable from biologically
  informed counterparts" [125]; "interpretability outcomes fail to meaningfully distinguish biologically informed
  models from their randomized counterparts" [726]; "our results highlight the need for rigorous, structure-matched
  null models when evaluating biologically informed architectures" [737].
- Esser-Skala and Fortelny 2023, npj Syst Biol Appl (PMID 37816807, doi 10.1038/s41540-023-00310-8; full text,
  PMC10564878): "To date, it is unclear whether or how robustness and bias-susceptibility affect different
  biology-inspired deep learning models" [16]; "(out of 25 models) only the BIOS model was trained in replicates, and
  only the DTox model compared interpretations to networks trained on shuffled labels" [17].
- Selby et al. 2025, Front Artif Intell, systematic review (PMID 40746431, doi 10.3389/frai.2025.1595291; full text,
  PMC12310660): "standard terminology and clear design practices—fostering scientific reproducibility, robustness and
  generalizability—do not yet exist" [49].
- Nilsson et al. 2022 (as above): "parameters were not identical between reference and trained models ..., presumably
  due to lack of identifiability" [213].

**Still open (2024 to 2026).** Open, and sharpened. Caranzano 2026 is the first broad test (29 models) and its answer
is negative for the architectures tested. Nordenstorm et al. 2026, Bioinformatics (PMID 42502984,
doi 10.1093/bioinformatics/btag556; full text, PMC13457084) gives a partial positive for one model family: spurious
edges added at random are pruned more than prior-knowledge edges "provided the model is regularized with a
sufficiently large L2 norm" [16]. Caranzano's own proposal for what comes next is "biologically informed constraints
that more directly influence the learning objective, such as ... mechanistic consistency penalties ... rather than
relying solely on architectural masking" [736]. No paper found shows a model whose modules pass both a
structure-matched null and a repeated-training check.

**Closest prior work.** Caranzano 2026 (the null), Esser-Skala and Fortelny 2023 (the replicate and shuffled-label
controls on P-NET), Nilsson 2022 (a steady-state model on a signed prior network whose fitted parameters were not
identifiable).

**Fit.** Good on design, unproven on results. The project's biology enters through propagation dynamics and not only
through a mask, which is the direction Caranzano points to; "the physiology is almost parameter-free and the head is
almost all of the budget" (profile, docs/study_sheet.md:159). It registers a rewired-graph control, a permuted-target
control, planted synthetic worlds for the method and description-length pricing of modules (planted data only). The
registered module readouts are descriptive: "The equifinality indices are descriptive only"
(docs/preregistration.md:3413-3415). To claim anything against this gap the project would need, beyond its design as
I read the profile: (a) modules compared with modules learned on a structure-matched random graph, reported as a
readout and not only as the H2 score difference; (b) stability of module membership over repeated training seeds;
(c) the planted-world recovery rate stated as the ceiling of what the method can identify. History only: on the
October slice 0 of 62 module rows passed the sufficiency test, and on ten development pilots 314 of 400 module
supports were mixed, so this is the gap where the project's own early evidence is weakest.

**Kind.** Technical.

## 4. Gap M4. Signs: how little is known, how often sources disagree, and whether signs add anything to diffusion

**Gap (one sentence).** The sign of most molecular interactions is unknown or disputed between resources, and whether
a model that uses signs and directions predicts phenotypes better than unsigned diffusion over the same graph has, as
far as this pass could find, no published head-to-head test.

**Stated by (first half).**
- Garrido-Rodriguez et al. 2022 (as above): "we only know the function (e.g., activatory or inhibitory) of less than
  5% of the known phosphorylations that occur in human cells" [461].
- Turei et al. 2021, Mol Syst Biol (OmniPath; PMID 33749993, doi 10.15252/msb.20209923; full text, PMC7983032):
  "Cross-checking the interaction directions and effect signs between resources reveal contradictory information
  which is either a sign of mistakes or reflects on limitations of our data representation" [140]; "60% of the
  interactions were described by only one resource" [151].
- Signorini, Kupiec and Sharan 2025, Bioinformatics (PMID 41429577, doi 10.1093/bioinformatics/btaf674; full text,
  PMC12781092): experimental measurement of interactions "reveals only the existence of an interaction without any
  information on its functional roles" [7]; "scarcity of directionality on our interactions likely reduces the
  predictive power of our model" [290].
- Svinin and Glaab 2025 (as above): "Key methodological priorities include providing probabilistic confidence scores,
  ensuring robustness to observational noise, and avoiding overextension of signal propagation to distant, unobserved
  nodes" [356].

**Second half is my inference.** No source read here says in words that the signed-against-unsigned comparison is
missing. The reasoning: the diffusion models that predict treatment or adverse effects are unsigned (Ruiz, Zitnik and
Leskovec 2021, Nat Commun, PMID 33741907, doi 10.1038/s41467-021-21770-8; full text, PMC7979814, "biased random
walks" [29]; a search of its text for activation, inhibition or direction found no treatment of sign); the signed
methods are scored on molecular readouts (Santolini 2018; Nilsson 2022; Signorini 2025); a Consensus search on
6 December 2026 for signed against unsigned prediction of indications, adverse effects or phenotypes returned only
work on signed links between compounds or between compounds and targets. This agrees with the project's own searches
of 7 October and 28 November 2026 (docs/research_summary.md:254). Three searches are not proof of absence.

**Still open (2024 to 2026).** Sign inference improved (Signorini 2025 predicts signs from knockout data), which
helps the first half. Nothing found addresses the second half.

**Closest prior work.** Santolini and Barabasi 2018 (sign of the response from topology); Ruiz 2021 (unsigned
diffusion to treatment and adverse reactions); Signorini 2025 (learning signs).

**Fit.** Direct on the second half: the tested model is signed linear response and two registered baselines are an
unsigned random walk and TransE on the same graph, so H1 already contains the comparison. To make it a clean answer
the project would need one more arm that the profile does not list: the same encoder with all signs set positive (or
signs permuted within relation), since the random walk differs from the encoder in more than sign. On the first half
the project has its own audit to report: finding 17, 376 of 382 electrogenic reactions carrying the wrong electrical
sign on the 4 November 2026 graph, and 3,795 regulation edges on which two CollecTRI releases disagree; the tested
model was chosen because its steady state permits reading "whether a disputed sign is identifiable at all" (profile,
configs/registered_rules.json). A sign audit of a merged physiology graph is a small, concrete contribution that the
quoted reviews ask for and that needs nothing beyond the design.

**Kind.** Technical.

## 5. Gap M5. One causal graph across signalling, regulation and metabolism

**Gap (one sentence).** Putting metabolism into the same causal graph as signalling and gene regulation still rests
on a crude sign convention for reactions, and metabolic models on their own do not reach brain-specific phenotypes.

**Stated by.**
- Dugourd et al. 2021, Mol Syst Biol (COSMOS; PMID 33502086, doi 10.15252/msb.20209730; full text, PMC7838823): "we
  converted the reaction network of Recon3D into a causal network where metabolite reactants 'activate' metabolic
  enzymes, and metabolic enzymes 'activate' metabolite products" [369]; "This first approximation assumes that
  metabolite abundances are only driven by their production rates" [370]; "We plan to refine this in the future to
  include that metabolite abundances can change as a result of consumption as well" [371]; and the method "will find
  putative explanations within the existing prior knowledge that may not be the true mechanism" [361].
- Svinin and Glaab 2025 (as above): "Next-generation methods should jointly analyze multiple molecular layers while
  accounting for their specific properties" [355].
- Liu and Westerhoff 2023, J Inherit Metab Dis (PMID 36880400, doi 10.1002/jimd.12603; abstract only): for
  phenylketonuria flux balance analysis of one compartment predicts reduced growth, "However, the PKU phenotype is lack
  of development of brain function specifically"; the two amino acids share a transporter, "However, FBA does not
  accommodate such competitive interactions".
- Geerts et al. 2020, CPT Pharmacometrics Syst Pharmacol, NIH workshop report (PMID 31674729, doi 10.1002/psp4.12478;
  full text, PMC6966183): "A major challenge is to couple models of processes of metabolism that are governed by the
  distributed properties of complex organ systems" [325].

**Still open (2024 to 2026).** Open. Work seen in search results only and not read: whole-body infant metabolic models
that predict biomarkers of inherited metabolic disease (Zaunseder et al. 2024, Cell Metab,
doi 10.1016/j.cmet.2024.05.006) and hybrid neural and constraint-based models for microbes (Faure et al. 2023, Nat
Commun, doi 10.1038/s41467-023-40380-0). Both stay inside metabolism and predict metabolite or growth readouts, on the
evidence of their abstracts. Liu and Westerhoff 2023 extended flux balance analysis by hand for one disorder.

**Closest prior work.** COSMOS (one signed graph across the three layers, used to explain omics data, not to predict
phenotypes of held-out perturbations); Liu and Westerhoff 2023 (competition at a shared transporter, dopamine and
serotonin synthesis as brain function).

**Fit.** Partial. The graph joins Human-GEM, OmniPath, CollecTRI, ChEMBL targets and a Reactome neuronal layer with
signed, typed edges (README.md:37-41, 53-54), and the project can show "one model in which a monogenic disorder and a
medication acting on the same chemistry meet in one module" (docs/study_sheet.md:141). The registered tests score
symptom labels, so they cannot show that the metabolic sign convention is right. That would need a check the design
does not register on the current graph: predicted against measured directions of metabolite change for inborn errors.
History only, on an earlier graph: the untrained linear response agreed with measured metabolite directions less often
than the majority direction, 0.593 against 0.757 (finding 10 as corrected on the study sheet). Competition between
two compounds for one enzyme or transporter, the mechanism Liu and Westerhoff needed, is parked in the project
(exploration queue item 25). So this gap is real and near the project, but claiming it needs work outside the
registration; rank it below M1 to M4.

**Kind.** Technical.

## 6. Gap M6. From molecular target to clinical symptom scale

**Gap (one sentence).** Mechanistic models in neuroscience and psychiatry mostly stop at molecular or circuit
biomarkers, and a tested model that carries a molecular perturbation through to items of clinical symptom scales is
still described as a major open challenge.

**Stated by.**
- Bloomingdale et al. 2021, CPT Pharmacometrics Syst Pharmacol, review (PMID 33719204, doi 10.1002/psp4.12607; full
  text, PMC8129713): "Integration of models representing different neurobiological scales from the cellular and
  molecular level to neural circuitry, brain, and ultimately functional and behavioral clinical end points remains a
  major challenge" [30]; of one platform model: it "reflects multiple biomarkers of neuronal functioning, but lacks
  any connection to clinical outcomes" [44].
- Geerts et al. 2020 (as above): "As experimental data are typically acquired on a single biophysical scale, it
  remains challenging to link multiscale data types" [155].
- Halassa et al. 2025, Cell Rep Med, review (PMID 40300598, doi 10.1016/j.xcrm.2025.102094; full text, PMC12147853):
  psychiatry "can potentially achieve what it heretofore has lacked—a vertically integrated theory of brain function
  that links molecular structures with neural functions" [57]; "even a known lesion ... can yield heterogeneous
  symptoms whose circuit-level explanation remains an open question" [79].
- Chesebro et al. 2025, Biol Psychiatry Cogn Neurosci Neuroimaging, review (PMID 39481469,
  doi 10.1016/j.bpsc.2024.10.011; abstract only): "the same circuit can have multiple points of failure, each of which
  results in a different type of dysregulation, and thus elicits distinct cascades downstream that produce divergent
  signs and symptoms".

**Still open (2024 to 2026).** Open. The nearest recent work predicts symptoms as adverse effects from a knowledge
graph, without a mechanistic propagation step: Huang et al. 2026, Transl Psychiatry (HHAN-DSI; PMID 41876492,
doi 10.1038/s41398-026-03971-1; full text, PMC13040068). It is trained on SIDER, tested on OFFSIDES, and explains
predictions with attention weights over paths; its stated limits include that it does not "differentiate between
drug SEs and indications" and does not model dose [262, 263]. The reviews of 2025 still state the gap as above.

**Closest prior work.** Circuit-level systems pharmacology models reviewed by Geerts 2020 and Bloomingdale 2021
(molecule to firing to a clinical scale for single disorders); Huang 2026 (graph learning from targets to
central nervous system adverse effects).

**Fit.** Partial, and it should be worded with care. The project does go from molecule to symptom items (PHQ-9, GAD-7,
Neuropsychiatric Inventory, HAM-D item 14, Y-BOCS; docs/preregistration.md:74-79, 98-100) and it joins genes and
medications in one model, which none of the cited models does. Its noisy-OR head lets several mechanisms produce one
symptom, which matches Chesebro's point about many routes to one sign. But it skips the circuit level: the head is a
learned statistical map from steady-state molecular activity to symptoms, so it cannot claim the "vertically
integrated theory" Halassa describes, and labels are present or absent, not scale scores (docs/study_sheet.md:209).
What it can show against this gap: whether molecular-level propagation alone carries symptom-level signal under a
leakage-controlled split, a lower bound on what a full multiscale model must beat. Decision 9.162's third test,
derived relief against published per-item trial effects, is the closest the project comes to a clinical scale; its
sources belong to the medication lens.

**Kind.** Both (technical method, clinical readout).

## 7. Gap M7. Which targets produce which adverse effects, tested without leakage

**Gap (one sentence).** It remains unclear which of a medication's targets cause its adverse effects, network models
that predict adverse effects from targets overpredict, and the published tests seldom hold out by mechanism or
separate adverse effects from indications.

**Stated by.**
- Ietswaart et al. 2020, EBioMedicine (PMID 32565027, doi 10.1016/j.ebiom.2020.102837; full text, PMC7379147):
  "drugs can often bind many different protein targets and it remains unclear which of these targets cause adverse
  effects in the human body" [24].
- Alidoost and Wilson 2024, CPT Pharmacometrics Syst Pharmacol (PMID 38736280, doi 10.1002/psp4.13150; full text,
  PMC11247120): "Network models tend to overpredict drug phenotypes and there is insufficient evidence to validate
  these predictions" [60]; "Network-based methods in drug safety evaluation suffer from low prediction accuracy and
  overprediction due to reliance on accurate side effect pathways" [16].
- Huang et al. 2026 (as above): the model does not "differentiate between drug SEs and indications" [262].
- Huang et al. 2024, Nat Med (TxGNN; PMID 39322717, doi 10.1038/s41591-024-03233-x; full text, PMC11645266): the
  ability of prior models "to identify therapeutic candidates for diseases with incomplete, sparse data and zero-known
  therapies drops drastically" [44]; a model that has seen one indication of a class "does not take a large leap" to
  suggest a neighbouring one [131].

**Still open (2024 to 2026).** Active and not closed. Huang 2026 reports AUPRC 0.364 on SIDER against 0.253 to 0.281
for three learned baselines [111]; my sentence search of its text found no degree-only baseline, no rewired-graph
control, no split by mechanism target and no use of edge signs (search terms in the progress log; absence in a search
is weaker than a statement). Diaz-Santiago et al. 2024, Front Pharmacol (PMID 39911831,
doi 10.3389/fphar.2024.1470931; full text opened for design only) links compounds to HPO phenotypes through shared
targets of genetic disease, the same bridge between genes and medications the project uses, scored by overlap with
SIDER. Toonsi, Schofield and Hoehndorf 2026, Bioinformatics (PMID 41385310; opened for design only) needs cohort data.

**Closest prior work.** Huang 2026 (central nervous system adverse effects of psychiatric medications); Diaz-Santiago
2024 (genes and compounds joined through phenotypes); Alidoost and Wilson 2024 (label adverse effects from interaction
neighbourhoods).

**Fit.** Direct for the medication arm. Labels are SIDER 4.1 and OnSIDES label adverse events, medications are held
out by a partition of mechanism targets (docs/preregistration.md:1641-1648), unobserved pairs are treated as
unlabelled with a propensity model, and relief is kept apart from induction ("Relief is not trained",
docs/preregistration.md:3540-3542), which answers the limit Huang 2026 states about indications. The project cannot
claim causation of an adverse effect by a target (`induces` "is not an assertion that the perturbation causes the
symptom", docs/preregistration.md:3431-3432) or dose dependence (most medications enter at magnitude 1,
docs/study_sheet.md:187). Useful beyond the design: scoring Huang 2026's task definition, or at least its SIDER subset,
under the project's target-partition split would make the two results comparable.

**Kind.** Both.

## 8. Gap M8. Splits that test generalisation to an unseen entity

**Gap (one sentence).** Random and even cold-start splits overstate how well graph models generalise to unseen
entities, and the published corrections (redundancy removal, complex-aware folds, independent test sets) have not
been combined into a benchmark for phenotype prediction from genes and medications.

**Stated by.**
- Briere et al. 2026 (as above): "current evaluations often overlook the issue of data leakage, which can
  artificially inflate performance and undermine benchmark validity" [8]; "We compare random and cold-start data
  splits with an independent test set from Orphanet, and observe a substantial performance drop on the latter,
  indicating that current benchmarking practices may overestimate how well KGE models generalize to practical
  applications" [15].
- Picart-Armada et al. 2019, PLoS Comput Biol (PMID 31479437, doi 10.1371/journal.pcbi.1007276; full text,
  PMC6743778): "Standard cross-validation led to over-optimistic performance estimates due to the presence of protein
  complexes" [9].
- Kernfeld et al. 2025 (as above): "expression forecasting performance evaluation has enough degrees of freedom to
  show many methods as the best performer, or at least better than baseline, in ways that are not robust or
  generalizable" [358].
- Yilmaz et al. 2025 (as above): the degree bias "persists even when different network snapshots are used for
  evaluation" [23], so a time split alone does not remove it.

**Still open (2024 to 2026).** Tools exist for single tasks: Briere 2026 for knowledge-graph embeddings on
indications, Yilmaz 2025 for protein interaction prediction. Seen in search results only, not read: Joeres et al.
2025, Nat Commun (DataSAIL, doi 10.1038/s41467-025-58606-8), a general splitting tool. None of these is a benchmark
of gene and medication to symptom prediction; that part is my inference from the searches.

**Closest prior work.** Briere 2026; Picart-Armada 2019 (leakage through protein complexes, the analogue of the
project's leakage through shared diseases).

**Fit.** Direct, and the result survives a failed model. The project registers one held-out seventh, "genes by disease
cluster and medications by a partition of mechanism targets, drawn once and scored once"
(docs/preregistration.md:1641-1648), a bootstrap over leakage groups and three permutation or rewiring controls, all
preregistered with machine-checked rules. Kernfeld's point about degrees of freedom is exactly what preregistration
answers. Limits from the profile: the graph is undated and built over every perturbation
(docs/preregistration.md:3446-3451), and no time split or independent external test set is registered
(docs/preregistration.md:3720), so Briere's strongest check, an independent source, is the one the design lacks.
History only: findings 1 and 12 (grouping by gene leaks through shared diseases; the disease-cluster split divides
most pathways).

**Kind.** Technical.

## 9. Gap M9. Prior knowledge gathered in one context, used in another

**Gap (one sentence).** Curated interactions come mostly from a narrow set of contexts, cancer cell lines above all,
and there is no estimate of how well they transfer to another tissue such as brain, although transferring them is
common practice.

**Stated by.**
- Garrido-Rodriguez et al. 2022 (as above): "Another major limitation of prior knowledge is that it is not directly
  transferable between different biological contexts, despite it being common practice" [468]; "there is no guarantee
  that these interactions also occur outside these conditions" [469]; "'HeLa' is the entity with the most mentions
  within cell lines, and the disease entity 'Neoplasms' appears in 60% of the literature" [105]; "we do not yet have
  an accurate estimate of how much information we are missing in our current prior knowledge" [471].
- Svinin and Glaab 2025 (as above): "PKDBs often exhibit systematic curation/literature biases (e.g.
  overrepresentation of cancer/immunology) that can inflate apparent support in heavily annotated domains and pull
  focus away elsewhere" [349].

**Still open (2024 to 2026).** Open in the sources read; the 2025 review restates it. I did not search for
brain-specific prior-knowledge resources beyond what the project already uses.

**Closest prior work.** Methods that prune a generic network with expression of the tissue at hand (reviewed in
Garrido-Rodriguez 2022).

**Fit.** Weak as a claim, relevant as a stated limit. The project runs the steady state per cell class using Human
Protein Atlas single-nucleus classes and GTEx brain expression, and adds a Reactome neuronal layer, which is the
standard partial answer. Nothing in the registration tests whether a curated edge holds in neurons, and the labels
cannot test it. This belongs in the limitations of the exam, not among its targets.

**Kind.** Technical.

## 10. Ranking for the owner's question

Ordered by how well the project as registered can answer the gap, and how easily the owner can follow it (the exam's bound in CLAUDE.md).
The ranking is my inference from the sections above.

1. **M2, degree and popularity against wiring.** Stated in several peer-reviewed sources, answered so far only on
   unsigned graphs, and the registration already holds the needed controls (H2, degree strata, propensity).
2. **M1, mechanistic propagation against simple baselines.** This is H1. The literature makes a negative result
   informative too.
3. **M8, leakage-controlled split.** A contribution that stands whatever H1 shows; the missing piece is an
   independent test source.
4. **M7, targets to adverse effects.** The medication arm fits a gap restated in 2024 and 2026; one close competitor
   (Huang 2026) to compare against.
5. **M4, signs.** A sign audit plus a signs-removed arm would give a small clean result; the head-to-head being
   missing is my inference, not a quoted statement.
6. **M3, modules.** The most cited current gap of the six technical ones, but the project's early module evidence is
   its weakest and the registered module readouts are descriptive.
7. **M6, molecule to symptom scale.** Fits the stated purpose; the project can give a lower bound, not the multiscale
   theory the reviews ask for.
8. **M5, metabolism in the causal graph.** Real, near the project, needs a metabolite-direction check outside the
   registration.
9. **M9, context transfer.** A limitation to state, not a target.

A compact technical claim that covers 1 to 3 in one sentence: under a preregistered split by disease cluster and
mechanism target, how much of the predictability of recorded psychiatric symptoms from a signed physiology graph is
node degree, how much is wiring, and does mechanistic propagation add to either.

## 11. Limits of this pass

- Reading depth: 30 full texts were read by sentence search, not cover to cover; six sources are abstract only
  (Santolini 2018, Lazareva 2021, Liu and Westerhoff 2023, Chesebro 2025, Miller 2026, Wei 2025), and two of the 30
  (Diaz-Santiago 2024, Toonsi 2026) were opened for their design only. Each is marked where cited.
- "Not found" statements rest on searches listed in the progress log (Consensus x12, PubMed x3) and on sentence
  searches of saved texts. They are not exhaustive; computer-science venues outside PubMed were covered only through
  Consensus.
- Papers seen in search results and not read are named as such (Zaunseder 2024, Faure 2023, Joeres 2025) and are not
  in the bibliography.
- Several 2026 papers are months old; their claims have had little time to be challenged.
- Nothing in the repository was read beyond the profile, so statements such as "the profile does not list a
  signs-removed arm" or "I did not check whether popularity is the mean baseline" should be checked against the code
  and registration before they are used.
- Text addressed to an AI assistant: every Consensus result ends with a block headed "IMPORTANT INSTRUCTIONS" on
  citation format; the PubMed connector's results carry a legal notice and reading instructions. Reported, not acted
  on beyond citing sources by DOI and PMID.
- Model: claude-fable-5-2 throughout; no fallback notice.
