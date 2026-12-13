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
  n2/(n1+n2)." (section 3; the symbols are restored from a scanned text layer, and the fraction is confirmed by
  arithmetic against the factor Bouckaert and Frank print: with ρ = n2/(n1+n2), ρ/(1−ρ) = n2/n1). The approximation
  says the loss on a test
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
- **The combined 5x2cv F test.** Alpaydin 1999 (`alpaydin1999combined`, **abstract only**, PubMed): "we noticed that
  the 5 x 2 cv t test result may vary depending on factors that should not affect the test, and we propose a variant,
  the combined 5 x 2 cv F test [...] Simulation results show that this combined version of the test has lower type I
  error and higher power than 5 x 2 cv proper." Same ten fits; the level is again a simulation result.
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
  (section 7; their experiments use "200 random splits", section 5). It is not yet a test of a difference: "We
  anticipate that nested CV can be extended to give valid confidence intervals for the difference in prediction error
  between two models." (section 7). Its support is empirical, for squared error and binary loss.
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
  (section 3.2). Cost: "in total we will compute the error of the classifier r + k times" with "r = 10 and k = 100"
  found sufficient (section 3.2), each a full cross-validation. Varoquaux 2018: "Permutation testing gives good
  statistical control on the prediction accuracy" (section 2.2). This null (labels unrelated to inputs) is not H1's,
  which compares a model with baselines that themselves beat chance; no source read gives a refitting permutation
  test of one predictor against another.
- **A paired randomisation test inside one test set compares two predictors and needs no refit.** Yeh 2000
  (`yeh2000accurate`, full text, COLING proceedings): for metrics that are not sums over items, "we use a
  compute-intensive randomization test [...] which also avoids this independence assumption" (section 1); "Under the
  null hypothesis, the two techniques are not really different, so any response produced by one of the techniques
  could have just as likely come from the other. So we shuffle these responses, reassign each response to one of the
  two techniques (equally likely to either technique) and see how likely such a shuffle produces a difference [...]
  at least as large as the difference observed" (section "Using randomization for precision and F-score"). It is
  exact when all 2^n reassignments are run and approximate otherwise (same section). By this pass's reasoning: for the project the unit exchanged would be the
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
  classifiers that rank well if they have poor calibration across folds" (section 2.4); "it is not meaningful to
  compare the scores from different folds. Note that this also applies for ranking metrics such as Precision at 20
  and Mean Average Precision; such metrics need to be computed separately for each fold and then averaged."
  (section 3.2). The exception they allow: "If, on the other hand, the classifiers are intended to be calibrated and
  one wishes to penalize methods that produce inferior calibration, then one may sort all soft classifier outputs
  together" (section 3.2).
