"""The planted controls 2 and 3 for a learned per-protein pH optimum (experiments/ph_optimum_planted_controls.py,
decision 9.135): the planted world, the propagation's agreement with the package's linear-response encoder, the weight's
forms, and the algebra the Fable check of 7 December 2026 derived, which control 2 must reproduce on a small world."""
from __future__ import annotations

import math

import numpy as np
import pytest
import torch

from experiments.ph_optimum_planted_controls import (
    ARM_BY_NAME,
    ARMS,
    COMPARTMENTS,
    DTYPE,
    LARGEST_PROTON_FRACTION,
    MIRROR_BLIND,
    PLANTED_GAIN,
    RELATIONS,
    STATED_RELATIONS,
    WIDTH_HIGH,
    WIDTH_LOW,
    control2_aggregate,
    control2_configuration,
    control3_aggregate,
    control3_run,
    control3_tasks,
    finite_fit,
    head_output,
    implicit_output_jacobian,
    layout_of,
    live_sensitivity,
    logit_of_width,
    make_world,
    planted_gain,
    planted_head,
    planted_world,
    ph_shift,
    prepare,
    run_control3,
    settle,
    slot_weights,
    summarise_control2,
    summarise_control3,
    untrained_head,
    width_from_logit,
    world_input,
)
from mechanistic_pathway_learning.graph.compartment_resting_ph import resting_ph
from mechanistic_pathway_learning.models.linear_response_encoder import LinearResponseEncoder

SMALL = dict(one_compartment=4, two_compartments=3, three_or_more=3, isozyme_pairs=1, transcription_factors=2, combinations=20,
             metabolites_per_compartment=5)


@pytest.fixture(scope="module")
def small():
    world = make_world(3, **SMALL)
    layout = layout_of(world)
    return world, layout, live_sensitivity(world, layout)


def base_params(world, sensitivity=None, offset=0.0):
    return {"centre": torch.as_tensor(world.reference_rest + offset, dtype=DTYPE), "width": torch.full((len(world.enzyme_node),), 1.5, dtype=DTYPE),
            "gain": planted_gain(), "sensitivity": torch.zeros(len(world.rest), dtype=DTYPE) if sensitivity is None else sensitivity}


def test_a_world_is_the_same_world_from_the_same_seed():
    first, second = make_world(3, **SMALL), make_world(3, **SMALL)
    for key in first.stated:
        assert np.array_equal(first.stated[key], second.stated[key])
    assert np.array_equal(first.perturbation_genes, second.perturbation_genes)
    assert np.array_equal(first.perturbation_signs, second.perturbation_signs)
    other = make_world(4, **SMALL)
    assert not np.array_equal(first.stated["source"], other.stated["source"]) or not np.array_equal(first.perturbation_genes, other.perturbation_genes)


def test_resting_values_are_the_repository_table_and_each_compartment_has_a_proton_node(small):
    world, _, _ = small
    assert list(world.rest) == [resting_ph(letter) for letter in COMPARTMENTS]
    assert {"c", "m", "l", "g"} <= set(COMPARTMENTS)
    assert [world.node_kind[node] for node in world.proton_nodes] == ["proton"] * len(COMPARTMENTS)


def test_every_group_is_present_and_an_isozyme_pair_shares_a_reaction_in_one_compartment(small):
    world, _, _ = small
    assert {1, 2, 3} <= set(world.group.tolist())
    for protein, compartments in enumerate(world.enzyme_compartments):
        assert world.group[protein] == min(len({world.rest[k] for k in compartments}), 3)
    for reaction in world.isozyme_reactions:
        catalysts = world.slot_protein[world.slot_reaction == reaction]
        compartments = world.slot_compartment[world.slot_reaction == reaction]
        assert len(set(catalysts.tolist())) == 2 and len(set(compartments.tolist())) == 1


