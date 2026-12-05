# Inference over several held-out draws: what the literature supports (record, 5 December 2026)

A literature pass on Fable (Fable 5.2 throughout; no fallback). It answers four questions the owner's choice between
one held-out draw (decision 9.35 as ruled) and several draws turns on. Nothing here is ruled or built, and this record
edits no decision row, registered rule, configuration or bibliography file. It is not registered in
`configs/documentation_registry.json` (the brief said not to).

**What was read first.** `docs/drafts/held_out_draw_methods_2026-11-28.md` (sections 1, 4, 6 and the addition of
28 November, items 4 to 8) and rows 9.35 and 9.134 of `docs/open_decisions.md`. Sources that note already read
(`varma2006biascv`, `cawley2010overfitting`, `kapoor2023leakage`, `morgan2012rerandomization`, `ivers2012allocation`,
`li2016constrained`, `li2018asymptoticrerandomization`, `owen2012bootstrapping`, `abadie2022clustering`,
`cameron2015practitioner`) are used here through the quotations that note holds and were not re-read, except where
this record says "checked".

**Where the work is.** Saved pages: `data/raw/public_pages/fable_2026-12-05/repeated_draw_inference/` in the main
checkout (gitignored), each with a `.json` beside it giving address, time and SHA-256, read with
`experiments/read_public_page.py`. One full text came through the PubMed connector's full-text tool and is saved there
as `ledell2015_pubmed_connector_PMC4533123.json`. The step-by-step log is
`repeated_draw_inference_2026-12-05.progress.md` beside this file. Proposed bibliography entries are in section 7.

**How to read a citation here.** Each quotation gives the place in the source and says what was read: "full text" with
the copy (journal, proceedings, or the authors' copy and its date), or "abstract only". Keys are proposed keys unless
they are already in `docs/references.bib`. Where a text layer dropped ligatures ("di erence") the letters are restored
and the source is marked. "By this pass's reasoning" marks an inference no source states; nothing rests on such a
sentence without saying so.

**The setting no source covers.** Every source below is about independent and identically distributed examples, or
about independent sampling units. None is about a held-out draw of drugs grouped by shared targets, scored by a
difference of macro or micro AUPRC over symptoms. The transfer to the project is by analogy throughout, as it was in
the note of 28 November.

## 1. Several draws with overlapping sets: how a pre-registered paired comparison is decided

### 1.1 The answer

No method read gives an exact type I error for a paired comparison of two predictors from several overlapping draws
under general conditions. What exists falls in four classes, and they differ in what is assumed:

1. **Tests on the spread across draws** (resampled t, cross-validated t, corrected resampled t, 5x2cv). They treat the
   per-draw differences as a sample. The uncorrected ones are liberal, and more draws make them worse. The corrections
   are heuristics checked by simulation on i.i.d. classification data; none has a proof.
2. **Asymptotic tests with a proof** (a central limit theorem for k-fold error; an influence-curve interval for
   cross-validated AUC). They hold for disjoint folds, independent units and a stable learner, as the sample grows, and
   for a mean of per-example losses or for AUC. Nothing read covers AUPRC or a macro average over labels.
3. **One valid test per draw, then a combination that holds under any dependence** (twice the median, or twice the
   mean, of the per-draw p-values). The level is guaranteed without modelling the overlap at all, provided each
   draw's own p-value is valid. The price is power: it can be weaker than one draw.
4. **Randomisation tests.** Permuting labels and refitting tests "no structure", not "A against B", and multiplies the
   fits. A paired randomisation inside one draw's test set (exchanging the two predictors' outputs unit by unit) needs
   no refit, handles any metric, and is a per-draw test of class 3's kind.

So a design with several draws can be given a known level today only through class 3 (finite-sample, conservative), or
through class 2 if its conditions are accepted for the project's units and a variance estimate for a difference of
AUPRC is derived, which no source read supplies. Class 1 offers a familiar statistic whose level is an empirical
finding on other data.

### 1.2 The variance of repeated hold-out and k-fold estimates, and whether it can be estimated without bias