- **Averaging has its own failure: a fold with no positive.** Forman and Scholz: "if there were any fold containing no
  positives, it would be impossible to compute AUC for that fold. [...] without stratification—such as in a
  multi-label setting—and with great imbalance for some of the classes, this problem could arise. In this situation,
  some software libraries may fail altogether, others may silently substitute a zero or skip such folds."
  (section 2.4). Airola et al. 2010 (`airola2010auc`, full text, PMLR): "the number of positive-negative example pairs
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
| 5x2cv paired t (or the combined F form, abstract only) | Empirical only: "acceptable"; fooled when replications vary | i.i.d. examples; question is about training on half | 10, half | `dietterich1998approximate`; `nadeau1999inference`; `bouckaert2004replicability` |
| Corrected repeated k-fold t (r × k) | Empirical only; one source says the correction is "not appropriate" under disjoint folds | As corrected resampled t | r × k (100 used) | `bouckaert2004replicability`; against: `markatou2005variance` |
| k-fold central limit theorem test | Asymptotic level for the k-fold test error difference | i.i.d. examples; loss a function of one test point; stable learner; fails for unstable learners | k | `bayle2020cvci` |
| Influence-curve interval for cross-validated AUC | Asymptotic coverage; 0.88 to 0.91 at n = 500 | i.i.d. units or repeated measures on independent units; AUC of one predictor only | k | `ledell2015cvauc` |
| Nested cross-validation interval | Empirical coverage near nominal; no difference version yet | i.i.d.; squared or binary loss | about 1000 × that of k-fold | `bates2024crossvalidation` |
| Per-draw valid p-value, combined by twice the median or twice the mean | Finite-sample level under any dependence between draws, given valid per-draw p-values; conservative | Only that each draw's p-value is valid for that draw | K | `vovk2020combining`; `meinshausen2009pvalues`; `gasparin2025exchangeable`; power: `diciccio2020exact` (abstract) |
| Label permutation with refitting | Level for "no relation between inputs and labels", not for A against B | Exchangeable labels under the null | (r + k) × the fits of one evaluation, k about 100 | `ojala2010permutation` |
| Paired randomisation within a draw (exchange the two predictors' outputs by unit) | Exact or Monte Carlo level for the two fitted predictors on that draw; any metric | Units exchangeable between predictors under the null | 0 extra | `yeh2000accurate` |

## 2. Choices made after looking at performance on real labels, and designs that allow development on the full dataset

### 2.1 The answer

Yes: a choice made by a person after seeing model performance on real labels of drugs that are later held out biases
the held-out estimate of those drugs, and cross-validation does not remove the bias, because the person is a step of
the procedure that is not repeated inside each draw. The sources agree on the mechanism and on the direction
(optimistic). They disagree on the size: where it has been measured on large benchmarks it was small, and the
exceptions named are small or non-independent test sets, which is the project's case. With several draws that
together hold out every drug (disjoint folds), every drug whose labels informed a human choice is in some draw's
held-out set, so no draw is clean of that choice. Three designs avoid it, and they are not equivalent:

1. **Development that reads no label of any drug that can be held out**, or
2. **a fixed development set excluded from every draw**, or
3. **a mechanism that limits what each look at held-out performance reveals** (the reusable holdout), which the
   sources themselves say does not rescue small samples.

Collecting labels for every drug before the draws, by one fixed procedure that never sees model output, is not by
itself a leakage route in any taxonomy read. It becomes one through three doors the sources do name: a
data-dependent step of the procedure fitted on all rows; the procedure being revised after anyone has seen
performance; or the collected labels reaching features, constraints or sampling. No source read addresses label
collection as such; the answer is by this pass's reading of the general conditions.

### 2.2 Does it bias the estimate?

- **The mechanism.** Dwork et al. 2015 (`dwork2015holdoutreuse`, full text, the authors' arXiv copy of 25 September
  2015 of the NeurIPS paper): "Because the predictor is independent of the holdout dataset, such an estimate is a
  valid estimate of the true prediction accuracy [...] However, in practice the holdout dataset is rarely used only
  once, and as a result the predictor may not be independent of the holdout set, resulting in overfitting to the
  holdout set" (section 1). Multiplicity corrections do not cover it: "such static approaches do not apply if the
  estimates or hypotheses tested on the holdout are chosen adaptively: that is, if the choice of hypotheses depends
  on previous analyses performed on the dataset." (section 1). Their list of adaptive uses includes "feature
  selection, [...] checking a stopping condition, and analyst-in-the-loop decisions" (section 1). The Science paper
  of the same year (`dwork2015reusable`, **abstract only**): "Existing approaches to ensuring the validity of
  inferences drawn from data assume a fixed procedure to be performed, selected before the data are examined."
- **Cross-validation does not protect against it.** Hosseini et al. 2020 (`hosseini2020tried`, **abstract only**):
  "Overhyping occurs when analysis decisions are made after observing analysis outcomes and can produce results that
  are partially or even completely spurious. It is commonly assumed that cross-validation is an effective protection
  against overfitting or overhyping, but this is not actually true. In this article, we show that spurious results
  can be obtained on random data by modifying hyperparameters in seemingly innocuous ways, despite the use of
  cross-validation." The note of 28 November already holds the rule this breaks: "all steps of the algorithm,
  including classifier parameter tuning, be repeated in each CV loop" (`varma2006biascv`, quoted there, not re-read)
  and "model selection should be viewed as an integral part of the model fitting procedure, and should be conducted
  independently in each trial" (`cawley2010overfitting`, quoted there, not re-read). A person's choice cannot be
  repeated independently inside each draw.
- **The same point as selection.** Kriegeskorte et al. 2009 (`kriegeskorte2009circular`, full text, PMC2841687
  through the PubMed connector): "'double dipping' – the use of the same data for selection and selective analysis –
  will result in distorted descriptive statistics and invalid statistical inference whenever the test statistics are
  not inherently independent of the selection criteria under the null hypothesis." (Introduction). Their example is
  a choice made on all data before a clean train/test split: "selection of ROI voxels using all data can strongly
  bias estimates of decoding accuracy and yield spuriously significant test results. [...] For the selected voxel
  set, thus, training and test data sets are no longer independent." (Example 1). The analysis that reported
  "accuracies above 90%" gave "equivalent results" on "data generated with a Gaussian random generator" (Example 1).
- **Small noisy readings make it worse.** Varoquaux 2018: "With a high-variance test statistic, as cross validation
  on few samples, methodological choices can have a drastic impact on the outcome of the analysis." (section 2.2);
  "arbitrary choices can leads to artificial improvements in the prediction accuracy measured by cross-validation
  [...] The larger is the variance of the measure of the prediction score, the larger are these effects. [...] The
  standard remedy is to keep a large independent test set." (section 2.2).
- **How large, where measured.** Roelofs et al. 2019 (`roelofs2019metaanalysis`, full text, NeurIPS), over one
  hundred Kaggle competitions where a public holdout was queried repeatedly and a private one once: "Our study
  shows, somewhat surprisingly, little evidence of substantial overfitting." (abstract); "the overall effect sizes of
  (potential) overfitting are typically small (e.g., less than 1% classification accuracy)" (section 1). The
  exceptions: "these competitions usually have pathologies such as non-i.i.d. data splits or (effectively) small
  test sets" (section 1); one outlier had "a total test set size of about 4,000 but is only derived from 7 human test
  subjects", another "a public test set of size 90. Very small (effective) test sets make it easier to reconstruct
  the public / private split (and then to overfit), and also make the public and private scores more noisy."
  (section 3.2). Recht et al. 2019 (`recht2019imagenet`, full text, ICML): on new test sets for CIFAR-10 and
  ImageNet, "Our results suggest that the accuracy drops are not caused by adaptivity" (abstract), with the caveat
  "While our experiments rule out the most dangerous form of adaptive overfitting, we remark that they do not exclude
  all variants. For instance, it could be that any test set adaptivity leads to a roughly constant drop in accuracy."
  (section 5.1).
- **Read for the project, by this pass's reasoning.** The reassuring measurements are on test sets of thousands of
  independent items. A held-out draw here has a small effective number of units (the note of 28 November gives about
  six held targets per draw as history, on the table of 13 October 2026, which is not the draw's graph), and Roelofs
  et al. name exactly small effective test sets as where overfitting to the holdout showed. So the size found small
  elsewhere cannot be assumed small here. The direction for a comparison is less clear than for a single score: Recht
  et al. report "Few Changes in the Relative Order" of models between the original and new test sets (section 3.3),
  which speaks for comparisons being more robust than absolute scores, but a person developing the model and not the
  baselines adapts one arm only.

### 2.3 Designs that allow development on the full dataset

- **Label-free development.** Supported by the independence condition, with one warning. Kriegeskorte et al.:
  "Selective analysis is a powerful tool and perfectly justified whenever the results are statistically independent
  of the selection criterion under the null hypothesis." (Introduction); their policy: "If this has been explicitly
  demonstrated, then all data are used for selective analysis. Otherwise, an independent data set is used"
  (section "A policy for noncircular analysis"). The warning is that label-free is not automatically independent.
  Moscovich and Rosset 2022 (`moscovich2022unsupervised`, full text, the authors' arXiv copy of 27 May 2021): "It is
  often believed that such preprocessing stages, if done in an unsupervised manner (that does not incorporate the
  class labels or response values) are generally safe to do prior to cross-validation. [...] We demonstrate that
  unsupervised preprocessing can, in fact, introduce a substantial bias into cross-validation estimates [...] This
  bias may be either positive or negative" (Summary). Their rule: "all data-dependent unsupervised preprocessing
  operations should be determined using only the training set [...] preprocessing steps should be deemed an
  inseparable part of the learning algorithm." (section 1.2). `kapoor2023leakage` (checked on Europe PMC's full text
  for this pass) lists it as leakage: "[L1.2] Pre-processing on training and test set. Using the entire dataset for
  any pre-processing steps, such as imputation or over/under sampling, results in leakage." By this pass's reasoning:
  the project's graph holds held-out drugs' targets by design (a transductive setting none of these sources treats),
  so "label-free development on the full graph" is the registered question and not a leak, but label-free steps
  whose output depends on which rows exist (a threshold, a vocabulary, a normalisation fitted on all rows) fall under
  Moscovich and Rosset's warning and are either refitted per draw or shown to be fixed before the draws.
- **A fixed development set excluded from every draw.** This is the lock box. Blum and Hardt 2015
  (`blum2015ladder`, full text, ICML) describe the practice: "existing solutions such as the one used by Kaggle
  further partition the test set into two parts. One part of the test set is used for computing scores on the public
  leaderboard. The other is used to rank all submissions after the competition ended. [...] While this solution
  increases the quality of the private leaderboard, it does not address the problem of maintaining accuracy on the
  public leaderboard." (section 1). Roelofs et al. is the evidence that it works at scale: "Performance on a separate
  test set used only once determined the final ranking." (abstract). Hosseini et al. (**abstract only**): "We
  recommend a number of techniques for limiting overhyping, such as lock boxes, blind analyses, pre-registrations,
  and nested cross-validation." Kriegeskorte et al.: "A simple way to ensure independence is to use independent data
  for selection and selective analyses." (Conclusion). The cost, by this pass's reasoning: with disjoint folds over
  the remaining drugs, the development drugs are never scored, so "each drug held out once" becomes "each
  non-development drug held out once", and the claim is about the population the non-development drugs represent.
  If the development set is drawn at random by the same rule as a fold, that population is the same; if it is the
  drugs that happened to be looked at first, it is not (`kapoor2023leakage` L3.3, section 3 below).
- **The reusable holdout.** Dwork et al. 2015: Thresholdout "exposes very little information about the mean of φ on
  the holdout set: if φ does not overfit to the training set, then the analyst receives only the confirmation of
  closeness, that is, just a single bit. On the other hand, if φ overfits then Thresholdout returns the mean value
  of φ on the training set perturbed by carefully calibrated noise. [...] for datasets consisting of i.i.d. samples
  these modifications provably prevent the analyst from constructing functions that overfit to the holdout set.
  [...] Naturally, the specific guarantees depend on the number of samples n in the holdout set." (section 1.1). Its
  conditions are i.i.d. samples, queries that are means of a bounded function of one sample ("For any function φ : X
  → [0, 1] given by the analyst", section 1.1), and every look passing through the mechanism. Varoquaux 2018:
  "Improvements on cross-validation such as the reusable holdout (Dwork et al., 2015) cannot circumvent intrinsic
  limitations of small samples" (section 2.2). AUPRC is not a mean of a function of one sample. By this pass's
  reasoning the reusable holdout is not available to the project as published.
- **Blind analysis.** Varoquaux 2018: "clinical trials often use blind analysis where part of the labels are unknown
  to the statistician." (section 2.2). This is 9.35's own lockbox blinding; no further source on it was read.
- **Nested cross-validation** makes development part of each draw and so needs the development to be an algorithm.
  It is the design the note of 28 November calls M3 for the ceiling. It does not admit a person's choices.

### 2.4 Is collecting labels for every drug before the draws a leakage route?

No source read treats label collection before a split as leakage or as safe; the taxonomy in `kapoor2023leakage`
has no such entry (its entries are L1.1 to L1.4 on train/test separation, L2 on illegitimate features, L3.1 to L3.3
on the test distribution; checked for this pass). What the sources give are conditions, applied here by this pass:

- **Collection by a fixed procedure that never sees model output is independent of the results under the null**, which
  is Kriegeskorte et al.'s condition for using all data ("perfectly justified whenever the results are statistically
  independent of the selection criterion under the null hypothesis"). The benchmarks the sources study (Kaggle
  competitions, CIFAR-10, ImageNet) had their test labels collected before any model was scored. So collection as
  such is not a route.
- **Door 1: a data-dependent step of the collection fitted on all drugs.** A minimum support per symptom, a merged
  vocabulary, a synonym map or a class-label rule chosen from the pooled label table is preprocessing on training and
  test rows together (`kapoor2023leakage` L1.2; Moscovich and Rosset: the bias "may be either positive or
  negative"). It reads held-out labels. Whether it matters depends on whether the step would come out differently
  without the held-out rows; the sources' remedy is to fix it before the data or refit it per draw.
- **Door 2: the procedure changing after performance has been seen.** Then the labels are no longer made by "one
  fixed procedure": Hosseini et al.'s "analysis decisions [...] made after observing analysis outcomes". A dated,
  frozen procedure with its hash, registered before any model is scored, closes this.
- **Door 3: collected labels of later-held-out drugs entering training-time quantities.** `kapoor2023leakage` L1.3:
  "Feature selection on the entire dataset results in using information about which feature performs well on the
  test set". This is what row 9.134 already rules against ("Sourced labels for held-out items may be collected but
  never enter any constraint or loss"), and its ordering rule (fix the split, then sample for sourcing from the
  training portion) addresses a fourth door the sources do not name: the held-out set deciding what gets sourced.
  **With several draws, 9.134's order cannot be kept as written**, because there is no single training portion: every
  drug is held out in some draw. The equivalent, by this pass's reasoning, is that every label-dependent training-time
  quantity is recomputed inside each draw from that draw's training drugs alone, which is the per-draw refitting the
  sources ask for. Whether that is acceptable for sourced constraints is the owner's call; no source decides it.
- **A fifth consideration the sources raise without settling: people.** Collecting labels for every drug means the
  people developing the model can see them. The independence the sources require is of the analysis, not of the
  file. Collection is safe only together with design 1 or 2 of 2.3.

## 3. Whether accepting draws by a label-free criterion changes how results across accepted draws may be combined

### 3.1 The answer

It changes three things, and leaves one unchanged.

- **Unchanged: the validity of each accepted draw's own test, and of a combination that assumes nothing about
  dependence.** A label-free criterion does not read the outcome, so a test that is valid given the draw stays valid
  given an accepted draw. Twice-the-median or twice-the-mean of the accepted draws' p-values keeps its level (1.5),
  since that rule needs only valid p-values, and draws accepted one at a time by one fixed rule in a fixed seed order
  remain exchangeable. This sentence is this pass's reasoning from the rule's stated condition; no source read
  applies the rule to accepted draws.
- **Changed: the reference set.** Any analysis that uses the spread or distribution over draws must use the
  distribution over accepted draws only.
- **Changed: the estimand.** The combined result is about held-out sets that pass the criterion.
- **Changed for disjoint folds: the unit of acceptance.** A partition is one draw of K folds, not K draws; accepting
  or rejecting fold by fold is a different procedure from accepting or rejecting the partition, and the sources only
  cover procedures that can be replicated as a whole.

### 3.2 The sources

All but one of these were read by the passes of 28 November; the quotations are from that note (item 7) unless marked
"checked", in which case this pass read the saved copy again.

- **The analysis must be made over accepted draws.** `morgan2012rerandomization`: "(6) Analyze the results using a
  randomization test, keeping only simulated randomizations that satisfy the balance criterion specified in Step
  (2)." (section 2.1). `li2016constrained`: "the unadjusted permutation test carries the desired type I error rate as
  long as the candidate set size is not too small" (abstract). By this pass's reasoning: the analogue here is any
  null or reference distribution built from draws (the pseudo-draws that calibrate 9.35's curve, or a relative bar
  as in section 4), which must be made by the same accept-or-redraw procedure as the real draws.
- **Accepted draws vary less, and the analysis may use that only if it reflects the procedure.**
  `morgan2012rerandomization` (checked): "When the covariates are correlated with the outcome, rerandomization
  increases precision. If the analysis reflects the rerandomization procedure, this leads to more precise estimates,
  more powerful tests and narrower confidence intervals." (section 6). By this pass's reasoning, by analogy: if the
  leakage statistic correlates with the reading (the note of 28 November, item 8, supports the direction), accepted
  draws' readings vary less than unrestricted draws' would, and they are shifted (the note's arithmetic). The
  reduced spread helps an across-draw summary; the shift is the estimand change below.
- **The procedure must be replicable as a whole.** `morgan2012rerandomization`: valid inference needs "any
  randomization scheme that can be replicated when conducting the randomization test" (section 2.2), and "We only
  advocate rerandomization if the decision to rerandomize or not is based on a pre-specified criterion." (section 1).
  For several draws this means the number of draws, the seed order, the criterion, and what happens when a seed
  fails (skip to the next seed; never choose among passing seeds) are fixed before the first draw.
- **Acceptance rate and the units it forces together.** `morgan2012rerandomization`: "The chosen pa must leave enough
  acceptable randomizations to perform a randomization test." (section 2.2). `ivers2012allocation`:
  "Over-constraint due to strict balancing requirements that result in very few eligible allocations may force
  certain clusters together. [...] This is not desirable since it means that the allocation is no longer truly
  random". With several accepted draws this has a visible form the single draw did not: how often each drug or
  target block is held out across the accepted draws. Under repeated random hold-out without a criterion each drug
  has the same inclusion probability; under acceptance some may be held out often and some never. It is label-free
  and can be reported. By this pass's reasoning it also bears on combining: an average over accepted draws weights
  drugs by their inclusion frequency.
- **The estimand is conditional, and a selected test set can be a leak in its own right.** `kapoor2023leakage` L3.3
  (checked): "selection bias, which entails choosing a non-representative subset of the dataset for evaluation.
  [...] excluding the data corresponding to borderline cases of autism leads to leakage because the test set is no
  longer representative of the general population about which claims are made." Their example errs optimistically
  (hard cases removed). 9.35's criterion removes draws with more leakage, which the sources of the note's item 8 say
  are the easier ones, so the direction is the opposite, but the form is the same: the claim has to be worded for
  the accepted population. The rerandomisation results on unbiasedness do not carry over (the note, item 7: they
  need equal groups and a symmetric criterion).
- **Disjoint constrained folds.** No source read treats an acceptance criterion applied to the folds of a partition.
  The nearest are constrained allocations in cluster trials (`ivers2012allocation`, `li2016constrained`), where the
  whole allocation is drawn from the set of acceptable allocations: "the actual allocation would be chosen randomly
  from this constrained list, thereby achieving an acceptable allocation while retaining randomness in the selection
  process." (`ivers2012allocation`). By this pass's reasoning: for folds this means drawing a whole partition and
  accepting it only if every fold passes. If folds passed independently the acceptance probability would be the
  single-fold rate to the power K: at 0.9 and seven folds about 0.48, at 0.75 about 0.13 (arithmetic, not a
  measurement; folds of one partition are not independent, since one fold's seen-target share constrains the
  others'). The note's arithmetic says the shift grows as acceptance falls. Repairing a failing fold by moving drugs
  is an optimised split, which the note rejected (M15 to M17). So disjoint folds with a per-fold gate are the
  over-constraint case the sources warn of unless the gate is loose; repeated random hold-out applies the gate one
  draw at a time and does not compound.
- **Stratified cross-validation is the accepted precedent for constraining folds, and it reads labels.** Parker et
  al. 2007: "stratified repeated holdout and a modified version of k-fold cross-validation, balanced, stratified
  cross-validation and balanced leave-one-out cross-validation, avoids the bias. Therefore for model selection and
  evaluation of microarray and other small biological datasets, these methods should be used and unstratified
  versions avoided." (abstract). So the literature does not treat a constraint on folds as invalidating the
  combination; it treats the constrained procedure as the procedure. Stratification on symptom labels is not
  label-free and 9.35 refuses it; the precedent is for the logic, not for that criterion.

## 4. An absolute bar against a relative one for accepting a draw

### 4.1 The answer

Nothing read compares the two bars for a held-out draw. The rerandomisation literature treats them as two ways of
writing one rule and chooses between them on acceptance rate; the matching literature argues that a bar should be on
the scale of the harm, should not depend on sample size, and that no bar makes residual imbalance harmless. Read
against those, each candidate has one property the sources favour and one they warn about:

- **9.35's absolute bar (adversary's advantage below one standard error of the reading)** is on the scale of the
  harm, which the sources favour, and moves with sample size, which they warn about: a noisier reading tolerates more
  leakage. Its acceptance rate is whatever the graph gives, unknown until measured.
- **The relative bar (at or below the median leakage of ordinary draws at the same held-out fraction)** fixes the
  acceptance rate at one half by construction, which the rerandomisation sources treat as the quantity to choose,
  and says nothing about how much leakage an accepted draw carries: if ordinary draws leak heavily, half of them
  still pass.

### 4.2 The sources

- **A threshold and an acceptance probability are the same rule written two ways.** `morgan2012rerandomization`
  (checked): "A randomization is deemed 'acceptable' whenever M falls below a certain threshold, a. Let pa be the
  proportion of randomizations that are acceptable, so that P(M ≤ a) = pa. Either a or pa can be specified a priori,
  and then the other is fixed either using M ∼ χ²_k if sample sizes are large enough or using an empirical
  distribution of M achieved through simulation." (section 3). The relative bar is "specify pa = 0.5 and read a off
  the simulated distribution"; the absolute bar is "specify a and let pa be what it is".
- **What the choice trades.** `morgan2012rerandomization` (checked): "The choice of pa involves a trade-off between
  better balance and computational time; smaller values of pa ensure better balance" (section 2.2).
  `li2018asymptoticrerandomization` (checked, the authors' arXiv copy saved on 28 November): "we do not want pa to be
  too small [...] Too small pa will result in few randomizations, making the repeated sampling inference
  intractable, even asymptotically, as well as the randomization tests powerless [...] Furthermore, as illustrated
  by later examples, the gain from reducing pa usually decreases as pa becomes smaller." (the subsection on the
  Mahalanobis distance). Their setting wants small pa (they use 0.001) because tighter balance only gains precision
  there. The project's setting differs: by the note's arithmetic a lower pa shifts the reading (0.80 of its spread
  at 0.5, 0.11 at 0.95, times the correlation). So the relative bar at the median sits where the shift is already
  large, and its rate is known in advance; the absolute bar's shift is unknown until its rate is measured.
- **No threshold makes the residue harmless; the harm is the imbalance times its effect on the outcome.** Imai, King
  and Stuart 2008 (`imai2008misunderstandings`, full text, the typeset article on the second author's site):
  "matching contains no threshold below which the level of imbalance is always acceptable" (section 7.3), shown with
  a regression model in which the bias is "Gγ", the imbalance G times the covariates' coefficients γ on the outcome
  (section 7.3). By this pass's reasoning: 9.35's adversary measures that product (what the leaked labels buy, on the
  reading's own scale), where a bar on the seen-target share alone would measure only G. The relative bar as worded
  ("the median leakage") can be on either scale; on the adversary's scale it keeps this property.
- **A bar should not move with sample size.** Imai, King and Stuart: "Any statistic that is used to evaluate balance
  should have two key features: (a) it should be a characteristic of the sample and not of some hypothetical
  population and (b) the sample size should not affect the value of the statistic." (section 7.3); of test-based
  bars, "a smaller sample size typically produces less statistical power and hence a larger p-value" (section 7.2).
  Austin 2009 (`austin2009balance`, full text, Europe PMC): "Unlike t-tests and other statistical tests of
  hypothesis, the standardized difference is not influenced by sample size." (section 3.2). "One standard error of
  the reading" is a sample-size-dependent bar: with fewer held-out units the standard error is larger and more
  leakage passes. 9.35's reason for it is different from a balance test's (leakage below what the reading can
  resolve), and the row's history removed the fixed alternative (0.05) on 15 October 2026; the sources' objection
  still applies to the consequence. With several draws there is one more, by this pass's reasoning: draws of equal
  held-out fraction have different standard errors, so one bar in standard-error units is a different absolute bar
  on each draw.
- **Absolute conventions exist and are admitted to be conventions.** Austin 2009: "A limitation to their use is lack
  of consensus as to what value of a standardized difference denotes important residual imbalance [...] some
  researchers have proposed that a standardized difference of 0.1 (10 per cent) denotes meaningful imbalance in the
  baseline covariate. It is likely that the threshold for acceptable imbalance depends, to some degree, on the
  prognostic importance of the covariate in question." (section 3.2). This is the position 9.35 states about itself
  ("the honest claim is that and not 'no convention anywhere'").
- **A reference distribution of ordinary draws as the yardstick.** Austin 2009 proposes reading an observed
  imbalance against "the sampling distribution of the standardized difference when the true standardized difference
  is equal to zero, thereby allowing one to determine the range of standardized differences that are plausible"
  (abstract). That is a relative bar against what chance alone produces, used as a diagnostic and not as a gate.
  `joeres2025datasail` (the note, item 8, not re-read) reports leakage relative to random splits in the same way.
  Neither uses the median as a gate.
- **Not read:** the one-standard-error rule of model selection as a studied object (Chen and Yang 2021 was refused,
  section 8); equivalence and non-inferiority margins (Walker and Nowacki 2011 seen in abstract only and cited for
  no claim). By this pass's reasoning, without a source: both bars compare an estimate of the adversary's advantage
  with a bar and ignore the estimate's own error; an equivalence framing would ask that an upper confidence limit
  of the advantage sit below the bar. No source read applies that to a split.

### 4.3 What the two bars imply with several draws, by this pass's reasoning

Not sourced; arithmetic and consequences of the above, for the owner to weigh.

- Relative at the median: about two candidate draws per accepted draw; the accepted set is the lower half of the
  leakage distribution; the shift per the note's arithmetic is 0.80 times the correlation, in units of the reading's
  spread over draws, on every draw, so it does not average out across draws. The bar has to be computed from a
  reference set of ordinary draws fixed in advance (how many, which seeds), on the graph of the draw, label-free or on
  development pseudo-draws as 9.35 does; and "ordinary cross-validation draws" has to be defined (ordinary random
  drug hold-out, or the item-25 target rule).
- Absolute at one standard error: acceptance rate unknown until the 9.151 graph exists; if it is high the shift is
  small and several draws are nearly ordinary draws; if it is low the over-constraint warnings of section 3 apply and
  disjoint folds become infeasible first.
- The two can be combined without contradiction in the sources' terms (accept if below the absolute bar; report the
  draw's quantile in the ordinary-draw distribution), which is `morgan2012rerandomization`'s "either a or pa", with
  the other reported.

## 5. What this adds up to for the choice between one draw and several

By this pass's reasoning from sections 1 to 4; none of it is a recommendation on the owner's question beyond what
the sources bear.

- One draw (9.35 as ruled) has a known level for the fitted models on that draw and no information about spread
  across draws. That is a limit the sources state plainly (`bengio2004nounbiased` 8.1), not a defect of the rule.
- Several draws can keep a known level only by (a) a per-draw valid test combined by twice the median or mean, at a
  cost in power that can exceed the gain (`diciccio2020exact`, abstract), or (b) accepting an asymptotic or
  empirical level from a method built for independent examples and mean losses.
- Repeated random hold-out fits the per-draw gate, the fixed seed order and the exchangeable combination. Disjoint
  folds give every non-development drug one out-of-fold prediction but meet the over-constraint problem with a
  per-fold gate, and pooling those predictions into one AUPRC is what `parker2007stratification` and
  `forman2010apples` advise against.
- Whichever is chosen, development that has looked at real-label performance on drugs that can be held out is the
  larger threat to the level than the choice of test, on the sources of section 2, and it is the one the several-draw
  design makes harder to avoid, because no drug is outside every draw unless a development set is fixed first.

## 6. What stayed unsourced or unread

- **Unsourced, and said so where used:** any variance or test for a difference of AUPRC across overlapping draws; a
  cluster or group version of the corrected resampled t; a per-draw paired randomisation test with drug blocks as
  units (Yeh's test is for independent items); the power of the twice-the-median rule at the project's number of
  units; an acceptance criterion on test-set draws (all transfers are from treatment allocation); the combination
  rule applied to accepted draws; label collection before a split; the median as an acceptance bar; the macro
  average when a symptom has no positive in a draw.
- **Named by sources read, not read themselves:** Yang 2007 and Wager 2020 (comparison easier than estimation);
  Austern and Zhou 2020 (a central limit theorem for cross-validation; cited by Bates et al. as an arXiv preprint,
  status not checked); Guo and Shah 2024 (rank-transformed subsampling for combining splits); Ritzwoller and Romano
  2023; Rabinowicz and Rosset 2020 (cross-validation for correlated data), which is the nearest named work to the
  project's dependent units and the first thing a further pass should read; Stelzer et al. 2013 (permutation
  tests); Benkeser et al. 2020 (cross-validated AUC, small samples).
- **Searched for and not found in what was read:** a published test for paired comparison under repeated grouped
  hold-out; a treatment of pooled against per-fold AUPRC beyond Forman and Scholz's one sentence on mean average
  precision.

## 7. Proposed entries for `docs/references.bib`

Not added to `docs/references.bib`. Fields for works in PubMed are from the PubMed record (through the connector)
and were confirmed against Europe PMC's record (saved `7998fd58f286d3d0.txt`). Fields for works PubMed lacks are from
Crossref confirmed against OpenAlex (saved records named in the progress log). For JMLR, NeurIPS and PMLR papers
Crossref holds no record; fields are from the proceedings' or journal's own page confirmed against OpenAlex. Where
the two disagree, or a field rests on one, the note says so. "Not in PubMed" below means the work is outside
PubMed's scope or was not looked up there; it was not searched for each one. `kapoor2023leakage`,
`morgan2012rerandomization`, `ivers2012allocation`, `li2016constrained`, `li2018asymptoticrerandomization`,
`varma2006biascv`, `cawley2010overfitting` and `joeres2025datasail` are already in the file.

```bibtex
@article{bengio2004nounbiased,
  author = {Bengio, Yoshua and Grandvalet, Yves},
  title = {No Unbiased Estimator of the Variance of K-Fold Cross-Validation},
  journal = {Journal of Machine Learning Research},
  year = {2004}, volume = {5}, pages = {1089--1105},
  url = {https://www.jmlr.org/papers/v5/grandvalet04a.html},
  note = {Not in PubMed; no DOI. Fields from the PDF's own header ("Journal of Machine Learning Research 5 (2004) 1089-1105 ... Published 9/04"), checked against OpenAlex, which holds the title twice: a 2004 JMLR record without volume or pages, and a 2003 record under NIPS with volume 16 and pages 1089-1105 (a conflation with the conference version; not resolved). Full text read on jmlr.org, 5 December 2026.}
}
@inproceedings{nadeau1999inference,
  author = {Nadeau, Claude and Bengio, Yoshua},
  title = {Inference for the Generalization Error},
  booktitle = {Advances in Neural Information Processing Systems 12},
  year = {1999}, pages = {307--313},
  url = {https://papers.nips.cc/paper_files/paper/1999/hash/7d12b66d3df6af8d429c1a357d8b9e1a-Abstract.html},
  note = {Not in PubMed or Crossref. Volume and year from the proceedings' page, confirmed against OpenAlex. Pages: 308 to 313 are on the PDF's running heads; 307 as the first page is from a search result's summary and from neither index. Full text read (scanned PDF) on papers.nips.cc, 5 December 2026. The journal article of the same title (Machine Learning 52(3):239-281, 2003, doi 10.1023/A:1024068626366; Crossref and OpenAlex agree) was not read: link.springer.com disallows it by robots. The authors' CIRANO report 99s-25 was saved and used for nothing quoted.}
}
@article{dietterich1998approximate,
  author = {Dietterich, Thomas G.},
  title = {Approximate Statistical Tests for Comparing Supervised Classification Learning Algorithms},
  journal = {Neural Computation}, year = {1998}, volume = {10}, number = {7}, pages = {1895--1923},
  doi = {10.1162/089976698300017197}, pmid = {9744903},
  note = {PubMed and Europe PMC agree. Full text read in the author's copy dated 30 December 1997 (web.engr.oregonstate.edu), not the typeset article; section numbers are that copy's. 5 December 2026.}
}
@article{alpaydin1999combined,
  author = {Alpaydin, E.},
  title = {Combined 5 x 2 cv F test for comparing supervised classification learning algorithms},
  journal = {Neural Computation}, year = {1999}, volume = {11}, number = {8}, pages = {1885--1892},
  doi = {10.1162/089976699300016007}, pmid = {10578036},
  note = {PubMed and Europe PMC agree; both give the author's initial only. Abstract only.}
}
@inproceedings{bouckaert2004replicability,
  author = {Bouckaert, Remco R. and Frank, Eibe},
  title = {Evaluating the Replicability of Significance Tests for Comparing Learning Algorithms},
  booktitle = {Advances in Knowledge Discovery and Data Mining},
  series = {Lecture Notes in Computer Science}, year = {2004}, pages = {3--12},
  doi = {10.1007/978-3-540-24775-3_3},
  note = {Not in PubMed. Crossref and OpenAlex agree on authors, title, year, series and pages; the book title is Crossref's; neither gives the series volume number, which is left out. A conference paper (PAKDD 2004), peer reviewed. Full text read in the authors' copy in the University of Waikato repository (hdl 10289/1451), 5 December 2026.}
}
@article{bates2024crossvalidation,
  author = {Bates, Stephen and Hastie, Trevor and Tibshirani, Robert},
  title = {Cross-Validation: What Does It Estimate and How Well Does It Do It?},
  journal = {Journal of the American Statistical Association}, year = {2024}, volume = {119}, number = {546}, pages = {1434--1445},
  doi = {10.1080/01621459.2023.2197686},
  note = {Crossref and OpenAlex agree; published online 15 May 2023, in print 2024. Full text read in the authors' arXiv copy 2104.00673v4 of 18 July 2022, not the typeset article; section numbers are that copy's. 5 December 2026.}
}
@inproceedings{bayle2020cvci,
  author = {Bayle, Pierre and Bayle, Alexandre and Janson, Lucas and Mackey, Lester},
  title = {Cross-validation Confidence Intervals for Test Error},
  booktitle = {Advances in Neural Information Processing Systems 33}, year = {2020}, pages = {16339--16350},
  note = {Not in PubMed or Crossref. Venue from the paper's own footer ("34th Conference on Neural Information Processing Systems (NeurIPS 2020)"); volume and pages from OpenAlex alone, since the proceedings' page was not fetched. Peer-reviewed conference paper. Full text read in the arXiv copy 2007.12671v2 of 31 October 2020. 5 December 2026.}
}
@article{ledell2015cvauc,
  author = {LeDell, Erin and Petersen, Maya and van der Laan, Mark},
  title = {Computationally efficient confidence intervals for cross-validated area under the ROC curve estimates},
  journal = {Electronic Journal of Statistics}, year = {2015}, volume = {9}, number = {1}, pages = {1583--1607},
  doi = {10.1214/15-EJS1035}, pmid = {26279737}, pmcid = {PMC4533123},
  note = {PubMed and Europe PMC agree. Full text read through the PubMed connector's full-text tool (PMC4533123), 5 December 2026.}
}
@article{markatou2005variance,
  author = {Markatou, Marianthi and Tian, Hong and Biswas, Shameek and Hripcsak, George},
  title = {Analysis of Variance of Cross-Validation Estimators of the Generalization Error},
  journal = {Journal of Machine Learning Research}, year = {2005}, volume = {6}, pages = {1127--1168},
  url = {https://www.jmlr.org/papers/v6/markatou05a.html},
  note = {Not in PubMed. Fields from the journal's page, confirmed against OpenAlex (which adds an issue "39" the journal's page does not give). Full text read on jmlr.org; the abstract and section 5 read closely, the derivations not checked. 5 December 2026.}
}
@article{vovk2020combining,
  author = {Vovk, Vladimir and Wang, Ruodu},
  title = {Combining p-values via averaging},
  journal = {Biometrika}, year = {2020}, volume = {107}, number = {4}, pages = {791--808},
  doi = {10.1093/biomet/asaa027},
  note = {Crossref and OpenAlex agree. Full text read in the authors' arXiv copy 1212.4966v5 of 8 October 2019, not the typeset article; the abstract and section 1 read closely. 5 December 2026.}
}
@article{meinshausen2009pvalues,
  author = {Meinshausen, Nicolai and Meier, Lukas and B{\"u}hlmann, Peter},
  title = {p-Values for High-Dimensional Regression},
  journal = {Journal of the American Statistical Association}, year = {2009}, volume = {104}, number = {488}, pages = {1671--1681},
  doi = {10.1198/jasa.2009.tm08647},
  note = {Crossref and OpenAlex agree. Full text read in the authors' arXiv copy 0811.2177v3 of 12 June 2009, not the typeset article; the abstract and section 2 read closely. 5 December 2026.}
}
@article{gasparin2025exchangeable,
  author = {Gasparin, Matteo and Wang, Ruodu and Ramdas, Aaditya},
  title = {Combining exchangeable P-values},
  journal = {Proceedings of the National Academy of Sciences of the United States of America}, year = {2025}, volume = {122}, number = {11}, pages = {e2410849122},
  doi = {10.1073/pnas.2410849122}, pmid = {40085658}, pmcid = {PMC11929381},
  note = {PubMed and Europe PMC agree. Full text read in the authors' arXiv copy 2404.03484v5 of 20 March 2025, not the typeset article; the abstract and section 1 read closely. 5 December 2026.}
}
@article{diciccio2020exact,
  author = {DiCiccio, Cyrus J. and DiCiccio, Thomas J. and Romano, Joseph P.},
  title = {Exact tests via multiple data splitting},
  journal = {Statistics \& Probability Letters}, year = {2020}, volume = {166}, pages = {108865},
  doi = {10.1016/j.spl.2020.108865},
  note = {Crossref and OpenAlex agree. Abstract only, read on RePEc (ideas.repec.org), 5 December 2026.}
}
@article{ojala2010permutation,
  author = {Ojala, Markus and Garriga, Gemma C.},
  title = {Permutation Tests for Studying Classifier Performance},
  journal = {Journal of Machine Learning Research}, year = {2010}, volume = {11}, pages = {1833--1863},
  url = {https://www.jmlr.org/papers/v11/ojala10a.html},
  note = {Not in PubMed; no DOI. Fields from the journal's page, confirmed against OpenAlex. Full text read on jmlr.org, sections 1 to 3 closely. 5 December 2026.}
}
@inproceedings{yeh2000accurate,
  author = {Yeh, Alexander},
  title = {More accurate tests for the statistical significance of result differences},
  booktitle = {COLING 2000 Volume 2: The 18th International Conference on Computational Linguistics}, year = {2000}, pages = {947},
  doi = {10.3115/992730.992783},
  note = {Not in PubMed. Crossref and OpenAlex agree on author, title, year, volume 2 and first page 947; neither they nor the ACL Anthology page give the last page. Booktitle as the ACL Anthology gives it. A conference paper, peer reviewed. Full text read on aclanthology.org (C00-2137), 5 December 2026.}
}
@article{parker2007stratification,
  author = {Parker, Brian J. and G{\"u}nter, Simon and Bedo, Justin},
  title = {Stratification bias in low signal microarray studies},
  journal = {BMC Bioinformatics}, year = {2007}, volume = {8}, pages = {326},
  doi = {10.1186/1471-2105-8-326}, pmid = {17764577}, pmcid = {PMC2211509},
  note = {PubMed and Europe PMC agree. Full text read in Europe PMC's XML (the article states a Creative Commons Attribution licence, version 2.0), 5 December 2026.}
}
@article{forman2010apples,
  author = {Forman, George and Scholz, Martin},
  title = {Apples-to-apples in cross-validation studies: pitfalls in classifier performance measurement},
  journal = {ACM SIGKDD Explorations Newsletter}, year = {2010}, volume = {12}, number = {1}, pages = {49--57},
  doi = {10.1145/1882471.1882479},
  note = {Not in PubMed. Crossref and OpenAlex agree (Crossref's title stops at "studies"). The paper refers to "the anonymous reviewers of this paper", so it was reviewed. Full text read on kdd.org, 5 December 2026.}
}
@inproceedings{airola2010auc,
  author = {Airola, Antti and Pahikkala, Tapio and Waegeman, Willem and De Baets, Bernard and Salakoski, Tapio},
  title = {A comparison of AUC estimators in small-sample studies},
  booktitle = {Proceedings of the third International Workshop on Machine Learning in Systems Biology}, series = {Proceedings of Machine Learning Research}, volume = {8}, year = {2009}, pages = {3--13},
  url = {https://proceedings.mlr.press/v8/airola10a.html},
  note = {Not in PubMed or Crossref. Fields from the proceedings' page (PMLR 8:3-13, 2009), confirmed against OpenAlex. A workshop paper; the pages read do not say how papers were reviewed, so its review status is undetermined and it is never cited alone: every use in the record of 5 December 2026 stands beside Parker et al. 2007 or Forman and Scholz 2010. Full text read on proceedings.mlr.press, 5 December 2026.}
}
@article{saito2015precisionrecall,
  author = {Saito, Takaya and Rehmsmeier, Marc},
  title = {The precision-recall plot is more informative than the ROC plot when evaluating binary classifiers on imbalanced datasets},
  journal = {PLoS One}, year = {2015}, volume = {10}, number = {3}, pages = {e0118432},
  doi = {10.1371/journal.pone.0118432}, pmid = {25738806}, pmcid = {PMC4349800},
  note = {PubMed and Europe PMC agree. Full text read in Europe PMC's XML; the section on the precision-recall baseline read closely. 5 December 2026.}
}
@article{varoquaux2018cvfailure,
  author = {Varoquaux, Ga{\"e}l},
  title = {Cross-validation failure: Small sample sizes lead to large error bars},
  journal = {NeuroImage}, year = {2018}, volume = {180}, number = {Pt A}, pages = {68--77},
  doi = {10.1016/j.neuroimage.2017.06.061}, pmid = {28655633},
  note = {PubMed and Europe PMC agree. A "Comments and Controversies" article. Full text read in the author's arXiv copy 1706.07581v1 of 23 June 2017, not the typeset article. 5 December 2026.}
}
@inproceedings{dwork2015holdoutreuse,
  author = {Dwork, Cynthia and Feldman, Vitaly and Hardt, Moritz and Pitassi, Toniann and Reingold, Omer and Roth, Aaron},
  title = {Generalization in Adaptive Data Analysis and Holdout Reuse},
  booktitle = {Advances in Neural Information Processing Systems 28}, year = {2015},
  url = {https://papers.nips.cc/paper_files/paper/2015/hash/bad5f33780c42f2588878a9d07405083-Abstract.html},
  note = {Not in PubMed or Crossref. Volume and year from the proceedings' page, confirmed against OpenAlex; neither gives pages. Peer-reviewed conference paper. Full text read in the authors' full version, arXiv 1506.02629v2 of 25 September 2015, which is longer than the proceedings text; section 1 read closely. 5 December 2026.}
}
@article{dwork2015reusable,
  author = {Dwork, Cynthia and Feldman, Vitaly and Hardt, Moritz and Pitassi, Toniann and Reingold, Omer and Roth, Aaron},
  title = {The reusable holdout: Preserving validity in adaptive data analysis},
  journal = {Science}, year = {2015}, volume = {349}, number = {6248}, pages = {636--638},
  doi = {10.1126/science.aaa9375}, pmid = {26250683},
  note = {PubMed and Europe PMC agree. Abstract only.}
}
@inproceedings{blum2015ladder,
  author = {Blum, Avrim and Hardt, Moritz},
  title = {The Ladder: A Reliable Leaderboard for Machine Learning Competitions},
  booktitle = {Proceedings of the 32nd International Conference on Machine Learning}, series = {Proceedings of Machine Learning Research}, volume = {37}, year = {2015}, pages = {1006--1014},
  url = {https://proceedings.mlr.press/v37/blum15.html},
  note = {Not in PubMed or Crossref. Fields from the proceedings' page, confirmed against OpenAlex for authors, title, venue and year (OpenAlex gives no pages). Peer-reviewed conference paper. Full text read on proceedings.mlr.press; the introduction read closely. 5 December 2026.}
}
@inproceedings{recht2019imagenet,
  author = {Recht, Benjamin and Roelofs, Rebecca and Schmidt, Ludwig and Shankar, Vaishaal},
  title = {Do ImageNet Classifiers Generalize to ImageNet?},
  booktitle = {Proceedings of the 36th International Conference on Machine Learning}, series = {Proceedings of Machine Learning Research}, volume = {97}, year = {2019}, pages = {5389--5400},
  url = {https://proceedings.mlr.press/v97/recht19a.html},
  note = {Not in PubMed or Crossref. Fields from the proceedings' page, confirmed against OpenAlex. Peer-reviewed conference paper. Full text read on proceedings.mlr.press, 5 December 2026. Before adding: check that docs/references.bib does not already hold this paper under another key.}
}
@inproceedings{roelofs2019metaanalysis,
  author = {Roelofs, Rebecca and Fridovich-Keil, Sara and Miller, John and Shankar, Vaishaal and Hardt, Moritz and Recht, Benjamin and Schmidt, Ludwig},
  title = {A Meta-Analysis of Overfitting in Machine Learning},
  booktitle = {Advances in Neural Information Processing Systems 32}, year = {2019}, pages = {9175--9185},
  url = {https://papers.nips.cc/paper_files/paper/2019/hash/ee39e503b6bedf0c98c388b7e8589aca-Abstract.html},
  note = {Not in PubMed or Crossref. Volume and year from the proceedings' page; authors in the order of the PDF's title block (OpenAlex lists the same seven in another order); pages from OpenAlex alone. Peer-reviewed conference paper. Full text read on papers.nips.cc, 5 December 2026.}
}
@article{moscovich2022unsupervised,
  author = {Moscovich, Amit and Rosset, Saharon},
  title = {On the Cross-Validation Bias due to Unsupervised Preprocessing},
  journal = {Journal of the Royal Statistical Society Series B: Statistical Methodology}, year = {2022}, volume = {84}, number = {4}, pages = {1474--1502},
  doi = {10.1111/rssb.12537},
  note = {Crossref and OpenAlex agree. Full text read in the authors' arXiv copy 1901.08974v4 of 27 May 2021, not the typeset article; the Summary and section 1 read closely. 5 December 2026.}
}
@article{kriegeskorte2009circular,
  author = {Kriegeskorte, Nikolaus and Simmons, W. Kyle and Bellgowan, Patrick S. F. and Baker, Chris I.},
  title = {Circular analysis in systems neuroscience: the dangers of double dipping},
  journal = {Nature Neuroscience}, year = {2009}, volume = {12}, number = {5}, pages = {535--540},
  doi = {10.1038/nn.2303}, pmid = {19396166}, pmcid = {PMC2841687},
  note = {PubMed and Europe PMC agree. Full text (the manuscript in PMC, without the supplementary information) read through the PubMed connector's full-text tool, 5 December 2026.}
}
@article{hosseini2020tried,
  author = {Hosseini, Mahan and Powell, Michael and Collins, John and Callahan-Flintoft, Chloe and Jones, William and Bowman, Howard and Wyble, Brad},
  title = {I tried a bunch of things: The dangers of unexpected overfitting in classification of brain data},
  journal = {Neuroscience and Biobehavioral Reviews}, year = {2020}, volume = {119}, pages = {456--467},
  doi = {10.1016/j.neubiorev.2020.09.036}, pmid = {33035522},
  note = {PubMed and Europe PMC agree. Abstract only (not in PMC).}
}
@article{austin2009balance,
  author = {Austin, Peter C.},
  title = {Balance diagnostics for comparing the distribution of baseline covariates between treatment groups in propensity-score matched samples},
  journal = {Statistics in Medicine}, year = {2009}, volume = {28}, number = {25}, pages = {3083--3107},
  doi = {10.1002/sim.3697}, pmid = {19757444}, pmcid = {PMC3472075},
  note = {PubMed and Europe PMC agree. Full text read in Europe PMC's XML; sections 3.2 and 5.2 read closely. 5 December 2026.}
}
@article{imai2008misunderstandings,
  author = {Imai, Kosuke and King, Gary and Stuart, Elizabeth A.},
  title = {Misunderstandings between experimentalists and observationalists about causal inference},
  journal = {Journal of the Royal Statistical Society Series A: Statistics in Society}, year = {2008}, volume = {171}, number = {2}, pages = {481--502},
  doi = {10.1111/j.1467-985X.2007.00527.x},
  note = {Crossref gives these fields. OpenAlex's record for this DOI is merged with a book-chapter reprint (it shows doi 10.12987/9780300199307-010 and pages 196-227 beside volume 171, issue 2), so OpenAlex confirms authors, title, volume and issue only; the pages also stand on the typeset article's own header ("171, Part 2, pp. 481-502"). Full text read in the typeset article on the second author's site (gking.harvard.edu); section 7 read closely. 5 December 2026.}
}
```

## 8. What could not be read, and why

- **Nadeau and Bengio 2003, Machine Learning 52(3):239-281.** `link.springer.com` disallows both the article page and
  the PDF address by its robots file (5 December 2026). Respected. Second source used: the NIPS 12 paper of the same
  title, full text. The journal article has the full simulation study and the proofs; the conference paper cites
  them as "(Nadeau and Bengio, 1999)". The owner can open https://doi.org/10.1023/A:1024068626366.
- **Kaufman, Rosset, Perlich and Stitelman 2012, ACM TKDD 6(4), "Leakage in data mining".** `dl.acm.org` answered
  403. The only other copy found is on a third party's course site, which was not read (a refused page is not read
  through a mirror). Its subject bears on 2.4; second source used: `kapoor2023leakage`, whose taxonomy was read.
  Address for the owner: https://doi.org/10.1145/2382577.2382579.
- **Chen and Yang 2021, Stats 4(4), on the one-standard-error rule.** `www.mdpi.com` answered 403. Not read; no
  second source on that rule was read, and section 4 says so.
- **Arlot and Celisse 2010, Statistics Surveys 4:40-79.** The arXiv copy's text layer drops letters, and Project
  Euclid's PDF address returned a small HTML shell. Not quoted. It is a survey; the primary sources it points to
  on variance (Nadeau and Bengio, Bengio and Grandvalet, Markatou et al.) were read.
- **Europe PMC's REST service answered HTTP 500** for PMC4533123, PMC2841687 and PMC3019319 during the pass
  (transient, not a refusal). LeDell et al. and Kriegeskorte et al. were read through the PubMed connector instead;
  Walker and Nowacki 2011 was not needed and is cited for no claim. The HP Labs address for Forman and Scholz's
  report reset the connection; the publisher's own copy was read.
- **Abstract only:** Alpaydin 1999, DiCiccio et al. 2020, Hosseini et al. 2020, Dwork et al. 2015 (Science). Each is
  marked where used. Nothing in 1.1, 2.1, 3.1 or 4.1 rests on an abstract alone: DiCiccio's power statement stands
  beside Gasparin et al.'s "price to pay in terms of statistical power", and Hosseini's beside Dwork et al. (NeurIPS)
  and Kriegeskorte et al.
- **Authors' copies instead of the typeset article:** Dietterich 1998, Bates et al. 2024, Vovk and Wang 2020,
  Meinshausen et al. 2009, Gasparin et al. 2025, Varoquaux 2018, Moscovich and Rosset 2022, Bouckaert and Frank
  2004, Dwork et al. 2015 (NeurIPS), Bayle et al. 2020. Quotations are from those copies and should be rechecked
  against the typeset articles before any enters a living document. Several PDFs were read through a text layer
  (two-column order, lost ligatures, a scanned NIPS paper), so a quotation's punctuation and symbols may differ from
  the page. No quotation check independent of this pass has been run.
- **Review status.** Every source cited for a claim is a journal article or a conference paper with programme
  review, except Airola et al. 2010 (a workshop paper, status undetermined, never cited alone). The CIRANO report (a
  working paper) is cited for nothing. No preprint is cited as a preprint: each arXiv copy read is the authors' copy
  of a published article or proceedings paper, confirmed on PubMed, Crossref or the proceedings.
- **Text addressed to an AI assistant:** none met in any page read. The PubMed connector's results carry a notice
  asking that PubMed be named and DOIs linked; PubMed is named and the DOIs are in section 7.
- **Nothing of the owner's** went into any request. Searches used paper titles and authors only.
