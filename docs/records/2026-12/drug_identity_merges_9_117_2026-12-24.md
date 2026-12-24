# The two merged identities of 9.117 that are not enantiomers, 24 December 2026

Decision 9.117's status cell listed two of the merged identities of its group (iii) as open: sodium
oxybate, entering as hydroxybutyrate, and deutetrabenazine, entering as tetrabenazine. The owner
asked on 23 December 2026 for tasks to deal with 9.117's open items, and ruled on this one at
00:29Z on 24 December 2026, asked whether to split deutetrabenazine out: **"Keep them merged"**.
He then ruled at 01:04Z that the detail behind it belongs in a record rather than in the cell
("Move the detail to a record"), which is why this file exists.

**Neither was open on the record, which is the first finding.** The row's own body already carried
sodium oxybate's justification, "it is that molecule's sodium salt, the same species in plasma,
which is the justification a merge needs". Deutetrabenazine's sits in 9.121 C5 of 8 November 2026,
in the enantiomer pass's summary: "Act the same, so one perturbation, and the splits of 9.117 are
withdrawn: ... deutetrabenazine (an isotopologue: the same VMAT2 target and metabolites, deuteration
slowing their clearance by CYP2D6; to revisit if occupancy is ever computed from dose instead of
measured brain concentration)". So the status cell and `configs/decision_status.json` had been
carrying as open a question two sessions had already answered. The owner has never ruled on either
merge before today; checked against his dated rulings as well as the rows.

## What each pair is, read at source

**Sodium oxybate and hydroxybutyrate: a salt and the free acid of one anion.** SIDER's
`CID100010413` resolves at EBI's UniChem to `InChI=1S/C4H8O3/c5-3-1-2-4(6)7`, 4-hydroxybutanoic
acid, with cross-references ChEMBL1342, ChEBI:30830, UNII 30IW36W5B2, HMDB0000710, DrugBank DB01440
and GtoPdb 4711. ChEMBL1342's preferred name is OXYBATE, it is its own parent, C4H8O3, and its
synonyms include "Gamma-hydroxybutyrate". So the identifier is gamma-hydroxybutyrate and not the
ketone body 3-hydroxybutyrate, which `configs/brenda_metabolite_enzyme_regulation.csv` carries
separately as MAM00157. The keys do not collide; the hazard is only that the drug table's label
"hydroxybutyrate" names neither isomer, the same family of defect as the `Lu` truncation of 9.44(c)
and the `flupenthixol` spelling of 9.46(a). Note also that `CHEMBL2111463` in
`configs/psychiatric_drug_additions_v4_draft.csv` is the `target_chembl_id` column and is ChEMBL's
GABA-B receptor protein complex, not a molecule record; it is not a defect.

**Deutetrabenazine and tetrabenazine: an isotopologue, deuterated on both methoxy groups.** From
ChEMBL's own structures, tetrabenazine CHEMBL117785 is `COc1cc2c(cc1OC)C1CC(=O)C(CC(C)C)CN1CC2` and
deutetrabenazine CHEMBL3137326 is
`[2H]C([2H])([2H])Oc1cc2c(cc1OC([2H])([2H])[2H])C1CC(=O)C(CC(C)C)CN1CC2`: six deuteriums on the two
methoxy groups, the skeleton otherwise identical. CHEMBL3137326 carries CHEMBL117785 as both its
`parent_chembl_id` and its `active_chembl_id`, so the merge is ChEMBL's own curation that the active
moiety is tetrabenazine and the identifier bridge is reading that rather than guessing. Both
molecules carry exactly one mechanism row and it is the same one, VMAT2 (CHEMBL1893) as an
INHIBITOR.

Of the cases a merge can be, the first pair is a salt and its free acid and the second is none of
the usual ones: not a racemate and an enantiomer, not a prodrug and its active drug (both are
prodrugs of the same dihydrotetrabenazine metabolites), and not two compounds sharing a name. An
isotopologue is its own case, which is why 9.121 C5's rule, written for enantiomers, had to be
extended to it rather than applied.

## What the deuteration does, and what it does not

The deuteriums sit where CYP2D6 O-demethylates the active alpha- and beta-dihydrotetrabenazine.
Dean and Sung 2018 (PMC5818866, doi:10.2147/DDDT.S138828): "When compared with an equal oral dose of
tetrabenazine, the half-life of deutetrabenazine was increased twofold (measured by active
metabolites alpha- and beta-HTBZ concentrations in plasma)"; its own half-life is 9 to 10 hours; 48
mg a day corresponds to about 100 mg a day of tetrabenazine; and the change is "without altering
protein-binding interactions", so the fraction unbound, the one exposure quantity this project
carries per drug, is unchanged. The pharmacokinetic comparison is head-to-head, a randomised
double-blind two-period crossover study.

## What the merge pools, measured 24 December 2026

**It does not pool frequencies, which is the expectation this pass set out with and had to drop.**
Deutetrabenazine was approved in 2017 and so post-dates SIDER 4.1's 2015 labels, which means every
statement it contributes arrives through OnSIDES; and `docs/onsides_label_slice_spec.md` fixes every
OnSIDES row at `frequency` null, `frequency_denominator` null and `placebo_flag` false, with the
provenance clause "label statement without frequency". So what is pooled is presence, not rate, and
tetrabenazine's SIDER frequencies and its placebo rows remain its own.

