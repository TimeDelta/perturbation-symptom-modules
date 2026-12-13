"""Development timing of control 2 per arm on world seed 0 (not a result)."""
import time
import torch
torch.set_num_threads(1)

from experiments.ph_optimum_planted_controls import ARMS, control2_aggregate, control2_configuration, layout_of, live_sensitivity, make_world, untrained_head

world = make_world(0)
layout = layout_of(world)
sensitivity = live_sensitivity(world, layout)
head = untrained_head(world, 6, 8, 0)
for arm in ARMS:
    started = time.time()
    configuration = control2_configuration(world, layout, arm, head, 1.0, sensitivity)
    aggregate = control2_aggregate(configuration["proteins"])
    print(arm.name, round(time.time() - started, 2), "s; iterations", configuration["iterations"], "unconverged", configuration["unconverged_perturbations"],
          {group: (values["share_pair_rank_2"], values["share_mirror_blind"], values["share_pair_inside_gate_span"]) for group, values in aggregate.items()},
          flush=True)
