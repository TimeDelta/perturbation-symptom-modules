import sys
sys.path.insert(0, "experiments")
import numpy as np
from sklearn.metrics import average_precision_score
import score_confirmatory as sc
rng = np.random.default_rng(1)
worst = 0
for trial in range(3000):
    n = rng.integers(2, 40)
    labels = (rng.random(n) < rng.random()).astype(float)
    scores = rng.integers(0, rng.integers(1, 6), n).astype(float) if trial % 2 else rng.random(n)
    a = sc.average_precision(scores, labels)
    if labels.sum() == 0 or labels.sum() == n:
        assert np.isnan(a); continue
    b = average_precision_score(labels, scores)
    worst = max(worst, abs(a - b))
print("max abs difference from sklearn", worst)
