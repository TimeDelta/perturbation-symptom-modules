# Progress log: ternary labels design pass, 4 December 2026

Model: Fable 5.2 (claude-fable-5-2). Worktree `.claude/worktrees/ternary-design`, branch `ternary-design`, base `482efec`.

- Step 1 (setup): worktree made from origin/main at `482efec`. Next: read the likelihood, experiment_data, the head, the strata, decisions 9.90 and 9.81.
- Step 2 (code read): `models/positive_unlabelled_likelihood.py` ALREADY holds a third per-pair term, `-log(1 - a f)` for an
  evidenced negative (a = assessment power), beside `-log(b + (1-b) pi f)` (positive) and `-log(1-b) - log(1 - pi f)`
  (unlabelled); it is in the registered `label_likelihood` text. So the likelihood is already positive-negative-unlabelled
  in form; what is binary is the STORAGE (`outcomes` 0/1 + boolean `evidenced_negative` from the label selection) and the
  SCORING. `experiment_data.py` 605-685: evidenced negatives arrive only through a label selection (`counts_as_negative`),
  outcome 0, label_mask True, flag True; `evidenced_negative_power` is None on every load (nothing fills it), so a falls
  to the placebo weight file `n_eff/(n_eff+214.39)` (a shrinkage weight, "not a power", 9.90 choice 4) or 0.5.
  9.90 open items (b)-(h); (d) is "a power proper for the evidenced negatives". 9.92: sources (Phenopacket Store
  exclusions, trial-arm absences, CTT statin meta-analysis), flags off by default. v5 numbers as recorded in 9.90 (history,
  build `graph_full_neuronal_split_binders_drugs_v5` / `better_v2_full_v5_placebo_negative`, 22 Oct 2026): 4,446 positives,
  87,042 unlabelled, 70 evidenced negatives (all drug). 9.92 on v5 (24 Oct 2026): Phenopacket 21 negatives (7 placed), 220
  with broader ancestors (200 placed); trial arms 449 absence reports after the systematic filter; statins 0 in table.
  9.81 count 3: "the labelled contrasts that can separate a saturation in the field from the head's", undefined
  (`experiments/measure_saturation_counts.py` docstring item 3; commit 398f500). Next: evaluation code (how a 0 that is an
  evidenced negative is scored), preregistration items 3, 34d, 38, then the on-disk tables.
- Step 3 (evaluation and registration read): preregistration item 1(d) (never-above-placebo pair "becomes a labelled
  negative"), item 3 (placebo weights; 61 pairs in `configs/placebo_negative_weights.csv`), item 34d (the registered
  likelihood). Scoring: `ranking_and_calibration_metrics.per_symptom_auprc` and `run_main_model.macro_auprc` hand
  `outcomes[rows, s]` to scikit-learn's `average_precision_score`; a value of -1 beside 0 and 1 is a multiclass target
  there. An evidenced negative today is outcome 0 with label_mask True, so it is scored exactly as an unlabelled cell.
  Sites that assume 0/1 on a variable named `outcomes` (floor, by grep, 4 Dec 2026, 482efec): `.sum(` 10 lines in 9
  files, `.mean(` 2, `== 0` 3, `> 0` 31 lines in 18 files (safe), `average_precision_score|roc_auc_score` 35 lines in 10
  files. `research_strata_and_eras.py`: positives against UNLABELLED_CELL; no negative class anywhere.
  Data on disk in this container: `data/releases/v0.4` only; no v5 table, so no count is re-measured in this pass and
  every count cited is the recorded one with its build and date.
  9.48: trial-arm absences, FAERS absences and IMPC enter as soft classes "never as labels"; on v5 an absence marked a
  pair the labels hold positive "about as often as any other" (trial absences 35% label positive vs 40% of all trial
  pairs). 9.92: stricter sources. Next: literature on positive-negative-unlabelled learning (already in references.bib:
  none of Bekker/Elkan/Sakai/Hsieh by key grep - check by title), then negative sources.
- Step 4 (raw-source counts, 4 Dec 2026; provider files in `data/raw`, no graph or evidence table involved; scratch
  scripts, not committed, logic stated here). HPO annotations `data/raw/hpo/phenotype.hpoa` (version 2026-09-02, sha256
  e89aa39c8f97bf5a..., 286,651 rows): 733 rows carry qualifier NOT (all evidence TAS, none with a frequency); 3,072
  more rows carry frequency HP:0040285 "Excluded" or "0/n". Against the roots of `docs/symptom_crosswalk_fine.csv` (41
  constructs with an HPO root), genes through `genes_to_disease.txt`: NOT on a construct's own root = 28
  disease-symptom pairs = 36 gene-symptom pairs (22 of the 28 rows' symptom is intellectual disability; anxiety 2,
  bradykinesia 1, parkinsonism 1, cognitive impairment 1, mania 1); NOT on root or an ancestor = 74 disease-symptom, 80
  gene-symptom. Adding frequency-excluded rows: root 186 disease-symptom / 178 gene-symptom (162 rows intellectual
  disability); root or ancestor 446 / 434. Not mapped onto alleles or onto the perturbation set (no v5 table here), and
  not de-duplicated against Phenopacket Store, which shares publications with the 0/n rows.
  SIDER 4.1 `meddra_freq.tsv.gz`, a COARSE reading that is not the registered comparison of
  `evidence/placebo_arm_comparison.py` (largest drug-arm upper frequency <= largest placebo upper frequency in every
  (compound, PT concept) entry, qualitative bands not removed): 1,095 (compound, construct) pairs give both arms over
  all SIDER compounds, 111 never above placebo; 352 and 35 among the 110 `verdict == admitted` rows of
  `configs/centrally_acting_drugs.csv`. The registered rule already reads this file (61 pairs, item 3), so SIDER adds
  pairs only for drugs admitted later. Next: literature (PNU likelihood; controlled-comparison negatives).
