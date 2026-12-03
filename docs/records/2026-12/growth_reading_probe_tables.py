"""Reading of the planted growth check (decision 9.161): tables of growth_reading_world1_probe.json and
growth_reading_world2_probe.json. Synthetic worlds only. Run from the repository root:
  PYTHONPATH=. python docs/records/2026-12/growth_reading_probe_tables.py
"""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def first():
    runs = json.loads((HERE / "growth_reading_world1_probe.json").read_text())
    cells = defaultdict(list)
    for run in runs:
        cells[(run["noise"], run["columns"], run["column_correlation"])].append(run)
    print(f"WORLD 1 PROBE, {len(runs)} worlds. Similarity (|cosine|) to the true centroid: members (the centroid of the other members;")
    print("shared nodes left out) and background nodes adjacent to the module; the two floors; the share of each at or above each floor.")
    print("noise n c | floor n / eff | member q10 median | adjacent background median q90 max | members kept n / eff | "
          "background admitted n / eff | modules separable of 8 | background pair rms")
    for key in sorted(cells):
        group = cells[key]
        members = np.concatenate([run["member_similarity"] for run in group])
        background = np.concatenate([run["adjacent_background"] for run in group])
        floor_n = np.mean([run["floor_n"] for run in group])
        floor_eff = np.mean([run["floor_effective_n"] for run in group])
        kept = [np.mean([np.mean(np.asarray(run["member_similarity"]) >= run[f]) for run in group]) for f in ("floor_n", "floor_effective_n")]
        admitted = [np.mean([np.mean(np.asarray(run["adjacent_background"]) >= run[f]) for run in group]) for f in ("floor_n", "floor_effective_n")]
        print(f"{key[0]:>4} {key[1]:>4} {key[2]:>3} | {floor_n:.3f} / {floor_eff:.3f} | {np.quantile(members, 0.1):.2f} {np.median(members):.2f} | "
              f"{np.median(background):.2f} {np.quantile(background, 0.9):.2f} {background.max():.2f} | {kept[0]:.2f} / {kept[1]:.2f} | "
              f"{admitted[0]:.2f} / {admitted[1]:.2f} | {np.mean([run['modules_separable'] for run in group]):.1f} | "
              f"{np.mean([run['background_pair_rms'] for run in group]):.3f}")
    for floor_arm in ("n", "effective_n"):
        print(f"\nWORLD 1 PROBE, seeds local_peaks, floor {floor_arm}: admissions; admissions after which an earlier member changed sign;")
        print("members whose final sign differs from the sign at admission; modules whose members differ when signs are fixed at")
        print("admission (of the seeds); recovered with the flip / with fixed signs; largest with / fixed; merges through a shared node (of 12).")
        totals = defaultdict(int)
        for key in sorted(cells):
            arms = [run[floor_arm] for run in cells[key]]
            total = {name: sum(arm[name] for arm in arms) for name in ("admissions", "admissions_with_reflip", "members_whose_sign_changed",
                                                                       "modules_differing_with_fixed_signs", "seeds", "merged_through_shared")}
            for name, value in total.items():
                totals[(key[2], name)] += value
            print(f"{key[0]:>4} {key[1]:>4} {key[2]:>3} | {total['admissions']:>6} | {total['admissions_with_reflip']:>5} | {total['members_whose_sign_changed']:>5} | "
                  f"{total['modules_differing_with_fixed_signs']:>3} of {total['seeds']} | {np.mean([a['recovered'] for a in arms]):.1f} / "
                  f"{np.mean([a['recovered_with_fixed_signs'] for a in arms]):.1f} | {np.mean([a['largest'] for a in arms]):.0f} / "
                  f"{np.mean([a['largest_with_fixed_signs'] for a in arms]):.0f} | {total['merged_through_shared']}")
        for correlation in (0.0, 0.5, 0.9):
            print(f"  c = {correlation}: admissions {totals[(correlation, 'admissions')]}, with a re-flip {totals[(correlation, 'admissions_with_reflip')]}, "
                  f"members whose sign changed {totals[(correlation, 'members_whose_sign_changed')]}, modules differing with fixed signs "
                  f"{totals[(correlation, 'modules_differing_with_fixed_signs')]} of {totals[(correlation, 'seeds')]}")
    print("\nWORLD 1 PROBE. The shared node: of the sharing modules that are recovered (Jaccard >= 0.5), the share whose match holds the shared node; c = 0.")
    for floor_arm in ("n", "effective_n"):
        by = defaultdict(lambda: [0, 0, 0])
        for run in runs:
            if run["column_correlation"] == 0.0:
                flags = run[floor_arm]["shared_in_recovered_match"]
                by[run["columns"]][0] += sum(flags)
                by[run["columns"]][1] += len(flags)
        print(floor_arm, {columns: f"{held} of {total} sides hold it in a recovered match" for columns, (held, total, _) in sorted(by.items())})


