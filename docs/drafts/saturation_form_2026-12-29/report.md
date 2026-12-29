# The functional form of the saturation inside the fixed-point loop: a recommendation

Class: draft. Written 29 December 2026.


Pass run on Fable 5.2, 29 December 2026 (UTC). **Recommendation only.** No project file was read, edited or committed; no
measurement was taken on any graph build, so nothing here is evidence about the current graph. Every numerical statement
is a derivation checked by `/tmp/claude-0/s/913315976081/scratchpad/saturation_form/verify.py` (output in
`verify_output.txt` beside it). Sources were read through the PubMed connector as **abstracts only**; each quotation
below is from the abstract of the record named. Statements marked **[judgement]** are mine and rest on no source.

Notation. A node's absolute activity is a = a0(1+h); h is the registered state (fractional deviation, floor −1).
For one step, u is the fractional deviation of its input and y that of its output; r = 1+u ≥ 0 is the input as a ratio
to rest. H is the node's headroom (ceiling of y), H = ∞ meaning no ceiling.

## 0. The answer in brief

1. **Michaelis–Menten, Langmuir, the logistic, the Boltzmann function, the "reciprocal/harmonic" form and softsign are
   not six candidates. They are one function in different coordinates** (derivations D1, D5, D8). The useful question
   is therefore not "which squashing function" but "in which coordinate, pinned at which points".
2. Written in this model's own state variable, a hyperbolic (Michaelis–Menten) step is
   **y = H·u / (H + 1 + u)**. It gives −1 at u = −1 exactly, 0 at rest, H at saturation, and y = u when H = ∞. It has **no
   parameter other than the headroom that is already being sourced**, and it is the only Möbius (first-order rational)
   function through those three points (D1).
3. The recommendation is that one family, chosen by type: the rest-normalised Hill–Langmuir family
   **1 + y = (1+H)·rⁿ / (H + rⁿ)**, with n = 1 unless a Hill coefficient is sourced for that step, H = ∞ where the
   quantity is sourced as unbounded (which gives mass action for n = 1 and the power law for n ≠ 1), and the mirrored
   member for inhibition. **The reason is physiological**: it is the rate or occupancy law of the node types named,
   rewritten in deviation coordinates, and it adds no learned parameter.
4. **No saturation function, this one included, can do what the 0.9 clamp did** (hold every eigenvalue of the Jacobian
   inside the unit circle). Saturation buys boundedness; it does not buy convergence of `h <- F(h)` (D10–D13, with a
   worked counter-example). Settling without the clamp needs, in addition, (a) a damped or quasi-Newton iteration, which
   changes no fixed point and so costs no physiology, and (b) a structural check on the no-ceiling nodes. This is the
   point most likely to be unwelcome, so it is derived in full in section 3.
5. The form requires its argument to satisfy u ≥ −1. That is automatic when a node's inputs are combined as a product
   of ratios (which is also what a rate law does) and is **not** automatic for a signed sum of deviations. I could not
   settle which the registered aggregation is (section 5, item 1); the recommendation is conditional on it.

## 1. Derivations

**D1. Michaelis–Menten in deviation coordinates.** Let v = Vmax·s/(K+s), rest s0, v0 = Vmax·s0/(K+s0), and
θ = s0/(K+s0) = v0/Vmax the saturation at rest. With s = s0(1+u):

  v/v0 = (1+u)(K+s0) / (K + s0(1+u)) = (1+u) / (1 + θu),  so  y = v/v0 − 1 = (1−θ)u / (1+θu).

The ceiling is y(u→∞) = (1−θ)/θ ≡ H, so θ = 1/(1+H), and substituting,

  **y = H·u / (H + 1 + u)**,  **H = Vmax/v0 − 1 = K/s0**.

Checks: y(−1) = −H/H = −1 (floor, exact, for every H). y(0) = 0 (rest is preserved). y(∞) = H. H→∞: y → u (first-order
mass action, no ceiling, floor still −1 because u ≥ −1). Slope dy/du = H(H+1)/(H+1+u)², which is H/(H+1) = 1−θ at rest
(the textbook elasticity of a Michaelis–Menten step), (H+1)/H at the floor, and decays as u⁻². Uniqueness: a Möbius
map is fixed by three point conditions, here (−1→−1, 0→0, ∞→H), so there is nothing left to choose or fit.

**D2. Hill.** v = Vmax·sⁿ/(Kⁿ+sⁿ), θ = s0ⁿ/(Kⁿ+s0ⁿ), H = (1−θ)/θ = (K/s0)ⁿ:

  **1 + y = (1+H)·(1+u)ⁿ / (H + (1+u)ⁿ)**.

Floor −1 at u = −1 for n > 0; ceiling H; rest slope n·H/(H+1); H→∞ gives 1+y = (1+u)ⁿ, **the power law**. So the
S-system/GMA power law is the no-ceiling limit of Hill, and mass action is the no-ceiling limit of Michaelis–Menten.
At the floor the slope is 0 for n > 1, finite for n = 1 and infinite for n < 1.

**D3. Inhibition.** v = Vmax/(1 + (i/Ki)ⁿ), ρ = (i0/Ki)ⁿ the resting inhibitor occupancy ratio:

  **1 + y = (1+ρ) / (1 + ρ·(1+u)ⁿ)**.

