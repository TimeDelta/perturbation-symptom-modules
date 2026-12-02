"""What partial pooling across links recovers in planted worlds, beside what the labels alone give. Synthetic only;
read-only on the repository; writes one JSON per configuration.
Usage: python pooling_worlds.py <kind A|B|C> <seed> <P> <out.json>

Worlds (the graph, modules and planted activations are those of experiments/run_planted_head_checks.py, check A):
  A  the check's own symptoms: 1 to 3 links per module placed uniformly, every link 0.9 (the price pass's worlds).
  B  the same placement; each planted link is 0.9 or 0.3 with probability 1/2 (decision 9.159 (2)); labels redrawn.
  C  related symptoms: the 12 symptoms are 4 groups of 3; each module has a home group, links to each symptom of it with
     probability 0.7 (at least one) and to each other symptom with probability 0.03; strengths 0.9 or 0.3 as in B.
What is held at the truth: the modules and their planted activations a[i, k] (so this is the most favourable case for
every method; nothing is trained by gradient descent on a head). What is fitted, per symptom s, by bounded L-BFGS:
the leak and all 16 links l[k, s] in [0, 1] of  1 - p = (1 - leak) prod_k (1 - l[k, s] a[i, k]).
Per candidate link: G = profile log-likelihood gain of the link (free fit minus the fit with that link at 0, the rest
refitted), G1 the same with the link at 1 (a link that is its own gate), and a Bayes factor BF = int_0^1 exp(prof(l) -
prof(0)) dl on a grid of 11 strengths (uniform prior on the strength, nuisances profiled, not integrated).
Oracle limit per planted link, everything else known: sum of KL and the Bhattacharyya distance between the label
distributions with and without the link; any test of presence against absence has
  P(false alarm) + P(miss) >= (1/2) exp(-2 * Bhattacharyya distance)   (Le Cam's inequality).
Pooling arms (all use only the BF matrix; a link's posterior q = pi BF / (pi BF + 1 - pi)):
  eb      one open rate pi for every link, fitted by EM across the 192 links (exchangeable empirical Bayes)
  rowcol  logit pi[k, s] = alpha + u[k] + v[s], fitted by EM (a module and a symptom each have their own open rate)
  group   logit pi[k, s] = alpha + beta * (mean q of the same module's links to the OTHER symptoms of s's group); the
          groups are GIVEN (in C the planted groups; in A and B consecutive triples, which mean nothing there)
  learned as group, the 2 "related" symptoms of s being the two whose training labels correlate most with its own
"""
import sys, json, math
import numpy as np, torch
from scipy.optimize import minimize
sys.path.insert(0, '/home/user/perturbation-symptom-modules')
from experiments.run_planted_head_checks import LinkCheckSettings, planted_symptoms, planted_activation
from experiments.run_planted_module_readout_test import WorldSettings, build_world
torch.set_num_threads(1)
kind, seed, P, outpath = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
ws = WorldSettings(modules_per_kind=2); ls = LinkCheckSettings()
total = 1200 + ws.num_test_perturbations
world = build_world(ws, total, seed)
act = planted_activation(world.planted_value, world.planted_module_reached, ws).double().numpy()
sym = planted_symptoms(world, ws, ls, seed)
K, S = sym.planted_links.shape
rng = np.random.default_rng([seed, 19_000, {"A": 0, "B": 1, "C": 2}[kind]])
groups = np.repeat(np.arange(S // 3), 3)
if kind == "A":
    strength = sym.planted_links * ws.planted_link; labels = sym.symptom_labels.numpy().astype(float)
else:
    if kind == "B":
        placed = sym.planted_links.copy()
    else:
        placed = np.zeros((K, S), bool)
        for k in range(K):
            home = rng.integers(S // 3); inside = groups == home
            row = np.where(inside, rng.random(S) < 0.7, rng.random(S) < 0.03)
            if not row[inside].any(): row[rng.choice(np.flatnonzero(inside))] = True
            placed[k] = row
    strength = placed * np.where(rng.random((K, S)) < 0.5, 0.9, 0.3)
    prob = 1 - (1 - ws.planted_leak) * np.exp(np.log1p(-strength[None] * act[:, :, None]).sum(axis=1))
    labels = (rng.random(prob.shape) < prob).astype(float)
a = act[:P]; y = labels[:P]; planted = strength > 0
EPS = 1e-6

def nll_grad(x, free, fixed_l, ys):
    l = fixed_l.copy(); l[free] = x[:-1]; c = x[-1]
    t = np.minimum(l[None] * a, 1 - EPS)
    m = -c + np.log1p(-t).sum(axis=1)                      # log(1 - p) <= 0
    m = np.minimum(m, -1e-9)
    log_p = np.log(-np.expm1(m))
    ll = (ys * log_p + (1 - ys) * m).sum()
    dm = ys * (-np.exp(m - log_p)) + (1 - ys)             # d ll / d m
    dl = (dm[:, None] * (-a / (1 - t))).sum(axis=0)
    return -ll, -np.concatenate([dl[free], [-dm.sum()]])

def fit(ys, fixed=None, start=None):
    fixed = fixed or {}
    free = np.array([k for k in range(K) if k not in fixed]); fixed_l = np.zeros(K)
    for k, v in fixed.items(): fixed_l[k] = v
    starts = [np.concatenate([np.full(len(free), 0.3), [0.1]])]
    if start is not None: starts.insert(0, np.concatenate([start[0][free], [start[1]]]))
    best = None
    for x0 in starts[:1] if start is not None else starts:
        r = minimize(nll_grad, x0, args=(free, fixed_l, ys), jac=True, method="L-BFGS-B",
                     bounds=[(0, 1)] * len(free) + [(1e-6, 10)], options={"maxiter": 500, "ftol": 1e-10, "gtol": 1e-6})
        if best is None or r.fun < best.fun: best = r
    l = fixed_l.copy(); l[free] = best.x[:-1]
    return -best.fun, l, best.x[-1]

p_of_truth = 1 - (1 - ws.planted_leak) * np.exp(np.log1p(-strength[None] * a[:, :, None]).sum(axis=1))
GRID = np.linspace(0, 1, int(sys.argv[5]) if len(sys.argv) > 5 else 6)  # 11 in the first run (outputs/pool11grid_*), 6 in the batch
G = np.zeros((K, S)); G1 = np.zeros((K, S)); lhat = np.zeros((K, S)); logBF = np.zeros((K, S)); leak_hat = np.zeros(S)
ll_free_total = 0.0
# log-likelihood of the labels at the planted truth, for comparison with the free fit
ll_truth_total = float((y * np.log(p_of_truth) + (1 - y) * np.log(1 - p_of_truth)).sum())
for s in range(S):
    ll_full, l_full, c_full = fit(y[:, s]); lhat[:, s] = l_full; ll_free_total += ll_full; leak_hat[s] = -math.expm1(-c_full)
    for k in range(K):
        prof = np.array([fit(y[:, s], {k: v}, (l_full, c_full))[0] for v in GRID])
        ll_full_k = max(ll_full, prof.max())
        G[k, s] = ll_full_k - prof[0]; G1[k, s] = prof[-1] - prof[0]
        rel = np.exp(prof - prof[0]); logBF[k, s] = math.log(np.trapezoid(rel, GRID))

# oracle limit per planted link
def p_of(L): return 1 - (1 - ws.planted_leak) * np.exp(np.log1p(-L[None] * a[:, :, None]).sum(axis=1))
p_true = p_of(strength); KL = np.full((K, S), np.nan); BD = np.full((K, S), np.nan)
for k, s in zip(*np.nonzero(planted)):
    L = strength.copy(); L[k, s] = 0; q = p_of(L)[:, s]; p = p_true[:, s]
    KL[k, s] = (p * np.log(p / q) + (1 - p) * np.log((1 - p) / (1 - q))).sum()
    BD[k, s] = -np.log(np.sqrt(p * q) + np.sqrt((1 - p) * (1 - q))).sum()

# pooling arms
def post(logit_pi): return 1 / (1 + np.exp(-(logit_pi + logBF)))
def logistic_fit(X, q, ridge, iters=200):
    """soft-target logistic regression by Newton steps; X [n, d] (first column the intercept, not penalised)."""
    w = np.zeros(X.shape[1]); R = np.eye(X.shape[1]) * ridge; R[0, 0] = 0
    for _ in range(iters):
        mu = 1 / (1 + np.exp(-X @ w)); g = X.T @ (q - mu) - R @ w; H = (X * (mu * (1 - mu))[:, None]).T @ X + R + 1e-8 * np.eye(len(w))
        step = np.linalg.solve(H, g); w = w + step
        if np.abs(step).max() < 1e-8: break
    return w
arms = {}
pi = 0.1
for _ in range(500):
    q = post(math.log(pi / (1 - pi))); new = float(np.clip(q.mean(), 1e-4, 0.999))
    if abs(new - pi) < 1e-10: break
    pi = new
arms["eb"] = dict(q=q, params=dict(pi=pi))
kk, ss = np.meshgrid(np.arange(K), np.arange(S), indexing="ij")
X = np.concatenate([np.ones((K * S, 1)), np.eye(K)[kk.ravel()], np.eye(S)[ss.ravel()]], axis=1)
q = arms["eb"]["q"].copy()
for _ in range(200):
    w = logistic_fit(X, q.ravel(), ridge=1.0); new = post((X @ w).reshape(K, S))
    if np.abs(new - q).max() < 1e-8: break
    q = new
arms["rowcol"] = dict(q=q, params=dict(alpha=float(w[0]), u_sd=float(w[1:1 + K].std()), v_sd=float(w[1 + K:].std())))
def neighbour_arm(W):
    """W [S, S] row-normalised, zero diagonal: which symptoms count as related to s."""
    q = arms["eb"]["q"].copy(); w = np.zeros(2)
    for _ in range(300):
        n = q @ W.T                                         # [K, S]: mean posterior of the module's links to s's relatives
        Xn = np.stack([np.ones(K * S), n.ravel()], axis=1)
        w = logistic_fit(Xn, q.ravel(), ridge=0.0); new = 0.5 * q + 0.5 * post((Xn @ w).reshape(K, S))
        if np.abs(new - q).max() < 1e-9: break
        q = new
    return dict(q=q, params=dict(alpha=float(w[0]), beta=float(w[1])))
Wg = (groups[:, None] == groups[None]).astype(float); np.fill_diagonal(Wg, 0); Wg /= Wg.sum(axis=1, keepdims=True)
arms["group"] = neighbour_arm(Wg)
C = np.corrcoef(y.T); np.fill_diagonal(C, -np.inf); Wl = np.zeros((S, S))
for s in range(S): Wl[s, np.argsort(C[s])[-2:]] = 0.5
arms["learned"] = neighbour_arm(Wl)
learned_in_group = float(np.mean([(groups[np.flatnonzero(Wl[s])] == groups[s]).mean() for s in range(S)]))

out = dict(ll_truth=ll_truth_total, ll_free_fit=ll_free_total, kind=kind, seed=seed, P=P, K=K, S=S, planted=planted.astype(int).tolist(), strength=strength.tolist(), G=G.round(4).tolist(),
           G1=G1.round(4).tolist(), lhat=lhat.round(4).tolist(), logBF=logBF.round(4).tolist(), leak_hat=leak_hat.round(4).tolist(),
           KL=np.where(np.isnan(KL), -1, KL).round(4).tolist(), BD=np.where(np.isnan(BD), -1, BD).round(4).tolist(),
           learned_neighbours_in_planted_group=learned_in_group, label_rate=y.mean(axis=0).round(3).tolist(),
           arms={n: dict(q=v["q"].round(5).tolist(), params=v["params"]) for n, v in arms.items()})
json.dump(out, open(outpath, "w"))
pl = planted; weak = strength == 0.3
print(kind, seed, P, "planted", int(pl.sum()), "weak", int(weak.sum()), "| planted G<0.1:", int((G[pl] < 0.1).sum()), "G<1:", int((G[pl] < 1).sum()),
      "| chance G max %.2f, >0.1: %d, >1: %d" % (G[~pl].max(), (G[~pl] > 0.1).sum(), (G[~pl] > 1).sum()),
      "| " + " ".join(f"{n}: kept {int((v['q'][pl] > 0.5).sum())} chance {int((v['q'][~pl] > 0.5).sum())}" for n, v in arms.items()))
