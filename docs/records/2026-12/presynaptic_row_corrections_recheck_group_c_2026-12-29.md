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

# Verdict of the eighth Fable pass, 29 December 2026: row 11

Appended by a pass on Fable 5.2 (model id claude-fable-5-2) whose whole brief was row 11. It fetched nothing and
started no agents: the saved full text and the four saved figure images named above, and the checks logged in steps
1, 2 and 6 of the progress log, are what this verdict rests on. Nothing above this heading is changed. Section 1
("What holds for all four rows"), section 2 (row 9's quotation) and section 3 (row 8) are taken as settled and are
carried into what follows.

## 4. Row 11, CHRNB3 (record, lines 372 to 381): stands with this correction

**What the cited paper supports.** Correct for accumbens core, and understated for dorsal caudate-putamen.

- *Accumbens core.* The section is right: the shared dependence sentence names this subunit beside alpha6 and alpha4
  as one the receptors regulating release there depend strongly on, and the discussion adds that the control
  codepends on it, through a receptor the paper itself marks as presumed. The figure evidence is of the same kind as
  for rows 8 and 10: in the beta3 null of Figure 1a the control curve is steep and both antagonists add little, and
  in Figure 2b the control four-pulse-to-single-pulse ratio is already raised and the desensitising agent does not
  raise it further. So in accumbens core the subunit is necessary in its own right, not through another.
- *Caudate-putamen.* The section's "stated only through alpha6" is right about the **sentences**, and this pass
  confirmed it in the saved text: the only caudate-putamen sentence that names the subunit alone says that the
  alpha6-selective antagonist's modest effects are eliminated by its deletion, and the summary states that alpha6
  function requires it. But the beta3 null is the paper's **identifying experiment** for the alpha6-type component,
  and it is a measurement made in this subunit's own genotype, in this region: in the beta3 panel of Figure 3a the
  alpha6-selective antagonist lies on the control curve at every frequency, while the broad-spectrum antagonist still
  lowers release at the single pulse and at 5, 10 and 25 Hz and raises it at 100 Hz. That is a within-genotype result
  marked by the legend's statistics, and it is direct evidence about this subunit in caudate-putamen: deleting it
  removes the alpha6-type component there and leaves the alpha4-type remainder untouched. The same panel also
  bounds the role: net regulation in caudate-putamen survives the deletion, because the alpha4-type component
  carries it.

**Proposed correction.** Stands. Keep the row; replace the shared alpha5 quote with the accumbens core dependence
sentence, which is the sentence that names this gene; carry the subregion and frequency restrictions of section 1 in
the corrected form there (lowered at single-pulse and tonic-to-low-phasic rates, 25 Hz included, raised at the 100 Hz
probe). As for row 8, the quoted sentence states a dependence and not a direction, so a row whose evidence cell is to
carry the sign must cite the accumbens direction sentence of section 1 and Figures 3a and 4a, not the dependence
sentence alone.

**Limits.** Corrected on two of the three points.

- "One source" stands, unchanged.
- "The thinnest of the four" does **not** stand. This subunit is the one whose deletion the paper uses to identify
  the alpha6-type component, so it has a region-resolved null panel of its own in both regions (Figures 1a, 2, 3a,
  4a). It is better supported than row 9, whose subunit no antagonist in the paper addresses and whose
  caudate-putamen direction is reached only through the alpha4-type component (section 1), and it is supported in
  the same way as row 10, differing only in that no antagonist is selective for it.
- "Nothing separates accumbens core from caudate-putamen for this subunit beyond the shared dependence sentence"
  does **not** stand. The paper separates the regions for it twice over: by sentence, necessary for the dominant
  receptor in accumbens core against carrying only the modest alpha6-type component in caudate-putamen; and by
  figure, the null abolishing nearly all antagonist-sensitive control in Figure 1a (accumbens core) while in
  Figure 3a (caudate-putamen) it abolishes only the alpha6-selective antagonist's small effect and leaves the large
  broad-spectrum one intact.

**The limit that should replace them**, narrower and of a different kind: in dorsal caudate-putamen this subunit is
necessary only for the minor alpha6-type component and **not** for net regulation of release, which the alpha4-type
receptors carry after its deletion; and its caudate-putamen composition is given by the paper as presumed, not
measured here. So a row read as "this subunit is required for the effect" would overstate the paper for
caudate-putamen, while a row read as the sign of the receptor the subunit sits in does not — the same shape of limit
as row 8's, from the opposite side (dominant but not necessary there; here necessary only for the minor component).

**Verdict: stands with this correction.**

# Verdict of the ninth Fable pass, 29 December 2026: row 10

Appended by a pass on Fable 5.2 (model id claude-fable-5-2) whose whole brief was row 10. It fetched nothing and
started no agents: the saved full text and the four saved figure images named above, and the checks logged in steps
1, 2 and 6 of the progress log, are what this verdict rests on. Nothing above this heading is changed. Section 1
("What holds for all four rows"), section 2 (row 9's quotation), section 3 (row 8) and section 4 (row 11) are taken
as settled and are carried into what follows.

## 5. Row 10, CHRNA6 (record, lines 356 to 371): stands with this correction

**What the cited paper supports.** Correct for accumbens core; its caudate-putamen half needs both a correction and
an addition.

- *Accumbens core.* The section is right. The shared dependence sentence names this subunit first among the three the
  regulation there depends strongly on, and the figure evidence is of the same kind as for rows 8 and 11: in the
  alpha6 null of Figure 1a the control curve is already steep and both antagonists add little, and in Figure 2b the
  control four-pulse-to-single-pulse ratio is already raised and the desensitising agent does not raise it further.
  The section is also right that this is the one subunit of the four with a selective antagonist, so that the
  paper's one direction sentence for accumbens core is, by the paper's own attribution of that antagonist (step 6,
  sentence 75), a statement about receptors containing this subunit. That is the strongest direction evidence any of
  the four rows has.
- *The reversal is not this subunit's alone.* The section says an unrestricted sign misstates the paper "more
  directly" for this gene than for the others, because the reversal was shown with the antagonist selective for it.
  This does not stand as a difference between the rows. The same reversal appears in accumbens core with the
  broad-spectrum antagonist and with the desensitising agent, and in caudate-putamen in every genotype (Figures 1a,
  2, 3a, 4a): it is a property of the receptor class and of the release-probability mechanism the paper names, not
  of the alpha6-type component in particular. What is particular to this row is only that the one *sentence* giving
  a direction happens to be worded with this subunit's antagonist. The frequency restriction of section 1 is
  therefore needed on this row exactly as on the other three, no more.
- *Caudate-putamen.* The section's limit is right about the **sentences**: this pass searched the saved text again
  and found no sentence giving a frequency dependence or a direction of release for this subunit in the dorsal
  quartile of caudate-putamen; the sentences there say only that its receptors have a minor role, that the small
  effects of its selective antagonist are abolished by deletion of the beta3 subunit, and that after deletion of
  alpha4 the remaining control is entirely sensitive to that antagonist. But the limit does not stand as a statement
  that nothing shows a direction there. Figure 3a gives it, marked within genotype by the legend's statistics
  (step 6): in wild type the selective antagonist alone lowers release slightly at the single pulse and the low
  frequencies, and in the alpha4 and alpha5 nulls that same antagonist alone carries the whole pattern - lowered at
  the single pulse and at 5, 10 and 25 Hz, raised at 100 Hz - with the broad-spectrum antagonist adding nothing.
  So the direction of the alpha6-type component in caudate-putamen is figure evidence, in this subunit's own
  antagonist's hand, small where the alpha4-type receptors are present and large where they are not.

**Proposed correction.** Stands in its first half and is resolved in its second.

- *Keep the row.* Stands.
- *Replace the shared alpha5 quote.* Stands, with the alternative decided: the row should carry the **accumbens core
  dependence sentence**, not the antagonist sentence. The antagonist sentence names the antagonist and not the gene,
  so as a supporting quotation for a row keyed to this gene it would rest on the paper's attribution of that
  antagonist rather than on its own words, and it is scoped to wild-type accumbens core, which is narrower than the
  row. The dependence sentence names the subunit itself. This also keeps rows 8, 10 and 11 carrying the one sentence
  that names all three, as sections 3 and 4 settled for the other two.
- *The sign's restrictions.* As for rows 8 and 11, the quoted sentence states a dependence and not a direction, so
  the evidence cell that carries the sign must cite the accumbens direction sentence of section 1 and Figures 3a and
  4a, in the corrected form of section 1 (lowered at single-pulse and tonic-to-low-phasic rates, 25 Hz included,
  raised at the 100 Hz probe).

**Limits.** "One source" stands. The second limit is corrected: no *sentence* gives the frequency dependence or a
direction for this subunit in dorsal caudate-putamen, but Figure 3a gives the direction of its component there, so
the caudate-putamen half of the row is not left on a necessity statement alone. **The limit that should replace it**:
in dorsal caudate-putamen this subunit's receptors are minor in wild type, and they carry the region's whole
antagonist-sensitive control only in the alpha4 and alpha5 nulls, by substitution; their composition there is given
by the paper as presumed, and their function requires the beta3 subunit. So a row read as "this subunit carries the
regulation in caudate-putamen" would overstate the paper, while a row read as the sign of the receptor the subunit
sits in does not - the mirror of row 8's limit (dominant but not necessary) and the same shape as row 11's
(necessary only for the minor component).

**Verdict: stands with this correction.**

# Verdict of the tenth Fable pass, 29 December 2026: row 9, apart from its quotation

Appended by a pass on Fable 5.2 (model id claude-fable-5-2) whose whole brief was this one item. It fetched nothing
and started no agents: the saved full text and the four saved figure images named above, and the checks logged in
steps 1, 2 and 6 of the progress log, are what this verdict rests on. Nothing above this heading is changed. Section
1 ("What holds for all four rows"), section 2 (row 9's quotation), section 3 (row 8), section 4 (row 11) and section
5 (row 10) are taken as settled and are carried into what follows. The owner's ruling of 23 December 2026, "Restrict
row 9 to CPu", and the quotation settled in section 2, are given and are not reopened here.

## 6. Row 9, CHRNA5 (record, lines 325 to 355), apart from its quotation: stands with this correction

**What the cited paper supports.** Correct as far as it goes, and incomplete on the caudate-putamen side. The
section's two halves were both re-checked in the saved text.

- *Accumbens core.* Right, and this is the one row of the four whose region restriction the paper itself demands.
  The dependence sentence sets this subunit apart from the other three ("but less so on α5 subunits"), the summary
  line sets caudate-putamen against accumbens core for it explicitly, and the figures agree: in Figure 1a the α5
  null behaves like wild type under both antagonists, and in Figure 2b its control four-pulse-to-single-pulse ratio
  is the wild-type one and is raised by the desensitising agent, where in the α6, β3 and α4 nulls it is already
  raised and is not raised further. So in accumbens core this subunit is the one whose deletion changes nothing of
  the regulation, which is why the unrestricted row could not stand. The section is right that the row cannot stay a
  general striatal `1`.
- *Caudate-putamen.* The section states the support as the necessity relation alone ("α4 function critically
  requires α5"). The paper says one thing more that belongs in this account: the receptor that requires this subunit
  is the one it says dominantly governs DA release probability in the region, and it names its composition as the
  α4α5β2 receptor. So the subunit's claim to a row is not only that another subunit's function needs it; it is that
  the paper places it in the receptor that carries the region's dominant control of release. That is what makes a
  row for this gene, restricted to caudate-putamen, defensible at all.

**The correction as the ruling leaves it.** Stands. The row stays, restricted to the dorsal quartile of
caudate-putamen; the table has no subregion column, so until it has one the restriction lives in this record and in
row 9.122, as Group B's does, and adding a column is an engineering change and not what the ruling asked for. One
part of the section's text is overtaken rather than wrong: its paragraph on the quotation names the discussion's
"We reveal" sentence as standing in the meantime, and section 2 of this report has since settled the row on the
abstract's closing sentence. The record's row-9 section should be read with that, not against it.

**The limits.** This is the one row of the four whose limit survives the figure evidence, and it survives because of
what section 1 found about how far that evidence resolves. It needs two additions and one deletion to be exact.

- *"One source"* stands, unchanged.
- *The core of the limit stands.* Even restricted to caudate-putamen, no sentence and **no figure** gives a
  direction of release for this subunit. The figure direction of section 1 resolves to the receptor class in each
  genotype and, through the paper's own attribution of its two antagonists, to the small α6β3-dependent component
  and the large α4-type remainder. No antagonist in the paper addresses this subunit, so nothing in Figure 3a or 4a
  is a measurement of its component. Its place is established by what changes **between genotypes**, not by a block
  within one. The section's wording, "no quoted sentence gives a direction of release", is therefore true but
  understates its own case: the correct limit is that no sentence and no figure gives one, which is what separates
  this row from rows 8, 10 and 11, each of which has a within-genotype figure direction for its own component.
- *First addition: the composition is presumed.* The sign the row carries reaches this subunit only through the
  α4α5β2 composition, which the paper gives as presumed ("presumably through the α4α5β2 nAChRs"), citing another
  group's work for the receptor's presence, and whose completeness the paper's own discussion calls unexpected
  against coimmunoprecipitation evidence that a substantial part of the non-α6 receptors lack this subunit. So the
  row's inference is: the α4-type component has a direction (figure, section 1); that component is said to be the
  α4α5β2 receptor; therefore the row's gene sits in a receptor with that direction. The middle step is the paper's
  presumption, not its measurement.
- *Second addition: deletion leaves net regulation in the region intact.* In the α5 null panel of Figure 3a the
  α6-selective antagonist alone carries the whole marked within-genotype pattern - lowered at the single pulse and
  at 5, 10 and 25 Hz, raised at 100 Hz - and the broad-spectrum antagonist adds nothing to it, which is the
  substitution the paper describes; and in Figure 4 the desensitising agent lowers the single-pulse transient in the
  α5 null as in every other genotype, the four-pulse-to-single-pulse ratio rising from about 1.1 to about 3 there
  too. So deleting this subunit changes which receptor carries the regulation and not whether the region is
  regulated, nor in which direction. The limit should say so, because it bounds the row the same way rows 8, 10 and
  11 are bounded, from this row's own side: a row read as "this subunit is required for the effect in
  caudate-putamen" would overstate the paper, while a row read as the sign of the receptor the subunit sits in does
  not.
- *Deletion.* The limit's closing sentence, that the shared quote is at least about this gene but is the sentence
  stating the accumbens core negative, described the row before the correction and is now spent: section 2 replaces
  the shared sentence with the abstract's closing sentence, which names this subunit, the dorsal caudate-putamen and
  the regulation of DA transmission together. What should be kept from it, and is already in section 2, is that the
  chosen sentence still gives no direction.

So the section's limit stands as the one limit of the four that the figure evidence does not overturn, and it is
right in substance; it is not stated exactly, being understated on the figures and silent on the presumed
composition and on the substitution.

**Verdict: stands with this correction.**

# Verdict of the twelfth Fable pass, 29 December 2026: the three second sources (record, lines 548 to 569)

Appended by a pass on Fable 5.2 (model id claude-fable-5-2) whose whole brief was the three second sources named at
lines 548 to 569 of `docs/records/2026-12/presynaptic_row_corrections_2026-12-21.md`. It fetched nothing and started
no agents: the three abstracts and the Europe PMC core records saved under
`data/raw/public_pages/fable_2026-12-29_presynaptic_judgement_recheck/` (prefix `group_c_`), the author lists and
abstracts read into the progress log at step 20 through the PubMed connector, and sections 1 and 3 to 6 of this
report, are what it rests on. All three works stand at abstract level: as step 20 records, every route to the two
2003 full texts is closed (PubMed Central's article pages answer with a check that the visitor is human, respected;
Europe PMC's full-text service answered HTTP 500 six times at one request a second with backoff; the PubMed
connector returned empty full text; the publisher answered 403) and Salminen 2004 has no open copy at all. Nothing
above this heading is changed. Sections 1 to 6 are taken as settled and are judged against, not reopened.

## 7. The three second sources (record, lines 548 to 569): stand with this correction

### Salminen et al. 2004 (rows 8 CHRNA4 and 9 CHRNA5)

**Supported.** Yes, for what the lines cite it for. The abstract's closing sentence states that the
alpha-conotoxin-MII-resistant component "requires alpha4 and is partially dependent upon alpha5 subunits, probably
alpha4beta2 and alpha4alpha5beta2" (abstract, saved record, verbatim clause). That is the composition the cited
paper gives for its dominant caudate-putamen receptor, and the cited paper reaches it by presumption, citing another
group's coimmunoprecipitation (Gotti et al. 2010) for the receptor's presence; Salminen 2004 reaches alpha4's
requirement and alpha5's partial contribution by functional subunit-null striatal synaptosome release assays. So it
is a genuine second line of evidence, by a different method, for exactly the membership on which rows 8 and 9 rest.
The word "partially" matters and helps rather than hurts: it matches both the cited paper's "presumably" and the
caveat the cited paper's own discussion raises from Gotti 2010 that a substantial part of the non-alpha6 receptors
lack alpha5. So Salminen 2004 independently supports the *partial*, presumed character of the alpha4alpha5beta2
composition, which is row 9's single weakest point under section 6.

**Independent.** Of the Oxford group, yes. An independent *group*, no: Salminen 2004 is from the Boulder
(Institute for Behavioral Genetics, Colorado) and Utah (McIntosh) laboratories, and its author list shares both
McIntosh JM and Marks MJ with the cited paper. It is also not in the cited paper's reference list (the cited paper
cites Salminen 2005 and 2007 and Grady/Salminen 2010 instead), so it is not the cited paper's own upstream material,
but it is not author-independent of it.

**What it is a second source for.** The subunit's *participation and composition* only. Salminen 2004 is whole
striatal synaptosomes: it carries no dorsal-versus-ventral subregion, no frequency axis and no direction of release.
So it does not second the subregion resolution, the frequency dependence or the sign that sections 1, 3 and 6 settle
for rows 8 and 9; it seconds that alpha4 is required for, and alpha5 is partly present in, the non-alpha6 receptor
(the alpha4alpha5beta2 of the corrected caudate-putamen picture, which sections 1 and 6 record resolves to the
alpha4-type component but not to alpha5 as a measured direction). It is therefore a real second source for the rows'
gene membership, not for their sign — the distinction the lines should carry.

### Champtiaux et al. 2003 (row 10 CHRNA6 and the terminal site)

**Supported.** Yes. The abstract reports that alpha6-containing receptors are mainly located on dopaminergic
terminals, with somatodendritic control carried by another subtype, which is the terminal-site claim the lines cite
it for. The cited paper itself relies on Champtiaux 2003 for alpha6, citing it for the fact that deleting alpha6
eliminates alpha-conotoxin-MII binding; so the second source agrees with the cited paper on the point and by a
localisation and binding method rather than voltammetry.

**Independent.** Of Oxford, yes. An independent group, no, and less so than the lines imply: Champtiaux 2003 shares
McIntosh JM with the cited paper, and its senior laboratory (Changeux, Unité Neurobiologie Intégrative des Systèmes
Cholinergiques, Institut Pasteur) is the very unit to which the cited paper's author Maskos is affiliated in the
cited paper's own address list. So one of the cited paper's five authors sits in the laboratory that produced this
"second" source.

**What it is a second source for.** The terminal localisation of alpha6-containing receptors and alpha6's
participation in striatal dopamine control — not for row 10's direction or frequency dependence, which stay as
section 5 records them (a figure direction for the alpha6-type component, small where alpha4-type receptors are
present, large where they are not). So, again, a second source for the subunit's participation and for the terminal
site, not for the row's sign.

### Cui et al. 2003 (row 11 CHRNB3)

**Supported.** Yes, for the participation claim: the abstract states that the null mutation let the authors identify
a population of beta3-dependent alpha-conotoxin-MII-binding nicotinic receptors that modulate striatal dopamine
release, which is what the lines cite it for.

**Independent.** Of Oxford, yes. But this is the one of the three with a dependence that goes beyond shared authors.
Cui 2003 shares Marks MJ and McIntosh JM with the cited paper, and, more pointedly, Cui 2003 is the paper that made
the beta3-null mouse line: the cited paper's Methods list its knockouts as "described previously" and cite, among
others, Cui et al. 2003. So for row 11 the "second source" is the source of the very animals the cited paper's own
beta3 experiments used. It seconds beta3's participation by a different assay (binding and release in Cui versus
fast-scan voltammetry in the cited paper), but it is not independent of the cited paper's materials, let alone an
independent group, and it does not address row 11's subregion, frequency or direction, which section 4 settles from
the cited paper's own figures.

### Overall verdict on lines 548 to 569

**Stand with this correction.** Each of the three is a real second source, read at abstract level, for the thing the
lines actually quote it for — the subunit's participation in the striatal receptors and, for Salminen 2004, the
alpha4alpha5beta2 composition that otherwise rests only on the cited paper's presumption and on Gotti 2010. That
discharges the owner's rule of 8 November 2026 ("multiple sources for the manual curation where possible") for the
*membership* of rows 8 to 11, which is what the Group C section had recorded as resting on one source. Two things in
the lines' framing do not stand and should be corrected in place:

1. **"Three independent groups" is not exact.** None of the three is an independent group. Salminen 2004 shares
   McIntosh and Marks; Cui 2003 shares Marks and McIntosh; Champtiaux 2003 shares McIntosh and comes from the
   laboratory the cited paper's author Maskos belongs to. The Boulder/Colorado and Utah laboratories recur across
   all three and across the cited paper. The accurate statement is "independent of the Oxford group" — which the
   lines already say and which does stand — not "three independent groups". Cui 2003 carries the sharpest
   qualification: it supplied the beta3-null line the cited paper itself used, so for row 11 it is not independent of
   the cited paper's materials.

2. **Each is a second source for the subunit's participation (and, for row 9, the presumed composition), not for the
   row's sign.** None of the three resolves the dorsal-caudate-putamen-versus-accumbens-core subregion, the frequency
   dependence or the direction of release that the corrected rows carry (sections 1, 3 to 6). The lines' own closing
   sentence already says "each is a second source for the subunit's participation ... and none of them resolves the
   subregion or the frequency dependence", which is right and should be kept; it should be joined to the corrected
   independence statement above, and extended to say that the caudate-putamen direction resolves, per sections 1 and
   5, to the alpha6-type and alpha4-type components but not to alpha5, so Salminen 2004's support for alpha5 is
   support for the composition and not for a measured direction.

So lines 548 to 569 stand in substance — the three second sources exist, support what they are cited for, and
satisfy the multiple-sources rule for the rows' gene membership — with the two framing corrections above.

**Verdict: stands with this correction.**

## Correction by the session, 29 December 2026: this record's title and opening are out of date

This record is registered append-only and its guard refuses an edit in place, so the correction is made here, as the
21 December record's own correction of 23 December was. **The title says "STOPPED, model changed" and the opening says
"This report carries no verdict", and the addition of the restarted pass repeats it. All three were true of the passes
that wrote them and none is true of the record now.** Sections 1 to 7 above carry every judgement the recheck owed for
Group C, each formed and written while its pass's model was Fable 5.2:

1. What holds for all four rows (record lines 382 to 399): stands with this correction.
2. Row 9's quotation (lines 338 to 350): stands with this correction.
3. Row 8, CHRNA4 (lines 310 to 322): stands with this correction.
4. Row 11, CHRNB3 (lines 372 to 381): stands with this correction.
5. Row 10, CHRNA6 (lines 356 to 371): stands with this correction.
6. Row 9, CHRNA5 (lines 325 to 355), apart from its quotation: stands with this correction.
7. The three second sources (lines 548 to 569): stand with this correction.

Eleven passes read or judged for this record on 29 December 2026 and eight stopped on a model fall-back, which is why
the stopped passes' own accounts stand unchanged above. Nothing else in this record is changed by this note, no CSV
row is edited and no verdict is restated here beyond its one-line result.

## Mechanical quotation check by the session, on Opus, 29 December 2026: one quotation corrected

CLAUDE.md puts the word-for-word check of a quotation on Opus, so the session ran it over sections 1 to 7 against the
saved copies in `data/raw/public_pages/fable_2026-12-29_presynaptic_judgement_recheck/`. Of the 41 distinct quoted
strings in those sections, most are the sections quoting this report, the 21 December record or CLAUDE.md rather than
a source, so each was resolved by hand. Every quotation of the cited paper is word for word in the saved full text,
with two exceptions and one of them is only an ellipsis:

- `"no single type of subunit ... is necessary"`, in section 3, is an abridgement marked by its own ellipsis, and
  both halves are in the saved text.
- **`"strongly govern DA release probability"`, in section 3, is not in the paper.** It came from the paraphrase in
  step 6 of the progress log ("in CPu the α4(non-α6)β2* receptors strongly govern release probability, α6* minor"),
  which that log wrote unquoted, and the section set it in quotation marks. The paper's own sentence for that point
  reads "DA in CPu is normally dominantly regulated by α4(non-α6)β2-nAChRs, which require an α5 subunit (i.e.,
  α4α5β2 nAChRs)", and a second one reads "normally dominant α4β2* control depends critically on the availability of
  α5 subunits, presumably through the α4α5β2 nAChRs". **Row 8's verdict is unaffected and is better served by the
  verbatim sentence**, which states the dominance and the alpha5 requirement together, so wherever section 3's
  phrase is relied on it is that sentence that is cited. Section 3 itself is left as its pass wrote it, this record
  being append-only.

The check is mechanical: it says where each string sits in the saved copy, and nothing about whether it supports what
it is cited for, which stays on Fable and is what sections 1 to 7 are.
