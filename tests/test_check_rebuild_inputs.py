"""The rebuild preflight: what the rebuild would skip, and which existing output is stale.

The two traps it guards, both of which have cost a build: a step whose output exists is skipped, so a rebuild on a
container holding earlier outputs keeps them and reports success (decision 9.106); and an output built before one of
its input tables was regenerated describes the old table while the skip rule keeps it (the BRENDA ordering of the
handoff of 26 October 2026, live again because decision 9.88's no-activation rule regenerates that table).
"""
import ast
import os
import re
import subprocess
from pathlib import Path

import pytest

from experiments.check_rebuild_inputs import (
    blob_bytes,
    GENERATORS_OF_TABLE,
    INPUTS_OF_OUTPUT,
    REBUILD_SCRIPT,
    REPOSITORY_ROOT,
    resolved_and_dynamic,
    newest_modification_time,
    stale_outputs,
    step_outputs,
    tables_behind_their_generator,
)

REBUILD_SCRIPT = "scripts/rebuild_data_layer.sh"


def write_rebuild_script(root, *output_paths):
    """A rebuild script of the shape the real one has, with one step per output."""
    lines = ['#!/bin/bash', 'set -uo pipefail', 'processed="data/processed"']
    for output in output_paths:
        lines.append(f'step "{output}" "a step" python experiments/some_script.py')
    (root / "scripts").mkdir(parents=True, exist_ok=True)
    (root / REBUILD_SCRIPT).write_text("\n".join(lines) + "\n")


def test_the_step_outputs_are_read_with_the_scripts_own_variables_expanded():
    outputs = step_outputs('processed="data/processed"\n'
                           'step "$processed/graph_neuronal/nodes.parquet" "the graph" python x.py\n'
                           '  step "${processed}/evidence/records.parquet" "indented" python y.py\n'
                           'echo step not-a-step\n')
    assert outputs == ["data/processed/graph_neuronal/nodes.parquet", "data/processed/evidence/records.parquet"]


def test_the_real_rebuild_scripts_steps_are_all_read():
    """A guard on the parser itself: if the script's step lines change shape, this fails rather than silently
    reporting fewer steps than the rebuild has."""
    from pathlib import Path

    from experiments.check_rebuild_inputs import REBUILD_SCRIPT as real_script

    outputs = step_outputs(Path(real_script).read_text())
    resolved, dynamic = resolved_and_dynamic(outputs)
    assert len(outputs) > 50, len(outputs)
    # every step writes under data/, but for the one committed table a step writes into the tree: the v5 carrier table,
    # which the fine stage writes as the v3 and v4 tables were written by hand (since 6 December 2026)
    written_into_the_tree = {"configs/drug_plasma_carriers_v5.csv"}
    assert all(output.startswith(("data/raw/", "data/processed/")) or output in written_into_the_tree for output in resolved), resolved
    # Since 6 December 2026 the parser expands the two run-time forms from the script's own text, so nothing is left
    # unresolved; a path left now means a variable assignment was added and SHELL_VARIABLES not updated, which would
    # silently shrink what the guard covers. Until that date the three evidence_build steps and the loop's step were
    # reported here as unchecked.
    assert dynamic == [], dynamic
    for suffix in ("", "_parkinsonism"):
        for path in (f"data/processed/onsides_v3{suffix}/onsides_reports.parquet",
                     f"data/processed/evidence_full_v3{suffix}/evidence_records.parquet",
                     f"data/processed/label_selection/better_v2_full_v3{suffix}.parquet"):
            assert path in resolved, path
    for graph in ("graph_full_neuronal", "graph_full_neuronal_split_binders_drugs", "graph_full_neuronal_split_binders_drugs_v4",
                  "graph_full_neuronal_split_binders_drugs_v4_enzymes"):
        assert f"data/processed/{graph}/edge_evidence.parquet" in resolved, graph
    # the evidence_build steps are read at each call, in the order the script runs them
    assert resolved.index("data/processed/label_selection/better_v2_full_v3.parquet") < resolved.index(
        "data/processed/onsides_v3_parkinsonism/onsides_reports.parquet")


