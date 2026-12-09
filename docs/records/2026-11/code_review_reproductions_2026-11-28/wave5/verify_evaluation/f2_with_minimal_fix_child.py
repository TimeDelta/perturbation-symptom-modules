"""F2 fix check: nearest_neighbour_maximum taking, among the neighbours of the largest weight, the one first in training
row order (the order of the ids given to fit), run on the reached-node case of f2_tie_break_child.py."""
import json

import numpy as np

from mechanistic_pathway_learning.evaluation.leakage_only_adversary import LeakageOnlyAdversary, neighbours_through_the_channels


class TieBrokenByTrainingRow(LeakageOnlyAdversary):
    def predict(self, held_out_ids, neighbours):
        scores = np.tile(self.symptom_base_rate, (len(held_out_ids), 1))
        for row, held_out_id in enumerate(held_out_ids):
            weight_of_training_row = {self.training_row_of_id[training_id]: float(shared)
                                      for training_id, shared in (neighbours.get(str(held_out_id)) or {}).items() if training_id in self.training_row_of_id}
            if weight_of_training_row:
                largest = max(weight_of_training_row.values())
                scores[row] = self.training_kept_positive[min(training_row for training_row, weight in weight_of_training_row.items() if weight == largest)]
        return scores


training_ids = ["train_a", "train_b"]
gene_seeds = {"held_out": frozenset({"gene:H"}), "train_a": frozenset({"gene:A"}), "train_b": frozenset({"gene:B"})}
reached = {"held_out": frozenset({"gene:H", "reaction:R1", "reaction:R2"}), "train_a": frozenset({"gene:A", "reaction:R1"}),
           "train_b": frozenset({"gene:B", "reaction:R2"})}
neighbours = neighbours_through_the_channels(["held_out"], training_ids, gene_seeds, reached, {key: "gene" for key in reached}, [("gene", "gene")])
adversary = TieBrokenByTrainingRow("nearest_neighbour_maximum").fit(training_ids, np.array([[1.0, 0.0], [0.0, 1.0]]))
print(json.dumps({"dict_order": list(neighbours["held_out"]), "score": adversary.predict(["held_out"], neighbours)[0].tolist()}))
