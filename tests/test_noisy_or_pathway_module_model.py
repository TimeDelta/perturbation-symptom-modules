"""Tests for the noisy-OR pathway module head."""
import pytest
import torch

from mechanistic_pathway_learning.models.noisy_or_pathway_module_model import (
    HardConcreteNodeGate,
    NoisyOrPathwayModuleHead,
    noisy_or_combination,
)


def test_noisy_or_single_sufficient_module_explains_symptom() -> None:
    module_activation = torch.tensor([[1.0, 0.0, 0.0]])
    link_probability = torch.tensor([[0.999, 0.0], [0.0, 0.0], [0.0, 0.0]])
    leak_probability = torch.tensor([0.0, 0.0])
    symptom_probability = noisy_or_combination(module_activation, link_probability, leak_probability)
    assert symptom_probability[0, 0].item() > 0.99
    assert symptom_probability[0, 1].item() < 1e-5


def test_noisy_or_no_active_module_returns_leak() -> None:
    module_activation = torch.zeros(1, 3)
    link_probability = torch.full((3, 2), 0.9)
    leak_probability = torch.tensor([0.05, 0.2])
    symptom_probability = noisy_or_combination(module_activation, link_probability, leak_probability)
    assert torch.allclose(symptom_probability, leak_probability[None, :], atol=1e-5)


def test_noisy_or_modules_combine_without_interaction_term() -> None:
    # two half-sufficient modules: 1 - (1 - 0.5)(1 - 0.5) = 0.75
    module_activation = torch.tensor([[1.0, 1.0]])
    link_probability = torch.tensor([[0.5], [0.5]])
    leak_probability = torch.tensor([0.0])
    symptom_probability = noisy_or_combination(module_activation, link_probability, leak_probability)
    assert abs(symptom_probability.item() - 0.75) < 1e-5


def test_hard_concrete_gate_shapes_and_range() -> None:
    gate = HardConcreteNodeGate(num_pathway_modules=4, num_graph_nodes=10)
    gate.train()
    sampled = gate()
    assert sampled.shape == (4, 10)
    assert torch.all(sampled >= 0.0) and torch.all(sampled <= 1.0)
    gate.eval()
    evaluation_gate = gate()
    assert torch.all(evaluation_gate >= 0.0) and torch.all(evaluation_gate <= 1.0)
    assert gate.expected_active_node_count().shape == (4,)


def test_head_forward_shapes_and_gradients() -> None:
    batch_size, num_graph_nodes, node_state_dim, num_modules, num_symptoms = 3, 12, 8, 4, 5
    head = NoisyOrPathwayModuleHead(num_graph_nodes, node_state_dim, num_modules, num_symptoms)
    node_state_field = torch.randn(batch_size, num_graph_nodes, node_state_dim, requires_grad=True)
    output = head(node_state_field, relation_index=0)
    assert output.symptom_probability.shape == (batch_size, num_symptoms)
    assert output.module_activation.shape == (batch_size, num_modules)
    assert output.link_probability.shape == (num_modules, num_symptoms)
    assert output.module_support.shape == (num_modules, num_graph_nodes)
    assert torch.all(output.symptom_probability > 0.0) and torch.all(output.symptom_probability < 1.0)
    loss = output.symptom_probability.sum() + head.description_length_penalty()
    loss.backward()
    assert node_state_field.grad is not None
    assert head.support_gate.log_alpha.grad is not None
    assert output.dominant_module_per_perturbation(symptom_index=0).shape == (batch_size,)


def test_the_head_carries_one_relation_and_charges_no_model_cost_for_a_second() -> None:
    """Decision 9.158 (15) removed the relieves links and leaks from the head: run_main_model.py reads relation 0 at
    every call, so a second relation's parameters sat in no loss and never left their starting value, while
    description_length_penalty charged for them. docs/preregistration.md has recorded the removal as registered fact
    since 17 December 2026; the head carried both relations until 26 December 2026."""
    head = NoisyOrPathwayModuleHead(num_graph_nodes=6, node_state_dim=4, num_pathway_modules=2, num_symptoms=3)
    assert head.num_relation_types == 1
    assert head.module_symptom_link_logit.shape == (1, 2, 3)
    assert head.symptom_leak_logit.shape == (1, 3)
    two_relations = NoisyOrPathwayModuleHead(num_graph_nodes=6, node_state_dim=4, num_pathway_modules=2,
                                             num_symptoms=3, num_relation_types=2)
    with torch.no_grad():
        one_cost = float(torch.sigmoid(head.module_symptom_link_logit).sum())
        two_cost = float(torch.sigmoid(two_relations.module_symptom_link_logit).sum())
    assert two_cost == pytest.approx(2.0 * one_cost), "the unread relation doubled the link half of the model cost"


