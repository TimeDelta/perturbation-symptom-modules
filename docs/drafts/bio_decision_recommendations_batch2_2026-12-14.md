# Recommendations on a second batch of biology-heavy decisions (14 December 2026)

A claude.ai session, at the owner's "can you please do a pass over another batch?". The working log is
`bio_decision_recommendations_batch2_2026-12-14.progress.md`. The first batch is
`bio_decision_recommendations_2026-12-14.md`, whose five rows the owner ruled on the same day.

**What this is.** A recommendation for each of four open rows, with the sources behind it, what it would cost and what
would change it. **Nothing is ruled, built, registered or changed by this draft**, and no decision row is edited.

**Which model.** The batch was chosen and this draft written on Opus 5.5, so the source readings here are flagged for a
Fable recheck before they are relied on (CLAUDE.md, "Models"). One paper was read in full and two as abstracts.

**Why these four.** Each has an open question that a source or the repository's own record can settle, and each is
about what the graph asserts rather than how it is trained. Three of the four turn out to rest on rulings the owner
made earlier today, which is this pass's main finding: **9.98's known-or-unknown column and 9.122's collapsed gate
between them answer most of what 9.72 and 9.88 still ask.** Left for later passes: 9.127, whose ion-transport half is
ready to rule on and whose vesicular half is a different question; 9.76, 9.92, 9.93 and 9.94, each deferred on a build
or a count this session cannot take; the crosswalk rows 9.85, 9.96 and 9.125, which are one question across three; and
9.20 and 9.110, which are model questions.

---

## 1. Decision 9.72 — the 3,795 regulations whose two CollecTRI releases disagree

**Open**: options (a) to (e). The stored sign is OmniPath's consensus between the 2023 CollecTRI release and
CollecTRI2; they state opposite signs for 3,795 of 41,638 regulation edges, 1,930 of them labels, and where they
disagree the stored sign follows CollecTRI2 for 2,445 and the 2023 release for 1,350.

**Recommendation: (a), carried by the column of 9.98 rather than by a flag of its own; then (d) for the disputed
labels nearest the study's perturbations; and (c) struck as superseded.** Three parts.

**(i) (a) is now a view on 9.98's column, not a second fact.** The owner ruled 9.98 option (b) today: a column beside
`sign` recording whether the sign is known, filled in the loader from each edge's source. Row 9.98 says in its own
words that (b) "reaches every source, including the regulation edges of 9.72", and a regulation whose two releases
state opposite signs is the clearest case of a sign that is not known. So the 3,887 edges now flagged `sign_disputed`
should be the population the new column marks unknown, and `--curated-label-exclude-disputed-signs` becomes a query on
the column. One mechanism instead of two, and no new curation.

**(ii) Not (b), and the reason is stronger than the row's sample.** The row rejects (b) because the 2023 release's
paper-decided sign was right for 2 of 5 in its recuration. A second reason sits in the row's own worked cases and is
worth recording, because it bears on the stored consensus and not only on (b). In each case the extra papers
CollecTRI2 cites are about protein-level or downstream events rather than transcription: for TP53 into RB1, five of
the eight papers read concern the phosphorylation or cleavage of the Rb protein; for TP53 into PTGS2, the induction
runs through the Ras/Raf/MAPK cascade while the direct transcriptional effect reported is repression. That is the
signature of a text-mining layer that does not separate "this factor changes that gene's transcription" from "this
factor changes that protein's state". Since the stored consensus lets the side citing more papers win in 1,988 of
2,278, and CollecTRI2 cites more in 2,126 of the 3,795, the 2,445 edges where the stored sign follows CollecTRI2 are
not a neutral half of the disagreement: they are the half most likely to carry a downstream effect reported as a
transcriptional one. **This is an argument against reading the consensus as evidence at all, which is what (a)
already does, and against any rule that lets citation count decide.**

