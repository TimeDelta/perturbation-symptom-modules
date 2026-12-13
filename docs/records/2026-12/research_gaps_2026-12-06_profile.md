# Project profile for matching research gaps

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). The profile of the project that the five lens passes of the research-gaps
> pass of 6 December 2026 worked from. Model: Fable 5.2 (`claude-fable-5-2`) throughout, as its transcript shows;
> finished. It was not checked on its own; the synthesis and the critic checked the fit claims built on it against the
> repository. The filing note of `research_gaps_2026-12-06.md` gives the models of the whole pass, its checks and
> where each scratch path named here is filed.

Written 6 December 2026 on claude-fable-5-2 from the repository at commit `e7dfc488` (`/home/user/perturbation-symptom-modules`).
Sources are the project's own documents only; no outside literature was read for this profile. References are
`file:line`; `prereg` is `docs/preregistration.md`, `summary` is `docs/research_summary.md`, `queue` is
`docs/exploration_queue.md`, `sheet` is `docs/study_sheet.md`, `status` is `docs/status.md`, `rules` is
`configs/registered_rules.json`. I read `README.md`, `docs/status.md` and `configs/registered_rules.json` in full,
`docs/research_summary.md` sections 1 to 5 in full and section 6 by search, `docs/preregistration.md` lines 1 to 233 and
items 18, 25, 26, 34, 38, 39 and 40 (the other amendment items by their headings only), `docs/exploration_queue.md`
lines 1 to 100 and the openings of the items cited, and `docs/study_sheet.md` in full, and the first 3,800 characters of rows 9.131 and 9.159 to 9.162 of `docs/open_decisions.md` (`decisions`), which hold the claim and the results recorded after the other documents were last reviewed.

## 1. The question

- Whether a model that routes a localized molecular perturbation through a mechanistic physiology graph, and reads the
  result through a small set of learned pathway modules with a noisy-OR output, predicts which psychiatric symptoms a
  held-out gene or medication is recorded with better than models that use network proximity or node degree alone,
  and whether the learned modules match known mechanisms (summary:30-34; README.md:5-9).
- No diagnosis label is used anywhere, as input or target (README.md:8-9). Symptoms, not diagnoses, are the unit
  (prereg:98-100; summary:251).
- The registered primary claim (amendment item 38, 23 November 2026): "the registered model predicts the labelled
  symptom associations of perturbations held out by leakage group better than the registered baselines, given current
  curated physiology. Hypothesis mining and causation are not claimed. The equifinality indices are descriptive only"
  (prereg:3413-3415).
- Stated purpose: "its purpose is the basis for a data-defined psychiatric nosology" (sheet:9). The owner's words when
  moving the second encoder out of the tested family: "this is more about mechanistically identifiably predictive
  nosology" (prereg:2624-2625).
