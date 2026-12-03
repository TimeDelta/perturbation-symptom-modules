"""Layer 1's profile gains at the joint fit's activations (the page's, old and new) against the same gains at the
planted activations (`relayer1_truth_gains.py`). Run: RELAYER1_OLD_JSON=<old> python <this file> <truth gains json>"""
from relayer1_common import *

T = json.load(open(sys.argv[1]))
_, STo, _, _ = load(OLD_PATH)
_, STn, _, _ = load(NEW_PATH)
for n in (300, 1200):
    P = np.concatenate([np.array(r['planted_strength']).ravel() for r in static(STn, n)])
    Pt = np.concatenate([np.array(T[f"{r['seed']} {n}"]['planted_strength']).ravel() for r in static(STn, n)])
    assert (P == Pt).all()
    G = {'old fit (2000 iterations)': np.concatenate([np.array(r['gains']).ravel() for r in static(STo, n)]),
         'new fit (converged)': np.concatenate([np.array(r['gains']).ravel() for r in static(STn, n)]),
         'planted activations': np.concatenate([np.array(T[f"{r['seed']} {n}"]['gains']).ravel() for r in static(STn, n)])}
    world = np.repeat(np.arange(10), 192)
    print('== training perturbations', n)
    a_price = 0.5 * math.log(n)
    for name, g in G.items():
        ch = np.sort(g[P == 0])[::-1]
        best = [g[(world == w) & (P == 0)].max() for w in range(10)]
        line = f'{name:28s}'
        line += ' | median gain 0.9 %.2f, 0.3 %.2f | under 1 nat: 0.9 %d, 0.3 %d' % (np.median(g[P == 0.9]), np.median(g[P == 0.3]), (g[P == 0.9] < 1).sum(), (g[P == 0.3] < 1).sum())
        line += ' | best chance gain per world mean %.2f greatest %.2f | unplanted over 1 nat %d' % (np.mean(best), max(best), (g[P == 0] > 1).sum())
        print(line)
        for t, tn in ((a_price, '(1/2) ln n = %.2f' % a_price), (math.log(192), 'ln 192 = 5.26')):
            print('      flat threshold %s: kept 0.9 %d, 0.3 %d, chance in %d' % (tn, ((g > t) & (P == 0.9)).sum(), ((g > t) & (P == 0.3)).sum(), ((g > t) & (P == 0)).sum()))
        print('      frontier (pooled), chance links -> 0.9, 0.3 kept:', {c: (int(((g > ch[c]) & (P == 0.9)).sum()), int(((g > ch[c]) & (P == 0.3)).sum())) for c in (0, 3, 13, 37)})
        # per world at most 2 chance links (the evidenced-negatives table's reference row)
        kept = 0
        for w in range(10):
            m = world == w; c2 = np.sort(g[m & (P == 0)])[::-1][2]
            kept += int((m & (P > 0) & (g > c2)).sum())
        print('      planted kept at 2 chance links per world: %d of 333' % kept)
    gt, gn = G['planted activations'], G['new fit (converged)']
    d = gn - gt
    for p in (0.9, 0.3, 0.0):
        x = d[P == p]
        print('   gain at the converged fit minus gain at the planted activations, planted %s: mean %+.2f median %+.2f; fit higher by over 1 nat on %d, lower by over 1 nat on %d of %d' % (p, x.mean(), np.median(x), (x > 1).sum(), (x < -1).sum(), len(x)))
    print('   correlation of the two gains: all links %.3f; 0.3 links %.3f; unplanted %.3f' % (np.corrcoef(gt, gn)[0, 1], np.corrcoef(gt[P == 0.3], gn[P == 0.3])[0, 1], np.corrcoef(gt[P == 0], gn[P == 0])[0, 1]))
    # which links does the ln 192 threshold keep at one and not the other
    t = math.log(192)
    for p in (0.9, 0.3, 0.0):
        print('   ln 192 threshold, planted %s: kept at both %d, at the fit only %d, at the planted activations only %d' % (p, ((gt > t) & (gn > t) & (P == p)).sum(), ((gn > t) & ~(gt > t) & (P == p)).sum(), ((gt > t) & ~(gn > t) & (P == p)).sum()))
