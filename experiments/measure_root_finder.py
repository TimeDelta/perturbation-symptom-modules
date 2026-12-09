"""The root-finder of decision 9.157 against the damped iteration it replaced: outputs, iterations, time and memory.

An engineering measurement for the build of decision 9.157 (amendment item 40 (4), 37f (7)); nothing here interprets a
number for a decision. The linear-response encoder's forward pass now finds its fixed point by Anderson mixing from rest
with a per-node settle test and differentiates it implicitly (models/root_finder.py,
LinearResponseEncoder.solve_to_the_fixed_point). Before the build it repeated the damped round from h(0) = u until the
relative change of the whole batch's state, in the Frobenius norm, fell below 1e-3, at most 60 rounds, and autograd kept
every round. This script builds both on one graph with the same parameters and reports, per setting:

  - outputs: each solver's response against a float64 reference solved far past either tolerance (the largest
    absolute difference, the largest relative difference over the nodes whose reference exceeds a floor, and how many
    (column, node) entries each puts on the other side of decision 9.158 (3)'s reach threshold of 1e-10), and the two
    solvers against each other;
  - iterations: the damped rounds, and the root-finder's map evaluations (Anderson mixing, then the fallback) and its
    adjoint solve's evaluations;
  - time: wall seconds of a forward pass alone (no gradient) and of a forward and backward pass;
  - memory: the rise of the process's peak resident memory over its resident memory just before a forward and backward
    pass (the peak reset through /proc/self/clear_refs, so it is Linux only), each measured in a fresh subprocess, so
    that one solver's peak does not hide the other's: the damped iteration, and the root-finder solving in each format
    of --memory-solve-dtypes.

The formats. The parameters are in float32, as the trainer runs them, and --solve-dtypes sets the format the
root-finder solves in (solve_dtype; float64 is the default since the owner's ruling of 2 December 2026, "Running to a
fixed point" in the encoder). The damped iteration before the build runs in float32, as every run before the build did,
and the reference is the whole encoder in float64. History: the two earlier runs of 2 December 2026
(docs/generated/root_finder_measurement_init_gains_2026-12-02.json and ..._gain085_2026-12-02.json, whose code field names
the commit they ran) predate solve_dtype; their --dtypes built the whole encoder, parameters included, in each format,
and measured memory in float32 only.

The encoder before the build is the module at --before-commit, read with git show and loaded under another name, so the
comparison is with the code every run before the build used, not with a copy of it.

The graph. A measurement carries the graph it was taken on (CLAUDE.md, decision 9.82). The current graph is the v5
rebuild, which is not on this machine (data/releases holds v0.4 alone, of 6 October 2026, which predates the decisions
that changed the graph's structure), so this script runs on a synthetic graph of the current graph's size, about 50,000
nodes and 270,000 edges, and the output says so. It is a random directed graph with heavy-tailed in- and out-degrees,
nine signed relations and one unsigned one in made-up proportions, a fifth of the regulatory edges negative; it has the
size and the cycles of a real graph but not its structure, so a count of evaluations or a timing on it is an estimate
for the real graph, not a measurement of it. The encoder is the registered normalisation (forward_cone) with four
propagation channels and no cell-class weights, edge gates, entry nodes or descriptors.

Usage, from the repository root:
  OMP_NUM_THREADS=1 PYTHONPATH=. python experiments/measure_root_finder.py --threads 1 --repeats 2 --before-commit dbaa408 \
      --gains init --output docs/generated/root_finder_measurement_float64_solve_init_gains_2026-12-02.json

--largest-node reports M instead, the largest absolute node of the settled response at the untrained gains, on a project
release graph (the per-graph readout the settle-tolerance guarantee of item 7's amendment needs, decision 9.157), with
the budget check rtol * M + atol <= 1e-11:
  OMP_NUM_THREADS=1 PYTHONPATH=. python experiments/measure_root_finder.py --threads 1 --batch-size 8 \
      --largest-node data/releases/v0.4/graph_full \
      --output docs/generated/root_finder_largest_node_v0.4_2026-12-07.json
"""
from __future__ import annotations

