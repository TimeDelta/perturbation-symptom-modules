"""Test 3 of decision 9.162: score each compound's derived relief profile against item-level effects from trials.

Decision 9.162 (the owner, 5 December 2026) asks "whether each compound's derived relief profile matches published
trial analyses that report effects per symptom item". The input format, the loader and the scoring are
mechanistic_pathway_learning/evaluation/trial_item_effects.py (its docstring states them); relief is read from the
readout by `derived_relief` of mechanistic_pathway_learning/models/derived_relief.py, as test 1
(experiments/run_planted_treatment_differentiation.py) reads it. Interpreting a score is a research step (CLAUDE.md,
"Models") and is not done here.

Two modes:

  --synthetic: the check of the scoring on synthetic inputs (mechanistic_pathway_learning/evaluation/
    synthetic_treatment_world.py). For each world seed, trial rows are coded from the planted truth and written through
    the loader; each is scored under every choice (the defaults and each alternative, one at a time) against three
    readouts: `planted` (the planted model, the ceiling), `noisy` (the planted drives and links with noise) and
    `unrelated` (another world's arrays under the same identifiers, which should score at chance); and, under the
    defaults, against the planted readout with shuffled inputs --shuffles times each way: the arm compounds permuted
    over the analyses (redrawn while any analysis would get its own comparator as its arm), and each analysis's effects
    permuted over its items. Both should score at chance. The page says in its first lines that its inputs are
    synthetic and that nothing on it is evidence. The first world's rows are written beside the page as a worked
    example of the format.
  --input CSV --readout JSON: a sourced run, for when the Fable passes deliver rows and a readout of the trained model
    exists. The loader checks every row against the readout and, for a sourced file, each row's `source` against
    --bibliography; the page reports every rejected row and why, and the score under every choice.

Writes, by default, docs/generated/treatment_trial_item_effects_synthetic.md, its .json and
docs/generated/treatment_trial_item_effects_synthetic_rows.csv (synthetic), or
docs/generated/treatment_trial_item_effects.md and its .json (sourced). Run from the repository root:
  PYTHONPATH=. python experiments/run_trial_item_effects_test.py --synthetic --workers 4
  PYTHONPATH=. python experiments/run_trial_item_effects_test.py --input ROWS.csv --readout READOUT.json
"""
from __future__ import annotations

import argparse
import json
import multiprocessing
import re
import sys
import tempfile
import time
from dataclasses import asdict, replace
from datetime import date
from pathlib import Path

import numpy as np

from mechanistic_pathway_learning.evaluation import synthetic_treatment_world as synthetic
from mechanistic_pathway_learning.evaluation.treatment_differentiation import (
    DEFAULT_BIBLIOGRAPHY,
    bibliography_keys,
    choice_lines,
    column_table,
    formatted_p,
    load_readout,
    readout_statement,
    rejection_lines,
    synthetic_statement,
    write_rows,
)
from mechanistic_pathway_learning.evaluation.trial_item_effects import (
    CHOICE_PROPOSALS,
    TRIAL_ITEM_COLUMNS,
    ZERO_DRIVE_COMPARATORS,
    TrialItemScoring,
    every_choice,
    load_trial_item_rows,
    score_trial_item_effects,
)

SCRIPT = "experiments/run_trial_item_effects_test.py"
ARMS = ("planted", "noisy", "unrelated")
SHUFFLES = ("compounds", "items")
SYNTHETIC_OUTPUTS = (Path("docs/generated/treatment_trial_item_effects_synthetic.md"),
                     Path("docs/generated/treatment_trial_item_effects_synthetic.json"),
                     Path("docs/generated/treatment_trial_item_effects_synthetic_rows.csv"))
SOURCED_OUTPUTS = (Path("docs/generated/treatment_trial_item_effects.md"),
                   Path("docs/generated/treatment_trial_item_effects.json"))
SHUFFLE_STREAM, SCORE_STREAM = 71_000, 72_000
NOISE = {"drive_noise": 1.0, "link_noise": 1.0}

