"""Development timing of control 2 on the two normalised live arms inside the solve, world seed 0 (not a result)."""
import time

import torch

torch.set_num_threads(1)

from experiments.ph_optimum_planted_controls import ARM_BY_NAME, control2_aggregate, control2_configuration, layout_of, live_sensitivity, make_world, untrained_head  # noqa: E402

world = make_world(0)
layout = layout_of(world)
sensitivity = live_sensitivity(world, layout)
head = untrained_head(world, 6, 8, 0)
for name in ("inside/normalised/live/edge", "inside/normalised/live/node"):
    for offset in (1.0, 0.0):
        started = time.time()
        configuration = control2_configuration(world, layout, ARM_BY_NAME[name], head, offset, sensitivity)
        aggregate = control2_aggregate(configuration["proteins"])
        print(name, offset, round(time.time() - started, 2), "s; steps", configuration["iterations"], "unconverged", configuration["unconverged_perturbations"],
              "largest mirror unconverged", max(record["mirror_unconverged_perturbations"] for record in configuration["proteins"]),
              {group: (values["share_pair_rank_2"], values["share_mirror_blind"], values["share_pair_inside_gate_span"]) for group, values in aggregate.items()},
              flush=True)
