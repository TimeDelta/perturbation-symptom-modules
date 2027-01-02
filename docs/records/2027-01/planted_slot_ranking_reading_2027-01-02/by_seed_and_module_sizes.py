import json, sys, numpy as np
sys.path.insert(0, '.')
record = json.load(open('docs/generated/planted_slot_ranking_check.json'))
runs = record["runs"]
coupled = [r for r in runs if r["kappa"] >= 2.0]
def seed_means(name, ref, measure, rs=coupled, cond=lambda c: True):
    out = []
    for seed in sorted({r["seed"] for r in rs}):
        d = [c["arms"][name][measure] - c["arms"][ref][measure] for r in rs if r["seed"] == seed for c in r["conditions"] if cond(c)]
        out.append(float(np.mean(d)))
    return np.round(out, 3).tolist()
for name, ref in [("cap_2", "uncapped"), ("cap_4", "uncapped"), ("sourced_contamination", "uncapped"), ("sourced_generative", "uncapped"),
                  ("sourced_generative_strongest_symptom", "uncapped"), ("cap_2", "likelihood_gain"), ("sourced_generative_strongest_symptom", "likelihood_gain"),
                  ("cap_2", "largest"), ("likelihood_gain", "largest")]:
    print(name, "vs", ref, "slots by seed", seed_means(name, ref, "planted_modules_given_a_slot"), "auroc by seed", seed_means(name, ref, "test_auroc"))
print("every_grown vs likelihood_gain auroc by seed", seed_means("every_grown_module", "likelihood_gain", "test_auroc"))
print("every_grown vs best_match auroc by seed", seed_means("every_grown_module", "best_match", "test_auroc"))
print("cap_2 vs uncapped at b=0 only:", seed_means("cap_2", "uncapped", "planted_modules_given_a_slot", cond=lambda c: c["false_report_rate"] == 0.0),
      " at b=0.1 only:", seed_means("cap_2", "uncapped", "planted_modules_given_a_slot", cond=lambda c: c["false_report_rate"] == 0.1))
for b in (0.0, 0.02, 0.05, 0.1):
    print("b", b, {n: round(float(np.mean([c["arms"][n]["planted_modules_given_a_slot"] for r in coupled for c in r["conditions"] if c["false_report_rate"] == b])), 2)
                   for n in ("uncapped", "cap_1", "cap_2", "cap_4", "cap_8", "cap_16", "sourced_generative", "sourced_contamination", "sourced_generative_strongest_symptom", "likelihood_gain", "largest")})
# sizes of matched and unmatched pool modules
from experiments import run_planted_growth_check as g
from experiments.run_planted_module_readout_test import WorldSettings
from experiments.run_planted_slot_ranking_check import distinct_grown_modules, jaccard_with_planted
for kappa in (1.0, 2.0, 4.0):
    matched_sizes, other_sizes = [], []
    for seed in range(6):
        for P in (300, 1000):
            w = g.second_world(seed, kappa, P, 1000, WorldSettings(), g.PlantSettings())
            sets, _, _ = distinct_grown_modules(w)
            j = jaccard_with_planted(sets, w.growth.planted_members).max(axis=0)
            matched_sizes += [len(s) for s, x in zip(sets, j) if x >= 0.5]
            other_sizes += [len(s) for s, x in zip(sets, j) if x < 0.5]
    print("kappa", kappa, "matched modules", len(matched_sizes), "median size", np.median(matched_sizes), "others", len(other_sizes), "median size", np.median(other_sizes),
          "90th pct others", np.percentile(other_sizes, 90))
