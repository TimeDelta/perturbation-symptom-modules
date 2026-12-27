# Code review findings left for the owner (draft, 28 November 2026)

A draft for the owner: the correctness bugs that the code reviews of 28 November 2026 found, an independent agent
confirmed by reproducing them or reading the code, and that were not fixed because each fix would change a registered
value or what a build, a measurement or a run writes. Wave 5 reviewed the code changed on main since 24 November 2026
(bfbc3a7..c24727c); wave 6 reviewed the older code of the confirmatory path at 7d0003c. The bugs whose fix changes no
output were fixed with tests and are on main in the commits of 28 November 2026 that name them. Each entry gives the
reviewer's statement, the failure scenario, the verifier's reasoning and the minimal fix proposed; the reproductions
are filed in `docs/records/2026-11/code_review_reproductions_2026-11-28/` (index:
`docs/records/2026-11/code_review_reproductions_2026-11-28.md`). This is engineering work: no outside source was read, and
nothing here has been ruled. Severity is the reviewer's.

There are 27 findings: 4 high, 10 medium, 13 low.

## Status as at 26 December 2026

Every finding below was checked against the code as it stands on that date, by reading it and by reproducing the
failure it describes. Four are **fixed**: 3 (the catalysis direction, commit `0e58c8f6`), 4 (the deciding bootstrap
not resampling seeds, commits `d08c3285` and `180f3825`, with `--bootstrap-level` now defaulting to `seed_and_row`
and a registered rule `bootstrap_level`), 10 and 21. Twelve are **live but moved**: the defect is unchanged and the
line number in the heading is stale. The rest are live at the line given.

Finding 1 is fixed as of this date, in this session; its paragraph below is kept as written and the fix is
described at the end of it.

The line numbers are not updated here, since each heading records where the finding was made.

## 1. High: mechanistic_pathway_learning/evidence/clinical_trial_adverse_events.py:211 (wave 6, the evidence loaders, F1)

**What is wrong.** read_lowest_level_to_preferred_term reads column 5 of an LLT row as its preferred term's concept.
In SIDER 4.1, column 5 of an LLT row is the LLT's own concept; the LLT and its PT share column 3. So the map is
identity-only and never maps a real lowest-level term to its preferred term. This contradicts the module docstring,
which says terms map through it because trials code at either level.

**When it fails.** A ClinicalTrials.gov term coded at LLT level ('Anxiety attack', 'Bad dreams', 'Acute depression',
'Aggressive reaction', 'Chronic insomnia') gets None from symptom_of_term. Its ClinicalTrials-arms report and
comparison are dropped without any count, and it is also left out of systematically_assessed_symptoms.
experiments/measure_label_negative_sources.py uses the same map.

**Verification.** Code reads concept_type, preferred_concept = row[3], row[4] and maps each LLT name to its column-5
concept. In the pinned data/raw/sider_4.1/meddra_all_se.tsv.gz, column 5 equals column 3 on all 145,742 LLT rows
(awk): column 5 is the LLT's own concept. The LLT and its PT share column 3 ('C0000729 LLT C0000729 Abdominal cramps'
and 'C0000729 PT C0000737 Abdominal pain'). On the real file, read_lowest_level_to_preferred_term returns 3,996
entries, and none of them maps an LLT to a PT with a different name. 'abdominal cramps', 'anxiety attack', 'bad
dreams', 'acute depression', 'chronic insomnia' and 'aggressive reaction' all give None
(verify_evidence_loaders/f1_check.py). Pairing by column 3
(load_onsides_label_events.sider_lower_level_to_preferred_terms) reaches a target symptom for 102 LLT names that
symptom_of_term now drops (f1_reach.py). One of them, 'parasuicide', reaches two symptoms (self_injury and
suicidality). The fixture at tests/test_clinical_trial_adverse_events.py:104-105 puts the PT concept in column 5 of
the LLT row, a layout the real file does not have. No registered rule or decision row states an identity-only map, and
the module docstring says the opposite. Callers: experiments/fetch_clinicaltrials_adverse_events.py:106 and
experiments/measure_label_negative_sources.py:122. How many real trial terms are affected was not measured: no
ClinicalTrials.gov cache is on disk.

**Proposed fix.** For the owner, since it changes the ClinicalTrials-arms reports and comparisons and the
measure_label_negative_sources measurement. Pair the LLT and PT rows by column 3 (row[2]), as
sider_lower_level_to_preferred_terms does, or reuse that function. symptom_of_term must then refuse, or say how it
chooses, when one LLT reaches PTs of different symptoms (parasuicide). Rewrite the fixture so the LLT row carries its
own concept in column 5 and shares column 3 with its PT, and correct the function's docstring ('with the
preferred-term concept beside it').

**Fixed on 26 December 2026.** The pairing key is now the UMLS label concept, column 3 (`row[2]`), which the LLT
row and the PT row of one (drug, label term) pair share, as
`evidence/load_onsides_label_events.sider_lower_level_to_preferred_terms` already read it. The map returns a set of
preferred-term names per lowest-level term, since one can fall under several across labels, and `symptom_of_term`
resolves it only where the preferred terms that have a symptom agree on one, so an ambiguous term is left unmapped
rather than resolved arbitrarily. The test fixture was the reason this passed review: it wrote the PT's concept in
the LLT row's own-concept column, a layout no SIDER row has, so a map that could never pair anything looked
correct. It now uses the real layout and a second test covers the disagreement case.


## 2. High: mechanistic_pathway_learning/evidence/impc_knockout_phenotypes.py:258 (wave 6, the evidence loaders, F2)

**What is wrong.** The insomnia and somnolence_or_hypersomnia crosswalk rows list SLW (sleep-wake) as a negative
procedure but name no MP term. So terms_of_symptom[symptom] is empty, and no significant sleep-wake call can ever
block a sleep negative. A knockout whose sleep was significantly abnormal still gets 'measured absence' rows for both
sleep symptoms. This contradicts the crosswalk note, which says only 'the measured absence of a sleep change in the
sleep-wake procedure is read'.

**When it fails.** A knockout with a significant SLW call (MP:0011396, abnormal sleep behavior), for example LCP1
heterozygote, gets report_value 0 rows 'IMPC-knockout|LCP1|SLW|insomnia|absent|heterozygote' and the same for
somnolence. Their model_description says 'no significant genotype effect on the symptom's terms'. They enter the soft
priors as negatives.

**Verification.** Lines 205-207 build terms_of_symptom from mp_term_ids. Both sleep rows
(configs/impc_symptom_crosswalk.csv rows 12-13 and _fine rows 15-16) list SLW and no MP term, so the block at line 258
can never fire. Reproduced on the raw pinned data/raw/impc/statistical-results-ALL.csv.gz (release 24.0), not only on
the reviewer's extract (verify_evidence_loaders/f2_check.py). There are 509 SLW (gene, zygosity) tests, 81 of them
with a significant call, all MP:0011396. With every human gene treated as on the graph, 976 sleep negatives are
emitted, 162 of them for those 81 knockouts, and negatives_blocked_by_a_hit is 0 under both crosswalks. Example:
IMPC-knockout|LCP1|SLW|insomnia|absent|heterozygote, report_value 0, 'no significant genotype effect on the symptom's
terms'. This is not a stated design choice. The crosswalk note reads only 'the measured absence of a sleep change in
the sleep-wake procedure', and decision 9.48(c) defines an absence as 'a line tested on the crosswalked procedure
without a call'. A line with a significant abnormal-sleep-behavior call has neither. 162 is an upper bound, since the
current graph is not on disk.

**Proposed fix.** For the owner, since it changes the IMPC report table. Let a significant call on the procedure's
undirected term block the negative. For example, add a blocking-terms column to both IMPC crosswalks naming MP:0011396
for the insomnia and somnolence_or_hypersomnia rows, and add those terms to terms_of_symptom only, never to
term_to_rows, so that no positive is read. Correct the build_reports docstring to match.

## 3. High: mechanistic_pathway_learning/graph/build_physiology_graph.py:620 (wave 6, the core graph build, F1-reaction-brain-expression-reversed)

