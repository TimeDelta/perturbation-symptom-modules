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
