"""The 'group' arm of pooling_worlds.py again, from the saved Bayes factors, with the pooling weight beta kept in [0, 4] and
a ridge of 1 on it (the first version left beta free and it ran to -600 in worlds whose groups mean nothing). Also a
'group_fixed' arm with beta fixed at 2 (no fitting of the pooling weight). Usage: python group_arm_ridge.py <outputs dir>"""
import sys, json, glob, numpy as np
d = sys.argv[1]
def kept_at_chance(score, pl, c):
    ch = np.sort(score[~pl])[::-1]; return int((score[pl] > ch[c]).sum())
def arm(logBF, W, fixed_beta=None):
    K, S = logBF.shape; post = lambda lp: 1 / (1 + np.exp(-np.clip(lp + logBF, -50, 50)))
    pi = 0.1
    for _ in range(300): q = post(np.log(pi / (1 - pi))); pi = float(np.clip(q.mean(), 1e-4, .999))
    alpha, beta = np.log(pi / (1 - pi)), (fixed_beta if fixed_beta is not None else 0.0)
    for _ in range(400):
        n = q @ W.T
        for _ in range(30):                                   # Newton on (alpha, beta), ridge on beta
            mu = 1 / (1 + np.exp(-(alpha + beta * n))); r = (q - mu).ravel(); w = (mu * (1 - mu)).ravel(); X = np.stack([np.ones(K * S), n.ravel()], 1)
            if fixed_beta is not None:
                alpha += r.sum() / max(w.sum(), 1e-9); continue
            g = X.T @ r - np.array([0, beta]); H = (X * w[:, None]).T @ X + np.diag([1e-8, 1.0]); step = np.linalg.solve(H, g)
            alpha += step[0]; beta = float(np.clip(beta + step[1], 0, 4))
        new = 0.5 * q + 0.5 * post(alpha + beta * n)
        if np.abs(new - q).max() < 1e-9: break
        q = new
    return q, beta
for kind in "ABC":
    for P in (300, 1200):
        tot = {}
        for f in sorted(glob.glob(f"{d}/pool_{kind}_seed*_P{P}.json")):
            r = json.load(open(f)); pl = np.array(r["planted"], bool); G = np.array(r["G"]); logBF = np.array(r["logBF"]); st = np.array(r["strength"]); S = pl.shape[1]
            groups = np.repeat(np.arange(S // 3), 3); W = (groups[:, None] == groups[None]).astype(float); np.fill_diagonal(W, 0); W /= W.sum(1, keepdims=True)
            for name, fb in (("group_ridge", None), ("group_fixed2", 2.0)):
                q, beta = arm(logBF, W, fb); keep = q > 0.5; c = int(keep[~pl].sum()); low = pl & (G < 1)
                for key, v in ((f"{name} kept", keep[pl].sum()), (f"{name} weak", keep[st == 0.3].sum()), (f"{name} low", keep[low].sum()), (f"{name} chance", c), (f"{name} same", kept_at_chance(G, pl, c)),
                               (f"{name} beta", beta), (f"{name} @0", kept_at_chance(q, pl, 0)), (f"{name} @2", kept_at_chance(q, pl, 2)), (f"{name} @5", kept_at_chance(q, pl, 5))):
                    tot.setdefault(key, []).append(v)
            for c in (0, 2, 5): tot.setdefault(f"labels @{c}", []).append(kept_at_chance(G, pl, c))
            tot.setdefault("lowN", []).append(int((pl & (G < 1)).sum())); tot.setdefault("planted", []).append(int(pl.sum()))
        s = lambda k: int(np.sum(tot[k]))
        print(f"world {kind} P={P}: planted {s('planted')}; labels alone kept at <=0/2/5 chance per world: {s('labels @0')}/{s('labels @2')}/{s('labels @5')}")
        for name in ("group_ridge", "group_fixed2"):
            print(f"   {name:12s}: at <=0/2/5 chance: {s(name + ' @0')}/{s(name + ' @2')}/{s(name + ' @5')} | own decision: kept {s(name + ' kept')} (0.3-links {s(name + ' weak')}; {s(name + ' low')} of the {s('lowN')} with G < 1), chance admitted {s(name + ' chance')} {[int(x) for x in tot[name + ' chance']]}; labels alone at the same chance keep {s(name + ' same')} | beta mean {np.mean(tot[name + ' beta']):.2f}")
