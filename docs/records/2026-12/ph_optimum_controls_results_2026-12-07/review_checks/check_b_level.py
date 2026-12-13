"""Review check (7 December 2026): how much world B's multipliers lower the field's level, and what multipliers
normalised to mean 1 within each relation would do. Per world seed: the largest proton deviation of B (as built) and of
B normalised relative to A's; whether the planted inside/normalised/live/node iteration settles; and the start of a B
fit (unmultiplied field, B's own sensitivity): its largest proton fraction and unsettled perturbations."""
import sys
import numpy as np
import torch
sys.path.insert(0, '.')
import experiments.ph_optimum_planted_controls as m

node_arm = m.ARM_BY_NAME["inside/normalised/live/node"]
for seed in (0, 1, 2):
    world = m.make_world(seed); layout = m.layout_of(world)
    truth = m.planted_world(world, layout, "B", seed)
    built = truth["edge_multiplier"]
    relation = torch.as_tensor(world.stated["relation"])
    normalised = built.clone()
    for r in relation.unique():
        mask = relation == r
        normalised[mask] = built[mask] / built[mask].mean()
    rows = np.arange(world.num_perturbations)
    base = {"centre": torch.as_tensor(world.reference_rest, dtype=m.DTYPE), "width": torch.full((len(world.enzyme_node),), 1.5, dtype=m.DTYPE),
            "gain": m.planted_gain()}
    def deviation(multiplier):
        field = m.settle(world, layout, m.ARMS[0], {**base, "sensitivity": torch.zeros(len(world.rest), dtype=m.DTYPE), "edge_multiplier": multiplier}, rows)["settled"]
        return (layout.proton_select @ field).abs().max(dim=1).values
    a, b, bn = deviation(None), deviation(built), deviation(normalised)
    print(seed, "largest proton deviation relative to A: built", np.round((b / a).numpy(), 2), "normalised", np.round((bn / a).numpy(), 2),
          "multiplier range normalised", round(float(normalised.min()), 2), round(float(normalised.max()), 2), flush=True)
    for label, multiplier in (("built", built), ("normalised", normalised)):
        sensitivity = m.live_sensitivity(world, layout, multiplier)
        planted = m.settle(world, layout, node_arm, {**base, "sensitivity": sensitivity, "edge_multiplier": multiplier, "slot_centre": layout.slot_rest.clone()},
                           rows, tolerance=m.PLANTED_TOLERANCE)
        start = m.settle(world, layout, node_arm, {**base, "sensitivity": sensitivity}, rows, tolerance=m.FIT_TOLERANCE, max_iterations=m.FIT_MAX_ITERATIONS)
        fraction = (sensitivity * a).max()
        print(seed, label, "planted unsettled", int((~planted["converged"]).sum()), "fit start: largest fraction on the unmultiplied field",
              round(float(fraction), 2), "unsettled within", m.FIT_MAX_ITERATIONS, int((~start["converged"]).sum()), flush=True)
