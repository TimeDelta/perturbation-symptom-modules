# Hypothesis mining: draft amendment, draft addition to 9.131, and options for establishment date

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). Scratch copy: `hypothesis_mining_amendment_2026-11-23.md`. Model: Fable
> 5.2 throughout, by its header and its progress log ("Model claude-fable-5-2 throughout"); finished (log step 70,
> "Pass complete"). No independent check of this report exists in the scratch directory; its final text was confirmed
> by the owner line by line before commit.
>
> Its last section, 15 ("Commit text"), was registered as amendment item 38 of `docs/preregistration.md` with the
> dated additions to row 9.131 by commit `ccb90e27` of 23 November 2026; between about half and four-fifths of the
> text of each of sections 9 to 15 is on `main` in that form (an eight-word comparison against `main`'s documents, 9
> December 2026). Sections 0 to 8 are the drafting history: among them the three documents that disagreed on the time
> split (section 0.2), the options for how the establishment date enters (section 3) and the first draft of the
> per-pair research stratum (section 6). Their text is not on `main`; their outcome is, in item 38's descriptive
> readings by establishment date and by research stratum. Section 7 records the owner's same-day reversal that
> hypothesis mining is not claimed, which item 38 registers. Read this record as history, not as the current text of
> item 38.
>
> Not copied: the pages the pass saved (scratch `saved_pages_date_rule/`, `saved_pages_fulltext_rule/`,
> `saved_pages_unpaywall/`), listed in `hypothesis_mining_amendment_2026-11-23_pages_manifest.tsv`. Paths in the text
> name the session's working copy; the log is filed as `hypothesis_mining_amendment_2026-11-23.progress.md`.

Research pass of 23 November 2026, on claude-fable-5-2 throughout (no fallback). Read at `main` = `64d0ded`.
Nothing here is committed, pushed, stamped or built. Every draft waits for the owner. The progress log is
`hypothesis_mining_amendment_2026-11-23.progress.md` beside this file.

Contents: 0. What was found before drafting. 1. Draft amendment item 38. 2. Draft addition to decision 9.131.
3. Options for how establishment date enters. 4. What could not be checked. 5. Follow-ups if the drafts are accepted.

---

## 0. What was found before drafting

### 0.1 What is ruled and what is not

Ruled (decision 9.131, 13 November 2026, status column): "the qualifying exam claims that recovery for causal
hypotheses, treatment hypotheses the extension". The owner's words: "i think the hypothesis mining test is the easier
framing to complete, right?" and "Yes please". Confirmed for registration by the owner today (reported by the
session; I do not hold the owner's words of today on that point, so the draft leaves a marked gap for them).

Not ruled: what follows from today's reversal ("I actually disagree that when it was established is irrelevant
because that is highly correlated to the type and amount of research available for the pair"). Section 3 is options.

Also not ruled, and my reading only: that the equifinality indices of design section 6.5 become descriptive. The
session's brief states it; 9.131 does not say it in the owner's words. The draft marks it for confirmation.

### 0.2 Three documents disagree about the time split, and none says so

1. **The design says the time split is mandatory.** `docs/experiment_design.md` line 50, A5: "Literature-derived
   training and literature-derived testing. This measures literature reproduction. Design response: orthogonal
   validation (section 6.4) and a time split (section 6.1) are mandatory parts of the primary analysis." Line 35
   (section 1.3, item 4) says the same: "plus a time split, so the test measures mechanism recovery rather than
   literature reproduction."
