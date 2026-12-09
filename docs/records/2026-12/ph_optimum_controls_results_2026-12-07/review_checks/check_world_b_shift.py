"""Review check: how far world B's planted multipliers shrink the proton deviations the live sensitivity (set on world A's
gains) reaches: the largest |sensitivity x deviation| per compartment, and the count of perturbations shifting pH by 0.1+."""
import sys, numpy as np, torch
sys.path.insert(0, '.')
import experiments.ph_optimum_planted_controls as m
for seed in (0, 1, 2):
    world = m.make_world(seed); layout = m.layout_of(world); sens = m.live_sensitivity(world, layout)
    for kind in ('A', 'B'):
        truth = m.planted_world(world, layout, kind, seed)
        params = {"centre": torch.as_tensor(world.reference_rest, dtype=m.DTYPE), "width": torch.full((len(world.enzyme_node),), 1.5, dtype=m.DTYPE),
                  "gain": m.planted_gain(), "sensitivity": sens, "edge_multiplier": truth["edge_multiplier"]}
        field = m.settle(world, layout, m.ARMS[0], params, np.arange(240))["settled"]
        fraction = (sens[:, None] * (layout.proton_select @ field)).abs().max(dim=1).values
        shift = m.ph_shift(layout, field, sens).abs().max(dim=0).values
        print(seed, kind, 'largest fraction per compartment', [round(float(v), 3) for v in fraction], 'perturbations with a shift >= 0.1 pH somewhere', int((shift >= 0.1).sum()))
