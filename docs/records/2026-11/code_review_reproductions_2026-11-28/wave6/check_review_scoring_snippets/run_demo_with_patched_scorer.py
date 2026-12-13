"""Run review_scoring_snippets/demo_seed_variance.py against the scratch copy of the scorer whose bootstrap also draws
the five seeds with replacement in each replicate (the proposed F1 fix), to check that the four-lose, one-wins toy is
then not confirmed. Arguments: <patched scorer path> <demo path> <output root>."""
import importlib.util, runpy, sys
sys.path.insert(0, "experiments")
patched_path, demo_path, output_root = sys.argv[1:4]
specification = importlib.util.spec_from_file_location("score_confirmatory", patched_path)
patched_module = importlib.util.module_from_spec(specification)
sys.modules["score_confirmatory"] = patched_module
specification.loader.exec_module(patched_module)
sys.argv = [demo_path, output_root]
runpy.run_path(demo_path, run_name="__main__")
