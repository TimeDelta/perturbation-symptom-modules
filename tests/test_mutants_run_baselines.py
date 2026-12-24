"""Tests added on 28 November 2026 to kill mutants of experiments/run_baselines.py (fit_and_predict and the six baselines
of amendment item 38 (b), run_split, and the lockbox handling of main) that tests/test_lockbox_and_controls.py and
tests/test_splits_and_equifinality.py let survive (hand-made mutation testing; the table of mutants, and which test
kills each, is in the working report of the session of 28 November 2026, which is outside the repository). Each test
checks what a docstring or comment in the script says, or fits the baseline class directly and compares. The last test
runs run_baselines.py --score-lockbox and then score_confirmatory.py on what it wrote, on the synthetic lockbox of
tests/test_mutants_score_confirmatory.py. Synthetic data only.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest

from mechanistic_pathway_learning.evaluation.negative_controls import degree_stratified_row_permutation
from mechanistic_pathway_learning.models.baselines.knowledge_graph_embedding_baseline import KnowledgeGraphEmbeddingBaseline
from mechanistic_pathway_learning.models.baselines.random_walk_with_restart_baseline import RandomWalkWithRestartBaseline, build_normalized_adjacency
from tests.test_mutants_score_confirmatory import DEVELOPMENT_IDS, GROUP_BY, LOCKBOX_IDS, SyntheticLockbox

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
import run_baselines  # noqa: E402
import score_confirmatory  # noqa: E402


def toy_data() -> SimpleNamespace:
    """Six perturbations on a six-node chain. The strata degree differs from the seed degree, as on a graph that splits
    genes from proteins, so a baseline reading the wrong one shows."""
    edge_source, edge_target = np.array([0, 1, 2, 3, 4]), np.array([1, 2, 3, 4, 5])
    return SimpleNamespace(
        perturbation_ids=[f"p{index}" for index in range(6)], perturbation_types=["drug", "drug", "gene", "gene", "drug", "gene"],
        perturbation_seeds=[np.array([index]) for index in range(6)], perturbation_target_seeds=None, perturbation_magnitudes=[np.array([1.0])] * 6,
        perturbation_degrees_for_strata=np.array([1.0, 2.0, 3.0, 4.0, 5.0, 6.0]), perturbation_degrees=np.array([9.0, 9.0, 9.0, 9.0, 9.0, 9.0]),
        node_ids=[f"n{index}" for index in range(6)], edge_source=np.concatenate([edge_source, edge_target]),
        edge_target=np.concatenate([edge_target, edge_source]), edge_relation=np.zeros(10, dtype=int), relation_types=["binds"])


OUTCOMES = np.array([[1, 0], [1, 1], [0, 0], [0, 1], [0, 0], [1, 0]], dtype=float)
TRAIN = np.array([True, True, True, True, False, False])
TEST = ~TRAIN


def test_popularity_predicts_the_labelled_training_base_rate_and_degree_popularity_scales_it_by_the_strata_degree() -> None:
    """fit_and_predict: "label_mask (a label selection) keeps set-aside pairs out of the popularity base rates"; the
    degree-scaled baselines read perturbation_degrees_for_strata (the registered degree), times log(1 + degree)."""
    data = toy_data()
    mask = np.ones_like(OUTCOMES, dtype=bool)
    mask[3, 1] = False  # the fatigue positive of gene p3, a training row, is set aside
    popularity = run_baselines.fit_and_predict(data, OUTCOMES, TRAIN, TEST, "popularity", 0.3, None, label_mask=mask)
    assert np.allclose(popularity, [[0.5, 1 / 3], [0.5, 1 / 3]])  # fatigue: one positive among the three labelled rows
    scaled = run_baselines.fit_and_predict(data, OUTCOMES, TRAIN, TEST, "degree_popularity", 0.3, None)
    assert np.allclose(scaled, np.array([[0.5, 0.5]]) * np.log1p([[5.0], [6.0]]))
    typed = run_baselines.fit_and_predict(data, OUTCOMES, TRAIN, TEST, "type_popularity", 0.3, None, label_mask=mask)
    assert np.allclose(typed, [[1.0, 0.5], [0.0, 0.0]])  # the test gene: training gene p2 has no fatigue and p3's is set aside


def test_the_random_walk_is_fitted_on_the_training_rows_with_the_restart_probability_given() -> None:
    data = toy_data()
    adjacency = build_normalized_adjacency(6, data.edge_source, data.edge_target, np.array([], dtype=int))
    predictions = run_baselines.fit_and_predict(data, OUTCOMES, TRAIN, TEST, "random_walk_with_restart", 0.6, adjacency)
    direct = RandomWalkWithRestartBaseline(restart_probability=0.6).fit(adjacency, data.perturbation_seeds[:4], OUTCOMES[:4]).predict(data.perturbation_seeds[4:])
    np.testing.assert_allclose(predictions, direct)
    assert not np.allclose(predictions, run_baselines.fit_and_predict(data, OUTCOMES, TRAIN, TEST, "random_walk_with_restart", 0.3, adjacency))


def test_transe_is_fitted_on_the_training_rows_and_seeded_by_random_seed() -> None:
    """fit_and_predict: "random_seed sets the TransE initialisation and negative sampling" (docs/preregistration.md:
    "The TransE baseline is now seeded by --seed")."""
    data = toy_data()
    seeded = run_baselines.fit_and_predict(data, OUTCOMES, TRAIN, TEST, run_baselines.KG_EMBEDDING_NAME, 0.3, None, random_seed=1)
    direct = KnowledgeGraphEmbeddingBaseline(**run_baselines.KG_EMBEDDING_SETTINGS, random_seed=1).fit(
        6, data.edge_source, data.edge_target, data.edge_relation, 1, data.perturbation_seeds[:4], OUTCOMES[:4]).predict(data.perturbation_seeds[4:])
    np.testing.assert_allclose(seeded, direct)
    assert not np.allclose(seeded, run_baselines.fit_and_predict(data, OUTCOMES, TRAIN, TEST, run_baselines.KG_EMBEDDING_NAME, 0.3, None, random_seed=0))


def test_an_unknown_baseline_is_refused() -> None:
    with pytest.raises(ValueError, match="no_such_baseline"):
        run_baselines.fit_and_predict(toy_data(), OUTCOMES, TRAIN, TEST, "no_such_baseline", 0.3, None)


def test_the_transe_settings_are_the_ones_the_design_states() -> None:
    """docs/experiment_design.md, baseline B2: "TransE ... 64 dimensions, 30 epochs". These settings are not in
    configs/registered_rules.json, so this is the one test that holds them to the text."""
    settings = run_baselines.KG_EMBEDDING_SETTINGS
    assert (settings["model_name"], settings["embedding_dim"], settings["num_epochs"]) == ("TransE", 64, 30)


def test_run_split_keeps_set_aside_pairs_out_of_the_fit_and_skips_a_hold_out_with_nothing_to_train_on() -> None:
    """run_split: "With a label mask, pairs set aside are not training positives (the fit sees them as unlabelled)";
    a hold-out whose complement is empty is not fitted."""
    data = toy_data()
    adjacency = build_normalized_adjacency(6, data.edge_source, data.edge_target, np.array([], dtype=int))
    mask = np.ones_like(OUTCOMES, dtype=bool)
    mask[1, 1] = False
    predictions, scored, _, _ = run_baselines.run_split(data, OUTCOMES, [TEST], "random_walk_with_restart", 0.3, adjacency, label_mask=mask)
    direct = RandomWalkWithRestartBaseline(restart_probability=0.3).fit(adjacency, data.perturbation_seeds[:4], (OUTCOMES * mask)[:4]).predict(data.perturbation_seeds[4:])
    np.testing.assert_allclose(predictions[TEST], direct)
    assert scored.tolist() == TEST.tolist()
    everything = np.ones(6, dtype=bool)
    predictions, scored, per_fold, fold_of_row = run_baselines.run_split(data, OUTCOMES, [everything], "popularity", 0.3, None)
    assert not scored.any() and per_fold == [] and (fold_of_row == -1).all() and (predictions == 0).all()


def test_macro_scores_leave_out_a_symptom_with_four_positives() -> None:
    """macro_scores: "symptoms with enough positives" - five, as in the scorer (MINIMUM_POSITIVES_TO_SCORE)."""
    outcomes = np.zeros((10, 2))
    outcomes[:5, 0] = 1.0
    outcomes[:4, 1] = 1.0
    predictions = np.tile(np.linspace(1.0, 0.0, 10)[:, None], (1, 2))
    predictions[:, 1] = predictions[::-1, 1]
    auprc, auroc = run_baselines.macro_scores(predictions, outcomes)
    assert auprc == pytest.approx(1.0) and auroc == pytest.approx(1.0)  # the first symptom alone, ranked perfectly
    assert run_baselines.MINIMUM_POSITIVES_TO_SCORE == score_confirmatory.MINIMUM_POSITIVES_TO_SCORE == 5


# ---------------------------------------------------------------------------------------------------------------------
# main, on the synthetic lockbox
# ---------------------------------------------------------------------------------------------------------------------

def synthetic_study_volume_counts(world: SyntheticLockbox) -> Path:
    """Item 38(g)'s endpoint counts for this synthetic world's own endpoints.

    `study_volume_popularity` is a registered baseline (the owner, 16 December 2026), so every run of main fits it, and
    it reads a committed counts file rather than the graph. A synthetic world has synthetic endpoints, which the real
    file does not hold, so the fixture states counts for them as it states a graph and an evidence table. The counts
    rise with the endpoint's position, which is enough for a fit to run; no test here reads what the baseline scores."""
    path = world.root / "endpoint_study_volume.csv"
    endpoints = sorted({identifier.split("|", 1)[0] for identifier in world.data.perturbation_ids} | set(world.data.symptoms))
    path.write_text("endpoint_id,endpoint_kind,counted_records,not_searched_reason\n"
                    + "".join(f"{endpoint},synthetic,{10 + position * 7},\n" for position, endpoint in enumerate(endpoints)))
    return path