- A second framing the owner gave for the exam, recorded in the exploration queue: predicting drug interactions such
  as two co-prescribed compounds competing for one clearing enzyme ("I meant for my qual by 'that framing' as
  predicting these types of drug interactions", queue item 25, lines 1453-1462). It is parked, not registered.

## 2. Inputs

### 2.1 Perturbations

- Two types: gene alleles (monogenic disease genes) and medications (README.md:6-7; summary:49-53).
- A gene perturbation seeds its gene node at -1 for a loss or an untyped allele and +1 for a hypermorph; a medication
  seeds its own node at +1 and reaches its targets through signed `targets` edges (as built, sheet:61). As decided and
  not built (item 37h, 37m), a medication's seed is split across its targets by occupancy at its concentration,
  plasma carriers sequester part of it and clearing enzymes feed one clearance node (sheet:61-67).
- Every gene perturbation is a complete knockout at magnitude 1; zygosity and inheritance mode are not represented
  (queue item 20, lines 1213-1225, parked).
- Medication admission: any number of targets since item 33; a compound outside the ATC nervous-system code is
  admitted by a three-part central-action rule read from the label (summary:50-53; prereg:1556, 2255-2259).
- Counts on the one committed release, v0.4 (created 6 October 2026): `evidence_full` 3,910 observations over 1,655
  perturbations and 11 symptoms (status:9); the full-data baselines scored 1,417 perturbations, 1,275 genes and 142
  medications (summary:153-154). After the symptom list was expanded on 7 October 2026: 4,439 positive pairs, 2,211
  kept, 1,793 gene pairs over 925 genes and 418 medication pairs over 61 medications (prereg:115-119). These are
  October counts; the tables of later rebuilds are in `docs/data_layer_rebuild.md`, which I did not read.

### 2.2 The signed physiology graph

- Sources: Human-GEM metabolism with compartments and subsystems, OmniPath signalling, CollecTRI transcriptional
  regulons, small-molecule to protein interactions, ChEMBL medication targets, GTEx brain expression on gene nodes
  and a Reactome neuronal and oxidative layer (README.md:53-54, 155; summary:149-152; prereg:57-58). Cell-class
  expression comes from the Human Protein Atlas single-nucleus classes plus a dopaminergic class (prereg:166-168).
- Size: release v0.4 `graph_full` 33,964 nodes and 255,367 edges (status:9). The graph the registration names,
  `graph_full_neuronal_split_binders_drugs_v5`, was built on 5 November 2026 with 49,834 nodes and 275,006 edges and
  rebuilt on 12 November 2026 with 49,864 nodes and 275,194 edges; it is to be rebuilt again once decision 9.112 is
  built (README.md:37-41; sheet:53-59).
- The edges are signed and typed by relation; the membrane potential is computed from six ion pools by a linearised
  parallel-conductance equation (rules, `membrane_potential_build`). Finding 17: that layer as registered carries the
  opposite of the electrical sign for 376 of 382 electrogenic reactions; a replacement by conductance edges was ruled
  on 4 November 2026 and is not built (summary:141).
- The graph is not held out and carries no dates: "a held-out pair can be predicted because the edges encode the
  research that established it" (prereg:3444-3450).

### 2.3 Symptom labels

- Gene side: Human Phenotype Ontology annotations of monogenic disease genes, grade A, kept when the frequency is at
  least 0.30 (prereg:74-76; summary:49).
- Medication side: adverse events on product labels from SIDER 4.1 and OnSIDES v3.1.1, grade B, kept when the label
  frequency is at least 1 percent or both sources list the pair (prereg:77-79; README.md:116).
- Symptom frame: a symptom enters when it is an item or domain of a standard instrument (PHQ-9, GAD-7, the
  Neuropsychiatric Inventory, HAM-D item 14, Y-BOCS) and has an HPO term, MedDRA preferred terms or both;
  diagnosis-level terms are excluded (prereg:98-100). 24 symptoms in the registered head (prereg:2007).
- Thin symptoms: kept pairs range from 373 (cognitive impairment) to 11 (elevated mood or mania, decreased libido), 1
  (psychomotor retardation) and 0 (catatonia); anhedonia has no pair (prereg:115-122). A symptom is scored with at
  least five positives (rules, `minimum_positives_to_score`).
- Unobserved pairs are unlabelled, not negative (README.md:174). The registered likelihood is positive-unlabelled,
  with a labelling propensity per perturbation type and symptom and a literature-popularity slope (rules,
  `label_likelihood`; prereg:2640-2651). Its open parameters, decision 9.90 (b) to (h), wait on the owner (sheet:20).
- Literature co-mentions (PubTator3, CTD: 214,375 reports over 134,747 papers) are grade E soft priors and "never
  labels or evaluation positives" (README.md:78-83; summary:155).
- A label is a recorded association: "`induces` is the name of the relation those labels are filed under. It is not an
  assertion that the perturbation causes the symptom" (prereg:3431-3432). Medication adverse events "are confounded by
  indication" (queue:1594-1595, quoting assumption A4). The `relieves` relation is not trained and nothing is claimed
  for it (prereg:3540-3542).

## 3. The model and its readout

- One tested model: the noisy-OR head on the linear-response encoder, `confirmatory_v2_linear_response_noisy_or`
  (rules, `tested_models`). The message-passing encoder is a robustness reading outside the tested family (rules,
  `robustness_models`; prereg:2623-2631).
- Encoder as built: a signed seed is propagated through one damped linear operator to a fixed point, once per cell
  class, with the `forward_cone` normalisation (sheet:9, 31, 71, 81; rules, `normalisation`). As decided and not built
  (items 37f and 40): saturation, a bottleneck and a pH ceiling inside the loop, a root-finder for the steady state,
  steady states solved as the exposure rises from rest, each symptom read at its highest logit over the levels
  (sheet:71; prereg:3822-3840).
- Head: 8 learned modules (sets of nodes) by 2 relations; a symptom's probability is a noisy-OR over module
  activations with a leak (prereg:1975-1977, 1998-2002). As built, module membership is a gate per node pushed toward
  zero; as decided on 30 November 2026 and not built (9.158), a module grows from a seed through connected nodes with
  matching responses (sheet:113, 127). No module may hold a node that fewer than two training perturbation sources
  can reach (rules, `module_support_minimum_reach`; prereg:3726-3739).
- Nothing anchors a module to a known pathway; 16 curated pathway modules are a comparison table only (sheet:113).
- Readouts: (i) per perturbation, a probability per symptom; (ii) the learned modules as candidate mechanisms; (iii)
  the nosology readout: each symptom's column of module-to-symptom link probabilities, clustered across symptoms
  (prereg:1975-1978).

## 4. What it is tested on, and how

- Held-out set: one seventh of each side, genes by disease-cluster grouping and medications by a partition of
  mechanism targets, a medication being held out whole when any of its targets is (rules, `held_out_fraction`;
  prereg:1857-1860). It is drawn once and scored once; it has not been drawn (decision 1.1 open; sheet:49;
  summary:73-75).
- Primary score, H1: macro AUPRC and micro AUPRC, each also within degree strata, tested model minus the best of six
  baselines per reading (popularity, degree popularity, two per-type baselines, random walk with restart, TransE),
  above zero by a paired bootstrap over leakage groups, 4,000 resamples, one-sided 0.05, no magnitude floor
  (prereg:3434-3439; rules, `alpha_one_sided`, `bootstrap_unit`, `num_bootstrap`, `floor_rule`). Seeds 0 to 4
  (prereg:179).
- H2, read after H1: the model on the real graph against the same model on a graph rewired within each relation,
  which says whether graph content and not degree alone carries the prediction (prereg:3439-3441). P1, by Holm with
  H2: outside genetic evidence for the modules (a MAGMA coefficient, `docs/records/2026-10/pathway_test_options.md`:97),
  read only behind a stability gate G1 and a faithfulness gate G2 (prereg:1641-1648). Whether P1 is primary at all is
  open, decision 5.2 (prereg:3719-3720).
- Controls: labels permuted within degree strata, a permuted-target control for memorisation of medication identity,
  the rewired graph (prereg:179-182, 1924-1927).
- Secondary: a stratum of held-out medications none of whose targets appears in training, "the study's only estimate
  of extrapolation to a mechanism never trained on, it is underpowered" (prereg:1960-1964).
- Descriptive only, spending no alpha: the nosology readout (item 26), the equifinality indices and the sufficiency
  test (item 38e), a reading by the year a pair was first reported and a reading by how much literature exists on the
  pair (prereg:3452-3465, 3533-3538, 3544-3545, 3689-3699).
- Failure criterion: if the model is not confirmed for H1, "the architecture has not been shown to predict better than
  the baselines" (prereg:206-207).

## 5. The claim for the exam as of 5 December 2026 (newer than the registration)

Decision 9.162 is the most recent statement of what the exam claims, and it postdates the last review of the
preregistration (7 November for the file, item 38 of 23 November) and of the study sheet's lead. A searcher should
match gaps against this section first.

- The owner, 5 December 2026: "I'm thinking to switch tasks from the trained one. Actually, I'm coming at this wrong.
  I need to find a clinical and technological gap I can fill with this." (decisions:272).
- The claim: "the mechanism-driven nosology differentiates treatment, tested three ways without a prospective or
  simulated study" (decisions:272). The three tests: (1) method validity on planted synthetic worlds, with a negative
  control where no differentiation exists; (2) whether the modules separate presentations that current guidelines
  treat differently; (3) whether each compound's derived relief profile matches published trial analyses that report
  effects per symptom item (decisions:272).
- Relief is derived and not trained: "a compound relieves a construct when its predicted effect opposes the modules
  that induce that construct" (decisions:272).
- The larger objective, set aside: the DALY-weighted harm a patient accrues before and while reaching an effective
  treatment (decisions:251). "DALY is out for now because of the circularity issues for nosology" (decisions:272).
- Constraints the owner ruled on the objective: a class "must be assignable at presentation", and responses to
  successive treatments are not independent (decisions:251). Limit stated with 9.162: assigning a class from
  presenting symptoms is "an inverse step no test covers yet" (decisions:272).
- Patient-level data that would test differentiation directly exist (STAR*D, CATIE in the NIMH Data Archive) but need
  a faculty lead recipient; "The obstacle to both is access, not existence" (decisions:251). Being pursued in
  parallel (decisions:272).
- Not settled: whether the single held-out draw is replaced by cross-validation, and whether the held-out prediction
  test of item 38 stays as a supporting reading of model validity (decisions:272). Until an amendment says otherwise,
  the registration still holds item 38's claim as primary.
- Fallback the owner named on 13 November 2026 and then set aside for the current experiment on 23 November:
  hypothesis mining, "mechanism-driven nosology to make researching treatments easier via hypothesis mining"
  (decisions:251; prereg:3416-3421; queue item 27, lines 1545-1560).

## 6. What it could show if it works

- That a mechanistic, signed, physiology-constrained model predicts recorded symptom associations of held-out genes
  and medications better than popularity, degree, a random walk and a knowledge-graph embedding, on a split that
  holds out disease clusters and mechanism targets (prereg:3424-3427).
- That the graph's content, and not its degree sequence, carries the prediction (H2, prereg:3439-3441).
- A measured account of leakage and degree in this task: "Contribution if Aim 2 fails: a measured account of how much
  apparent signal in this task is leakage and node degree" (summary:69). Aim 1 is a leakage-controlled benchmark for
  predicting psychiatric symptoms from gene and medication perturbations (summary:43).
- A grouping of symptoms by shared mechanism that label co-occurrence alone does not return: "What the graph adds, if
  anything, is the difference between the two partitions, and that difference is the readout's only positive claim"
  (prereg:2102-2104).
- Under 9.162: whether classes read from the modules separate presentations that guidelines treat differently, and
  whether derived relief agrees with item-level trial effects (decisions:272).
- One model covering gene alleles and medications in the same graph, so that a monogenic disorder and a compound
  acting on the same chemistry meet in one module (sheet:141).

## 7. What it cannot show, by design

- Causation: "nothing in this registration tests that it does" (prereg:3431-3432).
- Discovery or hypothesis mining: "every held-out label was already recorded when the model was built"
  (prereg:3432-3433); "No time split is registered or held open" (prereg:3720).
- Independence of the graph from the held-out pairs: the graph is undated and built over every perturbation
  (prereg:3446-3451).
- A validated nosology from the registered readout: "the readout carries **no** claim that the grouping predicts
  anything held out, **no** claim about a symptom outside the set and **no** claim that it would recur in another
  cohort" (prereg:1989-1991). "Neither fold is evidence that the nosology is right" (prereg:2085).
- Generalisation to a new symptom: a held-out symptom's ranking is a fixed function of total module activation, an
  identity of the head (prereg:1995-2006).
- Anything about patients: no patient-level data enters; the perturbation is a single gene allele or a single
  medication, not a person, a polygenic background or a combination. Combinations are outside the labels (sheet:372,
  "with single-drug labels"); competition between two compounds is parked (queue item 25).
- Dose, time course, adaptation and development: most medications enter at magnitude 1 "whatever their dose or
  occupancy" (sheet:187); the steady state "contains no receptor adaptation, and its size is not calibrated to any
  measured concentration" (sheet:199); a germline variant's "developmental residue" is missing (sheet:360); chronic
  exposure and receptor-number plasticity are parked (queue:65-66).
- Incidence or severity: labels are present or absent; "It is not an incidence rate" (sheet:209).
- Relief under the registration: "Relief is not trained and nothing is claimed for it" (prereg:3540-3542). 9.162
  derives it instead (section 5).
- Extrapolation to an unseen mechanism is estimated only by one underpowered stratum (prereg:1960-1964).

## 8. Results so far, each with its graph

No confirmatory run has been scored and no held-out set has been drawn (summary:73-75). No result exists on the
current graph: the v5 graph is to be rebuilt (README.md:38-41), and the study sheet's own critique says "No current
graph exists" (sheet:417).

History, not evidence about the current graph or encoders (the owner, 27 October 2026, summary:11-26, 119-121):

- Findings 1 to 16 (summary:125-140), measured 3 to 8 October 2026 on the metabolic slice (`data/processed/graph`,
  24,185 nodes, 94,786 edges, 451 genes) or the v0.4 full graph (33,964 nodes, 255,367 edges), under the fixed 8-step
  encoder of that time (summary:173-211). In brief: grouping by gene leaks through shared diseases (1); inside a
  held-out pathway the baselines rank at chance (3); no baseline predicts later monogenic findings on a time split
  (4); on the slice no trained configuration beat the random walk (5); no module passed the sufficiency test, 0 of 62
  rows (6); a flux route reaches a minority of perturbations (7); on the slice the random walk reads wiring beyond
  degree, p = 0.048 over 20 rewirings (8); added graph content did not move the score (9); the untrained linear
  response agreed with measured metabolite directions less often than the majority direction (10, corrected on the
  sheet to 0.593 against 0.757 at convergence, sheet:403); the disease-cluster split divides most pathways (12).
- Learned-module naming on ten development pilots, graph build not recorded: 314 of 400 supports mixed, the eight
  that take a curated name inert (sheet:153-155).

Current but not a trained result:

- Finding 17: on `graph_full_neuronal` of 4 November 2026 (Reactome release 98), 376 of 382 electrogenic reactions
  carry the opposite of the electrical sign; the v5 build of 5 November 2026 carries the same layer (summary:141,
  212-214).
- v5 label counts from the 22 October 2026 build, lost with its container, approximate until the rebuild: 2,705
  perturbations by 39 symptoms, 4,446 kept positives, 70 evidenced negatives (sheet:296, 420).
- Exposure: unbound brain-to-plasma ratio exists for 94 of 222 medications and is human for 13 (sheet:421).
- Sign disputes: the two CollecTRI releases disagree on 3,795 regulation edges (sheet:395).

Synthetic worlds only, validating the method and not the model:

- Planted head checks, run 1 December 2026: "as built, neither settles its ruling's question"; rerun ruled
  (decisions:269). Planted growth check and its reading of 4 December 2026 (decisions:271).
- Planted treatment-differentiation check (test 1 of 9.162), run 5 December 2026 at commit `2765586`; "Nothing here is
  measured on v5 or on any release of the project's graph or labels"; its reading on Fable is owed
  (`docs/generated/planted_treatment_differentiation.md`:1-7; decisions:272). I did not read its numbers.

Withdrawn or corrected claims to avoid (summary:158-171; sheet:399-409): that the full-data signal is degree and
not topology (from a 2-swaps control); "the one clear effect" of the protein descriptors; that a symptom fold tests
the nosology's circularity (summary:458); that `activates` and `inhibits` differ mainly by sign (summary:417); the
0.3 Open Targets weight (summary:431); that heterogeneous relaxation rates break the cancellations (sheet:404).

## 9. Distinctive choices

- Mechanistic propagation: perturbations travel along curated, signed, typed edges to a steady state, per cell class;
  "the physiology is almost parameter-free and the head is almost all of the budget" (sheet:159). Parameters are shared
  per relation, never per edge (sheet:165, 197).
- Closest-to-physiology rule: a numerical choice in place of the physiological one needs a stated justification
  (CLAUDE.md, "Modelling"). Examples in the registration: the divisor "is a numerical requirement for the contraction,
  not physiology" (prereg:2621); the module reach rule's reason "is physiological and not numerical" (prereg:3737-3738).
- Preregistration with machine-checked rules: 13 rules asserted against the code, 7 amendments, a frozen baseline
  (status:15, 34); amendments disclosed as outcome-blind or not (prereg:46-48, 3718).
- Positive-unlabelled labels with a modelled labelling propensity tied to literature popularity (rules,
  `label_likelihood`; sheet:229-235). Evidenced negatives are medications never above placebo (sheet:387, 420).
- Symptoms in place of diagnoses, with no diagnosis label anywhere (README.md:8-9).
- Equifinality in the output form: "any one sufficient module can produce a symptom" (summary:37-38).
- Leakage control: disease-cluster grouping, a partition of mechanism targets, a group bootstrap, degree-stratified
  readings, permuted-label, permuted-target and rewired-graph controls (prereg:135-142, 1857-1860, 1924-1927).
- One tested model, chosen because its steady state permits reading "whether a disputed sign is identifiable at all"
  without a training run (rules, `tested_models`).
- Description-length pricing of modules and links, compared on planted data only (decisions:270).
- Uniform-method rule for quantities compared across populations (CLAUDE.md, "Modelling").

## 10. How to match a gap against this profile

These are my inferences from sections 1 to 9, not statements in the project's documents.

A gap fits well when:

- it is about predicting or grouping psychiatric symptoms, not diagnoses, from molecular mechanism;
- it can be addressed with single-gene and single-medication perturbations, public labels (HPO, product labels) and
  curated pathway resources, with no patient-level data;
- its test can be a held-out prediction, a known-answer check against guidelines, a comparison with published
  item-level trial effects, or a planted synthetic world;
- it concerns one of: treatment differentiation as a criterion for a nosology; symptom-level or transdiagnostic
  classification grounded in mechanism; adverse psychiatric effects of medications predicted from targets;
  psychiatric presentations of inborn errors of metabolism; whether signed mechanistic propagation adds to unsigned
  network diffusion (the project's own search of 7 October and recheck of 28 November 2026 found no published case,
  summary:254); positive-unlabelled learning for adverse-event or phenotype labels; leakage in gene and medication
  phenotype benchmarks; interpretable modules with stated limits.

A gap ranks low when it needs: patient-level or longitudinal data the owner cannot access (STAR*D and CATIE are
gated); a causal or prospective design; a time-split discovery claim (set aside, prereg:3701-3703); polygenic or
common-variant architecture (only a MAGMA reading, P1, touches it); medication combinations (parked); dose-response
or time course (not represented as built); developmental effects; imaging or electrophysiology readouts; or more
machinery than the owner can follow (CLAUDE.md, "Modelling", the exam bound).

## 11. Limits of this profile

- The current graph does not exist as a release; every count here names the build it came from and several are
  marked approximate by their own source.
- The claim is in motion: 9.162 (5 December 2026) changes what the exam claims while the registration still states
  item 38. I report both and do not resolve them.
- I did not read amendment items 1 to 24, 27 to 33, 35 to 37 beyond their headings, `docs/experiment_design.md`,
  `docs/data_layer_rebuild.md`, or the numbers of the planted checks.
- Model check: this pass ran on claude-fable-5-2 throughout; no fallback notice was received.
