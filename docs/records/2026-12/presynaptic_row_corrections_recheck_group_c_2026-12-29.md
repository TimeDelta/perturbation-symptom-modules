# Judgement recheck of Group C (rows 8 to 11) of the presynaptic row corrections: STOPPED, model changed

Pass of 29 December 2026, started on Fable 5.2 to recheck the judgement in
`docs/records/2026-12/presynaptic_row_corrections_2026-12-21.md`, lines 282 to 412 ("Group C. Rows 8 to 11") and
lines 548 to 569 ("Group C's second sources, found 24 December 2026"), neither of which is certified as written on
Fable.

**This report carries no verdict.** The model changed from Fable 5.2 to Opus 5 after the sources were read and
before the comparison with the record's section was written, and the pass's brief says to append what is held to the
progress log, stop, and not finish on the other model. So what follows is the reading the Fable part of the pass
established, which a restarted Fable pass can take as read, and an explicit list of what is still owed. The progress
log is `presynaptic_row_corrections_recheck_group_c_2026-12-29.progress.md`, step 4 of which records the stop.

## What was read, and where it is saved

The cited paper, PMID 22396410 (Exley, McIntosh, Marks, Maskos, Cragg 2012, J Neurosci 32(7):2352-6, doi
10.1523/JNEUROSCI.4985-11.2012, PMC3742968). According to PubMed; [DOI](https://doi.org/10.1523/JNEUROSCI.4985-11.2012).

- The PubMed connector's full-text tool returned an empty full text for PMC3742968, as it did for the passes of 21
  and 23 December. A failed route, not a finding, so a second route was taken, as the rules require.
- `PYTHONPATH=. python experiments/read_public_page.py https://pmc.ncbi.nlm.nih.gov/articles/PMC3742968/` read the
  whole article (status 200, 29 December 2026 15:34:56Z). Saved as
  `data/raw/public_pages/fable_2026-12-29_presynaptic_judgement_recheck/group_c_exley2012_PMC3742968.html`, SHA-256
  `797fe336d14be4667ff6649743383fed0ada344ab21458c6a15095dc825f66c4`; text extracted beside it as
  `group_c_exley2012_PMC3742968.txt`, SHA-256
  `c7ac8a0046763fd33a5d3a547c480d60b1e56194986ba256e62f101c97a8dddf`.
- The paper's four figure images, from the addresses the saved page gives on `cdn.ncbi.nlm.nih.gov` (robots file read
  by the script; allowed), saved in the same folder as `group_c_exley2012_figure1.jpg` to `figure4.jpg` with the
  SHA-256 of each in step 2 of the progress log. Figures 1 and 2 are nucleus accumbens core; Figures 3 and 4 are
  dorsal caudate-putamen.

Every quotation below is copied from `group_c_exley2012_PMC3742968.txt`, the saved text of that page. The session's
own word-for-word check can be run against that file.

## The reading the Fable part of this pass established

**The sentences that give a direction of release.** The paper states a direction in nucleus accumbens core only, in
two places, both quoted here from the saved text:

- "In NAc core in wild-type mice as shown previously, α-CtxMII (30 nm) reduced [DA]o evoked by low frequencies (≤10
  Hz) but promoted frequency sensitivity, which increased [DA]o evoked by high frequency (100 Hz) (Exley et al.,
  2008, 2011)."
- "nicotine in wild types reduced 1p release, which promoted the sensitivity of [DA]o to activity (4p/100 Hz vs 1p)
  (Fig. 2)."

The caudate-putamen paragraphs speak of "frequency sensitivity", of which component is sensitive to the
alpha6-selective antagonist, and of the four-pulse to single-pulse ratio, and give no direction of release. So the
Group C section's statement at its lines 396 to 399, that no sentence gives a sign for release in dorsal
caudate-putamen for any of the four subunits, is **correct about the sentences**, and this pass checked it against
the full text, which that section could not reach.

