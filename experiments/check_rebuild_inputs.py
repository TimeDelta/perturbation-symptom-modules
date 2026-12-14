"""Check scripts/rebuild_data_layer.sh before it runs: what it would skip, and what is stale.

Two traps this exists to catch, both of which have already cost a build.

**A step whose output exists is skipped.** `scripts/rebuild_data_layer.sh` says so in its own header ("Every step is
skipped when its output exists, so the script can be rerun after a stop"), which is what makes a rebuild resumable.
The cost is that a rebuild on a container that still holds earlier outputs keeps them and reports success. Decision
9.106 records the case: the build of 20 October 2026, which the owner had not asked for, wrote the same directory
names the real v5 will write, so a rebuild on that disk would have kept its graphs. This script lists what exists
before anything runs, so an operator sees what will be kept rather than discovering it afterwards.

**An output built before one of its input tables was regenerated is stale, and nothing says so.** The derived BRENDA
table feeds `experiments/build_neuronal_graph_variant.py`, so regenerating it after a neuronal graph is built leaves
that graph describing the old table while the skip rule keeps it. The BRENDA handoff of 26 October 2026 names the
ordering ("the derived table feeds build_neuronal_graph_variant.py, so regenerating it changes the graph. Either
regenerate it before the v5 rebuild's neuronal step [...] or rebuild the downstream variants afterwards"), and
decision 9.88's no-activation rule of 1 November 2026 means the table is regenerated at the next rebuild, so the
trap is live. This script compares each existing output's modification time against the inputs that build it and
fails when an input is newer.

**A committed derived table can be older than the script that generates it, and nothing says so.** The derived BRENDA
table is committed, not built by the rebuild, so the two checks above never look at it: the rebuild reads whatever is in
git. On 2 November 2026 it held no `no_activation` row, two days after decision 9.88's rule was built into
`experiments/extract_brenda_enzyme_regulation.py`, so a rebuild would have written a neuronal graph describing the rule
the owner replaced. This script compares each such table with the scripts and input files it is generated from: each
one as it stood in the table's last commit against the same file at HEAD. A Python file counts as changed only when its
syntax tree without docstrings differs, so an edit to comments or docstrings alone, a change of layout, or a change
later reverted is not counted: none changes what the script writes, and CLAUDE.md asks that comments be kept current
(20 November 2026: a reorganization of docs/ that changed one comment line and one module-docstring line of
`experiments/extract_brenda_enzyme_regulation.py` made the commit-date comparison this replaced report the table as
behind it). Any other file, or a Python file that does not parse, is compared byte for byte. A file absent from the
table's commit counts as changed, so a script renamed since then is reported until the table is regenerated. It reports
rather than refuses, because the regeneration cannot run first: it needs a gene-and-protein-split graph that only the
rebuild builds, which is why the regeneration is the rebuild's `brenda` stage (`scripts/rebuild_data_layer.sh`).
Commits, not modification times, because on a fresh clone every tracked file carries the checkout time and a
modification-time comparison between two tracked files says nothing. In a shallow clone the table's last commit may lie
beyond the clone's boundary, so the comparison is not made there and the script says so.

**A graph built before amendment item 37b's region rule is not skipped.** Since 12 December 2026 step() in the rebuild
script sets aside a graph whose nodes carry brain_expression_known but not hpa_brain_region_max, and every output built
from it, and builds them again (experiments/set_aside_predating_graphs.py). This script lists those graphs apart from the
outputs that will be skipped, so its count of what is kept stays true; which other outputs follow them is decided as the
rebuild runs, from the commands that name them.

What it does not do: it watches only the inputs INPUTS_OF_OUTPUT lists, and a committed table a step reads that the list
leaves out is not watched (the comment above it names those left out on 6 December 2026). It does not check that an
input's *contents* are current, only its modification time, so a table edited and restored looks unchanged. On a fresh
clone every tracked file carries the checkout time, which is earlier than anything built afterwards, so the comparison
is only ever triggered by a regeneration during or after a build, which is the case that matters. It changes nothing
and runs no step.

Usage, from the repository root:
  PYTHONPATH=. python experiments/check_rebuild_inputs.py            # report, and fail on a stale output
  PYTHONPATH=. python experiments/check_rebuild_inputs.py --quiet    # the failures only
"""
from __future__ import annotations

