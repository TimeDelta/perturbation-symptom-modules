# Fable pass: reading test 1 of decision 9.162, the planted check of treatment differentiation by derived relief

5 December 2026. Model: Fable (claude-fable-5-2). Worktree branch `worktree-agent-a9fa45cd8d9c38120`, read at commit
`f7daf230` (the script, the module, their tests, the page and its JSON, the build log; the page's stamp names
`2765586`, the commit the run was made at). The check's code and its page are not changed by this pass. Unregistered
record; the session that asked for it registers it.

**What every number here is measured on.** Synthetic worlds built by
`experiments/run_planted_treatment_differentiation.py` (World 2 of the growth check, a 600-node signed ring with
shortcuts, with symptoms and relievers added), on 5 December 2026. Nothing here is measured on the project's graph (no
release, no v5 build) or on its labels, so nothing here says what derived relief does there: as the owner put it for
planted work, it "will only validate the method not the model". Numbers marked "the page" are from
`docs/generated/planted_treatment_differentiation.md` and its JSON (seeds 0 to 4, kappa 1 and 4). Numbers marked
"this pass" were computed today by the scripts in
`docs/records/2026-12/planted_treatment_differentiation_reading_2026-12-05/`, which import the check's functions
unchanged, rebuild its worlds from their seeds and write only into that folder:

- `json_tables.py` (output `json_tables.txt`): tables from the page's JSON; nothing rebuilt.
- `world_probe.py` (output `world_probe.json`): the worlds rebuilt for seeds 0 to 9 (5 to 9 are seeds no build step
  saw); the page's measures recomputed, the scale of the relievers, deliberately broken derivations, compounds of the
  reversed sign, other doses, other constructs, relievers acting from outside the module, a reading with no modules,
  and how concentrated each weighting is.
  Its one departure from the script: where the script's dose calibration refuses a reliever's pattern and stops
  (section 4, fault 1), the probe redraws the pattern from the same stream and counts the redraw (2 patterns in 20
  worlds, none in seeds 0 to 4). The per-world files it writes while running (`world_probe_runs/`) are not kept;
  `world_probe.json` holds every world.
- `probe_tables.py` (output `probe_tables.txt`): the tables of `world_probe.json`, and its check against the page.
- `refused_pattern.py` (output `refused_pattern.txt`): the dose response of the pattern the script refuses.

This pass gives recommendations, not rulings: the three design choices are the owner's. A sentence that goes beyond a
number is marked as inference. "Own reliever" is the page's term: the reliever built on class k's planted module.
Chance for the mean own rank is 4.5 of 8.

## 0. Short answers

1. **What the results show.** In these synthetic worlds a head fitted to `induces` labels alone carries what derived
   relief reads. Given the true modules it ranks a class's own reliever first in 79 of 80 classes on the page (158 of
   160 over ten seeds, this pass). On grown modules the own reliever is first in about two thirds to three quarters
   of classes, mean rank about 1.9 of 8 against a chance of 4.5, every world below its 5% point, and this does not
   depend on the planted modules being recovered (1.6 of 8 recovered at kappa 1, the same rank). Seeds the build never
   saw agree (grown 1.80 and 1.70 on seeds 5 to 9). `mean_link` is worse on every fitted head. The two opposition
   units cannot be told apart at the dose the page uses.
2. **What they do not show.** (a) That relief works by opposing what induces: the worlds' only relief is that rule
   applied to the planted model, so nothing in them could contradict it. (b) That the method recovers classes: the
   classes and constructs are handed in, though row 9.162 describes the test as recovering them. (c) Direction, from
   the positive rows alone: a derivation that ignores the sign of the effect ranks the own reliever first just as
   well (on grown modules better, 1.59 and 1.66 against 1.93 and 1.84); direction is shown only together with
   compounds of the reversed sign, which the derivation ranks last (this pass). (d) That the modules matter: a
   reading with no modules, computed by this pass as a reference, gives 1.56 and 1.55 where the grown arm gives 1.93
   and 1.84. (e) Anything about potency, breadth of action, errors in a compound's predicted field, v5 or the
   registered head.
3. **The negative control** is at chance (no world of 20 at p <= 0.05 under the primary reading), and it would be
   for any derivation, right or wrong, because its relievers have no tie to any class. It guards the statistic, not
   the method. Its relievers also do not "oppose every module equally" as labelled (planted drives from -9.1 to +3.2
   where -2.94 was intended); the null is unharmed.
4. **Fairness.** Fair as a test of whether the fit holds the needed links and signs. Generous in everything else:
   the truth is the method's premise; one class is one module is one construct; relievers are built from the planted
   members, signs and half-way values, at a matched dose 100 to 700,000 times below a training source; only eight
   candidates; the compound's field is exact. Relievers acting from outside the module give the same result (this
   pass), so membership of the sources is not what it rests on.
5. **The three choices.** *Weighting:* `joint` concentrates a construct's weight on the one module that covers all of
   it (a module sharing two of three symptoms gets 5.5% of the weight, against 67% under `mean_link`); it wins in
   every condition run, partly because it tolerates mis-scaled drives and partly because it stands in for the
   patient's state in worlds where one module makes one class, the case it cannot lose. *Opposition unit:* no
   difference at the matched dose; at large or unequal doses `activation_fall` follows the planted truth more closely
   (Spearman 0.82 to 0.88 against 0.65 to 0.73 for `logit` at a training source's size), with the caution that the
   truth shares its half-active assumption. *Dose:* the matched dose removes potency and hides the differences
   between readings; with one fixed size the truth itself no longer ranks the own reliever first (1.66, 1.88).
6. **Is a varied run needed?** For the unit and the dose, this pass's probe is that run (20 worlds, seven dose
   settings) and is enough to choose on. For the weighting, no run on these worlds can decide it; a world with
   two-module classes is needed before `joint` is ruled.
