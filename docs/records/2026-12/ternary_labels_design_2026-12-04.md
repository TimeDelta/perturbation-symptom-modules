# Confirmed negatives stored as -1: a design and sourcing pass for the owner to rule on

Fable pass (claude-fable-5-2, no fallback), 4 December 2026, on `main` at `482efec`. It recommends and rules nothing:
no code, registered value or decision row was changed. Progress log:
`docs/records/2026-12/ternary_labels_design_2026-12-04.progress.md`. Saved pages (each with its address, time and
SHA-256) are untracked, under `docs/records/2026-12/ternary_labels_design_2026-12-04/` in the worktree and copied to
`data/raw/public_pages/ternary_labels_design_2026-12-04/`.

The direction, in the owner's words (3 and 4 December 2026): "I was saying confirmed negative should be stored as -1
and make symptoms ternary"; and, on whether the -1 set is the pairs already marked as evidenced negatives or a wider
set, "existing ... unless you can source more".

**A limit on every count below.** This container holds `data/releases/v0.4` and the providers' raw files, and no v5
table. So no count was taken on the current graph or evidence table. Counts quoted from decision rows are history and
carry their build and date; counts taken in this pass are on provider files alone and say so.

Notation: f is the head's probability that the link is real (the noisy-OR output); pi the labelling propensity; b the
false-report rate; a the power behind a confirmed negative. "Cell" and "pair" both mean one (perturbation, symptom).

## 1. Short answers

1. **The likelihood already has the third term.** The registered `label_likelihood` (decision 9.90, item 34d) costs
   an evidenced negative `-log(1 - a f)`, beside `-log(b + (1 - b) pi f)` for a positive and
   `-log(1 - b) - log(1 - pi f)` for an unlabelled pair. What is binary today is the storage (`outcomes` is 0 or 1 and
   a separate boolean `evidenced_negative` comes from the label selection) and the scoring. So the ruling changes
   three things, not the form: where the negative is stored, what supplies a, and what the evaluation reads.
2. **Recommended form**: keep `-log(1 - a f)` for a -1, and define a as one minus a likelihood ratio,
   `a = 1 - min(1, P(result | the link is real) / P(result | no link))`, the link "real" at the smallest effect the
   positive label rule itself keeps. This is the "power proper" 9.90 left open as (d). The placebo weight is kept only
   as the fallback where a source states no counts.
3. **Count 3** can now be defined, because a contrast needs a confirmed absence at one end: a *fall* (a weaker
   perturbation is +1, a stronger one covering it is -1) and a *rise* (-1 then +1). The definition is section 4. The
   honest expectation is a count near zero on this table.
4. **Evaluation**: the registered primary score needs no change (a -1 is a non-positive there, as an evidenced
   negative already is). A descriptive reading of positives against confirmed negatives is proposed beside it. The
   strata and eras of item 38 need one wording change and no change of computation.
5. **Sourcing**: beyond the existing set, roughly 100 to 300 further pairs are sourceable under strict rules (most
   of them gene pairs on intellectual disability), under 1,000 at the loosest. Against about 87,000 unlabelled pairs
   on v5 (22 October 2026, history) this is well under 1 percent of cells.

## 2. What the code holds today

Read at `482efec`.

- `mechanistic_pathway_learning/models/positive_unlabelled_likelihood.py`, `pair_code_lengths`: three terms selected
  by two 0/1 tensors, `labelled_positive` and `evidenced_negative`, "never both 1; a pair with neither is unlabelled".
  At pi = 1, b = 0, a = 1 it is the plain cross-entropy.
- `mechanistic_pathway_learning/evaluation/experiment_data.py`, lines 605 to 685: an evidenced negative arrives only
  through a label selection row with `counts_as_negative`. The loader sets the outcome to 0, keeps `label_mask` True
  and sets `evidenced_negative` True. `evidenced_negative_power` is None on every load: "They are exposed and nothing
  reads them yet".
- So a comes from `assessment_power_matrix`: the placebo weight file's `n_effective / (n_effective + 214.39)`, else
  0.5. Decision 9.90, choice (4), says of it: "**is not a power**: it is a shrinkage weight, 0 at no participants, 1
  in the limit and 0.5 at the median drug by construction".
- The head (`noisy_or_pathway_module_model.py`) never sees a label. It gives
  `f = 1 - (1 - leak_s) prod_k (1 - link_ks activation_k)`, with `activation_k = sigmoid(w_k . pooled field + bias_k)`.
- Scoring (`ranking_and_calibration_metrics.per_symptom_auprc`, `run_main_model.macro_auprc`) hands the outcome column
  to scikit-learn's `average_precision_score`. An evidenced negative is a 0 there, the same as an unlabelled cell.