def test_relation_index_selects_separate_link_matrix() -> None:
    """The relation axis still exists for a caller that asks for one, and still selects its own matrix; the head
    simply no longer allocates a second relation by default."""
    head = NoisyOrPathwayModuleHead(num_graph_nodes=6, node_state_dim=4, num_pathway_modules=2, num_symptoms=3,
                                    num_relation_types=2)
    with torch.no_grad():
        head.module_symptom_link_logit[0].fill_(5.0)
        head.module_symptom_link_logit[1].fill_(-5.0)
    assert head.link_probability(0).mean() > 0.9
    assert head.link_probability(1).mean() < 0.1


def test_leak_initialization_reproduces_base_rates_and_off_by_default_bias_silences_modules() -> None:
    torch.manual_seed(0)  # the symmetry-breaking check below compares a sample standard deviation of 18 gates with 0.3
    head = NoisyOrPathwayModuleHead(num_graph_nodes=6, node_state_dim=4, num_pathway_modules=3, num_symptoms=2, initial_readout_bias=-3.0, gate_initial_log_alpha_noise=0.5)
    base_rates = torch.tensor([0.25, 0.4])
    head.initialize_leak_from_base_rates(base_rates)
    assert torch.allclose(head.leak_probability(0), base_rates, atol=1e-6)
    head.eval()
    with torch.no_grad():
        output = head(torch.zeros(2, 6, 4), relation_index=0)  # no perturbation signal in the field
    assert torch.all(output.module_activation < 0.06)  # sigmoid(-3) with nothing to read
    assert torch.allclose(output.symptom_probability, 1.0 - (1.0 - base_rates) * torch.prod(1.0 - output.module_activation[:, :, None] * output.link_probability[None], dim=1), atol=1e-6)
    assert head.support_gate.log_alpha.std() > 0.3  # symmetry between modules is broken at initialization


def test_expected_gate_matches_the_mean_of_training_samples_and_exceeds_the_louizos_gate_when_fractional() -> None:
    torch.manual_seed(0)
    gate = HardConcreteNodeGate(num_pathway_modules=1, num_graph_nodes=3, initial_log_alpha=0.0, initial_log_alpha_noise=0.0)
    with torch.no_grad():
        gate.log_alpha.copy_(torch.tensor([[-2.3, 0.0, 2.0]]))
    gate.train()
    monte_carlo_mean = torch.stack([gate() for _ in range(20_000)]).mean(dim=0)
    expected = gate.expected_gate()
    assert torch.allclose(expected, monte_carlo_mean, atol=0.01)
    # at log_alpha -2.3 the training gate averages about 0.11 while the Louizos test-time estimator gives about 0.009
    assert expected[0, 0].item() > 5 * gate.louizos_test_time_gate()[0, 0].item()


def test_eval_mode_gate_is_the_expected_training_gate_and_time_scale_groups_are_links_leaks_biases_and_gates() -> None:
    gate = HardConcreteNodeGate(num_pathway_modules=2, num_graph_nodes=5)
    gate.eval()
    assert torch.equal(gate(), gate.expected_gate())
    head = NoisyOrPathwayModuleHead(num_graph_nodes=5, node_state_dim=3, num_pathway_modules=2, num_symptoms=2)
    groups = head.time_scale_parameter_groups()
    assert [id(parameter) for parameter in groups["links"]] == [id(head.module_symptom_link_logit)]
    assert [id(parameter) for parameter in groups["leaks"]] == [id(head.symptom_leak_logit)]
    assert [id(parameter) for parameter in groups["module_biases"]] == [id(head.module_readout_bias)]
    assert [id(parameter) for parameter in groups["gates"]] == [id(head.support_gate.log_alpha)]


