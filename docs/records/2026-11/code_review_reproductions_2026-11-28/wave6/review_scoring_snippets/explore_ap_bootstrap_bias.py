"""Is the group-bootstrap distribution of (model AP - popularity AP) shifted from the point difference? If it is shifted
upwards by more than its spread, a point difference at or below zero can come with p <= 0.05."""
import sys
import numpy as np
sys.path.insert(0, "experiments")
import score_confirmatory as sc
rng = np.random.default_rng(3)
n, k = 300, 12
for trial in range(6):
    labels = np.zeros((n, k)); 
    for j in range(k):
        labels[rng.choice(n, size=rng.integers(5, 9), replace=False), j] = 1
    mask = np.ones_like(labels, dtype=bool)
    # a model that places positives near the top half the time and at the very bottom otherwise
    model = rng.random((n, k))
    for j in range(k):
        positives = np.flatnonzero(labels[:, j])
        top = positives[: len(positives) // 2]
        model[top, j] = 1.5 + rng.random(len(top))
        model[positives[len(positives) // 2:], j] = -1.0
    popularity = np.tile(labels.mean(axis=0), (n, 1))
    columns = list(range(k))
    point = sc.macro_auprc(model, labels, mask, columns) - sc.macro_auprc(popularity, labels, mask, columns)
    members = [np.array([i]) for i in range(n)]
    generator = np.random.default_rng(trial)
    diffs = []
    for _ in range(1000):
        index = sc.bootstrap_rows("group", members, n, generator)
        diffs.append(sc.macro_auprc(model[index], labels[index], mask[index], columns) - sc.macro_auprc(popularity[index], labels[index], mask[index], columns))
    diffs = np.array(diffs)
    print(f"point {point:+.4f}  bootstrap mean {np.nanmean(diffs):+.4f}  sd {np.nanstd(diffs):.4f}  p {sc.one_sided_p(diffs):.4f}")