import argparse
import ast
import re
import subprocess
from pathlib import Path

from experiments.set_aside_predating_graphs import SET_ASIDE_DIRECTORY, graph_directory_of, graph_predates_region_rule

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
REBUILD_SCRIPT = REPOSITORY_ROOT / "scripts" / "rebuild_data_layer.sh"
# The shell variables the rebuild script sets, so a step's output path can be read without running it. Read from the
# script's own assignments (lines 24, 25, 191, 200, 206, 263 and 264 on 2 November 2026); `descriptors` and `weights`
# are set inside a stage, so a parser that knew only the first two left nine of the 61 step outputs unexpanded and
# silently unchecked, which tests/test_check_rebuild_inputs.py now fails on.
SHELL_VARIABLES = {"processed": "data/processed", "log_directory": "data/processed/rebuild_logs",
                   "descriptors": "data/processed/node_descriptors", "weights": "data/processed/cell_class_weights",
                   "atlas": "data/raw/siletti_cellxgene"}
STEP_LINE = re.compile(r"^\s*step\s+(?P<output>\"[^\"]+\"|\S+)\s")
# The two forms of a step output the script builds at run time, read from the script's own text (since 6 December
# 2026; before then both were reported as unchecked): `$graph` takes each word of the `for graph in ...; do` loop
# around the step, and `$suffix`, inside the evidence_build function, takes the first argument of each
# `evidence_build "<suffix>" ...` call, the function's steps being read at each call in the order the script runs them.
GRAPH_LOOP = re.compile(r"^\s*for\s+graph\s+in\s+(?P<words>[^;$]*);\s*do\s*$")
LOOP_START = re.compile(r"^\s*for\s.*;\s*do\s*$")  # any loop whose body is on the lines that follow
LOOP_END = re.compile(r"^\s*done\s*$")
EVIDENCE_BUILD_DEFINITION = re.compile(r"^evidence_build\(\)\s*\{\s*$")
EVIDENCE_BUILD_CALL = re.compile(r'^\s*evidence_build\s+"(?P<suffix>[^"$]*)"(?:\s|$)')
RUN_TIME_VARIABLES = ("graph", "suffix")