import argparse
import datetime
import importlib.util
import json
import platform
import subprocess
import sys
import time
import warnings
from pathlib import Path

import numpy as np
import torch

from mechanistic_pathway_learning.models.linear_response_encoder import LinearResponseEncoder

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
ENCODER_PATH = "mechanistic_pathway_learning/models/linear_response_encoder.py"
# the synthetic graph: relation, sign of its edges (+1, -1, or "mixed" for a fifth negative), share of the edges
RELATIONS = (("encodes", 1, 0.08), ("catalyzed_by", 1, 0.10), ("substrate_of", 1, 0.12), ("product_of", 1, 0.12),
             ("activates", 1, 0.10), ("inhibits", -1, 0.06), ("regulates_transcription_of", "mixed", 0.25),
             ("member_of", 1, 0.07), ("depletes_substrate", -1, 0.05), ("binds", 1, 0.05))
REACH_THRESHOLD = 1e-10  # decision 9.158 (3)
RELATIVE_FLOOR = 1e-6  # the relative differences are read over reference entries above this, times the column's largest
BEFORE_SETTINGS = dict(fixed_point_tolerance=1e-3, max_propagation_steps=60)  # the trainer's defaults before the build


def synthetic_graph(num_nodes: int, num_edges: int, seed: int) -> tuple[list[str], torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor]:
    """(relation names, source, target, relation, sign): heavy-tailed degrees (Zipf weights on a random order of the
    nodes, independently for sources and targets), no self-loops, no repeated (source, target, relation)."""
    generator = np.random.default_rng(seed)
    out_weight = 1.0 / np.arange(1, num_nodes + 1) ** 0.8
    in_weight = 1.0 / np.arange(1, num_nodes + 1) ** 0.6
    out_weight, in_weight = out_weight[generator.permutation(num_nodes)], in_weight[generator.permutation(num_nodes)]
    names = [name for name, _, _ in RELATIONS]
    shares = np.array([share for _, _, share in RELATIONS])
    drawn = int(num_edges * 1.1)
    source = generator.choice(num_nodes, drawn, p=out_weight / out_weight.sum())
    target = generator.choice(num_nodes, drawn, p=in_weight / in_weight.sum())
    relation = generator.choice(len(names), drawn, p=shares / shares.sum())
    keep = source != target
    source, target, relation = source[keep], target[keep], relation[keep]
    _, first = np.unique(np.stack([source, target, relation]), axis=1, return_index=True)
    first = np.sort(first)[:num_edges]
    source, target, relation = source[first], target[first], relation[first]
    sign = np.ones(len(source))
    for index, (_, edge_sign, _) in enumerate(RELATIONS):
        chosen = relation == index
        if edge_sign == "mixed":
            sign[chosen] = np.where(generator.random(int(chosen.sum())) < 0.2, -1.0, 1.0)
        else:
            sign[chosen] = float(edge_sign)
    return names, torch.as_tensor(source), torch.as_tensor(target), torch.as_tensor(relation), torch.as_tensor(sign, dtype=torch.float32)


def perturbation_batch(num_nodes: int, batch_size: int, seed: int) -> tuple[torch.Tensor, torch.Tensor]:
    """A batch like the trainer's: one to three seeds per perturbation, each a gain or a loss of magnitude 1."""
    generator = np.random.default_rng(seed + 1)
    index = torch.full((batch_size, 3), -1, dtype=torch.long)
    sign_and_magnitude = torch.zeros(batch_size, 3, 2)
    for row in range(batch_size):
        count = int(generator.integers(1, 4))
        index[row, :count] = torch.as_tensor(generator.choice(num_nodes, count, replace=False))
        sign_and_magnitude[row, :count, 0] = torch.as_tensor(generator.choice([-1.0, 1.0], count))
        sign_and_magnitude[row, :count, 1] = 1.0
    return index, sign_and_magnitude