**What the section could not see: the figures do give the caudate-putamen direction.** Read off Figure 3a (peak
[DA]o normalised to the single pulse, wild type and all four nulls) and Figure 4a: the broad-spectrum antagonist
lowers evoked dopamine at a single pulse and at 5, 10 and 25 Hz, and raises it only at 100 Hz; the desensitising
agent lowers the single-pulse transient in every genotype while leaving the four-pulse 100 Hz transient about as it
was. The pattern in caudate-putamen is the same as the one the accumbens sentence states, with the crossing near 25
to 100 Hz. So the caudate-putamen half of each row is supported by figure evidence, not left without any direction.
This is a figure reading, from images saved as above, and it is new relative to the Group C section.

**Per subunit, from the saved text.**

- CHRNA4 (row 8). Necessary in accumbens core; in dorsal caudate-putamen normally dominant as the
  alpha4(non-alpha6)beta2* receptor but replaceable, the remaining control after its deletion being entirely
  sensitive to the alpha6-selective antagonist.
- CHRNA5 (row 9). Not required in accumbens core; required in dorsal caudate-putamen for the dominant alpha4-type
  control: "normally dominant α4β2* control depends critically on the availability of α5 subunits, presumably through
  the α4α5β2 nAChRs, which are known to be present (Gotti et al., 2010)." The owner's ruling of 23 December 2026,
  "Restrict row 9 to CPu", agrees with what the paper says, and nothing read here bears against it.
- CHRNA6 (row 10). Dominant in accumbens core, and the one subunit whose own selective antagonist carries the
  direction sentence quoted above; "α6* nAChRs appear to have a minor role" in caudate-putamen, where they can
  substitute after deletion of alpha4 or alpha5.
- CHRNB3 (row 11). Required in accumbens core with alpha6; in caudate-putamen it carries the minor alpha6-dependent
  component, "α6 function requires β3".

**The mechanism cell.** The body of the paper, from the abstract to the end of the discussion, contains none of the
words "ionotropic", "channel", "ligand-gated", "depolar", "permea" or "influx"; "cation" occurs only inside
"application", "locations" and "modifications"; the only mention of calcium is that release "was Ca2+ dependent and
TTX sensitive (data not shown)", which is about release and not about the receptor. So the mechanism cell
"ionotropic cation" rests on nothing in this source, which is what the Group C section says.

**The species cell** is `rodent`: mouse striatal slices, fast-scan cyclic voltammetry.

**Row 7 (CHRNB2), outside this pass's scope, noted only.** The paper takes beta2 as its frame ("β2* nAChRs"), tests
no beta2 deletion, and uses the broad-spectrum antagonist as "the broad-spectrum β2-antagonist". Nothing is proposed
for it.

## What this pass owes and did not do

- The verdict for each of rows 8, 9, 10 and 11, and for "What holds for all four rows": the facts above were
  established, the judgement was not made.
- The three second sources (Salminen et al. 2004, Champtiaux et al. 2003, Cui et al. 2003) were **not read**: one
  PubMed search for the first returned no records because the query was too narrow, and no further search was run
  before the model change. So nothing here bears on whether each supports what it is cited for, whether each is
  independent of the Oxford group, or whether any changes a sign or a restriction.
- Which of row 9's two candidate quotations the row should carry.

A restarted Fable pass should read the progress log, this report and the saved copies named above first, and need not
fetch the paper or its figures again.

No existing file was edited, no CSV row was touched, nothing was committed, nothing was measured on any graph and no
licence was verified.

## Addition of 29 December 2026: the restarted pass also stopped, and this report still carries no verdict

