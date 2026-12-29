# Recheck of judgement, Group D (rows 21, 86, 95): STOPPED, no verdict reached

Pass of 29 December 2026, started on Fable 5.2 for the recheck of Group D of
`docs/records/2026-12/presynaptic_row_corrections_2026-12-21.md` (lines 437 to 546). The pass **stopped at step 3 of
its progress log because the model fell back from Fable to Opus**, as it did in steps 6, 8, 12, 14, 16 and 20 of the
predecessor's log. Under CLAUDE.md "Models", judgement on a curated row is research and is not finished on the
fall-back model, so **this report carries no verdict on any of the three rows**. Rows 21, 86 and 95 still owe a
recheck.

Group D's section of the record was deliberately not read before the stop, so a successor pass still begins from its
own reading of the sources, as the brief asks.

## What this pass added, for the successor

Sources read and saved in `data/raw/public_pages/fable_2026-12-29_presynaptic_judgement_recheck/` (addresses, times
and SHA-256 in `presynaptic_row_corrections_recheck_group_d_2026-12-29.progress.md`, steps 1 and 2):

- **Uchiyama et al. 2022** (PMID 34980215, PMC8721982, Mol Brain 15:6, doi 10.1186/s13041-021-00895-3), the paper
  that names `Adra1a` for rows 86 and 95: full text (connector and Europe PMC XML, in agreement), **and its
  Materials and methods (Additional file 1), which the predecessor pass had not reached** - taken from Europe PMC's
  `supplementaryFiles` endpoint after two timeouts, and unpacked into
  `group_d_uchiyama2022_supplementary_unzipped/`. The methods are the part that settles what the recording was.
- **Shiraishi et al. 2021** (PMID 33726812, PMC7962300, Mol Brain 14:55, doi 10.1186/s13041-021-00768-9), the
  companion from the same laboratory, which the 2022 methods cite: full text.
- Europe PMC core records (abstracts) of the six Group D papers and of the twelve raphe papers the predecessor read
  at abstract level, on disk as a second index beside the PubMed connector.

Readings recorded in the progress log while the pass was on Fable, which a successor should check rather than take
on trust:

- The 2022 paper's recording is of **spontaneous** inhibitory currents ("Spontaneous inhibitory postsynaptic currents
  (sIPSCs) were recorded in the voltage-clamp mode at a holding potential of 0 mV", Additional file 1), with
  norepinephrine and silodosin as the only compounds applied: no tetrodotoxin, and no strychnine, bicuculline or
  gabazine, so the currents are not divided into GABAergic and glycinergic. A word search of the saved full text
  finds "miniature", "glycin", "strychnine", "bicuculline" and "tetrodotoxin" nowhere in it.
- Its own conclusion is worded as activation of the neurons ("NA activates Vgat^+^ inhibitory neurons in the SDH via
  α_1A_-ARs"), not as an action at terminals, and for the prior finding it cites **Baba et al. 2000 part 2** (PMID
  10691236, somatodendritic sites), not part 1 (PMID 10691235), which is the paper rows 86 and 95 cite; part 1 is not
  in its reference list.
- The 2021 companion likewise places `Adra1a` in `Slc32a1`-positive dorsal horn inhibitory interneurons and names no
  terminal and no transmitter split.

Still unread, with the routes tried: the full texts of PMID 10691235 and PMID 30981866 (not attempted in this pass);
PMC4397405 (PMID 25547714, row 21's cited paper) - the PubMed connector answers that PMC sent no full text, and
Europe PMC's `fullTextXML` answered HTTP 500 twice, which is transient and to be retried, not a refusal; PMC2430888
(PMID 15174080) - the same HTTP 500, twice. Refusals respected and recorded: `europepmc.org/articles/.../bin/...`
(robots file) and `pmc.ncbi.nlm.nih.gov/articles/instance/...` (a check that the visitor is human) for the 2022
paper's supplementary file, which was then obtained from the EBI endpoint instead.

## Second pass of 29 December 2026: STOPPED for the same reason, still no verdict

A restarted pass began on Fable 5.2 (model read at its start), read steps 0 to 3 of the progress log, the sources on
disk and lines 1 to 22 of the 21 December record, and **stopped at step 6 of the progress log when the model again
changed from Fable to Opus**. Under CLAUDE.md "Models", judgement on a curated row is research and is not finished on
the fall-back model, so **this pass too carries no verdict on rows 21, 86 or 95**. Group D's section (lines 437 to
546) was again left unread, so the next pass still starts from its own reading.

