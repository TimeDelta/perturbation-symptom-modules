"""Probe 3 of the reading of test 1 of decision 9.162 (5 December 2026): the tables of world_probe.json, and its check
against the page's JSON. Synthetic worlds only. Run from the repository root:
  PYTHONPATH=. python <this file> > probe_tables.txt"""
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
probe = json.loads((HERE / "world_probe.json").read_text())["runs"]
page = json.loads(Path("docs/generated/planted_treatment_differentiation.json").read_text())["runs"]
READINGS = ["joint/activation_fall", "joint/logit", "mean_link/activation_fall", "mean_link/logit"]
ARMS = ["planted", "true_modules", "grown"]
GROUPS = [("seeds 0-4 (the page's)", range(0, 5)), ("seeds 5-9 (new)", range(5, 10)), ("seeds 0-9", range(0, 10))]


def cell(values, digits=2):
    values = [v for v in values if v is not None]
    if not values:
        return "-"
    return f"{np.mean(values):.{digits}f} ({np.std(values, ddof=1):.{digits}f})" if len(values) > 1 else f"{values[0]:.{digits}f}"


def runs_of(kappa, seeds):
    return [r for r in probe if r["kappa"] == kappa and r["seed"] in seeds]


print("== 0. The probe's standard measures against the page's JSON, seeds 0-4: own ranks of every arm, reading and reliever set ==")
compared = different = 0
for page_run in page:
    mine = next(r for r in probe if r["seed"] == page_run["seed"] and r["kappa"] == page_run["kappa"])
    for name in ("one_module_each", "every_module_equally"):
        compared += 1
        different += page_run["planted_patient"][name]["own_rank"] != mine["standard"]["truth"][name]["own_rank"]
        for arm_record in page_run["arms"]:
            for reading in READINGS:
                compared += 1
                different += arm_record["readings"][reading][name]["own_rank"] != mine["standard"][name][arm_record["arm"]][reading]["own_rank"]
print(f"{compared} rank lists compared, {different} differ")
print("patterns redrawn after calibrated_dose refused one (the script itself stops at the first), per world:")
for r in probe:
    redraws = r["patterns_redrawn_after_a_refused_calibration"]
    if redraws["one_module_each"] or redraws["every_module_equally"]:
        print(f"   seed {r['seed']} kappa {r['kappa']:g}: one_module_each {redraws['one_module_each']} of 8 patterns, every_module_equally {redraws['every_module_equally']} of 64")
print("largest departure of a reliever's planted drive on its own module from beta = -2.944, over all worlds:",
      f"{max(abs(np.asarray(r['scale']['planted_own_drive']) + 2.9444389791664403).max() for r in probe):.2g}")

print("\n== 1. Standard run: mean own rank, mean (sd) over worlds; chance 4.5 ==")
for label, seeds in GROUPS:
    for kappa in (1.0, 4.0):
        runs = runs_of(kappa, seeds)
        print(f"-- {label}, kappa {kappa:g}, {len(runs)} worlds")
        for name in ("one_module_each", "every_module_equally"):
            print(f"   {name}: planted_patient {cell([r['standard']['truth'][name]['mean_rank'] for r in runs])}")
            for arm in ARMS:
                print(f"      {arm:12s} " + " | ".join(f"{reading} {cell([r['standard'][name][arm][reading]['mean_rank'] for r in runs])}" for reading in READINGS))
        print("   one_module_each, ranked first of 8 (primary): " + ", ".join(
            f"{arm} {np.mean([r['standard']['one_module_each'][arm]['joint/activation_fall']['ranked_first'] for r in runs]):.1f}" for arm in ARMS))
        print("   one_module_each, worlds with exact p <= 0.05 (primary): " + ", ".join(
            f"{arm} {sum(r['standard']['one_module_each'][arm]['joint/activation_fall']['p'] <= 0.05 for r in runs)}" for arm in ARMS))
        print("   every_module_equally, worlds with exact p <= 0.05 (primary): " + ", ".join(
            f"{arm} {sum(r['standard']['every_module_equally'][arm]['joint/activation_fall']['p'] <= 0.05 for r in runs)}" for arm in ARMS))
        print("   one_module_each, mean Spearman with the planted truth: " + "; ".join(
            f"{arm}: " + ", ".join(f"{reading} {cell([r['standard']['one_module_each'][arm][reading]['spearman_with_truth'] for r in runs])}" for reading in READINGS) for arm in ARMS))

