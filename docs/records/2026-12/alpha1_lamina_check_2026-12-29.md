# Does the lamina have to match for these alpha-1 receptors? What the sources say

Class: record. Recorded 29 December 2026. Append only.

**Filing note.** The owner asked for a check of whether the lamina actually has to match for these specific adrenergic
receptors, after ruling "No, the lamina has to match" and after decision 9.208 removed the three ADRA1A rows on that
ruling. A subagent started for this fell back from Fable at its first step and read nothing, so the reading is the
session's own, on Fable 5.2 (`get_session` at 20:22Z: `model` and `last_served_model` both `claude-fable-5-2`).
**Nothing is applied**: no row, registered sentence or decision is changed, and decision 9.208 stands as it is. Pages
were fetched with `experiments/read_public_page.py` and saved under `data/raw/public_pages/` (untracked); the working
log is `/tmp/claude-0/s/913315976081/scratchpad/alpha1_lamina/report.progress.md`. According to Europe PMC and PubMed
for every record below.

**One correction to the brief this session wrote.** It said saved copies of these sources were already on disk under
`data/raw/public_pages/fable_2026-12-29_presynaptic_judgement_recheck/`. That folder is not in this container, so
every source here was fetched afresh. The Group D recheck's own saved pages are not available to check its quotations
against.

## The verdict

**(c) Not determinable for the terminal step, and the premise is weaker than the ruling assumed rather than stronger.**
The same verdict covers the GABAergic and the glycinergic terminal rows, because no source read separates them.

The missing measurement, named: **a rat experiment in lamina II recording miniature inhibitory currents under
tetrodotoxin with subtype-selective alpha-1 antagonists.** Nothing read does this. Ohashi 2019 does it in lamina X;
Baba 2000 part 1 does it in lamina II with class-level compounds only.

What is new, and it cuts against the α1A attribution rather than for it: **the one subtype-resolved test in rat
lamina II names α1B, not α1A.**

## The evidence, source by source

| source | species | lamina | what was recorded | subtype |
| --- | --- | --- | --- | --- |
| Baba 2000 part 1, PMID 10691235 (the cited study) | rat | II (SG) | miniature IPSCs, GABAergic and glycinergic | class only |
| Ohashi 2019, PMID 30981866 | rat | **X** | miniature IPSCs, both transmitters | **α1A** |
| Ishibashi 2022, PMID 36552814 | **rat** | **IIo** | cell-body depolarization | **α1B** |
| Uchiyama 2022, PMID 34980215 | mouse | II (SG) | spontaneous IPSCs | α1A |
| Koga 2020, PMID 33109226 | mouse | SDH (GRPR+) | spontaneous IPSCs | α1A |
| Baba 2000 part 2, PMID 10691236 | rat | II (SG) | spontaneous IPSCs, tetrodotoxin-sensitive | class only |

**Ohashi 2019** (doi 10.1016/j.neuroscience.2019.04.004, abstract only; the DOI resolved to a 2,636-byte Elsevier
redirect shell with no Methods, so which α1A antagonists it used is not established): "NE-induced enhancement of
mIPSCs was blocked by α1A-receptor antagonists", and "These findings are similar to those obtained from SG neurons:
NE may act at presynaptic terminals of GABAergic and glycinergic interneurons on lamina X to facilitate
inhibitory-transmitter release through α1A-receptor activation". **The similarity is to previously published lamina
II work, not to a measurement of its own in lamina II**, and the earlier lamina II work it resembles is Baba 2000,
which has no subtype. Its senior author is the senior author of the cited study.

**Ishibashi et al. 2022** (doi 10.3390/cells11244051, full text read, saved `ee4541adfdb79e77.txt`) is the finding
that matters most and was not before the owner. In rat, in lamina II: "AAV-NpyP+ neurons (tdT+ cells) were located in
lamina IIo and immunolabeled with paired box 2 (PAX2) as a marker of inhibitory neurons", and "NA-induced
depolarization in AAV-NpyP+ neurons was prevented by the α1B-AR antagonist L-765,314 (Figure 1C) but not by silodosin
(α1A-AR) or A-315456 (α1D-AR)", with an shRNA against `Adra1b` as the genetic arm. **All three subtypes were tested
and α1A was excluded** for this population.

**The paper reconciles itself with the α1A work explicitly**, and its three candidate explanations are the three
confounds that stop this settling the question: "the responsible α1-AR subtype for the effect of NA on inhibitory
neurons in rats may be different from that in mice... The reason for the difference in the α1-AR subtypes involved
remains unclear, but some possibilities may be considered: the differences in the species (rat vs. mouse), population
of inhibitory interneurons (AAV-NpyP+ neurons vs. Vgat-Cre+ neurons), and the measured responses (depolarization of
cell body vs. inhibitory postsynaptic currents in SDH neurons received inputs from NA-responding neurons)."