What this pass added, for the next one (details, addresses and SHA-256 in steps 5 and 6 of the progress log):

- **The predecessor's three readings of the 2022 paper were checked against the saved full text and Additional file
  1 and all three hold**: the recording is of spontaneous IPSCs with no tetrodotoxin and no agent separating the
  GABAergic from the glycinergic component; the paper's own conclusion is worded as activation of the neurons
  ("These results indicate that NA activates Vgat+ inhibitory neurons in the SDH via alpha-1A-ARs"); and its
  reference 4 is Baba 2000 **part 2** (somatodendritic sites), with part 1 - the paper rows 86 and 95 cite - absent
  from its reference list and from Additional file 1's references. Two further points from the methods: the animal
  is mouse, and the deletion is in every Vgat+ (Slc32a1+) neuron, so it covers GABAergic and glycinergic inhibitory
  neurons alike and the paper does not split that population by transmitter (its RNAscope probes are `Mm-Adra1a`
  and `Mm-Slc32a1-C3` only). **These words were written in the turn in which the model had already changed**, so the
  next pass should read those two saved files again rather than take this paragraph on trust; the readings it checks
  are the predecessor's, written on Fable.
- **Ohashi et al. 2019's DOI, corrected**: 10.1016/j.neuroscience.2019.04.004 (pages 214-225). The nearby
  `...2019.04.008` is a different paper. Its Crossref record is on disk and its reference list cites **both** Baba
  2000 part 1 and part 2, unlike the 2022 paper.
- **Crossref record of Baba 2000 part 1** on disk: no licence entry of any kind, publisher Ovid Technologies
  (Wolters Kluwer Health).

Still unread, with every route tried recorded in step 6: the full texts of PMID 10691235 (publisher's site answers
403; the version-of-record PDF and article page on `pubs.asahq.org` are disallowed by that host's robots file; a web
search found no full text) and PMID 30981866 (`ibroneuroscience.org` disallowed by robots; only a redirect stub at
the Elsevier landing page; its abstract is on disk); PMC4397405 and PMC2430888, whose Europe PMC `fullTextXML`
answered HTTP 500 a third time each, which stays transient and to be retried. Row 21's own search for a
subtype-resolved functional source in the raphe was not reached.

## Third pass of 29 December 2026, on Fable 5.2: the three verdicts

This pass read steps 0 to 8 of the progress log, the report above, the saved sources named there, and then Group D's
section (lines 437 to 546 of the 21 December record). It fetched nothing: every source a verdict rests on was
already on disk. Model read at the start and at each verdict: Fable 5.2 (`claude-fable-5-2`).

### Row 86 (ADRA1A, GABAergic, presynaptic terminal): stands with this correction

The section's facts are right and its division of labour is not. Checked again in the saved copies: in the 2022
paper's Materials and methods (Additional file 1, in `group_d_uchiyama2022_supplementary_unzipped/`) the recorded
event is the spontaneous IPSC at a holding potential of 0 mV, the only compounds applied in the slice are
noradrenaline and silodosin, and the words tetrodotoxin, strychnine, bicuculline and glycine appear nowhere in the
methods or the body; the body's conclusion sentence is that noradrenaline "activates Vgat+ inhibitory neurons in the
SDH"; and its reference 4 is Baba 2000 part 2, the somatodendritic paper, with part 1 - the paper this row cites -
absent from both reference lists.