every = GROUPS[2][1]
print("\n== 2. Scale of the relievers (seeds 0-9) ==")
for kappa in (1.0, 4.0):
    runs = runs_of(kappa, every)
    doses = np.concatenate([r["scale"]["reliever_dose"] for r in runs])
    reach = np.concatenate([r["scale"]["nodes_reached_by_a_reliever"] for r in runs])
    largest = np.concatenate([r["scale"]["reliever_largest_abs_x"] for r in runs])
    below = np.concatenate([r["scale"]["share_of_training_rows_at_or_below_minus_half_way"] for r in runs])
    above = np.concatenate([r["scale"]["share_of_training_rows_at_or_above_half_way"] for r in runs])
    print(f"kappa {kappa:g}: dose min {doses.min():.3g} median {np.median(doses):.3g} max {doses.max():.3g} (a training source: median 1);"
          f" nodes reached by a reliever median {np.median(reach):.0f} (min {reach.min()}, max {reach.max()}), by a training perturbation median "
          f"{np.median([r['scale']['nodes_reached_by_a_training_perturbation_median'] for r in runs]):.0f};"
          f" largest |x| of a reliever median {np.median(largest):.3g} (max {largest.max():.3g}), of a training perturbation median "
          f"{np.median([r['scale']['training_largest_abs_x_median'] for r in runs]):.2f}")
    print(f"   training rows with a module's planted value at or below minus its half-way value: mean share {below.mean():.3f} (min {below.min():.3f}); at or above plus: {above.mean():.3f}")
    print(f"   planted drive of a reliever on another class's module: median |.| over pairs, median over worlds {np.median([r['scale']['planted_off_diagonal_drive_abs_median'] for r in runs]):.3g};"
          f" largest |.| per world: median {np.median([r['scale']['planted_off_diagonal_drive_abs_max'] for r in runs]):.3g}, max {max(r['scale']['planted_off_diagonal_drive_abs_max'] for r in runs):.3g};"
          f" most negative {min(r['scale']['planted_off_diagonal_drive_min'] for r in runs):.3g}, most positive {max(r['scale']['planted_off_diagonal_drive_max'] for r in runs):.3g} (own drive: -2.944)")

print("\n== 3. Drives in the fitted heads (seeds 0-9) ==")
for kappa in (1.0, 4.0):
    runs = runs_of(kappa, every)
    own = np.concatenate([r["drives"]["true_modules_own_drive"] for r in runs])
    print(f"kappa {kappa:g}: true-module head, own reliever's drive on its module (planted: -2.944): min {own.min():.3g}, 10th pct {np.quantile(own, 0.1):.3g}, median {np.median(own):.3g}, "
          f"90th pct {np.quantile(own, 0.9):.3g}, max {own.max():.3g}; share weaker than -0.5: {np.mean(own > -0.5):.2f}; positive: {int((own > 0).sum())} of {len(own)}")
    driven = np.concatenate([r["drives"]["grown_modules_driven_per_reliever"] for r in runs])
    largest = np.concatenate([r["drives"]["grown_largest_opposition_per_reliever"] for r in runs])
    print(f"   grown head: modules {np.mean([r['drives']['grown_modules'] for r in runs]):.1f}, with a negative scale {np.mean([r['drives']['grown_scale_negative'] for r in runs]):.1f};"
          f" grown modules a reliever drives by more than 0.1 logit: median {np.median(driven):.0f}, none for {int((driven == 0).sum())} of {len(driven)} relievers;"
          f" a reliever's largest opposition on any grown module: median {np.median(largest):.3g} logit, below 0.1 for {int((largest < 0.1).sum())} of {len(largest)}")
    print(f"   negative control, planted drive of a control reliever on a module (intended: -2.944 on each): min {min(r['drives']['control_planted_drive_min'] for r in runs):.3g}, "
          f"max {max(r['drives']['control_planted_drive_max'] for r in runs):.3g}, sd across the modules within a reliever, mean {np.mean([r['drives']['control_planted_drive_sd_within_reliever'] for r in runs]):.3g}")

