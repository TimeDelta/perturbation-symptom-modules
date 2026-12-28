# The five growth-wiring questions, to answer in one pass (27 December 2026)

Compiled for the owner from the files, so that the last open questions of decision 9.158's growth wiring can be
answered together. It replaces the open half of `docs/drafts/growth_wiring_questions_2026-12-26.md`: of that sheet's
nine, four are now closed or quantified and are listed at the end, and the five below are what is left.

Each question gives what is already ruled, the one thing to decide, and the options **as the files present them**.
Where a file states no consequence for an option, this says so rather than supplying one, and where a direction is a
session's rather than a ruling it is marked. Nothing here appraises a source or interprets a measurement into a
recommendation.

Two corrections to the 26 December sheet are in section 6.

---

## 1. How is a module matched to the previous epoch's? (blocks the most)

**Ruled already.** The modules grow from seeds each epoch, may overlap, may be one node, and "their number is not
fixed" (9.158 (9), 30 November 2026, the owner answering "wait, you aren't fixing the number of modules in advance,
are you?"). A module's sign is carried forward by agreeing with "the centroid of the module it is matched to from
the epoch before" (9.159 (11), 2 December 2026) — which is why that ruling says in its own text that it "rests on the
matching across epochs, which is proposed under 9.158 and not ruled". The per-module quantities a match would carry
are themselves ruled: a scale and a bias (14), two query numbers with the first key fixed (18), the links to each
symptom (16), and three more numbers if 9.159 (12)'s contrast form is taken.

**Note on its status.** 9.158's status cell and `configs/decision_status.json` name only m and (21)'s margin as
waiting on the owner. The matching is carried in the row as **proposed**, not as a card put to them, so it may never
have reached them as a question. That is why it heads this sheet.

**What must be decided.** Six linked things, which one ruling has to settle:

1. **Whether modules are matched at all.** The record of 29 November sets out three routes: (a) make every per-module
   quantity a function of the group's content — stated consequence, in the same sentence: "the module-to-symptom
   logits cannot be, without a redesign"; (b) evolve the grouping instead of recomputing it, warm-started, with a
   bound on how many nodes may change per epoch; (c) re-form and match — stated consequence: "no training-time
   precedent found", which the record's section 7 restates as not found after its searches, "not as absent". Only (c)
   is the matching 9.158's proposal and 9.159 (11) assume.
2. **What the matching is computed on.** 9.158 says "matching on overlap"; the 29 November record says "the old one
   it overlaps most"; the only built matching uses the Jaccard index. No file fixes the statistic or the tie rule
   (the built one takes the first on a tie).
3. **Whether it is one-to-one.** The built matching is an independent argmax per module and its own docstring calls
   it "a plain matching, not one-to-one": two modules may claim the same previous one, and some previous modules are
   claimed by none. A one-to-one assignment is named in the record for Stephens' relabelling and in the
   preregistration for the nosology reading, but is not proposed for the epoch matching.
4. **What a match carries** — all of the ruled per-module quantities above, or only some. No file says.
5. **The orphan cases.** For a grown module matched to nothing the record proposes "a group with no match starts at
   the initial link logit, not an inherited one" (in the code, logit −3.0). For a parameter slot whose module nothing
   matches, **no file states anything**: whether the slot is held idle, re-initialised, or ceases to exist. The same
   record proposes resetting Adam's moments for any parameter whose module changed, which is a third thing to rule.
6. **Whether there is a fixed set of slots, and how many.** (9) rules the count is not fixed, while the head's
   per-module tensors have a fixed first dimension K from `--num-modules` (default 8), and 9.160 (19)'s link price
   reads K as `ln(K S)`. So: is growth capped to K slots; what happens in an epoch that grows more; and may K vary by
   epoch — which, if it does, changes a registered price's argument and the shape of every saved state.

**What it blocks, checked in the code.** `models/module_growth.py` says in its own docstring that the matching "is
elsewhere", and it is nowhere in the package: `best_jaccard_match` and `carried_signs` exist only in
`experiments/run_planted_head_checks_rerun.py`. Worse than losing Adam's moments: `run_main_model.py` builds AdamW
once at line 2810, before the epoch loop at 2995, over parameter objects de-duplicated by `id()`, and there is no
`add_param_group` call anywhere — a parameter created mid-run is in neither `optimizer.state` nor `param_groups`, so
it would **receive no step at all**. The slot question and the matching are therefore one question.

**New since the 26 December sheet.** Decision 9.191, ruled 27 December 2026, removes most of the physiology graph's
learnable parameters with the edge gates excepted, which narrows the churn the matching must cope with.

---

## 2. What is m, the weight of 9.158 (1)'s moving average?

**Ruled already.** The average is over the per-epoch node response profiles: the settled response before the channel
expansion and before the output gate (20), over training rows only (4), in the weighted columns (5).