Those three facts bear on the row in one direction, which the section does not draw. A spontaneous IPSC without
tetrodotoxin rises when the release site is excited and equally when the parent neuron fires more, so the
measurement cannot place the receptor; the authors place it themselves, at the neuron, and they cite for the prior
finding the part of Baba 2000 that put alpha-1 receptors on somatodendritic sites, not the part that put them on
terminals. So the gene this paper names is named for a somatodendritic step in Vgat+ inhibitory neurons of the
substantia gelatinosa. Row 86 is a terminal step. Under the owner's rule of 8 December 2026 that a gene goes on an
edge only where a source names it for that step, this paper does not name ADRA1A for row 86's step, however exactly
it matches the row in region, ligand, population and sign.

The section's sentence that "the 2000 paper carries the site and the transmitters, the 2022 paper carries the gene"
therefore needs correcting: splitting one row's evidence across two papers works only where each paper's part is
compatible with the other's, and here the 2022 paper's own attribution of its effect is to the other site. Taking
its subtype across to a terminal step is an inference no source makes, of the kind the rule's reason - a gene
network too chaotic for a poorly vetted step across - is aimed at.

What does name ADRA1A at a terminal of this kind is the other source in Group D: Ohashi et al. 2019, which used
miniature currents and subtype antagonists and concluded for presynaptic terminals of GABAergic and glycinergic
interneurons - in lamina X. So **row 86 stands in the same position as row 95, not in a better one**: its gene rests
on a lamina X source, and the lamina question the section puts to the owner for row 95 is put for row 86 too. The
rest of the section's reading of row 86 stands: the 2000 part 1 paper does carry the terminal site (miniature
currents are recorded in tetrodotoxin), both transmitters and the sign, its pharmacology is class-level as the row's
mechanism cell says, and the Uta et al. 2017 caution is rightly recorded, since it reports an alpha-1 ligand acting
in this preparation through something other than an alpha-1 receptor.

Proposed correction, in place of the section's: row 86 keeps ADRA1A **only on the same footing as row 95**, citing
Ohashi et al. 2019 beside the cited paper with the lamina recorded as the limit; the 2022 paper is cited as
supporting evidence for the subtype in this region and population, with its site recorded as somatodendritic and its
recording as spontaneous, and not as the source that names the gene for a terminal step. If the owner holds that a
lamina X source does not name the gene for a lamina II row, row 86 takes no gene, exactly as row 95 would, and falls
under the same loader consequence as row 21.

**Verdict: stands with this correction.**

### Row 95 (ADRA1A, glycinergic, presynaptic terminal): stands with this correction

Written on Fable 5.2 (`claude-fable-5-2`), fifth pass of 29 December 2026, from the sources already on disk
(nothing fetched): the saved Europe PMC abstracts of PMID 10691235, 10691236, 30981866 and 34980215 in
`1029fd001def73d2.txt`, the 2022 paper's full text in `1210810a1b66039d.txt` and its Materials and methods in
`group_d_uchiyama2022_supplementary_unzipped/`, all under
`data/raw/public_pages/fable_2026-12-29_presynaptic_judgement_recheck/`.

**The reading of what is and is not named is right.** For this row's population and site the cited paper (Baba et
al. 2000 part 1) carries everything but the gene: by its abstract the enhanced events are the miniature inhibitory
currents of both the GABAergic and the glycinergic kind, which places the action at the terminal because miniature
currents are recorded under tetrodotoxin, the sign is positive, and the agents named are an alpha-1 class agonist
and two class antagonists (phenylephrine; prazosin and WB-4101), none of which separates alpha-1A from alpha-1B or
alpha-1D. So the row's mechanism cell is accurate and its gene is not sourced from that paper. The only source on
disk that names the subtype together with miniature currents and with glycinergic terminals is Ohashi et al. 2019,
and its abstract states that finding for lamina X, describing its lamina X results as similar to those from the
substantia gelatinosa. That similarity is the authors' comparison, not a measurement in lamina II, so it does not
name the gene for a lamina II terminal; whether it names it closely enough is exactly the question the proposal
puts. Nothing else on disk closes the gap: the 2022 conditional knockout contains no mention of glycine, of
miniature currents or of tetrodotoxin anywhere in its text or methods, and its deletion is in every Vgat-positive
neuron without any probe or compound separating the two transmitters, so it cannot speak for the glycinergic
population as distinct from the GABAergic one either.