print("\n== 4. Deliberately broken derivations, primary reading otherwise: mean own rank, mean (sd) over worlds, seeds 0-9 ==")
for kind in ("sign_flipped", "sign_ignored", "links_permuted_over_modules", "links_ignored"):
    for kappa in (1.0, 4.0):
        runs = runs_of(kappa, every)
        print(f"{kind:28s} kappa {kappa:g}: " + " | ".join(
            f"{name}: " + ", ".join(f"{arm} {cell([r['broken'][kind][name][arm]['mean_rank'] for r in runs])}" for arm in ARMS)
            for name in ("one_module_each", "every_module_equally")))
print("worlds (of 10 per coupling) in which the broken derivation's exact p is <= 0.05, grown arm: " + "; ".join(
    f"{kind}: " + ", ".join(f"{name} kappa {kappa:g} {sum(r['broken'][kind][name]['grown']['p'] <= 0.05 for r in runs_of(kappa, every))}"
                            for name in ("one_module_each", "every_module_equally") for kappa in (1.0, 4.0))
    for kind in ("sign_ignored", "links_permuted_over_modules")))

print("\n== 5. Inducers (the relievers' sources with the sign reversed): mean own rank; 8 is last; seeds 0-9 ==")
for kappa in (1.0, 4.0):
    runs = runs_of(kappa, every)
    print(f"kappa {kappa:g}: planted_patient {cell([r['inducers']['truth']['mean_rank'] for r in runs])}")
    for arm in ARMS:
        print(f"   {arm:12s} " + " | ".join(f"{reading} {cell([r['inducers']['arms'][arm][reading]['mean_rank'] for r in runs])}" for reading in READINGS))


def variant_table(section, labels, with_agreement):
    for label in labels:
        for kappa in (1.0, 4.0):
            runs = [r for r in runs_of(kappa, every) if label in r[section]] if labels != [None] else [r for r in runs_of(kappa, every) if "arms" in r[section]]
            get = (lambda r: r[section][label]) if label is not None else (lambda r: r[section])
            if not runs:
                print(f"-- {label}, kappa {kappa:g}: no world")
                continue
            print(f"-- {label or section}, kappa {kappa:g}, {len(runs)} worlds: planted_patient own rank {cell([get(r)['truth']['mean_rank'] for r in runs])}")
            for arm in ARMS:
                print(f"      {arm:12s} own rank: " + " | ".join(f"{reading} {cell([get(r)['arms'][arm][reading]['mean_rank'] for r in runs])}" for reading in READINGS))
                if with_agreement:
                    print(f"      {'':12s} Spearman with truth: " + " | ".join(f"{reading} {cell([get(r)['arms'][arm][reading]['spearman_with_truth'] for r in runs])}" for reading in READINGS))
                    print(f"      {'':12s} top reliever is the truth's: " + " | ".join(f"{reading} {cell([get(r)['arms'][arm][reading]['top_agrees_with_truth'] for r in runs])}" for reading in READINGS))


print("\n== 6. Other doses (seeds 0-9). Own rank; Spearman with the planted truth (mean over classes); share of classes whose top reliever is the truth's ==")
dose_labels = list(probe[0]["doses"])
for label in dose_labels:
    for kappa in (1.0, 4.0):
        runs = runs_of(kappa, every)
        print(f"   {label}, kappa {kappa:g}: planted own drive from {min(r['doses'][label]['planted_own_drive_min'] for r in runs):.3g} to {max(r['doses'][label]['planted_own_drive_max'] for r in runs):.3g};"
              f" nodes reached median {np.median([r['doses'][label]['nodes_reached_median'] for r in runs]):.0f}")