**(iii) (c) is superseded by 9.122, ruled 8 November 2026.** Option (c) is "two gated edges of opposite sign, so the
fit can keep one, both or neither". The collapsed form the owner ruled in 9.122 is that with the defect removed: one
categorical gate per contested triple whose states are absent plus each distinct thing the sources assert, priors from
the tiered claim counts, every claim kept in the edge evidence. A disputed regulation is exactly a contested
(source, target, relation) with two asserted signs. Recommend recording (c) as answered by 9.122 rather than leaving it
a live option, so the two rows do not build the same thing twice.

**(iv) Where (d) starts.** The row has already measured it: of the 2,019 disputed labels, 1,213 have a perturbation
seed at one end and 282 at both; TP53 is the factor of 101, AR of 53, STAT3 of 28. Recommend the 282 first, then
TP53's 101, at about five abstracts a pair, each corrected sign cited in a table the transcription layer learns to
read. That is roughly 1,900 abstracts for the first two groups, so it is a programme and not a sitting.

**What it costs**: (i) and (iii) cost nothing beyond what 9.98 and 9.122 already owe. (iv) is the whole cost, and it
is large.

**What would change it**: a publication or documentation for CollecTRI2, which this row searched for and did not find;
if its sign calls turn out to be curated rather than text-mined, the reading in (ii) weakens.

---

## 2. Decision 9.88 — the four BRENDA absences, and the eight uncertain activator rows

**Open**: whether the 4 BRENDA absences that sit beside an edge lower its prior, and the sign-off on the eight
uncertain activator rows.

### 2.1 The four absences

The pairs, from `configs/brenda_metabolite_enzyme_no_inhibition.csv` read whole: adenosine on P55263 (EC 2.7.1.20),
dopamine on P09417 (EC 1.5.1.34), estradiol on Q06278 (EC 1.2.3.1) and GTP on P00367 (EC 1.4.1.3). Each absence rests
on **one** BRENDA record and one reference, and each sits beside an `inhibits` edge of one or two records.

**Recommendation: no prior-lowering rule of its own; route them through 9.122's collapsed gate.** A BRENDA record is a
per-condition assay observation, so an absence beside an inhibition for the same pair is evidence of condition
dependence, not a contradiction, and one record against one or two is far too thin to adjudicate either way. The
collapsed gate is built for precisely this: the pair becomes one categorical gate whose states are absent and
`inhibits`, each state's prior from the tiered claim counts behind it, so the absence strengthens the absent state
rather than discounting the edge by a rule. That is what the owner leaned toward on 4 November 2026 - "the defensible
middle", and "definitely don't treat it the same as IntAct" - obtained without a second mechanism. It also keeps the
asymmetry with IntAct that the owner asked for: an IntAct negative is a curated statement that two proteins do not
interact, where a BRENDA absence is one assay at one condition.

### 2.2 The eight uncertain activator rows

Read from `docs/records/2026-11/brenda_activator_note_classification_2026-11-01.md`, with that record's own notes. The
recommendation for each, and what it changes:

| Row | Compound and enzyme | Recommended class | Why | Changes an edge? |
|---|---|---|---|---|
| C6 | lipoylated H-protein, EC 1.4.4.2 | no row | the "compound" is a protein and cannot map to a metabolite node; and the built rule's form-comparison refinement already keeps a lipoylated-against-unlipoylated note off the negative table | no |
| C20 | forskolin, EC 2.7.11.26 | no row | the positive clause is about PKA, another EC, and the entry carries no accession, so nothing maps; the note supports neither direction for this entry | no |
| C29 | okadaic acid, EC 3.1.21.1 | no row | no clause asserts activation of this enzyme - the note is about chromatin accessibility - and the absence is scoped to one cell line | no |
| C30 | spermine, EC 3.1.3.48 | keep `activates`, no negative | a null at 0.02-0.2 mM beside an activation record and an inhibitor record at 2.0-20 mM on the same entry is a dose response, the ordinary polyamine profile; the built rule's dose-bounded refinement already covers it | no |
| C40 | RGS14 protein, EC 3.6.5.1 | no row | a protein, cannot map; and the note's net direction for this entry is unclear | no |
| **W18** | **2',5'-ADP, EC 3.5.4.9** | **`no_activation`** | "does not stimulate the reverse cyclohydrolase activity" is an absence about this enzyme's own reaction, and the note states no activation anywhere, which is what the conservative rule asks | **yes** |
| **W19** | **5'-ADP, EC 3.5.4.9** | **`no_activation`** | as W18 | **yes** |
| W20 | GTPase activating protein GAP, EC 3.6.5.2 | keep `activates`, no negative | a protein, cannot map; and a bare null beside eight activation records of up to 1000-fold is C30's shape | no |

