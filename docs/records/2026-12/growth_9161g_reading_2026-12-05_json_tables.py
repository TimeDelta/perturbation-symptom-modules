"""Tables for the Fable reading of the ratio rule's arm (follow-up of decision 9.161 (g)), 5 December 2026.

Reads docs/generated/planted_growth_check.json (the page's JSON, measured on 2026-12-05 at commit 70521085 on synthetic
worlds only) and prints summaries by world family. It runs nothing and changes nothing; every number it prints is the
page's, aggregated here (means over the worlds of a family, standard deviations across those worlds, and paired
world-by-world counts). Run from the checkout's root:

    PYTHONPATH=. python docs/records/2026-12/growth_9161g_reading_2026-12-05_json_tables.py \
        > docs/records/2026-12/growth_9161g_reading_2026-12-05_json_tables.txt
"""
import json
import statistics
from collections import Counter, defaultdict
from pathlib import Path

PAGE = Path(__file__).resolve().parents[2] / "generated" / "planted_growth_check.json"
data = json.loads(PAGE.read_text())
RULES = [rule["name"] for rule in data["ratio_rule"]["rules"]]
JOINED = "n_over_ratio, test limit, threshold 1.25"
JOINED_ND = "n_over_ratio, test no_decrease, threshold 1.25"
ADOPTED = "remove_to_limit, threshold 1.25"
SEED_ARMS = ("local_peaks", "every_node")


def mean(values):
    values = [value for value in values if value is not None]
    return statistics.fmean(values) if values else float("nan")


def sd(values):
    values = [value for value in values if value is not None]
    return statistics.stdev(values) if len(values) > 1 else float("nan")


def planted_mean(arm, measure):
    return mean([planted[measure] for planted in arm["per_planted"]])


def arms_of(run, seed_arm):
    """Every arm of a run for one seed arm, keyed by a short label."""
    arms = {}
    for arm in run["arms"]:
        if arm["seed_arm"] != seed_arm or arm.get("pruning_arm", "none") != "none":
            continue
        arms[f"{arm['admission_arm']}, floor {arm['floor_arm']}"] = arm
    for arm in run["ratio_rule"]["arms"]:
        if arm["seed_arm"] == seed_arm:
            arms[arm["rule"]] = arm
    for arm in run.get("distinct_reference", []):
        if arm["seed_arm"] == seed_arm:
            arms["distinct columns alone, floor n / 4"] = arm
    return arms


def summary_line(label, arms):
    recovered = [arm["planted_recovered"] for arm in arms]
    return (f"  {label:<52} {mean(recovered):5.2f} ({sd(recovered):4.2f}) | "
            f"{mean([planted_mean(arm, 'precision') for arm in arms]):4.2f} | "
            f"{mean([planted_mean(arm, 'recall') for arm in arms]):4.2f} | "
            f"{mean([arm['modules'] for arm in arms]):6.1f} / {mean([arm['modules_of_two_or_more'] for arm in arms]):5.1f} / "
            f"{mean([arm['largest_module'] for arm in arms]):6.1f} | "
            f"{mean([arm['spurious_of_two_or_more'] for arm in arms]):5.1f} | "
            f"{mean([mean([float(flag) for flag in arm['shared_node_in_both']]) for arm in arms]):4.2f} | "
            f"{mean([arm['resample_agreement']['modules'] for arm in arms]):4.2f} / "
            f"{mean([arm['resample_agreement']['planted'] for arm in arms]):4.2f}")


HEADER = ("  arm                                                  recovered of 8, mean (sd over worlds) | precision | "
          "recall | modules all / two or more / largest | spurious of two or more | shared node in both | "
          "resample agreement modules / planted")


def family_table(title, runs, seed_arm):
    print(f"\n{title}; seeds {seed_arm}; {len(runs)} worlds")
    print(HEADER)
    labels = list(arms_of(runs[0], seed_arm))
    for label in labels:
        print(summary_line(label, [arms_of(run, seed_arm)[label] for run in runs]))