FORMAT_RULES = [
    "One file is wholly synthetic (every `source` is `synthetic`) or wholly sourced; a mix, a missing or unknown column "
    "or an empty file is refused as a whole.",
    "A row is rejected, with its line and every reason, for an empty required cell, an arm of several compounds, an arm "
    "that is its own comparator, an `effect` that is not a finite number, an `effect_measure` not in the list, an "
    "`improvement_is` other than `positive` or `negative`, a `standard_error` below 0 or a count below 1, an empty or "
    "repeated symptom identifier, a `read_on` that is not a date or is after the day of the run, a symptom or compound "
    "the readout does not hold, a sourced `source` that is not a key of the bibliography, an analysis whose rows differ "
    "in trial, arm, comparator, time point, scale, effect measure, sign convention or source, an item given twice in "
    "one analysis, or one item of one scale mapped to different symptoms on two lines.",
    "Identifiers: `compound_id`, a compound `comparator` and `symptom_ids` are the readout's; `analysis_id` is the "
    "file's own; `trial_id` is the trial's registry number where it has one.",
    "The readout (format `relief_readout/1`, mechanistic_pathway_learning/evaluation/treatment_differentiation.py) holds "
    "each compound's module drive, the induces links and the leaks, and names the graph and model run it was measured "
    "on. The registered head has no readout yet: route (b) of 9.131 \"is not applied to the registered head\".",
]

LEFT_OUT = [
    "Nothing is measured on v5 or any release of the project's graph or labels, and no trial is read: the inputs and "
    "the readouts are synthetic.",
    "The synthetic trial population has every module half active; populations defined by a presentation are not "
    "generated.",
    "Item effects carry noise of one size for every item, and a common item effect against placebo that every compound "
    "shares; floor and ceiling effects of a scale, and items reported only when they differ, are not generated.",
    "The readout's drive is one exposure per compound; doses and dose arms are not modelled.",
]


def mean_sd(values: list[float]) -> str:
    finite = [value for value in values if value is not None and np.isfinite(value)]
    return "n/a" if not finite else f"{np.mean(finite):.3f} ({np.std(finite):.3f})"


def choice_label(scoring: TrialItemScoring, default: TrialItemScoring) -> str:
    changed = [(name, value) for name, value in asdict(scoring).items() if value != asdict(default)[name]]
    if not changed:
        return "defaults"
    name, value = changed[0]
    return f"{name} = {'/'.join(value) if isinstance(value, tuple) else value}"


# ---------------------------------------------------------------------------------------------------------------------
# Synthetic mode
# ---------------------------------------------------------------------------------------------------------------------

def compounds_shuffled(rows: list[dict], generator: np.random.Generator) -> list[dict]:
    """The rows with the arm compounds permuted over the analyses, the permutation redrawn while any analysis would get
    its own comparator as its arm."""
    arms = sorted({row["compound_id"] for row in rows})
    comparators = {(row["analysis_id"], row["compound_id"], row["comparator"]) for row in rows
                   if row["comparator"] not in ZERO_DRIVE_COMPARATORS}
    for _ in range(10_000):
        mapping = dict(zip(arms, generator.permutation(arms)))
        if all(mapping[arm] != comparator for _, arm, comparator in comparators):
            return [{**row, "compound_id": mapping[row["compound_id"]]} for row in rows]
    raise RuntimeError("no permutation keeps every arm apart from its comparator")


def items_shuffled(rows: list[dict], generator: np.random.Generator) -> list[dict]:
    """The rows with each analysis's effects permuted over its items (its sign convention is one for the analysis)."""
    by_analysis: dict[str, list[int]] = {}
    for index, row in enumerate(rows):
        by_analysis.setdefault(row["analysis_id"], []).append(index)
    shuffled = [dict(row) for row in rows]
    for indices in by_analysis.values():
        for target, source in zip(indices, generator.permutation(indices)):
            shuffled[target]["effect"] = rows[source]["effect"]
    return shuffled