def test_proteins_are_split_from_genes_and_moved_by_perturbations_of_other_genes(small):
    world, layout, _ = small
    encodes = RELATIONS.index("encodes")
    pairs = {(int(s), int(t)) for s, t, r in zip(world.stated["source"], world.stated["target"], world.stated["relation"]) if r == encodes}
    assert all((int(gene), int(protein)) in pairs for gene, protein in zip(world.enzyme_gene, world.enzyme_node))
    field = settle(world, layout, ARMS[0], base_params(world), np.arange(world.num_perturbations))["settled"]
    moved = (field[world.enzyme_node].abs() > 1e-12).sum(dim=1)  # perturbations moving each protein
    assert int(moved.max()) > 4, "some protein moves under more perturbations than the gain and loss of its own gene"


def test_the_unweighted_field_is_where_the_package_encoder_settles(small):
    world, layout, _ = small
    non_propagating = torch.zeros(world.num_nodes, dtype=torch.bool)
    non_propagating[torch.as_tensor(world.proton_nodes)] = True
    encoder = LinearResponseEncoder(world.num_nodes, list(STATED_RELATIONS), torch.as_tensor(world.stated["source"]), torch.as_tensor(world.stated["target"]),
                                    torch.as_tensor(world.stated["relation"]), torch.as_tensor(world.stated["sign"], dtype=torch.float32),
                                    torch.ones(world.num_nodes, 1), 1, non_propagating_nodes=non_propagating, propagation_channels=1,
                                    fixed_point_tolerance=1e-7, max_propagation_steps=20000, edge_weight=torch.as_tensor(world.stated["weight"], dtype=torch.float32))
    assert encoder.relation_names == list(RELATIONS)
    with torch.no_grad():
        encoder.gain_logit.copy_(torch.logit(torch.as_tensor([PLANTED_GAIN[name] / 0.9 for name in RELATIONS]))[:, None])
        index = torch.as_tensor(world.perturbation_genes)
        injection = torch.stack([torch.as_tensor(world.perturbation_signs, dtype=torch.float32), torch.ones(index.shape)], dim=2)
        expected = encoder.response(index, injection)[:, :, 0].T.double()  # [N, B]
    ours = settle(world, layout, ARMS[0], base_params(world), np.arange(world.num_perturbations))["settled"]
    assert torch.allclose(ours, expected, atol=1e-5 * float(expected.abs().max()))


def test_the_width_transform_is_s3a(small):
    assert float(width_from_logit(logit_of_width(1.5))) == pytest.approx(1.5)
    extremes = width_from_logit(torch.tensor([-40.0, 40.0], dtype=DTYPE))
    assert WIDTH_LOW <= float(extremes[0]) < 0.71 and 2.79 < float(extremes[1]) <= WIDTH_HIGH


def test_the_weight_forms(small):
    world, layout, _ = small
    arm_raw, arm_normalised = ARM_BY_NAME["post_loop/raw/live/own_field"], ARM_BY_NAME["post_loop/normalised/live/own_field"]
    centre = torch.as_tensor(world.reference_rest + 0.7, dtype=DTYPE)
    width = torch.full((len(world.enzyme_node),), 1.2, dtype=DTYPE)
    shift = torch.linspace(-0.5, 0.5, len(world.rest), dtype=DTYPE)[:, None]
    raw = slot_weights(arm_raw, layout, centre, width, shift)[:, 0]
    normalised = slot_weights(arm_normalised, layout, centre, width, shift)[:, 0]
    at_rest = slot_weights(arm_raw, layout, centre, width, None)[:, 0]
    for slot in range(len(world.slot_protein)):
        protein, k = world.slot_protein[slot], world.slot_compartment[slot]
        ph = world.rest[k] + float(shift[k])
        assert float(raw[slot]) == pytest.approx(math.exp(-((ph - float(centre[protein])) / 1.2) ** 2))
        assert float(normalised[slot]) == pytest.approx(float(raw[slot]) / float(at_rest[slot]))
    assert torch.allclose(slot_weights(arm_normalised, layout, centre, width, torch.zeros_like(shift)), torch.ones(len(world.slot_protein), 1, dtype=DTYPE))


