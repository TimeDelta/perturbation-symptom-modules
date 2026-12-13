"""F2 child: one process's nearest_neighbour_maximum scores for two small cases, printed as JSON.

Case seed_channel_only (predates the range): a held-out drug targets nodes X and Y; training drug A targets X, B targets Y.
Case reached_node_channel (the range's channel): held-out gene seeds its own node and reaches two reactions; training gene
A reaches one, training gene B the other. Both cases give two neighbours with weight 1 each."""
import json

import numpy as np

from mechanistic_pathway_learning.evaluation.leakage_only_adversary import (LeakageOnlyAdversary, leaked_neighbours,
                                                                             neighbours_through_the_channels)

training_ids = ["train_a", "train_b"]
training_outcomes = np.array([[1.0, 0.0], [0.0, 1.0]])

seed_nodes = {"held_out": frozenset({"protein:X", "protein:Y"}), "train_a": frozenset({"protein:X"}), "train_b": frozenset({"protein:Y"})}
seed_neighbours = leaked_neighbours(["held_out"], training_ids, seed_nodes)
seed_scores = LeakageOnlyAdversary("nearest_neighbour_maximum").fit(training_ids, training_outcomes).predict(["held_out"], seed_neighbours)

gene_seeds = {"held_out": frozenset({"gene:H"}), "train_a": frozenset({"gene:A"}), "train_b": frozenset({"gene:B"})}
reached = {"held_out": frozenset({"gene:H", "reaction:R1", "reaction:R2"}), "train_a": frozenset({"gene:A", "reaction:R1"}),
           "train_b": frozenset({"gene:B", "reaction:R2"})}
types = {"held_out": "gene", "train_a": "gene", "train_b": "gene"}
reached_neighbours = neighbours_through_the_channels(["held_out"], training_ids, gene_seeds, reached, types, [("gene", "gene")])
reached_scores = LeakageOnlyAdversary("nearest_neighbour_maximum").fit(training_ids, training_outcomes).predict(["held_out"], reached_neighbours)

print(json.dumps({"seed_channel_only": {"order": list(seed_neighbours["held_out"]), "score": seed_scores[0].tolist()},
                  "reached_node_channel": {"order": list(reached_neighbours["held_out"]), "score": reached_scores[0].tolist()}}))