**The proposal is right, and its two options are the right two.** Keeping ADRA1A with Ohashi et al. 2019 cited
beside the cited paper and the lamina recorded as a limit, or taking no gene, are the only readings the rule of 8
December 2026 leaves open; substituting another alpha-1 subtype is shut out for the same reason as on row 21, since
what is available for the others here is expression rather than a source tying this effect to them. Putting the
choice to the owner rather than settling it is right too: it turns on how narrowly "names it for that step" is read
when the step matches in population, site, species, sign and method and differs only in lamina, and that is a
reading of the owner's own rule.

**The correction is to the framing, not to the reading.** The section frames the lamina question as the one place
in Group D where the rule's application turns on this, and row 95 as the weaker of the pair, with row 86 having "a
source [that] names the gene". That contrast does not hold, for the reason given in the row 86 section above: the
2022 paper records spontaneous currents with no tetrodotoxin, so the measurement cannot place the receptor; the
authors attribute the effect to activation of the inhibitory neurons themselves; and for the prior finding they cite
Baba 2000 part 2, the somatodendritic paper, with part 1 absent from both of their reference lists. The gene it
names is therefore named for a somatodendritic step, and row 86's terminal step rests on the same lamina X source
as row 95. So the owner's question is one question covering both rows, and the section should put it that way:
either both rows keep ADRA1A on the lamina X source with the lamina recorded as a limit, or both take no gene and
fall under row 21's loader consequence. Deciding them together is not the same as deciding them by precedent, which
CLAUDE.md forbids: it is one question because the two rows rest on one source, and the owner may still answer
differently for the two transmitters, since the lamina X source names both of them while the knockout separates
neither.

One further point for the owner's question, from this pass's reading and not in the section: the cited paper's
companion (part 2) studies the somatodendritic site in GABAergic neurons of the right lamina, so if the owner holds
that a lamina X source cannot name the gene for a lamina II row, the nearest sourced alternative for row 86 is not a
terminal row at all. That bears on what "no gene" costs on each row, and is recorded here rather than resolved.

**Verdict: stands with this correction.**

### Row 21 (ADRA1A, noradrenaline on serotonergic neurons, somatodendritic): stands with this correction

Written on Fable 5.2 (`claude-fable-5-2`), sixth pass of 29 December 2026, the verdict first and the grounds after
it, from the sources already on disk (nothing fetched, nothing searched): the saved Europe PMC abstracts of PMID
25547714 in `1029fd001def73d2.txt` and of PMID 29108742, 28993250, 16256247, 15174080, 12872296, 12814371,
12629522, 11543763, 10383619, 9303423, 9285356 and 2582271 in `056193c0d6750396.txt`, both under
`data/raw/public_pages/fable_2026-12-29_presynaptic_judgement_recheck/`; step 8 of the progress log (the fifth
search); lines 446 to 490 of the 21 December record; and lines 176 to 190 and 312 to 325 of that record's progress
log, to see how one source was handled.

**Verdict: stands with this correction.** ADRA1A comes off row 21: that part stands without qualification. The
correction is to the second half. The section closes ADRA1B on the ground that what names it is expression alone;
that premise is incomplete, because one source on disk names alpha-1b for this step in words, so ADRA1B is not shut
out by the no-analogy rule as plainly as ADRA1A is, and whether it may go on the row is a reading of the owner's
rule to be put to the owner beside the loader question, not closed by a session.