def test_the_live_sensitivity_makes_the_largest_proton_fraction_the_stated_one(small):
    world, layout, sensitivity = small
    field = settle(world, layout, ARMS[0], base_params(world), np.arange(world.num_perturbations))["settled"]
    fraction = sensitivity[:, None] * (layout.proton_select @ field)
    reached = sensitivity > 0
    assert torch.allclose(fraction.abs().max(dim=1).values[reached], torch.full((int(reached.sum()),), LARGEST_PROTON_FRACTION, dtype=DTYPE))
    shift = ph_shift(layout, field, sensitivity)
    assert float(shift.max()) == pytest.approx(-math.log10(1 - LARGEST_PROTON_FRACTION), rel=1e-9) or float(-shift.min()) == pytest.approx(math.log10(1 + LARGEST_PROTON_FRACTION), rel=1e-9)


def test_with_every_weight_one_every_arm_settles_on_the_unweighted_field(small):
    world, layout, _ = small
    rows = np.arange(world.num_perturbations)
    unweighted = settle(world, layout, ARMS[0], base_params(world), rows)["settled"]
    for arm in ARMS:
        if arm.normalised and arm.deviation == "inert":
            assert torch.allclose(settle(world, layout, arm, base_params(world, offset=0.8), rows)["field"], unweighted, atol=1e-12), arm.name


def test_the_iteration_inside_the_solve_stops_at_a_fixed_point(small):
    world, layout, sensitivity = small
    rows = np.arange(world.num_perturbations)
    for name in ("inside/raw/live/edge", "inside/raw/live/node"):
        arm = ARM_BY_NAME[name]
        settled = settle(world, layout, arm, base_params(world, sensitivity, 0.6), rows, tolerance=1e-13)
        assert settled["converged"].all() and settled["iterations"] > 1
        steps = settled["iterations"]
        once_more = settle(world, layout, arm, base_params(world, sensitivity, 0.6), rows, steps=steps + 1)["field"]
        assert torch.allclose(settled["field"], once_more, atol=1e-11), name
        inert = settle(world, layout, ARM_BY_NAME[name.replace("live", "inert")], base_params(world, sensitivity, 0.6), rows)["field"]
        assert not torch.allclose(settled["field"], inert, atol=1e-6), "a live deviation changes what propagates"


def test_the_implicit_jacobian_is_the_derivative_of_the_fixed_point(small):
    """implicit_output_jacobian against forward-mode differentiation through enough damped steps to settle."""
    world, layout, sensitivity = small
    rows = np.arange(world.num_perturbations)
    head = untrained_head(world, 4, 3, 0)
    for name in ("inside/raw/live/edge", "inside/raw/live/node"):
        arm = ARM_BY_NAME[name]
        params = base_params(world, sensitivity, 0.6)
        prepared = prepare(world, layout, params)
        settled = settle(world, layout, arm, params, rows, tolerance=1e-14, prepared=prepared)
        implicit_centre, implicit_width = implicit_output_jacobian(world, layout, arm, head, params, prepared, rows, settled["field"])
        steps = settled["iterations"] + 40

        def probability(centre, width):
            field = settle(world, layout, arm, {**params, "centre": centre, "width": width}, rows, steps=steps, prepared=prepared)["field"]
            return head_output(head, field)[0].reshape(-1)

        stepped_centre, stepped_width = torch.func.jacfwd(probability, argnums=(0, 1))(params["centre"], params["width"])
        scale = max(np.abs(implicit_centre).max(), np.abs(implicit_width).max())
        assert np.abs(implicit_centre - stepped_centre.numpy()).max() < 1e-8 * scale, name
        assert np.abs(implicit_width - stepped_width.numpy()).max() < 1e-8 * scale, name


@pytest.fixture(scope="module")
def control2_small(small):
    world, layout, sensitivity = small
    head = untrained_head(world, 4, 3, 0)
    return {name: control2_configuration(world, layout, ARM_BY_NAME[name], head, 1.0, sensitivity) for name in
            ("post_loop/raw/inert/own_field", "post_loop/normalised/inert/own_field", "inside/raw/inert/edge", "post_loop/raw/live/own_field",
             "inside/normalised/inert/node", "inside/raw/inert/node")}


