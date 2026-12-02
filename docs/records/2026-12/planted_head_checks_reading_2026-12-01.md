# Fable pass: reading the planted head checks of decision 9.158 (16) to (19)

1 December 2026. Model family: Fable. Read-only on the repository; nothing in it was edited, committed or pushed.
Commits read: `305aec0` (the script, its test, the first page) and `57af14b` (the full grid's page and JSON; the page's
stamp names `305aec0`, the commit the grid ran at); `HEAD` of `main` was `57af14b` when this pass ran.

**What every number here is measured on.** A synthetic graph built by `experiments/run_planted_head_checks.py` and
`experiments/run_planted_module_readout_test.py` (600 nodes, three world seeds), on 1 December 2026. Nothing here is
measured on the project's graph (no release, no v5 build), so nothing here is evidence about what the head does on it.
Numbers marked "this pass" were computed today by scripts in this folder that import the repository's code unchanged
and write only here.

This pass does not rule on anything. Readings that go beyond a number are marked as inference.

## 0. Short answers

1. **Check A does not answer ruling (16)'s question, in either direction.** The hard-concrete arm it was asked for ends
   almost empty at every churn (recall 0.02 at 300 training perturbations, 0.17 at 1200), so the churn columns compare
   failed fits, and its stability columns cannot tell a stable arm from an unstable one (a noisy curve rises half the
   time in every arm).
2. **The near-empty result is the training, not the description length.** This pass held the planted links open and
   fitted the rest: at 1200 training perturbations the planted set's objective is, in each world, 0.03 to 0.06
   per entry below where the arm stopped (about 500 to 800 nats in all); a planted link is worth a median of 18 to 40 nats against a price of 3.55. At 300 the
   price does exceed the worth of 2 to 14 planted links per world, so some loss of recall there is the cost's own
   answer; losing all of them is not.
