"""Done on Opus 5.5 under the owner's waiver of 7 December 2026 ("finish the G3 check yourself"), not on Fable;
whether a Fable recheck follows is the owner's to say.
One-sided 5% critical Spearman values by simulation (200,000 permutations), n = 21, 28, 30."""
import numpy as np
rng = np.random.default_rng(1)
for n in (21, 28, 30):
    x = np.arange(n)
    r = np.array([np.corrcoef(x, rng.permutation(n))[0, 1] for _ in range(200_000)])
    print(n, round(float(np.quantile(r, 0.95)), 3))
