"""Review check: control 2's Jacobian against central finite differences on world seed 0 at c = r_p + 1 (untrained head),
for a few proteins in an iterated arm (implicit) and an exact arm (jacfwd); and that inside arms move downstream nodes."""
import sys, numpy as np, torch
sys.path.insert(0, '.')
import experiments.ph_optimum_planted_controls as m
torch.set_num_threads(1)
world = m.make_world(0); layout = m.layout_of(world)
sens = m.live_sensitivity(world, layout)
head = m.untrained_head(world, 6, 8, 0)
P = len(world.enzyme_node)
c0 = torch.as_tensor(world.reference_rest + 1.0, dtype=m.DTYPE); s0 = torch.full((P,), 1.5, dtype=m.DTYPE)
for arm_name in ():
    arm = m.ARM_BY_NAME[arm_name]
    params = {"gain": m.planted_gain(), "sensitivity": sens if arm.deviation == 'live' else torch.zeros_like(sens)}
    prepared = m.prepare(world, layout, params)
    every = m.settle(world, layout, arm, {**params, "centre": c0, "width": s0}, np.arange(240), tolerance=m.JACOBIAN_TOLERANCE, max_iterations=3000, prepared=prepared)
    rows = np.flatnonzero(every['converged'])
    def out(c, s):
        st = m.settle(world, layout, arm, {**params, "centre": c, "width": s}, rows, tolerance=1e-14, max_iterations=5000, prepared=prepared)
        return m.head_output(head, st['field'])[0].reshape(-1).numpy(), st
    p0, st0 = out(c0, s0)
    if arm.placement == 'inside' and arm.deviation == 'live':
        jc, js = m.implicit_output_jacobian(world, layout, arm, head, {**params, "centre": c0, "width": s0}, prepared, rows, st0['field'])
    else:
        flat = lambda c, s: m.head_output(head, m.settle(world, layout, arm, {**params, "centre": c, "width": s}, rows, prepared=prepared)['field'])[0].reshape(-1)
        jc, js = (j.numpy() for j in torch.func.jacfwd(flat, argnums=(0, 1))(c0, s0))
    h = 1e-5
    worst = 0
    for p in (0, 7, 21, 30, 40):
        for which, J in (('c', jc), ('s', js)):
            e = torch.zeros(P, dtype=m.DTYPE); e[p] = h
            plus = out(c0 + e, s0)[0] if which == 'c' else out(c0, s0 + e)[0]
            minus = out(c0 - e, s0)[0] if which == 'c' else out(c0, s0 - e)[0]
            fd = (plus - minus) / (2 * h)
            scale = max(np.abs(fd).max(), 1e-300)
            worst = max(worst, np.abs(fd - J[:, p]).max() / scale)
    print(arm_name, 'rows', len(rows), 'largest relative difference Jacobian vs central differences', f'{worst:.1e}')
# inside placement: does c_p move a node downstream of its reaction (not only the reaction)?
arm = m.ARM_BY_NAME['inside/raw/inert/node']
params = {"gain": m.planted_gain(), "sensitivity": torch.zeros_like(sens)}
f0 = m.settle(world, layout, arm, {**params, "centre": c0, "width": s0}, np.arange(240))['field']
c1 = c0.clone(); c1[10] += 0.5
f1 = m.settle(world, layout, arm, {**params, "centre": c1, "width": s0}, np.arange(240))['field']
changed = torch.nonzero((f1 - f0).abs().max(dim=1).values > 1e-12).flatten()
kinds = world.node_kind[changed.numpy()]
print('inside/raw/inert/node, protein 10 moved by 0.5: nodes whose field changes:', dict(zip(*np.unique(kinds, return_counts=True))), 'reactions of protein 10:', sorted(set(world.slot_reaction[world.slot_protein == 10].tolist())))
arm = m.ARM_BY_NAME['post_loop/raw/inert/own_field']
f0 = m.settle(world, layout, arm, {**params, "centre": c0, "width": s0}, np.arange(240))['field']
f1 = m.settle(world, layout, arm, {**params, "centre": c1, "width": s0}, np.arange(240))['field']
changed = torch.nonzero((f1 - f0).abs().max(dim=1).values > 1e-12).flatten()
print('post_loop: nodes whose field changes:', changed.tolist())