def load_release_graph(graph_dir: Path) -> tuple[list[str], torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor]:
    """A project release graph read from graph_dir (edges.parquet, nodes.parquet, relation_types.json) as the tuple
    (relation names, source, target, relation, sign, currency mask, gene mask), node ids mapped to 0..N-1 in the
    nodes file's order so every node is counted, isolated ones included. Only columns the fixed-point readout needs are
    read; this is not the trainer's full graph build (no cofactor or depletion edges, which a v0.4 release predates)."""
    import pandas as pd

    names = json.loads((graph_dir / "relation_types.json").read_text())
    nodes = pd.read_parquet(graph_dir / "nodes.parquet")
    edges = pd.read_parquet(graph_dir / "edges.parquet")
    index_of = {node_id: position for position, node_id in enumerate(nodes["node_id"])}
    source = torch.as_tensor(edges["source_id"].map(index_of).to_numpy(), dtype=torch.long)
    target = torch.as_tensor(edges["target_id"].map(index_of).to_numpy(), dtype=torch.long)
    relation = torch.as_tensor(edges["relation_type"].map({name: position for position, name in enumerate(names)}).to_numpy(), dtype=torch.long)
    sign = torch.as_tensor(edges["sign"].to_numpy(), dtype=torch.float32)
    currency = torch.as_tensor(nodes["is_currency"].fillna(False).to_numpy(), dtype=torch.bool)
    gene = torch.as_tensor((nodes["node_type"] == "gene").to_numpy(), dtype=torch.bool)
    return names, source, target, relation, sign, currency, gene


def largest_node(arguments) -> dict:
    """M, the largest absolute node of the settled response, on a project release graph at the untrained gains (the
    per-graph readout for the settle-tolerance guarantee of item 7's amendment, decision 9.157). The fixed point does
    not depend on the damping or the tolerance, so this reads it under the ruled solver (no damping, rtol and atol
    1e-12) directly: a batch of single-gene losses, solved in float64, and M = max over the batch, the nodes and the
    channels of |response|. rtol * M + atol must be at most 1e-11 = 1e-10 * (1 - 0.9) for no node to cross decision
    9.158 (3)'s 1e-10 reach threshold (the guarantee in the encoder's 'Running to a fixed point', which covers a
    perturbation solved as one column, as each single-gene loss here is)."""
    torch.set_num_threads(arguments.threads)
    graph_dir = Path(arguments.largest_node)
    rtol, atol = 1e-12, 1e-12  # the owner's ruled settle tolerance of 7 December 2026
    names, source, target, relation, sign, currency, gene = load_release_graph(graph_dir)
    num_nodes = currency.shape[0]
    torch.manual_seed(0)  # the untrained gain draw, as 'init' means elsewhere here
    features = torch.randn(num_nodes, 8, generator=torch.Generator().manual_seed(1))
    encoder = LinearResponseEncoder(num_nodes, names, source, target, relation, sign, features, 8,
                                    non_propagating_nodes=currency, propagation_channels=4, normalisation="forward_cone",
                                    fixed_point_tolerance=rtol, fixed_point_absolute_tolerance=atol,
                                    max_propagation_steps=60, max_relaxation_steps=300, solve_dtype=torch.float64).to(torch.float64)
    gene_indices = torch.nonzero(gene, as_tuple=False).flatten()
    chosen = gene_indices[torch.randperm(gene_indices.numel(), generator=torch.Generator().manual_seed(arguments.seed))[:arguments.batch_size]]
    index = torch.full((arguments.batch_size, 1), -1, dtype=torch.long)
    index[:, 0] = chosen
    sign_and_magnitude = torch.zeros(arguments.batch_size, 1, 2, dtype=torch.float64)
    sign_and_magnitude[:, 0, 0] = -1.0  # a loss of function
    sign_and_magnitude[:, 0, 1] = 1.0
    with torch.no_grad(), warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        response = encoder.response(index, sign_and_magnitude)
    largest = float(response.abs().max())
    budget = 1e-11  # 1e-10 * (1 - 0.9)
    within = rtol * largest + atol <= budget
    record = {
        "what": "M, the largest absolute node of the settled response at the untrained gains, for the settle-tolerance "
                "guarantee of item 7's amendment (decision 9.157); experiments/measure_root_finder.py --largest-node",
        "date": datetime.date.today().isoformat(),
        "graph": {"dir": str(graph_dir), "nodes": num_nodes, "edges": int(source.numel()),
                  "note": "v0.4 (6 October 2026 release), the project graph on this machine; the current graph is the v5 "
                          "rebuild, not on this machine, so M is re-checked there when it is built (CLAUDE.md, 'A "
                          "measurement carries the graph it was taken on')"},
        "encoder": "forward_cone, 4 propagation channels, no damping, no cell classes, gates, entry nodes or descriptors; "
                   "currency metabolites non-propagating",
        "batch": {"size": arguments.batch_size, "seeds": "one gene loss each, drawn at --seed", "seed": arguments.seed},
        "settled": encoder.propagation_settled, "map_evaluations": encoder.propagation_steps_taken,
        "largest_absolute_node_M": largest,
        "rtol": rtol, "atol": atol, "rtol_M_plus_atol": rtol * largest + atol,
        "budget_1e-11": budget, "within_budget": bool(within),
        "code": subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=REPOSITORY_ROOT, capture_output=True, text=True).stdout.strip(),
    }
    return record