def test_a_loop_over_graphs_and_the_evidence_build_calls_are_expanded_from_the_scripts_text():
    script = ('processed="data/processed"\n'
              'evidence_build() {\n'
              '  local suffix="$1"\n'
              '  step "$processed/evidence_v3$suffix/records.parquet" "evidence" python a.py\n'
              '}\n'
              'evidence_build "" crosswalk.csv\n'
              'for pass in 1 2; do python b.py; done\n'
              'if [ "$stage" = "graphs" ]; then\n'
              '  evidence_build "_x" other.csv\n'
              '  for graph in one two; do\n'
              '    step "$processed/$graph/edge_evidence.parquet" "edges of $graph" python c.py --graph-dir "$processed/$graph"\n'
              '  done\n'
              '  step "$processed/after/out.parquet" "after the loop" python d.py\n'
              'fi\n')
    assert step_outputs(script) == ["data/processed/evidence_v3/records.parquet", "data/processed/evidence_v3_x/records.parquet",
                                    "data/processed/one/edge_evidence.parquet", "data/processed/two/edge_evidence.parquet",
                                    "data/processed/after/out.parquet"]


@pytest.mark.parametrize("script", [
    # a loop whose words are built at run time
    'for graph in $(ls data); do\n  step "$processed/$graph/x.parquet" "x" python x.py\ndone\n',
    # a step that names $graph outside any loop
    'step "$processed/$graph/x.parquet" "x" python x.py\n',
    # an evidence_build call whose suffix is a variable
    'evidence_build() {\n  step "$processed/e$suffix/r.parquet" "e" python e.py\n}\nevidence_build "$name" c.csv\n',
    # the function with steps and no call read
    'evidence_build() {\n  step "$processed/e$suffix/r.parquet" "e" python e.py\n}\n',
    # a loop never closed
    'for graph in one two; do\n  step "$processed/$graph/x.parquet" "x" python x.py\n',
])
def test_a_run_time_form_the_parser_cannot_read_fails_loudly(script):
    with pytest.raises(ValueError):
        step_outputs('processed="data/processed"\n' + script)


@pytest.mark.parametrize("marker, inputs", INPUTS_OF_OUTPUT)
def test_every_key_of_the_guard_matches_an_output_of_the_real_script(marker, inputs):
    """A key is a substring of an output path, so one that matches no step output (a renamed directory, a typo) would
    silently stop the guard watching its inputs."""
    from experiments.check_rebuild_inputs import REBUILD_SCRIPT as real_script

    resolved, _ = resolved_and_dynamic(step_outputs(Path(real_script).read_text()))
    assert any(marker in output for output in resolved), marker


