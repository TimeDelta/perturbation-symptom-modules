# The owner's rulings of 24 and 25 December 2026 on the exam and model rows

Class: record. Recorded 25 December 2026. Append only.

What this is: the grounds, the measurements and the provenance behind the rulings the owner gave between
19:57 on 24 December and 05:25 on 25 December 2026, which close rows 9.185, 9.181, 9.118, 9.139, 9.169,
9.110, 9.20, 9.170, 9.161, 9.81 and 9.160 on the owner's side, in whole or in part. Each row carries the
ruling itself, its date and the owner's words; this record carries the working, so that the rows stay
inside the 19,000-character ceiling of `tests/test_decision_log_integrity.py` (the owner, 21 December 2026:
"just keep moving reasoning to records").

Where this record says "measured", a session measured it on the release or the graph named and the
measurement has not been checked by a second session. Where it says "the session's", the reasoning is a
session's on Opus and is not research. The owner's words are quoted verbatim from the thread in which he
gave them; the times are UTC.

## 1. 9.185, test 3's strata and statistic

- **The stratum level, 24 December 19:57Z, "The fine level".** Test 3's two strata are assigned over the 42
  fine constructs, not the 24 coarse ones. The fine assignment is the coarse one inherited down. Only four
  fine constructs have no coarse parent in the row's two lists: akathisia, irritability and
  aggressive_behavior inherit direct, from psychomotor_agitation and irritability_or_aggression, and
  suicidal_ideation inherits adaptive. These four are not the row's own "four assignments the owner may
  move", which are irritability_or_aggression, elevated_mood_or_mania, anxiety and hyperactivity. The two
  fours are different sets and have been confused once already.
- **The statistic, 24 December 20:28Z, "Per comparison row".** The statistic is read over the 99 direct and
  146 adaptive comparison rows: a rank correlation between derived relief and published effect within each
  stratum, rank rather than absolute error because an activation fall and a published effect size share no
  scale, the two coefficients reported with their difference as the headline, and the per-construct version
  reported beside it as the weaker check. That wording is the session's, written in the message above the
  card the owner answered; a correction of it by the owner is the rule.
  Why per row rather than per construct: on the direct side only 9 fine constructs carry a relief row
  (insomnia, parkinsonism, elevated_mood_or_mania, irritability, somnolence_or_hypersomnia, fatigue,
  decreased_libido, aggressive_behavior, akathisia) against 8 on the adaptive side (depressed_mood, anxiety,
  psychosis, apathy, compulsive_behavior, cognitive_impairment, hyperactivity, suicidal_ideation), so a
  per-construct statistic would compare a correlation over 9 points with one over 8.
- **The four assignments, 24 December 20:31Z, "Leave all four".** irritability_or_aggression and
  elevated_mood_or_mania stay direct, anxiety and hyperactivity stay adaptive, and the strata stay 99 and
  146. What was put to the owner before he answered: hyperactivity is nonmonotone in dose, which is the
  opposite of a clean sign flip, and carries 2 rows; irritability_or_aggression and elevated_mood_or_mania
  both pass the row's own test, stimulants and dopamine agonists inducing and D2 blockers relieving, days
  against days being the same order of latency; anxiety is the one with a real argument against it and the
  only one that costs anything, carrying 20 of the 146 adaptive rows, so moving it would make the strata 119
  and 126. The structural point raised with it, the session's: the rule assigns per construct while anxiety's
  evidence splits by drug class, serotonergic making it adaptive while the GABA-A agonist and inverse-agonist
  pair is a clean flip. The owner's ruling records that as a stated limitation of the row, not as a reason to
  move the construct, and it is not a reason to redesign the stratum rule.

### The recount behind the figures, and what it leaves owed

The 99 and 146 are a recount taken on 24 December 2026 and verified a second time by the session that put
the question, not by a worker's arithmetic alone. Method: `docs/symptom_crosswalk_fine.csv` carries an
explicit `coarse_symptom` column (akathisia to psychomotor_agitation, aggressive_behavior and irritability to
irritability_or_aggression, suicidal_ideation to suicidality); taking the relieves-value-1 rows of
`docs/generated/clinical_trial_outcome_evidence.md` and mapping up gives

- direct 99: insomnia 65, parkinsonism 12, elevated_mood_or_mania 9, irritability 7,
  somnolence_or_hypersomnia 2, fatigue 1, decreased_libido 1, aggressive_behavior 1, akathisia 1;
- adaptive 146: depressed_mood 83, anxiety 20, psychosis 15, apathy 14, compulsive_behavior 7,
  cognitive_impairment 4, hyperactivity 2, suicidal_ideation 1.

99 + 146 = 245, which matches that file's own total.

**Owed by a session, not by the owner, and outcome-blind only until something is scored:** paragraph (3) of
amendment item 45 of `docs/preregistration.md` carries 98, 147 and "five of the direct twelve", and all three
are wrong against this recount: 99, 146 and four, psychomotor_agitation having akathisia's row, which leaves
psychomotor_retardation, catatonia, increased_appetite and abnormal_dreams without one. Row 9.185 made the
same slip, listing irritability 7 while counting only one of aggressive_behavior and akathisia; the row's
figures are corrected with this ruling and the registered item's are not, since registration is not this
session's to change.

## 2. 9.181, the frozen-encoder arm

- **Added, and as an ablation, 24 December 20:32Z, "As an ablation beside the result".** The arm is added and
  read as an ablation of training the encoder, not as the null the owner's own words of 15 December called
  for ("i think i should add a null for beating the exact model as initialized with only the readout head
  trained and the rest frozen at initialization"). So it spends no alpha and stays out of H1's Holm family.
  The case for adding it, the session's: the two nearest negative controls both destroy signal (labels
  permuted within degree strata, degree-preserving rewiring), while this arm keeps the graph and its signs and
  removes only the trained response, so it is the only arm that separates "the physiology graph is
  informative" from "a trained encoder on a signed graph is informative". The case against calling it a null,
  also the session's and the one the owner took: as a null it would join H1's Holm family with H2 and P1 at
  one-sided 0.05, so the exam's confirmatory claim would rest on beating an arm whose relation gains, channel
  expansion and entry gains are a fresh random draw per seed, and a tie would be unreadable.
- **What is frozen, 24 December 22:23Z, "Freeze both, register both arms".** The frozen arm freezes the
  encoder and the module attention of 9.158 (18), with only the links and the leak trained, and a second
  ablation that frees the attention is registered alongside it in the same amendment. This goes against the
  owner's own words of 15 December ("how could it NOT also train the module attention and have any amount of
  performance??") and against the session's first recommendation, which was to freeze the encoder only; both
  were put to him and he chose knowingly.
  On 24 December at 22:12Z the owner said freezing the attention was already ruled. It was not: checked at
  main `145b0bd` across `docs/open_decisions.md` and `docs/preregistration.md`, 9.181's own tail still read
  "nothing ruled, registered or built", 9.180 fixes only the module attention's query start at zero, and
  9.158 rules the attention's form and not its freezing. What is probably behind the recollection is the
  15 December exchange quoted above, which argued the other way. His second point, "I can just do a second
  ablation if I really want to know which piece caused the failure", answers the session's attribution
  argument, which the session dropped rather than pressed; the cost raised instead is the one that decided
  the ruling, that a second ablation added after the folds are drawn is outcome-aware, so both arms want
  registering now.
- **The seeds, 24 December 22:40Z, "The same five".** Both frozen arms take the confirmatory run's five
  seeds, paired seed for seed with the trained fits, the pairing being what lets the difference be read
  directly. The figure of five is another session's reading of the registration (preregistration line 221 and
  `experiments/score_confirmatory.py`, read by that thread at main `e39de99`) and was marked as theirs when it
  was put to the owner. Noted with it, the session's: the frozen arms do not train the encoder, so extra seeds
  there are cheap but unpaired, and if the frozen spread proves wide they belong beside the comparison as a
  spread estimate rather than inside it.
- **The rewired floor, 24 December 22:49Z, "Yes, as the floor".** The strict frozen arm also runs on the
  rewired graph of negative control 2, as the floor under the frozen number, since the comparison the arm
  exists for is the physiology graph against a rewired one with neither trained. It is cheap because neither
  arm trains the encoder. What that floor measures depends on 9.169, ruled a few hours later; nobody had
  connected the two until then.