- `research_strata_and_eras.py` knows positives, cells set aside, and `UNLABELLED_CELL`; no negative class.

The recorded sizes (history: `graph_full_neuronal_split_binders_drugs_v5`, `evidence_full_v5`,
`better_v2_full_v5_placebo_negative`, 22 October 2026, decision 9.90): 4,446 labelled positives, 87,042 unlabelled
pairs, 70 evidenced negatives, all drug pairs, with a mean a of 0.48 (range 0.057 to 0.772).

## 3. How a -1 enters the likelihood (item 1)

### 3.1 The per-pair terms, a -1 against a 0

| stored | meaning | cost in nats | largest cost | pull at small f |
| --- | --- | --- | --- | --- |
| +1 | labelled positive | `-log(b + (1 - b) pi f)` | unbounded as f goes to 0 (b = 0) | towards 1 |
| 0 | unlabelled | `-log(1 - b) - log(1 - pi f)` | `-log(1 - pi)`, bounded | pi, about 0.2 |
| -1 | confirmed negative | `-log(1 - a f)` | `-log(1 - a)`, unbounded as a goes to 1 | a, up to 1 |

Two differences matter. A 0 can never force a link to zero, because silence costs at most `-log(1 - pi)`; a -1 with a
near 1 can. And at small f a -1 pulls up to 1/pi, about five times, harder than a 0.

### 3.2 What supplies a: the options

- **L1, recommended: a is one minus a likelihood ratio.** A confirmed negative is a result D of an assessment (0 of n
  individuals; a ratio with its interval; two arms with counts). Write `LR = P(D | link real) / P(D | no link)`. Then
  `P(D) ∝ (1 - f) + f LR = 1 - (1 - LR) f`, so the registered term `-log(1 - a f)` is exact with `a = 1 - LR`, capped
  at 0 when the result favours the link. This is a derivation, not a borrowed formula; it is three lines and is
  checked numerically below.
  "Link real" needs an effect size. The version closest to the labels' own meaning is the smallest effect the positive
  label rule keeps (`experiments/build_label_selection.py`): for a gene pair, a frequency of 0.30 among carriers; for a
  drug pair, the label rule's 1 percent, read as an excess over placebo of one percentage point. One reference per
  perturbation type, so a positive and a negative mean the same thing by "link".
  - Individuals (Phenopacket Store, 0 observed of n assessed): `LR = 0.7^n`, so a = 0.30 at n = 1, 0.51 at 2, 0.88 at
    6, 0.97 at 10.
  - A ratio with a 95 percent interval (a meta-analysis): normal likelihood on the log scale.
  - Two arms with counts (the 41 pairs of `configs/placebo_negative_weights.csv` that state arm sizes): binomial.
- **L2: every -1 is a plain negative, a = 1.** Simplest, and what "ternary" suggests at first reading. It treats one
  unaffected individual like a 124,000-participant meta-analysis, and every -1 has unbounded cost.
- **L3: storage only.** a stays the placebo shrinkage weight or 0.5. Nothing registered changes. a is still "not a
  power", and the 9.92 sources (individual counts, rate ratios) are still read by nothing.
- **L4: a risk combination from the positive-negative-unlabelled literature.** Sakai et al. 2017 "extend PU
  classification to also incorporate negative data" by combining a positive-negative and a positive-unlabelled risk
  with a mixing weight. It is not a likelihood, so it breaks the owner's "each label should only be counted once in
  the MDL calculation". Not recommended.

One caution from that literature applies to every option. Hsieh, Niu and Sugiyama 2019 study exactly this case, "a
non-representative N set that contains only a small portion of all possible N data". The -1 pairs are that: a pair
gets assessed because someone suspected it. So the -1 set must never be used as a sample of the negatives (to estimate
a base rate, a propensity or a false-report rate as if it were representative). Under L1 it is not: each -1 enters
only through its own term.

