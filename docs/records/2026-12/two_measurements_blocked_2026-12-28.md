# Why 9.170's scaled supports and 9.160 (18)'s crowding were not measured on 28 December 2026

Class: record. Recorded 28 December 2026. Append only.

What this is: the check behind a report that two measurements asked for on the rebuilt v5 graph cannot be taken
yet. Both were put to this session as needing nothing from the owner. Each needs something from the owner, and
they need different things. Nothing here is a physiological claim, no source was read for it, and no measurement
was taken: every statement is a reading of the repository at `46b43cca`, the state of `main` when it was checked.

## 1. The machine is not the obstacle

The two were described as needing the model environment, which the thread that asked for them lacked. This
container has it: torch 2.16.0+cu132, and the released v0.5 graph, whose `MANIFEST.json` notes read "v5 rebuild of
14 December 2026. graph_full is the v5 compound graph (graph_full_neuronal_split_binders_drugs_v5)", created
15 December 2026 at commit `80274838`. That graph carries 49,652 nodes (13,686 reaction, 12,819 gene, 12,718
protein, 8,490 metabolite, 1,678 protein_entity, 259 compound) and its evidence tables carry 9,834 observations
over 2,805 distinct perturbations. There is no `data/processed` on this machine, so the rebuilt graph is reached
through the release and not through a build directory; no rebuild postdates 15 December 2026 in the git log.

So both measurements are runnable here the moment what they range over is settled. What follows is not an
environment report.

## 2. 9.170's scaled supports: the parameter set it ranges over is undetermined

Criterion (1) of 9.170 admits a parameter of the physiology graph as a candidate "only when a source bounds it",
and criterion (2) measures each candidate's scaled support. Decision **9.191**, ruled by the owner on 27 December
2026, removes most of the physiology graph's learnable parameters by rule. Row 9.191 at `main` is unstruck and its
status cell reads "ruled 27 December 2026 (the owner), not built, not registered", and the ruling itself is
explicitly partial: the owner narrowed it three times ("I meant except for the gates", "I mean learnable ones",
"And I said MOST not ALL") and then ruled it "with the 'not all' part yet to be clarified".

So the exception list is open, and the exception list is what fixes the candidate set. The record behind 9.191,
`docs/records/2026-12/learnable_graph_parameters_2026-12-27.md` section 4, already says so of this very
measurement: "Which parts of 9.170 survive depends on the exception list: with few candidates left, its threshold
X, **its scaled-support measurement on the v5 graph**, its subset search and the exception to amendment item 52 (3)
that its input-side leak needs may all fall away. The reconciliation is owed and is not made here."

A measurement taken now would rank the supports of parameters that may not be learnable at all once the list is
settled, and would be read later as evidence about a candidate set it never covered. What it needs from the owner
is the exception list of 9.191, or a ruling that the measurement runs over the pre-9.191 set regardless.

## 3. 9.160 (18)'s crowding: what counts as a candidate module is open in the row itself

Item (18) asks how many candidate modules share a symptom and how often they are active together across the
training perturbations, "measured on the current graph once it is rebuilt". The row then states the obstacle in
its own words: "Which links a module has is not known before training, so what counts as a candidate module for
the measurement is open."

That clause is not settled by what follows it. The "Ruled 4 December 2026" sentence after it carries (19) and
(20), as the row's own status cell records ("(19) and (20) on 4 December 2026"), and that same status cell still
lists "(18)'s crowding measurement on the rebuilt graph" among what is owed by a session. So the definition stands
open and the measurement stands owed, which is consistent.

What it needs from the owner is a definition of a candidate module for this measurement before training has fixed
any module's links. The growth machinery of 9.158 and the candidate mask of 9.150 are built and could supply one
(`experiments/measure_growth_candidates.py`, 38,900 candidates at closure on this graph, measured 27 December
2026), but choosing among the readings is the owner's and was not done here.

## 4. What was and was not checked

Checked at `46b43cca`, by reading the rows and the files named: 9.170's criteria (1) and (2); row 9.191's text,
its unstruck id and its status cell; section 4 of the 9.191 record; 9.160 (18)'s text and 9.160's status cell;
the release manifest, node table and evidence summary; torch's presence; the absence of `data/processed`; and the
git log for a rebuild after 15 December 2026.

Not checked, and not needed for this report: whether a scaled support can be computed efficiently for the
pre-9.191 candidate set, which forward-mode pass it would take, and what the crowding numbers would be under any
particular reading of a candidate module.
