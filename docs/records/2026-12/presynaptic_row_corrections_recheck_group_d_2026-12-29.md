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