**What is wrong.** propagate_brain_expression_to_reactions reads the catalysis direction backwards, so no reaction
node ever gets a brain_median_tpm_max. The function finds the gene end of each catalyzed_by edge with
`catalysis.target_id.isin(gene_values.index)`. But gene_values is indexed by every node id, reactions included. The
build writes catalyzed_by as gene -> reaction (line 228; module docstring line 14), so the target, a reaction, always
passes the test. The 'gene side' is then the reaction and the 'reaction side' the gene. Reaction values are NaN at
this point, so dropna removes every row. This contradicts the function's docstring, annotate_brain_expression's
docstring (lines 551-553), the module docstring (lines 37-39), docs/experiment_design.md line 411 ('reactions inherit
the largest value over their genes ... and in the structural node features') and experiment_data.py line 70. The test
passes only because its fixture writes the edges reaction -> gene.

**When it fails.** A build with --brain-expression gives GENE:DPM1 (3.5 TPM) -catalyzed_by-> MAR00001. MAR00001 gets
brain_median_tpm_max NaN where it should get 3.5. ExperimentData.structural_node_features then puts 0 in the brain
expression column (offset+4, experiment_data.py lines 146-147 and 732) for every reaction, in every model that reads
the structural features.

**Verification.** The code shows it directly. gene_values = nodes.set_index("node_id")["brain_median_tpm_max"] is
indexed by every node id, so catalysis.target_id.isin(gene_values.index) is True on every row. Every writer stores
catalyzed_by as gene -> reaction: build_physiology_graph line 228, reactome_import line 572, curated_mechanisms
NODE_TYPES_OF_RELATION ("gene", "reaction") and manganese_extension line 102. So gene_side picks up the reaction and
reaction_side the gene. The reaction's value is NaN after annotate_brain_expression, and dropna then empties
per_reaction. My snippet (verify_graph_core_snippets/v1_reaction_brain_value.py) gives MAR00001 nan and
brain_expression_known False in the build's direction, and 3.5 in the reversed direction that
tests/test_brain_expression_annotation.py lines 67-68 use. History only (the v0.4 graph_full, 2026-10-06, not the
current graph): 0 of 12,877 reactions carry a value, and all 23,944 catalyzed_by edges run gene -> reaction. The
function has had this form since e928afb (3 October 2026), and the edge direction was already gene -> reaction then.
This contradicts the function's docstring, annotate_brain_expression's docstring, the module docstring (lines 37-39),
docs/experiment_design.md lines 124 and 411 and experiment_data.py line 70. No registered rule covers brain
expression. Consequence: structural feature offset+4 is 0 for every reaction.

**Proposed fix.** In propagate_brain_expression_to_reactions, choose the gene end by node type: source_is_gene =
catalysis.source_id.map(nodes.set_index("node_id").node_type) == "gene"; gene_side =
catalysis.source_id.where(source_is_gene, catalysis.target_id); reaction_side =
catalysis.target_id.where(source_is_gene, catalysis.source_id). Turn the test fixture's catalyzed_by rows to gene ->
reaction. This changes nodes.parquet (reaction brain_median_tpm_max and brain_expression_known), so it is left for the
owner.

**Added 9 December 2026:** the owner ruled this finding on 7 and 8 December 2026 (decision 9.169: fixed on `main`
before 37b's "before" build, and a reaction takes `brain_expressed` when any gene that catalyses it is flagged). The
fix is built on the branch `d5-brain-flag-1208`, not yet on `main`.

**Added 12 December 2026:** the fix and the flag are on `main` since 12 December 2026, landed under decision 9.171 (4).

## 4. High: experiments/score_confirmatory.py:467 (wave 6, the confirmatory scorer and baselines, F1-seeds-not-resampled)

**What is wrong.** The bootstrap that decides H1 resamples only rows. In every resample it averages all five seeds, so
seed variance never enters the interval or the p-value. docs/preregistration.md lines 801-803 (15 October 2026, commit
d3e3fbd) registers the opposite: "The deciding bootstrap resamples the five composite seeds and the leakage groups
together, so the interval includes the seed variance that the precision statement above records as missing". Whether
the registration text or the scorer is the rule is the owner's call, so nothing was changed.

**When it fails.** Four seeds score below the best baseline and one seed scores far above it. The seed mean is
positive, every group resample holds all five seeds, and the interval comes out narrow. H1 is confirmed even though
resampling the seeds, as registered, would put about a third of resamples at or below zero.

**Verification.** The code shows it plainly. In experiments/score_confirmatory.py, bootstrap_rows (lines 192-202)
returns row indices only. differences() (lines 462-472) averages over every one of arguments.seeds in each resample.
The bootstrap loop (lines 479-486) never draws seeds, and no other code under experiments/ or
mechanistic_pathway_learning/ has a seed-level or two-level bootstrap. The registration says the opposite in three
places. docs/preregistration.md lines 801-803 (and frozen baseline line 795) say the deciding bootstrap resamples the
five composite seeds and the leakage groups together. Closed decision 9.38, which is a ruled decision and stronger
than what the reviewer cited, says: 'The free correction taken with it: the two-level bootstrap resamples the five
composite seeds and the leakage groups in each replicate, reusing per-seed predictions with no retraining'. Commit
d3e3fbd registered this and changed the scorer's floor rule in the same commit, but not its bootstrap.
configs/registered_rules.json does not contradict the registration: num_bootstrap's 'means', 'the same rows for every
model, seed and baseline', holds under either design. Reran the reviewer's demo_seed_variance.py through the scorer's
own main() into my own scratch dir and got identical numbers. Per-seed macro differences were -0.048, -0.046, -0.046,
-0.048 and +0.803. The deciding reading was +0.123 [+0.119, +0.143], p 0.0025, and H1 was confirmed. Resampling the
seeds put 32.6 percent of resamples at or below zero. The code contradicts a ruled decision, but fixing it changes the
measurement the scorer writes, so it is left for the owner. Related side observation, not verified by a run: the same
decision registers effect sizes in standard errors under a shared and a per-model divisor. The scorer computes
neither, although its markdown says 'the effect sizes below carry the question of size'.

**Proposed fix.** In score_confirmatory.main, in each bootstrap replicate draw len(arguments.seeds) seed positions
with replacement from the same generator as the rows. Pass the drawn seeds into differences() in place of
arguments.seeds, keeping each model seed paired with the baseline seed of the same number. Keep the point estimate as
the plain mean over the five seeds. No registered value changes, but lockbox_scores.json intervals and p-values do, so
the owner decides.

## 5. Medium: experiments/measure_leakage_only_adversary.py:138 (wave 5, splits, leakage and scoring (recent code), F3)

**What is wrong.** The adversary measurement's degree_popularity is not the registered degree_popularity. one_draw
scales by node_degree summed over perturbation_seeds (lines 138-139 and 191-193). The registered baseline
(run_baselines.py:124-127) scales by data.perturbation_degrees_for_strata, which reads seeds_for_degree (a drug's
targets, not its entry node) and, on a gene/protein split graph, the hop over encodes. The new
experiments/calibrate_leakage_ceiling.py (ADVANTAGE_KEY, line 75) accepts *_advantage_over_degree_popularity as the
advantage to fit.

**When it fails.** On a split graph every gene's raw seed degree collapses to about 1, so the measurement's
degree_popularity ranks gene rows exactly as popularity does, while the registered one does not. On a drug-entry graph
a drug's raw degree counts its entry node's mechanism and carrier edges, which seeds_for_degree's docstring calls 'a
different quantity'. A calibration run with --advantage gene_stratum_macro_advantage_over_degree_popularity (or any
*_over_degree_popularity) fits the adversary against a baseline the confirmatory test does not have, so the ceiling is
not 'one standard error of the test's own reading' (decision 9.35). Fix (engineering): use
data.perturbation_degrees_for_strata in one_draw, as run_baselines does.

**Verification.** one_draw scales degree_popularity by node_degree summed over perturbation_seeds
(measure_leakage_only_adversary.py:138-139, used at 191-193). The registered degree_popularity reads
data.perturbation_degrees_for_strata (run_baselines.fit_and_predict, line 124). That property uses seeds_for_degree,
which takes a drug's targets rather than its entry node, and on a graph with protein nodes it adds the hop over
encodes. degree_popularity is a confirmatory baseline (preregistration.md:184; score_confirmatory.BASELINES).
perturbation_degrees_for_strata (95dbd52, 8 Oct 2026) is older than the measurement (816ad03, 14 Oct 2026), so the two
never matched. My script (verify_evaluation/f3_degree_in_one_draw.py) runs one_draw itself on a synthetic gene/protein
split graph and records the degrees passed to the degree-scaled PopularityBaseline. Every held-out gene gets 1.0,
against registered degrees of 7, 8 and 1. Drugs seeded on their targets get 16 and 16, against 14 and 14. Drugs seeded
on entry nodes get 2 and 2, against 18 and 5. With every gene at the same degree, the gene stratum's advantage over
degree_popularity is just its advantage over popularity, because a constant factor does not change a ranking.
calibrate_leakage_ceiling.ADVANTAGE_KEY (line 75) accepts *_over_degree_popularity as an advantage to fit. The default
graph is not on disk, so the size of the gap on the real graph was not measured.

**Proposed fix.** In experiments/measure_leakage_only_adversary.py one_draw, replace lines 138-139 with
`degrees_for_strata = data.perturbation_degrees_for_strata; held_out_degrees = degrees_for_strata[held_out_rows];
training_degrees = degrees_for_strata[training_rows]`, as run_baselines does. Update the one_draw docstring so
'degree-scaled popularity' names the registered degree. No registered value changes. The *_over_degree_popularity
columns the measurement writes (its JSON and markdown table) do change. The committed 14 Oct 2026 record holds such
columns computed on the raw seed degree and would read differently if re-run; it is history and the fix does not
rewrite it.

## 6. Medium: mechanistic_pathway_learning/evidence/load_open_targets_statements.py:178 (wave 5, evidence (recent code), F1)

**What is wrong.** perturbations_of_target_by_direction joins every Open Targets inhibition statement to the bare gene
symbol. Its docstring assumes that symbol is seeded -1 (a loss of function). The v4 assembler call passes
--seed-gain-of-function-genes-positive, which seeds 17 bare gene symbols +1. On v4, an inhibition statement on one of
those genes therefore joins a perturbation that raises the target's activity. That is the wrong-direction join the
owner's ruling of 24 November 2026 ("1 yes please fix") and decision row 8.5 ("a statement joins the perturbation that
moves its target the same way") were meant to end. An activation statement on such a gene joins nothing, even though
the table holds a +1 perturbation of it.

**When it fails.** scripts/rebuild_data_layer.sh:176-181 builds evidence_full_v4 with
--seed-gain-of-function-genes-positive and --open-targets-scoped-rows. GRIN2D is one of the 17 genes seeded +1 under
its bare symbol (decision 9.54 lists it). The curation holds GRIN2D inhibition cognitive_impairment, a row of
configs/open_targets_fine_constructs.csv. GRIN2D has a positive cognitive_impairment report from ORPHA:442835, of
Orphanet's gain-of-function type. The join maps (GRIN2D, inhibition) to "GRIN2D", so reliability_reports emits
"inhibition of GRIN2D" on the GRIN2D cognitive_impairment item, whose perturbation v4 seeds +1. The same applies to
experiments/measure_open_targets_reliability_effect.py, which defaults to evidence_full_v4.

**Verification.** The code shows it and an end-to-end run reproduces it. perturbations_of_target_by_direction
(load_open_targets_statements.py:174-180) maps every bare gene id to (gene, 'inhibition') and never looks at the sign
the gene is seeded with. assemble() line 931 passes it the gene ids only. seed_monogenic_reports
(assemble_evidence_table.py:615-635) seeds a gene +1 under its bare symbol when every causal association behind its
reports is Orphanet's gain-of-function type and seed_gain_of_function_genes_positive is set. The v4 step
(scripts/rebuild_data_layer.sh:176-181) passes --seed-gain-of-function-genes-positive together with
--open-targets-scoped-rows. Reproduction script:
`docs/records/2026-11/code_review_reproductions_2026-11-28/wave5/verify_evidence/f1_end_to_end_assemble.py`.
It runs the real assemble() with v4's flags, the current coarse crosswalk and the raw HPO and Orphadata files. It uses
the v0.4 release graph_full nodes, because data/processed/graph_full is not on this disk. It leaves out the drug
sources: they are absent, and Open Targets joins gene perturbations only. The scoped rows are built in memory from
experiments/scope_open_targets_symptom_labels.mapped_rows. Result: 17 genes are seeded +1, GRIN2D among them. GRIN2D's
OMIM:617162 MENDELIAN association reaches no mapped symptom, so it does not stop the +1 seed. 7 Open Targets reports
are appended. One of them, GRIN2D cognitive_impairment 'inhibition of GRIN2D', joins a perturbation seeded [+1.0].
With the flag off, the same report joins a -1 seed. The real statement is configs/open_targets_fine_constructs.csv
line 65 (wording 'decreased memory'). The reviewer's own repro used a made-up wording and PMID, but the end-to-end run
uses the real scoped rows. The activation half of the claim ('an activation statement on such a gene joins nothing')
is true of the code but has no case today: the only positive scoped statements on the 17 genes are GRIN2D inhibition
statements (cognitive_impairment, compulsive_behavior, hyperactivity, psychosis). The same blind spot is in prose in
three places: - Decision row 8.5 (docs/open_decisions.md:102): 'so on a table without that allele (v4) an activation
statement joins nothing'. - scripts/rebuild_data_layer.sh:130-131. -
experiments/measure_open_targets_reliability_effect.py:76-77. No registered value is affected:
configs/registered_rules.json has no rule on Open Targets, the join or gain-of-function seeding. The fix does change
what the v4 build writes: evidence_reports.parquet loses the GRIN2D cognitive_impairment report, and the reliability
fit and reliability_posterior column can move. v5 (--allele-perturbations) is unchanged, because all of its bare ids
are seeded -1. The 8.5 row text is the owner's: a correction to it must be shown to them before push. Full suite,
read-only from the checkout root: 2225 passed, 27 skipped, exit 0.

**Proposed fix.** Read the seed sign, not the id. In assemble(), before line 931, collect the bare gene ids (no '|')
whose perturbation_nodes sign is +1 in the reports frame, and pass them as a new keyword,
perturbations_of_target_by_direction(gene_perturbation_ids, bare_genes_seeded_positive=...). It defaults to an empty
set, so the existing tests keep passing. In that function, a bare id in the set maps to (gene, 'activation') and not
to (gene, 'inhibition'). Do not pass assemble's gain_of_function_genes instead. Under --allele-perturbations it holds
the genes with a hypermorph or neomorph allele, whose bare ids are seeded -1, so passing it would wrongly drop correct
inhibition joins on v5. In the same commit: - Update the function's docstring. - Update the comments at
rebuild_data_layer.sh:130-131 and measure_open_targets_reliability_effect.py:76-77. The measure script would derive
the same set from the perturbation_nodes of the table it reads. - Draft the correction to the 8.5 row for the owner to
confirm before it is pushed. - Add a test: a bare gene seeded +1 takes activation and not inhibition.

## 7. Medium: mechanistic_pathway_learning/evidence/assemble_evidence_table.py:399 (wave 6, data loading and labels, F8)

**What is wrong.** A curated drug target that has no ChEMBL id is named CURATED:<gene> (curated_drug_wiring.py line
95). The drug's group id keeps the text before the first colon of each '<target id>:<action>', so every such target
becomes 'CURATED'. Drugs that share no target are then given one group_id and disease_cluster_id. This contradicts the
module docstring, which says group_id is 'the dominant ChEMBL target for a drug'. A fix changes what the v5 build
writes, so it is for the owner.

**When it fails.** The v5 build passes both curated tables ($drug_wiring, rebuild_data_layer.sh line 320).
Solriamfetol (SLC6A2, SLC6A3), flupentixol and zuclopenthixol (DRD1, DRD2) and budipine (CHRM1, NMDA) all get group_id
'CURATED|CURATED'. Periciazine and pizotifen both get 'CURATED|CURATED|CURATED|CURATED|CURATED'. Under group_by gene
or disease_cluster (the run_baselines default is gene), drugs that share no target share a leakage group. Under the
registered disease_cluster_and_targets, merge_drugs_with_their_targets joins them through 'group:CURATED|CURATED'
whatever their target nodes. Whether this changes the registered components cannot be measured here, because the v5
table is not in this checkout.

**Verification.** Reproduced by calling aggregate_reports_to_observations directly
(verify_data_labels_snippets/v_f8_group_ids_through_aggregate.py). Solriamfetol (CURATED:SLC6A2, CURATED:SLC6A3) and
flupentixol (CURATED:DRD1, CURATED:DRD2) both get group_id and disease_cluster_id 'CURATED|CURATED'.
merge_drugs_with_their_targets then puts them in one group although they share no target node. The cause is line 399,
which keeps the text before the first colon of each '<id>:<action>', while curated_drug_wiring.py line 95 names a
target with no ChEMBL id 'CURATED:<gene>'. This reaches the v5 build: it passes both curated tables, and under
--curated-label-events assemble() sets drug_targets_by_perturbation by setdefault for every curated-target drug with
nodes (line 903). No registration or decision text states this behaviour, and the module docstring says the group is
the drug's dominant target. Found while verifying: graph-compound targets ('COMPOUND:<metabolite ids>', read by
default from configs/drugs_acting_as_graph_compounds.csv) collapse the same way. Tryptophan (MAM03089) and levodopa
(MAM02354) both get group 'COMPOUND' (v_f8_graph_compound_targets.py). Whether those two reach the v5 table with a
compound target cannot be checked, because the v5 table is not in the checkout.