def run_world(job: tuple) -> dict:
    """One synthetic world: its rows through the loader, every choice on every arm, and the shuffled inputs."""
    seed, draws, shuffles, shuffle_draws = job
    started = time.time()
    world = synthetic.planted_world(seed)
    rows = synthetic.synthetic_trial_rows(world)
    readouts = {"planted": world.readout, "noisy": synthetic.noisy_readout(world, **NOISE),
                "unrelated": synthetic.unrelated_readout(world)}
    default = TrialItemScoring(draws=draws)
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "rows.csv"
        write_rows(path, TRIAL_ITEM_COLUMNS, rows)
        loaded = load_trial_item_rows(path, world.readout)
        arms = []
        for index, arm in enumerate(ARMS):
            arms.append({"arm": arm, "measured_on": readouts[arm].measured_on, "scores": [
                {**score_trial_item_effects(loaded.rows, readouts[arm], scoring,
                                            np.random.default_rng([seed, SCORE_STREAM, index, choice])),
                 "label": choice_label(scoring, default)}
                for choice, scoring in enumerate(every_choice(default))]})
        shuffled_records = {name: [] for name in SHUFFLES}
        for kind_index, (kind, shuffle) in enumerate((("compounds", compounds_shuffled), ("items", items_shuffled))):
            generator = np.random.default_rng([seed, SHUFFLE_STREAM, kind_index])
            for repeat in range(shuffles):
                write_rows(path, TRIAL_ITEM_COLUMNS, shuffle(rows, generator))
                shuffled = load_trial_item_rows(path, world.readout)
                record = score_trial_item_effects(shuffled.rows, world.readout, replace(default, draws=shuffle_draws),
                                                  np.random.default_rng([seed, SHUFFLE_STREAM, kind_index, repeat]))
                shuffled_records[kind].append({"score": record["score"], "null_mean": record["null"]["null_mean"],
                                               "p": record["null"]["p"], "rejected": len(shuffled.rejected)})
    return {"seed": seed, "rows": len(rows), "rejected": [rejection.as_record() for rejection in loaded.rejected],
            "kept": len(loaded.rows), "example_rows": rows, "arms": arms, "shuffled": shuffled_records,
            "seconds": time.time() - started}


def score_of(world: dict, arm: str, label: str) -> dict:
    entry = next(entry for entry in world["arms"] if entry["arm"] == arm)
    return next(score for score in entry["scores"] if score["label"] == label)


