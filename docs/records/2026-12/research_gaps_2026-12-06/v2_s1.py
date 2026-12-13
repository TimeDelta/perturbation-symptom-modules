exec(open("v2_edit.py").read())
P=[]
P.append(("""# Research gaps this project could target: synthesis

Fable research pass, 6 December 2026 (model claude-fable-5-2 throughout, no fallback notice). Written for the owner,
answering: "can you please start a fable research pass to help me identify the exact ideal clinical and technical
research gaps for me to target with this project?" Repository read at commit e7dfc488; nothing in it was edited,
staged or committed.
""","""# Research gaps this project could target: synthesis (second version)

Fable research pass, 6 December 2026 (model claude-fable-5-2 throughout, no fallback notice). Written for the owner,
answering: "can you please start a fable research pass to help me identify the exact ideal clinical and technical
research gaps for me to target with this project?" The first version (`report.md`, kept unchanged) read the
repository at commit e7dfc488; this version rechecked every passage it adds or corrects at commit 108060bd (equal to
origin/main; the two commits differ in `docs/preregistration.md` only after line 3585, so the earlier line numbers
hold). Nothing in the repository was edited, staged or committed.

**What changed in this version.** The critic's corrections (section 9, kept as written) are applied to sections 1 to
8, and section 10 lists each change. The restarted medication lens returned no gap, so nothing from it could be
folded in; sections 0, 2 and 7 say what that leaves open. No new source was read for this version.
"""))
P.append(("""- **One lens is missing.** The medication lens and its verification both stopped because the model fell back from
  Fable, as the rule in CLAUDE.md requires. They returned no gaps and nothing from them is used here. The medication
  side is covered only where the other lenses touched it (gap L below), so it is the least well searched part of
  this report. **A restarted Fable pass on that lens is owed** before the medication arm of any target is relied on.
""","""- **One lens is still missing.** The medication lens stopped twice because the model fell back from Fable (the first
  pass and its restart), as the rule in CLAUDE.md requires. Its file is a stub with no gap, its bibliography is
  empty and its second verification (`verify_medication2.md`) records "no gap upheld, because none was asserted".
  Nothing from it is used here. The medication side is covered only where the other lenses touched it (gap L below)
  and by the critic's short check (two Consensus searches and one PubMed search, abstracts only; section 9.4), which
  shows that something is there and does not replace the lens. It is the least well searched part of this report.
  **A third Fable pass on that lens is owed** before the medication arm of any target is relied on.
"""))
P.append(("""**Technical target (T1).** Nobody has measured, for recorded psychiatric symptoms of held-out genes and medications,
whether a model that propagates a signed perturbation through curated physiology predicts better than node degree and
label popularity when the test perturbations share no disease cluster or mechanism target with training, and whether
the wiring of the graph adds anything beyond its degree sequence. The registered H1, H2, split and controls are that
measurement. It is the best-supported gap in the whole search, the project already holds nearly all of the design,
and a negative result is still a result. Its one condition: it exists only if the held-out test of item 38 stays in
the exam, which decision 9.162 left open.
""","""**Technical target (T1).** No published measurement was found, for recorded psychiatric symptoms of held-out
perturbations, of whether a model that propagates a signed perturbation through curated physiology predicts better
than node degree and label popularity when the test perturbations share no disease cluster or mechanism target with
training, and of whether the wiring of the graph adds anything beyond its degree sequence. The general statements
behind this gap are the best sourced in the search; the specific absence is an inference from PubMed and Consensus
(section 6). The registered H1, H2, split and controls are that measurement, with three qualifications:

- **H2 is read only if H1 is confirmed** (`docs/preregistration.md:386`: "H1 first, and H2 only if that model's H1
  is confirmed, at the same level"). If H1 fails, the real-minus-rewired difference can still be reported, but only
  as a descriptive reading, and the account of how much apparent signal is leakage and node degree then rests on the
  baselines, the degree strata and the permuted controls.
- **The medication side must be counted first.** T1 can name medications beside genes only after the held-out
  medication sample and the symptoms it can score are counted on the rebuilt data (section 4, T1, risk b). Until
  then the claim is about held-out perturbations, and the pooled result may be carried by genes.
- **It exists only if the held-out test of item 38 stays in the exam**, which decision 9.162 left open. No technical
  target in this report survives removal of that test except gap B on planted worlds, and that validates the method
  and not the model. Whether the test stays is the owner's choice and is not read here as their intention.

The project already holds nearly all of the design, and a negative result on H1 is still a result.
"""))
P.append(("""treated differently. The project's modules are one tested space that links molecular perturbation to individual
symptoms across compound classes and single-gene disorders, and decision 9.162's tests 2 and 3 ask whether that
space differentiates treatment. This is what the owner already chose on 5 December 2026; the literature confirms it
is open. Its evidence is indirect (agreement with guidelines and with published per-item trial effects, not patient
outcomes), and the claim has to be worded to match.
""","""treated differently. The project's modules are a space that links molecular perturbation to individual symptoms
across compound classes and single-gene disorders, and decision 9.162's tests 2 and 3 ask whether that space
differentiates treatment. This is what the owner already chose on 5 December 2026; the literature confirms it is
open. Three limits on the wording:

- **The space the review asks for is not the space the project builds.** The "representational space" of McCutcheon
  et al. 2025 is a space of patients, built from "broad and deep phenotyping of clinical cohorts and drug action
  across multiple levels of description". The project offers a knowledge-based analogue at the symptom level (genes
  and compounds placed by targets, product labels and HPO annotations), not that space.
- **The evidence is indirect** (agreement with guidelines and with published per-item trial effects, not patient
  outcomes), and the claim has to be worded to match.
- **A symptom-based space cannot separate presentations that differ only in history.** The same review gives the
  example of low mood with and without a history of manic symptoms (section 4, C1, risk f). And test 2 cannot run
  until a class can be assigned from a presentation, which no test covers yet (section 4, C1, "lacks").
"""))
P.append(("""Why the two main targets need each other (my judgement): C1 reads the modules as mechanisms, and nothing yet shows
that the modules carry more than label co-occurrence or degree. T1's rewired-graph comparison and the planted worlds
are what would show it. Without T1, C1 has no evidence that the space it interprets is more than a relabelling of
the labels.
""","""Why the two main targets need each other (my judgement): C1 reads the modules as mechanisms, and nothing yet shows
that the modules carry more than label co-occurrence or degree. T1 would show whether the model's predictions carry
more than degree and popularity (H1) and, if H1 is confirmed, more than the degree sequence of the graph (H2). That
is evidence about predictions, not about modules: the rewired comparison scores predictions, and no registered
reading compares modules learned on the real graph with modules learned on a rewired one. The evidence about
modules is gap B (the planted worlds, the co-occurrence control of the nosology readout and a module-level
comparison that would have to be added). So **gap B gates gaps C, D and E**, and so C1: it ranks seventh in the
table of section 3 by its score, and first in any order of work.

**The medication lens changed nothing here.** It returned no gap, so no medication gap replaces or joins T1, C1 or
C2. That is a statement about what was searched, not about the literature: the critic's short check found one stated
gap on the medication side (Marques et al. 2024, abstract only: the mechanisms of psychiatric adverse events of
medications "remain poorly understood") that could become a clinical target or a medication arm of C2's kind once a
lens has appraised it (section 7).

**Not searched.** The interaction framing of `docs/exploration_queue.md` item 25 (lines 1453-1463: two co-prescribed
compounds competing for one clearing enzyme, which the owner named for the exam on 12 November 2026) was searched by
no lens. It would rank low on fit today, because combinations are outside the labels and the item is parked, but it
is absent from this report because it was not searched, not because it was weighed and set aside.
"""))
apply(P)
