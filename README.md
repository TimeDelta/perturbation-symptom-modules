# From Molecular Perturbations to Psychiatric Symptoms: Toward a Mechanistic Nosology Through Joint Modeling of Symptom Structure and Treatment Differentiation

[![Decisions: how many open decisions wait on the owner, how many are owed by a session, and how many are open and closed](docs/generated/decisions_badge.svg)](docs/status.md#decisions)

Constrained graph learning of symptom-to-mechanism pathways over a compartmentalized
physiology graph. The model propagates a localized molecular perturbation (a monogenic gene
defect, a drug acting on its targets) through a signed graph of metabolism, signalling,
transcription and neuronal excitability to a steady state, and reads that state out as a
distribution over psychiatric symptoms, explained by one or more sparse pathway modules combined
through a noisy-OR, with no diagnosis labels anywhere in the inputs or targets. The modules are
the basis for a nosology defined by mechanism rather than by diagnostic category.

The full experiment design, including the assumptions it argues against, is in
docs/experiment_design.md. Read that first. [docs/README.md](docs/README.md) is the map of every document, by topic,
and the "Start here" section of [docs/study_sheet.md](docs/study_sheet.md) draws the model as built and as decided.

## Table of contents

- [Status](#status)
- [Data releases and the data layer](#data-releases-and-the-data-layer)
- [Setup](#setup)
- [Layout](#layout)
- [Development sessions](#development-sessions)
- [Conventions](#conventions)

## Status

What is current is generated, not written here: `docs/status.md` (data releases and their counts, the registered rules
and their amendments, the decisions open and closed, which documents are generated and when, when each living document
was last reviewed; `PYTHONPATH=. python experiments/generate_status.py --review` prints which are due) and
`docs/decision_history.md` (when each decision was recorded and closed, from the git history). `docs/documentation_process.md` states which documents are kept current by overwriting, which are dated
records, and the checks `tests/test_documentation_process.py` runs. `docs/amendment_history.md` lists the amendments
filed against the frozen baseline of 15 October 2026; an amendment a decision owes but that is not yet filed is listed
in that decision's row, not there. The release counts below are rendered from the
manifests by `experiments/generate_status.py`:

<!-- generated:release_counts -->
- `data/releases/v0.4` (created 2026-10-06, commit b1c9d02, 44 files, 1 manifest amendment): `graph_full` 33,964 nodes and 255,367 edges; `graph` 24,185 nodes and 94,786 edges; `evidence_full` 3,910 observations over 1,655 perturbations and 11 symptoms; `evidence_slice_sweeps` 861 observations over 451 perturbations and 10 symptoms; `evidence_two_entries` 861 observations over 451 perturbations and 10 symptoms.
- `data/releases/v0.5` (created 2026-12-15, commit 8027483, 25 files, 0 manifest amendments): `graph_full` 49,652 nodes and 274,506 edges; `graph` 49,392 nodes and 273,126 edges; `evidence_full` 9,834 observations over 2,805 perturbations and 42 symptoms.
<!-- /generated:release_counts -->

### The claim (decision 9.162, 5 and 16 December 2026)

The qualifying exam claims that symptom classes derived from mechanism modules are consistent with how guidelines
treat presentations differently and with published symptom-level trial effects, reported descriptively. Whether they
differentiate treatment in patients is tested on participant-level data from STAR\*D and CATIE under an analysis
fixed before access; on the published analyses of these trials a null is the likelier result, and a null will be
reported as one (the owner, 16 December 2026). Three checks were set out on 5 December 2026, without a prospective
or simulated study: (1) on planted worlds, whether the method tells apart classes that differ in treatment
response, against a negative control in which no differentiation exists, which validates the method and not the
model; (2) whether the modules separate presentations that current guidelines treat differently, a known-answer check
against knowledge outside the training labels; and (3) whether each compound's predicted relief profile matches
published trial analyses that report effects per symptom item. Relief is derived from the `induces` side rather than
trained (route (b) of decision 9.131), so test 3 compares against data outside training. The DALY-weighted objective
of decision 9.131 is out for now and stated as a limitation. Test 1 is built and has been read twice
(`docs/generated/planted_treatment_differentiation.md`); what is still open on the three tests is in row 9.162.

### The model, as built and as decided

One model is tested: the noisy-OR head over the linear-response encoder (`tested_models`), at one-sided 0.05 with no
magnitude floor; the message-passing encoder is a robustness reading that spends no alpha (`robustness_models`,
decision 9.77). The training objective and the test's score is the positive-unlabelled likelihood (`label_likelihood`,
decision 9.90), whose open parameters are in that row. Every registered value is in `configs/registered_rules.json`,
asserted against the code by `tests/test_registration_matches_the_code.py`.

As built, a perturbation settles to the fixed point of one linear operator, and a drug enters at +1 on its own node.
As decided and registered (amendment items 37e to 37g and 40, 23 and 24 November 2026), saturation, the bottleneck
and the pH ceiling move inside the loop and the steady states are solved from rest as the exposure rises; of that, only
the root-finder is built (decision 9.157). A drug's exposure as decided (occupancy-weighted seeding of its targets,
plasma carriers and clearance, items 37h to 37m) was not built as of the study sheet of 14 December 2026.

The single held-out draw of decision 9.35 was replaced by cross-validation on 6 December 2026 (decision 9.165), whose
design is open in that row, and nothing is drawn before the owner's go-ahead (decision 1.1).

### The graph and the evidence (15 December 2026)

The registered graph is `graph_full_neuronal_split_binders_drugs_v5`. It was rebuilt on Human-GEM v2.1.1 (decision
9.151) by `scripts/rebuild_v5_job.sh`, which ended on 14 December 2026 (commit e82e890 lists what it wrote into the
repository), and released the next day as `data/releases/v0.5` (counts in the block above). The membrane-potential
build registered since 13 December 2026 is `pores_and_clamped_pools` (decisions 9.112 and 9.113). Directories of that
graph's name written in October 2026 came from a build the owner had not asked for and are not v5 (decision 9.106).
No model result on the rebuilt graph was committed as of 15 December 2026 (commit 29ad19f).

Two relations are labelled, `induces` and `relieves`. Labels come from the monogenic class (HPO annotations with OMIM
or Orphanet provenance) and the pharmacological class (SIDER 4.1, the OnSIDES label slice and curated label rows); the
`relieves` labels in `data/releases/v0.5/evidence_full` are 156 rows, 154 of them from SIDER 4.1. Literature reports
(PubTator3 and CTD, class E3), outcome comparisons from ClinicalTrials.gov
(`docs/generated/clinical_trial_outcome_evidence.md`, grade C) and the other evidence pages under `docs/generated/`
enter as soft priors and are never labels.

Two rulings bear on every number measured before the current graph. The measurements of the slice-pilot period are
history and not evidence about the current graph or encoders (the owner, 27 October 2026: "ANY numbers from that time
are to have the same treatment", decision 9.103); exactly which measurements "that time" covers is open (9.104). A
measurement carries the graph it was taken on (`CLAUDE.md`).

### History: the state of the project between 3 and 15 October 2026

Kept as it was written. The dated documents it names carry the measurements, and `docs/status.md` says which of them
are current. Flux sampling was dropped from the confirmation on 8 October 2026 (`docs/research_summary.md`), and
the sigmoid head on 15 October 2026 (`tested_models`).

Phase 1 is measured and Phases 2 and 3 have started on the monogenic slice. The slice is a pilot; the confirmatory test is the full graph with every layer (docs/preregistration.md, amendment of 7 October 2026). Implemented and tested:
the noisy-OR pathway module head (sum or mean pooling over hard-concrete supports), soft constraint
losses, a relational message passing encoder with absolute and perturbation-difference field
readings, the sigmoid-head baseline B3, grouped splits by gene or by disease cluster, curated-module
and reconstruction-subsystem pathway hold-outs, the time split, the HPO loader with frequency
qualifiers, provenance and crosswalk term exclusions, the evidence grading policies, the learned
evidence reliability model, the document-grounded appraisal rubric, currency tagging, equifinality
indices, ranking and calibration metrics, the label-permutation and rewiring controls, the SIDER
loader, the SIDER-to-ChEMBL mapping, the physiology graph build (Human-GEM with subsystems plus the
OmniPath, small-molecule and CollecTRI layers when their files are present), the evidence table with
disease clusters, popularity and random-walk baselines, a resumable training harness with
validation early stopping, a batch driver, an aggregator with paired bootstrap comparisons, a
module-analysis script with the sufficiency test, and mechanism cards.

Measured so far: docs/generated/phase1_counts.md (counts), docs/generated/hpo_term_audit.md (what each HPO term
contributes to each symptom), docs/generated/phase2_baselines.md and docs/generated/phase2_baselines_disease_cluster.md
(baselines under three splits with permutation controls), docs/generated/phase3_main_model.md (B6 and B3).
Two results shape the design: the gene-wise split leaks through genes that share a disease, so the
disease-cluster grouping is the default; and the sixteen curated modules hold too few perturbations
for a pathway-wise endpoint, so Human-GEM subsystems are proposed instead (design section 6.1). A
monogenic time split dates each gene-symptom pair by the publication of the PubMed reference behind
its OMIM annotation (docs/hpo_reference_publication_dates.json). docs/references.bib holds the design
document's reference list for import into a reference manager.

Still stubs: the SemMedDB predication loader (the OnSIDES slice and the literature class are built), the diagnosis proxy audit, the flux-sampling job
(written, not yet run), the flux-feature and language-model baselines, the MAGMA wrapper. The pharmacological evidence class and the signaling, transcription and small-molecule layers were
added once the environment's network policy allowed the SIDER, ChEMBL, UniChem and OmniPath hosts; the full graph and
the full evidence table are the release tables counted in the block above (data/releases/v0.4/MANIFEST.json), and the
later tables a rebuild produces (evidence v3, v3 with parkinsonism and v4; the neuronal, split, binder and drug-entry
graph variants) are counted in docs/data_layer_rebuild.md. Baselines and model configurations on the full data run
under runs/full; their results are docs/generated/phase2_baselines_full_disease_cluster.md and docs/generated/phase3_main_model.md, each
of which names the run it was generated from.

The literature class E3 is in place (docs/literature_survey_spec.md): the symptom
crosswalk carries verified MeSH descriptors with a symptom, diagnosis or mixed-polarity level flag, every gene node has an
NCBI Gene id through Human-GEM and HGNC (12,537 of the 12,627 gene nodes of data/releases/v0.4), and two fetch scripts filter the PubTator3 bulk
relation file and the CTD chemical-disease file to graph genes and SIDER drugs on those descriptors (one SIDER drug per MeSH chemical), writing
one report per (paper, relation) in the evidence_reports.parquet schema under data/processed/literature with the source named by extraction type (PubTator3-cause, CTD-curated). The
rows are grade E soft priors and never labels or evaluation positives (the experiment loader refuses grades D and E). The appraisal half (experiments/fetch_pubtator_documents.py, experiments/survey_literature.py; docs/generated/literature_survey.md) rates each report from publication types and species annotations, species first; the tables are in the data release and join the assembled table through --extra-reports. The component was reviewed adversarially on 6 October 2026 (docs/records/2026-10/design_review_v04.md, third table); the fixes are in the code and were applied to the data the same day on the PubTator3 bulk file NCBI published then, and data/releases/v0.4 holds those tables (214,375 appraised reports over 134,747 papers).

## Data releases and the data layer

The processed tables of each design version are committed under data/releases/<version>/ with MANIFEST.json (SHA-256, size and row count per file, the producing commit, the source pins and the license statement), so a checkout trains and evaluates without any download: `python experiments/run_main_model.py --graph-dir data/releases/v0.5/graph_full --evidence-dir data/releases/v0.5/evidence_full ...`; `python experiments/make_data_release.py --version v0.5 --verify-only` recomputes the checksums. `data/releases/v0.5` does not carry the node-descriptor, cell-class-weight and brain-expression tables, which amendment item 43 registers by SHA-256 and which regenerate from code (its manifest's notes). MedDRA term names are blanked on label-derived report rows before release; raw downloads are never committed (docs/data_sources.md pins them).

A new container has no `data/raw`, `data/processed` or `runs/`. `bash scripts/rebuild_data_layer.sh` fetches the pinned sources and rebuilds the
graphs, the evidence tables and the label selections in dependency order; docs/data_layer_rebuild.md records what that reproduced on 10 October 2026
and what it did not. Install pandas 2.3.3 and pyarrow 25.0.1 first if the tables are to be compared with recorded hashes. The derived BRENDA table
is regenerated afterwards by `bash scripts/rebuild_data_layer.sh brenda`, which needs the split graph the first run builds; when the table changes,
the stage prints the graphs to delete before the first run is repeated (decision 9.88). The script's header lists its other stages, and
`experiments/check_rebuild_inputs.py`, which it runs first, reports what would be skipped and what is stale.

Data from the Comparative Toxicogenomics Database. The literature reports of source `CTD-curated` (5,191 rows in `data/releases/v0.4/literature/ctd_relations_filtered.csv`, and the rows of that source in the literature report tables of data/releases/v0.4 and data/releases/v0.5) are derived from the curated chemical-disease statements of CTD ([ctdbase.org](https://ctdbase.org/)), file `CTD_chemicals_diseases.tsv.gz`, report created 29 September 2026. Cite CTD in any work that uses them: Davis AP, Wiegers TC, Sciaky D, Barkalow F, Strong M, Wyatt B, Wiegers J, McMorran R, Abrar S, Mattingly CJ. Comparative Toxicogenomics Database's 20th anniversary: update 2025. Nucleic Acids Res. 2025;53(D1):D1328-D1334. [doi:10.1093/nar/gkae883](https://doi.org/10.1093/nar/gkae883). CTD's data are "freely available to non-commercial users; commercial users are asked to purchase a license", and its terms also ask for links to its pages and a notice of use; `data/releases/v0.4/literature/CTD_TERMS.md` quotes the terms and gives the form of the links (`mechanistic_pathway_learning/evidence/ctd_terms.py` writes that file beside every table derived from CTD).

### The steps by hand, as of the v0.4 pipeline (October 2026)

These commands are the pipeline of data/releases/v0.4 and its Phase 1 to 3 runs; they do not build v5, which
`scripts/rebuild_data_layer.sh` does. Reproduce the data layer by hand (downloads about 110 MB; raw files stay out of
git). Human-GEM and the HPO files are fetched by tag. Human-GEM is pinned to v2.1.1 since 4 December 2026 (decision
9.151; `scripts/fetch_raw_sources.sh` checks each file's SHA-256), so these commands no longer give the graph of
data/releases/v0.4, which was built from v2.0.1.

```
mkdir -p data/raw/hpo data/raw/Human-GEM/model data/raw/sider_4.1 data/raw/omnipath
for f in hp.obo genes_to_phenotype.txt phenotype.hpoa genes_to_disease.txt; do curl -L -o data/raw/hpo/$f https://github.com/obophenotype/human-phenotype-ontology/releases/download/v2026-09-01/$f; done
for f in Human-GEM.xml Human-GEM.yml genes.tsv metabolites.tsv reactions.tsv; do curl -L -o data/raw/Human-GEM/model/$f https://raw.githubusercontent.com/SysBioChalmers/Human-GEM/v2.1.1/model/$f; done
for f in meddra_all_se.tsv.gz meddra_freq.tsv.gz meddra_all_indications.tsv.gz drug_names.tsv drug_atc.tsv; do curl -L -o data/raw/sider_4.1/$f https://sideeffects.embl.de/media/download/$f; done
curl -L -o data/raw/omnipath/omnipath_interactions.tsv "https://omnipathdb.org/interactions?datasets=omnipath,pathwayextra,ligrecextra&genesymbols=1&fields=sources,references,type,curation_effort&organisms=9606&format=tsv"   # the service dropped the field n_references by 15 October 2026 (scripts/fetch_raw_sources.sh)
curl -L -o data/raw/omnipath/collectri_interactions.tsv "https://omnipathdb.org/interactions?datasets=collectri&genesymbols=1&fields=sources,references&organisms=9606&format=tsv"
curl -L -o data/raw/omnipath/small_molecule_protein.tsv "https://omnipathdb.org/interactions?types=small_molecule_protein&genesymbols=1&fields=sources,references,type&organisms=9606&format=tsv"
python experiments/fetch_chembl_drug_targets.py          # UniChem and ChEMBL, cached, resumable
OMP_NUM_THREADS=1 python experiments/fetch_pubtator_relations.py --fetch-publication-dates && OMP_NUM_THREADS=1 python experiments/fetch_ctd_chemical_disease.py --fetch-publication-dates   # literature class E3, cached, rate-limited; docs/literature_survey_spec.md
python -m mechanistic_pathway_learning.graph.build_physiology_graph
python experiments/audit_hpo_term_expansion.py            # docs/generated/hpo_term_audit.md
python -m mechanistic_pathway_learning.evidence.assemble_evidence_table
python experiments/run_phase1_counts.py
python experiments/run_baselines.py --group-by disease_cluster --with-kg-embedding --output-dir runs/baselines_disease_cluster --markdown-output docs/generated/phase2_baselines_disease_cluster.md
python experiments/run_main_model_batch.py --configuration b6_default --group-by disease_cluster     # five folds, resumable
python experiments/run_main_model_batch.py --configuration b3_sigmoid --group-by disease_cluster
python experiments/aggregate_main_model_runs.py --run-dirs runs/b6_default_disease_cluster runs/b3_sigmoid_disease_cluster --baseline-results runs/baselines_disease_cluster/results.json
python experiments/analyze_pathway_modules.py --run-dir runs/b6_default_disease_cluster
```

OnSIDES later label slice. The OnSIDES v3.1.1 label statements are bridged to ChEMBL and unified with the SIDER drugs (experiments/fetch_onsides_identifier_bridge.py, experiments/build_onsides_reports.py; docs/generated/onsides_label_slice.md): 587 drug-symptom pairs, 304 of them absent from the qualified SIDER table and 100 absent from the 2015 labels altogether (docs/onsides_label_slice_spec.md states the rules, after the adversarial review of 5 October 2026). They join the assembled table and the reliability fit through --extra-reports (the `evidence_full` table of data/releases/v0.4: 3,910 observations, 876 drug pairs over 142 drugs; the tables a rebuild writes are larger, docs/data_layer_rebuild.md).

Full data layer (the layer files above present; the build picks them up by default; the model
configurations run under a wall-time budget per fold and resume from checkpoints):

```bash
python -m mechanistic_pathway_learning.graph.build_physiology_graph --output-dir data/processed/graph_full
python -m mechanistic_pathway_learning.evidence.assemble_evidence_table --graph-dir data/processed/graph_full --output-dir data/processed/evidence_full
python experiments/run_baselines.py --graph-dir data/processed/graph_full --evidence-dir data/processed/evidence_full --group-by disease_cluster --with-kg-embedding --time-split-cutoff 2015-12-31 --output-dir runs/full/baselines_disease_cluster --markdown-output docs/generated/phase2_baselines_full_disease_cluster.md
python experiments/run_main_model_batch.py --configuration b6_mechanistic --group-by disease_cluster --run-root runs/full --extra --graph-dir data/processed/graph_full --evidence-dir data/processed/evidence_full --time-budget-seconds 10800 --max-epochs 40
python experiments/fetch_onsides_identifier_bridge.py && python experiments/build_onsides_reports.py   # OnSIDES later label slice
python -m mechanistic_pathway_learning.evidence.assemble_evidence_table --graph-dir data/processed/graph_full --output-dir data/processed/evidence_full --extra-reports data/processed/onsides/onsides_reports.parquet   # OnSIDES statements join the report table and the reliability fit
python experiments/run_main_model_batch.py --configuration b3_typed_nodes --group-by disease_cluster --run-root runs/full --extra --graph-dir data/processed/graph_full --evidence-dir data/processed/evidence_full --time-budget-seconds 10800 --max-epochs 40
```

## Setup

```
python -m venv ~/.venvs/mpl && source ~/.venvs/mpl/bin/activate
pip install -e ".[dev]"            # model and evaluation code
pip install -e ".[graph]"          # add cobra, omnipath, decoupler, chembl client for Phase 1
pip install -e ".[experiments,descriptors]"   # scipy, matplotlib, h5py for the measurement scripts the tests import; rdkit and ESM for node descriptors
pytest
```

## Layout

```
docs/            the living documents (experiment design, data sources and the rest), the decision log, and the build tables that move to configs/ at the next data-layer rebuild (symptom crosswalk with HPO exclusions, curated pathway modules)
  generated/     pages and tables a script writes
  records/       dated records, a folder per month
  drafts/        text for the owner to act on
configs/         graph build, evidence assembly, model, evaluation, baselines, ablations
slurm/           array job for flux sampling; resumable training job for a runtime-limited cluster
mechanistic_pathway_learning/
  graph/         physiology graph build (Human-GEM + OmniPath + CollecTRI + ChEMBL), currency tagging
  evidence/      HPO, SIDER/OnSIDES, PubTator3/CTD/SemMedDB loaders; evidence grading; proxy audit
  perturbation/  flux-sampling features per gene knockout; drug target mapping
  models/        linear-response and message-passing encoders, noisy-OR head, edge gates, soft constraint losses, MDL selection, baselines
  evaluation/    splits, metrics, negative controls, GWAS enrichment, equifinality tests, mechanism cards
experiments/     phase runners, HPO audit, batch driver, aggregator, module analysis, the document generators
scripts/         data-layer rebuild, raw-source fetches, the background job registry (docs/job_harness.md)
tests/
```

## Development sessions

The design, code and documents in this repository were developed with Claude (Anthropic). The public
transcripts of those sessions, each with a summary of what it settled, withdrew and left open, are on
[`docs/development_sessions.md`](docs/development_sessions.md); a new session is added there, not here.

## Conventions

Descriptive names over comments; no hard symptom-level constraints anywhere in the model;
unobserved perturbation-symptom pairs are unlabelled, not negative; every long job is
idempotent and resumable; MedDRA term tables are never committed.
