"""Test 2 of decision 9.162: score the model's derived relief against the treatment distinctions guidelines draw.

Decision 9.162 (the owner, 5 December 2026) asks "whether the modules separate presentations that current guidelines
treat differently, a known-answer check against knowledge outside the training labels". The input format, the loader
and the scoring are mechanistic_pathway_learning/evaluation/guideline_distinctions.py (its docstring states them);
relief is read from the readout by `derived_relief` of mechanistic_pathway_learning/models/derived_relief.py, as test 1
(experiments/run_planted_treatment_differentiation.py) reads it. Interpreting a score is a research step (CLAUDE.md,
"Models") and is not done here.

Two modes:

  --synthetic: the check of the scoring on synthetic inputs (mechanistic_pathway_learning/evaluation/
    synthetic_treatment_world.py). For each world seed, guideline rows are coded from the planted truth and written
    through the loader; each is scored under every choice (the defaults and each alternative, one at a time) against
    three readouts: `planted` (the planted model, the ceiling), `noisy` (the planted drives and links with noise) and
    `unrelated` (another world's arrays under the same identifiers, which should score at chance); and, under the
    defaults, against the planted readout with the treatments' compounds shuffled over the treatments --shuffles
    times, which should score at chance with p at most 0.05 about one time in twenty. The page says in its first lines
    that its inputs are synthetic and that nothing on it is evidence. The first world's rows are written beside the
    page as a worked example of the format.
  --input CSV --readout JSON: a sourced run, for when the Fable passes deliver rows and a readout of the trained model
    exists. The loader checks every row against the readout and, for a sourced file, each row's `source` against
    --bibliography; the page reports every rejected row and why, and the score under every choice.

Writes, by default, docs/generated/treatment_guideline_distinctions_synthetic.md, its .json and
docs/generated/treatment_guideline_distinctions_synthetic_rows.csv (synthetic), or
docs/generated/treatment_guideline_distinctions.md and its .json (sourced). Run from the repository root:
  PYTHONPATH=. python experiments/run_guideline_distinctions_test.py --synthetic --workers 4
  PYTHONPATH=. python experiments/run_guideline_distinctions_test.py --input ROWS.csv --readout READOUT.json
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
from mechanistic_pathway_learning.evaluation.guideline_distinctions import (
    CHOICE_PROPOSALS,
    GUIDELINE_COLUMNS,
    GuidelineScoring,
    every_choice,
    load_guideline_rows,
    score_guideline_distinctions,
)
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

SCRIPT = "experiments/run_guideline_distinctions_test.py"
ARMS = ("planted", "noisy", "unrelated")
SYNTHETIC_OUTPUTS = (Path("docs/generated/treatment_guideline_distinctions_synthetic.md"),
                     Path("docs/generated/treatment_guideline_distinctions_synthetic.json"),
                     Path("docs/generated/treatment_guideline_distinctions_synthetic_rows.csv"))
SOURCED_OUTPUTS = (Path("docs/generated/treatment_guideline_distinctions.md"),
                   Path("docs/generated/treatment_guideline_distinctions.json"))
SHUFFLE_STREAM, SCORE_STREAM = 61_000, 62_000
NOISE = {"drive_noise": 1.0, "link_noise": 1.0}

FORMAT_RULES = [
    "One file is wholly synthetic (every `source` is `synthetic`) or wholly sourced; a mix, a missing or unknown column "
    "or an empty file is refused as a whole.",
    "A row is rejected, with its line and every reason, for an empty required cell, a `direction` other than `for` or "
    "`against`, a `for` row without a whole-number `tier` from 1 or an `against` row with one, an empty or repeated "
    "identifier in a list, a `read_on` that is not a date or is after the day of the run, a symptom or compound the "
    "readout does not hold, a sourced `source` that is not a key of the bibliography, a presentation mapped to "
    "different symptoms or a treatment to different compounds on two lines, a guideline naming two sources, or a "
    "guideline coding one treatment in one presentation on two lines.",
    "Identifiers: `symptom_ids` and `compound_ids` are the readout's; `presentation_id` and `treatment_id` are the "
    "file's own, one meaning for the whole file, so two guidelines' statements about one presentation or treatment "
    "meet.",
    "The readout (format `relief_readout/1`, mechanistic_pathway_learning/evaluation/treatment_differentiation.py) holds "
    "each compound's module drive, the induces links and the leaks, and names the graph and model run it was measured "
    "on. The registered head has no readout yet: route (b) of 9.131 \"is not applied to the registered head\".",
]

LEFT_OUT = [
    "Nothing is measured on v5 or any release of the project's graph or labels, and no guideline is read: the inputs "
    "and the readouts are synthetic.",
    "The planted truth is a patient with one module half active; presentations made of several modules, and patients "
    "whose other modules are not at rest, are not generated.",
    "Each synthetic guideline codes from the planted truth without error; guidelines that err or disagree with each "
    "other are not generated (the scoring counts conflicting contrasts, and none arise here).",
    "The readout's drive is one exposure per compound; doses are not modelled.",
]


def mean_sd(values: list[float]) -> str:
    finite = [value for value in values if value is not None and np.isfinite(value)]
    return "n/a" if not finite else f"{np.mean(finite):.3f} ({np.std(finite):.3f})"


def choice_label(scoring: GuidelineScoring, default: GuidelineScoring) -> str:
    changed = [(name, value) for name, value in asdict(scoring).items() if value != asdict(default)[name]]
    if not changed:
        return "defaults"
    name, value = changed[0]
    return f"{name} = {'/'.join(value) if isinstance(value, tuple) else value}"


# ---------------------------------------------------------------------------------------------------------------------
# Synthetic mode
# ---------------------------------------------------------------------------------------------------------------------

def run_world(job: tuple) -> dict:
    """One synthetic world: its rows through the loader, every choice on every arm, and the shuffled inputs."""
    seed, draws, shuffles, shuffle_draws = job
    started = time.time()
    world = synthetic.planted_world(seed)
    rows = synthetic.synthetic_guideline_rows(world)
    readouts = {"planted": world.readout, "noisy": synthetic.noisy_readout(world, **NOISE),
                "unrelated": synthetic.unrelated_readout(world)}
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "rows.csv"
        write_rows(path, GUIDELINE_COLUMNS, rows)
        loaded = load_guideline_rows(path, world.readout)
        default = GuidelineScoring(draws=draws)
        arms = []
        for index, arm in enumerate(ARMS):
            scores = [score_guideline_distinctions(loaded.rows, readouts[arm], scoring,
                                                   np.random.default_rng([seed, SCORE_STREAM, index, choice]))
                      for choice, scoring in enumerate(every_choice(default))]
            arms.append({"arm": arm, "measured_on": readouts[arm].measured_on,
                         "scores": [{**score, "label": choice_label(scoring, default)}
                                    for score, scoring in zip(scores, every_choice(default))]})
        treatments = sorted({row["treatment_id"] for row in loaded.rows})
        compounds_of = {row["treatment_id"]: row["compound_ids"] for row in loaded.rows}
        generator = np.random.default_rng([seed, SHUFFLE_STREAM])
        shuffled_records = []
        for repeat in range(shuffles):
            mapping = dict(zip(treatments, generator.permutation([compounds_of[name] for name in treatments])))
            write_rows(path, GUIDELINE_COLUMNS, [{**row, "compound_ids": mapping[row["treatment_id"]]} for row in rows])
            shuffled = load_guideline_rows(path, world.readout)
            record = score_guideline_distinctions(shuffled.rows, world.readout, replace(default, draws=shuffle_draws),
                                                  np.random.default_rng([seed, SHUFFLE_STREAM, repeat]))
            shuffled_records.append({"score": record["score"], "p": record["null"]["p"] if record["null"] else None})
    return {"seed": seed, "rows": len(rows), "rejected": [rejection.as_record() for rejection in loaded.rejected],
            "kept": len(loaded.rows), "example_rows": rows, "arms": arms, "shuffled": shuffled_records,
            "seconds": time.time() - started}


def score_of(world: dict, arm: str, label: str) -> dict:
    entry = next(entry for entry in world["arms"] if entry["arm"] == arm)
    return next(score for score in entry["scores"] if score["label"] == label)


def synthetic_page(worlds: list[dict], arguments: argparse.Namespace, stamp: str, commit: str, today: str, seconds: float,
                   example: Path) -> str:
    labels = [score["label"] for score in worlds[0]["arms"][0]["scores"]]
    settings, guideline_settings = synthetic.SyntheticWorldSettings(), synthetic.SyntheticGuidelineSettings()
    lines = [f"<!-- {stamp} -->", "", "# Test 2 of decision 9.162 on synthetic inputs: guideline distinctions", "",
             synthetic_statement("test 2"), "", stamp, "",
             f"Every number on this page was measured by this run, on {today} at commit {commit}, on synthetic worlds and "
             "synthetic guideline rows built by `mechanistic_pathway_learning/evaluation/synthetic_treatment_world.py`. "
             "The scoring is `score_guideline_distinctions` of `mechanistic_pathway_learning/evaluation/"
             "guideline_distinctions.py`, which reads derived relief by `derived_relief` as test 1 does; its docstring "
             "states the unit, the score and the null. The page exists so that the Fable passes that source test 2 have a "
             "fixed format to deliver into and a scoring already checked; interpreting a score is a research step "
             "(CLAUDE.md, \"Models\") and is not done here.", "",
             "## The input format", "",
             "One CSV, one row per statement of one guideline about one treatment in one presentation "
             f"(`GUIDELINE_COLUMNS`). The synthetic rows of world {worlds[0]['seed']} are written beside this page as a "
             f"worked example, `{example}`.", ""]
    lines += column_table(GUIDELINE_COLUMNS)
    lines += [""] + [f"- {rule}" for rule in FORMAT_RULES]
    lines += ["", "## Choices for the owner", ""] + choice_lines(CHOICE_PROPOSALS)
    lines += ["", "## The synthetic world", "",
              f"- {settings.num_modules} modules, {settings.num_symptoms} symptoms ({settings.symptoms_per_module} per "
              f"module, distinct random sets, link {settings.planted_link}, background {settings.background_link}, leak "
              f"{settings.leak}); {settings.num_compounds} compounds, each opposing one module (drive {settings.own_drive}), "
              f"a second with probability {settings.second_probability} (drive {settings.second_drive}), and raising a "
              f"third with probability {settings.raise_probability} (drive {settings.raise_drive}).",
              "- Presentation k is module k's symptoms; its planted truth is a patient with module k half active and every "
              "other module at rest, relief the fall of the noisy-OR probability of the presentation's symptoms under the "
              "compound (computed apart from derived relief, as test 1's planted truth is).",
              f"- Treatments: every compound alone and {guideline_settings.group_treatments} groups of two compounds "
              f"opposing the same module. {guideline_settings.num_guidelines} guidelines, each covering "
              f"{guideline_settings.presentations_per_guideline} presentations and {guideline_settings.treatments_per_guideline} "
              f"treatments, ranked by the planted truth into {guideline_settings.num_tiers} tiers, `against` below "
              f"{guideline_settings.against_below}; the last {guideline_settings.first_choice_only} codes its first tier only.",
              f"- Readouts: `planted` (the planted arrays), `noisy` (drive noise sd {NOISE['drive_noise']:g}, link-logit "
              f"noise sd {NOISE['link_noise']:g}), `unrelated` (another world's arrays under the same identifiers).",
              f"- World seeds {arguments.seeds}; {arguments.draws} draws for the null where it is not exact; "
              f"{seconds:.0f} s with {arguments.workers} workers.",
              f"- Command: `PYTHONPATH=. python {SCRIPT} {arguments.command_line}`", "",
              "The loader read every world's rows: " + "; ".join(
                  f"seed {world['seed']}, {world['rows']} rows, {len(world['rejected'])} rejected" for world in worlds) + ".", "",
              "## The planted check", "",
              "Under the defaults. Score: the share of contrasts on which the model's difference in differences has the "
              "guideline's sign, averaged within each guideline and then over guidelines; chance 0.5. Mean (sd) over "
              "worlds; p of each world against the null of permuted treatments.", "",
              "| readout | score | contrasts | p per world | worlds with p <= 0.05 |", "|---|---|---|---|---|"]
    for arm in ARMS:
        records = [score_of(world, arm, "defaults") for world in worlds]
        ps = [record["null"]["p"] if record["null"] else None for record in records]
        lines.append(f"| {arm} | {mean_sd([r['score'] for r in records])} | {np.mean([r['contrasts'] for r in records]):.0f} "
                     f"| {', '.join(formatted_p(p) for p in ps)} | {sum(p is not None and p <= 0.05 for p in ps)} of {len(ps)} |")
    lines += ["", "## Every choice", "",
              "The defaults, then each alternative alone. Each cell: the mean score (sd) over worlds, and the worlds with p <= "
              "0.05.", "", "| choice | " + " | ".join(ARMS) + " |", "|---" * (1 + len(ARMS)) + "|"]
    for label in labels:
        cells = []
        for arm in ARMS:
            records = [score_of(world, arm, label) for world in worlds]
            significant = sum(record["null"] is not None and record["null"]["p"] <= 0.05 for record in records)
            cells.append(f"{mean_sd([r['score'] for r in records])}, {significant} of {len(records)}")
        lines.append(f"| {label} | " + " | ".join(cells) + " |")
    shuffled = [entry for world in worlds for entry in world["shuffled"]]
    ps = np.asarray([entry["p"] for entry in shuffled if entry["p"] is not None])
    lines += ["", "## Shuffled inputs", "",
              f"The planted readout, under the defaults with {arguments.shuffle_draws} draws, on each world's rows with the "
              f"treatments' compounds shuffled over the treatments, {arguments.shuffles} times per world "
              f"({len(shuffled)} in all). Chance is a score of 0.5 and p at most 0.05 about one time in twenty.", "",
              "| shuffles | mean score (sd) | share with p <= 0.05 | mean p |", "|---|---|---|---|",
              f"| {len(shuffled)} | {mean_sd([entry['score'] for entry in shuffled])} | "
              f"{(ps <= 0.05).mean() if len(ps) else float('nan'):.3f} | {ps.mean() if len(ps) else float('nan'):.3f} |", "",
              "## What the run leaves out", ""]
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
    lines = [f"<!-- {stamp} -->", "", "# Test 2 of decision 9.162: guideline distinctions", "", kind, "", stamp, "",
             readout_statement(readout, arguments.readout), "",
             f"Measured on {today} at commit {commit}. The scoring is `score_guideline_distinctions` of "
             "`mechanistic_pathway_learning/evaluation/guideline_distinctions.py`; interpreting a score is a research step "
             "(CLAUDE.md, \"Models\") and is not done here.", "",
             "## Rejected rows", ""] + rejection_lines(loaded.rejected)
    lines += ["", "## Score under the defaults", "",
              f"Score {default['score']:.3f} over {default['contrasts']} contrasts ({default['ties']} tied, "
              f"{default['conflicting_contrasts']} drawn in opposite directions by two guidelines); chance 0.5; p "
              f"{formatted_p(default['null']['p'] if default['null'] else None)} "
              f"({default['null']['permutations'] if default['null'] else 'no null'} permutations).", "",
              "| guideline | contrasts | agreement |", "|---|---|---|"]
    lines += [f"| {entry['guideline_id']} | {entry['contrasts']} | {entry['agreement']:.3f} |" for entry in default["per_guideline"]]
    lines += ["", "## Every choice", "", "| choice | score | contrasts | p |", "|---|---|---|---|"]
    lines += [f"| {score['label']} | {score['score']:.3f} | {score['contrasts']} | "
              f"{formatted_p(score['null']['p'] if score['null'] else None)} |" for score in scores]
    lines += ["", "## Choices for the owner", ""] + choice_lines(CHOICE_PROPOSALS)
    lines += ["", "## Every contrast under the defaults", "",
              "| guideline | presentations | treatments | guideline direction | model difference | agreement |",
              "|---|---|---|---|---|---|"]
    lines += [f"| {c['guideline_id']} | {' / '.join(c['presentations'])} | {' / '.join(c['treatments'])} | "
              f"{c['guideline_direction']:+d} | {c['model_difference']:.4g} | {c['agreement']} |"
              for c in default.get("contrast_list", [])]
    lines += ["", "## The input format", ""] + column_table(GUIDELINE_COLUMNS) + [""] + [f"- {rule}" for rule in FORMAT_RULES]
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
    mode.add_argument("--input", type=Path, help="a guideline-distinction CSV (GUIDELINE_COLUMNS)")
    parser.add_argument("--readout", type=Path, help="the readout JSON a sourced run scores against")
    parser.add_argument("--bibliography", type=Path, default=DEFAULT_BIBLIOGRAPHY, help="checked against a sourced `source`")
    parser.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2, 3, 4])
    parser.add_argument("--draws", type=int, default=GuidelineScoring.draws)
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
        write_rows(example, GUIDELINE_COLUMNS, worlds[0]["example_rows"])
        markdown.write_text(synthetic_page(worlds, arguments, stamp, commit, today, seconds, example))
        data.write_text(json.dumps({
            "stamp": stamp, "commit": commit, "date": today, "command": arguments.command_line, "seconds": seconds,
            "synthetic": True, "measured_on": "synthetic worlds only; nothing here is evidence",
            "columns": [asdict(column) for column in GUIDELINE_COLUMNS], "format_rules": FORMAT_RULES,
            "choices_proposed": [{"choice": name, "default": default, "alternatives": alternatives}
                                 for name, default, alternatives in CHOICE_PROPOSALS],
            "settings": {"world": asdict(synthetic.SyntheticWorldSettings()),
                         "guidelines": asdict(synthetic.SyntheticGuidelineSettings()), "noise": NOISE},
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
    bibliography = bibliography_keys(arguments.bibliography)
    loaded = load_guideline_rows(arguments.input, readout, bibliography)
    for rejection in loaded.rejected:
        print(f"line {rejection.line} rejected: {'; '.join(rejection.reasons)}", flush=True)
    default = GuidelineScoring(draws=arguments.draws)
    scores = [{**score_guideline_distinctions(loaded.rows, readout, scoring, np.random.default_rng([SCORE_STREAM, index]),
                                              details=index == 0), "label": choice_label(scoring, default)}
              for index, scoring in enumerate(every_choice(default))]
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