**Proposed fix.** In aggregate_reports_to_observations, build the group from the drug's target ids, as the unmapped
branch of assemble() already does ("|".join(sorted(target.target_chembl_id ...))), and keep the description string
only for the source column. The one-line version is `part.rsplit(":", 1)[0]` at line 399. It fixes every case in the
committed configs (curated targets, single-metabolite compounds) but would still split a multi-metabolite COMPOUND id
joined by ';'. Either fix changes the group_id and disease_cluster_id that v5 writes, and possibly the leakage
components and the lockbox, so it is for the owner.

## 8. Medium: mechanistic_pathway_learning/graph/reactome_import.py:769 (wave 6, the core graph build, F2-neuronal-variant-drops-a-sign)

**What is wrong.** import_reactome_layer drops duplicates on (source, target, relation) without the sign and keeps the
first row. The base graph holds some regulations twice, at +1 and -1, from complex and single CollecTRI rows
(build_physiology_graph line 782 drops only whole-row duplicates). The neuronal variant keeps whichever sign came
first in row order, and the summary does not report the loss. Decision 9.122 (1), ruled 8 November 2026, keeps every
distinct claim of a contested (source, target, relation). The same key-only rule also merges base rows that have one
key but different evidence sources.

**When it fails.** The base graph holds FOS -regulates_transcription_of-> ABCB1 at +1 and at -1, which cancel at
ABCB1. After import_reactome_layer it holds only +1. Its summary says edges_removed 0 and edges_added -1, and the
variant script's edges_added_in_total is the same difference. On the raw files on this container (data/raw/omnipath,
not a release graph), 166 regulation keys carry both signs, and a key-only dedup removes 166 rows.

**Verification.** reactome_import line 769 drops duplicates on (source_id, target_id, relation_type) and keeps the
first row. add_edge (lines 483-491) does no dedup of its own. edges_added and edges_removed (lines 785-786) count only
the kept mask, so a row lost here never shows as removed. The base build drops only whole-row duplicates (each layer,
and line 782), and the manganese step concatenates without dedup. build_neuronal_graph_variant.py passes the base
edges in unchanged (lines 387-430). My snippet (v2_import_drops_a_sign.py) puts 4 rows in and gets 2 out: FOS -> ABCB1
at -1 and +1 keeps only the first, and one SRC -> EGFR claim with two evidence sources keeps the first evidence. The
summary reads edges_removed 0, edges_added -2. History (v0.4 graph_full, not the current graph): 166 keys carry both
signs, all regulates_transcription_of, and a key-only dedup removes 166 rows. In the raw CollecTRI file, FOS -> ABCB1
is +1 on the FOS row and -1 on twelve FOS/JUN complex rows. Nothing states this as a design choice, and
gene_protein_split line 262 puts the sign in its key. Decision 9.122 (1), ruled 8 November 2026 with its build still
open, keeps every distinct claim of a contested key. So this is at odds with what that ruling intends, not a breach of
a built rule.

**Proposed fix.** Line 769: edge_table.drop_duplicates([column for column in ("source_id", "target_id",
"relation_type", "sign") if column in edge_table.columns], ignore_index=True), and add the number of rows the dedup
merged to the summary. This changes the neuronal variant and every graph built from it, v5 among them, and may also
keep new Reactome edges that share a key with another edge at the other sign. Left for the owner.

## 9. Medium: mechanistic_pathway_learning/models/relational_message_passing_encoder.py:797 (wave 6, the models, F1)

**What is wrong.** The fixed point of the shared_low_rank message-passing encoder is not a contraction once a
conjunction relation is on. This is the robustness model's default: --relation-parameterisation shared_low_rank,
--fixed-point-tolerance 1e-3, --conjunction-relations member_of with the minimum aggregation. The comment at lines
128-139 says self and relations 'share relation_norm_bound, half each, so the whole update is bounded by it and the
iteration contracts'. But the per-node divisor `feeding` (lines 797-802) counts only the compressed stacked rows.
conjunction_messages, change_only_messages and entry_messages are all added to self_messages outside that divisor
(lines 777-782), and the entry maps are not bounded at all.

**When it fails.** A node fed by a stacked relation and also by member_of has a Lipschitz constant up to 0.45 + 0.45 +
0.45 = 1.35. Toy: two nodes, g->c activates, c->g activates, g->c member_of, transforms at their bound, layer bias
0.1. The iteration uses all 60 of 60 rounds and the field grows to [382, 540]; the linearised update's spectral radius
is 1.086. Control: the same graph with member_of averaged inside the divisor (aggregation 'mean') settles in 41 rounds
at [1.008, 1.008]. On the real graph this needs a complex node that is fed by member_of and another relation and sits
on a cycle. Whether trained parameters reach that is not measured, because data/processed is absent. No test covers a
conjunction relation under the fixed point: tests/test_conjunction_minimum.py never sets fixed_point_tolerance.

