"""Scratch measurement, 24 December 2026: the limiting-step bottleneck on release v0.5 under two settings of the
per-edge demand, for every perturbation of the evidence table.

  as built          carrier edges keep demand 1 (their stated coefficient finds no key; wave 6 finding 10)
  carriers charged  a carrier's consumer entry (cosubstrate_of) takes its stated coefficient; a carrier's yield entry
                    (coproduct_of) stays at 1, as decision 9.65 rules for every product_of edge

The model is built by experiments/run_main_model.build_models with the registered flags of the tested model. The one
class is all_cells, weight 1 at every node, which is a class of the real weight table; the other classes' weights are
not on this disk, so their bottlenecks are not measured. --extracellular-coupling is left out because it pools every
class but all_cells and all_cells is the only class here.
"""
import json
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd
import torch

repository_root = Path("/home/user/perturbation-symptom-modules")
sys.path.insert(0, str(repository_root / "experiments"))
import run_main_model as trainer  # noqa: E402
from run_main_model_batch import V4_LINEAR_RESPONSE_MODEL  # noqa: E402
from mechanistic_pathway_learning.evaluation.experiment_data import load_experiment_data  # noqa: E402
from mechanistic_pathway_learning.graph.brain_expression_weights import ALL_CELLS_CLASS  # noqa: E402
from mechanistic_pathway_learning.graph.cofactor_edges import cofactor_edge_mask  # noqa: E402

torch.set_num_threads(3)
started = time.time()
scratch_directory = Path(sys.argv[1])
release = repository_root / "data/releases/v0.5"

node_ids = pd.read_parquet(release / "graph_full/nodes.parquet", columns=["node_id"])["node_id"]
weights_path = scratch_directory / "all_cells_class_weights.parquet"
pd.DataFrame({ALL_CELLS_CLASS: np.ones(len(node_ids), dtype=np.float32)},
             index=pd.Index(node_ids, name="node_id")).to_parquet(weights_path)

registered_flags = list(V4_LINEAR_RESPONSE_MODEL)
position = registered_flags.index("--descriptor-treatment")
del registered_flags[position:position + 2]  # the descriptor table is not on this disk and does not enter the bottleneck
registered_flags[registered_flags.index("--extracellular-coupling")] = "--no-extracellular-coupling"
arguments = trainer.build_argument_parser().parse_args(
    [*registered_flags, "--graph-dir", str(release / "graph_full"), "--evidence-dir", str(release / "evidence_full"),
     "--cell-class-weights", str(weights_path)])
trainer.resolve_registered_defaults(arguments)
data = load_experiment_data(arguments.graph_dir, arguments.evidence_dir, metabolic_layer_only=arguments.metabolic_layer_only,
                            group_by=arguments.group_by,
                            label_grades=tuple(arguments.label_grades) if arguments.label_grades else None,
                            label_selection=arguments.label_selection, drug_entry=arguments.drug_entry or "nodes",
                            combined_perturbations=arguments.combined_perturbations)
number_of_perturbations = len(data.perturbation_ids)
encoder, _head = trainer.build_models(data, arguments, torch.device("cpu"), support_reach_rows=np.arange(number_of_perturbations))
print(f"[{time.time() - started:.0f}s] model built: {len(data.node_ids)} nodes, {number_of_perturbations} perturbations", flush=True)

number_of_nodes = encoder.num_graph_nodes
relation_names = list(encoder.relation_names)
edge_source, edge_target = np.asarray(data.edge_source), np.asarray(data.edge_target)
graph_relation = np.array(data.relation_types)[np.asarray(data.edge_relation)]
raw_coefficient = np.asarray(data.edge_stoichiometric_coefficient, dtype=float)
print(f"smallest stated coefficient in the edge table: {np.nanmin(raw_coefficient):g}")
carrier_mask = cofactor_edge_mask(edge_source, edge_target, np.asarray(data.edge_relation), data.relation_types,
                                  data.node_base_metabolite_id, data.node_display_name, data.is_currency,
                                  carrier_rule=arguments.carrier_rule)
