# Literature appraisal, staging file

**Status: UNREVIEWED.** Nothing here has been checked by the author. No row may be
copied into `docs/experiment_design.md`, `docs/references.bib` or any other document
until it has been read against the cited source. Rows were written by the paced
appraisal task of 7 October 2026, described under "How the task was paced" below,
which ended that day when its cap was spent.

Exception, 7 October 2026, at the author's request: the bibliographic records of the sixteen appraised sources are
in `docs/references.bib`, so that a reference manager can hold them. Only the records were copied (authors, title,
journal and identifiers, from PubMed or bioRxiv), not the grades, quotes or notes, and each entry's note says the
appraisal is unreviewed. Two of the sixteen, 31289271 and 39322717, had already been added there by the experiment
session. Queued and set-aside sources that were never read have no entry.

## What each row must carry

A row is admissible only with a PMID or DOI and a quoted sentence from the source.
A paraphrase without a quote is not a row.

The appraisal records three fields rather than one, because "supports" alone does not
say how much weight the paper can bear.

### Direction

| value | meaning |
|---|---|
| `supports` | the paper's result points the same way as the claim under test |
| `contradicts` | it points the other way |
| `mixed` | it points both ways across conditions the paper reports |
| `no_bearing` | it does not test the claim, whatever its topic |

### Bearing: how close the paper's test is to our claim

| value | meaning |
|---|---|
| `direct` | the same comparison, on the same kind of object and outcome |
| `same_construct_other_domain` | the same comparison, a different network or a different outcome |
| `analogous_mechanism` | an argument about mechanism, without running the comparison |
| `background` | supplies a definition, a dataset or a method, with no bearing on the comparison |

### Weight: how much the paper's design licenses its own conclusion

| value | meaning |
|---|---|
| `strong` | held-out evaluation, the baseline at issue is run, the effect exceeds the reported fold or seed variation |
| `moderate` | held-out evaluation, but the baseline is weaker than ours, or variation is not reported |
| `weak` | in-sample fit, one split, no variability, or the comparison appears only in passing |
| `assertion` | stated without a measurement (a review, an introduction, a discussion aside) |

Every row also states, in one line each:

- **what it would take to settle the question**: the measurement the paper would have had
  to report for the claim to be closed either way
- **what it leaves open**: the part of our claim the paper does not reach

## Questions under appraisal

Q1 was opened on 7 October 2026 against the result then recorded in `docs/records/2026-10/graph_content_null_results.md`: on the
monogenic slice pilot (the metabolic slice graph, 451 genes, one layer) the graph's wiring carried signal that an
unsigned random walk extracted and the signed mechanistic encoders had not been shown to add to. The owner ruled on
21 October 2026 (decision 9.82) that those slice comparisons with the random walk are history, measured on a graph
that predates the decisions of 13 October and later that changed the graph and the propagation, and are not evidence
about the current encoders. The appraisal below stands as written on 7 October; what it bears on is that dated
result, not the current model. The appraisal chain ended that day when its cap was spent (slot log below); Q1 is open
in the strict form stated under "State of Q1 when the cap was spent". Added 27 October 2026: the owner extended the
9.82 treatment to every number of that period ("ANY numbers from that time are to have the same treatment"), so the
slice counts quoted under Q2 and in the precision notes below (7,811 of 21,337; 0.615 against 0.806) are history as
well, named here with their graph and date and not evidence about the current graph.

- **Q1.** Has signed or relation-typed propagation on a biological network been shown to
  beat unsigned diffusion for predicting a phenotype or a clinical label?
