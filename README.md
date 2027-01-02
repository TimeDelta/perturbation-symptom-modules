# From Molecular Perturbations to Psychiatric Symptoms: Toward a Mechanistic Nosology Through Joint Modeling of Symptom Structure and Treatment Differentiation

[![Decisions: how many open decisions wait on the owner, are owed by a session, wait on someone outside the project or owe nothing, and how many are open and closed](docs/generated/decisions_badge.svg)](docs/status.md#decisions)

**Can patterns of everyday behavior reveal which treatment is likely to help more when two patients
give the same answers on a symptom questionnaire?**

Two people report that they rarely finish activities they used to enjoy. One seldom starts but usually
continues once started. The other starts readily but stops after a few minutes. A single rating can
hide that difference. A record of when activities start and stop can reveal it, although the timing
alone cannot tell us why it happened.

## Research hypothesis

> A psychiatric nosology learned from treatment responses simulated on a human physiology graph can
> distinguish groups of patients who benefit differently from the same treatments. In independent
> randomized trials, the advantage of one treatment over another will vary across these groups in
> the predicted direction.

**Measurement hypothesis.** A small set of complementary behavioral and physiological proxies collected
with [Introspective](https://github.com/TimeDelta/introspective) before treatment can replace symptom
endorsements as the inputs for assigning patients to classes. The prediction is that the joint pattern
will distinguish treatment responses more accurately than questionnaire items alone, including among
patients with similar item scores.

**Project status.** The [prototype](#run-the-prototype) uses synthetic symptoms. The
[registered clinical tests](#registered-clinical-tests) rank treatments from symptom ratings.
The proxy metrics and the clinical test of the resulting classes are proposed research.

## Table of contents

- [Research hypothesis](#research-hypothesis)
- [Why combine proxies?](#why-combine-proxies)
  - [Evidence and limits](#evidence-and-limits)
- [Study design](#study-design)
  - [What defines a class?](#what-defines-a-class)
  - [Choosing complementary proxies](#choosing-complementary-proxies)
  - [Minimum description length](#minimum-description-length)
- [Clinical validation](#clinical-validation)
  - [Registered clinical tests](#registered-clinical-tests)
  - [Proposed test of the classification](#proposed-test-of-the-classification)
- [Run the prototype](#run-the-prototype)
  - [Setup](#setup)
  - [Synthetic examples](#synthetic-examples)
- [Data releases and the data layer](#data-releases-and-the-data-layer)
  - [Data attribution and terms](#data-attribution-and-terms)
- [Project documentation](#project-documentation)
  - [Layout](#layout)
  - [Conventions](#conventions)

## Why combine proxies?

A proxy can be **more objective to record** than a symptom rating yet **less specific to a symptom**.
A device can time a response more precisely than someone can recall it. A slow response could
reflect fatigue, distraction, motor slowing or a problem with the device. Combining observations is useful
when one helps distinguish explanations that another leaves open.

Introspective supports [activity timing](https://github.com/TimeDelta/introspective/blob/master/docs/activity-recording.md),
[dated context](https://github.com/TimeDelta/introspective/blob/master/docs/metric-context.md) and
[Apple Health records](https://github.com/TimeDelta/introspective/blob/master/docs/health-data-catalog.md).
The following candidate metrics would require a study protocol and additional instrumentation.

| Candidate proxy | Pretreatment measurement | What the other measures help clarify |
| --- | --- | --- |
| Activity initiation | Fraction of feasible, scheduled opportunities followed by a recorded start within a fixed interval | Does low activity reflect difficulty starting or early stopping? |
| Persistence | Time from a recorded start to stopping, comparing similar activities and separating interruptions from completion | Does the person sustain an activity once it begins? |
| Response slowing | Change in response time and error rate over a brief repeated task | Does performance decline during a standardized task as well as during everyday activities? |
| Sleep context | Difference in initiation and persistence after shorter versus typical nights for the same person | Is the pattern concentrated after short sleep? |

For example, frequent starts followed by early stops and slowing on the task after short nights suggest
a different pattern from rare starts with preserved task performance and persistence. Neither pattern
establishes a particular cause. They warrant separate classes only if they predict different treatment
advantages. Several measures of the same reduction in activity may add little information.

Manual logs still depend on recall and recording habits. Record missed prompts, unavailable opportunities,
backdated entries and device nonwear separately. An absent log is insufficient evidence that an activity
never started. A brief report of enjoyment can help validate a proxy for anhedonia, since activity duration
alone cannot establish how much pleasure someone experienced.

### Evidence and limits

- [Edwards et al.](https://pubmed.ncbi.nlm.nih.gov/30007868/) found that participants with schizophrenia
  engaged in fewer functional activities without finding evidence of reduced motivation or pleasure.
  This illustrates the ambiguity of an activity count.
- [Strauss et al.](https://pubmed.ncbi.nlm.nih.gov/42849376/) reviewed 129 studies of digital measures
  of negative symptoms in schizophrenia. Reliability and stability varied from poor to excellent.
- In [iSPOT-D](https://pmc.ncbi.nlm.nih.gov/articles/PMC4397406/), predictions from computerized cognitive
  and emotional tests interacted with antidepressant assignment in the subgroup with impaired task
  performance. The researchers found no significant interaction in the cognitively intact subgroup.
  This study did not test the proposed Introspective metrics.

## Study design

1. **Fit the physiology model.** A signed graph propagates genetic and drug perturbations through
   metabolism, signaling, transcription and neuronal excitability. Sparse pathway modules and a noisy-OR
   model predict which symptoms a perturbation induces. The [association benchmark](docs/preregistration.md)
   tests held-out links. Translating these scores into clinical symptom changes requires separate validation.
2. **Simulate treatments.** Freeze the model. Sample plausible pretreatment states and simulate every
   candidate treatment from the same starting state for each case. Record predicted relief for each
   symptom. Keep all treatments and repeated draws for one case in the same data split.
3. **Connect physiology to observations.** Estimate how likely each pattern of proxy readings is under
   plausible physiological states and daily contexts. Calibrate this observation model on separate data.
   The graph's symptom scores alone cannot generate activity logs or reaction times.
4. **Learn the nosology.** Use simulated differences in relief as training targets. At assignment, the
   rule sees only the selected pretreatment proxies. Account for uncertainty when several mechanisms
   could produce the same observations. Allow a single class if no split justifies its complexity.
5. **Test predictions in patients.** Freeze the measurements, class rule and predicted treatment
   differences before evaluating independent randomized outcomes. Keep trial participants out of
   training, proxy selection and tuning.

### What defines a class?

Suppose patients who rarely start activities improve less on both treatments by the same amount.
That pattern predicts prognosis. It becomes relevant to treatment differentiation when the advantage
of B over A changes across groups. A change in sign would favor different treatments in different groups.

For symptom $s$, let $Y_s(a)$ be improvement under treatment $a$, with larger values indicating more
relief. For a baseline class $z$, the mean advantage of B over A is

$$
D_s(z) = \mathbb{E}[Y_s(B) \mid Z=z] - \mathbb{E}[Y_s(A) \mid Z=z].
$$

A trial can estimate $D_s(z)$ by comparing eligible patients randomized to each arm within the class.
The interaction $D_s(1)-D_s(0)$ measures how much that advantage changes between two classes.
Only the outcome under the assigned treatment is observed for each participant.

### Choosing complementary proxies

- **Validate each measurement.** Fix the observation window, denominator, timing and minimum coverage.
  Check repeatability under comparable conditions and agreement with independent measures of the intended
  construct. Compare against plausible alternatives such as motor impairment or limited opportunity.
- **Test the combination.** On held-out simulations, compare the set with its best single proxy, simple
  activity summaries and versions that omit one proxy at a time. Test whether removing a proxy loses
  information about relative treatment benefit. A proxy can be useful jointly even if weak on its own.
- **Check robustness.** Vary the population distribution, recording error, missingness and graph parameters.
  [Reported ranges](docs/records/2026-11/measurement_error_stated_spread_inventory_2026-11-27.md) constrain
  plausible values but cannot determine their joint distribution. Keep uncertainty in shared parameters
  separate from variation between people.
- **Run negative controls.** Simulate equal treatment effects and varying prognosis with a constant
  treatment advantage. Neither should justify a split. Check whether recording frequency alone reproduces
  the apparent gain.

### Minimum description length

For pretreatment proxy vector $M$, the proposed rule assigns class $Z=f(M)$. Minimum description length
(MDL) balances the bits needed to specify the proxies, time windows, thresholds and class rule against
the bits needed to describe the remaining variation in treatment differences. Separately limit the
number of prompts, monitoring time and equipment cost.

The [prototype](mechanistic_pathway_learning/models/simulated_nosology.py) searches binary symptom trees
and encodes rounded differences in relief between treatments. Its splits can change when simulated outcomes
are paired differently, even when each arm's outcome distribution stays fixed. The [synthetic checks](tests/test_nosology_acceptance_worlds.py)
expose this limitation. A clinical trial cannot verify a split that depends on how the simulator pairs
two potential outcomes for the same person.

## Clinical validation

### Registered clinical tests

[Item 57 of the preregistration](docs/preregistration.md#amendment-24-december-2026-the-patient-level-test-in-stard-and-catie)
asks whether patients randomized to a treatment the model ranked higher for their symptoms improve more.
It matches each patient's symptom profile directly to the predicted relief profile of each available drug.
These tests assess symptom-based rankings. They cannot validate a rule that requires Introspective records.

| Trial | Symptoms used to rank treatments | Outcome | Randomized comparisons |
| --- | --- | --- | --- |
| CATIE phase 1 | Baseline Positive and Negative Syndrome Scale (PANSS) items | Change in mapped symptoms at month 1 | Within cohorts eligible for the same drugs |
| STAR\*D level 2 | Quick Inventory of Depressive Symptomatology (QIDS) items at level 2 entry while taking citalopram | Change in mapped symptoms at week 4 | Within each randomization stratum and medication strategy, with switching and augmentation analyzed separately |

Each trial has its own prespecified ranking-by-assignment interaction. The results stay separate.
Item 57 lists the scoring, item mapping and analysis choices to fix before requesting participant data.
See the [trial design review](docs/records/2026-12/patient_test_trial_design_check_2026-12-24.md) and
[participant data inventory](docs/records/2026-12/treatment_data_participant_level_access_2026-12-07.md).

### Proposed test of the classification

A separate study needs pretreatment proxy records, questionnaire items and randomized treatment
outcomes for the same participants. The primary rule assigns classes from proxies alone. Questionnaires
remain useful as comparators and as independent assessments of symptom change.

1. **Prespecify the test.** Fix the drug comparison, eligible population, observation period, outcome,
   follow-up visit, expected direction and smallest meaningful gain. Specify how to handle insufficient
   records, abstention, missing outcomes and treatment discontinuation.
2. **Test treatment differentiation.** Estimate the treatment-by-class interaction and its uncertainty
   within eligible randomized comparisons. Check whether the predicted differences persist among
   patients with similar baseline questionnaire profiles.
3. **Test replacement directly.** Compare the proxy-only and questionnaire-only rules using the same
   participants, model capacity and outcome. Prespecify a common measure of prediction error for
   randomized arm differences. Compare the set with the best single proxy selected during development.
   Include a combined rule to test whether symptom endorsements still add information and a simpler
   model using the same proxies to assess what the physiology graph contributes.
4. **Evaluate treatment choice separately.** Use the trial's assignment probabilities to estimate
   average improvement under each frozen treatment rule and a fixed eligible treatment. Report coverage
   and burden. A treatment advantage can vary in size while the same treatment remains preferable
   in every class.

**What would count against the hypotheses?** A precise near-zero or reversed interaction would weigh
against the predicted class difference. If only the combined rule improves on questionnaires, the
evidence supports supplementing symptom reports. If a single proxy performs as well as the full set,
the proposed complementarity remains unproven.

## Run the prototype

### Setup

From the repository root, use Python 3.10 or later in a virtual environment.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev,experiments]"
```

### Synthetic examples

```bash
PYTHONPATH=. python experiments/run_simulated_nosology.py
PYTHONPATH=. python experiments/run_presentation_posterior_check.py
python -m pytest -q tests/test_simulated_nosology.py \
    tests/test_nosology_acceptance_worlds.py tests/test_presentation_posterior.py
```

The [four-node example](experiments/run_simulated_nosology.py) uses artificial inputs and weights.
It reports the class assigned to each symptom pattern, the predicted relief difference (B minus A)
and whether the tree splits when the treatments have identical effects.

The [second example](experiments/run_presentation_posterior_check.py) estimates which patterns of
pathway activity could produce the presenting symptoms. In its five synthetic scenarios, grouping by
inferred mechanism alone fails to recover the intended classes. Merging groups with matching treatment
response profiles recovers them in these examples. The [experiment notes](docs/records/2026-12/presentation_posterior_check_2026-12-29.md)
describe the assumptions. Neither example uses Introspective records or estimates clinical effects.

## Data releases and the data layer

The [v0.5 manifest](data/releases/v0.5/MANIFEST.json) identifies the graph, evidence tables, source
versions and file checksums. The node descriptors, cell class weights and brain expression tables are
generated separately. See [data sources](docs/data_sources.md) for the upstream datasets and versions.

Verify the committed v0.5 release from the repository root.

```bash
PYTHONPATH=. python experiments/make_data_release.py --version v0.5 --verify-only
```

To rebuild from source, install the additional dependencies and run the [rebuild script](scripts/rebuild_data_layer.sh).
The script lists separate stages for descriptors and enzyme data. The synthetic examples require no
data downloads.

```bash
python -m pip install -e ".[graph,descriptors]"
bash scripts/rebuild_data_layer.sh
```

<details>
<summary>Release counts from the manifests</summary>

<!-- generated:release_counts -->
- `data/releases/v0.4` (created 2026-10-06, commit b1c9d02, 44 files, 2 manifest amendments): `graph_full` 33,964 nodes and 255,367 edges; `graph` 24,185 nodes and 94,786 edges; `evidence_full` 3,910 observations over 1,655 perturbations and 11 symptoms; `evidence_slice_sweeps` 861 observations over 451 perturbations and 10 symptoms; `evidence_two_entries` 861 observations over 451 perturbations and 10 symptoms.
- `data/releases/v0.5` (created 2026-12-15, commit 8027483, 25 files, 1 manifest amendment): `graph_full` 49,652 nodes and 274,506 edges; `graph` 49,392 nodes and 273,126 edges; `evidence_full` 9,834 observations over 2,805 perturbations and 42 symptoms.
<!-- /generated:release_counts -->

</details>

### Data attribution and terms

Data from the Comparative Toxicogenomics Database. The literature reports of source `CTD-curated` (5,191 rows in `data/releases/v0.4/literature/ctd_relations_filtered.csv`, and the rows of that source in the literature report tables of data/releases/v0.4 and data/releases/v0.5) are derived from the curated chemical-disease statements of CTD ([ctdbase.org](https://ctdbase.org/)), file `CTD_chemicals_diseases.tsv.gz`, report created 29 September 2026. Cite CTD in any work that uses them: Davis AP, Wiegers TC, Sciaky D, Barkalow F, Strong M, Wyatt B, Wiegers J, McMorran R, Abrar S, Mattingly CJ. Comparative Toxicogenomics Database's 20th anniversary: update 2025. Nucleic Acids Res. 2025;53(D1):D1328-D1334. [doi:10.1093/nar/gkae883](https://doi.org/10.1093/nar/gkae883). CTD's data are "freely available to non-commercial users; commercial users are asked to purchase a license", and its terms also ask for links to its pages and a notice of use; `data/releases/v0.4/literature/CTD_TERMS.md` quotes the terms and gives the form of the links (`mechanistic_pathway_learning/evidence/ctd_terms.py` writes that file beside every table derived from CTD).

Interactions from OmniPath. The edge tables in `data/releases` hold interactions from OmniPath ([omnipathdb.org](https://omnipathdb.org/)), which combines resources that each carry their own licence. The CC BY-NC-SA statement in the manifests does not cover them: each edge stays under the terms of the resources behind it, and this project grants no rights beyond those terms. The tables do not record which resource stands behind an edge. HPRD, Phospho.ELM and DEPOD do not allow their data to be passed on without consent (HPRD's and Phospho.ELM's terms were read as OmniPath quotes them), and in v0.5 888 edges rest only on those three. Kirouac et al. 2010, Cui et al. 2007 and, by one registry, DIP carry no-derivatives terms. For many others, including the Wang lab's human signaling network, SPIKE, Cellinker, SignaLink, KEA, HINT, dbPTM, PDZBase and CancerDrugsDB, no statement either way was found. Ask the resource before you reuse its edges. `docs/records/2026-12/omnipath_licences_2026-12-23.md` lists what each resource says, as read in December 2026 (decision 9.164).

## Project documentation

- [Experiment design](docs/experiment_design.md) and [study sheet](docs/study_sheet.md) describe the physiology model and how to interpret its outputs.
- [Preregistration](docs/preregistration.md) and [registered rules](configs/registered_rules.json) specify the association benchmark and its controls.
- [Project status](docs/status.md) and the [documentation index](docs/README.md) track implementation and decisions.
- The [development transcripts](docs/development_sessions.md) document the use of Claude (Anthropic) in the design, code and documentation.

### Layout

| Directory | Contents |
| --- | --- |
| `mechanistic_pathway_learning/` | Physiology graph, evidence assembly, perturbations, models and evaluation |
| `configs/` | Graph and model settings, evidence rules and evaluation criteria |
| `experiments/` | Simulations, training, analyses and documentation generators |
| `scripts/` and `slurm/` | Data builds and batch jobs |
| `tests/` | Model, data and documentation checks |
| `docs/` | Design documents, generated reports and dated records |

### Conventions

Treat unobserved perturbation-symptom pairs as unlabeled. Avoid hard constraints on individual symptoms.
Use descriptive names and make long jobs resumable and safe to rerun. Keep raw downloads and MedDRA
term tables out of version control.
