# Fable pass: is there a way out for the planted links no price keeps? (decision 9.160, the owner's condition on Q6)

2 December 2026. Research pass on Fable. Read-only on the repository; everything written is in this folder. Every
measurement here is on **synthetic planted worlds** (the worlds of `experiments/run_planted_head_checks.py`, check A, at
commit `ea26004`, and two variants built here); nothing was trained on the project's labels (9.160 (5)), and nothing here
is a measurement on the current graph or encoder.

Progress log: `weak_links_2026-12-02.progress.md`. Scripts: `scripts/`. Outputs: `outputs/`. Saved sources: `pages/`
(PDFs with address, time and SHA-256), text extracted from them in `text/`, index records in `pages/bib/`.

## 0. Short answers

1. **The premise needs a correction before the question is answered.** The price pass's "3, 6 and 1 planted links worth
   under 0.1 nat" were measured in a model that cannot represent the planted world. Its fit holds the planted links at
   0.9 and gives a module an activation `sigmoid(scale * value + bias)`, which is 0.23 to 0.49 on a row the module does
   not reach, where the planted activation is exactly 0 (the reach-boundary step row 9.158 names under "Withdrawn"). The
   fit therefore stays 45, 71 and 135 nats above the true model's loss in worlds 0, 1 and 2 at 300 perturbations, with
   leaks of 0.1 to 0.38 where 0.05 is planted, and those inflated leaks absorb a removed link (section 1). Every one of
   those ten links is planted at 0.9; with everything else at the truth each is worth an expected 6 to 30 nats.
2. **With the model well specified, the finding survives in a smaller and differently caused form.** With the planted
   activations known and every link and leak of a symptom fitted freely, over ten worlds at 300 perturbations 7 of 333
   planted links gain under 0.1 nat and 32 under 1 nat, while 173 of 1587 chance links gain over 0.1 nat and 26 over
   1 nat. At 1200 perturbations no planted link gains under 1 nat. The cause is not weakness of the link: 24 of the 32
   sit on a symptom with 4 or 5 other planted modules (median label rate 0.89), where the other links and the leak can
   stand in for the missing one (section 2.3).