def paired(title, runs, seed_arm, first, second):
    more = same = fewer = 0
    differences = []
    for run in runs:
        arms = arms_of(run, seed_arm)
        difference = arms[first]["planted_recovered"] - arms[second]["planted_recovered"]
        differences.append(difference)
        more += difference > 0
        same += difference == 0
        fewer += difference < 0
    print(f"  {title}: [{first}] minus [{second}], {seed_arm}: mean {mean(differences):+.2f}, "
          f"more / same / fewer in {more} / {same} / {fewer} of {len(runs)}")


def branches(title, runs):
    print(f"\n{title}: branch taken, on the worlds and on their bootstrap resamples")
    for rule in RULES:
        on_worlds = Counter(run["ratio_rule"]["decisions"][rule]["branch"] for run in runs)
        removed = Counter(run["ratio_rule"]["decisions"][rule]["removed"] for run in runs)
        on_resamples = Counter(resample["decisions"][rule]["branch"] for run in runs for resample in run["ratio_rule"]["resamples"])
        print(f"  {rule}: worlds {dict(on_worlds)}, removed {dict(sorted(removed.items()))}; resamples {dict(on_resamples)}")


def by(runs, key):
    groups = defaultdict(list)
    for run in runs:
        groups[run[key]].append(run)
    return dict(sorted(groups.items()))


print(data["stamp"])
print("Every number below is the page's JSON aggregated; synthetic worlds only.")

# ---- World 1 -----------------------------------------------------------------------------------------------------
first = data["world1_runs"]
print("\n==== WORLD 1 (108 worlds: noise 0.5, 1, 2; n 30, 100, 300, 1000; c 0, 0.5, 0.9; seeds 0 to 2) ====")
for correlation, runs in by(first, "column_correlation").items():
    ratios = [run["ratio_rule"]["ratios"][0] for run in runs]
    print(f"\n-- column correlation {correlation}: R_0 {min(ratios):.2f} to {max(ratios):.2f}")
    branches(f"c = {correlation}", runs)
    resample_ratios = [resample["ratio_0"] for run in runs for resample in run["ratio_rule"]["resamples"]]
    print(f"  resamples' R_0: {min(resample_ratios):.2f} to {max(resample_ratios):.2f}, mean {mean(resample_ratios):.2f}")
    for seed_arm in SEED_ARMS:
        family_table(f"World 1, c = {correlation}", runs, seed_arm)
        paired("joined against adopted (g)", runs, seed_arm, JOINED, ADOPTED)
        paired("joined against the floor alone", runs, seed_arm, JOINED, "centroid, floor n")
        paired("no_decrease against limit", runs, seed_arm, JOINED_ND, JOINED)
        paired("threshold 1.15 against 1.25 (limit)", runs, seed_arm, "n_over_ratio, test limit, threshold 1.15", JOINED)
        paired("threshold 1.15 against 1.25 (no_decrease)", runs, seed_arm, "n_over_ratio, test no_decrease, threshold 1.15", JOINED_ND)

print("\n-- World 1, the worlds where the two thresholds decide differently (rule `limit`):")
for run in first:
    decisions = run["ratio_rule"]["decisions"]
    low, high = decisions["n_over_ratio, test limit, threshold 1.15"], decisions[JOINED]
    if (low["removed"], low["branch"]) != (high["removed"], high["branch"]):
        arms = arms_of(run, "local_peaks")
        every = arms_of(run, "every_node")
        print(f"  seed {run['seed']} noise {run['noise']} n {run['columns']} c {run['column_correlation']}: "
              f"1.25 removes {high['removed']} ({high['branch']}), 1.15 removes {low['removed']} ({low['branch']}); "
              f"R_k {[round(value, 3) for value in run['ratio_rule']['ratios']]}; recovered local_peaks "
              f"{arms[JOINED]['planted_recovered']} against {arms['n_over_ratio, test limit, threshold 1.15']['planted_recovered']}, "
              f"every_node {every[JOINED]['planted_recovered']} against {every['n_over_ratio, test limit, threshold 1.15']['planted_recovered']}")

