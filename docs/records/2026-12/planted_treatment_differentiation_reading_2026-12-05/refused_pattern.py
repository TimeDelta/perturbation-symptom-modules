"""Probe 4 of the reading of test 1 of decision 9.162 (5 December 2026): the reliever pattern that the script's
calibrated_dose refuses at seed 5, kappa 1 (the script stops there), and the dose response of each module's first
pattern at seeds 0 and 5: is the planted value monotone in the dose, as calibrated_dose's docstring assumes?
Synthetic worlds only. Run from the repository root: PYTHONPATH=. python <this file> > refused_pattern.txt"""
import numpy as np

from experiments.run_planted_growth_check import PlantSettings
from experiments.run_planted_module_readout_test import WorldSettings
from experiments.run_planted_treatment_differentiation import (
    RELIEVER_STREAM, TreatmentSettings, one_module_relievers, opposing_pattern, planted_value_of, treatment_world,
    unshared_members)

DOSES = 10.0 ** np.arange(-7.0, 6.5, 0.5)
settings = TreatmentSettings()
for seed, kappa in ((5, 1.0), (0, 1.0), (0, 4.0)):
    world = treatment_world(seed, kappa, 1000, WorldSettings(), PlantSettings(), settings)
    num_nodes = world.base.scaled_response.shape[1]
    try:
        one_module_relievers(world, settings)
        print(f"seed {seed} kappa {kappa:g}: the script's one_module_relievers runs")
    except RuntimeError as error:
        print(f"seed {seed} kappa {kappa:g}: the script's one_module_relievers raises: {error}")
    stream = np.random.default_rng([seed, RELIEVER_STREAM])
    for k, (members, signs) in enumerate(unshared_members(world)):
        pattern = opposing_pattern(members, signs, settings.reliever_sources, stream, num_nodes)
        values = np.array([planted_value_of(world, k, dose * pattern[None])[0] for dose in DOSES])
        target = -world.planted_half_way[k]
        rises = int((np.diff(values) > 1e-12).sum())
        crossings = int((np.diff(np.sign(values - target)) != 0).sum())
        print(f"   module {k}: target {target:.4g}; value at dose 1e-7 {values[0]:.3g}, lowest {values.min():.3g} at dose {DOSES[values.argmin()]:.3g}, "
              f"at dose 1e6 {values[-1]:.3g}; steps of the dose grid on which the value rises: {rises} of {len(DOSES) - 1}; crossings of the target: {crossings}")
        if seed == 5 and k == 0:
            print("      dose: value  " + "  ".join(f"{dose:.0e}: {value:.3g}" for dose, value in zip(DOSES[::2], values[::2])))
        if seed == 5:
            break  # the refused pattern is module 0's, the first draw of the stream
