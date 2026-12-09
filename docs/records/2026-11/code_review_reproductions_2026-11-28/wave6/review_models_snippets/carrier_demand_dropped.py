"""set_bottleneck_edge_demand_from_edges keys the caller's graph relation, but a carrier edge sits in the bottleneck
adjacency under cosubstrate_of / coproduct_of, so its stated coefficient never matches and its demand stays 1.

Toy: node 0 a carrier, node 3 a main substrate, node 1 a reaction, node 2 its product. Edges 0 -> 1 substrate_of
(carrier, coefficient 2), 3 -> 1 substrate_of (main, coefficient 3), 1 -> 2 product_of (coefficient 1)."""
import torch
from mechanistic_pathway_learning.models.linear_response_encoder import LinearResponseEncoder

relation_types = ["substrate_of", "product_of"]
edge_source = torch.tensor([0, 3, 1])
edge_target = torch.tensor([1, 1, 2])
edge_relation = torch.tensor([0, 0, 1])
edge_sign = torch.tensor([1.0, 1.0, 1.0])
coefficients = torch.tensor([2.0, 3.0, 1.0])
cofactor_edges = torch.tensor([True, False, False])
encoder = LinearResponseEncoder(4, relation_types, edge_source, edge_target, edge_relation, edge_sign, torch.ones(4, 1), 2,
                                cofactor_edges=cofactor_edges, normalisation="total_in_degree",
                                cell_class_weights=torch.ones(4, 1))
counts = encoder.set_bottleneck_edge_demand_from_edges(edge_source, edge_target, edge_relation, coefficients)
print("relations in stack order:", encoder.relation_names)
for source, target, relation, demand in zip(encoder.bottleneck_edge_source.tolist(), encoder.bottleneck_edge_target.tolist(),
                                            encoder.bottleneck_edge_relation.tolist(), encoder.bottleneck_edge_demand.tolist()):
    print(f"  {source} -> {target} under {encoder.relation_names[relation]:16s} demand {demand}")
print("counts:", counts)
