"""Reading of 8 December 2026 (decision 9.162, test 1): tables recomputed from the JSON the check's script writes.

Nothing is rebuilt: every figure is recomputed from the relief matrices stored in the JSON (own ranks, exact p over
all 8! assignments, Spearman and top agreement with the planted truth's relief of the same compound set), compared
with what the JSON stores and, when a page is given, with the cells the page prints. Synthetic worlds only; nothing
here is measured on v5 or any release of the project's graph.

Run from the repository root (python -I keeps the script's folder off the import path):
  python -I docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-08/json_tables.py \
      --json docs/generated/planted_treatment_differentiation.json --page docs/generated/planted_treatment_differentiation.md
"""
import argparse
import itertools
import json
import re
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

ARMS = ("planted", "true_modules", "grown")
SETS = ("one_module_each", "every_module_equally", "potency_varied", "reversed_sign")
READINGS = ("joint/activation_fall", "joint/logit", "mean_link/activation_fall", "mean_link/logit")
PRIMARY = READINGS[0]
PERMS = np.asarray(list(itertools.permutations(range(8))))


def ranks_of(relief):
    relief = np.asarray(relief, dtype=float)
    greater = (relief[:, None, :] > relief[:, :, None]).sum(axis=2)
    tied = (relief[:, None, :] == relief[:, :, None]).sum(axis=2) - 1
    return 1.0 + greater + 0.5 * tied


def recomputed(relief, truth):
    relief, truth = np.asarray(relief, dtype=float), np.asarray(truth, dtype=float)
    ranks = ranks_of(relief)
    own = np.diag(ranks)
    null = ranks[np.arange(8)[None, :], PERMS].mean(axis=1)
    rho = [spearmanr(a, b).statistic for a, b in zip(relief, truth) if np.ptp(a) > 0 and np.ptp(b) > 0]
    top = [b[np.argmax(a)] == b.max() for a, b in zip(relief, truth)]
    return {"own": own, "mean": own.mean(), "first": int((own == 1).sum()), "p": float((null <= own.mean() + 1e-12).mean()),
            "rho": float(np.mean(rho)) if rho else None, "top": float(np.mean(top)), "ranks": ranks}


def cell(run, row, reading, name):
    if row in ("planted_patient", "module_free"):
        return run[row][name]
    arm = next(a for a in run["arms"] if a["arm"] == row)
    return arm["sign_blind"][name] if reading == "sign_blind" else arm["readings"][reading][name]


def all_cells():
    for row in ("planted_patient", "module_free"):
        yield row, None
    for arm in ARMS:
        for reading in READINGS + ("sign_blind",):
            yield arm, reading