variant_table("doses", dose_labels, True)
print("-- for comparison, the matched dose (section 1) Spearman and top agreement, seeds 0-9:")
for kappa in (1.0, 4.0):
    runs = runs_of(kappa, every)
    for arm in ARMS:
        print(f"      kappa {kappa:g} {arm:12s} Spearman: " + " | ".join(f"{reading} {cell([r['standard']['one_module_each'][arm][reading]['spearman_with_truth'] for r in runs])}" for reading in READINGS)
              + " ; top: " + " | ".join(f"{cell([r['standard']['one_module_each'][arm][reading]['top_agrees_with_truth'] for r in runs])}" for reading in READINGS))

print("\n== 7. Other constructs (seeds 0-9) ==")
variant_table("constructs", list(probe[0]["constructs"]), True)
print("distinct constructs of 8, min over worlds: " + ", ".join(f"{label} {min(r['constructs'][label]['distinct_constructs'] for r in probe)}" for label in probe[0]["constructs"]))

print("\n== 8. Upstream relievers: sources outside every planted module, each adjacent to a member (seeds 0-9) ==")
refused = [(r["seed"], r["kappa"], r["upstream"]["refused"]) for r in probe if "refused" in r["upstream"]]
print(f"worlds in which a module could not be given such a reliever: {len(refused)} of {len(probe)}")
for seed, kappa, reasons in refused:
    print(f"   seed {seed} kappa {kappa:g}: " + "; ".join(f"module {x['module']}: {x['reason']}" for x in reasons))
for kappa in (1.0, 4.0):
    runs = [r for r in runs_of(kappa, every) if "arms" in r["upstream"]]
    if runs:
        doses = np.concatenate([r["upstream"]["dose"] for r in runs])
        print(f"kappa {kappa:g}: dose min {doses.min():.3g} median {np.median(doses):.3g} max {doses.max():.3g}; nodes reached median {np.median([r['upstream']['nodes_reached_median'] for r in runs]):.0f}")
variant_table("upstream", [None], True)

print("\n== 9. A reading with no modules (cosine of the compound's field with the training fields, times their labels): mean own rank, seeds 0-9 ==")
for kappa in (1.0, 4.0):
    runs = runs_of(kappa, every)
    print(f"kappa {kappa:g}: " + ", ".join(f"{name} {cell([r['baseline'][name]['mean_rank'] for r in runs if name in r['baseline']])}" for name in ("one_module_each", "every_module_equally", "inducers", "upstream"))
          + f"; ranked first of 8, one_module_each {np.mean([r['baseline']['one_module_each']['ranked_first'] for r in runs]):.1f}"
          + f"; beside the grown arm's primary reading {cell([r['standard']['one_module_each']['grown']['joint/activation_fall']['mean_rank'] for r in runs])}")
for label, seeds in GROUPS[:2]:
    print(f"   {label}: " + "; ".join(f"kappa {kappa:g} baseline {cell([r['baseline']['one_module_each']['mean_rank'] for r in runs_of(kappa, seeds)])} against grown "
                                      f"{cell([r['standard']['one_module_each']['grown']['joint/activation_fall']['mean_rank'] for r in runs_of(kappa, seeds)])}" for kappa in (1.0, 4.0)))

print("\n== 10. How concentrated each weighting is over modules (seeds 0-9): participation ratio of w[class, :] and the top module's share ==")
for arm in ("true_modules", "grown"):
    for kappa in (1.0, 4.0):
        runs = runs_of(kappa, every)
        parts = []
        for weighting in ("joint", "mean_link"):
            ratio = np.concatenate([r["weights"][arm][weighting]["participation_ratio_per_class"] for r in runs])
            top = np.concatenate([r["weights"][arm][weighting]["top_share_per_class"] for r in runs])
            largest = np.concatenate([r["weights"][arm][weighting]["largest_weight_per_class"] for r in runs])
            parts.append(f"{weighting}: participation median {np.median(ratio):.2f} (max {ratio.max():.1f}), top share median {np.median(top):.2f}, largest weight median {np.median(largest):.3f} (min {largest.min():.3g})")
        print(f"{arm:12s} kappa {kappa:g}: " + "; ".join(parts) + f"; fitted leak from {min(r['weights'][arm]['leak_min'] for r in runs):.3g} to {max(r['weights'][arm]['leak_max'] for r in runs):.3g}")
