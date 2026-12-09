"""Review check after 185088ff: the largest |sensitivity x deviation| per compartment and the count of perturbations shifting
pH by 0.1+ somewhere, for world A, world B and B clean, each with the live sensitivity set on its own field (as control 3
now does), beside world B with world A's sensitivity (as before the review)."""
import sys, numpy as np, torch
sys.path.insert(0, '.')
import experiments.ph_optimum_planted_controls as m
for seed in (0, 1, 2):
    world = m.make_world(seed); layout = m.layout_of(world)
    for kind in ('A', 'B', 'B_clean'):
        truth = m.planted_world(world, layout, kind, seed)
        for label, sens in (("own", m.live_sensitivity(world, layout, truth["edge_multiplier"])), ("A's", m.live_sensitivity(world, layout))):
            if kind != 'B' and label != "own":
                continue
            params = {"centre": torch.as_tensor(world.reference_rest, dtype=m.DTYPE), "width": torch.full((len(world.enzyme_node),), 1.5, dtype=m.DTYPE),
                      "gain": m.planted_gain(), "sensitivity": sens, "edge_multiplier": truth["edge_multiplier"]}
            field = m.settle(world, layout, m.ARMS[0], params, np.arange(240))["settled"]
            fraction = (sens[:, None] * (layout.proton_select @ field)).abs().max(dim=1).values
            shift = m.ph_shift(layout, field, sens).abs().max(dim=0).values
            print(seed, kind, label, 'sensitivity', 'largest fraction per compartment', [round(float(v), 3) for v in fraction],
                  'perturbations with a shift >= 0.1 pH somewhere', int((shift >= 0.1).sum()), flush=True)
