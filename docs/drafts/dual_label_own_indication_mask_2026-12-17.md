# The four own-indication reports, and why the rejection file cannot carry them

Status: a draft of 17 December 2026, rechecked against `main` at `b604aae0` on 20 December 2026. Nothing in it is
ruled, registered or wired into a build. It holds the four `induces` reports a hand read would mask, the hook at
label selection such a mask needs, and one correction the row of decision 9.124 owes.

## 1. What 9.124's ruling of 17 December leaves

The ruling recorded in 9.124 on 17 December 2026 settles the general question: a pair carrying both a `relieves`
record and `induces` reports keeps both rows, those pairs are scored as a stratum of their own, and "a misread
indication is still rejected case by case, as the three rows of `configs/rejected_sider_indications.csv` were". The
masking rule the row drafted on 8 November is not taken, and 9.96 ruling (4) is superseded for indication-matching
labels.

Two rows is also what is already built: the evidence table is keyed `(perturbation_id, symptom, relation)`, so
nothing in the ruling needs a new term. The registered head reads the `induces` relation alone, decision 9.158 (15)
having removed the `relieves` links and leaks from it, and `load_experiment_data(..., relation="induces")` filters to
`induces`, so keeping both rows costs the trained model nothing.

What the ruling leaves open for a case-by-case read is which pairs hold a wrong record, and by what route it comes
out. This draft answers that for four of the 93, and corrects the route.