3. **"No way out" holds for the labels alone, as a limit and not as a property of any price.** For 83 of those 333
   links there is a model without the link (the symptom's other links and leak re-chosen) so close to the truth that
   *any* procedure reading the labels must err with summed probability above 0.05 when asked to tell the two apart, and
   for 5 above 0.25 (Le Cam's two-point bound, section 2.3). All 7 links under 0.1 nat and 28 of the 32 under 1 nat are
   among the 83. For links planted at 0.3 (9.159 (2)) the limit is much wider: 155 of 165 at 300 perturbations, 69 of
   165 at 1200. The literature states limits of this kind (section 2.1); none is derived for a noisy-OR head, and the
   closest results assume a symmetric link function and a random or orthogonal design, which this head does not have
   (section 2.2).
4. **The limit is in the labels, not in the world, so there are ways out; each uses something other than these labels,
   and each has a cost under the project's rules** (section 3). In brief:
   - (a) an outside prior per link can recover what the labels cannot, in proportion to how good the outside knowledge
     is, and is "prone to bias" (Roeder and Wasserman). Here it would put outside claims about which mechanism causes
     which symptom into the one place the nosology is read from, and the outside sources that hold such claims were
     largely built from the same drug labels and gene-phenotype annotations the project trains on.
   - (b) sharing strength: a prior that treats all links alike **cannot change which links are kept**, only where the
     cut falls (it is a price chosen by the data); measured, it kept 0 of the low-evidence planted links. A prior that
     pools a module's links across *related* symptoms did help when the relatedness was real and given: 266 / 301 / 323
     planted links kept at no more than 0 / 2 / 5 chance links per world, against 235 / 258 / 280 for the labels alone
     (of 391; 300 perturbations). When relatedness was estimated from the labels it did worse than the labels alone,
     and when the groups meant nothing an unregularised version admitted 47 chance links (section 4).
   - (c) graded labels: the project's sources do hold frequencies the head does not read (SIDER ranges for drugs, HPO
     qualifiers and counts for genes, Phenopacket Store k of n); OnSIDES holds none. They are used only to decide which
     pairs count as positives. What they could add depends on a model of what a frequency is, which the sources read
     here do not supply (section 5).
   - other routes: more or different perturbations (the limit recedes with the count and is set by how many modules
     share a symptom); evidenced negatives; not forcing a yes or no per link; and the form of the link itself, which in
     these worlds matters more than any price (section 3.4).
5. **What could not be measured**: any route on the project's own labels (ruled out by 9.160 (5)); a trained head
   (everything here holds the modules and their activations at the truth); route (a), because a planted world has no
   outside knowledge except what one plants, so a run would return its own assumption; route (c) for the same reason.

## 1. What the price pass measured

`docs/records/2026-12/link_price_2026-12-02/scripts/link_prices.py` takes its model from the reading of 1 December:
planted links held at 0.9, each module's `scale` and `bias` and each symptom's leak fitted for 1500 Adam steps from
scale 1, bias 0 and the label rate, and a planted link's "worth" the loss after zeroing it and refitting for 150 steps,
minus the loss before.

| World, 300 perturbations | 0 | 1 | 2 |
|---|---|---|---|
| Loss of the true planted probabilities, nats | 1486.66 | 1744.48 | 1838.36 |
| The price pass's fit (`lik_full_nats` in its JSON) | 1533.97 | 1818.33 | 1975.30 |
| The same form evaluated at the planted scale, bias and leak | 1578.21 | 1879.94 | 2164.73 |
| The same form fitted from there, 2000 steps | 1531.69 | 1815.59 | 1972.97 |
| Planted links "worth" under 0.1 nat: price pass / from the truth start | 3 / 2 | 6 / 3 | 1 / 1 |

(`scripts/check_oracle.py`, `scripts/check_oracle_truth_start.py`, `outputs/oracle_truth_start_P300.log`.) A model with
free parameters that contained the truth would fit at or below the first row. This one stays 45 to 135 nats above it
from either start, so the truth is outside it. The reason (`scripts/why_misspecified.py`,
`outputs/why_misspecified_seed2.log`): `planted_activation` multiplies by `module_reached`, so a module's activation on
a row it does not reach is 0, while the fitted form gives such a row `sigmoid(bias)`, which at the planted scale and bias
is 0.23 to 0.49; modules are unreached on 6 to 65% of rows in world 2. The fitted leaks end at up to 0.38 against a
planted 0.05. Row 9.158 already records this step ("the gap it closed is a step the synthetic world itself puts at the
reach boundary") as the reason the reached offset was withdrawn; the price pass's limits (i) to (v) do not name it.

What follows for the price pass, stated narrowly. Its counts at each price (its section 3 table) are counts in that
misfitting model, in which a high leak makes any one link on a busy symptom nearly free to remove; the worth is also a
difference between two non-nested fits (link at 0.9 against link at 0), which is why it goes negative (to -2.4). The
ten links are not weak in the world: `scripts/diag_weak.py` gives the expected loss of removing each, with everything
else at the truth, as 10.9, 9.1, 15.1 (world 0), 6.2, 30.1, 6.1, 8.3, 8.5, 25.2 (world 1) and 23.1 nats (world 2). They
share one feature: each is on a symptom carrying 3 to 5 planted modules, with a label rate of 0.74 to 0.90 and 60 to 86%
of the link's active rows also covered by another planted module. Whether the price pass's comparisons between prices
change under a well-specified fit was not redone here beyond the three prices in section 2.3.

## 2. Is there a limit no method can pass with these labels?

### 2.1 What the literature says

- **Detection has a boundary below which every test fails.** Donoho and Jin (2004, read in full text, the IMS reprint
  on arXiv) study n independent tests of which a small fraction carry a signal: "The detection boundary separates the
  detectable region from the undetectable region. For the estimable region, it is possible not only to detect the
  presence of nonzero means, but also to estimate those means" (Fig. 1). Two things follow that bear on Q6. Below the
  boundary no test, however built, has power. And there is a band between the two boundaries where one can tell *that*
  some signals are present without being able to say *which*; naming the links is the harder task.
- **For yes-or-no outcomes there is a second component: the design.** Mukherjee, Pillai and Lin (2015, read in full
  text) : "if the design matrix sparsity index is too high, we show that no signal can be detected irrespective of its
  strength", a phenomenon "which does not occur in the case of Gaussian linear regression", with the reason given as
  "If the support of β under the alternative does not intersect the support of a row of the design matrix X, the
  observation corresponding to that particular row does not provide any information about the alternative hypothesis."
  In the project's terms: a perturbation informs a link only as far as it activates that link's module, and a yes-or-no
  label caps what one perturbation can say however strong the link.
- **Recovering the set has necessary conditions for any decoder.** Wainwright (2009; the technical report on arXiv was
  read, not the published article) derives "a set of necessary conditions that any decoder, regardless of its
  computational complexity, must satisfy for perfect recovery", in terms of sample size, dimension, sparsity and the
  smallest nonzero coefficient, for Gaussian linear observations with a Gaussian random design. Reeves and Gastpar
  (2013, abstract only, through Consensus) add that at a fixed sample-to-dimension ratio and fixed signal-to-noise "the
  optimal sparsity pattern estimate will have a constant fraction of errors". Gao and Stoev (2020, abstract only):
  below the boundary for exact recovery "no thresholding estimators (including ones with data-dependent thresholds)
  can achieve perfect support recovery".
- **The noisy-OR itself appears in the group-testing literature** as "dilution" noise with false positives: Aldridge,
  Johnson and Scarlett (monograph; the 2026 second edition on arXiv was read in part) give "p(1 | m, ℓ) = 1 − (1 − φ)ϑ^ℓ"
  as the model that "combines the addition and dilution models" (eq. 3.20), which is a noisy-OR with leak φ and one
  link strength 1 − ϑ for all items. Its converse theorems ("Any algorithm (adaptive or nonadaptive) ...", Theorem 1.1)
  are for a designed, random pooling of items and a common strength, not for fixed, overlapping module activations.

### 2.2 Do the assumptions fit links of a noisy-OR head?

| Assumption in the sources | Here |
|---|---|
| A linear or symmetric-link model: Mukherjee et al. take the link "θ ... symmetric around 0", "logistic and probit" | The noisy-OR is neither: `1 − p = (1 − leak) Π (1 − l a)`; additive on the scale of log(1 − p), with links bounded in [0, 1]. No source read derives a boundary for it. |
| A random or near-orthogonal design (Gaussian ensembles; "low correlation among the columns") | Module activations are fixed by the graph and the perturbations, overlap heavily (a module is reached on 35 to 99% of rows in these worlds), and several modules share a symptom. This is the direction in which the published limits get worse, not better. |
| Asymptotics in n and p with sparsity as a power of p | 300 to 1200 perturbations, 192 candidate links. The results give the shape of the limit, not a number for this size. |
| The other parameters are either known or part of the same sparse vector | Each symptom also has a leak, and each module a scale and bias. In section 2.3 these are what make a link unidentifiable. |
| Every observation is a labelled yes or no | The registered likelihood is positive-unlabelled (9.90): an unlabelled pair is a no only with the labelling propensity discounted, which lowers the information per pair further. Not modelled in these worlds, where every label is observed. |

So the literature supports the *kind* of statement the owner was asked about (a limit that no method passes, more severe
for yes-or-no outcomes and for sparse or overlapping designs) but does not give the limit for this model. For that the
pass computed a bound directly.

### 2.3 A bound computed on the planted worlds

**The bound.** For two fixed distributions P and Q of the labels, any rule that says "P" or "Q" has
P(wrong under P) + P(wrong under Q) ≥ 1 − TV(P, Q) ≥ ½ (Σ √(pq))² = ½ exp(−2 B), where B is the Bhattacharyya distance,
which for independent labels is a sum over rows. (The second step is Cauchy-Schwarz: (Σ√(pq))² = (Σ√min·√max)² ≤
Σmin · Σmax ≤ 2 Σmin. The inequality is standard, usually credited to Le Cam; it is derived here and no textbook was
read for it.) A method that decides whether link (k, s) is open has to be right both when the truth is the planted
model and when it is any model without the link, so the bound for the *closest* such model is a floor for every method
that uses the labels alone, whatever its price. Two versions (`scripts/pooling_worlds.py`, `scripts/limit_mimic.py`):
"oracle", where the alternative is the truth with only that link removed (everything else known to the method), and
"mimic", where the symptom's other 15 links and its leak are re-chosen to be as close to the truth as possible. The
planted activations are taken as known in both, which favours the method.

Totals over ten worlds per row; a link counts when the floor on the summed error exceeds the figure given.

| World | Perturbations | Planted links | Oracle floor > 0.05 | Mimic floor > 0.05 | Mimic floor > 0.25 | Profile gain < 1 nat (of which mimic > 0.05) | < 0.1 nat |
|---|---|---|---|---|---|---|---|
| A: all links 0.9 | 300 | 333 | 3 | 83 | 5 | 32 (28) | 7 |
| A | 1200 | 333 | 0 | 2 | 0 | 0 | 0 |
| B: links of 0.9 | 300 | 168 | 0 | 15 | 0 | 4 (3) | 1 |
| B: links of 0.3 | 300 | 165 | 84 | 155 | 85 | 87 (87) | 41 |
| B: links of 0.3 | 1200 | 165 | 8 | 69 | 9 | 24 (23) | 6 |
| C: links of 0.3, related symptoms | 300 | 180 | 116 | 173 | 115 | 117 (117) | 64 |
| C: links of 0.3 | 1200 | 180 | 23 | 108 | 28 | 46 (44) | 15 |

(`outputs/mimic_summary.txt`, `outputs/pooling_summary.txt`. World A is the check's own; B plants each link at 0.9 or
0.3 with equal probability, as 9.159 (2) rules for the rerun; C also groups the 12 symptoms in 4 groups of 3 and gives
each module a home group. "Profile gain" is the likelihood gained by the link when all 16 links and the leak of its
symptom are fitted freely, against the same fit with that link at 0.)

**What sets the limit for a link of 0.9** is how many other planted modules share its symptom. In world A at 300
perturbations the mimic floor exceeds 0.05 for 0 of 22 links alone on their symptom, 0 of 68 with one other, 2 of 72
with two, 12 of 84 with three, 57 of 75 with four and 12 of 12 with five. With the other links known (oracle) only 3 of
333 are affected. So for strong links this is an identifiability limit: the labels cannot say which of several
co-active modules causes a symptom that is present on most rows. For links of 0.3 the limit is there even with
everything else known (84 of 165), and that part is a plain shortage of information.

**How the labels alone do against it.** At 300 perturbations in world A the largest gain of a chance link averaged 2.5
nats per world (1.0 to 5.9), the same order as at 1200 (2.3; 1.7 to 3.5), as the price pass found. A price of 0.1 nat
leaves out 7 planted links and admits 173 chance links of 1587; 1 nat, 32 and 26; (1/2) ln P, 73 and 2. In world B the
same three prices leave out 42, 91 and 150 of 333 (41, 87 and 136 of them links of 0.3) and admit 183, 27 and 3. The
qualitative statement in 9.160 therefore stands: at a small label count there are planted links that no price keeps
without admitting several times as many chance links. The numbers and the cause differ from the price pass's.

**Limits of this computation.** The floor is a lower bound, not the achievable error; 0.05 and 0.25 are illustrative
cut-offs for "not reliably" and "barely better than a coin". Modules and activations are held at the truth, links are
free strengths and not gates, there is no positive-unlabelled propensity, and the worlds are small (16 modules, 12
symptoms). The mimic was found by local optimisation from two starts, so a closer one may exist, which would only raise
the counts.

## 3. The ways out, and what each costs this project

A common frame first. Section 2.3 says the labels cannot tell the planted model from a mimic. Anything that tells them
apart must therefore bring information the labels do not hold, or change what is asked. There are four places it can
come from: knowledge about a link from outside the labels (a); an assumption that links resemble one another (b); more
informative observations (c, and more or different perturbations); or a weaker question than "which links are open".

### 3.1 (a) An informative prior per link from outside knowledge

**What it can recover.** In the description-length terms of 9.160 this is the "luckiness" of refined MDL: a code may
give some hypotheses shorter codes than others, and the function that does so "has to be chosen by the user"
(`grunwald2019minimum`, quoted in the price pass, section 3). In testing terms it is a weight per hypothesis. Roeder and
Wasserman (2009, read in full text): "If the weights are informative, the procedure improves power substantially, but,
if the weights are uninformative, the loss in power is usually small", and "sparse weights (few large weights and
minimum weight close to 1) lead to huge power gains for well specified weights, but minute power loss for poorly
specified weights". They also name the risk: "External weights are prone to bias, while estimated weights are prone to
variability." Ignatiadis et al. (2016, abstract only) state the condition a data-derived weight must meet: covariates
"independent of the P-values under the null hypothesis but informative of each test's power or prior probability of
the null hypothesis". A prior can lower a favoured link's price by its log prior odds, so a link under the floor of
section 2.3 can be kept, but then it is kept *because of the prior*: the labels still cannot tell it from its mimic.

**Conditions.** The outside knowledge must be about the link (this module to this symptom), must be right more often
than not, and must not have been derived from the labels it is then combined with.

**What it would cost here.**
- *The purpose of the nosology.* The registered readout is "For each symptom, its column of the module-to-symptom link
  probabilities ... clustering the symptoms by it is the nosology question stated in the model's terms"
  (`docs/preregistration.md`, item 26), and the owner's description of the project is "mechanistically identifiably
  predictive nosology" (9.77). The links are the one layer learned from the labels alone; the graph beneath them is
  already outside knowledge. A prior on the links from outside mechanism-to-symptom claims would write existing
  nosology into the layer the new one is read from, and it would act hardest exactly on the links the labels cannot
  speak to, so the readout there would return the prior.
- *Independence.* The outside sources that state target-to-side-effect or gene-to-phenotype relations were built from
  the project's own kinds of label. `kuhn2013systematic`, already in the bibliography, derives its protein-to-side-effect
  links from drug labels and drug targets ("Of 1428 side effects studied, 732 were predicted to be predominantly caused
  by individual proteins", abstract as held in `docs/references.bib`); the genetic sources (`nguyen2019phenotypes`,
  `minikel2025sideeffects`, `duffy2020tissue`) use gene-phenotype annotations, which are the project's gene labels.
  Drug labels themselves carry class knowledge: the label "is required to list the adverse reactions that occur with
  the drug and with drugs in the same pharmacologically active and chemically related class"
  (`fda2006adversereactionsguidance`, as held in the bibliography). A prior built from these counts the same evidence
  twice, which the weighting literature's condition above excludes. This pass did not survey which outside sources are
  independent of the labels; that would be a pass of its own.
- *The lockbox.* A prior source that covers held-out perturbations brings their labels into training by another door;
  9.134 requires that sourcing be drawn "from the training portion only, after the held-out split is fixed".
- *The modelling rule.* A prior stating known physiology is not a numerical choice, so the rule does not forbid it; it
  would need its sources curated to the two-source standard, per link.
- *9.160 (5).* Its worth cannot be shown on planted data except by planting how good the prior is.
- *What already exists.* The trainer has soft priors per perturbation and symptom pair from literature grades D and E,
  off by default (`experiments/run_main_model.py`, `build_soft_priors`), and edge priors on the graph (9.57). Neither is
  a prior on a module-to-symptom link, and with modules re-formed each epoch (9.158) an outside claim about a named
  mechanism has no fixed module to attach to.

### 3.2 (b) Sharing strength across links

Two different things go by this name and they behave oppositely.

**A prior that treats every link alike** (one open rate, or one distribution of strengths, estimated from all links:
the adaptive shrinkage of Stephens 2017, abstract only, is the standard form; empirical Bayes). Each link's posterior odds are the same prior odds times its
own likelihood ratio, so the order of the links by evidence is unchanged; only the cut moves. It is a price chosen by
the data. That is useful for 9.160 (it adapts the price to how sparse the links are without tuning on held-out labels)
but it cannot keep a planted link that a chance link outranks. Measured: 0 of the planted links with gain under 1 nat
kept, in every world (section 4).

**A prior that says which links resemble which** (a module's links to related symptoms rise and fall together). This
is what the genomics literature reports gains from. Urbut et al. (2019, abstract only): modelling "arbitrary
correlations in effect sizes among conditions ... increases power, improves effect estimates". The theory states the
condition. Obozinski, Wainwright and Jordan (2011, read): with supports shared across K responses, block
regularisation "never harms performance relative to an ordinary Lasso approach and can yield substantial improvements
in sample complexity (up to a factor of K) when the coefficient vectors are suitably orthogonal", this "if the design is
uncorrelated on the active rows". Negahban and Wainwright (the 2009 technical report read; published 2011): pooling
"yields improved statistical efficiency if the overlap parameter is large enough (α > 2/3), but has worse statistical
efficiency than a naive Lasso-based approach for moderate to small overlap (α < 2/3)", so "some caution needs to be
exercised". The two papers differ on whether pooling can hurt; they study different penalties (ℓ1/ℓ2 and ℓ1/ℓ∞), and
the second is the one that models partial overlap.

**Conditions.** Related symptoms must really share modules; the relatedness must be known or reliably estimable; and
the design must let the pooled links be separated (the sources assume low correlation, which section 2.2 says this head
lacks).

**What it would cost here.**
- *Where relatedness comes from.* From an outside classification of symptoms (a terminology's hierarchy, clinical
  syndromes) it is route (a) again in a weaker form, and it is circular for the nosology in a specific way: the readout
  clusters symptoms by their link columns, and a prior that pulls the columns of "related" symptoms together produces
  the clusters it was told. Estimated from the labels it is data-defined, but section 4 measured it too noisy to help
  at these sizes.
- *The readout.* Either way the prior acts on the registered readout object itself, so item 26's description would
  have to say that the columns were fitted under a prior that pools them.
- *The modelling rule.* There is a physiological statement behind it (one mechanism producing several related
  symptoms), so it is not purely numerical; its strength and form are statistical choices that would be recorded with
  their justification.
- *The lockbox and 9.160 (5).* Its parameters are fitted with the head on training labels, and it can be registered as
  a formula before the draw and compared on planted data, as section 4 does.

### 3.3 (c) More informative labels

**What it can recover.** A graded outcome carries more information per observation than its yes-or-no cut. Fedorov,
Mannino and Zhang (2009, abstract only): "For normally distributed data, this loss in terms of Fisher's information is
at least 1-2/pi (or 36%). In other words, 100 continuous observations are statistically equivalent to 158 dichotomized
observations. The amount of information lost depends greatly on the prior choice of cut points". That figure is for a
normal outcome cut at its best point; a cut far from the middle loses more. For the limit of section 2.3 a grade would
matter in a particular way: where several modules are active together, a yes says only that at least one caused the
symptom, while a frequency that rises with the number or strength of active causes could tell them apart. Galeano et
al. (2020, abstract only) show label frequencies carry learnable structure: they predict "the frequencies of drug side
effects" for "759 structurally and therapeutically diverse drugs and 994 side effects".

**Conditions.** A model of what the grade measures. The head's output is the probability that a pair is labelled (9.90:
"f the probability that the link is real"); a label frequency is the share of treated patients who had the event in
some trial at some dose. Using it needs a stated relation between the two (for example incidence rising with the
noisy-OR's probability or with exposure), and the grades must be comparable across perturbations.

**What the project's sources hold** is section 5. **What it would cost here.**
- `label_likelihood` is a registered rule (`positive_unlabelled`); a graded likelihood is an amendment, owed before the
  draw like the rest of 9.158.
- The frequencies already decide *which pairs are positives* (gene pairs at 0.30 or more, drug pairs at 1% or more or
  two label sources, `experiments/build_label_selection.py`); a likelihood that reads them would have to be reconciled
  with that rule so one number is not used twice in incompatible ways.
- *The modelling rule* arguably points toward grades: incidence that rises with exposure is closer to physiology than a
  yes or no, and 9.158 (5) and 9.153 already read a drug over exposure levels. Against that, the repository's own
  evidence layer records that "label frequencies are not comparable across labels", "SIDER reports no patient counts"
  and a frequency is "not placebo-controlled" unless a placebo arm is given
  (`mechanistic_pathway_learning/evidence/evidence_reports.py`).
- *9.160 (5).* On planted data a graded label has to be planted with a rule for how the grade arises, and the result
  restates the rule: if a frequency is k of n patients each drawn with the head's probability, n patients are worth n
  labels by construction. That was not run because it would show nothing the assumption does not already say.

### 3.4 Other routes the sources and the measurements point to

1. **More perturbations, or perturbations that separate modules.** The limit recedes with the count (world A: 83 links
   under the mimic floor at 300 perturbations, 2 at 1200) and is set by co-activation (0 of 90 links with at most one
   other planted module on the symptom, against 69 of 87 with four or five). Mukherjee et al.'s point is the same: a
   row informs a link only where it touches it. A perturbation that activates one of several co-active modules without
   the others is worth more than many that activate all of them. Whether the project's gene perturbations do this for
   its drug-defined modules is not something this pass could measure without the current graph.
2. **Evidenced negatives.** Under the positive-unlabelled likelihood an unlabelled pair is weak evidence against a link
   (the propensity discounts it); an assessed absence is strong evidence. The repository already holds three kinds, each
   off by default and the owner's call (9.92: Phenopacket Store exclusions, never-above-placebo, the statin trials).
   This is a more informative label of a different kind from a grade, and needs no new likelihood.
3. **Not forcing a yes or no.** Donoho and Jin's band between the detection and estimation boundaries is where one can
   say that links are present without naming them. A head that keeps weak links as small strengths (ridge-like), or a
   report that gives each link its evidence and how often it is selected across refits (`meinshausen2010stability`)
   instead of an open set, loses nothing to the limit but stops claiming the set. It trades against 9.158 (11) and (16),
   which want links that are exactly zero and countable, and against "identifiably" in the project's aim.
4. **A rule that admits a stated share of chance links.** The prices in 9.160 aim at admitting none. Roeder and
   Wasserman describe the alternative of controlling the false discovery rate; in the worlds here, accepting up to 2 or
   5 chance links per world raises the planted links kept from 266 to 304 or 316 of 333 (A, 300 perturbations) and from
   199 to 239 or 261 (B). The links recovered this way cannot be told from the chance ones admitted with them.
5. **The form of the link**, open under 9.159. Measured in passing: with a link forced to be exactly 0 or 1 (9.158
   (16)), 110 of 333 planted 0.9-links in world A, and 205 of 333 planted links in world B, gain under 0.1 nat at 300
   perturbations (64 and 185 at 1200), because a link of 1 says a fully active module always produces the symptom and
   one contrary row is costly. With a free strength the counts are 7 and 42. In these worlds this choice moves more
   planted links than any price or any pooling arm. It is a profile at strength 1 with the rest refitted, on known
   activations; a trained gate was not run.
6. **Fewer candidates.** Restricting which links may open lowers the bar set by the best chance link (it grows with
   the number of candidates, as the price pass found), not the information in a link, so it helps links just under the
   bar and not those under the floor.

## 4. What (b) recovers in the planted worlds (measured)

**Setup** (`scripts/pooling_worlds.py`, `scripts/run_batch.sh`, `scripts/summarise_pooling.py`,
`scripts/group_arm_ridge.py`; 60 configurations, `outputs/pool_{A,B,C}_seed{0..9}_P{300,1200}.json`,
`outputs/pooling_summary.txt`, `outputs/group_arm_ridge_summary.txt`). Worlds A, B and C as in section 2.3, ten seeds
each, 16 modules by 12 symptoms = 192 candidate links per world. The modules and their planted activations are known.
Per symptom, the leak and all 16 link strengths are fitted by bounded L-BFGS. Each candidate link gets a likelihood
ratio for "open with some strength in [0, 1]" against "closed" (the profile likelihood integrated over a grid of 11
strengths, the other links and the leak refitted at each). The arms differ only in the prior odds they multiply it by:

- **alike**: one open rate for all links, fitted across the 192 by EM;
- **module and symptom rates**: each module and each symptom has its own open rate (a sum on the logit scale, ridge 1);
- **given groups**: a link's prior odds rise with the average posterior of the same module's links to the other two
  symptoms of its group, with a weight β fitted with a ridge and kept in [0, 4]. The groups are *given*. In C they are
  the planted ones, which is the most favourable case there can be; in A and B they are consecutive triples and mean
  nothing;
- **learned neighbours**: the same with each symptom's two "relatives" being the two symptoms whose training labels
  correlate most with its own.

Planted links kept when at most 0 / 2 / 5 chance links per world are admitted, by each arm's ranking; totals over ten
worlds. This compares the arms at the same number of wrong links, which a comparison at each arm's own cut would not.

| World, perturbations (planted) | Labels alone | Alike | Module and symptom rates | Given groups | Learned neighbours |
|---|---|---|---|---|---|
| A, 300 (333) | 266 / 304 / 316 | 266 / 309 / 322 | 263 / 297 / 313 | 266 / 309 / 322 | 233 / 264 / 282 |
| A, 1200 (333) | 330 / 333 / 333 | 332 / 333 / 333 | 333 / 333 / 333 | 332 / 333 / 333 | 331 / 333 / 333 |
| B, 300 (333; 165 at 0.3) | 199 / 239 / 261 | 198 / 229 / 264 | 189 / 221 / 235 | 198 / 228 / 263 | 193 / 211 / 233 |
| B, 1200 (333) | 295 / 304 / 311 | 298 / 308 / 317 | 289 / 300 / 309 | 298 / 308 / 317 | 282 / 300 / 307 |
| C, 300 (391; 180 at 0.3) | 235 / 258 / 280 | 227 / 262 / 284 | 208 / 235 / 260 | **266 / 301 / 323** | 198 / 227 / 263 |
| C, 1200 (391) | 316 / 331 / 343 | 318 / 344 / 355 | 315 / 330 / 344 | **337 / 353 / 360** | 280 / 291 / 306 |

**Readings.**

1. *A prior that treats links alike recovers nothing.* Its column differs from the labels' by a few links either way,
   which is the difference between ranking by an integrated and by a maximised likelihood. At its own cut (posterior
   above one half) it kept none of the planted links with gain under 1 nat in any world (0 of 32, 0 of 91, 0 of 130 in
   A, B, C at 300 perturbations) and admitted 4, 3 and 0 chance links of about 1590. It behaves as a price near the
   level that admits no chance link, found without tuning.
2. *Pooling across related symptoms helps when the relatedness is real and known.* In C the given-groups arm keeps 31,
   43 and 43 more planted links of 391 at 300 perturbations and 21, 22 and 17 more at 1200, at the same number of chance
   links. In number that is a quarter to a third of the 130 planted links the labels alone leave under 1 nat at 300
   perturbations (which links they are was not traced). It does not reach most of them: 117 of the 180 links of 0.3 are under 1 nat there and 173 are under
   the mimic floor.
3. *When the groups mean nothing it does no harm if regularised and real harm if not.* With the ridge, β falls to
   0.1 to 0.3 in A and B and the column equals the "alike" arm. In the first version, with β free, it ran to large
   negative values in several worlds and at its own cut admitted 47 chance links in A at 300 perturbations (30 of them
   in one world) and 12 in B (`outputs/pooling_summary.txt`, arm `group`). The measurement supports Negahban and
   Wainwright's caution, not Obozinski et al.'s "never harms", for a prior of this self-reinforcing kind.
4. *Relatedness learned from the labels made things worse*, in every world and at both sizes (C at 300: 198 / 227 /
   263 against 235 / 258 / 280). In C only 41% of a symptom's two learned relatives were in its planted group at 300
   perturbations and 59% at 1200; a pooling weight fitted to wrong relatives then moves evidence between unrelated
   links. Other ways of learning relatedness (from the fitted links themselves, as multivariate adaptive shrinkage
   does) were not tried.
5. *Module and symptom open rates do not help here*, and cost a little; the planted worlds give every module 1 to 3
   links, so there is nothing for a per-module rate to find. Where modules differ much in how many symptoms they touch
   this arm could behave differently; these worlds do not test that.
6. *The cut is a separate matter from the ranking.* At posterior one half the given-groups arm in C at 300 kept 221
   planted links with no chance link, fewer than the 235 the labels' ranking allows at no chance link and far fewer
   than its own ranking allows (266). So pooling would be used to order the links, with the price of 9.160 still
   deciding the cut.

**What these measurements cannot say.** They hold the modules and activations at the truth, so they are an upper
limit on what any of the arms does inside a trained head with re-formed modules. The groups are small (three symptoms)
and clean; the pooling arm is one simple form and not the methods of the genomics papers; ten worlds per cell, with
world-to-world spread visible in the per-seed counts in the summary files. Route (a) and route (c) were not measured,
for the reason given in section 0, item 5.

## 5. What the project's label sources hold (route c)

Read: `docs/data_sources.md`, `configs/registered_rules.json`, decisions 9.90, 9.92 and 9.134,
`experiments/build_label_selection.py`, and under `mechanistic_pathway_learning/`: `evidence/load_drug_label_events.py`,
`evidence/load_onsides_label_events.py`, `evidence/assemble_evidence_table.py`, `evidence/evidence_reports.py`,
`evaluation/experiment_data.py`.

| Source | What it holds beyond yes or no | Where it goes now |
|---|---|---|
| SIDER 4.1 (`meddra_freq.tsv.gz`), drugs | per label statement: "placebo_flag, frequency_text, frequency_lower, frequency_upper"; treatment and placebo arms as separate rows; no arm sizes ("SIDER reports no patient counts") | The mean of the treatment-arm midpoints becomes the event's `label_frequency`. Used by the selection rule (kept at 1% or more, or when two label sources agree) and by the never-above-placebo comparison. |
| OnSIDES v3.1.1, drugs | the label section (adverse reactions, boxed warning, warnings and precautions, US labels only) and the number of distinct labels; "OnSIDES carries no frequencies and no label dates" | Presence; a drug known to OnSIDES alone "is never judged" on frequency. |
| HPO annotations (`phenotype.hpoa`), genes | "frequency qualifiers" (obligate, very frequent, frequent, occasional, very rare) and counted frequencies such as "3/7" | The largest midpoint becomes `label_frequency`; pairs at 0.30 or more are kept, the rest and those with no frequency set aside. |
| Phenopacket Store, genes | "k observed of n assessed per (perturbation, symptom)", and exclusions | Optional flags: k/n as a frequency where HPO gives none; exclusions as evidenced negatives (9.92, off by default). |
| FAERS through openFDA, drugs | disproportionality per drug and symptom | "entering the reliability fit as a soft class and never as" a label (`docs/data_sources.md`). |
| Evidence grades A to E | an ordinal grade of the kind of evidence, not of the symptom | A and B make positives; C masked under the `better_v2` selection; D and E "soft priors by design ... never labels". |

**What the head uses.** The registered likelihood counts each kept pair once as labelled, unlabelled or an evidenced
negative: "Every counted pair weighs 1: the evidence weights ... are not read" (9.90). The loader does carry the
frequencies to the model's doorstep (`ExperimentData.frequencies`, "[num_perturbations, num_symptoms] reported frequency
of a positive pair, NaN when unknown or negative"), and a search of the repository for readers of that array found only
loaders, the selection script and diagnostics; no model or loss code reads it. So: **yes, the sources carry
frequencies the head does not use, for drugs with a SIDER frequency and for genes with an HPO or Phenopacket
frequency; OnSIDES, the current-label slice, carries none.**

**What could not be established.** How many of the pairs the selection keeps carry a frequency, and of which kind:
`data/processed` is not on this machine. The only counts found are in `docs/generated/set_aside_pair_sensitivity.md`,
whose header says "Every number below is superseded"; it lists among 245 held-out perturbations of a pilot on an early
graph 243 drug pairs "with no frequency, one label source" and 16 gene pairs "with no frequency" beside 478 kept
positives. That is history and says nothing reliable about the current tables. Also not established: whether a SIDER
frequency for one drug and symptom is comparable with another's (the repository's own limitation text says it is not),
which is the condition section 3.3 names.

## 6. Where the sources disagree, do not answer, or were not read

- **No source gives a detection or recovery limit for a noisy-OR regression with fixed, overlapping activations.** The
  binary-regression result assumes a symmetric link; the group-testing results that do use the noisy-OR form assume a
  designed random pooling. Section 2.3's bound is this pass's own computation on synthetic worlds, with a standard
  inequality that was derived here and not checked against a textbook.
- **Whether pooling across tasks can hurt**: Obozinski et al. say their penalty "never harms" under an uncorrelated
  design; Negahban and Wainwright find a different penalty worse than no pooling below two-thirds overlap. The
  measurement here sides with caution for a self-reinforcing prior, on one simple form of it.
- **How much a graded adverse-event label adds for identifying causes** is not answered by anything read. Fedorov et
  al. is about a normal outcome and its best cut; Galeano et al. is about predicting frequencies, not about what they
  identify. No source read models a label frequency as a function of mechanism activation.
- **Whether an outside prior exists that is independent of the project's labels** was not surveyed.
- **Read as abstract only** (PubMed or Consensus): Urbut et al. 2019, Stephens 2017, Ignatiadis et al. 2016, Galeano et
  al. 2020, Fedorov et al. 2009, Reeves and Gastpar 2013, Gao and Stoev 2020. Altman and Royston 2006 (BMJ) has no
  abstract in PubMed and was not read; nothing rests on it. **Read as the arXiv technical report and not the published
  article**: Wainwright 2009, Negahban and Wainwright 2011. **Read in a later edition than the published one**:
  Aldridge, Johnson and Scarlett (arXiv v4, "Second Edition", 14 May 2026; the indexed publication is the 2019 first
  edition). The quoted equations should be checked against the 2019 text before the entry is relied on.
- **Indexes disagree on one field**: Obozinski et al. is 2011 in Crossref and on the article, 2010 in OpenAlex.
- **Transient failures, repeated and resolved**: Europe PMC answered 503 once (PMID 18389492) and returned an empty
  answer once (PMID 16675816); both were read on a second request. No page refused the reader; no robots rule or human
  check was met. No text addressed to an AI assistant was found in any source.
- **Limits of the measurements** are stated at the end of sections 2.3 and 4. The largest: everything is at the planted
  modules and activations, on free link strengths, with every label observed.

## 7. Sources

Already in `docs/references.bib`, cited by key: `grunwald2019minimum`, `schwarz1978estimating`, `kuhn2013systematic`,
`nguyen2019phenotypes`, `minikel2025sideeffects`, `duffy2020tissue`, `meinshausen2010stability`,
`fda2006adversereactionsguidance`, `ref18_jensen2016`, `ref19_tanaka2025`.

Proposed entries (not added). PubMed holds seven of the twelve (Mukherjee et al., Roeder and Wasserman, and the last
five); their fields are from PubMed, confirmed against Europe PMC. PubMed returned nothing for the DOIs of the other
five (Donoho and Jin, Wainwright, Obozinski et al., Negahban and Wainwright, the monograph); their fields are from
Crossref, confirmed against OpenAlex. Records are saved in `pages/bib/`.

```bibtex
@article{mukherjee2015hypothesis,
  author = {Mukherjee, Rajarshi and Pillai, Natesh S. and Lin, Xihong},
  title = {Hypothesis testing for high-dimensional sparse binary regression},
  journal = {The Annals of Statistics}, year = {2015}, volume = {43}, number = {1}, pages = {352--381},
  doi = {10.1214/14-AOS1279},
  pmid = {26246645},
  note = {PubMed (PMID 26246645, PMC4522432), Europe PMC, Crossref and OpenAlex agree on every field. Held: the full text, the IMS reprint at arXiv 1308.0764 (saved 2 December 2026, SHA-256 e5574ae92c6c77ba...). "if the design matrix sparsity index is too high, we show that no signal can be detected irrespective of its strength"; the link is assumed "symmetric around 0"}
}
@article{donoho2004higher,
  author = {Donoho, David and Jin, Jiashun},
  title = {Higher criticism for detecting sparse heterogeneous mixtures},
  journal = {The Annals of Statistics}, year = {2004}, volume = {32}, number = {3}, pages = {962--994},
  doi = {10.1214/009053604000000265},
  note = {Crossref, confirmed against OpenAlex. Held: the full text, the IMS reprint at arXiv math/0410072 (SHA-256 cfcca06ea5e2b385...). "The detection boundary separates the detectable region from the undetectable region. For the estimable region, it is possible not only to detect the presence of nonzero means, but also to estimate those means" (Fig. 1)}
}
@article{wainwright2009information,
  author = {Wainwright, Martin J.},
  title = {Information-Theoretic Limits on Sparsity Recovery in the High-Dimensional and Noisy Setting},
  journal = {IEEE Transactions on Information Theory}, year = {2009}, volume = {55}, number = {12}, pages = {5728--5741},
  doi = {10.1109/TIT.2009.2032816},
  note = {Crossref, confirmed against OpenAlex. Held: the technical report at arXiv math/0702301 v2 (SHA-256 d102257bf0962755...), not the published article. "a set of necessary conditions that any decoder, regardless of its computational complexity, must satisfy for perfect recovery" (abstract of the report)}
}
@article{roeder2009genome,
  author = {Roeder, Kathryn and Wasserman, Larry},
  title = {Genome-Wide Significance Levels and Weighted Hypothesis Testing},
  journal = {Statistical Science}, year = {2009}, volume = {24}, number = {4}, pages = {398--413},
  doi = {10.1214/09-STS289}, pmid = {20711421},
  note = {PubMed (PMID 20711421, PMC2920568), Europe PMC, Crossref and OpenAlex agree on every field. Held: the full text, the IMS reprint at arXiv 1010.4637 (SHA-256 98fdad4943074915...). "If the weights are informative, the procedure improves power substantially, but, if the weights are uninformative, the loss in power is usually small"; "External weights are prone to bias, while estimated weights are prone to variability"}
}
@article{obozinski2011support,
  author = {Obozinski, Guillaume and Wainwright, Martin J. and Jordan, Michael I.},
  title = {Support union recovery in high-dimensional multivariate regression},
  journal = {The Annals of Statistics}, year = {2011}, volume = {39}, number = {1}, pages = {1--47},
  doi = {10.1214/09-AOS776},
  note = {Crossref (2011, as on the article), confirmed against OpenAlex except the year, which OpenAlex gives as 2010. Held: the full text, the IMS reprint at arXiv 0808.0711 (SHA-256 90ed545a2321b318...). Block regularisation "never harms performance relative to an ordinary Lasso approach and can yield substantial improvements in sample complexity (up to a factor of K)" when "the design is uncorrelated on the active rows" (abstract)}
}
@article{negahban2011simultaneous,
  author = {Negahban, Sahand N. and Wainwright, Martin J.},
  title = {Simultaneous Support Recovery in High Dimensions: Benefits and Perils of Block $\ell_1/\ell_\infty$-Regularization},
  journal = {IEEE Transactions on Information Theory}, year = {2011}, volume = {57}, number = {6}, pages = {3841--3863},
  doi = {10.1109/TIT.2011.2144150},
  note = {Crossref, confirmed against OpenAlex. Held: the technical report at arXiv 0905.0642 (5 May 2009; SHA-256 dc4d0ade4f27e3d0...), not the published article. "improved statistical efficiency if the overlap parameter is large enough ($\alpha > 2/3$), but has worse statistical efficiency than a naive Lasso-based approach for moderate to small overlap" (abstract of the report)}
}
@article{aldridge2019group,
  author = {Aldridge, Matthew and Johnson, Oliver and Scarlett, Jonathan},
  title = {Group Testing: An Information Theory Perspective},
  journal = {Foundations and Trends in Communications and Information Theory}, year = {2019}, volume = {15}, number = {3--4}, pages = {196--392},
  doi = {10.1561/0100000099},
  note = {Crossref, confirmed against OpenAlex. Held: arXiv 1902.06002 v4, marked "Second Edition", 14 May 2026 (SHA-256 30b9bd0095bd7617...), read in part; the 2019 edition was not read, so the equation numbers are the second edition's. Eq. (3.20): "p(1 | m, l) = 1 - (1 - phi) theta^l", which "combines the addition and dilution models", the noisy-OR with a leak}
}
@article{urbut2019flexible,
  author = {Urbut, Sarah M. and Wang, Gao and Carbonetto, Peter and Stephens, Matthew},
  title = {Flexible statistical methods for estimating and testing effects in genomic studies with multiple conditions},
  journal = {Nature Genetics}, year = {2019}, volume = {51}, number = {1}, pages = {187--195},
  doi = {10.1038/s41588-018-0268-8}, pmid = {30478440},
  note = {PubMed, confirmed against Europe PMC. Held: the abstract only (PMC6309609 exists and was not read). "allowing for arbitrary correlations in effect sizes among conditions. This flexible approach increases power, improves effect estimates"}
}
@article{stephens2017false,
  author = {Stephens, Matthew},
  title = {False discovery rates: a new deal},
  journal = {Biostatistics}, year = {2017}, volume = {18}, number = {2}, pages = {275--294},
  doi = {10.1093/biostatistics/kxw041}, pmid = {27756721},
  note = {PubMed, confirmed against Europe PMC. Held: the abstract only (PMC5379932 not read). An empirical Bayes prior on effects that is "unimodal, with a mode at 0", fitted across all tests}
}
@article{ignatiadis2016data,
  author = {Ignatiadis, Nikolaos and Klaus, Bernd and Zaugg, Judith B. and Huber, Wolfgang},
  title = {Data-driven hypothesis weighting increases detection power in genome-scale multiple testing},
  journal = {Nature Methods}, year = {2016}, volume = {13}, number = {7}, pages = {577--580},
  doi = {10.1038/nmeth.3885}, pmid = {27240256},
  note = {PubMed, confirmed against Europe PMC. Held: the abstract only (PMC4930141 not read). Weights from "covariates independent of the P-values under the null hypothesis but informative of each test's power or prior probability of the null hypothesis"}
}
@article{galeano2020predicting,
  author = {Galeano, Diego and Li, Shantao and Gerstein, Mark and Paccanaro, Alberto},
  title = {Predicting the frequencies of drug side effects},
  journal = {Nature Communications}, year = {2020}, volume = {11}, number = {1}, pages = {4575},
  doi = {10.1038/s41467-020-18305-y}, pmid = {32917868},
  note = {PubMed, confirmed against Europe PMC. Held: the abstract only (PMC7486409 not read). "759 structurally and therapeutically diverse drugs and 994 side effects"}
}
@article{fedorov2009consequences,
  author = {Fedorov, Valerii and Mannino, Frank and Zhang, Rongmei},
  title = {Consequences of dichotomization},
  journal = {Pharmaceutical Statistics}, year = {2009}, volume = {8}, number = {1}, pages = {50--61},
  doi = {10.1002/pst.331}, pmid = {18389492},
  note = {PubMed, confirmed against Europe PMC. Held: the abstract only. "For normally distributed data, this loss in terms of Fisher's information is at least 1-2/pi (or 36\%). In other words, 100 continuous observations are statistically equivalent to 158 dichotomized observations"}
}
```

Cited from an abstract through Consensus and not proposed as entries unless the owner wants them: Reeves and Gastpar
2013 (IEEE Trans. Inf. Theory, doi 10.1109/TIT.2013.2253852); Gao and Stoev 2020 (Bernoulli, doi 10.3150/20-BEJ1197).
Their fields were not confirmed against Crossref and OpenAlex.

According to PubMed: [10.1038/s41467-020-18305-y](https://doi.org/10.1038/s41467-020-18305-y),
[10.1038/s41588-018-0268-8](https://doi.org/10.1038/s41588-018-0268-8),
[10.1038/nmeth.3885](https://doi.org/10.1038/nmeth.3885),
[10.1093/biostatistics/kxw041](https://doi.org/10.1093/biostatistics/kxw041),
[10.1136/bmj.332.7549.1080](https://doi.org/10.1136/bmj.332.7549.1080),
[10.1002/pst.331](https://doi.org/10.1002/pst.331),
[10.1214/14-AOS1279](https://doi.org/10.1214/14-AOS1279),
[10.1214/09-STS289](https://doi.org/10.1214/09-STS289).

All of these are journal articles or a reviewed monograph; no preprint is relied on.

## 8. Questions for the owner

Each can be answered without the others. None is answered here.

- **Q1. The record of the price pass.** The "3, 6 and 1 planted links worth under 0.1 nat" in 9.160 were measured in a
  fit that cannot reproduce the planted world (it stays 45, 71 and 135 nats above the true model, because it gives a
  module an activation of 0.23 to 0.49 on rows it does not reach). In a fit that can, over ten worlds at 300
  perturbations, 7 of 333 planted links gain under 0.1 nat and 32 under 1 nat. Should 9.160 and the price pass's record
  carry this correction?
- **Q2. The price comparison.** The price pass's table of what each candidate price leaves out and admits was computed
  in the same misfitting model. Should it be recomputed in a well-specified one before a price formula is chosen?
- **Q3. The condition on Q6.** The answer found is: with the labels alone there is no way out (for some planted links
  a model without the link is so close to the truth that no method can tell them apart, at any price), and every way
  out uses something besides these labels. With that wording, does the reading "at a small label count some real links
  are left out whatever the price" stand?
- **Q4. An outside prior per link (a).** It can keep a link the labels cannot support, and the link is then kept on the
  prior's word. Is an outside prior on module-to-symptom links ruled out for this project because the nosology is read
  from those links, or do you want its sources surveyed first?
- **Q5. A price chosen by the data.** A prior that treats all links alike (one open rate fitted across all candidate
  links) recovers no weak link but sets the cut without tuning; in the planted worlds it admitted 0 to 4 chance links of
  about 1590. Should it be an arm when the candidate prices are compared on planted data?
- **Q6. Pooling a module's links across related symptoms (b).** In a world where relatedness was planted and handed to
  the method it kept 31 to 43 more planted links of 391 at the same number of chance links; with relatedness estimated
  from the labels it did worse than no pooling. It also acts directly on the columns the nosology readout clusters. Is
  it out, in as an arm of the planted rerun, or in only if relatedness comes from a named source, and then which?
- **Q7. Graded labels (c).** The sources hold frequencies the head does not read (SIDER for drugs, HPO and Phenopacket
  Store for genes; OnSIDES none), and how many kept pairs carry one could not be counted on this machine. Do you want a
  count on the current evidence tables, by source and kind, before deciding whether a graded likelihood is worth an
  amendment?
- **Q8. What a frequency would mean to the head.** A graded likelihood needs a stated relation between a label
  frequency (share of treated patients) and the head's probability (that the pair is labelled). Is that a relation you
  want proposed, given that the repository records SIDER frequencies as not comparable across labels?
- **Q9. Evidenced negatives.** Assessed absences (9.92) carry more information against a wrong link than unlabelled
  pairs do. Should their effect on telling co-active modules apart be measured on planted worlds, as a route that needs
  no new likelihood?
- **Q10. A third state for a link.** The floor of section 2.3 can be computed per link from the fitted model. Should
  the readout report a link as open, closed or "not determinable from these labels", instead of closed whenever it
  falls under the price?
- **Q11. Admitting some chance links.** Accepting up to 2 or 5 chance links per world kept 304 or 316 of 333 planted
  links instead of 266. Is a rule that admits a stated share of chance links acceptable for the nosology, or must the
  open set aim at none?
- **Q12. The form of a link (open under 9.159).** With a link forced to 0 or 1, 110 of 333 planted links of 0.9 gained
  under 0.1 nat at 300 perturbations, against 7 with a free strength. Should the gate-times-strength form be built as
  the head's link and not only as an arm of the rerun?
- **Q13. The planted worlds' reach step.** A module's planted activation drops to exactly 0 where it is not reached,
  which no `sigmoid(scale * value + bias)` readout can follow; 9.158 withdrew the reached offset as the less
  physiological form. For the rerun, should the planted worlds lose the step, or the fitted head be allowed to follow
  it?
- **Q14. Which symptoms are crowded.** The limit is set by how many modules share a symptom and how often they are
  active together. Do you want that measured on the current graph once it is available here (modules per symptom is
  not known before training, but co-activation of candidate modules across training perturbations is)?
- **Q15. Sources.** May the twelve entries of section 7 go into `docs/references.bib`? Four are held as abstracts
  only, two as the technical report and one as a later edition; should those be read in full (and the 2019 edition of
  the monograph obtained) first?

## 9. Files

- `weak_links_2026-12-02.md` (this report), `weak_links_2026-12-02.progress.md`.
- `scripts/`: `diag_weak.py`, `check_oracle.py`, `check_oracle_truth_start.py`, `why_misspecified.py` (section 1);
  `pooling_worlds.py`, `run_batch.sh`, `summarise_pooling.py`, `group_arm_ridge.py` (sections 2.3 and 4);
  `limit_mimic.py`, `summarise_mimic.py` (section 2.3).
- `outputs/`: `diag_weak_seed{0,1,2}_P300.{json,log}`, `check_oracle_seed{0,1}_P300.log` (the run was stopped: world 0 after 6000 epochs, world 1 at its start),
  `oracle_truth_start_P300.log` and `oracle_truth_start_seed{0,1,2}_P300.json`, `why_misspecified_seed2.log`,
  `pool_{A,B,C}_seed{0..9}_P{300,1200}.json`, `pool11grid_A_seed0_P300.json` (the first single run), `pool_batch.log`,
  `pooling_summary.txt`, `group_arm_ridge_summary.txt`, `mimic_{A,B,C}_seed{0..9}_P{300,1200}.json`,
  `mimic_summary.txt`.
- `pages/`: seven PDFs from arXiv with their request records; `pages/bib/`: Crossref, OpenAlex and Europe PMC records.
  `text/`: text extracted from the PDFs. The PDFs are reprints or reports whose licences were not examined; they are
  for reading and should not be committed.

## Added on filing (2 December 2026, by the session that committed this record)

- `scripts/` and `outputs/` are filed in `docs/records/2026-12/weak_links_2026-12-02/`. `pages/` and `text/` (saved PDFs
  and the text extracted from them, among them articles whose licence was not examined) are not filed; they are kept on
  the machine under `data/raw/public_pages/fable_2026-12-02/weak_links/`, which git does not track. Paths above that name
  the pass's working folder refer to those copies.
- Q15 says four of the twelve entries are held as abstracts only; the entries of section 7 hold five that way (Urbut et
  al. 2019, Stephens 2017, Ignatiadis et al. 2016, Galeano et al. 2020, Fedorov et al. 2009), and five is the count. The
  pass named this itself when it reported.
- The quotations were not checked by a second pass before filing, and the two-point inequality of section 2.3 is the
  pass's own derivation, not checked against a textbook (the pass says so there). The questions of section 8 were put to
  the owner on 2 December 2026 and are not answered here.

## Added 2 December 2026, after filing

A Fable pass of 2 December 2026, made before the twelve entries of section 7 went into `docs/references.bib`, read four
of the five entries held as abstracts only in full: Stephens 2017 and Galeano et al. 2020 as their versions of record,
Urbut et al. 2019 and Ignatiadis et al. 2016 as author manuscripts. Fedorov et al. 2009 is still held as its abstract,
being subscription-only with no open copy found. Each entry's note in `docs/references.bib` says what was read and what
was not. The text above stands as written; what the pass found qualifies four passages of it:

- **Section 3.2, on a prior that treats every link alike.** The record says that under such a prior, "the adaptive
  shrinkage of Stephens 2017, abstract only, is the standard form", "the order of the links by evidence is unchanged;
  only the cut moves". That holds for each link's own likelihood ratio under the fitted prior. It does not hold for the
  order by p value or z score, which Stephens says the method can change: "ash can re-order the significance of
  observations compared with the original p values or z scores" when standard errors differ, and only under its
  alpha = 1 model are the local false sign rates "monotonic in the p values".
- **Section 6, on graded labels.** The record says "No source read models a label frequency as a function of mechanism
  activation". Galeano et al. 2020 score a frequency as "a linear combination of drugs and side effects activation
  patterns over a set of latent representations", a non-negative matrix factorisation whose components are latent and
  carry no claim to identify mechanisms, so the sentence stands for mechanisms in this project's sense. The frequencies
  the paper predicts are five ordinal classes from SIDER 4.1, coded 1 to 5 and "biased towards frequent side effects",
  not incidence rates.
- **Section 2, Wainwright 2009.** The record quotes the technical report's "must satisfy for perfect recovery". The
  published abstract, seen only as OpenAlex's copy, ends that sentence "must satisfy for exact support recovery" and
  describes general Gaussian measurement matrices and an exhaustive-search decoder, so the article was revised after
  the report. The published theorems were not read or compared, IEEE Xplore's robots file disallowing its document pages.
- **Sections 2 and 6, the group-testing monograph.** The record read the 2026 second edition and asked that its
  equations be checked against the 2019 text. The authors name arXiv v3 as the first edition; equation 3.20, Example 3.3
  and Theorem 1.1 read the same in v2, v3 and v4, so the quotation holds for the 2019 edition. The second edition is a
  separate 2026 publication (doi 10.1108/FTCIT-11-2025-0150), and the entry is the first.

The quotation each of the twelve entries carries was checked against the text held, on the same day, and is verbatim;
Ignatiadis et al.'s is PubMed's abstract of the version of record, from which the manuscript differs by two marks, as
its note says. The record's other quotations were not part of that check. The pass's report and progress log are kept
on the machine with the session's scratch files and are not filed.

## Added 2 December 2026, after the bound of section 2.3 was checked

A Fable pass of 2 December 2026 checked the bound of section 2.3 against published sources
(`docs/records/2026-12/two_point_bound_2026-12-02.md`). The inequality stands as written, with the constant ½ and B a
sum over rows, and no count in the table changes. Polyanskiy and Wu state it in this record's terms as "¼ exp(−2 d_B) ≤
P*_e" for the average error. Tsybakov 2009 and Yu 1997, the usual citations, were not read (subscription-only, and
Springer's robots file disallows the chapter pages); their statements were read through lecture notes. What the check
adds:

- The first step is an equality for the best rule, so all the slack is in the second.
- The same distance gives a tighter floor, 1 − √(1 − exp(−2B)). At the table's cut-offs a floor above 0.05 then needs
  exp(−2B) > 0.0975 rather than > 0.100, and above 0.25 needs > 0.4375 rather than > 0.50, so the 0.25 column would
  gain links. It was not recomputed here.
- Two conditions on "the bound for the *closest* such model is a floor for every method that uses the labels alone":
  the floor bounds the error under the planted model plus the largest error over the models without the link, and not
  the error under the planted model alone; and B sums over rows only when the labels are independent across rows under
  both models, as they are in these worlds.
- "a closer one may exist, which would only raise the counts" is correct, and a mixture of models without the link
  could also only raise them.
