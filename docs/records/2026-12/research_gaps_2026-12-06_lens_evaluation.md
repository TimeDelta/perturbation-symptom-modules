# Research gaps, lens "evaluation": labels and evaluation (technical)

> Filed on 9 December 2026 from the session's scratch directory at the owner's request ("push the analyses and
> research passes to the remote main also"). The evaluation lens of the research-gaps pass of 6 December 2026. Model:
> Fable 5.2 (`claude-fable-5-2`) throughout, as its transcript shows; finished. Checked independently on Fable (log
> `research_gaps_2026-12-06_lens_evaluation.check.progress.md`, verdicts in
> `research_gaps_2026-12-06/verify_verdicts_from_workflow_result.json`): 8 of its 9 gaps upheld, E6 not upheld as
> worded. The synthesis (`research_gaps_2026-12-06.md`) carries the verifier's corrections; this file is the lens as
> written. The filing note of `research_gaps_2026-12-06.md` gives the models of the whole pass, its checks and where
> each scratch path named here is filed.

Research pass on Fable (claude-fable-5-2), 6 December 2026, for the owner's request of that day: "can you please start a
fable research pass to help me identify the exact ideal clinical and technical research gaps for me to target with this
project?" Scope of this lens: learning from positive-unlabelled and noisy symptom labels, evaluation of
perturbation-response and phenotype predictors and preregistration and confirmatory testing in computational biology
and computational psychiatry. Nothing in the repository was edited. The project profile used for "fit" is
`gaps/profile.md` (repository read at commit e7dfc488); file and line references to the repository are from that profile
or from searches of the checkout made in this pass. Project phrases in quotation marks are either the repository's own
words (checked in the file named) or the wording of the profile summary passed to this pass, which is copied in
`pages_evaluation/profile_summary_as_briefed.txt` with the file lines the profile gives; the second kind describes the
documents and is not a verbatim line of them.

How to read each gap. "Stated by" lists peer-reviewed sources that say the point is open, each with a verbatim quote,
its identifier and whether I read the full text or the abstract only, with the saved copy named. Where no source states
the gap, the entry says "inference" and gives the reasoning. "Still open" reports what work of 2024 to 2026 did.
Saved copies are under `gaps/pages_evaluation/` (and `gaps/pages_genetic/` where a paper was already saved by the
genetic lens). Quotes from full texts the PubMed connector returned inline are in
`pages_evaluation/inline_fulltext_quotes.txt`.

The summary table and the ranking are near the end.

## E1. Predictors of perturbation outcomes are rarely shown to beat deliberately simple baselines on perturbations held out entirely, and the published evaluations leave enough freedom to make most methods look best

**Gap, one sentence.** In the benchmarks of 2025 and 2026, no deep or network-based predictor of the outcome of an
unseen perturbation did consistently better than the training mean or a linear model once every test perturbation was
kept out of training, and whether structured prior knowledge (a network) helps on real data under that split is
unsettled.

**Stated by.**
- Ahlmann-Eltze, Huber and Anders 2025, Nat Methods, PMID 40759747, doi 10.1038/s41592-025-02772-6. Full text read
  (PubMed connector, inline; quotes file). "None of the deep learning models was able to consistently outperform the
  mean prediction or the linear model"; "prediction of perturbation effects still remains an open challenge, as our
  present work shows. We expect that increased focus on performance metrics and benchmarking will be instrumental".
- Kernfeld, Yang, Weinstock, Battle and Cahan 2025, Genome Biol, PMID 41250104, doi 10.1186/s13059-025-03840-y. Full
  text read by sentence search (pages_evaluation/PMC12621394.txt). "it is uncommon for expression forecasting methods
  to outperform simple baselines"; "A key aspect of our evaluations is a nonstandard data split: no perturbation
  condition is allowed to occur in both the training and the test set"; "expression forecasting performance evaluation
  has enough degrees of freedom to show many methods as the best performer, or at least better than baseline, in ways
  that are not robust or generalizable"; "Future work should include strong baselines, especially the training data
  mean". On networks: "by other metrics, the mean, median, or empty network always remained among the top performers",
  while in simulated data "correctly specified structural models can successfully predict responses to unseen
  perturbations".
- Vinas Torne and others 2026, Nat Biotechnol ("Systema"), PMID 40854979. Full text read by sentence search
  (pages_evaluation/PMC13271886.txt). "While recent methods aim to infer effects of untested perturbations, their true
  predictive power remains unclear"; "common metrics are susceptible to these biases, leading to overestimated
  performance"; "generalizing to unseen perturbations remains a substantial challenge".
- Wong and others 2025, Bioinformatics, PMID 40407144. Full text read by sentence search
  (pages_evaluation/PMC12202205.txt). "understanding these increasingly complex models and evaluating their practical
  utility is lacking, along with simple but appropriate benchmarks to compare predictive methods".

**Still open (2024 to 2026).** Open, and the 2025 to 2026 work is what established it. The four papers above are all
from 2025 or 2026 and all report the negative result; Kernfeld 2025 and Systema 2026 add benchmark software, not a
method that closes the gap. All of this literature measures transcriptome readouts in cell lines (Ahlmann-Eltze:
"all datasets are from cancer cell lines"). I found no paper in these searches that runs the same design, held-out
perturbations against a mean or popularity baseline, with clinical phenotypes or symptoms as the readout; that last
statement is my inference from the searches listed in the progress log, not a statement by a source.

**Closest prior work.** Kernfeld 2025 (PEREGGRN: 11 perturbation datasets, held-out perturbations, mean and median
baselines, network-structure comparisons with dense and empty controls). For phenotype labels, Kulmanov and Hoehndorf
2020 (DeepPheno, PLoS Comput Biol, PMID 33206638, full text in pages_genetic/PMC7710064.txt), where the "naive" method
that predicts the most frequent classes for every gene scores Fmax 0.358 against 0.398 for the best model.

**Fit.** Strong for the design, with one condition. The registered test is this design moved to symptom labels: genes
held out by disease cluster and medications by a partition of mechanism targets, "drawn once and scored once"
(docs/preregistration.md:3434-3441); six baselines that include popularity and degree-scaled popularity
(docs/preregistration.md:184-189); model minus best baseline with a paired bootstrap over leakage groups; and H2, the
real graph against a rewired graph, which is the counterpart of Kernfeld's dense and empty network controls. The
project's own history already contains the negative result this literature reports ("on the slice no trained model beat
the random walk", docs/research_summary.md:173-211, a measurement on an earlier graph and so history only). What the
project can add is the first such test on symptom labels with a mechanistic, signed graph, reported whichever way it
comes out. What it needs beyond its design: nothing for the claim itself, but the held-out set is "not yet drawn" and
there is "no result on the current graph", so the fit is to a test still to be run. A null result is publishable here
only because the baselines and the split were fixed in advance (see E7).

**Clinical or technical.** Technical.

## E2. Network-based association predictors are rewarded for node degree and research attention, and evaluations that separate the two from graph content are the exception

**Gap, one sentence.** In predicting gene to phenotype, medication to target and similar links from biomedical graphs,
most of the measured performance can be reproduced from node degree or entity frequency alone, and "the impact of
degree distribution is largely ignored while evaluating new link prediction algorithms" (Yılmaz 2025).

**Stated by.**
- Yılmaz, Yorgancioglu and Koyutürk 2025, PNAS, PMID 40493194, doi 10.1073/pnas.2416646122. Full text (saved by
  the genetic lens, pages_genetic/PMC12184500.txt), read by sentence search. "a simple predictive model that uses bias
  as the only feature outperforms sophisticated models"; "this bias persists even when different network snapshots are
  used for evaluation"; "studies specifically investigating fairness and sources of bias in evaluating link prediction
  algorithms are relatively limited (20, 27), particularly in the context of network biology"; "Despite these efforts,
  the impact of degree distribution is largely ignored while evaluating new link prediction algorithms".
- Zietz and others 2024, GigaScience, PMID 38323677, doi 10.1093/gigascience/giae001. Full text
  (pages_genetic/PMC10848215.txt), abstract and introduction read. "performance attributable to factors other than
  degree is often only a small portion of overall performance. Researchers seeking to predict new or missing edges in
  biological networks should use our permutation approach to obtain a baseline".
- Bonner and others 2022, Brief Bioinform, PMID 35880623, doi 10.1093/bib/bbac279. Abstract only. Knowledge-graph
  embedding models "can be more influenced by the frequency of entities rather than any biological information encoded
  within the relations".
- Background, foundational: Gillis and Pavlidis 2012, PLoS Comput Biol, PMID 22479173 (title: "Guilt by association"
  is the exception rather than the rule in gene networks; record read, full text not yet read in this pass); Stoeger
  and others 2018, PLoS Biol, PMID 30226837 (full text, pages_evaluation/PMC6143198.txt): the number of publications
  per gene is predictable from intrinsic features (Spearman 0.64) and "the present inequality in the number of
  publications has stayed constant since the year 2000".

**Still open (2024 to 2026).** Partly addressed in method, not in practice. Zietz 2024 supplies a degree-preserving
permutation baseline and Yılmaz 2025 a degree-weighted validation setting for protein interaction prediction; Cattaneo
and others 2025 (Bioinformatics, PMID 41056421) study graph topology in knowledge-graph completion (record seen; full
text requested, see the progress log). The Yılmaz quote above, from 2025, says uptake in evaluations is still rare.
None of the three concerns clinical phenotype or symptom labels.

**Closest prior work.** Zietz 2024 (XSwap permutation of Hetionet edge types, performance split into the part due to
degree and the part due to specific connections).

**Fit.** Strong; this is a gap the project's registered controls already answer in design. The profile lists
"popularity", "degree_popularity", a random walk and TransE among the baselines, H1 read "also within degree strata",
H2 as "real graph against rewired graph" and permuted-label and permuted-target controls
(docs/preregistration.md:184-193, 3434-3441). The stated side product, "a measured account of how much apparent signal
in this task is leakage and node degree" even if the model fails (docs/research_summary.md:43, 69), is the measurement
Yılmaz and Zietz say is missing, for a label type (symptoms of genes and medications) neither covers. Beyond its
design the project needs only to report the decomposition as a result in its own right. Limit: the graph "is undated
and built over every perturbation" (docs/preregistration.md:3446-3451), so the project cannot answer the snapshot
question Yılmaz raises.

**Clinical or technical.** Technical.

## E3. Positive-unlabelled learning from biomedical labels almost always assumes labels are missing at random, and the labelling mechanism (which true associations get recorded) is seldom modelled or checked

**Gap, one sentence.** Methods that learn from recorded associations with no recorded absences mostly assume every true
association is equally likely to be recorded, although recording follows research attention, and the alternatives are
either unidentifiable without further assumptions or need knowledge of the labelling mechanism that is usually missing.

**Stated by.**
- Verreet, De Raedt and Bekker 2023, Mach Learn, doi 10.1007/s10994-023-06461-3. Abstract only (as the Consensus
  record returned it). "Incorrectly assuming an unbiased labeling mechanism leads to learning a biased classifier. Yet,
  this is what most existing methods do. A handful of methods makes more realistic assumptions, but they are either so
  general that it is impossible to distinguish between the effects of the true classification and of the labeling
  mechanism, or too restrictive to correctly model the real situation, or require knowledge that is typically
  unavailable."
- Bekker and Davis 2020, Mach Learn (survey), doi 10.1007/s10994-020-05877-5. Excerpts of the full text as Consensus
  returned them (section 3.1), not the whole article. "When the labeling mechanism is understood, incorporating it
  during the learning phase enables learning an unbiased classifier from SAR PU data. However, when it is not known,
  additional assumptions are needed to enable learning".
- Gerych and others 2022, AAAI (programme-committee review), doi 10.1609/aaai.v36i6.20624. Abstract only. "no prior
  work has been proposed an inference strategy for which the propensity score is identifiable."
- In biology: Li and others 2022, Brief Bioinform, PMID 34729589, doi 10.1093/bib/bbab461, a review of 29
  positive-unlabelled applications. Abstract only: "We also comment on the existing issues of PU learning"; the
  abstract does not name the labelling mechanism, so this source supports only that the applications exist and have
  open issues. Yılmaz 2025 (E2) states the attention bias of the labels themselves.

**Still open (2024 to 2026).** Open in biology; moving in machine learning. Kumar and Lambert 2024 (PeerJ Comput Sci,
doi 10.7717/peerj-cs.2451, abstract only) estimate class proportions without the random-labelling assumption and note
that violating it gives "poor model calibration"; Teisseyre and others 2024 (doi 10.3233/faia240675, abstract only)
give a test of the assumption; Wang and others 2026 (ICLR, programme-committee review, arXiv 2509.24228, abstract only)
build the first benchmark of such algorithms and report that "many PU learning algorithms rely on a validation set that
includes negative data for model selection. This is unrealistic". In the biomedical applications I found from 2023 to
2026 (Stolfi 2023 NIAPU, PMID 36727493; Kim 2024 PONYTA, PMID 39432684; Ratajczak 2023 Speos, PMID 37938585; records
and abstracts only) I did not see a labelling propensity tied to how much a gene or compound has been studied; that
absence is my reading of abstracts and is an inference, not a finding of a review.

**Closest prior work.** Bekker, Robberechts and Davis 2019 (ECML PKDD, doi 10.1007/978-3-030-46147-8_5), which
weights by a propensity that depends on chosen attributes; in recommender systems the same idea with item popularity as
the propensity (not read in this pass; named from the Bekker 2019 excerpt, "The problem of biases in the observed
labels has been recognized in the recommender systems and retrieval literature").

**Fit.** Good, and specific. The registered likelihood counts "a labelled positive -log(b + (1 - b) pi f), an
unlabelled pair -log(1 - b) - log(1 - pi f) and an evidenced negative -log(1 - a f)", with "The labelling propensity pi
at the median literature popularity ... one popularity slope is learned when a literature table is named"
(configs/registered_rules.json, line 73; decision 9.90). That is a selected-at-random model with a named covariate
(literature popularity) and a small set of evidenced negatives from placebo arms, which is the "knowledge that is
typically unavailable" Verreet says methods lack. What the project could show: whether the learned popularity slope
differs from zero on these labels, and whether the held-out result changes when the propensity is forced constant.
What it needs beyond the registered design: that comparison (constant against popularity-dependent propensity) is not,
as far as the profile shows, a registered reading, so it would be a secondary analysis; and the identifiability limit
Verreet and Gerych state applies here too (popularity can raise both the chance a link is real and the chance it is
recorded), so the claim must be about fit and robustness, not about recovering the true mechanism. Low burden for the
owner: it is one extra parameter that already exists.

**Clinical or technical.** Technical.

## E4. Performance measured against positive-unlabelled labels is biased by an unknown amount, and corrected estimates are almost never reported

**Gap, one sentence.** When unrecorded pairs are scored as negatives, precision-based measures understate and accuracy
overstates true performance by an amount that depends on the unknown share of true positives among the unlabelled, and
reporting corrected estimates beside the raw ones is a stated recommendation that has not become practice.

**Stated by.**
- Ramola, Jain and Radivojac 2019, Pac Symp Biocomput 24:124-135, PMID 30864316. Full text read (PubMed connector,
  inline; quotes file). "the standard practice ignores this fact and considers all unlabeled examples to be negative";
  "such estimates can be wildly inaccurate"; "Estimating the performance of machine learning models is one of the
  critical yet understudied research directions in the biomedical sciences"; "we suggest that the deployment of machine
  learning models should be accompanied with both non-traditional and recovered traditional performance estimates along
  with the estimated values of α and β."
- Jimenez Franco and Paccanaro 2026, PLoS Comput Biol, doi 10.1371/journal.pcbi.1013619. Abstract only. Common
  settings for side-effect prediction "rely on balanced testing datasets and sampled negative examples, which do not
  capture the highly imbalanced and structured set of unknown side effects encountered in practice."
- Counterweight, to be cited with the above: Jiang, Clark, Friedberg and Radivojac 2014, Bioinformatics, PMID
  25161254, full text (pages_evaluation/PMC4147924.txt): incomplete annotations "have the potential to significantly
  impact accuracy assessments", but "under realistic assumptions, we provide evidence that the impact of missing data
  on reliable evaluation is surprisingly small" for protein function. So the size of the problem is itself an open
  empirical question per label type.

**Still open (2024 to 2026).** Open. Kulmanov and Hoehndorf 2020 state the practice plainly for phenotype labels ("we
consider the absence of knowledge about an association as a negative association"). The 2026 benchmark of Wang and
others (E3) addresses model selection without negatives, in image and tabular benchmarks, not biomedical association
labels. I found no 2024 to 2026 paper on adverse-event or phenotype prediction that reports Ramola-style corrected
estimates; inference from the searches logged.

**Closest prior work.** Ramola 2019 (correction formulas given the class prior and label noise; ranking of thresholds
is preserved for balanced accuracy and the Matthews coefficient).

**Fit.** Moderate. The project is unusual in having some recorded negatives ("70 evidenced negatives" in the v5 counts
of 22 October 2026, approximate until the rebuild, docs/study_sheet.md:296) and in treating "Unobserved pairs" as
"unlabelled" in training. But the registered H1 metric is macro and micro AUPRC of model minus best baseline
(docs/preregistration.md:3434-3441), a paired difference in which the unknown positives among the unlabelled affect
both arms; the registration does not include a corrected absolute estimate. What the project could show cheaply: the
ranking metric restricted to pairs with evidence on both sides (positives against evidenced negatives) beside the
registered one, and the fitted pi as its estimate of label completeness. What it would need beyond its design: a class
prior estimate per symptom, and more evidenced negatives than 70 for the restricted reading to have any power. Rank it
as a supporting analysis, not a target.

**Clinical or technical.** Technical.

## E7. Confirmatory, preregistered tests are close to absent in method papers of computational biology, where a paper's own comparison usually favours its own method

**Gap, one sentence.** Papers that introduce a predictive method in computational biology choose their datasets,
baselines, splits and metrics after seeing results, which measurably favours the new method, and although
preregistration of the comparison and a single disclosed held-out test are recommended, I found no network-based or
perturbation-outcome predictor evaluated that way.

**Stated by.**
- Buchka, Hapfelmeier, Gardner, Wilson and Boulesteix 2021, Genome Biol, PMID 33975646, doi 10.1186/s13059-021-02365-4.
  Full text read (inline; quotes file). "there is a surprising lack of guidance on the appropriate design and reporting
  of studies presenting and evaluating new computational methods"; "the new method was ranked better than the older in
  94.7% (18 of 19) of the comparisons from non-neutral papers introducing the new method", against 64.3% in later
  neutral comparisons; "There is no unique or gold-standard procedure for performing a high-quality benchmark study".
- Kernfeld and others 2025 (E1), full text: "performance evaluation has enough degrees of freedom to show many methods
  as the best performer, or at least better than baseline, in ways that are not robust or generalizable."
- Kapoor and Narayanan 2023, Patterns, PMID 37720327, doi 10.1016/j.patter.2023.100804. Full text read (inline;
  quotes file). "in most ML-based science, the researcher has access to the entire dataset while creating the ML models.
  Leakage often occurs because of the researcher having access to the entire dataset during the modeling process";
  "there are no systemic solutions that have been deployed for these failures"; nine of twelve reproduced papers
  "included no significance tests or uncertainty quantification for classifier performance comparison".
- Pawel, Kook and Reeve 2024, Biom J, PMID 36890629, doi 10.1002/bimj.202200091. Abstract only. Questionable
  practices in comparative simulation studies "cannot be detected or prevented by the current publication process in
  statistics journals"; the authors suggest "preregistering simulation protocols, incentivizing neutral simulation
  studies, and code and data sharing".
- Gallitto and others 2025, GigaScience, PMID 40366867, doi 10.1093/gigascience/giaf036. Abstract only (full text
  requested from Europe PMC; see the progress log). "external validation is often neglected in practice"; "for maximal
  credibility, model discovery and external validation should be separated by the public disclosure (e.g.,
  preregistration) of feature processing steps and model weights."
- Computational psychiatry: Poldrack, Huckins and Varoquaux 2020, JAMA Psychiatry, PMID 31774490, doi
  10.1001/jamapsychiatry.2019.3671, full text read by sentence search (pages_evaluation/PMC7250718.txt, through the
  PubMed connector after Europe PMC answered HTTP 500 three times): "A number of neuroimaging studies have claimed to
  establish prediction while establishing only correlation"; "Of the 100 studies assessed, 45 reported an in-sample
  statistical association as the sole support for the claims of prediction". Bracher-Smith, Crawford and Escott-Price 2021, Mol Psychiatry, PMID 32591634,
  abstract only: in machine-learning genetic prediction of psychiatric disorders, "viewing of the test set during
  training" was among the "common causes of high risk of bias".

**Still open (2024 to 2026).** Open for this kind of study. Reporting standards arrived (REFORMS, Kapoor and others
2024, Sci Adv, PMID 38691601, full text in pages_evaluation/PMC11092361.txt, which says of itself that it "is not a
replacement for existing requirements within fields, such as preregistration"); templates for preregistering
simulation studies arrived (Siepe and others 2024, Psychol Methods, PMID 39541533, full text in
pages_evaluation/PMC7616844.txt); and the registered-model design was proposed (Gallitto 2025). Examples of
preregistered machine-learning studies exist in clinical psychology, on patient-level outcome prediction: a registered
report (Jankowsky and others 2024, Br J Clin Psychol, PMID 38111213, abstract only) and a pre-registered treatment
matching study whose held-out test was null (Jardas, Howard and Lorenzo-Luaces 2026, Clin Psychol Sci, PMID 42775236,
abstract only). In my PubMed and Consensus searches (queries in the progress log) I found no preregistered evaluation of
a gene, medication or perturbation phenotype predictor; that is an inference from a search, and a search cannot prove
absence. One relevant preprint is excluded under the project's rule: Hofman and others, "Pre-registration for
Predictive Modeling", arXiv 2311.18807, posted 30 November 2023, more than 18 months ago, no peer-reviewed version found
in this pass (not searched beyond Consensus; a follow-up check is listed at the end).

**Closest prior work.** Gallitto 2025 (registered models with adaptive splitting, for patient-level predictive models);
Pawel 2024 (a preregistered comparative simulation study used to show how easily a null method can be made to win).

**Fit.** Very strong as a property of the project, weak as a scientific target. The project has "preregistration with
13 machine-checked rules and 7 amendments", a frozen baseline document, one held-out seventh "drawn once and scored
once, not yet drawn", a decision rule fixed before the draw ("no floor. paired interval"), and planted synthetic checks
(profile; docs/preregistration.md:3434-3441; configs/registered_rules.json). As far as my searches reach, that would be
the first preregistered confirmatory test of a network-based phenotype predictor, and the planted worlds match what
Pawel and Siepe ask of simulation studies if their protocols are fixed before they are run. Two cautions. First,
preregistration is a means: an examiner will ask what was learned, so this belongs in the methods contribution beside
E1 and E2, not as the headline gap. Second, the claim is in motion: decision 9.162 of 5 December 2026 makes treatment
differentiation the exam's claim "tested three ways", and those three tests postdate the registration
(docs/open_decisions.md:272); the fit holds for tests 2 and 3 only if their known-answer sets (guideline distinctions,
item-level trial effects) and scoring are registered before the model's outputs are compared with them.

**Clinical or technical.** Technical (research practice).

## E8. Predicted probabilities of association are rarely checked for calibration, and under positive-unlabelled labels calibration against recorded labels is not calibration against truth

**Gap, one sentence.** Association predictors are judged by ranking, their probabilities are seldom assessed and where
labels are positive-unlabelled a probability can be calibrated only up to the unknown labelling frequency, so it is
unsettled how the output of such a model should be read as a probability at all.

**Stated by.**
- Van Calster and others 2019, BMC Med, PMID 31842878, doi 10.1186/s12916-019-1466-7 (clinical risk models). Full
  text read by sentence search (pages_evaluation/PMC6912996.txt). "Systematic reviews have found that calibration is
  assessed far less often than discrimination [2, 3, 5-7], which is problematic since poor calibration can make
  predictions misleading"; calibration "receives little attention".
- Zhao and others 2025, Nat Commun 16:6915, PMID 40715097, doi 10.1038/s41467-025-62235-6 (medication to target
  prediction). Abstract only. Deep models "encounter substantial challenges. These include generating reliable
  confidence estimates for predictions ... and mitigating the tendency toward overconfident and incorrect predictions."
- Cappello and others 2026, Front Pharmacol 17:1906920, PMID 42807426, doi 10.3389/fphar.2026.1906920, a systematic
  review and meta-analysis of machine-learning models for adverse reaction prediction. Full text read by sentence
  search (pages_evaluation/PMC13617071.txt). Of 11 screened studies, "the analysis domain was rated moderate in 6 of
  11 (insufficient calibration assessment in all six and limited sample-size justification in three)".
- Kumar and Lambert 2024 (E3), abstract only: when labels are not selected completely at random the result is "a poor
  estimate of the proportion, α, of positives among unlabeled examples and poor model calibration".
- The identifiability point is from Bekker and Davis 2020 (E3), excerpt of section 3.1.1 as Consensus returned it:
  under random labelling "a probabilistic non-traditional classifier can be converted to a traditional classifier, by
  dividing the outputs by the label frequency Pr( y = 1 | x ) = Pr( s = 1 | x ) /c". That a probability is therefore
  calibrated only up to c when c is unknown is my inference from that formula; I did not find a peer-reviewed source
  stating it as an open problem for adverse-event or phenotype labels.

**Still open (2024 to 2026).** Partly addressed for medication to target prediction (Zhao 2025 report calibrated
uncertainty) and for class-proportion estimation (Kumar and Lambert 2024). For adverse-event labels, the one paper I
found on calibrated prediction from SIDER is a preprint of June 2024 (Garcia-Ortegon and others, bioRxiv, doi
10.1101/2024.06.07.598036), which is past the project's 18-month limit and is excluded unless a peer-reviewed version
is found; nothing is asserted from it here.

**Closest prior work.** Zhao 2025 (evidential deep learning for medication to target interaction); Kumar and Lambert
2024 (calibrated probabilities without the random-labelling assumption, on general benchmarks).

**Fit.** Moderate to low. The model's readout is "symptom probabilities per perturbation" from a noisy-OR head, the
likelihood separates the probability that a link is real (f) from the probability that it is recorded (pi f), and an
expected-calibration-error function exists in the code
(mechanistic_pathway_learning/evaluation/ranking_and_calibration_metrics.py:112). So the project can report a
reliability reading of pi f against held-out recorded labels at no design cost. It cannot show that f is calibrated:
"Incidence or severity: labels are present or absent" (docs/study_sheet.md:209) and there are about 70 evidenced
negatives. A search of docs/preregistration.md in this pass found no registered calibration reading, so this would be
exploratory. It matters more than its rank suggests for decision 9.162's third test, where a derived relief profile is
compared with trial effect sizes: an uncalibrated f limits that comparison to rank agreement. Rank low as a target,
keep as a stated limitation.

**Clinical or technical.** Technical.

## E5. Held-out designs for medication and gene phenotype prediction mostly hold out pairs, not mechanisms, so reported accuracy is interpolation among relatives of the training set

**Gap, one sentence.** In side-effect, interaction and target prediction the usual test set is a random sample of
pairs, the stricter "cold-start" settings are defined inconsistently and I found no benchmark of single-compound
adverse-effect or gene-phenotype prediction whose test perturbations share no mechanism target or disease cluster with
training.

**Stated by.**
- Ru and others 2026, PLoS Comput Biol (a Perspective article), PMID 43008011, doi 10.1371/journal.pcbi.1014927. Full
  text read by sentence search (pages_evaluation/PMC13750547.txt). "Such overlap can inflate performance estimates and
  make interpolation appear to be extrapolation"; "The term cold start is used inconsistently across DDI and DTI
  studies"; "a pair can be nominally new while remaining connected to development data through shared entities and the
  surrounding relational structure"; many-domain benchmarks of this type "remain limited".
- Jimenez Franco and Paccanaro 2026, PLoS Comput Biol, PMID 42832592, doi 10.1371/journal.pcbi.1013619. Full text
  read by sentence search (pages_evaluation/PMC13657403.txt). "Standard benchmarks commonly rely on randomized splits
  and artificially balanced test sets, which can obscure the strong imbalance and temporal changes present in
  real-world DDI data."
- Kapoor and Narayanan 2023 (E7), full text: nonindependence between training and test samples is leakage "unless the
  scientific claim is about a distribution that has the same dependence structure", and handling it in general "is a
  hard problem, because we might not know the underlying dependency structure of the task in many cases."
- Bernett and others 2024, Nat Methods, PMID 39122953, doi 10.1038/s41592-024-02362-y. Abstract only. "Data leakage
  can be difficult to detect in biological datasets due to their complex dependencies."
- Chatterjee and others 2023, Nat Commun, PMID 37031187, doi 10.1038/s41467-023-37572-z. Full text read by sentence
  search (pages_evaluation/PMC10082765.txt). "state-of-the-art models fail to generalize to novel (i.e.,
  never-before-seen) structures"; "the ML models learn the binding patterns from the degree of the nodes in the
  protein-ligand interaction network, neglecting relevant node metadata".
- For adverse-event models in patients: Chalabianloo and others, Br J Clin Pharmacol (PMID 41346001, full text in
  pages_evaluation/PMC12850620.txt): "merely 18.6% conducted external validation".

**Still open (2024 to 2026).** Tools arrived; a benchmark for this label type did not. Joeres, Blumenthal and Kalinina
2025 (DataSAIL, Nat Commun, PMID 40199913, full text in pages_evaluation/PMC11978981.txt) compute similarity-based
splits for one- and two-dimensional molecular data; Ru 2026 propose levels L0 to L5 and a checklist for interaction
prediction; Wei and others 2026 (KG-bench, Bioinformatics, PMID 42103971, abstract only) say for repurposing that
"standardized benchmarks for deep learning evaluation are lacking" and remove redundant entities across splits. All
split by molecular or entity similarity. A split of medications by their mechanism targets with symptoms as labels, and
of genes by disease cluster, is not in any of them; that this is absent from the literature is my inference from the
searches logged.

**Closest prior work.** DataSAIL (2025) for the splitting method; Galeano and others 2020 (Nat Commun, PMID 32917868,
full text in pages_evaluation/PMC7486409.txt) for side-effect labels, whose method applies "to any drug for which a
small number of side effect frequencies have been identified", that is, a warm-start setting.

**Fit.** Strong. The registered split holds out "genes by disease cluster and medications by a partition of mechanism
targets", scores by "paired bootstrap over leakage groups" and carries "permuted-label, permuted-target and rewired
controls" plus a secondary estimate, "underpowered", of extrapolation to a mechanism never trained on
(docs/preregistration.md:3434-3441, 1960-1964; profile). That is a level of separation by mechanism, not by chemical
similarity, which Ru's framework would place above entity-disjoint splits and which suits a model whose input is the
mechanism. The benchmark itself is a product "even if the model fails" (docs/research_summary.md:43, 69). What the
design cannot claim, and should say: "Independence of the graph from held-out pairs: the graph is undated and built
over every perturbation" (docs/preregistration.md:3446-3451), so knowledge that produced a held-out label may also
have produced graph edges; and there is "No time split" (docs/preregistration.md:3720), so the prospective setting of
Jimenez Franco is out of reach. Needs beyond the design: none to make the claim; to publish the benchmark for reuse,
the split files and the group definitions would have to be released with the labels' licences checked.

**Clinical or technical.** Technical.

## E6. The label sources record that an effect was listed, not how often, against what control or that it was looked for and not found

**Gap, one sentence.** For medication to symptom pairs the public sources give a frequency for a minority of pairs and
a placebo comparison for a smaller minority, and they hold no recorded absences, so a model or an evaluation cannot
tell "does not cause" from "not detected"; phenotype annotations of genes have the same shape.

**Stated by.**
- Galeano, Li, Gerstein and Paccanaro 2020, Nat Commun, PMID 32917868, doi 10.1038/s41467-020-18305-y. Full text read
  by sentence search (pages_evaluation/PMC7486409.txt). "about 95% of the associations are unobserved"; "a zero entry
  indicates that a specific side effect was not detected for a given drug—which could either mean that the drug does
  not cause the side effect or that it does, but it could not be detected"; "Popular side effects, such as headache,
  account for most of the non-zero entries".
- Kuhn, Letunic, Jensen and Bork 2016, Nucleic Acids Res, PMID 26481350, doi 10.1093/nar/gkv1075 (SIDER 4). Full text
  read (pages_evaluation/PMC4702794.txt). Frequency "is available for 39% of drug–ADR pairs, 19% of which can be
  compared to the frequency under placebo treatment" (140,064 pairs, 54,772 with a frequency, 10,790 with a placebo
  frequency, their table).
- Tanaka and others 2025, Med, PMID 40179876, doi 10.1016/j.medj.2025.100642 (OnSIDES). Full text read by sentence
  search (pages_evaluation/PMC12256195.txt). "computational extraction methods are prone to errors, with some side
  effects not extracted accurately, and some predicted adverse events being incorrect"; "there may be known ADEs that
  are not yet reflected on drug labels".
- Gene side: Liu and Zhu 2021, Phenomics, PMID 36939789, doi 10.1007/s43657-021-00019-w, abstract only: open topics
  "including the selection of negative HPO annotations and detecting HPO misannotations". Gargano and others 2024,
  Nucleic Acids Res, PMID 37953324 (full text in pages_genetic/PMC10767975.txt): "the subjective and contextual nature
  of behavioral abnormalities creates challenges for representation as ontology terms".

**Still open (2024 to 2026).** Partly filled on coverage, not on absences. OnSIDES (2025) removed the staleness of
SIDER ("as SIDER was most recently updated in 2015, no currently up-to-date, computable databases exist for on-label
ADEs" was its motivation). Its methods describe one rule-based route that takes "System Organ Class (SOC) - ADE - ADE Frequency triplets"
from labels written as lists or tables; the words "placebo" and "causal" do not occur in the saved full text, so I
found no placebo-compared frequency in it, and the SIDER figures above remain the best public statement of that
shortfall. The HPO revised its
behavioural branch in workshops in 2023 (Gargano 2024). I found no source of recorded absences for medication to
symptom pairs; inference from the searches logged. The genetic lens (gaps/lens_genetic.md) covers the psychiatric
content of HPO annotations in more depth and is not repeated here.

**Closest prior work.** Galeano 2020, which gives the zeros a confidence weight α ("it represents our confidence in
their correctness") and predicts frequency classes; SIDER 4's placebo-compared subset.

**Fit.** Moderate, as a curated by-product. The project keeps a medication pair "when its label frequency is at least
1 percent" or it is in both sources (docs/preregistration.md:77), and its likelihood has a third class, the "evidenced
negative", with "the power a of a never-above-placebo negative ... n_effective / (n_effective + 214.39), 0.5 where the
label states no arm sizes" (configs/registered_rules.json, line 73). So it already builds what Galeano's zeros lack: a
small set of absences with a stated strength, for 24 to 39 psychiatric symptom items. What it could show: how many
such negatives the labels and trial registry yield, and whether using them changes the held-out result. What it needs
beyond its design: the count is small ("70 evidenced negatives" on a build of 22 October 2026 that is approximate
until the rebuild, docs/study_sheet.md:296), "Incidence or severity: labels are present or absent"
(docs/study_sheet.md:209), and a curated table offered to others needs every row double-sourced under the project's
own curation rule. A data note at most; not the exam's target.

**Clinical or technical.** Both: technical in the modelling, clinical in what a label on a product insert means.

## E9. Whether a knowledge-structured model uses its structure, as opposed to node degree and label frequency, is seldom tested against planted signals and degree-preserving random networks

**Gap, one sentence.** Models built on pathway or interaction structure are presented as interpretable because of that
structure, but tests that plant a known signal or replace the network by a random one with the same degrees are
uncommon, and where they were run the structure often added nothing.

**Stated by.**
- Lazareva, Baumbach, List and Blumenthal 2021, Brief Bioinform, PMID 33782690, doi 10.1093/bib/bbab066. Abstract
  only. "we analyzed for the first time whether widely used AMIMs really benefit from using PPI networks"; the tested
  methods "do not produce biologically more meaningful candidate disease modules on widely used PPI networks than on
  random networks with the same node degrees"; "novel algorithms are needed which overcome the degree bias".
- Miller and others 2026, Mach Learn Appl, PMID 42368786, doi 10.1016/j.mlwa.2026.100876. Full text read by sentence
  search (pages_evaluation/PMC13308562.txt). "we currently lack a principled approach to assess whether BiNNs will
  successfully detect this signal"; "we lack a fundamental understanding of the factors necessary for successful BiNN
  performance".
- Kernfeld and others 2025 (E1), full text: on real data dense or empty networks matched published ones, while "In
  network-based simulated data, correct network structures perform best".
- Gillis and Pavlidis 2012, PLoS Comput Biol, PMID 22479173, doi 10.1371/journal.pcbi.1002444. Full text read by
  sentence search (pages_evaluation/PMC3315453.txt). "large-scale computational analyses have typically assumed that
  high-performance cross-validation in a network is due to a generalizable encoding of function"; "functional
  information within gene networks is typically concentrated in only a very few interactions".
- On the simulations themselves: Pawel 2024 and Siepe 2024 (E7).

**Still open (2024 to 2026).** Open, with first frameworks. Miller 2026 give two simulation frameworks for one class of
pathway-structured network in oncology; Kernfeld 2025 include simulated networks in a benchmark. Neither concerns
signed mechanistic propagation or symptom labels, and neither tests recovered modules against planted ones. I did not
search the interpretability literature outside biology in this lens (the brief places it elsewhere), so "open" here is
limited to the biological evaluation literature read.

**Closest prior work.** Lazareva 2021 (random networks with preserved degrees as the control for module discovery);
Miller 2026 (planted signal of varied type, strength and sparsity).

**Fit.** Strong, and it is the part already built. Decision 9.162's first test is "method validity on planted
synthetic worlds" (docs/open_decisions.md:272), the planted checks of 1 to 5 December 2026 exist "on synthetic worlds
only", H2 compares "real graph against rewired graph" (docs/preregistration.md:3439-3441), and the nosology readout
is compared "with a label co-occurrence control" whose difference is "the readout's only positive claim"
(docs/preregistration.md:2102-2104). The project's own history has the sobering precedent: on the metabolic slice "0
of 62 module rows passed the sufficiency test" (docs/research_summary.md:173-211, an earlier graph, history only). What
the project can show: for a signed mechanistic model, how often planted modules are recovered and how much of the real
result survives rewiring. What it needs beyond the design: the planted protocols fixed before the runs they judge
(E7), and a statement of how far the planted worlds resemble the real label process (propensity, sparsity), since
Miller 2026 found "extreme feature sparsity" to be what limits such models.

**Clinical or technical.** Technical.

## Gaps in this area that rank low for this project

Each is stated open by a source read in this pass and needs something the project does not have (profile, "cannot
show"); they are listed so that they are not mistaken for targets.

- **Prospective or time-split evaluation.** Jimenez Franco and Paccanaro 2026 evaluate "prospectively: we attempt to
  predict side effects reported between 2009 and 2014 after training only on data available prior to this period";
  Yılmaz 2025 show degree bias "persists even when different network snapshots are used". The project has "No time
  split" and an undated graph (docs/preregistration.md:3720, 3446-3451), and the owner set discovery aside on 23
  November 2026 as needing a separate experiment (profile).
- **External validation of patient-level prediction.** Chekroud and others 2024 (Science, PMID 38207039, abstract
  only): models of antipsychotic treatment outcome "performed no better than chance when applied out-of-sample"; the
  2026 pre-registered treatment-matching study (PMID 42775236) was null in held-out data. The project has "no patient
  data" (profile), and decision 9.162 tests treatment differentiation "without a prospective or simulated study".
  These papers matter to the exam as the reason a known-answer test against guidelines and trial effects is a
  defensible substitute, not as a gap the project fills.
- **Theory of identifiable labelling mechanisms** (Gerych 2022; Verreet 2023). The project can use a propensity
  covariate; proving identifiability is a different project and more than the exam needs.
- **Calibrated incidence.** Needs frequencies above placebo for most pairs, which the sources do not hold (E6).

## Ranking for the owner's question

My ranking, as inference from the fits above, of which gaps in this lens are worth naming as targets.

1. **E1 with E5 and E2, as one technical gap.** Stated plainly: nobody has shown, under a split that removes
   mechanism-level relatives and against popularity and degree baselines fixed in advance, whether a model that
   propagates a perturbation through curated physiology predicts recorded symptoms of unseen genes and medications.
   The 2025 to 2026 perturbation literature says the equivalent question is open for transcriptome readouts and that
   simple baselines usually win; the network-biology literature says degree explains most of what is reported. The
   registered H1, H2 and controls are that test. It is the gap the registration was built for and the one the owner
   can explain in two sentences.
2. **E9.** The planted-world and rewiring checks answer a question the literature says is rarely asked of
   structure-based models, and they are decision 9.162's first test. It supports whichever claim the exam ends on.
3. **E3.** A small, exact contribution: a labelling propensity tied to literature popularity inside the likelihood,
   with a few evidenced negatives. One secondary analysis (constant against popularity-dependent propensity) would
   make it a result.
4. **E7.** Not a gap to target, but the reason a null result under 1 would still be a contribution; say so in the
   methods and register the 9.162 tests before scoring them.
5. **E6, E4, E8.** By-products and stated limitations.

What this lens cannot rank is the clinical side of decision 9.162 (guideline distinctions, item-level trial effects);
the other lenses and the passes of 5 December 2026 hold that.

## Summary table

| id | gap (short) | stated by (first source) | still open | fit |
|---|---|---|---|---|
| E1 | simple baselines unbeaten on held-out perturbations; evaluation freedom | Ahlmann-Eltze 2025; Kernfeld 2025 | yes, established 2025 to 2026 | strong |
| E2 | degree and attention explain most link-prediction performance; rarely separated | Yılmaz 2025; Zietz 2024 | methods exist, uptake rare | strong |
| E3 | labelling mechanism assumed random in positive-unlabelled learning | Verreet 2023; Bekker and Davis 2020 | open in biology | good, specific |
| E4 | performance against positive-unlabelled labels biased; corrections not reported | Ramola 2019 | open; size disputed (Jiang 2014) | moderate |
| E5 | pairs held out, not mechanisms; cold-start defined inconsistently | Ru 2026; Jimenez Franco 2026 | tools yes, benchmark for this label type no | strong |
| E6 | labels lack frequency, control and recorded absences | Galeano 2020; Kuhn 2016 | coverage improved (OnSIDES), absences no | moderate |
| E7 | no preregistered confirmatory tests of such predictors | Buchka 2021; Kapoor 2023 | open; examples only in patient-level prediction | strong as property |
| E8 | calibration seldom assessed; not identifiable under these labels | Van Calster 2019; Cappello 2026 | partly (target prediction) | moderate to low |
| E9 | structure-based models seldom tested on planted signals and rewired networks | Lazareva 2021; Miller 2026 | first frameworks 2025 to 2026 | strong |

## Sources excluded, undetermined or not read

- Excluded under the project's preprint rule (posted more than 18 months before 6 December 2026, no peer-reviewed
  version found in this pass; nothing asserted from them): Hofman and others, "Pre-registration for Predictive
  Modeling", arXiv 2311.18807, posted 30 November 2023; Garcia-Ortegon and others, "Calibrated prediction of scarce
  adverse drug reaction labels with conditional neural processes", bioRxiv 10.1101/2024.06.07.598036, posted June
  2024; a medRxiv preprint of 2023 on a biologically informed graph network for side effects (PMID 37333107). Check
  to repeat for each: search PubMed and Crossref for a published version.
- Peer review as I understand it, to be confirmed before an entry is added: Ru 2026 is a Perspective in PLoS Comput
  Biol (the journal sends Perspectives to review as far as I know; the page read does not say); Teisseyre 2024 is in
  the proceedings of ECAI 2024 and Wang 2026 in ICLR 2026, both conferences with programme-committee review; Ramola
  2019 is in the Pacific Symposium on Biocomputing, a reviewed proceedings. None of these is the only source for its
  gap.
- Read as abstract or excerpt only, marked so where cited: Verreet 2023, Bekker and Davis 2020, Bekker 2019, Gerych
  2022, Teisseyre 2024, Wang 2026 (Consensus records); Bernett 2024, Chekroud 2024, Pawel 2024, Bonner 2022, Lazareva
  2021, Li 2022, Liu and Zhu 2021, Zhao 2025, Wei 2026, Jankowsky 2024, Jardas 2026, Bracher-Smith 2021 (PubMed
  abstracts).
- Seen as a record only and not relied on: Duke, Friedlin and Ryan 2011 (Arch Intern Med, PMID 21606101, on
  "overwarning" in labels; PubMed holds no abstract); Whalen 2022 and Walsh 2021 (DOME); Csendes 2025; Radig 2026
  (scArchon); Bernett 2024 on protein interaction prediction.
- Not done: no search of the machine-learning venues outside what Consensus indexes (NeurIPS, ICML proceedings pages
  were not read); no read of the supplementary files of any paper; the interpretability literature outside biology
  was left to other lenses.
- Access notes: Europe PMC's REST service answered several timeouts and HTTP 500 for full texts on 6 December 2026
  (transient; logged in pages_evaluation/epmc_ft/log.txt); those texts were then read through the PubMed connector's
  full-text tool. No site refused the reader, no page asked for a human check, no permission request was left
  unanswered and no page carried text addressed to an AI assistant.
