"""Layer 1's links split by whether their module has any planted 0.9 link: gains at the converged joint fit (the
page's JSON) against gains at the planted activations (`relayer1_truth_gains.py`), and the module's number cost.
Run: python <this file> <truth gains json>"""
from relayer1_common import *

T = json.load(open(sys.argv[1]))
_, STn, _, _ = load(NEW_PATH)
for n in (300, 1200):
    P = np.array([np.array(r['planted_strength']) for r in static(STn, n)])            # worlds x modules x symptoms
    Gf = np.array([np.array(r['gains']) for r in static(STn, n)])
    Gt = np.array([np.array(T[f"{r['seed']} {n}"]['gains']) for r in static(STn, n)])
    cost = np.array([r['module_number_cost']['per_module_P_cancels'] for r in static(STn, n)])
    has_strong = (P == 0.9).any(2)                                                       # worlds x modules
    print('== training perturbations', n, '| modules with a 0.9 link:', int(has_strong.sum()), 'without:', int((~has_strong).sum()), 'of', has_strong.size,
          '(every module has a planted link:', bool((P > 0).any(2).all()), ')')
    for name, m in (('modules with a 0.9 link', has_strong), ('modules with 0.3 links only', ~has_strong)):
        mm = np.broadcast_to(m[:, :, None], P.shape)
        weak, unpl = mm & (P == 0.3), mm & (P == 0)
        t = math.log(192)
        print(f'  {name}: number cost median %.2f, mean %.2f, over 20 nats in %d of %d' % (np.median(cost[m]), cost[m].mean(), (cost[m] > 20).sum(), m.sum()))
        print('     0.3 links: %d; median gain at the fit %.2f, at the planted activations %.2f; over ln 192: fit %d, planted activations %d; over 1 nat: fit %d, planted activations %d' % (
            weak.sum(), np.median(Gf[weak]), np.median(Gt[weak]), (Gf[weak] > t).sum(), (Gt[weak] > t).sum(), (Gf[weak] > 1).sum(), (Gt[weak] > 1).sum()))
        print('     unplanted links: %d; over 1 nat: fit %d (%.1f%%), planted activations %d (%.1f%%); over ln 192: fit %d, planted activations %d; greatest gain fit %.2f, planted activations %.2f' % (
            unpl.sum(), (Gf[unpl] > 1).sum(), 100 * (Gf[unpl] > 1).mean(), (Gt[unpl] > 1).sum(), 100 * (Gt[unpl] > 1).mean(), (Gf[unpl] > t).sum(), (Gt[unpl] > t).sum(), Gf[unpl].max(), Gt[unpl].max()))
    # where the chance links of the reference arm and of the ln 192 threshold sit
    top = np.argsort(np.where(P == 0, Gf, -1).ravel())[::-1][:20]
    w, k, s = np.unravel_index(top, P.shape)
    print('  the 20 greatest unplanted gains at the fit: on modules with 0.3 links only: %d of 20 (such modules hold %.0f%% of unplanted links)' % ((~has_strong[w, k]).sum(), 100 * (np.broadcast_to((~has_strong)[:, :, None], P.shape) & (P == 0)).sum() / (P == 0).sum()))