# Which committed tables each kind of output is built from. The key is a substring of the output path, so one entry
# covers every output whose path holds it; the values are the inputs whose regeneration makes that output stale. Each
# is read from the defaults or the flags of the script the rebuild calls for that output (checked 6 December 2026):
#   graph_full: mechanistic_pathway_learning/graph/build_physiology_graph.py reads the Human-GEM corrections, the
#     curated edge sign overrides and the admitted receptor-G-alpha couplings, and every graph built on graph_full
#     holds the key in its path, so its variants are stale with it. Until 6 December 2026 the couplings sat under
#     "neuronal", which experiments/build_neuronal_graph_variant.py does not read, and the other two were not watched;
#   neuronal: experiments/build_neuronal_graph_variant.py reads the BRENDA table, the presynaptic receptors, the
#     oxidant targets and sources, the curated dead-end mechanisms and the alternative members (the last two watched
#     since 6 December 2026); experiments/build_cell_class_weights.py, whose output's path holds the key, also reads the
#     alternative members;
#   the drug graphs: experiments/build_drug_entry_node_variant.py reads the carrier table its step names, the default
#     configs/drug_plasma_carriers.csv for the v3 graph (the key's slash keeps it to that directory) and the v4 table
#     for the two v4 graphs, and the neomorphic alleles for the v5 graph; the v5 assembler reads the neomorphic alleles
#     too, under --allele-perturbations. The v5 carrier table was not listed until 14 December 2026, when it had been
#     committed: the fine stage writes it, so it is in the tree only once a session commits it, and the test that every
#     input named here exists would have failed before then. The v5 carrier table itself is written from the other
#     agencies' binding sentences of decision 9.176 (configs/second_agency_binding_sentences.csv), watched since that day.
#     The clearing enzymes stay under the coarser "drugs", as they were before 6 December 2026;
#   the v5 label tables (watched since 6 December 2026, when the fine stage began passing decision 9.92's flags): the
#     two v5 label selections (key better_v2_full_v5) read the statin-trial negatives under
#     --statin-trial-negatives-as-negative (9.92 (c)) and the fine crosswalk under their placebo flags;
#     experiments/build_phenopacket_counts.py (phenopacket_store_v5, 9.92 (a) and (b)) reads the minimum assessment
#     ages, the fine crosswalk, and under its default --key allele the mechanism adjudications and the neomorphic
#     alleles; the v5 assembler (evidence_full_v5, and evidence_full_v5_reliability, which holds the key) reads the
#     mechanism adjudications as well as the neomorphic alleles under --allele-perturbations, and the fine crosswalk;
#     and the OnSIDES, placebo-arm and FAERS steps of the fine stage read the fine crosswalk.
#   edge_evidence: experiments/build_edge_evidence.py reads the G-protein-to-cyclase evidence status of decision
#     9.97 (configs/g_protein_cyclase_edge_evidence.csv) for every graph whose per-edge evidence it builds.
#   These are keyed to the outputs that read each input themselves. Only the inputs listed here are watched, each for
#   the outputs whose path holds its key. A committed table a step reads that is not listed is not watched, and many are
#   not (checked 6 December 2026 against the step command lines): the coarse crosswalk docs/symptom_crosswalk.csv; the
#   IMPC crosswalks, configs/impc_symptom_crosswalk_fine.csv among them; on the v5 assembler's command lines,
#   configs/rejected_sider_indications.csv, configs/curated_label_events.csv and
#   configs/open_targets_fine_constructs.csv; on those lines and the v5 OnSIDES step's, the drug wiring of decisions
#   9.117 and 9.121 (the script's $drug_wiring: configs/admitted_atc_prefixes.csv, configs/atc_code_supplements.csv,
#   configs/perturbation_identity_overrides.csv, configs/excluded_drug_perturbations.csv,
#   configs/psychiatric_drug_additions_v4_draft.csv and configs/curated_drug_targets.csv); and
#   configs/trial_outcome_scale_crosswalk.csv, which the trial outcome step reads by default. The drug wiring, the
#   rejected indications, the curated label events, the fine IMPC crosswalk and the scale crosswalk are among the
#   configs docs/data_layer_rebuild.md names as the reason every v5 table was rebuilt on 12 November 2026. An edit to a
#   table not listed here after a build is not reported, and the skip rule keeps the outputs built on the old version.
#   Staleness is also followed from one output to another only where a path holds the key of what it is built on, as the
#   graphs built on graph_full and on the neuronal graph do: the v5 selections, built from the Phenopacket counts and
#   the v5 evidence table, and the v5 drug graph, built from that table, are not reported when only those are stale.
INPUTS_OF_OUTPUT: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("graph_full", ("configs/human_gem_corrections.csv",
                    "configs/curated_edge_sign_overrides.csv",
                    "configs/admitted_receptor_g_alpha_coupling.csv")),
    ("neuronal", ("configs/brenda_metabolite_enzyme_regulation.csv",
                  "docs/curated_presynaptic_receptors.csv",
                  "docs/curated_oxidant_targets.csv",
                  "docs/curated_oxidant_sources.csv",
                  "docs/curated_dead_end_mechanisms.csv",
                  "docs/curated_alternative_members.csv")),
    ("binders_drugs/", ("configs/drug_plasma_carriers.csv",)),
    ("binders_drugs_v4", ("configs/drug_plasma_carriers_v4.csv",)),
    ("binders_drugs_v5", ("configs/neomorphic_alleles.csv", "configs/drug_plasma_carriers_v5.csv")),
    ("drug_plasma_carriers_v5", ("configs/second_agency_binding_sentences.csv",)),
    ("evidence_full_v5", ("configs/neomorphic_alleles.csv",
                          "configs/allele_mechanism_adjudications.csv",
                          "docs/symptom_crosswalk_fine.csv")),
    ("drugs", ("configs/drug_clearing_enzymes.csv",)),
    ("better_v2_full_v5", ("configs/statin_trial_negatives.csv",
                           "docs/symptom_crosswalk_fine.csv")),
    ("phenopacket_store_v5", ("configs/symptom_minimum_assessment_age.csv",
                              "docs/symptom_crosswalk_fine.csv",
                              "configs/allele_mechanism_adjudications.csv",
                              "configs/neomorphic_alleles.csv")),
    ("onsides_v5", ("docs/symptom_crosswalk_fine.csv",)),
    ("clinical_trials_v5", ("docs/symptom_crosswalk_fine.csv",)),
    ("faers_v5", ("docs/symptom_crosswalk_fine.csv",)),
    ("edge_evidence", ("configs/g_protein_cyclase_edge_evidence.csv",)),
)


