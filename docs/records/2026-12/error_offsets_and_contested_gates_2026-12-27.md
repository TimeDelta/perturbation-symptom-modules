# Error offsets and contested-pair gates under decision 9.191: whether each structure survives the ruling

Class: record. Recorded 27 December 2026. Append only.

**Filing note.** This is a Fable pass for decision 9.191 (research pass on Fable 5.2, `claude-fable-5-2`; no fallback,
no classifier stop), started after the owner answered "Put each to a fable pass please" on the exception list that
ruling leaves open. It was asked two questions that are about how measurement error and contested sources are
represented, not about which value to fix: (a) whether decision 9.154's offset per shared error source is the same
kind of thing 9.191 removes or a different kind, answered from the measurement-error literature as well as the
repository; (b) whether decision 9.122's categorical gate per contested pair is one of "the gates" the ruling keeps
or a separate learned object, answered from the repository and the gate literature. **It finished both blocks.** It
rules nothing, edits no decision row, registration, config or code, and commits nothing. The repository was read at
commit `3eb2d8f4`. The progress log is `error_offsets_and_contested_gates_2026-12-27.progress.md`. The saved pages are
outside git, in `/tmp/fable_9191_ab/pages/` (connector results and Crossref and OpenAlex records) and
`/tmp/fable_9191_ab/pages/reader/` (pages saved by `experiments/read_public_page.py`, each with its address, time and
SHA-256); section 5 lists every one. That folder is a container path and is lost with the container unless a session
moves it.

**Which graph.** Nothing here is a measurement on a graph. The one count of edges (3,795) is quoted from the code's own
docstring for the v5 graph and was not re-taken.

**Wording.** "Compound", "medication" or "treatment" throughout.

