"""Decision 9.35's leakage ceiling (ruled 24 November 2026: "Use 1.a but not on current graph. On graph at time of draw,
right?") and the draw it gates, built with every open definition left to the caller. Synthetic data only: nothing
here draws a held-out set or reads a real graph."""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pytest

from mechanistic_pathway_learning.evaluation.experiment_data import ExperimentData
from mechanistic_pathway_learning.evaluation.leakage_ceiling import (
    draw_passes,
    first_passing_seed,
    fit_advantage_curve,
    graph_file_sha256,
    reactome_release_of_graph,
    statistic_ceiling,
    validated_seed_order,
)
from mechanistic_pathway_learning.evaluation.leakage_only_adversary import registered_channel_list, seen_target_share
from mechanistic_pathway_learning.evaluation.target_held_out_split import (
    REGISTERED_HELD_OUT_FRACTION,
    targets_of_drugs,
    two_sided_held_out_perturbations,
)

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
from calibrate_leakage_ceiling import calibrate, refuse_another_graph  # noqa: E402
from draw_held_out_set import draw_held_out_set  # noqa: E402
from measure_leakage_only_adversary import (  # noqa: E402
    CHECKPOINT_INPUTS_FILE, SHARED_SEED_NODE_RUN_DEFAULTS, claim_checkpoint_directory, one_draw, parse_type_pairs,
    registered_two_sided_draw, resolve_channel_arguments)


# ---------------------------------------------------------------- the curve and its inversion


def test_a_line_is_inverted_where_it_reaches_one_standard_error():
    statistics = [0.1, 0.2, 0.3, 0.4]
    curve = fit_advantage_curve(statistics, [0.1 * value for value in statistics], "least_squares_line")
    assert curve["slope"] == pytest.approx(0.1) and curve["intercept"] == pytest.approx(0.0, abs=1e-12)
    result = statistic_ceiling(curve, 0.025)
    assert result["status"] == "ceiling" and result["ceiling"] == pytest.approx(0.25) and result["within_observed_range"]
    assert statistic_ceiling(curve, 0.08)["within_observed_range"] is False  # 0.8, beyond the largest pseudo-draw


def test_a_curve_that_gives_no_ceiling_is_reported_and_not_turned_into_one():
    flat = fit_advantage_curve([0.1, 0.2, 0.3], [0.03, 0.02, 0.01], "least_squares_line")
    assert statistic_ceiling(flat, 0.02)["ceiling"] is None
    isotonic = fit_advantage_curve([0.1, 0.2, 0.3], [0.0, 0.01, 0.02], "isotonic_increasing")
    assert statistic_ceiling(isotonic, 0.05)["ceiling"] is None  # never reaches the threshold in range
    assert statistic_ceiling(isotonic, 0.0001)["ceiling"] is not None
    already_above = fit_advantage_curve([0.1, 0.2], [0.06, 0.07], "isotonic_increasing")
    assert statistic_ceiling(already_above, 0.05)["ceiling"] is None


def test_an_isotonic_fit_is_inverted_between_its_knots():
    curve = fit_advantage_curve([0.1, 0.2, 0.3, 0.4], [0.0, 0.01, 0.03, 0.05], "isotonic_increasing")
    # 0.02 lies halfway between the knots at 0.2 (0.01) and 0.3 (0.03)
    assert statistic_ceiling(curve, 0.02)["ceiling"] == pytest.approx(0.25)


def test_the_curve_has_no_default_form_and_needs_two_statistic_values():
    with pytest.raises(ValueError):
        fit_advantage_curve([0.1, 0.2], [0.0, 0.1], "spline")
    with pytest.raises(ValueError):
        fit_advantage_curve([0.2, 0.2, float("nan")], [0.0, 0.1, 0.2], "least_squares_line")
    curve = fit_advantage_curve([0.1, 0.2, float("nan")], [0.0, 0.1, 0.2], "least_squares_line")
    assert curve["pseudo_draws_left_out_as_not_finite"] == 1
    with pytest.raises(ValueError):
        statistic_ceiling(curve, 0.0)