# Committed derived tables, and the scripts and input files their content follows from. These are not built by the
# rebuild - they are in git and the rebuild reads them - so neither check above covers them; this pairing is what makes a
# table that predates its own rule visible. configs/brenda_metabolite_enzyme_regulation.csv is written by the mapping
# script from the records the extraction script writes (decision 9.88), and since 20 November 2026 (4c9ec119) the mapping
# reads Human-GEM's metabolites through the corrections applied where the model is read: the corrections table, the
# module that applies it, and the module whose human_gem_metabolites_by_chebi() indexes the result. A change to any of them
# can leave the committed table behind; a code change anywhere in those two modules counts, not only in the functions the
# mapping calls.
GENERATORS_OF_TABLE: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("configs/brenda_metabolite_enzyme_regulation.csv",
     ("experiments/extract_brenda_enzyme_regulation.py", "experiments/map_brenda_regulation_to_graph.py",
      "mechanistic_pathway_learning/graph/human_gem_corrections.py", "configs/human_gem_corrections.csv",
      "mechanistic_pathway_learning/evidence/laboratory_abnormality_labels.py")),
)


def git(arguments: list[str], root: Path) -> subprocess.CompletedProcess:
    """A git command's result as bytes, never raising."""
    return subprocess.run(["git", *arguments], cwd=root, capture_output=True, check=False)


def repository_is_shallow(root: Path = REPOSITORY_ROOT) -> bool:
    """True when the clone holds truncated history (as mechanistic_pathway_learning.documentation.repository_is_shallow,
    kept here so the preflight imports nothing from the package)."""
    return git(["rev-parse", "--is-shallow-repository"], root).stdout.decode().strip() == "true"


def last_commit_hash(path: str, root: Path = REPOSITORY_ROOT) -> str | None:
    """The last commit touching this path, or None when git knows nothing of it (an untracked file). In a shallow clone
    this is the clone's boundary commit when the real one lies beyond it, which is why main() does not run the
    comparison there."""
    result = git(["log", "-1", "--format=%H", "--", path], root)
    commit = result.stdout.decode().strip()
    return commit if result.returncode == 0 and commit else None