def test_the_v5_label_tables_are_watched_for_every_committed_table_their_steps_read():
    """Since 6 December 2026 the fine stage passes decision 9.92's flags: the two v5 label selections read the
    statin-trial negatives (9.92 (c), the flag's default table), and their labels take the Phenopacket counts of a step
    that reads the minimum assessment ages (9.92 (a) and (b)) and, under its default --key allele, the mechanism
    adjudications and the neomorphic alleles. Each committed table those steps name on their command lines or read by
    default is watched for the step's own output, so an edit to one after a build reports the output stale rather than
    leaving the skip rule to keep it. Read from the script and the readers' defaults, so a table added to either and not
    to the guard fails here."""
    import re

    from experiments.build_label_selection import DEFAULT_STATIN_TRIAL_NEGATIVES
    from experiments.check_rebuild_inputs import REBUILD_SCRIPT as real_script, STEP_LINE, expand
    from mechanistic_pathway_learning.evidence.phenopacket_store import DEFAULT_MINIMUM_AGE_TABLE

    command_of_output = {}
    for line in Path(real_script).read_text().replace("\\\n", " ").splitlines():
        match = STEP_LINE.match(line)
        if match:
            command_of_output[expand(match.group("output"))] = line
    named_tables = lambda line: set(re.findall(r"(?:configs|docs)/[\w./-]+\.csv", line))
    watched = lambda output: {name for marker, inputs in INPUTS_OF_OUTPUT if marker in output for name in inputs}

    selections = [f"data/processed/label_selection/better_v2_full_v5{suffix}.parquet" for suffix in ("", "_placebo_negative")]
    for output in selections:
        command = command_of_output[output]
        assert "--statin-trial-negatives-as-negative" in command.split() and "--statin-trial-negatives " not in command, command
        expected = named_tables(command) | {DEFAULT_STATIN_TRIAL_NEGATIVES.as_posix()}
        assert expected <= watched(output), (output, expected - watched(output))

    counts = "data/processed/phenopacket_store_v5/phenopacket_summary.json"
    command = command_of_output[counts]
    assert "--key" not in command.split() or "--key allele" in command, command
    counts_source = (REPOSITORY_ROOT / "experiments" / "build_phenopacket_counts.py").read_text()
    defaults = set(re.findall(r'default=Path\("((?:configs|docs)/[^"]+\.csv)"\)', counts_source))
    assert {"configs/allele_mechanism_adjudications.csv", "configs/neomorphic_alleles.csv"} <= defaults, defaults
    expected = named_tables(command) | defaults | {DEFAULT_MINIMUM_AGE_TABLE.as_posix()}
    assert expected <= watched(counts), expected - watched(counts)

    # the v3 and v4 selections take no statin flag, so the statin table is not watched for them
    for output in command_of_output:
        if "label_selection/" in output and output not in selections:
            assert "configs/statin_trial_negatives.csv" not in watched(output), output


def test_an_output_older_than_an_input_that_builds_it_is_stale(tmp_path):
    marker, inputs = INPUTS_OF_OUTPUT[0]
    input_name = inputs[0]
    output = f"data/processed/graph_{marker}_v5/nodes.parquet"
    write_rebuild_script(tmp_path, "$processed/" + output.split("data/processed/", 1)[1])

    (tmp_path / output).parent.mkdir(parents=True)
    (tmp_path / output).write_text("built")
    (tmp_path / input_name).parent.mkdir(parents=True, exist_ok=True)
    (tmp_path / input_name).write_text("regenerated after the build")
    os.utime(tmp_path / output, (1_000, 1_000))
    os.utime(tmp_path / input_name, (2_000, 2_000))

    assert stale_outputs(tmp_path) == [(output, input_name)]

    # the same pair with the output written after the input is not stale, which is the ordinary case
    os.utime(tmp_path / output, (3_000, 3_000))
    assert stale_outputs(tmp_path) == []


def test_an_output_that_does_not_exist_is_not_stale(tmp_path):
    marker, inputs = INPUTS_OF_OUTPUT[0]
    write_rebuild_script(tmp_path, f"$processed/graph_{marker}_v5/nodes.parquet")
    (tmp_path / inputs[0]).parent.mkdir(parents=True, exist_ok=True)
    (tmp_path / inputs[0]).write_text("an input with no build yet")
    assert stale_outputs(tmp_path) == []


def test_an_outputs_time_is_the_newest_file_in_its_tree(tmp_path):
    """A built graph is a directory and the step checks for one file inside it, so the directory's own time is not
    what changed when it was written."""
    directory = tmp_path / "graph"
    directory.mkdir()
    (directory / "nodes.parquet").write_text("a")
    (directory / "edges.parquet").write_text("b")
    os.utime(directory / "nodes.parquet", (1_000, 1_000))
    os.utime(directory / "edges.parquet", (5_000, 5_000))
    os.utime(directory, (1_000, 1_000))
    assert newest_modification_time(directory) == 5_000
    assert newest_modification_time(directory / "nodes.parquet") == 1_000


@pytest.mark.parametrize("input_name", [name for _, names in INPUTS_OF_OUTPUT for name in names])
def test_every_input_the_guard_names_exists(input_name):
    """CLAUDE.md: a comment that names a file names one that exists. These are the tables the guard watches, so a
    rename that is not carried here would silently stop the guard watching anything."""
    assert (REPOSITORY_ROOT / input_name).exists(), input_name