# ---------------------------------------------------------------- acceptance


def test_a_draw_passes_only_strictly_below_every_ceiling():
    assert draw_passes({"a": 0.1, "b": 0.2}, {"a": 0.2, "b": 0.3}) == (True, [])
    assert draw_passes({"a": 0.2}, {"a": 0.2})[0] is False  # at the ceiling the fitted advantage is one standard error
    assert draw_passes({"a": float("nan")}, {"a": 0.2})[0] is False
    assert draw_passes({}, {"a": 0.2})[0] is False
    with pytest.raises(ValueError):
        draw_passes({"a": 0.1}, {})


def test_the_first_passing_seed_is_accepted_and_no_later_seed_is_examined():
    statistic_of_seed = {7: 0.5, 3: 0.4, 9: 0.1, 4: 0.05}
    called = []

    def statistics_of_seed(seed):
        called.append(seed)
        return {"share": statistic_of_seed[seed]}

    result = first_passing_seed([7, 3, 9, 4], statistics_of_seed, {"share": 0.3})
    assert result["accepted_seed"] == 9 and called == [7, 3, 9]  # 4 also passes and is never looked at
    assert [entry["passed"] for entry in result["examined"]] == [False, False, True]
    assert first_passing_seed([7, 3], statistics_of_seed, {"share": 0.01})["accepted_seed"] is None


def test_the_seed_order_must_be_whole_numbers_without_a_repeat():
    assert validated_seed_order([5, 2, 9]) == [5, 2, 9]
    for bad in ([], [1, 1], [1.0, 2], [True, 2], ["1"]):
        with pytest.raises(ValueError):
            validated_seed_order(bad)


# ---------------------------------------------------------------- the graph the draw is made on


def write_graph_directory(directory: Path, summary: dict | None = None) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    for name in ("nodes.parquet", "edges.parquet"):
        (directory / name).write_bytes(name.encode())
    (directory / "relation_types.json").write_text("[]")
    if summary is not None:
        (directory / "neuronal_variant_summary.json").write_text(json.dumps(summary))
    return directory


def test_the_graph_is_identified_by_the_files_the_loader_reads(tmp_path):
    graph = write_graph_directory(tmp_path / "graph")
    digests = graph_file_sha256(graph)
    assert sorted(digests) == ["edges.parquet", "nodes.parquet", "relation_types.json"]
    (graph / "drug_entry_nodes.parquet").write_bytes(b"entries")
    assert "drug_entry_nodes.parquet" in graph_file_sha256(graph)
    (graph / "edges.parquet").write_bytes(b"another graph")
    assert graph_file_sha256(graph)["edges.parquet"] != digests["edges.parquet"]
    with pytest.raises(FileNotFoundError):
        graph_file_sha256(tmp_path / "no_graph")


def test_the_reactome_release_is_read_from_the_graph_summary_or_refused(tmp_path):
    graph = write_graph_directory(tmp_path / "graph", {"reactome_pathways": {"reactome_release": 98, "pathways": {}}})
    assert reactome_release_of_graph(graph) == {"reactome_release": "98", "read_from": ["neuronal_variant_summary.json"]}
    with pytest.raises(ValueError, match="9.111"):
        reactome_release_of_graph(write_graph_directory(tmp_path / "bare"))
    (graph / "other_summary.json").write_text(json.dumps({"reactome_pathways": {"reactome_release": "99"}}))
    with pytest.raises(ValueError, match="different Reactome releases"):
        reactome_release_of_graph(graph)


# ---------------------------------------------------------------- the calibration


def measurement_record(num_draws=6, channels=None):
    draws = [{"draw_seed": seed, "usable": True, "seen_target_share": 0.1 * (seed + 1),
              "drug_stratum_macro_advantage_over_type_popularity": 0.02 * (seed + 1)} for seed in range(num_draws)]
    draws[2]["usable"] = False
    del draws[3]["drug_stratum_macro_advantage_over_type_popularity"]
    return {"num_draws": num_draws, "pseudo_draw_seeds": list(range(num_draws)), "group_by": "disease_cluster",
            "channels": channels or registered_channel_list(), "lockbox_excluded": None,
            "pooling_rules": {"base_rate_shrunk_mean": {"draws": draws}}}


