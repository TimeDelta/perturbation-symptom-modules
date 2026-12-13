"""Numerical check of the derivation in section 4.2 of `chronic_exposure_design_2026-12-05.md` (decision 9.118).

The moderator feedback model of Gabrielsson and Peletier (2008, AAPS J 10:70-83), with the compound acting on the
production term,

    dR/dt = k_in * S / M - k_out * R,        dM/dt = k_tol * (R - M),

is integrated with a slow moderator (k_tol much smaller than k_out) through a long exposure (S held at a constant
value) and a washout (S back to 1). The derivation says that the response then sits near three plateaux, each the
steady state of a sub-system and none depending on a rate:

    acute      R0 * S          the moderator still at its baseline
    adapted    R0 * sqrt(S)    the moderator settled
    withdrawal R0 / sqrt(S)    the input removed, the moderator still at its adapted value

so that in logarithmic coordinates the three are log S, log S / 2 and -log S / 2: the linear two-edge loop with loop
gain 1 (response -> moderator +1, moderator -> response -1). The second part checks the general linear loop with
loop gain kappa: acute -x, adapted -x / (1 + kappa), withdrawal +kappa * x / (1 + kappa).

This is a toy with test values, not sourced, registered or physiological; it reads no graph and no label.

Usage: python docs/records/2026-12/chronic_exposure_design_2026-12-05_three_plateaux_check.py
"""
from __future__ import annotations

import math

import numpy as np
from scipy.integrate import solve_ivp

K_IN = 0.23   # the values of the figures in Gabrielsson and Peletier 2008 ("k in = 0.23, k out = 0.23 (R 0 = 1)")
K_OUT = 0.23
K_TOL = 0.00002  # slow moderator: k_tol / k_out is about 0.0001
EXPOSURE_ENDS = 1000000.0
WASHOUT_ENDS = 2000000.0


def moderator_model(stimulus_during_exposure: float) -> dict[str, float]:
    baseline = math.sqrt(K_IN / K_OUT)

    def derivative(time: float, state: np.ndarray) -> list[float]:
        response, moderator = state
        stimulus = stimulus_during_exposure if time < EXPOSURE_ENDS else 1.0
        return [K_IN * stimulus / moderator - K_OUT * response, K_TOL * (response - moderator)]

    exposure = solve_ivp(derivative, (0.0, EXPOSURE_ENDS), [baseline, baseline], method="LSODA", rtol=1e-10, atol=1e-12,
                         dense_output=True)
    washout = solve_ivp(derivative, (EXPOSURE_ENDS, WASHOUT_ENDS), exposure.y[:, -1], method="LSODA", rtol=1e-10, atol=1e-12,
                        dense_output=True)
    fast_settling_time = 15.0 / K_OUT  # fifteen response time constants: long for the response, short for the moderator
    return {
        "baseline": baseline,
        "acute, integrated": float(exposure.sol(fast_settling_time)[0]),
        "acute, derived": baseline * stimulus_during_exposure,
        "adapted, integrated": float(exposure.y[0, -1]),
        "adapted, derived": baseline * math.sqrt(stimulus_during_exposure),
        "withdrawal, integrated": float(washout.sol(EXPOSURE_ENDS + fast_settling_time)[0]),
        "withdrawal, derived": baseline / math.sqrt(stimulus_during_exposure),
        "after washout, integrated": float(washout.y[0, -1]),
    }


def linear_loop(loop_gain: float, exposure: float) -> dict[str, float]:
    """a = -x + n (the receptor's signalling under an antagonist of size x and an adaptive state n);
    n = -kappa * a (the adaptive state opposes the deviation). Solved as three linear systems."""
    acute = -exposure                                    # n frozen at 0
    adapted = np.linalg.solve(np.array([[1.0, -1.0], [loop_gain, 1.0]]), np.array([-exposure, 0.0]))  # unknowns (a, n)
    withdrawal = adapted[1]                              # x = 0, n held at its adapted value: a = n
    return {
        "acute": acute, "acute, derived": -exposure,
        "adapted": float(adapted[0]), "adapted, derived": -exposure / (1.0 + loop_gain),
        "withdrawal": float(withdrawal), "withdrawal, derived": loop_gain * exposure / (1.0 + loop_gain),
    }


def main() -> None:
    for stimulus in (0.2, 0.5, 2.0, 4.0):
        values = moderator_model(stimulus)
        print(f"moderator model, S = {stimulus}:")
        for name, value in values.items():
            print(f"    {name:28s} {value:.6f}")
        for plateau in ("acute", "adapted", "withdrawal"):
            relative = abs(values[f"{plateau}, integrated"] / values[f"{plateau}, derived"] - 1.0)
            print(f"    {plateau}: relative difference {relative:.2e}")
            assert relative < 0.02, (stimulus, plateau, relative)
        assert abs(values["after washout, integrated"] / values["baseline"] - 1.0) < 1e-3
    for loop_gain in (0.25, 0.81, 1.0, 4.0):
        values = linear_loop(loop_gain, exposure=1.0)
        print(f"linear loop, kappa = {loop_gain}: " + ", ".join(f"{name} {value:+.4f}" for name, value in values.items()))
        for plateau in ("acute", "adapted", "withdrawal"):
            assert abs(values[plateau] - values[f"{plateau}, derived"]) < 1e-12
    print("all checks passed")


if __name__ == "__main__":
    main()
