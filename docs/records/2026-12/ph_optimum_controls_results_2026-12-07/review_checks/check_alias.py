"""Review check: for proteins at two resting values, does the second solution of the static discounts (Fable report
section 2) fall inside the width bounds at control 2's seeds, and does it leave the inert arms' outputs unchanged?"""
import sys, numpy as np, torch
sys.path.insert(0, '.')
import experiments.ph_optimum_planted_controls as m
torch.set_num_threads(1)

def alias(r1, r2, c, s):
    a1, a2 = abs(r1 - c) / s, abs(r2 - c) / s
    if min(r1, r2) < c < max(r1, r2):
        if abs(a1 - a2) < 1e-12: return None
        s2 = abs(r2 - r1) / abs(a1 - a2)
        lo, hi = (r1, a1), (r2, a2)
        if r1 > r2: lo, hi = hi, lo
        c2 = lo[0] - lo[1] * s2 if lo[1] < hi[1] else hi[0] + hi[1] * s2
    else:
        s2 = abs(r2 - r1) / (a1 + a2)
        lo = (r1, a1) if r1 < r2 else (r2, a2)
        c2 = lo[0] + lo[1] * s2
    return c2, s2

for seed in (0, 1, 2):
    world = m.make_world(seed); layout = m.layout_of(world)
    head = m.untrained_head(world, 6, 8, seed)
    for offset in (0.0, 1.0, -1.0):
        found, blind, total = 0, 0, 0
        for p in np.flatnonzero(world.group == 2):
            ks = world.enzyme_compartments[p]; r1, r2 = world.rest[ks[0]], world.rest[ks[1]]
            c = world.reference_rest[p] + offset; s = 1.5
            total += 1
            out = alias(r1, r2, c, s)
            if out is None or not (m.WIDTH_LOW <= out[1] <= m.WIDTH_HIGH): continue
            found += 1
            # check: the static discounts agree
            w = lambda cc, ss: np.exp(-((np.array([r1, r2]) - cc) / ss) ** 2)
            assert np.allclose(w(c, s), w(*out)), (w(c, s), w(*out))
            if offset == 1.0 and seed == 0:
                arm = m.ARM_BY_NAME['inside/raw/inert/edge']
                params = {"gain": m.planted_gain(), "sensitivity": torch.zeros(5, dtype=m.DTYPE)}
                centre = torch.as_tensor(world.reference_rest + offset, dtype=m.DTYPE); width = torch.full((len(centre),), 1.5, dtype=m.DTYPE)
                rows = np.arange(world.num_perturbations)
                base = m.head_output(head, m.settle(world, layout, arm, {**params, "centre": centre, "width": width}, rows)["field"])[0]
                c2 = centre.clone(); s2 = width.clone(); c2[p] = out[0]; s2[p] = out[1]
                moved = m.head_output(head, m.settle(world, layout, arm, {**params, "centre": c2, "width": s2}, rows)["field"])[0]
                change = float((moved - base).abs().max())
                blind += change < 1e-12
                print(f'  seed 0 +1 protein {p} rests {r1},{r2} c {c:.2f} s 1.5 -> alias c {out[0]:.2f} s {out[1]:.2f}; inside/raw/inert/edge largest change {change:.1e}')
        print(f'world {seed} offset {offset:+g}: group two {total}, alias inside width bounds {found}')