- **k-fold: no unbiased estimator.** Bengio and Grandvalet 2004 (`bengio2004nounbiased`, full text, JMLR): "The main
  theorem shows that there exists no universal (valid under all distributions) unbiased estimator of the variance of
  K-fold cross-validation." (abstract). The cause is the dependence the design creates: "K-fold cross-validation
  produces dependent test errors. Our analysis shows that although the correlations are structured in a very simple
  manner, their values cannot be estimated unbiasedly." (section 9). The size: "in very simple cases, the bias incurred
  by ignoring the dependencies between test errors will be of the order of the variance itself." (section 9).
- **Independent training and test sets: an unbiased estimator exists, and one split cannot see the training set.** The
  same paper: "When having K independent training and test sets, the structure of hold-out errors resemble the one of
  cross-validation errors, except that we know (from the independence of training and test sets) that γ = 0. This
  knowledge allows to build the unbiased variance estimate [...] In practice, one is often restricted to K = 1
  (ordinary hold-out test), which allows to estimate the variance due to the finite test set but not due to the
  particular choice of training set." (section 8.1). This is the position of 9.35 as ruled: one draw, a standard error
  for that draw's test set, and nothing about the spread from draw to draw (the note of 28 November reached the same
  point by its own reasoning, item 7).
- **Repeated random hold-out (overlapping test sets): the correlation is unknown, and the correction is a surrogate.**
  Nadeau and Bengio (`nadeau1999inference`, full text of the NIPS 12 conference paper; the 2003 journal article of the
  same title was refused, see section 8): the corrected resampled t-test's variance estimate "is simple but may have a
  positive or negative bias for the actual variance" (section 3). It replaces the unknown correlation between draws
  by the test fraction: "The only problem is that ρ [...] the correlation between the μ̂_j's, is unknown and difficult
  to estimate. We use a naive surrogate for ρ as follows. [...] let us make the approximation that L(Z_Sj; Z_i)
  depends only on Z_i and n1. Then it is not hard to show [...] that the correlation between the μ̂_j's becomes
  n2/(n1+n2)." (section 3; symbols restored from a scanned text layer). The approximation says the loss on a test
  example does not depend on which examples were trained on. The resulting factor, as Bouckaert and Frank 2004
  (`bouckaert2004replicability`, full text, authors' copy) print it: "the factor 1/n in the denominator has been
  replaced by the factor 1/n + n2/n1" (section 3.2), n the number of draws, n2/n1 the test-to-training ratio.
- **A second estimator that errs on the safe side, at a price.** Nadeau and Bengio's "conservative Z" splits the data
  in two halves, runs the whole repeated hold-out on each half, and uses the squared difference: "The second is meant
  to be conservative, that is, if our conjecture of the previous section is correct, its expected value exceeds the
  actual variance" (section 3). It "is therefore a bit more computation intensive, since requires to perform
  cross-validation M times" (section 3). Its conservatism rests on a conjecture (variance falls as the training set
  grows), not a theorem.
- **Naive spread across draws is too small, and more draws make the naive test worse.** Dietterich 1998
  (`dietterich1998approximate`, full text, the author's copy of 30 December 1997, ligatures restored): for the
  resampled paired t test, "the p(i)'s are not independent, because the test sets in the trials overlap (and the
  training sets in the trials overlap as well)" (section 3.3); "the probability of making a Type I error with this
  test can be increased by increasing the number of resampled training/test splits" (section 5). For disjoint folds:
  "this test still suffers from the problem that the training sets overlap. In a 10-fold cross-validation, each pair
  of training sets shares 80% of the examples." (section 3.4). Varoquaux 2018 (`varoquaux2018cvfailure`, full text,
  the author's arXiv copy of 23 June 2017): "The standard error across folds strongly underestimates them."
  (abstract); "as the predictions are not independent across folds, estimates of the variance or related statistical
  tests are optimistic" (section 2.2). Bates, Hastie and Tibshirani (`bates2024crossvalidation`, full text, the
  authors' arXiv copy of 18 July 2022): "Because each data point is used for both training and testing, there are
  correlations among the measured accuracies for each fold, and so the usual estimate of variance is too small."
  (abstract); in their first example "intervals with desired miscoverage of 10% give 31% miscoverage" (section 1.1).