def mean(values):
    values = [value for value in values if value is not None]
    return float(np.mean(values)) if values else float("nan")


def second():
    runs = json.loads((HERE / "growth_reading_world2_probe.json").read_text())
    cells = defaultdict(list)
    for run in runs:
        cells[(run["kappa"], run["num_training"])].append(run)
    print(f"\n\nWORLD 2 PROBE, {len(runs)} worlds. A. Grown modules against random connected groups of the same sizes (20 draws a world):")
    print("best-match Jaccard grown / chance mean / chance max over draws (mean over seeds); recovered grown / chance mean / chance max.")
    for seed_arm in ("local_peaks", "every_node"):
        for key in sorted(cells):
            m = [run[f"match_{seed_arm}"] for run in cells[key]]
            print(f"{seed_arm:>11} kappa {key[0]:.0f} P {key[1]:>4} | J {np.mean([x['grown'][0] for x in m]):.2f} / {np.mean([x['chance_jaccard_mean'] for x in m]):.2f} / "
                  f"{np.mean([x['chance_jaccard_max'] for x in m]):.2f} | recovered {np.mean([x['grown'][1] for x in m]):.1f} / "
                  f"{np.mean([x['chance_recovered_mean'] for x in m]):.1f} / {np.max([x['chance_recovered_max'] for x in m])} | modules {np.mean([x['modules'] for x in m]):.0f}")
    print("\nB. Growth under the session's choices, floor n: best-match Jaccard, recovered, modules, mean size (mean over seeds).")
    names = sorted(runs[0]["variants"])
    for name in names:
        print(name + ": " + "; ".join(
            f"k{key[0]:.0f} P{key[1]}: J {np.mean([r['variants'][name]['match'][0] for r in cells[key]]):.2f} rec {np.mean([r['variants'][name]['match'][1] for r in cells[key]]):.1f} "
            f"K {np.mean([r['variants'][name]['modules'] for r in cells[key]]):.0f}"
            + (f" size {np.mean([r['variants'][name]['mean_size'] for r in cells[key]]):.1f}" if "mean_size" in runs[0]["variants"][name] else "")
            for key in sorted(cells)))
    print("\nB. Re-flips, local_peaks, floor n: admissions / admissions with a re-flip / members whose sign changed / modules differing with fixed signs of seeds.")
    for key in sorted(cells):
        r = [run["reflips"] for run in cells[key]]
        print(f"kappa {key[0]:.0f} P {key[1]:>4} | {sum(x['admissions'] for x in r)} / {sum(x['admissions_with_reflip'] for x in r)} / "
              f"{sum(x['members_whose_sign_changed'] for x in r)} / {sum(x['modules_differing_with_fixed_signs'] for x in r)} of {sum(x['seeds'] for x in r)}")
    print("\nC. The label form (every row of the largest world; mean over modules and seeds).")
    for key in sorted(cells):
        if key[1] != 1000:
            continue
        labels = [run["labels"] for run in cells[key]]
        q = {name: np.mean([x["value_quantiles"][name] for x in labels]) for name in labels[0]["value_quantiles"]}
        print(f"kappa {key[0]:.0f} | z quantiles " + ", ".join(f"q{float(name):.2f} {value:+.4f}" for name, value in q.items()))
        print(f"        | rows within 0.1 sd of 0: {np.mean([x['share_of_rows_within_a_tenth_sd_of_zero'] for x in labels]):.2f}; module unreached: "
              f"{np.mean([x['share_of_rows_unreached'] for x in labels]):.2f}; prevalence {np.mean([x['prevalence'] for x in labels]):.3f}; "
              f"build_world's form: activation at z = 0 {np.mean([x['old_form_activation_at_zero_value'] for x in labels]):.3f}, prevalence "
              f"{np.mean([x['old_form_prevalence'] for x in labels]):.3f}, rows with activation > 0.25 at |z| < 0.1 sd "
              f"{np.mean([x['old_form_share_activation_above_half_at_small_value'] for x in labels]):.2f}, correlation of the two forms' probabilities "
              f"{np.mean([x['correlation_of_probability_old_and_new'] for x in labels]):.2f}")
    print("\nD. The head, local_peaks, floor n. Test AUROC (mean over symptoms, then seeds) and [train loss, test loss].")
    order = ["true", "true_among_random_pool", "grown", "grown_1000_epochs", "random_pool", "grown_pruned", "random_pool_pruned"]
    for key in sorted(cells):
        heads = [run["heads"] for run in cells[key]]
        print(f"kappa {key[0]:.0f} P {key[1]:>4} | " + " | ".join(
            f"{name} {mean([h[name]['auroc'] for h in heads]):.3f}" +
            (f" [{np.mean([h[name]['loss_train_test'][0] for h in heads]):.3f}, {np.mean([h[name]['loss_train_test'][1] for h in heads]):.3f}]"
             if "loss_train_test" in heads[0][name] else f" (kept {np.mean([h[name]['kept'] for h in heads]):.1f})") for name in order)
              + f" | planted loss [{np.mean([h['planted_loss_train_test'][0] for h in heads]):.3f}, {np.mean([h['planted_loss_train_test'][1] for h in heads]):.3f}]")
    differences = np.asarray([run["heads"]["grown_pruned"]["auroc"] - run["heads"]["random_pool_pruned"]["auroc"] for run in runs
                              if run["heads"]["random_pool_pruned"]["auroc"] is not None])
    print(f"grown pruned - random pool pruned, {len(differences)} worlds: mean {differences.mean():+.3f}, sd {differences.std(ddof=1):.3f}, "
          f"grown higher in {int((differences > 0).sum())}; by kappa " + ", ".join(
              f"{kappa:.0f}: {np.mean([r['heads']['grown_pruned']['auroc'] - r['heads']['random_pool_pruned']['auroc'] for r in runs if r['kappa'] == kappa]):+.3f}"
              for kappa in (1.0, 2.0, 4.0)))
    differences = np.asarray([run["heads"]["grown"]["auroc"] - run["heads"]["random_pool"]["auroc"] for run in runs])
    print(f"grown - random pool (unpruned), 18 worlds: mean {differences.mean():+.3f}, sd {differences.std(ddof=1):.3f}, grown higher in {int((differences > 0).sum())}")
    differences = np.asarray([run["heads"]["true_among_random_pool"]["auroc"] - run["heads"]["true"]["auroc"] for run in runs])
    print(f"true among the random pool - true alone: mean {differences.mean():+.3f}, sd {differences.std(ddof=1):.3f}")
    differences = np.asarray([run["heads"]["grown"]["auroc"] - run["heads"]["true_among_random_pool"]["auroc"] for run in runs])
    print(f"grown - true among the random pool: mean {differences.mean():+.3f}, sd {differences.std(ddof=1):.3f}; by kappa " + ", ".join(
        f"{kappa:.0f}: {np.mean([r['heads']['grown']['auroc'] - r['heads']['true_among_random_pool']['auroc'] for r in runs if r['kappa'] == kappa]):+.3f}"
        for kappa in (1.0, 2.0, 4.0)))
    print("\nD. Pruning detail: kept grown / kept of random pool; planted modules recovered among kept grown / kept random; random kept holding a planted member;")
    print("modules with no link above 0.5 of all; kept at link thresholds 0.1 and 0.01; same kept set at 0.1 / 0.01 (worlds of 3).")
    for key in sorted(cells):
        heads = [run["heads"] for run in cells[key]]
        g, r = [h["grown_pruned"] for h in heads], [h["random_pool_pruned"] for h in heads]
        print(f"kappa {key[0]:.0f} P {key[1]:>4} | {np.mean([x['kept'] for x in g]):.1f} / {np.mean([x['kept'] for x in r]):.1f} | "
              f"{np.mean([x['match'][1] for x in g]):.1f} / {mean([x['match'][1] if 'match' in x else None for x in r]):.1f} | "
              f"{mean([x.get('kept_holding_a_planted_member') for x in r]):.1f} | {np.mean([x['modules_with_no_open_link'] for x in g]):.0f} of "
              f"{np.mean([h['grown']['modules'] for h in heads]):.0f} | {np.mean([x['kept_at_link_threshold_0.1'] for x in g]):.1f}, "
              f"{np.mean([x['kept_at_link_threshold_0.01'] for x in g]):.1f} | {sum(x['same_kept_set_at_0.1'] for x in g)} / {sum(x['same_kept_set_at_0.01'] for x in g)}")
    print("\nE. Reach: smallest reach count of any node, and the largest number of nodes excluded in the world or 20 resamples.")
    for key in sorted(cells):
        print(f"kappa {key[0]:.0f} P {key[1]:>4} | {min(run['reach']['smallest_reach'] for run in cells[key])} | "
              f"{max(run['reach']['excluded_world_and_20_resamples_max'] for run in cells[key])}")


if __name__ == "__main__":
    first()
    second()
