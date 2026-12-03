"""Layer 1 old (commit 9fa9515, joint fits capped at 2000 iterations) against new (commit 076cf76, joint fits
run to convergence), fit by fit. Run: RELAYER1_OLD_JSON=<old json> python relayer1_compare.py"""
from relayer1_common import *

_, STo, _, _ = load(OLD_PATH)
_, STn, TR, _ = load(NEW_PATH)
print('keys of representability:', list(STn[0]['representability'].keys()))
print('keys of joint_fit_convergence:', {k: v for k, v in STn[0]['joint_fit_convergence'].items()})

print('\n== 1. losses: joint fit (better of the two starts) minus planted loss, old and new, per world')
for n in (300, 1200):
    rows = []
    for o, w in zip(static(STo, n), static(STn, n)):
        assert o['seed'] == w['seed']
        ro, rn = o['representability'], w['representability']
        bo = min(ro['joint_fit_from_truth_loss'], ro['joint_fit_from_neutral_loss']) - ro['planted_loss']
        bn = min(rn['joint_fit_from_truth_loss'], rn['joint_fit_from_neutral_loss']) - rn['planted_loss']
        gap_o = abs(ro['joint_fit_from_truth_loss'] - ro['joint_fit_from_neutral_loss'])
        gap_n = abs(rn['joint_fit_from_truth_loss'] - rn['joint_fit_from_neutral_loss'])
        rows.append((bo, bn, gap_o, gap_n, rn['joint_fit_from_neutral_loss'] < rn['joint_fit_from_truth_loss']))
    a = np.array([r[:4] for r in rows])
    print(n, 'below planted, old mean %.2f [%.2f, %.2f]; new mean %.2f [%.2f, %.2f]; new minus old mean %.2f [%.2f, %.2f]' % (
        a[:, 0].mean(), a[:, 0].min(), a[:, 0].max(), a[:, 1].mean(), a[:, 1].min(), a[:, 1].max(),
        (a[:, 1] - a[:, 0]).mean(), (a[:, 1] - a[:, 0]).min(), (a[:, 1] - a[:, 0]).max()))
    print('   gap between the two starts: old mean %.2f max %.2f; new mean %.2f max %.2f; per world new' % (
        a[:, 2].mean(), a[:, 2].max(), a[:, 3].mean(), a[:, 3].max()), np.round(a[:, 3], 2).tolist(),
        '; neutral start the lower in', sum(r[4] for r in rows), 'of 10')

print('\n== 2. convergence records (new)')
c = collections.Counter()
for r in STn:
    for k, v in r['joint_fit_convergence'].items():
        c[(k, v['converged'], v['stop'])] += 1
        if not v['converged']:
            print('  not converged:', r['seed'], r['num_training'], k, v)
for k, v in sorted(c.items(), key=str): print('  ', k, v)

