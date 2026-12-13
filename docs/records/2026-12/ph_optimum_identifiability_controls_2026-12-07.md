# Is a learned, compartment-shared pH optimum identifiable, and what cheap label-blind control would show it? (decision 9.135; Fable pass, 7 December 2026)

Status: a research record written and verified on Fable (Fable 5.2, `claude-fable-5-2`) on 7 December 2026: a Fable
pass (question E of that day's passes on decision 9.135), an independent Fable check of it the same day whose verdict
was "Holds with corrections", and this record, written on Fable the same day, with every correction of the check
applied in place (section 0.2) and every item the check lists as missed added where it belongs and marked "(added by
the check of 7 December 2026)" (section 0.3). **Nothing in it is built or ruled**: `docs/open_decisions.md`, the
encoder and every other file of the repository are not edited, none of the controls of section 6 was built or run,
and section 7 is questions and options for the owner, not a decision. The repository was read at `f79c98c4`
(`origin/main` when the check ran; worktree `land-1204`). The pass named `ebd7f8a2`, two commits earlier; the check
found that the difference between the two touches neither row 9.135 nor the encoder (correction K7 i). When this
record was written the worktree stood one commit further, at `6c70cdfa`, which records the owner's rulings of 7
December 2026 in row 9.135; what that commit changes for this record is said in sections 1 and 7 and marked as read
at `6c70cdfa`. Working log: `ph_optimum_identifiability_controls_2026-12-07.progress.md` beside this file (the
pass's log, the check's log and the log of this step). No number here was measured on a graph build: the one
measurement is a count on the file `Human-GEM.yml` of Human-GEM 2.0.1, taken on 7 December 2026 (section 4).

The question, as put to the pass: the owner's ruling of 7 December 2026 on decision 9.135 gives an enzyme with no
measured optimum, human or from another species, an optimum and a width learned per protein and shared across every
compartment the protein acts in, and the owner doubts that the sharing pins the pair ("even i'm skeptical of it", as
row 9.135 quotes it at `6c70cdfa`). The session had put three statements to the pass: (a) a centre away from rest
acts as a static throughput discount that the labels can use as a free gain; (b) metabolic control analysis leaves
elasticities and control coefficients unchanged under a constant scaling of one enzyme's rate, so what matters at
rest is the slope of the activity curve; (c) 1,688 of 2,290 Human-GEM genes sit at one resting pH value. The pass
was asked whether each holds and what cheap control would show whether a learned optimum is identified.

Literature was read through the PubMed connector and Consensus, and one full text from Europe PMC with
`experiments/read_public_page.py`. According to PubMed, the records cited in section 9 carry the DOIs given there,
each written as a link. Full texts were read by keyword-located passage, not cover to cover; where only an abstract
was read the record says so. Every quotation is word for word as the check confirmed it; where the check could not
confirm a quotation, or found it differently worded, that is said beside it. Bibliography keys are those of
`docs/references.bib`; `ref32_kacser1973` and `ref33_heinrich1974` were already there at `f79c98c4`, and the
entries for the other works are in `ph_optimum_identifiability_controls_2026-12-07.bib` beside this file, to be
added to `docs/references.bib` in the commit that lands this record. The word for a therapeutic agent is "compound"
throughout. No source refused the pass or the check; the step that wrote this record met one refusal, from the
publisher's site of Wieland et al. 2021 (HTTP 403, respected; section 9). No page text addressed to an AI assistant
was found.

**Added 8 December 2026, by the step that assembled this record (Fable 5.2; it wrote section 9 and this paragraph
and changed nothing else of substance).** Two things happened after sections 0 to 8 were drafted on 7 December 2026.
First, the controls this record proposes as C1 (the output Jacobian and mirror check) and C2 (planted recovery with a
null world) were built and run the same day, as an engineering pass, on small planted worlds that read no real
symptom label and load no real graph: local branch `ph-controls-1207`, script
`experiments/ph_optimum_planted_controls.py`, results in the session's scratch directory at
`ph_controls_1207/results.md`, where they are called controls 2 and 3. The criteria they are read against were
committed before the first run, in `eb838355` (7 December 2026 15:25 UTC), and **have not been ruled by the owner**.
So the Status paragraph's statement above that no control of section 6 was built or run, and the same statement at
the head of section 6, and the statements of sections 0.1 (point 4), 6 and 8 that no planted harness carries a pH
weight, are true of the pass and its check, and of `origin/main` at `5a6cd996`, and no longer true of the
repository's local branches. **No
result of that run is stated in this record**; reading it against the criteria is a separate Fable step (the record
`ph_optimum_controls_reading_2026-12-08.md`), and nothing here anticipates it. Second, `main` has moved: at
`5a6cd996` (read 8 December 2026) row 9.135 carries the rulings of 7 December 2026 that sections 1, 4 and 7 describe
as read at `6c70cdfa`, and one of the points section 1 lists as open there, which compartments a protein counts as
appearing in, is ruled since (the protein's sourced localisation, with Human-GEM's placements only where no source
localises it; the owner: "sourced localization is fine"). The row's open points on this record's subject are now "the
learned width's start and bounds (after the curation pass), whether the weight is rescaled to 1 at rest, whether the
deviation term is made live". This record was written from a pass and a check that are independent of each other;
its section 9, this paragraph and its assembly were new text. (Corrected 8 December 2026: an independent Fable check
of the assembled record, `ph_optimum_identifiability_controls_2026-12-07.check.md` beside this file, has since read
all of it; its verdict is "**Sound: nothing is blocking.**", with eight minor corrections, E1 to E8, each applied in
place and listed in the last section of this record. The step that applied them is not independent of its own
edits.)

## 0. Summary

### 0.1 Short answer

1. **(a) holds, and is stronger than stated.** A centre away from rest gives a static multiplier
   `exp(-((rest - centre)/width)^2)` that depends only on `|rest - centre| / width`. As built the deviation term is
   inert, so that static multiplier is the *only* thing a learned centre can do. For an enzyme at one resting pH the
   centre and width then collapse into one number (a ridge, plus a mirror image about rest): it is a free per-enzyme
   gain in (0, 1], not an optimum. The head's per-module, per-node gates can absorb that gain node by node, so under
   the un-normalised form the labels do not pin the shared pair even for an enzyme at three or more resting values
   (added by the check of 7 December 2026, item M1; section 2).
2. **(b) is half right.** A constant factor on one enzyme's rate leaves that enzyme's elasticity *functions*
   unchanged, but it moves the steady state, and with it the elasticity values and the control coefficients; only a
   common factor on every enzyme leaves the steady-state concentrations, and so both, unchanged (as corrected by the
   check, K1). The conclusion the session drew still stands on a different footing, which the literature does
   support: the response of a flux to pH is the control coefficient times the enzyme's *elasticity towards pH*, that
   is, the slope of the log activity curve at rest. pH is named as such an external parameter in the metabolic
   control literature. Normalising the weight to 1 at rest removes the gain leak and keeps exactly that slope; what
   the labels then see is that slope times the compartment's learned sensitivity, not the slope alone (added by the
   check of 7 December 2026, item M2; section 3).
3. **(c) confirmed**: 1,688 of 2,290 genes at one resting pH value, 602 at two or more (`Human-GEM.yml` of
   Human-GEM 2.0.1, counted by the pass on 7 December 2026 and again by the check the same day, with identical
   output; section 4).
4. **Controls**, cheapest first: (C1) an output-Jacobian and mirror check, no fit, label-blind, to be taken at the
   head's output with the head's gate columns in the Jacobian (item M1); (C2) planted recovery with a null world, one
   fit per small world, label-blind; (C2b) ablation at inference on C2's fitted model, one forward pass, label-blind
   (added by the check of 7 December 2026, item M4); (C3) a gain-only twin and frozen-at-rest ablation on the same
   planted world, one or two more fits, label-blind; (C4) held-back sourced optima on the real fit, one extra fit,
   not runnable before the confirmatory test; (C5) a curation-only comparison of other-species optima with human
   ones, no fit and no label, which bears on the first fallback and not on the learned one (added by the check of 7
   December 2026, item M6). None exists in the repository; no planted harness carries a pH weight (true at `f79c98c4`
   and of `origin/main` at `5a6cd996`; C1 and C2 have since been built on a local branch, as the paragraph of 8
   December 2026 above says).

### 0.2 The check's corrections and where each is applied

The check (`E_identifiability_control.verify.md`; its log is part B of the working log) re-opened the code, reran the
count, recomputed the arithmetic and algebra, and re-read the literature. Its verdict: "**Holds with corrections.**
The three headline answers stand", with seven corrections and six missed items, of which "missed item M1 changes what
control C1 must measure and strengthens the conclusion of section 2, and none reverses a conclusion". Each correction
is applied in place:

