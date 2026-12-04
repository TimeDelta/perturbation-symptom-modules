"""Tables of the reading of 4 December 2026 for decision 9.160: the layer-1 price arms at three activation settings
(the page's converged joint fit with no activation price, docs/generated/planted_head_checks_rerun.json; the refit
with the activation price, layer1_refit_2026-12-03.json; the planted activations, arms_planted.json), and where the
refit's chance links sit.

Run: python <this file> <page json> <refit json> <arms_planted json>"""
import json, math, sys
import numpy as np

page = {(r['seed'], r['num_training']): r for r in json.load(open(sys.argv[1]))['runs'] if r.get('layer') == 'static'}
refit = {(r['seed'], r['num_training']): r for r in json.load(open(sys.argv[2]))['runs']}
planted = json.load(open(sys.argv[3]))
ARMS = ['a: (1/2) ln P', 'b: log_symptoms, no number cost', 'b: log_symptoms, uniform, P_cancels', 'b: log_symptoms, uniform, P_kept (min)',
        'b: log_symptoms, uniform, P_kept (harmonic)', 'b: subset_code, uniform, P_cancels', 'b: subset_code, no number cost',
        'b: log_candidates, no number cost', 'b: log_candidates, uniform, P_cancels', 'b: log_candidates, arcsine, P_cancels',
        'b: log_candidates, uniform, P_kept (min)', 'b: log_candidates, uniform, P_kept (harmonic)', 'c: data-chosen rate, uniform']
W = range(10)


def arr(src, n, key):
    return np.stack([np.array(src[(w, n)][key]) for w in W])


def counts(setting, n, arm):
    """per world: 0.9 kept, 0.3 kept, chance in"""
    rows = []
    for w in W:
        if setting == 'planted':
            p = planted[f'{w} {n}']; P = np.array(p['planted_strength']); k = np.array(p['kept'][arm]).astype(bool)
            rows.append(((k & (P == 0.9)).sum(), (k & (P == 0.3)).sum(), (k & (P == 0)).sum()))
        else:
            r = (page if setting == 'page' else refit)[(w, n)]; a = r['arms'][arm]
            rows.append((r['planted_strong'] - a['planted_out_strong'], r['planted_weak'] - a['planted_out_weak'], a['chance_in']))
    return np.array(rows)