**How each claim is marked.** A claim is a quotation from a source (address, saved copy and SHA-256 in section 5), a
reading of the repository (path:line and a short exact quotation), a derivation written out here and marked
**derivation**, an inference marked **inference**, or it is marked **needs further sourcing**. Information from PubMed
Central full texts was retrieved through the PubMed connector; according to PubMed these are Keogh et al. 2020
([DOI](https://doi.org/10.1002/sim.8532)), Stram et al. 2015 ([DOI](https://doi.org/10.1371/journal.pone.0119418)) and
its correction ([DOI](https://doi.org/10.1371/journal.pone.0126041)).

**The two answers, before the working.**

- **(a)** As row 9.154 is written, the offset is the same kind of thing decision 9.191 removes: a value of the
  physiology graph fitted by the symptom labels inside a sourced bound. Fitting a shared, externally constrained
  offset together with downstream data is a recognised practice, but it is sound only under conditions this project
  does not meet (section 1.3). What is different in kind, and survives, is the row's *structure*: one shared term per
  error source with a sourced half-width, used to **propagate** the error and not to learn it. On the inventory of
  12 December 2026, re-checked against this commit, **no value the registered model reads has a sourced half-width of
  the systematic kind**, so nothing that could be built today is lost.
- **(b)** Decision 9.122's categorical gate is the same *kind* of thing as the kept gates, and the built binary gate is
  exactly its two-state case (derivation in section 2.3); decision 9.191's ground does not reach it. It is not the same
  *object*: it is not one of "the edge gates of 9.57 and 9.62" the row names, it is unbuilt and unregistered, the
  hard-concrete relaxation the code uses is binary and cannot express "at most one of k", and it makes one thing
  learnable that the binary gates leave fixed and that 9.191 lists as untouched structure, the sign or relation of a
  contested edge. So it needs the owner's own line in the exception list, and section 2.5 gives the consequence each
  way.

## 1. Block (a): decision 9.154's offset per shared error source

### 1.1 What the row says the offset is

Row 9.154, `docs/open_decisions.md:264`:

- The structure: "one offset per error source moves every value that source supplied, together, within a half-width".
- What it is for: "That structure fits systematic error, a bias shared by everything one method or one laboratory
  measured"; "It does not fit random error, which is independent from value to value and which one shared parameter
  cannot represent."
- How it is set: "this row adds that a measured value now held fixed is learned within its stated error"; "The offsets
  are nuisance parameters: each run reports every offset's fitted value against its half-width, and they are counted
  among the run's learned parameters."
- Its bound: "The bound is soft and scaled by reliability, as 37g's soft bounds are".
- Its own claim to be different: "The offsets represent the measurement, not a numerical convenience".
- Its state: "Not built: it is built with 37g"; the grouping rule `[R 9]` "is the owner's to rule"; "Recorded 27
  November 2026 without the owner having read the row".

Decision 9.191, `docs/open_decisions.md:301`, gives the ground of the removal as the owner's own, in two parts: that
"learning a measured value inside bounds would spend a parameter to move away from the measurement" (recorded in
9.170), and that a suggestion of theirs is read "as specifying, not learning" because they are "not going to be
suggesting learning that many extra things in an already data-sparse setting".

Row 9.170, `docs/open_decisions.md:280`, already applied the first part to a measured point value two days before
9.191: 9.167's sourced saturation constants "**stay unlearned**, a sourced value being more than a bound, so learning
a measured value inside bounds would spend a parameter to move away from the measurement".

**Reading.** The row's sentence "a measured value now held fixed is learned within its stated error" and 9.170's
"learning a measured value inside bounds" describe the same act. The row's claim to difference rests on what the
offset *represents* (a property of the method). What 9.191 and 9.170 object to is what the value is *fitted by* (the
labels) and what it is *moved away from* (the measurement). The two are separable: the half-width is sourced from the
measurement; the fitted position inside it is not. Sections 1.2 and 1.3 test whether the literature treats a
label-fitted position inside a measurement's error as a measurement-science act.

### 1.2 What the measurement-error literature says a correction for systematic error is estimated from

**The error model.** Keogh et al. 2020 (STRATOS guidance, Part 1; full text) give the model the row describes, a
measurement with a location and a scale bias: "X\* = α_0 + α_X X + U" (the equation as rendered here; the
saved text prints it "X^\*^=α_0_+α_X_X+U"), then "This model describes a situation where the
observed measurement includes both random error (U, with mean 0 and independent of X) and systematic error", with α_0
"location bias" and α_X "scale bias". The row's offset on the logarithm of the unbound fraction is α_0 on the log
scale, shared across the values of one source.

**Where its parameters come from.** The same paper: "To adjust estimates and hypothesis tests for the effects of
measurement error, one needs information on the measurement error model and its parameters"; the adjustments "usually
require data from ancillary studies that investigate the measurement error"; and it classes those studies as
"validation studies, calibration studies, and replicates studies", in each of which a second measurement of the same
quantity is taken. The outcome is not on that list.

**The one place the outcome is allowed to identify error parameters, and its condition.** The same paper, on a binary
covariate with two replicates "observed simultaneously with the binary outcome Y": "the information regarding the
relationship between X and Y can be used to identify the necessary parameters, but this method has not been observed
to perform well when this relationship is weak[97]." So the practice exists, it leans on the outcome model, and its
recorded weakness is the case of a weak relation between the mismeasured quantity and the outcome.

**The condition on the error itself.** The same paper: "When the error contains no extra information about Y, we call
the error non-differential", and "the effects of non-differential error are easier to correct than the effects of
differential error". This is the independence the brief asks about. **Inference:** it is the one condition this
project plausibly meets, since a dialysis or ultrafiltration error in a binding study was made without reference to a
symptom label; nothing read here tests it.

**Metrology says the same of a correction.** The GUM (JCGM 100:2008; a guide of eight international bodies, not a
refereed article, so cited here only beside Keogh et al.), clause 3.2.4: "It is assumed that the result of a
measurement has been corrected for all recognized significant systematic effects", and in its example the quantities
"used to estimate the value of the correction ... are obtained from other measurements". Clause 3.2.3, NOTE: "The
uncertainty of a correction applied to a measurement result to compensate for a systematic effect is not the
systematic error ... It is instead a measure of the uncertainty of the result due to incomplete knowledge of the
required value of the correction." And clause 5.2.4 holds the row's structure exactly, as a way to *propagate*: two
inputs corrected with one thermometer "could be significantly correlated", and "if Xi and Xj in this example are
redefined to be the uncorrected quantities and the quantities that define the calibration curve for the thermometer
are included as additional input quantities with independent standard uncertainties, the correlation between Xi and
Xj is removed." That is one shared term per error source, carried with its own uncertainty into the result; its value
comes from the calibration, not from what the result is later used to predict.

**Shared error in an exposure, in a field that has to live with it.** Stram et al. 2015 (full text; radiation dose
reconstruction, where many subjects' doses share uncertain determinants) summarise the known effects of an error
shared across subjects, and all four concern the *uncertainty* of the downstream estimate, not a way to learn the
shared error from the outcome: "Ignoring shared error in the dosimetry system does not affect the asymptotic size of
the test of the null hypothesis"; "Ignoring shared dosimetry error while constructing confidence intervals will
result in confidence intervals that are too narrow." The dose system they describe represents shared and unshared
uncertainty "by means of repeated realizations of dose based on a Monte Carlo calculation in which uncertain
parameters were given uncertainty distributions", which is propagation. (Its published correction renumbers two
equation references and changes none of this.)

**Where fitting a shared offset together with the main data *is* the standard practice.** Pinto Pinoargote et al.
2024 (EPJC; read in the authors' arXiv copy, not the version of record) describe the profile-likelihood fits of
high-energy physics: each source of systematic uncertainty r has a nuisance parameter α_r that shifts every
measurement it touches, and "Knowledge of the systematic uncertainty r is obtained from an auxiliary measurement".
The fit "yields the estimated value for α_r". They also recall that this is one of two equivalent forms: "Sources of
uncertainty can be entirely encoded in the covariance matrix of the measurements (the "covariance representation"),
or parameterised using nuisance parameters (the "nuisance parameter representation"). The equivalence between the
approaches is recalled". So row 9.154's design has a real precedent, and in that precedent a fitted shared offset
with an external constraint and a propagated shared covariance are, in the Gaussian regime, the same analysis.

**What that precedent presupposes: the model that turns the corrected input into the outcome is right.** The
calibration literature on mechanistic simulators is direct about what happens otherwise. Brynjarsdóttir and O'Hagan
2014 (abstract; the article is closed): "an analysis that does not account for model discrepancy may lead to biased
and over-confident parameter estimates and predictions. The challenge with incorporating model discrepancy in
statistical inverse problems is being confounded with calibration parameters, which will only be resolved with
meaningful priors." Arendt, Apley and Chen 2012 (abstract): "One of the main challenges in model updating is the
difficulty in distinguishing between the effects of calibration parameters versus model discrepancy ... In some
instances, identifiability is achievable under mild assumptions, whereas in other instances, it is virtually
impossible." And Bayarri, Berger and Liu 2009 (abstract; author order as Crossref gives it) name the general hazard
and the remedy's family: "When one or more of the sources of information are suspect (e.g., if the model assumed for
the information is viewed as quite possibly being significantly flawed), there can be a concern that Bayes theorem
allows this suspect information to overly influence the other sources of information." Their remedy,
"modularization", was read in the abstract only; that it consists of stopping the suspect module from updating the
other is **needs further sourcing** (Project Euclid answered the reader with a check that the visitor is human;
section 5).

### 1.3 The conditions, and whether this project meets them

Put together, fitting a shared offset to downstream data is sound when all of the following hold. Each is tied to
the source it comes from; the list as a whole is this pass's synthesis (**inference**), not a quotation.

| # | Condition | Source | Does the project meet it? |
| --- | --- | --- | --- |
| 1 | The offset has an external constraint of the right kind: a sourced measure of the *shared, systematic* error of that method or laboratory | Pinto et al. ("obtained from an auxiliary measurement"); Keogh et al. (ancillary studies); GUM 3.2.4 ("obtained from other measurements"); row 9.154's own condition (1) | **Not today.** The method-comparison pass of 12 December: "For no quantity did this pass find a method-comparison study that meets all three conditions for the values the graph actually holds" (`docs/records/2026-12/method_comparison_half_widths_2026-12-12.md:87-88`). The spreads that sources *do* state with a value are the other kind: the inventory finds that "only nalmefene's names its kind (a coefficient of variation)" (`..._inventory.md`, section 4 (b)), and that record classes within-laboratory replicate scatter as "the random kind the row excludes" |
| 2 | The error is non-differential: it carries no information about the outcome beyond the true value | Keogh et al. | **Plausibly** (inference, section 1.2) |
| 3 | The model from the corrected input to the outcome is right apart from the offset; otherwise the offset absorbs the model's own error | Brynjarsdóttir and O'Hagan; Arendt et al.; Bayarri et al. | **No.** The model between a binding value and a symptom label is the thing under test, and it has a second learnable on the same path that the offset is confounded with by the project's own analysis: a gate and a parameter on one edge are "parallel to first order" (row 9.170). Decision 9.191's own recorded risk is that such signal "moves to the edge gates". An offset fitted beside the gates is the same confounding seen from the other side |
| 4 | The relation between the mismeasured input and the outcome is strong enough to carry the identification | Keogh et al. ("has not been observed to perform well when this relationship is weak") | **No**, on the repository's own statements: row 9.122 records "labels already too sparse to move most single choices", and the owner's standing words are "an already data-sparse setting" (`CLAUDE.md`, Modelling) |
| 5 | The offset is shared by several values; an offset that moves one value is a learned value under another name | The row's own definition ("moves every value that source supplied, together"); GUM 5.2.4 | **Not for the values that qualify.** Section 1.4: the four values in tables any code reads come from four different sources, so each offset would move one value, which is amendment item 37g's form ("learned ... inside their clamps") and is what 9.191 removes |

Conditions 3 and 4 are the answer to the brief's question. The practice does not need the outcome to be independent
of the *bias* in a way symptom labels are not (condition 2 is plausibly fine); it needs the outcome *model* to be
trustworthy and informative enough that a pull on the offset means "the measurement was biased" and not "the model
is wrong here". For a model whose edges are themselves being opened and closed by the same labels, that reading is
not available.

### 1.4 How many values would actually take an offset

From `docs/records/2026-12/method_comparison_half_widths_2026-12-12_inventory.md` (Opus, 12 December 2026, at
`4a0b3c72`), re-checked here against `3eb2d8f4` where marked:

- "**Values with a stated spread, in all: 71.** 67 are the mouse unbound fractions of
  `configs/kalvass2007_table2.csv`, which no code reads. The other 4 are in tables the code reads: 3 human plasma
  unbound fractions from labels and the HCN permeability ratio."
- **The 67**: still unread. `grep -rn kalvass2007 --include=*.py .` at this commit finds no reader (one bibliography
  key in a records script).
- **The 3 label values**: `configs/drug_label_protein_binding.csv:73` (nalmefene, "45% (CV 4.1%)"), `:119`
  (zaleplon, "approximately 60%±15%"), `:123` (zolpidem, "92.5 ± 0.1%"). The inventory: "the exposure table that
  holds the plasma values enters no model input today"; at this commit `grep -rln "drug_exposure\|exposure_table"
  --include=*.py` finds files under `experiments/` only, none under `mechanistic_pathway_learning/`. Three labels,
  three sources; nalmefene's sentence names its method (ultrafiltration), the other two do not.
- **The 1 permeability ratio**: HCN, `mechanistic_pathway_learning/graph/membrane_potential.py`,
  `MIXED_PORE_PERMEABILITIES`, "Macri et al. 2012, P_Na/P_K 0.35"; the inventory records the source's "0.35 +/- 0.02
  (n = 12 cells)", "the kind of plus-minus not stated". **Changed since the inventory:** it wrote that this table is
  read by "`pores_and_clamped_pools` only", which was then not the registered build; `configs/registered_rules.json:85`
  now registers `pores_and_clamped_pools`, "switched from computed_from_the_pools on 13 December 2026". So this one
  value is read by the registered build today. A spread over 12 cells is scatter across cells (**inference** from "n =
  12 cells"), not a bias shared across values, and one value has nothing to share an offset with.
- **Borrowed half-widths**: none. The record's option A is "no borrowed half-widths in the 37g build"; its option B,
  the one candidate, "cannot be built until `[R 9]` says how such values group", and "one offset for the whole
  collation would be a single learned parameter moving 125 values together, which is a strong claim about a
  collation". Its section 4 reads the plasma-binding method bias as "compound-dependent wherever a figure was read",
  which is the case where one shared offset misdescribes the error.
- **Excluded by the row itself**: the 86 affinities (37g learns them inside clamps; "takes no offset in addition"),
  which decision 9.191 now places under the ruling in their own right.
- **Not countable**: the registered placeholders `[P 3]` to `[P 18]` are not in any config (inventory, section 5).

**So the count is: 71 values carry a stated spread; 4 are in a table any code reads; 1 is read by the registered
build; and for 0 of them is the stated spread established as a systematic, shared error with a kind (standard
deviation or interval) the row's condition (3) can scale.** As things stand the offsets of 9.154 would be either zero
parameters or up to four single-value learned parameters, each of them a measured point value moved by the labels.

### 1.5 Is it the same kind of thing 9.191 removes?

**Yes, as written; and the part that is different in kind does not need to be learned.**

- *Same*, on the ruling's own ground. The offset is a parameter of the physiology graph, "counted among the run's
  learned parameters", fitted by the labels, that moves a measured value inside a bound. Row 9.170 already holds, for
  a measured point value, that this "would spend a parameter to move away from the measurement". The case is if
  anything stronger than for 37g's affinities, where the source gives a range and no point.
- *Not different by being "about the method".* The measurement-science literature read here estimates a method's
  bias from measurements of the same quantity (validation, calibration, replicates, inter-method comparison) and then
  either corrects with it or carries its uncertainty. The one tradition that fits a shared offset jointly with the
  main data does so under a model of those data that is trusted, and treats the form as equivalent to propagating a
  covariance. A position inside the half-width chosen by symptom labels through an unvalidated mechanistic model is
  not a measurement of the method's bias; under conditions 3 and 4 it is a place for the model's own error to go.
- *Different, and kept:* the grouping. That errors of one method or one laboratory are shared, and should move
  together and not independently, is a statement about the measurement that needs no learned parameter. It is the
  GUM's 5.2.4 and the "covariance representation", and the registration already has the owner's words for it in item
  37j: "The range shouldn't JUST be recorded. It needs to be included as either bounds on a learned param or
  propagated through a calculation" (`docs/preregistration.md:3408-3409`). Decision 9.191 closes the first branch;
  the second stands.

### 1.6 Recommendation for block (a), with its cost

**Place 9.154's offsets under decision 9.191: none is learned. Keep the row's structure as a propagation rule**: where
a source states a spread of the systematic kind for values the model reads, the values that share that error source
are shifted together, by draws from the sourced half-width, in the runs that report sensitivity, and the labels never
set the shift. This is the same treatment the coordinator session proposed for the other blocks ("any sourced spread
propagated instead of learned"), so 9.154 needs no separate machinery.

What it costs the owner:

- **Learned parameters: none added.** As written the row adds one per error source.
- **Nothing built is undone.** The row is "Not built".
- **What is given up:** the chance that the fit corrects a biased measurement. Today that is given up for at most one
  value in the registered build (the HCN ratio) and three in a table no model reads, none of which has a spread
  established as systematic. If a qualifying half-width is sourced later, the propagation rule uses it without a new
  ruling.
- **`[R 9]` (what counts as one source) can wait.** It was needed before the build to define the learned parameters;
  under propagation it is needed only when the first qualifying half-width exists. The owner does not have to rule it
  for the exception list or for charts 12a and 12b: the block contributes zero to the count either way.
- **One open point for the owner, not a recommendation:** the row was recorded "without the owner having read the
  row", and its first sentence is the owner's own proposal of "parameters that soak up parts of measurement error".
  If the owner wants that kept as a learned exception, the literature's conditions say where it would be defensible:
  only for an error source that supplies several values the model reads, with a half-width from a method-comparison
  study, on a part of the model that is not gated. No value meets that today, so the exception would be empty until
  one does.

**Not established by this pass** (needs further sourcing): whether any of the registered placeholders `[P 3]` to
`[P 18]`, once curated, will carry a systematic half-width shared across several values; and the full texts of
Brynjarsdóttir and O'Hagan 2014, Arendt et al. 2012 and Bayarri et al. 2009, of which only the abstracts were read.

## 2. Block (b): decision 9.122's categorical gate per contested pair

### 2.1 What the kept gates are, from the code

`mechanistic_pathway_learning/models/edge_gates.py` states both kinds in its docstring and builds both:

- Kinds: `EDGE_GATE_KINDS = ("soft", "hard_concrete")` (line 59).
- Soft (decision 9.57): "Each gated edge e carries a gate g_e = sigmoid(theta_e) in (0, 1) that multiplies the edge's
  weight" (line 3); class `EdgeGates`, "One logit per gated edge" (line 108).
- Hard (decision 9.62 (e)): "HardConcreteEdgeGates asks whether an edge is there, a yes-or-no fact, and lets a gate be
  exactly 0 or exactly 1" (lines 24-25); one `log_alpha` per gated edge (line 165); "the read-out is binary: an edge
  is open when q_e >= 1/2" (line 35).
- What a gate is not: "What a gate is not: a transmission magnitude ... the edge's own weight (a conductance share, a
  mechanism magnitude) is untouched by the prior" (lines 14-17).
- The cost: "KL(Bernoulli(q_e) || Bernoulli(pi_e)) ... a cost of log((1 - pi)/pi) nats per open edge less the gate's
  entropy" (lines 33-34); in the binary pass, `cost = lambda z: -(z * torch.log(prior) + (1.0 - z) *
  torch.log1p(-prior))` (line 229), which is minus the log of the prior probability of the state the gate is in.
- What it cannot do: change a sign. `mechanistic_pathway_learning/graph/edge_evidence.py:497`: "a label's sign is one
  no gate can flip". Row 9.57: "the rewiring keeps each prior at its edge position, as it keeps the signs".

So a kept gate is: one learnable logit per evidenced edge, outside the physiology graph's own values, two states
(open, closed), priced by its evidence prior, choosing only whether a fixed, signed edge is present.

Two of the owner's statements in row 9.170 place the gates outside the physiology graph: "as for the gate logits,
those aren't part of the physiology graph", and "there shouldn't be any logits in the base physiology graph. only in
the readout head". Decision 9.191 reaches "Learnable values of the physiology graph" and lists as untouched "fixed
structure: the signed adjacency, the forward-cone divisors, 9.167's sourced saturation constants and the
stoichiometric coefficients".

### 2.2 What 9.122's gate is, from its row

Row 9.122, `docs/open_decisions.md:242`:

- Its unit and states: "a contested (source node, target node, relation) takes one categorical gate whose states are
  absent plus each distinct thing the sources assert (a sign, or a different relation)".
- At most one: "absent is always a state, since contradicting sources can both be wrong".
- Its cost and its relation to the kept gates, as put to the owner and accepted: "It extends the hard gates of 9.62
  (e), which already charge log((1 - pi)/pi) nats per open edge, from whether an edge is there to which of several
  competing claims is there, and naming one of k states costs minus the log of its prior, so the choice is a code
  length."
- Its priors: "each state's prior comes from the tiered, deduplicated claim counts behind it, as 9.57 builds edge
  priors".
- Its scope: "one choice for all cell classes, a numerical compromise recorded with its justification".
- Its standing: "the gate is an exploratory arm like 9.57's, the registered model unchanged" (8 November); then "to
  become part of the registered model, by an amendment of its own" (20 November), "drafted, not registered".
- Its scale, from the code's record: `mechanistic_pathway_learning/graph/sign_evidence.py:22-23`, "They state
  opposite signs for 3,795 regulation edges of the v5 graph, and the sign the graph stores is OmniPath's consensus
  between them."

It is not built. `grep -rni "9\.122\|categorical\|contested" --include=*.py` at `3eb2d8f4` finds no model code for
it: the hits are a test of the evidence-family table (`tests/test_edge_evidence.py:36`), a `contested` column on edge
evidence and label priors, and unrelated uses of the word. `docs/study_sheet.md:239` draws it as "decision 9.122
ruled 8 Nov 2026, not built".

The owner has themself called it a gate of the same family. Amendment item 37i, `docs/preregistration.md:3350`, quotes
them on the per-medication sodium-channel gates: "I mean force it to choose one like the categorical gates"; the
registered form there is "a hard yes-or-no gate of the kind decisions 9.57 and 9.62 (e) build" (`:3357-3358`), and
"The gates enter the registered model with the gates of decision 9.122" (`:3362-3363`).

### 2.3 Same object with more states, or two things?

**The same kind of thing; the binary gate is exactly its two-state case; but not the same object in the build, and
not the same in what it makes learnable.**

**Derivation (the two-state case).** Take 9.122's gate on a pair with one asserted claim. Its states are {absent,
claim}, with prior probabilities 1 − π and π. By the row, naming a state costs minus the log of its prior: −log(1 − π)
for absent, −log π for the claim. The cost of having the claim open rather than absent is −log π + log(1 − π) =
log((1 − π)/π). That is the per-open-edge cost of decision 9.62 (e) ("ln((1−π)/π) nats") and of the built binary pass
(`edge_gates.py:229`, whose cost of state z is −[z log π + (1 − z) log(1 − π)]). So every binary edge gate is a
categorical gate of 9.122 with k = 1, and 9.122's gate adds states to it, not a new kind of quantity. Checked: at π =
0.9, the prior of a curated signalling edge at unit strength (`configs/edge_prior_tiers.csv:2`), both give
log(0.1/0.9) = −2.197 nats for opening, so closing costs 2.197 nats, the "2.2 nats" row 9.62 gives for closing a
curated edge.

**What is the same.**

| | Kept edge gate (9.57, 9.62 (e)) | 9.122's gate |
| --- | --- | --- |
| What it is a fact about | whether an edge exists | which of the sourced claims about a pair holds, or none |
| Where its learnables sit | gate logits, "not part of the physiology graph" | gate logits of the same standing (its row: "extends the hard gates") |
| Its price | minus log prior of its state, from evidence tiers | "minus the log of its prior", priors "as 9.57 builds edge priors" |
| A value moved inside a sourced bound? | no | no: every state is something a source asserts, or absent |
| Read-out | binary, exact | one state, exact |

On the ground of decision 9.191 this is decisive for *kind*: the ruling removes learnable values of the physiology
graph that a source bounds, because learning one moves away from a measurement. A categorical gate has no measured
value to move away from; its alternatives are the sources' own contradicting claims, and it is priced as a code
length. It is on the gates' side of the line.

**What is different.**

1. **It is not named by the exception.** Row 9.191's exception is "the edge gates of 9.57 and 9.62"; the owner's words
   were "I meant except for the gates". The row's "Related, decided one by one" list names 9.57 and 9.62 as "the gates
   kept" and does not name 9.122. `docs/records/2026-12/learnable_graph_parameters_2026-12-27.md` does not mention
   9.122 at all (no match for "9.122" in the file). Whether "the gates" covers a gate that did not exist in code when
   the owner spoke is the owner's to say.
2. **It makes the sign or relation of a contested edge a choice of the fit.** Under the binary gates the sign is
   fixed: "a label's sign is one no gate can flip" (`edge_evidence.py:497`), and for the 3,795 disputed regulations
   "the sign the graph stores is OmniPath's consensus" (`sign_evidence.py:22-23`). Under 9.122 the states are "absent
   plus each distinct thing the sources assert (a sign, or a different relation)". Decision 9.191 lists "the signed
   adjacency" among the "fixed structure" that is "unlearned already and ... untouched". With 9.122 built, that
   sentence is no longer true for the contested pairs. This is the one respect in which 9.122 enlarges what is
   learned, beyond what the kept gates learn.
3. **It has more free parameters per pair. Derivation:** a gate with absent plus k claims has k + 1 state
   probabilities summing to one, so k free logits; a binary gate has 1. For a pair whose sources assert two opposite
   signs, that is 2 against 1. On the code's own figure of 3,795 such regulation edges on v5, the categorical gates
   would hold up to 7,590 free logits where binary gates on the same edges hold 3,795, before the row's context
   reading splits any pair and before its identifiability screen removes any. The figure is an upper bound from a
   count the row itself says was "not measured anew".
4. **The built relaxation does not cover it.** Louizos, Welling and Kingma 2018 (arXiv copy read; ICLR 2018) define
   the gates as binary: "z_j ∈ {0, 1} ... the z_j correspond to binary "gates" that denote whether a parameter is
   present", and their hard concrete rests on the binary concrete chosen for "its close ties with Bernoulli r.v.s".
   The word "categorical" occurs once in the paper, in its reference list, in the title of the work it cites for
   the concrete distribution ("Categorical reparameterization with gumbel-softmax", Jang, Gu and Poole, arXiv
   1611.01144, 2016); its text builds no gate of more than two states. Its only grouping device runs the other way: "simply share the
   gate between all of the members of the group" (section 2.4), which ties several parameters to one yes-or-no and is
   what item 37i's one-gate-per-medication uses. "At most one of k" is a constraint across states that independent
   binary gates cannot express (two could open together), so 9.122 needs its own module and a relaxation over k + 1
   states. Which one is **needs further sourcing**: Louizos et al. cite "Maddison et al. (2016); Jang et al. (2016)"
   as the origin of the concrete distribution; neither was read here (both are cited by them as arXiv preprints of
   2016, so each needs its peer-reviewed version found before it is cited), and the binary pass's flip-effect proxy
   gradient (`flip_effect_estimates`, `edge_gates.py:277`) would also need a version for moves between states.
5. **Its standing differs.** The edge-gate arms as built "are not part of the registered model"
   (`docs/study_sheet.md:255`); 9.122's gate is ruled to enter the registered model by an amendment that is drafted
   and not registered, and item 37i's registered per-medication gates wait on it.

### 2.4 The answer to the question asked

9.122's categorical gate is **a gate in the sense of the exception, by kind**: the kept binary gate is its two-state
case, its learnables are gate logits outside the physiology graph, and decision 9.191's ground (a measured value moved
inside its bound) does not describe it. It is **not one of the gates the row names, and not the built object with a
parameter changed**: it is a separate, unbuilt module that would add free logits and would make the contested signs
learnable. So the exception as recorded neither clearly keeps it nor removes it, and the owner's line is needed.

### 2.5 The consequence each way

**If the owner's "the gates" includes it (kept).**

- 9.122's rulings of 8 and 20 November stand, and so does item 37i's sentence that its gates "enter the registered
  model with the gates of decision 9.122".
- The amendment owed under 9.191 ("registering which parameters are learned") names two gate families: binary
  presence gates, and categorical gates on contested pairs.
- Row 9.191's sentence that "the signed adjacency" is untouched fixed structure gains an exception: on a contested
  pair, the sign or relation is chosen by the fit among the sourced claims.
- Charts 12a and 12b: the categorical gates are a block of their own, up to k logits per contested pair (2 per
  two-sign dispute; an upper bound of 7,590 on the code's count, against 3,795 as binary gates), final only after
  the context reading and the screen, which run after the folds are drawn. The chart can state the rule and the
  bound; it cannot state a final count before then.
- The risk 9.191 records, that the removed parameters' signal "moves to the edge gates", is larger here: a binary
  gate can answer a wrongly fixed constant only by closing an edge, a categorical gate can also reverse one. The
  planted check the session proposed for the binary gates should include a contested pair. 9.122's own guards bear
  on this and are already ruled: "the report separates the choices the data moved from those the prior made, against
  a permuted-prior control", and the screen fixed before the fit.

**If it does not (removed, or left as an exploratory arm).**

- Contested pairs keep the stored sign under a binary gate. "Contradicting sources can both be wrong" is still
  expressible (the gate closes); "the other source is right" is not, so the fit can never choose the claim the graph
  did not store. For the 3,795 disputed regulations that stored sign is a consensus between two releases of one
  resource, not a measurement.
- 9.122's ruling of 20 November (registered model) is reversed, or narrowed back to its 8 November form ("an
  exploratory arm like 9.57's"), which leaves the confirmatory model without it.
- Item 37i's registered sentence tying its gates to "the gates of decision 9.122" and to "its identifiability
  screen" needs an amendment of its own, since the per-medication gates are registered.
- The chart count is lower by the block above, and nothing built is undone, since nothing of 9.122's gate is built.

### 2.6 Recommendation for block (b), with its cost

**Keep it, and say so in the row: the exception reads "the edge gates of 9.57 and 9.62, and the categorical gates of
9.122 that extend them".** The reasons are the ones the ruling itself gives. Its ground is against moving a measured
value by the labels, and a contested pair has no measured value: fixing it means a session or a database picking one
of two contradicting sources, which is the arbitrary choice 9.122 was ruled to remove. And the gate is the kept
object's own generalisation, by the derivation in 2.3.

What it costs the owner:

- **One sentence of ruling**, and the correction of 9.191's "signed adjacency ... untouched" to except contested
  pairs.
- **Learned parameters: more gate logits, none in the physiology graph.** At most one extra free logit per asserted
  claim beyond the first, on contested pairs only; the number is not final until after the fold draw.
- **A build that the binary code does not give for free**: a (k + 1)-state relaxation, its prior term, and a
  between-state version of the binary pass. That is engineering, and the choice of relaxation needs a source.
- **A sharper version of the absorption risk**, to be covered by adding one contested pair to the planted check.

If the owner prefers the fewest learnables for the confirmatory model, the alternative that loses least is 9.122's
own first form: the categorical gate as an exploratory arm beside the registered model, as the binary edge-gate arms
are today. That costs the amendment to item 37i named above.

## 3. What this pass did not do

- It did not read the full texts of Brynjarsdóttir and O'Hagan 2014 (closed), Arendt, Apley and Chen 2012 (closed),
  Bayarri, Berger and Liu 2009 (the publisher's host answered with a check that the visitor is human), Kennedy and
  O'Hagan 2001 or Tuo and Wu 2016; for the first three the abstract was read and is what is quoted, and nothing is
  asserted from the last two.
- It did not read the version of record of Pinto Pinoargote et al. 2024: the publisher's robots file answered 503
  twice, which is transient and not a refusal, and the request is owed again. The quotations are from the authors'
  arXiv copy.
- It did not verify any licence as a licence step (that runs on Opus); section 5 records what was met while reading.
- It did not re-take the count of disputed regulations on a graph, and did not read the drafted amendment for 9.122,
  which was not found under `docs/drafts/` by name.
- It did not test conditions 2 to 4 of section 1.3 by measurement; they are read from the literature and from the
  repository's own statements.

## 4. Entries owed in docs/references.bib

Already held (checked by `grep` at `3eb2d8f4`): `keogh2020stratos` (line 18435); Louizos, Welling and Kingma 2018
(line 318, whose note records two full-text versions read). To be built on Opus from the records named, as `CLAUDE.md`
"Papers are added to `docs/references.bib`" asks; each note should say what was read:

| Work | Identifier | Index to take fields from | What was read |
| --- | --- | --- | --- |
| Stram DO et al. 2015, "Shared dosimetry error in epidemiological dose-response analyses", PLoS One 10(3):e0119418; correction PLoS One 10(5):e0126041 | PMID 25799311, PMC4370375, doi 10.1371/journal.pone.0119418; correction PMID 25946218, doi 10.1371/journal.pone.0126041 | PubMed, confirmed against Europe PMC | full text and the correction, through the PubMed connector |
| Brynjarsdóttir J, O'Hagan A 2014, "Learning about physical parameters: the importance of model discrepancy", Inverse Problems 30:114007 | doi 10.1088/0266-5611/30/11/114007 | Crossref, confirmed against OpenAlex | abstract only (Consensus and OpenAlex renderings agree; Crossref holds none) |
| Arendt PD, Apley DW, Chen W 2012, "Quantification of model uncertainty: calibration, model discrepancy, and identifiability", Journal of Mechanical Design | doi 10.1115/1.4007390 | Crossref, confirmed against OpenAlex | abstract only (Crossref and Consensus renderings agree). The Crossref record's licence entries point at Wiley addresses for an ASME journal: a discrepancy to record, not settled here |
| Bayarri MJ, Berger JO, Liu F 2009, "Modularization in Bayesian analysis, with emphasis on analysis of computer models", Bayesian Analysis 4(1) | doi 10.1214/09-BA404 | Crossref, confirmed against OpenAlex | abstract only (Crossref). Author order differs between what indexes show and may differ on the paper: to be confirmed from the article |
| Pinto Pinoargote AE et al. 2024, "Uncertainty components in profile likelihood fits", European Physical Journal C | doi 10.1140/epjc/s10052-024-12877-5; arXiv 2307.04007 | Crossref, confirmed against OpenAlex | the arXiv copy in full for the passages quoted; the version of record not yet read |
| JCGM 100:2008, "Evaluation of measurement data: Guide to the expression of uncertainty in measurement" (GUM 1995 with minor corrections), first edition 2008, corrected version 2010 | doi 10.59161/JCGM100-2008E | the BIPM's own page; not a journal article | clauses 3.2.3, 3.2.4, 5.2.4 from the BIPM's PDF. Review status not stated: never cited alone |

Not owed (named in the text, nothing asserted from them): Kennedy and O'Hagan 2001; Tuo and Wu 2016; Wu, Shirvan and
Kozlowski 2019; Plummer 2015; Maddison et al. and Jang et al. as cited by Louizos et al.

## 5. Sources read, saved copies and SHA-256; sources that failed

All under `/tmp/fable_9191_ab/pages/`. Read 27 December 2026.

| Source | Address or route | Saved as | SHA-256 |
| --- | --- | --- | --- |
| Keogh et al. 2020, full text | PubMed connector, PMC7450672 | `pubmed_PMC7450672_keogh2020.json` | fa740368539a660d4d6eaa44fbe45a2d662e78b2348578bf26d0e92b69798b7b |
| Stram et al. 2015, full text | PubMed connector, PMC4370375 | `pubmed_PMC4370375_stram2015.json` | 06750bb2e6283833eb325049f2b715c47d59ed657e9fbc7cf5c251be5a3e67c0 |
| Stram et al. 2015, correction | PubMed connector, PMC4422742 | not saved to a file; its text is quoted in the progress log, step 15 | - |
| Brynjarsdóttir and O'Hagan 2014, abstract | `https://api.openalex.org/works/doi:10.1088/0266-5611/30/11/114007` | `openalex_brynjarsdottir2014.json` | b1868e939c76355c45160b53e919ee0e6e2db2a29ede28a7f8689589ec44ea4b |
| the same, Crossref record | `https://api.crossref.org/works/10.1088/0266-5611/30/11/114007` | `crossref_10_1088_0266-5611_30_11_114007.json` | 14bef5f5da52c070de068fe7a6cd998f3242acb71a5ff1551397928555908b74 |
| Arendt et al. 2012, abstract | `https://api.crossref.org/works/10.1115/1.4007390` | `crossref_10_1115_1_4007390.json` | 546a9a1343399b40bd7fe2b80fdfd1cfd44ef226140a06d402708deb5b55614e |
| Bayarri et al. 2009, abstract | `https://api.crossref.org/works/10.1214/09-BA404` | `crossref_10_1214_09-BA404.json` | 4fb433af37e3b62dd38cb619cc39997e914894afcf43928f3c5a9e490d4a57a3 |
| the same, OpenAlex record | `https://api.openalex.org/works/doi:10.1214/09-BA404` | `openalex_liu2009.json` | 29a51c4ead270fae35fe8c980c4dbcd41ff967dc80e35f77d035a6a8487bc984 |
| Pinto Pinoargote et al. 2024, arXiv record | `https://arxiv.org/abs/2307.04007` | `reader/930208404afb0a36.html` | 930208404afb0a36a1453c5a44cb12833e964be29477143258349880d47cc643 |
| the same, arXiv PDF | `https://arxiv.org/pdf/2307.04007` | `reader/3fa7e8da3d105f04.pdf` | 3fa7e8da3d105f040ace5799b6d89f7ce3e173a6ddb75661741f511fe20dcac4 |
| the same, Crossref record | `https://api.crossref.org/works/10.1140/epjc/s10052-024-12877-5` | `crossref_10_1140_epjc_s10052-024-12877-5.json` | 10024c63eca80e5bfbf1c346237cb7595b59ead3aa185d6219b26abe2df18acc |
| GUM, the BIPM's page | `https://www.bipm.org/en/doi/10.59161/JCGM100-2008E` | `reader/b88e2035249f31a0.html` | b88e2035249f31a0fd2b2ff9381deb86c91a0f69ab8aee850f2cc03a8724575b |
| GUM, PDF | `https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf/cb0ef43f-baa5-11cf-3f85-4dcd86f77bd6` | `reader/41bbf068fbc0d798.pdf` | 41bbf068fbc0d7986c98691b2d1af6680cb3044f6a1a89b3560933ed9ef9626c |
| Louizos, Welling and Kingma 2018, arXiv PDF | `https://arxiv.org/pdf/1712.01312` | `reader/604b978bb12d7d5f.pdf` | 604b978bb12d7d5f07c6188df091f32efc28319b06d14b8e54dba013d25abfb8 |
| Crossref records, other (Keogh; Stram; Kennedy and O'Hagan; Tuo and Wu; Wu et al.; Plummer) | `https://api.crossref.org/works/<doi>` | `crossref_<doi>.json` | in the progress log, step 14 |

**Consensus.** Three searches on 27 December 2026 supplied the abstracts of Brynjarsdóttir and O'Hagan 2014 and Arendt
et al. 2012 first; each quotation taken from them was checked against a second rendering (OpenAlex and Crossref, the
rows above) and matches word for word. No Consensus full text was used.

**Licences met while reading (recorded, not verified as a licence step).** Crossref entries: Stram et al. 2015,
version of record, `creativecommons.org/publicdomain/zero/1.0/`, start 23 March 2015. Pinto Pinoargote et al. 2024,
version of record, `creativecommons.org/licenses/by/4.0`, start 10 June 2024; the arXiv copy that was read carries CC
BY-NC-ND 4.0 on its page. Keogh et al. 2020, version of record, Wiley's terms, start 3 April 2020. Brynjarsdóttir and
O'Hagan 2014, version of record, `iopscience.iop.org/page/copyright`. Bayarri et al. 2009: no licence entry in
Crossref; OpenAlex gives "cc-by", which is not one of the routes `CLAUDE.md` names. The GUM: "© JCGM 2008 – All rights
reserved", with reproduction needing the JCGM's written permission; it is quoted here in short passages only.

**Failed or refused, and what was tried second.**

- `https://www.iso.org/sites/JCGM/GUM/JCGM100/C045315e-html/C045315e_FILES/MAIN_C045315e/03_e.html` (a search
  result): the reader reported HTTP 403, "a refusal or a check that the visitor is human". **Refusal, respected.**
  Second source: the JCGM's own host, bipm.org, which served the PDF above.
- `https://projecteuclid.org/journals/bayesian-analysis/volume-4/issue-1/Modularization-in-Bayesian-analysis-with-emphasis-on-analysis-of-computer/10.1214/09-BA404.full`:
  the reader saved a 1,156-byte page (`reader/b82d84af462891be.html`, SHA-256
  b82d84af462891be76df2fca889cd260c4e79aa13649f9b730013007d0bf6771) that is an Incapsula challenge ("Request
  unsuccessful. Incapsula incident ID ..."), a check that the visitor is human which the reader did not recognise as
  one. **Treated as a refusal**; nothing is quoted from it. Second source: the Crossref abstract. The article's full
  text is owed by another route (the owner's PDF, or the Consensus tool once the licence is verified as open).
- `https://link.springer.com/article/10.1140/epjc/s10052-024-12877-5`: twice "the robots file answered HTTP 503 ...
  transient" (20:41:14Z, 20:41:41Z). **Not a refusal; the request is owed again.** Read meanwhile: the authors' arXiv
  copy, the provider's own deposit.
- Crossref answered three of the first seven requests with an empty body; each succeeded on a retry.
- A defect to hand on, outside this pass's files: `experiments/read_public_page.py` reported the Project Euclid
  challenge page as `"read": true`. It is recorded here and not fixed.