**The check, on published numbers** (reference ratio 1.25 / 1.5 / 2.0; the reference is the owner's to set):

| comparison | ratio (95% interval) | a at 1.25 | a at 1.5 | a at 2.0 |
| --- | --- | --- | --- | --- |
| statins, depression (CTT 2026) | 0.95 (0.89 to 1.01) | 1.000 | 1.000 | 1.000 |
| statins, cognitive impairment | 0.96 (0.86 to 1.07) | 1.000 | 1.000 | 1.000 |
| varenicline, depression (Thomas 2015) | 0.96 (0.75 to 1.22) | 0.890 | 0.998 | 1.000 |
| varenicline, irritability | 0.98 (0.81 to 1.17) | 0.965 | 1.000 | 1.000 |
| varenicline, aggression | 0.91 (0.52 to 1.59) | 0.432 | 0.773 | 0.977 |
| varenicline, suicidal ideation | 0.58 (0.28 to 1.20) | 0.654 | 0.889 | 0.989 |
| varenicline, suicide or attempt | 1.67 (0.33 to 8.57) | 0 | 0 | 0 |
| beta-blockers, depression (Riemer 2021) | 1.02 (0.83 to 1.25) | 0.847 | 0.999 | 1.000 |
| varenicline, insomnia (a known effect) | 1.56 (1.36 to 1.78) | 0 | 0 | 0 |

The form does what is wanted: a wide interval ("no evidence of an increased risk of suicide or attempted suicide",
0.33 to 8.57) gives a = 0 and so is no negative at all, and a real effect gives 0. A ratio is not the registered
reference (an excess of one percentage point needs the placebo rate); the table shows the behaviour, not final values.

### 3.3 Is the placebo-negative-weight mechanism subsumed or kept?

Subsumed where a source states counts, kept as the fallback where it does not. `--placebo-negative-weight` as a loss
weight belongs to the `weighted` arm only and is untouched. Under L1 the 41 pairs with arm sizes take a binomial a
from their own arms; the 20 without take 0.5 as registered. That replaces a registered value for 41 pairs, so it needs
the amendment of section 5.

Two smaller choices under any option, both the owner's:

- **The propensity anchor.** `pi_0(t, s) = w + (1 - w) r(t, s)`, r "the labelled share of the cell's counted pairs".
  A -1 pair is in that denominator today. The propensity is about pairs nobody assessed, so the -1 pairs should leave
  it: r = positives / (positives + unlabelled). At 70 pairs of 91,558 the change is far below any reported digit.
- **The false-report rate b.** 9.90 held b at 0 partly because "no label source states explicit negatives". A label
  positive that a controlled comparison turns into a -1 is an observed false report, so b for drug labels becomes
  measurable, as 9.90 (c) foresaw. Not proposed here; it would be its own decision.

### 3.4 What it does to the noisy-OR head

The head's form does not change. Three consequences, the first a real limit.

1. **f cannot go below the symptom's leak.** `f >= leak_s` for every perturbation, and the leak is shared by all of
   them (apart from one degree slope). So a -1 on symptom s costs at least `-log(1 - a leak_s)` whatever the modules
   do, and the only way to lower that is to lower the leak for every perturbation. On a symptom most drugs carry (the
   labelled share of somnolence among drugs was 0.87 on v5, history) one strong -1 fights every positive the leak
   explains. The noisy-OR has no path by which a perturbation makes a symptom *less* likely than background.
   Options: (a) leave the head and report, per symptom, the code length the -1 cells pay at the leak floor, so the
   limit is measured and disclosed; (b) add a protective term (a module that multiplies f down), which is a head
   change needing its own amendment and its own physiological case. Recommended: (a) now. Capping a below 1 only to
   soften this would be a numerical choice against the physiology and would need the justification the modelling rule
   asks for.
2. **A -1 is the only label that argues a module's node or link away.** Today a gate closes only under the sparsity
   penalty. A -1 on (p, s) pushes down the activation of every module p reaches that links to s.
3. **A -1 on "induces" is not a +1 on "relieves".** The relations have separate link matrices; no-effect is not
   relief. The storage should say so.

### 3.5 Storage

The owner's direction is the matrix itself: -1, 0, +1. Sites that assume 0/1 on a variable named `outcomes` (a floor,
by grep at `482efec`): `.sum(` on 10 lines in 9 files, `.mean(` on 2, `== 0` on 3, and 35 lines in 10 files that call
`average_precision_score` or `roc_auc_score`, which refuse or misread a three-valued target. `outcomes > 0` (31
lines) is already safe. Recommended: the loader writes -1 where it now sets the flag; `evidenced_negative` becomes a
derived view (`outcomes < 0`) so existing readers keep working; one helper gives the positive indicator and every
metric and count reads it; a test fails if a metric is handed a three-valued column. `label_mask` stays as it is: a
masked pair is "neither", which is a fourth state and not the same as 0.

## 4. Count 3 of decision 9.81 (item 3)

Count 3 is "the labelled contrasts that can separate a saturation in the field from the head's". It was left
undefined because, under positive-unlabelled labels, an outcome of 0 says nothing
(`experiments/measure_saturation_counts.py`, item 3 of its docstring).

**Why a -1 is what it needed.** Both saturations only matter where a stronger perturbation produces *less* than
proportional scaling predicts. "Less" is only observable as a confirmed absence. With 0 meaning "not stated", a
stronger perturbation without the symptom contradicts nothing.

