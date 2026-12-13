"""The registration (docs/preregistration.md lines 801-803, 15 October 2026) says the deciding bootstrap 'resamples the
five composite seeds and the leakage groups together, so the interval includes the seed variance'. The scorer resamples
rows only and averages all five seeds in every resample. Toy: four seeds with no signal, one seed with a strong one."""
import sys, io, contextlib
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
import scorer_harness as harness

root = Path(sys.argv[1])
rng = np.random.default_rng(0)
num_rows, num_symptoms = 240, 4
in_lockbox = np.zeros(num_rows, dtype=bool); in_lockbox[:160] = True
group_ids = [f"g{i // 2}" for i in range(num_rows)]
degrees = rng.integers(1, 30, num_rows)
outcomes = (rng.random((num_rows, num_symptoms)) < 0.2).astype(float)
symptoms = [f"s{j}" for j in range(num_symptoms)]
noise = {seed: rng.normal(size=(num_rows, num_symptoms)) for seed in range(5)}
signal_of_seed = {0: -0.6, 1: -0.6, 2: -0.6, 3: -0.6, 4: 6.0}

def model_predictions(seed, variant):
    signal = signal_of_seed[seed] if variant != "rewired" else 0.0
    return signal * outcomes + noise[seed]

base_rate = outcomes[~in_lockbox].mean(axis=0)
baselines = {"popularity": np.tile(base_rate, (num_rows, 1))}
paths = harness.build(root, model_predictions, baselines, outcomes, in_lockbox, group_ids, degrees, list(range(5)), symptoms, symptoms)
with contextlib.redirect_stdout(io.StringIO()):
    result = harness.run(paths, root, list(range(5)), list(baselines), extra=["--num-bootstrap", "400"])
entry = result["models"][harness.TOY_MODEL]
best = result["best_baseline"]["macro"]
per_seed = {seed: round(scores["macro"] - result["baseline_scores"]["real"][best]["macro"], 3) for seed, scores in entry["seed_scores_real"].items()}
print("per-seed macro differences (model minus popularity):", per_seed)
macro = entry["readings"]["macro"]
print(f"deciding macro reading {macro['difference']:+.3f}, 95% interval [{macro['lower_95']:+.3f}, {macro['upper_95']:+.3f}], p {macro['p_one_sided']:.4f}")
print("p(H1)", round(entry["p_h1"], 4), "H1 confirmed", entry["H1_confirmed"])
# what resampling the seeds with the groups would give: per resample, draw 5 seeds with replacement
seed_differences = np.array(list(per_seed.values()))
draws = np.random.default_rng(1).integers(0, 5, size=(4000, 5))
print("share of seed resamples whose seed mean is <= 0:", float((seed_differences[draws].mean(axis=1) <= 0).mean()))