def ms(values):
    values = np.asarray(values, dtype=float)
    return f"{values.mean():.2f} ({values.std():.2f})"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", type=Path, nargs="+", required=True)
    parser.add_argument("--page", type=Path)
    args = parser.parse_args()
    runs = []
    for path in args.json:
        data = json.loads(path.read_text())
        print(f"JSON {path}: {data['stamp']}")
        print(f"  command: {data['command']}; seconds {data['seconds']:.0f}; worlds {len(data['runs'])}")
        runs += data["runs"]
    kappas = sorted({r["kappa"] for r in runs})
    seeds = sorted({r["seed"] for r in runs})
    print(f"seeds {seeds}; kappas {kappas}; worlds {len(runs)}\n")

    # ---- 0. every stored figure against its recomputation from the stored relief --------------------------------
    print("## 0. Stored figures against their recomputation from the stored relief matrices")
    rec = {}
    checked = bad = 0
    for run in runs:
        for row, reading in all_cells():
            for name in SETS:
                c = cell(run, row, reading, name)
                r = recomputed(c["relief"], run["planted_patient"][name]["relief"])
                rec[(run["kappa"], run["seed"], row, reading, name)] = r
                a = c["agreement_with_truth"]
                ok = (np.allclose(r["own"], c["own_rank"]) and abs(r["mean"] - c["mean_rank"]) < 1e-9
                      and r["first"] == c["ranked_first"] and abs(r["p"] - c["p_assignment"]) < 1e-9
                      and ((r["rho"] is None and a["spearman"] is None) or abs(r["rho"] - a["spearman"]) < 1e-9)
                      and abs(r["top"] - a["top_agrees"]) < 1e-9)
                checked += 1
                if not ok:
                    bad += 1
                    print("  DIFFERS:", run["kappa"], run["seed"], row, reading, name)
    print(f"cells recomputed (own ranks, mean, ranked first, exact p, Spearman, top agreement): {checked}; differing: {bad}\n")

    def over(kappa, row, reading, name, key):
        return [rec[(kappa, s, row, reading, name)][key] for s in seeds if (kappa, s, row, reading, name) in rec]

    # ---- 1. primary table --------------------------------------------------------------------------------------
    print("## 1. Primary reading: mean own rank (population sd over worlds), ranked first of 8, worlds at exact p <= 0.05")
    print("kappa | row | set | mean own rank (sd) | first | worlds p<=0.05 | Spearman with truth (sd) | top agrees (sd)")
    table1 = {}
    for kappa in kappas:
        for row in ("planted_patient", "planted", "true_modules", "grown", "module_free"):
            reading = None if row in ("planted_patient", "module_free") else PRIMARY
            for name in SETS:
                means = over(kappa, row, reading, name, "mean")
                firsts = over(kappa, row, reading, name, "first")
                ps = over(kappa, row, reading, name, "p")
                rho = over(kappa, row, reading, name, "rho")
                top = over(kappa, row, reading, name, "top")
                table1[(kappa, row, name)] = (np.mean(means), np.std(means), np.mean(firsts), sum(p <= 0.05 for p in ps))
                rho_text = ms(rho) if all(v is not None for v in rho) else "n/a"
                print(f"{kappa:g} | {row} | {name} | {ms(means)} | {np.mean(firsts):.1f} | {sum(p <= 0.05 for p in ps)} of {len(ps)} | {rho_text} | {ms(top)}")
    print()

    # ---- 2. direction ------------------------------------------------------------------------------------------
    print("## 2. Direction: as built against sign-blind; relievers, reversed-sign, control (mean own rank over worlds)")
    for kappa in kappas:
        for arm in ARMS:
            for reading in (PRIMARY, "sign_blind"):
                vals = [np.mean(over(kappa, arm, reading, n, "mean")) for n in ("one_module_each", "reversed_sign", "every_module_equally")]
                print(f"{kappa:g} | {arm} | {reading} | {vals[0]:.2f} | {vals[1]:.2f} | {vals[2]:.2f}")
    print("\nPer world, grown arm, relievers: as built / sign-blind mean own rank, and classes with own relief <= 0 as built")
    for kappa in kappas:
        for run in [r for r in runs if r["kappa"] == kappa]:
            s = run["seed"]
            relief = np.asarray(cell(run, "grown", PRIMARY, "one_module_each")["relief"])
            print(f"  kappa {kappa:g} seed {s}: {rec[(kappa, s, 'grown', PRIMARY, 'one_module_each')]['mean']:.2f} / "
                  f"{rec[(kappa, s, 'grown', 'sign_blind', 'one_module_each')]['mean']:.2f}; own relief <= 0 in "
                  f"{int((np.diag(relief) <= 0).sum())} of 8 classes; classes ranked 5th or worse {int((rec[(kappa, s, 'grown', PRIMARY, 'one_module_each')]['own'] >= 5).sum())}")
    print("\nIs the reversed-sign relief exactly minus the reliever's? largest |relief(reversed) + relief(reliever)| over worlds, by row")
    for row, reading in all_cells():
        if reading == "sign_blind":
            worst = max(np.abs(np.asarray(cell(r, row, reading, "reversed_sign")["relief"]) - np.asarray(cell(r, row, reading, "one_module_each")["relief"])).max() for r in runs)
            print(f"  {row} sign_blind: largest |reversed - reliever| = {worst:.3g} (the same relief, as designed)")
            continue
        worst = max(np.abs(np.asarray(cell(r, row, reading, "reversed_sign")["relief"]) + np.asarray(cell(r, row, reading, "one_module_each")["relief"])).max() for r in runs)
        scale = max(np.abs(np.asarray(cell(r, row, reading, "one_module_each")["relief"])).max() for r in runs)
        print(f"  {row} {reading}: {worst:.3g} (largest |relief| {scale:.3g})")
    print("Own ranks: reversed = 9 - reliever in how many classes (as built, primary)?")
    for row in ("planted_patient", "planted", "true_modules", "grown", "module_free"):
        reading = None if row in ("planted_patient", "module_free") else PRIMARY
        same = total = 0
        for kappa in kappas:
            for s in seeds:
                if (kappa, s, row, reading, "reversed_sign") in rec:
                    a, b = rec[(kappa, s, row, reading, "reversed_sign")]["own"], rec[(kappa, s, row, reading, "one_module_each")]["own"]
                    same += int((a == 9 - b).sum()); total += 8
        print(f"  {row}: {same} of {total}")
    print()

    # ---- 3. module-free against the arms -----------------------------------------------------------------------
    print("## 3. The module-free reading against the grown arm, per world (mean own rank, primary reading)")
    for name in ("one_module_each", "potency_varied"):
        for kappa in kappas:
            diffs = []
            for s in seeds:
                if (kappa, s, "grown", PRIMARY, name) not in rec:
                    continue
                g, m, t = (rec[(kappa, s, row, rd, name)] for row, rd in (("grown", PRIMARY), ("module_free", None), ("true_modules", PRIMARY)))
                diffs.append(g["mean"] - m["mean"])
                print(f"  {name} kappa {kappa:g} seed {s}: grown {g['mean']:.2f} (first {g['first']}, rho {g['rho']:.2f}) | module_free {m['mean']:.2f} (first {m['first']}, rho {m['rho']:.2f}) | true_modules {t['mean']:.2f}")
            diffs = np.asarray(diffs)
            print(f"  {name} kappa {kappa:g}: grown minus module_free, mean {diffs.mean():+.2f}, sample sd {diffs.std(ddof=1):.2f}; module_free better in {int((diffs > 0).sum())}, equal in {int((diffs == 0).sum())}, worse in {int((diffs < 0).sum())} of {len(diffs)} worlds")
    print("\nDoes the module-free reading see dose? own-rank lists identical between one_module_each and potency_varied, worlds")
    for kappa in kappas:
        for row in ("module_free", "grown", "true_modules", "planted", "planted_patient"):
            rd = None if row in ("planted_patient", "module_free") else PRIMARY
            same = sum(np.array_equal(rec[(kappa, s, row, rd, "one_module_each")]["own"], rec[(kappa, s, row, rd, "potency_varied")]["own"]) for s in seeds if (kappa, s, row, rd, "potency_varied") in rec)
            print(f"  kappa {kappa:g} {row}: {same} worlds identical")
    print("Module-free relief of a potency-varied compound over that of the matched one, own class (ratio; min, median, max over classes and worlds)")
    for kappa in kappas:
        ratios = []
        for run in [r for r in runs if r["kappa"] == kappa]:
            a = np.diag(np.asarray(run["module_free"]["potency_varied"]["relief"])); b = np.diag(np.asarray(run["module_free"]["one_module_each"]["relief"]))
            ratios += list(a / b)
        print(f"  kappa {kappa:g}: {np.min(ratios):.3f}, {np.median(ratios):.3f}, {np.max(ratios):.3f}")
    print()

    # ---- 4. potency -------------------------------------------------------------------------------------------
    print("## 4. The potency-varied set")
    factors = np.asarray([r["potency_factors"] for r in runs])
    print(f"factors: min {factors.min():.3f}, median {np.median(factors):.3f}, max {factors.max():.3f}; below 0.2: {int((factors < 0.2).sum())}, above 5: {int((factors > 5).sum())} of {factors.size}")
    print("identical factor lists at the two couplings of a seed:", all(np.allclose(a["potency_factors"], b["potency_factors"]) for a in runs for b in runs if a["seed"] == b["seed"]))
    for kappa in kappas:
        truth_not_first = []
        for run in [r for r in runs if r["kappa"] == kappa]:
            own = rec[(kappa, run["seed"], "planted_patient", None, "potency_varied")]["own"]
            for k in np.flatnonzero(own != 1):
                truth_not_first.append((run["seed"], int(k), float(own[k]), run["potency_factors"][k],
                                        {row: float(rec[(kappa, run["seed"], row, PRIMARY if row not in ("module_free",) else None, "potency_varied")]["own"][k]) for row in ("planted", "true_modules", "grown", "module_free")}))
        print(f"kappa {kappa:g}: classes where the planted truth does not rank the own compound first: {len(truth_not_first)} of {8 * len([r for r in runs if r['kappa'] == kappa])}")
        for entry in truth_not_first:
            print(f"   seed {entry[0]} class {entry[1]}: truth's own rank {entry[2]:g}, own factor {entry[3]:.3f}; derivation's own rank {entry[4]}")
    print("\nEvery reading on the potency-varied set and on the matched set: mean own rank | Spearman with the truth | top agrees (means over worlds)")
    print("kappa | arm | set | " + " | ".join(READINGS + ("sign_blind",)))
    for kappa in kappas:
        for arm in ARMS:
            for name in ("one_module_each", "potency_varied"):
                cells = []
                for reading in READINGS + ("sign_blind",):
                    rho = over(kappa, arm, reading, name, "rho")
                    cells.append(f"{np.mean(over(kappa, arm, reading, name, 'mean')):.2f} / {np.mean(rho):.2f} / {np.mean(over(kappa, arm, reading, name, 'top')):.2f}")
                print(f"{kappa:g} | {arm} | {name} | " + " | ".join(cells))
        for row in ("planted_patient", "module_free"):
            for name in ("one_module_each", "potency_varied"):
                print(f"{kappa:g} | {row} | {name} | {np.mean(over(kappa, row, None, name, 'mean')):.2f} / {np.mean(over(kappa, row, None, name, 'rho')):.2f} / {np.mean(over(kappa, row, None, name, 'top')):.2f}")
    print("\nPer world: which of activation_fall and logit (joint) has the higher Spearman with the truth on the potency-varied set")
    for kappa in kappas:
        for arm in ARMS:
            d = np.asarray(over(kappa, arm, "joint/activation_fall", "potency_varied", "rho")) - np.asarray(over(kappa, arm, "joint/logit", "potency_varied", "rho"))
            r = np.asarray(over(kappa, arm, "joint/activation_fall", "potency_varied", "mean")) - np.asarray(over(kappa, arm, "joint/logit", "potency_varied", "mean"))
            print(f"  kappa {kappa:g} {arm}: Spearman activation_fall minus logit, mean {d.mean():+.3f}, higher in {int((d > 0).sum())}, equal {int((d == 0).sum())}, lower {int((d < 0).sum())} of {len(d)}; own rank activation_fall minus logit mean {r.mean():+.3f}, better (lower) in {int((r < 0).sum())}, equal {int((r == 0).sum())}, worse {int((r > 0).sum())}")
    print("Per world: joint against mean_link (activation_fall), potency-varied and matched")
    for kappa in kappas:
        for arm in ARMS:
            for name in ("one_module_each", "potency_varied"):
                r = np.asarray(over(kappa, arm, "joint/activation_fall", name, "mean")) - np.asarray(over(kappa, arm, "mean_link/activation_fall", name, "mean"))
                d = np.asarray(over(kappa, arm, "joint/activation_fall", name, "rho")) - np.asarray(over(kappa, arm, "mean_link/activation_fall", name, "rho"))
                print(f"  kappa {kappa:g} {arm} {name}: own rank joint minus mean_link mean {r.mean():+.2f}, joint better in {int((r < 0).sum())}, equal {int((r == 0).sum())}, worse {int((r > 0).sum())} of {len(r)}; Spearman joint minus mean_link mean {d.mean():+.3f}, joint higher in {int((d > 0).sum())} of {len(d)}")
    print()

    # ---- 5. the negative control -------------------------------------------------------------------------------
    print("## 5. The negative control: cells at exact p <= 0.05 (a world's cells share its compounds and are not independent)")
    total = hits = 0
    for run in runs:
        for row, reading in all_cells():
            p = rec[(run["kappa"], run["seed"], row, reading, "every_module_equally")]["p"]
            total += 1
            if p <= 0.05:
                hits += 1
                print(f"  kappa {run['kappa']:g} seed {run['seed']} {row} {reading}: mean own rank {rec[(run['kappa'], run['seed'], row, reading, 'every_module_equally')]['mean']:.2f}, exact p {p:.4f}")
    print(f"  {hits} of {total} cells; and also at p >= 0.95: {sum(rec[(r['kappa'], r['seed'], row, rd, 'every_module_equally')]['p'] >= 0.95 for r in runs for row, rd in all_cells())}")
    print("planted drive of the control's compounds:")
    for kappa in kappas:
        sel = [r["negative_control_planted_drive"] for r in runs if r["kappa"] == kappa]
        print(f"  kappa {kappa:g}: min {min(s['min'] for s in sel):.2f}, max {max(s['max'] for s in sel):.2f}, sd across modules (mean) {np.mean([s['sd_across_modules_mean'] for s in sel]):.3f}, alone {sel[0]['each_module_alone']:.3f}")
    print()

    # ---- 6. the fit --------------------------------------------------------------------------------------------
    print("## 6. The induces fit and the growth")
    for kappa in kappas:
        sel = [r for r in runs if r["kappa"] == kappa]
        def au(arm):
            return [float(np.mean(next(a for a in r["arms"] if a["arm"] == arm)["test_auroc"])) for r in sel]
        print(f"  kappa {kappa:g}: AUROC true {ms(au('true_modules'))}[3dp {np.mean(au('true_modules')):.3f}], grown {np.mean(au('grown')):.3f}, planted {np.mean([np.mean(r['planted_auroc']) for r in sel]):.3f}; grown modules {np.mean([r['grown']['modules'] for r in sel]):.1f}; recovered {np.mean([r['grown']['planted_recovered'] for r in sel]):.1f}")
    print()

    # ---- 7. the page's cells against the recomputation ---------------------------------------------------------
    if args.page:
        text = args.page.read_text()
        print(f"## 7. The page {args.page} against the recomputation")
        mism = []
        n = 0
        # primary table
        section = text.split("## Differentiation, primary reading")[1].split("## Direction")[0]
        for line in section.splitlines():
            m = re.match(r"\| (\d) \| (\w+) \| (\w+) \| ([\d.]+) \(([\d.]+)\) \| ([\d.]+) \| ([\d.]+) \| (\S+) \| (\d) of (\d) \|", line)
            if m:
                kappa, row, name = float(m.group(1)), m.group(2), m.group(3)
                mean, sd, first, worlds = table1[(kappa, row, name)]
                n += 5
                for label, printed, mine, tol in (("mean", m.group(4), mean, 0.00501), ("sd", m.group(5), sd, 0.00501), ("first", m.group(6), first, 0.0501),
                                                  ("normalised", m.group(7), (8 - mean) / 7, 0.00501), ("worlds", m.group(9), worlds, 0)):
                    if abs(float(printed) - mine) > tol:
                        mism.append(("primary", kappa, row, name, label, printed, mine))
        # per-class tables
        for block in text.split("### kappa ")[1:]:
            head, body = block.split("\n", 1)
            kappa, row, name = [part.strip() for part in head.split(",")]
            reading = None if row in ("planted_patient", "module_free") else PRIMARY
            for line in body.splitlines():
                m = re.match(r"\| (\d) \| " + r" \| ".join([r"([\d.]+)"] * 8) + r" \| ([\d.]+) \| (\S+) \|", line)
                if m:
                    r = rec[(float(kappa), int(m.group(1)), row, reading, name)]
                    n += 10
                    if not np.allclose([float(m.group(i)) for i in range(2, 10)], r["own"]):
                        mism.append(("per class", kappa, row, name, m.group(1), "own ranks"))
                    if abs(float(m.group(10)) - r["mean"]) > 0.00501:
                        mism.append(("per class", kappa, row, name, m.group(1), "mean"))
                    printed_p = float(m.group(11))
                    if abs(printed_p - r["p"]) > 0.051 * max(r["p"], 1e-9) + 1e-9 and not (printed_p == 1 and r["p"] > 0.995):
                        mism.append(("per class", kappa, row, name, m.group(1), "p", printed_p, r["p"]))
        # direction table
        section = text.split("## Direction: relievers")[1].split("## Agreement")[0]
        for line in section.splitlines():
            m = re.match(r"\| (\d) \| (\w+) \| ([^|]+) \| ([\d.]+) \(p [^)]+\) \| ([\d.]+) \(p [^)]+\) \| ([\d.]+) \(p [^)]+\) \|", line)
            if m:
                kappa, row = float(m.group(1)), m.group(2)
                reading = None if row in ("planted_patient", "module_free") else ("sign_blind" if "sign-blind" in m.group(3) else PRIMARY)
                for printed, name in zip(m.groups()[3:], ("one_module_each", "reversed_sign", "every_module_equally")):
                    n += 1
                    mine = np.mean(over(kappa, row, reading, name, "mean"))
                    if abs(float(printed) - mine) > 0.00501:
                        mism.append(("direction", kappa, row, reading, name, printed, mine))
        # agreement table
        section = text.split("## Agreement with the planted truth")[1].split("## The negative control")[0]
        for line in section.splitlines():
            m = re.match(r"\| (\d) \| (\w+) \| (\w+) \| ([\d.]+) \(([\d.]+)\) \| ([\d.]+) \(([\d.]+)\) \| ([\d.]+) \(([\d.]+)\) \|", line)
            if m:
                kappa, row, name = float(m.group(1)), m.group(2), m.group(3)
                reading = None if row in ("planted_patient", "module_free") else PRIMARY
                for i, key in ((4, "mean"), (6, "rho"), (8, "top")):
                    vals = over(kappa, row, reading, name, key)
                    n += 2
                    if abs(float(m.group(i)) - np.mean(vals)) > 0.00501 or abs(float(m.group(i + 1)) - np.std(vals)) > 0.00501:
                        mism.append(("agreement", kappa, row, name, key, m.group(i), m.group(i + 1), float(np.mean(vals)), float(np.std(vals))))
        # every reading
        section = text.split("## Every reading")[1].split("## The induces fit")[0]
        for line in section.splitlines():
            m = re.match(r"\| (\d) \| (\w+) \| (\w+) \| " + r" \| ".join([r"([\d.]+) \(p [^)]+\)"] * 4) + r" \|", line)
            if m:
                kappa, row, name = float(m.group(1)), m.group(2), m.group(3)
                for printed, reading in zip(m.groups()[3:], READINGS):
                    n += 1
                    mine = np.mean(over(kappa, row, reading, name, "mean"))
                    if abs(float(printed) - mine) > 0.00501:
                        mism.append(("every reading", kappa, row, name, reading, printed, mine))
        print(f"  printed cells compared: {n}; outside rounding: {len(mism)}")
        for entry in mism:
            print("   ", entry)
        # pooled p: the JSON's against an independent draw of this script's own
        data = json.loads(args.json[0].read_text())
        generator = np.random.default_rng(20261208)
        worst = 0.0
        flagged = []
        for entry in data["pooled"]:
            sel = [r for r in data["runs"] if r["kappa"] == entry["kappa"]]
            mats = [rec[(entry["kappa"], r["seed"], entry["row"], entry["reading"], entry["relievers"])]["ranks"] for r in sel]
            observed = float(np.mean([np.diag(m).mean() for m in mats]))
            null = np.zeros(20000)
            for mat in mats:
                null += mat[np.arange(8)[None, :], np.argsort(generator.random((20000, 8)), axis=1)].mean(axis=1)
            null /= len(mats)
            p = (1 + int((null <= observed + 1e-12).sum())) / 20001
            if abs(observed - entry["mean_rank"]) > 1e-9:
                flagged.append(("pooled mean", entry["kappa"], entry["row"], entry["reading"], entry["relievers"]))
            worst = max(worst, abs(p - entry["p_assignment"]))
            if abs(p - entry["p_assignment"]) > 0.02:
                flagged.append(("pooled p", entry["kappa"], entry["row"], entry["reading"], entry["relievers"], entry["p_assignment"], p))
        print(f"  pooled cells in the JSON: {len(data['pooled'])}; pooled mean rank differing from the recomputation: {sum(f[0] == 'pooled mean' for f in flagged)}; "
              f"largest |pooled p - an independent 20,000-draw p| {worst:.4f}; differing by more than 0.02: {sum(f[0] == 'pooled p' for f in flagged)}")
        for f in flagged:
            print("   ", f)


if __name__ == "__main__":
    main()