**What can and cannot be separated, stated plainly.** No single pattern of labels is impossible for the head: its
modules read the field through signed weights, so it can fit a symptom that falls with dose by spending a module with
an opposing readout. The difference is in *where* the flattening sits. The head flattens one symptom at a time, after
pooling. A saturation in the field flattens a node, and with it every symptom read downstream of that node, and it
can turn a rise into a fall where a saturated excitatory path meets an unsaturated inhibitory one. So "can separate"
is defined as: the cells on which the two fits can differ in code length. That is a count of opportunities, and an
upper bound on what the labels can show.

**Draft definition.**

> A *contrast* is an ordered pair of perturbations (u, v) and a symptom s such that:
> (i) both cells are confirmed: each of (u, s) and (v, s) is +1 or -1, kept by the label selection;
> (ii) v *covers* u: on the settled linear state the script already computes (the registered propagation at fixed
> gains), at every node u moves by more than the loop's tolerance, v moves in the same direction by at least as much;
> (iii) the labels differ.
> A contrast is a **fall** when u is +1 and v is -1, and a **rise** when u is -1 and v is +1.
>
> **Count 3a**: the falls and the rises, each split by perturbation type and by the kind of covering: the same seeds
> at a larger magnitude; a superset of seeds with the same signs; a gene's loss against a drug on its product; a
> combination against a part.
> **Count 3b**: of the falls, those where a candidate operator of item 37f fires for v (count 2's firing pairs) at a
> node upstream of a node u reaches, and an oppositely signed path from v's seeds reaches the same node without
> passing a firing node. These are the falls a field saturation could produce. Of the rises, those where the operator
> fires for both u and v on every path into u's reach: a rise there argues *against* that operator's headroom.
> **Count 3c**, after 37f is built: on the 3a cells, the summed code-length difference between the linear field and
> the saturating field under the same head and module count.
> Each contrast is reported with the a of its -1 cell; a contrast whose a is below 0.5 is listed and not counted.
> Covering pairs with identical inputs and opposite confirmed labels are counted apart as **twins**: no model of this
> class fits them, so they bound label noise and separate nothing.

**What to expect.** A contrast needs a -1 and a +1 on the same symptom for two perturbations of which one covers the
other. With about 70 drug negatives and at most a few dozen gene negatives, and with no dose in a drug's input (occupancy
is not built, decision 8.1, so one drug is one perturbation at one strength), count 3a is likely zero or in single
digits. That would itself be the finding:
on this table the labels cannot tell a saturation in the field from the head's, and item 37f rests on its sourced
physiology alone, which is what the modelling rule already puts first. The count is taken on the v5 rebuild; it
cannot be taken here.

**Limits of the definition.** Covering is computed at fixed gains, not at fitted ones. Node-by-node covering does not
make the head's reading monotone, because pooling mixes signs; so a fall is evidence, not proof. Count 3b is a
pre-build proxy, as count 2 is. Which margin and which gains the covering is read at are the owner's, as for count 2.

## 5. Draft amendment text for the registered label_likelihood (item 2)

Drafted for L1. Under L3 nothing registered changes; under L2 the second paragraph reduces to "a = 1". The next free
amendment item was 41 and the next free decision id 9.162 when this was written; both are read again before use.

> **41. A confirmed negative is stored as -1 and the labels' likelihood reads three stored values** (the owner, 3 and
> 4 December 2026: "confirmed negative should be stored as -1 and make symptoms ternary"; the -1 set is the
> "existing" evidenced negatives "unless you can source more"; decision 9.90, amending item 34d). The outcome of a
> pair is +1 (labelled positive), 0 (unlabelled: not stated, never read as absent) or -1 (confirmed negative: a
> controlled comparison or an individual assessment looked for the symptom and did not find the effect). With f the
> probability that the link is real, a +1 costs -log(b + (1 - b) pi f), a 0 costs -log(1 - b) - log(1 - pi f) and a
> -1 costs -log(1 - a f). The three forms are those of item 34d; every counted pair still weighs one.
>
> **The power a.** a = 1 - min(1, LR), LR the probability of the assessment's result if the link is real divided by
> its probability if it is not. A link is "real" at the smallest effect the positive label rule keeps: a frequency of
> 0.30 among carriers for a gene pair, and an excess of one percentage point over the comparison arm for a drug pair.
> For k = 0 of n assessed individuals LR = 0.7^n; for two arms with counts LR is the ratio of binomial likelihoods;
> for a ratio reported with an interval LR is the ratio of normal likelihoods on the log scale. Where a source states
> no counts, a is item 3's n_effective / (n_effective + 214.39), and 0.5 where the label states no arm sizes, as
> item 34d registered for every evidenced negative.
>
> **The propensity anchor** r(t, s) is the share of positives among the cell's positive and unlabelled pairs on the
> fit rows; a confirmed negative is in neither count. b stays 0.
>
> **What this amendment does not change.** The noisy-OR head; H1, H2 and P1 and their order; the primary score, in
> which a confirmed negative is a non-positive as an evidenced negative was; `--equal-drug-shares`; item 25's split.
> A -1 on "induces" asserts nothing about "relieves".

