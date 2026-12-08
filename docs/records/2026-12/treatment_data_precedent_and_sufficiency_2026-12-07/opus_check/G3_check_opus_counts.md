Done on Opus 5.5 under the owner's waiver of 7 December 2026 ("finish the G3 check yourself"), not on Fable; whether a Fable recheck follows is the owner's to say.

# Check of G3 on its counts: what a known-answer check of this size can detect (7 December 2026)

A check of `G3_precedent_and_sufficiency.md`, section 3 and section 1 points 3 to 5, continuing the Fable check that
the usage limit stopped at its step 7 (`G3_precedent_and_sufficiency.verify.progress.md`, material in `verify_G3/`).
Progress log: `G3_check_opus_counts.progress.md` beside this file. Every number below names the script that produced
it; scripts and their output are in `work_G3_check/`. Repository read only, at worktree `land-1204` (its HEAD is now
`2d8cb701`; G3 read `f79c98c4`; the harness is the extract at `8834e2c1` in `verify_G3/harness`, the CSV is
`verify_G3/guideline.csv`, byte-identical to G3's `work_G3/guideline_rows.csv`).

No number here was measured on the project's graph or model. The test 3 power figures come from synthetic profiles;
"model fidelity" in them is a parameter, not a measurement.

Not in this check: step 7 of the stopped check (reading the works G3 missed: McCutcheon, Papakostas, CATIE moderators,
Wu 2020, Cipriani 2018). It lies outside this lens and was not done here.

## 1. Steps 2 to 4 of the stopped check: confirmed or corrected

`verify_G3/run_harness.py` and `verify_G3/list_contrasts.py` were rerun against the harness itself (outputs
`work_G3_check/run_harness.out`, `list_contrasts.out`).

| Stopped check's finding | Now |
|---|---|
| Step 2: 73 rows kept, 0 rejected; 17 guidelines, 20 presentations, 35 treatments, 18 distinct construct sets | **confirmed** |
| Step 2: interaction contrasts 2 / 102 / 95 / 101; within-presentation 41 / 176; per-guideline and pair counts; bipolar depression vs mania 30 + 22 + 14 = 66; NICE NG71 25; five other pairs 11 | **confirmed** |
| Step 2: for_against with `missing` gives 0 contrasts; `below_every_listed` gives 4 conflicting | **confirmed**, and made exact: the 4 are keys (p1, p2, ta, tb) drawn in opposite directions by different guidelines. They cover **9 contrasts**, all bipolar depression against mania and all involving lithium (CANMAT/ISBD, NICE CG185, VA/DoD BD), so a model agrees with exactly one side of each (`test2_effective_k.out`) |
| Step 2: "READINGS has 4 entries so 1,152 holds" | **confirmed as a product**, with a refinement: the harness's own `every_choice` runs the default plus one alternative at a time, **13 scorings** for test 2 and **10** for test 3 (192 in the full product for test 3) (`every_choice.out`). 1,152 is the space a forking analyst could search, not what the harness reports |
| Step 3: SSRI vs duloxetine Spearman 0.913, Pearson 0.944 over 17 items; 0.88 over 9 construct values | **confirmed** (`hamd_profiles.out`: 0.91 over 17, **0.94 over the 12 mapped items**, 0.88 over 9 construct means) |
| Step 3: HDRS maps 12 items (1, 3 to 11, 13, 14) on 9 values, not 13 | **confirmed** against the record's section 7: items 2, 12, 15, 16 and 17 are unmapped |
| Step 4(a): the CSV gives bipolar_depression the set {anhedonia, depressed_mood, elevated_mood_or_mania}, not unipolar depression's set | **confirmed** (`test2_effective_k.out` prints every set). Mania's one construct sits inside bipolar depression's set |
| Step 4(b): the only same-set pairs are generalised anxiety/PTSD and narcolepsy/idiopathic hypersomnia | not rechecked for every pair. The narcolepsy pair is the one tie among the contrasts |
| Step 4(c): under `below_every_listed`, silence-filled cells per contrast {0: 2, 1: 30, 2: 56, 3: 14} | **confirmed**. All 6 PTSD-vs-nightmares contrasts have two filled cells |
| Step 4(d): nice_ng97's 2 contrasts are the class `cholinesterase_inhibitor` against its own members; 4 of 102 share a compound | **confirmed**. The other two that share a compound (olanzapine vs olanzapine+fluoxetine, NICE CG185; antidepressant+antipsychotic vs SSRI, NG222) are genuine add-on contrasts and are kept as informative below |
| Step 4(e): the record's rows 12, 13 and 16 to 22 have no CSV rows or one side only | not re-derived. It means G3's "13 scorable, 7 two-source" counts a table the built harness does not score, which section 2 below takes into account |

## 2. Test 2: independent known answers under each reading of a guideline's silence

Script: `work_G3_check/test2_effective_k.py` (it calls the harness's own `coded_preferences` and
`guideline_contrasts`). Before counting, it sets aside three kinds of contrast that no model can be scored on:
**T**, the two presentations have the same construct set, so every model ties; **C**, the same key is drawn in both
directions by two guidelines, so every model agrees with exactly half; **A**, the ng97 class-against-member artefact.
The clusters are presentation pairs. The **graph rank** is the number of independent presentation differences: for
one treatment pair the interaction over (a, c) is the sum of those over (a, b) and (b, c), so NICE NG71's three pairs
over three presentations carry two. The effective n is that of the harness's mean, 1 / sum_ij a_i a_j corr_ij, with
corr = rho inside a cluster, 0 across, and a_i the aggregate weight of contrast i. The default `per_guideline` weight
is 1/G per guideline, split evenly over that guideline's contrasts.

| Reading of silence (coding `ordinal`) | Contrasts | Set aside (T / C / A) | Informative | Presentation pairs; graph rank | Effective n, per_guideline, rho = 1 / 0.5 / 0.3 | Effective n, per_contrast, rho = 1 / 0.5 / 0.3 |
|---|---|---|---|---|---|---|
| `missing` (the harness's proposed default) | 2 | 1 / 0 / 0 | **1** (NICE CG185: olanzapine against olanzapine with fluoxetine, bipolar depression against mania) | 1; 1 | **1 / 1 / 1** | 1 / 1 / 1 |
| `below_every_listed`, kept only where at most one cell is filled by silence (a middle reading, not a harness option) | 32 | 1 / 4 / 0 | 27, 26 of them bipolar depression against mania | 2; 2 | 1.6 / 2.8 / 4.0 | 1.1 / 2.1 / 3.3 |
| `below_every_listed` (silence counts as "not preferred") | 102 | 1 / 9 / 2 | **90** over 7 guidelines | 7; **6** | **4.0 / 6.7 / 9.1** | 2.3 / 4.5 / 7.3 |

The other codings give the same picture (`first_tier`: 82 informative, 4.0 / 6.5 / 8.7; `for_against`: 0 under
`missing`, 93 informative under `below_every_listed`, 4.0 / 6.7 / 9.1).

What this changes in G3:

- **Under the proposed default, test 2 has one known answer, not "between 4 and 9".** G3's section 1 point 3 says
  correctly that the default yields 2 contrasts, one of them a tie by construction, but its sentence on the effective
  number does not cover this reading.
- **Under silence-as-not-preferred, G3's 9 / 17 / 25 overstate.** G3 applied k / (1 + (m - 1) rho) with mean cluster
  size m = 102/9 = 11.3. The clusters are very unequal (66, 9, 9, 7, 6, 2, 1, 1, 1; Kish's weighted mean size,
  sum m^2 / N, is 45.2), and G3's count kept the tie, the artefact and the 9 self-cancelling contrasts. On the same
  102 with no contrast set aside, the unequal-cluster figures are 2.3 / 4.4 / 7.2 per contrast and 5.6 / 8.9 / 11.6
  per guideline. On the 90 informative contrasts they are those in the table. The ceiling at rho = 1 is not 9 but the
  graph rank, **6 independent presentation differences**: bipolar depression against mania; psychotic against
  unipolar depression; two among NG71's Parkinson's presentations; PTSD against PTSD nightmares; mood disorder against
  schizophrenia with suicide risk. Under the harness's equal-guideline weighting the effective number is 4.0, because
  three of the seven guidelines draw the same bipolar pair.
- **How much rests on silence.** With no cell filled by silence there is one informative contrast. The PTSD pair rests
  wholly on silence (every one of its 6 contrasts has two filled cells), and so do NG71's three Parkinson's pairs (none
  of their 25 contrasts has fewer than two filled cells; 14 have three). So beyond the bipolar pair, every independent answer under `below_every_listed` exists only because
  silence is read as "not preferred".
- **The bipolar pair itself is weaker than it looks.** Bipolar depression's construct set contains mania's construct,
  so the model can separate the two only through anhedonia and depressed mood. And 9 of its 66 contrasts (all
  involving lithium) cancel, because the guidelines disagree on lithium's place between the poles.

On G3's sign-test table (section 3.1, reproduced by `verify_G3/arith.py`, rerun in `work_G3_check/arith_rerun.out`), an
effective n of 1 can detect nothing. At 4, nothing reaches 0.05 (4 of 4 gives p = 0.0625). At 6, only 6 of 6 does
(p = 0.016). At 9, it needs 8 of 9. G3's reading that test 2 is descriptive, or supporting at best as a clean sweep,
stands, and on the default reading it is stronger: test 2 as input today is one known answer.

G3's "one sign per distinction" figures (13 scorable, 7 two-source; clusters 7 and 4) count the 5 December record's
table. Step 4(e) found that 9 of those rows have no CSV rows or only one side, so the built harness cannot score them.
They describe what a recoded input could hold, not the input.

## 3. Test 3 after G1's checked census

### 3.1 The candidate rows

Sources: the 5 December record (`verify_G3/item_record.md`, sections 2 to 8), G1 and its check (whole-scale trials 20,
not 21; NCT01138007 is a chosen five-item MADRS subset), and, to fill the "separated" column where neither said,
four PubMed abstracts read through the connector (`work_G3_check/pubmed_separation.md`). Compound list:
`configs/centrally_acting_drugs.csv` at `2d8cb701`, exact lower-case match on its `drug` column
(`work_G3_check/compound_list_names.out`).

| # | Row | One compound? | Scale, whole or partial | Source and tier | Separated from placebo on the scale total | In the compound list by name (its `verdict`) |
|---|---|---|---|---|---|---|
| 1 | SSRIs | **pooled class** (citalopram, paroxetine, sertraline; fluoxetine partly) | HDRS-17 whole; MADRS 7 items in a letter's text | Hieronymus 2016, table | yes (sum effect size 0.27) | members yes ("no brain-expressed target"); escitalopram absent |
| 2 | duloxetine | yes (13 trials pooled) | HDRS-17 whole | Lisinski 2020, table | yes (0.37) | yes ("no brain-expressed target") |
| 2b | duloxetine, registry | yes, 2 trials | HDRS-17 (NCT00406848); HAMD-24 (NCT00536471) | G1 | NCT00406848 missed its registered primary (G1 check) | as row 2; **not a new row** |
| 3 | lamotrigine | yes (5 GSK trials pooled), bipolar depression | HDRS-17 and MADRS-10 whole | Peters 2021, table | **not established**: "Lamotrigine is used to treat bipolar depression despite inconsistent evidence"; totals "may have impeded signal detection in the original trials" (PMID 34124858, [10.1002/brb3.2222](https://doi.org/10.1002/brb3.2222)) | yes ("admitted") |
| 4 | lumateperone, **add-on** | yes | MADRS-10 whole | Thase 2026, table | yes: "9 of the 10 MADRS items significantly improved" (PMID 42344568, [10.2147/NDT.S594893](https://doi.org/10.2147/NDT.S594893)) | yes ("target only, no measured Kp,uu,brain") |
| 5 | asenapine | yes | YMRS-11 whole | Cazorla 2013, table | yes | yes ("target only, ...") |
| 6 | olanzapine | yes; **same two trials and same placebo arm as row 5** | YMRS-11 whole | Cazorla 2013, table | yes. For both rows: "Each of the eleven individual YMRS item scores was significantly reduced compared with placebo"; "no subset of symptoms predominating" (PMID 23569381, [10.2147/NDT.S38390](https://doi.org/10.2147/NDT.S38390)) | yes ("admitted") |
| 7 | risperidone with paliperidone | **pooled** | PANSS-30 whole | Hieronymus 2021, table | yes | members yes ("admitted") |
| 8 | brexanolone | yes, 3 trials | HAM-D-17 whole | registry (G1) | yes, all three (G1 check) | **absent** |
| 9 | zuranolone | yes, 3 trials | HAM-D-17 whole | registry | 2 of 3; NCT03672175 did not (G1 check) | **absent** |
| 10 | bupropion SR | yes, 2 trials | HAM-D-17 whole; MADRS **partial** (5 chosen items) | registry | **no**, neither trial | yes ("admitted") |
| 11 | edivoxetine, **add-on** | yes, 5 trials | MADRS-10 whole; QIDS | registry | **no**, every trial | **absent** |
| 12 | eszopiclone, in generalised anxiety | yes | HAM-A-14 whole | registry | **no** | **absent** (zopiclone present) |
| 13 | lithium, **added to quetiapine XR** | yes | YMRS-11 whole | registry | **yes**: "a statistically significant treatment group difference of -2.69 (p < 0.001)" (Bourin et al. 2014, PMID 25505693, [10.1186/s40345-014-0014-9](https://doi.org/10.1186/s40345-014-0014-9)). G1's check had left this open | yes, `already_admitted` False ("target only, ...") |

According to PubMed, the four records are as cited. The lithium abstract gives 183 randomised to add-on placebo,
against the registry's 176 analysed. That fits a randomised-against-analysed difference and does not touch the
finding.

**Counts.** 13 rows: 11 single compounds and 2 pooled classes, which the harness does not score as one compound.
- Single and in the list by name: **7** (rows 2, 3, 4, 5, 6, 10, 13).
- Of those, from trials that separated: **5** (2, 4, 5, 6, 13), or **6** if lamotrigine's pooled analysis is counted.
- Single, from trials that separated, but absent from the list: brexanolone and zuranolone.
- From trials that did not separate: bupropion, edivoxetine and eszopiclone. These are nulls, not relief profiles.

Whether the readout can score a listed compound is not settled by a name match. The harness's `compound_id` column
names `configs/curated_drug_targets.csv`, which holds 11 perturbation ids, none of them a test 3 compound
(`work_G3_check/curated_targets_names.out`). Where the readout's compound ids live was not traced here.

### 3.2 How many distinguishable profiles

`work_G3_check/hamd_profiles.py` builds standardised item profiles (SD from SE x sqrt(n) where the registry posts an
SE, which is approximate) for eight registry HAM-D analyses. It sets them beside rows 1 and 2.

- **SSRIs and duloxetine are one profile**: 0.91 over 17 items, 0.94 over the 12 mapped items, 0.88 over the 9
  construct values. G3's reading holds, and on the scale the harness scores it is stronger.
- **Asenapine and olanzapine** come from the same two trials and one placebo arm, and their authors describe "no
  subset of symptoms predominating". Their values are not in the record, so their correlation was not computed. They
  are treated here as one profile, which is G3's own guess, now with the source's sentence behind it.
- **Lithium added to quetiapine XR** is on the same scale and in the same presentation as rows 5 and 6. Whether its
  increment profile differs from theirs cannot be told without Cazorla's values.
- **New, and not in G3: single-trial item profiles barely reproduce.** Over the 12 mapped items, brexanolone's three
  trials correlate -0.37, 0.62 and -0.20 with one another. Zuranolone's correlate 0.66, 0.42 and 0.08. Duloxetine's
  registry trial correlates 0.50 with Lisinski's pooled row. The mean over the 7 same-compound pairs is **0.24**,
  against **0.05** over the 38 pairs of different compounds. The arithmetic agrees. One item's standardised
  difference has SE about sqrt(1/n1 + 1/n2), which is 0.11 to 0.22 in these trials, while the pooled profiles' items
  spread with SD 0.12 to 0.14. That puts a single trial's profile reliability at **0.26 to 0.58**. So a profile from
  one registry trial is mostly sampling noise at the item level. Pooled participant-level analyses (rows 1 to 3, 5,
  6) are the reliable known answers. Caveats: one-decimal rounding turns many small differences into ties (zuranolone
  NCT03672175, bupropion); the 60-hour brexanolone and day-15 zuranolone time points are not the 6-week endpoints of
  rows 1 and 2; and for a trial with no effect the reliability is near zero, not the figure the formula gives.

So the rows that are single compounds, in the list, from trials that separated, hold **about 4, at most 5,
distinguishable profiles**: duloxetine (HDRS), lamotrigine (if counted), lumateperone (MADRS), the
asenapine/olanzapine pair (YMRS), and lithium (YMRS, perhaps part of the same pattern). G3 had "about 4, at most 5"
from 5 single rows. G1's census adds **one usable row, lithium**, and one possibly distinct profile.

### 3.3 The matching statistic's power at the resulting k

**G3's formula and table hold** (`work_G3_check/test3_power.out`):
- P(at least j fixed points of a random permutation of k) = sum_{i >= j} C(k, i) D(k - i) / k!.
- At k = 7: 92/5040 = 0.0183 for at least 4, and 407/5040 = 0.081 for at least 3. The limit for large k is 0.019.
- A simulation of 200,000 permutations agrees: 0.0181 at k = 7 and 0.0189 at k = 13.
- Every cell of G3's table reproduces. It skips k = 6, which the new count needs: 4 matches are required, p = 0.022,
  and power under G3's independent-hit approximation is 0.07, 0.34 and 0.74 at hit rates 0.3, 0.5 and 0.7.
- At k = 5 the requirement is 5 of 5 (p = 1/120 = 0.0083), as G3 says.

**But the fixed-point count is a proxy, and on this point G3's section 1 point 5 overstates.** The harness's
statistic is the mean Spearman of each analysis with its own compound. Its null permutes the *compounds* (k = number
of distinct single-compound arms), exactly when k! is at most 50,000 (`trial_item_effects.py`,
`assignment_null`). With 5 compounds the smallest p is 1/120, not 1/24, and a high mean correlation can reach 0.05
without every analysis's best match being its own. G3's "with 4, ... only if all 4 are matched exactly (p = 1/24)"
is a property of the proxy. It is also not the harness's k: k is the number of compounds (5 or 6), not the number of
distinguishable profiles (about 4). The near-duplicate profiles cost power, as the simulation shows, but they do not
cap the attainable p.

**Simulated power of the harness's statistic** (`work_G3_check/test3_power.py` and `test3_power_candidates.py`; 9
items; synthetic profiles). Assumptions:
- Each compound's true profile has similarity s to the others'.
- Each trial reports it with reliability r, taken from the arm sizes as in section 3.2.
- The model carries a share f of each true profile. f is the unknown the test is meant to measure.
- Asenapine and olanzapine have similarity 0.9 and share placebo noise (correlation 0.5).
- A null trial has r = 0.

| Candidate set | k | f = 0.5 at s = 0.2 / 0.5 / 0.8 | f = 0.25 at s = 0.2 / 0.5 / 0.8 | f = 1 at s = 0.8 |
|---|---|---|---|---|
| B: single, in the list, separated (duloxetine, lumateperone, asenapine, olanzapine, lithium) | 5 | 0.78 / 0.54 / 0.25 | 0.43 / 0.29 / 0.15 | 0.78 |
| B+: B with lamotrigine | 6 | 0.90 / 0.70 / 0.32 | 0.68 / 0.48 / 0.17 | 0.84 |
| A: single and in the list, any trial (B+ with bupropion, a null) | 7 | 0.85 / 0.60 / 0.25 | 0.57 / 0.30 / 0.16 | 0.76 |
| B+ with brexanolone and zuranolone, if they could be scored | 8 | 0.96 / 0.79 / 0.32 | 0.71 / 0.48 / 0.15 | 0.90 |
| all 11 single rows (three nulls included) | 11 | 0.90 / 0.65 / 0.22 | 0.61 / 0.35 / 0.14 | 0.77 |

In the generic grid (`test3_power.out`: one analysis per compound, all with reliability 0.35, s = 0.2, f = 0.5),
power is 0.34, 0.62, 0.73 and 0.89 at k = 4, 6, 8 and 11. At s = 0.9 it stays between 0.04 and 0.16 for every k up
to 20.

What this says, which G3's rule "about four correct identifications, so k must make four likely" does not:

1. **The binding quantity is how different the compounds' true item profiles are, not k.** The one reliable
   measurement in hand, SSRIs against duloxetine, puts two compounds at 0.94. Two others say much of an item profile
   is shared across compounds: Cazorla's "no subset of symptoms predominating", and Peters' finding that "items with
   higher scores at baseline tended to have larger and statistically significant treatment effects", which is item
   sensitivity and floors rather than pharmacology. If s is near 0.8 within a scale, test 3 has power of about 0.25
   to 0.3 at a moderate model fidelity, at any k reachable from public data.
2. **Adding the rows from failed trials lowers power** (B+ 0.90 against A 0.85; 8 rows 0.96 against 11 rows 0.90 at
   s = 0.2). They belong in a separate negative-control reading, as G1's check said, not in the pooled statistic.
3. **Single registry trials add little even when they separated**, because their profile reliability is 0.3 to 0.6
   (section 3.2). Brexanolone and zuranolone would help only if they could be scored at all, which their absence from
   the compound list puts in doubt.

**Independence caveats on the rows in hand.**
- *One trial:* asenapine and olanzapine share both trials and the placebo arm. With noise correlation 0.5 the two
  analyses are worth about 2 / (1 + 0.5) = 1.3. Set B+'s six rows have Kish weighted mean cluster size 8/6, which
  gives an effective 4.5 at full dependence within the pair and 5.1 at 0.5.
- *One class or presentation:* three of the six rows are antimanic treatments rated on the YMRS in mania, and two of
  those three share a background antipsychotic by design: lithium's contrast is its increment over quetiapine XR, and
  lumateperone's is an increment over an antidepressant. A permutation that hands an HDRS analysis an antimanic
  compound's profile is caught by class knowledge, as G3 says. Part of any positive result is class identity.
- *One sponsor:* in set B+ every row has its own sponsor except the Merck pair (Cazorla). In the wider set, Sage
  (brexanolone, zuranolone: one class, the same MMRM and one-decimal rounding), Lilly (duloxetine, edivoxetine) and
  GSK (bupropion, lamotrigine, paroxetine inside the SSRI pool) each share a method. Under CLAUDE.md's uniform-method
  rule, profile differences between rows that differ in method (effect size against LS-mean difference; pooled 6-week
  against 60-hour or day-15 single-trial; monotherapy against add-on) are method-dependent and are not read as
  pharmacology.
- *Design effect:* where rows cluster with mean weighted size m and within-cluster correlation rho, the effective
  number is k / (1 + (m - 1) rho), as G3 writes. It should be applied with Kish's weighted m (sum m^2 / sum m), not the
  plain mean, whenever clusters are unequal (section 2).

## 4. G3's section 1, points 3 to 5, line by line

| G3 says | Check |
|---|---|
| 3. Under the defaults the 73 rows yield 2 contrasts, not 22, one between identical construct sets | **holds** (harness run) |
| 3. With the alternative reading, 102 contrasts, 66 of them mania against bipolar depression across three guidelines, over 9 presentation pairs | **holds** |
| 3. "The effective number of independent known answers in test 2 is between 4 and 9" | **corrected**: **1** under the proposed default. Under silence-as-not-preferred: 90 informative contrasts over 7 pairs, at most **6** independent presentation differences, effective 4.0 to 9.1 under the harness's per-guideline mean (2.3 to 7.3 per contrast) for rho 1 to 0.3. The upper end of 9 is reached only at rho = 0.3 and only under the per-guideline mean |
| 4. Sign test: 5 needed at k = 5; 7 of 7; 9 of 10; 10 of 13; 16 of 22; 80% power at 0.8 needs k = 18, at 0.7 k = 37 | **holds** (`arith_rerun.out`). Power is not monotone in k: at a true rate of 0.9, k = 9 and 10 give 0.77 and 0.74, so "smallest k" means the first crossing |
| 5. 2 of the 7 rows are pooled; SSRI and duloxetine Spearman 0.91 over the 17 items | **holds**; over the 12 mapped items 0.94 |
| 5. "about 4 distinguishable profiles; with 4, a label-permutation test reaches 0.05 only if all 4 are matched exactly (p = 1/24)" | **corrected**: the harness permutes the 5 single compounds (smallest p 1/120). The clean-sweep requirement belongs to the fixed-point proxy. The harness's mean-correlation statistic can reach 0.05 without one, with power from about 0.15 to 0.99 depending on how different the true profiles are and how much of them the model carries (section 3.3) |
| 5. "With 13 rows it would need at least 4 exact matches; attainable only if the rows are single compounds with profiles that differ" | **superseded by G1's census**: the 13 tabulated rows hold 11 single compounds, 7 in the list by name, 5 or 6 from trials that separated, about 4 to 5 distinguishable profiles. The 13 do not give k = 13 |
| (section 3.3) "HDRS-17, 13 mapped items on 9 constructs" | **corrected**: 12 mapped items on 9 constructs |
| (section 3.2) effective k of 102 contrasts "9 at rho = 1, 17 at rho = 0.5 and 25 at rho = 0.3" | **corrected**: equal-cluster formula on unequal clusters. 2.3 / 4.4 / 7.2 per contrast, 5.6 / 8.9 / 11.6 per guideline on all 102, and lower on the 90 informative (section 2) |
| (section 3.1) 1,152 scorings | holds as the product. The harness reports 13 (test 2) and 10 (test 3) |

## 5. Verdict, on this lens

**G3 holds with corrections.** Its arithmetic is right where it is arithmetic: the sign-test table, the
fixed-point formula and table, the 2 / 102 contrast counts, and the 0.91 correlation. Its reading that tests 2 and 3
are descriptive at their present size stands, and for test 2 it is understated. The corrections are to the effective
number of known answers (test 2 under the default, and the unequal-cluster design effect), to what the harness's
test 3 statistic can reach at small k, and to one item count. G1's census does not change the test 3 answer in kind:
it adds one usable row.

## 6. Corrections, old -> new, with the evidence

1. Test 2 effective known answers, proposed default (`missing`): "between 4 and 9" -> **1** (2 contrasts, 1 a tie by
   construction; `test2_effective_k.out`).
2. Test 2, silence as not preferred: effective k "9 at rho = 1, 17 at rho = 0.5, 25 at rho = 0.3" -> **at most 6
   independent presentation differences; effective 4.0 / 6.7 / 9.1 (per guideline) or 2.3 / 4.5 / 7.3 (per contrast)**
   on the 90 informative contrasts. Unequal clusters (Kish size 45.2, not 11.3); 1 tie, 2 artefacts and 9
   self-cancelling contrasts set aside (`test2_effective_k.out`).
3. Test 2 "4 conflicting contrasts" -> **4 conflicting keys covering 9 contrasts**, all bipolar depression against
   mania, all with lithium (`test2_effective_k.out`).
4. Scorings: "1,152 scorings of one input" -> 1,152 is the product. **The harness's own sensitivity run is 13 scorings
   for test 2 and 10 for test 3** (`every_choice.out`).
5. HDRS mapping: "13 mapped items on 9 constructs" -> **12 items on 9** (record section 7; stopped check step 3).
6. Test 3 small k: "with 4, ... reaches 0.05 only if all 4 are matched exactly (p = 1/24)" -> the harness permutes
   **compounds (5 or 6), smallest p 1/120 or 1/720**. The clean sweep is a property of the count proxy. The real
   statistic's power is 0.25 to 0.99 for k = 5 or 6, depending on profile similarity and model fidelity
   (`test3_power_candidates.out`).
7. Test 3 row count: "13 rows" (with G1's figures) -> **13 rows = 11 single + 2 pooled; 7 single in the list by name;
   5 single, in the list and from trials that separated (6 with lamotrigine); about 4 to 5 distinguishable profiles**
   (section 3.1).
8. Lithium add-on (NCT00931723), left open by G1's check ("no analysis posted ... the publication was not read") ->
   **separated**: -2.69, p < 0.001 (Bourin et al. 2014, PMID 25505693).
9. Lamotrigine row: listed by G3 among the 5 single compounds with no word on separation -> **separation not
   established** ("inconsistent evidence"; Peters et al. 2021, PMID 34124858).
10. The stopped check's step 2 phrase "below_every_listed yields 4 conflicting contrasts" -> as in 3.

## 7. What G3 missed, on this lens

- **The proposed default leaves test 2 with one known answer.** So the ruling on silence decides between 1 and about
  4 to 6, not "between 2 and 102 contrasts". Every independent answer beyond the bipolar pair exists only under
  silence-as-not-preferred (PTSD and NG71 entirely).
- **Self-cancelling contrasts.** Nine bipolar contrasts involving lithium are drawn in opposite directions by
  different guidelines, so they score one half whatever the model does.
- **Single-trial item profiles barely reproduce** (same-compound replicate correlation 0.24, against 0.05 for
  different compounds; reliability 0.26 to 0.58 per registry trial). This bounds what any registry row can add as a
  profile known answer, and it is why the pooled participant-level analyses matter more than the count of rows.
- **Power of the harness's actual statistic** is governed by between-compound profile similarity. The only reliable
  pair measured (SSRIs, duloxetine) is at 0.94, and two sources describe broad, non-specific item improvement.
- **Rows from failed trials lower the power** of the pooled statistic and belong in a separate null reading.
- **The harness's `compound_id` column names a file with 11 compounds, none of them test 3's**, so which rows the
  readout can score is open beyond a name match.
- **G1's census in G3's count.** G3 counted G1's rows without G1's corrections; here they are folded in (section 3.1).

## 8. How G3's answer to the owner changes

The answer stands, more firmly:
- tests 2 and 3 can be reported now as descriptive known-answer checks;
- neither carries a confirmatory claim at its present size;
- the claim about patients needs participant-level data.

Three things are sharper:

- **Test 2:** under the harness's proposed default the input holds **one** known answer (bipolar depression against
  mania, as one NICE contrast). Reading silence as "not preferred" raises it to at most **six** independent presentation
  differences, effectively about 4 under the harness's per-guideline weighting, and all but one rest on that reading.
  So the ruling on silence and the recoding of rows (G3's option B) are preconditions for test 2 saying anything,
  not refinements.
- **Test 3 after G1:** the public tables give **5 or 6 scorable single compounds** (duloxetine, lumateperone added
  on, asenapine, olanzapine, lithium added on; lamotrigine if its pooled analysis is accepted), with about 4 to 5
  distinguishable profiles. The registry's real contribution is **lithium**. Brexanolone and zuranolone are outside the
  compound list, and bupropion, edivoxetine and eszopiclone come from trials with no effect.
- **Whether test 3 can detect anything** depends less on finding more rows than on whether compounds' true item
  profiles differ. The only reliable measurement says two classes of antidepressant are nearly the same (0.94). If
  that holds generally (similarity near 0.8), test 3 has power of about 0.25 to 0.3 at a moderate model fidelity,
  whatever k public data reach. If profiles are as different as similarity 0.2, the 5 or 6 rows in hand give 0.8 to
  0.9. The data in hand cannot tell which. The rows that would tell are pooled participant-level item tables for
  compounds of different classes on one scale, which is G2's route, not G1's.

For the owner's worry ("i'm just worried i don't have the data needed for the treatment differentiation case"): on
the counts, the worry is justified for tests 2 and 3 as confirmation, and not for reporting them descriptively. Test 2
needs a ruling and recoding before it holds more than one answer.

## Files

All under `/tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/treatment_data_1207/`:
- `G3_check_opus_counts.md` (this report) and `G3_check_opus_counts.progress.md` (log)
- `work_G3_check/`:
  - test 2 counts: `run_harness.out`, `list_contrasts.out` (reruns of the stopped check's scripts), `test2_effective_k.py` with `.out`
  - test 3 profiles and power: `hamd_profiles.py` with `.out`, `test3_power.py` with `.out`, `test3_power_candidates.py` with `.out`
  - harness choices and earlier arithmetic: `every_choice.out`, `arith_rerun.out`
  - compound files: `compound_list_names.out`, `curated_targets_names.out`
  - literature: `pubmed_separation.md`