A second pass, started on Fable 5.2 to continue from step 4 of the progress log, re-read the saved full text and the
four figures and completed the checks the verdicts turn on (step 6 of the log: where in the saved text each sentence
the Group C section quotes sits, which sentences bearing on the caudate-putamen judgements that section does not use,
the paper's own attribution of each antagonist, the four figure legends, and the four figure images). The model then
changed from Fable 5.2 to Opus 5 before any verdict had been written, so that pass stopped under the same rule as the
first, and **no verdict is recorded here**: the judgements had been formed on Fable but writing them down on the
fallback model would record a research judgement on it.

One point of provenance was settled: row 9's second candidate quotation, the abstract's closing sentence, is in the
saved full text, so it is now established on Fable and no longer rests only on the reading of the PubMed record made
on Opus during the check of 23 December.

The three second sources (Salminen et al. 2004, Champtiaux et al. 2003, Cui et al. 2003) remain unread: no search for
them was run in the second pass.

# Verdicts of the third Fable pass, 29 December 2026

Appended by a third pass on Fable 5.2, continuing from step 8 of the progress log. Nothing above this heading is
changed. Every verdict below rests on the saved full text and the four saved figure images named above, and on the
checks logged in steps 1, 2 and 6 of the progress log.

## 1. "What holds for all four rows" (record, lines 382 to 399): stands with this correction

**The quote.** Stands. The shared quote is the abstract's alpha5 sentence; it names no other gene, so it has to be
replaced on rows 8, 10 and 11, and on row 9 it supports only a caudate-putamen-restricted row. Nothing read here
bears against that.

**The mechanism cell.** Stands. "ionotropic cation" rests on no sentence of this source: the word searches of step 1
found no statement about ion permeation, a channel or depolarisation anywhere from the abstract to the end of the
discussion. Empty it or carry it from a second source.

**The species cell.** Stands. Mouse striatal slices read by fast-scan cyclic voltammetry.

**"What is thin" (lines 396 to 399): stands with this correction.** The section's claim is correct about the
paper's *sentences*: the pass re-read the saved full text, which that section could not reach, and found no sentence
giving a direction of release in dorsal caudate-putamen for any of the four subunits. The correction is that the
section's further implication, that the caudate-putamen half of each row therefore rests only on a necessity
statement and that no direction is shown there, does not stand. Figures 3a and 4a give the direction:

- Figure 3a plots mean peak [DA]o, normalised to the single pulse, against frequency, in control, with the
  alpha6-selective antagonist, and with that plus the broad-spectrum antagonist, in wild type and in each of the
  four nulls. The legend states that the symbols mark treatment effects *within* genotypes against control by
  two-way ANOVA with Bonferroni post hoc t tests. So the direction at each frequency is a marked statistical result
  of the paper, not an impression of a curve.
- In every genotype the broad-spectrum antagonist lowers evoked dopamine at the single pulse and at 5, 10 and 25 Hz
  and raises it at 100 Hz. In wild type the alpha6-selective antagonist alone produces a small lowering at the low
  frequencies; in the beta3 null it produces none; in the alpha4 and alpha5 nulls it carries the whole effect and
  the broad-spectrum antagonist adds nothing to it.
- Figure 4a and 4b: the desensitising agent lowers the single-pulse transient in all five genotypes, the ratio of
  the four-pulse 100 Hz response to the single pulse rising from about 1.1 in control to about 3.

So the direction in dorsal caudate-putamen is the same as the one the accumbens sentence states, and it is figure
evidence rather than absent. **How far it resolves.** It resolves to the receptor class in each genotype, and, by
the paper's own attribution of the two antagonists (the alpha6-selective one addresses alpha6-containing receptors,
the broad-spectrum one the remaining non-alpha6 ones, which the paper says are alpha4-containing in striatum), to
the small alpha6/beta3-dependent component and to the large alpha4-type remainder. It does **not** resolve to
alpha5, which no antagonist in this paper addresses: alpha5's place is established by what changes between
genotypes, not by a block, so row 9's caudate-putamen direction stays inferred from the alpha4-type component of
the alpha5-null panel rather than measured for alpha5 itself.

**The two restrictions (the sign).** The section's requirement of a subregion and a stimulation frequency stands,
and this pass fixes what each should say.

- *Subregion.* Both subregions now carry the same sign, so the restriction is no longer "accumbens core only": it is
  that the evidence is region-resolved, stated in a sentence for accumbens core and shown in a figure for the dorsal
  quartile of caudate-putamen, and that each row's strength differs by region (rows 8, 10, 11 are supported by a
  dependence sentence in accumbens core; row 9 only in caudate-putamen). A row restricted to one subregion should
  say which, and say that the paper recorded from these two sites only.