| | Correction | Applied in |
|---|---|---|
| K1 | "Scaled elasticities are unchanged by a constant factor on an enzyme's rate" needs its condition: the elasticity functions are unchanged, their values at the steady state are not, unless the kinetics are power-law | section 0.1, point 2; section 3.1, first bullet |
| K2 | "Control coefficients are invariant only under a common scaling" goes past Acerenza and Kacser's abstract, which mentions neither control coefficients nor "only"; Small and Kacser's sentence is consistent with the point and does not state it | section 3.1, second bullet |
| K3 | The Brocklehurst and Dixon quotation was not word for word; the abstract's and the excerpt's wordings are given instead | section 3.1, fourth bullet |
| K4 | Li and Janson 2024 describe ablation at inference on a trained model, with no refit; the refit ablation of the methods table rests on Wieland et al. 2021 | section 5, last two rows; section 6, C2b |
| K5 | Rothenberg's sentence is quoted with its opening condition; the Pacini passage, one Wieland sentence and the second half of another were not returned to the check and are marked not re-verified | section 5, second, fourth and sixth rows |
| K6 | "pH acts on activity as a multiplier on the maximal rate, at least in the one measured set found" was stronger than Luzia's sentence, and it is not the one such set | section 3.1, fourth bullet |
| K7 | (i) the commit read; (ii) "deviations of order 1e-11" is a code comment's figure, not a measurement on the current graph; (iii) the edge gates of decision 9.57 are a per-edge scale, so world B's planted differences may be partly representable | (i) the Status paragraph; (ii) section 1, third bullet; (iii) section 1, last bullet, and section 6, C2 |

### 0.3 The items the check lists as missed and where each is added

