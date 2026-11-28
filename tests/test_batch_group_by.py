"""The batch names each run directory after its own --group-by (<configuration>_<group-by>), and it passes that value to
the trainer before the configuration's flags and --extra. argparse keeps the last value of an option, so a
configuration that names a grouping (every v4 one names disease_cluster_and_targets) overrode the batch's silently
until 28 November 2026: `--configuration v4_linear_response_edge_priors --group-by gene` wrote into
runs/v4_linear_response_edge_priors_gene runs that the trainer had grouped by disease_cluster_and_targets. The batch
now refuses such a call before it starts any run."""
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from experiments import run_main_model_batch  # noqa: E402
from experiments.run_main_model import build_argument_parser  # noqa: E402

CONFIGURATION_NAMING_A_GROUPING = "v4_linear_response_edge_priors"
CONFIGURATION_NAMING_NO_GROUPING = "b6_default"


@pytest.fixture
def launched_commands(monkeypatch) -> list[list[str]]:
    """The trainer commands the batch launches, recorded in place of running them."""
    recorded_commands = []

    def record_instead_of_running(command, check):
        recorded_commands.append(command)
        return subprocess.CompletedProcess(command, 0)

    monkeypatch.setattr(run_main_model_batch.subprocess, "run", record_instead_of_running)
    return recorded_commands


def run_the_batch(monkeypatch, batch_command_line: list[str]) -> None:
    monkeypatch.setattr(sys, "argv", ["run_main_model_batch.py", *batch_command_line])
    run_main_model_batch.main()


def test_the_configuration_under_test_names_a_grouping() -> None:
    assert "--group-by" in run_main_model_batch.CONFIGURATIONS[CONFIGURATION_NAMING_A_GROUPING]
    assert "--group-by" not in run_main_model_batch.CONFIGURATIONS[CONFIGURATION_NAMING_NO_GROUPING]


@pytest.mark.parametrize("batch_command_line", [
    # the batch's --group-by against the one the configuration names
    ["--configuration", CONFIGURATION_NAMING_A_GROUPING, "--group-by", "gene"],
    # the batch's default (disease_cluster) against the one the configuration names
    ["--configuration", CONFIGURATION_NAMING_A_GROUPING],
    # --extra comes last on the trainer's command line, so it overrides the batch's value too, in either spelling
    ["--configuration", CONFIGURATION_NAMING_NO_GROUPING, "--group-by", "gene", "--extra", "--group-by", "disease_cluster"],
    ["--configuration", CONFIGURATION_NAMING_NO_GROUPING, "--group-by", "gene", "--extra", "--group-by=disease_cluster"],
])
def test_a_grouping_that_would_override_the_batch_value_is_refused_before_any_run(monkeypatch, launched_commands, batch_command_line) -> None:
    with pytest.raises(SystemExit, match="--group-by"):
        run_the_batch(monkeypatch, batch_command_line)
    assert launched_commands == []


@pytest.mark.parametrize("batch_command_line, expected_group_by", [
    (["--configuration", CONFIGURATION_NAMING_A_GROUPING, "--group-by", "disease_cluster_and_targets"], "disease_cluster_and_targets"),
    (["--configuration", CONFIGURATION_NAMING_NO_GROUPING, "--group-by", "gene"], "gene"),
    (["--configuration", CONFIGURATION_NAMING_NO_GROUPING, "--group-by", "gene", "--extra", "--group-by", "gene"], "gene"),
    # the configuration and --extra both name a grouping: --extra comes last, so the trainer keeps its value
    (["--configuration", CONFIGURATION_NAMING_A_GROUPING, "--group-by", "gene", "--extra", "--group-by", "gene"], "gene"),
])
def test_a_run_directory_is_named_after_the_grouping_its_runs_are_trained_with(monkeypatch, launched_commands, batch_command_line,
                                                                              expected_group_by) -> None:
    run_the_batch(monkeypatch, [*batch_command_line[:2], "--folds", "0", *batch_command_line[2:]])
    assert len(launched_commands) == 1
    # the trainer's own parser reads the command as the trainer will; [2:] drops the interpreter and the script path
    trainer_arguments = build_argument_parser().parse_args(launched_commands[0][2:])
    assert trainer_arguments.group_by == expected_group_by
    assert trainer_arguments.run_dir.name == f"{batch_command_line[1]}_{expected_group_by}"