7. **Faults.** None changes a number on the page (the probe reproduces all 260 of its rank lists). One stops the
   script: `calibrated_dose` (script lines 243 to 255) assumes the planted value falls steadily with the dose and
   refuses patterns for which a valid dose exists, so seeds 5 and 8 cannot be run. Four labels do not say what was
   built (section 4).
8. **Recommendations** (section 5): `joint` as the working weighting, to be confirmed on a two-module world;
   `activation_fall` with `logit` reported beside it; the matched dose kept as primary with a potency-varied arm and
   agreement with the planted truth reported; the reversed-sign set and a module-free reading added to the script;
   fault 1 fixed before any rerun.

## 1. What the planted results show about telling treatments apart

### 1.1 What is planted, in one paragraph

Eight planted modules of ten nodes each induce three of twelve symptoms (link 0.9, leak 0.05); class k is "the
presentation of module k" and its construct is that module's three symptoms. Reliever k is a compound with three
sources on members of module k, each of the sign opposite the member's planted sign, at a dose calibrated on the
planted model so that it moves module k's planted logit by exactly beta = -2.944 (half active to 0.05). No relief
label exists anywhere. The head is fitted to `induces` labels of 1000 random three-source perturbations; relief is
then read off the fitted head by `derived_relief`. The question each row answers is: among the eight relievers, does
the derivation rank class k's own reliever highest for class k?

### 1.2 The arms, on the page (seeds 0 to 4, primary reading `joint`/`activation_fall`)

| arm | what it reads | kappa 1: mean own rank, ranked first of 8 | kappa 4 |
|---|---|---|---|
| `planted_patient` | the planted noisy-OR applied to a class's patient: the truth, not the method | 1.00, 8.0 | 1.00, 8.0 |
| `planted` | the derivation on the planted modules, signs, scale, links and leaks: the method's ceiling | 1.00, 8.0 | 1.00, 8.0 |
| `true_modules` | the derivation on a head fitted to the labels, given the true members and signs | 1.00, 8.0 | 1.02, 7.8 |
| `grown` | the same on the modules the growth rule grows from the training profiles | 2.05, 5.4 | 1.98, 5.6 |

Read plainly:

1. **The classes do differ in treatment response in these worlds, and the derivation applied to the planted model
   reads it without error** (`planted_patient` and `planted` 1.00 in every one of 80 classes). This says the worlds
   are built as intended and that the derivation's formula is not wrong for them. It is a check of the worlds and of
   the algebra, and it is satisfied nearly by construction (section 2.1).
2. **A head fitted to `induces` labels alone carries enough to rank the own reliever first, when the modules are
   given** (`true_modules`: 79 of 80 classes first). This is the first row that tests something not put in by hand:
   the fit has to recover which module induces which symptoms and with which sign. The one miss (kappa 4, seed 2,
   class 7; `json_tables.txt` section 2) is a module whose planted half-way value is 0.000137, where the fitted head
   gives the own reliever a relief of 0.001 against 0.15 to 0.33 elsewhere.
3. **With grown modules the own reliever is first in about two thirds of classes (55 of 80) and the mean rank is
   about 2 of 8.** Every one of the ten worlds is below the 5% point of its own exact null (exact p from 5e-05 to
   0.011). The misses are not small slips: `json_tables.txt` section 3 shows that the ten classes ranked 5th or worse
   (five at each coupling) all have an own relief of about zero or below (from -0.024 to +0.0014, where the largest
   own relief in the same worlds is 0.17 to 0.32), six of the 80 at or below zero. In those classes the
   derivation reads the class's own reliever as
   doing nothing, or as slightly worsening; it is not outranked by a stronger compound. Inference: the grown
   modules around those planted members either carry no fitted link to the class's symptoms or carry the sources
   with the wrong relative sign. Section 1.5 gives what the probe adds.
4. **Recovering the planted modules is not what the grown arm's result rests on.** At kappa 1 the growth rule
   recovers 1.6 of 8 planted modules (best match of Jaccard at least 0.5) and at kappa 4 6.0 of 8, yet the mean own
   rank is the same (2.05 and 1.98). Per class (`json_tables.txt` section 3): at kappa 1 the 8 recovered classes have
   mean rank 1.12 and the 32 unrecovered ones 2.28; at kappa 4, 1.93 (30 classes) against 2.10 (10). So recovery
   helps where it is rare and does not help where it is common, and the differentiation at kappa 1 comes mostly from
   grown modules that are not the planted ones. Inference: a grown fragment that contains a reliever's source nodes
   with the right relative signs, and that the fit links to the right symptoms, is enough; whether it "is" the planted
   module does not enter the statistic.

### 1.3 The negative control

The page's `every_module_equally` rows: mean own rank 4.45 to 5.03 across arms and couplings, pooled p 0.46 to 0.95,
no world of ten at exact p <= 0.05 under the primary reading; over every arm and reading, 1 of 130 cells at
p <= 0.05 (min 0.040; `json_tables.txt` section 5; the cells of a world share its relievers and are not independent).

**What it shows is narrower than its label.** In the control, reliever d is built with no reference to class d: every
reliever gets freshly drawn sources on every module. So the index that calls reliever d "class d's own" is arbitrary,
and the eight relievers are exchangeable with respect to it. Any function of the fields whatever, right or wrong,
gives chance on such a control. The control therefore checks that the rank statistic and its permutation null do not
produce differentiation from nothing (they do not), and it cannot fail for a faulty derivation. Section 1.5 confirms
this with deliberately broken derivations. Two further points:

