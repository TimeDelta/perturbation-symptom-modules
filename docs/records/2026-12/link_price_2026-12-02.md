# Fable pass: the price of an open link in decision 9.158 (11), looked at again

2 December 2026. Research pass on Fable (no fallback occurred). Read-only on the repository at its checked-out state;
nothing was edited, committed or pushed. Everything this pass wrote is in this folder: `pages/` (saved sources with
address, time and SHA-256), `text/` (text extracted from saved PDFs), `scripts/link_prices.py`, `outputs/`
(`link_prices_seed{0,1,2}_P{300,1200}.json` and `.log`), the progress log `link_price_2026-12-02.progress.md`.

**Graph and data the numbers are from.** Every number computed here is from the synthetic planted worlds of
`experiments/run_planted_head_checks.py` (check A: 16 modules, 12 symptoms, 192 candidate links, 34 / 32 / 31 planted in
worlds 0 / 1 / 2, every planted link at strength 0.9), measured on 2 December 2026. None is a measurement on the
project's graph, on any release, or on real labels, and none says what the price would do there.

**What is priced.** Row 9.158 lists among the things "Proposed and not ruled": "the bit prices, about log2 N per member
and half of log2 of the number of training perturbations per nonzero link". Ruling (11) is only that a module's cost
"counts its nonzero links"; ruling (16) is that "each link is a hard-concrete gate whose value is the link probability
itself, one parameter per link with point masses at 0 and 1". This pass concerns the size of the per-link charge only.

## 0. Short answers

1. **Where it comes from.** (1/2) log P per parameter is the cost of stating one real-valued parameter to a precision
   of about 1/sqrt(P), which is the precision at which a maximum-likelihood estimate from P independent observations is
   known; it is equally the leading term of the Laplace approximation to a Bayesian marginal likelihood. Both
   derivations drop a constant that does not grow with P, and both state conditions: the estimate lies inside the
   parameter space and not on its boundary, the Fisher information is invertible, the number of parameters is small
   beside P, and P counts the observations that actually inform the parameter (section 1).
2. **Whether it holds for this link.** Three of those conditions fail or are doubtful for a link as (16) rules it
   (section 2). (a) A link that is its own gate takes the values 0 and 1 without noise; a link at exactly 1 is on the
   boundary and states no real number, so there is no 1/sqrt(P) precision to pay for. What has to be stated is *which*
   links are open, and the sources give a different code for that, whose length does not depend on P. (b) The dropped
   constant is not small at P = 300: in the planted worlds the exact one-parameter Bayesian price of a link is a
   median of 1.5 to 1.7 nats against 2.85 (section 3). (c) Closing the last link of a module leaves its scale, bias and
   query without effect on the likelihood, which is the non-identifiability the singular-model literature says makes
   the (d/2) log n penalty over-charge.
3. **What the alternatives charge** is in the table of section 3. In short, at P = 300 in the planted worlds
   (worlds 0 / 1 / 2): the proposed price, 2.85 nats, leaves out 14 / 12 / 2 planted links. Keeping the constant the
   proposal drops, the price of a link as a real number falls to a median of about 1.5 to 1.7 nats (exact
   one-parameter marginal) or 1.0 to 1.3 nats (refined MDL with the Fisher-information term), and leaves out 5 / 8 / 2
   or 4 / 7 / 1. Counting events instead of perturbations gives 8 / 8 / 2. A code for the open set alone charges 2.7 to
   2.8 nats whatever P is, so about the same as the proposal at P = 300 and less at P = 1200. Adding a sparse-set prior
   on top of (1/2) ln P (the extended BIC) charges more, 4.1 to 5.5 nats, and leaves out 17 to 21 / 14 / 5 to 8. On the
   other side, with everything else held at the planted fit, the proposal admits 0 / 1 / 0 unplanted links of about
   160, the lower prices 0 to 7, and a price of 0.1 nat 24 to 34. For a link held at 0 or 1, at most 2 unplanted links
   gained anything at any price tried.
4. **What needs the draw.** Only the options that are functions of P, or of counts of labels, need the training-label
   count, and all of them can be registered as formulas before the draw. The code for the open set needs only the
   numbers of modules and symptoms. A tuned lambda (Louizos et al.) needs validation labels, or a planted world to tune
   on.
5. **The modelling rule.** No option is "more physiological" than another in itself: the price is a statistical
   choice about evidence. The rule bears on it in two places (section 4): which links the price removes is a claim
   about physiology by omission, and any option chosen because it trains better or is simpler to compute is a
   numerical choice that needs its justification recorded.

Sources not obtained are listed in section 6; the largest gap is that **Schwarz 1978 and Rissanen 1978 were not read
in the original**. What they assume is quoted from peer-reviewed papers that restate it.

## 1. Where (1/2) log P per parameter comes from, and what it assumes

### 1.1 The two-part code (Rissanen)

The two-part code describes the data by first stating a parameter value and then the data given it. A real parameter
has to be stated to a finite precision. Grünwald's tutorial (arXiv math/0406077, section 2.4; chapters 1 and 2 of
*Advances in Minimum Description Length*, MIT Press 2005; see section 6 on its status) works the example: a code that
reserves a codeword for every possible maximum-likelihood estimate costs log(n + 1) per parameter (its eq. 2.8), and

> "the distance between two adjacent ML estimators is O(1/n). Indeed, if we had used a coarser precision, only
> reserving codewords for parameters with distances O(1/√n), we would obtain smaller code lengths - (2.8) would become
> L(k, θ) + L(D | k, θ) = − log P(D | k, θ̂) + (k/2) log n + c_k, (2.9) where c_k is a small constant depending on k,
> but not n [Barron and Cover 1991]."

and of the origin: "In the first paper on MDL, Rissanen [1978] used a two-part code and showed that, asymptotically,
and under regularity conditions, the two-part codelength of x^n based on a k-parameter model M with an optimally
discretized parameter space is given by − log P(x^n | θ̂(x^n)) + (k/2) log n, (2.42) thus ignoring O(1)-terms, which,
as we have already seen, can be quite important." (the same text, "MDL and BIC").

