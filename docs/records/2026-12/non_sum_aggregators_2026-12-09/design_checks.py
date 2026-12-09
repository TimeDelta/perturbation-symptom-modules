"""Design checks Z1 to Z12 for design.md (Opus 5.5, 9 December 2026).

Not research: every number is a test value, not physiology, except where a line says it reads the repository's own
constants (Z2c reads mechanistic_pathway_learning/graph/membrane_potential.py through its functions). State units are
the decided fractional deviation from rest (y = -1 is complete loss). The per-edge map is 9.81 (2)'s
f_e(x) = e x / (1 + (1 - e) x) (OD:201). An edge's message is m = w f_e(x); W = w e is its slope at rest and
s = 1 - e its curvature share, so m = W x / (1 + s x).
Fresh code: imports no sibling script. Run: python -I design_checks.py  (Z2c needs the worktree path below).
"""
import sys

import numpy as np
from scipy.optimize import brentq

rng = np.random.default_rng(20261209)
WORKTREE = "/home/user/perturbation-symptom-modules/.claude/worktrees/record-answers-1208"


def hdr(t):
    print("\n== " + t)


def f(x, e):
    return e * x / (1 + (1 - e) * x)


# ---------------------------------------------------------------------------------------------------------------
hdr("Z1 plasma binding: the free fraction is a shared-denominator node whose shares are the registered sequesters weight")
# Free compound C_f = C_t / (1 + sum_c P_c / K_c), total C_t held. Resting b_c = P_c0/K_c, B = sum b_c, fu = 1/(1+B).
# Registered weight of a sequesters edge: "(1 - fu) times the carrier's share of the binding" (PR:3300-3301).
worst = 0.0
for _ in range(2000):
    n = rng.integers(1, 4)
    b = rng.uniform(0.05, 20, n)
    B = b.sum()
    fu = 1 / (1 + B)
    share = b / B
    s = (1 - fu) * share                      # the registered weight's magnitude
    x = rng.uniform(-1, 3, n)                 # fractional change of each carrier
    exact = (1 + B) / (1 + (b * (1 + x)).sum()) - 1
    r1 = 1 / (1 + (s * x).sum()) - 1         # R1 / inhibitory-factor form with shares s and nothing else
    worst = max(worst, abs(exact - r1))
print(f"largest |exact - R1 with s = (1 - fu) x share| over 2000 cases: {worst:.1e}")
b = np.array([9.0]); B = 9.0; fu = 0.1; s = (1 - fu) * 1.0
print(f"fu = 0.1, carrier halved: exact free change {(1 + B) / (1 + b[0] * 0.5) - 1:+.4f}; "
      f"R1 {1 / (1 - s * 0.5) - 1:+.4f}; decided linear edge (-s x) {-s * -0.5:+.4f}")

# ---------------------------------------------------------------------------------------------------------------
hdr("Z2 membrane potential: R2 with the pool routes, the cross term, the shunt, and the build's per-pore shares")
g = np.array([1.0, 0.3, 0.1, 0.05])           # conductances (test values) of the edges: channels k = 0..3
ion = np.array([0, 1, 2, 0])                  # ion of each channel: 0 = A, 1 = B, 2 = C (channel 3 is a second A pore)
E = np.array([-90.0, 50.0, -70.0])            # reversal potential of each ion (mV), test values
gleak = np.array([0.4, 0.1, 0.2])             # each ion's conductance outside the graph (never moves), test values
gt = g.sum() + gleak.sum()
V0 = ((g * E[ion]).sum() + (gleak * E).sum()) / gt
s = g / gt
W = s * (E[ion] - V0)
S_ion = np.array([s[ion == i].sum() + gleak[i] / gt for i in range(3)])   # the ion's whole share, edges and leak


def v_exact(x, dE):
    gg = g * (1 + x)
    return ((gg * (E[ion] + dE[ion])).sum() + (gleak * (E + dE)).sum()) / (gg.sum() + gleak.sum()) - V0


def v_r2(x, m_pool, cross):
    D = 1 + (s * x).sum()
    num = (W * x).sum() + m_pool.sum()
    if cross:
        num += (s * x * (m_pool[ion] / S_ion[ion])).sum()
    return num / D