- The control's relievers do not "oppose every module equally" as the page says (section 4, fault 2): the sources on
  the eight modules superpose, and the planted drive of a control reliever on a module is far from the intended
  -2.944 on each. This does not harm the null (exchangeability is what makes it valid), but the sentence "no
  differentiation exists" should read "none exists by class": the relievers do differ from each other.
- A control that could catch a faulty method needs relievers that *are* tied to classes but should *not* be ranked
  first. This pass ran one such: the relievers' sources with the sign reversed (section 1.5, "inducers").

### 1.4 The `mean_link` arm

On the page, `mean_link` gives the same 1.00 as `joint` in the `planted` arm, and is worse on both fitted heads:
`true_modules` 1.15 (kappa 1) and 1.62 (kappa 4) against 1.00 and 1.02; `grown` 3.00 and 2.80 against 2.05 and 1.98.

Why, from the algebra and probe 1. With link 0.9 and leak 0.05, `joint` weights the own module 0.741, a module that
shares two of the construct's three symptoms 0.0408 (5.5% of the own weight) and one sharing one symptom 0.0021
(0.3%); `mean_link` weights them 0.9, 0.6 and 0.3 (67% and 33%). 26 of 40 classes per coupling share two symptoms
with another class (`json_tables.txt` section 6). In the `planted` arm every reliever's drive on its own module is the
same, so 67% still loses to 100% and both weightings give rank 1. In a fitted head the drives are not the same
(section 1.5: the own reliever's fitted drive varies by more than tenfold between modules), so under `mean_link` a
neighbouring class's reliever with a larger fitted drive overtakes at a ratio of 1.5, and under `joint` only at a
ratio of 18. Inference: `joint` does better here because it is far more tolerant of mis-scaled drives when constructs
overlap, not because it reads the classes more truly; what each weighting means, and what in the worlds favours
`joint`, is section 3.1.

### 1.5 What this pass's probe adds (`probe_tables.txt`; seeds 0 to 9, ten worlds per coupling)

The probe rebuilds the worlds with the script's functions and reproduces the page: of 260 own-rank lists of seeds 0 to
4 (every arm, reading and reliever set), none differs (`probe_tables.txt` section 0). The spread it prints is the
sample standard deviation over worlds; the page prints the population one, so its figures are slightly larger.

**(a) Seeds the build never saw give the same picture.** The build log (step 4 and 5) shows the readings were compared
in scratch on seeds 0 to 2 at kappa 4, three of the worlds of the final run, before the primary reading was chosen. On
seeds 5 to 9, primary reading: `true_modules` 1.00 (kappa 1) and 1.02 (kappa 4); `grown` 1.80 (sd 0.66) and 1.70
(0.43), 6.2 and 6.4 of 8 ranked first, every world at exact p <= 0.05; the control 4.28 to 5.15, no world at
p <= 0.05; `mean_link` still worse (`grown` 2.42 and 2.70; `true_modules` 1.12 and 2.12). So the page's result is not
an artefact of choosing the reading on its own worlds. Over all ten seeds: `grown` 1.93 (0.65) and 1.84 (0.53).

**(b) Deliberately broken derivations: what each reliever set can catch** (primary reading otherwise; mean own rank,
`planted` / `true_modules` / `grown`):

| derivation | relievers of one module each, kappa 1 | kappa 4 | negative control, kappa 1 | kappa 4 |
|---|---|---|---|---|
| as built | 1.00 / 1.00 / 1.93 | 1.00 / 1.02 / 1.84 | 4.45 / 4.42 / 4.58 | 4.78 / 4.66 / 5.09 |
| the opposition's sign flipped | 8.00 / 8.00 / 7.08 | 8.00 / 7.97 / 7.16 | 4.55 / 4.58 / 4.42 | 4.22 / 4.34 / 3.91 |
| the sign ignored (relief from the size of the drive) | 1.00 / 1.00 / **1.59** | 1.01 / 1.06 / **1.66** | 4.45 / 4.42 / 4.62 | 4.74 / 4.66 / 4.88 |
| the links' module rows permuted | 4.39 / 4.38 / 4.34 | 4.42 / 4.60 / 4.54 | 4.19 / 4.08 / 4.21 | 4.71 / 4.76 / 4.36 |
| the links ignored | 4.50 / 4.50 / 4.50 | 4.50 / 4.50 / 4.50 | 4.50 / 4.50 / 4.50 | 4.50 / 4.50 / 4.50 |

Three things follow. First, the control is at chance for every derivation, right or wrong, as section 1.3 argued: it
tests the statistic. Second, the positive set does catch a derivation with the wrong links or the wrong sign. Third,
**the positive set cannot tell a derivation that reads the direction of the effect from one that reads only its
size**: ignoring the sign gives 1.00 on the planted and true modules, and on the grown modules it gives a *better* own
rank than the derivation as built (1.59 against 1.93; 1.66 against 1.84; p <= 0.05 in all 20 worlds). The reason is
that every reliever is the only compound aimed at its module, so "which compound touches the modules linked to this
construct" already identifies it. What the page's positive rows establish is therefore mostly *targeting* (the fitted
links connect the right modules to the right constructs); *direction* (opposing, not merely touching) is established
only together with the next probe. And the gap in the grown arm says where the grown arm's misses come from: in the
classes it gets wrong, the grown modules carry the reliever's sources with the wrong sign, which the sign-reading
derivation turns into "no relief" or "worsening" (the six negative own reliefs of section 1.2) and the sign-blind one
does not.