y(−1) = ρ (complete removal of the inhibitor raises activity by at most ρ), y(∞) = −1. So **release from inhibition
always has a ceiling, ρ**, whatever the node's own headroom; a power law with a negative exponent, r⁻ⁿ, is singular at
the inhibitor's floor and must not be used for an inhibitory edge.

**D4. Closure under composition.** For n = 1, g_H2(g_H1(u)) = g_H(u) with **H = H1·H2/(H1+H2+1)** (Möbius maps form a
group; both sides fix −1 and 0, and the ceiling is g_H2(H1)). A chain of hyperbolic steps is one hyperbolic step with a
smaller headroom. This is the algebra behind receptor reserve in the operational model of agonism (source S4).

**D5. The same function is a logistic.** With w = ln(1+u): 1 + y = (1+H)·eʷ/(H+eʷ) = (1+H)·σ(w − ln H), σ the
logistic. So Michaelis–Menten in concentration is the logistic (equivalently Boltzmann) in log-concentration, and Hill
is the logistic with slope n. The log-log slope (the elasticity) is

  d ln(1+y)/d ln(1+u) = n·H / (H + (1+u)ⁿ),  in (0, n], equal to n only at the floor.

For n = 1 every ceilinged step is therefore **non-expansive in log coordinates**, strictly contracting off the floor.

**D6. Saturating exponential pinned the same way.** Requiring floor −1 at u = −1, y(0) = 0 and ceiling H in
1+y = (1+H)(1−e^(−k(1+u))) forces k = ln((1+H)/H):  **1 + y = (1+H)·(1 − (H/(1+H))^(1+u))**. Also parameter-free given
H; rest slope H·ln(1+1/H) (0.69 at H = 1, against 0.5 for D1); H→∞ gives y = u; the gradient decays exponentially in u.

**D7. Forms that break the floor.** The "reciprocal/harmonic" form 1/y = 1/u + 1/H, i.e. y = H·u/(H+u), is D1 without
the +1: it has unit slope at rest, a pole at u = −H, and at u = −1 gives −H/(H−1) (−1.5 for H = 3), below the floor.
Linlog, 1+y = 1 + ε·ln(1+u), tends to −∞ at u = −1 and is unbounded above. Any odd sigmoid of an additive argument
(tanh, erf, arctan, softsign) reaches its floor only at u → −∞, so an input of exactly −1 (substrate absent) leaves
activity above zero (tanh(−1) = −0.76): it cannot say "no substrate, no flux".

**D8. Boltzmann gating is the same family in exp(V/k).** P = 1/(1+e^(−(V−V½)/k)), rest V0, Δ = V − V0,
H = e^((V½−V0)/k):  P/P0 = (1+H)/(1+H·e^(−Δ/k)) = (1+H)·R/(H+R) with R = e^(Δ/k). So a voltage-gated step is D1 with
r replaced by e^(Δ/k); it needs voltage as an absolute difference in mV, not as a fractional deviation.

**D9. Gradient through a chain.** For D1 the slope at input u is H(H+1)/(H+1+u)² > 0 for every finite u, including
at the floor. In a chain, step k+1 receives at most H_k, so its slope is at least **H(H+1)/(H+1+H_k)²**, a bound set
by headrooms alone: only the first step, which sees the unbounded perturbation, can have a small slope, and that one
decays as u⁻², not exponentially. Ten steps of H = 2 (verify.py): the end-to-end derivative at first input u0 = 50 is
6.9e−6 for D1, 2.1e−11 for D6, and underflows to 0 for H·tanh(u/H); at rest it is 0.017 for D1 (the product of ten
elasticities of 2/3), which is not a defect of the form: ten half-saturated steps in series do attenuate.

## 2. The candidate space, compared on this problem's terms

"Params" counts what is needed **beyond the headroom H**, per what, and whether it can be sourced. "Phys./Num." says
which kind of reason would be the reason for choosing it.