def encoder_before_the_build(commit: str):
    """The LinearResponseEncoder class as it stood at commit, loaded from git under another module name."""
    source = subprocess.run(["git", "show", f"{commit}:{ENCODER_PATH}"], cwd=REPOSITORY_ROOT, check=True, capture_output=True, text=True).stdout
    specification = importlib.util.spec_from_loader("linear_response_encoder_before_9157", loader=None)
    module = importlib.util.module_from_spec(specification)
    sys.modules[specification.name] = module
    exec(compile(source, f"{commit}:{ENCODER_PATH}", "exec"), module.__dict__)
    return module.LinearResponseEncoder


def build(encoder_class, graph, gains: str, dtype, **settings):
    """The encoder on graph in dtype; a solve_dtype among settings may be given by name ("float64"), as the memory
    subprocess receives its settings in JSON."""
    if isinstance(settings.get("solve_dtype"), str):
        settings["solve_dtype"] = getattr(torch, settings["solve_dtype"])
    names, source, target, relation, sign = graph
    torch.manual_seed(0)
    num_nodes = int(max(int(source.max()), int(target.max())) + 1)
    features = torch.randn(num_nodes, 8, generator=torch.Generator().manual_seed(1))
    encoder = encoder_class(num_nodes, names, source, target, relation, sign, features, 8, propagation_channels=4,
                            normalisation="forward_cone", **settings)
    if gains.startswith("fixed:"):
        gain = float(gains.split(":")[1])
        with torch.no_grad():
            encoder.gain_logit.fill_(float(np.log(gain / (encoder.maximum_gain - gain))))
    return encoder.to(dtype)


def status_megabytes(field: str) -> float:
    """VmRSS (resident now) or VmHWM (the peak since the last reset) of this process, from /proc/self/status."""
    for line in Path("/proc/self/status").read_text().splitlines():
        if line.startswith(field + ":"):
            return float(line.split()[1]) / 1024.0  # kilobytes
    raise RuntimeError(f"/proc/self/status has no {field}")


def reset_peak_resident() -> None:
    """Resets this process's peak resident memory to its current value (Linux: 5 written to /proc/self/clear_refs)."""
    Path("/proc/self/clear_refs").write_text("5")