def commit_file(root, path, text, when):
    """Write a file (text, or bytes when given bytes) and commit it with fixed dates, so the history of a test is the same
    on every run."""
    (root / path).parent.mkdir(parents=True, exist_ok=True)
    if isinstance(text, bytes):
        (root / path).write_bytes(text)
    else:
        (root / path).write_text(text)
    environment = {**os.environ, "GIT_AUTHOR_DATE": when, "GIT_COMMITTER_DATE": when,
                   "GIT_AUTHOR_NAME": "test", "GIT_AUTHOR_EMAIL": "test@example.com",
                   "GIT_COMMITTER_NAME": "test", "GIT_COMMITTER_EMAIL": "test@example.com"}
    subprocess.run(["git", "add", path], cwd=root, check=True, capture_output=True)
    subprocess.run(["git", "commit", "-q", "-m", f"add {path}"], cwd=root, check=True, capture_output=True,
                   env=environment)


def test_a_table_committed_before_its_generator_is_reported(tmp_path):
    """The third trap of the preflight: the derived BRENDA table is committed, not built, so neither of the other two
    checks looks at it, and on 2 November 2026 it held none of decision 9.88's no-activation rule."""
    table, generators = GENERATORS_OF_TABLE[0]
    generator = generators[0]
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=tmp_path, check=True, capture_output=True)
    commit_file(tmp_path, table, "the derived table\n", "2026-11-01T00:00:00+00:00")
    commit_file(tmp_path, generator, "the generator, changed after the table\n", "2026-11-02T00:00:00+00:00")
    assert tables_behind_their_generator(tmp_path) == [(table, generator)]

    # the ordinary case, the table regenerated after the change, reports nothing
    commit_file(tmp_path, table, "the derived table, regenerated\n", "2026-11-03T00:00:00+00:00")
    assert tables_behind_their_generator(tmp_path) == []


GENERATOR_CODE = '''"""Writes the derived table."""
import csv


def write(rows, path):
    """Each row as a line."""
    with open(path, "w") as handle:
        csv.writer(handle).writerows(rows)
'''


@pytest.mark.parametrize("edit, reported", [
    (lambda code: code.replace("import csv", "import csv  # the standard library's writer"), False),
    (lambda code: code.replace("Each row as a line.", "Each row as one line of the table, named in docs/."), False),
    (lambda code: code.replace('"w"', '"a"'), True),
], ids=["comment only", "docstring only", "code"])
def test_only_a_change_to_the_generators_code_puts_its_table_behind(tmp_path, edit, reported):
    """A commit that changes only a generator's comments or docstrings changes nothing it writes, so the table is not
    reported (20 November 2026: a reorganization of docs/ that changed one comment line and one module-docstring line of
    experiments/extract_brenda_enzyme_regulation.py made the commit-date comparison report the table as behind it)."""
    table, generators = GENERATORS_OF_TABLE[0]
    generator = generators[0]
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=tmp_path, check=True, capture_output=True)
    commit_file(tmp_path, generator, GENERATOR_CODE, "2026-11-01T00:00:00+00:00")
    commit_file(tmp_path, table, "the derived table\n", "2026-11-02T00:00:00+00:00")
    assert tables_behind_their_generator(tmp_path) == []
    commit_file(tmp_path, generator, edit(GENERATOR_CODE), "2026-11-03T00:00:00+00:00")
    assert tables_behind_their_generator(tmp_path) == ([(table, generator)] if reported else [])


def test_a_generator_that_does_not_parse_is_compared_as_text(tmp_path):
    """A version that is not valid Python cannot be compared by its syntax tree, so any change to its text counts."""
    table, generators = GENERATORS_OF_TABLE[0]
    generator = generators[0]
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=tmp_path, check=True, capture_output=True)
    commit_file(tmp_path, generator, "not python (\n", "2026-11-01T00:00:00+00:00")
    commit_file(tmp_path, table, "the derived table\n", "2026-11-02T00:00:00+00:00")
    commit_file(tmp_path, generator, "not python ( # edited\n", "2026-11-03T00:00:00+00:00")
    assert tables_behind_their_generator(tmp_path) == [(table, generator)]


