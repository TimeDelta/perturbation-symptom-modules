# What the two duplicate-counting gaps change, measured on release v0.5 (28 December 2026)

Status: a measurement. Nothing here is built or ruled. The two changes it sizes sit inside the registered model, so
each needs an amendment, and what counts as one record is the owner's to settle (section 5).

The owner's condition on decision 9.192, given 28 December 2026 on being asked whether they decline KRAKEN: "i don't
reject any of it. just make sure it doesn't double count sources". They had asked the day before, 27 December 2026,
"Can you please fix the duplicate detection issues?". Both point at the same two gaps, which the Fable recheck of
26 December 2026 named in section 4.5 of `docs/records/2026-12/kraken_source_overlap_2026-12-26.md`. **The gaps are in
this project's own counting, not in KRAKEN's**, so they are measured here whether or not anything is ever taken from
KRAKEN. The third gap of that day, the shared walk's repeated report, was fixed at its root in `460b9512` and ruled
under decision 9.93.

Measured by `experiments/measure_report_record_duplication.py` on
`data/releases/v0.5/evidence_full/evidence_reports.parquet` (release v0.5 of 15 December 2026, git commit
`80274838`), 21,555 reports, 21,364 of them positive. The script's output is
`report_record_duplication_2026-12-28/measurement_v0.5.json` beside this file. Run on Opus: a measurement script is
engineering under CLAUDE.md "Models", and section 5's reading of what counts as one record is not taken here.

## 1. The answer in brief

- **The case-series gap changes almost nothing, and the case the recheck named changes nothing at all.** A monogenic
  pair takes grade A from `independent_case_series_count >= 2` **or** from `has_omim_clinical_synopsis`, so a pair
  holding an OMIM entry is grade A whatever the count. The recheck's example, one disease arriving under both its
  OMIM and its MONDO or Orphanet name, is exactly such a pair. 3,244 of the 6,388 monogenic pairs hold an OMIM entry,
  and the duplicate cannot move any of them. **At most 41 pairs of the release's 5,497 grade A records (0.75%) rest on
  a count this gap can inflate** (section 3).
- **The record-key gap is larger and is dormant.** 2,217 of 9,746 pairs hold two or more record keys that cite no
  PubMed id, and 2,000 of those would see their tempered count fall from 1.41 to 1.0 if every key-less report of a
  pair were one record. But the soft-prior arm is off in the registered model, `--soft-prior-strength` defaulting to
  0.0 in `experiments/run_main_model.py`, so **nothing trained today is affected** and the number is what the gap
  would cost when the arm is switched on (section 2).
- **One question has to be answered before either is closed**, and it is not a measurement: whether two label sources
  reporting one event, and a group-level disease entry standing beside a specific one, are one record or two
  (section 5).

## 2. The record-key gap

`record_key` (`mechanistic_pathway_learning/evidence/soft_priors.py`) keys a report by its cited PubMed id where it
has one, and by the source and the source's own record id where it has none: `f"{row.source}|{record}"`. On the v0.5
positives only 2,637 of 21,364 reports carry a PubMed id key, and every one of them is an HPO-OMIM report: by source,
66.4% of HPO-OMIM reports have one and 0% of HPO-Orphanet, SIDER-label, SIDER-indication, OnSIDES-label,
curated-label and Open Targets reports do.

| | pairs |
|---|---|
| pairs with a positive report | 9,746 |
| with one distinct record key | 6,901 |
| with two or more | 2,845 |
| with two or more **that cite no PubMed id** | 2,217 |
| of those: several sources and several record ids | 1,748 |
| of those: one source, several record ids | 469 |
| whose tempered count would change if every key-less report of a pair were one record | 2,000 |

The 469 one-source pairs are 448 HPO-Orphanet, 19 HPO-OMIM, 1 OnSIDES-label and 1 curated-label: a pair whose gene
carries two Orphanet disease entries for the same symptom. Those are two disease entries and not obviously one event,
which is the question of section 5.

The 1,748 cross-source pairs are the recheck's case. A record id differs between the sources even where the event is
the same, because SIDER keys a drug by its STITCH flat id (`SIDER-label|CID100000444`), OnSIDES by its own identifier
(`OnSIDES-label|10239`), and `curated-label` by the DailyMed document address, so the fallback gives two keys for one
(compound, symptom) pair whatever the underlying documents are.

**The collapse measured is the most aggressive one** and is an upper bound, not a recommendation: it puts every
key-less report of a pair under one record. The tempering bounds what any of this is worth. `tempered_count` is
`min(count, 2) ** 0.5`, so a pair lifted from one record to two gains a factor of 1.41 and no more, and a pair already
at two or more loses nothing. That is why 2,000 of the 2,217 change and not all of them.

## 3. The case-series gap

