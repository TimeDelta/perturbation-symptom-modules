import sys, time, numpy as np, torch
sys.path.insert(0, '.')
import experiments.ph_optimum_planted_controls as m
SMALL = dict(one_compartment=4, two_compartments=3, three_or_more=3, isozyme_pairs=1, transcription_factors=2, combinations=20, metabolites_per_compartment=5)
world = m.make_world(3, **SMALL); layout = m.layout_of(world); sens = m.live_sensitivity(world, layout)
head = m.untrained_head(world, 4, 3, 0)
for offset in (0.0, 1.0):
    for name in ('post_loop/raw/inert/own_field', 'inside/raw/inert/edge', 'inside/normalised/live/node', 'post_loop/normalised/inert/own_field'):
        conf = m.control2_configuration(world, layout, m.ARM_BY_NAME[name], head, offset, sens)
        for r in conf['proteins']:
            print(offset, name, r['group'], r['pair_rank'], [f"{v:.1e}" for v in r['pair_singular_values']], 'mirror', r['mirror_change'], 'second', r['second_solution'], r['second_solution_change'],
                  {k: f"{v:.2g}" for k, v in r['centre_standard_error'].items()}, 'res', [f"{v:.1e}" for v in r['pair_residual_beyond_gates_with_protein_node']])
        conf.update(world_seed=3, head='untrained', by_group=m.control2_aggregate(conf['proteins']))
        print('\n'.join(m.control2_tolerance_table([conf], 'untrained', offset)[-3:]))