def synthetic_page(worlds: list[dict], arguments: argparse.Namespace, stamp: str, commit: str, today: str, seconds: float,
                   example: Path) -> str:
    labels = [score["label"] for score in worlds[0]["arms"][0]["scores"]]
    settings, trial_settings = synthetic.SyntheticWorldSettings(), synthetic.SyntheticTrialSettings()
    lines = [f"<!-- {stamp} -->", "", "# Test 3 of decision 9.162 on synthetic inputs: trial item effects", "",
             synthetic_statement("test 3"), "", stamp, "",
             f"Every number on this page was measured by this run, on {today} at commit {commit}, on synthetic worlds and "
             "synthetic trial rows built by `mechanistic_pathway_learning/evaluation/synthetic_treatment_world.py`. The "
             "scoring is `score_trial_item_effects` of `mechanistic_pathway_learning/evaluation/trial_item_effects.py`, "
             "which reads derived relief by `derived_relief` as test 1 does; its docstring states the unit, the score and "
             "the null. The page exists so that the Fable passes that source test 3 have a fixed format to deliver into "
             "and a scoring already checked; interpreting a score is a research step (CLAUDE.md, \"Models\") and is not "
             "done here.", "",
             "## The input format", "",
             "One CSV, one row per item of one analysis (`TRIAL_ITEM_COLUMNS`). The synthetic rows of world "
             f"{worlds[0]['seed']} are written beside this page as a worked example, `{example}`.", ""]
    lines += column_table(TRIAL_ITEM_COLUMNS)
    lines += [""] + [f"- {rule}" for rule in FORMAT_RULES]
    lines += ["", "## Choices for the owner", ""] + choice_lines(CHOICE_PROPOSALS)
    lines += ["", "## The synthetic world", "",
              f"- The world of test 2's synthetic page: {settings.num_modules} modules, {settings.num_symptoms} symptoms, "
              f"{settings.num_compounds} compounds (mechanistic_pathway_learning/evaluation/synthetic_treatment_world.py).",
              f"- {trial_settings.num_scales} scales of {trial_settings.items_per_scale} items, each item one or two "
              f"symptoms; one or two analyses per compound on a random scale, each item reported with probability "
              f"{trial_settings.item_report_probability}; an active comparator with probability "
              f"{trial_settings.active_comparator_probability}, else placebo.",
              f"- The planted truth: a population with every module half active; an item's relief is the fall of the "
              f"noisy-OR probability of its symptoms under the compound (computed apart from derived relief). The effect is "
              f"{trial_settings.effect_scale:g} times the truth of the arm minus the comparator's, plus, against placebo, a "
              f"common item effect every compound shares (sd {trial_settings.common_item_sd:g}), plus noise (sd "
              f"{trial_settings.noise_sd:g}), reported with a random sign convention.",
              f"- Readouts: `planted`, `noisy` (drive noise sd {NOISE['drive_noise']:g}, link-logit noise sd "
              f"{NOISE['link_noise']:g}), `unrelated` (another world's arrays under the same identifiers).",
              f"- World seeds {arguments.seeds}; {arguments.draws} draws for the null where it is not exact; "
              f"{seconds:.0f} s with {arguments.workers} workers.",
              f"- Command: `PYTHONPATH=. python {SCRIPT} {arguments.command_line}`", "",
              "The loader read every world's rows: " + "; ".join(
                  f"seed {world['seed']}, {world['rows']} rows, {len(world['rejected'])} rejected" for world in worlds) + ".", "",
              "## The planted check", "",
              "Under the defaults. Score: the Spearman correlation of each analysis's item improvements with its own "
              "compound's derived relief profile, averaged within each compound and then over compounds. Null mean: the "
              "same score with the arm compounds permuted over the analyses, which is chance here (items every compound "
              "improves make it more than 0). Mean (sd) over worlds; p of each world.", "",
              "| readout | score | null mean | analyses | p per world | worlds with p <= 0.05 |", "|---|---|---|---|---|---|"]
    for arm in ARMS:
        records = [score_of(world, arm, "defaults") for world in worlds]
        ps = [record["null"]["p"] if record["null"] else None for record in records]
        lines.append(f"| {arm} | {mean_sd([r['score'] for r in records])} | {mean_sd([r['null']['null_mean'] for r in records])} "
                     f"| {np.mean([r['analyses'] for r in records]):.0f} | {', '.join(formatted_p(p) for p in ps)} "
                     f"| {sum(p is not None and p <= 0.05 for p in ps)} of {len(ps)} |")
    lines += ["", "## Every choice", "",
              "The defaults, then each alternative alone. Each cell: the mean score (sd) over worlds, the mean null mean, and "
              "the worlds with p <= 0.05. Under `statistic = own_rank` the score is a mean rank, 1 the best, and smaller is "
              "better.", "", "| choice | " + " | ".join(ARMS) + " |", "|---" * (1 + len(ARMS)) + "|"]
    for label in labels:
        cells = []
        for arm in ARMS:
            records = [score_of(world, arm, label) for world in worlds]
            significant = sum(record["null"] is not None and record["null"]["p"] <= 0.05 for record in records)
            null_means = [record["null"]["null_mean"] for record in records if record["null"]]
            cells.append(f"{mean_sd([r['score'] for r in records])}, null {np.mean(null_means):.3f}, {significant} of {len(records)}")
        lines.append(f"| {label} | " + " | ".join(cells) + " |")
    lines += ["", "## Shuffled inputs", "",
              f"The planted readout, under the defaults with {arguments.shuffle_draws} draws, on each world's rows shuffled "
              f"{arguments.shuffles} times per world each way: `compounds`, the arm compounds permuted over the analyses "
              "(the permutation redrawn while an analysis would get its own comparator); `items`, each analysis's effects "
              "permuted over its items. At chance the score is near its null mean and p is at most 0.05 about one time in "
              "twenty.", "",
              "| shuffle | shuffles | mean score (sd) | mean null mean | share with p <= 0.05 | mean p | rows rejected |",
              "|---|---|---|---|---|---|---|"]
    for kind in SHUFFLES:
        entries = [entry for world in worlds for entry in world["shuffled"][kind]]
        ps = np.asarray([entry["p"] for entry in entries])
        lines.append(f"| {kind} | {len(entries)} | {mean_sd([entry['score'] for entry in entries])} | "
                     f"{np.mean([entry['null_mean'] for entry in entries]):.3f} | {(ps <= 0.05).mean():.3f} | {ps.mean():.3f} | "
                     f"{sum(entry['rejected'] for entry in entries)} |")
    lines += ["", "## What the run leaves out", ""]
    lines += [f"- {item}" for item in LEFT_OUT]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------------------------------------------------
