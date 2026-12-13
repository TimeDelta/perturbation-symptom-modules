"""Message passing at a fixed point: the perturbed batch and the unperturbed reference are stopped separately, so the
difference field carries h_ref(t_batch) - h_ref(t_ref), which depends on the batch and not on the perturbation.

Random toy graph, default initialisation, shared_low_rank, tolerance 1e-3 (the trainer's default)."""
import torch
from mechanistic_pathway_learning.models.relational_message_passing_encoder import RelationalMessagePassingEncoder

torch.manual_seed(1)
num_nodes, num_relations, dim = 40, 2, 8
edges = torch.randint(0, num_nodes, (2, 160))
edge_relation = torch.randint(0, num_relations, (160,))
adjacencies = RelationalMessagePassingEncoder.build_relation_adjacencies(edges, edge_relation, num_nodes, num_relations)


def build(tolerance, rounds):
    torch.manual_seed(2)
    return RelationalMessagePassingEncoder(num_nodes, num_relations, dim, relation_parameterisation="shared_low_rank",
                                           factorised_relation_indices=(0, 1), fixed_point_tolerance=tolerance,
                                           max_message_passing_rounds=rounds)


def rounds_of(encoder, index, injection):
    encoder.forward(index, injection, relation_adjacencies=adjacencies)
    return encoder.rounds_taken


encoder = build(1e-3, 60)
tight = build(1e-12, 2000)  # same parameters, run to a tight fixed point: the reference answer
a_index, a_injection = torch.tensor([[3]]), torch.tensor([[[1.0, 1.0]]])
b_index, b_injection = torch.tensor([[17]]), torch.tensor([[[-1.0, 5.0]]])
together_index, together_injection = torch.cat([a_index, b_index]), torch.cat([a_injection, b_injection])
with torch.no_grad():
    alone = encoder.perturbation_difference_field(a_index, a_injection, adjacencies)[0]
    print("rounds: A alone", rounds_of(encoder, a_index, a_injection), "| A with B", rounds_of(encoder, together_index, together_injection),
          "| reference", rounds_of(encoder, torch.full((1, 1), -1), torch.zeros(1, 1, 2)))
    with_b = encoder.perturbation_difference_field(together_index, together_injection, adjacencies)[0]
    exact = tight.perturbation_difference_field(a_index, a_injection, adjacencies)[0]
print("norm of A's difference field, tight fixed point:", float(exact.norm()))
print("norm of A's difference field at tolerance 1e-3, alone:", float(alone.norm()), " with B in the batch:", float(with_b.norm()))
print("A alone minus A with B:", float((alone - with_b).norm()))
print("A alone minus tight:", float((alone - exact).norm()), " A with B minus tight:", float((with_b - exact).norm()))