`assign_evidence_grade` (`mechanistic_pathway_learning/evidence/assign_evidence_grades.py`):

```
if record.independent_case_series_count >= 2 or record.has_omim_clinical_synopsis:
    return "A"
```

and `independent_case_series_count` is `len(disease_ids)` over the pair's positive reports
(`assemble_evidence_table.py` line 357). So the count decides a grade only where the synopsis does not.

| | monogenic pairs |
|---|---|
| with a positive report | 6,388 |
| with two or more distinct disease entries | 1,616 |
| **holding an OMIM entry, so grade A from the synopsis whatever the count** | 3,244 |
| Orphanet-only | 3,144 |
| **whose grade A rests on the entry count alone** | 348 |
| of those, holding a group-level Orphanet entry (annotated to 20 or more genes among the reports) | 49 |
| of those, falling below two entries if group-level entries did not count | 41 |

So the gap's whole reach on the current tables is 348 pairs, and the part of it that is a duplicate in the sense the
recheck meant, a heterogeneous group entry counted beside a specific one, is 41 pairs against 5,497 grade A records in
the release.

**The same disease under two identifiers is bounded, not measured.** 1,197 pairs hold both an OMIM and an Orphanet
entry, and 157 of those have an entry of each namespace carrying the same disease name word for word. The true overlap
is between those two numbers and cannot be settled from the release: no OMIM-to-Orphanet crosswalk is a source of this
project, and the names diverge where the diseases agree (OMIM's "Epileptic encephalopathy, early infantile, 29"
against Orphanet's "Non-specific early-onset epileptic encephalopathy"). **It does not matter for the grade**, because
every such pair holds an OMIM entry and is grade A already. It would matter to any count that is not the grade's, and
to anything ever taken from a source that renames identifiers.

## 4. What the repository already does with group-level entries

`disease_cluster_ids` refuses to link genes through a disease entry annotated to 20 or more genes among the records,
with the reason in its docstring: on the full graph those are "Orphanet group-level entries (non-specific early-onset
epileptic encephalopathy, familial dilated cardiomyopathy, systemic lupus erythematosus and the like), which are
heterogeneous groups rather than one disease, and chaining through them joined a third of all genes into one cluster".
Ten entries of the v0.5 reports are over that threshold. The project therefore already holds that such an entry is not
one disease for the purpose of linking; it still counts as one independent case series for the purpose of a grade.
Making the two agree is the narrowest change that answers the owner's condition, and it is an amendment.

## 5. For the owner

Neither gap can be closed without a reading that is not a measurement, and CLAUDE.md has these settled one by one.

1. **Are two label sources reporting one event one record or two?** SIDER 4.1 is a 2015 time slice and OnSIDES is the
   current slice, so a shared (compound, symptom) pair may be one label document read twice or two documents a decade
   apart. CLAUDE.md's reading rule for sources says "Two renderings of one document are one source", and the
   registered model's own note says "two arms of one trial, or one paper in two sources, are one record"
   (`docs/records/2026-10/soft_priors.md`). The session's recommendation is that they are **one** record per
   (compound, symptom, primary source document) and that the key should be the label event rather than the source's
   row id, with the two slices recorded on the row; the alternative, that a 2015 label and a current label are two
   observations of a persisting event, is defensible and is the owner's to take. 1,748 pairs, worth at most a factor
   of 1.41 each, and nothing until the soft-prior arm is on.
2. **Does a group-level Orphanet entry count as an independent case series beside a specific entry of the same
   gene?** The session's recommendation is no, for the reason `disease_cluster_ids` already gives. 41 pairs would
   fall from grade A, out of 5,497.
3. **Should an OMIM-to-Orphanet crosswalk become a source?** It is what would turn the 157-to-1,197 bound into a
   number. It changes no grade in v0.5 and would be wanted only if a count other than the grade's ever rests on
   distinct entries. Not recommended before the rebuild.

Nothing is changed in code until these are answered, since both counts are registered.

## 6. Correction and the rulings, added 28 December 2026

**Correction: sections 1 and 3 overstated the case-series gap, and the true size on the registered policy is zero.**
Both sections read the grade off the first branch of `assign_evidence_grade`, `independent_case_series_count >= 2 or
has_omim_clinical_synopsis`, and did not read the branch below it: under `grade_a_policy ==
"curated_synopsis_provenance"` a monogenic pair takes grade A from `omim_entry_count > 0 or orpha_entry_count > 0`.
That policy is the registered one (`configs/evidence_assembly.yaml`, `DEFAULT_GRADE_A_POLICY`), so **a monogenic pair
with any disease entry, Orphanet entries included, is grade A whatever the count, and the case-series count decides no
grade at all.** Assigning every monogenic pair of release v0.5 with the count as it was and with the group-level
entries dropped gives grade A 5,497 and C 979 both ways: **0 pairs move**, not the 41 section 1 stated. Under the
alternative policy, `two_distinct_disease_entries`, 32 of 3,476 grade A pairs move to C; the 41 of section 3 are the
pairs that fall below two entries, and 9 of them keep grade A through `has_omim_clinical_synopsis`.