Draft of the registered rule's `means` (the `value` either stays `positive_unlabelled`, whose third term this only
re-sources, or becomes `positive_negative_unlabelled` with the old name superseded; the owner's):

> Every pair the label selection keeps is counted once, at its code length: a labelled positive (+1)
> -log(b + (1 - b) pi f), an unlabelled pair (0) -log(1 - b) - log(1 - pi f) and a confirmed negative (-1)
> -log(1 - a f), f the probability that the link is real. pi at the median literature popularity is
> w + (1 - w) r(t, s), w = 0.2 and r(t, s) the share of positives among the cell's positive and unlabelled pairs on
> the fit rows. b is 0. a is one minus the likelihood ratio of the assessment's result (link real at the label rule's
> smallest kept effect, against no link), floored at 0; where a source states no counts, amendment item 3's
> n_effective / (n_effective + 214.39), 0.5 without arm sizes. Amends item 34d; decision 9.90.

## 6. The evaluation (item 4)

**The registered primary score.** Macro AUPRC ranks the kept positives of a held-out symptom above every other scored
cell. An evidenced negative is already one of those other cells. Under ternary storage a -1 stays a non-positive
there, so H1, H2 and P1 are computed on the same numbers as before. The only work is in code (section 3.5).
Recommended: no change to the primary score.

**What a real negative class adds.** For the first time some held-out cells are known to be absent rather than
unstated. Proposed, as a descriptive reading that enters no hypothesis and spends no alpha:

- *Concordance on confirmed cells*: pooled within perturbation type, the probability that a held-out positive is
  scored above a held-out -1 of the same symptom, with the count of pairs it rests on.
- *A one-sided check on f*: the mean f on held-out -1 cells beside the mean f on held-out unlabelled cells of the same
  symptoms. A model that has learned absence puts the first below the second.
- Both scored on f, not pi f (9.90 (f) is still open for the primary score; a -1 was assessed, so no propensity
  applies to it).

