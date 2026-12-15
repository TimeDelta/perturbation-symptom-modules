# Hand-curated `relieves` candidates beyond the SIDER rows, 15 December 2026

A curation pass asked for by the owner on 15 December 2026 ("can you please start something in the background to look
for more relieves data? manual curation is fine"), for decision 9.131, which turns on how much `relieves` evidence
exists outside SIDER 4.1. It proposes and rules nothing. Nothing in `docs/open_decisions.md`,
`docs/preregistration.md`, `configs/`, the code or the study sheet was edited, and no row here is assembled into any
release.

The rows are in `relieves_candidates_2026-12-15_rows.csv`: 21 drug and symptom pairs over 10 coarse constructs
(catatonia, cognitive_impairment, compulsive_behavior, fatigue, hyperactivity, insomnia, parkinsonism, psychosis,
somnolence_or_hypersomnia, suicidality). Each row carries its source, the published effect as the source words it, the
design, the licence of the source, and whether the pair is independent of SIDER and of ClinicalTrials.gov.

## What the numbers are

Seven columns hold the effect as data: `effect_metric`, `effect_value`, `ci_low`, `ci_high`, `p_value`, `n_analysed`,
`n_studies`. Thirteen of the 21 rows carry a point estimate and 10 of those carry a confidence interval. Eight are
blank because the source publishes no per-drug figure on that outcome:

- donepezil and rivastigmine: Tan 2014 reports only the endpoints of the range across the four drugs, memantine 20 mg
  at -1.29 and galantamine 32 mg at -3.20. Donepezil's -2.72 in that abstract is the behavioural outcome, not the
  cognitive one, so it does not belong in an ADAS-Cog column.
- suvorexant: Herring 2014 reports superiority on all subjective and polysomnographic endpoints, without a single
  figure in the abstract.
- trihexyphenidyl and procyclidine: no controlled estimate exists. See below.
- amantadine and modafinil: Nourbakhsh 2020 reports arm means (MFIS 41.3 and 39.0 against 40.6 on placebo) and
  p = 0.20 for the overall medication effect. The difference is not published as an estimate, and subtracting the arm
  means here would be this pass's derivation rather than the paper's result.
- esketamine: Fountoulakis 2025 reports the pooled effect on suicidality as not significant at any time point, with no
  figure.

`n_studies` is filled only where that count is the base of the estimate itself. Atomoxetine and amphetamine are blank
there, because their 133 trials and 175 studies are the whole network of Cortese 2018 rather than the comparison; so
is esketamine, whose 87 articles were reviewed rather than pooled.

## Overlap with the evidence already in the build

Checked directly against release v0.5, `data/releases/v0.5/evidence_full/evidence_records.csv`, read on `main` at
`29ad19f` on 15 December 2026. That release holds 156 `relieves` rows, 154 of them from SIDER 4.1 and 2 from curated
label indications, over 100 perturbations and 19 symptoms. The v0.4 release held 29, all SIDER 4.1. Earlier figures of
139, 132 and 85 in other documents counted different builds and scopes.

Seven of the 21 curated pairs are already asserted by that release and so corroborate a pair rather than adding one:

- compulsive_behavior, all six SIDER 4.1 rows on that construct, grade B, pharmacological: citalopram, clomipramine,
  fluoxetine, fluvoxamine, paroxetine and sertraline.
- parkinsonism: trihexyphenidyl.

The curated row for each of those seven carries a measured effect on a rating scale behind a pair the release asserts
from label text, except trihexyphenidyl, which has no effect size at all.

The other 14 pairs are not in the release. Five of them sit on constructs that carry no `relieves` row in v0.5 at all,
so they would be the first on their construct: lorazepam on catatonia, amantadine and modafinil on fatigue,
esketamine on suicidality and atomoxetine on hyperactivity. The remaining nine are new drugs on constructs that
already have rows.

None of v0.5's `relieves` rows comes from the trial-outcome extraction. Its comparison table,
`data/releases/v0.5/clinical_trials/clinical_trial_comparisons.csv`, holds 4,809 rows, every one of them `induces` and
every one `human_association`, so the 245 relief comparisons of
`docs/generated/clinical_trial_outcome_evidence.md` do not reach the release through it.

## Where the evidence is weakest

- The two parkinsonism rows have no controlled effect size. The Cochrane review of anticholinergics against placebo
  for neuroleptic-induced parkinsonism (Dickenson 2016) found two small trials, of orphenadrine and procyclidine, with
  ratings at 24 weeks "highly skewed and difficult to interpret" from one trial of 48 patients at very low quality,
  and no data on clinically important change. Trihexyphenidyl appears in no placebo-controlled trial there.
  Biperiden has a per-drug result (parkinsonism score 2.0 to 0.6, p < 0.01, 11 patients, Friis 1983) but is in neither
  `configs/centrally_acting_drugs.csv` nor the v0.4 drug set, so it is out of scope here. The owner ruled on
  15 December 2026, asked whether to keep or drop these two rows, "Keep as priors", so they stay, marked
  unscoreable. Release v0.5 already asserts trihexyphenidyl on parkinsonism from SIDER, so that row
  corroborates a pair it cannot score.
- Independence from ClinicalTrials.gov is asserted per row but checked only at the level of the review. The SSRI
  trials pooled by Soomro 2008 closed before the FDA Amendments Act of 2007 made US registration compulsory, so
  independence is likely, but it was not checked trial by trial.
- `docs/generated/clinical_trial_outcome_evidence.md` gives 7 relief comparisons for compulsive_behavior and 12 for
  parkinsonism without naming their drugs, so the overlap with the registry extraction cannot be settled from this
  repository. The owner's code session reported that none of the 7 is an SSRI and that the 12 are all UPDRS Part III
  for dopaminergic drugs; that is its claim, unchecked here.
- Decision 9.60's figure of 231 relief outcomes over 17 constructs and 42 drugs is its 16 October 2026 build.
  `docs/generated/clinical_trial_outcome_evidence.md` at the current commit supersedes it at 245 relief, 83 worsening
  and 11 no effect, from 261 study drugs queried. The 42 counted drugs with rows and the 261 counts drugs queried, so
  the two are not comparable.
- Thirteen of the 24 constructs in `docs/symptom_crosswalk.csv` carry no MeSH descriptor, suicidality, catatonia,
  apathy, hyperactivity and parkinsonism among them. That closes MED-RT, the ChEMBL indications, CTD and DrugCentral
  as a route to half the outcome space.
- Label indications, MED-RT, ChEMBL and DrugCentral all trace back to FDA and EMA label text, the same source as
  SIDER's rows, so pooling them repeats one assertion rather than adding independent ones.
- The registry relief rows are not candidates for labels in any case. `docs/generated/clinical_trial_outcome_evidence.md`
  states of them: "Class human_association, grade C: a soft prior, never a label." So the question this pass
  bears on is whether a hand-curated row may be a label at all, which is the owner's to rule.

## Sources

Each is cited in the rows by first author, year and DOI. According to PubMed:

- Tan 2014, donepezil, galantamine, rivastigmine and memantine in Alzheimer's disease,
  [DOI](https://doi.org/10.3233/JAD-132690)
- Soomro 2008, Cochrane review of SSRIs against placebo in obsessive compulsive disorder,
  [DOI](https://doi.org/10.1002/14651858.CD001765.pub3)
- Skapinakis 2016, network meta-analysis of pharmacological and psychotherapeutic interventions in obsessive
  compulsive disorder, [DOI](https://doi.org/10.1016/S2215-0366(16)30069-4)
- Cummings 2014, pimavanserin in Parkinson's disease psychosis,
  [DOI](https://doi.org/10.1016/s0140-6736(13)62106-6)
- Wang 2021, pitolisant in narcolepsy, [DOI](https://doi.org/10.1016/j.phrs.2021.105522)
- Herring 2014, suvorexant in insomnia, [DOI](https://doi.org/10.1016/j.biopsych.2014.10.003)
- Bot 2026, benzodiazepines in catatonia, [DOI](https://doi.org/10.1111/acps.70102)
- Dickenson 2016, Cochrane review of anticholinergics in neuroleptic-induced parkinsonism,
  [DOI](https://doi.org/10.1093/schbul/sbw087)
- Friis 1983, biperiden in neuroleptic-induced parkinsonism,
  [DOI](https://doi.org/10.1111/j.1600-0447.1983.tb00339.x)
- Nourbakhsh 2020, amantadine, modafinil and methylphenidate for fatigue in multiple sclerosis,
  [DOI](https://doi.org/10.1016/s1474-4422(20)30354-9)
- Fountoulakis 2025, esketamine and suicidality, [DOI](https://doi.org/10.1176/appi.ajp.20240515)
- Cortese 2018, network meta-analysis of medications for attention deficit hyperactivity disorder,
  [DOI](https://doi.org/10.1016/s2215-0366(18)30269-4)