def test_gates_no_field_reaches_close_at_a_speed_set_by_the_learning_rate_not_the_penalty_coefficient() -> None:
    """The mechanism behind the diffuse supports of docs/generated/b6_module_diagnosis.md: with a zero field the only gradient on a
    gate is the sparsity penalty's, and Adam normalises it, so a coefficient 1000 times larger closes the gates no
    faster (while the gradient stays well above Adam's epsilon); at the main learning rate the gate travels about one learning rate per step, and a gate time scale 25 times
    faster moves it much further (less than 25 times, since the penalty gradient shrinks as the gate closes and Adam's
    second-moment average remembers the larger early gradients)."""
    steps = 200

    def median_travel(gate_learning_rate: float, coefficient: float) -> float:
        torch.manual_seed(0)
        head = NoisyOrPathwayModuleHead(num_graph_nodes=50, node_state_dim=3, num_pathway_modules=2, num_symptoms=2, gate_initial_log_alpha_noise=0.0)
        optimizer = torch.optim.Adam(head.time_scale_parameter_groups()["gates"], lr=gate_learning_rate)
        zero_field = torch.zeros(4, 50, 3)
        for _ in range(steps):
            optimizer.zero_grad()
            loss = torch.nn.functional.binary_cross_entropy(head(zero_field).symptom_probability, torch.zeros(4, 2)) + coefficient * head.description_length_penalty(node_cost=10.0)  # about ln(number of nodes), as in the training loop
            loss.backward()
            optimizer.step()
        return float(-1.0 - head.support_gate.log_alpha.detach().median())

    main_rate_travel = median_travel(0.002, 1e-6)
    assert 0.9 * 0.002 * steps < main_rate_travel <= 1.05 * 0.002 * steps  # slightly above one rate per step while the gradient grows towards log-alpha -1.6
    assert abs(median_travel(0.002, 1e-3) - main_rate_travel) < 0.02 * main_rate_travel
    assert median_travel(0.05, 1e-6) > 10 * main_rate_travel


def test_degree_offset_makes_the_leak_depend_on_the_covariate_and_starts_neutral() -> None:
    torch.manual_seed(0)
    head = NoisyOrPathwayModuleHead(num_graph_nodes=6, node_state_dim=4, num_pathway_modules=2, num_symptoms=3, degree_offset=True)
    head.initialize_leak_from_base_rates(torch.tensor([0.2, 0.3, 0.4]))
    head.eval()  # deterministic gates, so two passes differ only through the covariate
    field = torch.randn(2, 6, 4)
    covariate = torch.tensor([-1.0, 2.0])
    with torch.no_grad():
        without_covariate = head(field).symptom_probability
        with_covariate = head(field, perturbation_covariate=covariate).symptom_probability
        assert torch.allclose(without_covariate, with_covariate)  # zero slope at initialisation
        head.leak_covariate_slope.fill_(1.0)
        leaks = head(field, perturbation_covariate=covariate).leak_probability
    assert leaks.shape == (2, 3)
    assert torch.all(leaks[1] > leaks[0])  # higher degree, higher leak for every symptom once the shared slope is positive
    assert head.leak_covariate_slope.shape == (1,)  # one slope per relation, shared by the symptoms; one relation since 9.158 (15)
    assert head.leak_covariate_slope is not None
    assert NoisyOrPathwayModuleHead(num_graph_nodes=6, node_state_dim=4, num_pathway_modules=2, num_symptoms=3).leak_covariate_slope is None


def test_noisy_or_head_returns_log_probabilities_consistent_with_its_probabilities() -> None:
    import torch

    from mechanistic_pathway_learning.models.noisy_or_pathway_module_model import NoisyOrPathwayModuleHead

    torch.manual_seed(0)
    head = NoisyOrPathwayModuleHead(num_graph_nodes=6, node_state_dim=4, num_pathway_modules=3, num_symptoms=2)
    output = head(torch.randn(5, 6, 4))
    assert torch.allclose(torch.exp(output.symptom_log_probability), output.symptom_probability, atol=1e-6)
    assert torch.allclose(torch.exp(output.symptom_log_complement), 1.0 - output.symptom_probability, atol=1e-6)


# Entry nodes (drug and allele nodes) are never module support: the owner, 20 November 2026, "make sure that the module
# growing excludes drug nodes", "Alleles too", with graph.drug_entry_nodes.ENTRY_NODE_TYPES as the rule.

def _gate_excluding(nodes_excluded: list[int], num_modules: int = 3, num_nodes: int = 6) -> HardConcreteNodeGate:
    mask = torch.zeros(num_nodes, dtype=torch.bool)
    mask[nodes_excluded] = True
    return HardConcreteNodeGate(num_modules, num_nodes, initial_log_alpha=2.0, excluded_node_mask=mask)