**(c) Compounds of the reversed sign ("inducers").** The same sources as each reliever with the sign aligned with the
members: compounds that raise the class's module. The planted truth ranks each last for its class (8.00). The
derivation ranks them 8.00 / 8.00 / 7.08 (kappa 1) and 8.00 / 7.97 / 7.16 (kappa 4) under the primary reading. This is
9 minus the relievers' rank exactly, and necessarily: the field is linear in the sources, the scaled response is odd,
and both opposition units are odd in the drive, so relief of the reversed compound is minus the relief of the
reliever. So the reversed set adds no new test of the *fit*; what it adds is the pair: a method that reads only size
ranks relievers *and* inducers first, the derivation as built ranks one first and the other last. Run as a pair, the
two sets are a control that a faulty method can fail, which the page's control is not.

**(d) How well the fitted heads recover the drive.** The dose is matched so that every reliever's *planted* drive on
its own module is -2.944. The fitted drive of the same reliever on the same module in the `true_modules` head is: at
kappa 1, median -3.01 (range -4.47 to -0.22, 1% weaker than -0.5); at kappa 4, median -1.08 (range -2.89 to -0.003,
20% weaker than -0.5). So with the true modules handed over, the head recovers the *sign* of the drive in all 160
classes and its *size* only loosely, worse at the stronger coupling. Ranks survive this because of `joint`'s
tolerance (section 1.4). In the grown head about half the modules (31.8 of 65.4 at kappa 1, 38.6 of 81.7 at kappa
4, on average) have a negative fitted scale (the overall sign of a grown module is arbitrary and the
scale absorbs it), a reliever drives a median of 3 and
2 grown modules by more than 0.1 logit, and for 8 and 17 of 80 relievers no grown module is opposed by even 0.1 logit.

**(e) Agreement with the planted truth beyond the own reliever.** The own rank looks at one cell per row. The Spearman
correlation, over the eight relievers, between a class's derived relief and the planted truth's (mean over classes,
then over worlds; primary reading): `planted` 0.90 and 0.92, `true_modules` 0.86 and 0.82, `grown` 0.56 and 0.65. The
grown arm orders the *other* relievers only moderately like the truth.

