"""F5 check: the largest induced 2-norm of the shared_low_rank relation transforms against relation_transform_norm_bound(),
and the test's diagonal-only assertion at a nonzero diagonal. Uses the test file's own build()."""
import sys, torch
sys.path.insert(0, "tests")
from test_shared_low_rank_relations import build
from mechanistic_pathway_learning.models.relational_message_passing_encoder import DEFAULT_RELATION_NORM_BOUND

encoder = build()
with torch.no_grad():
    encoder.relation_diagonal.normal_().mul_(50.0)
    encoder.relation_factor_left.mul_(50.0)
    encoder.relation_factor_right.mul_(50.0)
identity = torch.eye(32)
largest = max(float(torch.linalg.matrix_norm(encoder.relation_transform(index, 0)(identity), ord=2)) for index in range(encoder.relation_diagonal.shape[0]))
print("largest induced norm over every relation:", round(largest, 6), " relation_transform_norm_bound():", encoder.relation_transform_norm_bound())
print("largest self-weight norm:", round(float(torch.linalg.matrix_norm(encoder.bounded_self_weight(0), ord=2)), 6) if encoder.self_weight.abs().sum() else None)
messages = torch.randn(5, 32)
plain = encoder.relation_transform(15, 0)(messages)
as_the_test_states = messages * (DEFAULT_RELATION_NORM_BOUND * torch.tanh(encoder.relation_diagonal[15]))
as_the_code_scales = messages * (0.5 * DEFAULT_RELATION_NORM_BOUND * torch.tanh(encoder.relation_diagonal[15]))
print("test's assertion (bound 0.9) at a nonzero diagonal:", bool(torch.allclose(plain, as_the_test_states)),
      "; with half the bound:", bool(torch.allclose(plain, as_the_code_scales)))
print("relation_diagonal at construction is all zero:", bool((build().relation_diagonal == 0).all()))