def test_control2_a_one_compartment_protein_with_the_deviation_inert_is_its_own_mirror_and_rank_one(control2_small):
    for name in ("post_loop/raw/inert/own_field", "inside/raw/inert/edge"):
        for record in control2_small[name]["proteins"]:
            if record["group"] == 1:
                assert record["mirror_change"] < MIRROR_BLIND, (name, record)
                assert record["pair_rank"] <= 1, (name, record)


def test_control2_two_resting_values_break_the_mirror_and_give_rank_two(control2_small):
    records = [record for record in control2_small["post_loop/raw/inert/own_field"]["proteins"] if record["group"] >= 2]
    assert all(record["mirror_change"] > 1e-9 for record in records)
    assert all(record["pair_rank"] == 2 for record in records)


def test_control2_the_normalised_weight_with_the_deviation_inert_has_no_gradient(control2_small):
    for name in ("post_loop/normalised/inert/own_field", "inside/normalised/inert/node"):
        for record in control2_small[name]["proteins"]:
            assert record["pair_rank"] == 0 and record["norm_centre"] < 1e-12 and record["mirror_change"] < MIRROR_BLIND, (name, record)


def test_control2_post_loop_static_discount_lies_in_the_head_gate_span(control2_small):
    """M1 of the Fable check: a static per-node discount after the fixed point is a rescaling of that node's gates."""
    records = control2_small["post_loop/raw/inert/own_field"]["proteins"]
    assert all(record["pair_rank_beyond_gates"] == 0 for record in records)
    live = control2_small["post_loop/raw/live/own_field"]["proteins"]
    assert any(record["pair_rank_beyond_gates"] > 0 for record in live), "a deviation that varies by perturbation is not a gate"
    assert set(control2_aggregate(records)) == {"one", "two", "three_or_more"}


def test_control2_a_static_weight_inside_the_solve_lies_in_the_gates_of_the_field_it_multiplies(control2_small):
    """With the deviation inert, d field / d theta is a fixed vector times the field the weight multiplies: the
    reaction's own field for the node-attached weight, the protein's field for the edge-attached one. So the pair lies in
    the span of the reactions' gates for the node arm, and needs the protein node's gates for the edge arm."""
    node = control2_small["inside/raw/inert/node"]["proteins"]
    assert all(record["pair_rank_beyond_gates"] == 0 for record in node)
    edge = control2_small["inside/raw/inert/edge"]["proteins"]
    assert all(record["pair_rank_beyond_gates_with_protein_node"] == 0 for record in edge)
    assert any(record["pair_rank_beyond_gates"] > 0 for record in edge), "the reactions' gates alone do not span the edge arm's pair"


def test_world_b_plants_every_slot_at_rest_and_multipliers_inside_a_relation(small):
    world, layout, _ = small
    truth = planted_world(world, layout, "B", 3)
    assert torch.allclose(truth["slot_centre"], torch.as_tensor(world.rest[world.slot_compartment], dtype=DTYPE))
    assert float(truth["edge_multiplier"].min()) >= 0.3 and float(truth["edge_multiplier"].max()) <= 1.0
    assert planted_world(world, layout, "B_clean", 3)["edge_multiplier"] is None
    world_a = planted_world(world, layout, "A", 3)
    offsets = world_a["centre"].numpy() - world.reference_rest
    assert (np.abs(offsets) >= 0.5).all() and (np.abs(offsets) <= 1.5).all() and (offsets > 0).any() and (offsets < 0).any()
    assert float(world_a["width"].min()) > WIDTH_LOW and float(world_a["width"].max()) < WIDTH_HIGH


def test_the_planted_head_reads_sparse_supports(small):
    world, layout, _ = small
    head = planted_head(world, layout, planted_gain(), modules=3, symptoms=4, support=5, seed=3)
    assert int((head["gate"] > 0.4).sum(dim=1).max()) == 5
    assert not bool(torch.isin(torch.as_tensor(world.proton_nodes), torch.nonzero(head["gate"] > 0.4)[:, 1]).any())