- Step 5 (PubMed connector, metadata and abstracts, 4 Dec 2026): four controlled-comparison sources located for study
  drugs. (i) Thomas et al. 2015 BMJ 350:h1109, PMID 25767129, PMC4357491, doi 10.1136/bmj.h1109: 39 placebo RCTs of
  varenicline, 10,761 participants; abstract: "no evidence of an increased risk of suicide or attempted suicide (odds
  ratio 1.67, 95% confidence interval 0.33 to 8.57), suicidal ideation (0.58, 0.28 to 1.20), depression (0.96, 0.75 to
  1.22), irritability (0.98, 0.81 to 1.17), aggression (0.91, 0.52 to 1.59)"; increased: sleep disorders 1.63, insomnia
  1.56 (1.36 to 1.78), abnormal dreams 2.38, fatigue 1.28; anxiety reduced 0.75 (0.61 to 0.93). (ii) Anthenelli et al.
  2016 Lancet 387:2507-20 (EAGLES), PMID 27116918, doi 10.1016/S0140-6736(16)30272-0: 8,144 randomised; composite
  moderate-and-severe neuropsychiatric events, varenicline-placebo and bupropion-placebo risk differences -1.28 (-2.40 to
  -0.15) and -0.08 (-1.37 to 1.21) non-psychiatric cohort, 1.59 (-0.42 to 3.59) and 1.78 (-0.24 to 3.81) psychiatric
  cohort; a COMPOSITE, so not one construct. (iii) Riemer et al. 2021 Hypertension 77:1539-1548, PMID 33719510, doi
  10.1161/HYPERTENSIONAHA.120.16590: PubMed's abstract field reads "[Figure: see text]", so nothing is quoted from it yet;
  second route Europe PMC / full text to try. (iv) Huhn et al. 2019 Lancet 394:939-951, PMID 31303314, PMC6891890, doi
  10.1016/S0140-6736(19)31135-3: 402 RCTs, 53,463 participants, 32 antipsychotics; risk ratios against placebo for
  sedation (30,770 participants) "from 0.92 (0.17 to 2.03; pimozide) to 10.20" and use of antiparkinson medication
  (24,911) "from 0.46 (0.19 to 0.88; clozapine) to 6.14". Next: Europe PMC confirmation of the four; Riemer full text;
  PNU method sources (Crossref/OpenAlex/proceedings).
- Step 6 (second and third routes; pages saved under `docs/records/2026-12/ternary_labels_design_2026-12-04/`, each
  with its address, time and sha256 in the `.json` beside it). Europe PMC REST records for PMIDs 33719510, 25767129,
  27116918, 31303314 (one request a second) confirm PubMed's fields. Riemer 2021: no abstract in PubMed or Europe PMC
  ("[Figure: see text]"); publisher page www.ahajournals.org REFUSED by its robots file (respected, not read); OpenAlex
  W3139305366 holds the abstract (saved 4e5362d38f19bbcf.txt): "We retrieved overall 285 eligible studies encompassing
  53 533 patients. The risk of bias was judged to be high in 79% of the studies. Despite being the most frequently
  reported PAE with a total of 1600 cases, depression did not occur more commonly during beta-blockers than during
  placebo (odds ratio, 1.02 [95% CI, 0.83-1.25])"; "Among other PAEs, only unusual dreams, insomnia, and sleep disorder
  were possibly related". Full text not held (closed access). Licences read in the articles' own XML from Europe PMC:
  Thomas 2015 (PMC4357491, 2b4cdfdd7898b0df...): "distributed in accordance with the Creative Commons Attribution Non
  Commercial (CC BY-NC 4.0) license"; Huhn 2019 (PMC6891890, 46c2b11f4913be5d...): "This is an open access article under
  the CC BY license". Method papers: Sakai et al. 2017 (PMLR 70:2998-3006, proceedings page 657c3d436fc6d9b7.html,
  OpenAlex W2537231727), Hsieh, Niu, Sugiyama 2019 (PMLR 97:2820-2829, page 91b4a9405ecf8dcf.html, OpenAlex W2894355910),
  Bekker and Davis 2020 (Machine Learning 109(4), doi 10.1007/s10994-020-05877-5, Crossref 95290928cf0a45bc.txt, OpenAlex
  W2899867782); abstracts only read for the two proceedings papers. No text addressed to an AI assistant on any page.
- Step 7 (derivation check, numbers in the report section 1): the power as one minus a likelihood ratio, computed for
  the meta-analysis rows above at reference ratios 1.25, 1.5, 2.0. Next: write the report.
- Step 8: report written (sections 1 to 9) and both files registered in `configs/documentation_registry.json`. Saved
  pages left untracked (they include publishers' abstracts and a CC BY-NC full text) and copied to
  `data/raw/public_pages/ternary_labels_design_2026-12-04/` in the main checkout. Next: generators, docs tests, commit,
  full suite, push to `ternary-design-wip`.
- Step 9: committed as `9ea2484`; the full suite then failed on one test,
  `tests/test_docs_index.py::test_the_start_list_names_registered_documents_and_every_registered_document_has_a_topic`
  (2,602 passed, 51 skipped): a registered document needs a topic rule. Added `docs/ternary_labels_design_*.md` to the
  "Labels, evidence and symptoms" rule of `experiments/generate_docs_index.py` (the index's own table, as every new
  record's name is added there; no model, registration or decision code) and regenerated `docs/README.md`. Next:
  commit, full suite again, push to `ternary-design-wip`.
