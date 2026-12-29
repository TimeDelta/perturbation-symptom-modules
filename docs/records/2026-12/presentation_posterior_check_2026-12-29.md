# The inverse step as a posterior over module activation patterns: first planted check, 29 December 2026

Record. Planted worlds only: no graph, no encoder, no trained model and no patient data. The links, the leaks and the
patients are written out in `experiments/run_presentation_posterior_check.py`, so nothing here is evidence about
physiology or about patients, and no number here is a measurement on any graph version.

## 1. What was asked

The owner, 29 December 2026, on the class rule of the simulated nosology: "why have a second model that learns to
assign a presentation to a class using only its baseline symptoms when we could do some kind of sampled maximum
activation for the set of presenting symptoms (i think the attention modules can create multiple max activation
branches)?". Offered the reading below and the route in section 5, they answered: "recommendation accepted".

Three answers were given in reply before anything was built, and they are the reason the build took the shape it did.

- **The attention of decision 9.158 (18) cannot produce the branches.** It takes "a query of two numbers per module,
  the first key fixed", with a softmax over that module's reached members, so each module yields one reduce between
  the mean and the signed maximum; the row says of it, "Like any weighted mean it cannot give the members' spread".
  It runs forward over graph nodes. Several branches for one presentation have to come from sampling over activation
  patterns, which is a search the caller does, and not from the attention.
- **The second model fits no physiology.** `fit_nosology` in `mechanistic_pathway_learning/models/simulated_nosology.py`
  is an exhaustive shortest-code search over binary symptom trees whose leaves code the relief contrasts a frozen
  encoder and head predict; its docstring states that the class rule "sees binary pretreatment symptoms only". It
  exists for decision 9.131 (c), assignable at presentation, where the time to assign the class is a term of the
  objective.
- **Maximised activation is ill-posed under the noisy-OR**, whose probability rises with every linked activation, so
  the quantity has to be the likelihood of the whole presentation, absent symptoms included. That makes the inverse
  step inference, not maximisation.

## 2. What was built

- `mechanistic_pathway_learning/models/presentation_posterior.py`: the likelihood of a binary presentation under the
  head, the posterior over candidate activation patterns, the branches as the posterior's modes grouped by which
  modules they hold active, the effective sample size, and `maximised_presenting_probability` kept only as the
  comparator the module replaces. Nothing is fitted and no parameter is learned. The candidate patterns and their
  prior are the caller's: the module invents no prior, because the project has no sampling law for a patient's state,
  the reason `sample_joint_inputs` resamples whole observed input vectors ("A range alone gives no sampling law").
- `tests/test_presentation_posterior.py`: eleven tests, including the term-by-term agreement of the numpy noisy-OR
  with the head's, recovery of a planted module, the exact tie between two modules that induce the same symptoms, and
  the two failure modes below.
- `experiments/run_presentation_posterior_check.py`: the three sections reported here.

## 3. What the check reports

Run on 29 December 2026 at commit `c69b982` with `PYTHONPATH=. python experiments/run_presentation_posterior_check.py
--patients-per-module 200 --seed 0`, on this container's own venv. Four modules, half active at 0.5 and at rest at
0.05 as in the planted patient of 9.162's test 1, sixteen candidate patterns under a uniform prior, and patients drawn
from the head: the planted module half active, the rest at rest, each symptom drawn from the noisy-OR probability that
pattern gives.

| planted world | first branch holds the planted module | mean mass of the first branch | mean effective sample size | mean branches above 0.01 |
| --- | --- | --- | --- | --- |
| disjoint symptom sets (5 symptoms a module, link 0.9) | 0.760 | 0.529 | 3.04 | 7.06 |
| two modules with one symptom set | 0.693 | 0.409 | 4.38 | 8.31 |
| every module linked to every symptom (links 0.3 to 0.9) | 0.394 | 0.208 | 9.30 | 13.1 |