def start_repository(tmp_path, generator_text, generator=None):
    """A repository holding a generator and then its table, so the table is current; returns (table, generator)."""
    table, generators = GENERATORS_OF_TABLE[0]
    generator = generator or generators[0]
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=tmp_path, check=True, capture_output=True)
    commit_file(tmp_path, generator, generator_text, "2026-11-01T00:00:00+00:00")
    commit_file(tmp_path, table, "the derived table\n", "2026-11-02T00:00:00+00:00")
    assert tables_behind_their_generator(tmp_path) == []
    return table, generator


@pytest.mark.parametrize("edit", [
    lambda code: code.replace('"""Writes the derived table."""', '"""Writes the derived table described in docs/records/."""'),
    lambda code: code.replace("import csv", "# the standard library's writer,\n# kept for its quoting\nimport csv"),
    lambda code: code.replace('"""Each row as a line."""', '"""Each row as a line.\n\n    Rows are written in order.\n    """'),
], ids=["module docstring", "comment that adds lines", "docstring that adds lines"])
def test_edits_that_move_lines_but_not_code_are_not_reported(tmp_path, edit):
    """A module docstring, and comments or docstrings that add lines, shift every later line number; the comparison
    leaves positions out, so none of these is a change."""
    table, generator = start_repository(tmp_path, GENERATOR_CODE)
    commit_file(tmp_path, generator, edit(GENERATOR_CODE), "2026-11-03T00:00:00+00:00")
    assert tables_behind_their_generator(tmp_path) == []


def test_class_and_async_function_docstrings_are_not_code(tmp_path):
    source = 'class Writer:\n    """One."""\n\n    async def write(self):\n        """Two."""\n        return 1\n'
    table, generator = start_repository(tmp_path, source)
    commit_file(tmp_path, generator, source.replace("One.", "One, edited.").replace("Two.", "Two, edited."),
                "2026-11-03T00:00:00+00:00")
    assert tables_behind_their_generator(tmp_path) == []


def test_a_code_change_committed_with_the_regenerated_table_is_current(tmp_path):
    """The table's own commit holds the new code, so the table holds its output: comparing against the commit before
    the table's would report it wrongly."""
    table, generator = start_repository(tmp_path, GENERATOR_CODE)
    (tmp_path / generator).write_text(GENERATOR_CODE.replace('"w"', '"a"'))
    (tmp_path / table).write_text("the derived table, regenerated\n")
    subprocess.run(["git", "add", generator, table], cwd=tmp_path, check=True, capture_output=True)
    subprocess.run(["git", "-c", "user.name=test", "-c", "user.email=test@example.com", "commit", "-q", "-m", "both"],
                   cwd=tmp_path, check=True, capture_output=True)
    assert tables_behind_their_generator(tmp_path) == []


def test_the_comparison_reads_head_and_not_the_working_tree(tmp_path):
    """An uncommitted edit is not what the rebuild of a clone reads, so it is not reported."""
    table, generator = start_repository(tmp_path, GENERATOR_CODE)
    (tmp_path / generator).write_text(GENERATOR_CODE.replace('"w"', '"a"'))
    assert tables_behind_their_generator(tmp_path) == []


def test_an_input_that_is_not_python_is_compared_byte_for_byte(tmp_path):
    """A corrections table changes the output with any byte, line endings included."""
    table, generators = GENERATORS_OF_TABLE[0]
    corrections = next(name for name in generators if name.endswith(".csv"))
    table, corrections = start_repository(tmp_path, "id,value\nA,1\n", generator=corrections)
    commit_file(tmp_path, corrections, b"id,value\r\nA,1\r\n", "2026-11-03T00:00:00+00:00")
    assert tables_behind_their_generator(tmp_path) == [(table, corrections)]