print("\n-- World 1, R after the rule's removal (R_k at the k the 1.25 rule takes), by c: the room under the threshold")
for correlation, runs in by(first, "column_correlation").items():
    settled = [run["ratio_rule"]["ratios"][run["ratio_rule"]["decisions"][JOINED]["removed"]] for run in runs]
    before = [run["ratio_rule"]["ratios"][run["ratio_rule"]["decisions"][JOINED]["removed"] - 1] for run in runs
              if run["ratio_rule"]["decisions"][JOINED]["removed"] > 0]
    print(f"  c = {correlation}: R at the stop {min(settled):.3f} to {max(settled):.3f}"
          + (f"; R one removal earlier {min(before):.3f} to {max(before):.3f}" if before else ""))

print("\n-- World 1, c = 0.9: does R rise at the first removal? (what the no_decrease test reads)")
for correlation, runs in by(first, "column_correlation").items():
    rises = sum(run["ratio_rule"]["ratios"][1] >= run["ratio_rule"]["ratios"][0] for run in runs)
    print(f"  c = {correlation}: R_1 >= R_0 in {rises} of {len(runs)} worlds")

print("\n-- World 1 by c and n, recovered of 8 (local_peaks): floor alone / adopted (g) / joined limit 1.25 / joined no_decrease 1.25")
for correlation, runs in by(first, "column_correlation").items():
    for columns, cell in by(runs, "columns").items():
        values = [mean([arms_of(run, "local_peaks")[label]["planted_recovered"] for run in cell])
                  for label in ("centroid, floor n", ADOPTED, JOINED, JOINED_ND)]
        print(f"  c {correlation} n {columns}: " + " / ".join(f"{value:.2f}" for value in values))

# ---- Near-copy worlds --------------------------------------------------------------------------------------------
copies = data["world1_copy_runs"]
print("\n==== NEAR-COPY WORLDS (81 worlds: each of n / 4 distinct columns repeated 4 times; n 100, 300, 1000) ====")
for correlation, runs in by(copies, "column_correlation").items():
    ratios = [run["ratio_rule"]["ratios"][0] for run in runs]
    share = [run["columns"] / run["ratio_rule"]["ratios"][0] / (run["columns"] / 4) for run in runs]
    print(f"\n-- column correlation {correlation}: R_0 {min(ratios):.2f} to {max(ratios):.2f}; "
          f"n / R_0 as a multiple of the distinct columns n / 4: {min(share):.3f} to {max(share):.3f}")
    branches(f"near-copy, c = {correlation}", runs)
    for seed_arm in SEED_ARMS:
        family_table(f"Near-copy, c = {correlation}", runs, seed_arm)
        paired("joined against adopted (g)", runs, seed_arm, JOINED, ADOPTED)
        paired("joined against the floor alone", runs, seed_arm, JOINED, "centroid, floor n")
        paired("joined against the distinct columns alone", runs, seed_arm, JOINED, "distinct columns alone, floor n / 4")
        paired("adopted (g) against the floor alone", runs, seed_arm, ADOPTED, "centroid, floor n")

print("\n-- Near-copy by c and n, recovered of 8 / spurious of two or more (local_peaks): floor alone; adopted (g); joined; distinct alone")
for correlation, runs in by(copies, "column_correlation").items():
    for columns, cell in by(runs, "columns").items():
        parts = []
        for label in ("centroid, floor n", ADOPTED, JOINED, "distinct columns alone, floor n / 4"):
            arms = [arms_of(run, "local_peaks")[label] for run in cell]
            parts.append(f"{mean([arm['planted_recovered'] for arm in arms]):.2f} / {mean([arm['spurious_of_two_or_more'] for arm in arms]):.1f}")
        print(f"  c {correlation} n {columns}: " + "; ".join(parts))