# Sourced mode
# ---------------------------------------------------------------------------------------------------------------------

def sourced_page(loaded, readout, scores: list[dict], arguments: argparse.Namespace, stamp: str, commit: str, today: str) -> str:
    default = scores[0]
    kind = ("**Synthetic inputs: every row scored on this page was made by a generator, and nothing on it is evidence.**"
            if loaded.synthetic else f"**Sourced inputs: {len(loaded.rows)} of the {loaded.total_rows} rows of "
            f"`{loaded.path}` are scored; every row names where it was read.**")
    null = default["null"]
    lines = [f"<!-- {stamp} -->", "", "# Test 3 of decision 9.162: trial item effects", "", kind, "", stamp, "",
             readout_statement(readout, arguments.readout), "",
             f"Measured on {today} at commit {commit}. The scoring is `score_trial_item_effects` of "
             "`mechanistic_pathway_learning/evaluation/trial_item_effects.py`; interpreting a score is a research step "
             "(CLAUDE.md, \"Models\") and is not done here.", "",
             "## Rejected rows", ""] + rejection_lines(loaded.rejected)
    lines += ["", "## Score under the defaults", "",
              f"Score {default['score']:.3f} over {default['analyses']} analyses of {default['compounds']} compounds; null "
              f"mean {null['null_mean'] if null else float('nan'):.3f}; p {formatted_p(null['p'] if null else None)} "
              f"({null['permutations'] if null else 'no null'} permutations).", ""]
    if default["excluded_analyses"]:
        lines += ["Left out: " + "; ".join(f"{entry['analysis_id']} ({entry['reason']})" for entry in default["excluded_analyses"]) + ".", ""]
    lines += ["| analysis | compound | comparator | items | own correlation | own rank |", "|---|---|---|---|---|---|"]
    lines += [f"| {entry['analysis_id']} | {entry['compound_id']} | {entry['comparator']} | {entry['items']} | "
              f"{'undefined' if entry['own_correlation'] is None else format(entry['own_correlation'], '.3f')} | {entry['own_rank']:g} |"
              for entry in default["per_analysis"]]
    lines += ["", "## Every choice", "", "| choice | score | null mean | p |", "|---|---|---|---|"]
    lines += [f"| {score['label']} | {score['score']:.3f} | "
              f"{score['null']['null_mean'] if score['null'] else float('nan'):.3f} | "
              f"{formatted_p(score['null']['p'] if score['null'] else None)} |" for score in scores]
    lines += ["", "## Choices for the owner", ""] + choice_lines(CHOICE_PROPOSALS)
    lines += ["", "## The input format", ""] + column_table(TRIAL_ITEM_COLUMNS) + [""] + [f"- {rule}" for rule in FORMAT_RULES]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------------------------------------------------

def run_one_job(job: tuple) -> dict:
    from threadpoolctl import threadpool_limits

    with threadpool_limits(1):
        return run_world(job)


