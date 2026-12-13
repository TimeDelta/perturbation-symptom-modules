"""Apply each mutant to the scratch copy, run the tests that should catch it, restore the file."""
import pathlib
import subprocess
import sys

tree = pathlib.Path(sys.argv[1])
encoder = "mechanistic_pathway_learning/models/relational_message_passing_encoder.py"
trainer = "experiments/run_main_model.py"
shared_tests = "tests/test_shared_low_rank_relations.py"
pu_test = "tests/test_positive_unlabelled_likelihood.py::test_the_start_under_each_derived_propensity_is_what_weighted_constant_optimum_says"

mutants = [
    ("M1 stated bound back to the full relation_norm_bound", encoder,
     "        return float(self.relation_norm_bound * SELF_AND_RELATION_SHARE_OF_THE_BOUND)",
     "        return float(self.relation_norm_bound)", shared_tests),
    ("M2 relation_transform applies the full bound", encoder,
     "        bound = self.relation_norm_bound * SELF_AND_RELATION_SHARE_OF_THE_BOUND\n        diagonal = bound",
     "        bound = self.relation_norm_bound\n        diagonal = bound", shared_tests),
    ("M3 no inf under per_layer_dense", encoder,
     "        if not self.bounds_the_update:\n            return math.inf\n",
     "", shared_tests),
    ("M4 factor room ignores the diagonal", encoder,
     "        room = (bound - diagonal.abs().max()).clamp_min(0.0)",
     "        room = torch.as_tensor(bound)", shared_tests),
    ("M5 derived read as derived_by_type in the trainer", trainer,
     "by_symptom=arguments.labelling_propensity == DERIVED_PROPENSITY)",
     "by_symptom=arguments.labelling_propensity != DERIVED_PROPENSITY)", pu_test),
    ("M6 both propensities per symptom", trainer,
     "by_symptom=arguments.labelling_propensity == DERIVED_PROPENSITY)",
     "by_symptom=True)", pu_test),
    ("M7 both propensities per type", trainer,
     "by_symptom=arguments.labelling_propensity == DERIVED_PROPENSITY)",
     "by_symptom=False)", pu_test),
]
for name, relative, old, new, tests in mutants:
    path = tree / relative
    original = path.read_text()
    assert original.count(old) == 1, (name, original.count(old))
    path.write_text(original.replace(old, new))
    try:
        result = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-x", *tests.split()],
                                cwd=tree, env={"PYTHONPATH": str(tree), "PATH": "/usr/bin:/bin:/usr/local/bin"},
                                capture_output=True, text=True)
        tail = [line for line in result.stdout.splitlines() if "passed" in line or "failed" in line][-1:]
        failing = [line for line in result.stdout.splitlines() if line.startswith("FAILED")]
        print(f"{name}: exit {result.returncode} {tail} {failing}")
    finally:
        path.write_text(original)