- **The correction does not carry to disjoint folds, on one source; another applies it there.** Markatou et al. 2005
  (`markatou2005variance`, full text, JMLR): "In the case of non-random test set selection, the Nadeau-Bengio
  estimator is not appropriate to use." (section 5). Bouckaert and Frank 2004 apply the same factor to repeated
  k-fold: "the same variance correction as in the previous subsection can be performed here because cross-validation
  is a special case of random subsampling where we ensure that the test sets in one run do not overlap. (Of course,
  test sets from different runs will overlap.)" (section 3.3). **The two sources disagree, and the disagreement is
  recorded, not settled here.** Bouckaert and Frank's support is empirical (benchmark data sets); Markatou's is a
  moment approximation for smooth losses.
- **What cross-validation estimates.** Bates et al.: cross-validation "estimates the average prediction error of
  models fit on other unseen training sets drawn from the same population" (abstract), and of the two targets "The
  former quantity is of the most interest to a practitioner deploying a specific model, whereas the latter may be of
  interest to a researcher comparing different fitting algorithms." (section 3.1). Dietterich's taxonomy makes the
  same cut, and Nadeau and Bengio place their tests on the algorithm side: "we are interested in the performance of
  an algorithm rather than the performance of the specific decision function it yields on the data at hand"
  (section 1). **So one draw and several draws answer different questions**: one draw with a within-draw standard
  error is a statement about the fitted models on that draw; several draws aim at the method over training sets.
  H1's wording decides which is wanted, and that is the owner's call.

### 1.3 Corrected resampled tests and the 5x2 design

- **Corrected resampled t-test (repeated random hold-out).** Level: not proven. Nadeau and Bengio, by simulation on
  one data set (Letter Recognition, 300 examples, 500 replicates): "tests based on the t-test or resampled t-test are
  liberal [...] The other tests appear to have sizes that are either not significantly larger the 10% or barely so"
  (section 4); with a nine-to-one split the corrected test and the conservative Z "are usually either right on the
  money in term of size, or slightly conservative" (section 4). Cost: "this first method basically does not require
  any more computations than that already performed to estimate generalization error by cross-validation"
  (section 3), that is J fits per predictor; "taking J greater than 15 did not improve much the power" (section 4).
  Bouckaert and Frank: "the Type I error is close to the significance level, and, unlike McNemar's test and the 5 ×
  2cv test, it does not suffer from high Type II error" (section 3.2, reporting Nadeau and Bengio).
- **5x2cv (five repetitions of two-fold cross-validation, t with 5 degrees of freedom).** Level: empirical.
  Dietterich: "Experiments show that this test also has acceptable Type I error." (abstract); but "we did observe
  cases where both the 5x2cv and differences-of-proportions tests were fooled" and "The 5x2cv test will fail in cases
  where the error rates measured in the various 2-fold cross-validation replications vary wildly" (section 7). Cost:
  ten fits per predictor, each on half the data, so the question is about a training set of half size (Nadeau and
  Bengio: "Dietterich's 5 x 2 cv test aims at n/2 μ", section 4). Power and stability: "Dietterich's 5 x 2cv is not
  very powerful" (Nadeau and Bengio, section 4); Bouckaert and Frank's replicability measure for it is 0.737 to 0.816
  where the corrected tests reach about 0.9 (Tables 1 and 2), meaning the verdict depends on the partition drawn.
  Bengio and Grandvalet: two-fold does not escape the dependence: "this independence does not modify the structure of
  e in the sense that γ is not null. The between-block correlation stems from the fact that the training block D1 is
  the test block T2 and vice-versa." (section 8.2).
- **What Dietterich recommends by budget.** "For algorithms that can be executed only once, McNemar's test is the only
  test with acceptable Type I error. For algorithms that can be executed ten times, the 5x2cv test is recommended"
  (abstract). McNemar's test is a paired test on one test set, the single-draw design.