| # | Candidate | What it is | Floor at u = −1 | Ceiling / no ceiling | Asymmetry | Gradient | Params beyond H | Is it what physiology uses? | Reason |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **Michaelis–Menten / Langmuir / hyperbola** (D1) | y = Hu/(H+1+u) | exact, slope (H+1)/H | H; H = ∞ gives y = u | built in | u⁻² decay; bounded below inside a chain (D9) | **none**. H = K/s0 = Vmax/v0 − 1, sourceable | yes: single-site binding, carrier transport, irreversible enzyme step, receptor occupancy | Phys. |
| 2 | **Hill / Hill–Langmuir** (D2) | (1+H)rⁿ/(H+rⁿ) − 1 | exact; slope 0 there if n > 1 | H; H = ∞ gives power law | built in | r^(−n−1) decay | **n per step**, sourceable only where a Hill coefficient was measured | yes as a description of cooperative binding and gating; see S6 on what n means | Phys. where n is sourced; otherwise n is a free parameter |
| 3 | Logistic / Boltzmann in log input | same function as 1–2 (D5) | — | — | — | — | — | same | not a separate candidate |
| 4 | Boltzmann in voltage (D8) | (1+H)R/(H+R), R = e^(Δ/k) | reached only as Δ → −∞ | H = e^((V½−V0)/k) | built in | exponential in Δ | V½ and slope factor k per channel, sourceable (electrophysiology) | yes, for voltage gating | Phys., only if a voltage node exists |
| 5 | Saturating exponential (D6) | (1+H)(1−(H/(1+H))^r) − 1 | exact | H; H = ∞ gives y = u | built in | exponential decay | none | only for "at least one event" processes (Poisson hit, cumulative first-order approach); not an equilibrium binding law **[judgement]** | Phys. for few types; otherwise Num. |
| 6 | Reciprocal / harmonic (D7) | Hu/(H+u) | **broken** (below −1) | H | none | u⁻² | none | it is #1 with the rest point misplaced | reject |
| 7 | tanh, erf, arctan, softsign, algebraic sigmoids | odd sigmoids of an additive argument | only at −∞; u = −1 gives y > −1 | needs a ceiling; no-ceiling case impossible without switching form | none unless made piecewise | tanh, erf: exponential decay; softsign: u⁻² | a scale per side; unit rest slope is an assumption, not sourced | no. erf is the law of a population with normally distributed thresholds, with an unsourced spread **[judgement]** | Num. |
| 8 | Logistic of an additive argument | σ(βu + c) rescaled | only at −∞ | needs a ceiling | via c | exponential | β per node, not sourceable | no (it is physiological only in log input, #3) | Num. |
| 9 | Softplus, ELU and relatives | smooth rectifier | approached at −∞, not at u = −1 | no ceiling only | built in | 1 above, exponential below | sharpness β, not sourceable | no for chemistry. A noise-smoothed neuronal threshold has this shape, with β set by noise **[judgement, unsourced]** | Num. |
| 10 | Piecewise with soft corners (smooth clip, smoothstep) | linear core, rounded ends | exact if built so | either | built in | zero wherever truly flat | corner width, not sourceable | no | Num. |
| 11 | Higher Padé / general rational | ratio of polynomials | by constraint | by constraint | free | algebraic | several per node | integer-n Hill and substrate inhibition are instances; the general case is curve fitting | Num., and against the parameter ruling |
| 12 | Substrate inhibition (Haldane) | Vs/(K+s+s²/Ki) | exact | bounded, **non-monotone** | — | changes sign | Ki per enzyme, sourced for few | yes for specific enzymes | Phys., case by case; breaks monotonicity (D11) |
| 13 | MWC / Adair | mechanistic cooperativity | exact | bounded | built in | algebraic | L, c, n per protein; sourced for very few | yes, where measured | Phys., only where its constants are sourced; #2 is its usual stand-in |
| 14 | Goldbeter–Koshland | steady state of a modification cycle | exact | bounded (fraction modified) | built in | can be switch-like | two Michaelis constants and two capacities per cycle | yes for kinase/phosphatase cycles **[judgement, source not read]** | Phys., but four unsourced constants per cycle |
| 15 | **Convenience kinetics / modular rate laws** | #1–2 generalised to any stoichiometry, reversibility and regulation (S1, S2) | exact per substrate | bounded per enzyme | built in | algebraic | one saturation value per (reaction, reactant); an equilibrium constant if reversible | yes: this is the reaction-network form of #1 | Phys. |
| 16 | Power law (S-system, GMA) | 1+y = Π r_jᵍʲ | exact for g > 0; singular for g < 0 (D3) | **no ceiling only** | built in | never vanishes | kinetic order g per edge; equals stoichiometric order for mass action (a rule), equals 1−θ locally otherwise | it is the H = ∞ limit of #2 (D2); exact for elementary mass action | Phys. for the unbounded nodes; an approximation elsewhere |
| 17 | Linlog | 1+y = 1 + Σ ε_j ln r_j | **broken** (−∞) | unbounded, logarithmic | — | 1/r | elasticities at rest | a local approximation; S3 states its range | reject as a global form |
| 18 | Linear / mass action | y = u | exact | no ceiling only | — | 1 | none | first-order regime; it is #1 at H = ∞ | Phys. for unbounded nodes |
| 19 | Hard clip | min(max(u, −1), H) | exact | either | built in | zero when saturated | none | no | already rejected |
| 20 | Divisive normalisation / Naka–Rushton | response divided by pooled activity | exact | bounded | built in | algebraic | pool membership and a semi-saturation constant | for neuronal populations (S9); algebraically #1–2 with the denominator shared across a pool | Phys., for neuronal nodes only; not settled here |

What the table shows:

- **Rows 6, 17 and 19 do not belong.** Row 6 and row 17 violate the registered floor; row 19 was rejected already.
- **Rows 7–11 are shape choices with no mechanism behind them for these node types.** Each needs at least one
  constant (a scale, a sharpness, a corner width) that no measurement gives, and each either cannot represent "no
  ceiling" or cannot represent "floor exactly at zero activity". Choosing any of them would be a numerical choice and
  would need the justification the standing rule asks for; I can find none that row 1 does not already supply.
- **Rows 1, 2, 3, 4, 15, 16, 18 and 20 are one family.** Row 1 is the base case; row 2 adds a sourced exponent; rows
  16 and 18 are its no-ceiling limits; row 15 is its multi-reactant, reversible generalisation; row 4 is the same
  function of e^(Δ/k); row 20 shares its denominator across a pool.
- **Rows 5, 12, 13, 14 are real physiology for specific mechanisms** and belong only where a source names that
  mechanism and gives its constants for that node. None is a default.

Notes on individual properties:

- *Asymmetry.* For row 1 the slope is (H+1)/H at the floor, H/(H+1) at rest and → 0 at the ceiling. The function is
  steeper below rest than above it, by the factor ((H+1)/H)² between floor and rest. That asymmetry is not a tunable:
  it follows from the headroom.
- *Rest slope below one is free, above one is possible.* A ceilinged n = 1 step has rest slope H/(H+1) < 1; a node
  with H ≤ 9 has rest slope ≤ 0.9, the value the clamp imposed. With a Hill exponent the rest slope n·H/(H+1) can
  exceed one (1.8 for n = 2, H = 9), and below rest even n = 1 exceeds one in deviation coordinates. In **log**
  coordinates the n = 1 slope never exceeds one (D5).
- *Gradient.* Row 1 never has a zero gradient at a finite state, floor included. Through L half-saturated steps the
  gradient at rest is (H/(H+1))^L, a geometric attenuation that is the model's physiology and not an artefact; it is
  the same order as the clamp's 0.9^L only when H ≈ 9. If long paths must train, this attenuation is the thing to
  measure on the real graph (section 5, item 4).
- *What "sourced" means for H.* D1 gives **H = K/s0**: the Michaelis (or dissociation, or half-maximal) constant
  divided by the resting concentration of the input, equivalently Vmax/v0 − 1. D2 gives H = (K/s0)ⁿ, D3 gives
  ρ = (i0/Ki)ⁿ. These are the quantities S1 says are "routinely measured in enzyme assays and stored in kinetic
  databases". S1 also says: "Rate laws and enzyme parameters are still unknown for most enzymes." So the parameter cost
  is zero *in learned parameters* but the sourcing burden is real, and the form does not remove it.

## 3. What the saturation does to the Jacobian, and what it cannot do

Requirement 3 asks the saturation to make the unclamped iteration settle. Stated exactly, it can deliver part of that.

**D10. Boundedness and existence (what saturation does give).** If every node has a finite ceiling, F maps the box
Π[−1, H_i] continuously into itself, so a fixed point exists (Brouwer). Nothing diverges. With no-ceiling nodes U and
product aggregation, write x = ln r; on U the map is affine, x_U ← E_UU·x_U + (terms from ceilinged nodes, bounded above
by ln(1+H), and bounded inhibition factors by D3) + c. For activating exponents (E_UU ≥ 0) the iterates stay bounded
above for every perturbation exactly when the spectral radius **ρ(E_UU) < 1** (Neumann series). In particular **a
cycle of activating edges that passes only through no-ceiling nodes with exponents of product ≥ 1 has no steady state**:
with n = 1 mass-action steps the product is exactly 1 and a perturbation compounds every round. verify.py: a
three-node loop of power-law steps diverges with exponent 3, and with exponent 0.9 converges to the closed form
1.3^(1/(1−0.9³)) − 1 = 1.633. This is a property of the modelled physiology (positive feedback with no saturating
element), not of the solver, and it turns the question "which nodes have no ceiling" into a structural check that can
be run on the graph before any training.

**D11. Positive feedback with ceilings settles without any clamp.** Suppose every edge is activating (or the graph is
sign-consistent, i.e. has no cycle with an odd number of inhibitory edges, so that flipping the sign of a subset of
nodes makes every edge activating). Then F is non-decreasing in the componentwise order. If the perturbation pushes up
(F(0) ≥ 0 = h⁰), induction gives h^(k+1) = F(h^k) ≥ F(h^(k−1)) = h^k; the sequence is non-decreasing and bounded by the
ceilings, so it converges, and by continuity the limit is a fixed point (the least one above rest). The same holds
downward, bounded by the floor. No eigenvalue condition is used: the loop gain at rest may exceed one. verify.py: a
three-node loop of Hill steps with n = 3, H = 4 (rest slope 2.4 per step, 13.8 around the loop) settles in 14 plain
iterations at h ≈ 3.9, near the ceiling. Such a loop is a switch; S5: "Provided that this open-loop, feedback-blocked
system is monotone and possesses a sigmoidal characteristic, the system is guaranteed to be bistable for some range of
feedback strengths." So with Hill exponents above one the steady state can depend on where the iteration starts;
starting from rest picks the branch a resting system would reach **[judgement]**. S8, on monotone subsystems: "they
exhibit robust dynamical stability and predictability of responses to perturbations."

**D12. Negative feedback is where plain iteration fails, and saturation does not help.** Take two nodes, one
activating the other and the other inhibiting the first, with local slopes whose product is −g. The Jacobian of F has
eigenvalues ±i√g. For g > 1 the plain iteration `h <- F(h)` does not settle, although a fixed point exists and the
slopes are those of saturating functions. verify.py: Hill activation (n = 4, H = 4) against inhibition (n = 4, ρ = 1)
has g = 7.97, eigenvalues ±2.82i, and the undamped iteration never converges.
Now damp it: h ← (1−α)h + α·F(h). (i) The fixed points are unchanged, since h = (1−α)h + αF(h) ⇔ h = F(h) for α ≠ 0.
(ii) An eigenvalue λ = a + ib of J_F becomes μ = 1 − α + αλ, with |μ|² = 1 − 2α(1−a) + α²((1−a)² + b²), which is below
one exactly when **0 < α < 2(1−a)/((1−a)² + b²)**; such an α exists if and only if **a = Re λ < 1**. For the example,
α < 2/(1+g) = 0.223; verify.py converges at α = 0.1 and 0.03 to the same point (h = 0.167, −0.300) and fails at 0.3.
So the condition a damped iteration needs is Re λ < 1, far weaker than the clamp's |λ| < 0.9, and it is reached
without altering the map. **The clamp, by contrast, changes F and therefore changes every steady state the model
reports.**

**D13. Some loops have no steady state to find.** A ring of m first-order stages with total negative loop gain g has
characteristic equation (s+1)^m + g = 0, roots s = −1 + g^(1/m)·e^(iπ(2k+1)/m), so it is stable iff
g^(1/m)·cos(π/m) < 1, i.e. **g < sec(π/m)^m** (∞ for m = 2, 8 for m = 3, 4 for m = 4, 1.88 for m = 8; verify.py confirms
the sign change on each side). Beyond that the continuous relaxation itself oscillates. Saturation bounds the
oscillation and does not remove it. Whether the real system oscillates depends on the stages' time constants, which
the fixed-point model does not hold, so a fixed point the uniform relaxation cannot reach may still be the
physiological steady state. A solver that finds fixed points regardless of their stability under the iteration
(Newton, Broyden or Anderson on F(h) − h) reaches it; like damping, it changes no fixed point **[judgement; the
deep-equilibrium literature that uses such solvers was not read in this pass]**.

**D14. A sufficient condition for outright contraction, in log coordinates.** With x = ln r and product aggregation,
node i computes x_i = φ_i(n_i·Σ_j E_ij x_j + c_i), φ_i(w) = ln(1+H_i) + w − ln(H_i + eʷ), φ_i′ = H_i/(H_i + eʷ) ∈ (0,1)
(D5). The Jacobian is D·N·E with D diagonal in (0,1), so ‖J‖_∞ ≤ max_i D_ii·n_i·Σ_j|E_ij|. If n_i·Σ_j|E_ij| ≤ 1 for
every node (single-input first-order steps, for example), the map is non-expansive everywhere and a strict
contraction on any region bounded away from the floor, where D_ii ≤ H_i/(H_i + e^(w_min)) < 1; Banach then gives a
unique fixed point there and convergence of the plain iteration. A bimolecular step has Σ|E| = 2 and a Hill step
multiplies by n, so this condition will not hold across the whole graph; where it fails, D11–D13 are what is left.

**Summary for requirement 3.** After the clamp is removed:

| Situation | Does the recommended saturation alone settle it? |
|---|---|
| Activating (sign-consistent) cycles, every cycle through a ceilinged node | Yes, monotonically from rest (D11) |
| Activating cycle through no-ceiling nodes only, exponent product ≥ 1 | No form can: there is no steady state (D10) |
| Negative-feedback cycle, loop gain below one | Yes |
| Negative-feedback cycle, loop gain above one | Not under plain iteration; yes under damping if Re λ < 1 (D12) |
| Long negative-feedback ring beyond the secant bound | Not by relaxation; a fixed point exists and a root-finder reaches it (D13) |

This holds for every candidate in section 2, not only the recommended one: the Jacobian is (local slopes) × (coupling),
and any monotone saturation contributes only a positive diagonal factor. Candidates differ in how large that factor is
and where. The recommended form has the property that in log coordinates the factor is below one everywhere for n = 1;
tanh-like forms with unit rest slope have factor one exactly where the system spends its time, at rest.

## 4. Recommendation

**Use one family, chosen by node or relation type, with its parameters sourced or set by rule:**

  activating:  1 + y = (1+H)·qⁿ / (H + qⁿ)   inhibiting factor:  (1+ρ) / (1 + ρ·r_inhⁿ)

where q ≥ 0 is the node's aggregated input as a ratio to rest. **This is a physiological reason, not a numerical one**:
D1–D3 show it is the Michaelis–Menten, Langmuir and Hill laws written in the registered state variable, and S1, S2, S4
show those are the laws the field uses for the node types named. The numerical properties (exact floor, optional
ceiling, live gradient, sub-unit log-slope) come with it and did not have to be traded against physiology.

| Node or relation type | Member | Parameters, per what, and how set | Basis |
|---|---|---|---|
| Enzyme-catalysed reaction; carrier-mediated transport | n = 1 per substrate (convenience / modular form for several reactants) | H = Km/s0 per (step, substrate), sourced; none learned | S1, S2; D1 |
| Allosteric or cooperative enzyme; ligand-gated channel; cooperative receptor | Hill, n as sourced | H as above; n per step **only where a Hill coefficient is sourced for that protein**, else n = 1 and the row says so | S6, S7; D2 |
| Receptor occupancy and transduced response | n = 1; a chain of such steps is one such step (D4) | H = Kd/L0 for occupancy, or the response's own headroom if that is what was sourced | S4; D4 |
| Inhibitory edge (inhibitor, repressor, antagonist occupancy) | mirrored member (D3) | ρ = (i0/Ki)ⁿ per edge, sourced; its ceiling ρ applies even to a no-ceiling node | D3 |
| Transcription factor → target | n = 1 occupancy unless cooperativity is sourced | H = Kd/[TF]0 per edge; rarely sourced for human genes, so often absent | S10; **[judgement]** on n = 1 |
| Quantity sourced as unbounded (the nine populations) | H = ∞: y = q − 1 (mass action), or qⁿ − 1 with a sourced order | none; exponent = stoichiometric order by rule | D1, D2; S3 names the power law |
| Metabolite pool, compartment amount | none of its own: the pool is the balance of the saturating fluxes into and out of it | none | **[judgement]** |
| Voltage-gated step, if the graph has a voltage node | Boltzmann (D8), the same family in e^(Δ/k) | V½, k per channel, sourced | D8; source for gating not read |
| Neuronal population response | same family, possibly with a pooled denominator | not settled | S9 |

Three things go with the form and are part of the recommendation:

1. **The argument is a ratio, not a signed sum.** The family is defined for q ≥ 0. If a node's inputs are combined as
   Π r_j^(ε_j) (with inhibitors entering through the D3 factor), q ≥ 0 always and the floor needs no clip, soft or hard.
   If they are combined as a signed sum of deviations, the sum can pass below −1 (to the pole at u = −(H+1) for n = 1)
   and some guard is then unavoidable; any such guard (softplus, smooth clip) is a **numerical** device with an
   unsourceable sharpness, and I would rather the aggregation changed than the saturation. Which is registered I do
   not know (section 5, item 1).
2. **Settling comes from the solver and a structural check, not from the saturation**: a damped iteration or a
   quasi-Newton solve, started from rest, with non-convergence reported per perturbation and never hidden; and a
   check that no activating cycle runs only through no-ceiling nodes with exponent product ≥ 1 (D10). Damping is a
   numerical device. Its justification under the standing rule is that it alters no fixed point (D12 (i)), so there is
   no more physiological version being set aside; the clamp it replaces did alter them.
3. **No new learned parameter.** Every constant above is a sourced K, concentration, headroom or Hill coefficient, or
   a stoichiometric order set by rule. Where a constant is not sourced the step takes the default member (n = 1) or
   no ceiling and says so; nothing is borrowed from a similar node.

**What would change my mind.**

- *The headroom that is sourced is not a step-level Vmax/v0.* D1 turns H into a prediction of the rest slope,
  H/(H+1), and of the half-maximal input, u = H + 1. If the sourced ceilings are system-level maxima (the largest
  response a whole pathway or tissue shows), those predictions can be wrong while the ceiling is right. Wherever a
  node has both a sourced headroom and an independently sourced EC50, Km or elasticity, the two can be compared with no
  fitting. Systematic disagreement would mean the form needs the second sourced number (which is exactly Hill's n, or
  an operational-model transducer ratio), not a different family.
- *The aggregation must stay a signed sum.* Then the family cannot be used as written and the honest choice is between
  changing the aggregation and accepting a numerical guard.
- *Most ceilings turn out unsourced.* The family then degenerates to mass action on most nodes, D10's cycle condition
  bites across the graph, and the owner would be choosing between sourcing more headrooms and a rule-set default, which
  is their ruling and not a matter of functional form.
- *A node type is shown to follow another mechanism* (rows 5, 12, 13, 14, 20 of section 2) by a source that names the
  mechanism and gives its constants for that node: that node takes that form, individually.
- *Measured on the current graph, paths of the length the model must train through attenuate too far* under
  Π H/(H+1). That would be a finding about the physiology as encoded, to be shown to the owner, not a reason to swap
  in a unit-slope sigmoid silently.

## 5. What I could not settle

1. **The registered aggregation.** I was told not to read project files, so I do not know whether a node's inputs are
   combined as a product of ratios, a signed sum of deviations, or by type. The recommendation needs q ≥ 0 (section 4,
   point 1). This is the first thing to check before the recommendation is taken up.
2. **What the sourced headrooms measure**: a step's Vmax/v0, or a system's maximal response. See the first item under
   "what would change my mind". Not checked; no headroom row was read.
3. **The default for a node whose ceiling is neither sourced nor sourced as unbounded.** "Not sourced" and "sourced
   as unbounded" give the same function (H = ∞) unless the owner rules otherwise, and they are not the same statement.
   How many nodes are in each class I do not know.
4. **Settling and gradient on the actual graph.** Nothing was measured on any build. Whether the current graph has an
   activating cycle through no-ceiling nodes only (D10), how many cycles carry an odd number of inhibitory edges (D12,
   D13), what damping factor the worst of them needs, and how far Π H/(H+1) attenuates along the paths that matter, are
   all measurements to take on the current build, reported with its version and date.
5. **Reversible reactions.** A net flux can reverse, which in deviation coordinates is a value below −1. The registered
   floor of −1 for every node is consistent with unidirectional fluxes and with amounts, not with the net flux of a
   reversible reaction. The modular rate laws (S2) handle this with a thermodynamic factor. Whether any node in the
   graph is a net reversible flux I do not know; if one is, the floor for that node type is the question, and it is the
   owner's.
6. **Multistability.** With sourced Hill exponents above one in an activating cycle the model can have several steady
   states (S5). Starting from rest is my suggestion for which to report; it is a judgement, and an owner's call.
7. **Voltage and neuronal nodes.** Whether the graph holds a membrane-potential node (D8 needs millivolts, not a
   fractional deviation), and whether the nine unbounded populations are neuronal populations for which a pooled
   denominator (S9) is the sourced form, I could not tell. No source on gating or firing-rate transfer was read beyond
   S9's abstract.
8. **How a compound enters.** A competitive inhibitor changes the apparent K of the step (and so its H), a
   non-competitive one scales Vmax, an agonist adds to q. The form accommodates each (D3 for occupancy), but I did not
   work through how the registered perturbation entry maps onto them.
9. **Depth of reading.** Every source was read as its PubMed abstract only. In particular S2's "reformulation using
   saturation values" is, by its abstract, the same move as D1; I did not open the full text to confirm that its
   formula coincides with mine, so D1–D3 stand on the derivations here, not on S2. The secant condition (D13), the
   monotone-iteration argument (D11) and the damping bound (D12) are derived here; their literature (Tyson and Othmer,
   Thron, Tarski, the deep-equilibrium papers) was not read, and two PubMed searches for it returned nothing. The
   power-law formalism rests on S3's abstract naming it; Savageau's papers were not read. The Goldbeter–Koshland,
   Naka–Rushton and Hodgkin–Huxley papers were not read; rows 4, 14 and 20 say so.
10. **Whether any coupling exponent is still learned.** If edge exponents or weights remain learnable, D10 and D14
    become conditions on learned quantities and would have to be enforced or monitored during training. I do not know
    what the 2 December ruling left learnable.

## 6. Sources (PubMed records; abstracts only; quotations verbatim from the abstract)

Based on articles retrieved from PubMed.

- **S1.** Liebermeister W, Klipp E. Bringing metabolic networks to life: convenience rate law and thermodynamic
  constraints. Theor Biol Med Model 2006;3:41. PMID 17173669, PMC1781438, https://doi.org/10.1186/1742-4682-3-41.
  "We introduce a simple and general rate law called "convenience kinetics". It can be derived from a simple
  random-order enzyme mechanism." "It implements enzyme saturation and regulation by activators and inhibitors, covers
  all possible reaction stoichiometries, and can be specified by a small number of parameters." "Parameter estimates
  can be easily computed from a least-squares fit to Michaelis-Menten values, turnover rates, equilibrium constants,
  and other quantities that are routinely measured in enzyme assays and stored in kinetic databases." "Rate laws and
  enzyme parameters are still unknown for most enzymes."
- **S2.** Liebermeister W, Uhlendorf J, Klipp E. Modular rate laws for enzymatic reactions: thermodynamics,
  elasticities and implementation. Bioinformatics 2010;26(12):1528-34. PMID 20385728,
  https://doi.org/10.1093/bioinformatics/btq141. "We present a family of reversible rate laws for reactions with
  arbitrary stoichiometries and various types of regulation, including mass-action, Michaelis-Menten and uni-uni
  reversible Hill kinetics as special cases." "A reformulation using saturation values yields simple formulae for rates
  and elasticities, which can be easily adjusted to the given stationary flux distributions."
- **S3.** Heijnen JJ. Approximative kinetic formats used in metabolic network modeling. Biotechnol Bioeng
  2005;91(5):534-45 (review). PMID 16003779, https://doi.org/10.1002/bit.20558. "It is considered that the following
  four general properties are relevant for approximative kinetics: the rate must be proportional to enzyme level; at
  high metabolite concentrations, there is downward concave behavior of rate versus concentration; the number of
  kinetic parameters should be as small as possible; analytical solutions of steady-state network balances are
  desirable. Six different approximative kinetic formats are evaluated (linear, logarithmic-linear, power law GMA,
  power law S-systems, thermokinetic, linear-logarithmic) and it is concluded that only the recently proposed
  linear-logarithmic approach combines all desired properties and therefore seems a most appropriate approximate
  kinetic format." Note: that review prefers linlog; its four criteria do not include behaviour at zero activity, which
  is where linlog fails here (D7). With it, Visser D, Heijnen JJ. Metab Eng 2003;5(3):164-76, PMID 12948750,
  https://doi.org/10.1016/s1096-7176(03)00025-9: "Results show that the linlog approximation is able to describe the
  non-linear dynamics of this pathway very well for concentration changes up to a factor 20."
- **S4.** Black JW, Leff P. Operational models of pharmacological agonism. Proc R Soc Lond B 1983;220(1219):141-62.
  PMID 6141562, https://doi.org/10.1098/rspb.1983.0093. "...begins with the observation that experimental
  agonist-concentration effect, E/[A], curves are commonly hyperbolic and develops using the deduction that the
  relation between occupancy and effect must be hyperbolic if the law of mass action applies at the agonist-receptor
  level." "The model may be extended to account for non-hyperbolic E/[A] curves with no loss of meaning."
- **S5.** Angeli D, Ferrell JE Jr, Sontag ED. Detection of multistability, bifurcations, and hysteresis in a large
  class of biological positive-feedback systems. PNAS 2004;101(7):1822-7. PMID 14766974, PMC357011,
  https://doi.org/10.1073/pnas.0308265100. Quoted in D11.
- **S6.** Weiss JN. The Hill equation revisited: uses and misuses. FASEB J 1997;11(11):835-41. PMID 9285481 (the
  PubMed record holds no DOI). "However, for a receptor with more than one ligand binding site, the Hill equation does
  not reflect a physically possible reaction scheme; only under the very specific condition of marked positive
  cooperativity does the Hill coefficient accurately estimate the number of binding sites. The Hill coefficient is best
  thought of as an "interaction" coefficient, reflecting the extent of cooperativity among multiple ligand binding
  sites." This bears on the table: for n ≠ 1 the Hill form is a description, not a mechanism, which is one more reason
  to use n only where it was measured for that protein.
- **S7.** Goutelle S, et al. The Hill equation: a review of its capabilities in pharmacological modelling. Fundam Clin
  Pharmacol 2008;22(6):633-48. PMID 19049668, https://doi.org/10.1111/j.1472-8206.2008.00633.x. "The mechanistic aspect
  of the Hill equation, involving a strong connection with the Guldberg and Waage law of mass action, is also
  described."
- **S8.** Sontag ED. Monotone and near-monotone biochemical networks. Syst Synth Biol 2007;1(2):59-87. PMID 19003437,
  PMC2533521, https://doi.org/10.1007/s11693-007-9005-9. Quoted in D11.
- **S9.** Carandini M, Heeger DJ. Normalization as a canonical neural computation. Nat Rev Neurosci 2012;13(1):51-62.
  PMID 22108672, PMC3273486, https://doi.org/10.1038/nrn3136 (a correction is published, Nat Rev Neurosci
  2013;14(2):152, not read). "A promising candidate for such a computation is normalization, in which the responses of
  neurons are divided by a common factor that typically includes the summed activity of a pool of neurons."
