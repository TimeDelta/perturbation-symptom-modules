"""Review check: one full-world fit of the slowest arm under the new fit (world seed 0, world A, Bernoulli, gate fixed)."""
import sys, time, json, torch
sys.path.insert(0, '.')
import experiments.ph_optimum_planted_controls as m
arm = sys.argv[1]
world = sys.argv[2] if len(sys.argv) > 2 else 'A'
t = time.time()
run = m.control3_run(dict(world_seed=0, world=world, arm=arm, labels='bernoulli', head_gate='fixed', edge_gates='off', steps=300,
                          learning_rate=0.05, gain_learning_rate=0.02, held_out_share=0.25))
agg = m.control3_aggregate(run)
json.dump(run, open(sys.argv[3], 'w'), default=float) if len(sys.argv) > 3 else None
keys = ('rejected_steps', 'train_unsettled_at_start', 'train_unsettled_at_end', 'largest_unconverged_perturbations', 'train_loss', 'held_out_loss',
        'held_out_loss_planted_model', 'held_out_loss_centres_at_rest', 'held_out_unconverged_fitted', 'held_out_unconverged_centres_at_rest', 'held_out_losses_over_settled_under_all')
print(arm, world, 'seconds', round(time.time() - t, 1), {k: run.get(k) for k in keys})
print({k: {kk: (round(vv, 3) if isinstance(vv, float) else vv) for kk, vv in v.items() if 'offset' in kk or 'accuracy' in kk} for k, v in agg.items()})
print(run['history'])
