Done on Opus 5.5 under the owner's waiver of 7 December 2026 ("finish the G3 check yourself"), not on Fable; whether a Fable recheck follows is the owner's to say.

# Adversarial reading of the three Opus checks of G3 (7 December 2026)

This is a scratch report, not a repository document. It reads three checks of
`G3_precedent_and_sufficiency.md`:

- `G3_check_opus_precedent.md` (precedent);
- `G3_check_opus_counts.md` (counts);
- `G3_check_opus_conclusions.md` (conclusions).

Each check continues the Fable check that the usage limit stopped at step 7
(`G3_precedent_and_sufficiency.verify.progress.md`). The progress log is `G3_check_opus_critic.progress.md`, and my
scripts and outputs are in `critic_G3/`. The repository was read only, at worktree `land-1204`, HEAD `2d8cb701`.

At HEAD, the harness files `guideline_distinctions.py`, `trial_item_effects.py` and `treatment_differentiation.py` are
byte-identical to those at `8834e2c1`. So the checks ran on the current harness. Nothing here was measured on any graph
or model. The words "compound", "medication" and "treatment" are used throughout.

According to PubMed, the records re-read through the connector for this check are:

- Papakostas et al. 2008 ([10.4088/jcp.v69n0812](https://doi.org/10.4088/jcp.v69n0812));
- Henkel et al. 2006 ([10.1016/j.psychres.2005.07.012](https://doi.org/10.1016/j.psychres.2005.07.012));
- Quitkin et al. 1990 ([10.1001/archpsyc.1990.01810220051006](https://doi.org/10.1001/archpsyc.1990.01810220051006));
- Krause et al. 2018 ([10.1007/s00406-018-0869-3](https://doi.org/10.1007/s00406-018-0869-3));
- McCutcheon et al. 2023, full text through PMC10914668 ([10.1016/j.biopsych.2023.04.004](https://doi.org/10.1016/j.biopsych.2023.04.004));
- Drysdale et al. 2017 ([10.1038/nm.4246](https://doi.org/10.1038/nm.4246));
- Wu et al. 2020 ([10.1038/s41587-019-0397-3](https://doi.org/10.1038/s41587-019-0397-3)).

Each connector result carried a notice addressed to the assistant, asking for attribution. It is reported here. The
attribution given above is the practice this project already follows, and nothing else in the notice was acted on.

## 1. What I re-ran and re-read

| Check | Result | File |
|---|---|---|
| Test 2 contrasts under `missing` and `below_every_listed`. Own code, calling the harness's `coded_preferences` and `guideline_contrasts` | Reproduces 2 / 102 contrasts, 1 tie, 9 conflicting contrasts over 4 keys, and 90 informative contrasts over 7 pairs (graph rank 6) once the 2 ng97 artefacts are set aside. Only 1 informative contrast has no cell filled from silence. **Two findings are new**: the one informative contrast under the default is olanzapine against quetiapine, not the one the counts check names; and the 90 contrasts have linear rank 27 | `critic_G3/independent_test2.py`, `.out` |
| Test 3 statistic and null in `trial_item_effects.py` and `assignment_null` | The default statistic is the per-compound mean of the Spearman correlation. The null permutes the arm compounds, exactly when k! is at most 50,000. **`min_items` = 3.** An arm is "one compound of the readout" | code read |
| One-sided 5% critical Spearman values, by simulation | 0.366 at n = 21, 0.316 at n = 28, 0.306 at n = 30 | `critic_G3/spearman_crit.py`, `.out` |
| 9.162, 9.131 and 9.165 at HEAD; the test 1 reading (`c7324f51`) | Every quotation the conclusions check rests on is present. The owner has ruled the module-free reading in as a control | `git show HEAD:docs/open_decisions.md` |
| `configs/centrally_acting_drugs.csv` at HEAD | Lithium has `already_admitted` False. The SSRIs and duloxetine have the verdict "no brain-expressed target". Escitalopram and eszopiclone are absent by name | opus_G3 copy, identical to HEAD |

## 2. Precedent check: each correction

| # | Correction | Verdict | Why |
|---|---|---|---|
| 1 | Section 1 point 1: "always" becomes "for a subtype defined within one population" | **Stands, narrowed** | Thase 1995 and Anderson 2000 compare subgroups across trials, so "always" is too strong. But three of the five works it lists (Henkel 2006, Krause 2018, Oliva 2024) compare compounds *within one enrolled presentation*. Krause, re-read, says "in patients with predominant negative symptoms amisulpride was superior to placebo". That is the same kind as the one meta-analysis G3 already set apart, not a subtype-by-treatment test |
| 2 | "at least five aggregate meta-analyses tested subtype-by-treatment differences" | **Falls as worded** | At most two (Thase, Anderson) set one presentation against another. Henkel, re-read, gives MAOI against TCA *within* atypical depression, 0.27 (0.16-0.42), and says "The available data are insufficient for a direct comparison between MAOIs and selective serotonin reuptake inhibitors". The McCutcheon half stands as a fact (section 2.1) |
| 3 | Section 2.3: McCutcheon 2023 is a mechanism-derived classification validated against aggregate data | **Stands, with limits the check understates** | Re-read: 27 compounds; leave-one-out partial least squares; 500 shuffles; "Only the receptor-defined clusters [...] produced a statistically significant prediction (p = .008)". The target is the "overall clinical profile", 16 scores of which 13 are adverse effects. See section 2.1 |
| 4 | "mostly null" is true of clinical subtypes between modern antidepressants; MAOI over TCA in atypical depression is replicated | **Stands, two parts overstated** | Quitkin 1990 confirmed as a replication (n = 90). But "no advantage over SSRIs (0.02)" overstates, since Henkel itself calls the data "insufficient for a direct comparison". Its panic-attack moderator did not replicate (Quitkin 1990: "a history of panic attacks did not appear to be a relevant predictor"). The biology-based moderators were not re-read here |
| 5 | Add the Papakostas 2008 pool to "size" | **Stands as a count, falls as an aggregate or moderator precedent** | Re-read: N = 2122, of whom 1275 had anxious depression; 65.4% against 59.4%, p = .03. These are pooled participant-level sponsor trials, so they support G3's point that subtype tests used participant-level data. The abstract reports a difference within the subgroup and "no statistically significant difference [...] among patients with moderate/low levels of anxiety", but no interaction test. "Moderator" is not shown |
| 6 | Drysdale replicated out of sample (n = 477); Wu 2020 generalised | **Stands, with a qualifier** | Drysdale's own abstract: "out-of-sample replication (n = 477)", for the diagnostic classifier. In Wu 2020 the signature "generalized to two depression samples, wherein it reflected general antidepressant medication responsivity". So outside EMBARC it was prognostic of response to antidepressants in general, not specific to a compound. Wu 2020 is EMBARC, which overlaps the model's data (9.131) |
| 7 | CATIE and Wu 2020 "found" | **Stands** (CATIE not re-read here) | |
| 8 | Option E: a null for differentiation is the more likely result | **Stands as inference** | It adds Jakubovski 2015 and Levine 2012 to Rush 2008, which G3 already had |
| 9 | Huhn 2019 reports 21 / 21 / 28 compounds by domain, not 32 | **Stands** (full-text quotes saved; not re-read) | "G3 misread Huhn from its abstract" is too strong. G3 wrote "whether all 32 compounds have an estimate in each domain [...] need[s] a reading of the full text before this is relied on". Its section 1 point 7 does state 32 flatly |
| 10 | Option D critical values 0.37 and 0.32; Huhn "cannot form test 3 rows (smallest one-sided p is 1/6)" | **Critical values stand; the 1/6 argument falls** | The harness does not test each row on its own. Three items meet `min_items` = 3, each row adds its Spearman correlation to a mean, and the null permutes compounds. So 21 to 28 three-domain rows would give a null over 21 to 28 compounds. Whether such rows fit test 3 as registered (one trial, one scale, items) is a separate question, and the check's conclusion may still stand on that ground alone. Its "mostly re-ranks overall efficacy" applies to option D's ranking within a domain. A shape reading within each compound (test 3's statistic) discards overall potency |
| 11 | Section 3.3: the registry lifts the effect rows by one to three, not six | **Stands in substance; its table does not** | The columns "4 of 6 (p 0.022)" and "power 0.03 to 0.34" use the fixed-point proxy. The counts check showed the proxy is not the harness's statistic, so the two checks contradict each other and neither says so |

### 2.1 McCutcheon 2023 as "the closest analogue of tests 2 and 3"

This is the precedent check's main positive claim, and the conclusions check takes it up ("a published analogue of the
narrower claim exists"). Three things limit it, all from the full text re-read here.

1. **Its known answer is a vector of effect sizes for each compound.** It is neither a guideline's distinction
   between presentations (test 2) nor a within-trial item profile (test 3). In shape it is the analogue of option D,
   not of tests 2 and 3.
2. **Most of what it predicts would be circular for this project.** The prediction is of the "overall clinical
   profile", 16 targets of which 13 are adverse effects (weight gain, parkinsonism, sedation and others). G3 noted
   that sedation and parkinsonism are adverse-effect constructs the project's model is trained on. A McCutcheon-style
   check here could use only the efficacy part (3 targets), which the paper does not test on its own. So "side effects
   carrying most of the signal" (precedent check) is **not shown** by the paper. What is shown is that 13 of the 16
   targets are side effects.
3. **What it validates is a grouping** (four Louvain clusters). The project derives relief per compound, not groups.
   Its authors limit the result: "its prediction of effects should not be taken as clear evidence of superiority".
   Its text gives typical/atypical p = .06, while its figure 5 legend calls that grouping significant.

So the line offered to the owner, that the data in hand "can carry a claim about compounds of the kind a published
study has made with the same kind of data", is **not shown**. A published study has validated a mechanism-derived
grouping of antipsychotics against an outcome made mostly of side effects. The project's equivalent would rest on
three efficacy domains, and the only public source for those is Huhn 2019, whose licence is unverified. Reference 6 of
McCutcheon, its clinical source, could not be resolved from the served body.

## 3. Counts check: each correction

| # | Correction | Verdict | Why |
|---|---|---|---|
| 1 | Test 2 under the proposed default: 1 known answer | **Stands; the contrast is misnamed** | Reproduced: 2 contrasts, 1 tie (AASM, narcolepsy against idiopathic hypersomnia). The informative one is NICE CG185 **olanzapine against quetiapine** (both tier 1 in mania; in bipolar depression quetiapine tier 1, olanzapine tier 2). It is not "olanzapine against olanzapine with fluoxetine", which NICE does not code in mania and so cannot enter under `missing` (`critic_G3/independent_test2.out`). The one known answer is a tier difference inside one guideline |
| 2 | Silence read as not preferred: "at most 6 independent presentation differences", effective n 4.0 / 6.7 / 9.1 | **Arithmetic stands; "at most 6" falls as a bound** | Reproduced: 90 informative contrasts, 7 pairs, graph rank 6. But as vectors over the relief table R[p, t], the 90 contrasts have **linear rank 27**. For one pair of presentations, each pair of treatments is a different quantity. Six is the ceiling only if every contrast within a pair of presentations stands or falls together (rho = 1 within the pair), which is the assumption, not a bound. G3's 9 / 17 / 25 and the check's 2.3 to 9.1 both rest on an unknown rho. The direction stands: almost every answer rests on silence (one informative contrast has no cell filled from silence) |
| 3 | 4 conflicting keys covering 9 contrasts | **Stands** (reproduced) | |
| 4 | 1,152 is a product; the harness reports 13 and 10 scorings | **Stands as a refinement** | G3 called 1,152 the space of scorings of one input, which is true. Not re-run |
| 5 | HDRS has 12 mapped items, not 13 | **Stands** (carried over from the stopped check; not re-derived) | |
| 6 | The harness permutes compounds (smallest p 1/120 at k = 5); the clean sweep is a property of the proxy | **Stands** (confirmed in the code) | G3 itself called the proxy order-of-magnitude in section 3.3 and section 6, so the error is in its section 1 point 5 summary. The power figures (0.15 to 0.99) come from a simulation over assumed similarity s and fidelity f. They show how the statistic behaves, not what the data hold |
| 7 | 13 rows = 11 single + 2 pooled; 7 in the list; 5 separated (6 with lamotrigine); 4 to 5 profiles | **Stands as a count; "scorable" not shown** | Two of the five separated rows are add-on increments (lumateperone added to an antidepressant; lithium added to quetiapine XR). The harness's input takes "one compound of the readout" against placebo, no treatment or one compound. An add-on row enters either with its background treated as zero drive, which assumes relief adds, or as R[added] − R[background], which is the wrong quantity. Duloxetine carries the verdict "no brain-expressed target". The counts check itself found that `compound_id` names a file with none of these compounds |
| 8 | Lithium added on separated (-2.69, p < 0.001) | **Stands** (re-read by the conclusions check; not by me) | |
| 9 | Lamotrigine's separation not established | **Stands** (as quoted; not re-read) | |
| missed-3 | Single-trial profiles barely reproduce (0.24 against 0.05) | **Stands as a caution; "mostly noise" not shown** | Reproduced byte-for-byte by the conclusions check. The comparison is 7 pairs against 38, untested, on values rounded to one decimal, at 60 hours and day 15 against 6 weeks. The reliability bounds (0.26 to 0.58) agree with SE 0.11 to 0.22 against an item SD of 0.12 to 0.14 (my arithmetic gives 0.23 to 0.62) |
| missed-4 | "The binding quantity is between-compound similarity"; at s near 0.8, power is about 0.25 | **A property of the simulation, not shown for the data** | The s near 0.8 is extrapolated from one pair (SSRIs against duloxetine, 0.94), the most alike pair possible: two monoamine reuptake inhibitors on one scale. Cazorla's "no subset of symptoms predominating" describes one trial's flat profile, not similarity between compounds |

## 4. Conclusions check: each correction

| # | Correction | Verdict | Why |
|---|---|---|---|
| 1 | Test 1 is not "confirmatory for the method"; it is the owner's narrow statement ("5.6 correct") | **Stands** | All quotations are confirmed at HEAD (commit `65da9464`, 16:07 UTC, after G3). The reading's section 0 2(b) was on `main` when G3 wrote, and G3's log never records reading it. G3 had hedged ("subject to that reading's own findings, which this pass did not re-examine") |
| 2 | The obstacle is the module-free control (1.56 and 1.55 against 1.93 and 1.84) | **Stands, with a qualifier** | The owner has ruled the module-free reading in as a control. The reading's own words should go with the numbers: "one untuned form computed by this pass, not a registered baseline" and "a limit of the test, not a defect of the method". The numbers are from planted worlds, seeds 0 to 9, read on 5 December 2026 |
| 3 | Option A: no confirmatory leg for the treatment claim, so "the worry is more than half right" | **Partly falls** | G3's option A already said "the claim about treatment is worded as consistency", and its section 4 called test 1 "Not evidence about the model or about patients". Test 1 never carried the treatment claim in G3. What changes is the method leg, which is now narrower and not confirmatory by G3's own definition, since its outputs have been seen. "More than half right" restates G3's position in stronger words; it is not a new finding |
| 4 | Option F conflicts with 9.131 | **Stands** | "Not claimed for now. Will need separate experiment with different lockbox draw" is confirmed. 9.165 removes the single draw and lists 9.131's separate draw among the things that name it |
| 5 | Test 2: 1, or "6 to 7" | **1 stands; "6 to 7" inherits the rho = 1 assumption** | Section 3, row 2 |
| 6 | Test 3 "13 rows" | **Stands** | The add-on caveat of section 3 row 7 applies |
| 7 | Huhn 21 / 21 / 28 | **Stands** | Carried over from the precedent check |
| 8 | Option C waits on the owner's answer on registry tables | **Stands** | G1 section 8 point 4: "Whether a registry results table falls under the no-peer-review rule for test 3 is a question for the owner." |
| 9 | HDRS has 12 mapped items | **Stands** | |
| (sec. 3) | NIH notice NOT-OD-25-081: "This changes how this project [...] would do the patient test" | **Not shown** | By the check's own account, it was read only through the fetch tool's rendering, and its title is about genomic data. It is a question for the signing official or the archive, not a finding |

## 5. What all three missed

1. **The format of the test 3 harness cannot represent an add-on contrast** except by assuming relief adds. Two of
   the five "scorable" rows with an effect are add-ons (lithium, lumateperone), and the registry's only real addition
   is one of them. With duloxetine's verdict also open, the firm count of single, separated, add-on-free rows that the
   readout can certainly score is **two** (asenapine, olanzapine). Those two come from the same trials and share one
   placebo arm.
2. **Huhn 2019 could be read under test 3's actual statistic.** The precedent check dismissed it with a per-row
   significance argument that the harness does not use. The counts check did not connect the two. Rows of three
   domains for 21 to 28 compounds, scored as a shape within each compound and permuted over compounds, would be the
   only public route to k above 10. Whether that fits test 3 as registered is the owner's to rule. The licence is
   unverified, and how many compounds fall in the compound list needs the appendix values.
3. **The two checks contradict each other on test 3's arithmetic.** The precedent check's section 4 table and its
   correction 11 use the fixed-point proxy that the counts check retires.
4. **The default test 2 answer was misnamed**, and the "at most 6" ceiling is an assumption (linear rank 27).
5. **McCutcheon's outcome would be circular for this project** (section 2.1), which weakens the precedent check's
   "stronger for the owner" paragraph and the conclusions check's item 8.
6. **Henkel's own statement that MAOI-SSRI data are insufficient**, and the absence of any interaction test in the
   Papakostas abstract. Both temper the reclassified positives.
7. **Not checked by any of the three, me included:** whether the readout keys compounds by name or by identifier
   (escitalopram and eszopiclone are absent by name; the guideline CSV keys lithium as `CID100011125`), and
   McCutcheon's reference 6. The six works read only through Consensus abstracts were not re-read either.
8. **The owner's rulings.** Each check names the rulings it touches (9.131, 9.162, 9.165, the uniform-method rule,
   the open question on registry tables). No ruling was found to be broken. On the owner's bound of 27 October 2026
   ("doesn't go too far for me to be able to understand"): the counts check's power grid over s and f, and the graph
   rank, are machinery whose conclusions rest on assumed parameters. If they reach the owner, that should be said
   with them.

## 6. Combined verdict on G3

**G3 holds with corrections. Its answer to the owner stands in direction and is somewhat weaker than G3 gave it.**

- **Patients.** A claim about patients needs participant-level data. On the published analyses of STAR\*D and CATIE,
  a direct test there should be planned around a probable null for differentiation.
- **Tests 2 and 3** are descriptive with the data in hand:
  - Test 2 holds **one** known answer under the proposed default, a NICE tier difference between olanzapine and
    quetiapine across the two bipolar poles. Under silence read as "not preferred" it holds more, but almost every
    answer then rests on that reading. How many are independent is not known: between 6 and 27, by assumption.
  - Test 3 holds two to five single-compound rows with an effect, depending on how add-ons and duloxetine are encoded,
    with about 4 distinguishable profiles at most. G1's verified census adds lithium, which is itself an add-on.
- **Test 1** is narrowed by the owner's ruling of 7 December 2026 and is not confirmatory. G3's grade of it was wrong,
  though hedged.
- **Option F** is not available as a reserve.
- **Option D (Huhn 2019)** is smaller than G3 said (21 / 21 / 28 compounds). Read under test 3's real statistic, it is
  less dead than the precedent check said.
- **Precedent.** G3's "always" and "one meta-analysis apart" are too strong. Corrected, they come to: two aggregate
  comparisons across subgroups (Thase, Anderson), several comparisons within one presentation, and one replicated
  clinical subtype (atypical depression, MAOI over TCA). The McCutcheon precedent is real but is for compound
  groupings judged mostly on side effects. It is **not shown** to license an efficacy claim about compounds from the
  data in hand.

On the owner's worry ("i'm just worried i don't have the data needed for the treatment differentiation case"): the data
in hand support a row-by-row descriptive report and no confirmatory claim of differentiation. The conclusions check
says the worry is "more than half right". That adds emphasis but no new finding, because G3 had already put the
treatment claim at consistency.

## 7. Limits

- Opus, not Fable, under the owner's waiver. Whether a Fable recheck follows is the owner's to say.
- I re-read seven PubMed records and re-ran one recount, one simulation and the code reading. Everything else is taken
  from the checks and marked as not re-read: CATIE, the biology-based moderators, Huhn's full text, lithium's
  abstract, lamotrigine, the HAM-D profiles and the power simulations.
- Nothing was measured on any graph or model, and the repository was not edited.

## Files

All under `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/treatment_data_1207/`:

- this report, `G3_check_opus_critic.md`, and its log, `G3_check_opus_critic.progress.md`;
- `critic_G3/independent_test2.py` with its output, `critic_G3/independent_test2.out`;
- `critic_G3/spearman_crit.py` with its output, `critic_G3/spearman_crit.out`.