def test_a_coding_declaration_is_honoured_and_a_non_utf8_file_does_not_crash(tmp_path):
    """The same bytes under another coding line are different strings at run time, so the change counts; a file in
    latin-1 is valid Python and must not stop the preflight."""
    source = '# -*- coding: utf-8 -*-\nNAME = "\u00e9"\n'.encode("utf-8")
    table, generator = start_repository(tmp_path, source)
    commit_file(tmp_path, generator, source.replace(b"utf-8", b"latin-1"), "2026-11-03T00:00:00+00:00")
    assert tables_behind_their_generator(tmp_path) == [(table, generator)]
    latin = '# -*- coding: latin-1 -*-\nNAME = "\u00e9"\n'.encode("latin-1")
    commit_file(tmp_path, generator, latin, "2026-11-04T00:00:00+00:00")
    tables_behind_their_generator(tmp_path)  # runs without a UnicodeDecodeError


def test_a_git_failure_raises_instead_of_reading_as_a_change(tmp_path):
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=tmp_path, check=True, capture_output=True)
    commit_file(tmp_path, "unrelated.txt", "so the repository has a commit\n", "2026-11-01T00:00:00+00:00")
    with pytest.raises(RuntimeError, match="cat-file"):
        blob_bytes("0" * 40, tmp_path)


@pytest.mark.parametrize("generator", [name for _, names in GENERATORS_OF_TABLE for name in names if name.endswith(".py")])
def test_no_watched_script_reads_its_docstrings_at_run_time(generator):
    """Docstrings are left out of the comparison because they change nothing a script writes. A script that read
    __doc__ into its output would break that, so only argparse's description=__doc__, used for --help alone, is allowed."""
    module = ast.parse((REPOSITORY_ROOT / generator).read_text())
    allowed = {id(keyword.value) for node in ast.walk(module) if isinstance(node, ast.Call)
               for keyword in node.keywords if keyword.arg == "description"}
    readers = [node.lineno for node in ast.walk(module)
               if ((isinstance(node, ast.Name) and node.id == "__doc__")
                   or (isinstance(node, ast.Attribute) and node.attr == "__doc__")) and id(node) not in allowed]
    assert readers == [], f"{generator} reads __doc__ at lines {readers}"


def test_a_table_git_knows_nothing_of_is_not_reported(tmp_path):
    """A table git knows nothing of has no last commit to compare against; the guard says nothing rather than guessing,
    because a false report here would send an operator to regenerate a current table. (A shallow clone is a different
    case: git answers with the boundary commit, so main() does not run the comparison there.)"""
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=tmp_path, check=True, capture_output=True)
    commit_file(tmp_path, "unrelated.txt", "so the repository has a commit\n", "2026-11-01T00:00:00+00:00")
    assert tables_behind_their_generator(tmp_path) == []


@pytest.mark.parametrize("named", [name for table, generators in GENERATORS_OF_TABLE
                                   for name in (table, *generators)])
def test_every_table_and_generator_the_guard_names_exists(named):
    """CLAUDE.md: a comment that names a file names one that exists. A rename not carried here would stop the guard
    watching anything, silently."""
    from experiments.check_rebuild_inputs import REPOSITORY_ROOT

    assert (REPOSITORY_ROOT / named).exists(), named


def test_the_brenda_stage_regenerates_the_table_the_neuronal_step_reads():
    """The sequencing the handoff of 26 October 2026 named, now in the script rather than in a note: the stage runs the
    extraction and the mapping, maps against the split graph, and tells the operator what to rebuild when the table
    changes. Before 2 November 2026 none of these commands was in any script."""
    script_text = Path(REBUILD_SCRIPT).read_text()
    assert 'if [ "$stage" = "brenda" ]; then' in script_text
    brenda_stage = script_text.split('if [ "$stage" = "brenda" ]; then', 1)[1]
    for required in ("experiments/extract_brenda_enzyme_regulation.py",
                     "experiments/map_brenda_regulation_to_graph.py",
                     "graph_full_neuronal_split",
                     "configs/brenda_metabolite_enzyme_regulation.csv",
                     "configs/brenda_metabolite_enzyme_no_activation.csv"):
        assert required in brenda_stage, required
    # the stage must not delete the downstream graphs itself; it prints what to delete and leaves the choice
    assert "rm -rf" in brenda_stage and "DOWNSTREAM" in brenda_stage