for n in (300, 1200):
    P = arr(refit, n, 'planted_strength')
    assert (P == np.stack([np.array(planted[f'{w} {n}']['planted_strength']) for w in W])).all() and (P == arr(page, n, 'planted_strength')).all()
    G = {'page': arr(page, n, 'gains'), 'refit': arr(refit, n, 'gains'), 'planted': np.stack([np.array(planted[f'{w} {n}']['gains']) for w in W])}
    R = {'page': arr(page, n, 'number_cost_uniform'), 'refit': arr(refit, n, 'number_cost_uniform'),
         'planted': np.stack([np.array(planted[f'{w} {n}']['number_cost_uniform']) for w in W])}
    print(f'\n================ {n} training perturbations; planted 0.9 {(P == 0.9).sum()}, 0.3 {(P == 0.3).sum()}, unplanted {(P == 0).sum()}')
    print('\n-- T1. arms: 0.9 kept / 0.3 kept / chance in (range per world) [precision of the open set] at page | refit | planted')
    for arm in ARMS:
        cells = []
        for s in ('page', 'refit', 'planted'):
            c = counts(s, n, arm); t = c.sum(0)
            cells.append('%3d /%3d /%3d (%d to %d) [%.2f]' % (t[0], t[1], t[2], c[:, 2].min(), c[:, 2].max(), (t[0] + t[1]) / max(1, t.sum())))
        print('%-46s %s' % (arm, ' | '.join(cells)))
    print('\n-- T2. B.2 rows: best chance gain per world mean (greatest); unplanted over 1 nat; flat ln192; flat (1/2)ln n; flat ln12; frontier 0, 3, 13 chance')
    for s in ('page', 'refit', 'planted'):
        g = G[s]; ch = np.sort(g[P == 0])[::-1]; best = [g[w][P[w] == 0].max() for w in W]
        f = lambda t: '%d / %d / %d' % (((g > t) & (P == 0.9)).sum(), ((g > t) & (P == 0.3)).sum(), ((g > t) & (P == 0)).sum())
        fr = lambda c: '%d / %d' % (((g > ch[c]) & (P == 0.9)).sum(), ((g > ch[c]) & (P == 0.3)).sum())
        print('%-8s %.2f (%.2f) | %d | %s | %s | %s | %s ; %s ; %s' % (s, np.mean(best), max(best), (g[P == 0] > 1).sum(), f(math.log(192)), f(0.5 * math.log(n)), f(math.log(12)), fr(0), fr(3), fr(13)))
        print('         median gain 0.9 %.2f (under 1 nat %d, under 5.26 %d); 0.3 %.2f (under 1 nat %d, under 5.26 %d); R: corr with gain %.2f, median on 0.9 %.2f, 0.3 %.2f, unplanted %.2f' % (
            np.median(g[P == 0.9]), (g[P == 0.9] < 1).sum(), (g[P == 0.9] < 5.2575).sum(), np.median(g[P == 0.3]), (g[P == 0.3] < 1).sum(), (g[P == 0.3] < 5.2575).sum(),
            np.corrcoef(g.ravel(), R[s].ravel())[0, 1], np.median(R[s][P == 0.9]), np.median(R[s][P == 0.3]), np.median(R[s][P == 0])))
    print('\n-- T3. each arm against the flat threshold (pooled) admitting as many chance links: arm planted kept minus frontier planted kept (0.9, 0.3)')
    for s in ('refit', 'planted'):
        g = G[s]; ch = np.sort(g[P == 0])[::-1]
        out = []
        for arm in ARMS:
            t = counts(s, n, arm).sum(0); c = t[2]
            fk = (((g > ch[c]) & (P == 0.9)).sum(), ((g > ch[c]) & (P == 0.3)).sum())
            out.append('%s: chance %d, arm %d/%d, frontier %d/%d, diff %+d' % (arm[:38], c, t[0], t[1], fk[0], fk[1], t[0] + t[1] - fk[0] - fk[1]))
        print(s); print('   ' + '\n   '.join(out))
    print('\n-- T4. paired over worlds at the refit: worlds where arm A keeps more 0.9 / more 0.3 / admits more chance than arm B (A>B, A<B)')
    pairs = [('a: (1/2) ln P', 'b: log_candidates, no number cost'), ('a: (1/2) ln P', 'b: log_candidates, uniform, P_cancels'),
             ('b: log_symptoms, uniform, P_cancels', 'b: log_candidates, uniform, P_cancels'), ('a: (1/2) ln P', 'b: log_symptoms, uniform, P_cancels'),
             ('b: log_candidates, no number cost', 'b: log_candidates, uniform, P_cancels'),
             ('b: log_candidates, uniform, P_cancels', 'b: log_candidates, uniform, P_kept (min)'),
             ('b: log_candidates, uniform, P_cancels', 'b: log_candidates, arcsine, P_cancels'),
             ('b: log_candidates, uniform, P_kept (min)', 'b: log_candidates, uniform, P_kept (harmonic)'),
             ('c: data-chosen rate, uniform', 'a: (1/2) ln P')]
    for a, b in pairs:
        d = counts('refit', n, a) - counts('refit', n, b)
        print('%-40s vs %-42s 0.9 (%d,%d) 0.3 (%d,%d) chance (%d,%d); totals %+d %+d %+d' % (a[:40], b[:42], (d[:, 0] > 0).sum(), (d[:, 0] < 0).sum(), (d[:, 1] > 0).sum(), (d[:, 1] < 0).sum(), (d[:, 2] > 0).sum(), (d[:, 2] < 0).sum(), *d.sum(0)))
    print('\n-- T5. activations at the refit: modules by class')
    scale = arr(refit, n, 'fit_scale'); frac = arr(refit, n, 'activation_fractional_share')
    corr = np.stack([np.array(planted[f'{w} {n}']['fitted_planted_activation_correlation']) for w in W])
    tscale = np.stack([np.array(planted[f'{w} {n}']['true_scale']) for w in W])
    step = frac < 0.1; weak_only = ((P == 0.9).sum(2) == 0) & ((P == 0.3).sum(2) > 0); none = (P > 0).sum(2) == 0
    low = corr < 0.9
    print('modules 160: step %d; |scale| over 15 %d; correlation with planted activation under 0.9: %d, under 0.5: %d; weak-only %d; no planted link %d; step or low-corr %d' % (
        step.sum(), (np.abs(scale) > 15).sum(), low.sum(), (corr < 0.5).sum(), weak_only.sum(), none.sum(), (step | low).sum()))
    print('planted scale range %.1f to %.1f; fitted |scale| median %.1f, max %.1f; fitted/planted scale ratio median %.2f; corr median %.3f' % (tscale.min(), tscale.max(), np.median(np.abs(scale)), np.abs(scale).max(), np.median(scale / tscale), np.median(corr)))
    print('weak-only modules: step %d, low-corr %d of %d; others: step %d, low-corr %d of %d' % ((step & weak_only).sum(), (low & weak_only).sum(), weak_only.sum(), (step & ~weak_only).sum(), (low & ~weak_only).sum(), (~weak_only).sum()))
    bad = (step | low)[:, :, None] & np.ones_like(P, bool)
    wo = weak_only[:, :, None] & np.ones_like(P, bool)
    un = P == 0
    print('unplanted links on step-or-low-corr modules: %d of %d (%.0f%%); on weak-only modules %d' % ((un & bad).sum(), un.sum(), 100 * (un & bad).sum() / un.sum(), (un & wo).sum()))
    print('\n-- T6. the refit\'s chance links under flat thresholds and the uniform P_cancels arms: how many sit on a step-or-low-corr module, on a weak-only module; how many also pass at the planted activations; their gain at planted activations')
    gr, gp = G['refit'], G['planted']
    thresholds = {'(1/2) ln n': np.full(P.shape, 0.5 * math.log(n)), 'ln 12 (log_symptoms, no R)': np.full(P.shape, math.log(12)), 'ln 192 (log_candidates, no R)': np.full(P.shape, math.log(192)),
                  'ln 12 + R': math.log(12) + R['refit'], 'ln 192 + R': math.log(192) + R['refit']}
    tp = {'(1/2) ln n': np.full(P.shape, 0.5 * math.log(n)), 'ln 12 (log_symptoms, no R)': np.full(P.shape, math.log(12)), 'ln 192 (log_candidates, no R)': np.full(P.shape, math.log(192)),
          'ln 12 + R': math.log(12) + R['planted'], 'ln 192 + R': math.log(192) + R['planted']}
    for name, t in thresholds.items():
        c = un & (gr > t); cp = un & (gp > tp[name])
        gpc = gp[c]
        print('%-30s chance %d: on step/low-corr module %d, weak-only module %d; also chance at planted %d (planted-activation chance total %d); gain at planted activations of these: median %.2f, under 1 nat %d, over (1/2)ln n %d' % (
            name, c.sum(), (c & bad).sum(), (c & wo).sum(), (c & cp).sum(), cp.sum(), np.median(gpc) if c.sum() else float('nan'), (gpc < 1).sum(), (gpc > 0.5 * math.log(n)).sum()))
        # rates
        print('%-30s   chance rate on step/low-corr modules %.1f%% (%d of %d), on the others %.1f%% (%d of %d); planted activations overall %.2f%%' % (
            '', 100 * (c & bad).sum() / (un & bad).sum(), (c & bad).sum(), (un & bad).sum(), 100 * (c & ~bad).sum() / (un & ~bad).sum(), (c & ~bad).sum(), (un & ~bad).sum(), 100 * cp.sum() / un.sum()))
    d = gr - gp
    for p in (0.9, 0.3, 0.0):
        x = d[P == p]
        print('gain at refit minus gain at planted activations, planted %s: mean %+.2f median %+.2f; over +1 nat %d, under -1 nat %d of %d' % (p, x.mean(), np.median(x), (x > 1).sum(), (x < -1).sum(), len(x)))
    x = d[un & bad]; y = d[un & ~bad]
    print('   unplanted on step/low-corr modules: mean %+.2f, over +1 nat %d of %d; on the others: mean %+.2f, over +1 nat %d of %d' % (x.mean(), (x > 1).sum(), len(x), y.mean(), (y > 1).sum(), len(y)))
    dp = G['page'] - gp
    print('   page (no activation price) minus planted, unplanted: over +1 nat %d' % ((dp[un] > 1).sum()))
    # loss below the planted loss
    for s, src in (('page', page), ('refit', refit)):
        below = [src[(w, n)]['representability']['planted_loss'] - min(src[(w, n)]['representability']['joint_fit_from_truth_loss'], src[(w, n)]['representability']['joint_fit_from_neutral_loss']) for w in W]
        print('   %s: best joint fit below the planted loss by mean %.1f nats (%.1f to %.1f)' % (s, np.mean(below), min(below), max(below)))
    print('   refit module_number_cost P_cancels mean %.2f' % np.mean([refit[(w, n)]['module_number_cost']['P_cancels'] for w in W]))
    print('   median price per link at refit (planted/unplanted), mean over worlds:')
    for arm in ARMS:
        a = [refit[(w, n)]['arms'][arm] for w in W]
        if a[0]['median_price_planted'] is not None:
            print('      %-46s %.2f / %.2f' % (arm, np.mean([x['median_price_planted'] for x in a]), np.mean([x['median_price_unplanted'] for x in a])))