w1 = w2 = w3 = 0.0
for _ in range(5000):
    x = rng.uniform(-1, 2, 4)
    dE = rng.uniform(-10, 10, 3)
    m_pool = S_ion * dE                        # a pool route's message: the ion's total share times its change of E
    ex = v_exact(x, dE)
    w1 = max(w1, abs(ex - v_r2(x, m_pool, True)))
    w2 = max(w2, abs(ex - v_r2(x, m_pool, False)))
    w3 = max(w3, abs(ex - ((W * x).sum() + m_pool.sum())))
print(f"largest error, 5000 random cases: R2 with cross term {w1:.1e} mV; R2 without it {w2:.2f} mV; "
      f"decided linear row {w3:.2f} mV")
# the shunt: a channel near its own reversal potential barely moves V but divides every other input
g2 = np.array([1.0, 0.5])                    # channel 0 = the input to be shunted, channel 1 = a 'GABA' channel
E2 = np.array([0.0, -60.0])
gL, EL = 1.0, -60.0                            # leak outside the graph, at -60 mV
gt2 = g2.sum() + gL
V02 = ((g2 * E2).sum() + gL * EL) / gt2


def v2(x):
    gg = g2 * (1 + x)
    return ((gg * E2).sum() + gL * EL) / (gg.sum() + gL) - V02


s2 = g2 / gt2
W2 = s2 * (E2 - V02)
for xg in (0.0, 1.0, 3.0):
    ex = v2(np.array([1.0, xg]))
    r2 = (W2 * np.array([1.0, xg])).sum() / (1 + (s2 * np.array([1.0, xg])).sum())
    lin = (W2 * np.array([1.0, xg])).sum()
    print(f"input channel doubled, 'GABA' conductance x = {xg:+.0f}: exact {ex:+.3f} mV, R2 {r2:+.3f}, decided sum {lin:+.3f}")
# Z2c: the build's per-pore shares
sys.path.insert(0, WORKTREE)
try:
    from mechanistic_pathway_learning.graph import membrane_potential as mp
    gtot = mp.total_resting_conductance_microsiemens_per_square_centimetre()
    sK = mp.single_ion_pore_conductance_microsiemens_per_square_centimetre("K+") / gtot
    sNa = mp.single_ion_pore_conductance_microsiemens_per_square_centimetre("Na+") / gtot
    wK = mp.pore_conductance_weight_millivolts("K+", mp.single_ion_pore_conductance_microsiemens_per_square_centimetre("K+"))
    dK = abs(mp.pore_driving_force_millivolts("K+"))
    print(f"Z2c the build (membrane_potential.py): g_total {gtot:.1f}; each K+ pore s = {sK:.3f}, each Na+ pore s = {sNa:.3f}; "
          f"s recovered from a K+ pore's held weight as weight / |E_K - V_rest| = {wK:.4f} / {dK:.4f} = {wK / dK:.3f}")
    for k in (1, 2, 3):
        print(f"   {k} K+ pore edge(s) fully blocked: R2 denominator 1 - {k} x {sK:.3f} = {1 - k * sK:+.3f}")
except Exception as exc:  # the check reads the repository; report rather than fail
    print("Z2c could not import membrane_potential.py:", exc)

# ---------------------------------------------------------------------------------------------------------------
hdr("Z3 reversible reaction: net flux as two routes with signed shares (P2), shares recovered from the weights")
worst = 0.0
for _ in range(2000):
    rho = rng.uniform(0.05, 0.95)              # resting reverse/forward flux ratio
    eS, eP = rng.uniform(0.1, 1, 2)
    xE, xS, xP = rng.uniform(-1, 2, 3)
    # exact: v = E (kf S/(KS+S) - kr P/(KP+P)), normalised; forward share 1/(1-rho), reverse -rho/(1-rho)
    fwd = (1 + f(xS, eS))
    rev = (1 + f(xP, eP))
    exact = (1 + xE) * (fwd - rho * rev) / (1 - rho) - 1
    WS, WP = eS / (1 - rho), -rho * eP / (1 - rho)          # the decided linear weights of substrate_of, product_opposes
    pif, pir = WS / eS, WP / eP                                # recovered route shares, W / e
    p2 = (1 + xE) * (pif * fwd + pir * rev) - 1
    worst = max(worst, abs(exact - p2))
print(f"largest |exact - P2 with shares W/e| over 2000 cases: {worst:.1e}")
rho, eS, eP = 0.5, 0.5, 0.5
y = (1 + 0) * ((1 + f(-0.5, eS)) - rho * (1 + f(1.0, eP))) / (1 - rho) - 1
print(f"rho 0.5, substrate -50%, product +100%: net flux change {y:+.4f} (below the floor of -1: the net flux reverses)")

