# Saturation: whether a class median can stand in for Km, which edges are single binding steps, and Q17's remainder

Pass SAT-C, 12 December 2026. Queue item 8; part (c) of the plan in decision 9.167; settle-point question 17
(`docs/records/2026-12/settle_point_as_decided_2026-12-08.md`, lines 741-743). Research, done on Fable 5.2.
It proposes options and rules nothing. Progress log: `saturation_km_class_and_binding_steps_2026-12-12.progress.md`.
Corrected on 12 December 2026, on Fable 5.2, for the blocking findings of its two checks (`...check.md`, B1 to B4;
`...mech.md`, B1 and B2): the measurement floor, the substrate stand-in's residual, the form of the map per relation,
short answer 4, and the `cosubstrate_of` and currency rows. Log of the corrections: `...fix.progress.md`.

## 1. What this rests on

- **Decisions read.** Row 9.167 in full; 9.81's notes (2) and (3) of 6 November 2026. The quantity at issue is
  e = K / (K + S0), the elasticity at rest of a Michaelis-Menten edge, with the edge map f(x) = e x / (1 + (1 - e) x).
- **The graph.** No v5 graph exists on this machine (`data/processed` is empty). Every statement here about what
  the graph holds is a reading of the code in this worktree, read-only, on 12 December 2026:
  `mechanistic_pathway_learning/graph/*.py` and `mechanistic_pathway_learning/models/linear_response_encoder.py`.
  The v0.4 release (`data/releases/v0.4/graph`, history) holds three relation types and no negative edge, so it says
  nothing here.
- **Sources.** 9 works read in full text and 18 in abstract or search excerpt only; each is listed in section 8
  with the copy read. Licences are not verified and no `docs/references.bib` entry is written (both are Opus work).
- **Three kinds of statement are kept apart**: *measured* (a number a source reports), *inferred* (my reading or
  arithmetic, marked), and *not settled* (no source read answers it).

## 2. Short answers

1. **(c1) A class median is a weak stand-in for Km.** Across enzyme-substrate pairs log10 Km has a standard deviation
   of about 1.2 (15-fold). The best single class is the **substrate**: a model of the substrate's structure alone
   leaves about 0.9 (8-fold), and a per-substrate model on that substrate's other Km values left about 1.0 (10-fold,
   one source). The residual of a plain per-substrate median is measured by no source read. Enzyme information alone
   leaves about 1.0; substrate and enzyme together about 0.8 (6-fold) as a root of squared error, which is 4.1-fold
   as a mean fold deviation. On that second metric one measurement of a pair deviates from the mean of the others by
   3.4-fold, about 0.7 (5-fold) on the first scale (inferred). So the best published predictor is close to the
   measurement floor, and a single sourced value is only about 1.3 to 1.4 times tighter than a per-substrate
   stand-in. EC class, pathway position and resting concentration are weaker or unquantified in what was read
   (section 3).
2. **What that does to e.** The error in logit(e) is the error in ln K, whatever e is. With a per-substrate stand-in
   (8 to 10-fold) a true e of 0.5 is estimated anywhere from about 0.1 to 0.9 (one standard deviation). The stand-in
   is informative only where S0 is far from the class median, more than about tenfold, so that e is near 0 or near 1
   either way (section 3.3).
3. **An alternative the same literature supports (inferred, an option): a class value of the ratio S0/K.** e needs
   only the ratio. The sources measure that ratio directly: concentration exceeds Km at about two-thirds of sites in a
   mammalian line, 83% in E. coli; ATP and NAD+ saturate (the build tags these as currency metabolites, which pass no
   response on, so that class has no edge to land on); degradative enzymes sit below Km; central carbon sits near Km
   (section 3.4).