- **The induces table takes at most 9 pairs.** The dry run of 8 November 2026 recorded
  "deutetrabenazine 9" records while it was still entered as a perturbation of its own. Merged,
  those statements land on `CID100006018` and collapse with tetrabenazine's wherever the construct
  already carries a row, so the number of new positive pairs is at most 9 and probably fewer. Which
  constructs they fall on could not be measured: it needs OnSIDES, which lives in `data/raw` and
  `data/processed`, neither in git.
- **The relieves table is untouched.** 154 of release v0.5's 156 relieves rows come from SIDER
  indications and the other two from `curated-label-indication`; OnSIDES files no indication row. So
  tardive dyskinesia's relief side rests on tetrabenazine's SIDER `NLP_indication` and valbenazine's
  curated row, and this merge changes neither. Deutetrabenazine's own tardive dyskinesia and
  Huntington's chorea indications would reach the relieves table only through a curated indication
  row, which nobody has written; that is the same gap the curated-drugs pass found for brexanolone,
  zuranolone and sertindole, and it is not part of this item.
- **The merge discards one row.** The FDA pharmacogenetic table's entry for deutetrabenazine and
  CYP2D6 was found by the clearing-enzyme pass of 8 December 2026 and skipped, that record saying it
  "changes nothing" because 9.117 enters deutetrabenazine as tetrabenazine, "which already has its
  CYP2D6 row" (`configs/drug_clearing_enzymes.csv`). Under amendment item 37k those rows become a
  `clears` edge per substrate in the next build, so a split would have recovered it as an edge of its
  own. Nothing is misstated by the merge, though: the direction is the same for both drugs and both
  labels cap the dose in poor metabolisers, deutetrabenazine at 36 mg a day and tetrabenazine at 50.
- **One generated page cannot be rechecked here.** `enzyme_tetrabenazine_CYP2D6` in
  `configs/comparative_checks.csv` reads "the drug's own kept positive symptoms", and
  `docs/generated/combined_perturbations.md` gives that combination 8 symptoms; but that page was
  generated on `evidence_full_v4`, before this merge was built, so the v5 set may include
  deutetrabenazine's constructs. Recounting it needs the v5 evidence table.

## What the merge costs, named rather than hidden

The two drugs are reported to differ on this project's own constructs. Claassen et al. 2017
(PMC5331691, doi:10.1186/s40734-017-0051-5) compared FIRST-HD against TETRA-HD and found
deutetrabenazine at "significantly lower risk of moderate to severe AEs and neuropsychiatric AEs
including agitation, akathisia, depression, depression/agitated depression, drowsiness/somnolence,
insomnia, and parkinsonism (p < 0.05 for each)". All six map to fine constructs of the scored list
of 42: `agitation`, `akathisia`, `depressed_mood`, `somnolence_or_hypersomnia`, `insomnia` and
`parkinsonism`. So the merge pools the profile the deuteration exists to change. Two limits on that
finding, which is why it is a cost accepted and not a reason to split: the comparison is indirect,
two separate trials with no head-to-head tolerability study, as both that paper and the Dean and
Sung review say; and what is pooled is presence rather than rate, while the six symptoms are adverse
events of both drugs, so the labels largely agree on which symptoms and differ on how often.

## Whether 9.121 C5's revisit condition is met

Not on the registered text. Item 37h computes occupancy from sourced Ki, Kd, IC50 and EC50 with a
learned class fallback, and item 37k has dose enter through concentration, "labels not being
dose-resolved", with a concentration sweep giving the readouts. The condition does not fit this pair
cleanly either: `configs/centrally_acting_drugs.csv` admits tetrabenazine on "target only, no
measured Kp,uu,brain", as it does hydroxybutyrate, so there is no measured brain concentration for
the condition to contrast with dose. Worth sharpening if the condition is ever relied on.

## The split that was costed and not taken

Unlike valbenazine, deutetrabenazine needs no curation to stand alone: it carries its own group-N
ATC code, N07XX16, so the ATC gate passes, and its own ChEMBL mechanism row, so the target test
passes. The bridge already supports the split, which is one row of
`configs/perturbation_identity_overrides.csv` of the kind the three enantiomer splits already use.
The one thing this pass could not supply is its RxNorm ingredient id, which that file is keyed on:
`rxnav.nlm.nih.gov` is refused in this environment and OnSIDES's vocabulary is not in git, so it
would have to be read where the bridge can see it. Timing, if it is ever revisited: a split changes
the perturbation set and so the leakage groups and the held-out partition, which makes it free while
the v5 lockbox is undrawn and a redraw afterwards.

## What this pass could not check

- Which constructs deutetrabenazine's statements fall on, and how many are new to tetrabenazine.
- Deutetrabenazine's RxNorm ingredient id.
- The v5 symptom count for `enzyme_tetrabenazine_CYP2D6`.
- Whether OnSIDES holds a second oxybate ingredient, the mixed calcium, magnesium, potassium and
  sodium product, that the same bridge would unify onto CHEMBL1342. The anion is the same, so the
  neurological labels would pool soundly either way; the difference is the cation load, which no
  construct covers.
- The primary record of the 8 November 2026 enantiomer pass, `enantiomer_pass.md`, is not in the
  repository, so deutetrabenazine's reasoning survives only as the clause quoted above.

Noted in passing and deliberately not opened: `onsides_identifier_bridge.py` sets a
`sider_cid_merges_distinct_parents` flag where one stereo-flattened SIDER identifier carries several
ChEMBL parents, and names "distinct drugs such as betamethasone and dexamethasone" as a case.
Whether those flagged pairs were ever reviewed is a neighbour of this item, not part of it.