- *Stimulation frequency.* The sign `1` holds for a single pulse and for trains up to 25 Hz, and reverses at 100 Hz,
  in both subregions. The section wrote the boundary as "100 Hz against 10 Hz and below"; the correction is that
  25 Hz goes with the low frequencies, not with 100 Hz, which the figures show in both regions and which the
  accumbens sentence (written for 10 Hz and below) leaves open. The paper's methods call the low end tonic and treat
  100 Hz as a probe of release probability above the phasic range they define, so the restriction is best written as
  "lowered at single-pulse and tonic-to-low-phasic rates, raised at the 100 Hz probe".
- The section's further point stands: in alpha5 nulls the antagonist acted with effects in both directions, and the
  desensitising agent lowers single-pulse release, so the direction depends on receptor state as well as on firing
  pattern.

Verdict: **stands with this correction.**

## 2. Row 9's quotation (record, lines 338 to 350): stands with this correction

Judged on Fable 5.2 (model id claude-fable-5-2), 29 December 2026, by a pass whose whole brief was this one item.
The owner's ruling "Restrict row 9 to CPu" is taken as given. Both candidates were found again, once each, in the
saved text `group_c_exley2012_PMC3742968.txt` (the abstract's closing sentence and the discussion's "We reveal"
sentence, indices 16 and 127 of step 6).

**The row should carry the abstract's closing sentence**, word for word as the saved text has it:

> Furthermore, they indicate that α5 subunits are critical to the regulation of DA transmission by α4β2* nAChRs in
> regions of striatum associated with habitual and instrumental responses (dorsal CPu) rather than pavlovian
> associations (NAc).

Why this one and not "We reveal that α5 subunits are essential to α4* nAChR function in CPu but not in NAc core, ...":

- **Gene, region and transmission together.** The table's row is acetylcholine acting on dopaminergic terminals, so
  its quotation has to tie the gene to dopamine release. The abstract sentence names α5, "dorsal CPu" and "the
  regulation of DA transmission" in one sentence. The discussion sentence names α5 and CPu, but its object is
  "α4* nAChR function": it never mentions dopamine or release, and read alone it is a statement about one subunit
  needing another, which is exactly the limit the record already notes at line 351.
- **Region stated as measured.** The recordings were in "the dorsal quartile of CPu" (step 1). The abstract sentence
  says "dorsal CPu"; the discussion sentence says "CPu" unqualified. The owner's restriction is to the region the
  paper measured, and the abstract sentence is the one that words it so.
- **Summary claim against aside.** The abstract sentence is the paper's own closing statement of what its data
  indicate for α5. The discussion sentence is also a summary line, not an aside, so this point alone does not
  separate them; it only confirms the abstract sentence is not a weaker place to quote from.
- **Neither overstates for α5, and the abstract sentence is the better scoped.** No antagonist in the paper addresses
  α5 (step 6, sentence 75), and the third pass's verdict (section 1 above) found the CPu direction resolvable to the
  receptor class and to the α4-type remainder, not to α5. The abstract sentence stays inside that: its verb is
  "indicate", and what it calls critical is regulation "by α4β2* nAChRs", i.e. the α4-type component, which is what
  the α5 null removes (Figure 3a: in the α5 null the α6-selective antagonist carries the whole effect and the
  broad-spectrum one adds nothing). It does not say that regulation of DA release in CPu is lost without α5, which
  would be false, since net regulation of frequency sensitivity survives deletion by α6* substitution (step 6,
  sentences 97 and 100 to 104). The discussion sentence's "essential" is equally within the data but, as above,
  says nothing of release.

Two things the chosen sentence does not do, to be kept beside the row and not read into it:

- It gives **no direction of release**. Row 9's `effect_on_release` of 1 rests on the figure evidence for the
  receptor class in dorsal CPu (section 1 above), carried to α5 only through the α4α5β2 composition the paper
  itself calls presumed ("presumably through the α4α5β2 nAChRs"). The record's limit at lines 351 onward stands
  unchanged by the choice of sentence.