def run_baselines_main(world: SyntheticLockbox, monkeypatch, output_directory: Path, *extra: str) -> dict:
    curated_modules = world.root / "curated_modules.csv"
    curated_modules.write_text("module_id,genes\n")
    monkeypatch.setattr(sys, "argv", ["run_baselines.py", "--graph-dir", str(world.graph_directory), "--evidence-dir", str(world.evidence_directory),
                                      "--group-by", GROUP_BY, "--lockbox", str(world.lockbox_path), "--num-bootstrap", "2", "--rewiring-swaps-per-edge", "2",
                                      "--rewiring-method", "integer_draws", "--curated-modules", str(curated_modules), "--output-dir", str(output_directory),
                                      "--study-volume-counts", str(synthetic_study_volume_counts(world)),
                                      "--markdown-output", str(output_directory / "baselines.md"), "--no-fold-cache", *extra])
    run_baselines.main()
    return json.loads((output_directory / "results.json").read_text())


def test_main_takes_the_lockbox_out_before_every_split(synthetic_lockbox, monkeypatch) -> None:
    """The module docstring: "--lockbox removes the lockbox perturbations ... before anything else, so every split above
    runs on the development set"."""
    output_directory = synthetic_lockbox.root / "development_baselines"
    results = run_baselines_main(synthetic_lockbox, monkeypatch, output_directory, "--num-folds", "2", "--skip-permutation-control")
    assert json.loads((output_directory / "perturbation_ids.json").read_text()) == DEVELOPMENT_IDS
    assert results["num_perturbations"] == len(DEVELOPMENT_IDS) and results["lockbox"]["role"] == "removed before every split"


