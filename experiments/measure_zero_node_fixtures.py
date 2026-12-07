"""Where the root-finder of decision 9.157 leaves a node whose settled value is zero, by parameter format, solve
format, absolute tolerance and Anderson memory; and how far its settled state is from the fixed point on item 7's chain.

An engineering measurement, for the numbers of docs/drafts/root_finder_registration_draft.md, part 2; nothing here reads
a number for a decision. The two zero-node fixtures are those of tests/test_linear_response_root_finder.py:
zero_node_encoder, whose node 3 is zero only for gain_a = gain_b ** 2 exactly (so not under float32 gains), and
exact_zero_encoder, whose node 3 is zero for whatever gains the parameters hold (two routes multiplying the same gains in
another order). The chain is the six-node chain of
tests/test_linear_response_encoder.py::test_the_propagation_runs_to_a_fixed_point_and_reports_the_rounds_it_took, its
settled state compared with 2,000 damped rounds in float64. The settle tolerance and damping here are the provisional
2 December 2026 values (rtol 1e-3, damping 0.5), pinned so this reproduces part 2's history; the owner ruled rtol and
atol 1e-12 and no damping for the encoder on 7 December 2026.

Usage, from the repository root:
  PYTHONPATH=. python experiments/measure_zero_node_fixtures.py --output docs/generated/root_finder_zero_node_fixtures_2026-12-02.json
"""
from __future__ import annotations

import argparse
import datetime
import json
import subprocess
import sys
import warnings
from pathlib import Path

import torch

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPOSITORY_ROOT / "tests"))
from test_linear_response_root_finder import exact_zero_encoder, zero_node_encoder  # noqa: E402

from mechanistic_pathway_learning.models.linear_response_encoder import LinearResponseEncoder  # noqa: E402

FIXTURES = {"zero_node_encoder": (zero_node_encoder, [3, 4, 5, 6]), "exact_zero_encoder": (exact_zero_encoder, [3, 6, 7])}
FORMATS = ((torch.float32, torch.float32), (torch.float32, torch.float64), (torch.float64, torch.float64))  # (parameters, solve)


def name(dtype: torch.dtype) -> str:
    return str(dtype).split(".")[1]


def fixture_rows(absolute_tolerances: list[float], memories: list[int]) -> list[dict]:
    rows = []
    for fixture, (build, zero_nodes) in FIXTURES.items():
        for parameters, solve in FORMATS:
            for absolute in absolute_tolerances:
                for memory in memories:
                    encoder = build(parameters, fixed_point_tolerance=1e-3, damping=0.5, fixed_point_absolute_tolerance=absolute, solve_dtype=solve, anderson_memory=memory)
                    with warnings.catch_warnings(record=True) as caught, torch.no_grad():
                        warnings.simplefilter("always", RuntimeWarning)
                        settled = encoder.response(torch.tensor([[0]]), torch.tensor([[[1.0, 1.0]]], dtype=parameters))[0]
                    rows.append({"fixture": fixture, "parameters": name(parameters), "solve": name(solve), "atol": absolute,
                                 "anderson_memory": memory, "settled": encoder.propagation_settled,
                                 "map_evaluations": encoder.propagation_steps_taken, "warnings": len(caught),
                                 "node_3": float(settled[3].abs().max()), "largest_zero_node": float(settled[zero_nodes].abs().max())})
    return rows


def chain(**overrides) -> LinearResponseEncoder:
    torch.manual_seed(0)
    return LinearResponseEncoder(num_graph_nodes=6, relation_types=["activates"], edge_source=torch.tensor([0, 1, 2, 3, 4]),
                                 edge_target=torch.tensor([1, 2, 3, 4, 5]), edge_relation=torch.zeros(5, dtype=torch.long),
                                 edge_sign=torch.ones(5), node_features=torch.eye(6), node_state_dim=4, **overrides)


def chain_rows() -> list[dict]:
    seed, injection = torch.tensor([[0]]), torch.tensor([[[1.0, 1.0]]])
    with torch.no_grad():
        converged = chain(fixed_point_tolerance=None, damping=0.5).double().response(seed, injection.double(), num_steps=2000)
    rows = []
    for solve in (torch.float64, torch.float32):
        encoder = chain(solve_dtype=solve, fixed_point_tolerance=1e-3, damping=0.5)
        with torch.no_grad():
            settled = encoder.response(seed, injection).double()
        distance = (settled - converged).abs()
        rows.append({"parameters": "float32", "solve": name(solve), "map_evaluations": encoder.propagation_steps_taken,
                     "relative_distance_whole_state": float(torch.linalg.vector_norm(settled - converged) / torch.linalg.vector_norm(converged)),
                     "largest_relative_distance_at_a_node": float((distance / converged.abs()).max())})
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--absolute-tolerances", nargs="+", type=float, default=[1e-12, 1e-10, 1e-9, 1e-8, 1e-7])
    parser.add_argument("--anderson-memories", nargs="+", type=int, default=[5, 0])
    parser.add_argument("--output", type=Path, default=None)
    arguments = parser.parse_args()
    torch.set_num_threads(1)
    record = {"what": "where the root-finder leaves a zero node, and the item-7 chain's distance from its fixed point (experiments/measure_zero_node_fixtures.py)",
              "date": datetime.date.today().isoformat(),
              "code": subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=REPOSITORY_ROOT, capture_output=True, text=True).stdout.strip(),
              "torch": torch.__version__, "settings": "rtol 1e-3 and damping 0.5 (the provisional 2 December 2026 values; the owner ruled 1e-12 and no damping on 7 December), caps at their defaults; atol and memory as listed",
              "zero_node_fixtures": fixture_rows(arguments.absolute_tolerances, arguments.anderson_memories),
              "item_7_chain": chain_rows()}
    for row in record["zero_node_fixtures"] + record["item_7_chain"]:
        print(row)
    if arguments.output is not None:
        arguments.output.write_text(json.dumps(record, indent=1) + "\n")


if __name__ == "__main__":
    main()
