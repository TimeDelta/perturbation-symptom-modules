# Answers recommended to the two questions the clearing-enzyme passes left on scopolamine and rivastigmine (28 December 2026)

**Class: record.** This pass restarted the stopped pass `clearing_enzyme_answers_q1_to_q4_2026-12-28`, which answered
its questions 1 and 2 (betahistine, hydroxybutyrate) on Fable 5.2 and then fell back to Opus 5 before beginning
questions 3 and 4. This pass was asked to answer those two: question 3 (scopolamine, QH1 of
`clearing_enzyme_coverage_resume_2026-12-23_sweep_h.md` section 1) and question 4 (rivastigmine-UGT2B7, the candidate
of `_sweep_f.md` section 1). **It recommends; it rules nothing.** Each ruling is the owner's. No row is written, no
config is touched. The working log is `clearing_enzyme_answers_q3_q4_2026-12-28.progress.md`.

**Question 3 was read and settled on Fable 5.2 (`claude-fable-5-2`, as the system prompt stated); it is section 1
below.** The model then fell back to Opus 4.8 before question 4 was appraised, so **question 4 is owed, not answered**
(section 2), as CLAUDE.md, "Models" requires. The saved copies behind the quotations are in
`data/raw/public_pages/fable_2026-12-23_p5resume/` (the predecessor passes') and
`data/raw/public_pages/fable_2026-12-28_answers/` (this pass's three Fable reads), with address, time and SHA-256 in
the log. "Section 5" and "O11" are of `clearing_enzyme_coverage_2026-12-08.md`: section 5 writes a label's "CYP3A" or
"CYP3A4/5" as `CYP3A4` with the wording kept in the note and marked as the pass's reading, and an enzyme family named
without a member gives no edge until a member is sourced.

## 1. Scopolamine

**Recommended answer: no edge and no gene.** The `clears` row for scopolamine stays `unknown`, with
"(CYP3A named by one review, unverified; glucuronide conjugation, no member named)" in parentheses as section 5
records a family without a member. No `CYP3A4` row and no UGT row.

**The text it turns on.**

- The US label (scopolamine transdermal system, Mylan set id `163accb7-45e6-4d97-844d-72b606677008`, and Ingenus set
  id `2a6f9aaf-a70a-481f-a82b-1dcaaadc185b`; saved `4eed79de5075cb02.txt`): "The enzymes responsible for metabolizing
  scopolamine are unknown." and "Scopolamine is metabolized and conjugated with less than 5% of the total dose
  appearing unchanged in the urine."
- The review, Renner, Oertel and Kirch 2005 (PMID 16175141, Ther Drug Monit; saved `a1a2cdfeb4831332.txt`):
  "Scopolamine has been shown to undergo an oxidative demethylation during incubation with CYP3A (cytochrome P-450
  subfamily)." immediately after "However, scopolamine metabolism in man has not been verified stringently." The same
  review: "the glucuronide conjugation of scopolamine could be the relevant pathway in healthy volunteers".
- The grapefruit-juice study of the same group, Ebert, Oertel and Kirch 2000 (PMID 11097144; saved
  `2138c598d45f8919.txt`): "pretreatment with grapefruit juice led to a 30% increase in systemic bioavailability of
  scopolamine (p = 0.005)" and, in its conclusion, "elimination was not significantly affected." Its record carries no
  enzyme word at all (the strings CYP, cytochrome, P450, P-450, 3A do not occur in it); the CYP3A reading of the
  grapefruit effect is the review's, not this study's.

**Why no edge.** Three things weigh against a candidate here, and together they outweigh the single review sentence.

1. The one source that names an enzyme names it at subfamily level only ("CYP3A (cytochrome P-450 subfamily)"), and in
   the same breath says the metabolism "has not been verified stringently". No source read names a member gene
   (CYP3A4, CYP3A5) or any UGT member for the glucuronidation it calls "the relevant pathway".
2. The review's "incubation with CYP3A" is not backed in its own reference list by a modern phenotyping. The list
   (Europe PMC, saved `2813257bcfb9b7a3.txt`, 81 references) holds only two in-vitro cytochrome P-450 papers:
   PMID 7185909 (Peeples and Dalvi 1982), a rat-liver-microsome study whose abstract says "In vitro incubation of
   colchicine, nicotine or scopolamine with microsomal suspensions and NADPH resulted in demethylation of these
   alkaloids" and names no enzyme form; and PMID 2600595 (Ristau et al. 1989), a reconstituted-system kinetics paper
   that names neither this medication nor a form (both read, saved `04859cc2d4c1cf08.txt`). Which reference stands at
   the sentence cannot be seen without the review's full text, which is subscription; but nothing in the list is a
   modern CYP3A-specific incubation. So "CYP3A" reads as the review's own synthesis of a P-450 demethylation plus a
   grapefruit-juice effect, not a reported assignment.
3. The US label does not merely stay silent, as many do; it states that the enzymes are unknown. Under the
   uniform-method rule the label is the first source for every medication, and here it is a direct denial of a named
   enzyme.

**The strongest case for an edge (against the recommendation).** The review is a reputable source that does name a
subfamily, and the grapefruit-juice study gives a human interaction (+30% bioavailability, absorption not elimination)
consistent with inhibition of intestinal CYP3A; the two are by the same group and point the same way. Section 5's
convention already turns a label's "CYP3A" into `CYP3A4`, so one could argue the review's "CYP3A" should be treated the
same, as `CYP3A4` on a `contributing` or candidate row carrying the "unverified" note.

**Why the recommendation still holds against that.** The convention in section 5 was made for a label's statement under
the uniform-method rule; it was not made to lift a single review's subfamily mention over a label that says the enzyme
is unknown, and extending it would also collide with the no-gene-by-analogy rule (decision 9.97), since "CYP3A4" would
be the member the family's usual case suggests, not a member any source names for this medication. The grapefruit
effect is an interaction size, not a measured fraction metabolised, and "elimination was not significantly affected"
cuts against reading it as a clearance route at all.

**What would settle it.** A reaction-phenotyping of scopolamine's oxidative demethylation against recombinant human
CYP3A4/CYP3A5 (or human liver microsomes with CYP3A-selective inhibition), and a beta-glucuronidase/UGT phenotyping of
its glucuronide, naming the member enzymes. The searches made (the group's own, saved `560867d41168bf99.txt`, 8 hits;
and a wider one this pass made, saved `2a8c601149c4ae84.txt`, 128 hits, first 25 read) found none.

**Left to the owner.** (a) No edge, the row staying `unknown` with the family and route in parentheses, which this pass
recommends. (b) A candidate/`contributing` CYP3A edge carrying the "unverified; one review" note. If the owner takes
(b), the symbol turns on a rule the repository has not settled: whether section 5's label convention "CYP3A" ->
`CYP3A4` reaches a review's mention, and how that sits with the no-gene-by-analogy rule ruled the same day. That choice,
and whether the glucuronide route earns a parenthetical UGT note, are the owner's.

## 2. Rivastigmine and UGT2B7 — owed, not answered

**The model fell back from Fable 5.2 to Opus 4.8 before this question's sources were appraised**, so it is not answered
here; CLAUDE.md, "Models" stops a research step at the fallback rather than finishing it on the fallback model. This
pass states no view on it. The question has two parts (the edge, and the general point about genotype-concentration
associations that the brief says reaches other rows), and both are left for a restarted pass on Fable.

A restarted pass has the material in `clearing_enzyme_coverage_resume_2026-12-23_sweep_f.md` section 1, which records
that UGT2B7 is named for this medication by PMID 32520597 (Cacabelos 2020, a review, in parenthesis) and by
PMID 23206182 (Sonali et al. 2013, a genotype-concentration association study under combination therapy), with nothing
measuring the reaction, against the US label and the EMA document giving hydrolysis by cholinesterases; the `_sweep_f`
pass leaned to no edge, on the ground that the association is about plasma levels and response rather than a measured
contribution to clearance, and that what blocks the edge is not the no-analogy rule (UGT2B7 is named for this
medication itself) but that nothing phenotypes the reaction. The saved copies are `d1b0ef9d2482fdbf.txt` (the UGT2B7
search, 3 hits) and `e5f3ca5ca82ac7d1.txt` (the wider metabolism search, 85 hits) of
`data/raw/public_pages/fable_2026-12-23_p5resume/`.

## Model record

| Steps | Model | Work |
|---|---|---|
| model check, predecessor records, O11/section 5, and all of Q3 | Fable 5.2 (`claude-fable-5-2`), as the system prompt stated | The scopolamine answer above, with the four quotations checked in the saved copies and the four new Europe PMC reads (one search, one reference list, two records; one Crossref address not read, transient 429) paced one a second |
| opening the Q4 saved copies, before any Q4 appraisal | fell back to Opus 4.8 (`claude-opus-4-8`) | Nothing appraised. The pass stopped, logged the fallback, and transcribed the Fable-formed Q3 content into section 1 above; question 4 is owed |