def test_the_calibration_fits_the_usable_draws_and_names_the_rest():
    result = calibrate(measurement_record(), "base_rate_shrunk_mean", "seen_target_share",
                       "drug_stratum_macro_advantage_over_type_popularity", 0.05, "least_squares_line", 6)
    assert [point["draw_seed"] for point in result["points"]] == [0, 1, 4, 5]
    assert {entry["draw_seed"] for entry in result["pseudo_draws_left_out"]} == {2, 3}
    assert result["ceiling"]["ceiling"] == pytest.approx(0.25)  # advantage = 0.2 x share, so 0.05 at 0.25
    assert result["pseudo_draw_seeds"] == list(range(6)) and result["group_by"] == "disease_cluster"


def test_the_calibration_refuses_what_it_cannot_read_without_labels_or_was_not_measured():
    arguments = ("base_rate_shrunk_mean", "seen_target_share", "drug_stratum_macro_advantage_over_type_popularity", 0.05, "least_squares_line")
    with pytest.raises(ValueError, match="pseudo-draws"):
        calibrate(measurement_record(), *arguments, 20)  # the count is the caller's and must match
    with pytest.raises(ValueError, match="label-free"):
        calibrate(measurement_record(), "base_rate_shrunk_mean", "held_out_drugs", arguments[2], 0.05, "least_squares_line", 6)
    with pytest.raises(ValueError, match="key"):
        calibrate(measurement_record(), "base_rate_shrunk_mean", "seen_target_share", "adversary_macro_auprc", 0.05, "least_squares_line", 6)
    with pytest.raises(ValueError, match="reached-node channel"):
        calibrate(measurement_record(), "base_rate_shrunk_mean", "seen_reached_node_share", arguments[2], 0.05, "least_squares_line", 6)


def test_the_calibration_refuses_a_measurement_made_on_another_graph(tmp_path):
    graph = write_graph_directory(tmp_path / "graph")
    evidence = tmp_path / "evidence"
    evidence.mkdir()
    (evidence / "evidence_records.parquet").write_bytes(b"evidence")
    selection = tmp_path / "selection.parquet"
    selection.write_bytes(b"selection")
    from mechanistic_pathway_learning.evaluation.leakage_ceiling import sha256_of_file
    digests = {"graph_file_sha256": graph_file_sha256(graph),
               "evidence_records_sha256": sha256_of_file(evidence / "evidence_records.parquet"),
               "label_selection_sha256": sha256_of_file(selection)}
    refuse_another_graph(digests, graph, evidence, selection)  # the same inputs pass
    with pytest.raises(ValueError, match="records no"):
        refuse_another_graph({}, graph, evidence, selection)  # a measurement from before 27 November 2026
    (graph / "edges.parquet").write_bytes(b"a later graph")
    with pytest.raises(ValueError, match="graph the draw is made on"):
        refuse_another_graph(digests, graph, evidence, selection)


# ---------------------------------------------------------------- the draw


