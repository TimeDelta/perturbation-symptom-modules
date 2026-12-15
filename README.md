# From Molecular Perturbations to Psychiatric Symptoms: Learning Mechanistic Pathways in a Physiological Graph

[![Decisions: how many open decisions wait on the owner, how many are owed by a session, and how many are open and closed](docs/generated/decisions_badge.svg)](docs/status.md#decisions)

Constrained graph learning of symptom-to-mechanism pathways over a compartmentalized
physiology graph. The model maps a localized molecular perturbation (a monogenic enzyme
defect, a single-target drug) to a distribution over psychiatric symptoms, explained by
one or more sparse pathway modules combined through a noisy-OR, with no diagnosis labels
anywhere in the inputs or targets.

The full experiment design, including the assumptions it argues against, is in
docs/experiment_design.md. Read that first. [docs/README.md](docs/README.md) is the map of every document, by topic.

## Status

What is current is generated, not written here: `docs/status.md` (data releases and their counts, the registered rules
and their amendments, the decisions open and closed, which documents are generated and when, when each living document
was last reviewed; `PYTHONPATH=. python experiments/generate_status.py --review` prints which are due) and
`docs/decision_history.md` (when each decision was recorded and closed, from the git history). `docs/documentation_process.md` states which documents are kept current by overwriting, which are dated
records, and the checks `tests/test_documentation_process.py` runs. The release counts below are rendered from the
manifests by `experiments/generate_status.py`:

<!-- generated:release_counts -->
- `data/releases/v0.4` (created 2026-10-06, commit b1c9d02, 44 files, 1 manifest amendment): `graph_full` 33,964 nodes and 255,367 edges; `graph` 24,185 nodes and 94,786 edges; `evidence_full` 3,910 observations over 1,655 perturbations and 11 symptoms; `evidence_slice_sweeps` 861 observations over 451 perturbations and 10 symptoms; `evidence_two_entries` 861 observations over 451 perturbations and 10 symptoms.
- `data/releases/v0.5` (created 2026-12-15, commit 8027483, 25 files, 0 manifest amendments): `graph_full` 49,652 nodes and 274,506 edges; `graph` 49,392 nodes and 273,126 edges; `evidence_full` 9,834 observations over 2,805 perturbations and 42 symptoms.
<!-- /generated:release_counts -->

The narrative that follows is the state of the project as it was written between 3 and 15 October 2026, kept as history;
the dated documents it names carry the measurements, and `docs/status.md` says which of them are current. Three of the
things that changed after it was written (the registered rules and their amendments since are in `docs/status.md` and
`docs/amendment_history.md`): the linear-response encoder
(`mechanistic_pathway_learning/models/linear_response_encoder.py`, 6 October 2026) is the one tested model and the
message-passing encoder a robustness reading (decision 9.77, 22 October 2026; `tested_models` and `robustness_models`
in `configs/registered_rules.json`); flux sampling was dropped from the confirmation on 8 October 2026
(`docs/research_summary.md`); and the label likelihood is positive-unlabelled (decision 9.90, `label_likelihood`).
Two rulings bear on every number in it. The measurements of the slice-pilot period are history and not evidence about
the current graph or encoders (the owner, 27 October 2026: "ANY numbers from that time are to have the same treatment",
decision 9.103); exactly which measurements "that time" covers is open (9.104). And the v5 graph the registration
names is `graph_full_neuronal_split_binders_drugs_v5`: a graph of that name was built on 5 November 2026 (49,834 nodes
and 275,006 edges, decision 9.106) and rebuilt on 12 November 2026 from `graph_full_neuronal` down (49,864 nodes and
275,194 edges, docs/data_layer_rebuild.md), both times with the then-registered `--membrane-potential computed_from_the_pools`; decision
9.112's change to that layer is not yet built, and the graph is rebuilt again when it is (decision 9.106). The
directories of that name written in October came from a build the owner had not asked for and are not v5 (decision
9.106, 28 October 2026).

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

A new container has no `data/raw`, `data/processed` or `runs/`. `bash scripts/rebuild_data_layer.sh` fetches the pinned sources and rebuilds the
graphs, the evidence tables and the label selections in dependency order; docs/data_layer_rebuild.md records what that reproduced on 10 October 2026
and what it did not. Install pandas 2.3.3 and pyarrow 25.0.1 first if the tables are to be compared with recorded hashes. The derived BRENDA table
is regenerated afterwards by `bash scripts/rebuild_data_layer.sh brenda`, which needs the split graph the first run builds; when the table changes,
the stage prints the graphs to delete before the first run is repeated (decision 9.88). The script's header lists its other stages, and
`experiments/check_rebuild_inputs.py`, which it runs first, reports what would be skipped and what is stale.

Reproduce the data layer by hand (downloads about 110 MB; raw files stay out of git). Human-GEM and the HPO files are fetched by tag. Human-GEM is
pinned to v2.1.1 since 4 December 2026 (decision 9.151; `scripts/fetch_raw_sources.sh` checks each file's SHA-256), so these commands no longer
give the graph of data/releases/v0.4, which was built from v2.0.1.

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

Data releases. The processed tables of each design version are committed under data/releases/<version>/ with MANIFEST.json (SHA-256, size and row count per file, the producing commit, the source pins and the license statement), so a checkout trains and evaluates without any download: `python experiments/run_main_model.py --graph-dir data/releases/v0.4/graph_full --evidence-dir data/releases/v0.4/evidence_full ...`; `python experiments/make_data_release.py --version v0.4 --verify-only` recomputes the checksums. MedDRA term names are blanked on label-derived report rows before release; raw downloads are never committed (docs/data_sources.md pins them).

Data from the Comparative Toxicogenomics Database. The literature reports of source `CTD-curated` (5,191 rows in `data/releases/v0.4/literature/ctd_relations_filtered.csv`, and the rows of that source in the report tables) are derived from the curated chemical-disease statements of CTD ([ctdbase.org](https://ctdbase.org/)), file `CTD_chemicals_diseases.tsv.gz`, report created 29 September 2026. Cite CTD in any work that uses them: Davis AP, Wiegers TC, Sciaky D, Barkalow F, Strong M, Wyatt B, Wiegers J, McMorran R, Abrar S, Mattingly CJ. Comparative Toxicogenomics Database's 20th anniversary: update 2025. Nucleic Acids Res. 2025;53(D1):D1328-D1334. [doi:10.1093/nar/gkae883](https://doi.org/10.1093/nar/gkae883). CTD's data are "freely available to non-commercial users; commercial users are asked to purchase a license", and its terms also ask for links to its pages and a notice of use; `data/releases/v0.4/literature/CTD_TERMS.md` quotes the terms and gives the form of the links (`mechanistic_pathway_learning/evidence/ctd_terms.py` writes that file beside every table derived from CTD).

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