carrier_consumer_edge = carrier_mask & (graph_relation == "substrate_of")
stated_by_pair = pd.Series(np.nan_to_num(raw_coefficient[carrier_consumer_edge], nan=1.0)).groupby(
    edge_source[carrier_consumer_edge].astype(np.int64) * number_of_nodes + edge_target[carrier_consumer_edge]).max()

demand_as_built = encoder.bottleneck_edge_demand.clone()
entry_relation = encoder.bottleneck_edge_relation.numpy()
entry_source = encoder.bottleneck_edge_source.numpy().astype(np.int64)
entry_target = encoder.bottleneck_edge_target.numpy().astype(np.int64)
is_carrier_consumer_entry = entry_relation == relation_names.index("cosubstrate_of")
is_carrier_yield_entry = entry_relation == relation_names.index("coproduct_of")
assert float(demand_as_built[torch.as_tensor(is_carrier_consumer_entry)].max()) == 1.0, "a carrier entry is charged as built"
charged = demand_as_built.clone().numpy()
looked_up = stated_by_pair.reindex(entry_source[is_carrier_consumer_entry] * number_of_nodes
                                   + entry_target[is_carrier_consumer_entry]).to_numpy()
charged[is_carrier_consumer_entry] = np.maximum(1.0, np.nan_to_num(looked_up, nan=1.0))
demand_carriers_charged = torch.as_tensor(charged, dtype=demand_as_built.dtype)
newly_charged_entry = (demand_carriers_charged > demand_as_built).numpy()
print(f"bottleneck entries: {len(charged)}; above 1 as built: {int((demand_as_built > 1).sum())}; carrier consumer entries: "
      f"{int(is_carrier_consumer_entry.sum())}, of which newly above 1: {int(newly_charged_entry.sum())} (largest "
      f"{charged[newly_charged_entry].max():g}); carrier yield entries kept at 1: {int(is_carrier_yield_entry.sum())}", flush=True)
sources_of_newly_charged_entries = torch.as_tensor(np.unique(entry_source[newly_charged_entry]))


def all_cells_bottleneck(perturbation_rows: np.ndarray, demand: torch.Tensor) -> torch.Tensor:
    """[N, B]: the all_cells bottleneck of each perturbation under one demand setting."""
    encoder.set_bottleneck_edge_demand(demand)
    seed_index, _sign_and_magnitude = trainer.pad_perturbations(data, perturbation_rows)
    return encoder.class_bottleneck(seed_index)[:, :, 0]


positive = np.asarray(data.outcomes) > 0
if data.label_mask is not None:
    positive &= np.asarray(data.label_mask, dtype=bool)
node_type = np.asarray(data.node_types, dtype=object)
subsystem = np.asarray(data.node_subsystem, dtype=object) if data.node_subsystem is not None else np.full(number_of_nodes, "")
display = np.asarray(data.node_display_name, dtype=object)