def blob_id(path: str, commit: str, root: Path = REPOSITORY_ROOT) -> str | None:
    """The id of the file at this path in that commit, or None when the commit does not hold it. Read from the tree, so a
    partial clone needs no download for it. A git failure raises with git's own message rather than reading as absent."""
    result = git(["ls-tree", "--full-tree", commit, "--", path], root)
    if result.returncode != 0:
        raise RuntimeError(f"git ls-tree {commit} -- {path} failed: {result.stderr.decode().strip()}")
    entry = result.stdout.decode().strip()
    return entry.split()[2] if entry else None


def blob_bytes(blob: str, root: Path = REPOSITORY_ROOT) -> bytes:
    """A file's bytes from its id; a git failure (for example a partial clone with its remote out of reach) raises with
    git's own message."""
    result = git(["cat-file", "blob", blob], root)
    if result.returncode != 0:
        raise RuntimeError(f"git cat-file blob {blob} failed: {result.stderr.decode().strip()}")
    return result.stdout


def code_without_docstrings(source: bytes) -> str | None:
    """A Python source's syntax tree with every docstring dropped, as text to compare; comments, layout and line numbers
    never reach it. Parsed from bytes, so a coding declaration is honoured. None when the source does not parse, so the
    caller compares the bytes instead."""
    try:
        module = ast.parse(source)
    except (SyntaxError, ValueError):
        return None
    for node in ast.walk(module):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and node.body:
            first = node.body[0]
            is_docstring = isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant)
            if is_docstring and isinstance(first.value.value, str):
                node.body = node.body[1:] or [ast.Pass()]
    return ast.dump(module, include_attributes=False)


def code_changed(before: bytes, after: bytes, path: str) -> bool:
    """Whether a file differs between two versions in a way that can change what it produces. A Python file is compared
    by its syntax tree without docstrings, so comments, docstrings and layout alone are not a change; anything else, or a
    version that does not parse, is compared byte for byte."""
    if path.endswith(".py"):
        before_code, after_code = code_without_docstrings(before), code_without_docstrings(after)
        if before_code is not None and after_code is not None:
            return before_code != after_code
    return before != after


def tables_behind_their_generator(root: Path = REPOSITORY_ROOT) -> list[tuple[str, str]]:
    """(table, generator) for every committed derived table one of whose scripts or input files differs at HEAD from its
    version in the table's last commit, so the committed table may not hold that version's output. Assumes full
    history; main() does not call it in a shallow clone. See the module docstring for what counts as a difference."""
    behind = []
    for table, generators in GENERATORS_OF_TABLE:
        table_commit = last_commit_hash(table, root)
        if table_commit is None:
            continue
        for generator in generators:
            current = blob_id(generator, "HEAD", root)
            if current is None:
                continue  # not in HEAD: the test of every named file's existence catches a rename not carried here
            then = blob_id(generator, table_commit, root)
            if then is None:
                behind.append((table, generator))
            elif then != current and code_changed(blob_bytes(then, root), blob_bytes(current, root), generator):
                behind.append((table, generator))
    return behind


def expand(path_text: str) -> str:
    """A step's output path with the script's own variables filled in, and its quotes dropped."""
    expanded = path_text.strip().strip('"')
    for name, value in SHELL_VARIABLES.items():
        expanded = expanded.replace(f"${{{name}}}", value).replace(f"${name}", value)
    return expanded


def substitute(path_text: str, variable: str, value: str) -> str:
    """A path with one shell variable, `$name` or `${name}`, replaced by a value."""
    return re.sub(r"\$(?:\{" + variable + r"\}|" + variable + r"\b)", lambda _: value, path_text)