**Verification.** The code shows it plainly. relational_message_passing_encoder.py, lines 128-139, says the self
weight and the summed relation messages "share relation_norm_bound, half each, so the whole update is bounded by it
and the iteration contracts". But stacked_relation_adjacency (525-527) leaves the conjunction, entry and change-only
relations out of the stack. propagate (777-782) adds conjunction_messages to self_messages, and the per-node divisor
`feeding` (797-802) counts and divides only the compressed stacked rows. Each conjunction transform is held to 0.45,
so a complex node fed by a stacked relation and by member_of has a one-round gain of up to 0.45 + 0.45 + 0.45 = 1.35.
The defaults make this the registered robustness model (confirmatory_v2_message_passing_noisy_or):
DEFAULT_CONJUNCTION_RELATIONS = ("member_of",) at line 85, --conjunction-aggregation minimum (run_main_model.py 1938),
--relation-parameterisation shared_low_rank (2034), --fixed-point-tolerance 1e-3 (1984). I reran the reviewer's toy
and got 60 of 60 rounds, field [382.1, 540.4] and spectral radius 1.0864; the 'mean' control settles in 41 rounds at
[1.008, 1.008]. My own check (verify_models_snippets/f1_one_round_jacobian.py) reads the one-round Jacobian of the
encoder's own propagate by autograd. Under minimum and soft_minimum the complex's row is [0.9, 0, 0.45], with infinity
norm 1.35 and spectral radius 1.0864; under mean the infinity norm is 0.9 and the spectral radius 0.84. No decision
row, preregistration item or registered rule exempts conjunction relations from the bound. One correction to the
reviewer's wording: the entry maps are unbounded, but an entry node is a source whose state does not depend on its
targets. Its messages are a sustained input (the comment at 117-121 says so) and do not raise the spectral radius on
their own, so the defect is the conjunction term, plus the change-only term where change-only edges are on. Not
measured: whether trained parameters on the current graph reach a gain above 1, because data/processed is absent.

**Proposed fix.** For the owner, not made. It changes what every shared_low_rank message-passing run with a
conjunction relation computes, which is the registered robustness model; no value in configs/registered_rules.json
changes. The fix: under bounds_the_update, add 1 to `feeding` for each conjunction relation that has members into a
node (and for each change-only relation that feeds it), and divide relation_messages + conjunction_messages (+
change_only_messages) together by it. Update the comment at lines 128-139 and add a test that runs a conjunction
relation under fixed_point_tolerance.

## 10. Medium: mechanistic_pathway_learning/models/linear_response_encoder.py:1424 (wave 6, the models, F2)

**What is wrong.** set_bottleneck_edge_demand_from_edges keys the input edges by the caller's graph relation
(substrate_of / product_of). Under --cofactor-relations, a carrier edge sits in the bottleneck adjacency under
cosubstrate_of / coproduct_of instead. So the carrier edge's stated stoichiometric coefficient never matches and its
demand stays 1. The docstring says only the derived relations (depletes_substrate, product_opposes) keep demand 1, and
that 'what is registered is the demand of the relations the graph states'. Carrier edges are stated substrate_of /
product_of edges.

**When it fails.** The registered linear-response model is affected. It runs --cofactor-relations (the default for
this encoder, run_main_model.py:504-505), --cell-class-weights, the limiting_step rule and stoichiometric demand, all
on (run_main_model_batch.py:55, 91-96). For it, the limiting-step bottleneck ignores every carrier edge's coefficient,
and the run record's entries_with_a_stated_coefficient undercounts without saying why. Toy: carrier edge 0->1 with
coefficient 2 gets demand 1.0 under cosubstrate_of, while main substrate 3->1 with coefficient 3 gets 3.0. How many v5
carrier edges state a coefficient above 1 is not measured (data/processed absent). Whether a recycled carrier should
carry a demand at all is the owner's physiology call; the code contradicts its own docstring either way.