def test_an_excluded_node_has_a_zero_gate_in_training_in_evaluation_and_under_louizos():
    gate = _gate_excluding([1, 4])
    gate.train()
    for _ in range(20):
        assert torch.all(gate()[:, [1, 4]] == 0.0)
    gate.eval()
    assert torch.all(gate()[:, [1, 4]] == 0.0)
    assert torch.all(gate.louizos_test_time_gate()[:, [1, 4]] == 0.0)
    assert torch.all(gate.expected_gate()[:, [0, 2, 3, 5]] > 0.0), "the other nodes keep their gates"


def test_an_excluded_node_counts_nothing_towards_description_length():
    excluded = _gate_excluding([1, 4])
    unrestricted = HardConcreteNodeGate(3, 6, initial_log_alpha=2.0)
    with torch.no_grad():
        unrestricted.log_alpha.copy_(excluded.log_alpha)
    count_excluded = excluded.expected_active_node_count()
    count_all = unrestricted.expected_active_node_count()
    # the same parameters, so the difference is exactly what the two excluded nodes would have counted
    kept = HardConcreteNodeGate(3, 2, initial_log_alpha=2.0)
    with torch.no_grad():
        kept.log_alpha.copy_(excluded.log_alpha[:, [1, 4]])
    assert torch.allclose(count_all - count_excluded, kept.expected_active_node_count())
    assert torch.all(count_excluded < count_all)


def test_a_module_cannot_read_a_field_placed_only_on_an_excluded_node():
    num_nodes = 5
    mask = torch.zeros(num_nodes, dtype=torch.bool)
    mask[2] = True
    head = NoisyOrPathwayModuleHead(num_nodes, node_state_dim=4, num_pathway_modules=2, num_symptoms=3, excluded_node_mask=mask)
    head.eval()
    field_on_entry_node = torch.zeros(1, num_nodes, 4)
    field_on_entry_node[0, 2] = 10.0
    no_field = torch.zeros(1, num_nodes, 4)
    assert torch.allclose(head.module_activation(field_on_entry_node), head.module_activation(no_field))


def test_the_exclusion_mask_leaves_the_saved_state_dict_unchanged():
    with_mask = _gate_excluding([0])
    without_mask = HardConcreteNodeGate(3, 6, initial_log_alpha=2.0)
    assert set(with_mask.state_dict()) == set(without_mask.state_dict())


def test_an_exclusion_mask_of_the_wrong_length_is_refused():
    import pytest
    with pytest.raises(ValueError):
        HardConcreteNodeGate(2, 5, excluded_node_mask=torch.zeros(4, dtype=torch.bool))


def test_the_expected_gate_quadrature_floors_at_zero_in_the_far_tail() -> None:
    """Pins the floor the docstring records, so it is a known property and not a surprise: below about
    log_alpha -6.44 the 64-point midpoint quadrature returns exactly 0.0 while the closed form behind
    expected_active_node_count still reads a small positive probability. No caller tests the gate against zero
    (diagnose_module_supports thresholds it), and this test exists so that one cannot start to without noticing."""
    import math

    import torch

    from mechanistic_pathway_learning.models.noisy_or_pathway_module_model import (
        HARD_CONCRETE_STRETCH_HIGH,
        HARD_CONCRETE_STRETCH_LOW,
        HardConcreteNodeGate,
    )

    gate = HardConcreteNodeGate(num_pathway_modules=1, num_graph_nodes=4, initial_log_alpha=0.0)
    with torch.no_grad():
        gate.log_alpha.copy_(torch.tensor([[-6.0, -6.4, -6.5, -8.0]]))
    expected = gate.expected_gate()[0]
    assert float(expected[0]) > 0.0 and float(expected[1]) > 0.0, "above the floor the tail is resolved"
    assert float(expected[2]) == 0.0 and float(expected[3]) == 0.0, "below it every quadrature point clamps to zero"

    shift = float(gate.temperature) * math.log(-HARD_CONCRETE_STRETCH_LOW / HARD_CONCRETE_STRETCH_HIGH)
    probability_nonzero = torch.sigmoid(gate.log_alpha - shift)[0]
    assert float(probability_nonzero[3]) > 0.0, "the closed form disagrees with the quadrature in the far tail"