- **Corrected repeated k-fold (r repetitions of k disjoint folds).** Bouckaert and Frank: "good replicability was
  obtained using 100 runs of random subsampling in conjunction with Nadeau and Bengio's corrected resampled t-test,
  and replicability improved even further by using 10-times 10-fold cross-validation instead of random subsampling.
  Both methods are acceptable but for best replicability we recommend the latter one." (section 5). Cost: 100 fits per
  predictor in either form. Its level rests on the same surrogate, and Markatou et al. object to the surrogate under
  disjoint folds (1.2).
- **None of these has a guarantee.** Bayle et al. 2020 (`bayle2020cvci`, full text of the NeurIPS paper, arXiv copy
  of 31 October 2020): "the most popular tests from the literature like the cross-validated t-test [22], the repeated
  train-validation t-test [43], and the 5 × 2 CV test [22] have no correctness guarantees and hence can produce
  misleading conclusions." (section 1).
- **All of these statistics are differences of a per-example loss.** Each source defines the per-draw quantity as an
  error rate or a mean loss. None treats a ranking metric. The surrogate correlation n2/(n1+n2) is derived for a mean
  of per-example losses; by this pass's reasoning its derivation does not go through for AUPRC, which is not a mean
  over examples, so applying the corrected t to per-draw AUPRC differences would be a further unsourced step.

### 1.4 Confidence intervals and tests with a proof

- **A central limit theorem for k-fold error and a test of a difference.** Bayle et al. 2020: "these results provide
  practical, asymptotically-exact confidence intervals for k-fold test error and valid, powerful hypothesis tests of
  whether one learning algorithm has smaller k-fold test error than another." (abstract). Conditions: i.i.d. data
  ("Theorem 1 (Asymptotic normality of k-fold CV with i.i.d. data)"), a loss that is a function of one test point, and
  loss stability of the learner. Cost: the k fits already made. Where the condition fails: "we additionally compare a
  less stable neural network [...] and a less stable random forest regressor [...] we observe that the size of every
  test save the hold-out test rises above the nominal level" (section 5.3). On a single split: "The hold-out test,
  while also valid, is significantly less powerful due to its reliance on a single train-validation split."
  (section 5.2). The estimand is the k-fold test error, the average over the k fitted models, not the method over
  training sets.
- **An interval for cross-validated AUC.** LeDell, Petersen and van der Laan 2015 (`ledell2015cvauc`, full text,
  PMC4533123 through the PubMed connector): the target is the per-fold AUC averaged over folds, "the average across
  validation folds of the true probability [...] that a randomly sampled positive observation would be ranked higher
  than a randomly sampled negative observation in the same validation fold by the prediction function fit in the
  corresponding training set" (section 5), and "The true value of this target parameter is random, in that it depends
  on the split of the sampled data into training sets and corresponding fits of the prediction function." (section 2).
  It needs no refit: "By using influence curves for variance estimation, we avoid the need to re-estimate our
  parameter of interest, which in the case of cross-validated AUC, requires fitting additional models." (section 1).
  It covers repeated measures on independent units: "pooled repeated measures data (multiple observations per
  independent sampling unit, such as a patient)" (section 1). Small samples: "when n is small, the coverage
  probability of the influence curve based confidence interval may drop below the specified rate" (section 7); at
  n = 500 the coverage of a 95 percent interval was 0.878 to 0.909, at n = 1,000 0.923 to 0.931 (Table 1). It is for
  one predictor's AUC, not a difference, and not for AUPRC.
- **Nested cross-validation.** Bates et al.: "We introduce a nested cross-validation scheme to estimate this variance
  more accurately, and we show empirically that this modification leads to intervals with approximately correct
  coverage" (abstract). Cost: "we use about 1000 times more model fits per example because of the repeated splitting"
  (section 6; their experiments use "200 random splits", section 5). It is not yet a test of a difference: "We
  anticipate that nested CV can be extended to give valid confidence intervals for the difference in prediction error
  between two models." (section 6). Its support is empirical, for squared error and binary loss.
- **Comparison is easier than estimation, on Bates et al.'s report of others.** "Yang (2007); Wager (2020) show that
  for CV, comparing two models is a statistically easier task than estimating the prediction error, in some sense."
  (section 1.2). Neither Yang 2007 nor Wager 2020 was read in this pass; the sentence is Bates et al.'s.