def run_child(arguments) -> None:
    """One forward and backward pass in this fresh process; prints the peak resident memory before and after."""
    torch.set_num_threads(arguments.threads)
    graph = synthetic_graph(arguments.nodes, arguments.edges, arguments.seed)
    dtype = getattr(torch, arguments.dtype)
    if arguments.child == "before":
        encoder = build(encoder_before_the_build(arguments.before_commit), graph, arguments.gains, dtype, **BEFORE_SETTINGS)
    else:
        encoder = build(LinearResponseEncoder, graph, arguments.gains, dtype, **json.loads(arguments.settings))
    index, sign_and_magnitude = perturbation_batch(encoder.num_graph_nodes, arguments.batch_size, arguments.seed)
    sign_and_magnitude = sign_and_magnitude.to(dtype)
    with torch.no_grad():  # the cone walk and its cache, outside the measured pass
        encoder.cone_columns(index, sign_and_magnitude)
    readout = torch.randn(arguments.batch_size, encoder.num_graph_nodes, encoder.propagation_channels, generator=torch.Generator().manual_seed(2)).to(dtype)
    reset_peak_resident()
    before = status_megabytes("VmRSS")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        response = encoder.response(index, sign_and_magnitude)
        (response * readout).sum().backward()
    print(json.dumps({"resident_before_megabytes": before, "peak_during_megabytes": status_megabytes("VmHWM")}))


def child_memory(arguments, which: str, settings: dict | None) -> dict:
    command = [sys.executable, __file__, "--child", which, "--nodes", str(arguments.nodes), "--edges", str(arguments.edges),
               "--seed", str(arguments.seed), "--batch-size", str(arguments.batch_size), "--gains", arguments.gains,
               "--dtype", "float32", "--threads", str(arguments.threads), "--before-commit", arguments.before_commit,
               "--settings", json.dumps(settings or {})]
    completed = subprocess.run(command, cwd=REPOSITORY_ROOT, check=True, capture_output=True, text=True,
                               env={"PYTHONPATH": str(REPOSITORY_ROOT), "PATH": "/usr/bin:/bin"})
    reading = json.loads(completed.stdout.strip().splitlines()[-1])
    reading["rise_megabytes"] = reading["peak_during_megabytes"] - reading["resident_before_megabytes"]
    return reading


def compare(observed: torch.Tensor, reference: torch.Tensor) -> dict:
    """observed and reference [B, N, C]: the differences reported (module docstring)."""
    observed, reference = observed.double(), reference.double()
    difference = (observed - reference).abs()
    column_scale = reference.abs().amax(dim=(1, 2), keepdim=True)
    above = reference.abs() > RELATIVE_FLOOR * column_scale
    relative = difference[above] / reference.abs()[above]
    reached_observed = observed.abs().amax(dim=2) > REACH_THRESHOLD
    reached_reference = reference.abs().amax(dim=2) > REACH_THRESHOLD
    return {"largest_absolute_difference": float(difference.max()),
            "largest_absolute_difference_over_largest_response": float(difference.max() / reference.abs().max()),
            "largest_relative_difference_above_floor": float(relative.max()) if relative.numel() else 0.0,
            "median_relative_difference_above_floor": float(relative.median()) if relative.numel() else 0.0,
            "entries_above_floor": int(above.sum()),
            "reach_disagreements": int((reached_observed != reached_reference).sum()),
            "reached_in_reference": int(reached_reference.sum())}


def timed(function, repeats: int) -> tuple[float, object]:
    times, result = [], None
    for _ in range(repeats):
        start = time.perf_counter()
        result = function()
        times.append(time.perf_counter() - start)
    return float(np.median(times)), result