def brenda_delete_list(script_text):
    """The paths the brenda stage's DOWNSTREAM message tells an operator to delete, with the script's variables filled
    in: every word after `rm -rf` on the message's lines, a line continued with a backslash read as one."""
    from experiments.check_rebuild_inputs import expand

    message = script_text.split("cat <<DOWNSTREAM\n", 1)[1].split("\nDOWNSTREAM\n", 1)[0]
    return [expand(word) for line in message.replace("\\\\\n", " ").splitlines() if line.strip().startswith("rm -rf")
            for word in line.split()[2:]]


def is_deleted_by(path, deleted):
    """True when a path is one of the deleted paths, lies inside a deleted directory or matches a deleted glob."""
    import fnmatch

    return any(path == name or path.startswith(name + "/") or fnmatch.fnmatch(path, name) for name in deleted)


DEFAULT_PATH_ARGUMENT = re.compile(r'add_argument\(\s*"(?P<flag>--[\w-]+)"[^\n]*?default=Path\("(?P<path>data/processed/[^"]+)"\)')


def outputs_built_by_default_from(script_text, deleted):
    """The outputs of every step whose script reads a deleted path by its own default: the step's output and each
    default of a flag naming an output (`--...output...`) that the step's command line does not set. A flag's default is
    read where the script writes it as `default=Path("data/processed/...")` on the add_argument line, which is how
    experiments/write_expression_tables.py names the per-node tables it reads; a default held in a constant or written
    on another line is not read here. A step whose command line sets the flag reads what the line names instead."""
    from experiments.check_rebuild_inputs import STEP_LINE, expand

    built = set()
    for line in script_text.replace("\\\n", " ").splitlines():
        match = STEP_LINE.match(line)
        if not match:
            continue
        command = line[match.end():]
        scripts = re.findall(r"experiments/\w+\.py", command)
        scripts += [module.replace(".", "/") + ".py" for module in re.findall(r"-m\s+([\w.]+)", command)]
        inputs, outputs = [], [expand(match.group("output"))]
        for script in scripts:
            for default in DEFAULT_PATH_ARGUMENT.finditer((REPOSITORY_ROOT / script).read_text()):
                if default.group("flag") in command.split():
                    continue
                (outputs if "output" in default.group("flag") else inputs).append(default.group("path"))
        if any(is_deleted_by(path, deleted) for path in inputs):
            built.update(outputs)
    return built


def test_the_brenda_stage_lists_every_output_the_preflight_watches_the_table_for():
    """When the derived BRENDA table changes, the brenda stage prints what to delete (its DOWNSTREAM message). Every step
    output the preflight watches the table for must be on that list, or the next run is refused on what the list left.
    Until 6 December 2026 it named the six graphs of the graphs stage alone, leaving the v5 drug graph and the per-node
    tables under node_descriptors/full_neuronal_* and cell_class_weights/full_neuronal_*. And nothing the table does not
    feed is on it: a path on the list either holds the key the preflight watches the table under or is built, by its
    step's defaults, from a path on the list (the next test)."""
    script_text = Path(REBUILD_SCRIPT).read_text()
    deleted = brenda_delete_list(script_text)
    markers = [marker for marker, inputs in INPUTS_OF_OUTPUT if "configs/brenda_metabolite_enzyme_regulation.csv" in inputs]
    assert markers and deleted
    resolved, _ = resolved_and_dynamic(step_outputs(script_text))
    watched = [output for output in resolved if any(marker in output for marker in markers)]
    for output in ("data/processed/graph_full_neuronal_split_binders_drugs_v5/nodes.parquet",
                   "data/processed/cell_class_weights/full_neuronal_split_drugs_v5_cell_class_weights.parquet",
                   "data/processed/node_descriptors/full_neuronal_descriptors_brain_expression.parquet"):
        assert output in watched, output
    for output in watched:
        assert is_deleted_by(output, deleted), output
    built_from_the_list = outputs_built_by_default_from(script_text, deleted)
    for path in deleted:
        assert any(marker in path for marker in markers) or path in built_from_the_list, path