Grünwald and Roos 2019 (*International Journal of Mathematics for Industry* 11(01), 1930001; read as arXiv
1908.08484v2, section 2.2) state the expansion and its conditions: "for 'sufficiently regular' k-dimensional
parametric models, the log-likelihood for given data z^n satisfies the following celebrated asymptotics, often called
the MDL or BIC expansion: [...] − log p̄(z^n) ≤ − log p_θ̂ml(z^n) + (k/2) log n + C. (14)", where "'sufficiently
regular' parametric models are all exponential families [...] and curved exponential families; corresponding results
also hold for regression with (generalized) linear models", and 'sufficiently regular data' are sequences whose ML
estimator stays in "any bounded subset of the same dimensionality as Θ that does not touch the boundaries of Θ itself;
in the Bernoulli example, it would be any set of the form [ε, 1 − ε]".

### 1.2 The BIC (Schwarz)

Schwarz 1978 was not read (section 6). Three peer-reviewed sources restate the derivation:

- Kass and Raftery 1995 (JASA 90(430):773-795, p. 778, read as a scan from the second author's own site): Laplace's
  method gives the marginal likelihood as "Î_MLE = (2π)^(d/2) |Σ̂|^(1/2) pr(D | θ̂, H) π(θ̂ | H)" (their eq. 5), where
  "Σ̂^(-1) is the observed information matrix"; the Schwarz criterion is "S = log pr(D | θ̂₁, H₁) − log pr(D | θ̂₂, H₂)
  − (1/2)(d₁ − d₂) log(n)", and "the relative error of exp(S) in approximating B₁₂ is generally O(1). Thus even for
  very large samples, it does not produce the correct value." On the Laplace step itself: "our rough feeling is that
  samples of size less than 5d are worrisome (with d being the dimension of θ), whereas those of size greater than 20d
  are large enough for the method to work well in most familiar problems". They also note that the boundary is a
  separate case: "Hsiao (1994) investigated alternative expansions for the case in which ψ̂ = ψ₀ lies at the boundary
  of the parameter space."
- Drton and Plummer 2017 (JRSS B 79(2):323-380, read as arXiv 1309.0911v3, section 2): "under suitable technical
  conditions on the model [...] log L(M_i) = log P(Y_n | π̂_i, M_i) − (d_i/2) log(n) + O_p(1). (2.4)"; the argument is
  that "the log-likelihood function [...] can be approximated by a negative definite quadratic form [...] The integral
  [...] may thus be approximated by [...] a Gaussian integral, in which the inverse covariance matrix equals n times
  the Fisher-information. This d_i-dimensional Gaussian integral depends on n via the multiplicative factor
  n^(−d_i/2)".
- Volinsky and Raftery 2000 (*Biometrics* 56(1):256-262, PMID 10783804, [doi](https://doi.org/10.1111/j.0006-341x.2000.00256.x);
  according to PubMed for the record, read as a scan from the second author's own site, pp. 256-257): BIC "ignores
  terms of constant order"; "This O(1) error suggests that the BIC approximation is somewhat crude and may perform
  poorly for small samples"; the constant vanishes only for one prior, "a normal distribution centered around ψ₀ with
  the amount of information in the prior equal to the average amount of information in one observation" (the
  unit-information prior, attributed to Kass and Wasserman 1995, which was not read).

So the two derivations agree on the term and on what is dropped. Written out before anything is dropped, the
Laplace form of the price of one parameter θ with prior density π is

    price(θ) = (1/2) ln( J(θ̂) / 2π ) − ln π(θ̂),   J = the observed information for θ summed over the data,

and (1/2) ln P is what is left when J is replaced by P times a per-observation information of 1 and the rest is
dropped. The refined-MDL form is the same with the prior replaced by a normaliser (Grünwald and Roos 2019, eq. 15):
"comp(M; v) = (k/2) log (n/2π) + log ∫ v(θ) √|I(θ)| dθ + o(1)".

### 1.3 What n is

Raftery 1995 (*Sociological Methodology* 25:111-163, p. 135, read as a scan from the author's own site): "There is one
important ambiguity in equations (21) and (23)—namely, the definition of n, the 'sample size.' What this should be is
clear in some situations but not in others. As a general rule, the definition of n should be the one that makes the
approximation |A| ≈ n^d |i| used in the derivation of (15) most accurate." For event-history models (p. 137): "Should
it be the number of individuals, the number of events, or the number of spells [...]? It seems best to use the number
of events", and for the discrete-time case "More research is needed on this matter". Volinsky and Raftery 2000
(p. 257) give the reason in one line, citing Kass and Wasserman: "the term used in the penalty should be the rate at
which the Hessian matrix of the log-likelihood function grows", and replace n by the number of uncensored events.

### 1.4 The conditions, collected

| Condition | Stated by | 
|---|---|
| The parameter is real-valued and estimated to about 1/sqrt(n) | Grünwald 2004, section 2.4 (quoted above) |
| The ML estimate stays away from the boundary of the parameter space | Grünwald and Roos 2019, section 2.2; Kass and Raftery 1995, p. 778 |
| The Fisher information is invertible (the model is "regular") | Drton and Plummer 2017, abstract and Remark 3.1 |
| k is fixed and small beside n | Grünwald 2004: "the BIC approximation only holds if the number of parameters k is kept fixed and n goes to infinity"; "(2.21) is, in general, only valid if k is much smaller than n" (citing Foster and Stine) |
| n is the count that the information actually grows with | Raftery 1995, p. 135; Volinsky and Raftery 2000 |
| The O(1) terms are negligible | all of the above say they are dropped; none says they are negligible at small n |
| Every candidate model has equal prior probability | Luo and Chen 2013, restating Chen and Chen 2008 (section 2.4 below) |

## 2. Do the conditions hold for a hard-concrete gate on a noisy-OR?

What follows is this pass's reading of the sources against the head as 9.158 (14) to (18) rule it and as
`experiments/run_planted_head_checks.py` builds it; where a statement is inference and not a quotation it says so.

**2.1 A link that is its own gate is not a parameter stated to 1/sqrt(P) (inference from the definitions).** Under
(16) there is no weight beside the gate, so the values a link can hold without noise are 0 and 1. The reading of
1 December found "where a hard-concrete link ends open it is nearly always exactly 1". A link at exactly 1 conveys
one bit of choice (open or not) and no real number; the precision argument of 1.1 has nothing to act on, and 1 is the
boundary of [0, 1], where 1.4's second condition fails. In Louizos et al. 2018 (`ref26_welling2018`), where the gate
multiplies a separate weight, the per-gate charge λ is explicitly the cost of that weight: appendix A assumes
"KL(q(θ_j | z_j = 1) || p(θ_j | z_j = 1)) = λ" and calls it "the amount of information the q(θ_j | z_j = 1) can encode
about the data". With (16) there is no θ_j. The cost that remains in their bound is the other term, "KL(q(z_j) ||
p(z_j))" from "the Bernoulli prior p(z_j)", which their final objective drops ("the last step is due to the positivity
of the KL-divergence"). That term is the cost of saying which gates are open (2.4).

If a link may end fractional (the test-time estimator allows it, and decision A4 of the 1 December reading asks which
value of a link is the link), it is a real parameter in [0, 1] and the precision argument applies to it, with the
caveats below.

**2.2 The dropped constant (measured, section 3).** For a link treated as a real parameter in [0, 1] with a uniform
prior, the price before anything is dropped is (1/2) ln(J/2π), or exactly −ln ∫ exp(ℓ(l) − ℓ(l̂)) dl. J is not P: a
row informs link (k, s) in proportion to the square of module k's activation on that row and inversely to the
symptom's probability there (for the noisy-OR, J = Σ_rows (1 − p) a² / (p (1 − l a)²), this pass's derivation from
the likelihood in `run_planted_head_checks.py`). Section 3 gives the values.

**2.3 Which n (inference, on Raftery's rule).** By the rule of 1.3, n for a link is the count its information grows
with. Candidates the sources would recognise: the P training perturbations (what the proposal uses); the perturbations
that reach the link's module, since a module "reached at no member has the value zero" (9.158 (3)) and such a row
cannot inform the link; or, on the event-count reasoning, the smaller of the numbers of those rows with and without
the symptom. The sources do not settle this for a noisy-OR; Raftery's own text says of the nearest case that "More
research is needed". In the planted worlds modules are reached on 0.35 to 0.99 of rows, so the first two differ
little there; whether they differ on the project's graph is a measurement on the current build that this pass did
not take.

**2.4 The set of open links has a cost of its own, which the proposal does not charge.** Grünwald and Roos 2019,
Example 4, on selecting which of m variables are in a model: "a natural choice for such a code would be to first
encode the number of nonzero components k_γ in γ using a uniform code [...] this takes log₂(m + 1) bits. In a second
stage, one encodes the location of these components. There are (m choose k_γ) possibilities here, so this takes
log₂ (m choose k_γ) bits". This is the same kind of charge as 9.158 (10)'s "about log2 N" for naming a member. The
extended BIC adds a multiple of the same term to BIC because BIC's implicit prior is uniform over models: "With the
equal prior probabilities, the prior probability on the submodel class S_j is proportional to its size τ(S_j). This
makes BIC favor models with larger number of features in small-n-large-p problems", so EBIC_γ = −2 ln L + ν ln n +
2γ ln τ(S_j) (Luo and Chen 2013, *J. Stat. Plan. Inference* 143(3):494-504, read as arXiv 1107.2502v1, restating Chen
and Chen 2008, which was not read). So on the literature's account a full code for a real-valued sparse link set is
the set code *plus* the precision cost, and (1/2) log P alone is the precision cost with the set treated as free; for
a link that is 0 or 1, the set code alone.

**2.5 Singularity (inference; the sources name the condition, not this model).** With every link of module k closed,
the module's scale, bias and two query numbers do not enter the likelihood, and with the readout flat the link's
strength does not either. Drton and Plummer 2017: "Such singular models do not obey the regularity conditions
underlying the derivation of Schwarz's Bayesian information criterion (BIC) and the penalty structure in BIC generally
does not reflect the frequentist large-sample behavior of their marginal likelihood"; the correct leading term is
"− λ_i(π₀) log(n) + (m_i(π₀) − 1) log log(n)" with a learning coefficient λ that is at most d/2, and "the use of
dimension in BIC leads to overpenalization of models that contain the true data-generating distribution but are not
minimal". They also say why this cannot simply be plugged in: "the learning coefficients depend on the unknown
data-generating distribution". No source found gives a learning coefficient for a gated noisy-OR; this pass did not
derive one. The direction of the error (over-charging) is the sources'; its size here is unknown.

**2.6 k beside P.** At P = 300 the planted head fits about 32 open links, 2 numbers per module and a leak per
symptom, about 76 numbers, from 300 x 12 = 3600 label entries; each symptom's column has 300 entries for its leak,
about 2.7 open links and a share of the module numbers. Kass and Raftery's rough guide ("less than 5d are worrisome
[...] greater than 20d are large enough") is met or not depending on how d and n are counted for a model with many
outputs, and the sources read do not say which count applies. This pass does not claim one.

**2.7 What the hard-concrete relaxation adds (source: Louizos et al. 2018).** The paper does not derive λ from a code
length; it says "λ is a weighting factor for the regularization" and that AIC and BIC "correspond to specific choices
of λ", and in its experiments sets it by hand: "λ = 0.1/N" for MNIST, "larger values for λ (10/N and 0.5/N) for the
convolutional layers", and 0.001/N and 0.002/N for the wide residual networks, N being "the number of training
datapoints" and the loss being averaged over N (its eq. 1), so between 0.001 and 10 nats per open gate in total (0.1 for the MNIST networks), where (1/2) ln N would be 5.5 nats
at N = 60,000. So the method the gate comes from offers no price; it treats the price as a tuned hyperparameter, set
differently per network and per layer, and mostly far below the BIC weight.

## 3. What each option charges in the planted worlds

**How it was computed** (`scripts/link_prices.py`, `scripts/nml_link.py`; outputs in `outputs/`, table in
`outputs/summary.txt`). The world, the fit with the planted links held in place and "what a planted link is worth"
are those of the 1 December reading (`diag_a.py`, `diag_a2.py`): planted links held at 0.9, each module's scale and
bias and the leaks fitted, and a link's worth the nats lost when it alone is zeroed and the rest briefly refitted.
This pass's run reproduces that reading's counts at (1/2) ln P exactly (14 / 12 / 2 at P = 300; 1 / 3 / 1 at
P = 1200). Added here, for each of the 192 candidate links, is the likelihood as a function of that one link's
strength l in [0, 1] with everything else held at the planted fit. From it: the gain at the best l; the gain at l = 1;
the Fisher information J(l); and the exact marginal likelihood of the link under a uniform prior on [0, 1].

**Limits of the computation, which bound every column below.** (i) Everything is conditional on the planted fit: the
right modules, the right other links, fitted readouts. The 1 December reading showed the head as trained does not get
there, so these are prices at the optimum, not predictions of what training finds. (ii) "Unplanted links admitted" is
one link added at a time at its best strength; it is the number that would pass singly, not the size of a jointly
fitted set. (iii) Every planted link is 0.9; the worlds hold no weak links. (iv) Three worlds, 192 candidates, 12
symptoms; the project's head has far more of each. (v) Synthetic; nothing here is the current graph.

Prices are nats per open link (1 nat = 1.44 bits). "Out" = planted links worth less than the price, worlds 0 / 1 / 2,
of 34 / 32 / 31. "In" = unplanted links whose best one-link gain exceeds the price, of 158 / 160 / 161.

| Option | Price at P = 300 | Out | In | Price at P = 1200 | Out | In |
|---|---|---|---|---|---|---|
| **A. Proposed: (1/2) ln P** (BIC; crude two-part code) | 2.85 | 14 / 12 / 2 | 0 / 1 / 0 | 3.55 | 1 / 3 / 1 | 0 / 0 / 0 |
| B1. (1/2) ln(P/2π), the first term of the refined expansion alone | 1.93 | 11 / 10 / 2 | 0 / 2 / 0 | 2.63 | 1 / 1 / 1 | 0 / 0 / 1 |
| B2. Refined MDL for the link: ln ∫ sqrt(J(l)/2π) dl (per link; medians) | 0.95 / 1.31 / 1.29 | 4 / 7 / 1 | 2 / 7 / 4 | 1.67 / 1.90 / 2.03 | 1 / 0 / 0 | 0 / 0 / 3 |
| B3. Exact one-parameter marginal, uniform prior on [0, 1] (per link; medians) | 1.46 / 1.68 / 1.72 | 5 / 8 / 2 | 3 / 3 / 4 | 2.20 / 2.26 / 2.32 | 1 / 0 / 0 | 0 / 0 / 3 |
| B4. Exact NML of a plain Bernoulli parameter at n = P (for scale) | 3.11 | 14 / 13 / 3 | 0 / 0 / 0 | 3.79 | 2 / 4 / 1 | 0 / 0 / 0 |
| C1. (1/2) ln n, n = rows reaching the link's module (per link; medians) | 2.80 / 2.76 / 2.64 | 14 / 12 / 2 | 0 / 1 / 0 | 3.50 / 3.46 / 3.33 | 1 / 3 / 1 | 0 / 0 / 0 |
| C2. (1/2) ln n, n = the fewer of rows with and without the symptom among those reaching the module (medians) | 1.78 / 2.07 / 2.07 | 8 / 8 / 2 | 0 / 2 / 0 | 2.50 / 2.71 / 2.74 | 1 / 0 / 0 | 0 / 0 / 0 |
| D1. Code for the open set alone: [ln C(M, k) + ln(M + 1)] / k, M = 192 | 2.72 / 2.79 / 2.83 | 14 / 12 / 2 | 0 / 1 / 0 | the same | 1 / 1 / 1 | 0 / 0 / 1 |
| D2. Set code plus (1/2) ln P | 5.57 / 5.64 / 5.68 | 21 / 14 / 8 | 0 / 0 / 0 | 6.26 / 6.33 / 6.37 | 6 / 6 / 1 | 0 / 0 / 0 |
| D3. Extended BIC, γ = 0.5 | 4.13 / 4.16 / 4.18 | 17 / 14 / 5 | 0 / 0 / 0 | 4.83 / 4.86 / 4.87 | 4 / 4 / 1 | 0 / 0 / 0 |
| D4. Extended BIC, γ = 1 | 5.41 / 5.48 / 5.51 | 21 / 14 / 8 | 0 / 0 / 0 | 6.11 / 6.17 / 6.20 | 6 / 5 / 1 | 0 / 0 / 0 |
| E1. 1 nat (the AIC weight) | 1.00 | 4 / 8 / 2 | 2 / 3 / 4 | 1.00 | 1 / 0 / 0 | 1 / 4 / 3 |
| E2. 0.1 nat (the λ = 0.1/N of Louizos et al.'s MNIST runs, read as a total) | 0.10 | 3 / 6 / 1 | 24 / 34 / 34 | 0.10 | 0 / 0 / 0 | 30 / 32 / 41 |

Not computed: a singular-model penalty (no learning coefficient for this model is in the sources, 2.5), and a Laplace
price from the Fisher information at the estimate, which the script computes but which is not reportable: 8 to 13 of
the planted links at P = 300 (2 to 3 at P = 1200) have their one-link maximum at l ≥ 0.98 and 102 to 112 of the
unplanted have theirs at l < 0.02, the boundary, where that formula does not hold (it ranged from 0.3 to 7.8 nats on the planted links).
That count is itself a finding: at P = 300 about a third of the planted links sit on the boundary the BIC derivation
excludes. B2 is the asymptotic formula and gave a negative price for a few links at P = 300, which a code length
cannot be; B3 is the same quantity without the asymptotics.

**What the table shows.**

1. *The planted links the proposal prices out at P = 300 are priced out mostly by the dropped constant.* Options B2
   and B3 charge the same thing as A (one real number, stated to the precision the data support) without dropping
   it, and charge about half. This is what Kass and Raftery and Volinsky and Raftery say in general terms (1.2).
2. *The constant can go either way.* For a plain Bernoulli parameter the exact code (B4) costs more than (1/2) ln P,
   not less. It is lower for a link because a link's information per row is well under 1: a row informs it only as
   far as the module is active there.
3. *Some planted links are worth nothing at P = 300 at any price*: 3 / 6 / 1 are worth under 0.1 nat (world 0's
   least is −1.6). No price recovers those; they are below the noise at that size.
4. *What keeps unplanted links out does not depend on P.* The best one-link gain among about 160 unplanted candidates
   was 1.2 to 2.9 nats at both sizes (99th percentile 0.8 to 2.1). That is the size of the largest of M chance
   fluctuations, which grows with the number of candidates and not with P; it is what the set code (D1) and the
   extended BIC's extra term are built on (2.4). With 192 candidates a price near 2.5 to 3 nats is where chance links
   stop passing, which is where both A at P = 300 and D1 happen to sit. On the project's head the number of
   candidates is far larger and D1 would be correspondingly higher; A would not move with it.
5. *The options that add the set code to the precision cost (D2 to D4) are the literature's full code for a sparse
   set of real parameters, and they charge about twice the proposal.* If the concern is that A leaves real links out
   at small P, these make it worse; if the concern is chance links on a head with many candidates, these are the
   options the sources offer for it.
6. *A link held at 0 or 1* (fit with planted links at 1.0, an unplanted link added at 1.0): at most 2 unplanted links
   gained anything at all, in one world, at any price in the table; and the planted links are worth less than when
   their strength is free (medians 3.8 / 5.2 / 5.7 against 4.2 / 6.6 / 8.8 nats at P = 300), so A prices out 14 / 13 /
   9 at P = 300 and 6 / 10 / 3 at P = 1200. So for a link as (16) rules it, in these worlds, the likelihood alone kept
   wrong links out and the price acted only on planted ones. That is with every planted link at 0.9 and the readout
   at the planted fit; it is not shown for weak links or a learned readout.
7. *Reach makes almost no difference here* (C1), because the planted modules are reached on most rows. Counting
   events (C2) does.

**What each option assumes, and what it needs that is not known before the draw.**

| Option | Assumes | Needs before the draw |
|---|---|---|
| A | A real parameter estimated at 1/sqrt(P); interior estimate; regular model; constants negligible; all link sets equally likely a priori | Nothing: a formula in P. Its value needs P. |
| B1 | As A, keeping one constant and dropping the Fisher integral | Nothing: a formula in P |
| B2 | As A without dropping constants; regular, interior, large P for the o(1) term | Nothing as a formula; its value depends on the fitted model and the training rows, so it is recomputed as the model trains and differs by link |
| B3 | A link is a real number with a uniform prior on [0, 1]; other parameters held fixed | As B2. The prior is a choice (the "luckiness function ... has to be chosen by the user", Grünwald and Roos 2019, 2.5) |
| C1, C2 | As A, with n the count the link's information grows with; which count is right for a noisy-OR is not settled by the sources | Nothing as a formula; values need the training rows (C1 also the reach, which moves as modules re-form; C2 the labels) |
| D1 | A link is a choice, not a number (fits (16) when links end at 0 or 1); a uniform code over how many links are open and which | The number of candidate links, modules × symptoms. Under 9.158 (9) the number of modules "is not fixed", so M moves at each re-formation; a formula in M can still be registered |
| D2 to D4 | A link is a real number *and* the set is named; γ is a free constant chosen for consistency in regression (Luo and Chen) | As A and D1; γ has to be chosen, and the sources' guidance for it is for linear regression with p growing as a power of n |
| E1 | Prediction, not identification, is the aim; AIC is not consistent for selecting the true set (Grünwald and Roos 2019, 3.1: BIC "is consistent", AIC-type methods are better for prediction) | Nothing |
| E2 | Nothing: a tuned weight (Louizos et al. give no rule) | A tuning criterion and data to tune on: validation labels (after the draw), or planted worlds (before it) |
| Singular-model penalty | Watanabe's conditions; a known learning coefficient | A derivation that does not exist in the sources read |

Every option except E2 and the singular penalty can be registered before the draw as a formula, which is what 9.158
(13) requires of a choice ("a choice made after the draw would need its rule registered before it"). B2, B3 and C
make the price a quantity computed from the model during training rather than a constant, which changes what the
training objective is; whether a price that depends on the parameters is differentiated through or held fixed within
an epoch would then be a further choice, and this pass did not test either.

## 4. The modelling rule (CLAUDE.md, "The version closest to physiology is used")

The rule concerns choices between a more and a less physiological version of the model, and requires a recorded
justification when a numerical reason wins. A code length is not a statement about physiology, so no option is the
"physiological version" of the price. The rule still bears on the choice in these ways, option by option. This is
this pass's reading of the rule for the owner to accept or correct, not a ruling.

- **A (proposed).** Dropping the constant terms is a simplification made for convenience (one number, no dependence on
  the model). If A is kept knowing that at small P it leaves out links a fuller code would keep, that is a choice on a
  numerical basis in the rule's sense, and the justification would be recorded with it. What it removes is
  module-to-symptom links, which are read afterwards as the nosology; an absent link reads as "this module does not
  produce this symptom", so the price's errors at small P are physiological claims by omission.
- **B2, B3.** Closer to what the code is defined to be, at the cost of a price that depends on the fit. Nothing
  physiological is given up; the numerical cost (a moving, per-link price in the objective) is the thing that would
  need justifying if these were rejected for it, or testing if adopted.
- **C1.** The one option with a physiological reading: a perturbation that does not reach a module carries no
  information about that module's links (9.158 (3): "a module reached at no member has the value zero"), so counting
  only reaching perturbations is the count that matches the mechanism. In the planted worlds it changes little; on
  the real graph it could change more, which is a measurement on the current build not taken here.
- **C2.** Statistical (rare symptoms carry less information), no physiological content either way.
- **D1.** Follows from (16): if a link is open or closed and nothing else, pricing it as a real number charges for
  something the model does not have. Whether a link *should* be only open or closed is itself the question the rule
  bears on most (a weak dependence of a symptom on a module cannot be represented; question A3 of the 1 December
  reading), and the price cannot repair that.
- **D2 to D4.** No physiological content; γ is a tuning constant and would need its justification.
- **E2, and any price chosen because training then finds the links.** The 1 December reading found that with the
  cost on from the first epoch the links close before the readout is fitted. Lowering the price to make training work
  would be a choice made for a numerical reason (optimisation), which the rule allows only with the justification
  recorded; the reading's own evidence is that the start value and the timing of the cost, not the size of the price,
  decide that outcome, so a lower price is not shown to be the remedy.

## 5. Where the sources disagree or do not answer

- **Whether the O(1) terms matter.** Schwarz's criterion drops them by construction; Kass and Raftery, Volinsky and
  Raftery, and Grünwald all say they can matter at small n, and Grünwald says of BIC that "it often does not work
  very well in practice". No source read gives a sample size below which (1/2) log n should not be used; Kass and
  Raftery's "5d" and "20d" are about the Laplace step and are called a "rough feeling".
- **Which constant.** The Bayesian form needs a prior (unit-information, uniform, Jeffreys); the MDL form needs a
  luckiness function or a bounded parameter range. They agree asymptotically and differ by a constant at P = 300.
  The sources present the choice as the user's.
- **Which n** for a model in which rows inform a parameter unequally: Raftery gives a general rule and says for the
  nearest case that more research is needed; Volinsky and Raftery settle it for censored survival only. Nothing read
  addresses a noisy-OR or a multi-output model.
- **MDL = BIC?** Grünwald says the claim "is wrong" beyond fixed k and large n; Louizos et al. simply call BIC a
  special case of L0 regularisation. These are about different things (the code versus the penalty's form) and do not
  conflict, but a reader of 9.158 should not take "the description-length price" and "the BIC weight" as the same
  thing: the first is a family, the second is one crude member of it.
- **A gate that is its own parameter.** No source read treats it. Louizos et al. always have a weight beside the
  gate. Section 2.1 and option D1 are this pass's inference from the definitions, not a published result.
- **A noisy-OR with gated links as a singular model.** Not treated in any source read; 2.5 is inference.
- **Small P with re-formed modules.** No source read prices a link whose module changes membership during training.

## 6. Sources: what was read, how, and what was not

Read (the saved copy is in `pages/`; "scan" means read as page images):

| Work | Route | Status |
|---|---|---|
| Grünwald and Roos 2019, "Minimum description length revisited", *Int. J. Math. Ind.* 11(01):1930001, doi 10.1142/s2661335219300018 | arXiv 1908.08484v2 (PDF), via the reader | Peer-reviewed journal; Crossref and OpenAlex (W2990009472) agree. Quoted from the arXiv v2 of 18 December 2019 |
| Grünwald 2004, "A tutorial introduction to the minimum description length principle" | arXiv math/0406077 (PDF) | Chapters of an edited MIT Press book (2005). Not a journal article; whether an edited-book chapter counts as peer reviewed under the rule of 27 October is the owner's (question 9). Every point taken from it is also in Grünwald and Roos 2019 except the worked 1/sqrt(n) precision passage and the "MDL and BIC" history |
| Drton and Plummer 2017, JRSS B 79(2):323-380, doi 10.1111/rssb.12187 | arXiv 1309.0911v3 (PDF) | Peer reviewed (read paper with discussion); Crossref and OpenAlex (W1530226021) agree. Quoted from arXiv v3 |
| Kass and Raftery 1995, JASA 90(430):773-795, doi 10.1080/01621459.1995.10476572 | Scan on the second author's university page; pp. 777-778 read | Peer reviewed; Crossref and OpenAlex (W4211177544) agree |
| Raftery 1995, *Sociological Methodology* 25:111-163, doi 10.2307/271063 | Scan on the author's university page; pp. 134-137 read | Peer reviewed; Crossref and OpenAlex (W2089763487) agree |
| Volinsky and Raftery 2000, *Biometrics* 56(1):256-262, PMID 10783804, doi 10.1111/j.0006-341x.2000.00256.x | PubMed connector (record); scan on the second author's university page, pp. 256-258 read | Peer reviewed; PubMed and Europe PMC agree |
| Luo and Chen 2013, *J. Stat. Plan. Inference* 143(3):494-504, doi 10.1016/j.jspi.2012.08.015 | arXiv 1107.2502v1 (PDF) | Peer reviewed as published; Crossref and OpenAlex (W2963977223) agree. Only the arXiv v1 of 2011 was read, which may differ from the published text; used only for its restatement of the extended BIC |
| Louizos, Welling and Kingma 2018 (`ref26_welling2018`) | The arXiv HTML of v2 saved by the 1 December reading | As that reading's section 6 records (ICLR publication not confirmed on the proceedings page) |

Not read, and why (none is reported as "not retrieved" for want of a permission; no fetch permission was requested):

- **Schwarz 1978**, "Estimating the dimension of a model", *Ann. Statist.* 6(2):461-464, doi 10.1214/aos/1176344136
  (Crossref and OpenAlex W2146855196 hold the record). Project Euclid answered the reader with "Request unsuccessful.
  Incapsula incident ID ...", a check that the visitor is human: a refusal. Consensus holds no text. A web search
  found copies of the JSTOR scan on three course pages; those are mirrors of a page that refused and were not read.
  Address for the owner: https://projecteuclid.org/euclid.aos/1176344136 (the article is listed as open access).
- **Rissanen 1978** (`rissanen1978modeling`), **Rissanen 1983** (*Ann. Statist.*, Project Euclid, the same host) and
  **Rissanen 1996** (IEEE Trans. Inf. Theory 42(1):40-47; Consensus: blocked). Not read. What they show is taken from
  Grünwald and Roos 2019, who cite them for it.
- **Hansen and Yu 2001** (`hansen2001model`). The DOI redirects to an http address, which the reader does not follow;
  the https address at tandfonline.com answered HTTP 403, a refusal. A course-page copy exists and was not read.
- **Chen and Chen 2008**, *Biometrika* 95(3):759-771, doi 10.1093/biomet/asn034 (Crossref record). No open copy;
  Consensus: blocked. Its criterion is quoted from Luo and Chen's restatement.
- **Bogdan, Ghosh and Doerge 2004**, *Genetics* 167(2):989-999, PMID 15238547, PMC1470914, doi
  [10.1534/genetics.103.021683](https://doi.org/10.1534/genetics.103.021683) (abstract read through PubMed). The PubMed connector returned no full text and Europe
  PMC's full-text service answered HTTP 500 twice (busy, not a refusal; to be repeated). Not relied on.
- **Kass and Wasserman 1995**, **Watanabe 2009 / 2013**, **Foster and Stine**, **Barron and Cover 1991**, **Hsiao
  1994**: not sought; each appears above only inside a quotation from a source that was read.

No text addressed to an AI assistant was met in any source. Nothing of the owner's went into any request.

**Proposed entries for `docs/references.bib` (not added).** Fields are as the indexes named give them.

```
@article{grunwald2019minimum,
  author = {Gr{\"u}nwald, Peter and Roos, Teemu}, title = {Minimum description length revisited},
  journal = {International Journal of Mathematics for Industry}, year = {2019}, volume = {11}, number = {01}, pages = {1930001},
  doi = {10.1142/s2661335219300018},
  note = {Not in PubMed; fields from Crossref, confirmed against OpenAlex (W2990009472), read 2 December 2026. Full text held as arXiv 1908.08484v2 (18 December 2019), read on Fable on 2 December 2026 (sections 2.1 to 2.5, 3.1)}
}
@article{drton2017bayesian,
  author = {Drton, Mathias and Plummer, Martyn}, title = {A {Bayesian} information criterion for singular models},
  journal = {Journal of the Royal Statistical Society Series B: Statistical Methodology}, year = {2017}, volume = {79}, number = {2}, pages = {323--380},
  doi = {10.1111/rssb.12187},
  note = {Not in PubMed; fields from Crossref, confirmed against OpenAlex (W1530226021), read 2 December 2026. Full text held as arXiv 1309.0911v3 (23 March 2016), sections 1 to 3 read on Fable on 2 December 2026; the published text was not compared}
}
@article{kass1995bayes,
  author = {Kass, Robert E. and Raftery, Adrian E.}, title = {Bayes factors},
  journal = {Journal of the American Statistical Association}, year = {1995}, volume = {90}, number = {430}, pages = {773--795},
  doi = {10.1080/01621459.1995.10476572},
  note = {Not in PubMed; fields from Crossref, confirmed against OpenAlex (W4211177544), read 2 December 2026. Pages 777 to 778 read on Fable on 2 December 2026 as a scan of the published article on the second author's university page (sites.stat.washington.edu/raftery/Research/PDF/kass1995.pdf)}
}
@article{raftery1995bayesian,
  author = {Raftery, Adrian E.}, title = {Bayesian model selection in social research},
  journal = {Sociological Methodology}, year = {1995}, volume = {25}, pages = {111--163},
  doi = {10.2307/271063},
  note = {Not in PubMed; fields from Crossref, confirmed against OpenAlex (W2089763487; both give the first page only, the last page is from the article's own running heads), read 2 December 2026. Pages 134 to 137 read on Fable on 2 December 2026 as a scan on the author's university page (sites.stat.washington.edu/raftery/Research/PDF/socmeth1995.pdf)}
}
@article{volinsky2000bayesian,
  author = {Volinsky, C. T. and Raftery, A. E.}, title = {Bayesian information criterion for censored survival models},
  journal = {Biometrics}, year = {2000}, volume = {56}, number = {1}, pages = {256--262},
  doi = {10.1111/j.0006-341x.2000.00256.x}, pmid = {10783804},
  note = {Fields from the PubMed record, confirmed against Europe PMC, read 2 December 2026. Pages 256 to 258 read on Fable on 2 December 2026 as a scan on the second author's university page (sites.stat.washington.edu/raftery/Research/PDF/volinsky2000.pdf)}
}
@article{luo2013extended,
  author = {Luo, Shan and Chen, Zehua}, title = {Extended {BIC} for linear regression models with diverging number of relevant features and high or ultra-high feature spaces},
  journal = {Journal of Statistical Planning and Inference}, year = {2013}, volume = {143}, number = {3}, pages = {494--504},
  doi = {10.1016/j.jspi.2012.08.015},
  note = {Not in PubMed; fields from Crossref, confirmed against OpenAlex (W2963977223, which gives the online year 2012), read 2 December 2026. Only arXiv 1107.2502v1 (13 July 2011) was read, on Fable on 2 December 2026, for its restatement of the extended BIC of Chen and Chen 2008 (Biometrika 95(3):759-771, doi 10.1093/biomet/asn034), which was not read}
}
```

The row would also cite the keys already held: `rissanen1978modeling` and `hansen2001model` (both still "text was not
read") and `ref26_welling2018`.

## 7. Questions for the owner

Each can be answered without the others. None is answered here.

- **Q1. Is an open link a choice or a number?** Under (16) a link is its own gate and ends at 0 or 1 in nearly every
  case. (1/2) log2 P is the cost of stating a real number to the precision P observations support; a link that is
  exactly 1 states no number. Should an open link be priced as a choice among the candidate links (a code for which
  links are open, about log2 of [candidates / open links] bits each, which does not depend on P), as a real number
  (a precision cost, which grows with P), or as both?
- **Q2. If a link is priced as a real number, are the constant terms kept?** (1/2) log2 P is what is left after
  dropping terms that do not grow with P. In the planted worlds at 300 training perturbations, keeping them roughly
  halves the price (a median of 1.5 to 1.7 nats against 2.85) and the planted links priced out fall from 14 / 12 / 2
  to 5 / 8 / 2, with 3 or 4 unplanted links of about 160 then passing singly where 0 or 1 did. Keeping them makes the
  price a quantity computed from the fitted model, different for each link, instead of one constant. Keep the constant
  price, or the fuller one?
- **Q3. Which count is P for a link?** The sources' rule is that the count should be the one the link's information
  grows with. Candidates: every training perturbation (the proposal); the training perturbations that reach the
  link's module; or, among those, the fewer of the perturbations with and without the symptom. Which?
- **Q4. Does naming which links are open carry a cost of its own**, as naming a member does in (10) ("about log2 N
  for N candidate nodes")? The proposal charges a link nothing for being chosen out of all candidate links. The
  literature's code for a sparse set of real parameters charges both, which in the planted worlds is about twice the
  proposal.
- **Q5. What is the price for?** If it is to keep chance links out, the level needed depends on how many candidate
  links there are and not on P (in the planted worlds the best chance link among about 160 gained 1.2 to 2.9 nats at
  both sizes). If it is a statement of how much evidence a link needs, it grows with P. Which is the purpose (11)
  intends, or both?
- **Q6. Is it acceptable that at a small label count some real links are left out whatever the price?** In the planted
  worlds at 300 perturbations, 3 / 6 / 1 planted links were worth less than 0.1 nat, so no price in the literature
  keeps them without also admitting 24 to 34 chance links.
- **Q7. Should the options be compared on a planted check before one is registered?** The numbers here are with the
  modules, the other links and the readout held at the planted answer, with every planted link at strength 0.9. A
  check that trains the head under each candidate price, with weak links planted too, would show what each price does
  when the rest is learned. Run that before the amendment, or choose on what is here?
- **Q8. Do a module's own numbers (its two query numbers, its scale and its bias) take the same price as a link?**
  (18) counts them as what "a module costs" beside its open links; the row does not say what each is charged. They
  are real numbers, so the precision cost applies to them as it does not to a link that is 0 or 1.
- **Q9. Registering before the draw.** Every option except a tuned weight can be written as a formula before the draw
  and evaluated after it. Is registering the formula, with P left as a symbol, what (13)'s "decide now" asks of the
  price?
- **Q10. Recording a numerical choice.** If the proposed price is kept as it is, should the row record, under the
  modelling rule, that the constant terms are dropped for simplicity and that at small P this leaves out links a
  fuller code would keep?
- **Q11. Sources.** (a) May the six entries of section 6 go into `docs/references.bib`? (b) Does a chapter of an
  edited academic book (Grünwald's tutorial, MIT Press 2005, held as arXiv math/0406077) count as peer reviewed under
  the rule of 27 October, or is it cited only where Grünwald and Roos 2019 says the same? (c) Schwarz 1978 could not
  be read: Project Euclid answered with a check that the visitor is human, and the copies a search found are mirrors.
  Can you open https://projecteuclid.org/euclid.aos/1176344136 and supply the text, or should the row cite it through
  the papers that restate it, saying so?

## Added on filing (2 December 2026, by the session that committed this record)

- `scripts/` and `outputs/` are filed in `docs/records/2026-12/link_price_2026-12-02/`. `pages/` and `text/` (the text
  extracted from saved PDFs, among them articles whose licence is not established) are not filed; they are kept on the
  machine under `data/raw/public_pages/fable_2026-12-02/`, which git does not track.
- Schwarz 1978 has since been read in full, from the published article the owner supplied, by a second Fable pass
  (`docs/records/2026-12/schwarz_grunwald_2026-12-02.md`). It confirms every restatement of section 1.2 and corrects
  three wordings here, which stand as written: Schwarz states none of the four conditions of section 0, item 1 by name
  (his own assumptions are independent identically distributed observations, an exponential family, linear submodels
  and a prior density bounded above and away from zero; the four belong to the later sources, as the table of 1.4
  attributes them); he does not assume equal prior probabilities of the models, the term log α_j going into the
  bounded remainder (section 1.4, last row, and option A's "all link sets equally likely a priori"); and the
  statements that Schwarz was not read are superseded. Its entry is `schwarz1978estimating` (commit 1f3f1c0).
- The six entries of section 6 were added to `docs/references.bib` in commit 1f3f1c0, the owner having answered "yes"
  to Q11 (a). On Q11 (b) the owner answered "leave as-is w/ Grunwald and Roos 2019"; on Q11 (c) the owner supplied
  the article. Europe PMC's full text of PMC1470914 failed a third time and PubMed holds the abstract only; nothing
  relied on it.
- The owner's answers to section 7 are recorded in decision 9.160 of `docs/open_decisions.md`.

## Added 2 December 2026, after filing

The counts of section 3, what each candidate price leaves out and admits, were measured in a fit that cannot represent
the planted world: it gives a module `sigmoid(bias)` on a row the module does not reach, where the planted activation
is 0, and stays 45 to 135 nats above the true model's loss (`docs/records/2026-12/weak_links_2026-12-02.md`, section
1). They stand as written and are not relied on. In a fit that can represent the world, 7 of 333 planted links over
ten worlds gain under 0.1 nat at 300 perturbations, where this record counted 3, 6 and 1 in its three worlds; the
comparison between prices is recomputed in such a fit before a formula is chosen (decision 9.160 (12)).