def measure(arguments) -> dict:
    torch.set_num_threads(arguments.threads)
    graph = synthetic_graph(arguments.nodes, arguments.edges, arguments.seed)
    before_class = encoder_before_the_build(arguments.before_commit)
    record = {
        "what": "decision 9.157's root-finder against the damped iteration it replaced (experiments/measure_root_finder.py)",
        "date": datetime.date.today().isoformat(),
        "graph": {"kind": "synthetic, not a project graph: the current graph (the v5 rebuild) is not on this machine and v0.4 "
                          "predates the decisions that changed the graph (CLAUDE.md, 'A measurement carries the graph it was taken on')",
                  "nodes": int(max(int(graph[1].max()), int(graph[2].max())) + 1), "edges": int(len(graph[1])), "seed": arguments.seed,
                  "relations": {name: int((graph[3] == index).sum()) for index, name in enumerate(graph[0])},
                  "negative_edges": int((graph[4] < 0).sum())},
        "encoder": "forward_cone, 4 propagation channels, no cell classes, gates, entry nodes or descriptors",
        "batch_size": arguments.batch_size, "gains": arguments.gains, "threads": arguments.threads,
        "code": {"after": subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=REPOSITORY_ROOT, capture_output=True, text=True).stdout.strip(),
                 "before": arguments.before_commit},
        "machine": {"platform": platform.platform(), "torch": torch.__version__, "threads": torch.get_num_threads()},
        "settings_before": BEFORE_SETTINGS,
    }
    index, sign_and_magnitude = perturbation_batch(graph_nodes := record["graph"]["nodes"], arguments.batch_size, arguments.seed)
    readout64 = torch.randn(arguments.batch_size, graph_nodes, 4, generator=torch.Generator().manual_seed(2), dtype=torch.float64)

    # the reference: float64, far past either tolerance
    reference_encoder = build(LinearResponseEncoder, graph, arguments.gains, torch.float64, fixed_point_tolerance=1e-12,
                              fixed_point_absolute_tolerance=1e-18, max_propagation_steps=3000, max_relaxation_steps=1)
    with torch.no_grad():
        reference = reference_encoder.response(index, sign_and_magnitude.double())
    record["reference"] = {"settings": "float64, rtol 1e-12, atol 1e-18", "settled": reference_encoder.propagation_settled,
                           "map_evaluations": reference_encoder.propagation_steps_taken,
                           "columns": reference_encoder.propagation_solve_record["columns"],
                           "largest_response": float(reference.abs().max()),
                           "entries_reached": int((reference.abs().amax(dim=2) > REACH_THRESHOLD).sum()),
                           "smallest_nonzero_response": float(reference.abs()[reference.abs() > 0].min())}
    print("reference", record["reference"], flush=True)

    results = {}
    # the damped iteration before the build, in float32, the format every run used (its cone walk read float32 only,
    # so it does not run in float64)
    before = build(before_class, graph, arguments.gains, torch.float32, **BEFORE_SETTINGS)
    inputs32, readout32 = sign_and_magnitude.float(), readout64.float()
    with torch.no_grad():
        before.cone_columns(index, inputs32)
    forward_time, before_response = timed(lambda: before.response(index, inputs32).detach(), arguments.repeats)
    before_rounds = before.propagation_steps_taken

    def before_backward():
        response = before.response(index, inputs32)
        (response * readout32).sum().backward()

    backward_time, _ = timed(before_backward, arguments.repeats)
    results["damped iteration before the build, float32"] = {
        "rounds": before_rounds, "reached_the_cap": before_rounds >= BEFORE_SETTINGS["max_propagation_steps"],
        "forward_seconds": forward_time, "forward_and_backward_seconds": backward_time,
        "against_the_reference": compare(before_response, reference)}
    print("float32 before", results["damped iteration before the build, float32"], flush=True)
    for solve_dtype_name in arguments.solve_dtypes:
        dtype = torch.float32  # the parameters, as the trainer runs them
        inputs = sign_and_magnitude.to(dtype)
        readout = readout64.to(dtype)
        for label, settings in arguments.settings_list:
            settings = {**settings, "solve_dtype": solve_dtype_name}
            encoder = build(LinearResponseEncoder, graph, arguments.gains, dtype, **settings)
            with torch.no_grad():
                encoder.cone_columns(index, inputs)
            with warnings.catch_warnings(record=True) as caught:
                warnings.simplefilter("always", RuntimeWarning)
                forward_time, response = timed(lambda: encoder.response(index, inputs).detach(), arguments.repeats)
                solve = dict(encoder.propagation_solve_record)

                def root_backward():
                    out = encoder.response(index, inputs)
                    (out * readout).sum().backward()

                backward_time, _ = timed(root_backward, arguments.repeats)
            entry = {"settings": settings, "settled": solve["columns_settled"] == solve["columns"], "solve": solve,
                     "adjoint_map_evaluations": [solve_entry["map_evaluations"] for solve_entry in encoder.adjoint_solve_record],
                     "warnings": len(caught), "forward_seconds": forward_time, "forward_and_backward_seconds": backward_time,
                     "against_the_reference": compare(response, reference),
                     "against_the_damped_iteration": compare(response, before_response)}
            results[f"root-finder {label}, {solve_dtype_name} solve, float32 parameters"] = entry
            print(solve_dtype_name, "solve", label, entry, flush=True)
    record["results"] = results

    if arguments.memory:
        memory = {"parameters": "float32", "before": child_memory(arguments, "before", None)}
        label, settings = arguments.settings_list[0]
        for solve_dtype_name in arguments.memory_solve_dtypes:
            memory[f"root-finder {label}, {solve_dtype_name} solve"] = child_memory(arguments, "after", {**settings, "solve_dtype": solve_dtype_name})
        record["peak_memory_rise_forward_and_backward"] = memory
        print("memory", memory, flush=True)
    return record


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--nodes", type=int, default=50_000)
    parser.add_argument("--edges", type=int, default=270_000)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--batch-size", type=int, default=16, help="the trainer's default --batch-size")
    parser.add_argument("--gains", default="init", help="'init', the untrained draw, or 'fixed:G', every relation's gain G (below 0.9)")
    parser.add_argument("--solve-dtypes", nargs="+", default=["float64", "float32"], help="the root-finder's solve_dtype, the parameters in float32")
    parser.add_argument("--anderson-memories", nargs="+", type=int, default=[5], help="Anderson mixing's memory; 0 is the plain relaxation")
    parser.add_argument("--absolute-tolerances", nargs="+", type=float, default=[1e-12, 1e-10, 1e-9, 1e-8, 1e-7])
    parser.add_argument("--cap", type=int, default=2000, help="Anderson mixing's cap for the measured settings, so a count is read rather than cut")
    parser.add_argument("--repeats", type=int, default=3)
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--before-commit", default="main")
    parser.add_argument("--memory", action=argparse.BooleanOptionalAction, default=True)
    parser.add_argument("--memory-solve-dtypes", nargs="+", default=["float64", "float32"], help="the solve formats whose peak memory is measured")
    parser.add_argument("--child", choices=["before", "after"], default=None, help=argparse.SUPPRESS)
    parser.add_argument("--dtype", default="float32", help=argparse.SUPPRESS)
    parser.add_argument("--settings", default="{}", help=argparse.SUPPRESS)
    parser.add_argument("--largest-node", default=None,
                        help="a project release graph_full directory: report M, the largest absolute node of the settled "
                             "response at the untrained gains, and the settle-tolerance budget check, instead of the "
                             "synthetic-graph comparison")
    parser.add_argument("--output", type=Path, default=None)
    arguments = parser.parse_args()
    if arguments.child is not None:
        run_child(arguments)
        return
    if arguments.largest_node is not None:
        record = largest_node(arguments)
        print(json.dumps(record, indent=1))
        if arguments.output is not None:
            arguments.output.write_text(json.dumps(record, indent=1) + "\n")
        return
    arguments.settings_list = [(f"rtol 1e-3, atol {absolute:g}" + ("" if memory == 5 else f", Anderson memory {memory}"),
                                dict(fixed_point_tolerance=1e-3, fixed_point_absolute_tolerance=absolute, max_propagation_steps=arguments.cap,
                                     max_relaxation_steps=1, anderson_memory=memory))
                               for absolute in arguments.absolute_tolerances for memory in arguments.anderson_memories]
    record = measure(arguments)
    if arguments.output is not None:
        arguments.output.write_text(json.dumps(record, indent=1) + "\n")


if __name__ == "__main__":
    main()