def test_main_permutes_the_labels_within_the_lockbox_and_within_the_development_set_apart(synthetic_lockbox, monkeypatch) -> None:
    """The module docstring: under --score-lockbox "The labels are permuted within the lockbox and within the development
    set apart, so no lockbox label reaches the fit"."""
    world = synthetic_lockbox
    output_directory = world.root / "lockbox_baselines"
    run_baselines_main(world, monkeypatch, output_directory, "--score-lockbox", "--seed", "1")
    source_row = np.load(output_directory / "permutation_source_rows.npy")
    assert np.array_equal(world.in_lockbox[source_row], world.in_lockbox)
    assert np.array_equal(source_row, world.permutation_of_seed[1])
    unpartitioned = degree_stratified_row_permutation(world.data.perturbation_degrees_for_strata, random_seed=1)
    assert not np.array_equal(world.in_lockbox[unpartitioned], world.in_lockbox)  # without the partition labels would cross


def test_score_lockbox_fits_on_the_development_set_and_predicts_the_lockbox_alone(synthetic_lockbox, monkeypatch) -> None:
    """The module docstring: "--lockbox with --score-lockbox fits once on the development set and scores the lockbox". So
    popularity predicts every lockbox perturbation at the development base rates, which differ from the lockbox's own
    here, and predicts no development perturbation. Added by the independent check of 28 November 2026: a mutant that
    fitted on the lockbox and predicted the development set survived every test file that imports the script."""
    world = synthetic_lockbox
    output_directory = world.root / "lockbox_baselines"
    results = run_baselines_main(world, monkeypatch, output_directory, "--score-lockbox", "--seed", "0", "--skip-permutation-control")
    development_base_rates = world.data.outcomes[~world.in_lockbox].mean(axis=0)
    assert not np.allclose(development_base_rates, world.data.outcomes[world.in_lockbox].mean(axis=0))
    popularity = np.load(output_directory / "predictions_lockbox_popularity.npy")
    np.testing.assert_allclose(popularity[world.in_lockbox], np.tile(development_base_rates, (len(LOCKBOX_IDS), 1)))
    assert (popularity[~world.in_lockbox] == 0).all()
    assert np.load(output_directory / "scored_rows_lockbox.npy").tolist() == world.in_lockbox.tolist()
    assert results["splits"]["lockbox"]["popularity"]["num_scored_perturbations"] == len(LOCKBOX_IDS)