print('\n== 3. gains, link by link')
for n in (300, 1200):
    Go = np.concatenate([np.array(r['gains']).ravel() for r in static(STo, n)])
    Gn = np.concatenate([np.array(r['gains']).ravel() for r in static(STn, n)])
    P = np.concatenate([np.array(r['planted_strength']).ravel() for r in static(STn, n)])
    d = Gn - Go
    for p in (0.9, 0.3, 0.0):
        x = d[P == p]
        print(n, 'planted', p, 'gain new minus old: mean %+.3f median %+.3f, |d|>0.5 in %d, |d|>1 in %d, |d|>2 in %d of %d; least %+.2f greatest %+.2f' % (
            x.mean(), np.median(x), (abs(x) > 0.5).sum(), (abs(x) > 1).sum(), (abs(x) > 2).sum(), len(x), x.min(), x.max()))
    print('   correlation of old and new gains %.4f' % np.corrcoef(Go, Gn)[0, 1])
    ch_o = np.sort(Go[P == 0])[::-1][:6]; ch_n = np.sort(Gn[P == 0])[::-1][:6]
    print('   six greatest unplanted gains old', np.round(ch_o, 2).tolist(), 'new', np.round(ch_n, 2).tolist())
    for t, name in ((0.5 * 0 + 2.85 if n == 300 else 3.55, 'a'), (math.log(192), 'ln 192')):
        for p in (0.9, 0.3, 0.0):
            ko, kn = (Go > t) & (P == p), (Gn > t) & (P == p)
            print('   threshold %s=%.2f planted %s: kept old %d new %d, entered %d left %d' % (name, t, p, ko.sum(), kn.sum(), (kn & ~ko).sum(), (ko & ~kn).sum()))
    ch = np.sort(Gn[P == 0])[::-1]
    print('   new frontier, chance links admitted -> 0.9 kept, 0.3 kept:', {c_: (int(((Gn > ch[c_]) & (P == 0.9)).sum()), int(((Gn > ch[c_]) & (P == 0.3)).sum())) for c_ in (0, 1, 2, 3, 13)})
    bo = [r['best_chance_gain'] for r in static(STo, n)]; bn = [r['best_chance_gain'] for r in static(STn, n)]
    print('   best chance gain per world: old mean %.2f max %.2f; new mean %.2f max %.2f' % (np.mean(bo), max(bo), np.mean(bn), max(bn)))

print('\n== 4. number cost R (uniform), link by link, and the module numbers')
for n in (300, 1200):
    Ro = np.concatenate([np.array(r['number_cost_uniform']).ravel() for r in static(STo, n)])
    Rn = np.concatenate([np.array(r['number_cost_uniform']).ravel() for r in static(STn, n)])
    P = np.concatenate([np.array(r['planted_strength']).ravel() for r in static(STn, n)])
    Gn = np.concatenate([np.array(r['gains']).ravel() for r in static(STn, n)])
    print(n, 'R new minus old: mean %+.3f, |d|>0.5 in %d of %d; new medians planted 0.9 %.2f, 0.3 %.2f, unplanted %.2f; corr(R, gain) %.2f; R least %.2f greatest %.2f' % (
        (Rn - Ro).mean(), (abs(Rn - Ro) > 0.5).sum(), len(Rn), np.median(Rn[P == 0.9]), np.median(Rn[P == 0.3]), np.median(Rn[P == 0]), np.corrcoef(Rn, Gn)[0, 1], Rn.min(), Rn.max()))
    mo = [r['module_number_cost'] for r in static(STo, n)]; mn = [r['module_number_cost'] for r in static(STn, n)]
    print('   module numbers, mean over worlds: old P_cancels %.2f P_kept %.2f; new P_cancels %.2f P_kept %.2f' % (
        np.mean([m['P_cancels'] for m in mo]), np.mean([m['P_kept'] for m in mo]), np.mean([m['P_cancels'] for m in mn]), np.mean([m['P_kept'] for m in mn])))
    per = np.array([m['per_module_P_cancels'] for m in mn])  # worlds x modules
    print('   new per module: median %.2f, quartiles %s, over 20 nats in %d of %d modules, over 50 in %d, over 100 in %d; worlds with a module over 50: %d of 10; mean without the modules over 20: %.2f' % (
        np.median(per), np.round(np.percentile(per, [25, 75]), 2).tolist(), (per > 20).sum(), per.size, (per > 50).sum(), (per > 100).sum(), ((per > 50).any(1)).sum(), per[per <= 20].mean()))
    # which modules: number of planted links on the module, and of 0.9 links
    PS = np.array([np.array(r['planted_strength']) for r in static(STn, n)])  # worlds x modules x symptoms
    nl = (PS > 0).sum(2); ns = (PS == 0.9).sum(2)
    for lo, hi in ((0, 20), (20, 50), (50, 1e9)):
        m = (per > lo) & (per <= hi)
        if m.sum(): print('     modules with cost in (%g, %g]: %d; planted links per module mean %.2f (0.9 links %.2f); with no planted link %d; with no 0.9 link %d' % (lo, hi, m.sum(), nl[m].mean(), ns[m].mean(), (nl[m] == 0).sum(), (ns[m] == 0).sum()))
    # gains on the links of the high-cost modules, old against new
    Go3 = np.array([np.array(r['gains']) for r in static(STo, n)]); Gn3 = np.array([np.array(r['gains']) for r in static(STn, n)])
    hi_m = per > 20
    d = (Gn3 - Go3)
    print('     gain new minus old on links of modules over 20 nats: mean abs %.3f (n %d); on the other modules: mean abs %.3f' % (abs(d[hi_m]).mean(), d[hi_m].size, abs(d[~hi_m]).mean()))
    if 'per_module_P_cancels' in mo[0]:
        pero = np.array([m['per_module_P_cancels'] for m in mo]); print('   old per module: median %.2f greatest %.2f' % (np.median(pero), pero.max()))

