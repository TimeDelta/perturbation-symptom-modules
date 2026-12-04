"""Module-level look at the refit's activations: planted against fitted scale, and where the chance links of the
original price sit by module class. Run: python <this file> <refit json> <arms_planted json>"""
import json, math, sys
import numpy as np
from scipy.stats import chi2
refit = {(r['seed'], r['num_training']): r for r in json.load(open(sys.argv[1]))['runs']}
planted = json.load(open(sys.argv[2]))
for n in (300, 1200):
    print('\n==', n)
    ts = np.array([planted[f'{w} {n}']['true_scale'] for w in range(10)]); fs = np.array([refit[(w, n)]['fit_scale'] for w in range(10)])
    tb = np.array([planted[f'{w} {n}']['true_bias'] for w in range(10)]); fb = np.array([refit[(w, n)]['fit_bias'] for w in range(10)])
    print('planted scale per world (min, max):', [(round(float(a.min()), 1), round(float(a.max()), 1)) for a in ts])
    print('planted scale quantiles 0/25/50/75/90/100:', np.quantile(ts, [0, .25, .5, .75, .9, 1]).round(1), ' over 15:', (ts > 15).sum(), 'of 160')
    print('fitted |scale| quantiles:', np.quantile(np.abs(fs), [0, .25, .5, .75, .9, 1]).round(1), ' over 15:', (np.abs(fs) > 15).sum(), '; fitted over twice planted:', (np.abs(fs) > 2 * ts).sum(), '; fitted under half planted:', (np.abs(fs) < 0.5 * ts).sum(), '; negative fitted scale:', (fs < 0).sum())
    big = np.abs(fs) > 15
    print('modules with fitted |scale| over 15: (planted, fitted) ', [(round(float(a), 1), round(float(b), 1)) for a, b in zip(ts[big], fs[big])])
    print('planted bias range %.1f to %.1f; fitted %.1f to %.1f' % (tb.min(), tb.max(), fb.min(), fb.max()))
    P = np.array([refit[(w, n)]['planted_strength'] for w in range(10)]); g = np.array([refit[(w, n)]['gains'] for w in range(10)])
    gp = np.array([planted[f'{w} {n}']['gains'] for w in range(10)])
    corr = np.array([planted[f'{w} {n}']['fitted_planted_activation_correlation'] for w in range(10)])
    frac = np.array([refit[(w, n)]['activation_fractional_share'] for w in range(10)])
    step = frac < 0.1; low = corr < 0.9; weak_only = ((P == 0.9).sum(2) == 0)
    over2 = np.abs(fs) > 2 * ts
    un = P == 0
    cls = {'step': step, 'correlation under 0.9': low, 'step or correlation under 0.9': step | low, 'weak-only': weak_only, 'fitted scale over twice planted': over2,
           'well fitted (not step, correlation 0.9 or more)': ~(step | low), 'well fitted and has a 0.9 link': ~(step | low) & ~weak_only, 'weak-only and not well fitted': weak_only & (step | low),
           'weak-only and well fitted': weak_only & ~(step | low), 'has a 0.9 link and not well fitted': ~weak_only & (step | low)}
    for tname, t in (('(1/2) ln n', 0.5 * math.log(n)), ('ln 192', math.log(192))):
        c = un & (g > t); cp = un & (gp > t)
        print(' threshold %s: chance at refit %d, at planted activations %d (in both %d); Wilks half-chi-square reference 0.5 P(chi2_1 > 2t) x 1587 = %.1f' % (tname, c.sum(), cp.sum(), (c & cp).sum(), 0.5 * chi2.sf(2 * t, 1) * 1587))
        for name, m in cls.items():
            mm = m[:, :, None] & un
            print('    %-48s modules %3d, unplanted links %4d, chance at refit %2d (%.1f%%), at planted %d' % (name, m.sum(), mm.sum(), (c & mm).sum(), 100 * (c & mm).sum() / max(1, mm.sum()), (cp & mm).sum()))
    print(' worlds with chance links, original price (per world):', [int((un[w] & (g[w] > 0.5 * math.log(n))).sum()) for w in range(10)])
    print(' fit start read at:', [refit[(w, n)]['fit_start'] for w in range(10)])
    print(' two starts apart in objective (nats):', [round(abs(refit[(w, n)]['joint_fit_convergence']['from_truth']['objective'] - refit[(w, n)]['joint_fit_convergence']['from_neutral']['objective']), 2) for w in range(10)])
    print(' activation price at the fit read (nats): mean %.1f; at planted scale and bias: mean %.1f' % (
        np.mean([refit[(w, n)]['joint_fit_convergence'][refit[(w, n)]['fit_start']]['activation_price'] for w in range(10)]),
        np.mean([(0.5 * (ts[w] / 10) ** 2 + 0.5 * (tb[w] / 10) ** 2 + 2 * math.log(10 * math.sqrt(2 * math.pi))).sum() for w in range(10)])))
