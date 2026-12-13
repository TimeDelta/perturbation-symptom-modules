"""F3 check: constant_optimum under the two derived propensities, against the weighted loss's constant optimum
r / (r + w (1 - r)). One type, ten rows, two symptoms with labelled shares 0.1 and 0.5, w 0.2, no evidenced negative,
b 0, every pair weight 1."""
import numpy as np
from mechanistic_pathway_learning.models.positive_unlabelled_likelihood import constant_optimum, derived_propensity, labelled_shares_by_type

rows, negative_weight = 10, 0.2
labelled = np.zeros((rows, 2)); labelled[:1, 0] = 1; labelled[:5, 1] = 1
shares = labelled_shares_by_type(labelled, None, ["gene"] * rows, np.arange(rows))
weighted_optimum = shares["gene"] / (shares["gene"] + negative_weight * (1 - shares["gene"]))
print("labelled shares", shares["gene"].tolist(), " weighted-loss optimum", np.round(weighted_optimum, 4).tolist())
for name, by_symptom in (("derived", True), ("derived_by_type", False)):
    anchor = derived_propensity(shares, negative_weight, by_symptom=by_symptom)["gene"]
    propensity = np.broadcast_to(anchor, (rows, 2))
    optimum = constant_optimum(labelled, np.zeros_like(labelled), np.ones_like(labelled), propensity, np.zeros((rows, 1)), np.zeros_like(labelled))
    print(f"{name:16s} pi_0 {np.round(anchor, 4).tolist()}  constant optimum {np.round(optimum, 4).tolist()}")
