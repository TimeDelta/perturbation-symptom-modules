"""F1 check of the minimal fix: expected_run_arguments with resolve_registered_defaults applied to the parsed namespace,
compared with the arguments main() records, over every configuration (no file of the checkout is changed)."""
import contextlib
import io
import sys
from pathlib import Path

sys.path.insert(0, "experiments")
import score_confirmatory  # noqa: E402
from run_main_model import RESUME_CONTROL_ARGUMENTS, build_argument_parser, json_ready, resolve_registered_defaults  # noqa: E402
from run_main_model_batch import CONFIGURATIONS  # noqa: E402

group_by, lockbox_path, seed = "disease_cluster_and_targets", Path("configs/lockbox_v2.json"), 0


def fixed_expected_run_arguments(model, seed, group_by, lockbox):
    parsed = build_argument_parser().parse_args(["--group-by", group_by, *CONFIGURATIONS[model], "--lockbox", str(lockbox), "--score-lockbox", "--seed", str(seed)])
    resolve_registered_defaults(parsed)
    return {key: value for key, value in score_confirmatory.recorded_arguments(parsed).items()
            if key not in RESUME_CONTROL_ARGUMENTS | score_confirmatory.VARIANT_AND_CONTENT_ARGUMENTS}


still_differing = {}
for model_name in CONFIGURATIONS:
    with contextlib.redirect_stdout(io.StringIO()):
        expected = fixed_expected_run_arguments(model_name, seed, group_by, lockbox_path)
        parsed_like_main = build_argument_parser().parse_args(["--run-dir", "x", "--group-by", group_by, "--resume", *CONFIGURATIONS[model_name],
                                                               "--lockbox", str(lockbox_path), "--score-lockbox", "--seed", str(seed)])
        resolve_registered_defaults(parsed_like_main)
    recorded = {key: json_ready(value) for key, value in vars(parsed_like_main).items()}
    differing = sorted(key for key, value in expected.items() if recorded.get(key, value) != value)
    if differing:
        still_differing[model_name] = differing
print("configurations still refused after the fix:", len(still_differing), still_differing)