**The inversion is weakly identified even in the friendliest world built here.** With disjoint symptom sets and no
competing cause, one patient's binary presentation puts the planted module in the first branch three times in four and
leaves seven branches with more than one per cent of the mass. The reason is in the draw: a symptom of the active
module appears with probability 0.46, so a patient shows two or three of its five symptoms, and a pattern that holds a
second module costs little. Where every module links to every symptom the first branch is right less often than not.
Nothing here says what the real graph would give; it says that a single presentation is thin evidence about a
mechanism whatever the graph, and that the branch count is as much a reading of the world's overlap as of the patient.

**On the acceptance worlds of decision 9.187, assigning by inferred mechanism alone fails all five**, 20 failures, with
the four presentations taking the four branch labels `()`, `(1,)`, `(0,)` and `(0, 1)`. Every failure is the same one:
the rule returns classes `(0, 1, 2, 3)` where `mean_reversal` expects `(0, 0, 1, 1)`, `spread_crossover` expects
`(0, 1, 0, 1)` and the other three expect one class. This is not a defect of the inversion and no tuning fixes it. A
rule that reads the presentation and the forward model alone returns the same partition in every world, so it cannot
give both the X1 split of `mean_reversal` and the X2 split of `spread_crossover`, and cannot give the single class the
null world expects. **Mechanism inference is not a nosology**: what makes two presentations one class is that treatment
response does not differ between them, and no inference about mechanism states that.

**With a merge on top, the combination passes every acceptance world**, 0 failures: branches are assigned as above and
two branches become one class where their arm distributions agree, the signature being the mean difference between the
sorted responses to the two treatments in the lower and in the upper half of the ranks. That signature reads each arm's
outcome distribution and not the pairing of one case's two responses, which is the identifiability point 9.187 records
from Abadie and Cattaneo. **It fits no code**, exactly as the comparator `classes_by_ordered_arm_contrast` of
`tests/test_nosology_acceptance_worlds.py` fits none, so it is not yet a candidate under 9.187, which asks for a leaf
code. What it shows is that the invariances do not rule the combination out.

## 4. What this does not show

- Nothing about patients, about the real graph or about any trained model. The worlds hold no graph.
- Nothing about whether a mechanism branch is the right thing for a class to rest on. It shows only that a branch
  cannot carry the treatment contrast by itself.
- Nothing about the prior. Every number above rests on a uniform prior over sixteen on-or-off patterns, which is a
  statement about the candidates offered and not a law about patients. A prior that favours a wrong module overturns
  the first branch, which `test_a_prior_can_overturn_the_likelihood` pins.
- Nothing about measurement. The presentation is taken as a binary vector over the head's symptoms; the crosswalk from
  trial items to constructs that amendment item 57 owes does not exist, and an inversion needs it more than the tree
  does, since it scores the likelihood of the profile rather than reading it.

## 5. The route that was accepted, and where it now stands

The reply's recommendation, accepted: do not replace the tree yet; build the inversion as a posterior over module
activation patterns, run it where a sampling law exists and the truth is planted, score it against the leaf code
decision 9.187 pins as the comparator that fails those worlds, and admit it as the class rule only if it passes them
and recovers planted classes the tree cannot. Sections 1 to 3 are the first half of that. What section 3 changes in the
route is that the inversion is not a replacement for the class rule but the assignment step in front of one: the leaf
code 9.187 still owes has to price the merge.

## 6. Open, for the owner

1. **Whether a class may rest on a mechanism branch at all**, given that a posterior over branches is not a function of
   the presentation. Decision 9.131 (c) says a class must be assignable at presentation; under an inversion it is
   assignable up to a posterior, and the time to assign now includes the inference and its instability.
2. **The prior over activation patterns**, which decides the branches and which nothing in the project fixes. The
   candidates here are every module on or off; a prior over how many modules a patient has active is what would stop
   the posterior preferring two interchangeable modules to one.
3. **How many branches a class rule may carry forward**, and what it does when the first two are close, as they are in
   two of the three worlds above.
4. **Whether the merge is scored on the ordered arm contrast** of section 3, which is the ordered quantile-contrast
   code 9.187 already records a session as owing, or on something else; and the residual scale that code needs, which
   9.187 leaves open.
