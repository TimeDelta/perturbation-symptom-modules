"""Message passing, shared_low_rank, fixed point: the conjunction (member_of) messages sit outside the bound.

Two nodes, a gene g and a complex c. Relation 0 ("activates") g -> c and c -> g; relation 1 ("member_of") g -> c.
The per-node divisor counts only the stacked relations, so c receives 0.45 * (activates from g) + 0.45 * min(member g)
+ 0.45 * self, a Lipschitz constant of 1.35 at c, and the 2x2 linearisation has spectral radius 1.086 > 1.
"""
import torch
from mechanistic_pathway_learning.models.relational_message_passing_encoder import RelationalMessagePassingEncoder

torch.manual_seed(0)
num_nodes, dim = 2, 1
encoder = RelationalMessagePassingEncoder(num_nodes, 2, dim, relation_parameterisation="shared_low_rank",
                                          fixed_point_tolerance=1e-3, max_message_passing_rounds=60,
                                          factorised_relation_indices=(), conjunction_relation_indices=(1,),
                                          conjunction_aggregation="minimum")
with torch.no_grad():
    encoder.relation_diagonal.fill_(20.0)   # tanh -> 1, so each relation transform sits at its share 0.45
    encoder.self_weight.fill_(1.0)          # spectral clamp brings it to 0.45
    encoder.layer_bias.fill_(0.1)  # a nonzero fixed point, so the relative-change rule can fire
    encoder.perturbation_injection.weight.fill_(1.0)
    encoder.perturbation_injection.bias.zero_()
edge_index = torch.tensor([[0, 1, 0], [1, 0, 1]])          # g->c activates, c->g activates, g->c member_of
edge_relation = torch.tensor([0, 0, 1])
adjacencies = RelationalMessagePassingEncoder.build_relation_adjacencies(edge_index, edge_relation, num_nodes, 2)
index = torch.tensor([[0]])
sign_and_magnitude = torch.tensor([[[1.0, 1.0]]])
field = encoder.forward(index, sign_and_magnitude, relation_adjacencies=adjacencies)
print("rounds taken", encoder.rounds_taken, "of cap", encoder.max_message_passing_rounds)
print("field after the cap", field.flatten().tolist())
jacobian = torch.tensor([[0.45, 0.45], [0.9, 0.45]])
print("spectral radius of the linearised update", float(torch.linalg.eigvals(jacobian).abs().max()))

# control: the same graph and parameters with the member_of edge aggregated as an ordinary stacked relation
# (conjunction_aggregation "mean"), where the divisor counts it: the iteration settles
torch.manual_seed(0)
control = RelationalMessagePassingEncoder(num_nodes, 2, dim, relation_parameterisation="shared_low_rank",
                                          fixed_point_tolerance=1e-3, max_message_passing_rounds=60,
                                          factorised_relation_indices=(), conjunction_relation_indices=(1,),
                                          conjunction_aggregation="mean")
with torch.no_grad():
    control.relation_diagonal.fill_(20.0); control.self_weight.fill_(1.0); control.layer_bias.fill_(0.1)
    control.perturbation_injection.weight.fill_(1.0); control.perturbation_injection.bias.zero_()
control_field = control.forward(index, sign_and_magnitude, relation_adjacencies=adjacencies)
print("control (member_of in the divisor): rounds taken", control.rounds_taken, "field", control_field.flatten().tolist())