**1. The cited paper supports the class and the sign weakly, and no gene.** By its abstract, Weber et al. 2015
(PMID 25547714) is a conditional deletion of a glutamate receptor subunit in serotonergic neurons of adult mice, and
its one clause on this receptor reports that the alpha-1-mediated excitation was unchanged between genotypes. That
is a control observation. It does carry something: a control can only be unchanged if it exists, so the paper
attests, in mouse and in identified serotonergic neurons, that the class excites firing. It names no subtype, tests
no subtype-selective agent, and is not a study of this receptor; its full text was never obtained. As support for a
gene it is nothing; as support for the row's sign it is the weakest of the sources on disk. If the row survives in
any form, its citation should be one of the papers that measure the excitation as their subject (PMID 2582271,
Aghajanian 1985; PMID 16256247, Judge and Gartside 2006, which covers both the dorsal and the median raphe), with
Weber et al. kept at most as the mouse observation. The section does not say this and should.

**2. The five searches are enough for ADRA1A, and enough for "none found", not for "none exists".** Four PubMed
searches on 21 to 24 December and the three-query search of step 8 found no knockout, no conditional deletion and no
subtype-selective antagonist measured against firing or release in the dorsal or median raphe; the one apparent
knockout hit is a calcium-channel subunit of the same name. For removing ADRA1A that is sufficient, and more than
sufficient, because the evidence on disk is not merely silent on alpha-1A but points away from it: the two
expression surveys of 1997 (PMID 9303423, PMID 9285356) do not list the dorsal or median raphe among the alpha-1a
regions, while PMID 9285356 lists both nuclei for high alpha-1b; the one report of alpha-1A in the dorsal raphe
region (PMID 28993250) is not tied to serotonergic cells or to firing in its abstract. The limit to state is that
every search was read at abstract level in one index, and three full texts that could carry a subtype-resolved
statement were never read (Weber 2015, Day 2004, Savy 2018). So the finding is "no subtype-resolved functional
measurement was found by these searches", which the section's wording ("find no source that ties") already matches;
it should not be hardened into "no source names a subtype" when the record is quoted elsewhere, because of point 3.

**3. The refusal of ADRA1B is right in direction but rests on an incomplete premise.** The section says that what
names ADRA1B is expression and not a source tying the firing or release effect to the subtype. Three things on disk
qualify that:

- Savy et al. 2018 (PMID 29108742), a dorsal raphe expression-array study from the laboratory that made the firing
  recordings of PMID 16256247 and 12814371, describes the alpha-1b receptor in its abstract as "the major driver of
  serotoninergic (5-HT) neuronal activity". That is a source naming the subtype for this step, in the nucleus, in
  words. The 21 December progress log recorded the clause (its lines 184 and 319) and the section left it out.
- Gartside et al. 2003 (PMID 12814371) measures the class-level sensitivity of dorsal raphe serotonergic neurons
  and, in the same study, the alpha-1B transcript in the same nucleus, as the receptor whose transcription could
  have explained the functional change. The authors treat alpha-1B as the receptor behind the effect.
- Day et al. 2004 (PMID 15174080) is not a regional survey but dual in situ hybridisation resolved to cell type:
  the transcript is in the vast majority of the serotonergic neurons themselves.

None of the three is a measurement tying the effect to the subtype: the first is an attribution stated in passing
with its basis unread, the second pairs a class-level measurement with a subtype-level transcript, the third is
expression. So the section's substance survives: there is still no functional source that resolves the subtype.
But the ground "expression only, therefore analogy" does not describe the evidence. Putting ADRA1B on this row
would not be the case the rule's words describe (a sibling put in the place of a named one because a source names
the sibling elsewhere): here a source names this subtype for this step in these cells, and what is missing is the
experiment behind the naming. Whether an authors' attribution without a subtype-resolved measurement counts as "a
source names it for that step" is the same kind of question the row 86 and row 95 sections put to the owner for the
lamina, and it belongs to the owner for the same reason. My own reading, for what the owner wants of it: the
attribution is probably built on the expression data plus the class-level pharmacology, which is inference and not
measurement, so the cautious outcome is still no gene; but that is a judgement about the strength of a naming, not
an application of the no-analogy rule, and the section should present ADRA1B as an open option with its evidence
(Savy 2018's clause, Gartside 2003's pairing, Day 2004's cell-resolved expression, and the Savy 2018 and Day 2004
full texts as the unread routes that could settle it) rather than as closed. Each of rows 21, 86 and 95 is still
decided on its own physiology; nothing here is precedent for the spinal rows.

