"""run_split pools predictions over hold-outs by predictions[test] = fit(); a perturbation in two hold-outs (a gene in
two curated modules, MAOA and DDC in docs/curated_pathway_modules.csv, or a drug on targets in two) keeps only the last."""
import sys
from types import SimpleNamespace
import numpy as np
sys.path.insert(0, "experiments")
import run_baselines
outcomes = np.array([[1, 0], [1, 0], [0, 1], [0, 1], [1, 1], [0, 0]], dtype=float)
data = SimpleNamespace(perturbation_degrees_for_strata=np.ones(6))
module_a = np.array([True, False, False, False, True, False])   # row 4 is in both modules
module_b = np.array([False, False, True, False, True, False])
predictions, scored, per_fold, fold_of_row = run_baselines.run_split(data, outcomes, [module_a, module_b], "popularity", 0.3, None, min_fold_size_for_macro=100)
fit_a = run_baselines.fit_and_predict(data, outcomes, ~module_a, module_a, "popularity", 0.3, None)
fit_b = run_baselines.fit_and_predict(data, outcomes, ~module_b, module_b, "popularity", 0.3, None)
print("row 4 pooled prediction", predictions[4], "| its fit in module A", fit_a[1], "| in module B", fit_b[1], "| fold_of_row", fold_of_row[4])
print("scored perturbations", int(scored.sum()), "against", int(module_a.sum() + module_b.sum()), "hold-out memberships")
