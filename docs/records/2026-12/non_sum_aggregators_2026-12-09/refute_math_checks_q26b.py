"""Q26b: the structured search for refute_math.md (Opus 5.5, 9 December 2026). Imports no sibling script.
Node 0 = pool M with a first-order sink of resting share lam outside the graph, node 1 = its consumer reaction v
(P1: (1 + y_E)(1 + f_e(y_M))), node 2 = its producer p, node 3 = another node. At rest the sum form's row of J - I for
M is [-1, -(1-lam)/lam, 1/lam, 0]; the log form's row is that row times delta = lam (1 + y_M)/(1 + y_p) = lam at rest
(derived in Q26 of refute_math_checks.py and checked there numerically). The consumer's row has +e (its substrate
factor's slope) on M. Rows 2 and 3 are random. Search for networks where the registered continuous-time test (every
eigenvalue of J - I with negative real part) gives different verdicts for the two forms of the same pool.
"""
import numpy as np

rng = np.random.default_rng(91209)
hits = {"sum stable, log unstable": None, "sum unstable, log stable": None}
for trial in range(400000):
    lam = rng.choice([0.5, 0.3, 0.1])
    e = rng.uniform(0.1, 1.0)
    A = np.zeros((4, 4))
    A[0] = [-1.0, -(1 - lam) / lam, 1 / lam, 0.0]
    A[1] = [e, -1.0, 0.0, rng.normal(0, 1) * (rng.random() < 0.7)]
    A[2] = [rng.normal(0, 1) * (rng.random() < 0.7), rng.normal(0, 1) * (rng.random() < 0.5), -1.0,
            rng.normal(0, 1.5) * (rng.random() < 0.7)]
    A[3] = [rng.normal(0, 1.5) * (rng.random() < 0.7), rng.normal(0, 1) * (rng.random() < 0.5),
            rng.normal(0, 1) * (rng.random() < 0.5), -1.0]
    D = np.eye(4)
    D[0, 0] = lam
    s_sum = max(np.linalg.eigvals(A).real)
    s_log = max(np.linalg.eigvals(D @ A).real)
    if s_sum < -0.02 and s_log > 0.02 and hits["sum stable, log unstable"] is None:
        hits["sum stable, log unstable"] = (A.copy(), lam, s_sum, s_log)
    if s_sum > 0.02 and s_log < -0.02 and hits["sum unstable, log stable"] is None:
        hits["sum unstable, log stable"] = (A.copy(), lam, s_sum, s_log)
    if all(v is not None for v in hits.values()):
        break
print(f"draws: {trial + 1}")
for k, v in hits.items():
    if v is None:
        print(f"{k}: none found")
        continue
    A, lam, s1, s2 = v
    print(f"{k}: lambda {lam}; max Re eig of J - I: sum form {s1:+.3f}, log form {s2:+.3f}")
    print(np.array2string(np.round(A, 3)))