**What must be decided.** One number, or a rule that produces it. By the row's convention m multiplies the earlier
running average and (1 − m) the new epoch's profiles.

**One number settles two things.** (21) ties the stable window to it — "X is the smoothing span, about 1/(1 − m)
epochs, so that choosing m sets it". The arithmetic, which is arithmetic and not a recommendation:

| m | stable window X |
|---|---|
| 0.50 | about 2 epochs |
| 0.60 | about 2.5 |
| 2/3 | about 3 |
| 0.75 | about 4 |
| 0.80 | about 5 |
| 0.90 | about 10 |

**Options.** None. The question sheet of 25 December records under "Already proposed" the single word "nothing", and
no file carries a candidate value. Any number offered here would be a session's invention, so none is offered.

**What it blocks.** The per-epoch profile pipeline cannot be written: growth consumes profiles and does not smooth
them by design, and `run_main_model.py` has neither the growth call nor any profile history. The stopping rule
cannot run or be registered either, although its measure and null landed on 27 December.

---

## 3. The gate reconciliation that 9.160 says is owed

**Ruled already, and in conflict.** 9.158 (16) rules each link is "a hard-concrete gate whose value is the link
probability itself". 9.160's status cell records, ruled 25 December 2026, that "a link is a gate times a strength" —
the owner's own card offered "(a) Gate times a strength" against "(b) Gate alone, 0 or 1" and they chose (a) at
05:06:48. The check record adds that (16)'s sentence "is left as it reads until the reconciliation is made".

**What the head does today**, at `models/noisy_or_pathway_module_model.py`: one parameter per link,
`module_symptom_link_logit` at line 234, and `link_probability` at lines 280–281 is a plain `torch.sigmoid` of it —
no gate, no strength, no second parameter. Neither ruled form is built.

**What must be decided.** Two layers:

- **(a) Which row's wording gives way**, and whether a registration change rides with it: amend 9.158 (16), or record
  the gate-times-strength form in 9.158 as a later ruling. No file offers options here. The 9.158 amendment is owed
  before the lockbox draw either way.
- **(b) Four things the forward form needs that no row sets** (from
  `docs/records/2026-12/link_form_what_is_owed_2026-12-26.md`): whether the gate keeps its point masses now that it
  is no longer the probability; the strength's range and transform — the record names "logit, log, squashing" without
  choosing, and notes that the noisy-OR needs the product in [0, 1], "which bounds the strength above by 1 if the
  gate is in [0, 1], but that is an inference from the head's arithmetic, not a ruling"; the starting values, where
  the only ones any file carries are logit −3 for the link and, as the rerun's arm rather than a ruling, a strength
  logit of 2.0; and how the description-length price reads the new form.

**What it blocks.** The open and closed legs of (17)'s three-state readout: `link_state` takes
`link_is_open_in_the_fit` as a fact, and a plain sigmoid is never exactly 0 or 1. The not-determinable leg does not
wait on this. Also worth seeing: `description_length_penalty` at line 314 charges **every** link rather than the open
ones.

---

## 4. What is R of 9.161 (g) measured against, for profiles that come from propagation?

**Ruled already.** Row 9.161's caveat of 25 December suspends reliance on every rule keyed to R for this family —
"the removal and the 1.25 confirmed here included" — until the reference is settled.

**What must be decided.** Four things, of which only the third is a wording the owner can simply accept or reject:

1. **The reference.** The only one built is the Beta(1/2, (n − 1)/2) median of independent Gaussian entries. No file
   names a candidate replacement.
2. **Which representation R is read on.** The measurements differ by orders between two quantities: R_0 is 0.00001 to
   0.022 on the propagated response, and 0.014 to 0.78 on the scaled response the head reads. No file says which the
   reference should be calibrated on.
3. **How (5)'s weights and the column count enter R.** The direction named with Q9 is marked the session's, not a
   ruling: "R computed on the weighted profiles, the column count taken as the effective number of independent
   columns rather than the raw count". This is the one item here that is a yes or no.
4. **The threshold.** 1.25 is kept as a named limit to be revisited once R is measured on this project's own
   profiles; whether it survives a changed reference is unstated.

**Options as the files give them.** Keep the built reference — stated consequence: on the propagation family the rule
never fires. Or a reference from the profiles themselves by permuting each node's entries across columns — stated
consequence: tried in the 5 December probe and **recorded as not working**, unrelated nodes giving R 0.19 to 0.51
instead of about 1. The test any replacement must pass, as the reading states it: until R "reads about 1 on unrelated
nodes of a propagation world and rises under planted copies and planted shared factors, no version of the correction
can be said to work".

**What it blocks.** The fold draw: this is one of six entries under "Before the folds are drawn", with amendment item
52 (8) naming 9.161 among them.

---

## 5. Does 9.158 (21)'s kept model override the registered refit?

**Ruled already.** (21) rules the kept model is the best validation epoch inside the stable window, with the earlier
unsettled best reported beside it.