# ---------------------------------------------------------------------------------------------------------------
hdr("Z4 a pool's balance: the decided sum is exact with a first-order sink outside the graph; R3 only at lambda = 0")
# Pool M: production p (input), one graph consumer c with enzyme yE and substrate map f_e(yM), and a first-order sink
# outside the graph of resting share lam (its flux is lam (1 + yM)). Balance: 1 + yp = (1 - lam)(1 + yc) + lam (1 + yM).
for lam, e, yp, yE in [(0.3, 0.5, 0.2, 0.0), (0.3, 0.5, 0.0, -0.3), (0.1, 0.2, -0.5, 0.4), (0.5, 0.9, 1.0, -1.0)]:
    def bal(yM):
        yc = (1 + yE) * (1 + f(yM, e)) - 1
        return (1 - lam) * (1 + yc) + lam * (1 + yM) - (1 + yp)
    yM_exact = brentq(bal, -1 + 1e-12, 1e6)
    # decided additive pool: yM = a yp - d yc, with a = 1/lam, d = (1 - lam)/lam; iterate the joint round
    a, d = 1 / lam, (1 - lam) / lam
    yM = 0.0
    for _ in range(20000):
        yc = (1 + yE) * (1 + f(yM, e)) - 1
        new = a * yp - d * yc
        yM = 0.5 * yM + 0.5 * new          # damped only to reach the fixed point; damping never moves it
    yc_at = (1 + yE) * (1 + f(yM_exact, e)) - 1
    resid = abs(a * yp - d * yc_at - yM_exact)
    yMc = 0.0
    for _ in range(20000):
        yc = (1 + yE) * (1 + f(yMc, e)) - 1
        yMc = max(-1.0, 0.5 * yMc + 0.5 * (a * yp - d * yc))   # the same iteration with 37f (2)'s floor as a clip
    # the same balance updated in log coordinates (R3 with the sink): z <- z + log(1 + yp) - log(consumption + sink)
    z = 0.0
    for _ in range(2000):
        yMz = np.expm1(z)
        yc = (1 + yE) * (1 + f(yMz, e)) - 1
        z = z + np.log1p(yp) - np.log((1 - lam) * (1 + yc) + lam * (1 + yMz))
    loop = -d * (1 + yE) * e / (1 + (1 - e) * yM_exact) ** 2
    print(f"lam {lam}, e {e}, yp {yp:+.1f}, yE {yE:+.1f}: exact balance yM {yM_exact:+.6f}; the sum's residual there "
          f"{resid:.1e}; the sum iterated from rest (damped 0.5) {yM:+.6f}; with the floor as a clip, last iterate "
          f"{yMc:+.6f}; the sum's loop slope at the root {loop:+.2f}; log-coordinate update {np.expm1(z):+.6f}")
# lam = 0: the sum's weights are infinite; the log-integrator R3 with a joint round of pool and consumer
for e, yp, yE in [(0.5, 0.2, 0.0), (0.3, -0.5, 0.0), (0.8, 0.0, -0.5)]:
    z, yc = 0.0, 0.0
    hist = []
    for it in range(400):
        yM = np.expm1(z)
        z_new = z + np.log1p(yp) - np.log1p(yc)
        yc_new = (1 + yE) * (1 + f(yM, e)) - 1
        z, yc = z_new, yc_new
        hist.append(abs(yc - yp))
    yM = np.expm1(z)
    exact = brentq(lambda t: (1 + yE) * (1 + f(t, e)) - (1 + yp), -1 + 1e-12, 1e9)
    # continuous-time Jacobian at the fixed point: d/dt [z, yc] = [log(1+yp) - log(1+yc), F_c(z) - yc]
    eps = e / (1 + (1 - e) * exact)          # log-elasticity of the consumer to the pool (M1)
    J = np.array([[0.0, -1 / (1 + yp)], [(1 + yp) * eps, -1.0]])
    Jr = np.array([[1.0, -1 / (1 + yp)], [(1 + yp) * eps, 0.0]])     # the undamped round's Jacobian
    print(f"lam 0, e {e}, yp {yp:+.1f}, yE {yE:+.1f}: R3 joint round yM {yM:+.6f} (exact {exact:+.6f}), consumer flux "
          f"{yc:+.6f} = production {yp:+.1f}; continuous-time eigenvalues {np.round(np.linalg.eigvals(J), 4)}; "
          f"round eigenvalue moduli {np.round(np.abs(np.linalg.eigvals(Jr)), 4)}")