3. **It is not the budget or the once-per-epoch sampling** (8000 epochs and a sample per perturbation change nothing).
   **It is the start and the cost being on from the first epoch**: recall 0.17, 0.54 and about 0.77 from log alpha
   -3.27, 0 and +2; 0.71 to 0.87 from half open when the cost is delayed. So the run shows something real about (16)
   as configured (links started at the built head's value with the cost on close and stay closed) and nothing about
   whether such links are stable under re-forming. In the one configuration this pass tried under churn they did not
   collapse (three fits; not a pass of the check).
4. **Check B's headline contrast is the planted sign convention.** `attention_as_ruled` reads 0.30 to 0.53 where
   `attention_unflipped` reads 0.73 to 0.98 because the functions were planted on unflipped responses; its deficit
   grows with the number of members the flip reverses (0.96 with none, 0.18 with six of twelve), and with the functions
   planted on flipped responses the table turns over (as ruled 0.86 to 0.98, unflipped 0.28 to 0.58). It says nothing
   for or against (17) or (18).
5. **In a matching convention the attention of (18) recovers the mean, the signed maximum and the power mean** (0.97
   to 0.99), tracks the median (0.73 to 0.86) and the signed standard deviation (0.93 to 0.95, which is not evidence
   it reads spread), gets type_weighted to 0.65 to 0.81 mostly through its correlation with the mean, does not recover
   the contrast or the conjunction, and reaches the least-moved member only in direction (0.35 to 0.46; 0.52 to 0.59
   with four times the epochs).
6. **The second key's purpose is untested**: with a one-channel node state it is a multiple of the response, and it
   added at most 0.06 over pooling on |v| alone except on the conjunction.
7. **Not looked for by the check: under churn the flip can reverse a whole module** (about 10% of draws at 20% churn,
   23% at 40%), because nothing fixes the centroid's own sign; some modules are then read with the opposite sign at
   test (Spearman down to -0.92).
8. Every number is from three synthetic worlds; this pass's probes are one configuration each and are not the checks
   the rulings ask for.

## 1. What was read

- `docs/open_decisions.md`, row 9.158 whole (rulings (1) to (19), the proposals, the status column: "the planted checks
  of (16) and (18)" are listed open; "not built").
- `experiments/run_planted_head_checks.py` (891 lines) and `tests/test_planted_head_checks.py`;
  `docs/generated/planted_head_checks.md` and `.json` (162 fits of check A, 72 of check B).
- `experiments/run_planted_module_readout_test.py` (the world) and
  `docs/records/2026-11/planted_module_readouts_reading_2026-11-30.md` (the earlier reading).
- `mechanistic_pathway_learning/models/noisy_or_pathway_module_model.py`: `HardConcreteNodeGate` and the start values of
  `NoisyOrPathwayModuleHead` (link logit -3, readout bias 0, leak logit -4).
- Louizos, Welling and Kingma, "Learning Sparse Neural Networks through L0 Regularization", ICLR 2018,
  arXiv:1712.01312v2. Not a key of `docs/references.bib` (it is reference [26] of `docs/experiment_design.md` only); an
  entry is proposed in section 6. Read on arXiv's own HTML rendering of v2 with `experiments/read_public_page.py`
  (robots file allowed it) on 1 December 2026, saved as `pages/18e6f3b7e4243b88.html` (SHA-256 `18e6f3b7...87b83`), the
  abstract page as `pages/cb6a6ca2a942c79f.html`; and the authors' code file the paper links
  (`AMLab-Amsterdam/L0_regularization`, `l0_layers.py`), saved as `pages/5f6e5f3f6e762ac0.txt`. No text addressed to an
  AI assistant was met in any source.
- Cited by key from `docs/references.bib`, not re-read today: `locatello2020slot`, `jain2019attention` (both read by the
  Fable pass of `docs/records/2026-12/slot_attention_sources_2026-12-01.md`). Nothing below rests on a new claim from
  either.

## 2. The builder's declared choices, checked against the code

| declared | in the code | note of this pass |
|---|---|---|
| test-time link is `louizos_test_time_gate`, not the gate's evaluation-mode `expected_gate` | yes: `LinkCheckHead.test_time_links`; the head is never called through the gate's eval mode; the AUROC at `expected_gate` is in the JSON (`auroc_at_expected_gate`) | The paper's estimator is this one (eq. 13, quoted in 3.4). The repository's own gate docstring argues for the expectation where "a sum ... pools thousands of them"; here a symptom pools at most 16 links, so neither argument transfers as it stands. In every hard-concrete cell the AUROC at the expected gate is higher than at the test-time gate (for example 0.606 against 0.572, P = 1200, churn 0) |
| hard-concrete start where the expected gate is sigmoid(-3); third arm at log alpha 0 | yes: log alpha -3.272, by bisection; `HALF_OPEN_LOG_ALPHA = 0.0`; the gate's default start noise of 0.01 applies | At -3.272 the test-time gate is exactly 0 and P(gate > 0) = 0.158; at 0 it is 0.83. The two arms do not differ in the expected link only, they differ in whether the links start inside or outside the region where a sampled gate is exactly zero |
| check A: 2000 epochs, Adam at 0.02 for every parameter, one gate sample per epoch, burn-in 500 | yes | 3.3 measures that 8000 epochs and a gate sample per perturbation change nothing |
| check A's seeds are worlds and restarts within a world | yes; `torch.manual_seed(1000 * world_seed + restart)` | **The sigmoid arm has no random start** (logit -3, scale 1, bias 0, leak at the base rate are constants), so at churn 0 its three restarts are the same fit three times: the open counts are [51, 51, 51, 44, 44, 44, 45, 45, 45] (P = 300) and its restart Jaccard of 1.00 (0.00) is by construction, not a measurement. Its "sd over fits" at churn 0 is over three distinct fits, not nine |
| check A's readout is each module's planted function with a learned scale and bias | yes: `planted_function_values`, `activation_scale` started at 1, `activation_bias` at 0 | With bias 0 a module that is not reached (value 0) starts at activation 0.5, so at the start every link acts on every perturbation like extra leak (3.3) |
| cost (1/2) ln P nats per expected open link, divided with the likelihood by P x S; none for the sigmoid arm | yes | so the two arms do not minimise the same objective; the sigmoid arm's "open" set is a threshold at 0.5 applied afterwards |
| check B's planted functions are on unflipped responses | yes: the world's `planted_value` is used as built; the flip is applied only inside the flipped arms | this decides check B's main table (section 4) |
| one symptom per module in check B | yes | |
| values start so v = x | yes: `value_weight = g / |g|^2` | the learned per-type scale u.g ends between -2.4 and 20.1, median 6.7, negative in 11 of 288 (JSON, `per_type_value_scale`), so a learned q is not comparable across fits, as the page says |
| the key-bias arm adds its bias after the normalisation | yes: `second_key` | the arm exists only with the flip, so it is measured under the same mismatch as `attention_as_ruled` (4.2) |

Not declared, found in the code or the JSON:

- **Restart Jaccard counts two empty sets as 1** (`jaccard`), and 17 of the 27 hard-concrete fits at P = 300 end with no
  open link. The hard-concrete arm's Jaccard of 0.67 to 0.89 there is mostly agreement on nothing.
- **"Open" is not the same test in the two arms** (above 0.5 for a sigmoid link, above 0 for a hard-concrete one), so the
  precision and recall columns are not like for like across arms.
- **Check B's second key reads the node state before the flip.** `attention_and_values` forms the score from the
  unflipped state and flips only the value. With the state s = x g_type the second key is c_type x, a signed multiple of
  the unflipped response (JSON, `per_type_key_scale`: both signs occur). Ruling (18) says the key is "a learned linear
  reading of its node state" and does not say whether that state is flipped (question B3).
- **Check B's node state has rank one per node** (s = x g_type): everything the second key or the value can read of a
  member is its response times a constant of its type. The page's reason for the key-bias arm follows from this.

## 3. Check A: links that can be exactly zero (ruling (16))

The ruling's question: whether links that are hard-concrete gates "train stably while modules are re-formed each epoch".

### 3.1 What the page's numbers show

All from `docs/generated/planted_head_checks.md` and `.json`, synthetic worlds 0 to 2, run at `305aec0`.

- **The sigmoid arm finds the planted links.** At P = 1200 and churn 0: 32.7 links above 0.5 against 32.3 planted,
  precision 0.97, recall 0.98; at churn 0.4 recall 0.79. At P = 300 it puts 46.7 links above 0.5 (precision 0.64): with
  no cost on its links it over-links at the small training size.
- **The hard-concrete arm started at the built head's expected link ends almost empty.** At P = 300: 0.8, 0.6 and 0.2
  open links of 32.3 at churn 0, 0.2 and 0.4, and 17 of 27 fits with none. At P = 1200: 5.7, 3.6 and 2.1 (recall 0.17,
  0.10, 0.06). What it does open is planted (precision 0.96 to 1.00).
- **The arm started half open ends in between**: recall 0.18, 0.07, 0.05 at P = 300 and 0.54, 0.42, 0.29 at P = 1200,
  precision 0.86 to 1.00.
- **Test AUROC follows the open links**: at P = 1200, churn 0, 0.727 (sigmoid), 0.572 (hard concrete), 0.659 (half open),
  under a planted ceiling of 0.783.
- **Few test-time links are fractional** (0.1 to 5.9 per fit): where a hard-concrete link ends open it is nearly always
  exactly 1.

### 3.2 What they cannot show

**The stability columns do not measure stability.** (a) "Never rose" and "share of epochs rising" are read on a curve
that carries fresh noise every epoch in every cell but one: the gate sample in the hard-concrete arms and the churn
draw at churn above 0. A stationary noisy curve rises at about half its steps, and that is what the objective's column holds:
0.47 to 0.50 for every cell except the sigmoid arm at churn 0, the one deterministic cell, which reads 0.00. The sigmoid
arm at churn 0.2 reads 0.50 exactly as the hard-concrete arms do, so the column cannot separate an arm that trains
stably from one that does not. The likelihood at the test-time links has no noise of its own at churn 0 and reads 0.18
to 0.39 there for the hard-concrete arms, because the parameters are moved by sampled gradients; nothing says what
share would count as stable. (b) The variance over the last 20 epochs is larger for the sigmoid arm under churn (1.5 to 3 e-05)
than for the hard-concrete arm under churn (0.9 to 8 e-06). That is not the hard-concrete arm being steadier: its symptom
probabilities are nearly the leak alone, so the churned module values have almost nothing to move. (c) The restart
Jaccard is 1 for two empty sets, and for the sigmoid arm at churn 0 it compares a fit with itself (section 2). (d) No
per-epoch record of the open set was kept (the JSON holds the two loss curves at every twentieth epoch), so whether a
link opens and closes repeatedly during training, which is the plainest meaning of unstable links, cannot be read from
the run at all.

**The churn columns cannot be read as the effect of re-forming on such links**, because the arm fails at churn 0. The
fall from 5.7 to 2.1 open links with churn is a fall inside a fit that has already lost five sixths of the links
without any churn.

**Nothing here bears on re-forming as 9.158 rules it.** As in the earlier test, churn is random replacement around
correct modules of fixed identity (the docstring says so); the earlier reading's caveat stands
(`docs/records/2026-11/planted_module_readouts_reading_2026-11-30.md`, section 3.1).

### 3.3 Is the near-empty result the description-length answer, or the training? (this pass)

The reassuring reading of the hard-concrete arm would be "the cost is doing its job: at this training size the links
are not worth their bits". The alarming one would be "links that can be exactly zero cannot be trained". The run
supports neither; this pass measured which it is. Scripts `diag_a.py`, `diag_a2.py`, `diag_a3.py`; outputs
`diag_a_*.json`, `diag_a2_*.json`, `diag_a3_*.json` in this folder; all at churn 0 unless stated, same worlds, same
training rows, same optimiser and learning rate as the run. "Objective" below is the deterministic one: the
likelihood per entry at the test-time links plus the price times the number of open links, per entry.

**(i) The planted link set has a far lower objective than anything the hard-concrete arms reached.** Holding the links
at the planted set and fitting only each module's scale and bias and the leaks (P = 1200, worlds 0 / 1 / 2):

| | world 0 | world 1 | world 2 |
|---|---|---|---|
| leak only (no link), likelihood | 0.4934 | 0.5875 | 0.6360 |
| planted links held at 1, objective | 0.4416 | 0.5306 | 0.5721 |
| planted links held at 0.9, objective | 0.4335 | 0.5159 | 0.5554 |
| as built, hard_concrete_links, objective at the end (JSON, three restarts) | 0.477 to 0.483 | 0.567 to 0.568 | 0.606 to 0.612 |
| as built, from half open (JSON) | 0.462 to 0.464 | 0.544 to 0.548 | 0.587 to 0.595 |
| sigmoid arm, its likelihood plus the price of its links above 0.5 (JSON) | 0.4326 | 0.5113 | 0.5497 |

A planted link is worth, when it is removed from the planted set and the rest refitted, a median of 18.5 / 19.2 / 40.4
nats against a price of 3.55; 1 / 3 / 1 of the 34 / 32 / 31 planted links are worth less than the price. So at
P = 1200 the description-length optimum is, within a few links, the planted set, and the hard-concrete arm as built
stops at 17% of it. **The near-empty result is a failure of the optimisation to reach an optimum that lies inside the
arm's own family (gates at 1 on the planted links), not the cost pricing the links out.**

At P = 300 the picture is mixed and should be said so: the price is 2.85 nats and the planted links are worth a median
of 4.2 / 6.6 / 8.8 nats, with 14 / 12 / 2 of them worth less than the price. There the description-length optimum
itself leaves out up to about a third of the planted links, so a recall below 1 at P = 300 is partly the right answer;
a recall of 0.02 is not (planted set held at 0.9: 0.4527 / 0.5300 / 0.5728 against leak-only 0.4936 / 0.5938 / 0.6370).

**(ii) More epochs do not change it, and neither does sampling the gates more often.** World 0, P = 1200 (planted 34):

| variant | open | of them planted | objective |
|---|---|---|---|
| as built, start -3.27 (this pass's re-implementation; the JSON's first fit has the same 4) | 4 | 4 | 0.4773 |
| the same, 8000 epochs | 5 | 5 | 0.4729 |
| the same, a gate sample per perturbation and link instead of one per epoch | 4 | 4 | 0.4770 |
| as built, start 0 | 14 | 13 | 0.4618 |
| the same, 8000 epochs | 14 | 13 | 0.4594 |
| the same, a gate sample per perturbation | 15 | 14 | 0.4590 |
| start 0, readout bias started at -3 instead of 0 | 10 | 10 | 0.4628 |

So the training budget and the once-per-epoch sampling, two of the declared choices, are not what produces the result
for these two starts. (This pass expected the sampling to matter and it did not.)

**(iii) The start value decides most of it.** Start log alpha +2 (expected gate about 0.82), otherwise as built,
P = 1200, worlds 0 / 1 / 2: at 2000 epochs the open set is still shrinking (72 / 90 / 93 open); at 6000 epochs it has
been unchanged since about epoch 4500 at 26 / 27 / 31 open of which 23 / 25 / 26 planted (recall 0.68 / 0.78 / 0.84),
objective 0.4494 / 0.5325 / 0.5829. So over the three starts, recall at P = 1200 and churn 0 runs 0.17 (start -3.27),
0.54 (start 0), about 0.77 (start +2), and for the open start the run's 2000 epochs are too few where for the other two
they are enough.

**(iv) So does the cost being on from the first epoch.** With the price removed and the start at -3.27: 26 / 26 / 28
planted links found, 29 / 28 / 31 open (P = 1200). With the price off for 1000 epochs, then raised linearly over the
next 1000, 4000 epochs in all (one fit per world; planted 34 / 32 / 31):

| start | churn | planted links found, worlds 0 / 1 / 2 | open links |
|---|---|---|---|
| 0 | 0 | 24 / 27 / 27 | 28 / 29 / 30 |
| 0 | 0.2 | 22 / 25 / 27 | 28 / 29 / 30 |
| 0 | 0.4 | 18 / 19 / 24 | 22 / 23 / 28 |
| -3.27 | 0 | 18 / 20 / 24 | 20 / 21 / 25 |
| -3.27 | 0.2 | 15 / 18 / 20 | 18 / 20 / 21 |
| -3.27 | 0.4 | 7 / 13 / 17 | 10 / 14 / 18 |

In these fits the open set was the same at epochs 3000, 3250, 3500, 3750 and 3999 in 13 of 18 and changed by one to
three links in the rest, with 0 to 2 fractional links at the end. This schedule is this pass's own probe, not a
published recipe and not a proposal; it is here to show that the outcome turns on the first few hundred epochs.

**What happens in those epochs (the trace is measured; the account of why is inference).** In the as-built fit from
-3.27 (world 0), by epoch 200 the mean activation scale has fallen from 1 to 0.33 and the mean bias to -1.2, and every
log alpha, planted or not, has fallen together (planted mean -4.0, unplanted -4.1); at epoch 800 they are still together
(-5.0 and -5.1), and only then do four planted links break away. Inference: at the start a module that is not reached
reads activation 0.5, so every link behaves as leak on every row and the likelihood pushes all links down while it
flattens the scales; once a link's samples are almost always exactly zero the likelihood reaches neither that link nor,
through it, the module's scale and bias, while the cost's gradient reaches every link at every epoch; a link then has
to become worth opening with a readout that was never fitted. A sigmoid link is never zero, so its module's scale and
bias keep training and the link can come back, which is what the sigmoid arm does. This account fits the four
measurements above (start, cost timing, and no effect of epochs or sampling) but no measurement here isolates it; the
readout bias started at -3 did not help, which is against the simplest version of it.

### 3.4 The published method, and where the check and the ruling differ from it

Louizos, Welling and Kingma 2018 (section 6 for the proposed entry), read on arXiv's HTML of v2:

- The gate multiplies a separate weight: "θ_j = θ̃_j z_j, z_j ∈ {0, 1}, θ̃_j ≠ 0" (section 2.1, eq. 2). Under ruling
  (16) the gate "is the link probability itself, one parameter per link", so there is no θ̃. Consequences that follow
  from the definitions (inference, not measured beyond the first): the only values a link can hold without noise in
  training are 0 and 1; a planted link of 0.9 is fitted as 1 (holding the planted links at 1 instead of 0.9 costs
  0.008 to 0.017 per entry in the table of 3.3, about 3.4 to 7.8 nats per link at P = 1200, the same order as the price
  of a link); and a weak link, say 0.3, can only be a gate that is sometimes shut and sometimes open during training.
  The check plants every link at 0.9, so it does not test weak links at all.
- The test-time estimator is the one the check used: "At test time we use the following estimator for the final
  parameters θ* under a hard concrete gate: ẑ = min(1, max(0, Sigmoid(log α)(ζ − γ) + γ)), θ* = θ̃* ⊙ ẑ" (eq. 13).
- The paper starts its gates mostly open: "We initialized the locations log α by sampling from a normal distribution
  with a standard deviation of 0.01 and a mean that yields α/(α+1) to be approximately equal to the original dropout
  rate employed at each of the networks" (section 4); the authors' code sets the mean to
  `log(1 - droprate_init) - log(droprate_init)` with a default `droprate_init` of 0.5 (`l0_layers.py`, lines 15 and
  48), that is log alpha 0 or above. The check's main arm starts at -3.27, where the test-time gate is exactly 0. The
  paper reports no experiment that starts gates in the closed region, so its results say nothing about that start.
- Sampling: "We used a single sample of the gate z for each minibatch of datapoints during the optimization, even though
  this can lead to larger variance in the gradients" (section 4). The check's one sample per full-batch epoch is the
  same in kind; the paper takes many minibatch steps per epoch.
- "AIC and BIC, well-known model selection criteria, are special cases of L0 regularization" (abstract): the check's
  price of (1/2) ln P nats per open link is the BIC weight, so the cost as built is the paper's objective with that λ.

### 3.5 Can check A as built answer ruling (16)'s question?

No, in either direction.

- It does not show that such links train stably under re-forming: its stability columns cannot tell a stable arm from
  an unstable one (3.2), and the arm it was asked for does not reach the links at any churn.
- It does not show that they cannot: with the same code, world, optimiser and cost, a start at +2 with enough epochs,
  or the cost delayed, reaches 68% to 87% of the planted links at churn 0 with a nearly binary open set that stops
  changing (3.3).
- What it does show, and this is a result about the design as configured and not only about the test: **started at the
  built head's link value with the cost on from the first epoch, hard-concrete links close and stay closed, and the
  description-length optimum is not what they find.** The built head's defaults are the same start (`initial_link_logit` -3,
  `initial_readout_bias` 0), so this is not a quirk of the planted world, although it is measured only there.
- On churn itself the only like-for-like evidence is this pass's delayed-cost probe, one fit per world: from the
  half-open start the planted links found fall from 24 / 27 / 27 at churn 0 to 22 / 25 / 27 at 0.2 and 18 / 19 / 24 at
  0.4. The sigmoid arm's recall in the run falls from 0.98 to 0.98 to 0.79. Three fits, one schedule: enough to say the
  links did not collapse under churn in that configuration, not enough to size the cost of churn or compare it with
  the sigmoid arm's.

**What would have to change for the check to answer the question** (each is a change to the check; the choices they
expose are the owner's, section 7):

1. A hard-concrete configuration that recovers the planted links at churn 0 first (a start, and whether the cost is on
   from the first epoch), chosen and recorded before the churn columns are read. Without it churn is confounded with a
   failed fit.
2. A record of the open set over epochs, and stability read from it: the number of links that change state between
   epochs after the burn-in, and how long the set has been unchanged at the end (which is also the quantity ruling
   (12)'s joint stopping condition needs). Loss curves that carry sampling and churn noise cannot serve.
3. Restart agreement measured on fits that differ (a random start for the sigmoid arm, or its restarts dropped at
   churn 0), with empty sets not scored as agreement.
4. The same definition of an open link and the same objective for both arms where they are compared, or the comparison
   labelled as unlike.
5. Planted links of more than one strength (some weak), since a link that is its own gate can hold only 0 and 1
   without noise.
6. Budget set per start: 2000 epochs are enough for the starts at -3.27 and 0 and too few for +2.
7. For "while modules are re-formed": the test's churn is replacement around the truth with identity kept. Whether
   links survive modules that are actually re-formed and matched across epochs is outside what this world can show;
   the earlier reading's ninth further measurement (wrong starting modules, re-formed against fixed) is still the one
   that would.

## 4. Check B: the attention readout (rulings (17) to (19))

The ruling's question: "The planted test checks (18) rather than comparing it with the menu", (18) being the attention
with a two-number query over a module's reached members, the members flipped as in (8) before pooling (17), and the
weight share reported.

### 4.1 What the page's numbers show

Spearman between the activation logit and the planted value, P = 1200, churn 0, mean over seeds (page):

| kind | attention_as_ruled | attention_unflipped | attention_with_type_key_bias | one_number_pooling |
|---|---|---|---|---|
| mean | 0.53 | 0.98 | 0.54 | 0.49 |
| signed maximum magnitude | 0.50 | 0.98 | 0.53 | 0.56 |
| median | 0.30 | 0.73 | 0.39 | 0.32 |
| signed standard deviation | 0.35 | 0.93 | 0.37 | 0.40 |
| power mean | 0.42 | 0.98 | 0.45 | 0.36 |
| type_weighted | 0.39 | 0.65 | 0.41 | 0.34 |
| type_contrast | 0.35 | 0.24 | 0.40 | 0.39 |
| type_conjunction | 0.20 | 0.33 | 0.18 | 0.01 |
| least_moved | 0.19 | 0.35 | 0.21 | 0.15 |

Read at face value: the arm as ruled recovers nothing well, and the same attention without the flip recovers the mean,
the maximum, the power mean and the signed standard deviation. The page says, in one sentence, that the planted
functions are on unflipped responses. That sentence decides the table.

### 4.2 The as-ruled arm's deficit is the planted convention, not the attention

The world's planted functions are taken over the members' responses as they are. The flip gives 4.5 of a module's 12
members the sign -1 on average (page; range 0 to 11; 2% of modules have none). So a module planted as "the mean of its
members" is, for the flipped arms, a signed combination with about a third of the signs reversed, and no arm that pools
flipped values with non-negative weights can form it. Two pieces of evidence that this, and not the attention, is what
the first column measures:

**(a) In the run's own JSON the deficit grows with the number of members the flip reverses.** Churn 0, the five
symmetric kinds, per module; "minority" is min(f, 12 - f) for f flipped members, since reversing all members is one
overall sign that the scale can absorb (`json_check_b.py`):

| minority | modules (P = 1200) | attention_as_ruled | attention_unflipped |
|---|---|---|---|
| 0 | 1 | 0.96 | 0.99 |
| 1 | 4 | 0.77 | 0.99 |
| 2 | 10 | 0.48 | 0.96 |
| 3 | 13 | 0.57 | 0.91 |
| 4 | 12 | 0.38 | 0.90 |
| 5 | 16 | 0.23 | 0.90 |
| 6 | 4 | 0.18 | 0.92 |

P = 300 shows the same fall (0.48, 0.62, 0.53, 0.40, 0.21, 0.25 for minorities 1 to 6, against 0.83 to 0.97).

**(b) With the functions planted in the flipped convention the table turns over (this pass).** `diag_b.py` rebuilds
each world with every planted function taken over the members' responses multiplied by the sign the flip gives them
(signs from the true members' profiles over the 1200 training rows; labels redrawn), and calls the repository's
`fit_attention_check` unchanged. P = 1200, churn 0, 300 epochs, mean of seeds 0 to 2 (`diag_b.json`,
`read_diag_b.py`; a first run of this script was invalid and is set aside, see the progress log, step 8):

| kind | attention_as_ruled | attention_unflipped | attention_with_type_key_bias | one_number_pooling |
|---|---|---|---|---|
| mean | 0.98 | 0.58 | 0.99 | 0.99 |
| signed maximum magnitude | 0.97 | 0.54 | 0.97 | 0.98 |
| median | 0.86 | 0.28 | 0.88 | 0.87 |
| signed standard deviation | 0.95 | 0.39 | 0.95 | 0.95 |
| power mean | 0.98 | 0.46 | 0.98 | 0.99 |
| type_weighted | 0.78 | 0.35 | 0.81 | 0.76 |
| type_contrast | 0.16 | 0.34 | 0.25 | 0.10 |
| type_conjunction | 0.18 | 0.38 | 0.17 | 0.01 |
| least_moved | 0.46 | 0.24 | 0.45 | 0.45 |

So each arm recovers what is planted in its own convention and loses what is planted in the other. **The page's
headline contrast between `attention_as_ruled` and `attention_unflipped` is a measurement of how far apart the two sign
conventions are in this world, and says nothing for or against ruling (17) or (18).** Which convention is the right
one is not something a planted test can say: whichever is planted wins. Ruling (17) already chose the flip ("so that
members moving in opposite directions add rather than cancel"); the check planted the other one.

### 4.3 What (18) recovers when the convention matches (the ruling's question)

Taking each arm in its own convention (`attention_unflipped` on the run's world, from the page; `attention_as_ruled` on
the flipped-planted world, this pass), P = 1200, churn 0, three synthetic worlds:

- **Mean, signed maximum magnitude, power mean: recovered** (0.97 to 0.99 in both conventions, every seed at or above
  0.96). This agrees with what (19) says (18) gives.
- **Signed standard deviation: tracked at 0.93 to 0.95, which is not the same as computed.** (18) is a weighted mean and
  "cannot give spread" (9.158 (18)); the planted value is sign(mean) x spread, and in this world a weighted mean ranks
  perturbations nearly as it does (inference from the correlation; no measurement here separates the two). The check
  therefore cannot be cited as showing (18) reads spread, and (19)'s recorded reservation is neither confirmed nor
  removed by it.
- **Median: partly** (0.73 unflipped, 0.86 flipped), as expected of a function outside the family.
- **type_weighted: 0.65 (unflipped), 0.78 (flipped), and the second key is not what gets it there**: pooling on |v|
  alone reaches 0.76 where the two-number query reaches 0.78 and the key-bias arm 0.81 (flipped-planted world). A mean
  over the members of one type is correlated with the mean over all of them, and that correlation is most of the number.
- **type_contrast: not recovered** (0.16 to 0.25 flipped-planted; 0.24 unflipped), in any arm. A weighted mean with
  non-negative weights cannot subtract one type from another, and the value layer's per-type weights are shared by all
  36 modules.
- **type_conjunction: not recovered** (0.18 as ruled on the flipped-planted world; 0.33 unflipped on the run's world).
  It is the one kind where the second key does something measurable: one-number pooling reads 0.01 to 0.02 everywhere.
  The earlier reading found this kind to be mostly a magnitude, which a signed weighted mean does not carry.
- **least_moved: 0.35 (unflipped) and 0.46 (flipped) at the run's 300 epochs; 0.52 and 0.59 at 1200 epochs (this
  pass), per seed 0.44 / 0.43 / 0.70 and 0.65 / 0.32 / 0.79.** The learned first query number is negative as it should
  be and still growing (mean -1.5 at 300 epochs, -6.5 at 1200). So the run's budget is too short for this kind, the
  only kind where 1200 epochs changed anything, and (19)'s statement that (18) gives "the least-moved member" is
  supported in direction and not yet in degree: three worlds, one of them at 0.32.

**On "(18) can weight a member by what it is"** (one of (19)'s three reasons). In this check the second key adds
between -0.01 and +0.06 Spearman over pooling on |v| alone on every kind but the conjunction, and a type bias in the
key adds 0.03 on type_weighted and 0.09 on type_contrast (0.16 to 0.25), neither of which makes the kind recovered.
The check as built could not show more than that, for a reason of its own making: its node state is the response
times a constant vector per type, so a key with no bias is c_type x, a signed multiple of the response, and cannot
prefer a type irrespective of how far the member moved (the docstring says as much). The encoder's state is
`(response @ self.channel_expansion) * gate` (`linear_response_encoder.py`, line 1665), which has that rank-one form
only when there is one propagation channel; the check has one. So whether the as-ruled key can tell members apart by
what they are is **not tested** here: the check shows it cannot when the state carries nothing but the response, which
follows from the algebra, and is silent on a state that carries more.

**The weight share (17).** In the fits where the readout works (flipped-planted world, as ruled, churn 0), the mean
share on the most-moved member is 0.55 for modules planted as the maximum and 0.50 for the power mean against 0.32 for
the mean (about 7 members reached), and the effective number of members 3.3 and 3.7 against 6.2. So the share moves in
the right direction, but a module that recovers the planted maximum at 0.97 still puts only about half its weight on
the most-moved member: the share would not, read alone, identify a "maximum" module. (17) asks for each member's share
for each drug and module; the check reports two summaries per module, which is enough for this purpose and not a test
of the per-drug report. The shares on the page's as-ruled columns come from fits under the mismatch of 4.2 and should
not be read.

### 4.4 A result the check did not look for: under churn the flip can reverse a whole module

On the flipped-planted world the as-ruled arm at churn 0.2 does worse than the unflipped arm does on the run's world
at the same churn, where at churn 0 the two were equal: mean kind 0.42 (seeds 0.72 / 0.11 / 0.42) against 0.86. Per
module, over the five symmetric kinds, the as-ruled arm at churn 0.2 has mean Spearman 0.61 but mean absolute Spearman
0.71, with 10% of modules negative and the lowest at -0.92 and -0.88: some modules are read with the opposite sign at
the test draw.

The cause is in how the flip is formed, measured directly (`diag_b_signs.py`): the signs are defined against a
centroid whose own overall sign is set by the member with the largest profile norm among that epoch's members. Over
200 churn draws per module, the share of draws in which more than half of the retained true members get the sign
opposite to their churn-0 sign is 0.10 / 0.10 / 0.12 at churn 0.2 (seeds 0 / 1 / 2; 17 of 36 modules reverse in more
than 10% of draws, 8 or 9 never) and 0.23 / 0.23 / 0.25 at churn 0.4. A further 23% to 31% of draws change some
member's sign without reversing the module.

Ruling (8) and (17) fix each member's sign relative to the module's centroid and say nothing about the centroid's own
sign; the rule "start at the member with the largest profile norm" is the builder's reading. With a signed readout a
reversal turns "this module rises" into "this module falls" for every link of the module at once. The unflipped arm
has no such degree of freedom, which is why it degrades less under churn. This is partly a property of the test's
churn (random replacement can bring in a new largest-norm member at any epoch) and would be damped by profiles
smoothed across epochs (ruling (1)) and modules carried across epochs; but nothing ruled so far anchors a module's
overall sign from one epoch to the next (question B2).

### 4.5 Other places where a check-B number could be the setup

- **Training budget.** 300 epochs: enough for every kind but least_moved (4.3).
- **The key-bias arm exists only with the flip**, so on the page it is compared under the mismatch. In its own
  convention it changes little (4.3); without the flip on the run's world (this pass: the key-bias arm with every sign
  forced to +1) it gives type_weighted 0.64, type_contrast 0.27, type_conjunction 0.46 against 0.65, 0.24, 0.33
  without the bias.
- **The second key reads the unflipped state** while the value is flipped (section 2). On the flipped-planted world
  the two-number query and the one-number pooling are nearly equal, so the choice had little effect here; it is a
  choice the ruling leaves open, not one the check tested.
- **The AUROC carries the step at the reach boundary** in every arm (the page says so), so the gap to the planted
  ceiling (for example 0.72 against 0.79 for the mean kind in a matching convention) is not the attention's.
- **Start values** (v = x, query at zero so the readout starts as the plain mean): no sign in the numbers that they
  decide a result; the mean, the maximum and the power mean are all reached from that start.
- **Seeds.** Three worlds, one fit each. Differences below about 0.05 between arms are not resolved; the per-seed
  spread on the type kinds and least_moved is 0.1 to 0.5.

### 4.6 Can check B as built answer the ruling's question?

Partly, and not through the arm it names.

- The arm `attention_as_ruled` on the run's world cannot answer it: its targets lie outside its family by construction
  for every module with a mixed-sign membership, which is 98% of them.
- The arm `attention_unflipped` does answer "what does the attention of (18) recover" for the pooling itself, in the
  convention where it is planted, and by this pass's flipped-planted runs the as-ruled arm answers the same in its
  convention at churn 0: the mean, the maximum and the power mean yes; the median partly; the signed standard deviation
  tracked but not shown to be computed; type_weighted mostly through its correlation with the mean; the contrast and
  the conjunction no; the least-moved member in direction, under-trained.
- The flip of (17) is not tested by the run at all (the one arm that has it is confounded), and this pass's probe
  finds a problem with it under churn that the run could not see (4.4).
- The second key's stated purpose is not tested (4.3).

**What would have to change for the check to answer the question:**

1. Plant the functions in the convention (17) rules, or in both and report each arm in each; say in the page which is
   planted before any table.
2. Give the flip a rule for the module's overall sign across epochs and at test, or measure reversals per epoch and
   report them beside every churn column.
3. Train long enough for the least_moved kind, or report the learned query's movement over epochs so that an
   unfinished fit is visible.
4. A node state of more than one channel (rank above one per node), if the second key's ability to tell members apart
   by what they are is to be tested rather than assumed.
5. A kind that separates spread from a weighted mean (for example an even spread, without the sign of the mean), if
   the check is to bear on the reservation recorded under (19).
6. As in the earlier reading (its section 3.2): score each fit on the true members as well as on a churned draw, so
   that the cost of training under churn is separated from the cost of reading a churned set. Check B's churn columns
   fold the two together, as the earlier test's did.

## 5. What neither check, nor this pass, says

- Nothing about the project's graph, its encoder's fields, its symptoms or its training sizes.
- Nothing about modules re-formed from profiles; churn here is random replacement around correct modules with identity
  kept (both checks' docstrings; the earlier reading, section 3.1).
- Nothing about the two heads together: check A fixes the readout to the planted function, check B gives each module
  one sigmoid link. Whether hard-concrete links recover when the readout is the attention, itself being learned, is
  untested, and 3.3 suggests the interaction between a link that can be exactly zero and a readout still being fitted
  is exactly where the difficulty lies (inference).
- This pass's own probes (the +2 start, the delayed cost, the flipped-planted world, the sign reversals) are one
  configuration each, one fit per world for most, run today to locate where the run's results come from. They are not
  the checks the rulings ask for and should not be recorded as having passed them.

## 6. Proposed entry for `docs/references.bib` (not added)

```
@inproceedings{louizos2018learning,
  author    = {Louizos, Christos and Welling, Max and Kingma, Diederik P.},
  title     = {Learning sparse neural networks through {$L_0$} regularization},
  booktitle = {International Conference on Learning Representations},
  year      = {2018},
  url       = {https://arxiv.org/abs/1712.01312},
  note      = {PubMed not searched (a machine learning proceedings paper); Crossref's bibliographic search returned no record for it on 1 December 2026 (five other works; the DOI 10.48550/arXiv.1712.01312 is arXiv's). Fields from the arXiv record (1712.01312v2, 22 June 2018, whose comment reads "Published as a conference paper at the International Conference on Learning Representations (ICLR) 2018") and OpenAlex (W2771655537, which holds the arXiv version, type preprint, 2017, the same three authors and title). The proceedings' own page was NOT read: openreview.net (forum id H1Y8hhg0b) answered with a check that the visitor is human on 1 December 2026, and dblp.org's search answered HTTP 202 with the same; both are recorded as refusals, so the ICLR publication rests on the authors' own arXiv comment and is to be confirmed on the proceedings page. Full text held as arXiv's HTML of v2, read 1 December 2026 on Fable (sections 2.1, 2.2 eq. 12 and 13, 4, 4.1); the authors' code file l0_layers.py read for the gates' start value. Peer reviewed if the ICLR claim holds (programme-committee review).}
}
```

The convention for a conference paper Crossref does not hold asks for the proceedings' own page confirmed against
OpenAlex (CLAUDE.md, 1 December 2026). The proceedings page is the one thing not obtained: two routes refused, both
named above; the address for the owner to open is https://openreview.net/forum?id=H1Y8hhg0b.

## 7. Questions for the owner

Each can be answered without the others. None is answered here.

**Check A (ruling (16))**

- **A1. The start of a hard-concrete link.** The ruling leaves it open. Measured on the planted worlds at 1200 training
  perturbations and no churn, the share of planted links found was 0.17 from the built head's expected link (log alpha
  -3.27, where the test-time link is exactly 0), 0.54 from half open (log alpha 0, the default of the paper's code),
  and about 0.77 from mostly open (log alpha +2, which needed 6000 epochs). Which start should the head, and a rerun of
  the check, use?
- **A2. When the description-length cost of (11) switches on.** With the cost on from the first epoch the links close
  before the readout is fitted; with it off for the first 1000 epochs and then raised, 0.71 to 0.87 of the planted
  links were found from the half-open start. May the cost be delayed or raised gradually during training, or must the
  objective be the same at every epoch? (A schedule is a numerical choice, so under the modelling rule it would need
  its justification recorded.)
- **A3. Links of more than one strength in the check.** A link that is its own gate holds only 0 and 1 without noise
  in training; the check planted every link at 0.9, which such a link fits as 1. Should a rerun plant weak links too
  (for example 0.3 beside 0.9), so that what (16)'s "one parameter per link" does to a weak link is measured before
  the build?
- **A4. Which value of a link is the link once training ends**: the paper's test-time estimator (exactly 0 below log
  alpha -2.40), which the check used, or the gate's expected value, which is what `HardConcreteNodeGate` returns in
  evaluation mode (exactly 0 only below about -6.4)? It decides both the prediction and which links (11) counts as
  open. In the run the expected value gave the higher test AUROC in all 108 hard-concrete fits.
- **A5. What "train stably" is to mean as a number.** The run's columns (whether the loss ever rose, its variance over
  the last 20 epochs) cannot separate a stable arm from an unstable one. Is "the number of links that change between
  open and closed per epoch after a burn-in, and the number of epochs since the open set last changed" the quantity
  you want, or another?
- **A6. Whether a planted check of (16) still has to pass before the build.** As built it answers neither yes nor no.
  Do you want it rerun with the changes of section 3.5 before the head is built, or is what it did show (the links
  close and stay closed from the built head's start with the cost on) enough to decide how to proceed?
- **A7. The price at small training sizes.** At 300 training perturbations the proposed price, (1/2) log2 P bits per
  open link, is more than 14, 12 and 2 of the 34, 32 and 31 planted links are worth in the three worlds, so the cost's
  own optimum leaves real links out. Is that the behaviour you want from (11) at a small label count, or should the
  price (proposed, not ruled) be looked at again?

**Check B (rulings (17) to (19))**

- **B1. The sign convention of the planted functions.** The check planted every function on unflipped responses, so
  the arm that flips was tested against functions it cannot form. Should a rerun plant them on flipped responses, as
  (17) rules, on both conventions, or as built?
- **B2. A module's overall sign from one epoch to the next.** (8) and (17) fix each member's sign against the centroid
  but not the centroid's own sign. As built (the centroid starts from the member with the largest profile norm), a
  whole module reversed in about 10% of draws when 20% of members changed and about 23% when 40% did. How should a
  module's overall sign be fixed across epochs and at test?
- **B3. Does the second key of (18) read a member's node state before or after the flip?** The check reads it before
  (so the key sees the sign the value has had removed). The ruling does not say.
- **B4. Testing "(18) can weight a member by what it is".** With one propagation channel the node state carries only
  the response times a constant per type, and the second key then added almost nothing over pooling on |v| alone.
  Should a rerun use a node state with more than one channel, so that this reason for (19) is tested?
- **B5. A contrast within a module.** No arm recovered the planted contrast ("type A up while type B down", Spearman
  0.16 to 0.25 in the matching convention), and a weighted mean cannot form one. Is there a physiological case for a
  symptom that depends on two parts of one module moving in opposite directions after the flip, or is this kind not
  one the readout needs?
- **B6. The type bias in the second key.** It was a measurement arm outside the ruling; in a matching convention it
  moved type_weighted from 0.78 to 0.81 and type_contrast from 0.16 to 0.25. Keep it in a rerun, or drop it?
- **B7. Spread.** The planted signed standard deviation was tracked at 0.93 to 0.95 by a weighted mean, which does not
  show that (18) reads spread. Do you want a planted kind that separates spread from a weighted mean, to bear on the
  reservation recorded under (19) and the open item "whether the reduce gains an even statistic or the members'
  spread"?

**Recording**

- **C1.** May the session record in row 9.158 that both checks were built and run on 1 December 2026 and that, as
  built, neither settles its ruling's question, with this reading filed as a record, leaving "the planted checks of
  (16) and (18)" in the open list?
- **C2.** The entry proposed for Louizos, Welling and Kingma 2018 rests on arXiv and OpenAlex; OpenReview and dblp both
  answered with a check that the visitor is human. Can you open https://openreview.net/forum?id=H1Y8hhg0b to confirm
  the ICLR 2018 publication, or should the entry go in on the arXiv record's own statement with that gap named?

## Added on filing (2 December 2026, by the session that committed this record)

- The scripts, logs and outputs this report places "in this folder" are filed in
  `docs/records/2026-12/planted_head_checks_reading_2026-12-01/`. The JSON of the contaminated first run of `diag_b.py`
  is not filed; its log is. The saved pages under `pages/` are kept on the machine under
  `data/raw/public_pages/fable_2026-12-01/`, which git does not track.
- Section 6 proposes a new key, `louizos2018learning`. The paper was already in `docs/references.bib` as
  `ref26_welling2018`; a Fable pass of 2 December 2026 rebuilt that entry in place (commit 699418f), and no second entry
  was added.
- The owner's answers to the questions of section 7 are recorded in decision 9.159 of `docs/open_decisions.md`.