# ---- World 2 -----------------------------------------------------------------------------------------------------
second = data["world2_runs"]
print("\n==== WORLD 2 (18 worlds: kappa 1, 2, 4; P 300, 1000; seeds 0 to 2) ====")
ratios = [run["ratio_rule"]["ratios"][0] for run in second]
print(f"R_0 {min(ratios):.2f} to {max(ratios):.2f}")
for run in second:
    print(f"  seed {run['seed']} kappa {run['kappa']} P {run['num_training']}: R_k "
          f"{[round(value, 2) for value in run['ratio_rule']['ratios']]}; "
          + "; ".join(f"{rule.split(',')[0][:6]}{'/' + rule.split('test ')[1][:5] if 'test' in rule else ''} {rule[-4:]}: "
                      f"{run['ratio_rule']['decisions'][rule]['removed']} {run['ratio_rule']['decisions'][rule]['branch']} "
                      f"{run['ratio_rule']['decisions'][rule]['floor_columns']:.0f}" for rule in RULES))
branches("World 2", second)
resample_ratios = [resample["ratio_0"] for run in second for resample in run["ratio_rule"]["resamples"]]
print(f"  resamples' R_0: {min(resample_ratios):.2f} to {max(resample_ratios):.2f}")


def second_line(label, arms):
    auroc = [mean(arm["auroc"]) for arm in arms]
    random_auroc = [mean(arm["random_group_auroc"]) for arm in arms]
    true_auroc = [mean(arm["true_module_auroc"]) for arm in arms]
    difference = [first_value - second_value for first_value, second_value in zip(auroc, random_auroc)]
    recovered = [arm["planted_recovered"] for arm in arms]
    return (f"  {label:<50} {mean(recovered):4.2f} ({sd(recovered):4.2f}) | "
            f"{mean([arm['modules'] for arm in arms]):6.1f} / {mean([arm['modules_of_two_or_more'] for arm in arms]):6.1f} / "
            f"{mean([arm['largest_module'] for arm in arms]):5.1f} | {mean(auroc):.3f} | {mean(random_auroc):.3f} | "
            f"{mean(true_auroc):.3f} | {mean(difference):+.3f} ({sd(difference):.3f}; {sum(value > 0 for value in difference)}) | "
            f"{mean([arm['resample_agreement']['modules'] for arm in arms]):4.2f} / "
            f"{mean([arm['resample_agreement']['planted'] for arm in arms]):4.2f}")


SECOND_HEADER = ("  arm                                                recovered of 8 (sd) | modules all / two or more / largest | "
                 "test AUROC grown | random groups | true modules | grown - random, mean (sd; worlds positive) | "
                 "resample agreement modules / planted")
for seed_arm in SEED_ARMS:
    for title, runs in [("all 18", second)] + [(f"kappa {kappa}", cell) for kappa, cell in by(second, "kappa").items()] \
            + [(f"P {size}", cell) for size, cell in by(second, "num_training").items()]:
        print(f"\nWorld 2, {title}; seeds {seed_arm}; {len(runs)} worlds")
        print(SECOND_HEADER)
        for label in arms_of(runs[0], seed_arm):
            print(second_line(label, [arms_of(run, seed_arm)[label] for run in runs]))
    for first_label, second_label in [(JOINED, ADOPTED), (JOINED, "centroid, floor n"), (ADOPTED, "centroid, floor n"),
                                      (JOINED_ND, JOINED), ("n_over_ratio, test limit, threshold 1.15", JOINED)]:
        paired("World 2 recovered", second, seed_arm, first_label, second_label)
        differences = [mean(arms_of(run, seed_arm)[first_label]["auroc"]) - mean(arms_of(run, seed_arm)[second_label]["auroc"])
                       for run in second]
        print(f"    test AUROC, same pair: mean {mean(differences):+.4f} (sd {sd(differences):.4f}; "
              f"higher in {sum(value > 0 for value in differences)}, equal in {sum(value == 0 for value in differences)} of {len(differences)})")