**The conflict, in the code.** `--refit-on-validation` rebuilds encoder and head and trains for
`state["best_epoch"] + 1` epochs (`run_main_model.py:3131`), where `best_epoch` is set at line 3061 on **any**
validation improvement with no stable-window condition attached. So (21)'s kept epoch is a different index whenever
the overall best falls earlier — the very case (12) named. The refit also cannot satisfy (21)'s settling test as
written: its validation rows join the fit (line 3114), it records only training losses per epoch (line 3170), and it
computes no agreement between epochs; the phrase "stable window" appears nowhere in the code, only in the documents.

**What must be decided.** Which of the two models a fold reports. Inside it: whether the refit still runs; if so what
epoch count it takes; whether the refit must itself settle; and what is reported beside the kept model, since the
code's second artefact is `test_predictions_early_stopped.npy` rather than the pair (21) describes.

**Options.** Two, and the 26 December sheet names no third. **(i)** The registered refit governs: the scored model is
the fresh one trained on training and validation rows. **(ii)** (21)'s kept model governs: the scored model is the
early-stopping run's state at the best validation epoch inside the stable window, with the earlier unsettled best
beside it — stated consequence, from (12) and (21), that the rule exists so a run is not stopped on an epoch whose
modules were still moving. No file states a consequence for any middle reading, so none is offered.

**What it blocks.** The refit block at lines 3104–3180, the kept-state restore at 3090–3093, which array is scored at
line 3199 — the answer decides that silently — and the epoch count at 3131.

---

## 6. Two corrections to the sheet of 26 December

- **The R_0 figure was one world's, not the run's.** That sheet says "The committed World 2 run records R_0 =
  0.0039". 0.0039 is the first World 2 world in `docs/generated/planted_growth_check.json`, at kappa 1. Across all 18
  committed World 2 worlds R_0 runs 1.08e-05 to 0.0217, mean 0.00486, median 0.00152 — which is the 0.00001-to-0.022
  range that row 9.161 and the reading both state. The committed page prints the column rounded to two places.
- **Question 1's context has narrowed.** Decision 9.191 of 27 December removes most of the graph's learnable
  parameters, edge gates excepted, which the 26 December sheet predates.

## 7. The four questions of that sheet now closed or quantified

- **Its question 3, the settling measure and margin.** The measure is built
  (`evaluation/module_set_agreement.py`, 27 December) and its null measured on the v0.5 graph: the 95th percentile
  runs 0.0007 to 0.0411 across module shapes, so the margin the row proposed would stop training as soon as
  consecutive epochs agreed above about 0.04. Only the margin is left, and it belongs with question 2 above since
  both set the same stopping rule.
- **Its question 4, the profile column with channels.** Quantified: at the measured candidate count of 38,900 the
  floor puts the similarity bar at 0.629 for one column per symptom and 0.344 for the encoder's four channels.
- **Its question 5, what counts as a "no" label.** Counted on v0.5: about 176 pairs carry negative evidence against
  up to 108,069 silent cells, a ratio near 614.
- **Its question 8, the registered rule id and the `Amends:` trailer.** Resolved from the files: no rule id is owed
  and a growth commit carries no trailer, because 9.158 (9) leaves the module count unfixed and so the quantity 9.119
  wanted registered no longer exists.

---

## 8. Added 28 December 2026: decision 9.137, which is not one of the five but answers with them

**Why it is here.** The sheet above was compiled from decision 9.158's own wiring, and 9.137 sits in
a row of its own, so it was left out. It belongs beside these five: it asks whether a grown module
must contain a boundary node, which is a condition on what growth returns, and question 1's matching
has to cope with modules that come and go as that condition takes effect.

**Ruled already.** The requirement is kept whether or not the seed requirement is dropped (the
owner, 19 November 2026: "P1. Yes. Separate decision is good"), and a seed is the node a perturbation
enters at (20 November 2026: "1. yes"). Nothing enforces either today: the preregistration says there
is no registered seed-to-sink requirement, and the growth code has none. The requirement's name was
ruled on 28 December 2026 ("Boundary node is good"), replacing the "sink" of the rulings above, which
already named two other things in the repository; those rulings are quoted here as they were made.

**What must be decided**, as row 9.137 carries it: what a boundary node is and how strict "contain"
is. The owner's recorded leaning is that they are sourced and curated, that a node already in another
module still counts, and that "contain" is strict.

**Options as the files give them.** None in the repository. A report of 27 December 2026 proposed
defining it by the relation types that cross the plasma membrane, and proposed reporting the
requirement beside the results rather than enforcing it; both are recorded in row 9.137 as proposed
and not ruled, and that report could not confirm its own model and has two statements found wrong, so
nothing from it is offered here as an option.

**What it blocks.** Nothing in the code today. Under a strict reading it changes which modules exist,
which puts it before the folds are drawn
(`docs/records/2026-12/before_the_draw_chain_2026-12-28.md`, section 6).