def synthetic_data(num_genes=28, num_drugs=21, num_targets=9) -> ExperimentData:
    generator = np.random.default_rng(3)
    target_names = [f"PROTEIN:T{index}" for index in range(num_targets)]
    gene_names = [f"GENE:G{index}" for index in range(num_genes)]
    node_ids = target_names + gene_names
    drug_seeds = [sorted(generator.choice(num_targets, size=int(generator.integers(1, 4)), replace=False).tolist()) for _ in range(num_drugs)]
    gene_seeds = [[num_targets + index] for index in range(num_genes)]
    perturbation_ids = [f"d{index}" for index in range(num_drugs)] + [f"g{index}" for index in range(num_genes)]
    kinds = ["drug"] * num_drugs + ["gene"] * num_genes
    groups = [f"drug_group_{index}" for index in range(num_drugs)] + [f"cluster_{index // 2}" for index in range(num_genes)]
    seeds = [np.array(seed) for seed in drug_seeds + gene_seeds]
    num_perturbations = len(perturbation_ids)
    outcomes = (generator.random((num_perturbations, 3)) < 0.4).astype(float)
    # each gene reaches its target's protein: gene index i encodes target i % num_targets
    edge_source = np.array([num_targets + index for index in range(num_genes)])
    edge_target = np.array([index % num_targets for index in range(num_genes)])
    return ExperimentData(
        node_ids=node_ids, node_index={name: index for index, name in enumerate(node_ids)},
        node_types=np.array(["protein"] * num_targets + ["gene"] * num_genes), is_currency=np.zeros(len(node_ids), dtype=bool),
        node_degree=np.ones(len(node_ids)), edge_source=edge_source, edge_target=edge_target,
        edge_relation=np.zeros(len(edge_source), dtype=int), relation_types=["encodes"], symptoms=["anxiety", "fatigue", "tremor"],
        perturbation_ids=perturbation_ids, perturbation_labels=perturbation_ids, perturbation_types=kinds, group_ids=groups,
        perturbation_seeds=seeds, perturbation_signs=[np.array([-1.0] * len(seed)) for seed in seeds],
        perturbation_magnitudes=[np.array([1.0] * len(seed)) for seed in seeds], outcomes=outcomes, weights=outcomes,
        in_metabolic_layer=np.ones(num_perturbations, dtype=bool), frequencies=np.where(outcomes > 0, 0.4, np.nan),
        label_mask=np.ones_like(outcomes, dtype=bool), label_selection_summary={"sha256": "selection"})


DIGESTS = {"graph_file_sha256": {"nodes.parquet": "n"}, "evidence_records_sha256": "e", "label_selection_sha256": "selection"}


def calibration_record(statistic="seen_target_share", ceiling=1.0, channels=None, pseudo_draw_seeds=range(5), group_by="disease_cluster"):
    return {**DIGESTS, "statistic": statistic, "ceiling": {"ceiling": ceiling, "status": "ceiling"},
            "channels": channels or registered_channel_list(), "pseudo_draw_seeds": list(pseudo_draw_seeds), "group_by": group_by}


def test_the_two_sided_draw_holds_each_side_out_at_the_registered_fraction():
    data = synthetic_data()
    held_out, held_targets = two_sided_held_out_perturbations(
        data.perturbation_ids, data.perturbation_types, data.perturbation_seeds, data.node_ids, data.group_ids, seed=11)
    assert registered_two_sided_draw(data, 11) == (held_out, held_targets)  # the measurement draws by the same function
    targets = targets_of_drugs(data.perturbation_ids, data.perturbation_types, data.perturbation_seeds, data.node_ids)
    for drug, own in targets.items():
        assert (drug in held_out) == bool(own & held_targets)
    held_genes = [identifier for identifier in held_out if identifier.startswith("g")]
    assert 0 < len(held_genes) < 28 * 2 * REGISTERED_HELD_OUT_FRACTION
    group_of = dict(zip(data.perturbation_ids, data.group_ids))
    gene_groups_held = {group_of[gene] for gene in held_genes}
    assert all(gene in held_out for gene in data.perturbation_ids if gene.startswith("g") and group_of[gene] in gene_groups_held)


def test_the_draw_accepts_the_first_seed_below_the_ceiling():
    data = synthetic_data()
    targets = targets_of_drugs(data.perturbation_ids, data.perturbation_types, data.perturbation_seeds, data.node_ids)

    def share(seed):
        held_out, _ = two_sided_held_out_perturbations(data.perturbation_ids, data.perturbation_types, data.perturbation_seeds,
                                                       data.node_ids, data.group_ids, seed)
        return seen_target_share(targets, held_out)

    order = list(range(100, 140))
    shares = [share(seed) for seed in order]
    later = next(position for position in range(1, len(order)) if shares[position] < shares[0])
    record = draw_held_out_set(data, order, [calibration_record(ceiling=shares[0])], "disease_cluster", DIGESTS)
    assert record["accepted_seed"] == order[later]
    assert [entry["seed"] for entry in record["examined_seeds"]] == order[:later + 1]
    expected, _ = two_sided_held_out_perturbations(data.perturbation_ids, data.perturbation_types, data.perturbation_seeds,
                                                   data.node_ids, data.group_ids, order[later])
    assert record["perturbation_ids"] == sorted(expected)
    assert record["num_perturbations"] + record["num_development_perturbations"] == len(data.perturbation_ids)
    assert set(record["symptoms_in_the_macro_average"]) <= set(data.symptoms)
    assert record["channels"] == registered_channel_list()