**(f) A reading with no modules does at least as well as the grown arm in these worlds.** As a reference point this
pass computed relief with no modules and no head: the cosine of the compound's scaled field with each training
perturbation's, times that perturbation's centred mean label over the construct, summed and negated ("a compound
relieves what the perturbations it is the opposite of induce"). Mean own rank: 1.56 (kappa 1) and 1.55 (kappa 4),
against the grown arm's 1.93 and 1.84; 5.6 and 5.4 of 8 ranked first; the control 4.69 and 4.66; the inducers 7.44
and 7.45. It is one untuned form computed by this pass, not a registered baseline, and it rests on the same premise
as route (b). What it shows is a limit of the test, not a defect of the method: in these worlds the differentiation
the page reports does not need modules to be found, so the page's result is not evidence that the *modules* are what
differentiates treatment. Test 1 as built has no comparator; this is the comparator it lacks.

### 1.6 What the results show and do not show, in sum

Shown, in these synthetic worlds:

- the derivation's formula is right for a world built on its premise (`planted` 1.00);
- a head fitted to `induces` labels alone, on the true modules, carries the links and the sign needed to rank the own
  reliever first in 158 of 160 classes over ten seeds, and last when its sign is reversed;
- on grown modules the own reliever is first in about three quarters of classes (5.8 and 6.0 of 8; mean rank 1.8 to
  1.9 of 8), every one of 20 worlds below its 5% point, without the planted modules having to be recovered;
- the rank statistic gives no differentiation where the reliever-to-class index is arbitrary;
- `joint` beats `mean_link` on fitted heads in every condition this pass ran, and the two opposition units cannot be
  told apart at the matched dose.

Not shown:

- **that route (b) is true of relief.** The world's only notion of relief is route (b) applied to the planted model
  (`planted_patient` is the planted noisy-OR with the reliever's planted drive added). No relief exists in the world
  that could disagree with the premise. The test asks whether fitting and growth preserve what the premise needs; it
  cannot ask whether the premise holds. That is test 3's job (item-level trial data), not test 1's;
- **that the method recovers classes.** Row 9.162 describes test 1 as "whether the method recovers classes that
  differentiate" treatment. As built, the classes and their constructs are handed in: class k *is* planted module k
  and its construct *is* that module's planted symptom set (the page lists this under what the run leaves out). What
  is tested is the ranking of relievers for given classes, not the finding of the classes;
- **that a class can be assigned from presenting symptoms** (9.131 (c)); the row says so itself;
- **that the modules add anything** over a module-free reading of the same fields and labels (1.5 (f));
- **anything about potency, selectivity or multi-module compounds**: each reliever acts on one module at a dose
  calibrated on the truth (section 3.3 gives what happens otherwise);
- **anything about v5, the registered head or real labels** ("validates the method not the model").

## 2. Are the worlds a fair test?

Short version: they are a fair test of one thing, whether a head fitted to `induces` labels carries what the
derivation reads; and they are generous to the method in everything that concerns the compounds, the classes and the
truth. Each point below says what is built in, what this pass measured about it, and which way it leans.

### 2.1 The truth is the method's own premise (leans towards the method; cannot be probed away)

The planted world holds no relief. A reliever "relieves" class k only in the sense that the planted noisy-OR's
symptom probabilities fall when the reliever's planted drive is added to the module logits of a patient whose module k
is half active. That is route (b) itself, applied to the planted parameters. Two properties of the world make it
hold exactly: the planted activation is a monotone sigmoid of the module's signed mean, so opposing the members is the
mirror image of inducing; and the fitted head has the same form. In a real system, lowering what raises a symptom
need not lower the symptom (compensation, U-shaped responses, a symptom maintained by something other than what
started it). So a pass on test 1 cannot count as evidence for route (b); it says that if route (b) holds, the fitted
model carries enough to use it. The training rows do reach the opposing side as often as the inducing side (a
module's planted value is at or below minus its half-way value in 10.0% of rows and at or above plus it in 10.0%;
`probe_tables.txt` section 2), but the labels hardly register it: a module at rest has activation 0.05, so pushing it
further down moves a symptom's probability by at most 0.9 x 0.05. Inference: what the head knows about opposition it
knows by extrapolating the sigmoid from the inducing side.

### 2.2 The relievers are built from the truth (leans towards the method; partly probed)

Each reliever's sources sit on planted members, with the planted signs reversed, at a dose found by bisection on the
planted module's value and half-way point. Nothing about a real compound is known that way. This pass built
relievers that act from outside: three nodes in no planted module, each adjacent to a member, signed so that each
alone lowers the module's planted value, at the matched dose (`probe_tables.txt` section 8). Such a reliever could be
built for every module in 16 of 20 worlds (in four, one module's pattern could not reach the target). In those 16:
planted truth 1.02 and 1.06; `planted` 1.02 and 1.04; `true_modules` 1.02 and 1.08; `grown` 2.05 and 2.01. So the
result does not rest on the sources being members. It still rests on the dose being matched and on one module per
reliever.

### 2.3 The matched dose is far from anything in training (direction unclear)

The matched doses are 1.5e-06 to 0.009 (median 0.0039 at kappa 1, 0.00052 at kappa 4) where a training source has
median size 1; a reliever's largest scaled response is a median 0.40 (kappa 1) and 0.07 (kappa 4) where a training
perturbation's is 5.1. The reliever is a whisper on three nodes, read by a head fitted on shouts. That it works says
the head's linear-in-the-mean form extrapolates downward; it also means that at this dose both opposition units sit
in their shared linear range, which is why the page cannot separate them (section 3.2). Spill onto other modules is
small but not nil: the planted drive of a reliever on another class's module has a median size of 0.0005 (kappa 1)
and 0.00001 (kappa 4), with a largest per world of median 0.85 and 0.57 and an extreme of +5.9 (a reliever *raising*
another module by twice its own drive, on a module whose half-way value is tiny).

### 2.4 One class, one module, one construct, every link the same (leans towards the method, and towards `joint`)

Class k is made by module k alone; its construct is exactly module k's three symptoms; every planted link is 0.9 and
every leak 0.05. A class made by two modules together, a construct that is "any two of these four", links of unequal
strength, or a symptom with a high base rate are all absent. This is the setting in which `joint` is exactly the
right discount (section 3.1). This pass perturbed the constructs only mildly (`probe_tables.txt` section 7): with one
of the three symptoms dropped the `planted` arm is no longer perfect (1.15 and 1.18, because two classes can then
share a whole construct; as few as 6 distinct constructs of 8) and the fitted arms are a little worse (`true_modules`
1.20 and 1.29, `grown` 2.27 and 2.10); with one foreign symptom added, `planted` 1.06, `true_modules` 1.07 and 1.11,
`grown` 2.16 and 2.04. Mild changes cost little. The changes that could cost a lot (two-module classes) need a new
planted truth and were not run.

### 2.5 Eight candidates, each built for a class (leans towards the method)

The own reliever is ranked among eight compounds, the other seven of which are other classes' relievers at the same
planted strength. There is no compound built for no class, none that acts broadly, none much stronger. Chance is 4.5
of 8. On real data the candidates are every compound with a predicted field. Not run.

### 2.6 The compound's field is the true field (leans towards the method)

Derived relief reads "the compound's predicted effect". In the worlds the field of a reliever is computed by the same
propagation, on the same graph, that made the training fields: the prediction is exact. Errors in a compound's
targets, signs or strengths, and errors in the graph, do not exist here. On the real graph these are the encoders
and the graph build, and nothing in test 1 says how much of them the derivation tolerates.

### 2.7 The negative control cannot fail (neutral for the method, weak for the test)

Section 1.3 and 1.5 (b). It guards the statistic. The pair of relievers and reversed-sign compounds (1.5 (c)) is the
control with teeth; a further one, relievers that hit a class's module with sources whose effects cancel, was not
run.

### 2.8 The reading was chosen on three of the final worlds (checked; no effect seen)

Section 1.5 (a): seeds 5 to 9 agree with seeds 0 to 4.

### 2.9 What leans against the method

The head trains for 300 epochs with one learning rate; the growth arm is one arm with no pruning; the fitted drive is
loose at kappa 4 (1.5 (d)); the grown arm's misses are sign errors of the grown modules (1.5 (b)) and not a weakness
of the derivation. So the grown arm's 1.8 to 2.0 is probably not the best the pipeline can do in these worlds
(inference).

### 2.10 Judgement

Fair for: "does a fit to `induces` alone hold the links and signs derived relief needs, with given and with grown
modules". Not a test of: route (b)'s premise, class recovery, potency, breadth of action, errors in the predicted
field, or the modules' contribution. On the real graph every one of the generous choices goes away at once, so the
page's ranks should be read as an upper region for what test 1's design can show, not as an estimate of what the
method does on v5.

## 3. The three open design choices

Numbers are from `probe_tables.txt` (seeds 0 to 9), kappa 1 then kappa 4 unless said.

### 3.1 The construct weighting: `joint` or `mean_link`

**What each one says.** Both answer "how much does module k induce construct C", to weight the module's opposition.

- `mean_link`: the average, over the construct's symptoms, of the module's link to each. A module that induces two of
  three symptoms counts two thirds as much as one that induces all three. The construct is read as a list of
  symptoms, each relieved on its own.
- `joint`: the probability that the module, fully active and alone, produces *every* symptom of the construct, minus
  the probability the leak does. A module that misses one symptom falls to the leak's level for it. The construct is
  read as a whole presentation that one module has to explain.

**What it changes in the arithmetic.** At the planted link 0.9 and leak 0.05, for a three-symptom construct:

| module induces | `joint` weight | relative | `mean_link` weight | relative |
|---|---|---|---|---|
| all three symptoms | 0.741 | 1 | 0.9 | 1 |
| two of three | 0.0408 | 0.055 | 0.6 | 0.67 |
| one of three | 0.0021 | 0.003 | 0.3 | 0.33 |

So `joint` puts nearly all the weight on one module: in the fitted heads the top module holds a median 95% and 97%
of a class's weight on true modules and 73% and 78% on grown ones, against 35% and 36%, and 19% and 20%, under
`mean_link` (`probe_tables.txt` section 10). Under `joint`, relief of a construct is in effect "the opposition of the
one or two modules that best cover it"; under `mean_link` it is a broad average over a dozen grown modules.

**What it changes in the results.** `joint` is ahead on the fitted heads in every condition run (mean own rank, all
with `activation_fall`):

| condition | `true_modules`: joint, mean_link | `grown`: joint, mean_link |
|---|---|---|
| matched dose, kappa 1 | 1.00, 1.14 | 1.93, 2.71 |
| matched dose, kappa 4 | 1.02, 1.88 | 1.84, 2.75 |
| potency varied 0.1 to 10, kappa 1 | 1.04, 1.85 | 2.02, 3.06 |
| potency varied 0.1 to 10, kappa 4 | 1.06, 2.35 | 1.82, 3.00 |
| one symptom dropped, kappa 4 | 1.29, 1.77 | 2.10, 2.73 |
| one foreign symptom added, kappa 4 | 1.11, 2.11 | 2.04, 3.02 |
| upstream relievers, kappa 4 | 1.08, 2.03 | 2.01, 2.90 |

With potency varied, `mean_link` fails in the `planted` arm itself, the ceiling: 1.77 and 1.86 at a factor of 0.1 to
10, 2.41 and 2.41 at 0.01 to 100, where `joint` gives 1.04 and 1.04, then 1.26 and 1.24, and the planted truth 1.05
and 1.04, then 1.40 and 1.32.

**Why, and what the worlds contribute to it.** Two reasons, both to do with what the derivation lacks.

1. *Tolerance.* Under `mean_link` a neighbouring class's reliever overtakes as soon as its drive is 1.5 times the own
   reliever's; under `joint`, 18 times. Fitted drives are off by more than 1.5 routinely (section 1.5 (d)), and real
   potencies differ by more.
2. *`joint` stands in for the patient state the derivation leaves out.* In the planted truth, a class-k patient has
   module k active and every other module at rest. A reliever of a neighbouring module then truly does little for
   this patient, because its module is not what is producing the symptoms: it lowers a shared symptom by about
   0.9 x (0.05 - 0.003) = 0.04, against 0.9 x 0.45 = 0.41 for the own reliever, about a tenth per shared symptom and
   about 7% over a construct that shares two of three. `joint`'s 5.5% is close to that; `mean_link`'s 67% is not.
   But `joint` gets there for a different reason: it is, up to the leak term, the likelihood of the presentation
   given that module k alone is on, which is what an inference of "which module is on in someone presenting C" would
   use. It is a rough form of the inverse step of 9.131 (c), folded into the weight.

   Inference: `joint` is right in these worlds because every class is one module that induces the whole construct,
   which is exactly the case its formula assumes. Where that fails it can be wrong in ways the worlds cannot show: a
   presentation that two modules produce together (each gets a weight near the leak's, and a third module that
   happens to cover more symptoms takes the weight); a construct defined as "any five of nine" (a module inducing
   five is punished for the four it does not); long constructs with weak links (the weight collapses onto whichever
   module has one more link, so one wrong link moves the whole relief). None of these was run.

**Where the choice does not matter.** For a construct of one symptom, `joint` is L x (1 - leak) and `mean_link` is L:
the same up to a constant per symptom, so every ranking of compounds within a symptom is identical. Test 3 of 9.162
compares relief per symptom item, so it is untouched by this choice. The choice matters for multi-symptom constructs:
tests 1 and 2.

**Physiology.** Neither weighting is a physiological quantity. The physiological object is which modules are active
in the patient, which the derivation does not model ("half active" for all). `joint` approximates it under a
one-module-per-presentation assumption; `mean_link` assumes nothing and pays for it with the tolerance problem.

### 3.2 The opposition unit: `activation_fall` or `logit`

**What each one says.** Given the compound's drive on a module's logit: `logit` takes minus the drive, unbounded;
`activation_fall` takes the fall of the activation of a module that starts half active, which is the same to first
order (a quarter of it) and saturates at one half: a module cannot be turned more than off.

**What the page can say: nothing.** At the matched dose the planted drive is -2.9 and the fitted ones mostly between
-0.1 and -4, where the two are nearly proportional. Mean own rank, `grown`: 1.93 against 1.96, then 1.84 against
1.85; `true_modules` 1.00 against 1.00, then 1.02 against 1.04. At a tenth of the dose the ranks are identical to two
decimals in every arm.

**What other doses say** (`planted` arm, `joint`; each cell kappa 1, kappa 4):

| dose | truth's own rank | `activation_fall` own rank | `activation_fall` Spearman with truth | `logit` own rank | `logit` Spearman with truth |
|---|---|---|---|---|---|
| matched | 1.00, 1.00 | 1.00, 1.00 | 0.90, 0.92 | 1.00, 1.00 | 0.91, 0.93 |
| every dose x 10 | 1.09, 1.09 | 1.05, 1.00 | 0.86, 0.90 | 1.00, 1.00 | 0.82, 0.84 |
| every dose x 100 | 1.38, 1.38 | 1.15, 1.14 | 0.82, 0.88 | 1.00, 1.00 | 0.73, 0.73 |
| unit size 1 (a training source's) | 1.66, 1.88 | 1.20, 1.36 | 0.84, 0.82 | 1.00, 1.10 | 0.71, 0.65 |
| matched x a random factor 0.1 to 10 | 1.05, 1.04 | 1.04, 1.04 | 0.83, 0.91 | 1.10, 1.16 | 0.81, 0.87 |
| matched x a random factor 0.01 to 100 | 1.40, 1.32 | 1.26, 1.24 | 0.81, 0.86 | 1.48, 1.64 | 0.75, 0.76 |

Two patterns. When every compound is strong, `logit` keeps the own reliever first (1.00) where the truth no longer
does (1.38 to 1.88): once a module is shut, more drive on it buys nothing in the truth and keeps buying under `logit`.
`activation_fall` follows the truth more closely there (Spearman 0.82 to 0.88 against 0.65 to 0.73). When potency
varies between compounds, `logit` lets the strongest compound win classes it merely touches (own rank 1.48 and 1.64
against 1.26 and 1.24). With `mean_link` the `logit` unit degrades much further (Spearman 0.40 to 0.56 at the large
doses). In the `grown` arm the two units differ little at any dose (for example unit size: 1.99 against 1.91, then
1.48 against 1.55), the grown arm's errors being of another kind.

**A caution about that comparison.** The planted truth is itself "a half-active module under a sigmoid", the very
assumption `activation_fall` makes. So agreement with the truth favours `activation_fall` by construction. What the
unit really encodes is an assumption about the patient's starting state: the fall from a baseline activation a is
a - sigmoid(logit(a) + drive); `activation_fall` fixes a = 1/2, the most responsive point; `logit` is the small-drive
limit at any baseline. A module deep in its active range (a = 0.99) loses only 0.16 to a drive of -3, where the
half-active one loses 0.45.

**Physiology.** A bounded effect is nearer physiology than an unbounded linear one; the half-active baseline is a
convention, not a measurement. **On the real graph** the drives will span orders of magnitude (unit-size sources on
members gave planted own drives from -21 to -128,000 logits here), and the fitted scale of the drive is loose even
with the true modules (1.5 (d)). `logit` passes both straight into the ranking; `activation_fall` caps them, at the
cost that all strongly driven modules tie at one half, so among strong compounds the ranking is decided by which
modules they reach and how those are weighted, not by how hard.

### 3.3 The reliever dose

This is a choice about the test, not about the method: on the real graph a compound's field comes from its targets
and strengths, and nothing is calibrated.

| option | what it is | what it changes |
|---|---|---|
| matched (as run) | each reliever at the dose that moves its own planted module by -2.944 logits, found on the planted truth | removes potency from the test; "own first" is the truth by construction; both opposition units and, in the `planted` arm, both weightings look alike; doses are 100 to 700,000 times smaller than a training source |
| one fixed size (1.0) | every reliever at a training source's size | planted own drives run from -21 to -128,000; the truth itself no longer puts the own reliever first (1.66, 1.88), so the own rank stops being the right statistic and agreement with the planted truth has to be reported instead; this is the setting of build step 4, where the planted arm gave 1.75 on one world |
| matched x a random factor | potency varied around the matched dose | at 0.1 to 10 the truth is still own-first (1.05, 1.04), so the page's statistic stays valid, and the readings separate: `planted` arm 1.04 (`joint`/`activation_fall`), 1.10 and 1.16 (`joint`/`logit`), 1.77 and 1.86 (`mean_link`/`activation_fall`), 2.42 and 2.58 (`mean_link`/`logit`); `grown` 2.02 and 1.82 under the primary reading |

The matched dose is defensible as a picture of compounds each given at the dose that works (a marketed treatment is
titrated to effect), and it isolates the question "can the method tell *which* class a compound is for" from "which
compound is strongest". Its costs are that it is set with knowledge no real compound comes with, that it hides the
difference between the readings, and that it was adopted after the fixed dose failed in the planted model (build
log, step 4 to 5), so the page shows the world after it was adjusted until the truth ranked first. That adjustment is
legitimate design, and should be said beside the result.

### 3.4 Is a run with the options varied needed before the owner chooses?

- **Opposition unit and dose: the variation has now been run, in probe form** (this pass, 20 worlds, seven dose
  settings, all four readings). It is enough to choose on. It is not on the registered page; if the owner wants the
  choice to rest on the page, the script needs a potency-varied reliever set and the agreement-with-truth measure
  added (engineering), and its dose calibration fixed first (section 4, fault 1).
- **Construct weighting: not yet.** Every world run so far, the page's and this pass's, has one module per class, the
  case `joint` is built for. Varying the options further on these worlds will keep giving the same answer. What is
  missing is a world that could favour `mean_link`: classes produced by two modules, and constructs that are not one
  module's whole symptom set. That is a new planted truth (a patient with two active modules), not a new option.
  Until it is run, `joint`'s lead is established only where it could not lose.

## 4. Faults, and what cannot be read as labelled

**No fault found changes a number on the page.** The probe recomputes every own rank of the page from the worlds'
seeds through its own call path and agrees with all 260 lists; the relief formula in
`mechanistic_pathway_learning/models/derived_relief.py` was checked against the hand cases of its tests and against
the planted weights worked out in section 3.1; the rank, the exact null and the pooled null of the script were read
line by line and are as described. Nothing was fixed by this pass. What follows are a fault that stops the script on
other seeds, and labels on the page that do not say what was built.

1. **The dose calibration refuses patterns for which a valid dose exists, and the script then stops.**
   `experiments/run_planted_treatment_differentiation.py`, `calibrated_dose`, lines 243 to 255: the docstring (line
   246) says "the value falls from 0 as t grows", and the guard (lines 249 to 250) raises when the planted value at
   the largest dose (1e6) is still above the target. The value is not monotone in the dose. At seed 5, kappa 1, module
   0's pattern falls to -0.895 at dose 1 and then rises to +1.65 at dose 1e6, crossing the target of -0.151 twice,
   near doses 0.005 and 100 (`refused_pattern.txt`); 12 of 26 half-decade steps rise. Cause (inference from the
   construction): the scaled response is logarithmic, so at a large dose the seven members that are not sources,
   reached through edges of either sign, weigh as much in the module's mean as the three reversed sources. Effect:
   `one_module_relievers` (line 258) raises at seed 5, kappa 1, and `every_module_relievers` (line 271) at seed 8,
   kappa 4 (the probe redrew 1 of 8 and 1 of 64 patterns there), and one raised world ends the whole run, so
   `--seeds` cannot include 5 or 8. Seeds 0 to 4 are untouched: the probe finds every reliever's planted drive on its
   own module within 5e-15 of beta in all 20 worlds. The same non-monotonicity is also a small fact about the worlds
   worth knowing: a compound that opposes three members can, at a high enough dose, *raise* the module.
2. **The negative control's relievers do not oppose every module equally.** Script docstring lines 39 to 42,
   `every_module_relievers` docstring line 274 ("so every reliever opposes every module equally"), the entry in
   `CHOICES`, and through it the page. Each module's three sources are dosed to give that module -2.944 *alone*; the
   eight sets are then added, and their fields reach each other's modules. Measured planted drive of a control
   reliever on a module (`probe_tables.txt` section 3): at kappa 1 from -9.1 to -1.3; at kappa 4 from -5.35 to +3.19,
   so some control relievers raise a module; the spread across the eight modules within a reliever averages 0.41 and
   0.37 logits. The null is not harmed, because what makes it valid is that reliever d has no tie to class d, and
   that holds. But the page's "in which no differentiation exists" (line 599) holds only by class index; and, as
   section 1.3 says, such a control cannot fail for any derivation.
3. **Row 9.162 describes test 1 as "whether the method recovers classes that differentiate it"; the built test hands
   the classes in.** Not a fault of the script, whose page says "the constructs are the planted symptom sets, not
   sets the method finds". It is a gap between the row's sentence and the page that a reader of the row would not
   expect. Section 1.6.
4. **The p values at the floor.** "Pooled p 5e-05" is 1 / 20,001, the smallest value 20,000 draws can give, and
   "exact p 2.5e-05" is 1 / 40,320, the smallest eight classes can give. They say "as extreme as this design can
   show", not a measured tail. And the page's "(sd over worlds)" is the population standard deviation of five worlds
   (`mean_and_spread`, `experiments/run_planted_head_checks.py` line 652, `np.std` with no correction), about 11%
   below the sample one.
5. **The build log's history of the choice is not on the page.** The page's "Choices the session made" lists the
   matched dose and the primary reading but not that the readings were compared on seeds 0 to 2 at kappa 4 before
   the primary one was named, nor that the dose was matched after the fixed dose gave the planted model 1.75
   (`docs/drafts/planted_treatment_differentiation_build.progress.md`, steps 4 and 5). Section 1.5 (a) finds no
   effect of the first; section 3.3 gives what the second hides.

## 5. Recommendations (the choices are the owner's)

1. **Construct weighting: `joint` as the working choice, not yet a ruling.** It wins everywhere it was tried, for two
   reasons that will also hold on the real graph in part (tolerance to mis-scaled drives) and in part only if a
   presentation comes from one module (its stand-in for the patient's state). Before it is ruled, one run on a world
   that could favour `mean_link`: classes made by two modules, and constructs that are not one module's whole symptom
   set. Record with the choice that `joint` is a substitute for the unbuilt inverse step of 9.131 (c), and that for
   single-symptom constructs (test 3) the two weightings rank identically.
2. **Opposition unit: `activation_fall`, with `logit` kept as a reported second reading.** It is the bounded, more
   physiological form, it follows the planted truth more closely once doses are large or unequal, and it caps the
   loosely fitted drive scale. Record with it that the half-active starting point is a convention, and that the
   planted truth shares that convention, so the worlds cannot test it.
3. **Reliever dose: keep the matched dose as the primary arm and add a potency-varied arm** (the matched dose times a
   random factor of 0.1 to 10, where the truth is still own-first). Report agreement with the planted truth (the
   Spearman correlation, or whether the top compound is the truth's) beside the own rank, because at unequal doses
   "own first" is not always the truth.
4. **Before any of the three is ruled on the strength of the page, the page should say what its rows establish**:
   targeting is shown by the positive set alone; direction only by the pair of relievers and reversed-sign
   compounds; the control guards the statistic; a module-free reading does as well as the grown arm. Adding the
   reversed-sign set, the sign-blind derivation and the module-free reading to the script would put these on the page
   (engineering).
5. **Fix fault 1 before the script is rerun** (redraw a refused pattern, or search for the first crossing), so that
   other seeds can be run; correct the control's description (fault 2).
6. **What test 1 should be said to show in the exam**: that if relief works by opposing what induces, a model fitted
   to `induces` alone carries what is needed to tell which class a compound is for, in synthetic worlds built on that
   premise, with given classes. It does not show that relief works that way, that the method finds the classes, or
   that the modules are what makes it work; tests 2 and 3 and the patient data of 9.131 carry those.