### 1.5 One valid test per draw, combined under arbitrary dependence

- **The rule.** Vovk and Wang 2020 (`vovk2020combining`, full text, the authors' arXiv copy of 8 October 2019): the
  goal is "combining a number of p-values without making any assumptions about their dependence structure. An old
  result by Rüschendorf and, independently, Meng implies that the p-values can be combined by scaling up their
  arithmetic mean by a factor of 2 (and no smaller factor is sufficient in general)." (abstract); "p-values can be
  combined by scaling up their median by a factor of 2 (exactly for even K and approximately for large odd K)"
  (section 1); "More generally, the α quantile [...] becomes a p-value if multiplied by 1/α" (section 1). The only
  requirement is "all p1, ..., pK being bona fide p-values" (section 1).
- **It was introduced for repeated random splits.** Meinshausen, Meier and Bühlmann 2009 (`meinshausen2009pvalues`,
  full text, the authors' arXiv copy of 12 June 2009): a single random split "amounts to a 'p-value lottery' and makes
  it difficult to reproduce results. Here, we show that inference across multiple random splits can be aggregated,
  while keeping asymptotic control" (abstract); with γ = 0.5 the aggregate "is twice the median of all p-values"
  (section 2.2). Their setting is variable selection, not predictor comparison; the combination step is the same.
- **Draws made by one randomised procedure are exchangeable, which buys a little.** Gasparin, Wang and Ramdas 2025
  (`gasparin2025exchangeable`, full text, the authors' arXiv copy of 20 March 2025): "one may instead repeat the same
  sample splitting procedure several times to obtain multiple p-values, which are exchangeable by design of the
  procedure" (section 1); "both 2 times the median of the p-values, and 2 times the average of the p-values, are
  valid combination rules, and the multiplicative factor of 2 cannot be reduced. Inevitably, these methods satisfying
  validity under arbitrary dependence come with a price to pay in terms of statistical power." (section 1). Their
  improvement processes p-values in the order generated: "it calculates the twice the average of the first k
  p-values, and takes a minimum over all k" (section 1). That fits a seed order fixed in advance.
- **The price.** DiCiccio, DiCiccio and Romano 2020 (`diciccio2020exact`, **abstract only**): "The tests combine
  p-values, and exhibit overall Type 1 error control. But, it is also shown that multiple data splitting may have
  worse power than single splitting."
- **What it needs from the project, by this pass's reasoning.** (a) A per-draw p-value that is valid given that draw:
  the registered within-draw test (the group bootstrap of the paired AUPRC difference) or a paired randomisation test
  (1.6). The combined test inherits whatever that test assumes about units; the note of 28 November, item 4, holds the
  sources on the unit. (b) Overlap of test or training sets needs no modelling: disjoint folds and repeated random
  hold-out are both covered. (c) The null it controls is the intersection: no draw has an effect. With H1's three
  readings the combined p-value per reading goes into Holm as before. (d) With twice the median, significance at 0.05
  needs at least half the draws to have p at or below 0.025, before Holm. (e) Cost: one fit per predictor per draw.
- **A draw-level acceptance rule fits in.** Each accepted draw is still a draw from one procedure (draw, check the
  label-free criterion, keep or redraw), so the accepted draws' p-values stay exchangeable; see section 3.

### 1.6 Randomisation and permutation tests with cross-validation

- **Label permutation with refitting tests "no structure".** Ojala and Garriga 2010 (`ojala2010permutation`, full
  text, JMLR): the first test "assess whether the classifier has found a real class structure in the data; the
  corresponding null distribution is estimated by permuting the labels in the data" (abstract). The p-value is
  (count + 1)/(k + 1) (Definition 1). The whole procedure is repeated per permutation: "exactly the same
  classification procedure has to be used for both the original and randomized data for the p-value to be valid"
  (section 3.3). Cost: "in total we will compute the error of the classifier r + k times" with "r = 10 and k = 100"
  found sufficient (section 3.3), each a full cross-validation. Varoquaux 2018: "Permutation testing gives good
  statistical control on the prediction accuracy" (section 2.2). This null (labels unrelated to inputs) is not H1's,
  which compares a model with baselines that themselves beat chance; no source read gives a refitting permutation
  test of one predictor against another.
- **A paired randomisation test inside one test set compares two predictors and needs no refit.** Yeh 2000
  (`yeh2000accurate`, full text, COLING proceedings): for metrics that are not sums over items, "we use a
  compute-intensive randomization test [...] which also avoids this independence assumption" (section 1); "Under the
  null hypothesis, the two techniques are not really different, so any response produced by one of the techniques
  could have just as likely come from the other. So we shuffle these responses, reassign each response to one of the
  two techniques (equally likely to either technique) and see how likely such a shuffle produces a difference [...]
  at least as large as the difference observed" (section 3.3). It is exact when all 2^n reassignments are run and
  approximate otherwise (same section). By this pass's reasoning: for the project the unit exchanged would be the
  bootstrap unit already registered (a held-out block of drugs), the statistic the macro or micro AUPRC difference,
  and the result a per-draw p-value for 1.5; it is a statement about the two fitted predictors on that draw.
- **A use for permutation as a check.** Parker et al. 2007 (below): "A useful check for remaining bias in classifier
  evaluation is to perform a label permutation test. [...] Any significant deviations of the mean performance from
  the expected random performance level are likely caused by some uncorrected bias" (Methods).

### 1.7 Pooling out-of-fold predictions into one ranking metric, against averaging the metric per fold

- **Pooling across folds biases AUC downward.** Parker, Günter and Bedo 2007 (`parker2007stratification`, full text,
  Europe PMC): "In computing the AUC, the strategy of pooling the test samples from the various folds of
  cross-validation can lead to large biases; computing it as the average of per-fold estimates avoids this bias and
  is thus the recommended approach." (abstract). The reason: "The pooling strategy for AUC calculation assumes that
  the classifier outputs across folds of CV are comparable and thus can be globally ordered." (Methods). The size:
  "AUC values of less than 0.3 can be observed on random datasets rather than the expected 0.5" (abstract).
- **The same for average precision.** Forman and Scholz 2010 (`forman2010apples`, full text, SIGKDD Explorations):
  pooling "assumes that the classifier should produce well-calibrated probability estimates. [...] it will downgrade
  classifiers that rank well if they have poor calibration across folds" (section 2.2); "it is not meaningful to
  compare the scores from different folds. Note that this also applies for ranking metrics such as Precision at 20
  and Mean Average Precision; such metrics need to be computed separately for each fold and then averaged."
  (section 3.2). The exception they allow: "If, on the other hand, the classifiers are intended to be calibrated and
  one wishes to penalize methods that produce inferior calibration, then one may sort all soft classifier outputs
  together" (section 3.2).
- **Averaging has its own failure: a fold with no positive.** Forman and Scholz: "if there were any fold containing no
  positives, it would be impossible to compute AUC for that fold. [...] without stratification—such as in a
  multi-label setting—and with great imbalance for some of the classes, this problem could arise. In this situation,
  some software libraries may fail altogether, others may silently substitute a zero or skip such folds."
  (section 2.2). Airola et al. 2010 (`airola2010auc`, full text, PMLR): "the number of positive-negative example pairs
  in the folds may be too small for calculating AUC reliably when using small imbalanced datasets. [...] For such
  folds, the AUC cannot be calculated." (section 2).
- **Averaging costs variance; the pooling bias depends on the setting.** Airola et al.: "In terms of variance, the
  averaged fivefold and tenfold cross-validation proved to be inferior to the pooled strategies and LPOCV. On
  low-dimensional data sets, large negative bias was observed in the pooled estimators [...] However, with increased
  dimensionality this effect disappeared" (section 4).
- **AUPRC adds a problem AUC does not have.** Saito and Rehmsmeier 2015 (`saito2015precisionrecall`, full text,
  Europe PMC): "the baseline of PRC is determined by the ratio of positives (P) and negatives (N) as y = P / (P + N).
  [...] Because of this moving baseline, AUC (PRC) also changes with the P:N ratio." (section "PRC"). By this pass's
  reasoning: per-draw AUPRC values for one symptom are therefore not on one scale when the draws hold different
  numbers of positive drugs for it, so their plain average mixes baselines; a paired difference of two predictors on
  the same draw shares the baseline, which removes it to first order but no source read says so for AUPRC.
- **For the project.** The sources support computing the metric inside each draw and combining across draws (by
  average or, for the test, by 1.5), not pooling scores across draws into one ranking, unless calibration across
  fits is itself part of the claim. A macro average over symptoms meets the no-positive case at once: a symptom with
  no positive among a draw's held-out drugs has no AUPRC on that draw. Which symptoms count on a draw then depends on
  the draw. The rule for that (a fixed symptom set with a minimum count asserted per draw, read from labels only as
  counts) would have to be registered; 9.35's note that rejection on "symptom support" reads labels applies to it.
  No source read addresses it.

### 1.8 The options side by side

Fits are per predictor. K is the number of draws; "half" means the fit uses half the data.

| Option | Error rate controlled | Assumptions | Cost in fits | Source |
| --- | --- | --- | --- | --- |
| One draw, within-draw paired test (9.35 as ruled; McNemar is the classification analogue) | Level for the two fitted predictors on that draw; says nothing on spread across training sets | Independent test units (or the right bootstrap unit) | 1 | `bengio2004nounbiased` 8.1; `dietterich1998approximate`; `bayle2020cvci` 5.2 ("valid", less powerful) |
| Resampled paired t over K random hold-outs, uncorrected | None: liberal, worse as K grows | Treats draws as independent, which they are not | K | `dietterich1998approximate` 3.3, 5 |
| k-fold cross-validated paired t | None: "somewhat elevated" | Treats folds as independent | k | `dietterich1998approximate`; `bengio2004nounbiased` |
| Corrected resampled t (factor 1/K + n2/n1) | Empirical only: near nominal in simulations; variance estimate "may have a positive or negative bias" | i.i.d. examples; loss a mean over examples; loss on a test example about independent of the training draw | K (15 enough in their study) | `nadeau1999inference`; `bouckaert2004replicability` |
| Conservative Z | Conservative if variance falls with training size (a conjecture) | i.i.d. examples; data halved | 2 × M × J (M = 10, J = 15 used), each on under half | `nadeau1999inference` |
| 5x2cv paired t (or the combined F form, not read) | Empirical only: "acceptable"; fooled when replications vary | i.i.d. examples; question is about training on half | 10, half | `dietterich1998approximate`; `nadeau1999inference`; `bouckaert2004replicability` |
| Corrected repeated k-fold t (r × k) | Empirical only; one source says the correction is "not appropriate" under disjoint folds | As corrected resampled t | r × k (100 used) | `bouckaert2004replicability`; against: `markatou2005variance` |
| k-fold central limit theorem test | Asymptotic level for the k-fold test error difference | i.i.d. examples; loss a function of one test point; stable learner; fails for unstable learners | k | `bayle2020cvci` |
| Influence-curve interval for cross-validated AUC | Asymptotic coverage; 0.88 to 0.91 at n = 500 | i.i.d. units or repeated measures on independent units; AUC of one predictor only | k | `ledell2015cvauc` |
| Nested cross-validation interval | Empirical coverage near nominal; no difference version yet | i.i.d.; squared or binary loss | about 1000 × that of k-fold | `bates2024crossvalidation` |
| Per-draw valid p-value, combined by twice the median or twice the mean | Finite-sample level under any dependence between draws, given valid per-draw p-values; conservative | Only that each draw's p-value is valid for that draw | K | `vovk2020combining`; `meinshausen2009pvalues`; `gasparin2025exchangeable`; power: `diciccio2020exact` (abstract) |
| Label permutation with refitting | Level for "no relation between inputs and labels", not for A against B | Exchangeable labels under the null | (r + k) × the fits of one evaluation, k about 100 | `ojala2010permutation` |
| Paired randomisation within a draw (exchange the two predictors' outputs by unit) | Exact or Monte Carlo level for the two fitted predictors on that draw; any metric | Units exchangeable between predictors under the null | 0 extra | `yeh2000accurate` |