- Its excluded side reads "(NAc)" where the paper recorded NAc core only. That imprecision is on the side the
  restriction removes, so it does not widen the row; the record should keep saying "NAc core".

Against what the record proposes (the row carries a CPu sentence in place of the shared one; the "We reveal"
sentence stands in the meantime; the choice waits on a Fable pass): the proposal that the row carry a CPu sentence
stands, and the interim sentence is replaced by the abstract's closing sentence above. Not checked here, and not
this pass's to check: the word-for-word comparison of the quotation for the CSV (an Opus step), and any licence.

**Verdict: stands with this correction.**

# Verdicts of the fifth Fable pass, 29 December 2026: rows 8, 10, 11, 9

Appended by a pass on Fable 5.2 (model id claude-fable-5-2) whose brief was these four row verdicts alone. It
fetched nothing and started no agents: the saved full text and the four figure images named above, and the checks of
steps 1, 2 and 6 of the progress log, are what every verdict rests on. Nothing above this heading is changed.
Section 1 ("What holds for all four rows") and section 2 (row 9's quotation) are taken as settled and are not
re-judged; both are carried into the verdicts below.

## 3. Row 8, CHRNA4 (record, lines 310 to 322): stands with this correction

**What the cited paper supports.** Correct for accumbens core, and understated for caudate-putamen. The accumbens
dependence sentence the section quotes is in the saved text, and so is the caudate-putamen "no single type of
subunit ... is necessary" sentence it sets against it. The correction is to the section's reading of what the
caudate-putamen half then leaves: the section takes alpha4's caudate-putamen support to be only the necessity
relation "α4 function critically requires α5". The paper says more than that for alpha4 in caudate-putamen, in two
places this pass checked in the saved text:

- The paper states that in caudate-putamen, unlike in accumbens, the alpha4(non-alpha6)beta2* receptors "strongly
  govern DA release probability", with alpha6* in a minor role. That is a statement about this gene's own receptor
  governing release in the region, not about one subunit needing another.
- The paper's attribution of its antagonists (step 6, sentence 75) makes the alpha6-resistant, broad-spectrum-
  sensitive part of a curve its own alpha4-type component. In wild-type caudate-putamen that component is the large
  one (Figure 3a: the alpha6-selective antagonist alone gives only a small change, the broad-spectrum antagonist the
  rest), and its direction is marked within genotype: lowered at the single pulse and at 5, 10 and 25 Hz, raised at
  100 Hz. In the alpha4 null that same panel shows the remaining control carried entirely by the alpha6-selective
  antagonist, which is the substitution the paper describes.

So alpha4 in caudate-putamen has both a stated dominance over release probability and a figure direction for the
component the paper itself calls alpha4-type. What it lacks there is *necessity*, which is a different claim from
the row's, since `effect_on_release` is a sign for a receptor that is present, not a claim that deleting its gene
abolishes the regulation.

**Proposed correction.** Stands. Keep the row; replace the shared alpha5 quote with the accumbens core dependence
sentence, which is the sentence that names this gene with a direction of dependence. The sign `1` carries the
subregion and frequency restrictions of section 1, in the corrected form there (lowered at single-pulse and
tonic-to-low-phasic rates including 25 Hz, raised at the 100 Hz probe).

**Limits.** Corrected. "One source" stands. "Supported for NAc core and not shown for CPu" does **not** stand: it is
supported in both regions, by a sentence in accumbens core and, in caudate-putamen, by the dominance statement plus
the figure direction of the alpha4-type component. The limit that should replace it is narrower and of a different
kind: in caudate-putamen alpha4 is dominant but **not necessary**, since after its deletion the alpha6-type receptors
substitute, so a row read as "this subunit is required for the effect" would overstate the paper for caudate-putamen,
while a row read as the sign of the receptor the subunit sits in does not. The quoted accumbens sentence is a
dependence statement, not a direction statement; the direction for both regions comes from the accumbens
sentence of section 1 and from Figures 3a and 4a, so if the row's evidence cell is to carry the direction it must
cite those, not the dependence sentence alone.

**Verdict: stands with this correction.**