- **Q2.** Where edge signs are reported to help, what fraction of nodes receive messages of
  both signs? (Our graph, measured 7 October 2026 on the metabolic slice graph `data/processed/graph`: 7,811 of 21,337
  destinations, 36.6%, and all of them annihilate under the encoder's cross-relation mean;
  `docs/records/2026-10/graph_content_null_results.md` and `docs/records/2026-10/membrane_potential_reach.md`. Added 27 October 2026: a slice-period
  count retired as evidence by the owner's ruling of that day; the share on the current graph is uncounted.)
- **Q3.** Is noisy-OR pooling over pathway modules reported against a linear or sum-pooled
  alternative anywhere, with a held-out comparison?

## Rows

| PMID / DOI | question | direction | bearing | weight | quoted sentence | to settle | leaves open |
|---|---|---|---|---|---|---|---|
| [10.1016/j.artmed.2025.103177](https://doi.org/10.1016/j.artmed.2025.103177) (PMID 40446589) | Q1 | `no_bearing` | `background` | `weak` | "PhenoLinker consistently outperforms existing models in both retrospective and temporal validation tasks." | the full text: the baselines by name, whether one is a diffusion or an untyped network on the same graph, what the temporal split holds out and the figures with their spread | graded on the PubMed abstract alone, because the article is not in PMC and the publisher page needed a permission that went unanswered; the abstract names no baseline and gives no number, so whether a typed model is compared with an untyped one cannot be told; the model also adds node attributes ("Unlike previous approaches, PhenoLinker integrates gene and phenotype attributes"), so typing would not be the only change; the direction is `no_bearing` as reported in the abstract, not as established, and the full text could move it |
| [10.1093/bioinformatics/btag413](https://doi.org/10.1093/bioinformatics/btag413) (PMID 42635203) | Q1 | `supports` | `same_construct_other_domain` | `weak` | "RGCN achieves the strongest performance across all metrics—accuracy 0.9521, macro recall 0.7196, and macro F1 0.6940." | the same comparison over several seeds and on a drug-disjoint split, with an untyped network given as many parameters as the typed one, and with the training interaction edges left out of message passing so that the typed propagation runs over the biological relations alone; for Q1 proper, a diffusion baseline and a phenotype outcome | transductive by the authors' own statement, with a random 80/10/10 split of edges and no unseen drugs; 997,766 of the 1,679,387 edges that messages pass over are training edges of the predicted relation, so this is propagation over the label graph; one run with no seeds, folds or spread, so the 0.068 gap in macro F1 between the typed and the untyped network on the same graph (0.6940 against 0.6259) has no noise estimate; the other typed model, HGT, is below the untyped network on macro F1 (0.6185) though above it on accuracy; the typed network has a weight matrix per relation and so more parameters, with no size-matched untyped control; no diffusion baseline, no signs and no majority-class figure for a label set with a 19,004 to 1 imbalance; the outcome is an interaction class, not a phenotype |
| [10.1038/s41591-024-03233-x](https://doi.org/10.1038/s41591-024-03233-x) (PMID 39322717) | Q1 | `supports` | `same_construct_other_domain` | `strong` | "However, TxGNN outperformed all methods across all nine disease areas for both tasks, demonstrating its broad generalizability and accuracy in zero-shot drug repurposing." | the per-baseline AUPRC under the disease-area split with its spread (diffusion state distance, network proximity and the plain relational network beside TxGNN), a run with all relation types merged into one, and a diffusion baseline given a trained readout on the same labels, so that typing is separated from supervision; for Q1 proper, a graph that does not contain the label relation | the graph has 29 undirected edge types and no signs, so only the relation-typed half of Q1 is touched; indication and contraindication are edge types of the same graph and the training diseases' label edges stay in it; the untyped baselines are unsupervised statistics, so typing is confounded with supervision, pretraining and the disease-similarity module; per-baseline numbers are in figures the served text omits, and the text names a language model as the best baseline for held-out indications in seven of nine areas and the plain relational network for contraindications in eight of nine, so the diffusion baselines were not the bar to clear; gains over the next best method run from 0.5% to 59.3% across areas; the abstract's 49.2% and 35.1% were not found in the body as served; the negative sampling that sets the AUPRC base rate is in a supplementary note that was not read |
| [10.1186/1471-2105-15-238](https://doi.org/10.1186/1471-2105-15-238) (PMID 25015298) | Q1, Q2 | `mixed` | `analogous_mechanism` | `moderate` | "As in the previous example, performance results showed a more robust behavior of network-based features as compared to gene selection, for the majority of the learning algorithms used." | the same classifiers on backbone values computed three ways (the signed Laplacian as published, all edges made positive, signs permuted with the topology kept), scored across cohorts with intervals sized for test cohorts of about 24 patients; and a plain diffusion of the gene fold-changes over the same backbone as the unsigned baseline | no run removes or permutes the signs for prediction, so Q1 is not reached: the baselines are gene-level signatures and gene sets, not an unsigned propagation; the K statistic permutes backbone edges together with their signs and tests the perturbation score, not the classifier; for infliximab response the backbone signature is not the best performer (mean G-performance across cohorts 0.83, against 0.85 for a classifier on the genes downstream of one node and 0.80 for nearest shrunken centroids on all genes), with 47 pre-treatment patients over both cohorts; for smoking status all five backbone classifiers score 0.83 to 0.91 across data sets while gene-level ones range from 0.00 to 0.88; edge direction is discarded by the signed Laplacian; the inference runs backward from expression to upstream activity in a patient, not forward from a perturbation to a phenotype; standard errors are in a supplementary table that was not read; the fraction of nodes receiving both signs is not reported |
| [10.1038/s41467-019-10887-6](https://doi.org/10.1038/s41467-019-10887-6) (PMID 31289271) | Q1 | `supports` | `same_construct_other_domain` | `moderate` | "We found that the orientation-based scores outperform the ones obtained when using an unoriented network (Fig.), with a mean rank for a true drug target of 6045 (out of 15,501 network genes) compared to a mean rank of 8837 obtained by a completely unoriented network" | the same diffusion on three networks (unoriented, curated directions only, curated plus inferred directions), scored by a top-k or area measure with the chance level beside it and the spread over drugs, and a fourth network whose edges also carry signs; for Q1 proper, a phenotype outcome | the attribute is edge direction, with no signs anywhere, and the outcomes are drug-target and driver-gene ranking, not a phenotype; a random ranking of 15,501 genes has an expected mean rank of 7,751, so the unoriented baseline (8,837) is below chance and the oriented network (6,045) puts the true target at the 39th percentile on average; "completely unoriented" appears to strip the 33,756 curated directed interactions as well, so the gain may come from known directions and not the inferred ones; the driver-gene result prints numbers for the oriented network only, with the comparison in a figure; the p-value exponents are missing from the PMC text as served; checks 3 and 6 hold as described, since the drug-target test orients from cancer data alone and the driver test leaves out the scored disease |
| [10.64898/2026.04.29.721775](https://doi.org/10.64898/2026.04.29.721775) (bioRxiv preprint, version 1, no PMID) | Q1, Q2 | `mixed` | `same_construct_other_domain` | `moderate` | "Without task-specific fine-tuning, FLASH consistently outperforms or matches nine state-of-the-art unsigned, relational, and signed graph baselines across drug mode-of-action prediction, clinical response modeling, and drug-drug interaction prediction, while substantially improving computational efficiency." | the same model with signs removed or permuted and nothing else changed, on a split that holds out whole drugs or diseases, with the majority-class score beside each accuracy; for Q1 proper, an outcome that is not itself an edge of the graph | the "clinical response" label is the sign of a compound-disease edge of the same graph (indication against contraindication), split by random edges, so this is the association-label design of 39976387; the unsigned baselines lose edge types as well as signs and differ in architecture, and the signed models receive the training labels as input edge signs, so the gain cannot be credited to sign propagation; contraindications are 92.6% of the labels and no majority-class score is given beside the binary accuracy of 0.9893; in the one drug-disjoint setting, on an unsigned outcome, the lead over the best baseline is not significant (p = 0.20 as relayed, three runs); balance is imposed by pruning edges in unbalanced cycles, which our graph could not survive; a preprint with unresolved table references; the body was read through a summarising fetch tool, so every figure beyond the abstract is relayed |
| [10.1093/bioinformatics/btm170](https://doi.org/10.1093/bioinformatics/btm170) (PMID 17646318) | Q1 | `supports` | `analogous_mechanism` | `weak` | "In cross-validation tests, SPINE obtains very high accuracy in predicting knockout effects (99%)." | for Q1, a readout that an unsigned propagation over the same physical network can also be scored on (whether a knockout changes a gene at all, or a phenotype), since direction gives it nothing to predict; for the 99%, the counts of up and down effects among the held-out pairs and a split that holds out whole knockouts instead of single pairs | a direction task on expression, so Q1 is not reached and the readout is not a phenotype; the signs are fitted to the same knockout compendium they are scored on, with one or five pairs hidden per iteration, so the other pairs of the same knockout stay in the fit; the only baseline is another signed method (Yeang et al. 2004), and by the table as relayed the leave-one-out gap is 101 against 100 correct of 103 held-out pairs; no class balance or majority-direction rate in the part read; the figure is for the edge variant on a mating subnetwork of 58 interactions and 149 knockout pairs; the full text is not in PMC and was read through a publisher-page fetch that stopped in section 3.2 and relays only short quotes, so every figure beyond the abstract needs checking against the PDF |
| [10.1093/bioinformatics/btaf674](https://doi.org/10.1093/bioinformatics/btaf674) (PMID 41429577) | Q1 | `supports` | `analogous_mechanism` | `weak` | "Evaluation by precision-recall analysis gave an area under the curve (AUPRC) of 0.8, indicating that SIGNAL accurately recapitulates TLM knockout phenotypes." | the telomere evaluation with its positive class and base rate stated, against an all-positive network (which predicts every path positive, the majority-direction baseline) and with the telomere genes' own knockouts excluded from the sign features | a direction task, so an unsigned propagation has no prediction to compare and Q1 is not reached; the AUPRC of 0.8 comes with no positive class or base rate, and with 456 'long' against 37 'short' pairs a constant predictor would score about 0.925 if 'long' were positive; those pair counts also contradict the gene counts (63 short-phenotype genes, 38 long), and the discussion calls the same figure an AUC; the knockout-signature reconstruction (precision-recall area 0.87) excludes the knockout's own features in training but also reports no base rate; the method rests on negatives being rare, the fourth row developed in that regime |
| [10.1038/s41467-022-30684-y](https://doi.org/10.1038/s41467-022-30684-y) (PMID 35654811) | Q1 | `no_bearing` | `background` | `moderate` | "Here we develop a recurrent neural network framework constrained by prior knowledge of the signaling network with ligand-concentrations as input and transcription factor-activity as output." | the same cross-validation with the network constraint removed (a dense or randomly sparse recurrent network with as many parameters) and with the prior edge signs removed or permuted, r reported per fold | the abstract reports no model without the prior network and no unsigned variant, so whether the topology or its signs contribute is not shown; the readout is transcription factor activity, not a phenotype; whether the cross-validation (r = 0.8) holds out whole ligands is not stated; the knockout result (r = 0.8) is on synthetic data whose generating network is not stated. The full text is in PMC (PMC9163072) and would decide whether a network ablation exists; it was not fetched, since even a positive ablation on transcription factor activity would not reach Q1's phenotype comparison |
| [10.1073/pnas.1720589115](https://doi.org/10.1073/pnas.1720589115) (PMID 29925605) | Q1 | `supports` | `analogous_mechanism` | `moderate` | "We find that simple dynamically agnostic models are sufficient to recover the strength and sign of the biochemical perturbation patterns observed in 87 biological models for which the underlying kinetics are known." | on the same 87 models, a sign-blind propagation beside the signed one for strength, and for direction the accuracy set against each model's majority-direction rate; for Q1 proper, a phenotype readout with unsigned diffusion run on the same network | the comparison it runs is topology against full kinetics, not signed against unsigned, so Q1 is not reached; the 65-80 percent and the ~80 percent chemotaxis figures come with no majority-direction baseline in the abstract or significance statement, and our own sign check shows why that matters (signed response 0.615 against 0.806 for always guessing the majority direction); the full text is not served through PMC, so the methods, the network sizes and whether the models contain frustrated loops are unread |
| [10.3390/e26020161](https://doi.org/10.3390/e26020161) (PMID 38392416) | Q2 | `no_bearing` | `background` | `moderate` | "negative cross-correlations have become pyramidally rare in the past three decades" | nothing: the network is US foreign exchange rates, inferred from detrended cross-correlation, with no biology and no phenotype | everything about Q1; it is kept only as a third instance of signed-network method development on a negative-sparse, balance-satisfying network |
| [10.1093/bib/bbae573](https://doi.org/10.1093/bib/bbae573) (PMID 39523622) | Q1, Q2 | `supports` | `same_construct_other_domain` | `weak` | "combined with balance theory and state theory, molecular features are extracted from the point of social relations through the propagation and aggregation of signed graph attention network" | an ablation isolating the signed graph attention from the topological embedding, the denoising autoencoder and the GBDT classifier, and an unsigned baseline on the same network; the abstract reports neither | everything about attribution, and whether any of it holds on a network that violates balance, which ours does at 26.9% of edges |
| [10.1093/bib/bbaf062](https://doi.org/10.1093/bib/bbaf062) (PMID 39976387) | Q1 | `supports` | `same_construct_other_domain` | `moderate` | "CSGDN uses a signed graph diffusion method to uncover the underlying regulatory associations between genes and phenotypes" | an unsigned diffusion baseline on the same graph and split, and an ablation separating the signed diffusion from the contrastive objective; they report neither | whether the gain comes from the signs or from the contrastive views, and whether anything survives when the signed graph is a mechanistic substrate rather than the label graph itself |
| [10.1016/j.neunet.2021.04.007](https://doi.org/10.1016/j.neunet.2021.04.007) (PMID 33906083) | Q1, Q2 | `no_bearing` | `background` | `strong` | "we obtain some sufficient conditions which can guarantee that networks with signed graph topologies realize bipartite synchronization under any initial conditions and arbitrary switching signals" | nothing: it is a control-theory result about coupled reaction-diffusion systems, with no biological network, no phenotype and no unsigned comparison | everything about Q1, but it supplies the condition under which signed dynamics reduce to unsigned, which is testable on our graph |
| [10.1186/s12915-024-01968-0](https://doi.org/10.1186/s12915-024-01968-0) (PMID 39148051) | Q1 | `supports` | `same_construct_other_domain` | `weak` | "A novel strategy for propagating signed message in signed networks addresses heterogeneity and consistency among nodes connected by signed edges" | an ablation replacing their signed propagation with an unsigned one, same features and same split; the abstract reports neither | whether the reported AUROC of 0.9742 owes anything to the signed strategy, and whether any of it transfers off a similarity-feature bipartite graph |
| [10.1186/1756-0500-7-516](https://doi.org/10.1186/1756-0500-7-516) (PMID 25113603) | Q1, Q2 | `supports` | `analogous_mechanism` | `weak` | "the aggregation method we used is limited to a specific class of causal network models called \"causally consistent\", which is equivalent to the notion of balance of a signed graph used in graph theory" | a held-out comparison of their signed aggregation against an unsigned random walk on the same networks and the same readout; they report neither | whether an unsigned walk would have scored the same, which is our whole question |

## How the task was paced (7 October 2026; the chain ended that day at slot 19 of 19)

One paper per firing, each firing scheduled about five minutes after the last, through a
one-shot self-directed reminder rather than a background shell. A firing did nothing but
read one source, write one row, push the file and schedule the next. If any registered job
under `runs/jobs/` needed attention, the firing handled that and skipped the paper.

The limit was enforced by `scripts/literature_pacing.sh`, not by intention; the script is still in the
repository with the same limits. The firing had to call it with `claim` before reading anything, which
checks and consumes the slot in one step, so a firing could not read a second source by calling the gate
twice. The gate refuses inside 300 seconds of the last appraisal and refuses outright after 19 appraisals,
which was the number of PubMed records matching the Q1 query. A refusal meant no source was read that
firing. The chain would also have stopped on a message from the author or when a question was closed.

### Handoff to a separate session (7 October 2026, 17:55 UTC)

This section is the handoff as written that afternoon. The chain ended the same evening when the cap was spent (slot
log below), so the ownership and seeding instructions here are history and no session owns the file now.

The paced chain was stopped in the experiment session at the user's request after slot 10 of 19 (nine rows and one
replacement search), so that it can continue in a session started after the user connected a Consensus Pro account.
From here on that literature session owns this file; the experiment session reads it but does not edit it.

The gate's state lives in runs/literature_appraisal/pacing_state, which git ignores, so a fresh clone starts the count
at zero. Before the first claim in the new session, seed it with the count spent here:

    mkdir -p runs/literature_appraisal
    printf 'last_appraisal_epoch=0\nappraisals_consumed=10\n' > runs/literature_appraisal/pacing_state

Then each firing claims one slot with `bash scripts/literature_pacing.sh claim` and spends it on one source or one
search, under the rules in this file. The next source is the one entry left in the replacement queue (Ourfali 2007);
after it, the next slot goes to a new mechanism-named search. Commit only this file, and pull before every push,
since the experiment session pushes to main as well. The literature session runs no experiment jobs: its container
has no runs/ directory, so scripts/resume_jobs.sh has nothing to relaunch there, and it should not register any.

### Slot log, literature session

The gate's state is not in git, so the count is repeated here. A fresh clone seeds `appraisals_consumed` from the
last line of this list.

- Slot 11, 7 October 2026, 18:00 UTC: Ourfali 2007 appraised as PMID 17646318. Slots spent: 11 of 19.
- Slot 12, 7 October 2026, 18:29 UTC: one Consensus search, 20 records, five queued. Slots spent: 12 of 19.
- Slot 13, 7 October 2026, 18:38 UTC: Mottaqi 2026 appraised as DOI 10.64898/2026.04.29.721775. Slots spent: 13 of 19.
- Slot 14, 7 October 2026, 19:00 UTC: Silverbush 2019 appraised as PMID 31289271. Slots spent: 14 of 19.
- Slot 15, 7 October 2026, 19:08 UTC: Martin 2014 appraised as PMID 25015298. Slots spent: 15 of 19.
- Slot 16, 7 October 2026, 19:19 UTC: one Consensus search on the relation-typed half of Q1, 20 records. Slots spent: 16 of 19.
- Slot 17, 7 October 2026, 19:27 UTC: Huang 2024 (TxGNN) appraised as PMID 39322717. Slots spent: 17 of 19.
- Slot 18, 7 October 2026, 19:36 UTC: Venkatesh 2026 appraised as PMID 42635203. Slots spent: 18 of 19.
- Slot 19, 7 October 2026, 19:44 UTC: Mellina Andreu 2025 appraised as PMID 40446589, from the abstract only.
  Slots spent: 19 of 19. The cap is spent and the chain has ended.

### Triage checks: the original four and three additions

The replacement-queue section refers to "the four checks recorded at the top of the rows". They were never in this
file. They come from the firing prompt that set the experiment session's check-ins (16:43 UTC, 7 October 2026), and
the author supplied the wording at 19:06 UTC:

"Four checks have decided every row so far: whether the sign is a mechanistic edge property or the association label
being predicted; whether the propagation runs over a substrate carrying no label information or over the label graph
itself; whether the split holds out whole entities or is transductive; and whether the method assumes structural
balance, which a stoichiometric metabolic graph violates by construction at 26.9% of edges."

The 26.9% is quoted as the prompt gave it and was not re-measured for this entry. Numbered as the notes use them:

1. Is the sign a mechanistic edge property, or the association label being predicted?
2. Does the propagation run over a substrate carrying no label information, or over the label graph itself?
3. Does the split hold out whole entities, or is it transductive?
4. Does the method assume structural balance?

Checks 5 to 7 are additions by the literature session, in use from slot 11. None of them was in the original.

5. Is the signed component isolated: the same pipeline run without signs or with signs permuted, on the same
   network and split?
6. Where signs are fitted, are they kept apart from the outcome they are scored on?
7. Is each direction or classification figure reported beside its base rate, the score of always predicting the
   majority class?

Correction, 7 October 2026, 19:06 UTC. Slots 11 to 14 were triaged against a reconstruction that this list
replaces. The reconstruction had check 1 right, merged original checks 2 and 3 into one, left out original check 4
as a check and numbered the three additions 3, 4 and 5. Check numbers in the slot 12 search section and in the notes
on 10.64898/2026.04.29.721775 and 31289271 have been renumbered to the list above. The three rows written in those
slots, against the original four:

- 17646318: check 1 holds, since the signs sit on physical interactions, though they are fitted (check 6 fails).
  Check 2 fails in part, because the fitted signs carry the knockout effects that are scored. Check 3 fails: one or
  five pairs are hidden and the rest of each knockout stays in the fit. Check 4 is not established: a pair is scored
  only when its paths agree (relayed) and no balance measure is reported.
- 10.64898/2026.04.29.721775: checks 1 and 2 fail. Check 3 fails for the sign tasks, which split random edges, and
  holds for the drug-disjoint setting. Check 4 fails, since balance is imposed by pruning.
- 31289271: checks 1, 2 and 3 hold. Check 4 does not arise, because the network carries no signs.

No direction, bearing or weight changes as a result. The queue order from slot 12 also stands, with one caution
added: if Martin 2014 uses the framework of the first row, it is restricted to the balanced case and fails check 4.

### Note on the first row

The paper is a methods note, not a benchmark, so its weight is `weak` and its bearing is
`analogous_mechanism`: it compares two aggregation algorithms on causal biological networks
and never runs an unsigned walk as a baseline. What it supplies is the standard name for the
property this project measured by hand. Signed-graph balance, which the authors call causal
consistency, is the condition under which the signs carry no structure of their own: a
balanced signed graph is switching-equivalent to the all-positive graph, so propagation over
it differs from unsigned propagation by a node-wise sign that a linear readout absorbs. If
our graph is close to balanced, the null result in `docs/records/2026-10/graph_content_null_results.md` has
a stated cause rather than an open puzzle.

**Where this does not apply.** Balance is a condition on the sign product around each cycle,
so a sign-homogeneity count at destinations is not a balance measurement either way. The test
is the frustration index, or its cheap exact check for balance: two-colour the nodes so that
every positive edge joins same-coloured nodes and every negative edge joins differently
coloured ones, by breadth-first search per component, and count the edges that fail.
`experiments/measure_signed_graph_balance.py` does this. When this note was written (7 October 2026,
morning) the script read the stored edge table of `data/processed/graph` and returned zero frustrated
edges, a vacuous result: the stored table has no negative edges at all, since the negative signs are
derived inside the encoder. Later the same day (commit e1d03ca) the script was changed to add the derived
depletes_substrate relation by default, as the encoder's signed_stacked_adjacency does, so it now measures
the relation stack; `--stored-edges-only` keeps the table-only count. The measurement on the stack is
reported under "The pattern across the five rows" below.

## Queue for Q1

Nineteen PubMed records match `("signed network" OR "signed graph" OR "signed networks") AND
(propagation OR diffusion OR "random walk")` in title or abstract. Appraised: 25113603, 39148051, 33906083, 39976387, 39523622, 38392416, 29925605, 35654811, 41429577, 17646318.
Set aside as out of scope on the abstract, with the reason:

- 28297881, 31661504 — epidemic and information spread on social signed networks; no
  biological network and no phenotype readout
- 28129187 — antisynchronization control of coupled reaction-diffusion neural networks; a
  multilayer signed graph used as a coupling topology, not a predictor
- 35131567 — signed network representation scored on sign prediction and link prediction,
  not on a phenotype label; keep for Q2 if the node-proximity metric reports sign mixing

Superseded unread on 7 October 2026 by the replacement query below, not discarded: 35364845, 40103114,
40680519, 36049951, 42481621 and the four records beyond the first fifteen. They matched only the generic phrase,
and the slots are better spent on the candidates the mechanism-named query found; read them only if the cap allows
after the replacement queue is done.

### Replacement queue (slot 7, one Consensus search, 10 records)

Query, run through Consensus because it matches meaning rather than phrase: "propagating gene knockout or
inhibition effects through a signed signaling or metabolic network outperforms unsigned network diffusion for
predicting phenotype or disease genes". The free tier returns no PMID or DOI, so candidates are listed by first
author, year and journal, and the firing that reads one resolves its PMID in the same single metadata call. Triage
used only the search records, against the four checks recorded at the top of the rows.

Remaining to read: none. The four queued records are appraised: 29925605 (slot 8), 35654811 (slot 9), 41429577
(slot 10) and 17646318, Ourfali 2007 (slot 11). The triage note for Ourfali, kept for the record: assigns activation
or repression to explain knockout expression effects in yeast; same risk as Signorini 2025 (PMID 41429577), signs
fitted to the knockouts they explain, and its readout is expression, not phenotype. Both points held on reading.

Set aside from this search on the record, with the reason:

- Cowen, 2017, Nature Reviews Genetics; Visonà, 2024, Briefings in Bioinformatics; Lee, 2008, Nature Genetics:
  unsigned propagation throughout. Background for the unsigned baseline, no signed component to test. Lee 2008
  is the standard citation that unsigned functional networks already predict loss-of-function phenotypes, which
  is the bar a signed method has to clear.
- Pan, 2024, Briefings in Bioinformatics (a contrastive signed graph diffusion network): already appraised as
  PMID 39976387. Slot 7 first listed it as a fourth paper of the association-label type; it is the same paper,
  not a new one.
- Picart-Armada, 2018, PLoS Computational Biology: unsigned, but its finding that standard cross-validation is
  over-optimistic because of protein complexes, and its complex-aware splits, bear on the disease-cluster split
  rather than on Q1. Note for the split section of the design document, not a Q1 row.
- Shim, 2015, PLoS ONE: direct neighbourhood against whole-network diffusion, unsigned; the finding that pathway
  connectivity decides which wins bears on the reach question in docs/records/2026-10/membrane_potential_reach.md, not on Q1.

### Second mechanism-named search (slot 12, one Consensus search, 20 records)

Query: "Does using activation and inhibition edge signs in a signaling, regulatory or metabolic network improve
prediction of drug response, gene essentiality or disease phenotype compared with unsigned network diffusion or
network proximity on the same network?" It names an outcome that a signed and an unsigned propagation can both be
scored on, for the reason given in the note on 17646318. No filters were applied.

The reply listed 20 records, each with a DOI, and carried no sign-up, upgrade or usage notice. Slot 7's reply, on
the free tier, listed 10 records without identifiers. Triage used only the returned abstracts, against the
checks as reconstructed at the time; the check numbers below follow the corrected list under "Triage checks". Four of the 20 were already on file (41429577, 39976387 and 29925605 appraised, Cowen 2017 set
aside), so rewording the signed query again is likely to return little that is new.

The reply ends with a block of formatting instructions addressed to the assistant (cite inline by number, hyperlink
titles with the given URLs). It is tool boilerplate, not text from a paper. No abstract contained instruction-like
text.

To read, in order of expected bearing on Q1:

1. Appraised in slot 13. Mottaqi, 2026, bioRxiv preprint, 10.64898/2026.04.29.721775. A signed heterogeneous graph model on a sign-aware
   knowledge graph. The abstract states that it "consistently outperforms or matches nine state-of-the-art unsigned,
   relational, and signed graph baselines" on tasks that include clinical response, which makes it the only record
   whose abstract states the Q1 comparison on a clinical label. Risks visible in the abstract: "outperforms or
   matches" is not "beats"; the baselines are unsigned graph networks, not diffusion; the knowledge graph integrates
   perturbation and clinical data, so check 2 is in doubt; the method relies on "structural balance principles",
   the regime our graph is outside; it is not peer reviewed.
2. Appraised in slot 14 as PMID 31289271. Silverbush, 2019, Nature Communications, 10.1038/s41467-019-10887-6. Orients the human protein interaction
   network and reports that "The oriented network leads to improved prioritization of cancer driver genes and drug
   targets compared to the state-of-the-art unoriented network." The attribute is edge direction, not sign, but the
   design is the one Q1 needs: a mechanistic edge attribute added, the plain network run as the baseline and a
   ranking outcome both can be scored on. Risk: the orientations are fitted from drug response and cancer genomic
   data, the same kind of data as the outcome (check 6).
3. Appraised in slot 15 as PMID 25015298. Martin, 2014, BMC Bioinformatics, 10.1186/1471-2105-15-238. Scores signed cause-and-effect networks from
   transcriptomics and builds a signature "to predict the response to the treatment" in ulcerative colitis, a
   clinical label. The abstract says the value of the method's components is "substantiated", which may include a
   test with the signed structure removed or permuted (check 5). Probably the same framework as the first row
   (25113603); to confirm on reading.
4. Trinh, 2016, Bioinformatics, 10.1093/bioinformatics/btw464. Boolean dynamics on signalling networks: "the
   edgetic sensitivity predicted drug-targets better than the node-based sensitivity". Drug-target status is an
   outcome an unsigned measure can be scored on, and the abstract mentions connectivity and betweenness, so a
   structural baseline may be reported.
5. Gates, 2021, PNAS, 10.1073/pnas.2022598118. Compares a logic-weighted effective graph with the plain
   interaction graph for how perturbations propagate in 78 Boolean models. Mechanistic detail against topology
   alone, scored on the models' own dynamics, so the limit met in 29925605 is likely to apply.

Set aside from this search on the abstract, with the reason:

- Chen, 2025, Methods (10.1016/j.ymeth.2025.05.005); Nakis, 2025, Bioinformatics (10.1093/bioinformatics/btaf204);
  Xi, 2025, arXiv (10.48550/arxiv.2512.11927); Roy, 2020, Bioinformatics (10.1093/bioinformatics/btaa651): the sign
  is the label being predicted or the network being inferred (check 1), with no phenotype outcome.
- Vinayagam, 2013, Nature Methods (10.1038/nmeth.2733): infers interaction signs from genetic screen phenotypes, an
  annotation task with signs fitted to phenotype data (check 6) and no unsigned comparison. Background for where
  signed protein interaction networks come from.
- Thiele, 2015, BMC Bioinformatics (10.1186/s12859-015-0733-7); Le Bars, 2023, BMC Bioinformatics
  (10.1186/s12859-023-05429-3): sign-consistency methods that predict the direction of unobserved nodes, so the
  limit of the other direction tasks applies. Both bear on the design question in the note on 17646318 instead:
  Thiele separates strong from weak predictions, and Le Bars outputs "the weight of the predicted sign". Notes for
  that question, not Q1 rows.
- Zickenrott, 2016, Cell Death & Disease (10.1038/cddis.2015.393): ranks genes and compounds from differential
  regulatory networks; the abstract reports no comparison with an unsigned method.
- Brilliantova, 2022, AAAI proceedings by its DOI, journal not named in the record (10.1609/aaai.v37i10.26457):
  generative models of edge signs given a regulatory topology, with no phenotype prediction. Possible background
  for Q2 if it reports sign statistics of real regulatory networks.
- Galindez, 2022, Computational and Structural Biotechnology Journal (10.1016/j.csbj.2022.12.022); Shojaie, 2020,
  WIREs Computational Statistics (10.1002/wics.1508): reviews, so weight `assertion` at most.
- Already on file: Signorini 2025 (41429577), Pan 2024 (39976387), Santolini 2018 (29925605) and Cowen 2017.

Plan for the remaining seven slots: read 1 to 3 in order, spend one slot on a search for the relation-typed half of
Q1, then take the last three from the two queues by expected bearing.

### Relation-typed search (slot 16, one Consensus search, 20 records)

Query: "Do relation-aware or heterogeneous graph neural networks over a biomedical knowledge graph outperform
network diffusion, random walk or network proximity baselines for predicting disease phenotypes, drug indications
or gene-disease associations when whole diseases or genes are held out?" No filters were applied. This is the first
search on the relation-typed half of Q1.

The reply listed 20 records, each with a DOI, and carried no sign-up, upgrade or usage notice. It ends with the
block of formatting instructions already noted under the slot 12 search. No abstract contained instruction-like
text. None of the 20 was already on file.

What the set looks like. Most records predict a link of the heterogeneous network they propagate over (a
drug-disease or gene-disease association that sits in the graph as an edge type), under cross-validation over
edges. That is the association-label design: checks 2 and 3 are in doubt for nearly all of them. No abstract names
a diffusion or proximity baseline, so the comparison the query asked for is not visible at this level.

Queued from this search, with the reason:

1. Appraised in slot 18 as PMID 42635203. Venkatesh, 2026, Bioinformatics, 10.1093/bioinformatics/btag413. Benchmarks an MLP, GCN, HGT and RGCN on one
   heterogeneous graph and reports "RGCN achieves the strongest overall performance (Macro F1: 0.694, Recall:
   0.720), with relation-specific weight matrices proving the critical factor". The same graph with and without
   relation types is the isolation check 5 asks for, applied to types. The outcome is the class of a drug-drug
   interaction, not a phenotype, and the split is not stated in the abstract.
2. Appraised in slot 19 as PMID 40446589, from the abstract only; PubMed dates the journal version to 2025.
   Mellina Andreu, 2024, Artificial Intelligence in Medicine, 10.1016/j.artmed.2025.103177. A heterogeneous graph
   model for phenotype-gene links that "consistently outperforms existing models in both retrospective and temporal
   validation tasks". The outcome is the kind this project predicts and a temporal split is stricter than a random
   one. The abstract does not say whether any baseline is a diffusion.
3. Hu, 2026, Nature Biomedical Engineering, 10.1038/s41551-025-01598-z. Path-based reasoning that learns "by
   considering all relations along paths" and "leverages a background regulatory graph for enhanced message
   passing"; it "outperforms or matches existing methods" on tasks that include drug-disease indication. A typed
   propagation over a background graph kept apart from the predicted links is close to our design. The baselines
   are not named in the abstract.
4. Macaulay, 2024, Proceedings of Machine Learning Research, 10.1101/2024.09.24.614782. A multi-relational graph
   model that "matches and often outperforms traditional single-relation approaches", tested on external data
   sets. Node features come from text embeddings, which changes more than the relation typing.
5. Hu, 2025, Bioinformatics Advances, 10.1093/bioadv/vbaf187. A benchmark of 42 techniques on eight biomedical
   link-prediction data sets. It may hold typed against untyped comparisons at scale, all on transductive tasks.

Added from the appraiser's recall, not returned by any search. The identifier and every claim are unverified until
the slot that reads it:

- Appraised in slot 17 as PMID 39322717; the recalled DOI resolved to this paper and the recalled baselines were
  confirmed in the text. Huang, 2024, Nature Medicine, "A foundation model for clinician-centered drug repurposing" (TxGNN), DOI recalled
  as 10.1038/s41591-024-03233-x. Recalled as a relation-typed graph model on a medical knowledge graph, scored on
  indications and contraindications for held-out disease areas against baselines that include diffusion state
  distance, network proximity and untyped or typed graph networks. If the recall is right it is the most direct
  test of the relation-typed half of Q1 on a clinical label, with check 3 met and check 2 in doubt, since the
  graph holds the indication edges of the training diseases.

Set aside from this search on the abstract, with the reason:

- Gu, 2022 (10.1016/j.compbiomed.2022.106127); Zhao, 2025 (10.1016/j.ins.2024.121360); Zhao, 2021
  (10.1093/bib/bbab515); He, 2024 (10.1186/s12859-024-05705-w); Mary, 2026 (10.25258/ijddt.16.21s.106); Jia, 2024
  (10.1186/s12859-024-05841-3); Zeng, 2026 (10.1109/jbhi.2026.3679534); Borah, 2025 (10.64898/2025.12.25.696543);
  Li, 2023 (10.1093/bib/bbac578); Keichin, 2025 (10.1093/bib/bbaf369): association or interaction prediction on a
  network that contains the predicted edge type, compared with other methods of that kind (checks 2 and 3), with
  no untyped or diffusion variant in the abstract.
- Zhao, 2025, Briefings in Bioinformatics (10.1093/bib/bbaf555): tests "unseen drugs and diseases", so check 3
  holds, but the abstract names no untyped or diffusion baseline.
- Bang, 2023, Nature Communications (10.1038/s41467-023-39301-y): a random walk guided by semantic information
  against link-prediction models, up to 16.8% better on drug-disease association. A typed walk against untyped
  ones, on a transductive task. Next in line if a slot frees up.
- Mastropietro, 2023, Bioinformatics (10.1093/bioinformatics/btad482): a graph network for disease-gene ranking on
  an untyped interaction network. No relation types, so it does not bear on Q1. It bears on our null result from the
  other side: a learned model reported ahead of existing gene discovery methods on an untyped graph.
- Ye, 2025, Advanced Science (10.1002/advs.202412402): drug screening with a heterogeneous graph and expression
  data; several inputs change at once.
- Yue, 2019, Bioinformatics (10.1093/bioinformatics/btz718): a benchmark of untyped graph embeddings. Background
  for the untyped baseline.

Plan for slots 17 to 19, the best three unread entries across this search and the slot 12 queue:

- Slot 17: Huang 2024 (TxGNN), because it is the only candidate expected to run diffusion and proximity baselines
  on a clinical label with whole disease areas held out. If the recalled identifier does not resolve to that paper,
  the slot goes to entry 1 above.
- Slot 18: Venkatesh 2026, the typed against untyped comparison on one graph.
- Slot 19: Mellina Andreu 2024, the phenotype outcome with a temporal split.

Left unread when the cap is spent: Hu 2026, Macaulay 2024, Hu 2025 and Bang 2023 from this search, and Trinh 2016
and Gates 2021 from slot 12. The two from slot 12 dropped below these because both score Boolean models' own
dynamics or drug-target status under a signed logic with no unsigned variant visible in the abstract.

### Note on 39148051

The paper names our problem and does not measure it. Its signed propagation exists precisely
because nodes joined by signed edges disagree in sign, which is the condition measured on our
graph at 36% of destinations, so it is prior art for the aggregator work in task #24 (an item of the
experiment session's task list on 7 October 2026, not a repository identifier) rather
than evidence about it. Three things keep the weight at `weak`. The sign is a property of the
association label, the direction of an abundance change, not of an edge in a causal network.
The outcome is association and sign classification, not a phenotype from a perturbation. And
the abstract reports no unsigned-propagation ablation, so none of the 0.9742 AUROC can be
attributed to the signed strategy; a similarity-feature bipartite graph with XGBoost on top
can reach that figure without the propagation contributing anything.

What it does settle: a dedicated strategy for signed message propagation, in place of a plain
mean over signed neighbours, is published and not novel. Task #24 is therefore a measurement
on a mechanistic network rather than a new idea, which is the weaker and more defensible claim.

### Note on 33906083, and the balance question it closes

The row is `no_bearing` on Q1 and `strong` on weight, which is the point of keeping the two axes apart:
the paper proves its own claim properly and its claim is not about anything we are asking. It is
Lyapunov analysis of pinning control for coupled reaction-diffusion systems whose coupling topology is
a signed graph.

What it contributes is the term for the condition that would make our signed encoder redundant.
Bipartite synchronisation holds when a signed network is structurally balanced, and a balanced signed
graph is switching-equivalent to the all-positive one, so propagation over it differs from unsigned
propagation by a node-wise sign that a linear readout absorbs. Reading that against our construction
settles it on paper, without a run.

Our graph is frustrated at every stoichiometric edge, by construction. Balance requires a node
labelling in plus and minus ones with node_sign[source] * node_sign[target] equal to the edge sign for
every edge. Each substrate_of edge from metabolite m to reaction r carries +1 and so demands
node_sign[m] * node_sign[r] = +1, while the depletes_substrate edge the encoder derives from that same
edge runs r to m with -1 and demands the same product be -1. Every substrate_of edge therefore forms a
two-cycle of negative sign product with its own derived reverse edge: 34,791 such pairs on the
metabolic graph and 36,562 on the neuronal graph. No labelling satisfies them, so the graph is as far
from balanced as a signed graph gets, and switching equivalence does not apply.

That closes the balance thread opened by the first row. The signs are not reducible to an unsigned
graph, so the null result cannot be explained by the signs carrying no structure. It is explained, if
at all, by the encoder discarding the structure they carry, which is what the row-sum measurement in
docs/records/2026-10/membrane_potential_reach.md shows.

**Measurement that now has a point:** run `experiments/measure_signed_graph_balance.py` on the derived
relation stack rather than the stored edge table, to report the frustration per relation and confirm
the count above rather than deriving it. (Done later on 7 October 2026: the script measures the stack by
default since commit e1d03ca, and the counts are in the next section. The derived count above, 34,791
pairs on the metabolic graph, agrees with the measured 34,791 frustrated edges there; the neuronal count
above, 36,562, does not match the measured 38,958 of the next section, and which is right is left to the
owner, since neither was re-measured for this entry.)

### Note on 39976387, the nearest published analogue so far

This is the closest hit in the queue: signed graph diffusion, gene-phenotype associations, a held-out
link-prediction comparison and a reported gain of up to 9.28% AUC on Gossypium hirsutum. It still does
not answer Q1, for three reasons that are worth separating because each one is a difference between
their setting and ours rather than a flaw in their work.

The sign is a label, not a mechanism. Their edges are positive or negative gene-phenotype
associations, the thing being predicted. Ours are stoichiometric and regulatory signs on a metabolic
graph, which is the substrate the prediction propagates through.

They diffuse over the label graph; we diffuse over a mechanistic graph to produce labels. Theirs is
transductive link prediction on the association network itself, so part of the performance can come
from the structure of the labels. Our split holds out whole genes and whole disease clusters, and the
graph carries no label information at all.

The signed component is not isolated. The gain is reported for the whole method, signed diffusion plus
stochastic perturbation views plus a multiview contrastive loss, against other methods rather than
against its own unsigned variant. Nothing in the abstract attributes the 9.28% to the signs.

Taken with the rows above, Q1 is so far unanswered in the strict form: no paper in this queue reports
signed or relation-typed propagation on a mechanistic biological network beating unsigned diffusion
for a phenotype, with the baseline run and the signed component ablated. Two papers do the comparison
on association or similarity graphs without the ablation, one supplies the balance condition and one
has no bearing. If that holds through the rest of the queue, the strict form of Q1 is an open question
rather than a settled negative, which makes the unsigned random-walk baseline in
docs/records/2026-10/graph_content_null_results.md more unusual as a reported result than as a failure.

### The pattern across the five rows, which is more informative than any single one

Three of the five appraised papers (39148051, 39976387, 39523622) share one shape: a signed graph
neural network over a biomedical **association** network, scored on link or sign prediction, with a
headline figure reported for the whole pipeline and no unsigned ablation. None is a weak paper for its
own question; all three are weakly informative for ours, for the same three reasons each time, which
is why the firing instructions now name those three distinctions explicitly.

A fourth observation cuts deeper and is worth stating as a claim rather than a row. Two of those three
build on **balance theory**, 39523622 naming it outright, and 25113603 is about the aggregation
method's restriction to the balanced, or causally consistent, case. Balance is the assumption that
sign products around cycles are positive, and the published signed-propagation machinery for
biological networks leans on it or on its near-miss.

A stoichiometric metabolic graph violates balance by construction, not by accident. Every substrate_of
edge forms a negative two-cycle with the depletes_substrate edge the encoder derives from it, giving
34,791 frustrated edges of 129,577 (26.9%) on the metabolic graph and 38,958 of 143,079 (27.2%) on the
neuronal graph, measured by `experiments/measure_signed_graph_balance.py` on 7 October 2026 on the slice
graphs of that day (`data/processed/graph`, the 94,786 stored edges of the release v0.4 `graph` table plus
34,791 derived depletion edges, and the graph_neuronal build of the same day). The graph has been rebuilt
several times since (the v4 build; October builds under the v5 names that decision 9.106 rules are not v5; and
`graph_full_neuronal_split_binders_drugs_v5`, built on 5 November 2026 (decision 9.106) and rebuilt on 12 November
2026 from `graph_full_neuronal` down (`docs/data_layer_rebuild.md`), still under `membrane_potential_build =
computed_from_the_pools`, with the rebuild that decision 9.112 needs owed), so these are the counts of that
graph, not of the current one. So the balance-theoretic tools are unavailable here, and the papers that work
best on association networks do so partly because those networks are close to balanced.

That reframes the project's negative result. The question is not only whether signed propagation beats
unsigned diffusion, but whether it can when the signed graph is maximally frustrated, where the
switching trick that makes balanced signed propagation tractable does not exist. Nothing in the queue
so far addresses that case, which makes it the open question rather than a settled negative.

### State of Q1 when the cap was spent (7 October 2026)

Everything below is unreviewed, like the rest of this file.

Q1 asks whether signed or relation-typed propagation on a biological network has been shown to beat unsigned
diffusion for predicting a phenotype or a clinical label. Sixteen rows and three searches give this answer.

- Signs, literal wording: not shown. No appraised source runs a signed and an unsigned propagation on the same
  network and scores both on a phenotype or clinical label. The three mechanistic signed papers score direction
  (29925605, 41429577, 17646318), where an unsigned model has no prediction. The preprint that does run unsigned
  baselines (10.64898/2026.04.29.721775) predicts an edge sign of its own graph and changes architecture and edge
  types together with signs. The signed method for unbalanced networks (25015298) is compared with gene-level
  features, not with an unsigned propagation.
- Signs, strict form (a substrate without the labels, the same pipeline with the signs removed or permuted): open.
  Two reworded searches returned overlapping sets, so the comparison may not exist in print. That makes it an open
  question, not a settled negative.
- Relation types, literal wording: supported. One row of strong weight (39322717, a typed model ahead of diffusion
  and proximity baselines on indications with whole disease areas held out) and one of weak weight (42635203, typed
  against untyped on the same graph).
- Relation types, strict form: open. In 39322717 typing changes together with supervision and the graph holds the
  labels of the training diseases. In 42635203 typing is isolated, but on one run of a transductive task whose
  graph is 59.4% label edges.
- Edge direction, which is neither: one row of moderate weight (31289271), against a baseline below chance.

Rows and searches from the literature session:

| slot | source | direction | bearing | weight | how it was read |
|---|---|---|---|---|---|
| 11 | 17646318 | `supports` | `analogous_mechanism` | `weak` | abstract direct, body relayed by a summarising tool |
| 12 | Consensus search, 20 records | | | | |
| 13 | 10.64898/2026.04.29.721775 | `mixed` | `same_construct_other_domain` | `moderate` | abstract direct, body relayed by a summarising tool |
| 14 | 31289271 | `supports` | `same_construct_other_domain` | `moderate` | PMC full text |
| 15 | 25015298 | `mixed` | `analogous_mechanism` | `moderate` | PMC full text, tables flattened |
| 16 | Consensus search, 20 records | | | | |
| 17 | 39322717 | `supports` | `same_construct_other_domain` | `strong` | PMC full text, figures and supplement absent |
| 18 | 42635203 | `supports` | `same_construct_other_domain` | `weak` | PMC full text |
| 19 | 40446589 | `no_bearing` | `background` | `weak` | abstract only |

What to check by hand first, in order of how much rests on text that was not read directly:

1. 17646318: Table 1 of the cross-validation and the rule for undecided pairs, both relayed. The abstention
   precedent rests on them.
2. 10.64898/2026.04.29.721775: every figure outside the abstract, all relayed, in particular the label counts
   behind the 92.6% base rate and the drug-disjoint result.
3. 25015298: the pairing of method names with numbers in Tables 7 and 8, which arrived as flat lists of cells.
4. 39322717: where diffusion state distance and proximity rank in the figures, and the supplementary note on
   negative sampling.
5. 31289271: the exponents of the p-values, and whether "completely unoriented" strips the curated directions.
6. 40446589: the whole article.

Corrections made to this file in the literature session:

- The triage checks cited by the slot 7 section were never in the file. A reconstruction was used for slots 11 to
  14, then replaced by the author's original four, with three additions kept apart as checks 5 to 7.
- The running claim that published signed methods lean on balance and that nothing addresses a frustrated graph was
  corrected by 25015298, a signed method built for networks that are not causally consistent. The first row,
  25113603, turned out to propose such an extension as well (correction in the note on 25015298).
- At the author's request the bibliographic records of the sixteen appraised sources were added to
  docs/references.bib, as the exception under the status line describes.

Suggestions for the experiment session that came out of these rows. None was run here. The repository has since
gained experiments/score_directed_random_walk.py, experiments/score_trained_diffusion_readout.py and a sign
ablation in the linear-response encoder; their results are not in this file.

- Separate direction from sign with a directed unsigned arm (note on 31289271).
- Give the diffusion baseline a trained readout before comparing it with a trained encoder, so supervision is not
  confounded with the graph attributes (note on 39322717).
- Run the same encoder with signs removed or permuted and nothing else changed (check 5).
- Compute the smallest eigenvalue of the signed Laplacian of the derived relation stack as a continuous frustration
  measure (note on 25015298).
- If mixed-sign destinations are left undecided, report coverage beside accuracy (note on 17646318). If they are
  resolved, carry a sign-invariant quantity beside the signed value (note on 25015298).
- Report the majority-class score beside every direction or classification figure (check 7).
- Do not describe the null result as a general rule about unsigned walks (note on 39322717).

Queued and unread:

- From the slot 16 search: Hu 2026 (10.1038/s41551-025-01598-z), Macaulay 2024 (10.1101/2024.09.24.614782), Hu
  2025 (10.1093/bioadv/vbaf187) and Bang 2023 (10.1038/s41467-023-39301-y). The full text of 40446589
  (10.1016/j.artmed.2025.103177) is also unread.
- From the slot 12 search: Trinh 2016 (10.1093/bioinformatics/btw464) and Gates 2021 (10.1073/pnas.2022598118).
  Set aside there as notes for the design question on conflicting signs: Thiele 2015
  (10.1186/s12859-015-0733-7) and Le Bars 2023 (10.1186/s12859-023-05429-3).
- From the original PubMed queue: the records listed as superseded unread under "Queue for Q1".

Added 28 November 2026 (a Fable recheck of Q1 for docs/research_summary.md; fifteen queries on Consensus, PubMed and
Europe PMC, outside the slot cap of 7 October and not graded by the checks above). Three sources not in the rows bear
on the signs half of Q1. Yu et al. 2016 (PMID 26818006, doi 10.1186/s12918-015-0243-2, full text read, figures and
supplement not): a signed directed KEGG network (edge weight +1 or -1), a drug-disease score over signed shortest
paths, and its own unsigned variant ("without 'effect type', paths ... without 'effect type' and 'effect direction',
and disease genes without their regulated states"), scored on CTD therapeutic drug-disease associations: "PDOD shows
better performance than PDD in the prediction of answer drugs for diseases except for Parkinson disease" (nine
diseases); shortest paths and not diffusion, signs removed together with direction and disease-gene states, no AUC
values or tests in the text; proposed grade `supports`, `analogous_mechanism`, `weak` to `moderate`. Paull et al. 2013
(TieDIE, PMID 23986566, doi 10.1093/bioinformatics/btt471, main text read, Fig. 3 and supplement not): SPIA, "which
incorporates both directionality and the excitatory and inhibitory nature of the interactions", tried beside
undirected heat diffusion and PageRank on recovering paths without decoy links, not on a phenotype; "Diffusion
strategies performed comparably with the three competing methods" and the authors "opted to use the heat-diffusion
approach". Zhang et al. 2012 (doi 10.1145/2382936.2382979, abstract only): "Signed-NP and Signed-NPBi perform better
classification of gene expression and CNV data than standard network propagation", on co-expression correlation
graphs, not a mechanistic network. The literal wording for signs is therefore still "not shown" for diffusion on a
mechanistic network, with one near case by shortest paths; the strict form stays open. Record:
data/raw/public_pages/fable_2026-11-28/recheck_research_summary_q1/report.md.

Added 28 November 2026 (a Fable pass that read the queue above; outside the slot cap of 7 October 2026; every grade
below is that pass's own and unreviewed by the owner; record and saved pages:
data/raw/public_pages/fable_2026-11-28/q1_queue/report.md). The six queued sources from the slot 16 and slot 12
searches were read, and the two set-aside sources were read for the design question. Still unread: the full text of
40446589 and the superseded records of the original PubMed queue. (The quote check found this sentence overtaken by
the two additions below: the next reads 40446589 as the authors' arXiv manuscript, its version of record still unread,
and the one after triages the superseded records.)

| PMID / DOI | question | direction | bearing | weight | quoted sentence | to settle | leaves open |
|---|---|---|---|---|---|---|---|
| [10.1038/s41551-025-01598-z](https://doi.org/10.1038/s41551-025-01598-z) (PMID 41559192) | Q1 | `no_bearing` | `background` | `moderate` | "BioPathNet outperforms or matches existing methods across diverse tasks including gene function annotation, drug–disease indication, synthetic lethality and lncRNA–target interaction prediction." | the same model with every relation of the background graph merged into one type, and a diffusion or personalised PageRank baseline with a trained readout, on the zero-shot disease-area split | full text read (main text and methods; figures and supplement not). Every baseline is typed or task-specific (R-GCN, HGT, RAGAT, NBFNet, three embedding models, TxGNN, DREAMwalk, BIONIC, KR4SL, DeepLGP); no untyped network and no diffusion is run, so Q1 is not tested. The one analysis near it removes edges, not types: taking out each of the five largest relation types of the background graph "had no noticeable effect" on indication prediction but for one, and the authors conclude "the connectivity of the graph, augmented by the BRG, seems to be more critical for performance, rather than individual relation types", a reading that leans against typing mattering without testing it. Messages pass over the training label edges together with the background graph ("aggregate and send messages across all edges G1 ∪ G2"), so check 2 fails in part as in 39322717; check 3 holds for the drug task (TxGNN's disease-area split, five seeds) and fails for the gene-function and lncRNA tasks |
| PMID 40949928 (Proc Mach Learn Res 261:162-182; the peer-reviewed version of bioRxiv 10.1101/2024.09.24.614782) | Q1 | `no_bearing` | `background` | `weak` | "Interestingly, in the Random Split test case, SRG performed the best." | the same graph with and without relation-specific weights; the paper has neither | full text read on the PMC author manuscript (case study and appendix tables not). "Multi-relational" here means a graph holding seven association types; the network is a plain GCN with type-specific input layers for node types and text embeddings as node features, so edges are not typed in message passing. The "single-relation" baseline is the same network on one association type's edges, which is less graph, not an untyped model. Gene-drug AUC: isolated gene 0.95 against 0.31, isolated drug 0.92 against 0.81, random split 0.91 against 0.97. One run, no spread; the graph is the label graph (checks 2 and 5 fail; check 3 holds for the isolated-node sets) |
| [10.1093/bioadv/vbaf187](https://doi.org/10.1093/bioadv/vbaf187) (PMID 40980552) | Q1 | `mixed` | `same_construct_other_domain` | `weak` | "the general purpose graph embedding methods such as GraRep, Struc2Vec, LINE, etc. seem to be able to represent biomedical entities well, and outperform complex HGNNs in DDA and DDI prediction task" | the typed and the untyped models on the same multi-relation graph with seeds, and an entity-disjoint split | full text read (Figures 2 to 5 and the supplement not). A benchmark of nine typed networks and 33 baselines on eight link-prediction sets, one run each with no spread, the predicted edge type inside the graph (checks 2 and 3 fail, but for one leave-one-virus-family-out set). Table 6, AUC, best typed network against best general-purpose untyped embedding (the biomedical method BioERP left aside): CTD-DDA 0.947 against 0.965, DrugBank-DDI 0.908 against 0.925, NDFRT-DDA 0.977 against 0.963, STRING-PPI 0.972 against 0.909; those four sets hold one relation type, so what they show is that untyped embeddings are a strong baseline, not that typing fails. On the multi-relation ProGO-Net the typed networks rank well ahead of DeepWalk and node2vec (mean rank 936 against 1,861 or more). A random walk with restart is listed among the baselines; its figures are in plots that were not served |
| [10.1038/s41467-023-39301-y](https://doi.org/10.1038/s41467-023-39301-y) (PMID 37322032) | Q1 | `mixed` | `same_construct_other_domain` | `moderate` | "Compared to state-of-the-art link prediction models, our approach improves drug-disease association prediction accuracy by up to 16.8%." | the paper's own walk with the edge-type transition matrix switched off and nothing else changed, on the disease-category split; and a diffusion with a trained readout as a further arm | full text read (results on prediction and ablation, discussion, methods; other results skimmed) with the Source Data workbook. The design passes checks 2 and 3 for typing: "all the drug-disease treatment edges were removed from the biomedKG" before embedding, and one split holds out whole disease categories. Two of its baselines differ in edge typing: edge2vec, a walk with an edge-type transition matrix, and node2vec, an untyped walk. Their AUROC and AUPR figures are in the plots only; means over the ten runs of the Source Data, computed by this pass, AUROC edge2vec against node2vec: MSI random split 0.688 against 0.693, MSI disease-category split 0.615 (SD 0.064) against 0.575 (SD 0.040), HetioNet 0.763 against 0.750, KEGG 0.795 against 0.792. So edge typing alone gives no gain distinguishable from the spread, on graphs without the labels. The quote check found that this holds on unpaired means, and that paired by the Source Data's seed column HetioNet favours edge2vec by 0.013 AUROC (paired t 2.30, 9 df; ahead in 9 of 10 seeds), the text read not saying whether a seed is the same split for both models; for a Fable recheck. The paper's gain (0.944, and 0.820 on the disease split) comes from teleporting between drugs of similar ATC class and diseases of similar MeSH class: 0.905 without teleport, 0.885 with random teleport. ATC classes are themselves therapeutic groupings, so that layer is close to the label (an inference of this pass). Walk embeddings with a boosted-tree readout, not a diffusion or a message-passing encoder; the outcome is drug-disease treatment |
| [10.1093/bioinformatics/btw464](https://doi.org/10.1093/bioinformatics/btw464) (PMID 27587699) | Q1 | `no_bearing` | `background` | `weak` | "AUC values of the edgetic sensitivity measure were 0.628 and 0.609 in KEGG and WANG networks, respectively, whereas those of the node-based sensitivity were 0.516 and 0.501, respectively." | degree, betweenness or a diffusion score ranked on the same drug-target lists, and the same dynamics with all links made positive | full text read through Consensus (supplement not). Both arms are Boolean dynamics on the same signed network, edge removal against node knockout; no unsigned or structural measure is scored on drug targets (degree, feedback loops and betweenness appear only as correlates of sensitive edges), so Q1 is not reached, as the slot 12 triage expected. The update rules are random nested canalyzing functions, so the signs set the dynamics only through random logic; the node-based arm is at chance and the edge-based one at 0.61 to 0.63 |
| [10.1073/pnas.2022598118](https://doi.org/10.1073/pnas.2022598118) (PMID 33737396) | Q1 | `supports` | `analogous_mechanism` | `weak` | "the rank correlation of ιij(t) with the effective graph model, MEG (red), is consistently better than with the interaction graph model, MIG (blue)" | the two spreading models scored on an outcome outside the model (a drug response or a phenotype), with a diffusion as the plain baseline and the correlations printed with their spread | main text read on the PMC page (SI and figures not). The edge attribute is a logic-derived weight between 0 and 1, not a sign, and both arms are unsigned: paths weighted by edge effectiveness against a reachability cone on the plain interaction graph. The truth is the Boolean model's own simulated response to a bit flip and the weights are computed from that model's own rules, so the limit of 29925605 applies; it is the strength-of-response comparison that row lacked, with logic weights in place of signs. Shown for random networks, the 15-gene Arabidopsis model and seven drugs of a breast cancer model; every figure is in a plot. Support for the premise that mechanistic edge detail beyond topology predicts how far a perturbation spreads, none for a phenotype |

Where Q1 stands after these six, in this pass's reading. Signs: unchanged. None of the six runs a signed propagation
beside an unsigned one, so the literal wording stays "not shown" for diffusion on a mechanistic network (with the near
case of Yu et al. 2016, above) and the strict form stays open. Relation types, literal wording: still supported by
39322717 alone among the strong rows (the quote check found that the next addition regrades 39322717 to `mixed` at
`moderate`, which leaves no strong row, so the two are to be read together); 41559192 beats that model for indications
on the same split with another typed model and adds no untyped arm. Relation types, strict form: still open, and the
first like-for-like evidence on a substrate without the labels (37322032, source data) shows an edge-typed walk level
with an untyped one; the authors of 41559192 credit connectivity over relation types; 40980552 has untyped embeddings
ahead of typed networks by AUC on two of four single-relation sets. None of the three is a message-passing encoder
compared with its own untyped variant on held-out entities, which is what would settle it.

For the design question on conflicting signs (note on 17646318), from the two sources set aside in slot 12; abstracts
read, with the passages below taken from the full texts, which were searched and not read whole:

- Thiele 2015 (PMID 26510976, `thiele2015extended`) offers a vocabulary between resolving a conflict and abstaining.
  A prediction is whatever holds in every labelling consistent with the network and the data, and the abstract
  separates "strong predictions (e.g. increase of a node level) and weak predictions (e.g., node level increases or
  remains unchanged)". The text adds weak increase "when a species does not decrease, but increases in at least one
  admissible behavior, and does not change in another". For the encoder this is a third output at a mixed-sign
  destination: a one-sided statement (not down, or not up) where the admissible outcomes exclude one direction,
  instead of a forced sign or an undecided pair. It is a logical method on a discretised E. coli regulatory
  network, with no accuracy figure in the abstract, so it supplies the categories and no evidence that they score
  better.
- Le Bars 2023 (PMID 37626282) resolves the conflict by majority and keeps the margin. Its rules: "A node is signed
  “+” or “−”, following the majority sign from all its received influences", and "A node is signed “0”, either if it
  only receives 0-influences or if it receives the same proportion of signed { “−”, “+”} influences"; the weight is
  "the percentage ratio between the sum of the positive influences and the total number of parents". That is the
  second, sign-invariant quantity the note on 25015298 asked for, in its simplest form: the signed value with the
  share of inputs behind it, so an exact tie is reported as a tie and not as an absence of signal. Limits: influences
  are counted, not weighted by strength; the test is one pathway (HIF-1) with two expression data sets; and "MajS can
  predict 100% of unobserved species" is coverage, not accuracy.

Text addressed to an assistant: none in any article. The PubMed connector's replies carry an "Important Legal
Requirement" block telling the assistant how to attribute; it is tool boilerplate and was reported, not acted on.

Added 28 November 2026 (a Fable pass that did the six readings listed above under "What to check by hand first", each
from the source and not from a relay; outside the slot cap of 7 October, every grade below is that pass's own and
unreviewed by the owner; the rows and notes above are left as written). Record, with the saved copies and the quotes:
data/raw/public_pages/fable_2026-11-28/q1_owed_readings/report.md.

| row | read on 28 November 2026 | direction | bearing | weight | against the row above |
|---|---|---|---|---|---|
| 17646318 | full text in Consensus's copy (the publisher answered 403 twice), and the authors' data file | `supports` | `analogous_mechanism` | `weak` | grade stands |
| 10.64898/2026.04.29.721775 (not peer reviewed) | full text of version 2 from PMC (PMC13192585) and Supplementary Tables 3 to 12 | `supports` | `same_construct_other_domain` | `moderate` | direction was `mixed`; the quote check found the move open to question under the scheme's definition of `mixed` (on binary clinical response the best model by AUROC and AUPRC is the unsigned DGI), a grade question for a Fable recheck or the owner |
| 25015298 | Tables 7 and 8 as tables in the Europe PMC XML, and Additional file 1 (Tables S1, S2) | `mixed` | `analogous_mechanism` | `moderate` | grade stands |
| 39322717 | the supplementary information (Note 4, Tables S1 to S3) and Fig. 3 | `mixed` | `same_construct_other_domain` | `moderate` | was `supports`, `strong` |
| 31289271 | Europe PMC XML with the exponents, the Peer Review File, Supplementary Data 1, Fig. 5 | `supports` | `same_construct_other_domain` | `moderate` | grade stands |
| 40446589 | the authors' arXiv manuscript (arXiv:2402.01809v1, 2 February 2024), whole; the version of record is still unread | `supports` | `same_construct_other_domain` | `weak` | was `no_bearing`, `background`, `weak`; provisional; the quote check found `no_bearing`, or an `analogous_mechanism` bearing, as consistent with the text (the diffusion-type baselines are copied from another paper and typing is never isolated), a grade question for a Fable recheck or the owner |

1. 17646318. Table 1 as relayed is right in every cell (97.1, 2.9, 0 and 98, 1, 1 of 103; 96.5, 3.5, 0 and 96.9, 0.4,
   2.7 of 200 trials of five), and the whole counts in the note stand. The note's rule for undecided pairs is wrong. A
   hidden pair "was considered to be successfully predicted if all explanatory paths for it were consistent with its
   true effect", and pairs "remain undecided in the SPINE application since no explanatory path for them is predicted
   confidently": undecided means the fitted signs are not confident, not that the paths disagree. The nearer precedent
   for conflicting signs is the relaxed criterion of Table 2, a reliability-weighted majority of paths with "if the
   numbers are equal, we consider the pair as undecided". Table 2 also holds the coverage lesson in one row: the edge
   variant maximising the number of satisfied pairs is 47.6% correct, 0% incorrect, 52.4% undecided, "accuracy" 100%.
   The node variant, the one the paper recommends, scores 89.3%, not the abstract's 99%. No up or down counts are in
   the article; the authors' data file gives 63.3% up among the 24,457 genome-wide pairs (computed by the pass, not
   for the 103 mating pairs).
2. 10.64898/2026.04.29.721775. Posted 4 May 2026, version 2 on 11 May 2026, no peer-reviewed version in bioRxiv,
   Crossref, Europe PMC or OpenAlex on 28 November 2026: kept under the owner's 18 months, not peer reviewed, recheck
   by 4 November 2027. The label counts are confirmed ("11,896 indication and 148,061 contraindication edges (approx.
   1 : 12.4 ratio)"), so the 0.9256 base rate stands, and no majority-class score is printed. Supplementary Table 7
   puts the unsigned models at 0.956 to 0.965 accuracy (InfoGraph 0.689), the signed at 0.985 to 0.989, and on AUROC
   the best of all ten models is the unsigned DGI (0.9940; FLASH 0.9827). The drug-disjoint split holds out one drug
   of a pair, with 1:1 negatives. The note's p = 0.20 is FLASH against the runner-up, the relational HGATE; signed
   against unsigned there is 0.7960 against 0.7560 AUROC on DrugBank (p = 0.0164) and 0.7679 against 0.7388 on MUDI
   (p = 0.0116; one-sided Welch tests on three runs, as Methods 4.8 has them, though the captions of Supplementary
   Table 3 say two-sided, a contradiction in the source that the quote check found; best model of each class chosen
   per metric), on labels that are not in the graph. Hence `supports`, for signs and relation types together against
   neither: no run removes or permutes signs, the relational baselines hold the signs as relation types and tie the
   signed ones on DrugBank, and the classifier's hyperparameters were tuned on FLASH's embeddings. The relayed
   "stratification performed only by sign", "Table ??", "[?]" and empty balance section are not in version 2.
3. 25015298. Every number in the row and note is paired with the right method. Not in the note: for infliximab the
   transcript-layer genes score 0.80, 0.66, 0.72, 0.65, 0.68; the supplementary standard errors cover only the
   within-cohort cross-validation, so the cross-cohort figures carry none; one more patient classified correctly
   moves the backbone's 0.83 to the table's best, 0.85.
4. 39322717. Negatives equal the positives in number in training (Supplementary Note 4.3), and Supplementary Fig. 18
   varies the test ratio without naming the default, so the AUPRC base rate is 0.5 by inference: the quote check found
   that no saved text states the test ratio behind Supplementary Tables S1 and S2, and the untrained statistics' 0.41
   to 0.56 corroborate it. Diffusion state distance, proximity and the two divergence statistics score 0.41 to 0.56 in
   every split of Supplementary Tables S1 and S2: chance. The plain relational network scores 0.50 for indications on
   held-out diseases and a mean of 0.52 over the nine areas (0.64 for contraindications), so typed message passing
   alone is at the diffusion baselines' level for held-out indications, and TxGNN's lead there comes from its
   disease-similarity module (without it "the performance drops to 0.4 AUPRC"; the quote check found that the caption
   of Supplementary Fig. 12 names no task or split for the 0.4 and the panel was not viewed, so that the 0.4 is for
   held-out indications is an inference). For cardiovascular indications TxGNN (0.64) is below BioBERT (0.66) and Fig.
   3f prints "Comparable performance", against the row's quoted sentence. `moderate` by this file's wording for a
   baseline weaker than ours, as for 31289271. Check 7 is now judged: the base rate is 0.5 and is not printed beside
   the scores.
5. 31289271. The drug-target comparison is "Wilcoxon signed-rank test, p-value < 10^−12"; the driver lists 10^−37,
   10^−29, 10^−40 and 10^−47 against the gene background. "Completely unoriented" strips the curated directions: the
   authors' reply in the Peer Review File is "the unoriented network is a network with no directions", and
   Supplementary Data 1 holds the 33,756 curated directions among the 124,389 directed edges of the oriented network
   (27%), so the comparison is curated plus inferred directions against none. A random ranking was added to Fig. 5a in
   review, but its box runs to rank 20,000 on a network of 15,501 genes, so the note's arithmetic (8,837 against an
   expected 7,751) stands and the figure gives no like-for-like chance level. Fig. 5b, top 1% in AML, unoriented then
   oriented: AGO 0.387 and 0.490, CGC 0.219 and 0.297, the union list 0.510 and 0.632.
6. 40446589. The publisher page answered 403 to the shell reader; the article is not in PMC or Europe PMC, so the
   PubMed connector's full-text tool has nothing to serve; Consensus serves the arXiv manuscript, which was read whole
   at arXiv. The graph is the label graph (the HPO hierarchy plus 721,540 gene-phenotype links), typed by two edge
   kinds, split over random links; the baselines of its Table 1 (label propagation and GeneMANIA among them) are
   "extracted from" the HPODNets paper, on another HPO release, proteins instead of genes and 26 negatives per
   positive instead of 4 in training. In the temporal validation every AUCPR (0.59 to 0.80) is 9 to 12 points below
   the share of positives in its test set (0.69 to 0.89, computed by the pass from Table 2). Checks 2, 3, 5 and 7
   fail.

What this does to "State of Q1 when the cap was spent". Relation types, literal wording: no row of `strong` weight is
left; 39322717 is `mixed` at `moderate`, 42635203 `weak`, 40446589 `weak` on a manuscript. Signs, literal wording:
"not shown" stands for diffusion on a mechanistic network; the preprint supports signs and types together against
neither, on drug-drug interaction. The strict form stays open for both. Edge direction: one `moderate` row whose
baseline has no directions at all. Still owed: the version of record of 40446589.

Added 28 November 2026 (a Fable pass on the superseded records of the original PubMed queue; outside the slot cap of
7 October 2026; every grade below is that pass's own and unreviewed by the owner). The query under "Queue for Q1" was
rerun through the PubMed connector on 28 November 2026 and now returns 20 records, not 19. Besides the six appraised,
the four set aside and the five named as superseded, it holds five the file never named: 41758185, 42817499, 36044509
and 41904904 are "the four records beyond the first fifteen" (in PubMed since 27 February 2026, 1 October 2026, 31
August 2022 and 29 March 2026 by Europe PMC's creation dates), and 42994034 is new (created 6 November 2026). All ten
were triaged on their abstracts.

Set aside as out of scope on the abstract, with the reason:

- 35364845 (Yang 2022, Chaos), 36049951 (Li 2022, Chaos), 40103114 (Vendeville 2025, Phys Rev E): opinion and
  information dynamics on signed social networks (a triplex competition model, a Potts model, echo chambers); no
  biological network and no phenotype readout, as 28297881 and 31661504.
- 40680519 (Gu 2025, Neural Netw): node embeddings for signed bipartite graphs from e-commerce and peer review,
  scored on "link sign prediction"; the sign is the label (check 1), as 35131567.
- 36044509 (Shen 2023, IEEE Trans Cybern), 41904904 (Li 2026, Neural Netw): bipartite synchronisation control of
  coupled reaction-diffusion neural networks under a signed graph, as 28129187 and 33906083.
- 42817499 (Xiao 2026, Sensors): activity recognition from Wi-Fi channel state information; signed relations between
  subcarriers.

In scope, read and graded (two from the full text, one on its abstract):

| PMID / DOI | question | direction | bearing | weight | quoted sentence | to settle | leaves open |
|---|---|---|---|---|---|---|---|
| [10.1142/9789819824755_0057](https://doi.org/10.1142/9789819824755_0057) (PMID 41758185) | Q1 | `mixed` | `same_construct_other_domain` | `weak` | "Under the adjusted R2 criterion, 56, 57, and 55 models (out of 61) were correctly identified for the undirected, directed, and directed signed propagation methods, respectively (Table 1, Columns 1 and 2)." | the per-model results for the three networks so that the pairs that differ can be counted and tested, more than one perturbation per model, the chance rate of ranking the perturbed node first in networks of 7 to 77 nodes, and a readout that is a phenotype and not the perturbed node | Krishnan et al. 2026 (NORSP, Pacific Symposium on Biocomputing 31:784-798, a proceedings paper indexed in PubMed, CC BY-NC), read from the proceedings' own PDF: the methods, the BioModels results with Table 1 and the discussion in full, the knock-down application and the noise simulations skimmed; the supplementary table was not read, nor was the meeting's statement of its review. The one row at HEAD that runs one propagation on unsigned and signed versions of the same mechanistic networks: "For each Biomodel, three networks were constructed from the Jacobian: undirected, directed, and directed signed", 61 kinetic models from BioModels, sensitivity matrix S = (1 − α)(I − αG′)−1. The gaps are one to three models of 61 and change order with the criterion (perturbed node selected: 56, 57, 55; ranked first: "48, 49, and 51"; control of the dynamical system by the top-ranked node: 35/48, 33/49, 36/51), with no test, spread or seeds, so signs neither help nor hurt measurably. One knock-out per model (the species with the highest concentration), and nothing is held out ("it is not possible to use data splitting or cross-validation without changing the structure"). The task is the inverse one, recovering which node was perturbed from the shift in steady state, not predicting a phenotype. The networks, signs included, are read off each model's own Jacobian, so no curated sign can be wrong, which is the favourable case for signs |
| [10.1038/s41598-026-62819-2](https://doi.org/10.1038/s41598-026-62819-2) (PMID 42481621) | Q1 | `supports` | `analogous_mechanism` | `weak` | "Using generalized Lotka-Volterra dynamics, we find a strong correlation between negative net effects and species extinction." | the same extinction simulations scored with an unsigned measure beside the signed one (the net effect of the absolute-value matrix, or degree), with the extinction rate of an arbitrary species as the base rate, on empirical food webs and not only random matrices | Gómez-Ambrosi and Calleja-Solanas 2026 (Sci Rep), read as the authors' arXiv manuscript 2501.09190 version 3 of 16 November 2026, for its extinction application, discussion and methods, the formal sections skimmed (the journal's page is closed to this reader by its robots file, and the two texts were not compared). `supports` for the premise only, as 29925605: a signed, weighted, directed propagation measure (the Katz and PageRank family extended to signs) tracks an outcome of the dynamics the same matrix generates. No unsigned comparator is run, so Q1 is not reached; the networks are random ("our applications were tested on random interactions"), the result is a figure of extinction probabilities with no number in the text, and extinction in a simulated community is not a phenotype label |
| [10.1016/j.compbiolchem.2026.109551](https://doi.org/10.1016/j.compbiolchem.2026.109551) (PMID 42994034) | Q1 | `no_bearing` | `background` | `weak` | "These findings generate testable hypotheses; they do not establish clinical efficacy, pharmacological synergy or optimal doses." | the full text: whether any simulated quantity is scored against an outcome that was not used to build the network, and whether an unsigned variant is run | Tang et al. 2026 (Comput Biol Chem), the new record, graded on the PubMed abstract alone; the article is closed (OpenAlex: closed, no repository copy). A hand-curated signed regulatory network for prurigo nodularis ("158 molecular states and 125 regulatory relations") with "Static simulations" of 21 pairs of interventions. The abstract reports no comparison with an unsigned propagation and no held-out score, and the direction is `no_bearing` as reported in the abstract, as for 40446589 (the quote check found that the addition above on the owed readings regrades 40446589 on its author manuscript; the comparison is with its grade on the abstract) |

Against the checks, for 41758185: check 1 holds (the signs are those of the model's Jacobian). Check 2 holds in that
no label is an edge, with the caution that the network is derived from the system that generates the outcome. Check 3
does not hold: nothing is held out, by the authors' statement. Check 4 does not arise: no balance assumption is
stated. Check 5 holds, and this is the row's value: the same pipeline on the same networks without direction, with
direction, and with direction and sign. Check 6 holds, since the signs are not fitted to the outcome. Check 7 fails:
no chance rate is given beside the counts.

Where this leaves Q1. The superseded records do not change the answer under "State of Q1 when the cap was spent". For
signs in the literal wording it is still "not shown" for a phenotype or clinical label. 41758185 is nearer than any
row above in one respect, the isolation of the sign on a mechanistic network (check 5), and it shows no measurable
difference in either direction on a task that is not a phenotype; so it is a small null for the strict form, not an
answer to it. The original PubMed queue is now read or set aside in full: 20 of 20 records. No instruction-like text
was found in the three sources read; the PubMed connector's replies carry its standing notice to the assistant about
attribution, which was not acted on. Record: data/raw/public_pages/fable_2026-11-28/steiner_and_superseded/report.md.

Q2 and Q3 had no slot. For Q2, no appraised source reports the fraction of nodes that receive messages of both
signs. For Q3, nothing was searched.

### Note on 40446589, graded on the abstract alone

The article is not in PMC. The publisher page needed a permission in the author's app that was not answered, so
it was not opened, and no other route to the text was tried. The row therefore rests on the PubMed abstract.

The abstract describes "heterogeneous information networks and a convolutional neural network-based model for
graphs" for phenotype-gene links, the outcome this project predicts, with retrospective and temporal validation. It
names no baseline, gives no figure and does not say whether the phenotype-gene links used for training are edges
that messages pass over. Checks 1 to 7 cannot be judged. The grade is `no_bearing` because nothing reported in the
abstract tests typed against untyped propagation, which is how 35654811 was graded on its abstract.

PubMed dates the journal version to May 2025, where the search record gave 2024. No instruction-like text was
found in the abstract.

### Note on 42635203, relation typing isolated on a graph that is mostly labels

The full text was read from PMC (PMC13501307), all sections. Table 1 prints its counts in Indian digit grouping;
the six edge counts sum to the stated total of 1,679,387, checked here.

What it isolates. Six architectures are trained on one task, and the paper states "all models use the same input
features, training split, negative sampling technique, and edge MLP decoder." Two of them differ only in relation
typing. The heterogeneous GCN "operates on the full graph ... but treats all edge types identically during message
passing", and the RGCN "assigns a distinct weight matrix to each relation type". This is check 5 applied to
relation types, the comparison missing from 39322717. Macro F1 by architecture, from Table 2:

| model | graph | macro F1 | accuracy |
|---|---|---|---|
| MLP | none | 0.4216 | 0.7851 |
| GCN | drug-drug interaction edges only | 0.5915 | 0.8135 |
| GCN, untyped | full graph | 0.6259 | 0.8965 |
| HGT, typed attention | full graph | 0.6185 | 0.9181 |
| RGCN, typed weights | full graph | 0.6940 | 0.9521 |

Read as steps, the interaction edges alone add 0.170 over no graph, the biological context added without types adds
0.034, and typing adds 0.068 on top.

Why the weight is `weak` and the gain cannot be carried over.

- One run. No seeds, folds or standard deviations are reported anywhere, so none of the gaps has a noise estimate.
- The graph is mostly labels. Training edges of the predicted relation are 997,766 of the 1,679,387 edges, 59.4%,
  and only "validation and test edges were strictly excluded from message-passing connectivity". The biological
  substrate is the other 681,621 edges.
- Transductive, in the authors' words: "This study focuses on the transductive DDI prediction setting", and "An
  inductive evaluation involving entirely unseen drugs was not performed".
- The two typed models disagree on the primary metric. HGT is below the untyped GCN on macro F1 and above it on
  accuracy.
- A weight matrix per relation is also more parameters, and no size-matched untyped network is run.

An inference made here, not stated in the paper. On a graph where most edges are the label relation, the first
thing relation typing buys is the ability to treat label edges differently from biological ones. The untyped
network must push both through one transformation. The 0.068 may therefore measure the separation of labels from
substrate more than any distinction among biological relations. Our graph holds no label edges, so that source of
gain does not exist for us.

Against the checks. Check 1: no signs; the substrate relations are curated database relations. Check 2 fails. Check
3 fails. Check 4 does not arise. Check 5 holds for typing, with the parameter caveat. Check 6 does not arise. Check
7 fails for accuracy: no majority-class figure is given for a label set whose imbalance is 19,004 to 1, though the
paper says "accuracy alone is a misleading metric in this setting" and ranks on macro F1.

No instruction-like text was found in the article.

### Note on 39322717, typed message passing ahead of diffusion on held-out diseases

The full text was read from PMC (PMC11645266): main text and methods. Figures, equations and the supplementary notes
are not in the served text, and those hold the per-baseline numbers, the split details and the negative sampling.

What it is. A heterogeneous graph network with "a relationship-specific weight matrix" per edge type, trained on a
medical knowledge graph that is "heterogeneous, with 10 types of nodes and 29 types of undirected edges" (123,527
nodes, 8,063,026 edges), with a disease-similarity module added for diseases that have few neighbours. It predicts
indications and contraindications, of which the graph holds 9,388 and 30,675.

The comparison Q1 asks for is run, for relation types. "We compared TxGNN with eight methods": two divergence
statistics, "graph-theoretical network proximity approach, diffusion state distance (DSD)", three graph networks
(RGCN, HGT, HAN) and a language model (BioBERT). Three splits, in the order the paper presents them:

- Random drug-disease pairs: "three of eight existing methods achieving AUPRC > 0.80 and HAN as the best at 0.873
  AUPRC", against 0.913 for TxGNN.
- Random held-out diseases with all their drugs removed: gains over the next best method of 19.0% AUPRC for
  indications and 23.9% for contraindications.
- Nine held-out disease areas: "relative AUPRC gains of 0.5–59.3% (average 25.72%) across 9 disease areas for
  indications and 11.8–35.6% (average 18.67%) for contraindications."

What the text does not let a reader credit to relation typing.

- The untyped comparators are not trained. Diffusion state distance, proximity and the divergence statistics are
  unsupervised scores, while TxGNN is pretrained on every relation and fine-tuned on the labels. Typing changes
  together with supervision, pretraining and the disease-similarity module.
- The plain typed network is itself a baseline, and it is not always the runner-up: "BioBERT performed best for
  indication prediction in seven of nine disease areas, whereas RGCN was the best baseline for contraindications in
  eight of nine." For held-out indications the strongest competitor reads text and uses no graph. Where the
  diffusion baselines rank is shown only in figures.
- No run merges the relation types. "Ablation analyses confirmed that each component of the TxGNN Predictor is
  essential", with the components and numbers in a supplementary figure.
- The labels are edges of the graph. For a held-out disease area "all drug indications and contraindications were
  removed from the training dataset, along with a fraction of relationships between drug and other medical
  concepts", but the label edges of the training diseases remain, and during fine-tuning "Other relationship types
  remained in the KG to facilitate indirect information flow."

Against the checks. Check 1: there are no signs, and the typed substrate is curated biomedical relations, but the
two predicted relations are themselves edge types. Check 2 fails in part, as above. Check 3 holds: whole diseases
and whole disease areas are held out. Check 4 does not arise. Check 5 fails for typing. Check 6 does not arise.
Check 7 cannot be judged, since the negative sampling is in a supplementary note.

Two details that touch our encoder. The aggregation is the one our encoder uses: "we aggregated on the incoming
messages from neighboring nodes of each relation ... by taking the average of these messages", then combined the
relations. Without signs that average cannot cancel, so the paper is no evidence about the cancellation at
mixed-sign destinations. And the edges are undirected, so this row and 31289271 are evidence for two different
attributes, type and direction, neither of them sign.

The abstract's headline figures, 49.2% for indications and 35.1% for contraindications, were not found in the body
text as served, whose figures are the three sets quoted above. They may come from a figure.

No instruction-like text was found in the article.

Where Q1 stands after slot 17. In its literal wording the relation-typed half now has one supporting row of strong
weight: a typed model ahead of diffusion and proximity baselines on a clinical label, with whole disease areas held
out. In the strict form this file has used (a mechanistic substrate without the labels, the plain baseline run
through the same pipeline and the typed or signed component isolated) Q1 is still open, and for signs nothing
appraised so far reaches it in either form. The chain continues on the strict reading. It also bears on how the
null result is described: in this paper a trained typed model beats untrained diffusion by wide margins, which is
the opposite of our pattern. One paper with the confounds listed above does not settle why, but the null result
should not be written up as a general rule that an unsigned walk extracts all a graph has to give. It may reflect
our graph, labels or split.

### Note on 25015298, a signed method built for networks that are not balanced

The full text was read from PMC (PMC4227138), all sections. Reference numbers, figure numbers and most formula
symbols are missing from the text as served, and the result tables arrive as flat lists of cells, so the table
figures below rest on reading each method name with the seven numbers that follow it.

Check 4, and a correction to this file's running claim. The notes above say that the published signed machinery
leans on balance and that nothing in the queue addresses a frustrated graph. This paper does. Its predecessor was
"restricted to causally consistent networks (e.g., no negative feedback loops are allowed)", and two of the networks
used here are stated to violate that: "the xenobiotic metabolism network is not causally consistent", which
"further motivated our method that does not assume causal consistency of the backbone", and "The cell cycle model
contains many negative feedback loops, hence is not causally consistent". The paper equates the two terms: "a graph
is balanced if and only if all its cycles are positive. This property is called “causally consistent”". The
restriction named in the quoted sentence of the first row (25113603) is the one this paper removes. Whether the
first row belongs to the same framework could not be confirmed, because the reference list is not in the served
text.

Correction, 7 October 2026. The PubMed record of 25113603, fetched for the bibliography and not as an appraisal
slot, settles this. The two papers share authors (Martin and Sewer), and the first row's own abstract says its
algorithm "extends our published aggregation method to causally inconsistent network models". So both papers from
this group address networks that are not balanced. Earlier notes in this file describe 25113603 only by the
restriction it names, and the note on 10.64898/2026.04.29.721775 listed it among methods confined to the balanced
regime; that listing was wrong and has been removed. The first row's grades were not revisited.

How it handles signs. Node values on the signed backbone are fitted by least squares to the gene fold-changes: the
"smoothest" vector under the signed Laplacian with the measured genes as a boundary condition. The network-level
score is a sum of per-edge quadratic terms, chosen because "we should avoid canceling out (“destructive
interference”) cumulative signed edge scores". Two limits, the first stated in the paper and the second an
inference made here from the objective as described:

- Direction is lost: "the directionality of the edges has no more importance at this stage."
- The quadratic score prevents cancellation in the network summary, not at a node. A backbone node whose signed
  neighbours pull with equal strength in opposite directions still receives a fitted value near zero. So this is
  not a ready answer to the encoder's mixed-sign destinations; it is a precedent for carrying a second,
  sign-invariant quantity beside the signed value.

The paper also ties balance to the spectrum of the signed Laplacian (the symbols are stripped, so the exact
statement needs the PDF). The standard result is that the smallest eigenvalue of the signed Laplacian of a connected
graph is zero exactly when the graph is balanced. That eigenvalue, computed on our derived relation stack, would be
a continuous measure of frustration to set beside the count of 26.9% of edges. This is a suggestion from the
literature session, not something the paper applies to a metabolic graph.

Prediction of a clinical label. Patients' expression profiles are mapped to backbone values and classified, with
10-fold cross-validation repeated 5 times and each cohort predicted from the other. Mean G-performance (geometric
mean of sensitivity and specificity) over the two cross-cohort tests:

- Infliximab response in ulcerative colitis (Table 8; 20 responders and 27 non-responders before treatment over
  both cohorts). Backbone values: 0.68, 0.65, 0.83, 0.73 and 0.80 over five classifiers. All genes: 0.79, 0.58,
  0.63 and 0.80. Genes downstream of the single best node: 0.80 and 0.85. The best figure belongs to a gene set,
  not to the signed backbone, and the gaps are within what one or two patients change in cohorts of this size.
- Smoking status (Table 7). Backbone values: 0.86, 0.86, 0.91, 0.85 and 0.83. All genes and transcript-layer genes:
  from 0.00 to 0.88, with several classifiers assigning every sample of the other data set to one class. Genes
  downstream of the single best node: 0.89 and 0.90.

Why `mixed` and `analogous_mechanism`. The backbone features are the most consistent across classifiers for
smoking and are not ahead for infliximab response, where the paper's own text credits "NSC combined with the genes
underlying a single UBE and NSC based on the backbone values" jointly. Neither case compares a signed with an
unsigned propagation. The comparison run is network-derived features against gene-level features, so the signs'
contribution to prediction is not measured. The K statistic comes closest and does not fill the gap: "The edges of
the functional layer are randomly permuted (together with their signs)", and what is recomputed is the perturbation
score.

Against the original checks: 1 holds (signs are curated cause-and-effect relations), 2 holds (the backbone is
fixed before the data are seen: "this linear transform does not depend on the data"), 3 holds (whole cohorts held
out), 4 holds (no balance assumption). Check 5 fails, check 6 holds and check 7 is met by reporting sensitivity and
specificity separately.

No instruction-like text was found in the article.

### Note on 31289271, the first row where the plain network is the baseline

This is the first appraised source that runs the same propagation on a network with and without a mechanistic edge
attribute and scores both on a ranking outcome. The full text was read from PMC (PMC6617457), so the quotes below
are from the source. Figure numbers and the exponents of p-values are missing from the text as served.

What the design gets right. The attribute is added to a physical interaction network, not to the labels (check 1).
The scored outcomes are not edges of the network (check 2). The plain network is run through the same diffusion
(check 5). The orientations are kept apart from the outcome they are scored on (checks 3 and 6): for drug targets "We
oriented the network using only the cancer data sets", and for driver genes "We oriented the network leaving out one
disease set at a time". Check 4 does not arise, because the network carries no signs.

What limits it.

- The attribute is direction. The network carries no signs, so the paper bears on the relation-typed half of Q1 and
  says nothing about activation against inhibition.
- The baseline is below chance. A random ranking of 15,501 genes has an expected mean rank of 7,751 (computed
  here). The unoriented network scores 8,837, which is 1,086 ranks worse than random, and the oriented network
  scores 6,045, which is 1,706 ranks better. The reported gain of 2,792 ranks is therefore mostly recovery from a
  baseline that ranks true targets in the lower half. No chance level, top-k score or area measure is given for the
  drug-target test.
- The baseline may remove more than the inferred orientations. The network includes 33,756 curated directed
  interactions, and the comparison is against "a completely unoriented network". If the curated directions are
  stripped as well, the test does not show that the inferred orientations help.
- The driver-gene test gives figures for the oriented network only, for example "49% of the top 1% of the genes
  reported by the orientation-based computation are in the AGO positive list", and states that it "consistently
  reported higher fractions of driver genes and lower fractions of non-driver genes compared to the unoriented one"
  with the comparison shown in a figure. The significance tests printed are against the gene background, not
  against the unoriented ranking.
- Both tests diffuse against the orientation: "we flipped all directions in the (oriented) network, so that a
  diffusion process will follow a signal traversing up-wards in the network". The gain is specific to walking from
  effects back to causes.

Why `moderate`. The evaluation is held out and the baseline at issue is run, but that baseline performs below
chance and no spread over drugs is printed in the text.

What it suggests for our comparison. Direction and sign are separate attributes, and this paper is evidence for
direction alone. When this note was written, the note on our null result (docs/records/2026-10/graph_content_null_results.md) did not
say whether the random walk with restart follows edge direction or symmetrises the graph. It has since answered
(section "The baseline is undirected and the encoders are not", 7 October 2026): the walk symmetrises the graph and
both trained encoders follow the stored direction, so the signed encoder had been compared with a baseline that
lacks both direction and sign, and a directed unsigned arm is the comparison that separates the two. That arm is
`experiments/score_directed_random_walk.py` (docs/generated/directed_random_walk.md); its results are not in this file.

No instruction-like text was found in the article.

### Note on 10.64898/2026.04.29.721775, the stated comparison and why it does not transfer

This preprint (bioRxiv version 1, posted 4 May 2026, no journal version on record) is the first appraised source that
runs unsigned baselines beside a signed model on something it calls a clinical label. The abstract was read from the
bioRxiv record. The body was read through a fetch tool that summarises the page and covered the first 100,000 of its
100,163 characters, so the items below are relayed and each needs checking against the PDF before use.

- The clinical response task is "formulated as an edge-sign prediction task in both binary (indication, −1 vs.
  contraindication, +1)" and a three-class form. The labels are 11,896 indication and 148,061 contraindication edges
  of the knowledge graph, split "using a stratified split (0.8/0.1/0.1), with stratification performed only by
  sign".
- Unsigned baselines (BGRL, DGI, InfoGraph, GraphSAGE): "Homogeneous baselines were trained on an unsigned version
  of SIGMA-KG with all edge types and polarities discarded." Relational baselines (HGATE, DMGI): "Heterogeneous
  baselines utilized the full 12-relation multiplex structure." Signed baselines (SGCN, SNEA, SDGNN): "signed
  baselines and FLASH received the signed network, with edges labeled as +1 or -1."
- The task graph keeps the training label edges: "the training compound–disease edges and all remaining relation
  types in SIGMA-KG were retained." Validation and test edges are removed.
- Binary clinical response: FLASH accuracy 0.9893 ± 0.0003, 1.51% above HGATE (p = 0.0001). Three-class: the signed
  baseline SGCN is 0.22% above FLASH in accuracy (p = 0.002). Per-baseline values sit in supplementary tables that
  were not read. Three runs; standard deviations appear for FLASH only in the text that was read.
- Drug-drug interaction, the one setting with held-out entities ("a drug-disjoint split") and an outcome that is
  not a sign: on DrugBank FLASH has AUROC 0.7960 ± 0.0157 with p = 0.20 against the best baseline, and on MUDI the
  signed baseline SDGNN has accuracy 0.6989 against 0.6934 for FLASH (p = 0.445).
- No run with signs removed, made all positive or permuted was found, and none with the balance component removed.
- "Structural balance is enforced by pruning low-confidence edges involved in unbalanced signed cycles with sign
  product < 0." After pruning, "Across closed triads in the atlas, 99.6% were balanced".
- The abstract's 69.6% is 16 of 23 newly prioritised drug-disease pairs found in approval records afterwards, not a
  held-out score.

Why the direction is `mixed`. Where the label is itself a sign and the split is over random edges, the signed and
relational models are ahead of the unsigned ones. Where the outcome is unsigned and whole drugs are held out, the
lead over the best baseline is not distinguishable from zero. Three runs cannot separate no gain from a small one,
so that null is weak evidence as well, and the direction says only that the paper's own conditions disagree.

Why none of it reaches Q1. Checks 1 and 2 fail in the way they did for 39976387: the sign is the label, and the
model propagates over the graph that holds the training labels. A test edge between a drug and a disease sits among
training edges of that drug and that disease whose signs the signed models see and the unsigned baselines do not.
Check 3 fails for the sign tasks, which split random edges, and check 4 fails because balance is imposed by pruning.
Check 5 fails because the unsigned baselines drop edge types along with signs and use other architectures, so three
things change at once. Check 7: always predicting contraindication scores 0.9256 (148,061 of 159,957, computed
here), and no such baseline is printed beside the 0.9893.

What it adds for Q2 and for our graph. This is one more appraised source whose signed method lives in the balanced
regime, after 39523622 and 38392416, and the first to produce that regime by deleting the edges that violate it. On our metabolic graph the
violating edges are the derived depletes_substrate reverses, 26.9% of all edges, each in a negative two-cycle with
its own substrate_of edge. Pruning to balance would remove the stoichiometry the encoder exists to represent. The
fraction of nodes that receive both signs is not reported.

Odd text in the source, none of it instruction-like: unresolved "Table ??" references, a "[?]" citation, a
truncated reference and an empty section headed "Signed network balance semantics". The figure captions describe
paired t-tests and the methods describe unpaired Welch tests.

### Note on 17646318, the third direction task and a precedent for abstaining

SPINE is the third of the four mechanism-named candidates whose test is the direction of a knockout's effect, after
29925605 and 41429577. The same limit applies: a network without signs has no direction to predict, so the
comparison Q1 asks for cannot be run on this readout. The row is `supports` for the premise only, that signs placed
on a physical interaction network carry the direction of a perturbation's effect on expression.

The abstract was read from the PubMed record. Everything else comes from the publisher page through a fetch tool
that summarises the page, relays quotes of at most about 125 characters and stopped at "Interestingly, the" in
section 3.2. The items below are therefore relayed, not read, and each needs checking against the PDF before use.

- Data: the mating subnetwork defined by Yeang et al. (2004), "33 protein–DNA interactions, and 25 PPIs, covering a
  set of 149 knockout pairs", with expression from Hughes et al. (2000).
- Design: "at each iteration one or five knockout pairs were hidden", and "The accuracy represents the percentage
  of correct predictions among predictions made."
- Table 1 as relayed, in percent correct, incorrect and undecided. Leave-one-out, 103 trials: Yeang et al. 97.1,
  2.9 and 0; SPINE edge variant 98, 1 and 1. Leave-five-out, 200 trials: Yeang et al. 96.5, 3.5 and 0; SPINE edge
  variant 96.9, 0.4 and 2.7.

Those percentages correspond to whole counts, checked by running the arithmetic. Leave-one-out, 103 held-out pairs:
100 correct and 3 incorrect for Yeang et al.; 101 correct, 1 incorrect and 1 undecided for SPINE. Leave-five-out,
1,000 held-out pairs: 965 correct and 35 incorrect against 969 correct, 4 incorrect and 27 undecided. Two points
follow, both conditional on the relayed table being right.

The abstract's 99% is accuracy among predictions made (101 of 102, and 969 of 973). Counted over all held-out pairs
the two signed methods stand at 98.1% against 97.1% and at 96.9% against 96.5%, a difference of one pair in 103 and
four in 1,000. In the leave-five-out test SPINE has 31 fewer incorrect pairs than the baseline, and 27 of that
difference appears as undecided, not as correct. The counts are not paired, so they do not show which pairs moved.

That is a published precedent for the design question raised on 7 October, what to do at a destination whose
incoming signs conflict. A held-out pair is scored as predicted only when all of its explanatory paths agree
(relayed in paraphrase, not as a quote), and the rest are reported as undecided instead of being resolved toward one
sign. On the mating subnetwork that withholds 1 to 2.7% of pairs. On our metabolic graph the same rule would
withhold a prediction at the 36.6% of destinations that receive both signs (added 27 October 2026: the 7 October 2026
slice count, retired as evidence by the owner's ruling of that day; the share on the current graph is uncounted). The
precedent supports reporting
coverage beside accuracy; it does not show that abstaining is affordable here. The low undecided rate also fits the
earlier pattern, signed methods developed where sign conflicts are rare, though the paper as read reports no
balance or frustration measure.

Two cautions on the 99%. No count of up-regulated against down-regulated effects and no majority-direction baseline
was found in the part of the page that was read, and the hold-out unit is a pair, so the other pairs of the same
knockout and of the same affected gene stay in the fit. The cross-validated figure also belongs to the edge variant,
run for comparison with Yeang et al.; for the whole-network application (861 paths, 183 genes) the abstract reports
"high agreement with current biological knowledge", not a held-out accuracy.

No instruction-like or filler text was found in the abstract or reported from the page.

Where Q1 stands after ten rows. The replacement queue is finished and the strict form of Q1 is still unanswered.
Three of its four candidates scored direction, where unsigned diffusion has nothing to predict. The unsigned
propagation papers set aside from the same search (Cowen 2017, Lee 2008) score ranking, where a sign is not needed.
The two bodies of work are evaluated on different tasks, so a query asking whether signed beats unsigned keeps
returning one or the other. The next search therefore names an outcome both can be scored on (gene essentiality,
drug response, disease-gene or phenotype ranking) together with both comparators.

A second gap. Every slot so far has gone to the signed half of Q1. No search has covered relation-typed
propagation, for example message passing over a typed biomedical knowledge graph compared with diffusion or
proximity baselines on a held-out disease split. One of the remaining slots should.

### Note on 41429577, and the rarity of negative edges

The full text was read because its telomere-length validation is a phenotype readout. It does not reach Q1 for the
same reason as 29925605: the reconstruction predicts the direction of a knockout's effect from the fraction of
negative shortest paths, and a network without signs has no direction to give. The headline AUPRC of 0.8 cannot be
credited without the positive class and its base rate, and the paper's own pair counts make the base rate decisive
(456 'long' against 37 'short').

It bears on one design question raised on 7 October: whether exact cancellation at a node should be resolved toward
the negative message because negatives are rare. The paper's premise is the same rarity ("we hypothesize that negative
interactions are less prevalent than positive ones in physical interaction networks"), supported by curated counts in
signalling databases (yeast KEGG 136 positive against 53 negative; human kinase-phosphatase 2,506 against 923). Those
counts describe curated signalling edges, where a database records what was studied. In our graph the negatives are
structural, the derived depletes_substrate reverse of every substrate edge, so their frequency is set by stoichiometry
and not by biology's preference, and the rarity argument does not transfer.

The methods section of the PMC text contains a stray filler pangram ("The quick brown fox jumps over the lazy dog.",
twice). It is an editorial leftover with no bearing on the row, recorded only because the user asked that any odd or
instruction-like text found in sources be flagged.

### Note on 29925605, the first mechanistic-network row

This is the first row whose network is mechanistic rather than an association graph: each of the 87 models has
known kinetics, so the truth the topology-only prediction is scored against is the model's own response, not a
label that leaks through the graph. It passes checks 1 and 2 cleanly, and check 3 does not arise because nothing
is fitted. It still does not reach Q1, for a reason worth keeping: on a direction task an unsigned diffusion has no
prediction to make, so the comparison Q1 asks for only exists for the strength of a response or for a phenotype
ranking, and the abstract reports neither against a sign-blind model. Its headline accuracies also need the
majority-direction rate beside them before they can be credited. Our sign check on the HPO laboratory labels
(docs/generated/linear_response_sign_check.md, generated 7 October 2026 on the slice graph of that day) has the majority
direction at 0.806, above the untrained signed response at 0.615 (the "plain, 8 steps, pool" reading), so an accuracy
near 80 percent is uninformative until the base rate is known (added 27 October 2026: those two numbers are finding 10,
retired as evidence by the owner's ruling of that day and decision 9.103; the point that a base rate is needed does
not depend on their values). The paper is the best support so
far for the premise behind the linear-response encoder, that topology without kinetics carries the sign of a
perturbation's effect, and no support yet for the claim that this sign improves a phenotype prediction.

### Note on 38392416, and a problem with the queue

The paper is US foreign exchange rates and has no bearing on anything here; PubMed indexes it because
it appeared in Entropy. It is kept for one line in its abstract, that negative cross-correlations have
become rare in that network, and for identifying balanced strong triads. That is the third appraised
paper whose method is developed on a signed network which is negative-sparse and close to balanced,
after the two association-network papers that invoke balance theory. The signed-network toolkit was
built in that regime, social and financial networks among them, and a stoichiometric metabolic graph
is in the opposite one: 26.9% of its edges are frustrated and every stoichiometric edge is frustrated
by construction.

The queue itself is the problem now. `("signed network" OR "signed graph" OR "signed networks") AND
(propagation OR diffusion OR "random walk")` in title or abstract returns 19 records, of which six are
appraised and three of the remaining were already set aside on their abstracts. The phrase is generic,
so the recall is poor in the direction that matters: a paper that propagates inhibition through a
signalling network and never calls its graph signed will not match. Before the cap is spent on the
remainder, the query should be replaced with ones naming the mechanism rather than the formalism, for
example inhibition or repression together with propagation and a phenotype, or metabolic or signalling
network together with perturbation and prediction, and Consensus should be used beside PubMed since it
searches semantically rather than by phrase.
