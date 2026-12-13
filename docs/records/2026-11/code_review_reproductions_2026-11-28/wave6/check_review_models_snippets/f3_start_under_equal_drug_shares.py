"""Does the derived start equal r / (r + w (1 - r)) for a drug-only fit under the default --equal-drug-shares?"""
import sys
import numpy as np
sys.path.insert(0, sys.argv[1])
sys.path.insert(0, sys.argv[1] + "/tests")
from experiments.run_main_model import label_likelihood_labels, loss_pair_weights, weighted_constant_optimum  # noqa: E402
from tests.test_positive_unlabelled_likelihood import likelihood_arguments, small_data  # noqa: E402

negative_weight = 0.2
data = small_data(with_negatives=False)
data.perturbation_types = ["drug"] * 10
shares = data.outcomes.mean(axis=0)
formula = shares / (shares + negative_weight * (1 - shares))
rows = np.arange(10)
for equal_drug_shares in (False, True):
    arguments = likelihood_arguments(start_at_weighted_optimum=True, head="noisy_or", labelling_propensity="derived",
                                     negative_weight=negative_weight, equal_drug_shares=equal_drug_shares)
    labels, _, _ = label_likelihood_labels(data, None, arguments, rows)
    start = weighted_constant_optimum(data, rows, None, arguments, labels)
    weights = loss_pair_weights(data, None, arguments, rows)[rows]
    weighted_share = (weights * (data.outcomes > 0)).sum(axis=0) / weights.sum(axis=0)
    propensity = negative_weight + (1 - negative_weight) * shares
    print(f"equal_drug_shares={equal_drug_shares}: start {np.round(start, 4)}, r/(r+w(1-r)) {np.round(formula, 4)}, "
          f"weighted share / pi_0 {np.round(weighted_share / propensity, 4)}, plain share {shares}, weighted share {np.round(weighted_share, 4)}")
