# What the 9.158 growth wiring waits on, 26 December 2026

Status: a question sheet for the owner, compiled from the mapping of 26 December 2026 (five readers over the code,
a design and a refutation pass that overturned 13 of its 35 claims). Nothing here is a finding about physiology or a
reading of a source. Each question names the ruling that leaves it open and says what is blocked behind it, so the
order below is by how much each answer unblocks, not by how hard it is.

## What is already built, so that these questions are the whole of what is left

Landed on 26 December 2026: 9.158 (15)'s removal of the relieves links and leaks from the head (`975c67a5`, which the
registration had recorded as fact since 17 December while the code still carried both relations);
`neighbour_lists_from_edges` (`c7a71a0f`), without which growth could not be called on this project's graph at all,
since the dense adjacency it wanted is 18.2 GB against 15 GB of memory; the registered minimum reach bound to the
growth copy of its value (`ef25dc7b`); and the Bhattacharyya distance and noisy-OR symptom probability the
determinability floor reads (`98161ff6`).

## 1. How is a module matched to the previous epoch's? (blocks the most)

9.158 lists the matching under "Proposed and not ruled". 9.159 (11) carries a module's sign by agreeing with "the
centroid of the module it is matched to from the epoch before" and then says the ruling "rests on the matching
across epochs, which is proposed under 9.158 and not ruled".

**What it blocks: the head reading grown modules at all, and so growth as 9.158 intends it rather than as an
observer.** The matching is not only the sign. It also decides which per-module parameter slot a grown module takes,
and `experiments/run_main_model.py` builds the optimiser once over fixed parameter objects grouped by `id()`, so
without the rule there is no design that keeps Adam's moments across an epoch. The answer also has to say what
happens to a slot whose module nothing matches, and to a grown module matched to nothing. The only matching built
anywhere (`run_planted_head_checks_rerun.py:1352`) is explicitly not one-to-one.

## 2. What is m, the weight of 9.158 (1)'s moving average over the per-epoch profiles?

9.158's status cell and `configs/decision_status.json` both class the row as waiting on you for it.

**One number settles two things:** (21) ties its stable window X to m ("X is the smoothing span, about 1/(1 - m)
epochs, so that choosing m sets it"), so answering m also fixes the window the stopping rule uses.

## 3. What margin does 9.158 (21)'s settling test take?

How far above the null of the random-connected-group control, taken twice, the agreement between consecutive epochs'
module sets must stand before training may stop. The row records the null's 95th percentile as the thread's reply
and not as your card.

**The code half is built, 27 December 2026**, so only the ruling is left: `evaluation/module_set_agreement.py` holds a pair-counting index that reduces to the adjusted Rand index on partitions and takes overlapping modules, and a best-match alternative, and the null of the control taken twice is measured on the v0.5 graph in `docs/records/2026-12/settling_null_on_v05_2026-12-27.md`. Its 95th percentile runs from 0.0007 to 0.0411 across module shapes, so the margin the row proposes would stop training as soon as consecutive epochs agreed above about 0.04, which is a low bar; the margin and the choice between the two measures are both still yours.

## 4. What is a profile column when the response has channels?

9.158 (20) names the settled response before the channel expansion and before the output gate, which the encoder
returns as `[B, N, C]`, C being 4 by default. 9.158 (5) rules what a column IS ("weighted columns and all symptoms.
rest does not count"), and (3) rules the channel reduction for the REACH mask ("its largest absolute propagated
response"). What is not stated is the channel reduction of the profile VALUE.

**Why it matters numerically:** (10)'s floor is 1 - N^(-2/n) and reads n directly, so the reduction changes which
candidates join.

## 5. What counts as a "no" label for 9.160 (4)?

The evidenced negatives alone (`data.evidenced_negative`), or every counted non-positive under the label mask.

**Measured on the v0.5 release on 27 December 2026**, so the "differ by orders" below is now a number. The grid is
2,805 perturbations x 42 symptoms, 117,810 cells. Of those, **9,741 pairs carry any evidence row at all** (9,678
with an induces row, 156 with a relieves row, 9,834 rows in all), and **108,069 cells carry none** - 91.73 percent
of the grid is silent. Negative evidence is far rarer still: **176 pairs** carry a negative report count above zero,
191 negative reports between them. So the two readings stand at about 176 against up to 108,069, a ratio near 614,
and the second is an upper bound because the label mask may set aside some silent cells rather than counting them.
Whichever way it is ruled, P moves with it by nearly three orders.

## 6. The gate reconciliation row 9.160 says is owed

9.158 (16) rules each link is "a hard-concrete gate whose value is the link probability itself", and 9.160's status
cell records "ruled 25 December 2026: a link is a gate times a strength". Neither is built, and the row itself says a
reconciliation between them is owed.

**What it blocks:** the open and closed legs of (17)'s three-state readout, since `link_state` takes
`link_is_open_in_the_fit` as a fact and the head's link is a plain sigmoid that is never 0 or 1. The
not-determinable leg does not wait on this.

## 7. What is R of 9.161 (g) measured against for profiles that come from propagation?

Row 9.161's caveat of 25 December says that until the reference is settled, "no rule keyed to R can be relied on
there, the removal and the 1.25 confirmed here included". The committed World 2 run records R_0 = 0.0039 against the
Beta reference, i.e. the correction is a no-op on the propagation family while adding its cost. 9.161 Q6 and Q9 make
the reference a design step owed before the folds are drawn.

## 8. Does the support space take a registered rule id, and so does the growth commit carry an `Amends:` trailer?

9.119 asked for "an `Amends:` trailer, a new registered rule naming the support space, a dated amendment of
preregistration 5.3" when the support parameterisation changed. 9.158, which replaced it, names no rule, and none of
the rules in `configs/registered_rules.json` names the module count or the growth rules, so as things stand there is
no rule id for a trailer to name.

## 9. Does 9.158 (21)'s kept model override the registered refit?

(21) rules the kept model is the best validation epoch inside the stable window. The tested model carries
`--refit-on-validation`, and the refit rebuilds encoder and head and trains for `best_epoch + 1` epochs, so under
per-epoch growth its modules would be its own last epoch's. Nothing states which reading wins.

## Corrected 27 December 2026

The section below said every number about growth on this graph is unmeasurable in this container. That was too
strong. The reach counts and the candidate set need the graph and the perturbation seeds alone, and were measured on
the v0.5 release graph that day: `docs/records/2026-12/growth_candidates_on_v05_2026-12-27.md`. It settles the
closure-against-hops reading by measurement (the two candidate sets differ by 0.45 percent), shows 9.150's threshold
removing only 2.95 percent of the nodes any perturbation reaches, and puts numbers on question 4 above: at the
measured N of 38,900 the floor moves the similarity bar from 0.63 to 0.34 between one column per symptom and the
encoder's four channels. What still needs a fitted run is only what needs response profiles.

## What no ruling can supply

Every number about growth on this project's own graph - the candidate count after the reach rule, the number of
modules, their sizes, R_0, the churn between epochs and the parameter count that follows - is a measurement that has
not been run, and no registered configuration can run in this container: `data/processed` does not exist here, so
there is no graph build, no label selection and no fitted run. The v0.5 release is here, which is what the
`neighbour_lists_from_edges` measurement above was taken on.