2. **The registration does not hold a time split at all.** A case-insensitive search of `docs/preregistration.md`
   for "time split", "time-split", "cutoff" and "prospective" finds nothing. The "Confirmatory specification, 8 October
   2026" (line 144) "replaces the primary endpoint and failure criterion at the top of this file" and lists its
   readings and its secondary readings (line 208: "noisy-OR minus sigmoid within each encoder, linear response minus
   message passing within each head, per-symptom AUPRC, the subsystem split and every ablation on the development
   set"); the time split is in neither list. No amendment says it was dropped. So it was not dropped by a ruling; it
   was never carried into the confirmatory specification. `configs/evaluation.yaml` still holds the `time_split`
   block, under a header that says "No code reads this file" and that the registration supersedes it.
3. **9.131 said the date "does not enter".** Its sentence is about drug-relief hypotheses (the untrained extension),
   so in scope it is narrower than A5. In substance it ran against A5: A5's concern is exactly that a held-out split
   of literature-derived labels measures literature reproduction, and 9.131 answered "which a held-out split
   supplies, and when a pair was established does not enter it". The row does not mention A5.

The orthogonal-validation half of A5 did survive: P1 is the MAGMA reading
(`docs/records/2026-10/pathway_test_options.md` line 97), registered in the second stage by item 18. Decision 5.2
("Whether P1 is primary at all") is open with its power statement outstanding.

What exists of the time split in code: `time_split()` in
`mechanistic_pathway_learning/evaluation/perturbation_wise_and_pathway_wise_splits.py` line 60, and
`--time-split-cutoff` in `experiments/run_main_model.py`, which refuses the refit on the validation set under it
(lines 513 to 516). The gene side is built; the drug slice is "pending" in `configs/evaluation.yaml`. The only time
split result is finding 4 of `docs/research_summary.md`: baselines only, release v0.4, 6 October 2026 (history under
decision 9.82's ruling). No trained model has been scored on a time split on any graph.

### 0.3 Three smaller discrepancies the drafts touch

- **Row 9.131 says "the best of four baselines"; the scorer holds six.** `experiments/score_confirmatory.py` line 82:
  popularity, degree_popularity, type_popularity, type_degree_popularity, random_walk_with_restart,
  knowledge_graph_embedding_transe. The two per-type baselines are item 32a (decision 4.6). The draft amendment says
  "the registered baselines" and names the six.
- **Literature popularity is not in the propensity of the confirmatory configuration as coded.**
  `--propensity-popularity-reports` defaults to `None` (`experiments/run_main_model.py` line 2074: "Without it the
  propensity is the constant pi_0 of the row's type"), and the `confirmatory_v2_*` configurations of
  `experiments/run_main_model_batch.py` do not pass it. Item 34d registers the slope only conditionally: "with one
  popularity slope learned when a literature table is named". So the statement that popularity "enters the labelling
  propensity of the registered `label_likelihood`" is true of the rule's form and not of the run as configured.
  Whether the confirmatory run names a literature table is not stated anywhere I found. That is a gap for the owner,
  and it bears on option B below.
- **"317 perturbations" is the October draw.** `configs/lockbox_v2.json` (drawn 8 October 2026 on
  `evidence_full_v2`): 317 perturbations, 289 genes and 28 drugs, 397 kept positive pairs, 16 symptoms in the macro
  average. The held-out set of item 25 is not drawn (decisions 1.1 and 1.2 open; item 37's closing paragraph: "no
  lockbox has been drawn, decision 1.1 being open"). The "0.015 to 0.02" macro half-width is `docs/preregistration.md`
  lines 39 to 44, "on the monogenic slice (451 perturbations, disease-cluster grouped split)", a slice-pilot number of
  early October 2026 and history. No power statement exists for the current design (decisions 5.2 and 8.8
  outstanding).

### 0.4 9.130 and 9.131 do not contradict each other

9.130's last ruling (12 November): "the qualifying exam keeps its original framing". 9.131 (13 November, later) claims
hypothesis mining and reconciles the two itself: "The nosology stays mechanism-driven, as 9.130's ruling on the
original framing has it; what the exam claims for it is that its modules recover true hypotheses the model never
trained on." The draft amendment repeats that reconciliation so a reader of the registration alone can see it.

---

## 1. Draft amendment for `docs/preregistration.md`: item 38

**Where it goes.** After item 37's closing paragraph (which ends "Decision 9.132 holds that list in one place.") and
before the file's last paragraph ("To fill in: Phase 1 counts ..."). Item 37's amendment is also dated 23 November
2026, so this one is headed as the second of the day, as the amendments of 9 October are.

**Registered rules.** No value in `configs/registered_rules.json` changes. I read all twelve (floor_rule,
alpha_one_sided, tested_models, robustness_models, held_out_fraction, bootstrap_unit, num_bootstrap,
minimum_positives_to_score, normalisation, validation_fold_rule, label_likelihood, membrane_potential_build): none
names a primary hypothesis, the equifinality indices or a time split. So the commit needs no `Amends:` trailer. That
holds for the text below as drafted; it stops holding if the owner rules option B of section 3 (which changes what
`label_likelihood` means).

**Ids and paths named in the draft, each checked to exist at `64d0ded`:** decisions 1.1, 4.6, 5.2, 9.82, 9.130,
9.131; items 18, 25 (and 25c), 26, 32a, 33, 34 (34b, 34c, 34d); `docs/experiment_design.md` sections 6.1, 6.4, 6.5
and A5; `configs/registered_rules.json`; `experiments/score_confirmatory.py`; `experiments/run_main_model.py`;
`configs/evaluation.yaml`. `[R 1]` to `[R 8]` are in use, so the open rule is `[R 9]`.

### The text

> Amendment, 23 November 2026 (second), written before any lockbox run and before the held-out set has been drawn
> (decision 1.1 is open).
>
> **38. The primary claim is hypothesis mining: the recovery of untrained true causal hypotheses, measured by the
> confirmatory score already registered; the equifinality indices are reported as descriptive** (the owner, 13
> November 2026, decision 9.131: "i think the hypothesis mining test is the easier framing to complete, right?", and,
> on the proposal to record it as the exam's framing: "Yes please"; and, on registering it, 23 November 2026:
> "[THE OWNER'S WORDS OF 23 NOVEMBER, TO BE PUT IN BY THE SESSION THAT HOLDS THEM]"). The ruling was recorded in the
> decision log on 13 November and did not reach this document: until today its opening still named the equifinality
> indices as the primary hypothesis.
>
> **a. The claim.** The registered model recovers true causal hypotheses it was never trained on: links from a
> perturbation (the loss of a gene, a drug) to a symptom it causes, the `induces` relation, for perturbations held out
> of training whole. The owner's test for the framing: "it can do hypothesis mining, which is widely accepted to
> decrease research time as long as you can show recovery of an untrained true hypothesis" (decision 9.131). The
> nosology stays mechanism-driven, as decision 9.130's last ruling has it ("the original qual exam framing is better
> now because I'm trying to solve the nosology problem from the beginning"); what is claimed for it is that its
> modules recover hypotheses the model never trained on.
>
> **b. The measure is the confirmatory score, unchanged.** H1 as it stands is the test of the claim: the macro, micro
> and both within-strata readings of the tested model minus the best registered baseline of each reading, above zero
> on the held-out set, decided by the paired interval with no magnitude floor at the registered level
> (`configs/registered_rules.json`; items 18, 25, 33 and 34). The baselines are the six `experiments/score_confirmatory.py`
> holds: popularity, degree_popularity, the two per-type baselines of item 32a, the random walk with restart and
> TransE. The registered model trains on `induces` alone, and every held-out pair belongs to a perturbation held out
> by leakage group (genes by the registered disease-cluster grouping, drugs by item 25's target rule), so H1 already
> measures this recovery. H2 and P1 follow H1 by Holm as item 18 registers. This item adds no reading to the tested
> family, removes none, and changes no model, split, threshold or level.
>
> **c. What "untrained" covers, and what it does not.** It covers the labels: no label of a held-out perturbation
> enters training, and the leakage groups keep the same pair from arriving through a second label source or a drug
> sharing a target. It does not cover the graph. The graph is built from curated resources and this project's quoted
> rows over every perturbation, before the held-out set is drawn; no edge carries a date and nothing restricts the
> graph to what was known before a pair was established. So a held-out pair can be recovered because the edges encode
> the mechanism research that established it. The claim is therefore the recovery of held-out hypotheses given
> today's curated physiology, and not the prediction of hypotheses before they were established. H2's rewiring
> reading says whether the graph's content carries the recovery; it does not say which of the two it is.
>
> **d. When a pair was established: open, `[R 9]`.** Decision 9.131 recorded the owner on drug-relief hypotheses:
> "when the drug-indication pair was established is irrelevant". The owner reversed that on 23 November 2026: "I
> actually disagree that when it was established is irrelevant because that is highly correlated to the type and
> amount of research available for the pair". How the date a pair was established, and the research behind it, enter
> the reading of this claim is not ruled. `docs/experiment_design.md` A5 calls a time split one of the "mandatory
> parts of the primary analysis"; the confirmatory specification of 8 October 2026 carried no time split, and no
> amendment has said so until this one. Whether a time split, a stratified reading or neither is registered is
> `[R 9]`, which only the owner's ruling fills, and it is to be filled before the held-out set is drawn.
>
> **e. The equifinality indices are descriptive.** The independence index, the convergence index and the sufficiency
> test by module ablation of `docs/experiment_design.md` section 6.5 are reported in their own section labelled
> descriptive, beside the nosology readout of item 26 and under the same bound: they enter neither H1 nor H2 nor P1
> and take no part in the test sequence. The expectations section 6.5 states per symptom are kept as stated in
> advance and are compared with what is found; neither outcome is a test at a level.
>
> **f. Treatment hypotheses are the extension and are not claimed.** The `relieves` relation is not trained by the
> registered model, and neither route to a relief hypothesis is built or validated (decision 9.131). Nothing about
> them is registered here.
>
> **What this item supersedes in the opening of this file, which is kept as the record.** The line "Primary
> hypothesis: see experiment_design.md section 6.5 (equifinality independence and convergence indices; sufficiency
> test by module ablation)" is superseded by (a), (b) and (e). The "Primary endpoint" lines beneath it were already
> superseded and are named here so that the opening is read whole: the "pathway-wise split" by the confirmatory
> specification of 8 October 2026, under which it "becomes a secondary reading on the development set", and then by
> item 25; the "relational GNN with sigmoid head" as a comparator by the same specification, the sigmoid head being
> dropped afterwards and the tested family being one model since items 34b and 34c; "minimum difference 0.05" by the
> passage headed "Superseded on the decision rule"; and "five seeds by five folds" by the single held-out set scored
> once over seeds 0 to 4.
>
> **What this item changes in the registration, and what it does not.** It names the claim the registered test
> already tests and moves the equifinality indices from primary to descriptive. It changes no registered rule:
> `configs/registered_rules.json` holds the same twelve rules, so the commit that registers this item carries no
> `Amends:` trailer. It is outcome-blind: no held-out set has been drawn, decision 1.1 being open, so no confirmatory
> result existed to see. It leaves open `[R 9]`, and decision 5.2 (whether P1 is primary at all) as it was.

### Notes on the draft, for the owner and the session

1. **Two sentences are my reading and not the owner's words**, and need the owner's confirmation before they are
   registered: (e), that the indices and the sufficiency test become descriptive with their stated expectations
   kept; and (c), the scope statement about the graph. (c) is a statement of fact about the build (section 3.4
   below gives the evidence), but registering it narrows what the exam claims, which is the owner's to accept.
2. **Should the skeleton's lines be named as superseded? Yes**, and the draft does it in its own text, without
   editing lines 7 to 12. The file has a convention for this: the passage at line 20, "**Superseded on the decision
   rule** (marked 15 October 2026, before any lockbox run)", covers the floor and the number of models, and says
   nothing about the hypothesis line, the split or the comparator. If the owner also wants a marker at the top, the
   smallest one that follows that convention is one dated sentence added to the end of the line-20 passage:
   "**Superseded on the primary hypothesis** (marked 23 November 2026, before any lockbox run): item 38." I would
   not insert a new paragraph between lines 8 and 10, because records cite this file by line number
   (`docs/records/2026-11/design_review_2026-11-20.md` cites lines 62 to 63, 103, 1171 to 1172 and 2602 to 2603).
   The frozen baseline is a separate file and is not touched either way.
3. **The six baselines.** If the owner would rather the registration keep 9.131's "four", that is a correction to
   the row or to the scorer, not to this item; the draft follows the code and item 32a.
4. **(d) can be cut down** to its last sentence if the owner rules `[R 9]` before registering; then the ruling goes
   in its place.

---

## 2. Draft dated addition to decision 9.131

Row 9.131 is line 251 of `docs/open_decisions.md`, 7,944 characters, with 22 `**` markers (paired). Two replacements,
each of a fragment that occurs exactly once in the row (checked). The first adds 541 characters and one `**` pair;
the second adds 71 characters. Applied together the row is 8,556 characters with its markers paired (computed on
the row at `64d0ded`), under the 19,000 ceiling.

The owner reversed their own statement; they did not correct a misreading by the session. So this is a dated addition
that keeps the earlier quote, and not an in-place fix of the kind the owner asked for on 13 November for 9.131.

### Replacement 1 (the body)

Anchor, to be replaced:

```
and when a pair was established does not enter it (the owner: "when the drug-indication pair was established is irrelevant").
```

New text:

```
and when a pair was established does not enter it (the owner: "when the drug-indication pair was established is irrelevant"). **Reversed by the owner, 23 November 2026:** "I actually disagree that when it was established is irrelevant because that is highly correlated to the type and amount of research available for the pair". So the sentence before this addition no longer stands: when a pair was established bears on the test. How it enters is the owner's and is not ruled; `docs/experiment_design.md` A5 names a time split as one of the "mandatory parts of the primary analysis", and the registration's confirmatory specification of 8 October 2026 carried none.
```

If item 38 is registered in the same turn, the last sentence can instead end: "...carried none; amendment item 38
holds the open rule as `[R 9]`." Use that form only if item 38 exists when the row is committed (CLAUDE.md: a
reference names something that exists).

### Replacement 2 (the status column)

Anchor, to be replaced (the backslash is in the row):

```
open: STAR\*D and CATIE access through a faculty lead recipient, the unestablished access terms |
```

New text:

```
open: STAR\*D and CATIE access through a faculty lead recipient, the unestablished access terms; how the date a pair was established enters the test (reversed 23 Nov) |
```

### One further sentence, optional, and my finding rather than the owner's words

The row says the leak "untrained" must exclude is "the same pair through another route, such as a second label source
or the drug's leakage group, which the registered split by leakage group guards". That is true of label routes. It is
silent on the graph route of section 3.4. If the owner wants the row to say so, add after "guards" (anchor: `which
the registered split by leakage group guards`, unique): " (it does not guard the graph's own edges, which were
curated over every perturbation and carry no date; recorded 23 November 2026)". 131 characters, no markers.

---

## 3. Options for how establishment date enters (`[R 9]`): for the owner to rule

### 3.1 The owner's premise, checked on the repository's own table

The owner's claim is that when a pair was established is "highly correlated to the type and amount of research
available for the pair". The repository can measure the "amount" half directly, because its literature table holds a
PubMed id and a publication year per report and per (perturbation, symptom) pair.

Measured today, 23 November 2026, on `data/releases/v0.4/literature/literature_reports.parquet` (built 6 October
2026; 214,375 text-mined PubTator3 and CTD reports; **release v0.4, not the v5 tables**, which are absent with
`data/processed`):

- 16,432 pairs hold a report with a year. Spearman correlation between a pair's first-report year and its number of
  distinct PubMed ids: **-0.62** (genes -0.54 over 11,093 pairs; drugs -0.54 over 5,339).
- Median distinct PubMed ids per pair by first-report year: genes 5 (2005 or earlier), 2 (2006 to 2015), 1 (after
  2015); drugs 7, 2, 1.
- Per-pair count against the per-perturbation popularity the code uses: Spearman 0.68. So the per-perturbation count
  tracks pair-level research, and leaves about half its rank variance unexplained. "Coarsely" is fair.
- On the label side (`evidence_full` of v0.4): 1,180 of 3,034 gene rows carry a date (928 by biocuration date, 252 by
  the cited publication) and **0 of 876 drug rows** do. Among dated gene rows, label date against the perturbation's
  popularity: Spearman -0.32; median popularity 4 for rows dated to 2015 or earlier and 1 for the 588 dated after.

So the premise holds on the project's own data, for the amount of research. Two cautions. Part of the correlation is
mechanical: an older pair has had longer to collect papers. And these are text-mined co-mentions, a proxy for
research on a pair, not a count of studies of it.

Outside the repository (according to PubMed; abstracts only were read, no full text, and none of these is added to
`docs/references.bib`):

- Stoeger, Gerlach, Morimoto and Nunes Amaral 2018, PLoS Biol ([DOI](https://doi.org/10.1371/journal.pbio.2006643)):
  a small set of gene properties lets them "accurately predict the number of publications on individual human genes,
  the year of their first report, the levels of funding awarded by the National Institutes of Health (NIH), and the
  development of drugs against disease-associated genes". That ties publication count and first-report year to
  common causes at the gene level. It is not a statement about pairs.
- Second, independent: Haynes, Tomczak and Khatri 2018, Sci Rep ([DOI](https://doi.org/10.1038/s41598-018-19333-x)):
  "We found tremendous inequality across gene and protein annotation resources. We observed that this bias leads
  biomedical researchers to focus on richly annotated genes instead of those with the strongest molecular data."
- I found no source for the "type" half (that pairs established in different periods rest on different kinds of
  research) and did not search further; the task was options. It is the owner's statement and is recorded as such.

That a time-sliced test is the accepted way to show hypothesis mining, which is what the owner's fallback claims
(according to PubMed; abstracts only):

- Preiss, Stevenson and Gaizauskas 2015, JAMIA ([DOI](https://doi.org/10.1093/jamia/ocv002)): "Two approaches were
  used for evaluation: replication of existing discoveries and the "time slicing" approach."
- Crichton, Baker, Guo and Korhonen 2020, PLoS One ([DOI](https://doi.org/10.1371/journal.pone.0232891)): evaluations
  on "a time-sliced dataset of human-curated peer-reviewed biological interactions ... represent performance on
  real-world knowledge advances and are thus robust indicators of approach efficacy."
- Pu, Beck and Verspoor 2023, J Biomed Inform ([DOI](https://doi.org/10.1016/j.jbi.2023.104464)): "Varying prediction
  window length on the time-sliced evaluation methodology leads to hugely different results and interpretations of LBD
  studies." A caution for option C: the result depends on the cutoff.
- The method's usual origin is Yetisgen-Yildiz and Pratt 2009, J Biomed Inform
  ([DOI](https://doi.org/10.1016/j.jbi.2008.12.001)); its abstract does not use the term, and I did not read the full
  text, so I quote nothing from it.

This matters for the framing: the owner's test is "recovery of an untrained true hypothesis", and in the field that
phrase comes from, the standard evidence is recovery of hypotheses established after the training cutoff. A5 already
said this in the project's own words.

### 3.2 What the repository holds for each kind of data

| data | held? | where, and its limits |
|---|---|---|
| date a gene pair was established | partly | `evidence_date` in the evidence table, rule `publication_of_cited_reference_else_biocuration` (`configs/evaluation.yaml`); 39 per cent of gene rows dated on v0.4, most by biocuration date and not by publication; Orphanet-only pairs undated; "97 pairs carry the 2009 bulk-curation date" (design 6.1) |
| date a drug pair was established | no | 0 of 876 drug rows dated on v0.4; the drug slice is "pending" in `configs/evaluation.yaml`; design 6.1 has only a two-bin proxy (on SIDER's 2015 labels or not; 100 later-slice OnSIDES candidates on the build of early October), with "OnSIDES rows are dated by the release, an upper bound". No approval year is in the repository (`git grep first_approval` finds only that pending line); ChEMBL holds one per drug |
| research volume per pair | yes, as a proxy | literature table: distinct PubMed ids and first year per pair; on v0.4, 1,502 of 3,889 label pairs hold any report, so most label pairs sit in a "no report" stratum |
| research volume per perturbation | yes | `literature_popularity` (`mechanistic_pathway_learning/evidence/soft_priors.py` line 347), "Distinct PMIDs per perturbation in the literature report table, any symptom and relation"; reported as `macro_auprc_by_literature_popularity_bin` when a literature table is given |
| type of research per pair | weakly | the appraisal rubric columns of the literature table (study design, species) exist, but `study_design` reads `metadata_not_fetched` on the rows I looked at |
| date of a graph edge | no | no edge carries a date. PubMed ids per edge exist for OmniPath, CollecTRI and the project's curated edges (`mechanistic_pathway_learning/graph/edge_evidence.py`), so a year could be derived for those; Human-GEM, the Reactome layer and the definitional edges have none |

### 3.3 The options

Common to all: the held-out set is not drawn, so any of these can be registered outcome-blind now. None can be sized
on the current tables today, because `data/processed` is empty; every count below is from an earlier table and is
history. As a rough guide only: joining the October lockbox's membership (`configs/lockbox_v2.json`, drawn on
`evidence_full_v2`) to the v0.4 evidence table (a different table; 284 of 317 ids found; all `induces` rows, not the
kept-positive selection) gives 607 rows, of which 253 are dated (145 after 2015, 108 on or before) and 354 undated;
258 have a text-mined report on the pair and 349 have none. Symptoms with at least five rows: 10 overall; 9 and 9 in
the with-report and no-report strata; 7 and 6 in the after-2015 and dated-before strata.

**Option A. A stratified reading of the registered score, descriptive, outside the tested family.**
The H1 readings are reported again within strata of the held-out positives: by the date the pair was established
(genes only, where a date exists, with the undated as their own stratum) and by research volume on the pair (no
report, few, many), each stratum's positives scored against the same unlabelled pairs, model and best baseline side
by side.
- Data: held for genes by date (partly) and for every pair by volume (proxy). Drug dates are missing; without new
  sourcing the drug side is stratified by volume only.
- Cost to the held-out test: none to H1, which is untouched and spends no alpha. The strata are small. Splitting in
  two leaves each stratum roughly half the positives, so intervals at least about 1.4 times wider than the whole
  set's, and fewer symptoms reach the registered five positives (10 to 6 or 7 in the rough count above). The reading
  could show a gradient; it could not confirm the absence of one.
- A detail to fix before the draw: a negative has no establishment date, so only positives are stratified, and
  AUPRC changes with the number of positives in a stratum for that reason alone. The comparison that survives is
  model minus baseline within a stratum, or recall at a fixed rank.
- It is what the design review of 20 November proposed for the same concern (M5: "add literature-popularity strata
  beside the degree strata as a secondary reading. Cost: small"), moved from the perturbation to the pair.

**Option B. Establishment date, or pair-level research, as a covariate of the labelling propensity.**
- The date cannot be the covariate as it stands. The propensity is defined for every pair, labelled or not, and an
  unlabelled pair has no establishment date. What is defined for every pair is research volume on the pair, or the
  perturbation's own first-report year.
- Pair-level volume is close to the label. The literature table's `induces` reports are near-copies of what the
  labels record, so a propensity that reads them lets the label in through the propensity. The per-perturbation
  count was chosen to avoid this (decision 9.90 quotes Bekker, Robberechts and Davis 2019: "the propensity score
  needs to depend on fewer attributes than the final classifier").
- It changes the registered `label_likelihood`, so it needs an `Amends:` trailer and changes the model that is
  trained, not only what is reported.
- It rests on something unsettled: the confirmatory configuration as coded names no literature table, so even the
  per-perturbation slope is off (section 0.3). That would have to be settled first.
- Cost to the held-out test: no sample is spent, but the tested model changes before the draw, and a propensity
  intercept is weakly identified against the head's scale (decision 9.90 says so of the anchor).

**Option C. The time split promoted to a registered reading.**
Train on pairs established on or before the cutoff; score the pairs established after.
- As the primary reading it would replace item 25's split and the leakage-group design, which the owner ruled in
  detail on 13 October. I do not think the reversal asks for that, and I list it only for completeness.
- As a registered secondary reading it restores what A5 calls mandatory. Data: the gene side is built
  (`--time-split-cutoff`, cutoff 2015-12-31 in `configs/evaluation.yaml`); the drug slice is pending and has no
  dates. On v0.4 the gene side had 565 new positives, 129 of them dated by publication (finding 4, 6 October 2026,
  history), and design 6.1 says of it: "The split is mostly a new-gene split".
- Cost: separate training runs (the model trained on pre-cutoff pairs is not the confirmatory model), and the refit
  on the validation set is not implemented under the time split. If it is run on development perturbations only, it
  costs the held-out set nothing. If its test pairs include held-out perturbations, their labels are read outside
  the single scoring, which the registration forbids, so it would have to be development-only or follow the scoring.
- Its limit, which bears on the owner's word "type": the graph is not cut at the cutoff. A model trained on labels to
  2015 still reads edges curated to 2026. So a time split on labels answers "amount of research on the pair at
  training time" and does not answer the graph route of 3.4. Cutting the graph by edge year is possible only for the
  edge families that carry PubMed ids, and it is a new build.
- The result will depend on the cutoff (Pu, Beck and Verspoor 2023, above); the cutoff is already fixed in
  `configs/evaluation.yaml`, which is an argument for keeping it and not choosing another.

**Option D. Disclose and bound, with no new reading.** Paragraph (c) of the draft amendment as the whole response:
the claim is recovery of held-out hypotheses given today's curated physiology. Cost: nothing. It answers the owner's
disagreement only by narrowing the claim.

**Option E. A reading aimed at the graph route (the "type" half).** See 3.4. Report the held-out score in two strata:
perturbations whose own targets, edges or validation chain a session curated, and the rest (the "touched" log of
design review C3, remedy (ii): "report the held-out score in the touched and untouched strata separately. Most of the
log can be recovered from git"). Data: recoverable from git, one or two days by that review's estimate; not built.
Cost to the held-out test: none to H1; small strata again. It covers the project's own curation and not what
OmniPath's and CollecTRI's curators encoded.

### 3.4 Does anything guard against a held-out pair arriving through the graph's edges? No.

Plainly: nothing in the registration or the code guards that route by date or by source.

- The leakage groups act on labels and on shared targets. They decide which perturbations' labels are withheld. They
  do not touch which edges the graph holds.
- No edge carries a date (table in 3.2), and no build step restricts the graph to references before any cutoff.
- The curated edges are taken as known under decision 9.63 (b) (status: "decided (b) with the human-evidence rule"),
  so for the multiply-supported curated edges not even the edge gate can close one.
- The curation ran over every perturbation with every label in the tables. The registration says so of one case in
  its own words (the amendment of 9 October, on TTR): "The honest residual is that the edge set was chosen by a
  person reading physiology, not drawn by a rule". The design review's C3 says it of the rest, and its check found
  the facts right: "Some fixes were prompted by a known drug-symptom pair" (decision 9.124; the chains of
  `configs/physiology_validation_set.csv`).
- What partly bears on it, without guarding it: H2's rewiring reading (the graph's content matters, whatever its
  origin); item 25c's unseen-mechanism stratum (a drug none of whose targets is in training, which still reads the
  curated edges downstream of those targets); item 12b (no Open Targets statement lands on a scored row); decision
  9.134 (sourcing samples come from the training portion, binding only from the draw of decision 1.1); and the
  registration's rule that label selection is "never from any model's predictions".

Whether this route is a flaw or the point is a judgement for the owner. Encoding established mechanism in the graph
is what a mechanistic model is for, and A3 of the design keeps symptom-level links out of the edges. The route
matters only for what the exam claims: recovery "given curated physiology" is supported; "the model would have found
this before the field did" is not tested by anything registered.

A direct check that is possible once the tables are rebuilt, and that I could not run: count the held-out label pairs
whose cited reference (the HPO reference PubMed ids of `docs/hpo_reference_publication_dates.json`) is also a
reference of a graph edge on a path from that perturbation. It needs `data/processed`.

### 3.5 Recommendation (the owner decides)

**A, with the scope statement of D in the amendment, and the gene-side time split of C as a development-only
secondary reading; not B; E if the owner wants the "type" half addressed and accepts the git mining.**

Reasons:
- A answers the reversal in the terms the owner used (research available for the pair), with data the repository
  already holds, without touching H1, the split or the model, and can be registered before the draw.
- D costs nothing and is true whatever else is ruled; without it the registration claims more than the design tests.
- C's gene side exists and A5 already calls it mandatory. Run on development data it spends nothing of the held-out
  set. I would not wait on the drug slice: it has no dates, and the design's own caveat on it is that its dates are
  upper bounds.
- B changes the trained model on a covariate that is either undefined for unlabelled pairs or too close to the
  label, and it sits on the unsettled question of whether the confirmatory run reads a literature table at all.
- Either way A5's sentence and the registration should be made to agree: if C is not registered, A5's "mandatory"
  needs a dated addition saying so; if it is, the registration should say where.

What I am not sure of: whether the strata of A will be large enough on the redrawn held-out set to show anything.
That cannot be known until the v5 tables are rebuilt and the set is drawn, and decisions 5.2 and 8.8 (the power
simulation) are still outstanding for the unstratified test.

Questions the owner would need to answer for A or C, none of which I have assumed:
1. Date strata: the registered 2015-12-31 cutoff, or another boundary? Undated pairs as their own stratum?
2. Volume strata: boundaries on distinct PubMed ids per pair (for example none, 1 to 2, 3 or more), fixed before the
   draw.
3. For drugs: source dates (label history, approval year), or stratify by volume only?
4. Whether the confirmatory run names a literature table (section 0.3), which also decides whether
   `macro_auprc_by_literature_popularity_bin` is reported at all.

---

## 4. What could not be checked, and why

- **Anything on the current (v5) tables or graph.** `data/processed` is empty after the container replacement. Every
  count here is from release v0.4 (6 October 2026) or from `configs/lockbox_v2.json` (8 October 2026) and is history.
  The stratum sizes in 3.3 join two different tables and are a rough guide only.
- **The owner's words of 23 November confirming registration.** I hold only the session's report of them; the draft
  leaves a marked gap.
- **Whether the confirmatory run is meant to name a literature table.** The code default and the batch configuration
  say no; item 34d is conditional; I found no ruling.
- **The full texts of the six outside papers.** Abstracts only, through the PubMed connector. The quotes above are
  from the abstracts. `docs/literature_bias_2026-11-20.md` (an Opus pass, "unconfirmed; needs verification on Fable")
  cites related work; I did not rely on it or recheck it.
- **The "type of research" half of the owner's premise.** No source found or sought beyond the above; the
  repository's rubric columns that might measure it were not populated on the rows read.
- **The pair-reference overlap check of 3.4.** Needs the built edge-evidence table.
- **The study-sheet diagrams, the generators and the suite.** Not run: nothing was changed in the repository.

## 5. Follow-ups if the drafts are accepted (for the session, not done here)

- Commit order: the row change to `docs/open_decisions.md` first, then the generated pages in their own commit
  (CLAUDE.md, "Documents"); the amendment needs no `Amends:` trailer as drafted.
- Stale wording to correct in the same turn (CLAUDE.md, "Code"): `docs/experiment_design.md` section 6.5's heading
  "Equifinality test (primary hypothesis)" and A5's "mandatory" (dated additions, the design being a living
  document); `configs/evaluation.yaml` header and its `primary_endpoint` block; `docs/research_summary.md`, which
  names neither 9.131 nor hypothesis mining. `git grep 'established is irrelevant'` finds the quote in
  `docs/open_decisions.md` only, so no code comment carries the reversed claim.
- `tests/test_study_sheet_diagrams_current.py` will name any diagram that depicts row 9.131.
- Row 9.131's "the best of four baselines" against the scorer's six: the owner's call whether to correct the row.
- The outside papers, if any is to be cited in the repository, go into `docs/references.bib` by the convention of
  commit `8ad304c` (PubMed record confirmed against Europe PMC), with "abstract only" in the note.

---

## 6. Draft: the per-pair research stratum (owner approved 23 November 2026)

The owner, 23 November 2026, asked "Do you want the per-pair research stratum registered as a descriptive
reading?": "2 yes". This section drafts it as one self-contained sub-item that can sit under item 38 whatever the
item's claim becomes. It does not touch item 38's heading, (a) or (b), which wait on the owner. It is lettered (g)
here to follow the draft's (a) to (f); the letter is the session's to change.

### 6.1 What was read to draft it

- **The count's source is already frozen.** `scripts/rebuild_data_layer.sh` lines 328 to 329 make the v5 literature
  table, `data/processed/literature_v5/literature_reports.parquet`, from
  `data/releases/v0.4/literature/literature_reports.parquet` by `experiments/rekey_literature_to_fine.py`, whose
  docstring says "no row is added, dropped or re-mapped": only the symptom column is renamed to the fine constructs
  (decision 9.58). The release file is pinned in `data/releases/v0.4/MANIFEST.json` (sha256 `cf4ce52d7c8e5386...`,
  214,375 rows, built 6 October 2026). So the counts exist, unchanged, since before any held-out set.
- **No code computes a per-pair count.** `literature_popularity`
  (`mechanistic_pathway_learning/evidence/soft_priors.py` line 347) counts distinct `pmid` per `perturbation_id`.
  The per-pair count is the same expression grouped by `perturbation_id` and `symptom`. It has to be written.
- **The scorer can take a per-pair stratum without a new metric.** `experiments/score_confirmatory.py` lines 418 to
  428 call `macro_auprc(chosen, labels, labelled, macro_columns)` and `micro_auprc(chosen, labels, labelled,
  scored_columns)`, where `labelled` is a mask per (perturbation, symptom) cell. A stratum is that mask restricted to
  the cells of the stratum. The existing bin readings (`macro_auprc_by_degree_bin`) bin perturbations, not pairs, so
  they cannot be reused as they are.
- **Bin sizes, as history.** On release v0.4 (measured 23 November 2026; not the v5 tables), distinct PubMed ids per
  `induces` label pair, 3,881 pairs: none 2,387 (genes 2,180, drugs 207); one or two 610 (genes 508, drugs 102);
  three or more 884 (genes 346, drugs 538). Over all 18,205 cells of those perturbations: none 14,809; one or two
  1,817; three or more 1,579.
- **Two things this showed that the draft has to handle.** Tertiles cannot be formed, because more than a third of
  pairs tie at zero. And the strata are confounded with perturbation type: most gene pairs have no report, most drug
  pairs have three or more.
- **A structural zero.** The v0.4 literature table holds 10 symptoms. Two label symptoms of v0.4,
  `irritability_or_aggression` and `psychomotor_retardation`, have no report for any perturbation, because no
  descriptor maps to them. Their zeros mean "not covered", not "no research".

### 6.2 The text

> **g. A descriptive reading by the research available on the pair, fixed before the draw** (the owner, 23 November
> 2026, asked "Do you want the per-pair research stratum registered as a descriptive reading?": "2 yes"). It answers
> the owner's objection of the same day, that when a pair was established "is highly correlated to the type and
> amount of research available for the pair", for the amount, with the one per-pair measure the project holds for
> every pair.
>
> **The count.** For each (perturbation, symptom) cell, the number of distinct PubMed ids (column `pmid`) among the
> rows of the literature report table with that `perturbation_id` and `symptom`, over every relation the table holds
> (`induces`, `relieves`, `associated_with`), and 0 for a cell with no row. The table is
> `data/releases/v0.4/literature/literature_reports.parquet` (SHA-256 `cf4ce52d7c8e5386d906d308af21c48f9da3eddce810d71b891f57fe8b22a587`
> in that release's manifest; PubTator3 and CTD reports, built 6 October 2026), read after
> `experiments/rekey_literature_to_fine.py` renames its symptoms to the fine constructs, which adds, drops and
> re-maps no row. It is the per-pair form of the per-perturbation count the code already takes
> (`literature_popularity`); the per-pair function is not written at the time of this amendment. The table was
> released before any held-out set existed and is pinned by its hash, so the counts cannot follow the draw or any
> score. A later literature build does not replace it for this reading.
>
> **The strata, fixed here.** Three, by the count: **none** (0), **few** (1 or 2) and **many** (3 or more). They are a
> stated cut and not tertiles, because more than a third of cells have no report and tie at zero. Zero is its own
> stratum because it is the stratum the question is about. The cut between few and many is the median count among
> the pairs that have a report (2, release v0.4), so "many" is above that median; it is a convention, fixed before
> the draw and not tuned. The two-stratum form, none against any (1 or more), is reported beside it always, since it
> depends on no cut.
>
> **Every cell is binned, positive or unlabelled.** The count is defined for every cell, so a stratum holds its own
> positives and its own unlabelled cells, and an AUPRC inside it is an AUPRC: both the pairs to find and the pairs
> to rank them above have the same amount of text-mined research. A cell the registered scorer does not count as
> labelled is not counted here either.
>
> **Symptoms the table does not cover are left out, and named.** A symptom with no row in the literature table for
> any perturbation has a count of zero by construction, which says the table lacks a descriptor for it and not that
> no one studied it. Such a symptom enters no stratum, and the report lists which were left out.
>
> **The scoring.** Inside each stratum, the registered macro and micro AUPRC of the tested model and of every
> registered baseline, on the held-out set, over the same seeds; the reading is the seed mean of the model minus
> the best baseline, the best baseline of a stratum being the one with the highest seed-mean score in that stratum,
> chosen without reference to any model, as for the whole set. A symptom enters a stratum's macro average under the
> registered `minimum_positives_to_score`: at least five positives and one negative among that stratum's cells. The
> symptoms that enter are listed per stratum, because the strata will not share one list and their macro averages
> are then averages over different symptoms; the micro reading does not have that limit. Each difference is
> reported with its 95 per cent interval from the registered paired bootstrap over leakage groups, with the number
> of positives and of cells in the stratum. The same readings are given for genes and for drugs apart wherever a
> stratum of that type reaches the minimum, because the strata differ in their mix of types: most gene pairs have
> no report and most drug pairs have several (release v0.4).
>
> **It is descriptive.** It is reported in the section labelled descriptive, beside the nosology readout of item 26
> and the indices of design section 6.5. It enters neither H1 nor H2 nor P1, spends no alpha, and no interval of it
> is compared with a level. It changes no model, split or threshold.
>
> **What each outcome would and would not show, stated before any is seen.**
> - *The difference is above zero in the "none" stratum, its interval excluding zero.* The model's advantage over
>   the baselines is not confined to pairs that the literature table co-mentions. That is evidence against "it
>   reproduces well-studied links only", in the sense this count measures. It does not show that those pairs were
>   unstudied: every label has a source behind it, and text mining misses papers. It does not show that the graph's
>   edges were free of the research behind the pair, and it does not show that the model would have found the pair
>   before it was established.
> - *The difference is above zero in "many" and its interval covers zero in "none".* That is what reproduction of
>   well-studied links would look like. It is also what a real advantage would look like in a stratum with too few
>   positives to resolve it. The number of positives and the interval's width are reported so a reader can tell
>   which is the likelier; the reading cannot.
> - *A trend across the three strata* is reported as a description. Because the strata differ in their share of
>   positives and in their mix of genes and drugs, a difference between two strata's AUPRC values is not read as an
>   effect of research volume; only the model-minus-baseline difference inside a stratum is read.
> - Neither outcome is a test at a level, and neither confirms nor withdraws H1.
>
> **Registered rules.** This sub-item adds no rule to `configs/registered_rules.json` and changes none; it reads
> `minimum_positives_to_score`, `bootstrap_unit` and `num_bootstrap` as they are. The commit that registers it
> carries no `Amends:` trailer.

### 6.3 Choices made here that the owner should confirm

1. **Which reports count.** Distinct PubMed ids over every relation in the table, including `relieves` and
   `associated_with`, as "research on the pair". The alternative is `induces` reports only, which is closer to "the
   link was already reported" and further from "amount of research". I chose every relation because the owner's
   words were "research available for the pair", and because it matches the existing per-perturbation count.
2. **The cut at 3.** A convention (above the v0.4 median of 2 among pairs with a report). The two-stratum form is
   reported always, so nothing rests on it alone.
3. **Binning unlabelled cells by their own count**, so each stratum is a whole AUPRC. The other way, positives
   stratified against all unlabelled cells, would make "none"-stratum positives compete with well-studied negatives.
   My section 3.3 sketched that other way; this replaces it.
4. **The v0.4 release table as the fixed source**, never a later build. It is frozen and pinned, which is what
   makes the reading outcome-blind; the cost is that its counts stop in October 2026.
5. **Leaving out symptoms the table does not cover.** On v0.4 that is two symptoms. On the fine constructs it may be
   more; see 6.4.
6. **Genes and drugs also reported apart.** I added this because of the type confound. It makes more, smaller
   strata. The owner may prefer the pooled reading alone.
7. **The three interpretation bullets.** They are mine. In particular the sentence that a positive result in "none"
   counts as evidence against "it reproduces well-studied links only" is the example the brief gave, bounded by
   what the count cannot see.
8. **Per-stratum best baseline.** Chosen inside each stratum, by the registered rule. The alternative is to keep
   the whole-set best baseline in every stratum.

### 6.4 What could not be checked

- **Anything on the v5 tables.** `data/processed` is empty. Not checked: how many fine constructs the re-keyed
  table covers; whether every v5 perturbation id (after item 37m's drug, prodrug and metabolite nodes) matches a
  `perturbation_id` of the v0.4 literature table, where a mismatch would put a studied drug in "none"; and the
  stratum sizes on the held-out set, which is not drawn.
- **Whether each stratum will hold five positives for any symptom.** As history only: the October lockbox joined
  to the v0.4 table gave 9 symptoms with at least five rows in each of the with-report and no-report halves
  (section 3.3). Three strata, and genes and drugs apart, will be thinner. Decisions 5.2 and 8.8 (the power
  simulation) are outstanding for the unstratified test as well.
- **Whether the registered scorer's interval can be reused unchanged.** I read lines 418 to 428 only. The bootstrap
  resamples rows by group, which a per-cell mask should pass through, but I did not trace the whole function, and
  nothing was run.
- **Where the cut would live in code.** A constant with a test in `tests/test_registered_defaults.py` would hold it
  without a new entry in `configs/registered_rules.json`. If the owner wants it asserted as a registered rule, that
  is a new entry and my "no `Amends:` trailer" needs rechecking against how the generator treats an added rule.

---

## 7. Revised item 38 (owner, 23 November 2026)

Sections 1 and 2 are kept above as the record of the first draft. This section replaces them as the draft to put to
the owner. Nothing in it is confirmed by the owner word for word except the quotes.

### 7.1 What the owner said today, and what it reverses

In order, 23 November 2026:
1. On the hypothesis-mining framing: "I like that framing but I think it requires a much higher burden of proof than
   current data can show".
2. Asked whether item 38 should claim held-out causal link recovery, with hypothesis mining as the stated use:
   "1 I don't think the current experiment can truly show it 2 yes".
3. Asked whether "it" meant hypothesis mining or held-out causal link recovery itself: "I meant both".

So the registration claims neither. That reverses 9.131's ruling of 13 November ("the qualifying exam claims
hypothesis mining, by the recovery of untrained true causal hypotheses") and the row's sentence that "the registered
confirmatory score already measures that recovery". The claim below is the session's proposal, which the owner has
not confirmed; it is drafted for them to confirm or change.

### 7.2 The text (replaces the heading, (a) and (b) of section 1; the rest adjusted as marked)

> Amendment, 23 November 2026 (second), written before any lockbox run and before the held-out set has been drawn
> (decision 1.1 is open).
>
> **38. The primary claim is held-out prediction: the registered model predicts the labelled symptom associations of
> perturbations held out by leakage group better than the registered baselines, given current curated physiology. It
> claims no causation and no discovery. The equifinality indices are reported as descriptive** (the owner, 23
> November 2026: "[THE OWNER'S WORDS CONFIRMING THIS CLAIM, TO BE PUT IN BY THE SESSION ONCE GIVEN]"). Decision 9.131
> recorded on 13 November 2026 that the exam claims hypothesis mining, by the recovery of untrained true causal
> hypotheses; that ruling never reached this document, and the owner reversed it on 23 November 2026 before it did:
> "I like that framing but I think it requires a much higher burden of proof than current data can show", and, asked
> whether the current experiment can show hypothesis mining or the recovery of held-out causal links: "I don't think
> the current experiment can truly show it", meaning "both". Until today this document's opening still named the
> equifinality indices as the primary hypothesis.
>
> **a. The claim.** For perturbations held out of training whole (genes by the registered disease-cluster grouping,
> drugs by item 25's target rule), the registered model ranks the symptoms their labels record above the symptoms
> they do not, better than the best of the six registered baselines. "Given current curated physiology" is part of
> the claim: the model reads a graph built from today's curated resources, (c). The claim is about labels. A label
> is a recorded association between a perturbation and a symptom: a symptom annotated to a disease a gene is
> recorded as causing, or an adverse event on a drug's label. **`induces` is the name of the relation those labels
> are filed under. It is not an assertion that the perturbation causes the symptom**, and nothing in this
> registration tests that it does. The claim is likewise not that the model finds links before they are known: every
> held-out label was already recorded when the model was built.
>
> **b. The test is the confirmatory test already registered, unchanged.** H1 as it stands is the test of the claim:
> the macro, micro and both within-strata readings of the tested model minus the best registered baseline of each
> reading, above zero on the held-out set, decided by the paired interval with no magnitude floor at the registered
> level (`configs/registered_rules.json`; items 18, 25, 33 and 34). The baselines are the six
> `experiments/score_confirmatory.py` holds: popularity, degree_popularity, the two per-type baselines of item 32a,
> the random walk with restart and TransE. H2, read after H1 as item 18 registers, says whether the content of the
> graph carries the prediction, and not its degree sequence alone: the model on the real graph against the same
> model on a graph rewired within each relation. P1 follows as registered. This item adds no reading to the tested
> family, removes none, and changes no model, split, threshold or level.
>
> **c. What "held out" covers, and what it does not.** It covers the labels: no label of a held-out perturbation
> enters training, and the leakage groups keep the same pair from arriving through a second label source or a drug
> sharing a target. It does not cover the graph. The graph is built from curated resources and this project's quoted
> rows over every perturbation, before the held-out set is drawn; no edge carries a date, and nothing restricts the
> graph to what was known before a pair was recorded. So a held-out pair can be predicted because the edges encode
> the research that established it. H2 says whether the graph's content carries the prediction; it does not say
> whether that content is independent of the pair.
>
> **d. When a pair was established: open, `[R 9]`.** *(As section 1's (d), unchanged but for its second-last
> sentence, which now reads:)* Whether a time split is registered, beside the descriptive reading of (g), is `[R 9]`,
> which only the owner's ruling fills, and it is to be filled before the held-out set is drawn.
>
> **e. The equifinality indices are descriptive.** *(As section 1's (e), unchanged.)*
>
> **f. Relief is not trained and nothing is claimed for it.** The `relieves` relation is not trained by the
> registered model, and no route to predicting what a drug relieves is built or validated (decision 9.131). Nothing
> about it is registered here.
>
> **g. A descriptive reading by the research available on the pair.** *(Section 6.2, unchanged: it uses neither
> "causal" nor "hypothesis", and what it says each outcome would and would not show holds for this claim as written.)*
>
> **h. What the claim is not, and what each stronger claim would need. Neither is registered; both are future work.**
>
> *To become hypothesis mining* (the model proposes links that are later established), the test would need two
> things this design does not have. First, a split in time: training on the pairs recorded up to a cutoff and
> scoring those recorded after it, which `docs/experiment_design.md` A5 names and section 6.1 describes, built for
> the gene side only and carried by no part of this registration. Second, a graph restricted to what was known at
> the cutoff, because a model trained on labels to the cutoff that reads edges curated afterwards has been told
> what was found later. No edge carries a date. PubMed ids exist per edge for the OmniPath, CollecTRI and
> project-curated edges (`mechanistic_pathway_learning/graph/edge_evidence.py`), from which a year could be derived;
> Human-GEM's and Reactome's edges have none. Drug labels carry no date at all in the evidence table.
>
> *To become causal* (the perturbation causes the symptom, through the modelled route), the labels would have to
> support a causal reading and the test would have to bear on the route. The two label sources differ here. A gene
> label rests on a typed attribution: a pair is a label only when at least one gene-disease association behind it
> is disease-causing, and pairs resting on susceptibility, candidate, modifier, biomarker, polygenic or fusion
> associations alone are set aside as grade C (`docs/experiment_design.md` section 4.3: "Grade A requires at least
> one disease-causing association"). That makes the gene the cause of the disease; the symptom is then a feature
> recorded for the disease, at a frequency, and whether the gene's loss produces it through the brain routes the
> graph holds is not established by the annotation. A drug label is weaker: an adverse event is reported in a
> treated population, and `docs/experiment_design.md` A4 says of such events that they "are confounded by indication
> ... and follow reporting conventions". Decision 9.124 measured it on the dry run of decision 9.121: of the 106
> rows read where a drug both treats a construct and is labelled as inducing it, most were the treated disease in
> the trial or post-marketing population and not an effect of the drug. A causal claim would therefore need, at the
> least, labels restricted to those with a causal design behind them (for drugs, events above placebo in controlled
> arms, which item 3 reads only as the power behind an evidenced negative), and an intervention on the route itself:
> a prediction of what changes when a named module or edge is removed, checked against data the model did not see.
> The sufficiency test of design section 6.5 removes a module inside the model and reads the model's own output, so
> it describes the model and tests no cause.
>
> **What this item supersedes in the opening of this file, which is kept as the record.** *(As section 1's paragraph,
> with "(a), (b) and (e)" unchanged.)*
>
> **What this item changes in the registration, and what it does not.** It states the claim the registered test
> tests, says what that claim is not, moves the equifinality indices from primary to descriptive and adds one
> descriptive reading, (g). It changes no registered rule: `configs/registered_rules.json` holds the same twelve
> rules, so the commit that registers this item carries no `Amends:` trailer. It is outcome-blind: no held-out set
> has been drawn, decision 1.1 being open, so no confirmatory result existed to see. It leaves open `[R 9]`, and
> decision 5.2 (whether P1 is primary at all) as it was.

### 7.3 Revised dated addition to decision 9.131 (replaces section 2)

Three replacements in row 9.131 (line 251 of `docs/open_decisions.md`), each of a fragment that occurs exactly once
(checked at `64d0ded`). Applied together the row is 9,557 characters with its `**` markers paired, under the 19,000
ceiling. The additions record the owner's words and what they reverse; the session's proposed claim is left out.

**Replacement 1, the date.** Unchanged from section 2: the anchor `and when a pair was established does not enter it
(the owner: "when the drug-indication pair was established is irrelevant").` and its new text there (541 characters
added). Do not use section 2's variant that points to `[R 9]` unless item 38 is committed in the same turn.

**Replacement 2, the claim.** Anchor:

```
what the exam claims for it is that its modules recover true hypotheses the model never trained on.
```

New text (969 characters added, one `**` pair):

```
what the exam claims for it is that its modules recover true hypotheses the model never trained on. **Reversed by the owner, 23 November 2026: the exam claims neither hypothesis mining nor the recovery of causal links.** On the hypothesis-mining framing: "I like that framing but I think it requires a much higher burden of proof than current data can show". Asked whether the registration should claim the recovery of held-out causal links, with hypothesis mining as its stated use: "1 I don't think the current experiment can truly show it 2 yes". Asked whether "it" meant hypothesis mining or the recovery of held-out causal links itself: "I meant both". So the ruling of 13 November 2026 that "the qualifying exam claims hypothesis mining, by the recovery of untrained true causal hypotheses" no longer stands, and neither does the sentence after this addition that "the registered confirmatory score already measures that recovery": the owner holds that the current experiment can show neither. What the exam claims in their place is the owner's and is not ruled.
```

**Replacement 3, the status column.** Anchor:

```
ruled 13 Nov: the objective and (a)-(d); the fallback's test (recovery of untrained true hypotheses); the qualifying exam claims that recovery for causal hypotheses, treatment hypotheses the extension; open: STAR\*D and CATIE access through a faculty lead recipient, the unestablished access terms |
```

New text (103 characters added):

```
ruled 13 Nov: the objective and (a)-(d); reversed by the owner 23 Nov: that the qualifying exam claims hypothesis mining or the recovery of causal hypotheses, and that the date a pair was established is irrelevant; open: what the exam claims in their place; how the date a pair was established enters the test; STAR\*D and CATIE access through a faculty lead recipient, the unestablished access terms |
```

Two notes. The "2 yes" of the owner's second answer is recorded as said; what question 2 was is the session's to
state if the row should say (my understanding is that it approved the per-pair stratum of section 6, and I did not
see the question list). And once the owner confirms a claim, "What the exam claims in their place ... is not ruled"
is replaced by their words in the same commit.

### 7.4 Where living documents state a framing (for a follow-up; none edited)

Searched: `README.md`, `docs/research_summary.md`, `docs/experiment_design.md`, `docs/study_sheet.md`,
`docs/confirmatory_runbook.md`, `docs/figures.md`, `docs/exploration_queue.md`, `CLAUDE.md` (`git grep -i` for
causal, hypothesis mining, mechanism inference, mechanism recovery).

| place | what it says | against the floor claim |
|---|---|---|
| `docs/preregistration.md` lines 7 to 8 | "Primary hypothesis: see experiment_design.md section 6.5 (equifinality ...)" | superseded by item 38; kept as the record |
| `docs/experiment_design.md` line 32 | "This turns the task from knowledge-graph completion into mechanism inference." | claims more than prediction of labels |
| `docs/experiment_design.md` line 35 | "plus a time split, so the test measures mechanism recovery rather than literature reproduction" | the registration holds no time split, and item 38 (h) says what that costs |
| `docs/experiment_design.md` line 50 (A5) | a time split and orthogonal validation "are mandatory parts of the primary analysis" | not true of the registration |
| `docs/experiment_design.md` line 247 | heading "6.5 Equifinality test (primary hypothesis)" | no longer primary |
| `docs/research_summary.md` lines 30 to 35 | the model "predicts which symptoms a held-out gene or drug produces better than models that use network proximity or node degree alone" | already the floor claim in substance; "produces" reads as causal |
| `configs/evaluation.yaml`, `primary_endpoint` and header | pathway-wise split, three comparators, 0.05 | already marked superseded in its header; the header does not name item 38 |
| `docs/open_decisions.md` row 9.131 | the hypothesis-mining ruling | section 7.3 |
| `docs/records/2026-11/design_review_2026-11-20.md` line 268 | recommends hypothesis mining as the exam's framing | a record: a dated addition, not an edit |

Hypothesis mining as the exam's framing appears in no living document other than row 9.131. No hit in `README.md`,
`docs/study_sheet.md`, the runbook or the figures page. `docs/research_summary.md` names neither 9.131 nor the
reversal.

### 7.5 Choices the owner should confirm

1. **The claim's wording** in the heading and (a): "predicts the labelled symptom associations of perturbations held
   out by leakage group better than the registered baselines, given current curated physiology". It is the
   session's proposal.
2. **"Recorded association" as what a label is**, and the sentence that `induces` is a relation name and not a
   causal assertion.
3. **(h) as written.** Both halves are mine. The causal half says gene labels rest on a stronger attribution than
   drug labels, on the design's own grading rule, A4 and decision 9.124; and it calls the 6.5 sufficiency test a
   description of the model. The owner may want less said, or the requirements stated differently.
4. **(c)'s last sentence**, that H2 does not show the graph's content is independent of the pair.
5. **Still open from before:** (e) the indices as descriptive; `[R 9]`; the eight choices of section 6.3.
6. **The 9.131 additions**, which say the 13 November ruling "no longer stands". That is my reading of "I meant
   both"; the owner may prefer "not claimed for now" to "reversed", since they said they like the framing.

### 7.6 What could not be checked

- **The owner's words confirming the floor claim**: not yet given; the heading has a marked gap.
- **The study sheet itself** (the owner's Claude Docs document). I searched the repository's `docs/study_sheet.md`
  only and did not open the document, so whether a diagram or caption there states the hypothesis-mining or causal
  framing is unchecked. `tests/test_study_sheet_diagrams_current.py` will name any diagram tied to row 9.131 when
  the row changes.
- **Decision 9.124's counts** are quoted from the row as it stands (a Fable pass of 8 November 2026 on the dry run
  of 9.121); I did not open that pass's scratchpad table, and "most" is my summary of the per-construct counts the
  row lists (for example depressed_mood 2 genuine, 15 treated disease, 3 extraction errors).
- **Item 3's placebo arms**: I rely on item 34d's sentence that they "now supply a and are no longer loss weights";
  I did not count how many drug labels have a controlled arm, and cannot on the current tables.
- Everything in section 4 and 6.4 still applies: no v5 table, no run, no suite.

---

## 8. Revisions after the owner's answers of 23 November 2026

Sections 6 and 7 are kept as the record. This section revises (g), records the confirmation of (e), and drafts the
date reading that replaces most of `[R 9]`. The claim wording of section 7.2 (heading, (a), (b)) is not touched.

The owner's words, 23 November 2026:
- "research stratum: each cell has to first be exhaustively searched for first, which should help alleviate the drug
  vs gene split though it won't fix it".
- "e yes. Make them descriptive only. Any suggestion on the date? I was just thinking separate reporting. Thin
  evidence but cheap to do".

### 8.1 What was read for this revision

- **The crosswalk.** `docs/symptom_crosswalk.csv` (24 coarse constructs) and `docs/symptom_crosswalk_fine.csv` (42
  fine constructs) hold, per construct, `hpo_names`, `meddra_preferred_terms`, `mesh_descriptors` and
  `mesh_descriptor_level`. MeSH descriptors exist for 11 of the 24 and 13 of the 42. So a query cannot rest on MeSH
  alone; the text terms have to carry it.
- **The two services' limits, already verified in the repository** (docstring of
  `experiments/fetch_record_identifier_crosswalk.py`, verified 9 November 2026). NCBI: "Make no more than 3 requests
  every 1 second" and "Run retrieval scripts on weekends or between 9 pm and 5 am Eastern Time weekdays for any
  series of more than 100 requests." Europe PMC: read on `www.ebi.ac.uk`, "whose robots file permits the REST path
  with crawl-delay 10"; its staff state "the current rate limit of 10 requests per second (or 500 per minute)"; the
  `europepmc.org` website is not read (the owner's ruling of 9 November 2026).
- **A precedent for count queries**, and its caution: `experiments/label_review/effect_site_keyword_counts.py`
  counts PubMed title-and-abstract hits per drug and says "A keyword count says that an abstract names the drug
  together with the words of the query. It does not say that the article measured the quantity".
- **Cells.** Release v0.4 (history, not v5): 1,655 perturbations (1,513 genes, 142 drugs) by 11 symptoms, 18,205
  cells. The current design has 42 fine constructs and, by item 25's own figure of 13 October 2026, 1,636
  perturbations, which would be about 68,700 cells; that product is mine and is not a count of any table.
- **Gene pair dates** (release v0.4, measured today; history): of 3,034 gene `induces` rows, 1,180 are dated and
  1,854 are not. 928 of the dated carry a biocuration date, none earlier than 2009 and 275 in 2009 itself; 252 carry
  the cited publication's date, the earliest 1996. By year: 11 before 2000, 331 in 2000 to 2009, 250 in 2010 to
  2015, 588 after 2015.
- **Drug approval dates.** The repository holds none for the perturbation set. `configs/ema_assessment_reports.csv`
  has a `marketing_authorisation_date` for its 55 rows only. ChEMBL's molecule record carries `first_approval`
  (checked through the ChEMBL connector on one drug: haloperidol, CHEMBL54, `first_approval` 1967, `usan_year`
  1965), but the project's pinned `data/raw/chembl_37` holds no molecule table.

### 8.2 One reading of the owner that needs confirming before anything else

"Exhaustively searched" is drafted below as **a structured query for every cell in two bibliographic databases,
returning a count**, with a hand-read sample to say what a count means. It is not a literature review of every cell:
at 18,205 cells (v0.4) or about 68,700 (fine constructs) no pass can read each cell's papers. If the owner meant
that each cell's papers are read, the procedure below is the first stage of that and the reading has to be scoped
separately.

### 8.3 Revised (g): the text

> **g. A descriptive reading by the research available on the pair: every cell is searched first, and the procedure
> is fixed before it runs** (the owner, 23 November 2026, asked "Do you want the per-pair research stratum
> registered as a descriptive reading?": "2 yes"; and on its measure: "research stratum: each cell has to first be
> exhaustively searched for first, which should help alleviate the drug vs gene split though it won't fix it"). It
> answers the owner's objection of the same day, that when a pair was established "is highly correlated to the type
> and amount of research available for the pair", for the amount.
>
> **What is searched.** Every cell of the scored table: every perturbation of the evidence table against every
> scored symptom construct, labelled or not, held out or not. Under decision 9.134 a count for a held-out cell may be
> collected; no count, for any cell, enters training, a constraint, a loss, a prior or the label selection. The
> counts are read only by this reading. The search is exhaustive and draws no sample, so, like item 37's sourcing,
> it does not wait on the draw of decision 1.1; it is run and its output hashed before the draw, so that neither the
> counts nor the strata can follow the held-out set or any score.
>
> **Where.** Two services, each answer kept in its own column. (1) PubMed, by the E-utilities `esearch` count. (2)
> Europe PMC, by its REST search on `www.ebi.ac.uk`. Europe PMC's abstracts of PubMed records are PubMed's own
> records, so on titles and abstracts the two are two renderings of one source and their agreement checks the query,
> not the literature. What Europe PMC adds that PubMed lacks is full text and records from outside PubMed. So three
> counts are kept per cell: PubMed, titles, abstracts and MeSH headings; Europe PMC, titles and abstracts; Europe
> PMC, full text. The text-mined count of the released literature table
> (`data/releases/v0.4/literature/literature_reports.parquet`, distinct `pmid` per cell) is kept beside them as a
> fourth, since it recognises a gene or a chemical as an entity and not as a string.
>
> **The count the strata use is the first, PubMed on titles, abstracts and MeSH.** Full text is searched and
> recorded but does not set a stratum: a symptom word in the body of a paper on a gene is more often incidental
> than a symptom word in its abstract.
>
> **How a query is built, per cell.** The perturbation's names AND the construct's terms, with a fixed last
> publication date `[P 20]` so that the count can be reproduced.
> - *A gene:* its HGNC approved symbol and approved name (`data/raw/hgnc`), searched in title and abstract. A symbol
>   that is also a common word or is one or two characters long is searched by its approved name alone; the list of
>   such symbols is written by rule before the run `[P 21]` and is not edited after counts are seen.
> - *A drug:* its name in the evidence table and the international nonproprietary and United States adopted names
>   ChEMBL lists as its synonyms, in title and abstract, with the name corrections the project already holds
>   (`configs/sider_drug_name_corrections.csv`). Trade names and research codes are not searched.
> - *A construct:* the `hpo_names` and `meddra_preferred_terms` of its row in `docs/symptom_crosswalk_fine.csv`
>   (`docs/symptom_crosswalk.csv` where a coarse construct is scored), each as a phrase in title and abstract, OR its
>   `mesh_descriptors` as MeSH headings where the row has any. A descriptor the row marks `diagnosis` is left out, as
>   the label side leaves diagnoses out; one marked `symptom` is used.
> - The Europe PMC queries are the same terms in its field syntax `[P 22]`.
> - The exact query string of every cell is written to the output with its three counts, the date and time of each
>   request, and the first identifiers returned, so that any count can be checked by reading.
>
> **Disagreement.** Nothing is reconciled. Each cell keeps all four counts. The report gives, per stratum boundary,
> how many cells would change stratum under the Europe PMC title-and-abstract count and under the text-mined count,
> and repeats the reading under each as a sensitivity reading. A cell with a PubMed count of zero and a Europe PMC
> full-text count above zero is listed as such.
>
> **What a count means, checked by reading.** A count says that a record names the perturbation and a term of the
> construct together. It does not say the record studied the pair. Before the counts are used, a fixed number of
> cells per stratum and per perturbation type `[P 23]`, drawn by a seeded rule from the development perturbations
> only after the held-out set is fixed (decision 9.134), have their first records read, and the share that concern
> the pair is reported beside the reading. The strata are not changed by it.
>
> **The strata.** Fixed here as a rule on the counts, which no outcome enters. Genes and drugs are binned apart,
> each by its own cells, because their counts differ in scale. Within a type: if no more than a third of its cells
> have a count of zero, three equal-count strata (tertiles) over its cells, ties kept together in the lower
> stratum; otherwise **none** (0), **few** (1 or 2) and **many** (3 or more), as in the first draft of this
> sub-item. Which of the two applied, and the boundaries it gave, are written with the hashed counts before the
> draw. The two-stratum form, none against any, is reported beside it always. Every cell is binned by its own
> count, positive or unlabelled, so that a stratum holds its own positives and its own unlabelled cells.
>
> **A construct with no searchable term is left out, and named.** *(As section 6.2. Under this procedure every
> construct with an HPO name or a MedDRA term can be searched, so this now applies to none of the 42 fine constructs
> that I can see; it stays as the rule.)*
>
> **The scoring.** *(As section 6.2, with one change: the reading for genes and for drugs apart is the main reading,
> and the pooled reading is given beside it.)* Inside each stratum of each type, the registered macro and micro
> AUPRC of the tested model and of every registered baseline on the held-out set; the seed mean of the model minus
> the best baseline of that stratum; `minimum_positives_to_score` applied within the stratum; the symptoms that
> entered, listed; the 95 per cent interval of the registered paired bootstrap over leakage groups; the number of
> positives and of cells.
>
> **What the search does and does not settle.** A cell of the released literature table with no co-mention was not
> thereby unresearched: a gene pair curated from an OMIM synopsis has a source the text mining did not link. A
> search of every cell by name and term reaches such papers where their abstracts name both, which is why it comes
> first. It narrows the difference between genes and drugs and, as the owner says, "won't fix it": drugs are named
> in far more records than most genes, an adverse event is reported in a label whether or not a paper studies it,
> and a count still measures naming and not study. That is why genes and drugs are read apart.
>
> **It is descriptive**, and **what each outcome would and would not show**: *(as section 6.2, unchanged.)*
>
> **Registered rules.** This sub-item adds no rule to `configs/registered_rules.json` and changes none. The commit
> that registers it carries no `Amends:` trailer.

`[P 20]` to `[P 23]` follow item 37's convention (a value a rule still needs, filled by measurement or by a stated
rule without a further ruling); `[P 1]` to `[P 19]` are in use. If the owner would rather rule each, they become
`[R n]`.

### 8.4 Cost of the search

One PubMed request per cell and two Europe PMC requests per cell.

| table | cells | PubMed requests | Europe PMC requests |
|---|---|---|---|
| release v0.4 (history) | 18,205 | 18,205 | 36,410 |
| 42 fine constructs by about 1,636 perturbations (my product, not a table count) | about 68,700 | about 68,700 | about 137,400 |

- PubMed at the pace the project's existing count script uses (0.4 seconds a request, under NCBI's three a second):
  about 2 hours for v0.4's cells and about 8 hours for the larger figure, to be run at night or at a weekend under
  NCBI's rule for series of more than 100 requests.
- Europe PMC at the 1-second pause `experiments/fetch_record_identifier_crosswalk.py` uses: about 10 hours and about
  38 hours. If the REST path's robots crawl-delay of 10 is held to per request, it is about 100 hours and about 380
  hours; in that case the full-text count could be taken only for cells whose PubMed count is zero, which is where
  it matters.
- The code is not written. The pieces exist: `esearch` counting in
  `experiments/label_review/effect_site_keyword_counts.py`, the Europe PMC REST client in
  `experiments/fetch_record_identifier_crosswalk.py`.
- It is a job: the code is committed before it starts (CLAUDE.md, "Jobs"), and the saved responses are provenance.

### 8.5 The bins: will an exhaustive count still tie at zero?

I did not run any query to find out, on purpose: a pilot drawn across all perturbations before the draw is the order
decision 9.134 says to avoid, and the rule above does not need one. What I expect, as a guess and not a
measurement: for drugs, few zeros (on the text-mined v0.4 table 207 of 847 drug label pairs were already zero, 24
per cent, and name searches find more), so tertiles for drugs; for genes, still well over a third at zero on titles
and abstracts, since most of the 1,513 genes are little studied and most constructs are specific, so the
none/few/many fallback for genes. The draft therefore fixes the rule and lets the counts choose, per type.

One weakness of the fallback: under an exhaustive search the non-zero counts will run much higher than the
text-mined ones, so "3 or more" may hold nearly every non-zero cell. An alternative fallback that adapts is: zero as
its own stratum, and the non-zero cells split at their median. I kept the cut at 3 as asked; the alternative is for
the owner to choose if they prefer it.

### 8.6 (e) is confirmed: the text

Replace (e) of section 7.2 with:

> **e. The equifinality indices are descriptive only** (the owner, 23 November 2026: "e yes. Make them descriptive
> only"). The independence index, the convergence index and the sufficiency test by module ablation of
> `docs/experiment_design.md` section 6.5 are reported in their own section labelled descriptive, beside the nosology
> readout of item 26 and under the same bound: they enter neither H1 nor H2 nor P1 and take no part in the test
> sequence. The expectations section 6.5 states per symptom are kept as stated in advance and are compared with what
> is found; neither outcome is a test at a level.

The last sentence (the expectations kept and compared) is still mine; the owner's words cover "descriptive only".

### 8.7 `[R 9]` drafted: separate reporting by establishment date

Replace (d) of section 7.2 with the text below. Every default in it is the session's proposal, marked *(proposal)*,
for the owner to confirm; what the owner has said is the first sentence's quote.

> **d. Separate reporting by when a pair was established: a descriptive reading** (the owner, 23 November 2026:
> "I actually disagree that when it was established is irrelevant because that is highly correlated to the type and
> amount of research available for the pair", and on how it should enter: "I was just thinking separate reporting.
> Thin evidence but cheap to do"). Decision 9.131 had recorded the owner on drug-relief hypotheses: "when the
> drug-indication pair was established is irrelevant"; this reverses it.
>
> **It is not a time split.** *(proposal)* The model is the registered model, trained on the pairs of every era.
> The reading shows whether the model-minus-baseline difference on the held-out set sits mainly in pairs established
> early. It cannot show that the model would have predicted a pair before it was established: it has seen pairs of
> the same era in training, and the graph it reads is today's ((c) and (h)). `docs/experiment_design.md` A5 calls a
> time split one of the "mandatory parts of the primary analysis"; this registration carries none, and this reading
> is not one.
>
> **The date of a gene pair** *(proposal)* is the one the registered `time_split` rule of `configs/evaluation.yaml`
> gives (`publication_of_cited_reference_else_biocuration`): the publication date of the reference the annotation
> cites and, where it cites only the disease entry, the date of biocuration. A biocuration date is when the pair was
> written into the ontology, not when it was established, and none precedes 2009; it is an upper bound and is
> reported as one. The pairs dated by publication are also reported on their own.
>
> **A drug pair has no date** in the evidence table. *(proposal)* Two proxies are reported, each named as a proxy.
> The first dates the drug and not the pair: the year of the drug's first approval, read from ChEMBL's
> `first_approval` and checked against a second source, the earliest approval date of the drug in the FDA's
> Drugs@FDA records, or for a drug the FDA has not approved the marketing authorisation date of another agency
> (`configs/ema_assessment_reports.csv` holds the EMA's for the drugs it lists); both values are kept and a
> disagreement is recorded beside the drug. The second dates the pair, coarsely: whether the event is on the drug's
> 2015 labels in SIDER 4.1 or only on later labels, as `docs/experiment_design.md` section 6.1 defines the later
> slice. Neither is in the repository for the perturbation set at the time of this amendment `[P 24]`.
>
> **The eras, fixed here, and more than one cut.** *(proposal)* Genes and drugs are read apart, because their dates
> mean different things. For genes: dated to 2009 or earlier, 2010 to 2015, after 2015. For drugs, by approval
> year: before 2000, 2000 to 2015, after 2015. The cut at the end of 2015 is the one `configs/evaluation.yaml` has
> held since October 2026 and is common to both. The gene cut at 2009 is the year the ontology's first bulk
> curation is dated to, so "2009 or earlier" means known by the time the ontology was first filled; a cut at 2000,
> as for drugs, would leave almost no gene pair before it (11 of 1,180 dated gene rows on release v0.4). Each type
> is also reported at each of its two cuts as a two-way reading (through the cut, after the cut), because a reading
> by era depends on where the cut falls. The cuts are not moved after the draw.
>
> **An undated pair is a stratum of its own and is never dropped.** On release v0.4, 1,854 of 3,034 gene rows were
> undated, so the undated stratum is the largest and is read as "date unknown", not as early or late.
>
> **Only positives have a date.** An unlabelled cell was never established, so it has no era. Each era's positives
> are scored against the same unlabelled cells of the held-out set, for model and baselines alike; the reading is
> the model-minus-best-baseline difference for that era's positives, and AUPRC values are not compared between
> eras, since they move with the number of positives alone. `minimum_positives_to_score` applies to an era's
> positives per symptom. Intervals are the registered paired bootstrap over leakage groups, at 95 per cent.
>
> **It is reported beside (g) and not crossed with it.** A pair's date and the research on it are correlated (on the
> released literature table, a pair's first-report year against its distinct PubMed ids: Spearman -0.62, release
> v0.4, measured 23 November 2026), so the two readings overlap and are not two independent lines of evidence. Each
> is reported on its own. They are not crossed, because the cells would be too thin to read.
>
> **It is descriptive and spends no alpha.** It enters neither H1 nor H2 nor P1, is reported in the section labelled
> descriptive beside (e), (g) and item 26, and no interval of it is compared with a level. The owner's own measure
> of it stands in the registration: "Thin evidence but cheap to do". A difference confined to the early eras would
> be what reproduction of long-established pairs looks like, and also what small late strata look like; a
> difference present in the late eras would say the advantage is not confined to long-established pairs, and would
> not say the model predicts ahead of the field.
>
> **Still open, `[R 9]`:** whether a time split proper (training cut at a date, with a graph cut at the same date) is
> registered as a later experiment. This item registers none.
>
> **Registered rules.** No rule of `configs/registered_rules.json` is added or changed; no `Amends:` trailer.

Consequences elsewhere in the draft: in "What this item changes ...", "adds one descriptive reading, (g)" becomes
"adds two descriptive readings, (d) and (g)", and "It leaves open `[R 9]`" stays, now meaning only the time split
proper. In (h), nothing changes.

For row 9.131 (section 7.3, replacement 1): its closing "How it enters is the owner's and is not ruled; ..." should
then read: 'On how it enters, the owner: "I was just thinking separate reporting. Thin evidence but cheap to do"; so
it enters as a descriptive reading reported apart, and no time split is registered.' with the status column's "how
the date a pair was established enters the test" removed from the open list. That adds about 60 characters net; the
row stays near 9,600, under the ceiling. I have not re-run the length check on this variant, since its final wording
depends on what the owner confirms.

### 8.8 What the owner still has to confirm

1. **That "exhaustively searched" means a structured query per cell in two databases, with a read sample**, and not
   a reading of every cell's papers (8.2).
2. **The stratum-setting count:** PubMed on titles, abstracts and MeSH; full text recorded but not used for bins.
3. **Query rules:** approved symbol and name for genes with the ambiguous-symbol rule; INN and USAN names for drugs,
   no trade names; HPO names and MedDRA terms plus symptom-level MeSH for constructs, diagnosis-level descriptors
   left out; a fixed last publication date.
4. **The bin rule:** tertiles within a type when at most a third of its cells are zero, otherwise none / 1 to 2 /
   3 or more; or the alternative fallback of 8.5.
5. **Genes and drugs apart as the main reading**, pooled beside it.
6. **The read sample** drawn from development perturbations only, after the draw.
7. **For the date reading, each proposal in 8.7:** that it is not a time split; the gene date rule and its
   upper-bound caveat; the two drug proxies and their sources; the eras (genes 2009 and 2015, drugs 2000 and
   2015); undated as its own stratum; positives against common unlabelled cells; not crossed with (g).
8. **Whether `[R 9]` should stay** as "a time split proper, later", or be struck.
9. **Still open from before:** the claim wording of 7.2's heading and (a); (c) and (h); the last sentence of (e);
   the wording of the 9.131 additions.

### 8.9 What could not be checked

- **Whether the exhaustive counts tie at zero**: not run, deliberately (8.5).
- **Europe PMC's field syntax** for title, abstract and full-text scope: not read today; left as `[P 22]`.
- **What ChEMBL's `first_approval` covers** (which agencies, and whether it is the earliest anywhere): I confirmed
  the field exists and returns a year for one drug; I did not read ChEMBL's definition of it, and did not query
  Drugs@FDA. How many of the study's drugs have a value in either is unknown.
- **The current cell count**: about 68,700 is a product of two figures from the registration, not a table count;
  `data/processed` is empty.
- **How many gene symbols the ambiguity rule would catch**: not counted.
- **Whether the HPO biocuration date is exposed for the fine constructs' pairs on v5** as it is on v0.4.
- **NCBI's and Europe PMC's limits** are quoted from the repository's own record of 9 November 2026, not re-read
  today.

---

## 9. Final text for commit

Consolidates sections 1, 2, 6, 7 and 8 after the owner's answers of 23 November 2026. Earlier sections are the
record. Nothing here has been applied. Marks used in the text: `[OWNER: ...]` is a gap or a choice only the owner
fills, to be resolved before the commit; *(unconfirmed)* is a choice of the session's that the owner has not
overturned and has not confirmed, which stays in the text only if the owner accepts it. Both marks are removed from
the committed text. `[P n]` and `[R n]` are the registration's own placeholders and stay.

The owner's answers this section applies:
- On 9.131: "Not claimed for now. Will need separate experiment with different lockbox draw, etc and will only
  validate the method not the model."
- "1 I meant a fable pass instructed to be exhaustive"
- "2 sure that's fine" (PubMed for every cell; Europe PMC full text only where PubMed returns zero)
- "3 median split on nonzero cells makes sense"
- "4 just state as a limit of genes I guess. Not worth the curation effort"
- "5 just say not claimed": **not applied**; the passages it may cover are given in variants A and B.

### 9.1 Item 38, ready to insert

Goes after item 37's closing paragraph (ending "Decision 9.132 holds that list in one place.") and before the file's
last paragraph ("To fill in: ..."). Lines 7 to 12 of the file are not edited.

> Amendment, 23 November 2026 (second), written before any lockbox run and before the held-out set has been drawn
> (decision 1.1 is open).
>
> **38. The primary claim is held-out prediction: the registered model predicts the labelled symptom associations of
> perturbations held out by leakage group better than the registered baselines, given current curated physiology.
> Hypothesis mining and causation are not claimed. The equifinality indices are descriptive only** `[OWNER: heading
> quote, variant A or B below]`. Decision 9.131 recorded on 13 November 2026 that the exam claims hypothesis mining,
> by the recovery of untrained true causal hypotheses. That ruling never reached this document, and on 23 November
> 2026 the owner set it aside for the current experiment: "I like that framing but I think it requires a much higher
> burden of proof than current data can show"; asked whether the current experiment can show hypothesis mining or
> the recovery of held-out causal links, "I don't think the current experiment can truly show it", meaning "both";
> and of the ruling itself, "Not claimed for now. Will need separate experiment with different lockbox draw, etc and
> will only validate the method not the model." Until today this document's opening still named the equifinality
> indices as the primary hypothesis.
>
> **a. The claim.** For perturbations held out of training whole (genes by the registered disease-cluster grouping,
> drugs by item 25's target rule), the registered model ranks the labelled perturbation-symptom pairs above the
> unlabelled ones, within each symptom (macro) and pooled (micro), better than the best of the six registered
> baselines. "Given current curated physiology" is part of the claim: the model reads a graph built from today's
> curated resources, (c). The claim is about labels. A label is a recorded association between a perturbation and a
> symptom: a symptom annotated to a disease a gene is recorded as causing, or an adverse event on a drug's label.
> **`induces` is the name of the relation those labels are filed under. It is not an assertion that the perturbation
> causes the symptom**, and nothing in this registration tests that it does. Nor is the claim that the model finds
> links before they are known: every held-out label was already recorded when the model was built.
>
> **b. The test is the confirmatory test already registered, unchanged.** H1 as it stands is the test of the claim:
> the macro, micro and both within-strata readings of the tested model minus the best registered baseline of each
> reading, above zero on the held-out set, decided by the paired interval with no magnitude floor at the registered
> level (`configs/registered_rules.json`; items 18, 25, 33 and 34). The baselines are the six
> `experiments/score_confirmatory.py` holds: popularity, degree_popularity, the two per-type baselines of item 32a,
> the random walk with restart and TransE. H2, read after H1 as item 18 registers, says whether the content of the
> graph carries the prediction, and not its degree sequence alone: the model on the real graph against the same
> model on a graph rewired within each relation. P1 follows as registered. This item adds no reading to the tested
> family, removes none, and changes no model, split, threshold or level.
>
> **c. What "held out" covers, and what it does not.** It covers the labels: no label of a held-out perturbation
> enters training, and the leakage groups keep the same pair from arriving through a second label source or a drug
> sharing a target. It does not cover the graph. The graph is built from curated resources and this project's quoted
> rows over every perturbation, before the held-out set is drawn; no edge carries a date, and nothing restricts the
> graph to what was known before a pair was recorded. So a held-out pair can be predicted because the edges encode
> the research that established it. H2 says whether the graph's content carries the prediction; it does not say
> whether that content is independent of the pair.
>
> **d. Separate reporting by when a pair was established: a descriptive reading** (the owner, 23 November 2026: "I
> actually disagree that when it was established is irrelevant because that is highly correlated to the type and
> amount of research available for the pair", and on how it should enter: "I was just thinking separate reporting.
> Thin evidence but cheap to do"). Decision 9.131 had recorded the owner on drug-relief hypotheses: "when the
> drug-indication pair was established is irrelevant"; this reverses it.
>
> *It is not a time split.* The model is the registered model, trained on the pairs of every era. The reading shows
> whether the model-minus-baseline difference on the held-out set sits mainly in pairs established early. It cannot
> show that the model would have predicted a pair before it was established: the model has seen pairs of the same
> era in training, and the graph it reads is today's, (c). `docs/experiment_design.md` A5 calls a time split one of
> the "mandatory parts of the primary analysis"; this registration carries none, and this reading is not one.
>
> *Genes, and their limit.* A gene pair's date is the one the `time_split` rule of `configs/evaluation.yaml` gives
> (`publication_of_cited_reference_else_biocuration`): the publication date of the reference the annotation cites
> and, where it cites only the disease entry, the date of biocuration. **This is a limit of the gene side, stated
> and not repaired** (the owner, 23 November 2026: "just state as a limit of genes I guess. Not worth the curation
> effort"). Most dated gene pairs carry a biocuration date, which is when the pair was written into the ontology and
> not when it was established, and none precedes 2009; on release v0.4, 928 of the 1,180 dated gene rows were dated
> that way and 1,854 of 3,034 gene rows had no date at all. So the gene eras say little about when a pair was
> established, and no establishment dates are curated for them. The eras are: dated to 2009 or earlier, 2010 to
> 2015, after 2015 *(unconfirmed: the cuts)*; the pairs dated by publication are also reported on their own.
>
> *Drugs.* A drug pair has no date in the evidence table. `[OWNER: choose one. (i) No drug stratum by date: the
> reading is for genes only, and the registration says the drug side has no date. (ii) One proxy that needs no
> curation: whether the event is on the drug's 2015 labels in SIDER 4.1 or only on later labels, as
> docs/experiment_design.md section 6.1 defines the later slice; it dates the pair coarsely, in two bins. (iii) That
> proxy and a second one that dates the drug and not the pair: the year of the drug's first approval, read from
> ChEMBL's first_approval and checked against a second source (the FDA's Drugs@FDA records, or another agency's
> authorisation date for a drug the FDA has not approved), with eras before 2000, 2000 to 2015 and after 2015; this
> one needs sourcing for every drug, [P 24].]` Whichever is chosen is stated in the report as a proxy.
>
> *How it is scored.* Genes and drugs are read apart. Each type is also reported two-way at each of its cuts
> (through the cut, after it), because a reading by era depends on where the cut falls *(unconfirmed)*; the cut at
> the end of 2015 is the one `configs/evaluation.yaml` has held since October 2026. The cuts are not moved after the
> draw. An undated pair is a stratum of its own and is never dropped. Only positives have a date: an unlabelled cell
> was never established, so each era's positives are scored against the same unlabelled cells of the held-out set,
> for the model and the baselines alike; the reading is the model-minus-best-baseline difference for that era's
> positives, and AUPRC values are not compared between eras, since they move with the number of positives alone
> *(unconfirmed)*. `minimum_positives_to_score` applies to an era's positives per symptom. Intervals are the
> registered paired bootstrap over leakage groups, at 95 per cent.
>
> *It is reported beside (g) and not crossed with it.* A pair's date and the research on it are correlated (on the
> released literature table, a pair's first-report year against its distinct PubMed ids: Spearman -0.62, release
> v0.4, measured 23 November 2026), so the two readings overlap and are not two independent lines of evidence. They
> are not crossed, because the cells would be too thin to read.
>
> *It is descriptive and spends no alpha.* It enters neither H1 nor H2 nor P1, is reported in the section labelled
> descriptive beside (e), (g) and item 26, and no interval of it is compared with a level. A difference confined to
> the early eras would be what reproduction of long-established pairs looks like, and also what small late strata
> look like; a difference present in the late eras would say the advantage is not confined to long-established
> pairs, and would not say the model predicts ahead of the field.
>
> *Still open, `[R 9]`:* whether a time split proper (training cut at a date, with a graph cut at the same date) is
> registered later. This item registers none.
>
> **e. The equifinality indices are descriptive only** (the owner, 23 November 2026: "e yes. Make them descriptive
> only"). The independence index, the convergence index and the sufficiency test by module ablation of
> `docs/experiment_design.md` section 6.5 are reported in their own section labelled descriptive, beside the nosology
> readout of item 26 and under the same bound: they enter neither H1 nor H2 nor P1 and take no part in the test
> sequence. The expectations section 6.5 states per symptom are kept as stated in advance and are compared with what
> is found; neither outcome is a test at a level *(unconfirmed: this last sentence)*.
>
> **f. Relief is not trained and nothing is claimed for it.** The `relieves` relation is not trained by the
> registered model, and no route to predicting what a drug relieves is built or validated (decision 9.131). Nothing
> about it is registered here.
>
> **g. A descriptive reading by the research available on the pair: every cell is searched first** (the owner, 23
> November 2026, asked "Do you want the per-pair research stratum registered as a descriptive reading?": "2 yes";
> on its measure: "research stratum: each cell has to first be exhaustively searched for first, which should help
> alleviate the drug vs gene split though it won't fix it"; and on what that search is: "I meant a fable pass
> instructed to be exhaustive"). It answers the owner's objection that when a pair was established "is highly
> correlated to the type and amount of research available for the pair", for the amount.
>
> *Who searches, and what.* A research pass on Fable, instructed to be exhaustive, searches every cell of the scored
> table: every perturbation of the evidence table against every scored symptom construct, labelled or not, held out
> or not. Under decision 9.134 a count for a held-out cell may be collected; no count, for any cell, enters
> training, a constraint, a loss, a prior or the label selection. The counts are read by this reading alone. The
> search draws no sample, so it does not wait on the draw of decision 1.1; it is finished, and its output hashed and
> committed, before the draw, so that neither the counts nor the strata can follow the held-out set or any score.
>
> *Where* (the owner, 23 November 2026: "sure that's fine"). PubMed for every cell, by the E-utilities `esearch`
> count over titles, abstracts and MeSH headings. Europe PMC, by its REST search on `www.ebi.ac.uk`, over full text,
> for every cell where PubMed returns zero. Europe PMC's abstracts of PubMed records are PubMed's own, so what it
> adds is full text and records from outside PubMed, and that is what it is asked for. Both answers are kept, each in
> its own column, with the text-mined count of the released literature table
> (`data/releases/v0.4/literature/literature_reports.parquet`, distinct `pmid` per cell, as
> `experiments/rekey_literature_to_fine.py` re-keys it) beside them; none overwrites another.
>
> *The count a stratum uses.* The PubMed count. A cell is **none** when PubMed and Europe PMC full text both return
> zero. A cell where PubMed returns zero and the full text does not is placed in the lowest non-zero stratum of its
> type and listed as such, since a full-text count is on a different scale and is not compared with a PubMed count
> *(unconfirmed: this placement)*.
>
> *How a query is built, per cell (unconfirmed, each rule).* The perturbation's names AND the construct's terms,
> with a fixed last publication date `[P 20]` so a count can be reproduced. A gene: its HGNC approved symbol and
> approved name, from the HGNC set `scripts/fetch_raw_sources.sh` pins, in title and abstract; a symbol that is also
> a common word, or is one or two characters long, is searched by its approved name alone, on a list written by
> rule before the run and not edited after counts are seen `[P 21]`. A drug: its name in the evidence table and the
> international nonproprietary and United States adopted names ChEMBL lists for it, with the corrections of
> `configs/sider_drug_name_corrections.csv`; trade names and research codes are not searched. A construct: the
> `hpo_names` and `meddra_preferred_terms` of its row in `docs/symptom_crosswalk_fine.csv`
> (`docs/symptom_crosswalk.csv` where a coarse construct is scored), each as a phrase in title and abstract, or its
> `mesh_descriptors` as MeSH headings where the row has any; a descriptor the row marks `diagnosis` is left out. The
> Europe PMC query is the same terms in its syntax `[P 22]`. The query string of every cell is written to the output
> with its counts, the time of each request and the first identifiers returned, so that any count can be checked by
> reading. A construct with no searchable term is left out of this reading and named.
>
> *Being exhaustive.* The pass follows the project's rule that a failed source is not a finished search: a request
> that fails or is refused is repeated and, if it still fails, the cell is recorded as not searched with the reason,
> never as zero. The pass reports the cells it could not search, and the reading is not run while any remain
> unexplained.
>
> *What a count means.* It says a record names the perturbation and a term of the construct together. It does not
> say the record studied the pair. A fixed number of cells per stratum and per type `[P 23]`, drawn by a seeded rule
> from development perturbations only after the held-out set is fixed (decision 9.134), have their first records
> read, and the share that concern the pair is reported beside the reading; the strata are not changed by it
> *(unconfirmed: the read sample)*.
>
> *The strata* (the owner, 23 November 2026: "median split on nonzero cells makes sense"). Fixed here as a rule on
> the counts, which no outcome enters. Genes and drugs are binned apart, each over its own cells. Within a type: if
> no more than a third of its cells are **none**, three equal-count strata (tertiles), ties kept together in the
> lower stratum; otherwise **none**, and the remaining cells split at their median count into **fewer** (at or below
> it) and **more** (above it). Which form applied to each type, and the boundaries it gave, are written with the
> hashed counts before the draw. The two-stratum form, none against any, is reported beside it always. Every cell is
> binned by its own count, positive or unlabelled, so that a stratum holds its own positives and its own unlabelled
> cells and an AUPRC inside it is an AUPRC.
>
> *The scoring.* The reading for genes and for drugs apart is the main one; the pooled reading is given beside it.
> Inside each stratum of each type: the registered macro and micro AUPRC of the tested model and of every
> registered baseline on the held-out set, over the same seeds; the seed mean of the model minus the best baseline,
> the best baseline of a stratum being the one with the highest seed-mean score in that stratum, chosen without
> reference to any model *(unconfirmed: per-stratum best baseline)*; `minimum_positives_to_score` applied within the
> stratum; the symptoms that entered, listed, because the strata will not share one list; the 95 per cent interval
> of the registered paired bootstrap over leakage groups; and the number of positives and of cells.
>
> *What the search does and does not settle.* A cell of the released literature table with no co-mention was not
> thereby unresearched: a gene pair curated from a disease synopsis has a source the text mining did not link.
> Searching every cell by name and term reaches such papers where their abstracts or full text name both. It
> narrows the difference between genes and drugs and, in the owner's words, "won't fix it": drugs are named in far
> more records than most genes, a label reports an adverse event whether or not a paper studies it, and a count
> measures naming and not study. That is why genes and drugs are read apart.
>
> *It is descriptive.* It is reported in the section labelled descriptive, beside (d), (e) and item 26. It enters
> neither H1 nor H2 nor P1, spends no alpha, and no interval of it is compared with a level.
>
> *What each outcome would and would not show, stated before any is seen (unconfirmed).* If the difference is above
> zero in the **none** stratum, its interval excluding zero, the model's advantage over the baselines is not
> confined to pairs the searched literature names together; that is evidence against "it reproduces well-studied
> links only", in the sense this count measures. It does not show that those pairs were unstudied, that the graph's
> edges were free of the research behind them, or that the model would have found a pair before it was recorded. If
> the difference is above zero in the highest stratum and its interval covers zero in **none**, that is what
> reproduction of well-studied links would look like, and also what a real advantage looks like in a stratum with
> too few positives to resolve it; the number of positives and the interval's width are reported so a reader can
> judge. A trend across strata is a description: the strata differ in their share of positives, so AUPRC values are
> not compared between strata, only the model-minus-baseline difference inside each. Neither outcome is a test at a
> level, and neither confirms nor withdraws H1.
>
> **h.** `[OWNER: variant A or B below]`
>
> **What this item supersedes in the opening of this file, which is kept as the record.** The line "Primary
> hypothesis: see experiment_design.md section 6.5 (equifinality independence and convergence indices; sufficiency
> test by module ablation)" is superseded by (a), (b) and (e). The "Primary endpoint" lines beneath it were already
> superseded and are named here so that the opening is read whole: the "pathway-wise split" by the confirmatory
> specification of 8 October 2026, under which it "becomes a secondary reading on the development set", and then by
> item 25; the "relational GNN with sigmoid head" as a comparator by the same specification, the sigmoid head being
> dropped afterwards and the tested family being one model since items 34b and 34c; "minimum difference 0.05" by the
> passage headed "Superseded on the decision rule"; and "five seeds by five folds" by the single held-out set scored
> once over seeds 0 to 4.
>
> **What this item changes in the registration, and what it does not.** It states the claim the registered test
> tests and what is not claimed, makes the equifinality indices descriptive only, and adds two descriptive readings,
> (d) and (g). It changes no registered rule: `configs/registered_rules.json` holds the same twelve rules, so the
> commit that registers this item carries no `Amends:` trailer. It is outcome-blind: no held-out set has been drawn,
> decision 1.1 being open, so no confirmatory result existed to see. It leaves open `[R 9]`, the values `[P 20]` to
> `[P 23]` (and `[P 24]` if the drug approval year is chosen), and decision 5.2 (whether P1 is primary at all) as it
> was. The search of (g) is owed before the draw.

#### The heading's quote, two variants

- **A.** `(the owner, 23 November 2026: "[THE OWNER'S WORDS CONFIRMING THE CLAIM'S WORDING, TO BE PUT IN ONCE
  GIVEN]")` and nothing else. As it has been.
- **B.** `(on the claim's wording, the owner, 23 November 2026: "[THE OWNER'S WORDS CONFIRMING THE CLAIM'S WORDING,
  TO BE PUT IN ONCE GIVEN]"; on hypothesis mining and causation: "just say not claimed")`. The gap stays in B as
  well: "just say not claimed" confirms what is not claimed, not the words of what is.

#### Paragraph (h), two variants

**Variant A (as section 7.2, with the owner's sentence on the separate experiment added):**

> **h. What is not claimed, and what each stronger claim would need. Neither is registered; both are future work.**
> Of hypothesis mining the owner said, 23 November 2026: "Not claimed for now. Will need separate experiment with
> different lockbox draw, etc and will only validate the method not the model."
>
> *To become hypothesis mining* (the model proposes links that are later established), the test would need what
> this design does not have. First, a split in time: training on the pairs recorded up to a cutoff and scoring those
> recorded after it, which `docs/experiment_design.md` A5 names and section 6.1 describes, built for the gene side
> only and carried by no part of this registration. Second, a graph restricted to what was known at the cutoff,
> because a model trained on labels to the cutoff that reads edges curated afterwards has been told what was found
> later. No edge carries a date. PubMed ids exist per edge for the OmniPath, CollecTRI and project-curated edges
> (`mechanistic_pathway_learning/graph/edge_evidence.py`), from which a year could be derived; Human-GEM's and
> Reactome's edges have none. Drug labels carry no date in the evidence table. Third, as the owner says, a held-out
> draw of its own; and what it would validate is the method, a model fitted on the earlier data, and not the
> registered model.
>
> *To become causal* (the perturbation causes the symptom, through the modelled route), the labels would have to
> support a causal reading and the test would have to bear on the route. The two label sources differ here. A gene
> label rests on a typed attribution: a pair is a label only when at least one gene-disease association behind it
> is disease-causing, and pairs resting on susceptibility, candidate, modifier, biomarker, polygenic or fusion
> associations alone are set aside as grade C (`docs/experiment_design.md` section 4.3: "Grade A requires at least
> one disease-causing association"). That makes the gene the cause of the disease; the symptom is then a feature
> recorded for the disease, at a frequency, and whether the gene's loss produces it through the brain routes the
> graph holds is not established by the annotation. A drug label is weaker: an adverse event is reported in a
> treated population, and `docs/experiment_design.md` A4 says of such events that they "are confounded by indication
> ... and follow reporting conventions". Decision 9.124 measured it on the dry run of decision 9.121: of the 106
> rows read where a drug both treats a construct and is labelled as inducing it, most were the treated disease in
> the trial or post-marketing population and not an effect of the drug. A causal claim would need, at the least,
> labels restricted to those with a causal design behind them (for drugs, events above placebo in controlled arms,
> which item 3 reads only as the power behind an evidenced negative), and an intervention on the route itself: a
> prediction of what changes when a named module or edge is removed, checked against data the model did not see. The
> sufficiency test of design section 6.5 removes a module inside the model and reads the model's own output, so it
> describes the model and tests no cause.

**Variant B ("just say not claimed"):**

> **h. Not claimed.** Hypothesis mining is not claimed (the owner, 23 November 2026: "Not claimed for now. Will need
> separate experiment with different lockbox draw, etc and will only validate the method not the model."). Causation
> is not claimed. Neither is registered here.

Under B, three cross-references change: (c) and (d) cite "(c)" only where they now cite "(c) and (h)" (the text
above already cites (c) alone); and section 7.4's follow-up note for `docs/experiment_design.md` line 35 should not
point to (h) for what a time split would cost. Nothing else depends on the choice.

### 9.2 What changed from sections 6 to 8, in one place

| point | before | now, and on whose word |
|---|---|---|
| 9.131's ruling | "reversed" | "not claimed for now", with the separate-experiment sentence (the owner) |
| (a) | "ranks the symptoms their labels record above the symptoms they do not" | "ranks the labelled perturbation-symptom pairs above the unlabelled ones, within each symptom (macro) and pooled (micro)" (the session's correction) |
| who searches | a script's query counts, with a read sample | a Fable pass instructed to be exhaustive (the owner); the script is its tool |
| databases | PubMed, Europe PMC abstracts, Europe PMC full text for every cell | PubMed for every cell; Europe PMC full text where PubMed is zero (the owner) |
| fallback bins | none / 1 to 2 / 3 or more | none, then a median split of the non-zero cells (the owner) |
| gene dates | upper-bound caveat | a stated limit of the gene side; no curation (the owner) |
| drug dates | two proxies proposed | a three-way choice for the owner |
| (e) | session's reading | confirmed, "descriptive only" (the owner) |
| (h) | one text | two variants, pending the owner |

Dropped with the Europe PMC abstract count: the sensitivity reading "under the Europe PMC title-and-abstract
count". The text-mined count stays beside the others at no cost, but no sensitivity reading on it is registered.

### 9.3 Decision 9.131: the final dated addition

Three replacements in row 9.131 (line 251 of `docs/open_decisions.md`). Replacement 1 already carries the owner's
"separate reporting" answer. The session's proposed claim is not in the row.

**Replacement 1** (724 characters added). Anchor:

```
and when a pair was established does not enter it (the owner: "when the drug-indication pair was established is irrelevant").
```

New text:

```
and when a pair was established does not enter it (the owner: "when the drug-indication pair was established is irrelevant"). **Reversed by the owner, 23 November 2026:** "I actually disagree that when it was established is irrelevant because that is highly correlated to the type and amount of research available for the pair". So the sentence before this addition no longer stands: when a pair was established bears on the test. On how it enters, the owner, the same day: "I was just thinking separate reporting. Thin evidence but cheap to do". So it enters as a descriptive reading reported apart, outside the tested family, and no time split is registered; `docs/experiment_design.md` A5 names a time split as one of the "mandatory parts of the primary analysis", and the registration's confirmatory specification of 8 October 2026 carried none.
```

**Replacement 2** (1141 characters added). Anchor:

```
what the exam claims for it is that its modules recover true hypotheses the model never trained on.
```

New text:

```
what the exam claims for it is that its modules recover true hypotheses the model never trained on. **Not claimed for now (the owner, 23 November 2026): the exam claims neither hypothesis mining nor the recovery of causal links.** On the hypothesis-mining framing: "I like that framing but I think it requires a much higher burden of proof than current data can show". Asked whether the registration should claim the recovery of held-out causal links, with hypothesis mining as its stated use: "1 I don't think the current experiment can truly show it 2 yes". Asked whether "it" meant hypothesis mining or the recovery of held-out causal links itself: "I meant both". Asked whether the ruling of 13 November 2026 is reversed or not claimed for now: "Not claimed for now. Will need separate experiment with different lockbox draw, etc and will only validate the method not the model." So the ruling of 13 November 2026 that "the qualifying exam claims hypothesis mining, by the recovery of untrained true causal hypotheses" is not claimed for now, and the sentence after this addition that "the registered confirmatory score already measures that recovery" does not stand for the current experiment: the owner holds that it can show neither.
```

**Replacement 3** (111 characters added). Anchor:

```
ruled 13 Nov: the objective and (a)-(d); the fallback's test (recovery of untrained true hypotheses); the qualifying exam claims that recovery for causal hypotheses, treatment hypotheses the extension; open: STAR\*D and CATIE access through a faculty lead recipient, the unestablished access terms |
```

New text:

```
ruled 13 Nov: the objective and (a)-(d); 23 Nov, the owner: hypothesis mining and the recovery of causal hypotheses are not claimed for now and need a separate experiment with its own held-out draw; the date a pair was established is not irrelevant and is reported apart, descriptively; open: that separate experiment; STAR\*D and CATIE access through a faculty lead recipient, the unestablished access terms |
```

Applied together at `64d0ded` the row is 9,920 characters (it was 7,944), its `**` markers pair (26 of them), and it is under the 19,000 ceiling. Each anchor occurs exactly once in the row. Checked by script; nothing was written to the repository.

Two things the session should check against what it holds. In replacement 2, the lead-in "Asked whether the ruling of
13 November 2026 is reversed or not claimed for now" is my description of the question the owner was answering; I
did not see the question, so correct it to the question as asked. And "2 yes" inside the second quote is kept as the
owner wrote it; the row does not say what question 2 was.

If item 38 is committed in the same turn, the row may end its first addition with a pointer ("amendment item 38 (d)
registers that reading"); add it only then, and re-run the length check.

### 9.4 The exhaustive search: what it needs before it can run

1. **The current cell table.** The cells are the perturbations of the current evidence table against the scored
   fine constructs. `data/processed` is empty after the container replacement, and the rebuild that would restore
   it has not been approved by the owner. So the search cannot start today: without the table there is no list of
   perturbations, names or cells. The release v0.4 table could be searched now, but its perturbation set and its 11
   coarse symptoms are not the registered ones, and a count taken on it would be a count on an earlier table.
2. **Its size.** About 68,700 cells (42 fine constructs by about 1,636 perturbations; my product of two figures
   from the registration, not a table count, and the v5 table holds more drugs than that figure). One PubMed request
   per cell is about 8 hours at the pace the project's count script already uses, to be run at night or a weekend
   under NCBI's rule; Europe PMC full text for the PubMed-zero cells is at most as many requests again, about 19
   hours at a 1-second pause if every cell were zero, and ten times that if the REST path's crawl-delay of 10 is
   held per request.
3. **How a pass can do it.** No pass can issue 68,700 searches by hand, and a stopped pass cannot be resumed. So the
   pass's first product is a script, committed before it runs (CLAUDE.md, "Jobs": commit code before starting a job
   that depends on it), that reads the cell table, builds each query by the rules of (g), saves every response with
   its time, and can restart from the last saved cell. The pass keeps its progress log from the first step
   (CLAUDE.md, "Research passes keep their work on disk"), fixes `[P 20]` to `[P 22]` in writing before the first
   request, reads the failures and the read sample itself, and writes the report. Being research, it runs on Fable
   throughout; the script's unattended fetching is engineering and may run as a job.
4. **When it must run, relative to the draw.** After the rebuild (it needs the table) and before the draw of
   decision 1.1 (so the counts and the strata they give are hashed and committed while no held-out set exists). The
   one part that comes after the draw is the read sample, which decision 9.134 has drawn from development
   perturbations only. If the owner wants the draw before the search can finish, the alternative that keeps the
   reading outcome-blind is to commit the script, the query rules and the bin rule before the draw and to run the
   search before the held-out set is scored; the strata would then follow the draw in time but could not follow any
   score. That alternative is weaker and is the owner's to allow.
5. **Before work that runs unattended, the owner is sent the list of sites** (CLAUDE.md, "Reading sources"):
   `eutils.ncbi.nlm.nih.gov` and `www.ebi.ac.uk` (the Europe PMC REST path), both already used by the project's
   scripts, and ChEMBL for drug synonyms if the pinned release lacks them in the container.
6. **Not yet verified, to be read by that pass before the first request:** Europe PMC's field syntax for full-text
   scope `[P 22]`; whether the robots crawl-delay applies per request; and that the HGNC set and ChEMBL synonyms are
   on disk after the rebuild.

### 9.5 Still the owner's to answer

1. **The claim's wording** in the heading and (a), including the macro and micro phrasing: the heading's gap.
2. **What "5 just say not claimed" covers:** variant A or B for the heading quote and for (h).
3. **The drug dates in (d):** no drug stratum; SIDER 2015 against later labels only; or that and the approval year.
4. **Each *(unconfirmed)* mark:** the gene era cuts and the two-way readings; positives scored against common
   unlabelled cells in (d); the last sentence of (e); the placement of a PubMed-zero, full-text-positive cell; the
   query rules; the read sample; the per-stratum best baseline; the outcome paragraph of (g).
5. **(c)**, the statement that "held out" does not cover the graph: unchanged since section 7 and never confirmed
   in the owner's words.
6. **`[R 9]`:** kept for a time split proper, or struck now that the owner has said hypothesis mining needs a
   separate experiment.
7. **The rebuild**, on which the search of (g) and so the draw now wait (9.4).
8. **The lead-in wording of the 9.131 additions** (9.3), against the questions as actually asked.

### 9.6 Not checked for this section

- No query was run; no table of the current build was read (`data/processed` is empty).
- The suite, the generators and the study-sheet diagram test were not run, since nothing in the repository was
  changed. `tests/test_decision_log_integrity.py`'s two conditions (paired markers, the 19,000 ceiling) were checked
  by script on the row as it would stand.
- Whether `tests/test_documentation_process.py` or any test reads amendment item numbers or the placeholders
  `[P 20]` to `[P 24]` was not checked.
- Everything listed in sections 4, 6.4, 7.6 and 8.9 still stands.

---

## 10. The date rule, revised

Replacement text for parts of section 9.1's item 38 and for section 9.3's row addition, after the owner's answers of
23 November 2026. Section 9 is kept as the record; where this section gives a paragraph, it replaces the paragraph
of the same name in 9.1, and everything in 9.1 not named here stands. Marks as in section 9: `[OWNER: ...]`,
*(unconfirmed)*, `[P n]`.

The owner's words this section applies:
- The question that led to the rule: "Why not go by earlier if fda and first paper publish date?" The session
  answered that the approval half breaks (an approval dates only the events on the original label; papers on a
  drug's adverse effects nearly all postdate approval, so the minimum would almost always be the approval year),
  and proposed the first-paper date alone, with approval as a sensitivity reading. The owner: "yes send it to fable".
- "4 strike" (`[R 9]`), "5 right" (paragraph (c)), "6 correct" (the search runs after the rebuild and before the draw
  of decision 1.1), "either way is fine" (paragraph (h); variant B is used).

### 10.1 What was read for this section

**PubMed's coverage of early literature** (NLM's own pages, read 23 November 2026 with
`experiments/read_public_page.py`, saved under the scratchpad's `saved_pages_date_rule/` with address, time and
SHA-256):
- "MEDLINE Overview", `www.nlm.nih.gov/medline/medline_overview.html`: "Time coverage: MEDLINE includes literature
  published from 1966 to present, and selected coverage of literature prior to that period."
- "OLDMEDLINE Data", `www.nlm.nih.gov/databases/databases_oldmedline.html`: "approximately 2,011,000 article
  citations from international biomedical journals ... from 1946 through 1965"; "Lack of Abstracts When searching
  OLDMEDLINE citations, it is important to remember that the absence of abstracts affects subject retrieval."; and
  "A hand search of the QCIM print indexes is necessary to ensure comprehensive review of medical periodical
  literature of the world from 1946 through 1956."
- Both are NLM, so this is one provider describing its own database, which is the authority for it; I looked for no
  second source. I did not find, on these two pages, a statement of when abstracts begin in MEDLINE proper, so the
  text below claims only what is quoted: records before 1966 are selective and have no abstracts, and nothing
  before 1946 is there.

**Drugs@FDA** (read the same way, same day):
- The data files exist. `www.fda.gov/drugs/drug-approvals-and-databases/drugsfda-data-files`: "The data file is
  updated each morning, Monday through Friday. Once you have downloaded the compressed file (drugsatfda.zip), you
  can unzip the file into 12 text tables."; "Data Last Updated: November 23rd, 2026". Its Submissions table has a
  `SubmissionStatusDate`.
- Licence, read in two places. That page states none itself. FDA's website policies
  (`www.fda.gov/about-fda/about-website/website-policies`): "Unless otherwise noted, the contents of the FDA website
  (www.fda.gov) — both text and graphics — are not copyrighted. They are in the public domain and may be
  republished, reprinted and otherwise used freely by anyone without the need to obtain permission from FDA." And
  openFDA, which serves the same records (`open.fda.gov/terms/`): "Unless otherwise noted, the content, data,
  documentation, code, and related materials on openFDA is public domain and made available with a Creative Commons
  CC0 1.0 Universal dedication."
- One openFDA record was read to see the date field (`api.fda.gov/drug/drugsfda.json?limit=1`): a submission of
  type "ORIG" with status "AP" carries `submission_status_date` "19880715". The openFDA page documenting that
  dataset is rendered by script and gave no text, so I did not read whether it carries a "not in the public
  domain" notice of its own; the general terms say such notices are marked where they apply.
- ChEMBL's licence is already in `docs/data_sources.md` (CC BY-SA 3.0, verified 14 October 2026).

**First-report years on the released literature table** (release v0.4, text-mined, measured 23 November 2026;
history, and a guide only, since the exhaustive search will reach earlier):
- Drug label pairs with a report (640): a third before 1983, half before 1990, two thirds before 1997; 24 before
  1966; 33 after 2015.
- Gene label pairs with a report (853): a third before 2009, half before 2014, two thirds before 2020; none before
  1966.

### 10.2 Item 38: replacement paragraphs

**Heading.** Unchanged from 9.1, with the claim-wording gap kept: `[OWNER: the owner's words confirming the claim's
wording]`. The heading's sentence "Hypothesis mining and causation are not claimed" stands on "Not claimed for now"
and needs no further quote.

**(c).** Unchanged from 9.1. It is confirmed (the owner, 23 November 2026: "5 right"). If the session wants the
confirmation in the text, the convention is a parenthesis after the bold title: `(confirmed by the owner, 23
November 2026: "right")`.

**(d), in full:**

> **d. Separate reporting by when a pair was first reported: a descriptive reading** (the owner, 23 November 2026:
> "I actually disagree that when it was established is irrelevant because that is highly correlated to the type and
> amount of research available for the pair"; on how it should enter: "I was just thinking separate reporting. Thin
> evidence but cheap to do"; and on what dates a pair: "Why not go by earlier if fda and first paper publish date?",
> of which the first-paper half is registered here and the approval half is a sensitivity reading, for the reason
> given below). Decision 9.131 had recorded the owner on drug-relief hypotheses: "when the drug-indication pair was
> established is irrelevant"; this reverses it.
>
> *It is not a time split.* The model is the registered model, trained on the pairs of every era. The reading shows
> whether the model-minus-baseline difference on the held-out set sits mainly in pairs reported early. It cannot
> show that the model would have predicted a pair before it was reported: the model has seen pairs of the same era
> in training, and the graph it reads is today's, (c). `docs/experiment_design.md` A5 calls a time split one of the
> "mandatory parts of the primary analysis"; this registration carries none, registers none for later, and this
> reading is not one.
>
> *A pair's date is the publication year of the earliest record the search of (g) returns for its cell*, for genes
> and drugs alike: the earliest PubMed record, and for a cell where PubMed returns nothing the earliest Europe PMC
> full-text record, marked as such *(unconfirmed: dating a PubMed-zero cell from full text)*. It is a by-product of
> the search of (g), found from the search's own results `[P 25]`, and needs no curation. A cell for which the search
> returns no record has no date. The dates are hashed and committed with the counts of (g), before the draw.
>
> *Its two weaknesses, stated.* First, the earliest record that names a perturbation and a symptom together is not
> necessarily a report that one is associated with the other: for a drug it is often a paper on the symptom as the
> drug's indication, or on the symptom in the treated disease, and for a gene it may be a record that names the
> symptom in passing. The date is therefore the earliest co-mention, and is at or before the first report, by an
> amount the read sample of (g) measures. Second, early literature is thinly indexed, so an early pair is dated too
> late: the National Library of Medicine states that "MEDLINE includes literature published from 1966 to present,
> and selected coverage of literature prior to that period", that its records for 1946 through 1965 lack abstracts
> and "the absence of abstracts affects subject retrieval", and it holds nothing earlier (both pages read 23
> November 2026). A search over titles and abstracts can match such a record by its title alone. This bears on the
> older drugs and hardly on the genes.
>
> *The registered gene date is reported beside it, not replaced.* The `time_split` rule of `configs/evaluation.yaml`
> (`publication_of_cited_reference_else_biocuration`) dates a gene pair by the publication the annotation cites and
> otherwise by the date of biocuration. Most dated gene pairs carry the biocuration date, which is when the pair was
> written into the ontology and not when it was reported, and none precedes 2009 (on release v0.4, 928 of the 1,180
> dated gene rows, with 1,854 of 3,034 gene rows undated). So that date mostly records the ontology's curation. The
> gene reading is given under both dates, and the first-record date is the one the eras below are cut on.
>
> *The drug's first approval year is a sensitivity reading, at the level of the drug.* An approval dates the events
> on the original label and not a pair, and papers on a drug's adverse effects mostly follow its approval, so the
> earlier of the two would nearly always be the approval year; it is therefore not combined with the first-record
> date. It is reported as a second, drug-level reading: the year from ChEMBL's `first_approval`, checked against the
> earliest approved original submission of the drug in the FDA's Drugs@FDA data files, and for a drug the FDA never
> approved the marketing authorisation date in `configs/ema_assessment_reports.csv`; both values are kept and a
> disagreement is recorded beside the drug `[P 24]`.
>
> *The eras (unconfirmed).* Genes and drugs are read apart, each on its own cuts, because their literatures are of
> different ages. Within a type the eras are the thirds of the first-record year over that type's dated labelled
> pairs in the whole table, ties kept in the earlier third; the two boundary years are written with the hashed dates
> before the draw and no outcome enters them. Each type is also reported two-way at the end of 2015, the cut
> `configs/evaluation.yaml` has held since October 2026, so that one cut is common to both types and to the
> registered gene date. The cuts are not moved after the draw.
>
> *A cell with no record is a stratum of its own and is never dropped.* These are the cells the search returned
> nothing for, so among positives the undated stratum is the **none** stratum of (g): the two readings share that
> stratum and differ only in how they divide the rest.
>
> *How it is scored.* Only a labelled pair is read by its date here: an unlabelled cell may have a first record too,
> but a date says when a pair was reported, and an unlabelled pair was not. Each era's positives are scored against
> the same unlabelled cells of the held-out set, for the model and the baselines alike; the reading is the
> model-minus-best-baseline difference for that era's positives, and AUPRC values are not compared between eras,
> since they move with the number of positives alone *(unconfirmed)*. `minimum_positives_to_score` applies to an
> era's positives per symptom. Intervals are the registered paired bootstrap over leakage groups, at 95 per cent.
>
> *It is reported beside (g) and not crossed with it.* A pair's first-record year and the number of records on it
> come from the same search and are correlated (on the released literature table: Spearman -0.62, release v0.4,
> measured 23 November 2026), so the two readings overlap and are not two independent lines of evidence. They are
> not crossed, because the cells would be too thin to read.
>
> *It is descriptive and spends no alpha.* It enters neither H1 nor H2 nor P1, is reported in the section labelled
> descriptive beside (e), (g) and item 26, and no interval of it is compared with a level. A difference confined to
> the early eras would be what reproduction of long-reported pairs looks like, and also what small late strata look
> like; a difference present in the late eras would say the advantage is not confined to long-reported pairs, and
> would not say the model predicts ahead of the field.

**(g), three paragraphs change; the rest of 9.1's (g) stands.**

Replace "*Who searches, and what.*", whose last sentence changes to carry the confirmed timing:

> *Who searches, and what.* A research pass on Fable, instructed to be exhaustive, searches every cell of the scored
> table: every perturbation of the evidence table against every scored symptom construct, labelled or not, held out
> or not. Under decision 9.134 a count or a date for a held-out cell may be collected; none, for any cell, enters
> training, a constraint, a loss, a prior or the label selection. They are read by this reading and by (d) alone.
> The search draws no sample. It runs after the evidence table is rebuilt and before the draw of decision 1.1, and
> its output is hashed and committed before the draw, so that neither the counts, the dates nor the strata can
> follow the held-out set or any score (the owner, 23 November 2026: "correct").

Add after "*How a query is built ...*":

> *The earliest record.* For every cell with a record, the search also keeps the publication year and the
> identifier of the earliest record returned, which is the date (d) reads. How the earliest record is found from the
> service is fixed and verified before the first request `[P 25]`.

Replace "*What a count means.*":

> *What a count and a date mean, checked by reading.* A count says a record names the perturbation and a term of the
> construct together; it does not say the record studied the pair, and the earliest such record is not necessarily
> a report of the association. So a fixed number of labelled cells per research stratum, per era and per type
> `[P 23]`, drawn by a seeded rule from development perturbations only after the held-out set is fixed (decision
> 9.134), are read by the pass. For each, the earliest record is read and put in one of three classes, defined
> here: **reports the association**, when the record states that the gene's variant or loss, or the drug, was
> observed with the symptom as its effect, in people or in an animal; **names both, otherwise**, when the symptom is
> the drug's indication, belongs to the treated or studied disease, is denied, or is mentioned in passing; **wrong
> entity**, when the name matched something that is not the perturbation or the term something that is not the
> construct. Where the earliest record is not of the first class, the later records are read in order of date, up
> to the fifth, until one is. Reported per stratum and per era: the share of cells in each class, and, where a later
> record was the first to report the association, by how many years the earliest record preceded it. The strata and
> the dates are not changed by what is read *(unconfirmed: the classes, and the limit of five)*.

**(h), variant B, as chosen** ("either way is fine"):

> **h. Not claimed.** Hypothesis mining is not claimed (the owner, 23 November 2026: "Not claimed for now. Will need
> separate experiment with different lockbox draw, etc and will only validate the method not the model."). Causation
> is not claimed. Neither is registered here.

**Closing paragraph, last two sentences**, replacing "It leaves open `[R 9]`, ... owed before the draw.":

> It leaves open the values `[P 20]` to `[P 25]`, and decision 5.2 (whether P1 is primary at all) as it was. No time
> split is registered or held open. The search of (g) is owed after the rebuild and before the draw.

**What is removed from 9.1 by this section:** the "limit of the gene side" sentence and its quote in (d); the
`[OWNER: choose one ...]` drug-date choice; the fixed eras (genes 2009 and 2015, drugs 2000 and 2015); every
mention of `[R 9]`; variant A of (h). `[R 9]` therefore does not appear in item 38 at all, and the preregistration's
`[R n]` series stays at `[R 1]` to `[R 8]`.

### 10.3 The eras: why section 9's cuts no longer fit, and the proposal

Section 9's cuts were made for the registered gene date (which cannot precede 2009) and for approval years. A
first-record year is a different quantity. On the text-mined v0.4 table two thirds of drug label pairs were first
reported before 1997 and only 33 of 640 after 2015, so cuts at 2000 and 2015 would put most drug pairs in one era
and almost none in the last; for genes a third fall before 2009 and nearly half after 2015. The exhaustive search
will move both earlier by an amount I cannot know.

So the proposal is a rule and not years: thirds of the first-record year within each type, computed over that
type's dated labelled pairs in the whole table before the draw, plus one fixed two-way cut at the end of 2015 common
to both. It is the same kind of rule the owner accepted for the research strata (boundaries set by the counts, no
outcome entering). As a guide to what it would give, on the v0.4 text-mined table the boundaries would be about
1983 and 1997 for drugs and about 2009 and 2020 for genes.

If the owner prefers fixed years, the nearest round ones on that guide are drugs before 1985, 1985 to 1999, 2000
and after; genes before 2010, 2010 to 2019, 2020 and after. They are a guess at where the exhaustive search will
land, which is the argument for the rule.

### 10.4 The approval-year sensitivity reading: sources, and what stays manual

- **ChEMBL `first_approval`.** One year per molecule. The pinned `data/raw/chembl_37` in this container holds no
  molecule table, so it is read from ChEMBL's web service or its release dump; licence CC BY-SA 3.0
  (`docs/data_sources.md`). I checked the field on one drug only (haloperidol, 1967) and did not read ChEMBL's
  definition of it, so which agencies it covers is unverified.
- **Drugs@FDA.** The earliest `SubmissionStatusDate` among a drug's approved original submissions, from
  `drugsatfda.zip` or the openFDA endpoint; public domain by the two statements quoted in 10.1.
- **EMA.** `configs/ema_assessment_reports.csv` holds a marketing authorisation date for the drugs it lists, which
  were collected for other items and are centrally authorised products only.
- **What stays manual:** matching each study drug to its Drugs@FDA applications by ingredient name (salts,
  combination products, which must not date the single ingredient); drugs whose United States approval predates the
  period the data files record exactly, which I did not check and which the pass must read from the files'
  documentation before trusting an early date; and drugs approved by neither the FDA nor the EMA centrally, such as
  older nationally authorised European drugs, for which the second source is another agency (CLAUDE.md, "A failed
  source is not a finished search"). Each curated year names its two sources, and one resting on a single source
  says so.
- It is drug-level sourcing for every drug with a label, so it is curation, and falls under the rule that manual
  curation takes more than one source. It can be left undone without affecting (d)'s main reading.

### 10.5 The cost this adds to the search

The earliest record needs more than a count. I did not verify how the E-utilities return the oldest record of a
large result set, so `[P 25]` is a real unknown and not a formality. Two candidate ways, both to be checked against
NCBI's documentation by the pass before the first request: ask for the result set sorted by publication date and
take its last record, which works only while the service lets a request reach that far into the set; or bisect on
publication-date ranges with count requests, which always works and costs about eight more requests for every cell
that has a record. On about 68,700 cells, if a third have a record, the second way adds roughly 180,000 requests,
about 20 hours at the pace the project's count script uses. Europe PMC is asked for an earliest full-text record
only for PubMed-zero cells that have a full-text hit.

### 10.6 Decision 9.131: the row addition, revised

Replaces section 9.3. Replacement 2 is unchanged from 9.3; replacements 1 and 3 now carry the date rule and the
striking of the open time split.

**Replacement 1** (1277 characters added). Anchor:

```
and when a pair was established does not enter it (the owner: "when the drug-indication pair was established is irrelevant").
```

New text:

```
and when a pair was established does not enter it (the owner: "when the drug-indication pair was established is irrelevant"). **Reversed by the owner, 23 November 2026:** "I actually disagree that when it was established is irrelevant because that is highly correlated to the type and amount of research available for the pair". So the sentence before this addition no longer stands: when a pair was established bears on the test. On how it enters, the owner, the same day: "I was just thinking separate reporting. Thin evidence but cheap to do". On what dates a pair, the owner asked "Why not go by earlier if fda and first paper publish date?"; the approval half was set aside on the reply that an approval dates only the events on the original label, and the owner sent the rest to be drafted ("yes send it to fable"): a pair's date is the publication year of the earliest record its literature search returns, for genes and drugs alike, with the drug's first approval year reported beside it as a sensitivity reading only. So the date enters as a descriptive reading reported apart, outside the tested family, and no time split is registered, now or as an open rule (the owner, of keeping one open: "strike"); `docs/experiment_design.md` A5 names a time split as one of the "mandatory parts of the primary analysis", and the registration's confirmatory specification of 8 October 2026 carried none.
```

**Replacement 2** (1141 characters added). Anchor:

```
what the exam claims for it is that its modules recover true hypotheses the model never trained on.
```

New text:

```
what the exam claims for it is that its modules recover true hypotheses the model never trained on. **Not claimed for now (the owner, 23 November 2026): the exam claims neither hypothesis mining nor the recovery of causal links.** On the hypothesis-mining framing: "I like that framing but I think it requires a much higher burden of proof than current data can show". Asked whether the registration should claim the recovery of held-out causal links, with hypothesis mining as its stated use: "1 I don't think the current experiment can truly show it 2 yes". Asked whether "it" meant hypothesis mining or the recovery of held-out causal links itself: "I meant both". Asked whether the ruling of 13 November 2026 is reversed or not claimed for now: "Not claimed for now. Will need separate experiment with different lockbox draw, etc and will only validate the method not the model." So the ruling of 13 November 2026 that "the qualifying exam claims hypothesis mining, by the recovery of untrained true causal hypotheses" is not claimed for now, and the sentence after this addition that "the registered confirmatory score already measures that recovery" does not stand for the current experiment: the owner holds that it can show neither.
```

**Replacement 3** (173 characters added). Anchor:

```
ruled 13 Nov: the objective and (a)-(d); the fallback's test (recovery of untrained true hypotheses); the qualifying exam claims that recovery for causal hypotheses, treatment hypotheses the extension; open: STAR\*D and CATIE access through a faculty lead recipient, the unestablished access terms |
```

New text:

```
ruled 13 Nov: the objective and (a)-(d); 23 Nov, the owner: hypothesis mining and the recovery of causal hypotheses are not claimed for now and need a separate experiment with its own held-out draw; the date a pair was established is not irrelevant and is reported apart, descriptively, dated by the earliest record of the pair's literature search; open: that separate experiment; STAR\*D and CATIE access through a faculty lead recipient, the unestablished access terms |
```

Applied together at `64d0ded` the row is 10,535 characters (it was 7,944), its `**` markers pair (26 of them), and it is under the 19,000 ceiling. Each anchor occurs exactly once. Checked by script; nothing was written to the repository.

**How the "limit of genes" quote was handled.** The owner's "just state as a limit of genes I guess. Not worth the
curation effort" answered a proposal that was replaced the same day: under the first-record date the gene side's
limit is answered and not merely stated. Section 9.3's row text never carried the quote (it was only in item 38's
(d)), and I have left it out here too: it no longer describes what was done, and the row would otherwise record a
ruling that is not in force. If the session wants the day's full sequence kept, it belongs in the session's entry
in `docs/development_sessions.md` and not in the row.

**Three wordings to check against what the session holds.** In replacement 1, `"strike"` is quoted from the owner's
"4 strike"; write it as the owner did if the number should show. "the owner sent the rest to be drafted ("yes send it
to fable")" is my reading of that answer as approval of the rule; if the owner approved only the drafting, say so
and move the rule to an open point. In replacement 2, the lead-in "Asked whether the ruling of 13 November 2026 is
reversed or not claimed for now" is still my description of a question I did not see.

### 10.7 Still the owner's to answer

1. **The claim's wording** in the heading and (a): the one `[OWNER: ...]` gap left.
2. **The eras:** the thirds rule with a common 2015 two-way cut, or fixed years (10.3).
3. **Dating a PubMed-zero cell from its earliest Europe PMC full-text record**, which keeps "undated" equal to the
   **none** stratum. The alternative is to leave such cells undated, which breaks that equality.
4. **The read sample's three classes and the limit of five records**, and its size `[P 23]`.
5. **Whether the approval-year reading is worth its curation** (10.4), given that the owner earlier judged
   date curation "not worth the curation effort" for genes. It is the only part of (d) that needs any.
6. **Whether "yes send it to fable" approved the rule or only its drafting** (10.6).
7. Still *(unconfirmed)* from section 9: positives scored against common unlabelled cells in (d); the last sentence
   of (e); where a PubMed-zero, full-text-positive cell is binned in (g); the query rules; the per-stratum best
   baseline; the outcome paragraph of (g).
8. **The rebuild**, on which the search and so the draw wait.

### 10.8 Not checked for this section

- **How the E-utilities return the earliest record** of a large result set (`[P 25]`, 10.5).
- **When abstracts begin in MEDLINE proper**: not on the two NLM pages read; nothing is claimed about it.
- **ChEMBL's definition of `first_approval`**, and how Drugs@FDA records approvals from before its exact-date
  period.
- **The openFDA page documenting the Drugs@FDA dataset**: script-rendered, no text returned. Not a refusal; the
  general terms and FDA's website policy were read instead.
- **What the thirds would be under the exhaustive search**: no query was run; the guide years are from the
  text-mined v0.4 table.
- No current table was read (`data/processed` is empty), and no test or generator was run, since nothing in the
  repository was changed. The row's two integrity conditions were checked by script on the row as it would stand.

---

## 11. Insert-ready text

One clean copy of item 38, then the row 9.131 replacements, with everything the owner settled on 23 November 2026
applied, including "2 yes 3 yes 5 drop it 6 the rule". Sections 1 to 10 are the record; this section is the text to
apply. Read at `main` = `64d0ded`; nothing has been applied.

### Marks that remain, and nothing else

Owner's, to resolve before the commit (each appears once, in bold italics, and is removed when resolved):

| mark | where | what it waits on |
|---|---|---|
| `[OWNER: heading quote]` | heading | the owner's words confirming the claim's wording in the heading and (a) |
| ***(unconfirmed 1)*** | (d), scoring | each era's positives scored against the same unlabelled cells |
| ***(unconfirmed 2)*** | (e), last sentence | section 6.5's stated expectations kept and compared |
| ***(unconfirmed 3)*** | (g), the count a stratum uses | a PubMed-zero, full-text-positive cell goes in the lowest non-zero stratum |
| ***(unconfirmed 4)*** | (g), how a query is built | the query rules for genes, drugs and constructs |
| ***(unconfirmed 5)*** | (g), checked by reading | the read sample: its three classes, the five-record limit, and its size `[P 23]` |
| ***(unconfirmed 6)*** | (g), scoring | the best baseline chosen inside each stratum |
| ***(unconfirmed 7)*** | (g), outcomes | what each outcome would and would not show |

Values a measurement or a stated rule fills, which stay in the committed text as item 37's placeholders do:
`[P 20]` (the last publication date of the search), `[P 21]` (the list of ambiguous gene symbols), `[P 22]` (the
Europe PMC query syntax), `[P 23]` (the read sample's size, with unconfirmed 5), `[P 25]` (how the earliest record
is found). There is no `[P 24]`: it was the approval year, dropped with that reading, and the number is left unused
so that sections 9 and 10 still read correctly. If the session prefers an unbroken series, rename `[P 25]` to
`[P 24]` in the two places it appears. There is no `[R n]` in the item.

No `Amends:` trailer: no value in `configs/registered_rules.json` changes.

Checked to exist at `64d0ded`: decisions 1.1, 5.2, 9.131, 9.134; items 18, 25, 26, 32a, 33, 34, 34b, 34c;
`configs/registered_rules.json`, `experiments/score_confirmatory.py`, `docs/experiment_design.md` (A5, section 6.5),
`configs/evaluation.yaml` (the `time_split` rule), `data/releases/v0.4/literature/literature_reports.parquet`,
`experiments/rekey_literature_to_fine.py`, `scripts/fetch_raw_sources.sh`,
`configs/sider_drug_name_corrections.csv`, `docs/symptom_crosswalk_fine.csv`, `docs/symptom_crosswalk.csv`.

### 11.1 Item 38

Insert after item 37's closing paragraph (ending "Decision 9.132 holds that list in one place.") and before the
file's last paragraph ("To fill in: ..."). Lines 7 to 12 of the file are not edited.

```
Amendment, 23 November 2026 (second), written before any lockbox run and before the held-out set has been drawn
(decision 1.1 is open).

**38. The primary claim is held-out prediction: the registered model predicts the labelled symptom associations of
perturbations held out by leakage group better than the registered baselines, given current curated physiology.
Hypothesis mining and causation are not claimed. The equifinality indices are descriptive only** [OWNER: heading
quote]. Decision 9.131 recorded on 13 November 2026 that the exam claims hypothesis mining, by the recovery of
untrained true causal hypotheses. That ruling never reached this document, and on 23 November 2026 the owner set it
aside for the current experiment: "I like that framing but I think it requires a much higher burden of proof than
current data can show"; asked whether the current experiment can show hypothesis mining or the recovery of held-out
causal links, "I don't think the current experiment can truly show it", meaning "both"; and of the ruling itself,
"Not claimed for now. Will need separate experiment with different lockbox draw, etc and will only validate the
method not the model." Until today this document's opening still named the equifinality indices as the primary
hypothesis.

**a. The claim.** For perturbations held out of training whole (genes by the registered disease-cluster grouping,
drugs by item 25's target rule), the registered model ranks the labelled perturbation-symptom pairs above the
unlabelled ones, within each symptom (macro) and pooled (micro), better than the best of the six registered
baselines. "Given current curated physiology" is part of the claim: the model reads a graph built from today's
curated resources, (c). The claim is about labels. A label is a recorded association between a perturbation and a
symptom: a symptom annotated to a disease a gene is recorded as causing, or an adverse event on a drug's label.
**`induces` is the name of the relation those labels are filed under. It is not an assertion that the perturbation
causes the symptom**, and nothing in this registration tests that it does. Nor is the claim that the model finds
links before they are known: every held-out label was already recorded when the model was built.

**b. The test is the confirmatory test already registered, unchanged.** H1 as it stands is the test of the claim:
the macro, micro and both within-strata readings of the tested model minus the best registered baseline of each
reading, above zero on the held-out set, decided by the paired interval with no magnitude floor at the registered
level (`configs/registered_rules.json`; items 18, 25, 33 and 34). The baselines are the six
`experiments/score_confirmatory.py` holds: popularity, degree_popularity, the two per-type baselines of item 32a,
the random walk with restart and TransE. H2, read after H1 as item 18 registers, says whether the content of the
graph carries the prediction, and not its degree sequence alone: the model on the real graph against the same model
on a graph rewired within each relation. P1 follows as registered. This item adds no reading to the tested family,
removes none, and changes no model, split, threshold or level.

**c. What "held out" covers, and what it does not** (confirmed by the owner, 23 November 2026: "right"). It covers
the labels: no label of a held-out perturbation enters training, and the leakage groups keep the same pair from
arriving through a second label source or a drug sharing a target. It does not cover the graph. The graph is built
from curated resources and this project's quoted rows over every perturbation, before the held-out set is drawn; no
edge carries a date, and nothing restricts the graph to what was known before a pair was recorded. So a held-out
pair can be predicted because the edges encode the research that established it. H2 says whether the graph's
content carries the prediction; it does not say whether that content is independent of the pair.

**d. Separate reporting by when a pair was first reported: a descriptive reading** (the owner, 23 November 2026: "I
actually disagree that when it was established is irrelevant because that is highly correlated to the type and
amount of research available for the pair"; on how it should enter: "I was just thinking separate reporting. Thin
evidence but cheap to do"; and on what dates a pair: "Why not go by earlier if fda and first paper publish date?",
of which the first-paper half is the rule, approved by the owner the same day, and the approval half is not used,
for the reason given below). Decision 9.131 had recorded the owner on drug-relief hypotheses: "when the
drug-indication pair was established is irrelevant"; this reverses it.

*It is not a time split.* The model is the registered model, trained on the pairs of every era. The reading shows
whether the model-minus-baseline difference on the held-out set sits mainly in pairs reported early. It cannot show
that the model would have predicted a pair before it was reported: the model has seen pairs of the same era in
training, and the graph it reads is today's, (c). `docs/experiment_design.md` A5 calls a time split one of the
"mandatory parts of the primary analysis"; this registration carries none, registers none for later, and this
reading is not one.

*A pair's date is the publication year of the earliest record the search of (g) returns for its cell*, for genes
and drugs alike: the earliest PubMed record, and for a cell where PubMed returns nothing the earliest Europe PMC
full-text record, marked as such. It is a by-product of the search of (g), found from the search's own results
`[P 25]`, and needs no curation. A cell for which the search returns no record has no date. The dates are hashed
and committed with the counts of (g), before the draw.

*Why a drug's approval year is not used.* An approval dates the events on the original label and not a pair, and
papers on a drug's adverse effects mostly follow its approval, so the earlier of the two would nearly always be the
approval year. No approval date is read, for the main reading or beside it.

*Its two weaknesses, stated.* First, the earliest record that names a perturbation and a symptom together is not
necessarily a report that one is associated with the other: for a drug it is often a paper on the symptom as the
drug's indication, or on the symptom in the treated disease, and for a gene it may be a record that names the
symptom in passing. The date is therefore the earliest co-mention, and is at or before the first report, by an
amount the read sample of (g) measures. Second, early literature is thinly indexed, so an early pair is dated too
late: the National Library of Medicine states that "MEDLINE includes literature published from 1966 to present, and
selected coverage of literature prior to that period", that its records for 1946 through 1965 lack abstracts and
"the absence of abstracts affects subject retrieval", and it holds nothing earlier (both pages read 23 November
2026). A search over titles and abstracts can match such a record by its title alone. This bears on the older drugs
and hardly on the genes.

*The registered gene date is reported beside it, not replaced.* The `time_split` rule of `configs/evaluation.yaml`
(`publication_of_cited_reference_else_biocuration`) dates a gene pair by the publication the annotation cites and
otherwise by the date of biocuration. Most dated gene pairs carry the biocuration date, which is when the pair was
written into the ontology and not when it was reported, and none precedes 2009 (on release v0.4, 928 of the 1,180
dated gene rows, with 1,854 of 3,034 gene rows undated). So that date mostly records the ontology's curation. The
gene reading is given under both dates, and the first-record date is the one the eras below are cut on.

*The eras.* Genes and drugs are read apart, each on its own cuts, because their literatures are of different ages.
Within a type the eras are the thirds of the first-record year over that type's dated labelled pairs in the whole
table, ties kept in the earlier third; the two boundary years are written with the hashed dates before the draw and
no outcome enters them. Each type is also reported two-way at the end of 2015, the cut `configs/evaluation.yaml` has
held since October 2026, so that one cut is common to both types and to the registered gene date. The cuts are not
moved after the draw.

*A cell with no record is a stratum of its own and is never dropped.* These are the cells the search returned
nothing for, in PubMed or in full text, so among positives the undated stratum is the **none** stratum of (g): the
two readings share that stratum and differ only in how they divide the rest.

*How it is scored.* Only a labelled pair is read by its date here: an unlabelled cell may have a first record too,
but a date says when a pair was reported, and an unlabelled pair was not. Each era's positives are scored against
the same unlabelled cells of the held-out set, for the model and the baselines alike; the reading is the
model-minus-best-baseline difference for that era's positives, and AUPRC values are not compared between eras, since
they move with the number of positives alone ***(unconfirmed 1)***. `minimum_positives_to_score` applies to an era's
positives per symptom. Intervals are the registered paired bootstrap over leakage groups, at 95 per cent.

*It is reported beside (g) and not crossed with it.* A pair's first-record year and the number of records on it come
from the same search and are correlated (on the released literature table: Spearman -0.62, release v0.4, measured 23
November 2026), so the two readings overlap and are not two independent lines of evidence. They are not crossed,
because the cells would be too thin to read.

*It is descriptive and spends no alpha.* It enters neither H1 nor H2 nor P1, is reported in the section labelled
descriptive beside (e), (g) and item 26, and no interval of it is compared with a level. A difference confined to
the early eras would be what reproduction of long-reported pairs looks like, and also what small late strata look
like; a difference present in the late eras would say the advantage is not confined to long-reported pairs, and
would not say the model predicts ahead of the field.

**e. The equifinality indices are descriptive only** (the owner, 23 November 2026: "e yes. Make them descriptive
only"). The independence index, the convergence index and the sufficiency test by module ablation of
`docs/experiment_design.md` section 6.5 are reported in their own section labelled descriptive, beside the nosology
readout of item 26 and under the same bound: they enter neither H1 nor H2 nor P1 and take no part in the test
sequence. The expectations section 6.5 states per symptom are kept as stated in advance and are compared with what
is found; neither outcome is a test at a level ***(unconfirmed 2)***.

**f. Relief is not trained and nothing is claimed for it.** The `relieves` relation is not trained by the
registered model, and no route to predicting what a drug relieves is built or validated (decision 9.131). Nothing
about it is registered here.

**g. A descriptive reading by the research available on the pair: every cell is searched first** (the owner, 23
November 2026, asked "Do you want the per-pair research stratum registered as a descriptive reading?": "2 yes"; on
its measure: "research stratum: each cell has to first be exhaustively searched for first, which should help
alleviate the drug vs gene split though it won't fix it"; and on what that search is: "I meant a fable pass
instructed to be exhaustive"). It answers the owner's objection that when a pair was established "is highly
correlated to the type and amount of research available for the pair", for the amount.

*Who searches, and what.* A research pass on Fable, instructed to be exhaustive, searches every cell of the scored
table: every perturbation of the evidence table against every scored symptom construct, labelled or not, held out
or not. Under decision 9.134 a count or a date for a held-out cell may be collected; none, for any cell, enters
training, a constraint, a loss, a prior or the label selection. They are read by this reading and by (d) alone. The
search draws no sample. It runs after the evidence table is rebuilt and before the draw of decision 1.1, and its
output is hashed and committed before the draw, so that neither the counts, the dates nor the strata can follow the
held-out set or any score (the owner, 23 November 2026: "correct").

*Where* (the owner, 23 November 2026: "sure that's fine"). PubMed for every cell, by the E-utilities `esearch` count
over titles, abstracts and MeSH headings. Europe PMC, by its REST search on `www.ebi.ac.uk`, over full text, for
every cell where PubMed returns zero. Europe PMC's abstracts of PubMed records are PubMed's own, so what it adds is
full text and records from outside PubMed, and that is what it is asked for. Both answers are kept, each in its own
column, with the text-mined count of the released literature table
(`data/releases/v0.4/literature/literature_reports.parquet`, distinct `pmid` per cell, as
`experiments/rekey_literature_to_fine.py` re-keys it) beside them; none overwrites another.

*The count a stratum uses.* The PubMed count. A cell is **none** when PubMed and Europe PMC full text both return
zero. A cell where PubMed returns zero and the full text does not is placed in the lowest non-zero stratum of its
type and listed as such, since a full-text count is on a different scale and is not compared with a PubMed count
***(unconfirmed 3)***.

*How a query is built, per cell* ***(unconfirmed 4)***. The perturbation's names AND the construct's terms, with a
fixed last publication date `[P 20]` so a count can be reproduced. A gene: its HGNC approved symbol and approved
name, from the HGNC set `scripts/fetch_raw_sources.sh` pins, in title and abstract; a symbol that is also a common
word, or is one or two characters long, is searched by its approved name alone, on a list written by rule before
the run and not edited after counts are seen `[P 21]`. A drug: its name in the evidence table and the international
nonproprietary and United States adopted names ChEMBL lists for it, with the corrections of
`configs/sider_drug_name_corrections.csv`; trade names and research codes are not searched. A construct: the
`hpo_names` and `meddra_preferred_terms` of its row in `docs/symptom_crosswalk_fine.csv`
(`docs/symptom_crosswalk.csv` where a coarse construct is scored), each as a phrase in title and abstract, or its
`mesh_descriptors` as MeSH headings where the row has any; a descriptor the row marks `diagnosis` is left out. The
Europe PMC query is the same terms in its syntax `[P 22]`. The query string of every cell is written to the output
with its counts, the time of each request and the first identifiers returned, so that any count can be checked by
reading. A construct with no searchable term is left out of this reading and named.

*The earliest record.* For every cell with a record, the search also keeps the publication year and the identifier
of the earliest record returned, which is the date (d) reads. How the earliest record is found from the service is
fixed and verified before the first request `[P 25]`.

*Being exhaustive.* A failed source is not a finished search: a request that fails or is refused is repeated and, if
it still fails, the cell is recorded as not searched with the reason, never as zero. The pass reports the cells it
could not search, and the reading is not run while any remain unexplained.

*What a count and a date mean, checked by reading* ***(unconfirmed 5)***. A count says a record names the
perturbation and a term of the construct together; it does not say the record studied the pair, and the earliest
such record is not necessarily a report of the association. So a fixed number of labelled cells per research
stratum, per era and per type `[P 23]`, drawn by a seeded rule from development perturbations only after the
held-out set is fixed (decision 9.134), are read by the pass. For each, the earliest record is read and put in one
of three classes, defined here: **reports the association**, when the record states that the gene's variant or loss,
or the drug, was observed with the symptom as its effect, in people or in an animal; **names both, otherwise**, when
the symptom is the drug's indication, belongs to the treated or studied disease, is denied, or is mentioned in
passing; **wrong entity**, when the name matched something that is not the perturbation or the term something that
is not the construct. Where the earliest record is not of the first class, the later records are read in order of
date, up to the fifth, until one is. Reported per stratum and per era: the share of cells in each class, and, where
a later record was the first to report the association, by how many years the earliest record preceded it. The
strata and the dates are not changed by what is read.

*The strata* (the owner, 23 November 2026: "median split on nonzero cells makes sense"). Fixed here as a rule on the
counts, which no outcome enters. Genes and drugs are binned apart, each over its own cells. Within a type: if no
more than a third of its cells are **none**, three equal-count strata (tertiles), ties kept together in the lower
stratum; otherwise **none**, and the remaining cells split at their median count into **fewer** (at or below it) and
**more** (above it). Which form applied to each type, and the boundaries it gave, are written with the hashed counts
before the draw. The two-stratum form, none against any, is reported beside it always. Every cell is binned by its
own count, positive or unlabelled, so that a stratum holds its own positives and its own unlabelled cells and an
AUPRC inside it is an AUPRC.

*The scoring.* The reading for genes and for drugs apart is the main one; the pooled reading is given beside it.
Inside each stratum of each type: the registered macro and micro AUPRC of the tested model and of every registered
baseline on the held-out set, over the same seeds; the seed mean of the model minus the best baseline, the best
baseline of a stratum being the one with the highest seed-mean score in that stratum, chosen without reference to
any model ***(unconfirmed 6)***; `minimum_positives_to_score` applied within the stratum; the symptoms that entered,
listed, because the strata will not share one list; the 95 per cent interval of the registered paired bootstrap
over leakage groups; and the number of positives and of cells.

*What the search does and does not settle.* A cell of the released literature table with no co-mention was not
thereby unresearched: a gene pair curated from a disease synopsis has a source the text mining did not link.
Searching every cell by name and term reaches such papers where their abstracts or full text name both. It narrows
the difference between genes and drugs and, in the owner's words, "won't fix it": drugs are named in far more
records than most genes, a label reports an adverse event whether or not a paper studies it, and a count measures
naming and not study. That is why genes and drugs are read apart.

*It is descriptive.* It is reported in the section labelled descriptive, beside (d), (e) and item 26. It enters
neither H1 nor H2 nor P1, spends no alpha, and no interval of it is compared with a level.

*What each outcome would and would not show, stated before any is seen* ***(unconfirmed 7)***. If the difference is
above zero in the **none** stratum, its interval excluding zero, the model's advantage over the baselines is not
confined to pairs the searched literature names together; that is evidence against "it reproduces well-studied
links only", in the sense this count measures. It does not show that those pairs were unstudied, that the graph's
edges were free of the research behind them, or that the model would have found a pair before it was recorded. If
the difference is above zero in the highest stratum and its interval covers zero in **none**, that is what
reproduction of well-studied links would look like, and also what a real advantage looks like in a stratum with too
few positives to resolve it; the number of positives and the interval's width are reported so a reader can judge. A
trend across strata is a description: the strata differ in their share of positives, so AUPRC values are not
compared between strata, only the model-minus-baseline difference inside each. Neither outcome is a test at a
level, and neither confirms nor withdraws H1.

**h. Not claimed.** Hypothesis mining is not claimed (the owner, 23 November 2026: "Not claimed for now. Will need
separate experiment with different lockbox draw, etc and will only validate the method not the model."). Causation
is not claimed. Neither is registered here.

**What this item supersedes in the opening of this file, which is kept as the record.** The line "Primary
hypothesis: see experiment_design.md section 6.5 (equifinality independence and convergence indices; sufficiency
test by module ablation)" is superseded by (a), (b) and (e). The "Primary endpoint" lines beneath it were already
superseded and are named here so that the opening is read whole: the "pathway-wise split" by the confirmatory
specification of 8 October 2026, under which it "becomes a secondary reading on the development set", and then by
item 25; the "relational GNN with sigmoid head" as a comparator by the same specification, the sigmoid head being
dropped afterwards and the tested family being one model since items 34b and 34c; "minimum difference 0.05" by the
passage headed "Superseded on the decision rule"; and "five seeds by five folds" by the single held-out set scored
once over seeds 0 to 4.

**What this item changes in the registration, and what it does not.** It states the claim the registered test tests
and what is not claimed, makes the equifinality indices descriptive only, and adds two descriptive readings, (d)
and (g). It changes no registered rule: `configs/registered_rules.json` holds the same twelve rules, so the commit
that registers this item carries no `Amends:` trailer. It is outcome-blind: no held-out set has been drawn, decision
1.1 being open, so no confirmatory result existed to see. It leaves open the values `[P 20]` to `[P 23]` and
`[P 25]`, and decision 5.2 (whether P1 is primary at all) as it was. No time split is registered or held open. The
search of (g) is owed after the rebuild and before the draw.
```

Two notes on applying it. The block is fenced here so it can be copied whole; the fence is not part of the text.
The bold-italic marks and `[OWNER: heading quote]` are the only things to remove or fill; a mark the owner confirms
is deleted, and one the owner changes takes the changed wording in its place.

### 11.2 Row 9.131 of `docs/open_decisions.md`: the replacements

Line 251. Apply by uniquely-anchored replacement (CLAUDE.md, "A long row is edited by uniquely-anchored
replacement"), not by rewriting the row. Replacement 1 now says the owner approved the rule and carries no approval
year; replacement 2's lead-in is the session's question as asked.

**Replacement 1** (1195 characters added). Anchor:

```
and when a pair was established does not enter it (the owner: "when the drug-indication pair was established is irrelevant").
```

New text:

```
and when a pair was established does not enter it (the owner: "when the drug-indication pair was established is irrelevant"). **Reversed by the owner, 23 November 2026:** "I actually disagree that when it was established is irrelevant because that is highly correlated to the type and amount of research available for the pair". So the sentence before this addition no longer stands: when a pair was established bears on the test. On how it enters, the owner, the same day: "I was just thinking separate reporting. Thin evidence but cheap to do". On what dates a pair, the owner asked "Why not go by earlier if fda and first paper publish date?"; the approval half was set aside on the reply that an approval dates only the events on the original label, and the owner approved the rest as the rule ("yes send it to fable"): a pair's date is the publication year of the earliest record its literature search returns, for genes and drugs alike. So the date enters as a descriptive reading reported apart, outside the tested family, and no time split is registered, now or as an open rule (the owner, of keeping one open: "4 strike"); `docs/experiment_design.md` A5 names a time split as one of the "mandatory parts of the primary analysis", and the registration's confirmatory specification of 8 October 2026 carried none.
```

**Replacement 2** (1187 characters added). Anchor:

```
what the exam claims for it is that its modules recover true hypotheses the model never trained on.
```

New text:

```
what the exam claims for it is that its modules recover true hypotheses the model never trained on. **Not claimed for now (the owner, 23 November 2026): the exam claims neither hypothesis mining nor the recovery of causal links.** On the hypothesis-mining framing: "I like that framing but I think it requires a much higher burden of proof than current data can show". Asked whether the registration should claim the recovery of held-out causal links, with hypothesis mining as its stated use: "1 I don't think the current experiment can truly show it 2 yes". Asked whether "it" meant hypothesis mining or the recovery of held-out causal links itself: "I meant both". Asked whether this addition should say the ruling of 13 November 2026 "no longer stands", or that it is "not claimed for now": "Not claimed for now. Will need separate experiment with different lockbox draw, etc and will only validate the method not the model." So the ruling of 13 November 2026 that "the qualifying exam claims hypothesis mining, by the recovery of untrained true causal hypotheses" is not claimed for now, and the sentence after this addition that "the registered confirmatory score already measures that recovery" does not stand for the current experiment: the owner holds that it can show neither.
```

**Replacement 3** (173 characters added). Anchor:

```
ruled 13 Nov: the objective and (a)-(d); the fallback's test (recovery of untrained true hypotheses); the qualifying exam claims that recovery for causal hypotheses, treatment hypotheses the extension; open: STAR\*D and CATIE access through a faculty lead recipient, the unestablished access terms |
```

New text:

```
ruled 13 Nov: the objective and (a)-(d); 23 Nov, the owner: hypothesis mining and the recovery of causal hypotheses are not claimed for now and need a separate experiment with its own held-out draw; the date a pair was established is not irrelevant and is reported apart, descriptively, dated by the earliest record of the pair's literature search; open: that separate experiment; STAR\*D and CATIE access through a faculty lead recipient, the unestablished access terms |
```

Applied together at `64d0ded` the row is 10,499 characters (it was 7,944), its `**` markers pair (26 of them), and it is under the 19,000 ceiling of `tests/test_decision_log_integrity.py`. Each anchor occurs exactly once in the row. Checked by script; nothing was written to the repository.

The row keeps nothing of the approval-year reading or of the "limit of genes" answer, both overtaken the same day.
After the commit of the row, the generated pages go in their own commit (CLAUDE.md, "The decision log and the pages
generated from it go in two commits"), and `tests/test_study_sheet_diagrams_current.py` will name any diagram tied
to the row.

### 11.3 Not checked for this section

- No test, generator or query was run; nothing in the repository was changed. The row's length and marker pairing
  were checked by script on the row as it would stand, not by `tests/test_decision_log_integrity.py` itself.
- Whether any test or generator parses amendment item numbers, the fenced text's italics, or a gap in the `[P n]`
  series.
- `[P 25]` is still a real unknown (section 10.5): how the E-utilities return the earliest record of a large result
  set.
- Everything in sections 4, 6.4, 7.6, 8.9, 9.6 and 10.8 that concerns the current tables still stands:
  `data/processed` is empty.

---

## 12. Insert-ready text, final

One clean copy of item 38, then the row 9.131 replacements, with every answer of the owner's of 23 November 2026
applied. It supersedes section 11, which stays as the record. Read at `main` = `64d0ded`; nothing has been applied.

### Marks that remain

No `[OWNER: ...]` gap and no "(unconfirmed)" mark remains in item 38. What remains is four values a measurement or a
stated rule fills, which stay in the committed text as item 37's placeholders do:

| mark | where | what fills it |
|---|---|---|
| `[P 20]` | (g), how a query is built | the last publication date of the search, fixed before the first request |
| `[P 21]` | (g), how a query is built | the list of ambiguous gene symbols, written by rule before the run |
| `[P 22]` | (g), how a query is built | the Europe PMC query syntax that searches full text where held and title and abstract otherwise, verified before the first request |
| `[P 23]` | (g), the limit of the text that can be read | the measured share of counted records matched on full text against title and abstract, per stratum, era and type |

The series is unbroken: the read sample's size is now its value (20), and how the earliest record is found was
settled by a check today, so neither needs a placeholder. No `[R n]` appears. No value in
`configs/registered_rules.json` changes, so the commit carries no `Amends:` trailer.

Checked to exist at `64d0ded`, by script over the text itself: decisions 1.1, 5.2, 9.131, 9.134; items 18, 25, 26,
32a, 33, 34, 34b, 34c; `configs/registered_rules.json`, `experiments/score_confirmatory.py`,
`docs/experiment_design.md`, `configs/evaluation.yaml`,
`data/releases/v0.4/literature/literature_reports.parquet`, `experiments/rekey_literature_to_fine.py`,
`scripts/fetch_raw_sources.sh`, `configs/sider_drug_name_corrections.csv`, `docs/symptom_crosswalk_fine.csv`,
`docs/symptom_crosswalk.csv`.

### 12.1 What I had to decide in applying "7.3", which the owner has not seen in these words

The text is clean as asked, so these are listed here and not marked in it. Each is how I turned the owner's answer
into something a script can run; the session should put any it doubts to the owner.

1. **The records searched are PubMed's records** (Europe PMC's `SRC:MED`), so that every counted record has PubMed
   metadata. Preprints and records Europe PMC holds from outside PubMed are not counted.
2. **"Matched on full text" means Europe PMC holds the record's full text**, and "matched on title and abstract"
   means it does not. A record with full text whose abstract already names the pair is marked full text. Telling the
   two apart per record would need a second query per cell and is not registered.
3. **Full text Europe PMC holds but that is not open access is searched through its index** (11.4 million records
   with full text, 7.9 million of them open access, by today's counts). Nothing is fetched from a publisher. I read
   "paywalled text is not read" as "no publisher site is read", which this meets.
4. **The coverage is not "concentrated in recent decades" only.** Today's counts show full text for 17 per cent of
   records up to 1965 (digitised back issues), against 6 to 7 per cent for 1966 to 2005. The text states the measured
   shares and does not repeat the description.
5. **The count now mixes two scales by period**: a record with full text matches on a mention anywhere in the paper.
   The owner's rule makes that the count; the text says it favours recent, open literature and registers the share
   as `[P 23]`. This is the main weakness of the design and the text says so plainly.

### 12.2 Coverage and cost, with what was read

**Coverage** (both read 23 November 2026):
- According to PubMed, "Europe PMC in 2023" (Nucleic Acids Research; [DOI](https://doi.org/10.1093/nar/gkad1085);
  full text read): "As of 15 September 2023, Europe PMC has indexed over 42 million abstracts and over 9 million
  full text articles."
- Second, a direct measurement on Europe PMC's REST search (`www.ebi.ac.uk/europepmc/webservices/rest/search`, 14
  count requests spaced 10 seconds apart, each response saved with its SHA-256 under the scratchpad's
  `saved_pages_fulltext_rule/`): PubMed records 41,410,345; with full text 11,448,852 (27.6 per cent); open access
  7,935,287 (19.2 per cent). With full text, by publication year: to 1965, 438,650 of 2,558,398 (17.1 per cent);
  1966 to 1989, 394,983 of 6,585,857 (6.0); 1990 to 2005, 589,297 of 7,942,208 (7.4); 2006 to 2015, 2,239,554 of
  8,714,593 (25.7); 2016 to 2026, 7,784,289 of 15,598,466 (49.9).
- The two are one provider, three years apart, and agree in kind (about a fifth then, over a quarter now).

**The crawl delay.** `www.ebi.ac.uk/robots.txt` (read 23 November 2026, 19:07 UTC) says "User-agent: *" and
"Crawl-Delay: 10", followed by its Disallow lines, none of which names the Europe PMC path; a different reader,
"EBISearch", has "Crawl-Delay: 0". So the REST service is permitted, and the delay of 10 is stated for every reader
of the host with no exception for that service. Read as written, it applies. Against that: the project's own
`experiments/fetch_record_identifier_crosswalk.py` already paces that service at 1 second, with the delay noted in
its docstring, and Europe PMC's staff state a limit for the API of "10 requests per second (or 500 per minute)" (that
docstring, verified 9 November 2026). Which pace governs is a choice I have not made.

**Cost for about 68,700 cells** (my product of two figures from the registration, not a table count):
- Europe PMC: two requests per cell. One, ordered by publication date, returns the count and the earliest record
  together (checked today on one query: 3,402 records for one drug and one construct term, earliest dated 1961).
  The other counts the records with full text, for the share of `[P 23]`. About 137,400 requests.
- PubMed, metadata only: the earliest record of each cell that has one, in batches of up to 500 identifiers (the
  ceiling `experiments/fetch_record_identifier_crosswalk.py` records). At most about 140 to 350 requests. Minutes.
- Time: at 10 seconds a request, about 380 hours, 16 days of continuous running. At the project's existing 1-second
  pause, about 38 hours. At the staff-stated limit it would be a few hours, which I would not use.
- The read sample is by hand: 20 cells for each of up to three research strata and four eras (three thirds and the
  undated) in each of two types, read up to five records deep. At most a few hundred cells.
- If 16 days is too long and the delay is held to, the second request can be dropped for cells whose count is zero
  (it adds nothing there), which saves in proportion to the share of empty cells; I cannot say what that share is.

### 12.3 Item 38

Insert after item 37's closing paragraph (ending "Decision 9.132 holds that list in one place.") and before the
file's last paragraph ("To fill in: ..."). Lines 7 to 12 of the file are not edited. The fence is not part of the
text.

```
Amendment, 23 November 2026 (second), written before any lockbox run and before the held-out set has been drawn
(decision 1.1 is open).

**38. The primary claim is held-out prediction: the registered model predicts the labelled symptom associations of
perturbations held out by leakage group better than the registered baselines, given current curated physiology.
Hypothesis mining and causation are not claimed. The equifinality indices are descriptive only** (the owner, 23 November 2026, of this
heading and of (a): "wording accepted"). Decision 9.131 recorded on 13 November 2026 that the exam claims hypothesis mining, by the recovery of
untrained true causal hypotheses. That ruling never reached this document, and on 23 November 2026 the owner set it
aside for the current experiment: "I like that framing but I think it requires a much higher burden of proof than
current data can show"; asked whether the current experiment can show hypothesis mining or the recovery of held-out
causal links, "I don't think the current experiment can truly show it", meaning "both"; and of the ruling itself,
"Not claimed for now. Will need separate experiment with different lockbox draw, etc and will only validate the
method not the model." Until today this document's opening still named the equifinality indices as the primary
hypothesis.

**a. The claim.** For perturbations held out of training whole (genes by the registered disease-cluster grouping,
drugs by item 25's target rule), the registered model ranks the labelled perturbation-symptom pairs above the
unlabelled ones, within each symptom (macro) and pooled (micro), better than the best of the six registered
baselines. "Given current curated physiology" is part of the claim: the model reads a graph built from today's
curated resources, (c). The claim is about labels. A label is a recorded association between a perturbation and a
symptom: a symptom annotated to a disease a gene is recorded as causing, or an adverse event on a drug's label.
**`induces` is the name of the relation those labels are filed under. It is not an assertion that the perturbation
causes the symptom**, and nothing in this registration tests that it does. Nor is the claim that the model finds
links before they are known: every held-out label was already recorded when the model was built.

**b. The test is the confirmatory test already registered, unchanged.** H1 as it stands is the test of the claim:
the macro, micro and both within-strata readings of the tested model minus the best registered baseline of each
reading, above zero on the held-out set, decided by the paired interval with no magnitude floor at the registered
level (`configs/registered_rules.json`; items 18, 25, 33 and 34). The baselines are the six
`experiments/score_confirmatory.py` holds: popularity, degree_popularity, the two per-type baselines of item 32a,
the random walk with restart and TransE. H2, read after H1 as item 18 registers, says whether the content of the
graph carries the prediction, and not its degree sequence alone: the model on the real graph against the same model
on a graph rewired within each relation. P1 follows as registered. This item adds no reading to the tested family,
removes none, and changes no model, split, threshold or level.

**c. What "held out" covers, and what it does not** (confirmed by the owner, 23 November 2026: "right"). It covers
the labels: no label of a held-out perturbation enters training, and the leakage groups keep the same pair from
arriving through a second label source or a drug sharing a target. It does not cover the graph. The graph is built
from curated resources and this project's quoted rows over every perturbation, before the held-out set is drawn; no
edge carries a date, and nothing restricts the graph to what was known before a pair was recorded. So a held-out
pair can be predicted because the edges encode the research that established it. H2 says whether the graph's
content carries the prediction; it does not say whether that content is independent of the pair.

**d. Separate reporting by when a pair was first reported: a descriptive reading** (the owner, 23 November 2026: "I
actually disagree that when it was established is irrelevant because that is highly correlated to the type and
amount of research available for the pair"; on how it should enter: "I was just thinking separate reporting. Thin
evidence but cheap to do"; and on what dates a pair: "Why not go by earlier if fda and first paper publish date?",
of which the first-paper half is the rule, approved by the owner the same day, and the approval half is not used,
for the reason given below). Decision 9.131 had recorded the owner on drug-relief hypotheses: "when the
drug-indication pair was established is irrelevant"; this reverses it.

*It is not a time split.* The model is the registered model, trained on the pairs of every era. The reading shows
whether the model-minus-baseline difference on the held-out set sits mainly in pairs reported early. It cannot show
that the model would have predicted a pair before it was reported: the model has seen pairs of the same era in
training, and the graph it reads is today's, (c). `docs/experiment_design.md` A5 calls a time split one of the
"mandatory parts of the primary analysis"; this registration carries none, registers none for later, and this
reading is not one.

*A pair's date is the publication year of the earliest record the search of (g) counts for its cell*, for genes
and drugs alike, the year being read from that record's PubMed metadata. It is a by-product of the search of (g) and
needs no curation. A cell for which the search counts no record has no date. The dates are hashed and committed
with the counts of (g), before the draw.

*Why a drug's approval year is not used.* An approval dates the events on the original label and not a pair, and
papers on a drug's adverse effects mostly follow its approval, so the earlier of the two would nearly always be the
approval year. No approval date is read, for the main reading or beside it.

*Its weaknesses, stated.* First, the earliest record that names a perturbation and a symptom together is not
necessarily a report that one is associated with the other: for a drug it is often a paper on the symptom as the
drug's indication, or on the symptom in the treated disease, and for a gene it may be a record that names the
symptom in passing. The date is therefore the earliest co-mention, and is at or before the first report, by an
amount the read sample of (g) measures. Second, the text that can be searched is uneven over time, (g): full text is
read for about half of the records of the last decade and for a small share of those before 2006, so an older
record is found only if its title or abstract names the pair, and the earliest record found may be later than the
earliest that exists. Third, early literature is thinly indexed at all: the National Library of Medicine states that
"MEDLINE includes literature published from 1966 to present, and selected coverage of literature prior to that
period", that its records for 1946 through 1965 lack abstracts and "the absence of abstracts affects subject
retrieval", and it holds nothing earlier (both pages read 23 November 2026). The second and third bear on the older
drugs more than on the genes.

*The registered gene date is reported beside it, not replaced.* The `time_split` rule of `configs/evaluation.yaml`
(`publication_of_cited_reference_else_biocuration`) dates a gene pair by the publication the annotation cites and
otherwise by the date of biocuration. Most dated gene pairs carry the biocuration date, which is when the pair was
written into the ontology and not when it was reported, and none precedes 2009 (on release v0.4, 928 of the 1,180
dated gene rows, with 1,854 of 3,034 gene rows undated). So that date mostly records the ontology's curation. The
gene reading is given under both dates, and the first-record date is the one the eras below are cut on.

*The eras.* Genes and drugs are read apart, each on its own cuts, because their literatures are of different ages.
Within a type the eras are the thirds of the first-record year over that type's dated labelled pairs in the whole
table, ties kept in the earlier third; the two boundary years are written with the hashed dates before the draw and
no outcome enters them. Each type is also reported two-way at the end of 2015, the cut `configs/evaluation.yaml` has
held since October 2026, so that one cut is common to both types and to the registered gene date. The cuts are not
moved after the draw.

*A cell with no record is a stratum of its own and is never dropped.* These are the cells for which the search counted
no record, so among positives the undated stratum is the **none** stratum of (g): the
two readings share that stratum and differ only in how they divide the rest.

*How it is scored.* Only a labelled pair is read by its date here: an unlabelled cell may have a first record too,
but a date says when a pair was reported, and an unlabelled pair was not. Each era's positives are scored against
the same unlabelled cells of the held-out set, for the model and the baselines alike; the reading is the
model-minus-best-baseline difference for that era's positives, and AUPRC values are not compared between eras, since
they move with the number of positives alone (the owner, 23 November 2026: "within era makes sense"). `minimum_positives_to_score` applies to an era's
positives per symptom. Intervals are the registered paired bootstrap over leakage groups, at 95 per cent.

*It is reported beside (g) and not crossed with it.* A pair's first-record year and the number of records on it come
from the same search and are correlated (on the released literature table: Spearman -0.62, release v0.4, measured 23
November 2026), so the two readings overlap and are not two independent lines of evidence. They are not crossed,
because the cells would be too thin to read.

*It is descriptive and spends no alpha.* It enters neither H1 nor H2 nor P1, is reported in the section labelled
descriptive beside (e), (g) and item 26, and no interval of it is compared with a level. A difference confined to
the early eras would be what reproduction of long-reported pairs looks like, and also what small late strata look
like; a difference present in the late eras would say the advantage is not confined to long-reported pairs, and
would not say the model predicts ahead of the field.

**e. The equifinality indices are descriptive only** (the owner, 23 November 2026: "e yes. Make them descriptive
only"). The independence index, the convergence index and the sufficiency test by module ablation of
`docs/experiment_design.md` section 6.5 are reported in their own section labelled descriptive, beside the nosology
readout of item 26 and under the same bound: they enter neither H1 nor H2 nor P1 and take no part in the test
sequence. The expectations section 6.5 states per symptom are kept as stated in advance and are compared with what
is found; neither outcome is a test at a level (the owner, 23 November 2026: "good").

**f. Relief is not trained and nothing is claimed for it.** The `relieves` relation is not trained by the
registered model, and no route to predicting what a drug relieves is built or validated (decision 9.131). Nothing
about it is registered here.

**g. A descriptive reading by the research available on the pair: every cell is searched first** (the owner, 23
November 2026, asked "Do you want the per-pair research stratum registered as a descriptive reading?": "2 yes"; on
its measure: "research stratum: each cell has to first be exhaustively searched for first, which should help
alleviate the drug vs gene split though it won't fix it"; and on what that search is: "I meant a fable pass
instructed to be exhaustive"). It answers the owner's objection that when a pair was established "is highly
correlated to the type and amount of research available for the pair", for the amount.

*Who searches, and what.* A research pass on Fable, instructed to be exhaustive, searches every cell of the scored
table: every perturbation of the evidence table against every scored symptom construct, labelled or not, held out
or not. Under decision 9.134 a count or a date for a held-out cell may be collected; none, for any cell, enters
training, a constraint, a loss, a prior or the label selection. They are read by this reading and by (d) alone. The
search draws no sample. It runs after the evidence table is rebuilt and before the draw of decision 1.1, and its
output is hashed and committed before the draw, so that neither the counts, the dates nor the strata can follow the
held-out set or any score (the owner, 23 November 2026: "correct").

*Where, and what counts* (the owner, 23 November 2026: "pubmed should only be used to get meta data then find full
text", with a record that has no readable full text falling back to its title and abstract). The records searched
are PubMed's records, as Europe PMC holds them, through Europe PMC's REST search on `www.ebi.ac.uk`. A record counts
for a cell when its full text names the perturbation and a term of the construct, where Europe PMC holds its full
text; and, where no full text of it can be read there, when its title or abstract does. Full text behind a
publisher's paywall is not fetched or read by any other route: a site's refusal is respected. PubMed supplies each
counted record's metadata, its identifier and its publication date, and nothing else. Every counted record is marked
with the text it was matched on, full text or title and abstract. The text-mined count of the released literature
table (`data/releases/v0.4/literature/literature_reports.parquet`, distinct `pmid` per cell, as
`experiments/rekey_literature_to_fine.py` re-keys it) is kept beside the search's count and does not replace it.

*One count.* A cell's count is the number of records counted for it under that rule, on one scale for every cell,
and it is the count the strata use. A cell is **none** when no record counts.

*The limit of the text that can be read, stated and measured.* Europe PMC holds full text for a part of PubMed's
records only, and the part differs by period. Its providers wrote that "As of 15 September 2023, Europe PMC has
indexed over 42 million abstracts and over 9 million full text articles" (Europe PMC in 2023, Nucleic Acids
Research, doi 10.1093/nar/gkad1085). Its search service, asked on 23 November 2026, returned 41,410,345 PubMed
records, 11,448,852 of them with full text (28 per cent): 17 per cent of those published up to 1965, 6 per cent for
1966 to 1989, 7 per cent for 1990 to 2005, 26 per cent for 2006 to 2015 and 50 per cent for 2016 onward. A record
with full text can match on a mention anywhere in the paper, and a record without it only on its title and
abstract, so the count favours cells whose literature is recent and open, and older or paywalled literature enters
through titles and abstracts alone. This is not corrected. It is reported: for every research stratum and every era
of (d), per type, the share of counted records that were matched on full text and the share matched on title and
abstract `[P 23]`, and whether each cell's earliest counted record was matched on full text.

*How a query is built, per cell* (the owner, 23 November 2026: "yes"). The perturbation's names AND the construct's terms, with a
fixed last publication date `[P 20]` so a count can be reproduced. A gene: its HGNC approved symbol and approved
name, from the HGNC set `scripts/fetch_raw_sources.sh` pins; a symbol that is also a common
word, or is one or two characters long, is searched by its approved name alone, on a list written by rule before
the run and not edited after counts are seen `[P 21]`. A drug: its name in the evidence table and the international
nonproprietary and United States adopted names ChEMBL lists for it, with the corrections of
`configs/sider_drug_name_corrections.csv`; trade names and research codes are not searched. A construct: the
`hpo_names` and `meddra_preferred_terms` of its row in `docs/symptom_crosswalk_fine.csv`
(`docs/symptom_crosswalk.csv` where a coarse construct is scored), each as a phrase, or its `mesh_descriptors` as MeSH
headings where the row has any; a descriptor the row marks `diagnosis` is left out. Names and terms are searched in
the full text of a record where it is held and in its title and abstract otherwise; how the query states that in
Europe PMC's syntax is fixed and verified before the first request `[P 22]`. The query string of every cell is written to the output
with its counts, the time of each request and the first identifiers returned, so that any count can be checked by
reading. A construct with no searchable term is left out of this reading and named.

*The earliest record.* For every cell with a counted record, the search also keeps the identifier of the earliest
one, the text it was matched on, and its publication year from PubMed's metadata, which is the date (d) reads. The
search service returns the count and the earliest record in one request when the results are ordered by publication
date (checked on one query, 23 November 2026).

*Being exhaustive.* A failed source is not a finished search: a request that fails or is refused is repeated and, if
it still fails, the cell is recorded as not searched with the reason, never as zero. The pass reports the cells it
could not search, and the reading is not run while any remain unexplained.

*What a count and a date mean, checked by reading* (the owner, 23 November 2026: "20 per stratum is fine, classes
and limit ok"). A count says a record names the perturbation and a term of the construct together; it does not say
the record studied the pair, and the earliest such record is not necessarily a report of the association. So 20
labelled cells per research stratum, per era and per type, drawn by a seeded rule from development perturbations
only after the held-out set is fixed (decision 9.134), are read by the pass; where a stratum holds fewer than 20
labelled development cells, all of them are read and the number is reported. For each cell the earliest counted
record is read, whatever text it was matched on, and put in one of three classes, defined here: **reports the
association**, when the record states that the gene's variant or loss, or the drug, was observed with the symptom
as its effect, in people or in an animal; **names both, otherwise**, when the symptom is the drug's indication,
belongs to the treated or studied disease, is denied, or is mentioned in passing; **wrong entity**, when the name
matched something that is not the perturbation or the term something that is not the construct. Where the earliest
counted record is not of the first class, the later counted records are read in order of date, up to the fifth,
until one is. Reported per stratum and per era: the number of cells read, the share in each class, and, where a
later record was the first to report the association, by how many years the earliest record preceded it. The strata
and the dates are not changed by what is read.

*The strata* (the owner, 23 November 2026: "median split on nonzero cells makes sense"). Fixed here as a rule on the
counts, which no outcome enters. Genes and drugs are binned apart, each over its own cells. Within a type: if no
more than a third of its cells are **none**, three equal-count strata (tertiles), ties kept together in the lower
stratum; otherwise **none**, and the remaining cells split at their median count into **fewer** (at or below it) and
**more** (above it). Which form applied to each type, and the boundaries it gave, are written with the hashed counts
before the draw. The two-stratum form, none against any, is reported beside it always. Every cell is binned by its
own count, positive or unlabelled, so that a stratum holds its own positives and its own unlabelled cells and an
AUPRC inside it is an AUPRC.

*The scoring.* The reading for genes and for drugs apart is the main one; the pooled reading is given beside it.
Inside each stratum of each type: the registered macro and micro AUPRC of the tested model and of every registered
baseline on the held-out set, over the same seeds; the seed mean of the model minus the best baseline, the best
baseline of a stratum being the one with the highest seed-mean score in that stratum, chosen without reference to
any model (the owner, 23 November 2026: "favor baselines is right"); `minimum_positives_to_score` applied within the stratum; the symptoms that entered,
listed, because the strata will not share one list; the 95 per cent interval of the registered paired bootstrap
over leakage groups; and the number of positives and of cells.

*What the search does and does not settle.* A cell of the released literature table with no co-mention was not
thereby unresearched: a gene pair curated from a disease synopsis has a source the text mining did not link.
Searching every cell by name and term reaches such papers where the text that can be read names both. It narrows
the difference between genes and drugs and, in the owner's words, "won't fix it": drugs are named in far more
records than most genes, a label reports an adverse event whether or not a paper studies it, and a count measures
naming and not study. That is why genes and drugs are read apart.

*It is descriptive.* It is reported in the section labelled descriptive, beside (d), (e) and item 26. It enters
neither H1 nor H2 nor P1, spends no alpha, and no interval of it is compared with a level.

*What each outcome would and would not show, stated before any is seen* (the owner, 23 November 2026: "agreed"). If the difference is
above zero in the **none** stratum, its interval excluding zero, the model's advantage over the baselines is not
confined to pairs the searched literature names together; that is evidence against "it reproduces well-studied
links only", in the sense this count measures. It does not show that those pairs were unstudied, that the graph's
edges were free of the research behind them, or that the model would have found a pair before it was recorded. If
the difference is above zero in the highest stratum and its interval covers zero in **none**, that is what
reproduction of well-studied links would look like, and also what a real advantage looks like in a stratum with too
few positives to resolve it; the number of positives and the interval's width are reported so a reader can judge. A
trend across strata is a description: the strata differ in their share of positives, so AUPRC values are not
compared between strata, only the model-minus-baseline difference inside each. Neither outcome is a test at a
level, and neither confirms nor withdraws H1.

**h. Not claimed.** Hypothesis mining is not claimed (the owner, 23 November 2026: "Not claimed for now. Will need
separate experiment with different lockbox draw, etc and will only validate the method not the model."). Causation
is not claimed. Neither is registered here.

**What this item supersedes in the opening of this file, which is kept as the record.** The line "Primary
hypothesis: see experiment_design.md section 6.5 (equifinality independence and convergence indices; sufficiency
test by module ablation)" is superseded by (a), (b) and (e). The "Primary endpoint" lines beneath it were already
superseded and are named here so that the opening is read whole: the "pathway-wise split" by the confirmatory
specification of 8 October 2026, under which it "becomes a secondary reading on the development set", and then by
item 25; the "relational GNN with sigmoid head" as a comparator by the same specification, the sigmoid head being
dropped afterwards and the tested family being one model since items 34b and 34c; "minimum difference 0.05" by the
passage headed "Superseded on the decision rule"; and "five seeds by five folds" by the single held-out set scored
once over seeds 0 to 4.

**What this item changes in the registration, and what it does not.** It states the claim the registered test tests
and what is not claimed, makes the equifinality indices descriptive only, and adds two descriptive readings, (d)
and (g). It changes no registered rule: `configs/registered_rules.json` holds the same twelve rules, so the commit
that registers this item carries no `Amends:` trailer. It is outcome-blind: no held-out set has been drawn, decision
1.1 being open, so no confirmatory result existed to see. It leaves open the values `[P 20]` to `[P 23]`,
and decision 5.2 (whether P1 is primary at all) as it was. No time split is registered or held open. The
search of (g) is owed after the rebuild and before the draw.
```

### 12.4 Row 9.131 of `docs/open_decisions.md`: the replacements

Line 251. Unchanged from section 11.2: the row says a pair is dated by "the earliest record its literature search
returns", which holds under the full-text design, so nothing in it needed to change. Apply by uniquely-anchored
replacement, not by rewriting the row. Rechecked by script for this section.

**Replacement 1** (1195 characters added). Anchor:

```
and when a pair was established does not enter it (the owner: "when the drug-indication pair was established is irrelevant").
```

New text:

```
and when a pair was established does not enter it (the owner: "when the drug-indication pair was established is irrelevant"). **Reversed by the owner, 23 November 2026:** "I actually disagree that when it was established is irrelevant because that is highly correlated to the type and amount of research available for the pair". So the sentence before this addition no longer stands: when a pair was established bears on the test. On how it enters, the owner, the same day: "I was just thinking separate reporting. Thin evidence but cheap to do". On what dates a pair, the owner asked "Why not go by earlier if fda and first paper publish date?"; the approval half was set aside on the reply that an approval dates only the events on the original label, and the owner approved the rest as the rule ("yes send it to fable"): a pair's date is the publication year of the earliest record its literature search returns, for genes and drugs alike. So the date enters as a descriptive reading reported apart, outside the tested family, and no time split is registered, now or as an open rule (the owner, of keeping one open: "4 strike"); `docs/experiment_design.md` A5 names a time split as one of the "mandatory parts of the primary analysis", and the registration's confirmatory specification of 8 October 2026 carried none.
```

**Replacement 2** (1187 characters added). Anchor:

```
what the exam claims for it is that its modules recover true hypotheses the model never trained on.
```

New text:

```
what the exam claims for it is that its modules recover true hypotheses the model never trained on. **Not claimed for now (the owner, 23 November 2026): the exam claims neither hypothesis mining nor the recovery of causal links.** On the hypothesis-mining framing: "I like that framing but I think it requires a much higher burden of proof than current data can show". Asked whether the registration should claim the recovery of held-out causal links, with hypothesis mining as its stated use: "1 I don't think the current experiment can truly show it 2 yes". Asked whether "it" meant hypothesis mining or the recovery of held-out causal links itself: "I meant both". Asked whether this addition should say the ruling of 13 November 2026 "no longer stands", or that it is "not claimed for now": "Not claimed for now. Will need separate experiment with different lockbox draw, etc and will only validate the method not the model." So the ruling of 13 November 2026 that "the qualifying exam claims hypothesis mining, by the recovery of untrained true causal hypotheses" is not claimed for now, and the sentence after this addition that "the registered confirmatory score already measures that recovery" does not stand for the current experiment: the owner holds that it can show neither.
```

**Replacement 3** (173 characters added). Anchor:

```
ruled 13 Nov: the objective and (a)-(d); the fallback's test (recovery of untrained true hypotheses); the qualifying exam claims that recovery for causal hypotheses, treatment hypotheses the extension; open: STAR\*D and CATIE access through a faculty lead recipient, the unestablished access terms |
```

New text:

```
ruled 13 Nov: the objective and (a)-(d); 23 Nov, the owner: hypothesis mining and the recovery of causal hypotheses are not claimed for now and need a separate experiment with its own held-out draw; the date a pair was established is not irrelevant and is reported apart, descriptively, dated by the earliest record of the pair's literature search; open: that separate experiment; STAR\*D and CATIE access through a faculty lead recipient, the unestablished access terms |
```

Applied together at `64d0ded` the row is 10,499 characters (it was 7,944), its `**` markers pair (26 of them), and it is under the 19,000 ceiling of `tests/test_decision_log_integrity.py`. Each anchor occurs exactly once in the row. Checked by script; nothing was written to the repository.

After the row is committed, the generated pages go in their own commit, and
`tests/test_study_sheet_diagrams_current.py` will name any diagram tied to the row.

### 12.5 Not checked for this section

- **`[P 22]`:** that an unfielded Europe PMC query searches the full text of records that have it, and how a query
  restricts a term to title and abstract or to MeSH. I ran one unfielded query and did not read the syntax
  reference, which is on the `europepmc.org` website the project does not read.
- **Whether full text of digitised pre-1966 records is searchable text** or page images only.
- **The cell count** (`data/processed` is empty) and so the real request total and the share of empty cells.
- **How well the gene-symbol rule holds in full text**, where a short symbol meets far more accidental matches than
  in an abstract. Not measured.
- No test, generator or cell query was run, and nothing in the repository was changed. The row's length and marker
  pairing were checked by script on the row as it would stand.

---

## 13. Insert-ready text after the owner's answers on 12.1

One clean copy of item 38 with the owner's answers of 23 November 2026 on section 12.1 applied, including the later
"For it being symmetric: I meant between PMC and PubMed / follow my rule on preprints, 10 second pace". It
supersedes section 12, which stays as the record. Read at `main` = `64d0ded`; nothing has been applied.

### Marks that remain

| mark | where | what it waits on |
|---|---|---|
| `(session's reading of the owner's answer)`, first | (g), "Full text is sought elsewhere too" | the owner confirming how "seek to find it elsewhere too" is read: the open location Europe PMC's record lists, for records whose title or abstract names the perturbation |
| `(session's reading of the owner's answer)`, second | (g), "A second reading on titles and abstracts alone" | the owner confirming how "then allow abstracts also to mitigate a little" is read: a second, sensitivity reading on title-and-abstract matches alone |
| `[P 20]` | (g) | the last publication date of the search |
| `[P 21]` | (g) | the list of ambiguous gene symbols |
| `[P 22]` | (g) | the Europe PMC query syntax confining a match to title and abstract, and to the body without references |
| `[P 23]` | (g) | the measured shares of counted records matched on title or abstract, on full text, and on both, with the preprint share beside it |
| `[P 24]` | (g) | the number of records an open copy is sought for elsewhere, measured before the fetching starts |

No `[OWNER: ...]` gap remains: symmetry, preprints and the request pace are answered and quoted. No "(unconfirmed)"
mark and no `[R n]` appears. No value in `configs/registered_rules.json` changes, so no `Amends:` trailer.

Checked by script over the text itself, at `64d0ded`: decisions 1.1, 5.2, 9.131, 9.134; items 18, 25, 26, 32a, 33,
34, 34b, 34c; and eleven tracked paths, `experiments/read_public_page.py` now among them. The owner's rule on
preprints is quoted from `CLAUDE.md` as it stands.

### 13.1 What I found, with what was read

**Reference lists can be excluded.** Europe PMC's REST service lists its searchable fields
(`www.ebi.ac.uk/europepmc/webservices/rest/fields`, read 23 November 2026): among 143 are `TITLE_ABS`, `BODY`, `REF`,
`BACK_NOREF`, `INTRO`, `METHODS`, `RESULTS`, `DISCUSS`, `FIG` and `TABLE`. Its providers say full text "enables
advanced search options, for example limiting search to specific sections of the preprint, such as Figures or
Methods" (Europe PMC in 2023; according to PubMed, [DOI](https://doi.org/10.1093/nar/gkad1085)). I checked it on one
pair, a drug and one construct term among PubMed records: an unconfined query returned 3,402 records; confined to
title and abstract, 327; to the body, 2,438; to the reference lists, 1,833. So an unconfined query does count
reference lists, and they would have inflated the count heavily. The text confines the full-text match to the body.
What I did not read is the definition of each field (whether `BODY` holds figure legends and tables, for
instance): the syntax reference is on the `europepmc.org` website, which the project does not read. That is
`[P 22]`.

**What "PMC" covers.** Every PubMed record with full text in Europe PMC is a PMC record (11,448,952 with the PMC
flag against 11,448,852 with full text an hour earlier; the difference is the index moving). Beyond PMC, Europe
PMC's full-text index holds 77,481 preprints with full text and about a million records from outside PubMed. The
text says so and searches, of these, only the preprints the owner's rule admits.

**Preprints.** Europe PMC holds 1,294,128 preprint records, 456,808 of them linked to a published version; 327,245
were first posted between 1 May 2025 and 31 October 2026, a window of the length the rule allows. Its providers say
the link to a published version comes from "available Crossref metadata alongside an algorithm to match preprint
titles and author details", and that "it may not be possible to make this connection" where titles or authors
change. The text quotes that and states the two errors it leaves.

**Unpaywall's terms and licence: unverified, and its API is not needed.**
- Routes tried today, all with `experiments/read_public_page.py`: `unpaywall.org/products/api`,
  `/legal/terms-of-service`, `/faq`, `/data-format` and `/api/v2` each returned a script-rendered shell with no
  text (not a refusal). `support.unpaywall.org/support/solutions/articles/44001900286`, now part of OpenAlex's help
  centre, was read: "In late 2025 we moved Unpaywall onto the OpenAlex database", and its API address takes an
  e-mail parameter; it carries no licence sentence. Two `docs.openalex.org` pages carry none either. One web search
  found no official statement; a third-party listing gives CC0 and 100,000 calls a day, which I do not rely on.
- So I could not verify the licence in even one official place. For the owner to open: `unpaywall.org/legal/terms-of-service`
  and `unpaywall.org/products/api`.
- Its API also cannot be used under the project's rules as they stand: the address must carry an e-mail address,
  which `experiments/read_public_page.py` refuses and which `CLAUDE.md` bars for anything of the owner's.
- It is not needed. Europe PMC's own record already lists the open location: one record read today (PMID 38409802,
  not in PMC) carries a link marked "Open access", site "Unpaywall", to the publisher's PDF. Europe PMC's providers:
  "Where full text is not available in Europe PMC, links to free full text for over 13 million publications can be
  accessed via Unpaywall." The text therefore takes the location from Europe PMC, whose terms the repository
  already holds, and makes no request to Unpaywall.

**The added cost of seeking elsewhere, and the whole duration at 10 seconds.**
- An open copy can be sought only for a record that is already known to bear on a perturbation, and without indexed
  full text the only way to know is its title or abstract naming the perturbation. For one much-studied drug
  today: 19,709 PubMed records name it in title or abstract, 16,993 of them have no PMC full text, and 1,980 of
  those have a free full text elsewhere by Europe PMC's flag. One copy, once read, serves all of that
  perturbation's cells.
- I cannot total that over about 1,636 perturbations without the table. As an order of magnitude only, on the guess
  that drugs average a quarter of that drug's figure and genes a few dozen each: 100,000 to 300,000 copies. The
  text makes the real number `[P 24]`, measured by one count request per perturbation (about 4.5 hours) before any
  copy is fetched, so the owner can see it before the fetching starts.
- Listing the open locations takes a few thousand further requests to Europe PMC, under half a day. Fetching the
  copies is the cost: they sit on publishers' and repositories' hosts, each with its own robots file, and many will
  refuse. At 10 seconds a copy, 100,000 to 300,000 copies is 12 to 35 days, and it can run beside the Europe PMC
  requests because the hosts differ.
- Europe PMC itself, for about 68,700 cells: three to four requests a cell (the main count with its earliest record;
  the title-and-abstract count with its earliest record; the body count for the flags; the preprint share), so
  about 206,000 to 275,000 requests, 24 to 32 days of continuous running at 10 seconds. PubMed's metadata is a few
  hundred batched requests.
- So the search as now specified is about a month of unattended running, possibly more, before the draw. That is a
  consequence the owner should see stated: the draw of decision 1.1 waits on it.

**For the session, not for item 38:** `experiments/fetch_record_identifier_crosswalk.py` pauses 1 second between
requests to the same host (`PAUSE_SECONDS = 1.0`), faster than the 10-second delay the owner has now ruled. Its
docstring notes the delay. Bringing it into line is a code change with its comments, for a commit of its own.

### 13.2 What I decided in applying the answers, beyond the two marked readings

1. **A record counts when both names are in its title and abstract, or both are in its body.** A record with the
   perturbation only in the abstract and the symptom only in the body is not counted. That keeps the two flags
   independent and the rule symmetric; it loses a few records.
2. **A copy found elsewhere sets the same full-text flag as PMC's**, with its source recorded so the two can be
   reported apart. The owner's symmetry is "between PMC and PubMed"; copies from elsewhere sit on the PMC side.
3. **The second reading recuts its own strata and eras** on its own counts and dates, by the same rules.
4. **The 18 months are counted back from `[P 20]`**, the search's last publication date, as the coordinator's
   message has it.

### 13.3 Item 38

Insert after item 37's closing paragraph (ending "Decision 9.132 holds that list in one place.") and before the
file's last paragraph ("To fill in: ..."). Lines 7 to 12 of the file are not edited. The fence is not part of the
text.

```
Amendment, 23 November 2026 (second), written before any lockbox run and before the held-out set has been drawn
(decision 1.1 is open).

**38. The primary claim is held-out prediction: the registered model predicts the labelled symptom associations of
perturbations held out by leakage group better than the registered baselines, given current curated physiology.
Hypothesis mining and causation are not claimed. The equifinality indices are descriptive only** (the owner, 23 November 2026, of this
heading and of (a): "wording accepted"). Decision 9.131 recorded on 13 November 2026 that the exam claims hypothesis mining, by the recovery of
untrained true causal hypotheses. That ruling never reached this document, and on 23 November 2026 the owner set it
aside for the current experiment: "I like that framing but I think it requires a much higher burden of proof than
current data can show"; asked whether the current experiment can show hypothesis mining or the recovery of held-out
causal links, "I don't think the current experiment can truly show it", meaning "both"; and of the ruling itself,
"Not claimed for now. Will need separate experiment with different lockbox draw, etc and will only validate the
method not the model." Until today this document's opening still named the equifinality indices as the primary
hypothesis.

**a. The claim.** For perturbations held out of training whole (genes by the registered disease-cluster grouping,
drugs by item 25's target rule), the registered model ranks the labelled perturbation-symptom pairs above the
unlabelled ones, within each symptom (macro) and pooled (micro), better than the best of the six registered
baselines. "Given current curated physiology" is part of the claim: the model reads a graph built from today's
curated resources, (c). The claim is about labels. A label is a recorded association between a perturbation and a
symptom: a symptom annotated to a disease a gene is recorded as causing, or an adverse event on a drug's label.
**`induces` is the name of the relation those labels are filed under. It is not an assertion that the perturbation
causes the symptom**, and nothing in this registration tests that it does. Nor is the claim that the model finds
links before they are known: every held-out label was already recorded when the model was built.

**b. The test is the confirmatory test already registered, unchanged.** H1 as it stands is the test of the claim:
the macro, micro and both within-strata readings of the tested model minus the best registered baseline of each
reading, above zero on the held-out set, decided by the paired interval with no magnitude floor at the registered
level (`configs/registered_rules.json`; items 18, 25, 33 and 34). The baselines are the six
`experiments/score_confirmatory.py` holds: popularity, degree_popularity, the two per-type baselines of item 32a,
the random walk with restart and TransE. H2, read after H1 as item 18 registers, says whether the content of the
graph carries the prediction, and not its degree sequence alone: the model on the real graph against the same model
on a graph rewired within each relation. P1 follows as registered. This item adds no reading to the tested family,
removes none, and changes no model, split, threshold or level.

**c. What "held out" covers, and what it does not** (confirmed by the owner, 23 November 2026: "right"). It covers
the labels: no label of a held-out perturbation enters training, and the leakage groups keep the same pair from
arriving through a second label source or a drug sharing a target. It does not cover the graph. The graph is built
from curated resources and this project's quoted rows over every perturbation, before the held-out set is drawn; no
edge carries a date, and nothing restricts the graph to what was known before a pair was recorded. So a held-out
pair can be predicted because the edges encode the research that established it. H2 says whether the graph's
content carries the prediction; it does not say whether that content is independent of the pair.

**d. Separate reporting by when a pair was first reported: a descriptive reading** (the owner, 23 November 2026: "I
actually disagree that when it was established is irrelevant because that is highly correlated to the type and
amount of research available for the pair"; on how it should enter: "I was just thinking separate reporting. Thin
evidence but cheap to do"; and on what dates a pair: "Why not go by earlier if fda and first paper publish date?",
of which the first-paper half is the rule, approved by the owner the same day, and the approval half is not used,
for the reason given below). Decision 9.131 had recorded the owner on drug-relief hypotheses: "when the
drug-indication pair was established is irrelevant"; this reverses it.

*It is not a time split.* The model is the registered model, trained on the pairs of every era. The reading shows
whether the model-minus-baseline difference on the held-out set sits mainly in pairs reported early. It cannot show
that the model would have predicted a pair before it was reported: the model has seen pairs of the same era in
training, and the graph it reads is today's, (c). `docs/experiment_design.md` A5 calls a time split one of the
"mandatory parts of the primary analysis"; this registration carries none, registers none for later, and this
reading is not one.

*A pair's date is the publication year of the earliest record the search of (g) counts for its cell*, for genes
and drugs alike, the year being read from that record's PubMed metadata. It is a by-product of the search of (g) and
needs no curation. A cell for which the search counts no record has no date. The dates are hashed and committed
with the counts of (g), before the draw.

*Why a drug's approval year is not used.* An approval dates the events on the original label and not a pair, and
papers on a drug's adverse effects mostly follow its approval, so the earlier of the two would nearly always be the
approval year. No approval date is read, for the main reading or beside it.

*Its weaknesses, stated.* First, the earliest record that names a perturbation and a symptom together is not
necessarily a report that one is associated with the other: for a drug it is often a paper on the symptom as the
drug's indication, or on the symptom in the treated disease, and for a gene it may be a record that names the
symptom in passing. The date is therefore the earliest co-mention, and is at or before the first report, by an
amount the read sample of (g) measures. Second, the text that can be searched is uneven over time, (g): full text is
read for about half of the records of the last decade and for a small share of those before 2006, so an older
record is found only if its title or abstract names the pair, and the earliest record found may be later than the
earliest that exists; the eras are therefore also reported from title-and-abstract matches alone, (g). Third, early literature is thinly indexed at all: the National Library of Medicine states that
"MEDLINE includes literature published from 1966 to present, and selected coverage of literature prior to that
period", that its records for 1946 through 1965 lack abstracts and "the absence of abstracts affects subject
retrieval", and it holds nothing earlier (both pages read 23 November 2026). The second and third bear on the older
drugs more than on the genes.

*The registered gene date is reported beside it, not replaced.* The `time_split` rule of `configs/evaluation.yaml`
(`publication_of_cited_reference_else_biocuration`) dates a gene pair by the publication the annotation cites and
otherwise by the date of biocuration. Most dated gene pairs carry the biocuration date, which is when the pair was
written into the ontology and not when it was reported, and none precedes 2009 (on release v0.4, 928 of the 1,180
dated gene rows, with 1,854 of 3,034 gene rows undated). So that date mostly records the ontology's curation. The
gene reading is given under both dates, and the first-record date is the one the eras below are cut on.

*The eras.* Genes and drugs are read apart, each on its own cuts, because their literatures are of different ages.
Within a type the eras are the thirds of the first-record year over that type's dated labelled pairs in the whole
table, ties kept in the earlier third; the two boundary years are written with the hashed dates before the draw and
no outcome enters them. Each type is also reported two-way at the end of 2015, the cut `configs/evaluation.yaml` has
held since October 2026, so that one cut is common to both types and to the registered gene date. The cuts are not
moved after the draw.

*A cell with no record is a stratum of its own and is never dropped.* These are the cells for which the search counted
no record, so among positives the undated stratum is the **none** stratum of (g): the
two readings share that stratum and differ only in how they divide the rest.

*How it is scored.* Only a labelled pair is read by its date here: an unlabelled cell may have a first record too,
but a date says when a pair was reported, and an unlabelled pair was not. Each era's positives are scored against
the same unlabelled cells of the held-out set, for the model and the baselines alike; the reading is the
model-minus-best-baseline difference for that era's positives, and AUPRC values are not compared between eras, since
they move with the number of positives alone (the owner, 23 November 2026: "within era makes sense"). `minimum_positives_to_score` applies to an era's
positives per symptom. Intervals are the registered paired bootstrap over leakage groups, at 95 per cent.

*It is reported beside (g) and not crossed with it.* A pair's first-record year and the number of records on it come
from the same search and are correlated (on the released literature table: Spearman -0.62, release v0.4, measured 23
November 2026), so the two readings overlap and are not two independent lines of evidence. They are not crossed,
because the cells would be too thin to read.

*It is descriptive and spends no alpha.* It enters neither H1 nor H2 nor P1, is reported in the section labelled
descriptive beside (e), (g) and item 26, and no interval of it is compared with a level. A difference confined to
the early eras would be what reproduction of long-reported pairs looks like, and also what small late strata look
like; a difference present in the late eras would say the advantage is not confined to long-reported pairs, and
would not say the model predicts ahead of the field.

**e. The equifinality indices are descriptive only** (the owner, 23 November 2026: "e yes. Make them descriptive
only"). The independence index, the convergence index and the sufficiency test by module ablation of
`docs/experiment_design.md` section 6.5 are reported in their own section labelled descriptive, beside the nosology
readout of item 26 and under the same bound: they enter neither H1 nor H2 nor P1 and take no part in the test
sequence. The expectations section 6.5 states per symptom are kept as stated in advance and are compared with what
is found; neither outcome is a test at a level (the owner, 23 November 2026: "good").

**f. Relief is not trained and nothing is claimed for it.** The `relieves` relation is not trained by the
registered model, and no route to predicting what a drug relieves is built or validated (decision 9.131). Nothing
about it is registered here.

**g. A descriptive reading by the research available on the pair: every cell is searched first** (the owner, 23
November 2026, asked "Do you want the per-pair research stratum registered as a descriptive reading?": "2 yes"; on
its measure: "research stratum: each cell has to first be exhaustively searched for first, which should help
alleviate the drug vs gene split though it won't fix it"; and on what that search is: "I meant a fable pass
instructed to be exhaustive"). It answers the owner's objection that when a pair was established "is highly
correlated to the type and amount of research available for the pair", for the amount.

*Who searches, and what.* A research pass on Fable, instructed to be exhaustive, searches every cell of the scored
table: every perturbation of the evidence table against every scored symptom construct, labelled or not, held out
or not. Under decision 9.134 a count or a date for a held-out cell may be collected; none, for any cell, enters
training, a constraint, a loss, a prior or the label selection. They are read by this reading and by (d) alone. The
search draws no sample. It runs after the evidence table is rebuilt and before the draw of decision 1.1, and its
output is hashed and committed before the draw, so that neither the counts, the dates nor the strata can follow the
held-out set or any score (the owner, 23 November 2026: "correct").

*Where, and what counts* (the owner, 23 November 2026: "pubmed should only be used to get meta data then find full
text"; and, of the two sides: "as long as it's symmetric", "I meant between PMC and PubMed"). The two sides are
PubMed, for a record's title and abstract, and PubMed Central (PMC), for its full text. Both are searched through
Europe PMC's REST search on `www.ebi.ac.uk`, which holds PubMed's records and indexes PMC's full text: of the
41,410,345 PubMed records it returned on 23 November 2026, the 11,448,852 with full text were all PMC records.
Beyond PMC, its full-text index holds the full text of some preprints (77,481 records) and of about a million
records from outside PubMed; of these only the preprints the next paragraph admits are searched. Neither side has
precedence: every record is searched on its title and abstract, and every record with full text is also searched
on the body of that full text, by one rule for genes and drugs and for every period. A record carries two flags:
**matched on title or abstract**, when its title or abstract names the perturbation and a term of the construct;
and **matched on full text**, when the body of its full text does. A record counts for a cell when either flag is
set. The body is the body: a match in a reference list does not count, since a paper that only cites a title naming
the pair has not named it. Europe PMC's search has separate fields for a record's title and abstract, its body and
its references (read from the service's own list of fields, 23 November 2026), so the match can be confined that
way; on one pair an unconfined query returned 3,402 records where the body returned 2,438 and the reference lists
1,833. PubMed supplies each counted record's metadata, its identifier and its publication date, and nothing else.
Requests to Europe PMC's service are spaced 10 seconds apart, the delay the robots file of `www.ebi.ac.uk` states
for every reader (the owner, 23 November 2026: "10 second pace"). The text-mined count of the released literature
table (`data/releases/v0.4/literature/literature_reports.parquet`, distinct `pmid` per cell, as
`experiments/rekey_literature_to_fine.py` re-keys it) is kept beside the search's count and does not replace it.

*Preprints follow the project's rule on papers with no peer review* (the owner, 23 November 2026: "follow my rule on
preprints"; the rule, 27 October 2026: "No peer review means toss the paper unless it's recent then just mark it for
follow up", recent being 18 months). A preprint has no PubMed record, so its metadata, its posting date and its
link to a published version are read from Europe PMC's preprint records. A preprint counts for a cell only if it
was posted within the 18 months before the search's last publication date `[P 20]` and Europe PMC links it to no
published version; it is then flagged "not peer reviewed", and the share of a cell's counted records that are such
preprints is reported beside `[P 23]`. A preprint posted earlier than that with no published version is not
counted. Where a published version exists, that record is counted, once, and the preprint is not. Europe PMC makes
the link from Crossref metadata and by matching titles and authors, and says of it that "where authors and/or
article titles change between preprint and journal publication, it may not be possible to make this connection"
(Europe PMC in 2023, Nucleic Acids Research, doi 10.1093/nar/gkad1085); so a few published papers will be counted
a second time as recent preprints, and a few old preprints with an unlinked published version will be left out.

*Full text is sought elsewhere too* (the owner, 23 November 2026: "seek to find it elsewhere too"). Where PMC holds
no full text of a record, a legitimate open copy is sought (session's reading of the owner's answer): the open location
Europe PMC's own record lists for it, which is where it passes on what Unpaywall knows, whether that is a
publisher's open version or a repository. No request is made to Unpaywall itself. The records it is sought for are
those whose title or abstract names the perturbation, since no other record without indexed full text can be known
to bear on a cell; their number is measured before the fetching starts `[P 24]`. Each copy is read with
`experiments/read_public_page.py`, under the rules that hold everywhere: the site's robots file is read first and a
disallowed copy is left unread, a check that the visitor is human or a login is a refusal, and a copy behind a
paywall is not read by any other route. A copy that is refused or cannot be read is recorded as such with the
reason, and the record then stands on its title and abstract. A copy that is read is searched by the same terms in
its body, references left out, and sets the full-text flag, with where it was read recorded beside it, so that
full text from PMC and full text from elsewhere can be told apart in every share reported.

*One count.* A cell's count is the number of records counted for it under that rule, on one scale for every cell,
and it is the count the strata use. A cell is **none** when no record counts.

*The limit of the text that can be read, stated and measured.* Full text can be found for a part of PubMed's
records only, and the part differs by period. Europe PMC's providers wrote that "As of 15 September 2023, Europe PMC
has indexed over 42 million abstracts and over 9 million full text articles" (Europe PMC in 2023, Nucleic Acids
Research, doi 10.1093/nar/gkad1085). Its search service, asked on 23 November 2026, returned 41,410,345 PubMed
records, 11,448,852 of them with full text (28 per cent): 17 per cent of those published up to 1965, 6 per cent for
1966 to 1989, 7 per cent for 1990 to 2005, 26 per cent for 2006 to 2015 and 50 per cent for 2016 onward. Copies
found elsewhere add to these shares by an amount not yet measured. A record with full text can match on a mention
anywhere in its body, and a record without it only on its title and abstract, so the count favours cells whose
literature is recent and open. This is not corrected. It is reported, from the two flags: for every research
stratum and every era of (d), per type, the share of counted records matched on title or abstract, the share
matched on full text, and the share matched on both `[P 23]`.

*A second reading on titles and abstracts alone* (the owner, 23 November 2026: "then allow abstracts also to
mitigate a little"). Beside the main reading, the strata of this sub-item and the eras of (d) are reported a second
time with a record counted only when it is matched on title or abstract (session's reading of the owner's answer). That
reading treats every record alike whether or not its full text exists, so it does not favour recent and open
literature; it finds fewer records and misses what only a paper's body says. Its strata and its eras are cut by the
same rules on its own counts and dates, written with the hashed output before the draw. It is a sensitivity
reading, descriptive like the main one.

*How a query is built, per cell* (the owner, 23 November 2026: "yes"). The perturbation's names AND the construct's terms, with a
fixed last publication date `[P 20]` so a count can be reproduced. A gene: its HGNC approved symbol and approved
name, from the HGNC set `scripts/fetch_raw_sources.sh` pins; a symbol that is also a common
word, or is one or two characters long, is searched by its approved name alone, on a list written by rule before
the run and not edited after counts are seen `[P 21]`. A drug: its name in the evidence table and the international
nonproprietary and United States adopted names ChEMBL lists for it, with the corrections of
`configs/sider_drug_name_corrections.csv`; trade names and research codes are not searched. A construct: the
`hpo_names` and `meddra_preferred_terms` of its row in `docs/symptom_crosswalk_fine.csv`
(`docs/symptom_crosswalk.csv` where a coarse construct is scored), each as a phrase, or its `mesh_descriptors` as MeSH
headings where the row has any; a descriptor the row marks `diagnosis` is left out. How the query confines names and terms to the title
and abstract, and to the body without the references, in Europe PMC's syntax is fixed and verified before the first
request `[P 22]`. The query string of every cell is written to the output
with its counts, the time of each request and the first identifiers returned, so that any count can be checked by
reading. A construct with no searchable term is left out of this reading and named.

*The earliest record.* For every cell with a counted record, the search also keeps the identifier of the earliest
one, its two flags, and its publication year from PubMed's metadata, which is the date (d) reads; and the same for
the earliest record matched on title or abstract, which dates the second reading. The search service returns a
count and the earliest record in one request when the results are ordered by publication date (checked on one
query, 23 November 2026).

*Being exhaustive.* A failed source is not a finished search: a request that fails or is refused is repeated and, if
it still fails, the cell is recorded as not searched with the reason, never as zero. The pass reports the cells it
could not search, and the reading is not run while any remain unexplained.

*What a count and a date mean, checked by reading* (the owner, 23 November 2026: "20 per stratum is fine, classes
and limit ok"). A count says a record names the perturbation and a term of the construct together; it does not say
the record studied the pair, and the earliest such record is not necessarily a report of the association. So 20
labelled cells per research stratum, per era and per type, drawn by a seeded rule from development perturbations
only after the held-out set is fixed (decision 9.134), are read by the pass; where a stratum holds fewer than 20
labelled development cells, all of them are read and the number is reported. For each cell the earliest counted
record is read, whichever flag it carries, and put in one of three classes, defined here: **reports the
association**, when the record states that the gene's variant or loss, or the drug, was observed with the symptom
as its effect, in people or in an animal; **names both, otherwise**, when the symptom is the drug's indication,
belongs to the treated or studied disease, is denied, or is mentioned in passing; **wrong entity**, when the name
matched something that is not the perturbation or the term something that is not the construct. Where the earliest
counted record is not of the first class, the later counted records are read in order of date, up to the fifth,
until one is. Reported per stratum and per era: the number of cells read, the share in each class, and, where a
later record was the first to report the association, by how many years the earliest record preceded it. The strata
and the dates are not changed by what is read.

*The strata* (the owner, 23 November 2026: "median split on nonzero cells makes sense"). Fixed here as a rule on the
counts, which no outcome enters. Genes and drugs are binned apart, each over its own cells. Within a type: if no
more than a third of its cells are **none**, three equal-count strata (tertiles), ties kept together in the lower
stratum; otherwise **none**, and the remaining cells split at their median count into **fewer** (at or below it) and
**more** (above it). Which form applied to each type, and the boundaries it gave, are written with the hashed counts
before the draw. The two-stratum form, none against any, is reported beside it always. Every cell is binned by its
own count, positive or unlabelled, so that a stratum holds its own positives and its own unlabelled cells and an
AUPRC inside it is an AUPRC.

*The scoring.* The reading for genes and for drugs apart is the main one; the pooled reading is given beside it.
Inside each stratum of each type: the registered macro and micro AUPRC of the tested model and of every registered
baseline on the held-out set, over the same seeds; the seed mean of the model minus the best baseline, the best
baseline of a stratum being the one with the highest seed-mean score in that stratum, chosen without reference to
any model (the owner, 23 November 2026: "favor baselines is right"); `minimum_positives_to_score` applied within the stratum; the symptoms that entered,
listed, because the strata will not share one list; the 95 per cent interval of the registered paired bootstrap
over leakage groups; and the number of positives and of cells.

*What the search does and does not settle.* A cell of the released literature table with no co-mention was not
thereby unresearched: a gene pair curated from a disease synopsis has a source the text mining did not link.
Searching every cell by name and term reaches such papers where the text that can be read names both. It narrows
the difference between genes and drugs and, in the owner's words, "won't fix it": drugs are named in far more
records than most genes, a label reports an adverse event whether or not a paper studies it, and a count measures
naming and not study. That is why genes and drugs are read apart.

*It is descriptive.* It is reported in the section labelled descriptive, beside (d), (e) and item 26. It enters
neither H1 nor H2 nor P1, spends no alpha, and no interval of it is compared with a level.

*What each outcome would and would not show, stated before any is seen* (the owner, 23 November 2026: "agreed"). If the difference is
above zero in the **none** stratum, its interval excluding zero, the model's advantage over the baselines is not
confined to pairs the searched literature names together; that is evidence against "it reproduces well-studied
links only", in the sense this count measures. It does not show that those pairs were unstudied, that the graph's
edges were free of the research behind them, or that the model would have found a pair before it was recorded. If
the difference is above zero in the highest stratum and its interval covers zero in **none**, that is what
reproduction of well-studied links would look like, and also what a real advantage looks like in a stratum with too
few positives to resolve it; the number of positives and the interval's width are reported so a reader can judge. A
trend across strata is a description: the strata differ in their share of positives, so AUPRC values are not
compared between strata, only the model-minus-baseline difference inside each. Neither outcome is a test at a
level, and neither confirms nor withdraws H1.

**h. Not claimed.** Hypothesis mining is not claimed (the owner, 23 November 2026: "Not claimed for now. Will need
separate experiment with different lockbox draw, etc and will only validate the method not the model."). Causation
is not claimed. Neither is registered here.

**What this item supersedes in the opening of this file, which is kept as the record.** The line "Primary
hypothesis: see experiment_design.md section 6.5 (equifinality independence and convergence indices; sufficiency
test by module ablation)" is superseded by (a), (b) and (e). The "Primary endpoint" lines beneath it were already
superseded and are named here so that the opening is read whole: the "pathway-wise split" by the confirmatory
specification of 8 October 2026, under which it "becomes a secondary reading on the development set", and then by
item 25; the "relational GNN with sigmoid head" as a comparator by the same specification, the sigmoid head being
dropped afterwards and the tested family being one model since items 34b and 34c; "minimum difference 0.05" by the
passage headed "Superseded on the decision rule"; and "five seeds by five folds" by the single held-out set scored
once over seeds 0 to 4.

**What this item changes in the registration, and what it does not.** It states the claim the registered test tests
and what is not claimed, makes the equifinality indices descriptive only, and adds two descriptive readings, (d)
and (g). It changes no registered rule: `configs/registered_rules.json` holds the same twelve rules, so the commit
that registers this item carries no `Amends:` trailer. It is outcome-blind: no held-out set has been drawn, decision
1.1 being open, so no confirmatory result existed to see. It leaves open the values `[P 20]` to `[P 24]`,
and decision 5.2 (whether P1 is primary at all) as it was. No time split is registered or held open. The
search of (g) is owed after the rebuild and before the draw.
```

### 13.4 Row 9.131 of `docs/open_decisions.md`

Unchanged: the three replacements of section 12.4 stand as written, since the row says only that a pair is dated by
"the earliest record its literature search returns". Rechecked by script: 10,499 characters with all three applied,
`**` markers paired, under the 19,000 ceiling.

### 13.5 Not checked for this section

- **The definitions of Europe PMC's fields** (`[P 22]`), and whether full text read from a publisher's PDF can be
  split reliably into body and references by a script. The second is a real risk for the copies found elsewhere:
  PMC's full text is structured, a PDF is not.
- **Unpaywall's licence and terms**: unverified, routes listed in 13.1.
- **`[P 24]`**: the number of copies to seek, and so the true duration. My range is a guess from one drug.
- **How many open copies will refuse the reader** (robots rules, checks that the visitor is human).
- **The cell count**, since `data/processed` is empty.
- No test, generator or cell search was run, and nothing in the repository was changed.

---

## 14. Insert-ready text: title and abstract only

One clean copy of item 38 after the owner's change of design on 23 November 2026: "Hmmm. I guess I'd rather just do
abstract and title only then / I think it has to be for every cell to mitigate bias. / Yes to reporting strata and
eras a second time but no longer relevant because that's now the only matching". It supersedes section 13, which
stays as the record. Read at `main` = `64d0ded`; nothing has been applied.

### Marks that remain

| mark | where | what it waits on |
|---|---|---|
| `[OWNER: MeSH]` | (g), "How a query is built", once | the owner choosing A or B below |
| `[P 20]` | (g) | the last publication date of the search |
| `[P 21]` | (g) | the list of ambiguous gene symbols |
| `[P 22]` | (g) | the query syntax that confines a match to title and abstract, verified before the first request |
| `[P 23]` | (g) | the measured share of counted records with no abstract, and the share that are preprints, per stratum, era and type |

Nothing else: no "(session's reading)" mark, no "(unconfirmed)" mark, no `[R n]`, and no `[P 24]` (it was the number
of open copies, gone with the open-copy search). Removed with the full text: the body and reference fields, the two
flags, the open-copy search, `experiments/read_public_page.py` as a named path, and the second reading on titles and
abstracts, which is now the only reading. No value in `configs/registered_rules.json` changes, so no `Amends:`
trailer.

**`[OWNER: MeSH]`: the two ways to fill it.** The mark sits at the end of the sentence on a construct's terms.
- **A, text only.** Delete the mark. A construct is searched by its `hpo_names` and `meddra_preferred_terms` as
  phrases in title and abstract, and by nothing else. This is the literal reading of "abstract and title only".
- **B, text or MeSH.** Replace the mark with: ", or its `mesh_descriptors` as MeSH headings where the row has any".
  This is what the owner accepted earlier ("7.4 yes"), before the change to title and abstract only.
- What turns on it: B helps exactly the records the limit below hurts. A record from before the mid-1970s usually
  has no abstract, and a MeSH heading can name the symptom where the title does not. But a MeSH heading is assigned
  by an indexer; it is a curated judgement of what a paper is about, not the authors' words, and only 13 of the 42
  fine constructs have one in the crosswalk, so B searches those 13 more deeply than the other 29. That last point
  runs against "it has to be for every cell to mitigate bias". I would choose A for that reason; it is the owner's.
- Under B the sentence "A descriptor the row marks `diagnosis` is left out" stays. Under A it can be deleted, since
  no descriptor is searched; I left it in so that the text is correct under either choice.

Checked by script over the text itself, at `64d0ded`: decisions 1.1, 5.2, 9.131, 9.134; items 18, 25, 26, 32a, 33,
34, 34b, 34c; and ten tracked paths. Row 9.131 is unchanged and rechecked: 10,499 characters with the three
replacements of section 12.4 applied, `**` markers paired, under the 19,000 ceiling.

### 14.1 The service plan, and how long it takes

About 68,700 cells (my product of two figures from the registration; `data/processed` is empty, so it is not a
table count).

**Plan 1: Europe PMC alone. Recommended.**
- One request per cell: the title-and-abstract query over PubMed records and the admitted preprints together,
  ordered by first publication date, returns the count and the earliest record. Tested today on one pair: the
  combined query is accepted (327 records) and the order is right (earliest 1970).
- About 68,700 requests at 10 seconds: 191 hours, 8 days of continuous running.
- The shares of `[P 23]` need two more count requests for each cell that has a record (how many of its records have
  no abstract; how many are preprints). If a third of cells have a record that is about 46,000 more requests, 5
  more days. Total about 13 days. If the owner would take those shares from the earliest record of each cell alone,
  which the first request already returns, the total stays at 8 days; the text as written asks for the shares over
  all counted records.
- PubMed's metadata for the earliest records is fetched in batches of up to 500 identifiers: a few hundred requests
  at most, minutes.
- Why I recommend it: fewest requests; one service and one matching rule for PubMed records and preprints, so every
  cell really is searched the same way; and every step of it was checked today.

**Plan 2: NCBI's E-utilities for PubMed records, Europe PMC for preprints only.**
- NCBI's limits, as the repository holds them from 9 November 2026 (docstring of
  `experiments/fetch_record_identifier_crosswalk.py`; not re-read today): "Make no more than 3 requests every 1
  second" and "Run retrieval scripts on weekends or between 9 pm and 5 am Eastern Time weekdays for any series of
  more than 100 requests." The 10-second delay is EBI's and does not apply to NCBI.
- One count request per cell, at least one more for each cell with a record to find its earliest record, and one
  more for the no-abstract share: about 115,000 to 140,000 requests. At the 0.4 seconds the project's count script
  already uses, 13 to 15 hours of requests, which under NCBI's hours is two or three weeknights or one weekend.
- Preprints from Europe PMC, one listing per perturbation and not per cell, matched to construct terms by the
  script: about 1,600 to 2,000 requests, 5 hours at 10 seconds.
- Elapsed: about 3 days.
- What it costs: more requests in total; two matching rules (NCBI's for records, the script's own for preprints);
  and I have not verified how `esearch` returns the oldest record of a result set, or what its title-and-abstract
  field covers.
- When it would be the better plan: if 8 to 13 days before the draw is too long, or if the owner chooses B for
  MeSH. Europe PMC's list of search fields shows no field named for MeSH (it has `KW`, which I did not test), so B
  may not be expressible there, while MeSH headings are a native search field in PubMed.

The item text below is written for Plan 1. Under Plan 2 two sentences of "*Where, and what counts*" change (the
service named, and the pace sentence gains "NCBI's service is paced by NCBI's own stated limit"), and nothing else.

**A correction to section 12.** I wrote there that one request ordered by publication date returns the earliest
record, "checked on one query". That check ordered by print publication date. On a title-and-abstract query today
the same order put two records with no print date first (a book chapter and a study guide, dated 1993 and 2024 by
their record) ahead of the true earliest, 1970. Ordered by first publication date the result is right. The text
below names that order and says why.

### 14.2 The coverage limit, measured

From Europe PMC's search service today (five count requests, saved with their hashes), PubMed records with no
abstract, against the period totals measured earlier:

| published | records | with no abstract | share |
|---|---|---|---|
| to 1965 | 2,558,398 | 2,530,968 | 98.9% |
| 1966 to 1989 | 6,585,857 | 4,117,174 | 62.5% |
| 1990 to 2005 | 7,942,208 | 1,951,668 | 24.6% |
| 2006 to 2015 | 8,714,593 | 1,350,458 | 15.5% |
| 2016 to 2026 | 15,598,466 | 1,854,291 | 11.9% |

NLM's own page says of its 1946 to 1965 records: "Lack of Abstracts When searching OLDMEDLINE citations, it is
important to remember that the absence of abstracts affects subject retrieval." The measurement shows the same
holds, less severely, well past 1965. The text states both, and what follows for the dates (an old pair is dated
late or not at all) and for the zero stratum (some old pairs sit in **none** although papers on them exist).

### 14.3 What I decided in applying this, for the session to check

1. **`[P 23]` is now the share of counted records with no abstract, with the preprint share.** The coordinator said
   to take the full-text share out; I put the no-abstract share in its place because it is the measure of this
   design's limit. It can be dropped without touching anything else.
2. **Records PubMed holds that are not journal articles** (book chapters, study guides) are counted like any other
   PubMed record. Today's check showed they exist and carry odd dates. The text does not exclude them; if the owner
   wants them out, it is one clause in "*Where, and what counts*".
3. **The earliest record is ordered by first publication date**, and its year is then read from PubMed's metadata.

### 14.4 Item 38

Insert after item 37's closing paragraph (ending "Decision 9.132 holds that list in one place.") and before the
file's last paragraph ("To fill in: ..."). Lines 7 to 12 of the file are not edited. The fence is not part of the
text.

```
Amendment, 23 November 2026 (second), written before any lockbox run and before the held-out set has been drawn
(decision 1.1 is open).

**38. The primary claim is held-out prediction: the registered model predicts the labelled symptom associations of
perturbations held out by leakage group better than the registered baselines, given current curated physiology.
Hypothesis mining and causation are not claimed. The equifinality indices are descriptive only** (the owner, 23 November 2026, of this
heading and of (a): "wording accepted"). Decision 9.131 recorded on 13 November 2026 that the exam claims hypothesis mining, by the recovery of
untrained true causal hypotheses. That ruling never reached this document, and on 23 November 2026 the owner set it
aside for the current experiment: "I like that framing but I think it requires a much higher burden of proof than
current data can show"; asked whether the current experiment can show hypothesis mining or the recovery of held-out
causal links, "I don't think the current experiment can truly show it", meaning "both"; and of the ruling itself,
"Not claimed for now. Will need separate experiment with different lockbox draw, etc and will only validate the
method not the model." Until today this document's opening still named the equifinality indices as the primary
hypothesis.

**a. The claim.** For perturbations held out of training whole (genes by the registered disease-cluster grouping,
drugs by item 25's target rule), the registered model ranks the labelled perturbation-symptom pairs above the
unlabelled ones, within each symptom (macro) and pooled (micro), better than the best of the six registered
baselines. "Given current curated physiology" is part of the claim: the model reads a graph built from today's
curated resources, (c). The claim is about labels. A label is a recorded association between a perturbation and a
symptom: a symptom annotated to a disease a gene is recorded as causing, or an adverse event on a drug's label.
**`induces` is the name of the relation those labels are filed under. It is not an assertion that the perturbation
causes the symptom**, and nothing in this registration tests that it does. Nor is the claim that the model finds
links before they are known: every held-out label was already recorded when the model was built.

**b. The test is the confirmatory test already registered, unchanged.** H1 as it stands is the test of the claim:
the macro, micro and both within-strata readings of the tested model minus the best registered baseline of each
reading, above zero on the held-out set, decided by the paired interval with no magnitude floor at the registered
level (`configs/registered_rules.json`; items 18, 25, 33 and 34). The baselines are the six
`experiments/score_confirmatory.py` holds: popularity, degree_popularity, the two per-type baselines of item 32a,
the random walk with restart and TransE. H2, read after H1 as item 18 registers, says whether the content of the
graph carries the prediction, and not its degree sequence alone: the model on the real graph against the same model
on a graph rewired within each relation. P1 follows as registered. This item adds no reading to the tested family,
removes none, and changes no model, split, threshold or level.

**c. What "held out" covers, and what it does not** (confirmed by the owner, 23 November 2026: "right"). It covers
the labels: no label of a held-out perturbation enters training, and the leakage groups keep the same pair from
arriving through a second label source or a drug sharing a target. It does not cover the graph. The graph is built
from curated resources and this project's quoted rows over every perturbation, before the held-out set is drawn; no
edge carries a date, and nothing restricts the graph to what was known before a pair was recorded. So a held-out
pair can be predicted because the edges encode the research that established it. H2 says whether the graph's
content carries the prediction; it does not say whether that content is independent of the pair.

**d. Separate reporting by when a pair was first reported: a descriptive reading** (the owner, 23 November 2026: "I
actually disagree that when it was established is irrelevant because that is highly correlated to the type and
amount of research available for the pair"; on how it should enter: "I was just thinking separate reporting. Thin
evidence but cheap to do"; and on what dates a pair: "Why not go by earlier if fda and first paper publish date?",
of which the first-paper half is the rule, approved by the owner the same day, and the approval half is not used,
for the reason given below). Decision 9.131 had recorded the owner on drug-relief hypotheses: "when the
drug-indication pair was established is irrelevant"; this reverses it.

*It is not a time split.* The model is the registered model, trained on the pairs of every era. The reading shows
whether the model-minus-baseline difference on the held-out set sits mainly in pairs reported early. It cannot show
that the model would have predicted a pair before it was reported: the model has seen pairs of the same era in
training, and the graph it reads is today's, (c). `docs/experiment_design.md` A5 calls a time split one of the
"mandatory parts of the primary analysis"; this registration carries none, registers none for later, and this
reading is not one.

*A pair's date is the publication year of the earliest record the search of (g) counts for its cell*, for genes
and drugs alike, the year being read from that record's PubMed metadata. It is a by-product of the search of (g) and
needs no curation. A cell for which the search counts no record has no date. The dates are hashed and committed
with the counts of (g), before the draw.

*Why a drug's approval year is not used.* An approval dates the events on the original label and not a pair, and
papers on a drug's adverse effects mostly follow its approval, so the earlier of the two would nearly always be the
approval year. No approval date is read, for the main reading or beside it.

*Its weaknesses, stated.* First, the earliest record that names a perturbation and a symptom together is not
necessarily a report that one is associated with the other: for a drug it is often a paper on the symptom as the
drug's indication, or on the symptom in the treated disease, and for a gene it may be a record that names the
symptom in passing. The date is therefore the earliest co-mention, and is at or before the first report, by an
amount the read sample of (g) measures. Second, the further back a record lies the less of it can be searched, (g):
nearly every PubMed record up to 1965 and most of those up to 1989 have no abstract, so an old record is found only
if its title alone names both the perturbation and the symptom. An early pair is therefore dated too late, or not
at all, and the earliest era of a type is thinner and later than the literature it stands for. Third, the National
Library of Medicine states that "MEDLINE includes literature published from 1966 to present, and selected coverage
of literature prior to that period" and holds nothing before 1946 (read 23 November 2026). The second and third
bear on the older drugs more than on the genes.

*The registered gene date is reported beside it, not replaced.* The `time_split` rule of `configs/evaluation.yaml`
(`publication_of_cited_reference_else_biocuration`) dates a gene pair by the publication the annotation cites and
otherwise by the date of biocuration. Most dated gene pairs carry the biocuration date, which is when the pair was
written into the ontology and not when it was reported, and none precedes 2009 (on release v0.4, 928 of the 1,180
dated gene rows, with 1,854 of 3,034 gene rows undated). So that date mostly records the ontology's curation. The
gene reading is given under both dates, and the first-record date is the one the eras below are cut on.

*The eras.* Genes and drugs are read apart, each on its own cuts, because their literatures are of different ages.
Within a type the eras are the thirds of the first-record year over that type's dated labelled pairs in the whole
table, ties kept in the earlier third; the two boundary years are written with the hashed dates before the draw and
no outcome enters them. Each type is also reported two-way at the end of 2015, the cut `configs/evaluation.yaml` has
held since October 2026, so that one cut is common to both types and to the registered gene date. The cuts are not
moved after the draw.

*A cell with no record is a stratum of its own and is never dropped.* These are the cells for which the search counted
no record, so among positives the undated stratum is the **none** stratum of (g): the
two readings share that stratum and differ only in how they divide the rest.

*How it is scored.* Only a labelled pair is read by its date here: an unlabelled cell may have a first record too,
but a date says when a pair was reported, and an unlabelled pair was not. Each era's positives are scored against
the same unlabelled cells of the held-out set, for the model and the baselines alike; the reading is the
model-minus-best-baseline difference for that era's positives, and AUPRC values are not compared between eras, since
they move with the number of positives alone (the owner, 23 November 2026: "within era makes sense"). `minimum_positives_to_score` applies to an era's
positives per symptom. Intervals are the registered paired bootstrap over leakage groups, at 95 per cent.

*It is reported beside (g) and not crossed with it.* A pair's first-record year and the number of records on it come
from the same search and are correlated (on the released literature table: Spearman -0.62, release v0.4, measured 23
November 2026), so the two readings overlap and are not two independent lines of evidence. They are not crossed,
because the cells would be too thin to read.

*It is descriptive and spends no alpha.* It enters neither H1 nor H2 nor P1, is reported in the section labelled
descriptive beside (e), (g) and item 26, and no interval of it is compared with a level. A difference confined to
the early eras would be what reproduction of long-reported pairs looks like, and also what small late strata look
like; a difference present in the late eras would say the advantage is not confined to long-reported pairs, and
would not say the model predicts ahead of the field.

**e. The equifinality indices are descriptive only** (the owner, 23 November 2026: "e yes. Make them descriptive
only"). The independence index, the convergence index and the sufficiency test by module ablation of
`docs/experiment_design.md` section 6.5 are reported in their own section labelled descriptive, beside the nosology
readout of item 26 and under the same bound: they enter neither H1 nor H2 nor P1 and take no part in the test
sequence. The expectations section 6.5 states per symptom are kept as stated in advance and are compared with what
is found; neither outcome is a test at a level (the owner, 23 November 2026: "good").

**f. Relief is not trained and nothing is claimed for it.** The `relieves` relation is not trained by the
registered model, and no route to predicting what a drug relieves is built or validated (decision 9.131). Nothing
about it is registered here.

**g. A descriptive reading by the research available on the pair: every cell is searched first** (the owner, 23
November 2026, asked "Do you want the per-pair research stratum registered as a descriptive reading?": "2 yes"; on
its measure: "research stratum: each cell has to first be exhaustively searched for first, which should help
alleviate the drug vs gene split though it won't fix it"; and on what that search is: "I meant a fable pass
instructed to be exhaustive"). It answers the owner's objection that when a pair was established "is highly
correlated to the type and amount of research available for the pair", for the amount.

*Who searches, and what.* A research pass on Fable, instructed to be exhaustive, searches every cell of the scored
table, and every cell by the same rule (the owner, 23 November 2026: "I think it has to be for every cell to
mitigate bias"): every perturbation of the evidence table against every scored symptom construct, labelled or not, held out
or not. Under decision 9.134 a count or a date for a held-out cell may be collected; none, for any cell, enters
training, a constraint, a loss, a prior or the label selection. They are read by this reading and by (d) alone. The
search draws no sample. It runs after the evidence table is rebuilt and before the draw of decision 1.1, and its
output is hashed and committed before the draw, so that neither the counts, the dates nor the strata can follow the
held-out set or any score (the owner, 23 November 2026: "correct").

*Where, and what counts* (the owner, 23 November 2026: "I guess I'd rather just do abstract and title only then").
A record counts for a cell when its title or abstract names the perturbation and a term of the construct, both in
that one text. No full text is searched, no copy of a paper is sought or read, and the rule is the same for every
record of every period, so that no cell is searched more deeply than another. The records are PubMed's records, and
the preprints the next paragraph admits, searched through Europe PMC's REST search on `www.ebi.ac.uk`, which holds
both and takes one query for both. PubMed supplies each counted PubMed record's metadata, its identifier and its
publication date. Requests to that service are spaced 10 seconds apart, the delay the robots file of
`www.ebi.ac.uk` states for every reader (the owner, 23 November 2026: "10 second pace"). The text-mined count of the
released literature table (`data/releases/v0.4/literature/literature_reports.parquet`, distinct `pmid` per cell, as
`experiments/rekey_literature_to_fine.py` re-keys it) is kept beside the search's count and does not replace it.

*Preprints follow the project's rule on papers with no peer review* (the owner, 23 November 2026: "follow my rule on
preprints"; the rule, 27 October 2026: "No peer review means toss the paper unless it's recent then just mark it for
follow up", recent being 18 months). A preprint has no PubMed record, so its metadata, its posting date and its
link to a published version are read from Europe PMC's preprint records. A preprint counts for a cell only if it
was posted within the 18 months before the search's last publication date `[P 20]` and Europe PMC links it to no
published version; it is then flagged "not peer reviewed", and the share of a cell's counted records that are such
preprints is reported with `[P 23]`. A preprint posted earlier than that with no published version is not
counted. Where a published version exists, that record is counted, once, and the preprint is not. Europe PMC makes
the link from Crossref metadata and by matching titles and authors, and says of it that "where authors and/or
article titles change between preprint and journal publication, it may not be possible to make this connection"
(Europe PMC in 2023, Nucleic Acids Research, doi 10.1093/nar/gkad1085); so a few published papers will be counted
a second time as recent preprints, and a few old preprints with an unlinked published version will be left out.

*One count.* A cell's count is the number of records counted for it under that rule, and it is the count the
strata use. A cell is **none** when no record counts.

*The limit of what a title and an abstract can show, stated and measured.* An abstract is not there for every
record. Of PubMed's records as Europe PMC's search service returned them on 23 November 2026, those with no abstract
were 99 per cent of the records published up to 1965, 63 per cent for 1966 to 1989, 25 per cent for 1990 to 2005, 16
per cent for 2006 to 2015 and 12 per cent for 2016 onward. The National Library of Medicine says of its records for
1946 through 1965 that "the absence of abstracts affects subject retrieval". A record without an abstract can match
on its title alone. So a pair whose literature is old is found less often than one whose literature is recent: its
count is lower, its earliest record is later, and some such pairs fall in the **none** stratum although papers on
them exist. A match in the body of a paper, which no title or abstract repeats, is never found, for any period.
This is not corrected. It is reported: for every research stratum and every era of (d), per type, the share of
counted records that have no abstract, and the share that are preprints `[P 23]`.

*How a query is built, per cell* (the owner, 23 November 2026: "yes"). The perturbation's names AND the construct's terms, with a
fixed last publication date `[P 20]` so a count can be reproduced. A gene: its HGNC approved symbol and approved
name, from the HGNC set `scripts/fetch_raw_sources.sh` pins; a symbol that is also a common
word, or is one or two characters long, is searched by its approved name alone, on a list written by rule before
the run and not edited after counts are seen `[P 21]`. A drug: its name in the evidence table and the international
nonproprietary and United States adopted names ChEMBL lists for it, with the corrections of
`configs/sider_drug_name_corrections.csv`; trade names and research codes are not searched. A construct: the
`hpo_names` and `meddra_preferred_terms` of its row in `docs/symptom_crosswalk_fine.csv`
(`docs/symptom_crosswalk.csv` where a coarse construct is scored), each as a phrase
[OWNER: MeSH]. A descriptor the row marks `diagnosis` is left out. How the query confines names and terms to the title
and abstract in the service's syntax is fixed and verified before the first request `[P 22]`. The query string of every cell is written to the output
with its counts, the time of each request and the first identifiers returned, so that any count can be checked by
reading. A construct with no searchable term is left out of this reading and named.

*The earliest record.* For every cell with a counted record, the search also keeps the identifier of the earliest
one, whether it has an abstract, and its publication year from PubMed's metadata, or from Europe PMC's preprint
record for a preprint, which is the date (d) reads. The search service returns the count and the earliest record in
one request when the results are ordered by first publication date (checked on one query, 23 November 2026; ordered
by print publication date it put records with no print date first, so that order is not used).

*Being exhaustive.* A failed source is not a finished search: a request that fails or is refused is repeated and, if
it still fails, the cell is recorded as not searched with the reason, never as zero. The pass reports the cells it
could not search, and the reading is not run while any remain unexplained.

*What a count and a date mean, checked by reading* (the owner, 23 November 2026: "20 per stratum is fine, classes
and limit ok"). A count says a record names the perturbation and a term of the construct together; it does not say
the record studied the pair, and the earliest such record is not necessarily a report of the association. So 20
labelled cells per research stratum, per era and per type, drawn by a seeded rule from development perturbations
only after the held-out set is fixed (decision 9.134), are read by the pass; where a stratum holds fewer than 20
labelled development cells, all of them are read and the number is reported. For each cell the earliest counted
record is read and put in one of three classes, defined here: **reports the
association**, when the record states that the gene's variant or loss, or the drug, was observed with the symptom
as its effect, in people or in an animal; **names both, otherwise**, when the symptom is the drug's indication,
belongs to the treated or studied disease, is denied, or is mentioned in passing; **wrong entity**, when the name
matched something that is not the perturbation or the term something that is not the construct. Where the earliest
counted record is not of the first class, the later counted records are read in order of date, up to the fifth,
until one is. Reported per stratum and per era: the number of cells read, the share in each class, and, where a
later record was the first to report the association, by how many years the earliest record preceded it. The strata
and the dates are not changed by what is read.

*The strata* (the owner, 23 November 2026: "median split on nonzero cells makes sense"). Fixed here as a rule on the
counts, which no outcome enters. Genes and drugs are binned apart, each over its own cells. Within a type: if no
more than a third of its cells are **none**, three equal-count strata (tertiles), ties kept together in the lower
stratum; otherwise **none**, and the remaining cells split at their median count into **fewer** (at or below it) and
**more** (above it). Which form applied to each type, and the boundaries it gave, are written with the hashed counts
before the draw. The two-stratum form, none against any, is reported beside it always. Every cell is binned by its
own count, positive or unlabelled, so that a stratum holds its own positives and its own unlabelled cells and an
AUPRC inside it is an AUPRC.

*The scoring.* The reading for genes and for drugs apart is the main one; the pooled reading is given beside it.
Inside each stratum of each type: the registered macro and micro AUPRC of the tested model and of every registered
baseline on the held-out set, over the same seeds; the seed mean of the model minus the best baseline, the best
baseline of a stratum being the one with the highest seed-mean score in that stratum, chosen without reference to
any model (the owner, 23 November 2026: "favor baselines is right"); `minimum_positives_to_score` applied within the stratum; the symptoms that entered,
listed, because the strata will not share one list; the 95 per cent interval of the registered paired bootstrap
over leakage groups; and the number of positives and of cells.

*What the search does and does not settle.* A cell of the released literature table with no co-mention was not
thereby unresearched: a gene pair curated from a disease synopsis has a source the text mining did not link.
Searching every cell by name and term reaches such papers where their title or abstract names both. It narrows
the difference between genes and drugs and, in the owner's words, "won't fix it": drugs are named in far more
records than most genes, a label reports an adverse event whether or not a paper studies it, and a count measures
naming and not study. That is why genes and drugs are read apart.

*It is descriptive.* It is reported in the section labelled descriptive, beside (d), (e) and item 26. It enters
neither H1 nor H2 nor P1, spends no alpha, and no interval of it is compared with a level.

*What each outcome would and would not show, stated before any is seen* (the owner, 23 November 2026: "agreed"). If the difference is
above zero in the **none** stratum, its interval excluding zero, the model's advantage over the baselines is not
confined to pairs the searched literature names together; that is evidence against "it reproduces well-studied
links only", in the sense this count measures. It does not show that those pairs were unstudied, that the graph's
edges were free of the research behind them, or that the model would have found a pair before it was recorded. If
the difference is above zero in the highest stratum and its interval covers zero in **none**, that is what
reproduction of well-studied links would look like, and also what a real advantage looks like in a stratum with too
few positives to resolve it; the number of positives and the interval's width are reported so a reader can judge. A
trend across strata is a description: the strata differ in their share of positives, so AUPRC values are not
compared between strata, only the model-minus-baseline difference inside each. Neither outcome is a test at a
level, and neither confirms nor withdraws H1.

**h. Not claimed.** Hypothesis mining is not claimed (the owner, 23 November 2026: "Not claimed for now. Will need
separate experiment with different lockbox draw, etc and will only validate the method not the model."). Causation
is not claimed. Neither is registered here.

**What this item supersedes in the opening of this file, which is kept as the record.** The line "Primary
hypothesis: see experiment_design.md section 6.5 (equifinality independence and convergence indices; sufficiency
test by module ablation)" is superseded by (a), (b) and (e). The "Primary endpoint" lines beneath it were already
superseded and are named here so that the opening is read whole: the "pathway-wise split" by the confirmatory
specification of 8 October 2026, under which it "becomes a secondary reading on the development set", and then by
item 25; the "relational GNN with sigmoid head" as a comparator by the same specification, the sigmoid head being
dropped afterwards and the tested family being one model since items 34b and 34c; "minimum difference 0.05" by the
passage headed "Superseded on the decision rule"; and "five seeds by five folds" by the single held-out set scored
once over seeds 0 to 4.

**What this item changes in the registration, and what it does not.** It states the claim the registered test tests
and what is not claimed, makes the equifinality indices descriptive only, and adds two descriptive readings, (d)
and (g). It changes no registered rule: `configs/registered_rules.json` holds the same twelve rules, so the commit
that registers this item carries no `Amends:` trailer. It is outcome-blind: no held-out set has been drawn, decision
1.1 being open, so no confirmatory result existed to see. It leaves open the values `[P 20]` to `[P 23]`,
and decision 5.2 (whether P1 is primary at all) as it was. No time split is registered or held open. The
search of (g) is owed after the rebuild and before the draw.
```

### 14.5 Row 9.131 of `docs/open_decisions.md`

Unchanged: the three replacements of section 12.4 stand as written.

### 14.6 Not checked for this section

- **`[P 22]`:** the definition of Europe PMC's `TITLE_ABS` field (whether it reaches author keywords, for
  instance), and whether a MeSH heading can be searched there at all.
- **NCBI's limits** were not re-read today; **how `esearch` returns the oldest record** and **what its
  title-and-abstract field covers** were not verified. Plan 2 rests on them.
- **The cell count and the share of cells with a record**, so both durations are estimates.
- **How many PubMed records are book chapters or similar**, and how often one is a cell's earliest record.
- No test, generator or cell search was run, and nothing in the repository was changed.

---

## 15. Commit text

Item 38 and the row 9.131 replacements exactly as they are to be committed, after the owner's last answers of 23
November 2026. It supersedes section 14, which stays as the record. Read at `main` = `64d0ded`; nothing has been
applied by this pass.

### Remaining `[P n]` values, and nothing else

No `[OWNER` mark, no "(unconfirmed)" or "(session's reading)" mark and no `[R n]` remains. Five values stay in the
committed text, as item 37's placeholders do; each is filled by a measurement or a stated rule, without a further
ruling:

| mark | where in (g) | what fills it |
|---|---|---|
| `[P 20]` | how a query is built; the preprint rule | the last publication date of the search, fixed before the first request |
| `[P 21]` | how a query is built | the list of ambiguous gene symbols, written by rule before the run |
| `[P 22]` | how a query is built | the query syntax that confines a match to title and abstract, verified before the first request |
| `[P 23]` | the limit of what a title and an abstract can show | the share of counted records with no abstract, and the share that are preprints, per stratum, era and type |
| `[P 24]` | where, and what counts | the filter that sets aside PubMed records belonging to a book or report, verified before the first request |

`[P 24]` is new in this section. I did not name a field as settled, because the one check I ran (23 November 2026,
one pair, 327 title-and-abstract records) showed the two candidate filters differ: Europe PMC's book flag removed
the two book records and nothing else, while its publication type "journal article" also removed two letters
printed in journals, one of them a case report of the very pair. The text says books and reports are out and quotes
that check; whether letters count is implied "yes" by it. If the owner meant research articles only, that is a
change to the sentence and to `[P 24]`.

No value in `configs/registered_rules.json` changes, so the commit carries no `Amends:` trailer.

Checked by script over the text itself, at `64d0ded`: decisions 1.1, 5.2, 9.131, 9.134 each exist once in
`docs/open_decisions.md`; items 18, 25, 26, 32a, 33, 34, 34b, 34c exist in `docs/preregistration.md`; the ten paths
the text names are tracked; the `**` markers of the item pair.

### 15.1 What changed from section 14

- (d) gains the paragraph "*What "early" means here*", with the owner's "Ok. Good." and the no-abstract shares of
  14.2. No full-text reading of any period is registered.
- (g) "*Where, and what counts*": every matching record counts, a label's own cited reference included, with the
  owner's "No I don't want that. Keep as is" and the note on gene and drug pairs; books and reports are not counted,
  `[P 24]`; the one-request plan is stated; the duration is given as an estimate of about 13 days.
- (g) "*How a query is built*": `[OWNER: MeSH]` is gone and a construct is searched by its text alone. The sentence
  about descriptors marked `diagnosis` is deleted with it, since no descriptor is searched.
- The owner's "your 1,2,3 from the strata are accepted" is quoted twice, once for each place it settles something.
  It is one answer to three numbered points of the session's, so the text says what it is being quoted for each
  time.

### 15.2 Item 38

Insert after item 37's closing paragraph (ending "Decision 9.132 holds that list in one place.") and before the
file's last paragraph ("To fill in: ..."). Lines 7 to 12 of the file are not edited. The fence below is not part of
the text; what is between the fence lines is the text.

```
Amendment, 23 November 2026 (second), written before any lockbox run and before the held-out set has been drawn
(decision 1.1 is open).

**38. The primary claim is held-out prediction: the registered model predicts the labelled symptom associations of
perturbations held out by leakage group better than the registered baselines, given current curated physiology.
Hypothesis mining and causation are not claimed. The equifinality indices are descriptive only** (the owner, 23 November 2026, of this
heading and of (a): "wording accepted"). Decision 9.131 recorded on 13 November 2026 that the exam claims hypothesis mining, by the recovery of
untrained true causal hypotheses. That ruling never reached this document, and on 23 November 2026 the owner set it
aside for the current experiment: "I like that framing but I think it requires a much higher burden of proof than
current data can show"; asked whether the current experiment can show hypothesis mining or the recovery of held-out
causal links, "I don't think the current experiment can truly show it", meaning "both"; and of the ruling itself,
"Not claimed for now. Will need separate experiment with different lockbox draw, etc and will only validate the
method not the model." Until today this document's opening still named the equifinality indices as the primary
hypothesis.

**a. The claim.** For perturbations held out of training whole (genes by the registered disease-cluster grouping,
drugs by item 25's target rule), the registered model ranks the labelled perturbation-symptom pairs above the
unlabelled ones, within each symptom (macro) and pooled (micro), better than the best of the six registered
baselines. "Given current curated physiology" is part of the claim: the model reads a graph built from today's
curated resources, (c). The claim is about labels. A label is a recorded association between a perturbation and a
symptom: a symptom annotated to a disease a gene is recorded as causing, or an adverse event on a drug's label.
**`induces` is the name of the relation those labels are filed under. It is not an assertion that the perturbation
causes the symptom**, and nothing in this registration tests that it does. Nor is the claim that the model finds
links before they are known: every held-out label was already recorded when the model was built.

**b. The test is the confirmatory test already registered, unchanged.** H1 as it stands is the test of the claim:
the macro, micro and both within-strata readings of the tested model minus the best registered baseline of each
reading, above zero on the held-out set, decided by the paired interval with no magnitude floor at the registered
level (`configs/registered_rules.json`; items 18, 25, 33 and 34). The baselines are the six
`experiments/score_confirmatory.py` holds: popularity, degree_popularity, the two per-type baselines of item 32a,
the random walk with restart and TransE. H2, read after H1 as item 18 registers, says whether the content of the
graph carries the prediction, and not its degree sequence alone: the model on the real graph against the same model
on a graph rewired within each relation. P1 follows as registered. This item adds no reading to the tested family,
removes none, and changes no model, split, threshold or level.

**c. What "held out" covers, and what it does not** (confirmed by the owner, 23 November 2026: "right"). It covers
the labels: no label of a held-out perturbation enters training, and the leakage groups keep the same pair from
arriving through a second label source or a drug sharing a target. It does not cover the graph. The graph is built
from curated resources and this project's quoted rows over every perturbation, before the held-out set is drawn; no
edge carries a date, and nothing restricts the graph to what was known before a pair was recorded. So a held-out
pair can be predicted because the edges encode the research that established it. H2 says whether the graph's
content carries the prediction; it does not say whether that content is independent of the pair.

**d. Separate reporting by when a pair was first reported: a descriptive reading** (the owner, 23 November 2026: "I
actually disagree that when it was established is irrelevant because that is highly correlated to the type and
amount of research available for the pair"; on how it should enter: "I was just thinking separate reporting. Thin
evidence but cheap to do"; and on what dates a pair: "Why not go by earlier if fda and first paper publish date?",
of which the first-paper half is the rule, approved by the owner the same day, and the approval half is not used,
for the reason given below). Decision 9.131 had recorded the owner on drug-relief hypotheses: "when the
drug-indication pair was established is irrelevant"; this reverses it.

*It is not a time split.* The model is the registered model, trained on the pairs of every era. The reading shows
whether the model-minus-baseline difference on the held-out set sits mainly in pairs reported early. It cannot show
that the model would have predicted a pair before it was reported: the model has seen pairs of the same era in
training, and the graph it reads is today's, (c). `docs/experiment_design.md` A5 calls a time split one of the
"mandatory parts of the primary analysis"; this registration carries none, registers none for later, and this
reading is not one.

*A pair's date is the publication year of the earliest record the search of (g) counts for its cell*, for genes
and drugs alike, the year being read from that record's PubMed metadata. It is a by-product of the search of (g) and
needs no curation. A cell for which the search counts no record has no date. The dates are hashed and committed
with the counts of (g), before the draw.

*Why a drug's approval year is not used.* An approval dates the events on the original label and not a pair, and
papers on a drug's adverse effects mostly follow its approval, so the earlier of the two would nearly always be the
approval year. No approval date is read, for the main reading or beside it.

*Its weaknesses, stated.* First, the earliest record that names a perturbation and a symptom together is not
necessarily a report that one is associated with the other: for a drug it is often a paper on the symptom as the
drug's indication, or on the symptom in the treated disease, and for a gene it may be a record that names the
symptom in passing. The date is therefore the earliest co-mention, and is at or before the first report, by an
amount the read sample of (g) measures. Second, the further back a record lies the less of it can be searched, (g):
nearly every PubMed record up to 1965 and most of those up to 1989 have no abstract, so an old record is found only
if its title alone names both the perturbation and the symptom. An early pair is therefore dated too late, or not
at all, and the earliest era of a type is thinner and later than the literature it stands for. Third, the National
Library of Medicine states that "MEDLINE includes literature published from 1966 to present, and selected coverage
of literature prior to that period" and holds nothing before 1946 (read 23 November 2026). The second and third
bear on the older drugs more than on the genes.

*What "early" means here* (the owner, 23 November 2026, to the proposal to say so and to run no full-text reading
of any period: "Ok. Good."). An early pair is one whose earliest record found by title and abstract is early; it is
not a pair known to have been reported early. Pairs of the early eras are undercounted and dated late, because most
older records can match only on their titles: of PubMed's records, those with no abstract are 99 per cent of the
ones published up to 1965 and 63 per cent for 1966 to 1989, against 25 per cent for 1990 to 2005, 16 per cent for
2006 to 2015 and 12 per cent since (Europe PMC's search service, 23 November 2026). No full text is read for any
period to correct this.

*The registered gene date is reported beside it, not replaced.* The `time_split` rule of `configs/evaluation.yaml`
(`publication_of_cited_reference_else_biocuration`) dates a gene pair by the publication the annotation cites and
otherwise by the date of biocuration. Most dated gene pairs carry the biocuration date, which is when the pair was
written into the ontology and not when it was reported, and none precedes 2009 (on release v0.4, 928 of the 1,180
dated gene rows, with 1,854 of 3,034 gene rows undated). So that date mostly records the ontology's curation. The
gene reading is given under both dates, and the first-record date is the one the eras below are cut on.

*The eras.* Genes and drugs are read apart, each on its own cuts, because their literatures are of different ages.
Within a type the eras are the thirds of the first-record year over that type's dated labelled pairs in the whole
table, ties kept in the earlier third; the two boundary years are written with the hashed dates before the draw and
no outcome enters them. Each type is also reported two-way at the end of 2015, the cut `configs/evaluation.yaml` has
held since October 2026, so that one cut is common to both types and to the registered gene date. The cuts are not
moved after the draw.

*A cell with no record is a stratum of its own and is never dropped.* These are the cells for which the search counted
no record, so among positives the undated stratum is the **none** stratum of (g): the
two readings share that stratum and differ only in how they divide the rest.

*How it is scored.* Only a labelled pair is read by its date here: an unlabelled cell may have a first record too,
but a date says when a pair was reported, and an unlabelled pair was not. Each era's positives are scored against
the same unlabelled cells of the held-out set, for the model and the baselines alike; the reading is the
model-minus-best-baseline difference for that era's positives, and AUPRC values are not compared between eras, since
they move with the number of positives alone (the owner, 23 November 2026: "within era makes sense"). `minimum_positives_to_score` applies to an era's
positives per symptom. Intervals are the registered paired bootstrap over leakage groups, at 95 per cent.

*It is reported beside (g) and not crossed with it.* A pair's first-record year and the number of records on it come
from the same search and are correlated (on the released literature table: Spearman -0.62, release v0.4, measured 23
November 2026), so the two readings overlap and are not two independent lines of evidence. They are not crossed,
because the cells would be too thin to read.

*It is descriptive and spends no alpha.* It enters neither H1 nor H2 nor P1, is reported in the section labelled
descriptive beside (e), (g) and item 26, and no interval of it is compared with a level. A difference confined to
the early eras would be what reproduction of long-reported pairs looks like, and also what small late strata look
like; a difference present in the late eras would say the advantage is not confined to long-reported pairs, and
would not say the model predicts ahead of the field.

**e. The equifinality indices are descriptive only** (the owner, 23 November 2026: "e yes. Make them descriptive
only"). The independence index, the convergence index and the sufficiency test by module ablation of
`docs/experiment_design.md` section 6.5 are reported in their own section labelled descriptive, beside the nosology
readout of item 26 and under the same bound: they enter neither H1 nor H2 nor P1 and take no part in the test
sequence. The expectations section 6.5 states per symptom are kept as stated in advance and are compared with what
is found; neither outcome is a test at a level (the owner, 23 November 2026: "good").

**f. Relief is not trained and nothing is claimed for it.** The `relieves` relation is not trained by the
registered model, and no route to predicting what a drug relieves is built or validated (decision 9.131). Nothing
about it is registered here.

**g. A descriptive reading by the research available on the pair: every cell is searched first** (the owner, 23
November 2026, asked "Do you want the per-pair research stratum registered as a descriptive reading?": "2 yes"; on
its measure: "research stratum: each cell has to first be exhaustively searched for first, which should help
alleviate the drug vs gene split though it won't fix it"; and on what that search is: "I meant a fable pass
instructed to be exhaustive"). It answers the owner's objection that when a pair was established "is highly
correlated to the type and amount of research available for the pair", for the amount.

*Who searches, and what.* A research pass on Fable, instructed to be exhaustive, searches every cell of the scored
table, and every cell by the same rule (the owner, 23 November 2026: "I think it has to be for every cell to
mitigate bias"): every perturbation of the evidence table against every scored symptom construct, labelled or not, held out
or not. Under decision 9.134 a count or a date for a held-out cell may be collected; none, for any cell, enters
training, a constraint, a loss, a prior or the label selection. They are read by this reading and by (d) alone. The
search draws no sample. It runs after the evidence table is rebuilt and before the draw of decision 1.1, and its
output is hashed and committed before the draw, so that neither the counts, the dates nor the strata can follow the
held-out set or any score (the owner, 23 November 2026: "correct").

*Where, and what counts* (the owner, 23 November 2026: "I guess I'd rather just do abstract and title only then").
A record counts for a cell when its title or abstract names the perturbation and a term of the construct, both in
that one text. No full text is searched, no copy of a paper is sought or read, and the rule is the same for every
record of every period, so that no cell is searched more deeply than another. The records are journal records of
PubMed and the preprints the next paragraph admits; a PubMed record that belongs to a book or a report, such as a
book chapter or a study guide, is not counted (the owner, 23 November 2026, of this, of searching by text alone
and of the one-service plan: "your 1,2,3 from the strata are accepted"). The filter that sets those records aside is
fixed and verified before the first request `[P 24]`: on the one pair checked, Europe PMC's flag for a record that
belongs to a book removed the two book records and nothing else, where its publication type "journal article"
also removed two letters printed in journals, one of them a case report of the pair. Every record that matches
counts, a label's own cited reference among them (the owner, 23 November 2026, asked whether to leave those out:
"No I don't want that. Keep as is"); so a labelled gene pair whose cited reference names both terms starts with one
record, which a drug pair, whose label cites no paper, has no counterpart for. The search is one request per cell
to Europe PMC's REST search on `www.ebi.ac.uk`, over PubMed's records and the admitted preprints together, ordered
by first publication date, which returns the count and the earliest record; PubMed supplies each counted PubMed
record's metadata, its identifier and its publication date. Requests to that service are spaced 10 seconds apart,
the delay the robots file of `www.ebi.ac.uk` states for every reader (the owner, 23 November 2026: "10 second
pace"). At that spacing, with the further counts `[P 23]` needs, the search is estimated at about 13 days of
continuous running for about 68,700 cells; both figures are estimates, the current table not being built at the
time of this amendment. The text-mined count of the released literature table
(`data/releases/v0.4/literature/literature_reports.parquet`, distinct `pmid` per cell, as
`experiments/rekey_literature_to_fine.py` re-keys it) is kept beside the search's count and does not replace it.

*Preprints follow the project's rule on papers with no peer review* (the owner, 23 November 2026: "follow my rule on
preprints"; the rule, 27 October 2026: "No peer review means toss the paper unless it's recent then just mark it for
follow up", recent being 18 months). A preprint has no PubMed record, so its metadata, its posting date and its
link to a published version are read from Europe PMC's preprint records. A preprint counts for a cell only if it
was posted within the 18 months before the search's last publication date `[P 20]` and Europe PMC links it to no
published version; it is then flagged "not peer reviewed", and the share of a cell's counted records that are such
preprints is reported with `[P 23]`. A preprint posted earlier than that with no published version is not
counted. Where a published version exists, that record is counted, once, and the preprint is not. Europe PMC makes
the link from Crossref metadata and by matching titles and authors, and says of it that "where authors and/or
article titles change between preprint and journal publication, it may not be possible to make this connection"
(Europe PMC in 2023, Nucleic Acids Research, doi 10.1093/nar/gkad1085); so a few published papers will be counted
a second time as recent preprints, and a few old preprints with an unlinked published version will be left out.

*One count.* A cell's count is the number of records counted for it under that rule, and it is the count the
strata use. A cell is **none** when no record counts.

*The limit of what a title and an abstract can show, stated and measured.* An abstract is not there for every
record. Of PubMed's records as Europe PMC's search service returned them on 23 November 2026, those with no abstract
were 99 per cent of the records published up to 1965, 63 per cent for 1966 to 1989, 25 per cent for 1990 to 2005, 16
per cent for 2006 to 2015 and 12 per cent for 2016 onward. The National Library of Medicine says of its records for
1946 through 1965 that "the absence of abstracts affects subject retrieval". A record without an abstract can match
on its title alone. So a pair whose literature is old is found less often than one whose literature is recent: its
count is lower, its earliest record is later, and some such pairs fall in the **none** stratum although papers on
them exist. A match in the body of a paper, which no title or abstract repeats, is never found, for any period.
This is not corrected. It is reported: for every research stratum and every era of (d), per type, the share of
counted records that have no abstract, and the share that are preprints `[P 23]`.

*How a query is built, per cell* (the owner, 23 November 2026: "yes", and, of leaving MeSH headings out, "your 1,2,3
from the strata are accepted"). The perturbation's names AND the construct's terms, with a
fixed last publication date `[P 20]` so a count can be reproduced. A gene: its HGNC approved symbol and approved
name, from the HGNC set `scripts/fetch_raw_sources.sh` pins; a symbol that is also a common
word, or is one or two characters long, is searched by its approved name alone, on a list written by rule before
the run and not edited after counts are seen `[P 21]`. A drug: its name in the evidence table and the international
nonproprietary and United States adopted names ChEMBL lists for it, with the corrections of
`configs/sider_drug_name_corrections.csv`; trade names and research codes are not searched. A construct: the
`hpo_names` and `meddra_preferred_terms` of its row in `docs/symptom_crosswalk_fine.csv`
(`docs/symptom_crosswalk.csv` where a coarse construct is scored), each as a phrase.
A construct is searched by that text alone: its MeSH headings are not searched, being an indexer's judgement of a
record and not its authors' words, and the crosswalk holding one for only some constructs. How the query confines names and terms to the title
and abstract in the service's syntax is fixed and verified before the first request `[P 22]`. The query string of every cell is written to the output
with its counts, the time of each request and the first identifiers returned, so that any count can be checked by
reading. A construct with no searchable term is left out of this reading and named.

*The earliest record.* For every cell with a counted record, the search also keeps the identifier of the earliest
one, whether it has an abstract, and its publication year from PubMed's metadata, or from Europe PMC's preprint
record for a preprint, which is the date (d) reads. The search service returns the count and the earliest record in
one request when the results are ordered by first publication date (checked on one query, 23 November 2026; ordered
by print publication date it put records with no print date first, so that order is not used).

*Being exhaustive.* A failed source is not a finished search: a request that fails or is refused is repeated and, if
it still fails, the cell is recorded as not searched with the reason, never as zero. The pass reports the cells it
could not search, and the reading is not run while any remain unexplained.

*What a count and a date mean, checked by reading* (the owner, 23 November 2026: "20 per stratum is fine, classes
and limit ok"). A count says a record names the perturbation and a term of the construct together; it does not say
the record studied the pair, and the earliest such record is not necessarily a report of the association. So 20
labelled cells per research stratum, per era and per type, drawn by a seeded rule from development perturbations
only after the held-out set is fixed (decision 9.134), are read by the pass; where a stratum holds fewer than 20
labelled development cells, all of them are read and the number is reported. For each cell the earliest counted
record is read and put in one of three classes, defined here: **reports the
association**, when the record states that the gene's variant or loss, or the drug, was observed with the symptom
as its effect, in people or in an animal; **names both, otherwise**, when the symptom is the drug's indication,
belongs to the treated or studied disease, is denied, or is mentioned in passing; **wrong entity**, when the name
matched something that is not the perturbation or the term something that is not the construct. Where the earliest
counted record is not of the first class, the later counted records are read in order of date, up to the fifth,
until one is. Reported per stratum and per era: the number of cells read, the share in each class, and, where a
later record was the first to report the association, by how many years the earliest record preceded it. The strata
and the dates are not changed by what is read.

*The strata* (the owner, 23 November 2026: "median split on nonzero cells makes sense"). Fixed here as a rule on the
counts, which no outcome enters. Genes and drugs are binned apart, each over its own cells. Within a type: if no
more than a third of its cells are **none**, three equal-count strata (tertiles), ties kept together in the lower
stratum; otherwise **none**, and the remaining cells split at their median count into **fewer** (at or below it) and
**more** (above it). Which form applied to each type, and the boundaries it gave, are written with the hashed counts
before the draw. The two-stratum form, none against any, is reported beside it always. Every cell is binned by its
own count, positive or unlabelled, so that a stratum holds its own positives and its own unlabelled cells and an
AUPRC inside it is an AUPRC.

*The scoring.* The reading for genes and for drugs apart is the main one; the pooled reading is given beside it.
Inside each stratum of each type: the registered macro and micro AUPRC of the tested model and of every registered
baseline on the held-out set, over the same seeds; the seed mean of the model minus the best baseline, the best
baseline of a stratum being the one with the highest seed-mean score in that stratum, chosen without reference to
any model (the owner, 23 November 2026: "favor baselines is right"); `minimum_positives_to_score` applied within the stratum; the symptoms that entered,
listed, because the strata will not share one list; the 95 per cent interval of the registered paired bootstrap
over leakage groups; and the number of positives and of cells.

*What the search does and does not settle.* A cell of the released literature table with no co-mention was not
thereby unresearched: a gene pair curated from a disease synopsis has a source the text mining did not link.
Searching every cell by name and term reaches such papers where their title or abstract names both. It narrows
the difference between genes and drugs and, in the owner's words, "won't fix it": drugs are named in far more
records than most genes, a label reports an adverse event whether or not a paper studies it, and a count measures
naming and not study. That is why genes and drugs are read apart.

*It is descriptive.* It is reported in the section labelled descriptive, beside (d), (e) and item 26. It enters
neither H1 nor H2 nor P1, spends no alpha, and no interval of it is compared with a level.

*What each outcome would and would not show, stated before any is seen* (the owner, 23 November 2026: "agreed"). If the difference is
above zero in the **none** stratum, its interval excluding zero, the model's advantage over the baselines is not
confined to pairs the searched literature names together; that is evidence against "it reproduces well-studied
links only", in the sense this count measures. It does not show that those pairs were unstudied, that the graph's
edges were free of the research behind them, or that the model would have found a pair before it was recorded. If
the difference is above zero in the highest stratum and its interval covers zero in **none**, that is what
reproduction of well-studied links would look like, and also what a real advantage looks like in a stratum with too
few positives to resolve it; the number of positives and the interval's width are reported so a reader can judge. A
trend across strata is a description: the strata differ in their share of positives, so AUPRC values are not
compared between strata, only the model-minus-baseline difference inside each. Neither outcome is a test at a
level, and neither confirms nor withdraws H1.

**h. Not claimed.** Hypothesis mining is not claimed (the owner, 23 November 2026: "Not claimed for now. Will need
separate experiment with different lockbox draw, etc and will only validate the method not the model."). Causation
is not claimed. Neither is registered here.

**What this item supersedes in the opening of this file, which is kept as the record.** The line "Primary
hypothesis: see experiment_design.md section 6.5 (equifinality independence and convergence indices; sufficiency
test by module ablation)" is superseded by (a), (b) and (e). The "Primary endpoint" lines beneath it were already
superseded and are named here so that the opening is read whole: the "pathway-wise split" by the confirmatory
specification of 8 October 2026, under which it "becomes a secondary reading on the development set", and then by
item 25; the "relational GNN with sigmoid head" as a comparator by the same specification, the sigmoid head being
dropped afterwards and the tested family being one model since items 34b and 34c; "minimum difference 0.05" by the
passage headed "Superseded on the decision rule"; and "five seeds by five folds" by the single held-out set scored
once over seeds 0 to 4.

**What this item changes in the registration, and what it does not.** It states the claim the registered test tests
and what is not claimed, makes the equifinality indices descriptive only, and adds two descriptive readings, (d)
and (g). It changes no registered rule: `configs/registered_rules.json` holds the same twelve rules, so the commit
that registers this item carries no `Amends:` trailer. It is outcome-blind: no held-out set has been drawn, decision
1.1 being open, so no confirmatory result existed to see. It leaves open the values `[P 20]` to `[P 24]`,
and decision 5.2 (whether P1 is primary at all) as it was. No time split is registered or held open. The
search of (g) is owed after the rebuild and before the draw.
```

### 15.3 Row 9.131 of `docs/open_decisions.md`

Line 251. Three replacements, each of a fragment that occurs exactly once in the row. They are the same as in
sections 11.2 and 12.4; nothing in today's later answers changed what the row records. Apply by uniquely-anchored
replacement, not by rewriting the row.

**Replacement 1** (1195 characters added). Anchor:

```
and when a pair was established does not enter it (the owner: "when the drug-indication pair was established is irrelevant").
```

New text:

```
and when a pair was established does not enter it (the owner: "when the drug-indication pair was established is irrelevant"). **Reversed by the owner, 23 November 2026:** "I actually disagree that when it was established is irrelevant because that is highly correlated to the type and amount of research available for the pair". So the sentence before this addition no longer stands: when a pair was established bears on the test. On how it enters, the owner, the same day: "I was just thinking separate reporting. Thin evidence but cheap to do". On what dates a pair, the owner asked "Why not go by earlier if fda and first paper publish date?"; the approval half was set aside on the reply that an approval dates only the events on the original label, and the owner approved the rest as the rule ("yes send it to fable"): a pair's date is the publication year of the earliest record its literature search returns, for genes and drugs alike. So the date enters as a descriptive reading reported apart, outside the tested family, and no time split is registered, now or as an open rule (the owner, of keeping one open: "4 strike"); `docs/experiment_design.md` A5 names a time split as one of the "mandatory parts of the primary analysis", and the registration's confirmatory specification of 8 October 2026 carried none.
```

**Replacement 2** (1187 characters added). Anchor:

```
what the exam claims for it is that its modules recover true hypotheses the model never trained on.
```

New text:

```
what the exam claims for it is that its modules recover true hypotheses the model never trained on. **Not claimed for now (the owner, 23 November 2026): the exam claims neither hypothesis mining nor the recovery of causal links.** On the hypothesis-mining framing: "I like that framing but I think it requires a much higher burden of proof than current data can show". Asked whether the registration should claim the recovery of held-out causal links, with hypothesis mining as its stated use: "1 I don't think the current experiment can truly show it 2 yes". Asked whether "it" meant hypothesis mining or the recovery of held-out causal links itself: "I meant both". Asked whether this addition should say the ruling of 13 November 2026 "no longer stands", or that it is "not claimed for now": "Not claimed for now. Will need separate experiment with different lockbox draw, etc and will only validate the method not the model." So the ruling of 13 November 2026 that "the qualifying exam claims hypothesis mining, by the recovery of untrained true causal hypotheses" is not claimed for now, and the sentence after this addition that "the registered confirmatory score already measures that recovery" does not stand for the current experiment: the owner holds that it can show neither.
```

**Replacement 3** (173 characters added). Anchor:

```
ruled 13 Nov: the objective and (a)-(d); the fallback's test (recovery of untrained true hypotheses); the qualifying exam claims that recovery for causal hypotheses, treatment hypotheses the extension; open: STAR\*D and CATIE access through a faculty lead recipient, the unestablished access terms |
```

New text:

```
ruled 13 Nov: the objective and (a)-(d); 23 Nov, the owner: hypothesis mining and the recovery of causal hypotheses are not claimed for now and need a separate experiment with its own held-out draw; the date a pair was established is not irrelevant and is reported apart, descriptively, dated by the earliest record of the pair's literature search; open: that separate experiment; STAR\*D and CATIE access through a faculty lead recipient, the unestablished access terms |
```

Applied together at `64d0ded` the row is 10,499 characters (it was 7,944), its `**` markers pair (26 of them), and it is under the 19,000 ceiling of `tests/test_decision_log_integrity.py`. Each anchor occurs exactly once in the row. Checked by script; nothing was written to the repository.

The row does not record the design of the search (title and abstract only, the strata, the read sample): those are
in item 38, and the row says only that a pair is dated by "the earliest record its literature search returns",
which holds. If the session wants the day's later rulings in the decision log as well, they are a separate addition
for the owner to see first, not part of these replacements.

### 15.4 For whoever applies it

- Two commits: the row change to `docs/open_decisions.md` first, then the generated pages on their own
  (`CLAUDE.md`, "The decision log and the pages generated from it go in two commits"). Item 38 can go with the
  first or in its own commit; it needs no `Amends:` trailer.
- `tests/test_study_sheet_diagrams_current.py` will name any diagram tied to row 9.131.
- Stale wording elsewhere, listed in section 7.4 and still to do: `docs/experiment_design.md` lines 32, 35, 50 and
  247; `docs/research_summary.md` lines 30 to 35; the header and `primary_endpoint` block of
  `configs/evaluation.yaml`.
- `experiments/fetch_record_identifier_crosswalk.py` pauses 1 second on `www.ebi.ac.uk`, faster than the 10 seconds
  the owner ruled today.
- The search of (g) cannot start until the evidence table is rebuilt, and the draw of decision 1.1 waits on it.

### 15.5 Not checked

- No test, generator or cell search was run, and nothing in the repository was changed. The row's length and
  marker pairing were checked by script on the row as it would stand, not by
  `tests/test_decision_log_integrity.py` itself.
- Whether any test or generator parses amendment item numbers or the `[P n]` series.
- `[P 22]` and `[P 24]`: the definitions of Europe PMC's title-and-abstract field and of its book flag and
  publication types were not read; both were observed on one query only.
- The cell count and the share of cells with a record, so the 13 days is an estimate.
- Whether the owner's "journal articles" includes letters (see `[P 24]` above).