**4. The dissenting class-level source does not move the row's sign; it is recorded beside the row as a
method-dependent difference.** Hopwood and Stamford 2001 (PMID 11543763) report that phenylephrine lowered
electrically evoked serotonin release measured by voltammetry in slices of both nuclei. Three features of that
abstract keep it from standing against the sign. The quantity is release evoked by a stimulus train at the
recording site, not firing and not basal output, whereas this table's design reads a somatodendritic row's
`effect_on_release` as the sign by way of firing. The response was blocked not only by the alpha-1 antagonist but
also by an alpha-2A antagonist, and in the median raphe by a 5-HT1A antagonist as well, and the authors themselves
conclude that the effect was "only partly mediated via alpha(1)-adrenoceptors". And the 5-HT1A component is what an
excitation would produce in a slice: more firing and more extracellular serotonin, then autoreceptor restraint of
the evoked signal. Against it stand concordant class-level sources by two other methods and in both nuclei: firing
(PMID 2582271; PMID 16256247 in dorsal and median raphe; PMID 12814371; the control in PMID 25547714) and
microdialysis in vivo (PMID 12872296 and 12629522 in the dorsal raphe, where the class antagonist lowered and the
class agonist raised local serotonin; PMID 10383619 in the median raphe, the same direction for the antagonist and
for cirazoline, with phenylephrine without effect). So the sign of +1 holds at the class level, for the quantity the
row is defined on. Under "Manual curation takes more than one source", the disagreement is not to be settled
silently: wherever this effect is kept, the Hopwood and Stamford result is recorded beside it as a difference of
method and measured quantity, together with the two microdialysis reports that the tone is near its maximum at rest
(local noradrenaline did not raise release further in PMID 12629522), which limits what an added agonist can show
and bears on how the edge behaves, not on its sign.

**What this implies for the owner's question, and no further.** Row 21's effect (noradrenaline, by the alpha-1
class, excites serotonergic neurons of the dorsal and median raphe; sign +1) is among the better-sourced in the
table at the class level, and several of these abstracts call it one of the two principal regulators of serotonergic
firing. The only thing wrong with the row is its gene and its citation. So the owner's question is wider than
"remove the row or change the loader": there are three outcomes, (a) the row takes no gene and is removed, which
drops a well-supported physiological effect from the graph for want of a subtype; (b) the loader is changed to
admit a class-level row with no gene, which keeps the effect and the rule both; (c) the owner rules that the
naming in Savy 2018, with the cell-resolved expression, is enough for ADRA1B, with the limit recorded on the row.
Which of these is taken, and whether the two unread full texts are obtained first, is the owner's to rule on.

**Verdict: stands with this correction.**

## Correction by the session, 29 December 2026: this record's title and opening are out of date

This record is registered append-only and its guard refused an edit in place, so the correction is made here, as the
21 December record's own correction of 23 December was. **The title and the opening paragraph say "STOPPED, no verdict
reached" and that rows 21, 86 and 95 still owe a recheck. Both were true of the pass that opened this record and are
no longer true of the record.** All three verdicts are above, each formed and written while its pass's model was
Fable 5.2: row 86 in the third pass's section ("stands with this correction"), row 95 in the fifth pass's ("stands
with this correction") and row 21 in the sixth pass's ("stands with this correction"). Six passes in all read for
this record and five stopped on a model fall-back, which is why the stopped passes' own accounts stand unchanged
above.

Nothing else in this record is changed by this note, no CSV row is edited and no verdict is restated here.