**So the sign-off is one line for seven of the eight.** Five never reach the graph, because the compound is a protein
or the entry carries no accession, and two are already settled by refinements the built rule carries. Only W18 and W19
change anything.

**One caveat on W18 and W19, which is the reason to look at them rather than wave them through.** The absence concerns
the **reverse** cyclohydrolase direction. If the graph writes that reaction as reversible, a negative about one
direction should not gate the forward direction, and a `no_activation` row keyed on the pair alone cannot say which
direction it denies. Recommend checking the reaction's `reversible` flag before the rows are written, and, if it is
reversible, either keeping the rows out or carrying the direction on them.

**What it costs**: 2.1 costs nothing beyond 9.122's build. 2.2 is two rows in the negative table and one check of a
reaction flag.

**What would change it**: for 2.1, a count showing many more absences beside edges after the regeneration on the
Human-GEM v2.1.1 graph, which the row says is owed; four pairs is small enough that the gate's prior is the whole
effect, and forty would not be.

---

## 3. Decision 9.122 — whether the presynaptic edges join the curated family

**Open**, among other parts: "whether the presynaptic edges join the curated family". `graph/edge_evidence.py` gives
the curated family only to an evidence source whose string begins "curated"; the 161 presynaptic-receptor edges read
"endogenous ligand (curated presynaptic receptors)", so they fall in the family "other" and can never be edge labels,
although every row of `docs/curated_presynaptic_receptors.csv` carries a PubMed id and a quote.

**Recommendation: admit them, but after the named defects are cleared, and replace the prefix test with a table.**
Three parts.

**(i) They belong in the family.** A PubMed id and a verbatim quote per row is the substance the curated family is for,
and this morning's audit confirmed the table against the built graph: all 95 rows, 89 distinct pairs of receptor and
population, 24 at +1 and 65 at -1, each present in the v5 graph of 14 December 2026 with the row's own sign
(`docs/records/2026-12/v5_slice_physiology_audit_2026-12-14.md`, section 3.8). The exclusion is an accident of a string
test, not a judgement about the evidence.

**(ii) Clear the defects first, because admission is what makes them matter.** Joining the family makes these rows
gateable and labelable, so a wrong row stops being inert. The row's own list names three in this table: row 18
(HTR1A on serotonergic release at -1, citing a paper whose text says the compound "did not alter 5-HT or norepinephrine
release in any of the brain structures examined"), rows 28 and 89 (a sign asserted from a review whose word is
"modulate", which states none), and rows 8 to 11 (one quote carrying four mutually exclusive subregional
restrictions). This morning's audit adds three more: the ADRA1A rows whose mechanism reads "subtype not resolved in
cited study", which the no-analogy rule of 8 December 2026 excludes. Six rows of 95, and each is a row that would
become a label.

**(iii) Fix the mechanism, not the string.** Renaming the source string to begin "curated" would work and would leave
the next table one typo from the same fate. The family should come from an explicit source-to-family table that every
curated source is listed in, and a source in no row of it should fail loudly rather than fall into "other" silently.
The row's defect (1) is the same class of error one level down: `oxidant_bases` matches species names by substring, so
"nitrite" matches "peroxynitrite" and "superoxide" matches "hydrogen peroxide (from superoxide dismutation)", putting
9 artefacts among 69 oxidant edges, one of them a live SOD1-produces-superoxide edge that reverses the enzyme's
physiology. **Recommend fixing that one first and independently of the family question**: it is a wrong edge in the
built graph today, where the family question only withholds labels.