def test_the_permutation_control_is_fitted_on_the_permuted_labels(synthetic_lockbox, monkeypatch) -> None:
    """The module docstring: the label-permutation control reruns the fit "on the permuted labels" (Negative controls,
    (1)), and the scorer's permutation reading needs model and baseline "both trained and scored on the permuted labels"
    (score_confirmatory.py). Every popularity baseline reads only each symptom's count of positives, which a permutation
    within the development set keeps, and on this one-reaction graph so does the random walk, so the check is made on
    TransE, whose embedding reads which perturbation carries which label. Added by the independent check of 28 November
    2026: a mutant that fitted the permutation control on the real labels survived every test file that imports the
    script."""
    world = synthetic_lockbox
    output_directory = world.root / "lockbox_baselines"
    run_baselines_main(world, monkeypatch, output_directory, "--score-lockbox", "--seed", "1", "--with-kg-embedding")
    source_row = np.load(output_directory / "permutation_source_rows.npy")
    development, lockbox = ~world.in_lockbox, world.in_lockbox
    transe = run_baselines.KG_EMBEDDING_NAME
    on_permuted_labels = run_baselines.fit_and_predict(world.data, world.data.outcomes[source_row], development, lockbox, transe, 0.3, None, random_seed=1)
    on_real_labels = run_baselines.fit_and_predict(world.data, world.data.outcomes, development, lockbox, transe, 0.3, None, random_seed=1)
    assert not np.allclose(on_permuted_labels, on_real_labels)  # so the check below can tell the two apart
    np.testing.assert_allclose(np.load(output_directory / f"predictions_lockbox_label_permutation_{transe}.npy")[lockbox], on_permuted_labels)
    np.testing.assert_allclose(np.load(output_directory / f"predictions_lockbox_{transe}.npy")[lockbox], on_real_labels)