print('\n== 5. the page\'s low-gain counts by strength (8.10)')
for n in (300, 1200):
    for key in ('gain_planted_below_0_1', 'gain_planted_below_1'):
        print(n, key, 'old', sum(r[key] for r in static(STo, n)), 'new', sum(r[key] for r in static(STn, n)))
    for t in ('0.1', '1'):
        print('   new by strength under', t, {s: sum(r['gain_planted_below_by_strength'][t][s] for r in static(STn, n)) for s in ('strong', 'weak')})

print('\n== 6. evidenced negatives: stored propensities')
print(collections.Counter((k, v.get('propensity')) for r in STn for k, v in r['evidenced_negatives'].items()))
print('old:', collections.Counter((k, v.get('propensity')) for r in STo for k, v in r['evidenced_negatives'].items()))
print('used arm identical old and new, worlds where the counts at 0/2/5 are the same:')
for n in (300, 1200):
    for eps in ('0.1', '0.3'):
        for arm in ('used', 'as unlabelled'):
            k = f'eps {eps}, evidenced negatives {arm}'
            same = sum(all(o['evidenced_negatives'][k][c] == w['evidenced_negatives'][k][c] for c in '025') for o, w in zip(static(STo, n), static(STn, n)))
            tot_o = [sum(o['evidenced_negatives'][k][c] for o in static(STo, n)) for c in '025']; tot_n = [sum(o['evidenced_negatives'][k][c] for o in static(STn, n)) for c in '025']
            print('  ', n, k, 'same in', same, 'of 10; totals old', tot_o, 'new', tot_n)
    print('  ', n, 'observed totals old', [sum(o['evidenced_negatives']['observed'][c] for o in static(STo, n)) for c in '025'], 'new', [sum(o['evidenced_negatives']['observed'][c] for o in static(STn, n)) for c in '025'])

print('\n== 7. not determinable: totals and the drift between fitted and truth')
for n in (300, 1200):
    for key in ('fitted oracle half_exp 0.05', 'fitted mimic half_exp 0.05', 'truth oracle half_exp 0.05', 'truth mimic half_exp 0.05', 'fitted mimic half_exp 0.25', 'fitted mimic sqrt 0.05', 'fitted oracle sqrt 0.05'):
        t = lambda ST: tuple(sum(r['not_determinable_counts'][key][s] for r in static(ST, n)) for s in ('strong', 'weak', 'unplanted'))
        print(n, f'{key:30s} old', t(STo), 'new', t(STn), ' share of unplanted new %.3f' % (t(STn)[2] / 1587))
    for key in STn[0]['not_determinable_drift']:
        if '0.05' not in key or 'half_exp' not in key: continue
        for s in ('strong', 'weak'):
            f = lambda ST: tuple(sum(r['not_determinable_drift'][key][s][k] for r in static(ST, n)) for k in ('not_determinable_fitted_only', 'not_determinable_truth_only'))
            print('   drift', n, key, s, '(fitted only, truth only): old', f(STo), 'new', f(STn))
