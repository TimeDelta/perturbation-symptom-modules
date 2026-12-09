"""Review check: does the head-gate-free fit overfit through the off-support gates? (one post-loop fit, world seed 0)"""
import sys, numpy as np, torch
sys.path.insert(0, '.')
import experiments.ph_optimum_planted_controls as m

torch.set_num_threads(1)
world = m.make_world(0); layout = m.layout_of(world)
arm = m.ARM_BY_NAME['post_loop/raw/inert/own_field']
head = m.planted_head(world, layout, m.planted_gain(), seed=0)
on_support = head['gate_logit'] > -6
print('gates', head['gate_logit'].numel(), 'on support', int(on_support.sum()))
# replicate control3_run's fit but keep the gate logits
task = dict(world_seed=0, world='A', arm=arm.name, labels='bernoulli', head_gate='free', edge_gates='off', steps=300,
            learning_rate=0.05, gain_learning_rate=0.02, held_out_share=0.25)
orig_run = m.control3_run
captured = {}
orig_adam = torch.optim.Adam
class Spy(orig_adam):
    def __init__(self, groups, *a, **k):
        captured['groups'] = groups
        super().__init__(groups, *a, **k)
torch.optim.Adam = Spy
run = m.control3_run(task)
torch.optim.Adam = orig_adam
gate_logit = captured['groups'][2]['params'][0].detach()
print('train loss', round(run['train_loss'], 4), 'held-out fitted', round(run['held_out_loss'], 4), 'planted', round(run['held_out_loss_planted_model'], 4))
off = gate_logit[~on_support]
print('off-support gate logits: start -6; after fit: median', round(float(off.median()), 2), 'max', round(float(off.max()), 2),
      'share above -3', round(float((off > -3).float().mean()), 3), 'share above 0', round(float((off > 0).float().mean()), 3))
print('first/last history', run['history'][0], run['history'][-1])