def step_outputs(script_text: str) -> list[str]:
    """Every output path the rebuild script's steps name, in the order the script runs them, with the script's own
    variables filled in, and the two run-time forms expanded from the script's own text: a step inside a
    `for graph in ...; do` loop gives one path per word of the loop, and the steps of the evidence_build function give
    one path each per `evidence_build "<suffix>" ...` call, at the call. Raises ValueError when either form can no
    longer be read (a loop or a call written another way, a function with steps and no call read, or a `$graph` or
    `$suffix` left in a path), because a path this parser silently left out would be a step the preflight never checks.
    A path still holding another `$` is reported by resolved_and_dynamic as built at run time."""
    lines = script_text.splitlines()
    function_steps, outside_the_function, in_function = [], [], False
    for line in lines:
        if EVIDENCE_BUILD_DEFINITION.match(line):
            in_function = True
        elif in_function and line.rstrip() == "}":
            in_function = False
        elif in_function:
            match = STEP_LINE.match(line)
            if match:
                function_steps.append(match.group("output"))
        else:
            outside_the_function.append(line)
    if in_function:
        raise ValueError("scripts/rebuild_data_layer.sh: the evidence_build function has no closing brace this parser can read")

    # the open loops around the current line, innermost last: the words of a `for graph` loop, None for any other loop
    outputs, loops, calls = [], [], 0
    for line in outside_the_function:
        if re.match(r"^\s*for\s+graph\b", line):
            graph_loop = GRAPH_LOOP.match(line)
            if not graph_loop or not graph_loop.group("words").split():
                raise ValueError(f"a `for graph` loop whose words this parser cannot read, so the paths of its steps cannot be expanded: {line.strip()}")
            loops.append(graph_loop.group("words").split())
            continue
        if LOOP_START.match(line):
            loops.append(None)
            continue
        if LOOP_END.match(line):
            if not loops:
                raise ValueError("a `done` with no loop this parser read open")
            loops.pop()
            continue
        call = EVIDENCE_BUILD_CALL.match(line)
        if call:
            calls += 1
            outputs.extend(expand(substitute(output, "suffix", call.group("suffix"))) for output in function_steps)
            continue
        if re.match(r"^\s*evidence_build\s", line):
            raise ValueError(f"an evidence_build call whose suffix is not a quoted literal, so its paths cannot be expanded: {line.strip()}")
        match = STEP_LINE.match(line)
        if match:
            paths = [match.group("output")]
            for words in loops:
                if words is not None:
                    paths = [substitute(path, "graph", word) for path in paths for word in words]
            outputs.extend(expand(path) for path in paths)
    if loops:
        raise ValueError("a loop this parser read open is never closed by a `done` line")
    if function_steps and calls == 0:
        raise ValueError("the evidence_build function writes steps but no evidence_build \"<suffix>\" call was read")
    unexpanded = [output for output in outputs if any(re.search(r"\$(?:\{" + name + r"\}|" + name + r"\b)", output) for name in RUN_TIME_VARIABLES)]
    if unexpanded:
        raise ValueError(f"step outputs that still hold $graph or $suffix after expansion: {unexpanded}")
    return outputs


def resolved_and_dynamic(outputs: list[str]) -> tuple[list[str], list[str]]:
    """(the paths this script can check, the paths it cannot). A path is dynamic when it still holds a `$` after
    step_outputs has filled in the script's variables and expanded `$graph` and `$suffix`, that is a variable the rebuild
    sets at run time that this parser does not know. On the script of 6 December 2026 there is none: until that date
    `$suffix` (an argument of the evidence_build function) and `$graph` (the variable of the loop over the graph
    directories whose edge evidence is built) were reported here. Any such step is reported and not checked, rather than
    dropped, so the report never understates how much of the rebuild it covers."""
    resolved = [output for output in outputs if "$" not in output]
    dynamic = [output for output in outputs if "$" in output]
    return resolved, dynamic


def newest_modification_time(path: Path) -> float:
    """The newest modification time in a file, or in a directory's tree. A built graph is a directory, and the step
    checks for one file inside it, so the directory's own time is not what changed when it was written."""
    if path.is_file():
        return path.stat().st_mtime
    return max((entry.stat().st_mtime for entry in path.rglob("*") if entry.is_file()), default=path.stat().st_mtime)


