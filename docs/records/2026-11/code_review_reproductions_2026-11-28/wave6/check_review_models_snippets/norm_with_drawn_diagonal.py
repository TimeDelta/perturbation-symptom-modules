"""Induced norms of the shared transforms with a drawn diagonal scaled by 50, correct code against the M4 room mutant."""
import sys
import torch
sys.path.insert(0, sys.argv[1])
from tests.test_shared_low_rank_relations import build  # noqa: E402

for diagonal_start in ("zero", "drawn"):
    encoder = build()
    with torch.no_grad():
        if diagonal_start == "drawn":
            encoder.relation_diagonal.normal_()
        encoder.relation_diagonal.mul_(50.0)
        encoder.relation_factor_left.mul_(50.0)
        encoder.relation_factor_right.mul_(50.0)
    identity = torch.eye(32)
    norms = [float(torch.linalg.matrix_norm(encoder.relation_transform(index, 0)(identity), ord=2)) for index in (0, 4, 8, 15, 19)]
    print(diagonal_start, [round(norm, 4) for norm in norms], "stated", encoder.relation_transform_norm_bound())