def test_a_draw_where_no_seed_passes_holds_nothing_out():
    record = draw_held_out_set(synthetic_data(), [100, 101], [calibration_record(ceiling=-1.0)], "disease_cluster", DIGESTS)
    assert record["accepted_seed"] is None and "perturbation_ids" not in record and len(record["examined_seeds"]) == 2


def test_the_draw_refuses_ceilings_from_other_inputs_or_seeds_the_calibration_scored():
    data = synthetic_data()
    with pytest.raises(ValueError, match="pseudo-draws"):
        draw_held_out_set(data, [3, 100], [calibration_record()], "disease_cluster", DIGESTS)
    with pytest.raises(ValueError, match="graph the draw is made on"):
        draw_held_out_set(data, [100], [calibration_record()], "disease_cluster", {**DIGESTS, "graph_file_sha256": {"nodes.parquet": "m"}})
    with pytest.raises(ValueError, match="grouped the gene side"):
        draw_held_out_set(data, [100], [calibration_record()], "disease_cluster_and_targets", DIGESTS)
    with pytest.raises(ValueError, match="owner"):
        draw_held_out_set(data, [100], [{**calibration_record(), "ceiling": {"ceiling": None, "status": "no ceiling"}}], "disease_cluster", DIGESTS)
    with pytest.raises(ValueError, match="two calibrations"):
        draw_held_out_set(data, [100], [calibration_record(), calibration_record()], "disease_cluster", DIGESTS)
    reached_channels = registered_channel_list(1, [("drug", "gene")], "stored")
    with pytest.raises(ValueError, match="different channels"):
        draw_held_out_set(data, [100], [calibration_record(), calibration_record("seen_reached_node_share", channels=reached_channels)],
                          "disease_cluster", DIGESTS)
    with pytest.raises(ValueError, match="reached-node channel on"):
        draw_held_out_set(data, [100], [calibration_record("seen_reached_node_share")], "disease_cluster", DIGESTS)


def test_the_draw_checks_the_reached_node_statistic_with_the_calibrated_channel():
    data = synthetic_data()
    channels = registered_channel_list(1, [("drug", "gene")], "stored")
    calibrations = [calibration_record(ceiling=2.0, channels=channels),
                    calibration_record("seen_reached_node_share", ceiling=2.0, channels=channels)]
    record = draw_held_out_set(data, [100, 101], calibrations, "disease_cluster", DIGESTS)
    assert record["accepted_seed"] == 100
    statistics = record["examined_seeds"][0]["statistics"]
    assert set(statistics) == {"seen_target_share", "seen_reached_node_share"} and 0.0 <= statistics["seen_reached_node_share"] <= 1.0


# ---------------------------------------------------------------- the measurement's channel arguments


def namespace(**overrides):
    values = {"reached_node_hops": None, "reached_node_type_pairs": None, "reached_node_edges": None,
              "checkpoint_dir": None, "json_output": None, "markdown_output": None}
    values.update(overrides)
    return argparse.Namespace(**values)