def test_the_permutation_control_moves_the_label_mask_with_the_permuted_rows(tmp_path, monkeypatch) -> None:
    """The comment above the permutation in main: "rows move whole, so a pair keeps its label-mask entry". With the label
    selection of the synthetic lockbox, which sets aside a development insomnia positive, popularity on the permuted
    labels is the base rate of the kept positives among the labelled pairs after both have moved; a fit that kept the real
    mask in place would count the moved set-aside positive and give insomnia another base rate. Added by the independent
    check of 28 November 2026: a mutant that kept the real mask for the permutation control survived every test file
    that imports the script."""
    monkeypatch.chdir(tmp_path)
    world = SyntheticLockbox(tmp_path, with_label_selection=True)
    output_directory = world.root / "lockbox_baselines"
    run_baselines_main(world, monkeypatch, output_directory, "--score-lockbox", "--seed", "0", "--label-selection", str(world.label_selection))
    source_row = np.load(output_directory / "permutation_source_rows.npy")
    development, real_mask = ~world.in_lockbox, world.data.label_mask
    permuted_outcomes, permuted_mask = world.data.outcomes[source_row], real_mask[source_row]
    assert not np.array_equal(permuted_mask[development], real_mask[development])  # the set-aside development pair moved
    expected = (permuted_outcomes * permuted_mask)[development].sum(axis=0) / permuted_mask[development].sum(axis=0)
    with_the_mask_in_place = (permuted_outcomes * real_mask)[development].sum(axis=0) / real_mask[development].sum(axis=0)
    assert not np.allclose(expected, with_the_mask_in_place)  # so the check below can tell the two apart
    written = np.load(output_directory / "predictions_lockbox_label_permutation_popularity.npy")
    np.testing.assert_allclose(written[world.in_lockbox], np.tile(expected, (len(LOCKBOX_IDS), 1)))


def test_the_scorer_reads_what_run_baselines_writes_for_the_lockbox(synthetic_lockbox, monkeypatch) -> None:
    """The scorer reads run_baselines.py --lockbox ... --score-lockbox --seed <k> from <baseline-root>/seed<k>
    (score_confirmatory.py, --baseline-root): its prediction files for the seven registered baselines, its
    permutation, its perturbations and the lockbox it scored. Written here by run_baselines.main itself.

    Six until 24 December 2026, the six of item 38 (b); the seventh is study_volume_popularity, which amendment item 53
    registers (the owner, 16 December 2026: "Seventh baseline"). The count is asserted because H1 reads the model
    against the best of this set, so a baseline dropped from either tuple would quietly lower the bar."""
    world = synthetic_lockbox
    for seed in (0, 1):
        run_baselines_main(world, monkeypatch, world.baseline_root / f"seed{seed}", "--score-lockbox", "--seed", str(seed), "--with-kg-embedding")
    monkeypatch.setattr(sys, "argv", [argument for argument in world.arguments("--num-bootstrap", "9") if argument not in ("--baselines", "popularity", "degree_popularity")])
    score_confirmatory.main()
    output = json.loads((world.output_directory / "lockbox_scores.json").read_text())
    assert set(output["baseline_scores"]["real"]) == set(score_confirmatory.BASELINES) and len(score_confirmatory.BASELINES) == 7
    assert set(output["best_baseline"].values()) <= set(score_confirmatory.BASELINES)
    assert all(output["models"][model]["complete"] for model in output["models"])
    assert output["num_lockbox_perturbations"] == len(LOCKBOX_IDS)


@pytest.fixture
def synthetic_lockbox(tmp_path, monkeypatch) -> SyntheticLockbox:
    monkeypatch.chdir(tmp_path)
    return SyntheticLockbox(tmp_path)