It cannot be more than descriptive. The registered rule scores a symptom with "at least five positives and one
negative"; with about 70 negatives over some 39 symptoms and a held-out share of one seventh, most symptoms will
have no held-out -1 at all. And the -1 cells are the suspected-and-refuted pairs, the hard ones, so a score against
them is not a score against negatives in general (Hsieh et al. 2019's point again).

**One fairness point for the owner.** The tested model reads the -1 cells in training. A baseline that has no
per-pair likelihood reads them as 0. If the -1 set grows, part of a difference in H1 could come from that. The
existing registered runs already have this at 70 pairs. Recommended: give every baseline with a per-pair loss the
same term, and name in the report the baselines that could not take it.

**Strata and eras (item 38).** No computation changes: strata bin "Every cell ... by its own count", so a -1 is
binned like any cell, and `kept = (data.outcomes > 0) & label_mask` is already correct for three values. Two wordings
do need an amendment, because they will be false as written: (g) "positive or unlabelled", and (d) "scored against
the same unlabelled cells of the held-out set". Draft: "positive, unlabelled or confirmed negative", and "scored
against the same cells of the held-out set that are not kept positives (unlabelled or confirmed negative)"; and the
record names the number of -1 cells in each stratum. That last number is worth having: confirmed negatives exist only
where a pair was studied, so they will sit in the *more* stratum, which is a direct view of the worry item 38 (g)
was written for.

## 7. Sourcing scope (item 5)

### 7.1 The existing set

| source | status | pairs | read where |
| --- | --- | --- | --- |
| label events never above placebo (SIDER arms) | registered, item 1 (d) | 61 in the file; 70 evidenced negatives on v5 | 9.90, 22 October 2026, history |
| Phenopacket Store exclusions, `root_or_study_complete` | built, flag off (9.92) | 21, of which 7 placed | 9.92, v5, 24 October 2026, history |
| statin meta-analysis (CTT 2026) | built, flag off (9.92) | 21 rows in `configs/statin_trial_negatives.csv`; 0 in the v5 table | 9.92 |

A question this raises: the owner's "existing" may mean the 70 that are marked today, or also the two 9.92 sources
that are built and switched off. This pass does not decide it (section 8).

### 7.2 Additional confirmed negatives that could be sourced

"Confirmed" is taken as the task states it: a controlled comparison reporting no effect of a drug on a symptom, or,
for genes, an assessment of affected individuals. Disproportionality in spontaneous reports (FAERS) is not a
controlled comparison, and mouse screens are not human; both stay soft classes as the owner ruled on 16 October 2026
("Leave it in since the negatives aren't labels").

**A. HPO disease annotations that exclude a feature** (counted in this pass on the provider's file,
`data/raw/hpo/phenotype.hpoa`, version 2026-09-02, sha256 e89aa39c8f97bf5a...; not mapped onto alleles or the
perturbation set). 733 rows carry the qualifier NOT (all with evidence TAS). Against the 41 constructs of
`docs/symptom_crosswalk_fine.csv` that have an HPO root, with genes from `genes_to_disease.txt`:

| rule | disease-symptom pairs | gene-symptom pairs |
| --- | --- | --- |
| NOT on the construct's own root | 28 | 36 |
| NOT on the root or an ancestor | 74 | 80 |
| NOT, or frequency "Excluded" or 0 of n, on the root | 186 | 178 |
| the same, root or ancestor | 446 | 434 |

Of the 28 root rows, 22 are intellectual disability (then anxiety 2, bradykinesia, parkinsonism, cognitive impairment
and mania 1 each). The 0-of-n rows state an n, so they fit L1 directly; a bare NOT states none and would take a
fallback. The 0-of-n rows share publications with Phenopacket Store and must be de-duplicated against it. HPO is
already a project source with its licence row in `docs/data_sources.md`.

**B. Phenopacket Store with broader ancestors**: 220 evidenced negatives, 200 placed (9.92, v5, 24 October 2026,
history), against 21 under the rule chosen. 9.92 records why the broad rule is risky ("Atypical behavior" excluded in
80 individuals would negate seven constructs). A newer release than the pinned 0.1.27 would add individuals; not read.

**C. Meta-analyses of placebo-controlled trials, curated by hand as the statin table was.** Four located and read in
this pass (abstracts; full text for the two open-access ones), each confirmed in a second index:

- Thomas et al. 2015, BMJ (PMID 25767129; CC BY-NC 4.0, read in the article): 39 trials, 10,761 participants,
  varenicline against placebo. "no evidence of an increased risk of ... suicidal ideation (0.58, 0.28 to 1.20),
  depression (0.96, 0.75 to 1.22), irritability (0.98, 0.81 to 1.17), aggression (0.91, 0.52 to 1.59)"; and
  "a reduced risk of anxiety (0.75, 0.61 to 0.93)". Candidates: 2 firm (depression, irritability), 3 that depend on
  the reference effect (aggression, suicidal ideation, anxiety).
- Riemer et al. 2021, Hypertension (PMID 33719510; closed access; abstract read in OpenAlex, since PubMed and Europe
  PMC hold only "[Figure: see text]" and the publisher's page is disallowed by its robots file): 285 trials, 53,533
  patients. "depression did not occur more commonly during β-blockers than during placebo (odds ratio, 1.02 [95% CI,
  0.83–1.25])". "The risk of bias was judged to be high in 79% of the studies." Four admitted drugs are beta-blockers
  (metoprolol, oxprenolol, pindolol, propranolol), so up to 4 pairs, fewer if the trials did not use all four; which
  they used needs the full text, which is not held.
- Anthenelli et al. 2016, Lancet, the EAGLES trial (PMID 27116918; closed access; abstract): 8,144 randomised;
  varenicline and bupropion against placebo. Its endpoint is "a composite measure of moderate and severe
  neuropsychiatric adverse events", so it supports the varenicline rows and is not itself one construct. Its
  per-event tables would need the full text.
- Huhn et al. 2019, Lancet (PMID 31303314; CC BY, read in the article): 402 trials, 53,463 participants, 32
  antipsychotics, with risk ratios against placebo per drug for sedation, akathisia and "use of antiparkinson
  medication", for example "0·46 (0·19 to 0·88; clozapine)". Fifteen admitted drugs are antipsychotics. A drug whose
  interval sits at or below 1 is a candidate; whether antiparkinson medication use stands for parkinsonism is a
  crosswalk ruling. A handful of pairs, to be read from figure 4 and the appendix.

Classes among the 110 admitted drugs with the same kind of literature, not searched in this pass: hypnotics,
antidepressants (suicidality by drug), cholinesterase inhibitors and memantine, melatonin, naltrexone, calcium
channel blockers. Each takes a second independent source per row under the manual curation rule.