Noted on the recheck of 20 December 2026: relief is no longer outside the registration. Amendment item 45 replaced
limitation (f) and registered relief as derived under route (b) of decision 9.131, with the strata of decision 9.185
(which holds the relief strata, not this draft's subject). Relief is still not trained and no relief label enters
training, so neither row's presence changes the fit; but derived relief is read off the modules that induce the
construct, and both constructs below, insomnia and somnolence or hypersomnia, are in 9.185's direct stratum of 12,
whose relief test 3 of 9.162 scores against published item-level trial effects. Section 5 says what that means for
these four.

## 2. The correction 9.124's row owes

`configs/rejected_sider_indications.csv` cannot reject an `induces` report. Its branch in
`mechanistic_pathway_learning/evidence/assemble_evidence_table.py` (line 954) fires only where
`event.relation == "relieves"`, and only on the SIDER route;
`mechanistic_pathway_learning/evidence/load_onsides_label_events.py` has no rejection path at all. So the sentence
"rejected case by case, as the three rows of `configs/rejected_sider_indications.csv` were" holds for a pair whose
`relieves` record is the wrong one, which is what its three rows are: pilocarpine's `Tension`, modafinil's `Poor
quality sleep` and rivastigmine's `Parkinsonism`, each a SIDER indication read out as an own-indication label on
8 November 2026.

It does not hold for the other direction. Where a drug's indication is sound and the `induces` report is the
artifact, that file reaches nothing: the report is kept whatever it names, and in each of the four cases below the
report also comes by the OnSIDES route, which no rejection path touches. A line saying so is owed to the row's open
list, so that the next case-by-case read does not start at the wrong file.

## 3. The four pairs

Read on the labels on 11 December 2026, out of the 21 of the 93 read that day. 14 of the 21 are documented
paradoxical, rebound, withdrawal or akathisia effects and keep both rows unqualified; 3 cannot be told apart without
reading the trials (carbamazepine and valproate on mania, sertraline on depressed mood); these 4 are most likely the
trial population's own treated condition counted as an adverse event, the trials being run in people who have the
symptom the drug is given for:

| pair | `induces` evidence in `v0.5` | the read |
|---|---|---|
| melatonin, insomnia (`CID100000896`) | 4 reports, no label frequency, `OnSIDES-label;SIDER-label` | given for insomnia; a reported worsening in an insomnia population |
| ramelteon, insomnia (`CID100208902`) | 6 reports, label frequency 0.0165 | licensed for sleep-onset insomnia; the rate is the trial population's own |
| zaleplon, insomnia (`CID100005719`) | 2 reports, label frequency 0.0055 | licensed for short-term insomnia; same reading |
| modafinil, somnolence or hypersomnia (`CID100004236`) | 3 reports, no label frequency | given for excessive sleepiness; the report is the condition treated |

Each also carries a `relieves` row from SIDER 4.1, which stays: these drugs do treat insomnia and excessive
sleepiness, so the indication is not the wrong record here.

Modafinil's own-indication row is already rejected on the SIDER route for the other direction
(`configs/rejected_sider_indications.csv`, `Poor quality sleep` to insomnia, 8 November 2026). That is the pair
modafinil and insomnia, and it leaves modafinil's somnolence report untouched.

## 4. Where the mask goes

At label selection, which is route-neutral and keyed `(perturbation_id, symptom)`, and masking rather than negating,
as 9.124 asked of its own rule: `keep: False`, `masks_a_negative: True`, so the pair is neither a positive nor an
evidenced negative and the `relieves` row beside it is untouched.

Proposed `configs/masked_indication_confounded_pairs.csv`:

```csv
perturbation_id,drug,symptom,relation,reason,source,read_on
CID100000896,melatonin,insomnia,induces,the trial population's own treated condition reported as an adverse event; 4 reports and no label frequency,OnSIDES-label;SIDER-label,2026-12-11
CID100208902,ramelteon,insomnia,induces,the trial population's own treated condition reported as an adverse event; 6 reports at a label frequency of 0.0165,OnSIDES-label;SIDER-label,2026-12-11
CID100005719,zaleplon,insomnia,induces,the trial population's own treated condition reported as an adverse event; 2 reports at a label frequency of 0.0055,OnSIDES-label;SIDER-label,2026-12-11
CID100004236,modafinil,somnolence_or_hypersomnia,induces,the trial population's own treated condition reported as an adverse event; 3 reports and no label frequency,OnSIDES-label;SIDER-label,2026-12-11
```

The hook in `experiments/build_label_selection.py`: a flag `--mask-curated-indication-confounded`, taking that
file's path, defaulting off, reading `(perturbation_id, symptom)` and `relation` and adding each matching pair to
`masked_negative_pairs` with `reason="curated_indication_confounded"`. It is one more mask of the kind the script
already builds, and it changes no registered rule: the registered configuration does not set the flag unless the
owner says so.

## 5. What this does not claim

The four are a read of labels, not of trials. Where a trial comparison exists it would settle each one, and 9.124's
own measurement of 17 December 2026 shows how thin that evidence is across these pairs: of the 34 with a computable
placebo-controlled comparison, 12 are at or below placebo and 13 rest on a single comparison. Nothing here measures
these four against placebo, and no label-selection parquet is committed, so their overlap with the
never-above-placebo masked set is not measured either.

Nor is the effect on derived relief measured. Under route (b) a compound relieves a construct when its predicted
effect opposes the modules that induce it, so an `induces` positive on a drug given for that same construct pulls
against the relief the registered prediction expects: melatonin, ramelteon and zaleplon are relief cases for
insomnia and modafinil for somnolence or hypersomnia, and all four sit in the direct stratum where 9.185 predicts
the closer recovery. Masking the four would therefore touch what test 3 scores, by how much nothing here says. That
is a reason to settle the four before any real relief is scored, which 9.185 also fixes as the point after which a
construct may not move between strata, and not a reason to mask them: the case for each stays the label read in
section 3.

If the stratum of 9.124 is reported before this mask lands, these four sit inside it, which is the conservative
place for them: they are counted among the indication-matching pairs rather than as plain positives.

## 6. The steps, in order

1. The owner rules whether the four rows are masked, and whether the line of section 2 is added to 9.124's open list.
2. On a yes to the line, edit 9.124 by uniquely-anchored replacement, in a commit of its own, then run the
   generators and commit the regenerated pages separately.
3. On a yes to the mask, add `configs/masked_indication_confounded_pairs.csv` and the flag, with a test holding the
   four rows to `keep: False` and `masks_a_negative: True`.
4. The registered configuration stays as it is either way, and the stratum's registration under item 25(c) is not
   this draft's business.
