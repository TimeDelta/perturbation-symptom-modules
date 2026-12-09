exec(open("v2_edit.py").read())
P=[]
P.append(("""published test was found (inference from three lenses) that scores a signed mechanistic model on recorded clinical
symptoms of held-out genes and medications, with test perturbations sharing no disease cluster or mechanism target
with training, against degree and popularity baselines fixed in advance and against a rewired graph.
""","""published test was found (inference from three lenses, searching PubMed and Consensus; machine-learning proceedings
outside PubMed were not searched directly) that scores a signed mechanistic model on recorded clinical symptoms of
held-out perturbations, with test perturbations sharing no disease cluster or mechanism target with training,
against degree and popularity baselines fixed in advance and against a rewired graph. The perturbations are genes
and medications in the registered design; whether the medication side supports a result of its own has to be
counted on the rebuild before the statement names medications (risk b).
"""))
P.append(("""physiology" (H1), and the content of the graph, not its degree sequence alone, carries the prediction (H2).
""","""physiology" (H1), and the content of the graph, not its degree sequence alone, carries the prediction (H2). The
order is registered: "H1 first, and H2 only if that model's H1 is confirmed, at the same level"
(`docs/preregistration.md:386`). So H2 is a tested claim only on the branch where H1 holds. On the other branch the
real-minus-rewired difference is a descriptive reading and carries no test.
"""))
P.append(("""- H2: the real graph against a graph rewired within each relation.
""","""- H2: the real graph against a graph rewired within each relation, read after H1 and only if H1 is confirmed. The
  rewiring is already specified (`docs/preregistration.md:541-548`): every stored edge is swapped within its
  relation, "the null graph keeps every in- and out-degree per relation", a registered option keeps reciprocated
  relations symmetric, and `encodes` is not rewired (line 931). Where the sign is carried by the relation this
  preserves signed degree.
"""))
P.append(("""- A stated number of rewirings and whether the rewiring preserves signed degree (Rahimi et al. 2026, Bioinform Adv,
  PMID 43115712, full text, used 25; `docs/preregistration.md:3441` already says "within each relation").
""","""- A stated number of rewired graphs per seed. This is the only part of the rewiring left unstated (Rahimi et al.
  2026, Bioinform Adv, PMID 43115712, full text, used 25; the critic reports that the project's earlier readings
  used one seed or 20, which I did not check). The first version listed preservation of signed degree as missing;
  that was wrong, it is registered (above).
- A count of the medication side on the rebuilt data: held-out medications, their positive pairs and the symptoms
  that reach five positives in the test set (risk b).
- A module-level version of the wiring control. The rewired comparison scores predictions; no registered reading
  compares modules learned on the real graph with modules learned on a rewired one, so T1 alone does not show that
  the modules carry more than degree (gap B).
"""))
P.append(("""the owner should decide in advance that a null is an acceptable exam result. (b) Power: the held-out medication side
is a seventh of a small set and some symptoms have few positives; a wide interval says little either way. (c) The
target disappears if 9.162's discussion ends with the held-out test removed. (d)""","""the owner should decide in advance that a null is an acceptable exam result. If H1 fails, H2 is not tested, and
what is reported about wiring is descriptive. (b) Power, and the medication side in particular. On the October 2026
label build (history: an earlier graph and symptom list, not evidence about the current labels) the kept medication
pairs were 418 over 61 medications (`docs/preregistration.md:115`); a seventh of that is about nine medications, and
the macro average takes only symptoms with at least five positives (`docs/preregistration.md:121`), so on counts of
that order few symptoms could be scored on the medication side and the pooled result would be carried by genes. A
later count in the registration has 222 medications with 14.5 percent held out by the target partition
(`docs/preregistration.md:1133, 1878`), approximate until the rebuild. This is a reason to count before T1 names
medications, not a finding about the current labels. (c) The target disappears if 9.162's discussion ends with the
held-out test removed, and nothing technical replaces it: gap B on planted worlds validates the method and not the
model, and gap I's signs-removed arm would have nothing to be scored on. (d)"""))
# C1
P.append(("""representation was found (inference, two indexes) that links targets to individual symptoms across compound classes
and single-gene disorders, is tested on held-out perturbations and is then checked against treatment
differentiation.
""","""representation was found (inference, two indexes) that links targets to individual symptoms across compound classes
and single-gene disorders, is tested on held-out perturbations and is then checked against treatment
differentiation.

What the first quotation does and does not support: McCutcheon et al. go on to propose a "representational space"
that is a space of patients ("broad and deep phenotyping of clinical cohorts and drug action across multiple levels
of description"; individuals "characterised across multiple neurobiological and behavioural measures"). The project
does not build that. The stated half of C1 is carried by the review's sentence on the levels between the poles:
"Characterising the impact of compounds at these levels has the potential to generate schemes that more meaningfully
capture the spectrum of a drug's effects". The project is a knowledge-based analogue at one of those levels, the
symptom level, and at none of the others (circuits, cognitive and behavioural processes).
"""))
P.append(("""differently, and each compound's derived relief profile agrees in rank with published per-item trial effects, beyond
what label co-occurrence gives.*
""","""differently, and each compound's derived relief profile agrees in rank with published per-item trial effects, beyond
what label co-occurrence gives.* The last clause names a control the project does not hold for tests 2 and 3: it
would have to be designed (see "lacks").
"""))
P.append(("""- The registered nosology readout with its co-occurrence control (`docs/preregistration.md:2095-2104`).
""","""- The registered nosology readout with its co-occurrence control (`docs/preregistration.md:2095-2104`). This is less
  than it sounds: the readout clusters symptoms, is fitted in sample and "carries **no** claim that the grouping
  predicts anything held out" (`docs/preregistration.md:1989-1991`), and the co-occurrence control is registered
  for that clustering only.
"""))
P.append(("""- Evidence that modules are more than co-occurrence or degree: this is T1's H2 and gap B. C1 should not be read
  before it.
""","""- Evidence that modules are more than co-occurrence or degree. This is gap B: the planted worlds, the co-occurrence
  control and a module-level comparison with a rewired graph that is not registered. T1's H2 bears on predictions
  and not on modules, and is tested only if H1 is confirmed. Gap B gates C1; C1 should not be read before it.
- **Assignment at presentation, a precondition of test 2.** The owner ruled that a class "must be assignable at
  presentation" (decision 9.131 (c), quoted in 9.162). Test 2 needs a rule that turns a presentation (a set of
  symptoms) into module activations and a class, which the decision row calls "an inverse step no test covers yet".
  Without that rule test 2 cannot be run.
- A co-occurrence or degree control for tests 2 and 3. None is registered.
- A list, fixed in advance, of which guideline distinctions can be expressed in symptoms alone (risk f).
"""))
P.append(("""- The inverse step: assigning a class from presenting symptoms, "an inverse step no test covers yet".
""",""))
P.append(("""PMID 31059629, abstract only); a modest wording is easier to defend. (e) A competing line is moving at patient level
(Watson et al. 2026, not peer reviewed).
""","""PMID 31059629, abstract only); a modest wording is easier to defend. (e) A competing line is moving at patient level
(Watson et al. 2026, not peer reviewed). (f) **The history limit.** McCutcheon et al. 2025 state it for any
symptom-based scheme: "A purely cross-sectional symptom-based approach does, however, have limitations. For example,
this would not distinguish between compounds suited to treating low mood in an individual with a history of only low
mood, as opposed to an individual with current low mood and a history of manic symptoms." The project's
presentations are sets of symptoms present or absent, so guideline distinctions that turn on history, course or age
cannot be separated by the modules by construction, and test 2 has to say in advance which distinctions it can
express (the application to test 2 is the critic's inference, which I share). (g) **A conflict inside test 3** (the
critic's inference): on the medication side the only trained labels are adverse events, recorded in the registration
as confounded by indication. Labels of antidepressants list anxiety, insomnia and decreased libido as adverse
events, and the item-level trial analyses report the same items as relieved or worsened. So the model is trained
that a compound induces items on which test 3 asks whether it relieves them; whether derived relief can disagree
with the trained label for the same compound and item depends on the opposition unit, an open design choice of the
owner's.
"""))
# section 5
P.append(("""   performance statistically indistinguishable from biologically informed counterparts" (Caranzano 2026). A null on
   H2 is the likelier outcome on this evidence.
""","""   performance statistically indistinguishable from biologically informed counterparts" (Caranzano 2026). **For H2
   the evidence is mixed, not negative.** Caranzano et al. randomise pathway annotations inside sparse neural
   networks trained on cancer omics, a different control on a different model class from a degree-preserving
   rewiring of a propagation graph. The source nearest to H2's design, Rahimi 2026, found that the biological
   network "outperformed 25 degree-preserving rewired and 25 fully random networks, with no randomized realization
   matching its performance", and Briere 2026 "find no evidence that predictions are driven by degree alone" (PubMed
   abstracts, as quoted by the critic); Zietz 2024 points the other way. The stronger negative prior is on H1 (item
   2 below, with Zietz 2024, Yilmaz 2025 and Kernfeld 2025), and it is the one that matters, because H2 is read only
   if H1 is confirmed (`docs/preregistration.md:386`).
"""))
apply(P)