def stale_outputs(root: Path = REPOSITORY_ROOT) -> list[tuple[str, str]]:
    """(output, input) for every existing output an input was regenerated after, newest input first."""
    stale = []
    resolved, _ = resolved_and_dynamic(step_outputs((root / "scripts" / "rebuild_data_layer.sh").read_text()))
    for output in resolved:
        output_path = root / output
        if not output_path.exists():
            continue
        built_at = newest_modification_time(output_path)
        for marker, inputs in INPUTS_OF_OUTPUT:
            if marker not in output:
                continue
            for input_name in inputs:
                input_path = root / input_name
                if input_path.exists() and input_path.stat().st_mtime > built_at:
                    stale.append((output, input_name))
    return stale


def predating_graphs(existing: list[str], root: Path = REPOSITORY_ROOT) -> list[str]:
    """The existing step outputs that are a graph's nodes.parquet built before item 37b's region rule, which the rebuild
    does not skip (module docstring)."""
    processed = root / SHELL_VARIABLES["processed"]
    return [output for output in existing
            if graph_directory_of(root / output, processed) is not None and graph_predates_region_rule(root / output)]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--quiet", action="store_true", help="print the failures only, for a call from the rebuild script")
    arguments = parser.parse_args()

    outputs = step_outputs(REBUILD_SCRIPT.read_text())
    resolved, dynamic = resolved_and_dynamic(outputs)
    existing = [output for output in resolved if (REPOSITORY_ROOT / output).exists()]
    predating = predating_graphs(existing)
    present = [output for output in existing if output not in predating]
    if not arguments.quiet:
        # a step inside the graph loop or the evidence_build function is counted once per path it writes
        print(f"{len(outputs)} step outputs, of which {len(resolved)} have a path this check can resolve: "
              f"{len(present)} of those already exist and would be SKIPPED, {len(resolved) - len(present)} would be built")
        for output in present:
            print(f"   skipped  {output}")
        if not existing:
            print("   (none of the resolvable outputs exists: this is a clean rebuild)")
        if predating:
            print(f"{len(predating)} existing graphs predate amendment item 37b's region rule (no hpa_brain_region_max); "
                  f"the rebuild sets each aside in {SHELL_VARIABLES['processed']}/{SET_ASIDE_DIRECTORY} and builds it again, "
                  "with the outputs built from it:")
            for output in predating:
                print(f"   rebuilt  {output}")
        if dynamic:
            print(f"{len(dynamic)} step outputs are built at run time from a variable this check does not know and are NOT checked here:")
            for output in dynamic:
                print(f"   unchecked  {output}")

    stale = stale_outputs()
    if stale:
        print("\nSTALE: an output exists that one of its inputs was regenerated after, so the rebuild would keep it:")
        for output, input_name in stale:
            print(f"   {output}  is older than  {input_name}")
        print("Delete the output and run the rebuild again, or regenerate the input before the step that reads it.")
        raise SystemExit(1)
    if repository_is_shallow():
        print("\nNOT CHECKED: this clone is shallow, so a committed derived table's last commit may lie beyond its "
              "boundary and the comparison with its generators would be wrong. Deepen it (git fetch --depth=1000 origin "
              "main) and run this again.")
        behind = []
    else:
        behind = tables_behind_their_generator()
    if behind:
        print("\nBEHIND: a committed derived table was committed without the current version of a script or input it is "
              "generated from, so it may not hold that version's output:")
        for table, generator in behind:
            print(f"   {table}  was last committed without the current version of  {generator}")
        print("The rebuild reads the committed table, so the graph it writes describes the older version. Regenerate it "
              "with the brenda stage (bash scripts/rebuild_data_layer.sh brenda), which runs after the graphs stage "
              "because the mapping needs the split graph that stage builds, then rerun the graphs stage on the new "
              "table. This is reported and not refused for that reason.")
    if not arguments.quiet:
        print("\nNo existing output is older than an input that builds it.")


if __name__ == "__main__":
    main()
