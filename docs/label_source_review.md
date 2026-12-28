# Label sources: what the dataset uses, what it leaves out and what could be added

Written 10 October 2026, at the user's request before the held-out set is fixed: "Before finalizing the lockbox, I
want to be sure we have added all types of training examples that make sense and ones that vary the carrier with the
drug have yet to be added. Can you please also review the project for more potentially useful labels to add to the
dataset?"

Sections 1 to 8 change no label, table or configuration. Section 9, added later the same day, records the user's
decisions on them, what was built and what the builds showed; it changes no study table either. Every count marked
"measured" was made on the tables of this container by a script under `experiments/label_review/` (last section). Counts from outside sources are quoted
from the source or marked as keyword counts, which are upper bounds. Article metadata and abstracts were retrieved
through PubMed and each article is given with its DOI.

## The short answer

- **No dataset varies a plasma carrier with a psychotropic or an opioid and records a symptom.** What exists is label
  text for valproate and phenytoin, two small hospital cohorts and a handful of displacement pairs, each of which has
  a second mechanism. That is four to six comparative statements, enough for a named check and not for training.
- **The same question has an answer for another factor that changes a drug's exposure: the enzyme that clears it.**
  The FDA's table of pharmacogenetic associations has 26 rows on the study's 154 drugs and 44 on the 222 drugs of the
  three-target rule, every gene has a node in the graph, and the direction is the one pharmacokinetics supports for
  every route. An enzyme-to-drug clearance edge would be the carrier edge's twin, with examples behind it.
- **The largest gain in labels is in drugs the study already excludes by rule.** Allowing up to three mechanism
  targets adds 68 drugs and raises the kept drug pairs from 754 to 1,137. The drugs it adds are the ones psychiatry
  uses most: aripiprazole, risperidone, olanzapine, quetiapine, clozapine, haloperidol, venlafaxine, duloxetine,
  bupropion, mirtazapine, amitriptyline and methylphenidate among them.
- **Two corrections to labels already in use cost nothing.** 17 genes whose only causal association is a gain of
  function are seeded as a loss of function, and 40 kept drug pairs are never more frequent on the drug than on
  placebo in any label that reports both arms.
- **Built on the user's decisions of 11 October (section 13):** the evidence table v4 with the three label changes; the
  carrier, displacement, enzyme and two-drug statements as 214 checks that train nothing; a clearance edge from an
  enzyme to its drug; a table per drug of clearance, extraction and unbound concentration in plasma and brain; and
  CTD's terms beside the data derived from it. Section 13 also records three findings that differ from what was
  expected: the labels do not reward a drug for having many targets, so that confound is small; displacement is not
  shown to raise unbound concentrations; and no source supports competitive against non-competitive binding as a label.

## 1. What the dataset uses now

Measured on `evidence_full_v3_parkinsonism` with the `better_v2` selection: 1,568 perturbations (1,414 genes and 154
drugs) and 24 symptoms.

| class | source | pairs | kept positives | note |
| --- | --- | --- | --- | --- |
| gene, loss of function (grade A) | HPO annotations through OMIM and Orphanet | 3,470 | 1,899 | every gene one seed of sign -1 |
| drug (grade B) | SIDER 4.1 and OnSIDES v3.1.1 label events | 1,503 | 754 over 106 drugs | one mechanism target, a nervous-system ATC code |
| grade C | non-causal gene associations | 804 | masked | neither positive nor negative |

Built into the table and read by no run: 85 `relieves` pairs over 55 drugs. Absent from the table: the literature
class (214,375 reports, a soft prior in the design). The full inventory, with the sentence and line that records
each item, is in the review notes (`repository_label_inventory.md`; see the last section).

## 2. A carrier varied with the drug: what exists

**Label text.** openFDA's 262,895 label documents were searched by phrase (keyword counts, upper bounds):

- "lower baseline albumin" occurs in 428 documents and every one is a valproate product. The Depakote label ties it
  to a named symptom, under "Somnolence in the Elderly": "A significantly higher proportion of valproate patients had
  somnolence compared to placebo... There was a trend for the patients who experienced these events to have a lower
  baseline albumin concentration, lower valproate clearance, and a higher BUN."
- Phenytoin labels name hypoalbuminaemia and attach an instruction, not a symptom: "Because the fraction of unbound
  phenytoin is increased in patients with renal or hepatic disease, or in those with hypoalbuminemia, the monitoring
  of phenytoin serum levels should be based on the unbound fraction".
- Alpha-1-acid glycoprotein appears in 2,461 documents as a pharmacokinetic description and in none beside an
  adverse event.

**Cohorts.** The nearest thing to a dataset is two hospital studies: 144 phenytoin and 383 valproate patients in
which the albumin-adjusted concentration went with neurotoxicity (Madan et al. 2021,
[doi:10.1111/bcp.14853](https://doi.org/10.1111/bcp.14853)), and 41 patients in which unbound valproate correlated
with neurological symptoms (Doré et al. 2017, [doi:10.1002/phar.1965](https://doi.org/10.1002/phar.1965)). A
systematic review of free valproate monitoring concludes: "This review demonstrates a paucity of data informing the
clinical utility of free VPA serum levels" (Lin et al. 2022,
[doi:10.1007/s40262-022-01171-w](https://doi.org/10.1007/s40262-022-01171-w)).

**The other carrier: what is expected and what has been measured.** Rewritten on 11 October 2026, after the user
questioned the weight put on one paper. An earlier version of this paragraph was headed "Evidence against a free-drug
effect for the other carrier" and rested on one sentence of Espnes et al. 2026
([doi:10.1111/bcpt.70208](https://doi.org/10.1111/bcpt.70208)): "if the level of the drug-binding plasma protein
increases, the total amount of drug in plasma will increase, whereas the free concentration of the drug will remain
relatively unchanged". That sentence is from the paper's introduction and states an expectation. The study measured
total clozapine, orosomucoid and C-reactive protein in 1,106 samples of 369 patients and no unbound concentration
("analysing free (unbound) plasma clozapine concentrations would clearly have added valuable information"). Its own
data speak against binding as the whole account: "the unproportional high increase in clozapine concentrations compared
to the increase in AGP levels clearly indicates that increased protein binding is not the sole explanation". The two
markers rose together (correlation 0.591), so the study cannot separate more binding from slower clearance. It was not
evidence for the heading it was given.

What has been measured, in two small studies:

- **The unbound fraction falls as orosomucoid rises.** 1.22 percent against 1.65 percent in 6 samples with raised
  and 20 with normal orosomucoid (Man et al. 2019,
  [doi:10.1007/s40262-019-00744-6](https://doi.org/10.1007/s40262-019-00744-6)), and in 319 samples of 44 patients "A
  statistically significant (negative) correlation between AGP concentrations and clozapine (P = 0.000) and
  norclozapine (P = 0.028) unbound fractions was found" (Beex-Oosterhuis et al. 2025,
  [doi:10.1097/JCP.0000000000001979](https://doi.org/10.1097/JCP.0000000000001979)). Espnes et al. call the first "The
  only study that has measured free clozapine concentrations"; the second appeared in March 2025.
- **The unbound concentration has one comparison behind it**, in the same 26 samples: "7.2 ng/mL vs. 6.3 ng/mL (mean
  difference = 0.9 ng/mL, 95% confidence interval − 4.45 to 2.54" (Man et al. 2019). An interval about as wide as the
  mean does not show that the unbound concentration is unchanged. The authors had no doses, no smoking status and
  several samples from one patient.
- **Symptoms have not been studied against the carrier.** Case reports go both ways: a trough concentration "almost
  4-fold the upper limit of the reference range" in a patient who "did not report any adverse effects" (Espnes et al.
  2012, [doi:10.1097/FTD.0b013e3182666c62](https://doi.org/10.1097/FTD.0b013e3182666c62)) and a raised concentration
  "Without Signs of Intoxication" (Spangemacher et al. 2024,
  [doi:10.1097/jcp.0000000000001791](https://doi.org/10.1097/jcp.0000000000001791)), against a systematic review of 40
  cases in which "Adverse events, typically sedation, were associated with raised clozapine levels during infection"
  (Clark et al. 2018, [doi:10.1016/j.schres.2017.03.045](https://doi.org/10.1016/j.schres.2017.03.045)).

So the statement that more orosomucoid leaves the free drug and its effects unchanged is the pharmacokinetic
expectation for an oral drug cleared by the liver (`docs/drug_entry_nodes.md`), repeated by these authors and tested
by none of them. The conclusion of this section does not rest on it: no dataset varies this carrier with a drug and
records a symptom.

No review of the 2026 paper exists yet. PubMed and Crossref index no comment, letter or correction (11 October 2026).
Three works cite it; the one read in full text cites it in passing for "Inflammatory states have also been associated
with altered clozapine levels" (Özdin and Böke 2026,
[doi:10.1186/s12888-026-08386-2](https://doi.org/10.1186/s12888-026-08386-2)), and the other two, a systematic review
of clozapine and B-lymphocytes and a case report of myocarditis, were not read. PubPeer declines automated readers and
was not checked.

**Displacement pairs.** No curated list exists. The classic examples were reattributed: "recent evaluation of these
DDIs revealed that inhibition of metabolism of the victim drugs by the corresponding perpetrator drugs, rather than
protein binding displacement, to be the culprit in these cases" (Bohnert and Gan 2013,
[doi:10.1002/jps.23614](https://doi.org/10.1002/jps.23614)). The pairs with a central nervous
system consequence that survive are valproate with phenytoin, valproate with diazepam or carbamazepine and aspirin
with valproate or phenytoin, and each of them has a second, metabolic mechanism. The regulators' guideline on
interaction studies leaves the topic out of its scope: "Other types of pharmacokinetic interactions, such as impact
on absorption (e.g., gastric pH change, gastric motility change, formation of chelation or complexation), food
effects, or protein binding displacement, are not part of this document and may be covered by regional guidelines"
(ICH M12, section 1.3, EMA/CHMP/ICH/652460/2022). Its section 7.2, "Protein Binding", is about measuring the unbound
fraction of the drug that causes an interaction, not about displacement.

**The one carrier-mediated neurological outcome written into labels is for another class and another direction.**
"Ceftriaxone can displace bilirubin from its binding to serum albumin, leading to a risk of bilirubin encephalopathy
in these patients." The drug occupies the carrier and the carrier's own cargo does the harm. That is the direction
`docs/drug_entry_nodes.md` found the literature to support, and neither the drugs nor the outcome are in this study.

**What follows.** Four to six comparative statements can be written down with a citation each (valproate with low
albumin and somnolence; phenytoin or valproate with low albumin and neurotoxicity; the displacement pairs). They can
serve as a named check of the carrier edge's direction, reported apart from every score. They cannot train it.

## 3. Other factors that vary with a drug

A training example of this kind needs a second factor the graph can represent and an outcome that differs from the
drug's own. Four were looked at.

| factor | source | what it holds | on this study's drugs (measured) | outcome form |
| --- | --- | --- | --- | --- |
| metaboliser status | FDA Table of Pharmacogenetic Associations (147 rows as parsed here, content of 10 September 2026) | drug, gene, affected subgroup, one sentence | 26 rows over 22 drugs under the current rule; 44 rows over 39 drugs with up to three targets (CYP2D6 30, CYP2C19 5, HLA-B 5, CYP2C9 2, NAT2 1, HLA-A 1) | free text with a direction: "Results in higher systemic concentrations and higher adverse reaction risk"; a symptom in few rows |
| metaboliser status and other variants | ClinPGx (PharmGKB) variant annotations, 14,560 rows; CC BY-SA 4.0, and CC BY-NC-SA 4.0 for the 2026 variant release | direction of effect, "risk of" a side effect, significance | 224 annotations touch one of the 24 symptoms by keyword; about 13 are significant, positive and anchored to a metaboliser phenotype | structured sentence; the variant's effect on the gene is known for star alleles only |
| a second drug | CRESCENDDI, CC0 (10,286 positive and 4,544 negative drug-drug-event controls) | a MedDRA event per pair | both drugs in the study and a study symptom: 2 pairs under the current rule, 43 pairs with up to three targets (somnolence and cognitive impairment), and 19 negative-control pairs | one event term per pair |
| a second drug | TWOSIDES (5,729,992 triplets from 2014 reports) | an event and a reporting ratio per pair | not counted: the authors' site says of OffSIDES and TWOSIDES "Note that these resources are quite a bit out of date.", and the data files carry no licence (section 11) | disproportionality signal |
| a patient population | label sections for children, the elderly and pregnancy | free text | not structured; the paediatric file in the OnSIDES archive on disk is a manual annotation of 200 labels for testing an extractor, not a table of events | text |
| dose | none found across drugs | | | |

Three things follow from the table.

- **The enzyme is the better-supported twin of the carrier.** Lower clearance raises exposure whatever the route,
  which is not true of binding, and a regulator has reviewed the rows. All the genes named have nodes in the graph.
  An edge from a clearing enzyme to its drug, of sign -1 and carrying the enzyme's change, is the edge built for
  sequestration with another relation name.
- **Most of these rows say "more of everything the drug does", not which symptom.** As a yes or no label the
  combined example (the drug with its enzyme lowered) has the drug's own positives. What it adds is an ordering: the
  combination should score at least as high as the drug alone on the drug's positive symptoms. Using that needs a
  comparative loss, or the examples serve as a check. In the linear-response encoder the ordering holds by
  construction for any edge of that sign, so there it can fit one gain and test nothing.
- **Two-drug examples become available only with the multi-target drugs.** Under the current rule two pairs remain.

## 4. More examples of the kinds the study already has

`experiments/label_review/build_label_variants.sh` rebuilt the evidence table and the selection under six drug rules.

| rule | drugs | kept drug pairs | drugs with a kept positive | leakage groups holding a drug | largest group, perturbations (drugs in it) |
| --- | --- | --- | --- | --- | --- |
| nervous-system code, one target (current) | 154 | 754 | 106 | 30 | 236 (66) |
| nervous-system code, up to three targets | 222 | 1,137 | 156 | 17 | 241 (71) |
| nervous-system code, any number of targets | 230 | 1,173 | 163 | 15 | 423 (194) |
| any ATC code, one target | 720 | 1,733 | 413 | 196 | 300 (129) |
| any ATC code, up to three targets | 924 | 2,390 | 538 | 174 | 747 (447) |
| any ATC code, any number of targets | 955 | 2,464 | 561 | 168 | 804 (491) |

The current rule reproduces the registered counts, which checks the method.

**Up to three targets.** 68 drugs enter with 373 kept pairs. By kept positives: aripiprazole 18, risperidone 16,
venlafaxine 16, olanzapine 16, duloxetine 15, quetiapine 15, bupropion 14, trazodone 14, mirtazapine 13,
buprenorphine 12, levetiracetam 11, methylphenidate 10, then pimozide, ziprasidone, nortriptyline, clozapine,
imipramine, amitriptyline and haloperidol at 9 each. Catatonia gets its first kept drug pair and parkinsonism goes
from 32 to 57. `docs/drug_targets_any_type.md` gave two reasons against: a drug with k targets "carries total
magnitude k", and any cap above one "merges lockbox_v2 groups with v2 development perturbations". The first still
holds (corrected 10 October: an earlier version of this sentence said drug nodes removed it; the confirmatory graph has
no drug nodes, and with them each mechanism edge still delivers magnitude 1 per target; section 9). The second is a
reason to settle this before the held-out set is fixed, which is now; section 9 measures it. The cost that remains is in the last columns:
the drugs fall into 17 leakage groups instead of 30. Corrected on 11 October: an earlier version of this sentence
said "one group holds 71 of them". That is the group with the most perturbations (241). The group with the most
drugs is another one, of 167 perturbations and 114 drugs, so two groups hold 185 of the 222 drugs and 89 percent of
the kept drug pairs (section 12). A score for drugs rests on few independent groups under either rule.

**Any number of targets** adds 8 drugs over the three-target rule and joins 194 of the 230 drugs into one group of
423 perturbations. An earlier version called that a poor trade. Section 12 measures it again: the join is the work of
one drug, and the three-target table was already concentrated in two groups.

**Without the nervous-system rule.** 566 drugs enter at one target with 954 kept pairs, and the pairs are mostly
fatigue (309 of the 1,733 kept pairs), insomnia, anxiety and somnolence. By ATC group of the entering drugs:
cardiovascular 117 drugs and 237 kept pairs, antineoplastic and immunomodulating 151 and 226, alimentary 86 and 140,
respiratory 50 and 109, musculo-skeletal 40 and 102, sex hormones and genito-urinary 35 and 81, systemic hormones
30 and 47. Among them are drugs with a known central action that the ATC letter hides (guanfacine, baclofen,
tizanidine, promethazine, nabilone, rimonabant, and metoclopramide at three targets) and hormones whose receptors
are in the graph (testosterone 11 kept pairs, progesterone 8, cortisol 6, the gonadotropin-releasing hormone
agonists). Beside them are proton-pump inhibitors, anti-inflammatory drugs and cytotoxic drugs whose fatigue and
insomnia are more likely the illness or the treatment's general burden. The ATC code was a stand-in for central
action, and the record already says so ("a measured blood-brain barrier flag is still to replace the ATC N proxy",
`docs/onsides_label_slice_spec.md`). Lifting it whole would more than double the drug labels with pairs of that
second kind.

## 5. Corrections to labels already in use

**Gain of function seeded as loss of function.** Measured: 117 reports over 38 genes carry Orphanet's association
type "Disease-causing germline mutation(s) (gain of function) in", and 17 genes have causal reports of that type
only (C1R, C1S, CASR, DNAJC13, FGF23, GRIN2D, KCNA2, KCNE2, KCNQ1, LRRK2, NFKB2, PIEZO1, SCNN1A, SCNN1B, SCNN1G,
TBX20, TRPC6). Every gene is seeded with sign -1. The preregistration discloses this and leaves it ("so the signed
encoder reads the wrong sign for them"), because the table could not change then. It can now. The problem is larger
than Orphanet's field shows: "dominant-negative and gain-of-function mechanisms account for 48% of phenotypes in
dominant genes" (Badonyi and Marsh 2025,
[doi:10.1038/s41467-025-63234-3](https://doi.org/10.1038/s41467-025-63234-3)), and of the 1,663 genes with a row,
408 have a disease annotated autosomal dominant. Gene2Phenotype records a mechanism on the same record as the
phenotype terms: "These include ‘Loss of function’, ‘Dominant negative’ and ‘Gain of function’. There are also
categories for ‘Undetermined’ and ‘Undetermined non-loss-of-function’" (Yates et al. 2024,
[doi:10.1186/s13073-024-01398-1](https://doi.org/10.1186/s13073-024-01398-1)). Its data were not fetched. Its
licence is CC BY 4.0, read on 11 October 2026 (section 11).

**Events no more frequent on the drug than on placebo.** Measured on SIDER's frequency table: 373 of the 754 kept
drug pairs have a drug arm and a placebo arm in the same label. In 314 every such label has the drug arm above its
placebo arm, in 19 the labels disagree, and in **40 no label does**. The 40 include fluoxetine with depressed mood,
alprazolam with insomnia, buspirone with insomnia, cabergoline and tolcapone with parkinsonism, and memantine with
psychosis and agitation: the symptom of the condition being treated, listed as an event. The evidence
specification records the gap (`docs/evidence_reports_spec.md`: "A treatment frequency at or below the placebo
frequency is not counted as evidence against (left for the appraisal work)"). The other 381 kept pairs have no
placebo arm to check.

## 6. Other single-perturbation label types

| type | source | size | reading |
| --- | --- | --- | --- |
| target inhibited or activated | Open Targets target-safety curation (scoped in `docs/off_target_scoping.md`) | 146 positive triples over 52 targets, 61 of them activations | a drug-like perturbation without a drug; an open decision of that document. Not the only source of positive-sign examples, as an earlier version of this row said: 388 of the 791 mechanism edges of the study's drugs are positive. Section 9 counts what it adds |
| relief of a symptom | SIDER indications | 85 pairs over 55 drugs in the table | recorded at the level of a diagnosis; a second relation with its own link matrix |
| copy-number syndromes | HPO entries of DECIPHER | 8 entries with a target symptom, 11 pairs | too few; each spans many genes |
| dosage gain | ClinGen triplosensitivity | 3 of 1,532 genes (LMNB1, PLP1, TPSAB1) and 20 of 513 regions at the top score, counted on 11 October 2026 in ClinGen's own files (section 11). An earlier version of this row said "1.5 percent of 1,461 genes"; the paper's figure covers genes and regions together: "few genes/regions (1.5%) have sufficient evidence for TS (TS score 3)" (Thaxton et al. 2022, [doi:10.1002/humu.24291](https://doi.org/10.1002/humu.24291)) | scarcer for single genes than that row said, and at the level of a disease |
| mouse knockouts | IMPC, CC BY 4.0 | release 23.0: 9,277 genes, 113,803 significant calls; the current release, 24.0 of 16 March 2026, states "Number of phenotyped genes: 9,605" and "Number of phenotype calls: 111,664" (section 11.1) | "Some of these symptoms (e.g., depressed mood, suicidality) cannot be assessed in mice" (Nestler and Hyman 2010, [doi:10.1038/nn.2647](https://doi.org/10.1038/nn.2647)); usable for hyperactivity, anxiety-like behaviour, cognition, sleep, appetite and motor signs, and better as a test |
| chemicals that are not drugs, nutrients | CTD; no structured source links a nutrient level to a symptom | manganese with parkinsonism and vitamin B12 verified at the level of a syndrome | would be hand curation |
| spontaneous reports | OffSIDES | 329 off-label events a drug on average | it "recovers 38.8% (18,842 associations) of SIDER's associations", so reports and labels disagree on most pairs; a test, as `docs/pathway_test_options.md` already lists it |
| symptom-level genetics | item-level genome-wide studies, loss-of-function burden | found for about half of the symptoms; none found for catatonia, compulsive behaviour, libido, impulsivity, mania, adult hyperactivity or parkinsonian signs | effects are small and gene assignment is ambiguous; a test |

## 7. What the code assumes about a perturbation

A combined example (a drug with a gene, a carrier or a second drug) meets these assumptions, each found in the
code:

- A perturbation's type is "gene" or "drug" and nothing else; the selection, the loss shares, the validation strata
  and both lockbox scripts branch on "drug".
- A gene has one seed of sign -1.
- `merge_drugs_with_their_targets` joins drug rows through their seed nodes, so two drugs that shared a carrier seed
  would be chained into one leakage group.
- With drug nodes the loader replaces all of a drug's seeds by its one node.
- `rebalance_lockbox.py` stops when two perturbations share a seed node.

The seeds themselves are a general list of node, sign and magnitude, and batching handles any number. A third
perturbation type with its own group rule (a combination belongs to the union of its components' groups, so it
never sits on both sides of a split) is the change this needs.

## 8. Recommendations, for the user to decide

| | change | effect on the dataset | needs | recommendation |
| --- | --- | --- | --- | --- |
| 1 | drugs with up to three mechanism targets | 154 to 222 drugs, 754 to 1,137 kept drug pairs | the drug-node graph rebuilt on the new table; a held-out set drawn on it | **add** |
| 2 | sign +1 for the 17 genes with gain-of-function associations only | 17 perturbations change sign | one rule in the assembler; the 21 genes with both types stay as they are unless split | **fix** |
| 3 | mask kept drug pairs never above placebo | 40 pairs masked, neither positive nor negative | one rule in the selection | **fix** |
| 4 | enzyme-to-drug clearance edges and the pharmacogenetic rows as comparative examples | 26 to 44 rows; a new edge type | a clearance relation, a combined perturbation type, a comparative loss or a reported check | add as a check first; training use is a design decision |
| 5 | carrier statements for valproate and phenytoin | 4 to 6 statements | the combined perturbation type | a named check, reported apart |
| 6 | two-drug examples from CRESCENDDI | 43 positive and 19 negative pairs after change 1 | the combined perturbation type and group rule | a check first; small |
| 7 | target-level labels from Open Targets | 146 positive triples, 61 activations | its own evidence class, kept apart from gene loss | the user's open decision in `docs/off_target_scoping.md`; training-only as that document proposes |
| 8 | drugs outside the nervous-system code | up to 566 more drugs | a rule for central action that the ATC letter does not give | not as a whole; hormones and the centrally acting drugs named above are the defensible subset |
| 9 | relieves, mouse knockouts, spontaneous reports, genetics | | | not as training labels; tests |

Changes 1 to 3 alter the table that a held-out set is drawn on, so they come before it. Changes 4 to 6 add a kind of
perturbation and can follow, because a combination inherits the groups of its parts.

## 9. Decisions of 10 October, what was built and what the builds showed

The user's answers, through the question prompt: "Up to three targets", "Fix gain-of-function sign", "Mask
never-above-placebo"; combined perturbations "Build, report as checks"; "Add hormones and named central drugs". Then,
on the Open Targets statements: "can you measure mechanistic overlap with the held out ones just to be sure they don't
overlap and then include only the ones from that subset that pass the overlap test in training and put the others in
the lockbox?"

### 9.1 The three label changes, as flags that are off by default

| change | flag | where |
| --- | --- | --- |
| up to three mechanism targets | `--max-drug-targets 3` (existed) | `build_onsides_reports.py` and the assembler |
| sign +1 for a gene whose every causal association is a gain of function | `--seed-gain-of-function-genes-positive` | the assembler (`seed_monogenic_reports`) |
| a kept drug pair never more frequent on the drug than on placebo is set aside | `--mask-never-above-placebo` | `build_label_selection.py` (`placebo_arm_comparison.py`) |

Without the flags the builders reproduce the tables of the current rule byte for byte (evidence records, reports,
OnSIDES reports and selection, compared after the change). Tests: `tests/test_label_review_changes.py`.

The placebo comparison is made inside one label and one preferred term at a time. That is stricter than the count of
section 5, which pooled the terms of a symptom within a label, and it gives the same 40 pairs on the current table.

Measured on a counting build with all three (`data/processed/label_review/evidence_approved`, not a study table):

| | current rule | with the three changes |
| --- | --- | --- |
| perturbations | 1,568 | 1,636 |
| drugs | 154 | 222 |
| kept pairs | 2,653 | 2,975 |
| kept drug pairs | 754 | 1,076 |
| drugs with a kept pair | 106 | 156 |
| kept drug pairs set aside for placebo | 0 | 61 |
| genes seeded +1 | 0 | 17 (18 kept pairs over 13 of them) |

Apart from the seeds of the 17 genes, the evidence table equals the three-target table of section 4.

**The input of a multi-target drug.** On the three-target table 46 drugs carry a total seed magnitude of 2 and 23 a
total of 3: each target enters at magnitude 1. That is the pharmacological reading (occupancy at one target does not
fall because the drug has others), and it makes the size of a drug's field follow its number of targets. Drug nodes
do not change it, because each mechanism edge carries the magnitude of the seed it replaces. The user's decision
(`docs/confirmatory_architecture_review.md`, question 6).

### 9.2 The three-target rule and the held-out set

`experiments/label_review/held_out_overlap.py` reads the membership of `configs/lockbox_v2.json` (never a prediction)
and applies the user's rule: an added example that overlaps a held-out perturbation is held out with it. Overlap is
tested on nodes, one step: an added drug is held out when it acts on a node that a held-out perturbation acts on or is.

The held-out set carried to the current table by its leakage groups is 320 perturbations, 31 of them drugs. It holds
the dopamine D2 group (bromocriptine, cabergoline, fluphenazine, perphenazine, pramipexole, prochlorperazine,
ropinirole, rotigotine, sulpiride, benperidol, levodopa), the alpha-2 agonists (clonidine, dexmedetomidine,
lofexidine) and two H1 antagonists (diphenhydramine, hydroxyzine).

| of the 68 added drugs | drugs | kept pairs | which |
| --- | --- | --- | --- |
| act on a held-out node | 29 | 160 | the antipsychotics and other drugs with a D2, alpha-2 or H1 action: aripiprazole 18, olanzapine 15, quetiapine 14, mirtazapine 13, risperidone 13, asenapine 10, clozapine 9, haloperidol 9 and 21 others |
| do not | 39 | 192 | venlafaxine 16, duloxetine 15, bupropion 11, buprenorphine 11, levetiracetam 11, methylphenidate 10, trazodone 10 and 32 others |

Under the rule 349 of 1,636 perturbations are held out, 60 of 222 drugs, and 307 of 1,076 kept drug pairs.

Two things the rule leaves open.

- **The registered group rule chains, and chaining is not usable here.** It joins every perturbation that shares a
  node with another. The 29 drugs act on a held-out node and on development nodes, so on the three-target table the
  registered rule would pull 149 more perturbations into the held-out set (96 drugs, 715 kept pairs). `lockbox_v2`
  cannot be carried over to this table under the registered rule without that.
- **The 29 share their other targets with development drugs.** Their targets outside the held-out set are 23 nodes
  (serotonin receptors, the serotonin and noradrenaline transporters, alpha-1 receptors, H3). 43 development drugs act
  on one of those nodes (254 kept pairs), the reuptake inhibitors, the tricyclics and the triptans among them. A model
  trained on those drugs has seen part of the mechanism of each of the 29.

Three ways to place the 29, for the user:

| | the 29 | cost |
| --- | --- | --- |
| a | held out and reported as their own stratum, outside the primary score | the primary score keeps the registered separation; the antipsychotics do not train and do not decide H1 |
| b | held out and in the primary score | the primary score then includes drugs that share a target with 43 training drugs |
| c | left out of the table | 160 kept pairs unused, among them most of the added parkinsonism pairs |

Recommended: a. It keeps `lockbox_v2` and its separation as registered, uses the 29 as held-out evidence, and needs
no redraw. None of the 68 was ever in a pilot.

Catatonia's one kept pair is in the held-out set, so catatonia has no training positive under any of these.

### 9.3 The Open Targets statements against the held-out set

The 52 statements that no study drug label makes, in human wording, are 49 once the two whose target is not a graph
gene (GABRG1, SCN4B) are left out. The same script places them, with the held-out set of 9.2 (the 29 included). A
statement is held out when its target is a node of a held-out perturbation. Statements with the same direction,
symptom and references whose targets are subunits or members of one receptor (one ChEMBL target record lists both
genes, or the gene symbols share their stem) are one sentence of the source, so they go together.

| | statements | targets | independent sentences |
| --- | --- | --- | --- |
| held out | 16 (14 by their own target, 2 with their receptor) | 10 | 13 |
| train | 33 (17 activations, 16 inhibitions; 20 from acute dosing only) | 19 | 25 |

Held out: AR inhibition (four symptoms; AR is a held-out gene), HTR2A activation (three), HTR2C activation (two),
ADRA2A, DRD1, HTR3A, HTR7 and the three sodium-channel beta subunits. Training: the GABA-A subunits with insomnia
(eight statements, one sentence), CNR1 activation (six symptoms), NR3C1, GRIN1, CCKAR, the muscarinic receptors and
others.

What the measurement says about the plan.

- **The overlap test is the node rule.** A graph distance does not work as a test: on the confirmatory graph the
  development perturbations already sit a median of 2 edges from a held-out seed (515 at one edge, 606 at two). The
  statements that would train sit at 1 edge (17), 2 (12) or 3 (4), no closer than ordinary training examples.
- **It is small.** 33 statements are 1.4 percent of the training kept pairs, and 25 independent sentences. What they
  add that the table lacks is the activation direction on 17 of them.
- **Five statements are contradicted by a study drug** that acts on the target in the statement's direction and does
  not list the symptom; one of the five would train (CNR1 inhibition with depressed mood). The 52 are by construction
  the statements no study drug confirms.
- **Six of the inhibition statements that would train name a target that is also a gene perturbation**, the same node
  lowered; the gene's own labels list the symptom in two.
- **Eleven would train on a target that no other training example touches.**
- **In the lockbox they would be scored against the weakest labels of the study**: review statements about a target
  class, with no frequency and no recorded absence. Recommended: held-out statements are reported as their own
  stratum, as in 9.2 a, and do not enter the primary score.

The weight in training is a separate question from the split. The study weights every example by its evidence grade;
these statements need a grade. The user's decision.

### 9.4 Hormones and named centrally acting drugs: the draft list

`configs/admitted_atc_prefixes_draft.csv`, for the user's sign-off. It changes no table until it is passed to the
builders with `--admitted-atc-prefixes`. Each entry has its reason and source; a named drug has the sentence of its
label that states the central action. The rule for an entry is pharmacology, not the adverse events the drug is known
for, since admitting a drug because it causes the symptoms would select on the outcome.

| entry | what it is | drugs added | kept pairs | largest |
| --- | --- | --- | --- | --- |
| H | systemic hormonal preparations | 31 | 45 | desmopressin 7, cortisol 6, dexamethasone 5, octreotide 5, paricalcitol 5 |
| G03 | sex hormones and modulators of the genital system | 18 | 42 | testosterone 11, progesterone 8, norethisterone 4, levonorgestrel 4 |
| C02A | antiadrenergic agents, centrally acting | 5 | 14 | guanfacine 8, moxonidine 3, methyldopa 2 |
| M03B | muscle relaxants, centrally acting agents | 5 | 21 | baclofen 10, tizanidine 5, cyclobenzaprine 3 |
| A08AA | centrally acting antiobesity products | 5 | 1 | phentermine 1 |
| R05DA | opium alkaloids and derivatives | 3 | 8 | dextromethorphan 4, hydrocodone 3, codeine 1 |
| named | metoclopramide 8, rimonabant 8, promethazine 7, nabilone 6, aprepitant 4, dronabinol 3 | 6 | 36 | |
| all | | 73 | 167 | 43 of the 73 have a kept pair |

With the list and the three changes the table has 295 drugs and 1,243 kept drug pairs. Against the held-out set, 13
of the 73 act on a held-out node and would be held out (46 kept pairs: testosterone, guanfacine, metoclopramide,
promethazine, tizanidine, danazol, methyldopa, cinacalcet, chlorzoxazone and four with no kept pair); 60 would train
(121 kept pairs).

Considered and left off the draft, each for the user to overrule (counts from the any-ATC three-target table of
section 4, before the placebo mask):

| group or drug | drugs, kept pairs | why not |
| --- | --- | --- |
| L02, endocrine therapy (the gonadotropin-releasing hormone agonists, anti-oestrogens, anti-androgens, aromatase inhibitors) | 24, 90 | hormone antagonists, so within "hormones" on one reading; given to cancer patients, whose fatigue, insomnia and low mood have another cause. The largest single addition available, and the one most open to that objection |
| A10A, insulins | 3, 1 | hormones by any definition; one kept pair |
| C07A, beta blockers | 18, 64 | not hormones and not named as centrally acting; outside the user's wording |
| first-generation antihistamines other than promethazine (cyproheptadine, cyclizine, clemastine, carbinoxamine, chlorpheniramine, meclizine) | 6, 12 | their labels state sedation as an effect, which is close to selecting on the outcome |
| 5-HT3 antagonists (granisetron, ondansetron, palonosetron) | 3, 13 | act at the area postrema and on vagal afferents, outside the blood-brain barrier |
| domperidone | 1, 2 | the peripheral counterpart of metoclopramide |
| montelukast, isotretinoin, ribavirin | 3, 31 | known for psychiatric adverse events, with no established central target: selecting on the outcome |

One inconsistency found on the way and not changed: the SIDER route tests a drug's SIDER ATC codes only, the OnSIDES
route the union of the RxNav and SIDER codes. Fampridine has a nervous-system code in RxNav and none in SIDER, so its
OnSIDES statements qualify and its SIDER events do not (2 kept pairs).

Sources of the quotations in the list: US labels through openFDA (set identifiers in the file; responses cached under
`data/raw/label_review/openfda_pharmacology`); the 2006 label of Cesamet and the European public summary of Acomplia,
both read through a fetch tool, which returns a model's reading of the page and not the page. No page contained text
addressed to an AI assistant.

## 10. A prediction at the peak of a drug's concentration: the question, and what data exist

The user, 10 October 2026: "What do you think about adding a prediction at a calculated point of peak concentration?",
then "Or peak ispersion", "I meant pharmacokinetically" and "I'd like the count please". The standard terms for what
is meant are distribution and the effect-site (biophase) concentration: the unbound concentration of the drug where
its targets are.

### 10.1 The assessment given

- **A peak effect exists apart from exposure.** With immediate-release against extended-release quetiapine, "One hour
  after dosing on day 1, sedation was significantly greater with quetiapine IR than with quetiapine XR (mean VAS score,
  33.2 vs 11.3", at peak concentrations of 689 and 382 ng/mL and exposures of 2,836 and 2,515 ng h/mL (Datto et al.
  2009, abstract, [doi:10.1016/j.clinthera.2009.03.002](https://doi.org/10.1016/j.clinthera.2009.03.002)). A
  steady-state reading cannot express that.
- **The quantity that matters is at the site of action.** "the unbound (free) concentration of a drug at the site of
  action, such as the brain, is the driving force for pharmacological responses" (Loryan et al. 2022, abstract,
  [doi:10.1007/s11095-022-03246-6](https://doi.org/10.1007/s11095-022-03246-6)). It has two parts. The extent is the
  unbound brain-to-plasma partition coefficient, Kp,uu, which scales every reading, the steady state included, and is
  the measured quantity the record still owes in place of the ATC proxy for central action. The rate decides how much
  of a plasma peak the brain sees: "intrinsic brain equilibrium half-life [t(1/2eq,in) = V(b)ln2/(PS . f(u,brain))]"
  (Liu et al. 2005, abstract, [doi:10.1124/jpet.104.079319](https://doi.org/10.1124/jpet.104.079319)). A drug that
  equilibrates fast sees about the plasma peak times Kp,uu, and a slow one sees the average.
- **The model has no concentration, and the placeholder hides the cases that matter.** A drug enters at magnitude 1 per
  target, and the off-target scoping assumes the best-bound target 90 percent occupied. Measured occupancy can swing far
  more: quetiapine gives "transiently high (58%-64%) D2 occupancy 2 to 3 hours after a single dose that then decreases
  to minimal levels in 12 hours" (Kapur et al. 2000, abstract,
  [doi:10.1001/archpsyc.57.6.553](https://doi.org/10.1001/archpsyc.57.6.553)). A peak reading needs concentrations.
- **The labels carry no timing**, so a peak reading cannot be trained or scored on its own. It would be a reported
  check. The one source of the project with a time dimension is the Open Targets statements: 83 of the 146 record
  acute dosing only and 11 chronic dosing only.
- **It adds nothing for the carrier edges beyond the plasma peak.** Kp,uu "is independent of protein binding in blood
  and in brain" (Bohnert and Gan 2013, quoted in `docs/drug_entry_nodes.md`), and the half-life above has no
  plasma-binding term.
- **A peak cannot be read off the propagation.** The graph has no rate constants, so a step is not a unit of time. A
  scratch probe of the untrained confirmatory linear response (8 knockouts and 8 drugs, not in the repository) looked
  for the step of widest spread. With the input held on, the spread grows to its settled value and no node passes its
  settled value by 5 percent in more than 0.5 percent of entries. With the input given once, the spread counted against
  a fixed threshold peaks at step 4 and counted against the current largest value never peaks, so the step is set by
  the threshold.

### 10.2 The count

`docs/effect_site_data_coverage.md`, generated by `experiments/label_review/effect_site_coverage.py` from tables that
three research passes copied out of retrieved sources. For the 222 drugs of the three approved label changes (1,076
kept drug pairs):

| data | drugs | kept drug pairs on them |
| --- | --- | --- |
| extent: a measured Kp,uu in any species | 95 | 686 |
| extent: a human value (cerebrospinal fluid or PET) | 24 | 230 |
| rate: permeability and brain binding both, an equilibration half-life or a human effect-compartment rate | 60 | 427 |
| rate: a human effect-compartment rate from a journal | 13 | |
| extent and rate | 45 | 366 |
| occupancy: a human PET or SPECT study, any | 62 | |
| occupancy: at more than one time within hours to days of a dose | 24 | 215 |
| extent, rate and an occupancy time course | 10 | 111 |
| none of the three in any retrieved source | 97 | |

The ten with all three are bupropion, citalopram, clozapine, haloperidol, methylphenidate, olanzapine, paroxetine,
risperidone, sertraline and sulpiride; five of them (the antipsychotics) fall on the held-out side under the node
rule of section 9.2, as do 11 of the 24 with an occupancy time course.

How to read the count.

- **It is a lower bound on what is published.** The classic tables could not be downloaded: Fridén 2009 was read only
  as ChEMBL's transcription, 26 sources for the extent yielded no row (Kalvass 2007, Maurer 2005 and Doran 2005 among
  them) and the six primary sources named for the rate (Summerfield 2007 among them) were read only as abstracts. The
  occupancy studies were read as abstracts, one study per drug. The PubMed keyword counts in the generated
  document are the upper bounds: 68 drugs for an unbound brain concentration, 95 for an effect compartment, 62 for an
  occupancy with words for time. Two page requests of this count were withdrawn because a permission request went
  unanswered; both were repeated on 11 October (section 11) and neither adds a row: Spreafico and Jacobson 2013 had
  been read by another route and tabulates no value per drug, and Mandema and Danhof 1992, a review of
  electroencephalogram effect measures wanted for the rate, is a closed article.
- **Most extent and rate values are from rats or mice.** 38 of the 95 have a microdialysis value, the reference
  method. Homogenate, slice and microdialysis values can differ several-fold for one drug.
- **The rate inputs are not on one scale.** Permeability is reported in different units and under different assumed
  surface areas, and older in situ values are limited by flow for lipophilic drugs, so half-lives calculated from them
  come out too long.
- **The human rate constants are all for anaesthetics, opioids and sedatives** (alfentanil, dexmedetomidine,
  esketamine, etomidate, fentanyl, lorazepam, methadone, morphine, oxycodone, propofol, remifentanil, remimazolam,
  sufentanil). None was found in open text for an antidepressant, an antipsychotic or an anticonvulsant.
- **No occupancy time course was found for a benzodiazepine, a hypnotic or an antihistamine**, and no human occupancy
  study at all for a cannabinoid, an orexin antagonist or a melatonin agonist.
- **Three time courses are not courses within a dose** and are left out of the 24: cariprazine (one time per dose
  across days of dosing) and the irreversible enzyme inhibitors rasagiline and selegiline (recovery over weeks). Depot
  injections are not counted for the oral drug.

What follows from it, for the user's decision. The extent could be supplied for under half of the drugs, mostly from
rodents, so using it as a model input needs a rule for the drugs without one. An effect-site peak could be calculated
for the 45 with extent and rate and checked against measurement for 10. That supports a reported check on those drugs
and does not support a model input.

Text addressed to an AI assistant: the repository of the dosing-simulation program whose defaults one pass read
(stanpumpR) holds `AGENTS.md` and `CLAUDE.md`, files that orient AI coding agents working on that code; they were read
as text and not followed. The PubMed connector attaches a notice requiring attribution and DOI links, which is met
here. No journal article contained such text.

## 11. Pages and licences read again on 11 October 2026

Twelve page requests made by the research passes behind this document ended because a permission request waited
five minutes for the user and was then withdrawn, and the passes wrote the page down as not retrieved. The user's
ruling of 11 October: that is not an acceptable reason to leave a page unread, and a licence has to be verified. All
twelve were requested again that morning, and each licence that had been left unverified was then read from the
provider's own page, data file, source repository or paper (ClinGen's from its terms page as the user read it). No count in sections 1 to 10 changed except the ClinGen
row of section 6. None of the pages contained text addressed to an AI assistant.

### 11.1 The twelve pages

| page | what the second request returned | what changed here |
| --- | --- | --- |
| ClinGen gene-dosage statistics (`search.clinicalgenome.org/kb/gene-dosage`) | the site declines automated readers | the counts were taken from the files ClinGen publishes for download (`ftp.clinicalgenome.org`, gene list dated 11 October 2026, region list dated 28 April 2026): 1,532 genes, of which 3 have triplosensitivity score 3 (LMNB1, PLP1, TPSAB1), 1 score 2, 10 score 1, 1,306 score 0, 2 are scored unlikely to be dosage sensitive, 1 is marked as not to be evaluated and 209 are not yet evaluated; 513 regions, of which 20 have score 3. Section 6 corrected |
| ClinGen terms of use (`www.clinicalgenome.org/docs/terms-of-use/`) | the site declines automated readers; the user opened the page the same morning and pasted its text | licence verified (11.2) |
| DECIPHER downloads (`www.deciphergenomics.org/about/downloads/data`) | HTTP 403 to the fetch tool and to the shell | terms read from the DECIPHER paper instead (11.2) |
| IMPC, "Is IMPC data freely available?" | read | licence confirmed with a quote (11.2) |
| MGI statistics (`informatics.jax.org/mgihome/homepages/stats/all_stats.shtml`) | read; the page as returned shows no counts, only "last database update 09/29/2026" | nothing; no MGI count is used in this document |
| MGI copyright notice | read | licence verified (11.2) |
| `nsides.io` | read | the out-of-date statement is now quoted in section 3; no licence terms on the site (11.2) |
| openFDA label fields (`open.fda.gov/apis/drug/label/searchable-fields/` and the field file behind it, `open.fda.gov/fields/druglabel.yaml`) | read | the label sections named in section 3 exist as fields, each with a `_table` twin: `pediatric_use`, `geriatric_use`, `pregnancy`, `nursing_mothers`, `labor_and_delivery`, `teratogenic_effects`, `nonteratogenic_effects`, `pregnancy_or_breast_feeding`, `use_in_specific_populations`. There is no `lactation` field and no field for hepatic or renal impairment. The fields hold the section's text, so the reading "not structured" stands |
| ICH M12 guideline (EMA, 63 pages) | read | the scope sentence is quoted in section 2 |
| Smith and Waters 2019, Table I (`pmc.ncbi.nlm.nih.gov/articles/PMC7089466/table/Tab1/`) | the seven tables were read through NCBI's E-utilities | none here. Table II gives the concentrations in healthy humans: albumin 35 to 50 mg/ml (500 to 750 µM), orosomucoid 0.4 to 1.0 mg/ml (9 to 24 µM). Table I gives orosomucoid in health and disease by species; for humans, 0.5 to 1.0 mg/ml healthy and up to 3.0 mg/ml in inflammation, infection and cancer, a 3 to 6-fold change. The note of the carrier review that described Table I as the albumin and orosomucoid table was wrong about which table it is |
| Spreafico and Jacobson 2013 (`PMC4005893`) | a browser challenge at the PMC site | none. The rate pass had already read the article through NCBI's E-utilities; it has one table, of correlation coefficients, and no value per drug. The extent pass's "not retrieved" was wrong, and there is no row to add to section 10 |
| Mandema and Danhof 1992 (`link.springer.com/article/10.2165/00003088-199223030-00003`) | read: the publisher shows the summary and the reference list only | none. The article is closed and its tables stay unread; section 10 now says so |

A thirteenth page was read later the same morning, after the user added a rule to `.claude/settings.json` that
lets the fetch tool read any domain: the IMPC release summary (`mousephenotype.org/data/release`), which a pass had
reported it could not open. It gives release 24.0, dated 16 March 2026, with 9,605 phenotyped genes, 10,341 mutant
lines and 111,664 phenotype calls. The row of section 6 now carries both releases; its reading is unchanged.

### 11.2 Licences

| source | used by the study | terms, in the provider's words | where it was read |
| --- | --- | --- | --- |
| Gene2Phenotype | no (candidate of section 5) | "The G2P dataset is released under the Creative Commons Attribution 4.0 (CC BY 4.0) licence. If publishing work using G2P data, we request that you cite the latest G2P publication." | the page `www.ebi.ac.uk/gene2phenotype/responsible-handover`, read in the script file the site served on 11 October 2026 (the site draws its pages with a script, so the fetch tool sees an empty page), and in the site's source, `EBI-G2P/gene2phenotype_web`, commit 30dae72 of 9 October 2026 |
| CTD | yes (literature reports, evidence class E3) | "All aspects of CTD are freely available to non-commercial users; commercial users are asked to purchase a license in order to download CTD data files to their systems." (Davis et al. 2025, [doi:10.1093/nar/gkae883](https://doi.org/10.1093/nar/gkae883)). The header of the pinned file adds: "All forms of publication (e.g., web sites, research papers, databases, software applications, etc.) that use or rely on CTD data must cite CTD."; "You must notify CTD, and describe your use of our data"; "For quality control purposes, you must provide CTD with periodic access to your publication of our data." | the paper's data availability statement, and the first lines of `CTD_chemicals_diseases.tsv.gz` (report created 29 September 2026, the file `docs/data_sources.md` pins). The legal notice itself (`ctdbase.org/about/legal.jsp`) sits behind a check that the visitor is human and was not read; the header says its terms "include" the ones quoted, so the list may not be complete |
| MGI | no | "MGI data and annotations are licensed under a Creative Commons Attribution 4.0 International License" | `informatics.jax.org/mgihome/other/copyright.shtml` |
| IMPC | no (candidate of section 6) | "The IMPC makes this dataset publicly available under the Creative Commons Attribution 4.0 International license"; "You must give appropriate credit, provide a link to the license, and indicate if changes were made." | `mousephenotype.org/help/faqs/is-impc-data-freely-available/` |
| OffSIDES and TWOSIDES | no | none stated for the data. The authors' site, the release notes and the release repository (`tatonetti-lab/nsides-release`) carry no licence. The project's code repository (`tatonetti-lab/nsides`) is under "Attribution-NonCommercial-ShareAlike 4.0 International", and the 2022 rebuild of the OffSIDES method (`tatonetti-lab/offsides`) is under the MIT licence, which covers its software | `nsides.io`; the three repositories, read on 11 October 2026 |
| DECIPHER | no | "The openly consented patient data is available for bulk download for research purposes, subject to a data access agreement."; "DECIPHER also shares the data in bulk for display, subject to a Data Display Agreement." (Foreman et al. 2022, [doi:10.1002/humu.24340](https://doi.org/10.1002/humu.24340)) | the paper; the downloads page refused the request. The DECIPHER entries counted in section 6 come from the HPO annotation file, not from DECIPHER |
| ClinGen dosage curation | no (candidate of section 6) | "All curated content published by ClinGen is available free of restriction under the CC0 1.0 Universal (CC0 1.0) Public Domain Dedication. However, ClinGen requests that you give attribution to ClinGen and provide the date accessed whenever possible and appropriate." | the terms page (`www.clinicalgenome.org/docs/terms-of-use/`, dated January 26, 2018), opened by the user on 11 October 2026 and pasted into the session; the page declines automated readers, and the readme beside the download files states no licence |
| Human-GEM v2.1.1 (row added 5 December 2026, from a Fable pass of 4 December 2026) | yes (the metabolic layer of the graph; the pinned release since 4 December 2026, decision 9.151 (1)) | the file is headed "Attribution 4.0 International", and its operative title is "Creative Commons Attribution 4.0 International Public License". A second place the provider states it, the Zenodo record of the archive DOI 10.5281/zenodo.4099692 (which resolves to v1.19.0), gives rights "Creative Commons Attribution 4.0 International", SPDX `cc-by-4.0` | `LICENSE.md` at tag v2.1.1 (`raw.githubusercontent.com/SysBioChalmers/Human-GEM/v2.1.1/LICENSE.md`), read 4 December 2026 and saved as `docs/records/2026-12/human_gem_v2_1_1_adjudication_2026-12-04/pages/bb5e0179a1e9bdb5.txt` (sha256 `bb5e0179a1e9bdb55634a4303784cf73c297a1dcee27b92cd546bf398075531c`). The same bytes are `LICENSE.md` in the git objects of the tag and at v2.0.1, so the terms did not change with the pin; the file's last change is commit `b6a8caef`, 6 April 2018, "fix: replace MIT license with CC-BY". `README.md`, `citation.cff` and `pyproject.toml` at the tag state no licence. The reading is section 6 of `docs/records/2026-12/human_gem_v2_1_1_adjudication_2026-12-04.md` |

| RGD (row added 26 December 2026) | yes (the source `RGD-rat` of decision 9.94) | "Reusability is ensured using the Creative Commons (CC) BY 4.0 explicit license (https://creativecommons.org/licenses/by/4.0/)". The same passage gives RGD's software a different licence: "Software is licensed under the GPL v3 and is available for download via GitHub" | Vedi et al. 2023, the RGD database paper, [doi:10.1093/genetics/iyad042](https://doi.org/10.1093/genetics/iyad042), page 11, in the paper's FAIR discussion; its Data availability section names where the data are and no licence. Read in the PDF the owner supplied on 26 December 2026, which stays out of git as every third-party document does. The article itself is "All rights reserved" (Oxford University Press on behalf of the Genetics Society of America) and PubMed Central serves no full text for it, so this one sentence was read from the owner's copy and nothing else is quoted. Bioregistry, which this row rested on alone until today, agrees: "CC-BY-4.0" (bioregistry.io/rgd, read 24 October 2026) |

**Added 5 December 2026:** the Human-GEM row is a second source in this table that the study uses, so the paragraph
below that calls CTD "the one source in this table that the study uses" describes the table as it stood on 11 October
2026. The record's reading of the terms: "Attribution is the condition; the project already cites the model"
(`ref15_robinson2020`). `docs/data_sources.md` (row 8) carries the licence since the same day.

Attribution, in the form ClinGen asks for: the following curated content was obtained from the Clinical Genome
Resource (www.clinicalgenome.org): Gene Dosage Sensitivity classification [11 October 2026] (Rehm et al. 2015,
[doi:10.1056/NEJMsr1406261](https://doi.org/10.1056/NEJMsr1406261)).

Two consequences for the study, both about CTD, the one source in this table that the study uses.

- `docs/data_sources.md` described the terms as "free for non-commercial research with citation". That is correct
  and incomplete; the row now carries the notification and access terms as well.
- The repository is public and its release directory holds a table derived from CTD
  (`data/releases/v0.4/literature/ctd_relations_filtered.csv`, 5,191 rows). CTD is cited (reference
  `davis2025ctd`). Whether CTD has been told of the use is not recorded anywhere in the repository; only the user
  can send that notice (`ctdbase.org/help/contact.go`). The licence sentence of the release manifest names SIDER and
  MedDRA and does not name CTD.

## 12. The limit on a drug's targets, measured again (11 October 2026)

The user, on 11 October: "I thought I had previously said to remove any limit on the number of targets", and a few
minutes later: "Oh. Was there something about the ones having more than three targets being not so relevant and concern
about confounds?"

**The record.** No instruction to remove the limit is in this session's record, in the documents or in the user's
other conversations that could be searched; the earliest part of the session survives only as a summary. What is
recorded: on 8 October, "fix that bug and incorporate drugs for any type of target" (any type of target, not any
number; `docs/drug_targets_any_type.md`, which measured the limits and left the choice to the user); on 10 October
the answer "Up to three targets" through the question prompt, and then "please continue implementing the three target
rule, gain of function sign, and placebo mask". The reasons given at the time match the user's second message:
"Most of that gain comes at a cap of 3", and "Total input magnitude grows with the number of targets (up to 7). A model
can then learn 'large input, many symptoms' from target count alone" (`docs/drug_targets_any_type.md`); and in
section 4 of this document, that any number of targets joins the drugs into one leakage group.

**Measured again**, on counting builds that carry the approved sign and placebo changes
(`build_approved_variants.sh`, `target_limit_comparison.py`, `bridging_drugs.py`). The groups are those of the
registered rule, which joins perturbations that share a node.

| drug rule | drugs | kept drug pairs | largest total input of a drug | drugs in the group with most drugs (its share of kept drug pairs) | second group |
| --- | --- | --- | --- | --- | --- |
| three targets | 222 | 1,076 | 3 | 114 (58.6%) | 71 (30.6%) |
| four targets | 224 | 1,085 | 4 | 187 (89.2%) | 6 |
| six targets | 226 | 1,102 | 6 | 190 (89.4%) | 6 |
| no limit | 230 | 1,112 | 7 | 194 (89.5%) | 6 |
| no limit, orphenadrine left out | 229 | 1,111 | 7 | 116 (57.5%) | 77 (32.0%) |
| draft list, three targets | 295 | 1,243 | 3 | 218 (84.8%) | 6 |
| draft list, three targets, dextromethorphan left out | 294 | 1,239 | 3 | 128 (54.0%) | 89 (30.8%) |
| draft list, no limit | 305 | 1,279 | 7 | 227 (85.2%) | 6 |
| draft list, no limit, both left out | 303 | 1,274 | 7 | 130 (53.2%) | 95 (31.9%) |

The eight drugs that enter only without a limit, with their mechanism targets and kept pairs: topiramate (6 targets,
16 kept pairs), nefazodone (4, 8), sevoflurane (7, 6), desflurane (7, 2), isoflurane (7, 2), trimipramine (6, 1),
orphenadrine (4, 1) and enflurane (7, 0). That is 36 kept pairs, 3.3 percent more, and 24 of them are topiramate's
and nefazodone's.

Three readings.

- **The main reason I gave against lifting the limit was wrong.** The drugs do not join into one group because drugs
  with many targets enter. They join because of one drug: orphenadrine acts on the histamine H1 receptor and the
  noradrenaline transporter, which lie in the block of 114 drugs, and on the NMDA receptor and sodium channels, which
  lie in the block of 71. It has one kept pair. With it left out, the table without a limit keeps the two blocks.
  Dextromethorphan (sigma-1 receptor and NMDA receptor, 4 kept pairs) does the same to the draft list at three targets,
  so the draft list and the limit have to be judged together. And the three-target table was never in many groups: its
  two blocks hold 89 percent of the kept drug pairs, which section 4 misreported.
- **What stands of the earlier reasons.** The gain is small, and four of the eight drugs are volatile anaesthetics,
  whose label events follow anaesthesia and surgery (10 kept pairs; this is my reading of what such labels describe,
  not a measurement). The input of a drug rises with its targets, to 7 for the anaesthetics and 6 for topiramate and
  trimipramine, so the question of how a multi-target drug's input is scaled
  (`docs/confirmatory_architecture_review.md`, question 6) weighs more without a limit.
- **Against the held-out set**, under the user's overlap rule of 10 October (`held_out_overlap.py`): six of the eight
  fall on the held-out side (the four anaesthetics, orphenadrine and trimipramine, 12 kept pairs) and topiramate and
  nefazodone train (24 kept pairs). In all 355 of 1,644 perturbations are held out, 66 of 230 drugs and 319 of 1,112
  kept drug pairs, against 349, 60 and 307 under three targets. The development drugs that share a target with a
  held-out added drug rise from 43 (254 kept pairs) to 103 (555 kept pairs), because the held-out anaesthetics act on
  the GABA-A receptor, as the benzodiazepines and many other development drugs do.

**Standing.** Three targets is the recorded decision and stays the rule of the approved builds until the user says
otherwise. The choice is now between three options, and none of them is registered: keep three; lift the limit and
set aside, by a written rule, a drug whose targets lie in both blocks; or lift it and accept one group.

## 13. Decisions of 11 October, 20:00, and what was built on them

The user's message of 11 October, 20:00, in the order of its lines, with what each led to. Nothing here draws or
registers a held-out set and nothing was trained.

| the user | what was done | where |
| --- | --- | --- |
| "'large input, many symptoms' from target count alone is counterable … What options did you come up with?" | the options and a measurement of the confound | 13.1 |
| "Sounds like phenytoin and valproate can be added for the carrier variance labels but not much else?" | confirmed: five statements over the two drugs, albumin only | 13.3 |
| "Add the valproate, etc displacements as checks then since those are important and survived" | five displacement statements, as checks | 13.3 |
| "Add the enzyme labels as the carrier twin instead then" | a clearance edge from an enzyme to its drug, and 23 statements as checks; read as a check, as row 4 of section 8 recommends, with training use left to the user | 13.3 |
| "Sounds like one of the label options you found can be used for competitive vs non competitive? That would be huge!" | no source supports it as a label; what exists is counted | 13.4 |
| "I accept all the suggestions under section 8 of the label review." "Please do the recommended label fixes" | the evidence table `evidence_full_v4` and its selection | 13.2 |
| "I accept put the three mechanism target pairs being mostly in the held out set" | the placement of 9.2, option a, as a draft table | 13.2 |
| "Why would working no better than the placebo not be counted as evidence against a label?" | an option that counts those pairs as negatives; the mask stays the default until the user chooses | 13.2 |
| "Has selectivity been modeled (different binding affinities for receptor subtypes, etc)?" | it has not; a first measurement of occupancy per target | 13.5 |
| "Can you please add the CTD reference to be compliant?" | citation, terms and links beside the derived table; a draft of the notice only the user can send | 13.6 |
| "Peak tissue unbound concentration can be relegated to confirmation only" | recorded; nothing built | section 10 |
| (12 October) "let's do the control version and the equal loss per share version" | the three controls built, equal loss shares turned on in the amendment draft | 13.1 |
| (12 October) "Is there any other sources / ways to deal with ligand binding competition?" | ten sources surveyed and measured against this study; one route remains | 13.4 |
| (12 October) "shouldn't better evidenced absence via placebo control should count more" | a loss weight for those negatives alone | 13.2 |
| (12 October) the placeholder for C "wouldn't work" | a concentration per target, measured, replacing the anchor | 13.5 |
| (12 October) the threshold grid is "a poorly correlated replacement for dispersion level" | accepted; what tissue labels the graph has, and what can be built without a new model variant | 13.8 |
| (12 October) "If you think there's enough enzyme statements to train on, include them" | not enough, and the checks on them test nothing; what is kept instead | 13.7 |
| (12 October) "Can you please do a deeper check for the Lombardo clearance table license?" | permission is required; two routes remain, both the user's | 13.9 |
| "Were you able to find clearance per drug?" "Seems worth adding data on a drug's concentration at its site of action." | a table per drug of clearance, extraction ratio and unbound concentration in plasma and brain | 13.5 |

### 13.1 The input of a multi-target drug

The question is number 6 of section 8 of `docs/confirmatory_architecture_review.md`; this review only pointed to it.

| option | what it does | cost |
| --- | --- | --- |
| 1 per target (as built) | a drug with three targets carries a total input of 3 | the size of the input follows the number of targets curated for the drug |
| a total of 1 (`--normalise-drug-input`) | each of k targets gets 1/k | says that a drug engages a target less because it has others, which pharmacology does not support |
| occupancy per target | the input at a target is C / (C + K) at the therapeutic unbound concentration | both numbers exist for 115 of the 222 drugs in plasma and 66 in brain (13.5), so the other drugs would sit on another scale |
| 1 per target, countered in the evaluation | a baseline that sees the number of targets and the total input only; results by number of targets; a permutation that exchanges target sets among drugs with the same number | adds no model; it shows the size of the confound and does not remove it |
| equal loss share per drug (`--equal-drug-shares`) | acts on the loss | does not change the input |

Measured on `evidence_full_v4` and the confirmatory graph: 155 drugs carry a total input of 1 (one of them 1.3), 45
carry 2 and 22 carry 3. Their kept positive pairs average 4.7, 5.1 and 5.6, and the rank correlation between a drug's
total input and its number of kept positive pairs is 0.06 (p = 0.41). Without a limit the eight further drugs carry 4,
6 or 7 and the correlation is 0.05. So the labels do not reward "large input, many symptoms": a model that read the
size of the input alone would gain almost nothing on them. The user's reading holds, and on stronger grounds than
the argument of section 12 gave. Occupancy does not remove the count either: the summed occupancy of a drug's
mechanism genes correlates 0.84 with their number.

**Decided by the user, 12 October 2026: "let's do the control version and the equal loss per share version."** So the
input stays 1 per target, the three controls are built, and `--equal-drug-shares` is turned on. What each is:

| control | what it is | where |
| --- | --- | --- |
| the input-size baseline | a model given a perturbation's number of seeds and its total input magnitude and nothing else: no graph, no node identity, no target identity. Per symptom a logistic regression on those two numbers. Whatever it scores is the part of a score that input size alone explains | `models/baselines/input_size_baseline.py`; `run_baselines.py --with-input-size` |
| results by number of targets | macro AUPRC inside strata of how many mechanism targets a drug has (1, 2, 3, 4 or more; gene perturbations their own stratum, since they outnumber the drugs six to one). An advantage that sits only in the many-target stratum is a reading of input size | `evaluation/input_size_strata.py`; reported by `run_baselines.py` and `aggregate_main_model_runs.py` without a flag |
| the permuted-target control | every drug's seeds exchanged with those of another drug that has the same number of them, inside groups of equal count, as a derangement. Each drug keeps its input size and loses which targets it acts on, so a run that scores as well here is reading size | `run_main_model.py --permute-drug-targets`; a negative control, never a result of the study |
| equal loss shares per drug | each drug's positives and, apart, its negatives rescaled to the mean counts over the training drugs, so a drug with many labels does not take a larger share of the gradient | `run_main_model.py --equal-drug-shares`, which existed and was off |

Two notes on the baseline, because they decide how to read it. Under the input rule as built the two features are the
same number (total magnitude = number of targets for every drug but one), so the fit carries a small ridge on the
slopes; it is kept at two features so the same baseline reads correctly under `--normalise-drug-input` (total 1, count
varying) and under an occupancy input (both varying, not proportional). And a gene perturbation has one seed of
magnitude 1, so for the genes this baseline is the popularity baseline: its reading is about the drugs.

`--equal-drug-shares` changes training, so turning it on in the confirmatory configurations is a registered change;
it is written into `docs/preregistration_amendment_draft.md` and not applied here. Nothing was trained
("No new pilots yet").

### 13.2 The evidence table v4

`scripts/rebuild_data_layer.sh` builds it with the study's builders: `--max-drug-targets 3` and
`--seed-gain-of-function-genes-positive` for `data/processed/evidence_full_v4`, and `--mask-grades C
--mask-never-above-placebo` for `data/processed/label_selection/better_v2_full_v4.parquet`. The records, the reports and
the selection equal the counting build of 9.1 byte for byte (SHA-256, first 16: records `e0206dbe181747e8`, reports
`50d847913fa8ef9f`, selection `1d0cde3b1292217c`): 1,636 perturbations, 222 drugs, 2,975 kept pairs, 1,076 of them
drug pairs.

**Still open on this table**, each for the user: the limit on a drug's targets (section 12; three stays until the user
decides), the rows of the draft list of admitted drug groups (9.4; not in v4), and the placebo pairs below.

**Placebo pairs as negatives.** The objection is sound. An unlabelled pair is a weak negative in training and a
negative in scoring, on no evidence at all; a pair set aside is neither. So the 61 pairs for which a label shows no
excess over placebo count for less than pairs that no source mentions. `build_label_selection.py
--never-above-placebo-as-negative` writes the same 61 rows with `counts_as_negative`, and the loader turns each into a
labelled negative with the weight of any other negative (`better_v2_full_v4_placebo_negative.parquet`; drug negatives
go from 3,066 to 3,127 and nothing else changes). Two limits on reading them as evidence of absence: 48 of the 61
rest on one label entry with both arms, and SIDER gives percentages without the sizes of the arms; 7 of the 61 are
the drug's own recorded indication (fluoxetine, bupropion and buspirone with depressed mood, cabergoline and tolcapone
with parkinsonism, risperidone with irritability, hydroxybutyrate with somnolence). Recommended: count them as ordinary
negatives. The mask stays the default until the user says so.

**And they should count for more than silence.** The user, 12 October 2026: "shouldn't better evidenced absence via
placebo control should count more (just in terms of loss share)?" Yes, and the asymmetry was in the build. An
unlabelled pair is a negative at `--negative-weight` 0.2, on no evidence at all; a relabelled placebo pair was taking
the same 0.2 although a controlled comparison stands behind it. `--placebo-negative-weight` now sets the weight of
those pairs alone (the loader marks them in `evidenced_negative`, which only a selection built with
`--never-above-placebo-as-negative` fills). Unset, they weigh what any negative weighs, so nothing changes until it is
set. The weight is in the loss only: a negative is a negative in every metric, which have no weights.

What the weight should be is the user's. The case for 1.0, the weight of a well-evidenced positive: a placebo-arm
comparison is evidence of the same kind as the label statement that makes a positive. The case against: 48 of the 61
pairs rest on one label entry with both arms, SIDER gives percentages without the sizes of the arms, so the comparison
can be two small numbers; and the seven pairs that are the drug's own indication are the strongest of the 61 as
evidence of absence but also the most confounded by the treated condition. A middle value (0.5) says the absence is
better evidenced than silence and weaker than a reported event.

**Held-out placement.** `held_out_overlap.py` on v4 gives the counts of 9.2: 29 of the 68 added drugs act on a held-out
node and are held out (160 of their 352 kept pairs), 39 train (192). Under the rule 349 of 1,636 perturbations are held
out, 60 of 222 drugs and 307 of 1,076 kept drug pairs. `configs/held_out_additions_v4_draft.csv` lists the 68 with the
nodes that place each one. It is a draft: no held-out set is drawn or registered on v4. The user's wording was
"mostly in the held out set"; by kept pairs it is 45 percent, the antipsychotics among them.

**Drug nodes.** `configs/drug_plasma_carriers_v4.csv` names a carrier for 62 of the 222 drugs (13 more than before:
five by the database alone, eight with a sentence of their label), and `graph_full_neuronal_split_binders_drugs_v4` holds 222 drug nodes
and 101 sequestration edges. Reading the labels of the added drugs showed two kinds of sentence the carrier reading
took wrongly, both now refused with a test: another ingredient's binding in a combination label (naloxone under
buprenorphine) and a sentence that names albumin without a word for binding (a dose rule of a radioligand). The table
of the earlier 154 drugs is reproduced unchanged.

### 13.3 Carrier, displacement, enzyme and two-drug statements, as checks

`configs/comparative_checks.csv` (214 rows; `experiments/build_comparative_checks.py`) holds every statement with its
quotation and where it was read. `mechanistic_pathway_learning/evaluation/comparative_checks.py` defines what each kind
compares, and `experiments/run_comparative_checks.py` puts them to a graph or to a finished run. Nothing is trained on
a check, and a check is reported apart from every score.

| kind | statements | source | what is compared | development, held out |
| --- | --- | --- | --- | --- |
| carrier level | 5 (valproate 3, phenytoin 2; albumin) | two drug labels and two hospital cohorts (`configs/carrier_and_displacement_statements.csv`) | the drug with its carrier lowered, against the drug | 5, 0 |
| displacement | 5 (valproate on phenytoin, diazepam and carbamazepine; aspirin on valproate and phenytoin) | the valproate label and the epilepsy guideline of Patsalos et al. 2008 | the two drugs with the carrier lowered, against the two drugs | 5, 0 |
| enzyme activity | 23 over 22 drugs (CYP2D6 16, CYP2C19 4, CYP2C9 2, NAT2 1) | FDA Table of Pharmacogenetic Associations (`configs/drug_clearing_enzymes.csv`) | the drug with the enzyme lowered, against the drug | 12, 11 |
| second drug | 80 positive triples, each asked with either drug as the reference, and 21 negative controls | CRESCENDDI | the two drugs, against one of them | 22 of 160 rows, 138; negative controls 15, 6 |

All 214 can be expressed on the graph with drug nodes and clearance edges (`docs/comparative_checks.md`). A finished
run is asked the development checks only, because its data have the lockbox removed.

**Corrected on 12 October 2026:** only the two-drug kind is a test of a model. The other three go through a relation
that no label of the study trains, so they are reported without a verdict. Section 13.7 gives the reason and what is
kept in their place.

**What these statements can and cannot carry.**

- **The carrier and displacement statements show a higher unbound fraction, and the sources say that the unbound
  concentration need not follow.** The guideline of the International League Against Epilepsy: "Although unbound drug
  concentrations will not be affected by changes in serum proteins, changes in protein binding need to be taken into
  account when interpreting total serum drug concentrations", and of displacement, "the unbound concentration remains
  unchanged or may even increase when the displacing drug also inhibits phenytoin metabolism" (Patsalos et al. 2008,
  [doi:10.1111/j.1528-1167.2008.01561.x](https://doi.org/10.1111/j.1528-1167.2008.01561.x)). Every displacement
  statement names inhibition of metabolism in the same sentence, and for valproate with phenytoin the rise in unbound
  drug is attributed to it (Lai and Huang 1993, [doi:10.1002/bdd.2510140409](https://doi.org/10.1002/bdd.2510140409)).
  So "survived" means that displacement is documented for these pairs. It does not mean that displacement is what
  raises the effect. Valproate is the exception with support of its own: its binding and metabolism are saturable,
  and in 41 patients "high unbound VPA concentrations are associated with clinically significant neurologic adverse
  symptoms" (Doré et al. 2017, [doi:10.1002/phar.1965](https://doi.org/10.1002/phar.1965)).
- **Displacement is written as a lowered carrier.** The graph has no edge from a drug to the carrier it occupies. Such
  an edge would make every drug with a known carrier move the carrier when taken alone, which is the extra input the
  change-carrying edges were built to avoid. A displacement check therefore tests the same edge as a carrier check,
  with two drugs present.
- **The enzyme rows are the better twin.** 23 of the 44 rows that name a study drug give an edge. Left out: 12 that
  state no direction ("May alter systemic concentrations."), 6 on an immune gene, 2 in which the enzyme forms the
  active compound (tramadol, where a clearance edge would have the wrong sign) and 1 about another ingredient. A row
  names concentrations or adverse reactions as a whole and no symptom, so a check reads the drug's own kept positive
  symptoms.
- **In the linear-response encoder a carrier or an enzyme reaches its drug through one signed edge with one gain per
  relation.** The comparison then holds or fails for every drug at once. There the checks test one learned sign per
  relation and not each statement.
- **The two-drug statements are mostly weak.** 74 of the 80 positive triples carry the evidence level "Theoretical"
  in the reference set (5 "Probable", 1 "Established"). In 31 the two drugs share a target with the same sign, which
  any encoder that is monotone in its input passes; the 47 that share no target are the informative ones, and most
  of them include a held-out drug.

**The clearance edge.** Relation `clears`, sign -1, from the enzyme's protein node to the drug's node
(`graph/drug_entry_nodes.py`; `experiments/build_drug_entry_node_variant.py --clearing-enzymes`). In the
message-passing encoder it carries the enzyme's change from its unperturbed state, as the carrier's edge does, each
relation through its own weights; a drug taken alone hears neither. The variant
`graph_full_neuronal_split_binders_drugs_v4_enzymes` is the v4 drug graph with 23 edge rows and one relation
appended; its node table is the same. No registered configuration reads it.

### 13.4 Competitive against non-competitive binding

No source found supports this as a label. What was counted:

- Guide to PHARMACOLOGY, release 2026.3 (24,934 interaction rows), marks 98 rows "Competitive" and 4
  "Non-competitive". None of the 647 human rows of the study's drugs carries either. What those rows do hold is the
  action (antagonist 226, inhibition 99, full agonist 92, partial agonist 60, agonist 56, positive 28, inverse agonist
  24 and others) and, for 41 rows over 20 drugs, a mode of binding (type "Allosteric modulator" 31, action "Pore
  blocker" 7, action "Irreversible inhibition" 3). Recounted on 11 October with that definition; an earlier count in
  this session gave 40 rows over 19 drugs.
- Of the 80 positive two-drug triples, 2 have opposing actions at one target (aripiprazole with loxapine at the D2
  receptor, a partial agonist with an antagonist).
- The displacement pairs are competition at a carrier, not at a target, and 13.3 says what they can carry.

Competition at a target depends on the two concentrations and affinities, θ_A = (A/K_A) / (1 + A/K_A + B/K_B). The
table of 13.5 holds those numbers for about half the drugs, so the quantity could be computed for a pair of drugs
at one target. That would be a model input built from pharmacology, not a label, and no outcome data exist to test
it on beyond the two triples.

**Other sources, surveyed on 12 October 2026** after the user asked whether any exist. A research pass measured each
against this study's 222 drugs and 148 mechanism targets; the counts below are that pass's, and any the study adopts
should be re-derived in code here before use. The family split of the targets decides how far a family-specific
resource reaches: voltage-gated channels 44, G-protein-coupled receptors 42, Cys-loop ligand-gated channels 20,
ionotropic glutamate receptors 10, SLC6 transporters 4, other 28, protein kinases 0.

| source | what it would give | reach into this study | licence, as read | verdict |
| --- | --- | --- | --- | --- |
| ChEMBL `drug_mechanism.site_id` and `binding_site_comment` | the name of the pocket a drug's mechanism acts at | **the best label found**: 23 rows over 21 drugs, separating the benzodiazepine site (13 drugs), the barbiturate site (4), the GABA site and the α2δ-1 site. Whole database: 251 of 7,561 mechanism rows carry a site | "The ChEMBL data is made available on a Creative Commons Attribution-Share Alike 3.0 Unported License." | **usable, for GABA-A.** Already on disk (`data/raw/chembl/mechanisms.json`). Three of its 24 comments are statements of uncertainty and must stay uncertain |
| DrugCentral `ACT_COMMENT` | the displaced radioligand of an assay, so two drugs displacing the same tracer at one gene occupy one site | **the widest reach, and already on disk**: a tracer for 278 drug-gene records over 54 genes and 59 tracers, giving 1,021 of 1,307 same-gene drug pairs a shared tracer | CC BY-SA 4.0 (already in `docs/data_sources.md`) | **usable as evidence, not as a label.** A negative allosteric modulator can also displace a tracer |
| ChEMBL assay descriptions | the same, as free text, at a larger scale | 11,027 of 56,741 assays on the study's 126 ChEMBL targets contain "Displacement of"; 675 of 1,345 drug pairs share a tracer at the 14 targets sampled | as ChEMBL above | usable, with tracer-name normalisation; the text also needs filtering, since "competitive" in an assay description usually names the assay format and not the mechanism |
| PDBe-KB ligand binding sites | the residues a ligand contacts, as UniProt positions, so two ligands' pockets can be compared | pockets definable on 107 of 148 targets; only 22 of 222 drugs are co-crystallised with one of their own targets | the PDB archive is CC0 1.0 | **usable to define the pockets** that the two sources above assign drugs to. The pass demonstrated it: on GABRA1 it separates the benzodiazepine-site ligands from propofol's transmembrane site, and on the dopamine transporter it puts bupropion in dopamine's own site |
| UniProt binding features | where the endogenous ligand binds | 85 of 147 targets, naming glutamate, dopamine, serotonin, GABA, histamine, noradrenaline, adenosine and glycine | CC BY 4.0 | **usable for the drug-against-endogenous-ligand half** of the question |
| GPCRdb | residue contacts with a generic numbering that is comparable across receptors | 42 of 148 targets | "The data in GPCRdb is freely available under the Creative Commons Attribution 4.0 International license." | usable for the aminergic receptors |
| pA2, pKB and KB (the Schild output, a typed field in ChEMBL, GtoPdb and DrugCentral) | the measurement that settles competition experimentally | **4 pA2 activities in all of ChEMBL for this study's molecules**, 5 pKB rows in GtoPdb, 0 in DrugCentral | as above | **empty.** Schild analysis belongs to isolated-tissue pharmacology; this drug set was characterised by radioligand binding |
| Allosteric Database (ASD) | curated allosteric sites, which is the other half | not measured | "Copyright © 2009-2023 Molecular Design Laboratory, SJTU All Rights Reserved." | **unusable.** Named here so it is not re-explored |
| KLIFS | separates orthosteric from allosteric ligands outright, which is exactly what this needs | **0 of 148 targets**: it covers kinases | no licence sentence found on its pages | not applicable |
| DrugBank, PDSP Ki database, Drug Target Commons | affinities and action vocabularies | not measured | **unverified**: DrugBank's terms page answered HTTP 403, the other two could not be reached. Addresses for the user to open: `go.drugbank.com/legal/terms_of_use`, `pdsp.unc.edu/databases/kidb.php`, `drugtargetcommons.fimm.fi` | PDSP's values already reach the study through DrugCentral (356 rows over 57 drugs) |

So the answer to the user's question is: **no source labels competition for these drugs, and one route computes it.**
The route in order of reach: take ChEMBL's site name where it exists (21 drugs, and it is the GABA-A split, which this
study's benzodiazepines, barbiturates and Z-drugs need); treat a shared displaced tracer as evidence of a shared site
(about 1,000 drug pairs, no download); use structures to define the pockets that the first two assign drugs to; and
take the mode of binding already counted above as the switch for the pairs that do not compete.

Once the site is shared, the strength of the competition needs nothing new. With both ligands at one site the loss of
A's occupancy caused by B is θ_A(alone) / θ_A(with B) = 1 + ([B]/K_B) / (1 + [A]/K_A), so B costs A a factor that is
entirely [B]/K_B, and 13.5 holds both numbers. For a pair at different sites the ternary-complex form needs a
cooperativity factor α, which no resource tabulates at scale; α ∈ {0, 1} chosen from the mode of binding is the
defensible simplification, and it is an assumption to register, not a label derived from data.

One caution for the Cheng-Prusoff conversion this study already makes: the correct correction from IC50 to K_i depends
on knowing whether the binding is competitive. So the absence of a competition label is not an alternative to fixing
the pooling of IC50 with K_i (section "Rules" of `docs/off_target_scoping.md`) but a prerequisite for it.

### 13.5 Clearance, concentration at the site of action and occupancy

`docs/drug_exposure_table.md` (`experiments/build_drug_exposure_table.py`), for the 222 drugs of v4:

| quantity | drugs |
| --- | --- |
| intravenous plasma clearance (Lombardo et al. 2018) | 137 |
| hepatic extraction ratio, computed | 101 (low 45, intermediate 29, high 27; above 1 for 15, where an assumption fails) |
| fraction unbound in plasma | 163 (125 from Lombardo et al.; 38 from the drug's FDA label, read by hand and checked against the cached sentence) |
| therapeutic total plasma concentration (Schulz et al. 2020) | 161 |
| unbound plasma concentration at therapeutic levels | 128 |
| unbound brain concentration (× Kp,uu,brain) | 69; the ratio is from humans for 12, from a non-human primate for 1, from other animals for 53 and of unstated species for 3 |

Two results.

- **The carrier edge's direction holds on pharmacokinetic grounds for few drugs.** More carrier lowers unbound
  exposure for a drug of high hepatic extraction given past the first pass (`docs/drug_entry_nodes.md`). Of the 62
  drugs with a sequestration edge, 45 have an extraction ratio, and 6 of those are of that kind (chlorpromazine,
  cocaine, diphenhydramine, lidocaine, morphine, sufentanil).
- **Occupancy** (`docs/target_occupancy_measured.md`). At the upper end of the therapeutic range the best-bound
  mechanism gene of a drug has a median occupancy of 0.92 in plasma (115 drugs; below 0.5 for 19) and 0.85 in brain
  (66 drugs; below 0.5 for 11). The placeholder of `docs/off_target_scoping.md`, 0.9 for every drug, is close to the
  median; in plasma 63 of the 115 drugs are at or above it and 19 are below 0.5. Within a drug the occupancies of its mechanism genes differ by a median
  of 0.17 in plasma and 0.33 in brain. Selectivity among a drug's targets is therefore measurable for about half the
  drugs and is not in the model: every mechanism target enters at 1.

**A concentration per target, which is what the user asked for.** The user, 12 October 2026, on the scoping's
placeholder: it "is biased towards the drugs best-bound mechanism, which precludes some dose-dependent changes to
concentration modifying the effect via i.e. saturation of highest affinity target. Thus, this wouldn't work." That is
right, and it is not a limitation of the placeholder's accuracy but of its form: the placeholder *defines* C as nine
times the best target's dissociation constant, so the best target is 90 percent occupied by construction, for every
drug and at every dose. Nothing about saturation can be read from it, because saturation is what it assumes.

The measured concentration has no such anchor, so each target's occupancy is its own. `measure_target_occupancy.py`
now also reads each target at its own site: the unbound brain concentration for a target the graph records as
expressed in a brain tissue, the unbound plasma concentration otherwise and for a drug with no brain value. On the v4
table that is 305 mechanism pairs over 115 drugs, 122 of them read in brain. What the anchor hid:

| | placeholder | measured, at each target's own site |
| --- | --- | --- |
| drugs covered | 183 (an affinity at a mechanism gene is enough) | 115 with a mechanism pair, 121 with any pair |
| occupancy of the best-bound mechanism target | 0.90 for every drug, by construction | median 0.90, quartiles 0.65 and 0.98; at or above 0.9 (saturated) for 59 drugs, below 0.5 for 21 |
| off-target pairs at occupancy ≥ 0.25 | 540 over 117 drugs | 374 over 81 drugs |
| off-target pairs at ≥ 0.1 / ≥ 0.5 | 743 / 357 | 510 / 252 |

So the measured route costs 68 drugs of coverage and buys the thing the placeholder cannot express: at a therapeutic
dose a third of the drugs do not saturate their best target, and a fifth are below half occupancy there. The two can be
combined, measured where there is a measurement and the placeholder otherwise, at the cost of two scales in one
column; recommended instead is the measured concentration alone, with the drugs that lack one reported as their own
stratum, since that is what the measurement-coverage strata already do (section "Stratified evaluation by measurement
coverage" of `docs/off_target_scoping.md`). The user's decision 3 of that document.

Limits: active metabolites are not added to the parent's concentration; an EC50 or IC50 is pooled with Ki and Kd;
the concentrations are at steady state, not at a peak; local anaesthetics act at the site of injection, so their
plasma occupancy says little. The joined table stays out of git because the tables of Lombardo et al. and Benet et
al. are not licensed for redistribution; the licence of the copy of Lombardo's table that was read (the US EPA's
`httk` repository, MIT for the package) does not settle whether the table may be redistributed. **Checked again on
12 October 2026 at the user's request, and the answer is now negative rather than unknown** (13.9). The consensus guideline of Hiemke et al. 2018 would be the better source of therapeutic ranges for
psychotropic drugs and could not be read (`docs/exposure_sources/hiemke2018_agnp.md`).

### 13.6 CTD

- `data/releases/v0.4/literature/CTD_TERMS.md` quotes the four terms of the data file and the non-commercial term of
  Davis et al. 2025, cites the paper and gives the form of the links to CTD's chemical and disease pages. The fetch
  script writes the same file beside every table it derives, so a later release carries it
  (`mechanistic_pathway_learning/evidence/ctd_terms.py`). The release manifest lists the file and its licence sentence
  now names CTD; no table of the release changed and the release verifies.
- `README.md` carries the citation and the terms in short. `docs/experiment_design.md` called CTD "public"; corrected.
- `docs/ctd_notice_draft.md` is the notice for the user to send through CTD's contact form. It asks CTD whether a
  derived table may be redistributed in a public repository, because CTD's legal notice, citation guidelines and
  linking instructions decline automated readers and could not be read. The form of the links is the one the
  Bioregistry records for CTD.

### 13.7 What a check can test, and the enzyme statements

The user, 12 October 2026: "If you think there's enough enzyme statements to train on, include them. Otherwise checks
are fine I guess but they're almost certain to fail without having trained any enzymes so I don't see the point in
checking them."

The objection is right, and it is sharper than the enzyme statements. It applies to the carrier edge too, which was the
original design (`docs/drug_entry_nodes.md`). No label of this study varies a carrier or an enzyme, so neither
relation is trained, and a check that goes through one reads something other than carriage or clearance:

- **in the message-passing encoder** the relation has its own weight matrix per layer, 32 x 32 x 2 = 2,048 parameters
  at the registered state dimension, and no gradient ever reaches them. The check reads the random initialisation;
- **in the linear-response encoder** a signed relation's gain is `sigmoid(...)`, strictly positive, and the edge carries
  the sign, so the direction in which a lowered carrier or enzyme moves the drug's node is built into the graph. What
  the check then reads is whether the head is monotone in that node's field, which is a property of the head.

So the three kinds that go through `sequesters` or `clears` are not tests of a model, and
`experiments/run_comparative_checks.py` no longer reports a verdict for them: it reports the difference and says why
there is no verdict. Only the two-drug kind is judged, because a second drug enters through its mechanism edges, the
relation every drug perturbation trains.

**Is there enough to train on? No, and the reason is the same arithmetic.** The 23 enzyme statements cover 22 drugs
and 133 kept positive pairs, of which 12 statements, 12 drugs and 75 pairs are on the development side. Against 2,048
untrained parameters in the message-passing encoder, 75 ordering constraints fit nothing. In the linear-response
encoder the relation has four parameters, one gain per channel, which 75 constraints could fit — but the direction is
already built in, so training would set a magnitude against constraints that any positive magnitude satisfies. Neither
encoder learns anything about clearance from these statements. Training them would need a comparative loss and a
constrained gain, which is a new model variant, and the user's instruction stands: "I don't want to add extra
confirmatory model variations because that starts increasing probability of winning by luck."

What is kept, then:

- the **edges** stay. They are how the design represents a carrier and an enzyme, and the drug-node ablation the user
  asked for on 10 October reads them;
- the **direction** of each edge is checked once, against the literature, not per run: the sign is -1, the sources say
  more carrier or more enzyme means less free drug, and `tests/test_clearance_edges.py` checks that the field moves
  that way. That is a design check, and it is done;
- the **statements** stay in `configs/comparative_checks.csv` with their quotations, because they are the evidence the
  edge's direction rests on and the file is where a reader finds it;
- the **two-drug statements** stay as the only per-run check: 160 rows over 80 triples, 22 rows on the development side,
  and 21 negative controls.

The honest summary of what this buys: one real check (the two-drug comparison, mostly on held-out drugs), one design
check already passed, and a documented reason not to read the other 33 rows as tests.

### 13.8 Dispersion, and whether the graph has tissues

The user, on the occupancy threshold grid of `docs/off_target_scoping.md`: "I'm not convinced on the occupancy
threshold grid based on the number of nodes touched. It's a poorly correlated replacement for dispersion level. What
about replacing it with the reading at different points of maximum spread based on node tissue type".

The first half is accepted: the number of off-target nodes a threshold admits (median 1, maximum 31 per drug) is a
count of what was measured about a drug, not of how far its effect spreads, and the stratification by measurement
coverage exists precisely because that count tracks research attention. Choosing a threshold by it is choosing by
coverage.

The second half needs a label the graph does not carry, and the measurement is worth stating plainly:

- **there is no tissue label.** The confirmatory graph's 49,574 nodes carry 43 *subcellular* compartment strings (10
  single compartments over 18,928 nodes: cytosol 8,098, extracellular 3,713, mitochondrion 2,104, endoplasmic
  reticulum 1,909 and six smaller), and no gene or protein node carries one at all;
- **the nearest thing to a tissue is a brain cell class**, and it is a weight, not a partition: the cell-class table
  gives 11 classes (astrocyte, excitatory neuron, dopaminergic neuron, medium spiny neuron, oligodendrocyte lineage,
  vascular and five others) with a weight per node. 32,234 nodes have weights that differ between classes; a node is
  active in a median of 11 of the 11 classes, and only 311 in exactly one. The classes do discriminate (median
  pairwise correlation of the class weightings 0.36, none above 0.9; the largest class takes a median 23 percent of a
  node's weight against 9 percent for an even split), but they cover genes, proteins and 7,681 of the 13,793
  reactions, and no metabolite or protein entity;
- so "peak distribution per tissue type" resolves either to **11 weighted spread curves over one shared node set** (the
  cell classes, covering the neuronal layer) or to **10 compartment partitions** (covering the metabolic layer). Neither
  is a tissue, and the first is 11 readings of overlapping subsets.

The memory cost the user anticipated is not the obstacle. The linear-response encoder propagates 8 steps over 4
channels, so storing every step is 49,574 x batch x 4 x 8 floats, about 200 MB at a batch of 32 — affordable. The
obstacle is that reading the field at a per-class peak is a new encoder variant, and the instruction against new
confirmatory variants stands.

**What can be done without a new variant, and is the useful half of the idea:** compute the spread per step per cell
class as a *measurement*, not a readout, and use it to choose the occupancy threshold. That gives a dispersion
statistic defined on the propagation itself rather than on the off-target count: for each candidate threshold, how far
and into which cell classes a drug's field reaches, and at which step it peaks. It needs no change to any model, it
answers the question the threshold grid was standing in for, and it can be read on the development perturbations
before any threshold is fixed. Not built; recommended as the next measurement if the user wants the threshold decided
on evidence rather than by default.

### 13.9 The licence of the clearance table, checked again

The user, 12 October 2026: "Can you please do a deeper check for the Lombardo clearance table license?" A research pass
tried the routes `docs/exposure_sources/lombardo2018.md` had not: the publisher's author-rights and permissions pages,
whether supplementary material is licensed apart from the article, author and repository deposits, the licence fields
of Crossref and OpenAlex, and whether anyone has reused the table with a stated permission. **The position changed from
"no licence found" to "the stated terms require permission".**

- The copyright holder is the journal's society, confirmed in three records (Crossref assertion, PubMed, OpenAlex).
  OpenAlex reports the article as open access of the "bronze" kind with `license: null`: **free to read at the
  publisher, under no licence.**
- The only licence Crossref records for the article is a text-and-data-mining licence, and it says: "Substantially or
  systematically reproduce, retain or redistribute the Dataset" is not allowed, and text mining is "provided to
  subscribers for non-commercial research purposes" (`elsevier.com/tdm/userlicense/1.0/`, read 12 October 2026). The
  publisher's copyright policy says the same in its own words: a user may mine subscription articles "without sharing
  any adaptation of the original content with others".
- The journal is not in the publisher's open-archive programme, so **no post-embargo licence will attach** to a 2018
  article. That closes the "wait and it becomes reusable" route permanently.
- The data-as-facts route is narrower than it looks. The publisher's permissions policy allows "Creating an original
  figure or table from data or factual information that was not previously in figure or table format" — and Table S1
  was already a table.
- **The US EPA route does not carry.** A whole-repository search of the `httk` package finds the table named in eight
  files, every one a citation or build code, and no permission, provenance or rights statement anywhere. The EPA's own
  data licence covers data "produced by the U.S EPA", which this is not. The one EPA deposit that is licensed CC0
  (doi:10.23645/epacomptox.6062791) contains a single 0-byte `index.html`: a metadata stub, not a copy of the table.
  Recorded so that a later pass does not read that CC0 as covering it.
- **Two routes remain, and both are requests the user would make.** The publisher's permissions route is the Copyright
  Clearance Center, `marketplace.copyright.com/rs-ui-web/mp/search/journal/1521009X`, and the society states: "ASPET
  handles all permissions requests through the Copyright Clearance Center's Republication Service." The shorter route
  is the authors: the publisher's own copyright policy says authors retain "the right to use their research data freely
  and without restriction", so a deposit of Table S1 by its authors under CC BY or CC0 would settle it for everyone. No
  such deposit exists today (Zenodo, figshare and Dryad all searched).

**What this changes here: nothing, which is the point.** The joined exposure table was already kept out of git, the
transcription script and the source address are committed, and that posture is exactly what the terms permit. What
changes is the record: `docs/exposure_sources/lombardo2018.md` and `docs/data_sources.md` now say that redistribution
needs permission rather than that a licence was not found, and they carry the sentence that says so.

One correction the pass found in that file, and it matters for every future retrieval: the journal host is not blocking
the supplementary path in particular. Its robots file disallows the **whole host** for the user agents an AI
assistant's reader announces itself under, so every address there is refused, including the free full-text PDF. No
other path on that host is worth trying, and the user has to open them personally.

## 14. Answers of 12 October, 14:24

Five points the owner pressed on after the answers of 13.1 to 13.9. Each is measured by a script in
`experiments/label_review/` and nothing here changes a label, a table, a graph or a model input.

### 14.1 The binding-site comments of ChEMBL, and a correction

`experiments/label_review/chembl_binding_sites.py`, on the 222 drugs of `data/processed/evidence_full_v4`: 326
mechanism rows over 179 drugs, 23 of them with a curated `site_id` over 21 drugs and 24 with a
`binding_site_comment` over 22 drugs.

**Correction.** The pass of 12 October reported four comments carrying explicit uncertainty. There are three. The
fourth, gabapentin's, is not a hedge but a citation:

- acamprosate, GABA-A, POSITIVE MODULATOR, no `site_id`: "Likely allosteric but unclear whether benzodiazepine or
  barbiturate site involved"
- propofol, GABA-A, POSITIVE ALLOSTERIC MODULATOR, no `site_id`: the same sentence
- zolpidem, GABA-A alpha-1/beta-1/gamma-2, POSITIVE ALLOSTERIC MODULATOR, `site_id` 2619: "Not clear if allosteric,
  but looks like benzodiazepine"
- gabapentin, voltage-gated calcium channel, MODULATOR, `site_id` 2657: "alpha2delta-1 is binding site: 23836974,
  23642658" — a site stated plainly with two PubMed identifiers, not an uncertainty

What the uncertainty costs is unequal. Acamprosate and propofol carry no `site_id` at all, so they are already
outside any rule that pairs drugs by site and their hedge changes nothing. Zolpidem's does cost something, and not
because of the hedge:

**`site_id` is scoped to a target record, so it misses a site two target records share.** The 20 rows on the record
"GABA-A receptor; anion channel" split into the GABA site (2616, meprobamate), the benzodiazepine site (2617, twelve
drugs) and the barbiturate site (2618, four drugs). Zolpidem's row sits on a different record, "GABA A receptor
alpha-1/beta-1/gamma-2", with `site_id` 2619, its own number for what the comment calls the benzodiazepine site. A
rule that pairs drugs on equal `site_id` therefore does not pair zolpidem with diazepam, although flumazenil
reverses both. Guide to PHARMACOLOGY's `Receptor Site` column does not have this defect, because it holds a site
*name*: 325 human rows carry one, over 8 names, and `[3H]zolpidem` is listed under "benzodiazepine site" beside
alprazolam, clonazepam, diazepam, flunitrazepam and flumazenil. Its coverage of the study's drugs is thinner than
ChEMBL's, so the two are complementary: ChEMBL for reach, Guide to PHARMACOLOGY for a site label that crosses
records.

### 14.2 The cooperativity factor: the binary is the wrong shape, and a measured value exists for no study drug

The owner: "I don't like the 0 or 1 simplification for coopertivity factor alpha. Is there a better way that actually
uses calculated or measured values?"

The objection is right twice over, and the second reason is the stronger one.

**The binary does not span the quantity.** In the allosteric ternary complex model alpha multiplies the orthosteric
ligand's affinity while the modulator is bound: below 1 the modulator weakens the ligand, above 1 it strengthens it,
and 0 is the competitive limit where the two cannot bind together. So alpha is a positive real number and its
interesting values lie on both sides of 1. `{0, 1}` offers the competitive limit and "no interaction" and nothing
else, which leaves out every case the parameter exists for. The measured values bear this out. ChEMBL holds 350
activities of `standard_type` "Cooperativity", and they run from 0.2 to 3000 with a median of 0.995, 175 above 1 and
175 below (`experiments/label_review/cooperativity_sources.py`). A parameter whose measurements are spread
symmetrically over three orders of magnitude around 1 cannot be replaced by a choice between 0 and 1.

**But no study drug has one.** Every cooperativity-style activity in ChEMBL was fetched, five `standard_type` values
in all, 535 activities over 215 molecules, cached in `data/raw/label_review/chembl_cooperativity/`:

| `standard_type` | activities | where |
| --- | --- | --- |
| Cooperativity | 350 | human muscarinic M1 to M5 only |
| Alpha | 45 | human histamine H1 (41), rat NMDA GluN1 (4) |
| Shift | 71 | rat GABA-A |
| Dose ratio | 59 | guinea pig, mouse and rat opioid receptors |
| Fold shift | 10 | ADMET assays (9), one human |

"Schild slope", "Fold-shift" and "alpha factor" hold 0 activities in all of ChEMBL. Eight of the 535 records touch
any of the study's 223 ChEMBL molecule ids, and not one of the eight is a cooperativity:

- diazepam at rat GABA-A, "Shift" = 1.0, from inhibition of [35S]-TBPS binding to rat brain membranes;
- naltrexone, five "Dose ratio" records on mu, kappa and delta receptors in guinea pig ileum and mouse vas deferens;
- morphine, two "Dose ratio" records in guinea pig ileum after an irreversible antagonist.

The dose ratios are Gaddum relations in animal tissue, which is evidence of competition rather than a value of alpha,
and the study is restricted to human measurements. Guide to PHARMACOLOGY adds nothing: one human row in 19,594 has
"cooperativity" in its `Action comment`, for an unnamed research compound at the beta-2 adrenoceptor, and the
`Ligand Context` column, which looked like a field for assay conditions, is topological (extracellular, cytosolic,
luminal) and holds 78 values in all.

Two routes that were considered and are not recommended. Deriving alpha from the overlap of PDBe-KB residue sets
would require a function from a shared-site fraction to a cooperativity, which no measurement calibrates; it is the
same error as the occupancy threshold grid the owner rejected in 13.8, a plausible number standing in for an
unmeasured one. Fitting alpha as a parameter of the model needs a label in which two drugs at one target vary with
dose, and the study has none.

**What is recommended instead: do not carry alpha at all.** A competition statement is made only for a pair that
shares a site, where alpha is 0 by the definition of a shared site, and the strength is then the Gaddum factor
1 + [B]/K_B, which the study already has from the affinity and exposure tables. A pair at different sites on one
target gets no competition term and is reported as such. That removes the parameter rather than guessing it, and the
cost is coverage of the different-site pairs, which no source quantifies for these drugs anyway. The scoping document
should say this in place of the binary.

### 14.3 What the measured concentration costs, and whether a mixed input is sound

The owner: "Why does the concentration per target cost 67 drugs? We can still keep the drugs that don't specify and
train them the old way. Or are you saying because this allows the off targets to include additional mechanisms, which
grows the leakage group?"

Measured by `experiments/label_review/measured_occupancy_leakage.py`.

**The number is 68, not 67, and it is pure coverage.** Of the 222 drugs, 183 have an affinity at a mechanism gene,
which is all the placeholder needs. 128 have a measured unbound concentration. 115 have both. So 68 drugs have an
affinity but no concentration and lose their reading. (My message of 12 October said 67; the decision log's 68 was
right.) Nothing about off-targets or leakage is in that number.

**The leakage hypothesis is wrong, and the truth is worse.** Admitting off-targets merges the leakage groups
catastrophically, and it does so under every scheme alike:

| scheme, threshold 0.25 | off-target pairs | drugs | largest leakage group | drugs in it |
| --- | --- | --- | --- | --- |
| no off-targets (registered rule) | 0 | 0 | 241 perturbations, 14.7% | 71 of 222 |
| placeholder C = 9 K_primary | 540 | 117 | 437 perturbations, 26.7% | 209 of 222 |
| measured C at each target's site | 374 | 81 | 434 perturbations, 26.5% | 207 of 222 |
| mixed, measured where there is one | 540 | 125 | 438 perturbations, 26.8% | 209 of 222 |

So the measured concentration does not grow the leakage group: it admits fewer off-targets (374 pairs against 540)
and leaves a group two drugs smaller. What grows the group is admitting off-targets at all, which takes 203 to 209 of
the 222 drugs into one group at every threshold from 0.1 to 0.5 and under every scheme. That is the argument against
off-targets entering a registered input, and it is independent of how C is computed.

**The mixed input is not free, and the reason is the one the owner already asked to control for.** "Train them the
old way" means a unit input per seed for the drugs without a concentration, so the two groups carry input on
different scales. Over the same seeds: the 115 drugs with a measured occupancy carry a total input with median 1.00
(quartiles 0.87 and 1.97, maximum 12.7), and the 107 drugs that would keep the unit rule carry a median of 3.0
(quartiles 1 and 10, maximum 23). Three times the input at the median, and which group a drug falls in is "does this
drug have a published therapeutic range and fraction unbound", which follows how long and how widely it has been
studied. That is the input-size confound of 13.1 reintroduced through the back door, and it correlates with label
count by the same route. The input-size baseline and the strata of 13.1 would measure it rather than remove it.

There is also a hole inside the covered drugs: among the 115, the number of seeds whose gene has no affinity, and so
no occupancy, has a median of 0 and a third quartile of 1, reaching 21 for one drug. A mixed rule has to say what
those seeds carry too.

**Recommendation.** If an occupancy input is wanted, use it for every drug or for none, and take the coverage loss
openly: 115 drugs with a reading, 107 without. A mixed column trades a stated 68-drug gap for an unstated confound,
which is the worse trade for a preregistered study. The question stays the owner's; nothing is built either way.

### 14.4 Options for representing tissue type

The owner: "The tissue type of a particular mechanism matters and if that isn't represented in the graph, I can't
calculate when the tissue type is fully saturated regardless of measuring per-class spread per propagation so I would
be relegated to only the steady state measurement. Can you please look into options for tissue type representation?"

Measured by `experiments/label_review/tissue_representation_options.py` on
`data/processed/graph_full_neuronal_split_binders` (49,574 nodes: 13,793 reaction, 12,810 gene, 12,709 protein, 8,580
metabolite, 1,681 protein entity, 1 membrane potential).

**What the graph has today.** One number per gene, `brain_median_tpm_max`, on 12,460 nodes, and the boolean
`brain_expressed` derived from it. No node carries a tissue. The `compartment` column is subcellular and sits on
24,055 nodes, none of which has a gene symbol.

**What is already on disk, and what it covers.** All three sources were downloaded on 10 October and only the first
is used, collapsed to one scalar:

| source | granularity | graph gene and protein nodes covered |
| --- | --- | --- |
| GTEx v10 gene median TPM | 68 tissues, 13 of them brain regions; 59,033 genes | 25,249 of 25,519 (98.9%) |
| HPA `rna_brain_region_hpa` | 13 brain regions; 20,162 genes | 25,248 (98.9%) |
| HPA `rna_single_nuclei_cluster_type` | 34 brain cell types; 19,580 genes | 25,104 (98.4%) |
| the node descriptor table's brain cell classes | 11 classes, continuous weights | as measured in 13.8 |

Matching is by gene symbol for almost all of it: only 5,667 nodes match GTEx by Ensembl id, where 25,247 match by
symbol. So a 68-dimensional tissue vector on nearly every gene and protein node needs no new download.

**The metabolic layer can inherit one.** A reaction node has no gene of its own but 7,759 of 13,793 carry a gene
reaction rule naming their catalysing genes, and 6,996 of 8,580 metabolite nodes (81.5%) take part in at least one
reaction that has such a rule. So a tissue weight can be propagated genes to reactions to metabolites, which is what
tissue-specific extraction from a Human-GEM model does. 6,034 reaction nodes and 1,584 metabolite nodes would still
have none.

**The finding that decides the saturation question.** A tissue partition of the nodes does not exist. Of the 25,271
matched genes, the median is expressed at 1 TPM or above in **67 of the 68 tissues**; 11,376 are expressed in all 68,
73.7% in more than half and only 615 in exactly one. The largest tissue takes a median of 7.4% of a gene's total
expression, against 1.5% for an even spread, so there is specificity in degree but not in kind. This is the same
shape as the 11 brain cell classes of 13.8, now at 68 tissues: "how much of tissue T has moved" is well defined as an
expression-weighted average over all nodes, and is not well defined as a fraction of a set of nodes belonging to T.
A weighted reading is buildable; a per-tissue saturation point in the sense of "every node of this tissue is at its
ceiling" is not.

**The part that is worth building anyway, and it is not the saturation reading.** The mechanism targets are far more
tissue-specific than genes at large. Over the 148 mechanism target genes, all 148 found in GTEx, the largest tissue
takes a median of 17.0% of the gene's expression, above 25% for 38 genes and above 50% for 11; the 13 brain regions
together take a median of 47%, above half for 69 genes and below a tenth for 26. Some are nearly single-tissue:
CACNA1S 95% skeletal muscle, CACNG1 93% skeletal muscle, SLC6A3 68% substantia nigra, DRD3 61% nucleus accumbens,
GABRA6 58% cerebellar hemisphere with a brain share of 1.00. Others are spread so widely that no tissue label would
say much: COMT 3%, SIGMAR1 4%, MAOA 5%.

This bears directly on the only place a tissue label touches a number today, the site a target's concentration is
read at (13.5). That choice is the boolean `brain_expressed`, a threshold on the maximum brain median TPM. Of the
148 mechanism targets, 131 are flagged brain-expressed, and **42 of those hold under a quarter of their expression in
brain**: ADORA3, the five alpha-adrenoceptors and ADRA2C, ALDH2, BCHE, five calcium channel subunits, CACNG1, CALCRL,
CHRM3, COMT, DRD4, FAAH, GABRE, HCRTR1, HRH1, HTR1B, HTR3A, HTR4, HTR7, four potassium channel subunits, MAOA, MAOB,
PTGS1, PTGS2, SCN7A, SCN9A, SIGMAR1, SLC18A2, TRPV1. One target runs the other way, HCRTR2, not flagged yet over half
in brain. A threshold answers "is any of it in the brain" where the share answers "is this mainly a brain target",
and those differ for 42 of 148 targets. Replacing the boolean with the GTEx share would change the site for them.

**So, three options, ordered by what they cost.**

1. **A tissue share on the mechanism targets, for the site a concentration is read at.** 148 genes, data on disk,
   changes no encoder and no input; it corrects the site for up to 42 targets. The limit is that a concentration can
   only be read where a tissue has a partition coefficient, and the study has Kp,uu for brain alone, on 89 drugs. So
   the honest form is a three-way choice, brain, plasma and unknown, rather than 68 concentrations.
2. **A 68-dimensional tissue weight on every gene and protein node, propagated to reactions and metabolites.** A
   measurement, reported per propagation step, which is what 13.8 recommended at 11 classes. It is a new readout and
   not a new model, so it does not add a confirmatory variant.
3. **A tissue-specific extraction of the metabolic layer**, a different graph per tissue. This is a different study:
   it changes the node set, so every registered count, the held-out set and the leakage groups would be redrawn.
   Not recommended before the confirmatory run.

### 14.5 Enzymes: the claim is already supported, and a curated table would not be what supports it

The owner: "I can't realistically claim physiological mechanistic pathways without enzymes and without carriers. I
could probably live without carriers but a lot of very important meds act on enzymes themselves … keep thinking on
that. Even if we have to curate our own enzymes data table, I think it would be worth it but I'm willing to hear a
dissenting opinion if you have one."

Here is the dissent, and it rests on a distinction that the exchange of 12 October ran together. "Enzymes" named four
different things, and three of them are already in the study. `experiments/label_review/enzymes_in_the_graph.py`
counts each, taking an enzyme to be a gene whose reviewed UniProt entry carries an EC number (4,613 gene symbols).

1. **Enzymes as the graph's own structure.** 3,825 of the 12,810 gene nodes are enzymes (29.9%), as are 3,815 of the
   12,709 protein nodes; 2,831 gene nodes are named in a Human-GEM gene reaction rule, so they catalyse a reaction
   the graph holds; and 7,759 of the 13,793 reaction nodes name their catalysing enzymes. The metabolic layer is
   made of enzyme-catalysed reactions. There is no version of this graph without enzymes.
2. **Enzymes as drug mechanism targets.** 11 of the 148 mechanism target genes are enzymes: ABAT, ACHE, ALDH2,
   ALDH5A1, BCHE, COMT, FAAH, MAOA, MAOB, PTGS1, PTGS2. 20 of the 222 drugs act on one: acetaminophen, aspirin,
   deprenyl, diflunisal, disulfiram, donepezil, entacapone, galantamine, isocarboxazid, moclobemide, neostigmine,
   opicapone, phenelzine, pyridostigmine, rasagiline, rivastigmine, tolcapone, tranylcypromine, valproate,
   vigabatrin. The owner's "a lot of very important meds act on enzymes themselves" is right, and those drugs train
   the mechanism edges like every other drug perturbation.
3. **Enzymes as labelled gene perturbations**, which is what trains the graph around an enzyme directly: **603 of
   the 1,663 labelled gene symbols are enzymes (36.3%), and 345 of those catalyse a reaction the graph holds.** Over
   a third of the study's gene labels are enzyme perturbations.
4. **The `clears` relation**, an enzyme that metabolises a drug. `configs/drug_clearing_enzymes.csv` gives 23 edges
   over 22 drugs through four enzymes: CYP2C19, CYP2C9, CYP2D6, NAT2. All four are gene nodes and all four carry an
   EC number. **None of the four has a labelled gene perturbation of its own**, which is why 13.7 found that nothing
   trains the relation.

A curated enzyme table would add to the fourth only. The first three need nothing: 345 labelled enzyme perturbations
on the metabolic layer, 20 drugs acting on enzyme targets and 7,759 enzyme-catalysed reactions already support the
sentence "mechanistic pathways including enzymes", and they can be stated with these counts. The fourth is drug
metabolism, that is pharmacokinetics rather than pathway physiology, and curating more rows of it would not make it
trainable, because what is missing is not the enzyme list but a perturbation that moves the enzyme and a symptom
recorded against it.

**The constructive form, which costs a curation the study can do.** The fourth becomes trainable if the four
clearing genes get labelled perturbations of their own, and such a label exists in kind: a poor-metaboliser genotype
is a loss of function of CYP2D6 or CYP2C19, so a symptom reported in poor metabolisers is a gene perturbation of
sign -1 with an outcome. That is exactly what the FDA Table of Pharmacogenetic Associations records, and it is thin
(23 statements, 12 of them on the development side, 75 development pairs against the 2,048 weights of the relation in
the message-passing encoder). ClinPGx and the CPIC guidelines are the larger source of the same kind and were not
retrieved. So the recommendation is: if the owner wants the `clears` relation trained, curate **CYP and NAT gene
perturbation labels**, not a drug-clearing enzyme table. The table already exists and is not the limit.

The carrier edge, which the owner said they could live without, is in the same position for the same reason, and 13.7
holds the measurement.

## 15. Answers of 12 October, 15:30

Seven points, each measured by a script in `experiments/label_review/`. Nothing here changes a label, a table, a
graph or a model input.

### 15.1 Binding sites matched by name, over both sources

The owner: "Why can't you match on name for ChEMBL? Would it be better to replace ChEMBL with Guide to
PHARMACOLOGY's receptor site?"

Nothing stopped it. `experiments/label_review/binding_site_names.py` reads the site out of ChEMBL's
`binding_site_comment` and out of Guide to PHARMACOLOGY's `Receptor Site`, normalises both into one vocabulary of
nine site names and matches on the name. That removes the defect of 14.1 at once: zolpidem joins the fourteen other
drugs at the benzodiazepine site, where its `site_id` 2619 had kept it apart.

The second question answers itself on coverage:

| source | drug-gene-site rows | drugs | sites |
| --- | --- | --- | --- |
| ChEMBL `binding_site_comment` | 317 | 20 | 4 |
| Guide to PHARMACOLOGY `Receptor Site` | 15 | 5 | 1 |
| either | | 21 | 4 |

ChEMBL reaches four times as many of the study's drugs, so it is not replaced. The two are used together as a union,
and Guide to PHARMACOLOGY earns its place twice over: it corroborates, since 11 drug-gene-site assignments are named
by both sources and every one agrees, and it supplies a label of its own, since flunitrazepam is named at the
benzodiazepine site there and nowhere in ChEMBL's comments, which is 1 drug and 4 rows the union would otherwise
lose. The owner's point stands and the script already takes the union; my earlier description of the second source as
corroboration alone was wrong. The sites, with the study's drugs at each: benzodiazepine (alprazolam,
clobazam, clonazepam, diazepam, estazolam, flunitrazepam, flurazepam, lorazepam, midazolam, oxazepam, quazepam,
temazepam, triazolam, zolpidem, zopiclone), barbiturate (methohexital, pentobarbital, primidone, secobarbital), GABA
(meprobamate) and alpha2delta-1 (gabapentin).

Two comments yield no site, and that is the right answer rather than a gap: acamprosate's and propofol's "Likely
allosteric but unclear whether benzodiazepine or barbiturate site involved" names two sites and settles neither, so
pairing on it would be a guess. A hedge about the *mechanism* is different and keeps its site, which is why
zolpidem's "Not clear if allosteric, but looks like benzodiazepine" still counts.

The table is `configs/binding_sites.csv`.

### 15.2 Competition without a cooperativity factor

The owner, on the recommendation of 14.2: "Do that then". So the rule is settled and written here for the
amendment: **a competition statement is made only for a pair of drugs named at the same site on one target**, where
the shift in occupancy is the Gaddum factor 1 + [B]/K_B that the affinity and exposure tables already give. A pair
named at different sites gets no competition term and is reported as such. No cooperativity factor is carried,
estimated or fitted.

What that covers, over the drugs that share a mechanism gene:

| | triples (drug, drug, gene) | drug pairs |
| --- | --- | --- |
| share a mechanism gene | 9,908 | 2,241 |
| both named at the same site: competition applies | 1,184 | 111 |
| named at different sites: no competition term | 932 | 79 |
| at least one site unknown | 7,792 | 2,070 |

### 15.3 What a refusal of the Lombardo permission would cost, which is less than it looks

The owner: "Have to allow off-targets. Unless we can't without the Lombardo clearances table and they deny
permission."

**The premise is wrong in the owner's favour.** Permission governs redistribution, not use. The repository already
downloads the workbook in the build and keeps the joined table out of git, which is what the stated terms permit
(13.9); a refusal would stop the table and any derived copy being published, and would leave every occupancy the
study computes exactly where it is. Off-targets are not waiting on the authors' answer.

The dependency measured anyway, from `data/processed/exposure/drug_exposure_v4.csv`:

| | with Lombardo | with the drug labels alone |
| --- | --- | --- |
| drugs with an unbound plasma concentration | 128 | 76 |
| drugs with an unbound brain concentration | 69 | 46 |

So the table is worth 52 drugs in plasma and 23 in brain. The cheapest way to narrow that further: 33 drugs have a
therapeutic range from Schulz but no fraction unbound from any source, and the 38 that have one from a label were
read by hand from the label sentences (`experiments/read_label_protein_binding.py`), so most of those 33 are
probably readable the same way.

### 15.4 What a per-tissue saturation reading would be

The owner: "what do you mean my saturation reading doesn't survive in the strict form?"

A correction of my own wording. What 14.4 rules out is the literal reading only: "tissue T is fully saturated"
taken as "every node belonging to T is at its ceiling". There is no set of nodes that is T, because the median gene
is expressed at 1 TPM or above in 67 of GTEx's 68 tissues, so almost every node belongs to almost every tissue and
68 such curves would be near-copies of the global one.

The weighted reading is well defined and is what the owner should build:

    saturation of tissue T at step t  =  sum over nodes v of w(v, T) * x_v(t)  /  sum over nodes v of w(v, T)

with x_v(t) how far node v has moved from its unperturbed state at propagation step t, and w(v, T) the share of
v's expression that sits in T. Those curves do separate, because the weights are concentrated where membership is
not: the largest tissue takes a median 7.4 percent of a gene's expression against 1.5 percent for an even spread.
The peak per tissue is then a well-defined step and the owner's "work backwards to find the peak distribution point
for each tissue type" applies to it unchanged. How far the 68 curves separate is a measurement to make before
relying on it, the same measurement recommended in 13.8 for the 11 brain cell classes, where the median pairwise
correlation was 0.36.

The owner also accepted the narrower option as a fallback: "The only splitting out brain tissue option is a
reasonable fallback." That is option 1 of 14.4, the GTEx brain share in place of the `brain_expressed` boolean,
which would change the site for up to 42 of the 148 mechanism targets.

### 15.5 Enzymes: a correction, and where a CYP and NAT table would come from

**Correction of the owner's reading, not of the record.** "I don't see anything acting on AChE in that list" — ACHE
is in it. ACHE and BCHE are two of the 11 enzyme mechanism targets of 14.5, and five study drugs act on them:
donepezil, galantamine, neostigmine and pyridostigmine on ACHE, rivastigmine on ACHE and BCHE. Each of the five has
ACHE as its only mechanism target, so nothing dilutes them. The four-name list that holds no cholinesterase is the
`clears` relation (CYP2C19, CYP2C9, CYP2D6, NAT2), which is drug metabolism.

**A table for CYP and NAT: the edges are easy and the labels are not.** The Clinical Pharmacogenetics
Implementation Consortium publishes its database through an API at `api.cpicpgx.org`, which its robots file permits
(the web pages at `www.clinpgx.org` do not; see "Refused" below). Queried on 12 October 2026:

- `v1/pair` holds 138 gene-drug pairs for the four genes that are not marked removed: CYP2D6 79, CYP2C19 27,
  CYP2C9 25, NAT2 7, with a CPIC evidence level, a ClinPGx level, a testing category and PubMed citations.
- **56 of those pairs name a study drug, over 45 of the study's 222 drugs**, against the 23 edges over 22 drugs that
  the FDA Table of Pharmacogenetic Associations gives. A curated clearance table from this source would more than
  double the relation's edges, and with a graded evidence level per edge.
- But it carries no outcome. `v1/recommendation` holds 2,115 rows, 1,640 of them naming one of the four genes and
  1,150 of those on a study drug over 15 drugs; **none of the 1,150 names any symptom term of the study's crosswalk**.
  CPIC recommendations are dosing advice ("use standard dosing", "avoid", "consider an alternative"), not symptom
  frequencies.

So the position is sharper than it was. Curating a CYP and NAT table is worth doing and is nearly free, and it would
grow the `clears` relation from 23 edges to about 56 with evidence levels; it would not make the relation trainable,
because what is missing is a symptom recorded against a metaboliser phenotype, and the FDA table's 23 statements
remain the only source of that kind found. Training would need either primary-literature curation of
poor-metaboliser outcomes or a cohort carrying genotypes and symptoms together.

**The CPIC licence is verified and it is permissive**, which the Lombardo table is not: "All curated content
published by CPIC is available free of restriction under the CC0 1.0 Universal (CC0 1.0) Public Domain Dedication",
read in `LICENSE.md` of `github.com/cpicpgx/cpic-data` at commit `82aa2518f1051bb2db9c42c1023a9f08db5a5f80` on
12 October 2026, because the licence page on the website declines automated readers. The same file asks for
attribution to CPIC, the primary source `www.clinpgx.org`, the relevant publications, and for the URL, date accessed
and version number when content comes from the API. One thing the owner has to open personally: item 6 binds the
database and API to a further data-usage policy at `www.clinpgx.org/page/dataUsagePolicy`, which is behind the same
robots rule and was not read.

**Refused, and respected.** `www.clinpgx.org` disallows automated readers for its pages, so the CPIC licensing page
(`cpicpgx.org/?p=1245`, which redirects there), the API documentation page (`?p=2871`), the data-usage policy and the
ClinPGx downloads page were all left unread. `api.pharmgkb.org` is unreachable from this workspace (the proxy returns
502). No cache, mirror or other user agent was tried. The repository of the data model,
`github.com/cpicpgx/cpic-data`, carries agent-instruction files of its own; they were not read, since a third party's
instructions to an assistant have no standing here.

### 15.6 Placebo arm sizes, and the weight they give

The owner: "can you please look for placebo arm sizes for those specific studies and then calculate negative weight
based on that then use .5 as default for nothing found?"

Where the sizes are. SIDER gives frequencies with no arm sizes and OnSIDES v3.1.1 gives neither, so they are read
from each drug's own label, whose adverse-reaction tables head their columns "Placebo (n=385)".
`experiments/label_review/placebo_arm_sizes.py` queries openFDA, parses the table headers, falls back to the
adverse-reactions text and caches every label under `data/raw/label_review/placebo_arm_sizes/`.

The weight. With n_drug and n_placebo the effective size of a two-arm comparison is
n_effective = 1 / (1/n_drug + 1/n_placebo), which is the quantity the standard error of a difference in proportions
turns on. Then

    weight = n_effective / (n_effective + n_reference),   capped at 1.0,   and 0.5 where no size was found

with n_reference the median effective size over the pairs that have one, 214. That makes the owner's 0.5 both the
default and the weight of a comparison of typical size, so a pair with no sizes found is not an outlier: a larger
comparison earns more and a smaller one less, and nothing reaches the weight of a grade A positive.

What it gives over the 61 pairs:

| | pairs | drugs |
| --- | --- | --- |
| total | 61 | 39 |
| arm sizes from an adverse-reactions table | 13 | 6 |
| arm sizes from the adverse-reactions text | 28 | 19 |
| no arm size stated in the label | 17 | 11 |
| no United States label found | 3 | 3 (pergolide, reboxetine, rotigotine) |

41 of the 61 pairs get a measured weight and 20 take the default. The weights run from 0.057 to 0.772, median 0.500,
mean 0.467. The extremes are worth seeing, because they are what the flat 0.5 was hiding: pimozide's pairs rest on 20
placebo and 36 drug patients and earn 0.057, while fluoxetine's rest on 975 and 2,869 and earn 0.772. The table is
`configs/placebo_negative_weights.csv`, one row per pair with its arm sizes, its source and the caption of the table
the sizes came from.

This needs a flag that reads a weight per pair rather than one number, which `--placebo-negative-weight` does not
have yet; it is not built, because the owner's instruction against new pilots stands and the amendment is not
applied.

### 15.7 The target limit: one drug, not a count

The owner: "I really don't like having a target limit. Can you present another option if leakage changes are
needed?"

**What the current rule actually is, which matters.** `has_dominant_target` is an admission test: a drug with more
than three distinct ChEMBL mechanism targets is dropped from the study, not truncated to three. Its own docstring
says "Affinity margins are not yet used", so the rule is named after a dominance it does not measure. Eight drugs
are excluded by it: desflurane, enflurane, isoflurane, nefazodone, orphenadrine, sevoflurane, topiramate,
trimipramine.

`experiments/label_review/target_rule_options.py` compares the alternatives on the approved table with no limit (230
drugs), reporting the largest leakage group under the registered chained rule:

| rule | drugs admitted | largest group |
| --- | --- | --- |
| no limit | 230 | 194 drugs (84%) |
| three targets (the current rule) | 222 | 71 drugs (31%) |
| targets within 0.5 to 2.0 log units of the drug's best-bound gene | 187 | 59 to 60 drugs (26%) |
| the same pruning, every drug admitted | 230 | 171 to 190 drugs |
| only targets a curator flags as the mechanism (DrugCentral MOA, GtoPdb primary) | 213 | 170 drugs (74%) |

A measured dominance rule does beat the count on leakage, 59 drugs against 71, but it admits 35 fewer drugs, because
only 187 of the 230 have a measured affinity at a seeded gene. Pruning without an admission test keeps all 230 and
loses the split. The curator rule is the worst of both.

**But none of that is the answer, because the problem is one drug.** Removing one drug at a time from the no-limit
table and asking how large the biggest group is without it:

| drug removed | drugs the largest group loses |
| --- | --- |
| orphenadrine | 117 |
| tapentadol | 19 |
| agomelatine | 4 |
| topiramate, levetiracetam, fenfluramine, betahistine | 2 each |

With **orphenadrine alone set aside, and no limit on targets at all, the largest group holds 77 drugs** — against 71
under the three-target rule, which excludes eight drugs to get there. Setting aside tapentadol and agomelatine as
well changes nothing further; a fourth drug takes it to 75.

Why orphenadrine. It carries 18 target genes: the NMDA receptor subunits GRIN1, GRIN2A to GRIN2D and GRIN3A, ten
sodium channel subunits, HRH1 and SLC6A2. The NMDA and sodium-channel block and the monoamine block are otherwise
separate, and orphenadrine is in both. It holds 6 evidence rows over 6 symptoms, so setting it aside costs 6 rows
where the count rule costs eight drugs.

**The option, then, stated so that it can be registered before anything is run.** No limit on a drug's targets. A
drug is set aside when its target set joins two leakage blocks that are otherwise separate, which is measured on the
evidence table by removing each drug in turn, and the drugs set aside are named in the registration with their
measured effect. On the current table that rule names orphenadrine and nothing else. It is a rule about the
*structure of the split* rather than about pharmacology, which is the honest way to describe what the three-target
count was doing anyway, and it keeps 229 drugs instead of 222.

Two things the owner should weigh against it. The rule is defined by its effect on the split, so it has to be fixed
and published before any model is run, or it becomes a choice made on results. And 77 is worse than 71: the question
is whether seven more drugs are worth six more drugs in the largest group.

### 15.8 Enzyme descriptor columns, and the enzyme-targeting drugs

The owner: "Are there enzyme descriptor columns? If so, how many? I'll probably want the 11 enzyme targeting drugs in
the training actually even though it's not much training data."

**There are eight.** The node descriptor table `full_neuronal_split_descriptors_brain_expression.parquet` holds 138
columns over the 49,574 nodes, and eight of them are enzymatic: `reaction_has_ec` and `reaction_ec_class_1` to
`reaction_ec_class_7`, the seven top-level Enzyme Commission classes. 5,780 of the 13,793 reaction nodes carry an EC
number, split oxidoreductases 1,796, transferases 1,990, hydrolases 1,225, lyases 371, isomerases 145, ligases 341
and translocases 155. The other descriptor groups are 66 protein columns, 35 reaction columns in all, 27 gene and 10
metabolite.

So the model already sees what kind of enzyme catalyses each reaction, as one of seven indicators plus a presence
flag. What it does not see is an enzyme's identity beyond its protein descriptor, and the EC class sits on the
reaction rather than on the gene.

**The enzyme-targeting drugs are already in the training set.** The 11 of 14.5 are target genes, not drugs; the drugs
that act on them are 20, and nothing excludes any of them. They are ordinary drug perturbations: acetaminophen,
aspirin, deprenyl, diflunisal, disulfiram, donepezil, entacapone, galantamine, isocarboxazid, moclobemide,
neostigmine, opicapone, phenelzine, pyridostigmine, rasagiline, rivastigmine, tolcapone, tranylcypromine, valproate
and vigabatrin, and they train the mechanism edges like every other drug. Nothing has to be added for them. If the
owner meant the 23 enzyme *statements* of the FDA pharmacogenetic table, that is the separate decision of 13.7,
where they are reported as checks and do not train.

### 15.9 The per-tissue saturation reading, built

The owner: "For saturation, sure that works. Do it." Built as `experiments/measure_tissue_saturation.py`, reported in
`docs/tissue_saturation.md`. It is a structural measurement with every relation's gain at 1, because the gains are
learned and no model has been trained on this table, so peak steps read off untrained gains would measure the
initialisation.

Weights, which is where the coverage sits: a gene or protein node takes its gene's share of its own GTEx median
expression per tissue (25,180 nodes), a reaction node the mean over the genes of its Human-GEM reaction rule (7,755),
a metabolite node the mean over the reactions it touches (7,006). 9,633 nodes carry no weight and enter no tissue's
mean.

**Which reading has a peak.** Three were computed and only one is informative. Under the registered recurrence the
saturation *level* rises monotonically to a fixed point, so every tissue "peaks" at the last step computed and the
curves correlate at 0.998; that is the dynamics, not a finding. Under an impulse with a mean-aggregating adjacency
the field contracts from the first step, so 67 of 68 tissues peak at step 0. The quantity that does have a peak under
the dynamics the study uses is the **increment**, how much of a tissue fills at each step.

**What it shows**, over the 217 drug perturbations with 24 steps at the registered damping of 0.5:

- the step of fastest filling runs from 1 to 11 with a median of 2;
- the normalised curves separate, though not sharply: median pairwise correlation 0.901, against 0.985 for an
  impulse and effectively 1 for the level curves;
- the order is physiological. The brain tissues fill first (amygdala, frontal cortex BA9, cortex and cerebellum at
  step 1), then kidney cortex, liver and skin at 6 and 7, and whole blood at 10 with EBV-transformed lymphocytes at
  11;
- 66 of the 68 tissues fill fastest within the registered 8 propagation steps; only whole blood and lymphocytes do
  not. **But the level is not settled there**: at step 8 a tissue has reached a median of 0.727 of its settled level,
  the lowest being whole blood at 0.393 and the highest 0.953. So the window is not short of the fastest step, it is
  short of the steady state, which is the concern recorded in the architecture review.

**A correction of the first run of this measurement, made the same day.** It gave every relation a gain of 1. With an
adjacency whose rows sum to one that makes the transition non-contracting, so the iteration has no fixed point and
grows without limit, and the peak steps it produced (1 to 20, 26 tissues past step 8, correlation 0.183) were partly
reading the divergence. The gain is now the encoder's contraction bound of 0.9, which is the fastest spread a
registered model can have and does converge. The ordering survived the correction; the spread of peak steps and the
separation of the curves did not.

Nothing is changed by this: it is a measurement, and whether the propagation window moves is a registered decision
the owner has not made.

## 16. Answers of 12 October, 16:00

### 16.1 The propagation window: what the record says

The owner: "I also thought we did away with only having 8 propagation steps, opting instead for convergence as steady
state reading."

The record does not carry that decision. The decision log for 10 October 2026 holds it as **"Open with the user, not
built"**, from the exchange "Why aren't we doing message passing in a way that carries the signal until all sink
nodes are hit?" and "wouldn't convergence be preferred for physiological correctness?". I agreed there that
convergence is the better target, because the labels describe conditions that stay on, and the probes recorded what
it would need: the perturbation held on at every round, since the encoder gives it once and a stable shared layer
then forgets it (norm 0.15 at round 8 against 2e-6 at round 90, while a held one settles at 3.85 with all 16
perturbations settled by a median of round 33), and stability by construction, since at the registered scale both
encoders grow without limit. It was proposed as a **third encoder** — held perturbation, shared relation laws,
time-scale groups, a damped and bounded update, iteration to tolerance — and the row ends "the user's decision
whether to build it and whether beside or in place of message passing". Nothing was built, and both registered
encoders still run a fixed number of steps: message passing 3 edges, the linear response 8.

Two numbers that look contradictory and are not. That same row recorded the linear response at 8 steps as "within
0.14 percent of its fixed point at the median", and 15.9 reports a tissue at a median of 0.727 of its settled level
at step 8. The first is with the encoder's own gains, which sit well below the bound; the second is at the
contraction bound of 0.9, the fastest spread a registered model may have. How short 8 steps is depends entirely on
the gains, which is why 16.3 matters.

### 16.2 Reopening 13.7: what training the enzyme statements would take

The owner: "Yes, let's reopen 13.7."

**A correction of my own analysis first.** 13.7 said there was "not enough to train on either" encoder. That is wrong
for one of them, and the difference is large enough to change the answer.

| encoder | parameters the `clears` relation owns | development pairs per parameter |
| --- | --- | --- |
| message passing (`node_state_dim` 32, **3 layers**, separate weights per layer) | **3,072** | 0.024 |
| linear response (`propagation_channels` 4, one gain per channel) | **4** | **18.8** |

(Corrected on the owner's challenge: the registered encoder has three message-passing layers, not two. The weight
tensor is `[layers, relations, 32, 32]`, so a relation owns 3 x 32 x 32 = 3,072 weights. lockbox_v1 had two layers
and lockbox_v2 has three; I had carried the older figure. The conclusion is unchanged and the ratio is worse.)

There are 23 enzyme statements over 22 drugs, 12 of them on the development side with 75 development pairs. Against
3,072 weights that is hopeless and the earlier conclusion stands. Against four bounded gains it is thin but ordinary:
the linear-response encoder's gain for a signed relation is `sigmoid(...)` per channel, four numbers in (0, 0.9), and
75 labelled pairs can identify four bounded parameters.

So reopening has a definite shape rather than a yes or no:

1. **What must be built.** The combined perturbation type, a drug and a gene perturbation carried together in one
   example, which rows 4 to 6 of section 8 named and which nothing in the trainer has. Without it the statements
   cannot enter the loss at all, whatever the parameter count.
2. **Where it can train.** The linear-response encoder only. Training the same statements in message passing would
   fit 2,048 weights on 75 pairs.
3. **What that costs.** The two confirmatory models would then differ in what they are trained on, which is a design
   asymmetry the owner has been avoiding ("I don't want to add extra confirmatory model variations because that
   starts increasing probability of winning by luck"). It is also a change to a registered model, so it belongs in
   the amendment and not in a commit.
4. **What would make it stronger, and is nearly free.** The relation currently has 23 edges from the FDA table. CPIC
   gives 56 pairs on study drugs over 45 drugs for the same four genes (15.5), each with an evidence level and
   citations, under a verified CC0 licence. More edges do not add labels, but they give the same four gains more
   structure to act through, and the edge table is the part that can be built now without touching a model.
5. **What stays true either way.** As *checks*, the carrier, displacement and enzyme kinds still test nothing while
   no label varies those relations, because the check reads an untrained relation. Training the enzyme statements
   would make the enzyme checks meaningful and would leave the carrier checks exactly as they are, since no label
   varies a carrier.

Recommended, and the owner's to decide: build the combined perturbation type and the CPIC edge table, hold the
training decision until the owner has seen what a development run on 12 statements does, and keep the two
confirmatory models symmetric unless the owner accepts the asymmetry knowingly.

### 16.3 Gains: no source has them, and what exists instead

The owner: "Can you find gain numbers to train in?"

**No source tabulates a per-relation gain, and the reason is structural rather than a gap in the databases.** The
model's gain is one number per relation per channel over 20 relations, not a number per edge; it is a property of the
model's own parameterisation, not a measured constant of biology. Nothing measures "how much an activation edge
transmits on average", because that quantity only exists inside this model.

What does exist falls into three kinds, and only the second is the right kind.

**1. Per-edge confidence, which is the wrong kind.** SIGNOR carries a score per interaction, 0.2 to 0.981, over
43,616 human rows; 21,180 are protein to protein and 15,608 of those are signed. Against the confirmatory graph it
covers **7,640 of the 69,740 `activates` edges (11.0 percent) and 4,029 of the 18,157 `inhibits` edges (22.2
percent)** with a score of the same sign. OmniPath, already on disk, carries `curation_effort` and consensus flags,
and the CollecTRI table as downloaded carries no weight at all. Every one of these is a confidence: how much evidence
the curators found, not how much signal passes. Using a confidence as a magnitude is the error the owner rejected
twice already, in the occupancy placeholder and in the threshold grid, and I am not going to recommend it a third
time.

*Correction appended 16 October 2026 (decision 9.57): the two rulings named here rejected a placeholder magnitude and an arbitrary threshold grid, not evidence strength as a prior on an edge; the owner never ruled against the latter and has asked for it. The sentence above is left as written.*

**2. Per-edge measured effect sizes, which is the right kind and is out of reach today.** A transcription factor
knocked down, with the log fold change of each target, is a measured transmission magnitude for
`regulates_transcription_of`; the same for a perturbation compendium over signalling edges. The two sources are
KnockTF 2.0 and LINCS L1000, and all three addresses tried refuse automated readers:
`bio.liclab.net/KnockTFv2` serves no robots file at all, which this project's reader takes as a refusal, and
`clue.io/data/CMap2020` and the GEO series directory for GSE92742 both disallow it. Recorded, respected and left for
the owner to open. If one of them is retrieved, the per-relation gain it would justify is an aggregate over edges,
and an aggregate is what the model wants, so this is the route worth the owner's time.

*Added 28 December 2026 (decision 9.193): the ruling of 26 October 2026 on a data file its provider published for
download came two weeks after this reading, and the owner has now ruled that it reopens LINCS's own files as a direct
route. A script may fetch a named LINCS file whose download address the provider published, pinned by SHA-256 and with
the exception named beside the fetch, so GEO's published supplementary files for GSE92742 are fetchable. Reading or
crawling either site's pages, and anything behind a clue.io account, stay refusals as recorded above. KnockTF 2.0 was
not ruled on and is not assumed: `bio.liclab.net/KnockTFv2` serving no robots file at all is a different case.*

**3. Theory, which gives a constraint rather than a value.** For the metabolic relations the quantity that
corresponds to a gain is a flux control coefficient, and metabolic control analysis gives the summation theorem:
over an enzyme set the control coefficients sum to one. That is a constraint on the gains rather than a number to
look up, and it is the kind of thing the study already does elsewhere through the contraction bound. For `encodes`
the measured analogue is the genome-wide ratio of protein to messenger RNA, which is published and would give that
one relation an initialisation.

**What I would do instead of looking for gains.** The gains are four numbers per relation in the linear-response
encoder, 80 in all, and they are what the development runs are for. If the worry is that the development labels
under-determine them, the useful moves are to constrain rather than to import: keep the contraction bound, add the
summation constraint on the metabolic relations if it is wanted, and note in the amendment that the gains are fitted
and not measured. If per-edge weights are wanted, that is a different model — an edge-weighted propagation rather
than a relation-gain one — and a registered change rather than an initialisation.

**Licence, verified.** "SIGNOR 4.0 is licensed under Creative Commons Attribution 4.0 International"
(`signor.uniroma2.it/documentation`, read 12 October 2026). Nothing from SIGNOR is used by any build; it was read to
measure the coverage above.

## 17. Answers of 12 October, 16:26

### 17.1 Two corrections the owner caught

**The message-passing encoder has three layers, not two.** `num_message_passing_layers` is 3 and the weight tensor is
`[layers, relations, node_state_dim, node_state_dim]`, so a relation owns 3 x 32 x 32 = 3,072 weights, not the 2,048
I wrote in 16.2. The architecture review already recorded it as "Message passing stops at 3 edges. Three layers,
separate weights per layer", and `configs` moved from two layers under lockbox_v1 to three under lockbox_v2. I was
carrying the v1 figure. 16.2 is corrected; its conclusion is unchanged and the ratio against 75 development pairs is
worse, 0.024 pairs per parameter rather than 0.04.

**The propagation channels are not the descriptors.** The owner: "for the clears relation, shouldn't there only be 8
channels since there are only 8 enzyme descriptors?" They are different things that never meet.

- `propagation_channels` is 4 by default and is a property of the linear-response encoder, shared by every relation.
  The channels are time scales: each carries its own per-relation gain so the response settles at different rates,
  and a linear map expands them to the `node_state_dim` channels the heads read. The number 4 has nothing to do with
  any descriptor and does not vary by relation, so `clears` owns four gains because the encoder propagates four
  channels.
- The eight enzyme descriptors are node features. They enter through the descriptor projection into the node state,
  not through the propagation at all.
- And they are not even present at a `clears` edge. Measured: the EC descriptors are non-zero on 5,780 nodes and
  **every one of them is a reaction node**. A `clears` edge runs from an enzyme's gene node to a drug entry node, and
  none of CYP2D6, CYP2C19, CYP2C9 or NAT2 carries a non-zero EC descriptor on its gene or protein node.

### 17.2 Convergence in place of 8 steps

The owner: "Don't make it a third encoder. Use the convergence instead of 8 steps. 8 steps is arbitrary, not
physiological."

**For the linear response this is a change of stopping rule, not a new encoder**, because the encoder already has the
two properties convergence needs. It holds the perturbation on at every step, since the recurrence adds the sustained
input each round, and its gains are bounded by the contraction, so the transition is a contraction and a fixed point
exists. Iterating to a tolerance is then a one-line change to the loop.

What it costs, measured by `experiments/measure_propagation_convergence.py` over the 217 drug perturbations at the
registered damping of 0.5, with every relation given the same gain:

| gain | steps to a relative change below 1e-2 | below 1e-3 | below 1e-4 | field at 8 steps, by norm, over the settled field |
| --- | --- | --- | --- | --- |
| 0.9, the contraction bound | 10 | 23 | 45 | 0.993 |
| 0.7 | 7 | 14 | 22 | 0.999 |
| 0.5 | 5 | 11 | 16 | 1.000 |
| 0.3 | 3 | 8 | 12 | 1.000 |

So the honest cost is three to six times the propagation of a forward pass at the bound, and less at the gains a
trained model is likely to hold.

**The owner's objection is right, and the norm is what hides it.** At 8 steps the field is 99.3 percent of the
settled field *by norm*, which is the figure recorded on 10 October and which makes 8 steps look sufficient. By
distribution it is not: against a field run to 200 steps, a tissue has reached a median of **0.631** of its settled
saturation at step 8, the lowest being whole blood at 0.287 and the highest 0.934 (15.9, rerun against a settled
reference; the earlier 0.727 used a 24-step reference that was not itself settled). The norm is carried by the large
values near the seeds, which settle immediately; the far field, which is where a claim about pathway reach lives, is
between a quarter and two thirds of the way there. Both numbers are correct and they answer different questions,
and the question this study asks is the second one.

**For message passing it is not a stopping rule, and this is where "don't make it a third encoder" has to be
spent.** That encoder writes the perturbation once into the initial state and gives every layer its own weights, so
there is nothing to iterate: more rounds means more parameters. Each layer is `relations x 32 x 32`, which at 20
relations is 20,480 weights, so running to a depth that reaches the far field would multiply the parameter count
against 2,975 labelled pairs. Convergence there needs the perturbation held on and the weights shared across rounds,
which is what the owner proposed on 10 October themself: "something more creative like making a schema that reuses
some params across layers and not others or having multiple layer param sets that get collated".

So the instruction can be met without a third encoder, by changing the two that exist rather than adding one:

1. **Linear response**: iterate to a tolerance in place of 8 steps. The tolerance is the registered quantity and the
   step count follows from the learned gains. 1e-3 is the defensible choice, costing 23 steps at the bound.
2. **Message passing**: hold the perturbation on at every round, share the relation weights across rounds, and
   iterate to the same tolerance with the same bounded update. This keeps the parameter count at one layer's worth
   and makes depth free, and it replaces the registered message-passing encoder rather than joining it, so there are
   still two confirmatory models.

Both are changes to registered models, so both belong in the amendment and neither is applied. Two things the owner
should weigh. The second changes what message passing *is*: shared weights across rounds is a different hypothesis
class from three independent layers, and the head choice and stopping rule were selected on the current one, so the
development runs that chose them would have to be redone. And a convergent model has no "3 edges" story, so the
disclosure in the preregistration about reach would be rewritten rather than amended.

## 18. The message-passing encoder's parameter count, and whether to keep it

The owner, 12 October 2026: "there's gotta be a way to parameterize that up-projection so that it doesn't require
that many params. Otherwise, I think I'm gonna drop the MP encoder variant because its just getting too parameter
hungry."

**The instinct is right and the number is 14 to 1.** `experiments/count_encoder_parameters.py`, on the confirmatory
graph's 20 relations with the registered node state of 32, three layers and four propagation channels, against the
2,975 kept pairs:

| encoder | parameters | per labelled pair | where they are |
| --- | --- | --- | --- |
| message passing | 69,184 | 23.3 | relation transforms 61,440 (89 percent) |
| linear response | 4,816 | 1.6 | the shared feature projection 4,448 (92 percent); relation gains are 80 |

Almost all of the difference is one tensor, `[layers, relations, 32, 32]`. The linear response spends nearly nothing
on relations: 80 numbers, four per relation.

**There is a standard way to parameterise it down, and it is the method the architecture was named for.**
Schlichtkrull et al. 2018 introduced basis decomposition for exactly this problem, a relational graph network whose
parameters grow with the number of relations. Each relation's matrix becomes a mixture of B shared bases,
W_r = sum_b a_rb V_b, so the bases carry the capacity and a relation owns only its B coefficients. Priced on this
graph, with the matrices also shared across layers, which convergence needs anyway (17.2):

| scheme | relation transforms | one relation owns | per labelled pair |
| --- | --- | --- | --- |
| registered: a full matrix per relation per layer | 61,440 | 3,072 | 20.65 |
| the same matrices shared across layers | 20,480 | 1,024 | 6.88 |
| **basis decomposition, 4 bases, shared across layers** | **4,176** | **4** | **1.40** |
| basis decomposition, 8 bases | 8,352 | 8 | 2.81 |
| block diagonal, 4 blocks | 5,120 | 256 | 1.72 |
| diagonal, shared across layers | 640 | 32 | 0.22 |

Basis decomposition at four bases cuts the relation transforms by a factor of 15 and brings the whole encoder to
about 9,800 parameters, 3.3 per labelled pair, against the linear response's 1.6. Two further things fall out of it:

- **It removes the asymmetry of 16.2.** Under four bases the `clears` relation owns four coefficients, the same count
  as the linear-response gain. The enzyme statements would then be as trainable in message passing as in the linear
  response, and the reason for training them in one model only disappears.
- **It is defensible in a preregistration**, being a published method for this exact problem rather than a choice
  made to fit this dataset.

**Where the spectrum ends matters for whether two models are worth running.** The last row is not a reduction of
message passing, it is a change of identity: a diagonal relation weight at 32 channels *is* one gain per relation per
channel, which is what the linear-response encoder already does. Shrink that far and the two confirmatory models
differ only in the nonlinearity and in the sign treatment. That is not necessarily bad — a pair of models that differ
in one thing is a sharper comparison than a pair that differ in a dozen, and the registered choice was "Linear + one
nonlinear" — but it should be chosen knowingly rather than arrived at by shrinking.

**If the owner drops message passing instead.** What is lost is the only nonlinear model, so nothing in the study
tests whether nonlinearity matters, and the owner's own choice of 10 October of one linear and one nonlinear model is
abandoned. What is gained is half the compute and no architecture-selection surface; the multiplicity itself is
already controlled by the one-sided sequence of H1 then H2, so two models were never needed for rigour. Dropping it
is a defensible study, and a smaller one.

**Recommended, and the owner's to decide.** Basis decomposition at four bases with the matrices shared across layers.
It answers the parameter objection, it is what convergence needs anyway, it removes the enzyme asymmetry and it keeps
a nonlinear arm. Two costs to weigh: it is a registered change, so the head choice and the stopping rule would have
to be selected again on development runs, which the instruction "No new pilots yet" currently blocks; and basis
decomposition assumes the relations share a low-dimensional space of transforms, which is an assumption about
capacity that the development runs have to test. (The reason first given here, that `activates` and `inhibits`
plausibly differ mainly by sign, was withdrawn on the owner's challenge; see 19.3, which gives the argument that does
hold.)

A fourth option, not recommended on its own: halve the node state from 32 to 16, which quarters the relation
transforms to 15,360. It costs capacity everywhere, including in the heads, where the parameters are not the problem.

## 19. Answers of 12 October, 16:51

### 19.1 Two things I said would need redoing, and neither does

**The head choice is settled and I should not have reopened it.** The owner: "Head choice is never recoded. Only the
noisy or is defensible for mechanistic pathways due to the stoichiometric requirements of the graph." The decision
log for 8 October 2026 records exactly that: "Sigmoid head dropped from the confirmatory family: the noisy-OR head of
each encoder is tested", with the reason given as "only the noisy-OR head has modules to read as pathways". So both
confirmatory models already use the noisy-OR head, the four-model family of the preregistration is down to two, and
there is no head choice left for a change of encoder to invalidate. My statement in 17.2 and 18 that it would have to
be selected again was wrong.

**The training stopping rule is a rule, not a fitted value.** The preregistration fixes it: validation loss with
patience 8, at most 60 epochs. Those numbers were set in advance and are not read off a development run, so a change
of encoder does not invalidate them. A smaller model will stop at a different epoch, which is an outcome and not a
parameter. The owner's reading — "Oh you're just saying the max number of steps needs recalculated?" — is nearly
right, with one distinction: the 60-epoch cap does not need recalculating either. What changes is the **propagation**
budget, which under 17.2 stops being a step count at all and becomes a tolerance, and the step count then follows
from the learned gains rather than being registered.

So the cost of changing the encoder is development runs for their own sake, not for re-selecting a head or a stopping
rule.

### 19.2 One layer, repeated: yes, with one requirement

The owner: "use the 4 bases and I think just the 1 layer, repeated. Does the one repeated layer make sense to do?"

It does, and it is the same object as the convergence of 17.2 rather than a second change. A single set of relation
transforms applied repeatedly is a fixed-point iteration, h <- f(h, u) until the change falls below a tolerance,
which is what a steady-state reading means. Three things follow.

**The parameter count stops growing with reach.** At four bases shared across the rounds the relation transforms are
4,176 whatever the depth, so there is no longer a trade between how far a perturbation travels and how many
parameters the model holds. That is the whole of the owner's objection answered: depth becomes free.

**It needs an explicit contraction bound, and this is the one requirement.** A linear iteration converges when the
transition's spectral radius is below one, which is what the linear-response encoder's contraction of 0.9 already
buys it. With a nonlinearity the same argument works only if the activation is non-expansive, which tanh, ReLU and
the sigmoid all are, and if the linear part is a contraction. Under basis decomposition the linear part is
sum_b a_rb V_b, so the bound has to be placed on the bases and the coefficients together — normalising each basis and
bounding the coefficients is the direct way, and it is the same device the codebase already uses for the gains. Built
without that bound, a weight-tied iteration can diverge or oscillate, and the 10 October probe recorded that at the
registered scale both encoders grow without limit, which is what that failure looks like. This belongs in the
amendment as a stated constraint, not as an implementation detail.

**What is lost is depth-specialised transforms, and it is a real loss.** With three independent layers the model can
use the first round for one kind of step and later rounds for another, and the architecture review records that it
does: "A knockout spends one layer on gene to protein, so it reaches 2 edges past its protein". A repeated layer
applies the same transform at every round, so that specialisation is not available; gene-to-protein and
signalling-to-signalling steps must share one transform per relation. Whether it matters is empirical and would show
in a development run. It is worth naming, because it is the one thing the registered encoder can do that the
repeated one cannot.

The family is a recognised one — weight-tied layers run to a fixed point, with the gradient taken through the last
rounds or through the fixed point itself. The canonical references could not be verified from this workspace: the
arXiv API is unreachable through the proxy and Crossref does not hold the conference records, so none is cited here
rather than cited from memory. The owner should add them.

### 19.3 The activates and inhibits assumption, withdrawn

The owner: "I don't think I agree that activates and inhibits should mainly differ by sign. Double check your
assumptions there."

**The objection is right and the sentence should not have been written.** Three reasons, in increasing order of how
badly it was wrong.

1. Mechanistically they are not negatives of one another. Activation and inhibition proceed by different mechanisms
   — phosphorylation at an activating against an inhibitory site, proteolysis, sequestration, competitive
   displacement, degradation — and their kinetics are asymmetric, since inhibition is bounded below by the absence of
   the target and saturates there while activation is not bounded in the same way.
2. The model cannot express the claim anyway. The architecture review records that the message-passing encoder
   "reads no edge sign and treats the perturbation's sign as a feature", so `activates` and `inhibits` are two
   relations with two independent matrices and nothing in that encoder relates them by negation.
3. The claim is not what basis decomposition assumes. Basis decomposition says the 20 relation matrices lie near a
   four-dimensional subspace of the 1,024-dimensional space of 32 by 32 matrices. Whether any two of them are
   negatives of each other has no bearing on whether four bases span the set. I offered a physiological-sounding
   reason for a purely numerical constraint, which is the kind of dressing this project exists to avoid.

**The argument that does hold is about data support, not physiology.** A full matrix gives every relation 1,024
parameters per layer whatever its size, and the relations are nothing like equal:

| | relations | edges |
| --- | --- | --- |
| relations with more edges than 1,024 | 9 | 278,386 |
| relations with fewer edges than 1,024 | **11** | **1,398** |

Eleven of the twenty relations have fewer edges in the entire graph than the parameters a full matrix would give
them: `changes_membrane_potential` 405, `changes_ion_pool` 395, `changes_redox_pool` 324, `regulates_release` 89,
`cofactor_of` 83, `oxidatively_modifies` 41, `produces_oxidant` 28, `redox_capacity` 19, `voltage_gates` 7,
`driving_force` 4 and `catalyzes_reverse_transport` 3. That last one owns 3,072 parameters under the registered
encoder and has three edges. Three relations carry 53.2 percent of all edges.

So the case for basis decomposition is that the registered parameterisation spends capacity in inverse proportion to
the evidence: the relations that could support a free matrix are a minority, and the rest are given one anyway. Under
four bases every relation owns four coefficients, which is proportionate to what the small ones can identify and is a
constraint on the large ones that the development runs will show the cost of. **B is a capacity knob and should be
chosen like one**: compare 2, 4, 8 and the full matrix on development folds and read the underfitting. If the
relations genuinely need distinct transforms, too small a B shows as underfitting, which is testable rather than
assumed in either direction.

## 20. Answers of 12 October, 17:09

### 20.1 Depth specialisation: the owner is right, and I over-weighted it

"Why does it need to specialize per depth? I thought there was separate matrices per relation type even if the bases
are shared."

The second sentence is correct and the two axes are independent. Basis decomposition acts on the **relation** axis:
with four shared bases there are still 20 distinct relation matrices, each a different mixture. Weight tying acts on
the **depth** axis: the same 20 matrices are applied at every round rather than three different sets of 20. Repeating
the layer therefore costs nothing per relation; it costs only the ability for round 1 to use a different `encodes`
matrix from round 2.

And on the first question: it does not need to. I listed depth specialisation as a loss without asking whether it is
a capability worth having, and it mostly is not. The law of a relation should not depend on how many edges a signal
has already crossed — `encodes` means the same thing at round 1 and round 5 — so a transform that varies with hop
count is a fitting convenience rather than a physiological one. The argument for keeping it is raw capacity, and at
2,975 labelled pairs capacity is the thing in short supply. The example I gave, that a knockout spends its first
layer on gene to protein, is not an argument either: with a repeated layer the `encodes` relation still has its own
matrix and still fires at round 1, it simply fires with the same matrix again later, which is what a physiological
law does. **Withdrawn as a cost.**

### 20.2 The message-passing encoder does not read edge signs, and this is a real defect

"Why would MP not read the edge sign?! That seems like a bug..."

**Verified in the code, not from the review.** `RelationalMessagePassingEncoder.build_relation_adjacencies` sets
every entry of every relation's adjacency to `1.0 / in_degree[destination]`, a positive number, and the constructor
takes no edge sign for ordinary relations: `entry_edge_sign` exists and applies to the drug entry edges alone. The
linear-response encoder is passed `data.edge_sign` and uses it. So the two registered encoders differ here, and the
message-passing one discards the sign of every ordinary graph edge.

**How much that costs, measured.** For a relation whose sign never varies, nothing is lost: the relation index
carries the sign and the relation's own matrix can learn to negate. That covers 12 relations and 236,881 edges,
`activates` at +1 and `inhibits` at -1 among them. The loss is confined to the 8 relations whose sign varies within
the relation:

| relation | edges | of which negative |
| --- | --- | --- |
| `regulates_transcription_of` | 41,638 | **7,087** |
| `changes_membrane_potential` | 405 | 52 |
| `changes_ion_pool` | 395 | 36 |
| `changes_redox_pool` | 324 | 49 |
| `regulates_release` | 89 | 65 |
| `oxidatively_modifies` | 41 | 28 |
| `voltage_gates` | 7 | 2 |
| `driving_force` | 4 | 2 |
| total | 42,903 (15.3 percent of all edges) | **7,321** |

So the encoder models 7,087 transcriptional repressions identically to activations of transcription. For a study
whose claim is mechanistic, a repressor read as an activator is not a small thing, and it is concentrated in the
second largest relation in the graph.

**It is not newly found, and it was not acted on.** The architecture review of 10 October listed it among the points
most likely to differ from the owner's expectation: "message passing reads no edge sign and treats the perturbation's
sign as a feature". It was reported and left, and I repeated it in 19.3 as though it were a settled design choice
rather than an open defect. It is the owner's call whether it was ever a choice.

**The fix is one line and costs no parameters**: make the adjacency value `sign / in_degree[destination]` instead of
`1 / in_degree[destination]`, which is what the linear-response encoder effectively does. One consequence to state in
the amendment rather than discover later: with signs in the values, the in-degree mean can cancel, so a node with one
activator and one repressor of equal weight receives zero. That is arguably correct and it is a change in behaviour,
so it belongs in the amendment with the rest. It is a registered change either way.

### 20.3 Shared bases assume too much, and per-relation rank does not

"Why wouldn't we just use 4 unique bases per matrix? Assuming that all relation types are close to the same 4d
manifold is insane..."

The objection holds. Basis decomposition asserts that all 20 relation matrices lie near one four-dimensional
subspace, which is an assumption across relations that nothing here tests, and I offered it as a default without
saying so plainly. What the owner describes — each relation with its own four bases — is a per-relation low-rank
factorisation, W_r = U_r V_r transposed with U_r and V_r of shape [32, 4]. It assumes only that each relation's
transform is low rank, which is an assumption inside a relation and not across them, and it costs almost the same:

| scheme | total | one relation owns | per labelled pair | what it assumes |
| --- | --- | --- | --- | --- |
| full matrices, shared across layers | 20,480 | 1,024 | 6.88 | nothing |
| **per-relation low rank 4** | **5,120** | **256** | **1.72** | each transform is low rank |
| per-relation low rank 2 | 2,560 | 128 | 0.86 | the same, more strongly |
| per-relation low rank 8 | 10,240 | 512 | 3.44 | the same, more weakly |
| shared basis, 4 bases | 4,176 | 4 | 1.40 | all 20 lie near one 4-d subspace |

Per-relation rank 4 costs 5,120 against the shared basis's 4,176. For a thousand parameters it drops an assumption
across 20 relations. That is the better default and the owner should have it.

**One thing the shared basis did better, and how to keep it.** Under a shared basis a relation with 3 edges owns 4
parameters, which is proportionate; under a flat per-relation rank 4 it owns 256, which is the over-parameterisation
of 19.3 in a milder form. The fix is to let the rank follow the evidence rather than be flat.
`experiments/count_encoder_parameters.py` prices one such scheme, rank 8 above 10,000 edges, 4 above 1,000, 2 above
100 and 1 below:

| tier | relations | rank | parameters each |
| --- | --- | --- | --- |
| above 10,000 edges | 8 (`activates`, `regulates_transcription_of`, `product_of`, `substrate_of`, `binds`, `catalyzed_by`, `inhibits`, `encodes`) | 8 | 512 |
| 1,000 to 10,000 | 1 (`member_of`) | 4 | 256 |
| 100 to 1,000 | 3 (the three pool relations) | 2 | 128 |
| below 100 | 8 | 1 | 64 |

**5,248 parameters in all, 1.76 per labelled pair** — the same budget as a flat rank 4, spent where the evidence is.
Even this is generous at the bottom: 64 parameters for `catalyzes_reverse_transport`'s 3 edges is still more than
those edges can identify, so the lowest tier should probably be diagonal (32 parameters) or a single gain per
channel, which is what the linear-response encoder gives every relation.

**Recommended, replacing the four shared bases in the amendment draft**: a per-relation low-rank factorisation with
the rank set by the relation's edge count, the tiers named in the registration, and the bottom tier diagonal. It
answers the parameter objection as well as the shared basis does, it assumes nothing across relations, and the ranks
are a stated rule rather than a fitted choice. The amendment still records the owner's "use the 4 bases" until they
say otherwise.

## 21. The rank each relation's evidence supports (12 October, 17:18)

The owner: "I was actually thinking that the rank of each relation type should be estimated based on the number of
training examples that pass through the relation type and how much that can support."

That is the better criterion and it replaces the edge-count tiers of 20.3. An edge is structure; what identifies a
parameter is gradient, and gradient reaches a relation only through labelled examples whose perturbation actually
sends signal along its edges. `experiments/measure_relation_flow.py` measures it: the 896 development perturbations
that hold a kept pair, 2,468 kept pairs behind them, propagated to the settled state at the contraction bound, with
each relation's flow taken as the encoder takes it, the sum over that relation's edges of the source's magnitude
divided by the target's in-degree **within** the relation.

### 21.1 Edge count is a bad proxy, which is the owner's point measured

| relation | edges | training pairs reaching it | flow share |
| --- | --- | --- | --- |
| `encodes` | 12,736 | 2,468 | **33.69 percent** |
| `catalyzed_by` | 24,266 | 2,357 | 13.73 |
| `substrate_of` | 36,562 | 2,333 | 10.63 |
| `activates` | **69,740** | 2,144 | **8.69** |
| `product_of` | 37,343 | 2,331 | 8.10 |
| `binds` | 31,177 | 2,113 | 8.02 |
| `regulates_transcription_of` | 41,638 | 2,100 | 7.26 |
| `inhibits` | 18,157 | 2,110 | 4.72 |
| `member_of` | 6,767 | 2,204 | 4.66 |
| the other 11 | 1,398 | 0 to 451 | 0.51 in total |

`activates` has five and a half times the edges of `encodes` and carries a quarter of its flow. The edge-count tiers
of 20.3 would have given both rank 8. On this measure `encodes` deserves four times what `activates` does.

Why `encodes` dominates is worth stating, because it is arithmetic rather than biology: every gene perturbation is
seeded on a gene node and `encodes` is the gene-to-protein edge, so all 896 development perturbations send their
whole signal through it at the first step, and a protein has exactly one gene, so the in-degree divisor is 1 and
nothing is averaged away. `activates` targets have many incoming activations, so each message is divided down. That
is faithful to what the encoder does, and it is a reason to read the measure as "how much signal this relation
carries" rather than as "how well this relation is identified". The two differ, and the second needs a trained model.

The bottom of the table is the firmer half of the finding: `changes_membrane_potential` is reached by **no** training
pair at all, `driving_force` by one and `changes_ion_pool` by eleven, while 9 relations carry 99.5 percent of the
flow. Whatever budget is chosen, almost all of it belongs to those nine.

### 21.2 What that evidence can support, and the honest limit of the calculation

Parameters have to come out of one budget rather than be allocated per relation independently, because the same 2,468
pairs flow through every relation at once. Taking the budget as kept pairs divided by a stated number of pairs per
parameter, split by flow share, and converting to a rank at 2 x 32 parameters per rank:

| pairs per parameter | budget | ranks it buys |
| --- | --- | --- |
| 5 | 494 parameters | `encodes` 2, `catalyzed_by` 1, everything else 0 |
| 10 | 247 | `encodes` 1, everything else 0 |
| 20 | 123 | nothing |

**This is austere and the austerity is the point, but the rule is cruder than the numbers look.** Pairs per parameter
is a rule of thumb from regression with independent predictors; here the parameters are shared across every example
rather than fitted per predictor, early stopping and weight decay regularise on top, and the heads and the feature
projection are consumers of the same evidence. So the calculation should be read as a bound of the right order rather
than a precise allocation: it says the registered 61,440 relation parameters are two to three orders of magnitude
beyond what 2,468 pairs identify, and it does not establish that rank 0 is correct.

The firm conclusions are the two that do not depend on the budget constant: the flow is concentrated in nine
relations, and the ordering within those nine is not the ordering by edge count.

### 21.3 What to build from it

A floor and a budget above it, which is the shape the measurement supports:

- **Floor: a diagonal gain for every relation**, 32 parameters each, 640 in all. That is one gain per relation per
  channel, which is what the linear-response encoder gives every relation, and it is the least that lets a relation
  scale and sign its messages. Below this a relation is not a relation.
- **Above the floor, rank bought by flow share** out of a budget the owner names. At 5 pairs per parameter that is
  rank 2 on `encodes` and rank 1 on `catalyzed_by`, for 832 parameters in all against the registered 61,440.
- **The ranks are fixed before any run and recorded in the registration**, with the flow measured on development
  perturbations only, which this script does. Measuring them on the held-out side would be a leak.

Two things the owner should weigh. The measure is the encoder's own aggregation, so a relation whose targets have a
low in-degree scores high for that reason alone; if the intent is identifiability rather than throughput, the
rigorous version is the gradient variance per relation, which needs a development run and so is blocked by "No new
pilots yet". And a relation that no training pair reaches, `changes_membrane_potential` among them, cannot be
identified at any rank, so its parameters are decoration whatever the scheme: the honest options for those eleven
relations are a diagonal gain held at its initialisation, or dropping them from the encoder and recording that the
study does not model them.

## 22. The electrical layer: why no training evidence reaches it (12 October, 17:29)

The owner, on the three relations of 21.3 that no training pair identifies: "How do the node descriptors look for the
node types involved in those three edge types?"

They look like the explanation. The three relations all belong to the electrical layer, and between the descriptors
and the aggregation there are two structural reasons the layer is silent that have nothing to do with how many
labels the study holds.

### 22.1 What the three relations connect

| relation | edges | sources | targets |
| --- | --- | --- | --- |
| `changes_membrane_potential` | 405 | 405 reaction nodes | **1**: `VM_c` |
| `driving_force` | 4 | 4 metabolite nodes | **1**: `VM_c` |
| `changes_ion_pool` | 395 | 356 reaction nodes | 5 ion metabolites |

`VM_c`, the graph's single `membrane_potential` node, is the target of every edge of the first two. It is not a dead
end: it feeds seven voltage-gated channel reactions through `voltage_gates`, with the signs the physiology asks for
(potassium and calcium channels at +1, the two HCN currents at -1). So the loop is built as intended, currents into a
potential and a potential into channels.

### 22.2 The hub carries no descriptors at all

The descriptor table has 138 columns in four groups: 10 metabolite, 35 reaction, 66 protein, 27 gene. A node's state
before anything propagates is the projection of its row.

| nodes | non-zero descriptor columns |
| --- | --- |
| every node, graph-wide | median 27 (quartiles 9 and 65) |
| the 405 reaction sources of `changes_membrane_potential` | median 27, and better filled than reactions generally: 23.3 of the 35 reaction columns active against 16.0 graph-wide |
| the 5 ion metabolites of `changes_ion_pool` | 9 of the 10 metabolite columns, all five |
| the 4 metabolite sources of `driving_force` | 9 of 10, all four |
| **`VM_c`** | **0 of 138** |

The sources are well described, several of them better than their node type at large, because they are annotated
transport reactions. The sink is blank. `VM_c` belongs to none of the four groups the descriptor table has — it is
not a metabolite, a reaction, a protein or a gene — so every column is zero and its initial state is the projection
bias alone, the same vector every featureless node gets. The one quantity the electrical layer exists to represent
enters the model with no identity of its own and can be distinguished only by what arrives along its edges.

### 22.3 And almost nothing arrives, because the mean divides by 405

The encoder averages a relation's messages over the target's in-degree **within** that relation. For these targets
that is not a mild normalisation:

| relation | edges | targets | in-degree of the target |
| --- | --- | --- | --- |
| `changes_membrane_potential` | 405 | 1 | **405** |
| `changes_ion_pool` | 395 | 5 | 338 for the largest, then 32, 9, 9, 7 |
| `driving_force` | 4 | 1 | 4 |
| `voltage_gates` | 7 | 7 | 1 each |
| `encodes`, for comparison | 12,736 | 12,709 | median 1 |

So one perturbed transport reaction moves the membrane potential by one four-hundred-and-fifth of its own magnitude,
while `VM_c`'s output to each channel passes undivided. That asymmetry is the opposite of the physiology: a membrane
potential is the integral of the currents crossing the membrane, which is a sum, and the channels then each read the
one potential. Averaging the currents and not the readout turns the layer into a near-silent node with a loud output.

This is why 21 found `changes_membrane_potential` reached by no training pair at the 0.1 percent threshold and
carrying 0.001 percent of the flow. It is not that perturbations fail to reach those reactions; it is that whatever
reaches them is divided by 405 before it is heard. The relation would be nearly silent at any label count.

### 22.4 What follows

Three things are now tangled together and they should be decided apart.

1. **The aggregation is wrong for an additive quantity.** A sum, or a sum scaled to keep the transition a
   contraction, is what a membrane potential wants. Summing 405 messages raw would take the row sum to 405 and break
   the contraction that 17.2 depends on, so the scaled forms are the real options: divide by the square root of the
   in-degree, or give the relation a learned scalar inside the contraction bound. This is a registered change and
   it is independent of every parameter question in 18 to 21.
2. **The hub has no features.** `VM_c` could carry a small group of its own columns, which costs almost nothing, or
   it could be left featureless and the amendment could say that the model distinguishes it only by position.
3. **Whether the electrical layer should be in the confirmatory graph at all.** It is in it today: these relations
   are part of `graph_full_neuronal_split_binders`, which is registered. If the aggregation and the descriptors are
   not fixed, the honest alternative is to disclose that the layer is present in the graph and carries no fitted
   behaviour, rather than to leave a reader to infer that a membrane potential was modelled.

None of this is a parameter-count question, and none of it is fixed by a rank. A relation whose messages are divided
by 405 into a featureless node will not be identified at rank 8 any more than at rank 1.

## 23. Computing the membrane potential instead of learning it (12 October, 17:37)

The owner: "Why not just change the VM_c to e.g. the Nernst equation".

It is the right move and the graph already holds what it needs. Three things have to be settled for it to work, and one
of them limits what the model can then claim.

### 23.1 The graph has the ions, and the causal chain is already there

The five ion nodes of the electrical layer are exactly the ions a voltage equation takes:

| node | ion | compartment |
| --- | --- | --- |
| `NEURON_MAM02519c` | Na+ | cytosol |
| `NEURON_MAM02200c` | K+ | cytosol |
| `NEURON_MAM02200e` | K+ | extracellular |
| `NEURON_MAM01442c` | Cl- | cytosol |
| `NEURON_MAM01413c` | Ca2+ | cytosol |

Potassium already has both sides as neuronal-pool nodes. The other three have extracellular nodes in the graph under
their base metabolite (Na+ in 8 compartments, Cl- in 6, Ca2+ in 8, each including `e`), as general rather than
neuronal-pool nodes, so the pairs a voltage equation needs exist or can be made by adding the three missing neuronal
pools.

And the causal chain is already built. Of the 405 reactions with a `changes_membrane_potential` edge, **348 also have
a `changes_ion_pool` edge**: the same transport reaction tells `VM_c` directly and changes the ion pool. Under a
computed potential the direct edge is redundant, because the reaction moves the ion and the ions set the potential.
That deletes 405 edges and the 405-way mean of 22.3 with them.

**Added 6 December 2026 (decision 9.112).** The premise of the paragraph above, that "the direct edge is redundant"
under a computed potential, is wrong as written, and row 9.112 names this passage as one of the two places that asserted
it without testing it. Decision 9.112 found on 4 November 2026 that the pool route into `VM_c` carries the opposite of
the electrical sign for nearly every charge-moving reaction: on its recount on the graph of that day, 376 of the 382
reactions that reach a driving-force pool with both signs nonzero. The build that deletes the reaction edges,
`computed_from_the_pools` (decision 9.87, amendment item 35), was the registered `membrane_potential_build` until
13 December 2026. What answers it, and is registered since that day, is the `pores_and_clamped_pools` build of
`mechanistic_pathway_learning/graph/reactome_import.py` (amendment item 37): each conductive pore reaches `VM_c` through
its own `driving_force` conductance edge, the cytosolic pool edges carry the pump-clamped sensitivities
(`clamped_pool_edge_weights` in `mechanistic_pathway_learning/graph/membrane_potential.py`, decision 9.129 (1)), and, on
`main` since 6 December 2026, each pore's ions are turned to the direction they flow at rest, sign(z_i (V_rest - E_i))
(`pore_ion_flux_sign`; construction (c) of 9.112, as corrected by 9.129 (iii)); before that date the code of this build,
like every other, loaded a pore's pools in the direction its source writes. It is built: release v0.5 of 15 December
2026 carries 61 `driving_force` edges into `VM_c`, 3 cytosolic pools and 58 pores, and no `changes_membrane_potential`
edge (decisions 9.112 and 9.113, closed 27 December 2026).

The other 8 reactions that change an ion pool and not the potential are chloride co-transporters and neurotransmitter
symporters, which carry no net charge, so their having no voltage edge is correct and is a small check that the
existing wiring is sane.

### 23.2 Nernst gives one ion, Goldman gives the potential, and the node states are not concentrations

Two corrections to make the idea precise.

**Nernst is the wrong member of the family.** The Nernst equation gives the equilibrium potential of a *single* ion,
E = (RT/zF) ln([ion]outside / [ion]inside), which is a reversal potential and not a membrane potential. The membrane
potential across several permeant ions is the Goldman-Hodgkin-Katz voltage equation, in which each ion enters
weighted by its permeability. Calcium is a further exception: GHK in its usual form is derived for monovalent ions
and calcium's contribution to the resting potential is small, so `NEURON_MAM01413c` should stay a signalling node and
not enter the voltage equation, even though it enters the layer.

**The harder obstacle is that the encoder's node state is not a concentration.** It is an abstract vector standing
for a deviation from the unperturbed state, with no units, so there is nothing to put inside a logarithm. Applying
GHK literally would need the ion nodes to carry a concentration, which no node in this graph does.

The way through is to linearise, and it is exact to first order. V_m is a smooth function of the log concentrations,
so near the resting state

    change in V_m  =  sum over ions of  (dV_m / d ln[ion]) x (fractional change in that ion)

and each coefficient `dV_m / d ln[ion]` is a **fixed number** computable from the resting concentrations and the
permeabilities. Under GHK those coefficients come out as each ion's fractional share of the membrane's conductance,
which is why potassium dominates at rest. So the proposal becomes: replace the 405 edges and their mean with eight
edges, one per ion and side, carrying weights derived from the voltage equation. **It adds no free parameters**, it
replaces a learned aggregation with a stated physical law, and it is the kind of constraint this study is built on.

The constants it needs — resting intracellular and extracellular concentrations for Na+, K+ and Cl-, and their
relative permeabilities — are textbook but are not in this repository and are not quoted here from memory. They have
to be read from a citable source and recorded in `docs/data_sources.md` with the sentence they were read from, as
every other constant in this project is.

### 23.3 What it cannot do, and this is the part to decide knowingly

The seven reactions `VM_c` gates all feed back into it: every one of the 7 `voltage_gates` targets is also a
`changes_membrane_potential` source, so the layer is seven two-cycles through the potential. That is the physiology,
and the signs are right — voltage-gated sodium entry gated at +1 feeding back positively is the upstroke of an action
potential.

Which is exactly what a steady-state model cannot have. An excitable membrane is not contractive; regenerative
sodium current is textbook positive feedback and its fixed point is unstable by construction. The contraction bound
of 17.2 and 19.2, which the convergence change depends on, would be suppressing real physiology here rather than
only keeping the arithmetic bounded. Today the 405-way mean hides this by dividing the feedback into silence; a
computed potential with honest weights would not.

So the amendment has to say which claim is being made. **The defensible one is the subthreshold steady state**: the
model represents where the membrane settles under a sustained perturbation, not an action potential, and the
contraction bound is part of that statement rather than a numerical convenience. A model run to a fixed point cannot
show excitability and should not be read as showing it.

### 23.4 The loose end, which is a wiring gap and not a physics exception

57 reactions move the potential without touching a tracked ion pool. They are not counter-examples: 52 are Reactome
potassium channels ("Activation of voltage gated Potassium channels", "Activation of GIRK/Kir3 Channels", the TASK,
TREK and THIK families), 4 are the curated sodium currents and 1 is magnesium transport. They move potassium and
sodium; they are simply wired to the generic metabolites rather than to the `NEURON_` pools. Under a computed
potential they would have to be connected to the pools, which is a change to the graph build and not to the model.

### 23.5 What this would change, in order

1. Add the three missing neuronal extracellular pools (Na+, Cl-, and Ca2+ if it is kept) so every ion in the voltage
   equation has both sides.
2. Wire the 57 potassium and sodium channel reactions to the neuronal pools.
3. Delete the 405 `changes_membrane_potential` edges and give `VM_c` eight edges with weights from the linearised
   voltage equation, fixed and not learned.
4. Record the constants and their source.
5. State in the amendment that `VM_c` is computed rather than fitted, and that the claim is the subthreshold steady
   state.

This is a change to the registered graph and to the encoder, so it is an amendment and nothing here is applied. It
would, however, settle all three of the open decisions in 22.4 at once: the aggregation stops being a mean because
the relation is gone, the featureless hub stops mattering because its state is computed rather than learned, and the
electrical layer earns its place in the confirmatory graph instead of needing a disclosure that it carries no fitted
behaviour.

## 24. Equations that would give real concentrations (12 October, 17:45)

The owner: "What about other equations that can used, especially to get at the actual ion concentrations?"

23.2 got round the units problem by linearising. This is the other way: give the nodes real units. Four families do
it for the ions and two more for metabolites generally, and they differ in what they demand rather than in how
correct they are.

### 24.1 For the ions

**Nernst, inverted, gives a ratio and only for an ion at equilibrium.** Take the resting potential as known and
assume an ion is at equilibrium, and the Nernst equation returns that ion's concentration *ratio* across the
membrane. It is the standard treatment of chloride, which sits near equilibrium at rest in many neurons. It gives no
absolute concentration and it is false for sodium and potassium by construction, since those are the ions the pump
holds away from equilibrium. Useful as one closing equation in a larger system, not on its own.

**The pump-leak steady state is the equation family that actually yields absolute concentrations.** The classical
Tosteson and Hodgkin treatment closes a small algebraic system: zero net flux for each ion at steady state, leak
influx balanced against the sodium-potassium pump at its 3:2 stoichiometry; electroneutrality inside the cell;
osmotic balance across the membrane; and conservation of the impermeant intracellular anion. The unknowns are the
intracellular sodium, potassium and chloride concentrations, the membrane potential and the cell volume, and they
come out together. It needs per-ion leak permeabilities, the pump rate, the impermeant anion's amount and charge,
and the extracellular concentrations.

The graph already has the mechanism this rests on: the sodium-potassium pump is a Human-GEM reaction and the leak
channels are among the 57 Reactome and curated channel reactions of 23.4. What is missing is quantitative, the
permeabilities and the pump rate, not structural.

**The GHK current equation plus conservation gives concentrations that move.** The flux form, with the ion current a
function of the potential and the two concentrations, together with the rate of change of an intracellular
concentration as that current divided by charge and volume, is a closed dynamical system when paired with the voltage
equation of 23.2. This is what a perturbation would need if the point is for ion concentrations to *change* rather
than sit at a resting value. It needs everything the pump-leak model needs plus the cell volume and membrane area.

**Conductance-based gating (Hodgkin and Huxley) adds voltage-dependent channels** and is the only family that
produces excitability. 23.3 already rules that out: a fixed-point model represents the subthreshold steady state, so
gating variables would be solved at their steady-state values and the dynamics discarded, which makes this family
more machinery than the claim can use.

### 24.2 For metabolites in general, which is the bigger prize and the bigger job

**Measured concentrations.** Human-GEM carries a cross-reference per metabolite, and the coverage is the first thing
to know:

| cross-reference | metabolites carrying it, of 8,374 |
| --- | --- |
| PubChem | 5,622 (67 percent) |
| ChEBI | 5,015 (60 percent) |
| KEGG | 4,191 (50 percent) |
| **HMDB** | **4,130 (49 percent)** |

HMDB publishes normal concentration ranges per biofluid with literature references, so the HMDB identifier is the
bridge from this graph to measured values. Two limits: the identifier coverage is an upper bound, since many HMDB
entries carry no quantified concentration, and HMDB's own site serves no robots file to an automated reader, which
this project's reader takes as a refusal (`hmdb.ca`, 12 October 2026). Retrieving it is the owner's to do, and the
licence has to be verified before anything is redistributed.

**Thermodynamic feasibility, which gives ranges rather than values and may be the better fit.** Given a standard
transformed Gibbs energy per reaction and the stoichiometry, the directions the network has to run constrain the
concentrations that are possible: thermodynamics-based flux analysis and the max-min driving force method return a
feasible concentration *range* per metabolite instead of a point value. eQuilibrator supplies the energies by
component contribution and maps through KEGG and ChEBI, which this graph carries for 50 and 60 percent of its
metabolites. Human-GEM itself holds no thermodynamic column: `reactions.tsv` carries identifiers and a `spontaneous`
flag and nothing energetic.

Ranges suit this study better than point values would, because the model is a constrained one and a bound is a
constraint. The licence is unverified: PyPI records none for `equilibrator-api` 0.8.1 and the project's source is on
GitLab rather than GitHub, so it was not read from here.

**Kinetic constants** (Michaelis constants and turnover numbers from the enzyme databases) give concentrations only
inside a full kinetic simulation, which is a different study.

### 24.3 The choice is architectural, and units are worth most where a law needs them

Putting units into one layer creates an interface with the abstract rest of the model, so there are three coherent
designs and the middle one is the only new thing worth building.

| design | what carries units | what it needs | what it buys |
| --- | --- | --- | --- |
| A, as proposed in 23 | nothing; the voltage equation is linearised at rest | the resting constants only | the 405-way mean replaced by physiological weights, no free parameters |
| **B** | the five ion nodes and `VM_c` | per-ion permeabilities, the pump rate, the impermeant anion, cell volume; and a stated interface, the reaction nodes' abstract states read as fractional changes in conductance | a real potential and real ion concentrations, and the pump-leak and GHK equations usable as written |
| C | every metabolite | measured concentrations or thermodynamic ranges for 8,374 metabolites | interpretability everywhere, at the cost of redrawing the registered graph, counts and splits |

**A caution that cuts against all of this.** The readout is a noisy-OR over pathway modules reading how far nodes have
moved from rest. What predicts a symptom in that model is *that* a pathway moved, not the molarity it moved to, so
absolute concentrations buy physiological interpretability and the ability to apply a law as written, and they do not
obviously buy accuracy. That is why B is the one worth considering: the electrical layer is the one place where a law
the study wants to state cannot be written without units. Everywhere else the units would be decoration bought at the
price of the registration.

Nothing here is built, and C in particular is a different study rather than an amendment.

## 25. What I would do (12 October, 18:12)

The owner asked for a recommendation rather than another menu. Here it is, with the reasoning and the costs.

### 25.1 The thing that worries me most is not any of the choices

Twelve registered changes are open at once: the propagation window, the encoder's parameterisation, the edge signs,
the per-relation rank, the electrical layer, the enzyme statements and the combined perturbation type, the occupancy
input, the off-targets, the target limit, the placebo weights, the Open Targets grade, the lockbox. The amendment
draft now carries fourteen items and seven things still missing. Every one of them is defensible and several are
improvements. But "No new pilots yet" and "don't rerun the same pilots until we've completely nailed down the design
options" mean none of them can be tested, and a design that keeps improving until the day it is run has spent the
thing preregistration buys.

So the recommendation is shaped by closing the design, not by optimising it. Three categories, and they should be
treated differently:

- **Defects.** Things that are simply wrong, where the fix is determined by physiology and not by any result. Fixing
  these is not a researcher degree of freedom and should not wait.
- **Choices.** Changes that improve the model in expectation but cannot be validated without development runs.
- **Scope.** Additions that make the study bigger.

### 25.2 Drop the message-passing encoder

This is the single decision that closes the most. The owner raised it themself and I argued around it; on the
evidence I should have agreed.

1. **It barely propagates.** At its registered three layers it reaches a median of **0.9 percent** of the nodes a
   gene knockout can reach and 35 percent of what a drug can, where the linear response at 8 steps reaches 96 and 98
   percent (10 October). A mechanistic-pathway claim rests on reach.
2. **It has a defect the other does not.** It discards the sign of every ordinary edge, so 7,087 transcriptional
   repressions are modelled as activations (20.2).
3. **It is the parameter problem.** 69,184 parameters, 23.3 per labelled pair, against the linear response's 4,816
   and 1.6 (18).
4. **The comparison it was in was never clean.** The decision log of 10 October says it plainly: "the two registered
   encoders differ in reach, form and sign handling at once". A pair of models differing in three things does not
   test nonlinearity, so dropping it does not cost a test the study was making.
5. **The multiplicity is already handled** by the one-sided sequence of H1 then H2, so two models were never needed
   for rigour.

Dropping it closes items 2, 3, 4 and most of 6 of the twelve at once, because every one of those was a question about
that encoder. The remaining changes land on the linear response, where they are cheap or already done: it converges
by construction, it reads edge signs, and its relations cost 80 parameters in total.

**If a nonlinear arm is still wanted**, the right one is not this encoder repaired. It is the linear-response
propagation with a non-expansive activation in the update: same gains, same signs, same convergence, one thing
different. That is a comparison that tests nonlinearity, which the current pair does not, and it costs no extra
parameters.

### 25.3 Fix the two defects, disclose the third

- **Edge signs**: not applicable once message passing is dropped, since the linear response already reads them. If
  the encoder is kept, this fix is mandatory and is one line.
- **The propagation window**: take convergence. For the linear response it is a stopping rule, not an architecture,
  and 8 steps is arbitrary where a tolerance is not. Register the tolerance at 1e-3, which costs 23 steps at the
  contraction bound (17.2).
- **The electrical layer: disclose it, do not fix it now.** It carries 0.5 percent of the flow and no training pair
  reaches its main relation, so it changes nothing in this study's results. Computing `VM_c` from the ion pools (23)
  is the right answer and it is a project: three new nodes, 57 reactions rewired, constants with citable sources, and
  a statement about excitability. Doing it now would be a fifth structural change arriving after five days of
  changes. The honest action today is one sentence in the registration saying the layer is present in the graph and
  carries no fitted behaviour.

### 25.4 Freeze, then run development

With the above, the design is closed. Then, in order:

1. Write the amendment from the decided items and apply it.
2. **Run development on v4.** This is the step everything else is waiting on, and it is currently blocked by the
   owner's own instruction. Nothing else can be decided until the frozen design has been through development runs:
   not the rank, not the nonlinearity, not the weights.
3. Draw and finalise the lockbox.
4. Run the confirmation.

### 25.5 Everything else is version 2, and should be written down as such

Not abandoned, deferred, and listed so the deferral is a decision rather than a drift: the enzyme statements and the
combined perturbation type; the CPIC clearance table; off-targets in the input; the occupancy input and the measured
concentration; the tissue share for the target's site; per-pair placebo weights; a computed membrane potential;
units for the metabolic layer. Each has a measurement in this document saying what it would cost, so version 2 starts
from evidence rather than from scratch.

### 25.6 What this costs, stated plainly

The study becomes one encoder, one head, a converged propagation, the v4 table with the three accepted label changes,
and a disclosed gap where the electrical layer is. It tests less than the version that has been discussed today. It
is also a study that can actually be run, registered and defended, and the alternative on the current trajectory is
not a better study but an unfinished one.

The three target-limit, occupancy and off-target questions still need the owner's answers before the amendment can be
written, and those are decisions rather than designs: 19.1's point stands that neither the head nor the stopping rule
is reopened by any of this.

## 26. Two settled items (12 October, 18:33)

### 26.1 No target limit, with orphenadrine set aside: viable, and better on every number

The owner: "I meant drop orphenadrine and the target limit. Is that viable?"

Yes. Measured on the approved-changes table with and without the limit, grouping by the registered chained rule:

| scheme | drugs | kept positive pairs | drug-holding groups | two largest blocks, by drugs | largest block's share of drugs / of kept positive pairs |
| --- | --- | --- | --- | --- | --- |
| three targets (the current rule) | 222 | 5,732 | 17 | 114, 71 | 51 percent / 27 percent |
| no limit, every drug | 230 | 5,805 | 15 | **194**, 6 | **84 percent / 50 percent** |
| **no limit, orphenadrine set aside** | **229** | **5,799** | **16** | **116, 77** | **51 percent / 27 percent** |

The split is not degraded at all. The largest block holds 51 percent of the drugs and 27 percent of the kept positive
pairs under both the three-target rule and the no-limit rule with orphenadrine out — the same to two figures — and the
two-block structure survives at 116 and 77 against 114 and 71. What the change buys is 7 more drugs and 67 more kept
positive pairs. Setting aside dextromethorphan as well changes nothing on this table; it was the bridge on the
variant with the admitted-groups list, not on this one.

Two conditions on it.

**The exclusion has to be a rule, not an exception.** Written before any run: *a drug whose target set joins two
otherwise separate leakage blocks is set aside, found by removing each drug in turn and measuring the largest block.*
Applied to this table that procedure names orphenadrine and nothing else, and the registration should say so with the
measurement, so that the drug is excluded by a stated criterion rather than by name.

**The numbers will move slightly on the final table.** These are measured on
`data/processed/label_review/evidence_approved_no_cap`, the approved changes without a limit. The v4 build has to be
rebuilt with the limit lifted and the exclusion applied, and the held-out set redrawn from its leakage groups, before
the counts are final.

### 26.2 The rank rule, decided: count the examples, not the flow

The owner, on the rank per relation: "just do what you think makes sense instead."

**Size the rank by the number of training examples that reach a relation, not by the flow magnitude.** 21.1 measured
both and the flow magnitude is distorted: `encodes` tops it at 33.7 percent partly because a protein has exactly one
gene, so its in-degree divisor is 1 and nothing is averaged away. That is an artefact of the aggregation, not a sign
that the relation is better identified. The example count carries no such artefact, and it is also what the owner
asked for in the first place.

The example counts have a natural break in them, which makes the rule simple:

| group | relations | training pairs reaching each |
| --- | --- | --- |
| above the break | 9: `encodes`, `catalyzed_by`, `substrate_of`, `activates`, `product_of`, `binds`, `regulates_transcription_of`, `inhibits`, `member_of` | 2,100 to 2,468 |
| below it | 11 | 451 down to 0 |

The nine are within 15 percent of one another, so there is nothing in the evidence to rank them against each other,
and the eleven fall off a cliff. So one threshold, not a proportional split:

- **every relation gets a diagonal gain**, 32 parameters, which is the least that lets it scale and sign its
  messages;
- **the nine above the break additionally get a rank-2 correction**, 2 x 32 x 2 = 128 parameters each.

That is 640 + 1,152 = **1,792 parameters** for the relation transforms, 0.60 per kept pair, against the registered
61,440 and 20.65.

Rank 2 rather than 4 because 2,468 pairs also have to pay for the heads and the feature projection. **The fallback is
stated now so it cannot be chosen later**: if the development runs show the nine underfitting, rank 4 is the one
step up that may be taken, and no other. Both numbers belong in the registration before any run.

Two things carry over from 19.2 and 21: the factors need an explicit norm bound, because a weight-tied iteration
converges only if the update is a contraction; and the ranks are measured on development perturbations only, since
measuring them on the held-out side would leak.

## How the counts were made

Scripts, all under `experiments/label_review/`, none of which writes to a study table:

| script | what it counts |
| --- | --- |
| `build_label_variants.sh` with `run_with_any_atc.py` | the six evidence tables of section 4, built into `data/processed/label_review` by the study's own builders; the runner replaces the nervous-system test before the builders import it and edits no file |
| `summarise_label_variants.py` | drugs, kept pairs and leakage groups of each variant |
| `atc_breakdown.py` | the ATC groups of the drugs that enter without the nervous-system rule |
| `placebo_check.py` | drug arm against placebo arm within each SIDER label |
| `hpo_unused.py` | the DECIPHER entries of the HPO annotation file |
| `fda_pgx_overlap.py` | rows of the FDA pharmacogenetic table that name a study drug |
| `ddi_overlap.py` | CRESCENDDI controls with both drugs and a symptom in the study |
| `open_targets_overlap.py` | the Open Targets statements a study drug label already makes |
| `held_out_overlap.py` | which side of the held-out set each added drug and each Open Targets statement falls on (section 9) |
| `effect_site_keyword_counts.py` | PubMed keyword counts per drug for occupancy, effect-compartment rates and unbound brain concentrations (section 10) |
| `effect_site_coverage.py` | the study drugs named in the retrieved tables of brain exposure, equilibration rate and occupancy over time (section 10) |
| `build_approved_variants.sh` | the four counting builds that carry the approved sign and placebo changes: three targets or no limit, with or without the draft list (sections 9 and 12) |
| `target_limit_comparison.py` | drugs, kept drug pairs, the group that holds the most drugs and each drug's total input, by variant (section 12) |
| `bridging_drugs.py` | the added drugs whose targets lie in both large drug blocks, and the groups with those drugs left out (section 12) |

Scripts of section 13, under `experiments/`:

| script | what it does |
| --- | --- |
| `read_label_protein_binding.py` | the percentage bound to plasma proteins of 123 drugs, read by hand from the cached label sentences and checked against them (`configs/drug_label_protein_binding.csv`) |
| `build_drug_exposure_table.py`, `measure_target_occupancy.py` | the exposure table and the occupancies of 13.5; the transcription scripts of the source tables are in `experiments/exposure_sources/` and the notes on each source in `docs/exposure_sources/` |
| `build_drug_clearing_enzymes.py` | the rows of the FDA pharmacogenetic table that give a clearance edge (`configs/drug_clearing_enzymes.csv`) |
| `build_comparative_checks.py`, `run_comparative_checks.py` | the table of checks and the report of what a graph can express (`docs/comparative_checks.md`) |
| `scope_label_plasma_binder_coverage.py --evidence-dir`, `tabulate_drug_routes.py` | the carrier and route tables of the v4 drugs |
| `run_baselines.py --with-input-size`, `run_main_model.py --permute-drug-targets` | the first and third controls of 13.1; the second is reported without a flag by `run_baselines.py` and `aggregate_main_model_runs.py` |

Scripts of section 14, under `experiments/label_review/`:

| script | what it does |
| --- | --- |
| `chembl_binding_sites.py` | every ChEMBL mechanism row of a study drug with its `site_id` and `binding_site_comment`, and the comments marked where they hedge (14.1) |
| `cooperativity_sources.py` | every cooperativity-style activity in ChEMBL and every site and cooperativity field of Guide to PHARMACOLOGY, against the study's drugs (14.2); `--fetch` writes the ChEMBL cache |
| `measured_occupancy_leakage.py` | the coverage of each concentration scheme, the two scales of a mixed input and the leakage groups each scheme produces (14.3) |
| `tissue_representation_options.py` | the tissue sources on disk, what each covers of the graph's nodes, how many tissues a gene reaches and the tissue spread of the mechanism targets (14.4) |
| `enzymes_in_the_graph.py` | enzymes as graph structure, as drug mechanism targets, as labelled gene perturbations and in the `clears` relation (14.5) |

Scripts of section 15:

| script | what it does |
| --- | --- |
| `label_review/binding_site_names.py` | binding sites matched by name over ChEMBL and Guide to PHARMACOLOGY, and the drug pairs a site settles (`configs/binding_sites.csv`; 15.1, 15.2) |
| `label_review/measured_occupancy_leakage.py` | also the Lombardo dependency of 15.3, through `data/processed/exposure/drug_exposure_v4.csv` |
| `label_review/placebo_arm_sizes.py` | the arm sizes of the 61 placebo-controlled pairs from openFDA and the weight each gives (`configs/placebo_negative_weights.csv`; 15.6) |
| `label_review/target_rule_options.py` | the alternatives to the target limit, the leakage group each leaves and the drugs that bridge the blocks (15.7) |
| `label_review/enzymes_in_the_graph.py` | also the enzyme descriptor columns of 15.8 |
| `measure_tissue_saturation.py` (under `experiments/`) | the per-tissue saturation curves and the step each tissue fills fastest (`docs/tissue_saturation.md`; 15.9) |

Scripts of sections 16 to 21, under `experiments/`:

| script | what it does |
| --- | --- |
| `label_review/cooperativity_sources.py` | also the SIGNOR and OmniPath survey of 16.3 |
| `measure_propagation_convergence.py` | the steps the linear response needs to settle, at several gains (17.2) |
| `count_encoder_parameters.py` | where each encoder's parameters go, and what each reduction scheme would cost (18, 20.3) |
| `measure_relation_flow.py` | the training evidence that passes through each relation and the rank it supports (21) |

Downloads, under `data/raw/label_review` (not in git):

| file | source | SHA-256, first 16 |
| --- | --- | --- |
| `fda_pharmacogenetic_associations/table_pharmacogenetic_associations.html` | https://www.fda.gov/medical-devices/precision-medicine/table-pharmacogenetic-associations, fetched 10 October 2026 | `94b93d6dc36cfdd2` |
| `crescenddi/positive_controls.xlsx` | https://ndownloader.figshare.com/files/28584873 (doi:10.6084/m9.figshare.14847093.v1, CC0) | `9a6f2ab3db42e2e6` |
| `crescenddi/negative_controls.xlsx` | https://ndownloader.figshare.com/files/28584876 (doi:10.6084/m9.figshare.14847099.v1, CC0) | `f66a06d89960f0e7` |
| `clingen_dosage/ClinGen_gene_curation_list_GRCh38.tsv` | https://ftp.clinicalgenome.org/ClinGen_gene_curation_list_GRCh38.tsv, file dated 11 October 2026 | `e61cbc55bac615d8` |
| `clingen_dosage/ClinGen_region_curation_list_GRCh38.tsv` | https://ftp.clinicalgenome.org/ClinGen_region_curation_list_GRCh38.tsv, file dated 28 April 2026 | `06bd0333e2c94585` |
| `clingen_dosage/README` | https://ftp.clinicalgenome.org/README, dated 18 March 2026 | `db2b953aa846ce30` |
| `ctd_terms/CTD_chemicals_diseases.header.txt` | the comment lines at the top of https://ctdbase.org/reports/CTD_chemicals_diseases.tsv.gz (first 64 kB requested, 11 October 2026) | `1dfd31a9d620d6e4` |
| `ctd_terms/PMC11701581_fullTextXML.xml` | Europe PMC full text of Davis et al. 2025 | `2f1a859ba261356d` |
| `gene2phenotype_licence/ResponsibleHandoverView_commit_30dae72.vue` | https://github.com/EBI-G2P/gene2phenotype_web, `src/views/ResponsibleHandoverView.vue` at commit 30dae72; the script file the live site served (`index-DQD2xSP4.js`, SHA-256 beginning `f86c6741b989f04b`, 3.1 MB) holds the same sentence and was not kept | `ee554cfdb6c9c573` |
| `ich_m12/ich-m12-guideline-drug-interaction-studies-step-5_en.pdf` | https://www.ema.europa.eu/en/documents/scientific-guideline/ich-m12-guideline-drug-interaction-studies-step-5_en.pdf | `126762154af51347` |
| `chembl_cooperativity/cooperativity_activities.json` | the ChEMBL activity API, every activity of standard_type Cooperativity, Alpha, Fold shift, Shift and Dose ratio, fetched 12 October 2026 (535 activities) | `17dda554a91e3985` |
| `placebo_arm_sizes/*.json` | openFDA label queries of 12 October 2026, one file per drug, for the arm sizes of 15.6 | one file per drug |
| CPIC API, `api.cpicpgx.org/v1/{pair,recommendation,drug}` | read 12 October 2026 for 15.5; CC0, quoted in docs/data_sources.md | not cached in the repository |
| `openfda_fields/druglabel.yaml` | https://open.fda.gov/fields/druglabel.yaml | `21a6aa9ae2a03a46` |
| `smith_waters_2019/PMC7089466_efetch.xml` | NCBI E-utilities, `efetch.fcgi?db=pmc&id=7089466` | `2aee3c5b8a952a8c` |
| `openfda_carrier_statements/{depakote,phenytoin,diazepam,carbamazepine}.json` | openFDA label queries of 11 October 2026 (the query is stored in each file); Depakote set_id 08a65cf4-7749-4ceb-6895-8f4805e2b01f, effective 2026-03-31; Phenytoin Sodium Injection set_id 035a8d4e-2063-4240-83cb-d7eebcabe301, effective 2024-04-09 | `ddddd55f984d389c` (Depakote), `71300476c1318504` (phenytoin) |
| `../public_pages/9513d9ed909c7063.html` | https://www.fda.gov/about-fda/about-website/website-policies, content current as of 01/19/2024, read 11 October 2026: "Unless otherwise noted, the contents of the FDA website (www.fda.gov) — both text and graphics — are not copyrighted. They are in the public domain and may be republished, reprinted and otherwise used freely by anyone without the need to obtain permission from FDA." | `9513d9ed909c7063` |

The outside sources were read by three research passes whose notes hold every quote with its source: the
repository inventory (333 quotes checked against the files), the combined-perturbation sources and the
single-perturbation sources. The notes are outside the repository. Limits they record: the ClinPGx counts are
keyword matches; no page read contained text addressed to an AI assistant. The passes also recorded several
licences and two statistics pages as not retrieved. Section 11 replaces that: every one of them was requested again
on 11 October 2026. Every licence named there is now quoted from the provider; the ClinGen terms page declines
automated readers and was read by the user.

Two research passes ran on 12 October 2026, for sections 13.4 and 13.9. Both followed the source rules of `CLAUDE.md`:
no permission request was made or left waiting, every page was read with `experiments/read_public_page.py` or through a
programmatic service, and a refusal was recorded rather than worked around. Refused and still unread, for the user to
open: `go.drugbank.com/legal/terms_of_use` (HTTP 403), `pdsp.unc.edu/databases/kidb.php` and
`drugtargetcommons.fimm.fi` (both unreachable through the proxy's certificate chain), every address on
`dmd.aspetjournals.org` (the host disallows an AI assistant's user agents), and
`marketplace.copyright.com/rs-ui-web/mp/search/journal/1521009X` (served, but a script application with no text).
Text addressed to an AI assistant, reported as the rules require and not acted on: BindingDB's download pages advise AI
data users to cite an archived release when training a model, which is advice about reproducible versioning and not an
instruction to an assistant. Nothing else of the kind was seen.

Sources named above and not linked there: CRESCENDDI, Kontsioti et al. 2022
([doi:10.1038/s41597-022-01159-y](https://doi.org/10.1038/s41597-022-01159-y)); TWOSIDES, Tatonetti et al. 2012
([doi:10.1126/scitranslmed.3003377](https://doi.org/10.1126/scitranslmed.3003377)); ClinGen dosage curation,
[doi:10.1002/humu.24291](https://doi.org/10.1002/humu.24291); IMPC,
[doi:10.1093/nar/gkaf1148](https://doi.org/10.1093/nar/gkaf1148).

## 27. Answers of 12 October, 19:40

The owner, after the amendment: "Build the combined perturbation type. Also, did you add all the other label types?
Fix the electrical layer. Why .3 for open targets weight? As long as the admitted groups rows exclude only things
toddler and earlier, it's fine."

### 27.1 The combined perturbation type, built

`mechanistic_pathway_learning/evidence/combined_perturbations.py` and
`experiments/build_combined_perturbations.py`. A combination is an ordinary row of an evidence table whose
`perturbation_type` is `combination`, whose `perturbation_id` is its part ids joined by `+`, and which carries a new
column `perturbation_parts` holding one entry per part with that part's id, its kind and its own node triples.

The parts column is what the union of the triples cannot replace, and three things read it per part rather than per
row:

- on the gene/protein split graph a drug acts on proteins and a gene perturbation on its gene node, so the routing
  follows each part's kind;
- on a graph with drug entry nodes a drug part is seeded on the drug's own node, with its mechanism edges carrying its
  sign and magnitude on, while a gene part keeps its own nodes;
- the leakage group is formed from the part ids, which makes section 8's promise exact: "a combination inherits the
  groups of its parts". `merge_drugs_with_their_targets` joins a combination to every part that is a perturbation of
  the table, to the target nodes of each drug part, and to any gene perturbation sitting on a part's node, so a
  combination cannot fall in a fold that none of its parts falls in. Checked on the built table: of the 106
  combinations, none has a group different from any part of it.

What the builder wrote, from the statements already curated with their quotations in `configs/comparative_checks.csv`:

| kind | combinations | positive pairs |
| --- | --- | --- |
| `enzyme_activity` | 17 | 140 |
| `carrier_level` | 2 | 29 |
| `displacement` | 5 | 40 |
| `second_drug` | 82 | 108 |
| all | **106** | **317** |

135 of the 214 statements wrote a row; 79 wrote none: 21 are negative controls (expectation `none`), and 58 name a drug
with no kept positive symptom to carry. Loaded on the enzyme graph with the registered chained grouping, the table goes
from 1,636 perturbations and 5,671 positive pairs to 1,742 and 5,976.

**The label rule, and the two things it does not claim.** A statement says the drug's effects are *at least as large*
when the second factor is present. The row asserts the weaker thing: the combination is a positive on the symptoms the
statement reads, at that drug's own weight and grade for each. So the row says the symptom still occurs under the
combination, not that it occurs more; the ordering is what `experiments/run_comparative_checks.py` reads and is not a
label. A pair the selection does not keep as a positive is not a positive of a combination either, which includes the
never-above-placebo pairs it turns into negatives: 3 pairs were dropped for that reason.

**The double-counting problem, and what was done about it.** A combination of a drug and a lowered gene carries labels
that drug already carries, so under `--equal-drug-shares` the drug would take two drugs' share of the loss where a drug
with no statement takes one. `equal_drug_loss_shares` now takes a slot id per row: rows sharing a slot are equalised
together, and a combination's slot is its first drug part (`drug_loss_slots` in `experiments/run_main_model.py`).
Without a combination the slots are absent and the rule is the one that was registered, unchanged.

**Nothing trains on these by default.** `--combined-perturbations <path>` is a path with no default, so a run without
it loads no combination and is unchanged. Whether they train is the owner's decision, and the asymmetry 16.2 named is
unchanged by the build: 3,072 `clears` weights in message passing against four bounded gains in the linear response.

**One correction to 16.2, in the build's favour.** I said the information in these examples is confined to the four
`clears` gains. It is not. Lowering `PROTEIN:CYP2D6` also moves the 61 reactions it catalyses, through `catalyzed_by`,
a relation with 24,266 edges that every reaction-touching label trains; `CYP2C19` has 81 such reactions, `CYP2C9` 103
and `NAT2` 1. So a combination constrains the *net* of two routes, one of which is already well identified by the rest
of the data, rather than only an unidentified gain. That raises what the examples can say and does not change the
parameter arithmetic.

### 27.2 The other label types: what is built and what is not

Section 8's nine rows against the code and the tables, today:

| | change | state |
| --- | --- | --- |
| 1 | the limit on a drug's mechanism targets | **registered, not built.** The amendment of 12 October registers no limit with orphenadrine set aside by the stated bridging rule. `data/processed/evidence_full_v4` is still the three-target table (222 drugs). 26.1 said so: "The v4 build has to be rebuilt with the limit lifted and the exclusion applied, and the held-out set redrawn" |
| 2 | sign +1 for the gain-of-function genes | **built.** 17 genes in the v4 summary (`genes_seeded_as_gain_of_function`), seeded +1 by `seed_monogenic_reports` |
| 3 | kept drug pairs never above placebo | **built, and stronger than the row asked.** The row asked for a mask; the selection relabels them as negatives on the owner's later instruction. 612 drug pairs have a label entry giving both arms, 65 are never above placebo, 61 kept pairs become labelled negatives, marked `evidenced_negative` so `--placebo-negative-weight` can weigh them above silence |
| 4 | enzyme-to-drug clearance edges and the pharmacogenetic rows | **edges built, labels now buildable.** 23 `clears` edges in the enzyme graph; 17 combinations and 140 pairs from `build_combined_perturbations.py`. Not registered as training labels |
| 5 | carrier statements for valproate and phenytoin | **edges built, labels now buildable.** 101 `sequesters` edges; 2 combinations and 29 pairs. Not registered |
| 6 | two-drug examples | **statements built, labels now buildable.** 181 `second_drug` rows, of which 82 combinations and 108 pairs; the 21 negative controls write nothing. Not registered |
| 7 | target-level labels from Open Targets | **class decided, weight open.** 27.3 below |
| 8 | drugs outside the nervous-system code | **drafted, never signed off.** `configs/admitted_atc_prefixes_draft.csv`, 73 drugs and 167 kept pairs, read only when passed with `--admitted-atc-prefixes`, which no build passes. 27.4 below |
| 9 | relieves, mouse knockouts, spontaneous reports, genetics | **as the row recommended: tests, not labels.** 132 `relieves` rows are in the table and the loader takes `induces` only; the rodent readouts are mapped by `experiments/map_rodent_readout_human_evidence.py` and never graded as labels; the 806 grade C rows are masked by the selection; the GWAS route is a test (`evaluation/gwas_gene_set_enrichment.py`) |

So: two of the nine are not built (1 and 8), three are built as edges and statements with their labels now expressible
but not registered (4, 5, 6), three are built (2, 3, 9) and one is a decision with a number still open (7). The one
that blocks the held-out set is row 1, and it blocks it because the lockbox is drawn on the table row 1 changes.

### 27.3 Why 0.3, and what the measurement says instead

**0.3 was my recommendation and it rests on nothing measured.** The record is honest about where it came from: "0.3 is
recommended and not decided" in the amendment, and in the decision log "recommended 0.3, below pharmacological, because
these are target-level associations rather than an observation of a perturbation in a person and five of the 49 are
contradicted by a study drug". That is a judgment, and the number is half of grade B's 0.6 because halving looked
proportionate. The owner is right to ask.

The whole weight scale is ordinal by design — `assign_evidence_grades.py` says "Grades are deliberately coarse; the
weights are the initial values from the design" — so 0.6 is not calibrated either. But this class, unlike the others,
can be measured against the study's own labels, because some of its triples name a target a study drug acts on in the
same direction. Measured on `evidence_full_v4` with the placebo selection, over the 118 human-worded triples:

| | triples |
| --- | --- |
| a study drug acts on the target in the same direction (testable) | 71 |
| of those: the symptom is on a kept label of that drug | **54 (0.761)** |
| on a label the selection masked | 9 (0.887 cumulative) |
| contradicted by a placebo comparison | 3 (0.042) |
| the label is silent | 5 |

So where the class can be checked it agrees with grade B evidence in three cases out of four and is contradicted in one
in twenty-five. **0.3 is too low on that evidence.** The derivation that replaces the judgment is grade B's weight times
the measured agreement: 0.6 x 0.761 = 0.457, which rounds to **0.45**.

**The limitation, which is severe enough to state in the registration.** The testable triples are the ones whose target
already has a study drug, and the statements that would actually train are by construction the ones no study drug label
makes (9.3). So the 0.761 is measured on a subset disjoint from the subset that trains, and whether it carries over is
not something this measurement can say. Two defensible choices follow and they should not be mixed:

- **0.45, derived**, with the extrapolation disclosed. Preferred, because it replaces a judgment with arithmetic on a
  measured number and the class is 1.4 percent of training pairs, so the exposure is small either way.
- **0.0, the class out of training**, reported as a held-out stratum only. The honest choice if the owner would rather
  not extrapolate from the testable subset at all.

Registering 0.45 with 0.0 as a declared secondary makes the insensitivity checkable instead of assumed. Registering
0.3 would keep a number whose only support is that it looked proportionate.

### 27.4 The admitted-groups rows: what the condition means is not clear enough to register on

The owner: "As long as the admitted groups rows exclude only things toddler and earlier, it's fine."

"Toddler and earlier" has one referent in this project, and it is not the admitted-groups list. On 10 October the owner
ruled, on the special-population fractions unbound: "I didn't say PEDIATRIC is irrelevant. Only NEWBORN through
TODDLER. At the age of five, per much everything should be diagnosable other than I.e. bipolar disorder". That rule is
`SUBGROUPS_BELOW_THE_DIAGNOSABLE_AGE` in `experiments/measure_special_population_carrier_signal.py`, and it left one
band undecided, recorded there as the owner's call: "A band between toddler and adult (preschool, 3 to 5 years) is the
owner's call rather than this script's".

That open band is settled by the sentence and is now closed: the exclusion is toddler and earlier, so a preschool band
stays in. Nothing changes in any table, because no row of the pinned database carries that band.

**Added 22 October 2026 (decision 9.89).** The owner withdrew the newborn-through-toddler exclusion: "that old decision doesn't apply now that I've included neurodevelopment". Every subgroup is now read; the constant named above is `NEWBORN_THROUGH_TODDLER_SUBGROUPS` and marks a stratum, not an exclusion.

`configs/admitted_atc_prefixes_draft.csv` is a different thing: ATC groups and six named drugs, each with the sentence
of its label that states a central action. Its exclusions are the seven groups left off in 9.4 (endocrine cancer
therapy, insulins, beta blockers, the other first-generation antihistamines, the 5-HT3 antagonists, domperidone, and
three drugs known only for their psychiatric adverse events) and not an age band, and the label statements it brings in
carry no population at all: SIDER and OnSIDES events have no population field, so there is no paediatric exclusion in
force on them to narrow. On the two readings available the condition therefore either has no referent in the list or
asks for the seven left-off groups to be admitted, which is 60 more drugs and a change to the table the lockbox is
drawn on.

So this one is **not registered**, and the question is put plainly rather than guessed: does the sentence sign off the
list as drafted, with its seven exclusions, or does it ask that the only exclusion be the age rule, which would admit
those seven groups? The list still changes no table until a build passes `--admitted-atc-prefixes`, and no build
passes it.

### 27.5 The electrical layer: fixed in physics, and the reach diagnosis in 22.3 was wrong

Built: `mechanistic_pathway_learning/graph/membrane_potential.py`, and a `--membrane-potential` choice in
`experiments/build_neuronal_graph_variant.py` with three builds. The registered build is the default and the rebuild
reproduces the pinned `graph_full_neuronal` edge for edge, so nothing is changed by a default.

**The law.** Not Nernst, which is one ion's equilibrium potential, and not Goldman-Hodgkin-Katz either, for a reason
the source hunt turned up: no measured permeability ratio for a mammalian central neuron could be found
(`docs/membrane_potential_constants.md` names the routes tried), and the one source with a complete, internally
consistent set for a rodent central neuron — Düsterwald et al. 2018, eLife 7:e39575, Table 1, CC BY 4.0 — states
*conductances*, saying so itself: "Leak currents were calculated using Ohm's Law, I=g(Vm-E)". Putting its conductances
into GHK as if they were permeabilities gives -33.2 mV against the -72.6 mV it reports, a 39 mV error. So the law is the
parallel-conductance equation the constants were measured under, linearised around rest, which is exact to first order:

    change in V_m = sum over ions of (g_ion / g_total) x (RT / z F) x (fractional change in [ion]_out - in [ion]_in)

Each ion pool gets one edge into `VM_c` whose weight is that ion's conductance share times RT/zF. The six weights are
fixed, add no free parameter, and their signs are the four the graph already carried plus the two sides it lacked. The
checks: the constants reproduce their source's own E_K (-95.11 against -95.1) and E_Cl (-83.67 against -83.8); the
passive potential is -64.38 mV against the source's -72.6 mV, and the 8.2 mV between them is its electrogenic
Na+/K+-ATPase, a baseline rather than a response coefficient, so the coefficients are unaffected. Potassium carries
0.318 of the total on each side against 0.091 for sodium and chloride — the 3.5-fold conductance share that a weight of
1 on every edge threw away.

Also built: the two neuronal extracellular pools the voltage equation needed (Na+ and Cl-; no extracellular calcium,
because calcium does not enter the equation), and the remapping that moves a curated reaction's extracellular ion onto
its pool, so a sodium current's outside is no longer a currency metabolite that passes nothing on.

**And then the measurement contradicted 22.3.** The field reaching `VM_c`, median over 400 perturbations with the
registered encoder settings:

| build | `VM_c` in-degree | median field at `VM_c`, in_degree normalisation | with spectral |
| --- | --- | --- | --- |
| registered, learned from 405 reaction edges | 409 | 3.72e-07 | 3.56e-08 |
| the law alone, reaction edges deleted (23.5 as written) | 6 | **1.44e-08** | 3.49e-11 |
| the law beside the reaction edges | 411 | 3.51e-07 | 3.55e-08 |

**Deleting the 405 edges lowers what reaches the potential by a factor of 26, and section 22.3 had the wrong divisor.**
A reaction edge is a one-hop route to `VM_c`. Through the pools it becomes two hops, and the binding divisor is not the
405 at `VM_c` but the in-degree at the pool: cytosolic sodium has in-degree 364 (338 of them `changes_ion_pool`) and the
new extracellular sodium pool 339. So 338 x 6 replaces 409, and the signal falls. Keeping both routes restores the
registered magnitude and no more, because the pools' own states are small for the same reason.

What follows, stated so the owner can decide knowingly:

1. **Take the law, in the `computed_beside_the_reactions` form.** It settles two of the three problems 22.4 named:
   `VM_c`'s value is a stated physical law with fixed weights rather than a learned mean over a featureless hub, and
   the voltage equation has both sides of each of its ions. Deleting the reaction edges is the part to decline, and the
   measurement is the reason.
2. **The reach is an aggregation problem, not a wiring problem, and no wiring change will fix it.** The in-degree mean
   divides at every hop; the electrical layer is simply where it was noticed. The two alternatives the encoder already
   carries were measured above and both are worse in magnitude, which is consistent with what `NORMALISATIONS` in
   `linear_response_encoder.py` already records. So the disclosure 22.4 offered is still needed, in a narrower form:
   the layer's direction is a stated law, its magnitude is damped as every long path in this graph is damped.
3. **The claim stays the subthreshold steady state** (23.3). The seven `voltage_gates` targets all feed back into the
   potential, so the layer is seven two-cycles; an excitable membrane is not contractive and a model run to a fixed
   point under a contraction bound cannot show excitability. That is now a stated limit of the claim rather than
   something a 405-way mean was hiding.

Nothing here touches the message-passing encoder's adjacency, which reads neither signs nor weights; that is the change
item 9 of the amendment registers and whose code is not written.

## 28. Answers of 12 October, 20:30

The owner: "Can't exclude all beta blockers … just ones that don't act centrally because beta receptors are all
throughout the brain. I also feel like 5-HT3 antagonists could be useful but might require new brain region so not
sure. psychiatric-adverse-event drugs also sound super useful. Why were they excluded?" Then: "has adenylyl cyclase to
cAMP pathway been conditioned on cell type?"

### 28.1 The beta blockers: the owner is right, and the measurement separates them

The graph's own expression data says so first: `ADRB1` is brain-expressed at 12.7 median TPM and `ADRB2` at 2.5, both
with real connectivity (`PROTEIN:ADRB1` 25 outgoing edges, `PROTEIN:ADRB2` 109). Only `ADRB3` fails (0.20 TPM). So
"not named as centrally acting" was a property of the ATC group name and not of the receptor, and excluding the class
threw away a brain-expressed target the study already carries.

And the drugs separate by measured brain penetration, in the tables the exposure build already reads
(`data/raw/label_review/effect_site_tables/kpuu/`, rat Kp,uu,brain unless stated):

| drug | Kp,uu,brain | reads |
| --- | --- | --- |
| metoprolol | 0.43, 0.64; 0.93 human | reaches the brain |
| propranolol | 0.49, 0.61; 0.42 human | reaches the brain |
| pindolol | 0.11, 0.50; 0.52 human | reaches the brain |
| alprenolol | 0.33, 0.38, 0.77 | reaches the brain |
| oxprenolol | 0.10, 0.20 | partly |
| labetalol | 0.054 | barely |
| nadolol | 0.037, 0.041 | no |
| atenolol | 0.026, 0.036 | no |

A factor of 20 between metoprolol and atenolol, which is the distinction the owner is making and the ATC letter cannot
make. So the rule should not be a class at all:

**Proposed rule, for the owner's approval: a drug is admitted when a mechanism target of it is a brain-expressed node
of the graph and the drug has a measured Kp,uu,brain.** Both halves are properties of the drug's pharmacology and of
the graph, measured before any outcome is looked at, so the rule cannot select on the outcome the way the ATC-name rule
had to be guarded against. It also needs no new threshold: the registered occupancy anchor already turns fu,plasma and
Kp,uu,brain into an unbound brain concentration, so a drug with both gets a real concentration at a real target and a
drug without one gets no occupancy and is not admitted.

Two warnings on the data. The `friden2011_via_chembl` rows give atenolol 2.25 and nadolol 2.63, which are 60 times the
other rows for the same drugs and are recorded in ChEMBL as type `Kp` rather than `K(p,uu,brain)`; the exposure build
takes the median per species, so three rat values survive the outlier, but a drug whose only row came from that file
would be read wrong. And every value above is rodent except the three human ones, so the rule inherits the
species caveat the occupancy anchor already carries.

### 28.2 The 5-HT3 antagonists: my reason was wrong twice, and the real limit is different

I wrote that they "act at the area postrema and on vagal afferents, outside the blood-brain barrier". The data
contradicts both halves.

- **Measured penetration.** Ondansetron Kp,uu,brain 0.19 and 0.283 in rat and 0.481, 0.483 in cynomolgus monkey;
  granisetron 0.13 in rat. Ondansetron's monkey value is above propranolol's rat value. These drugs reach the unbound
  brain compartment.
- **The target is in the brain.** `HTR3A` is brain-expressed at 2.19 median TPM and `HTR3B` at 5.07 in the graph's own
  GTEx annotation.

So the exclusion rested on a claim the project's own data refutes, and no new brain region is needed: the owner's "might
require new brain region" would be the right worry if the receptor sat outside the barrier, and it does not.

**The real limitation is connectivity, not geography.** `PROTEIN:HTR3A` has 10 outgoing edges and `PROTEIN:HTR3B` 7, and
every one of them is `binds` or `member_of`. `binds` is the unsigned relation, so a 5-HT3 antagonist's change has no
signed functional output to propagate: it would enter the graph and stop. That is a statement about the graph, and it is
fixable by wiring the receptor to the cation current it gates, which is the same kind of gap as the 57 channel reactions
of 23.4. Until it is, admitting these drugs adds labels the model has almost no route to explain. Compare `ADRB1`, whose
25 outgoing edges include 3 `activates` into the G-protein cascade.

### 28.3 Why the psychiatric-adverse-event drugs were excluded, and why that was right for two of three

The reason was circularity, and it is worth stating plainly because it is the one argument in section 9.4 that is about
method rather than pharmacology. Montelukast, isotretinoin and ribavirin are known for psychiatric adverse events.
Admitting a drug into the study *because* it causes the study's symptoms selects the drug set on the outcome: the model
is then scored on drugs chosen for having the labels it is asked to predict, and some of its apparent skill is the
selection and not the model. The same argument excluded the first-generation antihistamines whose labels state sedation.

But the argument only bites when the drug has no independent mechanistic claim on admission. Checked against the graph:

| drug | mechanism target | brain-expressed | connectivity of the protein node | Kp,uu,brain |
| --- | --- | --- | --- | --- |
| isotretinoin | `RARA`, `RARB`, `RARG`, `RXRA` | **yes**: 19.3, 6.0, 21.0, 26.3 TPM | `PROTEIN:RARA` 246 out-edges (186 transcriptional), `RARB` 63 | none found |
| montelukast | `CYSLTR1` | **no**: 0.47 TPM (`CYSLTR2` is, at 1.90) | 22 out-edges | none found |
| ribavirin | no central target | — | — | none found |

So the mechanism rule of 28.1 settles all three without appeal to their adverse events: **montelukast and ribavirin
fail it**, the first because its receptor is not brain-expressed and the second because it has no central target, and
the exclusion of those two is not a judgment about selection any more. **Isotretinoin passes the brain-expression
half** on four well-connected nuclear receptors, and the retinoic-acid route to mood is a mechanistic claim rather than
an adverse-event one, so excluding it was wrong on the evidence. It fails the Kp,uu,brain half only for want of a
measured value, which is a gap in the exposure tables rather than a finding about the drug.

Recommended: admit isotretinoin if the owner accepts the mechanism rule with a missing Kp,uu,brain treated as "not yet
measured" rather than "does not penetrate"; keep montelukast and ribavirin out, now for a measured reason.

### 28.4 Adenylyl cyclase to cAMP, conditioned on cell type: at its enzymes and in the propagation, not at the reactions a complex regulates

Three answers, because the question has three parts.

**The enzymes are conditioned, and sharply.** Every adenylyl cyclase isoform node carries a weight per brain cell class
(`data/processed/cell_class_weights/`, 11 classes from the Siletti atlas), and the isoforms separate the way the
literature would have them:

| node | medium spiny neuron | astrocyte | range over the 11 classes |
| --- | --- | --- | --- |
| `ADCY5` | 0.999 | 0.027 | 0.005 to 0.999 |
| `ADCY8` | 0.035 | 0.998 | 0.008 to 0.998 |
| `ADCY2` | 0.278 | 0.999 | 0.006 to 0.999 |
| `ADCY1` | 0.380 | 0.234 | 0.015 to 0.997 |

Over the whole graph, 32,234 of 49,728 nodes (64.8 percent) have a weight that varies across the classes: 95.9 percent
of gene nodes, 96.5 percent of protein nodes.

**The cAMP step itself is not conditioned, and the reason is a gap rather than a choice.** `MAM01419c`, `MAM01419e` and
`MAM01419g` (the cAMP pools) and the reactions that make cAMP — `RCT_392129`, `RCT_111930`, `RCT_442715` — carry 1.0 in
every class. Metabolite nodes are flat by construction, which is defensible. The reactions are not, and the break is
locatable:

| reactions | with a varying class weight |
| --- | --- |
| regulated by a gene or protein node (7,769) | 98.9 percent |
| regulated only by a protein complex (413) | **0 percent — every one is flat** |

The weight reaches a reaction through its catalysing gene, and a Reactome reaction's catalyst is a complex
(`protein_entity`), not a gene. Complexes carry no weight, so the chain gene → protein → complex → reaction breaks at
the complex and 413 reactions fall back to 1.0. Adenylyl cyclase is in that set, because Reactome models it as
`G alpha (s):GTP:Adenylate cyclase`. The fix is available and small: 1,527 of the 1,681 complexes have a member gene or
protein node that already carries a weight, and `member_of` edges give the membership, so a complex can take the weight
of its limiting member and pass it on as any gene-backed reaction does.

**And the conditioning reaches the travel as well as the entry — I wrote otherwise here and was wrong.** The claim
published in this section, that the weights gate only where a perturbation enters, came from reading
`channel_node_weight`'s use on the sustained input and not reading the rest of the loop.
`LinearResponseEncoder.response` applies it twice: once to the input (`node_major_input = node_major_input *
node_weight`, "a class that does not express the perturbed node does not feel it there") and once to the messages
arriving at every node on **every round** (`relation_messages = relation_messages * node_weight`). So each class's
channel does not traverse the same structure: a reaction a class does not express passes nothing on in that class's
channel, which is the physiology the owner asked after ("I think to be true to physiology it does, no?") and it is
already built.

Reading the loop properly leaves a different observation, about the quantity rather than the mechanism. The weight is a
*relative expression* — "its expression relative to its highest class, with a half-saturation at the Human Protein
Atlas detection threshold" (`graph/brain_expression_weights.py`) — and it multiplies at every round, so a path of k hops
through nodes weighted w carries w to the k. A five-hop path through nodes at 0.5 arrives at 0.03 rather than 0.5. What
compounds is a continuous expression share and not a per-round probability that the step occurs, so a long path through
moderately expressed nodes is suppressed by an amount nothing physiological sets, and the suppression grows with path
length, which is the same direction as the reach problem of 27.5. The faithful alternative is a gate rather than a
factor: a node below the detection threshold passes nothing on in that class and a node above it passes everything,
which conditions the travel without compounding a share. That is a change to a registered encoder and is recorded as an
option, not made.

**One thing I checked and will not report as a defect.** I first traced `PROTEIN:DRD2` to a Gs complex in two edges and
`PROTEIN:ADRB1` to a Gi complex, which would have been a serious sign bug: the Gs arm catalyses the cyclase at +1 and
the Gi and Gz arms inhibit it at -1, so coupling that reached both arms would let a D2 antagonist raise cAMP. It was my
own error. The goal set was matched on display names, and Reactome's joint complex names
("(Gi alpha1:GTP:Adenylate cyclase):(G alpha-olf...)") contain both strings. Read properly the coupling is right:
`DRD2` activates `GNAI1`, `GNAI2`, `GNAI3` and `GNAZ`, `ADRB1` activates `GNAS`, and the signs at the cyclase follow.
`ADRB1` also reaches `GNAL` and `GNA14`, which are Reactome's own annotations and not an error either.

## 29. The central-action rule, built and measured (12 October, 20:45)

The owner: "The revised rule seems good for the beta blockers." Built as `experiments/apply_central_action_rule.py`,
writing `configs/centrally_acting_drugs.csv` and `docs/central_action_rule.md`. Nothing is applied to any table.

### 29.1 It works for the beta blockers, and only with a threshold I had left out

**The first run admitted atenolol.** The rule as I put it to the owner says "has a measured Kp,uu,brain", which tests
that a measurement exists and not what it says, so atenolol came through at 0.030 — the drug the rule was asked to
exclude. That is my error and it is worth stating because it is the kind that survives review: the rule read well and
did the opposite of its purpose.

The threshold is now part of the rule, and it is read off the measured distribution of the class rather than chosen.
Within the beta blockers the values fall either side of a gap with nothing measured in it between 0.054 and 0.20:

| verdict at a threshold of 0.1 | drugs |
| --- | --- |
| admitted | propranolol 0.95 (monkey), metoprolol 0.64, pindolol 0.50, oxprenolol 0.20 |
| below the threshold | nadolol 0.037, atenolol 0.030 |
| no measured value | acebutolol, betaxolol, bisoprolol, carteolol, carvedilol, celiprolol, esmolol, labetalol, levobunolol, nebivolol, penbutolol, sotalol, timolol |

That is the separation the owner asked for. The cost is the third row: 13 of the 19 have no measured Kp,uu,brain, so
carvedilol, labetalol, nebivolol, bisoprolol, timolol and sotalol stay out for want of a measurement rather than for a
finding about them.

### 29.2 As a general rule it misfires, and the reason is diagnosable

Over the 924-drug any-ATC pool the rule admits 40 drugs the nervous-system filter had left out. The list is the
argument against generalising it:

> celecoxib, codeine, cyclobenzaprine, dextromethorphan, diclofenac, diltiazem, etoposide, etoricoxib, felodipine,
> flumazenil, flurbiprofen, granisetron, hydrocodone, ibuprofen, indomethacin, isradipine, ketoprofen, loratadine,
> mecamylamine, metformin, metoclopramide, metoprolol, naproxen, nicardipine, nifedipine, nimodipine, nisoldipine,
> omeprazole, ondansetron, oxprenolol, pindolol, pioglitazone, pitavastatin, prazosin, propranolol, sulfasalazine,
> theophylline, valdecoxib, verapamil, warfarin

It admits metformin, warfarin, omeprazole, etoposide and six NSAIDs while leaving carvedilol and timolol out. Two
things cause that, and both are mine to own rather than the owner's to adjudicate:

- **"a brain-expressed target" is almost no constraint.** 757 of the 924 candidates have one, because most drug targets
  are expressed somewhere in the brain: `PTGS1` and `PTGS2` are, so every NSAID passes, and `IMPDH1` is, so ribavirin
  passes — which corrects what I told the owner an hour ago, that ribavirin has no central target. It has one; what it
  does not have is a reason to think the drug acts through it centrally.
- **"has a measured Kp,uu,brain" selects on having been studied for brain penetration.** The drugs with such values are
  disproportionately the reference compounds of brain-penetration studies, which is why metformin and warfarin are
  measured and carvedilol is not. That is the measurement-coverage confound the project already built strata for
  (`evaluation/measurement_coverage_strata.py`), imported into the drug set.

And the rule cannot be applied in both directions: only 89 of the 222 drugs already in the table have a measured
Kp,uu,brain at all, so used as a filter it would turn away 152 of them.

### 29.3 What I would do with it

**Apply it to the beta blockers, which is the scope the owner approved**, and admit the four that pass with their
measured values recorded; keep atenolol and nadolol out on the measurement; list the 13 unmeasured ones as a data gap.
That is six measured verdicts and no judgment.

**Do not generalise it yet**, because of 29.2. What would make it general is a criterion that separates by
concentration at the target rather than by whether a ratio was published, which is exactly what the registered
occupancy anchor computes: θ at a brain-expressed mechanism target, at the brain site. Measured on the drugs where the
full chain exists, that criterion is coherent — 48 of the 52 drugs with a brain-site mechanism occupancy reach 0.1, and
the ordering is pharmacological (cocaine 0.001 and modafinil 0.005 at the bottom, memantine 0.999 and doxepin 1.0 at
the top). But the chain needs therapeutic concentration, fraction unbound, Kp,uu,brain and affinity together, and only
52 of the 222 admitted drugs have all four, so it is not an admission gate today either.

So the honest state: one class settled on measurement, a general rule that needs the occupancy chain extended before it
can be trusted, and the ATC list still unsigned.

## 30. Whether the brain-exposure data can be got accurately (12 October, 21:10)

The owner: "Can you please look to see if there's a viable way to get that data accurately?" Two source passes, written
up in full in `docs/brain_exposure_data_feasibility.md` and `docs/pet_occupancy_feasibility.md`, both under the reading
rules of `CLAUDE.md`. **The short answer is no, and the arithmetic below is why.** One free-looking win turned out not
to be free, and that is the only thing here that is the owner's to decide.

### 30.1 Which link is binding

Over the 222 drugs of the table in use: molecular weight 221, fraction unbound 163, therapeutic concentration 161, a
mechanism-target affinity 115, **Kp,uu,brain 89**. 69 drugs have the first three together and 66 have all four. Dropping
each link in turn: 9 drugs are blocked only by a missing fraction unbound, 7 only by a missing therapeutic
concentration, and **59 only by a missing Kp,uu,brain**. So one link carries the gap, and the question is only about it.

### 30.2 Measured Kp,uu,brain: the literature does not cover these drugs

Only 6 of the 133 drugs without a value appear anywhere in the 34 source tables under any spelling. The reason is
structural rather than a gap in the search: the Kp,uu literature is built on discovery compounds plus about thirty
recurring reference drugs, and the 59 blocked are old marketed central drugs — ten opioids, five triptans, the
benzodiazepines, the anaesthetics, the antiepileptics. A 2025 to 2026 open-access sweep of Europe PMC for `Kp,uu`
returned nine papers, two already in the repository and seven on single compounds. No public Kp,uu dataset was found on
GitHub. Kalvass et al. 2007 remains the one high-value acquisition — its abstract names "opioids, triptans" — and it
could not be retrieved; its address is in the feasibility document for the owner to open.

### 30.3 Human CSF: well covered in principle, not accurate enough, and now quantified

The project's filter excludes CSF deliberately, and the exclusion now has numbers behind it rather than a convention:

- Fridén 2009: Kp,uu,CSF is within 3-fold of Kp,uu,brain for 33 of 39 rat drugs, but "overpredicts K(p,uu,brain) for
  highly effluxed drugs" — the misses are systematic and upward;
- Westerhout 2013: "24 % (21/89) of the P-gp substrates had a CSF-to-brain_ECF concentration ratio larger than 3",
  and quinidine's ratio moved 3.1-fold, 0.72 to 2.22, on P-gp block alone;
- Nagaya 2020, on lumbar CSF, which is the human sampling site: the good P-gp substrates ran more than 3-fold high
  against interstitial fluid, "all of the good P-gp substrates examined";
- Saleh 2021: "lumbar CSF drug concentration is not an accurate surrogate of brain ECF"; human %AAFE 109 percent for
  brain extracellular fluid against 179 percent for lumbar CSF.

And the within-drug spread settles it for this study's purpose. Buprenorphine, one of the 59, has a median CSF-to-plasma
ratio of 3 percent over 56 patients at steady state with a range of 0.35 to 16 percent, which at this repository's
fraction unbound of 0.04 is a Kp,uu,CSF between 0.09 and 4.0 — a 46-fold window on the quantity the occupancy
calculation is trying to resolve. Atogepant moved 10-fold, 1.4 percent at 2 hours against 14.3 percent at 6 hours, from
sampling time alone. Counter-evidence is recorded for honesty: Nagaya 2016 found CSF usable "even for P-gp substrates in
rats", but sampled cisternal rather than lumbar CSF.

### 30.4 Prediction covers everything, and the reason not to use it also indicts data already in use

Nine published models, accuracies as their papers state them: R² 0.53 to 0.73, and 61 to 85 percent of compounds within
2-fold. Every one of them predicts a *rodent* value. The finding that matters is Fagerholm 2022: rat against monkey
R² 0.74 (n=17), rat against human **R² 0.01 (n=13)**. That is not only an argument against predicting the missing 133.
It puts an unquantified species-translation error on the 89 values the project already has, which are largely rodent,
and it should be disclosed wherever the occupancy anchor is read. A prediction is also a fourth provenance class the
grading scheme does not have.

### 30.5 Human PET measures the endpoint directly, and adds five drugs

Of the 133: 23 have a human occupancy study, 18 have a number at a stated dose, 11 are a defensible fraction occupied
at a therapeutic dose, and **5 of those 11 are among the 59** — amisulpride, brivaracetam, buprenorphine, milnacipran
and moclobemide. 92 of the 133 returned nothing at all. No compilation, consortium dataset or tracer database
tabulating human PET occupancy at therapeutic doses across many drugs was found; the nearest in intent, Grimwood and
Hartig 2009, could be read only as an abstract.

Three class findings worth more than the counts:

- **For the benzodiazepines, occupancy is the wrong readout.** "Therapeutic doses of lorazepam were associated with
  < 3% BZ receptor occupancy", with "> 97% receptor reserve", in subjects showing "marked sedation" (Sybirska 1993).
  Zolpidem at twice the hypnotic dose reaches 27 ± 11 percent. The tracer works; the quantity is near zero at clinical
  doses. That is 13 of the 133, and it argues against reading low computed occupancy as weak central action for any
  agonist or positive modulator — including against the study's fixed 0.9 occupancy placeholder.
- **Several classes have no validated human tracer at all**: the voltage-gated sodium channel (eight local anaesthetics
  and six antiepileptics), the barbiturate and general-anaesthetic sites on GABA-A, GABA-transaminase, KCNQ, Cav2.2,
  the melatonin receptors, the human orexin receptors and brain COMT. For those drugs no amount of searching will
  produce a number.
- **A tracer exists but no study of the drug** for all eleven opioid full agonists, six of seven triptans, and eleven of
  thirteen benzodiazepines and Z-drugs.

One lead worth its own pass: Varrone 2022 gives Kp,uu = (f_ND/f_P)·V_ND, so a PET study can yield the missing
Kp,uu itself rather than only an occupancy. And `occupancy_time_courses.csv` already holds occupancy numbers inside the
`supporting_quote` column of 8 rows that it had recorded as negatives for a different question.

### 30.6 The one actionable finding, and why it is not free

**The filter, not the literature, is what blocks five drugs.** The quantity filter in
`experiments/build_drug_exposure_table.py` is `kp,uu,(brain|bbb)|unbound brain`, and the corpus holds these further
spellings of the same quantity, every one of them an unbound brain value already copied into the repository:

| form | file | what it is |
| --- | --- | --- |
| `Kp,uu brain` | jiang2022 | the same quantity, no comma |
| `Kp,uu, whole brain` | svane2024 | eletriptan 0.058, rat, brain slice, primary |
| `Kp,uu,WB (whole brain)` | ballgren2024 | whole brain |
| `Kp,uu,ISF` | nagaya2014 | brain interstitial fluid, the reference quantity |
| `Kpuu,ECF (brain ECF)` | saleh2021 | brain extracellular fluid |
| `Kpuu,BBB` | saleh2022 | rivastigmine 0.733, rat, model input |
| `Kp,uu from AUCbrain/…` and `Kp,uu from VT…` | schou2015 | nicotine, rhesus monkey PET, primary, 8 rows |
| `Kp,uu (reported, cerebral microdialysis)` | ballgren2024 | microdialysis, so interstitial fluid |

Admitting those eight forms while still excluding every CSF spelling (`Kp,uu CSF`, `Kp,uu,CSF`, `Kp,uu,CSFCM`,
`Kp,uu,CSFLV`, `Kp,uu,CM`, `Kp,uu,LV`, `Kpuu,CM`, `Kpuu,LV`, `Kpuu,lumbar`) and every regional one (`Kp,uu,ROI` ×11,
`Kp,uu,STR`) takes the count from 89 to **94 drugs**: nicotine 4.56 (monkey), rivastigmine 0.733, eletriptan 0.058,
brexpiprazole 0.2 (**human**) and cariprazine 1.667.

**And it changes 17 of the 89 values already in use, 5 of them by more than 2-fold**: sulpiride 0.055 to 0.001
(55-fold), donepezil 2.36 to 0.482, clomipramine 2.77 to 8.47, paliperidone 0.11 to 0.305, diphenhydramine 1.05 to
2.52. The cause is not the widening itself but its interaction with the species preference: the new rows are often
monkey values, which rank above rat, so the median is taken over a different set — for sulpiride, two monkey rows
replace four rat rows. So this is a change to data the registered occupancy anchor reads, and it is the owner's to take
or leave rather than a correction to apply quietly.

A first, broader attempt at the widening was worse and is recorded so the mistake is not repeated: excluding any
quantity string that mentioned plasma or blood dropped the legitimate `unbound brain/unbound plasma ratio, in vivo
Cu,br/Cu,pl (homog.)` rows of culot2013, which is why this was measured rather than applied.

### 30.7 What I would do

1. **Take the filter widening, with the 17 changed values published as a diff** beside the 5 gained, so the change is
   visible rather than silent. 94 of 222 is still 42 percent.
2. **Keep the CSF exclusion**, now with 30.3's numbers as its justification instead of a convention.
3. **Disclose the species translation** on the existing 89 values, because of 30.4. This is the finding with the widest
   reach and it is about data already in use.
4. **Use PET as a validation sample for the chain, not a substitute for it.** Budda 2026 compares a computed unbound
   brain concentration against PET for eight D2 ligands and reports RMSE 1.6 to 8.7 percent for four of them and 23.4
   to 27.9 percent for three others, with buprenorphine deviating substantially. That is the right use of 11 numbers.
5. **Accept that the brain-occupancy analysis covers about 70 of 222 drugs and register that**, rather than filling the
   column with values whose error exceeds the effect. The 59 are not missing by oversight; they are drugs the
   measurement literature never covered, and for the benzodiazepines among them occupancy would be the wrong readout
   even if it existed.

### 30.8 Two further Kp,uu,brain sources found on 24 October 2026 (recorded 25 October 2026)

A search made on 24 October 2026 after the PK coverage check (`docs/pk_coverage_check_2026-10-24.md`) found the
Kp,uu,brain column to be the binding constraint (94 of 222 drugs, human for 13). It did not repeat the passes of 30.1
to 30.6 and found no compilation they missed; the conclusion of 30.2 that the gap is structural stands. It found two
papers not in the repository and ruled one out. Every bibliographic fact and quotation below was checked again on
25 October 2026 through the PubMed service (metadata, copyright record and PubMed Central full text); no Kp,uu value
was transcribed from either paper.

| source | what it holds | licence, as read | status |
| --- | --- | --- | --- |
| Zou et al. 2025, *AAPS J* 27(2):52, doi 10.1208/s12248-025-01035-8, PMID 40021548 (`zou2025kpuu`; not the Zou et al. 2025 of *J Chem Inf Model*, PMID 40340403, already in `docs/brain_exposure_data_feasibility.md`) | the abstract: the study analyses "reported Kp,uu,brain, unbound drug concentrations in the brain and IC50 values against pharmacological targets for 17 drugs including anticonvulsants, antidepressants, antipsychotics, and antimicrobials" and "PK and PD profiles of 18 drugs measured from human glioblastoma tumors". Its conclusion bears on the registered occupancy anchor as much as on coverage: a high Kp,uu "does not necessarily translate into adequate target coverage (Cu,brain/IC50)", and it calls for "integrative approaches combining Kp,uu,brain data with comprehensive PK/PD analysis". (PubMed's plain-text abstract drops the subscripts; the symbols are restored here from the paper's title and keywords.) | **not open.** PubMed's copyright record: "© 2025. The Author(s), under exclusive licence to American Association of Pharmaceutical Scientists." No PubMed Central record; no licence recorded. **A correction exists**: *AAPS J* 28(4), 28 May 2026, doi 10.1208/s12248-026-01256-5, PMID 42209871 ("Published Erratum"; PubMed holds no copyright metadata for it), so any value taken must come from the corrected version | for the owner to open, together with its correction: https://doi.org/10.1208/s12248-025-01035-8 and https://doi.org/10.1208/s12248-026-01256-5. Not fetched; the publisher's page was not requested |
| Wanat and Brzezińska 2023, *Membranes* 13(7):623, doi 10.3390/membranes13070623, PMID 37504989, PMC10384010 (`wanat2023chromatographic`) | a chromatographic BBB-permeability modelling paper over 181 active pharmaceutical ingredients "isolated from the pharmaceutical preparations"; its Kp,uu,brain column is a secondary compilation behind one citation: "The third dependent variable, Kp,uu,brain, was collected for only 29 APIs out of all 181 drugs included in the study." (introduction, PubMed Central full text) | **CC BY 4.0, verified**: PubMed Central's record carries "© 2023 by the authors." with the licence https://creativecommons.org/licenses/by/4.0/ | an index to primary sources, not a table to transcribe: taking values from it would add a provenance class the grading scheme does not have. The primary source it cites is the one to read |

Ruled out, and already so recorded: Loryan et al. 2022, *Pharm Res* 39(7):1321, doi 10.1007/s11095-022-03246-6, PMID
35411506 (`loryan2022kpuu`) is a survey of pharmaceutical companies on how they use the Kp,uu concept and holds no
compound table; the repository cites it for its abstract only (section 10), which is right.

One claim of the search is withdrawn here rather than recorded: it named Kalvass et al. 2007 as "still not
retrievable" and an item for the owner. The owner supplied that paper as a PDF on 15 October 2026 and its Table 2 is
transcribed (decision 9.41, `data/raw/label_review/effect_site_tables/kpuu/kalvass2007.csv`), so nothing is owed on
it. The search also noted that single-compound papers of 2024 to 2026 (BI-907828, EKZ-438, AM-8719, the Bällgren
2025 oxycodone antiporter study) add nothing for this drug list.

## 31. Combining the rules, and the extra Kp,uu values kept (12 October, 21:50)

The owner: "What about combining the rules? Yes keep additional kp,uu values."

### 31.1 The extra Kp,uu values are in

`experiments/build_drug_exposure_table.py` now matches the eight further spellings of the unbound-brain quantity listed
in 30.6, with a fluid-or-regional exclusion beside it so no CSF or regional value can enter. Rebuilt:
**89 drugs to 94**, none lost, 16 values changed. The brain-site mechanism occupancy rows go from 122 over 52 drugs to
128 over 55.

| gained | value | species |
| --- | --- | --- |
| nicotine | 4.56 | non-human primate |
| cariprazine | 1.667 | other animal |
| rivastigmine | 0.733 | other animal |
| brexpiprazole | 0.2 | **human** |
| eletriptan | 0.058 | other animal |

The five changes beyond 2-fold, which are the ones to know about: sulpiride 0.055 to 0.001 (55-fold, two monkey rows
now outranking four rat rows), donepezil 2.36 to 0.482, clomipramine 2.77 to 8.47, diphenhydramine 1.05 to 3.02,
paliperidone 0.11 to 0.305. The full diff is in `data/processed/exposure/drug_exposure_v4.csv` against its predecessor
and is reproduced in the decision log. Sulpiride's direction is right — it is a poorly penetrant antipsychotic — but a
55-fold move resting on two monkey values is a species-preference artefact rather than new knowledge, and it should be
read that way.

### 31.2 Combining the rules: the missing half was a claim about the drug

29.2 showed the measured rule admitting metformin, warfarin, omeprazole, etoposide and six NSAIDs while leaving
carvedilol out. The first combination tried was the obvious one and it failed: requiring that the drug **share a
mechanism target with a drug already in the table** does exclude metformin, warfarin, omeprazole and etoposide, and it
also excludes **every beta blocker**, because no admitted drug acts on `ADRB1` or `ADRB2`. It keeps the NSAIDs, whose
`PTGS1` and `PTGS2` are hit as off-targets by drugs already in. Exactly backwards, so it is recorded and dropped.

What the measured halves lack is a claim about the drug, which is what the ATC list carried by hand. So the third half
is the one the six named drugs of `configs/admitted_atc_prefixes_draft.csv` already met — the sentence of the label
that states a central action — supplied as evidence per drug rather than as a group name:
`experiments/read_label_central_action.py`, writing `configs/label_central_action.csv` and
`docs/label_central_action.md`. It reads the pharmacology sections only (mechanism of action, clinical pharmacology,
pharmacodynamics, description) and never the adverse-reaction, warning or indication sections, because admitting a drug
for the psychiatric events on its label is the circularity of 28.3.

**The three halves together, on the drugs this came up over:**

| drug | label claim, drug-specific | brain-expressed target | Kp,uu,brain | verdict |
| --- | --- | --- | --- | --- |
| metoprolol | "crosses the blood brain barrier … CSF … 78% of the simultaneous plasma concentration" | yes | 0.64 | **admitted on all three** |
| propranolol | "Propranolol crosses the blood-brain barrier and the placenta" | yes | 0.95 | **admitted on all three** |
| pindolol | none of its own: 11 matches, all class boilerplate | yes | 0.50 | penetrant, no claim of its own |
| oxprenolol | no US label in openFDA | yes | 0.20 | penetrant, claim unreadable |
| timolol | "a central nervous system sympatholytic action" | yes | not measured | claim, penetration unmeasured |
| atenolol | none | yes | 0.030 | **out on two halves** |
| nadolol | "only minimal amounts of nadolol were detected in the brain" | yes | 0.037 | **out, and the label agrees** |
| labetalol | "Only negligible amounts of the drug crossed the blood-brain barrier" | yes | 0.054 | **out, on the label** |
| sotalol | "Sotalol crosses the blood brain barrier poorly" | yes | not measured | **out, on the label** |
| carvedilol | none | yes | not measured | out for now |
| metformin, warfarin, celecoxib, naproxen, diclofenac, pitavastatin, pioglitazone, sulfasalazine, ribavirin, isotretinoin, verapamil, prazosin | none | yes | various | **out — the misfire is fixed** |
| montelukast | "minimal distribution across the blood-brain barrier" | no | none | out on two halves |
| etoposide | "concentrations are lower than in extracerebral tumors" | yes | 0.164 | **out, on the label** |

So the conjunction does what neither half did alone. It admits two beta blockers on all three halves, gives three
different partial verdicts rather than a false binary for pindolol, oxprenolol and timolol, and turns the twelve
misfires out on the claim half. It also produces something the measured halves could not: **positive evidence for
exclusion**. Nadolol, labetalol, sotalol, montelukast and etoposide are now out because their own labels say they do
not reach the brain, which is stronger than being out for want of a measurement. And isotretinoin, which 28.3 said I
had wrongly excluded, makes no central-action claim on its label — so that correction of mine is itself corrected.

### 31.3 The screen's limits, both found by reading its own output

Two bugs, in succession, and both would have changed the answer:

- **It counted four negative sentences as positive.** The first version looked for a negative word immediately before
  the verb, and labetalol's "Only negligible amounts of the drug crossed the blood-brain barrier", nadolol's "only
  minimal amounts … detected in the brain", sotalol's "crosses the blood brain barrier poorly" and montelukast's
  "minimal distribution across the blood-brain barrier" all put it elsewhere. Negatives are now matched anywhere in the
  sentence and outrank positives, which is what moved nadolol to the correct verdict.
- **Class boilerplate makes every beta blocker positive.** "The mechanism of the antihypertensive effects … has not
  been established; factors may include … vasomotor centers in the brain" appears on all of their labels and says
  nothing about the drug in hand. Pindolol has eleven matching sentences and not one of its own. And a combination
  product put metformin's only match on a sentence about **glipizide**, which itself says nothing was detectable in
  brain.

And a recall limit, measured on a control: metoclopramide is in the admitted list with a hand-read quote from openFDA
set `0034a97a-fb05-418a-a234-de278907cd2a`, and this screen returns "no such sentence" for it at a limit of three
labels and still at eight. So the screen misses a sentence that provably exists.

**What follows for how the combination is used.** The screen's negatives are evidence and can be taken as they stand:
they are direct quotations saying the drug does not reach the brain. Its positives are a shortlist, because of the
boilerplate and the combination-product problem, and the handful of drugs that matter should have their sentence read
rather than counted. That is five or six drugs, not nine hundred, so the rule stays a measurement with a short reading
attached and not an automated gate.

### 31.4 What I would register

A drug outside the nervous-system code is admitted when all three hold: its label states a central action in a
pharmacology section, in a sentence about that drug and read rather than counted; a mechanism target of it is
brain-expressed in the graph; and its measured Kp,uu,brain is at least 0.1. A drug whose label states that it does not
reach the brain is excluded whatever the other halves say. On this evidence that admits metoprolol and propranolol, and
holds pindolol, oxprenolol, timolol and carvedilol with the specific thing each is missing recorded, which is a better
state than either the ATC list or the measured rule left them in.

## 32. Two sources read for the allele perturbations (16 October 2026)

Decision 9.54 (d) makes the allele the perturbation, with Orphanet's typed associations as the first source of a
disease's mechanism and Gene2Phenotype's curated mechanism as the second (`docs/allele_perturbations.md`). Both terms
were read again before either file entered a build.

| source | used by the study | terms, in the provider's words | where it was read |
| --- | --- | --- | --- |
| Orphadata product 1 | yes, from 16 October (the OMIM alignment of each Orphanet disorder) | `<FullName lang="en">Creative Commons Attribution 4.0 International</FullName>`; `<ShortIdentifier>CC-BY-4.0</ShortIdentifier>`; `<LegalCode>https://creativecommons.org/licenses/by/4.0/legalcode</LegalCode>` | the `Availability` element at the head of `en_product1.xml` (JDBOR date 2026-06-23), the provider's own statement in the data file |
| Gene2Phenotype | yes, from 16 October (section 11.2 listed it as a candidate) | "The G2P dataset is released under the Creative Commons Attribution 4.0 (CC BY 4.0) licence. If publishing work using G2P data, we request that you cite the latest G2P publication." | `src/views/ResponsibleHandoverView.vue` in `EBI-G2P/gene2phenotype_web`, commit b5542af of 16 October 2026, the source of the page the site draws with a script; the same sentence as on 11 October |

Two refusals and one route, recorded as the working rules ask:

- The static release directory, `ftp.ebi.ac.uk/pub/databases/gene2phenotype/G2P_data_downloads/`, is disallowed for
  automated readers by its robots file. It was not read, and no mirror of it was sought.
- The download used is the one G2P's Data Download page gives for all panels, "curl -L -o AllG2P.csv
  https://www.ebi.ac.uk/gene2phenotype/api/panel/all/download", whose robots rules admitted it. The same page says
  "Downloads are created on the fly to provide the latest information", so the file is pinned by its hash and date
  (`docs/data_sources.md`), not by a release.
- The record of decision 9.54 of 16 October said G2P's licence was "not yet verified". It had been verified on 11
  October (section 11.2); that sentence was wrong, and the decision log carries the correction.


## 33. A research report on further label sources, checked against this review (17 October 2026)

On 17 October 2026 a web research run started for the owner returned a report that ranks five further sources of
perturbation-to-symptom evidence and says it could not read this review or `docs/alternative_sources.md`. This section
checks each proposal against what the repository already holds, reads its central claims at the providers' own
sources and measures the one that is new. The report's words are quoted only where this section tests them. Nothing
was added to the build; the decision is 9.73.

### 33.1 What the repository already holds

| proposal (the report's rank) | what the repository holds | standing |
|---|---|---|
| 1. "move from OnSIDES v3.1.1 to the current release" | v3.1.1 pinned (`docs/data_sources.md`); `docs/alternative_sources.md` found on 3 October that "git tags v3.2.0 and v3.2.1 (both 2026-04-28) are code/model releases ... with no release asset"; label section, extraction score, label count and country are already rubric features (`docs/onsides_label_slice.md`) | no newer data release, and a release from the newer model would lose precision (33.2) |
| 2. Genebass and AstraZeneca burden statistics | `docs/pathway_test_options.md` (8 October) proposed Genebass for test 7, a module-level test, with "coverage of the items not verified" and its licence "not verified" | new as a label source; licence, items and agreement with the labels in 33.3 |
| 3. a set of placebo-controlled trial results, "starting with EAGLES" | `configs/placebo_negative_weights.csv` weights 61 pairs by their placebo arms from label tables (section 15); decision 9.60 reads trial outcome measures for the therapeutic direction | partly covered (33.4) |
| 4. DECIPHER/DDD with Gene2Phenotype | DECIPHER read in section 11 (bulk data under a data access agreement; the downloads page refused); Gene2Phenotype in use, its licence verified in section 32, so the report's "The licence of the DD panel could not be verified" is behind this review | covered |
| 5. MGI behavioural phenotypes | MGI's licence verified in section 11 ("MGI data and annotations are licensed under a Creative Commons Attribution 4.0 International License"); IMPC in use; MGI's literature-curated annotations not used | not weighed here |
| OFFSIDES and TWOSIDES, "Do not add them" | left out in sections 3, 6 and 11 (out of date; no licence stated for the data) | agrees |
| copy-number variant cohorts (22q11.2, 1q21) | decision 9.13: no multi-gene perturbations, a disclosed gap | new; not read here |
| Canada Vigilance | not used; Health Canada's archived monographs are (9.34) | new (33.5) |

### 33.2 OnSIDES: no newer data release, and the newer model trades precision for recall

Read in the provider's repository, `github.com/tatonetti-lab/onsides`, through git (HEAD fe6a4a4 of 4 August 2026; the
GitHub interface for other repositories is closed to this session):

- The counts the report gives for "the current release" are text carried over. The README at v3.1.1 already read
  "currently contains more than 7.1 million drug-ADE pairs for 4,097 drug ingredients extracted from 51,460 labels
  ... as of April 2025", and commit 50cf3d2 of 22 April 2026, "Update README data date from April 2025 to April 2026",
  changed only the date. This repository measured the 3.1.1 data as 6,928,666 mentions over 41,119 labels and 1,866
  ingredients (`docs/data_sources.md`).
- v3.2.0 and v3.2.1 (both 28 April 2026) are a model and a fix. The v3.2.0 tag message reads "Unified PubMedBERT model
  for all sections (AR, BW, WP) replaces three separate models, with per-section classification thresholds" and "TAC
  F1: 89.87 (up from 87.54), Recall: 94.68 (up from 84.08)". No commit since v3.1.1 records a data release.
- The hold-out precisions the report quotes belong to that model: the README introduces the 30-label hold-out table
  with "A single fine-tuned PubMedBERT model trained on all sections is used for OnSIDES", and gives precision 0.871
  (Adverse Reactions), 1.000 (Boxed Warning) and 0.789 (Warnings and Precautions). The report's summary line,
  "precision on an independent 30-label hold-out is only 0.756–0.871", joins an F1 (0.756, Warnings and Precautions)
  to a precision. On the TAC 2017 set the README gives the v3.2.0 model a precision of 85.52 against 91.29 for "OnSIDES
  v2/3.0.0", with recall 94.68 against 84.08: a data release from the newer model would add recall and lose precision,
  which is the wrong trade for labels.
- The data licence file was written after the release. LICENSE-DATA first appears in commit 40c1f4f of 4 August 2026,
  "updated the license for OnSIDES data"; the v3.1.1 tree holds only the MIT LICENSE. The added file covers "all data
  files distributed as part of OnSIDES releases", so the CC BY 4.0 reading in `docs/data_sources.md` holds, on a
  statement made after v3.1.1 was released.

### 33.3 Genebass: licence verified, items read, and the labels agree with it at about the chance rate

**Licence.** The terms page, `app.genebass.org/terms`, is drawn by the site's script, and its text is in that script
(`https://app.genebass.org/main-ed3ab9ea1857efb02221.js`, read 17 October 2026 with `experiments/read_public_page.py`,
SHA-256 0cd84d999fa414e9e9fec48d3f553613c9999166cfca1a1e96fc8165bd59ac8d; the site serves no robots file): "The
association results data produced by genebass are available under the Creative Commons Attribution 4.0 International
(CC BY 4.0) license. We request that you acknowledge and give attribution to both the manuscript below and the UK
Biobank, and link back to the relevant page, wherever possible." The same page: "use of this data is bound by all terms
of usage of the UK Biobank", and users "are bound by obligations agree to not attempt to re-identify participants".

**Access.** The bulk tables sit in a requester-pays bucket: `https://storage.googleapis.com/ukbb-exome-public/500k/results/pheno_results.txt.bgz`
answers "Bucket is a requester pays bucket but no user project provided.", so a bulk download bills a Google Cloud
project, which would be the owner's to supply. The browser's own interface, `https://main.genebass.org/api`, serves
the phenotype list and, per item and burden set, a gene-level table with BETA_Burden and Pvalue_Burden and no carrier
count or standard error.

**Items.** The phenotype list (`https://main.genebass.org/api/phenotypes`, 4,529 analyses, read 17 October 2026,
SHA-256 1e7332eb6820dc63c3632757f77dac8ea10e439f81c6b6422adb730c8e68e0ad) holds none of the touchscreen mood items the
report names ("mood swings, irritability, sleeplessness, low interest"): no analysis of mood swings (UK Biobank field
1920), miserableness (1930), irritability (1940), fed-up feelings (1960), worrier (1980) or loneliness (2020). It holds
insomnia (1200), daytime dozing (1220, which Genebass names narcolepsy_1220_binary), the online mental health
questionnaire's recent-symptom items (about 128,000 respondents: 20505 irritability, 20506 nervousness, 20509 worry,
20510 depressed mood, 20514 lack of interest or pleasure, 20519 tiredness, and 20511, 20517 and 20518, which each join
two directions), the unusual experiences (20463 "Ever heard an un-real voice", 2,205 cases; 20471 "Ever seen an
un-real vision", 4,082; 20468, a conspiracy against self, 999; 20474, un-real communications or signs, 880), 20501 (a
period of mania, 5,284 cases), 20502 (a period of extreme irritability, 32,412) and fluid intelligence (20016). The
hallucination, paranoia and delusion constructs therefore have human items, with few cases.

**Agreement with the labels.** `experiments/measure_genebass_label_agreement.py` maps 15 items to 11 constructs
(left out: 20534 and 20535, asked about the worst episode of depression only, and the two-direction items) and reads
the pLoF burden table of each (pages read 17 October 2026, kept in `data/raw/public_pages/genebass_2026-10-17/`). Of
2,931 pairs of a gene labelled "induces" and an item of its construct that Genebass tested, 122 show a nominal
association (P_Burden below 0.05) in the symptom direction, against 109.6 expected at each item's rate over all the
genes it tested (ratio 1.11). Split by the label's allele class: loss-of-function labels 46 against 42.4 (ratio 1.08,
one-sided binomial p 0.31), the rest 76 against 67.2 (1.13, p 0.15). Split by Gene2Phenotype's allelic requirement:
monoallelic genes 31 against 25.0 (1.24, p 0.13), biallelic genes 35 against 29.5 (1.19, p 0.17). The one item with a
visible excess is fluid intelligence, 31 against 21.4. A gene enters once per item of its construct, and the items of
one construct correlate, so the p values are descriptive.

So even for genes whose disorders need one damaged copy, single-gene burden on these items barely separates the
labelled genes from the rest. As a gene-level soft prior, Genebass would add mostly noise, and its gene-level table
cannot give a measured absence in per-carrier units. The use that survives is the one `docs/pathway_test_options.md`
proposed: a module-level test, where pooling over a module's genes gives the power one gene lacks. The report's point
about dose stands: the carriers are mostly heterozygous, and the perturbations here carry no zygosity.

### 33.4 A trial set: EAGLES read

According to PubMed, EAGLES randomised 8,144 smokers; "In the non-psychiatric cohort, 13 (1·3%) of 990 participants
reported moderate and severe neuropsychiatric adverse events in the varenicline group, 22 (2·2%) of 989 in the
bupropion group, 25 (2·5%) of 1006 in the nicotine patch group, and 24 (2·4%) of 999 in the placebo group", and in the
psychiatric cohort "The varenicline-placebo and bupropion-placebo RDs were 1·59 (95% CI -0·42 to 3·59) and 1·78 (-0·24
to 3·81), respectively" (Anthenelli et al. 2016, [doi:10.1016/S0140-6736(16)30272-0](https://doi.org/10.1016/S0140-6736(16)30272-0)).
Varenicline and bupropion are drug perturbations with 24 and 26 label records in `data/processed/evidence_full_v5`,
among them anxiety, agitation, depressed mood and hallucinations. The trial's endpoint is "a composite measure of
moderate and severe neuropsychiatric adverse events", so it reaches a construct only through its component table,
which the abstract does not give. A set read from trial publications would be held out, with its confidence
intervals, beside the label-table arms already in the build.

### 33.5 Canada Vigilance

The Open Government Portal's record of the Canada Vigilance Adverse Reaction Online Database
(`https://open.canada.ca/data/en/dataset/9cbaef00-b52c-4a70-9fed-d9aa8263ab74`, read 17 October 2026, SHA-256
c41a064dd5a15969a7a9602879fc9584d269a553aeb435de2d2901f450e3bef3) states "Licence: Open Government Licence - Canada"
and "Maintenance and Update Frequency: Quarterly", record modified 2025-12-19. It would replicate the FAERS
disproportionality prior (`docs/faers_disproportionality_evidence.md`) and shares the biases of spontaneous
reporting; it is not independent evidence of truth.

### 33.6 Not read here

The AstraZeneca PheWAS portal (its licence and items), the terms of JADER and VigiBase, the copy-number cohort papers
and the report's remaining references.


## 34. Sources read for the label-negative sources (22 October 2026, decision 9.92)

The owner asked for negative labels, which are "as important as positives here for fitting the priors to the truth".
Three sources were read for them, each for its terms and for the sentences the code and the curated table rest on.

| source | terms or statement, in the provider's words | where it was read |
| --- | --- | --- |
| Phenopacket Store, release 0.1.27 | "BSD 3-Clause License"; "Copyright (c) 2022, Monarch Initiative"; "Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met" | the `LICENSE` file at tag 0.1.27 (commit 3f3619800b2c), fetched with git from github.com/monarch-initiative/phenopacket-store |
| GA4GH Phenopacket schema 2.0.0, PhenotypicFeature | "This element is a flag to indicate whether the phenotype was observed or not." "Therefore it is only required in cases to indicate that the phenotype was looked for, but found to be absent." | phenopacket-schema.readthedocs.io/en/2.0.0/phenotype.html, a search result, read with the fetch tool |
| ClinicalTrials.gov results checklist, adverse events | "Method for AE assessment—Systematic Assessment (e.g., solicited by a questionnaire)"; "Non-Systematic Assessment (e.g., unsolicited)"; "Frequency above which OAEs will be reported (0–5%)" | cdn.clinicaltrials.gov/documents/data-prep-checklist-ae.pdf, a search result, read with the fetch tool |
| ClinicalTrials.gov robots file | "User-agent: *" followed by "Disallow: /api/" (with "Allow: /api/int/" and "Allow: /api/seo/" for the site's own pages) | clinicaltrials.gov/robots.txt, read from the shell |
| Cholesterol Treatment Trialists' Collaboration, Lancet 2026 (PMID 41655587) | "Adverse event data from blinded randomised trials do not support causal relationships between statin therapy and most of the conditions (including cognitive impairment, depression, sleep disturbance, and peripheral neuropathy) listed in product labels as potential undesirable effects." "Our analyses do not support a causal role of statins for the vast majority of events listed as undesirable effects in statin SmPCs, including sleep disturbance, memory loss, sexual dysfunction, depression, and interstitial lung disease, which were previously listed by at least one regulatory agency as a potential statin class effect." | the abstract and the full text of PMC7619005 through the PubMed service |
| the same, web appendix | webfigure 1c, statin (n=62028) against placebo (n=61912): "Cognitive or memory impairment 616 (0.2) 639 (0.2) ... 0.96 (0.86 − 1.07)"; "Depression 1910 (0.7) 2016 (0.8) ... 0.95 (0.89 − 1.01)"; "Sleep−related disorders 1728 (0.7) 1731 (0.7) ... 1.00 (0.93 − 1.07)"; the regimen key of Table 1: "S indicates simvastatin, P indicates pravastatin, F indicates fluvastatin, A indicates atorvastatin, R indicates rosuvastatin, and L indicates lovastatin" | Europe PMC's supplementary-files and full-text services for PMC7619005, read with `experiments/read_public_page.py` (appendix archive sha256 2d0b56bd827778f5...) |

Four statements behind the minimum ages of `configs/symptom_minimum_assessment_age.csv` were read the same day: the HPO
definitions of Global developmental delay ("This term should only be used to describe children younger than five
years of age.") and of Adult onset ("Onset of disease manifestations in adulthood, defined here as at the age of 16
years or later."), in hp.obo release 2026-09-01; and through the PubMed service the abstracts of Egger et al. 2006
(PMID 16601400: "a reasonably reliable standardized measure of DSM-IV psychiatric symptoms and disorders in
preschoolers for use in both research and clinical service evaluations of preschoolers as young as 2 years old") and
Kaufman et al. 1997 (PMID 9204677: "Subjects were 55 psychiatric outpatients and 11 normal controls (aged 7 through 17
years).").

One refusal, recorded as the working rules ask. The ClinicalTrials.gov robots file disallows `/api/` for every
reader, and a research pass's shell reader was refused there on 22 October. Nothing under `/api/` was read in this
pass. The existing fetcher sends its requests to `/api/v2/studies` without reading the robots file; whether it may go
on doing so, since the API is the provider's documented programmatic service while its robots file turns readers away
from it, is the owner's to rule (decision 9.92). The assessment types were therefore to be measured from the
fetcher's per-drug cache alone, and no cache was on the machine on 22 October. The second route tried was the
ClinicalTrials.gov connector: its study record (`get_trial_details` for NCT02389816, a placebo-controlled
vortioxetine trial with results) carries no adverse-event module, so it cannot say how a term was collected. AACT, the
Clinical Trials Transformation Initiative's database of the same records, was not used: it is a copy of the records
the robots rule covers, which the working rules do not admit as a route around a refusal. No text on any page read
was addressed to an AI assistant.

## 35. Sources read for the mouse sources beyond IMPC (24 October 2026, decision 9.93)

Every page below was read with `experiments/read_public_page.py`, which read each site's robots file first; none of
the sites asked whether the visitor was human.

| source | terms or statement, in the provider's words | where it was read |
| --- | --- | --- |
| MGI copyright and licensing | "MGI data and annotations are licensed under a Creative Commons Attribution 4.0 International License (CC-BY)." and "The Mammalian Phenotype (MP) Ontology, the Mouse Developmental Anatomy (EMAPA) Ontology, and the Mouse Adult Anatomy Ontology (MA) are products of MGI and are licensed under a Creative Commons Attribution 4.0 International" | www.informatics.jax.org/mgihome/other/copyright.shtml; the host served no robots file |
| MGI reports | `MGI_PhenoGenoMP.rpt`, `MGI_PhenotypicAllele.rpt` and `MPheno_OBO.ontology` from www.informatics.jax.org/downloads/reports/; the allele report's header: "Allele symbols are usually of the form xxx<yy>, where the <> enclose the part of the symbol that is superscripted." and "Transgene insertions, with symbols of the form Tg(aaa)##bbb, are included in this listing, but notably have no corresponding gene marker." | the files themselves; the ontology's header reads "data-version: releases/2026-09-23/mp.obo", and the release asset of tag v2026-09-23 on GitHub has the same SHA-256 |
| SFARI Gene terms | "All data on SFARI Gene are derived from sources that are in the public domain, and we encourage users to include such data in their publications, with appropriate citation of the primary data source, the SFARI Gene website, and relevant publications describing SFARI Gene." The terms also say "The materials contained in this website are protected by applicable copyright and trademark law" and ask users not to "attempt to circumvent the security features of this website"; nothing in them bans reading or using the data | gene.sfari.org/terms-and-privacy/ ("Version 1 Effective Date: June 22, 2017"); the robots file disallows only `/wp/wp-admin/` |
| SFARI Gene mouse-model pages | 269 pages, one per gene of the module's gene list (`download-csv.php?api-endpoint=animal-genes`), each naming "Latest Release: 2026 Q2" | gene.sfari.org/database/animal-models/genetic-animal-models/<GENE>/Mus+musculus; pinned in `data/raw/sfari/manifest.tsv` |
| ChEMBL 37 preferred names | the preferred names of 21 drugs SIDER 4.1 names by a truncation or a code (vortioxetine for "Lu" among them), listed with where each was read in `configs/sider_drug_name_corrections.csv` | the pinned `data/raw/chembl/molecule_parents.json` and the ChEMBL connector |

Alzforum was not used: its terms of service forbid data mining (the owner, 24 October 2026). One refusal: PubChem's
robots file disallows its `/rest/` path for automated readers, so a compound's PubChem title was not read for the
drug names; ChEMBL was the second source. No text on any page read was addressed to an AI assistant.

## 36. Sources read for the species beyond mouse (24 October 2026, decision 9.94)

Every page and file below was read with `experiments/read_public_page.py` unless named otherwise; no page read was
addressed to an AI assistant.

| source | terms or statement, in the provider's words | where it was read |
| --- | --- | --- |
| Alliance of Genome Resources | "Most Alliance data is available under CC0 1.0 Universal (Public Domain Dedication)." "Some datasets may use CC-BY 4.0 (attribution required)." | registry.opendata.aws/alliance-genome-resources (a search result, read with the fetch tool); the orthology file's header: "Orthology Filter: Stringent", "Alliance Database Version: 9.0.0" |
| RGD | Bioregistry's license field for RGD: "CC-BY-4.0" | bioregistry.io/rgd (a search result, read with the fetch tool); RGD's citing page refused by its robots file |
| FlyBase | "All annotations and data produced by FlyBase that are accessible from flybase.org are distributed under a Creative Commons Attribution 4.0 International License (CC BY 4.0)." | flybase.org/wiki/FlyBase:About |
| ZFIN | "ZFIN data and data annotations are licensed under a Creative Commons Attribution 4.0 International License" | zfin.org/warranty.html |
| WormBase | "Permission to use the information contained in this database was given by the researchers/institutes"; "Users of the database are solely responsible for compliance with any copyright restrictions" | wiki.wormbase.org/index.php/WormBaseWiki:Copyrights (a search result, read with the fetch tool) |
| Fenckova et al. 2019, supplement | "Corrected p-values < 0.05 were considered significant (padj)"; the knockdowns used "w1118; 2xGMR-wIR; elav-Gal4, UAS-Dicer-2 (panneuronal)" | the supplement PDF (mmc1) the owner attached |
| Fenckova et al. 2019, licence (Fable recheck, 25 October 2026) | "© 2019 Society of Biological Psychiatry. Published by Elsevier Inc. This is an open access article under the CC BY-NC-ND license (http://creativecommons.org/licenses/by-nc-nd/4.0/)." | page 294 of the publisher's PDF, deposited as "Publisher's version" in the Radboud Repository (hdl.handle.net/2066/206148; sha256 first 16 12d54635d0a976be); the same licence in Crossref's, Europe PMC's and OpenAlex's records of the DOI. biologicalpsychiatryjournal.com refused by its robots file; sciencedirect.com answered 403; PubMed's copyright record and the PMC author manuscript page carry only the copyright line, which the reading of 25 October 2026 on a non-Fable model had taken for "All rights reserved" |

Refusals: downloads.wormbase.org and wormbase.org answered with a check that the visitor is human ("Just a moment...
Enable JavaScript and cookies to continue"); EBI's FTP mirror of the same release was read instead. rgd.mcw.edu's
robots file disallows its citing page. PubChem's `/rest/` path stays refused (section 35). genepile.com was not used: it
serves an expired certificate issued for another domain.

## 37. Nine papers the owner supplied as publisher PDFs (26 October 2026, decisions 9.79, 9.97, 9.20, 9.99)

Four rechecks had stalled on the same obstacle: the papers the rows rest on are pre-2003 subscription articles, or
Elsevier and Wiley reviews, and **no open route served any of them**. The Fable passes of 26 October 2026 tried, for
each, the PubMed record, Europe PMC, PubMed Central and the publisher's own site, and recorded the outcome: Hill et
al. 1997 has no abstract in the PubMed record, is `inEPMC: N` and `isOpenAccess: N` in Europe PMC, and
`pharmrev.aspetjournals.org` refuses automated readers by its robots file, while its DOI resolves to a redirect stub;
Taussig et al. 1994 has no PMC record and `jbc.org` refuses automated readers by its robots file; Kühn 1996,
Leopoldt 1997, Hermans 2003, Kenakin 1997, Fukami et al. 2018 and Parma et al. 1995 carry no PMC identifier at all,
so only their abstracts could be read; and the Wiley connector in the session that needed Fukami requires an
authorisation the session cannot give itself. Schöneberg and Liebscher 2021 is the case worth remembering: **it is an
open-access article under CC BY-NC 4.0 and still had no PMC identifier on its PubMed record**, so an open licence did
not make it openly readable.

**The owner supplied the nine files on 26 October 2026**, eight at 17:40 UTC and Parma et al. 1995 at 17:42 UTC, as
the publishers' own PDFs. They are pinned in `data/raw/supplied_papers/`, each beside a `.pin.json` holding its
citation, PubMed identifier, DOI, byte count and SHA-256. **`data/raw/` is gitignored: the files are not
redistributed and never enter the repository.** Only quoted sentences do. Every identity below was confirmed against
the file's own first page by the Fable pass of 26 October 2026; all nine pins were correct.

Each file was converted with `pdftotext` for searching, and **every number, table row and licence line quoted into
the repository was then checked against the page image**, because two of the files (Kühn 1996 and Taussig 1994, both
"Acrobat Capture" optical character recognition) render H₁ and H₂ alike as "H," and B<sub>max</sub> as "B,,". One
sentence turned on it: Taussig et al. 1994 p. 6096 reads "Activated G<sub>qα</sub> (300 nM) did not inhibit type I
adenylyl cyclase", which the extracted text leaves equally consistent with G<sub>zα</sub>; the page image settles it
as **Gq**, so the paper says nothing about Gz and must not be cited for it.

| source | terms or statement, in the provider's words | where it was read |
| --- | --- | --- |
| Kühn et al. 1996, Mol Endocrinol 10:1697–1707 (PMID 8961278) | "Copyright © 1996 by The Endocrine Society" — a copyright line only; the file carries no licence or reuse statement. **Licence unverified.** Quoted for the receptor densities: "a K<sub>d</sub> of 1.99 ± 0.25 nM and a binding capacity (B<sub>max</sub>) of 0.93 ± 0.24 pmol/mg membrane protein"; "It is noteworthy that the latter B<sub>max</sub> value only moderately exceeds H₂ receptor densities considered to be physiological (200–300 fmol/mg protein) (14)"; "These results allow calculation of a density of 83,000 receptors/cell for the H₁ receptor and 26,000 for the H₂ receptor"; Table 1's COS-7 B<sub>max</sub> values of 198–381 fmol/mg under each co-transfected Gα; "it was noted that changes in histamine-induced effector activity did not correlate with changes in receptor density"; and, for the guinea pig heart assay, "It was not possible to eliminate this effect by prior addition of either the H₁ receptor-specific antagonist diphenhydramine or the H₂ receptor-selective antagonist cimetidine. Simultaneous addition of both antagonists, however, precluded histamine-induced activation of G<sub>q/11</sub>" | the masthead of p. 1697 and pp. 1698, 1702–1703, 1706–1707 of the supplied PDF (sha256 first 16 `39bd7383dc8cad54`). Reference 14, the source of the "physiological" 200–300 fmol/mg, is "Smit M 1995 Dynamic Regulation of the Histamine H₁ and H₂ Receptors. PhD Thesis, ... Vrije Universiteit, Amsterdam", an unpublished thesis |
| Leopoldt et al. 1997, Naunyn-Schmiedeberg's Arch Pharmacol 356:216–224 (PMID 9272728) | "© Springer-Verlag 1997" — a copyright line only. **Licence unverified.** Quoted for the densities and for the authors' own characterisation of them: "a K<sub>d</sub> value of 18.6 nM and a B<sub>max</sub> of 280 fmol/mg of protein" for ³H-tiotidine binding to H₂-receptor-infected membranes at 28 h; "a receptor density (B<sub>max</sub>) of 1,700 fmol/mg protein. Despite this high receptor density, in the presence of agonist we failed to detect a functional coupling of overexpressed receptors to G proteins"; and "This allowed coupling of histamine receptors to G proteins and resulted in receptor densities in Sf 9 membranes which were close to physiologically relevant concentrations as assessed by receptor binding of specific ligands" | the header of p. 216 and pp. 220, 221, 223 of the supplied PDF (sha256 first 16 `502d2c704d7338a0`) |
| Hill et al. 1997, Pharmacol Rev 49:253–278 (PMID 9311023) | "Copyright © 1997 by The American Society for Pharmacology and Experimental Therapeutics" / "Printed in U.S.A." — a copyright line only. **Licence unverified.** Read to settle whether it supports the Gq/11 annotation of HRH2 that decision 9.79 is about. It does not: "It is generally accepted that histamine H₂-receptors couple to adenylyl cyclase via the GTP-binding protein G<sub>s</sub>"; "Interestingly, the H₂-receptor–stimulated calcium and inositol trisphosphate responses in these cells were both inhibited by cholera toxin treatment (but not by pertussis toxin)"; "It should be noted, however, that no effect of H₂-agonists was observed on inositol phosphate accumulation or intracellular calcium levels in CHO cells transfected with the human H₂-receptor (Leurs et al., 1994a)". The string "Gq" occurs **once** in the whole review, in the **H1** section: "The primary mechanism by which histamine H₁-receptors produce functional responses in cells is the activation of phospholipase C via a pertussis toxin-insensitive G-protein that is probably related to the G<sub>q/11</sub> family of G-proteins" | the masthead of p. 253 and pp. 262 (section II.D, H1) and 266 (section III.D, H2) of the supplied PDF (sha256 first 16 `ccc30c7c58b87ce0`). The review cites neither Kühn et al. 1996 nor Leopoldt et al. 1997 |
| Taussig et al. 1994, J Biol Chem 269:6093–6100 (PMID 8119955) | "© 1994 by The American Society for Biochemistry and Molecular Biology, Inc." at the masthead, and at the foot of the same page "**This is an Open Access article under the CC BY license.**" — **CC BY, verified on the publisher's own page; the page states no version number.** Quoted per isoform: "Neither adenylyl cyclase distinguishes among the three related G<sub>iα</sub> proteins"; "Maximal inhibition is achieved at 100–300 nM concentrations of the proteins; the extent of inhibition is 50% with Ca²⁺/calmodulin and only 20% with forskolin"; "G<sub>oα</sub> is approximately 10 times less potent"; "This is the only form of adenylyl cyclase studied to date that can be inhibited by G<sub>oα</sub>"; "G<sub>oα</sub> has no obvious effect on types V or VI adenylyl cyclase"; "Activated G<sub>qα</sub> (300 nM) did not inhibit type I adenylyl cyclase"; "it is conceivable that G<sub>iα</sub> might inhibit type II adenylyl cyclase under some condition not tested in the present experiments"; and, against the review generalisation, "stimulating activity dramatically in the presence of G<sub>sα</sub> (but not forskolin)" | the masthead and foot of p. 6093 and pp. 6094–6100 of the supplied PDF (sha256 first 16 `d62aabbc4bbabbba`). The open-access line is a later publisher addition below the 1994 masthead. The paper states a species for **type VI only** ("A cDNA that encodes canine type VI adenylyl cyclase") and **does not test Gα-z at all** |
| Hermans 2003, Pharmacol Ther 99:25–44 (PMID 12804697) | "© 2003 Elsevier Science Inc. **All rights reserved.**" — stated explicitly; not an open licence. **Licence read, and it is all rights reserved.** Quoted on whether multiple coupling is an abundance artefact: "emergence of a dual signalling was found to depend on the receptor expression level (Cordeaux et al., 2000; Eason et al., 1992; Zhu et al., 1994), suggesting that overexpression of the membrane receptor would favour additional coupling with the most abundant G-protein (frequently G<sub>i/o</sub>)"; "many recent studies indicate the existence of dual or multiple coupling in models where the GPCR is constitutively expressed"; "it is also suggested that disruption of the cellular organisation may favour the promiscuous coupling of GPCRs"; "the natural occurrence of promiscuous coupling of a large number of GPCRs remains a question of debate"; and the conclusion, "there is now clear evidence that this promiscuous coupling is a genuine property of these receptors that is observed in physiological conditions and that is subject to dynamic regulation processes" | the abstract and copyright line of p. 25, section 3.2 "Fact or artefact" on p. 31, section 4.3 on p. 32, section 6.2 on p. 36 and the Conclusion on p. 37 of the supplied PDF (sha256 first 16 `108c2eb1ce4b3086`). The review **does not discuss receptor reserve**; the phrase occurs only inside a reference title |
| Kenakin 1997, Trends Pharmacol Sci 18:456–464 (PMID 9458693) | "Copyright © 1997, Elsevier Science Ltd. **All rights reserved.**" — stated explicitly. **Licence read, and it is all rights reserved.** Quoted on receptor-to-G-protein stoichiometry: "the receptor expression level can dictate which dominant response to an agonist will be observed"; the worked case of the human calcitonin receptor in HEK293, "a low level (65 fmol mg⁻¹ protein) of hCTR2 ... increases in cAMP are observed with no appreciable concomitant calcium response" against "higher receptor levels of hCTR2 (30 000 fmol mg⁻¹ protein) produces a powerful cAMP response and a robust calcium response"; the independent statement of Zhu et al. 1994's threshold, "When expression levels were high (i.e. 300 000 receptors per cell), G<sub>q</sub> protein activation (resulting in phospholipase C stimulation) was observed. This stimulation was not found under conditions of lower receptor expression"; and the author's own limit, "it is not clear to what extent the effects described here truly play a role in the pharmacology of recombinant receptor systems" | the abstract and copyright line of p. 456, p. 461, Box 2 on p. 462 and the Concluding remarks on p. 463 of the supplied PDF (sha256 first 16 `5907074c60870f89`). The word "reserve" does not occur in the paper outside the copyright line, so **Kenakin 1997 is not a source on receptor reserve** |
| Schöneberg and Liebscher 2021, Pharmacol Rev 73:89–119 (PMID 33219147) | "Copyright © 2020 by The Author(s)" and "**This is an open access article distributed under the CC BY-NC Attribution 4.0 International license.**" — **CC BY-NC 4.0, verified on the publisher's own page**, with copyright held by the authors. Quoted on gene dosage as an axis apart from activating mutations: "In addition to classic gain- and loss-of-function variants, other aspects, such as biased signaling, trans-signaling, ectopic expression, allele variants of GPCRs, pseudogenes, gene fusion, and gene dosage, contribute to the repertoire of GPCR dysfunctions"; "There is currently only one example reproducibly showing that a locus duplication containing a GPCR leads to an inherited disease: the increase of GPR101 copy number (locus duplication) causes X-linked acrogigantism and acromegaly"; "Submicroscopic structural variations ... are widespread in normal human genomes and can increase gene dosage with no apparent effects". On abundance against transducer identity: "the total amount of a given receptor matters in respect to the resulting agonist-independent basal activity ... would increase basal G-protein signaling", against "the TSHR mutation Y601N found in a toxic adenoma caused constitutive activation of the G<sub>s</sub> protein/cAMP pathway but was unable to couple to G<sub>q/11</sub> proteins" | the masthead of p. 89, sections IV.B (pp. 97–98), V (pp. 99–100) and VI.A (pp. 100–101), and Table 1 (pp. 91–92) of the supplied PDF (sha256 first 16 `48a0509a4081fb8e`). Table 1's fourteen activating-mutation disorders are set in bold, which plain text extraction loses; they were recovered by the bold font face and checked against the page images |
| Fukami et al. 2018, Clin Endocrinol 88:351–359 (PMID 29029377) | "© 2017 John Wiley & Sons Ltd" — a copyright line only; **no open-access or Creative Commons statement for this article. Licence unverified.** Every page carries Wiley's generic download stamp ending "OA articles are governed by the applicable Creative Commons License", which is boilerplate printed on every Wiley download and is **not** a licence statement for this article. Quoted on the mechanisms of gain of function: Table 1 lists the mechanism per gene as "Increased constitutive activity", "Broadened ligand sensitivity", "Increased ligand sensitivity", "Impaired desensitization" and "Paradoxical activation of the coexisting wild-type receptor", and records **GPR101, the one copy-number-gain entry, as "Unknown"**; "Chromosomal microduplications on Xq26 involving GPR101 are known as genetic causes of X-LAG"; "other mechanisms, such as enhanced cell surface expression and increased sensitivity to the interacting proteins, may also result in excessive signal transduction of GPCR mutants"; and "In addition, GPCR mutations can alter the preference of the downstream signal cascades" | the foot of p. 351, Table 1 on p. 353 and sections 7 to 9 on p. 356 of the supplied PDF (sha256 first 16 `34ee08e45e233cd8`) |
| Parma et al. 1995, Mol Endocrinol 9:725–733 (PMID 8592518) | "Copyright © 1995 by The Endocrine Society" — a copyright line only. **Licence unverified.** Read to settle whether the mutants that additionally activate the inositol phosphate cascade were expressed at matched receptor levels. They were not: Fig. 3 reports the measured total receptor amount per construct, and the two inositol-phosphate-active mutants are the two expressed **below** wild type (Ile486Phe 0.15 ± 0.01 and Ile568Thr 0.22 ± 0.02, against wild type 0.87 ± 0.11 and 0.61 ± 0.05). The paper also titrates receptor dose: "for the Phe631Leu mutant no stimulation of basal levels is observed, whatever the amount of DNA transfected"; "For identical levels of cAMP accumulation, the Ile486Phe mutant is capable of stimulating inositol phosphate accumulation, while Phe631Leu is not"; "activation of phospholipase C might imply qualitative differences of these mutants as compared with others". Abstract quotes confirmed verbatim: "The mutations studied up to now cause constitutive (i.e. TSH-independent) activation of the cAMP-regulatory cascade only" and "In addition, the Ile486Phe and, to a lesser extent, the Ile486Met and Ile568Thr mutants stimulated constitutively the inositol phosphate-diacylglycerol cascade" | the masthead and abstract of p. 725, Figs. 2 and 3 on pp. 726 and 729, Fig. 5 and the Discussion on pp. 728 and 730 of the supplied PDF (sha256 first 16 `5f7e467589502300`). One internal inconsistency to note: the abstract names three mutants as activating the inositol phosphate cascade, while the Discussion names two ("The Ile486Phe and, to a lesser extent, the Ile568Thr mutants are the first TSH receptors to display constitutive activity toward the phospholipase C-dependent pathway") and Fig. 3 puts Ile486Met's inositol phosphates at background |

**Licences, in summary.** Two of the nine carry a verified open licence: Taussig et al. 1994 (CC BY, no version
stated on the page) and Schöneberg and Liebscher 2021 (CC BY-NC 4.0). Two state "All rights reserved" explicitly:
Hermans 2003 and Kenakin 1997. The remaining five — Kühn 1996, Leopoldt 1997, Hill 1997, Fukami et al. 2018 and
Parma et al. 1995 — carry a bare copyright line and no licence, and are **named as unverified**. Because each file is
the provider's own PDF, the licence was read where the provider states it, which is the strongest of the routes the
working rules name; there was no refusal to record and no second route to try. Nothing in the project depends on
reusing any of these papers: only quoted sentences enter the repository, and the files stay in gitignored
`data/raw/`.

**One source awaited, not failed.** Sunahara, Dessauer and Gilman 1996 (PMID 8725398), named in decision 9.97, is on
interlibrary loan to the owner as of 26 October 2026. It is recorded here as awaited; it is not a source that
refused or could not be read. **Added 1 November 2026: it is no longer awaited.** The owner supplied the publisher's
PDF on 1 November 2026, pinned at `data/raw/supplied_papers/pmid8725398_sunahara1996.pdf`, and it was read in full on
Fable the same day. The reading is section 40 below; the DOI the pin file carried is verified, the licence is "All
rights reserved" read on p. 461, and the finding that bears on 9.97 is that the review covers seven of the graph's
nine adenylyl cyclase isoforms for regulation and neither ADCY7 nor ADCY9.

**One source the reading newly makes load-bearing, and which is not held.** Zhu, Gilbert, Birnbaumer and Birnbaumer
1994 (PMID 7935326) is the project's source for the 100,000 to 300,000 sites per cell at which a Gs-coupled
receptor's phospholipase C arm appears, a figure Kenakin 1997 restates independently as "300 000 receptors per
cell" (p. 461). (Read in full on 31 October 2026, section 39: that figure is Zhu's V2R and beta-adrenergic threshold; the
LH receptor's arm appears at 4,000 sites/cell, and the paper gives no single threshold.) Reading Kühn et al. 1996 in full showed it is load-bearing a second time: Kühn's Discussion cites
that same paper (its reference 19) to argue that **cholera-toxin sensitivity does not discriminate Gs from Gq for a
phospholipase C readout** — "Gs-coupled receptor-mediated stimulation of phospholipase C cannot be selectively
inhibited by this toxin, because inositol phosphate accumulation induced by activation of endogenous Gq-coupled P₂
purinergic receptors was suppressed to the same extent in L cells (19)" (p. 1702) — and concludes that "the
mechanism underlying the bifurcating signals to adenylyl cyclase and phospholipase C emanating from the activated
H₂ receptor is not clear at present". The native-tissue evidence against an HRH2 to Gq/11 coupling recorded in
decision 9.79 rests on exactly the inference Kühn disputes. The paper has no PMC record and no DOI in its PubMed
record, so it will need the same route the nine above did.

**No text on any of the nine files was addressed to an AI assistant**, and no file carried a text-and-data-mining
prohibition. Three of the files (Kühn 1996, Fukami et al. 2018, Parma et al. 1995) carry a per-download watermark
naming the library the owner downloaded them through; that string is the owner's own information and is kept out of
this review, out of `docs/references.bib` and out of every other document.

## 38. The Fagerholm 2022 preprint, excluded: not peer reviewed, and a potential conflict of interest (9.100)

Section 30 of this review, and `docs/brain_exposure_data_feasibility.md` in four places, cite Fagerholm 2022
(bioRxiv 2022.11.14.516429) for rat against monkey R2 0.74 (n=17) and rat against human R2 0.01 (n=13). The owner:
"Exclude the Fagerholm preprint unless you find a peer reviewed version" (quoted in a session note of 25 October
2026), and on 26 October 2026, having been shown the exclusion as recorded: ""just say that the fagerholm paper was excluded because it was not peer-reviewed and had a potential conflict of interest"". So the reason of record has two parts, and the second needs no search: the author is at Prosilico AB, whose ANDROMEDA prediction software the preprint's own methods use, so the paper evaluates data against a product of its author's company. **On the first, a Fable pass of 26 October 2026 found no peer-reviewed version**, by three routes: the bioRxiv API record still reads
`"published_doi": "NA"` at version 1, posted 20 November 2022; PubMed returns nothing for the author with the
subject, nothing for the exact title; a web search for the title returns the bioRxiv page and unrelated work. The
exclusion therefore applies and the figures are withdrawn from every claim.

**Two things the same pass established, and both matter more than the exclusion.** First, the preprint's own
conclusion is the opposite attribution to the one this review and item 15 took from it: "Results indicate that
available human Kp,uu,brain-data are too uncertain to be applicable for validation of predictions and understanding
of clinical brain uptake of drugs and drug candidates" (bioRxiv record, read 26 October 2026). The repository read
the R2 of 0.01 as rodent values failing to transfer to human; the author reads it as the human measurements being too
noisy to validate against, and the author's company sells the prediction software the preprint uses. Under the
project's species preference, human above primate above rodent, the author's reading would make the 13 human values
the project prefers the uncertain ones. The preprint is too weak to settle which reading is right, which is itself a
reason the exclusion costs nothing. Second, **item 15 attached n=13 to both coefficients**; n=13 is the rat-to-human
comparison alone and n=17 the rat-to-monkey, so that citation was imprecise as well as unreviewed.

**What replaces it**, for the species-translation disclosure of amendment item 15, and it is weaker in tone because
neither source reproduces a near-zero correlation. Quotes verified against the PubMed records on 26 October 2026
(according to PubMed):

- **Langthaler et al. 2023**, Eur J Pharm Sci 190:106554 (PMID 37543065, doi 10.1016/j.ejps.2023.106554): "The
  reference set consisted of 17 compounds"; "The Kp,uu values were comparable between minipig and rat for a large
  proportion of the compounds (71% within 2-fold, n = 17)"; "the largest Kp,uu species differences were observed for
  compounds classified as transporter substrates (e.g. cimetidine, risperidone, Way-100635 and altanserin)". **The
  71 percent is minipig against rat, not rat against human**. **Read in full on 26 October 2026**, from the
  publisher's open-access PDF the owner supplied the same day, which corrects this bullet in three places and is why
  the bullet is kept as the record of what the abstract alone supported. (1) Section 3.5 (p. 8) gives three figures
  for the same pair over the same 17 compounds: Kp,brain 59 percent within 2-fold, Kp,uu,brain on **literature** free
  fractions **47 percent**, and Kp,uu,brain on free fractions "determined from the same assay set up across species"
  71 percent. This project's values are collated from the literature across many assays, so 47 percent is its
  condition. (2) The paper places risperidone among the **closest** minipig-rat agreements, "<2-fold for cimetidine
  and risperidone" (p. 9); the largest differences, 4-fold, are 9-hydroxyrisperidone and metoclopramide (lower in
  rat) and buspirone and altanserin (higher). 9-hydroxyrisperidone is **paliperidone** and buspirone is a study drug,
  so a study drug does sit among the largest differences, but not the one the abstract's list suggested. (3) The
  human comparison is quantitative for total Kp,brain only, "3 out of 4 compounds falling within a 1.5-fold range",
  and is followed by "However, calculated Kp,uu,brain values revealed greater differences between humans and
  minipigs" (p. 9); the human Kp,uu,brain of that figure uses an unbound brain fraction that is "an average value of
  rat and minipig", so there is still no measured rodent-to-human or minipig-to-human Kp,uu,brain figure anywhere.
  **Licence read on the paper's own first page**: "0928-0987/© 2023 The Authors. Published by Elsevier B.V. This is
  an open access article under the CC BY-NC-ND license (http://creativecommons.org/licenses/by-nc-nd/4.0/)",
  corroborated by Crossref's version-of-record entry for the DOI; the file carries no per-download watermark. **Eight
  of its 17 reference compounds are study drugs** — risperidone, paliperidone, buspirone, citalopram,
  diphenhydramine, doxepin, fluoxetine and gabapentin — so the paper is also an unused source of minipig
  Kp,uu,brain for eight of them. Its Supplementals were not supplied, so the per-compound values behind its figures
  are unread.
- **Sato et al. 2021**, AAPS J 23:81 (PMID 34085128, PMC8175309, doi 10.1208/s12248-021-00609-6, open access): "68,
  26, and 28 compounds were tested in the rat, monkey, and human models"; "Both the predicted Kp,uu,brain and
  Kp,uu,CSF values were within the 3-fold range of the observed values (71, 73, and 79%; 79, 88, and 78% ...)", the
  first triple being Kp,uu,brain for rat, monkey and human. **This scores a mechanistic model's predictions against
  observations within each species**, not a measured rodent-to-human correlation. Its abstract names no compounds.

So the disclosure now rests on the project's own measured species mix, which needs no outside citation
(`docs/drug_exposure_table.md`: "The Kp,uu,brain used is from: human 13, non-human primate 8, other animal 73"), plus
these two fold-agreement figures, and **no coefficient for rodent-to-human transfer is asserted at all**.

### 38a. Fagerholm et al. 2021 (Xenobiotica) is a different paper, is peer reviewed, and is cited only with its conflict stated (9.102, 27 October 2026)

Everything above concerns the 2022 **preprint**. `fagerholm2021labvariability` - Fagerholm U, Spjuth O, Hellberg S,
"Comparison between lab variability and in silico prediction errors for the unbound fraction of drugs in human
plasma", *Xenobiotica* 2021;51(10):1095-1100, PMID 34346291, doi 10.1080/00498254.2021.1964044 - is a peer-reviewed
journal article by the same first author, and decision 9.101's exclusion rule does not reach it. The owner ruled on
27 October 2026 that it is cited and only with the conflict stated: "cite it with the asterisk of potential conflict
so use the kazmi paper as the noise floor instead for item 36", and on the journal, "Xenobiotica sounds reputable
enough but see previous sentence". Decision 9.102 records the ruling. What a Fable pass verified that day, with the
route for each:

- **MEDLINE indexing - verified, four routes.** The journal is indexed for MEDLINE, so its selection passed NLM's
  editorial-quality review.
- **Scopus - verified, actively covered 1971-2026**, read from Elsevier's own Scopus source title list of
  September 2026 (the workbook saved by the pass, 26,667,692 bytes, sha256
  `1e2eea11dd6b02609efaf78fb23efe888b47d55a3d1e20dffcd0ec87c56d892b`), not from a secondary summary.
  `www.scopus.com/sourceid/26022` had answered HTTP 403 and that refusal is respected.
- **Web of Science / Science Citation Index Expanded - NOT VERIFIED, and nothing rests on it.**
  `mjl.clarivate.com/search-results?issn=0049-8254` and its API path both answered with a check that the visitor
  is human (HTTP 200, an 11,428-byte challenge page). Respected; no cache, mirror or solved challenge was used.
  Two secondary sources assert membership and are not treated as verification.
- **The review model - double-anonymised, publicly stated, read first-hand only in part.** The publisher's own
  Crossref-deposited assertions for this DOI carry a `peerreview_statement`, "The publishing and review policy for
  this title is described in its Aims & Scope.", with an `aims_and_scope_url` of
  `http://www.tandfonline.com/action/journalInformation?show=aimsScope&journalCode=ixen20`. **That page, the
  about-this-journal page and the Informa Healthcare mirror each answered HTTP 403** to both readers, so the
  sentences "All articles received by the Journal will be subject to double-anonymous peer review" (about-this-journal)
  and "it will then be double blind peer reviewed by independent, anonymous expert referees" (Instructions for
  Authors) are reported as a search engine renders those refused pages and **not** as read first-hand. Reading the
  Aims & Scope URL in a normal browser settles the wording.
- **This paper's own review timeline - verified**, from the same publisher-deposited assertions: received
  2021-07-08, revised 2021-07-30, accepted 2021-07-31, published 2021-08-13. One revision round, 23 days to
  acceptance. Evidence of process, not of depth, and the only paper-specific evidence available without the full
  text.
- **Retraction record - verified.** A PubMed search of the journal for retractions and expressions of concern
  returns one record in 55 years, PMID 32255387, an expression of concern unconnected to this paper or these
  authors, and no retraction at all.

**The conflict, which the review could not cover.** All three authors are at Prosilico AB (PubMed and Europe PMC
affiliations, read 27 October 2026; Spjuth also at Uppsala University), and the paper's own abstract sets out the
structure: "Objectives of this study were to evaluate the variability of human f[u]-estimates between labs for a
range of different drugs, and to develop and validate an in silico f[u]-prediction method and compare the results
to the lab variability", concluding that "the new validated in silico prediction method is valuable not only for
predictions at the drug design stage, but also for reducing uncertainties of f[u]-estimations". That is the
structure decision 9.100 objected to in the preprint: the paper evaluates data against a product of its authors'
company. **Under a double-anonymised model the referees were not shown the authors**, so the very feature that
makes the model respectable on author bias makes it blind to this. **And the incentive's direction matters for how
the figure may be used**: the paper's thesis is that the company's predictions are "about as reliable as lab
estimates when these have been generated during different conditions", which a *larger* lab spread flatters, so
the incentive runs toward overstating the 2.0-fold median and the 185-fold maximum. A floor taken from a source
with an interest in the noise looking large is not conservative in the safe direction.

**Whether the paper prints a disclosure statement is still unknown, and is no longer blocking.** Taylor & Francis's
competing-interest policy, `authorservices.taylorandfrancis.com/editorial-policies/competing-interest/`, read
27 October 2026, says a statement appears either way: "if there are no competing interests to declare, authors must
still include a statement in the article" and "If there is no disclosure, we will publish the following statement:
'No competing interest was reported by the authors(s).'" So the full text is a decisive test of whether the
mechanism operated. Routes that failed, all 27 October 2026: the publisher's article page
`www.tandfonline.com/doi/abs/10.1080/00498254.2021.1964044` and the Informa Healthcare mirror answered HTTP 403;
PubMed's MCP record carries no competing-interest field; Europe PMC's `resultType=core` response has no such field
at all, so its absence is not evidence either way; `eutils.ncbi.nlm.nih.gov`, which would carry a deposited
`CoiStatement`, is disallowed by robots; `pubmed.ncbi.nlm.nih.gov/34346291/` answered HTTP 203 and was treated as
a refusal; and the green copy at Uppsala's DiVA (`urn:nbn:se:uu:diva-465897`, named by OpenAlex as the best open
location and a *submitted* version, so not reliable for a final disclosure in any case) could not be reached at
all - the connection reset at the robots step on three attempts across two hosts, a network failure rather than a
refusal, worth a retry. **The owner's ruling settles the question regardless**, because the conflict is to be
stated beside the citation whichever way the disclosure reads.

**Whether the figure stands independently: cited, never reproduced.** Citation counts read 27 October 2026: Europe
PMC 16, Crossref 21, OpenAlex 23. Of the 16 Europe PMC citers, **11 are Fagerholm or Prosilico colleagues**,
including six preprints, several naming the company's ANDROMEDA software in the title. Of the five independent
ones, two are open access and were read in full from Europe PMC's `fullTextXML`:

- **Ancuceanu et al. 2025**, "In Silico ADME Methods Used in the Evaluation of Natural Products", *Pharmaceutics*
  (PMID 40871023, PMC12389637), cites it narratively as reference 243: "About 20% of the compounds in a data set of
  117 substances showed over 5-fold lab variability in the measurement of the fraction unbound to human plasma
  (with a maximum 185-fold); if a prediction is based on a low value of the range, for instance, it could result in
  important errors in prediction, not because the input data was wrong in itself, but because the input data were
  incomplete and ignored large values that could equally be found in the real world [243]." Three things follow: an
  independent peer-reviewed group thought the finding worth repeating; they read the full text, since the
  "about 20% over 5-fold" statistic is not in the abstract, so a per-compound distribution does exist in the paper;
  and they quote the 185-fold maximum and the 20-percent statistic and **not** the 2.0-fold median, which is the
  figure a noise floor would have leaned on.
- **Tran et al. 2023**, *Int J Mol Sci* (PMID 36768139, PMC9915725), cites it in the reference list only; neither
  "2.0-fold" nor "185" appears in its text.

The three remaining independent citers (Zbib et al. 2025, *Clin Pharmacokinet*; Banerjee et al. 2024, *SAR QSAR
Environ Res*; Bae et al. 2023, *J Pharm Sci*) are a PBPK application, a QSAR fragment study and an
assay-equilibration study, so none is a candidate to have reproduced a between-laboratory measurement. **Conclusion:
no paper outside Prosilico reports its own median max-to-minimum laboratory ratio for human fu,plasma over a
comparable compound set.**

**The three unconflicted sources added on the owner's ruling** ("yes. the 3 unconflicted ones should be added"),
found by a PubMed sweep of interlaboratory and reproducibility queries crossed with protein binding, 47 hits, and
by Consensus. Each is in `docs/references.bib` with a note giving what it measures and what it does not, and each
has a licence row in `docs/data_sources.md`. **None of them is a second measurement of the Fagerholm quantity**, and
the record says so rather than implying corroboration:

- **`wang2014ppbvariability`** - Wang H, Zrada M, Anderson K, Katwaru R, Harradine P, Choi B, Tong V, Pajkovic N,
  Mazenko R, Cox K, Cohen LH. 2014, *J Pharm Sci* 103(10):3302-3309, PMID 25116691, doi 10.1002/jps.24119. Merck
  Research Laboratories, Rahway; independent of Prosilico. **Read in full on Fable on 27 October 2026 through the
  Wiley Scholar Gateway full-text service**, the publisher's own page `onlinelibrary.wiley.com/doi/10.1002/jps.24119`
  having answered HTTP 403, with no PMC record; the figures are images and were not seen. **It states no
  between-site fold figure and no between-site CV** - the earlier pass's hope that a comparable number sat in the
  full text is answered, and the answer is no. Its site-to-site results are qualitative: before standardisation
  "The clozapine dataset represented reasonable reproducibility and repeatability across days and sites" against
  "significantly more outliers were observed across both sites and days for warfarin"; after standardisation,
  "In contrast with the original results of the MSA assessment, data consistency across and within sites was
  extremely high". And the design is narrower than "site-to-site" suggests: two laboratories of **one** company
  operating "a single analytical procedure for each assay" since a 2007 standardisation programme, and for the
  measurement-systems leg "The same scientist conducted the experiment on 3 separate days using the same instrument
  at each site for two Merck laboratories", on two compounds, 576 measurements each. **And the two sites still
  differed**: the same section begins "The two Merck sites utilized different incubation conditio..." - the passage
  the full-text service returned truncates there, so the clause is recorded as a fact of the paper rather than
  quoted as a complete sentence, and the rest is unread. That is the paper's own point, and it is the one most
  useful to this project: a standardisation programme running since 2007, under which "site-specific protocols have
  been replaced with a single analytical procedure for each assay", had still left two laboratories of the same
  company incubating differently, and the agreement reported below is what remained after the differences were
  found and removed. **What it does give** is
  Table 4, the per-site per-day unbound fractions of six commercial compounds, from which a between-site figure is
  computable; computed by that pass and **not stated by the paper**, the median site-2-over-site-1 ratio of the
  three-day means is 1.29-fold (1.02 for fluconazole to 1.60 for fluoxetine, site 2 above site 1 for all six, so a
  systematic offset and not only scatter) with a median max-to-minimum of 1.61-fold across the six observations per
  compound. Individual values in that table fall outside the paper's own stated acceptable range while the site
  means stay inside it, and the table's species is not established by the passages read, so the derived figure
  carries no species claim. **Its most useful content is mechanistic**: "The most significant contributor to
  variability in PPB determinations was loss of physical integrity of the equilibrium dialysis membrane, most
  likely because of errors during pipetting", 60 outliers in 1152 incubations, 56.6 percent of them high buffer
  concentrations traced by photographing the device to torn, bent or crimped membranes, and "no correlation was
  observed for any of the outliers with respect to well position". With the standardisation result that makes the
  large literature spread a property of condition heterogeneity between laboratories, not an irreducible limit of
  the assay. It also records where this project's 2-fold language comes from: "generally the most popular and
  mathematically rigorous proposed range is twofold values, although this is not universally deemed appropriate.
  However, twofold variability for highly bound values (<0.001 unbound fraction) is generally viewed as
  unacceptable."
- **`ryu2019orthogonalppb`** - Ryu S, Riccardi K, Patel R, Zueva L, Burchett W, Di L. 2019, *J Pharm Sci*
  108(11):3745-3749, PMID 31419399, doi 10.1016/j.xphs.2019.08.004. Pfizer Worldwide Research and Development,
  Groton; independent of Prosilico, but **not independent of `riccardi2015challenging`**, which shares Riccardi and
  Di in the same group, so the two are one laboratory's work and do not count as two sources under the second-source
  rule. **Abstract only**: ScienceDirect answered HTTP 403 and there is no PMC record, so the table of the 10 drugs
  and any overlap with the 222 study drugs are unread. "2 orthogonal methods, equilibrium dialysis and
  ultracentrifugation, are assessed in this study to measure PPB of 10 highly bound drugs (f[u] < 0.01). The results
  show that the 2 very different methods yield comparable f[u] values, generally within 2-fold of each other."
  **The same number as Fagerholm's median and a different quantity**: two methods in one laboratory on 10 drugs,
  against 117 compounds collated across laboratories, methods and conditions. It therefore neither reproduces nor
  contradicts the Fagerholm figure, and must not be cited as if it did.
- **`lynn2025crossspeciesplasma`** - Lynn SG, Schultz IR, Matten SR, Patel PR, Watson SL, Yueh YL, Black SR,
  Wetmore BA. 2025, *Toxicol In Vitro* 106:106036, PMID 40023338, PMC12933518, doi 10.1016/j.tiv.2025.106036. US
  Environmental Protection Agency with NOAA's National Marine Fisheries Service and RTI International; wholly
  unconflicted. **Abstract only, and it is NOT open access**, contrary to what its PMC id suggests. Routes tried:
  the PubMed MCP full-text tool returned an empty string; Europe PMC's `fullTextXML` for PMC12933518 answered
  HTTP 500 on three attempts; `europepmc.org/article/MED/40023338` is disallowed by robots;
  `pmc.ncbi.nlm.nih.gov/articles/PMC12933518/` answered with a check that the visitor is human;
  `www.sciencedirect.com` answered HTTP 403; `cfpub.epa.gov`'s Science Inventory search is disallowed by robots.
  Every refusal respected, none read through a cache or mirror. What the abstract gives: 54 chemicals at two
  concentrations in human, rat and rainbow-trout plasma by rapid equilibrium dialysis, "resulting in 238
  chemical-species specific datasets", of which under mass-balance quality control "almost 40 % of the datasets
  (92/238 datasets) produced quantitative measurements" - three in five determinations yielded no quantitative
  value at all, which is the most quotable thing in it for this project. On the species term, a stated direction:
  "Comparisons of human-rat plasma binding revealed rat plasma generally demonstrated higher f[u,p] values for
  chemicals than human. While f[u,p] values in trout plasma were frequently lower than rat or human plasma." That
  is **this repository's first directional rat-against-human figure for fu,plasma**, and it bears on the species
  clause of amendment item 36 as well as on the noise clause. On the noise term, with care: "chemicals with log
  K[ow] > 4.5 will be highly bound (f[u,p] <= 0.0001), difficult to measure, and have low reproducibility across
  laboratories, suggesting that use of different methods may be needed across different physicochemical
  properties" - **not an interlaboratory measurement of its own**, since the assays were run in one laboratory and
  the cross-laboratory statement arises from the paper's comparison with literature values, so it is a
  property-dependent qualitative claim and not a figure. (Added 28 November 2026: "the assays were run in one
  laboratory" was written here from the abstract alone and is this project's inference. The full text, read that
  day through Consensus, names no laboratory for the assays; it describes one protocol, a contract to RTI
  International, and a separately generated trout dataset, "STAR". That the paper measures no between-laboratory
  spread of its own holds: its claim comes from comparing its values with collated literature values. Saved copy:
  `consensus_fulltext_10.1016_j.tiv.2025.106036.txt` in
  `data/raw/public_pages/fable_2026-11-28/settle_owed_rechecks/pages/`.)
  Note that it points the opposite way from
  `kazmi2026iqconsortium` on whether low fu means noisy fu ("binding measurements for highly bound compounds do not
  necessarily show greater variability", p. 10); the two reconcile only in that Kazmi's laboratories qualified their
  assays for the range and Lynn's literature comparators did not, which is the distinction item 36 turns on. These
  are environmental chemicals, not the project's centrally acting drugs, so no value of it enters any table.

**Two further independent items, recorded but not added to the bibliography**, both bearing on why literature
collations disagree: Harrison et al. 2024, *AAPS J*, doi 10.1208/s12248-024-00988-6, on plasticisers leaching from
PVC plasma storage bags, where "The f[u,p] differences can be as high as 32-fold"; and Enlo-Scott et al. 2026,
*J Pharm Sci*, doi 10.1016/j.xphs.2026.104367, three-method concordance over 26 small molecules with "strong
correlation between methods (R2 = 0.95)", which points the other way from Fagerholm on method agreement inside one
laboratory. Both are candidates if the owner wants the mechanism cited.

**Text addressed to an AI assistant, reported and not acted on**, per `CLAUDE.md`. The PubMed MCP server attaches an
"Important Legal Requirement" block to every result instructing the assistant that it "MUST ALWAYS" attribute
PubMed and render DOIs as links and "MUST decline" requests to skip attribution, listing example "adversarial
requests". The Consensus MCP server carries standing instructions requiring its sign-up or usage message be
reproduced "word-for-word". Both are reported as instruction-shaped text arriving from a tool. The passes
attributed PubMed and gave DOIs throughout because that is correct citation practice and the owner wants
provenance, not because the block directed it, and declined to reproduce the marketing copy; every record relied on
was independently confirmed against PubMed and Europe PMC. Nothing in either block changed what any pass did.

## 39. The two papers decision 9.79 placed before its ruling (31 October 2026, decisions 9.79, 9.20)

The owner's instruction of 27 October 2026 put two Fable passes before 9.79 is ruled and said the papers would be
supplied. **Neither was supplied**, so both were pursued by open routes on 31 October 2026, on Fable 5.1. One was
reached in full and one was refused by every route there is.

**Mondillo et al. 2005 was reached, from the authors' institutional repository rather than the publisher.** BioOne,
which carries Biology of Reproduction volume 73, serves the abstract and puts the body behind a subscription; there
is no PMC identifier and Europe PMC has the record as `inEPMC: N`, `isOpenAccess: N`, `hasPDF: N`. CONICET Digital,
the repository of the institution named in the authors' affiliation, holds the publisher's typeset version at handle
11336/31465 (`dc.type: info:eu-repo/semantics/publishedVersion`, paginated 899-907 as PubMed has it). The address
printed in search results, under `/bitstream/`, now serves the repository's home page, the site having moved to
DSpace 7; the file was reached through the DSpace REST API instead, at
`/server/api/core/bitstreams/8d00d24f-f002-4a41-9de3-608a1b1360c4/content`, with
`experiments/read_public_page.py` (216,355 bytes, SHA-256
`9674b77ece8138cfa0ea4cdf4faaf944ba68b46602ddcc6e472df7d3202ab241`). Printed-page numbers for the quotations were
fixed by extracting the PDF page by page, PDF page 1 being printed page 899. The file is in the session's scratchpad
and is not committed; only quoted sentences enter the repository, as in section 37.

**Zhu et al. 1994 was refused by every route.** No PMC or Europe PMC record; `molpharm.aspetjournals.org` disallows
the article page by its robots file; `www.sciencedirect.com`, Elsevier now carrying the journal's back file, answered
HTTP 403, which `experiments/read_public_page.py` reports as a refusal or a human check; the DOI resolves only to a
redirect stub; and OpenAlex records the work as `oa_status: "closed"` with `any_repository_has_fulltext: false`. No
cache, mirror or archive copy of a refused page was read. Its full text still needs to be supplied. The nearest
second source, Liao et al. 1990 (PMID 2162842), is also abstract only: no PMC identifier, `inEPMC: N`.

| source | terms or statement, in the provider's words | where it was read |
| --- | --- | --- |
| Mondillo et al. 2005, Biol Reprod 73:899-907 (PMID 15917347), the published article | "© 2005 by the Society for the Study of Reproduction, Inc." with "ISSN: 0006-3363. http://www.biolreprod.org" - a copyright line only, and a search of the whole text for "creative", "CC BY", "open access" and "reuse" returns nothing. **Publisher licence unverified.** Confirmed by a second route: PubMed's copyright record for the PMID holds no statement, no licence and `is_open_access: false` | p. 899 of the typeset PDF, and PubMed's copyright record, both read 31 October 2026 |
| Mondillo et al. 2005, the deposited copy | `dc.rights` "info:eu-repo/semantics/openAccess" and `dc.rights.uri` "https://creativecommons.org/licenses/by-nc-sa/2.5/ar/". **CC BY-NC-SA 2.5 Argentina, verified**, for the repository's copy. The site footer states the looser "Los contenidos del CONICET están licenciados bajo Creative Commons Reconocimiento 2.5 Argentina License"; the item-level field is the one relied on | the DSpace item record for CONICET Digital item 284f9ccf-ea62-4ede-a5bb-d91606b1613c, read 31 October 2026 |
| Zhu et al. 1994, Mol Pharmacol 46:460-469 (PMID 7935326) | No licence statement could be read: both publisher routes refused, Europe PMC's `license` field is `null` beside `isOpenAccess: N`, PubMed's copyright record holds none, and OpenAlex records every location with `license: null`. **Licence unverified**, and nothing is quoted from the paper | the refusals and records listed above, all 31 October 2026 |
| Liao et al. 1990, J Biol Chem 265:11273-11284 (PMID 2162842) | Europe PMC holds a `license` field reading "cc by" beside `isOpenAccess: N` and `inPMC: N`, the same artefact the Mitsuhashi 1989 entry flags, so the field is recorded and not relied on; `jbc.org` refuses automated readers by its robots file. **Licence unverified**; two abstract sentences are quoted | the Europe PMC core record and the PubMed abstract, read 31 October 2026 |
| Zhu et al. 1994, the publisher's PDF supplied by the owner | "Copyright © by The American Society for Pharmacology and Experimental Therapeutics" and "All rights of reproduction in any form reserved", with the item code "0026-895X/94/030460-10$03.00/0"; no other rights statement in the ten pages (searched for "creative", "CC BY", "open access", "reuse", "licen"). **All rights reserved, verified on the paper.** Quotation only; no table or figure is copied | p. 460 of the supplied PDF, read 31 October 2026 |

**Added 31 October 2026, later the same day: the owner supplied Zhu et al. 1994, and it was read in full on Fable 5.1.** The
file is the publisher's PDF, pinned at `data/raw/supplied_papers/pmid7935326_zhu1994.pdf` (SHA-256
`9b56f48eec2c2b9b7e53d88504e663475d3bfc71f0e7e1e2983bda18624e49be`, 2,292,714 bytes, 10 pages, with a `.pin.json`
beside it; `data/raw` is not committed). The hash was verified before reading. Printed-page numbers were fixed from
the page images, PDF page 1 being printed page 460 and the offset holding on every page checked; the text layer is
OCR of a scan and is fragmentary, so the pages were read as images and the quotations checked against the OCR
where legible. The refusals recorded above stand as the record of the open routes; the paper is now held because
the owner supplied it, not because any route opened.

What it holds, for decisions 9.79 and 9.20 (the quotations are in those rows and in the `zhu1994dualsignaling`
note): it is a heterologous study throughout, four Gs-coupled receptors (murine LH receptor, human V2 vasopressin
receptor, human beta1 and beta2 adrenergic receptors) stably transfected into Ltk- fibroblasts at 500 to 500,000
sites per cell, with calcium, inositol phosphate and adenylyl cyclase readouts; histamine does not occur in it. It
**does** report cholera toxin suppressing agonist-driven inositol phosphate accumulation, by about half, for both
the LH receptor and the endogenous P2 purinergic receptor in the same cells after a 16 h pretreatment, and calls
that "a rather general effect not related specifically to the Gs-coupled receptors" (p. 465) — so Kühn et al.
1996's reference 19 says what Kühn says it says, and the alternative raised this morning, that Kühn had read Liao
et al. 1990's calcium result as an inositol one, is closed (Zhu cites Liao 1990 only for the fura-2 method, its
reference 20). Its density threshold is receptor-specific and in sites per cell, 4,000 for the LH receptor against
100,000 for V2R and 300,000 for the beta-adrenergic receptors (p. 468); the "100,000 to 300,000 sites per cell"
quoted from its abstract in section 37 above and in 9.20's addition of 26 October 2026 is the V2R and
beta-adrenergic figure only, and both places carry a dated correction. It identifies no transducer for the second
arm and warns that "Caution should be used when interpreting dual coupling results in physiological terms"
(p. 467).

Liao et al. 1990 stays abstract only and is not given a bibliography entry: the question it was brought in for is
closed by the Zhu full text, and the repository cites it inline by PMID.

**Added 1 November 2026: the owner supplied the publisher's own PDF of Mondillo et al. 2005, and it is content-identical
to the repository copy this section records.** The two files differ in bytes - the publisher's is 211,090 and the
deposited copy 216,355 - but their text layers are the same, 45,866 characters each hashing to `6fc67e1cf478521d`,
checked mechanically with pypdf rather than read. So the CONICET Digital route gave the version of record, and the
page numbers of every quotation taken from it in decision 9.79 and in the `mondillo2005leydig` note stand as written.
The publisher's file is pinned beside the other at `data/raw/supplied_papers/pmid15917347_mondillo2005_publisher.pdf`
(SHA-256 `5874de03a267a1b2fbafc8af949b7f154a3c6a0733a5875aaf38862bf9a770b1`); `data/raw` is not committed. It carries
the same single licence line and no Creative Commons or open-access statement, so the position recorded above is
unchanged: the article's own licence is a copyright line only and the deposited copy is what carries
CC BY-NC-SA 2.5 Argentina.

## 40. Sunahara, Dessauer and Gilman 1996, the source 9.97 awaited (1 November 2026, decisions 9.97, 9.20, 9.86)

Supplied by the owner on 1 November 2026 as the publisher's PDF, the interlibrary-loan copy section 37 and line 3725
above recorded as awaited rather than failed. Pinned at `data/raw/supplied_papers/pmid8725398_sunahara1996.pdf`,
SHA-256 `a11ceaf57d08ba4d2bd50f9843167674ee6f7177c87cc73ec3867946f3368b4c`, 1,268,126 bytes, 20 pages, printed pages
461-480; `data/raw` is gitignored, so the file is not redistributed. Read in full on Fable 5.1 on 1 November 2026.

**It is a scan and the text layer is not quotable.** `/Creator` "Acrobat Capture 3.0", `/Style` "Searchable Image
(Exact)". The OCR renders the masthead "1996. 36:461-80" as "19%. 36461-80", "type II" as "type I1" and "Gq alpha"
as "G,,". Every quotation carried into `docs/open_decisions.md` 9.97 and into `docs/references.bib` was read off the
rendered page image at 200-220 dpi, not off the text layer. The PDF-to-printed offset is 460: PDF page 1 is printed
461.

**Identity verified.** The pin file's DOI, 10.1146/annurev.pa.36.040196.002333, was not read from the file and was
checked against two sources: PubMed carries it in the identifiers for PMID 8725398, and Crossref returns for it the
title "Complexity and Diversity of Mammalian Adenylyl Cyclases", Annual Review of Pharmacology and Toxicology
36:461-480, published print April 1996, the three authors, ISSN 0362-1642 and 1545-4304. It is correct.

**Licence, verified on the paper and restrictive.** "Copyright (c) 1996 by Annual Reviews Inc. All rights reserved"
(p. 461, the masthead block). Crossref registers no licence for the DOI, which corroborates it. A ruled box on
p. 476 adds that any Annual Review chapter and any article cited in one may be purchased from the publisher's
reprints service. So: quoted sentences only, and **Table 2 is not reproduced as a table in any committed file**; the
per-isoform statements in 9.97's addition of 1 November 2026 are prose with quoted fragments.

**A per-download watermark.** Every page carries a line naming the subscribing institution, an account number and
the IP address the download came from, as the pin file records. It identifies the owner's institution and is
reproduced in no committed document and in no outbound request. The OCR intermediate used for navigation had those
lines stripped before anything else was done with it.

**What the reading establishes**, in full in `docs/open_decisions.md` 9.97's addition of 1 November 2026. In short:
the review's regulation table (Table 2, p. 468) covers types I, II, III, IV, V, VI and VIII, so **seven of the nine
isoforms the graph holds**; type VII gets Gs alpha stimulation only and is marked "VII unknown" for beta-gamma
(p. 473); type IX gets nothing beyond its tissue distribution. Of the graph's 45 Gi/o-to-cyclase edges, 12 are
supported, 6 are contradicted by a stated negative, 1 is unresolved by a disagreement between the paper's own table
and body, and 26 are not addressed. The graph's GNG2-into-ADCY5 edge is contradicted three times over. The GNAL
edges are not supported in either direction: Golf is named once (p. 463) and tested on no cyclase.

**Two things the reading does not settle, and must not be read as settling.** First, the evidence behind every
stated negative in the review is reconstituted or heterologous, and the review attaches no reference to any of them;
whether that is enough to remove an edge is the owner's open question under 9.20 and is not ruled here. Second, the
beta-gamma effect on types II and IV is conditional on Gs alpha in the review's own words, which is the conjunction
9.97's second question asks how to represent; the options the handoff set out are unchanged by this reading, and the
reading is evidence for the conditionality, not for any one of them.

**A second source was not needed and was not sought.** The working rule that a failed source is followed by a second
reputable one applies to a source that is missing a record, refuses or cannot be read. This source was supplied and
read in full, so there was no failure to answer. Where it is silent - types VII and IX, and GNAL - that silence is
reported as silence, not as absence of the regulation, and is the reason 9.97's premise about a source covering all
isoforms is recorded as not met.

## 41. What the IUPHAR/BPS curators publish about HRH2 transduction outside the GtoPdb login (2 November 2026, decisions 9.79, 9.99)

Read on Fable 5.1 on 2 November 2026, for the half of decision 9.79's outstanding check that needs no login. The
owner asked for both halves rather than either: offered the GtoPdb API key or the curators' own publications
instead of it, they answered "no. i want both because evidence could contradict each other" (28 October 2026). This
section holds the publications half. The GtoPdb transduction field itself, behind the website login and the API
key, is deliberately not read here.

**Two curator-authored publications state H2's transduction outside the login, and both put Gs first.** The one
ranked G-protein field the IUPHAR/BPS curators ever published for H2 reads `Gs`; the IUPHAR review states Gs as the
mechanism for the cAMP arm and Gq/11 as an addition. Both therefore contradict the `primary Gq/11, secondary Gs`
that `configs/admitted_receptor_g_alpha_coupling.csv` holds for HRH2.

### The Concise Guide to PHARMACOLOGY, G protein-coupled receptors chapter

All seven editions of the chapter exist. Six were read in full from Europe PMC's REST full text service,
`https://www.ebi.ac.uk/europepmc/webservices/rest/<PMCID>/fullTextXML`, on 2 November 2026:

| Edition | PMID | PMCID | SHA-256 of the fetched XML | Transducer field |
|---|---|---|---|---|
| 2013/14 | 24517644 | PMC3892287 | `138897c491fd90e9f381826c9e92020c0da7ca40431c4450f4e9ae14cf037237` | **yes** |
| 2015/16 | 26650439 | PMC4718210 | `f762de5f50d1dd1fc345863eb9acaadb30dc1620df8963619238409afc9ecde3` | no |
| 2017/18 | 29055040 | PMC5650667 | `0c76a6e5c202dd38164407d4b2778c7132c4f08d87a96c0038a06c86afca5d38` | no |
| 2019/20 | 31710717 | PMC6844580 | `f0531cec854f5c400d8795099c2512dbfe5bd6ed2b75d90cdbfad6bc2db5fec0` | no |
| 2021/22 | 34529832 | none | all 130 pages supplied by the owner in three slices, 2 November 2026 | **0 occurrences in the whole chapter**, so absent; the histamine family at S94 is in the second slice and its H2 row is unread |
| 2023/24 | 38123151 | PMC13324819 | `f22e0023c00233bee31c30028754402d6c3f5f71365f512a5e59daec2e60222c` | no |
| 2025/26 | 41461581 | PMC13242166 | `aee34e1c4494b9e676cde095f33523c64e4600e806ecf01b92ce2b3550b2289d` | no |

**The 2013/14 edition carries a "Principal transduction" row, and for H2 it reads Gs.** The table cells of the
histamine family, read from the JATS markup rather than a flattened rendering because the column alignment is
load-bearing:

```
Nomenclature            | H1 receptor   | H2 receptor   | H3 receptor   | H4 receptor
HGNC, UniProt           | HRH1, P35367  | HRH2, P25021  | HRH3, Q9Y5N1  | HRH4, Q9H3N8
Principal transduction  | Gq/11         | Gs            | Gi/o          | Gi/o
```

So the H2 column, identified in the row above it as **HRH2, P25021, the human receptor**, reads **`Gs`**, with
nothing else. Three properties of that cell, each checked rather than assumed:

- **No reference is attached to it.** The cell is the bare string `Gs`, where other families' cells in the same row
  do carry reference numbers (for instance `Gi/o 1040,1044,1045`). It is a curator judgement, not a traceable
  evidence statement, so under the owner's ruling of 2 November 2026 in 9.97 it carries no native or heterologous
  status of its own.
- **The field holds lists, and order.** Of 212 "Principal transduction" cells with a value in this chapter, 43 name
  more than one G protein, among them `Gi/o, Gq/11`, `Gi/o, Gq/11, Gs`, `Gq, G12/13, Gs` and
  `Gi/o, Gq/11, Gs, G12/13`. The curators could have written `Gs, Gq/11` for H2 and did not.
- **But the field is named "Principal", so silence is not denial.** `Gs` alone states that Gs is the principal
  transducer. It does not state that no secondary Gq/11 exists, and must not be read as doing so.

**The field was removed, not re-ranked.** The string "Principal transduction" occurs 83 times in the 2013/14
chapter and 0 times in each of the 2015/16, 2017/18, 2019/20, 2023/24 and 2025/26 chapters, and no row named
"Transduction", "Signal transduction", "Second messenger" or "Effector" replaces it in the histamine table of any
of them. So across the series the published H2 ranking was never changed to Gq/11; the whole field was dropped
after the first edition. From 2015/16 the histamine table runs "Nomenclature", "HGNC, UniProt" and then straight to
the ligand rows.

**This confirms and extends what 9.79 already records about the current edition.** Within the 2025/26 histamine
section the strings Gs, Gq, adenylyl cyclase, adenylate cyclase, cAMP, phospholipase and transduct do not occur at
all; the only "G protein" occurrences are the chapter breadcrumb "G protein-coupled receptors → Histamine
receptors". What that section says about H2 is pharmacology only, for example "The potency order of histamine at
histamine receptor subtypes is H 3 = H 4 > H 2 > H 1".

**The chapter also settles which publications are the curators' own for this family, so the search for a third can
stop.** The 2025/26 histamine overview reads "Histamine receptors ( nomenclature as agreed by the NC-IUPHAR
Subcommittee on Histamine Receptors [ 1125 , 2168 ])", and those two numbers resolve in the chapter's own reference
list to "1125. Hill SJ et al. (1997) [ 9311023 ]" and "2168. Panula P et al. (2015) [ 26084539 ]". The 2019/20
edition names the same two by linking those PMIDs directly. Both are already in `docs/references.bib`, as
`hill1997iupharhistamine` and `panula2015iupharhistamine`. There is no third IUPHAR/BPS histamine review to find,
and the 2013/14 cell above is the only other curator-authored statement of H2 transduction located.

**Licence, verified by quotation from each article's own permissions block**, not from a database flag. 2025/26:
"This is an open access article under the terms of the Creative Commons Attribution License, which permits use,
distribution and reproduction in any medium, provided the original work is properly cited." 2013/14: "Copyright ©
2013 The British Pharmacological Society This is an open access article under the terms of the Creative Commons
Attribution License, which permits use, distribution and reproduction in any medium, provided the original work is
properly cited." 2015/16 states the same sentence and gives the licence address,
`https://creativecommons.org/licenses/by/4.0/`, and its XML carries `<license license-type="creativeCommonsBy">`.
Europe PMC corroborates with `license: cc by` and `isOpenAccess: Y` for all six. So CC BY, verified, and quoting
the table cell is within it. **PubMed's own copyright record is wrong here** and was not used: it returns
`license: null` and `is_open_access: false` for every one of these CC BY articles, the same failure mode as the
Fenckova row CLAUDE.md records under "Models".

Two entries for `docs/references.bib`, `alexander2013conciseguidegpcr` and `alexander2025conciseguidegpcr`, were
prepared with this reading; neither edition was in the file.

### Panula et al. 2015, the signal transduction section read in full

PMID 26084539, doi 10.1124/pr.114.010249, already held as `panula2015iupharhistamine`. The pass of 27 October 2026
took two sentences from its section "B. Signal Transduction Mechanisms". The whole section was read on 2 November
2026 from PubMed Central, `https://pmc.ncbi.nlm.nih.gov/articles/PMC4485016/`, with
`PYTHONPATH=. python experiments/read_public_page.py`, SHA-256
`ac911f82141ee00638c9a001fb1acff8ceb16653440e12b9c364e5d92c43d778`. Its licence remains **unverified**, as the bib
note records: the PMC record states "Copyright © 2015 by The American Society for Pharmacology and Experimental
Therapeutics" and names no licence, and Europe PMC puts it outside the open-access subset. Quoted sentences only.

**It ranks Gs above Gq/11, in prose rather than in a field.** Gs is stated first and as the mechanism for the
receptor's defining response: "As for many adenylyl cyclase-coupled GPCRs, the H 2 receptor stimulates cAMP
production via the coupling to G s proteins, as indicated by, for example, agonist-induced photoaffinity labeling."
Gq/11 arrives in the next paragraph as an addition, "The H 2 receptor does not only couple to G s proteins but also
to G q/11 proteins", and is qualified as holding "in some, but not all, H 2 receptor expressing cells", where no
such qualification is attached to Gs. The words "primary" and "secondary" are not used.

**Every piece of evidence it offers for Gq/11 is heterologous, and the review says so itself.** The Gq/11 paragraph
cites Hill 1990 and Hill et al. 1997, which are reviews and which 9.79 records do not support the coupling as far as
Hill 1997 is concerned; then "photoaffinity labeling studies with [ γ - 32 P]GTP azidoanilide revealed that H 2
receptor can activate both mammalian and insect cell G q proteins in addition to G s proteins ( Kuhn et al., 1996 ;
Leopoldt et al., 1997 ), whereas heterologous expression of H 2 receptors in rat cardiomyocytes has also been
reported to result in the interaction of recombinantly expressed H 2 receptors with G q/11 , next to G s proteins
( Wellner-Kienitz et al., 2003 )". So the review's whole case for Gq/11 is the three papers 9.79 already weighs, and
it labels the third "heterologous expression" and "recombinantly expressed" in its own words. Under the owner's
ruling of 2 November 2026 that transfected and reconstituted cases are too weak to stand alone, none of the three
stands alone.

**A symmetry that cuts both ways and belongs on the record.** The review's evidence for **Gs at the G-protein
level is also heterologous**: the same photoaffinity labelling, "in mammalian and insect cell expression systems
( Kuhn et al., 1996 ; Leopoldt et al., 1997 )", and then receptor-Gα fusion proteins, "studies with GPCR-G α fusion
proteins, which has permitted the analysis of H 2 receptor/G s α coupling with high sensitivity at the level of
ternary complex formation ... ( Kelley et al., 2001 ; Wenzel-Seifert et al., 2001 )", which are constructs. What is
native for Gs is the effector arm, "cAMP formation in membrane preparations from various tissues as well as cAMP
accumulation in various native cells (for review, see Hill, 1990 , and Hill et al., 1997 )". So the asymmetry
between the two transducers in this review is not that one has native G-protein-level evidence and the other does
not; it is that the Gs effector arm has native evidence while the Gq/11 effector arm is qualified to "some, but not
all" cells. A rule that removed a coupling for want of native G-protein-level evidence would, applied evenly to
this review alone, reach the Gs rows too; what keeps Gs is the native cyclase response and the 2013/14 field.

**A caution in the review that decision 9.79 did not hold.** Immediately after the Wellner-Kienitz citation:
"Interestingly, in this cell system also the G s -cAMP-PKO pathway promotes increases in cytosolic Ca 2+
concentration via the phosphorylation of L-type Ca 2+ channels ( Wellner-Kienitz et al., 2003 )." In the very system
cited for the Gq/11 interaction, the curators record that Gs raises cytosolic calcium on its own, through cAMP and
L-type channel phosphorylation. That is a second, independent reason a calcium readout does not identify the
transducer, alongside the cholera-toxin non-selectivity Zhu et al. 1994 established, which 9.79's addition of
31 October 2026 records. **"PKO" is what the PMC text reads**, verified in the raw HTML rather than a conversion
artefact, and is almost certainly a typo or deposit error for PKA; that quotation above all is to be rechecked
against the typeset PDF, as the bib note already warns for this article.

One sentence of the `panula2015iupharhistamine` note is narrower than the source and a uniquely-anchored
replacement was drafted: the note says "The Gq/11 sentence cites only the two Hill reviews", which is true of that
sentence but not of the paragraph. Nothing asserted anywhere rested on the omission, because 9.79 already names all
three papers as the Gq/11 evidence.

### Refusals, second sources and the one gap

- **`https://pmc.ncbi.nlm.nih.gov/articles/PMC13242166/`**: HTTP 200, 21,410 bytes, refused by
  `experiments/read_public_page.py` as a refusal or a human check. **Second source used, and it served**: Europe
  PMC's REST full text service. The same PMC host later served PMC4485016 to the same reader, so the refusal is
  per-request and not a standing block on the host.
- **The 2021/22 edition (PMID 34529832, doi 10.1111/bph.15538) was not read, after two routes.** Europe PMC
  reports `inEPMC: N`, `inPMC: N` and no PMCID, so there is no deposited full text despite its `license: cc by`;
  `https://bpspubs.onlinelibrary.wiley.com/doi/10.1111/bph.15538` answered **HTTP 403**. No cache or mirror of a
  refused page was read. **So "the field is absent from every edition after 2013/14" is established for five
  editions and not for 2021/22.** The risk is low, the field having been removed chapter-wide in 2015/16 and being
  absent either side of 2021/22, but it is a gap rather than a verified run. The Wiley connector would settle it and
  is not authorised in this session. **Narrowed 2 November 2026, and not closed.** The owner supplied pages 1 to 50
  of the chapter's 130 (`data/raw/supplied_papers/pmid34529832_conciseguide2021_pages1to50.pdf`, SHA-256
  `b95627b6695512d4c9db51d8111b647c0f10e68ba763608e1d107a72b4f5a743`; `data/raw` is not committed). Measured
  mechanically on the extracted text rather than read: 195,629 characters over those 50 pages, carrying 92
  family-like headings, in which **"Principal transduction" occurs 0 times**, against 83 occurrences in the 2013/14
  chapter. So the field's absence now rests on a large sample of this edition as well, and the run of five editions
  reads as six on the evidence available. **What is still not established**: the pages supplied stop short of the
  histamine receptors family, which the chapter's own contents page places at S94, so this edition's H2 row is
  unread and the absence is established across the supplied pages rather than the whole chapter. The single
  "Histamine" match in the text is that contents line. **Closed the same day, 2 November 2026**: the owner supplied the
  remaining two slices, pages 50 to 100 and 100 to 130
  (`pmid34529832_conciseguide2021_pages50to100.pdf`, SHA-256 `79c29c7aa9e007de0bbce588ebb2147cc0318b5aedcb91f8b03b11f9b93fe831`;
  `pmid34529832_conciseguide2021_pages100to130.pdf`, SHA-256 `9a7924f8020a82b61dcf7cdcbfa8dd4648fb29ec26ac9bccbf4a944baedd7285`),
  so the chapter is complete. **"Principal transduction" occurs 0 times in all 130 pages**, over 562,183 characters of
  extracted text, against 83 occurrences in the 2013/14 chapter. Measured mechanically on the extracted text, not
  read. So the field's absence is established for every edition after 2013/14, six of six, and the run is a verified
  run rather than five editions and an inference. **What the second slice makes newly readable, and what is still
  unread**: it holds the histamine receptors family at S94, so this edition's H2 row can now be read, which no pass
  has done; what rows the 2021/22 table carries in place of the removed field, and what it says about H2, is a reading
  for a Fable pass and is not asserted here.
- **The Guide to Receptors and Channels (GRAC), the pre-2013 predecessor series**, six editions (PMIDs 22040146,
  18347570, 17279063, 16550176, 15793590, 15082510), all `inEPMC: Y` but `isOpenAccess: N`. Three routes tried for
  the 5th edition (2011, PMC3315626): Europe PMC `fullTextXML` answered **HTTP 500**; PubMed Central through the
  PubMed service returned an **empty full text**; `https://europepmc.org/article/MED/22040146` was **refused by its
  robots file**. Not read, licence unverified. The 2025/26 abstract states the Concise Guide "supersedes all
  previous editions, including the 2023/24 Guide, and earlier Guides to Receptors and Channels", so the 2013/14 cell
  is the superseding statement and GRAC would only add whether the same `Gs` cell was published earlier still.
- **The GtoPdb download page is now behind the login as well**, which bears on `scripts/fetch_raw_sources.sh`.
  `https://www.guidetopharmacology.org/download.jsp`, read 2 November 2026 (no robots file served, SHA-256
  `bc800e56b88ffb125f7bf73e58fc8e35434421412cfa1dc17976afc106c507ed`), returns the login page: "The IUPHAR/BPS
  Guide to Pharmacology now requires all users to register and login in order to access the database." It offers a
  guest login "for a limited time"; **no login was used**. Its footer states GtoPdb's own licence, "This work is
  licensed under a Creative Commons Attribution-ShareAlike 4.0 International License".
- **The bulk data files themselves still serve without a login**, so the fetch script's three downloads still work:
  `.../DATA/interactions.csv` and `.../DATA/targets_and_families.csv` both answered HTTP 206 `text/csv` to a range
  request on 2 November 2026. `targets_and_families.csv` is GtoPdb version **2026.3.1, published 2026-10-12**, and
  its 37 columns are identity and orthologue mappings only, with **no transduction column**. So the public bulk
  route does not carry the transduction field and the login or API key remains the only route to it, as 9.79
  records.
- **No text addressed to an AI assistant** was found on any page read.

## 42. GtoPdb's HRH2 transduction field, read through the REST API with the owner's key (2 November 2026, decisions 9.79, 9.99, 9.23)

Read on Fable 5.1 on 2 November 2026, the database half of decision 9.79's outstanding check, section 41 holding the
publications half; the owner wanted both "because evidence could contradict each other" (28 October 2026). The key
the owner obtained on 2 November 2026 is supplied by the environment's proxy as the `GTP-API-Key` header and is in no
file, page, log or commit. Route: https, the REST API on `www.guidetopharmacology.org` only, the exception CLAUDE.md
records under "Reading sources"; no page under `/GRAC/`, no form login and no guest login. The read followed the
comparison template written in advance (section 6 of the findings file of the publications pass, in the session's
scratchpad), recording its seven items before interpreting, and classified by its criteria. The raw responses are in
the scratchpad directory `gtopdb_api_2026-11-02/`, hashed below.

**The field is a ranked, two-part annotation, and it ranks Gq/11 primary and Gs secondary. GPCRdb's sheet copied it
faithfully, so the ranking is the curators' and not a field-order error.** Under the template this is its
"contradiction" case, first branch: the live field disagrees with the two curator-authored publications of section
41, the 2013/14 Concise Guide's "Principal transduction: Gs" and Panula et al. 2015's Gs-first wording, and the
disagreement rests on the two papers decision 9.79 already weighs and on nothing new.

### The endpoint, and the record verbatim

The web-services page (`https://www.guidetopharmacology.org/webServices.jsp`, read 17:10:57 UTC with
`experiments/read_public_page.py`, SHA-256 `35d0cf00c0465ab9da07a6b46a16570a7574790f416da0a09b3e64a42636ab18`, no
robots file served) documents "GPCR transduction mechanisms {base_url}/targets/{targetId}/transduction species
(optional): the species common name". `GET https://www.guidetopharmacology.org/services/targets/263/transduction`,
17:09:33 UTC, HTTP 200, 2,571 bytes, SHA-256 `c919dbc8fbbf7987d101dc7a95964cb09d838b1b510b1a43bf83637a91e3d15b`,
returns two records, here with the reference objects shortened to their PMIDs:

```
{"targetId": 263, "transducers": "G<sub>q</sub>/G<sub>11</sub> family", "effectors": "Phospholipase C stimulation",
 "comments": "", "secondaryMechanism": false, "refs": [pmid 8961278 (Kühn et al. 1996), pmid 2553705 (Mitsuhashi et al. 1989)]}
{"targetId": 263, "transducers": "G<sub>s</sub> family", "effectors": "Adenylyl cyclase stimulation",
 "comments": "", "secondaryMechanism": true, "refs": [pmid 8961278 (Kühn et al. 1996), pmid 2553705 (Mitsuhashi et al. 1989)]}
```

The `refs` arrays are the same two objects on both records (referenceId 4055, "G proteins of the Gq family couple
the H2 histamine receptor to phospholipase C.", Mol Endocrinol 1996;10:1697-1707; referenceId 4056, "Multiple
signaling pathways of histamine H2 receptors. Identification of an H2 receptor-dependent Ca2+ mobilization pathway in
human HL-60 promyelocytic leukemia cells.", J Biol Chem 1989;264(31):18356-62).

**The seven items of the template.** (1) Release: the endpoint prints none and the API has no version endpoint
(`services/version` and `services/release` answer 404); the page says the base URL "points to the current version of
the API", updated "in line with normal database release cycles". The field is therefore dated as the live API on
2 November 2026; the same host's bulk `targets_and_families.csv` that day is release 2026.3.1 published 2026-10-12
(section 41). (2) Labels: two records each carrying a boolean `secondaryMechanism`, `false` on Gq/11 and `true` on Gs,
which is a labelled primary/secondary split and not an unlabelled list. The website's own headings are behind the
login and were not read; the flag's meaning was checked instead on the beta2-adrenoceptor (`targets/29/transduction`:
Gs `false`, Gi/o `true`) and the H3 receptor (`targets/264/transduction`: Gi/o `false`, the only record). (3) Order:
Gq/11 then Gs. (4) Effectors: phospholipase C stimulation on Gq/11, adenylyl cyclase stimulation on Gs. (5)
References: PMIDs 8961278 and 2553705 on each half, nothing else. (6) Species and comment: `comments` is empty on both;
no species field exists on the record; the documented `species` parameter returns byte-identical output for Human,
Rat, Mouse, Guinea pig and Zebrafish (all SHA-256 `c919dbc8...`). The target record `targets/263` is one record for
human (P25021), mouse (P97292) and rat (P25102), and `targets/263/interactions` does carry `targetSpecies` (Human,
Rat), so the absence is specific to the transduction field: **not annotated**, as the template says to record rather
than inferring human. (7) Route: API key, https, 2 November 2026 17:09-17:10 UTC, no login. `targets/263/function`
and `targets/263/comments` were searched for transducer wording and state none.

### The comparison with GPCRdb's sheet

The `GtoPdb` sheet of `GPCR-G_protein_couplings.xlsx` (fetched 14 October 2026, `docs/data_sources.md`), HRH2 row:
Primary Transducer `Gq/11`, Secondary Transducer `Gs`, PrimaryEffectors `Phospholipase C stimulation`,
SecondaryEffectors `Adenylate cyclase stimulation`, primary_PMID `8961278|2553705`, secondary_PMID
`8961278|2553705`. Every field matches the API record above (the one difference is "Adenylate" for "Adenylyl").
So `configs/admitted_receptor_g_alpha_coupling.csv` holds what GtoPdb says, and 9.23's reading of the sheet's
ranking as noise is, for this receptor, not borne out: the sheet is faithful and the ranking is in GtoPdb's data.

Two things follow for rows already on the record. **9.99's citation defect originates in GtoPdb, not in GPCRdb's
copying**: the sheet's `primary_PMID` and `secondary_PMID` both read `8961278|2553705` because the curators attach the
same two references to both halves, including Mitsuhashi 1989 to the primary-Gq/11 half; 9.99's correction of the
table rests on its own reading of that paper and stands. **The two curator statements are the same database at two
dates**: the about page states the Concise Guide "is created from a snapshot of the database summary pages", so the
2013/14 "Principal transduction: Gs" cell is a 2013 snapshot of the curators' data and the live field reads primary
Gq/11 in 2026. Whether the field changed between the two, or the 2013/14 row was a separately curated column, the
API cannot show, carrying no history; it is recorded as not determinable.

**Under the template's criteria, this is the contradiction case and its decisive item falls on the already-weighed
side.** The primary-Gq/11 half cites only Kühn 1996 and Mitsuhashi 1989. The first is one of the three heterologous
papers 9.79 weighs (rat H2, insect and COS cells, a co-transfected G alpha for the inositol phosphate arm; 9.99); the
second concludes a cholera-toxin-sensitive coupling and is the paper 9.99 removed from the Gq/11 rows. No paper new
to the row supports the ranking, so nothing further has to be read on its account, and the owner's ruling of
2 November 2026 in 9.97, that transfected and reconstituted cases are too weak to stand alone, applies to the field's
own evidence directly. What the field cannot settle, as the template said in advance: whether the Gq/11 rows stay,
the field being a ranking and not evidence; and the species of the annotation.

**One observation outside the template, recorded and not interpreted.** On the H1 receptor (`targets/262/transduction`)
the record flagged primary is Gq/11 with "Adenylyl cyclase stimulation" (comment: "Stimulation of cAMP accumulation is
via G<sub>&beta;&gamma;</sub> subunits of G<sub>q</sub>", ref 16189696) and the one flagged secondary is Gq/11 with
"Phospholipase C stimulation" (ref 7695921). The flag attaches to a transducer-effector pair, and on H1 the pair
flagged primary is not the receptor's defining response. Both H1 rows name the same family, so this says nothing about
a family ranking; it is kept for a reader weighing how much curatorial care the flag carries.

### Licence and citation, as the curators publish them on 2 November 2026

The owner forwarded the curators' request, "When using GtoPdb please can you give us attribution, it really helps",
pointing at the two pages below, both read with `experiments/read_public_page.py`, neither needing the key, no robots
file served by the host.

- `https://www.guidetopharmacology.org/about.jsp` (17:10:37 UTC, HTTP 200, 39,877 bytes, SHA-256
  `3009f47cb50e63318d52bd000985f84ac77e9c9acc7472d0b8e665b3ff0c64f6`): "License The Guide to PHARMACOLOGY database is
  licensed under the Open Data Commons Open Database License (ODbL) . Its contents are licensed under a Creative
  Commons Attribution-ShareAlike 4.0 International License". This is the wording `docs/data_sources.md` records from
  the same page read on 11 October 2026; **it still matches.** The web-services page states the same and adds "Our
  license specifies that use of GtoPdb data requires attribution."
- `https://www.guidetopharmacology.org/citing.jsp` (17:10:39 UTC, HTTP 200, 33,102 bytes, SHA-256
  `b76c2446b6603062cd2dc9ac152501af35ebc30c19afb652d139b80c3792bf1ac`): "For a general citation of the database please
  cite the article published in the Nucleic Acids Research Database Issue. Harding SD, Armstrong JF, Faccenda E,
  Southan C, Alexander SPH, Davenport AP, Spedding M, Davies JA. (2025) The IUPHAR/BPS Guide to PHARMACOLOGY in 2026 .
  Nucl. Acids Res. 2026. 54(D1):D1446-D1456. doi: 10.1093/nar/gkaf1067 . [ Full text ]. PMID: 41160876 ." and, for
  individual data, "Work using the detailed target pages and family introductions (information from IUPHAR-DB) should
  give the appropriate IUPHAR/BPS Guide to PHARMACOLOGY CITE reference. Full citation information can be found at the
  bottom of each page. Example citation formats: Baker JG, ... Adrenoceptors in GtoPdb v.2023.1. IUPHAR/BPS Guide to
  Pharmacology CITE. 2023; 2023(1). Available from: https://doi.org/10.2218/gtopdb/F4/2023.1." The transduction field
  is detailed-target-page data, so the attribution the curators ask for is the NAR 2026 paper plus the histamine
  family's CITE reference. The family page that prints it is behind the login; Crossref resolves
  `10.2218/gtopdb/F33/2025.3`, "Histamine receptors in GtoPdb v.2025.3", IUPHAR/BPS Guide to Pharmacology CITE, issued
  10 September 2025, first author Chazot P, licence URL `http://creativecommons.org/licenses/by-sa/4.0`, and answers
  404 for `F33/2026.1`, `F33/2026.2` and `F33/2026.3`, so v.2025.3 is the latest registered on 2 November 2026. PMID
  41160876 is confirmed on Europe PMC (Nucleic Acids Res 2026;54(D1):D1446-D1456, doi 10.1093/nar/gkaf1067).
  `docs/references.bib` holds the 2024 paper (`harding2024iuphar`, PMID 37897341) and not the 2026 one; an entry is
  owed if the project cites GtoPdb by the form the curators now ask for.

### Refusals, and what is not verified

No address refused today; `services/version` and `services/release` are 404s for endpoints the API does not
document, not refusals. Not verified: the website's own headings over the two halves for target 263 (behind the
login, deliberately not read); the GtoPdb release the API served (not printed); whether a histamine CITE newer than
v.2025.3 exists (behind the login). No text addressed to an AI assistant was found on any page or in any response.

## 43. Dessauer et al. 2017, the IUPHAR AC review, for the two gaps 9.97 left open (2 November 2026, decisions 9.97, 9.20, 9.86)

Supplied by the owner on 2 November 2026 as the publisher's PDF, the review 9.97's source list named as unreadable
(PMC answered with a browser check, the publisher blocks full-text download). Pinned at
`data/raw/supplied_papers/pmid28255005_dessauer2017.pdf`, SHA-256
`3c35fb0fb56902b5ae61bd66339e370f1241c8fcd5db5c3b5e907eef48371624`, 3,705,262 bytes, 47 pages, printed pages 93-139;
`data/raw` is gitignored, so the file is not redistributed. Read in full on Fable 5.1 on 2 November 2026. This section
extends section 40 (Sunahara, Dessauer and Gilman 1996) and does not restate it.

**Born-digital and quotable.** `/Creator` Arbortext Advanced Print Publisher 9.1.510, `/Producer` Acrobat Distiller
10.0.0; unlike the Sunahara scan, the text layer is reliable. Its one systematic defect is that Greek letters extract
as Latin ("Gas", "Gai", "Gbg", "Gao"); every quotation below was checked against the rendered page image and α, β, γ
restored. The PDF-to-printed offset is 92 (PDF page 1 is printed 93), confirmed on PDF pages 2, 20, 30 and 47. No text
addressed to an AI assistant is present (searched).

**Identity verified.** PubMed 28255005 and Europe PMC (both read 2 November 2026): Pharmacol Rev 69(2):93-139, April
2017, doi 10.1124/pr.116.013078, six authors Dessauer, Watts, Ostrom, Conti, Dove, Seifert, PMC5394921. Every field
of 9.97's citation is correct.

**Licence, verified on the paper and restrictive.** "Copyright © 2017 by The American Society for Pharmacology and
Experimental Therapeutics" and "1521-0081/69/2/93–139$25.00" (p. 93, masthead). No Creative Commons or open-access
statement in the 47 pages; Europe PMC isOpenAccess N, licence none. So quotation only, and **Table 3 is reproduced as
a table in no committed file**, as with Sunahara's Table 2.

**Does it carry a per-isoform G-protein regulation table?** Partly. Section II.D (pp. 112-113) opens "Table 3
summarizes regulation of mAC isoforms"; Table 3 (p. 112), "Regulation of mAC isoforms", "adapted and updated from that
published by Ostrom et al. (2012)" (Ostrom is a coauthor), is a regulator-by-effect-by-isoform table with references.
**It has no Gαo row and no Gαz row.** Gαz, Gz and "alpha z" occur nowhere in the review; Gαo occurs only in the
abbreviations list, "α-subunit of the G-protein Go that is widely expressed in the CNS and neuroendocrine cells and
mediates inhibition of calcium channels" (p. 95), a definition giving it no cyclase role, and nowhere in the body. The
Gαi row does not separate Gαi1/2/3. The legend declines to mark evidence type per row: "Some of the effects listed have
been clearly demonstrated as 'direct' using purified, cell free components, whereas others have only been shown in
intact cells." (p. 112).

### Gap 1: AC7 and AC9, every statement with its evidence type

**Gαs stimulation (both):** "ACs 1–9 are activated by Gαs, and ACs 1–8 are also activated by FSK." (p. 99); "All mACs
are activated by Gαs (Tang and Gilman, 1992; Iyengar, 1993; Jones et al., 1990)" (p. 112); Table 3 "Gαs | Stimulation |
All isoforms | Iyengar (1993)". Evidence type unstated; all three references predate the cloning of AC7 (Watson et al.
1994) and AC9 (Premont et al. 1996), so for these two isoforms the universal is asserted, not evidenced here. AC9 in
native human cells: "human monocytes and neutrophils express AC activity that is effectively stimulated by the β2AR
and histamine H2 receptor, whereas FSK is almost ineffective" (p. 119), an AC9-attributed activity (the attribution
indirect, via FSK-insensitivity and mRNA); Seifert, a coauthor, is senior author of those papers.

**Gαi inhibition:** "Only ACs 1, 5, and 6 are directly inhibited by Gαi (Federman et al., 1992; Taussig et al., 1993a,
1994; Chen and Iyengar, 1993)." (p. 112); Table 3 "Gαi | Inhibition | AC1, AC5, AC6; not AC2". **AC7 and AC9 are not
named**; they are covered only by the unreferenced universal "Only", and the sole explicit per-isoform negative is "not
AC2". No stated negative for AC7 or AC9. Evidence type by the references: Taussig 1993a/1994a purified and reconstituted
(Gilman laboratory; section 37), Federman 1992 and Chen and Iyengar 1993 transfected.

**Gβγ:** Table 3 "Gβγ | Inhibition | AC1, AC3, AC8" and "Stimulation (conditional) | AC2, AC4, AC5, AC6" - **AC7 and
AC9 absent from both.** AC7 appears only in prose: "This effect depends on Gβγ signaling and expression of AC7, a Gβγ-
sensitive isoform" (p. 111, Ehrlich et al. 2013, whose title ends "in human embryonic kidney 293T cells" - transfected),
which the table omits. AC9 nowhere under Gβγ. On AC5/AC6 (the removed GNG2 edge): "When overexpressed, Gβγ subunits have
been reported to inhibit ACs 5 and 6 (Bayewitch et al., 1998). However, cellular and in vitro assays using purified
proteins display a conditional stimulation of AC5 and AC6 by Gβγ (Gao et al., 2007; Thomas and Hoffman, 1996)" (p. 112)
- evidence type stated: overexpression for the inhibition, purified-protein for the conditional stimulation; Gao 2007
and Brand 2015 are Dessauer's own laboratory. So where Sunahara 1996 said βγ "not ACV, VI", this review lists AC5 and
AC6 under conditional stimulation and treats the 1998 inhibition report as superseded.

**Ca2+/CaM and Ca2+:** "AC5 and AC6 are inhibited by submicromolar concentrations of Ca2+; AC1 and AC8, and to a lesser
extent AC3, are stimulated by low concentrations of Ca2+ via CaM" (pp. 112-113); Table 3 "Ca2+ | Inhibition | AC5, AC6",
"Ca2+/CaM | Stimulation | AC1, AC3 (weak), AC8". AC7 and AC9 named only by the universal high-Ca2+ inhibition (which
Sunahara marked "nonphysiological" at 100 µM). Evidence type unstated.

**PKC and PKA:** Table 3 "PKC | Stimulation | AC1, AC2, AC3, AC5, AC7" and "PKA | Inhibition | AC5, AC6, AC8". **AC7's
PKC stimulation is its one regulation beyond Gαs** (Sunahara gave PKC to "ACII, V" only); AC7 reference Watson et al.
1994, mouse cloning paper; evidence type unstated. AC9 named under neither.

**FSK (AC9's one negative):** "ACs 1–8, but not AC9, are activated by FSK" (p. 119); Table 3 "FSK | Stimulation | All
isoforms (except AC9)". Not a G-protein edge, but AC9's only stated negative, with native-cell support (p. 119). Cumbay
and Watts 2004, "Novel regulatory properties of human type 9 adenylate cyclase", is cited only here; its G-protein
content, if any, is not carried into the review.

### Gap 2: Gαz and type VI

The review is silent - no Gαz anywhere, no Gαz row, the Gαi row undivided. It neither resolves nor repeats Sunahara's
table-versus-body disagreement; GNAZ-into-ADCY6 still rests on Sunahara's references 54 and 63, to be read directly.
The Chen and Iyengar 1993 abstract notes GTPase-deficient Go1α did not inhibit type 2 in co-transfected COS-7 cells, a
transfected negative consistent with Sunahara's "Goα ... not ACII"; it says nothing about Gz.

### Giα and type II: the review's "not AC2", and whether it is independent

The review states "not AC2" twice with no hedge (Table 3; "Only ACs 1, 5, and 6 are directly inhibited by Gαi",
p. 112), firmer than Sunahara 1996's "Attractively, Giα and Goα appear not to inhibit these enzymes directly" (section
40) and dropping Taussig 1994a's "it is conceivable that Giα might inhibit type II adenylyl cyclase under some condition
not tested". The Gαi row cites three laboratories, but: Federman 1992 (Nature 356:159, PMID 1312225, abstract read
2 November 2026) is about Gβγ stimulation of AC2, not a Giα-inhibition test; and **Chen and Iyengar 1993 (J Biol Chem
268:12253, PMID 8389756, abstract read 2 November 2026, full text unread) reports the opposite of "not AC2"**:
"Transfection with Q205LGi2-alpha but not Q205LGo1-alpha resulted in 50-60% inhibition of hCG-stimulated cAMP
accumulation of the type 2 adenylyl cyclase. hCG stimulation of types 3 and 6 adenylyl cyclases was also extensively
inhibited by co-transfection with the Q205LGi2-alpha cDNA. Treatment with 4 beta-phorbol 12-myristate 13-acetate of
cells transfected with the type 2 enzyme cDNA resulted in ... a complete suppression of the Q205LGi2-alpha inhibition of
the type 2 adenylyl cyclase. However, similar treatment did not affect Q205LGi2-alpha inhibition of the type 3 and type
6 adenylyl cyclases. These data indicate that many if not all types of adenylyl cyclases may be susceptible to
inhibition by Gi2-alpha, but this inhibition can be regulated by protein kinase C in a type-specific manner." Dessauer
coauthored Sunahara 1996, the review is dedicated to Gilman (p. 93), and Taussig 1994a's authors are Taussig, Tang,
Hepler and Gilman (PMID 8119955, no Dessauer) - the Gilman laboratory. So "not AC2" in 2017 is that laboratory's
reconstituted result restated by a former member, hedge removed, not an independent second source; and the one
independent-laboratory primary paper the row cites contradicts the flat negative in a transfected system. Under the
owner's ruling of 2 November 2026 ("transfected and reconstituted cases are too weak of evidence to stand alone") the
Chen and Iyengar positive cannot stand alone either, but the ruling spoke to a negative removing an edge, and this is
a transfected positive against a reconstituted negative - a direction it did not address. The same abstract reports
Gi2α inhibition of AC3 (GNAI-into-ADCY3), one of section 40's 26 unaddressed edges.

### GNAL

Gαolf is named only with AC3 (native olfactory tissue): "olfactory receptors, AC3, and Gαolf) are expressed in the
distal nephron (Pluznick et al., 2009)" and "AC3 ... located within olfactory cilia" (p. 115). No test of Gαolf on any
other isoform. Section 40's "GNAL not supported in either direction" stands, now with native evidence for AC3 alone.

### Evidence type, the review's account of its own systems

"organ membranes ... relatively close to the physiologic situation" (p. 97); "most studies are conducted with crude Sf9
membranes overexpressing a given AC isoform" (p. 97); "HEK293 cells endogenously express several mACs, providing
background activity" (p. 97); "formally, intact cell assays do not reflect AC activity assays but constitute cAMP
accumulation assays" (p. 99); "AC isoform knockout serves as the most reliable tool" (p. 113). Structures are dog 5C1
and rat 2C2 (Table 1, p. 99); no species restated beside any Table 3 entry.

### Against the graph, what moves from section 40

Nothing in the edge counts. The 9 GNAI1/2/3-into-ADCY1/5/6 edges stay supported (Gαi undivided); the 3 GNAI-into-ADCY2
edges stay contradicted, now with a transfected positive (Chen and Iyengar) on record against the negative; GNAO1 (4)
and GNAZ (9) are not addressed; the 26 unaddressed edges stay unaddressed by any referenced per-isoform statement, the
"Only ACs 1, 5, and 6" universal being unreferenced for AC3/4/7/8/9. The GNG2-into-ADCY5 edge: this review treats the
1998 βγ-inhibition report as superseded by conditional stimulation, consistent with section 40 removing the edge.

### A second source was not needed and was not sought

This source was supplied and read in full, so there was no failure to answer. Where it is silent - AC7 and AC9 beyond
Gαs, Gαo, Gαz, type VI - that silence is reported as silence. Candidates for the still-missing primary evidence, from
this review's own reference list: Watson et al. 1994 (AC7 cloning, mouse, J Biol Chem 269:28893), Yan et al. 2001 (AC7
regulation, J Biol Chem 276:8500), Premont et al. 1996 (AC9 cloning, J Biol Chem 271:13900), Cumbay and Watts 2004
(human AC9 regulation, J Pharmacol Exp Ther 310:108); and Sunahara's references 54 and 63 for Gz/type VI. No
recommendation on the edges is made here; that is the owner's under 9.97 and 9.20.

----- END SECTION 43 -----

## 44. Text moved from decision 9.97 (8 November 2026)

Moved verbatim from row 9.97 of `docs/open_decisions.md` on 8 November 2026, when the row reached its length ceiling
and the owner's rulings on its two questions had to be added; the row keeps a pointer here. Section 40 holds the full
reading this paragraph summarises.

> **Added 1 November 2026, from the Fable reading of the owner's supplied PDF of Sunahara, Dessauer and Gilman 1996** (PMID 8725398, doi:10.1146/annurev.pa.36.040196.002333, verified against PubMed and Crossref; `docs/label_source_review.md` section 40). **The source is read, and it does not cover every isoform the graph holds.** Table 2, p. 468, names types I, II, III, IV, V, VI and VIII; **type VII is absent from it** and p. 473 marks its beta-gamma status "VII unknown"; **type IX is absent from it entirely**, appearing only in Figure 1 (p. 463), Table 1's tissue distribution (p. 466) and a distributional sentence (p. 465). The graph holds ADCY1 to ADCY9 (`ADENYLYL_CYCLASE_SYMBOLS`, `build_physiology_graph.py`), so **ADCY7 has only "All eight of the mammalian adenylyl cyclases characterized thus far can be stimulated directly by Gsa" (p. 468) and ADCY9 has nothing**; 9.97's premise that a per-isoform correction needs a source covering all of them is therefore not met by this source alone. **Per isoform, what it states.** Gia inhibits "ACI, V, VI; not ACII" (Table 2, p. 468). Goa inhibits "ACI; not ACII, V, VI" (Table 2), and type I is "uniquely (although not dramatically) inhibited by Goa" (p. 475). Gza inhibits "ACI, V" (Table 2); **the body and the table disagree here** - p. 470 groups Gza with Gia1/2/3 for "type V or type VI" without saying which subunit was tested on which isoform - so ADCY6 for GNAZ is unresolved within the source. The abstract omits Gz, so an abstract-only reading misses it; this is the paper's own Gz evidence, which Taussig 1994 cannot supply. Ca2+-CaM stimulates "ACI, III, VIII", with ACIII requiring "Gsa or forskolin" (Table 2; p. 471). Ca2+ alone inhibits ACV, VI at 0.1-1 uM, while the universal inhibition at 100 uM is marked "nonphysiological" (p. 472). PKC stimulates ACII, V; PKA inhibits ACV, VI (Table 2). **Against the 45 Gi/o edges: 12 are supported (GNAI1/2/3 into ADCY1, 5, 6; GNAO1 into ADCY1; GNAZ into ADCY1, 5), 6 are contradicted by a stated negative (GNAI1/2/3 into ADCY2; GNAO1 into ADCY2, 5, 6), 1 is unresolved (GNAZ into ADCY6) and 26 are not addressed.** **GNAL is not supported in either direction**: Golf is named once, as "an olfactory form of Gsa" localised with type III in olfactory cilia (p. 463), and is tested on no cyclase. **On G beta gamma, the second question.** The repository's reading is confirmed and is stronger than potentiation: beta-gamma "exerts striking stimulatory effects when tested with type II and type IV adenylyl cyclase, and **these effects are dependent on coincidental activation by Gsa**" (p. 469), Table 2 commenting "Dependent on Gsa", and the review calls it "conditional activation" (p. 469). It inhibits type I, "a reasonably potent and very efficacious inhibitor of type I adenylyl cyclase ... the effect of beta-gamma appears to be exerted directly on the enzyme" (p. 469), and "perhaps VIII" (p. 475); the beta-gamma for that inhibition comes from Gi or Go, since "only low concentrations of beta-gamma can be achieved by activation of Gsa, while substantially higher concentrations can be obtained by activation of Gi or Go" (p. 469). **The graph's GNG2 into ADCY5 `inhibits` edge is contradicted three times**: Table 2's two beta-gamma rows both read "not ACV, VI" (p. 468), "beta-gamma has no effect on the type V or type VI enzyme" (p. 471) and "Goa and beta-gamma appear uninvolved" (p. 476). The review also denies the subunit specificity that a single gamma edge implies: "There is as yet little evidence for this mechanism. Most combinations of beta and gamma subunits tested have similar abilities to inhibit or activate type I or type II adenylyl cyclase" (p. 470). **The abstract's "coincidence detectors" rests on exactly the conjunction the owner must rule on**, and on nothing else: Gsa with Ca2+-CaM for types I and VIII (p. 469) and Gsa with beta-gamma for types II and IV, "the system thus appears to be designed to respond synergistically when two pathways are activated simultaneously - a low-concentration Gs-linked pathway and a high-concentration Gi- or Go-linked pathway. Again, these cyclases are designed as coincidence detectors" (pp. 469-470). **Evidence type, the first question.** Gsa stimulation: "The majority of these studies have been performed by reconstitution of membranes from cells expressing defined subtypes of the enzyme with activated (GTPgammaS-bound) Gsa" (p. 468). Gia inhibition: first "studies of cells transfected with cDNAs encoding constitutively activated (GTPase deficient) mutants" (p. 470), then purified myristoylated recombinant protein, the review noting that the earlier preparations misled twice, through "modest contamination of early Gia preparations with Gsa, and the requirement for myristoylation of Gia to observe inhibitory effects" (p. 470). Beta-gamma: purified, 5-100 nM, "exerted directly on the enzyme" (p. 469). **Every stated negative in the review is a reconstituted or heterologous negative, and the review attaches no reference to any of them**: they are carried in Table 2's subtype column and argued nowhere in the body. **The review's own practice on a transfected negative cuts the other way, and is the most relevant passage in it for 9.20**: "we view as premature claims that type I (or other) adenylyl cyclase is not responsive to Gsa in vivo" (pp. 468-469), naming three artefact routes - low receptor, Gs low relative to cyclase, expression "in inappropriate cellular compartments" - and a worked case, "Although 293 cells transfected with type I adenylyl cyclase cDNA do not appear to respond to isoproterenol, they do respond to PGE1" (p. 469). It applies that scrutiny to a transfected negative and not to its own reconstituted ones, without argument. **On Taussig's limit on its own negative, the review confirms the direction and not the security.** It carries "not ACII" flatly and drops Taussig's "it is conceivable that Gia might inhibit type II adenylyl cyclase under some condition not tested", replacing it with a teleological rationale and a hedge of its own: "Attractively, Gia and Goa appear not to inhibit these enzymes directly, since such effects would be in opposition to those of their associated beta-gamma subunits. There is as yet no obvious mechanism for inhibition of this group of cyclases" (p. 476). "Appear not to" and "as yet no obvious mechanism" are the same temporal hedge in weaker words, and the scheme is marked provisional twice: "the identification and characterization of additional members of the family will require modification of this scheme" (pp. 473, 475) and "Patterns of inhibition ... will ultimately require rationalization with the physiology of the cells in which they are expressed; for now, this is difficult" (p. 475). Gilman is senior author of both papers, so this is the same laboratory restating its own result at lower resolution, not a second source confirming it. **Species**: Figure 1 (p. 463) names the clones as rat for types II, III, IV, V, VI and VIII, bovine for type I, mouse for type VII, human for type IX; the chromosomal locations are "the human counterparts". No species is restated beside any regulation result. **Licence, read on the paper**: "Copyright (c) 1996 by Annual Reviews Inc. All rights reserved" (p. 461), and Crossref registers no licence for the DOI - so quotation only, and Table 2 is not reproduced as a table in any committed file **Both questions ruled, 2 November 2026.** (1) On whether insensitivity shown only in a reconstituted or transfected system may remove an edge, the owner: "transfected and reconstituted cases are too weak of evidence to stand alone". So such a negative does not remove an edge by itself, and the six Gi/o-to-cyclase edges a stated negative of Sunahara et al. 1996 contradicts are kept pending evidence that does not rest on those systems alone; the twelve the review supports stand, and the twenty-six it does not address are untouched. The asymmetry the Fable reading found is what the ruling answers: every stated negative in that review is reconstituted or heterologous and carries no reference, while the review itself calls it "premature" to conclude from a transfected system that type I does not respond to Gs alpha. **This is an evidentiary standard, not only a cyclase ruling, so it bears on 9.20 and is recorded here under "Related decisions are decided one by one"**: 9.20 ruled on admitting a coupling from heterologous evidence, this rules on removing an edge from it, and neither is precedent for the other. Whether the standard belongs in `CLAUDE.md` as a standing rule is put to the owner and is not assumed. (2) On how G beta gamma is represented, the owner chose **a conjunction relation**, the review stating that "these effects are dependent on coincidental activation by Gs alpha" (p. 469), so a plain positive edge misstates it and leaving the edges out loses it. The linear-response encoder has no conjunction, and 9.81 ruled against a minimum over the signed field ("better handled by a different control"), so how to build one is a design question: a pass of 2 November 2026 is setting out the options with their costs against the contraction bound and the cases of `docs/nonlinearity_inventory.md`, for the owner to choose. **Not waiting on either ruling**: the graph's GNG2 to ADCY5 edge, which the review contradicts three times and which no committed code or config holds, so it goes whatever shape the conjunction takes

## 45. Text moved from decision 9.123 (8 November 2026)

Moved out of row 9.123 of `docs/open_decisions.md` on 8 November 2026, when the row reached the length ceiling
`tests/test_decision_log_integrity.py` holds. It is the Fable pass's reading of the files the owner supplied that day,
which the row now points to. Nothing is changed; the text is as it stood in the row.

**Added 8 November 2026, later: the files the owner supplied, read on Fable** (pinned with their digests in `data/raw/supplied_papers/`: Kern et al. 2026, Sato et al. 2021 supplementary table S2, Sóskuti et al. 2024 supplement, Kalvass et al. 2007, Doran et al. 2005, and Morales et al. 2024's dataset, descriptors, R code and supplementary methods; notes in that session's scratchpad, `kpuu_supplied_pass.md` and `kpuu_supplied_values.csv`). **Five of ma2024's six single-source values are settled**: Doran et al. 2005 (Drug Metab Dispos 33:165-174, PMID 15502009) Table 4 gives the wild-type (FVB) mouse brain-to-plasma AUC ratios, 12 (cyclobenzaprine), 6.1 (fluvoxamine), 2.1 (hydrocodone), 12 (methylphenidate) and 2.9 (propoxyphene), equal to ma2024's Kp,brain, from one 3 mg/kg subcutaneous dose sampled at 0.5 to 5 hours; the unbound fractions that turn them into Kp,uu,brain are not in Doran et al. and are probably Maurer et al. 2005 (Drug Metab Dispos 33:175-181, PMID 15502010), still needed. Kalvass et al. 2007 (PMID 17237155) is not their source. **Warfarin**'s 0.19 is in neither paper, a single two-hour mouse point, and Sóskuti et al. place warfarin above 0.3: two reasons to drop it. **Kern et al. 2026's article holds no table of values**, so its supplementary file 1 is still needed; the article classifies seven dihydropyridines by penetrance and names neither nicardipine, nisoldipine nor lercanidipine, which the corpus cites to it. **Nifedipine's 8.636 is the plain mean of 1.03 and 16.242**; no Kp,uu,brain can be 16, so 16.242 is probably another quantity swept into the column, and 1.03 is the only compatible figure. **Of the six drugs of Fridén 2011 alone**, mitoxantrone is in neither Sato's supplement nor Sóskuti's measured set, alprazolam, sulfasalazine and neostigmine are in no supplied file, and clonidine gains a qualitative second source (Sóskuti et al. encode their 58 measured values only as cell colour, red for 0.3 or below and green above; the pass recovered the colours, 58 of 83 cells, as the paper counts, and clonidine is green, agreeing in direction with the mouse 0.74). **Three sources now confirm this decision's finding**: Morales et al. and Sato et al. both give Fridén et al. 2009's atenolol 0.026 and nadolol 0.037 against friden2011_via_chembl's 2.25 and 2.63. **Checked clean**: all 86 corpus values of morales2024 match its dataset (157 rows, every technique in vivo: microdialysis, brain slice or homogenate; phenytoin's human and propranolol's monkey rows labelled as such); all 38 of sato2021 match its table. **New, for the owner**: 22 of sato2021's values are human or monkey measurements, correctly labelled, and 14 drugs rest on one of them alone, while rat values differ by up to 16-fold (olanzapine 2.450 in rat against 0.15 in human), so the species of the value the exposure chain takes matters; and Sóskuti et al. contradict imipramine's 0.015 and metoclopramide's 0.669 (Doran et al.'s knockout-to-wild-type ratio of 6.6 for metoclopramide agrees with Sóskuti). **A pin corrected**: the file first pinned as Morales et al.'s article is its supplementary methods, renamed the same day; the article itself was not supplied. Text addressed to AI and reported, not acted on: the BMJ PDF's page margin "Protected by copyright, including for uses related to text and data mining, AI training, and similar technologies", and the PubMed tool's notice.

## 46. The seventeen Kp,uu,brain sources classified by kind (11 and 12 November 2026, decision 9.123)

The owner ruled on 11 November 2026 to "exclude all prediction-only values", extended the same day to a value with
"model or default assumption inclusion". Acting on that needs to know, per source, what its values **are**. Only two
of the seventeen were classified before this: `ma2024` and `umemori2022`. A Fable pass classified the rest (all 122
turns served by `claude-fable-5-2`, verified from the transcript before its findings were read). The owner supplied
Umemori et al. 2022's article and both supplement files; the archive's SHA-256 is
`a855f613882f0c282b3cb6403574a321c6a8fa74827772242362ceb286d27164`.

`data/raw/label_review/` is absent from the container this was done in, so every statement about which column the
corpus took is from the committed configs and the papers, not from the corpus files.

| file | kind | species, method |
| --- | --- | --- |
| `friden2009` | primary measurement | rat, combinatory with brain slice |
| `bundgaard2012` | primary measurement | rat, wild-type arm, steady state |
| `orozco2020` | primary measurement | rat, intravenous infusion |
| `kern2026` | primary measurement, in an epidemiology paper's supplement | Wistar Han rat; nifedipine also mouse |
| `culot2013` | mixed by column; the corpus holds the two in vivo columns | rat, near steady state |
| `morales2024` | compilation of measurements, one reference, technique and animal per row, not averaged | 144 rat, 11 mouse, 1 human, 1 monkey |
| `gulave2025` | compilation of rat microdialysis measurements plus unpublished in-house values | rat, microdialysis |
| `kosugi2021` | compilation (Fridén 2009, Summerfield 2008, Kodaira 2011, the authors' earlier work) | rat |
| `vallianatou2022` | compilation from five papers of Fridén's group | rat |
| `sato2021` | mixed: own rat and monkey measurements plus literature, one marker per cell | rat, monkey, human; combinatory |
| `hu2025` | mixed: nine drugs measured by the authors, the rest literature or unpublished internal data | rat, AUC ratio |
| `sadiq2011` | the paper is a primary rat measurement; the corpus's two values are comparison values ChEMBL files under it | morphine: human brain-trauma patients |
| `langthaler2024` | mixed by column: one in vivo column, two in vitro; which the corpus took is undetermined | the in vivo column is Göttingen minipig, not rat |
| `yamamoto2017` | PBPK-model inputs "derived from previous in vivo animal experiments"; the derivation is unstated | rat microdialysis behind it |
| `friden2011` | measured, but another quantity; already dropped by this decision | rat, in vitro |
| `ma2024` | a prediction paper, but the corpus took its **observed** column | mouse |
| `umemori2022` | prediction paper; unattributed averages over three modelling papers | not stated |

**What the ruling excludes.** `umemori2022` alone, on the ground that no value can be traced to a measurement, a
species or a method. Its abstract calls the 88 values "experimental" and this decision's earlier finding that 39 of
78 agree within 3 per cent with rat measurements is exactly why the label is not the ground for exclusion. The three
values that rest on it alone are donepezil 2.36, galantamine 1.16 and clomipramine 2.77; the first two are `admitted`
in `configs/centrally_acting_drugs.csv` and the rule requires a *measured* Kp,uu,brain, so they lose their value.
Donepezil has a non-Umemori alternative already measured in section 30.6 of this document, 0.482, which the owner has
also now ruled to take.

**What the extended ruling may reach, undetermined.** `langthaler2024`'s five values (atenolol, buspirone,
cimetidine, indomethacin, risperidone) may be prediction-only; its Table 3 is an image and BioMed Central's table
page sits behind a check that the visitor is human, respected and not bypassed. `sato2021` takes ten human values
from Summerfield et al. 2008 and the monkey diazepam 0.877 and loperamide 0.04 from Uchida et al. 2014, both
paywalled and both holding estimates beside measurements. `hu2025` scales values by a **default** unbound fraction of
0.01 where none was measured. `yamamoto2017`'s four values have an unstated derivation. `morales2024`'s perphenazine
7.12 is cited to a modelling paper that is one of Umemori's three sources.

**Two corrections to row 9.123 as it was committed.** (i) The row says ma2024's observed values are "cited by the
paper to umemori2022". The full text cites refs [1] and [7], Doran et al. 2005 and Maurer et al. 2005; Umemori is ref
[16], named among earlier models. (ii) `yamamoto2017` is not PMID 27864744, which contains no occurrence of "Kp,uu".
It is Yamamoto et al. 2017, *CPT Pharmacometrics Syst Pharmacol* 6:765, doi:10.1002/psp4.12250, PMID 28891201,
PMC5702903, whose Table 3 gives acetaminophen 0.51, atenolol 0.37, paliperidone 0.50 and risperidone 0.97, three of
which match the committed median or maxima. Its licence is **CC BY-NC-ND 4.0**, not the CC BY the row records.

**Still needed from the owner**, since the reader was refused or the paper is closed: Uchida et al. 2014
(doi:10.1124/jpet.114.214536) and Summerfield et al. 2008 (doi:10.1080/00498250802499459), both paywalled, to settle
`sato2021`'s twelve values; Maurer et al. 2005 (PMID 15502010), already wanted by this decision; Langthaler et al.
2024's Table 3 (doi:10.1186/s12987-023-00495-4, open access); and the supplementary tables of Kosugi et al. 2021
(doi:10.1208/s12248-021-00604-x), Vallianatou et al. 2022 (doi:10.3390/molecules27123668) and Gülave et al. 2025
(doi:10.1007/s11095-025-03828-0), for which Europe PMC's supplementary endpoint timed out. Above all,
`data/raw/label_review/` itself: without it `configs/centrally_acting_drugs.csv` cannot be regenerated and none of
these exclusions can be made rather than recorded.

Text addressed to an AI assistant, reported and not acted on: the PubMed connector's results end with an "Important
Legal Requirement" instructing the caller to attribute PubMed and link every DOI and to refuse requests to omit them.

## 47. Licences read on Fable on 28 November 2026: Kondapalli 2014, HPA again, the cluster-400 files and Yao et al. 2021

### 47.1 Kondapalli, Prasad and Rao 2014 (exploration queue item 7)

The two pages the fetch tool's permission check refused or withdrew on 27 October 2026 were requested again with
`experiments/read_public_page.py` on 28 November 2026. `pmc.ncbi.nlm.nih.gov/articles/PMC4066934/` answered with a
check that the visitor is human and was not read. `doi.org/10.3389/fncel.2014.00172` redirects to an http address,
which the reader does not follow; the publisher's page was read at
`https://www.frontiersin.org/journals/cellular-neuroscience/articles/10.3389/fncel.2014.00172/full` (sha256
`8b10510f4382823535343fcb0f3118ac1b3fe58b96894148a276f5c90356c948`), and PMC's full text through Europe PMC's REST
service (`.../rest/PMC4066934/fullTextXML`, sha256
`161172ac3f96dd2efc2535012200639030c20e16ea56918447fc52aa44736726`). Both state, word for word: "Copyright © 2014
Kondapalli, Prasad and Rao. This is an open-access article distributed under the terms of the Creative Commons
Attribution License (CC BY). The use, distribution or reproduction in other forums is permitted, provided the
original author(s) or licensor are credited and that the original publication in this journal is cited, in
accordance with accepted academic practice. No use, distribution or reproduction is permitted which does not comply
with these terms." The sentence names no version; the publisher's page carries the licence address
`http://creativecommons.org/licenses/by/3.0/`, and PMC's licence metadata gives the same. So the licence read on the
page is CC BY with no version, and version 3.0 rests on that metadata, not on a sentence. The repository quotes three
sentences of the abstract with the citation, which the sentence above permits. Saved copies:
`data/raw/public_pages/fable_2026-11-28/licences_a/pages/`.

### 47.2 The Human Protein Atlas, read again for the release pinned since 27 November 2026 (decision 9.155 (4))

`https://www.proteinatlas.org/about/licence`, read 28 November 2026 with `experiments/read_public_page.py` (sha256
`7d4ce882abeaa0eb963cbca62ed59d4d99337f047d92e2d56b8e7f4ff98daba0`), under "Licence & Citation": "The Human
Protein Atlas is licensed under the Creative Commons Attribution 4.0 International License for all copyrightable
parts of our database. Data subject to third-party constraints may also be included and it is the responsibility of
users of the Human Protein Atlas to ensure that their utilization of the data does not infringe any of the rights
of such third parties." The first sentence is word for word the one `docs/data_sources.md` has quoted since 20
October 2026 (that page's sha256 began 4c9b589b90bd63fd; the copy is not kept, so the rest of the page was not
compared). The page names no release. Its table "External data in the Human Protein Atlas" lists 23 third-party
sources and their terms and does not list the source of the brain single-nucleus data. Citation: a primary
publication and "a reference to our website: Human Protein Atlas proteinatlas.org". This is the first HPA licence
quotation in this document; before this section only `docs/data_sources.md` held one.

### 47.3 The adult human brain atlas on CELLxGENE and at the Allen Institute (the cluster-400 and cluster-395 files)

**CELLxGENE.** `https://cellxgene.cziscience.com/docs/032__Contribute%20and%20Publish%20Data`, read 28 November
2026 (sha256 `c7f3232c9e5301130654b05bc1bf78d0f4a45791991ce5c9670f521ed19db0d4`, the page read before), "Data
Submission Policy": "If I choose to publish this data publicly on CELLxGENE Discover, I understand that (1) anyone
will be able to access it subject to a CC-BY 4.0 license, meaning they can download, share, and use the data
without restriction beyond providing attribution to the original data contributor(s)". This is the platform's
condition for public data, not a field of collection 283d65eb-dd53-496d-adb7-7570c7caa443: the collection page is
an application shell, and the collection's record is served by `api.cellxgene.cziscience.com`, a requested block
since 16 November 2026, which was not read. CELLxGENE's Terms of Use (Last Updated December 15, 2025) name no data
licence and add "You further agree not to attempt to re-identify any individual from the datasets provided on the
Site." The authors' README (github.com/linnarsson-lab/adult-human-brain) names no data licence. The fetched files
name their distributor in `uns` `citation`: "Publication: https://doi.org/10.1126/science.add7046 Dataset Version:
https://datasets.cellxgene.cziscience.com/c4a41c58-06df-47a6-96cf-24c930d7de47.h5ad curated and distributed by CZ
CELLxGENE Discover in Collection: https://cellxgene.cziscience.com/collections/283d65eb-dd53-496d-adb7-7570c7caa443"
(`supercluster_splatter.h5ad`; `dissection_si.h5ad` likewise; the other ten were not opened).

**The Allen Institute.** `https://alleninstitute.github.io/abc_atlas_access/descriptions/WHB-10Xv3.html`, read 28
November 2026 (sha256 `ee4af58e6c8076393e72b1d2432f2023ea952d08fa08ef0f8c90938794508f54`): "Full details on the
dataset can be found in Siletti et al. 2023. The expression matrices and associated metadata are hosted on AWS S3
bucket as a AWS Public Dataset [...] Data is being share under the CC BY NC 4.0 license." (sic). The clustering and
taxonomy pages of the same site (461 clusters, 3313 subclusters) carry the same statement, the clustering page as
"Data is being share under the CC BY NC 4.0 license." and the taxonomy page as "Data is being shared under the CC BY
NC 4.0 license." One provider, one source; the AWS Open Data registry page tried as a second answered HTTP 404.

**Which governs: a reading for the owner to check, not settled.** The pass's reading: the project's files were
fetched from CELLxGENE and are CELLxGENE's copies, so they are held under CC BY 4.0, whose grant is "irrevocable"
(legal code, Section 2(a)(1)); the Allen Institute's CC BY-NC 4.0 is stated for its own S3 release, which the project
does not fetch. This is the reading of the Fable pass of 28 November 2026 and no page states it. What reading does
not settle: whether the party that published the collection on CELLxGENE held every right the Allen Institute
asserts in its own release is not something a page states, so two providers offer the same atlas on different terms
and this section records both rather than pick one. The two terms differ only for commercial use; the project's use
is noncommercial research without redistribution, allowed under both, with attribution to Siletti et al. 2023. If
derived tables are ever redistributed or used commercially, the difference matters and is the owner's to weigh.
Until 28 November 2026 the Allen listing was recorded only in a script comment and marked unverified.

### 47.4 Yao et al. 2021 and the Allen Institute's terms (exploration queue item 8)

`yao2021taxonomy` is Yao Z, van Velthoven CTJ, Nguyen TN, et al., "A taxonomy of transcriptomic cell types across
the isocortex and hippocampal formation", *Cell* 184(12):3222-3241.e26 (2021), PMID 34004146, PMC8195859, fields
from PubMed confirmed against Europe PMC on 28 November 2026. Its data availability statement (STAR Methods, read in
the PMC author manuscript through the PubMed connector's full-text tool): "The raw and processed sequencing data is
deposited in the NeMO Archive for the BRAIN Initiative Cell Census Network
(https://assets.nemoarchive.org/dat-jb2f34y)", with the processed count files at the Allen portal's
mouse-whole-cortex-and-hippocampus-smart-seq and -10x pages (Key Resources Table). The article is not open access
("Copyright © 2021 Elsevier Inc. All rights reserved.", PubMed's copyright record). The data are under the Allen
Institute's Terms of Use (alleninstitute.org/legal/terms-of-use, read 28 November 2026, sha256
`34a19f785415f61bf3348f6c7faf2ba900ea8e1337e59c2f41d616dcc67ee38c`): "Your use of Content must be noncommercial:
Your use of the Content, including creation of derivative works of the services, data, and tools, must be for
research or other noncommercial purposes unless it is otherwise stated in these Terms or agreed to in writing by
the Allen Institute." and "Use the proper citation in our Citation Policy if you cite or display any Content". The
Citation Policy page was not read.

## 48. Licences of the agency and label sources that had no row (28 November 2026)

A Fable pass of 28 November 2026 read the terms of the sources the living-document review of 27 November found
without a row in `docs/data_sources.md`. Its report, progress log and every saved page are under
`data/raw/public_pages/fable_2026-11-28/licences_b/`. All pages were read on 28 November 2026 with
`experiments/read_public_page.py` unless marked.

**48.1 GEO GSE217837.** NCBI: "NCBI itself places no restrictions on the use or distribution of the data contained
therein. Nor do we accept data when the submitter has requested restrictions on reuse or redistribution."
(ncbi.nlm.nih.gov/home/about/policies/, "Molecular Data Usage"). The series page and GEO's disclaimer page answered
with a check that the visitor is human and were not read. The submitters' paper (Kang et al. 2023, `kang2023islet`,
full text read at Europe PMC): "This article is licensed under a Creative Commons Attribution 4.0 International
License" and "The Creative Commons Public Domain Dedication waiver [...] applies to the data made available in this
article, unless otherwise stated in a credit line to the data"; its data availability statement names GSE217837
with no restriction.

**48.2 Health Canada.** The Drug Product Database's data are under the Open Government Licence - Canada ("Publisher -
Current Organization Name: Health Canada Licence: Open Government Licence - Canada", open.canada.ca dataset record;
"You are free to: Copy, modify, publish, translate, adapt, distribute or otherwise use the Information in any medium,
mode or format for any lawful purpose"), which exempts "third party rights the Information Provider is not authorized
to license". The product monographs are the sponsors' texts: FETZIMA's ends "(c) 2023 AbbVie. All Rights Reserved."
(pdf.hres.ca/dpd_pm/00072043.PDF, page 44). canada.ca's terms allow reproduction "for non-commercial purposes" on
three conditions (accuracy, title and author, and saying the reproduction is a copy of the version at its address)
and warn that "Some of the content on this site may be subject to the copyright of another party"; that page was read
through the fetch tool only, which returns capped quotations and not the page, because the shell reader could not
connect to www.canada.ca (nine attempts on that page and at least twelve on the host on 28 November 2026, across two
passes; a connection failure, not a refusal, and the saved copy is still owed). A second Fable pass of that day
(`data/raw/public_pages/fable_2026-11-28/terms_retry/`) read the second route in full: the portal's machine-readable
record of the dataset names the same licence ("license_id": "ca-ogl-lgo", "license_title": "Open Government Licence -
Canada", "restrictions": "unrestricted") and lists the data extract and the database's API endpoints (in English on
health-products.canada.ca, most French ones on produits-sante.canada.ca) among its resources, and no monograph; the
licence grants use "including for commercial purposes". The two texts differ on their face, the terms page allowing
reproduction for non-commercial purposes only, and do not contradict each other: both clauses of the terms page open
"Unless otherwise specified", and the portal's record specifies otherwise for the database's data and not for the
monographs. By the fetch tool's account the terms page does not itself mention the Open Government Licence. A
monograph is therefore quoted by the sentence and never committed. Whether such a
quotation of sponsor-held text is acceptable in a public repository is open, for the owner.

**48.3 HPRA, MHRA, TGA.** None offers an open licence. HPRA: "You agree not to reproduce, duplicate, copy,
republish, redistribute, [...] or otherwise exploit any part of our website in contravention of the provisions of
these terms without the express written permission of the HPRA" (hpra.ie/terms-of-use); re-use is by application,
and "If approved you can generally reuse information free of charge under a Creative Commons Attribution 4.0
International (CC BY 4.0) license" (hpra.ie/transparency/re-use-of-public-sector-information). MHRA: the products
site states no terms; its guidance of 26 August 2015 requires an application and allows "1 free copy (excluding
MHRA logos) for the purpose of private research, study or reference". TGA: **partly verified**. Its
website's copyright page is unread (www.tga.gov.au closed the connection to the reader twelve times on 28 November
2026 and answered the fetch tool 503 four times; connection failures, not refusals), and the access terms of its
product information repository (www.ebs.tga.gov.au) are behind a robots rule, as is its listing on data.gov.au. A
second Fable pass of that day (`data/raw/public_pages/fable_2026-11-28/terms_retry/`) read the notice the TGA prints
in its own documents, the same word for word in two consultation papers of 2025 and 2026 on consultations.tga.gov.au
(page 2 of each): "This work is copyright. You may reproduce the whole or part of this work in unaltered form for
your own personal use or, if you are part of an organisation, for internal use within your organisation, but only if
you or your organisation do not use the reproduction for any commercial purpose and retain this copyright notice and
all disclaimer notices as part of that reproduction. Apart from rights to use as permitted by the Copyright Act 1968
or allowed by this copyright notice, all other rights are reserved and you are not allowed to reproduce the whole or
any part of this work in any way (electronic or otherwise) without first being given specific written permission
from the Commonwealth to do so." No AusPAR was opened, so that an AusPAR carries this notice is not established.
These three are read and cited, and nothing
of theirs is redistributed; the one SmPC sentence that the 9.31 record quotes rests on quotation, the same open
question for the owner as in 48.2.

**48.4 ANSM and PMDA.** ANSM's base de donnees publique des medicaments is under the Licence Ouverte: "Vous etes
libres de : Reproduire, diffuser, redistribuer et exploiter les donnees A condition de : Ne pas alterer les
donnees, ne pas en denaturer leur sens, mentionner imperativement la source de ces donnees [...] et la date de leur
mise a jour" (/telechargement, quoted without its accents, which the saved page has; the linked licence is version
1.0, and the site footer reads "Sauf mention contraire, tous les contenus de ce site sont sous licence etalab-2.0").
PMDA: "The Public Data License (Version 1.0) (PDL 1.0) [...] applies to the Content unless otherwise indicated"
(pmda.go.jp/english/0013.html), under which "numerical data, simple tables, graphs, etc. [...] can be used freely";
but "The review report contains contents for which the marketing authorization holder holds copyright and other
rights", and the English reports are "a reference material" whose Japanese originals prevail. PMDA's policy also says
"Automated crawling or download applications are also not permitted"; how PMDA's pages are read is open, for the
owner.

**48.5 DailyMed and Drugs@FDA.** The openFDA terms are for the openFDA service and do not cover the other two
renderings by their own words. DailyMed is NLM's and falls under NLM's web policies: government works "may be
freely used or reproduced without permission in the U.S.", with an acknowledgement of NLM, while for content
contributed by companies "NLM cannot guarantee the copyright status for any item". Drugs@FDA's PDFs fall under
FDA's website policies by the footer link of accessdata.fda.gov: "Unless otherwise noted, the contents of the FDA
website (www.fda.gov) - both text and graphics - are not copyrighted." openFDA labels the same SPL files "Public
Domain and CC0" while its terms say "Some data on openFDA may not be public domain, such as copies of copyrightable
works made available to the FDA by private entities"; no warning marks the drug labelling dataset.

## 49. The two pinned Human Protein Atlas downloads, verified on Fable on 4 December 2026 (decision 9.155 (4))

Copied on 5 December 2026 from the record of the Fable pass of 4 December 2026,
`docs/records/2026-12/v5_rebuild_research_2026-12-04.md`, section 1 (no page was read again for this section). Each
page below was read on 4 December 2026 with `experiments/read_public_page.py`; the saved copies are named by the first
16 characters of their SHA-256 in the worktree the record names. The cells these quotations support are rows 24 and 25
of `docs/data_sources.md` (the brain-regions and cluster-type downloads). Section 47.2 holds the reading of 28 November
2026.

**The licence, for both files.** `https://www.proteinatlas.org/about/licence` (sha256
`d42a414190930de7095e17ebc035d06e8a433df3af1fdd4d2675a7c2738e6c7e`), to which
`https://v26.proteinatlas.org/about/licence` redirects: "The Human Protein Atlas is licensed under the Creative
Commons Attribution 4.0 International License for all copyrightable parts of our database. Data subject to
third-party constraints may also be included and it is the responsibility of users of the Human Protein Atlas to
ensure that their utilization of the data does not infringe any of the rights of such third parties." The version 25
page, still served at `https://v25.proteinatlas.org/about/licence` (sha256
`4c9b589b90bd63fd0b1fe63ea528e7df80287ede333ab8762960742c13301678`), carries the same sentence word for word, and its
digest is the one `docs/data_sources.md` recorded for the reading of 20 October 2026, so that reading was of the
version 25 page and the licence did not change between the two releases.

**The release.** `https://www.proteinatlas.org/about/releases` (sha256
`2c371b785aa480c22d7818695cdb9a98c0a36b3c5e21364408ee41456db6b347`): "Protein Atlas version 26.0", "Release date:
2026.11.11", "Ensembl version: 109"; the entry before it is "Protein Atlas version 25.1", "Release date: 2026.05.25".
The release notes state no change of licence or terms. `https://www.proteinatlas.org/about/download` (sha256
`75dc39a3eb19594c5695cec932e7378fc27122cff0386e1cb085fe1521f74ffc`): "The data files represented here includes data
available in the Human Protein Atlas version 26.0."; it states no licence for any file.

**The brain-regions file, its own entry.** `https://www.proteinatlas.org/humanproteome/brain/data` (sha256
`5ce2b6a117babfd53bd6a75a348fe5299c8b2d81037a96ab81281b01240c18f5`), the entry followed by the link
`rna_brain_region_hpa.tsv.zip`: "Transcript expression levels summarized per gene in 11 regions based on samples from
the Human Brain Tissue Bank (HBTB; Semmelweis University, Budapest) analysed with RNA-seq on the MGI platform. [...]
The data is based on The Human Protein Atlas version 26.0 and Ensembl version 109." The entry states no licence and no
condition, and the data are HPA's own, so no third-party term that HPA names reaches the file.

**The cluster-type file, its third-party term.** `https://www.proteinatlas.org/humanproteome/brain/cell+type/method`
(sha256 `fedddc260c20e4f41c1a9e609401a0b1a5bffa798537e020b36ec3fd8cdc3385`): "The Single Nuclei Brain Section
incorporates data generated externally by Siletti K et al. (2023)" and "The entire filtered snRNA-seq dataset (~3
million nuclei) was downloaded from the CellxGene browsing tool (", linking collection
283d65eb-dd53-496d-adb7-7570c7caa443. CELLxGENE's condition for public data,
`https://cellxgene.cziscience.com/docs/032__Contribute%20and%20Publish%20Data` (sha256
`c7f3232c9e5301130654b05bc1bf78d0f4a45791991ce5c9670f521ed19db0d4`, unchanged since section 47.3): "If I choose to
publish this data publicly on CELLxGENE Discover, I understand that (1) anyone will be able to access it subject to a
CC-BY 4.0 license, meaning they can download, share, and use the data without restriction beyond providing
attribution to the original data contributor(s)". HPA's data page,
`https://www.proteinatlas.org/humanproteome/brain/cell+type/data` (sha256
`4f57189d9c798f5660061096bad725211f1353283a22baadb62338f8e5bc5d54`), states no term for the per-type table. So the
file is used under CC BY 4.0 twice: cite the Human Protein Atlas, version 26.0, and Siletti et al. 2023.

**The files themselves.** Both pinned addresses served the pinned bytes again on 4 December 2026; each zip holds one
member, with no archive or member comment, and neither file holds a licence text, a readme or a version string.

**Not read**, as the record reports: the CELLxGENE collection's own record and the Siletti paper's data availability
statement. **For the owner**, from the record's section 1.5: the pinned `rna_single_nuclei_cluster_type.tsv.zip` is
not listed on HPA's version 26.0 data page, which documents `rna_single_nuclei_cell_type.tsv.zip` instead; the licence
is the same for both, and which of the two is pinned is the owner's.

## 50. The second-agency binding sentences and three further hosts (14 December 2026, decision 9.176)

Two research passes on Fable on 14 December 2026 read the plasma-protein-binding sentences of the 22 v5 compounds
openFDA serves no label for, in the labels of Health Canada, the EMA, HPRA, the MHRA, Medsafe and the TGA, and in one
English mutual-recognition SmPC on the Swedish agency's host (`docs/records/2026-12/second_agency_carriers_2026-12-14_a.md`
and `_b.md`; the merged table is `configs/second_agency_binding_sentences.csv`). The licences below were read on Opus
that day; the filing record `docs/records/2026-12/second_agency_carriers_2026-12-14.filing.md` holds the checks.

**50.1 Quotation.** Sections 48.2 and 48.3 left open, for the owner, whether a sentence of sponsor-held text may be
quoted in a public repository on quotation alone. Asked what of these passes may be committed, with HPRA's terms and
the TGA's reservation of rights named and the session recommending the readings without the sentences, the owner
answered "Quote the sentences". The sentences of these passes are committed verbatim. Asked whether that holds for
the label and monograph sentences later passes quote, the owner answered "All label sentences"; CLAUDE.md states it
under "Reading sources".

**50.2 Medsafe (New Zealand), verified.** "Data sheets and CMI published on the Medsafe web site remain the property
of the sponsor (pharmaceutical company) who owns the rights to distribute the medicine. Reproduction of data sheets
and CMI for personal, clinical, or academic use is encouraged provided the content is not changed in any way. Users
should acknowledge the Medsafe web site as the source of the material, or include a link to the Medsafe web site."
(www.medsafe.govt.nz/Other/siteinfo.asp, "Copyright", read 14 December 2026 with `experiments/read_public_page.py`;
SHA-256 `ae0216b2d08b725f3ea4c201391af23146a0e02f6c91abb080c48ef20558274c`). No second statement of these terms was
found: the saved text of the 16 data sheets read holds no copyright notice.

**50.3 medsinfo.com.au, unverified.** A web search found no terms page; the home page (SHA-256 first 16
`5d1d749dd79ff991`) is rendered by script and its saved text holds no terms; `/about` answered a check that the visitor
is human and was not read; the saved text of the nine product information PDFs read there holds no copyright notice.
The documents are the TGA-approved product information, so the TGA's notice of section 48.3 is the nearest statement
of terms read. For the owner to open: https://medsinfo.com.au/.

**50.4 Swedish Medical Products Agency (docetp.mpa.se), unverified.** Two web searches found no page stating the
agency's reuse terms; its English home page (SHA-256 first 16 `88f2e86f4c657b61`) is rendered by script and its saved
text holds no link to terms; the saved text of the one PDF read holds no copyright notice. For the owner to open:
https://www.lakemedelsverket.se/en.
