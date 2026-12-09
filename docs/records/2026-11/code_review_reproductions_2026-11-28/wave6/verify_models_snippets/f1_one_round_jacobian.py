"""F1 check, independent of the reviewer's script: the one-round Jacobian of the shared_low_rank update, read by
autograd from the encoder's own propagate (one round, no tolerance), under each conjunction aggregation.

Graph: three nodes, gene a, gene b, complex c. activates a -> c, activates c -> a; member_of a -> c and b -> c.
Every transform at its bound (diagonal tanh(20)), self weight clamped to its share, no bias (so the field is linear
around a positive state and relu passes it)."""
import torch
from mechanistic_pathway_learning.models.relational_message_passing_encoder import RelationalMessagePassingEncoder

def one_round_jacobian(aggregation):
    torch.manual_seed(0)
    encoder = RelationalMessagePassingEncoder(3, 2, 1, relation_parameterisation="shared_low_rank", fixed_point_tolerance=None,
                                              num_message_passing_layers=1, factorised_relation_indices=(),
                                              conjunction_relation_indices=(1,), conjunction_aggregation=aggregation)
    with torch.no_grad():
        encoder.relation_diagonal.fill_(20.0); encoder.self_weight.fill_(1.0); encoder.layer_bias.zero_()
    edge_index = torch.tensor([[0, 2, 0, 1], [2, 0, 2, 2]])
    edge_relation = torch.tensor([0, 0, 1, 1])
    adjacencies = RelationalMessagePassingEncoder.build_relation_adjacencies(edge_index, edge_relation, 3, 2)
    def round_once(state_vector):
        return encoder.propagate(state_vector.view(1, 3, 1), adjacencies).view(3)
    state = torch.tensor([1.0, 2.0, 1.5])  # positive, so relu is the identity and a is the scarcer member
    jacobian = torch.autograd.functional.jacobian(round_once, state)
    return jacobian

for aggregation in ("minimum", "soft_minimum", "mean"):
    jacobian = one_round_jacobian(aggregation)
    print(aggregation, "one-round Jacobian rows (a, b, c):", [[round(float(x), 4) for x in row] for row in jacobian])
    print("   infinity norm (max row sum)", round(float(jacobian.abs().sum(1).max()), 4),
          " spectral radius", round(float(torch.linalg.eigvals(jacobian).abs().max()), 4))
