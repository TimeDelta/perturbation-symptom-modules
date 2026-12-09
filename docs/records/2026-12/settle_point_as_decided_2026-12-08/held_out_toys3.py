"""Third toy for held_out.md (Opus, 8 December 2026): labels with a reporting path unrelated to the physiology, and a
settle point displaced along that path. Mathematics only; synthetic. Run: python3 held_out_toys3.py"""
from __future__ import annotations

import numpy as np

import held_out_toys as T


def toy_G_additive(worlds=T.WORLDS, gamma=0.5):
    for kappa in (0.0, 0.05, 0.1, 0.2, 0.4):
        rows = []
        for w in range(worlds):
            world = T.make_world(1000 + w)
            Xt = T.truth_default(world)
            rho = np.random.default_rng(3000 + w).normal(0, 1, (T.N_PERT, 1))
            st = T.member_signs(Xt, world)
            Zt = T.module_values(Xt, world, st)
            q90 = np.quantile(np.abs(Zt), 0.9, axis=0)
            beta = np.log(0.05 / 0.95)
            act = 1 / (1 + np.exp(-((-beta / q90) * Zt + beta)))
            report_path = gamma / (1 + np.exp(-(2 * rho - 1)))  # labelled more often when rho is high, whatever x*
            prob = 1 - (1 - T.LEAK) * (1 - T.LINK * act) * (1 - report_path)
            Y = np.random.default_rng(5000 + w).random(prob.shape) < prob
            shift = np.zeros(T.N_NODES)
            for m, s in zip(world["modules"], st):
                shift[m] = s  # one fixed pattern over the read nodes, in each member's sign
            Xm = Xt + kappa * rho * shift  # the settle point displaced along rho, the same pattern for every perturbation
            Zo, co, _ = T.fit(Xt, Y, world)
            Zm, cm, _ = T.fit(Xm, Y, world)
            so, sm = T.score(Zo, co, Y, prob, world), T.score(Zm, cm, Y, prob, world)
            rows.append((so[0], sm[0], so[1], sm[1], T.rel_err(Xm, Xt, world["held"])))
        T.report(f"G' reporting path; settle point x* + {kappa} rho (pattern on read nodes)", rows)


if __name__ == "__main__":
    toy_G_additive()