# saturation on a flux edge into the pool breaks the balance (the accepted 'no saturation at integrator nodes')
e, yp, yE, es = 0.5, 0.6, 0.0, 0.5
z, yc = 0.0, 0.0
for it in range(2000):
    z = z + np.log1p(f(yp, es)) - np.log1p(f(yc, es))   # a Michaelis-Menten map on both flux edges into the pool
    yc = (1 + yE) * (1 + f(np.expm1(z), e)) - 1
print(f"MM maps (e = 0.5) on the flux edges into a lam = 0 pool: consumer flux settles at {yc:+.4f} with production "
      f"{yp:+.1f} -> balance still holds ({abs(yc - yp):.1e}) because the same map sits on both sides;")
z, yc = 0.0, 0.0
for it in range(2000):
    z = z + np.log1p(f(yp, es)) - np.log1p(yc)           # map on the production edge only
    yc = (1 + yE) * (1 + f(np.expm1(z), e)) - 1
print(f"   map on the production edge only: consumer flux {yc:+.4f} against production {yp:+.1f} (balance broken)")

# ---------------------------------------------------------------------------------------------------------------
hdr("Z5 case 9: the cyclase's conditional stimulation as a factor on the stimulatory group, against option C's sum")
for mGs, mbg in [(0.1, 0.1), (0.5, 0.5), (-1.0, 0.8), (-0.5, 1.0)]:
    prod = (1 + mGs) * (1 + mbg) - 1
    print(f"Gs group {mGs:+.1f}, G beta gamma {mbg:+.1f}: product {prod:+.3f}; plain positive edges (option C) {mGs + mbg:+.3f}")

# ---------------------------------------------------------------------------------------------------------------
hdr("Z6 receptor activation node: occupancy x expression, with a blocker as a factor or as a competitor")
th0, thc = 0.5, 0.9                        # agonist resting occupancy; blocker occupancy alone (affinity ratio 9)
a_c = thc / (1 - thc)
r1 = 1 / (1 + (1 - th0) * a_c) - 1          # agonist occupancy change under competition at one site (math 2.3)
print(f"blocker at occupancy {thc}: as a factor on the receptor (non-competitive reading) {-thc:+.3f}; as a competitor "
      f"at the agonist's site (R1) {r1:+.3f}; the decided sum of inputs {-thc:+.3f}")
for x_member, x_lig in [(-0.5, 0.0), (0.0, -1.0), (-0.5, 1.0)]:
    occ = f(x_lig, 1 - th0)
    print(f"expression {x_member:+.1f}, ligand {x_lig:+.1f}: product {(1 + x_member) * (1 + occ) - 1:+.3f}; "
          f"decided sum {x_member + occ:+.3f}")

# ---------------------------------------------------------------------------------------------------------------
hdr("Z7 an all-members complex: minimum or product of member availabilities, against the decided share sum")
for ms in [(-0.5, -0.5), (-1.0, 0.0), (-0.5, 0.0), (0.5, -0.2), (1.0, 1.0)]:
    m = np.array(ms)
    print(f"members {ms}: minimum {np.min(1 + m) - 1:+.3f}; product {np.prod(1 + m) - 1:+.3f}; "
          f"equal-share sum {m.mean():+.3f}")

# ---------------------------------------------------------------------------------------------------------------
hdr("Z8 the rule end to end on a typed toy: gene -> protein -> reaction <- substrate pool, product pool")
# Nodes: gene G, protein P (encodes; activity group: activator A), reaction R (catalyst P; substrate S, e_S; modifier
# inhibitor I), substrate pool S (production pS, consumer R, sink lam_S), product pool Q (producer R, sink only).
eS, lamS, lamQ = 0.5, 0.3, 1.0


