"""One-off edit: control 3's summary counts fits that ended non-finite and re-aggregates each run with the current code."""
from pathlib import Path

path = Path("experiments/ph_optimum_planted_controls.py")
text = path.read_text()


def replace(old: str, new: str) -> None:
    global text
    assert text.count(old) == 1, old[:90]
    text = text.replace(old, new)


replace('''def summarise_control3(data: dict) -> list[str]:
    lines = []
    runs = data["runs"]
''', '''def finite_fit(run: dict) -> bool:
    """Whether a control 3 fit ended with every fitted centre and width and its held-out loss finite."""
    values = [protein["fitted_centre"] for protein in run["proteins"]] + [protein["fitted_width"] for protein in run["proteins"]] + [run["held_out_loss"]]
    return bool(np.isfinite(values).all())


def summarise_control3(data: dict) -> list[str]:
    """Markdown tables of a control 3 result file. Each run's by-group readings are recomputed with control3_aggregate
    as it now stands, so that a correction to the reading applies to fits already made."""
    lines = []
    runs = [{**run, "by_group": control3_aggregate(run)} for run in data["runs"]]
''')
replace('''                  "| held-out loss: fitted | planted | centres set to rest (M4) | largest unconverged | seconds |",
                  "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]''', '''                  "| held-out loss: fitted | planted | centres set to rest (M4) | largest unconverged | non-finite fits | seconds |",
                  "|" + "---|" * 16]''')
replace('''                             f"| {max(run['largest_unconverged_perturbations'] for run in chosen)} | {number(mean_over_seeds([run['seconds'] for run in chosen]), 1)} |")''',
        '''                             f"| {max(run['largest_unconverged_perturbations'] for run in chosen)} | {sum(not finite_fit(run) for run in chosen)} of {len(chosen)} "
                             f"| {number(mean_over_seeds([run['seconds'] for run in chosen]), 1)} |")''')
replace('''              "| arm | group | B, edge gates off | B, edge gates on | B clean | A fitted | A planted | B seconds (off / on / clean) |",
              "|---|---|---|---|---|---|---|---|"]''', '''              "| arm | group | B, edge gates off | B, edge gates on | B clean | A fitted | A planted | B non-finite fits (off / on / clean) "
              "| B seconds (off / on / clean) |",
              "|" + "---|" * 9]''')
replace('''            cells, seconds = [], []
            for world, edge_gates in (("B", "off"), ("B", "on"), ("B_clean", "off")):
                chosen = [run for run in runs if run["arm"] == arm.name and run["world"] == world and run["edge_gates"] == edge_gates]
                cells.append(mean_over_seeds([run["by_group"][label]["median_abs_fitted_offset_from_rest"] for run in chosen if label in run["by_group"]]))
                seconds.append(mean_over_seeds([run["seconds"] for run in chosen]))''', '''            cells, seconds, non_finite = [], [], []
            for world, edge_gates in (("B", "off"), ("B", "on"), ("B_clean", "off")):
                chosen = [run for run in runs if run["arm"] == arm.name and run["world"] == world and run["edge_gates"] == edge_gates]
                cells.append(mean_over_seeds([run["by_group"][label]["median_abs_fitted_offset_from_rest"] for run in chosen if label in run["by_group"]]))
                seconds.append(mean_over_seeds([run["seconds"] for run in chosen]))
                non_finite.append(f"{sum(not finite_fit(run) for run in chosen)} of {len(chosen)}")''')
replace('''            lines.append(f"| {arm.name} | {label} | {number(cells[0])} | {number(cells[1])} | {number(cells[2])} | {number(a_fitted)} | {number(a_planted)} "
                         f"| {' / '.join(number(value, 1) for value in seconds)} |")''', '''            lines.append(f"| {arm.name} | {label} | {number(cells[0])} | {number(cells[1])} | {number(cells[2])} | {number(a_fitted)} | {number(a_planted)} "
                         f"| {' / '.join(non_finite)} | {' / '.join(number(value, 1) for value in seconds)} |")''')
path.write_text(text)
print("edited")