**D. Placebo-controlled trial arms from ClinicalTrials.gov** (9.48, 9.92): on v5, 449 absence reports after the
systematic-assessment filter and 166 pairs the rule in use calls absent (24 October 2026, history). 9.48 also
measured that those absences were label positives 35 percent of the time against 40 percent of all trial pairs, so
the rule in use does not confirm absence; an interval rule (L1's a) would keep far fewer. This source is blocked: the
site's robots file disallows `/api/`, and whether the fetcher may query it is still the owner's (9.92). Not read here.

**E. SIDER beyond the existing rule**: none. A coarse count on `meddra_freq.tsv.gz` (not the registered comparison)
finds 1,095 compound-construct pairs with both arms across all of SIDER and 111 never above placebo, 352 and 35 among
admitted drugs. The registered rule already reads this file, so it adds pairs only as drugs are admitted.

**Rough count of additional pairs.**

| source | strict | loose | blocked by |
| --- | --- | --- | --- |
| A. HPO exclusions | 36 (bare NOT, root) to 178 (with 0 of n) | 434 | allele mapping; de-duplication against B |
| B. Phenopacket, broader ancestors | 0 beyond the 21 | about 200 | the exclusion rule (9.92) |
| C. curated meta-analyses | 10 to 20 from the four read | 30 to 60 over the unsearched classes | full texts; the reference effect |
| D. trial arms | tens | about 170 | the robots ruling |
| total | about 100 to 300 | under 1,000 | |

The gene side is mostly one symptom (intellectual disability). The drug side is small but is where the strongest
negatives are (a near 1).

### 7.3 Sources, refusals and licences in this pass

- Refused and respected: `www.ahajournals.org` (robots file), for Riemer 2021. Routes tried for its abstract: PubMed
  (no abstract), Europe PMC (no abstract), OpenAlex (abstract held, quoted above). Its full text is closed; the route
  left is a copy supplied by the owner.
- Not used: the ClinicalTrials.gov API (robots file, 9.92). Not searched: bioRxiv or medRxiv; no preprint is cited.
- Licences verified in the provider's own words: Thomas 2015, "distributed in accordance with the Creative Commons
  Attribution Non Commercial (CC BY-NC 4.0) license" (article XML, Europe PMC, PMC4357491); Huhn 2019, "This is an open
  access article under the CC BY license" (article XML, PMC6891890). Riemer 2021 and Anthenelli 2016 are closed
  access: no licence to redistribute text; a curated row would hold their numbers with a short quotation.
- No page read carried text addressed to an AI assistant.
- According to PubMed: [Thomas 2015](https://doi.org/10.1136/bmj.h1109);
  [Riemer 2021](https://doi.org/10.1161/HYPERTENSIONAHA.120.16590);
  [Anthenelli 2016](https://doi.org/10.1016/S0140-6736(16)30272-0);
  [Huhn 2019](https://doi.org/10.1016/S0140-6736(19)31135-3).

A gap found on the way and not fixed here: `positive_unlabelled_likelihood.py` cites Elkan and Noto 2008 and Bekker,
Robberechts and Davis 2019, and a search of `docs/references.bib` for "Elkan", "Bekker" and "1809.03207" finds no
entry for either.

## 8. Questions for the owner

1. **The power**: L1 (one minus a likelihood ratio), L2 (every -1 at a = 1) or L3 (storage only)?
2. Under L1, **the reference effect**: the label rule's own thresholds (0.30 for genes; one percentage point of
   excess for drugs), or another?
3. **The leak floor** (3.4): measure and disclose, or open a decision on a protective term in the head?
4. **Count 3**: is the fall-and-rise definition of section 4 the one to register on 9.81?
5. **"Existing"**: the 70 marked today, or also the two 9.92 sources that are built and off (Phenopacket exclusions,
   statins)?
6. **Additional sources**: which of A to D to pursue; for A and B, root only or broader ancestors; for D, the robots
   ruling 9.92 still asks for.
7. **A perturbation with only negatives** (9.92's last open question): may it enter the perturbation set?
8. **Baselines**: do they receive the same -1 term?
9. **The registered value's name**: keep `positive_unlabelled` or rename.

## 9. Draft bibliography entries

Not added to `docs/references.bib`; drafted to the convention for the session that acts on a ruling.

```bibtex
@article{thomas2015varenicline,
  author  = {Thomas, Kyla H. and Martin, Richard M. and Knipe, Duleeka W. and Higgins, Julian P. T. and Gunnell, David},
  title   = {Risk of neuropsychiatric adverse events associated with varenicline: systematic review and meta-analysis},
  journal = {BMJ},
  year    = {2015},
  volume  = {350},
  pages   = {h1109},
  doi     = {10.1136/bmj.h1109},
  pmid    = {25767129},
  note    = {Fields from PubMed, confirmed against Europe PMC (PMC4357491), 4 December 2026. Full text held (Europe PMC XML, sha256 2b4cdfdd7898b0df...); abstract and licence statement read on Fable; the per-outcome tables not yet read. CC BY-NC 4.0.}
}

@article{riemer2021betablockers,
  author  = {Riemer, Thomas G. and Villagomez Fuentes, Linda E. and Algharably, Engi A. E. and Sch{\"a}fer, Marie S. and Mangelsen, Eva and F{\"u}rtig, Marc-Alexander and Bittner, Nadine and B{\"a}r, Annalena and Zaidi Touis, Laila and Wachtell, Kristian and Majic, Tomislav and Dinges, Martin J. and Kreutz, Reinhold},
  title   = {Do $\beta$-Blockers Cause Depression?: Systematic Review and Meta-Analysis of Psychiatric Adverse Events During $\beta$-Blocker Therapy},
  journal = {Hypertension},
  year    = {2021},
  volume  = {77},
  number  = {5},
  pages   = {1539--1548},
  doi     = {10.1161/HYPERTENSIONAHA.120.16590},
  pmid    = {33719510},
  note    = {Fields from PubMed, confirmed against Europe PMC, 4 December 2026. Abstract only held, and read in OpenAlex (W3139305366): PubMed and Europe PMC give "[Figure: see text]", and the publisher's page is disallowed by its robots file (respected). Closed access; full text not read.}
}

@article{anthenelli2016eagles,
  author  = {Anthenelli, Robert M. and Benowitz, Neal L. and West, Robert and St Aubin, Lisa and McRae, Thomas and Lawrence, David and Ascher, John and Russ, Cristina and Krishen, Alok and Evins, A. Eden},
  title   = {Neuropsychiatric safety and efficacy of varenicline, bupropion, and nicotine patch in smokers with and without psychiatric disorders ({EAGLES}): a double-blind, randomised, placebo-controlled clinical trial},
  journal = {Lancet},
  year    = {2016},
  volume  = {387},
  number  = {10037},
  pages   = {2507--2520},
  doi     = {10.1016/S0140-6736(16)30272-0},
  pmid    = {27116918},
  note    = {Fields from PubMed, confirmed against Europe PMC, 4 December 2026. Abstract only held. Closed access. Funded by Pfizer and GlaxoSmithKline (abstract).}
}

@article{huhn2019antipsychotics,
  author  = {Huhn, Maximilian and Nikolakopoulou, Adriani and Schneider-Thoma, Johannes and Krause, Marc and Samara, Myrto and Peter, Natalie and Arndt, Thomas and B{\"a}ckers, Lio and Rothe, Philipp and Cipriani, Andrea and Davis, John and Salanti, Georgia and Leucht, Stefan},
  title   = {Comparative efficacy and tolerability of 32 oral antipsychotics for the acute treatment of adults with multi-episode schizophrenia: a systematic review and network meta-analysis},
  journal = {Lancet},
  year    = {2019},
  volume  = {394},
  number  = {10202},
  pages   = {939--951},
  doi     = {10.1016/S0140-6736(19)31135-3},
  pmid    = {31303314},
  note    = {Fields from PubMed, confirmed against Europe PMC (PMC6891890), 4 December 2026. Full text held (Europe PMC XML, sha256 46c2b11f4913be5d...); abstract, figure 4 legend and licence statement read on Fable; the per-drug values of figure 4 and the appendix not yet read. CC BY 4.0.}
}

@inproceedings{sakai2017semisupervised,
  author    = {Sakai, Tomoya and du Plessis, Marthinus Christoffel and Niu, Gang and Sugiyama, Masashi},
  title     = {Semi-Supervised Classification Based on Classification from Positive and Unlabeled Data},
  booktitle = {Proceedings of the 34th International Conference on Machine Learning},
  series    = {Proceedings of Machine Learning Research},
  volume    = {70},
  pages     = {2998--3006},
  year      = {2017},
  publisher = {PMLR},
  note      = {Not a PubMed work. Fields from the proceedings' own page (proceedings.mlr.press/v70/sakai17a.html), confirmed against OpenAlex (W2537231727), 4 December 2026. Abstract only read. Peer reviewed (programme-committee review).}
}

@inproceedings{hsieh2019pubn,
  author    = {Hsieh, Yu-Guan and Niu, Gang and Sugiyama, Masashi},
  title     = {Classification from Positive, Unlabeled and Biased Negative Data},
  booktitle = {Proceedings of the 36th International Conference on Machine Learning},
  series    = {Proceedings of Machine Learning Research},
  volume    = {97},
  pages     = {2820--2829},
  year      = {2019},
  publisher = {PMLR},
  note      = {Not a PubMed work. Fields from the proceedings' own page (proceedings.mlr.press/v97/hsieh19c.html), confirmed against OpenAlex (W2894355910), 4 December 2026. Abstract only read. Peer reviewed (programme-committee review).}
}
```

Bekker and Davis 2020 (Machine Learning 109(4), doi 10.1007/s10994-020-05877-5) was located in Crossref and OpenAlex
and not read; nothing above rests on it, so no entry is drafted.