- **S10.** Bintu L, et al. Transcriptional regulation by the numbers: models. Curr Opin Genet Dev 2005;15(2):116-24.
  PMID 15797194, PMC3482385, https://doi.org/10.1016/j.gde.2005.02.007. "Thermodynamic models are based on the
  assumption that the level of gene expression is proportional to the equilibrium probability that RNA polymerase
  (RNAP) is bound to the promoter of interest."
- **Context only, not used for any value** (other organisms; using them for a human node would be a choice by
  analogy). Bennett BD, et al. Nat Chem Biol 2009;5(8):593-9, PMID 19561621, https://doi.org/10.1038/nchembio.186, in
  Escherichia coli: "Metabolite concentration exceeds K(m) for most substrate-enzyme pairs." Park JO, et al. Nat Chem
  Biol 2016;12(7):482-9, PMID 27159581, https://doi.org/10.1038/nchembio.2077, in E. coli, yeast and one mammalian
  cell line: "most substrate (but not inhibitor) concentrations exceed the associated enzyme binding site dissociation
  constant (Km or Ki)." Read through D1 (H = K/s0), a substrate above its Km means H < 1 for that step. Whether that
  holds for the human nodes here is for their own sourced rows to say.

All ten cited works are journal articles; S3, S7, S9, S10 are reviews. None is a preprint. No licence was verified in
this pass (no text beyond abstracts was saved or quoted). No request was refused, answered 403, met a human check or
went unanswered.