def test_the_brenda_stage_lists_what_a_step_builds_by_default_from_a_path_it_deletes():
    """A step whose script reads a deleted path by its own default, and not on its command line, is invisible to the
    preflight when its output's path does not hold the key, and the skip rule keeps its output. That is
    experiments/write_expression_tables.py: it reads the merged neuronal graph and its brain-expression descriptors and
    cell-class weights, which the list deletes, and writes brain_expression/gene_expression_for_descriptors.parquet (its
    step's marker) and class_expression_for_weights.parquet, refusing to overwrite either. The build of 12 November 2026
    deleted the two by hand for this reason (docs/data_layer_rebuild.md); until 6 December 2026 the list left them out."""
    script_text = Path(REBUILD_SCRIPT).read_text()
    deleted = brenda_delete_list(script_text)
    built_from_the_list = outputs_built_by_default_from(script_text, deleted)
    for table in ("gene_expression_for_descriptors", "class_expression_for_weights"):
        assert f"data/processed/brain_expression/{table}.parquet" in built_from_the_list, (table, built_from_the_list)
    for output in built_from_the_list:
        assert is_deleted_by(output, deleted), output


def test_the_v5_drug_graph_reads_the_v5_carrier_table_the_fine_stage_writes_before_it():
    """Since 6 December 2026 the fine stage writes configs/drug_plasma_carriers_v5.csv from the label sentences of the
    v5 evidence table's drugs and the fraction-unbound database, and the v5 drug graph's step reads it; until then that
    step read the v4 table, so a drug the v4 table does not hold took no carrier. The graph step must name the table the
    fine stage writes, and the step writing it must run after the v5 evidence table whose drugs it reads, after the
    label fetch for those drugs, and before the graph, all within the fine stage. Since 14 December 2026 the writer also
    reads the other agencies' binding sentences of decision 9.176. Read from the script's text in the order the steps
    run."""
    from experiments.check_rebuild_inputs import STEP_LINE, expand

    lines = Path(REBUILD_SCRIPT).read_text().replace("\\\n", " ").splitlines()
    fine_start = lines.index('if [ "$stage" = "fine" ]; then')
    fine_end = next(index for index in range(fine_start, len(lines)) if lines[index] == "fi")
    steps = []
    for index, line in enumerate(lines):
        match = STEP_LINE.match(line)
        if match:
            steps.append((index, expand(match.group("output")), line[match.end():]))
    index_of = lambda output: next(index for index, step_output, _ in steps if step_output == output)
    command_of = lambda output: next(command for _, step_output, command in steps if step_output == output)

    graph = "data/processed/graph_full_neuronal_split_binders_drugs_v5/nodes.parquet"
    carrier_tables = re.findall(r"--carrier-table\s+(\S+)", command_of(graph))
    assert carrier_tables == ["configs/drug_plasma_carriers_v5.csv"], carrier_tables
    table = carrier_tables[0]
    writers = [step for step in steps if step[1] == table]
    assert len(writers) == 1, writers
    writer_command = command_of(table)
    assert "experiments/scope_label_plasma_binder_coverage.py" in writer_command, writer_command
    assert re.search(r"--carrier-table\s+" + re.escape(table) + r"(\s|$)", writer_command), writer_command
    assert re.search(r'--evidence-dir\s+"\$processed/evidence_full_v5"(\s|$)', writer_command), writer_command
    assert re.search(r"--second-agency-sentences\s+configs/second_agency_binding_sentences\.csv(\s|$)", writer_command), writer_command
    label_fetch = "data/raw/fda_labels/.complete_v5"
    assert re.search(r"fetch_fda_label_protein_binding\.py\s+--evidence-dir\s+\$processed/evidence_full_v5(\s|$)",
                     command_of(label_fetch)), command_of(label_fetch)
    evidence = "data/processed/evidence_full_v5/evidence_records.parquet"
    order = [index_of(output) for output in (evidence, label_fetch, table, graph)]
    assert order == sorted(order) and len(set(order)) == 4, order
    assert all(fine_start < index < fine_end for index in order), (fine_start, order, fine_end)
