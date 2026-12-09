"""F-refit-weights: the refit trains on loss_pair_weights(..., train_indices), so --equal-drug-shares targets the mean
drug count of the training rows, not of the refit rows it fits.
F-permute-placebo: under --label-likelihood weighted, --permute-labels moves evidenced_negative with its rows but not
data.placebo_negative_weight_matrix, so the per-pair weights land on other rows' pairs."""
from argparse import Namespace
import numpy as np
from experiments.run_main_model import loss_pair_weights

generator = np.random.default_rng(0)
num_rows, num_symptoms = 40, 6
outcomes = np.zeros((num_rows, num_symptoms))
for row in range(num_rows):  # rows 30-39 (the validation rows) carry more labels than the training rows
    outcomes[row, generator.choice(num_symptoms, 1 if row < 30 else 4, replace=False)] = 1.0
data = Namespace(outcomes=outcomes, weights=np.ones_like(outcomes), perturbation_types=["drug"] * num_rows, perturbation_ids=[f"D{i}" for i in range(num_rows)],
                 evidenced_negative=None, perturbation_parts=None)
arguments = Namespace(label_likelihood="positive_unlabelled", equal_drug_shares=True, negative_weight=0.2, placebo_negative_weight=0.5)
train, refit = np.arange(30), np.arange(40)
as_trained = loss_pair_weights(data, None, arguments, train)
as_intended = loss_pair_weights(data, None, arguments, refit)
positive = outcomes > 0
print("refit: summed positive weight per drug as trained", round(float((as_trained * positive)[refit].sum(axis=1).mean()), 3),
      "against the refit rows' mean count", round(float((as_intended * positive)[refit].sum(axis=1).mean()), 3))

# weighted loss and a label permutation: row 0's per-pair weight 0.05 is read wherever row 0 now has an evidenced negative
evidenced = np.zeros((3, 2), dtype=bool); evidenced[0, 0] = True; evidenced[1, 1] = True
placebo_matrix = np.full((3, 2), np.nan); placebo_matrix[0, 0] = 0.05; placebo_matrix[1, 1] = 0.9
source_row = np.array([1, 0, 2])  # rows 0 and 1 exchanged, as degree_stratified_row_permutation may draw
permuted = Namespace(outcomes=np.zeros((3, 2)), weights=np.ones((3, 2)), perturbation_types=["drug"] * 3, evidenced_negative=evidenced[source_row],
                     placebo_negative_weight_matrix=placebo_matrix)  # the matrix is not permuted (run_main_model.py line 2414)
weights = loss_pair_weights(permuted, None, Namespace(label_likelihood="weighted", negative_weight=0.2, placebo_negative_weight=0.5, equal_drug_shares=False), np.arange(3))
print("the pair that was row 1 / symptom 1 (weight 0.9) now sits at row 0 / symptom 1 with weight", weights[0, 1],
      "; the pair that was row 0 / symptom 0 (weight 0.05) now sits at row 1 / symptom 0 with weight", weights[1, 0])