def test_the_shared_seed_node_run_keeps_its_paths_and_a_reached_node_run_must_name_its_own(tmp_path):
    parser = argparse.ArgumentParser()
    off = namespace()
    assert resolve_channel_arguments(parser, off) is None
    assert off.json_output == SHARED_SEED_NODE_RUN_DEFAULTS["json_output"]
    with pytest.raises(SystemExit):
        resolve_channel_arguments(parser, namespace(reached_node_type_pairs=["gene:gene"]))
    with pytest.raises(SystemExit):
        resolve_channel_arguments(parser, namespace(reached_node_hops=2, reached_node_edges="stored"))
    with pytest.raises(SystemExit):
        resolve_channel_arguments(parser, namespace(reached_node_hops=2, reached_node_type_pairs=["gene:gene"], reached_node_edges="stored"))
    own_paths = {"checkpoint_dir": tmp_path / "draws", "json_output": tmp_path / "k2.json", "markdown_output": tmp_path / "k2.md"}
    with pytest.raises(SystemExit):
        resolve_channel_arguments(parser, namespace(reached_node_hops=2, reached_node_type_pairs=["gene:gene"], reached_node_edges="stored",
                                                    **{**own_paths, "json_output": SHARED_SEED_NODE_RUN_DEFAULTS["json_output"]}))
    on = namespace(reached_node_hops=2, reached_node_type_pairs=["gene:gene", "drug:gene"], reached_node_edges="stored", **own_paths)
    assert resolve_channel_arguments(parser, on) == [("gene", "gene"), ("drug", "gene")]
    with pytest.raises(ValueError):
        parse_type_pairs(["gene"])


def test_a_measurement_with_the_channel_at_k0_reads_what_the_channel_off_reads():
    """k = 0 is the shared seed node channel, so the adversary's readings match; only the extra statistic differs."""
    from mechanistic_pathway_learning.evaluation.leakage_only_adversary import reached_nodes_of_perturbations
    data = synthetic_data()
    off = one_draw(data, 100, "base_rate_shrunk_mean", 20)
    reached = reached_nodes_of_perturbations(data.perturbation_ids, data.perturbation_seeds, data.node_ids, data.edge_source, data.edge_target, 0)
    every_pair = [(left, right) for left in ("gene", "drug") for right in ("gene", "drug")]
    at_zero = one_draw(data, 100, "base_rate_shrunk_mean", 20, reached, every_pair)
    assert "seen_reached_node_share" not in off and "seen_reached_node_share" in at_zero
    del at_zero["seen_reached_node_share"]
    assert json.dumps(off, sort_keys=True) == json.dumps(at_zero, sort_keys=True)


def test_a_checkpoint_directory_is_resumed_only_on_the_inputs_its_draws_were_computed_on(tmp_path):
    """A checkpointed draw is named by pooling rule and seed only, so resuming on another graph or with other channels
    would write this run's digests over draws made on other inputs, which the calibration checks the graph by."""
    inputs = {"graph_file_sha256": {"nodes.parquet": "n"}, "evidence_records_sha256": "e", "label_selection_sha256": "s",
              "group_by": "disease_cluster", "num_bootstrap": 20, "lockbox_excluded": None,
              "excluded_lockbox_perturbations": 0, "channels": registered_channel_list(2, [("gene", "gene")], "stored")}
    directory = tmp_path / "draws"
    claim_checkpoint_directory(directory, inputs)
    assert json.loads((directory / CHECKPOINT_INPUTS_FILE).read_text()) == json.loads(json.dumps(inputs))
    (directory / "base_rate_shrunk_mean_draw_000.json").write_text("{}")
    claim_checkpoint_directory(directory, inputs)  # the same inputs resume
    with pytest.raises(SystemExit, match="graph_file_sha256"):
        claim_checkpoint_directory(directory, {**inputs, "graph_file_sha256": {"nodes.parquet": "a later graph"}})
    with pytest.raises(SystemExit, match="channels"):
        claim_checkpoint_directory(directory, {**inputs, "channels": registered_channel_list(1, [("gene", "gene")], "stored")})
    legacy = tmp_path / "legacy"
    legacy.mkdir()
    (legacy / "base_rate_shrunk_mean_draw_000.json").write_text("{}")
    with pytest.raises(SystemExit, match=CHECKPOINT_INPUTS_FILE):
        claim_checkpoint_directory(legacy, inputs)