def test_a_short_fit_runs_and_reports_recovery_drift_and_the_ablation(small):
    base = {"world_seed": 3, "world_size": SMALL, "steps": 4, "learning_rate": 0.05, "gain_learning_rate": 0.02, "held_out_share": 0.25,
            "labels": "bernoulli", "head_gate": "free", "edge_gates": "off"}
    run = control3_run({**base, "world": "A", "arm": "inside/raw/live/edge"})
    run["by_group"] = control3_aggregate(run)
    assert np.isfinite([run["train_loss"], run["held_out_loss"], run["held_out_loss_centres_at_rest"], run["held_out_loss_planted_model"]]).all()
    assert {"side_of_rest_accuracy", "median_abs_width_error", "median_abs_slope_error"} <= set(run["by_group"]["one"])
    null = control3_run({**base, "world": "B", "arm": "post_loop/raw/inert/own_field", "head_gate": "fixed", "edge_gates": "on"})
    null["by_group"] = control3_aggregate(null)
    assert all(slot["planted_offset"] == 0.0 for slot in null["slots"])
    assert "median_abs_fitted_offset_from_rest" in null["by_group"]["one"]
    lines = summarise_control3({"runs": [run, null]})
    assert any(line.startswith("| inside/raw/live/edge | one |") for line in lines)
    # a fit that ends non-finite has no side of rest and is counted, not read as wrong
    broken = {**run, "proteins": [{**protein, "fitted_centre": math.nan} for protein in run["proteins"]],
              "slots": [{**slot, "fitted_offset": math.nan} for slot in run["slots"]]}
    assert control3_aggregate(broken)["one"]["side_of_rest_accuracy"] is None
    assert not finite_fit(broken) and finite_fit(run)
    row = next(line for line in summarise_control3({"runs": [broken]}) if line.startswith("| inside/raw/live/edge | one |"))
    assert "| 1 of 1 |" in row


def test_control3_keeps_each_fit_on_disk_and_reads_it_back_instead_of_fitting_again(tmp_path):
    tasks = control3_tasks([3], steps=2, learning_rate=0.05, gain_learning_rate=0.02, held_out_share=0.25,
                           arms=[ARM_BY_NAME["post_loop/raw/inert/own_field"]], expected_labels=False, world_size=SMALL)[:2]
    first = run_control3(tasks, parts_directory=tmp_path)
    assert len(list(tmp_path.glob("run_*.json"))) == 2 and all("code_version" in run for run in first["runs"])
    second = run_control3(tasks, parts_directory=tmp_path)
    assert [run["seconds"] for run in second["runs"]] == [run["seconds"] for run in first["runs"]]  # read back, not fitted again
    assert [(run["world"], run["head_gate"]) for run in second["runs"]] == [(task["world"], task["head_gate"]) for task in tasks]


def test_the_control2_summary_has_a_row_per_arm_and_group(control2_small, small):
    world, _, _ = small
    configurations = []
    for name, configuration in control2_small.items():
        configurations.append({**configuration, "world_seed": 3, "head": "untrained", "by_group": control2_aggregate(configuration["proteins"])})
    lines = summarise_control2({"configurations": configurations})
    assert sum(line.startswith("| post_loop/raw/inert/own_field |") for line in lines) == 3
    table = [line for line in lines if line.startswith("|")]
    assert len({line.count("|") for line in table}) == 1  # every row has the header's columns


def test_the_input_is_the_perturbation_sign_at_its_genes(small):
    world, _, _ = small
    u = world_input(world)
    for row in (0, 1, world.num_perturbations - 1):
        for gene, sign in zip(world.perturbation_genes[row], world.perturbation_signs[row]):
            if gene >= 0:
                assert float(u[gene, row]) == sign
        assert int((u[:, row] != 0).sum()) == int((world.perturbation_genes[row] >= 0).sum())