def rule_round(st, u_gene, yA, yI, pS):
    G, P, R, S, Q = st
    G_new = (1 + u_gene) * 1.0 - 1                           # seed as a factor; no transcription inputs in the toy
    P_new = (1 + G) * (1 + 0.5 * f(yA, 0.6)) - 1             # amount x activity group (activator, share 0.5)
    R_new = (1 + P) * (1 + f(S, eS)) * (1 + (-0.4 / 0.6) * f(yI, 0.6)) - 1   # catalyst x substrate x inhibitor factor
    S_new = (pS - (1 - lamS) * R) / lamS                     # the decided additive pool, weights 1/lam (Z4)
    Q_new = R / lamQ                                         # product pool with its own sink only
    return np.array([G_new, P_new, R_new, S_new, Q_new])


def sum_round(st, u_gene, yA, yI, pS):
    G, P, R, S, Q = st
    G_new = u_gene
    P_new = G + 0.5 * f(yA, 0.6)
    R_new = P + f(S, eS) + (-0.4 / 0.6) * f(yI, 0.6)          # the decided sum of the same edge maps
    S_new = (pS - (1 - lamS) * R) / lamS
    Q_new = R / lamQ
    return np.array([G_new, P_new, R_new, S_new, Q_new])


def settle(rnd, *args):
    st = np.zeros(5)
    for _ in range(20000):
        st = 0.7 * st + 0.3 * rnd(st, *args)
    res = np.abs(rnd(st, *args) - st).max()
    return st, res


for label, args in [("gene knocked out", (-1.0, 0.0, 0.0, 0.0)), ("gene -50%, activator +100%", (-0.5, 1.0, 0.0, 0.0)),
                    ("inhibitor +100%, supply +20%", (0.0, 0.0, 1.0, 0.2))]:
    a, ra = settle(rule_round, *args)
    b, rb = settle(sum_round, *args)
    print(f"{label}: rule (G, P, R, S, Q) = {np.round(a, 4)} (residual {ra:.0e}); decided sum {np.round(b, 4)} (residual {rb:.0e})")

# ---------------------------------------------------------------------------------------------------------------
hdr("Z9 the seed as a factor needs absolute occupancy: 37k's renormalisation to 1 makes every single-target blocker complete")
for theta in (0.09, 0.5, 0.91):
    print(f"single-target blocker at occupancy {theta}: factor with absolute occupancy {-theta:+.2f}; "
          f"factor with the share renormalised to 1 per compound {-1.0:+.2f}")

# ---------------------------------------------------------------------------------------------------------------
hdr("Z10 headroom per node mapped onto edges (M14 restated): one saturable in-edge takes e = H/(1+H)")
for H in (0.5, 2.0, 9.0):
    e = H / (1 + H)
    print(f"H = {H}: e = {e:.4f}, edge ceiling e/(1-e) = {e / (1 - e):.4f}")
e1, e2 = 0.5, 0.75
print(f"two saturable factors e = ({e1}, {e2}): node ceiling {1 / ((1 - e1) * (1 - e2)) - 1:.2f}; "
      f"any (e1, e2) with (1-e1)(1-e2) = {(1 - e1) * (1 - e2):.3f} gives the same headroom, e.g. (0.75, 0.5) or (0.875, 0.0)")

# ---------------------------------------------------------------------------------------------------------------
hdr("Z11 a gene's seed as a factor on its transcription group")
for u, msum in [(-1.0, 0.3), (-0.5, 0.3), (0.5, -0.2)]:
    print(f"seed {u:+.1f}, transcription inputs {msum:+.1f}: factor seed {(1 + u) * (1 + msum) - 1:+.3f}; additive seed {u + msum:+.3f}")

# ---------------------------------------------------------------------------------------------------------------
hdr("Z12 minimum of availabilities is 1-Lipschitz and keeps the floor; its gradient picks one member")
m = np.array([-0.3, -0.31, 0.2])
h = 1e-6
grad = [(np.min(1 + m + h * np.eye(3)[i]) - np.min(1 + m - h * np.eye(3)[i])) / (2 * h) for i in range(3)]
print(f"members {m}: d min / d m = {np.round(grad, 3)} (only the limiting member gets a gradient)")
tau = 0.05
sm = -tau * np.log(np.exp(-(1 + m) / tau).sum())
gs = np.exp(-(1 + m) / tau) / np.exp(-(1 + m) / tau).sum()
print(f"soft minimum (tau {tau}): {sm - 0:+.4f} against minimum {np.min(1 + m):+.4f}; gradient {np.round(gs, 3)}; "
      f"its value sits below the minimum by up to tau log k = {tau * np.log(3):.4f}")
print("\nall checks ran")