So lamina is **not** the only variable in play, and on this evidence it is not even the most likely one: the two
subtype-resolved rat results differ in what was measured (terminal release against cell-body depolarization) as well
as in lamina, and the α1A results in lamina II are mouse.

**Neither mouse paper measures a terminal.** Uchiyama 2022's full text contains no occurrence of "miniature",
"mIPSC", "tetrodotoxin" or "TTX", and none of α1B, α1D, `Adra1b` or `Adra1d`, so its α1A attribution rests on
spontaneous currents and its own knockout and is untested against the siblings. Koga 2020 likewise records
spontaneous IPSCs and names no sibling; its subtype evidence is an agonist, "the α1A-AR agonist A61603", with the
conclusion hedged, "presumably via α1A-ARs".

## Expression by lamina does not settle it either

**Day, Campeau, Watson & Akil 1997** (PMID 9285356, doi 10.1016/s0891-0618(97)00042-2, rat, in situ hybridization,
abstract only): α1a mRNA is high in "regions of the brainstem and spinal cord, particularly in areas related to motor
function". No dorsal horn lamina is resolved, and "areas related to motor function" points to the ventral cord.
**Smith et al. 1999** (PMID 9878769, doi 10.1016/s0169-328x(98)00287-3, human, abstract only): "alpha1AR mRNA is
present in ventral gray matter only (ventral>dorsal; sacral>lumbar=thoracic>cervical)" and "alpha1d mRNA predominates
overall". Neither gives the lamina-by-lamina picture in inhibitory neurons the question needs, and the human one is
in tension with a dorsal horn story altogether. No single-cell or spatial atlas was reached in this pass.

## The point that bears on the lamina most directly

**Seibt & Schlichter 2015** (PMID 26370319, doi 10.1111/ejn.13077, rat, laminae III-IV, abstract only; the paper the
brief asked to be verified rather than trusted, and it exists as described): the α1 facilitation of inhibitory
transmission there "requires functional interlaminar connections between deep and more superficial laminae", and a
mechanical transection between laminae IV and V "strongly reduced the effects of α1-AR agonists on inhibitory
synaptic transmission in laminae III-IV without directly impairing synaptic release of GABA or glycine". So in this
system the lamina where an α1 effect is recorded need not be the lamina of the cell carrying the receptor. That is a
reason the lamina is a poor proxy, and it cuts both ways: it weakens "a lamina X source names the gene for a lamina
II row", and it equally weakens any claim that a lamina II recording localises the receptor to lamina II.

## What this means for the two rows, as evidence and not as a recommendation

- **Restoring ADRA1A on either terminal row is not supported.** The lamina X source is the only one naming α1A at a
  terminal, no lamina II source corroborates it in rat, and the one rat lamina II subtype test excluded α1A.
- **So decision 9.208's outcome stands on this reading**, and its stated reason is narrower than the evidence: the
  rows would take no gene even if the lamina question were answered the other way, because the α1A attribution in
  lamina II rests on mouse spontaneous-current work and is contradicted in rat.
- **Nothing here supports putting ADRA1B on a terminal row either.** Ishibashi measured cell bodies, not release, so
  under the same rule it names α1B for a somatodendritic step in rat lamina IIo. It is evidence for the
  somatodendritic row the Group D recheck said was the nearest sourced alternative, not for a terminal one.
- **A general caution for the table**: the subtype behind one α1 effect in the dorsal horn is not settled, and
  differs between the two rat studies that resolved it. A curated row asserting any α1 subtype at a spinal inhibitory
  step is on thin evidence whatever the lamina.

## Limits

- Ohashi 2019, Seibt & Schlichter 2015, Baba 2000 parts 1 and 2, Day 1997 and Smith 1999 were read **as abstracts
  only**. Ishibashi 2022, Uchiyama 2022 and Koga 2020 were read in full text from Europe PMC.
- No licence was verified; nothing here is quoted into a committed claim about a source's terms.
- No single-cell or spatial transcriptomic atlas was consulted; that is the obvious next source for question 3.
- Whether the inhibitory terminals onto SG neurons arise locally or from other laminae is answered only indirectly,
  by Seibt & Schlichter in laminae III-IV, not in lamina II.
- The Group D recheck's quotations could not be checked against its saved pages, which are not in this container.