4. **(c2) Few relation types are one binding step, and one step does not by itself give 9.81 note (2)'s map.** The
   groups below are those of the table in section 4.2.
   - *One step, rate rising with the ligand, so note (2)'s map (or a Hill map) is the physiology*: `substrate_of`,
     `cosubstrate_of`, `cofactor_of`, metabolite `activates`, `redox_capacity`, the ligand edge into the activation
     node of a G-protein-coupled receptor, and in principle `g_alpha_regulates_effector` (no constant read).
   - *One step, rate falling with the ligand, so the map is another form with gain -(1 - e)*: metabolite `inhibits`,
     `sequesters`.
   - *One step, but no one-sided edge map*: `clears` (the constant belongs to the edge's target, a consumer);
     `product_opposes` (a binding term beside a thermodynamic term that governs near equilibrium); protein-protein
     `binds` (two-sided); compound `binds` and `targets` (already saturated as occupancy at the input).
   - *Several steps in series*: `couples_primary`, `couples_secondary`, `regulates_release`,
     `regulates_transcription_of`, protein-protein `activates` and `inhibits`, `encodes`, and the ligand edge into a
     ligand-gated channel.
   - *No binding step*: `product_of`, `coproduct_of`, `depletes_substrate`, `member_of`, `catalyzed_by`,
     `oxidatively_modifies`, `changes_ion_pool`, `changes_membrane_potential`, `driving_force`, `voltage_gates`,
     `changes_redox_pool`, `produces_oxidant` (section 4).
5. **Series of steps.** Hyperbolic steps in series give one hyperbola with a lower midpoint, so the shape survives but
   the constant is not the binding constant (receptor reserve). Steps with saturated converting enzymes or several
   sites give Hill coefficients above one (4 to 5 measured for the MAPK cascade). So a multi-step edge can take a
   Michaelis-Menten or Hill form, but its K and n are properties of the cascade, sourced from a concentration-response
   measurement and not from a binding assay (section 4.1).
6. **(Q17) Saturable consumers.** A node held by production against a Michaelis-Menten consumer has load
   rho = 1 - e of the consuming edge, and responds to its production with slope 1/e. So the nodes in question are
   those whose dominant consuming edge has a small e. From sources: extracellular dopamine and glutamate are far
   below their transporters' Km (not such nodes); brain glucose against hexokinase 1 is (section 5.1).
7. **(Q17) Mutually repressing pairs.** The pinned CollecTRI input holds 65 mutually negative gene pairs (an input
   count, not a graph count). For the one pair a source read addresses, GATA1 and PU.1, live imaging found no
   co-expressed switch state. No source read says where any of the 65 rest in adult brain cell classes
   (section 5.2).

## 3. (c1) Can a class median of Km stand in for a missing pair, and with which class

### 3.1 What is measured

| Source | Data | What it reports |
|---|---|---|
| Bar-Even et al. 2011 (abstract; BioNumbers entry quoting p. 4403) | Km of several thousand enzymes with natural substrates, all organisms | "The median KM is ~100µM (Figure 1C), where ~60% of all KM values are in the range of 10-1000µM"; over 99% above 0.1 µM. Low molecular mass and hydrophobicity "appear to limit K(M) optimization"; "substitution with phosphate, CoA, or other large modifiers considerably lowers the K(M) values". Secondary metabolism differs from central in kcat ("~30-fold slower"); the abstract names no such difference for Km |
| Borger, Liebermeister, Klipp 2006 (abstract) | log10 Km from BRENDA, 8 metabolites, leave-one-out | A linear model with substrate, enzyme-substrate and organism-substrate effects: "standard prediction error of 1.01 ... while the standard deviation of the experimental values is 1.16" |
| Kroll et al. 2021 (full text) | 11,675 pairs from BRENDA, wild type, natural substrates, one value per enzyme sequence and substrate; 80/20 split; mostly bacterial (test set: 1,439 bacterial, 749 eukaryotic, 142 archaeal) | Squared error in log10 Km on the test set: one mean for every pair 1.38 (R² 0); substrate only 0.80 to 0.83 (R² 0.40 to 0.42); enzyme only 1.01 (R² 0.27); both 0.65 (R² 0.53); for substrate-EC combinations absent from training 0.79. Eukaryotes alone 0.64. "our predictions deviate from experimental estimates on average by 4.1-fold. This compares to a mean relative deviation of 3.4-fold between a single KM measurement and the geometric mean of all other measurements for the same enzyme-substrate combination". "on the order of 10% of the values in the database do not correspond to values in the original papers" |
| Gollub et al. 2024, ENKIE (full text; supplement not obtained) | 94,968 Km and kcat entries from BRENDA and SABIO-RK; a multilevel model with nested categories | For Km the nesting is substrate, then EC-reaction pair, then protein family, then protein. "The strongest determinants ... for K M and k cat were the substrate and reaction identifier respectively". Protein effects explain 13.2% of Km variance. R² 0.46 on Kroll's test set from categories alone, against 0.53 with sequence and structure. The model gives a calibrated uncertainty per prediction. The standard deviation of each level is in Supplementary Table S1, **not read** |
| Bennett et al. 2009 (full text) | E. coli on glucose: 103 metabolites, 377 metabolite-enzyme pairs, Km from BRENDA | "A large majority of points (83%) fall to the upper-left of the line, with 59% having a concentration more than 10-fold higher than the K_m". ATP and NAD+ are 26% of sites and "reliably saturating". Of 26 degradation reactions 19 were below Km, 14 more than tenfold below. Central carbon pairs lie within tenfold of Km. Caveat stated: the measured compounds "may be biased towards more abundant ones" |
| Park et al. 2016 (full text) | E. coli, yeast, and iBMK cells (an immortalised mouse kidney line), growing in rich medium | "metabolite concentration exceeding K_m for roughly two-thirds of sites in each case". ATP, NAD+ and NADPH "almost always saturating"; NADP+ not. "Central carbon metabolite concentrations were often near K_m"; substrates of degradative enzymes "typically below K_m". "inhibitor concentrations tended to be near or below K_i" |
| Dourado et al. 2021 (full text) | E. coli, substrates with one dominant consuming enzyme | "Typical Km values for cellular reactions are in the range of 10 μM to 1 mM (median 98 μM ...)"; concentrations "typically 2 times larger than the corresponding Km"; "the enzyme saturation factor [S]/([S]+Km) is typically around two-thirds" |

### 3.2 The candidate classes, with the error each leaves

Error is the standard deviation of log10 Km that remains once the class is known (the square root of the squared
errors above). A fold value is 10 to that power. Kroll reports a second metric as well, the mean fold deviation
between prediction and measurement; it is smaller than the fold value of the root of squared error for the same
model (4.1 against 6.4), so the two are not compared with each other below.

| Class | Residual sd of log10 Km | Fold | Basis | Kind |
|---|---|---|---|---|
| None: one median for all pairs (about 100 µM) | 1.17 (1.16 in Borger) | 15 | Kroll's naive mean; Borger | measured |
| Enzyme only (sequence features) | 1.00 | 10 | Kroll | measured |
| EC number alone | not reported by any source read | | ENKIE nests the EC-reaction pair below the substrate; its own share is in the unread Table S1 | not settled |
| **Substrate** (a model of the substrate's structure, enzyme unknown) | 0.89 to 0.91 | 8 | Kroll: gradient boosting on a fingerprint of the substrate's structure. It borrows across substrates of similar structure; it is not a median over the substrate's own Km values | measured for that model; a proxy for a per-substrate median |
| Substrate, with other enzymes' and organisms' Km for it (a linear model per substrate) | 1.01 | 10 | Borger, 8 metabolites (abstract only; review status not determined). Kroll reports the figure as "substrate-specific statistical models" with "an overall MSE = 1.02", which repeats Borger and is not a second measurement | measured, one source |
| A plain median of the substrate's Km at other enzymes (option A of 3.5) | not measured by any source read; 0.89 to 1.01 if the two rows above bracket it | 8 to 10 | the two rows above | not settled; the range is inferred |
| Substrate and enzyme (sequence, structure) | 0.81; 0.89 for an unseen substrate-EC combination. As a mean fold deviation: 4.1 | 6 to 8 | Kroll | measured |
| Substrate, EC-reaction, protein family as categories | R² 0.46 against Kroll's 0.53 on the same test set, so about 0.86 | 7 | ENKIE; the 0.86 is my arithmetic, sqrt(1.38 x (1 - 0.46)) | measured R², inferred sd |
| The same pair measured again | not reported as a standard deviation. As a mean fold deviation: 3.4, against 4.1 for the full model on the same metric. Carried to the root-squared scale by the full model's own ratio, 0.81 x log10 3.4 / log10 4.1: about 0.70, which assumes the two error distributions have one shape | 3.4 as a mean deviation; about 5 as a root of squared error | Kroll: one measurement against the geometric mean of the others | measured as a mean deviation; inferred as a standard deviation |
| Substrate class by chemistry (phosphorylated, CoA-linked, small, hydrophobic) | direction only | | Bar-Even abstract | measured direction, no error read |
| Pathway position (central, degradative, cofactor) | no error for Km; it predicts the **ratio** S0/Km (section 3.4) | | Bennett, Park | measured for the ratio |
| The substrate's resting concentration | Km tracks it within about tenfold for most pairs, from the ratio's spread | | Bennett, Park, Dourado | inferred |

Readings:

- **The substrate is the class the literature supports** (measured, two independent analyses: Kroll's feature
  comparison and ENKIE's variance components). It removes about two-fifths of the variance (R² 0.40 to 0.42).
- **The best published predictor is close to the measurement floor; a substrate-only stand-in is further from it.**
  On the one metric Kroll reports for both (measured), the full model deviates by 4.1-fold and a repeat measurement
  by 3.4-fold. On the root-squared scale the full model is at 0.81 (6.4-fold), the substrate-only structure model
  at 0.89 to 0.91 (8-fold), Borger's per-substrate model at 1.01 (10-fold), and the floor at about 0.70 (5-fold,
  inferred as the table says). The direct figure for the floor, the residual standard deviation of ENKIE's model,
  is in its Supplementary Table S1, **not read**.
- **The floor matters for sourced values too** (inferred). A single BRENDA Km for a pair carries that scatter between
  measurements (3.4-fold as a mean deviation, about 5-fold as a standard deviation), plus the roughly 10% of entries
  that do not match their papers. So a sourced K is not exact either; on the log scale it is about 1.3 to 1.4 times
  tighter than a per-substrate stand-in (0.70 against 0.89 to 1.01). A single sourced value is thus only modestly
  better than a stand-in, which bears on the weight of option (D) against (A) and (B) in 3.5.
- **Organism.** The sources are dominated by bacteria. Kroll's squared error on eukaryotes alone (0.64) matches the
  whole set's (0.65), and ENKIE finds the protein-level (organism-specific) share small. No source read tests human
  enzymes apart, or brain isoforms.
- **In vitro against in vivo** (not settled). Every Km above is an in vitro constant. In the cell a competitive
  inhibitor raises the half-maximal concentration to Km(1 + [I]/Ki) (Bennett), and Park finds inhibitors near their Ki.
  So the effective K of an edge in vivo is at or above the tabulated Km, by a factor no source read quantifies
  across enzymes.

### 3.3 What the error means for e = K / (K + S0)

Derivation (written out; computed in `saturation_km_class_and_binding_steps_2026-12-12_e_error.py`, output in the
`.txt` beside it). logit(e) = ln(K / S0). So an error of sd sigma in log10 K is an error of sigma ln 10 in logit(e),
the same at every e. In e itself:

| sd of log10 K | Stand-in | True e 0.05 | True e 0.2 | True e 0.5 | True e 0.8 | True e 0.95 |
|---|---|---|---|---|---|---|
| 0.70 | the pair, measured once (sigma inferred, 3.2) | 0.010 to 0.21 | 0.05 to 0.56 | 0.17 to 0.83 | 0.44 to 0.95 | 0.79 to 0.99 |
| 0.81 | best published predictor | 0.008 to 0.25 | 0.04 to 0.62 | 0.13 to 0.87 | 0.38 to 0.96 | 0.75 to 0.99 |
| 0.89 | substrate-only structure model (the lower end for a per-substrate stand-in) | 0.007 to 0.29 | 0.03 to 0.66 | 0.11 to 0.89 | 0.34 to 0.97 | 0.71 to 0.99 |
| 1.01 | per-substrate linear model, Borger (the upper end) | 0.005 to 0.35 | 0.02 to 0.72 | 0.09 to 0.91 | 0.28 to 0.98 | 0.65 to 0.995 |
| 1.17 | one global median | 0.004 to 0.44 | 0.02 to 0.79 | 0.06 to 0.94 | 0.21 to 0.98 | 0.56 to 0.996 |

(Each cell is the estimate at one standard deviation below and above; inferred arithmetic on the sigmas of 3.2, of
which 0.70 is itself inferred. The rows at 0.70 and 1.01 were computed by the same formula when the record was
corrected on 12 December 2026 and are in the correction's log; the saved `.txt` holds 0.53, 0.81, 0.89 and 1.17.)

What follows from it (inferred):

1. **Near e = 0.5 a class median says almost nothing.** The one-sd range covers most of (0, 1).
2. **Far from 0.5 it says which regime the edge is in.** With a per-substrate stand-in (0.89 to 1.01), a true e of
   0.05 or 0.95 is put on the wrong side of 0.5 in about 7 to 10% of cases, a true 0.2 or 0.8 in about 25 to 28%.
3. **The two ends differ in what is lost.** For an unsaturated edge (e near 1) the first-order gain is nearly right
   and what is uncertain is the ceiling K/S0, by the full fold error (8 to 10-fold for a per-substrate stand-in). For
   a saturated edge (e near 0) the gain itself, about K/S0, carries the full fold error.
4. **The falling branch amplifies it.** 9.81 note (2) gives the largest slope as 1/e² times the slope at rest: 400 at
   e 0.05, 25 at 0.2, 4 at 0.5. An 8-fold error in a small e is a 64-fold error in that ratio, a 10-fold error a
   100-fold one. So the contraction bound of note (2) would be set by the stand-in's error, not by physiology, on
   exactly the saturated edges.
5. **S0 adds its own error**, which this pass did not measure (the resting-concentration pass owes it). The two add in
   quadrature on the logit scale.

### 3.4 An alternative stand-in: a class value of the ratio S0/K (inferred; an option, not a finding)

e depends on K and S0 only through S0/K. The literature read measures that ratio's distribution directly, and it is
organised by exactly the classes 9.167 asks about:

| Class of edge | S0/K at rest | e implied | Source |
|---|---|---|---|
| ATP, NAD+ (and NADPH in Park) as substrate | typically above 10 | below about 0.1 | Bennett; Park |
| NADP+ | "not reliably saturating" | not fixed | Park |
| All sites measured, taken together | above 1 at two-thirds (mammalian line, yeast, E. coli, Park) to 83% (E. coli, Bennett) of sites; "typically 2 times" (Dourado) | about 0.33 at 2 | Park; Bennett; Dourado |
| Central carbon (glycolysis, TCA cycle, pentose phosphate) | within tenfold of 1 | about 0.1 to 0.9, centred near 0.5 | Bennett; Park |
| Degradative (nucleotide, nucleoside, amino acid catabolism) | below 1 at 19 of 26; below 0.1 at 14 of 26 | above 0.5; above 0.9 for half | Bennett |
| Inhibitor sites (Ki) | "near or below K_i" | e = Ki / (Ki + I0) about 0.5 or above. The edge's gain is -(1 - e), not -e (the falling form, 4.1 D4): magnitude about 0.5 or below, near zero for an inhibitor well under its Ki | Park |

The first row has no edge in the graph to land on. ATP, NAD+ and NADPH are currency metabolites
(`tag_currency_metabolites.py`), which receive the response and do not pass it on. The `cosubstrate_of` relation
carries other metabolites, the carriers of `cofactor_edges.py` (4.2), and no source read measures S0/K for those.

Against a median of K this has three properties. It needs no S0 for the edge, so it also answers 9.167's open point
about an edge with no sourced S0. It is a class by pathway role, which the Human-GEM subsystem field can supply for
metabolic reactions (engineering to confirm). And it is one number per class, set by rule, with no learned parameter.

Its limits are the same as the sources': growing cells in rich medium (E. coli, yeast, one mouse kidney line), not
brain at rest; Bennett's own caveat that measured metabolites are biased to abundant ones; and the two E. coli
samples disagree on how far above Km the typical pair sits (Dourado's "2 times" for dominant enzymes against
Bennett's 59% above tenfold, which counts the cofactor sites). **No source read measures S0/K in brain tissue.**

### 3.5 Options for the owner on the class (nothing is ruled here)

- **(A) Substrate median.** Where a pair has no Km, take the median Km of the same substrate at other enzymes, human
  first. Residual 8 to 10-fold by two proxies (a structure model and a per-substrate linear model, 3.2); the median's
  own residual is measured by no source read. It can be measured from Kroll's public tables (engineering; the
  repository was closed to this machine on 12 December 2026) or read from ENKIE's Table S1. One method across edges,
  in line with the uniform-method rule. Where the substrate has no
  Km at all, the edge has no K.
- **(B) ENKIE's hierarchy as the stand-in**: a published multilevel estimate from substrate, EC-reaction and protein
  family, with a predicted uncertainty per value. Residual about 7-fold and known per edge. It is a fitted model of
  a third party, not a median, and its licence and its Table S1 are to be read first.
- **(C) A class value of S0/K by pathway role** (section 3.4). Sets e directly; needs neither K nor S0 on the edge.
  Coarser than (A) where S0 is sourced, and its values come from non-neural growing cells.
- **(D) No stand-in: an edge with no sourced K stays linear**, as an edge with no sourced S0 does in 9.167. It adds
  nothing unsourced; the mixed model is disclosed, as note (3) of 9.81 already said.
- **A screen that can be combined with (A) or (B)** (inferred from 3.3): apply the stand-in only where it settles the
  regime, for example where S0 is more than tenfold from the stand-in K, and leave the edge linear otherwise.

The physiological version is the pair's own constant in the tissue. All four fall short of it for want of data, not
for a numerical reason; under the modelling rule the choice among them is a sourcing choice to record, with the
residual error of the option chosen.

## 4. (c2) Which edges are single binding steps

### 4.1 When a Michaelis-Menten or Hill map is the physiology (derivations written out and checked)

Checks: `saturation_km_class_and_binding_steps_2026-12-12_derivation_checks.py`, output in the `.txt` beside it.

- **One site, one step, rate rising with the ligand.** A rate or an occupancy proportional to S / (K + S) gives 9.81
  note (2)'s map exactly, with e = K / (K + S0). This covers a Michaelis-Menten enzyme at fixed co-substrates and a
  ligand at one site.
- **D4. One site, one step, rate falling with the ligand (derived when the record was corrected, 12 December 2026;
  checked numerically, log of the corrections, step 5).** A rate proportional to the unoccupied fraction K / (K + I),
  with I = I0 (1 + x) and e = K / (K + I0), gives v / v0 = 1 / (1 + (1 - e) x), so the fractional change is
  g(x) = -(1 - e) x / (1 + (1 - e) x). Its gain at rest is -(1 - e), its floor is -1 as the ligand rises, and its
  ceiling I0 / K is reached as the ligand falls to zero. This is not note (2)'s map with the sign turned, whose gain
  would be -e: the two agree only at e = 0.5. A ligand well under its K (e near 1) barely moves the rate; one well
  above it (e near 0) has gain near -1. With a substrate competing at the same site, v = V S / (Km (1 + I / Ki) + S),
  the gain is -(I0 / Ki) / (1 + I0 / Ki + S0 / Km), smaller again.
- **D5. A reversible step's response to its product (derived from the reversible Michaelis-Menten rate law; no
  source was read for it).** For v = (Vf S / Ks - Vr P / Kp) / (1 + S / Ks + P / Kp), the elasticity to the product
  is -r / (1 - r) - (P / Kp) / (1 + S / Ks + P / Kp), where r = (Vr P / Kp) / (Vf S / Ks) is the mass-action ratio over
  the equilibrium constant. The first term is thermodynamic, holds no binding constant and grows without bound as
  the step nears equilibrium (r near 1); the second is the binding term, at most 1 in size.
- **D1. Hyperbolic steps in series stay hyperbolic, with another constant.** If y = x / (x + K1) and
  z = y / (y + K2), then z = zmax x / (x + K) with zmax = 1 / (1 + K2) and K = K1 K2 / (1 + K2), which is below K1
  (checked to 6e-16). So a chain of saturable steps can be one Michaelis-Menten edge, but its K is a property of the
  chain and lies below the binding constant. Pharmacology knows this as receptor reserve: Black and Leff 1983 build
  agonism from hyperbolic occupancy followed by hyperbolic transduction, and Buchwald 2019 states that a cascade of
  such functions "can be represented by a single hyperbolic-type response function" and cites the calcitonin receptor,
  "where 20% occupancy already produces close to 100% response".
- **D3. Cooperative steps.** A Hill rate S^n / (K^n + S^n) has elasticity at rest e_n = n K^n / (K^n + S0^n) and
  map f(x) = (1 + x)^n (1 + h) / (1 + h (1 + x)^n) - 1 with h = (S0 / K)^n (checked). e_n exceeds one whenever
  S0 < K (n - 1)^(1/n): at n = 2 below S0 = K, at n = 4 below 1.3 K. A Hill edge resting below its K amplifies.
- **Steepness without a cooperative site.** A cycle of covalent modification whose two enzymes are saturated responds
  as steeply as "allosteric proteins with high Hill coefficients" (Goldbeter and Koshland 1981), and three kinase
  tiers in series gave "a Hill coefficient of 4-5" although no enzyme "in the cascade were regulated cooperatively"
  (Huang and Ferrell 1996; measured in Xenopus oocyte extracts, see the preparation note in 4.3). So a multi-step
  edge is not bounded by n = 1.
- **A bound for promoters.** For n transcription-factor sites at thermodynamic equilibrium the sharpest response is
  "the Hill function with the Hill coefficient n"; energy expenditure can exceed it (Estrada et al. 2016, abstract).

### 4.2 The relation types, one by one

Read from the code on 12 December 2026; no v5 graph was available to count edges. "MM" is the map of 9.81 note (2).
The class column answers the question asked: **one** binding step, **series** of steps, or **none** (a count, a
composition or a physical law with no binding). The form column, added when the record was corrected on 12 December
2026, says which map the physiology gives, since one step does not settle it: **rising** is note (2)'s map, gain e;
**falling** is D4 of 4.1, gain -(1 - e); the other entries say why neither applies. The form column is derived or
inferred throughout; no source read gives a map per relation.

| Relation (where defined) | What the edge is | Class | Form of the map | What a saturating map would need |
|---|---|---|---|---|
| `substrate_of` metabolite -> reaction | a substrate binding its enzyme or carrier | **one** | rising | Km of the pair; MM, or Hill where the enzyme is cooperative. For a transport reaction the Km is the carrier's for that solute at fixed co-ions (4.3) |
| `cosubstrate_of` carrier metabolite -> reaction (`cofactor_edges.py`) | a carrier supplying a reaction. By name: the biopterins, quinones, cytochromes, thioredoxins, ferredoxins, ascorbate, lipoamide, the acyl carrier protein, B6 and the folates. By the recurring-pair clause: PAPS, 2-oxoglutarate or glutamate in a transamination, aminoacyl-tRNA. Not ATP or NAD+: those are currency metabolites (`tag_currency_metabolites.py`), which the pair clause skips and which pass no response on | **one** | rising | Km for the carrier. No source read measures S0/K for these carriers. The saturation the sources report (3.4) is for ATP, NAD+ and NADPH and does not transfer to them, so e here is **not settled** |
| `cofactor_of` metabolite -> gene (BRENDA, manganese) | a cofactor binding its enzyme | **one** | rising | Km or Ka of the pair |
| `activates`, `inhibits` metabolite -> gene (BRENDA) | an effector at an enzyme's regulatory or active site | **one** | `activates`: rising, with e = Ka / (Ka + A0). `inhibits`: **falling**, with e = Ki / (Ki + I0); smaller again where a substrate competes (D4) | Ka or Ki. Park finds inhibitor sites near or below Ki at rest, so e is near 0.5 or above and the `inhibits` gain, -(1 - e), is of magnitude 0.5 or below |
| `activates` ligand -> receptor activation node RCPT_ (`neurotransmission_regulation.py`) | transmitter occupying its receptor | **one** for a G-protein-coupled receptor's binding; **series** for a ligand-gated channel's opening (two binding steps then gating, 4.3) | rising with Kd for the receptor's binding; a Hill map (D3) for the channel | Kd, or the EC50 and Hill coefficient of the channel |
| `binds`, `targets` compound -> protein | a compound at its target | **one**, and already saturated as occupancy at the input (amendment item 29) | none at the edge; occupancy is the input | nothing further at the edge |
| `sequesters` carrier -> compound | plasma protein binding a compound | **one** (per site) | **falling** in the carrier: free fraction Kd / (Kd + C), so gain -(1 - e) with e = Kd / (Kd + C0), C0 the carrier's free sites. A tightly bound compound (C0 far above Kd) has gain near -1 | the binding constant and the carrier's concentration; saturable only where the compound approaches the carrier's concentration |
| `clears` enzyme -> compound | a clearing enzyme acting on a compound | **one**, but the step's constant sits on the edge's target, which the enzyme consumes (section 5.1) | no map on this edge: rate is proportional to enzyme amount, so the source has no binding constant. The Km is the target's and enters as the consumer law of 5.1. While clearance is first order the compound's level goes as 1 / (1 + x) in the enzyme (inferred: level = input / (k E)) | the enzyme's Km for the compound against its unbound concentration |
| `oxidatively_modifies` oxidant -> gene | an oxidant reacting with a protein thiol or metal centre | **none**: a bimolecular reaction, first order in the oxidant, with no binding equilibrium | linear (first order) | no Km; it saturates only when the target is fully modified, which is the floor or the ceiling of the target |
| `binds` protein - protein (OmniPath, undirected) | complex formation | **one** step, but two-sided: either partner can be limiting | neither one-sided form | Kd and both concentrations; not the one-sided MM map |
| `activates`, `inhibits` gene -> gene (OmniPath, curated) | signalling between proteins: phosphorylation, proteolysis, scaffolding | **series** in general (enzyme on protein substrate, often in cycles) | none sourced; a Hill map only from a concentration-response of the pair | a concentration-response of the pair, not a binding constant; may be steeper than n = 1 (4.1) |
| `couples_primary`, `couples_secondary` receptor -> G alpha | activated receptor catalysing nucleotide exchange | **series** (catalytic, one receptor turns over many G proteins) | none sourced; hyperbolic with the cascade's own constant (D1) | a concentration-response; reserve lowers the midpoint (D1) |
| `g_alpha_regulates_effector` G alpha -> effector | GTP-bound alpha subunit binding its effector | **one** binding step in principle | rising in the effector's occupancy by the subunit. The edge is signed (+1 Gs, -1 Gi/o in `build_physiology_graph.py`); at -1 the falling form would apply if occupancy inhibits fully, which was neither read nor derived for the cyclase | a Kd for the pair; none was read in this pass |
| `regulates_release` RCPT_ node -> release reaction | receptor to G protein to channel or release machinery | **series** | none sourced | a concentration-response of release against agonist |
| `regulates_transcription_of` gene -> gene (CollecTRI) | factor binding, co-factor recruitment, initiation, and then the target's mRNA and protein | **series** | none sourced; a repressing edge would follow a falling form, not note (2)'s map with the sign turned (inferred from D4) | a dosage-response of the target; n sites allow a Hill coefficient up to n at equilibrium (4.1) |
| `encodes` gene -> protein | transcription, translation, degradation | **series**, with no binding constant | linear | none; linear in 9.81 note (3) |
| `catalyzed_by` gene -> reaction (and `catalyzes_reverse_transport`, a relation name `reactome_import.py` takes as a parameter; seen in `tests/test_reactome_import.py`) | enzyme amount setting Vmax | **none** (rate is proportional to enzyme at fixed substrate) | linear | none; linear is the physiology while the substrate is not depleted |
| `member_of` gene -> complex or activation node | composition | **none** (a count; the limiting-member question is 9.168's) | none | none |
| `product_of`, `coproduct_of` reaction -> metabolite | flux into a pool | **none** (stoichiometry) | linear | none |
| `depletes_substrate` reaction -> substrate (derived, -1) | flux out of a pool | **none** on the edge; with `substrate_of` it forms the consumer loop of section 5.1 | linear on the edge | none on this edge |
| `product_opposes` product -> reversible reaction (derived, -1) | mass action backwards | **one** for the binding term only, where the enzyme binds its product; the thermodynamic term has no binding step | neither: elasticity -r / (1 - r) - (P / Kp) / (1 + S / Ks + P / Kp) (D5). Near equilibrium the thermodynamic term governs and is unbounded. Built as linearised mass action (`build_physiology_graph.py`) | the product's Kp, the substrate's Ks and the mass-action ratio r; no source was read for this row |
| `changes_ion_pool`, `changes_membrane_potential` reaction -> pool or potential | charge and ion bookkeeping | **none** | linear | none |
| `driving_force` pool or potential -> pore reaction | electrodiffusion (Nernst, Goldman-Hodgkin-Katz) | **none**; nonlinear, but not a saturation | the electrodiffusion law itself | none of this form |
| `voltage_gates` potential -> pore reaction | a voltage sensor's Boltzmann distribution | **none** (no ligand); sigmoid in voltage | a Boltzmann function of voltage | a half-activation voltage and slope, not K and S0 |
| `changes_redox_pool`, `produces_oxidant` reaction or gene -> pool or oxidant | flux into or out of a pool | **none** | linear | none |
| `redox_capacity` pool -> reaction | glutathione or NADPH as a reaction's substrate | **one** | rising | Km of the reaction for glutathione or NADPH |

Readings (inferred from the table):

- **Note (3) of 9.81 holds as a list of binding steps, with seven additions.** Its list (`substrate_of`,
  `cofactor_of`, metabolite `activates` and `inhibits`, transport reactions) is right. The table classes as one step
  seven relations or edges that note (3) does not name: `cosubstrate_of`, `redox_capacity`, the ligand edge into the
  RCPT_ node of a G-protein-coupled receptor, `g_alpha_regulates_effector` (in principle; no constant was read),
  `sequesters`, `clears` and `product_opposes`. Protein-protein `binds` is one step as well, but two-sided.
- **One step does not settle the map (derived, D4 and D5 of 4.1).** Note (2)'s map is for a rate that rises with its
  ligand. Among the one-step relations it applies as written to `substrate_of`, `cosubstrate_of`, `cofactor_of`,
  metabolite `activates`, `redox_capacity` and the ligand edge of a G-protein-coupled receptor. Metabolite `inhibits`
  and `sequesters` take the falling form, whose gain is -(1 - e). Note (2)'s map with the sign turned would give an
  inhibitor well under its Ki a gain near one where the physiology gives near zero, and a tightly bound compound a
  gain near zero where the physiology gives near one. `clears` holds its constant on the target, as a consumer.
  `product_opposes` is governed near equilibrium by a thermodynamic term, and no source was read for it.
- **`regulates_transcription_of` is not without a binding constant; it is several steps.** Note (3) lists it as
  linear for having none. The factor does bind DNA, but the edge runs to the target gene's product through
  recruitment, initiation and turnover, so no single K describes it. Measured dosage responses are often nonlinear:
  in K562 cells "many responses to dosage changes of these three TFs are nonlinear, including non-monotonic
  behaviours" (Domingo et al. 2026, abstract), while for SOX9 "most targets ... are poorly sensitive to dosage
  variation" (Veitia and Birchler 2026, citing Naqvi et al.; a search excerpt). Linear stays a defensible first
  order; a Hill edge would need a dosage-response per pair, which exists for few pairs.
- **The signalling relations are where a sourced Michaelis-Menten edge is least justified.** For `couples_*`,
  `regulates_release` and protein `activates`/`inhibits`, a binding constant is the wrong K (D1) and n = 1 is not
  assured (4.1).

### 4.3 Kinetics of representative cases

The preparation rule: where HEK-cell (or other mammalian-cell) and oocyte values differ, the mammalian-cell value is
used and the oocyte value is recorded beside it.

| Case | Preparation | Constants | Hill coefficient | Source |
|---|---|---|---|---|
| **Transporter**: EAAT1, EAAT2, EAAT3, L-glutamate | transfected mammalian cells, radiolabel uptake | Km 48, 97, 62 µM | fitted as Michaelis-Menten | Arriza et al. 1994 (abstract and a search excerpt) |
| the same | Xenopus oocytes, voltage clamp | Km 18 to 28 µM (recorded beside; the two also differ in method) | | Arriza et al. 1994 |
| EAAT2 splice variant GLT-1c, glutamate | mammalian cells, whole-cell patch clamp at -120 mV | Km 9.6 ± 0.3 µM | 1.2 ± 0.04 | Schneider et al. 2013 (search excerpt; full text not obtained) |
| EAAT5, glutamate | the same | Km 24.7 ± 0.4 µM | 0.9 ± 0.01 | the same |
| GLT-1 stoichiometry | CHO cells | 3 Na+ and 1 H+ in, 1 K+ out per glutamate | so not hyperbolic in Na+; the Na+ Hill coefficient was **not read** | Levy, Warr, Attwell 1998 (abstract) |
| Dopamine transporter, dopamine | intact rat striatum, voltammetry | Km "approximately 0.2 microM" | Michaelis-Menten model | Wu et al. 2001 (abstract) |
| **Channel, ligand gating**: GABA-A, the isoforms thought to occur in the CNS | HEK293, whole cell, one method | EC50 0.17 µM (α6β3γ2, α6β3δ) to 12.5 and 13.4 µM (α3β3γ2, α2β3γ2); α1β2γ2 6.6 µM | fitted, **not printed** | Mortensen, Patel, Smart 2012 (full text) |
| GABA-A α1β2γ2 | HEK293 (an earlier study) | EC50 17.4 µM | | Verdoorn 1994 (abstract) |
| GABA-A, oocytes | Xenopus oocytes | EC50 "higher overall by ∼2-3-fold" than HEK (recorded beside) | | Mortensen et al. 2012, citing Hadingham et al. 1993 |
| GABA-A α1β2γ2S and α3β3γ2S, mechanism | HEK293, single channel | "two sequential binding steps, followed by three conducting and three nonconducting configurations"; GABA Kd about 19 µM and 2.6 µM | two sites, so above 1 is expected; the value was not found in the text searched | Keramidas and Harrison 2009 (full text) |
| **Receptor activation** (G-protein coupled) | general | response is hyperbolic in occupancy; midpoint below Kd by the transducer ratio | 1 in the base model | Black and Leff 1983 (abstract); Buchwald 2019 (full text) |
| Dopamine receptors against resting dopamine | striatum | D2 high-affinity state 10 nM, D1 low-affinity state 1 µM, against 10 to 20 nM at rest ("in vivo evidence for this is still lacking") | | Sulzer, Cragg, Rice 2016 (full text) |
| **Enzyme on substrate**: hexokinase, glucose | purified from rat brain | Km 0.067 mM | | Kapoor et al. 1989 (abstract) |
| Signalling cascade (three kinase tiers) | Xenopus oocyte extracts; **no mammalian-cell value was read** | | 4 to 5 | Huang and Ferrell 1996 (abstract) |
| **Transcription factor on a promoter** | theory; K562 cells for dosage | no K per pair | up to the number of sites at equilibrium; measured responses range from flat to non-monotonic | Estrada et al. 2016; Domingo et al. 2026 (abstracts) |

Readings:

- **Transporters are Michaelis-Menten in their organic substrate** (measured: Hill 0.9 to 1.2 for glutamate), so
  `substrate_of` into a transport reaction takes the MM map with the carrier's Km. In the co-transported ion they are
  not (three Na+ per cycle), which matters only if a perturbation moves that ion.
- **Ligand-gated channels are not one binding step** (measured: two sequential bindings, then gating). Their edge
  takes a Hill map with the channel's EC50 and coefficient, not a Kd. The EC50 varies 80-fold across GABA-A isoforms
  in one preparation, so one K per receptor family would be wrong by that much; it has to be per isoform.
- **The preparation changes the constant, and in both directions.** Oocyte EC50s for GABA-A are 2 to 3 times the
  HEK values; oocyte Km for the EAATs is about 2 to 5 times *below* the mammalian-cell uptake value, with a different
  assay. The uniform-method rule applies as written: HEK or mammalian-cell values across the receptors or carriers
  compared, oocyte values beside them.
- **Not settled by what was read**: Hill coefficients of GABA-A, NMDA, nicotinic, glycine and 5-HT3 receptors in
  HEK cells (the papers fit them; the values are in figures or tables I did not reach); the Na+ dependence of the
  EAATs; any Kd for a G alpha subunit at its effector; Km and Hill values for calcium-binding steps (9.81 note (4)
  names calcium as the likeliest case for the nonlinear map).

## 5. Q17, the remainder

### 5.1 Which nodes are set against a saturable consumer

**The criterion (D2, derived and checked).** A pool S produced at rate v and consumed by a Michaelis-Menten step V S /
(K + S) rests at load rho = v0 / V = S0 / (K + S0) = 1 - e, where e is the elasticity of the consuming edge. Its
response to production has slope 1 / (1 - rho) = 1 / e at rest, and no steady state exists once production exceeds V.
So the settle-point record's node whose level is set against a saturable consumer is the same fact as a node whose
dominant consuming edge has a small e, read from the pool's side. Three conditions make a node one of these:

1. one consumer (or a few with similar Km) carries most of the pool's removal;
2. the pool's resting level is at or above that consumer's K (rho at or above 0.5);
3. production is set upstream and does not itself fall as the pool rises.

Whether the decided round reproduces the slope 1/e from an edge map on `substrate_of` together with the derived
`depletes_substrate` edge, or needs the consumer law's inverse as a separate form, is mathematics for the
settle-point analysis and is **not answered here**.

**What the sources say for particular pools.**

| Pool | Dominant consumer | S0 against K | Load rho | Set against a saturable consumer? | Kind |
|---|---|---|---|---|---|
| Extracellular dopamine, striatum | dopamine transporter | 10 to 20 nM at rest (Sulzer 2016) against Km about 0.2 µM (Wu 2001) | about 0.05 to 0.09 | **No** at rest: the consumer is first order. After a single pulse (100 to 400 nM) rho reaches 0.33 to 0.67, and uptake blockade or sustained release moves it further | measured values, inferred rho |
| Extracellular glutamate | EAAT2 and the other EAATs | "near 25 nM" in slice (Herman and Jahr 2007; reported values "range up to 4 microM") against Km 10 to 97 µM | below 0.003 at 25 nM; 0.04 to 0.3 at 4 µM | **No** at rest | measured values, inferred rho |
| Extracellular GABA against its receptors (not a consumer; for scale) | | 20 to 500 nM against EC50 0.17 to 13 µM (Mortensen 2012) | | the high-affinity extrasynaptic isoforms sit near their EC50, the synaptic ones far below | measured |
| Brain glucose | hexokinase 1 | Km 0.067 mM (Kapoor 1989); "unlike hexokinase 1, HK2 is not saturated at euglycemia" (Blazey 2025, a simulation in a human PET study) | high | **Yes by condition 2**, with a qualification: inhibited by glucose-6-phosphate and nucleotides to "3 to 5% of the uninhibited rate", the enzyme "responds to changes in glucose concentration" (Purich and Fromm 1971). Brain glucose concentration itself was **not read** in a source | measured Km, inferred load |
| ATP, NAD+ | their many consumers | typically above 10 Km (Bennett; Park) | above 0.9 at each site | Condition 2 holds at nearly every consuming site, condition 3 does not: demand, not supply, sets their turnover, and the build tags them as currency metabolites, which receive the response and do not pass it on (`tag_currency_metabolites.py`; the module docstring of `linear_response_encoder.py`) | measured ratio, inferred reading |
| Metabolites of biosynthetic pathways in general | their dominant enzyme | S0 above Km at two-thirds of sites; about 2 Km typical (Park; Dourado) | about 0.67 | **Often**: a slope of 1/e near 3 at the typical ratio, if condition 1 holds. Bennett says as much: insensitivity of flux to substrate "could potentially lead to large swings in metabolite concentrations" | measured ratio, inferred slope |
| Substrates of degradative enzymes | the degrading enzyme | below Km at 19 of 26 (Bennett) | below 0.5 | **No** | measured |
| A compound against its clearing enzyme (`clears`) | the clearing enzyme | not read in this pass | | Not settled here; it is the clearing-enzyme pass's question (`clearing_enzyme_coverage_2026-12-08.md`) | not settled |

**Not settled by what was read**: brain values of S0 for intracellular metabolites (so every row from Bennett, Park
and Dourado is from growing non-neural cells); which pools have a single dominant consumer in the graph (needs the
v5 graph and the Km mapping); serotonin and noradrenaline against their transporters; monoamines against monoamine
oxidase; tryptophan and tyrosine against their hydroxylases; acetylcholine against acetylcholinesterase. The list of
nodes is therefore a by-product of the two passes 9.167 already owes (Km mapped to edges, S0 per node): a node
qualifies when its largest consuming edge has e below about 0.5.

### 5.2 Whether mutually repressing pairs operate near their floor

**What the graph's inputs hold (measured on an input file, 12 December 2026; not a graph count).** The pinned
CollecTRI file (`data/raw/omnipath/collectri_interactions.tsv`, sha256 17047c17...), read with the build's own sign
rule (`interaction_sign`, `expand_complex`), holds 47,640 directed gene pairs, 8,003 of them only negative, 914 pairs
regulated in both directions, and **65 mutually negative pairs** (script and full list beside this record:
`saturation_km_class_and_binding_steps_2026-12-12_collectri_mutual_repression.py` and `.txt`). The v5 build may drop
some (decision 9.76 removes factors the expression sources place nowhere). Mutual `inhibits` pairs among OmniPath's
protein edges were not counted.

**What sources say.**

- *GATA1 and PU.1 (SPI1), one of the 65.* Continuous single-cell imaging of both proteins through differentiation
  found dynamics "incompatible with the assumption that stochastic switching between PU.1 and GATA1 precedes and
  initiates" the lineage decision; the factors "are only executing and reinforcing lineage choice once made" (Hoppe
  et al. 2016, abstract). So the textbook case does not rest at a co-expressed balance point from which a switch is
  thrown: in a committed cell one partner is already low.
- *The mathematics the question came from* (the settle-point record, R16): with Michaelis-Menten edges a loop of two
  repressions has its second stable state at (-1, 1.9), that is, with one partner at its floor.

**Reading (inferred; not sourced beyond the one pair).** The 65 pairs fall into two visible groups. Many are
lineage or developmental antagonists (GATA1-SPI1, GATA2-SPI1, PAX5-PRDM1, BCL6-PRDM1, BCL6-IRF4, ARX-PAX4,
CDX2-POU5F1, GRHL2-ZEB1, NEUROD1-SOX2, FOXD1-FOXG1). If they behave as GATA1 and PU.1 do, then in a differentiated
cell class the losing partner is already near its floor at rest. The floor then matters in one direction only: the
low partner cannot fall further, and the high partner's fall would release it. Others are antagonists co-expressed in
adult tissue, most involving the glucocorticoid receptor (NR3C1 with RELA, NFKB1, JUN, FOS, TP53, ESR1, HES1, NR4A1).
For those, textbook pharmacology describes mutual interference between the proteins rather than each repressing the
other's gene, with both present well above zero; I read no source for that in this pass, and it is offered as the
thing to check, not as a finding.

**Not settled**: where any of the 65 pairs rests in the brain cell classes the graph uses. The expression inputs the
build already holds (HPA, the Siletti cluster aggregate) could answer the factual part, whether both partners of a
pair are expressed in a class or one is near zero, as engineering on pinned files; interpreting it is research.

## 6. What no source read settles

1. The standard deviation of Km within each level of a nested classification (substrate, EC-reaction, protein
   family, protein). ENKIE's Supplementary Table S1 holds it. Europe PMC's supplementary archive for PMC11588206
   carries only a figure and a LaTeX auxiliary file. The publisher's article page refused the reader on 12 December
   2026 (HTTP 403), when the record was corrected. The same table holds the residual standard deviation, which is
   the direct measurement of the floor that 3.2 infers as about 0.70.
2. Bar-Even et al. 2011's own Km distributions by class (full text not open; the ACS page was not requested). The
   route is the owner's PDF or a library copy.
3. Whether Km's predictability differs for human enzymes or brain isoforms.
4. The factor by which competing metabolites raise the effective K in vivo.
5. S0/K for any brain metabolite; every saturation ratio here is from E. coli, yeast or one mouse kidney line.
6. Hill coefficients in HEK cells for the ligand-gated channels, the Na+ dependence of the glutamate transporters,
   a Kd for any G alpha subunit at its effector, and constants for calcium-binding steps.
7. A mammalian-cell value for the steepness of a kinase cascade (the 4 to 5 is from oocyte extracts).
8. Where the 65 mutually negative pairs rest in brain cell classes, and whether the glucocorticoid receptor pairs are
   repression of each other's gene at all.
9. Which pools have one dominant consumer in the v5 graph (no graph to read).
10. The residual of a plain per-substrate median of Km (option A). The two figures given for it are proxies (3.2).
    Kroll's public tables would give it by a leave-one-out median; their repository was closed to this machine on
    12 December 2026 (HTTP 403 from two addresses on github.com, read as the proxy's answer).
11. S0/K for the carriers that `cosubstrate_of` holds (biopterins, quinones, B6, folates and the rest).
12. A sourced treatment of a reversible step's response to its product (`product_opposes`); D5 is derived, not read.

Fetch outcomes are in the progress log. Europe PMC's full-text service did not serve 12 of the 18 articles requested
(HTTP 500, 502 or 503, or a timeout): ten of them on two or more tries, two on a single try. By the standing rule
these are transient and not refusals. Three of the twelve were then read in full text by the PubMed connector (Park,
Bennett, Sulzer) and five in abstract. Two are named in rows above as unread in full text: Schneider et al. 2013
(PMC3894357) and Lagrange et al. 2018 (PMC6138284), each tried once. The connector returned an empty full text for
Simpson et al. 2007 (PMC2094104), and Ferrell and Ha's three reviews (PMC4214216, PMC4254632, PMC4435807) were not
read beyond two abstracts; nothing here relies on any of the four.

## 7. Questions for the owner

1. **The class for a missing Km** (9.167 leaves it open). Options A to D of section 3.5: (A) the substrate's median Km
   across other enzymes, residual about 8 to 10-fold by two proxies, the median's own residual not yet measured; (B)
   ENKIE's published multilevel estimate, about 7-fold with an uncertainty per edge; (C) a class value of the ratio
   S0/K by pathway role, which sets e without K or S0; (D) no stand-in, the edge stays linear. Which, or which
   combination?
2. **A screen on the stand-in.** Should a stand-in K be used only where it settles the regime (for example S0 more
   than tenfold from it), and the edge left linear otherwise? Near e = 0.5 a class median carries almost no
   information (section 3.3).
3. **Edges with no sourced S0.** Option (C) would give such edges an e by rule from their pathway role. Does that
   count as "a value for a group" in 9.167's sense, to be stated with the spread, or should those edges stay linear?
4. **Sourced K values carry scatter of their own** between measurements of the same pair: 3.4-fold as a mean
   deviation (measured), about 5-fold as a standard deviation (inferred), against 8 to 10-fold for a per-substrate
   stand-in. So a single sourced value is only modestly tighter than a stand-in. Where BRENDA holds several values
   for a pair, is the rule the geometric mean of human values (the uniform choice), with the range recorded beside
   it? And should the direct figure (ENKIE's Table S1) be read before a number for the floor is relied on?
5. **Which relations take an edge map, and of which form.** Section 4.2 sorts them. Proposed for ruling, each on its
   own: (i) note (2)'s map for the one-step relations whose rate rises with the ligand: `substrate_of`,
   `cofactor_of`, metabolite `activates`, `cosubstrate_of`, `redox_capacity` and the ligand edge into the activation
   node of a G-protein-coupled receptor; (ii) the falling form of D4, g(x) = -(1 - e) x / (1 + (1 - e) x), for
   metabolite `inhibits` and `sequesters`, in place of note (2)'s map with the sign turned; (iii) no edge map for
   `clears` (its constant enters on the compound node as a consumer, question 7) or for `product_opposes` (left as
   linearised mass action until a source is read for the reversible step); (iv) `g_alpha_regulates_effector` left
   linear until a constant is sourced for the subunit at its effector; (v) ligand-gated channel activation as a Hill
   edge with a per-isoform EC50 and coefficient from HEK cells; (vi) the multi-step signalling and transcription
   relations left linear unless a concentration-response is sourced for the pair. Accept, change, or decide relation
   by relation?
6. **`regulates_transcription_of`.** Note (3) of 9.81 calls it linear for having no binding constant. This pass
   reads it as several steps in series whose measured dosage responses are often nonlinear, with no constant per
   pair to source. Keep it linear and disclose, or queue a pass on the dosage-response data that exist (for example
   the SOX9 and K562 titrations)?
7. **Saturable consumers.** The criterion reduces to the consuming edge's e (load rho = 1 - e, slope 1/e). Should
   the list of such nodes simply be generated from the Km and S0 tables once those passes are done, with no separate
   pass? And is the mathematical question (whether an edge map with the depletion edge already yields the slope 1/e
   at the fixed point) one for the settle-point analysis to answer first?
8. **Mutually repressing pairs.** Would the owner like the expression of the 65 CollecTRI pairs tabulated per cell
   class from the pinned HPA and Siletti files (engineering), so that "near the floor" can be read per pair?
9. **Full texts and data to supply or approve a route for**: Bar-Even et al. 2011 (ACS, not open), ENKIE's supplement
   (the publisher's site, which refused the reader on 12 December 2026), Kroll's data repository on github.com
   (closed to this machine), and Schneider et al. 2013 and Lagrange et al. 2018 if Europe PMC keeps failing (PubMed
   Central holds both).

## 8. Works relied on, with the copy read

Licences are unverified and no bibliography entry is written; both are for an Opus pass. The identifiers below are
from PubMed's converter or the search results; authors, volumes and pages are as I hold them and are to be taken
from the PubMed record when the entries are built. Saved copies are in the
pass folder `.../scratchpad/fable_queue_1212/SAT-C_pages/` (outside the repository), each with address, time and
SHA-256; file names are given by their first characters. "Excerpts file" is
`abstracts_and_search_excerpts_2026-12-12.txt` there (sha256 7b8ff9b6... at step 18; appended since).

Full text read:

| Work | Identifiers | Copy read |
|---|---|---|
| Kroll A, Engqvist MKM, Heckmann D, Lercher MJ. Deep learning allows genome-scale prediction of Michaelis constants from structural features. PLoS Biol 2021;19:e3001402 | PMID 34665809; PMC8525774; doi 10.1371/journal.pbio.3001402 | Europe PMC XML, `65a1dbc2...txt` |
| Gollub MG, Backes T, Kaltenbach HM, Stelling J. ENKIE: a package for predicting enzyme kinetic parameter values and their uncertainties. Bioinformatics 2024;40:btae652 | PMID 39495107; PMC11588206; doi 10.1093/bioinformatics/btae652 | Europe PMC XML, `cc6053a1...txt`; supplement archive `743e7ea0...txt` (no tables in it) |
| Dourado H, Mori M, Hwa T, Lercher MJ. On the optimality of the enzyme-substrate relationship in bacteria. PLoS Biol 2021;19:e3001416 | PMID 34699521; PMC8547704; doi 10.1371/journal.pbio.3001416 | Europe PMC XML, `d24cb34e...txt` |
| Park JO et al. Metabolite concentrations, fluxes and free energies imply efficient enzyme usage. Nat Chem Biol 2016;12:482-9 | PMID 27159581; PMC4912430; doi 10.1038/nchembio.2077 | PubMed connector full text (author manuscript), `PMC4912430_7f2f178e...json` |
| Bennett BD et al. Absolute metabolite concentrations and implied enzyme active site occupancy in Escherichia coli. Nat Chem Biol 2009;5:593-9 | PMID 19561621; PMC2754216; doi 10.1038/nchembio.186 | PubMed connector full text (author manuscript), returned inline; passages relied on saved word for word in `PMC2754216_excerpt_bennett2009.txt` |
| Mortensen M, Patel B, Smart TG. GABA potency at GABA(A) receptors found in synaptic and extrasynaptic zones. Front Cell Neurosci 2012;6:1 | PMID 22319471; PMC3262152; doi 10.3389/fncel.2012.00001 | Europe PMC XML, `17587f3f...txt` |
| Keramidas A, Harrison NL. The activation mechanism of α1β2γ2S and α3β3γ2S GABAA receptors. J Gen Physiol 2010;135:59-75 (online December 2009) | PMID 20038526; PMC2806416; doi 10.1085/jgp.200910317 | Europe PMC XML, `50ee5f39...txt` (searched, not read end to end; the quotation is from its abstract) |
| Buchwald P. A receptor model with binding affinity, activation efficacy, and signal amplification parameters for complex fractional response versus occupancy data. Front Pharmacol 2019;10:605 | PMID 31244653; PMC6580154; doi 10.3389/fphar.2019.00605 | Europe PMC XML, `dbcf1c95...txt` (searched, not read end to end) |
| Sulzer D, Cragg SJ, Rice ME. Striatal dopamine neurotransmission: regulation of release and uptake. Basal Ganglia 2016;6:123-48 | PMID 27141430; PMC4850498; doi 10.1016/j.baga.2016.02.001 | PubMed connector full text (author manuscript), `PMC4850498_PMC2094104_pubmed_tool.json` (searched, not read end to end) |

Abstract or search excerpt only (each quotation is in the excerpts file):

| Work | Identifiers | Copy read |
|---|---|---|
| Bar-Even A et al. The moderately efficient enzyme: evolutionary and physicochemical trends shaping enzyme parameters. Biochemistry 2011;50:4402-10 | PMID 21506553; doi 10.1021/bi2002289 | PubMed abstract; BioNumbers BNID 111413, which quotes p. 4403 (`967d89ae...html`). PubMed's abstract prints the kcat as "~0 s(-1)", a typographic loss |
| Borger S, Liebermeister W, Klipp E. Prediction of enzyme kinetic parameters based on statistical learning. Genome Inform 2006;17(1):80-7 | PMID 17503358 | PubMed abstract. A conference series; its review status was not checked, and each claim cited to it here is also carried by Kroll et al. 2021 |
| Huang CY, Ferrell JE. Ultrasensitivity in the mitogen-activated protein kinase cascade. PNAS 1996;93:10078-83 | PMID 8816754; PMC38339; doi 10.1073/pnas.93.19.10078 | PubMed abstract |
| Goldbeter A, Koshland DE. An amplified sensitivity arising from covalent modification in biological systems. PNAS 1981;78:6840-4 | PMID 6947258; PMC349147; doi 10.1073/pnas.78.11.6840 | PubMed abstract |
| Black JW, Leff P. Operational models of pharmacological agonism. Proc R Soc Lond B 1983;220:141-62 | PMID 6141562; doi 10.1098/rspb.1983.0093 | PubMed abstract |
| Estrada J, Wong F, DePace A, Gunawardena J. Information integration and energy expenditure in gene regulation. Cell 2016;166:234-44 | PMID 27368104; PMC4930556; doi 10.1016/j.cell.2016.06.012 | PubMed abstract |
| Hoppe PS et al. Early myeloid lineage choice is not initiated by random PU.1 to GATA1 protein ratios. Nature 2016;535:299-302 | PMID 27411635; doi 10.1038/nature18320 | PubMed abstract |
| Wu Q, Reith ME, Wightman RM, Kawagoe KT, Garris PA. Determination of release and uptake parameters from electrically evoked dopamine dynamics measured by real-time voltammetry. J Neurosci Methods 2001;112:119-33 | PMID 11716947; doi 10.1016/s0165-0270(01)00459-9 | PubMed abstract |
| Herman MA, Jahr CE. Extracellular glutamate concentration in hippocampal slice. J Neurosci 2007;27:9736-41 | PMID 17804634; PMC2670936; doi 10.1523/JNEUROSCI.3009-07.2007 | PubMed abstract |
| Arriza JL et al. Functional comparisons of three glutamate transporter subtypes cloned from human motor cortex. J Neurosci 1994;14:5559-69 | doi 10.1523/jneurosci.14-09-05559.1994 | Consensus search: abstract and an excerpt of the scanned text |
| Schneider N et al. Functional properties of the retinal glutamate transporters GLT-1c and EAAT5. J Biol Chem 2014;289:1815-24 (online December 2013) | PMID 24307171; PMC3894357; doi 10.1074/jbc.M113.517177 | Consensus search: abstract and a full-text excerpt, not the version of record; volume and pages are from memory and to be confirmed |
| Levy LM, Warr O, Attwell D. Stoichiometry of the glial glutamate transporter GLT-1 expressed inducibly in a Chinese hamster ovary cell line selected for low endogenous Na+-dependent glutamate uptake. J Neurosci 1998;18:9620-8 | PMID 9822723; PMC6793325; doi 10.1523/JNEUROSCI.18-23-09620.1998 | Consensus search: abstract |
| Verdoorn TA. Formation of heteromeric gamma-aminobutyric acid type A receptors containing two different alpha subunits. Mol Pharmacol 1994;45:475-80 | doi as Consensus gives it, 10.1016/s0026-895x(25)10020-5 | Consensus search: abstract; volume and pages are from memory and to be confirmed |
| Domingo J et al. Nonlinear transcriptional responses to gradual modulation of transcription factor dosage. eLife (version 3, January 2026) | doi 10.7554/elife.100555.3 | Consensus search: abstract |
| Veitia RA, Birchler JA. Nonlinearities and switch-like behavior in gene expression: from genetics to biochemistry and back. FASEB J 2026 | doi 10.1096/fj.202603153r | Consensus search: a full-text excerpt, used only for its report of Naqvi et al.; the primary paper was not read |
| Blazey T et al. Hyperglycemia selectively increases cerebral non-oxidative glucose consumption without affecting blood flow. J Cereb Blood Flow Metab 2025 | doi 10.1177/0271678x251329714 | Consensus search: abstract |
| Kapoor R et al. Determination of the deoxyglucose and glucose phosphorylation ratio and the lumped constant in rat brain and a transplantable rat glioma. J Neurochem 1989;53:37-44 | doi 10.1111/j.1471-4159.1989.tb07292.x | Consensus search: abstract; volume and pages are from memory and to be confirmed |
| Purich DL, Fromm HJ. The kinetics and regulation of rat brain hexokinase. J Biol Chem 1971;246:3456-63 | doi 10.1016/s0021-9258(18)62152-0 | Consensus search: abstract; volume and pages are from memory and to be confirmed |

Owed to an Opus pass for these works: licence verification; bibliography entries; checking each Consensus quotation
against a second rendering (PubMed's abstract exists for all but the two 2026 papers and may for those); and the
volume and page fields marked "from memory".

## 9. Files of this pass

Beside this record, in `docs/records/2026-12/`:

- `saturation_km_class_and_binding_steps_2026-12-12.progress.md`: the progress log, step by step.
- `...check.md` and `...mech.md` (with their progress logs): the check of substance and the mechanical check.
- `...fix.progress.md`: the log of the corrections of 12 December 2026, with their arithmetic and the routes tried.
- `..._e_error.py`, `..._e_error.txt`: what an error in log10 K does to e (section 3.3).
- `..._derivation_checks.py`, `..._derivation_checks.txt`: numerical checks of D1, D2, D3.
- `..._collectri_mutual_repression.py`, `..._collectri_mutual_repression.txt`: the count and list of the 65 pairs.

In the pass folder (scratch, outside the repository): the saved pages and tool outputs named in section 8; plain-text
renderings in `SAT-C_text/`; helper scripts in `SAT-C_scripts/`.

Nothing else was edited: no decision row, registration, config, code or study-sheet change, and no commit.

## 10. Addition of 12 December 2026: where Borger et al. 2006 stands (second correction)

Added on 12 December 2026, on Fable 5.2, for finding B1 of the second mechanical check (`...mech2.md`). The lines
above are left as they were; where this section differs from them, this section is the record. Log:
`saturation_km_class_and_binding_steps_2026-12-12.fix2.progress.md`. Pages saved by this correction are in
`.../scratchpad/fable_queue_1212/SAT-C_fix2_pages/`, each with address, time and SHA-256.

**10.1 The sentence in section 8 is withdrawn.** Borger's row there says "each claim cited to it here is also
carried by Kroll et al. 2021". That is wrong for the figure that matters. Re-read on the saved copies:

- Borger's abstract (excerpts file; matched word for word on Europe PMC's record, `d6e8e946...txt`, and on J-STAGE's
  article page, `648ffaea...html`): "For a set of 8 metabolites we obtain a standard prediction error of 1.01 for the
  deviation of the predicted values from the true values, while the standard deviation of the experimental values
  is 1.16."
- Kroll (plain rendering, line 78): their model "compares favorably to that of the substrate-specific statistical
  models of Borger and colleagues [6], which resulted in an overall MSE = 1.02". Reference 6 of Kroll is Borger et
  al. 2006. So Kroll reports Borger's result (1.01 squared is 1.02) and measures nothing of its own for a
  per-substrate model. Kroll is a work citing Borger and is not a second source for it, as the row in 3.2 already
  says.

Claim by claim, what is cited to Borger in this record stands thus:

| Claim | Where | Second source |
|---|---|---|
| The sd of log10 Km across pairs, 1.16 | 3.1; the "None" row of 3.2 | Independent: Kroll's own naive-mean squared error of 1.38 on their test set, a root of 1.17 (measured on other data, peer reviewed). Nothing rests on Borger here |
| A per-substrate linear model leaves 1.01 (10-fold) | short answer 1 (line 28); 3.1; 3.2 (lines 102-103, 118, 124); the 1.01 row of 3.3 (line 145) and reading 2 below it (line 155); option (A) (line 197); owner questions 1 and 4 (lines 466, 476) | **None.** It rests on Borger alone, read in abstract only |
| The description of Borger's model (linear effects, 8 metabolites, leave-one-out) | 3.1 | None needed; it describes the work itself |

**10.2 Borger's review status, checked.** The two earlier lines disagree (3.2: "review status not determined";
section 8: "was not checked"). Checked on 12 December 2026:

- *The publisher's description.* Genome Informatics (print ISSN 0919-9454) is published by the Japanese Society for
  Bioinformatics on J-STAGE. Its journal home page and its "About the journal" page there both carry the label
  "PEER REVIEWED" beside the title (`74636f6d...html`, `9234e6df...html`). The label is on the journal, not on
  each article.
- *What the series publishes.* The preface to volume 25 (2011), as J-STAGE shows its abstract (`aad2fab1...html`):
  "Genome Informatics Journal has been publishing the accepted papers on International Conference on Genome
  Informatics (GIW) and International Workshop on Bioinformatics and Systems Biology (IBSB), and it is an official
  publication of the Japanese Society for Bioinformatics (JSBi)."
- *The issue's front matter.* Volume 17, issue 1 lists 24 items; Borger et al. is at pages 80-87
  (doi 10.11234/gi1990.17.80) and the last item is a Preface, page v (doi 10.11234/gi1990.17.v), by De Lisi,
  Kanehisa and Heinrich, each listed with the affiliation "Program Committee" (`52bded21...html`,
  `57353d83...html`). Which meeting the issue belongs to is not stated on the pages read: one abstract in it points
  to a page named for IBSB 2006, while the society's page on GIW lists "vol.17-01 / -02" under GIW 2006
  (`fdc497b3...html`). Both meetings are named in the volume 25 preface as sources of the series' accepted papers,
  so the reading below does not turn on which. **The text of the Preface was not read**: J-STAGE's robots
  file disallows its PDF addresses for automated readers, and that refusal is respected. The article pages give no
  received or accepted dates ("Received: -", "Accepted: -").
- *Other routes tried.* The society's own site (`www.jsbi.org`): its home, publications and GIW pages say nothing
  on the series' refereeing, and three guessed addresses there answered 404. Crossref's bibliographic
  search did not return the paper among its first three results. A web search found no page describing the issue's
  review procedure. Europe PMC's record gives the publication types "Comparative Study", "Validation Study" and
  "Journal Article", which say nothing about review.

Reading (mine): the publisher describes the series as peer reviewed, the series publishes "accepted papers" of the
two meetings, and the issue was put out by a programme committee. Under the standing rule a conference paper with
programme-committee review is peer reviewed, so **Borger et al. 2006 is read as peer reviewed at the level of the
series, by the publisher's description**, and is not treated as a work of undetermined review. What is not known
is the procedure for this issue in its own words; that is in the Preface, which the owner can open at
https://doi.org/10.11234/gi1990.17.v if a statement for the issue itself is wanted. Both earlier phrases
("not determined", "was not checked") are replaced by this paragraph.

**10.3 How the 1.01 is to be read.** Its review status aside, the figure has three limits that the lines above do
not all state, and it is **not one end of a measured range**:

- It is one source, read in abstract only (the full text is free on J-STAGE but its PDF address is closed to the
  reader by the robots file; not read).
- It is from 8 metabolites, chosen by the authors, and from a linear model with enzyme and organism effects, which
  is not a plain median. Like Kroll's structure model it is a proxy for option (A), not a measurement of it.
- No second source of any kind measures a per-substrate model's residual; Kroll's 1.02 is the same number.

So wherever the lines above say "8 to 10-fold" or "0.89 to 1.01" for a per-substrate stand-in (short answers 1 and
2, 3.2, 3.3, option (A), owner questions 1 and 4), read: **about 8-fold by one proxy with a second source behind
its class (Kroll's substrate-only structure model, 0.89 to 0.91; ENKIE independently finds the substrate the
strongest level), and 10-fold by a second proxy that rests on a single 2006 paper of 8 metabolites, read in
abstract only.** The two are two proxies, not the ends of a measured interval, and the true residual of a plain
median could lie outside them. No number in the record changes. The readings that used the range hold at either
figure: near e = 0.5 the stand-in says almost nothing at 0.89 as at 1.01 (table 3.3), and a single sourced value is
1.3 times tighter than the stand-in at 0.89 and 1.4 times at 1.01. Nothing in sections 4 or 5 uses the figure.

If the owner does not take the publisher's label as settling Borger's review, then by the rule for a work of
undetermined review the 1.01 may not be cited alone: the per-substrate stand-in is then stated as about 8-fold on
Kroll alone, and Borger's figure stays in the record as a note that no claim rests on. Item 10 of section 6 is
unchanged: the residual of a plain per-substrate median is still measured by no source read.

**10.4 Corrected row for section 8** (it replaces Borger's row there; the row above is kept as history):

| Work | Identifiers | Copy read |
|---|---|---|
| Borger S, Liebermeister W, Klipp E. Prediction of enzyme kinetic parameters based on statistical learning. Genome Inform 2006;17(1):80-7 | PMID 17503358; doi 10.11234/gi1990.17.80 (as J-STAGE gives it) | PubMed abstract, matched on Europe PMC's record and J-STAGE's article page; full text not read. The series is labelled peer reviewed by its publisher on J-STAGE (10.2); the issue's Preface was not read. The 1.01 rests on this work alone; Kroll et al. 2021 cite it and repeat the figure as "MSE = 1.02", which is not a second measurement. The 1.16 is independently matched by Kroll's 1.17 |

Owed to an Opus pass, added to the list at the end of section 8: the bibliography entry for Borger takes its doi
from J-STAGE or Crossref, since this pass read it on J-STAGE's page only.

Files: `...fix2.progress.md` (the log of this correction) and `...mech2.md` (the second mechanical check) are beside
this record and were not listed in section 9. Nothing else was edited, and nothing was committed.
