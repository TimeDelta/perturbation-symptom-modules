# What 9.160's gate-times-strength link form needs before it can be built

Decision 9.160 ruled on 25 December 2026 that "a link carries a **gate times a strength**, not a gate ending at 0
or 1" (the owner, 05:06Z: "Gate times a strength"). This record says why the code was not changed to match on 26
December 2026, what is owed before it can be, and what will break when it is. It was written while building
`mechanistic_pathway_learning/models/link_determinability.py`, which holds the rulings of the same row that **are**
fully specified.

## The row reserves the reconciliation, and says why

> "the form 9.158 (16) holds today, a hard-concrete gate whose value is the link probability itself, **needs
> reconciling with this**, as do 9.159 (17) and (19), which leave the form to the rerun and the remainder open;
> that reconciliation is owed and is not made here, because it may need a registration change and the rows must not
> be made to contradict each other quietly."

Row 9.158's status cell agrees, from the other side: "(16) to be reconciled with 9.160". Building the form now
would make exactly the quiet contradiction the row forbids, so the code is left as it is and this record names the
gap instead.

## Four things the forward form needs that no row sets

1. **Whether the gate keeps its point masses.** 9.158 (16) makes a link "a hard-concrete gate whose value is the
   link probability itself, one parameter per link with point masses at 0 and 1". Under the new form the gate is no
   longer the probability, so whether it stays hard-concrete, and keeps the mass at 1 as well as at 0, is not
   stated anywhere.
2. **The strength's range and transform.** The prior is ruled - "Jeffreys' prior, with a bound" (the owner, 05:08Z)
   - but the row carries a correction removing the stronger wording it once had ("with the strength's range bounded
   and that bound registered with it"). No bound value and no transform (logit, log, squashing) is given in 9.158,
   9.159 or 9.160. The noisy-OR needs the product in [0, 1], which bounds the strength above by 1 if the gate is in
   [0, 1], but that is an inference from the head's arithmetic, not a ruling.
3. **The starting values.** Nothing in 9.160 says what the gate starts at. The only starting values anywhere are
   9.158 (15)'s "logit -3, probability 0.047", which describes the head as it is written today, and the code's own
   `initial_link_logit = -3.0`. A gate and a strength need two.
4. **The Fisher information behind the prior.** The row says the Jeffreys prior "owes the Fisher information for a
   strength under the noisy-OR head, derived". It has not been derived, so the remainder (7) keeps cannot be
   computed.

A fifth, on the price rather than the form: where P enters a link's price "since (19) was not put" is, in the row's
words, "a question left for the owner" - (19) replaced (1/2) ln P with a flat ln(K S). (4)'s form of P is ruled and
is built in `link_determinability.label_information_about_a_log_odds`; nothing prices a link with it.

## What will break when it is built

Found by reading every call site on 26 December 2026 at commit 953efd51, and worth having in hand before the work
starts:

- **Every existing checkpoint keys the head by today's parameter names.** Adding a strength tensor makes the strict
  `head.load_state_dict` calls in `experiments/run_main_model.py` and `experiments/evaluate_on_rewired_graph.py`
  fail on historical runs, and renaming `module_symptom_link_logit` breaks the diagnostics that address it as a
  checkpoint key.
- **One script resolves the constructor argument by name, reflectively.**
  `experiments/run_planted_head_checks.py` reads `initial_link_logit` out of the constructor signature with
  `inspect.signature`, and two further scripts import that value; a rename raises at import.
- **Six analysis readers consume the link as one number** through the saved `module_symptom_link` results, so the
  shape of what a run writes decides whether they keep working.
- **`description_length_penalty` charges `sigmoid(module_symptom_link_logit).sum()` over both relations**, which is
  a recorded and unfixed review finding today and becomes a different quantity under (11), which charges only the
  links whose gate is open.
- **The gate-travel test** in `tests/test_noisy_or_pathway_module_model.py` asserts numeric windows tuned to the
  present penalty's gradient; changing the charge changes them.
- **9.158 (15) is a second pending edit to the same tensors**: it removes the relieves links and leaks, which
  changes their first axis. The two changes should be planned together rather than landed one after the other.

## Two claims checked and not upheld

A reading pass of 26 December 2026 reported two defects that do not hold, recorded here so they are not chased
again:

- That 9.158 (23)'s pointer to "appendix A of the record named at the end of this cell" does not resolve. It does:
  `docs/records/2026-12/owner_rulings_checked_against_transcript_2026-12-25.md` line 3689 carries "## Appendix A.
  Moved here from row 9.158 on 25 December 2026, unchanged".
- That the two parameter-count diagrams (`15448121-6479`, `682dd4a6-8d52`) should declare decision 9.160 so the
  guard flags them. They already declare
  `mechanistic_pathway_learning/models/noisy_or_pathway_module_model.py`, so the guard will flag them when the code
  changes, which is when an as-built count moves. Declaring the row as well would make them stale on every edit to
  9.160's text while nothing drawn had changed.

## What was built instead

`mechanistic_pathway_learning/models/link_determinability.py` holds the rulings of 9.160 that are fully specified
and need no reconciliation: (17)'s determinability floor in both forms, the ruled cut-off of 0.05 with the looser
form's count and the 0.25 column reported beside it, and (4)'s information form of P. It takes the Bhattacharyya
distance as given, so the ruling and the fitting cannot drift apart, and nothing calls it yet.