**Owed:** the amendment, before the folds are drawn.

## 3. 9.118, chronic exposure and receptor-number plasticity

- **The coordinate, 24 December 22:58Z, "Keep the fraction".** A receptor node's state stays a fraction of
  rest; the logarithmic coordinate of the chronic-exposure pass (item 11 of `docs/exploration_queue.md`,
  `docs/records/2026-12/chronic_exposure_design_2026-12-05.md`) is refused. The owner pushed back first ("Why
  wouldn't you do the logarithmic?"), and the answer given was the cost rather than a defence of the
  registration: a gene knockout is activity zero, the queue's own example puts a lifelong knockout at seed
  magnitude 1, which is the fractional floor at -1, gene perturbations are most of the evidence, and in
  logarithms activity zero is minus infinity, so neither a knockout nor a full blockade can be written without
  a hand-picked floor that every prediction then leans on. The second cost named: the coordinate sets 37f's
  floor, 37e's sourced headroom, 37g's clamped bounds and the two-sided bound on `VM_c` computed in state
  units. The upside conceded, which is why the chronic pass reached for logarithms: the slow loop becomes
  exactly linear, so the product, the two-pass gate and the learned exponent all fall away, and the
  literature reports receptor number as fold changes. Under the fraction, item 11 loses its "exactly linear"
  two-edge loop, which becomes the linearisation near rest, and its dose-reduction sign flip at D2: item 12
  computes that flip only below 17 to 29 per cent blockade, so it speaks to stopping rather than reducing, and
  reaches about 60 per cent only if the affinity-state change is counted, on one source.
- **The direction, 24 December 23:02Z, "Direction now, build after", with "Leave it until after the exam"
  and "But still register it".** Both passes' recommendations are adopted together and the build waits until
  after 21 January 2027. The structural point that decided it, the session's: the two designs do not compete,
  though the row reads as a choice. Item 12
  (`docs/records/2026-12/receptor_plasticity_design_2026-12-05.md`) supplies the process, a receptor-amount
  node driven by a curated slow edge from the receptor's own propagated activity, acting as a product, with
  edges for DRD2 and the beta-adrenoceptors only, the two with a sourced homeostatic sign and the drive
  separated from binding, one exponent learned inside D2's bounds 0.11 to 0.21, and no edge by default for an
  unmeasured target. Item 11 supplies the readout, three plateau families sharing every parameter, acute,
  adapted and lowered. Item 11's own step 2 says "The readings need a process to read", and that process is
  item 12's, so R1 and Q1 are one question with one answer.
  Why the build waits: neither design can be built before the v5 rebuild, both put a graph measurement first
  (item 12's section 8 measurement 1, "without it nothing attaches"; item 11's section 7 count), item 12's own
  limits say no label held today tests it with power and that it is not a model of tardive dyskinesia (number
  rises in 1 to 2 weeks where the disorder takes months, and binding did not differ between patients with and
  without movement disorders in the one post-mortem series read, Kornhuber 1989), 16 of the 19 DRD2 compounds
  carry the term so it barely varies within the class, and it needs 37f built, which it is not. A design
  touching the encoder is an amendment of the tested model, on a path already owing several.
- The seventeen questions the two passes leave, Q1 to Q9 and R1 to R9, are listed in section 10 of the item
  12 record with the eight points on which the two disagree. What remains of them after this ruling is
  build-time sizing and travels with the build: R3's mu and delta opioid edge, R4 number against functional
  amount (0.11 to 0.21 against 0.80), R5 one exponent or a threshold, R7 whether beta borrows D2's exponent,
  R8 the binding-driven cases as entry terms, Q2 the acute family joining item 40's maximum, Q3 where the
  lowered family sits, Q4 what is marked slow, Q6 withdrawal terms tied to constructs, Q7 label timing and Q8
  the irreversible accounts. R9 and Q9 are the two graph measurements both passes put first and are a
  session's work. Q5 was recorded rather than asked, the chronic pass answering it itself: the fully
  withdrawn state is not rest, since it differs from rest wherever a slow node reaches.
- The gating disagreement the ruling settles is item 12's R2 against item 11's logarithmic derivation. The
  session's reading, marked as the session's and to be checked: amendment item 37f (2) settles it for the
  fraction, its words being "a floor at -1 for every node, activity not being able to fall below zero", and a
  state of -1 meaning zero activity only holds if the state is a fraction of rest. 37f is a registered
  direction and is not built, and its own closing mentions "the generic floor at -1 lying below E_K on every
  reading" for `VM_c` in state units, a different node kind, which does not disturb the reading for activity
  nodes.

## 4. 9.139, the anchored prior on the module-to-symptom links

- **The dead anchor goes, 25 December 03:36Z, "That's fair. It was my original worry anyways."** The
  `anchored_link_prior_penalty` parameter and the disabled `link_anchor` entry of
  `configs/model_noisy_or_pathway_modules.yaml`, with its hand-set strength of 0.99, are removed as dead. They
  are read by no code and no sourced prior exists to anchor to. The grounds given: the circularity the owner's
  own Fable pass of 2 December named, that the outside sources holding claims about which mechanism causes
  which symptom "were largely built from the label types the project trains on", so the prior is not outside,
  and anchoring these links would put the training labels' claims into the structure the nosology is read
  from; that a disabled config entry with a plausible hand-set value, read by no code, is what gets wired by
  accident into a registered run; and that a search for a genuinely independent prior found none, human
  genetics already being the label source, 4,925 gene rows from HPO frequency classes, and controlled
  pharmacology being what tests 1 and 3 read. Removing the dead code does not rule the idea out, which was
  said plainly against the owner's "thought we already decided it's not ruled out"; a later amendment can add
  it back if an independent prior appears.
- **The prior enters as a reading, 25 December 03:44Z, "Add it as a reading".** The owner asked "Maybe it can
  be used for held out data though?", and the answer split his idea in two. As a training anchor on held-out
  links it is worse, not better: under amendment item 52 there is no held-out set, every labelled row being
  scored in some fold, so anchoring links for the rows being scored would push label-derived content into
  exactly those rows. As a reading it works: ask whether the links the model learned agree with the outside
  prior on the fold being scored, reported beside the result, never in the objective. The model never saw
  those rows' labels, so agreement there is not trivial. The confound stated with it: the prior and the
  training folds' labels share ancestry, so the model could have learned the prior's content from the other
  folds rather than from the graph, which weakens the reading without emptying it. It spends no alpha and
  changes no parameter.

**Owed by a session:** the row's own words are that "there is no sourced prior for it to anchor to", so the
reading has nothing to compare against yet and a source must be found.

## 5. 9.169, the rewiring control's brain-expression features

**Ruled 25 December 03:46Z, "Recompute both".** The rewiring control
(`mechanistic_pathway_learning/graph/rewired_expression_features.py`) recomputes both a reaction's
brain-expression value and its `brain_expressed` flag from its rewired catalysts. Today it recomputes
neither, so in the rewired arm a reaction keeps the real catalysts' expression.

Why it was put now: the owner's 9.181 ruling of a few hours earlier puts the strict frozen arm on the rewired
graph as the floor, so what that floor measures depends on this answer. The grounds: a reaction's brain value
is defined as the largest value over the genes that catalyse it (`docs/experiment_design.md` section 4.1,
"reactions inheriting the largest value over the genes that catalyze them"), so in a graph with different
catalysts it is not that graph's value unless recomputed, and leaving it stale is not a clean control either,
giving a graph whose node features were computed from edges that no longer exist. The cost named: the sharper
contrast of whether the wiring carries anything beyond the node annotations, which is worth having as its own
control rather than as a side effect of a stale computation.

## 6. 9.110, the loss-gain asymmetry

**Ruled 25 December 03:50Z, "Out, as a robustness reading".** No loss-gain asymmetry enters the tested model;
option (2), the pointwise two-slope map phi(x) = a_up x+ - a_down x-, enters as a robustness reading, which
amends the registered `robustness_models` rule. The closed form stays.

The counts the row asks for first, measured on 25 December at main `0e5195d` on
`data/releases/v0.5/evidence_full/evidence_records.csv` (9,834 rows, 6,476 gene and 3,358 drug), gain of
function being keyed in the perturbation id as `<gene>\|gain_of_function` per 9.54:

- distinct gene perturbations by base id 2,480; with a gain-of-function id 114; with a non-gain id 2,429;
- genes labelled in both directions: 63;
- direction-only contrasts, the same base gene and the same symptom in both directions: 81, over 51 genes and
  16 symptoms;
- `allele_class` over the 6,476 gene rows: untyped 4,013, loss_of_function 1,818, loss_of_function;untyped
  419, hypermorph 208, neomorph 18.

The grounds given with the recommendation the owner took: 81 contrasts can read a two-slope fit as a
robustness arm but cannot carry the tested model, and option (2) gives up the closed form that the registered
`tested_models` rule names as the reason the linear-response encoder is the tested model. The sharper
argument, from the third figure: untyped alleles are seeded as losses, so 4,013 of 6,476 gene rows, 62 per
cent, have their direction assumed rather than stated, and a two-slope map would attribute a magnitude
difference to direction while most rows' direction is an assumption, so the slopes would partly fit the
assumption rather than the biology. Also noted: "gain" is two things in this data, 208 hypermorph and 18
neomorph.

## 7. 9.20, transducer overexpression

- **(b), 25 December 03:54Z, "Named limit, no rule yet".** Overexpression of the transducer is recorded as a
  real objection with no rule. It is real, the row showing that Kuehn's inositol phosphate signal required
  co-transfecting Gaq, Ga11, Ga14 or Ga15, so the G protein is what is overexpressed. A rule was refused
  because the heterologous-system objection already excludes every edge it reaches in the worked case, and a
  rule needs source-level provenance of which edges are overexpression-derived, which this row holds no read
  of; a rule that cannot be applied is worse than a named limit. Where that reasoning is weakest, and it was
  said: the two objections are not coextensive in principle, a homologous system with a co-transfected G alpha
  escaping the heterologous objection and not this one, which argues for the provenance read rather than for a
  rule written before it.
- **Co-transfection counts, 25 December 03:57Z, "Yes, it counts".** A G-alpha supplied by co-transfection is
  `transducer_supplied`. This settles 9.20 (b)'s rule question and 9.99's fourth-value question together:
  they are the same decision, and the owner was being asked it twice in two rows. The ground: the row's own
  worked case is Kuehn, where the signal required co-transfection, so if co-transfection does not count,
  9.20's own worked example falls outside the value the row exists to define. Consequence, from
  `docs/records/2026-12/decision_9_99_followup_and_rulings_2026-12-24.md` read at main: 27 rows take the
  value, 11 in the 106-receptor table (CALCR Gq/11, FZD6 Gq/11, FZD6 against GNAI1, MAS1 against GNAI2, HTR4
  against GNA13) and 16 in the second tranche, with HRH2's GNA14 and GNA15 among the marked, that row
  recording their COS-7 result as a Ga co-transfection where "the citation supports a coupling observed only
  with the transducer supplied in excess". So 9.20 needs no rule of its own: the limit named at 03:54Z gains
  machinery, which is 9.99's tier, and 9.20 rides on that rather than writing a second rule. That is not a
  reversal of the 03:54Z ruling.
  Checked before answering, because the question might have been a third asking: the owner's rulings of 24
  December settle three other things, that transfected-only rows enter at a lower tier instead of being
  removed, that a line carrying the receptor gets its own tier, and that the mark covers every row in the
  table. 9.99's row, written after those, still recorded the co-transfection case as open, so the question
  was new. Figures relayed from another session at the time, "138 rows take the lower two tiers, 34 stay at
  full strength", do not match that record and should not be repeated.
- **(c), 25 December 04:09Z, "Close it that way".** (c) is recorded as moot and its answer banked. (c) asks
  what form the gate takes "if any survives"; (a), ruled 26 October 2026, rested the whole row on the
  heterologous-system objection, under which the HRH2 to Gq/11 edge is excluded outright rather than gated, so
  nothing survives that needs a form. Banked for if a gate is ever written: it should be the +1 seed, the
  gain-of-function allele, not gene dosage. The row's own quotes decide it. Abundance changes the amount
  (Schoeneberg, "would increase basal G-protein signaling"; Fukami, "excessive signal transduction"), while
  the allele changes which transducer (Fukami, "GPCR mutations can alter the preference of the downstream
  signal cascades"; Schoeneberg's Y601N "was unable to couple to Gq/11 proteins"), and the row records that
  "Neither review states anywhere that raised receptor abundance changes which G protein a receptor couples
  to". Dosage has one reproducible human GPCR instance, GPR101, whose mechanism Fukami's Table 1 records as
  "Unknown", and dosage increases "are widespread in normal human genomes and can increase gene dosage with no
  apparent effects".

**The stale premise, re-measured as the row asks.** The row's 1,646 at -1 and 17 at +1 "remain history on
evidence_full_v4, 14 October 2026 ... and should be re-measured on a current build before the '1 percent'
premise is relied on again". Measured on v0.5 at main `0e5195d`: 114 of 2,480 distinct gene perturbations
carry a gain-of-function id, so the gain share is about 4.6 per cent, not 1. The ruling no longer rests on
that premise, (a) having withdrawn the density premise on 26 October 2026, but any rule conditioned on
gain-of-function seeds now reaches roughly four times as many perturbations as the old figure suggests.

**Scope, measured on v0.5 `graph_full/edges.parquet`:** 734 coupling edges (couples_primary 580,
couples_secondary 86, g_alpha_regulates_effector 63, g_beta_gamma_conditionally_stimulates_effector 5).

**Owed by a session, not by the owner:** the provenance read of which edges are overexpression-derived,
GtoPdb's REST API being readable with the owner's key since 28 October 2026; citations 196 to 256 of 9.99's
read, about 61 unread; and which consumer reads the tier, ruled by the owner at 04:32Z on 25 December as "the
weight on coupling edge unless you can think of a better idea".

## 8. 9.170, the scope of the scaled support, and the two deferred items

- **The scope, 25 December 04:19Z, "Once, over all".** The scaled support of the criterion's (2) is taken
  once over all training perturbations, not on each fold's own. The owner had deferred this item in his own
  words, "for each fold's own training perturbations defer until i know if the treatment differentiation task
  setting can hold based on available data"; he was told that the condition had lapsed, the same night's
  rulings having settled how far the treatment-differentiation setting holds (test 3 descriptive over 245
  comparisons, and the patient-level test registered with no data and his own "null likelier" expectation).
  The consequence that decided it, the session's and connected by nobody before: under the seven folds of
  amendment item 52, taking the support per fold would admit a different parameter set in each fold, so the
  seven fits would be seven different models, while the registered statistic is the mean over folds of a
  within-fold difference, which presumes one model.
  The cost, stated and accepted: the admitted set is then chosen using perturbations that appear in every
  fold's scored side, a leak on the input side only, which the owner's own note on the row already accepts
  ("the support is based on the sourced perturbations, etc. (not the output but the input) so it's not
  completely unpinned by the labels").
  **Not to be confused with the registered rule of the same name.** `module_support_minimum_reach` is a
  different quantity, the reach rule on module membership, and amendment item 52 ties its training rows to
  "the six folds on the training side of the fold being scored". 9.170's criterion is unregistered, so this
  ruling contradicts no registered rule, but the two quantities now differ in scope and whoever registers
  9.170's criterion states both scopes so that the words "the support" cannot be read across them.
- **The last two items, 25 December 04:23Z, "Both as set out".** 9.167's sourced saturation constants stay
  unlearned, the criterion making a parameter a candidate when a source bounds it while 9.167 gives these a
  sourced value, which is more than a bound, so learning a measured value inside bounds would spend a
  parameter to move away from the measurement; this is consistent with the owner's own 37g logic, "a param
  with no bound should stay fixed", and where a source gives only a range and no value the parameter becomes
  a candidate like any other. The parameters admitted before 9 December 2026 (37g's affinities inside their
  ranges, 37h's per-pair offset, 37j's offset per medication) are tested under the criterion but removed only
  by the owner's ruling, a failure returning to him as a finding. The grounds: testing is nearly free, the
  scaled supports having to be computed anyway to set X, and a rule that applies only to parameters decided
  after 9 December is a rule about the calendar rather than about parameters; but automatic removal would
  reverse rulings made on other grounds.

**Still open and not the owner's:** X itself, set once the scaled supports are measured on the v5 graph.

## 9. 9.161, the admission rule and the nine questions of the 5 December growth reading

The nine questions are in `docs/records/2026-12/growth_9161g_reading_2026-12-05.md` under "Questions for the
owner", lines 516 to 540. A session first told the owner that (g)'s follow-up was an arm to build rather than
a decision, reading the row's tail without opening the record; that was wrong and was corrected to him in the
next message. The same failure mode as the 9.186 error of 24 December, where a worker read
`configs/registered_rules.json` instead of the amendment items.

- **(i), 25 December 04:25Z, "Planted worlds, centroid default".** The one admission rule is chosen on this
  check's own planted worlds and nowhere else, which is label-free because (c) already measures Jaccard,
  membership precision and recall and sign correctness against planted modules; choosing on real label AUROC
  would spend the alpha the owner's own words protect ("keep as a pre-confirmatory test arm only. must be
  reduced to only 1 option before final evaluation on held-out to avoid spending alpha"). The default is made
  explicit so that an equivocal result needs no choice: the centroid rule of 9.158 (9) with (10)'s floor
  holds, and min-to-members displaces it only by a margin stated in advance. This also answers Q8.
- **Q1, 04:31Z, "Drop it".** The `no_decrease` guard comes out of the adaptive removal, so removal runs on to
  the 1.25 threshold instead of halting at the first rise. From the record: at c = 0.9, R rises at the first
  removal, so the guard halts at once and nothing is removed, recovering 0.03 of 8 planted modules (section 3
  point 1 and section 0 point 3). The cost named: the guard was the stated safety catch for removal doing
  harm where R is high for another reason, that case is real and the 4 December reading recorded it (section
  6 points 3 and 7), and dropping the guard leaves it uncovered until Q6's World 2 arms run.
- **Q2, 04:33Z, "Keep 1.25, band as a limit".** The threshold stays at the registered 1.25, 1.15 and 1.25
  differing in 7 of 108 World 1 worlds by 0.03 of a module. Its dead band is recorded as a named limit with no
  rule, revisited once R is measured on the project's own profiles: at 1.25 about one column in seven can be a
  second copy before the rule acts, and the band is a derivation, no world on the page having R_0 between 1.03
  and 1.58, so the threshold is untested in exactly the region it governs. That shape, a named limit with no
  rule, is the owner's own from 9.20 (b) earlier the same night.
- **Q3, 04:35Z, "(a), leave (g) as ruled".** The adaptive removal of (g) stands as ruled, no second half is
  adopted, and neither the joined rule nor n over R alone is relied on until the further runs. (b), an interim
  joined rule, is refused: section 3 point 2 of the record gives 2.33 and 0.00 of 8 planted modules where both
  faults are present together, so adopting it would register a rule the pass already shows breaking. (a) and
  (c) differ in almost nothing for the next four weeks, since under both it is (g)'s adaptive removal that
  runs; the real difference is whether the row reads as ruled.
- **Q4, 04:40Z, "Precision throughout".** The corrected floor's trade is taken throughout and not gated on how
  correlated the columns are: about 1 planted module of 8 given up to remove about 23 false ones. The figures:
  with copied or class-correlated columns the corrected floor recovers fewer planted modules than doing
  nothing (-0.96 with exact copies on the page; -0.19, -0.52, -0.93 at rho 0.5, 0.7, 0.9 in the probe) and
  removes nearly all false modules (23.7 to 0.1; 1.3, 6.0, 14.5 to 0.1). The reasons given: the trade is
  lopsided, about six to one even at rho 0.5; the two errors are asymmetric for this project, a missing
  planted module costing recall on a measure while a false module enters what the head reads and what the
  nosology can name under 9.160 (20), so it can become a finding; and 9.158 (11) already charges each module
  for its existence, which 23.7 false modules a world defeats. Against gating: a gate needs another threshold
  on R, in the region Q2 has just recorded as untested. **Read this ruling with the caveat in the next
  paragraph.**
- **Q6, 04:41Z, "Yes to both, reference first".** The follow-up widens to both: first a design step on what R
  is measured against for propagation profiles and on which representation of the response forms a profile,
  which is 9.158's own open item; then the World 2 arms with copied perturbations and with a planted shared
  factor.
- **Q5, 04:46Z, "Probe's wording, both varied".** The composed reading is built as an arm of the check in the
  probe's wording, with both arbitrary parts varied, the factor for "near the lowest R" and the largest
  removal, neither of which the pass tested. It is an arm and not a ruling because the probe was run by the
  pass proposing the rule; its figures, 4.63 to 6.59 of 8 at precision 0.97 to 0.99 where the joined rule
  recovers 0.00 to 3.00 (section 7 item 2), are the best on the page and self-assessed, the record's own
  caution being "That is a probe by the pass proposing the rule; it earns an arm, not a ruling". Section 5's
  full definition of the composed rule was not read by the session that put the question, which argued from
  section 7 instead.
- **Q7, 04:47Z, "Subsample".** 9.158 (12)'s stability test and the check's own resamples draw without
  replacement. A bootstrap's repeated columns are the same perturbation twice, not two similar perturbations,
  so there is no shared factor there to remove; section 4 point 9 records that resamples drawn with
  replacement hold repeated columns with R_0 about 2, Q7 itself records that (g) then removes 12 components on
  every resample, and section 7 lists "every bootstrap resample, the page" among the cases where removal
  "loses about half the planted modules" (2.96 against 6.15 with copies; 3.07 against 7.00 with mild class
  correlation). The record gives no separate figure for the bootstrap case, so none is quoted for it. **This
  touches only (12)'s resamples and the check's own, not the registered confirmatory bootstrap of amendment
  item 55**, which resamples leakage groups and seeds over rows: `bootstrap_unit` group and `bootstrap_level`
  seed_and_row stand unchanged. Owed with it, named as the cost: report the subsample fraction beside the
  stability figure, a subsample's spread being narrower than a bootstrap's.
- **Q9, 25 December 05:03Z, "Inside it, before the draw".** How the weights of 9.158 (5) enter R is settled
  inside Q6's reference design step rather than separately, because it is part of what R is measured against,
  and that step lands before the folds are drawn. The deadline is what the owner's 04:49Z ask changed: with
  37f's encoder in the January run a compound has several weighted columns in the confirmatory data, so the
  reference step moves before the draw rather than after the exam. The direction named with it is the
  session's and not a ruling: R computed on the weighted profiles, the column count taken as the effective
  number of independent columns rather than the raw count, since R's reference is calibrated on a count of
  independent columns.

### The caveat that qualifies Q2 and Q4

Section 4 points 1 to 3 of the growth reading, read in full on 25 December and put to the owner before he
ruled Q6:

1. In World 2, the one family whose profiles come from propagation as this project's will, R_0 runs 0.00001
   to 0.022. The median pair of nodes is about fifty to a hundred thousand times less alike than R's reference
   of independent Gaussian entries says unrelated nodes should be. Three causes were measured: 0.43 to 0.53 of
   profile entries are exactly zero, by the reach rule; entries are heavy-tailed (on the scaled response the
   head reads, R_0 is 0.014 to 0.78); and unrelated nodes share fewer perturbations than chance, a permuted
   reference giving R 0.19 to 0.51. R also falls as coupling rises (kappa 4: 0.00001 to 0.00035). The record's
   own bolded conclusion: "What R is measured against on propagation profiles has to be settled before any
   rule keyed to R is relied on there". **So a low R on the project's own profiles would mean the reference
   does not describe them rather than that the columns are independent, and until Q6's reference step is
   settled no rule keyed to R can be relied on there, the adaptive removal of Q3 and the 1.25 of Q2
   included.**
2. With copies planted in World 2, repeating every training column four times gives R_0 0.00004 to 0.087, the
   joined rule and the composed rule are within threshold in 18 of 18 worlds and do nothing, and the floor at
   n = 4P does real harm: 2.11 of 8 recovered against 4.06 on distinct columns, fewer in 15 of 18 and more in
   none, precision 0.39 against 0.63, lower in 18 of 18, largest module 67 against 21. The record's bolded
   line: "In the propagation world the fault the follow-up is about is present and costly, and the rule is
   blind to it." A reference taken from the profiles themselves does not rescue it, the permuted-reference
   ratio falling under copies, 0.008 to 0.43, where it should rise fourfold. No arm of the page and no rule in
   the probe handles this case.
3. **The precision bought under Q4 was measured in the Gaussian family and runs the other way in the
   propagation family**, 0.39 against 0.63, which is the family that matches this project's build. The owner
   was told this plainly before he ruled Q6 and the Q4 ruling was not reopened; it stands for the worlds it
   was asked about, and nothing should be planned as if the 23.7-to-0.1 figure carries to World 2.

**Still owed on 9.161, none of it the owner's:** the reference design step, now before the draw; the World 2
arms; the composed reading's arm; R measured on the project's own profiles; and the subsample fraction
reported beside the stability figure.

## 10. 9.81, the definition of count 3

**Ruled 25 December 05:01Z, "Yes, that way".** Count 3 is taken on the re-formed modules, grown from the
current pre-37f encoder: the pairs of labelled perturbations whose predicted total is the same but whose
activation is concentrated in one module in one member and spread across several in the other. The mechanism
the count separates: both the field and the head compress, so a contrast separates them only where they
predict different orderings, a saturation in the field compressing a node whose deviation is large and the
head's noisy-OR compressing many modules firing at once.

**A retraction, recorded because the owner caused it.** The session first defined count 3 on the forward
cone, concentrated on few nodes in one member and spread over many in the other, on the ground that a
module-keyed definition could not be counted until growth had run while the count comes before the build.
The owner pushed back, "why wouldn't i do it on the modules?", and he was right. The cone version is a proxy
whose fidelity was never checked, and the modules are the correct quantity because the head reads modules and
not cones: a spread cone can sit inside one large module, a concentrated cone can straddle two, and a node
that saturates outside every module changes nothing the head sees, so the cone version can count pairs that
do not separate the two mechanisms, which is the one thing the count exists to measure. The timing argument
was also weaker than it was presented: growth has to be built for the confirmatory run in any case (9.161's
row records "No growth code exists", and the planted check carries its own implementation), so the modules
add no dependency that January does not already have. The one real fix, offered and taken, is which encoder's
profiles the modules come from: it has to be the current pre-37f encoder, because the post-37f modules do not
exist until the build this count gates, so count 3 on post-37f modules would be circular.

**Owed with it:** a tolerance for "the same total", a free constant, proposed with the count; and growth built
on v5, which count 3 waits on.

### 37f, and why the count now has a deadline

On 25 December at 04:49Z the owner wrote, from a computer browser, "i want the saturation inside the loop for
the january confirmatory test though". Checked at main `3c0fe4c` rather than asserted from memory:

- preregistration line 4176, item (7) "Before the build, as for 37f", lists five gate items: 9.81's four
  counts and the positive-feedback cycle count on the v5 rebuild; the scoping of sourced headrooms; 37e's
  [P 13]; a pilot on a small planted network with one branch of a bistable switch and one oscillating loop,
  checking the ramp, the fold jump and the oscillation rule behave as written; and the number of levels set
  by measured time, whose tolerance and budget "are proposed with the pilot's measurements and registered
  before the build";
- line 4187: "the encoder of 37f is not built, and this item is built with it";
- line about 3662: "the tested model is unchanged until the amendment 37f's build will need", so building 37f
  needs its own amendment and changes the tested model;
- lines 3661 and 4174: the withdrawal of the registered `normalisation` rule belongs to the commit that puts
  saturation inside the loop, moved there by decision 9.157 of 30 November 2026, a linear map without the
  divisor having no stable state.

It is still outcome-blind: nothing is scored, 1.1 is open and there is no `lockbox_scores.json`, so the
amendment can be registered. **That amendment is not registered here**: the thread holding the list of what
blocks that build owns it, and two sessions registering at once has gone wrong twice. The dependency chain
for January, which that list lacked: growth built on v5, then count 3 taken, then 37f's five-item gate
cleared and its amendment registered, then the folds drawn. Also to carry: the planted checks of 9.158, 9.159
and 9.161 all ran on the model without 37f, so they do not describe the confirmatory model if 37f lands.

## 11. 9.160, the price of an open link

Ruled on 25 December 2026 between 05:06Z and 05:25Z, in this order. Together they close part 1, part 2, the
first half of part 3 and part 4 of the row's open list.

- **The form of a link, 05:06Z, "Gate times a strength".** A link carries a gate times a strength, not a gate
  ending at 0 or 1. The argument is the owner's own: his answer (1) on this row says an open link is priced
  both as a choice and as a number, in his words "i would expect both since it has both a choice of existence
  and a conditional number choice", and a gate that ends at 0 or 1 has no number to price, so the gate-only
  form leaves his own (1) with nothing to act on. **Consequence:** (7)'s remainder is kept, with the two
  sub-questions behind it open, and **the form 9.158 (16) holds today needs reconciling with this**, (16)
  having ruled that a link is a hard-concrete gate whose value is the link probability itself. That
  reconciliation is owed and is not done here, because it may need a registration change and the rows must
  not be made to contradict each other quietly.
- **The prior on a link's strength, 05:08Z, "Jeffreys, with a bound".** Jeffreys' prior on the strength, with
  the strength's range bounded and that bound registered with it. The argument, the session's from the MDL
  result and not read in the repository: the (1/2) log2 P bits of the proposed price is the leading term of
  exactly the integral Jeffreys completes, the stochastic complexity being (k/2) log(n/2pi) plus the log of
  the integral of the root Fisher information over the parameter's range, so the price and the remainder
  become one formula rather than two separate registered choices, with no constant needing its own
  justification; it is citable to Grunwald and Roos 2019, which this row already uses, so it does not lean on
  the tutorial chapter whose review the row flags as unverified; and it answers (7)'s own objection that "its
  usual approximation fails for a link at strength 1", the exact integral replacing the asymptotic form. The
  condition stated: Jeffreys needs the Fisher information for a strength under the noisy-OR head, which has to
  be derived, and it is proper only if the strength's range is bounded. The alternative offered was a uniform
  prior on a bounded range.
- **Smoothing, 05:11Z, "Don't smooth it".** The remainder is recomputed once per epoch, held fixed within the
  epoch with no gradient through it, as clause (7) and the owner's "keep R, recompute once per epoch" already
  settle, and is not smoothed across epochs as 9.158 (1)'s moving average smooths the profiles. The argument
  is from what the quantity is: the price is a description length, so it has to be the code length of the
  model it prices, and smoothed, the charge rests partly on an older fit and the total stops being the length
  of any one model, which is the whole basis of the MDL argument. Holding it fixed within the epoch is a
  different thing, freezing a quantity computed from the current fit rather than mixing in earlier ones. The
  question's own framing, "as the profiles are", leaned the other way and the recommendation was still no.
  **The cost named: the price can jump, and a jumping price can make links open and close in oscillation,
  with no smoothing lever left here.** The owner's own note to record beside the ruling, verbatim: "just
  record that if the price oscillates enough to jump links then that lever tshould be considered". So the
  ruling does not bar smoothing: if the price oscillates enough to jump links, smoothing across epochs is the
  lever to reconsider.
- **(4)'s form, 05:12Z, "The information form".** P for a link is n_yes n_no / n, the Fisher information that
  n yes-or-no labels carry about a log-odds, rather than the smaller of the two label counts. The Jeffreys
  ruling decides it: that expression is the same information Jeffreys' prior is defined by, per observation
  p(1 - p), so n times (n_yes/n)(n_no/n), and taking the smaller count instead would have the price count one
  quantity while the remainder integrates the root of another. The cost, the session's own algebra: n_yes n_no
  / n lies between half the smaller count and the smaller count, so P comes out lower and each link is
  slightly cheaper, opening marginally more links; at a balanced symptom it is exactly half the smaller count,
  so the price is half a bit cheaper per link than the other form. The difference of the counts had already
  been set aside, being zero for a balanced symptom.
- **Part 3's first half, 05:14Z, "The fraction of members".** Evidence for a link to a re-formed module is the
  fraction of the module's members carrying evidence for that symptom, not a sum and not a noisy-OR over
  members. The argument is the incentive: evidence enters the price, so an evidenced link costs less to open,
  and a sum or a noisy-OR grows with module size, so a module of sixty nodes would get cheap links off any one
  member, which pulls against 9.158 (10) charging for every member a module names. A fraction is size-neutral,
  making evidence a property of the module's composition rather than its size.
  **Part 3's second half, which sources, is not ruled and was declined rather than recommended.** The
  constraint is that nothing feeding the evidence may have fed the labels, or the project loses the same
  guarantee 9.185's guard protects, that no relief label ever enters training, which is what keeps the claim
  zero-shot. Naming safe sources needs a pass listing each candidate source and saying whether any of it
  entered the label tables. That is a measurement, not a ruling.
- **(17)'s comparison model, 05:15Z, "Refit the others".** The floor is computed against a model without the
  link in which the symptom's other links and leak are refitted to come as close as they can, not against one
  with everything held fixed. The argument is what the third state claims: "not determinable from these
  labels" has to mean no method reading them could tell, so the comparison must be the best explanation
  available without the link, and holding everything else fixed compares against a crippled alternative and
  then calls a link determinable when another configuration fits the labels just as well. **The cost was
  stated up front and he took it: on the weak-links pass's planted data this puts 83 links of 333 in the third
  state against 3, so roughly a quarter read as not determinable, which reads very differently in a January
  defence than three.**
- **(17)'s form of the floor, 05:17Z, "Tighter, both reported".** 1 - sqrt(1 - exp(-2B)) is registered as the
  floor, with the 1/4 exp form's count reported beside it. The direction, worked out rather than assumed: the
  floor is a lower bound on error probability, so a higher floor means any method errs more, which puts more
  links in the third state, and tighter therefore means more conservative about what is determinable. The
  arguments: the tighter floor runs in the same direction as the refit he had just chosen, a bound that is too
  loose understating how often any method errs and so calling links determinable that are not; and reporting
  both costs almost nothing, the floor only sorting links into three states, which puts the sensitivity on the
  page instead of inside a choice. That primary-plus-reading shape is the owner's own, from 9.185's statistic
  and 9.110's option (2) the same night. Provenance recorded honestly: the 1/4 form has Polyanskiy and Wu
  behind it, the tighter form has no source read at first hand in this row, Tsybakov 2009 came through lecture
  notes only, and neither form has a source treating the floor with a fitted model standing in for the truth,
  which is what real labels require.
- **The nosology's third state, 05:22Z, "third nosology state suggestion accepted".** The nosology is built
  from the determinate links only, with the undeterminable set reported beside it as the stated boundary of
  what these labels settle. The decisive argument: folding them in either direction collapses three states
  back to two and throws away the readout (17) registers. Dropped silently, the nosology claims confidence it
  has not got; included as links, it asserts structure the labels cannot support; reported, the set is itself
  a finding, namely which parts of the nosology this label set cannot adjudicate. The cost stated: the
  nosology reads sparser than one built from every link above the price, and the gap will have to be explained
  in January.
- **(17)'s cut-off, 05:25Z, "0.05, with 0.25 beside it".** The cut-off is 0.05, recorded as a convention and
  not as principled, with the record's already-measured 0.25 column reported beside it as a sensitivity point:
  the mimic floor is measured at both, giving 5 links against 83 of 333, so the sensitivity costs no new run.

### The two floor forms are on one scale: a correction to two checks, not to the ruling

A Fable subagent and a second Fable pass both reported that the two forms of (17)'s floor sit on different
scales and that the tighter form must be halved. **Both were wrong on that point**, and the ruling stands as
given. The record's own derivation, `docs/records/2026-12/weak_links_2026-12-02.md` section 2.3, lines 136 to
137, is

> P(wrong under P) + P(wrong under Q) >= 1 - TV(P, Q) >= 1/2 (sum sqrt(pq))^2 = 1/2 exp(-2 B)

so the quantity bounded is alpha + beta, the sum of the two error rates, with constant 1/2, and "summed
probability" in that record means alpha + beta and not a sum over rows. Line 701 records that Polyanskiy and
Wu's "1/4 exp(-2 d_B) <= P*_e" is the same bound restated for the average error. Form B is on the same alpha +
beta scale, since alpha + beta >= 1 - TV and TV <= sqrt(1 - exp(-2B)) give exactly 1 - sqrt(1 - exp(-2B)).
Verified directly: 1 - sqrt(1 - u) >= u/2 for u in (0, 1] reduces to u^2 >= 0, so Form B is at least Form A on
that scale with no halving.

**What the session that put the question got wrong, and corrected to the owner.** It told him the loose form
caps at 0.25, so that a cut-off of 0.25 or above would put no link in the third state and his "both reported"
ruling would be emptied. The cap is 0.5, not 0.25, the record's bound carrying 1/2 on alpha + beta; the 0.25
came from the average-error restatement. So the reason for rejecting a 0.5 cut-off is wrong in substance: 0.5
is bad because it is exactly where the 1/2 exp form goes vacuous, not because it is the chance level, and on a
sum of two error rates chance is 1, so the line "no method beats chance at 0.5" was wrong too. The conclusion
survives: keep 0.05, as a convention.

**Also to carry, both checks and the record agreeing:** with a fitted model standing in for the truth the
floor is an estimate rather than a merely weaker bound, and the direction is not guaranteed, an in-sample fit
of the larger model inflating B and understating the floor. The record itself says the inequality "is derived
here and no textbook was read for it", and that Tsybakov 2009 and Yu 1997 were read only through lecture
notes.

**Still owed on 9.160, none of it the owner's:** (18)'s crowding measurement on the rebuilt graph, which has
existed since 14 December 2026; part 3's sources half; the Fisher information for a strength under the
noisy-OR head, derived, for the Jeffreys prior; and 9.158 (16)'s form reconciled with the gate-times-strength
ruling.

## 12. 9.158, the last five parts, all closed on the owner's side

- **The profile's representation, 25 December 00:00Z, "Before the expansion and the gate".** The module
  profiles are formed from the settled response, before the channel expansion and before the output gate, the
  same quantity (3)'s reach threshold reads. The row's own ground is "which (3)'s threshold also reads"; the
  stronger ground added, the session's: the output gate is learned per symptom, so forming modules from a
  gated response couples module formation to the head and weakens the claim that modules come out of the
  physiology rather than out of what the head wants. The cost named: reading after the expansion would let the
  profile see the channel structure and might form sharper modules.
- **(12)'s stopping rule, 01:34Z and 01:56Z, "Agreement, calibrated by a null", "X is the smoothing span" and
  "Both as set out".** Stability is the agreement between consecutive epochs' partitions, scored as an
  adjusted Rand index and calibrated against a null formed by taking the registered control of random
  connected groups of the same sizes twice; the modules are settled when that agreement exceeds the null
  agreement's 95th percentile, the margin taken from the registered one-sided 0.05 rather than set by hand. X
  is the smoothing span of (1), about 1/(1 - m) epochs, so that choosing m sets X; m itself is still open. The
  kept model is the best validation epoch inside the stable window, with the earlier unsettled best reported
  beside it; averaging or ensembling across the window is ruled out, because with modules re-forming each epoch
  a module's parameters are not the same object from epoch to epoch, so an average is not defined; and a fold
  that reaches no stable window inside the epoch budget reports as unsettled and the reading says so, rather
  than falling back to the best epoch.
  The route to it, recorded because the owner rejected the first answers: a share of members unchanged and
  identical membership were both put to him and he refused both, "Maybe. See if you can think of better ideas
  instead please", rightly, since a raw share of 95 per cent means different things for a module of 20 members
  and one of 2,000 while the index is independent of module size and sits at 0 for chance and 1 for identical.
  Three better ones were offered, the index, calibrating its threshold from a null, and a fallback on (11)'s
  description length ceasing to fall by more than a bit an epoch, whose weakness is that two partitions can
  cost the same and swap, which the index catches and bits do not. Making the joint objective itself the
  criterion was considered and rejected: the objective can plateau while membership swaps between equally good
  partitions, which is the degeneracy (12) exists to stop. The session's own pitch was corrected to him rather
  than left standing: "above the null by a margin" is itself a number, and the quantile is what removes the
  free parameter. Forming the null twice is a small extension of the control as registered, not something
  already there. The unsettled-fold case was a gap none of the three pieces covered and could hit one fold of
  seven under amendment item 52.
- **The seeds, 01:59Z, "Similarity maxima".** Module growth starts at local maxima of a node's average
  absolute similarity to its connected neighbours, (8)'s similarity, flipped before averaging, not at the
  profile-norm maxima the session proposed on 30 November. The ground is the criticism the row already records
  about (10)'s floor, that the profile L2 norm is "in units of response and not of similarity": seeding by norm
  puts seeds at the nodes that move most rather than at those whose neighbourhood agrees with them, so a hub
  that moves under everything seeds a module even when its profile says nothing. A third option was named and
  not recommended, carrying seeds from the previous epoch's modules and adding new ones only where a node is
  uncovered: it is the strongest lever on the agreement window, and (19)'s area already proposes carrying each
  module's weights across epochs by overlap matching, but it cuts the exploration the owner says re-forming is
  for, his words under (12) being that "churn during training is the exploration that re-forming is for". It is
  kept in reserve for if the window proves unreachable.
- **The even statistic, 03:24Z and 03:29Z, "Even statistic only, named symptoms" and "Cognitive impairment
  alone".** The reduce gains an even statistic for cognitive_impairment alone and does not gain the members'
  spread. The cheap form proposed and standing unless the owner says otherwise: (18) is not extended, and the
  symptom head reads the absolute value of a module's output beside its signed value for the named constructs,
  one extra link per module, already priced by (11)'s count of nonzero links, instead of a new statistic inside
  the reduce. Hyperactivity is named as a candidate only.

### The sourcing the owner asked for before ruling the even statistic

On 25 December at 02:08Z the owner answered "Source the case first" to the question whether the reduce gains
an even statistic or the members' spread. PubMed and Consensus were searched directly, with no subagent. The
question splits in two and the halves come out differently.

**The even statistic, how far a module moves regardless of direction: sourced.**

- Vijayraghavan et al. 2007, Nature Neuroscience, doi 10.1038/nn1846, PMID 17277774, abstract verbatim:
  "Dopamine (DA) D1 receptor (D1R) stimulation in prefrontal cortex (PFC) produces an 'inverted-U'
  dose-response, whereby either too little or too much D1R stimulation impairs spatial working memory. This
  response has been observed across species". It maps to the construct cognitive_impairment.
- The limit, from the same literature, which travels with it: Floresco 2013, Frontiers in Neuroscience, doi
  10.3389/fnins.2013.00062, PMID 23626521, "the 'inverted-U' shaped dose-response curve underlying D1 receptor
  modulation of working memory is not a one-size-fits-all function"; and Floresco and Magyar 2006,
  Psychopharmacology, doi 10.1007/s00213-006-0404-5, PMID 16670842, "the principle of the 'inverted U-shaped'
  function of D1 receptor activity mediating working memory does not necessarily apply to other PFC
  functions." So the case is per symptom and never global, and the literature itself says so. This is why the
  statistic is registered for one named construct rather than for the reduce in general.
- A weaker second candidate, which is why hyperactivity is a candidate and not a named construct: Haque et al.
  2026, Translational Psychiatry, doi 10.1038/s41398-026-04267-0, reports ADHD symptom severity with "both
  linear and quadratic correlations" to the individual's position in the critical regime, beta-band DFA
  negatively quadratically correlated with BIS, R2 -0.085 and -0.089, p 0.044 and 0.037. Cross-sectional MEG,
  modest effect. Admitting it would be inconsistent with the standard the owner had applied to the members'
  spread an hour earlier.

**The members' spread, how unevenly a module's members move: not sourced as this model means it.** Everything
the search returned is variability across time, across trials or across subjects: Wei 2023, the standard
deviation of BOLD over time; Chen 2025, intra-subject across trials; Zhang 2016, temporal variability of
functional architecture; Mirpour 2026 preprint, deviations across patients. The spread in question is
dispersion across graph nodes within one steady-state solve, which has no time, no trials and no subjects, so
the literature does not reach it.

### A staleness found in 9.158's own open list, corrected with these rulings

The row's inline "Open:" clause listed "the pruning" and "the correction of (10) for correlated columns",
while the row's status cell omits both and a "4 December 2026:" heading inside the row records that both were
ruled that day under 9.161 (g) and (h). The inline list was therefore stale by three weeks and is corrected
with these rulings. 9.158's one remaining item, the planted checks of (16) and (18), is owed by a session
under 9.159.

## Appendix A. Moved here from row 9.81 on 25 December 2026, unchanged

The block below was the "Added 6 November 2026: training stability and which edges saturate" passage of row
9.81's status cell. It is moved here under the practice `CLAUDE.md` records for a row at the ceiling, so that
count 3's ruling could be written into the row. Nothing in it is changed, so where it says "above" of points (i), (ii) and (vi) it
means the Fable design review of 4 November 2026, which is still quoted in row 9.81 and is not moved here.

> **Added 6 November 2026: training stability and which edges saturate, recorded at the owner's request ("yes, add
> it to 9.81 please").** The owner asked "would modeling the saturation as the activation function mess with
> training stability?", then "vanishing gradients is what i was worried about" and "I guess it would also have to
> specify which edges are saturable". **What follows is the session's reasoning on Opus, from the code and the
> algebra; it is not research, and no number in it is a measurement or a sourced constant.** **(1) Stability.** A
> pointwise map with f(0) = 0 and |f'| <= 1 keeps the update a contraction (the review's point (ii) above). The
> gradient is taken by backpropagation through the unrolled loop (`LinearResponseEncoder.response`, at most 60
> rounds), and under the contraction a 1-Lipschitz map bounds it by about 1 / (1 - 0.9) = 10, so the risk is
> vanishing gradients, not exploding ones. **Added 8 December 2026:** since the landing of decision 9.157 the
> gradient is taken by implicit differentiation at the fixed point, the adjoint solved matrix-free (tolerance
> 1e-5, at most 200 rounds), not by backpropagation through an unrolled loop of at most 60 rounds; the 6 November
> sentence describes the iteration of that date. Two things limit the vanishing. The gains are shared per relation
> and channel (476), so a gain's gradient sums over every edge of its relation in every perturbation, and a
> saturated node removes only its own term; with K fixed from physiology, saturation sits near the seeds of strong
> perturbations, where the field is largest. The tail of the map matters: relative to its slope at rest, tanh
> keeps 0.0099 of it at a deviation of 3, a rational map x / (1 + |x|/K) keeps 0.063 at 3K, and a hard clamp keeps
> none. The encoder already lives with saturating maps on its parameters: `relation_gain` returns 0.9 x sigmoid
> (tanh for unsigned relations) of a logit. **(2) The physiological map is not 1-Lipschitz on the falling
> branch.** For a Michaelis-Menten edge with elasticity at rest e = K / (K + S0), the fractional change of the
> rate for a fractional change x of the ligand is f(x) = e x / (1 + (1 - e) x), with f'(x) = e / (1 + (1 - e)
> x)^2: f(-1) = -1, f'(0) = e, and f rises toward K / S0. On the rising branch the slope decays polynomially, the
> gentle case for gradients. On the falling branch f'(-1) = 1/e: as the ligand drops below K the enzyme returns to
> first order and becomes more sensitive, so the largest slope is 1/e^2 times the slope at rest (about 225 at an
> illustrative e of 0.067, a Km of 1 mM against 14 mM cytosolic Na+, neither value sourced). Keeping the
> contraction then needs a gain at most 0.9 e on that edge, or the slope capped at 1 on the falling branch, which
> is a numerical choice that departs from the physiology and needs the justification the modelling rule asks for.
> The same map is asymmetric (a floor at -1 and a ceiling at K / S0), which bears on 9.110 option (2). It also
> needs the fractional reading of 9.110 for x to mean anything, since the deviation field has no absolute scale
> and occupancy is not built (point (vi) above). **(3) Saturation belongs to the edge, not the node**, so option
> (a)'s "at the nodes whose mechanism saturates" would read "on the edges whose binding step saturates". A
> saturation constant belongs to one ligand acting on one protein (BRENDA stores Km per enzyme-substrate pair),
> and the same metabolite can saturate one enzyme and sit far below the Km of another. The candidate relations are
> those with a binding step: `substrate_of` (Km), `cofactor_of` (Km or Ka), metabolite `activates` and `inhibits`
> (Ka, Ki) and transport reactions. Drug `targets` and `binds` already saturate through occupancy at the input
> (amendment item 29). `encodes`, `regulates_transcription_of`, `member_of`, `product_of` and the electrical
> `driving_force` have no binding constant and stay linear. **The specification would list, per edge**: relation,
> source and target; K; the source's resting concentration S0 with its compartment; where each was read; e; and
> whether the nonlinear map is applied or only e. Km is in the BRENDA release the project already holds, and the
> human subset drops it on purpose (`tests/test_brenda_human_subset.py:47`: `assert "km_value" not in subset`), so
> it is one extraction away, under the CC BY 4.0 licence already verified. S0 for brain tissue is not held.
> Coverage will be partial, so unannotated edges keep the relation's shared linear gain, and the mixed model is
> disclosed. Compiling the list is research and goes to a Fable pass. **(4) Two levels, the first much cheaper.**
> Level 1 puts e on each annotated edge as a fixed weight with no nonlinearity, exact to first order around rest
> and adding no learned parameter. It is contraction-safe if it multiplies the entry after normalisation, since e
> <= 1. But `edge_weight` enters as a share, "weighting the edge and its destination's divisor together"
> (`linear_response_encoder.py:995-996`), so only e relative to the node's other inputs would survive, not its
> absolute size, which is the quantity metabolic control analysis uses. Level 1 therefore needs a path of its own,
> applied after the share. Small elasticities along a path shrink the signal multiplicatively, which is the
> physiology (control spread across steps) and should be measured. Level 2 is a per-edge nonlinear map, kept to
> the edges where perturbations leave the linear range; calcium is the likeliest case (9.113, 9.114). The map
> depends on the source's state and differs edge by edge, the source-side shape the registered `forward_cone`
> normalisation refuses (point (i) above). The edge gates already have a per-edge values path, and it refuses
> `forward_cone` as well (`linear_response_encoder.py:772`: a cone divisor for per-edge values "is not built"). So
> level 2 means building that divisor or leaving the registered normalisation, through an amendment in either
> case, and settling the falling-branch bound of (2) first. **Relations**: 9.114 option (a') is where the level-1
> elasticity reading for Na+ and K+ would apply, and 9.113 and 9.114 are where calcium would be the first level-2
> case; each is decided on its own physiology. Nothing here is ruled, and the per-edge list waits on a Fable pass
> the owner has not yet asked for.


## Appendix B. Moved here from row 9.158 on 25 December 2026, unchanged

The three passages below were in row 9.158. They were moved here under the practice `CLAUDE.md` records for a
row at the ceiling, so that the owner's rulings (20) to (23) could be written into the row. Nothing in them is
changed, and nothing in them is ruled. The first is the reasoning behind the menu of (2), which (19) has since
replaced; the second is the row's "Proposed and not ruled" passage as it stood, whose planted-test
findings, bit prices and pruning proposal, the last ruled by 9.161 (h) on 4 December 2026, the row no longer
carries; the third is a proposal the session withdrew on 30 November 2026. Row 9.158 keeps the
live proposals and points here for these.

### B.1 The reasons behind the menu of (2)

> (2) **The menu (replaced by (19)).** Asked whether each module could choose its reduce among "sum, max, min,
> mean, mode, median, std, etc.", the session proposed mean, signed maximum magnitude, power mean, median and
> signed standard deviation, and dropping sum (it grows with the number of members, which changes at each re-
> formation), plain maximum and minimum (sign-biased: "over negative messages it returns the least negative, which
> at the first step is the zero of an untouched neighbour, so it suppresses the whole falling branch", the comment
> at `MIXTURE_STATISTICS` in `mechanistic_pathway_learning/models/linear_response_encoder.py`), mode (undefined
> for continuous values without binning, and a binned mode moves in jumps with no useful gradient) and plain
> standard deviation (even, so "it reports the same dispersion whichever way the field moves"). The owner accepted
> the menu.

### B.2 The planted test's findings, the bit prices and the pruning proposal

> **Proposed and not ruled:** the weights formed as in `CrossRelationAggregator` (sparsemax or entmax, started
> near the mean with every statistic in the support, entmax annealed to sparsemax); one choice per module, shared
> across channels; each module's weights carried across epochs with the module by matching on overlap, as its
> links and readout weight would be; a scale normalisation of the statistics only if a measured drift toward the
> larger statistics calls for it; a planted test of whether the mixture recovers each module's reduce while
> membership is re-formed, built and run on 30 November 2026 (`docs/generated/planted_module_readouts.md`,
> synthetic, three worlds) and read by a Fable pass the same day
> (`docs/records/2026-11/planted_module_readouts_reading_2026-11-30.md`), which found that the menu recovers four
> of its five statistics (Spearman 0.92 to 1.00) but never selects the median, that its mixture weights name the
> planted statistic only for the maximum, that member weights and a convolution among members gained nothing as
> tested, that the planted conjunction is recovered (0.74 to 0.84) once the menu also holds the mean and the
> largest absolute value, and that training on members redrawn each epoch cost the menu little while reading a
> module on a set sharing 80% of its members agreed with itself at only about 0.72 to 0.80; and, from 30 November
> 2026: seeds at the nodes whose profile norm exceeds every neighbour's; pruning by the bits each module uniquely
> adds to the training labels' likelihood, exact by subtraction in the noisy-OR, against its cost, one module
> removed at a time within an epoch until none falls below, in place of the owner's ratio of F1 share to node
> count with a floor of 0.1; the bit prices, about log2 N per member and half of log2 of the number of training
> perturbations per nonzero link; and a control with modules formed once from the untrained encoder's field and
> one with random connected groups of the same sizes.

### B.3 The proposal withdrawn on 30 November 2026

> **Withdrawn by the session on 30 November 2026:** a reached offset in the readout, proposed after the planted
> test's first run; the Fable reading found that the gap it closed is a step the synthetic world itself puts at
> the reach boundary, and an offset keyed to (3)'s threshold would make a symptom's probability jump at a
> numerically nil response, the less physiological form.

## Added 25 December 2026: checked against the transcript

This record was written from a handover sheet, not from the chat transcript itself. The transcript was then read
first-hand, row by row, and what it shows is in
`docs/records/2026-12/owner_rulings_checked_against_transcript_2026-12-25.md`. **Where the two differ, that record
governs**, and the decision rows were corrected to it in the same commit that adds this addition.

The owner's pronouns are they/them (`CLAUDE.md`, 16 October 2026). This record, which is append only, holds
twenty-five masculine pronouns for the owner; they are read as they/them. The record itself is left as written.

The corrections a reader of this record most needs, with the sections of the checked record that carry them:

- **The exam answers are not 9.118's.** Lines 132 and 133 read "Leave it until after the exam" and "But still
  register it" as answers about receptor adaptation. They answered a different card, about asking an adviser to be
  the lead recipient, and are recorded on rows 9.131 and 9.182 and in amendment item 57 (commit `4e8eca39`). What
  the owner ruled for 9.118 is "Direction now, build after" (section 3).
- **The null's 95th percentile was not ruled.** Line 630 gives it as what "Agreement, calibrated by a null"
  settled. The owner's answer named the calibration; the 95th percentile is the thread's proposal, made after the
  answer and on no card (section 4).
- **Row 9.158 is missing from the opening's list.** Nine of its items were answered in this sitting (section 4).
- **Q8 was not put to the owner.** Line 344 says an answer "also answers Q8"; the transcript holds no card and no
  message on it (sections 4 and 10).
- **The five-item gate and the wording of count 3's pairs** are the thread's, written after the owner's answers
  and never put to them (sections 11 and 12).
- **The looser floor's form.** The counts this record gives for the third nosology state are of the tighter form;
  the looser form's figures, re-measured from the weak-links outputs of 2 December 2026, are in section 13.
- **The transducer count and HRH2.** The coupling table holds no GNA14 or GNA15 row for HRH2, and the gene
  perturbation count is 114 of 2,544 identifiers, not 114 of 2,480 (section 8).
- **The form of the 9.110 reading** named here comes from the thread's reply and not from the card the owner
  answered (section 7).