def main(argv: list[str] | None = None) -> None:
    from mechanistic_pathway_learning.documentation import provenance_stamp

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--synthetic", action="store_true", help="check the scoring on synthetic inputs")
    mode.add_argument("--input", type=Path, help="a trial item-effect CSV (TRIAL_ITEM_COLUMNS)")
    parser.add_argument("--readout", type=Path, help="the readout JSON a sourced run scores against")
    parser.add_argument("--bibliography", type=Path, default=DEFAULT_BIBLIOGRAPHY, help="checked against a sourced `source`")
    parser.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2, 3, 4])
    parser.add_argument("--draws", type=int, default=TrialItemScoring.draws)
    parser.add_argument("--shuffles", type=int, default=100)
    parser.add_argument("--shuffle-draws", type=int, default=1_000)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--markdown-output", type=Path)
    parser.add_argument("--json-output", type=Path)
    parser.add_argument("--example-output", type=Path, help="synthetic mode: where the first world's rows are written")
    arguments = parser.parse_args(argv)
    arguments.command_line = " ".join(sys.argv[1:] if argv is None else argv)
    today = date.today().isoformat()
    if arguments.synthetic:
        markdown = arguments.markdown_output or SYNTHETIC_OUTPUTS[0]
        data = arguments.json_output or SYNTHETIC_OUTPUTS[1]
        example = arguments.example_output or SYNTHETIC_OUTPUTS[2]
        stamp = provenance_stamp(SCRIPT, ["synthetic worlds built by mechanistic_pathway_learning/evaluation/synthetic_treatment_world.py (no data file)"])
        commit = re.search(r"at commit ([0-9a-f]+(?:-dirty)?)", stamp).group(1)
        jobs = [(seed, arguments.draws, arguments.shuffles, arguments.shuffle_draws) for seed in arguments.seeds]
        started = time.time()
        if arguments.workers > 1:
            with multiprocessing.get_context("spawn").Pool(arguments.workers) as pool:
                worlds = list(pool.imap(run_one_job, jobs))
        else:
            worlds = [run_one_job(job) for job in jobs]
        seconds = time.time() - started
        for world in worlds:
            print(f"world {world['seed']}: {world['seconds']:.0f} s, {world['kept']} of {world['rows']} rows kept", flush=True)
        write_rows(example, TRIAL_ITEM_COLUMNS, worlds[0]["example_rows"])
        markdown.write_text(synthetic_page(worlds, arguments, stamp, commit, today, seconds, example))
        data.write_text(json.dumps({
            "stamp": stamp, "commit": commit, "date": today, "command": arguments.command_line, "seconds": seconds,
            "synthetic": True, "measured_on": "synthetic worlds only; nothing here is evidence",
            "columns": [asdict(column) for column in TRIAL_ITEM_COLUMNS], "format_rules": FORMAT_RULES,
            "choices_proposed": [{"choice": name, "default": default, "alternatives": alternatives}
                                 for name, default, alternatives in CHOICE_PROPOSALS],
            "settings": {"world": asdict(synthetic.SyntheticWorldSettings()), "trials": asdict(synthetic.SyntheticTrialSettings()),
                         "noise": NOISE},
            "left_out": LEFT_OUT, "example_rows": str(example),
            "worlds": [{key: value for key, value in world.items() if key != "example_rows"} for world in worlds]},
            indent=1) + "\n")
        return
    if arguments.readout is None:
        parser.error("a sourced run needs --readout")
    readout = load_readout(arguments.readout)
    markdown = arguments.markdown_output or SOURCED_OUTPUTS[0]
    data = arguments.json_output or SOURCED_OUTPUTS[1]
    stamp = provenance_stamp(SCRIPT, [str(arguments.input), str(arguments.readout), str(arguments.bibliography)])
    commit = re.search(r"at commit ([0-9a-f]+(?:-dirty)?)", stamp).group(1)
    loaded = load_trial_item_rows(arguments.input, readout, bibliography_keys(arguments.bibliography))
    for rejection in loaded.rejected:
        print(f"line {rejection.line} rejected: {'; '.join(rejection.reasons)}", flush=True)
    default = TrialItemScoring(draws=arguments.draws)
    scores = [{**score_trial_item_effects(loaded.rows, readout, scoring, np.random.default_rng([SCORE_STREAM, index])),
               "label": choice_label(scoring, default)} for index, scoring in enumerate(every_choice(default))]
    markdown.write_text(sourced_page(loaded, readout, scores, arguments, stamp, commit, today))
    data.write_text(json.dumps({
        "stamp": stamp, "commit": commit, "date": today, "command": arguments.command_line, "synthetic": loaded.synthetic,
        "input": str(arguments.input), "readout": {"path": str(arguments.readout), "measured_on": readout.measured_on,
                                                    "measured_date": readout.measured_date, "synthetic": readout.synthetic},
        "rows": loaded.total_rows, "kept": len(loaded.rows), "rejected": [rejection.as_record() for rejection in loaded.rejected],
        "choices_proposed": [{"choice": name, "default": default_text, "alternatives": alternatives}
                             for name, default_text, alternatives in CHOICE_PROPOSALS],
        "scores": scores}, indent=1) + "\n")


if __name__ == "__main__":
    main()
