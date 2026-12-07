"""What the settled-sign bottleneck (decisions 4.12, 4.12b and 8.3; BOTTLENECK_ROUTE_SIGNS in
mechanistic_pathway_learning/models/linear_response_encoder.py) costs beside the registered unsigned one, in time and in
cache, measured on a synthetic graph this script generates, not on a project graph.

The graph is random and signed: every node has the same expected out-degree, a share of the edges is inhibitory (sign
-1) and a share is on the unsigned relation binds, whose sign the learned gain carries. Each cell class weights every
node with a draw from [0, 1], a share of them 0. The perturbations are single-seed activations, the knockouts of the
same seeds, and two-seed perturbations of mixed sign, so the signed cache's keys (a seed set with its signs) outnumber
the unsigned cache's (a seed set) by the knockouts.

Measured, for each rule: the time of one uncached pass over the batch (the tables alone), the time of a forward pass
with the cache cold and with it warm, the number of cache entries and their bytes, and how many node-channel entries of
the response differ between the two rules. Each time is the median of --repeats runs, the two rules alternating so that
a change in the machine's load falls on both; torch runs on --threads threads (1 by default, since several threads on a
loaded machine made single operations hundreds of times slower on 7 December 2026), and the load average is recorded. Nothing here reads a project graph, so the numbers say what the arithmetic
costs at the size given and nothing about the model's predictions.

Usage, from the repository root:
  PYTHONPATH=. python experiments/measure_settled_sign_bottleneck_cost.py --nodes 5000 --edges 20000 --classes 11 --output <path>.json
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import statistics
import time

import torch

from mechanistic_pathway_learning.models.linear_response_encoder import LinearResponseEncoder

RELATIONS = ["activates", "inhibits", "binds"]


def synthetic_graph(num_nodes: int, num_edges: int, inhibitory_share: float, binds_share: float, generator: torch.Generator) -> dict:
    """Random directed edges without self-loops or repeats, each on activates (+1), inhibits (-1) or binds (+1, the gain
    carrying the sign)."""
    source = torch.randint(0, num_nodes, (num_edges * 2,), generator=generator)
    target = torch.randint(0, num_nodes, (num_edges * 2,), generator=generator)
    keep = source != target
    pairs = torch.unique(torch.stack([source[keep], target[keep]]), dim=1)[:, :num_edges]
    pairs = pairs[:, torch.randperm(pairs.shape[1], generator=generator)]
    draw = torch.rand(pairs.shape[1], generator=generator)
    relation = torch.where(draw < binds_share, 2, torch.where(draw < binds_share + inhibitory_share, 1, 0))
    sign = torch.where(relation == 1, -1.0, 1.0)
    return {"source": pairs[0], "target": pairs[1], "relation": relation, "sign": sign}


def build_encoder(graph: dict, num_nodes: int, class_weights: torch.Tensor, route_sign: str, channels_per_cell_class: int) -> LinearResponseEncoder:
    torch.manual_seed(0)
    return LinearResponseEncoder(
        num_nodes, RELATIONS, edge_source=graph["source"], edge_target=graph["target"], edge_relation=graph["relation"],
        edge_sign=graph["sign"], node_features=torch.zeros(num_nodes, 1), node_state_dim=4, cell_class_weights=class_weights,
        channels_per_cell_class=channels_per_cell_class, bottleneck_route_sign=route_sign)


def perturbations(num_nodes: int, num_single: int, num_mixed: int, generator: torch.Generator) -> tuple[torch.Tensor, torch.Tensor]:
    """num_single activations, the knockouts of the same seeds, and num_mixed two-seed perturbations of opposite signs."""
    single = torch.randint(0, num_nodes, (num_single,), generator=generator)
    mixed = torch.randint(0, num_nodes, (num_mixed, 2), generator=generator)
    index = torch.full((2 * num_single + num_mixed, 2), -1, dtype=torch.long)
    sign_and_magnitude = torch.ones((2 * num_single + num_mixed, 2, 2))
    index[:num_single, 0] = single
    index[num_single : 2 * num_single, 0] = single
    sign_and_magnitude[num_single : 2 * num_single, 0, 0] = -1.0
    index[2 * num_single :] = mixed
    sign_and_magnitude[2 * num_single :, 1, 0] = -1.0
    return index, sign_and_magnitude


def timed(function) -> tuple[float, object]:
    start = time.perf_counter()
    result = function()
    return time.perf_counter() - start, result


def cache_bytes(cache: dict) -> int:
    return int(sum(tensor.numel() * tensor.element_size() for tensor in cache.values()))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--nodes", type=int, default=5000)
    parser.add_argument("--edges", type=int, default=20000)
    parser.add_argument("--classes", type=int, default=11, help="cell classes")
    parser.add_argument("--channels-per-cell-class", type=int, default=1)
    parser.add_argument("--inhibitory-share", type=float, default=0.3)
    parser.add_argument("--binds-share", type=float, default=0.1)
    parser.add_argument("--zero-weight-share", type=float, default=0.2, help="share of node-class weights set to 0 (a class that does not express the node)")
    parser.add_argument("--single-seed-perturbations", type=int, default=32)
    parser.add_argument("--mixed-perturbations", type=int, default=16)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--repeats", type=int, default=3, help="timed runs per quantity, the median reported")
    parser.add_argument("--threads", type=int, default=1, help="torch threads")
    parser.add_argument("--output", default=None, help="JSON path; printed in any case")
    arguments = parser.parse_args()

    torch.set_num_threads(arguments.threads)
    generator = torch.Generator().manual_seed(arguments.seed)
    graph = synthetic_graph(arguments.nodes, arguments.edges, arguments.inhibitory_share, arguments.binds_share, generator)
    class_weights = torch.rand(arguments.nodes, arguments.classes, generator=generator)
    class_weights[torch.rand(arguments.nodes, arguments.classes, generator=generator) < arguments.zero_weight_share] = 0.0
    index, sign_and_magnitude = perturbations(arguments.nodes, arguments.single_seed_perturbations, arguments.mixed_perturbations, generator)

    result = {"measured": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
              "graph": "synthetic, generated by this script from the arguments below (no project graph)",
              "arguments": vars(arguments), "edges_kept": int(graph["source"].shape[0]), "torch": torch.__version__,
              "batch": int(index.shape[0]), "threads": arguments.threads, "load_average_at_start": list(os.getloadavg()), "rules": {}}
    encoders = {route_sign: build_encoder(graph, arguments.nodes, class_weights, route_sign, arguments.channels_per_cell_class)
                for route_sign in ("unsigned", "settled_sign")}
    times: dict[str, dict[str, list[float]]] = {route_sign: {"pass": [], "cold": [], "warm": []} for route_sign in encoders}
    responses = {}
    with torch.no_grad():
        for _ in range(arguments.repeats):
            for route_sign, encoder in encoders.items():
                if route_sign == "unsigned":
                    seconds, _ = timed(lambda: encoder.class_bottleneck(index))
                else:
                    seconds, _ = timed(lambda: encoder.signed_route_bottleneck(index, sign_and_magnitude))
                times[route_sign]["pass"].append(seconds)
                encoder.clear_class_bottleneck_cache()
                seconds, _ = timed(lambda: encoder.response(index, sign_and_magnitude))
                times[route_sign]["cold"].append(seconds)
                seconds, responses[route_sign] = timed(lambda: encoder.response(index, sign_and_magnitude))
                times[route_sign]["warm"].append(seconds)
    for route_sign, encoder in encoders.items():
        cache = encoder.class_bottleneck_cache if route_sign == "unsigned" else encoder.signed_route_bottleneck_cache
        result["rules"][route_sign] = {
            "uncached_pass_seconds": round(statistics.median(times[route_sign]["pass"]), 4),
            "forward_cold_cache_seconds": round(statistics.median(times[route_sign]["cold"]), 4),
            "forward_warm_cache_seconds": round(statistics.median(times[route_sign]["warm"]), 4),
            "cache_entries": len(cache), "cache_bytes": cache_bytes(cache), "propagation_rounds": encoder.propagation_steps_taken,
            "pass_unit": "class" if route_sign == "unsigned" else encoder.signed_route_bottleneck_unit()}
    result["load_average_at_end"] = list(os.getloadavg())
    unsigned, signed = responses["unsigned"], responses["settled_sign"]
    nonzero = unsigned != 0
    result["response_entries_nonzero_under_unsigned"] = int(nonzero.sum())
    result["response_entries_that_differ"] = int((signed != unsigned).sum())
    result["response_entries_zeroed_by_settled_sign"] = int((nonzero & (signed == 0)).sum())
    text = json.dumps(result, indent=2)
    print(text)
    if arguments.output:
        with open(arguments.output, "w") as handle:
            handle.write(text + "\n")


if __name__ == "__main__":
    main()
