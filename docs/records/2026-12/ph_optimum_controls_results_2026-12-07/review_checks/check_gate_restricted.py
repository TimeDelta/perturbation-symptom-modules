"""Review check: head gate free only on the nodes a pH weight sits on (the slots' reaction nodes and the weighted proteins'
own nodes), Bernoulli and expected labels, post-loop raw inert, world seed 0. Monkeypatches control3_run's gate logit."""
import sys, numpy as np, torch
sys.path.insert(0, '.')
import experiments.ph_optimum_planted_controls as m
torch.set_num_threads(1)
world = m.make_world(0)
nodes = sorted(set(world.slot_reaction.tolist()) | set(world.enzyme_node.tolist()))
mask = torch.zeros(world.num_nodes, dtype=torch.bool); mask[nodes] = True
print('weighted nodes', len(nodes), 'free gates', 6 * len(nodes))
orig_head = m.planted_head
for arm_name in ('post_loop/raw/inert/own_field', 'inside/raw/inert/node'):
    for labels in ('bernoulli', 'expected'):
        captured = {}
        orig_adam = torch.optim.Adam
        class Spy(orig_adam):
            def __init__(self, groups, *a, **k):
                g = groups[2]['params'][0]
                g.register_hook(lambda grad: grad * mask[None, :].to(grad.dtype))  # only the weighted nodes' gates move
                captured['g'] = g
                super().__init__(groups, *a, **k)
        torch.optim.Adam = Spy
        run = m.control3_run(dict(world_seed=0, world='A', arm=arm_name, labels=labels, head_gate='free', edge_gates='off', steps=300,
                                  learning_rate=0.05, gain_learning_rate=0.02, held_out_share=0.25))
        torch.optim.Adam = orig_adam
        agg = m.control3_aggregate(run)
        print(arm_name, labels, 'train', round(run['train_loss'], 4), 'held-out', round(run['held_out_loss'], 4), 'planted', round(run['held_out_loss_planted_model'], 4),
              {k: (round(v['side_of_rest_accuracy'], 2), round(v['median_abs_fitted_offset_from_rest'], 3)) for k, v in agg.items()})