---

## This session's checks of the above (29 December 2026, on Opus)

Two of the report's claims were checked here, the second because the report names it as the thing to check first and
says it could not, having been told to read no project file.

### 1. The central derivation holds

`y = H·u/(H+1+u)` was evaluated directly. For H = 0.5, 2, 3 and 10 it gives **exactly −1 at u = −1**, 0 at rest, the
ceiling H as u grows, and a rest slope of H/(H+1) to six places; H = infinity gives y = u. The report's counter-case
also reproduces: the harmonic form H·u/(H+u) returns **−1.5 at u = −1 for H = 3**, breaking the registered floor, as
claimed.

### 2. The aggregation is a signed sum, and that is a real blocker, not a loose end

The report's first unsettled item asks which the aggregation is, because the form needs its argument at or above −1.
**It is a signed sum.** `mechanistic_pathway_learning/models/linear_response_encoder.py` states the update as
`h(t + 1) = sum_r gain_r * (S_r h(t)) + u`, where "S_r is the signed, normalised adjacency of relation r" with entries
"sign of the edge / the destination's in-degree", and each unsigned row of `sum_r |S_r|` summing to at most one.

So the argument is a weighted signed sum of neighbours' deviations, and **nothing holds it at or above −1**. A node's
own deviation may exceed 1 upward, since its ceiling is its headroom H, and an inhibiting edge flips that sign. The
minimal case needs one edge: a neighbour sitting at its ceiling of H = 2, an inhibiting edge of weight 1, gives an
aggregate of **−2**.