**What it costs**: a source-to-family table and its test, six row corrections, the substring fix, and a rebuild.

**What would change it**: a decision that the presynaptic table is annotation rather than curation, which its PubMed
ids and quotes argue against; or a finding that the curated family's prior is calibrated on tables of a different
quality, which would make admission a calibration question rather than a classification one.

---

## 4. Decision 9.123 — the brain exposure values

**Open**: warfarin's value, nifedipine's two arms, which species the chain takes where a compound has rat and primate
values, and corrections to `sadiq2011` and `orozco2020`.

**What the source says.** The row's finding is that the values ChEMBL files under document CHEMBL3525927 are the slice
volume times the homogenate unbound fraction, which the assay text calls a brain-to-plasma ratio. The row establishes
that by arithmetic, on 55 of the paper's 56 compounds. The method's own authors state it directly, and more strongly.
Loryan, Fridén and Hammarlund-Udenaes 2013, read in full
([DOI](https://doi.org/10.1186/2045-8118-10-6)), say that the unbound volume of distribution in brain "describes the
relationship between the total drug concentration in the brain and the unbound-drug concentration in the brain
interstitial fluid, regardless of blood-brain barrier function", and that obtaining an unbound brain-to-plasma ratio
from it needs two further inputs, an in vivo total brain-to-plasma ratio and the unbound fraction in plasma. They then
say what matters most here: "in terms of predicting C_u,brainISF_ or K_p,uu,brain_, rank ordering of compounds with
respect to V_u,brain_ is futile, since there is no causal relationship". Registered rule 14 part (c) is a threshold on
that ordering. Fridén et al. 2007 ([DOI](https://doi.org/10.1124/dmd.107.015222), abstract only) is the earlier
validation, with the slice results within threefold of microdialysis.

**Recommendation, in five parts.**

**(i) Drop every value from that ChEMBL document, and treat a rule-14 admission resting on it alone as unsourced.**
The row proposes dropping the file or the document; the sources above make it the stronger choice, because the defect
is not a mislabel but an absent term: the value contains no in vivo brain-to-plasma measurement at all, and its
ordering carries no information about the quantity the rule thresholds. The consequences the row has already measured
stand: metformin and sulfasalazine lose a rule-14 admission for want of any value, diclofenac falls below the
threshold at 0.0927, amantadine survives on morales2024, and the eighteen compounds taking a median over three to nine
values each lose their highest or near-highest value, so each median falls.

**(ii) Rat as the uniform species, by the project's own rule.** CLAUDE.md makes a quantity compared across a set
measured by one method, with a better-sourced value for a few recorded beside rather than mixed in, because mixed
methods put a false difference between nodes, which is itself a physiological error. Kp,uu,brain enters the model as a
per-compound exposure multiplier and is compared across compounds, so the same argument applies, and rat is the
species of most of the measured corpus. **The published interchangeability evidence does not license mixing.** The
2013 paper's Table 6 compares nine compounds in Sprague-Dawley rat and NMRI mouse and reports "an absence of any
significant dissimilarity", with the authors adding that "a more systematic investigation is desirable before the
possibility of interchangeable use of V_u,brain_ measurements can be supported"; and the paper reports that the
unbound fraction in rat brain homogenate can stand for other species and humans. Both claims are about the
**tissue-binding** terms. Kp,uu,brain also carries the **barrier** term, which is where species differ, so a mouse or
primate Kp,uu,brain is a different measurement: recorded beside, never averaged in, and a compound whose only value is
mouse or primate marked method-dependent rather than folded into a median.

**(iii) `sadiq2011` and `orozco2020` follow from (ii) and a baseline-arm rule.** Morphine takes the rat baseline of
0.16 to 0.26 by microdialysis at steady state ([DOI](https://doi.org/10.1124/dmd.110.036434), abstract only), with Bouw
et al. 2000 at 0.22 to 0.28 by AUC as the second source, and not the 0.515 that averages a probenecid interaction arm
into baseline. Ritonavir takes the rat 0.0018 on a 10 to 20 hour infusion
([DOI](https://doi.org/10.1016/j.ejmech.2019.111813), abstract only), with the mouse single-dose 0.019 recorded beside
and not averaged. Neither is a one-off fix: both are instances of (ii) plus "a baseline arm is not an interaction arm".

**(iv) Warfarin: drop the value.** A single mouse time point at 2 hours fails the steady-state or AUC requirement and
fails (ii), leaving warfarin with no value, which is the honest state.

**(v) Nifedipine: hold it out pending the supplementary table, and look at isradipine with it.** 8.636 is an order of
magnitude above the next highest of the same series and above 1, which implies net uptake across the barrier for a
lipophilic, highly bound dihydropyridine. The series the same paper reports spans four orders of magnitude
(lercanidipine 0.002 to nifedipine 8.636), and isradipine's 1.42 is the other value above 1. Until the table can be
read, treating both as unsourced is the conservative direction and matches what the row did with the prediction-only
values.

**What it costs**: a change to the reader, a regeneration of the committed table, and rule 14's admissions recomputed.
None can be applied in this container, since `data/raw/label_review/` is absent, so these are rulings to record and
apply at the rebuild, as the row already says of its other findings.

**What would change it**: the Kern et al. supplementary table, which would settle (v); a systematic interspecies
comparison of Kp,uu,brain itself, which this pass searched for and did not find, and which would reopen (ii).

---

## What this pass did not check

- Nothing was measured on a graph. The counts quoted from each row are that row's own, on the graph it names.
- One paper was read in full (Loryan et al. 2013) and two as abstracts; the readings were made on Opus 5.5 and are
  owed a Fable recheck before they are relied on.
- The four rows' other open parts were read but are not recommended on here: 9.88's rebuilds, 9.122's build and its
  amendment, 9.123's remaining source classifications.
- Whether the MTHFD1 cyclohydrolase reaction is written reversible in the graph, which section 2.2 flags.

## The questions, in one place

1. **9.72** - (a) carried by 9.98's column rather than a flag of its own; (c) recorded as superseded by 9.122; (d) begun
   on the 282 labels seeded at both ends, then TP53's 101.
2. **9.88** - the four absences routed through 9.122's gate rather than a prior-lowering rule; and of the eight
   uncertain activator rows, `no_activation` for W18 and W19 only, subject to the reversibility check, and no row or
   no change for the other six.
3. **9.122** - the presynaptic edges admitted to the curated family after six named rows are corrected, with the prefix
   test replaced by a source-to-family table; the oxidant substring fix done first and independently.
4. **9.123** - every value from ChEMBL document CHEMBL3525927 dropped; rat as the uniform species with other species
   recorded beside; morphine and ritonavir taking their rat baseline values; warfarin's value dropped; nifedipine and
   isradipine held out.

## Sources

Read in full: [Loryan, Fridén and Hammarlund-Udenaes 2013](https://doi.org/10.1186/2045-8118-10-6).
Read as abstracts: [Fridén et al. 2007](https://doi.org/10.1124/dmd.107.015222),
[Sadiq et al. 2011](https://doi.org/10.1124/dmd.110.036434),
[Orozco et al. 2020](https://doi.org/10.1016/j.ejmech.2019.111813).
Cited from the rows, not re-read here: [Fridén et al. 2011](https://doi.org/10.1124/dmd.110.035998),
[Türei et al. 2026](https://doi.org/10.1093/nar/gkaf1126) (Crossref dates it 2025, the online year against the printed
database issue), [Sharma et al. 2025](https://doi.org/10.1124/jpet.124.002152).
Consulted and not cited for a claim: Gustafsson et al. 2017 (PMID 28467891).

All seven DOIs were resolved on 14 December 2026; none is marked retracted. Entries for the papers not already in
`docs/references.bib` are owed, on Opus, before any of these recommendations is relied on in a registered document.