rows, ratio_buckets = [], Counter()
times_a_node_changes, smallest_ratio_at_node = np.zeros(number_of_nodes, dtype=np.int64), np.ones(number_of_nodes)
batch_size = 256
for batch_start in range(0, number_of_perturbations, batch_size):
    batch = np.arange(batch_start, min(batch_start + batch_size, number_of_perturbations))
    as_built = all_cells_bottleneck(batch, demand_as_built)
    reaches_a_charged_carrier = (as_built[sources_of_newly_charged_entries] > 0).any(dim=0).numpy()
    reached_counts = (as_built > 0).sum(dim=0).numpy()
    affected_rows = batch[reaches_a_charged_carrier]
    with_carriers_charged = all_cells_bottleneck(affected_rows, demand_carriers_charged) if len(affected_rows) else None
    affected_position = {int(row): position for position, row in enumerate(affected_rows)}
    for column, row in enumerate(batch):
        record = {"perturbation": data.perturbation_labels[row], "type": data.perturbation_types[row],
                  "nodes_reached": int(reached_counts[column]), "reaches_a_charged_carrier": bool(reaches_a_charged_carrier[column]),
                  "nodes_changed": 0, "smallest_ratio": 1.0, "positive_labels": int(positive[row].sum())}
        if int(row) in affected_position:
            before = as_built[:, column]
            after = with_carriers_charged[:, affected_position[int(row)]]
            assert float((after - before).max()) <= 1e-6, "charging a carrier raised a bottleneck"
            changed = (after < before - 1e-9).numpy()
            if changed.any():
                ratios = (after[torch.as_tensor(changed)] / before[torch.as_tensor(changed)]).numpy()
                record["nodes_changed"], record["smallest_ratio"] = int(changed.sum()), float(ratios.min())
                record["median_ratio"] = float(np.median(ratios))
                record["changed_by_node_type"] = dict(Counter(node_type[changed].tolist()))
                for ratio in ratios:
                    ratio_buckets["0.5 to 1" if ratio >= 0.5 else "0.1 to 0.5" if ratio >= 0.1 else "0.01 to 0.1" if ratio >= 0.01 else "below 0.01"] += 1
                changed_index = np.where(changed)[0]
                times_a_node_changes[changed_index] += 1
                smallest_ratio_at_node[changed_index] = np.minimum(smallest_ratio_at_node[changed_index], ratios)
        rows.append(record)
    print(f"[{time.time() - started:.0f}s] perturbations {batch_start + len(batch)} of {number_of_perturbations}; "
          f"reaching a charged carrier in this batch: {int(reaches_a_charged_carrier.sum())}", flush=True)

table = pd.DataFrame(rows)
table.to_csv(scratch_directory / "bottleneck_change_by_perturbation.csv", index=False)
affected = table[table["nodes_changed"] > 0]
changed_nodes = np.where(times_a_node_changes > 0)[0]
summary = {
    "release": "v0.5", "class": ALL_CELLS_CLASS, "perturbations": int(number_of_perturbations),
    "perturbations_by_type": table["type"].value_counts().to_dict(),
    "reaching_a_newly_charged_carrier": int(table["reaches_a_charged_carrier"].sum()),
    "with_a_changed_bottleneck": int(len(affected)),
    "with_a_changed_bottleneck_by_type": affected["type"].value_counts().to_dict(),
    "positive_labels_of_those": int(affected["positive_labels"].sum()),
    "positive_labels_in_all": int(table["positive_labels"].sum()),
    "nodes_changed_per_affected_perturbation": affected["nodes_changed"].describe().round(1).to_dict() if len(affected) else {},
    "share_of_reached_nodes_changed_median": float((affected["nodes_changed"] / affected["nodes_reached"]).median()) if len(affected) else 0.0,
    "smallest_ratio_per_affected_perturbation": affected["smallest_ratio"].describe().round(4).to_dict() if len(affected) else {},
    "ratio_of_changed_pairs": dict(ratio_buckets),
    "distinct_nodes_changed_for_some_perturbation": int(len(changed_nodes)),
    "those_nodes_by_type": dict(Counter(node_type[changed_nodes].tolist())),
    "changed_reactions_by_subsystem": dict(Counter(str(subsystem[node]) for node in changed_nodes if node_type[node] == "reaction").most_common(10)),
    "nodes_changed_for_the_most_perturbations": [
        {"node": str(display[node]), "type": str(node_type[node]), "perturbations": int(times_a_node_changes[node]),
         "smallest_ratio": float(smallest_ratio_at_node[node])}
        for node in changed_nodes[np.argsort(-times_a_node_changes[changed_nodes])[:12]]],
    "most_affected_perturbations": affected.sort_values("nodes_changed", ascending=False).head(12)[
        ["perturbation", "type", "nodes_reached", "nodes_changed", "smallest_ratio", "positive_labels"]].to_dict("records"),
    "seconds": round(time.time() - started),
}
(scratch_directory / "bottleneck_change_summary.json").write_text(json.dumps(summary, indent=1))
print(json.dumps(summary, indent=1))