| | Missed item | Added in |
|---|---|---|
| M1 | The head has a per-module, per-node gate, so the static discount is absorbed there | section 0.1, points 1 and 4; section 2, last two bullets; section 6, C1 |
| M2 | Under the normalised form the slope is confounded with the per-compartment sensitivity | section 0.1, point 2; section 3.2, third bullet; section 6, C2 |
| M3 | Pathway models with a pH-dependent activity factor exist and were not cited | section 3.1, fifth bullet; section 3.3 |
| M4 | A control cheaper than C3: ablation at inference with no refit | section 5, last row; section 6, C2b |
| M5 | The counts treat Human-GEM's compartment `i` as the intermembrane space at 7.2 | section 4 |
| M6 | The first fallback (another species' measured optimum) is outside every control proposed | section 6, C5; section 7, question 4 |

### 0.4 What the check did not confirm

Said here once and again beside each item: (1) the Pacini 2022 passage and Wieland et al.'s sentence "Profile
likelihood calculation can be computationally demanding ..." were not returned to the check by Consensus, so the
check neither re-verified nor refuted them; (2) of Wieland et al.'s sentence on fixing parameters the check saw only
its opening, as far as "prior knowledge [" (this step read the Pacini passage on the publisher's page and found the
Wieland sentences in the authors' arXiv version, not in the version of record; section 5); (3) the saved full texts of Moreno-Sánchez et al. 2008, Wilson and Collins
2019 and Gutenkunst et al. 2007 were checked in the pass's own copies and not fetched a second time; (4) item M1
rests on a docstring and a parameter's shape, not on a traced forward pass; (5) item M3 rests on one search and two
abstracts; (6) whether the edge gates are enabled in the registered model the check did not determine (this step
read the answer in the code at `f79c98c4`; section 1, last bullet); (7) how many of the 1,688 single-value genes
item M5 touches was not measured.

## 1. What the code does today (read, not assumed)

Line numbers are those of `f79c98c4`. The check re-opened every line cited here and found each quotation word for
word. (Read at `6c70cdfa`: that commit lengthens a comment of the encoder above line 325 by four lines, so the
encoder's later line numbers move down by four there; it changes no code.)

- `mechanistic_pathway_learning/models/linear_response_encoder.py`, `compartment_ph_weight`, lines 1233-1256. The
  weight is **per compartment and centred at rest**: `change_in_ph = -torch.log10(torch.clamp(1.0 + fraction, ...))`
  and `per_compartment = torch.exp(-(change_in_ph / self.ph_activity_width()[:, None, None]) ** 2)`. It multiplies
  the settled response at lines 1573-1574: `state = state * self.compartment_ph_weight(settled)`. **No centre
  parameter exists in the code**; the per-enzyme centre of 9.135 is ruled and not built, so the form
  `w = exp(-((pH - centre)/width)^2)` in the question is the form the build would take, not one that can be read off
  the code. How a per-enzyme centre attaches (to the gene's reaction nodes, and to which nodes of a reaction) is not
  specified anywhere the pass read.
- Width: `DEFAULT_PH_ACTIVITY_WIDTH = 1.5`, `PH_ACTIVITY_WIDTH_BOUNDS = (0.7, 2.8)` (lines 325-326), one per
  compartment, bounded by a sigmoid transform (lines 1226-1231).
- Inertness, `calibrate_ph_sensitivity` docstring, lines 1258-1267: "no trainer code calls it
  (experiments/run_main_model.py only reads compartment_ph_sensitivity_report, which then stays None), so in a run
  the sensitivity keeps its starting value and the ceiling is inert." The check adds that `calibrate_ph_sensitivity`
  appears nowhere outside its own definition and one comment (a search of every `*.py` file but the tests), and that
  `log_ph_sensitivity` starts at zeros (line 745). The comment at lines 291-292 gives a size: "an uncalibrated
  sensitivity against deviations of order 1e-11 would leave the weight at exactly 1 with no gradient." That figure is
  the comment's own, with no graph version or date beside it; it is reported as the comment's and not as a
  measurement on the current graph (correction K7 ii). `docs/study_sheet.md` line 196 agrees: "Inert in current
  runs".
- `mechanistic_pathway_learning/graph/compartment_ph.py` docstring: the weight "lies in (0, 1], so it cannot raise a
  norm", and "each reaction's optimum is its own compartment's resting state".
- `docs/open_decisions.md` line 256 (row 9.135) at `f79c98c4` still gives the no-source fallback as "its
  compartment's resting pH as the centre, with S3a's learned width". The 7 December ruling (another species' optimum
  first, then an optimum and width learned jointly across the enzyme's compartments) is not in the row at that
  commit; the check confirmed that the row "still holds the 6 December fallback". (Read at `6c70cdfa`: the row now
  holds the 7 December ruling, per protein, with the learned optimum started at the mean resting pH of the
  compartments the protein appears in, and lists as open "which compartments a protein counts as appearing in,
  whether the weight is rescaled to 1 at rest, whether the deviation term is made live".)
- `docs/study_sheet.md` line 192: gains are per relation, "Every edge of one type shares it, though real
  sensitivities differ edge by edge". The pass drew from this that a per-enzyme static multiplier would be the only
  per-enzyme scale the encoder has. That is corrected (K7 iii): `models/edge_gates.py` (decision 9.57) gives each
  gated edge a learned gate in (0, 1) that "multiplies the edge's weight wherever an encoder reads it", a per-edge
  scale where the gates are on; and the head holds a gate per module and node (item M1, section 2). The check did
  not determine whether the edge gates are on in the run the fallback would be fitted in. This step read it at
  `f79c98c4`: `--edge-prior-strength` defaults to 0.0 (`experiments/run_main_model.py` line 2140), the docstring of
  `edge_gates_of` (line 1505) reads "Fresh edge gates at the data's edge priors, or None without them (the
  registered model)", and `LINEAR_RESPONSE_ENCODER_V2` (`experiments/run_main_model_batch.py` lines 58-59) passes no
  edge-prior flag, the gated configurations being separate arms (`v4_linear_response_edge_priors`, lines 330-338).
  So in the registered configuration as read there, the encoder has no learned per-edge scale (it reads fixed
  per-edge magnitudes, decision 4.11: the docstring at encoder line 1012 calls `edge_weight` "a per-edge magnitude,
  item 13's conductances among them") and the sentence holds for the encoder's learned scales; it does not hold for
  the model as a whole, because of the head's gates.

## 2. (a) The learned centre as a static discount: checked by algebra

Write `p` for the compartment's resting pH, `c` for the centre, `s` for the width, `d` for the pH shift.
`w(d) = exp(-((p + d - c)/s)^2)`. The check recomputed the table and the algebra of this section and found them
right.

- **At rest** `w(0) = exp(-((p - c)/s)^2)`. It depends on `(p - c)^2`, so `c = p + 1` and `c = p - 1` give the same
  value: the symmetry in (a) is exact. Sizes, by arithmetic: for offsets of 0.5, 1 and 2 pH units, width 1.5 gives
  0.895, 0.641, 0.169; width 0.7 gives 0.600, 0.130, 0.000; width 2.8 gives 0.969, 0.880, 0.600. Inside the
  registered width bounds the static multiplier can therefore take almost any value in (0, 1].
- **With the deviation inert** (`d` numerically 0 in every run), `w(0)` is all the labels can see. For an enzyme at
  one resting pH that is one number from two parameters: every pair on the curve `|c - p| = s * sqrt(-ln w(0))` fits
  equally, on either side of rest. This is a structural non-identifiability in the sense of `raue2009structural`
  (section 5), not a shortage of data.
- **Across compartments** with a shared `c` and `s`, and writing `a_i = sqrt(-ln w_i(0))`: two distinct resting
  values `p1 < p2` give `p2 - p1 = s (e1 a1 - e2 a2)` with signs `e1, e2`, which has generically **two** solutions
  (the centre between the two resting values, or outside them on the side of the smaller discount, with a larger
  width); the width bounds may or may not exclude one. Three or more distinct resting values give one solution. So
  the shared-across-compartments constraint pins the optimum, in principle, only for enzymes at three or more
  distinct resting pH values, and to a two-fold choice at two.
- **And it pins it through the leak.** Under the un-normalised form with the deviation inert, the constraint's whole
  identifying power comes from the static discounts differing between compartments.
- **The head's gates absorb those discounts (added by the check of 7 December 2026, item M1).** The pass left
  unchecked whether the per-enzyme, per-compartment discounts are separable from the head's per-node module
  memberships. The check read `models/noisy_or_pathway_module_model.py`: lines 81-83,
  `self.log_alpha = nn.Parameter(initial_values)` of shape `[num_pathway_modules, num_graph_nodes]`, and the module
  docstring, in which each module "owns a sparse support over graph nodes (one hard-concrete gate per node), reads
  the gated field through a gated pool", the default pooling "sum" adding "the gated node states". The pH weight is
  applied after the fixed point as a multiplier on each node's own settled state and does not propagate. A static
  discount `w_n(0)` on node `n` therefore enters the head only as `gate[k, n] * w_n(0) * state[n]`, and any
  `w_n(0) < 1` can be traded against the gates of node `n` (scale every `gate[k, n]` by `w_n(0)`; the product stays
  inside [0, 1]). The check read the docstring and the parameter, not the whole pooling path, so the exactness of
  the trade under the hard-concrete gate and its L0 cost is **not traced**.
- **Consequences of the gates (added by the check of 7 December 2026, item M1).** (i) Under the un-normalised form
  the shared-across-compartments constraint is not pinned by the labels even for enzymes at three or more resting
  values, because each compartment's discount sits on a different node with its own gates. (ii) The word
  "throughput" in statement (a) overstates what the built weight does, since a discounted node passes its full
  settled value downstream; the discount scales what the head reads at that node and nothing else. (iii) Control C1
  must be taken at the head's output with the gate columns of the same nodes in the Jacobian, or it will report rank
  two for a pair the gates make redundant (section 6). The check reads this as strengthening the conclusion of this
  section and the case for normalising at rest.

So the owner's scepticism is warranted by algebra alone: as built, "a learned optimum" for a single-pH enzyme is a
reparameterised per-enzyme gain, in a model whose encoder gains are otherwise shared per relation and whose head
already holds a free gate for every node.

## 3. (b) Against the metabolic control analysis literature

### 3.1 What the sources say

- *Rates are taken proportional to enzyme activity, and what a constant factor leaves unchanged is the elasticity
  function, not its value.* `heuett2008linear` (full text; the pass read an excerpt through Consensus, the check
  the Europe PMC full text): "MCA assumes no specific rate laws for an enzymatic reaction except that the rate is
  linearly proportional to the enzyme concentration." The check adds the sentence that follows, which limits it:
  "valid for most biochemical reactions except when a substrate concentration is significantly less than that of an
  enzyme". A scaled elasticity is a logarithmic derivative of a rate with respect to a concentration, so a constant
  multiplier on the rate drops out of it as a *function of concentrations* (the pass's derivation: for `v = k g(S)`,
  `d ln v / d ln S` does not contain `k`). Its *value at the steady state* does change, because a one-enzyme factor
  moves the steady-state concentrations, unless the kinetics are power-law (correction K1). This is the same fact as
  the one used below against statement (b): `morenosanchez2008metabolic` (full text) say control coefficients "are
  systemic properties of the pathway that are mechanistically determined by the elasticity coefficients", so control
  cannot redistribute while every elasticity value stays put. The corrected statement: a one-enzyme factor leaves the
  elasticity functions unchanged and changes the steady state, hence the elasticity values and the control
  coefficients; a common factor on all enzymes leaves concentrations unchanged and so leaves both unchanged.
- *A common factor on every enzyme leaves concentrations unchanged and scales fluxes; a factor on one enzyme
  redistributes control.* `acerenza1990enzyme` (abstract): "the effect that a simultaneous change in all the enzyme
  concentrations by the same factor alpha ... has on the variables", under which "any time-invariant variable may
  behave like a metabolite concentration, i.e. S alpha = Sr (S-type), or like a flux, i.e. J alpha = alpha Jr
  (J-type)". The abstract speaks of concentrations and fluxes under the co-ordinate operation; it does not mention
  control coefficients and does not say "only" (correction K2). That control coefficients are unchanged under a
  common factor is an inference from unchanged concentrations (first bullet), not a sentence of this source. A
  discount on *one* enzyme is not that operation, and that it changes control rests on
  `morenosanchez2008metabolic` (PMID 18629230; full text, PMC2447884): "overexpression of only one 'limiting' step
  leads to a flux control redistribution, a condition at which other steps now become rate limiting", and "a
  low-control step may become a controlling point when overexpressing another step". `small1993responses` (PMID
  8477733; abstract only) is about deviation indices for large changes "using linear kinetic assumptions": "the
  deviation index in such systems depends on more than one control coefficient as well as on the magnitude of the
  enzyme change"; it is consistent with the point and does not itself state it (correction K2). **So the statement
  that a constant scaling of one enzyme's maximal rate leaves control coefficients unchanged is contradicted**: it
  moves the steady state and redistributes control.
- *The response to an external parameter is a control coefficient times an elasticity towards that parameter, and pH
  is named.* `kholodenko1988how` (abstract; the pass also read full-text excerpts through Consensus): external
  signals "are formally described as changes in external parameters, such as concentrations of external metabolites
  (substrates or effectors) or physical parameters, e.g. temperature, pH, ionic strength. It was proved that the
  response coefficient of the flux (or of the concentration) to a change in an external parameter is the weighted
  average of external elasticities of pathway enzymes towards this parameter; weight factors are the control
  coefficients of corresponding enzymes." The single-enzyme case is in `morenosanchez2008metabolic` (full text):
  "Kacser and Burns [83] proposed the use of the response coefficient R which is defined by the following
  expression: R_M^J = C_vi^J • ε_M^vi, where M is the external modulator of the i enzyme." The temperature analogue
  is worked through in `zakhartsev2019sensitivity` (abstract): "Temperature affects all enzymes simultaneously in a
  metabolic system", with the flux's sensitivity the sum of the individual reactions' sensitivities weighted by "the
  flux control coefficients of these reactions".
- *In one measured set, the changes of activity with pH require changes in the maximal rate, and changes in the
  Michaelis constant are not excluded* (heading as corrected by K6; the pass had "pH acts on activity as a multiplier
  on the maximal rate, at least in the one measured set found"). `luzia2022ph` (abstract; the pass also read
  excerpts): for yeast glycolytic enzymes "the observed changes in enzyme activities require changes in V_max_ , but
  changes in K_m_ cannot be excluded" (PubMed's markup; the pass printed "Vmax" and "Km"); the forward reaction of
  GAPDH loses "83%" of its activity for a cytosolic drop "from 7.1 to 6.4". The caution on shape is
  `brocklehurst1976ph`. The pass quoted it as saying the pH-dependence of kcat/Km "need not conform to a symmetrical
  bell-shaped curve"; the check found that string in neither copy it read (correction K3). The PubMed abstract reads
  "is not necessarily a simple bell-shaped curve characterized only by the ionization constants of B, but is a
  complex curve", and the full-text excerpt Consensus returned to the check reads "Such profiles need not be
  symmetrical bell-shaped curves". The sense is as the pass gave it. (Added by the check of this record, 8 December
  2026, and re-read the same day by the step that applied its corrections: the pass's string is in the article's
  full text as Consensus holds it, a scan, under "(3) The pH-dependence of kcat./Km", paragraph (a): eqn. (16)
  suggests that the pH-dependence of kcat./Km "need not conform to a symmetrical bell-shaped curve (see below)". K3
  stands as a statement about the two copies the earlier check read.)
- *Kinetic models of pathways do carry pH as a factor on the maximal velocity (added by the check of 7 December
  2026, item M3).* Luzia's is not the one such set. `vinnakota2006dynamics` (abstract only, via Consensus): "Apparent
  equilibrium constants and maximum enzyme velocities, which are functions of pH, are also altered. We augmented an
  earlier mathematical model of skeletal muscle glycogenolysis with pH-dependent enzyme kinetics and reaction
  equilibria". `wu2026pet` (abstract only; published online 11 December 2025, and called Wu et al. 2025 in the
  check): a genome-scale framework "incorporating pH-dependent enzyme kinetics in response to intracellular
  acidification". Neither computes response coefficients. In Vinnakota's model pH also acts on the equilibrium
  constant, which a bell curve on activity alone does not represent. One Consensus query, twelve results; thin, and
  both read as abstracts.

### 3.2 What follows for the model (the pass's reasoning, for the owner to rule on)

- The project's field is a deviation from the unperturbed state (`docs/study_sheet.md` line 194: "the unperturbed
  field is 0"), and its gains are read as elasticities times flux shares *at* that state (line 345: "a steady-state
  gain is an elasticity times a flux share"). The resting state already has every enzyme working at its resting pH
  at whatever fraction of its maximum that implies. There is no absolute maximal rate anywhere in the model for a
  static discount to act on. Multiplying an enzyme's *deviation* by its resting fraction of maximal activity is
  therefore not what a lower resting activity does in this framework; the framework says a lower activity
  redistributes control, which the per-relation gains would have to carry. The discount has no physical referent
  here, which is why it can only behave as a free gain.
- What the framework does give a referent to is the slope. With the weight divided by its value at rest,
  `w_norm(d) = w(d)/w(0) = exp(-(d^2 + 2 d (p - c))/s^2)`, the weight is 1 at rest and `d ln w_norm / d pH` at rest
  is `2 (c - p)/s^2`: the enzyme's elasticity towards pH in Kholodenko's sense (per pH unit; as a scaled elasticity
  towards [H+] it is `-2 (c - p)/(s^2 ln 10)`, about -0.39 for a centre one unit above rest at width 1.5). This is
  the quantity the sourced optima are meant to supply, and it has the sign the static discount lacks: an enzyme
  whose optimum is above rest gains activity on alkalinisation and loses it on acidification. The check recomputed
  the normalised form, the slope and the value -0.39 (-0.386).
- Identifiability under the normalised form: the slope is linear in `(c/s^2, 1/s^2)`, so two distinct resting pH
  values give the centre and width uniquely with no mirror solution; an enzyme at one resting pH gives the slope
  only (its side of rest is identified, its distance is not, short of shifts large enough to see the curvature
  `-d^2/s^2`). **This holds only once the compartments' sensitivities are fixed by something else (added by the
  check of 7 December 2026, item M2).** The shift is `d = -log10(1 + sensitivity_k * deviation)` with
  `sensitivity_k` learned per compartment in arbitrary units (encoder lines 289-292 and 1250). To first order the
  labels see `slope(enzyme, k) * sensitivity_k`, not the slope. So "two distinct resting pH values give the centre
  and width uniquely" needs `sensitivity_k` fixed for both compartments, by the enzymes with sourced curves in each
  or by calibration; the sign of the slope, hence the side of rest, survives because the sensitivity is positive.
- Two costs of normalising, both to be stated if it is adopted: (i) the weight is no longer in (0, 1]; it peaks at
  `1/w(0)` when the shift reaches the optimum (1.56 for one unit at width 1.5, far larger for a narrow width and a
  distant centre), so the sentence "cannot raise a norm" in `compartment_ph.py` and the encoder docstring would no
  longer hold, though the contraction is untouched since the weight is applied after the fixed point; (ii) **while
  the deviation is inert the normalised weight is identically 1 and the centre and width receive no gradient at
  all**, so a "learned" optimum would stay at its seed. That is the honest state of affairs: as built, nothing in a
  run carries information about a pH optimum, and the un-normalised form only appears to learn one.

### 3.3 Where this is thin

`fell1992metabolic` (PMID 1530563) is a scanned record; the PubMed full-text tool returned no text, so it is not
quoted. `ref32_kacser1973` (PMID 4148886; reprinted 1995, PMID 7672373,
[doi:10.1042/bst0230341](https://doi.org/10.1042/bst0230341)) and `ref33_heinrich1974` (PMID 4830198) have no
abstract in PubMed and were not read; what is attributed to them above is as reported by `kholodenko1988how` and
`morenosanchez2008metabolic`. The check confirmed that the three have no abstract in PubMed and are rightly not
quoted. Fell's textbook and the Heinrich and Schuster monograph were not read (books, review undetermined); nothing
here cites them, and they have no bibliography entry. The searches run by the pass (Consensus, three queries on
external parameters, control coefficients and pH profiles; PubMed by author and title) found pH treated as an
external parameter in theory and temperature worked through for a pathway, but **no paper that computes pH response
coefficients for a pathway**; absence is reported after those two indexes only. The check's one further Consensus
query found the two kinetic models of section 3.1 (item M3), neither of which computes response coefficients, so the
narrow absence claim stands; the answer to "is a pH-dependent activity factor treated in that literature" is that
kinetic models do carry one.

## 4. (c) The count, rerun

`python <scratchpad>/ph_identifiability/count_ph_identifiability.py /home/user/perturbation-symptom-modules/data/raw/Human-GEM/model/Human-GEM.yml`,
run by the pass on 7 December 2026 (24 s) and again by the check the same day (23 s), with identical output. The
file is not in the `land-1204` worktree; it was read from the main checkout (SHA-256
`3b944902a44f5f0e9dfcf23f8b9b4a54891bfb85ae711f8540e72ffbfcfa1f9a`). The count is on that file of Human-GEM 2.0.1
and on no graph build. Output:

```
Human-GEM 2.0.1: 12877 reactions; 5356 single-compartment reactions with a gene rule; 2420 transport reactions with a gene rule (no pH weight)
genes catalysing at least one single-compartment reaction: 2290
genes by number of compartments: {1: 1420, 2: 562, 3: 183, 4: 105, 5: 17, 6: 3}
genes by number of distinct resting pH values: {1: 1688, 2: 452, 3: 130, 4: 19, 5: 1}
genes whose compartments' resting pH differ by >= 0.5: 483
genes whose compartments' resting pH differ by >= 1.0: 190
genes whose compartments' resting pH differ by >= 2.0: 70
genes with a lysosomal reaction: 110 of which lysosome only: 40
```

Confirmed: 1,688 (73.7%) at one resting value, 602 (26.3%) at two or more, of which 452 at exactly two and 150 at
three or more. The script's resting values match `graph/compartment_resting_ph.py` lines 48-61 (c 7.2, n 7.2, r 7.2,
m 8.0, x 7.0, l 4.7, g 6.4, e 7.4, i 7.2, v 4.7, as the pass's log lists them). Limits:

- This is Human-GEM 2.0.1 alone, not a built graph (no Reactome layer, no neuronal split, and 9.151 moves Human-GEM
  to 2.1.1).
- It counts genes, not EC numbers and not proteins. (Read at `6c70cdfa`: row 9.135 now rules curation and the
  learned pair per protein; the count was not redone per protein.)
- It counts every gene, whereas the fallback applies only to enzymes with neither a human nor another species'
  optimum, a set that does not exist until the curation owed under 9.135 is done.
- Of the 602, only 483 span 0.5 pH units or more and 190 span 1.0 or more; a pair of compartments 0.2 apart (cytosol
  7.2 against extracellular 7.4) gives little leverage.
- **The counts treat Human-GEM's compartment `i` as the intermembrane space at 7.2 (added by the check of 7 December
  2026, item M5).** `Human-GEM.yml` names it "Inner mitochondria" (line 289345); `compartment_resting_ph.py` reasons
  it as the intermembrane space held at the cytosol's value. A gene acting in `c` and `i` therefore counts as one
  resting value. This is the repository's table and not the script's error; the check did not measure how many of
  the 1,688 it touches.

## 5. Methods for cheap identifiability checks, with sources

| Method | Source read | Cost against one model fit | What it would show here |
| --- | --- | --- | --- |
| Parameter recovery on simulated data | `wilson2019ten` (PMID 31769410; full text): "First, simulate fake data with known parameter values. Next, fit the model to these fake data to try to 'recover' the parameters. Finally, compare the recovered parameters to their true values." and "If there is only a weak correlation between the simulated and recovered parameters and/or a significant bias, then this is an indication that there is either a bug in your code ... or the experiment is underpowered to assess this model." | One fit per simulated world; small worlds make the fit small | Whether learned centres track planted ones, with what bias, and whether their side of rest is recovered |
| Local identifiability from the information matrix | `rothenberg1971identification` (abstract via Consensus; not in PubMed), with the opening condition the pass's quotation left out (correction K5): "It is shown under weak regularity conditions that local identifiability of the unknown parameter vector is equivalent to nonsingularity of the information matrix." (the whole sentence as OpenAlex's copy of the abstract holds it, read in this step; the check saw its opening and its close). The pass gave `pacini2022identification` (full-text excerpt) as restating it with its regular-point condition; that passage was not returned to the check, which neither re-verified nor refuted it. This step read the article on the publisher's page: Rothenberg's criterion is "re-stated below as Lemma 3 for the sake of completeness", and Lemma 3 opens "Let the regularity conditions in Assumption R hold. Let θ o be a regular point of the Fisher matrix" | No fit: one Jacobian of the outputs in the pH parameters | Rank deficiency per enzyme: a two-column block of rank one is the ridge of section 2. For a Bernoulli likelihood the matrix needs predicted probabilities, not labels. With the head's gate columns left out the block can read rank two for a pair the gates make redundant (item M1) |
| Sloppiness (eigenvalue spectrum) | `gutenkunst2007universally` (PMID 17922568; full text): across 17 models "In every case, the eigenvalues span many decades." | Same Jacobian, plus an eigendecomposition | How many pH directions are stiff at all. Caution from `wieland2021structural` (the abstract's sentence, confirmed by the check): "the classical approach based on the Fisher information matrix has severe shortcomings"; it is local, so it screens and does not prove |
| Profile likelihood | `raue2009structural` (PMID 19505944; abstract): "It enables to detect structural non-identifiabilities, which manifest in functionally related model parameters. Furthermore, practical non-identifiabilities are detected" | One re-fit per grid point per parameter (ten or more fits for one parameter); not cheap, and out of reach for thousands of centres | A flat profile for a chosen enzyme's centre. `wieland2021structural`, as the pass quoted it from Consensus excerpts: "Profile likelihood calculation can be computationally demanding for larger systems due to the numerical reoptimisation." This sentence was not returned to the check, which neither re-verified nor refuted it; this step found it word for word in the authors' arXiv version 2 of the paper (the version of record refused the reader) |
| Radial-penalty test (ITRP) | `kreutz2018easy` (PMID 29365095; abstract): "Numerical optimization with a penalty in radial direction enforcing displacement of the parameters is used to check whether estimated parameters are unique, or whether the parameters can be altered without loss of agreement with the data" | One extra fit after the first | Whether the pH parameters can be pushed away from their fitted values at no loss: the profile's answer for one fit's price |
| Ablation by refit: freeze or remove the parameter and fit again | `wieland2021structural`, on the same move as model reduction (source as corrected by K4; the pass had rested this row on Li and Janson 2024). The check saw the sentence as far as "One way is to fix parameter values or ratios of parameters by means of prior knowledge [", where the excerpt returned to it broke off; the pass's quotation, "One way is to fix parameter values ... However, fixing parameters can decrease the interpretative relevance of the model's predictions.", hid those words behind its ellipsis, and its second sentence was not seen by the check. This step found both sentences in the authors' arXiv version 2: "One way is to fix parameter values or ratios of parameters by means of prior knowledge [69], sensitivity analysis [70, 71] or profile likelihood [72]. However, fixing parameters can decrease the interpretative relevance of the model's predictions." (the copy prints a typographic apostrophe) | One fit per arm | Whether a learned centre buys anything over a centre frozen at rest, and over a plain per-enzyme gain |
| Ablation at inference: replace the parameter's value in the fitted model, no refit (added by the check of 7 December 2026, item M4) | `li2024optimal` (NeurIPS 2024; introduction excerpt): "Studies often measure a component's importance by performing ablation on that component and comparing model performance with and without the component ablated." and, on what the paper's ablation is (correction K4), "Ablating a component typically entails replacing its value with a counterfactual value during inference" | One forward pass on a model already fitted | Whether the fitted model's loss and outputs move when every learned centre is set to rest or mirrored |

A second ablation source the pass found, `sheikholeslami2025utilizing`, is a workshop paper whose review the
pass did not check; it is not relied on and nothing here rests on it. Costs above are in units of fits and autograd
passes; the pass measured no run times and read no run record, so "seconds" and "minutes" in section 6 are
estimates. On peer review, the check: "Every source relied on is a journal article or a NeurIPS paper; none is a
preprint."

## 6. Proposed controls for the learned shared optimum, cheapest first

None of these was built or run. All but C4 use no real label. The repository has no planted world with a pH weight
(no `experiments/run_planted_*.py` names the proton inputs; the check's search of `experiments/*.py` for the pH
weight's names found only `make_explanatory_figures`, `measure_saturation_counts`, `run_main_model` and
`score_confirmatory`); `experiments/simulate_edge_gate_recovery.py` is the nearest template (a planted graph, labels
from the true linear-response encoder, recovery scored against the truth). (Added 8 December 2026: the first and
third sentences of this paragraph are as of `f79c98c4` and still hold of `origin/main` at `5a6cd996`; C1 and C2 have
since been built on a local branch, which holds a planted world with a pH weight, as the paragraph of 8 December 2026
under the Status paragraph says.)

**C1. Output Jacobian and mirror check. Seconds; no fit; label-blind.**
- *Tests*: whether the built model's outputs can tell a centre from its mirror image about rest, and a centre from a
  width. On any graph, for the enzymes that take the fallback: (i) replace each centre `c` by `2p - c` and take the
  largest change in any output; (ii) take the Jacobian of the outputs in each enzyme's (centre, width) pair and its
  rank; (iii) repeat with the weight divided by its value at rest.
- *Where it is taken (added by the check of 7 December 2026, item M1)*: at the head's output, with the gate columns
  of the same nodes in the Jacobian. Taken at the encoder's output, or without those columns, it will report rank
  two for a pair the head's gates make redundant.
- *Reads*: the share of fallback enzymes whose pair has rank one and whose mirror changes nothing. Section 2
  predicts this for every single-pH enzyme while the deviation is inert; C1 confirms the build matches the algebra
  and gives the count on the real fallback set, which section 4 cannot. With the gate columns in, section 2 predicts
  that the pairs of enzymes at two or more resting values add no rank either. Under (iii) with the deviation inert it
  should show a zero Jacobian.
- *Freeze or drop when*: the rank-one share is large (section 4 suggests about three quarters). Then for those
  enzymes the centre is frozen at rest, or the weight is normalised at rest; a learned centre is kept, if at all,
  only for enzymes at two or more resting values at least some stated distance apart.

**C2. Planted recovery with a null world. Minutes; one fit per small world, a few seeds; label-blind.**
- *Tests*: whether fitting recovers planted optima, and whether it invents them. World A: plant centres on both
  sides of rest and widths inside the bounds, generate labels from the planted model, fit. World B (the null): plant
  every centre at rest, and instead plant edge-by-edge gain differences inside a relation, which real biology has
  and which the per-relation gains cannot represent (study sheet line 192). The pass wrote that the fitted model
  cannot represent them at all; where the edge gates of decision 9.57 are on they are partly representable and the
  null is weaker than described (correction K7 iii). In the registered configuration the gates are off (section 1,
  last bullet, this step's reading), so the null is as the pass described it there; a planted world that turns the
  gates on would need a different null.
- *What to plant and score for (added by the check of 7 December 2026, item M2)*: under the normalised form the
  labels see the slope times the compartment's sensitivity. World A should fix or plant each compartment's
  sensitivity knowingly, and score the side of rest separately from the recovered centre and width, since the side
  survives the confound and the pair does not unless the sensitivity is pinned.
- *Reads*: in A, planted against recovered centres (the plot `wilson2019ten` ask for), and the share of enzymes
  whose side of rest is right, separately for enzymes at one, two and three or more resting values. In B, how far
  the learned centres move from rest.
- *Freeze or drop when*: side-of-rest accuracy in A is near one half, or the drift in B is as large as the recovered
  offsets in A. The second is the direct sign that the centre is absorbing gain differences: the leak.

**C2b. Ablation at inference, no refit. One forward pass after C2's fit; label-blind on a planted world (added by
the check of 7 December 2026, item M4).**
- *Tests*: whether the fitted centres carry anything. After the one fit of C2, set every learned centre to rest (or
  mirror it) in the fitted model and take the change in the planted held-out loss and in the outputs. This is the
  operation `li2024optimal` describe.
- *Reads and decides*: if the loss does not move, the centre carries nothing; if it moves but the gain-only twin of
  C3 recovers it, the centre is a gain.
- *Cost*: it slots between C1 and C2 once a fit exists, and is cheaper than C3.

**C3. Gain-only twin and frozen-at-rest ablation, on the same planted worlds. One or two more fits each;
label-blind.**
- *Tests*: whether the centre does anything a plain gain does not. Three arms fitted to world A's labels: the learned
  shared centre and width; centres frozen at rest; and a twin in which each enzyme has one free multiplier in (0, 1]
  and no pH parameters. Kreutz's radial penalty (`kreutz2018easy`) on the first arm is the same question for one
  fit.
- *Reads*: held-out planted loss of the three arms against seed-to-seed spread.
- *Freeze or drop when*: the twin matches the learned-centre arm (the centre is a gain), or the frozen arm matches
  it on a world whose true centres are off rest (the labels cannot see the centre). If the learned arm beats both
  and C2 recovers the planted values, the constraint is doing its job on that world.

**C4. Held-back sourced optima on the real fit. One extra fit; uses the real labels, so not before the confirmatory
test.**
- *Tests*: the only check of the learned optimum against physiology and not against a simulation. Take enzymes that
  have a sourced human optimum, treat a random share as if they had none so they take the learned fallback, fit, and
  compare the learned centres with the sourced ones (rank correlation, and side of rest). The comparison scores no
  symptom label, but the fit that produces the centres does read them, so under decision 9.165 ("development
  label-blind on planted worlds") it cannot run before the cross-validated reading; it would have to be registered
  beforehand as a side fit and run with it. The frozen-at-rest arm on real labels belongs here too, for the same
  reason.
- *Freeze or drop when*: learned centres do not track the sourced ones better than a centre at rest does.

**C5. Other-species optima against human ones. No fit; reads no label; curation only (added by the check of 7
December 2026, item M6).**
- *Tests*: the first fallback, which every control above leaves out. The owner's ruling puts another species'
  measured optimum before the learned one. For enzymes that have both a human and an other-species measured optimum,
  compare the two.
- *Reads*: how far an other-species optimum sits from the human one, which is the cheapest evidence on which
  fallback deserves trust.
- The check notes that this was not asked for under question E.

**Order and what each buys.** C1 costs nothing and may settle the matter alone, since it turns section 2's algebra
into a count on the real graph, provided it is taken at the head's output (item M1). C2, C2b and C3 need a small
planted world with a pH weight to be written first (as of `f79c98c4`; see the paragraph of 8 December 2026); that
harness is the real cost, not the fits. C4 is the only one
that can vindicate a learned optimum as physiology, and it has to wait. C5 needs only the curation owed under 9.135.

## 7. For the owner to rule on (nothing here is decided)

Questions and options, as the pass put them, with one added from the check. None is answered by this record.

1. Whether the weight is normalised to 1 at rest. It is the version with a physical referent in a deviation model
   (section 3.2), and it changes the registered form and the "(0, 1]" property. With it, the slope is still seen
   only through the compartment's sensitivity (item M2).
2. Whether, while the deviation term is inert, anything about pH is learned at all: under the normalised form
   nothing can be, and under the un-normalised form what is learned is a gain, which the head's gates can already
   supply (item M1).
3. Whether the learned fallback is restricted to enzymes at two or more sufficiently separated resting values, the
   rest frozen at rest.
4. Whether the first fallback is scored by the curation-only comparison C5 before either fallback is relied on
   (added by the check of 7 December 2026, item M6).

Read at `6c70cdfa`, for the session that lands this record and not as a finding of the pass or the check: row
9.135 there lists questions 1 and 2 among its open points ("whether the weight is rescaled to 1 at rest, whether the
deviation term is made live") and says the owner "on 7 December 2026 approved two label-blind controls on planted
worlds: an output Jacobian and mirror check, and planted recovery with a null world", which are C1 and C2 of
section 6. This record adds nothing to that ruling and does not interpret it. At `5a6cd996` (read 8 December 2026)
questions 1 and 2 are still among the row's open points; questions 3 and 4 are in no row and have not been put to the
owner.

## 8. Gaps

- `fell1992metabolic`, `ref32_kacser1973` and `ref33_heinrich1974` were not read (scanned, or no abstract); the
  claims rest on `kholodenko1988how`, `acerenza1990enzyme`, `small1993responses` and `morenosanchez2008metabolic`.
- No published pH response-coefficient analysis of a pathway was found in Consensus or PubMed (the pass's three
  Consensus queries and PubMed searches, and the check's one further Consensus query).
- The trade between a node's static discount and the head's gates (item M1) rests on a docstring and a parameter's
  shape; its exactness under the hard-concrete gate and its L0 cost were not traced through the forward pass.
- Not re-verified by the check, and not refuted: the Pacini 2022 passage; Wieland et al.'s sentence on the cost of
  the profile likelihood; the second sentence of Wieland et al.'s passage on fixing parameters (section 5). This
  step confirmed the first on the publisher's page and the other two in the authors' arXiv version 2 (12 March
  2021). The version of record of Wieland et al. 2021 was not read: the publisher's site answered with a refusal
  (HTTP 403), which was respected. So for those two sentences the wording of the version of record is unconfirmed.
- The check verified three full texts (Moreno-Sánchez et al. 2008, Wilson and Collins 2019, Gutenkunst et al. 2007)
  in the pass's saved copies and did not fetch them again.
- Item M3 rests on one search and two abstracts.
- The size of the real fallback set (no human and no other-species optimum) is unknown until the 9.135 curation
  exists; the count in section 4 is over all Human-GEM genes, by gene and not by protein, and how many of its 1,688
  single-value genes act in both `c` and `i` was not measured (item M5).
- How a per-enzyme centre attaches to nodes is unspecified in the code and in the decision row.
- Run times are estimates; no planted pH harness exists to time (as of `f79c98c4`; the harness of the local branch
  `ph-controls-1207` came after, and no time from it is stated here).
- The peer review of the workshop paper `sheikholeslami2025utilizing` was not determined; nothing rests on it.
- No licence was verified by the pass, the check or the writing step; the record quotes abstracts and short passages
  and takes no data from any source. The step that assembled the record read two licence sentences on 8 December
  2026, and the check of this record read four more (section 9).
- The saved pages are not in the main checkout's `data/raw/public_pages/`. Since 8 December 2026 they are copied
  beside this record, in `ph_optimum_identifiability_controls_2026-12-07_pages/`, but for one PDF whose licence
  grants no redistribution (section 9, "Saved pages").
- The proceedings text of `li2024optimal` was not read; its two sentences are confirmed in the authors' arXiv
  version 1 only (section 9).
- The bibliography draft beside this file holds 20 entries; the comment at its head says 19, of which 14 held by
  PubMed. It holds 15 PubMed works and 5 others. The head comment is the draft's and was left as it is.
- Section 9, the paragraph dated 8 December 2026 under the Status paragraph, and the assembly of this file had had
  no independent check when they were written. They have had one since (8 December 2026, the `.check.md` beside this
  file); the edits that apply its corrections (last section) have been checked by no one but the step that made
  them.

## 9. Sources, with how each was read

Section written on 8 December 2026 by the step that assembled this record (Fable 5.2), from the working log, the
bibliography draft and the saved pages; it adds no finding. According to PubMed for every work with a PMID (records
read through the PubMed connector on 7 December 2026 and compared with Europe PMC's record the same day, and again
with Europe PMC on 8 December 2026: every field agrees); the five works PubMed does not hold take their fields from
Crossref, confirmed against OpenAlex. "The pass" is the research pass, "the check" its independent check, "the
writing step" the step of 7 December that drafted sections 0 to 8.

Read in full text, by keyword-located passage and not cover to cover:
- `heuett2008linear`. Heuett, Beard and Qian 2008, *BMC Syst Biol* 2:44. PMID 18482450, PMC2435235,
  [doi:10.1186/1752-0509-2-44](https://doi.org/10.1186/1752-0509-2-44). An excerpt through Consensus (the pass);
  Europe PMC's full-text XML (the check; saved `label_audit_ph_control_1207/saved_verify/ee680673631d593b.txt`).
- `morenosanchez2008metabolic`. Moreno-Sánchez, Saavedra, Rodríguez-Enríquez and Olín-Sandoval 2008, *J Biomed
  Biotechnol* 2008:597913, a review. PMID 18629230, PMC2447884,
  [doi:10.1155/2008/597913](https://doi.org/10.1155/2008/597913). PubMed connector's full-text tool (the pass; saved
  `label_audit_ph_control_1207/saved/PMC2447884.txt`); the check verified the quotations in that copy.
- `wilson2019ten`. Wilson and Collins 2019, *eLife* 8:e49547. PMID 31769410, PMC6879303,
  [doi:10.7554/eLife.49547](https://doi.org/10.7554/eLife.49547). PubMed connector's full-text tool (the pass; saved
  `saved/PMC6879303.txt`); the check verified the quotations in that copy.
- `gutenkunst2007universally`. Gutenkunst et al. 2007, *PLoS Comput Biol* 3(10):1871-1878. PMID 17922568,
  PMC2000971, [doi:10.1371/journal.pcbi.0030189](https://doi.org/10.1371/journal.pcbi.0030189). PubMed connector's
  full-text tool (the pass; saved `saved/PMC2000971.txt`); the check verified the quotation in that copy.
- `pacini2022identification`. Pacini 2022, *Econometrics* 10(1):10. Not in PubMed.
  [doi:10.3390/econometrics10010010](https://doi.org/10.3390/econometrics10010010). An excerpt through Consensus
  (the pass; not returned to the check); the publisher's page, `www.mdpi.com/2225-1146/10/1/10`, read with
  `experiments/read_public_page.py` (the writing step; saved
  `records_1207/work_E/pages_fulltext/d25a17de0d7a7a15.html`). **The two fragments quoted from it in section 5 are
  from MDPI's page.**
- `wieland2021structural`. Wieland, Hauber, Rosenblatt, Tönsing and Timmer 2021, *Curr Opin Syst Biol* 25:60-69, a
  review. Not in PubMed or Europe PMC. [doi:10.1016/j.coisb.2021.03.005](https://doi.org/10.1016/j.coisb.2021.03.005).
  Abstract and excerpts through Consensus (the pass and the check). **The two sentences of section 5 on the cost of
  the profile likelihood and on fixing parameters are quoted from the authors' version, arXiv:2102.05100v2 of 12
  March 2021** (the writing step; saved `work_E/pages_fulltext/4e1f281afea1a79f.pdf`), not from the version of
  record: `www.sciencedirect.com` answered HTTP 403, a refusal, which was respected. The abstract's sentence ("the
  classical approach based on the Fisher information matrix has severe shortcomings") was confirmed by the check.

Abstract only (PubMed record), with excerpts through Consensus where named:
- `acerenza1990enzyme`. Acerenza and Kacser 1990, *Biochem J* 269(3):697-707. PMID 2390063,
  [doi:10.1042/bj2690697](https://doi.org/10.1042/bj2690697). The PMC copy (PMC1131644) was not read.
- `small1993responses`. Small and Kacser 1993, *Eur J Biochem* 213(1):625-640. PMID 8477733,
  [doi:10.1111/j.1432-1033.1993.tb17802.x](https://doi.org/10.1111/j.1432-1033.1993.tb17802.x).
- `kholodenko1988how`. Kholodenko 1988, *FEBS Lett* 232(2):383-386. PMID 3378629,
  [doi:10.1016/0014-5793(88)80775-0](https://doi.org/10.1016/0014-5793(88)80775-0). Abstract, and full-text excerpts
  through Consensus (the pass).
- `zakhartsev2019sensitivity`. Zakhartsev and Ruoff 2019, *J Therm Biol* 83:195-198. PMID 31331519,
  [doi:10.1016/j.jtherbio.2019.05.017](https://doi.org/10.1016/j.jtherbio.2019.05.017).
- `luzia2022ph`. Luzia et al. 2022, *FEBS J* 289(19):6021-6037. PMID 35429225,
  [doi:10.1111/febs.16459](https://doi.org/10.1111/febs.16459). Abstract, and excerpts through Consensus (the pass);
  the PMC copy (PMC9790636) was not read. The same key is staged by the record
  `ph_optimum_compartment_tracking_2026-12-07.md`; the two drafts' fields are identical and one entry lands.
- `brocklehurst1976ph`. Brocklehurst and Dixon 1976, *Biochem J* 155(1):61-70. PMID 7241,
  [doi:10.1042/bj1550061](https://doi.org/10.1042/bj1550061). Abstract (PubMed), and one full-text excerpt through
  Consensus, which is where "Such profiles need not be symmetrical bell-shaped curves" was read; the PMC copy
  (PMC1172802) was not read (the PubMed connector returned no full text for it to the check of this record). On 8
  December 2026 the check of this record, and then the step that applied its corrections, read Consensus's full text
  of the article, a scan with faults of character recognition: that sentence is in its introduction, and the string
  the pass quoted is under "(3) The pH-dependence of kcat./Km", paragraph (a).
- `raue2009structural`. Raue et al. 2009, *Bioinformatics* 25(15):1923-1929. PMID 19505944,
  [doi:10.1093/bioinformatics/btp358](https://doi.org/10.1093/bioinformatics/btp358).
- `kreutz2018easy`. Kreutz 2018, *Bioinformatics* 34(11):1913-1921. PMID 29365095,
  [doi:10.1093/bioinformatics/bty035](https://doi.org/10.1093/bioinformatics/bty035).
- `vinnakota2006dynamics`. Vinnakota, Kemp and Kushmerick 2006, *Biophys J* 91(4):1264-1287. PMID 16617075,
  [doi:10.1529/biophysj.105.073296](https://doi.org/10.1529/biophysj.105.073296). Found through Consensus by the
  check and read again in PubMed by the writing step; the PMC copy (PMC1518652) was not read.
- `wu2026pet`. Wu et al. 2026, *Metab Eng* 94:202-212 (online 11 December 2025). PMID 41386341,
  [doi:10.1016/j.ymben.2025.12.003](https://doi.org/10.1016/j.ymben.2025.12.003). Found through Consensus by the
  check and read again in PubMed by the writing step.

Abstract only, not in PubMed:
- `rothenberg1971identification`. Rothenberg 1971, *Econometrica* 39(3):577 (both indexes give the first page
  only). [doi:10.2307/1913267](https://doi.org/10.2307/1913267). The abstract through Consensus (the pass and the
  check). **The sentence quoted whole in section 5 is from OpenAlex's copy of the abstract** (the writing step; saved
  under `work_E/pages_openalex/`).

A proceedings paper, read as an excerpt:
- `li2024optimal`. Li and Janson 2024, *Advances in Neural Information Processing Systems* 37, pages 109233-109282
  (NeurIPS 2024). [doi:10.52202/079017-3468](https://doi.org/10.52202/079017-3468). The introduction through
  Consensus (the pass and the check). A conference paper with programme-committee review; fields from Crossref,
  confirmed against OpenAlex. **Both sentences of section 5 are also in the authors' version, arXiv:2409.09951v1 of 16
  September 2024**, introduction, word for word but for a typographic apostrophe in "component's" (the check of this
  record, 8 December 2026; `arxiv.org/pdf/2409.09951`, SHA-256 `0ee61fb0...`, extracted again by the step that
  applied the corrections). The proceedings text was not read.

Named and not read, or not relied on:
- `fell1992metabolic`. Fell 1992, *Biochem J* 286(Pt 2):313-330, a review. PMID 1530563,
  [doi:10.1042/bj2860313](https://doi.org/10.1042/bj2860313). Not read: PubMed holds no abstract and the connector
  returned no text for PMC1132899. Not quoted.
- `ref32_kacser1973` (Kacser and Burns 1973, PMID 4148886) and `ref33_heinrich1974` (Heinrich and Rapoport 1974,
  PMID 4830198), both already in `docs/references.bib`. Not read: neither has an abstract in PubMed. What is
  attributed to them is as `kholodenko1988how` and `morenosanchez2008metabolic` report it.
- `sheikholeslami2025utilizing`. Sheikholeslami et al. 2025, *Proceedings of the 5th Workshop on Machine Learning
  and Systems* (EuroMLSys '25), pages 230-237. [doi:10.1145/3721146.3721957](https://doi.org/10.1145/3721146.3721957).
  A workshop paper whose review was not determined; kept, never cited alone, and nothing here rests on it.

Peer review. Every work relied on is a journal article or a NeurIPS paper; none is a preprint. The authors' arXiv
version of `wieland2021structural` is the manuscript of a published, refereed review and is cited as that work, with
the version read named beside each quotation. For *Econometrica*, *Econometrics* and *Current Opinion in Systems
Biology* the journal's review policy was not read, as the bibliography draft says of
`rothenberg1971identification`, `pacini2022identification` and `wieland2021structural`; Pacini's article itself
records a referee (its note 3 on the saved page: "As a referee has pointed out, necessary and sufficient conditions
for (local) identification require different assumptions"). Whether an unread review policy of an established journal
makes a work one of undetermined review under the rule of 2 December 2026 is the owner's reading of their own rule
and is not settled here; Rothenberg's criterion is cited in section 5 together with Pacini's restatement of it, and
the two are not independent of each other, so on that reading the sentence would need a third source or a written
derivation (added 8 December 2026 from the check of this record, E6).

Licences, read on 8 December 2026: the first two by the step that assembled this record, the next four by the check
of this record and again, the same day, by the step that applied its corrections (the three Europe PMC files and the
arXiv page fetched a second time with `experiments/read_public_page.py`, each byte-identical to the check's copy by
SHA-256). No data is taken from any source; the record quotes sentences. When this paragraph was first written no
file of any source was kept in the repository; the saved pages are now beside the record (see "Saved pages").
- `heuett2008linear`: "This is an Open Access article distributed under the terms of the Creative Commons
  Attribution License (http://creativecommons.org/licenses/by/2.0)" (the licence element of the saved Europe PMC
  XML).
- `pacini2022identification`: "Licensee MDPI, Basel, Switzerland. This article is an open access article distributed
  under the terms and conditions of the Creative Commons Attribution (CC BY) license (
  https://creativecommons.org/licenses/by/4.0/ )." (the saved MDPI page).
- `gutenkunst2007universally`: "This is an open-access article distributed under the terms of the Creative Commons
  Attribution License, which permits unrestricted use, distribution, and reproduction in any medium, provided the
  original author and source are properly credited." (the licence element of Europe PMC's full-text XML of
  PMC2000971). The sentence names no version; "CC BY 4.0" was the PubMed connector's reading and is not the
  article's.
- `morenosanchez2008metabolic`: "This is an open access article distributed under the Creative Commons Attribution
  License, which permits unrestricted use, distribution, and reproduction in any medium, provided the original work
  is properly cited." (the same element of PMC2447884; no version named).
- `wilson2019ten`: "This article is distributed under the terms of the Creative Commons Attribution License, which
  permits unrestricted use and redistribution provided that the original author and source are credited." (the same
  element of PMC6879303; the words "Creative Commons Attribution License" link to
  `http://creativecommons.org/licenses/by/4.0/`).
- `wieland2021structural`: the arXiv abstract page of version 2, the version read, links
  `http://creativecommons.org/licenses/by/4.0/` under the title "Rights to this article"
  (`arxiv.org/abs/2102.05100v2`). Crossref's record links CC BY 4.0 for the version of record, which was not read.
- `li2024optimal`: the arXiv abstract page of the authors' version links arXiv's non-exclusive distribution licence
  (`arxiv.org/licenses/nonexclusive-distrib/1.0/`) under the same title (`arxiv.org/abs/2409.09951`, saved by the
  check of this record). That licence's page reads "I grant arXiv.org a perpetual, non-exclusive license to distribute
  this article." (`arxiv.org/licenses/nonexclusive-distrib/1.0/license.html`, read 8 December 2026 by the step that
  applied the corrections); it grants the right to arXiv and names no other reader, so the PDF is not kept in the
  repository. The proceedings' licence was not read.
- The works held as abstracts were not checked.

Renderings of three quotations, noted by the step that assembled this record when it searched every quotation in
the saved copies on 8 December 2026. (i) `morenosanchez2008metabolic`: the saved copy has double quotation marks
around the word "limiting", written here as single marks inside the quotation; and it sets the response-coefficient
expression on a line of its own as equation (11), with subscript and superscript markup, where section 3.1 writes it
inline. (ii) `wieland2021structural`: the text taken from the arXiv PDF breaks the last word of the first sentence
at a line end ("re-" and "optimisation"), so whether the authors write "reoptimisation" or "re-optimisation" cannot
be told from that copy. (iii) The quotations of `li2024optimal`, the full-text excerpt of `brocklehurst1976ph` and
the excerpts of `kholodenko1988how` and `luzia2022ph` beyond their abstracts rest on text returned by Consensus, of
which the earlier steps kept no copy; they are in the pass's report and the check as quoted here. The check of this
record found both `li2024optimal` sentences in the authors' arXiv version 1 and both `brocklehurst1976ph` strings in
Consensus's full text of the article; the two Brocklehurst and Dixon passages are saved as Consensus returned them
(`fix_step/consensus_brocklehurst1976_passages.txt` in the pages folder). The excerpts of `kholodenko1988how` and
`luzia2022ph` beyond their abstracts stay without a copy; this record quotes nothing from them that is not in the
abstracts. Every other quotation from a
source was found in a saved copy or, for abstracts, was seen in the PubMed record by the writing step (its log,
step 4); the repository's quotations are in the files named at `f79c98c4`, and the two of row 9.135 marked as read
at `6c70cdfa` are in the row at that commit.

Saved pages. They were first written to the session's scratch directory, which can be cleared; on 8 December 2026
(the check of this record, E8) they were copied beside this record, into
`ph_optimum_identifiability_controls_2026-12-07_pages/`, whose folders are: `pass_saved/` (the pass: three connector
full texts; in scratch `label_audit_ph_control_1207/saved/`), `check_saved_verify/` (the check of the pass: Europe
PMC's XML of Heuett et al., with its address, time and SHA-256; `label_audit_ph_control_1207/saved_verify/`),
`writing_step/pages_epmc/`, `pages_crossref/`, `pages_openalex/` and `pages_fulltext/` (the writing step: the index
records behind the bibliography, MDPI's page of Pacini 2022 and the arXiv PDF of Wieland et al., each with address,
time and SHA-256; log `writing_step/fetch_E.log`; `records_1207/work_E/`), `assembling_step/` (Europe PMC's records
of the 15 PubMed works, read 8 December 2026; `fable_queue_1208/S5_work/pages_E/`), `record_check/` (the check of
this record: Europe PMC's full-text XML of PMC2000971, PMC2447884 and PMC6879303 and the arXiv abstract pages of
2102.05100v2 and 2409.09951; `fable_queue_1208/S5E_check_work/pages/`) and `fix_step/` (the step that applied the
check's corrections: the same three XML files and the first arXiv page read again, arXiv's page of its
non-exclusive licence, and the two passages of Brocklehurst and Dixon as Consensus returned them). The section's
paths under `saved/`, `saved_verify/` and `work_E/`
name the scratch folders; the same files are in the folders just listed, and each sidecar's `saved_as` field keeps the
scratch path the file was first written to. One file is not copied: the check's PDF of Li and Janson's arXiv version
(`0ee61fb02369dc97.pdf`, 4,177,310 bytes), because arXiv's non-exclusive licence grants a right to distribute it to
arXiv alone (section 9, "Licences");
its sidecar, with the address, the time and the SHA-256, is in `record_check/`, and a script can fetch the file again.
Whether the folder is committed with the record, and with it the 4.4 MB arXiv PDF of Wieland et al. (CC BY 4.0), is
for the session that files the record. Abstracts read in the PubMed connector and text returned by Consensus have
no saved copy, the two Brocklehurst and Dixon passages aside. One address refused the reader,
`www.sciencedirect.com` (HTTP 403, for the version of record of
`wieland2021structural`), and the refusal was respected; `doi.org` led there through `linkinghub.elsevier.com`.
Transient answers (Crossref's robots file, HTTP 429 three times; one Europe PMC search that timed out) were
repeated on the same host, except the timed-out search for Rothenberg 1971, which was not needed. No page text
addressed to an AI assistant was found.

## Corrections after the check (8 December 2026)

Written on 8 December 2026 by the step that applied the check's corrections (Fable 5.2, `claude-fable-5-2`; log
`ph_optimum_identifiability_controls_2026-12-07.fix.progress.md` beside this file). The check
(`ph_optimum_identifiability_controls_2026-12-07.check.md`) found nothing blocking and eight minor points, E1 to E8.
Each was checked again against its source before any edit; all eight were found real, none is disputed, and each is
applied in place. The record as it stood before these edits is kept in the session's scratch directory
(`fable_queue_1208/S5-E_round2_prefix/`). No finding of the record changes, nothing is ruled, and no result of the
run of 7 December 2026 is stated.

| | Finding | Re-read by this step | Correction, and where |
|---|---|---|---|
| E1 | Four works named "unverified" in section 9's licences now have their licence read | Europe PMC's `fullTextXML` of PMC2000971, PMC2447884 and PMC6879303 and `arxiv.org/abs/2102.05100v2`, each fetched again with `experiments/read_public_page.py` (one transient timeout, repeated on the same host) and each byte-identical by SHA-256 to the check's copy; the licence elements and the "Rights to this article" link read in them | Section 9, "Licences": the two bullets naming four works unverified are replaced by the three sentences quoted and the arXiv page's link; the paragraph's opening says who read what. Section 8: "names four works as unverified" becomes "and the check of this record read four more". A line on the licence of Li and Janson's arXiv version is added (see E8) |
| E2 | Two of the Consensus-only quotations have a second reading, and the pass's Brocklehurst string is in the paper | Li and Janson: the check's saved PDF of arXiv:2409.09951v1, text extracted again; both sentences in the introduction. Brocklehurst and Dixon: Consensus's full text by DOI, read again; both strings found, in the introduction and under "(3) The pH-dependence of kcat./Km", paragraph (a) | Section 3.1, fourth bullet: a dated parenthesis after "The sense is as the pass gave it." Section 9: the entries of `brocklehurst1976ph` and `li2024optimal`, and item (iii) of "Renderings", where "of which no copy exists" becomes "of which the earlier steps kept no copy" with what was found. Section 8: one line that the proceedings text of Li and Janson was not read |
| E3 | Four more statements that no planted pH harness exists, beside the two the paragraph of 8 December already corrects | The branches: `ph-controls-1207` is local, `experiments/ph_optimum_planted_controls.py` is on it and not on `origin/main` at `5a6cd996` | The paragraph of 8 December names sections 0.1 (point 4), 6 and 8; each of the four statements (section 0.1 point 4; section 6, first paragraph and "Order"; section 8) carries a dated pointer, its own words kept |
| E4 | Table 0.2, row K5, names the third row of section 5, which K5 does not concern | Section 5's table and K5 in the earlier check: the third row holds only the abstract's sentence, which that check confirmed | "second, third, fourth and sixth rows" becomes "second, fourth and sixth rows" |
| E5 | Section 7 is marked against `6c70cdfa` for questions 1 and 2 only | Row 9.135 on `origin/main` at `5a6cd996`: "open: the learned width's start and bounds (after the curation pass), whether the weight is rescaled to 1 at rest, whether the deviation term is made live" | Section 7, one sentence at the end: questions 1 and 2 are still among the row's open points; questions 3 and 4 are in no row and have not been put to the owner |
| E6 | The "Peer review" paragraph does not carry the draft's "the journal's review policy was not read" | The bibliography draft's three notes; note 3 of Pacini's article on the saved MDPI page | Section 9, "Peer review": the sentence on the three journals, Pacini's note 3, and the question the check leaves to the owner (whether an unread policy makes a work one of undetermined review), stated as a question |
| E7 | "the encoder has no per-edge scale" is true of learned scales only | The encoder at `f79c98c4`: line 1012's docstring on `edge_weight`, and its learned parameters, none of which is per edge | Section 1, last bullet: "no learned per-edge scale (it reads fixed per-edge magnitudes, decision 4.11 ...)". The conclusion for world B of C2 is unchanged |
| E8 | The saved pages were only in scratch | The seven scratch folders, file by file as copied; the arXiv abstract page of 2409.09951 and arXiv's page of its non-exclusive licence, for the one PDF left out | The pages are copied beside the record, into `ph_optimum_identifiability_controls_2026-12-07_pages/`; section 9, "Saved pages", is rewritten to name the folders, and section 8's line follows. One PDF stays in scratch for its licence, with its sidecar copied |

Three further edits follow from the check having run, and answer no numbered finding: the last sentence of the
paragraph of 8 December and the last line of section 8 said the new text had had no independent check, and now say
that it has had one and that the edits listed here have not; and section 9's "Licences" paragraph said no file of
any source was kept in the repository, which the copied pages change. The bibliography draft beside this file was
changed in two notes only (`pacini2022identification` and `wieland2021structural`, each of which said the licence
"was not verified on the article"): a dated sentence is added to each saying where the licence has since been read.

Still unconfirmed after the check and this step, as the check lists them: the wording of the version of record for
Wieland et al.'s two sentences and of the proceedings text for Li and Janson's two; item M1's trade, not traced
through the pooling path; the full-text excerpts of Kholodenko 1988 and Luzia et al. 2022 read through Consensus, of
which this record quotes only what the abstracts hold; and whether the criteria of `eb838355` preceded the first run,
which rests on the commit's time against the earliest run log in scratch.

**Added 9 December 2026: the code is on `main`.** `experiments/ph_optimum_planted_controls.py` and
`tests/test_ph_optimum_planted_controls.py` landed on `main` on 9 December 2026 as rebased copies of branch
`ph-controls-1207`'s commits, so their hashes there differ from the ones this record names. The commits named here,
`eb838355` to `4b3b3806`, which the run used, stay on `origin/backup/2026-12-08/ph-controls-1207`.