**Verification.** linear_response_encoder.py line 1436 keys the input edges by the caller's relation: `stated_key =
(relation * N + target) * N + source`. Line 1441 keys the bottleneck side by self.bottleneck_edge_relation, the
relation of the stacked row (line 857). expanded_adjacency_entries (1043-1047) moves every carrier edge to
cosubstrate_of / coproduct_of, which are appended after the graph's relations. The trainer (run_main_model.py 780-782)
passes data.edge_relation, the graph's own relation. So no carrier entry finds its key, and torch.where gives it
demand 1. The graph build does write a coefficient on every reaction participant edge, carriers included
(build_physiology_graph.py 224 and 231-232). --cofactor-relations is on by default for the linear-response encoder
(run_main_model.py 504-505) and is named in V4_LINEAR_RESPONSE_MODEL together with limiting_step, so the tested model
is affected. I reran the reviewer's toy: carrier 0 -> 1 under cosubstrate_of gets demand 1.0, main substrate 3 -> 1
gets 3.0, and entries_with_a_stated_coefficient is 2 of 4. No test and no decision row covers carrier demand. The
docstring says only the derived relations (depletes_substrate, product_opposes) keep demand 1, and that 'what is
registered is the demand of the relations the graph states'. Preregistration item 32b registers the same
derived-relation exception and keying 'on (relation, target, source)'. A carrier relation is a stated edge moved to a
relation of its own, not a derived one. Item 32b does not name carriers either way, and whether a recycled carrier
should carry a demand is the owner's physiology call. Not measured: how many carrier edges on the current graph state
a coefficient above 1, because data/processed is absent. **Measured 24 December 2026** on release v0.5 of 15 December 2026,
through the trainer's own loader and the carrier rule `all`: 1,928 carrier edges, 954 on the consumer side with 466
stating a coefficient above 1 (430 of them aminoacyl-tRNA species entering the 23 Protein assembly reactions, 36
cofactor stoichiometry of 2 to 4) and 974 on the yield side with 458 above 1, the largest 533 on both.
`docs/records/2026-12/carrier_demand_check_2026-12-24.md` holds the method, what a ruling would touch and a check of
this finding against decision 9.65's erratum. **Ruled and built 24 December 2026** (decision 9.189): carriers take
their stated demand, on the owner's "Yes". The stated edges are keyed by the relation they hold in the stack, the
first of the two fixes proposed below, and `coproduct_of` joins the yield rule of decision 9.65.

**Proposed fix.** For the owner, not made. It changes the bottleneck of the tested linear-response model wherever a
carrier edge states a coefficient above 1, and the stoichiometric_demand counts in the run record; no registered value
changes. If carriers should get their stated coefficient, key the stated edges by the relation they hold in the stack:
keep the relabelled per-edge relation from expanded_adjacency_entries, or pass cofactor_edges into
set_bottleneck_edge_demand_from_edges and apply the same substrate_of -> cosubstrate_of and product_of -> coproduct_of
relabel before building stated_key. If the owner rules that carriers keep demand 1, the fix is to the docstring and
item 32b's list instead, which then name carriers next to the derived relations, plus a count of the carrier entries
left at 1.

## 11. Medium: experiments/run_main_model.py:2795 (wave 6, the runner, F1)

**What is wrong.** The best epoch's laboratory readout and label propensity are never restored. The restores of
state['best_laboratory_readout'] (2799) and state['best_label_propensity'] (2801) sit under `elif
entmax_is_annealing(arguments) and len(validation_indices):`, a branch taken only when state['best_encoder'] is None.
Both are set only in the `improved` branch together with best_encoder (2761-2767), so they are always None in that
elif and the restores never run. git show 4d2f723d (entmax, 21 Oct 2026) put the elif between head.load_state_dict and
the laboratory restore of e9aef4b8 (7 Oct).

**When it fails.** Any run with validation and no refit: the best epoch's encoder and head are paired with the last
epoch's laboratory readout and propensity. That covers every laboratory-readout run (the refit is not implemented
there, so evaluate_laboratory_labels at 2909 scores the test with the last epoch's readout), and any
--no-refit-on-validation run under the positive_unlabelled likelihood (results.json label_likelihood.propensity and
description_length_record at 3036-3040 use the last epoch's propensity).

**Verification.** run_main_model.py 2791-2801: the restores of best_laboratory_readout and best_label_propensity sit
under `elif entmax_is_annealing(arguments) and len(validation_indices):`. That branch is reached only when
state['best_encoder'] is None, and both values are set only alongside best_encoder (2761-2767), so the restores can
never run. At 4d2f723d^ both restores were under `if state['best_encoder'] is not None:`. Commit 4d2f723d (the entmax
replay, authored 21 Oct and committed 27 Oct 2026) put the elif above them, so this is a regression. Laboratory runs
cannot refit (2481), so evaluate_laboratory_labels (2909) always scores the last epoch's readout. I reran
review_runner_snippets/best_state_restore.py in a scratch clone at 7d0003c: best epoch 0, slope kept at the best epoch
0.0017378, slope in results.json label_likelihood.propensity -0.0013573 (the last epoch's). description_length is
computed at the last epoch's slope too.

**Proposed fix.** Move the two restores (the laboratory_readout and label_likelihood.propensity load_state_dict lines)
back under `if state["best_encoder"] is not None:`, after apply_entmax_schedule. This leaves the elif with only its
warning. It changes what runs write (results.json propensity, description_length, laboratory results), so it is for
the owner.

## 12. Medium: experiments/run_main_model.py:1922 (wave 6, the runner, F2)

**What is wrong.** The trainer's default and the registered v4 flag lists do not draw the early-stopping validation
set by the registered validation_fold_rule. configs/registered_rules.json registers 'seed % num_validation_folds'
(seeds 0-4 on folds 0-4 of one partition). Yet --validation-draw defaults to fold0 (fold 0 of a partition seeded by
seed + 1000, line 1689), and V4_SHARED_MODEL (run_main_model_batch.py 81-89) passes no --validation-draw. Only
CONFIRMATORY_VALIDATION_V2 (batch line 57) passes rotated_stratified. The early_stopping_validation docstring
(1664-1666) itself calls rotated_stratified the draw 'of the registered validation_fold_rule'.

**When it fails.** V4_LINEAR_RESPONSE_MODEL, V4_MESSAGE_PASSING_MODEL and the v4 soft-prior and edge-prior arms built
on them, and any run at the trainer defaults, validate on fold 0 of a seed-dependent partition. The seeds' validation
sets then overlap instead of being five disjoint folds.
tests/test_registration_matches_the_code.py::test_the_validation_fold_rotates_with_the_seed passes because it only
greps the source for 'arguments.seed % num_validation_folds', which appears only on the rotated_stratified path (line
1721).

**Verification.** --validation-draw defaults to fold0 (1922), and V4_SHARED_MODEL (run_main_model_batch.py 81-89)
passes no --validation-draw. So V4_LINEAR_RESPONSE_MODEL, V4_MESSAGE_PASSING_MODEL and the trainer defaults all parse
to fold0, while confirmatory_v2 parses to rotated_stratified (snippet rerun). docs/confirmatory_runbook.md 34-36 says
'The registered model is the v4 flags of experiments/run_main_model_batch.py'. configs/registered_rules.json
validation_fold_rule is 'seed % num_validation_folds' ('seeds 0 to 4 use folds 0 to 4'), and only
rotated_stratified_validation computes that (1721). The fold0 path takes fold 0 of a partition seeded by seed + 1000
(1689-1690). Over seeds 0-4 on 70 singleton groups, fold0's validation sets share 15 perturbations and
rotated_stratified's share none. Preregistration item 23 says 'Every registered choice that is built is now the
default', but the rotated draw is registered, built, and not the default. I found no decision row ruling fold0 for v4.
The registration test only greps for the string. The registered flag list plainly contradicts a registered rule; it is
still left for the owner because the fix changes every v4 run's validation set. Side note: the --validation-draw help
calls fold0 'the same set for every seed'. That holds only where group sizes are distinct, because
assign_grouped_folds shuffles ties with its seed.

**Proposed fix.** Add "--validation-draw", "rotated_stratified" to V4_SHARED_MODEL and make rotated_stratified the
parser default (tests/test_registered_defaults.py holds the two equal). Also update the early_stopping_validation
docstring ('(the parser's default)') and the --validation-draw help. It changes every v4 run's validation set, so it
is for the owner.

## 13. Medium: experiments/run_main_model.py:469 (wave 6, the runner, F3)

**What is wrong.** VALUES_BEFORE_THE_V4_DEFAULTS has no entry for module_support_minimum_reach. The argument was added
on 22 Nov 2026 (6b063f7, default 0) and its default changed to None on 24 Nov (2cf88f0). The comment at 463-468 says a
rebuild takes 'the value below for any argument its results.json does not record, because the argument did not exist
yet'. Without an entry, experiments/evaluate_on_rewired_graph.stored_arguments (line 73) leaves it None, and
resolve_registered_defaults (512-516) sets 2 for a linear-response noisy-OR run.

**When it fails.** Rebuilding a linear-response noisy-OR run recorded before 22 Nov 2026 (its results.json has no
module_support_minimum_reach). build_models registers the reach mask buffer, the old checkpoint has none, and loading
fails. Under a non-strict load the run would instead be rebuilt at a reach rule it was never trained under.

**Verification.** VALUES_BEFORE_THE_V4_DEFAULTS (470-479) has no module_support_minimum_reach. Its own comment
(463-469) says a rebuild takes 'the value below for any argument its results.json does not record, because the
argument did not exist yet'. The argument was added at 0 on 22 Nov 2026 (6b063f7), and its default became None on 24
Nov (2cf88f0). resolve_registered_defaults (512-516) turns None into 2 for a linear-response noisy-OR run. I reran the
review snippet in the clone: a toy LR run trained at reach 0, with the key deleted from results.json, gets None from
evaluate_on_rewired_graph.stored_arguments. trained_models then raises 'Missing key(s) in state_dict:
"support_gate.reach_excluded_node_mask"'.

**Proposed fix.** Add "module_support_minimum_reach": 0 to VALUES_BEFORE_THE_V4_DEFAULTS. The registered value 2 is
untouched, and test_registered_defaults line 79 only requires the key to be a parser argument. It changes what
experiments/evaluate_on_rewired_graph.py computes for such a run (a rebuild instead of a crash). That only restores
the documented contract, but per the brief it is listed for the owner.

## 14. Medium: experiments/run_baselines.py:310 (wave 6, the confirmatory scorer and baselines, F2-pathway-holdouts-on-split-graph)

**What is wrong.** On a graph that splits genes from proteins (the v2 family's graph,
graph_full_neuronal_split_binders), the pathway hold-outs go wrong in opposite directions. The curated-module hold-out
takes only gene perturbations, because module nodes are GENE:{symbol} and drugs seed PROTEIN: nodes. The subsystem
hold-out takes only drugs, because catalyzed_by runs from protein to reaction, so primary_subsystem_by_gene_node
returns protein nodes and gene perturbations never match. This contradicts the docstring ("every perturbation that
writes onto a gene of the pathway (the gene itself, or a drug targeting it)"), perturbations_anchored_in_module ("a
module gene, or a drug targeting one") and primary_subsystem_by_gene_node ("Gene node index -> ..."). The subsystem
split is the registered secondary reading (preregistration line 159).

**When it fails.** A split graph with GENE:A -encodes-> PROTEIN:A -catalyzed_by-> a reaction in "Tryptophan
metabolism", a knockout of A and a drug acting on A. The curated module {A} holds out the gene but not the drug, and
the subsystem holds out the drug but not the gene. A drug and the knockout of its target can therefore sit on opposite
sides of a pathway hold-out, and the subsystem reading tests drugs only, the opposite of what preregistration line 159
says it tests.

**Verification.** On a split graph, split_graph in graph/gene_protein_split.py reroutes every edge end at a gene,
except the target end of regulates_transcription_of, onto its protein. So catalyzed_by runs PROTEIN -> REACTION.
run_baselines.main loads with drug_entry 'targets'. experiment_data.py lines 573-576 then seed a drug part on its
targets' PROTEIN: nodes through drug_seeds_on_proteins, and a knockout on its GENE: node. pathway_wise_test_masks
(run_baselines.py line 310) builds module nodes from GENE:{symbol}. primary_subsystem_by_gene_node keys on the
catalyzed_by source, which is the protein. My own check (verify_scoring_snippets/check_f2_through_split_graph.py) ran
a merged two-gene graph through the real protein_node_assignment, split_graph and drug_seeds_on_proteins, then called
run_baselines' two builders. On the split graph the curated module {A} gave [[True, False]] (knockout only) and the
subsystem gave [[False, True]] (drug only). On the merged graph both gave [[True, True]], which is what the docstrings
describe. This contradicts the module docstring ('the gene itself, or a drug targeting it'), the docstrings of
perturbations_anchored_in_module and primary_subsystem_by_gene_node, and docs/preregistration.md line 159, which says
the subsystem split 'cannot test drugs'. The v2 development baselines run on graph_full_neuronal_split_binders
(docs/confirmatory_runbook.md lines 113-121). run_main_model --holdout-module and --holdout-subsystem (lines
1777-1789) and score_by_pathway_split.pathway_of share the helpers. No decision row covers this. One small correction
to the finding: a gene with no reviewed UniProt entry keeps its edges on the gene node, so 'never' should read 'almost
always'. That does not change the verdict.

**Proposed fix.** Widen the held-out node set across the encodes relation before matching seeds. In
pathway_wise_test_masks and run_main_model's --holdout-module branch, add each module gene's encodes partners (its
PROTEIN: nodes). In subsystem_test_masks and the --holdout-subsystem branch, add each primary-subsystem protein's
encoding GENE: nodes. Give score_by_pathway_split.pathway_of the same hop. This is the same hop
perturbation_degrees_with_encoded_proteins makes. It changes what run_baselines, run_main_model's hold-out runs and
score_by_pathway_split write, so the owner decides.

## 15. Low: mechanistic_pathway_learning/evaluation/target_held_out_split.py:107 (wave 5, splits, leakage and scoring (recent code), F4)

**What is wrong.** Known, already recorded as M2 (and M1) in docs/drafts/held_out_draw_methods_2026-11-28.md; included
as confirmation. The gene side of two_sided_held_out_perturbations is fold 0 of assign_grouped_folds, cut over all
perturbations. assign_grouped_folds sorts groups largest first (the seed only orders groups of equal size) and min()
gives fold 0 the first group. So when one group exceeds a seventh of all perturbations, the gene side is that one
group under every seed, at whatever share of the genes it holds, not 'each side at its own registered fraction' as the
docstring and item 25 say. Second, on a graph where a gene's own node is a drug target, held_out_perturbations pulls
that gene in while its leakage-group mates stay in training. That contradicts the docstring's 'no leakage group of the
grouping the caller loaded is split within that side'.

**When it fails.** experiments/draw_held_out_set.py's first-passing-seed rule and the calibration pseudo-draws can
vary only the drug side, so every pseudo-draw holds out the gene block the real draw will hold out. Second case: on a
merged graph (or on a split graph once M1 passes the gene map), a held-out target's gene is held out while a gene of
its disease cluster trains.

**Verification.** Part 1. assign_grouped_folds (perturbation_wise_and_pathway_wise_splits.py:39-47) shuffles the
groups with the seed, then sorts them largest first with a stable sort, and places each in min() over fold sizes,
which picks the lowest index on a tie. The largest group therefore always goes to fold 0. Once it holds at least a
seventh of all perturbations (genes and drugs together), fold 0 is never again the smallest fold and takes nothing
else. My script (verify_evaluation/f4_two_sided_gene_side.py) calls two_sided_held_out_perturbations on 84
perturbations (70 genes, 14 drugs). A 15-member or 12-member group gives one gene side over 20 seeds, exactly that
group, where one seventh of the genes is 10. An 11-member group gives 15 distinct gene sides.
experiments/draw_held_out_set.py:135 draws through this function. Part 2. On a merged-graph shape, where a gene's own
node is a drug target, 33 of 200 seeds hold out that gene through held_out_perturbations while its leakage-group mate
trains. This contradicts the docstring's 'no leakage group ... is split within that side'. It needs the gene's cluster
not to be the largest group, since the largest always lands in fold 0. The registered split graph does not reach it,
because two_sided_held_out_perturbations passes no gene map. Already recorded in
docs/drafts/held_out_draw_methods_2026-11-28.md, lines 28-31 and row M2 (line 109), with the gene-map side as channel
2 and M1. As history only, on graph_full_neuronal_split_binders_drugs_v4_enzymes (14 Oct 2026):
docs/generated/leakage_only_adversary.json records 170 held-out genes in all 20 pseudo-draws.

**Proposed fix.** This one is for the owner, not done. Part 1's fix is M2 of the 28 November draft: draw the gene side
as a seeded prefix of whole groups nearest one seventh of the genes, with a stated rule for a group larger than a
seventh. It changes what draw_held_out_set.py and the adversary measurement write (the held-out set; no lockbox has
been drawn yet) and needs the owner's ruling. The draft already recommends it. Part 2's minimal engineering fix is a
docstring correction in two_sided_held_out_perturbations: on a graph where a gene's own node is a drug target, the
gene held out with its target is not grouped, so its group can be split. The behavioural fix is M1, also the owner's.

## 16. Low: mechanistic_pathway_learning/evaluation/experiment_data.py:579 (wave 6, data loading and labels, F9)

**What is wrong.** On a split graph the loader maps only parts of kind drug onto protein nodes. A neomorphic allele is
a perturbation of type gene, so under drug_entry 'targets' (which drops the allele node) HTT|CAG_repeat_expansion is
seeded on the gene nodes of CREBBP, TP53 and REST. Its curated mechanisms are target_kind protein
(configs/neomorphic_alleles.csv), and under drug_entry 'nodes' its allele node's edges go to those genes' protein
nodes (drug_entry_nodes.py line 401). The two arms of the drug-node ablation therefore seed this perturbation on
different nodes. That contradicts the docstring's claim that the targets arm gives the source graph's inputs.

**When it fails.** The baselines load with the default drug_entry 'targets', while run_main_model defaults to 'nodes'
on an entry-node graph. As a result the baselines and the targets ablation arm seed the HTT neomorph on GENE:CREBBP,
while the tested model acts on PROTEIN:CREBBP.

**Verification.** Reran f9 on a split graph with drug_entry 'targets': HTT|CAG_repeat_expansion is seeded on
[GENE:CREBBP], while a drug with the same evidence nodes is seeded on [PROTEIN:CREBBP]. assign_alleles seeds a
neomorph on GENE:<target> for every curated edge. read_parts gives a single perturbation the part_kind of its
perturbation_type ('gene'), and line 579 moves only drug parts to protein nodes. Under 'nodes', add_allele_entry_nodes
(line 401) sends the allele's protein-kind edges (CREBBP, TP53 and REST in configs/neomorphic_alleles.csv) to the
protein nodes, matching decision 9.54's 'what the mutant protein does'. So the two arms of the drug-entry ablation
seed this perturbation on different targets, not only through the entry node, and so do the baselines (default
'targets') against the tested model ('nodes' on the split v5 entry-node graph). That contradicts the docstring's
account of the targets arm. Not measured on v5, because the table and graph are not in the checkout.

**Proposed fix.** Under drug_entry 'targets' on a graph with an entry table, read the entry rows before the entry
nodes are dropped. Seed a gene-type perturbation that has entry rows (an allele) on those rows' target_node_id, with
their sign and magnitude. On a split graph without an entry table, take each target's kind from
configs/neomorphic_alleles.csv and map protein-kind targets through protein_of_gene. This changes the seeds the
baselines and the targets arm read, and so what those runs write, so it is for the owner.

## 17. Low: mechanistic_pathway_learning/evaluation/experiment_data.py:317 (wave 6, data loading and labels, F3)

**What is wrong.** merge_drugs_with_their_targets maps each node to a single gene perturbation: the last one in sorted
id order whose first seed is that node. HTT|CAG_repeat_expansion has type gene and its first seed is CREBBP's gene
node, and it sorts after 'CREBBP'. A drug on CREBBP is therefore joined to cluster:HTT and not to CREBBP's own loss of
function. This contradicts the docstring ('drug - each gene perturbation whose node it targets').

**When it fails.** Any drug or combination part acting on CREBBP is held out apart from CREBBP's loss of function
under the registered grouping, which is the leakage the function exists to prevent. On release v0.4 (history, checked
2026-11-28), CREBBP and TP53 are gene perturbations and no drug targets either, so the bug is latent.

**Verification.** Reran f3, and reproduced it through load_experiment_data with group_by disease_cluster_and_targets
(verify_data_labels_snippets/v_f3_through_the_loader.py). With sorted ids and group_seeds, a drug on GENE:CREBBP gets
cluster:HTT while CREBBP's loss of function stays cluster:CREBBP. gene_perturbation_of_node (line 317) keeps one gene
perturbation per node, the last in sorted order whose first seed is that node. The neomorph is type gene, its first
seed is GENE:CREBBP (row 1 of configs/neomorphic_alleles.csv), and 'HTT|CAG_repeat_expansion' sorts after 'CREBBP', so
it replaces CREBBP. This contradicts the docstring ('drug - each gene perturbation whose node it targets') and the
leakage the function exists to close. Whether any v5 drug targets CREBBP cannot be measured here; the reviewer's v0.4
check is history.

**Proposed fix.** Make gene_perturbation_of_node a map from node to the list of gene perturbations whose first seed is
that node, and join the drug (and a combination's part) to each one. This can change the components of the registered
grouping, and with them the folds and the lockbox, so it is for the owner. Whether a drug on a neomorph's other
targets (TP53, REST) should join the neomorph too is a separate question for the owner and is not part of this fix.

## 18. Low: mechanistic_pathway_learning/evidence/symptom_constructs.py:448 (wave 6, data loading and labels, F5)

**What is wrong.** fine_impc_rows breaks a tie in MP-name stem overlap by row order, using a strict '>'. assign_term
in the same module treats a tie as no match and sends the term to the namesake. Fixing it changes the committed
configs/impc_symptom_crosswalk_fine.csv, so it is for the owner.

**When it fails.** Parkinsonism's coarse mouse proxy (MP:0000745;MP:0001406, 'tremors;abnormal gait', validity weak)
overlaps resting_tremor and pill_rolling_tremor by one stem each. The committed fine crosswalk (line 19) gives it to
resting_tremor, the first in row order. Listing the pill-rolling root first gives it to pill_rolling_tremor, where the
namesake rule would give parkinsonism. The IMPC soft priors land on whichever construct the order picks.

**Verification.** Reran f5: on the committed tables the parkinsonism proxy goes to resting_tremor, and listing the
pill-rolling root first sends it to pill_rolling_tremor. fine_impc_rows uses a strict '>' (lines 446-449), so a tie
keeps the first construct. assign_term in the same module marks a tie and falls back to the namesake. The stated rule
(docs/generated/fine_symptom_constructs.md line 122: 'else to the one its MP term names match, else to the namesake')
names no row-order tie-break. verify_data_labels_snippets/v_f5_every_tie.py shows exactly one tie on the committed
crosswalks: parkinsonism induces, 'tremors;abnormal gait', validity weak, one stem with both resting_tremor and
pill_rolling_tremor. It is committed at configs/impc_symptom_crosswalk_fine.csv line 19.

**Proposed fix.** In fine_impc_rows, track a tie as assign_term does and fall back to the namesake (parkinsonism), or
refuse a tie so that a row in configs/fine_construct_term_overrides.csv must settle it. Either changes the committed
configs/impc_symptom_crosswalk_fine.csv (rows 17-22 and their notes) and the impc_v5 reports, and which fine construct
a weak tremor proxy belongs to is a physiology question, so it is for the owner.

## 19. Low: mechanistic_pathway_learning/evidence/mgi_mouse_phenotypes.py:178 (wave 6, the evidence loaders, F3)

**Fixed on 27 December 2026.** The walk moved to `evidence/mp_ontology.py` when decision 9.93's "Apply it" gave the
descendant rule to IMPC, and the fix went in there: a row now contributes each term it reaches once, recording a term
reached both as itself and through an ancestor as itself. `tests/test_impc_knockout_phenotypes.py` holds the
regression. The counts below were measured before the fix and are history; the over-count they describe is gone for
MGI-literature, RGD-rat and IMPC alike, and the next rebuild will write fewer rows than the tables built before that
date. The file and line in this heading are where the code was when the finding was written.

**What is wrong.** crosswalk_term_map appends one (row, crosswalk_term) entry per crosswalk term that reaches a term.
The anxiety rows list MP:0001363 together with its descendant MP:0002797 (increased thigmotaxis), and MP:0001364
together with MP:0020870 (decreased thigmotaxis). So each thigmotaxis annotation is written twice under one report_id
by MGI, and by RGD through the same function. clinical_trial_outcomes.build_reports (line 276) also gives two outcome
measures of one study on one scale with one verdict the same id. All of this breaks the report_id uniqueness that
docs/evidence_reports_spec.md decision 7 pins.

**When it fails.** On the pinned files, with all human genes on the graph: MGI-literature has 2,075 rows over 1,999
ids (for example, 'MGI-literature|APP|MP:0002797|anxiety|induces|MGI:2177008|8001115' appears twice). MGI-screen has
60 rows over 57 ids, and RGD-rat 121 over 118 ids. A synthetic study with HAM-D measured at week 4 and week 8 gives
two rows, both 'ClinicalTrials-outcomes|CID1|NCT00000001|HAM-D|depressed_mood|relieves|1'. counts['calls'] and the
generated summaries over-count. Downstream impact is limited: soft_priors.record_key dedupes by PMID or source record,
and evidence_reliability_model reduces reports per source_record_id.

**Verification.** crosswalk_term_map (mgi_mouse_phenotypes.py:172-178) appends (row, crosswalk_term) once per
crosswalk term that reaches a term. The anxiety rows list MP:0001363 with its descendant MP:0002797, and MP:0001364
with MP:0020870. The report_id at line 368 omits crosswalk_term. I read the reviewer's snippets, then ran them on the
pinned files with every human gene on the graph. MGI-literature gives 2,075 rows over 1,999 ids (for example
MGI-literature|APP|MP:0002797|anxiety|induces|MGI:2177008|8001115). MGI-screen gives 60 over 57 and RGD-rat 121 over
118, all duplicates thigmotaxis terms. ZFIN-mutant gives 260 over 229, FlyBase-classical 381 over 376 and FlyBase-RNAi
69 over 62; these are distinct file rows sharing one id. The two rows of an MGI pair differ only in model_description.
clinical_trial_outcomes defines a report as 'One outcome measure of one placebo-controlled study', but its id at line
276 has no measure index: a synthetic two-measure study gives two rows with the same id. Spec decision 7 states the id
form 'for every source', but test_report_ids_are_unique_and_deterministic covers only HPO and SIDER, so nothing fails.
experiments/build_mouse_source_reports.py writes the rows without removing duplicates. Downstream impact is limited,
because soft_priors.record_key keys by PMID or source record. counts['calls'] and the summaries over-count.

**Proposed fix.** For the owner, since it changes the MGI, RGD, ZFIN, FlyBase and trial-outcome tables and their
counts. In crosswalk_term_map, keep one entry per (term, crosswalk row), for example the nearest crosswalk term (the
term itself when it is listed). Add the outcome measure's position to the ClinicalTrials-outcomes report_id. Where
file rows legitimately share an id (ZFIN stage ranges, FlyBase), add the distinguishing field or an ordinal. Extend
the uniqueness test to every builder.

## 20. Low: mechanistic_pathway_learning/models/noisy_or_pathway_module_model.py:290 (wave 6, the models, F4)

**What is wrong.** description_length_penalty counts the expected nonzero links of every relation type:
`torch.sigmoid(self.module_symptom_link_logit).sum()` runs over num_relation_types, which is 2 by default and not
overridden at run_main_model.py:855. Every fit reads relation_index=0 only (run_main_model.py:904, 1042, 1838, 2648).
So the model cost of an MDL candidate includes K x S 'relieves' links that never touch a prediction.

**When it fails.** The relation-1 logits get no data gradient, only the 1e-6 penalty gradient that Adam normalises, so
their summed probability depends on how many steps ran before early stopping. Adam toy at K 16, S 39 and lr 0.02 (the
link learning rate): 8.97 nats after 100 steps, 1.64 after 500, 0.28 after 2,000. description_length_record
(run_main_model.py:2263) adds this to model_cost_nats. Candidates with different K, or different stopping epochs, are
therefore compared with a term that grows with K and comes from parameters no prediction reads. The term is small
against the data cost.

**Verification.** noisy_or_pathway_module_model.py creates module_symptom_link_logit as (num_relation_types, K, S) at
lines 210-212. num_relation_types defaults to 2 (line 174), relation 1 being 'relieves' (docstring lines 21-22), and
run_main_model.py 855-865 does not override it. Line 290 sums sigmoid over every relation. The trainer reads
relation_index=0 only (904, 1042, 1838, 2648), and a grep of experiments/ and mechanistic_pathway_learning/ finds no
training or scoring code that reads relation 1. description_length_record (2263) writes the penalty as
model_cost_nats, and the loss adds it at 1e-6 (2657). I reproduced this on the real head
(verify_models_snippets/f4_relieves_links_cost.py): a data loss through relation 0, the 1e-6 penalty, and links at lr
0.02 with no weight decay, as optimizer_parameter_groups sets them. At K 16 and S 39 the relieves term is 8.965 nats
after 100 steps, 1.642 after 500 and 0.282 after 2,000, exactly the reviewer's numbers; at K 8 it is half that. Moving
every relieves logit by 5 changes no prediction (0.0 in eval mode; my first run showed a change only because the
hard-concrete gates sample in training mode). So the model cost of a candidate K carries a term that grows with K and
shrinks with the steps run, from parameters no prediction reads. No registration or decision row says the cost
includes unused relations. The term is small against the data cost.

**Proposed fix.** For the owner, not made. It changes model_cost_nats and total_nats in the run record's
description_length entry. Predictions do not change: the term is separable in the loss and AdamW is element-wise, so
dropping it moves only the relieves logits. No registered value changes. The fix: in description_length_penalty, count
the fitted relation's links only, `torch.sigmoid(self.module_symptom_link_logit[0]).sum()`, or take a relation_index
argument that defaults to 0 as forward does, and say so in its docstring.

## 21. Low: experiments/run_main_model.py:2984 (wave 6, the runner, F4)

**What is wrong.** results.json's propagation_reached_the_cap reads propagation_steps_taken and max_propagation_steps,
which are the linear-response encoder's attribute names. The message-passing encoder has fixed_point_tolerance,
rounds_taken and max_message_passing_rounds (relational_message_passing_encoder.py 248-250). So for it the test is
getattr(...,0) >= getattr(...,0), that is 0 >= 0, which is True.

**When it fails.** Every message-passing run with a fixed-point tolerance (the trainer defaults: shared_low_rank with
tolerance 1e-3) records propagation_reached_the_cap: true, however few rounds it took. That contradicts the
--max-propagation-steps help ('a run that reaches it has not settled and the run record says so'). Nothing in the
repository reads the key today.

**Verification.** 2984-2985 compare getattr(encoder,'propagation_steps_taken',0) >=
getattr(encoder,'max_propagation_steps',0). Those are the linear-response encoder's attribute names
(linear_response_encoder.py 719-720). The message-passing encoder holds rounds_taken and max_message_passing_rounds
(relational_message_passing_encoder.py 248-250), so for it the test is 0 >= 0 whenever fixed_point_tolerance is set.
V4_MESSAGE_PASSING_MODEL parses to shared_low_rank, tolerance 0.001 and cap 60, so every registered message-passing
run takes this path. I reran the snippet: 7 rounds taken against a cap of 60, and propagation_reached_the_cap is True.
That contradicts the --max-propagation-steps help (1989-1990). git grep finds no reader of the key.

**Proposed fix.** Compute the flag per encoder: steps = getattr(encoder,'propagation_steps_taken',
getattr(encoder,'rounds_taken',0)), cap = getattr(encoder,'max_propagation_steps',
getattr(encoder,'max_message_passing_rounds',0)), flag = tolerance is not None and steps >= cap. It changes one field
of results.json, so it is listed for the owner.

## 22. Low: experiments/run_main_model.py:1815 (wave 6, the runner, F6)

**What is wrong.** After the grouped early-stopping draw, never-scored (receptor_activation) rows in the validation
set are moved into training (1815-1819). Such a row carries its gene's leakage group (activation_perturbation_rows in
evidence/load_open_targets_statements.py), so the group ends up on both sides of the validation split. That
contradicts early_stopping_validation's docstring ('no leakage group is on both sides') and the rationale of
withhold_never_scored_rows, which drops such rows for the test split precisely because of this leak (item 12c).

**When it fails.** On a table with receptor_activation rows, a gene's knockout sits in the early-stopping validation
set while its activation row is trained. The model is shown the node perturbed, which biases the epoch selection.

**Verification.** split_indices (1806-1819) moves never-scored rows out of the drawn validation set into training
without checking their leakage group. A gene's knockout can therefore stay in validation while its activation row,
which shares the group (activation_perturbation_rows: 'given the leakage group of that gene'), is trained. That
contradicts early_stopping_validation's 'no leakage group is on both sides' and the rationale that
withhold_never_scored_rows and preregistration 12c give for dropping such rows. I reran the snippet on synthetic data:
4 groups straddle the split under fold0 and 3 under rotated_stratified. It is latent today: git grep finds no builder
calling activation_perturbation_rows (only its definition and a test), and decision 8.5 joins activation statements to
the gain-of-function allele, so no current table holds a receptor_activation row. data/processed is absent, so this is
not measured on real data.

**Proposed fix.** In split_indices, a never-scored row moved out of validation whose group keeps a member in
validation should be dropped (neither validated nor trained) instead of moved into train_pool, as
withhold_never_scored_rows does for the test set. Update the comment at 1811-1813. It changes what a run trains when
such rows exist, so it is for the owner.

## 23. Low: experiments/run_main_model.py:2816 (wave 6, the runner, F7)

**What is wrong.** The refit trains on `weights` computed once with fit_indices=train_indices (line 2585):
fit_targets(refit_indices) reuses them. With --equal-drug-shares, equal_drug_loss_shares scales every drug to the mean
count over fit_indices drugs (soft_constraint_losses.py 31-68), so the refit's drug shares target the training rows'
mean, not the refit rows'. The same refit computes its start optimum (initialise_rates_at_weighted_optimum, 2828) and
its soft-prior row scale (2623) over refit_indices, so the three disagree.

**When it fails.** A v4 run (equal drug shares and refit both on) whose validation drugs have more labelled pairs than
the training drugs refits with drug weights that are not equal over the rows it fits. The start optimum is computed
for different weights than the loss then uses.

**Verification.** `weights` is computed once over train_indices (2585). fit_targets passes that outer tensor in every
phase, so the refit (2816) trains with equal_drug_loss_shares scaled to the training drugs' mean count. The same
refit's start optimum (weighted_constant_optimum via initialise_rates_at_weighted_optimum at 2828, whose docstring
says 'with the loss's weights') and its soft-prior row scale (2623-2624) recompute loss_pair_weights over
refit_indices. Snippet: 1.0 positive weight per drug as trained, against 1.75 for the refit rows' mean. One correction
to the finding: every drug still gets one equal count, so the shares stay equal among drugs. What breaks is the drugs'
total weight against the genes and the drugs' positive-to-negative balance, which follow the training rows. The start
optimum is also computed for weights the refit loss does not use.

**Proposed fix.** Just before `fitted, soft_priors_applied_in_refit = fit_targets(refit_indices, "refit")`, recompute
`weights = torch.as_tensor(loss_pair_weights(data, label_mask, arguments, refit_indices,
frequency_targets=arguments.positive_target_from_frequency), dtype=torch.float32)`. The closure reads the name at call
time. It changes what a v4 run's refit trains, so it is for the owner.

## 24. Low: experiments/run_main_model.py:2414 (wave 6, the runner, F8)

**What is wrong.** Under the weighted loss, --permute-labels moves data.evidenced_negative and the PU copy
placebo_weights_of_the_rows, but loss_pair_weights (1236-1242) reads data.placebo_negative_weight_matrix unpermuted.
The comment at 2414 says so ('the weighted loss reads the matrix as it always has'). That contradicts the
--permute-labels help ('outcomes with their pair weights ... permuted') and the comment at 2400 ('rows move whole, so
a pair keeps its weight').

**When it fails.** A permuted-label negative control under --label-likelihood weighted with a per-pair placebo weights
file: each moved evidenced negative takes the per-pair weight of whatever row was originally at its position, or falls
back to the scalar --placebo-negative-weight, instead of its own. The null distribution is then built on different
weights than the real run.

**Verification.** The --permute-labels block (2399-2423) moves data.evidenced_negative and the likelihood's copy
placebo_weights_of_the_rows. It does not move data.placebo_negative_weight_matrix, which the weighted loss reads
(1239-1242). git show 2fe094a2 shows the comment at 2414 ('the weighted loss reads the matrix as it always has')
records unchanged behaviour, not a ruling. It contradicts the comment at 2400 ('rows move whole, so a pair keeps its
weight'), the help at 1880 ('outcomes with their pair weights') and preregistration line 180 ('rows move whole with
their weights'). Snippet: the two exchanged evidenced negatives get 0.5 instead of their own 0.9 and 0.05. No current
configuration combines the weighted loss, a placebo weights file and --permute-labels, hence low severity.

**Proposed fix.** Inside the permute block, add `if getattr(data, 'placebo_negative_weight_matrix', None) is not None:
data.placebo_negative_weight_matrix = data.placebo_negative_weight_matrix[source_row]` (and take
placebo_weights_of_the_rows from it afterwards). Update the 2414 comment. It changes what a permuted-label control
trains, so it is for the owner.

## 25. Low: experiments/run_main_model.py:1766 (wave 6, the runner, F10)

**What is wrong.** In the time split, test_mask is every row (1767), but early_stopping_validation takes the
validation rows out of train_pool (1771-1772). With the default --validation-fraction 0.15, those rows are scored at
the pair level without ever having been trained on, against the --time-split-cutoff help ('train on pairs dated on or
before this day across all perturbations'). The branch also returns before withhold_never_scored_rows, so
receptor_activation rows stay in the time split's test set (item 12c keeps them out of every test set).

**When it fails.** --time-split-cutoff at the default validation fraction scores about 15% of the perturbations (whose
pre-cutoff positives were never trained) together with the rest. Any never-scored row is also scored.

**Verification.** In the time split, split_indices (1764-1772) returns every row as the test set. At the default
--validation-fraction 0.15 it also takes early_stopping_validation's rows out of train_pool. Those perturbations are
then scored at the pair level (2913-2930) although none of their pre-cutoff positives was trained, which contradicts
the help at 1902 ('train on pairs dated on or before this day across all perturbations'). The branch also returns
before withhold_never_scored_rows (1804), so a receptor_activation row would sit in this test set, against 12c. That
half is latent, as in F6. Snippet: 10 of 70 rows are validated and scored untrained, and 10 activation rows are in the
test set. docs/preregistration.md says 'No time split is registered or held open', hence low severity.

**Proposed fix.** In the time-split branch, apply withhold_never_scored_rows and score only the trained rows (test
indices = train_pool after the validation draw). Alternatively, refuse --validation-fraction > 0 together with
--time-split-cutoff. Either changes what such a run writes, so it is for the owner.

## 26. Low: experiments/run_baselines.py:222 (wave 6, the confirmatory scorer and baselines, F3-overlapping-holdouts-overwrite)

**What is wrong.** run_split pools hold-out predictions with predictions[test] = fit() and fold_of_row[test] =
fold_index. A perturbation in two pathway hold-outs therefore keeps only the later fit's prediction and fold, while
the hold-out table counts it in both. The docstring says "Predictions are pooled over the held-out sets".

**When it fails.** MAOA and DDC each sit in two curated modules (docs/curated_pathway_modules.csv), and a drug whose
targets fall in two subsystems is anchored in both. Each gets two out-of-pathway predictions, and the pooled and
rank-within-hold-out metrics keep only the one from the hold-out processed last.

**Verification.** run_split (run_baselines.py lines 219-224) writes predictions[test] = fit() and fold_of_row[test] =
fold_index into arrays indexed by row. A row in two hold-outs therefore keeps the later fit's prediction and fold. The
per-fold entries are computed straight after each assignment and are correct. The pooled score() and the
rank-within-hold-out columns see only the last fit. The overlap exists in the data: docs/curated_pathway_modules.csv
has 16 modules, and DDC and MAOA are each in catecholamine and serotonin_melatonin. subsystem_holdout_masks also puts
a drug whose targets have two primary subsystems in both. Reran the reviewer's check_overlapping_holdouts.py: the
shared row keeps [0.5, 0.25] (module B's fit, where module A's was [0.25, 0.5]) and fold 1, giving 3 scored rows for 4
memberships. No document says how overlapping hold-outs are pooled, so this is not a registered design choice. The
effect is small: two genes and the drugs on them.

**Proposed fix.** Pool the pathway-wise splits per (hold-out, row) pair rather than per row. Collect each hold-out's
predictions, labels, label mask and hold-out index in lists, concatenate them, and score the concatenation.
Alternatively, if one prediction per row is wanted, choose and document which one rather than silently overwriting.
This changes run_baselines' pooled pathway-wise and subsystem-wise numbers, so the owner decides.

## 27. Low: experiments/score_confirmatory.py:398 (wave 6, the confirmatory scorer and baselines, F4-baseline-graph-unchecked)

**What is wrong.** The scorer refuses model runs whose graph, evidence, descriptor or cell-class hashes differ from
the scored files (lines 291-294). For the lockbox baselines it checks only perturbation_ids.json, the lockbox path and
permutation_source_rows.npy. run_baselines records no graph directory or hash in results.json, so a baseline set
fitted on another graph cannot be refused. docs/confirmatory_runbook.md lines 118-121 record that the baseline graph
is set by hand in the untracked job script.

**When it fails.** The baselines are run on graph_full_neuronal_split, without the 27 binder edges, while the tested
model trains on graph_full_neuronal_split_binders. Perturbation ids are the same. Unless a binder protein's
perturbations change degree stratum, the permutation rows are the same too. The random walk and TransE baselines from
the other graph are then scored as the best-baseline comparators without any refusal.

**Verification.** The code shows it plainly. From a baseline seed directory, score_confirmatory.main reads only
permutation_source_rows.npy (lines 386-389), perturbation_ids.json and results.json's lockbox path (lines 398-402),
and the prediction arrays. run_baselines' results dict (lines 493-504) records no graph directory or graph hash.
read_lockbox (experiment_data.py lines 258-283), which run_baselines calls, checks the grouping, the evidence hash and
the label-selection hash against configs/lockbox_v2.json. That file holds no graph hash, so evidence and labels are
guarded indirectly and the graph is not guarded at all. Model runs, by contrast, are refused on their graph hashes
(lines 409-411 and 427-428). I did not reproduce it with a run: the scorer has nothing recorded to compare, so a run
would only restate that. It is a missing guard, not a wrong number when the procedure recorded in
docs/confirmatory_runbook.md lines 113-121 is followed, where the graph is set by hand in the untracked job script.

**Proposed fix.** In run_baselines.main, add graph_files_sha256 (SHA-256 of the graph's nodes.parquet and
edges.parquet, as run_main_model records it) to results.json. In score_confirmatory.main, refuse a baseline seed
directory whose recorded graph_files_sha256 differs from graph_and_evidence_hashes['graph_files_sha256']. This changes
what run_baselines writes, so the owner decides.

## Other items the reviews left for the owner

- Diagrams 2d0e94ac-2bbc and 64d7b2e6-81e2 of the study sheet describe the deciding bootstrap as resampling leakage
  groups only. That is what the scorer does (finding on the H1 bootstrap above), but decision 9.38 and
  docs/preregistration.md near lines 801-803 have it resample the five seeds and the leakage groups together, so both
  diagrams are wrong as decided. Neither registry entry in configs/study_sheet_diagrams.json lists 9.38. Both were
  re-stamped on 28 November 2026 for the files their changes touched, with this gap recorded.
- Decision row 8.4 says the type-aware popularity pair is in BASELINE_NAMES 'behind --with-type-popularity', and
  docs/preregistration.md near line 685 says the flag is 'off by default'. Since e64f12c (decision 4.6) the pair runs
  by default and the scorer's default --baselines names it. The code's docstring and help text were corrected on 28
  November 2026 (b4c501d); the row and the registration are the owner's to reword.
- Decision row 9.49 says EVIDENCE_CLASS_RANK 'picks the primary class'. Since the label fixes of 28 November 2026
  (a27f04d, dac18e7) the primary class is the best class among a pair's positive reports, and open_targets is never
  chosen when a pair has any other report. The row is the owner's.
- score_confirmatory.read_model_run refuses a rewired run whose summary records an empty undirected_relations list as
  one that did not keep reciprocated relations symmetric, which run_main_model.py writes when the flag is given on a
  graph with no reciprocated relation. Proposed: test whether the key is present. Not made, because it changes which
  runs the scorer accepts.
- When H1 fails, each second-stage hypothesis is reported at level alpha divided by the number of second-stage
  hypotheses. No test or docstring pins this; whether it should be pinned or shown differently is the owner's (mutant
  SC19).
- No loader turns Phenopacket counts or meta-analysis participants into evidenced_negative_power, so every evidenced
  negative takes the placebo-weight file's value or --placebo-negative-weight (decisions 9.90 and 9.92 are open).
- A robots file that answers 401 or 403 is still read as no restriction by experiments/read_public_page.py, while the
  standard library reads it as disallow-all; changing it touches the ruling of 14 October 2026 on missing robots
  files.