What the recommended form does outside its domain, computed here for H = 2, whose pole is at u = −(H+1) = −3:

| u | y | |
| --- | --- | --- |
| −1.0 | −1.0 | the floor, correct |
| −1.5 | **−2.0** | below the registered floor |
| −2.0 | **−4.0** | below the registered floor |
| −2.9 | **−58.0** | below the registered floor |
| −3.0001 | **+60002** | past the pole: positive output for negative input |
| −4.0 | **+8.0** | past the pole |

So the form is sound as a saturation law and **unsafe on this encoder's aggregate as it stands**. Either the argument
is guaranteed at or above −1, or the aggregation changes, or the form is applied to something other than this sum.
The report says a guard would need a sharpness constant no measurement gives, which would be a numerical choice
needing justification under the project's first rule. **This is the first thing to settle, and it is the owner's.**

Nothing here was applied, and no graph was measured.

### A correction to check 2 above, made later the same day

**Check 2 presented as a new blocker what the repository already held, and tested it in the wrong place.** Decision
9.167, ruled 9 December 2026, puts the saturating map on each edge and not on a node's summed input, and decision
9.168's analysis of the same day records the pole and that "the solver needs a domain test". So the form's argument
is the source node's own state, and the question is whether every node's state stays at or above -1, which a signed
sum of edge messages does not guarantee. The table above is right as arithmetic and wrong as a description of where
the registered design applies the map. The form this pass recommends is also 9.81's note (2) under e = H / (H + 1),
which the pass reached without reading it. What follows from all of this, and the ways around it, are in
`docs/records/2026-12/floor_and_pole_ways_around_2026-12-29.md`.