The error was found by assigning the grades rather than reasoning from the entry counts, which the measurement script
now does under both policies (`grades_before_and_after`), and which is how the numbers above were taken. Sections 1
and 3 are left as they were written, as this record is append-only; the figures to rely on are the ones here. The
measurement of the record-key gap in section 2 is unaffected and was checked the same way: after the change below, no
pharmacological pair of release v0.5 holds more than one record key, against 1,748 before.

**The owner's rulings, 28 December 2026**, on the three readings section 5 put to them: "1 agreed. label event key.
one source / 2 agreed / 3 sure but if you think it should still be done, then mark it for follow-up after the next
rebuild".

1. **A pair's label events are one record, keyed on the event** (amendment item 62). Built in
   `soft_priors.record_key`: a pharmacological report takes `label-event|{perturbation}|{symptom}|{relation}`, before
   the PubMed branch, so a cited publication does not split the event. Nothing trained today changes, since
   `--soft-prior-strength` defaults to 0.0.
2. **A group-level disease entry is not an independent case series** (amendment item 63). Built in
   `assemble_evidence_table.group_level_disease_entries_in_reports` and passed to
   `evidence_record_from_positive_reports`; the entries stay in the evidence and in every other count. It changes no
   grade on the registered policy, for the reason in the correction above, and 32 under the alternative one.
3. **The OMIM-to-Orphanet crosswalk is marked for follow-up after the next rebuild** (decision 9.196), not dropped.
   The session's reading of "if you think it should still be done" is that it should: the 157-to-1,197 bound is the
   only unmeasured part of either gap, and a count other than the grade's may yet rest on distinct entries. It stays
   out of the critical path for the rebuild and the draw.

## 7. What the grade-A policy does to item 63, measured 28 December 2026

The owner, on being told item 63 changes nothing under the registered policy: "do you think the policy stopping ruling
2 from being useful should change?" These are the numbers that bear on it, on release v0.5, with the grades assigned
by `assign_evidence_grade`.

| | pairs |
|---|---|
| grade A under the registered policy, `curated_synopsis_provenance` | 5,497 |
| of those, resting on exactly one Orphanet entry and no OMIM entry | 2,021 |
| of those, whose every disease entry is a group-level entry | 320 |
| grade A under `two_distinct_disease_entries` | 3,476 |

**Switching the policy demotes exactly the 2,021.** 5,497 less 3,476 is 2,021, the same number as the pairs resting on
one Orphanet entry, so the two policies differ on that set and nowhere else.

**The alternative policy is itself a double-counting rule**, which is the reason it is not the default:
`assign_evidence_grades` says it "is kept for comparison because it counted an OMIM entry and its Orphanet counterpart
as independent case series and zeroed single-entry genes such as HMBS (acute intermittent porphyria)". The first half
is the duplicate of section 3 that the owner ruled against on 28 December 2026; switching to make item 63 bite would
buy 32 pairs of duplicate protection by adopting a rule whose own defect is the same duplicate. The second half no
longer holds for HMBS itself, which carries OMIM:176000, OMIM:620711 and ORPHA:79276 in v0.5.

**Where the registered policy is weak is the provenance branch, not the count**, and extending item 63 to it does not
work as the threshold stands. The 320 pairs above would fall to grade C if a group-level entry stopped counting as
curated provenance, and they divide by which entry carries them: Non-specific early-onset epileptic encephalopathy 87,
Amyotrophic lateral sclerosis 80, Early infantile developmental and epileptic encephalopathy 44, Familial isolated
dilated cardiomyopathy 35, Hereditary steroid-resistant nephrotic syndrome 25, Fanconi anemia 15, Leber congenital
amaurosis 15, Hereditary atrial fibrillation 15, Autosomal recessive primary microcephaly 4, Systemic lupus
erythematosus 2. **Only the first and third are heterogeneous groups in the sense the threshold is after**; the rest
are specific diagnoses that happen to have twenty or more genes. A rule of twenty genes finds genetic heterogeneity,
not a grab-bag, and demoting an ALS or a Fanconi anemia annotation would be an error of the same kind as counting a
group entry twice.

**What would settle it is Orphanet's own classification level** (its product 1 and product 4 distinguish a disorder, a
group of disorders and a subtype), which is not a source of this project and is the same trip as the crosswalk of
9.196. Until then the session's reading is that neither the policy nor the provenance branch should change: the
registered policy is right about these ten entries more often than the threshold is, and item 63 stands as a
correction that bites only if the policy is ever switched.
